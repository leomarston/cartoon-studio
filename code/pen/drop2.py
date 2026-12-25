"""drop2.py: before the race. Twenty-four a second, with act.py: eyes first, ears last, nobody stands dead.
a nothing happens / b something walks above them / d three shadows / g one biscuit, three of them
python3 drop2.py a 0 20 40 -> /tmp/d2_a.jpg     python3 drop2.py render abdg"""
from chase import *
import chase as CH, body as BO, crumb as CR, pose as PO
from pose import sack
from night import crf
import os
BO.PL[0]=False;CR.TPE[0]=False;D_='#85746A'
bgs={}
def bg(k):
    if k not in bgs: bgs[k]=cv2.imread(T_+('under_full.png' if k=='w' else f'dbg_{k}.png'))
    return bgs[k]
D0=dict(w=1.,belly=1.,bot=1.,neck=1.,prof=None,hd=(0.,1.,1.),noff=(0,0))
def cv(p):
    """my poses (a line of action, a fatness) as act.py wants them"""
    q={**D0,**p};r,sx,sy=q['hd'][:3];x,y=q['S'][0][:2];A=lambda a:(*[tuple(map(float,z[:2])) for z in (a[0] if len(a[0])==3 else [a[0][0],a[0][len(a[0])//2],a[0][-1]])],a[1],float(a[2]))
    L=lambda a:(*[tuple(map(float,z[:2])) for z in a[0]],float(a[1]));hid=((x,y+40),(x-30,y+120),(x-20,y+200))
    return dict(b=sack(q['S'],q['w'],q['belly'],q['bot'],q['neck'],q['prof']),neck=(x+q['noff'][0],y+q['noff'][1]),rot=float(r),sq=(sx,sy),h={k:v for k,v in q['h'].items() if k!='plaster'},la=A(q['la']) if q.get('la') else (*hid,'fist',90.),ra=A(q['ra']),lf=L(q['lf']),rf=L(q['rf']))
def lag(f,n,m=5):
    """what follows comes later, and softly"""
    return lambda t:sum(f(t-n-i) for i in range(m))/m
class Spring:
    def __init__(s,f,k=.30,d=.30,n=400):
        x=f(-20);v=0.;s.X=[]
        for t in range(-20,n): v+=k*(f(t)-x)-d*v;x+=v;s.X.append(x)
    def __call__(s,t): return s.X[max(0,min(len(s.X)-1,int(t)+20))]
W_O=dict(lid=(-1.2,-1.2),brow=(-24.,-20.),pr=5.2)
# ================================================================== a: nothing happens (0-88)
SEAT=dict(lf=([(20,-118),(116,-128),(150,-34)],0),rf=([(-14,-112),(86,-114),(108,-4)],0),la=([(-50,-330),(-130,-240),(-150,-140)],'splay',100))
BORED=dict(**SEAT,S=[(8,-392),(-86,-280),(-24,-120)],w=1.06,belly=1.16,hd=(17,1.,.98),h=dict(lid=(.16,.10),brow=(3.,3.),mouth='flat',ear='low',px=8.,py=16.),ra=([(-22,-330),(-26,-196),(94,-330)],'fist',-72))
SINK=dict(BORED,S=[(12,-372),(-92,-268),(-24,-120)],hd=(23,1.02,.95),h=dict(BORED['h'],lid=(.62,.58)),ra=([(-18,-312),(-24,-182),(96,-306)],'fist',-72))
OW=dict(BORED,S=[(16,-366),(-94,-266),(-24,-120)],hd=(26,1.05,.84),h=dict(BORED['h'],lid=(.98,.98),brow=(8.,8.)),ra=([(-18,-306),(-24,-180),(98,-300)],'fist',-72))
HUH=dict(BORED,hd=(12,1.,1.),h=dict(BORED['h'],lid=(-.45,-.4),py=-22.,px=12.,brow=(-12.,-8.),ear='arch'))
LUP=dict(**SEAT,S=[(-12,-448),(-72,-300),(-24,-120)],w=1.,belly=1.08,hd=(-22,1.,1.04),h=dict(lid=(-.75,-.7),brow=(-14.,-10.),mouth='ajar',ear='up',px=16.,py=-20.),ra=([(-40,-380),(-26,-240),(120,-262)],'splay',-50))
Fa=Fluff([(0,cv(BORED)),(8,cv(SINK),26,'soft'),(47,cv(OW),3,'fall'),(51,cv(HUH),10,'pop'),(64,cv(LUP),15,'pop')],x=lambda t:690.,y=lambda t:1010.)
def swing_(ph,amp=1.):
    def f(t): a,b=[amp*sin(t*2*pi/22.+ph+o) for o in(0,pi)];return dict(legs=(((-36,-14),(-20+10*a,14),(-26+34*a,58-9*abs(a))),((38,-14),(58+10*b,14),(56+34*b,58-9*abs(b)))),ft=(16*a,16*b))
    return f
def Ma0(t): return dict(h=.96+.02*sin(t*.14),wb=1.04,btn=(-26.,2.,2.*sin(t*.14)),l=.8,r=.8,ear=-.15,la=((-70,-60),(-104,-20),(-84,18),70.),ra=((70,-64),(108,-24),(96,18),110.),**swing_(0.)(t))
MaH=lambda t:dict(Ma0(t),h=.80,wt=1.12,wb=1.12,l=0.,r=0.,ear=-.8,btn=(-26.,12.,0.),**swing_(0.,.35)(t))
MaU=lambda t:dict(h=1.06,wb=.98,wt=.92,btn=(-24.,-22.,8.),l=1.15,r=1.15,ear=.7,sp=1.25,la=((-70,-70),(-108,-40),(-92,8),80.),ra=((70,-74),(112,-44),(100,8),100.),**swing_(0.,.12)(t))
Ma=Mote([(0,Ma0),(31,lambda t:{**Ma0(t),**dict(h=.80,wt=1.12,wb=1.12,l=0.,r=0.,ear=-.8,btn=(-26.,12.,0.))},3,'fall'),(36,MaU,13,'pop')],x=lambda t:1130.,y=lambda t:868.)
def crumbfall(c,t,x,y1,k,t0,seed):
    """a crumb from above; where it lands it jumps"""
    if t0<=t<t0+6: q=(t-t0+1)/6.;yy=90+(y1-90)*q*q;I=Pen(c,4.,2);crb(I,x,yy,9);t>t0+1 and I.line([(x,yy-60*q),(x,yy-22)],2.6,(.0,.6),BR,a=.6)
    elif t0+6<=t<t0+26:                                          # it breaks, and the pieces go on down
        q=t-t0-6;R=random.Random(seed);I=Pen(c,3.,3)
        for i in range(3): a=(-2.5,-1.5,-.7)[i]+R.uniform(-.2,.2);v=R.uniform(7,11);yy=y1+v*sin(a)*q+.75*q*q;yy<930 and crb(I,x+v*cos(a)*q,yy,R.uniform(3.5,5.5))
def s_a(t):
    d=t-t%2 if not(45<=t<56 or 62<=t<82 or 29<=t<40) else t
    lid=kv([(0,.35),(20,.95),(34,1.15),(66,1.15),(67,1.15),(70,-1.05)],t);k=dict(lid=lid+(.0 if t<66 else -.12*sin((t-70)*.5)*math.exp(-(max(0,t-70))/6.)),px=kv([(0,4),(70,4),(76,2)],t),py=kv([(0,14),(68,14),(74,-28)],t),drop=lin(0,44,t)*.95+.05 if t<62 else 0.,hy=(5*math.exp(-(t-62)/4.)*cos((t-62)*1.1) if t>=62 else 0.)+1.6*sin(t*.12),dx=0.)
    def f(c):
        remote(c);cc(c,k);Ma.draw(c,d);Fa.draw(c,d)
        crumbfall(c,t,1128,650,0,25,3);crumbfall(c,t,712,214,1,41,5);crumbfall(c,t,1558,742,2,56,7)
    return look(bg('w'),(1.+.035*sm(0,88,t),960+18*sm(0,88,t),540),f)
# ================================================================== b: it walks above them (0-84)
HOPS=[(0,330),(10,470),(16,560),(27,800),(33,900),(43,1200),(50,1440),(62,1180),(68,860),(74,700),(84,860),(89,960)]
def bx(t):
    x=250.
    for (a,p) in HOPS:
        if t>=a: x=x+(p-x)*EASE['out'](min(1.,(t-a)/5.))
    return x
def bs(t):
    """how deep it hangs: every step, and then the last sitting down"""
    s=.92
    for a,p in HOPS:
        if t>=a: s=.92+.34*math.exp(-(t-a)/3.2)*cos((t-a)*.95)
    if t>=95: s=.95+.25*sm(95,99,t)+.06*sin((t-95)*2.1)
    if t>=104: s=1.2+.42*EASE['pop'](min(1.,(t-104)/10.))+.05*sin((t-104)*2.6)
    return s
lbx=Spring(lambda t:bx(t-2),.20,.42,140);ebx=Spring(lambda t:bx(t-6),.16,.26,140)
def bulge(c,x,s,rip=0.):
    I=Pen(c,4.,7);yb=lambda X:452+10*((X-960)/960.)**2;h=70*s;w=190
    P=[(x-w*1.5,yb(x-w*1.5)-4,0),(x-w,yb(x)+h*.18),(x-w*.5,yb(x)+h*.80),(x,yb(x)+h*1.05),(x+w*.5,yb(x)+h*.80),(x+w,yb(x)+h*.18),(x+w*1.5,yb(x+w*1.5)-4,0),(x+w,yb(x)-90),(x+w*.4,yb(x)-150-40*s),(x-w*.4,yb(x)-150-40*s),(x-w,yb(x)-90)]
    I.fill(P,'#6B4A5A');I.clip(P,lambda:(I.fill([(x-w*.9,yb(x)-70),(x-w*.2,yb(x)-120-30*s),(x+w*.3,yb(x)-90),(x-w*.1,yb(x)-40),(x-w*.6,yb(x)-20)],'#81606F'),I.fill([(x-w*1.6,yb(x)+h*.1),(x,yb(x)+h*.55),(x+w*1.6,yb(x)+h*.1),(x+w*1.6,yb(x)+h*2,0),(x-w*1.6,yb(x)+h*2,0)],'#4E3441')));I.line(P[:7],4.2,(.3,.3))
    for a,b in((-.9,-130),(-.45,-190),(.35,-196),(.86,-128)): I.line([(x+a*w*1.1,yb(x)+b),(x+a*w*.75,yb(x)-54),(x+a*w*.45,yb(x)+h*.4)],2.6,(.1,.4),'#2A1722',a=.8)
    for i in range(-3,4): I.line([(x+i*56,yb(x)+h*(.78-abs(i)*.2)-22),(x+i*56+12,yb(x)+h*(.78-abs(i)*.2)-12)],3.6,(.8,.8),'#8E8A92')
    if rip>0: r=.5+.5*rip;q=[(x-64*r,yb(x)+h*.42,0),(x-26*r,yb(x)+h*.30),(x+10,yb(x)+h*.34),(x+58*r,yb(x)+h*.26,0),(x+30*r,yb(x)+h*.98+20*r),(x-6,yb(x)+h*.92,0),(x-34*r,yb(x)+h*1.04+26*r)];I.fill(q,'#1C1118');I.line(q,3.6,closed=True)
NB=126
def s_b(t):
    x,l,e=bx(t),lbx(t),ebx(t);n=lambda v,m,r:max(-1.,min(1.,(v-m)/r));pp=sm(110,113,t);jit=5*sin(t*2.4) if 95<=t<104 or 106<=t<116 else 0.;br=sin(t*.13)
    bl=1. if t in(38,39,40) else 0.;q=dict(lid=(-.80-.4*pp,)*2 if not bl else (.98,.98),pr=6.4-1.6*pp,px=32*n(x,640,420),py=-27.,brow=(-14-12*pp,)*2,mouth='o' if t>=111 else 'flat',ear='up',rot=12*n(l,640,640)+.8*br,pop=1.+.12*pp,s=1.)
    def f(c):
        bulge(c,x+jit,bs(t),sm(114,118,t));I=Pen(c,4.,2)
        for k,q_ in enumerate((97,101,107,110)): 
            if q_<=t<q_+14: crb(I,960+(-34,30,6,-16)[k],520+5.*(t-q_)**1.62,7)
        c.save();c.translate(1610,1230+4*sin(t*.11));c.scale(1.12,1.12);c.rotate(3.2*n(e,1560,900));crf(c,dict(lid=-.95-.2*pp,px=34*n(x,1560,620),py=-30.),0,0,1.);c.restore()
        c.save();c.translate(1120,1130);c.scale(1.5,1.5);w=n(l,1130,640);small(c,dict(h=1.02+.10*pp+.012*br,bend=16*w,btn=(6+34*w,-20.,9*w),l=1.+.4*pp,r=1.+.4*pp,ear=.8,sp=1.2+1.0*pp,sw=-.35*(n(e,1130,640)-w)*2.2,seed=5,la=((-70,-90),(-118,-60),(-108,0),80.),ra=((70,-90),(118,-60),(108,0),100.)));c.restore()
        c.save();c.translate(560+10*n(l,640,900),1060-3*br);c.scale(1.18,1.18);J=Pen(c,4.1,2);b=[(-70,-20,0),(-120,40),(-150,130),(-160,300,0),(170,300,0),(160,140),(130,50),(74,-18,0)];J.fill(b,G);J.clip(b,lambda:(J.fill([(-50,-20,0),(-70,80),(-64,300,0),(90,300,0),(96,90),(60,-20,0)],GL),J.fill([(110,-20,0),(110,300,0),(220,300,0),(220,-20,0)],GS)));J.line(b[:4]);J.line(b[4:]);CH.front(c,q,0,0) if hasattr(CH,'front') else __import__('turn').front(c,q,0,0);c.restore()
        if t>=116: u=t-116;y=560+3.2*u*u+14*u;bis3(c,972+3*u,y,.3+.10*u,1.,1.,0.,1.15+.10*u);I.line([(930,520),(924+u,y-120)],5,(.1,.6),'#F6EAD0');I.line([(1016,520),(1026+u,y-130)],5,(.1,.6),'#F6EAD0')
    return look(bg('u'),(1.02+.05*sm(0,110,t),960,540-14*sm(0,110,t)),f,(0,0))
# ================================================================== d: three shadows (0-46)
def s_d(t):
    e=lambda a:EASE['pop'](min(1.,max(0.,(t-a)/13.)));u=(e(3),e(11),e(20));w=(8+2.5*sin(t*.23),6+3*sin(t*.31+1),-10+2*sin(t*.2+2));r=.33+.10*math.exp(-t/5.)*cos(t*.9)
    def f(c):
        I=Pen(c,4.2,1);I.fill(place([(-190,-130,0),(190,-130,0),(190,130,0),(-190,130,0)],974,572,r),'#8D6248',a=.55);bis3(c,960,548,r,1.,1.,0.,1.9);S_='#5E3F36';R=lambda P,x,y,an,s=1.:place(P,x,y,math.radians(an),s)
        I.fill(R([(-400,-150,0),(60,-120),(200,-150),(210,-360),(260+10*sin(t*.3),-470,0),(300,-330),(280,-150),(420,-60),(520,20),(430,110),(300,170),(380,260),(330+12*sin(t*.3),430,0),(210,330),(120,190),(-400,210,0)],-560+u[0]*560,470,w[0]),S_,a=.52)
        sw=26*sin(t*.33);b=[(0,-190,0),(36,-120),(74,-150,0),(84,-104),(136,-110,0),(130,-60),(178,-30,0),(150,10),(176,500,0),(-176,500,0),(-150,10),(-180,-34,0),(-130,-60),(-134,-114,0),(-84,-104),(-70,-154,0),(-40,-122),(-60+sw*.4,-240),(-30+sw,-320,0)];I.fill(R(b,1080,1470-u[1]*500,w[1],1.25),S_,a=.52)
        k=[(700,-260,0),(120,-230),(-60,-190),(-170,-120,0),(-150,-80,0),(-190,-60,0),(-150,-30,0),(-196,0,0),(-150,30,0),(-190,64,0),(-150,90,0),(-170,140,0),(-40,220),(140,250),(700,280,0)];I.fill(R(k,2160-u[2]*560,420,w[2],1.1),S_,a=.52)
        if t>=34: v=min(1.,(t-34)/8.);crb(I,1210+60*EASE['out'](v),640+22*v-30*sin(pi*v),11)
    return look(bg('t'),(1.02+.06*sm(0,46,t),960,540),f)
# ================================================================== g: one biscuit, three of them
GX,GYF,GMX,GMY=490.,905.,1262.,826.;BIX=990.
SQ=dict(lid=(.98,.98),brow=(14.,10.),mouth='grit',ear='low');OH=dict(W_O,mouth='wob',ear='low',px=20.,py=6.)
def BA(sq=(1.12,.88),**h): p=dict(BAUCH);p['sq']=sq;p['h']=dict(BAUCH['h'],**h);return p
BFLOP=dict(BA(),lf=((0,-90),(-110,-40),(-230,-52),92.),rf=((-10,-70),(-130,-30),(-262,-48),92.))
BSQ=dict(BA((1.24,.56),brow=(6.,6.),mouth='wob'),lf=((0,-90),(-90,-170),(-140,-250),-70.),rf=((-10,-70),(-120,-150),(-190,-210),-80.))
BDN=dict(BA((1.16,.74),brow=(8.,8.),mouth='wob'),lf=BFLOP['lf'],rf=BFLOP['rf'])
BEY=dict(BDN,h=dict(BDN['h'],lid=(-.4,-.7),px=10.,py=-26.,brow=(-10.,-14.),mouth='flat'))
def tugp(k,face):
    A=dict(S=[(-170,-286),(-120,-190),(0,-96)],w=.98,hd=(-36,1.,1.05),h=face,la=([(-150,-262),(-20,-262),(120,-250)],'fist',4),ra=([(-140,-244),(-10,-226),(124,-226)],'fist',4),lf=([(20,-104),(110,-96),(158,-30)],-12),rf=([(0,-100),(86,-60),(112,-8)],-8))
    B=dict(S=[(70,-300),(-50,-300),(-160,-330)],w=.74,belly=.8,hd=(16,1.12,.92),h=face,la=([(60,-290),(150,-282),(236,-262)],'fist',6),ra=([(50,-270),(140,-250),(240,-238)],'fist',6),lf=([(-160,-336),(-240,-370),(-330,-360)],160),rf=([(-160,-320),(-250,-322),(-340,-300)],150))
    A['belly']=1.;return cv(mix(A,B,(1-k)/2.))
# who pulls: k, where his fists are, where the biscuit is, how the big one tips
KT=Track([(0,(-.5,870.,560.,1290.,0.)),(100,(-.5,870.,560.,1290.,0.)),(103,(1.,700.,652.,1346.,8.),11,'pop'),(121,(-1.,990.,476.,1520.,-18.),11,'pop'),(143,(1.04,660.,662.,1386.,14.),11,'pop')])
def tug(t):
    k,fx,fy,x1,rt=KT.at(t);u=sm(150,172,t);tr=5.5*u*sin(t*2.9) if t>=150 else 2.*sin(t*2.3)
    x=fx-122*(1+k)/2.-238*(1-k)/2.;y=min(912,fy+236+14*(1-k)/2.);x-=16*u;dy=-215-35*(1-k);y1=850-40+dy+14-sin(math.radians(rt*.5))*500+tr;return dict(k=k,x=x,y=y,x1=x1+10*u,y1=y1,rot=rt*.5,ddx=x1+10*u+44-1554,dy=dy,tr=tr)
def rope(c,x0,y0,x1,y1,face,bend=0.,sw=0.):
    L=math.hypot(x1-x0,y1-y0);a=math.degrees(math.atan2(y1-y0,x1-x0));lb=max(150.,L*.62);mx,my=x0+(x1-x0)*.52,y0+(y1-y0)*.52+bend;sy=lb/178.;sx=min(1.,(1./sy)**.55);ex,ey=(x1-x0)/L,(y1-y0)/L;nx,ny=-ey,ex;A=(mx+ex*lb*.44,my+ey*lb*.44);B=(mx-ex*lb*.44,my-ey*lb*.44)
    PO.small(c,dict(b=(mx,my,a+90,sx,sy),g=(10,-2),gs=1.,upright=(1.15,.92),l=face,r=face,ear=1.,edrag=-60.+sw,la=([(A[0]+nx*22,A[1]+ny*22),((A[0]+x1)/2+nx*16,(A[1]+y1)/2+ny*16),(x1-ex*6+nx*20,y1-ey*6+ny*20)],a),ra=([(A[0]-nx*22,A[1]-ny*22),((A[0]+x1)/2-nx*16,(A[1]+y1)/2-ny*16),(x1-ex*6-nx*20,y1-ey*6-ny*20)],a),lf=([(B[0]+nx*18,B[1]+ny*18),((B[0]+x0)/2+nx*12,(B[1]+y0)/2+ny*12),(x0+ex*14+nx*10,y0+ey*14+ny*10)],a+90),rf=([(B[0]-nx*18,B[1]-ny*18),((B[0]+x0)/2-nx*12,(B[1]+y0)/2-ny*12),(x0+ex*14-nx*10,y0+ey*14-ny*10)],a+90)))
Fg=Fluff([(-10,LAUER),(12,HOLT,11,'soft'),(26,FLUG,5,'lin'),(33,BA(),3,'fall'),(37,BFLOP,8,'pop'),(48,BSQ,3,'fall'),(51,BDN,9,'pop'),(86,BEY,5,'soft'),(97,lambda t:tugp(tug(t)['k'],SQ if tug(t)['k']>-.1 else OH),6,'soft')],x=lambda t:GX if t<97 else GX+(tug(t)['x']-GX)*sm(97,103,t),y=lambda t:GYF-(24*sin(pi*(t-26)/7.) if 26<t<33 else 0.) if t<97 else GYF+(tug(t)['y']-GYF)*sm(97,103,t),late=.35)
HX,HY=0.,0.                                                       # the top of his head when he lies there (set in ready_g)
def dance(t):
    """she has it, and she wants everybody to know"""
    p=(t-56)/9.;b=abs(sin(pi*p));s_=1 if int(p)%2 else -1;q=1-.20*(1-b)**3
    return dict(h=1.04*q,wb=.98/q**.5,wm=1.02/q**.5,wt=.92,bend=15*s_*b,up=30*b,btn=(-20.+10*s_,-10.,8.*s_),l=0.,r=0.,ear=.35,sp=1.15,la=((-66,-130),(-124,-196),(-84+8*s_,-276-6*b),-70.),ra=((66,-130),(124,-196),(84+8*s_,-276-6*b),-110.),bis=(4.+13*s_*b,-332.*q-6*b-30*b*0,.07*s_*b,'whole'),legs=(((-34,-14),(-44-12*b*(s_>0),18-16*b),(-40-18*b*(s_>0),62-34*b*(s_>0))),((34,-14),(46+12*b*(s_<0),18-16*b),(42+18*b*(s_<0),62-34*b*(s_<0)))),ft=(0.,0.))
JU=dict(h=1.22,wb=.78,wm=.86,wt=.92,sp=1.6,l=1.2,r=1.2,btn=(-26.,-6.,0.),ear=-.5,la=((-66,-140),(-104,-220),(-78,-300),-70.),ra=((66,-140),(104,-220),(78,-300),-110.),bis=(4.,-360.,-.05,'whole'),legs=(((-30,-14),(-66,16),(-34,56)),((30,-14),(60,10),(88,44))),ft=(30.,40.))
LA=dict(h=.72,wb=1.26,wm=1.22,wt=1.06,sp=1.1,l=0.,r=0.,btn=(-24.,10.,0.),ear=-.8,la=((-74,-110),(-130,-150),(-92,-216),-60.),ra=((74,-110),(130,-150),(92,-216),-120.),bis=(4.,-262.,.02,'whole'),legs=(((-40,-14),(-70,24),(-46,62)),((40,-14),(72,24),(50,62))))
FRZ=dict(dance(60.5),h=1.02,bend=0.,l=1.1,r=1.1,btn=(30.,-16.,4.),rim=-11.,sp=1.5,ear=.8,up=0.,bis=(4.,-332.,.0,'whole'),legs=(((-34,-14),(-44,18),(-40,62)),((34,-14),(46,18),(42,62))),la=((-66,-130),(-124,-196),(-84,-276),-70.),ra=((66,-130),(124,-196),(84,-276),-110.))
def HANG(t): a=sin(t*1.25);return dict(FRZ,h=1.16,wb=.86,wm=.90,wt=.84,bend=26.,sp=2.2,l=1.4,r=1.4,ear=1.,btn=(16.,-14.,4.),bis=None,la=((-50,-170),(-60,-240),(-30,-300),-80.),ra=((60,-170),(84,-240),(74,-300),-96.),legs=(((-30,-14),(-50+26*a,24),(-60+56*a,66)),((30,-14),(34-26*a,24),(24-56*a,66))),ft=(30*a,-30*a))
def gx(t):
    if t<24: return GMX+(0 if t<12 else 20*sm(12,22,t))
    if t<30: return GMX+20-(GMX+20-1050)*lin(24,29,t)
    return 1050+(HX-1050)*sm(30,46,t)
def gy(t):
    if t<29: return GMY
    if t<48: u=(t-29)/19.;return GMY+(HY-GMY)*u-330*4*u*(1-u)
    return HY+(16*math.exp(-(t-48)/2.5) if t<62 else 0.)
Mg=Mote([(-10,MD),(12,MBack,11,'soft'),(23,MDash,3,'lin'),(28,JU,4,'lin'),(47,LA,2,'lin'),(50,dance,7,'pop'),(75,FRZ,4,'snap'),(82,HANG,3,'lin')],x=gx,y=gy)
CT=Track([(0,(0.,0.,40.,0.,-.4,-14.,14.)),(40,(.05,0.,10.,-20.,-.6,-14.,-10.),10,'soft'),(54,(.22,3.,-190.,-160.,-.2,-18.,-12.),12,'soft'),(64,(1.02,10.,-420.,-300.,-.9,-16.,-6.),11,'pop'),(77,(1.14,12.,-392.,-310.,-1.,-16.,-6.),4,'soft'),(80,(0.,4.,-640.,-505.,.3,-16.,0.),2,'lin'),(84,(0.,7.,-622.,-566.,-1.,-10.,16.),10,'soft')])
def bigc(c,j,rot,dx,dy,lid,px,py,part=None,**k):
    c.save();c.translate(60+dx,-40+dy);c.translate(2020,860);c.rotate(rot);c.translate(-2020,-860);cc(c,dict(drop=0.,shadow=dy>-120,j=max(0.,j),lid=lid,px=px,py=py,part=part,**k));c.restore()
def cloud(c,x,y,R0,seed=1):
    I=Pen(c,4.4,seed);R=np.random.RandomState(seed);n=15;P=[]
    for i in range(n): a=2*pi*i/n+R.uniform(-.08,.08);r=R0*(1+.09*R.randn());P.append((x+r*1.25*cos(a),y+r*.92*sin(a)))
    E=[]
    for p,q in zip(P,P[1:]+P[:1]): m=((p[0]+q[0])/2,(p[1]+q[1])/2);v=(m[0]-x,m[1]-y);l=math.hypot(*v)+1e-6;E+=[(*p,0),(m[0]*.75+p[0]*.25+v[0]/l*R0*.20,m[1]*.75+p[1]*.25+v[1]/l*R0*.19),(m[0]*.75+q[0]*.25+v[0]/l*R0*.20,m[1]*.75+q[1]*.25+v[1]/l*R0*.19)]
    I.fill(E,'#EADFC8');I.clip(E,lambda:(I.fill([(x-R0*1.7,y+R0*.25),(x-R0*.4,y+R0*.62),(x+R0*.7,y+R0*.42),(x+R0*1.7,y-R0*.1),(x+R0*1.7,y+R0*1.5,0),(x-R0*1.7,y+R0*1.5,0)],'#CDB998')));I.line(E,closed=True)
    for i in range(6): a=R.uniform(0,2*pi);r=R0*R.uniform(.2,.75);u,v=x+r*1.2*cos(a),y+r*.8*sin(a);s_=R0*R.uniform(.16,.3);I.line([(u-s_,v+s_*.3),(u-s_*.6,v-s_*.6),(u+s_*.3,v-s_*.7),(u+s_*.9,v)],3.,(.2,.2),'#5E463A')
    return I
def star(I,x,y,r,rot=0.,c_='#FBF6E6',n=9,seed=3):
    R=np.random.RandomState(seed);P=[]
    for i in range(2*n): a=rot+pi*i/n;k=(r*R.uniform(.85,1.25) if i%2==0 else r*.46);P.append((x+k*1.2*cos(a),y+k*sin(a),0))
    I.fill(P,c_);I.line(P,4.,closed=True)
YA=dict(W_O,mouth='yell',jaw=24.,ear='up',px=-10.)
Q0,Q1,Q2,NG=176,180,246,284                                       # the blow, the cloud, the end of it
def tip(t):
    """she leaves. On tiptoe, and nobody notices"""
    p=(t-206)/13.;a=2*pi*p;s1,s2=sin(a),sin(a+pi);L=lambda hx,s:((hx,-14),(hx-14+18*s,14-16*max(0,s)),(hx+40*s,60-30*max(0,cos(math.asin(max(-1,min(1,s)))))*(1 if s>0 else 0)))
    b=abs(cos(a));return dict(h=1.06+.05*b,wb=.96,wt=.9,bend=22.,sp=1.05,up=8*b,btn=(34.,-12.,4.),rim=-11.,l=.9 if (t//17)%3 else .9,r=.9,ear=.2,la=((-66,-130),(-118,-190),(-70,-262),-60.),ra=((66,-130),(136,-196),(112,-268),-90.),bis=(26.,-318.-5*b,.04*sin(a),'whole'),legs=(L(-22,s1),L(26,s2)),ft=(30*max(0,s1),30*max(0,s2)),seed=5,sw=.15*sin(a*2))
KLAMM=dict(S=[(30,-466),(-36,-320),(0,-140)],w=1.,hd=(6,1.,1.),h=dict(lid=(.16,.10),px=26.,py=8.,mouth='flat',brow=(2.,2.),ear='low'),la=([(6,-430),(-110,-440),(-120,-560)],'fist',-80),ra=([(40,-420),(160,-330),(352,-262)],'fist',10),lf=([(20,-150),(76,-100),(96,-48)],0),rf=([(-24,-150),(-60,-100),(-96,-48)],0))
KFRZ=dict(KLAMM,S=[(44,-456),(-40,-320),(0,-140)],hd=(-4,1.,1.02),h=dict(W_O,mouth='grit',ear='up',px=26.,py=6.))
KL2=dict(KLAMM,S=[(26,-476),(-30,-324),(0,-140)],hd=(-6,1.,1.04),h=dict(W_O,px=30.,py=-2.,brow=(-24.,-22.),mouth='ajar',ear='up'),la=([(6,-430),(-100,-360),(-150,-260)],'splay',110))
Fk=Fluff([(230,cv(KFRZ)),(249,cv(KLAMM),12,'soft'),(262,cv(KL2),10,'pop')],x=lambda t:700.,y=lambda t:905.)
def s_g(t):
    BO.PL[0]=CR.TPE[0]=t>=Q1+20;sk=(0,0);cam=Cg.at(t);d=t-t%2 if t<10 or 54<=t<73 and 0 else t
    if 33<=t<37: sk=(0,(14,-9,5,-2)[t-33])
    if 48<=t<51: sk=(0,(9,-5,2)[t-48])
    if 80<=t<84: sk=((-14,9,-5,2)[t-80],(6,-4,2,0)[t-80])
    if Q0<=t<Q1+4: R=random.Random(t);sk=(R.uniform(-16,16),R.uniform(-12,12))
    elif Q1<=t<Q2-6: R=random.Random(t//2);sk=(R.uniform(-4,4),R.uniform(-4,4))
    def f(c):
        I=Pen(c,4.,t)
        if t<100:
            cs=CT.at(t);p=dict(Fg.pose(d));m=dict(Mg.pose(d));shake_=3.*sin(t*2.6) if 72<=t<80 else 0.
            if t<12: a=p['ra'];p['ra']=(a[0],a[1],(a[2][0]+tw(d)*.4,a[2][1]),a[3],a[4]+tw(d)*2.2)
            q=dict(chk=1. if t>=80 else .5*(t<30))
            if t<54 : bigc(c,cs[0],cs[1],cs[2],cs[3]+shake_,*cs[4:],**q)
            sh(c,GX+(10 if t<26 else 170),GYF,150 if t<26 else 270)
            if t<48: sh(c,gx(t),906,90*(1-.4*sin(pi*lin(29,48,t))))
            if t<27: bis3(c,BIX,893,.02,1.,.34,13.)
            if 33<=t<46: [dust(c,x,936,t-33,58,v,k,14.) for k,(x,v) in enumerate(((560,-9),(860,8),(1060,11),(420,-12)))]
            if 26<=t<40: dust(c,400,930,t-26,50,-8,5)
            if 48<=t<60: [dust(c,x,936,t-48,34,v,k+7) for k,(x,v) in enumerate(((520,-8),(1080,9)))]
            c.save();c.translate(*map(float,p['at']));full(c,p);c.restore()
            if 54<=t<80: bigc(c,cs[0],cs[1],cs[2],cs[3]+shake_,*cs[4:],part='low',**q)
            if t>=80: bis3(c,HX+22+(0 if t<84 else 16*sm(84,94,t)),HY-326+min(0.,cs[3]+505.)*(t>=82),.05,1.,1.)
            my=m['at'][1]+(0 if t<82 else min(0.,cs[3]+505.));c.save();c.translate(m['at'][0],my);small(c,m);c.restore()
            if t>=80 or 54<=t: bigc(c,cs[0],cs[1],cs[2],cs[3]+shake_,*cs[4:],part=None if t>=80 else 'up',**q)
            if 80<=t<84: r=(t-80)*26;[I.line([(HX+60+cos(a)*(170+r),HY-300+sin(a)*(130+r)),(HX+60+cos(a)*(270+r),HY-300+sin(a)*(220+r))],8-t%80,(.9,.1),'#FBF6E6') for a in(-2.6,-2.1,2.2,2.7)]
            if 80<=t<96: crumbs(c,HX+190,936,t-80,5,9.,6)
        elif t<Q0:
            g=tug(t);p=dict(Fg.pose(t));k=g['k'];w=p['ra'][2];w2=p['la'][2];x0,y0=p['at'][0]+(w[0]+w2[0])/2+14,p['at'][1]+(w[1]+w2[1])/2
            if t>=150: j=3.2*sm(150,172,t)*sin(t*3.1);p['neck']=(p['neck'][0]+j,p['neck'][1]-j*.6);p['rot']+=j*.5
            sh(c,p['at'][0]+(0 if k>0 else 20),916,170*(1 if k>0 else .8),.42 if k>-.5 else .26);x1,y1=g['x1'],g['y1'];sh(c,(x0+x1)/2,924,150,.25);fr_=k<-.05
            fr_ and (c.save(),c.translate(*map(float,p['at'])),full(c,p),c.restore())
            rope(c,x0,y0,x1-88,y1,(1.2 if t<143 else 0. if t<166 else 1.5),bend=8+18*(1-k)/2.+g['tr']*.8,sw=10*sin(t*.8))
            if not fr_: c.save();c.translate(*map(float,p['at']));full(c,p);c.restore()
            else: hand(I,'fist',p['at'][0]+w[0],p['at'][1]+w[1],p['ra'][4],G)
            bis3(c,x1,y1,.05,1.,1.);bigc(c,0.,g['rot'],g['ddx'],g['dy'],.35-1.3*(k>0),-14.,6.,chk=1.)
            if t>=152:
                for i,(u,v) in enumerate(((-.35,-150),(.1,-172),(.5,-150))): ph=((t+i*4)%12)/12.;xx=(x0+x1)/2+u*200*(1+.3*ph);yy=(y0+y1)/2+v-46*ph+90*ph*ph;D=[(xx,yy-12),(xx+7,yy+4),(xx,yy+11),(xx-7,yy+4)];I.fill(D,'#C5D8D6');I.line(D,2.8,closed=True)
            for q_ in(104,144): 
                if q_<=t<q_+14: [dust(c,p['at'][0]+a,930,t-q_-3,40,v,k_) for k_,(a,v) in enumerate(((60,8),(150,10)))]
        elif t<Q0+2:
            u=(t-Q0+1)/2.;PO.dry(c,[(560,640),(800,640),(1010,650)],250,[GS,G,G,GL],12,5+t);PO.dry(c,[(1560,600),(1300,620),(1040,650)],210,['#4B6B66','#64897E','#E3D9BE'],12,6+t);bigc(c,.55,4.,-330.-110*u,-170.,-1.2,-10.,4.);q=dict(FLUG);q['at']=(560+80*u,960.);c.save();c.translate(*q['at']);c.scale(.95,.95);full(c,norm_(q));c.restore();bis3(c,1050,420,.8+.4*u,.8,1.)
        elif t<Q1: star(I,1010,640,430,.1+.2*(t-Q0));star(I,1010,640,250,.4-.2*(t-Q0),'#F2CE6B',9,5)
        elif t<Q2:
            q=(t-Q1)//2;x=1000+110*sin((t-Q1)*.17)+34*sin((t-Q1)*.41);y=690+10*sin(t*1.1);R0=(150+80*EASE['pop'](lin(Q1,Q1+9,t)))*(1-.55*sm(Q2-8,Q2,t));w=((t-Q1)//5)%6;up_=sin(pi*(((t-Q1)%10)/10.));rr=np.random.RandomState(40+q)
            sh(c,x,934,R0*1.1,.4)
            if t<Q2-8:
                if w in(0,1): PO.him(c,dict(x=x-150,y=y+300-90*up_,S=[(-60,-420),(-20,-330),(60,-230)],w=.8,hd=(-22+18*up_,1.,1.,(0.,0.)),h=dict(YA,plaster=t>Q1+20,cap=not Q1+4<=t<Q1+48),la=([(-80,-400),(-190,-440),(-240,-520+40*up_)],'splay',-120)))
                if w in(2,3): bigc(c,.25+.6*up_,-4+8*up_,x-1494+230-80*up_,y-850-10,-1.,0.,0.)
                if w in(4,5) and t<206: PO.small(c,dict(x=x+60,y=y-20-110*up_,b=(0,-150,20-34*up_,1.,1.),l=1.3,r=1.3,ear=1.,la=([(-60,-170),(-110,-220),(-130,-280)],-110),ra=([(60,-170),(110,-220),(130,-280)],-70)))
            J=cloud(c,x,y,R0,11+q)
            if t<Q2-8:
                for kk_ in range(3):
                    a=rr.uniform(-2.9,-.2);k_=.75+.25*(t%2);sx,sy=x+R0*.95*cos(a),y+R0*.75*sin(a);ex,ey=x+R0*1.75*k_*cos(a),y+R0*1.45*k_*sin(a);kd=rr.randint(3) if t<206 else rr.randint(2)
                    if kd==0: limb(J,[(sx,sy),((sx+ex)/2+20,(sy+ey)/2),(ex,ey)],(46,42,36),G,(GS,1));hand(J,'splay' if q%2 else 'fist',ex,ey,math.degrees(a),G)
                    elif kd==1: limb(J,[(sx,sy),((sx+ex)/2-20,(sy+ey)/2),(ex,ey)],(48,44,38),G,(GS,1));foot(J,ex,ey,math.degrees(a)-60,G)
                    else: limb(J,[(sx,sy),((sx+ex)/2+10,(sy+ey)/2),(ex,ey)],(17,15,14),D_);h_=place([(-10,-10),(4,-18),(24,-16),(30,-6),(18,6),(2,10),(-10,4)],ex,ey,a);J.fill(h_,D_);J.line(h_,3.8,closed=True)
                if q%4==0: star(J,x+rr.uniform(-240,240),y+rr.uniform(-190,60),62,q,'#F2CE6B',7,q)
                u=(t-Q1)/44.
                if u<1: 
                    if Q1+4<=t: c.save();c.translate(x-60+300*u,y-240-460*sin(pi*u));c.rotate(24*(t-Q1));c.translate(-4,345);capf(Pen(c,4.1,3),CF,lambda P:P);c.restore()
                if t<206: v_=((t-Q1)%13)/13.;bis3(c,x+90*sin((t-Q1)*.3),y-220-150*4*v_*(1-v_),(t-Q1)*.35,.9,1.)
            if t>=206: q_=tip(t);mx=x+60+max(0,t-206)*0+(t-206)*13.5;sh(c,1060+(t-206)*13.5,948,78);c.save();c.translate(1060+(t-206)*13.5,868);small(c,q_);c.restore()
        else:
            p=Fk.pose(t);lk=EASE['pop'](lin(260,270,t));wob=5*math.exp(-(t-Q2)/9.)*sin((t-Q2)*.9);sh(c,700,908,150,.4);c.save();c.translate(*map(float,p['at']));full(c,p);c.restore();bigc(c,0.,2+wob*.4-3*lk,-560.,-170.+wob,(-1.1 if t<Q2+5 else .1)-(1.1*lk),-22+42*lk,2.,chk=.4)
            for k_ in range(5): dust(c,700+150*k_,930,t-Q2+2-k_%2,54,(-10,-5,3,7,11)[k_],k_,14.)
            mx=1060+(t-206)*13.5+max(0,t-266)**2*2.2
            if mx<2150: sh(c,mx,948,78);c.save();c.translate(mx,868);small(c,tip(t) if t<266 else mrun((t-266)/4.));c.restore()
    return look(bg('s'),cam,f,sk)
norm_=lambda q:q
Cg=Cam([(0,(1.10,900,620)),(20,(1.03,960,570),14,'soft'),(44,(1.13,1040,560),16,'soft'),(98,(1.03,985,560),12,'soft'),(150,(1.30,985,600),14,'soft'),(174,(1.,960,540),3,'lin'),(200,(1.05,1010,590),20,'soft'),(247,(1.10,1000,580),8,'soft'),(266,(1.03,1000,570),12,'soft')])
def ready_g():
    global HX,HY
    Fg.run(-4,40);p=Fg.pose(39);HX=p['at'][0]+p['neck'][0]+44;HY=p['at'][1]+p['neck'][1]-330*.74*.80-62;Fg.S.clear();Fg.run(0,Q0+1);Mg.run(0,101);Fk.run(Q2-2,NG+1);print('head',round(HX),round(HY))
SH=dict(a=(s_a,92),b=(s_b,NB),d=(s_d,46),g=(s_g,NG))
RUN=dict(a=lambda:(Fa.run(0,95),Ma.run(0,95)),b=lambda:None,d=lambda:None,g=ready_g)
def pics(k,L,w=800,cols=3):
    RUN[k]();R_=[]
    for d in L: a=cv2.resize(SH[k][0](d),(w,w*9//16),interpolation=3);cv2.putText(a,f'{k}{d}',(8,24),0,.7,(0,0,0),3);cv2.putText(a,f'{k}{d}',(8,24),0,.7,(255,255,255),1);R_.append(a)
    while len(R_)%cols: R_.append(R_[0]*0)
    cv2.imwrite(f'/tmp/d2_{k}.jpg',np.vstack([np.hstack(R_[i:i+cols]) for i in range(0,len(R_),cols)]),[1,88])
def render(k):
    RUN[k]();f,n=SH[k];o=f'{T_}d2_{k}.mp4';tmp=o[:-4]+'_.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE);l=None;nw=0
    for t in range(n): b=np.ascontiguousarray(f(t)).tobytes();nw+=b!=l;l=b;p.stdin.write(b)
    p.stdin.close();p.wait();os.replace(tmp,o);print(k,n,'pictures, new',nw,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='render': [render(k) for k in sys.argv[2]]
    else: pics(sys.argv[1],[int(x) for x in sys.argv[2:]])
