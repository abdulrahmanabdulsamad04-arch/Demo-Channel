# Video 3: highlighted pages from the Pentagon's Project 100,000 reports (1968 and 1969).
# A highlight is found by its words, or, on pages whose scan reads badly, by its line numbers on the page.
import sys, subprocess, os
sys.path.insert(0, '/tmp/claude-0/s/442011283251/scratchpad/bin')
from djvufind import pages, find
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = '/tmp/claude-0/s/442011283251/scratchpad/v3/docs/'
OUT = os.environ.get('DOCS_OUT', '/home/user/Demo-Channel/production/video3/documents/'); os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080; BG = (23, 25, 26); GOLD = (217, 167, 66)
FM = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf', 24)
S69 = 'U.S. Dept. of Defense, "Project One Hundred Thousand," Dec 1969 (DTIC AD0784582)'
S68 = 'U.S. Dept. of Defense, "Project One Hundred Thousand," 1968 (ERIC ED031634)'
LINE_BASED = set()
PG = {'D69': pages(D + 'D69.djvu.xml'), 'D68': pages(D + 'D68.djvu.xml')}
S89 = 'Laurence et al., HumRRO Final Report 89-29 for the Dept. of Defense, Dec 1989 (ERIC ED366751)'
SRC = {'D69': S69, 'D68': S68, 'V89': S89}
PDF = {'D69': 'D69.pdf', 'D68': 'D68.pdf', 'V89': 'ERIC_ED366751.pdf'}

def render(c, pno):
    f = D + f'{c}_p{pno}.png'
    if not os.path.exists(f):
        subprocess.run(['pdftoppm', '-f', str(pno), '-l', str(pno), '-r', '170', '-png', '-singlefile', D + PDF[c], f[:-4]], check=True)
    return Image.open(f).convert('RGB')

def box_words(c, start, end=None, page=None):
    hits = [h for h in find(PG[c], start) if page is None or h[0] + 1 == page]; assert hits, (c, start, page)
    pi, b, w, h = hits[0]
    if end:
        e = [x for x in find(PG[c], end) if x[0] == pi]; assert e, (c, end)
        b2 = e[0][1]; b = (min(b[0], b2[0]), min(b[1], b2[1]), max(b[2], b2[2]), max(b[3], b2[3]))
    return pi + 1, b, w, h

def box_lines(c, page, l0, l1):
    LINE_BASED.add((c, page, l0, l1)); pg = PG[c][page - 1]
    # some scanned words carry a broken box that starts at the page corner (0, 0): leave those out
    cs = [cc for l in pg['lines'][l0:l1 + 1] for _, cc in l if not (cc[0] == 0 and min(cc[1], cc[3]) == 0)]
    return page, (min(x[0] for x in cs), min(x[3] for x in cs), max(x[2] for x in cs), max(x[1] for x in cs)), pg['w'], pg['h']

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

def compose(code, c, loc, wide=0.88, pad_bottom=30):
    pno, b, dw, dh = loc
    im = render(c, pno); sx = im.width / dw; sy = im.height / dh
    x0, y0, x1, y1 = b[0] * sx, b[1] * sy, b[2] * sx, b[3] * sy
    x0 = min(x0, im.width * 0.12); x1 = max(x1, im.width * wide)
    pad = 16; x0 -= pad; y0 -= pad; x1 += pad; y1 += pad + pad_bottom
    src = SRC[c] + f', PDF page {pno}'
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

def box_pdf(c, page, start, end):
    # text-layer PDF (the 1989 study): word boxes from pdftotext -bbox, in points
    import re
    x = subprocess.run(['pdftotext', '-f', str(page), '-l', str(page), '-bbox', D + PDF[c], '-'], capture_output=True, text=True).stdout
    pw, ph = map(float, re.search(r'<page width="([\d.]+)" height="([\d.]+)"', x).groups())
    words = [(float(a), float(b), float(c2), float(d), w) for a, b, c2, d, w in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', x)]
    toks = [w[4] for w in words]
    def at(ph_):
        q = ph_.split()
        for i in range(len(toks)):
            if [t.strip('.,"') for t in toks[i:i + len(q)]] == [t.strip('.,"') for t in q]: return i, i + len(q) - 1
        raise AssertionError((c, page, ph_))
    i0, _ = at(start); _, i1 = at(end); ws = words[i0:i1 + 1]
    return page, (min(w[0] for w in ws), min(w[1] for w in ws), max(w[2] for w in ws), max(w[3] for w in ws)), pw, ph

W69 = lambda s, e=None, page=None: box_words('D69', s, e, page)
L69 = lambda p, a, b: box_lines('D69', p, a, b)
W68 = lambda s, e=None, page=None: box_words('D68', s, e, page)
L68 = lambda p, a, b: box_lines('D68', p, a, b)
jobs = [
    # 1969 report
    ('P69_intro', 'D69', W69('In October 1966 the Department of Defense revised', 'easily correctable')),
    ('P69_equitable', 'D69', W69('The revision in entrance standards', 'Nation', page=8)),
    ('P69_lowered', 'D69', W69('Mental standards were lowered', 'current mental standards for military service')),
    ('P69_notret', 'D69', L69(9, 0, 1)),
    ('P69_wwii', 'D69', L69(9, 1, 4)),
    ('P69_promise', 'D69', L69(9, 9, 13)),
    ('P69_name', 'D69', L69(9, 18, 22)),
    ('P69_datafile', 'D69', W69('are being monitored in detail', 'statistical tables in this booklet')),
    ('P69_accepted', 'D69', L69(12, 2, 9)),
    ('P69_volunteers', 'D69', L69(12, 12, 19)),
    ('P69_medrem', 'D69', L69(12, 20, 23)),
    ('P69_basic', 'D69', L69(17, 0, 2)),
    ('P69_courses', 'D69', W69('They experience very low attrition', 'such as electronics maintenance')),
    ('P69_combat', 'D69', L69(19, 1, 5)),
    ('P69_jobs', 'D69', L69(19, 20, 29)),
    ('P69_civil', 'D69', L69(19, 30, 36)),
    ('P69_navy', 'D69', L69(20, 30, 37)),
    ('P69_ratings', 'D69', L69(21, 1, 2)),
    ('P69_lenient', 'D69', L69(21, 21, 24)),
    ('P69_diploma', 'D69', L69(23, 33, 38)),
    ('P69_reading', 'D69', W69('The Army operates the largest remedial', '6th grade level', page=24)),
    ('P69_transition', 'D69', W69('Factors that have limited', 'Vietnam returnees', page=24)),
    ('P69_causes', 'D69', L69(26, 2, 7)),
    ('P69_race', 'D69', L69(26, 8, 10)),
    ('P69_reenlist', 'D69', L69(26, 46, 49)),
    ('P69_toolate', 'D69', W69('too early to evaluate', 'did not serve in the military', page=29)),
    ('P69_tangible', 'D69', W69('Perhaps even more important', 'adult world of work', page=29)),
    ('P69_verdict', 'D69', W69('As could be expected', 'social goals of the program', page=30)),
    ('P69_medrem2', 'D69', W69('The characteristics and performance of the Medically Remedial', 'controlled diet they receive', page=30)),
    ('P69_e2', 'D69', L69(59, 14, 20)),
    ('P69_j2', 'D69', W69('largest single cause of death', page=84)),
    # 1968 edition
    ('P68_unfit', 'D68', W68('more than one-third of the men reaching', 'educational requirements', page=54)),
    ('P68_purpose1', 'D68', W68('To broaden the opportunities for enlistment', 'obligations for military service', page=54)),
    ('P68_iy', 'D68', W68('Among those being rejected for the draft', 'Congress', page=55)),
    ('P68_lbj', 'D68', W68('In his message to Congress', 'basic responsibility of', page=55)),
    ('P68_purpose2', 'D68', W68('To use the training establishment', 'return to civilian', page=55)),
    ('P68_a4', 'D68', L68(14, 11, 18)),
    # 1989 follow-up study
    ('P89_concl', 'V89', box_pdf('V89', 177, 'Apparently, Project 100,000 was less', 'well or better.')),
]
TIGHT = {'P69_notret', 'P69_wwii', 'P69_promise', 'P69_name', 'P69_accepted', 'P69_volunteers', 'P69_medrem', 'P69_basic', 'P69_combat', 'P69_jobs',
         'P69_civil', 'P69_navy', 'P69_lenient', 'P69_diploma', 'P69_causes', 'P69_race', 'P69_reenlist', 'P69_e2', 'P68_a4', 'P69_verdict', 'P69_intro', 'P69_equitable', 'P89_concl', 'P69_ratings'}
for code, c, loc in jobs:   # line-marked boxes end at the last line itself; word-found boxes get room for the line under the last word
    compose(code, c, loc, wide=0.9 if code in ('P69_e2', 'P68_a4') else 0.88, pad_bottom=(-10 if code == 'P68_a4' else 0) if code in TIGHT else 30)
# full pages with no highlight: the 1969 report's cover, and its two key tables
for code, c, pno in (('P69_cover', 'D69', 2), ('P89_cover', 'V89', 5), ('P69_tableJ2', 'D69', 84), ('P68_tableA4', 'D68', 14)):
    page_canvas(render(c, pno), SRC[c] + f', PDF page {pno}').save(OUT + f'{code}_page.png')
print(len(jobs), 'highlights')
