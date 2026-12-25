"""Episode 2, "The Cord". Seven stretches from where nobody stands, inside the game and the click (0:34 to 1:28). By B.
They go into A's setups frame for frame, nothing gets longer. python3 game.py k3a:0-28 ... -> /tmp/acts_k3a.jpg"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from slack import *
from looks import headbehind
from closeups import fur
def k3a(v):
    """k3 0..30. What the wind sees. Two faces, and the cheeks don't want to stay on them. It pushes them away from us, foot by foot"""
    cam3=Cam((1200,150,-1900),(1360,240,-700),1000,2 if (v//2)%2 else 1);fr,c=low3(cam3,things=(('pot',2020,-340,1.),));q=(v//2)%2;z=step(v,[(0,1.20),(4,1.12),(10,1.03),(18,.94),(26,.88)]);X,Y=940.+(7 if q else -7),1010.-60*(1.2-z);S=2.55*z;w=8.5
    # two scratches in the floor: that is how long his feet have been against it
    P=Pen(c,6.);[P.line([(X+sg*40*S,Y-6),(960+sg*(40*3.4),1096)],15.,(.0,.1),'#6B4028') for sg in(-1,1)]
    c.drawPath(topath(ellp(X+14,Y-4,120*S,11*S,24)),fillp('#3A1D14',.45))
    # his ears lie flat behind him, the two ends beat
    P=Pen(c,w)
    fl(c,X,Y,S,1,w,sh=False,turn=.0,mouth='wobble' if q else 'grit',m=1.5,eye=(.05,.05),sy=.96 if q else 1.0,sx=1.05 if q else 1.0,earN=((-1.35,.75,.98),(-1.60,.35,.98))[q],earF=((1.35,.75,.98),(1.60,.35,.98))[q],hN=(-78,-176,'flat',.7),hF=(78,-176,'flat',-.7),eN=-.6,eF=.6,over='NF',stance=1.)
    for sg in(-1,1):                                             # the cheeks: one drawing out, one drawing further out
        k=(1.,1.32)[q if sg>0 else 1-q];A=[(X+sg*40*S,Y-86*S,0),(X+sg*70*S,Y-98*S),(X+sg*(92+34*k)*S,Y-(92+10*k)*S),(X+sg*(104+42*k)*S,Y-76*S),(X+sg*(92+30*k)*S,Y-(58-6*k)*S),(X+sg*66*S,Y-56*S),(X+sg*38*S,Y-62*S,0)];P.fill(A,LI);P.stroke(cr(A,False),w,False,(.15,.15));P.line([(X+sg*(74+10*k)*S,Y-84*S),(X+sg*(88+24*k)*S,Y-78*S)],w*.7,(.3,.4));P.line([(X+sg*(70+8*k)*S,Y-70*S),(X+sg*(84+22*k)*S,Y-68*S)],w*.7,(.3,.4))
    # the small one has hold of the edge of his cap, and is a flag
    mx,my=X+128*S*.92,Y-214*S+(16 if q else -10);c.save();c.translate(mx,my);c.rotate(62 if q else 74);mo(c,0,40,2.5*z,1,7.,sh=False,eye=(.05,.05),tuft=(0.,.4*(1 if q else -1),1.3),hN=(-16,-94),hF=(18,-94),fN=(-12,10),fF=(14,12),sy=1.12,sx=.92);c.restore()
    # wind: out of us, into the distance
    for i in range(16):
        a=hs(i,5)*2*pi;u=((v//2*2)*.09+hs(i,7))%1.;r0=1150-820*u;r1=r0-150*(1-.6*u);C=(1010.,600.)
        if r1>330: dash(c,C[0]+cos(a)*r0,C[1]+sin(a)*r0*.62,C[0]+cos(a)*r1,C[1]+sin(a)*r1*.62,15*(1-.6*u),WIND,.8)
    vignette(c,WARM,.55);return fr.arr()
def k4b(v):
    """k4 42..78. From the two who clap. He lays his nose down right in front of them, and it's a slope. One lamp opens: is anybody coming?"""
    cam3=Cam((1820,150,-1560),(-1100,380,-1330),1050,-2);fr,c=low3(cam3);u=v-42
    y=step(u,[(0,790.),(2,785.),(4,785.),(6,880.),(8,1010.),(10,980.),(12,990.)]);sq=step(u,[(0,1.14),(2,1.24),(4,1.28),(6,1.05),(8,.66),(10,.82),(12,.76)]);S=step(u,[(0,1.16),(4,1.18),(6,1.6),(8,2.02),(10,1.96)])
    L=step(u,[(0,((.35,(.2,-.6),.7),(.35,(.2,-.6),.7))),(4,((.25,(.2,.2),.7),(.25,(.2,.2),.7))),(8,((.0,(0.,0.),.7),(.0,(0.,0.),.7))),(20,((.0,(0.,0.),.7),(.65,(.35,.45),.7))),(22,((.0,(0.,0.),.7),(.92,(.35,.55),.7))),(30,((.0,(0.,0.),.7),(.92,(-.45,.55),.7)))])
    c.drawPath(topath(ellp(960,y+6,250*S,34*S,30)),fillp('#3A1D14',.5));face(c,960,y,S,-.2,L,squash=sq)
    dn=6<=u<12;f=step(u,[(0,0),(6,1),(8,2),(12,3)]);up=(0,40,70,0)[f]
    if u<14:
        CH.fback(c,430,1070-up*1.4,2.0,8.,0,cook=False,capp=True,still=(.1,.3,-.3,.1)[f],arms=lambda sg:((sg*(110 if f in(1,2) else 60),-150 if f in(1,2) else -60),sg*.3,'open' if f in(1,2) else 'rest'));moteback(c,1520,1076-up*1.8,3.4,8.,tuft=((.1,.4,1.1),(-.1,.0,1.4),(-.1,.0,1.5),(.3,.6,1.))[f],lean=0.,sy=(1.,1.1,1.14,.9)[f],hN=(-36,-60) if f in(1,2) else (-30,-20),hF=(38,-60) if f in(1,2) else (32,-20))
    else:                                                        # and gone, past us, right and left of him, to the stairs
        n=(u-14)//2
        if n<5: X=430-(0,90,240,430,660)[n];CH.fback(c,X,1080-(30,60,20,60,20)[n]+20*n,2.0+.16*n,8.,0,cook=False,capp=True,still=-.4,arms=lambda sg:((sg*130,-150),sg*.4,'open'));X2=1520+(0,110,280,480,700)[n];moteback(c,X2,1080-(50,10,50,10,50)[n],3.4+.2*n,8.,tuft=(-.8,.3,1.2),lean=.2,sy=1.,hN=(-40,-60),hF=(40,-60))
        [puffy(c,430-40*i+g*30,1060,40+10*i,min(.95,(u-14)/12.+.12*i),i) for i,g in enumerate((-1,1,-1)) if u<26];[puffy(c,1520+40*i,1062,34+8*i,min(.95,(u-14)/12.+.12*i),i) for i in range(2) if u<26]
    if 8<=u<12: [puffy(c,960+g*(560+30*(u-8)),1040,70,(u-8)/8.,i,w=8.) for i,g in enumerate((-1,1))];hits(c,960,1020,560,720,(-2.9,-2.6,-.5,-.2),14)
    vignette(c,WARM,.6);return fr.arr()
def k7b(v):
    """k7 52..96. From the floor in front of him: very much air, and two dots in it. They hang there. The lamps blink. Then the dots get bigger, and he opens his mouth, one never knows"""
    cam3=Cam((1500,40,-2500),(500,980,-700),820,0);fr,c=low3(cam3,things=(('lamp',160,-260,1.1),));u=v-52;q=(v//2)%2
    lk=step(u,[(0,(.0,-.95)),(8,(-.1,-1.0)),(28,(.0,-1.0)),(30,(.05,-.95))]);o=.05 if 20<=u<22 else 1.;op=step(u,[(0,-.2),(28,-.2),(30,.25),(32,.6),(34,1.0),(36,.94)]);sq=step(u,[(0,1.16),(2,1.08),(4,1.),(28,1.),(30,.94),(34,1.06),(36,1.03)]);S=1.38;X,Y=960.,1330.
    face(c,X,Y,S,op,((o,lk,.62),(o,lk,.62)),squash=sq,tilt=0.)
    # the two: up, small, smaller; hang; and down again
    T=step(u,[(0,(.62,300.)),(2,(.40,190.)),(4,(.30,150.)),(6,(.24,132.)),(8,(.22,126.)),(20,(.22,130.)),(26,(.24,140.)),(28,(.28,160.)),(30,(.36,190.)),(32,(.46,235.)),(34,(.60,300.)),(36,(.80,380.)),(38,(1.04,470.)),(40,(1.30,560.)),(42,(1.55,640.))]);s,y=T;fall=u>=26
    fl(c,900.,y+110*s,s*1.12,1,max(2.6,5.*min(1.4,s)),sh=False,rot=(.0,.12,-.12)[(u//4)%3] if 8<=u<26 else 0.,turn=.1,mouth='o' if 8<=u<20 else 'laugh',m=.9,eye=(1.2,1.2),look=(.0,.6),earN=(-.2,-.4,1.15) if fall else (-1.8,-.4,1.) if u<8 else (-.7,.3,1.1),earF=(.2,-.4,1.15) if fall else (1.8,-.4,1.) if u<8 else (.7,.3,1.1),hN=((-150,-190,'open',-.4),(-160,-130,'open',-.2))[q],hF=((150,-130,'open',.2),(160,-190,'open',.4))[q],fN=(-46,-6 if q else -22,.2),fF=(48,-22 if q else -6,-.2))
    mo(c,900.+190*s+46,y+10*s-30,s*1.35,1,max(2.4,4.6*min(1.4,s)),sh=False,eye=(1.1,1.1),look=(0.,.7),tuft=(.0,.0,1.4) if fall else (.1,.4,1.2),hN=((-40,-70),(-46,-50))[q],hF=((44,-50),(40,-70))[q])
    if u<6: [dash(c,900+g,860-90*u,900+g,560-70*u,13,'#FFF1D0',.85-.1*u) for g in(-90,0,100)]
    if u>=32: [dash(c,900+g*s,y-190*s,900+g*s,y-330*s,11,'#FFF1D0',.7) for g in(-70,10,90)]
    vignette(c,WARM,.55);return fr.arr()
def jamb(c,dark='#54301F'):
    """the edge of the closet door, right beside us, and what the cord has done to it"""
    P=Pen(c,11.);P.shape([(-60,-40,0),(250,-40,0),(262,540),(270,1120,0),(-60,1120,0)],'#5E3A26');P.shape([(170,-40,0),(250,-40,0),(262,540),(270,1120,0),(186,1120,0),(178,540)],'#8A5638');P.shape([(214,700),(264,712),(266,800),(226,816),(206,760)],'#CFA077');[P.line([(218,724+i*24),(256,730+i*24)],6.,(.2,.2),'#8A5638') for i in range(3)]
def ropeto(c,L,w0,w1):
    """a cord that goes away from us: thick here, thin there"""
    X=cr(L,False,14);n=len(X);W=np.linspace(w0,w1,n);g=np.gradient(X,axis=0);g/=np.hypot(*g.T)[:,None]+1e-9;N=np.c_[-g[:,1],g[:,0]]
    for k,col in((1.,INK),(.62,'#4B4757')): c.drawPath(topath(np.vstack([X+N*(W*k/2)[:,None],(X-N*(W*k/2)[:,None])[::-1]])),fillp(col))
    c.drawPath(topath(np.vstack([X-N*(W*.22)[:,None],(X-N*(W*.12)[:,None])[::-1]])),fillp('#6E697C'))
def c1b(v):
    """c1 20..44. From the door, on the floor. Far away he goes back for the best catch of his life, one step, and one more. Beside us a cord wakes up, and is a line. Tak"""
    cam3=Cam((-900,120,-2300),(1000,420,-900),900,0);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));X=step(v,[(20,560.),(22,680.),(28,800.),(30,930.),(36,950.),(38,900.),(40,920.)]);hop=step(v,[(20,16.),(22,0.),(28,18.),(30,0.)]);p=cam3.p(X,0,-1250);k=cam3.k(X,0,-1250);q=(1,-1)[(v//2)%2] if v>=36 else 0
    b=step(v,[(20,dict(hx=205,hy=-270,hr=-.5,jaw=.3)),(28,dict(hx=205,hy=-270,hr=-.5,jaw=.75)),(30,dict(hx=195,hy=-270,hr=-.46,jaw=.9)),(36,dict(hx=150,hy=-262,hr=-.62,jaw=.6)),(38,dict(hx=212,hy=-262,hr=-.40,jaw=.95)),(40,dict(hx=200,hy=-268,hr=-.44,jaw=.9))]);SC=k*1.35;HX_,HY_=-262.,-478.;pl=-.10 if v<36 else -.34
    c.drawPath(topath(ellp(p[0]+20,p[1]+4,330*k*1.1,40*k*1.1,24)),fillp('#3A1D14',.45));c.save();c.translate(p[0],p[1]-hop*k);c.scale(SC,SC);mon(c,0,0,1.18,1,0,w=5.4/SC,**dict(b,bag=.8,pole=pl,look=(.25,-1.),lid=(0.,0.),tail=[(HX_,HY_),(HX_-3,HY_+2)]));c.restore()
    ex,ey=p[0]+HX_*1.18*SC,p[1]-hop*k+HY_*1.18*SC
    for T in(22,30):
        if T<=v<T+6: [puffy(c,p[0]+g*(60+8*(v-T))*k*1.4,p[1]-4,30*k*1.3,(v-T)/7.,i) for i,g in enumerate((-1,1))]
    A=(236.,758.);C=[A]                                          # it comes round the edge of the door, here, beside us
    G=p[1]+14
    if v<22: C+=[(380,900),(600,990),(860,960),(810,880),(660,905),(740,985),(960,930),(ex-90,G+60),(ex-110,G-60),(ex-60,ey+90)]
    elif v<28: C+=[(400,868),(620,920),(820,860),(ex-60,G+20),(ex-110,G-110),(ex-56,ey+60)]
    elif v<30: C+=[(420,806),(620,790),(ex-120,ey+190),(ex-60,ey+50)]
    elif v<36: C+=[(440,740),(ex-200,ey+130),(ex-70,ey+30)]
    else: C+=[(A[0]+(ex-A[0])*u,A[1]+(ey-A[1])*u+12*q*sin(u*pi)) for u in(.3,.5,.7)]
    C.append((ex,ey))
    if v<36: c.drawPath(topath(ellp(620,1000 if v<28 else 1010,430,18 if v<28 else 12,24)),fillp('#3A1D14',.32))
    ropeto(c,C,54,9);jamb(c);Pen(c,11.).stroke(cr([(272,744),(236,752),(180,742),(120,700),(-60,640)],False),54.,False);Pen(c,11.).stroke(cr([(272,744),(236,752),(180,742),(120,700),(-60,640)],False),34.,False,col='#4B4757')
    if 36<=v<40: hits(c,262,750,80,190,(-1.2,-.7,-.2,.4,.9,1.4),14)
    if 36<=v<42: [P_.shape(ell(300+30*i+16*(v-36),800+10*(v-36)**1.6-30*i,11,8,n=8),'#CFA077') for i in range(3) for P_ in(Pen(c,5.),)]
    if v>=36: [dash(c,420+260*i,700-30*i+(-34 if i%2 else 40),560+260*i,686-30*i+(-34 if i%2 else 40),9,'#FFF1D0',.8) for i in range(3)]
    vignette(c,WARM,.6);return fr.arr()
def c7b(v):
    """c7 14..36. From the nose, past the small one, down. Somebody falls past us, past it, and is a carpet. He puts up his arms: again!"""
    fr=Frame('#9A6440');c=fr.c;R=random.Random(3)
    for i in range(7):                                           # boards, straight from above
        x0=-120+i*320;c.drawRect(skia.Rect(x0,-10,x0+320,1090),fillp(('#9A6440','#A56C45','#935E3B')[i%3]));Pen(c,5.).stroke(np.array([(x0,-10.),(x0,1090.)]),5.,False,col='#6B4028');yy=R.uniform(80,980);Pen(c,5.).stroke(np.array([(x0,yy),(x0+320.,yy)]),5.,False,col='#6B4028')
    c.drawPath(topath(np.array([(700,-10),(1500,-10),(1250,1090),(450,1090)],float)),fillp('#DDA45C',.5));X,Y=1260.,470.
    if v>=16: k=step(v,[(16,.5),(18,1.)]);c.drawPath(topath(ellp(X+18,Y+30,300*k,220*k,30)),fillp('#3A1D14',.34))
    if v<18:                                                     # past us
        s=(5.2,2.9)[(v-14)//2];fl(c,X,Y+110*s*.9+(120 if v<16 else 0),s*.9,1,9.,sh=False,rot=.25,turn=.2,mouth='laugh',m=1.,eye=(1.15,1.15),hN=(-140,-200,'open',-.4),hF=(150,-200,'open',.4),earN=(-.2,-.3,1.15),earF=(.2,.3,1.15));[dash(c,X+g*1.3,Y-340,X+g,Y-120,16,'#FFF1D0',.8) for g in(-260,-60,190)]
    elif v<28:                                                   # his own shape, from above
        k=(1.16,1.)[v>=20];P=Pen(c,9.);sh_=lambda L:[(X+a*k,Y+b*k,*r) for a,b,*r in L]
        for a in(-2.55,-.62,2.42,.72): P.tube(sh_([(cos(a)*120,sin(a)*100),(cos(a)*250,sin(a)*190),(cos(a)*330,sin(a)*232)]),(64,58,54),FU,ends=(False,False))
        for a in(-2.55,-.62): hand(P,X+cos(a)*345*k,Y+sin(a)*240*k,a,'open',1,3.0,FU)
        for a in(2.42,.72): P.shape([(q[0],q[1]) for q in ell(X+cos(a)*350*k,Y+sin(a)*244*k,74,54,n=14)],LI)
        for a,l in((-1.95,1.),(-1.2,1.)): P.shape(sh_([(cos(a)*140-40,sin(a)*110),(cos(a)*290-34,sin(a)*250),(cos(a)*400,sin(a)*360,0),(cos(a)*300+40,sin(a)*240),(cos(a)*150+44,sin(a)*110)]),FU);P.fill(sh_([(cos(a)*170-14,sin(a)*140),(cos(a)*290-10,sin(a)*250),(cos(a)*370,sin(a)*330,0),(cos(a)*290+18,sin(a)*240),(cos(a)*170+18,sin(a)*140)]),FUD)
        fur(P,c,sh_([(-200,10,.12),(-176,-90),(-90,-150,.1),(0,-162),(96,-150,.12),(180,-88),(204,14,.1),(170,110),(84,158,.12),(0,166),(-90,156,.1),(-174,104)]),.12)
        for sg in(-1,1): P.line(sh_([(sg*20,-34),(sg*56,-52),(sg*92,-32)]),10.,(.3,.3))
        P.shape(sh_([(-104,26),(-60,14),(0,10),(60,14),(104,26),(84,76),(0,104),(-84,76)]),LI);P.shape(sh_([(-22,6),(0,-2),(22,6),(0,28)]),'#5A3F5E');P.line(sh_([(-66,46),(-30,66),(0,58),(30,66),(66,46)]),8.,(.2,.2))
        CD.crown(c,X,Y-128*k) if hasattr(CD,'crown') else (c.save(),c.translate(X,Y-150*k),c.scale(3.,2.2),__import__('morning').botcap(c,0,20,0,1.,3.),c.restore())
        if v<22: hits(c,X,Y,420*(1+.1*(v-18)),560,np.linspace(.3,2*pi+.3,11)[:-1],15)
        if v<26: [puffy(c,X+cos(a)*(380+22*(v-18)),Y+sin(a)*(270+16*(v-18)),44,(v-18)/8.,i) for i,a in enumerate(np.linspace(0,2*pi,9)[:-1])]
    else:                                                        # and up, right under us
        z=step(v,[(28,1.5),(30,1.86),(32,1.74)]);q=(v//2)%2;fl(c,X,Y+170*z,z,1,9.,sh=False,nod=-.4,turn=-.25,mouth='laugh',m=1.,eye=(1.25,1.25),look=(-.5,-.75),earN=(-.9,.2,1.05),earF=(.8,.2,1.05),hN=((-150,-230,'open',-.3),(-160,-190,'open',-.1))[q],hF=((150,-190,'open',.1),(140,-240,'open',.3))[q])
    # his nose, here, where we sit; and the one who sits on it
    P=Pen(c,11.);lk=step(v,[(14,0.),(18,14.),(20,6.)]);X_=P.shape([(-80,470+lk,0),(140,500+lk),(420,610+lk),(610,800+lk),(690,1140,0),(-80,1140,0)],EN);P.fill([(-80,990,0),(300,900),(520,860),(640,1140,0),(-80,1140,0)],END,1.,X_);P.stroke(X_,None,True);P.line([(120,560+lk),(330,640+lk),(450,740+lk)],12.,(.3,.4),'#8FC4B8')
    moteback(c,372,790+lk,4.6,9.5,tuft=step(v,[(14,(-.3,.2,1.2)),(16,(.5,.2,1.3)),(18,(.2,.5,1.0)),(20,(.15,.4,1.15)),(28,(-.05,.2,1.3))]),lean=step(v,[(14,0.),(18,.16),(28,.05)]),sy=.94 if 18<=v<20 else 1.,hN=(-30,-20) if v<28 else (-36,-62),hF=(32,-20) if v<28 else (40,-70))
    vignette(c,WARM,.55);return fr.arr()
def still_(c,cam3,X=520.,Z=-1250.):
    """a tidy room: a machine that is off, and next to it some dust. Nothing is wrong"""
    p=cam3.p(X,0,Z);k=cam3.k(X,0,Z)*1.35;c.drawPath(topath(ellp(p[0]+60*k,p[1]+4,430*k,34*k,24)),fillp('#3A1D14',.45));c.save();c.translate(p[0],p[1]);c.scale(k,k);mon(c,0,0,1.18,1,0,w=5.4/k,**dict(OFF,bag=.32,pole=-.05,tail=[(-430,-440),(-540,-330),(-640,-60),(-820,60),(-1000,200),(-1300,420)]));c.restore()
    c.save();c.translate(p[0]+640*k,p[1]+6);c.scale(k,k);lint2(c,0,0,1.1,5./k,1.,False);mo(c,270,0,1.3,1,5./k,heap=1.);c.restore();return p,k
def d2b(v):
    """d2 12..30. What somebody sees who comes in: a tidy room. A machine that is off, and some dust. The slippers come in from both sides, very near. They stand"""
    cam3=Cam((-900,120,-2300),(1000,300,-900),900,0);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));still_(c,cam3,700.)
    a1=step(v,[(12,None),(16,(-260.,60.,.5)),(18,(40.,150.,.75)),(20,(260.,40.,.35)),(22,(300.,0.,0.))]);a2=step(v,[(12,None),(20,(2050.,70.,.6)),(22,(1880.,150.,.8)),(24,(1660.,50.,.4)),(26,(1610.,0.,0.))])
    for a,fp in((a1,-1),(a2,1)):
        if a: heel_(c,a[0],1120,2.05,a[2],a[1],0.,10.,fp)
    for T,x in((22,300),(26,1610)):
        if T<=v<T+6: [puffy(c,x+g*(450+20*(v-T)),1060,56,(v-T)/7.,i,w=8.) for i,g in enumerate((-1,1))]
    vignette(c,WARM,.62);return fr.arr()
def d7b(v):
    """d7 26..54. From behind him and the dust. He looks after the slippers round the corner of the closet. Nothing. Nothing. In there it goes: snap. The lamps jump"""
    cam3=Cam((1700,150,-1700),(-1100,300,-1340),1050,0);fr,c=low3(cam3);u=v-26
    # the cord. From the door to him, and it's lying there quite harmlessly
    L=[(1450,716),(1360,742),(1230,752),(1110,800),(1180,862),(1330,846),(1340,792),(1200,776),(1080,842),(1060,930),(820,960)] if u<20 else [(1450,712),(1340,728),(1220,742),(1130,778),(1160,818),(1240,814),(1250,784),(1170,770),(1070,820),(1000,900),(820,950)];c.drawPath(topath(np.array(cr([(x+12,y+16) for x,y in L],False))),fillp('#3A1D14',.0));ropeto(c,L,9,30)
    lk=step(u,[(0,.55),(12,.75),(14,.70),(20,1.05),(22,.85)]);dy=step(u,[(0,0.),(20,-54.),(22,-14.),(24,-22.)]);sq=1. if u<20 else 1.05 if u<22 else 1.
    c.drawPath(topath(ellp(610,1090,560,60,24)),fillp('#3A1D14',.5));c.save();c.translate(560,1010+dy);c.scale(1.,sq);headbehind(c,0,0,1.75,10.,look=lk,tilt=-.03);c.restore()
    # the two in front of us are dust. One of them has an ear that isn't
    P=Pen(c,10.);X=P.shape([(1050,1140,0),(1100,1040),(1190,1000),(1250,960,0),(1300,990),(1420,964),(1560,970),(1660,1000),(1740,974,0),(1760,1024),(1850,1040),(1960,1140,0)],FU);P.fill([(1050,1180,0),(1140,1080),(1400,1040),(1700,1070),(1960,1180,0)],FUD,1.,X);P.stroke(X,None,True)
    ear=step(u,[(0,0.),(14,.5),(16,.35),(20,1.1),(22,.9)])
    if ear: P.shape([(1420,980),(1440-20*ear,980-90*ear),(1400-60*ear,960-190*ear,0),(1470,960-80*ear),(1500,972)],FU)
    if 20<=u<24: hits(c,1450,690,40,100,(-2.6,-2.,-1.3,-.7),10);hits(c,620,560,330,430,(-2.2,-1.6,-1.),12)
    vignette(c,WARM,.62);return fr.arr()
def p7c(v):
    """p7 60..88. From inside. Two round windows, and in each of them somebody who has just knocked. They wait. The curtain goes down once, and up again. Well?"""
    fr=Frame('#120B12');c=fr.c;u=v-60;P=Pen(c,12.);bl=step(u,[(0,0.),(10,.55),(12,1.),(14,.30),(16,0.)]);dr=step(u,[(0,0.),(20,.10),(22,.16)])
    # what holds his head together, seen from the wrong side
    for x,y in((120,150),(1800,150),(1830,930),(90,930),(985,90)): P.shape(ell(x,y,30,30,n=14),'#2B2533',7.);P.fill(ell(x-6,y-6,12,12,n=10),'#3B3444')
    c.drawPath(topath(cr([(-20,1090),(-20,960),(420,1010),(960,1024),(1500,1010),(1940,960),(1940,1090)],False)),fillp('#1E141E'))
    for i,(x,y,r) in enumerate(((1310,500,410),(500,540,330))):
        c.save();c.clipPath(topath(np.array(ell(x,y,r,r,n=60),float)),doAntiAlias=True)
        c.drawRect(skia.Rect(0,0,1920,1080),fillp('#7F8F94'));[c.drawRect(skia.Rect(q*170-40,0,q*170+46,760),fillp('#8E9C9C')) for q in range(12)];c.drawPath(topath(np.array([(x-60,0),(x+230,0),(x+60,760),(x-230,760)],float)),fillp('#F1D79A',.6));c.drawRect(skia.Rect(0,y+r*.52,1920,1080),fillp('#C08A52'));P.stroke(np.array([(0.,y+r*.52),(1920.,y+r*.52)]),8.,False)
        if i==0:
            b=step(u,[(0,dict(eye=(1.15,1.15),pup=.8,look=(.05,-.1),mouth='flat',earN=(-.45,.2,1.05),earF=(.35,.2,1.05),hN=(-60,-110,'fist',.3))),(8,dict(eye=(1.2,1.2),pup=.9,look=(.05,-.15),mouth='smile',earN=(-.2,.0,1.12),earF=(.25,.0,1.12),hN=(-56,-118,'fist',.3))),(18,dict(eye=(1.25,1.25),pup=.75,look=(.05,-.15),mouth='smile',earN=(-.75,-.1,1.12),earF=(.6,-.1,1.12),hN=(-56,-118,'fist',.3))),(24,dict(eye=(1.1,1.1),pup=.8,look=(.6,.35),mouth='flat',earN=(-.6,.4,1.),earF=(.7,.4,1.),hN=(-60,-90,'fist',.2)))]);fl(c,x+10,y+r*1.02,3.4,1,9.,sh=False,**{**dict(turn=.0,hF=(96,-30,'rest',0.),over='N'),**b})
        else:
            k=step(u,[(0,dict(tuft=(.1,.2,1.2),lean=0.,look=(-.1,-.3))),(8,dict(tuft=(-.2,.0,1.35),lean=-.05,look=(-.1,-.35))),(18,dict(tuft=(.3,.0,1.35),lean=.10,look=(-.1,-.35))),(24,dict(tuft=(.35,.3,1.2),lean=.06,look=(-.7,-.2)))]);mo(c,x-6,y+r*.96,4.9,1,9.,sh=False,eye=(1.2,1.2),hN=(-26,-82),hF=(34,-24),**k)
        # yellow glass between them and us, and the lid, from behind
        c.drawRect(skia.Rect(0,0,1920,1080),fillp('#F2C73E',.26));h=max(bl,dr if i else dr*1.4)
        if h>0: yy=y-r+2*r*h;c.drawPath(topath(np.array([(x-r-20,y-r-20),(x+r+20,y-r-20),(x+r+20,yy)]+[(x+r*cos(a),yy+26*sin(a)*(1-h)) for a in np.linspace(0,pi,12)]+[(x-r-20,yy)])),fillp('#2C5A54'));P.stroke(cr([(x+r*1.02*cos(a),yy+26*sin(a)*(1-h)) for a in np.linspace(0,pi,12)],False),9.,False)
        c.drawPath(topath(np.array([(x-r*.62,y-r*.52),(x-r*.40,y-r*.70),(x-r*.10,y-r*.40),(x-r*.34,y-r*.22)],float)),fillp('#FFF6DC',.22));c.restore()
        P.stroke(cr(ell(x,y,r+16,r+16,n=40),True),34.,True,col='#3B3444');P.stroke(cr(ell(x,y,r+34,r+34,n=40),True),10.,True);P.stroke(cr(ell(x,y,r,r,n=40),True),10.,True)
        # the light of it lies on the inside of his nose
        c.drawPath(topath(ellp(x,1040,r*.62,26,24)),fillp('#F2C73E',.13*(1-h)))
    vignette(c,WARM,.7);return fr.arr()
def p9b(v):
    """p9 40..64. From behind the bag. It has been full before, but it has never hopped. Far away two are looking to see whether he's all right"""
    cam3=Cam((-900,160,-2300),(1000,330,-900),900,0);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));u=v-40;q=(v//2)%2;k=step(u,[(0,.35),(6,.65),(12,1.),(18,1.4)]);up=(0,46,72,20)[(u//2)%4]*k;sq=(1.10,.98,.93,1.02)[(u//2)%4]
    # the two, far off
    p=cam3.p(1500,0,-1250);kk=cam3.k(1500,0,-1250);c.save();c.translate(1700,p[1]+34);fl(c,0,0,1.25*kk*1.5,-1,3.8,turn=.8,look=(.9,-.3),mouth='o' if u<12 else 'smile',m=.6,eye=(1.15,1.15),earN=(-.2,.0,1.12),earF=(.2,.0,1.12));mo(c,-175*kk*1.5,4,1.4*kk*1.5,-1,3.6,look=(-.9,-.3),eye=(1.1,1.1),tuft=(-.2,.1,1.25));c.restore()
    # his head between us and them. The lamps are shut so tight that they have wrinkles
    hx,hy=1090+(9 if q else -9)*k,770-10*k*(1 if q else 0);c.drawPath(topath(ellp(hx,hy+88,330,30,24)),fillp('#3A1D14',.45));headbehind(c,hx,hy,.98,8.,look=.06,tilt=(.05 if q else -.05)*k)
    for i in range(2+int(u>6)+int(u>12)):
        z=((u//2*2+i*7)%16)/16.;puffy(c,hx+290+120*z,hy-70-230*z-30*i,40+30*z,z*.8,i,w=7.)
    # the hose, and the bag: here, large, hopping
    P=Pen(c,12.,None,3);tube_(c,[(560,900-up*.5),(700,930),(830,880),(930,830)],120,9.,30.);c.drawPath(topath(ellp(420,1080,520*(1-.1*up/40.),50,24)),fillp('#3A1D14',.5))
    T=lambda L:[(400+(a-400)*(2-sq)*(1+.05*k),1090-up+(b-1090)*sq,*r) for a,b,*r in L];X=P.shape(T([(20,1100,0),(-90,820),(-40,520),(130,270),(330,120),(400,60,0),(470,120),(660,270),(820,520),(850,820),(760,1100,0)]),'#8F3B3F');P.fill(T([(520,1100,0),(640,700),(520,300),(700,330),(850,700),(790,1100,0)]),'#6C2A31',.8,X);P.stroke(X,None,True)
    [P.line(T(L),9.,(.2,.4),'#6C2A31') for L in([(400,80),(330,400),(350,760),(330,1060)],[(410,84),(560,380),(600,760),(580,1050)],[(390,90),(150,420),(90,760)])];P.shape(T([(364,64,0),(436,64,0),(450,-60,0),(350,-60,0)]),'#4B4757')
    if (u//2)%4==0: [puffy(c,420+g*(430+20*k),1050,46,.35,i,w=8.) for i,g in enumerate((-1,1))]
    if (u//2)%4==2: hits(c,400,470-up,470,560,(-2.7,-2.2,-.9,-.4),13)
    vignette(c,WARM,.6);return fr.arr()
SHOTS=[('k3a',28),('k4b',78),('k7b',96),('c1b',44),('c7b',36),('d2b',30),('d7b',54),('p7c',104),('p9b',64)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
