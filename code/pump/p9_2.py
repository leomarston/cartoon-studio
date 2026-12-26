"""p9_2.py: Pump 9, "Last Coin". It hangs. One would only have to tilt it a little. python3 p9_2.py 10 40 .. -> /tmp/p92.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/pump']
from p9_set import *
from p9_1 import layer,over_,back_,front_,shk,moth
T_='/home/claude/test/'
A=0;GRM=30;LKM=42;PKT=54;MTH=62;COINU=72
B=92;SLOT=104;K1_,K2_=116,124;TURN=132;HANG=152;SMI=140
C=166;BL1,BL2=184,196
D=212;TAP=220;BONK=234;KIK=250;HOP=256
E_=284;LN1=294;LN2=306;LN3=318;OVR=328;FLAT=336;LKD=350;UPA=364;ST_=376
F_=392;CR1,CR2,CR3=404,416,428;GLB=436;CHK=450
G=470;SGH=478;LKUP=492;PNT=506;NO=516;YES=530
H_=548;J1,J2,J3=570,590,610;GIV=618
I_=644;I2=672;I3=708;I4=732
J=756;PN=764;CM=782;WH=806;SWG=790;STILL=836
K=860;JOFF=866;BACK=874;WOB=890
L=908;WLK=916;ALL=946
M=964;MO1=984;LANDM=1004;CRK=1016;FALLB=1024;THK=1030
N=1040;REAC=1058;HOLD=1074
O=1096;TEAR=1108;SHOWC=1122;LK2=1138
P=1154;SL2=1160;KA,KB=1168,1174;TRN2=1180;HNG2=1198
Q=1208;HEADS=1220;Q2=1240;GRABA=1244
R_=1286;KEY=1296;EATB=1314;SHUT=1330;DARK=1342;END=1350
def CUT(t,v): return (t-1,v,1,'hold')
VX,VY=1320.,GR+34.
FY=GR+60
def put(b,k,cx,cy,r=0.,sk=(0,0)):
    a,s,x0,y0=b;c_,s_=cos(r)*k/s,sin(r)*k/s;X,Y=(cx-x0)*s,(cy-y0)*s;return cv2.warpAffine(a,np.float32([[c_,-s_,960+sk[0]-(c_*X-s_*Y)],[s_,c_,540+sk[1]-(s_*X+c_*Y)]]),(W,H),flags=cv2.INTER_AREA if k/s<.75 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def mtx(k,cx,cy,r=0.,sk=(0,0)): m=skia.Matrix();m.setTranslate(-cx,-cy);m.postScale(k,k);m.postRotate(math.degrees(r));m.postTranslate(960+sk[0],540+sk[1]);return m
def world(cam,f,r=0.,sk=(0,0),amb=.93):
    k,cx,cy=cam;o=over_(put(back_(),k,cx,cy,r,sk),put(front_(),k,cx,cy,r,sk));m=mtx(k,cx,cy,r,sk);o=over_(o,layer(f,m));g=layer(lambda c:[F(c,ell(VX,VY-240,r_,r_*1.15),'#FFE9A8',.10) for r_ in(260,380)],m) if f is not None else None;return over_(o,g)
def spot(c,x,y,w,a=.3): F(c,ell(x,y,w,w*.16),'#2A1E3E',a)
BLL=(24,82,112,206,228,300,356,400,486,540,770,930,976,1050,1136,1216)
def K_(c,who,q,t,lw=LW,**k):
    q=dict(q)
    for f in BLL:
        if f<=t<f+3 and max(q.get('lid',(.38,.38)))<.9: q['lid']=(1.,1.)
    kid(c,who,q,t,lw,**k)
# ------------------------------------------------------------------ what they want
CHO,CHOD='#D8503F','#A83A3C'
def bar(c,x,y,a=0.,s=1.,lw=3.4,op=0.):
    """caramel, probably"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,lw/s**.5);z=[(-17+34*i/6.,(-36 if i%2 else -31)) for i in range(7)];w=[(17-34*i/6.,(36 if i%2 else 31)) for i in range(7)];G.group([(blob([(p[0],p[1],0) for p in z+w]),'#F2C24A')],[(rrect(-30,-20,60,40,0),CHO),(rrect(6,-50,40,100,0),'#B97A2C',.45)]);badge(c,0,0);c.restore()
def spiral(c,x,y,n=3,s=1.,lw=3.): [eg(c,ell(x+i*3*s,y-i*4*s,19*s,24*s),lw,'#8E8AA0') for i in range(n-1,-1,-1)]
IT=(('#4A7FA8','#2E5678'),('#7AA860','#4E7A40'),('#E8A93C','#B97A2C'),('#A85F9A','#744070'))
def vend(c,t,q,lw=4.):
    """(0,0) on the ground, in the middle. st: row, turn, hang, fall, none"""
    st=q.get('st','row');u=q.get('u',0.);sw=q.get('sw',0.);G=G_(c,lw);G.group([(rrect(-150,-470,300,462,14),'#D8705E')],[(rrect(86,-480,90,480,0),'#A84E54')]);[G.group([(rrect(x,-12,40,16,3),'#4A4058')]) for x in(-130,90)]
    G.group([(rrect(-150,-496,300,70,14),'#F2E3C2')],[(rrect(70,-500,90,90,0),'#CDB28E')]);badge(c,-92,-462);[F(c,rrect(-60+i*44,-474,32,22,4),('#D8503F','#4A7FA8','#7AA860','#E8A93C')[i]) for i in range(4)]
    W_=rrect(-132,-408,190,300,6);F(c,W_,'#3E3A62');inside(c,W_,lambda:F(c,rrect(-132,-408,190,300,0),'#FFE6A8',.92))
    def rows():
        for r in range(4):
            y=-352+r*72
            for j in range(4):
                x=-108+j*46
                if r==2 and j==3: 
                    if st=='row' or st=='turn': bar(c,x,y+(6*u if st=='turn' else 0),.12*u,.66*(1+.10*u),3.)
                    spiral(c,x,y+2,3,.72);continue
                a,b=IT[(r*3+j)%4];p=rrect(x-13,y-22,26,40,5) if r!=1 else ell(x,y-2,15,19) if j%2 else rrect(x-14,y-18,28,34,3);F(c,p,a);inside(c,p,lambda:F(c,rrect(x+4,y-30,20,60,0),b));eg(c,p,2.6);spiral(c,x,y+2,3,.72)
            R4(c,-132,y+28,190,8,'#B8A0A8');ln(c,[(-132,y+28),(58,y+28)],2.6)
        if st=='hang': # by one corner
            px,py=-108+3*46-2,-352+2*72+22;bar(c,px+30*sin(-sw+.36),py+30*cos(-sw+.36),sw-.36,.82,3.2);crv(c,[(px-14,py-4),(px-4,py+8),(px+10,py)],4.,'#8E8AA0')
        if st=='fall': bar(c,30,-352+2*72+46+190*u*u,.4+u*5,.82,3.2)
    inside(c,W_,rows);inside(c,W_,lambda:F(c,poly([(-132,-408),(-60,-408),(-120,-108),(-132,-108)]),'#FFFFFF',.28));eg(c,W_,lw)
    F(c,rrect(76,-400,58,150,6),'#F2E3C2');eg(c,rrect(76,-400,58,150,6),lw*.8);[F(c,rrect(84+(i%2)*24,-346+(i//2)*22,18,16,3),'#6A5A6A' if i!=q.get('key',-1) else '#F2C24A') for i in range(6)];F(c,rrect(84,-392,42,34,4),'#1E2A3A');lt=q.get('txt')
    if lt=='C4': crv(c,[(98,-384),(90,-382),(89,-374),(92,-367),(99,-366)],3.,'#7CF0A0');ln(c,[(108,-384),(105,-374),(118,-374)],3.,'#7CF0A0');ln(c,[(114,-384),(114,-366)],3.,'#7CF0A0')
    elif t%20<12: [F(c,ell(94+i*11,-375,2.6,2.6),'#7CF0A0') for i in range(3)]
    F(c,rrect(92,-236,26,34,4),'#8E8AA0');eg(c,rrect(92,-236,26,34,4),3.);ln(c,[(105,-228),(105,-212)],5);fl=q.get('flap',0.);F(c,rrect(-120,-92,166,56,5),'#1E1724');eg(c,rrect(-120,-92,166,56,5),lw*.9);st=='down' and bar(c,-34,-58,1.45,.66,3.);h_=52*(1-fl);h_>4 and (F(c,rrect(-116,-90,158,h_,3),'#8E8AA0',.92),eg(c,rrect(-116,-90,158,h_,3),3.),ln(c,[(-60,-90+h_*.55),(-14,-90+h_*.55)],4))
def machine(c,t,q,a=0.,pv=150.):
    """a: how far it leans over its right corner"""
    c.save();c.translate(VX+pv,VY);c.rotate(math.degrees(a));c.translate(-pv,0);vend(c,t,q);c.restore()
def swing(t,L_):
    """[(when, how much)]: it does what a pendulum does"""
    v=0.
    for f,a in L_:
        if t>=f: u=t-f;v+=a*math.exp(-u/16.)*sin(u*.62)
    return v
def coin(c,x,y,r=13.,sx=1.,sp=0.):
    c.save();c.translate(x,y);c.scale(max(.12,abs(sx)),1);F(c,ell(0,0,r,r),'#F2C24A');eg(c,ell(0,0,r,r),3.4);eg(c,ell(0,0,r*.62,r*.62),2.2,'#B97A2C');c.restore()
    if sp: [ln(c,[polar((x,y),a,r*1.5),polar((x,y),a,r*(1.7+.9*sp))],3.,'#FFF6DC') for a in np.arange(0,6.2,pi/4)]
# ------------------------------------------------------------------ the rest of the world
def peng(c,x,y,a=0.,s=1.,f=1,t=0,lie=0,px=.4,wing=.2,lw=3.4):
    c.save();c.translate(x,y);c.rotate(math.degrees(a)+(82*f if lie else 0));c.scale(s*f,s);lie and c.translate(-30,40);G=G_(c,lw/s**.5)
    [G.group([(blob([(k-14,0,0),(k-10,-10),(k+8,-10),(k+18,0,0)]),'#F2A03C')]) for k in(-12,12)]
    G.group([(blob([(-34,-14),(-38,-60),(-26,-108),(0,-124),(26,-108),(38,-60),(34,-14),(0,-4)]),'#33324E')],[(blob([(2,-110),(24,-92),(31,-54),(26,-14),(0,-8),(-16,-20),(-18,-60),(-8,-92)]),'#F6F0DC')]);[G.group([(blob([(k*32,-82,0),(k*(46+30*wing),-60+0*wing),(k*(44+34*wing),-34-20*wing),(k*30,-44,0)]),'#33324E')]) for k in(-1,1)]
    F(c,ell(10,-96,7,8),'#FFFFFF');eg(c,ell(10,-96,7,8),2.6);F(c,ell(10+px*3,-95,3,3),IP);G.group([(poly([(20,-98),(44,-90),(20,-84)]),'#F2A03C')],lw=lw*.7);c.restore()
def camel(c,x,y,a=0.,s=1.,t=0,sl=1,px=-.5):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,LW);B1,B2='#D9A860','#A87A40';lg=((-90,-26),(-60,20),(60,-20),(92,30)) if sl else ((-90,0),(-60,0),(60,0),(92,0));[G.group([(tube([(hx,-150),(hx+d*.6,-76),(hx+d,-8)],[17,12,10]),B1 if i%2 else B2)]) for i,(hx,d) in enumerate(lg)]
    G.group([(tube([(110,-190),(170,-180),(186,-250),(196,-320)],[34,30,22,20]),B1)]);G.group([(blob([(-130,-170),(-110,-220),(-70,-230),(-40,-296),(0,-236),(40,-300),(76,-226),(120,-214),(130,-160),(80,-126),(-90,-124)]),B1)],[(blob([(-140,-150),(0,-150),(140,-160,0),(140,-90,0),(-140,-90,0)]),B2)]);G.group([(blob([(-60,-250,0),(-20,-262),(10,-236),(50,-262),(70,-236,0),(60,-170,0),(-56,-170,0)]),'#D8503F')],[(rrect(-80,-196,170,14,0),'#F2C24A')])
    G.group([(blob([(172,-340),(200,-362),(250,-346),(280,-322),(270,-300),(216,-296),(176,-306)]),B1)]);G.group([(blob([(180,-352,0),(170,-378),(188,-364)]),B2)]);F(c,ell(214,-338,11,12),'#FFFFFF');eg(c,ell(214,-338,11,12),3.);F(c,ell(214+px*5,-336,4.4,4.4),IP);crv(c,[(244,-306),(262,-300),(278,-308)],3.4);c.restore()
def whale(c,x,y,a=0.,s=1.,t=0,px=.5,o=0.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,LW/s**.4);G.group([(blob([(-420,-150),(-520,-250),(-600,-240,0),(-540,-170),(-600,-90,0),(-500,-110)]),'#4A6FA8')]);b=blob([(-440,-130),(-300,-230),(0,-300),(260,-270),(380,-150),(340,-20),(100,0),(-200,-20),(-400,-90)]);G.group([(b,'#5A84BC')],[(blob([(400,-110),(200,-70),(0,-60),(-200,-60),(-420,-90),(-300,30,0),(400,30,0)]),'#E8EEF2')]+[(tube([(330-i*56,-60+abs(i-1)*4),(300-i*60,10)],[3,3]),'#9AB0C8') for i in range(6)])
    G.group([(blob([(60,-70),(110,-40),(60,60),(0,80),(10,0)]),'#4A6FA8')]);F(c,ell(270,-150,17,18),'#FFFFFF');eg(c,ell(270,-150,17,18),4.);F(c,ell(270+px*7,-148,7,7),IP);crv(c,[(200,-88),(300,-84),(372,-120)],4.4) if o<.05 else (F(c,ell(330,-92,34,30*o),'#5A2038'),eg(c,ell(330,-92,34,30*o),4.));c.restore()
def cow(c,x,y,a=0.,s=1.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,LW);[G.group([(rrect(hx,-60,20,60,4),'#F6F0E4')],[(rrect(hx,-12,20,14,0),'#4A3A48')]) for hx in(-70,-40,34,62)];G.group([(blob([(-90,-90),(-80,-150),(0,-158),(80,-152),(96,-110),(80,-50),(-80,-48)]),'#F6F0E4')],[(ell(-40,-120,30,24),'#4A3A48'),(ell(40,-80,26,20),'#4A3A48')]);G.group([(blob([(84,-150),(110,-176),(146,-160),(156,-120),(130,-100),(96,-112)]),'#F6F0E4')],[(ell(146,-118,20,16),'#F2A0A8')]);[F(c,ell(ex,-146,6,7),IP) for ex in(116,134)];G.group([(ell(20,-44,18,12),'#F2A0A8')]);c.restore()
def tower_(c,x,y,a,s=1.,lw=LW):
    """famous for one thing"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,lw);G.group([(rrect(-90,-70,180,74,4),'#F2E8D6')],[(rrect(30,-80,90,90,0),'#CDBCA8')])
    for i in range(6): yy=-74-i*78;G.group([(rrect(-78,yy-70,156,72,3),'#F2E8D6')],[(rrect(26,yy-80,80,90,0),'#CDBCA8')]);[F(c,blob([(-64+j*24,yy-2,0),(-64+j*24,yy-34),(-55+j*24,yy-46),(-46+j*24,yy-34),(-46+j*24,yy-2,0)]),'#8E7C8A') for j in range(6)];ln(c,[(-84,yy-70),(84,yy-70)],6)
    G.group([(rrect(-54,-600,108,60,3),'#F2E8D6')],[(rrect(18,-610,60,80,0),'#CDBCA8')]);[F(c,blob([(-38+j*30,-542,0),(-38+j*30,-570),(-28+j*30,-582),(-18+j*30,-570),(-18+j*30,-542,0)]),'#8E7C8A') for j in range(3)];c.restore()
def tourist(c,x,y,q,t=0,s=1.):
    """holds things up in photographs"""
    c.save();c.translate(x,y);c.rotate(q.get('rot',0.));c.scale(s,s);G=G_(c,LW);[G.group([(tube([(k*13,-90),(k*17,-46),(k*17,-8)],[14,11,9]),'#E8B08A')]) for k in(-1,1)];[G.group([(blob([(k*17-13,-12,0),(k*17-15,0,0),(k*17+22,0,0),(k*17+20,-10),(k*17+4,-15)]),'#F6F0DC')]) for k in(-1,1)];G.group([(rrect(-32,-116,64,46,5),'#5A8A7E')]);G.group([(blob([(-34,-192),(-40,-104,0),(40,-104,0),(34,-192),(0,-204)]),'#F2C24A')],[(ell(-14+i*18,-172+(i%2)*28,9,9),'#D8503F') for i in range(3)])
    [G.group([(p,'#E8B08A') for p in handp(h,a,'flach',.9,1)]+[(tube([(k*30,-180),((k*30+h[0])/2,(-180+h[1])/2+8),h],[10,9,8]),'#E8B08A')]) for k,h,a in q['arms']];G.group([(blob([(-30,-230),(0,-262),(30,-230),(26,-206),(0,-196),(-26,-206)]),'#E8B08A')]);G.group([(blob([(-44,-236,0),(-26,-250),(-20,-274),(20,-274),(26,-250),(44,-236,0),(0,-244)]),'#F6F0DC')])
    for k in(-11,11): F(c,ell(k+4,-226,7,8),'#FFFFFF');eg(c,ell(k+4,-226,7,8),2.6);F(c,ell(k+4+q.get('px',.4)*3,-226+q.get('py',0.)*3,3,3),IP)
    o=q.get('o',0.);crv(c,[(-10,-211),(4,-206),(16,-212)],3.) if o<.1 else (F(c,ell(4,-208,8,8*o),'#5A2038'),eg(c,ell(4,-208,8,8*o),2.6));c.restore()
# ------------------------------------------------------------------ shots at the station
def pole(c):
    moonb(c,1840.,120.,80,0,1.,True,4.);G=G_(c,4.);X=2080.;G.group([(rrect(X-13,-260,26,GR+270,0),'#8A5E48')],[(rrect(X+3,-260,20,GR+270,0),'#6A4434')]);[G.group([(rrect(X-120,yy,240,18,3),'#8A5E48')]) for yy in(-210,-140)];[G.group([(rrect(X+a,yy-22,14,22,4),'#D9D3DE')]) for a in(-104,-50,40,92) for yy in(-210,-140)];[crv(c,[(X+a,yy-20),(X+a+700,yy+70),(X+a+1500,yy-20)],3.) for a in(-97,99) for yy in(-210,)]
def two_chairs(c): chair(c,1660,FY-4,-1);chair(c,1900,FY-4,-1,'#D8705E')
def slumped(t,**k): return dict(lid=(.42,.42),**k)
LSIT=dict(p=(0.,92.),c=(-2.,94.),h=(0.,98.),fl=(58.,0.,0.),fr=(112.,0.,0.),kn=-1)
TSIT=dict(p=(0.,-34.),c=(8.,-26.),h=(4.,-26.),fl=(18.,-22.,-.5),fr=(66.,-22.,-.5))
def shotA(t):
    """hungry"""
    cam=(Ch((0,.62,1,'hold'),(6,1.05,GRM-10,'soft'),(PKT,1.45,12,'soft'))(t),Ch((0,1150.,1,'hold'),(6,1700.,GRM-10,'soft'),(PKT,1700.,12,'soft'))(t),Ch((0,480.,1,'hold'),(6,680.,GRM-10,'soft'),(PKT,690.,12,'soft'))(t));gr=GRM<=t<GRM+12;v=3*sin(t*2.4) if gr else 0
    lq=Ch((0,dict(at=(1660.,FY-8),face=-1,**LSIT,yaw=.55,px=.2,py=.2,lid=(.5,.5),hl=(-60.,-160.),hr=(70.,-160.),m=ME(12,0,-.2)),1,'hold'),(GRM+4,dict(at=(1660.,FY-8),face=-1,**LSIT,yaw=-.6,px=-.8,py=.4,lid=(.2,.2),brow=.5,hl=(-60.,-160.),hr=(70.,-160.),m=ME(12,0,-.2)),6,'soft'),(LKM,dict(at=(1660.,FY-8),face=-1,**LSIT,yaw=.6,px=.8,py=-.2,lid=(.15,.15),brow=.5,hl=(-60.,-160.),hr=(70.,-160.),m=ME(14,0,.4)),7,'soft'),(PKT,dict(at=(1660.,FY-8),face=-1,**LSIT,yaw=.3,nod=.5,px=.2,py=.9,lid=(.3,.3),hl=(-60.,-160.),hr=(24.,-190.),kr='griff',ar=2.4,br=-1,m=ME(12,0,-.2)),6,'soft'),(MTH-2,dict(at=(1660.,FY-8),face=-1,**LSIT,yaw=.4,nod=-.4,px=.4,py=-.8,lid=(.1,.1),brow=.8,hl=(-60.,-160.),hr=(40.,-200.),kr='offen',ar=.2,br=-1,m=ME(12,.2,-.2)),4,'pop'),(COINU,dict(at=(1660.,FY-8),face=-1,**LSIT,yaw=.5,px=.6,py=-.4,lid=(.1,.1),brow=.7,hl=(-60.,-160.),hr=(84.,-330.),kr='griff',ar=-1.2,br=1,m=ME(18,.2,.9)),6,'pop'))(t)
    tq=Ch((0,dict(at=(1900.,FY-8),face=-1,**TSIT,yaw=.5,px=.2,py=.2,lid=(.5,.5),hl=(-50.,-60.),hr=(60.,-60.),m=ME(12,0,-.2)),1,'hold'),(GRM-2,dict(at=(1900.,FY-8),face=-1,**TSIT,yaw=.3,nod=.6,px=.1,py=.9,lid=(.2,.2),brow=.4,hl=(-20.,-88.),hr=(26.,-88.),kl='flach',kr='flach',m=ME(12,0,-.6)),6,'soft'),(LKM+3,dict(at=(1900.,FY-8),face=-1,**TSIT,yaw=.6,px=.8,py=-.2,lid=(.1,.1),brow=.5,hl=(-20.,-88.),hr=(26.,-88.),kl='flach',kr='flach',m=ME(14,.2,.4)),7,'soft'),(COINU+3,dict(at=(1900.,FY-8),face=-1,**TSIT,yaw=.6,px=.8,py=-.6,lid=(.0,.0),brow=.8,hl=(-60.,-160.),hr=(66.,-160.),kl='faust',kr='faust',bl=-1,m=ME(22,.7,1.,0,1)),5,'pop'))(t);tq['c']=(tq['c'][0]+v,tq['c'][1])
    def f(c):
        pole(c);spot(c,VX,VY+4,170);machine(c,t,{});two_chairs(c);spot(c,1660,FY,80);spot(c,1900,FY,90);K_(c,'tub',tq,t);gr and [crv(c,[polar((1880,FY-120),a,130+i*22+3*(t%4)) for a in np.arange(pi-.5,pi+.55,.25)],5-i,'#FFF6DC',.9-.25*i) for i in range(3)]
        K_(c,'lank',lq,t,hand=(lambda c_,o:coin(c_,o[1][0][0]+10,o[1][0][1]-24,14,1.,.6+.4*sin(t*.8))) if t>=COINU else None)
        if t>=MTH: u=t-MTH;moth(c,1650+u*9+20*sin(u*.5),FY-210-u*17,t,.085)
    return world(cam,f)
def press(t,s0,ka,kb):
    """somebody long at the keys"""
    x=1560.;return Ch((s0-14,dict(at=(x,FY-4),face=-1,yaw=.6,px=.7,py=.3,nod=.3,h=(20.,16.),lid=(.2,.2),brow=.3,hr=(140.,-262.),kr='griff',ar=.2,br=1,hl=(-40.,-150.),m=ME(14,0,.6)),1,'hold'),(s0-4,dict(at=(x,FY-4),face=-1,yaw=.6,px=.7,py=.4,nod=.4,h=(30.,22.),c=(14.,4.),lid=(.2,.2),brow=.3,hr=(156.,-256.),kr='griff',ar=.1,br=1,hl=(-40.,-150.),m=ME(14,0,.6)),5,'soft'),(ka-3,dict(at=(x,FY-4),face=-1,yaw=.6,px=.7,py=.2,nod=.2,h=(20.,12.),c=(8.,2.),lid=(.2,.2),brow=.3,hr=(136.,-372.),kr='zeig',ar=.1,br=1,hl=(-40.,-150.),m=ME(14,0,.7)),6,'soft'),(kb+5,dict(at=(x,FY-4),face=-1,yaw=.6,px=.8,py=.2,nod=.2,h=(36.,50.),c=(10.,10.),lid=(.0,.0),brow=.9,hr=(60.,-180.),kr='faust',ar=-1.2,br=-1,hl=(-44.,-180.),kl='faust',al=-1.2,m=ME(18,.3,1.)),7,'soft'))(t)
def vq(t,s0,ka,kb,tr,hg):
    q={}
    if t>=ka: q['txt']='C4'
    if ka<=t<ka+4: q['key']=4
    if kb<=t<kb+4: q['key']=3
    if tr<=t<hg: u=(t-tr)/float(hg-tr);q.update(st='turn',u=u)
    if t>=hg: q.update(st='hang',sw=swing(t,((hg,.5),)))
    return q
def shotB(t):
    """C. four."""
    q=vq(t,SLOT,K1_,K2_,TURN,HANG);cam=(Ch((0,1.25,1,'hold'),(K2_,1.9,14,'soft'),(HANG,2.3,5,'pop'))(t),Ch((0,1430.,1,'hold'),(K2_,1370.,14,'soft'),(HANG,1350.,5,'pop'))(t),Ch((0,650.,1,'hold'),(K2_,690.,14,'soft'),(HANG,690.,5,'pop'))(t));lq=press(t,SLOT,K1_,K2_)
    for f in(K1_,K2_):
        if f-1<=t<f+2: lq['hr']=(lq['hr'][0]+12,lq['hr'][1])
    tq=Ch((B,dict(at=(1130.,FY+6),face=1,yaw=.6,px=.7,py=-.4,lid=(.05,.05),brow=.7,hl=(-60.,-150.),hr=(60.,-150.),kl='faust',kr='faust',bl=-1,m=ME(20,.2,1.,0,1)),1,'hold'),(TURN,dict(at=(1130.,FY+6),face=1,yaw=.6,px=.8,py=-.2,lid=(.0,.0),brow=.9,hl=(-30.,-190.),hr=(30.,-190.),kl='faust',kr='faust',al=-1.2,ar=-1.9,m=ME(24,.5,1.,0,1)),6,'pop'))(t)
    if t>=HANG+3: tq.update(m=ME(12,.0,-.3),brow=.5);lq.update(m=ME(10,0,-.2),brow=.5)
    def f(c):
        pole(c);spot(c,VX,VY+4,170);machine(c,t,q);spot(c,1130,FY+10,90);spot(c,1560,FY,70);K_(c,'tub',tq,t);K_(c,'lank',lq,t,hand=(lambda c_,o:coin(c_,o[1][0][0]+14,o[1][0][1]-6,13,.5)) if t<SLOT else None)
        if HANG<=t<HANG+5: [ln(c,[polar((VX+30,VY-178),a,34),polar((VX+30,VY-178),a,54)],3.4,'#FFF6DC') for a in(-2.6,-1.9,-1.2,-.5)]
    return world(cam,f,sk=shk(t,((HANG,8),(SLOT,4))))
def glass(c,t):
    """from where the bar is"""
    F(c,poly([(700,200),(1960,200),(1960,1000),(700,1000)]),'#FFE6A8',.16);[F(c,poly([(x,200),(x+90,200),(x-120,1000),(x-210,1000)]),'#FFFFFF',.12) for x in(1010,1160,1620)]
    for y,h in((180,170),(828,240)): F(c,rrect(700,y,1300,h,0),'#E8C88A')
    F(c,rrect(700,338,1300,16,0),'#B8A0A8');F(c,rrect(700,822,1300,16,0),'#B8A0A8');ln(c,[(700,354),(2000,354)],4);ln(c,[(700,822),(2000,822)],4)
    for x,cl,cd in((1010,'#4A7FA8','#2E5678'),(1610,'#7AA860','#4E7A40')): p=rrect(x-62,560,124,262,18);F(c,p,cl);inside(c,p,lambda:F(c,rrect(x+16,540,80,300,0),cd));eg(c,p,4.);[eg(c,ell(x+i*9,672-i*10,84,104),5,'#8E8AA0') for i in range(3)]
    [eg(c,ell(1322+i*9,560-i*10,58,72),5,'#8E8AA0') for i in range(3)]
def shotC(t):
    """two faces and a reflection"""
    cam=(Ch((0,1.9,1,'hold'),(C,2.1,D-C,'soft'))(t),1330.,590.)
    b=BL1<=t<BL1+4 or BL2<=t<BL2+4;lq=dict(at=(1420.,FY+2),face=-1,yaw=.1,nod=.3,px=.0,py=.5,lid=(.12,.12) if not b else (1.,1.),brow=.3,m=ME(12,0,-.2),hl=(-60.,-150.),hr=(60.,-150.));tq=dict(at=(1215.,FY-84),face=1,yaw=.05,nod=.2,px=.1,py=.5,lid=(.12,.12) if not(BL2-3<=t<BL2+1) else (1.,1.),brow=.3,m=ME(14,0,-.3),hl=(-60.,-60.),hr=(60.,-60.))
    def f(c): K_(c,'lank',lq,999);K_(c,'tub',tq,999);glass(c,t);bar(c,1322,700+3*sin((t-C)*.3),.36+.22*math.exp(-(t-C)/24.)*sin((t-C)*.5),1.35,4.)
    return world(cam,f,amb=1.)
def shotD(t):
    """hello?"""
    q=dict(st='hang',sw=swing(t,((TAP,.10),(BONK,.35),(KIK,.7))),txt='C4');cam=(1.32,1390.,640.);hopp=clamp((t-HOP)/4.);j=30*abs(sin((t-HOP)*.42)) if t>=HOP else 0
    lq=Ch((D,dict(at=(1530.,FY-4),face=-1,yaw=.6,px=.7,py=.4,nod=.3,h=(40.,30.),c=(16.,6.),lid=(.2,.2),hr=(130.,-280.),kr='zeig',ar=.1,br=1,hl=(-40.,-150.),m=ME(12,0,-.2),fl=(-20.,0.,0.),fr=(20.,0.,0.)),1,'hold'),(BONK+4,dict(at=(1540.,FY-4),face=-1,yaw=.6,px=.7,py=.1,lid=(.3,.3),ang=.6,hr=(60.,-160.),kr='faust',hl=(-50.,-160.),kl='faust',m=ME(14,0,-.6),fl=(-20.,0.,0.),fr=(20.,0.,0.),h=(0.,0.),c=(0.,0.)),6,'soft'),(KIK-6,dict(at=(1540.,FY-4),face=-1,yaw=.6,px=.7,py=.4,lid=(.3,.3),ang=.7,hr=(80.,-260.),kr='faust',hl=(-90.,-280.),kl='faust',bl=-1,br=1,m=ME(14,0,-.6),fl=(-6.,0.,0.),fr=(-120.,-60.,1.1),c=(10.,0.),h=(16.,0.)),6,'soft'),(KIK,dict(at=(1540.,FY-4),face=-1,yaw=.6,px=.7,py=.5,lid=(.3,.3),ang=.7,hr=(60.,-240.),kr='faust',hl=(-90.,-300.),kl='faust',bl=-1,br=1,m=ME(16,.4,-.6),fl=(-6.,0.,0.),fr=(92.,-70.,-.7),c=(-14.,0.),h=(-20.,0.)),2,'snap'),(HOP-1,dict(at=(1570.,FY-4),face=-1,yaw=.3,px=.0,py=.6,lid=(1.,1.),brow=1.,hr=(66.,-150.),kr='griff',ar=1.2,hl=(16.,-150.),kl='griff',al=1.6,m=ME(18,1.,-1.),fl=(-6.,0.,0.),fr=(44.,-118.,.2),c=(16.,14.),h=(26.,20.)),4,'pop'))(t)
    if TAP-2<=t<TAP+8: lq['hr']=(130.+16*max(0,sin((t-TAP)*1.6)),-280.)
    if t>=HOP: lq['at']=(1570.+8*(t-HOP)*.6,FY-4-j)
    tq=Ch((D,dict(at=(1110.,FY+6),face=1,yaw=.6,px=.8,py=-.2,lid=(.2,.2),hl=(-60.,-60.),hr=(60.,-60.),m=ME(14,0,-.2)),1,'hold'),(BONK-7,dict(at=(1120.,FY+6),face=1,yaw=.5,px=.8,py=-.1,lid=(.3,.3),ang=.5,hl=(-60.,-60.),hr=(20.,-236.),kr='faust',ar=-2.,br=1,m=ME(14,0,-.5),c=(-10.,0.),h=(-16.,0.)),5,'soft'),(BONK-1,dict(at=(1120.,FY+6),face=1,yaw=.6,px=.8,py=-.1,lid=(.3,.3),ang=.5,hl=(-60.,-60.),hr=(96.,-196.),kr='faust',ar=.1,br=1,m=ME(14,.3,-.5),c=(14.,0.),h=(24.,4.)),2,'snap'),(BONK+8,dict(at=(1110.,FY+6),face=1,yaw=.6,px=.8,py=-.2,lid=(.2,.2),hl=(-60.,-60.),hr=(60.,-60.),m=ME(14,0,-.4)),7,'soft'),(HOP,dict(at=(1110.,FY+6),face=1,yaw=.6,px=.9,py=-.3,lid=(.1,.1),brow=.8,hl=(-60.,-60.),hr=(60.,-60.),m=ME(12,.3,-.4)),4,'pop'))(t);a=.02*sin((t-BONK)*1.4)*math.exp(-(t-BONK)/5.) if t>=BONK else 0;a+=.05*sin((t-KIK)*1.4)*math.exp(-(t-KIK)/5.) if t>=KIK else 0
    def f(c):
        pole(c);spot(c,VX,VY+4,170);machine(c,t,q,a);spot(c,1110,FY+10,90);spot(c,lq['at'][0],FY,60);K_(c,'tub',tq,t);K_(c,'lank',lq,t)
        for ff,x,y in((BONK,VX-150,VY-230),(KIK,VX+152,VY-90)):
            if ff<=t<ff+4: F(c,poly([polar((x,y),i*pi/8+t,(70 if i%2==0 else 34)*(1-(t-ff)/6.)) for i in range(16)]),'#FFF6DC')
    return world(cam,f,sk=shk(t,((BONK,8),(KIK,16))))
def shotE(t):
    """with a shoulder"""
    a=Ch((0,0.,1,'hold'),(LN1,.12,5,'pop'),(LN1+7,.04,4,'soft'),(LN2,.22,6,'pop'),(LN2+8,.10,4,'soft'),(LN3,.36,8,'soft'),(OVR,.42,4,'lin'),(OVR+3,1.545,6,'fall'),(UPA,1.545,1,'hold'),(UPA+1,0.,9,'soft'))(t);sw=swing(t,((LN1,.7),(LN2,.9),(LN3,.9),(FLAT,.8),(UPA+9,.9)))+ (-a if t<FLAT else 0)*.8;q=dict(st='hang',sw=sw,txt='C4');cam=(Ch((0,1.12,1,'hold'),(LKD-2,1.2,8,'soft'),(ST_-2,1.75,8,'soft'))(t),Ch((0,1430.,1,'hold'),(OVR,1520.,8,'soft'),(ST_-2,1400.,8,'soft'))(t),Ch((0,640.,1,'hold'),(ST_-2,690.,8,'soft'))(t))
    psh=t<OVR+4;hx=lambda y:VX-150+(y)*sin(a)
    lq=Ch((E_,dict(at=(1090.,FY-10),face=1,yaw=.6,px=.7,py=.1,lid=(.3,.3),ang=.4,c=(60.,16.),h=(96.,40.),hl=(130.,-270.),hr=(140.,-300.),kl='flach',kr='flach',al=-.2,ar=-.2,bl=1,br=1,fl=(-130.,0.,0.),fr=(-20.,0.,0.),m=ME(14,.1,-.6)),1,'hold'),(OVR+3,dict(at=(1090.,FY-10),face=1,yaw=.6,px=.8,py=.4,lid=(0.,0.),ang=0.,brow=1.,c=(30.,0.),h=(40.,0.),hl=(60.,-300.),hr=(110.,-300.),kl='offen',kr='offen',al=-.6,ar=-.6,bl=-1,br=1,fl=(-40.,0.,0.),fr=(30.,0.,0.),m=ME(14,.7,-.6)),5,'pop'),(LKD,dict(at=(1330.,FY-10),face=1,yaw=.6,nod=.6,px=.8,py=.9,lid=(.2,.2),ang=0.,brow=.4,c=(20.,10.),h=(40.,40.),hl=(-40.,-160.),hr=(70.,-150.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,fl=(-30.,0.,0.),fr=(30.,0.,0.),m=ME(12,0,-.4)),10,'soft'),(UPA-2,dict(at=(1330.,FY-10),face=1,yaw=.6,nod=.6,px=.8,py=.9,lid=(.4,.4),ang=.3,brow=0.,c=(46.,60.),h=(80.,110.),hl=(120.,-80.),hr=(150.,-70.),kl='griff',kr='griff',al=.5,ar=.5,bl=-1,br=-1,fl=(-60.,0.,0.),fr=(40.,0.,0.),m=ME(14,0,-.6)),5,'soft'),(UPA+3,dict(at=(1080.,FY-10),face=1,yaw=.6,px=.8,py=.1,lid=(.3,.3),ang=0.,brow=.3,c=(0.,0.),h=(0.,0.),hl=(-40.,-160.),hr=(70.,-250.),kl='ruhe',kr='flach',al=None,ar=-.1,bl=1,br=1,fl=(-20.,0.,0.),fr=(20.,0.,0.),m=ME(12,0,-.3)),8,'soft'))(t)
    fx=1600.;tq=dict(at=(1560. if t<OVR+99 else 0,FY+8),face=-1,yaw=.6,px=.8,py=-.6,lid=(.2,.2),brow=.3,hl=(-20.,-190.),hr=(60.,-190.),kl='offen',kr='offen',bl=-1,br=1,m=ME(14,0,.4)) # he calls directions
    if LN1<=t<LN3: w=sin(t*.5);tq.update(hr=(80.,-200.+20*w),kr='flach',ar=-.4+.4*w)
    if t>=LN3+4: tq.update(lid=(0.,0.),brow=1.,m=ME(18,.9,-1.),hl=(-70.,-250.),hr=(70.,-250.),px=.3,py=-.9,pr=.7)
    sqd=t>=OVR+7;up=t>=UPA+6
    def flat(c): # what's left of him
        G=G_(c,3.6);x=1640.;y=FY-2;c.save();c.translate(x,y);c.scale(1,.22);G.group([(ell(0,0,170,150),'#7C7684')],[(ell(10,20,110,96),'#D8D2CE')]);G.group([(ell(-190,-10,70,72),'#F1ECE4')],[(ell(-190,-40,20,60),'#3A3444'),(ell(-190,40,20,40),'#3A3444')]);[G.group([(ell(150,k*70,60,40),'#3E5C86')]) for k in(-1,1)];c.restore();[crv(c,[(1446+d,FY-6),(1452+d,FY-2),(1458+d,FY-6)],3.) for d in(-6,16)]
    pop=t>=ST_-1;tq2=dict(at=(1610.,FY+6),face=-1,yaw=.5,px=.8,py=0.,lid=(.45,.3),brow=(.2,.8),hl=(-60.,-60.),hr=(60.,-60.),m=ME(14,0,-.7),sq=1.)
    def f(c):
        pole(c)
        if t<OVR+7: spot(c,VX,VY+4,170)
        if not sqd: spot(c,1560,FY+10,90);K_(c,'tub',tq,t)
        elif t<ST_-1: flat(c)
        if t>=ST_-1: u=EASE['pop'](clamp((t-ST_+1)/6.));spot(c,1610,FY+10,90);c.save();c.translate(1610,FY+6);c.scale(2-u,max(.15,u));c.translate(-1610,-FY-6);K_(c,'tub',tq2,t);[F(c,rrect(1584+(i%2)*24,FY-128+(i//2)*22,18,16,3),'#4A3A58',.5) for i in range(6)];c.restore()
        machine(c,t,q,a);spot(c,lq['at'][0],FY-6,60);K_(c,'lank',lq,t)
        if OVR+8<=t<OVR+18: u=(t-OVR-8)/10.;[F(c,ell(VX+140+i*60+(i-5)*40*u,FY-6-30*u*(i%3),34*(1-u),24*(1-u)),'#D8A8A0',.8) for i in range(11)]
    return world(cam,f,sk=shk(t,((OVR+8,34),(UPA+10,12))))
# ------------------------------------------------------------------ the station, on its side
def tilted(c,t,r):
    """what slides when the ground does. r: how steep"""
def shotF(t):
    """what's under the machine can be tilted too"""
    r=Ch((0,0.,1,'hold'),(CR1,.09,4,'pop'),(CR2,.18,4,'pop'),(CR3,.28,5,'pop'))(t);ap=lambda f,v0=0.:max(0,t-f)**1.7*v0;q=dict(st='hang',sw=swing(t,((CR1,.6),(CR2,.8),(CR3,1.)))-r*.8,txt='C4');cam=(.80,1190.,560.)
    crk=sum(EASE['snap'](clamp((t-f+3)/5.)) for f in(CR1,CR2,CR3));pm=(crk%1.)
    lq=dict(at=(590.-150,FY+8),face=1,yaw=.6,px=.7,py=.1,lid=(.3,.3),ang=.3,c=(30.,26.-20*sin(crk*pi*2)),h=(56.,40.-30*sin(crk*pi*2)),hl=(110.,-150.+60*sin(crk*2*pi)),hr=(124.,-146.+60*sin(crk*2*pi)),kl='griff',kr='griff',bl=1,br=1,m=ME(14,.1,-.5),fl=(-60.,0.,0.),fr=(40.,0.,0.));see=t>=CHK
    tx=1470.+ap(CR2,1.1);tq=dict(at=(min(tx,1480.) if t<CR2 else 1200.-0,FY+6),face=1,yaw=.5,px=.8,py=-.2,lid=(.2,.2),brow=.5,hl=(-70.,-210.),hr=(70.,-210.),kl='offen',kr='offen',bl=-1,br=1,m=ME(14,.5,-.6)) 
    tq=dict(at=(1130.,FY+6),face=1,yaw=.6,px=.8,py=-.2,lid=(.1,.1),brow=.6,hl=(-60.,-90.),hr=(84.,-150.),kr='griff',ar=-.2,br=1,m=ME(14,.3,-.5),c=(-10.*abs(r)*3,0.),h=(-14.*abs(r)*3,0.),fl=(-50.,0.,0.),fr=(44.,0.,0.))
    if see: lq.update(px=.9,py=-.3,ang=0.,brow=.4,hl=(-40.,-150.),hr=(60.,-150.),kl='ruhe',kr='ruhe',c=(0.,0.),h=(10.,0.));tq.update(lid=(.45,.45),brow=0.,m=ME(14,0,-.7),py=.1)
    def f(c):
        pole(c);G=G_(c,4.);x0=640.;ln(c,[(x0,FY+30),(x0,FY-10)],9);G.group([(rrect(x0-40,FY+16,90,24,4),'#4A4058')]);G.group([(tube([(x0,FY+6),(x0-92,FY-120+60*sin(crk*2*pi))],[8,7],False),'#D8503F')]);[G.group([(poly([(x0-26,FY+10-i*0),(x0+26,FY+10),(x0,FY-34)]),'#E8A93C')]) for i in(0,)]
        spot(c,VX,VY+4,170);machine(c,t,q)
        for i,(xx,sp,y_) in enumerate(((1660.,1.5,-4.),(1900.,1.9,-4.))): d=ap(CR2+i*2,sp);chair(c,xx+d,FY+y_,-1,('#4A7FA8','#D8705E')[i])
        # the lamp goes
        if t<GLB: globe(c,1.,r*0)
        else: u=t-GLB;X=SX+20*u+1.1*u*u;Y=SY+min(560,3.0*u*u) if u<14 else SY+560-abs(sin((u-14)*.35))*90;c.save();c.translate(X-SX,Y-SY);globe(c,1.,0,SR_);c.restore()
        [F(c,rrect(760+ap(CR1+i*2,1.6)+i*50,FY-8-(i%2)*10,26,40,5),('#D8503F','#4A7FA8','#7AA860','#F2C24A')[i%4]) for i in range(6)] if t>=CR1 else None
        spot(c,1130,FY+10,90);K_(c,'tub',tq,t);K_(c,'lank',lq,t)
    return world(cam,f,r,sk=shk(t,((CR1,14),(CR2,16),(CR3,20),(GLB+14,10))))
def shotG(t):
    """thinking"""
    cam=(Ch((0,1.3,1,'hold'),(LKUP+4,1.05,10,'soft'),(NO-4,1.35,10,'soft'))(t),1600.,Ch((0,700.,1,'hold'),(LKUP+4,560.,10,'soft'),(NO-4,690.,10,'soft'))(t));q=dict(st='hang',sw=.04*sin(t*.2),txt='C4');mx_,my_=1960.,120.
    LS=dict(p=(0.,168.),c=(4.,172.),h=(8.,180.),fl=(120.,-2.,-.1),fr=(176.,-2.,-.1),kn=-1);TS=dict(p=(0.,36.),c=(6.,40.),h=(6.,44.),fl=(44.,-4.,-.5),fr=(96.,-4.,-.5))
    lq=Ch((G,dict(at=(1560.,FY),face=-1,**LS,nod=.4,yaw=.5,px=.5,py=.5,lid=(.55,.55),hl=(-60.,-60.),hr=(50.,-70.),m=ME(12,0,-.5)),1,'hold'),(LKUP,dict(at=(1560.,FY),face=1,**LS,yaw=.5,nod=-.8,px=.6,py=-.9,lid=(.1,.1),brow=.7,hl=(-60.,-60.),hr=(50.,-70.),m=ME(12,.2,-.1)),1,'hold'),(PNT,dict(at=(1560.,FY),face=1,**LS,yaw=.6,nod=-.6,px=.8,py=-.7,lid=(.2,.2),brow=(1.,.2),hl=(-60.,-60.),hr=(120.,-250.),kr='zeig',ar=-.9,br=1,m=ME(18,0,1.)),6,'pop'),(YES-6,dict(at=(1560.,FY),face=1,**LS,yaw=.6,nod=0.,px=.9,py=.1,lid=(.3,.3),brow=(.9,.2),hl=(-60.,-60.),hr=(90.,-120.),kr='flach',ar=.4,br=1,m=ME(18,0,1.)),6,'soft'))(t);nd=.6*abs(sin((t-YES)*.7)) if YES<=t<YES+14 else 0;lq['nod']=lq['nod']+nd;lq['h']=(lq['h'][0],lq['h'][1]+12*nd)
    tq=Ch((G,dict(at=(1790.,FY+4),face=-1,**TS,yaw=.4,px=.4,py=.5,lid=(.55,.55),hl=(-50.,-40.),hr=(50.,-40.),m=ME(14,0,-.6)),1,'hold'),(PNT+4,dict(at=(1790.,FY+4),face=-1,**TS,yaw=-.4,nod=-.6,px=-.6,py=-.8,lid=(.1,.1),brow=.6,hl=(-50.,-40.),hr=(50.,-40.),m=ME(12,.2,-.3)),6,'soft'),(NO-2,dict(at=(1790.,FY+4),face=-1,**TS,yaw=.5,nod=0.,px=.8,py=0.,lid=(.05,.05),brow=.9,hl=(-50.,-40.),hr=(50.,-40.),m=ME(12,.0,-.7)),5,'soft'))(t)
    if NO<=t<NO+12: tq['yaw']=.5*cos((t-NO)*1.1)
    def f(c):
        pole(c);spot(c,VX,VY+4,170);machine(c,t,q);spot(c,1560,FY,90);spot(c,1790,FY+6,90);K_(c,'tub',tq,t);K_(c,'lank',lq,t)
        if SGH<=t<SGH+10: u=(t-SGH)/10.;F(c,ell(1470-60*u,FY-230,20+16*u,14+10*u),'#FFF6DC',.6*(1-u))
    return world(cam,f)
# ------------------------------------------------------------------ give me a place to stand
ST2=stars_(4,520,2400,1500)
def space(c): c.drawRect(skia.Rect.MakeXYWH(-1300,-900,2600,1800),skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0,-700),(0,800)],colors=[col('#0C0A24'),col('#1E1650'),col('#4A2A78')],positions=[0,.6,1.])));[F(c,ell(x-1200,y-750,r,r),('#FFF6DC','#CFE4FF')[k>.6],.9) for x,y,r,k in ST2]
def planet(c,x,y,R,rot,t=0):
    """small, but somebody has to live there"""
    G=G_(c,5.);[F(c,ell(x,y,R*k,R*k),'#7CC8F0',.10) for k in(1.07,1.14)];c.save();c.translate(x,y);c.rotate(math.degrees(rot));M_=ell(0,0,R,R);F(c,M_,'#3E7FB8')
    def in_():
        [F(c,blob([(px*R,py*R) for px,py in P]),cl) for P,cl in((((-.70,-.62),(-.30,-.96),(.20,-1.04),(.66,-.74),(.52,-.46),(.12,-.52),(-.10,-.34),(-.48,-.40)),'#B8748A'),(((-.92,.0),(-.60,-.16),(-.40,.10),(-.52,.46),(-.84,.40)),'#7AA860'),(((.34,.02),(.70,-.12),(.92,.20),(.62,.50),(.30,.34)),'#E8A93C'),(((-.50,.98),(-.30,.80),(.10,.76),(.44,.84),(.60,1.06),(0,1.2)),'#F6F0E4'))];[crv(c,[(px*R,py*R),(px*R+30,py*R-9),(px*R+60,py*R)],4,'#8EC0E0') for px,py in((-.2,.1),(.0,.4),(-.3,.56),(.1,-.1),(.72,.66))]
    inside(c,M_,in_);c.save();c.rotate(-math.degrees(rot));inside(c,M_,lambda:F(c,skia.Op(M_,ell(-R*.26,-R*.2,R*1.04,R*1.04),skia.PathOp.kDifference_PathOp),'#1E1650',.38));c.restore();eg(c,M_,5.)
    # the station, as seen from here
    c.save();c.translate(0,-R+4);s=R/2600.;c.scale(s*1.9,s*1.9);c.translate(-1000,-GR);G2=G_(c,9.);G2.group([(rrect(-300,GR-330,560,340,0),'#7FB8A8')]);G2.group([(rrect(-330,GR-370,620,50,6),'#F2E3C2')]);[G2.group([(rrect(x_,GR-400,34,410,0),'#EDE3D2')]) for x_ in(520,1130)];G2.group([(rrect(430,GR-480,820,100,10),'#D8705E')]);[G2.group([(rrect(x_-44,GR-230,88,232,12),'#D8503F')]) for x_ in(690,960)];G2.group([(rrect(1300,GR-300,170,310,10),'#E8A93C')]);G2.group([(rrect(1700,GR-500,34,510,0),'#EDE3D2')]);G2.group([(rrect(1580,GR-640,280,170,30),'#D8705E')]);c.restore()
    for a,h in((-.62,.13),(.55,.11),(.9,.09)): p=polar((0,0),-pi/2+a,R);q_=polar((0,0),-pi/2+a,R*(1+h));G.group([(tube([p,q_],[7,7]),'#5E8A7E')])
    for a,w in((.5+t*.004,.30),(2.7+t*.004,.24),(3.6+t*.004,.30)): P=[polar((0,0),a+w*(i/6.-.5),R*1.10) for i in range(7)];F(c,tube(P,[6,18,24,28,24,18,6]),'#FFFFFF',.92)
    c.restore()
PX,PY,PR=-330.,40.,330.;MXX,MYY,MR=250.,330.,96.
def lever(t): return Ch((H_,0.,1,'hold'),(J1,.03,3,'pop'),(J1+3,0.,5,'soft'),(J2,.06,3,'pop'),(J2+3,.01,5,'soft'),(J3,.10,3,'pop'),(GIV,.52,20,'soft'))(t) if t<K else Ch((K,.52,1,'hold'),(BACK,-.16,10,'soft'),(WOB,.07,8,'soft'),(WOB+8,-.03,6,'soft'),(WOB+13,0.,5,'soft'))(t)
def shotH(t):
    """with a pole that's long enough"""
    r=lever(t);a=.42-r*1.0 if t<K+6 else .42-.52+0*t;cam=1.0;end=polar((MXX,MYY-MR+6),-.42+r*1.5,560) if 0 else None;fx,fy=MXX,MYY-MR-6
    L1,L2=-430.,520.;a2=-.34+max(-.05,r)*.90;ang=a2;pt=lambda d:(fx+d*cos(ang),fy+d*sin(ang));px=fx+L1*cos(a2)-.46*PR*1.05;py=fy+L1*sin(a2)-.888*PR*1.05
    def jump(f0,ph): 
        for f in(J1,J2,J3):
            if f-12<=t<f: u=(t-f+12)/12.;return -110*4*u*(1-u)
        return 0.
    def f(c):
        space(c);planet(c,px,py,PR,r if t<K else r,t);G=G_(c,4.4);moonb(c,MXX,MYY,MR,-.2,1.,True,4.4);A_,B_=pt(L1),pt(L2);G.group([(tube([A_,B_],[8,8],False),'#8A5E48')],[(tube([add(A_,(0,4)),add(B_,(0,4))],[3.4,3.4],False),'#6A4434')])
        for d in(L2-20,L2-66): e1,e2=add(pt(d),polar((0,0),ang+pi/2,34)),add(pt(d),polar((0,0),ang+pi/2,-34));G.group([(tube([e1,e2],[5,5],False),'#8A5E48')]);[F(c,ell(*lp(e1,e2,v),6,6),'#D9D3DE') for v in(.05,.3,.7,.95)]
        crv(c,[pt(L2-20),add(pt(L2),(30,40+10*sin(t*.2))),add(pt(L2),(70,80+16*sin(t*.2)))],3.,'#D9D3DE')
        if t<JOFF or t>=K and t<BACK+99:
            for i,(who,d) in enumerate((('lank',L2-150),('tub',L2-250 if 1 else 0))):
                p=pt(d);j=jump(t,i);off=t>=JOFF
                if off: u=(t-JOFF)/20.;p=(lerp(p[0],px+60+i*50,u),lerp(p[1],py-PR-40,u)-240*4*u*(1-u))
                if off and u>=1: continue
                sc=.30*(1-.45*(clamp(u) if off else 0));inn=j!=0 or off or t>=GIV;q=dict(yaw=.4,px=.5,py=.3,lid=(.1,.1),brow=.6,hl=(-110.,-330.) if who=='lank' else (-90.,-230.),hr=(110.,-330.) if who=='lank' else (90.,-230.),kl='offen',kr='offen',bl=-1,br=1,m=ME(18,.7,.9 if who=='lank' else -.6)) if inn else dict(yaw=-.7 if who=='lank' else .1,px=-.7,py=.0,lid=(.3,.3),m=ME(14,0,-.2));c.save();c.translate(p[0],p[1]-6+j);c.rotate(math.degrees(ang) if not off else 200*u);c.scale(sc,sc);K_(c,who,dict(q,at=(0.,0.),face=-1),t,LW/sc*.62);c.restore()
        for f_ in(J1,J2,J3):
            if f_<=t<f_+5: p=pt(L2-190);[ln(c,[polar(p,a_,40),polar(p,a_,62+6*(t-f_))],4,'#FFF6DC') for a_ in(-2.6,-2.1,-1.,-.5)]
        if GIV<=t<K: [ln(c,[polar((px,py),-pi/2+a_,PR*1.22),polar((px,py),-pi/2+a_+.16,PR*1.22)],5,'#FFF6DC',.8) for a_ in(-.9+.06*(t%4),.2+.06*(t%4),1.1+.06*(t%4))]
        if t>=WOB: [ln(c,[polar((px,py),-pi/2+a_*(1.25+.05*(t%3)),PR*1.16),polar((px,py),-pi/2+a_*(1.25+.05*(t%3)),PR*1.3)],5,'#FFF6DC',.8) for a_ in(-1,1)]
    ck=Ch((0,.96,1,'hold'),(J3-2,.80,GIV-J3+20,'soft'),(K,.80,1,'hold'),(BACK,.92,14,'soft'))(t);return paper(layer(f,mtx(ck,60.,lerp(-50.,10.,(ck-.80)/.16),0,shk(t,((J1,10),(J2,14),(J3,20),(GIV+4,10),(BACK+6,18)))))[...,:3])
# ------------------------------------------------------------------ elsewhere
_PA={}
def paper(o):
    if 'p' not in _PA: _PA['p']=cv2.resize(brush(np.full((H//2,W//2,3),200,np.uint8),.020,7),(W,H),interpolation=cv2.INTER_CUBIC)
    return cv2.multiply(o,_PA['p'],scale=1/200.)
def scene2(f,r,cam=(1.,0.,0.),sk=(0,0)): return paper(layer(f,mtx(*cam,r,sk))[...,:3])
def shotI(t):
    if t<I2: # far south
        r=.30*EASE['soft'](clamp((t-I_-4)/10.));sl=max(0,t-I_-10)**1.8*3.2
        def f(c):
            grad(c,-1600,-1200,3200,1400,[(0,'#3E6FA8'),(1,'#CFE8F2')]);F(c,poly([(-1600,60),(-900,-160),(-500,40),(200,-240),(700,20),(1200,-120),(1700,60),(1700,300),(-1600,300)]),'#A8CCE0');F(c,rrect(-1800,140,3600,1400,0),'#EEF6FA');F(c,rrect(-1800,140,3600,16,0),'#FFFFFF');[F(c,ell(x,320+(x%7)*20,200,12),'#CFE0EC') for x in(-900,-200,500,1100)]
            for i in range(7): x=-560+i*170;v=max(0,t-I_-8-(6-i)*1)**1.7*3.6;ly=t>=I_+12+(6-i)*1;peng(c,x+v,146+(0 if not ly else 6),0,1.35,1,t,ly,-.6 if t<I_+6 else .8,.2 if not ly else 1.)
        return scene2(f,r,(1.1,60.,-10.))
    if t<I3: # everybody's favourite mistake
        r=.30*EASE['soft'](clamp((t-I2-8)/14.));fa=clamp((t-I2-22)/7.)
        def f(c):
            grad(c,-1800,-1400,3600,1700,[(0,'#5AA8C8'),(1,'#FFE2B0')]);F(c,blob([(-1800,240,0),(-900,60),(-200,150),(700,40),(1800,220,0),(1800,900,0),(-1800,900,0)]),'#7AA860');F(c,rrect(-1800,230,3600,1400,0),'#8EBC6A');[F(c,blob([(x,230,0),(x-34,60),(x,-140),(x+34,60),(x+0.1,230,0)]),'#4E7A40') for x in(-760,-640,760,900)]
            tower_(c,230,250,-.30,1.05);q=dict(arms=((-1,(60.,-226.),-.3),(1,(86.,-210.),-.3)),px=.0) if fa<=0 else dict(arms=((-1,(60.,-226.-60*fa),-.3),(1,(96.,-210.-60*fa),-.3)),px=.9,o=1.);tourist(c,-60+40*fa,252,dict(q,rot=64*fa**1.6),t,1.3);G=G_(c,4.)
            tourist(c,-560,262,dict(arms=((-1,(10.,-218.),-.4),(1,(44.,-218.),-2.6)),px=.6 if fa<=0 else .9,o=0 if fa<=0 else .8),t,1.3);G.group([(rrect(-560+14,262-1.3*250,54,38,5),'#4A4058')])
        return scene2(f,r,(1.0,-60.,-60.))
    if t<I4: # the sea went that way
        r=.26*EASE['soft'](clamp((t-I3-2)/9.));v=max(0,t-I3-6)**1.6*7
        def f(c):
            grad(c,-1800,-1400,3600,1600,[(0,'#2E2F6A'),(1,'#D8748C')]);F(c,blob([(-1900,170,0)]+[(-1500+i*250,150+26*sin(i*1.8+t*.3)) for i in range(13)]+[(1900,170,0),(1900,1400,0),(-1900,1400,0)]),'#3E6FA8');whale(c,-260+v,220+24*sin(t*.2),0,1.05,t,.0 if t<I3+8 else .8,0 if t<I3+8 else 1.);F(c,blob([(-1900,260,0)]+[(-1500+i*250,236+22*sin(i*2.1+t*.4)) for i in range(13)]+[(1900,260,0),(1900,1400,0),(-1900,1400,0)]),'#2E5690',.85);x=520+v*.9;G=G_(c,4.);G.group([(blob([(x-120,196,0),(x-90,250),(x+100,250),(x+140,190,0)]),'#D8503F')]);ln(c,[(x,196),(x,20)],7);G.group([(blob([(x+6,30,0),(x+120,150),(x+6,170,0)]),'#F6F0DC')])
        return scene2(f,r,(1.0,0.,60.))
    r=.30*EASE['soft'](clamp((t-I4-1)/8.));dr=max(0,t-I4-5) # the office
    def f(c):
        F(c,rrect(-1800,-1400,3600,1660,0),'#5E9690');[F(c,rrect(x,-1400,8,1660,0),'#4E8680') for x in range(-1700,1800,120)];F(c,rrect(-1800,250,3600,1400,0),'#6A4456');G=G_(c,4.);G.group([(rrect(-330,20,760,34,4),'#A86A4A')]);[G.group([(rrect(x,54,44,200,0),'#8A5640')]) for x in(-300,350)];F(c,rrect(-560,-420,300,220,4),'#1E2F6A');ln(c,[(-530,-390),(-530,-230),(-290,-230)],4,'#F6F0DC');ln(c,[(-520,-380),(-460,-340),(-420,-356),(-360,-280),(-330,-290),(-300,-244)],7,'#F2A03C');eg(c,rrect(-560,-420,300,220,4),5.);boss(c,60,22,-1,t,2.3,(.6*sin(t*.2),.1),.35,0.)
        for i,(x0,y0,cl,w,h) in enumerate(((-250,20,'#F6F0DC',60,14),(300,20,'#D8503F',40,56),(-120,20,'#4A7FA8',46,40),(560,250,'#E8A93C',90,140),(-640,250,'#7AA860',120,170))): x=x0+dr**1.7*(1.6+.3*i);G.group([(rrect(x,y0-h,w,h,5),cl)])
        G.group([(rrect(360-0,-20,44,42,6),'#F6F0DC')])
    return scene2(f,r,(1.05,40.,-60.),(3*(t%2)*2-3 if t<I4+8 else 0,0))
def shotJ(t):
    """everything comes past. nearly"""
    r=.44;q=dict(st='hang',sw=-r*.8+swing(t,((J,.9),(PN,.5),(CM+6,.7),(WH+6,1.1))),txt='C4');cam=(Ch((0,.86,1,'hold'),(STILL-8,1.55,12,'soft'))(t),Ch((0,1330.,1,'hold'),(STILL-8,1350.,12,'soft'))(t),Ch((0,560.,1,'hold'),(STILL-8,680.,12,'soft'))(t));sl=lambda f,sp=58.,x0=60.:x0+(t-f)*sp
    def f(c):
        spot(c,VX,VY+4,170);machine(c,t,q)
        for i in range(5): t>=PN+i*4-10 and peng(c,sl(PN+i*4,60,300),FY+20+(i%2)*26,0,1.05,1,t,1,.8,.6+.4*sin(t+i))
        t>=CM-10 and camel(c,sl(CM,52,300),FY+16,-.10,1.0,t);t>=CM and cow(c,sl(CM+10,64,200),FY+60,.1,1.1);t>=CM+8 and tourist(c,sl(CM+20,60,240),FY+30,dict(arms=((-1,(-80.,-280.),-2.),(1,(80.,-280.),-1.)),o=1.,px=-.6),t,1.1)
        t>=WH-10 and whale(c,sl(WH,58,60),FY+70,0,1.0,t,-.7,.8);[chair(c,sl(J+k,56,500),FY+10,-1,cl) for k,cl in((2,'#4A7FA8'),(8,'#D8705E'))]
    return world(cam,f,r,sk=shk(t,((J,20),(CM+20,16),(WH+20,26))))
# ------------------------------------------------------------------ a lot of guests
def moon2(c):
    """where they left it"""
    X,Y=1660.,-130.;moonb(c,X,Y,80,-.2,1.,True,4.);G=G_(c,4.);a=-.30;A_,B_=polar((X,Y-86),a+pi,300),polar((X,Y-86),a,330);G.group([(tube([A_,B_],[8,8],False),'#8A5E48')])
    for d in(300,262): p=polar((X,Y-86),a,d);G.group([(tube([polar(p,a+pi/2,30),polar(p,a-pi/2,30)],[5,5],False),'#8A5E48')])
def lampt(c): c.save();c.translate(1990-SX,GR+20-570-SR_+6-SY);globe(c,1.);c.restore()
def guests(c,t,look=1,hold=0):
    """whoever ended up here. hold: they know what's coming"""
    moon2(c);whale(c,900 if not hold else 900,GR-552,0,.86,t,.6 if look else -.2,0);tower_(c,1990,GR+20,0 if 1 else 0,.95);camel(c,520,FY+6,0,1.,t,0,.6)
    cow(c,250,FY+40,0,1.1);tourist(c,2200,FY+10,dict(arms=((-1,(-40.,-120.),2.),(1,(40.,-120.),1.)),px=-.8),t,1.15)
    for i,(x,y,f) in enumerate(((1010.,FY+10,1),(1100.,FY+44,1),(1590.,FY+4,-1),(1690.,FY+40,-1),(1790.,FY+8,-1))): peng(c,x,y,0,1.0,f,t,0,.7,.2)
def shotL(t):
    """excuse me"""
    q=dict(st='hang',sw=.05*sin(t*.24),txt='C4');cam=(Ch((0,.62,1,'hold'),(ALL-14,.98,16,'soft'))(t),Ch((0,1190.,1,'hold'),(ALL-14,1330.,16,'soft'))(t),Ch((0,480.,1,'hold'),(ALL-14,640.,16,'soft'))(t));u=clamp((t-WLK)/26.);ph=t*.5*(u<1)
    lq=dict(at=(lerp(2100.,1470.,u),FY+30),face=-1,yaw=.6,px=.8,py=.2,lid=(.3,.3),brow=.2,m=ME(12,0,-.3),fl=(-20.+46*sin(ph),-22*max(0,cos(ph)),0.),fr=(20.-46*sin(ph),-22*max(0,-cos(ph)),0.),hl=(-50.,-150.),hr=(60.,-150.));tq=dict(at=(lerp(2330.,1240.,u) if 0 else lerp(420.,1220.,u),FY+34),face=1,yaw=.6,px=.8,py=-.2,lid=(.3,.3),brow=.2,m=ME(14,0,-.4),fl=(-40.+30*sin(ph),-14*max(0,cos(ph)),0.),fr=(40.-30*sin(ph),-14*max(0,-cos(ph)),0.),hl=(-70.,-60.),hr=(70.,-60.))
    def f(c): guests(c,t);spot(c,VX,VY+4,170);machine(c,t,q);lampt(c);spot(c,lq['at'][0],FY+34,60);spot(c,tq['at'][0],FY+38,90);K_(c,'tub',tq,t);K_(c,'lank',lq,t)
    return world(cam,f)
def mothp(t):
    u=clamp((t-MO1)/float(LANDM-MO1));return lerp(1560,1352,u)+34*sin(t*.5)*(1-u),lerp(520,VY-214,u)+20*sin(t*.8)*(1-u)
def shotM(t):
    """nobody breathes"""
    fl=t>=FALLB;q=dict(st='hang',sw=.05*sin(t*.24)*(t<LANDM)+swing(t,((LANDM,.14),(CRK,.22))),txt='C4') if not fl else dict(st='fall',u=clamp((t-FALLB)/float(THK-FALLB)),txt='C4') if t<THK else dict(st='down',txt='C4');cam=(Ch((0,1.5,1,'hold'),(MO1,2.5,16,'soft'),(FALLB+1,2.0,5,'pop'))(t),Ch((0,1330.,1,'hold'),(MO1,1350.,16,'soft'))(t),Ch((0,660.,1,'hold'),(MO1,672.,16,'soft'),(FALLB+1,730.,5,'pop'))(t))
    def f(c):
        machine(c,t,q);w=t>=FALLB
        b=dict(lid=(.0,.0) if t>=MO1 else (.2,.2),brow=.3+.5*(t>=MO1),py=.1 if not w else .8);K_(c,'lank',dict(at=(1520.,FY+6),face=-1,yaw=.6,px=.8,m=ME(10,0,-.1) if not w else ME(14,.8,-.3),hl=(-50.,-150.),hr=(60.,-150.),**b),999);K_(c,'tub',dict(at=(1140.,FY+10),face=1,yaw=.6,px=.8,m=ME(12,0,-.2) if not w else ME(16,.9,-.3),hl=(-70.,-60.),hr=(70.,-60.),**b),999);peng(c,1056,FY+40,0,1.0,1,t,0,.8,.2)
        if t>=MO1: x,y=mothp(t);u=max(0,t-FALLB);moth(c,x+u*8,y-u*7,t if t<LANDM or t>=FALLB else 0,.075,None if t<LANDM or t>=FALLB else .5)
    return world(cam,f,sk=shk(t,((THK,16),)))
def shotN(t):
    """oh"""
    j=abs(sin((t-N)*.40));q=dict(st='down' if t<REAC+6 else 'none',flap=1. if REAC-2<=t<REAC+12 else 0.,txt='C4');cam=(Ch((0,.80,1,'hold'),(REAC-4,1.25,9,'soft'),(HOLD,1.5,6,'pop'))(t),Ch((0,1330.,1,'hold'),(REAC-4,1300.,9,'soft'),(HOLD,1230.,6,'pop'))(t),Ch((0,560.,1,'hold'),(REAC-4,690.,9,'soft'),(HOLD,600.,6,'pop'))(t));h=t>=HOLD-3
    tq=Ch((N,dict(at=(1130.,FY+10),face=1,yaw=.4,px=.3,py=-.2,lid=(1.,1.),brow=.8,hl=(-90.,-250.),hr=(90.,-250.),kl='faust',kr='faust',bl=-1,br=1,m=ME(26,1.,1.,0,1),c=(0.,0.),h=(0.,0.),p=(0.,0.)),1,'hold'),(REAC-6,dict(at=(1150.,FY+10),face=1,yaw=.6,px=.7,py=.6,lid=(.1,.1),brow=.6,hl=(-70.,-60.),hr=(116.,-86.),kl='ruhe',kr='griff',ar=.1,bl=1,br=-1,m=ME(22,.4,1.,0,1),c=(30.,20.),h=(50.,30.),p=(8.,4.)),7,'soft'),(HOLD-4,dict(at=(1130.,FY+10),face=1,yaw=.1,px=.1,py=-.9,lid=(.0,.0),brow=.9,hl=(-34.,-256.),hr=(34.,-256.),kl='griff',kr='griff',al=-1.2,ar=-1.9,bl=-1,br=1,m=ME(26,.7,1.,0,1),c=(0.,0.),h=(0.,10.),p=(0.,0.)),5,'pop'))(t)
    if t<REAC-6: tq['at']=(1130.,FY+10-70*j)
    lq=dict(at=(1530. if not h else 1390.,FY+6-(80*j if t<REAC-6 else 0)),face=-1,yaw=.4 if not h else .6,px=.5,py=-.3,lid=(1.,1.) if t<REAC-6 else (0.,0.),brow=.8,hl=(-110.,-400.),hr=(110.,-400.),kl='offen',kr='offen',bl=-1,br=1,m=ME(18,.8,1.));
    if t>=REAC-6: lq.update(hl=(-30.,-230.),hr=(40.,-230.),kl='faust',kr='faust',al=-1.2,ar=-1.9,bl=1,br=-1)
    def f(c):
        guests(c,t,1);spot(c,VX,VY+4,170);machine(c,t,q);lampt(c)
        if h: X,Y=1130.,FY-286.;[F(c,poly([polar((X,Y),a+t*.02,60),polar((X,Y),a+t*.02-.08,900),polar((X,Y),a+t*.02+.08,900)]),'#FFF3B0',.26) for a in np.arange(0,6.28,pi/7)]
        spot(c,1130,FY+14,90);spot(c,1530,FY+10,60);K_(c,'tub',tq,t,hand=(lambda c_,o:bar(c_,0,-300,.08*sin(t*.3),1.5,4.)) if h else None);K_(c,'lank',lq,t)
        if t<REAC-6: [peng(c,x,FY+10-60*abs(sin((t-N)*.45+i)),0,1.,f_,t,0,.6,1.) for i,(x,f_) in enumerate(((1880.,-1),(960.,1)))]
    return world(cam,f)
def shotO(t):
    """caramel, or"""
    cam=(Ch((0,2.0,1,'hold'),(SHOWC,2.5,6,'pop'),(LK2-2,1.8,8,'soft'))(t),1290.,Ch((0,700.,1,'hold'),(LK2-2,640.,8,'soft'))(t));op=clamp((t-TEAR)/8.);sh_=t>=SHOWC;lk=t>=LK2
    tq=dict(at=(1170.,FY+10),face=1,yaw=.35 if not lk else .7,nod=.5 if not lk else .1,px=.3 if not lk else .9,py=.9 if not lk else -.3,lid=(.1,.1) if t<SHOWC else (0.,0.),brow=.5+.3*sh_,hl=(24.-18*op,-160.),hr=(76.+18*op,-160.),kl='griff',kr='griff',al=.1,ar=pi-.1,bl=1,br=-1,m=ME(18,.2,.8) if not sh_ else ME(12,.1,-.3))
    lq=dict(at=(1430.,FY+4),face=-1,yaw=.5,nod=.7 if not lk else .1,h=(60.,96.) if not lk else (30.,40.),c=(24.,20.),px=.6 if not lk else .9,py=.9 if not lk else .3,lid=(.1,.1) if t<SHOWC else (0.,0.),brow=.5+.3*sh_,hl=(-50.,-150.),hr=(60.,-150.),m=ME(14,.1,.6) if not sh_ else ME(10,0,-.2))
    def f(c):
        spot(c,VX,VY+4,170);machine(c,t,dict(st='none',txt='C4'));K_(c,'lank',lq,t);K_(c,'tub',tq,999);X,Y=1170+50.,FY+10-168.;G=G_(c,3.4)
        if t<TEAR: bar(c,X,Y,.05*sin(t*1.2),1.2,3.6)
        else: [G.group([(blob([(X+sg*(14+20*op),Y-40,0),(X+sg*(40+26*op),Y-26),(X+sg*(36+26*op),Y+30),(X+sg*(12+18*op),Y+40,0),(X+sg*(18+18*op),Y+10),(X+sg*(10+22*op),Y-10)]),'#F2C24A')],[(blob([(X+sg*(20+22*op),Y-20,0),(X+sg*(44+26*op),Y-14,0),(X+sg*(40+26*op),Y+18,0),(X+sg*(18+20*op),Y+22,0)]),CHO)]) for sg in(-1,1)]
        if t>=TEAR+4: coin(c,X,Y-6*sm(TEAR+4,SHOWC,t)*4,20,1. if sh_ else cos(t*.6),1. if sh_ and t<LK2 else .4)
    return world(cam,f,amb=1.)
def shotP(t):
    """so"""
    q=vq(t,SL2,KA,KB,TRN2,HNG2);cam=(Ch((0,1.5,1,'hold'),(KB+4,2.2,10,'soft'),(HNG2,2.5,4,'pop'))(t),1370.,Ch((0,670.,1,'hold'),(KB+4,690.,10,'soft'))(t));lq=press(t,SL2,KA,KB)
    for f_ in(KA,KB):
        if f_-1<=t<f_+2: lq['hr']=(lq['hr'][0]+12,lq['hr'][1])
    dn=t>=HNG2+3
    def f(c): spot(c,VX,VY+4,170);machine(c,t,q);K_(c,'tub',dict(at=(1130.,FY+6),face=1,yaw=.6,px=.8,py=-.2,lid=(.1,.1) if not dn else (.5,.5),brow=.6*(not dn),hl=(-60.,-60.),hr=(60.,-60.),m=ME(20,.2,1.,0,1) if not dn else ME(12,0,-.4)),t);dn and lq.update(lid=(.5,.5),brow=0.,m=ME(10,0,-.3));K_(c,'lank',lq,t,hand=(lambda c_,o:coin(c_,o[1][0][0]+14,o[1][0][1]-6,13,.5)) if t<SL2 else None)
    return world(cam,f,sk=shk(t,((HNG2,8),)))
def shotQ(t):
    """they've seen that look before"""
    if t<Q2:
        cam=(1.7,1330.,600.);u=EASE['soft'](clamp((t-HEADS)/8.));q=dict(at=(1420.,FY+2),face=-1,yaw=lerp(.1,-.75,u),nod=lerp(.3,-.7,u),px=lerp(0.,-.9,u),py=lerp(.5,-.9,u),lid=(.35,.35),brow=lerp(0.,.5,u),m=ME(12,0,lerp(-.3,.5,u)),hl=(-60.,-150.),hr=(60.,-150.));v=EASE['soft'](clamp((t-HEADS-3)/8.));w=dict(at=(1215.,FY-84),face=1,yaw=lerp(.05,.75,v),nod=lerp(.2,-.7,v),px=lerp(.1,.9,v),py=lerp(.5,-.9,v),lid=(.35,.35),brow=lerp(0.,.5,v),m=ME(14,0,lerp(-.4,.3,v)),hl=(-60.,-60.),hr=(60.,-60.));return world(cam,lambda c:(K_(c,'lank',q,999),K_(c,'tub',w,999),glass(c,t),bar(c,1322,700+3*sin((t-Q)*.3),.36+.05*sin((t-Q)*.3),1.35,4.)),amb=1.)
    cam=(lerp(.62,.68,clamp((t-Q2)/50.)),1190.,lerp(420.,470.,clamp((t-Q2)/50.)));g=t>=GRABA;e=EASE['pop'](clamp((t-GRABA)/6.));tr=3*sin(t*2.4) if g else 0
    def f(c):
        spot(c,VX,VY+4,170);machine(c,t,dict(st='hang',sw=.05*sin(t*.24),txt='C4'));tower_(c,1990,GR+20,0,.95);tourist(c,1990-130*(1 if g else -1.6)*1.0,FY+10,dict(arms=((-1,(96.,-190.),0.),(1,(110.,-150.),0.)) if g else ((-1,(-40.,-120.),2.),(1,(40.,-120.),1.)),px=.8 if g else -.8,o=.6*g),t,1.15)
        moon2(c);whale(c,900+tr,GR-552+(14*e),0,.86,t,.6,.5*g);camel(c,lerp(400.,330.,e)+tr,FY+6,0,1.,t,0,.8);cow(c,250-60*e,FY+40,0,1.1)
        G=G_(c,4.);g and G.group([(tube([(330+150,FY-200),(560,FY-170),(536,FY-120)],[13,11,10]),'#D9A860')])
        for i,(x,y,f_,X) in enumerate(((1010.,FY+10,1,1105.),(1100.,FY+44,1,1110.),(1590.,FY+4,1,1462.),(1690.,FY+40,-1,1545.),(1790.,FY+8,-1,1530.))): peng(c,lerp(x,X,e)+tr,y if not g else lerp(y,FY-(0,96,0,0,100)[i],e),0,1.0,(1 if X>x else -1) if g else f_,t,0,.8,.2+.8*g)
        lampt(c)
    return world(cam,f)
def shotR(t):
    """who has the key"""
    cam=(1.7,1390.,700.);op=sm(KEY,KEY+7,t)*(1-sm(SHUT,SHUT+5,t));q=dict(st='hang',sw=.05*sin(t*.24),txt='C4') if t<EATB-6 else dict(st='none');x=1530.;u=clamp((t-EATB+10)/6.);ch=t>=EATB
    def f(c):
        spot(c,VX,VY+4,170);machine(c,t,q);spot(c,x,FY+4,70)
        if op>.02: c.save();c.translate(VX+150,VY-470);c.scale(-.9*op+1 if 0 else 1,1);G=G_(c,4.);G.group([(poly([(0,0),(150*op,26),(150*op,470),(0,462)]),'#B9674A')],[(poly([(80*op,0),(150*op,26),(150*op,470),(80*op,470)]),'#8A4640')]);c.restore()
        boss(c,x+(30 if ch else 0),FY+2,-1,t,1.25,(.7 if not ch else -.2,-.1),.0,1. if t>=EATB+6 else 0.)
        if EATB-6<=t<EATB+14: bar(c,x-60+0*u,FY-60-10*sin(t*.9),.3,.9*(1-clamp((t-EATB)/14.))+.05,3.4)
    o=world(cam,f);r=max(lerp(1200,0,sm(DARK-10,DARK,t)),0.) if t>=DARK-10 else 2600;m=np.zeros((H,W),np.uint8);r>1 and cv2.circle(m,(int((x-1390)*1.7+960),int((FY-60-700)*1.7+540)),int(r),255,-1,cv2.LINE_AA);return cv2.multiply(o,cv2.merge([m]*3),scale=1/255.)
def frame(t):
    if t>=DARK: return np.zeros((H,W,3),np.uint8)
    for f,n in((R_,shotR),(Q,shotQ),(P,shotP),(O,shotO),(N,shotN),(M,shotM),(L,shotL),(K,shotH),(J,shotJ),(I_,shotI),(H_,shotH),(G,shotG),(F_,shotF),(E_,shotE),(D,shotD),(C,shotC),(B,shotB),(A,shotA)):
        if t>=f:
            o=n(t);return o if t>=8 else cv2.multiply(o,np.ones(4),scale=(t+1)/9.)
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'pq_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/p92.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/p92.jpg',frame,[int(x) for x in sys.argv[1:]],760,3)
