"""vorspann.py: "Lennon the Kid", the opening. python3 vorspann.py 480 s1:0 s3:4 ... -> /tmp/va.jpg ; all -> /home/claude/test/lennon.mp4"""
from lennon import *
import orte
from schlag import mix,fertig as weich
from grund import cv
import subprocess
OUT='/home/claude/test/';_o={}
def ort(n):
    if n not in _o: _o[n]=getattr(orte,n)()
    return _o[n]
io=lambda u:u*u*(3-2*u);aus=lambda u:1-(1-u)**2.6;ein=lambda u:u**2.4
def spur(K,f):
    """[(frame, value, how it gets there)]; no third = it's simply there"""
    if f<=K[0][0]: return K[0][1]
    for a,c in zip(K,K[1:]):
        if a[0]<=f<c[0]: return a[1] if len(c)<3 else mix(a[1],c[1],c[2]((f-a[0])/(c[0]-a[0])))
    return K[-1][1]
KALT=('#04203f','#0e7fd0','#58c8ff','#d8f6ff');HEISS=('#7a1e00','#ff6a00','#ffb01e','#fff0a0')
def licht(im,cx,cy,R,seed,tint,pal=KALT):
    """everything takes the colour of the light; a ragged star where it comes from"""
    g=(im[...,0]*.30+im[...,1]*.55+im[...,2]*.15).astype(np.float32);t=np.linspace(0,1,256)*.9+.2;ra=np.stack([np.interp(t,[0,.35,.75,1],[cv(c)[k] for c in pal]) for k in range(3)],1).astype(np.uint8);a=ra[np.clip(g,0,255).astype(np.uint8)];o=cv2.addWeighted(im,1-tint,a,tint,0)
    if R>0:
        r=np.random.default_rng(seed);n=720;th=np.zeros(n)
        for m,h,w in((26,.55,5.),(46,.30,3.),(70,.16,2.)):
            for _ in range(m): c=r.integers(0,n);q=np.abs((np.arange(n)-c+n//2)%n-n//2);th=np.maximum(th,h*r.uniform(.4,1.)*np.clip(1-q/(w*r.uniform(.7,1.5)),0,1)**1.2)
        yy,xx=np.mgrid[0:H//3,0:W//3].astype(np.float32);xx=xx*3-cx;yy=yy*3-cy;d=np.hypot(xx/1.3,yy)/720.;i=(((np.arctan2(yy,xx)/6.2832)%1.)*n).astype(int)%n;w_=np.clip((R*(.62+th[i]*1.05)-d)/(.10+.07*R),0,1);w_=cv2.resize(cv2.GaussianBlur(w_.astype(np.float32),(0,0),.8),(W,H),interpolation=cv2.INTER_LINEAR)[...,None];y=np.clip(w_*2.2,0,1);k=np.clip(w_*2.2-.7,0,1);o=np.clip(o*(1-y)+cv(pal[2])*y*(1-k)+cv('#fffdf4')*y*k,0,255).astype(np.uint8)
    return o
def blatt(fn,lw=3.3): b=Blatt(lw=lw,ink=INK);fn(b);return b.a
def schatten(a,c,al):
    """only his outline, in one colour"""
    o=np.zeros_like(a);k=(a[...,3].astype(np.float32)*al).astype(np.uint8);q=cv(c)
    for i in range(3): o[...,i]=(k*(q[i]/255.)).astype(np.uint8)
    o[...,3]=k;return o
def schieb(b,x=0,y=0,k=1.,sx=1.,sy=1.,px=0,py=0): b.push(x,y,k,0,px,py,sx,sy)
# 1 ------------------------------------------------ here he is. The hand goes to the knob
def s1(f):
    g=f//2*2;R=dict(art='r',x=612,y=508,r=2.);L=dict(art='l',x=604,y=518,r=1.,m=3,boese=.5);K=spur([(0,R),(10,{**R,'zu':1}),(13,R),(24,dict(art='v',x=606,y=524)),(26,{**L,'y':522}),(28,L),(46,{**L,'boese':1.1,'blick':(-1,3)}),(56,{**L,'boese':1.1,'blick':(0,0)}),(64,{**L,'m':0,'boese':1.2,'r':3.})],g)
    dx=spur([(0,0),(24,0),(28,-8,aus),(64,-8),(68,8,aus)],g);h=spur([(0,None),(30,(430,1030,-46.)),(32,(560,900,-18.)),(34,(612,838,4.)),(36,(608,846,0.)),(66,(608,846,-16.))],g);w=0. if g<66 else -44.
    def z(b):
        b.push(350,0)
        if h is None: held(b,K,dx,w,0.)
        else: held(b,K,dx,w,1.,None,'mitte');arm_griff(b,h[0],h[1],dx,h[2])
        b.pop()
    im=auf(ort('strasse')*1,blatt(z));b=Blatt(lw=0)
    if 37<=g<44: b.push(350,0);u=(g-37)//2;r_=(50,100,60,20)[u];P=[(612+math.cos(math.radians(i*45+u*9))*r_*(1 if i%2==0 else .16),730+math.sin(math.radians(i*45+u*9))*r_*(1 if i%2==0 else .16),1) for i in range(8)];b.fill(P,'#fffbe0',line=0);b.pop();im=auf(im,b.a)
    return im
# 2 ------------------------------------------------ click, click, click
def s2(f,auf_=0):
    g=f//2*2;St=[0,-40,-78,-110,-130] if not auf_ else [-130,-70,0,75,130];w=St[0]
    for i,t in enumerate((8,20,32,44) if not auf_ else (4,11,18,25)):
        if g>=t: d=g-t;w=St[i]+(St[i+1]-St[i])*(.7 if d<2 else 1.12 if d<4 else 1.)
    w=max(-134,min(134,w));hr=w*.42 if w<0 else w*.26;c=farbe((w+130)/260.)
    def z(b):
        b.fill([(-20,-20,1),(1940,-20,1),(1940,1100,1),(-20,1100,1)],TE,line=0);b.fill([(520,-20,1),(700,-20,1),(700,200,1),(520,200,1)],'#4a5068');b.fill([(1220,-20,1),(1400,-20,1),(1400,200,1),(1220,200,1)],'#4a5068')
        b.fill([(-20,-20,1),(330,-20,1),(250,300),(170,700),(150,1100,1),(-20,1100,1)],JA,sh=[([(270,-20,1),(190,300,1),(110,700,1),(90,1100,1),(400,1100,1),(400,-20,1)],JAS)]);b.fill([(1940,-20,1),(1600,-20,1),(1690,300),(1760,700),(1780,1100,1),(1940,1100,1)],JA,sh=[([(1800,-20,1),(1860,500,1),(1850,1100,1),(1960,1100,1),(1960,-20,1)],JAS)])
        regler(b,960,540,372,w,1.,1);b.push(960,540,3.9,hr)
        b.fill([(-330,-10,1),(-150,-46,1),(-108,96,1),(-320,190,1)],JA,sh=[([(-340,90,1),(-200,60,1),(-120,30,1),(-90,120,1),(-340,220,1)],JAS)]);b.pop();b.push(960,540,3.9,0);b.pop()
        b.push(960,540,3.9,hr);hand(b);b.pop()
    im=blatt(z,4.2)[...,:3].copy();k=cv2.GaussianBlur(blatt(lambda b:b.oval(960,540,430,430,c),0),(0,0),70);u=abs(w)/130.;im=np.minimum(255,im.astype(np.uint16)+(k[...,:3]*(.18*u)).astype(np.uint16)).astype(np.uint8);return im
def hand(b):
    """the hand of arm_griff, by itself"""
    b.fill([(-172,-24,1),(-136,-38,1),(-104,80,1),(-140,96,1)],WE,sh=[([(-160,30,1),(-110,24,1),(-90,100,1),(-150,110,1)],WES)])
    b.fill([(-88,-30,1),(-60,-74),(-14,-96,1),(28,-92,1),(38,-72,1),(18,-58,1),(-24,-54),(-54,-18,1)],SK,sh=[([(-90,-16,1),(-50,-52,1),(40,-72,1),(40,-40,1),(-60,0,1)],SKS)]);b.line([(16,-90),(26,-78),(20,-64)],.75)
    Fi=[([(-46,52,1),(-8,58),(18,68,1),(34,90,1),(20,108,1),(-10,104,1),(-56,86,1)],1),([(-44,20,1),(10,24),(44,36,1),(58,60,1),(44,80,1),(12,76),(-50,58,1)],0),([(-46,-12,1),(10,-8),(50,2,1),(66,28,1),(52,48,1),(14,42),(-48,28,1)],0),([(-54,-40,1),(-4,-40),(40,-32,1),(58,-8,1),(46,12,1),(8,8),(-52,-2,1)],0)]
    for Q,d in Fi: o=Q[2];b.fill(Q,SKS if d else SK,sh=() if d else [([(o[0]-6,o[1]-8,1),(o[0]+60,o[1]-8,1),(o[0]+60,o[1]+70,1),(o[0]-26,o[1]+44,1)],SKS)]);b.line([(o[0]-10,o[1]),(o[0]-18,o[1]+18),(o[0]-14,o[1]+34)],.7);b.line([(o[0]-46,o[1]-2),(o[0]-42,o[1]+10)],.6)
    b.fill([(-142,-34,1),(-100,-52),(-52,-44,1),(-34,-22),(-32,4),(-26,30),(-36,56),(-44,88,1),(-108,84,1)],GL,sh=[([(-140,50,1),(-80,36,1),(-20,30,1),(-20,100,1),(-120,100,1)],GLS)]);b.line([(-46,-30),(-36,-10),(-44,10)],.7,c='#05060b');b.line([(-40,30),(-34,50),(-46,72)],.7,c='#05060b');b.fill([(-116,-24,1),(-62,-26,1),(-52,34,1),(-102,40,1)],ME,.9,sh=[([(-110,12,1),(-50,6,1),(-46,50,1),(-110,50,1)],MES),([(-112,-20,1),(-98,-21,1),(-92,8,1),(-106,10,1)],MEH)]);[b.oval(x,y,2.6,2.6,'#3a3f52') for x,y in((-108,-17),(-69,-18),(-60,27),(-97,32))]
def figur(k,x=960,y=1010,sx=1.,sy=1.,lw=1.,**q):
    """all of him, feet on (x,y), k times as tall as normal"""
    def z(b): schieb(b,x-548,y-996,k,sx,sy,548,996);ganz(b,q.get('kopf',{}),q.get('w',0.),q.get('glut',0.),q.get('griff',1),lw);b.pop()
    return blatt(z)
def boden_schatten(b,x,y,k): b.oval(x+20*k,y-6*k,250*k,20*k+2,'#2a2c2c')
# 3 ------------------------------------------------ and down he goes
SCHR=[(0,1.,1.,1.),(4,1.,.90,1.09),(6,1.,1.14,.84),(8,.62,.8,1.25),(10,.60,1.,1.),(12,.34,.8,1.25),(14,.33,1.,1.),(16,.16,.8,1.3),(18,.15,1.,1.),(20,.07,1.,1.)]
def s3(f):
    g=f//2*2;q=[z for z in SCHR if z[0]<=g][-1];_,k,sx,sy=q;im=ort('strasse').copy();im=auf(im,(blatt(lambda b:boden_schatten(b,960,1010,k),0)*.55).astype(np.uint8))
    for i,z in enumerate([z for z in SCHR if z[0]<g and z[0] in(0,8,12,16)][-3:][::-1]):
        if g-z[0]<12: im=auf(im,schatten(figur(z[1]*.88),('#d8f6ff','#58c8ff','#0e7fd0')[min(2,i)],(.75,.5,.3)[min(2,i)]*max(0,1-(g-z[0])/13.)))
    lw=1. if k>.5 else .7 if k>.2 else .34;im=auf(im,figur(k*.88,sx=sx,sy=sy,lw=lw,w=-130.,glut=1.,kopf=dict(m=0,boese=1.)))
    if g<4: im=licht(im,968,600,(.55,.22)[g//2],3+g,(.9,.7)[g//2])
    elif g<24: im=licht(im,960,600,0,1,max(0,.42-(g-4)*.024))
    if g>=20:
        b=Blatt(lw=2.);u=g-20;r=random.Random(3);[b.oval(960+math.cos(a)*(30+u*7),996-u*(1.5+r.random()*3)-10*math.sin(a)**2,max(1,7-u*.45),max(1,6-u*.4),'#dfe8dc') for a in np.linspace(0,6.28,9)[:-1]];im=auf(im,b.a)
    return im
# 4 ------------------------------------------------ the world's a lot of shoe down here
def sohle(b,y,k=1.):
    """somebody's walking home"""
    b.push(0,y);b.fill([(470,-150,1),(500,-420),(600,-640),(720,-900,1),(1290,-900,1),(1370,-640),(1450,-420),(1500,-150,1)],'#2f9a94',1.2,sh=[([(1180,-900,1),(1250,-500,1),(1330,-140,1),(1600,-140,1),(1600,-900,1)],'#1d6668')])
    b.fill([(760,-900,1),(1220,-900,1),(1190,-470,1),(1000,-430),(800,-470,1)],'#f1ede2',1.,sh=[([(1080,-900,1),(1090,-420,1),(1260,-420,1),(1260,-900,1)],'#b9b4a8')])
    for i in range(5): q=-860+i*92;b.fill([(730+i*8,q,1),(1250-i*8,q+34,1),(1246-i*8,q+72,1),(726+i*8,q+38,1)],'#ffffff' if i%2==0 else '#e9e4d6',1.)
    b.fill([(420,-150,1),(440,-280),(600,-410),(980,-470),(1370,-410),(1530,-280),(1552,-150,1)],'#f1ede2',1.2,sh=[([(1200,-480,1),(1290,-300,1),(1330,-140,1),(1600,-140,1),(1600,-480,1)],'#b9b4a8')]);b.line([(520,-290),(740,-380),(990,-404),(1240,-378),(1440,-290)],1.)
    b.fill([(392,-166,1),(980,-196),(1578,-166,1),(1590,-100,1),(380,-100,1)],'#ff7a1e',1.2,sh=[([(1240,-220,1),(1270,-90,1),(1620,-90,1),(1620,-220,1)],'#b24a12')])
    b.fill([(380,-104,1),(1590,-104,1),(1580,-40),(1420,44),(1000,86),(600,64),(410,-20)],'#3b3f4c',1.3,sh=[([(380,-40,1),(1000,20,1),(1560,-90,1),(1560,120,1),(380,120,1)],'#23262f')]);
    for i in range(9): x=480+i*112;b.fill([(x,-88+abs(i-4)*3,1),(x+30,-40,1),(x,10-abs(i-4)*8,1),(x+34,12-abs(i-4)*8,1),(x+66,-40,1),(x+34,-88+abs(i-4)*3,1)],'#565b6b',.8)
    b.pop()
def s4(f,ab=0):
    """ab: later on, when the shoe's nearly there"""
    g=f//2*2;im=auf(ort('boden'),blatt(orte.dinge));N0=dict(art='l',m=3,boese=0.,r=0.)
    K=spur([(0,{**N0,'r':5.,'blick':(0,2)}),(10,dict(art='v',x=550)),(12,{**N0,'art':'r','x':552,'r':-4.,'m':0}),(24,dict(art='v',x=550)),(26,{**N0,'m':0}),(34,{**N0,'m':1,'r':12.,'boese':-1.,'blick':(0,-6)})],g) if not ab else {**N0,'m':0,'r':7.,'boese':1.,'blick':(0,-5)}
    zu=spur([(0,0.),(24,0.),(34,1.,io)],g) if not ab else 1.;im=auf(im,(blatt(lambda b:b.oval(1010,992,210,20,'#3a382f'),0)*.7).astype(np.uint8));im=auf(im,figur(.64,x=960,y=990,lw=.66,kopf=K,w=-130. if not ab else 130.,glut=1.,griff=1 if ab else 0))
    if zu>0: im=(im.astype(np.float32)*(1-zu*np.array([.36,.34,.26],np.float32))).astype(np.uint8)
    if ab: y=spur([(0,120),(6,296,ein),(20,300)],g);im=auf(im,blatt(lambda b:sohle(b,y),4.));im=licht(im,966,610,(0,.12,.24,.5,.95,1.5,1.7)[min(6,g//2)],7+g,min(1.,.12+g*.11),HEISS)
    return im
def s4b(f):
    """his face when he sees it"""
    g=f//2*2;im=cv2.GaussianBlur(cv2.resize(ort('boden')[180:720,300:1260],(W,H),interpolation=cv2.INTER_CUBIC),(0,0),9);S=dict(art='l',x=606,y=530);K=spur([(0,{**S,'r':-3.,'m':3,'boese':0.}),(4,{**S,'r':13.,'m':1,'boese':-1.,'blick':(0,-7),'y':520}),(6,{**S,'r':11.,'m':1,'boese':-.9,'blick':(0,-6),'y':524}),(16,{**S,'r':6.,'m':0,'boese':.9,'blick':(0,-4)})],g);h=spur([(0,None),(16,(440,1010,-40.)),(18,(612,840,4.)),(20,(612,846,0.))],g)
    def z(b):
        b.push(350,20)
        if h is None: held(b,K,0,-130.,1.)
        else: held(b,K,-4,-130.,1.,None,'mitte');arm_griff(b,h[0],h[1],-4,h[2])
        b.pop()
    im=auf(im,blatt(z));t=spur([(0,-200.),(10,900.,io),(12,1300.)],g);k=np.clip((t-np.arange(H,dtype=np.float32))/70.,0,1)[:,None,None];return (im*(1-k*np.array([.36,.34,.26],np.float32))).astype(np.uint8)
def s2u(f): return s2(f,1)
def s4c(f): return s4(f,1)
li_=lambda u:u
# 5 ------------------------------------------------ and up
WACH=[(0,.12,.9,1.2),(2,.30,.8,1.35),(4,.52,1.1,.9),(6,.95,.82,1.3),(8,1.25,1.08,.92),(10,2.2,.86,1.2),(12,3.4,.95,1.1),(14,4.6,1.,1.)]
def s5(f):
    g=f//2*2;_,k,sx,sy=[z for z in WACH if z[0]<=g][-1];im=ort('strasse').copy();im=auf(im,(blatt(lambda b:boden_schatten(b,960,1010,k),0)*.6).astype(np.uint8))
    for i,z in enumerate([z for z in WACH if z[0]<g][-1:]): g<16 and (im:=auf(im,schatten(figur(z[1]*1.12,sx=z[2],sy=z[3]),('#fff0a0','#ffb01e')[i],(.6,.35)[i])))
    im=auf(im,figur(k,sx=sx,sy=sy,w=130.,glut=1.,kopf=dict(m=0,boese=1.)))
    if g<6: im=licht(im,960,860,(1.1,.6,.3)[g//2],5+g,(1.,.8,.6)[g//2],HEISS)
    elif g<20: im=licht(im,960,600,0,1,max(0,.5-(g-6)*.036),HEISS)
    if g>=14:
        u=g-14;b=Blatt(lw=3.2,ink=INK);r=random.Random(8);Q=[]
        for i in range(34):
            m=(300,1560)[i%2];a=r.uniform(-1,1);v=r.uniform(.5,1.);Q.append((m+a*(260+u*26*v),1012-r.uniform(0,1)*u*7*v+u*u*.10,max(0,(64-u*2.6)*r.uniform(.5,1.1))))
        for x,y,q in Q: q>3 and b.oval(x,y,q+4,q*.82+4,INK)
        for x,y,q in Q: q>3 and b.oval(x,y,q,q*.82,'#8f8a78')
        for x,y,q in Q: q>3 and b.oval(x-q*.12,y-q*.16,q*.82,q*.62,'#d3cdb8')
        im=auf(im,b.a)
    return im
# 6 ------------------------------------------------ hello up there
def vogel(b,x,y,s,k): h=(-18,2,14)[k%3]*s;b.line([(x-34*s,y+h),(x-12*s,y-6*s),(x,y+4*s),(x+12*s,y-6*s),(x+34*s,y+h)],1.8,'#1c2430',ends=(.2,.2))
def s6(f):
    g=f//2*2;R=dict(art='r',x=612,y=508,r=-3.,m=0);L=dict(art='l',x=606,y=524,r=6.,m=0,boese=.5,blick=(0,5));K=spur([(0,{**R,'boese':0} if 0 else R),(34,dict(art='v',x=606,y=524)),(36,L),(52,{**L,'m':3,'boese':1.}),(56,{**L,'m':3,'boese':1.,'blick':(0,0),'r':3.})],g);y=spur([(0,760),(8,-46,aus),(12,18,io),(16,0,io)],g);im=ort('himmel').copy()
    a=blatt(lambda b:(schieb(b,350,y+24,1.03,1,1,612,700),held(b,K,spur([(0,0),(34,0),(38,-10,aus)],g),130.,1.,26.),b.pop()),3.4);im=auf(im,a)
    # air between us and his belt
    k=np.clip((np.arange(H,dtype=np.float32)-520)/560.,0,1)[:,None,None]*.42;im=(im*(1-k)+cv('#cfe6d4')*k).astype(np.uint8);im=auf(im,orte.wolken(-g*1.6));im=auf(im,ort('daecher'));b=Blatt(lw=3.)
    for i in range(7): u=((g*5.2+i*37)%700);vogel(b,430+u*1.7+i*22,590-u*.34+(i*53)%90,.62+.2*(i%3),g//4+i)
    im=auf(im,b.a);return licht(im,960,700,(.9,.4,0,0)[min(3,g//2)],9+g,(1.,.7,.4,.2)[g//2],HEISS) if g<8 else im
# 7 ------------------------------------------------ the name
BU=dict(L=[(0,0),(34,0),(34,106),(88,106),(88,140),(0,140)],E=[(0,0),(88,0),(88,32),(34,32),(34,54),(78,54),(78,84),(34,84),(34,108),(88,108),(88,140),(0,140)],N=[(0,0),(32,0),(66,72),(66,0),(98,0),(98,140),(66,140),(32,68),(32,140),(0,140)],T=[(0,0),(96,0),(96,34),(65,34),(65,140),(31,140),(31,34),(0,34)],H=[(0,0),(34,0),(34,52),(62,52),(62,0),(96,0),(96,140),(62,140),(62,86),(34,86),(34,140),(0,140)],K=[(0,0),(34,0),(34,50),(62,0),(102,0),(64,66),(106,140),(64,140),(34,88),(34,140),(0,140)],I=[(0,0),(34,0),(34,140),(0,140)],D=[(0,0),(56,0),(92,30),(92,110),(56,140),(0,140)])
BR_=dict(L=88,E=88,N=98,O=128,T=96,H=96,K=106,I=34,D=92)
def zeichen(b,z,x,y,h,c,c2,tief=.10,weiss=9):
    """a letter standing on y: a dark block behind it, a white edge, two colours"""
    k=h/140.;P=[(x+p[0]*k,y-h+p[1]*k,1) for p in BU[z]];t=h*tief;V_=[(px+t*q,py+t*q) for q in np.linspace(0,1,7) for px,py,_ in P]
    for q in np.linspace(1,0,max(8,int(t/2.2))): b.fill([(px+t*q,py+t*q,1) for px,py,_ in P],'#141829',line=(weiss*2+8)/b.lw,ink='#141829')
    b.fill(P,'#fffaf0',line=weiss*2/b.lw,ink='#fffaf0');b.fill(P,c,line=0,sh=[([(x-20,y-h*.42,1),(x+h*2,y-h*.56,1),(x+h*2,y+20,1),(x-20,y+20,1)],c2)])
    if z=='D': b.fill([(x+p[0]*k,y-h+p[1]*k,1) for p in[(34,34),(48,34),(60,46),(60,94),(48,106),(34,106)]],'#141829',line=weiss*1.2/b.lw,ink='#fffaf0')
HOE=(150,196,250,316,372,470)
def s7(f):
    g=f//2*2;b=Blatt(lw=3.3,ink=INK);b.fill([(-20,-20,1),(1940,-20,1),(1940,1100,1),(-20,1100,1)],'#ff9a24',line=0)
    for i in range(18): a=math.radians(i*20+g*.55);b.fill([(1010,600,1),(1010+math.cos(a)*1700,600+math.sin(a)*1700,1),(1010+math.cos(a+.175)*1700,600+math.sin(a+.175)*1700,1)],'#ffb640',line=0)
    for i in range(12): b.oval(1010,600,330-i*8,330-i*8,'#ffc35a') if i==0 else None
    x=268;bump=1.05 if 34<=g<36 else .985 if 36<=g<38 else 1.;b.push(0,0,bump,0,1010,600);w=spur([(0,-130.),(14,-130.),(34,136.,io),(36,130.)],g)
    for i,z in enumerate('LENNON'):
        h=HOE[i];br=(BR_[z] if z!='O' else 134)*h/140.;t=g-2-i*3
        if t>=0:
            s=.35 if t<1 else 1.16 if t<3 else .95 if t<5 else 1.;u=i/5.;c=farbe(u) if i!=2 else '#c9ecff';c2={0:'#1a86cc',1:'#5cb2e0',2:'#f0d48c',3:'#e8951c',5:'#c8300a'}.get(i,'#c8300a');cc={0:'#38b6ff',1:'#8fdcff',2:'#fff0c0',3:'#ffc23a',5:'#ff5a1c'}.get(i,'#ff5a1c')
            b.push(0,0,s,0,x+br/2,690)
            if z!='O': zeichen(b,z,x,690,h,cc,c2)
            else: R=h*.5;[b.oval(x+br/2+18*q,690-R+18*q,R+24,R+24,'#141829') for q in np.linspace(1,0,12)];b.oval(x+br/2,690-R,R+12,R+12,'#fffaf0');knopf(b,x+br/2,690-R,R/112.,w)
            b.pop()
        x+=br+26
    b.pop()
    if g>=40:
        s=1.5 if g<42 else .94 if g<44 else 1.;b.push(0,0,s,-3.,1240,820);x=880
        for z in 'THE KID':
            if z==' ': x+=56;continue
            zeichen(b,z,x,892,132,'#ffffff','#dfe3ee',.09,7);x+=BR_[z]*132/140.+18
        b.pop()
    if g>=22: k=.0 if g<22 else 1.;y=spur([(22,300),(26,560,ein),(28,528,aus),(30,536)],g);b.push(334-548*.27,y-996*.27,.27,0,0,0);ganz(b,dict(m=0 if g>=44 else 3,boese=.4),-130.+0,1.,0 if g>=44 else 1,.5);b.pop()
    im=b.a[...,:3].copy();return licht(im,1010,600,(1.4,.6)[g//2],4+g,.0,HEISS) if g<4 else im
def knopf(b,x,y,k,w):
    """the O: his knob without the plate"""
    b.push(x,y,k);K=lambda q,n=28:[(math.cos(t)*q,math.sin(t)*q) for t in np.linspace(0,6.283,n+1)[:-1]];b.fill(K(112),'#14161f',line=0);u=(w+130)/260.
    for i in range(14): t=i/13.;a=math.radians(-130+260*t-90);wd=.095;b.fill([(math.cos(a+q)*r,math.sin(a+q)*r,1) for q,r in((-wd,86),(wd,86),(wd,106),(-wd,106))],farbe(t) if t<=u+.02 else '#3a4054',line=0)
    b.fill(K(74),'#2b2f3d',.9);b.clip(K(73));b.fill([(-80,20,1),(10,36,1),(80,-30,1),(90,90,1),(-90,90,1)],'#1b1e29',line=0);b.end();b.push(0,0,1.,w);b.fill([(-21,-68,1),(21,-68,1),(25,0,1),(21,68,1),(-21,68,1),(-25,0,1)],'#4b5268',.9);b.fill([(-21,-68,1),(-8,-68,1),(-10,68,1),(-21,68,1),(-25,0,1)],'#6c7590',line=0);b.fill([(-6,-64,1),(6,-64,1),(6,-22,1),(-6,-22,1)],farbe(u),.5);b.pop();b.pop()
SZ=[(s1,74),(s2,58),(s3,34),(s4,40),(s4b,30),(s2u,32),(s4c,16),(s5,30),(s6,70),(s7,86)];N=sum(n for _,n in SZ)
ST={132:(8,8),244+12:(14,14),268+14:(10,8),342+40-0:(12,8)}
_l={}
def frame(t):
    T=t
    for i,(fn,n) in enumerate(SZ):
        if t<n:
            if _l.get('k')!=(i,t//2): _l['k'],_l['im']=(i,t//2),weich(fn(t))
            im=_l['im'];break
        t-=n
    sh=None
    q={('s2',8):7,('s2',20):7,('s2',32):7,('s2',44):12,('s5',14):22,('s6',8):12,('s7',34):8,('s7',40):16,('s2u',4):7,('s2u',11):7,('s2u',18):7,('s2u',25):12,('s4c',6):9}
    for (nm,t0),a in q.items():
        if fn.__name__==nm and 0<=t-t0<8: a=a*(1-(t-t0)/8.)**1.5;sh=((-1)**t*a*.6,(1 if t%2 else -1)*a)
    if sh: im=cv2.warpAffine(im,np.float32([[1.03,0,-29+sh[0]],[0,1.03,-16+sh[1]]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return im
if __name__=='__main__':
    if sys.argv[1]=='all': n=N;ps=[subprocess.Popen([sys.executable,__file__,'teil',str(i*n//2),str((i+1)*n//2),OUT+f'len_{i}.mp4']) for i in range(2)];[p.wait() for p in ps];open(OUT+'len.txt','w').write("file 'len_0.mp4'\nfile 'len_1.mp4'\n");subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'len.txt','-c','copy',OUT+'lennon.mp4'])
    elif sys.argv[1]=='teil': p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE);[p.stdin.write(np.ascontiguousarray(frame(t)).tobytes()) for t in range(int(sys.argv[2]),int(sys.argv[3]))];p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);L=[]
        for q in sys.argv[2:]: n_,t=q.split(':');x=np.ascontiguousarray(cv2.resize(globals()[n_](int(t)),(w,w*9//16),interpolation=cv2.INTER_AREA));cv2.putText(x,q,(8,20),0,.6,(255,40,40),2,16);L.append(x)
        q=1920//w
        while len(L)%q: L.append(L[0]*0)
        cv2.imwrite('/tmp/va.jpg',np.vstack([np.hstack(L[i:i+q]) for i in range(0,len(L),q)])[...,::-1],[1,92])
