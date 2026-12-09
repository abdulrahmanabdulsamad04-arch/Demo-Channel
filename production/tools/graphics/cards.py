import sys; sys.path.insert(0,'/tmp/claude-0/s/442011283251/scratchpad/gfx')
from gfx import *
made=[]
def chapter(code,num,title):
    fig,ax=canvas()
    T(ax,W/2,600,f'CHAPTER {num}',size=34,color=GOLD,font=MONO,ha='center')
    T(ax,W/2,470,title,size=132,font=HEAD,weight='bold',ha='center')
    rule(ax,W/2-120,420,240)
    T(ax,W/2,330,'PARRIS ISLAND vs. SAN DIEGO · 1966',size=30,color=MUTED,font=MONO,ha='center')
    made.append(save(fig,code))
for code,num,title in [('B019_chapter_eight_weeks',1,'THE EIGHT WEEKS'),('B034_chapter_who_went_where',2,'WHO WENT WHERE'),('B047_chapter_the_ground',3,'THE GROUND'),('B073_chapter_the_heat',4,'THE HEAT'),('B102_chapter_rifle_range',5,'THE RIFLE RANGE'),('B125_chapter_drill_instructor',6,'THE DRILL INSTRUCTOR'),('B147_chapter_verdict',7,'THE VERDICT')]:
    chapter(code,num,title)
def number_card(code,big,line1,src,color=PAPER,line2=None):
    fig,ax=canvas()
    T(ax,W/2,520,big,size=250,font=HEAD,weight='heavy',ha='center',color=color)
    rule(ax,W/2-120,420,240)
    T(ax,W/2,340,line1,size=52,ha='center')
    if line2: T(ax,W/2,270,line2,size=40,ha='center',color=MUTED)
    source(ax,src); made.append(save(fig,code))
number_card('B026_strength_281709','281,709','Marines on 31 December 1966','A Chronology of the U.S. Marine Corps, 1965-1969')
number_card('B029_draftees_14980','14,980','draftees taken into the Marine Corps in 1966','A Chronology of the U.S. Marine Corps, 1965-1969',color=GOLD)
number_card('B082_28_to_2','28 : 2','days at 90°F or more in 1966','NOAA NCEI 1966 daily records: MCAS near Parris Island · San Diego Lindbergh Field',line2='near Parris Island  ·  San Diego')
# title card
fig,ax=canvas()
T(ax,W/2-60,600,'PARRIS ISLAND',size=120,font=HEAD,weight='bold',ha='right',color=PI)
T(ax,W/2,600,'vs.',size=60,font=HEAD,ha='center',color=MUTED)
T(ax,W/2+60,600,'SAN DIEGO',size=120,font=HEAD,weight='bold',ha='left',color=SD)
rule(ax,W/2-120,520,240)
T(ax,W/2,420,'1966',size=90,font=HEAD,weight='bold',ha='center')
T(ax,W/2,340,'Which Marine boot camp was really harder?',size=40,ha='center',color=MUTED)
made.append(save(fig,'B011_title_card'))
# same 8 weeks
fig,ax=canvas()
T(ax,W/2,600,'SAME MARINE CORPS',size=60,font=HEAD,weight='bold',ha='center',color=MUTED)
T(ax,W/2,470,'SAME 8 WEEKS',size=130,font=HEAD,weight='heavy',ha='center')
T(ax,W/2,370,'SAME TITLE AT THE END',size=60,font=HEAD,weight='bold',ha='center',color=MUTED)
made.append(save(fig,'B006_same_8_weeks'))
# weeks bars
fig,ax=canvas()
T(ax,160,900,'RECRUIT TRAINING, BEFORE AND AFTER 1 SEPTEMBER 1965',size=34,font=MONO,color=GOLD)
for i,(lab,wk,col) in enumerate([('Before',12,DIM),('From Sept 1965',8,PI)]):
    y=640-i*230; ax.add_patch(Rectangle((160,y),wk*110,140,color=col,lw=0))
    T(ax,160,y+170,lab,size=40,color=MUTED)
    T(ax,160+wk*110+30,y+45,f'{wk} weeks',size=70,font=HEAD,weight='bold')
T(ax,160,230,'A THIRD LESS BOOT CAMP',size=80,font=HEAD,weight='heavy',color=GOLD)
source(ax,'A Chronology of the U.S. Marine Corps, 1965-1969 (entry for 1 Sept 1965)'); made.append(save(fig,'B024_12_vs_8_weeks'))
# FMJ cards (text only, no film imagery)
for code,stamp in [('B044_fmj_card',None),('B045_fmj_set_on_parris_island','SET ON: PARRIS ISLAND')]:
    fig,ax=canvas()
    T(ax,W/2,640,'The boot camp movie everybody remembers',size=40,ha='center',color=MUTED)
    T(ax,W/2,500,'FULL METAL JACKET',size=120,font=HEAD,weight='heavy',ha='center')
    T(ax,W/2,420,'(1987)',size=44,ha='center',color=MUTED)
    if stamp:
        bx=FancyBboxPatch((W/2-470,190),940,140,boxstyle='round,pad=0,rounding_size=10',fill=False,ec=PI,lw=6)
        ax.add_patch(bx); T(ax,W/2,238,stamp,size=72,font=HEAD,weight='heavy',ha='center',color=PI)
    made.append(save(fig,code))
# three lines
fig,ax=canvas()
for i,(t,c) in enumerate([('Same 8 weeks',PAPER),('Same rules',PAPER),('Same title',GOLD)]):
    T(ax,W/2,700-i*170,t,size=110,font=HEAD,weight='bold',ha='center',color=c)
source(ax,'A Chronology of the U.S. Marine Corps, 1947-1964 and 1965-1969'); made.append(save(fig,'B160_same_weeks_rules_title'))
# question card
fig,ax=canvas()
T(ax,W/2,720,'YOUR TURN',size=40,font=MONO,color=GOLD,ha='center')
T(ax,W/2-40,580,'PARRIS ISLAND',size=100,font=HEAD,weight='bold',ha='right',color=PI)
T(ax,W/2,580,'or',size=56,font=HEAD,ha='center',color=MUTED)
T(ax,W/2+40,580,'SAN DIEGO?',size=100,font=HEAD,weight='bold',ha='left',color=SD)
T(ax,W/2,420,'What year?   What platoon?',size=64,font=HEAD,weight='bold',ha='center')
T(ax,W/2,300,'Tell us in the comments',size=44,ha='center',color=MUTED)
made.append(save(fig,'B164_question_card'))
# end screen template (leave space for YouTube elements)
fig,ax=canvas()
T(ax,W/2,930,'From the record. Checked by the men who lived it.',size=40,ha='center',color=MUTED)
for x in (230,1010):
    ax.add_patch(FancyBboxPatch((x,330),680,382,boxstyle='round,pad=0,rounding_size=14',fill=False,ec=DIM,lw=3,ls=(0,(8,8))))
T(ax,570,290,'next video',size=28,font=MONO,ha='center',color=DIM); T(ax,1350,290,'best for you',size=28,font=MONO,ha='center',color=DIM)
ax.add_patch(Circle((W/2,170),70,fill=False,ec=DIM,lw=3,ls=(0,(8,8)))); T(ax,W/2,60,'subscribe',size=26,font=MONO,ha='center',color=DIM)
made.append(save(fig,'B167_end_screen_template'))
print('\n'.join(made))
