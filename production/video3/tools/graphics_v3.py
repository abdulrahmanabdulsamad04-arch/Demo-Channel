# Video 3 graphics. Every number comes from research/VIDEO3_FACTS.md (read from the report page images).
import sys, os, textwrap
sys.path.insert(0, '/home/user/Demo-Channel/production/tools/graphics')
import gfx
from gfx import *  # canvas, T, rule, palette, fonts, W, H, Rectangle, FancyBboxPatch, plt
OUT3 = '/home/user/Demo-Channel/production/video3/graphics'
os.makedirs(OUT3, exist_ok=True)
NS = GOLD; OTH = '#6F7A86'; RED = '#D2673F'; GREEN = '#8FB37A'
made = []
def save3(fig, name, transparent=False):
    p = os.path.join(OUT3, name + '.png')
    fig.savefig(p, dpi=100, transparent=transparent, facecolor=None if transparent else BG)
    plt.close(fig); made.append(name); return p
def src(ax, s): T(ax, 80, 48, 'Source: ' + s, size=22, font=MONO, color=MUTED)

D69 = 'Asst. Secretary of Defense (Manpower & Reserve Affairs), "Project One Hundred Thousand," Dec 1969'
D68 = 'Asst. Secretary of Defense (Manpower & Reserve Affairs), "Project One Hundred Thousand," 1968'
V89 = 'HumRRO for the Asst. Secretary of Defense, "Effects of Military Experience on the Post-Service Lives...," Dec 1989'

def fit_text(fig, ax, x, y, s, size, maxw, **kw):
    while True:
        t = T(ax, x, y, s, size=size, **kw); fig.canvas.draw()
        if t.get_window_extent(fig.canvas.get_renderer()).width <= maxw or size <= 40: return t
        t.remove(); size -= 6

def card(name, kicker, title, sub=None, color=PAPER, size=120):
    fig, ax = canvas(); T(ax, W / 2, 640, kicker, size=34, font=MONO, color=GOLD, ha='center')
    fit_text(fig, ax, W / 2, 500, title, size, 1700, font=HEAD, weight='bold', ha='center', color=color); rule(ax, W / 2 - 110, 430, 220)
    if sub: T(ax, W / 2, 340, sub, size=40, ha='center', color=MUTED)
    save3(fig, name)

def numcard(name, big, line, top, s, color=PAPER, sub=None):
    fig, ax = canvas(); T(ax, W / 2, 860, top, size=34, font=MONO, color=GOLD, ha='center')
    fit_text(fig, ax, W / 2, 520, big, 200, 1640, font=HEAD, weight='bold', ha='center', color=color)
    rule(ax, W / 2 - 100, 440, 200); fit_text(fig, ax, W / 2, 360, line, 48, 1700, ha='center')
    if sub: fit_text(fig, ax, W / 2, 270, sub, 36, 1700, ha='center', color=MUTED)
    src(ax, s); save3(fig, name)

def bigtwo(name, a, al, b, bl, top, s, ca=PAPER, cb=PAPER, sub=None):
    fig, ax = canvas(); T(ax, W / 2, 860, top, size=34, font=MONO, color=GOLD, ha='center')
    fit_text(fig, ax, W / 2 - 400, 560, a, 160, 760, font=HEAD, weight='bold', ha='center', color=ca); fit_text(fig, ax, W / 2 - 400, 470, al, 40, 760, ha='center', color=MUTED)
    fit_text(fig, ax, W / 2 + 400, 560, b, 160, 760, font=HEAD, weight='bold', ha='center', color=cb); fit_text(fig, ax, W / 2 + 400, 470, bl, 40, 760, ha='center', color=MUTED)
    if sub: T(ax, W / 2, 300, sub, size=38, ha='center', color=MUTED)
    src(ax, s); save3(fig, name)

def quote(name, q, who, s, size=72, sub=None):
    fig, ax = canvas()
    lines = textwrap.wrap('“' + q + '”', width=int(1500 / (size * 0.42)))
    y0 = 560 + (len(lines) - 1) * size * 0.62
    for i, l in enumerate(lines): T(ax, W / 2, y0 - i * size * 1.25, l, size=size, font=HEAD, weight='bold', style='italic', ha='center')
    yb = y0 - len(lines) * size * 1.25 - 40; rule(ax, W / 2 - 100, yb + 20, 200)
    T(ax, W / 2, yb - 50, who, size=36, ha='center', color=MUTED)
    if sub: T(ax, W / 2, yb - 140, sub, size=46, ha='center', color=GOLD, font=HEAD, weight='bold')
    src(ax, s); save3(fig, name)

def bars(name, title, items, s, unit='%', sub=None, mx=None, digits=1):
    """items: (label, value, color, dim?)"""
    fig, ax = canvas(); T(ax, 160, 900, title, size=34, font=MONO, color=GOLD)
    n = len(items); gap = min(170, 560 / max(n - 1, 1)) if n > 1 else 0
    mx = mx or max(v for _, v, *_ in items)
    y0 = 520 + (n - 1) * gap / 2
    for i, it in enumerate(items):
        lab, v, c = it[:3]; dim = len(it) > 3 and it[3]
        y = y0 - i * gap; L = max(1100 * v / mx, 6)
        ax.add_patch(Rectangle((640, y - 38), L, 84, color=c, lw=0, alpha=0.28 if dim else 1))
        T(ax, 600, y, lab, size=44, ha='right', weight='bold', color=MUTED if dim else PAPER)
        val = (f'{v:.{digits}f}' if isinstance(v, float) and digits else f'{v:,}') + unit
        T(ax, 640 + L + 24, y, val, size=54, font=HEAD, weight='bold', color=MUTED if dim else PAPER)
    if sub: T(ax, 160, 200, sub, size=34, color=MUTED)
    src(ax, s); save3(fig, name)

def listcard(name, top, lines, s, size=56, hi=None):
    fig, ax = canvas(); T(ax, 160, 900, top, size=34, font=MONO, color=GOLD)
    for i, l in enumerate(lines):
        y = 780 - i * (size * 1.55)
        on = hi is None or i < hi
        T(ax, 200, y, l, size=size, font=HEAD, weight='bold', color=PAPER if on else '#2E3231')
    src(ax, s); save3(fig, name)

def tag(name, text, color=PAPER):
    fig, ax = canvas(True)
    t = T(ax, 0, 973, text, size=36, font=HEAD, weight='bold', color=color); fig.canvas.draw()
    w = t.get_window_extent(fig.canvas.get_renderer()).width + 60; t.set_x(110)
    ax.add_patch(FancyBboxPatch((80, 950), w, 72, boxstyle='round,pad=0,rounding_size=8', fc='#000000', ec=color, lw=3, alpha=0.7))
    save3(fig, name, True)

# ---------------- labels ----------------
tag('LABEL_army_1967', 'U.S. ARMY FILM · BASIC TRAINING · 1967')
tag('LABEL_army_ds', 'U.S. ARMY FILM · "DRILL SERGEANT" · THE BIG PICTURE')
tag('LABEL_army_archive', 'U.S. ARMY ARCHIVE FILM · EARLIER TRAINING')
fig, ax = canvas(True)
T(ax, W / 2, 930, 'From the record. If that was your era, help us get it right.', size=40, ha='center', color='#D8D2C4', halo=True)
save3(fig, 'V3_end_overlay', True)

# ---------------- legends and verdicts ----------------
LEG = [('1', 'They were mentally disabled', 'OVERSTATED', GOLD),
       ('2', 'They were all drafted', 'FALSE', RED),
       ('3', 'They were all sent to the infantry', 'HALF TRUE', GOLD),
       ('4', 'They failed as soldiers', 'PARTLY TRUE', GOLD),
       ('5', 'They died at far higher rates', 'UNPROVEN BY THIS RECORD', MUTED),
       ('6', 'It gave them a better life', 'NOT BY THE NUMBERS', RED)]
for n, text, verdict, vc in LEG:
    for with_v in (False, True):
        fig, ax = canvas(); T(ax, W / 2, 700, f'LEGEND {n}', size=36, font=MONO, color=GOLD, ha='center')
        fit_text(fig, ax, W / 2, 540, '“' + text + '”', 104, 1720, font=HEAD, weight='bold', style='italic', ha='center')
        rule(ax, W / 2 - 110, 470, 220)
        if with_v:
            t = fit_text(fig, ax, W / 2, 330, verdict, 92, 1500, font=HEAD, weight='bold', ha='center', color=vc); fig.canvas.draw()
            bb = t.get_window_extent(fig.canvas.get_renderer())
            ax.add_patch(FancyBboxPatch((bb.x0 - 40, bb.y0 - 34), bb.width + 80, bb.height + 60, boxstyle='round,pad=0,rounding_size=10', fc='none', ec=vc, lw=5))
            T(ax, W / 2, 210, 'THE RECORD SAYS', size=28, font=MONO, color=MUTED, ha='center')
        else:
            T(ax, W / 2, 360, 'checked against the Pentagon\'s own report', size=40, ha='center', color=MUTED)
        save3(fig, f'V3_legend_{n}' + ('_v' if with_v else ''))
# final scorecard, revealed one row at a time
for k in range(0, 7):
    fig, ax = canvas(); T(ax, 160, 960, 'SIX LEGENDS, CHECKED AGAINST THE RECORD', size=32, font=MONO, color=GOLD)
    for i, (n, text, verdict, vc) in enumerate(LEG):
        y = 840 - i * 128; on = i < k
        T(ax, 160, y, f'{n}.', size=48, font=HEAD, weight='bold', color=MUTED)
        fit_text(fig, ax, 240, y, '“' + text + '”', 50, 960, font=HEAD, weight='bold', color=PAPER if on else '#3A3E3C')
        if on: T(ax, 1760, y, verdict, size=40, font=HEAD, weight='bold', ha='right', color=vc)
    src(ax, D69 + '; ' + V89); save3(fig, f'V3_score_{k}')

# ---------------- opening ----------------
card('V3_card_title', 'PROJECT 100,000', 'Six legends, one record', 'checked against the Pentagon\'s own report, 1969', size=110)
numcard('V3_n_246000', '246,000', 'men taken under the new standards', 'OCTOBER 1966 – SEPTEMBER 1969', D69)
fig, ax = canvas(); T(ax, W / 2, 640, 'A CRUEL NICKNAME', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 500, 'We won\'t repeat it here.', size=96, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 430, 220)
T(ax, W / 2, 340, 'These were men who served.', size=40, ha='center', color=MUTED); save3(fig, 'V3_nickname')
for k in range(1, 6):
    listcard(f'V3_legends_{k}', 'THE LEGENDS', ['They couldn\'t read.', 'They were all drafted.', 'They were all sent to the infantry.',
             'They failed as soldiers.', 'They died at far higher rates.'], D69, size=62, hi=k)
listcard('V3_file', 'WHAT THE PENTAGON TRACKED', ['schooling', 'training', 'jobs', 'promotions', 'punishments', 'deaths'], D69, size=58)

# ---------------- what it was ----------------
quote('V3_q_unfit', 'more than one-third of the men reaching military age each year were declared unfit for service', 'The Pentagon, 1968', D68, size=64)
numcard('V3_n_600000', '600,000', 'rejected every year · half failed the mental standards', 'BEFORE THE PROGRAM', D68, sub='the written tests and the schooling rules')
numcard('V3_n_aug1966', '23 Aug 1966', 'Robert McNamara announces it, to the Veterans of Foreign Wars', 'SECRETARY OF DEFENSE', V89)
bigtwo('V3_two_causes', 'War on Poverty', 'President Johnson\'s program', 'Vietnam', 'the growing need for men', 'TWO THINGS AT ONCE', V89)
numcard('V3_n_step', '1965', 'McNamara asks Congress for a smaller training program', 'BEFORE PROJECT 100,000', V89, sub='Congress turned it down', color=MUTED)
quote('V3_q_lbj', 'The Nation can never again afford to deny to men who can effectively serve their Country the obligation — and the right — to share in a basic responsibility of citizenship.',
      'President Lyndon Johnson, message to Congress, 6 March 1967', D68 + ' (quoting the President)', size=56)
bigtwo('V3_goal_name', '40,000', 'the goal, first year', '100,000', 'about this many a year after', 'WHERE THE NAME CAME FROM', D69)
bigtwo('V3_goal_vs', '235,000', 'the 3-year goal', '246,000', 'taken', 'OCTOBER 1966 – SEPTEMBER 1969', D69, cb=GOLD)

# ---------------- what it promised ----------------
quote('V3_q_perf', 'performance standards have not been lowered', 'The Pentagon\'s promise', D69, size=84)
quote('V3_q_stigma', 'They are not singled out or stigmatized in any manner.', 'The Pentagon\'s promise', D69, size=80)
numcard('V3_n_19000', '19,000', 'came in through a second door: physical problems that could be fixed', '"MEDICALLY REMEDIAL" MEN', D69, sub='83% were overweight or underweight cases · 17% needed surgery')
quote('V3_q_weight', 'grossly overweight or seriously underweight', 'Most of the medically remedial men', D69, size=84)
quote('V3_q_comparable', 'very comparable to those of a cross section of servicemen', 'The Pentagon, on the medically remedial men', D69, size=76)
numcard('V3_n_92', '92%', 'came in because the bar on the test was lowered', 'THE REST OF THIS VIDEO', D69, color=GOLD)
for k, rows in ((1, 1), (2, 2), (3, 3)):
    fig, ax = canvas(); T(ax, 160, 900, 'WHO THEY WERE  ·  OCT 1966 – JUN 1969', size=34, font=MONO, color=GOLD)
    T(ax, 1200, 790, 'New Standards', size=40, ha='center', color=NS, weight='bold'); T(ax, 1580, 790, 'Other men', size=40, ha='center', color=OTH, weight='bold')
    R = [('Average age', '20.3', '20.2'), ('Not white', '41.2%', '9.1%'), ('Home in the South', '49.3%', '27.7%')]
    for i, (a, b, c) in enumerate(R):
        y = 640 - i * 170; on = i < rows
        T(ax, 160, y, a, size=60, font=HEAD, weight='bold', color=PAPER if on else '#2E3231')
        T(ax, 1200, y, b, size=72, font=HEAD, weight='bold', ha='center', color=NS if on else '#2E3231')
        T(ax, 1580, y, c, size=72, font=HEAD, weight='bold', ha='center', color=OTH if on else '#2E3231')
    src(ax, D69 + ', p. xiii–xiv'); save3(fig, f'V3_profile_{k}')
fig, ax = canvas(); T(ax, W / 2, 700, 'ONE NOTE ON WHAT YOU\'RE SEEING', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 560, 'U.S. Army film, 1967', size=96, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 490, 220)
T(ax, W / 2, 400, 'The films don\'t say whether any of these men were New Standards men.', size=40, ha='center', color=MUTED)
save3(fig, 'V3_film_note')

# ---------------- legend 1 ----------------
quote('V3_q_not_retarded', 'New Standards men are not \'mentally retarded\' as the term is generally used in the educational and psychological professions.',
      'The Pentagon, 1969, in the language of its time', D69, size=60)
def afqt(name, stage):
    fig, ax = canvas(); T(ax, 160, 920, 'ARMED FORCES QUALIFICATION TEST  ·  PERCENTILE', size=34, font=MONO, color=GOLD)
    x0, x1, y = 200, 1720, 520; X = lambda p: x0 + (x1 - x0) * p / 100
    ax.add_patch(Rectangle((x0, y - 35), x1 - x0, 70, color='#2A2D2B', lw=0))
    for p in (0, 10, 30, 50, 100):
        ax.plot([X(p), X(p)], [y - 50, y - 35], color=MUTED, lw=2); T(ax, X(p), y - 95, str(p), size=34, ha='center', color=MUTED)
    if stage >= 1:
        ax.add_patch(Rectangle((x0, y - 35), X(10) - x0, 70, color=RED, lw=0, alpha=0.9))
        T(ax, x0, 330, '0–10: still turned away', size=40, color=RED, weight='bold')
    if stage >= 2:
        ax.add_patch(Rectangle((X(10), y - 35), X(30) - X(10), 70, color=NS, lw=0, alpha=0.9))
        T(ax, x0, 260, '10–30: now accepted  (without a high school diploma, extra aptitude tests too)', size=40, color=NS, weight='bold')
    if stage >= 3:
        for p, lab, c, top in ((13.6, 'New Standards, middle: 13.6', NS, 700), (56.8, 'Other men, middle: 56.8', OTH, 800)):
            ax.plot([X(p), X(p)], [y + 40, top - 20], color=c, lw=4)
            T(ax, X(p) - 6, top, lab, size=40, font=HEAD, weight='bold', color=c)
    src(ax, D69 + ', p. vi, x, xiii'); save3(fig, name)
afqt('V3_afqt_0', 0); afqt('V3_afqt_1', 1); afqt('V3_afqt_2', 2); afqt('V3_afqt_3', 3)
numcard('V3_n_1in10', '1 in 10', 'young men still turned away for mental reasons', 'UNDER THE NEW STANDARDS', D69, sub='about 200,000 in every year group')
quote('V3_q_lowered', 'Mental standards were lowered — not eliminated.', 'The Pentagon, 1969', D69, size=84)
bars('V3_reading', 'READING LEVEL  ·  MEDIAN SCHOOL GRADE', [('New Standards', 6.3, NS), ('Other men', 10.9, OTH)], D69 + ', p. xiii', unit='', mx=12)
bars('V3_below4', 'READING BELOW THE 4TH GRADE', [('New Standards', 13.3, NS), ('Other men', 1.1, OTH)], D69 + ', p. xiii')
bars('V3_hsgrad', 'FINISHED HIGH SCHOOL', [('New Standards', 45.2, NS), ('Other men', 76.4, OTH)], D69 + ', p. xiii', mx=100)
numcard('V3_n_47', '47%', 'had failed or repeated a school grade', 'NEW STANDARDS MEN', D69 + ', p. xiii', color=GOLD)
bigtwo('V3_reading_class', '4th grade', 'reading level going in', '6th grade', 'coming out', 'ARMY READING CLASSES  ·  ABOUT 10,000 MEN A YEAR', D69 + ', p. xxii', cb=GOLD)

# ---------------- legend 2 ----------------
numcard('V3_n_53', '53%', 'of the New Standards men were volunteers', 'OCTOBER 1966 – SEPTEMBER 1969', D69 + ', p. x', color=GOLD)
bigtwo('V3_vol', '130,000', 'volunteered', '63,000', 'of them for the Army and the Marine Corps', 'THE VOLUNTEERS', D69 + ', p. x')
numcard('V3_n_65603', '65,603', 'New Standards men the Army took through the draft', 'FIRST 22 MONTHS · OCT 1966 – JUL 1968', D68 + ', Table A-4')
numcard('V3_n_26628', '26,628', 'of them had earlier been put in the draft\'s I-Y class', 'FIRST 22 MONTHS', D68 + ', Table A-4', color=GOLD, sub='men the services would take "during times of war or national emergency declared by Congress"')
for k, hi in ((0, None), (1, 'Army')):
    items = [('Army', 74.8, NS), ('Marine Corps', 3.9, NS), ('Navy', 0.0, NS), ('Air Force', 0.0, NS)]
    items = [(a, b, c, hi is not None and a != hi) for a, b, c in items]
    bars(f'V3_drafted_{k}', 'SHARE OF NEW STANDARDS MEN TAKEN THROUGH THE DRAFT  ·  FIRST 22 MONTHS', items, D68 + ', Table A-4', mx=100,
         sub='Army: 65,603 of 87,757 · Marine Corps: 463 of 11,727 · Navy and Air Force: all volunteers')
quote('V3_q_equalize', 'To broaden the opportunities for enlistment and equalize the obligations for military service.', 'The first of the Pentagon\'s three stated reasons', D68, size=66)
numcard('V3_n_half_drafted', 'About half', 'said they were drafted', 'A SAMPLE OF THESE MEN, ASKED IN 1986–87', V89)

# ---------------- legend 3 ----------------
bars('V3_combat', 'ASSIGNED TO COMBAT SKILLS  ·  ALL SERVICES', [('New Standards', 37, NS), ('Other men', 23, OTH)], D69 + ', p. xvii', mx=100, digits=0)
bars('V3_army_inf', 'ARMY  ·  INFANTRY, GUN CREWS & RELATED SKILLS', [('New Standards', 41.2, NS), ('Other soldiers', 31.1, OTH)], D69 + ', Table E-2', mx=100)
for k, hi in ((0, None), (1, 'Marine Corps')):
    items = [('Army', 41, NS), ('Navy', 33, NS), ('Air Force', 0, NS), ('Marine Corps', 56, NS)]
    items = [(a, b, c, hi is not None and a != hi) for a, b, c in items]
    bars(f'V3_combat_svc_{k}', 'NEW STANDARDS MEN IN COMBAT SKILLS, BY SERVICE', items, D69 + ', p. xvii', mx=100, digits=0)
quote('V3_q_complex', 'a high failure rate in complex courses, such as electronics maintenance', 'The Pentagon, 1969', D69, size=72)
bigtwo('V3_electronics', '1 in 70', 'New Standards men', '1 in 13', 'other men', 'BECAME ELECTRONICS REPAIRMEN', D69 + ', Table E-1 (1.4% vs 7.5%)', ca=GOLD)
numcard('V3_n_63', '63%', 'were not in combat skills', 'NEW STANDARDS MEN', D69 + ', p. xvii', color=GOLD)
listcard('V3_jobs', 'THEIR MOST COMMON JOBS', ['infantry and artillery · food service', 'supply · administration', 'equipment repair · wire communications',
         'seamanship · combat engineering', 'military police'], D69 + ', p. xvii', size=56)
quote('V3_q_softskill', 'automotive mechanics, construction workers, telephone lineman, truck drivers, policemen, cooks, and skilled workers in many other civilian occupations',
      'What the Pentagon said these jobs could lead to', D69, size=56)

# ---------------- legend 4 ----------------
for k, items in ((0, [('New Standards', 94.6, NS), ('Other men', 97.5, OTH)]),
                 (1, [('Army', 96.3, NS, True), ('Navy', 91.4, NS, True), ('Air Force', 90.8, NS, True), ('Marine Corps', 88.9, NS)])):
    bars(f'V3_basic_{k}', 'GRADUATED BASIC TRAINING' + ('  ·  NEW STANDARDS MEN, BY SERVICE' if k else ''), items, D69 + ', p. xv', mx=100)
bars('V3_basic_years', 'GRADUATED BASIC TRAINING  ·  NEW STANDARDS MEN, BY YEAR', [('1st year', 96.0, NS), ('2nd year', 95.6, NS), ('3rd year', 92.7, RED)], D69 + ', p. xv', mx=100)
bars('V3_skill', 'DROPPED OUT OF SKILL TRAINING', [('New Standards', 10, NS), ('Other men', 4, OTH)], D69 + ', p. xvi', mx=30, digits=0)
for k, items in ((0, [('New Standards', 55, NS), ('Other men', 65, OTH)]),
                 (1, [('Army: NS', 73, NS), ('Army: others', 85, OTH)]),
                 (2, [('Navy: NS', 6, NS), ('Navy: others', 54, OTH)])):
    bars(f'V3_promo_{k}', 'REACHED E-4 OR E-5 AFTER 22–24 MONTHS', items, D69 + ', p. xviii', mx=100, digits=0)
bars('V3_ratings', 'ARMY  ·  RATED GOOD OR EXCELLENT BY SUPERVISORS', [('New Standards', 98, NS), ('Other soldiers', 99, OTH)], D69 + ', p. xix', mx=100, digits=0)
bars('V3_njp', 'NON-JUDICIAL PUNISHMENT  ·  22–24 MONTHS', [('New Standards', 13.4, NS), ('Other men', 8.2, OTH)], D69 + ', p. xx', mx=30)
bars('V3_cm', 'COURT-MARTIALED  ·  22–24 MONTHS', [('New Standards', 3.0, NS), ('Other men', 1.4, OTH)], D69 + ', p. xxi', mx=10)
bars('V3_attr', 'LEFT THE SERVICE EARLY  ·  WITHIN 22–24 MONTHS', [('New Standards', 12.2, NS), ('Other men', 6.6, OTH)], D69 + ', p. xxiii', mx=30)
bars('V3_attr_race', 'NEW STANDARDS MEN WHO LEFT EARLY  ·  BY RACE', [('Black', 9.4, NS), ('White', 14.1, NS)], D69 + ', p. xxiv', mx=30,
     sub='"This difference occurs in all Services."')
numcard('V3_n_reenlist', '6%', 'of the Army\'s New Standards men signed up for another tour', 'FEW STAYED ON', D69 + ', p. xxiv',
        sub='Two-thirds did not meet the rule: pass three aptitude tests')
quote('V3_q_notlarge', 'The differences are not large.', 'The Pentagon\'s verdict, 1969', D69, size=110)

# ---------------- legend 5 ----------------
bars('V3_causes', 'WHY NEW STANDARDS MEN LEFT EARLY', [('Performance or behavior', 46, OTH), ('Medical', 32, OTH), ('Death', 11, RED), ('Other', 11, OTH)], D69 + ', p. xxiv', mx=60, digits=0)
numcard('V3_n_1_1', '1.1%', 'had died by 30 June 1969', 'NEW STANDARDS MEN WHO ENTERED JULY 1967 – JUNE 1968', D69 + ', Table J-2', color=RED)
bars('V3_deaths', 'DIED BY 30 JUNE 1969  ·  ENTERED JULY 1967 – JUNE 1968', [('Army', 0.9, RED), ('Marine Corps', 3.7, RED), ('Air Force', 0.1, RED), ('Navy', 0.0, RED)], D69 + ', Table J-2', mx=5,
     sub='"The largest single cause of death is battlefield action."')
numcard('V3_n_nocompare', 'No figure', 'for the other men in this report', 'DEATH RATE FOR COMPARISON', D69, color=MUTED, sub='so this record can\'t say whether New Standards men died at a higher rate')
numcard('V3_n_vn56', '56%', 'of a sample of these men served some time in Vietnam', 'THE 1989 DEFENSE DEPARTMENT STUDY', V89, sub='average stay: 10 months · unrelated to race, schooling or branch')

# ---------------- legend 6 ----------------
quote('V3_q_purpose2', 'To use the training establishment of the Armed Forces to help these men become productive citizens when they return to civilian life.',
      'The second of the Pentagon\'s three stated reasons', D68, size=60)
numcard('V3_n_transition', '6%', 'of Army New Standards men leaving the service got Project Transition job training', 'THE PROMISE', D69 + ', p. xxii',
        sub='one reason: "early releases of Vietnam returnees"')
card('V3_card_1986', 'ALMOST TWENTY YEARS LATER', '1986 – 1987', 'Project 100,000 veterans vs men of the same ability, age, race and schooling who never served')
numcard('V3_n_4pc', '4%', 'still in uniform', 'BY 1986–87', V89, sub='on average they had served about two years')
numcard('V3_n_income', '\\$4,000 – \\$7,000', 'a year less than men who never served', 'THE VETERANS EARNED', V89, color=RED)
listcard('V3_worse', 'AT THE SAME AGE, THE VETERANS WERE', ['more likely to be out of work', 'less educated', 'more likely to be divorced'], V89, size=64)
quote('V3_q_vet89', 'In virtually every comparison drawn between the veteran and nonveteran samples, the civilians fared equally well or better.',
      'The 1989 Defense Department study', V89, size=60)

# ---------------- what the men said ----------------
for k in (1, 2, 3):
    items = [('Helped', 49.8, GREEN), ('Hurt', 13.6, RED), ('No difference', 36.6, OTH)]
    items = [(a, b, c, i >= k) for i, (a, b, c) in enumerate(items)]
    bars(f'V3_said_{k}', 'WHAT THE VETERANS SAID SERVICE DID FOR THEIR CAREERS', items, V89 + ' (295 men)', mx=80)
bars('V3_said_race', 'SAID SERVICE HELPED THEIR CAREERS', [('Black veterans', 58.4, GREEN), ('Others', 45.4, OTH)], V89, mx=80)
fig, ax = canvas(); T(ax, W / 2, 760, 'HOW IT HELPED, IN THEIR WORDS', size=34, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 540, 'maturity  ·  training  ·  discipline', size=100, font=HEAD, weight='bold', ha='center'); rule(ax, W / 2 - 110, 460, 220)
T(ax, W / 2, 370, 'the answers that came up most', size=40, ha='center', color=MUTED); src(ax, V89); save3(fig, 'V3_how_helped')
quote('V3_q_tangible', 'Perhaps even more important are the less tangible benefits of improved work habits and a new sense of confidence in their ability to be effective in the adult world of work.',
      'The Pentagon, 1969', D69, size=54)
numcard('V3_n_320000', '320,000+', 'men came in under the lowered standards', 'BY 1971, WHEN IT ENDED', V89)

# ---------------- your turn ----------------
fig, ax = canvas(); T(ax, W / 2, 760, 'YOUR TURN', size=40, font=MONO, color=GOLD, ha='center')
T(ax, W / 2, 620, 'Did you serve with them?', size=84, font=HEAD, weight='bold', ha='center')
T(ax, W / 2, 490, 'What were they like? What happened to them?', size=54, ha='center')
T(ax, W / 2, 330, 'If the record got something wrong, tell us. We post corrections.', size=40, ha='center', color=GOLD)
save3(fig, 'V3_question')
print(len(made), 'graphics')
