"""touch.py: "Don't touch". She has fallen in love with a soap bubble. She is made of spikes.
python3 touch.py 480 0 24 -> /tmp/to.jpg; 'all' -> /home/claude/test/touch.mp4"""
from act import *
from chase import Cam,kv,sm,lin,dust
from bubble import *
import capture as CA
from capture import clamp,lay,scr,shadow,put,paste
import subprocess,sys,os
T_='/home/claude/test/';FL=850.;MS=.62;YO=FL-47;BR_=42.
def ready():
    global BATH,TOP,NEAR
    BATH=cv2.imread(T_+'bath.png');S=skia.Surface(3400,1080);c=S.getCanvas();c.clear(0)      # what hangs over the rim
    foam(c,RIMF,0,4,3.2,14);foam(c,PUDF,0,2,3.);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);A=a[...,3:].astype(np.float32)/255;BATH=np.clip(a[...,:3]*A+BATH*(1-A),0,255).astype(np.uint8);NEAR=cv2.imread(T_+'bath_near.png',-1)
    if not os.path.exists(T_+'bath_top.png'): cv2.imwrite(T_+'bath_top.png',topfloor())
    TOP=cv2.imread(T_+'bath_top.png')
    for x,n in ALL: x.run(0,n)
RIMF=lumps(2330,120,300,96,30,8,26,50)+[(2180,150,34),(2230,190,40),(2250,240,30),(2262,284,20),(2400,176,40),(2440,206,28),(1980,96,22),(2030,90,28)]
PUDF=lumps(2130,772,96,44,13,5,12,24)
def topfloor():
    """the same tiles, from the ceiling"""
    A=Water('#FAF6EC',9);R=random.Random(8);f=[(-20,-20,0),(W+20,-20,0),(W+20,H+20,0),(-20,H+20,0)];A.wash(f,'#F3E3C4',.9,.25,.1,size=300);A.wash(f,'#E2C9A8',.3,.6,0,size=240);T=[];a=.16;c_,s_=cos(a),sin(a);g=236
    for i in range(-3,12):
        for j in range(-5,10):
            q=[(x*c_-y*s_+80,x*s_+y*c_-60,0) for x,y in((i*g,j*g),(i*g+g,j*g),(i*g+g,j*g+g),(i*g,j*g+g))];T.append(q);(i+j)%2==0 and A.wash(q,R.choice(('#8FB4C4','#84AABC','#9BBCC8')),R.uniform(.62,.85),.3,.3,size=130)
    w=[(330,-40,0),(1500,-40,0),(1640,1120,0),(470,1120,0)];A.wash(f,'#A7A3CC',.55,.3,0,size=500,holes=[w]);A.wash(w,'#FFE9AE',.35,.3,0)
    def ln(c):
        I=Pen(c,2.6,3);[(I.line([q[0][:2],q[1][:2]],2.6,(.3,.3),'#54484E',a=.6,wob=1.2,var=.22),I.line([q[1][:2],q[2][:2]],2.6,(.3,.3),'#54484E',a=.6,wob=1.2,var=.22)) for q in T]
    return over(A.out(),ln)
def bg(cam,sk=(0,0),b=0): return CA.bgv(cam,sk,BATH,b)
def shot(cam,L,sk=(0,0),b=0,o=None,bubs=()):
    """L: (what draws it, where it stands or None). bubs: they shine, they throw almost no shadow"""
    o=bg(cam,sk,b) if o is None else o;A=[(lay(f,cam,sk),p) for f,p in L]
    for a,p in A:
        if p: o=shadow(o,a,scr(cam,p[0],p[1],sk),.52)
    B=[(lay(lambda c,q=q:bub(c,*q),cam,sk),q) for q in bubs]
    for a,q in B:
        if q[1]>400: e=lay(lambda c,q=q:c.drawOval(skia.Rect.MakeXYWH(q[0]-.46*(FL-q[1])-q[2]*.9,FL-q[2]*.3+.05*(FL-q[1]),q[2]*1.8,q[2]*.6),skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(int(70*max(.3,1-(FL-q[1])/600)),70,60,110))),cam,sk);o=put(o,e,None)
    for a,p in A: o=put(o,a)
    for a,q in B: o=put(o,a,None)
    return o
def lens(o,x,y,r,k=.62):
    x0,x1,y0,y1=[int(max(0,v)) for v in(x-r,min(W,x+r),y-r,min(H,y+r))];Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);d=np.sqrt((X-x)**2+(Y-y)**2)/r;f=np.where(d<1,k+(1-k)*d**3,1.).astype(np.float32);q=cv2.remap(o,(x+(X-x)*f).astype(np.float32),(y+(Y-y)*f).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);o=o.copy();o[y0:y1,x0:x1]=q;return o
C_=lambda K:(lambda T:lambda t:clamp(T.at(t)))(Cam(K).T)
# ================================================================== her poses. (0,0) is under her, the floor is at 76
G=dict(btn=(30,-4,0),rim=-11,la=((-70,-70),(-96,-40),(-84,-6),100.),ra=((70,-70),(98,-40),(88,-6),80.),legs=(((-34,-14),(-34,24),(-34,62)),((34,-14),(38,24),(38,62))),ft=(0.,0.))
R=lambda **k:{**G,**k}
STOP=R(bend=-48,h=1.02,wb=1.12,sp=1.6,ear=.9,l=1.35,r=1.35,btn=(34,-14,-8),la=((-70,-90),(-130,-120),(-176,-84),180.),ra=((70,-90),(30,-150),(-16,-196),-130.),legs=(((-34,-14),(20,14),(70,58)),((34,-14),(86,16),(130,56))),ft=(-20.,-20.))
STAUN=R(h=1.12,wb=.92,bend=28,ear=.7,l=1.35,r=1.35,btn=(36,-20,0),la=((-70,-80),(-44,-34),(14,-50),-30.),ra=((70,-80),(72,-28),(30,-50),200.))
KIPP=dict(STAUN,bend=62,h=1.02,btn=(44,-4,20),ear=.2);KIPP2=dict(STAUN,bend=-22,h=1.20,wb=.86,btn=(28,-30,-18),ear=1.)
FING=R(h=1.08,wb=.92,bend=44,btn=(44,-10,6),l=1.3,r=1.3,ear=.5,la=((-70,-80),(-100,-60),(-116,-104),-110.),ra=((74,-90),(116,-84),(156,-114),-8.),fing=1.)
HOL=dict(FING,bend=-20,h=1.0,ra=((74,-90),(124,-70),(110,-140),-60.),btn=(34,-14,-6),ear=.9)
ZU=R(h=.84,wb=1.12,wm=1.06,sp=1.9,bend=-34,l=0.,r=0.,ear=-.5,btn=(22,6,-12),la=((-70,-90),(-120,-120),(-150,-170),-110.),ra=((74,-90),(120,-84),(120,-150),-80.),fing=1.)
FINGER=R(h=1.,bend=6,l=1.,r=1.,ear=-.2,btn=(38,-2,10),ra=((74,-90),(120,-60),(118,-120),-90.),fing=1.)
KAM=R(h=.94,wb=1.06,bend=0,l=.62,r=.62,ear=-.8,btn=(0,2,0),rim=0.,la=((-70,-70),(-92,-34),(-88,4),95.),ra=((70,-70),(92,-34),(88,4),85.))
IDEE=R(h=1.16,wb=.90,ear=1.,l=1.3,r=1.3,btn=(20,-26,-6),ra=((70,-90),(110,-130),(96,-196),-90.),fing=1.)
LUFT=R(h=1.22,wb=.92,wm=1.10,wt=1.12,bend=-22,sp=1.25,ear=.4,l=0.,r=0.,btn=(20,-30,-14),la=((-74,-100),(-130,-110),(-160,-60),120.),ra=((74,-100),(130,-110),(160,-60),60.))
ENG=R(h=1.14,wb=.74,wm=.80,wt=.80,sp=.25,ear=-.6,l=.9,r=.9,btn=(16,-10,0),la=((-58,-104),(-66,-44),(12,-46),-6.),ra=((58,-104),(70,-52),(-10,-62),186.),legs=(((-20,-14),(-14,26),(-12,60)),((20,-14),(18,26),(16,60))),ft=(24.,24.))
SITZ=R(h=.86,wb=1.18,wm=1.04,wt=.86,bend=10,sp=.8,ear=-.9,l=.7,r=.7,sl=-1.2,btn=(16,10,8),la=((-66,-70),(-60,-30),(-6,-20),20.),ra=((66,-70),(60,-26),(6,-14),170.),legs=(((-38,-14),(10,-20),(50,-8)),((40,-14),(84,-26),(122,-10))),ft=(-40.,-34.))
HOCHS=dict(SITZ,h=.98,bend=-14,btn=(14,-34,-10),l=1.1,r=1.1,sl=0.,ear=-.5)
NASS=R(h=.92,wb=1.08,ear=-1.,l=.62,r=.62,btn=(0,6,0),rim=0.,la=((-70,-70),(-104,-50),(-120,-6),120.),ra=((70,-70),(104,-50),(120,-6),60.))
WISCH=dict(NASS,btn=(6,4,8),l=0.,r=0.,ra=((70,-80),(110,-60),(20,-110),190.))
ARM=dict(NASS,btn=(32,10,12),rim=-9.,l=1.,r=1.,ra=((70,-90),(124,-96),(160,-60),60.))
WEG=R(h=.72,wb=1.20,wm=1.12,wt=1.0,bend=-20,ear=-1.,l=0.,r=0.,btn=(-10,18,-10),rim=6.,la=((-70,-90),(-122,-106),(-46,-142),-20.),ra=((70,-90),(122,-106),(46,-142),200.),legs=(((-34,-14),(-62,24),(-52,62)),((34,-14),(62,24),(56,62))))
SCHR=R(h=1.18,wb=.84,bend=-16,ear=.9,l=1.4,r=1.4,btn=(16,-30,-8),la=((-70,-90),(-128,-110),(-150,-170),-110.),ra=((74,-90),(128,-110),(150,-170),-70.))
EINS=dict(WEG,h=.84,l=0.,r=1.1,btn=(6,-8,0),rim=0.)
OBEN=R(h=.96,wb=1.04,ear=-1.,l=1.2,r=1.2,btn=(4,-32,0),rim=0.,la=((-70,-80),(-110,-90),(-120,-140),-100.),ra=((70,-80),(110,-90),(120,-140),-80.))
HAND=R(h=1.02,bend=-8,ear=-.7,l=1.35,r=1.35,btn=(36,-14,4),la=((-70,-80),(-60,-30),(-4,-50),-10.),ra=((74,-90),(126,-70),(170,-104),-20.),thumb=1)
JUBEL=dict(HAND,h=1.16,wb=.90,bend=-24,ear=.2,l=0.,r=0.,btn=(30,-24,-12),la=((-70,-90),(-130,-130),(-140,-200),-100.))
SPRUNG=R(h=1.10,wb=.86,bend=44,ear=.2,l=0.,r=0.,btn=(34,-24,-10),la=((-70,-100),(-140,-120),(-196,-160),190.),ra=((74,-110),(110,-190),(120,-262),-90.),legs=(((-34,-14),(-90,-6),(-146,-34)),((34,-14),(96,-26),(150,10))),ft=(60.,-30.))
HOCKE=dict(HAND,la=((-70,-90),(-130,-90),(-170,-40),140.),h=.74,wb=1.2,wm=1.14,bend=10,l=0.,r=0.,ear=.5,ra=((74,-90),(110,-150),(100,-216),-90.),legs=(((-34,-14),(-66,20),(-46,62)),((34,-14),(70,20),(56,62))))
EINBEIN=R(h=1.16,wb=.90,bend=-10,ear=1.,l=0.,r=0.,btn=(10,-30,0),rim=0.,la=((-70,-100),(-136,-130),(-186,-110),170.),ra=((74,-100),(136,-130),(186,-110),10.),legs=(((-24,-14),(-8,24),(0,62)),((34,-14),(96,-6),(60,30))),ft=(0.,50.))
KUSCH=R(h=1.,wb=1.02,bend=14,ear=-.8,l=0.,r=0.,btn=(34,4,14),la=((-60,-80),(-20,-20),(66,-30),-20.),ra=((74,-110),(140,-150),(168,-112),130.))
AUGE=dict(KUSCH,l=1.1,r=1.1,btn=(22,-14,-6),bend=0)
SCHAU=dict(KUSCH,l=1.35,r=1.35,bend=-20,h=1.06,btn=(-20,-18,-16),rim=8.)
FERN=R(h=1.04,wb=.92,bend=-44,l=1.3,r=1.3,ear=.4,btn=(36,-8,-6),la=((-50,-90),(40,-60),(142,-96),-10.),ra=((74,-100),(130,-96),(178,-120),-10.))
TRAUR=dict(FERN,bend=-10,h=.98,l=.9,r=.9,sl=-1.2,ear=-.4,btn=(38,2,8))
HEB=R(h=1.18,wb=.86,bend=10,l=1.1,r=1.1,ear=.2,btn=(28,-34,-10),la=((-50,-120),(-20,-200),(44,-256),-70.),ra=((74,-120),(120,-190),(104,-262),-100.),ft=(20.,20.))
STUPS=dict(HEB,h=1.26,wb=.82,up=10.,la=((-50,-130),(-30,-220),(30,-296),-80.),ra=((74,-130),(120,-220),(112,-300),-90.),l=1.35,r=1.35)
WINK=lambda t:R(h=1.02,bend=6,l=1.1,r=1.1,ear=.5,btn=(26,-28,-6),ra=((70,-90),(120,-140),(130+22*sin(t*.55),-214),-90.+26*sin(t*.55)))
def trot(ph,**k):
    y=10*cos(4*pi*(ph-.2));a,b=MR(ph),MR(ph+.5);L=lambda hx,q:((hx,-14),((hx+q[0])/2+16,(q[1]+y-14)/2+4),(q[0],q[1]));s=sin(2*pi*(ph+.08))
    return R(**{**dict(h=1.+.05*cos(4*pi*(ph-.2)),wb=.94,bend=20.,sp=1.15,up=12.-y,btn=(32.,-6.+3*s,4.+5*s),l=0.,r=0.,ear=.5,legs=(L(-22,a),L(26,b)),ft=(a[2],b[2]),la=((-66,-90),(-104+30*s,-56),(-96+72*s,-34-18*abs(s)),60.-50*s),ra=((70,-90),(100-30*s,-56),(96-72*s,-34-18*abs(s)),60.+50*s)),**k})
def bl(t,o=0): return (t+o)%53 in(0,1)
def finish(M,n,f):
    """things that aren't poses: how wet, which spike, blinking"""
    for t in range(n):
        if t in M.S: M.S[t].update(f(t))
# ================================================================== 1  what is that (0-126)
def x1(t): return 1230+6.6*min(t,54)+ (lambda u:46*(1-(1-u)**2.4))(lin(54,68,t))
M1=Mote([(0,lambda t:trot(t/15.)),(54,STOP,5,'snap'),(68,STAUN,9,'pop'),(84,KIPP,8,'pop'),(100,KIPP2,8,'pop'),(114,dict(STAUN,bend=36,btn=(40,-14,0)),9,'soft')],x=x1,y=lambda t:YO)
def b1(t): u=lin(8,62,t);return 1806+30*sin(t*.075)*(1-.5*u),(430+296*(1-(1-u)**1.7))+7*sin(t*.12)-26*sm(92,104,t)+26*sm(106,118,t)
def cb1(t): k=1.02+1.03*sm(4,58,t)+1.0*sm(66,110,t)+.012*t/126;x=x1(t)+190-60*sm(66,110,t);return clamp((k,x,540+198*sm(4,58,t)+8*sm(66,110,t)))
def s1(t):
    cam=cb1(t);sk=(0,0);x,y=b1(t);L=[(lambda c:M1.draw(c,t,MS),(x1(t),FL))];o=shot(cam,L,sk,bubs=[(x,y,BR_,t)])
    if 55<=t<73:                                                 # she brakes
        def pf(c):
            for i,(v,r) in enumerate(((-34,15),(-8,20),(20,13))): u=(t-55-i)/15.;(0<u<1) and foam(c,[(x1(t)+18+v*(1+1.6*u)+a*r,FL+6-20*u+b*r,r*(.55+.5*min(1,u*4))*(1-u**2.2)*q) for a,b,q in((-.8,0,.8),(0,-.45,1.),(.9,.05,.75))],t,i,2.4,0,('#4A3B3A','#DDC9AE','#F7ECD6','#CDB595'))
        o=put(o,lay(pf,cam),None)
    return o
# ================================================================== 2  through it (0-62)
def m2(t): return R(h=1.04,wb=1.,ear=.5,btn=(2+kv([(0,-10),(14,-10),(20,12),(34,12),(40,0)],t),-6+kv([(0,0),(40,0),(46,-10)],t),kv([(0,-14),(14,-14),(20,14),(34,14),(40,0)],t)),rim=0.,l=(0. if t in(27,28) else 1.3+.2*sm(40,46,t)),r=(0. if t in(27,28) else 1.3+.2*sm(40,46,t)),la=((-70,-80),(-120,-60),(-70,-20),0.),ra=((74,-90),(120,-60),(80,-20),180.))
M2=Mote([(0,m2)],x=lambda t:0.,y=lambda t:0.)
def s2(t):
    o=cv2.GaussianBlur(bg((2.7,1700-t*.5,600)),(0,0),9.);cam=(1.,960,540);a=lay(lambda c:M2.draw(c,t,2.6,at=(960,820)),cam);o=put(o,a,(-14,10));x,y,r=960+14*sin(t*.09),520+10*sin(t*.13),366;o=lens(o,x,y,r,.60);o=put(o,lay(lambda c:bub(c,x,y,r,t,.022),cam),None)
    if t>=40:
        u=EASE['pop']((t-40)/12.);v=sm(50,62,t);wx,wy=1290+210*u-60*v,760-190*u
        def f(c): I=Pen(c,4.4,4);limb(I,[(1190,700),(1330+230*u,790-20*u),(wx,wy)],(46,42,38),'#85746A');h=place([(-24,-26),(8,-40),(42,-36),(60,-22),(134,-19),(148,-2),(132,14),(64,14),(60,34),(14,38),(-24,20)],wx,wy,math.radians(-120-62*u-6*v));I.fill(h,'#85746A');I.line(h,closed=True)
        o=put(o,lay(f,cam),(-12,9))
    return o
# ================================================================== 3  gone (0-58)
MX=1690.
M3=Mote([(0,FING),(2,dict(FING,bend=52,btn=(48,-10,8)),3,'lin'),(5,ZU,3,'snap'),(17,dict(ZU,h=.9,sp=1.3,bend=-16,la=G['la']),6,'soft'),(26,FINGER,7,'pop'),(42,KAM,6,'snap')],x=lambda t:MX,y=lambda t:YO)
def s3(t):
    k=2.75+.12*sm(0,58,t);cam=clamp((k,1752,742));sk=((0,0),(-9,4),(6,-3),(-3,1))[max(0,min(3,t-4))] if 5<=t<8 else (0,0);bx,by=MX+262*MS*.74+56+0,YO-112*MS
    bx=MX+214*MS+BR_-4;o=shot(cam,[(lambda c:M3.draw(c,t,MS),(MX,FL))],sk,bubs=[(bx,by,BR_,t,.05+.02*t)] if t<5 else [])
    if t>=5: o=put(o,lay(lambda c:pop(c,bx,by,BR_,t-5,3),cam,sk),None)
    if 8<=t<30:                                                    # a bit of it is on her face
        o=put(o,lay(lambda c:[Pen(c,2.4,i).shape([(MX+a-4,YO+b+1.1*(t-8)*g),(MX+a,YO+b-7+1.1*(t-8)*g),(MX+a+4,YO+b+1.1*(t-8)*g),(MX+a,YO+b+5+1.1*(t-8)*g)],'#C5E6EC',2.4) for i,(a,b,g) in enumerate(((6,-92,.7),(34,-74,.4),(-22,-60,1.)))],cam,sk),None)
    return o
# ================================================================== 4  if I'm very thin (0-96)
def x4(t):
    v=0.
    for i in range(5): v+=9.*sm(34+i*7,38+i*7,t)
    return MX-46+v
def tip(t): p=dict(ENG);i=(t-34)/7.;p['up']=5.*abs(sin(pi*i)) if 34<=t<69 else 0.;p['bend']=8.*sin(pi*i) if t<69 else 0.;return p
NAH=dict(ENG,bend=30,h=1.10,l=1.2,r=1.2,btn=(30,-8,4))
M4=Mote([(0,KAM),(6,dict(KAM,btn=(30,-14,4),rim=-10.,l=1.1,r=1.1,ear=0.),5,'snap'),(13,IDEE,6,'pop'),(23,LUFT,6,'soft'),(30,tip,4,'snap'),(68,NAH,8,'soft'),(80,dict(ZU,sp=1.),3,'snap'),(88,KAM,5,'snap')],x=x4,y=lambda t:YO)
PING=7
def one4(t): return (PING,kv([(74,0),(76,3.6),(77,2.6),(79,3.0),(84,2.),(88,.4)],t)) if t>=75 else None
def b4(t): u=lin(0,30,t);return 1826+60*(1-u)**2+4*sin(t*.1),620+108*(1-(1-u)**1.8)+5*sin(t*.13)
def s4(t):
    cam=clamp((2.45+.75*sm(30,72,t),1735+14*sm(30,72,t),744));sk=((-8,4),(5,-3))[t-77] if t in(77,78) else (0,0);bx,by=b4(min(t,76));bx-=8*sm(66,75,t)
    o=shot(cam,[(lambda c:M4.draw(c,t,MS),(x4(t),FL))],sk,bubs=[(bx,by,BR_,t,.05+(.05*sm(66,75,t)))] if t<77 else [])
    if t>=77: o=put(o,lay(lambda c:pop(c,bx,by,BR_,t-77,5),cam,sk),None)
    if 75<=t<80: x=x4(t)+150*MS;o=put(o,lay(lambda c:[Pen(c,3.4,t).line([(x+cos(a)*16,YO-98*MS+sin(a)*16),(x+cos(a)*(26+4*(t-75)),YO-98*MS+sin(a)*(26+4*(t-75)))],4.,(.9,.1),'#FBF6E6') for a in(-1.5,-.8,.8,1.5)],cam,sk),None)
    return o
# ================================================================== 5  three more (0-86)
UM=R(h=1.06,bend=40,sp=1.1,ear=.3,l=0.,r=0.,btn=(34,-8,6),la=((-60,-90),(-90,-150),(-40,-190),-40.),ra=((74,-100),(150,-140),(190,-100),0.))
KLAPP=dict(UM,bend=20,la=((-60,-80),(0,-20),(90,-56),-10.),ra=((74,-100),(130,-130),(100,-86),150.))
LOCK=lambda t:R(h=1.02,bend=16,ear=.3,l=1.,r=1.,btn=(34,-8,4),la=((-70,-90),(-120,-70),(-86,-30),20.),ra=((74,-90),(130,-80),(150-16*sin(t*.7),-134-8*sin(t*.7)),-60.-34*sin(t*.7)),fing=1.)
PFEIF=lambda t:R(h=1.04,bend=6*sin(t*.3),ear=.2+.3*sin(t*.3),l=1.,r=1.,btn=(-34,-26,-8),rim=11.,la=((-70,-90),(-110,-50),(-60,-16),30.),ra=((70,-90),(110,-50),(60,-16),150.),behind=True)
MUED=lambda s:R(h=.92,wb=1.08,ear=-1.,l=.42,r=.42,btn=(4*s,4,0),rim=0.)
xa=lambda t:-230+230*EASE['out'](lin(3,14,t))
M5a=Mote([(0,lambda t:trot(t/11.,la=UM['la'],ra=UM['ra'],l=1.2,r=1.2)),(12,UM,3,'lin'),(15,KLAPP,3,'snap'),(22,dict(KLAPP,l=1.,r=1.,h=.94),5,'pop'),(65,MUED(1),4,'snap')],x=xa,y=lambda t:YO)
M5b=Mote([(0,LOCK),(37,dict(ZU,fing=0.),3,'snap'),(46,dict(KAM,l=1.,r=1.,btn=(30,0,0),rim=-10.),6,'soft'),(68,MUED(-1),4,'snap')],x=lambda t:0.,y=lambda t:YO)
M5c=Mote([(0,PFEIF),(57,dict(ZU,btn=(-10,20,0),rim=5.),3,'snap'),(71,MUED(0),4,'snap')],x=lambda t:0.,y=lambda t:YO)
PX=(640.,1560.,2830.);SL=74.
def panel(i,t):
    X=PX[i];cx=(320,960,1600)[i];k=2.24;sk=(cx-960,0);cam=(k,X+(4,44,0)[i],750);M=(M5a,M5b,M5c)[i];t0=(17,37,57)[i];x=X+M.x(t)
    if i==0: b=(X+84-10*lin(14,17,t),YO-96*MS-4+4*sin(t*.3))
    if i==1: u=lin(12,37,t);b=(X+250-(250-206*MS-BR_*.9)*u**1.3+0,YO-150*MS-50*(1-u)+6*sin(t*.3))
    if i==2: u=lin(24,57,t);b=(X+120*(1-u)-6+10*sin(t*.2),YO-232*MS-BR_+6-250*(1-u)**1.2)
    o=bg(cam,sk);a=lay(lambda c:M.draw(c,t,MS,at=(x,YO)),cam,sk);o=shadow(o,a,scr(cam,x,FL,sk),.52);o=put(o,a);o=put(o,lay(lambda c:bub(c,b[0],b[1],BR_*.9,t) if t<t0 else pop(c,b[0],b[1],BR_,t-t0,7+i),cam,sk),None);return o
def s5(t):
    o=np.full((H,W,3),(26,19,23),np.uint8)
    for i,a in enumerate((-2,18,38)):
        u=EASE['pop']((t-a)/8.);dy=(1-u)*1100*(-1 if i==1 else 1)
        if t<a+1: continue
        im=panel(i,t);m=skia.Surface(W,H);c=m.getCanvas();c.clear(0);l,r=(-SL if i==0 else 640*i),(1920+SL if i==2 else 640*(i+1));q=[(l+(SL/2 if i else 0)+8,0,0),(r+(SL/2 if i<2 else 0)-8,0,0),(r-(SL/2 if i<2 else 0)-8,H,0),(l-(SL/2 if i else 0)+8,H,0)];q=[(x,y+dy*1.,0) for x,y,_ in q];Pen(c,4.).fill(q,'#FFFFFF');M=m.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,3:]
        im=cv2.warpAffine(im,np.float32([[1,0,0],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE);A=M.astype(np.float32)/255.;o=np.clip(im*A+o*(1-A),0,255).astype(np.uint8);o=over(o,lambda c:Pen(c,9.,3+i).line(q,9.,closed=True,c_='#F6EBD0',wob=1.))
    return o
# ================================================================== 6  from above (0-156)
X6=2215.;YS=FL-6
SCHLUCK=dict(SITZ,h=.80,wb=1.26,btn=(16,18,10),l=0.,r=0.)
def y6(t): return YS if t<58 else YO+110*(1-EASE['pop'](lin(91,102,t)))
M6=Mote([(0,SITZ),(16,dict(SITZ,h=.90,bend=4),7,'soft'),(23,dict(SITZ,h=.82,btn=(18,16,10)),6,'soft'),(33,SCHLUCK,2,'snap'),(37,dict(SITZ,l=1.,r=1.,btn=(14,0,4)),5,'pop'),(43,HOCHS,6,'snap'),(54,dict(HOCHS,l=1.4,r=1.4,h=1.05),3,'snap'),(60,NASS,1,'lin'),(118,WISCH,5,'snap'),(126,dict(NASS,l=.9,r=.9),5,'soft'),(132,ARM,6,'soft'),(145,dict(NASS,h=.86,wb=1.14,l=.5,r=.5,sl=-1.1,btn=(0,12,0)),6,'soft')],x=lambda t:X6,y=y6)
HP=lumps(0,0,112,118,34,11,20,40);HF=lumps(0,6,104,40,20,6,18,32)
def heap6(t):
    """how the heap stands after it has come down"""
    q=.5*math.exp(-(t-58)*.16)*cos((t-58)*.62);k=1-.62*sm(92,102,t);return 1+.45*q,(1-.75*q)*k
def s6(t):
    cam=clamp((1.75+.55*sm(0,56,t)+.35*sm(92,112,t),X6+20,700+30*sm(92,112,t)));sk=(0,(20,-13,7,-3)[t-58]) if 58<=t<62 else (0,0);L=[]
    if t<58 or t>=92: L.append((lambda c:M6.draw(c,t,MS),(X6,FL)))
    o=bg(cam,sk);sx,sy=heap6(t) if t>=58 else (1,1);pl=lambda P,sx,sy,x,y:[(x+a*sx,y+b*sy,r*(sx*sy)**.5) for a,b,r in P]
    if 44<=t<58: u=lin(44,57,t);e=lay(lambda c:c.drawOval(skia.Rect.MakeXYWH(X6-150*u,FL-26*u,300*u,52*u),skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(int(120*u),70,60,110))),cam,sk);o=put(o,e,None)
    if t>=58: o=put(o,lay(lambda c:foam(c,pl(HP,sx,sy,X6,FL+4),t,4),cam,sk),(-7,5),1.04)
    A=[(lay(f,cam,sk),p) for f,p in L]
    if t<58: o=shadow(o,A[0][0],scr(cam,X6,FL,sk),.52)
    for a,p in A: o=put(o,a)
    if 84<=t<92:                                                  # first only the thing on her head
        v=EASE['pop'](lin(84,91,t));top=FL-150
        def an(c): I=Pen(c,3.9*MS,3);c.save();c.translate(X6,top+40*(1-v));c.scale(MS,MS);c.rotate(10*sin(t*1.4));e=[(-14,30,0),(-16,-40*v),(6,-92*v),(48,-112*v),(72,-96*v,0),(44,-84*v),(24,-44*v),(20,30,0)];I=Pen(c,3.9,3);I.fill(e,WET[0]);I.line(e);c.restore()
        a=lay(an,cam,sk);o=put(o,a);o=put(o,lay(lambda c:foam(c,pl([p for p in HP if p[1]>-104],sx,sy,X6,FL+4),t,4),cam,sk),(-7,5),1.04)
    if t>=92:                                                     # a beard and a hat
        u=sm(114,124,t);z=1-u;bt=M6.S[t]
        if t<124: o=put(o,lay(lambda c:(foam(c,[(X6+a*MS,y6(t)+(b+(34 if b<-150 else 0))*bt['h']*MS+70*u*u,r*MS*z**.5) for a,b,r in((-50,-196,22),(-20,-214,30),(18,-214,28),(48,-196,20),(-34,-52,20),(-14,-40,24),(12,-40,24),(34,-52,18),(0,-20,18))],t,9,2.6,2)),cam,sk),(-6,4),1.04)
        o=put(o,lay(lambda c:foam(c,pl(HF,sx,1-.45*sm(92,104,t),X6,FL+14),t,6),cam,sk),(-7,5),1.04)
    if 30<=t<36:                                                  # one drop, as a warning
        y=520+(FL-222*MS-520)*((t-27)/6.)**2;o=put(o,lay(lambda c:foam(c,[(X6+6,min(y,FL-216*MS),9),(X6+6,min(y,FL-216*MS)-9,6)],t,2,2.6,0),cam,sk),None) if t<33 else o
    if 33<=t<56: o=put(o,lay(lambda c:foam(c,[(X6+6+M6.S[t]['bend']*MS,YS-216*MS*M6.S[t]['h']+4,10),(X6+16+M6.S[t]['bend']*MS,YS-208*MS*M6.S[t]['h']+4,7),(X6-4+M6.S[t]['bend']*MS,YS-208*MS*M6.S[t]['h']+4,7)],t,2,2.6,0),cam,sk),None)
    if 50<=t<58: y=60+(FL-60-60)*((t-48)/10.)**2;o=put(o,lay(lambda c:foam(c,[(X6+a*.9,y+b*1.35+60,r*1.15) for a,b,r in HP],t,4),cam,sk),(-7,5),1.04)
    if 58<=t<76:
        Q=random.Random(5);u=t-58
        def sp(c):
            for i in range(15): a=Q.uniform(-2.9,-.25);v=Q.uniform(9,24);x=X6+cos(a)*(60+v*u);y=min(FL+20,FL-50+sin(a)*v*u*.9+1.3*u*u);r=Q.uniform(5,13);foam(c,[(x,y,r),(x+r*.8,y+r*.3,r*.6)],t,i,2.6,0)
        o=put(o,lay(sp,cam,sk),None)
    return o
# ================================================================== 7  it stays (0-136)
Y7=lambda t:YO
M7=Mote([(0,dict(NASS,h=.86,wb=1.14,l=.5,r=.5,sl=-1.1,btn=(0,12,0))),(10,SCHR,5,'snap'),(21,WEG,5,'snap'),(38,dict(WEG,h=.66,wb=1.26),6,'soft'),(48,dict(WEG,h=.74),4,'pop'),(62,EINS,4,'snap'),(74,dict(OBEN,h=.86),7,'pop'),(90,dict(OBEN,ra=((70,-80),(126,-150),(72,-236),190.),la=((-70,-80),(-110,-90),(-120,-120),-100.)),8,'soft'),(104,HAND,8,'soft'),(121,JUBEL,6,'pop')],x=lambda t:X6,y=Y7)
def b7(t):
    top=lambda q:YO-(204*q['h']+6)*MS-BR_*.86+4;q=M7.S[t]
    if t<44: u=t/44.;return X6+90*(1-u)**1.4+16*sin(t*.16)*(1-u),330+(top(M7.S[44])-330)*u**.92,1.
    if t<92: w=math.exp(-(t-44)*.10)*cos((t-44)*.55);return X6+q['bend']*MS+3*sin(t*.2),top(q)-10*abs(math.exp(-(t-44)*.09)*sin((t-44)*.36)),1+.26*w
    h=lambda q:(X6+(q['ra'][2][0]+14)*MS,YO+(q['ra'][2][1]-16)*MS-BR_*.94)
    u=sm(92,106,t);a=(X6+q['bend']*MS,top(q));b=h(q);return a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u-24*4*u*(1-u),1+.10*math.exp(-abs(t-106)*.2)*cos((t-106)*.6)
def s7(t):
    cam=clamp((2.65-.45*sm(8,20,t)+.80*sm(24,60,t)-.2*sm(84,108,t),X6+20+34*sm(86,108,t),730-14*sm(8,20,t)+24*sm(24,60,t)-16*sm(60,80,t)));x,y,q=b7(t);o=bg(cam);ml=1-.45*sm(0,136,t);sx,sy=heap6(156+t);pl=lambda P,sx,sy,x,y:[(x+a*sx,y+b*sy,r*(sx*sy)**.5) for a,b,r in P];o=put(o,lay(lambda c:foam(c,pl(HP,sx,sy*ml,X6,FL+4),t+156,4),cam),(-7,5),1.04)
    a=lay(lambda c:M7.draw(c,t,MS),cam);o=put(o,a);o=put(o,lay(lambda c:foam(c,pl(HF,sx,.55*ml,X6,FL+14),t+156,6),cam),(-7,5),1.04);o=put(o,lay(lambda c:bub(c,x,y,BR_,t,.05,q),cam),None)
    if 45<=t<52: o=put(o,lay(lambda c:[Pen(c,3.4,t).line([(x+cos(g)*50,y+30+sin(g)*20),(x+cos(g)*(62+6*(t-45)),y+30+sin(g)*(28+3*(t-45)))],4.,(.9,.1),'#FBF6E6') for g in(-.3,.3,pi-.3,pi+.3)],cam),None)
    if 0: u=t%22;o=put(o,lay(lambda c:Pen(c,2.4,2).shape([(X6-70*MS-4,YO-8*MS+u*u*.3),(X6-70*MS,YO-14*MS+u*u*.3),(X6-70*MS+4,YO-8*MS+u*u*.3),(X6-70*MS,YO-2*MS+u*u*.3)],'#C5E6EC',2.4),cam),None) if YO-8*MS+u*u*.3<FL else o
    return o
# ================================================================== 8  they dance (0-156)
def s8a(t):
    a=-2.2+t*.115;r=190.;cx,cy=960+14*sin(t*.05),560;x,y=cx+r*cos(a),cy+r*sin(a);x2,y2=cx-(r*.72)*cos(a),cy-(r*.72)*sin(a);k=1.18-.12*sm(0,56,t);M=np.float32([[k,0,960-960*k],[0,k,540-540*k]]);o=cv2.warpAffine(TOP,M,(W,H),flags=cv2.INTER_LINEAR);cam=(k,960,540)
    def fp(c):
        for i in range(int((t+20)/5.2)):
            b=-2.2+(i*5.2-20)*.115;s=1 if i%2 else -1;q=r+s*26;px,py=cx+q*cos(b),cy+q*sin(b);al=max(.12,.62-.011*(t-i*5.2));p=skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(int(al*255),92,112,142));c.save();c.translate(px,py);c.rotate(math.degrees(b)+(180 if 1 else 0));c.drawOval(skia.Rect.MakeXYWH(-13,-25,26,50),p);[c.drawCircle(d,-30-(3 if j==1 else 0),5,p) for j,d in enumerate((-9,0,9))];c.restore()
    o=put(o,lay(fp,cam),None);sh=lay(lambda c:(c.drawOval(skia.Rect.MakeXYWH(x-140,y-36,170,150),skia.Paint(AntiAlias=True,Color=0x60463C6E)),c.drawOval(skia.Rect.MakeXYWH(x2-150,y2+10,110,90),skia.Paint(AntiAlias=True,Color=0x30463C6E))),cam);o=put(o,sh,None)
    def arms(c):
        I=Pen(c,3.9,4)
        for s in(-1,1): n=(-sin(a)*s,cos(a)*s);p=[(x+n[0]*60,y+n[1]*60),(x-cos(a)*110+n[0]*96,y-sin(a)*110+n[1]*96),(x2+cos(a)*46+n[0]*60,y2+sin(a)*46+n[1]*60)];limb(I,p,(19,17,16),WET[0]);h=[(p[2][0]+18*cos(j),p[2][1]+16*sin(j)) for j in np.linspace(0,2*pi,9,endpoint=False)];I.fill(h,WET[0]);I.line(h,closed=True)
    o=put(o,lay(arms,cam),(-9,7));o=put(o,lay(lambda c:mabove(c,x,y,1.05,t/10.4,1.,ear=.4*sin(t*.3),rot=math.degrees(a)-90,wet=1),cam),(-9,7));return put(o,lay(lambda c:bub(c,x2,y2,88,t,.06),cam),None)
def x8(t): return 1130+470*sm(60,86,t)+60*sm(86,128,t)
def y8(t): u=lin(64,86,t);return YO-200*4*u*(1-u)*(1 if 64<t<86 else 0)
def spin(t):
    a=2*pi*(t-92)/14.;s,c_=sin(a),cos(a);C=(1 if c_>=0 else -1)*max(.62,abs(c_));return R(h=1.12,wb=.88,wm=.96,ear=.6,l=0.,r=0.,btn=(46*s,-18,8*s),rim=-12.*s,la=((-60,-100),(-120*C,-126),(-172*C,-120+20*s),180. if C>0 else 0.),ra=((40*s+20,-110),(60*s+10,-190),(16*s,-262),-90.),legs=(((-20,-14),(-6,24),(0,62)),((24,-14),(60*c_+20,8),(26*c_+10,34))),ft=(16.,40.),nobtn=c_<-.25)
M8=Mote([(56,HAND),(57,HOCKE,5,'soft'),(64,SPRUNG,4,'snap'),(84,HOCKE,4,'snap'),(92,spin,5,'lin'),(127,HOCKE,4,'snap'),(133,EINBEIN,7,'pop')],x=x8,y=y8)
def b8(t):
    q=M8.S[t];x,y=x8(t),y8(t);h=(x+(q['ra'][2][0]+6)*MS,y+(q['ra'][2][1]-q['up']-20)*MS-BR_*.94);an=(x+(q['bend']+14)*MS,y-(326*q['h'])*MS-BR_*.9);u=sm(126,136,t);return h[0]+(an[0]-h[0])*u,h[1]+(an[1]-h[1])*u-34*4*u*(1-u),1+.12*math.exp(-abs(t-86)*.25)+.1*math.exp(-abs(t-137)*.25)
def s8(t):
    if t<56: return s8a(t)
    x,y,q=b8(t);cam=clamp((1.55+.35*sm(88,136,t),x8(t)+30,620+70*sm(88,136,t)));o=bg(cam);R_=random.Random(3);a=lay(lambda c:M8.draw(c,t,MS),cam);o=shadow(o,a,scr(cam,x8(t),FL),.52 if y8(t)>YO-10 else .36);o=put(o,a);o=put(o,lay(lambda c:bub(c,x,y,BR_,t,.05,q),cam),None)
    if 92<=t<128:                                                 # what is still wet flies away
        o=put(o,lay(lambda c:[(lambda g,v:Pen(c,2.4,i).shape([(x8(t)+cos(g)*v-4,YO-60+sin(g)*v*.34),(x8(t)+cos(g)*v,YO-66+sin(g)*v*.34),(x8(t)+cos(g)*v+4,YO-60+sin(g)*v*.34),(x8(t)+cos(g)*v,YO-54+sin(g)*v*.34)],'#C5E6EC',2.4))(i*2.4+t*.1,70+((t*7+i*31)%110)) for i in range(9)],cam),None)
    return o
# ================================================================== 9  ping (0-126)
X9=1690.
M9=Mote([(0,KUSCH),(36,AUGE,4,'snap'),(50,KUSCH,8,'soft'),(63,SCHAU,4,'snap'),(74,FERN,5,'snap'),(88,TRAUR,8,'soft'),(100,HEB,7,'pop'),(107,STUPS,4,'snap'),(118,WINK,8,'soft')],x=lambda t:X9+3*sin(t*.12)*(t<34),y=lambda t:YO)
pk9=lambda t:kv([(0,0),(32,0),(34,1.),(59,1.),(61,2.),(68,2.),(70,3.),(77,3.),(79,4.),(84,4.),(86,5.),(90,5.),(92,6.),(95,6.),(97,7.),(100,8.),(102,9.),(104,10.),(107,12.),(112,14.5),(116,17.)],t)/18.
def b9(t):
    q=M9.S[t];f=lambda k:(X9+k[0]*MS,YO+k[1]*MS);a=f((148+q['bend']*.2,-84));h=lambda q:((q['la'][2][0]+q['ra'][2][0])/2,(q['la'][2][1]+q['ra'][2][1])/2);g=h(q);u=sm(74,80,t);v=sm(98,106,t);b=(X9+(g[0]+74)*MS,YO+(g[1]-6)*MS);d=(X9+(g[0]+6)*MS,YO+(g[1]-q['up']-24)*MS-BR_*.9);x=a[0]*(1-u)+b[0]*u;y=a[1]*(1-u)+b[1]*u;x=x*(1-v)+d[0]*v;y=y*(1-v)+d[1]*v
    if t>=111: w=t-111;x+=1.6*w+6*sin(w*.2);y=b9(110)[1]-9*w-.12*w*w
    return x,y
def s9(t):
    x,y=b9(t);cam=clamp((3.2-.75*sm(68,82,t)-.35*sm(98,116,t),X9+36,738-34*sm(68,82,t)*.5-50*sm(98,122,t)));o=shot(cam,[(lambda c:M9.draw(c,t,MS),(X9,FL))],bubs=[(x,y,BR_,t,.05+.02*sm(60,80,t))])
    pg=[tt for tt in(33,60,69,78,85,91,96) if tt<=t<tt+4]
    if pg: i=(33,60,69,78,85,91,96).index(pg[0]);p=BR0[[j for j,z in enumerate(BR0) if len(z)>2][(3,1,0,13,12,2,11)[i]]];q=M9.S[t];ax,ay=X9+(p[0]*1.32+q['bend']*.3)*MS,YO+((p[1]+100)*1.32-100*q['h'])*MS;g=math.atan2(p[1]+100,p[0]);u=t-pg[0];o=put(o,lay(lambda c:[Pen(c,3.,t).line([(ax+cos(g+d)*8,ay+sin(g+d)*8),(ax+cos(g+d)*(18+5*u),ay+sin(g+d)*(18+5*u))],3.6,(.9,.1),'#FBF6E6') for d in(-.8,0,.8)],cam),None)
    return o
# ================================================================== 10  him (0-150)
XF=1010.;SF=.44
bo=lambda **k:{**dict(la=((-6,-440),(-60,-330),(-96,-240),'splay',100.),ra=((10,-436),(-10,-330),(40,-250),'splay',70.)),**k}
RUHE=bo(b='proud',neck=(-20,-480),rot=-8,h=dict(lid=(.40,.40),mouth='smug',brow=(-10,-8),px=10,py=-8,ear='arch'),la=((-34,-440),(-160,-350),(-90,-236),'fist',30.),ra=((-6,-430),(120,-350),(70,-236),'fist',150.))
SEHN=dict(RUHE,neck=(0,-484),rot=6,h=dict(lid=(-1.1,-1.1),px=26,py=0,pr=5.6,mouth='ajar',brow=(-22,-20),ear='up'))
GEM=dict(b='stand',neck=(-10,-474),rot=-4,h=dict(lid=(.42,.38),px=26,py=2,mouth='smirk',brow=(12,-16),ear='arch'),la=((-24,-440),(-150,-360),(-86,-236),'fist',40.),ra=((16,-440),(140,-380),(196,-486),'point',-84.))
HIN=dict(GEM,neck=(16,-470),rot=6,h=dict(lid=(.30,.24),px=28,py=2,mouth='smirk',brow=(12,-18),ear='up'),ra=((24,-440),(150,-400),(256,-520),'point',-16.))
STARR=dict(HIN,rot=2,h=dict(lid=(-1.,-1.),px=30,py=10,pr=5.,mouth='flat',brow=(-22,-20),ear='low'))
PFF=dict(b='reach',neck=(-14,-488),rot=-14,h=dict(lid=(.3,.3),px=-22,py=-22,mouth='smile',brow=(-16,-16),ear='low'),la=((-24,-440),(-110,-370),(-70,-270),'fist',60.),ra=((24,-440),(170,-560),(96,-730),'point',-160.))
SCHIEL=dict(PFF,neck=(4,-486),rot=0,h=dict(lid=(-1.1,-1.1),px=20,py=14,pr=5.,mouth='wob',brow=(-20,-20),ear='low'),la=((-24,-440),(-60,-340),(-60,-250),'splay',95.),ra=((24,-440),(60,-340),(66,-250),'splay',85.))
NICHT=dict(b='reach',neck=(-16,-494),rot=-10,h=dict(lid=(-1.2,-1.2),px=28,py=10,pr=4.6,pop=1.12,mouth='grit',brow=(-26,-26),ear='up'),la=((-30,-450),(-150,-460),(-170,-610),'splay',-90.),ra=((34,-450),(200,-420),(316,-560),'splay',-80.))
F10=Fluff([(0,RUHE),(26,SEHN,5,'snap'),(38,GEM,8,'pop'),(50,HIN,9,'soft'),(66,STARR,3,'snap'),(88,PFF,8,'pop'),(112,SCHIEL,5,'snap'),(124,dict(SCHIEL,h=dict(SCHIEL['h'],lid=(.98,.98),mouth='grit')),2,'lin'),(129,NICHT,5,'pop')],x=lambda t:XF,y=lambda t:FL)
XM=1700.
M10=Mote([(0,R(h=1.06,l=1.35,r=1.35,ear=.3,btn=(-32,-14,0),rim=11.,la=((-70,-80),(-60,-30),(-10,-44),-10.),ra=((70,-80),(60,-30),(10,-40),190.))),(130,R(h=1.02,l=1.35,r=1.35,ear=-.2,btn=(-32,-8,0),rim=11.,la=((-70,-80),(-80,-40),(-60,0),90.),ra=((70,-80),(80,-40),(70,0),90.)),5,'soft')],x=lambda t:XM,y=lambda t:YO)
def b10(t):
    hx,hy=XF+202,FL-262;u=lin(0,30,t);x=hx+760*(1-u)**1.5;y=hy-150*(1-u)**1.2+7*sin(t*.13);v=sm(100,116,t);nx,ny=XF+145,FL-264;return x+(nx-x)*v,y+(ny-y)*v
def s10(t):
    x,y=b10(t);cam=clamp((1.95-.10*sm(30,60,t)-.72*sm(70,82,t)+.95*sm(94,114,t)-.62*sm(125,131,t),x-90+ (150*(1-sm(0,30,t)))-20*sm(30,60,t)+30*sm(100,116,t)+300*sm(70,82,t)-300*sm(94,114,t)+210*sm(125,131,t),(470+190*sm(0,34,t)+20*sm(70,82,t)-20*sm(94,114,t))));L=[(lambda c:F10.draw(c,t,SF),(XF,FL+6))]
    if t>=60: L.insert(0,(lambda c:M10.draw(c,t,MS),(XM,FL)))
    o=shot(cam,L,bubs=[(x,y,BR_,t,.05+.04*sm(112,124,t))] if t<124 else [])
    if t>=124: o=put(o,lay(lambda c:pop(c,*b10(124),BR_,t-124,4),cam),None)
    return o
# ================================================================== 11  her (0-66)
STILL=R(h=.96,ear=-.6,l=1.1,r=1.1,btn=(-6,2,0),rim=0.,sp=1.)
SAUER=dict(STILL,h=.90,wb=1.12,wm=1.08,l=.66,r=.66,sl=1.4,btn=(-4,10,0),ear=-.2,la=((-70,-90),(-120,-70),(-110,-10),100.),ra=((70,-90),(120,-70),(110,-10),80.))
VOLL=dict(SAUER,h=1.10,wb=1.0,sp=2.5,ear=1.,l=.8,r=.8,btn=(-2,-8,0),la=((-74,-100),(-140,-110),(-170,-60),120.),ra=((74,-100),(140,-110),(170,-60),60.))
def renn(t):
    p=t/7.;s=sin(2*pi*p);u=abs(s);return R(h=1.+.06*u,wb=1.,sp=2.2,ear=.9,l=.7,r=.7,sl=1.4,btn=(4*s,-4,6*s),rim=0.,up=14*u,bend=16*s,la=((-74,-100),(-140,-130-50*s),(-150,-60-120*max(0,s)),120.-200*max(0,s)),ra=((74,-100),(140,-130+50*s),(150,-60-120*max(0,-s)),60.+200*max(0,-s)),legs=(((-34,-14),(-52,20-26*max(0,s)),(-40,62-54*max(0,s))),((34,-14),(52,20-26*max(0,-s)),(40,62-54*max(0,-s)))),ft=(30*max(0,s),30*max(0,-s)))
M11=Mote([(0,STILL),(14,SAUER,7,'soft'),(25,VOLL,3,'snap'),(34,renn,3,'lin')],x=lambda t:0.,y=lambda t:0.)
def s11(t):
    if t>=54: return np.zeros((H,W,3),np.uint8)+np.array([26,19,23],np.uint8)
    k=1.9+.35*sm(0,24,t);u=lin(34,53,t);sc=MS*k*(1. if t<34 else 1/(1-.955*u**.85));fy=660+ (0 if t<34 else 110*sc*EASE['soft'](u)+(540-660)*EASE['soft'](u)) ;cam0=clamp((k*(1+.1*u),1700,690));o=bg(cam0,(0,0));cam=(1.,960,540);sk=(0,(9,-7,4)[t-26]) if 26<=t<29 else (0,0)
    if t>=36: o=cv2.GaussianBlur(o,(0,0),1+6*u)
    ox=17*sc*u**4;a=lay(lambda c:M11.draw(c,t,1.,at=(0,0)) if 0 else (c.translate(960+ox,fy),c.scale(sc,sc),small(c,{**M11.S[t],'at':None,'seed':5}) if 0 else M11.draw(c,t,1.,at=(0.,0.))),cam,sk);o=shadow(o,a,(960,fy+76*sc),.52) if sc<3 else o;return put(o,a)
ALL=((M1,130),(M2,66),(M3,62),(M4,100),(M5a,90),(M5b,90),(M5c,90),(M6,160),(M7,140),(M8,160),(M9,130),(F10,154),(M10,154),(M11,60))
SEQ=[(s1,126),(s2,62),(s3,58),(s4,96),(s5,86),(s6,156),(s7,136),(s8,156),(s9,126),(s10,150),(s11,84)]
ST=np.cumsum([0]+[n for _,n in SEQ]);N=int(ST[-1])
def extras():
    one=lambda M,f:finish(M,200,f)
    one(M1,lambda t:dict(l=0.,r=0.) if 62<t and bl(t,8) else {});one(M4,lambda t:dict(one=one4(t),**(dict(shk=0) if 0 else {})));one(M6,lambda t:dict(wet=1.,sp=.15) if t>=58 else {});one(M7,lambda t:dict(wet=1.,sp=.15));one(M8,lambda t:dict(wet=1.-.35*sm(92,130,t),sp=.15));one(M9,lambda t:dict(wet=.6*(1-sm(30,100,t)),pk=pk9(t)))
def frame(f):
    i=int(np.searchsorted(ST,f,side='right'))-1;return SEQ[i][0](f-int(ST[i]))
if __name__=='__main__':
    ready();extras()
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{T_}touch_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(T_+'to.txt','w').write(''.join(f"file 'touch_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',T_+'to.txt','-c','copy',T_+'touch.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);h=w*9//16;R_=[]
        for d in sys.argv[2:]:
            f=int(ST[int(d.split(':')[0])-1])+int(d.split(':')[1]) if ':' in d else int(d);a=cv2.resize(np.ascontiguousarray(frame(f)),(w,h),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(40,40,220),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/to.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
