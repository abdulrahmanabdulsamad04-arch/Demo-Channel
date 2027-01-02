# Video 6 edit decision list: one picture per beat (a beat may be split), film snapped inside real shots, every film
# shot labelled for what it is and where it was filmed. No film shows any of the attacks; the Tan Son Nhut film is the
# perimeter sweep after the December 1966 attack, with its shots of the dead left out.
import json, os, bisect
S = '/tmp/claude-0/s/442011283251/scratchpad/v6/'
P = '/home/user/Demo-Channel/production/video6/'
FPS = 30; SPEED = 0.9
beats = json.load(open('/home/user/Demo-Channel/research/data/video6_beats.json'))
G = lambda n: P + 'graphics/' + n + '.png'
DZ = lambda n: P + 'documents/V6DOC_' + n + '_zoom.png'
DP = lambda n: P + 'documents/V6DOC_' + n + '_page.png'
V5D = lambda n: '/home/user/Demo-Channel/production/video5/documents/V5DOC_' + n + '.png'
V2D = lambda n: '/home/user/Demo-Channel/production/video2/documents/V2DOC_' + n + '.png'
def F(film, t, at=False, ov=()): return ('film', film, t, at, tuple(G(o) for o in ov))
def E(film, t, ov=()): return ('endfilm', film, t, False, tuple(G(o) for o in ov))
# film keys -> (source file, label). Several keys share one file, so the same footage is never used twice.
SRC = {'DOG': 'DOG', 'DOGT': 'DOG', 'DOGM': 'DOG', 'TSN': 'TSN', 'GR': 'GR', 'B52': 'SATB', 'UTAIR': 'SATB', 'TK': 'TK', 'UDN': 'UD'}
LABEL = {'DOG': G('LABEL_dogs'), 'DOGT': G('LABEL_tsnterm'), 'DOGM': G('LABEL_dogmap'), 'TSN': G('LABEL_tsn66'), 'GR': G('LABEL_grissom'),
         'B52': G('LABEL_b52'), 'UTAIR': G('LABEL_utair'), 'TK': G('LABEL_takhli'), 'UDN': G('LABEL_udorn_not')}
A = {
 # 1. Opening
 1: [F('DOG', 64.9, ov=['V6_ov_time']), F('DOG', 75.8, ov=['V6_ov_time'])], 2: [F('DOG', 34.6), F('DOG', 41.8, True)], 3: F('B52', 68.5),
 4: [F('DOG', 98.9, ov=['V6_ov_15ft']), F('DOG', 83.1, ov=['V6_ov_15ft'])], 5: F('DOG', 92.1), 6: F('DOG', 102.7),
 7: DP('front'), 8: DP('bdtcover'), 9: F('GR', 51.1), 10: G('V6_brand'), 11: G('V6_promise'),
 12: [F('DOG', 241.5), F('DOG', 484.9), F('DOG', 1291.1)], 13: G('V6_promise'),
 # 2. The only service (17: the Grissom sign shot opens on a third of a second of blank grass, a cut the detector missed)
 14: G('V6_two_dogs'), 15: [F('GR', 55.8), DP('foxcover')], 16: DZ('single'), 17: F('GR', 34.1, True), 18: G('V6_n_1965'), 19: DZ('forty'), 20: G('V6_map_1965'),
 21: DZ('handlers'), 22: F('DOG', 120.4), 23: F('DOG', 159.6), 24: F('DOG', 146.7),
 # 3. Trained to find
 25: F('DOG', 583.0), 26: DZ('shepherd'), 27: F('DOG', 1248.0, True), 28: F('DOG', 792.7), 29: DZ('types'), 30: G('V6_types'), 31: G('V6_n_476'), 32: DZ('peak'),
 33: G('V6_map_dogs_0'), 34: G('V6_map_dogs_1'), 35: G('V6_map_dogs_2'), 36: [G('V6_n_4in10'), DZ('takhli22')],
 # 4. A dog's life
 37: F('DOG', 784.0), 38: [F('DOG', 1251.5, True), DZ('crates')], 39: F('DOG', 476.5), 40: DZ('excelled'), 41: F('DOG', 947.4), 42: [F('DOG', 965.9), DZ('food')],
 43: F('DOG', 974.5), 44: F('DOG', 984.1), 45: F('DOG', 221.7), 46: DZ('snake'), 47: DZ('snake'), 48: F('DOG', 229.8, True), 49: DP('lepto'), 50: DZ('lepto'),
 51: G('V6_n_5nkp'), 52: F('TK', 301.2), 53: [F('TK', 529.9), DZ('flightline')], 54: [F('DOG', 48.3), F('DOG', 196.9)], 55: [F('DOG', 821.3), F('DOG', 829.4)],
 # 5. What the enemy was told
 56: [F('DOGM', 346.4), DZ('liedown')], 57: DZ('liedown'), 58: G('V6_q_respected'), 59: G('V6_q_lie_0'), 60: G('V6_q_lie_1'), 61: F('DOG', 57.1), 62: DZ('garlic'),
 # 6. Tan Son Nhut
 63: G('V6_span'), 64: DZ('nopen'), 65: F('DOGT', 269.0, ov=['V6_ov_tsn']), 66: DZ('tsn'), 67: F('TSN', 46.8), 68: F('TSN', 110.1), 69: [F('TSN', 173.0), DZ('losses')],
 70: G('V6_nemo'), 71: DZ('nemo'), 72: DZ('nemo'), 73: G('V6_nemo_2'), 74: DZ('nemo_tv'), 75: [DZ('last'), F('DOG', 185.0)],
 # 7. Thailand's first attack
 76: F('UDN', 233.9), 77: G('V6_lastvideo'), 78: DP('first'), 79: DZ('first'), 80: DZ('first'), 81: V5D('cover_page'), 82: V5D('alarm_zoom'), 83: DP('udorn50'),
 84: [G('V6_405_50'), DZ('udorn50')], 85: G('V6_show'), 86: G('V6_after_udorn'),
 # 8. Ubon, 1969
 87: G('V6_map_ubon69'), 88: DZ('ubon69'), 89: DZ('ubon69_fire'), 90: DZ('ubon69_fire'), 91: G('V6_q_linefire'), 92: F('DOG', 110.9), 93: G('V6_ubon69_dmg'),
 # 9. Ubon, 1970
 94: G('V6_map_ubon70'), 95: V2D('ubon1970_alert_zoom'), 96: DZ('ubon70'), 97: G('V6_n_23min'), 98: G('V6_ubon70_0'), 99: G('V6_ubon70_1'), 100: DZ('ubon70_dmg'),
 # 10. U-Tapao, 1972
 101: F('UTAIR', 111.9, ov=['V6_ov_ut']), 102: DZ('ut_spot'), 103: DZ('ut_spot'), 104: G('V6_cta_0'), 105: G('V6_cta_goal'), 106: G('V6_cta_bases'),
 107: F('DOG', 1300.8), 108: F('DOG', 1317.0, True, ov=['V6_sub_1']), 109: F('DOG', 1322.8, ov=['V6_sub_2']), 110: F('DOG', 202.0, True), 111: G('V6_didnt'),
 112: F('B52', 61.0), 113: DZ('ut_line'), 114: DZ('ut_line'), 115: DZ('ut_dmg'), 116: [DZ('ut_dmg'), G('V6_ut_dmg')], 117: F('B52', 75.7),
 118: DP('ut_fail'), 119: DZ('ut_fail'), 120: [F('DOG', 1108.5, True), F('DOG', 1117.0)], 121: DZ('retrain'), 122: [DZ('retrain'), G('V6_n_3trainers')],
 # 11. Ubon, 1972
 123: G('V6_map_ubon72'), 124: DZ('first'), 125: DZ('ubon72'), 126: DZ('ubon72_alerts'), 127: DZ('credit'),
 # 12. What happened to them
 128: F('DOG', 1363.4), 129: G('V6_q_end'), 130: DP('sound'), 131: [F('DOG', 1045.3), F('DOG', 1089.4)], 132: DZ('sound'), 133: [G('V6_n_190'), DZ('n190')],
 134: G('V6_unknown_0'), 135: G('V6_unknown_1'), 136: F('DOG', 1128.5, ov=['V6_ov_tellus']),
 # 13. Your turn
 137: F('DOG', 154.4), 138: DZ('allinc'), 139: G('V6_q_allinc'), 140: G('V6_ask_0'), 141: G('V6_ask_1'), 142: G('V6_ask_2'),
 143: F('DOG', 1332.4, ov=['V6_ov_corrections']), 144: F('DOG', 1373.2, ov=['V6_ov_corrections']),
 145: E('DOG', 1267.0, ['V6_end_sub']), 146: E('DOG', 1269.0, ['V6_end_like']), 147: E('DOG', 1271.0, ['V6_end_next']), 148: E('DOG', 1273.0, ['V6_end_next']),
 149: E('DOG', 1275.0, ['V6_end_next']),
}
assert sorted(A) == list(range(1, len(beats) + 1)), 'every beat needs a picture'
for v in A.values():
    for x in (v if isinstance(v, list) else [v]):
        if isinstance(x, str): assert os.path.exists(x), x
        else:
            for o in x[4]: assert os.path.exists(o), o
SH = {k: json.load(open(S + f'shots/{k}_cuts.json')) for k in ('DOG', 'TSN', 'GR', 'SATB', 'TK', 'UD')}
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
        segs.append(dict(beat=n, id=sid, f0=cut[j], frames=fr, base=base, ov=ov, fade_in=0, fade_out=0))
for k in range(1, len(segs)):
    if segs[k]['base']['kind'] == 'endfilm' and segs[k - 1]['base']['kind'] == 'endfilm':
        segs[k]['base']['t'] = round(segs[k - 1]['base']['t'] + segs[k - 1]['frames'] / FPS * SPEED, 3)
segs[0]['fade_in'] = 12
for k, s in enumerate(segs):
    pth = str(s['base'].get('paths', [''])[0]); recent = [str(x['base'].get('paths', [''])[0]) for x in segs[max(0, k - 3):k]]
    if ('V6_brand' in pth or 'V6_promise' in pth) and pth not in recent: s['fade_in'] = 9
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
