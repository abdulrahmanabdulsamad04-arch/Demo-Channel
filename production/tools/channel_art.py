# Channel banner (2560x1440, text inside YouTube's 1546x423 safe area) and profile picture (800x800).
# Background: a real frame from "Making of a Marine" (National Archives 428-MN-9525, early 1960s), public domain.
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '/usr/share/fonts/opentype/inter/'
OUT = '/home/user/Demo-Channel/production/channel/'
PAPER = (236, 228, 211); GOLD = (217, 167, 66); OD = (75, 83, 32); DARK = (23, 25, 26)

def font(name, size): return ImageFont.truetype(F + name, size)

# ---- banner ----
src = Image.open('/tmp/claude-0/s/442011283251/scratchpad/chan/m590.png').convert('L')
src = src.resize((2560, 1920), Image.LANCZOS).crop((0, 336, 2560, 1776)).filter(ImageFilter.GaussianBlur(1.2))
g = np.asarray(src).astype(float) / 255
# olive duotone: shadows near-black olive, highlights a muted khaki
lo = np.array([18, 21, 12]); hi = np.array([150, 150, 110])
img = lo + (hi - lo) * g[..., None]
# darken overall and add a vignette so the text reads
yy, xx = np.mgrid[0:1440, 0:2560]
r = np.sqrt(((xx - 1280) / 1280) ** 2 + ((yy - 720) / 720) ** 2)
img = img * (0.55 - 0.25 * np.clip(r - 0.3, 0, 1))[..., None]
img += np.random.default_rng(7).normal(0, 4, img.shape)  # film grain
ban = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
d = ImageDraw.Draw(ban)
title = 'OLIVE DRAB YEARS'; ft = font('InterDisplay-Black.otf', 150)
w = d.textlength(title, font=ft)
d.text(((2560 - w) / 2, 560), title, font=ft, fill=PAPER)
d.rectangle([(1280 - 90, 750), (1280 + 90, 756)], fill=GOLD)
sub = 'What service in the 1960s was really like. From the record.'
fs = font('Inter-Medium.otf', 46); w2 = d.textlength(sub, font=fs)
d.text(((2560 - w2) / 2, 790), sub, font=fs, fill=(216, 210, 196))
assert w <= 1546 and w2 <= 1546, (w, w2)
ban.save(OUT + 'BANNER_2560x1440.jpg', quality=92)

# ---- profile picture ----
pp = Image.new('RGB', (800, 800), OD)
g2 = np.random.default_rng(3).normal(0, 5, (800, 800, 3))
pp = Image.fromarray(np.clip(np.asarray(pp).astype(float) + g2, 0, 255).astype(np.uint8))
d = ImageDraw.Draw(pp)
d.ellipse([28, 28, 772, 772], outline=PAPER, width=10)
fo = font('InterDisplay-Black.otf', 330); t = 'OD'
w = d.textlength(t, font=fo); d.text(((800 - w) / 2, 175), t, font=fo, fill=PAPER)
d.rectangle([(400 - 70, 545), (400 + 70, 553)], fill=GOLD)
fy = font('InterDisplay-Bold.otf', 72); t = 'YEARS'
w = d.textlength(t, font=fy); d.text(((800 - w) / 2, 575), t, font=fy, fill=PAPER)
pp.save(OUT + 'PROFILE_800x800.png')
print('ok')
