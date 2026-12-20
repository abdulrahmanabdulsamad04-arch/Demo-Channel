# Video 2 thumbnail: a real 1967 frame from Takhli (USAF-42816A, "F-105 Story") and a map of the six bases.
# Nothing is AI-made: the photo is only cropped, scaled, sharpened and graded; the map is drawn from Natural Earth.
import json, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np

FRAME = '/tmp/claude-0/s/442011283251/scratchpad/v2/thumb/c_561.png'      # Takhli film, 9:21
GEO = '/tmp/claude-0/s/442011283251/scratchpad/geo/ne_50m_admin_0_countries.geojson'
ANTON = '/tmp/claude-0/s/442011283251/scratchpad/fonts/Anton-Regular.ttf'  # SIL Open Font Licence
INTER = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/Demo-Channel/production/VIDEO2_THUMBNAIL.jpg'
TEXT = sys.argv[2] if len(sys.argv) > 2 else 'HARDEST TOUR?'

W, H, SPLIT = 1280, 720, 760
CREAM, RUST, GOLD, INK = (236, 228, 211), (210, 103, 63), (217, 167, 66), (14, 15, 14)

img = Image.new('RGB', (W, H), (23, 25, 26))

# ---- left: the photo ----
src = Image.open(FRAME).convert('RGB')                     # 640x360
crop = src.crop((48, 0, 48 + round(360 * SPLIT / H), 360))   # canopy, crewman and landing gear
ph = crop.resize((SPLIT, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2.2, percent=90, threshold=2))
ph = ImageEnhance.Contrast(ph).enhance(1.12)
ph = ImageEnhance.Color(ph).enhance(1.18)
a = np.asarray(ph, dtype=float)
lum = a.mean(axis=2, keepdims=True) / 255
a *= 1 - 0.22 * lum ** 2                                    # pull back the blown-out sky
warm = 1 - lum[..., 0]                                       # warm the mid-tones, not the sky
a[..., 0] *= 1 + 0.06 * warm; a[..., 2] *= 1 - 0.10 * warm
yy, xx = np.mgrid[0:H, 0:SPLIT]
a *= (1 - 0.30 * np.clip(1 - yy / (0.45 * H), 0, 1) ** 2)[..., None]   # darken the top edge for depth
rng = np.random.default_rng(7); a += rng.normal(0, 4.0, a.shape[:2])[..., None]   # light film grain
ph = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
img.paste(ph, (0, 0))

# ---- right: the map ----
geo = json.load(open(GEO))
LON0, LON1, LAT0, LAT1 = 97.3, 106.2, 9.4, 20.6
KX = math.cos(math.radians(15))
s = min((W - SPLIT - 30) / ((LON1 - LON0) * KX), (H - 20) / (LAT1 - LAT0))
ox = SPLIT + 15 + ((W - SPLIT - 30) - (LON1 - LON0) * KX * s) / 2
def P(lon, lat): return (ox + (lon - LON0) * KX * s, 10 + (LAT1 - lat) * s)
d = ImageDraw.Draw(img)
for f in geo['features']:
    nm = f['properties'].get('NAME')
    if nm not in ('Thailand', 'Laos', 'Cambodia', 'Vietnam', 'Myanmar', 'Malaysia', 'China'): continue
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    for poly in polys:
        d.polygon([P(x, y) for x, y in poly[0]], fill=(89, 99, 79) if nm == 'Thailand' else (50, 56, 47), outline=(23, 25, 26))
# cover any land drawn left of the split
img.paste(ph.crop((0, 0, SPLIT, H)), (0, 0))
d = ImageDraw.Draw(img)
d.rectangle((SPLIT, 0, SPLIT + 5, H), fill=CREAM)

LL = {'UDORN': (17.3833, 102.8), 'NKP': (17.3833, 104.65), 'UBON': (15.25, 104.8667), 'KORAT': (14.9333, 102.0833),
      'TAKHLI': (15.2833, 100.3), 'U-TAPAO': (12.6833, 101.0167)}
WHERE = {'UDORN': 'left', 'NKP': 'above', 'UBON': 'below', 'KORAT': 'below', 'TAKHLI': 'left', 'U-TAPAO': 'right'}
lab = ImageFont.truetype(ANTON, 46)
small = ImageFont.truetype(INTER, 22)
bx, by = P(100.5018, 13.7563)
d.ellipse((bx - 6, by - 6, bx + 6, by + 6), fill=CREAM, outline=INK, width=2)
d.text((bx - 12, by), 'Bangkok', font=small, fill=CREAM, anchor='rm', stroke_width=3, stroke_fill=INK)
lx, ly = P(103.0, 19.6); d.text((lx, ly), 'LAOS', font=small, fill=(170, 175, 160), anchor='mm')
for name, (lat, lon) in LL.items():
    x, y = P(lon, lat)
    d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=GOLD, outline=INK, width=4)
    w = WHERE[name]
    xy, anc = {'left': ((x - 20, y), 'rm'), 'right': ((x + 20, y), 'lm'), 'above': ((x, y - 18), 'mb'),
               'below': ((x, y + 18), 'mt')}[w]
    d.text(xy, name, font=lab, fill=CREAM, anchor=anc, stroke_width=5, stroke_fill=INK)

# ---- the big line, across the foot of the photo ----
size = 150
while True:
    big = ImageFont.truetype(ANTON, size)
    if d.textlength(TEXT, font=big) <= SPLIT - 60 or size <= 60: break
    size -= 4
x0, ybase = 30, H - 34
body, q = (TEXT[:-1], TEXT[-1]) if TEXT.endswith('?') else (TEXT, '')
for dx, dy in ((0, 8), (4, 10)):   # soft drop shadow
    d.text((x0 + dx, ybase + dy), TEXT, font=big, fill=(0, 0, 0), anchor='ls')
d.text((x0, ybase), body, font=big, fill=CREAM, anchor='ls', stroke_width=7, stroke_fill=INK)
if q:
    d.text((x0 + d.textlength(body, font=big), ybase), q, font=big, fill=RUST, anchor='ls', stroke_width=7, stroke_fill=INK)

img.save(OUT, quality=92)
img.resize((168, 94), Image.LANCZOS).save(OUT.replace('.jpg', '_phone_preview.png'))
print(OUT, size)
