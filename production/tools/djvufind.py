import re,sys,xml.etree.ElementTree as ET
def pages(path):
    root=ET.parse(path).getroot(); out=[]
    for obj in root.iter('OBJECT'):
        w=int(obj.get('width')); h=int(obj.get('height')); words=[]
        for line in obj.iter('LINE'):
            lw=[]
            for wd in line.iter('WORD'):
                c=[int(v) for v in wd.get('coords').split(',')[:4]]  # x0,y1(bottom),x1,y0(top)
                lw.append((wd.text or '',c))
            words.append(lw)
        out.append(dict(w=w,h=h,lines=words))
    return out
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def find(pgs,phrase):
    target=norm(phrase); res=[]
    for pi,pg in enumerate(pgs):
        flat=[(norm(t),c,li) for li,l in enumerate(pg['lines']) for t,c in l]
        s=''.join(t for t,_,_ in flat)
        k=s.find(target)
        if k<0: continue
        # map char offset to words
        pos=0; idx=[]
        for i,(t,c,li) in enumerate(flat):
            if pos+len(t)>k and pos<k+len(target): idx.append(i)
            pos+=len(t)
        xs=[flat[i][1] for i in idx]
        box=(min(c[0] for c in xs),min(c[3] for c in xs),max(c[2] for c in xs),max(c[1] for c in xs))
        res.append((pi,box,pg['w'],pg['h']))
    return res
if __name__=='__main__':
    pgs=pages(sys.argv[1])
    for ph in sys.argv[2:]: print(repr(ph),find(pgs,ph)[:3])
