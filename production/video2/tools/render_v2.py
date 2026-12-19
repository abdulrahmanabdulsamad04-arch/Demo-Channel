import json,subprocess,sys,os
S='/tmp/claude-0/s/442011283251/scratchpad/v2/'; FILMS=S+'films/'; OUT=S+'edit/segs/'; os.makedirs(OUT,exist_ok=True)
FPS=30; SPEED=0.9
# Video 2 films. 'wide' = 16:9 source filling the frame; 'small' = low-resolution 4:3 source shown framed and smaller
FILM={'TK':('TAKHLI_F105_1967.mp4','setsar=1','wide'),'UD':('UDORN_RECON_1967.mp4','setsar=1','wide'),
      'KR':('BOBHOPE_1968.mp4','setsar=1','wide'),'ST':('SATTAHIP_1970.mp4','crop=iw*0.96:ih*0.96,setsar=1','small')}
GRADE="curves=r='0/0.03 0.5/0.535 1/0.99':g='0/0.015 0.5/0.505 1/0.975':b='0/0.0 0.5/0.465 1/0.93',eq=contrast=1.05:saturation=0.88,noise=alls=6:allf=t"
ENC=['-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-r','30','-an']
def run(cmd):
    p=subprocess.run(cmd,capture_output=True,text=True)
    if p.returncode: print(' '.join(cmd)[:600]); print(p.stderr[-1500:]); raise SystemExit(1)
def film_chain(idx,name,t,dur,tag,mode='full',d0=0.0,d1=1.0):
    fn,prep,kind=FILM[name]
    src=f'[{idx}:v]{prep},setpts=PTS/{SPEED},fps=30'
    if kind=='wide':   # fill 16:9 with a little overscan and a slow sideways drift
        return (f"{src},scale=2040:1148,crop=1920:1080:x='120*({d0}+{d1-d0}*t/{dur:.3f})':y=34,{GRADE}[{tag}]")
    # small 4:3 source: framed at 960x720 over a blurred, darkened copy of itself
    return (f"{src},split=2[{tag}a][{tag}b];"
            f"[{tag}a]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,gblur=sigma=10,scale=1920:1080,eq=brightness=-0.22:saturation=0.45[{tag}bg];"
            f"[{tag}b]scale=1008:756,crop=960:720:x='48*({d0}+{d1-d0}*t/{dur:.3f})':y=18,{GRADE}[{tag}fg];"
            f"[{tag}bg][{tag}fg]overlay=(W-w)/2:(H-h)/2-30[{tag}]")
def motion_clip(paths_frames,w,h,frames,z0,z1,out):
    """Sub-pixel smooth push-in rendered in Python (bicubic), written as a near-lossless clip."""
    import numpy as np
    from PIL import Image
    if os.path.exists(out): return out
    zmax=max(z0,z1); cache={}
    def prep(path):
        if path not in cache:
            im=Image.open(path).convert('RGB'); sc=max(w/im.width,h/im.height)*zmax
            cache[path]=im.resize((max(1,round(im.width*sc)),max(1,round(im.height*sc))),Image.LANCZOS)
        return cache[path]
    seq=[pth for pth,n in paths_frames for _ in range(n)][:frames]
    seq+= [seq[-1]]*(frames-len(seq))
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-',
                         '-c:v','libx264','-preset','ultrafast','-crf','8','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    strips={}
    def strip(path):
        # document pages carry their printed source line in the bottom band: keep that band still
        # so the push-in never crops the citation
        if '/documents/' not in path: return None
        if path not in strips:
            fb=64 if '_zoom' in path else 44
            o=Image.open(path).convert('RGB').resize((w,h),Image.LANCZOS)
            strips[path]=(o.crop((0,h-fb,w,h)),h-fb)
        return strips[path]
    for i,pth in enumerate(seq):
        im=prep(pth); z=z0+(z1-z0)*i/max(1,frames-1); a=zmax/z
        cx,cy=im.width/2,im.height/2
        fr=im.transform((w,h),Image.AFFINE,(a,0,cx-a*w/2,0,a,cy-a*h/2),resample=Image.BICUBIC)
        st=strip(pth)
        if st: fr.paste(st[0],(0,st[1]))
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()
    if pr.returncode: raise SystemExit('motion clip failed '+out)
    return out
def render(s,prev_ov=()):
    n=s['beat']; frames=s['frames']; dur=frames/FPS; b=s['base']; out=OUT+f'S{n:03}.mp4'
    if os.path.exists(out): return out
    inputs=[]; fc=[]
    def nidx(): return sum(1 for x in inputs if x=='-i')-1
    def add_film(name,t,extra=1.0):
        inputs.extend(['-ss',f'{max(0,t):.3f}','-t',f'{dur*SPEED+extra:.3f}','-i',FILMS+FILM[name][0]]); return nidx()
    def add_clip(path):
        inputs.extend(['-i',path]); return nidx()
    if b['kind']=='film':
        i=add_film(b['film'],b['t']); fc.append(film_chain(i,b['film'],b['t'],dur,'base',d0=s.get('dx0',0.0),d1=s.get('dx1',1.0)))
    elif b['kind']=='endfilm':
        i=add_film(b['film'],b['t']); fn,prep,_k=FILM[b['film']]
        fc.append(f"[{i}:v]{prep},setpts=PTS/{SPEED},fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=7,eq=brightness=-0.26:saturation=0.5,{GRADE}[base]")
    elif b['kind']=='split':
        for side,spec in (('L',b['L']),('R',b['R'])):
            if spec[0]=='film':
                i=add_film(spec[1],spec[2]); fc.append(film_chain(i,spec[1],spec[2],dur,'h'+side,mode='half',d0=s.get(f'd{side}0',0.0),d1=s.get(f'd{side}1',1.0)))
            else:
                clip=motion_clip([(spec[1],frames)],960,1080,frames,s.get('zL0',1.0),s.get('zL1',1.07),OUT+f'M{n:03}{side}.mp4')
                i=add_clip(clip); fc.append(f"[{i}:v]fps=30,noise=alls=4:allf=t,format=yuv420p[h{side}]")
        fc.append(f"[hL][hR]hstack=inputs=2[base]")
    elif b['kind'] in ('image','imgseq'):
        pf=[(b['paths'][0],frames)] if b['kind']=='image' else list(zip(b['paths'],b['frames']))
        clip=motion_clip(pf,1920,1080,frames,s.get('z0',1.0),s.get('z1',1.0),OUT+f'M{n:03}.mp4')
        i=add_clip(clip); grain=4 if b.get('motion')=='kb' else 3
        fc.append(f"[{i}:v]fps=30,noise=alls={grain}:allf=t,format=yuv420p[base]")
    cur='base'
    for j,o in enumerate(s['ov']):
        inputs.extend(['-loop','1','-t',f'{dur:.3f}','-i',o]); idx=nidx()
        fade='' if o in prev_ov else ',fade=in:st=0:d=0.35:alpha=1'   # a label carried over from the last shot stays put
        fc.append(f"[{idx}:v]format=rgba{fade}[o{j}];[{cur}][o{j}]overlay=0:0:format=auto[v{j}]"); cur=f'v{j}'
    post=[]
    if s['fade_in']: post.append(f"fade=in:st=0:d={s['fade_in']/FPS:.3f}")
    if s['fade_out']: post.append(f"fade=out:st={dur-s['fade_out']/FPS:.3f}:d={s['fade_out']/FPS:.3f}")
    post.append(f"trim=end_frame={frames},setpts=PTS-STARTPTS,format=yuv420p")
    fc.append(f"[{cur}]{','.join(post)}[out]")
    run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',';'.join(fc),'-map','[out]','-frames:v',str(frames),*ENC,out])
    return out
if __name__=='__main__':
    segs=json.load(open(S+'edit/edl.json'))
    pick=[int(x) for x in sys.argv[1:]] if len(sys.argv)>1 else [s['beat'] for s in segs]
    prev=()
    for s in segs:
        if s['beat'] in pick: render(s,prev); print('S%03d'%s['beat'],flush=True)
        prev=tuple(s['ov'])
