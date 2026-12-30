# Video 5 edit decision list: one picture per beat (a beat may be split), film snapped inside real shots,
# every film shot labelled for what it is. None of the film shows the attack; shots under the attack narration say so.
import json, os, bisect
S = '/tmp/claude-0/s/442011283251/scratchpad/v5/'
P = '/home/user/Demo-Channel/production/video5/'
FPS = 30; SPEED = 0.9
beats = json.load(open('/home/user/Demo-Channel/research/data/video5_beats.json'))
G = lambda n: P + 'graphics/' + n + '.png'
DZ = lambda n: P + 'documents/V5DOC_' + n + '_zoom.png'
DP = lambda n: P + 'documents/V5DOC_' + n + '_page.png'
V2MAP = '/home/user/Demo-Channel/production/video2/documents/V2MAP_udorn.png'
def F(film, t, at=False, ov=()): return ('film', film, t, at, tuple(G(o) for o in ov))
def E(film, t, ov=()): return ('endfilm', film, t, False, tuple(G(o) for o in ov))
# film keys -> (source file, label). Several keys share one file, so the same footage is never used twice.
SRC = {'UD': 'UD', 'UDN': 'UD', 'C141': 'UD', 'C130': 'UD', 'TK': 'TK', 'NG': 'NG', 'DOG': 'DOG', 'SS': 'SS'}
LABEL = {'UD': G('LABEL_udorn'), 'UDN': G('LABEL_udorn_not'), 'C141': G('LABEL_c141'), 'C130': G('LABEL_c130'), 'TK': G('LABEL_takhli'),
         'NG': G('LABEL_hh43'), 'DOG': G('LABEL_dogs'), 'SS': G('LABEL_safeside')}
A = {
 # 1. Opening: film from the first frame, facts laid over it
 1: F('UD', 158.0, ov=['V5_ov_time']), 2: F('UD', 1503.0, ov=['V5_ov_corner']), 3: F('UD', 1421.0, ov=['V5_ov_first']),
 4: F('C141', 3533.5, ov=['V5_ov_c141']), 5: F('UD', 797.0, ov=['V5_ov_pows']), 6: F('UD', 752.0, ov=['V5_ov_guards']),
 7: G('V5_brand'), 8: G('V5_brand'), 9: F('UD', 1446.0, ov=['V5_sub_0']), 10: F('UD', 1460.0, ov=['V5_sub_1']), 11: F('UD', 1592.0, ov=['V5_sub_2']),
 12: G('V5_promise'), 13: DZ('letter'),
 # 2. The safe bases
 14: F('TK', 330.0), 15: G('V5_map_bases'), 16: DZ('immunity'), 17: DP('fig3'), 18: DP('fig3'), 19: DZ('foreign'), 20: F('SS', 899.5),
 21: G('V5_inside_outside'), 22: G('V5_n_300'), 23: DP('funds'), 24: DZ('funds'), 25: G('V5_insurgents'), 26: G('V5_insurgents'),
 27: G('V5_clashes_0'), 28: G('V5_clashes_1'), 29: DP('noind'), 30: DZ('noind'),
 # 3. Udorn, on the Air Force's own film of August 1967
 31: F('UD', 40.0), 32: F('UD', 96.0), 33: F('UD', 586.0), 34: F('UD', 864.0), 35: [F('UD', 1888.0), F('UD', 2420.0)],
 36: F('UD', 1716.0, ov=['V5_ov_432']), 37: F('NG', 1418.3, True), 38: F('NG', 1448.0), 39: F('UD', 2600.0), 40: F('UD', 925.0), 41: DP('cover'),
 # 4. Sentinel Echo
 42: V2MAP, 43: DZ('unfenced'), 44: DZ('normal'), 45: F('C141', 3523.0, ov=['V5_ov_echo']), 46: DZ('sentinel'), 47: DZ('eta'),
 48: G('V5_notreleased'), 49: DZ('later'), 50: DZ('extra'), 51: DZ('extra'), 52: G('V5_guards'), 53: DZ('onlyarmed'), 54: DZ('tsg'), 55: DZ('tsg'),
 56: F('TK', 1020.0), 57: [F('UD', 390.0), F('UD', 432.0)],
 # 5. 10:25 p.m.
 58: G('V5_t_2225'), 59: DZ('hostile'), 60: DZ('initial'), 61: G('V5_size'), 62: DZ('size'), 63: G('V5_five'), 64: G('V5_five'),
 65: DZ('tracers'), 66: G('V5_q_tracers'), 67: F('UDN', 655.0), 68: DP('tracers'), 69: G('V5_noanswer'),
 # 6. Twenty minutes at the plane
 70: G('V5_n_20min'), 71: DZ('grenade'), 72: G('V5_grenade'), 73: F('UDN', 742.0), 74: DZ('tail'), 75: G('V5_sentry'), 76: G('V5_sentry'),
 77: DP('third'), 78: DZ('third'), 79: DZ('charge'), 80: DZ('fuel'), 81: DZ('truck'), 82: F('UDN', 138.0), 83: DZ('exhaust'), 84: F('UDN', 1040.0),
 # 7. The crew and the fire
 85: F('C141', 3846.0), 86: DZ('evacuated'), 87: DZ('evacuated'), 88: DZ('crew'), 89: DZ('crew'), 90: G('V5_airman'), 91: DP('pedro'),
 92: [F('NG', 1458.0), F('NG', 1470.0)], 93: DZ('pedro'), 94: [F('NG', 1477.0), DP('pedro')],
 # 8. The response
 95: G('V5_clock_1'), 96: DZ('twomin'), 97: [G('V5_clock_2'), F('SS', 914.0)], 98: DZ('radio'), 99: DZ('radio'), 100: DP('radio'), 101: DZ('hospital'),
 102: DZ('volley'), 103: DZ('volley'), 104: DP('volley'), 105: [F('C130', 3496.0), G('V5_clock_3')], 106: DZ('flare'),
 # 9. The long night
 107: F('UDN', 935.0), 108: DZ('sniper'), 109: G('V5_clock_4'), 110: DZ('napalm'), 111: G('V5_clock_5'), 112: [G('V5_clock_6'), DZ('clear')],
 # 10. Daybreak
 113: F('UDN', 1770.0), 114: DZ('found'), 115: DZ('found'), 116: DZ('transmit'), 117: DZ('transmit'), 118: DZ('alarm'), 119: DZ('loyalty'), 120: G('V5_q_loyalty'),
 # 11. The count
 121: [DP('appendix'), G('V5_count')], 122: [G('V5_count'), G('V5_damage')], 123: G('V5_left'), 124: G('V5_left'), 125: DZ('opinion'),
 # 12. After Udorn
 126: [G('V5_attacks_1'), DZ('five')], 127: G('V5_attacks_2'), 128: [G('V5_attacks_3'), G('V5_attacks_4')], 129: G('V5_attacks_5'), 130: DZ('dark'),
 131: DZ('needs'), 132: G('V5_needs_1'), 133: G('V5_needs_2'), 134: G('V5_needs_3'), 135: DZ('fences'), 136: G('V5_map_ubon70'), 137: DZ('villager'),
 138: DP('villager'), 139: G('V5_map_ubon69'), 140: [F('DOG', 41.7, True), F('DOG', 221.4, True)], 141: F('DOG', 130.0),
 # 13. Your turn
 142: F('UD', 1452.0), 143: F('UD', 1475.0), 144: G('V5_question_0'), 145: G('V5_question_0'), 146: [G('V5_question_1'), G('V5_question_2')],
 147: G('V5_question_3'), 148: G('V5_question_4'), 149: G('V5_question_5'), 150: G('V5_question_6'), 151: G('V5_question_7'),
 152: F('UD', 2700.0, ov=['V5_ov_corrections']), 153: F('UD', 2760.0, ov=['V5_ov_corrections']),
 154: E('DOG', 822.0, ['V5_end_sub']), 155: E('DOG', 824.0, ['V5_end_like']), 156: E('DOG', 830.0, ['V5_end_next']), 157: E('DOG', 836.0, ['V5_end_next']),
}
assert sorted(A) == list(range(1, len(beats) + 1)), 'every beat needs a picture'
for v in A.values():
    for x in (v if isinstance(v, list) else [v]):
        if isinstance(x, str): assert os.path.exists(x), x
        else:
            for o in x[4]: assert os.path.exists(o), o
SH = {k: json.load(open(S + f'shots/{k}_cuts.json')) for k in ('UD', 'TK', 'NG', 'DOG', 'SS')}
DUR = {k: v['dur'] for k, v in SH.items()}
CUTS = {k: [0.0] + [c for c in v['cuts'] if c > 0.4] for k, v in SH.items()}
used = {k: [] for k in SH}
def snap(film, t, need, at=False):
    f = SRC[film]; c = CUTS[f]; i = bisect.bisect_right(c, t) - 1
    a = c[i] + 0.2; b = (c[i + 1] if i + 1 < len(c) else DUR[f]) - 0.1
    start = t if at else max(a, min(t - need / 2, b - need))
    ok = start >= a - 1e-6 and start + need <= b and not any(start < e and start + need > s0 for s0, e in used[f])
    used[f].append((start, start + need)); return round(start, 3), ok, (round(a, 2), round(b, 2))
segs, short = [], []
for x in beats:
    n = x['beat']; f0 = int(round(x['start'] * FPS)); f1 = int(round(x['end'] * FPS)); frames = f1 - f0
    v = A[n]; parts = v if isinstance(v, list) else [v]
    k = len(parts); cut = [f0 + round(frames * j / k) for j in range(k + 1)]
    for j, pv in enumerate(parts):
        fr = cut[j + 1] - cut[j]; sid = f'{n:03}' + ('abc'[j] if k > 1 else ''); ov = []
        if isinstance(pv, tuple) and pv[0] == 'film':
            st, fits, win = snap(pv[1], pv[2], fr / FPS * SPEED + 0.3, pv[3])
            if not fits: short.append((sid, pv[1], pv[2], win))
            base = dict(kind='film', film=pv[1], src=SRC[pv[1]], t=st); ov = [LABEL[pv[1]], *pv[4]]
        elif isinstance(pv, tuple) and pv[0] == 'endfilm':
            base = dict(kind='endfilm', film=pv[1], src=SRC[pv[1]], t=pv[2]); ov = list(pv[4])
        else:
            base = dict(kind='image', paths=[pv], motion='kb' if ('/documents/' in pv) else 'static')
            if pv == V2MAP: ov = [P + 'graphics/LABEL_bdtmap.png']
        segs.append(dict(beat=n, id=sid, f0=cut[j], frames=fr, base=base, ov=ov, fade_in=0, fade_out=0))
for k in range(1, len(segs)):
    if segs[k]['base']['kind'] == 'endfilm' and segs[k - 1]['base']['kind'] == 'endfilm':
        segs[k]['base']['t'] = round(segs[k - 1]['base']['t'] + segs[k - 1]['frames'] / FPS * SPEED, 3)
segs[0]['fade_in'] = 12
for k, s in enumerate(segs):
    pth = str(s['base'].get('paths', [''])[0]); recent = [str(x['base'].get('paths', [''])[0]) for x in segs[max(0, k - 3):k]]
    if ('V5_brand' in pth or 'V5_promise' in pth) and pth not in recent: s['fade_in'] = 9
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
os.makedirs(S + 'edit', exist_ok=True); json.dump(segs, open(S + 'edit/edl.json', 'w'), indent=0)
tot = sum(s['frames'] for s in segs); kinds = {}
for s in segs:
    key = s['base']['kind'] + ('/' + s['base'].get('motion', '') if s['base']['kind'] == 'image' else '/' + s['base'].get('film', ''))
    kinds[key] = kinds.get(key, 0) + 1
print('segments', len(segs), 'frames', tot, '=', round(tot / FPS, 2), 's', kinds)
print('film shots that run past a cut or reuse footage:'); [print('  ', x) for x in short]
