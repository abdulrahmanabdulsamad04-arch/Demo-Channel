import json,subprocess,sys,os
F='/tmp/claude-0/s/442011283251/scratchpad/films/'; OUT='/tmp/claude-0/s/442011283251/scratchpad/clips/'
rows=json.load(open('/tmp/claude-0/s/442011283251/scratchpad/shot/rows.json'))
SRC={'MAKING':('MAKING.mp4','crop=960:720:160:0,setsar=1','Making of a Marine (National Archives 428-MN-9525), early 1960s, Parris Island'),
     'TRANS':('TRANS.mpeg','scale=960:720,setsar=1','The Transition (DoD PIN 23418), 1965, Parris Island'),
     'EIGHTY':('EIGHTY.mpeg','scale=960:720,setsar=1','Your First Eighty Days (DoD PIN 23417), catalogued 1966'),
     'FEWGOOD':('FEWGOOD.mpeg','scale=960:720,setsar=1','...A Few Good Men (DoD PIN 23521), 1973'),
     'TIPI70':('TIPI70.mpeg','scale=960:720,setsar=1','This Is Parris Island (DoD PIN 25528), 1970, Parris Island')}
def ts(s):
    if isinstance(s,(int,float)): return float(s)
    m,sec=s.split(':'); return int(m)*60+float(sec)
def cut(beat,film,start,note='',extra=1.0,suffix=''):
    r=rows[beat-1]; dur=r['end']-r['start']+extra
    fn,vf,label=SRC[film]; st=ts(start)
    name=f"B{beat:03}_{film}_{int(st//60):02}m{st%60:04.1f}s{suffix}.mp4".replace('.','_',1) if False else f"B{beat:03}{suffix}_{film}_{int(st//60):02}{int(st%60):02}.mp4"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(st),'-i',F+fn,'-t',f'{dur:.2f}','-an','-vf',vf,'-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p',OUT+name],check=True)
    return dict(beat=beat,file=name,film=film,source=label,film_in=start,length=round(dur,2),note=note)
if __name__=='__main__':
    plan=json.load(open(sys.argv[1])); done=[]
    for p in plan:
        if not os.path.exists(F+SRC[p['film']][0]): print('missing film',p); continue
        done.append(cut(p['beat'],p['film'],p['start'],p.get('note',''),suffix=p.get('suffix','')))
    old=json.load(open(OUT+'clips.json')) if os.path.exists(OUT+'clips.json') else []
    keep={(c['beat'],c['file']) for c in done}
    old=[c for c in old if (c['beat'],c['file']) not in keep]
    json.dump(sorted(old+done,key=lambda c:(c['beat'],c['file'])),open(OUT+'clips.json','w'),indent=1)
    print(len(done),'clips cut')
