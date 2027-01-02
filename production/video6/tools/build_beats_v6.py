# Video 6: split the timed script into shots ("beats") and write the caption file.
# Input: research/data/video6_vo_word_times.json (every script word with its time in the master voiceover)
import json, re
R = '/home/user/Demo-Channel/research/'
W = json.load(open(R + 'data/video6_vo_word_times.json'))
END = 750.02  # master length in seconds

# ---- sentences ----
sents, cur = [], []
for i, w in enumerate(W):
    cur.append(i)
    nxt_sec = i + 1 < len(W) and W[i + 1]['sec'] != w['sec']
    if re.search(r'[.?!]["”]?$', w['word']) or nxt_sec or i == len(W) - 1:
        sents.append(cur); cur = []

def dur(ix): return W[ix[-1]]['end'] - W[ix[0]]['start']

# split long sentences (over 8 s) at the comma, colon or semicolon nearest the middle
beats = []
for s in sents:
    stack = [s]
    while stack:
        b = stack.pop(0)
        if dur(b) <= 8.0 or len(b) < 8:
            beats.append(b); continue
        mid = W[b[0]]['start'] + dur(b) / 2
        cands = [k for k in range(2, len(b) - 2) if re.search(r'[,:;]$', W[b[k]]['word'])]
        if not cands:
            beats.append(b); continue
        k = min(cands, key=lambda k: abs(W[b[k]]['end'] - mid))
        stack[0:0] = [b[:k + 1], b[k + 1:]]

# merge very short beats (under 1.6 s) into the next beat of the same section
merged = []
for b in beats:
    keep = ' '.join(W[i]['word'] for i in merged[-1]) in ("It didn't.",) if merged else False   # the U-Tapao answer gets its own shot
    if merged and not keep and dur(merged[-1]) < 1.6 and W[merged[-1][0]]['sec'] == W[b[0]]['sec']:
        merged[-1] = merged[-1] + b
    else:
        merged.append(b)
beats = merged

out = []
for n, b in enumerate(beats, 1):
    start = 0.0 if n == 1 else W[b[0]]['start'] - 0.15
    out.append(dict(beat=n, sec=W[b[0]]['sec'], start=round(start, 3),
                    text=' '.join(W[i]['word'] for i in b), words=[b[0], b[-1]]))
for n in range(len(out)):
    out[n]['end'] = round(out[n + 1]['start'] if n + 1 < len(out) else END, 3)
    out[n]['length'] = round(out[n]['end'] - out[n]['start'], 2)
json.dump(out, open(R + 'data/video6_beats.json', 'w'), indent=0)

# ---- captions: at most 2 lines of 42 characters, 1 to 7 seconds each ----
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}'
cues, cur = [], []
def flush():
    if cur: cues.append(list(cur)); cur.clear()
for s in sents:
    for i in s:
        text = ' '.join(W[j]['word'] for j in cur + [i])
        if cur and (len(text) > 80 or W[i]['end'] - W[cur[0]]['start'] > 6.5):
            flush()
        cur.append(i)
    flush()
srt = []
for n, c in enumerate(cues):
    a = W[c[0]]['start']; b = W[c[-1]]['end'] + 0.25
    b = max(b, a + 1.0)
    if n + 1 < len(cues): b = min(b, W[cues[n + 1][0]]['start'] - 0.02)
    words = [W[i]['word'] for i in c]; text = ' '.join(words)
    if len(text) > 42:  # break into two balanced lines
        best = min(range(1, len(words)), key=lambda k: abs(len(' '.join(words[:k])) - len(' '.join(words[k:]))))
        text = ' '.join(words[:best]) + '\n' + ' '.join(words[best:])
    srt.append(f'{n + 1}\n{ts(a)} --> {ts(b)}\n{text}\n')
open(R + 'VIDEO6_CAPTIONS.srt', 'w').write('\n'.join(srt))
L = [b['length'] for b in out]
print(f'beats {len(out)}, mean {sum(L)/len(L):.1f} s, shortest {min(L):.1f}, longest {max(L):.1f}; captions {len(srt)}')
