# Video 6: render every segment of the edit list (pictures only; the voiceover and printed captions are added at assembly).
# Adapted from render_v5.py. The Tan Son Nhut, Takhli and Udorn films are 16:9 and fill the frame; the dog, Grissom and
# U-Tapao films are 4:3: shown full height over a blurred copy of themselves. The Grissom reel has faded to magenta, so it
# is shown in black and white; the washed-out Tan Son Nhut reel gets back some contrast.
import json, subprocess, sys, os
from multiprocessing import Pool
R = '/tmp/claude-0/s/442011283251/scratchpad/'; S = R + 'v6/'; OUT = S + 'edit/segs/'; os.makedirs(OUT, exist_ok=True)
FPS = 30; SPEED = 0.9
FILM = {'DOG': R + 'v5/films/DIMOC_27893.mpeg', 'TSN': S + 'films/TSN_1966.mov', 'GR': S + 'films/GRISSOM_1968_head.mp4', 'SATB': S + 'films/SAT_B52_820.mpeg',
        'TK': R + 'v2/films/TAKHLI_F105_1967.mp4', 'UD': R + 'v5/films/UDORN_1967.mov'}
WIDE = {'TSN', 'TK', 'UD'}
PRE = {'DOG': 'yadif,scale=640:480,', 'SATB': 'yadif,crop=694:474:21:2,scale=640:480,', 'GR': 'scale=640:480,'}
FIX = {'GR': 'hue=s=0,eq=contrast=1.1,',   # faded to magenta: neutral black and white
       'TSN': 'eq=contrast=1.2:saturation=1.15:gamma=0.88,'}
GRADE = "curves=r='0/0.03 0.5/0.535 1/0.99':g='0/0.015 0.5/0.505 1/0.975':b='0/0.0 0.5/0.465 1/0.93',eq=contrast=1.05:saturation=0.88,noise=alls=6:allf=t"
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30', '-an', '-threads', '2']

def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode: raise SystemExit(' '.join(cmd)[:600] + '\n' + p.stderr[-1500:])

def film_chain(idx, dur, tag, film, d0=0.0, d1=1.0):
    src = f'[{idx}:v]{PRE.get(film, "")}{FIX.get(film, "")}setsar=1,setpts=PTS/{SPEED},fps=30'
    if film in WIDE:   # fills the frame, with a slow sideways drift
        return f"{src},scale=2016:1134:flags=lanczos,crop=1920:1080:x='96*({d0}+{d1 - d0}*t/{dur:.3f})':y=27,{GRADE}[{tag}]"
    return (f"{src},split=2[{tag}a][{tag}b];"
            f"[{tag}a]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,gblur=sigma=10,scale=1920:1080,eq=brightness=-0.24:saturation=0.45[{tag}bg];"
            f"[{tag}b]scale=1512:1134:flags=lanczos,crop=1440:1080:x='72*({d0}+{d1 - d0}*t/{dur:.3f})':y=27,{GRADE}[{tag}fg];"
            f"[{tag}bg][{tag}fg]overlay=(W-w)/2:0[{tag}]")

def motion_clip(path, w, h, frames, z0, z1, out):
    """Sub-pixel smooth push-in rendered in Python (bicubic), written as a near-lossless clip."""
    import numpy as np
    from PIL import Image
    if os.path.exists(out): return out
    zmax = max(z0, z1)
    im0 = Image.open(path).convert('RGB'); sc = max(w / im0.width, h / im0.height) * zmax
    im = im0.resize((max(1, round(im0.width * sc)), max(1, round(im0.height * sc))), Image.LANCZOS)
    strip = None
    if '/documents/' in path:   # keep the printed source line still, so the push-in never crops the citation
        fb = 64 if '_zoom' in path else 44
        o = im0.resize((w, h), Image.LANCZOS); strip = (o.crop((0, h - fb, w, h)), h - fb)
    tmp = out + '.part.mp4'
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', '30', '-i', '-',
                           '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '8', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    still = abs(z1 - z0) < 1e-9 and abs(z0 - 1) < 1e-9
    for i in range(frames):
        z = z0 + (z1 - z0) * i / max(1, frames - 1); a = zmax / z
        cx, cy = im.width / 2, im.height / 2
        fr = im.transform((w, h), Image.AFFINE, (a, 0, cx - a * w / 2, 0, a, cy - a * h / 2), resample=Image.BICUBIC)
        if strip: fr.paste(strip[0], (0, strip[1]))
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()
    if pr.returncode: raise SystemExit('motion clip failed ' + out)
    os.replace(tmp, out); return out

def render(job):
    s, prev_ov = job
    sid = s['id']; frames = s['frames']; dur = frames / FPS; b = s['base']; out = OUT + f'S{sid}.mp4'
    if os.path.exists(out): return sid
    inputs = []; fc = []
    def nidx(): return sum(1 for x in inputs if x == '-i') - 1
    if b['kind'] == 'film':
        inputs.extend(['-ss', f"{b['t']:.3f}", '-t', f'{dur * SPEED + 1.0:.3f}', '-i', FILM[b['src']]])
        fc.append(film_chain(nidx(), dur, 'base', b['src']))
    elif b['kind'] == 'endfilm':
        inputs.extend(['-ss', f"{b['t']:.3f}", '-t', f'{dur * SPEED + 1.0:.3f}', '-i', FILM[b['src']]])
        fc.append(f"[{nidx()}:v]{PRE.get(b['src'], '')}{FIX.get(b['src'], '')}setsar=1,setpts=PTS/{SPEED},fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=7,eq=brightness=-0.26:saturation=0.5,{GRADE}[base]")
    else:
        clip = motion_clip(b['paths'][0], 1920, 1080, frames, s.get('z0', 1.0), s.get('z1', 1.0), OUT + f'M{sid}.mp4')
        inputs.extend(['-i', clip]); grain = 4 if b.get('motion') == 'kb' else 3
        fc.append(f"[{nidx()}:v]fps=30,noise=alls={grain}:allf=t,format=yuv420p[base]")
    cur = 'base'
    for j, o in enumerate(s['ov']):
        inputs.extend(['-loop', '1', '-t', f'{dur:.3f}', '-i', o]); idx = nidx()
        fade = '' if o in prev_ov else ',fade=in:st=0:d=0.35:alpha=1'   # a label carried over from the last shot stays put
        fc.append(f"[{idx}:v]format=rgba{fade}[o{j}];[{cur}][o{j}]overlay=0:0:format=auto[v{j}]"); cur = f'v{j}'
    post = []
    if s['fade_in']: post.append(f"fade=in:st=0:d={s['fade_in'] / FPS:.3f}")
    if s['fade_out']: post.append(f"fade=out:st={dur - s['fade_out'] / FPS:.3f}:d={s['fade_out'] / FPS:.3f}")
    post.append(f"trim=end_frame={frames},setpts=PTS-STARTPTS,format=yuv420p")
    fc.append(f"[{cur}]{','.join(post)}[out]")
    tmp = out + '.part.mp4'
    run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', '[out]', '-frames:v', str(frames), *ENC, tmp])
    os.replace(tmp, out)
    return sid

if __name__ == '__main__':
    segs = json.load(open(S + 'edit/edl.json'))
    pick = set(sys.argv[1:])
    jobs = []; prev = ()
    for s in segs:
        if not pick or s['id'] in pick: jobs.append((s, prev))
        prev = tuple(s['ov'])
    with Pool(4) as p:
        for sid in p.imap_unordered(render, jobs): print('S' + sid, flush=True)
