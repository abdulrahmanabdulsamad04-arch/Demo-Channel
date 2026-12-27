# Video 3 thumbnail: a real recruit from the 1967 Army film "It's Up to You: Basic Combat Training"
# (DoD PIN 30201, public domain), and the 1969 report's own words: men "previously rejected for service".
# The film does not say whether the man shown was a New Standards man, so the frame carries its film label.
# The photo is only cropped, scaled, sharpened and graded; nothing is drawn or generated.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

FRAMES = {'A': ('/tmp/claude-0/s/442011283251/scratchpad/v3/films/hi/d707_07.png', (0.52, 0.40), 392),
          # B (28 Dec 2026): the reception-station haircut at 2:51.6 of the film, long hair falling on the cape.
          # Only the picture changes from A; the words and the film tag stay the same.
          'B': ('/tmp/claude-0/s/442011283251/scratchpad/v3/films/hi/haircut_1716.png', (0.38, 0.50), 440),
          'B2': ('/tmp/claude-0/s/442011283251/scratchpad/v3/films/hi/haircut_1705.png', (0.56, 0.50), 440),
          'S14': ('/tmp/claude-0/s/442011283251/scratchpad/v3/films/hi/t245_05.png', (0.53, 0.42), 420)}   # tried 22 Dec, not used
ANTON = '/tmp/claude-0/s/442011283251/scratchpad/fonts/Anton-Regular.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
which = sys.argv[1] if len(sys.argv) > 1 else 'A'
OUT = sys.argv[2] if len(sys.argv) > 2 else f'/home/user/Demo-Channel/production/VIDEO3_THUMBNAIL_{which}.jpg'
W, H, PH = 1280, 720, 720
CREAM, RUST, INK, BG = (236, 228, 211), (210, 103, 63), (12, 13, 13), (16, 17, 17)

path, (cx, cy), side = FRAMES[which]
TONE = {'B': (0.86, 1.22), 'B2': (0.86, 1.22)}.get(which, (1.0, 1.12))   # (brightness, contrast): the haircut frames are bright
src = Image.open(path).convert('RGB').resize((640, 480), Image.LANCZOS)     # 720x480 anamorphic -> 4:3 display
x0 = int(min(max(cx * 640 - side / 2, 0), 640 - side)); y0 = int(min(max(cy * 480 - side / 2, 0), 480 - side))
ph = src.crop((x0, y0, x0 + side, y0 + side)).resize((PH, PH), Image.LANCZOS)
ph = ph.filter(ImageFilter.UnsharpMask(radius=2.0, percent=100, threshold=2))
ph = ImageEnhance.Brightness(ph).enhance(TONE[0]); ph = ImageEnhance.Contrast(ph).enhance(TONE[1]); ph = ImageEnhance.Color(ph).enhance(1.08)
a = np.asarray(ph, dtype=float)
lum = a.mean(axis=2, keepdims=True) / 255
a[..., 0] *= 1 + 0.05 * (1 - lum[..., 0]); a[..., 2] *= 1 - 0.07 * (1 - lum[..., 0])
rng = np.random.default_rng(5); a += rng.normal(0, 3.5, a.shape[:2])[..., None]
ph = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))

img = Image.new('RGB', (W, H), BG)
px = W - PH
img.paste(ph, (px, 0))
# fade the photo's left edge into the dark panel
g = np.asarray(img, dtype=float)
ramp = np.clip((np.arange(W) - px) / 260.0, 0, 1) ** 1.3
g = g * ramp[None, :, None] + np.array(BG)[None, None, :] * (1 - ramp[None, :, None])
img = Image.fromarray(g.astype('uint8'))
d = ImageDraw.Draw(img)

def fit(text, max_w, size):
    while True:
        f = ImageFont.truetype(ANTON, size)
        if d.textlength(text, font=f) <= max_w or size < 60: return f
        size -= 4
L1, L2 = 'REJECTED.', 'THEN TAKEN.'
f1 = fit(L1, 600, 190); f2 = fit(L2, 600, 190); fs = min(f1.size, f2.size)
F = ImageFont.truetype(ANTON, fs)
y1 = 300; y2 = y1 + int(fs * 1.12)
for txt, y, col in ((L1, y1, CREAM), (L2, y2, RUST)):
    d.text((44 + 4, y + 9), txt, font=F, fill=(0, 0, 0), anchor='ls')
    d.text((44, y), txt, font=F, fill=col, anchor='ls', stroke_width=6, stroke_fill=INK)

tag = ImageFont.truetype(INTER, 28); t = 'U.S. ARMY FILM, 1967'
tw = d.textlength(t, font=tag)
d.rounded_rectangle((W - tw - 64, 26, W - 28, 76), radius=8, fill=(12, 13, 13))
d.text((W - tw - 46, 51), t, font=tag, fill=CREAM, anchor='lm')

img.save(OUT, quality=92)
img.resize((168, 94), Image.LANCZOS).save(OUT.replace('.jpg', '_phone.png'))
print(OUT, fs)
