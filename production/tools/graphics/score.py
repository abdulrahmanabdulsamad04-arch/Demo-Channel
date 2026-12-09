import sys; sys.path.insert(0,'/tmp/claude-0/s/442011283251/scratchpad/gfx')
from gfx import *
ROWS=['The length','The drill instructors','The ground','The heat','The rifle range']
def scorecard(code,fills,total=None,title='DEPOT SCORECARD',highlight=None):
    fig,ax=canvas()
    T(ax,160,930,title,size=40,font=MONO,color=GOLD)
    y0=800
    for i,r in enumerate(ROWS):
        y=y0-i*130
        lit = highlight==r
        ax.add_patch(Rectangle((140,y-58),W-280,104,color='#202325' if not lit else '#2A2C2A',lw=0))
        if lit: ax.add_patch(Rectangle((140,y-58),8,104,color=GOLD,lw=0))
        T(ax,190,y-14,r,size=48,font=HEAD,weight='bold',color=PAPER if (r in fills or lit) else MUTED)
        if r in fills:
            txt,col,sub=fills[r]
            T(ax,W-190,y+2,txt,size=46,font=HEAD,weight='heavy',color=col,ha='right')
            if sub: T(ax,W-190,y-40,sub,size=28,color=MUTED,ha='right')
        else:
            T(ax,W-190,y-14,'—',size=48,color=DIM,ha='right')
    if total:
        ax.add_patch(Rectangle((140,90),W-280,110,color=PI,lw=0,alpha=0.18))
        T(ax,W/2,128,total,size=60,font=HEAD,weight='heavy',ha='center',color=PI)
    save(fig,code)
L=('TIE',PAPER,'8 weeks at both'); D_same=('SAME STANDARD',PAPER,'same rules, same chain of command'); D_tie=('TIE',PAPER,'on paper: same rules, same chain of command')
G=('PARRIS ISLAND',PI,'half marsh, and the sand fleas'); Hh=('PARRIS ISLAND',PI,'88.5° vs 74.4° · 28 days vs 2'); R=('SAN DIEGO LEFT THE DEPOT',SD,'Parris Island shot on the island')
scorecard('B017_scorecard_empty',{})
scorecard('B046_scorecard_rows',{},highlight=None)
scorecard('B101_scorecard_heat',{'The heat':Hh},highlight='The heat')
scorecard('B122_scorecard_rifle_range',{'The heat':Hh,'The rifle range':R},highlight='The rifle range')
scorecard('B145_scorecard_drill_instructors',{'The heat':Hh,'The rifle range':R,'The drill instructors':D_same},highlight='The drill instructors')
scorecard('B148_verdict_length',{'The length':L},title='THE VERDICT',highlight='The length')
scorecard('B149_verdict_drill_instructors',{'The length':L,'The drill instructors':D_tie},title='THE VERDICT',highlight='The drill instructors')
scorecard('B150_verdict_ground',{'The length':L,'The drill instructors':D_tie,'The ground':G},title='THE VERDICT',highlight='The ground')
scorecard('B152_verdict_heat',{'The length':L,'The drill instructors':D_tie,'The ground':G,'The heat':Hh},title='THE VERDICT',highlight='The heat')
scorecard('B156_verdict_rifle_range',{'The length':L,'The drill instructors':D_tie,'The ground':G,'The heat':Hh,'The rifle range':R},title='THE VERDICT',highlight='The rifle range')
scorecard('B157_verdict_total',{'The length':L,'The drill instructors':D_tie,'The ground':G,'The heat':Hh,'The rifle range':R},title='THE VERDICT',total='HARDER PLACE: PARRIS ISLAND')
print('scorecards done')
