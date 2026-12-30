# Video 5: highlighted pages from the two Air Force reports (adapted from docs_v2.py).
# Each job finds the quoted words in the report's own scanned text, then boxes them on the page image.
import sys, subprocess, os
sys.path.insert(0, '/tmp/claude-0/s/442011283251/scratchpad/bin')
from djvufind import pages, find
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = '/tmp/claude-0/s/442011283251/scratchpad/v5/docs/'
OUT = '/home/user/Demo-Channel/production/video5/documents/'; os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080; BG = (23, 25, 26); GOLD = (217, 167, 66)
FM = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf', 24)
FILE = {'U': 'DTIC_ADA486980', 'B': 'DTIC_ADA586193'}
NAME = {'U': 'Project CHECO, "Attack on Udorn" (HQ PACAF, 27 Dec 1968), DTIC ADA486980',
        'B': 'Project CHECO, "Base Defense in Thailand" (HQ PACAF, 1973), DTIC ADA586193'}
PG = {}
def pg(c):
    if c not in PG: PG[c] = pages(D + FILE[c] + '_djvu.xml')
    return PG[c]
def render(c, pidx, rot=0):
    f = D + f'pg/{c}_p{pidx + 1}_170.png'
    if not os.path.exists(f):
        subprocess.run(['pdftoppm', '-f', str(pidx + 1), '-l', str(pidx + 1), '-r', '170', '-png', '-singlefile', D + FILE[c] + '.pdf', f[:-4]], check=True)
    im = Image.open(f).convert('RGB')
    return im.rotate(rot, expand=True) if rot else im
def box_for(c, start, end=None, page=None):
    a = [h for h in find(pg(c), start) if page is None or h[0] + 1 == page]; assert a, (c, start, page)
    pi, b, w, h = a[0]
    if end:
        e = [x for x in find(pg(c), end) if x[0] == pi]; assert e, (c, end, pi + 1)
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
ANCHOR = {'V5DOC_twomin': 'top', 'V5DOC_volley': 'top', 'V5DOC_five': 'bottom', 'V5DOC_dark': 'bottom'}
# top: the crop starts at the quoted lines, leaving out a graphic paragraph above them (twomin, volley);
# bottom: the crop ends at the quoted lines, leaving out the 1973 report's next paragraph, whose '2230' differs from the 1968 report (five, dark)
def compose(code, c, start, end=None, page=None, wide=0.88):
    pi, b, dw, dh = box_for(c, start, end, page)
    im = render(c, pi); sx = im.width / dw; sy = im.height / dh
    x0, y0, x1, y1 = b[0] * sx, b[1] * sy, b[2] * sx, b[3] * sy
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
ROT3 = -90   # Figure 3 is printed sideways
JOBS = [  # code, report, first words, last words, PDF page (when the words appear on more than one page)
    ('immunity', 'U', 'enjoyed relative immunity', 'based in South Vietnam', None),
    ('foreign', 'U', 'no foreign force could bear arms', 'Thai soil', None),
    ('funds', 'U', 'latest request for funds', 'denied earlier', None),
    ('noind', 'U', 'there were no indications of an imminent attack', 'any of the bases', None),
    ('unfenced', 'U', 'unfenced, unrevetted, and darkened', 'Udorn RTAFB', 31),
    ('normal', 'U', 'Normal security for the northwest corner', 'perimeter road', None),
    ('sentinel', 'U', 'The C-141 Starlifter was on a Sentinel Echo mission', 'promising to release', None),
    ('eta', 'U', 'they would have been taken to Udorn', '2230 hours', 31),
    ('later', 'U', 'However, the pilots were not released', 'days later', 31),
    ('extra', 'U', 'Additional security personnel', 'positioned close by', None),
    ('onlyarmed', 'U', 'The close-in sentry and one-half', 'Thai Security Guards', 32),
    ('fourf4', 'U', 'The two F-4 aircraft that were on the trim pad', 'down for maintenance', None),
    ('tsg', 'U', 'By utilizing Thais', 'priority specialists', None),
    ('hostile', 'U', 'A hostile force of unknown size', 'night of 26 July 1968', None),
    ('initial', 'U', 'The initial fire came from just outside', 'perpendicular to Taxiway 4', 32),
    ('size', 'U', 'eight to ten persons', 'up to 25', None),
    ('grenade', 'U', 'Eyewitnesses have accounted', '30 yards', None),
    ('tail', 'U', 'just under the tail of the C-141', 'Security Guard', None),
    ('third', 'U', 'A third man entered from across the runway', 'automatic fire', 33),
    ('charge', 'U', 'there he lobbed an explosive charge', 'mobile power unit', 33),
    ('truck', 'U', 'He threw an explosive charge into the back of the truck', None, 34),
    ('evacuated', 'U', 'flight crew members evacuated the aircraft', 'cover in the grass', 36),
    ('sniper', 'U', 'investigated reports of sniper fire', 'infiltration attempts', 37),
    ('fuel', 'U', 'The first explosion ignited fuel', 'number two engine', None),
    ('exhaust', 'U', 'muffled explosion', 'from the exhaust', None),
    ('tracers', 'U', 'tracers were flying through', 'several directions', None),
    ('crew', 'U', 'En route, one crew chief', 'severely wounded in both', 36),
    ('pedro', 'U', 'Pedro', 'fire trucks arrived', None),
    ('twomin', 'U', 'Within two minutes of the initial shots', 'returned fire', None),
    ('radio', 'U', 'There was no effort to communicate', 'tipping their position', None),
    ('hospital', 'U', 'Base hospital personnel responded', 'hospital compound', None),
    ('volley', 'U', 'one last concentrated effort', 'continued to withdraw', None),
    ('flare', 'U', 'A C-130 flareship', 'until daybreak', 38),
    ('napalm', 'U', 'small arms fire was reported', 'Munitions Storage', None),
    ('clear', 'U', 'terminated at 0700 hours', '27 July', None),
    ('found', 'U', 'found one of the Thai Security Guards', 'initial outbreak', None),
    ('transmit', 'U', 'His radio had been turned on', 'loaded and cocked', None),
    ('alarm', 'U', 'attempted to sound the alarm', 'triggering the attack', None),
    ('loyalty', 'U', 'to question the loyalty', 'was outstanding', 38),
    ('needs', 'U', 'adequate fencing, lighting', 'and weapons', None),
    ('fences', 'U', 'fences were erected', None, None),
    ('opinion', 'U', 'differences of opinion', None, None),
    ('letter', 'U', 'Attached is a SECRET NOFORN document', None, None),
    ('five', 'B', 'communist forces made five attacks', 'on 10 January 1972', 28),
    ('dark', 'B', 'All attacks occurred during the hours of darkness', None, None),
    ('villager', 'B', 'a local villager notified police', 'imminent attack several', 52),
]
if __name__ == '__main__':
    ok, failed = [], []
    only = set(sys.argv[1:])
    for code, c, a, b, p in JOBS:
        if only and code not in only: continue
        try: ok.append((code, compose('V5DOC_' + code, c, a, b, p)))
        except AssertionError as e: failed.append((code, str(e)[:120]))
    print('made', ok); print('failed', failed)

    # whole pages: the title page, the report's map (Figure 1), its aerial photo of Udorn (Figure 3, printed sideways),
    # and Appendix II, the count of losses
    if not only:
        page_canvas(render('U', 1), NAME['U'] + ', title page').save(OUT + 'V5DOC_cover_page.png')
        page_canvas(render('U', 10), NAME['U'] + ', Figure 1, PDF page 11').save(OUT + 'V5DOC_fig1_page.png')
        page_canvas(render('U', 20, rot=ROT3), NAME['U'] + ', Figure 3, PDF page 21 (turned to read)').save(OUT + 'V5DOC_fig3_page.png')
        page_canvas(render('U', 64), NAME['U'] + ', Appendix II, PDF page 65').save(OUT + 'V5DOC_appendix_page.png')
