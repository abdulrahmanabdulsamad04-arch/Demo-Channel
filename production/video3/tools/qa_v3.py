# Video 3 checks on the assembled file: format, frame count, loudness, frozen picture, black frames, silence,
# no film soundtrack, and contact sheets of every segment (first, middle and last frame) for checking by eye.
import json, subprocess, re, io, sys
from PIL import Image, ImageDraw
E = '/tmp/claude-0/s/442011283251/scratchpad/v3/edit/'
F = E + (sys.argv[1] if len(sys.argv) > 1 else 'VIDEO3_FINAL_1080p.mp4')
def sh(cmd): return subprocess.run(cmd, capture_output=True, text=True)
p = sh(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames,channels,sample_rate:format=duration,size', '-of', 'json', F])
info = json.loads(p.stdout); print(json.dumps(info['format']), [ {k: v for k, v in s.items()} for s in info['streams']])
segs = json.load(open(E + 'edl.json')); print('frames expected', sum(s['frames'] for s in segs))
r = sh(['ffmpeg', '-nostats', '-i', F, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'])
print('loudness', re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1], 'LUFS; true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r.stderr)[-1], 'dBFS')
r = sh(['ffmpeg', '-nostats', '-i', F, '-map', '0:a', '-af', 'silencedetect=n=-45dB:d=2.0', '-f', 'null', '-'])
print('silences over 2.0 s:', re.findall(r'silence_duration: ([\d.]+)', r.stderr))
r = sh(['ffmpeg', '-nostats', '-i', F, '-map', '0:v', '-vf', 'scale=480:270,freezedetect=n=0.001:d=2.5', '-f', 'null', '-'])
fz = re.findall(r'freeze_start: ([\d.]+).*?freeze_duration: ([\d.]+)', r.stderr, re.S); print('frozen 2.5 s or more:', fz)
r = sh(['ffmpeg', '-nostats', '-i', F, '-map', '0:v', '-vf', 'scale=480:270,blackdetect=d=0.3:pic_th=0.97', '-f', 'null', '-'])
print('black:', re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', r.stderr))
# contact sheets: every segment, three frames
rows = []
for s in segs:
    t0 = s['f0'] / 30; d = s['frames'] / 30; ims = []
    for t in (t0 + 0.07, t0 + d / 2, t0 + d - 0.07):
        png = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', F, '-frames:v', '1', '-vf', 'scale=192:108', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
        ims.append(Image.open(io.BytesIO(png)).convert('RGB'))
    rows.append((s['id'], t0, ims))
cols = 4; cw = 3 * 192 + 12
for part in range(0, len(rows), 48):
    ch = rows[part:part + 48]
    S = Image.new('RGB', (cols * cw, ((len(ch) + cols - 1) // cols) * 124), (0, 0, 0)); dr = ImageDraw.Draw(S)
    for i, (sid, t0, ims) in enumerate(ch):
        x, y = (i % cols) * cw, (i // cols) * 124
        for j, im in enumerate(ims): S.paste(im, (x + j * 192, y))
        dr.text((x + 2, y + 110), f'{sid}  {int(t0 // 60)}:{t0 % 60:04.1f}', fill=(255, 255, 0))
    S.save(E + f'qa_sheet_{part // 48}.jpg', quality=82)
print('sheets', (len(rows) + 47) // 48)
