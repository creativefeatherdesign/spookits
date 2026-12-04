import json,os,sys
from PIL import Image
K=json.load(open('src/kitparts.json'))
def hx(c): return '#%02X%02X%02X'%c[:3]
def parsehex(s):
    s=s.lstrip('#'); s=''.join(ch*2 for ch in s) if len(s)==3 else s
    return tuple(int(s[i:i+2],16) for i in (0,2,4))
def comp(p):
    bg=parsehex(p['bg']) if p['bg'] else (255,255,255)
    im=Image.new('RGBA',(p['w'],p['h']),bg+(255,))
    if p['img']:
        f='img/'+p['img']
        if not os.path.exists(f): return None
        o=Image.open(f).convert('RGBA').resize((p['w'],p['h']))
        im=Image.alpha_composite(im,o)
    return im.convert('RGB')
def clusters(px,thr=60):
    cl=[]
    for c in px:
        for k in cl:
            if sum((a-b)**2 for a,b in zip(c,k['c']))<thr*thr: k['n']+=1; k['s']=[s+v for s,v in zip(k['s'],c)]; break
        else: cl.append({'c':c,'n':1,'s':list(c)})
    tot=len(px); out=[(tuple(int(v/k['n']) for v in k['s']),k['n']/tot) for k in cl]
    return sorted(out,key=lambda x:-x[1])
def nearest(c,cs): return min(range(len(cs)),key=lambda i:sum((a-b)**2 for a,b in zip(c,cs[i])))
res={}
for kid,parts in K.items():
    P={(p['x'],p['y']):p for p in parts}
    body=P.get((31,0)); la=P.get((0,0)); sh=P.get((0,59)); so=P.get((0,95))
    r={'kit':kid}
    if body:
        im=comp(body)
        if im is None: r['body']='MISSING'; res[kid]=r; continue
        W,H=im.size; px=[im.getpixel((x,y)) for y in range(14,H-4) for x in range(2,W-2)]
        cl=clusters(px); r['body']=[(hx(c),round(s,2)) for c,s in cl[:3]]
        if len(cl)>1 and cl[1][1]>0.15:
            cs=[cl[0][0],cl[1][0]]
            lab=[[nearest(im.getpixel((x,y)),cs) for x in range(2,W-2)] for y in range(14,H-4)]
            mid=lab[len(lab)//2]; hz=sum(1 for a,b in zip(mid,mid[1:]) if a!=b)
            col=[row[len(mid)//2] for row in lab]; vt=sum(1 for a,b in zip(col,col[1:]) if a!=b)
            r['scan']=f'h-trans {hz} v-trans {vt}'
    if la:
        im=comp(la)
        if im: px=[im.getpixel((x,y)) for y in range(4,24) for x in range(4,24)]; r['sleeve']=[(hx(c),round(s,2)) for c,s in clusters(px)[:2]]
    if sh:
        im=comp(sh)
        if im: px=[im.getpixel((x,y)) for y in range(4,30) for x in range(12,88)]; r['shorts']=[(hx(c),round(s,2)) for c,s in clusters(px)[:2]]
    r['socks_bg']=so['bg'] if so else None
    res[kid]=r
json.dump(res,open('src/analysis.json','w'),indent=1)
for r in res.values(): print(r)
