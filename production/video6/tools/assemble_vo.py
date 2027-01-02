# Join the 13 approved sections into the Video 6 voiceover master and time every script word in it.
# Section 1 is cut at 59.45 s (the take ran on into section 2). Section 11 is paced first (pace_s11.py).
import subprocess, json, numpy as np, re, difflib
D = '/tmp/claude-0/s/442011283251/scratchpad/v6/vo/'; SR = 48000
def load(f):
    raw = subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def lufs(x):
    p = D+'_t.wav'; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',p], input=x.tobytes())
    out = subprocess.run(['ffmpeg','-v','info','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', out)[-1])
secs, trims = [], []
for i in range(1, 14):
    x = load(D+({1:'sec_01_cut.wav', 11:'sec_11_paced.wav'}.get(i, f'sec_{i:02d}.mp3')))
    env = np.convolve(np.abs(x), np.ones(480)/480, 'same'); idx = np.where(env > 10**(-50/20))[0]
    a = max(0, idx[0]-int(0.12*SR)); b = min(len(x), idx[-1]+int(0.25*SR))
    y = x[a:b]; y = y*10**((-16-lufs(y))/20); secs.append(y); trims.append(a/SR)
gap = {i: 1.3 for i in range(2, 14)}; gap.update({5: 1.4, 6: 1.5, 7: 1.5, 10: 1.6, 12: 1.7, 13: 1.5})   # a beat longer before the enemy, the first losses, Thailand, the return to U-Tapao, the ending question and the verdict
parts, offs, t = [], [], 0.0
for i, y in enumerate(secs, 1):
    if i > 1: parts.append(np.zeros(int(gap[i]*SR), np.float32)); t += gap[i]
    offs.append(dict(sec=i, start=round(t,3), trim_start=round(trims[i-1],3))); parts.append(y); t += len(y)/SR
m = np.concatenate(parts)
g = -14 - lufs(m)   # whole master to -14 LUFS, limiter as a safety net
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'volume={g:.2f}dB,alimiter=limit=0.84:level=false','-ac','2',D+'VIDEO6_VO_MASTER.wav'], input=m.tobytes())
# the stereo file measures differently from the mono mix: measure it and correct to exactly -14 LUFS
st = subprocess.run(['ffmpeg','-v','info','-i',D+'VIDEO6_VO_MASTER.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
corr = -14 - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', st)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'VIDEO6_VO_MASTER.wav','-af',f'volume={corr:.2f}dB',D+'_m.wav']); subprocess.run(['mv',D+'_m.wav',D+'VIDEO6_VO_MASTER.wav'])
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'VIDEO6_VO_MASTER.wav','-c:a','libmp3lame','-b:a','192k',D+'VIDEO6_VO_MASTER.mp3'])
json.dump(offs, open(D+'offsets.json','w'), indent=1)
# word times
src = open(D+'compare.py').read(); ns = {}; exec(src.split("src = open")[0], ns); norm = ns['norm']
script = open('/home/user/Demo-Channel/research/VIDEO6_SCRIPT.md').read()
script = '## 1. Opening' + script.split('## 1. Opening', 1)[1].split('\n---', 1)[0]   # sections only, without the header and the production notes
out = []
for k, sec in enumerate(re.split(r'^## ', script, flags=re.M)[1:]):
    sw = sec.split('\n',1)[1].split(); tr = json.load(open(D+(f'tr_{k+1:02d}.json' if k+1 != 11 else 'tr_11_paced.json'))); shift = offs[k]['start']-offs[k]['trim_start']
    a, amap, b, bmap = [], [], [], []
    for i, w in enumerate(sw):
        for tk in norm(w): a.append(tk); amap.append(i)
    for j, w in enumerate(tr):
        for tk in norm(w['w']): b.append(tk); bmap.append(j)
    times = [None]*len(sw)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag in ('equal','replace') and j2 > j1:
            for di in range(i2-i1):
                si = amap[i1+di]; w = tr[bmap[j1+min(di, j2-j1-1)]]
                if times[si] is None: times[si] = [w['s']+shift, w['e']+shift]
                else: times[si][1] = max(times[si][1], w['e']+shift)
    for i in range(len(sw)):
        if times[i] is None:
            prev = next((times[j] for j in range(i-1,-1,-1) if times[j]), None); nxt = next((times[j] for j in range(i+1,len(sw)) if times[j]), None)
            s = prev[1] if prev else (nxt[0] if nxt else offs[k]['start']); e = nxt[0] if nxt else s+0.3
            times[i] = [s, max(s+0.05, min(e, s+0.6))]
    out += [dict(sec=k+1, word=w, start=round(times[i][0],3), end=round(times[i][1],3)) for i, w in enumerate(sw)]
for i, x in enumerate(out):
    x['start'] = max(0.0, x['start'])
    if i and x['start'] < out[i-1]['start']: x['start'] = out[i-1]['start']+0.05
    x['end'] = max(x['end'], x['start']+0.05)
json.dump(out, open(D+'master_word_times.json','w'))
print('master', round(len(m)/SR,2), 's; words', len(out))
