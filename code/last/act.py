"""poses, timing charts, tracks"""
from cast import *
import cv2, copy
BG={}
def bg(k):
    if k not in BG: BG[k]=cv2.cvtColor(cv2.imread(f'/home/claude/show/last/bg_{k}.png'),cv2.COLOR_BGR2RGBA)
    return BG[k]
# ------------------------------------------------ pose = nested dict of numbers / lists / names
def mix(a,b,t):
    if isinstance(a,dict):
        o={}
        for k in set(a)|set(b): o[k]=(b[k] if t>=.5 else a[k]) if k=='f' and k in a and k in b else mix(a[k],b[k],t) if (k in a and k in b) else (b.get(k,a.get(k)) if t>=.5 else a.get(k,b.get(k)))
        return o
    if isinstance(a,(int,float)) and isinstance(b,(int,float)) and not isinstance(a,bool): return a+(b-a)*t
    if isinstance(a,(list,tuple)) and isinstance(b,(list,tuple)) and len(a)==len(b): return type(a)(mix(x,y,t) for x,y in zip(a,b))
    return b if t>=.5 else a
def P(base,**k):
    o=copy.deepcopy(base)
    for a,v in k.items():
        if isinstance(v,dict) and isinstance(o.get(a),dict): o[a]={**o[a],**v}
        else: o[a]=v
    return o
class Track:
    """what an animator writes on the exposure sheet: drawing X from frame n"""
    def __init__(s): s.k=[]
    def at(s,f,p): s.k.append((f,p)); s.k.sort(key=lambda z:z[0]); return s
    def go(s,f,a,b,chart=(.12,.55,1.06,1),step=2):
        for i,t in enumerate(chart): s.at(f+i*step,mix(a,b,t))
        return s
    def loop(s,f0,f1,ps,step=3):
        f=f0;i=0
        while f<f1: s.at(f,ps[i%len(ps)]); f+=step; i+=1
        return s
    def get(s,f):
        r=s.k[0][1]
        for g,p in s.k:
            if g<=f: r=p
            else: break
        return r
# ------------------------------------------------ MOOSE sitting on the couch
MB=[(452,600),(388,642),(352,730),(340,820),(372,886),(470,908),(600,908),(708,886),(742,820),(726,730),(694,640),(636,596)]
def knee(s,x,y,k=1):
    p=[(-66,1100-y),(-70,60),(-74,0),(-44,-54),(10,-66),(58,-46),(76,6),(68,80),(62,1100-y)]
    s.shape([(x+a*k,y+b) for a,b in p],M['fur'],9.5,ink=[(0,8)])
    for a,b in((-30,-22),(-6,-34),(20,-14),(-20,40),(26,60),(-2,96)): s.line([(x+a*k,y+b),(x+a*k+4,y+b+17)],5,1,1,c='#5f3826')
MOOSE=dict(body=MB,kn=[(424,912),(664,912)],head=dict(v='f',x=545,y=366,r=-3,sx=1.0,sy=1.0),eyes=dict(px=0,py=.12,up=.45,upf=.45,lo=0,tilt=3),mouth='shut',open=0,brow=0,ear=0,ant=(0,0),sock=0,
  al=dict(sp=[(420,694),(350,742),(306,806),(306,862)],h='rest',a=78,f=1),ar=dict(sp=[(664,694),(752,740),(826,756),(892,758)],h='rest',a=14,f=1),front=True)
def draw_moose(s,p,part='all'):
    if p.get('und') and p.get('arx'): p={**p,'ar2':p['arx']}
    B=p['body']; cx=sum(b[0] for b in B)/len(B)
    if part in('all','body'):
        s.shape(B,M['hood'],0); n0,n1=B[0],B[-1]; mx,my=(n0[0]+n1[0])/2,(n0[1]+n1[1])/2
        lo=[B[4],B[5],B[6],B[7]]
        with s.inside(B):
            up=[(x,y-40) for x,y in lo]; s.shape([(B[3][0]-40,B[3][1]+20)]+up+[(B[8][0]+40,B[8][1]+20),(B[8][0]+60,1000),(B[3][0]-60,1000)],M['hdk'],0)
            s.line([(B[3][0]-6,B[3][1]+16)]+up+[(B[8][0]+6,B[8][1]+16)],5.5,0,0)
            hx,hy=(B[5][0]+B[6][0])/2,(B[5][1]+B[6][1])/2-40
            s.line([(mx,my+70),((mx+hx)/2+5,(my+70+hy)/2),(hx,hy)],6,0,0)
            s.line([(hx-100,hy-4),(hx-116,hy-52),(hx-62,hy-90),(hx+62,hy-90),(hx+116,hy-52),(hx+100,hy-4)],6)
        s.shape(B,None,9.5,ink=[(0,11)])
        for q in p['kn']: knee(s,*q)
        d=n1[0]-n0[0]; r=math.degrees(math.atan2(n1[1]-n0[1],d))
        with s.at(mx,my,r,d/184,1):
            s.shape([(-124,18),(-72,72),(0,92),(72,72),(124,18),(108,-34),(-108,-34)],M['hdk'],8.5)
            for f in(p.get('cords') or (-1,1)):
                s.line([(f*34,86),(f*38,132),(f*30,180)],9,0,0,c='#f8efd6'); s.line([(f*29,88),(f*33,132),(f*25,180)],4,0,0); s.line([(f*39,86),(f*43,132),(f*35,182)],4,0,0)
    if part in('all','arms') and p['al']: sleeve(s,p['al'])
    if part in('all','arms') and p.get('ar2'): sleeve(s,p['ar2'])
    if part in('all','head'):
        h=p['head']; e=p['eyes']
        with s.at(h['x'],h['y'],h['r'],h['sx'],h['sy']):
            if h['v']=='f': moosefront(s,e,p['mouth'],p['ear'],p['ant'],p['sock']-h['r'],p['open'])
            else: moose34(s,e,p['mouth'],p['ear'],p['ant'],p['sock']-h['r'],p['brow'],p['open'],p.get('bite'))
            if p.get('drool'): x,y,l=p['drool']; s.line([(x,y-6),(x+2,y+l)],13,0,0); s.line([(x,y-8),(x+2,y+l+4)],6,0,0,c='#a9dcec'); s.shape([(x+2,y+l-6,1),(x+12,y+l+14),(x+2,y+l+26),(x-9,y+l+14)],'#a9dcec',6)
    if part in('all','arms') and p['ar']: sleeve(s,p['ar'])
def sleeve(s,a,wd=(84,74,64,58)):
    sp=a['sp']; ha=a['a']; x,y=sp[-1][:2]
    hoof(s,x,y,ha,a['h'],a['f'],a.get('k',1.0))
    s.limb(sp,list(np.interp(np.linspace(0,1,len(sp)),np.linspace(0,1,len(wd)),wd)),M['hood'],9,join=1)
    r=math.radians(ha); c,q=math.cos(r),math.sin(r); L=lambda u,v:(x+u*c-v*q,y+u*q+v*c)
    s.shape([L(-16,-33),L(8,-35),L(11,0),L(8,35),L(-16,33),L(-11,0)],M['hdk'],7.5)
# ------------------------------------------------ SNAIL
def sb(x,y,q=()):
    B=[(-71,22),(-68,120),(-54,200),(-76,290),(-88,372),(-20,398),(140,400),(330,394),(452,356,1),(360,332),(250,316),(150,250),(98,160),(80,90),(74,40)]
    return [(x+p[0],y+p[1])+tuple(p[2:]) for p in B]
SNAIL=dict(body=sb(1330,440),shell=dict(x=1500,y=610,r=0,k=1.0,sx=1.0),spin=None,head=dict(x=1336,y=408,r=0,sx=1,sy=1),eyes=dict(px=.0,py=.12,up=.42,lo=0,tilt=3),el={},er={},
  L=((-36,-110),(-52,-176)),R=((30,-116),(46,-190)),mouth='shut',mus=0,
  af=dict(sp=[(1290,596),(1226,650),(1150,700),(1080,742)],h='rest',a=160,f=-1),ab=dict(sp=[(1392,596),(1462,640),(1470,700),(1412,746)],h='rest',a=160,f=-1),sweat=())
def draw_snail(s,p,part='all'):
    sh=p['shell']
    if part in('all','body'):
        if p['ab'] and p['ab'].get('behind'): narm(s,p['ab'])
        shell(s,sh['x'],sh['y'],sh['r'],sh['k'],sh['sx'],p['spin'])
        B=p['body']; s.shape(B,N['skin'],0)
        with s.inside(B):
            q=curve([(b[0],b[1]) for b in B[1:9]])[0]; s.brush(q,46/s.lw,t0=1,t1=1,c=N['belly'],cal=.08)
        s.shape(B,None,9.5,ink=[(0,len(B)-1)])
    if part in('all','head'):
        h=p['head']
        with s.at(h['x'],h['y'],h['r'],h['sx'],h['sy']):
            s.flat([(-60,20),(62,16),(66,60),(62,104),(-54,104),(-62,60)],N['skin'])          # neck patch
            snailhead34(s,p['eyes'],p['L'],p['R'],p['mouth'],0,p['el'],p['er'])
            for (x,y,k) in p['sweat']: s.shape([(x,y-26*k,1),(x+12*k,y),(x,y+13*k),(x-12*k,y)],'#a9dcec',6)
    if part in('all','arms'):
        if p['ab'] and not p['ab'].get('behind'): narm(s,p['ab'])
        if p['af']: narm(s,p['af'])
def narm(s,a):
    sp=a['sp']; mitt(s,sp[-1][0],sp[-1][1],a['a'],a['h'],a['f'],a.get('k',.9)); s.limb(sp,[32]+[26]*(len(sp)-1),N['skin'],8.5,join=1.1,end=1)
# ------------------------------------------------ props
def bowl(s,x,y,chips=(),r=0):
    with s.at(x,y,r):
        s.ell(0,-24,104,30,'#f3efe2',8); s.ell(0,-20,84,19,'#d8d0bd',0)
        for cx,cy,a in chips: 
            with s.at(cx,cy,a): crisp(s,6)
def bowl_front(s,x,y,r=0):
    with s.at(x,y,r):
        P_=[(-104,-22,1),(-70,-2),(0,8),(70,-2),(104,-22,1),(92,34),(56,66),(0,72),(-56,66),(-92,34)]
        s.shape(P_,'#f3efe2',0)
        with s.inside(P_): s.shape([(-120,22),(0,48),(120,22),(120,38),(0,64),(-120,38)],'#e2574a',0)
        s.shape(P_,None,8.5)
def chip(s,x,y,r=0,k=1):
    with s.at(x,y,r,k): crisp(s,7/k**.5)
def shade(s,pts,a=70): s.flat(pts,'#24493f',a)
