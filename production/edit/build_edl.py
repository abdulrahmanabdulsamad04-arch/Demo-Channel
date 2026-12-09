import json,glob,os,re
from PIL import Image
S='/tmp/claude-0/s/442011283251/scratchpad/'; P='/home/user/Demo-Channel/production/'
rows=json.load(open(S+'shot/rows.json')); clips=json.load(open(S+'clips/clips.json'))
W=json.load(open(S+'vo2/script_word_times.json'))
FPS=30
def ts(s): m,sec=s.split(':'); return int(m)*60+float(sec)
def isalpha(p):
    im=Image.open(p); return im.mode=='RGBA' and im.getextrema()[3][0]==0
G={}; OV={}
for f in sorted(glob.glob(P+'graphics/B*.png')):
    n=int(os.path.basename(f)[1:4]); (OV if isalpha(f) else G).setdefault(n,[]).append(f)
DOCZ={int(os.path.basename(f)[1:4]):f for f in glob.glob(P+'documents/B*_zoom.png')}
DOCP={int(os.path.basename(f)[1:4]):f for f in glob.glob(P+'documents/B*.png') if '_zoom' not in f}
STILL={}
for f in glob.glob(P+'stills/B*.jpg'):
    for m in re.findall(r'B(\d{3})',os.path.basename(f)): STILL[int(m)]=f
CL={}; SPL={}
for c in clips:
    if '_left_PI' in c['file']: SPL.setdefault(c['beat'],{})['L']=('film',c['film'],ts(c['film_in']))
    elif '_right_SD' in c['file']: SPL.setdefault(c['beat'],{})['R']=('film',c['film'],ts(c['film_in']))
    else: CL[c['beat']]=(c['film'],ts(c['film_in']))
LAB=P+'graphics/'
g=lambda name: LAB+name+'.png'
DOC=lambda name: P+'documents/'+name
segs=[]
fr=lambda t: int(round(t*FPS))
for i,r in enumerate(rows):
    n=i+1; f0=0 if n==1 else fr(r['start']); f1=fr(r['end'])
    segs.append(dict(beat=n,f0=f0,frames=f1-f0,base=None,ov=[],fade_in=0,fade_out=0))
def seg(n): return segs[n-1]
for s in segs:
    n=s['beat']
    if n in CL: s['base']=dict(kind='film',film=CL[n][0],t=CL[n][1])
    elif n in SPL and 'L' in SPL[n] and 'R' in SPL[n]: s['base']=dict(kind='split',L=SPL[n]['L'],R=SPL[n]['R'])
    elif n in G: s['base']=dict(kind='image',paths=G[n],motion='static')
    elif n in DOCZ: s['base']=dict(kind='image',paths=[DOCZ[n]],motion='kb')
    elif n in DOCP: s['base']=dict(kind='image',paths=[DOCP[n]],motion='kb')
    elif n in STILL: s['base']=dict(kind='image',paths=[STILL[n]],motion='kb')
    s['ov']=[o for o in OV.get(n,[]) if 'B148_split_graduates' not in o and 'B056_label' not in o]
# overrides
def film(name,t): return dict(kind='film',film=name,t=t)
def img(p,motion='static'): return dict(kind='image',paths=[p],motion=motion)
seg(2)['base']=film('MAKING',ts('9:40.0')+seg(1)['frames']/FPS*0.9)
seg(10)['base']=film('FEWGOOD',ts('12:52.0'))
seg(27)['base']=img(g('B027_standin_vietnam_map'))
seg(28)['base']=img(g('B028_standin_the_draft'))
seg(30)['base']=img(DOC('DOC_chron_7feb1966_greene_first_rate_zoom.png'),'kb')
seg(31)['base']=img(g('B031_standin_closed_session'))
seg(33)['base']=film('MAKING',ts('3:20.6'))
seg(35)['base']=film('MAKING',ts('2:55.4'))
seg(40)['base']=dict(kind='split',L=('film','MAKING',ts('3:08.0')),R=('film','FEWGOOD',ts('12:58.0')))
seg(41)['base']=img(g('B077_map_san_diego_airport_weather_station'))
seg(55)['base']=img(g('B055_standin_sand_fleas')); seg(56)['base']=img(g('B055_standin_sand_fleas'))
seg(62)['base']=img(g('B063_map_dutch_flat'))
seg(64)['base']=img(DOC('DOC_briefsd_dutch_flat_zoom.png'),'kb')
seg(65)['base']=film('FEWGOOD',ts('15:50.9'))
for n,ov in [(68,'B068_split_ground'),(69,'B069_split_half_marsh'),(70,'B070_split_lifted_from_bay'),(151,'B068_split_ground')]:
    seg(n)['base']=dict(kind='split',L=('image',P+'stills/B146_B151_marsh_for_split.jpg'),R=('film','FEWGOOD',ts('12:46.5')+((n-68)*2.0 if n<100 else 0.6)))
    seg(n)['ov']=[g(ov)]
seg(85)['base']=img(g('B079_temps_july_sd_peak'))
seg(67)['base']=img(g('B077_map_san_diego_airport_weather_station'))
seg(91)['base']=img(g('B092_wbgt_diagram'))
seg(99)['base']=img(g('B099_standin_still_in_use'))
seg(100)['base']=img(P+'stills/B048_aerial_parris_island_today.jpg','kb')
seg(108)['base']=img(g('B104_map_camp_matthews'))
seg(110)['base']=img(g('B109_map_depot_to_camp_matthews'))
seg(112)['base']=img(DOC('B111_chron_21aug1964_last_round_zoom.png'),'kb')
seg(113)['base']=img(DOC('B111_chron_21aug1964_last_round_page.png'),'kb')
seg(114)['base']=img(g('B114_standin_land_to_university'))
seg(115)['base']=img(g('B115_standin_uc_san_diego_today'))
seg(139)['base']=img(P+'stills/B138_B139_marsh_still_dusk_grade.jpg','kb')
seg(146)['base']=img(P+'stills/B146_B151_marsh_for_split.jpg','kb')
seg(148)['base']=img(g('B148_verdict_length'))
seg(159)['ov']=[g('B148_split_graduates')]
seg(161)['base']=img(g('B162_quote_greene_return'))
seg(165)['base']=dict(kind='split',L=('film','MAKING',ts('18:30.0')),R=('film','FEWGOOD',ts('22:20.0')))
# B135: word-timed build
words=['pride','loyalty','self-confidence','discipline','initiative','adaptability','esprit']
s135=seg(135); t0=s135['f0']/FPS; seq=[]
wt=[w for w in W if w['start']>=t0-0.05 and w['start']<(s135['f0']+s135['frames'])/FPS]
times=[]
for wd in words:
    hit=next(w for w in wt if w['word'].lower().strip('"“,.').startswith(wd))
    times.append(hit['start'])
paths=[g(f'B135_di_duties_{k}of7') for k in range(1,7)]+[g('B135_di_duties_full')]
bounds=[0]+[int(round((t-t0)*FPS)) for t in times[1:]]+[s135['frames']]
s135['base']=dict(kind='imgseq',paths=paths,frames=[bounds[k+1]-bounds[k] for k in range(7)])
# labels
for s in segs:
    b=s['base']
    if not b: continue
    if b['kind']=='film' and b['film']=='FEWGOOD': s['ov'].append(g('LABEL_film_1973_san_diego'))
    if b['kind']=='film' and b['film']=='EIGHTY': s['ov'].append(g('LABEL_film_mid_1960s'))
    if b['kind']=='split' and any(side[0]=='film' and side[1]=='FEWGOOD' for side in (b['L'],b['R'])): s['ov'].append(g('LABEL_split_right_1973'))
    if b['kind']=='image' and any('B048_aerial' in p for p in b['paths']): s['ov'].append(g('LABEL_parris_island_today'))
    if b['kind']=='image' and any(('marsh' in p and 'stills' in p) for p in b['paths']): s['ov'].append(g('LABEL_lowcountry_marsh_today'))
    if b['kind']=='split' and any(side[0]=='image' and 'marsh' in side[1] for side in (b['L'],b['R'])): s['ov'].append(g('LABEL_lowcountry_marsh_today'))
# fades
for n in (11,19,34,47,73,102,125,147): seg(n)['fade_in']=9
seg(1)['fade_in']=15; seg(139)['fade_out']=36; seg(167)['fade_out']=45; seg(140)['fade_in']=12
missing=[s['beat'] for s in segs if not s['base']]
print('segments',len(segs),'total frames',sum(s['frames'] for s in segs),'=',round(sum(s['frames'] for s in segs)/FPS,2),'s | missing base:',missing)
json.dump(segs,open(S+'edit/edl.json','w'),indent=0)
