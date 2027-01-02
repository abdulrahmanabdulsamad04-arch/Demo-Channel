# Video 6: highlighted pages from the Air Force's official history and two Air Force reports (adapted from docs_v5.py).
# Each job finds the quoted words in the report's own scanned text, then boxes them on the page image.
import sys, subprocess, os
sys.path.insert(0, '/tmp/claude-0/s/442011283251/scratchpad/bin')
from djvufind import pages, find
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = '/tmp/claude-0/s/442011283251/scratchpad/'
DIR = {'F': S + 'v6/docs/', 'B': S + 'v5/docs/', 'U': S + 'v5/docs/'}
OUT = '/home/user/Demo-Channel/production/video6/documents/'; os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080; BG = (23, 25, 26); GOLD = (217, 167, 66)
FM = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf', 24)
FILE = {'U': 'DTIC_ADA486980', 'B': 'DTIC_ADA586193', 'F': 'DTIC_ADA081453'}
NAME = {'F': 'Fox, "Air Base Defense in the Republic of Vietnam" (Office of Air Force History, 1979), DTIC ADA081453',   # short enough that the page number fits
        'U': 'Project CHECO, "Attack on Udorn" (HQ PACAF, 27 Dec 1968), DTIC ADA486980',
        'B': 'Project CHECO, "Base Defense in Thailand" (HQ PACAF, 1973), DTIC ADA586193'}
PG = {}
def pg(c):
    if c not in PG: PG[c] = pages(DIR[c] + FILE[c] + '_djvu.xml')
    return PG[c]
def render(c, pidx, rot=0):
    os.makedirs(DIR[c] + 'pg', exist_ok=True); f = DIR[c] + f'pg/{c}_p{pidx + 1}_170.png'
    if not os.path.exists(f):
        subprocess.run(['pdftoppm', '-f', str(pidx + 1), '-l', str(pidx + 1), '-r', '170', '-png', '-singlefile', DIR[c] + FILE[c] + '.pdf', f[:-4]], check=True)
    im = Image.open(f).convert('RGB')
    return im.rotate(rot, expand=True) if rot else im
def box_for(c, start, end=None, page=None):
    a = [h for h in find(pg(c), start) if page is None or h[0] + 1 == page]; assert a, (c, start, page)
    pi, b, w, h = a[0]
    if end:
        e = [x for x in find(pg(c), end) if x[0] == pi]; assert e, (c, end, pi + 1)
        after = [x for x in e if x[1][1] >= b[1] - 3]; e = sorted(after or e, key=lambda x: x[1][1])
        b2 = e[0][1]; b = (min(b[0], b2[0]), min(b[1], b2[1]), max(b[2], b2[2]), max(b[3], b2[3]))
    return pi, b, w, h
def page_canvas(im, src, hl=None):
    scale = 1000 / im.height; pw = int(im.width * scale)
    page = im.resize((pw, 1000), Image.LANCZOS).convert('RGBA')
    if hl:
        x0, y0, x1, y1 = hl; o = Image.new('RGBA', page.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        d.rectangle([x0 * scale, y0 * scale, x1 * scale, y1 * scale], fill=GOLD + (60,), outline=GOLD + (255,), width=4)
        page = Image.alpha_composite(page, o)
    can = Image.new('RGB', (W, H), BG); ox = (W - pw) // 2
    sh = Image.new('RGBA', (pw + 40, 1040), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([20, 20, pw + 20, 1020], fill=(0, 0, 0, 160))
    sh = sh.filter(ImageFilter.GaussianBlur(14)); can.paste(sh, (ox - 20, 20), sh); can.paste(page.convert('RGB'), (ox, 40))
    ImageDraw.Draw(can).text((40, H - 40), 'Source: ' + src, font=FM, fill=(142, 145, 138))
    return can
ANCHOR = {}
# top: the crop starts at the quoted lines, leaving out a graphic paragraph above them (twomin, volley);
# bottom: the crop ends at the quoted lines, leaving out the 1973 report's next paragraph, whose '2230' differs from the 1968 report (five, dark)
def compose(code, c, start, end=None, page=None, wide=0.88):
    pi, b, dw, dh = box_for(c, start, end, page)
    im = render(c, pi); sx = im.width / dw; sy = im.height / dh
    x0, y0, x1, y1 = b[0] * sx, b[1] * sy, b[2] * sx, b[3] * sy
    if c == 'F':   # the official history is printed in two columns: keep the box inside the quote's own column
        lines = [(min(w[1][0] for w in ln), max(w[1][2] for w in ln)) for ln in pg(c)[pi]['lines'] if ln]
        L0 = sorted(a for a, z in lines)[len(lines) // 20]; R1 = sorted(z for a, z in lines)[len(lines) * 19 // 20]
        mid, span = (L0 + R1) / 2, R1 - L0   # the page's own text block (scans are not centred)
        one_col = not (b[0] < mid - 0.08 * span and b[2] > mid + 0.08 * span)   # False on a page whose other column is a photo (PDF p. 115)
        right = (b[0] + b[2]) / 2 > mid
        side = [(a, z) for a, z in lines if ((a + z) / 2 > mid) == right and z - a < 0.6 * span]
        xs0 = sorted(a for a, z in side); xs1 = sorted(z for a, z in side)
        if not side: one_col = False
        else: cx0, cx1 = xs0[len(xs0) // 20] * sx, xs1[len(xs1) * 19 // 20] * sx
        if one_col: x0 = min(x0, cx0); x1 = max(x1, cx1)
    else:
        x0 = min(x0, im.width * 0.12); x1 = max(x1, im.width * wide)
    pad = 16; x0 -= pad; y0 -= pad; x1 += pad; y1 += pad + 6
    src = NAME[c] + f', PDF page {pi + 1}'
    page_canvas(im, src, (x0, y0, x1, y1)).save(OUT + f'{code}_page.png')
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; bw = (x1 - x0) * 1.18; bh = max((y1 - y0) * 2.2, bw * 9 / 16)
    bw = max(bw, bh * 16 / 9); bh = bw * 9 / 16
    L, T = max(0, cx - bw / 2), max(0, cy - bh / 2)
    if ANCHOR.get(code) == 'top': T = max(0, y0 - 10)
    if ANCHOR.get(code) == 'bottom': T = max(0, y1 + 70 - bh)
    R, B = min(im.width, L + bw), min(im.height, T + bh)
    if ANCHOR.get(code) == 'bottom': B = min(B, y1 + 70)
    crop = im.crop((int(L), int(T), int(R), int(B))); z = W / crop.width
    crop = crop.resize((W, int(crop.height * z)), Image.LANCZOS)
    o = Image.new('RGBA', crop.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    d.rectangle([(x0 - L) * z, (y0 - T) * z, (x1 - L) * z, (y1 - T) * z], fill=GOLD + (55,), outline=GOLD + (255,), width=6)
    crop = Image.alpha_composite(crop.convert('RGBA'), o).convert('RGB')
    can = Image.new('RGB', (W, H), BG); can.paste(crop, (0, (H - crop.height) // 2))
    dd = ImageDraw.Draw(can); dd.rectangle([0, H - 64, W, H], fill=(0, 0, 0)); dd.text((40, H - 46), 'Source: ' + src, font=FM, fill=(200, 196, 186))
    can.save(OUT + f'{code}_zoom.png')
    return pi + 1
JOBS = [  # code, report, first words, last words, PDF page
    # the official history (South Vietnam)
    ('single', 'F', 'the Air Force became the single Service', 'procure and train them', 115),
    ('forty', 'F', '40 handlers and 40 sentry dogs', 'left for SVN on 13 July', 115),
    ('handlers', 'F', 'only the handlers returned', 'duty tours', 117),
    ('peak', 'F', 'peaked at 476 in January 1967', 'Tuy Hoa 46', 117),
    ('crates', 'F', 'shipping crates until security police', 'to make kennels', 118),
    ('excelled', 'F', 'equaled or excelled the quality', 'barracks', 118),
    ('heat', 'F', 'heat prostration wherein', 'death occurred', 118),
    ('food', 'F', 'eight sentry dogs due to spoiled food', 'weevil buildup', 118),
    ('snake', 'F', 'Snakebite was common', 'saved the animal', 118),
    ('liedown', 'F', 'captured during a', 'until the dog left', 118),
    ('garlic', 'F', 'smeared their bodies with a garlic', 'going into action', None),
    ('nopen', 'F', 'until 4 December 1966', 'patrolled by dogs', 119),
    ('tsn', 'F', 'sappers aided by good weather', 'raiding party', 119),
    ('losses', 'F', 'one handler and three', 'sentry dog wounded', 119),
    ('nemo', 'F', 'Nemo, the wounded dog', 'sentry dog recruiter', 119),
    ('nemo_tv', 'F', 'His myriad of personal television', 'needs of all Services', 119),
    ('last', 'F', 'The last sentry dog to be killed', 'attack on Phan Rang', 119),
    ('sound', 'F', 'given a careful medical examination', 'further military service', 117),
    ('n190', 'F', 'show that 190 sentry dogs were returned', 'April 1972', 117),
    ('allinc', 'F', 'Most of them would allow', 'all inclusive means', 119),
    # Base Defense in Thailand (1973)
    ('valuable', 'B', 'A specially-trained dog was a valuable adjunct', 'human guard', 46),
    ('first', 'B', 'in every base attack', 'enemy presence', 47),
    ('credit', 'B', 'the base commander credited a series', 'major sapper attack', 47),
    ('takhli22', 'B', 'With the exception of Takhli', 'handled all 22 dogs', 47),
    ('shepherd', 'B', 'Generally the dogs were German Shepherd', 'in-country training', 47),
    ('lepto', 'B', 'Several parasites as well as', 'early 1972', 47),
    ('flightline', 'B', 'could not be used close to the flight line', 'detect intruders', 47),
    ('retrain', 'B', 'retrained to be patrol dogs', 'Thailand at the time', 48),
    ('types', 'B', 'Sentry dogs were trained to attack immediately', 'given by the handler', 48),
    ('korat63', 'B', '39 SP K-9 handlers', 'with 63 dogs', 61),
    ('takhli_pg', 'B', '22 sentry dogs', 'no TSG forces at Takhli', 69),
    ('utapao49', 'B', '49 sentry/', 'patrol dogs', 86),
    ('ubon69', 'B', 'A security police sentry and his dog were wounded', 'a power van', 29),
    ('ubon69_fire', 'B', 'A significant sidelight on the attack', 'line of fire', 34),
    ('ubon70', 'B', 'detected the first of six enemy', 'a sentry dog was killed', 35),
    ('ubon70_dmg', 'B', 'No USAF aircraft were damaged', 'satchel charges were found', 35),
    ('ut_spot', 'B', 'spotted by a sentry dog patrol', 'attack the sappers', 36),
    ('ut_line', 'B', 'They were next seen by a TSG', 'M-16 jammed', None),
    ('ut_dmg', 'B', 'The sappers threw satchel charges', 'estimated $26,000 damage', None),
    ('ut_fail', 'B', 'failure of the sentry dog to close', 'familiarization for sentry dogs', 37),
    ('ubon72', 'B', 'returning to Ubon RTAFB on the perimeter road', 'perimeter fence', 38),
    ('ubon72_alerts', 'B', 'at least one other suspected sapper', 'in that area', 39),
    # Attack on Udorn (1968)
    ('udorn50', 'U', 'an additional 405 men', 'were provided', 23),
]
if __name__ == '__main__':
    ok, failed = [], []
    only = set(sys.argv[1:])
    for code, c, a, b, p in JOBS:
        if only and code not in only: continue
        try: ok.append((code, compose('V6DOC_' + code, c, a, b, p)))
        except AssertionError as e: failed.append((code, str(e)[:120]))
    print('made', ok); print('failed', failed)
    if not only:   # whole pages: the 1973 report's frontispiece photo, and the two title pages
        page_canvas(render('B', 21), NAME['B'] + ', frontispiece, PDF page 22').save(OUT + 'V6DOC_front_page.png')
        page_canvas(render('B', 0), NAME['B'] + ', title page').save(OUT + 'V6DOC_bdtcover_page.png')
        page_canvas(render('F', 3), NAME['F'] + ', PDF page 4').save(OUT + 'V6DOC_foxcover_page.png')   # PDF pages 1-3 are the library's form and blanks
