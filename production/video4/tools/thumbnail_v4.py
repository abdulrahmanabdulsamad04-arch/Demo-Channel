# Video 4 thumbnail: a New Mexico Air National Guard F-100 pilot of the 188th Tactical Fighter Squadron at Tuy Hoa,
# South Vietnam, from the Department of Defense film shot on 13 May 1969 (National Archives 1480155; Internet Archive
# 330-dimoc-niagara-0023, public domain). The frame is only cropped, scaled, sharpened and graded; nothing is drawn or generated.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FRAME = '/tmp/claude-0/s/442011283251/scratchpad/v4/thumb/pilot_0528.png'   # 8:48 of the film
ANTON = '/tmp/claude-0/s/442011283251/scratchpad/fonts/Anton-Regular.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/Demo-Channel/production/VIDEO4_THUMBNAIL_A.jpg'
W, H, PH = 1280, 720, 720
CREAM, RUST, INK, BG = (236, 228, 211), (210, 103, 63), (12, 13, 13), (16, 17, 17)
CROP = (240, 0, 1320, 1080)                      # square around the pilot's face, with the F-100's nose above him

src = Image.open(FRAME).convert('RGB')
ph = src.crop(CROP).resize((PH, PH), Image.LANCZOS)
ph = ph.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
ph = ImageEnhance.Contrast(ph).enhance(1.10); ph = ImageEnhance.Color(ph).enhance(1.05)
a = np.asarray(ph, dtype=float)
rng = np.random.default_rng(7); a += rng.normal(0, 2.5, a.shape[:2])[..., None]
ph = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))

img = Image.new('RGB', (W, H), BG)
px = W - PH
img.paste(ph, (px, 0))
g = np.asarray(img, dtype=float)
ramp = np.clip((np.arange(W) - px) / 240.0, 0, 1) ** 1.3          # fade the photo's left edge into the dark panel
g = g * ramp[None, :, None] + np.array(BG)[None, None, :] * (1 - ramp[None, :, None])
img = Image.fromarray(g.astype('uint8'))
d = ImageDraw.Draw(img)

def fit(text, max_w, size):
    while True:
        f = ImageFont.truetype(ANTON, size)
        if d.textlength(text, font=f) <= max_w or size < 60: return f
        size -= 4
L1, L2 = 'SENT', 'ANYWAY.'
fs = min(fit(L1, 560, 230).size, fit(L2, 560, 230).size)
F = ImageFont.truetype(ANTON, fs)
y1 = 320; y2 = y1 + int(fs * 1.10)
for txt, y, col in ((L1, y1, CREAM), (L2, y2, RUST)):
    d.text((44 + 4, y + 9), txt, font=F, fill=(0, 0, 0), anchor='ls')
    d.text((44, y), txt, font=F, fill=col, anchor='ls', stroke_width=6, stroke_fill=INK)

tag = ImageFont.truetype(INTER, 26); t = 'AIR NATIONAL GUARD · VIETNAM, 1969'
tw = d.textlength(t, font=tag)
d.rounded_rectangle((W - tw - 62, H - 74, W - 28, H - 26), radius=8, fill=(12, 13, 13))
d.text((W - tw - 45, H - 50), t, font=tag, fill=CREAM, anchor='lm')

img.save(OUT, quality=92)
print(OUT, fs)
