import sys; sys.path.insert(0,'/tmp/claude-0/s/442011283251/scratchpad/gfx')
from gfx import *
GSRC='A Chronology of the U.S. Marine Corps, 1965-1969 (entry for 7 Feb 1966)'
def greene(code,extra=None):
    fig,ax=canvas()
    T(ax,W/2,700,'“making first rate Marines”',size=110,font=HEAD,weight='bold',ha='center',style='italic',color=PAPER)
    rule(ax,W/2-120,620,240)
    T(ax,W/2,540,'Gen. Wallace M. Greene Jr., Commandant of the Marine Corps',size=42,ha='center')
    T(ax,W/2,480,'on draftees, to a closed session of the House Armed Services Committee · February 1966',size=32,ha='center',color=MUTED)
    if extra: T(ax,W/2,300,extra,size=70,font=HEAD,weight='bold',ha='center',color=GOLD)
    source(ax,GSRC); save(fig,code)
greene('B032_quote_greene'); greene('B162_quote_greene_return'); greene('B163_quote_greene_which_depot',extra="He didn't say which depot.")
# bookmark overlay
fig,ax=canvas(True)
ax.add_patch(FancyBboxPatch((1310,880),540,130,boxstyle='round,pad=0,rounding_size=10',fc='#000000',ec=GOLD,lw=3,alpha=0.72))
T(ax,1340,955,'KEEP IN MIND',size=24,font=MONO,color=GOLD); T(ax,1340,905,'“making first rate Marines”',size=36,style='italic',weight='bold')
save(fig,'B033_bookmark_overlay',True)
# DI duties build-up
words=['pride','loyalty','self-confidence','discipline','initiative','adaptability','esprit de corps']
for k in range(1,len(words)+1):
    fig,ax=canvas()
    T(ax,160,900,"THE DRILL INSTRUCTOR'S JOB, IN THE CORPS' OWN WORDS",size=34,font=MONO,color=GOLD)
    for i,wd in enumerate(words):
        col=PAPER if i<k else '#26292A'
        T(ax,160+(i%2)*820,760-(i//2)*150,wd,size=84,font=HEAD,weight='bold',color=col if i!=6 else (GOLD if i<k else '#26292A'))
    source(ax,'A Brief History of the Marine Corps Recruit Depot, Parris Island, 1891-1962')
    save(fig,f'B135_di_duties_{k}of7' if k<7 else 'B135_di_duties_full')
# overlays (transparent)
def lower(code,title,sub=None,src=None):
    fig,ax=canvas(True)
    ax.add_patch(Rectangle((0,110),W,170 if sub else 120,color='#000000',alpha=0.55,lw=0))
    ax.add_patch(Rectangle((120,135),8,120 if sub else 70,color=GOLD,lw=0))
    T(ax,160,215 if sub else 155,title,size=56,font=HEAD,weight='bold')
    if sub: T(ax,160,150,sub,size=34,color='#D8D2C4')
    if src: T(ax,80,40,'Source: '+src,size=22,font=MONO,color='#D8D2C4',halo=True)
    save(fig,code,True)
lower('B030_lower_third_greene','Gen. Wallace M. Greene Jr.','Commandant of the Marine Corps')
lower('B112_lower_third_van_horn','Pvt. P. Van Horn, of San Jose','fired the last round at Camp Matthews · 21 Aug 1964, 2:15 p.m.','A Chronology of the U.S. Marine Corps, 1947-1964')
lower('B056_label_midge','A biting midge (Culicoides)','about 1/16 inch long · the insect recruits call a “sand flea”','USDA Agricultural Research Service photo')
lower('B065_label_too_salty','Too salty for grass','dirt had to be hauled in to plant a lawn','A Brief History of the Marine Corps Base and Recruit Depot San Diego, 1914-1962')
def bigover(code,big,sub,color=PAPER,src=None,pos='left'):
    fig,ax=canvas(True)
    x=140 if pos=='left' else W/2; ha='left' if pos=='left' else 'center'
    T(ax,x,330,big,size=190,font=HEAD,weight='heavy',color=color,ha=ha,halo=True)
    T(ax,x,240,sub,size=46,weight='bold',ha=ha,halo=True)
    if src: T(ax,80,40,'Source: '+src,size=22,font=MONO,color='#D8D2C4',halo=True)
    save(fig,code,True)
bigover('B002_overlay_88_5','88.5°F','average July high, 1966 · near Parris Island',color=PI,src='NOAA NCEI, MCAS station near Parris Island')
bigover('B004_overlay_san_diego_74','74.4°F','average July high, 1966 · San Diego',color=SD,src='NOAA NCEI, San Diego Lindbergh Field')
bigover('B010_overlay_hollywood_marines','“HOLLYWOOD MARINES”','what Parris Island Marines call the men from San Diego',pos='center')
def tag(code,text,color):
    fig,ax=canvas(True)
    ax.add_patch(FancyBboxPatch((80,950),len(text)*25+60,72,boxstyle='round,pad=0,rounding_size=8',fc='#000000',ec=color,lw=3,alpha=0.7))
    T(ax,110,973,text,size=36,font=HEAD,weight='bold',color=color)
    save(fig,code,True)
tag('B001_tag_parris_island_july_1966','PARRIS ISLAND · JULY 1966',PI)
tag('LABEL_parris_island','PARRIS ISLAND',PI); tag('LABEL_san_diego','SAN DIEGO',SD); tag('LABEL_today','TODAY',PAPER)
tag('LABEL_film_1965','U.S. MARINE CORPS FILM · 1965',PAPER); tag('LABEL_film_1967','U.S. MARINE CORPS FILM · 1967',PAPER); tag('LABEL_film_1970','U.S. MARINE CORPS FILM · 1970',PAPER); tag('LABEL_1950s','1950s',PAPER)
# split-screen overlays
def split(code,left,right,quote=None,dim=None):
    fig,ax=canvas(True)
    ax.plot([W/2,W/2],[0,H],color=PAPER,lw=4)
    if dim=='left': ax.add_patch(Rectangle((0,0),W/2,H,color='#000000',alpha=0.6,lw=0))
    if dim=='right': ax.add_patch(Rectangle((W/2,0),W/2,H,color='#000000',alpha=0.6,lw=0))
    for x,(t,c) in ((W/4,left),(3*W/4,right)):
        T(ax,x,140,t,size=64,font=HEAD,weight='heavy',color=c,ha='center',halo=True)
        if quote: T(ax,x,60,quote,size=34,style='italic',ha='center',halo=True)
    save(fig,code,True)
split('B040_split_real_marines',('PARRIS ISLAND',PI),('SAN DIEGO',SD),quote='“where real Marines are made”')
split('B068_split_ground',('HALF MARSH',PI),('LIFTED OUT OF THE BAY',SD))
split('B069_split_half_marsh',('HALF MARSH',PI),('LIFTED OUT OF THE BAY',SD),dim='right')
split('B070_split_lifted_from_bay',('HALF MARSH',PI),('LIFTED OUT OF THE BAY',SD),dim='left')
split('B148_split_graduates',('PARRIS ISLAND',PI),('SAN DIEGO',SD))
lower('B165_overlay_tell_us','Tell us in the comments','which depot · what year · your platoon number')
lower('B166_overlay_hollywood_question','“Hollywood Marines”:','what didn’t the thermometer show?')
print('done')
