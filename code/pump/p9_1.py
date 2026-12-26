"""p9_1.py: Pump 9, "The Bulb". There's only one other round white thing that gives light.
python3 p9_1.py 10 40 .. -> /tmp/p9.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/pump']
from p9_set import *
T_='/home/claude/test/'
A=0;B=84;OFF1,ON1=112,122;OFF2,ON2=140,150;SEE=168;C=172;PNT=186;UP=196;LKM=208;SIGHC=218
D=232;LIFT=242;GLINT=252
E_=262;REACHE=276;SLP=290;DROP=296;CATCH=318;HUGC=326
F_=336;HI5=352;SMASH=361;LOOKD=370;SNL=384
G=396;TICK=404;EYL=416;EYR=426;EYU=438
H_=450;MATCH=468;GR1=484;GR2=496;BUMPF=508
I_=520;PL=548;SAT=580
J=612;TW1,TW2,TW3=630,644,658;POP=674;WOB=684
K1=700;WOFF=718;K2=744;SOFF=758;K3=790;AOFF=806
L=838;SHD=858;NODB=868;SITL=882;CHILL=890
M=914;TREM=922;RISE=930;EYES=962
N=986;FACEB=990;LOOKK=1004
O=1018;PT1=1024;PT2=1040;GONE=1052
P=1062;GLOW=1066;PUSH=1086;LAMPUP=1096
Q=1112;TAKE=1128;EAR=1144;RATT=1152;SHRUG=1168;SCREW=1184;LIT=1204
R_=1220;S=1262;DUST=1268;STAR=1286;DROOP=1304
T0=1322;MOTH=1376;GRAB=1408;DARK=1424;BOSS=1440;DK=1462;END=1476
def CUT(t,v): return (t-1,v,1,'hold')
def layer(f,m):
    S_k=skia.Surface(W,H);c=S_k.getCanvas();c.clear(0);c.setMatrix(m);f(c);return S_k.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over_(o,a): ia=255-a[...,3];return cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),a[...,:3])
def mtx(k,cx,cy,sk=(0,0)): m=skia.Matrix();m.setAll(k,0,960-cx*k+sk[0],0,k,540-cy*k+sk[1],0,0,1);return m
BM={}
def back_(): 
    if 's' not in BM: BM['s']=bitmap(sky,-900,-1500,3800,2420,.8,.028,1)
    return BM['s'],.8,-900,-1500
def front_():
    if 'f' not in BM: BM['f']=bitmap(lambda c:(land(c),shop(c),canopy(c),signpost(c)),-900,200,3800,1300,1.15,.026,2,True)
    return BM['f'],1.15,-900,200
def put(b,k,cx,cy,sk=(0,0),mode=cv2.BORDER_REPLICATE):
    a,s,x0,y0=b;M_=np.float32([[k/s,0,960-(cx-x0)*k+sk[0]],[0,k/s,540-(cy-y0)*k+sk[1]]]);return cv2.warpAffine(a,M_,(W,H),flags=cv2.INTER_AREA if k/s<.75 else cv2.INTER_LINEAR,borderMode=mode)
def shk(t,L_):
    s=[0.,0.]
    for f,a in L_:
        if f<=t<f+12: e=a*math.exp(-(t-f)/3.5);s[0]+=e*(.4 if (t-f)%4<2 else -.4);s[1]+=e*(1 if (t-f)%2==0 else -1)
    return s
NF=(.90,.56,.50)
def tone(o,amb):
    """1: as the lamp has it. 0: no lamp, no moon. over 1: rather too much"""
    if amb<.995: k=1-amb;o=night(o,k*.92,NF)
    elif amb>1.005: o=cv2.addWeighted(o,1+(amb-1)*.55,o,0,(amb-1)*26)
    return o
def world(cam,figs=None,amb=1.,behind=None,glow=None,sk=(0,0),pools=()):
    """glow: what shines by itself. pools: [(x,y,r)] light that reaches somebody"""
    k,cx,cy=cam;o=put(back_(),k,cx,cy,sk);m=mtx(k,cx,cy,sk)
    if behind: o=over_(o,layer(behind,m))
    o=over_(o,put(front_(),k,cx,cy,sk,cv2.BORDER_CONSTANT))
    if figs: o=over_(o,layer(figs,m))
    d=tone(o,amb)
    if pools:
        M_=np.zeros((H,W),np.uint8)
        for st,v in((1.,120),(.74,220)):
            n=np.zeros((H,W),np.uint8);[cv2.circle(n,(int(((x-cx)*k+960+sk[0])*8),int(((y-cy)*k+540+sk[1])*8)),int(max(1,r*k*st)*8),v,-1,cv2.LINE_AA,3) for x,y,r in pools];M_=cv2.max(M_,n)
        M3=cv2.merge([M_]*3);d=cv2.add(cv2.multiply(o,M3,scale=1/255.),cv2.multiply(d,255-M3,scale=1/255.))
    if glow: d=over_(d,layer(glow,m))
    return d
def spot(c,x,y,w,a=.3): F(c,ell(x,y,w,w*.16),'#2A1E3E',a)
FY=GR+60
# ---- the lamp's bad evening
FL=[(0,1),(22,.0),(28,1),(48,0),(54,1),(OFF1,0),(ON1,1),(OFF2,0),(ON2,1),(E_-20,0)]
def lampon(t):
    v=1
    for f,x in FL:
        if t>=f: v=x
    return v
def chewp(t): return sum(1 for u in range(B,t) if lampon(u))
BLL=(98,178,214,300,346,412,470,530,560,600,890,1010,1056,1110,1150,1240,1330,1352)
def K_(c,who,q,t,lw=LW,**k):
    for f in BLL:
        if f<=t<f+3 and max(q.get('lid',(.38,.38)))<.9: q=dict(q,lid=(1.,1.))
    h=q.get('h',(0.,0.));return kid(c,who,dict(q,h=(h[0],h[1]+1.4*sin(t*.13+len(who)))),t,lw,**k)
def sit(who,x,**k):
    q=dict(at=(x,FY),p=(0,92),c=(-6,92),h=(-4,92),fl=(58,0,0.),fr=(112,0,0.),kn=-1) if who=='lank' else dict(at=(x,FY),p=(0,-44),c=(-4,-44),h=(-2,-46),fl=(18,-22,-.5),fr=(66,-22,-.5));q.update(k);return q
CX1,CX2=1740.,2050.
def bag(c,x,y,a=0.,s=1.): c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=G_(c,3.4);G.group([(blob([(-34,-48,0),(-20,-44),(0,-50),(20,-44),(34,-48,0),(38,0),(34,46,0),(-34,46,0),(-38,0)]),'#D8503F')],[(rrect(8,-60,60,120,0),'#A83A3C',.6),(blob([(0,-22,0),(17,8),(0,28),(-17,8)]),'#F6F0DC')]);c.restore()
def chip(c,x,y,a=0.): p=blob([(x-10,y-3),(x,y-8),(x+10,y-2),(x+5,y+6),(x-6,y+6)]);F(c,p,'#F2C24A');eg(c,p,2.4)
def two(c,t,ph,L_=None,T__=None,crisps=True):
    """on their chairs, in front of nothing"""
    u=ph/20.;a1=(u%1.);a2=((u+.5)%1.);arc=lambda a:(EASE['soft'](clamp(a*3)) if a<.34 else 1. if a<.55 else 1-EASE['soft'](clamp((a-.55)*4)))
    bx,by=(CX1+CX2)/2+16,FY-128;chair(c,CX1-6,FY);chair(c,CX2-6,FY,1,'#D8705E');[spot(c,x,FY+4,w) for x,w in((CX1+20,100),(CX2+20,110))]
    mo1=(CX1+46,FY-318);mo2=(CX2+30,FY-228);h1=lp((bx-18,by-30),mo1,arc(a1));h2=lp((bx+8,by-30),mo2,arc(a2));ch=lambda a:ME(13+2.5*sin(a*25),0 if not .36<a<.5 else .5,-.1,.4*sin(a*25))
    ql=sit('lank',CX1,hr=(h1[0]-CX1,h1[1]-FY),kr='griff',br=1,hl=(-40,-116),m=ch(a1),px=.3);qt=sit('tub',CX2,hl=(h2[0]-CX2,h2[1]-FY),kl='griff',bl=-1,hr=(78,-110),m=ch(a2),px=-.1,yaw=.3)
    if L_: ql.update(L_)
    if T__: qt.update(T__)
    G=G_(c,3.6);spot(c,bx,FY+4,60);K_(c,'lank',dict(ql,arms='no'),t);K_(c,'tub',dict(qt,arms='no'),t);G.group([(rrect(bx-52,FY-74,104,78,3),'#A86A4A')],[(rrect(bx-60,FY-50+i*26,120,4,0),'#7A4638') for i in range(2)]+[(rrect(bx+20,FY-80,60,90,0),'#7A4638',.4)]);crisps and bag(c,bx,by+4);K_(c,'lank',dict(ql,arms='only'),t);K_(c,'tub',dict(qt,arms='only'),t)
    if crisps and .1<a1<.4 and not(L_ and 'hr' in L_): chip(c,h1[0]+4,h1[1]-16)
    if crisps and .1<a2<.4 and not(T__ and 'hl' in T__): chip(c,h2[0]-4,h2[1]-16)
def shotA(t):
    on=lampon(t);cam=(lerp(.60,.70,sm(A,B,t)),lerp(900,1120,sm(A,B,t)),lerp(470,520,sm(A,B,t)))
    def g(c):
        two(c,t,chewp(t) if t>=B else 0);x=lerp(-700,2500,(t-20)/96.) if t>=20 else -9999;y=GR+190-60*abs(sin((t-20)*.22));c.save();c.translate(x,y);c.rotate(t*13.);[crv(c,[polar((0,0),k*.9,40),polar((0,0),k*.9+1.6,34),polar((0,0),k*.9+3.1,40)],4.5,('#A8804E','#7E5A3E')[k%2]) for k in range(7)];c.restore()
    o=world(cam,g,.42+.58*on,glow=lambda c:globe(c,on))
    if t<14: o=cv2.multiply(o,np.full_like(o,int(255*t/14.)),scale=1/255.)
    return o
def shotB(t):
    """when it's off, so are they"""
    on=lampon(t);cam=(1.42,1880.,700.)
    def g(c): 
        L_,T__=({},{}) if t<SEE else (dict(yaw=-.7,px=-1.,lid=(0,0),brow=.8,m=ME(12,0,-.2)),dict(yaw=-.6,px=-1.,lid=(0,0),brow=.8,m=ME(12,0,-.2)));two(c,t,chewp(min(t,SEE)),L_,T__)
    return world(cam,g,.42+.58*on,glow=lambda c:globe(c,on))
SNX=1560.
def shotC(t):
    cam=(1.5,Ch((0,1900.,1,'hold'),(C,1740.,9,'soft'))(t),Ch((0,720.,1,'hold'),(C,700.,9,'soft'),(UP,610.,14,'soft'),(LKM,680.,9,'soft'))(t));pt=EASE['pop'](clamp((t-PNT)/6.));on=lampon(t);on=1 if t<UP+2 else (0 if (t//11)%2 else 1) if t<LKM else 1
    def g(c):
        q=dict(yaw=-.8,px=-1.,py=.5,lid=(0,0),brow=1.,m=ME(12,0,-.4)) if t<UP else dict(yaw=-.45,px=-.6,py=-1.,nod=-.7,lid=(0,0),brow=.6,m=ME(12,0,-.2)) if t<LKM else None
        L_=q or dict(yaw=.8,px=1.,py=.2,lid=(.3,.3) if t<SIGHC else (.62,.62),m=ME(12,0,-.5));T__=q or dict(yaw=-.7,px=-1.,py=-.3,lid=(.3,.3) if t<SIGHC else (.62,.62),m=ME(14,0,-.6))
        L_=dict(L_,hr=(60,-116),kr='ruhe',br=-1);T__=dict(T__,hl=(-60,-116),kl='ruhe',bl=1)
        if t>=SIGHC: d=7*sm(SIGHC,SIGHC+8,t);L_.update(h=(-4,92+d*2),c=(-6,92+d));T__.update(h=(-2,-46+d*2),c=(-4,-44+d))
        two(c,t,0,L_,T__);spot(c,SNX,FY+4,60);boss(c,SNX,FY,1,t,1.12,(.9,-.2) if t<PNT else (.6,-.4),0.,0.,(-.1*pt,-2.2*pt) if t>=PNT else None)
    return world(cam,g,.42+.58*on,glow=lambda c:globe(c,on),sk=shk(t,((C+7,3),)))
def lampball(c,x,y,r=60.,a=0.,on=0.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));G=G_(c,LW);on>.05 and [F(c,ell(0,0,r*k,r*k),'#FFF3C0',.16*on) for k in(1.4,1.9)];G.group([(rrect(-r*.32,r*.88,r*.64,r*.46,r*.07),'#A9A3B0')],[(rrect(-r*.45,r*.98+i*r*.13,r*.9,r*.055,0),'#77718A') for i in range(3)]);M_=ell(0,0,r,r);F(c,M_,mixc('#C4C6D8','#FFF6D4',on));inside(c,M_,lambda:(F(c,ell(r*.22,r*.24,r,r),mixc('#A2A4BE','#F6E2A6',on)),F(c,ell(-r*.09,-r*.1,r*.86,r*.86),mixc('#C4C6D8','#FFF6D4',on))));crv(c,[(-r*.62,-r*.2),(-r*.46,-r*.52),(-r*.2,-r*.68)],r*.1,'#FFFFFF',.9);eg(c,M_,LW);c.restore()
def shotD(t):
    """the last one"""
    cam=(1.7,150.,700.);u=EASE['soft'](clamp((t-LIFT)/9.));op=EASE['pop'](clamp((t-D-2)/6.))
    def g(c):
        x,y=150.,FY-10;spot(c,x,FY+8,150);G=G_(c,3.8);K_(c,'lank',dict(at=(-60,FY-4),yaw=.7,py=.8,px=.6,c=(16,8),h=(34,26),lid=(.2,.2),hr=(150,-150-60*u) if t>=LIFT-6 else (90,-190),kr='griff',br=1,m=ME(14,0,.2 if t<GLINT else .8)),t);K_(c,'tub',dict(at=(380,FY-4),face=-1,yaw=.6,py=.3,px=.7,lid=(.15,.15),brow=.5,m=ME(16,.35 if t<GLINT else .6,.6,0,1),hl=(-60,-160),hr=(66,-150),kl='griff',kr='griff'),t)
        G.group([(poly([(x-110,y-120),(x+110,y-120),(x+118,y),(x-118,y)]),'#3A2A3A')]);t>=LIFT-3 and lampball(c,x,y-90-120*u,60.,.1*sin(t*.3)*u,0.);F(c,poly([(x-110,y-96),(x+110,y-96),(x+118,y),(x-118,y)]),'#C99A5A');G.group([(poly([(x-112,y-104),(x+112,y-104),(x+120,y),(x-120,y)]),'#C99A5A')],[(poly([(x+40,y-110),(x+130,y-110),(x+130,y+4),(x+50,y+4)]),'#A67A42')]);q=ell(x,y-56,26,26);eg(c,q,4,'#7A5630');ln(c,[(x-9,y-28),(x-9,y-22),(x+9,y-22),(x+9,y-28)],4,'#7A5630');[G.group([(poly([(x+s*110,y-104),(x+s*(110+60*op),y-104-(60 if op<.5 else 40)*(1-op*.6)),(x+s*(60+80*op),y-104-20),(x+s*50*(1-op),y-104)]),'#DDB074')]) for s in(-1,1)]
        if GLINT<=t<GLINT+8: v=(t-GLINT)/8.;r=26*sin(pi*v);X,Y=x-26,y-90-120-30;F(c,poly([polar((X,Y),i*pi/4+v,r if i%2==0 else r*.25) for i in range(8)]),'#FFFFFF')
    return world(cam,g,1.)
LDX=1420.
def ladder(c,x,y0,y1,w=36.,lw=3.6):
    for s in(-1,1): eg(c,poly([(x+s*w,y0),(x+s*w,y1)],False),11);eg(c,poly([(x+s*w,y0),(x+s*w,y1)],False),5,'#D9B27A')
    y=y0-30
    while y>y1+10: eg(c,poly([(x-w,y),(x+w,y)],False),10);eg(c,poly([(x-w,y),(x+w,y)],False),4.4,'#D9B27A');y-=52
def shotE(t):
    """nearly"""
    dv=t>=DROP;v=clamp((t-DROP)/float(CATCH-DROP));cam=(Ch((0,.98,1,'hold'),(DROP,1.12,10,'soft'),(HUGC,1.5,10,'soft'))(t),Ch((0,1500.,1,'hold'),(DROP,1600.,16,'soft'),(HUGC,1700.,10,'soft'))(t),Ch((0,480.,1,'hold'),(DROP,lambda t:lerp(420,700,clamp((t-DROP)/20.)),6,'soft'),(HUGC,770.,10,'soft'))(t))
    bx,by=(SX+20,SY-90) if not dv else (lerp(SX+34,1700,v),lerp(SY-110,FY-66,v*v)-90*sin(pi*v)*(1-v))
    def g(c):
        ladder(c,LDX,FY,SY-10);lk=dict(at=(LDX,SY+330),yaw=.7,px=.9,p=(0,0),fl=(-20,0,0),fr=(20,-52,0),kn=1,lid=(.1,.1))
        # the old one is down there, and still at it
        lampball(c,1240,FY-46,50.,1.9,1. if (t//10)%2 else .1)
        if t<SLP: w=4*sin(t*.5);lk.update(hl=(-10,-290),kl='griff',hr=(bx-LDX-10+w*.3,by+74-SY-330),kr='griff',br=1,ar=-1.2,py=-.6,m=ME(14,0,-.3) if t<REACHE else ME(14,.2,.2));bz=(bx+w*.3,by)
        elif t<DROP: j=(t-SLP);lk.update(hl=(-10,-290),kl='griff',hr=(70+10*sin(j*2.),-440),kr='offen',br=1,lid=(0,0),eye=1.2,pr=.6,brow=1.2,m=ME(14,.6,-.4));bz=(SX+20+14*sin(j*2.),SY-100-6*j)
        else: lk.update(hl=(-10,-290),kl='griff',hr=(150,-250),kr='offen',br=1,lid=(0,0),eye=1.25,pr=.55,brow=1.4,py=.9,nod=.6,h=(30,20),m=ME(14,1.,-.4));bz=(bx,by)
        if t>=HUGC: lk.update(m=ME(16,.3,.8),lid=(.3,.3),eye=1.,brow=.4,hr=(20,-270),kr='griff')
        K_(c,'lank',lk,t)
        if t<CATCH-10: sw=t>=DROP+3;tq=dict(at=(1560+(0 if not sw else 60*clamp((t-DROP-3)/8.)),FY),yaw=-.4 if t<SLP else .3,py=-1.,px=-.4 if t<SLP else .1,nod=-.6,lid=(0,0) if t>=SLP else (.3,.3),brow=0. if t<SLP else 1.3,m=ME(14,.4 if t<SLP else 1.,.0),hl=(LDX+36-1560,-170) if not sw else (40,-300),kl='griff' if not sw else 'offen',bl=-1,hr=(70,-120) if not sw else (110,-290),kr='ruhe' if not sw else 'offen',br=-1 if not sw else 1);spot(c,tq['at'][0],FY+4,90);K_(c,'tub',tq,t)
        elif t<HUGC:      # flat out
            u=EASE['out'](clamp((t-CATCH+10)/10.));x=lerp(1600,1690,u);y=FY-34-110*sin(pi*clamp((t-CATCH+10)/10.));c.save();c.translate(x,y);c.rotate(84);w=1.;K_(c,'tub',dict(at=(0,140),yaw=.2,lid=(0,0),brow=1.2,eye=1.2,pr=.6,py=-1.,nod=-.6,m=ME(20,.8,-.3,0,1),hl=(-50,-330),hr=(40,-332),kl='offen',kr='offen',bl=-1,br=1,fl=(-30,10,.5),fr=(30,-6,.5)),t);c.restore()
        else: spot(c,1700,FY+4,96);K_(c,'tub',dict(at=(1700,FY),yaw=.0,lid=(1.,1.) if t>=HUGC+4 else (0,0),m=ME(20,0,.9),brow=.4,hl=(-14,-138),hr=(16,-136),kl='flach',kr='flach',bl=1,br=-1,tilt=.16),t,arms_=0) if 0 else None
        if t<HUGC: lampball(c,bz[0],bz[1],56.,0. if not dv else 6*v,0.)
        else:
            q=dict(at=(1700,FY),yaw=.0,lid=(1.,1.) if t>=HUGC+3 else (0,0),m=ME(20,0,.9),brow=.4,hl=(38,-128),hr=(-36,-112),kl='flach',kr='flach',bl=1,br=-1,h=(14,6),tilt=.2);K_(c,'tub',dict(q,arms='no'),t);lampball(c,1700,FY-112,56.,.1,0.);K_(c,'tub',dict(q,arms='only'),t)
        if CATCH<=t<CATCH+6: [F(c,ell(1640-i*30-6*(t-CATCH),FY-6-6*(t-CATCH)*(i%2),16-2*(t-CATCH),12-1.6*(t-CATCH)),'#D8A0A0',.7) for i in range(4)]
    return world(cam,g,.62,sk=shk(t,((CATCH,5),)))
def shotF(t):
    """yes!"""
    cam=(1.5,1690.,720.);h=EASE['pop'](clamp((t-HI5)/5.));sl=t>=HI5+4;x2=1810.;lk=t>=LOOKD;fall=clamp((t-HI5-1)/float(SMASH-HI5-1))
    def g(c):
        [spot(c,x,FY+4,w) for x,w in((1590,60),(x2,90))];j=-26*sin(pi*clamp((t-HI5)/8.))
        ql=dict(at=(1590,FY+j),yaw=.7,px=.9,py=.2,m=ME(16,.7,1.) if not lk else ME(14,0,-.2),lid=(.1,.1) if not lk else (0,0),brow=.6,hr=(lerp(70,112,h),lerp(-180,-306,h)),kr='offen' if t>=HI5-2 else 'ruhe',br=1);qt=dict(at=(x2,FY+j),yaw=-.6,px=-.9,py=-.3,m=ME(20,.8,1.,0,1) if not lk else ME(14,0,-.2),lid=(.1,.1) if not lk else (0,0),brow=.6)
        if t<HI5: qt.update(hl=(38,-128),hr=(-36,-112),kl='flach',kr='flach')
        else: qt.update(hl=(lerp(38,-106,h),lerp(-128,-300,h)),kl='offen',bl=-1,hr=(lerp(-36,90,h),lerp(-112,-300,h)),kr='offen',br=1)
        if lk:
            ql.update(py=1.,nod=.8,px=.6,h=(18,14),hr=(70,-180),kr='ruhe',br=-1);qt.update(py=1.,nod=.8,px=0.,yaw=0.,hl=(-84,-90),hr=(84,-90),kl='ruhe',kr='ruhe',bl=1,br=-1)
            if t>=SNL-4: ql.update(px=1.,yaw=.9,py=.7,brow=1.2);qt.update(px=.9,yaw=.6,py=.6,brow=1.2,sweat=1.)
        K_(c,'lank',ql,t)
        if t<HI5: K_(c,'tub',dict(qt,arms='no'),t);lampball(c,x2,FY-112,56.,.1,0.);K_(c,'tub',dict(qt,arms='only'),t)
        else:
            t<SMASH and lampball(c,x2+10*fall,lerp(FY-112,FY-50,fall**2)+j*(1-fall),56.,.1+.6*fall,0.) if fall>0 or 1 else None;K_(c,'tub',qt,t)
            if t<SMASH and t>=HI5+2: lampball(c,x2+10*fall,lerp(FY-112,FY-50,fall**2),56.,.1+.6*fall,0.)
        if t>=SMASH:
            u=t-SMASH;r=random.Random(2)
            for i in range(16): a=r.uniform(-2.9,-.25);v=r.uniform(5,17);X,Y=x2+v*cos(a)*min(u,13),min(FY+6+r.uniform(0,22),FY-44+v*sin(a)*u+1.3*u*u);z=r.uniform(8,18);p=poly([polar((X,Y),(u if Y<FY+4 else 13)*.5*(i%3-1)+k*2.1+i,z*(1 if k else .6)) for k in range(3)]);F(c,p,'#E6E8F4');eg(c,p,3.)
            G=G_(c,3.4);G.group([(move(rrect(-18,-13,36,26,4),x2+16,FY-8,.3),'#A9A3B0')],[(move(rrect(-24,-8+i*8,48,3,0),x2+16,FY-8,.3),'#77718A') for i in range(3)])
            u<5 and [ln(c,[polar((x2,FY-40),a_,60+16*u),polar((x2,FY-40),a_,96+26*u)],6,'#FFFFFF') for a_ in np.arange(-2.9,0,.5)]
        if t>=SNL: spot(c,2010,FY+4,60);boss(c,2010,FY,-1,t,1.12,(.9,.0) if t<SNL+6 else (.9,-.5),sm(SNL+4,SNL+9,t))
        if HI5+3<=t<HI5+8: [ln(c,[polar((1700,FY-316),a_,34+8*(t-HI5-3)),polar((1700,FY-316),a_,54+12*(t-HI5-3))],5,'#FFF6C4') for a_ in np.arange(0,6.2,.8)]
    return world(cam,g,.62,sk=shk(t,((SMASH,6),)))
def shotG(t):
    """think"""
    cam=(1.7,Ch((0,1790.,1,'hold'),(G+1,1800.,40,'soft'))(t),690.);px=Ch((0,1.,1,'hold'),(EYL,-1.,4,'snap'),(EYR,1.,4,'snap'),(EYU,.3,4,'snap'))(t);py=Ch((0,.6,1,'hold'),(EYL,0.,4,'snap'),(EYU,-1.,4,'snap'))(t);yw=Ch((0,.8,1,'hold'),(EYL,-.7,6,'soft'),(EYR,.7,6,'soft'),(EYU,.3,6,'soft'))(t)
    def g(c):
        b=dict(lid=(0,0),brow=1. if t<EYU else .5,eye=1.12,pr=.75,sweat=1. if t<EYU+4 else 0.);q=dict(yaw=yw,px=px,py=py,nod=-.7*sm(EYU,EYU+6,t))
        [spot(c,x,FY+4,w) for x,w in((1590,60),(1810,90),(2010,60))];K_(c,'lank',dict(at=(1590,FY),m=ME(16,.0,-.1) if t<EYU else ME(14,.4,0.),hl=(-46,-176),hr=(50,-250),kr='griff',br=1,**b,**q),t);K_(c,'tub',dict(at=(1810,FY),m=ME(24,.3,.5,0,1) if t<EYU else ME(15,.5,0.),hl=(-30,-120),hr=(34,-122),kl='griff',kr='griff',**b,**q),t);boss(c,2010,FY,-1,t,1.12,(.9,-.7),1.,tick=t*3)
    return world(cam,g,.62)
MNX,MNY=1210.,40.
def moonsky(c,on=1.,x=MNX,y=MNY,r=92.): [F(c,ell(x,y,r*k,r*k),'#FFF3C0',.10*on) for k in(1.4,1.9,2.6)];moonb(c,x,y,r,0,on,False)
def shotH(t):
    """oh"""
    if t<GR1:       # one's off, one's on, the same size
        k=Ch((0,1.05,1,'hold'),(MATCH-4,1.5,12,'soft'))(t);cam=(k,(SX+MNX)/2+20,(SY+MNY)/2+60)
        def gl(c):
            moonsky(c);G=G_(c,4.);globe(c,0.)
            if t>=MATCH: u=EASE['pop'](clamp((t-MATCH)/5.));[eg(c,ell(x,y,92+16+30*(1-u),92+16+30*(1-u)),7,'#FFFFFF',min(1,u)) for x,y in((SX,SY),(MNX,MNY))]
        return world(cam,None,.62,glow=gl)
    if t<BUMPF:
        w='lank' if t<GR2 else 'tub';f=GR1 if t<GR2 else GR2;u=EASE['soft'](clamp((t-f-1)/7.));cam=(3.3,1600 if w=='lank' else 1812,FY-424 if w=='lank' else FY-228)
        def g(c): K_(c,w,dict(at=(1590 if w=='lank' else 1810,FY),yaw=.15,px=.3 if w=='lank' else -.3,py=-.5+.4*u,lid=(.5*u,.5*u),brow=(.2,.2+1.1*u) if w=='lank' else (.2+1.1*u,.2),m=ME(18 if w=='lank' else 26,0,-.1+1.1*u)),t)
        return world(cam,g,.62)
    cam=(1.7,1700.,680.);u=EASE['pop'](clamp((t-BUMPF)/5.))
    def g(c):
        [spot(c,x,FY+4,w) for x,w in((1590,60),(1810,90))];K_(c,'lank',dict(at=(1590,FY),yaw=.7,px=.9,m=ME(17,0,.9),lid=(.4,.4),hr=(lerp(60,96,u),-214),kr='faust',ar=0.,br=-1),t);K_(c,'tub',dict(at=(1810,FY),yaw=-.6,px=-.9,m=ME(24,0,.9),lid=(.4,.4),hl=(lerp(-60,-96,u),-214),kl='faust',al=pi,bl=1),t);3<=t-BUMPF<8 and [ln(c,[polar((1700,FY-216),a_,30+7*(t-BUMPF-3)),polar((1700,FY-216),a_,48+11*(t-BUMPF-3))],5,'#FFF6C4') for a_ in np.arange(.4,6.6,.8)]
    return world(cam,g,.62,glow=lambda c:moonsky(c))
# ---- up
STT=stars_(3,170,1920,1600,1.2,3.8)
def heaven(alt,amb=1.,extra=None,sk=(0,0)):
    """what's behind them at this height"""
    P_=((0.,('#2A3F86','#B0689A')),(900.,('#1E2F6A','#6A509A')),(2200.,('#121B45','#2A3F86')),(3600.,('#0B0E2C','#1B2460')),(5200.,('#070718','#14163E')));j=max(i for i,(a,_) in enumerate(P_) if alt>=a);a0,c0=P_[j];a1,c1=P_[min(j+1,len(P_)-1)];u=0 if a1==a0 else clamp((alt-a0)/(a1-a0));tp,bt=mixc(c0[0],c1[0],u),mixc(c0[1],c1[1],u);g_=[np.array([int(k[i:i+2],16) for i in(5,3,1)],np.float32) for k in(tp,bt)];y=np.linspace(0,1,H,dtype=np.float32)[:,None];o=np.repeat((g_[0]*(1-y)+g_[1]*y)[:,None,:],W,1).astype(np.uint8);o=brushk(o)
    S_k=skia.Surface(W,H);c=S_k.getCanvas();c.clear(0);[F(c,ell(x+sk[0],(y_+alt*.35)%1600-200+sk[1],r,r),'#FFF6DC',clamp(.3+alt/2600.)) for x,y_,r,_ in STT];return over_(o,S_k.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType))
def brushk(o):
    if 'bk' not in BM: BM['bk']=brush(np.full((H,W,3),128,np.uint8),.03,7)
    return cv2.multiply(o,BM['bk'],scale=1/128.)
def cloud(c,x,y,s,cl='#C98AAE',a=1.): c.save();c.translate(x,y);c.scale(s,s);p=ell(0,0,170,46)
def puff(c,x,y,s,cl='#D8A0C0',cd='#A878A8'): c.save();c.translate(x,y);c.scale(s,s);[F(c,ell(u,v+14,r,r*.8),cd) for u,v,r in((-150,20,70),(-60,-10,96),(50,-20,104),(150,16,74))];[F(c,ell(u,v,r,r*.8),cl) for u,v,r in((-150,20,66),(-60,-10,92),(50,-20,100),(150,16,70))];F(c,rrect(-215,24,430,50,25),cd);c.restore()
def climbers(c,t,x,y,ph,q1=None,q2=None):
    """he climbs, the other one is up there already"""
    r=60.;u=ph%1.;st=lambda k:((ph+k*.5)%1.);hy=lambda k:-r*(1-2*abs(((ph+k*.5)%1.)-.5));fy=lambda k:-26-r*(1-2*abs(((ph+k*.5+.5)%1.)-.5));b=5*sin(ph*4*pi)
    ql=dict(at=(x,y+b),yaw=.2+.2*sin(ph*2*pi),px=0.,py=-.5,lid=(.2,.2),brow=.6,m=ME(16,.6,-.2),hl=(-44,-352+hy(0)),hr=(44,-352+hy(1)),kl='faust',kr='faust',al=-pi/2,ar=-pi/2,bl=-1,br=1,fl=(-22,fy(0),0),fr=(22,fy(1),0),kn=None,sweat=1.);ql.update(q1 or {})
    qt=dict(at=(x+2,y+b-300-30),p=(0,-10),yaw=.35,m=ME(15+3*sin(t*.9),0,.1,.4*sin(t*.9)),fl=(-34,10,.2),fr=(38,10,.2),hl=(-70,-120),hr=(60,-130-50*abs(sin(t*.25))),kr='griff',br=1);qt.update(q2 or {})
    K_(c,'tub',dict(qt,at=(x,y+b-356)),t);K_(c,'lank',ql,t)
def shotI(t):
    u=(t-I_)/float(J-I_);alt=6000*u**1.35;ph=(t-I_)/16.;V=lambda a0,sp=1.:1080-0-(a0-alt)*sp        # where something at height a0 is on the screen
    o=heaven(alt)
    def g(c):
        c.save()
        for x,a0,s in((300,500,1.3),(1560,760,1.6),(1000,1050,1.9),(200,1500,1.2),(1700,1750,1.5)): puff(c,x,V(a0),s)
        zz=1.34;c.translate(960,600);c.scale(zz,zz);c.translate(-960,-600);off=(alt)%52;x=960.
        for s_ in(-1,1): eg(c,poly([(x+s_*36,-20),(x+s_*36,1100)],False),11);eg(c,poly([(x+s_*36,-20),(x+s_*36,1100)],False),5,'#D9B27A')
        for i in range(-1,23): y=i*52+off;eg(c,poly([(x-36,y),(x+36,y)],False),10);eg(c,poly([(x-36,y),(x+36,y)],False),4.4,'#D9B27A')
        for a0 in range(300,6000,620): y=V(a0);-60<y<1140 and [G_(c,3.4).group([(tube([(x+s_*36-18,y+i*13),(x+s_*36+18,y+i*13+4)],[6,6]),'#F6F0DC') for i in range(3)]) for s_ in(-1,1)]
        # a plane, and somebody who can't sleep
        y=V(2050)-40;px=lerp(-900,2700,clamp((t-PL+14)/44.))
        if -500<y<1500:
            G=G_(c,4.);X=px;G.group([(blob([(X-420,y,0),(X-520,y-170,0),(X-440,y-170,0),(X-340,y-40)]),'#D8705E')]);G.group([(blob([(X-440,y-20),(X-200,y-74),(X+260,y-74),(X+420,y-20),(X+430,y+16),(X+300,y+62),(X-200,y+62),(X-460,y+10)]),'#F2E9DC')],[(blob([(X-500,y+16,0),(X+500,y+16,0),(X+500,y+90,0),(X-500,y+90,0)]),'#C9BAC0')]);[ (F(c,ell(X-170+i*76,y-18,19,23),'#FFD98A' if i==3 else '#5A6A9A'),eg(c,ell(X-170+i*76,y-18,19,23),3.4)) for i in range(6)];w=X-170+3*76;inside(c,ell(w,y-18,19,23),lambda:(F(c,ell(w,y-4,15,20),'#8E6A5E'),F(c,ell(w-6,y-16,5,6),'#FFFFFF'),F(c,ell(w+6,y-16,5,6),'#FFFFFF'),F(c,ell(w-6,y-15,2.4,2.8),IP),F(c,ell(w+6,y-15,2.4,2.8),IP)));G.group([(blob([(X-60,y+40,0),(X+80,y+40,0),(X-90,y+170,0),(X-160,y+170,0)]),'#D8705E')])
        climbers(c,t,960,900+6*sin(t*.3),ph)
        c.restore()
        # still further up
        y=V(4300)-60;sx=lerp(2200,-300,clamp((t-SAT+8)/50.));c.save();c.translate(sx,y);c.rotate(-20+t*1.4);G=G_(c,4.);[G.group([(rrect(s_*150-70,-34,140,68,3),'#4A7FA8')],[(rrect(s_*150-70+i*28,-40,3,80,0),'#2C4F78') for i in range(1,5)]) for s_ in(-1,1)];ln(c,[(-90,0),(90,0)],8);G.group([(rrect(-46,-46,92,92,8),'#E8E2EC')],[(rrect(8,-50,60,110,0),'#BDB3C8')]);G.group([(blob([(-30,-70),(0,-54),(30,-70),(0,-84)]),'#F2C24A')]);c.restore()
        # who's that asleep on the ladder
        y=V(1270)
        if -200<y<1300: G=G_(c,3.6);X=1040+max(0,(y-560))*1.2;hop=-abs(sin(clamp((y-560)/120.)*pi))*60 if y>560 else 0;y2=y+hop;G.group([(blob([(X-40,y2-20),(X-20,y2-66),(X+20,y2-66),(X+38,y2-20),(X+16,y2),(X-16,y2)]),'#7A5A4E')],[(ell(X,y2-14,22,22),'#C9A98A')]);awake=y>560;[(F(c,ell(X+s_*13,y2-46,12,12),'#FFFFFF' if awake else '#5C4038'),eg(c,ell(X+s_*13,y2-46,12,12),3.),F(c,ell(X+s_*13,y2-46,4,4),IP) if awake else crv(c,[(X+s_*13-8,y2-46),(X+s_*13,y2-42),(X+s_*13+8,y2-46)],3.)) for s_ in(-1,1)];G.group([(poly([(X-5,y2-40),(X+5,y2-40),(X,y2-30)]),'#F2B04A')],lw=2.4)
    return over_(o,layer(g,skia.Matrix()))
def bigmoon(c,x,y,r,ph,on=1.):
    """it turns, if one is firm with it"""
    [F(c,ell(x,y,r*k,r*k),'#FFF3C0',.12*on) for k in(1.25,1.6,2.1)];M_=ell(x,y,r,r);F(c,M_,mixc('#8E93A8','#FFF4CE',on));d=mixc('#777C94','#E9D7A2',on)
    def in_():
        for lo,la,s in((0.,-.35,.22),(.9,.3,.28),(2.,-.1,.2),(2.7,.5,.18),(3.6,-.45,.24),(4.4,.2,.3),(5.4,.55,.2),(5.6,-.2,.16),(1.6,-.6,.14)):
            a=lo+ph;q=cos(a);q>0 and F(c,ell(x+r*sin(a)*sqrt_(1-la*la),y+la*r,s*r*q,s*r),d)
        F(c,ell(x+r*.24,y+r*.26,r*1.02,r*1.02),'#C9B070',0.)
    inside(c,M_,in_);eg(c,M_,4.)
sqrt_=lambda v:max(0.,v)**.5
def shotJ(t):
    """righty tighty, lefty loosey"""
    tn=sum(EASE['snap'](clamp((t-f)/8.)) for f in(TW1,TW2,TW3));amb=1-.22*tn if t<POP else 0.;pp=EASE['pop'](clamp((t-POP)/6.));wb=sm(WOB,K1,t);o=heaven(6000+(t-J)*2);r=200.;tw=any(f<=t<f+7 for f in(TW1,TW2,TW3));sh=(4*sin(t*2.4) if tw else 0)
    mx,my=960,412+20*pp;mdrop=0.
    def bg(c):
        G=G_(c,4.);G.group([(rrect(906,-20,108,190,6),'#5A5E7A')],[(rrect(966,-20,60,190,0),'#40445E')]);p=rrect(896,158,128,20,5);G.group([(p,'#7A7E9A')])
    def g(c):
        c.save();a=10*wb*sin((t-WOB)*.55);c.translate(960,1500);c.rotate(a);c.translate(-960,-1500);ladder(c,960,1140,690);y=1240
        ql=dict(yaw=.0,px=0.,py=-1.,nod=-.7,hl=(-40,-352),hr=(40,-352),lid=(.2,.2) if t<POP else (0,0),brow=.7 if t<POP else 1.4,m=ME(16,.0,-.3) if t<POP else ME(16,.8,-.3),fl=(-20,-40,0),fr=(20,-92,0));tq=dict(yaw=0.,px=0.,py=-.8,nod=-.6,lid=(.25,.25) if not tw else (1.,1.),brow=0. if not tw else -.5,ang=.4 if tw else 0.,m=ME(20,.3,-.4,0,1) if tw else ME(16,0,.1),hl=(-158+sh,-316),hr=(158+sh,-316),kl='flach',kr='flach',al=-1.2,ar=-pi+1.2,bl=-1,br=1,sweat=1. if tw else 0.)
        if t>=POP: tq.update(hl=(-150,-306),hr=(150,-306),lid=(0,0),brow=1.,m=ME(24,.8,1.,0,1) if t<WOB else ME(24,1.,-.5),eye=1.1);
        G=G_(c,3.5)
        climb_m=lambda:(t<POP and G.group([(rrect(960-46,my-r-52,92,60,4),'#A9A3B0')],[(rrect(900,my-r-46+i*16,120,6,0),'#77718A') for i in range(3)]) or (t>=POP and G.group([(rrect(960-46,my-r-52,92,60,4),'#A9A3B0')],[(rrect(900,my-r-46+i*16,120,6,0),'#77718A') for i in range(3)])),bigmoon(c,960+sh*.5,my,r,-1.05*tn,1.))
        climb_m();climbers(c,t,960,y,0.,ql,tq);c.restore()
    if t>=POP:    # nothing but this one
        o=night(o,.96,NF);o=over_(o,night(layer(bg,skia.Matrix()),.95,NF) if 0 else dim(layer(bg,skia.Matrix()),.25));a=layer(g,skia.Matrix());return over_(o,a)
    o=over_(o,layer(bg,skia.Matrix()));o=night(o,(1-amb)*.96,NF);return over_(o,layer(g,skia.Matrix()))
def dim(a,k): return cv2.convertScaleAbs(a[...,:3],alpha=k)[...,:0] if 0 else np.dstack([cv2.multiply(a[...,0],min(1,k*1.5)),cv2.multiply(a[...,1],k),cv2.multiply(a[...,2],k),a[...,3]])
# ---- elsewhere
def wolf(c,x,y,t,up,o_,look=0.,lid=0.,s=1.):
    c.save();c.translate(x,y);c.scale(s,s);G=G_(c,3.6);sk,sd='#5E6A92','#465078';G.group([(blob([(-90,-10),(-140,-30),(-176,-10),(-150,10),(-90,8)]),sk)]);G.group([(blob([(-90,0,0),(-104,-60),(-70,-120),(-10,-190),(36,-180),(50,-110),(44,0,0)]),sk)],[(blob([(10,-210,0),(24,-100),(6,10,0),(90,10,0),(90,-210,0)]),sd),(blob([(20,-170),(48,-120),(44,-50),(20,-80)]),'#A8B0CC')]);[G.group([(tube([(u,-60),(u+4,-8),(u+18,-5)],[13,11,10]),sk)]) for u in(16,40)]
    a=lerp(.15,-.98,up);c.save();c.translate(14,-196);c.rotate(math.degrees(a));G=G_(c,3.6);[G.group([(blob([(u,-40,0),(u-14,-92-0*lid,0),(u+24,-52,0)]),sk)]) for u in(-20,8)];h=26*o_;G.group([(blob([(20,14,0),(70,16+h*.8),(96,20+h,0),(60,30+h*.7),(14,30)]),sd)]);h>3 and F(c,poly([(24,8),(100,6),(90,18+h),(30,20)]),'#5A2038');G.group([(blob([(-44,-10),(-20,-54),(20,-50),(48,-22),(104,-14),(112,2),(98,12),(30,18),(-10,36),(-40,20)]),sk)],[(blob([(40,2),(104,2),(100,20),(30,24)]),'#A8B0CC')]);G.group([(ell(108,-10,10,8),IP)],lw=2.)
    X,Y=26,-26;E=ell(X,Y,12,13)
    if lid>.9: crv(c,[(X-11,Y),(X,Y+6),(X+11,Y)],4.)
    else: F(c,E,'#FFFFFF');F(c,ell(X+look*5,Y+1,4.4,4.6),IP);eg(c,E,3.2)
    c.restore();c.restore()
def shotK(t):
    """meanwhile"""
    if t<K2 or R_<=t<S:
        first=t<K2;on=(1. if t<WOFF else 0.) if first else float(flick(t));dk_=(.62 if on else 0.) if first else (.55 if on else .12);o=tone(put(back_(),1.05,800,120),dk_)
        if first and on: o=over_(o,layer(lambda c:([F(c,ell(1150,380,280*k,280*k),'#FFF3C0',.10) for k in(1.3,1.7)],moonb(c,1150,380,280,0,1.,False,4.)),skia.Matrix()))
        if not first: o=over_(o,layer(lambda c:(on and [F(c,ell(1180,250,44*k,44*k),'#FFF3C0',.16) for k in(1.6,2.4,3.4)],lampball(c,1180,250,40,pi,on)),skia.Matrix()))
        def rock(c): F(c,blob([(-40,1120,0),(-40,760),(240,700),(520,720),(760,790),(980,900),(1100,1120,0)]),'#3E3A66');F(c,blob([(-40,760),(240,700),(520,720),(760,790),(620,780),(300,740),(-40,810)]),'#6A5C94')
        tl=lambda a:np.dstack([np.minimum(tone(a[...,:3].copy(),dk_),a[...,3:]),a[...,3]])
        o=over_(o,tl(layer(rock,skia.Matrix())))
        if first: up=Ch((0,.2,1,'hold'),(K1+1,1.,6,'pop'),(WOFF+6,0.,8,'soft'))(t);op=Ch((0,0.,1,'hold'),(K1+4,1.,4,'soft'),(WOFF+3,.3,3,'soft'),(WOFF+8,0.,4,'soft'))(t);lk=.8 if t<WOFF+12 else (-.2 if t<WOFF+18 else .5);ld=1. if K1+4<=t<WOFF or WOFF+17<=t<WOFF+19 else 0.
        else: up=Ch((0,.75,1,'hold'),*[(f,1. if v else .72,3,'soft') for f,v in FLK if f>=R_-4])(t);op=1. if on else 0.;lk=.8;ld=1. if on else 0.
        o=over_(o,tl(layer(lambda c:wolf(c,640,790,t,up,op,lk,ld,1.7),skia.Matrix())))
        if op>.6: v=(t%9)/9.;o=over_(o,layer(lambda c:[crv(c,[polar((880,300),a,50+90*v+34*i) for a in np.linspace(-1.25,.05,7)],6,'#FFF6DC',(1-v)*.8) for i in range(2)],skia.Matrix()))
        return o
    if t<K3:
        on=t<SOFF;o=put(back_(),1.05,300,60)
        if on: o=over_(o,layer(lambda c:([F(c,ell(1500,220,120*k,120*k),'#FFF3C0',.12) for k in(1.4,2.)],moonb(c,1500,220,120,0,1.,False,4.)),skia.Matrix()))
        u=clamp((t-SOFF-3)/5.);hh=lerp(1.,0.,EASE['fall'](u));fl=clamp((t-SOFF-10)/8.);bx=lerp(700,1010,sm(K2,SOFF,t))+0.;w=lambda x:430+(1-hh)*430+70*hh*((x-1000)/800.)**2+10*sin(x*.01+t*.25)
        def sea(c):
            t>=SOFF+3 and F(c,rrect(0,850,W,300,0),'#C9A88E')
            p=blob([(-40,1120,0)]+[(x,w(x)) for x in range(-40,2200,170)]+[(2200,1120,0)]) if hh>.02 else None
            if p: c.save();F(c,p,'#2F5E9A');inside(c,p,lambda:[crv(c,[(x,w(x)+50+i*80) for x in range(-40,2200,170)],9,'#5E8EC4',.7) for i in range(6)]);crv(c,[(x,w(x)) for x in range(-40,2200,170)],20,'#EAF4FF');c.restore()
            [ (F(c,p2,'#F2803C'),eg(c,p2,3.4)) for p2 in[blob([polar((lerp(300,340,0),930),i*pi/5+.3,34 if i%2==0 else 15) for i in range(10)])]] if hh<.1 else None
        def ott(c):
            y0=w(bx)-8 if hh>.5 or u<=0 else None;yy=(430-8) if t>=SOFF+3 and fl<=0 else (y0 if fl<=0 else lerp(422,872,fl*fl));G=G_(c,3.8);a=-14 if t<SOFF else -14*(1-clamp((t-SOFF)/6.));c.save();c.translate(bx,yy);c.rotate(a if fl<1 else 0)
            fl>=1 and F(c,ell(0,12,200,16),'#2A1E3E',.3);G.group([(blob([(-170,6),(-60,14),(120,10),(190,-22,0),(120,-6),(-60,-4),(-170,-4)]),'#F2C24A')],[(blob([(-180,2),(0,8),(190,-6),(190,20),(-180,20)]),'#D8503F')]);sq=1.-.24*(EASE['pop'](clamp((t-SOFF-18)/3.))-EASE['pop'](clamp((t-SOFF-22)/5.)) if fl>=1 else 0);c.scale(1/sq**.5,sq);G=G_(c,3.8);sk,sd='#8A6250','#64443E';fr=fl<=0 and t>=SOFF+3
            G.group([(tube([(-50,-40),(-110,-24),(-150,-44)],[14,11,6]),sk)]);[G.group([(tube([(-30+i*40,-70),(-44+i*70,-36),(-44+i*76,-8)],[18,15,13]),sk)]) for i in(0,1)];G.group([(blob([(-44,-60),(-34,-150),(0,-186),(34,-150),(40,-60),(0,-46)]),sk)],[(blob([(-6,-150),(22,-140),(26,-70),(0,-60)]),'#D8B898')]);ar=((-120,-150),(110,-190)) if not fr and fl<=0 else ((-60,-96),(70,-96)) if fr else ((-110,-210),(110,-210)) if fl<1 else ((-70,-70),(76,-70));[G.group([(tube([(s_*30,-150),lp((s_*30,-150),h,.55),h],[12,11,10]),sk)]) for s_,h in((-1,ar[0]),(1,ar[1]))]
            G.group([(ell(-34,-250,11,11),sk),(ell(36,-250,11,11),sk),(blob([(-46,-226),(-30,-262),(2,-272),(36,-260),(50,-224),(36,-194),(2,-184),(-34,-194)]),sk)],[(blob([(-10,-222),(16,-228),(40,-214),(30,-192),(0,-188)]),'#D8B898')]);pp_=(0,0) if fr else (3,-1);ey=1. if fr or 0<fl<1 else 0.
            for X in(-8,24):
                if ey or t>=SOFF+2: E=ell(X,-234,11,13);F(c,E,'#FFFFFF');F(c,ell(X+pp_[0],-234+(6 if t<SOFF+13 and fr and t>=SOFF+8 else 0),4,4),IP);eg(c,E,3.2)
                else: crv(c,[(X-9,-230),(X,-240),(X+9,-230)],4.)
            G.group([(ell(16,-216,9,7),IP)],lw=2.);crv(c,[(2,-206),(16,-198),(30,-206)],3.6) if not fr and fl<=0 else (F(c,ell(16,-200,7,7 if fr or fl<1 else 2),'#5A2038'),eg(c,ell(16,-200,7,7 if fr or fl<1 else 2),3.));c.restore()
        o=over_(o,layer(lambda c:(sea(c),ott(c)),skia.Matrix()));return tone(o,1. if on else .06) if t<SOFF else tone(o,.30)
    # the first of his kind to set foot on
    on=t<AOFF;o=heaven(6000,1.,None);foot=EASE['soft'](clamp((t-K3)/12.));fz=t>=AOFF;dr=clamp((t-AOFF-14)/18.)
    def gr(c): 
        if on: p=ell(960,2330,1500,1500);[F(c,ell(960,2330,1500+k,1500+k),'#FFF3C0',.12) for k in(50,120)];F(c,p,'#FFF4CE');inside(c,p,lambda:[F(c,ell(x,y,rx,rx*.3),'#E9D7A2') for x,y,rx in((420,980,150),(1250,900,110),(1560,1010,170),(820,1040,120))]);eg(c,p,4.)
        else: u=(t-AOFF)/7.;u<1 and [ln(c,[polar((960,1100),a_,300+300*u),polar((960,1100),a_,400+420*u)],8*(1-u)+2,'#FFF6DC') for a_ in np.arange(-3.,.1,.42)]
    def man(c):
        G=G_(c,4.);lx=420;ly=0 if not fz else 0;c.save();c.translate(lx,836+30*dr);c.rotate(-9*dr);[G.group([(tube([(s_*70,-150),(s_*140,-20),(s_*150,0)],[9,8,16]),'#A9A3B0')]) for s_ in(-1,1)];G.group([(blob([(-100,-150,0),(-116,-260),(-70,-370),(0,-420),(70,-370),(116,-260),(100,-150,0)]),'#F2E9DC')],[(blob([(30,-440,0),(50,-250),(30,-140,0),(140,-140,0),(140,-440,0)]),'#C9BAC0'),(rrect(-130,-190,260,22,0),'#D8705E')]);E=ell(-10,-290,38,38);F(c,E,'#8FD0E8');eg(c,E,4.);c.restore()
        x=lerp(720,900,foot);y=858+(0 if not fz else 14*sin((t-AOFF)*.25)-160*dr);c.save();c.translate(x,y);c.rotate(0 if not fz else 26*dr);G=G_(c,3.8);wt='#F6F4F8';wd='#C4BED2';st=sin(foot*3*pi)*30 if foot<1 else 0;kick=0 if not fz else 12*sin(t*.5)
        G.group([(rrect(-70,-220,50,110,12),wd)]);[G.group([(tube([(s_*22,-96),(s_*26+s_*st*.4,-50),(s_*28+s_*st+kick*s_,-14)],[25,23,22]),wt),(rrect(s_*28+s_*st+kick*s_-24,-20,54,22,9),wd)]) for s_ in(-1,1)];G.group([(rrect(-52,-214,104,130,30),wt)],[(rrect(16,-220,60,150,0),wd,.7)]);G.group([(rrect(-20,-170,40,30,5),'#D8705E')],lw=3.)
        hh_=(92,-190) if not fz else (96,-250);fx,fy=hh_[0]+4,hh_[1];ln(c,[(fx,fy+110),(fx,fy-150)],10);ln(c,[(fx,fy+110),(fx,fy-150)],4,'#D9D3DE');G.group([(blob([(fx+4,fy-148,0),(fx+60,fy-156+6*sin(t*.4)),(fx+124,fy-146,0),(fx+124,fy-78,0),(fx+60,fy-88+6*sin(t*.4)),(fx+4,fy-78,0)]),'#D8705E')],[(blob([(fx+62,fy-136,0),(fx+76,fy-110),(fx+62,fy-96),(fx+48,fy-110)]),'#F6F0DC')]);[G.group([(tube([(s_*46,-190),lp((s_*46,-190),h,.5) if s_>0 else (-90,-150),h],[18,17,16]),wt),(ell(h[0],h[1],17,17),wd)]) for s_,h in((-1,(-92,-120) if not fz else (-100,-250)),(1,hh_))]
        G.group([(ell(0,-262,66,62),wt)]);V=ell(8,-262,48,42);F(c,V,'#3A2A56');inside(c,V,lambda:(F(c,ell(8,-250,34,34),'#E0A98A'),[(F(c,ell(8+s_*13,-262,10,12),'#FFFFFF'),F(c,ell(8+s_*13+(4 if not fz else 0),-262+(0 if not fz or t<AOFF+5 else 6 if t<AOFF+14 else 0),4,4),IP)) for s_ in(-1,1)],crv(c,[(0,-240),(10,-236),(20,-240)],3.) if not fz else F(c,ell(10,-238,6,6),'#5A2038'),F(c,poly([(-40,-310),(-10,-310),(-34,-210),(-60,-210)]),'#FFFFFF',.28)));eg(c,V,3.8);c.restore()
    o=over_(o,layer(gr,skia.Matrix()));o=over_(o,layer(man,skia.Matrix()));return o if on else tone(o,.42)
# ---- better than new
def polemoon(c,t=0,k=1.): 
    x,y,r=SX,SY-20,122.;[F(c,ell(x,y,r*q,r*q),'#FFF6CC',.16*k) for q in(1.3,1.7,2.3,3.1)];moonb(c,x,y,r,0,1.,True,4.)
def shotL(t):
    cam=(Ch((0,.92,1,'hold'),(L,1.0,24,'soft'),(SITL,1.32,14,'soft'))(t),Ch((0,1560.,1,'hold'),(SITL,1820.,14,'soft'))(t),Ch((0,520.,1,'hold'),(SITL,660.,14,'soft'))(t));st=t>=SITL
    def g(c):
        rays(c,t)
        if not st:
            [spot(c,x,FY+4,w) for x,w in((1790,60),(1990,90),(SNX-40,60))];u=EASE['pop'](clamp((t-L-4)/7.));K_(c,'lank',dict(at=(1790,FY),yaw=-.4,px=-.6,py=-.7 if t<SHD else .3,nod=-.4 if t<SHD else 0.,m=ME(17,.3 if t<SHD else 0.,.9),lid=(.3,.3),hr=(60,-250),hl=(-56,-196),kl='faust',kr='flach',br=1),t);K_(c,'tub',dict(at=(1990,FY),yaw=-.5,px=-.7,py=-.7 if t<SHD else .3,m=ME(24,.5 if t<SHD else 0.,.9,0,1),lid=(.3,.3),hl=(-70,-130),hr=(70,-130),kl='faust',kr='faust'),t);n=3*EASE['snap'](clamp((t-NODB)/5.))*(1-EASE['soft'](clamp((t-NODB-6)/5.)));boss(c,SNX-40,FY,1,t,1.12,(.8,-.6),0.,1. if t>=SHD else 0.)
            if SHD-6<=t<SHD: X,Y=SNX-40+52,lerp(FY-300,FY-94,clamp((t-SHD+6)/6.));G_(c,3.4).group([(rrect(X-26,Y-9,25,18,5),'#1E1724'),(rrect(X,Y-9,25,18,5),'#1E1724')])
        else: two(c,t,(t-SITL),dict(),dict());shades(c,t);spot(c,SNX-140,FY+4,60);boss(c,SNX-140-0,FY,1,t,1.12,(.8,-.6),0.,1.)
    return world(cam,g,1.22,glow=lambda c:polemoon(c,t))
def rays(c,t): [F(c,poly([(SX,SY),polar((SX,SY),a+.004*t,2600),polar((SX,SY),a+.13+.004*t,2600)]),'#FFF6CC',.07) for a in np.arange(0,6.28,.52)]
def shades(c,t):
    for x,y,w in((CX1+10,FY-344,34),(CX2+6,FY-275,42)): G=G_(c,3.4);G.group([(rrect(x-w,y-11,w-3,24,6),'#1E1724'),(rrect(x+3,y-11,w-3,24,6),'#1E1724')]);ln(c,[(x-6,y-5),(x+6,y-5)],4.4);[ln(c,[(x+u,y-5),(x+u+9,y-6)],3,'#FFFFFF') for u in(-w+6,9)]
# ---- somebody misses it
BX,BS=880.,2.0
HL=dict(noL=1);HR=dict(noR=1)
def fing(c,L=True,R=True,sl=0.):
    """what one sees of her hands: four fingers over the edge of the roof"""
    G=Pic(c,7.,(.8,1.),'#8A5A1E')
    for x0,ok in((452,L),(1080,R)):
        if ok: c.save();c.clipRect(skia.Rect.MakeLTRB(0,-400,3000,292+max(0,sl*-1)*0));G.group([(blob([(x0-34,360+sl),(x0-30,268+sl),(x0+16,232+sl),(x0+110,230+sl),(x0+154,268+sl),(x0+160,360+sl)]),'#F7C94A')],[(blob([(x0+90,200+sl),(x0+110,280+sl),(x0+100,380+sl),(x0+220,380+sl),(x0+220,200+sl)]),'#D99A2E',.6)]);c.restore()
        for i in range(4): ok and G.group([(tube([(x0+i*42,292+sl),(x0+i*42+2,330+sl),(x0+i*42,366+sl+(6 if i in(1,2) else 0))],[21,21,19]),'#F7C94A')],[(tube([(x0+i*42+12,292+sl),(x0+i*42+12,370+sl)],[11,11]),'#D99A2E')])
def she(c,q,t): bigone(c,q,t,BS)
def shotM(t):
    """what is it that puts out the stars"""
    u=EASE['soft'](clamp((t-RISE)/30.));tr=3.5*sin(t*2.9)*sm(TREM,TREM+6,t);cam=(Ch((0,1.05,1,'hold'),(RISE-4,.56,24,'soft'))(t),Ch((0,1800.,1,'hold'),(RISE-4,1130.,24,'soft'))(t),Ch((0,640.,1,'hold'),(RISE-4,330.,24,'soft'))(t));ey=EASE['pop'](clamp((t-EYES)/6.))
    q=dict(at=(BX,lerp(2500,1150,u)),lid=1-.86*ey,brow=.2,m=ME(40,0,-.3),**HL,**HR,px=.5 if t<EYES+12 else .8,py=.2,tilt=.03*sin(t*.05))
    def g(c):
        L_=dict(lid=(0,0),brow=1.,yaw=.1,m=ME(14,0,-.2)) if t>=TREM else {};T__=dict(L_);two(c,t if t<TREM else TREM,(t-SITL) if t<TREM else TREM-SITL,L_,T__);t<TREM+4 and shades(c,t)
        t>=EYES+14 and fing(c,True,True,-60*(1-EASE['pop'](clamp((t-EYES-14)/5.))))
        if t>=TREM: r=random.Random(3);[chip(c,CX1+100+r.uniform(-60,110),FY-200-60*abs(sin((t-TREM)*.4+i))) for i in range(5)] if t<RISE+4 else None
    return world(cam,g,1.18,behind=lambda c:she(c,q,t),glow=lambda c:polemoon(c,t),sk=(tr,tr*.7))
def shotN(t):
    """so that's where it is"""
    cam=(.86,BX+240,60.);lk=t>=LOOKK;q=dict(at=(BX,1150),lid=.12 if not lk else .3,brow=.6 if not lk else -.5,ang=0. if not lk else .7*sm(LOOKK,LOOKK+6,t),m=ME(44,.2 if not lk else 0.,-.3 if not lk else -.8),**HL,**HR,px=Ch((0,.6,1,'hold'),(LOOKK,.75,4,'snap'))(t),py=Ch((0,.1,1,'hold'),(LOOKK,.95,4,'snap'))(t),tilt=.06)
    return world(cam,fing,1.18,behind=lambda c:she(c,q,t),glow=lambda c:polemoon(c,t))
def scared(c,t,mode,x1=1760.,x2=1960.):
    """1: pointing at each other, 2: at him. 0: nothing to say"""
    s=2.2*sin(t*2.7);[spot(c,x,FY+4,w) for x,w in((x1,60),(x2,90))];b=dict(lid=(0,0),brow=1.3,eye=1.2,pr=.6)
    ql=dict(at=(x1+s,FY),**b,m=ME(16,.5,-.4),yaw=.2,px=.1,py=-.9,nod=-.5,hl=(-40,-190),hr=(46,-196),kl='griff',kr='griff');qt=dict(at=(x2-s,FY),**b,m=ME(26,.6,-.4,0,1),yaw=-.1,px=-.1,py=-.9,nod=-.5,hl=(-40,-130),hr=(44,-130),kl='griff',kr='griff',sweat=1.)
    if mode==1: ql.update(hr=(120,-262),kr='zeig',ar=.1,br=-1);qt.update(hl=(-118,-196),kl='zeig',al=pi-.1,bl=1)
    if mode==2: ql.update(hl=(-150,-236),kl='zeig',al=pi-.2,bl=1);qt.update(hl=(-126,-170),kl='zeig',al=pi-.2,bl=1)
    return ql,qt
def shotO(t):
    cam=(1.42,Ch((0,1860.,1,'hold'),(PT2,1720.,8,'soft'))(t),690.);md=1 if t<PT2 else 2
    def g(c):
        ql,qt=scared(c,t,md);t>=GONE and [q.update(yaw=-.8,px=-1.,py=.4,nod=0.) for q in(ql,qt)];chair(c,CX1-6-0,FY-30) if 0 else None;K_(c,'lank',ql,t);K_(c,'tub',qt,t)
        if t>=PT2:     # for once
            u=clamp((t-GONE+8)/14.);X=SNX-60;[F(c,ell(X+i*24-30+20*u*(i-1),FY-14-26*u*(i%2+.4),20*(1-u*.6),16*(1-u*.6)),'#E8C0C8',.85*(1-u)) for i in range(4)];[ln(c,[(X-40+i*40,FY-60),(X-40+i*40,FY-70)],4.,'#FFF6DC') for i in range(3) if (t//3)%2] if u<.6 else None
            for i in range(8): a=i*2*pi/8;ln(c,[(X+62*cos(a),FY-6+16*sin(a)),(X+62*cos(a+.4),FY-6+16*sin(a+.4))],3.4,'#FFF6DC',.8)
    return world(cam,g,1.18,sk=(2.2*sin(t*2.9),1.5*sin(t*3.3)))
OLX,OLY=1210.,FY-46
def flk2(t): return 1. if (t//11)%2 else .08
def shotP(t):
    """he has an idea, for the second time today"""
    gl=EASE['soft'](clamp((t-GLOW)/14.));cam=(Ch((0,1.05,1,'hold'),(PUSH-4,1.3,12,'soft'))(t),Ch((0,1700.,1,'hold'),(PUSH-4,1820.,12,'soft'))(t),Ch((0,480.,1,'hold'),(PUSH-4,600.,12,'soft'))(t));up=EASE['pop'](clamp((t-LAMPUP)/7.));wd=gl
    q=dict(at=(BX,1150),glow=gl,brow=-.8,ang=.9,m=ME(56,.9*gl,-.8),noL=1,hr=(lerp(300,560,gl),lerp(-330,-350,gl)),kr='offen',ar=1.1,br=-1)
    def g(c):
        fing(c,True,False);ql,qt=scared(c,t,0);ql.update(c=(-10*wd,0),h=(-26*wd,-4),tilt=-.12*wd)
        if t>=PUSH-10: qt.update(at=(1960,FY),yaw=0.,px=0.,py=-1.,brow=1.5)
        if t>=PUSH-2: v=EASE['soft'](clamp((t-PUSH+2)/8.));qt.update(hl=(-46*1.,lerp(-60,-268,up)),hr=(46.,lerp(-60,-268,up)),kl='flach',kr='flach',bl=-1,br=1,lid=(1.,1.) if up>.3 else (0,0),m=ME(26,.5,-.4,0,1),c=(0,10*(1-up)),h=(0,14*(1-up)))
        K_(c,'lank',ql,t);
        if t>=PUSH-2: K_(c,'tub',dict(qt,arms='no'),t);y=lerp(FY-40,FY-324,up);BMX.update(p=(1960,y));K_(c,'tub',dict(qt,arms='only'),t)
        else: K_(c,'tub',qt,t)
        wd>.2 and [crv(c,[(x,y),(x+60,y-10),(x+130,y+6)],4,'#FFF6DC',.6*wd) for x,y in(((1300+(i*173+t*23)%1100),FY-60-(i*97)%420) for i in range(7))]
    BMX={}
    def glw(c): polemoon(c,t);t>=PUSH-2 and lampball(c,1960,lerp(FY-40,FY-324,up),50.,0.,flk2(t))
    return world(cam,g,1.18-.5*gl,behind=lambda c:she(c,q,t),glow=glw,sk=(3*gl*sin(t*2.9),2*gl*sin(t*3.3)),pools=[(1960,FY-300,420)] if up>.5 and flk2(t)>.5 else ())
def flick(t):
    v=1.
    for f,x in FLK:
        if t>=f: v=x
    return v
FLK=[(0,0.),(LIT,1.),(LIT+12,0.)]+[(1222+i*12,float((i+1)%2)) for i in range(30)]
NMX,NMY=2110.,-330.
def shotQ(t):
    """she's got room for that"""
    cam=(Ch((0,.74,1,'hold'),(SCREW-6,.70,12,'soft'))(t),Ch((0,BX+380,1,'hold'),(SCREW-6,BX+420,12,'soft'))(t),Ch((0,260.,1,'hold'),(TAKE+6,60.,12,'soft'),(SCREW-6,-60.,12,'soft'))(t))
    hx,hy=1960,FY-324;P0=(hx,hy);P1_=(BX+470,190);P2_=(BX+470,40);P3_=(NMX,NMY)
    b=Ch((0,P0,1,'hold'),(TAKE+4,P1_,12,'soft'),(EAR-4,P2_,8,'soft'),(SHRUG,P1_,8,'soft'),(SCREW-8,P3_,10,'soft'))(t);rt=5*sin(t*2.6) if RATT<=t<RATT+10 else 0.;b=(b[0]+rt,b[1]+rt*.6);tw=sum(EASE['snap'](clamp((t-f)/6.)) for f in(SCREW+2,SCREW+9));ho=t<LIT+3;own=t>=TAKE+2
    hh=Ch((0,(b[0]-60,b[1]-420),1,'hold'),(Q,lambda t:(b[0]+50,b[1]-66),14,'soft'),(LIT+3,(BX+700,420),10,'soft'))(t);hr=((hh[0]-BX)/BS,(hh[1]-1150)/BS)
    q=dict(at=(BX,1150),glow=max(0,1-sm(Q,Q+10,t)),brow=Ch((0,-.6,1,'hold'),(Q+6,.6,8,'soft'),(SHRUG,.9,6,'pop'))(t),ang=.8*(1-sm(Q,Q+8,t)),lid=.18 if t<SHRUG else .3,px=Ch((0,.9,1,'hold'),(TAKE+6,.75,8,'soft'),(EAR,.2,5,'soft'),(SHRUG,.7,5,'soft'),(SCREW-6,.95,6,'soft'))(t),py=Ch((0,.9,1,'hold'),(TAKE+6,.1,8,'soft'),(EAR,-.5,5,'soft'),(SHRUG,.1,5,'soft'),(SCREW-6,-.9,6,'soft'))(t),m=ME(44,0,-.3) if t<SHRUG else ME(48,0,.5) if t<LIT else ME(52,.4,.9),noL=not SHRUG<=t<SCREW-8,hl=(-190,-425) if not SHRUG<=t<SCREW-8 else (-420,-400-40*sin(pi*clamp((t-SHRUG)/12.))),kl='griff' if not SHRUG<=t<SCREW-8 else 'offen',al=-1.4 if not SHRUG<=t<SCREW-8 else -2.2,bl=-1,hr=hr,kr='griff',ar=2.2 if t<EAR-4 or t>=SHRUG else 2.5,br=1,tilt=Ch((0,.08,1,'hold'),(EAR-2,.16,6,'soft'),(SHRUG,0.,6,'soft'))(t))
    lam=lambda c:(own and lampball(c,b[0],b[1],50. if t<SCREW-8 else 56.,Ch((0,0.,1,'hold'),(SCREW-10,pi,10,'soft'))(t)+tw*0,(flk2(t) if t<EAR else 0.) if t<LIT else flick(t)))
    def bh(c): she(c,q,t)
    def g(c):
        fing(c,not SHRUG<=t<SCREW-8,False);ql,qt=scared(c,t,0);qt.update(yaw=0.,hl=(-46,-268),hr=(46,-268),kl='flach' if t<TAKE+6 else 'offen',kr='flach' if t<TAKE+6 else 'offen',bl=-1,br=1,lid=(1.,1.) if t<TAKE+8 else (0,0));K_(c,'lank',ql,t);K_(c,'tub',qt,t)
    def fr(c):
        polemoon(c,t);not own and lampball(c,b[0],b[1],50.,0.,flk2(t));lam(c)
        w=(hh[0],hh[1]);G=G_(c,8.,'#8A5A1E');G.group([(p,'#F7C94A') for p in handp(w,q['ar'],'griff',7.2,1)][-1:]) if own and ho else None
        if own and t<LIT and t>=SCREW: [ln(c,[polar(P3_,a_,80),polar(P3_,a_,100+10*(t%3))],5,'#FFF6DC') for a_ in(-2.4,-1.9,-1.2,-.7)]
    return world(cam,g,1.,behind=bh,glow=fr)
STC=('#4A3A9A','#8A4AA8','#4A2A80','#F2A060')
def shotS(t):
    """it's the same everywhere"""
    cam=(.84,BX+330,40.);on=flick(t);st=t>=STAR;dp=sm(DROOP,DROOP+10,t);cl=clamp((t-DUST)/3.)
    q=dict(at=(BX,1150),brow=.3 if not st else lerp(1.,.5,dp),lid=lerp(.3 if not st else .1,.62,dp),px=.3 if t<STAR+3 else .95,py=.0 if t<STAR+3 else .1,m=ME(56,.5,1.) if not st else ME(40,0,-.4-.4*dp),hl=(-110+30*sin(t*1.4)*(t<STAR),-270),hr=(110-30*sin(t*1.4)*(t<STAR),-262),kl='flach',kr='flach',al=.1,ar=pi-.1,bl=1,br=-1,h=(0,26*dp),tilt=.08*dp)
    def bh(c): she(c,q,t)
    def gw(c): polemoon(c,t);newmoon(c,t);st and boss(c,SX,SY-20-118,-1,t,2.1,(.9,-.3),.6*sm(STAR+4,STAR+9,t),0.,(-.9,-2.4*EASE['pop'](clamp((t-STAR-5)/6.))),GL,STC,2.6)
    return world(cam,None,.9+.14*on,behind=bh,glow=gw)
def spotstar(c,x,y,t): [F(c,ell(x,y-60,150*k,130*k),'#A8F0FF',.07) for k in(1.,1.3)];F(c,ell(x,y+4,130,14),'#5A3AA8',.8);eg(c,ell(x,y+4,130,14),3.,GL)
def newmoon(c,t,on=None): on=flick(t) if on is None else on;on>.5 and [F(c,ell(NMX,NMY,56*k,56*k),'#FFF3C0',.14) for k in(1.8,2.8)];lampball(c,NMX,NMY,56.,pi,on)
def moth(c,x,y,t,s=1.,op=None):
    f=.35+.65*abs(cos(t*.45)) if op is None else op;c.save();c.translate(x,y);c.scale(s,s);G=G_(c,5.)
    for sg in(-1,1):
        G.group([(blob([(sg*20,-20),(sg*(60+330*f),-190),(sg*(80+400*f),-120),(sg*(50+330*f),30),(sg*20,40)]),'#C9A88E')],[(ell(sg*(40+260*f),-90,60*f+8,60),'#6A4A5E'),(ell(sg*(40+260*f),-90,34*f+4,34),'#F2C24A'),(ell(sg*(40+260*f),-90,14*f+2,14),IP)]+[(blob([(sg*(70+360*f),-160),(sg*(90+420*f),-120),(sg*(60+350*f),20),(sg*(60+330*f),-60)]),'#8E6A72',.6)]);G.group([(blob([(sg*16,20),(sg*(40+220*f),40),(sg*(50+230*f),150),(sg*(20+90*f),190),(sg*14,90)]),'#B8927E')],[(ell(sg*(30+140*f),100,28*f+4,28),'#6A4A5E')])
    G.group([(blob([(-30,-40),(0,-60),(30,-40),(34,40),(16,130),(0,150),(-16,130),(-34,40)]),'#8E6A5E')],[(rrect(-60,20+i*30,120,10,0),'#6A4A4A') for i in range(4)]);G.group([(ell(i*22-22,-52,24,20),'#E8D4C0') for i in range(3)]);G.group([(ell(0,-92,38,34),'#A8846E')]);[(crv(c,[(sg*14,-118),(sg*50,-160),(sg*90,-168)],6),[ln(c,[(sg*(30+i*14),-138-i*8),(sg*(34+i*14),-160-i*8)],4) for i in range(4)]) for sg in(-1,1)];[(F(c,ell(sg*18,-94,17,19),'#FFFFFF'),eg(c,ell(sg*18,-94,17,19),4.),F(c,ell(sg*18,-86,6,6),IP)) for sg in(-1,1)];crv(c,[(-10,-70),(0,-64),(10,-70)],4.);c.restore()
def shotT(t):
    """an evening like any other"""
    on=flick(t);my=EASE['soft'](clamp((t-MOTH)/float(GRAB-MOTH-4)));gb=t>=GRAB;fly=clamp((t-GRAB-3)/16.);dk=t>=DARK;cam=(Ch((0,.62,1,'hold'),(BOSS-14,1.42,1,'hold'))(t),Ch((0,1300.,1,'hold'),(BOSS-14,1880.,1,'hold'))(t),Ch((0,350.,1,'hold'),(BOSS-14,690.,1,'hold'))(t))
    ph=sum(1 for u in range(T0,min(t,MOTH+10)) if flick(u)>.5);a=(ph/20.)%1.;arc=EASE['soft'](clamp(a*3)) if a<.34 else 1. if a<.55 else 1-EASE['soft'](clamp((a-.55)*4));hx,hy=lerp(330,86,arc),lerp(-330,-440,arc);up_=t>=MOTH+8
    mx,myy=lerp(2900,SX,my),lerp(-900,SY-190,my)-0;mo=(mx-900*fly**1.4,myy-1100*fly**1.6)
    q=dict(at=(BX,1190),lid=.4 if not up_ else .05,px=.1 if not up_ else .8,py=.3 if not up_ else -.1,brow=0. if not up_ else 1.,m=ME(40+8*sin(a*25),0 if not .36<a<.5 else .5,-.1) if not up_ else ME(36,.6,-.3),noL=1,noR=up_,hr=(hx,hy) if not up_ else (130,-440),kr='griff',ar=-2.2 if not up_ else -1.7,br=1)
    def g(c):
        L_=dict(yaw=-.5,px=-.8,py=-.8,nod=-.5,lid=(0,0),brow=1.,m=ME(14,.5,0.)) if up_ else {};two(c,t,ph,L_,dict(L_));t<BOSS-14 and fing(c,True,up_)
        if t>=BOSS-14 and t>=BOSS-0: spot(c,SNX+30,FY+4,60);boss(c,SNX+40,FY,1,t,1.12,(.9,-.2),0.,0.,(0.,-2.2*EASE['pop'](clamp((t-BOSS-6)/6.))))
    def glw(c):
        newmoon(c,t)
        if not gb: polemoon(c,t)
        if t>=MOTH: 
            if gb and t<BOSS-14: [F(c,ell(mo[0],mo[1]+170,122*k,122*k),'#FFF6CC',.16) for k in(1.3,1.7,2.3)];moonb(c,mo[0],mo[1]+170,122,0,1.,True,4.)
            t<BOSS-14 and moth(c,mo[0],mo[1],t,1.35)
        if not gb and t<BOSS-14: bagb(c,q)
    def bagb(c,q): pass
    amb=1.08 if not gb else lerp(1.,.30,clamp((t-GRAB)/10.));amb=amb if t<GRAB else amb+.12*on
    return world(cam,g,amb,behind=lambda c:(she(c,q,t) if t<BOSS-14 else None),glow=glw)
def frame(t):
    if t>=DK: return np.zeros((H,W,3),np.uint8)
    for f,n in((T0,shotT),(S,shotS),(R_,shotK),(Q,shotQ),(P,shotP),(O,shotO),(N,shotN),(M,shotM),(L,shotL),(K1,shotK),(J,shotJ),(I_,shotI),(H_,shotH),(G,shotG),(F_,shotF),(E_,shotE),(D,shotD),(C,shotC),(B,shotB),(A,shotA)):
        if t>=f: return n(t)
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'p9_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/p9.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/p9.jpg',frame,[int(x) for x in sys.argv[1:]],860,3)
