# Section 11 ('Ubon, 1972') was read the fastest (171 words a minute). Widen each pause after a sentence by 0.4 s,
# cutting at the quietest point of the existing pause, so no word is touched; then re-time its words.
import json, subprocess, numpy as np
D = '/tmp/claude-0/s/442011283251/scratchpad/v6/vo/'; SR = 48000
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+'sec_11.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout, np.float32)
tr = json.load(open(D+'tr_11.json'))
cuts = []
for k in range(len(tr)-1):
    if tr[k]['w'][-1] in '.?!:' and tr[k+1]['s'] - tr[k]['e'] > 0.15:
        a, b = int(tr[k]['e']*SR), int(tr[k+1]['s']*SR)
        env = np.convolve(np.abs(x[a:b]), np.ones(240)/240, 'same'); cuts.append(a + int(np.argmin(env)))
parts, last = [], 0
for c in cuts: parts += [x[last:c], np.zeros(int(0.4*SR), np.float32)]; last = c
parts.append(x[last:]); y = np.concatenate(parts)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',D+'sec_11_paced.wav'], input=y.tobytes())
print(len(cuts), 'pauses widened;', round(len(x)/SR,2), '->', round(len(y)/SR,2), 's')
# the words after each widened pause move later by 0.4 s for every pause before them
cut_t = [c/SR for c in cuts]
json.dump([dict(w, s=round(w['s']+0.4*sum(c < w['s'] for c in cut_t),3), e=round(w['e']+0.4*sum(c < w['s'] for c in cut_t),3)) for w in tr], open(D+'tr_11_paced.json','w'))
