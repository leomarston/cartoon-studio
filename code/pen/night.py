"""night.py: he hears something. Seven places to stand, hardly any light, and what light there is has an edge.
python3 night.py paint; python3 night.py 0 30 60 -> /tmp/ni.jpg; 'all' -> /home/claude/test/night.mp4"""
from turn import *
from slip import shard,whole
T_='/home/claude/test/';GRN=np.random.RandomState(7).randn(H,W).astype(np.float32)
def poly(P,soft=0.):
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);[c.drawPath(path(spl(p,True)),skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)) for p in P];return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,3].astype(np.float32)/255.
AMB,MOON,WARM=np.array([.30,.215,.185],np.float32),np.array([.86,.74,.58],np.float32),np.array([.56,.88,1.04],np.float32)
def light(b,m,k=MOON,amb=AMB,grain=6.):
    m=m[...,None];o=b.astype(np.float32)*(amb*(1-m)+k*m);return np.clip(o+GRN[...,None]*grain*(.35+o/255.),0,255).astype(np.uint8)
def fig(bg,f,m,k=MOON,amb=AMB*1.25):
    """a figure at night: full colour only where the light is, and that has an edge"""
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);al=a[...,3:].astype(np.float32)/255.;m=m[...,None] if isinstance(m,np.ndarray) else m;return np.clip(a[...,:3]*(amb*(1-m)+k*m)*al+bg*(1-al),0,255).astype(np.uint8)
BRN='#2A2428'
def pnt(f,seed,paper='#EDE6D2'):
    A=Water(paper,seed);ln=f(A);return over(A.out(),lambda c:ln(lambda P,w=2.6,a=.9,e=(.3,.3),**k:Pen_(c).line(P,w,e,BRN,a=a,wob=1.1,var=.22,**k)))
_P=[None,None]
def Pen_(c):
    if _P[0] is not c: _P[0]=c;_P[1]=Pen(c,2.6,5)
    return _P[1]
def top(A):
    R=random.Random(3);A.wash([(-20,-20,0),(1940,-20,0),(1940,1100,0),(-20,1100,0)],'#C9A078',.9,.35,0,size=300);E=[]
    for i in range(16):
        x0,x1=-500+i*170,-500+(i+1)*170;q=[(x0+260,-20,0),(x1+260,-20,0),(x1-40,1100,0),(x0-40,1100,0)];E.append(q);R.random()<.5 and A.wash(q,R.choice(('#B98C64','#D4AE86','#A87C58')),.5,.4,.3,size=110)
    rug=[(1010,560,0),(1800,500,0),(1890,1010,0),(1040,1090,0)];A.flat(rug,'#A8584C',1.);A.wash(rug,'#8E4A44',.6,.5,.3,size=90);A.flat([(1060,612,0),(1756,560,0),(1828,966,0),(1088,1034,0)],'#D6BE92',.9);A.flat([(1086,636,0),(1734,588,0),(1802,946,0),(1110,1006,0)],'#7F4A48',.95)
    sf=[(-20,-20,0),(760,-20,0),(742,300),(700,520,0),(-20,640,0)];A.flat(sf,'#5C4B58',1.);A.wash(sf,'#8A7884',.7,.4,.3);A.wash([(-20,470,0),(712,440,0),(700,520,0),(-20,640,0)],'#6C5A66',.8,.3,.3)
    def ln(L):
        for q in E: L([q[1][:2],q[2][:2]],2.4,.7);y=R.uniform(80,1000);u=(y+20)/1120;L([(q[0][0]+(q[3][0]-q[0][0])*u,y),(q[1][0]+(q[2][0]-q[1][0])*u,y)],2.3,.7)
        L(rug,3.,closed=True);L([(1086,636,0),(1734,588,0),(1802,946,0),(1110,1006,0)],2.2,.7,closed=True)
        for i in range(17): y=572+i*30;L([(1012+i*2,y),(990+i*2,y+4)],2.4,.8);L([(1802+i*5,510+i*29),(1826+i*5,508+i*29)],2.4,.8)
        L([(760,-10),(742,300),(700,520,0),(-10,640)],3.6);L([(-10,470),(712,440)],3.);L([(360,-10),(352,455)],2.6);L([(40,60),(320,46),(318,400),(50,416),(40,60)],2.2,.6);L([(400,44),(700,40),(684,390),(402,400),(400,44)],2.2,.6)
    return ln
def hall(A):
    VX,VY=1120,520;Z=[(-20,-20,0),(1940,-20,0),(1940,1100,0),(-20,1100,0)];A.wash(Z,'#A9B3A2',.9,.3,0,size=400);A.wash([(-20,1100,0),(960,600,0),(1280,600,0),(1940,960,0),(1940,1100,0)],'#C08E66',.95,.35,.2,size=200);A.wash([(960,430,0),(1280,430,0),(1280,600,0),(960,600,0)],'#6D6A66',.95,.3,.2)
    for P in([(300,-20,0),(620,130,0),(620,764,0),(300,930,0)],[(730,196,0),(836,250,0),(836,652,0),(730,708,0)],[(1450,190,0),(1640,60,0),(1640,814,0),(1450,706,0)]): A.wash(P,'#8A6A50',.95,.35,.35,size=140)
    def ln(L):
        for x,y in((-20,1100),(1940,960)): L([(x,y),(960 if x<0 else 1280,600)],3.)
        for x in(-700,-200,240,640,1000,1340,1700,2200): L([(x,1100),(1120+(x-1120)*.16,602)],2.3,.75)
        for y in(640,700,790,920): L([(960-(y-600)*1.96,y),(1280+(y-600)*1.83,y)],2.2,.45)
        L([(960,430,0),(1280,430,0),(1280,600,0),(960,600,0)],2.6,closed=True)
        for P in([(300,-20),(620,130,0),(620,764)],[(730,708),(730,196,0),(836,250,0),(836,652)],[(1450,706),(1450,190,0),(1640,60,0),(1640,814)]): L(P,3.)
        L([(960,430),(-20,-60)],2.8);L([(1280,430),(1940,-20)],2.8)
    return ln
def pantry(A):
    HZ=742;A.wash([(-20,-20,0),(1940,-20,0),(1940,HZ,0),(-20,HZ,0)],'#D9C08E',.85,.35,0,size=360);A.wash([(-20,HZ,0),(1940,HZ,0),(1940,1100,0),(-20,1100,0)],'#B98C64',.95,.3,.2,size=220);A.flat([(-20,HZ-70,0),(1940,HZ-60,0),(1940,HZ+2,0),(-20,HZ-4,0)],'#E8DFC8',.95)
    A.wash([(-20,-20,0),(1940,-20,0),(1940,70,0),(-20,110,0)],'#6E4E3E',.95,.4,.3);A.wash([(1500,110,0),(1556,106,0),(1610,HZ+40,0),(1556,HZ+44,0)],'#8E6A48',.9,.4,.3);A.wash([(1480,560),(1690,546),(1740,780,0),(1476,792,0)],'#C9A255',.9,.4,.3)
    def ln(L):
        L([(-10,HZ-70),(1940,HZ-60)],2.6);L([(-10,HZ-3),(1940,HZ+2)],3.);L([(-10,110),(1940,70)],3.4);L([(1500,110),(1556,560)],2.8);L([(1556,106),(1604,556)],2.8);[L([(1490+i*26,574+(i%2)*4),(1484+i*31,786)],2.2,.7) for i in range(9)];L([(1482,600),(1700,584)],3.)
        for i in range(-8,14): L([(960+i*150,HZ+4),(960+i*380,1100)],2.4,.7)
        for r in range(6):
            for k in range(14): x=60+k*140+(r%2)*70;y=150+r*88;L([(x-9,y),(x,y-9),(x+9,y),(x,y+9),(x-9,y)],1.8,.35)
    return ln
def paintall():
    for n,f,s in(('top',top,41),('hall',hall,42),('pantry',pantry,43)): cv2.imwrite(T_+f'n_{n}.png',pnt(f,s))
def tin(I,x,y,s=1.,o=0.):
    """somebody's best biscuits. A ship on it"""
    P=lambda L:place(L,x,y,0.,s);b=P([(-130,-120,0),(130,-120,0),(124,0,0),(-124,0,0)]);I.fill(b,'#3F6C8C');I.clip(b,lambda:(I.fill(P([(60,-130,0),(140,-130,0),(140,10,0),(66,10,0)]),'#2D4E68'),I.fill(P([(-130,-34,0),(130,-34,0),(130,-22,0),(-130,-22,0)]),'#D9B25E')));I.line(b,closed=True);I.fill(P([(-44,-62,0),(36,-62,0),(20,-44),(-28,-44)]),'#E9DFC4');I.fill(P([(-8,-108,0),(26,-70,0),(-8,-68,0)]),'#E9DFC4');I.fill(P([(-14,-100,0),(-14,-68,0),(-34,-68,0)]),'#E9DFC4')
    l=place([(-140,-22,0),(140,-22,0),(136,4,0),(-136,4,0)],x+(150 if o else 0)*s,y-(120+20*o)*s+(80*s if o else 0),.62 if o else 0.,s);I.fill(l,'#4F84A6');I.line(l,closed=True)
def crf(c,q,x=0.,y=0.,s=1.):
    """the big one, nose to nose"""
    q={**dict(ch=0.,lid=-.3,px=0.,py=0.,crumbs=False,up=0.),**q};I=Pen(c,4.4,sd(q));T=lambda P:[(x+a[0]*s,y+a[1]*s)+tuple(a[2:]) for a in P];h=q['ch'];T__,TS,TL='#64897E','#4B6B66','#E3D9BE'
    b=T([(-190,-80),(-214,-330),(-150,-470),(0,-520),(150,-470),(214,-330),(190,-80)]);I.fill(b,'#A84B3A');I.clip(b,lambda:I.fill(T([(70,-540,0),(110,-300),(90,-60,0),(260,-60,0),(260,-540,0)]),'#7C3530'));I.line(b,closed=True);I.line(T([(-96,-480),(-120,-300),(-110,-140)]),3.);I.line(T([(96,-478),(120,-300)]),3.)
    lo=T([(-250,-4,0),(-262-40*h,48),(-204,104+10*h),(0,120+14*h),(204,104+10*h),(262+40*h,48),(250,-4,0)]);I.fill(lo,'#37353F');I.clip(lo,lambda:I.fill(T([(-300,40),(-180,78),(0,92),(180,78),(300,40),(300,60),(180,98),(0,112),(-180,98),(-300,60)]),'#55525F'));I.line(lo[:],closed=True)
    u=T([(-256-30*h,4,0),(-276-44*h,-56),(-238,-122,0),(-150,-156),(0,-168),(150,-156),(238,-122,0),(276+44*h,-56),(256+30*h,4,0)]);I.fill(u,T__);I.clip(u,lambda:(I.fill(T([(-340,-30,0),(0,-22),(340,-30,0),(340,20,0),(-340,20,0)]),TS),I.fill(T([(120,-180,0),(150,-90),(140,20,0),(360,20,0),(360,-180,0)]),TS),I.fill(T([(-340,-74,0),(-150,-84),(0,-88),(150,-84),(340,-74,0),(340,-56,0),(150,-66),(0,-70),(-150,-66),(-340,-56,0)]),TL)))
    I.line(u,closed=True);I.line(T([(-300,-74),(-150,-84),(0,-88),(150,-84),(300,-74)]),2.8);I.line(T([(-300,-56),(-150,-66),(0,-70),(150,-66),(300,-56)]),2.8);I.line(T([(-40,-128),(-26,-134)]),8.,(.6,.6));I.line(T([(28,-134),(42,-128)]),8.,(.6,.6));I.line(T([(-70,-112),(-54,-104),(-40,-108)]),3.)
    for a,w,g in((-226,26,30),(-180,20,20),(-118,28,34),(-56,18,18),(8,24,28),(70,20,20),(128,28,32),(192,22,24)): t=T([(a,2,0),(a+w*.55,2+g,0),(a+w,2,0)]);I.fill(t,'#EFE6CF');I.line(t,3.4,(.8,.8))
    for i,(lx,ly,r) in enumerate(((-74,-262,82),(112,-232,60))):
        st=T([(lx-24,ly+r-14,0),(lx+22,ly+r-14,0),(lx+26,-150,0),(lx-28,-150,0)]);I.fill(st,'#8E8A92');I.line(st[1:3]);I.line([st[3],st[0]]);O=T([(lx+r*cos(t),ly+r*.98*sin(t)) for t in np.linspace(0,2*pi,18,endpoint=False)]);I.fill(O,'#B9B4AF');I.line(O,closed=True);Oi=T([(lx+r*.78*cos(t),ly+r*.76*sin(t)) for t in np.linspace(0,2*pi,18,endpoint=False)]);I.fill(Oi,'#F6DE8C' if i==0 else '#9AA39A')
        if i==0:
            c.save();c.clipPath(path(spl(Oi,True)),doAntiAlias=True);p=T([(lx+q['px'],ly+q['py'])])[0];c.drawCircle(p[0],p[1],9*s,skia.Paint(AntiAlias=True,Color=col(INK)));yy=ly+q['lid']*r*.76;I.fill(T([(lx-r,ly-r-9,0),(lx+r,ly-r-9,0),(lx+r,yy+4,0),(lx-r,yy-4,0)]),TS);I.line(T([(lx-r,yy-4),(lx+r,yy+4)]),5.,(1,1),wob=0);c.restore()
        else: I.line(T([(lx-30,ly-34),(lx-4,ly-6),(lx-14,ly+8),(lx+16,ly+36)]),3.,(.5,.2));I.line(T([(lx-4,ly-6),(lx+30,ly-18)]),2.8,(.6,.2));tp=T([(lx-60,ly+16,0),(lx+18,ly+34,0),(lx+12,ly+58,0),(lx-64,ly+38,0)]);I.fill(tp,'#D9CFA8');I.line(tp,2.8,closed=True)
        I.line(Oi,4.,closed=True)
    if q['crumbs']: [crb(I,*T([(a,b)])[0][:2],r*s) for a,b,r in((-150,14,9),(-30,20,8),(60,10,10),(176,30,8),(-90,60,7),(110,74,8))]
# ================================================================== seven places
CUT=[0,26,44,66,75,97,119,143];N=162
def cut(d): return max(i for i,a in enumerate(CUT) if d>=a)
IM={}
def img(n):
    if n not in IM: IM[n]=cv2.imread(T_+f'n_{n}.png')
    return IM[n]
PANES=[[(836+a*250-b*96,130+b*270+a*10,0),(836+a*250+216-b*96,140+b*270+a*10,0),(836+a*250+216-b*96-86,140+b*270+236+a*10,0),(836+a*250-b*96-86,130+b*270+236+a*10,0)] for a in(0,1) for b in(0,1)]
def s1(k,d):
    m=poly(PANES);x=[560,600,650,706,764,820,874,926,972,1012,1042,1042,1042,1042,1042,1042,1070,1118,1176,1238,1304,1372,1440,1508,1576,1640][min(25,k)];y=610-(x-560)*.10;ph=0 if 11<=k<16 else k
    b=light(img('top'),m,np.array([1.16,.80,.56],np.float32));sh=poly([[(x-60,y-30),(x+90,y-60),(x+420,y-190),(x+560,y-300),(x+600,y-270),(x+470,y-120),(x+300,y-20),(x+80,y+60),(x-50,y+50)]]) if x>690 else np.zeros((H,W),np.float32);b=(b*(1-.72*sh*m)[...,None]).astype(np.uint8)
    b=fig(b,lambda c:above(c,{},x,y,.62,ph),cv2.max(m,.0*m));bk=poly([[(-20,-20,0),(300,-20,0),(200,200),(170,420),(60,560,0),(-20,600,0)],[(1500,1100,0),(1600,900),(1780,820),(1940,800,0),(1940,1100,0)]]);return (b*(1-bk*.94)[...,None]).astype(np.uint8)
def dark(seed=0): return np.clip(np.array([30,20,17],np.float32)*(.8+.4*fbm(60+seed,420,3)[...,None])+GRN[...,None]*2.6,0,255).astype(np.uint8)
DK=[dark(i) for i in range(2)]
def s2(k,d):
    q=dict(ear='arch',lid=(-.15,-.15),px=0,mouth='flat')
    if 3<=k<7: q.update(px=-26,lid=(-.3,-.3))
    if 7<=k<11: q.update(px=26,lid=(-.3,-.3))
    if k>=11: q.update(ear='up',lid=(-1.2,-1.2),pop=1.12 if k==11 else 1.06,pr=5.,px=24,mouth='wob',brow=(-14,-14),ba=(-.8,-.8),rot=[0,4,3][min(2,k-11)])
    x,y,s=880,900,2.15;f=lambda c:(c.translate(x,y),c.scale(s,s),front(c,q),c.translate(0,0));ZOOM[0]=s
    m=poly([[(x-900,-40,0),(x+26,-40,0),(x+6,300),(x+60,440),(x+118,560),(x+20,700),(x+70,800),(x-20,1100,0),(x-900,1100,0)]]);b=DK[0].copy();w=poly([[(1180,120,0),(1460,170,0),(1360,560,0),(1100,470,0)],[(1500,176,0),(1800,226,0),(1690,640,0),(1400,574,0)]]);b=np.clip(b+w[...,None]*np.array([46,38,28]),0,255).astype(np.uint8)
    def g(c):
        I=Pen(c,4.1,5);sh=[(x-150,y-20),(x-300,y+90),(x-380,1120,0),(x+380,1120,0),(x+310,y+90),(x+150,y-20)];I.fill(sh,G);I.line(sh);f(c)
    return fig(b,g,m)
def lampfar(o,x,y,r,k=1.):
    m=poly([[(x+r*cos(t),y+r*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)]]);return np.clip(o*(1-m[...,None])+m[...,None]*np.array([118,214,250])*k,0,255).astype(np.uint8)
def s3(k,d):
    on=not(8<=k<10);lx,ly=1118+(3 if k%4<2 else -3)*(k>3),470
    m=poly([[(1060,600,0),(1176,600,0),(1420,1100,0),(520,1100,0)]]) if on else np.zeros((H,W),np.float32);b=light(img('hall'),m*.55,WARM,AMB*.80)
    big=poly([[(1010,604,0),(1000,470),(1050,400),(1130,384),(1210,420),(1236,520),(1230,604,0)],[(1180,400),(1210,340),(1262,330),(1270,346),(1226,360),(1214,430)]]);b=(b*(1-big*.93)[...,None]).astype(np.uint8)
    if on:
        b=lampfar(b,lx,ly,24);b=lampfar(b,lx+3,ly,0.1)
        t=poly([[(1054+i*24,566,0),(1062+i*24,566+(14,20,12,17,11,16)[i],0),(1072+i*24,566,0)] for i in range(6)]);b=np.clip(b*(1-t[...,None])+t[...,None]*np.array([150,196,210]),0,255).astype(np.uint8)
    q=dict(ear='up' if k>1 else 'arch',rot=[0,2,5,7,7][min(4,k//2)]);x=470+[0,10,26,34,36][min(4,k//2)];s=1.95;ZOOM[0]=s
    rim=poly([[(x+60,-60,0),(1300,-60,0),(1300,1100,0),(x+330,1100,0),(x+230,900),(x+172,700),(x+212,560),(x+196,380),(x+110,240)]]);return fig(b,lambda c:(c.translate(x,860),c.scale(s,s),back(c,q)),rim*(.75 if on else .12),WARM,AMB*.72)
def s4(k,d):
    q=dict(ear='up',lid=(-1.2,-1.2),pop=[1.,1.16,1.22,1.18][min(3,k)],pr=[7,4.4,3.2,3.2][min(3,k)],mouth='wob',brow=(-20,-20),ba=(-.8,-.8),px=6 if k<1 else 0,py=0,rot=0 if k<4 else (-1)**k*.6);s=4.1;x,y=930,1420;ZOOM[0]=s;b=DK[1]
    m=poly([[(x-60,-40,0),(1960,-40,0),(1960,1100,0),(x+150,1100,0),(x+40,820),(x+110,600),(x-10,380)]]);return fig(b,lambda c:(c.translate(x,y),c.scale(s,s),front(c,q)),m,WARM)
def s5(k,d):
    on=k>=2;c0=(900,470);r=[0,0,700,660][min(3,k)];m=poly([[(c0[0]+r*1.16*cos(t),c0[1]+r*sin(t)) for t in np.linspace(0,2*pi,30,endpoint=False)]]) if on else np.zeros((H,W),np.float32)
    b=light(img('pantry'),m,WARM,AMB*.7);sq=1 if k<2 else 0
    if on: sh=poly([[(500,900,0),(420,520),(500,180),(700,20),(980,-40,0),(1300,40),(1420,380),(1400,900,0)]]);b=(b*(1-.62*sh*m)[...,None]).astype(np.uint8)
    ch=1. if k<14 else (.35 if (k//2)%2 else 1.);q=dict(ch=ch,lid=-1.1 if 2<=k<12 else -.2,px=0 if k<12 else 8,crumbs=True);mq=dict(l=1.35,r=1.25,ear=1. if 2<=k<12 else .1,sq=1.08 if 2<=k<5 else 1.)
    if k>=14: mq.update(r=0. if (k//2)%2 else .9,sq=.97 if (k//2)%2 else 1.03)
    def g(c):
        I=Pen(c,4.2,3);tin(I,1380,1010,1.25,1.);crf(c,q,880,860,1.28);c.save();c.translate(1040,652);c.scale(1.02,1.02);c.translate(-1130,-858);mo(c,mq);c.restore()
    ZOOM[0]=1.1;return fig(b,g,m if on else 0.,np.array([.80,.96,1.04],np.float32),AMB*.8)
def s6(k,d):
    b=light(img('pantry')[:,::-1],poly([[(-20,-20,0),(1940,-20,0),(1940,1100,0),(-20,1100,0)]]),WARM*.86,AMB);sh=poly([[(1080,1100,0),(1040,760),(1090,560),(1060,430),(960,250),(900,60,0),(1010,150),(1130,330),(1210,360),(1290,120),(1370,30),(1440,60),(1430,220),(1370,380),(1440,470),(1470,640),(1420,780),(1500,900),(1560,1100,0)]]);b=(b*(1-.70*sh)[...,None]).astype(np.uint8)
    q=dict(ear='up',lid=(-1.2,-1.2),pop=1.12,pr=4.6,mouth='wob',brow=(-18,-18),ba=(-.8,-.8));cap=None
    if k>=5: q=dict(ear='up' if k<7 else 'arch',lid=(-.2,-.2),mouth='flat',px=0,py=8)
    if 8<=k<11: q.update(px=20,py=14)                                                        # the tin
    if 11<=k<13: q.update(lid=(.98,.98))
    if k>=13: q.update(cap=False,mouth='smile',lid=(-.05,-.05),brow=(-12,-12),py=2);u=min(1.,[.3,.75,1.06,1.][min(3,k-13)]);cap=(-20+120*u,-330+330*u,u)
    s=1.9;x,y=760,840;ZOOM[0]=s
    def g(c):
        c.translate(x,y);c.scale(s,s);I=Pen(c,4.1,9);sh_=[(-70,-20,0),(-116,30),(-160,96),(-184,240,0),(190,240,0),(164,100),(116,34),(72,-18,0)];I.fill(sh_,G);I.clip(sh_,lambda:(I.fill([(-52,-20,0),(-70,90),(-60,240,0),(80,240,0),(84,90),(60,-20,0)],GL),I.fill([(120,0),(130,240,0),(240,240,0),(240,0,0)],GS)));I.line(sh_);front(c,q)
        if cap: cx,cy,u=cap;P=lambda Q:place([(a[0]-8,a[1]+346)+tuple(a[2:]) for a in Q],cx,cy,pi*u,1.);limb(I,[(140,120),(190,90),(cx+74,cy+50),(cx+34,cy+30)],(46,42,36,32),G,(GS,1));capf(I,P(CF),P);hand(I,'grab',cx+44,cy+34,190,G)
    m=1.;return fig(b,g,m,np.array([.80,.97,1.03],np.float32))
def s7(k,d):
    off=k>=24;c0=(960,560);rr=430;m=poly([[(c0[0]+rr*1.25*cos(t),c0[1]+rr*sin(t)) for t in np.linspace(0,2*pi,30,endpoint=False)]]) if not off else np.zeros((H,W),np.float32)
    b=light(cv2.flip(img('top'),0),m,WARM,AMB*.62);e=(k//3)%3
    def g(c):
        I=Pen(c,3.4,4);I.fill([(790,560),(960,470),(1130,560),(960,660)],'#7E5B4E',a=.5);t=[(960+112*cos(a),556+100*sin(a)) for a in np.linspace(0,2*pi,18,endpoint=False)];I.fill(t,'#4F84A6');I.line(t,closed=True);t=[(960+94*cos(a),556+84*sin(a)) for a in np.linspace(0,2*pi,18,endpoint=False)];I.fill(t,'#2A3C4C');I.line(t,3.,closed=True);[shard(c,I,i%4,960+44*cos(i*1.3),556+36*sin(i*1.3),i*.9,.62) for i in range(6 if k<12 else 3)]
        above(c,dict(cap=False),640+(8 if e==0 else 0),580,.92,0 if e else 1);B_o=[(824+58*cos(t)*(1.+.05*(i%2)),700+50*sin(t)*(1.+.05*(i%2))) for i,t in enumerate(np.linspace(0,2*pi,28,endpoint=False))];I.fill(B_o,'#A8483A');I.line(B_o,closed=True);B_i=[(824+42*cos(t),698+35*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)];I.fill(B_i,'#6E2C28');I.line(B_i,3.,closed=True);[shard(c,I,j,824+18*cos(j*2.2),698+14*sin(j*2.2),j,.5) for j in(1,2,3)]
        P=lambda Q:[(1290+a[0]*.9-(10 if e==1 else 0),540+a[1]*.9)+tuple(a[2:]) for a in Q];hs=P([(190,-40),(330,-50),(480,-30),(480,40),(330,56),(190,46)]);I.fill(hs,'#4A4752');I.line(hs);u=P([(-130,-96),(-90,-130,0),(140,-136,0),(200,-90),(206,90),(140,140,0),(-90,130,0),(-134,90)]);I.fill(u,'#64897E');I.clip(u,lambda:(I.fill(P([(-160,60),(0,90),(220,70),(220,160,0),(-160,160,0)]),'#4B6B66'),I.fill(P([(-160,-14,0),(220,-20,0),(220,14,0),(-160,18,0)]),'#E3D9BE')));I.line(u,closed=True)
        for a_,b_,r in((-20,-66,50),(-4,70,38)): O=P([(a_+r*cos(t),b_+r*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)]);I.fill(O,'#77737D');I.line(O,closed=True);O=P([(a_-r*.7+r*.42*cos(t),b_+r*.72*sin(t)) for t in np.linspace(0,2*pi,14,endpoint=False)]);I.fill(O,'#F6DE8C' if r>40 else '#9AA39A');I.line(O,3.,closed=True)
        w=1.04 if e==2 else 1.;B=lambda Q:[(970+(a[0]-1130)*.92*w,330+(a[1]-760)*.92*w)+tuple(a[2:]) for a in Q];z=B(BD);I.fill(z,'#85746A');I.clip(z,lambda:I.fill(B([(1030,820,0),(1130,800),(1240,780,0),(1240,900,0),(1030,900,0)]),'#6A5B55'));I.line(z,closed=True);y=B([(1130+40*cos(t),824+17*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)]);I.fill(y,'#D8A446');I.line(y,3.4,closed=True);er=B([(1110,740,0),(1096,690),(1110,640),(1140,616,0),(1146,680),(1146,742,0)]);I.fill(er,'#85746A');I.line(er);limb(I,B([(1066,806),(1080,850),(1110,872)]),(14,13,12),'#85746A');shard(c,I,1,*B([(1128,884)])[0][:2],.3,.62)
    ZOOM[0]=1.;o=fig(b,g,m,np.array([.80,.96,1.04],np.float32),AMB*.7)
    return o
def s8(k,d):
    """dark. Some things one can still see"""
    b=(DK[0]*.55).astype(np.uint8)
    def g(c):
        I=Pen(c,3.,3);dot=lambda x,y,r:c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Color=col('#0B090C')))
        if not(6<=k<8):
            lx=0 if k<9 else 22
            for x,r in((620,46),(712,43)): c.drawOval(skia.Rect.MakeXYWH(x-r,520-r,2*r,2*r),skia.Paint(AntiAlias=True,Color=col('#E9E5D6')));dot(x+lx,526,7)
        if not(3<=k<5): c.drawOval(skia.Rect.MakeXYWH(1170,430,150,146),skia.Paint(AntiAlias=True,Color=col('#8C7F4C')));dot(1245-(0 if k<11 else 30),505,10)
        if k not in(9,10): [c.drawOval(skia.Rect.MakeXYWH(x,636,13,30),skia.Paint(AntiAlias=True,Color=col('#A8803A'))) for x in(948,980)]
    return over(b,g) if k<15 else (b*0)
SHOT=[s1,s2,s3,s4,s5,s6,s7,s8]
def frame(d):
    i=cut(d);ZOOM[0]=1.;return SHOT[i](d-CUT[i],d)
if __name__=='__main__':
    if sys.argv[1]=='paint': paintall()
    elif sys.argv[1]=='all':
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p',T_+'night.mp4'],stdin=subprocess.PIPE)
        for d in range(N): b=np.ascontiguousarray(frame(d)).tobytes();p.stdin.write(b);p.stdin.write(b)
        p.stdin.close();p.wait()
    else:
        R_=[]
        for d in map(int,sys.argv[1:]): a=cv2.resize(np.ascontiguousarray(frame(d)),(960,540),interpolation=3);cv2.putText(a,str(d),(8,26),0,.8,(255,255,255),2,16);R_.append(a)
        while len(R_)%2: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/ni.jpg',np.vstack([np.hstack(R_[i:i+2]) for i in range(0,len(R_),2)]),[1,90])
