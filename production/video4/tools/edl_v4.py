# Video 4 edit decision list: one picture per beat (a beat may be split in two), film snapped to real shot cuts,
# every film shot labelled for what it is, facts laid over film in the first 35 seconds, end-screen overlays along the top.
import json, os, bisect
S = '/tmp/claude-0/s/442011283251/scratchpad/v4/'
P = '/home/user/Demo-Channel/production/video4/'
FPS = 30; SPEED = 0.9
beats = json.load(open('/home/user/Demo-Channel/research/data/video4_beats.json'))
G = lambda n: P + 'graphics/' + n + '.png'
DZ = lambda n: P + 'documents/' + n + '_zoom.png'
DP = lambda n: P + 'documents/' + n + '_page.png'
def F(film, t, at=False, ov=()): return ('film', film, t, at, tuple(G(o) for o in ov))
def E(t, ov=()): return ('endfilm', 'TUY', t, False, tuple(G(o) for o in ov))

A = {
 # 1. Opening: film from the first frame, with the facts laid over it (no text-only card before 35 s)
 1: F('FRI', 131.0, ov=['V4_ov_safe']), 2: F('FRI', 232.0, ov=['V4_ov_safe']), 3: F('FRI', 1517.0, ov=['V4_ov_71']), 4: F('FRI', 1533.0, ov=['V4_ov_71']),
 5: F('FRI', 309.0), 6: F('FRI', 346.0, ov=['V4_ov_34']), 7: None, 8: F('FRI', 474.0, ov=['V4_ov_4sq']),
 9: G('V4_brand'), 10: F('TUY', 9.0), 11: F('TUY', 24.0, ov=['V4_sub_0']), 12: F('TUY', 66.0, ov=['V4_sub_1']), 13: F('TUY', 86.0, ov=['V4_sub_2']),
 14: G('V4_promise'), 15: G('V4_promise'),
 # 2. The safe choice
 16: DP('G_cover'), 17: DZ('G_incentive'), 18: G('V4_q_incentive'), 19: G('V4_q_haven'), 20: DZ('T_havens'), 21: G('V4_q_havens'),
 22: DZ('G_incensed'), 23: DZ('G_incensed'), 24: G('V4_q_incensed'), 25: F('FRI', 122.0), 26: G('V4_n_400000'), 27: G('V4_n_7040'),
 28: [G('V4_1in57_0'), G('V4_1in57_1')],
 # 3. The call
 29: F('FRI', 188.0), 30: [G('V4_n_pueblo'), DZ('T_pueblo')], 31: G('V4_n_tet'), 32: F('FRI', 176.5), 33: G('V4_n_28'),
 34: DZ('T_76'), 35: DZ('T_76'), 36: G('V4_76'), 37: G('V4_us_17'), 38: G('V4_34_12234'), 39: DP('H_page'), 40: G('V4_us_went'), 41: G('V4_map_all'),
 42: F('FRI', 430.0, ov=['V4_ov_comment']), 43: F('FRI', 418.0, ov=['V4_ov_comment']),
 # 4. Number seven: Alabama
 44: G('V4_unit_7'), 45: G('V4_n_first'), 46: DZ('H_al'), 47: G('V4_map_7'), 48: DZ('N69_first'), 49: DZ('N69_kontum'), 50: G('V4_q_kontum'),
 51: G('V4_n_al_0'), 52: DZ('H_al'),
 # 5. Number six: Illinois
 53: G('V4_unit_6'), 54: DZ('H_il'), 55: G('V4_map_6'), 56: None, 57: G('V4_n_25000'), 58: DZ('N69_fuel'), 59: None,
 60: [DZ('N69_ambush'), G('V4_q_ambush')], 61: DZ('H_il'),
 # 6. Number five: New Mexico (the 188th's own film, and the Air Guard's 1970 film)
 62: G('V4_unit_5'), 63: F('TUY', 655.0), 64: F('FRI', 506.0), 65: G('V4_map_5'), 66: G('V4_af_flight'), 67: F('FRI', 484.0), 68: G('V4_n_355'),
 69: F('TUY', 920.0), 70: F('TUY', 870.0), 71: F('TUY', 812.45, True), 72: F('TUY', 330.0), 73: G('V4_af_sorties'), 74: G('V4_af_losses'),
 75: G('V4_rec_nm'), 76: G('V4_rec_nm'), 77: F('TUY', 848.0), 78: F('TUY', 425.0), 79: G('V4_q_brown'), 80: F('TUY', 555.0),
 # 7. Number four: Indiana
 81: G('V4_unit_4'), 82: DZ('H_in'), 83: G('V4_q_perse'), 84: None, 85: G('V4_rangers_ready'), 86: None, 87: G('V4_map_4'), 88: None, 89: None,
 90: G('V4_rangers_teams'), 91: G('V4_n_64'), 92: DZ('N69_streamer'), 93: [DZ('N69_elephant'), G('V4_q_elephant')], 94: DZ('N69_baby'),
 95: G('V4_rec_in'), 96: G('V4_rec_in'),
 # 8. Number three: Idaho
 97: G('V4_unit_3'), 98: DZ('H_id'), 99: G('V4_map_3'), 100: None, 101: G('V4_n_phanthiet'), 102: None, 103: None,
 104: DZ('N69_attack'), 105: DZ('N69_tower'), 106: DZ('N69_tower'), 107: DZ('N69_ammo'), 108: DZ('N69_jeep'), 109: DZ('N69_110'),
 110: G('V4_phanthiet'), 111: G('V4_n_79'), 112: G('V4_rec_id'), 113: G('V4_rec_id'),
 # 9. Number two: New Hampshire
 114: G('V4_unit_2'), 115: G('V4_nh_485'), 116: None, 117: G('V4_n_firstround'), 118: None, 119: DZ('N69_jungle'), 120: G('V4_q_jungle'),
 121: G('V4_q_jungle'), 122: G('V4_n_26aug'), 123: DZ('H_nh'), 124: G('V4_rec_nh'), 125: G('V4_rec_nh'), 126: G('V4_panel_19w'),
 # 10. Number one: Kentucky
 127: G('V4_unit_1'), 128: DZ('H_ky'), 129: None, 130: G('V4_map_1'), 131: DZ('N69_hue'), 132: None, 133: G('V4_n_19jun'),
 134: G('V4_rec_ky'), 135: G('V4_rec_ky'), 136: G('V4_rec_ky'), 137: [DZ('N69_infusion'), G('V4_q_infusion')], 138: G('V4_ky_7_9'),
 139: G('V4_panel_22w'), 140: DZ('H_ky'),
 # 11. The units that stayed home
 141: DP('H_page'), 142: DZ('H_ks'), 143: DZ('H_ks'), 144: DZ('H_hi'), 145: G('V4_us_stayed'), 146: [G('V4_kansas_hawaii'), DZ('N69_7040')],
 147: G('V4_n_4311'), 148: None, 149: G('V4_n_97'), 150: G('V4_states_0'), 151: G('V4_states_1'), 152: G('V4_n_strangers'), 153: None, 154: None,
 # 12. Your turn
 155: G('V4_n_12dec'), 156: DZ('N70_proclamation'), 157: G('V4_medals'), 158: G('V4_safe_end'), 159: F('FRI', 1570.0, True),
 160: G('V4_question_1'), 161: G('V4_question_2'), 162: G('V4_question_3'), 163: G('V4_question_4'), 164: G('V4_question_5'), 165: G('V4_question_6'),
 166: G('V4_question_7'), 167: G('V4_question_7'), 168: G('V4_question_8'), 169: G('V4_question_8'), 170: G('V4_question_8'),
 171: F('TUY', 589.5, True), 172: E(880.0, ['V4_end_sub']), 173: E(882.0, ['V4_end_like']), 174: E(889.0, ['V4_end_next']), 175: E(893.0, ['V4_end_next']),
 176: E(898.0, ['V4_end_next']),
}
from edl_v4_army import ARMY   # the beats shown with Army film of the same years (chosen from the contact sheets)
for k, v in ARMY.items():
    assert A[k] is None, k; A[k] = v
assert sorted(A) == list(range(1, len(beats) + 1)), 'every beat needs a picture'
assert all(v is not None for v in A.values()), [k for k, v in A.items() if v is None]
for v in A.values():
    for x in (v if isinstance(v, list) else [v]):
        if isinstance(x, str): assert os.path.exists(x), x
        elif x[0] in ('film', 'endfilm'):
            for o in x[4]: assert os.path.exists(o), o

FILES = {'TUY': 'TUYHOA_188TFS_1969.mp4', 'FRI': 'FRIENDS_ANG_1970_640.mp4', 'ENG': 'ENGINEERS_1968_640.mp4', 'EAG': 'SCREAMING_EAGLES_1967_640.mp4',
         'FOU': 'FOURTH_INF_1969_640.mp4'}
SH = {k: json.load(open(S + f'shots/{c}_shots.json')) for k, c in (('TUY', 'TUYHOA'), ('FRI', 'FRIENDS'), ('ENG', 'ENGINEERS_1968'), ('EAG', 'SCREAMING_EAGLES_1967'), ('FOU', 'FOURTH_INF_1969'))
      if os.path.exists(S + f'shots/{c}_shots.json')}
DUR = {k: v['dur'] for k, v in SH.items()}
CUTS = {k: [0.0] + [c for c in v['cuts'] if c > 0.4] for k, v in SH.items()}
if os.path.exists(S + 'shots/EAG_finecuts.json'):   # a finer cut search for the 101st film, which has many soft cuts
    CUTS['EAG'] = sorted(set(CUTS['EAG'] + json.load(open(S + 'shots/EAG_finecuts.json'))[1:-1]))
LABEL = {'TUY': G('LABEL_tuyhoa'), 'FRI': G('LABEL_friends'), 'ENG': G('LABEL_engineers'), 'EAG': G('LABEL_eagles'), 'FOU': G('LABEL_fourth')}
used = {k: [] for k in SH}
def snap(film, t, need, at=False):
    """The picture is taken from the shot that contains t, and must fit inside it without reusing footage."""
    c = CUTS[film]; i = bisect.bisect_right(c, t) - 1
    a = c[i] + 0.2; b = (c[i + 1] if i + 1 < len(c) else DUR[film]) - 0.1
    start = t if at else max(a, min(t - need / 2, b - need))
    ok = start >= a - 1e-6 and start + need <= b and not any(start < e and start + need > s0 for s0, e in used[film])
    used[film].append((start, start + need)); return round(start, 3), ok

segs, short = [], []
for x in beats:
    n = x['beat']; f0 = int(round(x['start'] * FPS)); f1 = int(round(x['end'] * FPS)); frames = f1 - f0
    v = A[n]; parts = v if isinstance(v, list) else [v]
    k = len(parts); cut = [f0 + round(frames * j / k) for j in range(k + 1)]
    for j, pv in enumerate(parts):
        fr = cut[j + 1] - cut[j]; sid = f'{n:03}' + ('abc'[j] if k > 1 else ''); ov = []
        if isinstance(pv, tuple) and pv[0] == 'film':
            st, fits = snap(pv[1], pv[2], fr / FPS * SPEED + 0.3, pv[3])
            if not fits: short.append(sid)
            base = dict(kind='film', film=pv[1], t=st); ov = [LABEL[pv[1]], *pv[4]]
        elif isinstance(pv, tuple) and pv[0] == 'endfilm':
            base = dict(kind='endfilm', film=pv[1], t=pv[2]); ov = [G('V4_end_overlay'), *pv[4]] if False else list(pv[4])
        else:
            base = dict(kind='image', paths=[pv], motion='kb' if '/documents/' in pv else 'static')
        segs.append(dict(beat=n, id=sid, f0=cut[j], frames=fr, base=base, ov=ov, fade_in=0, fade_out=0))
# the end-screen background runs on from one beat to the next without a jump
for k in range(1, len(segs)):
    if segs[k]['base']['kind'] == 'endfilm' and segs[k - 1]['base']['kind'] == 'endfilm':
        segs[k]['base']['t'] = round(segs[k - 1]['base']['t'] + segs[k - 1]['frames'] / FPS * SPEED, 3)
segs[0]['fade_in'] = 12
for k, s in enumerate(segs):   # cards fade in on their first appearance only
    pth = str(s['base'].get('paths', [''])[0])
    recent = [str(x['base'].get('paths', [''])[0]) for x in segs[max(0, k - 3):k]]
    if ('V4_unit_' in pth or 'V4_brand' in pth or 'V4_promise' in pth) and pth not in recent: s['fade_in'] = 9
segs[-1]['fade_out'] = 30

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
tot = sum(s['frames'] for s in segs); kinds = {}
for s in segs:
    key = s['base']['kind'] + ('/' + s['base'].get('motion', '') if s['base']['kind'] == 'image' else '/' + s['base'].get('film', ''))
    kinds[key] = kinds.get(key, 0) + 1
print('segments', len(segs), 'frames', tot, '=', round(tot / FPS, 2), 's', kinds)
print('film shots that run past a cut or reuse footage:', short)
