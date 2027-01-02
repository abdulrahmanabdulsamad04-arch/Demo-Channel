# Video 6 captions: no one-word captions.
# The first build split long sentences at a fixed length, which sometimes left the last word alone on screen
# for under a second ("men.", "it."). Each such word is joined to the caption before it, and the pair is split
# again at a natural break near the middle, timed by the voice's own word times.
# The caption words map one to one onto research/data/video6_vo_word_times.json (1,838 words).
import json, re
SRT = '/home/user/Demo-Channel/research/VIDEO6_CAPTIONS.srt'
W = json.load(open('/home/user/Demo-Channel/research/data/video6_vo_word_times.json'))
def secs(t): h, m, s = t.split(':'); s, ms = s.split(','); return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}'
def wrap(words):
    text = ' '.join(words)
    if len(text) <= 42: return text
    ok = [k for k in range(1, len(words)) if len(' '.join(words[:k])) <= 42 and len(' '.join(words[k:])) <= 42]
    k = min(ok or range(1, len(words)), key=lambda k: abs(len(' '.join(words[:k])) - len(' '.join(words[k:]))))
    return ' '.join(words[:k]) + '\n' + ' '.join(words[k:])
caps = []; i = 0
for blk in open(SRT).read().strip().split('\n\n'):
    L = blk.split('\n'); a, b = [secs(v.strip()) for v in L[1].split('-->')]
    words = ' '.join(L[2:]).split(); caps.append(dict(a=a, b=b, w=words, i0=i)); i += len(words)
assert i == len(W), (i, len(W))
fixed = []
for k in range(1, len(caps)):
    c, p = caps[k], caps[k - 1]
    if len(c['w']) == 1 and abs(c['a'] - p['b']) < 0.1:
        allw = p['w'] + c['w']; n = len(allw); total = len(' '.join(allw))
        if n < 4:   # too short to split again: one caption
            p['w'], p['b'], c['w'] = allw, c['b'], []; fixed.append((k + 1, ' '.join(allw), '', 0)); continue
        def score(j):
            l1 = len(' '.join(allw[:j])); s = abs(l1 - (total - l1))
            if allw[j - 1][-1] in ',.;:': s -= 18          # prefer a break after punctuation
            return s
        j = min(range(2, n - 1), key=score)
        t = W[p['i0'] + j]['start']                         # the second caption starts with its first word
        p['w'], c['w'] = allw[:j], allw[j:]; p['b'] = c['a'] = round(t - 0.02, 3)
        fixed.append((k + 1, ' '.join(p['w'])[-25:], ' '.join(c['w'])[:25], round(c['b'] - c['a'], 2)))
caps = [c for c in caps if c['w']]
out = [f"{n}\n{ts(c['a'])} --> {ts(c['b'])}\n{wrap(c['w'])}\n" for n, c in enumerate(caps, 1)]
open(SRT, 'w').write('\n'.join(out))
for f in fixed: print(f)
print(len(fixed), 'one-word captions rejoined;', len(out), 'captions')
