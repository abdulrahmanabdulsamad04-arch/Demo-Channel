# Video 6 thumbnails: a real frame from the U.S. Air Force training film "Air Force Veterinary Support for Military Dog
# Program in SEA" (TF 6195, 1968; DoD PIN 27893), filmed in South Vietnam. De-interlaced, squared to 640x480, cropped,
# enlarged at most 1.5 times, sharpened and graded; nothing drawn or generated on the picture. The typed line is cut from
# "Base Defense in Thailand" (1973), PDF page 47, with our red box. Usage: thumbnail_v6.py A|B
import sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
VAR = sys.argv[1]
S = '/tmp/claude-0/s/442011283251/scratchpad/'
FILM = S + 'v5/films/DIMOC_27893.mpeg'
ANTON = S + 'fonts/Anton-Regular.ttf'; INTER = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
OUT = f'/home/user/Demo-Channel/production/VIDEO6_THUMBNAIL_{VAR}.jpg'
W, H = 1280, 720
CREAM, RUST, RED, INK, BG = (236, 228, 211), (210, 103, 63), (205, 40, 36), (12, 13, 13), (10, 11, 12)
T, X0, CW = {'A': (44.0, 0, 512), 'B': (129.0, 160, 480)}[VAR]
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(T), '-i', FILM, '-frames:v', '1', '-vf', 'yadif,scale=640:480:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
fr = Image.frombytes('RGB', (640, 480), raw)
ph = fr.crop((X0, 0, X0 + CW, 480)).resize((int(CW * 1.5), 720), Image.LANCZOS)
ph = ImageEnhance.Contrast(ph).enhance(1.12); ph = ImageEnhance.Color(ph).enhance(1.08); ph = ImageEnhance.Brightness(ph).enhance(1.05)
ph = ph.filter(ImageFilter.UnsharpMask(radius=1.6, percent=90, threshold=2))
img = Image.new('RGB', (W, H), BG); px = W - ph.width; img.paste(ph, (px, 0))
g = np.asarray(img, dtype=float); ramp = np.clip((np.arange(W) - px) / 180.0, 0, 1) ** 1.2
g = g * ramp[None, :, None] + np.array(BG)[None, None, :] * (1 - ramp[None, :, None]); img = Image.fromarray(np.clip(g, 0, 255).astype('uint8'))
d = ImageDraw.Draw(img)
def word(txt, size, x, y, col):
    f = ImageFont.truetype(ANTON, size); d.text((x + 5, y + 8), txt, font=f, fill=(0, 0, 0), anchor='ls')
    d.text((x, y), txt, font=f, fill=col, anchor='ls', stroke_width=5, stroke_fill=INK)
word('IT SAW', 160, 44, 250, CREAM); word('THEM', 160, 44, 420, CREAM); word('FIRST.', 160, 44, 590, RUST)
# the report's own line, as a clipping
page = S + 'v6/thumb/bdt47.png'
import os
if not os.path.exists(page): subprocess.run(['pdftoppm', '-f', '47', '-l', '47', '-r', '300', '-png', '-singlefile', S + 'v5/docs/DTIC_ADA586193.pdf', page[:-4]], check=True)
sys.path.insert(0, S + 'bin'); from djvufind import pages, find
pi, b, dw, dh = [h for h in find(pages(S + 'v5/docs/DTIC_ADA586193_djvu.xml'), 'sentry dog first alerted') if h[0] == 46][0]
pim = Image.open(page).convert('RGB'); sx, sy = pim.width / dw, pim.height / dh
e = [h for h in find(pages(S + 'v5/docs/DTIC_ADA586193_djvu.xml'), 'enemy presence') if h[0] == 46][0][1]
line = pim.crop((int(b[0] * sx) - 30, int(b[1] * sy) - 18, int(e[2] * sx) + 6, int(b[3] * sy) + 22))
line = ImageEnhance.Contrast(line).enhance(1.25); sc = 560 / line.width; line = line.resize((560, int(line.height * sc)), Image.LANCZOS)
pad = 10; clip = Image.new('RGB', (line.width + 2 * pad, line.height + 2 * pad), (244, 241, 232)); clip.paste(line, (pad, pad))
ImageDraw.Draw(clip).rectangle((pad + 2, pad + 2, clip.width - pad - 2, clip.height - pad - 2), outline=RED, width=4)
clip = clip.convert('RGBA'); clip.putalpha(255); clip = clip.rotate(2, expand=True, resample=Image.BICUBIC)
img.paste((0, 0, 0), (52, 628), clip.getchannel('A').filter(ImageFilter.GaussianBlur(6))); img.paste(clip, (44, 618), clip)
f = ImageFont.truetype(INTER, 22); t = 'U.S. AIR FORCE FILM · SENTRY DOG, 1968'; tw = d.textlength(t, font=f)
d.rounded_rectangle((W - tw - 60, 26, W - 26, 70), radius=8, fill=INK); d.text((W - tw - 43, 48), t, font=f, fill=CREAM, anchor='lm')
f2 = ImageFont.truetype(INTER, 26); t2 = 'AIR FORCE · THAILAND'; d.rounded_rectangle((44, 26, 44 + d.textlength(t2, font=f2) + 36, 74), radius=8, fill=RUST)
d.text((62, 50), t2, font=f2, fill=INK, anchor='lm')
img.save(OUT, quality=93); print(OUT)
