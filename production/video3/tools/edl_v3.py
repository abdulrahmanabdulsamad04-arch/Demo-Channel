# Video 3 edit decision list: one picture per beat (a long beat may be split in two), snapped to real shot cuts, with labels and motion.
import json, os, bisect
S = '/tmp/claude-0/s/442011283251/scratchpad/v3/'
P = '/home/user/Demo-Channel/production/video3/'
FPS = 30; SPEED = 0.9
beats = json.load(open('/home/user/Demo-Channel/research/data/video3_beats.json'))
G = lambda n: P + 'graphics/' + n + '.png'
DZ = lambda n: P + 'documents/' + n + '_zoom.png'
DP = lambda n: P + 'documents/' + n + '_page.png'
def F(film, t, at=False): return ('film', film, t, at)   # at=True: start exactly at t (checked to fit the shot)

A = {
 1: F('BCT', 150), 2: F('BCT', 122.5), 3: F('BCT', 503.8), 4: F('BCT', 450), 5: G('V3_n_246000'), 6: G('V3_nickname'), 7: F('BCT', 329.3),
 8: G('V3_legends_2'), 9: G('V3_legends_3'), 10: G('V3_legends_5'), 11: DP('P69_cover'), 12: G('V3_file'), 13: DZ('P69_datafile'),
 14: G('V3_card_title'), 15: F('BCT', 683), 16: F('BCT', 966),
 17: DP('P69_intro'), 18: [DP('P69_intro'), DZ('P69_intro')], 19: F('BCT', 368), 20: [F('BCT', 141.45, True), F('BCT', 144.3, True)],
 21: DZ('P68_unfit'), 22: G('V3_n_600000'), 23: G('V3_n_aug1966'), 24: G('V3_n_aug1966'), 25: G('V3_two_causes'), 26: G('V3_two_causes'),
 27: G('V3_n_step'), 28: G('V3_n_step'), 29: DZ('P68_lbj'), 30: G('V3_q_lbj'), 31: G('V3_q_lbj'), 32: G('V3_goal_name'), 33: G('V3_goal_vs'), 34: G('V3_goal_vs'),
 35: G('V3_q_perf'), 36: F('BCT', 545), 37: G('V3_q_stigma'), 38: DZ('P69_datafile'), 39: DZ('P69_datafile'), 40: F('BCT', 117),
 41: G('V3_n_19000'), 42: G('V3_q_weight'), 43: DZ('P69_medrem'), 44: DZ('P69_medrem2'), 45: G('V3_q_comparable'), 46: G('V3_n_92'),
 47: G('V3_profile_1'), 48: G('V3_profile_2'), 49: G('V3_profile_3'), 50: G('V3_film_note'), 51: F('BCT', 428), 52: F('BCT', 1394.5),
 53: G('V3_legend_1'), 54: G('V3_legend_1'), 55: DZ('P69_notret'), 56: G('V3_afqt_0'), 57: G('V3_afqt_0'), 58: G('V3_afqt_0'),
 59: G('V3_afqt_1'), 60: G('V3_afqt_2'), 61: DZ('P69_lowered'), 62: G('V3_n_1in10'), 63: G('V3_n_1in10'), 64: F('BCT', 1378),
 65: DZ('P69_wwii'), 66: F('BCT', 755), 67: G('V3_afqt_3'), 68: G('V3_afqt_3'), 69: G('V3_reading'), 70: G('V3_reading'),
 71: G('V3_below4'), 72: G('V3_below4'), 73: G('V3_hsgrad'), 74: G('V3_n_47'), 75: DZ('P69_reading'), 76: G('V3_reading_class'),
 77: G('V3_legend_1_v'), 78: G('V3_legend_1_v'), 79: F('BCT', 521),
 80: G('V3_legend_2_v'), 81: G('V3_n_53'), 82: G('V3_vol'), 83: DZ('P69_volunteers'), 84: F('BCT', 112), 85: G('V3_n_65603'), 86: G('V3_n_65603'),
 87: G('V3_n_26628'), 88: DZ('P68_iy'), 89: DZ('P68_iy'), 90: F('BCT', 102.1, True), 91: F('BCT', 1102), 92: G('V3_drafted_0'), 93: G('V3_drafted_0'),
 94: G('V3_drafted_0'), 95: G('V3_drafted_1'), 96: F('BCT', 690), 97: DZ('P68_purpose1'), 98: DZ('P69_equitable'), 99: DZ('P69_equitable'),
 100: F('BCT', 1110), 101: G('V3_n_half_drafted'),
 102: G('V3_legend_3_v'), 103: G('V3_combat'), 104: G('V3_combat'), 105: F('BCT', 530), 106: DZ('P69_e2'), 107: G('V3_army_inf'),
 108: G('V3_combat_svc_1'), 109: G('V3_combat_svc_0'), 110: F('BCT', 826), 111: DZ('P69_courses'), 112: DZ('P69_courses'), 113: G('V3_q_complex'),
 114: G('V3_electronics'), 115: G('V3_electronics'), 116: F('BCT', 1056.6), 117: G('V3_n_63'), 118: DZ('P69_jobs'), 119: G('V3_jobs'), 120: G('V3_jobs'),
 121: DZ('P69_civil'), 122: G('V3_q_softskill'), 123: G('V3_q_softskill'), 124: F('BCT', 1045),
 125: G('V3_legend_4_v'), 126: G('V3_basic_0'), 127: G('V3_basic_0'), 128: G('V3_basic_1'), 129: G('V3_basic_years'), 130: G('V3_skill'), 131: G('V3_skill'),
 132: G('V3_promo_0'), 133: G('V3_promo_0'), 134: G('V3_promo_1'), 135: G('V3_promo_2'), 136: G('V3_promo_2'), 137: DZ('P69_navy'), 138: DZ('P69_navy'),
 139: DZ('P69_navy'), 140: DZ('P69_navy'), 141: DZ('P69_ratings'), 142: DZ('P69_lenient'), 143: DZ('P69_lenient'), 144: F('BCT', 624),
 145: G('V3_njp'), 146: G('V3_cm'), 147: DZ('P69_diploma'), 148: DZ('P69_diploma'), 149: F('BCT', 98), 150: G('V3_attr'), 151: DZ('P69_race'),
 152: G('V3_attr_race'), 153: G('V3_attr_race'), 154: G('V3_n_reenlist'), 155: DZ('P69_reenlist'), 156: DZ('P69_reenlist'), 157: F('BCT', 643.5, True),
 158: DZ('P69_verdict'), 159: DZ('P69_verdict'), 160: G('V3_q_notlarge'),
 161: G('V3_legend_5'), 162: DZ('P69_causes'), 163: G('V3_causes'), 164: G('V3_causes'), 165: DP('P69_tableJ2'), 166: DP('P69_tableJ2'),
 167: G('V3_n_1_1'), 168: G('V3_deaths'), 169: G('V3_deaths'), 170: G('V3_combat_svc_1'), 171: DZ('P69_j2'), 172: F('BCT', 1590), 173: F('BCT', 1601),
 174: G('V3_n_nocompare'), 175: G('V3_n_nocompare'), 176: G('V3_legend_5_v'), 177: G('V3_legend_5_v'), 178: F('BCT', 1480), 179: G('V3_n_vn56'), 180: G('V3_n_vn56'),
 181: G('V3_legend_6'), 182: G('V3_legend_6'), 183: DZ('P68_purpose2'), 184: G('V3_n_transition'), 185: G('V3_n_transition'), 186: DZ('P69_transition'),
 187: DZ('P69_toolate'), 188: G('V3_card_1986'), 189: G('V3_card_1986'), 190: DP('P89_cover'), 191: G('V3_card_1986'), 192: G('V3_n_4pc'), 193: G('V3_n_4pc'),
 194: G('V3_legend_6_v'), 195: G('V3_n_income'), 196: G('V3_worse'), 197: G('V3_worse'), 198: [DZ('P89_concl'), G('V3_q_vet89')], 199: G('V3_q_vet89'),
 200: F('BCT', 1545), 201: G('V3_said_1'), 202: G('V3_said_2'), 203: G('V3_said_3'), 204: G('V3_said_race'), 205: G('V3_how_helped'), 206: DZ('P69_tangible'),
 207: DZ('P69_tangible'), 208: G('V3_q_tangible'), 209: F('BCT', 1566), 210: F('BCT', 1620), 211: G('V3_n_320000'), 212: G('V3_n_320000'),
 213: G('V3_score_0'), 214: G('V3_score_1'), 215: G('V3_score_2'), 216: G('V3_score_3'), 217: G('V3_score_4'), 218: G('V3_score_5'), 219: G('V3_score_6'),
 220: F('BCT', 726), 221: DP('P69_cover'), 222: G('V3_question'), 223: F('BCT', 1555), 224: G('V3_question'),
 225: ('endfilm', 'BCT', 1508), 226: ('endfilm', 'BCT', 1508),
}
assert sorted(A) == list(range(1, len(beats) + 1)), 'every beat needs a picture'
for v in A.values():
    for x in (v if isinstance(v, list) else [v]):
        if isinstance(x, str): assert os.path.exists(x), x

FILES = {'BCT': 'BCT_1967_640'}   # only the dated 1967 film: the voiceover says the film is from 1967
DUR = {'BCT': 1703.0}
CUTS = {'BCT': [0.0] + [float(x) for x in open(S + 'films/cuts_BCT_all.txt')]}   # hard cuts plus both ends of every dissolve
LABEL = {'BCT': G('LABEL_army_1967')}
used = {k: [] for k in FILES}
def snap(film, t, need, at=False):
    """The picture is taken from the shot that contains t, and must fit inside it without reusing footage. No silent moves."""
    c = CUTS[film]; i = bisect.bisect_right(c, t) - 1
    a = c[i] + 0.2; b = (c[i + 1] if i + 1 < len(c) else DUR[film]) - 0.1
    start = t if at else max(a, min(t - need / 2, b - need))
    ok = start + need <= b and not any(start < e and start + need > s0 for s0, e in used[film])
    used[film].append((start, start + need)); return round(start, 3), ok

segs, short = [], []
for x in beats:
    n = x['beat']; f0 = int(round(x['start'] * FPS)); f1 = int(round(x['end'] * FPS)); frames = f1 - f0
    v = A[n]
    parts = v if isinstance(v, list) else [v]
    k = len(parts); cut = [f0 + round(frames * j / k) for j in range(k + 1)]
    for j, pv in enumerate(parts):
        fr = cut[j + 1] - cut[j]; sid = f'{n:03}' + ('abc'[j] if k > 1 else ''); ov = []
        if isinstance(pv, tuple) and pv[0] == 'film':
            st, fits = snap(pv[1], pv[2], fr / FPS * SPEED + 0.3, pv[3])
            if not fits: short.append(sid)
            base = dict(kind='film', film=pv[1], t=st)
            ov.append(LABEL[pv[1]])
        elif isinstance(pv, tuple) and pv[0] == 'endfilm':
            base = dict(kind='endfilm', film=pv[1], t=pv[2]); ov.append(G('V3_end_overlay'))
        else:
            base = dict(kind='image', paths=[pv], motion='kb' if '/documents/' in pv else 'static')
        segs.append(dict(beat=n, id=sid, f0=cut[j], frames=fr, base=base, ov=ov, fade_in=0, fade_out=0))
segs[-1]['base']['t'] = round(segs[-2]['base']['t'] + segs[-2]['frames'] / FPS * SPEED, 3)
segs[0]['fade_in'] = 15
for k, s in enumerate(segs):   # cards fade in on their first appearance only, not when the same card carries on or returns
    pth = str(s['base'].get('paths', [''])[0])
    recent = [str(x['base'].get('paths', [''])[0]) for x in segs[max(0, k - 3):k]]
    if ('V3_legend_' in pth or 'V3_card_' in pth) and pth not in recent: s['fade_in'] = 9
segs[-1]['fade_out'] = 45

def assign(run, k0, k1, total):
    T = sum(r['frames'] for r in run); acc = 0
    for r in run:
        r[k0] = round(1 + total * acc / T, 6); acc += r['frames']; r[k1] = round(1 + total * acc / T, 6)
i = 0
while i < len(segs):
    b = segs[i]['base']
    if b['kind'] != 'image': i += 1; continue
    j = i + 1
    while j < len(segs) and segs[j]['base']['kind'] == 'image' and segs[j]['base']['paths'] == b['paths']: j += 1
    T = sum(r['frames'] for r in segs[i:j]) / FPS
    total = max(0.03, min(0.07, 0.010 * T)) if b['motion'] == 'kb' else min(0.035, 0.005 * T)
    assign(segs[i:j], 'z0', 'z1', total); i = j
os.makedirs(S + 'edit', exist_ok=True)
json.dump(segs, open(S + 'edit/edl.json', 'w'), indent=0)
tot = sum(s['frames'] for s in segs)
kinds = {}
for s in segs:
    key = s['base']['kind'] + ('/' + s['base'].get('motion', '') if s['base']['kind'] == 'image' else '')
    kinds[key] = kinds.get(key, 0) + 1
print('segments', len(segs), 'frames', tot, '=', round(tot / FPS, 2), 's', kinds)
print('film shots that run past a cut:', short)
