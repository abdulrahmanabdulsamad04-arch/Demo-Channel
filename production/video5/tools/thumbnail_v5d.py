# Video 5 bright thumbnails D and E: daylight frames from the Air Force film shot at Udorn in August 1967 (USAF-48947),
# with the typed line from the 1968 report (PDF page 32) as a clipping; red box ours. Usage: thumbnail_v5d.py D|E
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
VAR = sys.argv[1]
T = '/tmp/claude-0/s/442011283251/scratchpad/v5/thumb/'
FRAME = {'D': T + 'g_1115.png', 'E': T + 'g_1357.png'}[VAR]
PAGE = '/tmp/claude-0/s/442011283251/scratchpad/v5/docs/pg/p32_300.png'
ANTON = '/tmp/claude-0/s/442011283251/scratchpad/fonts/Anton-Regular.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
OUT = f'/home/user/Demo-Channel/production/VIDEO5_THUMBNAIL_{VAR}.jpg'
W, H, BAR = 1280, 720, 168
CREAM, RUST, RED, INK = (240, 233, 216), (214, 104, 62), (205, 40, 36), (12, 13, 13)
ph = Image.open(FRAME).convert('RGB')
ph = ImageEnhance.Contrast(ph).enhance(1.15); ph = ImageEnhance.Color(ph).enhance(1.12)
ph = ph.filter(ImageFilter.UnsharpMask(radius=1.5, percent=90, threshold=2))
img = Image.new('RGB', (W, H)); img.paste(ph, (0, 0))
d = ImageDraw.Draw(img)
d.rectangle((0, 0, W, BAR), fill=INK)
F = ImageFont.truetype(ANTON, 138)
a, b = 'THEY GOT ', 'INSIDE.'
wa, wb = d.textlength(a, font=F), d.textlength(b, font=F); x = (W - wa - wb) / 2
d.text((x, 148), a, font=F, fill=CREAM, anchor='ls'); d.text((x + wa, 148), b, font=F, fill=RUST, anchor='ls')
page = Image.open(PAGE).convert('RGB')
box, hl, s = (230, 1985, 2280, 2250), (1236, 2104, 2108, 2166), 0.52
c = ImageEnhance.Contrast(page.crop(box)).enhance(1.25); c = c.resize((int(c.width * s), int(c.height * s)), Image.LANCZOS)
pad = 14; p = Image.new('RGB', (c.width + 2 * pad, c.height + 2 * pad), (244, 241, 232)); p.paste(c, (pad, pad))
pd = ImageDraw.Draw(p); x0, y0, x1, y1 = [int(v * s) + pad for v in (hl[0] - box[0], hl[1] - box[1], hl[2] - box[0], hl[3] - box[1])]
pd.rectangle((x0 - 8, y0 - 8, x1 + 6, y1 + 8), outline=RED, width=5)
p = p.convert('RGBA'); p.putalpha(255); p = p.rotate(2.5, expand=True, resample=Image.BICUBIC)
sh = p.getchannel('A').point(lambda v: int(v * 0.6)).filter(ImageFilter.GaussianBlur(10))
xy = (-170, 536); img.paste((0, 0, 0), (xy[0] + 10, xy[1] + 14), sh); img.paste(p, xy, p)
f = ImageFont.truetype(INTER, 22); t = 'U.S. AIR FORCE FILM · UDORN, 1967'; tw = d.textlength(t, font=f)
d.rounded_rectangle((W - tw - 60, BAR + 16, W - 26, BAR + 60), radius=8, fill=INK); d.text((W - tw - 43, BAR + 38), t, font=f, fill=CREAM, anchor='lm')
img.save(OUT, quality=93); print(OUT)
