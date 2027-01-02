# Video 6 graphics. Every number and quote comes from research/VIDEO6_FACTS.md (read from the page images of the
# Air Force's official history and two Air Force reports). Burned-in captions sit 95-200 px above the bottom edge, so nothing important is drawn there.
import sys, os, textwrap, json, math
sys.path.insert(0, '/home/user/Demo-Channel/production/tools/graphics')
import gfx
from gfx import *  # canvas, T, rule, palette, fonts, W, H, Rectangle, FancyBboxPatch, plt
from matplotlib.patches import Polygon as Pg, Circle
OUT5 = '/home/user/Demo-Channel/production/video6/graphics'; os.makedirs(OUT5, exist_ok=True)
RED = '#D2673F'; STEEL = '#6F7A86'
made = []
def save5(fig, name, transparent=False):
    p = os.path.join(OUT5, name + '.png')
    fig.savefig(p, dpi=100, transparent=transparent, facecolor=None if transparent else BG)
    plt.close(fig); made.append(name); return p
def src(ax, s): T(ax, 80, 48, 'Source: ' + s, size=22, font=MONO, color=MUTED)
U = 'Project CHECO, "Attack on Udorn" (HQ PACAF, 1968)'
B = 'Project CHECO, "Base Defense in Thailand" (HQ PACAF, 1973)'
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
    src(ax, s); save5(fig, name)
def bigtwo(name, a, al, b, bl, top, s, ca=PAPER, cb=PAPER, sub=None):
    fig, ax = canvas(); T(ax, W / 2, 860, top, size=34, font=MONO, color=GOLD, ha='center')
    fit_text(fig, ax, W / 2 - 420, 580, a, 160, 760, font=HEAD, weight='bold', ha='center', color=ca); fit_text(fig, ax, W / 2 - 420, 490, al, 40, 780, ha='center', color=MUTED)
    fit_text(fig, ax, W / 2 + 420, 580, b, 160, 760, font=HEAD, weight='bold', ha='center', color=cb); fit_text(fig, ax, W / 2 + 420, 490, bl, 40, 780, ha='center', color=MUTED)
    if sub: fit_text(fig, ax, W / 2, 330, sub, 38, 1700, ha='center', color=MUTED)
    src(ax, s); save5(fig, name)
def quote(name, q, who, s, size=72, sub=None):
    fig, ax = canvas()
    lines = textwrap.wrap('“' + q + '”', width=int(1500 / (size * 0.42)))
    y0 = 600 + (len(lines) - 1) * size * 0.62
    for i, l in enumerate(lines): T(ax, W / 2, y0 - i * size * 1.25, l, size=size, font=HEAD, weight='bold', style='italic', ha='center')
    yb = y0 - len(lines) * size * 1.25 - 30; rule(ax, W / 2 - 100, yb + 20, 200)
    T(ax, W / 2, yb - 50, who, size=36, ha='center', color=MUTED)
    if sub: T(ax, W / 2, yb - 130, sub, size=44, ha='center', color=GOLD, font=HEAD, weight='bold')
    src(ax, s); save5(fig, name)
def listcard(name, top, rows, s, title=None):
    """rows: (big, small, color) lines, left-aligned in a block."""
    fig, ax = canvas(); T(ax, W / 2, 900, top, size=34, font=MONO, color=GOLD, ha='center')
    y = 760 if not title else 620
    if title: fit_text(fig, ax, W / 2, 770, title, 100, 1700, font=HEAD, weight='bold', ha='center', color=GOLD)
    for big, small, col in rows:
        T(ax, W / 2, y, big, size=64, font=HEAD, weight='bold', color=col, ha='center')
        if small: T(ax, W / 2, y - 56, small, size=34, color=MUTED, ha='center')
        y -= 150 if small else 105
    src(ax, s); save5(fig, name)
def tag(name, text, color=PAPER):
    fig, ax = canvas(True)
    t = T(ax, 0, 973, text, size=34, font=HEAD, weight='bold', color=color); fig.canvas.draw()
    w = t.get_window_extent(fig.canvas.get_renderer()).width + 60; t.set_x(110)
    ax.add_patch(FancyBboxPatch((80, 950), w, 70, boxstyle='round,pad=0,rounding_size=8', fc='#000000', ec=color, lw=3, alpha=0.7))
    save5(fig, name, True)
def panel(ax, x, y, w, h, alpha=0.62):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=14', fc='#0B0C0C', ec='none', alpha=alpha))
def fact_ov(name, kicker, big, line=None, s=None, bigsize=150, color=PAPER):
    fig, ax = canvas(True)
    panel(ax, 70, 300, 900, 560)
    T(ax, 120, 780, kicker, size=32, font=MONO, color=GOLD)
    fit_text(fig, ax, 120, 590, big, bigsize, 820, font=HEAD, weight='bold', color=color)
    if line:
        for i, l in enumerate(textwrap.wrap(line, 34, break_on_hyphens=False)[:3]): T(ax, 120, 500 - i * 56, l, size=44, color=PAPER)
    if s: T(ax, 120, 326, s, size=22, font=MONO, color='#B9B4A8')
    save5(fig, name, True)

GEO = json.load(open('/tmp/claude-0/s/442011283251/scratchpad/geo/ne_50m_admin_0_countries.geojson'))
LON0, LON1, LAT0, LAT1 = 96.6, 108.6, 5.8, 21.2; KX = math.cos(math.radians(14))
LL = {'Udorn': (17.3833, 102.8), 'Ubon': (15.25, 104.8667), 'Korat': (14.9333, 102.0833), 'Takhli': (15.2833, 100.3),
      'Nakhon Phanom': (17.3833, 104.65), 'U-Tapao': (12.6833, 101.0167), 'Bangkok': (13.7563, 100.5018)}
NUM = {'Udorn': 1, 'Ubon': 2, 'Korat': 3, 'Takhli': 4, 'Nakhon Phanom': 5, 'U-Tapao': 6}
def proj(lon, lat):
    sx = 1000 / ((LON1 - LON0) * KX); sy = 1000 / (LAT1 - LAT0); s = min(sx, sy)
    return 200 + (lon - LON0) * KX * s, 40 + (lat - LAT0) * s
def draw_map(ax, hi=(), numbered=False, show=None):
    for f in GEO['features']:
        nm = f['properties'].get('NAME')
        if nm not in ('Thailand', 'Laos', 'Cambodia', 'Vietnam', 'Myanmar', 'Malaysia', 'China'): continue
        geom = f['geometry']; ps = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
        for poly in ps:
            ax.add_patch(Pg([proj(x, y) for x, y in poly[0]], closed=True, facecolor='#59634F' if nm == 'Thailand' else '#3A4136', edgecolor='#1E221E', lw=1.5, zorder=1))
    for t, lon, lat in (('BURMA', 97.6, 19.6), ('LAOS', 103.2, 19.7), ('CAMBODIA', 104.6, 12.9), ('N. VIETNAM', 105.3, 20.6),
                        ('S. VIETNAM', 106.9, 12.0), ('THAILAND', 99.0, 18.7)):
        x, y = proj(lon, lat); T(ax, x, y, t, size=26 if t != 'THAILAND' else 30, font=MONO if t != 'THAILAND' else HEAD,
                                 color='#9AA08F' if t != 'THAILAND' else '#C9CCB8', ha='center', weight='bold' if t == 'THAILAND' else 'regular')
    bx, by = proj(*LL['Bangkok'][::-1]); ax.add_patch(Circle((bx, by), 8, color=PAPER, zorder=6)); T(ax, bx - 16, by - 8, 'Bangkok', size=24, ha='right', halo=True)
    for name in NUM:
        if show is not None and name not in show: continue
        x, y = proj(*LL[name][::-1]); h = name in hi
        col = GOLD if h else PAPER
        ax.add_patch(Circle((x, y), 26 if h else 14, color=col, alpha=0.25, zorder=5, lw=0))
        ax.add_patch(Circle((x, y), 12 if h else 9, facecolor=col, edgecolor='#1E221E', lw=2, zorder=6))
        dx, ha = (24, 'left') if name not in ('Takhli', 'Udorn') else (-24, 'right')
        dy = -40 if name == 'Korat' else -9
        lab = (f'{NUM[name]}  ' if numbered else '') + name
        T(ax, x + dx, y + dy, lab, size=34 if h else 28, weight='bold', color=col, ha=ha, halo=True)
def side(ax, lines, top=900):
    y = top
    for txt, size, col, font in lines:
        T(ax, 1290, y, txt, size=size, color=col, font=font, weight='bold' if size > 40 else 'regular'); y -= size * 1.35 + 18

F = 'Fox, "Air Base Defense in the Republic of Vietnam" (1979)'
# ---------------- film labels: every film shot says what it is and where it was filmed ----------------
tag('LABEL_dogs', 'U.S. AIR FORCE FILM · SENTRY DOGS IN SOUTH VIETNAM, 1968')
tag('LABEL_tsnterm', 'U.S. AIR FORCE FILM · TAN SON NHUT, SOUTH VIETNAM, 1968')
tag('LABEL_dogmap', 'MAP FROM THE AIR FORCE FILM · SOUTH VIETNAM, 1968')
tag('LABEL_tsn66', 'U.S. AIR FORCE FILM · AIR POLICE SWEEP AFTER THE ATTACK · TAN SON NHUT, DECEMBER 1966')
tag('LABEL_grissom', 'U.S. AIR FORCE FILM · SENTRY DOGS AT GRISSOM AFB, INDIANA, 1968')
tag('LABEL_b52', 'DOD FILM · B-52s AT U-TAPAO, THAILAND, 1970 · NOT THE NIGHT OF THE ATTACK')
tag('LABEL_utair', 'DOD FILM · U-TAPAO, THAILAND, FROM THE AIR, 1970')
tag('LABEL_udorn_not', 'U.S. AIR FORCE FILM · UDORN, AUGUST 1967 · NOT FILM OF THE ATTACK')
tag('LABEL_takhli', 'U.S. AIR FORCE FILM · TAKHLI, THAILAND, 1967')

# ---------------- section 1 ----------------
fact_ov('V6_ov_time', 'U-TAPAO, THAILAND · 10 JANUARY 1972', '2:22 a.m.', 'A sentry dog handler and his dog, in the dark', 'Base Defense in Thailand, PDF p. 36', bigsize=170)
fact_ov('V6_ov_15ft', 'HIS DOG ALERTED', '15 feet', 'to three men who had already come through the fence', 'Base Defense in Thailand, PDF p. 36', bigsize=190, color=GOLD)
fig, ax = canvas(); T(ax, W / 2, 640, 'YOU ARE WATCHING', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 500, 'OLIVE DRAB YEARS', size=130, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 430, 220)
T(ax, W / 2, 350, 'Service in the 1960s, from the record', size=44, ha='center', color=MUTED); save5(fig, 'V6_brand')
fig, ax = canvas(); T(ax, W / 2, 760, 'TODAY', size=36, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 580, "The Air Force's sentry dogs", size=116, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 510, 220)
T(ax, W / 2, 420, 'where they came from, how they lived, and what happened to them', size=44, ha='center', color=PAPER)
T(ax, W / 2, 340, "all of it from the Air Force's own records", size=38, ha='center', color=MUTED); save5(fig, 'V6_promise')

# ---------------- section 2 ----------------
bigtwo('V6_two_dogs', 'Scout dogs', 'the Army, out in front of the infantry', 'Sentry dogs', 'the Air Force, guarding the air bases', 'TWO DIFFERENT STORIES',
       'The Air Force as the one service that trained sentry dogs: ' + F + ', PDF p. 115', ca=MUTED, cb=GOLD)
numcard('V6_n_1965', 'July 1965', 'the first sentry dog teams leave for South Vietnam', 'LACKLAND AFB, TEXAS', F + ', PDF p. 115', color=GOLD)
VLL = {'Tan Son Nhut': (10.818, 106.652), 'Bien Hoa': (10.976, 106.818), 'Da Nang': (16.044, 108.199), 'Phu Cat': (13.955, 109.042),
       'Phan Rang': (11.633, 108.952), 'Saigon': (10.78, 106.70)}
VL0, VL1, VA0, VA1 = 101.8, 111.2, 8.2, 18.6
def vproj(lon, lat):
    s = min(1000 / ((VL1 - VL0) * KX), 1000 / (VA1 - VA0)); return 260 + (lon - VL0) * KX * s, 40 + (lat - VA0) * s
def svn_map(ax, names, hi=(), note=None):
    for f in GEO['features']:
        nm = f['properties'].get('NAME')
        if nm not in ('Thailand', 'Laos', 'Cambodia', 'Vietnam', 'China'): continue
        geom = f['geometry']; ps = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
        for poly in ps:
            ax.add_patch(Pg([vproj(x, y) for x, y in poly[0]], closed=True, facecolor='#59634F' if nm == 'Vietnam' else '#3A4136', edgecolor='#1E221E', lw=1.5, zorder=1))
    for t, lon, lat in (('LAOS', 104.4, 17.2), ('CAMBODIA', 104.9, 12.8), ('THAILAND', 102.9, 15.3), ('SOUTH VIETNAM', 107.3, 13.3)):
        x, y = vproj(lon, lat); T(ax, x, y, t, size=26, font=MONO, color='#9AA08F', ha='center')
    OFF = {'Tan Son Nhut': (-24, -30, 'right'), 'Bien Hoa': (24, 14, 'left'), 'Da Nang': (-24, -9, 'right'), 'Phu Cat': (-24, -9, 'right'), 'Phan Rang': (-24, -9, 'right')}
    for n in names:
        x, y = vproj(*VLL[n][::-1]); h = n in hi; col = GOLD if h else PAPER
        ax.add_patch(Circle((x, y), 24 if h else 14, color=col, alpha=0.25, zorder=5, lw=0)); ax.add_patch(Circle((x, y), 11, facecolor=col, edgecolor='#1E221E', lw=2, zorder=6))
        dx, dy, ha = OFF[n]; T(ax, x + dx, y + dy, n, size=34 if h else 28, weight='bold', color=col, ha=ha, halo=True)
fig, ax = canvas(); svn_map(ax, ['Tan Son Nhut', 'Bien Hoa', 'Da Nang'], hi=('Tan Son Nhut', 'Bien Hoa', 'Da Nang'))
side(ax, [('JULY 1965 · FOR 120 DAYS', 30, GOLD, MONO), ('40 handlers', 60, PAPER, HEAD), ('40 sentry dogs', 60, PAPER, HEAD),
          ('to three air bases', 36, MUTED, BODY)], top=860)
src(ax, 'Natural Earth (public domain); ' + F + ', PDF p. 115'); save5(fig, 'V6_map_1965')

# ---------------- section 3 ----------------
bigtwo('V6_types', 'Sentry dog', 'alerts on the leash; attacks at once when let off', 'Patrol dog', 'far more obedience; attacks only on command',
       'TWO KINDS OF TRAINING', 'Base Defense in Thailand (1973), PDF p. 48', cb=GOLD)
numcard('V6_n_476', '476', 'Air Force sentry dogs in South Vietnam, the most at any time', 'JANUARY 1967', F + ', PDF p. 117', color=GOLD)
DOGS = {'Korat': '63', 'U-Tapao': '49', 'Takhli': '22'}
for k in range(3):
    fig, ax = canvas(); show = ['Udorn', 'Ubon', 'Korat', 'Takhli', 'Nakhon Phanom', 'U-Tapao']
    hi = {0: (), 1: ('Korat', 'U-Tapao'), 2: ('Takhli',)}[k]; draw_map(ax, hi=hi, show=show)
    rows = [('SENTRY DOGS AT THE THAI BASES', 28, GOLD, MONO), ('', 6, PAPER, BODY), ('50 to 60', 64, PAPER, HEAD), ('at each base', 36, PAPER, BODY)]
    if k >= 1: rows += [('Korat 63', 56, GOLD if k == 1 else PAPER, HEAD), ('U-Tapao 49', 56, GOLD if k == 1 else PAPER, HEAD)]
    if k == 2: rows += [('Takhli 22', 56, GOLD, HEAD), ('all handled by security police', 30, GOLD, BODY)]
    side(ax, rows, top=900)
    src(ax, 'Natural Earth (public domain); Base Defense in Thailand (1973), PDF pp. 47, 61, 69, 86'); save5(fig, f'V6_map_dogs_{k}')
numcard('V6_n_4in10', '4 in 10', 'dog handlers were Thai Security Guards', 'EVERY BASE BUT TAKHLI', 'Base Defense in Thailand (1973), PDF p. 47 ("60 percent SP/40 percent TSG")', color=GOLD)

# ---------------- section 4 ----------------
numcard('V6_n_5nkp', '5 dogs', 'died of leptospirosis at Nakhon Phanom', 'EARLY 1972', 'Base Defense in Thailand (1973), PDF p. 47', color=GOLD)

# ---------------- section 5 ----------------
quote('V6_q_respected', 'very intelligent and were to be respected', 'What a captured sapper said his commander told them about the dogs', F + ', PDF p. 118', size=80)
quote('V6_q_lie_0', 'lie down immediately', 'The order, if a sapper heard or saw a dog', F + ', PDF p. 118', size=96)
quote('V6_q_lie_1', 'lie down immediately, hold his breath, and remain motionless until the dog left', 'The order, if a sapper heard or saw a dog', F + ', PDF p. 118', size=76)

# ---------------- section 6 ----------------
fig, ax = canvas(); T(ax, W / 2, 900, 'AREAS PATROLLED BY THE DOGS · SOUTH VIETNAM', size=32, font=MONO, color=GOLD, ha='center')
x0, x1, y = 280, 1640, 560; ax.plot([x0, x1], [y, y], color=GOLD, lw=8)
for x, t, d in ((x0, 'July 1965', 'the first teams arrive'), (x1, '4 December 1966', 'Tan Son Nhut')):
    ax.add_patch(Circle((x, y), 20, color=GOLD, zorder=4)); T(ax, x, y + 70, t, size=52, font=HEAD, weight='bold', ha='center'); T(ax, x, y - 80, d, size=34, ha='center', color=MUTED)
T(ax, W / 2, y + 150, 'No known enemy got through', size=64, font=HEAD, weight='bold', ha='center', color=PAPER)
T(ax, W / 2, 300, 'almost a year and a half', size=44, ha='center', color=GOLD); src(ax, F + ', PDF p. 119'); save5(fig, 'V6_span')
fact_ov('V6_ov_tsn', 'TAN SON NHUT · SOUTH VIETNAM', '4 Dec 1966', 'Sappers slipped past one sentry dog post', 'Air Base Defense in the RVN, PDF p. 119', bigsize=150, color=GOLD)
fig, ax = canvas(); T(ax, W / 2, 800, 'THE DOG WHO WAS WOUNDED', size=36, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 560, 'Nemo', size=230, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 470, 220)
T(ax, W / 2, 390, 'Tan Son Nhut, 4 December 1966', size=46, ha='center', color=PAPER); src(ax, F + ', PDF p. 119'); save5(fig, 'V6_nemo')
fig, ax = canvas(); T(ax, W / 2, 800, 'NEMO, AFTER JULY 1967', size=36, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 580, 'Never stood guard again', size=100, font=HEAD, weight='bold', ha='center')
T(ax, W / 2, 450, 'He became a recruiter', size=80, font=HEAD, weight='bold', ha='center', color=GOLD); rule(ax, W / 2 - 100, 390, 200)
T(ax, W / 2, 320, 'Lackland AFB, Texas', size=40, ha='center', color=MUTED); src(ax, F + ', PDF p. 119'); save5(fig, 'V6_nemo_2')

# ---------------- section 7 ----------------
fig, ax = canvas(); T(ax, W / 2, 900, 'OUR LAST VIDEO', size=36, font=MONO, color=GOLD, ha='center')
th = plt.imread('/home/user/Demo-Channel/production/VIDEO5_THUMBNAIL_B.jpg'); ax.imshow(th, extent=(W / 2 - 480, W / 2 + 480, 290, 830), zorder=3)
ax.add_patch(Rectangle((W / 2 - 480, 290), 960, 540, fill=False, ec=PAPER, lw=3, zorder=4))
T(ax, W / 2, 200, 'The attack on Udorn, 26 July 1968', size=44, ha='center', color=PAPER); save5(fig, 'V6_lastvideo')
bigtwo('V6_405_50', '405', 'more men asked for', '50', 'came, most of them sentry dog handlers', 'UDORN · THE MANNING PROBLEM, 1968', 'Attack on Udorn (1968), PDF p. 23', cb=GOLD)
fig, ax = canvas(); T(ax, W / 2, 540, 'What the records show', size=120, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 460, 220); save5(fig, 'V6_show')
ATT = [('Ubon', '28 Jul 1969', 1969 + 208 / 365, 'a sentry dog'), ('Ubon', 'Jan 1970', 1970 + 12 / 365, 'a sentry dog'),
       ('U-Tapao', '10 Jan 1972', 1972 + 9 / 365, 'a dog patrol'), ('Ubon', '4 Jun 1972', 1972 + 155 / 365, 'Thai police')]
fig, ax = canvas(); T(ax, W / 2, 900, 'THE ATTACKS AFTER UDORN · WHO FOUND THE ATTACKERS FIRST', size=32, font=MONO, color=GOLD, ha='center')
x0, x1, y = 260, 1660, 540; ax.plot([x0, x1], [y, y], color='#4A4D49', lw=3)
X = lambda t: x0 + (t - 1969) / (1972.7 - 1969) * (x1 - x0)
for yr in range(1969, 1973): ax.plot([X(yr), X(yr)], [y - 12, y + 12], color='#4A4D49', lw=3)
for i, (b, d, t, who) in enumerate(ATT):
    col = GOLD if who != 'Thai police' else PAPER; ax.add_patch(Circle((X(t), y), 14, color=col, zorder=4)); yy = y + 250 if i % 2 == 0 else y - 170
    ax.plot([X(t), X(t)], [y, yy - 100 if i % 2 == 0 else yy + 50], color=col, lw=2)
    T(ax, X(t), yy, b, size=40, font=HEAD, weight='bold', ha='center', color=col); T(ax, X(t), yy - 40, d, size=26, ha='center', color=MUTED)
    T(ax, X(t), yy - 80, who, size=30, ha='center', color=col)
src(ax, 'Base Defense in Thailand (1973), PDF pp. 29, 35, 36, 38'); save5(fig, 'V6_after_udorn')

# ---------------- sections 8-11: the Thai attacks ----------------
for name, kick, l1, l2, pages in (('V6_map_ubon69', 'UBON · 28 JULY 1969', '1:30 a.m.', 'sappers leaving the base', '29, 34'),
                                  ('V6_map_ubon70', 'UBON · JANUARY 1970', 'They came back', 'the base had been warned', '34-35'),
                                  ('V6_map_ubon72', 'UBON · JUNE 1972', 'A third time', 'the attack the claim leaves out', '38-39')):
    fig, ax = canvas(); draw_map(ax, hi=('Ubon',), show=('Udorn', 'Ubon', 'U-Tapao', 'Korat', 'Takhli', 'Nakhon Phanom'))
    side(ax, [(kick, 30, GOLD, MONO), (l1, 60, PAPER, HEAD), (l2, 34, PAPER, BODY)])
    src(ax, 'Natural Earth (public domain); Base Defense in Thailand (1973), PDF pp. ' + pages); save5(fig, name)
quote('V6_q_linefire', 'his dog was in the line of fire', 'Why the handler held his fire · Ubon, 1969', 'Base Defense in Thailand (1973), PDF p. 34', size=96)
listcard('V6_ubon69_dmg', 'UBON · HALF AN HOUR LATER', [('2 C-47 transports', 'damaged', PAPER), ('A power van', 'damaged', PAPER),
         ('5 charges', 'found unexploded', GOLD)], 'Base Defense in Thailand (1973), PDF p. 29')
numcard('V6_n_23min', '23 minutes', 'the fight at Ubon', 'JANUARY 1970', 'Base Defense in Thailand (1973), PDF p. 35', color=GOLD)
for k in (0, 1):
    rows = [('1 security policeman', 'wounded', PAPER), ('1 dog', 'wounded', PAPER)] + ([('1 sentry dog', 'killed', GOLD)] if k else [])
    listcard(f'V6_ubon70_{k}', 'UBON · JANUARY 1970', rows, 'Base Defense in Thailand (1973), PDF p. 35')
fact_ov('V6_ov_ut', 'U-TAPAO · 10 JANUARY 1972', '2:22 a.m.', 'A few hundred yards from the B-52s', 'Base Defense in Thailand, PDF p. 36', bigsize=170)
fig, ax = canvas(); T(ax, W / 2, 700, 'BEFORE WE TELL YOU WHAT THAT DOG DID', size=36, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 520, 'One quick thing', size=130, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 440, 220); save5(fig, 'V6_cta_0')
fig, ax = canvas(); T(ax, W / 2, 800, 'A SMALL CHANNEL · OUR FIRST GOAL', size=36, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 560, '1,000', size=240, font=HEAD, weight='bold', ha='center'); T(ax, W / 2, 420, 'subscribers', size=64, font=HEAD, weight='bold', ha='center', color=GOLD)
T(ax, W / 2, 330, "We're not there yet.", size=44, ha='center', color=MUTED); save5(fig, 'V6_cta_goal')
fig, ax = canvas(); T(ax, W / 2, 880, 'IN OUR COMMENTS, MEN WHO SERVED AT', size=34, font=MONO, color=GOLD, ha='center')
for i, b in enumerate(['Takhli', 'Korat', 'U-Tapao', 'Udorn', 'Nakhon Phanom', 'Ubon']):
    T(ax, 560 + (i % 2) * 800, 700 - (i // 2) * 130, b, size=72, font=HEAD, weight='bold', ha='center')
T(ax, W / 2, 280, 'telling us what the records leave out', size=44, ha='center', color=MUTED); save5(fig, 'V6_cta_bases')
def sub_ov(name, state):
    fig, ax = canvas(True)
    panel(ax, W / 2 - 560, 380, 1120, 380, alpha=0.7)
    T(ax, W / 2, 680, 'IF YOU WANT THE NEXT ONE', size=34, font=MONO, color=GOLD, ha='center')
    done = state >= 2; fc = '#3A3D3C' if done else '#C4302B'
    ax.add_patch(FancyBboxPatch((W / 2 - 250, 480), 500, 120, boxstyle='round,pad=0,rounding_size=60', fc=fc, ec='none'))
    T(ax, W / 2, 522, 'SUBSCRIBED  ✓' if done else 'SUBSCRIBE', size=50, font=HEAD, weight='bold', ha='center', color='#FFFFFF')
    T(ax, W / 2, 415, "It's free. It takes one second.", size=36, ha='center', color=PAPER)
    save5(fig, name, True)
sub_ov('V6_sub_1', 1); sub_ov('V6_sub_2', 2)
fig, ax = canvas(); T(ax, W / 2, 500, "It didn't.", size=200, font=HEAD, weight='bold', ha='center'); save5(fig, 'V6_didnt')
listcard('V6_ut_dmg', 'U-TAPAO · THE REPORT\'S COUNT', [('4 charges', 'went off', PAPER), ('3 B-52s', 'two slightly damaged, one more badly', PAPER),
         ('About $26,000', 'in damage · no American or Thai hurt', GOLD)], 'Base Defense in Thailand (1973), PDF p. 36')
numcard('V6_n_3trainers', '3', 'qualified trainers in all of Thailand', 'TO RETRAIN EVERY SENTRY DOG', 'Base Defense in Thailand (1973), PDF p. 48', color=GOLD)

# ---------------- section 12 ----------------
fig, ax = canvas(); T(ax, W / 2, 700, 'THE QUESTION EVERYONE ASKS', size=36, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 520, 'What happened to them?', size=130, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 440, 220); save5(fig, 'V6_q_end')
numcard('V6_n_190', '190', 'sentry dogs came home from Vietnam', 'APRIL 1971 TO APRIL 1972', F + ', PDF p. 117 (veterinary records at Lackland)', color=GOLD)
for k in (0, 1):
    fig, ax = canvas(); T(ax, W / 2, 860, 'WHAT THE RECORDS WE HAVE DON\'T SAY', size=34, font=MONO, color=GOLD, ha='center')
    T(ax, W / 2, 640, 'What happened to the dogs', size=76, font=HEAD, weight='bold', ha='center'); T(ax, W / 2, 550, 'not judged sound', size=76, font=HEAD, weight='bold', ha='center')
    if k: T(ax, W / 2, 400, 'What happened to the dogs in Thailand, at the very end', size=44, ha='center', color=GOLD)
    save5(fig, f'V6_unknown_{k}')
fact_ov('V6_ov_tellus', 'IF YOU KNOW', 'Tell us.', 'And point us to the record. We won\'t guess.', bigsize=150, color=GOLD)

# ---------------- section 13 ----------------
quote('V6_q_allinc', 'the sentry dog has provided the most sure, all inclusive means', 'Most of the men who defended the air bases, in the official history', F + ', PDF p. 119', size=78)
for k in range(3):
    fig, ax = canvas(); T(ax, W / 2, 880, 'OUR QUESTION', size=36, font=MONO, color=GOLD, ha='center')
    T(ax, W / 2, 720, 'Were you a sentry dog handler?', size=90, font=HEAD, weight='bold', ha='center')
    T(ax, W / 2, 630, 'in Thailand or in Vietnam', size=44, ha='center', color=MUTED)
    if k >= 1:
        for i, t in enumerate(["Your dog's name", 'Your base', 'Your year']): T(ax, 420 + i * 540, 470, t, size=56, font=HEAD, weight='bold', ha='center', color=GOLD)
    if k >= 2: T(ax, W / 2, 330, "Not a handler? Tell us if you remember the dogs on your base.", size=42, ha='center', color=PAPER)
    save5(fig, f'V6_ask_{k}')
fact_ov('V6_ov_corrections', 'IF THE RECORD GOT SOMETHING WRONG', 'Tell us.', 'We post corrections.', bigsize=150, color=GOLD)
def top_banner(name, kicker, text, pill=None):
    fig, ax = canvas(True)
    panel(ax, 260, 900, 1400, 140, alpha=0.72); x = 310
    if pill:
        ax.add_patch(FancyBboxPatch((x, 925), 330, 90, boxstyle='round,pad=0,rounding_size=45', fc='#C4302B', ec='none'))
        T(ax, x + 165, 955, pill, size=40, font=HEAD, weight='bold', ha='center', color='#FFFFFF'); x += 370
    T(ax, x, 985, kicker, size=26, font=MONO, color=GOLD)
    fit_text(fig, ax, x, 930, text, 46, 1610 - x, font=HEAD, weight='bold')
    save5(fig, name, True)
top_banner('V6_end_sub', 'IF YOU WATCHED TO HERE', 'Subscribe, and tap the bell', pill='SUBSCRIBE')
top_banner('V6_end_like', 'IF THIS TOLD YOU SOMETHING NEW', 'A like helps it reach more people who served')
top_banner('V6_end_next', 'NEXT', 'Ubon: the base attacked three times')
print(len(made), 'graphics')
