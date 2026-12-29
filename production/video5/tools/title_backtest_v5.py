# Video 5 title backtest: how have titles with the same features as ours performed?
# Universe: every video in the channel's saved YouTube searches (16-29 December 2026), Vietnam-era military titles only,
# long-form (8+ minutes), published in the last two years. Metric: views per day since upload (median; the mean is skewed by hits).
import json, glob, re, statistics as st
rows = {}
for f in glob.glob('/home/user/Demo-Channel/research/data/demand_*.json') + glob.glob('/home/user/Demo-Channel/research/data/title_check_*.json'):
    d = json.load(open(f))
    lists = [v for v in (d.values() if isinstance(d, dict) else [d]) if isinstance(v, list)]
    for v in lists:
        for r in v:
            if isinstance(r, dict) and r.get('video_id') and r.get('title'): rows[r['video_id']] = r
VN = re.compile(r'(?i)vietnam|viet cong|\bnva\b|\bvc\b|firebase|\btet\b|khe sanh|grunt|\bmarines?\b|platoon|sapper|air base|airbase|udorn|ubon|korat|takhli|u-?tapao|nakhon|da ?nang|tan son nhut|bien hoa|1965|1966|1967|1968|1969|1970|1971|1972|draft|huey|b-52|f-4|f-105|phantom')
U = [r for r in rows.values() if VN.search(r['title']) and (r.get('length_min') or 0) >= 8 and r.get('age_days') and 1 <= r['age_days'] <= 730 and r.get('views') is not None]
for r in U: r['vpd'] = r['views'] / r['age_days']
FEAT = {
    '"The Night" / "Night"': r'(?i)\bnight\b',
    '"Sapper(s)"': r'(?i)sapper',
    '"Got Inside" / "Inside" / "Past the Wire"': r'(?i)got inside|\binside\b|past the wire',
    'A place or year first ("Udorn 1968:", "Tet 1968:")': r'^[A-Z][\w\'.\- ]{2,30}\b(19[4-7]\d)\b\s*[:,]|^[A-Z][\w\'.\- ]{2,25}:\s',
    '"Air Base" / "Airbase"': r'(?i)air ?base',
    '"Thailand" or a Thai base': r'(?i)thailand|udorn|ubon|korat|takhli|u-?tapao|nakhon',
    'A bracket tag like "(Real Footage)"': r'\((real|true|rare|declassified)[^)]*\)',
    '"Hour by Hour" / "First"': r'(?i)hour by hour|\bfirst\b',
}
def summ(g):
    v = sorted(x['vpd'] for x in g)
    return len(g), st.median(v) if v else 0, (sum(1 for x in v if x >= 1000) / len(v) * 100 if v else 0)
n, med, hit = summ(U)
print(f'Universe: {n} long-form Vietnam-era videos under 2 years old, from {len(set(r["channel"] for r in U))} channels. Median {med:.0f} views/day; {hit:.0f}% reach 1,000+ views/day.\n')
print(f'{"Feature":46s} {"with":>5s} {"med v/d":>8s} {"1k+/day":>8s} | {"without":>7s} {"med v/d":>8s} {"1k+/day":>8s}')
res = {}
for k, pat in FEAT.items():
    a = [r for r in U if re.search(pat, r['title'])]; b = [r for r in U if not re.search(pat, r['title'])]
    na, ma, ha = summ(a); nb, mb, hb = summ(b); res[k] = dict(n=na, med=ma, hit=ha, n_without=nb, med_without=mb, hit_without=hb)
    print(f'{k:46s} {na:5d} {ma:8.0f} {ha:7.0f}% | {nb:7d} {mb:8.0f} {hb:7.0f}%')
combo = [r for r in U if re.search(r'(?i)\bnight\b', r['title']) and re.search(r'(?i)sapper|got inside|\binside\b|past the wire', r['title'])]
nc, mc, hc = summ(combo)
print(f'\n"Night" AND ("sapper" or "inside"): {nc} videos, median {mc:.0f} views/day, {hc:.0f}% at 1,000+/day')
for r in sorted(combo, key=lambda r: -r['vpd']): print(f'   {r["vpd"]:8.0f}/day | {r["views"]:>9,} | {r["age_days"]:5.0f} d | {r["channel"][:22]:22s} | {r["title"][:80]}')
json.dump(dict(universe=n, median=med, features=res, combo=dict(n=nc, median=mc, hit=hc)), open('/home/user/Demo-Channel/research/data/video5_title_backtest_result.json', 'w'), indent=1)
