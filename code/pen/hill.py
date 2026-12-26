"""hill.py: he has decided to get a biscuit of his own. In the hall there's a hill that wasn't there yesterday.
python3 hill_bg.py; python3 hill_bg.py near; once; python3 hill.py 0 40 .. -> /tmp/hill.jpg; python3 hill.py render"""
from drop2 import *
import drop2 as D2,cat as KA
BO.PL[0]=CR.TPE[0]=True
SF,CX,CY,S_=.30,2250.,900.,.72
_b={}
def pan(k):
    if k not in _b: _b[k]=cv2.imread(T_+k+'.png')
    return _b[k]
def look2(cam,f,shake=(0,0),near=None):
    """world = the picture of the long hall. near: from the picture that is painted twice as near"""
    k,cx,cy=cam;ZOOM[0]=k;tx,ty=960-cx*k+shake[0],540-cy*k+shake[1]
    if near is None: near=k>1.62
    if near: q=k/2.1;b=cv2.warpAffine(pan('hallnear'),np.float32([[q,0,tx+640*k],[0,q,ty+220*k]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    else: b=cv2.warpAffine(pan('hall'),np.float32([[k,0,tx],[0,k,ty]]),(W,H),flags=cv2.INTER_LINEAR if k<1.3 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    def g(c): c.translate(tx,ty);c.scale(k,k);f(c)
    return over(b,g)
# ------------------------------------------------------------------ she
BN=[None]                                                     # her breath may have its own clock
def br(t):
    if BN[0] is not None: return 2.4*sin(2*pi*BN[0]/64.)
    return 2.6*(sin(2*pi*t/62.)) if t<470 else 1.2*sin(2*pi*t/62.)
CON=[(1190,-50),(1090,-110),(1020,-210),(950,-344),(860,-424),(790,-440),(600,-430),(420,-372),(330,-372),(250,-392)]
def hillpath(t):
    b=br(t);k={-350:2,-440:4,-430:6,-372:14,-392:12};P=[(CX-x*S_,CY+(y-k.get(y,0)*b)*S_) for x,y in CON];P=[(200,CY),(900,CY),(1250,CY),(CX-1290*S_,CY)]+P+[(CX-140*S_,CY-396*S_-6*b),(CX-40*S_,CY-398*S_-2*b)];Q,L=even(spl(P),4.);d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];return Q,d
def onhill(s,t):
    Q,d=hillpath(t);x,y=np.interp(s,d,Q[:,0]),np.interp(s,d,Q[:,1]);a=(np.interp(s-16,d,Q[:,0]),np.interp(s-16,d,Q[:,1]));b=(np.interp(s+22,d,Q[:,0]),np.interp(s+22,d,Q[:,1]));return x,y,math.atan2(b[1]-a[1],b[0]-a[0])
def cat(c,t,q=None,pawx=0.,tail=None,dx=0.,front=True):
    q={**dict(lid=.95,pw=.2,ear=0.,wh=.5*sin(t*.1)),**(q or {})};c.save();c.translate(2*CX+dx,0);c.scale(-1,1);KA.lying(c,CX,CY,S_,q,tail=.35*sin(t*.045) if tail is None else tail,pawx=pawx,breath=br(t));c.restore()
def catshadow(c): c.drawOval(skia.Rect.MakeXYWH(CX-1040*S_,CY-26,1420*S_,54),skia.Paint(AntiAlias=True,Color=col('#4A2A24',.42)))
def tailhat(c,t):
    """it has found a place to rest: on his head, like a fur hat"""
    u=EASE['pop'](lin(384,394,t));v=sm(405,418,t);q=6*sin(t*.35);tip=TIPT.at(383);A=[(CX-1010*S_,CY-60),(CX-1010*S_-90,CY-230),((CX-1010*S_+tip[0])/2-220,tip[1]-160),((CX-1010*S_+tip[0])/2-60,tip[1]-190),(tip[0]-120,tip[1]-90),tip]
    B_=[(1500,700),(1600,280),(1900,232),(2140,306),(2262,352),(2350,340+q)];P=[(p[0]+(r[0]-p[0])*u-300*v,p[1]+(r[1]-p[1])*u-260*v-40*sin(pi*u)*(u<1)) for p,r in zip(A,B_)];I=Pen(c,5.,6);limb(I,P,(62,60,56,52,46,34),KA.CA,(KA.CS,1));dx_,dy_=P[-1][0]-P[-2][0],P[-1][1]-P[-2][1];g=math.atan2(dy_,dx_);x,y=P[-1];I.fill([(x+17*cos(k),y+17*sin(k)) for k in np.linspace(0,2*pi,12,endpoint=False)],KA.CA);I.line([(x+16.5*cos(g+k),y+16.5*sin(g+k)) for k in np.linspace(-1.6,1.6,9)],5.,(1,1))
def tailto(c,tip,mid=None,w=1.,base=(CX-1010*S_,CY-60)):
    """her tail has a mind of its own"""
    I=Pen(c,5.,6);mx,my=mid or ((base[0]+tip[0])/2-60,min(base[1],tip[1])-190);P=[base,(base[0]-90,base[1]-170),(mx-160,my+30),(mx,my),(tip[0]-120,tip[1]-90) if mid is None else ((mx+tip[0])/2,(my+tip[1])/2-20),tip];limb(I,P,tuple(v*S_*w for v in(92,88,82,76,70,58,44)),KA.CA,(KA.CS,1))
    dx_,dy_=P[-1][0]-P[-2][0],P[-1][1]-P[-2][1];g=math.atan2(dy_,dx_);z=[(tip[0]+22*S_*w*cos(k),tip[1]+22*S_*w*sin(k)) for k in np.linspace(0,2*pi,12,endpoint=False)];I.fill(z,KA.CA);I.line([(tip[0]+21*S_*w*cos(g+k),tip[1]+21*S_*w*sin(g+k)) for k in np.linspace(-1.6,1.6,9)],5.,(1,1))
# ------------------------------------------------------------------ he
FMR=loop([(0.,122,-52,-14),(.10,84,-48,0),(.28,-6,-48,0),(.46,-108,-54,26),(.58,-132,-108,62),(.74,-20,-196,34),(.88,108,-132,-22)])
def march(ph,lean=12.,mood=1.):
    """he has had enough. He tells himself so all the way"""
    y=13*cos(4*pi*(ph-.06))-6;g=sin(2*pi*ph);q=cos(4*pi*(ph-.16));S=[(34+lean*2,-474+y),(-14+lean,-320+y),(0,-146+y*.5)]
    def leg(hx,p): x,yy,a=FMR(p);H_=(hx,-146+y*.5);return (H_,knee(H_,(x,yy),104.),(x,yy),a)
    ha=(S[0][0]-20+128*g,-262+y-26*abs(g));hb=(S[0][0]-20-128*g,-262+y-26*abs(g));e=lambda h,sg:((S[0][0]+h[0])/2-34,-344+y+10*q);mut=int(ph*4)%4
    return dict(b=sack(S,1.),neck=S[0],rot=4+4*q,sq=(1.,1.-.018*q),h=dict(lid=(.10,.04),px=22.,py=4.,mouth='grit' if mut in(0,2) else 'flat',brow=(15.,14.),ear='low',ear2='arch',eu=.4),la=((S[0][0]-26,-436+y),e(hb,-1),hb,'fist',40.-40*g),ra=((S[0][0]-6,-428+y),e(ha,1),ha,'fist',40.+40*g),lf=leg(24,ph+.5),rf=leg(-20,ph))
def P_(**k): return cv(k)
HALT=P_(S=[(26,-476),(-20,-322),(0,-146)],hd=(2,1.,1.),h=dict(lid=(.10,.04),px=18.,py=-4.,mouth='flat',brow=(6.,4.),ear='arch'),la=([(0,-436),(-70,-360),(-90,-262)],'fist',90),ra=([(14,-428),(-10,-330),(60,-262)],'fist',70),lf=([(24,-146),(96,-150),(120,-96)],-16),rf=([(-20,-146),(-34,-96),(-40,-48)],0))
DOWN=P_(S=[(60,-440),(10,-320),(-10,-140)],hd=(34,1.,1.),h=dict(lid=(-.5,-.5),px=20.,py=26.,mouth='flat',brow=(-10.,-8.),ear='low'),la=([(30,-410),(-60,-360),(-110,-290)],'splay',140),ra=([(44,-400),(40,-300),(90,-226)],'splay',60),lf=([(20,-140),(70,-100),(60,-48)],0),rf=([(-30,-140),(-50,-96),(-56,-48)],0))
OHH=P_(S=[(-10,-500),(-24,-340),(0,-150)],w=.92,hd=(-14,1.,1.08),h=dict(W_O,px=22.,py=4.,pr=4.6,pop=1.12,mouth='wob',ear='up'),la=([(-24,-456),(-120,-420),(-96,-540)],'splay',-70),ra=([(-6,-450),(90,-430),(70,-548)],'splay',-110),lf=([(20,-150),(26,-96),(24,-48)],0),rf=([(-24,-150),(-34,-96),(-36,-48)],0))
def tipto(t):
    """as if the floor were asleep: one leg far out, slowly, and only then the rest"""
    p=((t-222)/27.);i=int(p);u=p-i;v=sm(0.,.55,u);w=sm(.5,1.,u);x0=-70+0*v;fx=-118+236*v;fy=-48-(150*sin(pi*v))*(v<1);bk=lambda:0
    hx=-58+118*w;S=[(hx+44-20*sin(pi*v),-452-26*sin(pi*u)),(hx-26,-318-20*sin(pi*u)),(hx-6,-146-16*sin(pi*u))];f1=(fx-60*w*0+0,fy);f2=(0.,-48.)
    sw_=(hx+16,S[2][1]),knee((hx+16,S[2][1]),(f1[0]+0,f1[1]),104.),f1,(34*sin(pi*v) if v<1 else 0.);st_=(hx-20,S[2][1]),knee((hx-20,S[2][1]),(f2[0],f2[1]),104.),f2,20*w
    d=cv(dict(S=S,hd=(10-10*sin(pi*u),1.,1.),h=dict(lid=(-.55,-.5),px=26.,py=6.+14*v,mouth='grit',brow=(-14.,-12.),ear='up'),la=([(S[0][0]-30,S[0][1]+36),(S[0][0]-130,S[0][1]+90),(S[0][0]-110,S[0][1]-10)],'splay',-80+30*sin(p*2)),ra=([(S[0][0]-10,S[0][1]+44),(S[0][0]+90,S[0][1]+110),(S[0][0]+140,S[0][1]+10)],'splay',-60-30*sin(p*2)),lf=([(0,-146),(0,-96),(0,-48)],0),rf=([(0,-146),(0,-96),(0,-48)],0)))
    a=tuple(tuple(map(float,q)) for q in sw_[:3])+(float(sw_[3]),);b=tuple(tuple(map(float,q)) for q in st_[:3])+(float(st_[3]),);d['rf'],d['lf']=(a,b) if i%2==0 else (b,a);return d
RUTSCH=P_(S=[(-100,-330),(-70,-210),(20,-90)],hd=(-8,1.,1.03),h=dict(W_O,px=26.,py=12.,mouth='grit',ear='up'),la=([(-110,-300),(-190,-380),(-180,-480)],'splay',-90),ra=([(-86,-296),(20,-370),(60,-470)],'splay',-70),lf=([(30,-90),(130,-110),(214,-84)],-30),rf=([(10,-80),(110,-60),(200,-50)],-24))
SITZH=P_(S=[(4,-346),(-52,-236),(-20,-84)],hd=(-4,1.,1.),h=dict(W_O,px=0.,py=-10.,mouth='wob',ear='up'),la=([(-16,-310),(-110,-250),(-150,-150)],'grab',110),ra=([(4,-306),(70,-240),(130,-170)],'grab',60),lf=([(20,-90),(100,-96),(150,-44)],0),rf=([(-10,-80),(76,-70),(116,-30)],0))
JUMP=P_(S=[(10,-560),(-24,-420),(0,-250)],w=.86,hd=(-18,1.,1.10),h=dict(W_O,px=6.,py=20.,pop=1.12,mouth='yell',jaw=20.,ear='up'),la=([(-6,-520),(-120,-580),(-160,-690)],'splay',-110),ra=([(14,-510),(120,-580),(150,-690)],'splay',-70),lf=([(24,-250),(120,-250),(90,-170)],50),rf=([(-24,-250),(-110,-240),(-90,-160)],70))
LIMBO=P_(S=[(-210,-320),(-90,-300),(20,-170)],w=.88,hd=(-62,1.04,.96),h=dict(W_O,px=24.,py=-20.,mouth='grit',ear='low'),la=([(-200,-280),(-290,-210),(-330,-110)],'splay',120),ra=([(-180,-330),(-120,-430),(-190,-520)],'splay',-120),lf=([(30,-170),(110,-140),(96,-48)],0),rf=([(0,-160),(60,-90),(20,-48)],0))
SPLIT=P_(S=[(10,-640),(-20,-500),(0,-330)],w=.9,hd=(10,1.,1.),h=dict(W_O,px=0.,py=28.,mouth='grit',ear='up'),la=([(-6,-600),(-100,-560),(-190,-600)],'splay',190),ra=([(16,-590),(110,-550),(200,-590)],'splay',-10),lf=([(24,-330),(150,-340),(262,-330)],-10),rf=([(-24,-330),(-150,-340),(-262,-330)],180))
STATUE=P_(S=[(-4,-500),(-16,-340),(0,-148)],w=.90,hd=(-2,1.,1.04),h=dict(lid=(-1.2,-1.2),px=-20.,py=-22.,pr=5.,mouth='flat',brow=(-22.,-20.),ear='low'),la=([(-24,-460),(-60,-350),(-50,-230)],'fist',92),ra=([(6,-456),(44,-350),(38,-232)],'fist',88),lf=([(18,-148),(20,-96),(20,-48)],0),rf=([(-24,-148),(-26,-96),(-28,-48)],0))
LOOKD=P_(S=[(110,-330),(0,-300),(-60,-130)],hd=(44,1.,1.),h=dict(W_O,px=22.,py=26.,mouth='wob',ear='low'),la=([(90,-310),(20,-240),(-10,-150)],'grab',80),ra=([(110,-290),(190,-250),(230,-170)],'grab',60),lf=([(-30,-140),(50,-130),(30,-48)],0),rf=([(-70,-130),(0,-90),(-60,-48)],0))
def STREICH(t): a=26*sin(t*.42);return P_(S=[(104,-326),(-4,-296),(-60,-130)],hd=(38,1.,1.),h=dict(lid=(-.3,-.3),px=22.,py=26.,mouth='smile' if 0 else 'smug',brow=(-14.,-12.),ear='low'),la=([(84,-306),(20,-240),(-10,-150)],'grab',80),ra=([(104,-286),(190+.4*a,-240),(216+a,-120-.12*abs(a))],'splay',64+.5*a),lf=([(-30,-140),(50,-130),(30,-48)],0),rf=([(-70,-130),(0,-90),(-60,-48)],0))
def zitt(P): return lambda t:dict(P,rot=P['rot']+5*sin(t*2.7),neck=(P['neck'][0]+7*sin(t*3.1),P['neck'][1]+6*sin(t*2.3)))
SCHNURR=P_(S=[(10,-430),(-34,-300),(-10,-130)],hd=(0,1.,1.),h=dict(W_O,px=0.,py=0.,mouth='grit',ear='up'),la=([(-10,-390),(-110,-330),(-150,-240)],'splay',120),ra=([(12,-386),(100,-320),(140,-230)],'splay',60),lf=([(20,-130),(80,-100),(66,-48)],0),rf=([(-24,-130),(-70,-96),(-60,-48)],0))
LAND_=P_(S=[(-60,-250),(-60,-170),(10,-66)],w=1.1,hd=(8,1.06,.86),h=dict(lid=(.98,.98),brow=(8.,8.),mouth='wob',ear='low'),la=([(-70,-220),(-150,-130),(-180,-40)],'splay',90),ra=([(-50,-216),(40,-140),(70,-50)],'splay',90),lf=([(20,-70),(110,-110),(170,-60)],-20),rf=([(0,-60),(90,-70),(140,-30)],-10))
HUG=P_(S=[(-6,-356),(-30,-230),(0,-80)],hd=(-3,1.,1.),h=dict(lid=(-.12,-.18),px=-4.,py=4.,mouth='flat',brow=(0.,0.),ear='arch'),la=([(-30,-310),(-90,-230),(-60,-140)],'fist',80),ra=([(0,-306),(110,-290),(196,-330)],'splay',-30),lf=([(20,-80),(110,-84),(170,-40)],0),rf=([(-10,-70),(80,-60),(140,-26)],0))
HUG0=dict(HUG,h={**HUG['h'],**W_O,'mouth':'wob','ear':'up'})
SEITE=P_(S=[(10,-360),(-26,-232),(0,-80)],hd=(12,1.,1.),h=dict(lid=(-.5,-.5),px=26.,py=22.,mouth='flat',brow=(-14.,2.),ear='up'),la=([(-20,-314),(-90,-230),(-60,-140)],'fist',80),ra=([(14,-306),(110,-290),(180,-300)],'splay',-10),lf=([(20,-80),(110,-84),(170,-40)],0),rf=([(-10,-70),(80,-60),(140,-26)],0))
LANG=P_(S=[(60,-330),(0,-226),(0,-80)],hd=(26,1.,1.),h=dict(lid=(-.3,-.3),px=26.,py=20.,mouth='grit',brow=(4.,2.),ear='low'),la=([(30,-296),(-80,-230),(-60,-140)],'fist',80),ra=([(66,-280),(640,-340),(1190,40)],'grab',20),lf=([(20,-80),(110,-84),(170,-40)],0),rf=([(-10,-70),(80,-60),(140,-26)],0))
'''---- when'''
def way(t):
    """how far along the hill he is"""
    if t<150: return 1010+6.35*t-300*0
    if t<222: return 1010+6.35*150
    s=1010+6.35*150
    if t<303: p=(t-222)/27.;i=int(p);u=p-i;return s+(i+sm(.5,1.,u))*98.
    s+=3*98;u=(t-303)/15.;return min(way_head(t),s+(way_head(t)-s)*min(1.,u*u*(1.6-.6*u))) if t<318 else way_head(t)
def way_head(t): return hillpath(t)[1][-1]-2.
def fpos(t):
    if t<500: 
        x,y,a=onhill(way(t),t);y+=0
        if t>=318: x,y=CX+40*S_,CY-398*S_-2*br(t);a=0.
        h=0.
        for t0,t1,hh in((328,343,150),(372,388,215)): 
            if t0<t<t1: u=(t-t0)/(t1-t0);h=hh*4*u*(1-u)
        return x,y-h*SF*1.0,a if t<318 else 0.
    return None
FHa=Fluff([(0,lambda t:march(t/21.)),(150,HALT,8,'pop'),(165,DOWN,12,'soft'),(181,OHH,8,'snap'),(216,lambda t:tipto(t),12,'soft'),(302,RUTSCH,7,'snap'),(319,SITZH,8,'pop'),(327,JUMP,5,'snap'),(341,SITZH,5,'fall'),(354,LIMBO,6,'snap'),(366,SITZH,6,'soft'),(371,SPLIT,5,'snap'),(386,STATUE,5,'fall'),(424,LOOKD,12,'soft'),(441,STREICH,8,'soft'),(476,zitt(SCHNURR),8,'soft'),(505,RUTSCH,7,'snap')],x=lambda t:fpos(min(t,499))[0]/SF,y=lambda t:fpos(min(t,499))[1]/SF,wind=lambda t:0.)
DUCK=P_(S=[(10,-300),(-50,-200),(0,-70)],w=1.1,hd=(6,1.04,.92),h=dict(lid=(-.6,-.6),px=20.,py=-10.,mouth='grit',brow=(10.,8.),ear='low'),la=([(-20,-270),(-110,-200),(-90,-100)],'splay',90),ra=([(14,-266),(90,-200),(120,-100)],'splay',90),lf=([(20,-80),(90,-90),(70,-48)],0),rf=([(-20,-80),(50,-90),(-40,-48)],0))
LANDS=P_(S=[(20,-340),(-70,-240),(-10,-104)],w=1.1,hd=(14,1.03,.90),h=dict(lid=(-1.2,-1.2),px=-20.,py=0.,mouth='grit',ear='low'),la=([(-6,-310),(-110,-300),(-190,-350)],'splay',190),ra=([(24,-300),(120,-280),(200,-330)],'splay',-30),lf=([(20,-110),(90,-120),(70,-48)],0),rf=([(-24,-110),(10,-130),(-60,-48)],0))
PRO=P_(S=[(-30,-490),(10,-330),(0,-146)],hd=(-12,1.,1.),h=dict(lid=(.98,.98),mouth='smug',brow=(-10.,-8.),ear='arch'),la=([(-40,-440),(-110,-340),(-40,-280)],'fist',20),ra=([(-14,-436),(70,-340),(10,-280)],'fist',160),lf=([(24,-146),(40,-96),(50,-48)],0),rf=([(-20,-146),(-24,-96),(-30,-48)],0))
def strut(ph): p=march(ph,lean=-10.);g=sin(2*pi*ph);p['rot']=-10+5*sin(4*pi*(ph-.2));p['h']=dict(lid=(.98,.98),mouth='smug',brow=(-10.,-8.),ear='arch',ear2='low',eu=.2);return p
def fxb(t):
    if t<522: return slide(t)[0]
    if t<668: return 2400.
    if t<682: return 2400+290*lin(668,682,t)
    return 2690. if t<700 else 2690+(t-700)*5.28
def fyb(t):
    if t<522: return slide(t)[1]
    if 668<=t<682: u=lin(668,682,t);return CY-72*(1-u)-190*4*u*(1-u)
    return CY
LX,LY=CX+300*S_,CY-10
SLP=[(500,2279,616),(507,2330,640),(513,2372,720),(518,2392,790),(522,2400,828)]
def slide(t):
    X=[p[0] for p in SLP];return float(np.interp(t,X,[p[1] for p in SLP])),float(np.interp(t,X,[p[2] for p in SLP]))
FHb=Fluff([(500,RUTSCH),(522,LAND_,3,'fall'),(528,dict(LAND_,h={**LAND_['h'],'lid':(-.6,-.6),'px':-20.,'py':-20.}),10,'pop'),(544,HUG0,8,'snap'),(566,HUG,10,'soft'),(612,SEITE,9,'pop'),(630,LANG,12,'pop'),(646,SEITE,14,'soft'),(662,DUCK,6,'soft'),(668,JUMP,4,'snap'),(682,LANDS,4,'fall'),(690,PRO,10,'pop'),(700,lambda t:strut(t/25.),10,'soft')],x=lambda t:fxb(t)/SF,y=lambda t:fyb(t)/SF)
def dr(c,F,t,x,y,a=0.,s=SF,**k):
    z=ZOOM[0];ZOOM[0]=z*s;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);p={**F.pose(t),**k};full(c,p);c.restore();ZOOM[0]=z
TIPT=Track([(300,(1980.,470.)),(318,(2060.,330.),10,'soft'),(328,(2262.,600.),5,'fall'),(336,(2120.,360.),9,'soft'),(350,(2040.,520.),4,'soft'),(354,(2560.,510.),8,'lin'),(364,(2570.,560.),4,'soft'),(371,(2030.,575.),9,'lin'),(382,(2180.,300.),8,'soft'),(392,(2300.,452.),10,'soft'),(424,(2150.,300.),12,'soft'),(450,(1900.,520.),20,'soft')])
CH_=Cam2=None
class Cm:
    def __init__(s,K): s.T=Track([(k[0],tuple(map(float,k[1])))+tuple(k[2:]) for k in K])
    def at(s,t): return s.T.at(t)
def camh(t):
    if t<172: x,y,_=onhill(way(max(0,t-2)),0);u=sm(70,150,t);return (2.15,x+10+60*sm(120,150,t),min(772.,y-72-10*u))
    if t<216: a=camh(171);u=sm(179,187,t);return tuple(p+(q-p)*u for p,q in zip(a,(1.+.03*sm(187,216,t),1990.,540.)))
    if t<304: x,y,_=onhill(way(t-3),0);return (1.95,x+80,y-60)
    if t<404: return (1.84-.04*sm(330,380,t),2230.,520.-8*sm(326,334,t))
    if t<470: return (1.80+.50*sm(404,418,t),2230+55*sm(404,418,t),512+62*sm(404,418,t))
    if t<500: return (2.3-.1*sm(470,480,t),2285,574)
    if t<524: return (2.1,2300+90*lin(500,520,t),590+140*lin(500,520,t))
    if t<664: return (2.05+.30*sm(524,560,t)-.29*sm(612,636,t),2420+80*sm(612,636,t),740)
    return (2.06-.92*sm(668,690,t),2500+20*sm(668,690,t)+60*lin(690,800,t),740-70*sm(664,671,t)-80*sm(670,690,t))
NH=800
def hug(c,t,pd=0.):
    """her arm round him, like somebody with a hot water bottle. pd: her paw lower (+) or higher (-)"""
    u=EASE['pop'](lin(536,550,t));b_=2.*sin(2*pi*t/62.);sq=0. if t<676 else EASE['pop'](lin(676,688,t));I=Pen(c,5.,8);L=lambda p,r:(p[0]+(r[0]-p[0])*u,p[1]+(r[1]-p[1])*u)
    P=[(2135,CY-44),(2222,CY-20),L((2300,CY-26),(2400,CY-28)),L((2340,CY-32),(2520,CY-30)),L((2352,CY-34),(2588-16*sq,CY-60)),L((2362,CY-36),(2560-14*sq,CY-86+b_+pd*.6)),L((2372,CY-38),(2500-12*sq,CY-92+b_+pd))]
    q0=P[0];I.fill([(q0[0]+46*cos(k),q0[1]+46*sin(k)) for k in np.linspace(0,2*pi,14,endpoint=False)],KA.CA);I.line([(q0[0]+46*cos(k),q0[1]+46*sin(k)) for k in np.linspace(pi*.62,pi*1.42,9)],4.6,(.2,.9));limb(I,P,(94,90,86,84,80,74,68),KA.CA,(KA.CS,-1));p,x=P[-2],P[-1];a=math.atan2(x[1]-p[1],x[0]-p[0]) if u>.35 else 0.;x,y=x
    Z=lambda L_:place(L_,x,y,a,.92);z=Z([(-10,-38),(30,-46),(74,-34),(90,2),(72,36),(26,44),(-10,36)]);dn=-1 if abs(a)>1.6 else 1
    I.fill(z,KA.WH);I.clip(z,lambda:I.fill(Z([(-30,60*dn,0),(110,60*dn,0),(110,18*dn),(30,22*dn),(-30,14*dn)]),KA.WS));I.line(z,5.);[I.line(Z([(88,k),(64,k*.9)]),4.,(.9,.2)) for k in(-14,14)]
    z=Z([(-34,-41,0),(8,-42,0),(-2,-20,0),(12,-4,0),(-2,14,0),(8,41,0),(-34,40,0)]);I.fill(z,KA.CA);I.line(z[1:6],4.,(.4,.4))
def wool(c,x,y,r=0.,R_=40.):
    I=Pen(c,4.,4);E=[(x+R_*cos(k),y+R_*sin(k)) for k in np.linspace(0,2*pi,16,endpoint=False)];I.fill(E,'#C0563F');I.clip(E,lambda:(I.fill([(x-R_*1.2,y+R_*.3),(x,y+R_*.62),(x+R_*1.2,y+R_*.2),(x+R_*1.2,y+R_*1.3,0),(x-R_*1.2,y+R_*1.3,0)],'#8F3A2E'),[I.line(place([(-R_*1.1,k*R_),(0,k*R_-R_*.3),(R_*1.1,k*R_+R_*.1)],x,y,r+j*1.0),2.6,(.6,.6),'#6E2A22') for j in(0,1) for k in(-.6,-.2,.2,.6)]));I.line(E,closed=True)
def s_h(t):
    cam=camh(t);sk=(0,0);pur=0.
    if 470<=t<506: pur=sm(470,478,t);sk=(3.*pur*(1 if t%2 else -1),2.*pur*(1 if (t//2)%2 else -1))
    if 522<=t<525: sk=(0,(10,-6,3)[t-522])
    e=.95;pw=.2;py=0.;ear=0.
    if 404<=t<470: o=EASE['pop'](lin(406,414,t));cl=sm(446,470,t);e=.95-(.77*o)*(1-cl);pw=.12+.75*sm(440,456,t);py=-34*(1-cl);ear=.5*o*(1-sm(436,450,t))
    if t>=726: o=sm(728,736,t)*(1-sm(764,776,t));e=.95-.42*o;pw=.16;px=30.*o;q0=px
    if 188<=t<216: ear=.5*(1 if (t//4)%5==1 else 0)
    if 330<=t<400: ear=.45*abs(sin(t*.5))*((t//11)%2)
    q=dict(lid=e,pw=pw,py=py,px=-(30.*sm(728,736,t)*(1-sm(764,776,t))) if t>=726 else 0.,ear=ear,mouth='shut',wh=.5*sin(t*.1) if not pur else sin(t*2.6))
    dx=0. if not pur else 2.5*sin(t*2.9)*pur
    sun=0.
    def f(c):
        catshadow(c)
        if t<500:
            x,y,a=fpos(t);behind=316<=t<424 and False
            if t<150 and way(t)<1560: sh(c,x,CY+4,46,.4)
            if t>=304: tip=TIPT.at(t);cat(c,t,q,dx=dx,tail=-9.) if 0 else cat(c,t,q,dx=dx)
            else: cat(c,t,q,dx=dx)
            jx=6*pur*sin(t*3.3);jy=-abs(7*sin(t*1.9))*pur
            if 352<=t<384: tailto(c,TIPT.at(t),w=.8)
            dr(c,FHa,t,x+jx,y+jy,a*.72 if t<170 else a*(.7 if t<216 else .5) if t<318 else 0.)
            if 304<=t<352: tailto(c,TIPT.at(t),w=.8)
            if 384<=t<420: tailhat(c,t)
            if t<150:
                for k in range(int(t//10.5)+1):
                    q_=k*10.5+3;X_,Y_,_=onhill(way(q_)+34,q_);way(q_)<1540 and dust(c,X_-20,Y_+2,t-q_,15,-1.2,k,8.)
        else:
            cat(c,t,{**q,'noarm':t>=536});x,y=fxb(t),fyb(t)
            out=t>=668;v=sm(644,666,t);wx=2808-(2808-2446)*v;wy=CY-34-60*sin(pi*v)-52*v
            if t>=524: wool(c,wx,wy,-(2808-wx)/40.,38.+8*v)
            if t>=522 and not out: sh(c,2400,CY+4,90,.35)
            if out: sh(c,x,CY+6,50-(20*sin(pi*lin(668,682,t))),.35)
            K={}
            if 634<=t<668:                                        # his hand and the wool are one thing
                g_=sm(634,642,t);p_=FHb.pose(t)['ra'];hx,hy=(wx-40-x)/SF-30,(wy-y)/SF+10;hx,hy=p_[2][0]+(hx-p_[2][0])*g_,p_[2][1]+(hy-p_[2][1])*g_;K['ra']=(p_[0],((p_[0][0]+hx)/2,min(p_[0][1],hy)-60),(hx,hy))+tuple(p_[3:])
            if not out: dr(c,FHb,t,x,y,.5*sin(pi*lin(500,522,t)) if t<522 else 0.,**K)
            if t>=536: hug(c,t)
            if out: dr(c,FHb,t,x,y,0.)
            if out:
                for k_ in(0,1): dust(c,2690+(-24,24)[k_],CY,t-682,17,(-2,2)[k_],k_)
    o=look2(cam,f,sk)
    if 566<=t<612:                                                # and the sun goes on
        u=lin(570,608,t);o=o.astype(np.float32);x0=-900+3300*u;M=np.zeros((H,W),np.uint8);cv2.fillPoly(M,[np.int32([(x0,0),(x0+420,0),(x0+60,1080),(x0-360,1080)])],255);M=cv2.blur(M,(75,3))[...,None].astype(np.float32)/255.;o=np.clip(o*(1-.10*sin(pi*u))*(1+M*np.array([.02,.16,.24],np.float32)),0,255).astype(np.uint8)
    if t>=566: w_=sm(566,612,t);o=np.clip(o.astype(np.float32)*(1-np.array([.24,.13,.04],np.float32)*w_),0,255).astype(np.uint8)
    return o
def ready_h(): FHa.run(0,502);FHb.run(500,NH+2)
def hpics(L,w=800,cols=3):
    ready_h();R_=[]
    for d in L: a=cv2.resize(s_h(d),(w,w*9//16),interpolation=3);cv2.putText(a,str(d),(8,24),0,.7,(0,0,0),3);cv2.putText(a,str(d),(8,24),0,.7,(255,255,255),1);R_.append(a)
    while len(R_)%cols: R_.append(R_[0]*0)
    cv2.imwrite('/tmp/hill.jpg',np.vstack([np.hstack(R_[i:i+cols]) for i in range(0,len(R_),cols)]),[1,88])
if __name__=='__main__':
    if sys.argv[1]=='render':
        a,b=int(sys.argv[2]),int(sys.argv[3]);ready_h();o=f'{T_}h_{a}.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for t in range(a,b): p.stdin.write(np.ascontiguousarray(s_h(t)).tobytes())
        p.stdin.close();p.wait();print(o)
    else: hpics([int(x) for x in sys.argv[1:]])
