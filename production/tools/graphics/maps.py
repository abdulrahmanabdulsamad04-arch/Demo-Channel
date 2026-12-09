import sys; sys.path.insert(0,'/tmp/claude-0/s/442011283251/scratchpad/gfx')
from gfx import *
import numpy as np
GEO='/tmp/claude-0/s/442011283251/scratchpad/geo/'
states=[f for f in load_geo(GEO+'ne_50m_admin_1_states_provinces_lakes.geojson') if f['properties'].get('adm0_a3')=='USA' and f['properties'].get('postal') not in ('AK','HI')]
# projection fit
allxy=[albers(lon,lat) for f in states for poly in polys(f['geometry']) for ring in poly[:1] for lon,lat in ring]
xs=[p[0] for p in allxy]; ys=[p[1] for p in allxy]
minx,maxx,miny,maxy=min(xs),max(xs),min(ys),max(ys)
sc=min((W-300)/(maxx-minx),(H-260)/(maxy-miny)); ox=(W-(maxx-minx)*sc)/2; oy=(H-(maxy-miny)*sc)/2+20
def us(lon,lat):
    x,y=albers(lon,lat); return ox+(x-minx)*sc, oy+(y-miny)*sc
def usmap(ax,fill='#22262A',edge='#3A3F43'):
    for f in states:
        for poly in polys(f['geometry']):
            ax.add_patch(Polygon([us(lon,lat) for lon,lat in poly[0]],closed=True,fc=fill,ec=edge,lw=1.2,zorder=1))
MSRC='Map: Natural Earth (public domain)'
# B003 distance
fig,ax=canvas(); usmap(ax)
a=us(P['PI'][1],P['PI'][0]); b=us(P['SDD'][1],P['SDD'][0])
ax.plot([a[0],b[0]],[a[1],b[1]],color=GOLD,lw=4,ls=(0,(10,8)),zorder=3)
pin(ax,*a,PI,label='Parris Island',lx=-30,ly=-70,ha='right'); pin(ax,*b,SD,label='San Diego',lx=30,ly=-70)
mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
T(ax,mx,my+40,'≈ 2,100 miles',size=72,font=HEAD,weight='heavy',ha='center',color=GOLD,halo=True)
d=haversine_mi(P['PI'],P['SDD']); source(ax,f'{MSRC} · straight-line distance {d:,.0f} miles'); save(fig,'B003_map_2100_miles')
# B036/B037 east/west shading (no hard boundary line)
def eastwest(code,both):
    fig,ax=canvas(); usmap(ax)
    xx=np.linspace(0,1,400)[None,:].repeat(10,0)
    east=np.zeros((10,400,4)); east[...,0:3]=matplotlib.colors.to_rgb(PI); east[...,3]=np.clip((xx-0.5)/0.35,0,1)*0.45
    ax.imshow(east,extent=[0,W,0,H],origin='lower',zorder=2,aspect='auto')
    if both:
        west=np.zeros((10,400,4)); west[...,0:3]=matplotlib.colors.to_rgb(SD); west[...,3]=np.clip((0.5-xx)/0.35,0,1)*0.45
        ax.imshow(west,extent=[0,W,0,H],origin='lower',zorder=2,aspect='auto')
    a=us(P['PI'][1],P['PI'][0]); b=us(P['SDD'][1],P['SDD'][0])
    pin(ax,*a,PI); T(ax,W-120,960,'Broadly: East → Parris Island',size=56,font=HEAD,weight='bold',ha='right',color=PI,halo=True)
    if both: pin(ax,*b,SD); T(ax,120,960,'Broadly: West → San Diego',size=56,font=HEAD,weight='bold',color=SD,halo=True)
    T(ax,W/2,100,'Broad pattern only. The exact 1966 dividing line is not shown.',size=30,ha='center',color=MUTED)
    source(ax,MSRC); save(fig,code)
eastwest('B036_map_east_parris_island',False); eastwest('B037_map_west_san_diego',True)
# regional maps
land=load_geo(GEO+'ne_10m_land.geojson')
def region(bbox):
    lat0,lat1,lon0,lon1=bbox; k=math.cos(math.radians((lat0+lat1)/2))
    sx=(W-0)/((lon1-lon0)*k); sy=(H-0)/(lat1-lat0); s=min(sx,sy)
    cx=(lon0+lon1)/2; cy=(lat0+lat1)/2
    f=lambda lon,lat: (W/2+(lon-cx)*k*s, H/2+(lat-cy)*s)
    return f
def landmap(ax,proj,bbox,fill='#2A2E2B',water='#121718'):
    ax.add_patch(Rectangle((0,0),W,H,color=water,zorder=0.6))
    lat0,lat1,lon0,lon1=bbox
    for ft in land:
        for poly in polys(ft['geometry']):
            ring=poly[0]
            lons=[p[0] for p in ring]; lats=[p[1] for p in ring]
            if max(lons)<lon0-1 or min(lons)>lon1+1 or max(lats)<lat0-1 or min(lats)>lat1+1: continue
            ax.add_patch(Polygon([proj(lo,la) for lo,la in ring],closed=True,fc=fill,ec='#4A504C',lw=1.5,zorder=1))
RSRC='Natural Earth 1:10m (public domain), simplified · pins approximate'
# Parris Island + weather station
bb=(32.10,32.75,-81.15,-80.35); pr=region(bb)
fig,ax=canvas(); landmap(ax,pr,bb)
a=pr(P['PI'][1],P['PI'][0]); m=pr(P['MCAS'][1],P['MCAS'][0])
pin(ax,*a,PI,label='Parris Island recruit depot',lx=40,ly=-14); pin(ax,*m,GOLD,label='Marine air station: the weather station',lx=40,ly=-14,size=32)
T(ax,W/2,980,'NEAREST WEATHER STATION · A FEW MILES AWAY',size=36,font=MONO,ha='center',color=GOLD,halo=True)
source(ax,RSRC); save(fig,'B074_map_parris_island_weather_station')
# San Diego depot + airport ; Dutch Flat
bb=(32.64,32.84,-117.32,-117.08); pr=region(bb)
for code,lab2 in [('B077_map_san_diego_airport_weather_station',True),('B063_map_dutch_flat',False)]:
    fig,ax=canvas(); landmap(ax,pr,bb)
    a=pr(P['SDD'][1],P['SDD'][0]); s=pr(P['SAN'][1],P['SAN'][0])
    if lab2:
        pin(ax,*a,SD,label='San Diego recruit depot',lx=-40,ly=30,ha='right'); pin(ax,*s,GOLD,label='Lindbergh Field: the weather station',lx=40,ly=-50,size=32)
        T(ax,W/2,980,'THE AIRPORT NEXT DOOR',size=36,font=MONO,ha='center',color=GOLD,halo=True)
    else:
        ax.add_patch(Circle(a,70,fc=SD,alpha=0.3,ec=SD,lw=3,zorder=4)); pin(ax,*a,SD,label='Dutch Flat · 500 acres of tideland',lx=-90,ly=40,ha='right')
        T(ax,W/2,980,'THE DEPOT SITE, ON SAN DIEGO BAY',size=36,font=MONO,ha='center',color=GOLD,halo=True)
    source(ax,RSRC+' · Brief History, San Diego depot, 1962'); save(fig,code)
# San Diego county coast: depot, Camp Matthews, Camp Pendleton
bb=(32.60,33.42,-117.75,-116.95); pr=region(bb)
def coast(code,matt=True,matt_dim=False,pend=False,route=None,title=None):
    fig,ax=canvas(); landmap(ax,pr,bb)
    d=pr(P['SDD'][1],P['SDD'][0]); mt=pr(P['MATT'][1],P['MATT'][0]); pn=pr(P['PEND'][1],P['PEND'][0])
    if route=='matt': ax.annotate('',xy=mt,xytext=d,arrowprops=dict(arrowstyle='-|>',color=GOLD,lw=5,mutation_scale=40,connectionstyle='arc3,rad=-0.2'),zorder=3)
    if route=='pend': ax.annotate('',xy=pn,xytext=d,arrowprops=dict(arrowstyle='-|>',color=GOLD,lw=5,mutation_scale=40,connectionstyle='arc3,rad=-0.25'),zorder=3)
    pin(ax,*d,SD,label='Recruit depot',lx=40,ly=-14)
    if matt: pin(ax,*mt,PAPER if not matt_dim else DIM,label='Camp Matthews, La Jolla'+(' · closed 21 Aug 1964' if matt_dim else ''),lx=40,ly=-14,lcolor=PAPER if not matt_dim else MUTED,dim=matt_dim)
    if pend: pin(ax,*pn,GOLD,label='Camp Pendleton · new range, opened 17 Aug 1964',lx=40,ly=-14,size=32)
    if title: T(ax,W/2,1000,title,size=40,font=MONO,ha='center',color=GOLD,halo=True)
    source(ax,RSRC+' · USMC Chronology 1947-1964'); save(fig,code)
coast('B104_map_camp_matthews',title='CAMP MATTHEWS · LA JOLLA')
coast('B109_map_depot_to_camp_matthews',route='matt',title='46 YEARS OF SAN DIEGO RIFLE TRAINING')
coast('B116_map_camp_pendleton_new_range',matt_dim=True,pend=True,title='THE NEW RANGE, FARTHER UP THE COAST')
coast('B117_map_route_to_pendleton',matt=False,pend=True,route='pend',title='1966: FROM THE DEPOT TO PENDLETON TO SHOOT')
coast('B123_map_two_places',matt=False,pend=True,title='TWO PLACES')
print('maps done')
