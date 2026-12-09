import sys; sys.path.insert(0,'/tmp/claude-0/s/442011283251/scratchpad/gfx')
from gfx import *
NWS='National Weather Service, Wet Bulb Globe Temperature (WBGT)'
def thermo(ax,x,y,label,sub,col,lit=True,h=300):
    c=col if lit else DIM
    ax.add_patch(FancyBboxPatch((x-28,y),56,h,boxstyle='round,pad=0,rounding_size=28',fc='#1F2224',ec=c,lw=5))
    ax.add_patch(Circle((x,y),52,fc=c,ec=c))
    ax.add_patch(Rectangle((x-12,y),24,h*0.7,color=c,lw=0))
    T(ax,x,y-110,label,size=40,font=HEAD,weight='bold',ha='center',color=PAPER if lit else MUTED)
    T(ax,x,y-160,sub,size=28,ha='center',color=MUTED)
def wbgt_diagram(code,dim_air=False):
    fig,ax=canvas(); T(ax,W/2,960,'WET BULB GLOBE TEMPERATURE',size=64,font=HEAD,weight='heavy',ha='center',color=GOLD)
    T(ax,W/2,890,'one number for the heat a body actually feels',size=36,ha='center',color=MUTED)
    thermo(ax,420,420,'Air temperature','dry bulb: the thermometer',PAPER,lit=not dim_air)
    thermo(ax,W/2,420,'Sun','black globe',GOLD)
    thermo(ax,1500,420,'Humidity','wet bulb',SD)
    source(ax,NWS); save(fig,code)
wbgt_diagram('B092_wbgt_diagram'); wbgt_diagram('B155_wbgt_diagram_callback')
fig,ax=canvas()
T(ax,W/2,820,'WBGT  =',size=90,font=HEAD,weight='heavy',ha='center',color=GOLD)
parts=[('0.7 × wet bulb','humidity',SD),('0.2 × globe','sun',GOLD),('0.1 × air','thermometer',PAPER)]
for i,(a,b,c) in enumerate(parts):
    x=380+i*580; T(ax,x,560,a,size=72,font=HEAD,weight='bold',ha='center',color=c); T(ax,x,480,b,size=36,ha='center',color=MUTED)
    if i<2: T(ax,x+290,560,'+',size=72,font=HEAD,ha='center',color=MUTED)
source(ax,NWS+' · formula as published'); save(fig,'B093_wbgt_formula')
def pie(code,lit):
    fig,ax=canvas()
    cx,cy,r=700,520,330; start=90
    for k,(name,pct,col) in enumerate([('Air temperature',10,PAPER),('Sun',20,GOLD),('Humidity (wet bulb)',70,SD)]):
        ext=pct*3.6
        ax.add_patch(Wedge((cx,cy),r,start-ext,start,fc=col if k in lit else '#2A2D2F',ec=BG,lw=6))
        start-=ext
    T(ax,1180,720,'WHAT THE NUMBER IS MADE OF',size=34,font=MONO,color=GOLD)
    for k,(name,pct,col) in enumerate([('Air temperature',10,PAPER),('Sun',20,GOLD),('Humidity (wet bulb)',70,SD)]):
        y=600-k*130; on=k in lit
        T(ax,1180,y,f'{pct}%',size=84,font=HEAD,weight='heavy',color=col if on else DIM)
        T(ax,1400,y+14,name,size=40,font=HEAD,weight='bold',color=PAPER if on else DIM)
    source(ax,NWS+' · WBGT = 0.7 wet bulb + 0.2 globe + 0.1 air'); save(fig,code)
pie('B094_wbgt_pie_air_10',{0}); pie('B095_wbgt_pie_sun_20',{0,1}); pie('B096_wbgt_pie_humidity_70',{0,1,2})
# thermometer dims, water rises
fig,ax=canvas()
thermo(ax,640,380,'The thermometer','10% of the number',PAPER,lit=False,h=360)
import random; random.seed(4)
for i in range(70):
    x=1150+random.random()*560; y=250+random.random()*560; rr=8+random.random()*18
    ax.add_patch(Circle((x,y),rr,fc=SD,alpha=0.25+random.random()*0.5,lw=0))
T(ax,1430,180,'The water in the air',size=44,font=HEAD,weight='bold',ha='center')
T(ax,1430,130,'70% of the number',size=30,ha='center',color=MUTED)
source(ax,NWS); save(fig,'B098_thermometer_vs_humidity')
# callback text
fig,ax=canvas(); T(ax,W/2,560,'A new way to measure heat',size=110,font=HEAD,weight='bold',ha='center'); rule(ax,W/2-120,480,240)
T(ax,W/2,400,'invented on Parris Island in the 1950s',size=44,ha='center',color=MUTED); source(ax,NWS); save(fig,'B087_new_way_to_measure_heat')
# acres
fig,ax=canvas(); T(ax,160,930,'PARRIS ISLAND · 6,000 ACRES',size=40,font=MONO,color=GOLD)
ax.add_patch(Rectangle((160,380),800,340,color='#5C6B4A',lw=0)); ax.add_patch(Rectangle((960,380),800,340,color='#2F4A4F',lw=0))
for x,big,lab in [(560,'3,000','acres of high ground'),(1360,'3,000','acres of marsh')]:
    T(ax,x,560,big,size=120,font=HEAD,weight='heavy',ha='center'); T(ax,x,470,lab,size=40,ha='center')
T(ax,W/2,250,'Half of it was marsh.',size=70,font=HEAD,weight='bold',ha='center',color=GOLD)
source(ax,'1918 description (Bureau of Yards and Docks), quoted in A Brief History of MCRD Parris Island, 1962'); save(fig,'B050_acres_half_marsh')
# species
fig,ax=canvas(); T(ax,160,930,'BITING MIDGES FOUND AT PARRIS ISLAND IN NUMBERS ENOUGH TO BE MAJOR PESTS',size=32,font=MONO,color=GOLD)
for i,sp in enumerate(['Culicoides furens','Culicoides hollensis','Culicoides melleus']):
    T(ax,200,720-i*170,sp,size=96,font=HEAD,weight='bold',style='italic')
T(ax,200,190,'Study at Parris Island, September 1979 to September 1983',size=38,color=MUTED)
source(ax,'DTIC ADA141132 (1984), Control of Coastal Sand Flies, Culicoides spp.'); save(fig,'B058_three_species')
# season strip
fig,ax=canvas(); T(ax,160,930,'WHEN THE MOST COMMON ONE (C. FURENS) RULED',size=36,font=MONO,color=GOLD)
import numpy as np
xs=np.linspace(0,12,1200); a=np.clip(1-np.abs((xs-7.0)/3.2)**3,0,1)
img=np.zeros((4,1200,4)); img[...,0:3]=matplotlib.colors.to_rgb(PI); img[...,3]=(a*0.9)[None,:]
ax.imshow(img,extent=[160,1760,480,640],origin='lower',aspect='auto',interpolation='bilinear',zorder=2)
for m,l in enumerate('JFMAMJJASOND'): T(ax,160+(m+0.5)*133.3,420,l,size=40,font=MONO,ha='center',color=MUTED)
ax.add_patch(Rectangle((160,480),1600,160,fill=False,ec=DIM,lw=2))
T(ax,W/2,720,'Late spring → early fall',size=80,font=HEAD,weight='bold',ha='center')
T(ax,W/2,260,'The same months as the heat.',size=56,font=HEAD,weight='bold',ha='center',color=GOLD)
source(ax,'DTIC ADA141132 (1984): "dominant species from late spring through early fall"'); save(fig,'B059_season_late_spring_early_fall')
# 4 in 10 figures
def person(ax,x,y,col):
    ax.add_patch(Circle((x,y+150),34,color=col)); ax.add_patch(FancyBboxPatch((x-45,y),90,100,boxstyle='round,pad=0,rounding_size=30',color=col))
def figures(code,line2):
    fig,ax=canvas(); T(ax,160,930,'DRILL INSTRUCTOR SCHOOL, 1950s',size=40,font=MONO,color=GOLD)
    for i in range(10): person(ax,300+i*148,520,GOLD if i<4 else '#33373A')
    T(ax,W/2,370,'4 of every 10 who applied were accepted',size=60,font=HEAD,weight='bold',ha='center')
    if line2: T(ax,W/2,270,'Every one examined by a psychiatrist',size=50,ha='center',color=GOLD)
    source(ax,'A Brief History of MCRD Parris Island, 1891-1962 (figures for 1954)'); save(fig,code)
figures('B130_four_in_ten_accepted',False); figures('B131_psychiatrist_screening',True)
fig,ax=canvas(); T(ax,160,930,'DRILL INSTRUCTOR SCHOOL, EARLY 1960s',size=40,font=MONO,color=GOLD)
for x,big,lab,col in [(560,'5','weeks long',PAPER),(1360,'40%','of students failed',PI)]:
    T(ax,x,540,big,size=240,font=HEAD,weight='heavy',ha='center',color=col); T(ax,x,420,lab,size=48,ha='center')
source(ax,'A Brief History of MCRD Parris Island, 1891-1962 ("during the past two years")'); save(fig,'B132_five_weeks_forty_percent')
# org chart
def org(code,ig):
    fig,ax=canvas(); T(ax,160,960,'AFTER 1 MAY 1956',size=40,font=MONO,color=GOLD)
    def box(x,y,w,h,t,col,sub=None):
        ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0,rounding_size=12',fc='#202325',ec=col,lw=4))
        T(ax,x,y+(8 if sub else -12),t,size=40,font=HEAD,weight='bold',ha='center')
        if sub: T(ax,x,y-38,sub,size=28,ha='center',color=MUTED)
    box(W/2,780,620,120,'The Commandant',GOLD,'Headquarters, Washington')
    for x,t,col in [(560,'Parris Island',PI),(1360,'San Diego',SD)]:
        ax.plot([W/2,x],[720,560],color=DIM,lw=4); box(x,500,740,150,t,col,'recruit training command · under a brigadier general')
    if ig: ax.plot([W/2,W/2],[720,330],color=DIM,lw=4); box(W/2,270,760,120,'Inspector General of Recruit Training',GOLD,'a new post at Headquarters')
    source(ax,'A Chronology of the U.S. Marine Corps, 1947-1964 (entry for 1 May 1956)'); save(fig,code)
org('B141_org_chart',False); org('B142_org_chart_inspector_general',True)
# no room to shoot
fig,ax=canvas()
cx,cy=W/2,640
for r,c in [(180,PAPER),(126,BG),(81,PAPER),(36,BG)]: ax.add_patch(Circle((cx,cy),r,color=c,alpha=0.85 if c==PAPER else 1))
ax.plot([cx-170,cx+170],[cy-170,cy+170],color=PI,lw=22,solid_capstyle='round')
T(ax,W/2,280,'NO ROOM TO SHOOT',size=96,font=HEAD,weight='heavy',ha='center'); T(ax,W/2,200,'The San Diego depot always had its rifle range off the base',size=40,ha='center',color=MUTED)
source(ax,'A Brief History of the Marine Corps Base and Recruit Depot San Diego, 1914-1962'); save(fig,'B106_no_room_to_shoot')
print('misc done')
