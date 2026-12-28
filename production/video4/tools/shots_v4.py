# Video 4: find the shot cuts in a film (hard cuts by scene change) and make contact sheets of every shot, for choosing pictures by eye.
import subprocess, re, json, sys, os
from PIL import Image, ImageDraw, ImageFont
OUT = '/tmp/claude-0/s/442011283251/scratchpad/v4/shots/'
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 15)
def detect(path, th=0.30):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-an', '-vf', f"scale=320:-2,select='gt(scene,{th})',showinfo", '-f', 'null', '-'], capture_output=True, text=True)
    cuts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', p.stderr)]
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout)
    b = [0.0] + [c for c in cuts if c > 0.4] + [dur]
    return [(round(a, 2), round(c, 2)) for a, c in zip(b, b[1:]) if c - a >= 0.6], cuts, dur
def fmt(t): return f'{int(t // 60)}:{t % 60:04.1f}'
def sheet(code, path, shots):
    thumbs = []
    for i, (a, c) in enumerate(shots):
        t = a + min(1.0, (c - a) / 2)
        png = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', path, '-frames:v', '1', '-vf', 'scale=300:-2', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
        import io; thumbs.append((i + 1, a, c, Image.open(io.BytesIO(png)).convert('RGB')))
    cols, rows = 6, 6; per = cols * rows
    for p in range(0, len(thumbs), per):
        chunk = thumbs[p:p + per]; th = chunk[0][3].height
        pg = Image.new('RGB', (cols * 310 + 10, rows * (th + 26) + 34), (20, 20, 20)); d = ImageDraw.Draw(pg)
        d.text((10, 8), f'{code}  shots {chunk[0][0]}-{chunk[-1][0]} of {len(thumbs)}', font=F, fill=(230, 200, 90))
        for k, (n, a, c, im) in enumerate(chunk):
            x = 10 + (k % cols) * 310; y = 30 + (k // cols) * (th + 26)
            pg.paste(im, (x, y)); d.text((x, y + th + 3), f'#{n} {fmt(a)}-{fmt(c)}', font=F, fill=(235, 235, 235))
        pg.save(OUT + f'{code}_p{p // per + 1:02}.jpg', quality=80)
if __name__ == '__main__':
    code, path = sys.argv[1], sys.argv[2]
    shots, cuts, dur = detect(path)
    json.dump(dict(shots=shots, cuts=cuts, dur=dur), open(OUT + f'{code}_shots.json', 'w'))
    sheet(code, path, shots); print(code, len(shots), 'shots', round(dur, 1), 's', flush=True)
