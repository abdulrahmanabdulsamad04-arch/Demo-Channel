# Video 2 graphics: every number comes from research/VIDEO2_FACTS.md and research/data/video2_bases_weather_1967.json
import sys, json, math, os
sys.path.insert(0, '/home/user/Demo-Channel/production/tools/graphics')
import gfx
from gfx import *  # canvas, T, rule, palette, fonts, W, H
OUT2 = '/home/user/Demo-Channel/production/video2/graphics'
os.makedirs(OUT2, exist_ok=True)
HEAT = '#D2673F'; RAIN = '#5E90BC'; MAPC = '#2B302B'; LAND = '#3A4136'; THAI = '#59634F'
made = []
def save2(fig, name, transparent=False):
    p = os.path.join(OUT2, name + '.png')
    fig.savefig(p, dpi=100, transparent=transparent, facecolor=None if transparent else BG)
    plt.close(fig); made.append(name); return p
def src(ax, s, transparent=False):
    T(ax, 80, 48, 'Source: ' + s, size=24, font=MONO, color=MUTED if not transparent else '#D8D2C4', halo=transparent)

CHECO_BD = 'Project CHECO, "Base Defense in Thailand" (HQ PACAF, 1973)'
CHECO_66 = 'Project CHECO, "USAF Operations from Thailand, 1966" (HQ PACAF, 1967)'
NOAA = 'NOAA NCEI monthly summaries, 1967, weather station at each base'
WX = json.load(open('/home/user/Demo-Channel/research/data/video2_bases_weather_1967.json'))
ORDER = ['U-Tapao', 'Korat', 'Takhli', 'Udorn', 'Ubon', 'Nakhon Phanom']          # 6th -> 1st
KEY = {'U-Tapao': 'utapao', 'Korat': 'korat', 'Takhli': 'takhli', 'Udorn': 'udorn', 'Ubon': 'ubon', 'Nakhon Phanom': 'nkp'}
PLACE = {'U-Tapao': 6, 'Korat': 5, 'Takhli': 4, 'Udorn': 3, 'Ubon': 2, 'Nakhon Phanom': 1}
SCORE = {'U-Tapao': (1, 2, 1, 4.5), 'Korat': (4, 1, 3, 2), 'Takhli': (6, 3, 2, 2), 'Udorn': (2, 5, 4, 4.5), 'Ubon': (3, 4, 5, 6), 'Nakhon Phanom': (5, 6, 6, 2)}
ATTACKS = {'U-Tapao': 1, 'Korat': 0, 'Takhli': 0, 'Udorn': 1, 'Ubon': 3, 'Nakhon Phanom': 0}
LL = {'Udorn': (17.3833, 102.8), 'Ubon': (15.25, 104.8667), 'Korat': (14.9333, 102.0833), 'Takhli': (15.2833, 100.3),
      'Nakhon Phanom': (17.3833, 104.65), 'U-Tapao': (12.6833, 101.0167), 'Don Muang': (13.9167, 100.6167), 'Bangkok': (13.7563, 100.5018)}
def fmt(x): return f'{x:g}'

# ---------------- map ----------------
GEO = json.load(open('/tmp/claude-0/s/442011283251/scratchpad/geo/ne_50m_admin_0_countries.geojson'))
LON0, LON1, LAT0, LAT1 = 96.6, 108.6, 5.8, 21.2
KX = math.cos(math.radians(14))
def proj(lon, lat):
    # equirectangular, scaled to fit the left two-thirds of the frame, centred vertically
    sx = 1000 / ((LON1 - LON0) * KX); sy = 1000 / (LAT1 - LAT0); s = min(sx, sy)
    return 200 + (lon - LON0) * KX * s, 40 + (lat - LAT0) * s
def draw_map(ax, hi=None, lines=None, dim_others=False):
    from matplotlib.patches import Polygon as Pg
    for f in GEO['features']:
        nm = f['properties'].get('NAME')
        if nm not in ('Thailand', 'Laos', 'Cambodia', 'Vietnam', 'Myanmar', 'Malaysia', 'China'): continue
        geom = f['geometry']; polys_ = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
        for poly in polys_:
            pts = [proj(x, y) for x, y in poly[0]]
            ax.add_patch(Pg(pts, closed=True, facecolor=THAI if nm == 'Thailand' else LAND, edgecolor='#1E221E', lw=1.5, zorder=1))
    for t, lon, lat in (('BURMA', 97.6, 19.6), ('LAOS', 103.2, 19.7), ('CAMBODIA', 104.6, 12.9), ('N. VIETNAM', 105.3, 20.6),
                        ('S. VIETNAM', 106.9, 12.0), ('THAILAND', 99.0, 18.7), ('Gulf of Thailand', 101.4, 10.6)):
        x, y = proj(lon, lat); T(ax, x, y, t, size=26 if t != 'THAILAND' else 30, font=MONO if t != 'THAILAND' else HEAD,
                                 color='#9AA08F' if t != 'THAILAND' else '#C9CCB8', ha='center', weight='bold' if t == 'THAILAND' else 'regular')
    bx, by = proj(*LL['Bangkok'][::-1])
    ax.add_patch(Circle((bx, by), 9, color=PAPER, zorder=6)); T(ax, bx - 18, by - 8, 'Bangkok', size=26, ha='right', halo=True)
    if lines:
        for name in lines:
            x, y = proj(*LL[name][::-1]); ax.plot([bx, x], [by, y], color=GOLD, lw=3, ls=(0, (6, 5)), zorder=4)
    for name in ORDER:
        x, y = proj(*LL[name][::-1]); on = (hi is None) or (name == hi) or (not dim_others)
        col = GOLD if name == hi else (PAPER if on else '#7A7F72')
        ax.add_patch(Circle((x, y), 26 if name == hi else 14, color=col, alpha=0.25, zorder=5, lw=0))
        ax.add_patch(Circle((x, y), 12 if name == hi else 9, facecolor=col, edgecolor='#1E221E', lw=2, zorder=6))
        dx, ha = (24, 'left') if name not in ('Takhli', 'Udorn', 'Korat') else (-24, 'right')
        T(ax, x + dx, y - 9, name, size=34 if name == hi else 28, weight='bold', color=col, ha=ha, halo=True)
    x, y = proj(*LL['Don Muang'][::-1])
    ax.add_patch(Circle((x, y), 7, facecolor='#7A7F72', edgecolor='#1E221E', lw=2, zorder=6))
def side(ax, lines, top=900):
    y = top
    for txt, size, col, font in lines:
        T(ax, 1290, y, txt, size=size, color=col, font=font, weight='bold' if size > 40 else 'regular'); y -= size * 1.35 + 18

fig, ax = canvas(); draw_map(ax)
side(ax, [('SIX COMBAT BASES', 30, GOLD, MONO), ('Royal Thai bases,', 44, PAPER, HEAD), ('U.S. Air Force tenants', 44, PAPER, HEAD),
          ('Don Muang (grey), at Bangkok\'s', 28, MUTED, BODY), ('airport, is named but not ranked', 28, MUTED, BODY)])
src(ax, 'Natural Earth (public domain); ' + CHECO_BD); save2(fig, 'V2_map_bases')
for name in ORDER:
    fig, ax = canvas(); draw_map(ax, hi=name, lines=[name], dim_others=True)
    w = WX[name]
    extra = [('14 km from Laos', 34, HEAT, BODY)] if name == 'Nakhon Phanom' else []
    side(ax, [(f'#{PLACE[name]}', 30, GOLD, MONO), (name, 64, PAPER, HEAD), (f'{w["mi_bkk"]} miles from Bangkok', 34, PAPER, BODY)] + extra)
    src(ax, 'Natural Earth (public domain); straight-line distance'); save2(fig, f'V2_map_{KEY[name]}')

# ---------------- hook and rules ----------------
def bigtwo(name, a, al, b, bl, top, s):
    fig, ax = canvas(); T(ax, W / 2, 860, top, size=34, font=MONO, color=GOLD, ha='center')
    T(ax, W / 2 - 330, 560, a, size=170, font=HEAD, weight='bold', ha='center'); T(ax, W / 2 - 330, 470, al, size=40, ha='center', color=MUTED)
    T(ax, W / 2 + 330, 560, b, size=170, font=HEAD, weight='bold', ha='center'); T(ax, W / 2 + 330, 470, bl, size=40, ha='center', color=MUTED)
    src(ax, s); save2(fig, name)
bigtwo('V2_hook_25000_400', '25,000+', 'American airmen', '400+', 'aircraft', 'THAILAND · END OF 1966', CHECO_66)

fig, ax = canvas(); T(ax, 160, 880, 'HOW IT GREW', size=34, font=MONO, color=GOLD)
rows = [('1961', 'a few Air Force units'), ('June 1964', 'the first tactical aircraft'), ('End of 1964', 'more than 6,000 airmen'),
        ('End of 1966', 'nearly 26,000 airmen'), ('December 1967', '505 aircraft flying from Thailand')]
for i, (a, b) in enumerate(rows):
    y = 760 - i * 130; T(ax, 160, y, a, size=46, font=HEAD, weight='bold', color=GOLD); T(ax, 640, y, b, size=46)
src(ax, CHECO_BD); save2(fig, 'V2_growth')

fig, ax = canvas(); T(ax, W / 2, 860, 'WHAT THE THAI GOVERNMENT AGREED TO', size=34, font=MONO, color=GOLD, ha='center')
for i, (t, ok) in enumerate((('North Vietnam', True), ('Laos', True), ('South Vietnam', False))):
    y = 660 - i * 170
    cx, cy = W / 2 - 110, y + 22   # draw the tick or cross: the font has no cross glyph
    if ok: ax.plot([cx - 34, cx - 8, cx + 36], [cy, cy - 30, cy + 34], color='#8FB37A', lw=12, solid_capstyle='round')
    else:
        ax.plot([cx - 30, cx + 30], [cy - 30, cy + 30], color=HEAT, lw=12, solid_capstyle='round')
        ax.plot([cx - 30, cx + 30], [cy + 30, cy - 30], color=HEAT, lw=12, solid_capstyle='round')
    T(ax, W / 2 + 10, y, t, size=80, font=HEAD, weight='bold', color=(PAPER if ok else MUTED))
T(ax, W / 2, 170, 'Strikes by Thai-based U.S. Air Force jets', size=34, ha='center', color=MUTED)
src(ax, CHECO_66); save2(fig, 'V2_strikes_allowed')

MEAS = [('HEAT', 'hottest month\'s average high, 1967', HEAT), ('RAIN', 'total rain in 1967', RAIN),
        ('DISTANCE', 'straight line from Bangkok', GOLD), ('ATTACKS', 'sapper attacks, July 1968 to June 1972', PAPER)]
for k in range(1, 5):
    fig, ax = canvas(); T(ax, 160, 900, 'THE FOUR MEASURES', size=34, font=MONO, color=GOLD)
    for i, (a, b, c) in enumerate(MEAS):
        y = 740 - i * 150; on = i < k
        T(ax, 160, y, a, size=72, font=HEAD, weight='bold', color=c if on else '#2A2D2B')
        T(ax, 660, y + 8, b, size=40, color=PAPER if on else '#2A2D2B')
    src(ax, NOAA + '; ' + CHECO_BD); save2(fig, f'V2_rules_measures_{k}')
fig, ax = canvas()
T(ax, W / 2, 760, '1 point = easiest   ·   6 points = hardest', size=66, font=HEAD, weight='bold', ha='center')
T(ax, W / 2, 610, 'Ties split the points', size=52, ha='center', color=MUTED)
rule(ax, W / 2 - 120, 520, 240)
T(ax, W / 2, 400, 'Lowest total = easiest tour', size=66, font=HEAD, weight='bold', ha='center', color=GOLD)
T(ax, W / 2, 240, 'A rule, not a verdict on anyone\'s service', size=38, ha='center', color=MUTED)
save2(fig, 'V2_rules_points')

# ---------------- quote and number cards ----------------
def quote(name, q, who, s, size=76, sub=None):
    fig, ax = canvas()
    import textwrap
    lines = textwrap.wrap('“' + q + '”', width=int(1500 / (size * 0.42)))
    y0 = 540 + (len(lines) - 1) * size * 0.62
    for i, l in enumerate(lines): T(ax, W / 2, y0 - i * size * 1.25, l, size=size, font=HEAD, weight='bold', style='italic', ha='center')
    yb = y0 - len(lines) * size * 1.25 - 40; rule(ax, W / 2 - 100, yb + 20, 200)
    T(ax, W / 2, yb - 50, who, size=36, ha='center', color=MUTED)
    if sub: T(ax, W / 2, yb - 140, sub, size=46, ha='center', color=GOLD, font=HEAD, weight='bold')
    src(ax, s); save2(fig, name)
quote('V2_q_dawee', 'The security guarding in the allies\' base is the duty of the Thai Security Guard Regiment.',
      'Air Chief Marshal Dawee, Thai Supreme Commander, to all RTAF base commanders', CHECO_BD, size=66)
quote('V2_q_perimeters', 'U.S. personnel and weapons systems must not be used outside the base perimeters.',
      'Rules of engagement, approved by the U.S. Ambassador, late 1968', CHECO_BD, size=66)
quote('V2_q_occupation', 'any appearance of military domination or occupation of Thailand', 'What the rules were written to avoid', CHECO_BD, size=70)
quote('V2_q_illusion', 'did more damage to the illusion of safety than to the strike capability', 'The report on the U-Tapao attack, 10 January 1972', CHECO_BD, size=66)
quote('V2_q_utapao_lowest', 'the lowest threat potential of any air base in Thailand', 'U-Tapao, as listed through 1970 and 1971', CHECO_BD, size=70)
quote('V2_q_udorn', 'in many respects, Udorn in 1968 and in 1972 was the base most vulnerable to attack', 'The Air Force\'s base-defense report', CHECO_BD, size=62)
quote('V2_q_udorn_inadequate', 'inadequate', 'A senior Air Force commander on Udorn\'s base defense, October 1971', CHECO_BD, size=110)
quote('V2_q_ubon', 'The danger to Ubon was best illustrated by the three attacks between 1969 and 1972', 'The Air Force\'s base-defense report', CHECO_BD, size=62)
quote('V2_q_nkp', 'a \'high threat\' area', 'Nakhon Phanom: 14 km from Laos', CHECO_BD, size=110)
quote('V2_q_korat_ratio', 'the highest ratio of TSGs to USAF SPs of any base in Thailand', 'Korat', CHECO_BD, size=66)
quote('V2_q_tsg_respected', 'a highly respected, functional unit', 'The Thai Security Guards, by the late 1960s', CHECO_BD, size=84)
quote('V2_q_dogs_first', 'a sentry dog first alerted defense personnel of an enemy presence', 'In every base attack but one (Ubon, 1972)', CHECO_BD, size=64)
quote('V2_q_spectacular', 'probably the most spectacular example', 'Takhli, May 1972', CHECO_BD, size=90)
quote('V2_q_radio', 'Since the Americans have invaded and occupied Thailand and used it as their base for aggression...',
      'Clandestine communist radio, "Voice of the People of Thailand", 1968', CHECO_BD, size=60)
quote('V2_q_largest', 'the largest USAF facility in Thailand, both geographically and operationally', 'U-Tapao', CHECO_BD, size=64)

def numcard(name, big, line, top, s, color=PAPER, sub=None):
    fig, ax = canvas(); T(ax, W / 2, 860, top, size=34, font=MONO, color=GOLD, ha='center')
    size = 200
    while True:   # shrink long numbers or words until they fit the frame
        t = T(ax, W / 2, 520, big, size=size, font=HEAD, weight='bold', ha='center', color=color); fig.canvas.draw()
        if t.get_window_extent(fig.canvas.get_renderer()).width <= 1640 or size <= 80: break
        t.remove(); size -= 10
    rule(ax, W / 2 - 100, 440, 200); T(ax, W / 2, 360, line, size=48, ha='center')
    if sub: T(ax, W / 2, 270, sub, size=36, ha='center', color=MUTED)
    src(ax, s); save2(fig, name)
numcard('V2_n_15million', '$15,000,000+', 'paid for the Thai Security Guard force', 'THROUGH JUNE 1971', CHECO_BD)
numcard('V2_n_tsg_1966', '1 Feb 1966', 'the Thai Security Guard agreement', 'U.S. GOVERNMENT AND THE THAI GOVERNMENT', CHECO_BD, sub='Thai reservists, under the U.S. base commander')
numcard('V2_n_firearms', 'No firearms', 'for U.S. security police, for a time before 1968', 'THE RULES FOR THE GUESTS', CHECO_BD, sub='Later: weapons allowed, carried out of sight')
numcard('V2_n_utapao_1972', '42  +  30', 'B-52 bombers  +  KC-135 tankers at U-Tapao', '1 APRIL 1972', CHECO_BD)
numcard('V2_n_takhli_1972', '74  +  16', 'F-4D fighters  +  KC-135 tankers at Takhli', '24 MAY 1972', CHECO_BD, sub='Closed to USAF operations 8 April 1971; reopened May 1972')
numcard('V2_n_takhli_vs_pi', '98.8°  vs  88.5°', 'Takhli, March 1967  vs  Parris Island, July 1966', 'TEN DEGREES HOTTER', NOAA + '; Video 1 (NOAA, MCAS Beaufort)', color=HEAT)
numcard('V2_n_nkp_14km', '14 km', 'from Nakhon Phanom to Laos (under 9 miles)', 'NAKHON PHANOM', CHECO_BD)
numcard('V2_n_first_attack', '26 July 1968', 'the first attack on the U.S. Air Force in Thailand', 'UDORN, 10:30 P.M.', CHECO_BD, color=HEAT)
numcard('V2_n_ubon_1969', '28 July 1969', 'the first of three attacks on Ubon', 'UBON, 1:30 A.M.', CHECO_BD, color=HEAT)
numcard('V2_n_ubon_1970', '12 January 1970', 'the second attack on Ubon', 'UBON, 2:01 A.M.', CHECO_BD, color=HEAT)
numcard('V2_n_ubon_1972', '4 June 1972', 'the third attack on Ubon', 'UBON, 12:03 A.M.', CHECO_BD, color=HEAT)
numcard('V2_n_dogs_per_base', '50 – 60', 'sentry dogs at most bases', 'THE DOGS, 1972', CHECO_BD, sub='Takhli: 22.  Mostly German Shepherds, trained at Lackland or Okinawa')
numcard('V2_n_handlers', '6  :  4', 'U.S. security police  :  Thai security guards, as dog handlers', 'WHO HELD THE LEASH', CHECO_BD)
numcard('V2_n_flightline', 'Not near the flight line', 'jet noise drowned out what the dogs listened for', 'THE DOGS\' LIMITS', CHECO_BD)
numcard('V2_n_lepto', '5 dogs', 'lost to leptospirosis at one base, early 1972', 'THAILAND WAS HARD ON THEM', CHECO_BD)

def compare_bars(name, title, items, s, sub=None, unit=''):
    fig, ax = canvas(); T(ax, 160, 880, title, size=34, font=MONO, color=GOLD)
    mx = max(v for _, v, _ in items)
    for i, (lab, v, c) in enumerate(items):
        y = 700 - i * 190; L = 1100 * v / mx
        ax.add_patch(Rectangle((560, y - 40), L, 90, color=c, lw=0)); T(ax, 520, y, lab, size=46, ha='right', weight='bold')
        T(ax, 560 + L + 24, y, f'{v:,}{unit}', size=56, font=HEAD, weight='bold')
    if sub: T(ax, 160, 230, sub, size=36, color=MUTED)
    src(ax, s); save2(fig, name)
compare_bars('V2_korat_guards', 'KORAT, MAY 1972', [('Thai guards', 484, GOLD), ('U.S. SPs', 277, RAIN), ('Dogs', 63, PAPER)], CHECO_BD)
compare_bars('V2_nkp_guards', 'NAKHON PHANOM, APRIL 1972', [('Thai guards', 379, GOLD), ('U.S. SPs', 354, RAIN)], CHECO_BD,
             sub='Plus a Thai Air Force infantry battalion, Thai police patrols, and HH-53 night patrols')

# ---------------- weather charts ----------------
def ranking_bars(name, title, field, unit, color, hi=None, s=NOAA, digits=1):
    fig, ax = canvas(); T(ax, 160, 900, title, size=34, font=MONO, color=GOLD)
    vals = sorted(((b, WX[b][field]) for b in ORDER), key=lambda x: -x[1]); mx = max(v for _, v in vals)
    lo = 80 if field == 'hot_high' else 0
    for i, (b, v) in enumerate(vals):
        y = 770 - i * 112; L = 1050 * (v - lo) / (mx - lo)
        on = hi is None or b == hi
        ax.add_patch(Rectangle((560, y - 34), L, 72, color=color if on else '#2E322E', lw=0))
        T(ax, 520, y - 6, b, size=40, ha='right', weight='bold', color=PAPER if on else MUTED)
        T(ax, 560 + L + 20, y - 6, f'{v:.{digits}f}{unit}', size=42, font=HEAD, weight='bold', color=PAPER if on else MUTED)
    src(ax, s); save2(fig, name)
ranking_bars('V2_heat_all', 'HOTTEST MONTH, AVERAGE HIGH, 1967', 'hot_high', '°F', HEAT)
ranking_bars('V2_rain_all', 'TOTAL RAIN, 1967', 'rain', ' in', RAIN)
for b in ORDER:
    ranking_bars(f'V2_heat_{KEY[b]}', 'HOTTEST MONTH, AVERAGE HIGH, 1967', 'hot_high', '°F', HEAT, hi=b)
    ranking_bars(f'V2_rain_{KEY[b]}', 'TOTAL RAIN, 1967', 'rain', ' in', RAIN, hi=b)
MON = 'JFMAMJJASOND'
def monthly(name, base, field, title, color, mark, s=NOAA, ref=None, unit=''):
    fig, ax = canvas(); T(ax, 160, 900, title, size=34, font=MONO, color=GOLD)
    vals = WX[base][field]; lo = 70 if field == 'tmax' else 0; mx = max(vals) if field != 'tmax' else 100
    for i, v in enumerate(vals):
        x = 300 + i * 115; h = 560 * (v - lo) / (mx - lo)
        ax.add_patch(Rectangle((x, 200), 80, h, color=color if mark(v) else '#3A3E3A', lw=0))
        T(ax, x + 40, 160, MON[i], size=30, ha='center', font=MONO, color=MUTED)
        T(ax, x + 40, 210 + h, f'{v:.1f}', size=24, ha='center', color=PAPER if mark(v) else MUTED)
    if ref: T(ax, 300, 820, ref, size=40, weight='bold')
    src(ax, s); save2(fig, name)
monthly('V2_utapao_dry', 'U-Tapao', 'prcp', 'U-TAPAO, RAIN BY MONTH, 1967 (INCHES)', RAIN, lambda v: v < 1, ref='8 of 12 months: under an inch')
monthly('V2_udorn_sept', 'Udorn', 'prcp', 'UDORN, RAIN BY MONTH, 1967 (INCHES)', RAIN, lambda v: v > 19, ref='September: 19.2 inches, the wettest month at any base')
monthly('V2_takhli_months', 'Takhli', 'tmax', 'TAKHLI, AVERAGE HIGH BY MONTH, 1967 (°F)', HEAT, lambda v: v >= 95, ref='4 months averaged 95°F or more')

# ---------------- attacks ----------------
EV = [('Udorn', '26 Jul 1968', 1968 + 206 / 365), ('Ubon', '28 Jul 1969', 1969 + 208 / 365), ('Ubon', '12 Jan 1970', 1970 + 11 / 365),
      ('U-Tapao', '10 Jan 1972', 1972 + 9 / 365), ('Ubon', '4 Jun 1972', 1972 + 155 / 365)]
def timeline(name, hi=None):
    fig, ax = canvas(); T(ax, 160, 900, 'SAPPER ATTACKS ON THE BASES, 1968-1972', size=34, font=MONO, color=GOLD)
    x0, x1 = 200, 1720; X = lambda t: x0 + (t - 1968) / (1972.6 - 1968) * (x1 - x0)
    ax.plot([x0, x1], [500, 500], color=MUTED, lw=3)
    for yr in range(1968, 1973): ax.plot([X(yr), X(yr)], [485, 515], color=MUTED, lw=3); T(ax, X(yr), 440, str(yr), size=32, ha='center', font=MONO, color=MUTED)
    for i, (b, d, t) in enumerate(EV):
        on = hi is None or b == hi; c = HEAT if on else '#3A3E3A'; up = i % 2 == 0
        ax.add_patch(Circle((X(t), 500), 16, color=c, zorder=5))
        yy = 640 if up else 330; ax.plot([X(t), X(t)], [500, yy - (10 if up else -40)], color=c, lw=2)
        T(ax, X(t), yy + 30, b, size=44, ha='center', weight='bold', color=PAPER if on else MUTED); T(ax, X(t), yy - 20, d, size=30, ha='center', color=MUTED)
    T(ax, 160, 200, 'Korat, Takhli, Nakhon Phanom: no attack in the record through June 1972', size=34, color=MUTED)
    src(ax, CHECO_BD); save2(fig, name)
timeline('V2_attacks_all')
for b in ('Udorn', 'Ubon', 'U-Tapao'): timeline(f'V2_attacks_{KEY[b]}', hi=b)

# ---------------- score table ----------------
def table(name, upto, final=False):
    fig, ax = canvas(); T(ax, 140, 930, 'THE RANKING, BY THE RECORD', size=34, font=MONO, color=GOLD)
    cols = [('Heat', 900), ('Rain', 1110), ('Distance', 1320), ('Attacks', 1530), ('Total', 1740)]
    for c, x in cols: T(ax, x, 850, c, size=32, ha='center', color=MUTED, font=MONO)
    for i, b in enumerate(ORDER):
        y = 760 - i * 112; shown = i < upto; cur = shown and i == upto - 1 and not final
        ax.add_patch(Rectangle((120, y - 46), 1700, 92, color='#22262A' if not cur else '#2E2A20', lw=0))
        if cur: ax.add_patch(Rectangle((120, y - 46), 8, 92, color=GOLD, lw=0))
        T(ax, 160, y - 14, f'#{PLACE[b]}', size=40, font=MONO, color=GOLD if shown else '#3A3E3A')
        T(ax, 290, y - 14, b if shown else '', size=44, font=HEAD, weight='bold')
        if shown:
            for (c, x), v in zip(cols, list(SCORE[b]) + [sum(SCORE[b])]):
                T(ax, x, y - 14, fmt(v), size=44 if c != 'Total' else 50, ha='center', font=HEAD, weight='bold', color=GOLD if c == 'Total' else PAPER)
    T(ax, 140, 80, 'Easiest at the top. 1 point = easiest, 6 = hardest; ties split.', size=30, color=MUTED)
    save2(fig, name)
for k in range(0, 7): table(f'V2_table_{k}', k)
table('V2_table_final', 6, final=True)

# ---------------- section cards, list, question ----------------
def card(name, kicker, title, sub=None, color=PAPER):
    fig, ax = canvas(); T(ax, W / 2, 640, kicker, size=34, font=MONO, color=GOLD, ha='center')
    T(ax, W / 2, 500, title, size=120, font=HEAD, weight='bold', ha='center', color=color); rule(ax, W / 2 - 110, 430, 220)
    if sub: T(ax, W / 2, 340, sub, size=40, ha='center', color=MUTED)
    save2(fig, name)
card('V2_card_title', 'EVERY U.S. AIR FORCE COMBAT BASE IN THAILAND', 'RANKED', 'from the easiest tour to the hardest, by the record')
card('V2_card_rules', 'FIRST', 'THE RULES', 'so you can check our work')
card('V2_card_guests', 'BEFORE THE COUNTDOWN', 'GUESTS', 'on someone else\'s base')
card('V2_card_dogs', 'BEFORE NUMBER ONE', 'THE DOGS')
for b in ORDER:
    card(f'V2_card_{KEY[b]}', f'NUMBER {PLACE[b]}' + ('  ·  THE EASIEST TOUR' if PLACE[b] == 6 else ('  ·  THE HARDEST TOUR' if PLACE[b] == 1 else '')), b.upper(),
         None, color=GOLD if PLACE[b] == 1 else PAPER)
fig, ax = canvas(); T(ax, W / 2, 900, 'EASIEST TO HARDEST', size=34, font=MONO, color=GOLD, ha='center')
for i, b in enumerate(ORDER):
    y = 780 - i * 110; T(ax, W / 2 - 40, y, f'{i + 1}.', size=56, font=HEAD, weight='bold', ha='right', color=MUTED)
    T(ax, W / 2, y, b, size=60, font=HEAD, weight='bold', color=GOLD if i == 5 else PAPER)
src(ax, NOAA + '; ' + CHECO_BD); save2(fig, 'V2_final_list')
fig, ax = canvas(); T(ax, W / 2, 760, 'YOUR TURN', size=40, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 620, 'Which base?   What years?   What job?', size=72, font=HEAD, weight='bold', ha='center')
T(ax, W / 2, 490, 'Did we rank yours right?', size=60, ha='center', color=PAPER)
T(ax, W / 2, 330, 'Dog handlers: what was your dog\'s name?', size=46, ha='center', color=GOLD)
save2(fig, 'V2_question')

# ---------------- transparent overlays ----------------
def tag(name, text, color=PAPER):
    fig, ax = canvas(True)
    t = T(ax, 0, 973, text, size=36, font=HEAD, weight='bold', color=color); fig.canvas.draw()
    w = t.get_window_extent(fig.canvas.get_renderer()).width + 60; t.set_x(110)
    ax.add_patch(FancyBboxPatch((80, 950), w, 72, boxstyle='round,pad=0,rounding_size=8', fc='#000000', ec=color, lw=3, alpha=0.7))
    save2(fig, name, True)
tag('LABEL_takhli_1967', 'U.S. AIR FORCE FILM · TAKHLI · 1967')
tag('LABEL_udorn_tsn_1967', 'U.S. AIR FORCE FILM · UDORN & TAN SON NHUT · 1967')
tag('LABEL_korat_1968', 'U.S. ARMY FILM · KORAT · DECEMBER 1968')
tag('LABEL_utapao_1970', 'DEFENSE DEPT. FILM · U-TAPAO & SATTAHIP · 1970')
tag('LABEL_report_map', 'AERIAL PHOTO IN THE AIR FORCE REPORT · 1973', GOLD)
fig, ax = canvas(True)
T(ax, W / 2, 930, 'From the record. If that was your era, help us get it right.', size=40, ha='center', color='#D8D2C4', halo=True)
save2(fig, 'V2_end_overlay', True)
print(len(made), 'graphics')
