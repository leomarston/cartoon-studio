"""demo.py: Lennon the Kid, "Cold Feet". One minute. python3 demo.py 480 a1:30 a4:12 ... -> /tmp/da.jpg ; all -> /home/claude/test/demo/bild.mp4"""
from vorspann import *
import vorspann as VO,buehne as BU,json
from buehne import *
from icebox import *
TD='/home/claude/test/demo/';ST=json.load(open(TD+'stimmen.json'));_b={}
def nah_bg(n,x0,y0,w,unscharf=0.):
    """the same place, but closer"""
    k=(n,x0,y0,w)
    if k not in _b: h=w*9/16.;_b[k]=cv2.GaussianBlur(cv2.warpAffine(bg(n),np.float32([[W/w,0,-x0*W/w],[0,W/w,-y0*W/w]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),(0,0),max(unscharf,.4))
    return _b[k]
def bg(n):
    if n in('laeden','laeden_eis') and n not in _b: import laeden;_b[n]=getattr(laeden,n)()
    if n not in _b: _b[n]=getattr(BU,n)() if hasattr(BU,n) else ort(n)
    return _b[n]
def sprich(z,f,ab,ruhe=5):
    """which mouth, if line z starts at picture ab"""
    i=(f-ab)//2;M=ST[z]['mund'];return M[i] if 0<=i<len(M) and M[i] else (ruhe if not 0<=i<len(M) else 5)
def maul_i(z,f,ab): i=(f-ab)//2;M=ST[z]['mund'];return (0.,.42,.95,0,.62)[M[i]] if 0<=i<len(M) else 0.
def nick(z,f,ab,k=1.):
    """the head goes along with what he says: down on the loud ones, a drawing or two, then back"""
    i=(f-ab)//2;M=ST[z]['mund'];q=0
    for j in range(max(0,i-2),min(len(M),i+1)):
        if j>=0 and M[j]==2 and (j==0 or M[j-1]!=2): q=max(q,(1.,.6,.25)[i-j])
    return q*k
L_K=lambda **k:{**dict(art='l',x=606,y=520,r=1.,m=5,boese=.4),**k};R_K=lambda **k:{**dict(art='r',x=612,y=508,r=2.,m=5),**k}
def blitz(im,u,c=(255,255,255)): return (im*(1-u)+np.array(c,np.float32)*u).astype(np.uint8)
def ton(im,c,u): return (im.astype(np.float32)*(1-u*(1-np.array(cv(c))/255.))).astype(np.uint8)
def strahl(b,g,x,y,X,Y,w0,w1,seed=0):
    """cold, coming out of him, new on every drawing"""
    r=random.Random(g+seed);d=np.array([X-x,Y-y],float);L=np.hypot(*d);d/=L;n=np.array([-d[1],d[0]]);p=lambda t,o:tuple(np.array([x,y])+d*t*L+n*o)
    for c,k,a in(('#8fdcf8',1.,150),('#d6f6ff',.68,190),('#ffffff',.34,235)):
        A=[(*p(t,-(w0+(w1-w0)*t)*k*r.uniform(.86,1.14)),1) for t in np.linspace(0,1,9)];B=[(*p(t,(w0+(w1-w0)*t)*k*r.uniform(.86,1.14)),1) for t in np.linspace(1,0,9)];b.fill(A+B,c,line=0,a=a)
    for i in range(26): t=r.random();q=p(t,r.uniform(-1,1)*(w0+(w1-w0)*t)*1.2);s=r.uniform(3,11);b.fill([(q[0]-s,q[1],1),(q[0],q[1]-s,1),(q[0]+s,q[1],1),(q[0],q[1]+s,1)],'#ffffff',line=0)
def splitter(b,x,y,g,n=14,v=20.,seed=3,c=IC,cs=ICS,s=16):
    r=random.Random(seed)
    for i in range(n):
        a=r.uniform(3.3,6.1);q=r.uniform(.4,1.)*v;X=x+math.cos(a)*q*g;Y=y+math.sin(a)*q*g+.55*g*g;k=s*r.uniform(.5,1.2);w=g*r.uniform(-.3,.3)+i;b.fill([(X+math.cos(w+o)*k*l,Y+math.sin(w+o)*k*l,1) for o,l in((0,1.),(1.9,.7),(3.4,1.1),(4.7,.6))],c,.8,sh=[([(X,Y-40,1),(X+40,Y-40,1),(X+40,Y+40,1),(X,Y+40,1)],cs)])
def staub(b,x,y,u,n=16,w=300,seed=2,c=('#e4f2f8','#a9c8d8')):
    r=random.Random(seed);Q=[(x+r.uniform(-1,1)*(w*.4+u*24*r.uniform(.5,1.)),y-r.random()*u*7+u*u*.12,max(0,(46-u*2.2)*r.uniform(.5,1.2))) for _ in range(n)]
    for a,d,q in Q: q>3 and b.oval(a,d,q+3.6,q*.8+3.6,INK)
    for a,d,q in Q: q>3 and b.oval(a,d,q,q*.8,c[1])
    for a,d,q in Q: q>3 and b.oval(a-q*.12,d-q*.16,q*.8,q*.6,c[0])
def ibox(x,y,k=1.,sx=1.,sy=1.,lw=3.3,dreh=0.,vor=None,**q):
    def z(b):
        b.push(x-540,y-1000,k,dreh,540,1000 if not dreh else 560,sx,sy)
        if vor: vor(b)
        ice(b,**q);b.pop()
    return blatt(z,lw)
ZU=(((214,520),(196,680),10.),((800,540),(806,700),-8.));AUF_=(((180,430),(96,560),40.,1),((860,410),(944,520),-40.,1))
# ------------------------------------------------ 1: he comes, and the street goes white
def a1(f):
    g=f//2*2;x=spur([(0,2160),(6,1900,aus),(14,1900),(20,1560,aus),(26,1560),(32,1330,aus)],g);fr=np.clip((g-36)/30.,0,1);hop=spur([(0,0),(3,-60),(6,0,ein),(14,0),(17,-54),(20,0,ein),(26,0),(29,-46),(32,0,ein)],g);im=bg('strasse');E=bg('strasse_eis')
    if fr>0: X=np.arange(W,dtype=np.float32)[None,:];e=1500-1900*io(fr);k=np.clip((X-e+60*np.sin(np.arange(H)[:,None]*.021)+26*np.sin(np.arange(H)[:,None]*.09+g))/90.,0,1)[...,None];im=(im*(1-k)+E*k).astype(np.uint8)
    if fr<=.45: im=auf(im,blatt(lambda b:auto(b)))
    else: im=auf(im,blatt(lambda b:auto_eis(b,300,960,1.)))
    of=spur([(0,0.),(32,0.),(36,1.,aus),(70,1.),(76,0.,ein)],g);mz=maul_i('I1',g,60);A=ZU if of<.3 else AUF_
    im=auf(im,(blatt(lambda b:b.oval(x+30,966,330,30,'#22303c'),0)*.5).astype(np.uint8))
    if 38<=g<68: im=auf(im,blatt(lambda b:strahl(b,g,x-60,600,-160,760,70,330),0))
    im=auf(im,ibox(x,970+hop,.92,sy=1.+(.05 if g in(6,20,32) else 0)*-1,maul=mz if g>=60 else (.7 if 36<=g<70 else 0),tuer=of,arme=A,kopf=-3*nick('I1',g,60)+(4 if g>=92 else 0),blick=(-3,2) if g>=60 else (0,0)))
    if g in(20,21,22,24,26) or 32<=g<44: u=g-20 if g<30 else g-32;im=auf(im,blatt(lambda b:staub(b,x-40,975,u,14,300,g//20)))
    return im
def auto(b): b.push(300,960,1.);b.fill([(-250,-60,1),(-244,-110),(-150,-128),(-90,-196),(70,-200),(130,-130),(232,-112),(250,-60,1),(244,-26,1),(-244,-26,1)],'#c9a03a',1.,sh=[([(-260,-74,1),(260,-74,1),(260,0,1),(-260,0,1)],'#8f6c20')]);b.fill([(-78,-184,1),(-14,-186,1),(-14,-132,1),(-128,-130,1)],'#1c3150',.9);b.fill([(4,-186,1),(62,-184,1),(106,-134,1),(4,-132,1)],'#1c3150',.9);[(b.oval(q,-26,44,44,'#1a2436',1.),b.oval(q,-26,20,20,'#c3c8d2',.8)) for q in(-150,150)];b.pop()
# ------------------------------------------------ 2: somebody's having lunch
def arm_wurst(b,x,y,r=-34.,biss=0,wu=1):
    P=[(352,602,1),(262,676),(190,810),(142,926,1),(160,980,1),(256,992),(x-46,y+96,1),(x-108,y+34,1),(258,884),(240,872,1),(330,770),(400,704,1)];b.fill(P,JA,sh=[([(130,950,1),(256,940,1),(x-70,y+66,1),(x-20,y+120,1),(256,1040,1),(130,1000,1)],JAS),([(240,872,1),(320,740,1),(390,690,1),(420,760,1),(330,850,1)],JAS)]);b.clip(P);b.fill([(170,700,1),(236,650,1),(372,776,1),(306,838,1)],WE,sh=[([(300,700,1),(270,800,1),(320,850,1),(400,770,1)],WES)]);b.end();b.fill(P,JA,line=1.,a=0);b.line([(240,872),(206,882),(180,878)],1.,ends=(.9,.25))
    wu and wurst(b,x+30,y-26,r-52,1.5)
    b.push(x,y,.94,r);hand(b);b.pop()
def a2(f):
    g=f//2*2;im=nah_bg('laeden_eis',420,60,1500,2.2).copy();kau=g<14;m=(5,1,5,3)[g//2%4] if kau else sprich('L1',g,16,3);K=R_K(m=m,r=2.+4*nick('L1',g,16),zu=1 if g in(4,) or g in(44,46) else 0,hoch=6 if 16<=g<26 else 0);hx,hy=spur([(0,(520,560)),(6,(520,560)),(14,(400,770),io),(62,(400,774))],g)
    def z(b):
        b.push(1180,30,1.12);wagen(b,300,1010,1.16,0.,1);mann(b,300,800,.80,0,0,0);wagen(b,300,1010,1.16,0.,2);b.pop()
        b.push(60,30,1.02);held(b,K,spur([(0,-6),(16,-6),(22,10,aus),(60,12)],g),0.,0.,None,'mitte');arm_wurst(b,hx,hy);b.pop()
    im=auf(im,blatt(z,3.4));b=Blatt(lw=0);r=random.Random(3);[b.oval((r.uniform(0,1960)-g*r.uniform(2,6))%1960,(r.uniform(0,1100)+g*r.uniform(3,8))%1100,r.uniform(3,8),r.uniform(3,8),'#ffffff') for _ in range(40)];return auf(im,b.a)
# ------------------------------------------------ 3: excuse me?
def nah(b,k,x,y,**q): b.push(x-480,y-240,k,0,480,240);ice(b,**q);b.pop()
def a3(f):
    g=f//2*2;im=cv2.GaussianBlur(cv2.resize(bg('strasse_eis')[200:740,860:1820],(W,H),interpolation=cv2.INTER_CUBIC),(0,0),4);m=maul_i('I2',g,12);sx=spur([(0,-1.),(4,-1.),(6,-.35),(8,1.)],g);ko=spur([(0,0.),(8,5.),(12,-3.,aus)],g)
    def z(b): b.push(300,60,1.,0,660,540,sx,1.);nah(b,2.15,640,420,maul=m,kopf=ko,blick=(-6 if g>=10 else 0,6 if g>=10 else 0));b.pop()
    return auf(im,blatt(z,3.8))
# ------------------------------------------------ 4: the name, and a mistake
def a4(f):
    g=f//2*2;im=nah_bg('laeden_eis',120,40,1640,1.8).copy();m=sprich('L2',g,6,0 if g>66 else 3);n=nick('L2',g,6);K=spur([(0,R_K(r=0.)),(24,dict(art='v',x=606,y=524)),(26,L_K())],g);K={**K,'m':m,'r':K.get('r',0.)+(4*n if g<24 else -5*n),'y':K['y']+8*n}
    if K['art']=='l': K['boese']=.4 if g<44 else 1.
    dx=spur([(0,-10),(24,-10),(28,14,aus),(44,14),(50,-8,aus)],g);h=spur([(0,None),(38,(430,1030,-46.)),(40,(560,900,-18.)),(42,(612,838,4.)),(44,(608,846,0.)),(66,(608,846,14.))],g)
    def z(b):
        b.push(350,26)
        held(b,K,dx,0.,1.,None,'mitte')
        if h: arm_griff(b,h[0],h[1],dx,h[2])
        elif g<24: arm_wurst(b,420,792+4*n)
        elif g<38: q=spur([(24,(330,610,-80.)),(26,(262,560,-96.)),(30,(270,580,-92.)),(34,(330,760,-64.),io),(37,(400,930,-40.),io)],g);arm_wurst(b,q[0],q[1],q[2],wu=0)
        b.pop()
        if 24<=g<44: u=g-24;wurst(b,640-u*26,700-u*44+u*u*2.3,-60-u*34,1.05)
    return auf(im,blatt(z))
# ------------------------------------------------ 5: click, click ... crack
def a5(f):
    g=f//2*2;w=spur([(0,0.),(4,0.),(6,30.,aus),(12,30.),(14,62.,aus),(24,62.),(30,62.),(40,-134.,ein),(42,-126.),(44,-130.)],g);c=farbe((w+130)/260.);z0=1. if g<18 else 0.
    def z(b):
        b.fill([(-20,-20,1),(1940,-20,1),(1940,1100,1),(-20,1100,1)],TE,line=0);[b.fill([(q,-20,1),(q+180,-20,1),(q+180,200,1),(q,200,1)],'#4a5068') for q in(520,1220)]
        b.fill([(-20,-20,1),(330,-20,1),(250,300),(170,700),(150,1100,1),(-20,1100,1)],JA,sh=[([(270,-20,1),(190,300,1),(110,700,1),(90,1100,1),(400,1100,1),(400,-20,1)],JAS)]);b.fill([(1940,-20,1),(1600,-20,1),(1690,300),(1760,700),(1780,1100,1),(1940,1100,1)],JA,sh=[([(1800,-20,1),(1860,500,1),(1850,1100,1),(1960,1100,1),(1960,-20,1)],JAS)])
        regler(b,960,540,372,w,1.,1);off=0 if g<20 else (g-20)**2*3.4
        if g<30: b.push(960-off*1.1,540+off*.8,3.9,w*.26 if g<20 else 16-(g-20)*4);b.fill([(-330,-10,1),(-150,-46,1),(-108,96,1),(-320,190,1)],JA,sh=[([(-340,90,1),(-200,60,1),(-120,30,1),(-90,120,1),(-340,220,1)],JAS)]);hand(b);b.pop()
        if g>=18:
            u=min(1.,(g-18)/8.);r=random.Random(5);P=[(960+math.cos(t)*430*u*q,540+math.sin(t)*400*u*q,1) for t,q in((t,r.uniform(.82,1.14)) for t in np.linspace(0,6.283,19)[:-1])];b.fill(P,'#a8e4fa',1.2,a=165);b.fill([P[i] for i in(9,10,11,12,13)]+[(960,420,1),(840,560,1)],'#ffffff',line=0,a=130);b.fill([P[i] for i in(0,1,2,3)]+[(1010,620,1)],'#3f9fd2',line=0,a=110);[b.line([(960,540),(P[i][0],P[i][1])],1.,c='#e6fbff',ends=(.2,1.)) for i in(1,4,7,11,14,16)]
    im=blatt(z,4.2)[...,:3].copy()
    if 16<=g<26: im=auf(im,blatt(lambda b:strahl(b,g,2050,120,900,560,210,300,4),0))
    if g>=30: im=ton(im,'#a8d4ff',.5)
    return blitz(im,(.85,.5,.2,0)[min(3,(g-16)//2)],(230,248,255)) if 16<=g<24 else im
# ------------------------------------------------ 6: the wrong way
def a6(f):
    g=f//2*2;q=[z for z in SCHR if z[0]<=max(0,g-6)][-1];_,k,sx,sy=q;im=bg('strasse_eis').copy();im=auf(im,(blatt(lambda b:boden_schatten(b,760,1010,k),0)*.5).astype(np.uint8));t=max(0,g-6)
    for i,z in enumerate([z for z in SCHR if z[0]<t and z[0] in(0,8,12,16)][-2:][::-1]):
        if t-z[0]<12: im=auf(im,schatten(figur(z[1]*.86,x=760),('#e6fbff','#8fdcf8')[i],(.7,.4)[i]*max(0,1-(t-z[0])/13.)))
    lw=1. if k>.5 else .7 if k>.2 else .34;im=auf(im,figur(k*.86,x=760,sx=sx,sy=sy,lw=lw,w=-130.,glut=1.,kopf=dict(m=(2,1)[g//2%2],boese=-.8,r=(-4,4)[g//4%2]),griff=1))
    if g<10: im=auf(im,ibox(1560,970,.92,tuer=1.,arme=AUF_,maul=.8))
    else: im=auf(im,ibox(1560,970,.92,tuer=spur([(10,1.),(16,0.,ein)],g),maul=.3 if g<16 else 0.,blick=(0,2)))
    if g<8: im=auf(im,blatt(lambda b:strahl(b,g,1480,600,700,620,60,170),0));im=blitz(im,(.55,.25,.1,0)[g//2],(230,248,255))
    return im
# ------------------------------------------------ 7: down here
def a7(f):
    g=f//2*2;im=eis(bg('boden'),.8);im=auf(im,blatt(orte.dinge));im=ton(im,'#cfe8ff',.4);m=sprich('L3',g,-32,5);b_=dict(m=m,boese=-.7);im=auf(im,(blatt(lambda b:b.oval(990,1000,190,18,'#2a3a48'),0)*.6).astype(np.uint8))
    P=dict(KNIE,na=((20,-150),(-70,-112),70.),kopf=8. if g<16 else 12.);zi=(3 if g//2%2 else -3) if g<14 else 0
    im=auf(im,blatt(lambda b:lennon2(b,P,960+zi,760,.76,1,0.,-130.,.72,dict(m=m,boese=-.6 if g>=16 else .8,r=-8. if g<16 else 12.))))
    b=Blatt(lw=2.2,ink=INK);b.fill([(890,650,1),(902,622,1),(936,616,1),(952,644,1),(938,680,1),(904,682,1)],'#a8e4fa',1.,a=190);im=auf(im,b.a)
    if g>=24: im=ton(im,'#7f9ab4',.6*min(1,(g-24)/8.))
    return im
# ------------------------------------------------ 8: where are you
def unten(b,fn,o=.52,u=1.4): b.c.save();neig(b,o,u);fn(b);b.c.restore()
def a8(f):
    g=f//2*2;im=bg('himmel').copy();im=eis(im,.75);b=Blatt(lw=0);[b.fill([(x-w,-10,1),(x,l,1),(x+w,-10,1)],'#dff4fc',line=0) for x,w,l in((80,30,220),(200,22,120),(1700,30,200),(1820,40,320),(1600,18,90))];im=auf(im,cv2.GaussianBlur(b.a,(0,0),3));m=maul_i('I3',g,8);ko=spur([(0,6.),(10,6.),(16,-6.,io),(36,-6.),(42,3.,io)],g)-3*nick('I3',g,8);fu,kn=(372,960),(396,850);A=(((200,470),(150,610),20.,1),((840,480),(900,620),-20.,1)) if 10<g<56 else ZU
    he=spur([(0,0),(56,0),(62,-26,aus)],g)
    def z(b):
        b.push(430+he,110,1.06,0,540,1000);unten(b,lambda b:ice(b,maul=m,kopf=ko,blick=(spur([(0,6),(14,-6),(38,3)],g),8),beine=((kn,fu),((610,846),(640,960))),arme=A));b.pop()
        if g>=58:
            k=(.34,.52,.82,1.3,2.1,3.2)[min(5,(g-58)//2)];b.push(760-960,(1010-(g-58)*26)-540,k,-8,960,540);b.fill([(560,250,1),(1360,250,1),(1470,360,1),(1470,760,1),(1360,860,1),(560,860,1),(450,760,1),(450,360,1)],CR,1.3,sh=[([(1200,240,1),(1230,870,1),(1480,870,1),(1480,240,1)],CRS)]);b.fill([(590,300,1),(1330,300,1),(1410,390,1),(1410,740,1),(1330,810,1),(590,810,1),(510,740,1),(510,390,1)],'#39435a',1.2,sh=[([(500,600,1),(1420,560,1),(1420,820,1),(500,820,1)],'#1f2638')]);[b.fill([(x,y-46,1),(x+50,y,1),(x,y+46,1),(x-50,y,1)],IC,1.,sh=[([(x,y-46,1),(x+50,y,1),(x,y+46,1)],ICS)]) for y in(430,560,690) for x in(640,800,960,1120,1280)];b.pop()
    return auf(im,blatt(z,3.6))
# ------------------------------------------------ 9: look out
def stiefel(b,y):
    """his boot from down here: a steel cliff"""
    b.push(0,y);b.fill([(500,-1100,1),(1500,-1100,1),(1560,-640,1),(1600,-120,1),(330,-120,1),(380,-420),(500,-640,1)],CR,1.3,sh=[([(1120,-1100,1),(1090,-600,1),(1010,-110,1),(1700,-110,1),(1700,-1100,1)],CRS),([(520,-1100,1),(640,-1100,1),(610,-660,1),(470,-300,1),(400,-300,1)],'#ffffff')]);b.fill([(300,-140,1),(1630,-140,1),(1620,0,1),(320,0,1)],'#4a5468',1.3,sh=[([(300,-60,1),(1640,-50,1),(1640,20,1),(300,20,1)],'#252c3c')]);[b.oval(x,-560,20,20,CRS,1.) for x in(620,860,1120,1380)];b.line([(400,-420),(900,-400),(1590,-430)],1.);[b.fill([(x,-140,1),(x+26,-70,1),(x+52,-140,1)],IC,.9) for x in range(360,1600,130)];b.pop()
def a9(f):
    g=f//2*2;im=ton(auf(eis(bg('boden'),.8),blatt(orte.dinge)),'#8fa8c0',.7);y=spur([(0,-500),(6,-300),(20,330,ein),(24,980,ein),(26,960),(28,972)],g);x=spur([(0,1000.),(4,1010.),(20,470.,lambda u:u),(22,400.,aus),(30,250.,aus)],g);P=KNIE if g<4 else (R1,R2,R3,R4)[g//2%4] if g<20 else SPRUNG if g<26 else dict(DRUECK,kopf=8.);hy=760 if g<20 else spur([(20,740),(24,690,aus),(28,850,ein),(30,850)],g)
    im=auf(im,(blatt(lambda b:b.oval(960,985,700*min(1,.4+g/24.),60,'#101a26'),0)*.6).astype(np.uint8));im=auf(im,blatt(lambda b:lennon2(b,P,x,hy,.70,1,0. if g<20 else -16. if g<26 else 0.,-130.,.72,dict(m=2 if g<26 else 1,boese=-.6 if g<26 else .3))));im=auf(im,blatt(lambda b:stiefel(b,y),4.))
    if g>=24: im=auf(im,blatt(lambda b:(splitter(b,960,980,g-22,22,34,5,s=26),staub(b,960,990,g-24,22,900,3))))
    return im
# ------------------------------------------------ 10: wait a minute
def a10(f):
    g=f//2*2;im=np.zeros((H,W,3),np.uint8);im[:]=cv('#9fb4c2').astype(np.uint8);im=auf(im,blatt(lambda b:(b.push(-900,900,1.5),stiefel(b,60),b.pop()),4.));im=cv2.GaussianBlur(im,(0,0),7);m=sprich('L4',g,6,4 if g<10 else 5 if g<20 else 3);n=nick('L4',g,6);K=spur([(0,L_K(boese=-1.,r=-9.,y=544,blick=(-6,5))),(12,L_K(boese=-1.,r=-8.,y=542,blick=(6,5))),(18,L_K(boese=-.5,r=-3.)),(34,L_K(boese=.3,r=2.)),(44,L_K(boese=-.7,r=12.,blick=(0,-6),y=516)),(58,L_K(boese=.8,r=3.))],g);K={**K,'m':m,'r':K['r']-4*n,'y':K['y']+7*n,'zu':1 if g in(10,12,56) else 0};br=spur([(0,16),(6,0,io)],g)
    def z(b): b.push(420,40+br,1.05);held(b,K,spur([(0,-8),(34,-8),(42,10,aus)],g),-130.,1.);b.fill([(500,770,1),(560,720,1),(660,716,1),(730,770,1),(740,880,1),(680,960,1),(560,966,1),(496,900,1)],'#a8e4fa',1.,a=130);b.line([(560,720),(600,820),(560,966)],.7,c='#e6fbff',ends=(1,1));b.line([(600,820),(740,880)],.7,c='#e6fbff',ends=(1,1));b.pop()
    im=auf(im,blatt(z));return ton(im,'#b8d0e8',.6)
# ------------------------------------------------ 11: up, and through the grille
def tuerwand(b):
    """the bottom of his door, seen from down there"""
    b.fill([(-20,-20,1),(1940,-20,1),(1940,1100,1),(-20,1100,1)],EM,line=0,sh=[([(1300,-20,1),(1180,1100,1),(1940,1100,1),(1940,-20,1)],ueber(EM,EMS,.55)),([(120,-20,1),(300,-20,1),(200,1100,1),(40,1100,1)],EMH)]);b.fill([(-20,960,1),(1940,930,1),(1940,1100,1),(-20,1100,1)],'#39435a',1.2);b.fill([(1480,-20,1),(1560,-20,1),(1530,500,1),(1500,700,1),(1470,400,1)],RO,line=0,a=150)
    for i,y in enumerate((200,470,740)): b.fill([(420,y,1),(1500,y-26,1),(1500,y+92,1),(420,y+118,1)],NO,1.3,sh=[([(410,y-10,1),(1510,y-36,1),(1510,y-4,1),(410,y+22,1)],'#05080f')]);b.fill([(420,y+118,1),(1500,y+92,1),(1506,y+116,1),(414,y+142,1)],EMH,1.)
    zapfen(b,440,452,1480,430,16,60,3)
def a11(f):
    g=f//2*2
    if g<22:
        im=ton(eis(bg('boden'),.8),'#a8c4dc',.5);x=spur([(0,1760.),(8,1330.,lambda u:u),(13,1160.,aus),(16,1150.),(21,1010.,lambda u:u),(22,1000.)],g);y=spur([(0,760),(7,760),(8,790),(9,790),(13,500,aus),(16,520),(22,-260,ein)],g);P=(R1,R2,R3,R4)[g//2%4] if g<8 else KNIE if g in(8,14) else SPRUNG
        def z(b): b.push(-300,980,1.);stiefel(b,0);b.pop();lennon2(b,P,x,y,.62,1,-10. if 10<=g<14 else 24. if g==14 else 6. if g>14 else 0.,-130.,.7,dict(m=0 if g>8 else 5,boese=.8))
        return auf(im,blatt(z,3.6))
    g-=22;y=spur([(0,1010),(6,640,aus),(8,660),(16,660),(22,560,io),(26,520,io)],g);P=SPRUNG if g<6 else HAENG if g<16 else dict(DRUECK,kopf=6.);r=0. if g<16 else 20. if g<22 else 60.
    def z(b):
        tuerwand(b)
        if g<26: lennon2(b,P,960+(4 if g in(8,10) else 0),y+40,.62,1,r,-130.,.7,dict(m=5 if g<16 else 0,boese=.8))
        if g>=18: b.clip([(400,170,1),(1520,140,1),(1520,460+0,1),(400,466,1)]) if 0 else None
        if g>=22: b.fill([(420,470,1),(1500,444,1),(1500,540,1),(420,566,1)],NO,line=0,a=min(255,int((g-20)*50)));zapfen(b,440,452,1480,430,16,60,3)
        if g>=26: q=(g-26)*12;schuh_=[(900-q*.2,520)];b.clip([(420,470,1),(1500,444,1),(1500,562,1),(420,588,1)]);b.push(0,0);schuh(b,920,540+q,70.);schuh(b,1000,536+q,64.);b.pop();b.end()
    return auf(np.zeros((H,W,3),np.uint8),blatt(z,3.6))
# ------------------------------------------------ 12: you're joking
def innen(b,w,x=1620,y=470,r=230): b.push(0,0);regler(b,x,y,r*.92,w,1.,1);b.pop()
def a12(f):
    g=f//2*2;im=bg('kuehlschrank').copy();m=sprich('L5',g,16,3);n=nick('L5',g,16);P=spur([(0,dict(STEH)),(2,R2),(4,R1),(6,R4),(8,R3),(10,STEH)],g);x=spur([(0,240.),(10,640.),(12,660.)],g);d=-1;K=dict(m=m,boese=-.7 if g<34 else .5,r=(8. if g>=12 else 0)-5*n)
    im=auf(im,blatt(lambda b:innen(b,-122.),4.));gl=blatt(lambda b:b.oval(1620,470,330,330,'#2aa8ff'),0);im=np.minimum(255,im.astype(np.uint16)+(cv2.GaussianBlur(cv2.resize(gl[...,:3],(W//4,H//4)),(0,0),40)[...,:]*0).sum()*0+cv2.resize(cv2.GaussianBlur(cv2.resize(gl[...,:3],(W//4,H//4)),(0,0),30),(W,H)).astype(np.uint16)//3).astype(np.uint8)
    P=P if g<34 else dict(STEH,fa=((-130,-190),(-250,-230),96.,0),kopf=6.)
    im=auf(im,(blatt(lambda b:b.oval(x+20,846,150,14,'#04101e'),0)*.6).astype(np.uint8));return auf(im,blatt(lambda b:lennon2(b,P,x,632,.66,d,0.,-130.,.72,K)))
# ------------------------------------------------ 13: push
def a13(f):
    g=f//2*2;w=spur([(0,-122.),(6,-122.),(12,-112.,aus),(16,-114.),(22,-100.,aus),(28,-103.),(34,-96.),(42,136.,ein),(44,124.),(46,130.)],g);u=np.clip((w+100)/230.,0,1);im=cv2.GaussianBlur(cv2.resize(bg('kuehlschrank')[90:900,900:1920],(W,int(W*810/1020)),interpolation=cv2.INTER_CUBIC)[200:200+H],(0,0),4);im=licht(im,1240,520,0,1,.75*u,HEISS) if u>0 else im;zi=(3 if g//2%2 else -3) if 6<=g<34 else 0;m=sprich('L6',g,4,0 if g>=36 else 5)
    a=math.radians(w+90);gx,gy=1240-math.cos(a)*300,500-math.sin(a)*300
    def z(b):
        regler(b,1240,500,400,w,1.,1);b.fill([(-20,960,1),(1940,960,1),(1940,1100,1),(-20,1100,1)],'#8fb0c4',1.2,sh=[([(-20,1010,1),(1940,1010,1),(1940,1100,1),(-20,1100,1)],'#4f7690')])
        if g<36: lennon2(b,dict(DRUECK,kopf=-6.),810+zi+(g>12)*10+(g>22)*16,680,.92,-1,0.,-130.,.86,dict(m=m,boese=1.2,zu=1 if m==5 else 0))
        else: lennon2(b,dict(SPRUNG,kopf=0.),690-(g-36)*7,640-abs(math.sin((g-36)*.30))*70,.92,-1,8.,-130.,.86,dict(m=0,boese=.2))
    im=auf(im,blatt(z,3.8))
    if u>0: gl=blatt(lambda b:b.oval(1240,500,420,420,farbe((w+130)/260.)),0);im=np.minimum(255,im.astype(np.uint16)+(cv2.resize(cv2.GaussianBlur(cv2.resize(gl[...,:3],(W//4,H//4)),(0,0),30),(W,H)).astype(np.float32)*.42*u).astype(np.uint16)).astype(np.uint8)
    return im
# ------------------------------------------------ 14: oh
def dampf(b,g,x,y,n=8,k=1.,seed=1):
    r=random.Random(seed)
    for i in range(n): u=((g*.045+i/n+r.random()*.1)%1.);X=x+r.uniform(-1,1)*60*k+math.sin(u*6+i)*26*k;Y=y-u*330*k;R=(16+u*84)*k*(1 if u<.75 else (1-u)/.25);[b.fill([(X+q*R+math.cos(t)*R*w_*(1+.08*math.sin(3*t+i)),Y+o*R+math.sin(t)*R*w_*.86) for t in np.linspace(0,6.283,13)[:-1]],c_,line=0,a=205) for q,o,w_,c_ in((0,0,1.,'#dcecf2'),(-.5,.2,.7,'#dcecf2'),(.55,.15,.62,'#cfe4ee'),(-.1,-.12,.78,'#f7fcfe'))]
def a14(f):
    g=f//2*2;wa=np.clip(g/40.,0,1);im=cv2.GaussianBlur(cv2.resize(bg('strasse_eis')[200:740,860:1820],(W,H),interpolation=cv2.INTER_CUBIC),(0,0),4);m=maul_i('I4',g,10);zi=(0 if g<24 else (2.5 if g//2%2 else -2.5)*min(1,(g-24)/14.));au='boese' if g<4 else 'traurig' if g<26 else 'gross'
    def z(b): b.push(300+zi,60);nah(b,2.15,640,420,maul=m,kopf=(6 if g>=26 else 3)-2*nick('I4',g,10),warm=wa,auge=au,schnee=1-.75*wa,tropf=1+g//6 if g>8 else 0,blick=(0,6 if g<26 else 0));g>14 and dampf(b,g,520,120,7,1.4,2);b.pop()
    return auf(im,blatt(z,3.8))
# ------------------------------------------------ 15: and open
def a15(f):
    g=f//2*2;im=bg('strasse_eis').copy();X=1180;bl=0. if g<4 else min(1.,(g-4)/10.);s=(1+.10*bl*(1 if g//2%2 else .35));of=0 if g<16 else 1.;im=auf(im,blatt(lambda b:auto_eis(b,300,960,1.)));A=(((190,360),(150,220),160.,1),((850,360),(890,230),190.,1))
    im=auf(im,ibox(X+(g<16 and (4 if g//2%2 else -4)),970,.92,sx=s if g<16 else 1.12 if g<18 else 1.,sy=2-s if g<16 else .9 if g<18 else 1.,warm=.9,auge='gross',schnee=.12,maul=.5+.4*(g//2%2),tuer=of,arme=A,tropf=1+g//4,kopf=(-5 if g//2%2 else 5) if g<16 else -8.))
    if g<16: im=auf(im,blatt(lambda b:(dampf(b,g,X-60,200,8,1.3,2),dampf(b,g,X+180,480,5,.9,4))))
    else:
        u=g-16;b=Blatt(lw=3.3,ink=INK);r=random.Random(4);w=min(1.,(u+4)/12.);F=lambda t,o:(X-40-t*(760+u*34),640+t*t*250+o*(120+t*170)*w);O_=[];U_=[]
        for i in range(12): t=i/11.;O_.append((*F(t,-1.-.34*(i%2)*r.uniform(.6,1.3)),1 if i%2 else 0));U_.append((*F(t,1.+.22*(i%2)*r.uniform(.5,1.2)),1 if i%2 else 0))
        P=[tuple(p) if p[2] else p[:2] for p in O_]+[(*F(1.10,-.5),1),F(1.03,-.2),(*F(1.17,.1),1),F(1.04,.3),(*F(1.12,.7),1)]+[tuple(p) if p[2] else p[:2] for p in U_[::-1]];M=[(*F(i/8.,.25+.12*(i%2)),1) for i in range(9)]
        b.fill(P,'#7ccff0',1.2,sh=[(M+[(*F(1.2,2.4),1),(*F(-.1,2.4),1)],'#3f9fd2'),([(*F(i/8.,-.62+.16*(i%2)),1) for i in range(9)]+[(*F(i/8.,-.28-.10*(i%2)),1) for i in range(8,-1,-1)],'#e6fbff')]);[(b.oval(*F(t,o),q+3,q*.9+3,INK),b.oval(*F(t,o),q,q*.9,'#f4fcff')) for t,o,q in((.98,-.5,34),(1.05,.0,44),(1.0,.6,40),(.8,1.0,34),(.62,1.05,26),(.9,-.95,26),(.45,1.1,20))];splitter(b,X-300-u*30,560,u+4,18,26,6,'#d6f6ff','#7ccff0',22);im=auf(im,b.a)
        if g<30: im=auf(im,blatt(lambda b:lennon2(b,FLIEG,X-330-u*46,470-u*18+u*u*.5,.20+u*.012,1,-10.-u*3,-130.,.5,dict(m=2,boese=-.5))))
        if u<6: im=licht(im,X-60,600,(.55,.3,.12)[u//2],3+g,(.8,.5,.25)[u//2],HEISS)
    return im
# ------------------------------------------------ 16: my turn
def linien(g,c0,c1,cx=960,cy=540,n=40):
    im=np.zeros((H,W,3),np.uint8);im[:]=cv(c0).astype(np.uint8);b=Blatt(lw=0);r=random.Random(g)
    for i in range(n): a=(i+r.random())/n*6.283;q=r.uniform(330,620);wd=r.uniform(.012,.04);b.fill([(cx+math.cos(a)*q,cy+math.sin(a)*q*.7,1),(cx+math.cos(a-wd)*1500,cy+math.sin(a-wd)*1500,1),(cx+math.cos(a+wd)*1500,cy+math.sin(a+wd)*1500,1)],c1,line=0)
    return auf(im,b.a)
def a16(f):
    g=f//2*2;im=linien(g,'#2f93a6','#7fd6da');m=sprich('L7',g,8,0);n=nick('L7',g,8);w=-130. if g<24 else spur([(24,-130.),(30,120.,ein)],g);h=spur([(0,(300,900,-60.)),(4,(470,900,-30.)),(8,(612,840,2.)),(24,(608,846,0.)),(30,(608,846,34.))],g);dr=spur([(0,-20.),(10,-6.,aus),(36,2.)],g)
    def z(b):
        b.push(380,30,1.06,dr,612,700);held(b,L_K(m=m,boese=1.1,r=6.-5*n,y=522+6*n),spur([(0,20),(24,-6)],g),w,1.,None,'mitte');arm_griff(b,h[0],h[1],0,h[2])
        if g<8: b.fill([(500,770,1),(560,720,1),(660,716,1),(730,770,1),(740,880,1),(680,960,1),(560,966,1),(496,900,1)],'#a8e4fa',1.,a=150)
        elif g<22: splitter(b,612,840,g-6,16,22,8,s=30)
        b.pop()
    im=auf(im,blatt(z));return licht(im,1010,880,(.2,.5,1.0,1.6)[min(3,(g-28)//2)],5+g,(.4,.7,1.,1.)[min(3,(g-28)//2)],HEISS) if g>=28 else im
# ------------------------------------------------ 17, 18: big
def a17(f): return s5(min(f,29))
def a18(f): return s6(min(f,69))
# ------------------------------------------------ 19: from up there
def klein(b,x,y,k,**q): b.push(x-540,y+k*380-1000,k,0,540,1000);b.c.save();neig(b,1.5,.62);ice(b,**q);b.c.restore();b.pop()
def a19(f):
    g=f//2*2;im=bg('von_oben').copy();m=maul_i('I5',g,6);s=Blatt(lw=0);s.fill([(-50,640),(300,560),(700,600),(1000,700),(1400,640),(1900,720),(1960,1100,1),(-60,1100,1)],'#26262c',line=0);im=auf(im,(cv2.GaussianBlur(s.a,(0,0),14)*.55).astype(np.uint8));im=auf(im,(blatt(lambda b:b.oval(1000,520,190,56,'#26262c'),0)*.5).astype(np.uint8));im=auf(im,(blatt(lambda b:(b.oval(970,530,230,70,'#9fd8f0'),b.oval(860,570,90,30,'#9fd8f0'),b.oval(1130,560,70,24,'#9fd8f0')),0)*.8).astype(np.uint8));A=(((230,560),(300,700),-20.),((780,560),(720,700),20.)) if g<34 else (((190,480),(130,360),150.,1),((860,480),(920,360),200.,1))
    im=auf(im,blatt(lambda b:klein(b,960,520,.50,maul=m,auge='traurig',warm=.55,schnee=.1,tropf=1+g//6,blick=(0,-5),kopf=8-3*nick('I5',g,6),arme=A),2.4));im=auf(im,blatt(lambda b:(b.oval(1310,300,86,76,'#e0483c',1.),[b.fill([(1310,300,1),(1310+math.cos(a)*86,300+math.sin(a)*76,1),(1310+math.cos(a+.52)*86,300+math.sin(a+.52)*76,1)],'#f3ecdc',.6) for a in np.arange(0,6.28,1.047)],b.oval(1310,300,8,7,CRB,.8)),2.4));return im
# ------------------------------------------------ 20, 21: chill
def finger(b,x,y,r,k,weg=0):
    """a hand the size of a bus, about to flick"""
    b.push(x,y,k,r);b.fill([(-420,-60,1),(-200,-90,1),(-190,130,1),(-420,150,1)],JA,1.2,sh=[([(-430,50,1),(-180,30,1),(-180,160,1),(-430,170,1)],JAS)]);b.fill([(-226,-104,1),(-170,-112,1),(-160,140,1),(-216,146,1)],WE,1.1,sh=[([(-230,40,1),(-150,30,1),(-150,150,1),(-230,160,1)],WES)])
    for i,(yy,l) in enumerate(((96,70),(62,96),(26,110))): b.fill([(-10,yy-20,1),(l-30,yy-26),(l,yy-6,1),(l-10,yy+24,1),(-20,yy+26,1)],SK if i else SKS,1.1,sh=[([(l-40,yy-30,1),(l+20,yy-20,1),(l,yy+40,1),(l-60,yy+30,1)],SKS)])
    if weg: b.fill([(-20,-70,1),(120,-96),(250,-92,1),(276,-70,1),(262,-44,1),(120,-40),(-10,-20,1)],SK,1.2,sh=[([(110,-60,1),(280,-66,1),(270,-30,1),(100,-24,1)],SKS)]);b.line([(120,-94),(130,-70)],.9);b.line([(262,-86),(250,-72)],.7)
    else: b.fill([(-20,-70,1),(60,-112),(130,-116,1),(160,-90,1),(140,-40,1),(96,10,1),(66,0,1),(92,-60,1),(50,-56),(-10,-20,1)],SK,1.2,sh=[([(110,-116,1),(120,-60,1),(80,20,1),(180,0,1),(180,-110,1)],SKS)]);b.line([(128,-112),(112,-92),(94,-62)],.9)
    b.fill([(-180,-100,1),(-90,-118),(-16,-84,1),(8,-30),(4,60),(-20,126,1),(-170,130,1)],GL,1.2,sh=[([(-190,60,1),(-60,40,1),(20,0,1),(20,140,1),(-190,150,1)],GLS)]);b.fill([(-130,-66,1),(-50,-72,1),(-36,30,1),(-116,38,1)],ME,1.,sh=[([(-130,6,1),(-40,-4,1),(-34,40,1),(-120,44,1)],MES),([(-126,-62,1),(-108,-63,1),(-98,-16,1),(-116,-12,1)],MEH)])
    b.fill([(-60,100,1),(0,60),(70,34 if not weg else 60,1),(96,44 if not weg else 84,1),(84,70 if not weg else 110,1),(20,110),(-50,140,1)],SK,1.2,sh=[([(-60,126,1),(20,96,1),(100,56,1),(100,120,1),(-50,160,1)],SKS)]);b.pop()
def a20(f):
    g=f//2*2;im=bg('himmel').copy();m=sprich('L8',g,6,3);n=nick('L8',g,6);K=L_K(r=9.-4*n,m=m,boese=.1 if g<22 else .7,blick=(0,6),y=524+6*n,zu=1 if g in(16,18) else 0);im=auf(im,blatt(lambda b:(schieb(b,360,60,1.42,1,1,612,500),held(b,K,spur([(0,-6),(20,-6),(26,8,aus)],g),130.,1.,None,'mitte'),b.pop()),3.8));k=np.clip((np.arange(H,dtype=np.float32)-620)/460.,0,1)[:,None,None]*.4;im=(im*(1-k)+cv('#cfe6d4')*k).astype(np.uint8);im=auf(im,orte.wolken(-g*1.6-60))
    if g>=34: y=spur([(34,1500),(40,820,aus),(42,850)],g);im=auf(im,blatt(lambda b:finger(b,560,y,-30,1.5),4.))
    return im
def a21(f):
    g=f//2*2;im=ton(bg('strasse_eis') if 0 else bg('strasse'),'#ffffff',0).copy();hit=6;x=spur([(0,240),(4,200),(6,470,ein),(8,560),(12,540)],g);u=max(0,g-hit)
    if g<20:
        im=auf(im,blatt(lambda b:auto(b)) if 0 else blatt(lambda b:b.oval(900,975,300,24,'#7fc4dc'),0));X,Y,R,k=(900,970,0.,.62) if u==0 else (900+u*82,1137-u*62,u*26.,.62*max(.2,1-u*.05))
        im=auf(im,ibox(X,Y,k,dreh=R,warm=.4,auge='traurig' if u==0 else 'gross',schnee=.1,maul=.0 if u==0 else .9,arme=AUF_ if u else (((230,560),(300,700),-20.),((780,560),(720,700),20.)),lw=3.));im=auf(im,blatt(lambda b:finger(b,x,700,0,2.1,1 if g>=hit else 0),4.4))
        if hit<=g<hit+4: im=licht(im,860,680,(.5,.2)[(g-hit)//2],3+g,(.5,.2)[(g-hit)//2],HEISS)
        return im
    u=g-20;im=auf(bg('himmel'),bg('daecher'));q=min(1.,u/12.);X,Y=300+q*1240,760-q*560+q*q*60;b=Blatt(lw=2.4,ink=INK)
    if u<12: b.fill([(X-10,Y-40*(1-q),1),(X+10,Y+40*(1-q),1),(X-520*(1-q)-60,Y+300*(1-q)+20,1)],'#ffffff',line=0,a=180);im=auf(im,b.a);k_=.26*(1-q*.8);return auf(im,ibox(X,Y+440,k_,dreh=30.+u*40.,lw=1.6,auge='gross',maul=.8,arme=AUF_,schnee=.1))
    funkeln_(b,1540,258,(70,130,90,40,14)[min(4,(u-12)//2)],(u-12)*5);return auf(im,b.a)
def funkeln_(b,x,y,r,a=0): b.fill([(x+math.cos(math.radians(i*45+a))*r*(1 if i%4==0 else .16 if i%2 else .55),y+math.sin(math.radians(i*45+a))*r*(1 if i%4==0 else .16 if i%2 else .55),1) for i in range(8)],'#fffdf0',line=0)
# ------------------------------------------------ 22, 23: there's still the matter of the hot dog
def a22(f):
    g=f//2*2;im=nah_bg('laeden',60,120,1420,2.4).copy();m=(0,.5,1.,0,.7)[ST['V1']['mund'][(g-4)//2]] if 0<=(g-4)//2<len(ST['V1']['mund']) else 0;n=nick('V1',g,4)
    def z(b): b.push(-180,-10,1.35);wagen(b,840,1090,1.25,0.,1);mann(b,840,760+10*n,1.0,1,m,1);wagen(b,840,1090,1.25,0.,2);b.pop()
    im=ton(im,'#8f98a8',.45);return ton(auf(im,blatt(z,3.8)),'#c8ccd8',.35)
def a23(f):
    g=f//2*2;im=bg('laeden').copy();SL=16;im=auf(im,(blatt(lambda b:b.oval(960,985,120+min(g,SL)*26,16+min(g,SL)*2.4,'#20242c'),0)*.55).astype(np.uint8));hut=spur([(0,0),(SL,0),(SL+4,-120,aus),(SL+12,0,ein)],g);wx=1420
    def z(b):
        mann(b,wx if g>=10 else 1060+max(0,g-4)*60,960-(abs(math.sin(g*.8))*20 if 4<g<10 else 0)-(16 if SL<=g<SL+4 else 0),.80,1 if g<SL or 44<=g<74 else 0,0 if g<SL-6 else (.8 if g<SL+6 else 0),0)
        if g<SL: wagen(b,960,990,.92)
        else: wagen(b,960,1000,.92,.80 if g>SL+2 else .9)
        y=spur([(0,-900),(SL-6,-300),(SL,800,ein),(SL+4,752,aus),(SL+8,800,ein),(60,800)],g);muenze(b,960,y,360,104,86)
    im=auf(im,blatt(z,3.8))
    if SL<=g<SL+22: im=auf(im,blatt(lambda b:(staub(b,960,1000,g-SL,26,760,4,('#d3cdb8','#8f8a78')),splitter(b,960,900,g-SL+2,14,30,7,'#e0483c','#8f2a2a',24))))
    k=(np.clip(1-abs(g-0)/1e9,0,1));return ton(im,'#c8ccd8',.3)
def a24(f): return s7(min(f,85))
SHOTS=[(a1,126),(a2,62),(a3,40),(a4,78),(a5,46),(a6,34),(a7,36),(a8,70),(a9,44),(a10,74),(a11,58),(a12,66),(a13,58),(a14,58),(a15,36),(a16,36),(a17,28),(a18,48),(a19,66),(a20,48),(a21,40),(a22,58),(a23,88),(a24,94)]
AB={};_t=0
for _f,_n in SHOTS: AB[_f.__name__]=_t;_t+=_n
N=_t
STOSS={('a1',6):12,('a1',20):13,('a1',32):15,('a5',16):16,('a5',40):8,('a7',22):8,('a9',24):24,('a13',42):12,('a15',16):18,('a17',14):22,('a18',8):12,('a21',6):18,('a23',16):24,('a24',34):8,('a24',40):16}
# what the camera does: shot: [(from, to, (zoom, x, y) before, after, how)]
KAM=dict(a1=[(56,126,(1.,960,540),(1.24,1330,470),io)],a2=[(0,62,(1.,900,540),(1.06,860,500),io)],a3=[(0,40,(1.,960,540),(1.09,960,480),io)],a4=[(40,78,(1.,960,540),(1.12,900,520),io)],a5=[(0,16,(1.,960,540),(1.05,960,540),io),(24,46,(1.05,960,540),(1.10,960,540),io)],
 a7=[(0,36,(1.12,1000,600),(1.02,960,560),io)],a8=[(0,26,(1.32,980,720),(1.32,960,410),io),(26,58,(1.32,960,410),(1.08,960,500),io)],a10=[(0,74,(1.,960,540),(1.08,980,520),io)],a12=[(0,16,(1.42,560,640),(1.42,640,640),io),(16,28,(1.42,640,640),(1.,960,540),io),(40,66,(1.,960,540),(1.05,1200,520),io)],a13=[(0,40,(1.,960,540),(1.10,1000,560),io),(40,44,(1.10,1000,560),(1.,960,540),aus)],
 a14=[(0,58,(1.,960,540),(1.16,980,470),io)],a16=[(8,30,(1.,960,540),(1.10,980,640),io)],a18=[(4,48,(1.10,960,470),(1.,960,540),io)],a19=[(0,66,(1.,960,540),(1.26,980,460),io)],a20=[(0,34,(1.,960,540),(1.05,980,500),io),(34,48,(1.05,980,500),(1.,960,540),io)],a22=[(0,58,(1.,960,540),(1.07,960,480),io)],a23=[(30,88,(1.,960,540),(1.20,1240,620),io)])
def kamera(nm,t):
    K=KAM.get(nm);z=(1.,960.,540.)
    if not K: return z
    if t<K[0][0]: return K[0][2]
    for a,e,p,q,w in K:
        if t>=a: u=w(min(1.,(t-a)/float(e-a)));z=tuple(p[i]+(q[i]-p[i])*u for i in range(3))
    return z
_l2={}
def frame(t):
    for fn,n in SHOTS:
        a=AB[fn.__name__]
        if a<=t<a+n:
            f=t-a
            if _l2.get('k')!=(a,f//2): _l2['k'],_l2['im']=(a,f//2),weich(fn(f))
            im=_l2['im'];sh=(0,0)
            for (nm,t0),q in STOSS.items():
                if nm==fn.__name__ and 0<=f-t0<9: q=q*(1-(f-t0)/9.)**1.5;sh=((-1)**f*q*.6,(1 if f%2 else -1)*q)
            z,cx,cy=kamera(fn.__name__,f)
            if z<=1.001 and sh==(0,0): return im
            if sh!=(0,0): z=max(z,1.03)
            cx=min(max(cx,W/2/z),W-W/2/z);cy=min(max(cy,H/2/z),H-H/2/z);return cv2.warpAffine(im,np.float32([[z,0,W/2-z*cx+sh[0]],[0,z,H/2-z*cy+sh[1]]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=N;ps=[subprocess.Popen([sys.executable,__file__,'teil',str(i*n//4),str((i+1)*n//4),TD+f'teil_{i}.mp4']) for i in range(2)];[p.wait() for p in ps];ps=[subprocess.Popen([sys.executable,__file__,'teil',str(i*n//4),str((i+1)*n//4),TD+f'teil_{i}.mp4']) for i in(2,3)];[p.wait() for p in ps];open(TD+'l.txt','w').write(''.join(f"file 'teil_{i}.mp4'\n" for i in range(4)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',TD+'l.txt','-c','copy',TD+'bild.mp4'])
    elif sys.argv[1]=='teil': p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE);[p.stdin.write(np.ascontiguousarray(frame(t)).tobytes()) for t in range(int(sys.argv[2]),int(sys.argv[3]))];p.stdin.close();p.wait()
    elif sys.argv[1]=='zeit': print(N,N/24.,AB)
    else:
        w=int(sys.argv[1]);L=[]
        for q in sys.argv[2:]: n_,t=q.split(':');x=np.ascontiguousarray(cv2.resize(frame(AB[n_]+int(t)),(w,w*9//16),interpolation=cv2.INTER_AREA));cv2.putText(x,q,(8,20),0,.6,(255,40,40),2,16);L.append(x)
        q=1920//w
        while len(L)%q: L.append(L[0]*0)
        cv2.imwrite('/tmp/da.jpg',np.vstack([np.hstack(L[i:i+q]) for i in range(0,len(L),q)])[...,::-1],[1,92])
