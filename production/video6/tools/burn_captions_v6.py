# Video 6: printed (burned-in) captions, one short line at a time, with the spoken word in yellow.
# Built from the timed script words, so the text is the script itself. Written as an ASS subtitle file for ffmpeg's ass filter.
import json, re
W = json.load(open('/home/user/Demo-Channel/research/data/video6_vo_word_times.json'))
OUT = '/tmp/claude-0/s/442011283251/scratchpad/v6/edit/VIDEO6_BURN.ass'
MAXC = 30   # characters per line
YEL = '&H0030C2F2&'; WHITE = '&H00FFFFFF&'

def ends_sentence(w): return bool(re.search(r'[.?!]["”]?$', w))
def ends_clause(w): return bool(re.search(r'[,;:]["”]?$', w))

# 1) split the words into phrases: sentence ends, long pauses and section changes always end a phrase
phrases, cur = [], []
for i, w in enumerate(W):
    if cur and W[cur[0]]['sec'] != w['sec']: phrases.append(cur); cur = []
    cur.append(i)
    nxt = W[i + 1] if i + 1 < len(W) else None
    if ends_sentence(w['word']) or (nxt and nxt['start'] - w['end'] > 0.45): phrases.append(cur); cur = []
if cur: phrases.append(cur)
# 2) break each phrase into lines of about MAXC characters, at the best places: after a comma, never after "the" or inside a name
WEAK = {'the', 'a', 'an', 'of', 'in', 'to', 'and', 'at', 'on', 'for', 'by', 'with', 'from', 'its', 'their', 'his', 'her', 'our', 'your', 'was', 'were',
        'is', 'as', 'that', 'than', 'who', 'had', 'been', 'into', 'out', 'but', 'or', 'no', 'per', 'every', 'one', 'two', 'three', 'four'}
def pen(ws, k):   # cost of breaking after word k
    a, b = ws[k], ws[k + 1]; c = 0
    if a.lower().strip('"“') in WEAK: c += 500
    if a[:1].isupper() and b[:1].isupper() and not re.search(r'[,.;:]$', a): c += 700
    if re.search(r'[,;:]["”]?$', a): c -= 200
    if a[:1] in '"“' and not re.search(r'["”][,.;:]?$', a): c += 600   # inside a short quotation
    if a.lower() in ('drill', 'draft', 'his', 'fire', 'air', 'supply'): c += 300
    if re.fullmatch(r'[a-z]+-?', b.lower()) and b.lower() in ('percent', 'men', 'miles'): c += 300
    return c
def split(ix):
    ws = [W[i]['word'] for i in ix]; n = len(ws)
    L = lambda a, b: len(' '.join(ws[a:b]))
    if L(0, n) <= MAXC + 4: return [ix]
    best = [0] + [10 ** 9] * n; back = [0] * (n + 1)
    for b in range(1, n + 1):
        for a in range(b):
            l = L(a, b)
            if l > MAXC + 4: continue
            cost = best[a] + (MAXC - l) ** 2 + (pen(ws, b - 1) if b < n else 0) + (2000 if b - a == 1 else 0)
            if cost < best[b]: best[b] = cost; back[b] = a
    out = []; b = n
    while b > 0: a = back[b]; out.insert(0, ix[a:b]); b = a
    return out
chunks = [c for ph in phrases for c in split(ph)]

def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'
SPELL = {'refuelling': 'refueling'}   # printed in American spelling (the script keeps the spelling the voice was given)
def esc(s):
    for k, v in SPELL.items(): s = s.replace(k, v)
    return s.replace('{', '(').replace('}', ')')
ev = []
for k, c in enumerate(chunks):
    a = W[c[0]]['start']; b = W[c[-1]]['end'] + 0.35
    if k + 1 < len(chunks): b = min(b, W[chunks[k + 1][0]]['start'])
    for n, j in enumerate(c):
        s0 = a if n == 0 else W[j]['start']
        s1 = W[c[n + 1]]['start'] if n + 1 < len(c) else b
        if s1 - s0 < 0.01: continue
        words = [esc(W[x]['word']) for x in c]
        words[n] = '{\\c' + YEL + '}' + words[n] + '{\\c' + WHITE + '}'
        ev.append(f'Dialogue: 0,{ts(s0)},{ts(s1)},Cap,,0,0,0,,' + ' '.join(words))
head = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,5,2,2,120,120,108,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
open(OUT, 'w').write(head + '\n'.join(ev) + '\n')
L = [len(' '.join(W[j]['word'] for j in c)) for c in chunks]
print(len(chunks), 'lines,', len(ev), 'events; longest line', max(L), 'chars; one-word lines', sum(1 for c in chunks if len(c) == 1))
