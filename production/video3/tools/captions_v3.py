# Video 3 captions, final pass (20 Dec 2026):
# 1. A caption that starts in a pause is moved to where the speech really starts (measured in the voice master),
#    because the word times put the first word after a pause up to a second early.
# 2. Lines are re-wrapped so that no line is longer than 42 characters.
import re, subprocess, numpy as np
SRT = '/home/user/Demo-Channel/research/VIDEO3_CAPTIONS.srt'
WAV = '/tmp/claude-0/s/442011283251/scratchpad/v3/vo/VIDEO3_VO_MASTER.wav'
SR = 16000
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', WAV, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                 capture_output=True).stdout, np.float32)
def db(t):  # level of the 10 ms starting at t
    s = x[int(t * SR):int(t * SR) + SR // 100]
    return 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-9) if len(s) else -200
def speech_start(a, limit=1.6):
    """If a caption starts on the tail of the previous sentence or in a pause, return the time speech resumes; else a.
    Rule: allow up to 0.25 s of tail, then nothing above -32 dB until a pause of at least 150 ms below -42 dB
    (so a first word spoken before the pause never delays the caption); speech resumes at the first 10 ms above -32 dB."""
    t, quiet, seen = a, 0, False
    while t < a + limit:
        d = db(t)
        if not seen:
            if d < -42:
                quiet += 1; seen = quiet >= 15
            else:
                quiet = 0
                if d > -32 and t > a + 0.25: return a          # the first word comes before any pause
        elif d > -32:
            return round(t - 0.06, 3)
        t += 0.01
    return a
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}'
def secs(t): h, m, s = t.split(':'); s, ms = s.split(','); return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
def wrap(text):
    words = text.split()
    if len(text) <= 42: return text
    splits = [k for k in range(1, len(words)) if len(' '.join(words[:k])) <= 42 and len(' '.join(words[k:])) <= 42]
    pool = splits or range(1, len(words))
    k = min(pool, key=lambda k: abs(len(' '.join(words[:k])) - len(' '.join(words[k:]))))
    return ' '.join(words[:k]) + '\n' + ' '.join(words[k:])
out, moved = [], []
for c in open(SRT).read().strip().split('\n\n'):
    L = c.split('\n'); a, b = [secs(v.strip()) for v in L[1].split('-->')]
    a2 = speech_start(a)
    if a2 - a > 0.15 and b - a2 >= 1.0: moved.append(round(a2 - a, 2)); a = a2
    out.append(f'{L[0]}\n{ts(a)} --> {ts(b)}\n{wrap(" ".join(L[2:]))}\n')
open(SRT, 'w').write('\n'.join(out))
print(f'{len(out)} captions; {len(moved)} moved later to the start of speech (largest {max(moved) if moved else 0} s)')
