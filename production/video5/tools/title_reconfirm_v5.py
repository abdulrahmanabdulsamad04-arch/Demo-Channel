# Video 5 title reconfirmation: two checks the first backtest could not make.
# 1) Within-channel: each video's views/day divided by its own channel's median, so a big channel can't make a word look good.
# 2) Out-of-sample: the word effects measured separately on the older searches (16-22 Dec) and the newer ones (28-29 Dec).
import json, glob, re, statistics as st, math, collections
D = '/home/user/Demo-Channel/research/data/'
def load(files):
    rows = {}
    for f in files:
        d = json.load(open(f))
        for v in (d.values() if isinstance(d, dict) else [d]):
            if isinstance(v, list):
                for r in v:
                    if isinstance(r, dict) and r.get('video_id') and r.get('title') and r.get('views') is not None and r.get('age_days'): rows[r['video_id']] = r
    return rows
OLD = load(sorted(glob.glob(D + 'demand_2026-12-1*.json') + glob.glob(D + 'demand_2026-12-22*.json') + glob.glob(D + 'title_check_*.json')))
NEW = load(sorted(glob.glob(D + 'demand_2026-12-28*.json') + glob.glob(D + 'demand_2026-12-29*.json')))
ALL = {**OLD, **NEW}
VN = re.compile(r'(?i)vietnam|viet cong|\bnva\b|firebase|\btet\b|khe sanh|grunt|marine|platoon|sapper|air ?base|udorn|ubon|korat|takhli|u-?tapao|nakhon|da ?nang|19[67]\d|draft|huey|b-52|f-4|f-105|phantom|army|navy|air force|boot camp|drill')
def keep(r): return VN.search(r['title']) and (r.get('length_min') or 0) >= 8 and 1 <= r['age_days'] <= 730
F = {'night': r'(?i)\bnight\b', 'sapper': r'(?i)sapper', 'thailand / Thai base': r'(?i)thailand|udorn|ubon|korat|takhli|u-?tapao|nakhon',
     'air force': r'(?i)air force|airm[ae]n', 'secret/hidden/never': r'(?i)secret|hidden|never|nobody', 'CAPS word': r'\b[A-Z]{4,}\b',
     'what…': r'(?i)^what\b|\bwhat (it|the|really|happened)', 'really': r'(?i)\breally\b', 'worst/most': r'(?i)worst|deadliest|\bmost\b', '1968': r'1968',
     'place/year first': r'^[A-Z][\w\'.\- ]{2,30}\b(19[4-7]\d)\b\s*[:,]|^[A-Z][\w\'.\- ]{2,25}:\s'}
# 1) within-channel
by = collections.defaultdict(list)
for r in ALL.values():
    if keep(r): by[r['channel_id'] or r['channel']].append(r)
W = []
for ch, vs in by.items():
    if len(vs) < 5: continue
    m = st.median(v['views'] / v['age_days'] for v in vs)
    if m <= 0: continue
    for v in vs: W.append(dict(v, rel=(v['views'] / v['age_days']) / m))
print(f'1) WITHIN-CHANNEL: {len(W)} videos from {len(set(w["channel"] for w in W))} channels with 5+ videos each. Score = views/day relative to the same channel\'s median (1.0 = typical for that channel).')
wres = {}
for k, p in F.items():
    a = [w['rel'] for w in W if re.search(p, w['title'])]; b = [w['rel'] for w in W if not re.search(p, w['title'])]
    wres[k] = (len(a), st.median(a) if a else None, st.median(b) if b else None)
    print(f'   {k:22s} with n={len(a):3d}  median {wres[k][1] if a else float("nan"):5.2f}x   without {wres[k][2]:5.2f}x')
# 2) out-of-sample
def feats(rows):
    U = [r for r in rows.values() if keep(r)]; out = {}
    for k, p in F.items():
        a = [r['views'] / r['age_days'] for r in U if re.search(p, r['title'])]; b = [r['views'] / r['age_days'] for r in U if not re.search(p, r['title'])]
        out[k] = (len(a), st.median(a) if a else None, st.median(b) if b else None)
    return len(U), out
no, fo = feats(OLD); nn, fn = feats(NEW)
print(f'\n2) OUT-OF-SAMPLE: older searches (16-22 Dec, {no} videos) vs newer searches (28-29 Dec, {nn} videos). Median views/day with / without.')
agree = 0; tested = 0
for k in F:
    a, b = fo[k], fn[k]
    def d(x): return (x[1] or 0) > (x[2] or 0) if x[0] >= 5 else None
    da, db = d(a), d(b)
    if da is not None and db is not None:
        tested += 1; agree += da == db
    print(f'   {k:22s} older n={a[0]:3d} {a[1] or 0:6.0f} / {a[2] or 0:5.0f}   newer n={b[0]:3d} {b[1] or 0:6.0f} / {b[2] or 0:5.0f}   {"same direction" if (da is not None and db is not None and da == db) else ("—" if da is None or db is None else "FLIPS")}')
print(f'   {agree} of {tested} testable words point the same way in both halves.')
# score candidates within-channel
C = {'A new': "What the Air Force's SECRET Report Says Really Happened at Udorn in 1968 (Real Records)",
     'B old': "Udorn 1968: The Night Sappers Got Inside an American Air Base in Thailand (Real Records)",
     'C': "The Air Force's SECRET Report on the Night Its Base in Thailand Was Attacked (Real Records)",
     'D': "The First Attack on an American Air Base in Thailand, Hour by Hour (Real Records)"}
print('\n3) CANDIDATES, scored on the within-channel results (mean log of with/without, words seen in 10+ videos only):')
res = {}
for n, t in C.items():
    fs = [k for k, p in F.items() if re.search(p, t) and wres[k][0] >= 10 and wres[k][1]]
    sc = sum(math.log(wres[k][1] / wres[k][2]) for k in fs) / len(fs) if fs else 0
    res[n] = dict(title=t, score=round(sc, 2), words=fs); print(f'   {sc:+.2f}  {t}   [{", ".join(fs)}]')
json.dump(dict(within=wres, older=fo, newer=fn, candidates=res), open(D + 'video5_title_reconfirm_result.json', 'w'), indent=1)
