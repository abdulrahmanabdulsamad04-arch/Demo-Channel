# Video 4 thumbnail C: one sharp frame from the Defense Department's HD scan of the 188th Tactical Fighter Squadron,
# New Mexico Air National Guard, at Tuy Hoa in 1969 (National Archives; Internet Archive 330-dimoc-niagara-0023), 9:26.
# A sergeant of the squadron in aviator sunglasses beside the flight line. Cropped, scaled, sharpened and graded only.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FRAME = '/tmp/claude-0/s/442011283251/scratchpad/v4/thumbC/hd_566.5.png'
ANTON = '/tmp/claude-0/s/442011283251/scratchpad/fonts/Anton-Regular.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/Demo-Channel/production/VIDEO4_THUMBNAIL_C.jpg'
W, H = 1280, 720; PW = 860
CREAM, RUST, INK, BG = (236, 228, 211), (210, 103, 63), (12, 13, 13), (16, 17, 17)
src = Image.open(FRAME).convert('RGB')                     # 1430 x 1072, the 4:3 picture
ph = src.crop((0, 0, 1280, 1072)).resize((PW, H), Image.LANCZOS)
ph = ph.filter(ImageFilter.UnsharpMask(radius=1.4, percent=90, threshold=2))
ph = ImageEnhance.Contrast(ph).enhance(1.12); ph = ImageEnhance.Color(ph).enhance(1.08)
img = Image.new('RGB', (W, H), BG); px = W - PW; img.paste(ph, (px, 0))
g = np.asarray(img, dtype=float)
ramp = np.clip((np.arange(W) - px) / 200.0, 0, 1) ** 1.2              # fade the photo's left edge into the dark panel
g = g * ramp[None, :, None] + np.array(BG)[None, None, :] * (1 - ramp[None, :, None])
rng = np.random.default_rng(7); g += rng.normal(0, 1.8, g.shape[:2])[..., None]
img = Image.fromarray(np.clip(g, 0, 255).astype('uint8')); d = ImageDraw.Draw(img)
F = ImageFont.truetype(ANTON, 200)
for txt, y, col in (('SAFE?', 330, CREAM), ('SENT.', 560, RUST)):   # both lines above the bottom quarter
    d.text((44 + 5, y + 9), txt, font=F, fill=(0, 0, 0), anchor='ls')
    d.text((44, y), txt, font=F, fill=col, anchor='ls', stroke_width=6, stroke_fill=INK)
def pill(text, x, y, size, fg, bg, right=False):
    f = ImageFont.truetype(INTER, size); tw = d.textlength(text, font=f); x0 = x - tw - 36 if right else x
    d.rounded_rectangle((x0, y, x0 + tw + 36, y + size + 24), radius=8, fill=bg)
    d.text((x0 + 18, y + (size + 24) / 2), text, font=f, fill=fg, anchor='lm')
pill('7 GUARD UNITS', 40, 34, 36, INK, CREAM)
pill('AIR NATIONAL GUARD · VIETNAM, 1969', W - 28, 30, 24, CREAM, (12, 13, 13), right=True)
img.save(OUT, quality=93); print(OUT)
