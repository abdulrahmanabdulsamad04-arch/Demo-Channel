import json,subprocess,sys,os
S='/tmp/claude-0/s/442011283251/scratchpad/'; FILMS=S+'films/'; OUT=S+'edit/segs/'; os.makedirs(OUT,exist_ok=True)
FPS=30; SPEED=0.9
FILM={'MAKING':('MAKING.mp4','crop=920:690:180:15'),'TRANS':('TRANS.mpeg','crop=iw*0.94:ih*0.94,scale=960:720,setsar=1'),
      'EIGHTY':('EIGHTY.mpeg','crop=iw*0.94:ih*0.94,scale=960:720,setsar=1'),'FEWGOOD':('FEWGOOD.mpeg','crop=iw*0.94:ih*0.94,scale=960:720,setsar=1'),
      'TIPI70':('TIPI70.mpeg','crop=iw*0.94:ih*0.94,scale=960:720,setsar=1')}
GRADE="curves=r='0/0.03 0.5/0.535 1/0.99':g='0/0.015 0.5/0.505 1/0.975':b='0/0.0 0.5/0.465 1/0.93',eq=contrast=1.05:saturation=0.88,noise=alls=6:allf=t"
ENC=['-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-r','30','-an']
def run(cmd):
    p=subprocess.run(cmd,capture_output=True,text=True)
    if p.returncode: print(' '.join(cmd)[:600]); print(p.stderr[-1500:]); raise SystemExit(1)
def film_chain(idx,name,t,dur,tag,mode='full'):
    fn,prep=FILM[name]
    src=f'[{idx}:v]{prep},setpts=PTS/{SPEED},fps=30'
    if mode=='full':
        return (f"{src},split=2[{tag}a][{tag}b];"
                f"[{tag}a]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,gblur=sigma=10,scale=1920:1080,eq=brightness=-0.2:saturation=0.45[{tag}bg];"
                f"[{tag}b]scale=1512:1134,crop=1440:1080:x='72*t/{dur:.3f}':y='27+0*t',{GRADE}[{tag}fg];"
                f"[{tag}bg][{tag}fg]overlay=(W-w)/2:0[{tag}]")
    else:  # half for split: 960x1080
        return (f"{src},scale=1512:1134,crop=960:1080:x='276+48*t/{dur:.3f}':y='27',{GRADE}[{tag}]")
def img_chain(idx,dur,motion,tag,half=False,frames=None):
    w,h=(960,1080) if half else (1920,1080)
    if motion=='kb':
        z=0.07
        return (f"[{idx}:v]scale={w*2}:{h*2}:force_original_aspect_ratio=increase,crop={w*2}:{h*2},"
                f"zoompan=z='1+{z}*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={w}x{h}:fps=30,"
                f"noise=alls=4:allf=t,format=yuv420p[{tag}]")
    return f"[{idx}:v]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30,noise=alls=3:allf=t,format=yuv420p[{tag}]"
def render(s):
    n=s['beat']; frames=s['frames']; dur=frames/FPS; b=s['base']; out=OUT+f'S{n:03}.mp4'
    if os.path.exists(out): return out
    inputs=[]; fc=[]
    def add_film(name,t,extra=1.0):
        inputs.extend(['-ss',f'{max(0,t):.3f}','-t',f'{dur*SPEED+extra:.3f}','-i',FILMS+FILM[name][0]]); return len(inputs)//6-1
    k=0
    if b['kind']=='film':
        i=add_film(b['film'],b['t']); fc.append(film_chain(i,b['film'],b['t'],dur,'base'))
    elif b['kind']=='split':
        tags=[]
        for side,spec in (('L',b['L']),('R',b['R'])):
            if spec[0]=='film':
                i=add_film(spec[1],spec[2]); fc.append(film_chain(i,spec[1],spec[2],dur,'h'+side,mode='half'))
            else:
                inputs.extend(['-loop','1','-t',f'{dur:.3f}','-i',spec[1]]); i=None
                idx=sum(1 for x in inputs if x=='-i')-1
                fc.append(img_chain(idx,dur,'kb','h'+side,half=True,frames=frames))
            tags.append('h'+side)
        fc.append(f"[hL][hR]hstack=inputs=2[base]")
    elif b['kind']=='image':
        inputs.extend(['-loop','1','-t',f'{dur:.3f}','-i',b['paths'][0]]); idx=sum(1 for x in inputs if x=='-i')-1
        fc.append(img_chain(idx,dur,b['motion'],'base',frames=frames))
    elif b['kind']=='imgseq':
        lst=OUT+f'S{n:03}_seq.txt'
        with open(lst,'w') as fh:
            for p,fn in zip(b['paths'],b['frames']): fh.write(f"file '{p}'\nduration {fn/FPS:.4f}\n")
            fh.write(f"file '{b['paths'][-1]}'\n")
        inputs.extend(['-f','concat','-safe','0','-i',lst]); idx=sum(1 for x in inputs if x=='-i')-1
        fc.append(f"[{idx}:v]fps=30,scale=1920:1080,noise=alls=3:allf=t,format=yuv420p[base]")
    cur='base'
    for j,o in enumerate(s['ov']):
        inputs.extend(['-loop','1','-t',f'{dur:.3f}','-i',o]); idx=sum(1 for x in inputs if x=='-i')-1
        fc.append(f"[{idx}:v]format=rgba,fade=in:st=0:d=0.35:alpha=1[o{j}];[{cur}][o{j}]overlay=0:0:format=auto[v{j}]"); cur=f'v{j}'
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
    for s in segs:
        if s['beat'] in pick: render(s); print('S%03d'%s['beat'],flush=True)
