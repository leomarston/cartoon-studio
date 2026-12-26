"""peel.py: "Peel". python3 peel.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/peel.mp4
Everything here is a sticker. Somebody collects them. The boy's got five that work, till their corner comes up"""
from ort3 import *
from raum3 import quader
OUT='/home/claude/test/'
def ruckeln(t,*T,s=16.):
    v=[(math.exp(-(t-a)*.26),t-a) for a in T if t>=a]
    if not v: return (0.,0.)
    e,d=max(v);return (s*e*sin(d*2.5),s*e*cos(d*2.1)*.8)
def fi(c,S,t,rand=8.,deck=.34,**k): k={'wisch':.9,**k};kleb(c,lambda:S.draw(c,t,**{**k,'wisch':0. if M[0] else k['wisch']}),rand,al=deck)
def zack(c,x,y,r,a=0.,n=11,cl='#FFE14D',cd='#FF4F8B',s=1.):
    """where it hits. made of paper, like everything"""
    P=[(*polar((x,y),a+i*pi/n,r*(1. if i%2==0 else .56)*(1+.18*((i*7)%3-1))),0) for i in range(2*n)];Q=[(*polar((x,y),a+i*pi/n,r*.66*(1. if i%2==0 else .56)*(1+.18*((i*7)%3-1))),0) for i in range(2*n)];G=Kl(c,5.);kleb(c,lambda:G.group([(blob(P),cd)]),9.,(8,10),.25);G.fill(blob(Q),cl);G.fill(blob([(x+(p[0]-x)*.55,y+(p[1]-y)*.55,0) for p in Q]),'#FFFFFF')
def klatsch(c,x,y,d,r=90.,n=9,cl='#FFFFFF',w=10.):
    if 0<=d<7: G=Pic(c);[G.line([polar((x,y),a,r*(.5+.16*d)),polar((x,y),a,r*(.85+.28*d))],w*(1-d/7.)+1.5,cl,(.9,.3),sm=False) for a in [i*2*pi/n+.2 for i in range(n)]]
def striche(c,t,a=0.,n=12,cl='#FFFFFF',al=.5,v=170,seed=0):
    G=Pic(c);c.save();c.translate(960,540);c.rotate(math.degrees(a))
    for i in range(n): R=random.Random(i+seed);y=R.uniform(-560,560);x=(R.uniform(0,2600)-t*v*R.uniform(.8,1.3))%2800-1500;l=R.uniform(240,560);G.line([(x,y),(x+l,y)],R.uniform(4,10),cl,(.1,.8),al,sm=False)
    c.restore()
def staub(c,x,y,u,r=40.,seed=1):
    if not 0<u<1: return
    G=Kl(c,3.6);R=random.Random(seed);P=[(x+sg*r*(a+1.6*u),y-r*b*(.5+u)) for sg in(-1,1) for a,b in((.3,.25),(.9,.5),(1.5,.2))];G.group([(ell(p[0],p[1],r*(1-u)*R.uniform(.5,.85),r*(1-u)*R.uniform(.45,.75)),'#FFFFFF') for p in P],[(R4(x-6*r,y-r*.12,12*r,r),'#C9B0FF')])
def blatt(c,f,x,y,a=0.,w=0.,s=1.,rand=9.,al=.3):
    """f as a loose sticker. w: how far it has turned over, pi is its back"""
    k=cos(w);kk=(1 if k>=0 else -1)*max(.06,abs(k));c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*abs(kk),s)
    if k>=0: kleb(c,f,rand,al=al)
    else: nur(f,TK,rand+4.);nur(f,'#F1ECF8',rand)
    c.restore()
def riss(pc,p0,a,d):
    """where a corner is after the fold"""
    n=(cos(a),sin(a));s=(pc[0]-p0[0])*n[0]+(pc[1]-p0[1])*n[1]
    if s<=d: return pc
    return (pc[0]-2*(s-d)*n[0],pc[1]-2*(s-d)*n[1])
def flach(c,t,cl,cd,x=960,y=540,n=16,dr=.01): c.clear(col(cl));G=Pic(c);[G.fill(poly([(x,y),polar((x,y),k*2*pi/n+t*dr,1900),polar((x,y),k*2*pi/n+pi/n+t*dr,1900)]),cd) for k in range(n)];punkte(c,-20,560,1940,1100,mixc(cl,'#FFFFFF',.25),.7,34,1.,11.)
# ------------------------------------------------------------------ how he moves
LK=[((46.,-78.),(66.,-26.),-.35),((30.,-70.),(6.,-20.),0.),((-10.,-66.),(-58.,-28.),.75),((-28.,-76.),(-92.,-78.),1.7),((24.,-84.),(-28.,-72.),1.1),((58.,-106.),(40.,-58.),.3)]
def renn(ph,**k):
    def bein(u): u=(u%1.)*6;i=int(u);f=u-i;a,b=LK[i],LK[(i+1)%6];return (lin2(a[0],b[0],f),lin2(a[1],b[1],f)),lerp(a[2],b[2],f)
    b=sin(ph*4*pi-.6);s=sin(ph*2*pi);l,fl=bein(ph+.5);r_,fr=bein(ph);dy=-8-9*b;P=lambda p:(p[0],p[1]+dy);q=dict(sp=((-4.,-122.+dy),(8.,-152.+dy),(28.,-194.+dy),(38.,-218.+dy)),hd=(56.,-278.+dy+3*b),ti=.05,ya=.8,ll=tuple(P(p) for p in l),lr=tuple(P(p) for p in r_),fl=fl,fr=fr,al=((-20.-22*s,-168.+dy),(-14.-50*s,-126.+dy-20*abs(s))),wl=1.4-.8*s,ar=((62.+24*s,-166.+dy),(76.+48*s,-130.+dy-20*abs(s))),wr=.4+.5*s,haar=1.,lid=(.1,.1),mu='zaehne',an=.5);return {**q,**k}
SPRP=dict(sp=((-20.,-150.),(0.,-176.),(34.,-214.),(50.,-236.)),hd=(68.,-294.),ti=.08,ya=.85,ll=((-56.,-120.),(-106.,-110.)),fl=1.5,lr=((40.,-124.),(20.,-82.)),fr=.5,al=((-30.,-206.),(-76.,-220.)),pl='faust',wl=2.8,ar=((90.,-226.),(140.,-240.)),wr=-.1,mu='schrei',an=.8,lid=(.1,.1),haar=1.)
AUSH=dict(sp=((-10.,-112.),(-14.,-144.),(-24.,-188.),(-24.,-214.)),hd=(-20.,-274.),ti=-.12,ya=.8,ll=((-46.,-70.),(-70.,-20.)),lr=((40.,-74.),(50.,-20.)),al=((40.,-180.),(70.,-200.)),pl='faust',wl=-.4,vl=1,ar=((-60.,-200.),(-110.,-190.)),wr=pi-.1,mu='zaehne',an=.8,lid=(.15,.15))
HAU=dict(sp=((-14.,-106.),(8.,-136.),(48.,-170.),(66.,-190.)),hd=(82.,-248.),ti=.1,ya=.85,ll=((-60.,-70.),(-108.,-20.)),fl=.2,lr=((52.,-78.),(62.,-20.)),al=((-20.,-160.),(-60.,-170.)),wl=2.8,ar=((108.,-182.),(168.,-188.)),wr=-.05,mu='schrei',an=.9,lid=(.1,.1),haar=.8)
UPPER=dict(sp=((0.,-150.),(-4.,-184.),(6.,-230.),(14.,-254.)),hd=(18.,-314.),ti=-.15,ya=.7,ll=((-24.,-110.),(-50.,-70.)),fl=.8,lr=((26.,-124.),(20.,-80.)),fr=.6,al=((-50.,-200.),(-40.,-150.)),ar=((60.,-270.),(74.,-340.)),wr=-1.45,mu='schrei',an=.8,haar=.2)
WEH=dict(sp=((10.,-140.),(24.,-168.),(4.,-210.),(-16.,-226.)),hd=(-44.,-274.),ti=-.45,ya=.6,ll=((40.,-110.),(70.,-70.)),fl=-.8,lr=((60.,-124.),(104.,-100.)),fr=-1.,al=((30.,-220.),(76.,-236.)),pl='offen',wl=-.3,ar=((50.,-190.),(104.,-190.)),pr='offen',wr=0.,mu='o',J=1.2,lid=(1.,1.),haar=-1.)
FALLK=dict(sp=((0.,-150.),(0.,-180.),(0.,-226.),(0.,-250.)),hd=(0.,-310.),ya=.1,ll=((-30.,-110.),(-54.,-70.)),lr=((30.,-116.),(60.,-84.)),fl=.6,fr=-.3,al=((-60.,-250.),(-92.,-300.)),pl='offen',wl=-2.,ar=((60.,-250.),(94.,-300.)),pr='offen',wr=-1.1,mu='o',lid=(-.1,-.1),pu=.7,br_=8.,haar=0.)
PLATT=dict(sp=((-40.,-34.),(-10.,-38.),(36.,-34.),(60.,-30.)),hd=(108.,-36.),ti=1.3,ya=.3,ll=((-80.,-26.),(-130.,-20.)),lr=((-76.,-20.),(-126.,-10.)),fl=1.4,fr=1.5,al=((60.,-60.),(110.,-80.)),pl='offen',wl=-.3,ar=((70.,-14.),(130.,-6.)),pr='offen',wr=.1,lid=(1.,1.),mu='gerade')
DUCKK=dict(sp=((-20.,-76.),(-4.,-100.),(30.,-122.),(46.,-138.)),hd=(62.,-190.),ti=.1,ya=.8,ll=((-50.,-60.),(-56.,-20.)),lr=((44.,-64.),(36.,-20.)),al=((20.,-90.),(50.,-60.)),pl='faust',wl=1.2,ar=((76.,-100.),(100.,-70.)),pr='faust',wr=.8,mu='zaehne',an=.6,lid=(.1,.1))
ZUG=dict(sp=((-50.,-96.),(-60.,-128.),(-66.,-172.),(-70.,-198.)),hd=(-82.,-252.),ti=-.3,ya=.7,ll=((0.,-70.),(46.,-22.)),fl=-.35,lr=((20.,-90.),(80.,-26.)),fr=-.4,al=((-20.,-150.),(40.,-130.)),pl='faust',wl=.1,vl=1,ar=((0.,-140.),(50.,-118.)),pr='faust',wr=.1,mu='zaehne',an=.9,lid=(.6,.6),haar=-.4)
RUT=dict(sp=((-30.,-40.),(-50.,-64.),(-80.,-92.),(-94.,-108.)),hd=(-110.,-156.),ti=-.5,ya=.9,ll=((30.,-60.),(74.,-30.)),fl=-.6,lr=((40.,-40.),(100.,-22.)),fr=-.3,al=((-120.,-60.),(-140.,-20.)),pl='flach',wl=2.6,ar=((-40.,-70.),(10.,-60.)),pr='offen',wr=-.3,mu='zaehne',an=.8,haar=-1.2)
# ------------------------------------------------------------------ and he
RS=dict()
RG=dict(sp=((0.,-300.),(20.,-366.),(76.,-448.),(116.,-496.)),hd=(174.,-540.),ti=.14,J=1.,lid=(.1,.1),an=.9,al=((-90.,-420.),(-160.,-360.)),wl=2.6,ar=((180.,-400.),(250.,-340.)),wr=.5,ll=((-90.,-170.),(-120.,-20.)),lr=((70.,-180.),(70.,-20.)))
RT=dict(sp=((20.,-320.),(40.,-390.),(-6.,-480.),(-50.,-526.)),hd=(-90.,-580.),ti=-.6,J=.8,lid=(1.,1.),al=((40.,-500.),(120.,-540.)),wl=-.4,ar=((110.,-440.),(200.,-450.)),wr=0.,ll=((-20.,-180.),(-60.,-20.)),lr=((90.,-200.),(130.,-60.)),fr=-.5)
RW=dict(sp=((-20.,-300.),(-30.,-370.),(-60.,-460.),(-60.,-520.)),hd=(-40.,-590.),ti=-.1,J=0.,lid=(.2,.2),an=.9,al=((60.,-430.),(140.,-460.)),wl=-.2,vl=1,ar=((-120.,-500.),(-220.,-480.)),wr=pi,ll=((-80.,-170.),(-120.,-20.)),lr=((40.,-180.),(60.,-20.)))
RP=dict(sp=((20.,-280.),(50.,-346.),(110.,-420.),(150.,-460.)),hd=(206.,-510.),ti=.2,J=.5,lid=(.1,.1),an=.9,al=((-20.,-400.),(-110.,-420.)),wl=2.9,ar=((230.,-430.),(350.,-430.)),wr=0.,ll=((-70.,-160.),(-150.,-20.)),fl=.2,lr=((110.,-190.),(120.,-20.)))
RL=dict(sp=((0.,-330.),(-6.,-400.),(-10.,-496.),(0.,-560.)),hd=(20.,-640.),ti=-.22,J=.6,lid=(.55,.55),an=-.3,al=((-90.,-420.),(-40.,-360.)),wl=.4,ar=((120.,-470.),(180.,-540.)),wr=-1.,ll=((-40.,-180.),(-60.,-20.)),lr=((40.,-180.),(54.,-20.)))
RSCH=dict(sp=((0.,-330.),(-20.,-396.),(-10.,-490.),(6.,-550.)),hd=(16.,-636.),ti=-.3,J=1.3,lid=(-.2,-.2),pu=.5,an=-.6,al=((-110.,-500.),(-170.,-590.)),wl=-2.2,ar=((130.,-500.),(190.,-590.)),wr=-1.,ll=((-60.,-190.),(-60.,-20.)),lr=((90.,-230.),(150.,-120.)),fr=-.5)
def zunge(P,w=28.): return lambda G,q,o:band(G,[o['maul']]+(P(o) if callable(P) else P),w)
# ================================================================== 1  somebody collects (0-158)
def a1(t):
    if t<52:
        AX,AY=-60.,GY+34;hit=9;zi=18;P0_=(0.,-90.);A_=-.62;d=lerp(250,-260,EASE['in'](lin(zi,33,t)));pc=(120.,-150.);e=(1010.,-260.)
        def go(c):
            sh=ruckeln(t,hit,s=7.);z=1.45+.0012*t;himmel(c,t,(1420,250,130));ferne(c,-60);KZ(c,z,130+sh[0],690+sh[1]);strasse(c,100,t,ohne=(2,));f=lambda:auto_f(c);G=Kl(c,4.4);c.save();c.translate(AX,AY)
            wa=.03*sin(t*2.6)*(hit<=t<zi)
            if t<zi: c.rotate(math.degrees(wa));stueck(c,'auto',0,0);c.rotate(-math.degrees(wa));k=pc
            elif t<34: abzug(c,f,P0_,A_,d);k=riss(pc,P0_,A_,d)
            else:
                stueck(c,'auto',0,0,1);u=lin(34,42,t);k=(lerp(-60,760,u**1.4),lerp(-330,-1000,u));u<1 and blatt(c,lambda:(c.save(),c.translate(0,90),f(),c.restore()),k[0],k[1]+40,-.5-u*1.4,pi*(1.2+u*1.6),1.)
            if t>=hit-3 and t<42: u=lin(hit-3,hit,t);b=(lerp(e[0],k[0],u),lerp(e[1],k[1],u));kleb(c,lambda:band(G,[e,(lerp(e[0],b[0],.5)+14*sin(t*2.4)*(hit<=t<34),lerp(e[1],b[1],.5)-(30 if t<zi else 0)),b],30),7.);hit<=t and klatsch(c,k[0],k[1],t-hit,60.,8)
            c.restore()
        return board(go)
    if t<100:                                                    # and that's who
        T=t-52;an_=EASE['in'](lin(0,12,T));rr=70+34*EASE['pop'](lin(13,18,T));dr=-1.2*max(0,T-12)*.35 if T<26 else -6.
        S=Ro([(0,dict(RG,ll=((-70.,-180.),(-100.,-20.)),lr=((60.,-180.),(90.,-20.)),sr_=1.9)),(13,dict(RL,lr=((60.,-180.),(90.,-20.)),sr_=1.9,J=0.,lid=(.35,.35)),4,'hau'),(24,dict(R0,lr=((60.,-180.),(90.,-20.)),sr_=1.9,ya=.1,px=-.2,py=.7,lid=(.2,.2),an=.8),5,'pop')],x=930.,y=770.,sc=1.06)
        def go(c):
            himmel(c,t,(990,420,390));sh=ruckeln(T,13,s=8.);c.translate(*sh);haus(c,1,-330,1500,0,1.6);haus(c,2,1640,1560,0,1.6);G=Kl(c,6.);kleb(c,lambda:G.group([(poly([(-40,800),(1960,800),(1960,770),(-40,770)]),'#5A2E96')],[(R4(-40,788,2000,20),'#38186A')]),9.);G.group([(R4(-40,800,2000,400),'#6A3AAE')],[(R4(-40,800,2000,60),'#4A2286')])
            f=lambda:auto_f(c);u=an_;p=(lerp(1700,880,u),lerp(1200,350,u)-120*sin(pi*u))
            fi(c,S,T,9.,rr=rr,dreh=dr,eck=.7+.25*sin(T*.5),vor=(zunge([(p[0]*.94-840,(p[1]-770)*.94-80),((p[0]-930)/1.06,(p[1]-770)/1.06)]) if T<13 else None));T<13 and blatt(c,f,p[0],p[1]+60,T*.5,T*.42,lerp(1.2,.5,u));13<=T<19 and klatsch(c,810,300,T-13,130.,10);T>=26 and T<33 and klatsch(c,1130,720,T-26,40.,6)
        return board(go)
    T=t-100;L=[('baum',-20,-200,1.75,10,-2.4),('kasten',0,-100,3.2,9,-.7),('laterne',0,-280,1.7,8,-1.9),('haus',210,-420,1.05,11,-.6)];a=0
    for n,cx,cy,z,dau,win in L:
        if T<a+dau: break
        a+=dau
    else: n=None
    if n:
        d_=T-a;W={'baum':210,'kasten':150,'laterne':300,'haus':560}[n];d=lerp(W,-W*1.15,EASE['in'](lin(2,dau-1,d_)));f0=(lambda c:lambda:haus_f(c,1)) if n=='haus' else (lambda c:lambda:STUECK[n][0](c));i=[l[0] for l in L].index(n)
        def go(c):
            cl,cd=(('#3E2486','#4E30A0'),('#5E2080','#742C9A'),('#2A3A9E','#3850BE'),('#93308E','#AC42A6'))[i];flach(c,t,cl,cd);c.translate(960,560);c.scale(z,z);c.translate(-cx,-cy);G=Kl(c,4.4/z**.4);n_=(cos(win),sin(win));pc=(cx+n_[0]*W*.72,cy+n_[1]*W*.72);abzug(c,f0(c),(cx,cy),win,d);k=riss(pc,(cx,cy),win,d);e=(cx+n_[0]*1500/z,cy+n_[1]*1500/z);kleb(c,lambda:band(G,[e,k],30/z**.5),7./z**.5)
        return board(go)
    T-=a                                                         # from further away
    kx=lerp(-1500,1300,lin(0,20,T))
    def go(c): himmel(c,t,(1500,230,120));ferne(c,500);KZ(c,.66,lerp(420,520,T/20.),470);strasse(c,520,t,lambda x:x<kx-200);S=Ro([(0,dict(RG,J=.4))],x=kx,y=290.-190*abs(sin(T*.42)),sc=.8);fi(c,S,T,9.,rr=130.,dreh=-T*.4,lr=((90.,-230.),(150.,-150.)),ll=((-60.,-200.),(-140.,-160.)),fr=.4,fl=.9)
    return board(go)
# ================================================================== 2  five that work (0-196)
SITZK=dict(sp=((0.,-30.),(-2.,-64.),(2.,-110.),(4.,-136.)),hd=(6.,-198.),ya=0.,ll=((-18.,-10.),(-24.,60.)),lr=((24.,-10.),(30.,62.)),al=((-46.,-80.),(-20.,-40.)),ar=((52.,-80.),(26.,-40.)),pl='faust',pr='faust')
def a2(t):
    if t<46:                                                     # from up there
        gr=lerp(-900,1900,lin(0,46,t))
        def go(c):
            himmel(c,t,(1520,210,110));c.save();c.translate(0,-120);ferne(c,300);c.restore();c.save();KZ(c,.46,600,120+40*sm(0,46,t));[strasse(c,X_,t,lambda x:x<gr,sachen=0) for X_ in(-700,2200)];strasse(c,600,t,lambda x:x<gr);S=Ro([(0,dict(RG,J=1.))],x=gr+120,y=300.-170*abs(sin(t*.42)),sc=.8);fi(c,S,t,12.,rr=150.,dreh=-t*.4,lr=((90.,-230.),(150.,-150.)),ll=((-60.,-200.),(-140.,-160.)),fr=.4,fl=.9);c.restore()
            G=Kl(c,6.);kleb(c,lambda:G.group([(poly([(-40,1120),(-40,880),(1180,880),(1260,1120)]),'#E0507E')],[(poly([(-40,1140),(-40,930),(1200,930),(1270,1140)]),'#9A2C62')]),11.)
            kopf_=EASE['snap'](lin(20,24,t));S=Pip([(0,dict(SITZK,hinten=1)),(20,dict(SITZK,hinten=1,sp=((0.,-30.),(-2.,-68.),(6.,-120.),(12.,-148.)),hd=(18.,-212.),ti=.10),4,'pop'),(34,dict(SITZK,hinten=1,ti=-.16,hd=(-4.,-206.)),4,'pop')],x=430.,y=905.,sc=2.35);fi(c,S,t,6.,wisch=0.,ll=((-18.,-40.),(-24.,-30.)),lr=((24.,-40.),(30.,-30.)),sl=.01,sr_=.01);kleb(c,lambda:hund(c,860,905,1.7,t,dict(auf=.5*abs(sin(t*1.1)) if t>=22 else 0.,an=1. if t>=22 else 0.,px=.4,py=.5,ti=.06 if t>=22 else 0.)),7.)
        return board(go)
    if t<92:                                                     # which one
        T=t-46;wahl=22;ab=lin(24,33,T)
        def go(c):
            c.clear(col('#5E2080'));punkte(c,-20,-20,1940,1100,'#742C9A',1.,40,4.,12.);z=1.12+.0016*T;c.translate(960,540);c.scale(z,z);c.translate(-960,-540);x=lerp(300,560,EASE['soft'](lin(3,14,T))) if T<16 else lerp(560,330,EASE['snap'](lin(16,20,T)));hx,hy=(1040+(x-560),640) if T<16 else (lerp(1040,610,EASE['snap'](lin(16,20,T))),lerp(640,470,EASE['snap'](lin(16,20,T))))
            album(c,960,520,1.12,(0,) if T>=24 else (),t);px,py=960-385*1.12,520-165*1.12
            if T>=24:
                f=lambda:(c.save(),c.translate(px,py),c.scale(.94*1.1,.94*1.1),c.translate(0,16),rakete(Kl(c),t,0,0),c.restore())
                if ab<1: abzug(c,f,(px,py),.9,lerp(130,-130,ab),7.,False)
                # his hand
            G=Kl(c,6.);e_=EASE['snap'](lin(33,38,T));k=riss((px+60,py+80),(px,py),.9,lerp(130,-130,ab)) if 24<=T<33 else (hx,hy) if T<24 else (lerp(px+20,1010,e_),lerp(py-20,640,e_)+6*sin(T));W=(k[0]+66,k[1]+62)
            kleb(c,lambda:(G.group([(z_,SKI) for z_ in handp(W,-2.35,'griff' if T>=22 else 'zeig',4.6,1)],[(ell(W[0]-10,W[1]+50,70,40),SKID)]),G.group([(tube([(W[0]+560,W[1]+760),(W[0]+240,W[1]+330),(W[0]+60,W[1]+70)],[120,100,74]),AE)],[(tube([(W[0]+500,W[1]+790),(W[0]+190,W[1]+360),(W[0]+20,W[1]+96)],[80,62,44]),AED)]),G.group([(tube([(W[0]+20,W[1]+110),(W[0]+110,W[1]+30)],[34,34],False),JA)],[(tube([(W[0]+36,W[1]+130),(W[0]+126,W[1]+50)],[8,8],False),AE)])),10.)
            if T>=33: blatt(c,lambda:(c.save(),c.translate(0,16),rakete(Kl(c),t,0,0),c.restore()),k[0]-60,k[1]-150,-.35+.1*sin(T*.8),0.,lerp(1.1,2.5,e_),7.);kleb(c,lambda:G.group([(tube([(k[0]+90,k[1]+30),(k[0]+20,k[1]-26),(k[0]-40,k[1]-40)],[34,28,24]),SKI)]),1.)
        return board(go)
    if t<114:                                                    # it's paper. and then it isn't
        T=t-92;an_=T>=8;S=Pip([(0,dict(ya=.8,ar=((40.,-200.),(-10.,-236.)),pr='griff',wr=-2.6,mu='zaehne',an=.4)),(3,dict(ya=.8,ar=((10.,-230.),(-60.,-216.)),pr='flach',wr=2.6,mu='zaehne',an=.4,lid=(.5,.5)),4,'hau'),(9,dict(ya=.7,mu='grins',an=.5,ar=((66.,-180.),(70.,-130.)),pr='faust',al=((-56.,-180.),(-60.,-130.)),haar=.5,sp=((0.,-110.),(4.,-142.),(14.,-186.),(20.,-212.)),hd=(28.,-272.),ll=((-34.,-66.),(-30.,-20.)),lr=((40.,-66.),(34.,-20.))),3,'pop')],x=1010.,y=1330.,sc=3.6)
        def go(c):
            flach(c,t,'#2A3A9E','#3850BE',800,560) if T>=8 and T<11 else (himmel(c,t,(1500,260,130)),ferne(c,300));sh=ruckeln(T,8,s=14.);c.translate(*sh)
            if T<8: u=EASE['in'](lin(2,8,T));p=(lerp(1010,800,u),lerp(300,610,u))
            fi(c,S,T,5.,rak=.0 if an_ else -1.);T<8 and T>=2 and blatt(c,lambda:rakete(Kl(c),t,0,0),p[0],p[1],-.4*(1-u),0.,3.2,4.);8<=T<13 and zack(c,790,640,lerp(180,330,(T-8)/5.),T*.2) if 8<=T<10 else None;klatsch(c,790,640,T-9,330.,12,w=16.)
        return board(go)
    T=t-114                                                      # as long as it sticks
    los=46;u_=lerp(.0,1.,lin(12,los,T));V=lambda T:T*34. if T<los else los*34.;fall=max(0,T-los-14)
    S=Pip([(0,dict(FALLK,sp=((-40.,-150.),(-10.,-174.),(30.,-206.),(50.,-224.)),hd=(76.,-276.),ti=.1,ya=.8,ll=((-70.,-120.),(-116.,-96.)),lr=((-50.,-100.),(-92.,-66.)),fl=1.3,fr=1.2,al=((60.,-210.),(120.,-230.)),pl='faust',wl=-.1,vl=0,ar=((-10.,-160.),(-50.,-140.)),pr='faust',wr=2.6,mu='grins',an=.3,haar=1.2,br_=0.)),(28,dict(FALLK,sp=((-40.,-150.),(-10.,-174.),(26.,-210.),(40.,-232.)),hd=(48.,-288.),ti=-.1,ya=-.6,px=-.9,ll=((-70.,-120.),(-116.,-96.)),lr=((-50.,-100.),(-92.,-66.)),fl=1.3,fr=1.2,al=((60.,-220.),(110.,-250.)),pl='offen',wl=-.4,ar=((60.,-170.),(100.,-150.)),pr='offen',wr=.4,mu='o',J=.7,haar=1.2)),(los,dict(FALLK,ya=0.,px=0.,lid=(.0,.0),mu='gerade',br_=0.),3,'snap'),(los+8,dict(FALLK,ya=0.,py=1.,lid=(.1,.1),mu='gerade',br_=0.),2,'snap'),(los+14,dict(FALLK,mu='schrei'),2,'snap')],x=0.,y=0.,sc=1.35,zwei=1 if T>los-2 else 2)
    def go(c):
        X=V(T);yy=560+30*sin(T*.22)-(20*lin(20,46,T))+fall**2*7;himmel(c,t,(1450-T*2,240,130));ferne(c,X*.8);c.save();KZ(c,.92,X,330);strasse(c,X,t,lambda x:x>1250,sachen=1);c.restore();T<los and striche(c,t,0,9,al=.4)
        px,py=900,yy+190
        if T>=los: d=T-los;blatt(c,lambda:rakete(Kl(c),t,0,0),px-90-d*22,py-260-d*10+d*d*.9,-.6-d*.12,d*.35,1.25,8.)
        c.save();c.translate(px,py);c.rotate(8*sin(T*.3) if T<los else 0);w=.5*sin(T*.9);fi(c,S,T,8.,rak=u_ if T<los else -1.);c.translate(-150 if T<los else 180,-90 if T<los else -30);c.rotate(-70+20*sin(T*.7) if T<los else 0);kleb(c,lambda:hund(c,0,0,1.05,t,dict(ohr=1.2 if T<los else .2,px=.2,py=.0 if T<los+8 else .8,lid=0.,lauf=T*.12 if T>=los+14 else None)),8.);c.restore();fall and striche(c,-t,pi/2,12)
    return board(go)

# ================================================================== 3  a fight (0-322)
def bahn(T,*K):
    """(when, where, how it gets there)"""
    v=K[0][1]
    for a,b in zip(K,K[1:]):
        if T>=a[0]: u=EASE[b[2] if len(b)>2 else 'soft'](lin(a[0],b[0],T));v=tuple(lerp(p,q,u) for p,q in zip(a[1],b[1])) if isinstance(b[1],tuple) else lerp(a[1],b[1],u)
    return v
BO=GY+46.
def buehne(c,t,X,z=1.25,Y=650.,sh=(0,0),a=0.,grau=1.,dunkel=0.,mond=(1500,220,120)): himmel(c,t,mond,dunkel);ferne(c,X);KZ(c,z,X+sh[0],Y+sh[1],a);strasse(c,X,t,lambda x:grau)
def dreher(c,S,T,a,mitte=300.,rand=9.,**k):
    """the whole figure, turned round its middle"""
    x,y,sc=S.x(T),S.y(T),S.sc(T);c.save();c.translate(x,y-mitte*sc);c.rotate(math.degrees(a));c.translate(-x,-y+mitte*sc);fi(c,S,T,rand,**k);c.restore()
def kopfweg(q,a): return q
def schlucht(c,t,cl=KAR,cd=KARD,cm=KARL,hell=1):
    """between two walls, from right down there"""
    himmel(c,t,(960,170,150),0.,1500.);G=Pic(c);F=(960.,60.)
    for sg in(-1,1):
        W=lambda u,v:(960+sg*(lerp(210,1040,v)+u*lerp(330,900,v)),lerp(-60,1140,v));G.fill(poly([W(0,0),W(0,1),W(2,1),W(2,0)]),cl if sg>0 else mixc(cl,cd,.35));[G.line([W(k/9.,0),W(k/9.,1)],4+k*.8,cm,(1,1),.6,sm=False) for k in range(1,12)];G.line([W(0,0),W(0,1)],15,cd,(1,1),sm=False)
        for j in range(5): v0,v1=(.06,.17,.31,.49,.73)[j],(.13,.26,.42,.64,.94)[j];[(G.fill(poly([W(u0,v0),W(u0+.24,v0),W(u0+.24,v1),W(u0,v1)]),mixc(cd,cl,.35)),G.fill(poly([W(u0,v1),W(u0+.24,v1),W(u0+.24,v1+.012),W(u0,v1+.012)]),cm)) for u0 in(.16,.58)]
def waende(G,dunkel=0.):
    """houses that lean in, seen from right down there. nothing left on them"""
    A=lambda x:mixc(x,'#2A1C54',dunkel)
    for sg,b0,b1_,t0,t1,h in((-1,-420,330,60,430,190),(1,1500,2300,1440,1850,250),(-1,-700,130,-170,250,-60),(1,1760,2600,1650,2100,-40)):
        P=[(b0,1100),(t0,h),(t1,h+(30 if sg<0 else -20)),(b1_,1100)];m=lambda u,v:lin2(lin2(P[0],P[3],u),lin2(P[1],P[2],u),v);G.fill(poly([m(-.02,-.1),m(-.02,1.015),m(1.02,1.015),m(1.02,-.1)]),A(KARD));G.fill(poly(P),A(KAR));[G.line([m(k/12.,0),m(k/12.,1)],5.,A(KARL),(1,1),.7,sm=False) for k in range(1,12)];[G.fill(poly([m(u,v),m(u+.16,v),m(u+.16,v+.11),m(u,v+.11)]),A(mixc(KARD,KAR,.3))) for u in(.12,.42,.72) for v in(.2,.38,.56,.74)]
def b1(t):
    if t<34:                                                     # he's rather tall
        S=Pip([(0,dict(FALLK,hinten=1)),(5,dict(DUCKK,hinten=1),2,'snap'),(12,dict(SITZK,hinten=1,ll=((-26.,-70.),(-30.,-20.)),lr=((26.,-70.),(30.,-20.)),sp=((0.,-122.),(0.,-154.),(-4.,-200.),(-6.,-226.)),hd=(-4.,-286.)),6,'pop'),(23,dict(SITZK,hinten=1,ll=((-26.,-70.),(-40.,-20.)),lr=((26.,-70.),(20.,-20.)),sp=((-6.,-116.),(-10.,-146.),(-22.,-188.),(-28.,-212.)),hd=(-30.,-270.),ti=-.08,al=((-70.,-170.),(-90.,-130.)),pl='offen',ar=((40.,-170.),(60.,-130.)),pr='offen'),4,'pop')],x=560.,y=lambda T:1080.-max(0,(5-T))*190,sc=1.72)
        V=Ro([(0,dict(RG,sr_=1.2)),(20,dict(RL,J=.2,sr_=1.2),7,'pop'),(28,dict(RG,ti=.4,J=1.1,an=1.,sr_=1.2,py=.9,px=.5),4,'hau')],x=1330.,y=lambda T:1010.-max(0,14-T)*150,sc=1.34,face=-1)
        def go(c):
            himmel(c,t,(1240,330,300));sh=ruckeln(t,5,14,s=16.);c.translate(*sh);G=Pic(c)
            waende(G)
            G.fill(R4(-60,930,2040,300),'#3E2486');G.fill(R4(-60,930,2040,12),'#8E6AD8');punkte(c,-60,960,2000,1140,'#54349E',1.,34,3.,3.);t>=2 and fi(c,V,t,10.);staub(c,1330,1010,(t-14)/14.,110.,4);staub(c,560,1070,(t-5)/12.,70.,3)
            d=t-8;kleb(c,lambda:hund(c,250,1060-max(0,-d)*160 if d<0 else 1060-60*abs(sin(d*.3))*math.exp(-d*.12),1.55,t,dict(px=.9,py=-.7,ohr=.8 if t<20 else 0.,ti=.0,an=1. if t>22 else 0.,auf=.7*abs(sin(t*1.2)) if t>22 else 0.)),8.);fi(c,S,t,7.,wisch=0.)
        return board(go)
    if t<64:                                                     # and he's rather small
        T=t-34;an_=T>=15;S=Pip([(0,dict(SITZK,ll=((-26.,-70.),(-36.,-20.)),lr=((26.,-70.),(34.,-20.)),sp=((0.,-118.),(0.,-150.),(0.,-196.),(0.,-222.)),hd=(0.,-284.),ya=.35,py=-1.,px=.5,lid=(-.2,-.2),mu='o',al=((-56.,-170.),(-60.,-126.)),ar=((56.,-170.),(60.,-126.)))),(5,dict(ya=.35,py=-.8,px=.5,mu='zaehne',an=.5,ar=((20.,-200.),(-24.,-176.)),pr='griff',wr=2.4),3,'snap'),(10,dict(ya=.35,py=-.8,px=.5,mu='zaehne',an=.7,ar=((80.,-220.),(110.,-290.)),pr='offen',wr=-1.5,al=((10.,-190.),(60.,-250.)),pl='griff',vl=1),4,'hau'),(15,dict(ya=.35,py=-.8,px=.5,mu='schrei',an=.9,ar=((84.,-200.),(122.,-240.)),wr=-.9,al=((-60.,-180.),(-90.,-140.)),ll=((-44.,-66.),(-66.,-20.)),lr=((44.,-66.),(60.,-20.)),sp=((0.,-104.),(0.,-136.),(0.,-180.),(0.,-206.)),hd=(0.,-266.)),2,'snap'),(21,dict(ya=.35,py=-.8,px=.5,mu='grins',an=.7,ar=((84.,-180.),(110.,-200.)),wr=-.5,al=((-60.,-180.),(-70.,-150.)),pl='flach',wl=-1.9,ll=((-44.,-66.),(-66.,-20.)),lr=((44.,-66.),(60.,-20.)),sp=((0.,-108.),(0.,-140.),(0.,-184.),(0.,-210.)),hd=(0.,-270.)),4,'pop')],x=880.,y=860.,sc=1.35)
        def go(c):
            z=1+.0016*T;c.translate(960,540);c.scale(z,z);c.translate(-960,-540)
            if 15<=T<18: flach(c,t,'#B02468','#D23A80',1030,560)
            else: c.clear(col('#3E2486'));punkte(c,-20,-20,1940,1100,'#54349E',1.,40,5.,5.);G=Pic(c);[G.fill(poly([(1500-k*210,-40+k*330),(1600-k*210,-40+k*330),(1500-k*245,170+k*330),(1380-k*245,170+k*330)]),'#FFE98A') for k in range(4)];G.fill(poly([(-40,-40),(640,-40),(-40,560)]),'#8E6AD8');G.fill(poly([(640,-40),(668,-40),(-40,585),(-40,560)]),'#5A3AA4');stueck(c,'hydrant',330,330,1,1.4);G.fill(blob([(1960,1120,0),(1960,120,0),(1300,300),(1060,520),(960,700),(1040,860),(1300,1120,0)]),TK,.42)
            fi(c,S,T,7.,fau=0. if an_ else -1.);10<=T<15 and mini(c,1,1030+4*(T-10),430,1.05-.03*(T-10),t);T>=17 and klatsch(c,1040,540,T-17,280.,12,w=14.);15<=T<17 and zack(c,1040,540,200+70*(T-15),T*.3);kleb(c,lambda:hund(c,560,900,1.15,t,dict(px=.8,py=-.8,an=1.,auf=.8*abs(sin(t*1.3)))),7.)
            # his shoulder, and everything he's got
            G=Kl(c,7.);w=6*sin(T*.3);kleb(c,lambda:(G.group([(blob([(1240,1120,0),(1230,720),(1330,380),(1560,240),(1960,200,0),(1960,1120,0)]),MAN)],[(blob([(1500,1120,0),(1480,700),(1640,420),(1960,330,0),(1960,1120,0)]),MAND)]),(c.save(),c.translate(1690,790+w),c.scale(2.6,2.6),grossrolle(Kl(c,3.2),0,0,132,t,.02*T),c.restore()),G.group([(ell(1500,150+w,250,250),TAN)],[(ell(1580,220+w,250,250),TAND)]+[(tube([polar((1500,150+w),a,rr) for a in np.linspace(0,6.284,50)],[2.6]*50,False),TAND) for rr in(222,190,158,126)]),G.group([(blob([(1300,300+w),(1240,380+w,0),(1330,420+w),(1500,424+w),(1690,360+w),(1740,300+w),(1600,372+w),(1420,372+w)]),KIE)],[(blob([(1200,400+w,0),(1500,404+w),(1760,340+w,0),(1760,500+w,0),(1200,500+w,0)]),KIED)])),12.)
        return board(go)
    if t<140:                                                    # three, for a start
        T=t-64;rn=T/11.
        S=Pip([(0,dict(renn(0,fau=0.),al=((-30.,-180.),(-70.,-150.)))),(8,dict(AUSH,fau=.0,ar=((-60.,-200.),(-120.,-200.)),wr=pi-.2),3,'snap'),(12,dict(HAU,fau=.0,sp=((-14.,-150.),(8.,-176.),(44.,-206.),(60.,-226.)),hd=(74.,-284.),ll=((-60.,-120.),(-110.,-110.)),lr=((40.,-130.),(20.,-90.)),fl=1.3,fr=.5),2,'snap'),(20,dict(DUCKK,fau=.1),3,'snap'),(26,dict(P0,fau=.12,mu='grins',an=.5,ar=((70.,-190.),(100.,-230.)),wr=-.8,ya=.8),4,'pop'),(31,dict(DUCKK,fau=.14,hd=(40.,-150.),py=-.9,ar=((40.,-96.),(-30.,-90.)),wr=2.8),2,'snap'),(37,dict(HAU,fau=.16),2,'snap'),(43,dict(DUCKK,fau=.18,ar=((10.,-90.),(-40.,-60.)),wr=2.6,vl=1,al=((60.,-110.),(80.,-130.))),3,'snap'),(47,dict(UPPER,fau=.2),2,'snap'),(57,dict(DUCKK,fau=.24),2,'snap'),(62,dict(P0,ya=.8,mu='grins',an=.4,fau=.3,ar=((60.,-200.),(70.,-262.)),wr=-1.4,al=((-60.,-180.),(-52.,-130.)),pl='faust',wl=-.4),5,'pop'),(70,dict(P0,ya=.8,mu='gerade',px=.6,py=-.6,fau=.8,ar=((60.,-200.),(70.,-262.)),wr=-1.4,al=((-60.,-180.),(-52.,-130.)),lid=(-.1,-.1)),3,'snap')],x=lambda T:bahn(T,(0,-420.),(9,-90.,'soft'),(13,84.,'snap'),(17,76.),(21,-40.),(36,-20.),(38,96.,'snap'),(43,110.),(48,150.,'snap'),(57,150.),(76,150.)),y=lambda T:BO-bahn(T,(0,0.),(8,30.),(13,330.,'snap'),(15,330.),(21,0.,'in'),(43,0.),(48,130.,'snap'),(51,140.),(57,0.,'in')),sc=.62,zwei=1)
        V=Ro([(0,dict(RG,J=.6)),(9,dict(RW,J=.4,lid=(-.1,-.1),pu=.7),3,'snap'),(14,dict(RT),2,'snap'),(22,dict(RG,sp=R0['sp'],hd=(90.,-630.),J=0.,lid=(.3,.3),an=1.,ti=0.),5,'pop'),(27,dict(RW),4,'snap'),(32,dict(RP,ar=((230.,-400.),(330.,-330.)),wr=.6),2,'snap'),(39,dict(RG,sp=((-60.,-300.),(-70.,-360.),(10.,-420.),(56.,-440.)),hd=(120.,-450.),ti=.5,J=1.3,lid=(-.2,-.2),pu=.5,al=((60.,-300.),(140.,-260.)),ar=((120.,-320.),(170.,-250.))),2,'snap'),(49,dict(RSCH,ll=((-70.,-200.),(-140.,-140.)),fl=.6),2,'snap'),(60,dict(RSCH,J=1.,lid=(1.,1.),ll=((-70.,-200.),(-140.,-160.)),al=((-110.,-460.),(-200.,-470.)),ar=((130.,-460.),(210.,-430.))),3,'snap')],x=lambda T:bahn(T,(0,330.),(13,330.),(16,370.,'snap'),(38,340.),(41,390.,'snap'),(48,390.),(50,410.,'snap'),(60,800.),(66,850.,'soft')),y=lambda T:BO-bahn(T,(0,0.),(48,0.),(51,120.,'snap'),(60,-70.))-(170*sin(pi*lin(51,60,T)) if 51<=T<60 else 0),sc=.74,face=-1,zwei=1,rr=96.)
        hit=next((h for h in((14,0),(39,1),(49,2)) if h[0]<=T<h[0]+3),None)
        def go(c):
            sh=ruckeln(T,14,39,49,60,s=12.)
            if hit:
                h,k=hit;cx,cy=((262,480),(300,720),(300,500))[k];z=(2.5,2.3,2.2)[k];flach(c,t,*(('#1A7FA8','#35C9E8'),('#B02468','#FF4F8B'),('#D08A26','#FFD93B'))[k]);KZ(c,z,cx+sh[0],cy+sh[1],(-.1,.1,.16)[k])
            else: X=bahn(T,(0,60.),(12,150.),(46,170.),(60,500.),(76,500.));buehne(c,t,X,bahn(T,(0,1.32),(12,1.48),(46,1.52),(56,1.14),(64,1.2),(76,1.34)),bahn(T,(0,660.),(46,668.),(54,560.),(62,650.),(76,680.)),sh)
            a=0. if T<49 else bahn(T,(49,0.),(60,1.35),(76,1.45));V_=dict(dreh=-T*.2,hd=(-90.+14*sin(T*2.6),-580.) if 16<=T<22 else V.at(T)['hd'],ti=(T-15)*1.4 if 16<=T<22 else V.at(T)['ti'])
            dreher(c,V,T,a,250.,8.,wisch=0. if a else .9,**V_);fi(c,S,T,7.,**(renn(rn,fau=0.,ar=((-40.,-196.),(-100.,-190.)),wr=pi) if T<8 else {}))
            G=Pic(c)
            if 32<=T<36: [G.line([(330+math.cos(a_)*r,640+math.sin(a_)*r*.8) for a_ in np.linspace(-2.3,-3.9+(T-32)*.2,14)],9-(T-32)*2,'#FFFFFF',(.9,.2),.9) for r in(250,276,302)]
            if hit: p=((262,470),(280,770),(230,440))[hit[1]];T-hit[0]<2 and zack(c,p[0]-20,p[1],70+26*(T-hit[0]),T)
            for h,p in((17,(262,470)),(42,(290,740)),(52,(240,430))): klatsch(c,*p,T-h,90.,10)
            staub(c,-60,BO,(T-8)/10.,34.,3);staub(c,860,BO,(T-60)/14.,80.,5);staub(c,150,BO,(T-57)/9.,40.,6)
        return board(go)
    if t<170:                                                    # that sticks
        T=t-140;nah_=T<7;FP=(150+.62*70+30,BO-.62*262-70)
        S=Pip([(0,dict(P0,ya=.8,mu='gerade',px=.6,fau=.85,ar=((60.,-200.),(70.,-262.)),wr=-1.4,al=((-60.,-180.),(-52.,-130.)),lid=(-.1,-.1))),(9,dict(ZUG,fau=.9,ar=((40.,-180.),(100.,-186.)),wr=-.05,vl=1,al=((30.,-160.),(90.,-150.)),mu='schrei',lid=(-.1,-.1)),2,'snap'),(17,dict(WEH,fau=-1.),2,'snap'),(22,dict(RUT,mu='o'),3,'snap')],x=lambda T:bahn(T,(0,150.),(9,150.),(16,250.),(18,130.,'snap'),(23,70.)),y=lambda T:BO-(60*sin(pi*lin(17,22,T))),sc=.62,zwei=1)
        V=Ro([(0,dict(RG,sp=((-40.,-150.),(-10.,-210.),(56.,-280.),(90.,-320.)),hd=(150.,-360.),ti=.1,J=.9,lid=(.4,.4),an=1.,ll=((-130.,-120.),(-190.,-20.)),lr=((50.,-150.),(40.,-20.)),al=((-60.,-220.),(-110.,-90.)),ar=((150.,-200.),(190.,-70.)))),(11,dict(RL,ti=-.3,J=1.,lid=(.1,.1),an=1.),6,'soft'),(17,dict(RL,sp=((0.,-330.),(-20.,-396.),(-50.,-490.),(-50.,-550.)),hd=(-30.,-636.),ti=-.6,J=1.3),2,'snap'),(23,dict(RG,J=.2,ar=((160.,-430.),(230.,-470.)),wr=-.6,lid=(.3,.3),hd=(90.,-600.),sp=R0['sp'],ti=.05),3,'pop')],x=800.,y=BO,sc=.74,face=-1,rr=96.,zwei=1)
        def go(c):
            if nah_:
                z=1.+.02*T;flach(c,t,'#1C1238','#2A1C54',960,500);W=Ro([(0,dict(lid=(.62,.62),an=1.,px=.6,py=.4,J=.2)),(3,dict(lid=(.2,.2),an=1.,px=.6,py=.4,J=1.),2,'snap')],x=960.-96*3.2,y=540+640*3.2,sc=3.2);fi(c,W,T,10.,lid=W.at(T)['lid']);return
            sh=ruckeln(T,9,17,24,s=9.);buehne(c,t,bahn(T,(7,430.),(16,470.),(30,560.)),1.28,640.,sh);v=V.at(T);fi(c,V,T,8.,fau=0. if T>=24 else -1.);m=V.welt(T,add(tuple(v['hd']),rot((100,14),float(v['ti']))));G=Kl(c,4.4)
            fi(c,S,T,7.);s=S.at(T);h=S.welt(T,tuple(s['ar'][1]))
            if T<17: u=lin(7,9,T);e=(h[0]+80,h[1]-(40 if T<9 else 10));b=lin2(m,e,u);kleb(c,lambda:band(G,[m,add(lin2(m,b,.5),(0,-30*(1-u)+7*sin(T*2.6))),b],20),6.);T>=9 and klatsch(c,*e,T-9,60.,9)
            elif T<24: u=lin(17,23,T);p=lin2((330.,BO-120.),(m[0]-30,m[1]-40+100*u),u);p=(p[0],p[1]-190*sin(pi*u));kleb(c,lambda:band(G,[m,add(lin2(m,p,.5),(0,40)),p],20),6.);blatt(c,lambda:(c.save(),c.translate(-90,0),faust(Kl(c),t,0),c.restore()),p[0],p[1],-T*.5,T*.7,.62,8.);klatsch(c,300,BO-120,T-17,90.,10)
            else: w=V.welt(T,tuple(v['ar'][1]));T<27 and zack(c,w[0]-60,w[1]-40,90+20*(T-24),T) if T<26 else klatsch(c,w[0]-60,w[1]-40,T-26,130.,11)
        return board(go)
    if t<184:                                                    # and it's his now
        T=t-170;V=Ro([(0,dict(RL,fau=0.,J=.4)),(1,dict(RW,fau=0.,J=1.,ar=((-60.,-560.),(-130.,-640.)),wr=-2.2,an=1.),5,'pop'),(7,dict(RP,fau=0.,J=1.3,ar=((210.,-400.),(300.,-250.)),wr=1.05,hd=(180.,-500.)),3,'hau')],x=1180.,y=1240.,sc=1.42,face=-1,zwei=1,rr=96.)
        def go(c):
            if T<10: himmel(c,t,(1060,330,300),.3);sh=ruckeln(T,8,s=14.);c.translate(*sh);waende(Pic(c),.3);S=Pip([(0,dict(FALLK,hinten=1,ll=((-30.,-70.),(-50.,-30.)),lr=((30.,-70.),(50.,-30.)),al=((-70.,-180.),(-110.,-230.)),ar=((70.,-180.),(100.,-230.)),sp=((0.,-120.),(0.,-150.),(-4.,-196.),(-6.,-220.)),hd=(-10.,-280.)))],x=620.,y=1240.,sc=1.6);fi(c,V,T,10.,dreh=-T*.2);fi(c,S,T,8.,wisch=0.);return
            flach(c,t,'#B02468','#FF4F8B',700,560);u=T-10;k=1.5;c.save();c.translate(960,560);c.rotate(-8);c.translate(-960,-560);S=Pip([(0,dict(WEH))],x=760.-u*46,y=1000.,sc=1.9);G=Kl(c,7.);kleb(c,lambda:(c.save(),c.translate(1700-u*20,640),c.scale(-3.3,3.3),faust(Kl(c,2.8),t,0),c.restore()),11.);fi(c,S,T,8.);u<2 and zack(c,960,620,250+60*u,T);c.restore();klatsch(c,960,620,u,420.,13,w=18.)
        return board(go)
    if t<214:                                                    # through the wall
        T=t-184;f=lambda k:(c_:=k,k.save(),k.translate(980,890),k.scale(2.1,2.1),kind(k,{**P0,**dict(sp=((0.,-120.),(0.,-150.),(0.,-196.),(0.,-222.)),hd=(0.,-284.),al=((-70.,-210.),(-130.,-240.)),ar=((70.,-210.),(130.,-250.)),pl='offen',pr='offen',wl=-2.9,wr=-.3,ll=((-40.,-70.),(-76.,-30.)),lr=((40.,-70.),(80.,-34.)))},10),k.restore())
        def go(c):
            sh=ruckeln(T,4,21,s=18.);c.translate(*sh)
            if T>=4: himmel(c,t,(1330,330,170));G=Pic(c);G.fill(R4(0,840,1920,300),'#3E2486')
            if T>=11: V=Ro([(0,dict(J=0.,lid=(.4,.4),an=1.,px=.9,py=.0)),(18,dict(J=0.,lid=(.1,.1),an=1.,px=.0,py=.6),2,'snap')],x=lambda T:bahn(T,(11,1400.),(16,756.,'soft'),(30,756.)),y=300.+640*2.2,sc=2.2,zwei=1);fi(c,V,T,8.)
            c.saveLayer(None,None);G=Pic(c);G.fill(R4(-60,-60,2060,1220),'#7A5E42');[G.line([(x,-60),(x,1160)],7.,'#8A6C4C',(1,1),sm=False) for x in range(-40,2000,44)];[G.line([(-60,y),(1990,y)],10.,'#5E4630',(1,1),sm=False) for y in(150,980)]
            if T>=4:
                nur(lambda:f(c),'#E2CFAF',18.);k=skia.Paint(BlendMode=skia.BlendMode.kDstOut);c.saveLayer(None,k);nur(lambda:f(c),'#000000',4.);c.restore();c.restore()
            else: c.restore();T>=2 and klatsch(c,980,540,T-2,200.,12,'#E2CFAF')
            G=Kl(c,5.)
            for i in range(9): R=random.Random(i);a=R.uniform(0,6.28);d=(T-4)*R.uniform(26,60);x,y=980+cos(a)*(160+d),500+sin(a)*(160+d)+max(0,T-4)**2*1.6;4<=T<26 and kleb(c,lambda:G.group([(poly([polar((x,y),a+k*1.6+T*.3,R.uniform(16,44)) for k in range(4)]),KAR)],lw=4.),1.,al=.2)
            if 4<=T<15: u=T-4;S=Pip([(0,dict(WEH,haar=1.,ya=-.4))],x=980.-u*70,y=1000.+u*34,sc=1.9+u*.34);dreher(c,S,T,-u*.32,190.,9.)
        return board(go)
    if t<248:                                                    # up
        T=t-214;Z=[(0,(760,980),2.),(4,(440,930),1.7),(10,(1400,800),1.35),(16,(640,650),1.02),(22,(1190,530),.78),(28,(830,430),.58),(33,(960,260),.42)];i=max(j for j,z in enumerate(Z) if z[0]<=T);j=min(i+1,len(Z)-1);a,b=Z[i],Z[j];u=lin(a[0],b[0],T) if j>i else 1.;p=lin2(a[1],b[1],u);p=(p[0],p[1]-60*sin(pi*u)*(i>0));sc=lerp(a[2],b[2],u);fl=1 if b[1][0]>=a[1][0] else -1;ab_=T-a[0]<2 and i>0
        S=Pip([(0,dict(DUCKK,hinten=0,mu='zaehne') if ab_ or T<4 else dict(FALLK,ya=.8,py=-.8,sp=((-10.,-150.),(-4.,-180.),(14.,-224.),(24.,-248.)),hd=(36.,-306.),al=((-60.,-210.),(-100.,-180.)),ar=((70.,-250.),(104.,-310.)),wr=-1.2,ll=((-40.,-110.),(-80.,-60.)),fl=.7,lr=((20.,-120.),(-20.,-60.)),fr=.6,mu='grins',haar=.6))],x=p[0],y=p[1],sc=sc,face=fl if not ab_ else -fl,zwei=1)
        def go(c):
            sh=ruckeln(T,4,10,16,22,s=8.);c.translate(*sh);schlucht(c,t);fi(c,S,T,7.*min(1.,sc),fed=0. if T>=2 else -1.,fh=.45 if ab_ else 1.3,wisch=0.);2<=T<5 and klatsch(c,p[0],p[1]-20,T-2,130.,10);[klatsch(c,z[1][0]+(60 if z[1][0]>960 else -60),z[1][1]-60*z[2],T-z[0],90.*z[2],8) for z in Z[1:]]
            # he's too late, twice
            for h,sg,yy in((9,-1,900),(15,1,820),(21,-1,700)):
                if h-3<=T<h+6: v=EASE['hau'](lin(h-3,h,T))-1.4*lin(h+2,h+6,T);W=(960+sg*(980-520*v),yy+120*(1-v));G=Kl(c,6.);kleb(c,lambda:(klauen(G,W,pi/2*(1+sg)+(.5*sg),2.6,1.2,sg),G.group([(tube([(960+sg*1300,yy+420),lin2((960+sg*1300,yy+420),W,.94)],[84,62]),MAN)],[(tube([(960+sg*1300,yy+470),add(lin2((960+sg*1300,yy+420),W,.94),(0,34))],[50,34]),MAND)])),10.)
        return board(go)
    if t<264:                                                    # and down
        T=t-248
        def go(c):
            if T<7: himmel(c,t,(960,330,320));S=Pip([(0,dict(SPRP,ya=.2,py=.8,ll=((-36.,-130.),(-34.,-70.)),lr=((40.,-130.),(38.,-70.)),fl=0.,fr=0.,al=((-60.,-250.),(-104.,-310.)),ar=((70.,-250.),(110.,-310.)),wr=-1.,sp=((0.,-170.),(0.,-200.),(0.,-244.),(0.,-268.)),hd=(0.,-326.)))],x=960.,y=860.+T*T*6,sc=1.5+T*.22);striche(c,t,-pi/2,14);fi(c,S,T,9.,fed=.2,fh=1.5);return
            u=T-7;sh=ruckeln(T,7,s=22.);flach(c,t,*(('#1A7FA8','#35C9E8') if u<4 else ('#3E2486','#4E30A0')),960,520);c.translate(*sh);k=.62 if u<3 else 1.+.12*sin((u-3)*1.7)*math.exp(-(u-3)*.3);by=520+(1-k)*300
            V=Ro([(0,dict(J=1.4 if u<4 else .4,lid=(-.2,-.2) if u<4 else (.7,.7),an=-.4,pu=.5,ya=.5,sp=((0.,-330.),(4.,-400.),(14.,-500.),(30.,-520.-46*k)),hd=(60.,-540.-100*k)))],x=900.,y=1500.,sc=1.6);x,y=V.welt(T,(60,-540-100*k));c.save();c.translate(x,y+104*1.6);c.scale(1+(1-k)*.6,k);c.translate(-x,-y-104*1.6);fi(c,V,T,10.);c.restore()
            yy=y+104*1.6-208*1.6*k;S=Pip([(0,dict(DUCKK if u<3 else SPRP,mu='schrei'))],x=x,y=yy-(62*1.5*(.4 if u<3 else 1.4))-max(0,u-2)**2*26,sc=1.5,zwei=1);fi(c,S,T,8.,fed=.3,fh=.4 if u<3 else 1.5);u<2 and zack(c,x,yy,210+60*u,T);klatsch(c,x,yy,u-1,330.,13,w=16.)
        return board(go)
    if t<308:                                                    # him, him, him, him
        T=t-264;VS=[(10,'augeb'),(10,'auger'),(7,'tritt'),(6,'krall'),(5,'tritt2'),(6,'riss')];a=0
        for d,n in VS:
            if T<a+d: break
            a+=d
        u=T-a
        def go(c):
            bb=lambda x=900,y=600:flach(c,t,'#1A7FA8','#2496BE',x,y);rr_=lambda x=1000,y=600:flach(c,t,'#8E1838','#B0284A',x,y);sh=ruckeln(u,3,s=12.)
            if n=='augeb': bb();S=Pip([(0,dict(ya=.85,mu='gerade',an=.3,px=.5)),(3,dict(ya=.85,mu='zaehne',an=1.,px=.7,lid=(.24,.24)),3,'snap')],x=960-12*4.2,y=560+292*4.2,sc=4.2);fi(c,S,u,8.)
            elif n=='auger': rr_();V=Ro([(0,dict(lid=(.6,.6),an=.6,px=.5)),(3,dict(lid=(.26,.26),an=1.2,px=.7,J=.9),3,'snap')],x=1010+96*2.9,y=560+640*2.9,sc=2.9,face=-1);fi(c,V,u,10.)
            elif n in('tritt','tritt2'):
                f=1 if n=='tritt' else -1;bb();c.translate(960,540);c.scale(f,1);c.translate(-960,-540);c.translate(*sh);S=Pip([(0,dict(SPRP,ll=((-30.,-110.),(-60.,-70.)),lr=((30.,-150.),(10.,-100.)))),(2,dict(SPRP,sp=((0.,-150.),(-20.,-176.),(-50.,-214.),(-62.,-236.)),hd=(-74.,-294.),ti=-.2,ll=((-30.,-110.),(-50.,-70.)),fl=.4,lr=((70.,-170.),(140.,-180.)),fr=-pi/2,al=((-80.,-190.),(-120.,-160.)),ar=((-10.,-250.),(30.,-290.)),wr=-1.),2,'snap')],x=700.,y=1040.,sc=2.1,zwei=1);fi(c,S,u,8.,fed=.55,fh=.5 if u<3 else 1.6);w=S.welt(u,tuple(S.at(u)['lr'][1]))
                if u>=3: V=Ro([(0,dict(RT))],x=1480.+(u-3)*24,y=1450.,sc=1.5,face=-1);fi(c,V,u,10.,ti=-.9);zack(c,w[0]+190,w[1],150+40*(u-3),u) if u<5 else klatsch(c,w[0]+190,w[1],u-5,220.,11,w=14.)
            elif n=='krall':
                rr_();c.translate(*sh);V=Ro([(0,dict(RW)),(2,dict(RP,wr=.1),2,'snap')],x=1420.,y=1500.,sc=1.7,face=-1,zwei=1);S=Pip([(0,dict(AUSH,sp=((20.,-112.),(0.,-140.),(-50.,-170.),(-70.,-186.)),hd=(-116.,-220.),ti=-.9,mu='o',lid=(-.2,-.2),py=-.6,al=((-90.,-140.),(-120.,-90.)),pl='offen',ar=((-30.,-200.),(10.,-240.)),pr='offen'))],x=700.,y=1160.,sc=2.0);fi(c,S,u,8.,fed=.7,fh=.6);fi(c,V,u,10.);G=Pic(c);u>=2 and [G.line([(1120,470+k*40),(700,400+k*44),(320,470+k*50)],15-u*2,'#FFFFFF',(.8,.1),.9) for k in(-1,0,1)]
            else:
                rr_(960,760);c.translate(*sh);z=u;G=Kl(c,6.);[(kleb(c,lambda:band(G,[(1960,200+sg*90),(1500,480+sg*60),(960+sg*230+60+z*z*9,860-z*z*8)],52),9.)) for sg in(-1,1)]
                S=Pip([(0,dict(P0,ll=((-60.,-76.),(-78.,-40.)),lr=((40.,-76.),(60.,-40.))))],x=980.,y=820.,sc=3.1);fi(c,S,u,8.)
                for sg in(-1,1): blatt(c,lambda:(c.save(),c.translate(0,-40),feder(Kl(c),t,0,.9),c.restore()),960+sg*230+z*z*9,900-z*z*8,z*.12*sg,z*.35,2.7,8.)
                klatsch(c,960,860,u,420.,12,w=16.)
        return board(go)
    T=t-308                                                      # two left
    def go(c): c.clear(col('#5E2080'));punkte(c,-20,-20,1940,1100,'#742C9A',1.,40,4.,12.);z=1.12+.004*T;c.translate(960,540);c.scale(z,z);c.translate(-960,-540);album(c,960,520,1.12,(0,1) if T<4 else (0,1,2),t);px,py=960-275*1.12,520+165*1.12;T>=4 and blatt(c,lambda:[(c.save(),c.translate(u,-46),c.scale(1.2,1.2),feder(Kl(c)),c.restore()) for u in(-52,52)],px-(T-4)*50,py+(T-4)*14,-(T-4)*.12,(T-4)*.4,1.1,7.)
    return board(go)

# ================================================================== 4  it's where he's ticklish (0-206)
FLUG=dict(sp=((-40.,-150.),(-10.,-174.),(30.,-206.),(50.,-224.)),hd=(76.,-276.),ti=.1,ya=.8,ll=((-70.,-120.),(-116.,-96.)),lr=((-50.,-100.),(-92.,-66.)),fl=1.3,fr=1.2,ar=((90.,-200.),(150.,-214.)),pr='faust',wr=-.1,al=((-10.,-160.),(60.,-140.)),pl='faust',wl=.2,vl=1,mu='zaehne',an=.6,haar=1.,lid=(.1,.1))
def hund_platt(c,x,y,s,t,a=0.):
    """with two strips across. only the eyes still move"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Kl(c,4.4);kleb(c,lambda:(c.save(),c.translate(0,50),hund(c,0,0,1.,t,dict(px=sin(t*.7),py=.3,ohr=.0,lid=0.)),c.restore()),6.)
    for P in([(-110,-52),(10,-20),(120,16)],[(-104,22),(0,-24),(116,-66)]): kleb(c,lambda:band(G,P,24),5.)
    c.restore()
def fuss(c,x,y,s,t,eck=.6,a=0.):
    """his shoe, and the bit that never held"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Kl(c,5.2/s**.5);kleb(c,lambda:(G.group([(tube([(-30,-420),(-8,-160),(0,-20)],[30,24,20]),'#5A2A6E')],[(tube([(-50,-420),(-24,-160),(-14,-10)],[16,12,10]),'#3E1C52')]),G.group([(blob([(-30,-34),(-34,16,0),(88,16,0),(100,0),(70,-14),(20,-22),(10,-40)]),MAN)],[(R4(-50,2,180,24),MAND)])),6.);ecke(G,92,4,.75-.5*max(0,eck-1),40*eck);c.restore()
def dach3(c,K,x0,x1,h,z0,z1,cl=KAR,b=1):
    quader(c,K,x0,x1,-40.,h,z0,z1,cl,3.,KARL,(.10,.30,.4),KARD)
    if K.tief(((x0+x1)/2,h,(z0+z1)/2))>4: [strich(c,K,(lerp(x0,x1,u),h+.02,z0),(lerp(x0,x1,u),h+.02,z1),.09,KARD,.6) for u in(.17,.33,.5,.67,.83)]
def luft(c,t,X,mond=None,y=0.):
    """up there. the roofs are down there, all brown"""
    himmel(c,t,mond);ferne(c,X*.3);c.save();c.translate(0,-y);c.scale(.62,.62);k0=int(X//430)-1;[haus(c,k%6,k*430-X,2160,1) for k in range(k0,k0+9)];c.restore()
def b2(t):
    if t<52:
        if t<11:                                                 # there's still somebody
            def go(c): sh=ruckeln(t,5,s=6.);buehne(c,t,330.,1.5,700.,sh);S=Pip([(0,dict(RUT,mu='o',py=-.4))],x=140.,y=BO,sc=.62);V=Ro([(0,dict(RG,J=.6)),(4,dict(RW),4,'snap')],x=520.,y=BO,sc=.74,face=-1,rr=104.);fi(c,V,t,8.);fi(c,S,t,7.);u=lin(3,11,t);u>0 and kleb(c,lambda:hund(c,lerp(-330,330,u),BO+16-190*sin(pi*u),.66,t,dict(lauf=t*.12,auf=1.,an=1.,ohr=.8,ti=-.1)),6.)
            return board(go)
        if t<28:                                                 # right there
            T=t-11;b=T>=4;zieh=EASE['soft'](lin(5,15,T));w=.05*sin(T*2.8)*b
            def go(c):
                sh=ruckeln(T,4,s=8.);c.clear(col('#8E6AD8'));punkte(c,-20,-20,1940,1100,'#9E7CE4',1.,40,4.,8.);Pic(c).fill(R4(-20,800,1960,320),'#3E2486');Pic(c).fill(R4(-20,800,1960,14),'#C9B0FF');c.translate(*sh);c.translate(1920,0);c.scale(-1,1);e=.6+1.*zieh;fuss(c,700,860,4.,t,e,-.04*zieh+w*.3);k=(700+4*(92-20*e),864-4*26*e)
                x=lerp(1900,k[0]+232,EASE['snap'](lin(0,4,T)))+60*zieh;kleb(c,lambda:hund(c,x+12*sin(T*2.8)*b,884-10*zieh,2.7,t,dict(lauf=T*.2 if not b else None,kopf=(6.,62.-14*zieh) if b else (0.,0.),auf=1. if not b else .25,an=1.,ohr=-.4 if b else 1.,ti=.06+.1*zieh+w,px=.7,py=.2),-1),9.);4<=T<10 and klatsch(c,k[0]+30,k[1]-20,T-4,150.,10,w=12.)
            return board(go)
        if t<36:
            T=t-28;V=Ro([(0,dict(RSCH,hs=1.15))],x=1000.+14*sin(T*2.9),y=540+610*2.1,sc=2.1,face=-1)
            def go(c): flach(c,t,'#5A2E96','#7A46C0',960,520);fi(c,V,T,10.,rr=104.);klatsch(c,960,460,T%8,430.,14,w=16.)
            return board(go)
        T=t-36                                                   # and that was that
        def go(c):
            sh=ruckeln(T,6,s=12.);buehne(c,t,330.,1.5,700.,sh);S=Pip([(0,dict(RUT,mu='o',ya=.9)),(8,dict(RUT,mu='schrei',an=-.4,ya=.9,ar=((-30.,-90.),(30.,-110.)),wr=-.2,lid=(-.2,-.2)),3,'snap')],x=60.,y=BO,sc=.62);V=Ro([(0,dict(RW,J=.2,lr=((110.,-230.),(200.,-200.)),fr=-.3)),(2,dict(RP,J=1.,ti=.3),3,'snap'),(9,dict(RL,J=0.,lid=(.45,.45),px=.8),4,'pop')],x=560.,y=BO,sc=.74,face=-1,rr=104.);a,b=(430,BO-20),(276,BO-150);u=EASE['snap'](lin(1,6,T));p=lin2(a,b,u)
            if T<6: kleb(c,lambda:hund(c,p[0],p[1]+50,.66,t,dict(auf=1.,ohr=1.2,ti=-T*.5)),6.)
            else: hund_platt(c,p[0],p[1],.8,t,-.25)
            fi(c,V,T,8.,eck=1.1);fi(c,S,T,7.);G=Kl(c,4.4);v=V.at(T);m=V.welt(T,add(tuple(v['hd']),rot((100,14),float(v['ti']))));T>=2 and T<8 and kleb(c,lambda:band(G,[m,add(lin2(m,p,.5),(0,-26)),p],20),6.);T>=6 and klatsch(c,*p,T-6,110.,11)
        return board(go)
    if t<74:                                                     # right then. both
        T=t-52;S=Pip([(0,dict(ya=.5,mu='traurig',an=-.4,lid=(.0,.0))),(5,dict(ya=.7,mu='zaehne',an=1.,lid=(.2,.2)),2,'snap'),(8,dict(ya=.7,mu='zaehne',an=1.,lid=(.2,.2),al=((-20.,-210.),(-50.,-200.)),wl=2.8,ar=((40.,-200.),(-20.,-210.)),wr=2.8,pr='griff'),3,'hau'),(12,dict(ya=.7,mu='schrei',an=1.,lid=(.15,.15),vl=1,al=((60.,-190.),(120.,-210.)),wl=0.,ar=((-40.,-200.),(-96.,-250.)),wr=-2.2,sp=((0.,-108.),(0.,-140.),(-4.,-184.),(-6.,-210.)),hd=(-4.,-272.),ll=((-50.,-70.),(-70.,-20.)),lr=((44.,-66.),(66.,-20.)),haar=.8),2,'snap')],x=930.,y=lambda T:lerp(1720.,1000.,EASE['snap'](lin(11,14,T))),sc=lambda T:lerp(4.6,2.5,EASE['snap'](lin(11,14,T))),zwei=1)
        def go(c):
            sh=ruckeln(T,12,15,s=16.);flach(c,t,*(('#3E2486','#4A2C98') if T<12 else ('#1A7FA8','#35C9E8') if T<16 else ('#D08A26','#FFD93B')),940,520);c.translate(*sh);w=EASE['pop'](lin(15,20,T));fi(c,S,T,9.,flg=0. if T>=15 else -1.,sch=0. if T>=12 else -1.,fz=lerp(-1.4,1.,w)+.15*sin(T));12<=T<14 and zack(c,1230,480,300+80*(T-12),T);15<=T<17 and zack(c,800,500,320+80*(T-15),T);klatsch(c,960,520,T-14,430.,13,w=16.);klatsch(c,860,500,T-17,470.,14,w=16.)
        return board(go)
    if t<112:                                                    # over the roofs
        T=t-74;X=T*30.;fl=.55*sin(T*.9)
        def go(c):
            himmel(c,t,(1450-T*1.6,250,130));ferne(c,X*.7);sw=sin(T*.16-.4);bx,by=1180+60*sin(T*.1),380+50*sin(T*.21)
            c.save();c.translate(960,0);c.scale(.8,.8);c.translate(-960,330);X_=X*1.15;k0=int(X_//430)-2;[haus(c,k%6,k*430-X_,1160,1) for k in range(k0,k0+8)];c.restore()
            # he swings. it's a very good tongue
            an=(bx-560-T*2,-60) if T<19 else (bx-300,-60);ph=(T%19)/19.;a=lerp(1.05,-.55,EASE['soft'](ph));L=560;p=(an[0]-sin(a)*L-60,an[1]+cos(a)*L+60);V=Ro([(0,dict(RG,sp=((0.,-300.),(20.,-366.),(66.,-448.),(96.,-496.)),hd=(140.,-556.),ti=-.4,J=.5,ll=((-60.,-200.),(-140.,-160.)),lr=((60.,-220.),(20.,-130.)),fl=.9,fr=.6,ar=((180.,-460.),(270.,-470.)),wr=-.2,al=((-80.,-420.),(-150.,-350.))))],x=0.,y=0.,sc=.72,zwei=1);G=Kl(c,4.4);c.save();c.translate(p[0],p[1]+250);c.rotate(math.degrees(a*.55));m=(140*.72+66,-556*.72);R_=skia.Matrix();c.restore()
            q=(p[0]+cos(a*.55)*m[0]-sin(a*.55)*m[1],p[1]+250+sin(a*.55)*m[0]+cos(a*.55)*m[1]);kleb(c,lambda:band(G,[q,add(lin2(q,an,.5),(0,8)),an],22),7.);c.save();c.translate(p[0],p[1]+250);c.rotate(math.degrees(a*.55));fi(c,V,T,9.,rr=112.,fau=.3,dreh=-T*.1);c.restore()
            S=Pip([(0,FLUG),(20,dict(FLUG,ya=-.6,px=-.6,mu='o',lid=(-.1,-.1),hd=(56.,-286.),ti=-.05),4,'pop'),(28,dict(FLUG,ti=.2),4,'pop')],x=bx-40,y=by+260,sc=1.05,zwei=1);fi(c,S,T,8.,flg=.15+T*.006,fz=fl,sch=.1+T*.006,al=((-10.,-160.),(40.,-130.)));striche(c,t,0,10,al=.4,v=190)
        return board(go)
    if t<142:                                                    # and between them
        T=t-112;Z0=T*1.5;ro=.42*sin(T*.21);K=Kam((3.4*sin(T*.21-.5),20.+1.2*sin(T*.3),Z0),(2.2*sin(T*.21+.3),17.5,Z0+16),900.,ro*.6)
        def go(c):
            himmel(c,t,(960-sin(T*.21)*260,330,190));G=Pic(c);y=K.p((0,-40,400))[1];L=[]
            c.save();c.rotate(math.degrees(ro*.6),960,540);G.fill(R4(-500,640,2900,1000),'#3E2486');c.restore()
            for k in range(int(Z0//9)+8,int(Z0//9)-2,-1):
                R=random.Random(k*3);z=k*9.
                for sg in(-1,1): w0=5.5+R.uniform(0,2.4);h=R.uniform(12,24);dach3(c,K,*sorted((sg*w0,sg*(w0+11))),h,z,z+7.6)
            # tape from behind. it's quicker
            for i,(h,x,yy) in enumerate(((3,-2.4,16.),(9,2.8,18.),(15,-1.,20.5),(21,2.2,15.),(25,-2.6,18.))):
                if h<=T<h+6: d=(T-h)/6.;a=(x*1.5,yy+1.4,Z0+2.6);b=(x,yy-1.5,Z0+5+34*d);P=[K.p(tuple(lerp(a[j],b[j],u) for j in range(3))) for u in(0.,.12,.4,1.)];W_=[min(46.,.17*K.mass(tuple(lerp(a[j],b[j],u) for j in range(3)))) for u in(0.,.12,.4,1.)];v_=(P[0][0]-P[-1][0],P[0][1]-P[-1][1]);l_=max(1.,math.hypot(*v_));P=[(P[0][0]+v_[0]/l_*2000,P[0][1]+v_[1]/l_*2000)]+P;W_=[W_[0]*1.5]+W_;G=Kl(c,4.);kleb(c,lambda:G.group([(tube(P,W_,False),TAN)],[(tube([add(p,(0,w*.4)) for p,w in zip(P,W_)],[w*.34 for w in W_],False),TAND)]),6.)
            bx,by=960+330*sin(T*.21+.5),560+110*sin(T*.33);S=Pip([(0,dict(FLUG,hinten=1,sp=((0.,-150.),(0.,-176.),(0.,-218.),(0.,-240.)),hd=(0.,-296.),ti=0.,al=((-50.,-250.),(-60.,-310.)),wl=-1.6,ar=((56.,-250.),(66.,-310.)),wr=-1.6,ll=((-20.,-100.),(-26.,-40.)),lr=((20.,-100.),(26.,-40.)),fl=1.2,fr=1.2))],x=0.,y=0.,sc=1.05);c.save();c.translate(bx,by);c.rotate(math.degrees(.75*cos(T*.21+.5)));c.translate(0,180);fi(c,S,T,8.,flg=.4+T*.012,fz=.6*sin(T*.9),wisch=0.);c.restore();striche(c,t,pi/2,8,al=.35)
        return board(go)
    if t<160:                                                    # one more on the nose
        T=t-142;hit=9;V=Ro([(0,dict(RG,J=1.4,an=1.,ar=((180.,-460.),(260.,-520.)),wr=-.6,al=((-100.,-440.),(-190.,-500.)),wl=-2.4,ll=((-60.,-200.),(-140.,-160.)),lr=((60.,-220.),(100.,-130.)),fl=.9)),(hit,dict(RT,lid=(1.,1.)),2,'snap'),(hit+7,dict(RT,lid=(.7,.7),J=.2),3,'pop')],x=lambda T:bahn(T,(0,1380.),(hit,1050.,'in'),(hit+3,1330.,'snap'),(22,1420.)),y=lambda T:bahn(T,(0,900.),(hit,1330.,'in'),(22,1360.)),sc=lambda T:bahn(T,(0,.5),(hit,1.5,'in'),(22,1.45)),face=-1,zwei=1);S=Pip([(0,dict(FALLK,ya=.1,mu='o',px=.4,ti=-.1)),(4,dict(SPRP,ya=-.3,px=-.4,py=-.3,mu='zaehne',an=1.,vl=1,al=((-20.,-190.),(-70.,-160.))),3,'pop'),(hit-1,dict(SPRP,vl=1,al=((70.,-220.),(130.,-250.)),ar=((-30.,-200.),(-70.,-190.)),wr=2.8,mu='schrei',an=1.),2,'snap')],x=lambda T:bahn(T,(0,900.),(hit,640.,'soft'),(22,560.)),y=lambda T:900.-40*sin(T*.3),sc=1.6,zwei=1)
        def go(c):
            sh=ruckeln(T,hit,s=20.);flach(c,t,'#1A7FA8','#35C9E8',960,520) if hit<=T<hit+4 else luft(c,t,T*26+900,(1000,330,240));c.translate(*sh);fi(c,V,T,9.,rr=112.,fau=.5,ti=V.at(T)['ti'] if T<hit else (T-hit)*.9 if T<hit+8 else 0.,**(dict(hd=(-70.,-600.)) if T>=hit else {}));fi(c,S,T,9.,flg=.8,sch=.7+.3*lin(12,18,T),fz=.6*sin(T*.9));p=(1000,520);hit<=T<hit+2 and zack(c,*p,280+80*(T-hit),T);klatsch(c,*p,T-hit-1,430.,14,w=17.)
        return board(go)
    if t<186:                                                    # no wings
        T=t-160;st=(4,9);ab1,ab2=lin(4,10,T),lin(10,16,T)
        S=Pip([(0,dict(FALLK,ya=.3,mu='zaehne',an=.7,vl=1,al=((60.,-210.),(110.,-230.)),wl=0.)),(4,dict(WEH,mu='schrei',lid=(-.1,-.1),vl=1),2,'snap'),(11,dict(FALLK,ya=-.3,mu='o'),2,'snap'),(16,dict(FALLK,ya=0.,py=1.,mu='gerade',lid=(-.1,-.1)),2,'snap'),(20,dict(FALLK,mu='schrei'),2,'snap')],x=760.,y=lambda T:820.+max(0,T-20)**2*24,sc=1.4,zwei=1)
        def go(c):
            luft(c,t,1600+T*14,(1500,230,120),max(0,T-20)**2*2);sh=ruckeln(T,4,10,s=10.);c.translate(*sh);q=(1990,300);G=Kl(c,5.);fi(c,S,T,8.,flg=1. if T<10 else -1.,sch=1. if T<4 else -1.,fz=.6*sin(T*.9))
            for h,f,p0,sc in((4,lambda:schild(Kl(c),t),(930,500),1.3),(10,lambda:[fluegel(Kl(c),t,0,sg,.4) for sg in(-1,1)],(740,540),1.2)):
                if h-3<=T<h: u=lin(h-3,h,T);b=lin2(q,p0,u);kleb(c,lambda:band(G,[q,add(lin2(q,b,.5),(0,-20)),b],34),8.)
                elif h<=T<h+9: u=EASE['in'](lin(h,h+8,T));b=lin2(p0,(2160,240),u);kleb(c,lambda:band(G,[q,add(lin2(q,b,.5),(0,10)),b],34),8.);blatt(c,f,b[0],b[1],(T-h)*.3,(T-h)*.45,sc,9.);klatsch(c,*p0,T-h,170.,11,w=12.)
            T>=20 and striche(c,-t,pi/2,12)
        return board(go)
    T=t-186                                                      # that's what an empty one looks like
    def go(c):
        c.clear(col('#3E2486'));punkte(c,-20,-20,1940,1100,'#4A2C98',1.,40,4.,12.);sh=ruckeln(T,3,s=9.);c.translate(*sh);z=1.02+.006*T;c.translate(960,540);c.scale(z,z);c.translate(-960,-540);album(c,960,520+max(0,3-T)*-200,1.12,(0,1,2,3,4),t,a=.02*sin(T*1.6)*math.exp(-max(0,T-3)*.3));staub(c,960,960,(T-3)/9.,150.,4)
    return board(go)

# ================================================================== 5  and the light (0-128)
VOLL=dict(fau=.0,sch=.0,flg=.0,rr=126.)
def nacht(c,a,cl='#0A0620'):
    if a>.01: c.save();c.resetMatrix();Pic(c).fill(R4(-300,-300,2600,1800),cl,a);c.restore()
def auge(c,p,s,lid=0.,px=0.,py=0.,pu=1.,al=1.):
    """all one still sees of him"""
    G=Pic(c);c.save();c.translate(*p);c.scale(s,s)
    if al<1: k=skia.Paint();k.setAlphaf(al);c.saveLayer(None,k)
    E=blob([(-46,0),(-32,-32),(0,-46),(32,-32),(46,0),(32,32),(0,46),(-32,32)]);c.save();c.clipPath(E,True);yy=-52+lid*104;c.clipRect(skia.Rect.MakeLTRB(-60,yy,60,60),skia.ClipOp.kIntersect,True);G.fill(ell(0,0,50,50),'#7A1030',.8);u,v=px*18,py*16;G.fill(ell(u,v,27*pu,27*pu),'#FFE14D');G.fill(ell(u,v,17*pu,17*pu),'#FF7A2E');G.fill(ell(u,v,6.5*pu,15*pu),TK);G.fill(ell(u-7*pu,v-8*pu,4.6*pu,4.6*pu),'#FFFFFF');c.restore();al<1 and c.restore();c.restore()
def augort(V,T): q=V.at(T);return V.welt(T,add(tuple(q['hd']),rot((float(q['ya'])*14*.6,0),float(q['ti']))))
def c1(t):
    if t<48:                                                     # there was one thing left
        ab_=EASE['in'](lin(19,34,t));r_=235.;P0_=(1240.,350.);A_=pi+.25;d=lerp(r_*1.05,-r_*1.2,ab_);pc=(P0_[0]+cos(A_)*r_,P0_[1]+sin(A_)*r_);h=riss(pc,P0_,A_,d);X0,Y0,S0=760.,1080.,1.12;W=((h[0]-X0)/S0,(h[1]-Y0)/S0);W=(min(W[0],430.),W[1]) if t<35 else (260.,-560.)
        V=Ro([(0,dict(RSCH,J=.4,lid=(.2,.2),an=.7,**VOLL)),(5,dict(RG,J=.2,**VOLL),3,'snap'),(10,dict(RL,**VOLL,J=1.2),4,'pop'),(36,dict(RG,J=.1,lid=(.4,.4),px=.2,py=.9,hd=(120.,-600.),sp=R0['sp'],**VOLL),5,'soft')],x=X0,y=lambda t:Y0-max(0,5-t)*210,sc=S0,zwei=1);S=Pip([(0,dict(SITZK,hinten=1,ll=((-26.,-70.),(-30.,-20.)),lr=((26.,-70.),(30.,-20.)),sp=((-6.,-116.),(-10.,-146.),(-22.,-188.),(-28.,-212.)),hd=(-30.,-270.),ti=-.08,al=((-70.,-170.),(-90.,-130.)),ar=((40.,-170.),(60.,-130.)))),(20,dict(SITZK,hinten=1,ll=((-26.,-70.),(-40.,-20.)),lr=((26.,-70.),(20.,-20.)),sp=((-6.,-116.),(-10.,-146.),(-22.,-188.),(-28.,-212.)),hd=(-20.,-270.),ti=.10,al=((-70.,-170.),(-90.,-130.)),pl='offen',ar=((40.,-170.),(60.,-130.)),pr='offen'),4,'pop')],x=1640.,y=1160.,sc=1.35);dk=lin(26,38,t)
        def go(c):
            himmel(c,t,None,.92*dk);waende(Pic(c),.75*dk);f=lambda:mond_f(c,P0_[0],P0_[1],r_);sh=ruckeln(t,5,s=14.);c.translate(*sh)
            if t<19: mond_(c,*P0_,r_)
            elif t<34: abzug(c,f,P0_,A_,d,12.)
            else: kahl(c,f,12.);u=lin(34,42,t);p=lin2((1500,330),(X0-150,520),u);u<1 and blatt(c,lambda:mond_f(c,0,0,r_),p[0],p[1]-240*sin(pi*u),u*4,pi+u*3.6,lerp(1.,.12,u))
            nacht(c,.62*dk);k=dict(ar=(add(lin2((60,-480),W,.5),(-10,60)),W),wr=atan2(W[1]+480,W[0]-60)) if 13<=t<36 else {}
            if k: u=EASE['snap'](lin(13,18,t));k=dict(ar=(lin2((120,-470),k['ar'][0],u),lin2((180,-540),W,u)),wr=k['wr'],ti=.12,hd=(60.,-610.),lid=(.3,.3),an=.9,J=.5,fau=-1.)
            fi(c,V,t,10.,fz=.3*sin(t*.5)+(.8 if t<5 else 0),rr=126.+34*EASE['pop'](lin(41,46,t)),**k);fi(c,S,t,8.,wisch=0.);nacht(c,lin(38,46,t));dk>.4 and auge(c,augort(V,t) if not k else add(augort(V,t),(0,0)),1.12,.4,.2,.9,1.,lin(36,42,t))
        return board(go)
    if t<66:                                                     # that's him
        T=t-48;lid=1. if T in(6,7) else .3 if T<8 else .05;px=(-.9 if T<4 else .9 if T<10 else -.2);py=0. if T<11 else .7
        def go(c): c.clear(col('#07041A'));u=EASE['soft'](lin(0,17,T));auge(c,(lerp(800,900,u),470-20*u),lerp(1.6,2.7,u),lid,px,py,1. if T<11 else 1.15);G=Kl(c,5.);T>=14 and kleb(c,lambda:band(G,[(900,640),(760,840),lerp(900,200,lin(14,17,T))*1. and (lerp(860,420,lin(14,17,T)),lerp(760,1300,lin(14,17,T)))],lerp(30,150,lin(14,17,T))),9.)
        return board(go)
    if t<92:                                                     # he's one too
        T=t-66;S=Pip([(0,dict(P0,ya=.6,mu='o',lid=(-.1,-.1),px=.5)),(4,dict(WEH,sp=((0.,-120.),(8.,-150.),(26.,-190.),(30.,-214.)),hd=(40.,-272.),ti=.15,ya=.4,ll=((-30.,-76.),(-60.,-20.)),lr=((30.,-76.),(30.,-20.)),lid=(1.,1.),mu='zaehne',fl=0.,fr=0.),2,'snap'),(12,dict(P0,sp=((0.,-120.),(8.,-150.),(26.,-190.),(30.,-214.)),hd=(40.,-272.),ya=-.6,px=-.9,py=.3,mu='o',lid=(-.25,-.25),pu=.8,ll=((-30.,-76.),(-60.,-20.)),lr=((30.,-76.),(30.,-20.)),ar=((60.,-160.),(84.,-120.)),pr='offen'),3,'pop')],x=930.,y=1010.,sc=1.95,zwei=1);A_=-2.55;P0_=(930.,680.);d=bahn(T,(4,330.),(20,95.,'soft'),(26,80.))+7*sin(T*2.6)*(T>5);pc=(742.,640.);q=(1990,690);h=riss(pc,P0_,A_,d) if T>=4 else pc
        def go(c):
            sh=ruckeln(T,4,s=14.);himmel(c,t,None,.92);waende(Pic(c),.75);c.translate(*sh);nacht(c,.35);G=Kl(c,5.4);f=lambda:S.draw(c,T,wisch=0.)
            kleb(c,f,8.) if T<4 else abzug(c,f,P0_,A_,d,8.);u=lin(1,4,T);b=lin2(q,h,u);T>=1 and kleb(c,lambda:band(G,[q,add(lin2(q,b,.5),(0,-40*(1-u)+8*sin(T*2.6))),b],44),8.);klatsch(c,h[0],h[1],T-4,130.,11,w=12.)
        return board(go)
    if t<104:
        T=t-92;S=Pip([(0,dict(ya=-.6,px=-.9,py=.4,mu='o',lid=(-.2,-.2),pu=.8,J=.7)),(5,dict(ya=.5,px=.8,py=1.,mu='gerade',lid=(.05,.05)),2,'snap')],x=960-10*4.4,y=560+292*4.4,sc=4.4,zwei=1)
        def go(c): flach(c,t,'#1C1238','#2A1C54',960,520);f=lambda:S.draw(c,T,wisch=0.);abzug(c,f,(960,700),-2.75,390+8*sin(T*2.6),9.,False)
        return board(go)
    if t<118:                                                    # and who's that
        T=t-104
        def go(c):
            himmel(c,t,None,.92,800.);Pic(c).fill(R4(-20,800,1960,320),'#22144E');z=1+.012*T;c.translate(960,700);c.scale(z,z);c.translate(-960,-700);c.translate(1920,0);c.scale(-1,1);fuss(c,700,860,4.,t,.95+.35*sin(T*.9),0.);nacht(c,.25);p=(1050,790);G=Pic(c);u=(T%7)/7.;R_=110*sin(pi*u) if T>=3 else 0;R_>4 and [G.fill(blob([(*polar(p,k*pi/4+T*.05,R_ if k%2==0 else R_*.22),0) for k in range(8)]),'#FFF4D0')]
        return board(go)
    T=t-118;S=Pip([(0,dict(ya=.6,px=.7,py=.9,mu='gerade')),(3,dict(ya=.6,px=.6,py=.0,mu='zaehne',an=1.1,lid=(.25,.25)),3,'pop')],x=960-10*4.4,y=560+292*4.4,sc=4.4,zwei=1)
    def go(c): flach(c,t,*(('#1C1238','#2A1C54') if T<3 else ('#1A7FA8','#2496BE')),960,520);f=lambda:S.draw(c,T,wisch=0.);abzug(c,f,(960,700),-2.75,390,9.,False) if T<2 else kleb(c,f,9.);klatsch(c,500,560,T-2,260.,10,w=14.)
    return board(go)
# ================================================================== 6  got it (0-128)
def c2(t):
    if t<16:                                                     # down there
        T=t;rn=T/11.;bx=bahn(T,(0,-260.),(9,140.,'linear') if 'linear' in EASE else (9,140.),(16,420.));S=Pip([(0,renn(0)),(9,dict(RUT,mu='schrei',an=1.),3,'snap')],x=lambda T:bx,y=BO,sc=.62,zwei=1);V=Ro([(0,dict(RG,J=1.,an=1.,**VOLL)),(5,dict(RG,sp=((0.,-300.),(30.,-360.),(90.,-420.),(130.,-450.)),hd=(190.,-480.),ti=.35,J=1.3,an=1.,ar=((200.,-360.),(280.,-260.)),wr=.7,**VOLL),3,'snap')],x=lambda T:bahn(T,(0,700.),(8,520.,'soft'),(16,500.)),y=BO,sc=.8,face=-1,zwei=1)
        def go(c):
            himmel(c,t,None,.92);sh=ruckeln(T,9,s=6.);KZ(c,1.3,lerp(200,360,lin(0,16,T))+sh[0],650+sh[1]);strasse(c,300,t,lambda x:1.,1.);nacht(c,.72,'#160C34');fi(c,V,T,8.,ll=((-90.,-190.),(-170.,-20.)),lr=((120.,-200.),(150.,-20.)),rr=150.);G=Kl(c,4.4);v=V.at(T);m=V.welt(T,add(tuple(v['hd']),rot((100,14),float(v['ti']))));fi(c,S,T,7.,**(renn(rn) if T<8 else {}));h=(bx+80,BO-150+T*6)
            if 5<=T<12: u=lin(5,8,T);b=lin2(m,(m[0]-520,BO+10),u);kleb(c,lambda:band(G,[m,b],22),6.)
            T>=9 and staub(c,bx-20,BO,(T-9)/10.,40.,3)
        return board(go)
    if t<32:                                                     # through there
        T=t-16;u=EASE['in'](lin(0,13,T));S=Pip([(0,dict(RUT,ya=.2,mu='schrei',an=1.)),(7,dict(RUT,ya=-.5,px=-.8,mu='zaehne',an=1.,al=((-150.,-110.),(-190.,-90.)),pl='griff',wl=pi),3,'snap')],x=lambda T:lerp(930,1130,EASE['in'](lin(0,13,T))),y=lambda T:lerp(790,1060,EASE['in'](lin(0,13,T))),sc=lambda T:lerp(.4,1.85,EASE['in'](lin(0,13,T))),zwei=1)
        def go(c):
            himmel(c,t,None,.92,760.);G=Pic(c);G.fill(R4(-20,760,1960,400),'#2A1862');[G.fill(poly([(960+k*60,760),(960+k*60+14,760),(960+k*420+90,1120),(960+k*420,1120)]),'#3A2478',.8) for k in range(-3,4)];sh=ruckeln(T,11,s=12.);c.translate(*sh);z=T<13 and T>=0;u_=S.x(T),S.y(T)
            fuss(c,1560,900,3.7,t,0.,.03);T<9 and fi(c,S,T,8.*max(.5,S.sc(T)/1.85));fuss(c,330,930,4.1,t,.9+(1.3*lin(11,15,T)),-.02);T>=9 and fi(c,S,T,8.);staub(c,S.x(T)-120,S.y(T),(T%7)/7.,60.*S.sc(T),4);klatsch(c,740,930,T-11,170.,11,w=13.);nacht(c,.16)
        return board(go)
    if t<92:                                                     # RRRRR
        T=t-32;X0,Y0,S0=900.,1010.,1.12;A_=pi-.35;P0_=(900.,630.);pc=(628.,990.);los=26;flat=T>=los;d=bahn(T,(0,374.),(14,300.),(22,240.),(los,236.),(46,-470.,'in'));h=riss(pc,P0_,A_,d)
        HOCH=dict(sp=((0.,-320.),(4.,-390.),(10.,-490.),(20.,-552.)),ll=((-70.,-180.),(-120.,-20.)),lr=((110.,-190.),(150.,-20.)),ar=((130.,-540.),(140.,-640.)),wr=-1.5,al=((-100.,-460.),(-160.,-540.)),wl=-2.2,**VOLL)
        V=Ro([(0,dict(HOCH,hd=(40.,-630.),J=.8,lid=(.2,.2),an=1.)),(5,dict(HOCH,hd=(60.,-590.),ti=.5,J=.4,lid=(-.3,-.3),py=1.,px=-.3,pu=.6,an=-.5),2,'snap'),(los-2,dict(RSCH,ar=((130.,-540.),(140.,-640.)),wr=-1.5,lr=((110.,-190.),(150.,-20.)),**VOLL),3,'snap')],x=X0,y=Y0,sc=S0,face=-1,zwei=1)
        S=Pip([(0,dict(ZUG,mu='zaehne')),(5,dict(ZUG,mu='grins',ya=.85,lid=(.15,.15))),(10,dict(ZUG,mu='zaehne',lid=(.7,.7)),3,'pop')],x=lambda T:h[0]+60,y=Y0+16,sc=1.12,face=-1,zwei=1)
        if 14<=T<20:                                             # him. and him
            if T<17:
                def go(c): flach(c,t,'#1A7FA8','#35C9E8',960,520);W=Pip([(0,dict(ya=-.7,mu='grins',an=1.,lid=(.15,.15),px=-.6,py=-.4))],x=990.,y=560+292*4.4,sc=4.4);fi(c,W,T,9.)
            else:
                def go(c): flach(c,t,'#8E1838','#B0284A',960,520);W=Ro([(0,dict(lid=(-.3,-.3),pu=.5,px=.5,py=.6,J=1.3,an=-.6))],x=1010+96*2.9+8*sin(T*3),y=560+640*2.9,sc=2.9,face=-1);fi(c,W,T,10.)
            return board(go)
        if T>=46:                                                # and the last bit
            u=T-46;e=(-.35);D=lerp(330,-330,EASE['in'](lin(0,10,u)))
            def go(c):
                flach(c,t,'#B02468','#FF4F8B',960,520);W=Ro([(0,dict(lid=(-.3,-.3),pu=.5,J=1.4,an=-.6,px=.9*cos(u*1.3),py=.9*sin(u*1.3)))],x=990.+96*3.1+7*sin(u*3),y=540+640*3.1,sc=3.1,face=-1,zwei=1);f=lambda:W.draw(c,u,wisch=0.)
                if u<11: abzug(c,f,(990,540),pi-.5,D,11.);k=riss((680,710),(990,540),pi-.5,D);klatsch(c,k[0],k[1],u%5,150.,9,w=12.)
                else: kahl(c,f,11.);x=1240+(u-11)*150;blatt(c,lambda:(c.save(),c.translate(-990,-540),W.draw(c,u,wisch=0.),c.restore()),x,480-(u-11)*50,.5+(u-11)*.2,2.6+u*.3,.9,11.)
            return board(go)
        def go(c):
            sh=ruckeln(T,5,s=8.) if not flat else (5*sin(T*2.9),4*cos(T*2.3))
            if flat: flach(c,t,'#D08A26','#FFD93B',700,560)
            else: himmel(c,t,None,.92);waende(Pic(c),.75);Pic(c).fill(R4(-60,960,2040,300),'#22144E');nacht(c,.3)
            c.translate(*sh);f=lambda:V.draw(c,T,wisch=0.,eck=0.);abzug(c,f,P0_,A_,d+4*sin(T*2.8)*(T>4 and not flat),9.)
            if h[0]<2050:
                rn=T/10.;W=Pip([(0,renn(0))],x=h[0]+40,y=Y0+16,sc=1.12,zwei=1);fi(c,W,T,8.,**renn(rn,mu='schrei',an=.9,ar=((-30.,-190.),(-60.,-140.+(h[1]-Y0+200)*.3)),pr='griff',wr=2.6)) if flat else fi(c,S,T,8.,ar=((0.,-140.),((S.x(T)-h[0])/1.12-6,(h[1]-Y0-16)/1.12)),al=((-20.,-150.),((S.x(T)-h[0])/1.12-22,(h[1]-Y0-16)/1.12+14)))
            klatsch(c,*h,T,110.,10,w=11.);flat and klatsch(c,h[0],h[1],(T-los)%6,130.,9,w=11.);flat and T>32 and [mini(c,(1,3,4)[i],lerp(900,(300,700,1300)[i],lin(32,44,T)),600-260*sin(pi*lin(32,44,T)*.9)-(T-32)*18,.9,t) for i in range(3)]
        return board(go)
    T=t-92;SB=lambda c:(lambda W:W.draw(c,0,wisch=0.))(Ro([(0,dict(RSCH,lid=(.2,.2)))],x=0.,y=330.,sc=.95));bod=EASE['in'](lin(0,9,T));zz=EASE['pop'](lin(20,25,T));rl=lin(4,12,T)
    S=Pip([(0,dict(P0,ya=.3,py=-1.,mu='o',ti=-.05)),(9,dict(DUCKK,ya=.3),2,'snap'),(20,dict(P0,ya=.35,mu='grins',an=.2,py=.2,vl=1,al=((-60.,-170.),(-88.,-150.)),ar=((66.,-170.),(92.,-150.)),pl='griff',pr='griff'),5,'pop')],x=760.,y=1020.,sc=1.7,zwei=1)
    def go(c):                                                   # and then there's not much to him
        himmel(c,t,None,.92);waende(Pic(c),.75);Pic(c).fill(R4(-60,960,2040,300),'#22144E');nacht(c,.25);sh=ruckeln(T,9,12,s=9.);c.translate(*sh);G=Kl(c,5.);y=1010-190-(1-EASE['in'](rl))*900;y-=70*abs(sin((T-12)*.35))*math.exp(-max(0,T-12)*.2) if T>=12 else 0;kleb(c,lambda:grossrolle(G,1420,y,190,t,T*.12 if T<30 else .12*30+(T-30)**2*.03),9.);staub(c,1420,1010,(T-12)/11.,90.,5);fi(c,S,T,8.)
        if T<9: blatt(c,lambda:SB(c),760+160*sin(T*.6),lerp(-500,660,bod),.5*sin(T*.7),pi+.5*sin(T*.8),1.,10.)
        elif T<20: blatt(c,lambda:SB(c),760,690+8*sin(T*1.7),.04*sin(T*1.7),pi,1.,10.)
        else: blatt(c,lambda:SB(c),760,lerp(690,905,zz),.02*sin(T),pi if T<21 else lerp(pi,0,lin(21,25,T)),lerp(1.,.72,zz),10.)
    return board(go)

# ================================================================== 7  everything back (0-184)
def d1(t):
    if t<74:                                                     # it unrolls
        T=t;KX=lambda T:-700+T*T*.9*(T<26)+(608.4+(T-26)*47)*(T>=26);kx=KX(T);r_=lerp(170,46,lin(0,72,T));X=kx-250.
        def seit(x): return T-next((k for k in range(0,90) if KX(k)>=x),999)
        def go(c):
            himmel(c,t,None,lerp(.92,.55,lin(0,70,T)));KZ(c,.98,X,560);G=Kl(c,4.6);k0=int((X-1500)//430)
            for k in range(k0,k0+8):
                x=k*430.;u=seit(x+210)
                if u<5: haus(c,k%6,x,GY,1)
                if 0<=u<5: v=u/5.;p=lin2((kx-u*30,GY-120),(x+210,GY-HH[k%6]*.5),v);blatt(c,lambda:(c.save(),c.translate(-210,HH[k%6]*.5),haus_f(c,k%6),c.restore()),p[0],p[1]-200*sin(pi*v),(1-v)*-1.2,(1-v)*4.4,lerp(.25,1.,v),9.)
                elif u>=5: w=1+.10*sin((u-5)*1.5)*math.exp(-(u-5)*.33);c.save();c.translate(x+210,GY);c.scale(1/w,w);c.translate(-x-210,-GY);haus(c,k%6,x,GY,0);c.restore()
            boden(c,X,lerp(.0,.0,0));Pic(c).fill(R4(X-1800,GY,3600,700),'#160C34',lerp(.62,.12,lin(0,70,T)))
            # what's been on it
            for i in range(7): y=GY+60+i*13;Pic(c).fill(R4(X-1800,y,max(0,kx-X+1800),13.5),SAMM[i])
            G.line([(X-1800,GY+58),(kx,GY+58)],5.,TK,(1,1),sm=False);G.line([(X-1800,GY+153),(kx,GY+153)],5.,TK,(1,1),sm=False)
            for j,(x,n) in enumerate(SACHEN):
                if n=='auto' and x<0: stueck(c,n,x,GY+34,1);continue
                u=seit(x)
                if u<4: stueck(c,n,x,GY+34,1)
                if 0<=u<4: v=u/4.;f=STUECK[n][0];p=lin2((kx-u*30,GY-60),(x,GY-90),v);blatt(c,lambda:(c.save(),c.translate(0,120),f(c),c.restore()),p[0],p[1]-240*sin(pi*v),(1-v)*2.2,(1-v)*4.4,lerp(.3,1.,v),8.)
                elif u>=4: w=1+.22*sin((u-4)*1.6)*math.exp(-(u-4)*.3);c.save();c.translate(x,GY+34);c.scale(1/w,w);c.translate(-x,-GY-34);stueck(c,n,x,GY+34,0);c.restore();klatsch(c,x,GY-90,u-4,150.,9)
            y=GY+150-r_-(30*abs(sin(T*.33)) if T>26 else 0);kleb(c,lambda:grossrolle(G,kx,y,r_,t,T*.55),9.)
            for i in range(5):                                   # his things too
                u=(T*1.-i*13-6)/16.;0<u<1 and mini(c,i,kx+lerp(0,-900,u),GY-100-520*sin(pi*u*.7),.7+.5*u,t)
            S=Pip([(0,renn(0))],x=kx-430.,y=GY+110,sc=.72,zwei=1);T>12 and fi(c,S,T,7.,**renn(T/10.,mu='grins',an=.1))
        return board(go)
    if t<100:                                                    # nearly where it was
        T=t-74
        def go(c):
            himmel(c,t,None,.55);sh=ruckeln(T,8,16,s=10.);ferne(c,300);c.translate(*sh);haus(c,0,-260,1720,0,1.6);haus(c,2,1500,1800,0,1.6);w=1+.05*sin((T-8)*1.3)*math.exp(-(T-8)*.25) if T>=8 else 1.;c.save();c.translate(960,1500);c.scale(1/w,w);c.translate(-960,-1500);haus(c,5,560,2130,0,1.9);c.restore();y0=2130-1.9*HH[5]-1.9*64
            u=EASE['in'](lin(0,8,T));p=(lerp(-200,960,u),lerp(-200,y0,u)-0);b=-46*abs(sin((T-8)*.6))*math.exp(-(T-8)*.3) if T>=8 else 0
            if T<8: blatt(c,lambda:auto_f(c),p[0],p[1]-60,u*6.28,(1-u)*5,1.15,9.)
            else: stueck(c,'auto',960,y0+b,0,1.15);klatsch(c,960,y0,T-8,300.,12,w=14.)
            if T>=11: v=EASE['in'](lin(11,16,T));bb=-26*abs(sin((T-16)*.8))*math.exp(-(T-16)*.35) if T>=16 else 0;stueck(c,'kasten',945,lerp(-200,y0-205,v)+bb+b,0,.9)
        return board(go)
    if t<138:                                                    # and the light
        T=t-100;hin=12;R_=230.;S=Pip([(0,dict(DUCKK,ya=.6,py=-1.,ar=((84.,-160.),(60.,-250.)),al=((-30.,-150.),(-20.,-240.)),pl='flach',pr='flach',wl=-1.5,wr=-1.5,mu='zaehne')),(5,dict(UPPER,al=((-40.,-250.),(-30.,-340.)),ar=((60.,-250.),(60.,-340.)),pl='flach',pr='flach',wl=-1.4,wr=-1.5,vl=1),4,'hau'),(hin,dict(HAU,sp=((-10.,-150.),(0.,-184.),(20.,-226.),(30.,-250.)),hd=(40.,-308.),ti=.1,ll=((-40.,-110.),(-70.,-70.)),lr=((20.,-124.),(0.,-80.)),fl=.8,fr=.6,vl=1,al=((70.,-250.),(130.,-280.)),pl='flach',wl=-.3,ar=((90.,-220.),(150.,-230.)),pr='flach',wr=-.2),2,'snap'),(22,dict(P0,ya=.6,py=-.9,mu='gerade',ti=-.1),3,'snap'),(29,dict(P0,ya=.5,py=-.7,mu='schief',ti=.22,hd=(26.,-290.),al=((-66.,-170.),(-34.,-130.)),ar=((70.,-180.),(60.,-250.)),wr=-2.4,pr='griff'),5,'pop')],x=lambda T:bahn(T,(0,560.),(5,560.),(hin,790.,'soft'),(21,600.,'in')),y=lambda T:980.-bahn(T,(0,0.),(5,0.),(hin,300.,'snap'),(14,300.),(21,0.,'in')),sc=1.25,zwei=1);hell=EASE['snap'](lin(hin,hin+5,T));MZ=(1230.,400.)
        def go(c):
            himmel(c,t,None,.55*(1-hell));ferne(c,500);sh=ruckeln(T,hin,s=18.);c.translate(*sh);haus(c,1,-300,1500,0,1.4);haus(c,3,1560,1640,0,1.5);f=lambda:mond_f(c,0,0,R_);c.save();c.translate(MZ[0]-26,MZ[1]+16);kahl(c,f,12.);c.restore()
            G=Kl(c,6.);kleb(c,lambda:G.group([(poly([(-40,980),(1960,980),(1960,1200),(-40,1200)]),'#E0507E')],[(R4(-40,980,2000,30),'#F48AAC'),(R4(-40,1060,2000,200),'#9A2C62')]),9.);nacht(c,.34*(1-hell),'#160C34')
            q=S.at(T);w=S.welt(T,tuple(lin2(q['al'][1],q['ar'][1],.5)))
            if T<hin: p=(w[0]+10,w[1]-R_*.95) if T<8 else lin2((w[0]+10,w[1]-R_*.95),MZ,lin(7,hin,T));mond_(c,p[0],p[1],R_,.5*sin(T*.4));fi(c,S,T,9.)
            else: a=.34+(.10*sin((T-hin)*1.5)*math.exp(-(T-hin)*.25));mond_(c,MZ[0]+22,MZ[1]-10,R_,a);T<hin+8 and klatsch(c,*MZ,T-hin,380.,14,'#FFF4D0',w=16.);fi(c,S,T,9.)
        return board(go)
    if t<184:                                                    # somebody's still stuck
        T=t-138;ab_=EASE['in'](lin(6,12,T));P1=(1090.,560.)
        S=Pip([(0,dict(P0,ya=.85,ar=((90.,-200.),(150.,-240.)),pr='griff',wr=-.5,mu='zaehne',an=.2)),(6,dict(P0,ya=.85,ar=((90.,-200.),(150.,-240.)),pr='griff',wr=-.5,mu='zaehne',an=.4,ti=-.05)),(10,dict(P0,ya=.6,sp=((-10.,-120.),(-20.,-150.),(-40.,-192.),(-46.,-216.)),hd=(-52.,-276.),ti=-.2,ar=((-40.,-230.),(-60.,-300.)),pr='griff',wr=-2.,mu='o'),2,'snap'),(20,dict(P0,ya=.75,py=.8,mu='gerade',ti=.05),4,'pop'),(27,dict(P0,ya=.8,py=.7,mu='schief',sp=((0.,-110.),(16.,-138.),(44.,-170.),(60.,-188.)),hd=(76.,-244.),ti=.2,ar=((110.,-140.),(160.,-90.)),pr='offen',wr=.6),4,'pop'),(33,dict(P0,ya=.75,py=.5,mu='grins',ar=((80.,-190.),(60.,-140.))),3,'snap')],x=640.,y=960.,sc=1.45,zwei=1)
        def go(c):
            himmel(c,t,(1560,210,120));KZ(c,1.5,1290,630);strasse(c,1290,t,sachen=0);c.save();c.resetMatrix();fi(c,S,T,8.);G=Kl(c,5.)
            if T<12: hd_=lambda:hund(c,0,60,1.7,t,dict(px=-.8,py=.2,ohr=.0));c.save();c.translate(*P1);c.rotate(-15);kleb(c,hd_,8.);c.restore()
            H=S.welt(T,tuple(S.at(T)['ar'][1]))
            for i,(a,b) in enumerate((((-190,-100),(210,40)),((-180,50),(200,-120)))):
                a_,b_=add(P1,a),add(P1,b)
                if T<12: u=lin(6,11,T);a2=lin2(a_,H if T>=3 else a_,min(1.,u*1.+.0) if T>=6 else (.12 if T>=3 else 0));kleb(c,lambda:band(G,[a2,lin2(a2,b_,.5),b_],40),6.)
                elif T<20: v=(T-12)/8.;kleb(c,lambda:band(G,[H,add(H,(-120-60*v,-60+200*v+i*50)),add(H,(-240+30*v,40+420*v+i*60))],36),6.)
            if T>=12:                                            # the wrong way up. it doesn't seem to mind
                g=960.;y=min(g,P1[1]+(T-12)**2*7.);kopf=T<33
                if kopf: c.save();c.translate(1090,y-(0 if T<17 else 30*abs(sin((T-17)*.55))*math.exp(-(T-17)*.14)));c.scale(1,-1);kleb(c,lambda:hund(c,0,126*1.5,1.5,t,dict(px=-.8,py=-.3,ohr=.2,lauf=T*.09 if T>=20 else None),-1),8.);c.restore()
                else: v=EASE['pop'](lin(33,37,T));c.save();c.translate(1090,960-90);c.scale(1,-1+2*v if abs(-1+2*v)>.08 else .08);kleb(c,lambda:hund(c,0,90,1.5,t,dict(px=-.8,py=-.6,auf=.6*abs(sin(t*1.1)),ohr=.6*(1-v)),-1),8.);c.restore();klatsch(c,1090,860,T-34,190.,11,w=12.)
                T>=17 and staub(c,1090,962,(T-17)/10.,50.,5)
            c.restore()
        return board(go)
    return board(lambda c:None)
# ================================================================== 8  six (0-136)
def d2(t):
    KLEIN=lambda c,T,**k:(lambda W:W.draw(c,T,wisch=0.))(Ro([(0,{**dict(RSCH,J=.2,lid=(.3,.3),an=1.,eck=0.,rr=70.),**k})],x=-6.,y=128.,sc=.37))
    if t<46:
        T=t;kl=14;px,py=960+275*1.12,520+165*1.12;zu=0.
        def go(c):
            c.clear(col('#2A6FB0'));punkte(c,-20,-20,1940,1100,'#3A84C8',1.,40,4.,12.);sh=ruckeln(T,kl,s=9.);c.translate(*sh);z=bahn(T,(0,1.),(kl,1.04),(kl+8,1.5,'soft'),(46,1.56));f=bahn(T,(0,(960.,540.)),(kl,(960.,540.)),(kl+8,(1160.,640.),'soft'));c.translate(960,540);c.scale(z,z);c.translate(-f[0],-f[1]);album(c,960,520,1.12,(),t)
            u=EASE['in'](lin(5,kl,T));p=lin2((1500,1000),(px,py),u) if T>=5 else (1500+0,1000);s_=lerp(1.9,1.,u);G=Kl(c,6.)
            if T<kl: blatt(c,lambda:KLEIN(c,0,px=.6*sin(T)),p[0],p[1],.3*(1-u)+.05*sin(T),0.,s_,8.)
            else: kleb(c,lambda:(c.save(),c.translate(px,py),KLEIN(c,0,J=.1,lid=((1.,1.) if T in(29,30) else (.35,.35)),px=(-.9 if T<27 else .9 if T<36 else 0.),py=.1),c.restore()),7.)
            if T<kl+4: W=(p[0]+130*s_+(T-kl)*60*(T>kl),p[1]+90*s_+(T-kl)*60*(T>kl));kleb(c,lambda:(G.group([(z_,SKI) for z_ in handp(W,-2.35,'flach' if T>=kl-2 else 'griff',4.2,1)]),G.group([(tube([(W[0]+560,W[1]+760),(W[0]+240,W[1]+330),(W[0]+60,W[1]+70)],[120,100,74]),AE)],[(tube([(W[0]+500,W[1]+790),(W[0]+190,W[1]+360),(W[0]+20,W[1]+96)],[80,62,44]),AED)]),G.group([(tube([(W[0]+20,W[1]+110),(W[0]+110,W[1]+30)],[34,34],False),JA)],[(tube([(W[0]+36,W[1]+130),(W[0]+126,W[1]+50)],[8,8],False),AE)])),10.)
            klatsch(c,px,py,T-kl,210.,12,w=12.)
        return board(go)
    if t<88:                                                     # as it was. more or less
        T=t-46
        def go(c):
            himmel(c,t,(1500,230,130),0.);c.save();c.translate(1500,230);c.restore();c.save();c.translate(0,-120);ferne(c,300);c.restore();c.save();KZ(c,.46,600,150);[strasse(c,X_,t,sachen=0) for X_ in(-700,2200)];strasse(c,600,t,ohne=(2,));x_=5*430-430*2+210;stueck(c,'auto',x_,GY-HH[3%6]-(60 if 3%3==0 else 0)+44,0,1.);c.restore();G=Kl(c,6.);kleb(c,lambda:G.group([(poly([(-40,1120),(-40,880),(1180,880),(1260,1120)]),'#E0507E')],[(poly([(-40,1140),(-40,930),(1200,930),(1270,1140)]),'#9A2C62')]),11.)
            S=Pip([(0,dict(SITZK,hinten=1)),(10,dict(SITZK,hinten=1,ti=.14,hd=(16.,-198.)),5,'pop'),(24,dict(SITZK,hinten=1,ti=.14,hd=(16.,-198.),ar=((80.,-80.),(140.,-70.)),pr='flach',wr=.1),5,'pop')],x=430.,y=905.,sc=2.35);fi(c,S,t,6.,wisch=0.,ll=((-18.,-40.),(-24.,-30.)),lr=((24.,-40.),(30.,-30.)),sl=.01,sr_=.01);u=EASE['soft'](lin(14,24,T));kleb(c,lambda:hund(c,lerp(960,850,u),905,1.7,t,dict(lauf=T*.12 if 14<=T<24 else None,px=-.4,py=-.4,zu=T>=30,ohr=-.2 if T>=30 else 0.,ti=.04*sin(T*.4)),-1),7.)
            c.save();c.translate(1530,440);c.restore()
        return board(go)
    T=t-88                                                       # only one of them can't sleep
    def go(c):
        c.clear(col('#07041A'));z=1+.0025*T;c.translate(960,540);c.scale(z,z);c.translate(-960,-540);G=Kl(c,6.);hell=.62*lin(2,10,T)
        c.save();c.translate(960,560);c.scale(3.1,3.1);k=skia.Paint();k.setAlphaf(max(.001,hell*.55));c.saveLayer(None,k);G.fill(R4(-400,-300,800,600),'#FFF7E6');c.drawPath(ell(0,0,150,112),skia.Paint(AntiAlias=True,Color=col('#CDBBA0'),Style=skia.Paint.kStroke_Style,StrokeWidth=5.,PathEffect=skia.DashPathEffect.Make([18,14],0)));kleb(c,lambda:KLEIN(c,0,lid=(1.,1.)),7.);c.restore();c.restore()
        nacht(c,.5);W=Ro([(0,dict(RSCH,J=.2,an=1.,rr=70.))],x=960-6*3.1,y=560+128*3.1,sc=.37*3.1);p=augort(W,0);l=1. if T<12 else lerp(1.,.35,EASE['snap'](lin(12,14,T))) if T<20 else 1. if T in(25,26) else .15;l<.98 and auge(c,p,.37*3.1,l,(-.9 if T<22 else .9 if T<30 else .8),(0. if T<30 else .9),1.);u=EASE['soft'](lin(34,46,T));u>0 and ecke(Kl(c,5.),1222,772,-.05,118*u+6*sin(T)*u);T>=50 and c.clear(col('#07041A'))
    return board(go)
SZ=[(a1,158),(a2,184),(b1,324),(b2,202),(c1,130),(c2,126),(d1,184),(d2,148)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    NAME='peel'
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}{NAME}_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+NAME+'.txt','w').write(''.join(f"file '{NAME}_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+NAME+'.txt','-c','copy',OUT+NAME+'.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);h=w*9//16;R_=[]
        for d in sys.argv[2:]:
            f=int(AB[int(d.split(':')[0])-1])+int(d.split(':')[1]) if ':' in d else int(d);a=cv2.resize(np.ascontiguousarray(frame(f)),(w,h),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
