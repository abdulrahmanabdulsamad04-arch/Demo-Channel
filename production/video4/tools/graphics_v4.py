# Video 4 graphics. Every number comes from research/VIDEO4_FACTS.md (read from the page images) or from the
# National Archives casualty file extract in research/data/dcas_guard_deaths_vietnam.csv.
# Burned-in captions sit 95-200 px above the bottom edge, so nothing important is drawn there.
import sys, os, textwrap, csv, collections, re
sys.path.insert(0, '/home/user/Demo-Channel/production/tools/graphics')
import gfx
from gfx import *  # canvas, T, rule, palette, fonts, W, H, Rectangle, FancyBboxPatch, plt
from matplotlib.patches import Polygon, Circle
OUT4 = '/home/user/Demo-Channel/production/video4/graphics'
os.makedirs(OUT4, exist_ok=True)
RED = '#D2673F'; STEEL = '#6F7A86'; GREEN = '#8FB37A'; CREAM = '#ECE4D3'
made = []
def save4(fig, name, transparent=False):
    p = os.path.join(OUT4, name + '.png')
    fig.savefig(p, dpi=100, transparent=transparent, facecolor=None if transparent else BG)
    plt.close(fig); made.append(name); return p
def src(ax, s): T(ax, 80, 48, 'Source: ' + s, size=22, font=MONO, color=MUTED)

NGB69 = 'Annual Report of the Chief, National Guard Bureau, FY 1969 (DTIC ADA016361)'
NGB70 = 'Annual Report of the Chief, National Guard Bureau, FY 1970 (DTIC ADA016362)'
APPH = NGB70 + ', Appendix H'
GROSS = 'C. J. Gross, "Prelude to the Total Force: The Air National Guard 1943-1969," Office of Air Force History, 1985'
TTC = 'Crossland & Currie, "Twice the Citizen: A History of the U.S. Army Reserve," 1984'
DCAS = 'National Archives, Vietnam Conflict Extract Data File (DCAS, 2008), NAID 2240992 · names left out'

def fit_text(fig, ax, x, y, s, size, maxw, **kw):
    while True:
        t = T(ax, x, y, s, size=size, **kw); fig.canvas.draw()
        if t.get_window_extent(fig.canvas.get_renderer()).width <= maxw or size <= 30: return t
        t.remove(); size -= 4

def numcard(name, big, line, top, s, color=PAPER, sub=None):
    fig, ax = canvas(); T(ax, W / 2, 860, top, size=34, font=MONO, color=GOLD, ha='center')
    fit_text(fig, ax, W / 2, 540, big, 200, 1640, font=HEAD, weight='bold', ha='center', color=color)
    rule(ax, W / 2 - 100, 460, 200); fit_text(fig, ax, W / 2, 380, line, 48, 1700, ha='center')
    if sub: fit_text(fig, ax, W / 2, 300, sub, 36, 1700, ha='center', color=MUTED)
    src(ax, s); save4(fig, name)

def bigtwo(name, a, al, b, bl, top, s, ca=PAPER, cb=PAPER, sub=None):
    fig, ax = canvas(); T(ax, W / 2, 860, top, size=34, font=MONO, color=GOLD, ha='center')
    fit_text(fig, ax, W / 2 - 420, 580, a, 160, 760, font=HEAD, weight='bold', ha='center', color=ca); fit_text(fig, ax, W / 2 - 420, 490, al, 40, 780, ha='center', color=MUTED)
    fit_text(fig, ax, W / 2 + 420, 580, b, 160, 760, font=HEAD, weight='bold', ha='center', color=cb); fit_text(fig, ax, W / 2 + 420, 490, bl, 40, 780, ha='center', color=MUTED)
    if sub: fit_text(fig, ax, W / 2, 330, sub, 38, 1700, ha='center', color=MUTED)
    src(ax, s); save4(fig, name)

def quote(name, q, who, s, size=72, sub=None):
    fig, ax = canvas()
    lines = textwrap.wrap('“' + q + '”', width=int(1500 / (size * 0.42)))
    y0 = 600 + (len(lines) - 1) * size * 0.62
    for i, l in enumerate(lines): T(ax, W / 2, y0 - i * size * 1.25, l, size=size, font=HEAD, weight='bold', style='italic', ha='center')
    yb = y0 - len(lines) * size * 1.25 - 30; rule(ax, W / 2 - 100, yb + 20, 200)
    T(ax, W / 2, yb - 50, who, size=36, ha='center', color=MUTED)
    if sub: T(ax, W / 2, yb - 130, sub, size=40, ha='center', color=GOLD, font=HEAD, weight='bold')
    src(ax, s); save4(fig, name)

def tag(name, text, color=PAPER):
    fig, ax = canvas(True)
    t = T(ax, 0, 973, text, size=34, font=HEAD, weight='bold', color=color); fig.canvas.draw()
    w = t.get_window_extent(fig.canvas.get_renderer()).width + 60; t.set_x(110)
    ax.add_patch(FancyBboxPatch((80, 950), w, 70, boxstyle='round,pad=0,rounding_size=8', fc='#000000', ec=color, lw=3, alpha=0.7))
    save4(fig, name, True)

def panel(ax, x, y, w, h, alpha=0.62):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=14', fc='#0B0C0C', ec='none', alpha=alpha))

def fact_ov(name, kicker, big, line=None, s=None, bigsize=150, color=PAPER):
    """A fact laid over film: a dark panel on the left half, clear of the label (top) and the captions (bottom)."""
    fig, ax = canvas(True)
    panel(ax, 70, 300, 900, 560)
    T(ax, 120, 780, kicker, size=32, font=MONO, color=GOLD)
    fit_text(fig, ax, 120, 590, big, bigsize, 820, font=HEAD, weight='bold', color=color)
    if line:
        for i, l in enumerate(textwrap.wrap(line, 34, break_on_hyphens=False)[:3]): T(ax, 120, 500 - i * 56, l, size=44, color=PAPER)
    if s: T(ax, 120, 326, s, size=22, font=MONO, color='#B9B4A8')
    save4(fig, name, True)

# ---------------- film labels (always say what the film is, and that it is not the unit named) ----------------
tag('LABEL_tuyhoa', 'DEFENSE DEPT. FILM · 188TH TACTICAL FIGHTER SQUADRON, NEW MEXICO AIR GUARD · TUY HOA, 1969')
tag('LABEL_friends', 'DEFENSE DEPT. FILM · AIR NATIONAL GUARD · "FRIENDS AND NEIGHBORS AND PEOPLE WE KNOW," 1970')
tag('LABEL_engineers', 'U.S. ARMY FILM · "THEY CLEAR THE WAY," VIETNAM, 1968 · NOT THE GUARD UNIT NAMED')
tag('LABEL_eagles', 'U.S. ARMY FILM · "SCREAMING EAGLES IN VIETNAM," 1967 · NOT THE GUARD UNIT NAMED')
tag('LABEL_fourth', 'U.S. ARMY FILM · "THE FOURTH INFANTRY DIVISION," VIETNAM, 1969 · NOT THE GUARD UNIT NAMED')
tag('LABEL_chips', 'U.S. ARMY FILM · "WHEN THE CHIPS ARE DOWN," THE BIG PICTURE, 1968')

# ---------------- opening: facts over film (no text-only cards in the first 30 seconds) ----------------
fact_ov('V4_ov_safe', 'THE NATIONAL GUARD · 1960s', 'The safe choice', 'Drill pay. Home every night.', bigsize=110)
fact_ov('V4_ov_71', 'A PENTAGON STUDY, 1966', '71%', 'of reservists were "draft-motivated"', 'Twice the Citizen (Army Reserve history), p. 209', bigsize=190, color=GOLD)
fact_ov('V4_ov_1968', 'SPRING 1968', 'The call came', None, bigsize=110)
fact_ov('V4_ov_34', 'ORDERED TO ACTIVE DUTY', '34', 'Army National Guard units', 'NGB annual report, FY 1969, p. 29', bigsize=200)
fact_ov('V4_ov_8', 'SENT TO VIETNAM', '8', 'of those 34 units', 'NGB annual report, FY 1969, p. 5', bigsize=200, color=GOLD)
fact_ov('V4_ov_4sq', 'AND FROM THE AIR GUARD', '+ 4', 'fighter squadrons', 'Gross, Prelude to the Total Force, p. 175', bigsize=200, color=GOLD)

# ---------------- brand, subscribe, comment prompts ----------------
fig, ax = canvas(); T(ax, W / 2, 640, 'YOU ARE WATCHING', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 500, 'OLIVE DRAB YEARS', size=130, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 430, 220)
T(ax, W / 2, 350, 'Service in the 1960s, from the record', size=44, ha='center', color=MUTED); save4(fig, 'V4_brand')

def sub_ov(name, state):
    fig, ax = canvas(True)
    panel(ax, W / 2 - 560, 380, 1120, 380, alpha=0.7)
    T(ax, W / 2, 680, 'MOST VIEWERS HAVEN\'T SUBSCRIBED YET', size=34, font=MONO, color=GOLD, ha='center')
    if state >= 1:
        done = state >= 2
        fc = '#3A3D3C' if done else '#C4302B'
        ax.add_patch(FancyBboxPatch((W / 2 - 250, 480), 500, 120, boxstyle='round,pad=0,rounding_size=60', fc=fc, ec='none'))
        T(ax, W / 2, 522, 'SUBSCRIBED  ✓' if done else 'SUBSCRIBE', size=50, font=HEAD, weight='bold', ha='center', color='#FFFFFF')
        T(ax, W / 2, 415, 'It\'s free. It takes one second.', size=36, ha='center', color=PAPER)
    else:
        T(ax, W / 2, 520, 'If this is your kind of story…', size=54, font=HEAD, weight='bold', ha='center')
    save4(fig, name, True)
sub_ov('V4_sub_0', 0); sub_ov('V4_sub_1', 1); sub_ov('V4_sub_2', 2)

fig, ax = canvas(True)
panel(ax, W / 2 - 640, 560, 1280, 250, alpha=0.7)
T(ax, W / 2, 730, 'SERVED IN ONE OF THESE UNITS, OR BESIDE ONE?', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 615, 'Tell us which in the comments.', size=60, font=HEAD, weight='bold', ha='center')
save4(fig, 'V4_ov_comment', True)

# ---------------- the promise and the countdown ----------------
UNITS = [  # number, unit, state line, detail line
    (7, '650th Medical Detachment (Dental)', 'ALABAMA ARMY NATIONAL GUARD · BIRMINGHAM', '32 men · trained at Fort Campbell, Ky. · released 19 July 1969', APPH),
    (6, '126th Composite Service Company', 'ILLINOIS ARMY NATIONAL GUARD · QUINCY', '185 men · trained at Fort Carson, Colo. · released 19 August 1969', APPH),
    (5, '188th Tactical Fighter Squadron', 'NEW MEXICO AIR NATIONAL GUARD · ALBUQUERQUE', 'F-100 fighters · flew from Tuy Hoa Air Base', GROSS + ', p. 175'),
    (4, 'Company D (Ranger), 151st Infantry', 'INDIANA ARMY NATIONAL GUARD · GREENFIELD', '207 men · trained at Fort Benning, Ga. · released 26 November 1969', APPH),
    (3, '116th Engineer Battalion', 'IDAHO ARMY NATIONAL GUARD · IDAHO FALLS', '815 men · trained at Fort Lewis, Wash. · released 5 September 1969', APPH),
    (2, '3rd Battalion, 197th Artillery', 'NEW HAMPSHIRE ARMY NATIONAL GUARD · PORTSMOUTH', '506 men · trained at Fort Bragg, N.C. · released 16 September 1969', APPH),
    (1, '2nd Battalion, 138th Artillery', 'KENTUCKY ARMY NATIONAL GUARD · LOUISVILLE', '545 men · trained at Fort Hood, Tex. · released 20 October 1969', APPH),
]
SHORT = {7: "Alabama's dentists", 6: "Illinois' supply company", 5: "New Mexico's fighter squadron", 4: "Indiana's Rangers",
         3: "Idaho's engineers", 2: "New Hampshire's artillery", 1: "Kentucky's artillery"}

def strip(ax, cur, y=930):
    for i, n in enumerate(range(7, 0, -1)):
        x = W / 2 - 330 + i * 110
        on = n == cur; past = cur is not None and n > cur
        c = GOLD if on else ('#8E918A' if past else '#3A3E3C')
        T(ax, x, y, str(n), size=46 if on else 38, font=HEAD, weight='bold', ha='center', color=c)
        if on: rule(ax, x - 24, y - 22, 48, color=GOLD, lw=4)

for n, name, state, detail, s in UNITS:
    fig, ax = canvas(); strip(ax, n)
    T(ax, W / 2, 760, f'NUMBER {n}', size=40, font=MONO, color=GOLD, ha='center')
    fit_text(fig, ax, W / 2, 590, name, 104, 1720, font=HEAD, weight='bold', ha='center')
    rule(ax, W / 2 - 110, 520, 220)
    fit_text(fig, ax, W / 2, 440, state, 40, 1700, font=MONO, ha='center', color=PAPER)
    fit_text(fig, ax, W / 2, 360, detail, 38, 1700, ha='center', color=MUTED)
    src(ax, s); save4(fig, f'V4_unit_{n}')

fig, ax = canvas(); strip(ax, None)
T(ax, W / 2, 700, 'SENT TO VIETNAM ANYWAY', size=36, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 540, '7 National Guard units', size=120, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 470, 220)
T(ax, W / 2, 380, 'counted down by what the record shows each one lost', size=44, ha='center', color=MUTED)
save4(fig, 'V4_promise')

# ---------------- section 2: the safe choice ----------------
quote('V4_q_incentive', 'The draft-exempt status of the National Guard, as well as other reserve programs, became a major incentive to volunteer for those programs.',
      'The Air Force\'s history of the Air National Guard', GROSS + ', p. 168', size=58)
quote('V4_q_haven', 'draft haven image', 'The Air Guard\'s history: "painful for its leaders"', GROSS + ', p. 168', size=120)
quote('V4_q_havens', 'havens for those who wanted to avoid active military duty — and Vietnam', 'The Army Reserve\'s official history, on 1965-1968', TTC + ', p. 209', size=70)
quote('V4_q_incensed', 'incensed that their sons and husbands were being drafted to risk death in Southeast Asia while men who received drill pay stayed at home',
      'The Air Guard\'s history, on many Americans', GROSS + ', p. 168', size=56)
numcard('V4_n_400000', '400,000', 'Army National Guardsmen, in 3,038 units', 'THE ARMY GUARD\'S PLANNED STRENGTH · FISCAL 1969', NGB69 + ', p. 29')
numcard('V4_n_7040', 'About 7,000', 'Army Guardsmen served in Vietnam', 'BY 30 JUNE 1969', NGB69 + ', p. 12', color=GOLD, sub='2,729 went with their units · 4,311 more were sent as individuals · 7,040 in all')
# 1 in 57: a grid of 57 marks, one lit
for k in (0, 1):
    fig, ax = canvas(); T(ax, W / 2, 900, 'ROUGHLY ONE IN FIFTY-SEVEN', size=34, font=MONO, color=GOLD, ha='center')
    cols = 19; r = 26
    for i in range(57):
        cx = W / 2 - (cols - 1) * 36 + (i % cols) * 72; cy = 720 - (i // cols) * 80
        lit = k == 1 and i == 28
        ax.add_patch(Circle((cx, cy), r, fc=GOLD if lit else '#3A3E3C', ec='none'))
    fit_text(fig, ax, W / 2, 400, 'For every 57 Army Guardsmen, about one served in Vietnam', 50, 1700, ha='center', font=HEAD, weight='bold')
    T(ax, W / 2, 330, 'Planned strength 400,000 · in Vietnam 7,040 · that is about 1 in 57', size=34, ha='center', color=MUTED)
    src(ax, NGB69 + ', pp. 12, 29 · our division'); save4(fig, f'V4_1in57_{k}')

# ---------------- section 3: the call ----------------
numcard('V4_n_pueblo', '23 January 1968', 'North Korea seizes the U.S. spy ship Pueblo', 'THE FIRST SHOCK', TTC + ', p. 210')
numcard('V4_n_tet', 'Less than a week later', 'the Tet Offensive', 'THE SECOND SHOCK', TTC + ', p. 210', color=PAPER)
numcard('V4_n_28', '28 units', 'Air Force Reserve, Air National Guard and Naval Reserve', '25 JANUARY 1968 · CALLED UP BY PRESIDENT JOHNSON', TTC + ', pp. 210-211')
bigtwo('V4_76', '76 units', 'Army Guard and Army Reserve', '20,034', 'men', '11 APRIL 1968 · ANNOUNCED BY THE SECRETARY OF DEFENSE', TTC + ', p. 213', cb=GOLD,
       sub='"not all of whom would go to Vietnam"')
bigtwo('V4_34_12234', '34 units', 'Army National Guard, from 17 states', '12,234', 'Guardsmen', 'THE ARMY GUARD\'S SHARE', APPH, cb=GOLD)
bigtwo('V4_8_4', '8 units', 'Army National Guard', '4 squadrons', 'Air National Guard', 'SENT TO VIETNAM', NGB69 + ', p. 5; ' + GROSS[:24] + '…, p. 175', ca=GOLD, cb=GOLD)

# ---------------- maps ----------------
GEO = '/tmp/claude-0/s/442011283251/scratchpad/geo/'
countries = load_geo(GEO + 'ne_50m_admin_0_countries.geojson')
def ctry(code): return [f for f in countries if f['properties'].get('ADM0_A3') == code or f['properties'].get('adm0_a3') == code]
VN = ctry('VNM'); NB = ctry('LAO') + ctry('KHM') + ctry('THA') + ctry('CHN')
LON0, LON1, LAT0, LAT1 = 102.0, 110.4, 8.4, 17.4
MX0, MY0, MS = 1020, 120, 92   # map placed on the right half: x = MX0 + (lon-LON0)*MS, y = MY0 + (lat-LAT0)*MS
def vxy(lon, lat): return MX0 + (lon - LON0) * MS, MY0 + (lat - LAT0) * MS
def vmap(ax):
    for fs, fc, ec in ((NB, '#1E2122', '#2C3031'), (VN, '#2B3030', '#55605C')):
        for f in fs:
            for poly in polys(f['geometry']):
                pts = [vxy(lo, la) for lo, la in poly[0] if LON0 - 3 < lo < LON1 + 3 and LAT0 - 3 < la < LAT1 + 3]
                if len(pts) > 2: ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=1.4, zorder=1))
    ax.add_patch(Rectangle((0, 0), MX0 - 40, H, fc=BG, ec='none', zorder=2))   # keep the text side clean
    T(ax, vxy(107.3, 9.6)[0], vxy(107.3, 9.6)[1], 'SOUTH VIETNAM', size=22, font=MONO, color='#55605C')
PL = {'Saigon': (106.70, 10.78), 'Long Binh': (106.86, 10.95), 'Bearcat': (107.03, 10.74), 'Kontum': (108.00, 14.35), 'Chu Lai': (108.70, 15.41),
      'Tuy Hoa': (109.30, 13.03), 'Phan Rang': (108.95, 11.63), 'Phu Cat': (109.05, 13.96), 'Bao Loc': (107.81, 11.55), 'Dalat': (108.44, 11.94),
      'Phan Thiet': (108.10, 10.93), 'Phu Loi': (106.68, 11.02), 'Phu Bai': (107.70, 16.40), 'Hue': (107.59, 16.46), 'Da Nang': (108.20, 16.05),
      'Ban Me Thuot': (108.05, 12.67)}
ALLBASES = ['Long Binh', 'Chu Lai', 'Tuy Hoa', 'Phan Rang', 'Phu Cat', 'Bao Loc', 'Phu Loi', 'Phu Bai', 'Ban Me Thuot']
MSRC = 'Map: Natural Earth (public domain) · places approximate · bases from ' + NGB69 + ' and Gross, p. 175'
def mapcard(name, kicker, title, lines, on, ctx=(), dimall=True, labels=None, left=()):
    fig, ax = canvas(); vmap(ax)
    if dimall:
        for p in ALLBASES:
            if p not in on: ax.add_patch(Circle(vxy(*PL[p]), 7, fc='#5A615E', ec='none', zorder=4))
    for p in ctx:
        x, y = vxy(*PL[p]); ax.add_patch(Circle((x, y), 7, fc=PAPER, ec='none', zorder=5))
        T(ax, x + (-16 if p in left else 16), y - 8, p, size=26, color=PAPER, halo=True, ha='right' if p in left else 'left')
    for p in on:
        x, y = vxy(*PL[p]); ax.add_patch(Circle((x, y), 15, fc=GOLD, ec=BG, lw=3, zorder=6))
        lab = (labels or {}).get(p, p)
        lf = PL[p][0] > 108.6 or p in left
        T(ax, x + (-22 if lf else 24), y - 12, lab, size=34, font=HEAD, weight='bold', color=GOLD, ha='right' if lf else 'left', halo=True)
    T(ax, 110, 840, kicker, size=32, font=MONO, color=GOLD)
    fit_text(fig, ax, 110, 720, title, 76, 860, font=HEAD, weight='bold')
    for i, l in enumerate(lines): T(ax, 110, 610 - i * 64, l, size=38, color=PAPER if i == 0 else MUTED)
    src(ax, MSRC); save4(fig, name)

mapcard('V4_map_all', 'WHERE THEY SERVED', 'Eight Army units, four squadrons', ['From the Mekong to Hue', 'Gold: the bases in this video'],
        ['Long Binh', 'Chu Lai', 'Tuy Hoa', 'Phan Rang', 'Phu Cat', 'Bao Loc', 'Phu Loi', 'Phu Bai', 'Ban Me Thuot'], labels={p: '' for p in PL})
mapcard('V4_map_7', 'NUMBER 7 · ALABAMA', 'Long Binh, Bearcat, Kontum', ['The dental clinic at Long Binh', 'A small team at Bearcat', 'Seven weeks of teaching at Kontum'],
        ['Long Binh', 'Bearcat', 'Kontum'], left=('Long Binh',))
mapcard('V4_map_6', 'NUMBER 6 · ILLINOIS', 'Chu Lai', ['Supplying the Americal Division', 'about 25,000 troops', 'along a 90-mile main supply route'], ['Chu Lai'], ctx=('Da Nang',))
mapcard('V4_map_5', 'NUMBER 5 · THE AIR GUARD', 'Tuy Hoa, Phan Rang, Phu Cat', ['Tuy Hoa: New Mexico\'s 188th, New York\'s 136th', 'Phan Rang: Colorado\'s 120th',
        'Phu Cat: Iowa\'s 174th, and the 355th'], ['Tuy Hoa', 'Phan Rang', 'Phu Cat'])
mapcard('V4_map_4', 'NUMBER 4 · INDIANA', 'Long Binh', ['With II Field Force', 'Reconnaissance teams, about', '20 miles north of Saigon'], ['Long Binh'])
mapcard('V4_map_3', 'NUMBER 3 · IDAHO', 'Bao Loc and Highway 20', ['About 100 miles of road, from Dalat', 'The camp near Phan Thiet,', '21 March 1969'],
        ['Bao Loc', 'Phan Thiet'], ctx=('Dalat',), left=('Bao Loc',))
mapcard('V4_map_2', 'NUMBER 2 · NEW HAMPSHIRE', 'Phu Loi', ['Base camp of the battalion', 'Bravo Battery\'s "Jungle Battery"', 'near Phan Rang'], ['Phu Loi', 'Phan Rang'])
mapcard('V4_map_1', 'NUMBER 1 · KENTUCKY', 'Phu Bai', ['Fire bases from just below Hue', 'to Hill 88, on the approach to Da Nang', 'Reinforcing the 101st Airborne'], ['Phu Bai'], ctx=('Hue', 'Da Nang'))

# US map: the 17 states, and the three whose units stayed home
states = [f for f in load_geo(GEO + 'ne_50m_admin_1_states_provinces_lakes.geojson') if f['properties'].get('adm0_a3') == 'USA']
lower = [f for f in states if f['properties'].get('postal') not in ('AK', 'HI')]
hawaii = [f for f in states if f['properties'].get('postal') == 'HI']
allxy = [albers(lon, lat) for f in lower for poly in polys(f['geometry']) for ring in poly[:1] for lon, lat in ring]
xs = [p[0] for p in allxy]; ys = [p[1] for p in allxy]; minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
usc = min(1500 / (maxx - minx), 640 / (maxy - miny)); uox = (W - (maxx - minx) * usc) / 2 + 60; uoy = 250
def us(lon, lat):
    x, y = albers(lon, lat); return uox + (x - minx) * usc, uoy + (y - miny) * usc
def hi(lon, lat): return 170 + (lon + 160.5) * 60, 300 + (lat - 18.8) * 60
STATES17 = {'AL', 'CA', 'FL', 'HI', 'ID', 'IL', 'IN', 'IA', 'KS', 'KY', 'MA', 'MO', 'NH', 'NJ', 'RI', 'TX', 'VT'}
WENT = {'AL', 'ID', 'IL', 'IN', 'KY', 'NH', 'RI', 'VT'}
def usmap(name, kicker, title, color_of, note, s):
    fig, ax = canvas()
    for f in lower + hawaii:
        pc = f['properties'].get('postal'); fc = color_of(pc); proj = hi if pc == 'HI' else us
        for poly in polys(f['geometry']):
            ax.add_patch(Polygon([proj(lo, la) for lo, la in poly[0]], closed=True, fc=fc, ec='#17191A', lw=1.2, zorder=2))
    T(ax, 170, 250, 'HAWAII', size=22, font=MONO, color=MUTED)
    T(ax, W / 2, 960, kicker, size=32, font=MONO, color=GOLD, ha='center')
    T(ax, W / 2, 880, title, size=60, font=HEAD, weight='bold', ha='center')
    T(ax, W / 2, 228, note, size=32, ha='center', color=MUTED)
    src(ax, s + ' · Map: Natural Earth (public domain)'); save4(fig, name)
usmap('V4_us_17', 'MAY 1968', '34 Army Guard units, from 17 states', lambda p: STEEL if p in STATES17 else '#26292A',
      'Grey: a state with a unit called up', APPH)
usmap('V4_us_went', 'MAY 1968', 'Eight of the units went to Vietnam', lambda p: GOLD if p in WENT else (STEEL if p in STATES17 else '#26292A'),
      'Gold: a state whose unit went  ·  Grey: called up, stayed in the U.S.', APPH)
usmap('V4_us_stayed', 'THE UNITS THAT STAYED HOME', 'Kansas, Hawaii, Iowa', lambda p: RED if p in ('KS', 'HI', 'IA') else (STEEL if p in STATES17 else '#26292A'),
      'Their brigades and battalions never left the United States', APPH)

# ---------------- unit facts ----------------
numcard('V4_n_first', '27 August 1968', 'the first mobilized Army Guard unit to reach Vietnam', 'ALABAMA · 650TH MEDICAL DETACHMENT (DENTAL)', NGB69 + ', p. 11')
quote('V4_q_kontum', 'taught two Montagnard youths and one Vietnamese girl to perform emergency dental care', 'One of the detachment\'s dental officers, at Kontum', NGB69 + ', p. 11', size=66)
numcard('V4_n_25000', '25,000', 'troops supplied along a 90-mile main supply route', 'ILLINOIS · 126TH COMPOSITE SERVICE COMPANY', NGB69 + ', p. 12',
        sub='and about three-fourths of the bulk fuel in the Americal area')
quote('V4_q_ambush', 'Twice, they had been ambushed, resulting in one man killed and two wounded.', 'The Guard Bureau, on the Illinois company', NGB69 + ', p. 12', size=70)
bigtwo('V4_af_flight', 'About 21', 'F-100s per squadron', '11,000', 'miles, with 11 or 12 air refuellings', 'THE FLIGHT TO VIETNAM', NGB69 + ', p. 14')
numcard('V4_n_355', '85%', 'of the active 355th Squadron were Air Guardsmen', 'A FIFTH SQUADRON', GROSS + ', p. 175; ' + NGB69[:44] + ', p. 14', color=GOLD)
bigtwo('V4_af_sorties', '24,124', 'combat sorties', '38,614', 'combat hours', 'THE FOUR AIR GUARD SQUADRONS · JUNE 1968 - APRIL 1969', GROSS + ', p. 175', ca=GOLD)
fig, ax = canvas(); T(ax, W / 2, 860, 'AIR GUARD COMBAT LOSSES', size=34, font=MONO, color=GOLD, ha='center')
for i, (big, lab) in enumerate((('7', 'pilots'), ('1', 'intelligence officer, flying as an observer'), ('14', 'aircraft'))):
    x = W / 2 - 560 + i * 560
    T(ax, x, 560, big, size=170, font=HEAD, weight='bold', ha='center', color=PAPER if i < 2 else MUTED)
    for j, l in enumerate(textwrap.wrap(lab, 22)): T(ax, x, 470 - j * 50, l, size=40, ha='center', color=MUTED)
src(ax, GROSS + ', p. 176'); save4(fig, 'V4_af_losses')
quote('V4_q_brown', 'Those were the five best F-100 squadrons in the field. The aircrews were a little older, but they were more experienced.',
      'Gen. George S. Brown, to the Senate, 1973', GROSS + ', p. 176', size=64)
quote('V4_q_perse', 'the only combat unit per se of our mobilized units assigned to Vietnam', 'The Guard Bureau, on Indiana\'s Company D', NGB69 + ', p. 13', size=70)
bigtwo('V4_rangers_ready', '100%', 'airborne-qualified', '97%', 'had the Jungle Expert patch', 'INDIANA · COMPANY D (RANGER), BEFORE VIETNAM', NGB69 + ', p. 13', cb=GOLD)
bigtwo('V4_rangers_teams', '544', 'teams put into the field', '91', 'contacts with the enemy, with firefights', 'BY MID-JUNE 1969', NGB69 + ', p. 13', ca=GOLD)
numcard('V4_n_64', '64', 'Purple Hearts', 'INDIANA · COMPANY D (RANGER)', NGB69 + ', p. 13', color=GOLD, sub='the first Army Guard unit since Korea to carry the Combat Infantry Streamer')
quote('V4_q_elephant', 'to be charged by an elephant', 'The Guard Bureau: Company D, "the only unit in Vietnam"', NGB69 + ', p. 13', size=100)
numcard('V4_n_hwy20', '100 miles', 'of National Highway 20, from Dalat', 'IDAHO · 116TH ENGINEER BATTALION', NGB69 + ', p. 12', sub='to upgrade, and keep open')
numcard('V4_n_phanthiet', '21 March 1969', '17 engineers at an advisory camp near Phan Thiet', 'ONE NIGHT', NGB69 + ', p. 12')
bigtwo('V4_phanthiet', '110', 'enemy killed, by the report\'s count', '16 of 17', 'engineers wounded', 'AFTER THE BATTLE', NGB69 + ', p. 12', cb=GOLD)
numcard('V4_n_79', '79', 'Purple Hearts', 'IDAHO · 116TH ENGINEER BATTALION', NGB69 + ', p. 12', color=GOLD)
bigtwo('V4_nh_485', '506', 'men activated', '485', 'went to Vietnam with the battalion', 'NEW HAMPSHIRE · 3RD BATTALION, 197TH ARTILLERY', NGB69 + ', p. 12', cb=GOLD)
numcard('V4_n_firstround', '10 October 1968', 'Bravo Battery fires the battalion\'s first round', 'PHU LOI', NGB69 + ', p. 12', sub='By 13 October, five months to the day after activation, "the entire Battalion was operational"')
quote('V4_q_jungle', 'Don\'t look for it in a TOE. This is the only place you will find it.', 'The sign at the "Jungle Battery," near Phan Rang', NGB69 + ', p. 13', size=74,
      sub='TOE: Table of Organization and Equipment')
numcard('V4_n_26aug', '26 August 1969', 'the battalion\'s worst day', 'NEW HAMPSHIRE · ALPHA BATTERY', DCAS, color=PAPER)
numcard('V4_n_19jun', '19 June 1969', 'Firebase Tomahawk is attacked', 'KENTUCKY · CHARLIE BATTERY', DCAS + '; Kentucky National Guard', color=PAPER)
fig, ax = canvas(); T(ax, W / 2, 900, 'FIREBASE TOMAHAWK · 19 JUNE 1969', size=34, font=MONO, color=GOLD, ha='center')
for x, who, big, l1, l2, c in ((W / 2 - 420, 'THE NATIONAL ARCHIVES FILE', '7', 'men of Charlie Battery', 'killed that day', PAPER),
                               (W / 2 + 420, 'THE KENTUCKY NATIONAL GUARD', '9', 'men of Battery C', 'killed', GOLD)):
    T(ax, x, 780, who, size=30, font=MONO, color=MUTED, ha='center')
    T(ax, x, 560, big, size=200, font=HEAD, weight='bold', ha='center', color=c)
    T(ax, x, 470, l1, size=44, ha='center'); T(ax, x, 415, l2, size=44, ha='center')
T(ax, W / 2, 300, 'In the file: 4 Kentucky Guardsmen, and 3 soldiers serving in the battery from outside the Guard', size=34, ha='center', color=MUTED)
src(ax, DCAS + '; Kentucky National Guard history'); save4(fig, 'V4_ky_7_9')
quote('V4_q_infusion', 'personnel are transferred into and out of units to provide staggered dates for reassignment of individuals back to the United States', 'The infusion policy, in the Guard Bureau\'s words', NGB69 + ', p. 12', size=60)
fig, ax = canvas(); T(ax, W / 2, 760, 'VIETNAM VETERANS MEMORIAL', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 560, 'Panel 19 West', size=150, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 480, 220)
T(ax, W / 2, 400, 'Five New Hampshire Guardsmen, Alpha Battery, 26 August 1969', size=40, ha='center', color=MUTED); src(ax, DCAS); save4(fig, 'V4_panel_19w')
fig, ax = canvas(); T(ax, W / 2, 760, 'VIETNAM VETERANS MEMORIAL', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 560, 'Panel 22 West', size=150, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 480, 220)
T(ax, W / 2, 400, 'The seven men of Charlie Battery, 19 June 1969', size=40, ha='center', color=MUTED); src(ax, DCAS); save4(fig, 'V4_panel_22w')

# ---------------- the Archives file: rows, without names ----------------
rows = list(csv.DictReader(open('/home/user/Demo-Channel/research/data/dcas_guard_deaths_vietnam.csv')))
def d8(s): return f'{int(s[6:8])} {["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][int(s[4:6]) - 1]} {s[:4]}'
COMP = {'National Guard': 'NATIONAL GUARD', 'Regular': 'REGULAR', 'Selective Service': 'DRAFTED', 'Reserve': 'RESERVE'}
def records(name, title, sel, note, hi_guard=True):
    fig, ax = canvas(); T(ax, 110, 960, 'NATIONAL ARCHIVES · VIETNAM CONFLICT EXTRACT DATA FILE', size=28, font=MONO, color=GOLD)
    T(ax, 110, 890, title, size=50, font=HEAD, weight='bold')
    cols = [(110, 'DATE'), (420, 'UNIT IN THE FILE'), (1080, 'HOME'), (1200, 'COMPONENT'), (1520, 'WALL PANEL')]
    for x, h in cols: T(ax, x, 815, h, size=22, font=MONO, color=MUTED)
    ax.plot([110, 1810], [800, 800], color='#3A3E3C', lw=2)
    step = min(64, 520 / max(len(sel), 1))
    for i, r in enumerate(sel):
        y = 750 - i * step; g = r['component'] == 'National Guard'
        c = PAPER if (g or not hi_guard) else MUTED; sz = 28 if step >= 56 else 24
        unit = re.sub(r'\s*\b[A-Z]\d{4,}\w*', '', r['unit']) or '(no unit recorded)'   # drop a stray code printed inside one unit field
        for x, v in ((110, d8(r['death_date'])), (420, unit[:34]), (1080, r['home_state']), (1200, COMP[r['component']]), (1520, r['wall_panel_line'].split()[0] if r['wall_panel_line'] else '')):
            T(ax, x, y, v, size=sz, font=MONO, color=GOLD if (x == 1200 and g) else c)
    T(ax, 110, 250, note, size=32, color=MUTED)
    src(ax, DCAS); save4(fig, name)
def sel(**kw):
    out = [r for r in rows if all((v(r[k]) if callable(v) else r[k] == v) for k, v in kw.items())]
    return sorted(out, key=lambda r: (r['death_date'], r['component'] != 'National Guard'))
records('V4_rec_nm', 'New Mexico Air National Guard', sel(home_state='NM', service='AIR FORCE'),
        'Two from the 188th, 4 January 1969, recorded "declared dead". Rank and names are left out.')
records('V4_rec_in', 'Indiana Army National Guard', sel(home_state='IN', component='National Guard'),
        'The file prints "92 FIELD FORCE": II Field Force, where Company D served.')
records('V4_rec_id', '116th Engineer Battalion (Idaho)', sel(unit=lambda u: '116 ENG BN' in u),
        'Four coded National Guard, from Idaho; two soldiers from outside the Guard.')
records('V4_rec_nh', '3rd Battalion, 197th Artillery: 26 August 1969', sel(death_date='19690826', unit=lambda u: '197 ARTY' in u),
        'All five coded National Guard, all from New Hampshire. Cause recorded: grenade.')
records('V4_rec_ky', 'Charlie Battery, 2nd Battalion, 138th Artillery: 19 June 1969', sel(death_date='19690619', unit=lambda u: 'C BTRY 2 BN 138' in u),
        'Four Kentucky Guardsmen; three soldiers serving in the battery from outside the Guard.')
numcard('V4_n_al_0', '0', 'deaths in the 650th Medical Detachment', 'THE NATIONAL ARCHIVES CASUALTY FILE', DCAS, color=PAPER, sub='The file lists none for this unit')
numcard('V4_n_97', '97', 'of the war\'s 58,220 dead are coded National Guard', 'THE NATIONAL ARCHIVES CASUALTY FILE', DCAS, color=GOLD,
        sub='80 hostile deaths, 17 non-hostile · 78 of the 97 in 1969')

# the twist: Army Guard deaths by home state
cnt = collections.Counter(r['home_state'] for r in rows if r['component'] == 'National Guard' and r['service'] == 'ARMY')
NAMES = {'KS': 'Kansas', 'HI': 'Hawaii', 'KY': 'Kentucky', 'IA': 'Iowa', 'CA': 'California', 'NH': 'New Hampshire', 'ID': 'Idaho', 'IN': 'Indiana'}
top = [s for s, _ in cnt.most_common() if s in NAMES][:8]
for k in (0, 1):
    fig, ax = canvas(); T(ax, 160, 960, 'ARMY NATIONAL GUARD DEATHS IN THE ARCHIVES FILE, BY HOME STATE', size=30, font=MONO, color=GOLD)
    n = len(top); gap = 78; y0 = 860
    for i, s in enumerate(top):
        y = y0 - i * gap; v = cnt[s]; went = s in WENT; c = GOLD if went else RED
        dim = k == 0 and s not in ('KS', 'HI', 'IA')
        L = 1000 * v / 25
        ax.add_patch(Rectangle((560, y - 26), L, 58, color=c, lw=0, alpha=0.3 if dim else 1))
        T(ax, 520, y - 10, NAMES[s], size=38, ha='right', weight='bold', color=MUTED if dim else PAPER)
        T(ax, 560 + L + 20, y - 12, str(v), size=44, font=HEAD, weight='bold', color=MUTED if dim else PAPER)
    ax.add_patch(Rectangle((560, 222), 34, 34, color=RED, lw=0)); T(ax, 610, 228, 'no unit from this state went to Vietnam', size=30, color=PAPER)
    ax.add_patch(Rectangle((1240, 222), 34, 34, color=GOLD, lw=0)); T(ax, 1290, 228, 'this state\'s unit went', size=30, color=PAPER)
    src(ax, DCAS + ' · ' + APPH); save4(fig, f'V4_states_{k}')
bigtwo('V4_kansas_hawaii', '3,424', 'Kansans in the 69th Infantry Brigade · stayed at Fort Carson', '2,978', 'Hawaii Guardsmen · stayed at Schofield Barracks', 'CALLED UP, AND KEPT AT HOME',
       APPH, cb=PAPER)
numcard('V4_n_4311', '4,311', 'Guardsmen sent to Vietnam as replacements, from units that stayed home', 'BY 30 JUNE 1969', NGB69 + ', p. 12', color=GOLD)
numcard('V4_n_strangers', '101st · 1st Cav · 25th · 1st · 9th · Americal', 'the active Army divisions their dead served with, in the file', 'KANSAS, HAWAII AND IOWA GUARDSMEN', DCAS, color=PAPER)

# ---------------- ending ----------------
numcard('V4_n_12dec', '12 December 1969', 'the last mobilized Army Guard units come home', 'COMING HOME', NGB70 + ', p. 11', sub='16 December: President Nixon signs a proclamation of thanks at the White House')
bigtwo('V4_medals', 'About 55', 'Silver Stars', '681', 'Purple Hearts', 'ARMY GUARDSMEN IN VIETNAM', NGB70 + ', p. 11', ca=GOLD, cb=GOLD)
fig, ax = canvas(); T(ax, W / 2, 640, 'THE SAFE CHOICE', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 500, 'For almost everyone.', size=120, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 430, 220)
T(ax, W / 2, 340, 'For these men, it ended in the spring of 1968.', size=44, ha='center', color=MUTED); save4(fig, 'V4_safe_end')
# the numbered question, revealed one line at a time, then with the ask
for k in range(1, 9):
    fig, ax = canvas(); T(ax, 160, 970, 'WHICH UNIT? TELL US THE NUMBER IN THE COMMENTS', size=32, font=MONO, color=GOLD)
    for i, n in enumerate(range(7, 0, -1)):
        y = 880 - i * 92; on = i < k
        T(ax, 200, y, f'{n}', size=60, font=HEAD, weight='bold', color=GOLD if on else '#2E3231')
        T(ax, 300, y, SHORT[n], size=54, font=HEAD, weight='bold', color=PAPER if on else '#2E3231')
        if on: T(ax, 1250, y + 4, UNITS[7 - n][1], size=28, color=MUTED)
    if k == 8: T(ax, 200, 236, '…or a Guardsman sent over on your own?  We read every comment.', size=40, color=PAPER, font=HEAD, weight='bold')
    save4(fig, f'V4_question_{k}')
# end-screen overlays (the last 20 seconds sit under YouTube's end screen)
fig, ax = canvas(True)
T(ax, W / 2, 930, 'From the record. If that was your era, help us get it right.', size=40, ha='center', color='#D8D2C4', halo=True)
save4(fig, 'V4_end_overlay', True)
def top_banner(name, kicker, text, pill=None):
    """End-screen overlays sit along the top, so the middle stays clear for YouTube's end-screen elements."""
    fig, ax = canvas(True)
    panel(ax, 260, 900, 1400, 140, alpha=0.72)
    x = 310
    if pill:
        ax.add_patch(FancyBboxPatch((x, 925), 330, 90, boxstyle='round,pad=0,rounding_size=45', fc='#C4302B', ec='none'))
        T(ax, x + 165, 955, pill, size=40, font=HEAD, weight='bold', ha='center', color='#FFFFFF'); x += 370
    T(ax, x, 985, kicker, size=26, font=MONO, color=GOLD)
    fit_text(fig, ax, x, 930, text, 46, 1610 - x, font=HEAD, weight='bold')
    save4(fig, name, True)
top_banner('V4_end_sub', 'IF YOU WATCHED TO HERE', 'Subscribe, and tap the bell', pill='SUBSCRIBE')
top_banner('V4_end_like', 'IF THIS TOLD YOU SOMETHING NEW', 'A like helps it reach more people who served')
top_banner('V4_end_next', 'NEXT', 'One night at an air base in Thailand, hour by hour')
print(len(made), 'graphics')
