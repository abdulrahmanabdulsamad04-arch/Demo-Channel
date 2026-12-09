import json, math, glob, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm, patheffects as pe
from matplotlib.patches import Polygon, Rectangle, Circle, FancyBboxPatch, Wedge
for f in glob.glob('/usr/share/fonts/opentype/inter/*.otf')+glob.glob('/usr/share/fonts/truetype/liberation/*.ttf'):
    fm.fontManager.addfont(f)
BG='#17191A'; PAPER='#ECE4D3'; MUTED='#8E918A'; DIM='#4A4D49'; PI='#D2673F'; SD='#5E90BC'; GOLD='#D9A742'; GRID='#2A2D2B'
HEAD='Inter Display'; BODY='Inter'; MONO='Liberation Mono'
OUT='/home/user/Demo-Channel/production/graphics'
os.makedirs(OUT,exist_ok=True)
W,H=1920,1080
def canvas(transparent=False):
    fig=plt.figure(figsize=(W/100,H/100),dpi=100)
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off')
    if transparent:
        fig.patch.set_alpha(0); ax.patch.set_alpha(0)
    else:
        fig.patch.set_facecolor(BG)
        import numpy as np
        yy,xx=np.mgrid[0:H:4,0:W:4]; r=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
        a=np.clip((r-0.62)/0.75,0,1)**1.6*0.6
        img=np.zeros(r.shape+(4,)); img[...,3]=a
        ax.imshow(img,extent=[0,W,0,H],origin='lower',zorder=0.5,interpolation='bilinear')
    return fig,ax
def T(ax,x,y,s,size=40,color=PAPER,font=BODY,weight='regular',ha='left',va='baseline',style='normal',halo=False,alpha=1,ls=0):
    t=ax.text(x,y,s,fontsize=size*0.72,color=color,family=font,fontweight=weight,ha=ha,va=va,style=style,alpha=alpha)
    if halo: t.set_path_effects([pe.withStroke(linewidth=min(size*0.16,9),foreground='#000000',alpha=0.6)])
    return t
def source(ax,s,transparent=False):
    T(ax,80,48,'Source: '+s,size=24,color=MUTED if not transparent else '#D8D2C4',font=MONO,halo=transparent)
def rule(ax,x,y,w,color=GOLD,lw=4): ax.plot([x,x+w],[y,y],color=color,lw=lw,solid_capstyle='butt')
def save(fig,name,transparent=False):
    p=os.path.join(OUT,name+'.png')
    fig.savefig(p,dpi=100,transparent=transparent,facecolor=None if transparent else BG)
    plt.close(fig); return p
# ---------- geography ----------
def load_geo(path):
    return json.load(open(path))['features']
def polys(geom):
    if geom['type']=='Polygon': return [geom['coordinates']]
    if geom['type']=='MultiPolygon': return geom['coordinates']
    return []
def albers(lon,lat,lon0=-96,lat0=37.5,p1=29.5,p2=45.5):
    r=math.radians; n=(math.sin(r(p1))+math.sin(r(p2)))/2; C=math.cos(r(p1))**2+2*n*math.sin(r(p1))
    rho0=math.sqrt(C-2*n*math.sin(r(lat0)))/n; th=n*r(lon-lon0); rho=math.sqrt(C-2*n*math.sin(r(lat)))/n
    return rho*math.sin(th), rho0-rho*math.cos(th)
def haversine_mi(a,b):
    la1,lo1=map(math.radians,a); la2,lo2=map(math.radians,b)
    h=math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 2*6371*math.asin(math.sqrt(h))/1.609
P={'PI':(32.345,-80.685),'MCAS':(32.4774,-80.7232),'SDD':(32.7414,-117.1986),'SAN':(32.7336,-117.1897),'MATT':(32.880,-117.236),'PEND':(33.235,-117.390),'LAJOLLA':(32.8328,-117.2713)}
def pin(ax,x,y,color,r=13,label=None,lx=0,ly=0,size=34,ha='left',lcolor=PAPER,weight='bold',dim=False):
    ax.add_patch(Circle((x,y),r*1.9,color=color,alpha=0.22 if not dim else 0.1,lw=0))
    ax.add_patch(Circle((x,y),r,facecolor=color if not dim else DIM,edgecolor=PAPER,lw=3,zorder=5))
    if label: T(ax,x+lx,y+ly,label,size=size,color=lcolor,weight=weight,ha=ha,halo=True)
