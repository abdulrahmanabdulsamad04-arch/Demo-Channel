import sys,subprocess,os
sys.path.insert(0,'/tmp/claude-0/s/442011283251/scratchpad/bin')
from djvufind import pages,find
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D='/tmp/claude-0/s/442011283251/scratchpad/docs/'; OUT='/home/user/Demo-Channel/production/documents/'; os.makedirs(OUT,exist_ok=True)
W,H=1920,1080; BG=(23,25,26); GOLD=(217,167,66)
FM=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf',24)
PG={}
def pg(c):
    if c not in PG: PG[c]=pages(D+c+'.djvu.xml')
    return PG[c]
def render(c,pidx):
    f=D+f'{c}_p{pidx+1}.png'
    if not os.path.exists(f):
        subprocess.run(['pdftoppm','-f',str(pidx+1),'-l',str(pidx+1),'-r','200','-png','-singlefile',D+c+'.pdf',f[:-4]],check=True)
    return Image.open(f).convert('RGB')
def box_for(c,start,end=None):
    a=find(pg(c),start); assert a,(c,start)
    pi,b,w,h=a[0]
    if end:
        e=[x for x in find(pg(c),end) if x[0]==pi]; assert e,(c,end)
        b2=e[0][1]; b=(min(b[0],b2[0]),min(b[1],b2[1]),max(b[2],b2[2]),max(b[3],b2[3]))
    return pi,b,w,h
def compose(code,c,start,end,src,full_line=True):
    pi,b,dw,dh=box_for(c,start,end)
    im=render(c,pi); sx=im.width/dw; sy=im.height/dh
    x0,y0,x1,y1=b[0]*sx,b[1]*sy,b[2]*sx,b[3]*sy
    if full_line:  # extend to the text block width
        x0=min(x0,im.width*0.12); x1=max(x1,im.width*0.88)
    pad=18; x0-=pad; y0-=pad; x1+=pad; y1+=pad+34
    # full page view
    scale=1000/im.height; pw=int(im.width*scale)
    page=im.resize((pw,1000),Image.LANCZOS)
    hl=Image.new('RGBA',page.size,(0,0,0,0)); d=ImageDraw.Draw(hl)
    d.rectangle([x0*scale,y0*scale,x1*scale,y1*scale],fill=GOLD+(60,),outline=GOLD+(255,),width=4)
    page=Image.alpha_composite(page.convert('RGBA'),hl)
    can=Image.new('RGB',(W,H),BG); sh=Image.new('RGBA',(pw+40,1040),(0,0,0,0)); ImageDraw.Draw(sh).rectangle([20,20,pw+20,1020],fill=(0,0,0,160)); sh=sh.filter(ImageFilter.GaussianBlur(14))
    ox=(W-pw)//2; can.paste(sh,(ox-20,20-20+20),sh); can.paste(page.convert('RGB'),(ox,40))
    ImageDraw.Draw(can).text((40,H-40),'Source: '+src,font=FM,fill=(142,145,138))
    can.save(OUT+f'{code}_page.png')
    # zoomed crop around the highlight, 16:9
    cx,cy=(x0+x1)/2,(y0+y1)/2; bw=(x1-x0)*1.18; bh=max((y1-y0)*2.2,bw*9/16)
    bw=max(bw,bh*16/9); bh=bw*9/16
    L,T=max(0,cx-bw/2),max(0,cy-bh/2); R,B=min(im.width,L+bw),min(im.height,T+bh)
    crop=im.crop((int(L),int(T),int(R),int(B)))
    z=W/crop.width; crop=crop.resize((W,int(crop.height*z)),Image.LANCZOS)
    hl=Image.new('RGBA',crop.size,(0,0,0,0)); d=ImageDraw.Draw(hl)
    d.rectangle([(x0-L)*z,(y0-T)*z,(x1-L)*z,(y1-T)*z],fill=GOLD+(55,),outline=GOLD+(255,),width=6)
    crop=Image.alpha_composite(crop.convert('RGBA'),hl).convert('RGB')
    can=Image.new('RGB',(W,H),BG); can.paste(crop,(0,(H-crop.height)//2))
    dd=ImageDraw.Draw(can); dd.rectangle([0,H-64,W,H],fill=(0,0,0)); dd.text((40,H-46),'Source: '+src,font=FM,fill=(200,196,186))
    can.save(OUT+f'{code}_zoom.png')
    return pi+1
C65='A Chronology of the United States Marine Corps, Vol. IV, 1965-1969 (HQMC, 1971)'
C47='A Chronology of the United States Marine Corps, Vol. III, 1947-1964 (HQMC, 1971)'
BPI='A Brief History of the Marine Corps Recruit Depot, Parris Island, 1891-1962 (HQMC, 1962)'
BSD='A Brief History of the Marine Corps Base and Recruit Depot San Diego, 1914-1962 (HQMC, 1962)'
jobs=[
('B020_chron_1sep1965_12_to_8_weeks','CHRON65','In an effort to process the 30,000','combat effectiveness of recruits',C65),
('DOC_chron_7feb1966_greene_first_rate','CHRON65','During a closed session hearing','first rate Marines',C65),
('DOC_chron_31dec1966_14980_draftees','CHRON65','took 14,980 draftees during the year',None,C65),
('B111_chron_21aug1964_last_round','CHRON47','Camp Calvin B. Matthews, weapons training facility','fired the last round',C47),
('DOC_chron_17aug1964_stuart_mesa','CHRON47','Stuart Mesa, the Corps\' newest weapons','scheduled to close on 21 August',C47),
('B140_chron_1may1956_training_commands','CHRON47','separate recruit training commands','Inspector General of Recruit Training',C47),
('B049_briefpi_3000_acres_marsh','BRIEFPI','3,000 acres high and 3,000 acres marsh',None,BPI),
('DOC_briefpi_di_duties','BRIEFPI','pride, loyalty','esprit de corps',BPI),
('B144_briefpi_hqmc_washington_letterhead','BRIEFPI','WASHINGTON 25',None,BPI),
('B107_briefsd_rifle_range_off_base','BRIEFSD','necessary from the beginning to maintain a rifle range off the base',None,BSD),
('DOC_briefsd_dutch_flat','BRIEFSD','known as Dutch Flat',None,BSD),
]
for code,c,s,e,src in jobs:
    try: print(code,'page',compose(code,c,s,e,src))
    except AssertionError as ex: print('NOT FOUND',code,ex)
