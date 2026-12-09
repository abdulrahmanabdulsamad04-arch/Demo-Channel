import sys,json,collections,datetime; sys.path.insert(0,'/tmp/claude-0/s/442011283251/scratchpad/gfx')
from gfx import *
NS='NOAA NCEI 1966 records · MCAS near Parris Island · San Diego Lindbergh Field'
# thermometer bars
def bars(code,show,title='JULY 1966'):
    fig,ax=canvas()
    T(ax,160,960,title,size=40,font=MONO,color=GOLD)
    x0,y0,hpx=700,180,650; lo,hi=60,100
    ypx=lambda t: y0+(t-lo)/(hi-lo)*hpx
    for t in range(60,101,10):
        ax.plot([x0-60,x0+760],[ypx(t),ypx(t)],color=GRID,lw=1.5,zorder=1); T(ax,x0-90,ypx(t)-12,f'{t}°',size=30,color=MUTED,ha='right')
    for k,(name,avg,peak,col,xb) in enumerate([('Parris Island',88.5,95,PI,x0+60),('San Diego',74.4,78,SD,x0+420)]):
        if 'avg'+str(k) in show:
            ax.add_patch(Rectangle((xb,y0),260,ypx(avg)-y0,color=col,lw=0,zorder=2))
            T(ax,xb+130,ypx(avg)-80,f'{avg}°F',size=60,font=HEAD,weight='heavy',ha='center',color=PAPER)
            T(ax,xb+130,y0-60,name,size=40,font=HEAD,weight='bold',ha='center',color=col)
        if 'peak'+str(k) in show:
            ax.plot([xb-20,xb+280],[ypx(peak),ypx(peak)],color=GOLD,lw=5,zorder=3)
            T(ax,xb+290,ypx(peak)-14,f'hottest day {peak}°',size=32,color=GOLD,weight='bold')
    T(ax,160,820,'Average daily high',size=36,color=PAPER); T(ax,160,770,'— hottest day of the month',size=32,color=GOLD)
    source(ax,NS); save(fig,code)
bars('B075_temps_july_pi_avg',{'avg0'}); bars('B076_temps_july_pi_peak',{'avg0','peak0'})
bars('B078_temps_july_sd_avg',{'avg0','peak0','avg1'}); bars('B079_temps_july_sd_peak',{'avg0','peak0','avg1','peak1'})
# August
def aug(code,both):
    fig,ax=canvas(); T(ax,160,960,'AUGUST 1966 · HOTTEST DAY',size=40,font=MONO,color=GOLD)
    for k,(name,v,col) in enumerate([('Parris Island',95,PI),('San Diego',83,SD)]):
        if k==1 and not both: continue
        x=W/2-420+k*840
        T(ax,x,520,f'{v}°F',size=230,font=HEAD,weight='heavy',ha='center',color=col); T(ax,x,400,name,size=50,font=HEAD,weight='bold',ha='center')
    source(ax,NS); save(fig,code)
aug('B083_august_pi_95',False); aug('B084_august_sd_83',True)
# calendar grids from daily records
d=json.load(open('/tmp/claude-0/s/442011283251/scratchpad/data/daily1966.json'))
hot=collections.defaultdict(set)
for r in d:
    if r.get('TMAX') not in (None,'') and float(r['TMAX'])>=90: hot[r['STATION']].add(r['DATE'])
assert len(hot['USW00093831'])==28 and len(hot['USW00023188'])==2
M='JFMAMJJASOND'
def grid(ax,x0,ytop,days,col,label):
    T(ax,x0,ytop+60,label,size=40,font=HEAD,weight='bold',color=col)
    c=26
    for m in range(12):
        T(ax,x0-30,ytop-m*c-20,M[m],size=26,font=MONO,color=MUTED,ha='right')
        nd=(datetime.date(1966,m+2,1)-datetime.date(1966,m+1,1)).days if m<11 else 31
        for dd in range(nd):
            key=f'1966-{m+1:02}-{dd+1:02}'
            ax.add_patch(Rectangle((x0+dd*(c+4),ytop-m*c-c+4),c,c-6,color=col if key in days else '#26292B',lw=0))
    T(ax,x0+31*(c+4)+30,ytop-150,f'{len(days)}',size=120,font=HEAD,weight='heavy',color=col)
    T(ax,x0+31*(c+4)+30,ytop-200,'days',size=36,color=MUTED)
def cal(code,both):
    fig,ax=canvas(); T(ax,160,1000,'DAYS AT 90°F OR MORE, 1966',size=40,font=MONO,color=GOLD)
    grid(ax,220,870 if both else 740,hot['USW00093831'],PI,'Near Parris Island')
    if both: grid(ax,220,430,hot['USW00023188'],SD,'San Diego')
    source(ax,'NOAA NCEI daily records, 1966 (TMAX ≥ 90°F) · MCAS near Parris Island · Lindbergh Field'); save(fig,code)
cal('B080_calendar_pi_28_days',False); cal('B081_calendar_both_28_vs_2',True)
# callbacks
for code,a,b in [('B153_callback_88_vs_74','88.5°','74.4°'),('B154_callback_28_vs_2','28 days','2')]:
    fig,ax=canvas()
    T(ax,W/2-80,520,a,size=200,font=HEAD,weight='heavy',ha='right',color=PI); T(ax,W/2,540,'vs',size=60,ha='center',color=MUTED); T(ax,W/2+80,520,b,size=200,font=HEAD,weight='heavy',ha='left',color=SD)
    T(ax,W/2-80,400,'Parris Island',size=44,ha='right'); T(ax,W/2+80,400,'San Diego',size=44)
    source(ax,NS); save(fig,code)
print('charts done')
