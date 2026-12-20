# Video 2: highlighted pages from the two Air Force reports, plus the report's own base layout maps.
import sys, subprocess, os
sys.path.insert(0, '/tmp/claude-0/s/442011283251/scratchpad/bin')
from djvufind import pages, find
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = '/tmp/claude-0/s/442011283251/scratchpad/v2/docs/'
OUT = '/home/user/Demo-Channel/production/video2/documents/'; os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080; BG = (23, 25, 26); GOLD = (217, 167, 66)
FM = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf', 24)
BD = 'Project CHECO, "Base Defense in Thailand" (HQ PACAF, 1973), DTIC ADA586193'
S66 = 'Project CHECO, "USAF Operations from Thailand, 1966" (HQ PACAF, 1967), DTIC ADA586315'
PG = {}
def pg(c):
    if c not in PG: PG[c] = pages(D + c + '.djvu.xml')
    return PG[c]
def render(c, pidx):
    f = D + f'{c}_p{pidx + 1}.png'
    if not os.path.exists(f):
        subprocess.run(['pdftoppm', '-f', str(pidx + 1), '-l', str(pidx + 1), '-r', '170', '-png', '-singlefile', D + c + '.pdf', f[:-4]], check=True)
    return Image.open(f).convert('RGB')
def box_for(c, start, end=None):
    a = find(pg(c), start); assert a, (c, start)
    pi, b, w, h = a[0]
    if end:
        e = [x for x in find(pg(c), end) if x[0] == pi]; assert e, (c, end)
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
WIDE = {'V2DOC_ubon1970_alert': 0.975, 'V2DOC_ubon1972': 0.975}   # pages where the typed lines run further right
def compose(code, c, start, end, src):
    pi, b, dw, dh = box_for(c, start, end)
    im = render(c, pi); sx = im.width / dw; sy = im.height / dh
    x0, y0, x1, y1 = b[0] * sx, b[1] * sy, b[2] * sx, b[3] * sy
    x0 = min(x0, im.width * 0.12); x1 = max(x1, im.width * WIDE.get(code, 0.88))
    pad = 16; x0 -= pad; y0 -= pad; x1 += pad; y1 += pad + 30
    page_canvas(im, src, (x0, y0, x1, y1)).save(OUT + f'{code}_page.png')
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; bw = (x1 - x0) * 1.18; bh = max((y1 - y0) * 2.2, bw * 9 / 16)
    bw = max(bw, bh * 16 / 9); bh = bw * 9 / 16
    L, T = max(0, cx - bw / 2), max(0, cy - bh / 2); R, B = min(im.width, L + bw), min(im.height, T + bh)
    crop = im.crop((int(L), int(T), int(R), int(B))); z = W / crop.width
    crop = crop.resize((W, int(crop.height * z)), Image.LANCZOS)
    o = Image.new('RGBA', crop.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    d.rectangle([(x0 - L) * z, (y0 - T) * z, (x1 - L) * z, (y1 - T) * z], fill=GOLD + (55,), outline=GOLD + (255,), width=6)
    crop = Image.alpha_composite(crop.convert('RGBA'), o).convert('RGB')
    can = Image.new('RGB', (W, H), BG); can.paste(crop, (0, (H - crop.height) // 2))
    dd = ImageDraw.Draw(can); dd.rectangle([0, H - 64, W, H], fill=(0, 0, 0)); dd.text((40, H - 46), 'Source: ' + src, font=FM, fill=(200, 196, 186))
    can.save(OUT + f'{code}_zoom.png')
    return pi + 1
jobs = [
    ('V2DOC_first_attack', 'CHECOBD', 'The 26 July 1968 attack on Udorn', 'Kingdom of Thailand', BD),
    ('V2DOC_thai_commander', 'CHECOBD', 'This resulted from RTG and U.S. Embassy insistence', 'controlled by the Thai base commander', BD),
    ('V2DOC_gates', 'CHECOBD', 'With the exception of Korat RTAFB', 'advisory', BD),
    ('V2DOC_dawee', 'CHECOBD', 'The security guarding in the allies', 'Thai Security Guard Regiment', BD),
    ('V2DOC_15million', 'CHECOBD', 'The U.S. had expended over', 'through June 1971', BD),
    ('V2DOC_tsg_agreement', 'CHECOBD', 'entered into a contract on 1 February 1966', 'regular Thai military officers and NCOs', BD),
    ('V2DOC_firearms', 'CHECOBD', 'USAF SP personnel were prohibited from carrying firearms', 'totally concealed when possible', BD),
    ('V2DOC_perimeters', 'CHECOBD', 'U.S. personnel and weapons systems must not be used outside the base perimeters', None, BD),
    ('V2DOC_occupation', 'CHECOBD', 'avoid any appearance of military domination or occupation of Thailand', None, BD),
    ('V2DOC_ubon1969_rules', 'CHECOBD', 'The July 1969 Ubon RTAFB attack revealed', 'modified in November 1969', BD),
    ('V2DOC_dogs_first', 'CHECOBD', 'in every base attack', 'of an enemy presence', BD),
    ('V2DOC_dogs_count', 'CHECOBD', 'each base had an average of 50 to 60 dogs', 'handled all 22 dogs', BD),
    ('V2DOC_korat', 'CHECOBD', 'Korat had the highest ratio', 'of any base in Thailand', BD),
    ('V2DOC_nkp', 'CHECOBD', 'This base was considered to be a', 'nearby villages', BD),
    ('V2DOC_takhli', 'CHECOBD', 'Takhli was closed to USAF operations', 'early May 1972', BD),
    ('V2DOC_ubon', 'CHECOBD', 'The danger to Ubon was best illustrated', 'Laotian border', BD),
    ('V2DOC_udorn', 'CHECOBD', 'In many respects, Udorn in 1968 and in 1972 was the base most vulnerable to attack', None, BD),
    ('V2DOC_utapao_lowest', 'CHECOBD', 'Throughout 1970 and 1971, U-Tapao RTNAF was listed', 'any air base in Thailand', BD),
    ('V2DOC_utapao_illusion', 'CHECOBD', 'did more damage to the illusion of safety', 'strike capability', BD),
    ('V2DOC_utapao_largest', 'CHECOBD', 'the largest USAF facility in Thailand', 'operationally', BD),
    ('V2DOC_growth', 'CHECOBD', 'By the end of 1964, there were over 6,000', 'based in Thailand', BD),
    ('V2DOC_25000', 'CHECO66', 'By the end of 1966, there were more than 25,000', 'Don Muang, and U-Tapao', S66),
    ('V2DOC_strikes', 'CHECO66', 'The Thai Government had agreed to the position', 'strikes in South Vietnam', S66),
    # added at the final re-check (20 Dec): each one matches the words spoken over it
    ('V2DOC_tsg_control', 'CHECOBD', 'The TSGs were under the operational control', 'through his CSP', BD),
    ('V2DOC_tsg_rough', 'CHECOBD', 'During the first few years of the TSG program', 'into their base defense units', BD),
    ('V2DOC_takhli_infantry', 'CHECOBD', 'The RTAF had a 1000-man infantry unit', 'only perimeter security for the base', BD),
    ('V2DOC_ubon1969', 'CHECOBD', 'The next attack on USAF facilities came at Ubon', 'and a power van', BD),
    ('V2DOC_ubon1970_alert', 'CHECOBD', 'Ubon was again attacked by enemy sappers', 'were observed only three kilometers', BD),
    ('V2DOC_ubon1970_fight', 'CHECOBD', 'A K-9 sentry detected the first of six', '35 satchel charges were found', BD),
    ('V2DOC_ubon1972', 'CHECOBD', 'On 1 June 1972, the local OSI', 'inside the base perimeter fence', BD),
    ('V2DOC_dogs_limits', 'CHECOBD', 'after several hours on duty, especially during inclement weather', 'installations', BD),
    ('V2DOC_insurgency', 'CHECOBD', 'One CHECO report noted that', 'in support of the war in South', BD),
    ('V2DOC_nkp_april', 'CHECOBD', 'In April 1972, USAF SPs numbered 354', 'around the external base perimeter', BD),
    ('V2DOC_nkp_hh53', 'CHECOBD', 'HH-53 helicopters from the local Rescue Squadron', '16km from the perimeter', BD),
]
ok, failed = [], []
for code, c, a, b, s in jobs:
    try: p = compose(code, c, a, b, s); ok.append((code, p))
    except AssertionError as e: failed.append((code, str(e)[:90]))
print('made', len(ok), ok)
print('failed', failed)
# the report's base layout maps (figures 5-10)
FIG = {'korat': 'FIGURE 5', 'nkp': 'FIGURE 6', 'takhli': 'FIGURE 7', 'ubon': 'FIGURE 8', 'udorn': 'FIGURE 9', 'utapao': 'FIGURE 10'}
for k, f in FIG.items():
    hits = [h for h in find(pg('CHECOBD'), f) if h[0] > 10]
    print(k, f, [h[0] + 1 for h in hits][:4])

# full pages carrying the report's aerial photo of each base
FIGP = {'korat': 64, 'nkp': 70, 'takhli': 72, 'ubon': 74, 'udorn': 80, 'utapao': 84}
for k, p in FIGP.items():
    page_canvas(render('CHECOBD', p - 1), BD + f', aerial photo, page {p}').save(OUT + f'V2MAP_{k}.png')
