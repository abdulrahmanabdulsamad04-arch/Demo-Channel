# Video 2 thumbnail B (22 Dec 2026), after thumbnail A drew a 1.7% click-through rate on 413 impressions.
# One change from A: the picture. Four real airmen at Takhli in 1967 (USAF-42816A, "F-105 Story", 36:19),
# faces filling the frame, instead of a jet, a small crewman and a map too small to read. Same words: "HARDEST TOUR?".
# The photo is only cropped, scaled, sharpened and graded; nothing is drawn or generated.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

FRAME = '/tmp/claude-0/s/442011283251/scratchpad/v2/thumbB/c_2179.png'
ANTON = '/tmp/claude-0/s/442011283251/scratchpad/fonts/Anton-Regular.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/Demo-Channel/production/VIDEO2_THUMBNAIL_B.jpg'
W, H = 1280, 720
CREAM, RUST, INK = (236, 228, 211), (210, 103, 63), (14, 15, 14)

src = Image.open(FRAME).convert('RGB')                      # 640x360
# remove one speck of film dirt in the sky (source pixels near 416,51): fill it with the sky around it
_s = np.asarray(src).copy(); _s[46:57, 410:423] = np.median(_s[40:63, 400:433].reshape(-1, 3), axis=0); src = Image.fromarray(_s)
crop = src.crop((70, 30, 70 + 528, 30 + 297))                 # tighter: bigger faces, less empty sky
img = crop.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2.4, percent=110, threshold=2))
img = ImageEnhance.Contrast(img).enhance(1.15)
img = ImageEnhance.Color(img).enhance(1.12)
a = np.asarray(img, dtype=float)
lum = a.mean(axis=2, keepdims=True) / 255
a *= 1 - 0.25 * lum ** 2                                    # tame the washed-out sky
warm = 1 - lum[..., 0]
a[..., 0] *= 1 + 0.07 * warm; a[..., 2] *= 1 - 0.12 * warm  # heat in the skin tones
yy, xx = np.mgrid[0:H, 0:W]
a *= (1 - 0.55 * np.clip((yy - 0.62 * H) / (0.38 * H), 0, 1) ** 1.5)[..., None]   # darken the bottom for the words
rng = np.random.default_rng(3); a += rng.normal(0, 4.0, a.shape[:2])[..., None]
img = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
d = ImageDraw.Draw(img)

TEXT = 'HARDEST TOUR?'
size = 190
while True:
    big = ImageFont.truetype(ANTON, size)
    if d.textlength(TEXT, font=big) <= W - 300 or size <= 80: break   # keep clear of the timestamp corner
    size -= 4
x0, ybase = 34, H - 30
body, q = TEXT[:-1], TEXT[-1]
for dx, dy in ((0, 8), (4, 11)):
    d.text((x0 + dx, ybase + dy), TEXT, font=big, fill=(0, 0, 0), anchor='ls')
d.text((x0, ybase), body, font=big, fill=CREAM, anchor='ls', stroke_width=8, stroke_fill=INK)
d.text((x0 + d.textlength(body, font=big), ybase), q, font=big, fill=RUST, anchor='ls', stroke_width=8, stroke_fill=INK)

tag = ImageFont.truetype(INTER, 30); t = 'THAILAND, 1967'
tw = d.textlength(t, font=tag)
d.rounded_rectangle((28, 26, 28 + tw + 36, 26 + 52), radius=8, fill=(14, 15, 14))
d.text((46, 52), t, font=tag, fill=CREAM, anchor='lm')

img.save(OUT, quality=92)
img.resize((168, 94), Image.LANCZOS).save(OUT.replace('.jpg', '_phone_preview.png'))
print(OUT, size)
