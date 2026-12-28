# Video 4: highlighted pages from the Guard Bureau's annual reports (FY 1969, FY 1970), the Air Guard history and the Army Reserve history.
# A highlight is found by its words, or, on pages whose scan reads badly, by its line numbers on the page.
import sys, subprocess, os
sys.path.insert(0, '/tmp/claude-0/s/442011283251/scratchpad/bin')
from djvufind import pages, find
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = '/tmp/claude-0/s/442011283251/scratchpad/v4/docs/'
OUT = os.environ.get('DOCS_OUT', '/home/user/Demo-Channel/production/video4/documents/'); os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080; BG = (23, 25, 26); GOLD = (217, 167, 66)
FM = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf', 24)
SRC = {'N69': 'Annual Report of the Chief, National Guard Bureau, FY 1969 (DTIC ADA016361)',
       'N70': 'Annual Report of the Chief, National Guard Bureau, FY 1970 (DTIC ADA016362)',
       'G': 'C. J. Gross, "Prelude to the Total Force: The Air National Guard 1943-1969," Office of Air Force History, 1985',
       'T': 'Crossland & Currie, "Twice the Citizen: A History of the U.S. Army Reserve, 1908-1983," 1984 (DTIC ADA291496)'}
PDF = {'N69': 'NGB69.pdf', 'N70': 'NGB70.pdf', 'G': 'prelude.pdf', 'T': 'twice.pdf'}
LINE_BASED = set()
PG = {'N69': pages(D + 'NGB69.djvu.xml'), 'N70': pages(D + 'NGB70.djvu.xml'), 'G': pages(D + 'prelude.djvu.xml'), 'T': pages(D + 'twice.djvu.xml')}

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

def box_frac(c, page, y0, y1, x0=0.07, x1=0.93):
    """A box given as fractions of the page (for the Appendix H table, whose scanned text reads column by column)."""
    return page, (x0, y0, x1, y1), 1, 1   # fractions of the rendered page image (compose scales by the image size)

WB = lambda c, s, e=None, page=None: box_words(c, s, e, page)
jobs = [
    ('G_incentive', 'G', WB('G', 'The draft-exempt status', 'those programs', page=168)),
    ('G_haven', 'G', WB('G', 'draft haven image', page=168)),
    ('G_incensed', 'G', WB('G', 'incensed that their sons', 'stayed at home', page=168)),
    ('T_havens', 'T', WB('T', 'havens for those', 'and Vietnam', page=209)),
    ('T_71', 'T', WB('T', 'A 1966 Pentagon study', 'draft-motivated', page=209)),
    ('N69_strength', 'N69', WB('N69', '3,038 units', page=29)),
    ('N69_eight', 'N69', WB('N69', 'Eight combat and combat support', page=5)),
    ('N69_7040', 'N69', WB('N69', '4,311', page=12)),
    ('T_pueblo', 'T', WB('T', 'Pueblo', page=210)),
    ('T_tet', 'T', WB('T', 'Less than a week after the Pueblo', 'Tet Offensive', page=210)),
    ('T_76', 'T', WB('T', '20,034', page=213)),
    ('N69_first', 'N69', WB('N69', 'first mobilized Army Guard unit', page=11)),
    ('N69_kontum', 'N69', WB('N69', 'emergency dental care', page=11)),
    ('N69_ambush', 'N69', WB('N69', 'Twice, they had been ambushed', page=12)),
    ('N69_fuel', 'N69', WB('N69', 'three-fourths', page=12)),
    ('N69_perse', 'N69', WB('N69', 'combat unit per se', page=13)),
    ('N69_jungle_expert', 'N69', WB('N69', 'Jungle Expert', page=13)),
    ('N69_544', 'N69', WB('N69', '544', page=13)),
    ('N69_streamer', 'N69', WB('N69', 'Combat Infantry Streamer', page=13)),
    ('N69_elephant', 'N69', WB('N69', 'charged by an elephant', page=13)),
    ('N69_baby', 'N69', WB('N69', 'baby elephant', page=13)),
    ('N69_hwy20', 'N69', WB('N69', 'Highway 20', page=12)),
    ('N69_110', 'N69', WB('N69', '110 confirmed', page=12)),
    ('N69_attack', 'N69', WB('N69', 'two battalions', page=12)),
    ('N69_tower', 'N69', WB('N69', 'climbed', page=12)),
    ('N69_ammo', 'N69', WB('N69', 'ammunition', page=12)),
    ('N69_jeep', 'N69', WB('N69', 'jeep', page=12)),
    ('N69_79', 'N69', WB('N69', '79 Purple', page=12)),
    ('N69_firstround', 'N69', WB('N69', 'first round', page=12)),
    ('N69_jungle', 'N69', WB('N69', 'Jungle Battery', page=13)),
    ('N69_hue', 'N69', WB('N69', 'Hill 88', page=12)),
    ('N69_infusion', 'N69', WB('N69', 'infusion policy', page=12)),
    ('N69_af', 'N69', WB('N69', 'Five of the thirteen', page=14)),
    ('G_sorties', 'G', WB('G', '24,124', page=175)),
    ('G_losses', 'G', WB('G', 'seven pilots', page=176)),
    ('G_brown', 'G', WB('G', 'five best F-100', page=176)),
    ('N70_silver', 'N70', WB('N70', 'Silver Stars', page=11)),
    ('N70_proclamation', 'N70', WB('N70', 'proclamation', page=11)),
    # Appendix H rows
    ('H_al', 'N70', box_frac('N70', 82, 0.18, 0.2)),
    ('H_hi', 'N70', box_frac('N70', 82, 0.29, 0.4)),
    ('H_id', 'N70', box_frac('N70', 82, 0.405, 0.425)),
    ('H_il', 'N70', box_frac('N70', 82, 0.429, 0.451)),
    ('H_in', 'N70', box_frac('N70', 82, 0.454, 0.486)),
    ('H_ks', 'N70', box_frac('N70', 82, 0.515, 0.616)),
    ('H_ky', 'N70', box_frac('N70', 82, 0.66, 0.681)),
    ('H_nh', 'N70', box_frac('N70', 82, 0.741, 0.762)),
]
for code, c, loc in jobs:
    compose(code, c, loc, wide=0.93 if code.startswith('H_') else 0.88, pad_bottom=0 if code.startswith('H_') else 30)
for code, c, pno in (('H_page', 'N70', 82), ('N69_cover', 'N69', 1), ('G_cover', 'G', 1), ('T_cover', 'T', 1)):
    page_canvas(render(c, pno), SRC[c] + f', PDF page {pno}').save(OUT + f'{code}_page.png')
print(len(jobs), 'highlights')
