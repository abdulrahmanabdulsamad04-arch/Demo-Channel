# Video 5 thumbnail: an airman at work on the Udorn flight line at night, from the Air Force film shot at Udorn RTAFB,
# Thailand, in August 1967 (National Archives, "Alone, Unarmed, & Unafraid", USAF-48947, public domain mark), at 6:06.
# The frame is only cropped, scaled, sharpened and graded; nothing is drawn or generated. The "SECRET" mark is our type,
# echoing the classification on the 1968 report, not part of the film.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FRAME = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/s/442011283251/scratchpad/v5/thumb/a_366.png'
ANTON = '/tmp/claude-0/s/442011283251/scratchpad/fonts/Anton-Regular.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/Demo-Channel/production/VIDEO5_THUMBNAIL_A.jpg'
W, H, PW = 1280, 720, 820
CREAM, RUST, RED, INK, BG = (236, 228, 211), (210, 103, 63), (196, 48, 43), (12, 13, 13), (10, 11, 12)
src = Image.open(FRAME).convert('RGB')                      # 1280 x 720
ph = src.crop((240, 0, 240 + PW, 720))                      # native pixels, no enlargement, so it stays as sharp as the scan
ph = ImageEnhance.Brightness(ph).enhance(1.06); ph = ImageEnhance.Contrast(ph).enhance(1.12)
ph = ph.filter(ImageFilter.UnsharpMask(radius=1.4, percent=80, threshold=2))
img = Image.new('RGB', (W, H), BG); px = W - PW; img.paste(ph, (px, 0))
g = np.asarray(img, dtype=float)
ramp = np.clip((np.arange(W) - px) / 220.0, 0, 1) ** 1.2
g = g * ramp[None, :, None] + np.array(BG)[None, None, :] * (1 - ramp[None, :, None])
rng = np.random.default_rng(7); g += rng.normal(0, 2.0, g.shape[:2])[..., None]
img = Image.fromarray(np.clip(g, 0, 255).astype('uint8')); d = ImageDraw.Draw(img)
# the time of the attack, and the place
F1 = ImageFont.truetype(ANTON, 230); F2 = ImageFont.truetype(ANTON, 92)
for txt, f, y, col, x in (('22:25', F1, 400, CREAM, 44), ('UDORN, 1968', F2, 540, RUST, 50)):
    d.text((x + 5, y + 8), txt, font=f, fill=(0, 0, 0), anchor='ls')
    d.text((x, y), txt, font=f, fill=col, anchor='ls', stroke_width=5, stroke_fill=INK)
# a red classification mark, rotated like a rubber stamp
st = Image.new('RGBA', (430, 130), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
sd.rectangle((6, 6, 424, 124), outline=RED + (255,), width=9)
sd.text((215, 68), 'SECRET', font=ImageFont.truetype(ANTON, 96), fill=RED + (255,), anchor='mm')
st = st.rotate(-7, expand=True, resample=Image.BICUBIC)
img.paste(st, (40, 30), st)
f = ImageFont.truetype(INTER, 24); t = 'U.S. AIR FORCE FILM · UDORN, THAILAND, 1967'; tw = d.textlength(t, font=f)
d.rounded_rectangle((W - tw - 64, 28, W - 28, 76), radius=8, fill=(12, 13, 13)); d.text((W - tw - 46, 52), t, font=f, fill=CREAM, anchor='lm')
img.save(OUT, quality=93); print(OUT)
