# Video 2 edit decision list: one picture per beat, snapped to real shot boundaries, with labels and motion.
import json, os, bisect
S = '/tmp/claude-0/s/442011283251/scratchpad/v2/'
P = '/home/user/Demo-Channel/production/video2/'
FPS = 30; SPEED = 0.9
beats = json.load(open('/home/user/Demo-Channel/research/data/video2_beats.json'))
G = lambda n: P + 'graphics/' + n + '.png'
DOCZ = lambda n: P + 'documents/' + n + '_zoom.png'
DOCP = lambda n: P + 'documents/' + n + '_page.png'
MAP = lambda n: P + 'documents/V2MAP_' + n + '.png'

# film code and the wanted moment (seconds in the source file), from production/video2/FOOTAGE.md
def F(film, t): return ('film', film, t)
A = {
 1: F('TK', 420), 2: G('V2_hook_25000_400'), 3: G('V2_map_bases'), 4: F('KR', 1156.0), 5: DOCP('V2DOC_gates'), 6: DOCZ('V2DOC_thai_commander'),
 7: F('UD', 140), 8: G('V2_map_bases'), 9: G('V2_card_title'), 10: DOCP('V2DOC_growth'), 11: F('TK', 4340), 12: G('V2_attacks_all'), 13: F('TK', 4300),
 14: G('V2_card_rules'), 15: G('V2_strikes_allowed'), 16: DOCZ('V2DOC_strikes'), 17: DOCZ('V2DOC_25000'), 18: F('TK', 980), 19: G('V2_growth'),
 20: F('TK', 540), 21: DOCZ('V2DOC_growth'), 22: G('V2_growth'), 23: F('TK', 2940), 24: G('V2_map_bases'), 25: F('TK', 2260),
 26: G('V2_rules_measures_1'), 27: G('V2_rules_measures_2'), 28: G('V2_rules_measures_3'), 29: G('V2_rules_measures_4'), 30: G('V2_rules_measures_4'),
 31: DOCP('V2DOC_first_attack'), 32: G('V2_rules_points'), 33: G('V2_rules_points'), 34: F('KR', 1191.0), 35: F('KR', 1197.0), 36: G('V2_map_bases'),
 37: G('V2_table_0'), 38: G('V2_card_guests'), 39: F('KR', 1167.0), 40: DOCP('V2DOC_thai_commander'), 41: DOCZ('V2DOC_gates'), 42: DOCP('V2DOC_dawee'),
 43: G('V2_q_dawee'), 44: G('V2_n_15million'), 45: F('TK', 2460), 46: G('V2_n_firearms'), 47: DOCZ('V2DOC_firearms'), 48: DOCZ('V2DOC_firearms'),
 49: G('V2_q_perimeters'), 50: DOCZ('V2DOC_occupation'), 51: G('V2_q_occupation'), 52: G('V2_card_utapao'), 53: G('V2_card_utapao'),
 54: G('V2_map_utapao'), 55: F('ST', 435), 56: F('ST', 1095), 57: F('ST', 945), 58: G('V2_heat_utapao'), 59: G('V2_heat_utapao'), 60: F('ST', 1245),
 61: G('V2_utapao_dry'), 62: DOCZ('V2DOC_utapao_largest'), 63: G('V2_q_largest'), 64: F('ST', 885), 65: G('V2_n_utapao_1972'), 66: F('ST', 1425),
 67: DOCZ('V2DOC_utapao_lowest'), 68: G('V2_q_utapao_lowest'), 69: G('V2_attacks_utapao'), 70: MAP('utapao'), 71: MAP('utapao'), 72: MAP('utapao'),
 73: DOCZ('V2DOC_utapao_illusion'), 74: G('V2_q_illusion'), 75: F('ST', 465), 76: F('ST', 735), 77: G('V2_table_1'), 78: G('V2_table_1'), 79: G('V2_table_1'),
 80: G('V2_card_korat'), 81: G('V2_map_korat'), 82: G('V2_rain_korat'), 83: G('V2_map_korat'), 84: F('KR', 1176.0), 85: G('V2_heat_korat'), 86: F('KR', 1182.0),
 87: MAP('korat'), 88: MAP('korat'), 89: DOCZ('V2DOC_korat'), 90: G('V2_q_korat_ratio'), 91: G('V2_n_tsg_1966'), 92: DOCZ('V2DOC_tsg_agreement'),
 93: DOCZ('V2DOC_tsg_agreement'), 94: DOCZ('V2DOC_tsg_control'), 95: DOCZ('V2DOC_tsg_rough'), 96: DOCZ('V2DOC_tsg_rough'), 97: F('KR', 1212.0), 98: G('V2_q_tsg_respected'),
 99: F('KR', 1228.0), 100: G('V2_korat_guards'), 101: G('V2_korat_guards'), 102: G('V2_attacks_all'), 103: G('V2_attacks_all'), 104: G('V2_table_2'), 105: G('V2_table_2'),
 106: G('V2_card_takhli'), 107: F('TK', 2180), 108: F('TK', 1020), 109: G('V2_heat_takhli'), 110: G('V2_takhli_months'), 111: G('V2_n_takhli_vs_pi'),
 112: G('V2_n_takhli_vs_pi'), 113: G('V2_n_takhli_vs_pi'), 114: F('TK', 300), 115: F('TK', 1980), 116: G('V2_map_takhli'), 117: G('V2_rain_takhli'),
 118: F('TK', 4540), 119: F('TK', 4340), 120: DOCZ('V2DOC_takhli'), 121: F('TK', 2580), 122: F('TK', 2700), 123: G('V2_q_spectacular'), 124: DOCZ('V2DOC_takhli'),
 125: G('V2_n_takhli_1972'), 126: MAP('takhli'), 127: MAP('takhli'), 128: DOCZ('V2DOC_takhli_infantry'), 129: G('V2_table_3'), 130: G('V2_table_3'),
 131: G('V2_card_udorn'), 132: F('UD', 2620), 133: F('UD', 100), 134: F('UD', 2700), 135: G('V2_heat_udorn'), 136: G('V2_heat_udorn'), 137: F('UD', 4180),
 138: G('V2_udorn_sept'), 139: G('V2_udorn_sept'), 140: G('V2_map_udorn'), 141: MAP('udorn'), 142: DOCZ('V2DOC_udorn'), 143: G('V2_q_udorn'), 144: F('UD', 4060),
 145: MAP('udorn'), 146: G('V2_n_first_attack'), 147: G('V2_attacks_udorn'), 148: DOCZ('V2DOC_first_attack'), 149: DOCP('V2DOC_first_attack'),
 150: DOCP('V2DOC_firearms'), 151: G('V2_n_first_attack'), 152: F('UD', 4340), 153: G('V2_q_udorn_inadequate'), 154: DOCZ('V2DOC_udorn'),
 155: G('V2_table_4'), 156: G('V2_table_4'), 157: G('V2_card_ubon'), 158: MAP('ubon'), 159: G('V2_map_ubon'), 160: G('V2_heat_ubon'), 161: G('V2_rain_ubon'),
 162: G('V2_attacks_ubon'), 163: DOCZ('V2DOC_ubon'), 164: G('V2_q_ubon'), 165: G('V2_n_ubon_1969'), 166: DOCP('V2DOC_ubon1969'), 167: DOCZ('V2DOC_ubon1969'),
 168: DOCZ('V2DOC_ubon1969_rules'), 169: DOCZ('V2DOC_ubon1969_rules'), 170: G('V2_n_ubon_1970'), 171: DOCP('V2DOC_ubon1970_alert'), 172: DOCZ('V2DOC_ubon1970_alert'), 173: DOCZ('V2DOC_ubon1970_fight'),
 174: DOCZ('V2DOC_ubon1970_fight'), 175: DOCZ('V2DOC_ubon1970_fight'), 176: MAP('ubon'), 177: G('V2_n_ubon_1972'), 178: DOCZ('V2DOC_ubon1972'), 179: DOCP('V2DOC_ubon1972'),
 180: DOCZ('V2DOC_dogs_first'), 181: G('V2_table_5'), 182: G('V2_table_5'), 183: G('V2_card_dogs'), 184: G('V2_attacks_utapao'), 185: G('V2_attacks_ubon'),
 186: DOCZ('V2DOC_dogs_first'), 187: G('V2_q_dogs_first'), 188: DOCZ('V2DOC_dogs_first'), 189: DOCZ('V2DOC_dogs_first'), 190: G('V2_n_dogs_per_base'),
 191: DOCZ('V2DOC_dogs_count'), 192: G('V2_n_handlers'), 193: G('V2_n_handlers'), 194: DOCP('V2DOC_dogs_limits'), 195: DOCZ('V2DOC_dogs_limits'),
 196: G('V2_n_flightline'), 197: F('TK', 2540), 198: F('TK', 2300), 199: G('V2_n_lepto'), 200: G('V2_n_lepto'), 201: G('V2_card_nkp'), 202: G('V2_card_nkp'),
 203: G('V2_map_nkp'), 204: G('V2_map_nkp'), 205: G('V2_n_nkp_14km'), 206: G('V2_n_nkp_14km'), 207: G('V2_rain_nkp'), 208: G('V2_heat_nkp'), 209: DOCZ('V2DOC_nkp'),
 210: MAP('nkp'), 211: DOCZ('V2DOC_insurgency'), 212: G('V2_q_radio'), 213: DOCZ('V2DOC_nkp_april'), 214: G('V2_nkp_guards'), 215: G('V2_nkp_guards'), 216: G('V2_nkp_guards'),
 217: DOCZ('V2DOC_nkp_hh53'), 218: DOCZ('V2DOC_nkp_hh53'), 219: G('V2_attacks_all'), 220: G('V2_attacks_all'), 221: G('V2_attacks_all'), 222: G('V2_map_nkp'), 223: F('TK', 4500),
 224: F('TK', 4460), 225: G('V2_table_6'), 226: G('V2_table_final'), 227: G('V2_final_list'), 228: G('V2_final_list'), 229: G('V2_final_list'), 230: G('V2_final_list'),
 231: F('TK', 4020), 232: G('V2_question'), 233: G('V2_question'), 234: ('endfilm', 'TK', 2940), 235: ('endfilm', 'TK', 2940),
}
assert sorted(A) == list(range(1, len(beats) + 1)), 'every beat needs a picture'
for v in A.values():
    if isinstance(v, str): assert os.path.exists(v), v

FILES = {'TK': 'TAKHLI_F105_1967', 'UD': 'UDORN_RECON_1967', 'KR': 'BOBHOPE_1968', 'ST': 'SATTAHIP_1970'}
CUTS = {k: [0.0] + [float(x) for x in open(S + f'films/cuts_{f}.txt')] for k, f in FILES.items()}
LABEL = {'TK': G('LABEL_takhli_1967'), 'UD': G('LABEL_udorn_tsn_1967'), 'KR': G('LABEL_korat_1968'), 'ST': G('LABEL_utapao_1970')}
used = {k: [] for k in FILES}
def snap(film, t, need):
    """Start inside the shot that contains t, early enough to stay in it when possible; avoid reusing footage."""
    c = CUTS[film]
    if film == 'KR':   # Korat: short supply, so these times are set by hand, non-overlapping, all inside the Korat roll
        assert 1153.6 <= t and t + need <= 1293.0, (t, need)
        assert not any(t < e and t + need > s0 for s0, e in used[film]), ('Korat overlap', t)
        used[film].append((t, t + need)); return t
    for attempt in range(8):
        i = bisect.bisect_right(c, t) - 1; a = c[i] + 0.25; b = c[i + 1] if i + 1 < len(c) else a + 60
        start = max(a, min(t - need / 2, b - need - 0.1))
        if not any(start < e and start + need > s0 for s0, e in used[film]):
            used[film].append((start, start + need)); return round(start, 3)
        t = b + 0.5   # already used: move to the next shot
    used[film].append((t, t + need)); return round(t, 3)

segs = []
for x in beats:
    n = x['beat']; f0 = int(round(x['start'] * FPS)); f1 = int(round(x['end'] * FPS)); frames = f1 - f0
    v = A[n]; ov = []
    if isinstance(v, tuple) and v[0] == 'film':
        base = dict(kind='film', film=v[1], t=snap(v[1], v[2], frames / FPS * SPEED + 0.3)); ov.append(LABEL[v[1]])
    elif isinstance(v, tuple) and v[0] == 'endfilm':
        base = dict(kind='endfilm', film=v[1], t=v[2]); ov.append(G('V2_end_overlay'))
    else:
        kind = 'kb' if '/documents/' in v else 'static'
        base = dict(kind='image', paths=[v], motion=kind)
        if '/V2MAP_' in v: ov.append(G('LABEL_report_map'))
    segs.append(dict(beat=n, f0=f0, frames=frames, base=base, ov=ov, fade_in=0, fade_out=0))
# the end-screen film runs straight on across its two beats
segs[-1]['base']['t'] = round(segs[-2]['base']['t'] + segs[-2]['frames'] / FPS * SPEED, 3)
# fades: open from black, section cards fade in, and the end fades out
segs[0]['fade_in'] = 15
for s in segs:
    if 'V2_card_' in str(s['base'].get('paths', [''])[0]): s['fade_in'] = 9
segs[-1]['fade_out'] = 45

# motion: one continuous move per run of the same picture (documents) or per run of graphics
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
# film drift continues when one shot runs on across a cut
for k in range(1, len(segs)):
    a, b = segs[k - 1]['base'], segs[k]['base']
    if a['kind'] == b['kind'] == 'film' and a['film'] == b['film'] and abs(a['t'] + segs[k - 1]['frames'] / FPS * SPEED - b['t']) < 0.06:
        segs[k - 1]['dx0'], segs[k - 1]['dx1'] = 0.0, 0.5; segs[k]['dx0'], segs[k]['dx1'] = 0.5, 1.0
os.makedirs(S + 'edit', exist_ok=True)
json.dump(segs, open(S + 'edit/edl.json', 'w'), indent=0)
tot = sum(s['frames'] for s in segs)
kinds = {}
for s in segs: kinds[s['base']['kind'] + ('/' + s['base'].get('motion', '') if s['base']['kind'] == 'image' else '')] = kinds.get(s['base']['kind'] + ('/' + s['base'].get('motion', '') if s['base']['kind'] == 'image' else ''), 0) + 1
print('segments', len(segs), 'frames', tot, '=', round(tot / FPS, 2), 's', kinds)
