# Video 5 graphics. Every number and quote comes from research/VIDEO5_FACTS.md (read from the page images of the two
# Air Force reports). Burned-in captions sit 95-200 px above the bottom edge, so nothing important is drawn there.
import sys, os, textwrap, json, math
sys.path.insert(0, '/home/user/Demo-Channel/production/tools/graphics')
import gfx
from gfx import *  # canvas, T, rule, palette, fonts, W, H, Rectangle, FancyBboxPatch, plt
from matplotlib.patches import Polygon as Pg, Circle
OUT5 = '/home/user/Demo-Channel/production/video5/graphics'; os.makedirs(OUT5, exist_ok=True)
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

# ---------------- film labels: every film shot says what it is, and none is film of the attack ----------------
tag('LABEL_udorn', 'U.S. AIR FORCE FILM · UDORN, THAILAND, AUGUST 1967')
tag('LABEL_udorn_not', 'U.S. AIR FORCE FILM · UDORN, AUGUST 1967 · NOT FILM OF THE ATTACK')
tag('LABEL_tsn', 'U.S. AIR FORCE FILM · TAN SON NHUT, VIETNAM, AUGUST 1967')
tag('LABEL_c141', 'U.S. AIR FORCE FILM · A C-141A AT TAN SON NHUT, 1967 · NOT THE SENTINEL ECHO PLANE')
tag('LABEL_c130', 'U.S. AIR FORCE FILM · A C-130 AT TAN SON NHUT, 1967 · NOT THE FLARESHIP')
tag('LABEL_takhli', 'U.S. AIR FORCE FILM · TAKHLI, THAILAND, 1967')
tag('LABEL_korat', 'U.S. ARMY FILM · KORAT, THAILAND, DECEMBER 1968')
tag('LABEL_hh43', 'U.S. AIR FORCE FILM · AN HH-43B HELICOPTER · JAPAN, 1964 · NOT THE UDORN "PEDRO"')
tag('LABEL_dogs', 'U.S. AIR FORCE FILM · SENTRY DOGS IN SOUTH VIETNAM, 1968')
tag('LABEL_safeside', 'U.S. ARMY FILM · AIR FORCE "SAFE SIDE" SECURITY POLICE IN TRAINING, 1966')
tag('LABEL_fig3', 'AERIAL PHOTO IN THE AIR FORCE REPORT · UDORN, 1968', GOLD)
tag('LABEL_bdtmap', 'AERIAL PHOTO OF UDORN IN THE AIR FORCE REPORT · 1973', GOLD)

# ---------------- opening: facts over film ----------------
fact_ov('V5_ov_time', '26 JULY 1968', '10:25 p.m.', 'Udorn Royal Thai Air Force Base', bigsize=170)
fact_ov('V5_ov_corner', 'UDORN, THAILAND', 'The darkest corner', 'of an American air base', bigsize=110)
fact_ov('V5_ov_first', 'UNTIL THAT NIGHT', 'Never attacked', 'No American air base in Thailand had ever been attacked', 'Attack on Udorn, PDF p. 9', bigsize=120, color=GOLD)
fact_ov('V5_ov_c141', 'PARKED IN THAT CORNER', 'A C-141', 'medical evacuation plane', 'Attack on Udorn, PDF p. 31', bigsize=190)
fact_ov('V5_ov_pows', 'IT WAS WAITING FOR', '3 pilots', 'that North Vietnam had promised to set free', 'Attack on Udorn, PDF p. 31', bigsize=190, color=GOLD)
fact_ov('V5_ov_guards', 'BECAUSE THAT PLANE WAS THERE', 'Extra guards', 'and they stopped the attack', 'Attack on Udorn, PDF p. 31', bigsize=120)
fact_ov('V5_ov_432', 'UDORN', '432nd Wing', 'RF-4C and RF-101C reconnaissance jets', 'Attack on Udorn, PDF p. 38', bigsize=150)
fact_ov('V5_ov_echo', 'THE MISSION', 'Sentinel Echo', 'a C-141 sent to fly three freed pilots home', 'Attack on Udorn, PDF p. 31', bigsize=120)

fig, ax = canvas(); T(ax, W / 2, 640, 'YOU ARE WATCHING', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 500, 'OLIVE DRAB YEARS', size=130, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 430, 220)
T(ax, W / 2, 350, 'Service in the 1960s, from the record', size=44, ha='center', color=MUTED); save5(fig, 'V5_brand')
def sub_ov(name, state):
    fig, ax = canvas(True)
    panel(ax, W / 2 - 560, 380, 1120, 380, alpha=0.7)
    T(ax, W / 2, 680, 'MOST VIEWERS HAVEN\'T SUBSCRIBED YET', size=34, font=MONO, color=GOLD, ha='center')
    if state >= 1:
        done = state >= 2; fc = '#3A3D3C' if done else '#C4302B'
        ax.add_patch(FancyBboxPatch((W / 2 - 250, 480), 500, 120, boxstyle='round,pad=0,rounding_size=60', fc=fc, ec='none'))
        T(ax, W / 2, 522, 'SUBSCRIBED  ✓' if done else 'SUBSCRIBE', size=50, font=HEAD, weight='bold', ha='center', color='#FFFFFF')
        T(ax, W / 2, 415, 'It\'s free. It takes one second.', size=36, ha='center', color=PAPER)
    else:
        T(ax, W / 2, 520, 'If this is your kind of story…', size=54, font=HEAD, weight='bold', ha='center')
    save5(fig, name, True)
sub_ov('V5_sub_0', 0); sub_ov('V5_sub_1', 1); sub_ov('V5_sub_2', 2)
fig, ax = canvas(); T(ax, W / 2, 760, 'TONIGHT', size=36, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 580, 'One night at Udorn', size=130, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 510, 220)
T(ax, W / 2, 420, 'hour by hour, from the Air Force\'s own report', size=48, ha='center', color=PAPER)
T(ax, W / 2, 340, 'written in 1968 · marked SECRET', size=38, ha='center', color=MUTED); save5(fig, 'V5_promise')

# ---------------- section 2: the safe bases ----------------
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
fig, ax = canvas(); draw_map(ax, hi=('Udorn',))
side(ax, [('THE THAI BASES, 1968', 30, GOLD, MONO), ('Closer to North Vietnam', 44, PAPER, HEAD), ('and Laos than most', 44, PAPER, HEAD),
          ('bases in South Vietnam', 44, PAPER, HEAD), ('Udorn: the first attacked', 30, GOLD, BODY)])
src(ax, 'Natural Earth (public domain); ' + U + ', PDF p. 10'); save5(fig, 'V5_map_bases')
fig, ax = canvas()
T(ax, 480, 860, 'INSIDE THE FENCE', size=36, font=MONO, color=GOLD, ha='center'); T(ax, 1440, 860, 'OUTSIDE THE FENCE', size=36, font=MONO, color=RED, ha='center')
ax.plot([W / 2, W / 2], [300, 900], color='#3A3E3C', lw=3)
for i, l in enumerate(['American security police', 'guarded the most important', 'aircraft and equipment']): T(ax, 480, 700 - i * 74, l, size=50, font=HEAD, weight='bold', ha='center')
for i, l in enumerate(['Thailand\'s to defend', 'Americans were not', 'allowed to patrol']): T(ax, 1440, 700 - i * 74, l, size=50, font=HEAD, weight='bold', ha='center')
T(ax, W / 2, 330, '"No foreign force could bear arms on Thai soil."', size=40, ha='center', color=MUTED, style='italic')
src(ax, U + ', PDF p. 15'); save5(fig, 'V5_inside_outside')
numcard('V5_n_300', '300%', 'growth of American resources in Thailand', 'IN 1966 ALONE', U + ', PDF p. 15', color=GOLD)
bigtwo('V5_insurgents', 'About 2,500', 'hard-core communist insurgents', '13,000', 'sympathizers', 'INSIDE THAILAND · THE REPORT\'S COUNT', U + ', PDF pp. 12-13', cb=GOLD)
for k in (0, 1):
    fig, ax = canvas(); T(ax, W / 2, 900, 'ARMED CLASHES INSIDE THAILAND', size=34, font=MONO, color=GOLD, ha='center')
    bars = [('1966', 154, PAPER), ('1967', 505, PAPER), ('Jan-Jun 1968', 428, GOLD)]
    for i, (lab, v, col) in enumerate(bars):
        x = 560 + i * 400; on = i < 2 or k == 1
        hgt = v / 505 * 480
        ax.add_patch(Rectangle((x - 110, 220), 220, hgt, fc=col if on else '#2E3231', ec='none'))
        if on: T(ax, x, 220 + hgt + 24, f'{v}', size=64, font=HEAD, weight='bold', ha='center', color=col)
        T(ax, x, 170, lab, size=36, ha='center', color=PAPER if on else '#3A3E3C')
    if k == 1: T(ax, 1360, 800, 'in just half a year', size=40, color=GOLD, ha='center', font=HEAD, weight='bold')
    src(ax, U + ', PDF pp. 12-13 (armed encounters)'); save5(fig, f'V5_clashes_{k}')

# ---------------- sections 4-5: the guards and the first minutes ----------------
listcard('V5_guards', 'AROUND THE C-141 THAT NIGHT', [('The sentry at the plane', 'armed American', PAPER),
         ('Half the Americans on the reaction team', 'armed Americans', PAPER), ('Every other sentry', 'a Thai Security Guard', GOLD)], U + ', PDF p. 32')
fig, ax = canvas(); T(ax, W / 2, 860, 'SENTINEL ECHO', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 600, 'The three pilots', size=110, font=HEAD, weight='bold', ha='center')
T(ax, W / 2, 470, 'never left Hanoi that night', size=64, font=HEAD, weight='bold', ha='center', color=GOLD); rule(ax, W / 2 - 100, 410, 200)
T(ax, W / 2, 340, 'They were released several days later', size=40, ha='center', color=MUTED)
src(ax, U + ', PDF p. 31'); save5(fig, 'V5_notreleased')
numcard('V5_t_2225', '10:25 p.m.', 'the shooting started', '26 JULY 1968 · UDORN', U + ', PDF p. 32 ("2225 hours")', color=GOLD)
bigtwo('V5_size', '8 to 10', 'Intelligence officers\' estimate', 'Up to 25', 'security police and Thai police', 'HOW MANY ATTACKERS?', U + ', PDF p. 32', cb=GOLD)
listcard('V5_five', 'BY A MAINTENANCE TRUCK, OFF THE C-141\'S LEFT WING', [('The sentry', None, PAPER), ('Three maintenance men', None, PAPER),
         ('A member of the medical crew', None, PAPER)], U + ', PDF p. 35', title='Five men')
quote('V5_q_tracers', 'tracers were flying through air from several directions', 'The report, from the men at the truck', U + ', PDF p. 35', size=80)
fig, ax = canvas(); T(ax, W / 2, 820, 'THEY RADIOED THE MAINTENANCE SHOP', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 520, 'No one answered.', size=150, font=HEAD, weight='bold', ha='center'); src(ax, U + ', PDF p. 35'); save5(fig, 'V5_noanswer')

# ---------------- section 6-7: twenty minutes at the plane ----------------
numcard('V5_n_20min', 'About 20 minutes', 'the attackers were among the aircraft', 'AT THE C-141', U + ', PDF p. 33', color=GOLD)
bigtwo('V5_grenade', '3', 'within grenade-throwing distance', '3 more', 'within 30 yards', 'AROUND THE C-141', U + ', PDF p. 33', cb=GOLD)
listcard('V5_sentry', 'BOTH BY THE SAME AIR FORCE SENTRY', [('One attacker', 'killed just under the C-141\'s tail', PAPER),
         ('A second', 'killed about 20 yards away', PAPER)], U + ', PDF p. 33')
fig, ax = canvas(); T(ax, W / 2, 760, 'FROM THE C-141', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 580, 'One American airman', size=100, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 100, 510, 200)
T(ax, W / 2, 430, 'was wounded, and died several days later', size=48, ha='center', color=PAPER)
src(ax, U + ', PDF pp. 36, 65'); save5(fig, 'V5_airman')

# ---------------- section 8-9: the response and the long night, on one clock ----------------
EVENTS = [('10:25', 'p.m.', 'Shooting starts'), ('+2 min', '', 'Alert team returns fire'), ('+10 min', '', 'North end blocked off'),
          ('+1 hour', '', 'Flareship arrives'), ('2:05', 'a.m.', 'Shots reported'), ('2:30', 'a.m.', 'Shots again'), ('7:00', 'a.m.', 'Base declared clear')]
def clock(name, upto, note=None):
    fig, ax = canvas(); T(ax, W / 2, 920, 'THE NIGHT OF 26-27 JULY 1968', size=34, font=MONO, color=GOLD, ha='center')
    x0, x1, y = 200, 1720, 560; ax.plot([x0, x1], [y, y], color='#3A3E3C', lw=4)
    for i, (t, ap, what) in enumerate(EVENTS):
        x = x0 + i * (x1 - x0) / (len(EVENTS) - 1); on = i <= upto; cur = i == upto
        col = GOLD if cur else (PAPER if on else '#2E3231')
        ax.add_patch(Circle((x, y), 18 if cur else 11, color=col, zorder=4))
        T(ax, x, y + 60, t, size=44 if cur else 36, font=HEAD, weight='bold', ha='center', color=col)
        if ap: T(ax, x, y + 34, ap, size=24, ha='center', color=col, font=MONO, va='top')
        for j, l in enumerate(textwrap.wrap(what, 13)): T(ax, x, y - 70 - j * 40, l, size=30, ha='center', color=col)
    if note: fit_text(fig, ax, W / 2, 300, note, 46, 1700, ha='center', font=HEAD, weight='bold')
    src(ax, U + ', PDF pp. 32-38'); save5(fig, name)
clock('V5_clock_0', 0); clock('V5_clock_1', 1, 'A joint American and Thai alert team, posted for the C-141')
clock('V5_clock_2', 2, 'Every off-duty security policeman called in')
clock('V5_clock_3', 3, 'A C-130 flareship from Korat · flares until dawn'); clock('V5_clock_4', 4, 'Near the road to the munitions storage area')
clock('V5_clock_5', 5, 'The teams searched by flare light. They found nothing.'); clock('V5_clock_6', 6, '27 July 1968: the base declared clear')

# ---------------- section 10-11: daybreak and the count ----------------
quote('V5_q_loyalty', 'there was no reason to question the loyalty of the Thai guards', 'The Director of Security Police', U + ', PDF p. 38', size=72,
      sub='Their performance that night: "outstanding"')
fig, ax = canvas(); T(ax, W / 2, 920, 'THE REPORT\'S COUNT · APPENDIX II', size=34, font=MONO, color=GOLD, ha='center')
T(ax, 500, 760, 'DIED', size=36, font=MONO, color=MUTED, ha='center'); T(ax, 1420, 760, 'WOUNDED', size=36, font=MONO, color=MUTED, ha='center')
T(ax, 500, 620, 'A Thai Security Guard', size=56, font=HEAD, weight='bold', ha='center'); T(ax, 500, 530, 'An American airman', size=56, font=HEAD, weight='bold', ha='center')
T(ax, 1420, 560, '5 Americans', size=110, font=HEAD, weight='bold', ha='center', color=GOLD)
ax.plot([W / 2, W / 2], [420, 800], color='#3A3E3C', lw=3); src(ax, U + ', Appendix II, PDF p. 65'); save5(fig, 'V5_count')
listcard('V5_damage', 'THE AIRCRAFT · APPENDIX II', [('C-141 Starlifter', 'heavily damaged', PAPER), ('F-4D Phantom', 'moderately damaged', PAPER),
         ('HH-43 helicopter', 'lightly damaged', PAPER)], U + ', Appendix II, PDF p. 65')
listcard('V5_left', 'TWO ATTACKERS KNOWN KILLED · WHAT WAS LEFT BEHIND', [('2 rifles', None, PAPER), ('9 magazines', None, PAPER),
         ('6 satchel charges', None, PAPER), ('3 Soviet-made grenades', None, GOLD)], U + ', Appendix II, PDF p. 65')

# ---------------- section 12: after Udorn ----------------
ATT = [('Udorn', '26 Jul 1968', 1968 + 206 / 365), ('Ubon', '28 Jul 1969', 1969 + 208 / 365), ('Ubon', 'Jan 1970', 1970 + 12 / 365),
       ('U-Tapao', '10 Jan 1972', 1972 + 9 / 365), ('Ubon', '4 Jun 1972', 1972 + 155 / 365)]
for k in range(1, 6):
    fig, ax = canvas(); T(ax, W / 2, 900, 'ATTACKS ON THE AIR FORCE IN THAILAND, THROUGH JUNE 1972', size=32, font=MONO, color=GOLD, ha='center')
    x0, x1, y = 220, 1700, 560; ax.plot([x0, x1], [y, y], color='#4A4D49', lw=3)
    X = lambda t: x0 + (t - 1968) / (1972.6 - 1968) * (x1 - x0)
    for yr in range(1968, 1973): ax.plot([X(yr), X(yr)], [y - 12, y + 12], color='#4A4D49', lw=3); T(ax, X(yr), y - 60, str(yr), size=28, font=MONO, ha='center', color=MUTED)
    for i, (b, d, t) in enumerate(ATT[:k]):
        cur = i == k - 1; col = GOLD if (cur or i == 0) else PAPER; up = i % 2 == 0
        ax.add_patch(Circle((X(t), y), 16 if cur else 11, color=RED if i == 0 else col, zorder=4))
        yy = y + 140 if up else y - 170
        ax.plot([X(t), X(t)], [y, yy - 64 if up else yy + 50], color=col, lw=2)
        T(ax, X(t), yy, b, size=44 if cur else 36, font=HEAD, weight='bold', ha='center', color=col)
        T(ax, X(t), yy - 44, d, size=26, ha='center', color=MUTED)
    if k == 5: T(ax, W / 2, 230, 'Five attacks, three bases. Every one came in the dark.', size=44, ha='center', font=HEAD, weight='bold')
    src(ax, B + ', PDF pp. 28-34'); save5(fig, f'V5_attacks_{k}')
NEEDS = ['Fencing', 'Lighting', 'Trip flares', 'More security police', 'Sentry dogs and handlers', 'Stronger bunkers', 'Roads',
         'Cleared ground', 'Free-fire zones', 'Radios and vehicles']
for k, upto in ((1, 4), (2, 7), (3, 10)):
    fig, ax = canvas(); T(ax, W / 2, 940, 'WHAT THE REPORT SAID WAS NEEDED', size=34, font=MONO, color=GOLD, ha='center')
    for i, n in enumerate(NEEDS):
        col, row = i // 5, i % 5; on = i < upto; new = upto - 3 <= i < upto if k > 1 else i < upto
        T(ax, 380 + col * 700, 780 - row * 110, n, size=54, font=HEAD, weight='bold', color=(GOLD if new and on else (PAPER if on else '#2A2D2B')))
    src(ax, U + ', PDF p. 51'); save5(fig, f'V5_needs_{k}')
for name, kick, line1, line2 in (('V5_map_ubon70', 'UBON · JANUARY 1970', 'A villager\'s warning', 'the base was on alert hours before'),
                                 ('V5_map_ubon69', 'UBON · JULY 1969', 'A sentry and his dog', 'detected the sappers as they left')):
    fig, ax = canvas(); draw_map(ax, hi=('Ubon',), show=('Udorn', 'Ubon', 'U-Tapao'))
    side(ax, [(kick, 30, GOLD, MONO), (line1, 52, PAPER, HEAD), (line2, 34, PAPER, BODY)])
    src(ax, 'Natural Earth (public domain); ' + B + ', PDF pp. 29, 52'); save5(fig, name)

# ---------------- section 13: the question and the end ----------------
QN = [(1, 'Udorn'), (2, 'Ubon'), (3, 'Korat'), (4, 'Takhli'), (5, 'Nakhon Phanom'), (6, 'U-Tapao')]
for k in range(0, 8):
    fig, ax = canvas(); draw_map(ax, hi=tuple(n for i, n in QN[:k]) if k < 7 else tuple(n for _, n in QN), numbered=True,
                                 show=[n for _, n in QN[:min(k, 6)]] if k else [])
    side(ax, [('WERE YOU STATIONED IN THAILAND?', 26, GOLD, MONO), ('Tell us the number,', 48, PAPER, HEAD), ('and the year', 48, PAPER, HEAD)]
         + ([('Or somewhere else?', 40, GOLD, HEAD), ('We read every comment.', 30, MUTED, BODY)] if k == 7 else []))
    src(ax, 'Natural Earth (public domain)'); save5(fig, f'V5_question_{k}')
fact_ov('V5_ov_corrections', 'IF THE RECORD GOT SOMETHING WRONG', 'Tell us.', 'We post corrections.', bigsize=150, color=GOLD)
def top_banner(name, kicker, text, pill=None):
    fig, ax = canvas(True)
    panel(ax, 260, 900, 1400, 140, alpha=0.72); x = 310
    if pill:
        ax.add_patch(FancyBboxPatch((x, 925), 330, 90, boxstyle='round,pad=0,rounding_size=45', fc='#C4302B', ec='none'))
        T(ax, x + 165, 955, pill, size=40, font=HEAD, weight='bold', ha='center', color='#FFFFFF'); x += 370
    T(ax, x, 985, kicker, size=26, font=MONO, color=GOLD)
    fit_text(fig, ax, x, 930, text, 46, 1610 - x, font=HEAD, weight='bold')
    save5(fig, name, True)
top_banner('V5_end_sub', 'IF YOU WATCHED TO HERE', 'Subscribe, and tap the bell', pill='SUBSCRIBE')
top_banner('V5_end_like', 'IF THIS TOLD YOU SOMETHING NEW', 'A like helps it reach more people who served')
top_banner('V5_end_next', 'NEXT', 'The sentry dogs that guarded the Thai bases')
print(len(made), 'graphics')
