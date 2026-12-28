# Video 4 thumbnail B: the premise in two real frames.
# Left: boys hugging their father goodbye as the Air National Guard leaves in 1968, from the Defense Department film
# "Friends and Neighbors and People We Know" (1970, PIN 26638), at 6:32. Right: a pilot of New Mexico's 188th Tactical
# Fighter Squadron in his F-100's cockpit at Tuy Hoa, from the Defense Department film of 1969, at 9:21.
# Both frames are only cropped, scaled, sharpened and graded; nothing is drawn or generated.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D = '/tmp/claude-0/s/442011283251/scratchpad/v4/thumbB/'
LEFT, RIGHT = D + 'fri_392.5.png', D + 'tuy_561.png'
ANTON = '/tmp/claude-0/s/442011283251/scratchpad/fonts/Anton-Regular.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/Demo-Channel/production/VIDEO4_THUMBNAIL_B.jpg'
W, H = 1280, 720; HALF = 636
CREAM, RUST, INK, BG = (236, 228, 211), (210, 103, 63), (12, 13, 13), (16, 17, 17)

def prep(im, box, fix=None):
    im = im.crop(box).resize((HALF, H), Image.LANCZOS)
    if fix == 'faded':   # the 1970 print has faded toward green and magenta: pull it back toward neutral
        a = np.asarray(im, dtype=float); a[..., 1] *= 0.93; a[..., 0] *= 1.02; im = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
        im = ImageEnhance.Color(im).enhance(0.85)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=80, threshold=2))
    return ImageEnhance.Contrast(im).enhance(1.12)

left = prep(Image.open(LEFT).convert('RGB'), (130, 0, 557, 480), 'faded')       # the two boys and their father
right = prep(Image.open(RIGHT).convert('RGB'), (420, 60, 1300, 1050))           # the pilot in the cockpit
img = Image.new('RGB', (W, H), BG); img.paste(left, (0, 0)); img.paste(right, (W - HALF, 0))
# darken the lower part of both pictures so the words read on a phone
g = np.asarray(img, dtype=float)
ramp = np.clip((np.arange(H) - 250) / 330.0, 0, 1) ** 1.2 * 0.78
g = g * (1 - ramp[:, None, None]) + np.array(BG)[None, None, :] * ramp[:, None, None]
rng = np.random.default_rng(7); g += rng.normal(0, 2.2, g.shape[:2])[..., None]
img = Image.fromarray(np.clip(g, 0, 255).astype('uint8'))
d = ImageDraw.Draw(img)
d.rectangle((HALF, 0, W - HALF, H), fill=BG)

# the words sit above the bottom quarter: YouTube prints the video's length over the bottom-right corner,
# and in small thumbnails (Studio, the "Up next" column) that label reaches a third of the way across
F = ImageFont.truetype(ANTON, 196); BASE = 548
for txt, x, col in (('SAFE?', 38, CREAM), ('SENT.', W - HALF + 34, RUST)):
    d.text((x + 5, BASE + 9), txt, font=F, fill=(0, 0, 0), anchor='ls')
    d.text((x, BASE), txt, font=F, fill=col, anchor='ls', stroke_width=6, stroke_fill=INK)

def pill(text, x, y, size, fg, bg, anchor_right=False):
    f = ImageFont.truetype(INTER, size); tw = d.textlength(text, font=f)
    x0 = x - tw - 36 if anchor_right else x
    d.rounded_rectangle((x0, y, x0 + tw + 36, y + size + 24), radius=8, fill=bg)
    d.text((x0 + 18, y + (size + 24) / 2), text, font=f, fill=fg, anchor='lm')
pill('7 GUARD UNITS', 28, 26, 38, INK, CREAM)
pill('REAL FILM · 1968-69', W - 28, 30, 26, CREAM, (12, 13, 13), anchor_right=True)
img.save(OUT, quality=92)
print(OUT)
