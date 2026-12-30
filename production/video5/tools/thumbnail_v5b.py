# Video 5 thumbnails B and C: the real report instead of our own lettering.
# - The "SECRET NOFORN" stamp and the typed line are cut from the 1968 report itself ("Attack on Udorn", CHECO, DTIC ADA486980,
#   PDF page 32), shown as two separate clippings so it is clear they are excerpts. The black strike over the stamp is the
#   declassification mark on the original. Nothing on them is retyped or altered; the red box is ours.
# - The airman is from the Air Force film shot at Udorn in August 1967 (USAF-48947), labelled as such.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
VAR = sys.argv[1] if len(sys.argv) > 1 else 'B'
PAGE = '/tmp/claude-0/s/442011283251/scratchpad/v5/docs/pg/p32_300.png'      # 2404 x 3175 at 300 dpi
FRAME = '/tmp/claude-0/s/442011283251/scratchpad/v5/thumb/a_366.png'
ANTON = '/tmp/claude-0/s/442011283251/scratchpad/fonts/Anton-Regular.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
OUT = f'/home/user/Demo-Channel/production/VIDEO5_THUMBNAIL_{VAR}.jpg'
W, H = 1280, 720
CREAM, RUST, RED, INK, BG = (236, 228, 211), (210, 103, 63), (205, 40, 36), (12, 13, 13), (10, 11, 12)
img = Image.new('RGB', (W, H), BG)
ph = Image.open(FRAME).convert('RGB').crop((240, 0, 1060, 720))
ph = ImageEnhance.Brightness(ph).enhance(1.10); ph = ImageEnhance.Contrast(ph).enhance(1.12)
ph = ph.filter(ImageFilter.UnsharpMask(radius=1.4, percent=80, threshold=2))
px = W - ph.width; img.paste(ph, (px, 0))
g = np.asarray(img, dtype=float); ramp = np.clip((np.arange(W) - px) / 200.0, 0, 1) ** 1.2
g = g * ramp[None, :, None] + np.array(BG)[None, None, :] * (1 - ramp[None, :, None])
img = Image.fromarray(np.clip(g, 0, 255).astype('uint8'))
page = Image.open(PAGE).convert('RGB')
def clipping(box, scale, angle, hl=None):
    c = page.crop(box); c = ImageEnhance.Contrast(c).enhance(1.25)
    c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
    pad = 14; p = Image.new('RGB', (c.width + 2 * pad, c.height + 2 * pad), (244, 241, 232)); p.paste(c, (pad, pad))
    if hl:
        d = ImageDraw.Draw(p); x0, y0, x1, y1 = [int(v * scale) + pad for v in (hl[0] - box[0], hl[1] - box[1], hl[2] - box[0], hl[3] - box[1])]
        d.rectangle((x0 - 8, y0 - 8, x1 + 6, y1 + 8), outline=RED, width=5)
    a = Image.new('L', p.size, 255); p = p.convert('RGBA'); p.putalpha(a)
    p = p.rotate(angle, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', p.size, (0, 0, 0, 0)); sh.putalpha(p.getchannel('A').point(lambda v: int(v * 0.6)))
    return p, sh.filter(ImageFilter.GaussianBlur(10))
def put(clip, xy):
    p, sh = clip; img.paste((0, 0, 0), (xy[0] + 10, xy[1] + 14), sh.getchannel('A')); img.paste(p, xy, p)
# the typed line: "A hostile force of unknown size attacked Udorn RTAFB at 2225 hours the / night of 26 July 1968."
put(clipping((230, 1985, 2280, 2250), 0.56, 2.5, hl=(1236, 2104, 2108, 2166)), (-150, 478))
# the real classification stamp: every marking in the report was struck through by hand when it was declassified, which
# made the first version read as a black smudge. This one, at the foot of PDF page 63, has the lightest strike; only the
# scan's contrast is raised (levels 15-55) so the printed letters read through the strike. Nothing is redrawn.
def stamp(width, angle):
    im = Image.open('/tmp/claude-0/s/442011283251/scratchpad/v5/docs/pg/h63_600.png').convert('L'); w, h = im.size
    a = np.asarray(im.crop((int(w * .25), int(h * .93), int(w * .75), h)), dtype=float)
    b = np.clip((a - 15) / 40 * 255, 0, 255)
    rows = np.where((b < 90).sum(1) > 40)[0]; cols = np.where((b < 90).sum(0) > 8)[0]
    y0, y1, x0, x1 = rows.min(), rows.max(), cols.min(), cols.max()
    c = Image.fromarray(b[max(0, y0 - 40):y1 + 40, max(0, x0 - 60):x1 + 60].astype('uint8')).convert('RGB')
    c = c.resize((width, int(c.height * width / c.width)), Image.LANCZOS)
    paper = np.array([244, 241, 232], dtype=float); g = np.asarray(c, dtype=float) / 255.0
    c = Image.fromarray((g * paper).astype('uint8'))
    pad = 10; p = Image.new('RGB', (c.width + 2 * pad, c.height + 2 * pad), (244, 241, 232)); p.paste(c, (pad, pad))
    p = p.convert('RGBA'); p.putalpha(255); p = p.rotate(angle, expand=True, resample=Image.BICUBIC)
    return p, p.getchannel('A').point(lambda v: int(v * 0.6)).filter(ImageFilter.GaussianBlur(10))
st, sh = stamp(400, -4); img.paste((0, 0, 0), (46, 36), sh); img.paste(st, (36, 22), st)
d = ImageDraw.Draw(img)
def word(txt, size, x, y, col):
    f = ImageFont.truetype(ANTON, size); d.text((x + 5, y + 8), txt, font=f, fill=(0, 0, 0), anchor='ls')
    d.text((x, y), txt, font=f, fill=col, anchor='ls', stroke_width=5, stroke_fill=INK)
if VAR == 'B':
    word('THEY GOT', 140, 42, 318, CREAM); word('INSIDE.', 140, 42, 458, RUST)
else:
    word('2225', 200, 42, 330, CREAM); word('HOURS', 120, 42, 455, RUST)
f = ImageFont.truetype(INTER, 22); t = 'U.S. AIR FORCE FILM · UDORN, 1967'; tw = d.textlength(t, font=f)
d.rounded_rectangle((W - tw - 60, 26, W - 26, 70), radius=8, fill=(12, 13, 13)); d.text((W - tw - 43, 48), t, font=f, fill=CREAM, anchor='lm')
img.save(OUT, quality=93); print(OUT)
