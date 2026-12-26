"""st1.py: Stickup 1, "The 8.10". An old lady misses her ferry. A girl has a sticker for that. python3 st1.py 10 40 .. -> /tmp/st1.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/stick']
from st_set import *
T_='/home/claude/test/'
A=0;HORN=14;BST=46;GRAB=58;BITE=68;CATL=76
C=92;ARR=112;LIFT=116;OFFG=122;SAD=134
D=146;WAVE=156;E=174;SEE=182;NAR=190
F_=198;SL1,SL2,SL3=206,213,220;PICK=227;PEELS=231
G=242;AIM=252;H_=262;TICK=270;SNZ=284;I_=290;SLAPF=324
J=330;WAVEG=332;EYE1,EYE2=346,351;LEGS=366;CROAK=386
K=402;FLIES=404;TURN=414;SITF=422;TNG=432;GULP=440;CROU=448;LEAP=458;K2=474;OOPS=480;GO=496
L=508;LA1,LA2,LA3=528,556,584;M=596;N=622;N1,N2=628,642
O=652;SLAPG=664;UPW=676;P=690;HOPE=726;Q=734;THR1=746;HOPA=752;TRS=764;R=774;SN0=776;OVER=806
S=816;THR2=828;HITP=838;DROPP=846;PLK=862;CATA=864;T=876;APX=904;ZIP=916;IDEAF=926
U=936;STKF=948;BZZ=954;V=968;WIDE=974;W1=986;TG1,TG2,TG3=996,1008,1020;W2=1030;WRAP=1046;SPR=1060;W3=1068;X=1096;EAT=1122;CLO=1127;Y=1140;SHD=1146
Z=1158;HANDO=1166;RIP=1182;AA=1186;HANG=1190;FALL=1202;SPL=1210;ROPE=1226;RAMP=1236;BB=1246;STEPN=1254;POTL=1274;KISS=1290
CC=1304;SIPC=1316;DD=1334;ST1_,ST2_,ST3_=1346,1354,1362;HOLE=1370;LOOKC=1380
EE=1392;PIGL=1424;FF=1444;SCR=1458;RIB=1470;BOING=1482;DARK=1500;END=1512
def CUT(t,v): return (t-1,v,1,'hold')
def KP(p=(0,0),c=(0,0),h=(0,0),**k):
    r=dict(K0);r.update(k)
    for n,d in(('hip',p),('chest',c),('head',h)): r[n]=(K0[n][0]+d[0],K0[n][1]+d[1])
    return r
def ey(l=0.,px=.3,py=0.,pr=1.,a=0.,b=0.,**k): return dict(lid=float(l),px=float(px),py=float(py),pr=float(pr),ang=float(a),brow=float(b),**k)
BLK=(40,88,166,268,410,490,620,740,930,1000,1300,1376,1450)
def act(q,t,ph=0):
    q=dict(q);y=1.6*sin(t*2*pi/38.+ph);q['chest']=(q['chest'][0],q['chest'][1]+y*.5);q['head']=(q['head'][0],q['head'][1]+y)
    for f in BLK:
        if f<=t<f+4 and q['lid']<.9: q['lid']=1. if t in(f+1,f+2) else max(.6,q['lid'])
    return q
def run(ph,lean=30.,arms=True,**k):
    b=abs(sin(ph*pi));q=KP((4,-10*b),(lean,-12*b+6),(lean*1.7,-14*b+10),**k)
    def ft(p):
        u=p%2.
        if u<1: return (92*(1-2*u),0.,0.)
        v=u-1;return (-92*cos(v*pi),-92*sin(v*pi)**.8,1.*cos(v*pi*.9))
    q.update(fl=ft(ph),fr=ft(ph+1))
    if arms: s=sin(ph*pi);cx,cy=q['chest'];q.update(hl=(cx-34+62*s,cy+64-24*abs(s)),hr=(cx+38-62*s,cy+60-24*abs(s)),kl='faust',kr='faust',al=-.4+.5*s,ar=-.4-.5*s,bl=-1,br=-1)
    q['wind']=.9;return q
# ------------------------------------------------------------------ the screen
_BM={}
def bm(name,s,x0,y0,w,h,f):
    if name not in _BM:
        if len(_BM)>5: _BM.pop(next(iter(_BM)))
        S=skia.Surface(int(w*s),int(h*s));c=S.getCanvas();c.clear(0);c.scale(s,s);c.translate(-x0,-y0);f(c);_BM[name]=(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy(),s,x0,y0)
    return _BM[name]
def put(B_,k,cx,cy,sk,r=0.):
    b,s,x0,y0=B_;c_,s_=cos(r)*k/s,sin(r)*k/s;X,Y=(cx-x0)*s,(cy-y0)*s;M=np.float32([[c_,-s_,960+sk[0]-(c_*X-s_*Y)],[s_,c_,540+sk[1]-(s_*X+c_*Y)]]);return cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_AREA if k/s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def mat(k,cx,cy,s,r=0.): m=skia.Matrix();m.setTranslate(-cx,-cy);m.postScale(k,k);m.postRotate(math.degrees(r));m.postTranslate(960+s[0],540+s[1]);return m
def layer(f,m): S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.setMatrix(m);f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over_(o,a): al=a[...,3];ia=255-al;return cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),a[...,:3])
BGS=dict(harb=(.8,-1000,-900,5200,2300,lambda c:harbour(c)),roof=(.6,-800,-1500,8200,2900,lambda c:roofs(c)),strt=(.75,-600,-900,7200,2300,lambda c:street(c)),sky=(.5,-2000,-2000,7000,4000,lambda c:sky2(c)),two=(.8,-1000,-900,4200,2300,lambda c:harb2(c)))
def bg(n): return bm(n,*BGS[n])
def sky2(c):
    sky(c,-2000,-2000,7000,4200,1900);R=random.Random(5);[cloud(c,R.uniform(-1800,4800),R.uniform(-1800,1300),R.uniform(.8,2.2)) for i in range(16)];far(c,-2000,5000,1900,4,('#8CCBCB','#6AAEB8'),1.4)
def harb2(c):
    """the other side, the same morning"""
    sky(c,-1000,-1000,4300,2000,720);[cloud(c,x,y,s) for x,y,s in((-200,-200,1.3),(1100,-520,1.6),(2500,-160,1.2))];far(c,-1000,3300,770,21,('#8CCBCB','#6AAEB8'),1.2);far(c,1500,3300,810,16,('#6FB3B0','#4C8F96'),1.5);lin(c,R_(-1000,836,4300,700),836,1400,['#3FB4BE','#1F7A98','#155A7C'])
def quay2(c):
    F(c,R_(1500,820,1900,900),'#C9AE8E');F(c,R_(1500,820,1900,30),'#F0DDBE');F(c,R_(1500,848,1900,14),'#9A8068');[F(c,R_(1504+j*160+(80 if i%2 else 0),866+i*70,152,62),mixc('#C9AE8E','#9A8068',((i*3+j)%4)*.14)) for i in range(9) for j in range(12)]
    [F(c,rrect(1494,900+i*90,22,56,10),'#2A2A38') for i in range(3)]
    # a clock, a bench, a plane tree
    F(c,R_(2290,470,16,352),'#2F6E62');F(c,ell(2298,430,62,62),'#2F6E62');F(c,ell(2298,430,50,50),'#FFF6E6');ln(c,[(2298,430),(2298,394)],6,'#2A2A38');ln(c,[(2298,430),(2298+(.86*26),430+(.5*26))],7,'#2A2A38');F(c,R_(2270,800,56,22),'#1F4E46')
    F(c,B([(2700,822,0),(2716,560),(2690,430),(2780,430),(2764,560),(2790,822,0)]),'#8A5E48');[F(c,ell(2735+a,330+b,r,r*.86),cl) for a,b,r,cl in((-130,40,130,'#5FAE6A'),(120,50,140,'#4A9660'),(0,-60,170,'#5FAE6A'),(60,-20,120,'#74C27A'),(-60,-30,110,'#74C27A'))]
    F(c,R_(2440,742,200,14),'#C2703E');F(c,R_(2440,700,200,14),'#C2703E');[F(c,R_(x,700,12,122),'#3A3A4A') for x in(2456,2612)]
def iris(o,x,y,r):
    m=np.zeros((H,W),np.uint8);r>1 and cv2.circle(m,(int(x),int(y)),int(r),255,-1,cv2.LINE_AA);return cv2.multiply(o,cv2.merge([m]*3),scale=1/255.)
# ------------------------------------------------------------------ effects
def puffs(c,x,y,u,n=9,r=60.,cl='#FFF6E6',sq=.6,lw=4.): u<.82 and Pic(c,lw,(0,0)).group([(ell(x+cos(i*2*pi/n+.3)*r*(.45+.85*u)*(1+.2*(i%3)),y+sin(i*2*pi/n+.3)*r*sq*(.45+.85*u)-r*.25*u*(i%2),r*(.46-.10*(i%3))*(1-u)**.7+1,r*(.42-.10*(i%3))*(1-u)**.7+1),cl) for i in range(n)]+([(ell(x,y,r*.5*(1-u)**.5+1,r*sq*.6*(1-u)**.5+1),cl)] if n>=12 and u<.5 else []))
def bang(c,x,y,r,a=0.,cl='#FFFFFF',n=9): F(c,poly([polar((x,y),a+i*pi/n,r if i%2==0 else r*.5) for i in range(2*n)]),cl)
def streaks(c,t,x0,x1,y0,y1,n=16,cl='#FFFFFF',a=.55,v=150.,L_=300.,d=-1):
    R=random.Random(4)
    for i in range(n): y=lerp(y0,y1,R.random());w=(R.random()*(x1-x0+L_)+t*v*(.7+.6*R.random()))%(x1-x0+L_);x=x1-w if d<0 else x0+w-L_;ln(c,[(x,y),(x+L_*(.5+R.random()*.6),y)],3+5*R.random(),cl,a)
def rays(c,x,y,t,cl,a=.5,n=22,r0=300,r1=1800):
    R=random.Random(t//2)
    for i in range(n): b=i*2*pi/n+R.uniform(-.1,.1);w=R.uniform(.02,.05);F(c,poly([polar((x,y),b-w,r1),polar((x,y),b+w,r1),polar((x,y),b,r0*R.uniform(.8,1.3))]),cl,a)
def sh(c,x,y,w,a=.34): F(c,ell(x,y,w,w*.16),'#1E1A34',a)
def fly1(c,x,y,t,s=1.): F(c,ell(x-6*s,y-7*s,8*s,4*s,-.5+.6*(t%2)),'#FFFFFF',.8);F(c,ell(x+6*s,y-7*s,8*s,4*s,.5-.6*(t%2)),'#FFFFFF',.8);F(c,ell(x,y,7*s,5.5*s),INK)
def simit(c,x,y,r=26.,bite=0.):
    p=skia.Op(ell(x,y,r,r),ell(x,y,r*.42,r*.42),skia.PathOp.kDifference_PathOp);p=skia.Op(p,ell(x+r*.9,y-r*.6,r*.6,r*.6),skia.PathOp.kDifference_PathOp) if bite else p;F(c,p,'#C9702A');edge(c,p,4);[F(c,ell(*polar((x,y),a,r*.72),2.4,1.8),'#FFE9B8') for a in np.arange(0,6.2,.55) if not(bite and -1.3<(a-6.28 if a>3.1 else a)<.3)]
def ramp_(c,u):
    """the plank. 1 down, 0 up"""
    a=lerp(-1.25,.10,u);G=Pic(c,5.);p0=(950.,846.);p1=(p0[0]-cos(a)*230,p0[1]-sin(a)*-1*0+sin(-a)*-230*0-230*sin(a)*-1*-1);G.group([(tube([p0,p1],[9,9],False),'#D9A05A')],[(tube([add(p0,(0,5)),add(p1,(0,5))],[4,4],False),'#A8703A')])
# ------------------------------------------------------------------ the quay
PS=.62;QY=836.                            # how big people are there, where they stand
def fold(c,x,y,s,f): c.save();c.translate(x,y);c.scale(s,s);f(c);c.restore()
SITK=dict(hip=(0.,-104.),chest=(-2.,-196.),head=(2.,-280.),fl=(34.,0.,0.),fr=(78.,0.,0.),bkl=-1,bkr=-1)
def ferrypos(t):
    if t<OFFG: return 1650.,930.+3*sin(t*.12)
    if t<J: return 1650.+620*((t-OFFG)/float(I_+34-OFFG))**1.25 if t<I_+34 else 2270.,930.+3*sin(t*.12)
    return 2270.,930.
def kitq(t):
    """on the bollard, then on her feet"""
    b=dict(at=(560.,QY),s=PS)
    if t<C:
        S_=dict(b,**SITK)
        return act(Ch((0,KP(**{**S_,**dict(yaw=.5,m=mo(13,0,.3),hl=(-30.,-120.),hr=(56.,-206.),kr='halt',ar=-1.1,br=-1,**ey(.25,.8,-.3))}),1,'hold'),(BST,KP(**{**S_,**dict(yaw=.6,m=mo(9,.4,0.),hl=(-30.,-120.),hr=(40.,-262.),kr='halt',ar=-1.4,br=-1,**ey(.3,.8,-.1))}),6,'soft'),(BST+7,KP(**{**S_,**dict(yaw=.6,m=mo(9,0,.2),hl=(-30.,-120.),hr=(60.,-150.),kr='ruhe',**ey(.35,.8,-.1))}),5,'soft'),
          (GRAB,KP(**{**S_,**dict(yaw=.6,m=mo(9,0,.2),hl=(-30.,-120.),hr=(112.,-150.),kr='halt',ar=.4,br=1,**ey(.35,.8,-.3))}),5,'soft'),(GRAB+4,KP(**{**S_,**dict(yaw=.6,m=mo(14,.8,0.),hl=(-30.,-120.),hr=(52.,-256.),kr='halt',ar=-1.2,br=-1,**ey(.4,.8,-.2))}),6,'soft'),(BITE,KP(**{**S_,**dict(yaw=.6,h=(6,-2),m=mo(11,.1,0.),hl=(-30.,-120.),hr=(46.,-262.),kr='halt',ar=-1.2,br=-1,**ey(.4,.8,-.2))}),2,'snap'),
          (CATL-2,KP(**{**S_,**dict(yaw=.6,m=mo(11,.1,0.),hl=(-30.,-120.),hr=(46.,-262.),kr='halt',ar=-1.2,br=-1,**ey(-.1,.9,.3,.7,0,1.))}),4,'pop'),(CATL+6,KP(**{**S_,**dict(yaw=.5,m=mo(17,.35,.9),hl=(-30.,-120.),hr=(80.,-190.),kr='offen',ar=-.6,br=1,**ey(.1,.9,.2,1.,-.4,.8))}),5,'pop'))(t),t)
    S_=dict(b,**SITK);x=560.
    return act(Ch((C,KP(**{**S_,**dict(yaw=-.5,m=mo(9,0,0.),hl=(-30.,-120.),hr=(56.,-130.),**ey(.1,-.9,0.,1,0,.4))}),1,'hold'),(LIFT,KP(**{**S_,**dict(yaw=.6,m=mo(12,.3,-.4),hl=(-30.,-120.),hr=(56.,-130.),**ey(-.1,.9,-.2,.8,0,1.))}),6,'soft'),(SAD,KP(**{**S_,**dict(yaw=.4,m=mo(10,0,-.7),hl=(-30.,-120.),hr=(56.,-130.),**ey(.05,.9,.3,1,-.6,.7))}),6,'soft'),(E,KP(**{**S_,**dict(yaw=.5,m=mo(10,0,-.7),hl=(-30.,-120.),hr=(56.,-130.),**ey(.05,.9,.3,1,-.6,.7))}),1,'hold'),(NAR,KP(**{**S_,**dict(h=(4,-4),yaw=.2,tilt=.06,m=mo(20,0,1.2),hl=(-30.,-120.),hr=(56.,-130.),**ey(.32,.2,.0,1.,.6,-.3))}),6,'pop'))(t),t)
def neneq(t):
    if t<ARR: u=(t-C)/float(ARR-C);return dict(at=(lerp(-120.,690.,u),QY),s=PS*1.15,step=t*1.3,bob=-5*abs(sin(t*1.3)),yaw=.7,px=.7,brow=.6,m=mo(10,.6,-.2),hl=(-74.,-70.),hr=(74.,-128.),kr='offen',br=1)
    b=dict(at=(690.,QY),s=PS*1.15)
    q=Ch((ARR,dict(b,yaw=.8,px=.8,py=-.2,brow=.9,m=mo(10,.7,-.4),hl=(-74.,-66.),hr=(80.,-140.),kr='offen',br=1,bob=0.,tilt=0.),1,'hold'),(OFFG+2,dict(b,yaw=.8,px=.8,py=-.2,brow=.9,m=mo(10,.7,-.4),hl=(-74.,-66.),hr=(76.,-168.),kr='offen',br=1,bob=-8.,tilt=-.06),5,'soft'),(SAD,dict(b,yaw=.6,px=.7,py=.1,brow=1.1,m=mo(9,0,-.9),hl=(-74.,-66.),hr=(62.,-60.),kr='ruhe',br=-1,bob=6.,tilt=.10),9,'soft'))(t)
    if OFFG+4<=t<SAD: q['hr']=(76+12*sin(t*.8),-168)
    return q
def quayscene(c,t,k):
    lw=3.4+1.6/k;x,y=ferrypos(t);water(c,-1000,4200,880,t);wk=t>=OFFG
    ferry(c,dict(at=(x,y),s=1.2,win=1),lw*1.1,t);[c.drawPath(ell(x-760-i*70,960+i*4,80+i*30,9+i*2),skia.Paint(AntiAlias=True,Color=col('#FFFFFF',.7-.15*i),Style=skia.Paint.kStroke_Style,StrokeWidth=7)) for i in range(4)] if wk else None
    if HORN<=t<HORN+22 or LIFT<=t<LIFT+18: f=HORN if t<LIFT else LIFT;u=(t-f)/20.;[F(c,ell(x-184+30*u*i,930-600-150*u-i*30,40+60*u,34+46*u),'#FFFFFF',.85*(1-u)) for i in range(3)]
    fy=c;quay(c);bollard(c,560,QY+4,lw)
    if t<OFFG+20: u=1. if t<LIFT else 1-EASE['soft'](clamp((t-LIFT)/9.));G=Pic(c,lw);a=lerp(-1.35,.10,u);p0=(x-1650+956.,850.);p1=(p0[0]-cos(a)*220,p0[1]+(-sin(a))*-1*220*-1*(1 if 1 else 1));p1=(p0[0]-cos(a)*220,p0[1]+sin(a)*220-(0));G.group([(tube([p0,p1],[8,8],False),'#D9A05A')],[(tube([add(p0,(0,5)),add(p1,(0,5))],[3.4,3.4],False),'#A8703A')])
def qfolk(c,t,k,wide=False):
    lw=(3.6+1.4/k)/PS*.8;L_=[]
    if t>=C: n=neneq(t);sh(c,n['at'][0],QY+2,48);trolley_(c,n['at'][0]-60,QY+2,PS*1.15,.12 if t<ARR else 0.,0,t);oldie(c,'nene',n,lw,t)
    q=kitq(t);sh(c,580,QY+4,70);bitten=t>=BST+5
    def hand(G,wl,al,wr,ar):
        if t<BST+8: simit(G.c,wr[0]+12,wr[1]-14,27,bitten)
    cx_=690.+(0 if t<C else -170)*0;cq=dict(at=(690. if t<C else 432.,QY+2),s=.80,lid=.38,px=.0,py=.0,tw=1.5*sin(t*.12),face=1 if t<C else 1)
    if t<C:
        if GRAB+3<=t<CATL+6: # that isn't bread
            h=add((560,QY),(q['hr'][0]*PS,q['hr'][1]*PS));cq.update(at=(h[0]+52,h[1]+18+2*sin(t*.7)),rot=lerp(0,70,EASE['soft'](clamp((t-GRAB-3)/5.))),pose='sit',lid=.38 if t<BITE else -.0,px=-1.,py=.3,ear=0. if t<BITE else .8,s=.80)
        elif t>=CATL+6: u=clamp((t-CATL-6)/5.);cq.update(at=(lerp(668.,700.,u),QY+2-60*4*u*(1-u)),px=-1.,lid=.5,ear=.4)
        kit(c,q,lw,t,hand=hand);sh(c,cq['at'][0],QY+4,34);cat(c,cq,lw,t)
    else: sh(c,432,QY+4,34);cat(c,dict(cq,px=.6),lw,t);kit(c,q,lw,t)
def trolley_(c,x,y,s,a=0.,lid=0.,t=0): c.save();c.translate(x,y+(3*sin(t*2.1) if a else 0));c.scale(s,s);trolley(c,0,0,math.degrees(a)*1. if 0 else a,4.6/s**.5,lid);c.restore()
# ------------------------------------------------------------------ what's in the jacket
def pocket(c,t):
    """very close: a hand and ten possibilities"""
    F(c,R_(-1200,-900,2400,1800),JA);F(c,B([(-1200,-900,0),(-430,-900,0),(-520,0),(-470,900,0),(-1200,900,0)]),JAD);F(c,R_(-1200,470,2400,500),JAD);F(c,rrect(-470,-300,940,640,40),BK);F(c,rrect(-470,-300,940,640,40),BKD,.5);[ln(c,[(-440+i*60,-270),(-410+i*60,-270)],6,'#FFC83D') for i in range(15)];ln(c,[(-800,-900),(-820,900)],26,CR);[ln(c,[(-840,-880+i*50),(-790,-880+i*50)],9,'#8F98AE') for i in range(36)]
    u=EASE['pop'](clamp((t-F_)/8.));y=lerp(500,0,u);hi=None
    for f,n in((SL1,'gecko'),(SL2,'elef'),(SL3,'frog')):
        if t>=f: hi=n
    gone=('frog',) if t>=PEELS else ();pp={'gecko':(-100,-54),'elef':(100,-54),'frog':(-200,-54)};c.save();c.translate(0,y+10);c.scale(1.62,1.62);sheet_(c,0,0,1.,.0,gone,hi,7.)
    X=Ch((0,(260.,120.),1,'hold'),(SL1-5,(-96.,-34.),5,'soft'),(SL2-5,(104.,-34.),5,'soft'),(SL3-5,(-196.,-34.),5,'soft'),(PICK,(-186.,-30.),3,'snap'),(PEELS,(-60.,-150.),7,'pop'))(t);tap=5*max(0,1-abs(t-SL1)/2.)+5*max(0,1-abs(t-SL2)/2.)+8*max(0,1-abs(t-SL3)/2.);hx,hy=X[0]+38,X[1]+82-tap;c.restore()
    c.save();c.translate(0,y+10);c.scale(1.62,1.62);G=Pic(c,4.)
    if t>=PEELS: sticker(c,'frog',hx-34,hy-66,46,.12*sin(t*.5),1.,1.,.0,3.6)
    a=-pi/2-.38;G.group([(p,SK) for p in handp((hx+52,hy+76),a,'zeig' if t<PICK else 'halt',3.3,1)]+[(tube([(hx+52,hy+76),(hx+110,hy+230)],[34,40]),SK)],[]);G.group([(tube([(hx+92,hy+190),(hx+190,hy+470)],[62,74],False),JA)],[(tube([(hx+120,hy+190),(hx+220,hy+470)],[30,36],False),JAD)]);G.group([(tube([(hx+84,hy+160),(hx+98,hy+200)],[54,56],False),BK)]);c.restore()
# ------------------------------------------------------------------ aim
def aimq(t):
    b=dict(at=(470.,QY),s=PS);LOW=dict(p=(-8,70),c=(16,74),h=(30,78),fl=(-70.,0.,0.),fr=(60.,0.,0.),bkl=1,bkr=-1)
    if t<SNZ-1: return act(Ch((G,KP(**{**b,**LOW,**dict(yaw=.7,m=mo(14,0,.6),hl=(20.,-70.),kl='flach',hr=(104.,-200.),kr='halt',ar=-.2,br=1,**ey(.1,.8,.2))}),1,'hold'),(AIM,KP(**{**b,**LOW,**dict(yaw=.7,tilt=.08,one=1.,m=mo(9,0,.2,1.),hl=(60.,-120.),kl='flach',hr=(118.,-216.),kr='halt',ar=-.1,br=1,**ey(.1,.8,.3,.9,.3,.4))}),6,'soft'),(H_,KP(**{**b,**LOW,**dict(yaw=.7,tilt=.08,one=1.,m=mo(9,0,.2,1.),hl=(60.,-120.),kl='flach',hr=(96.,-226.),kr='halt',ar=-.5,br=1,**ey(.1,.8,.3,.9,.3,.4))}),8,'soft'))(t),t)
    return Ch((SNZ-1,KP(**{**b,**LOW,**dict(yaw=.7,one=1.,m=mo(9,0,.2),hl=(60.,-120.),hr=(96.,-226.),kr='halt',ar=-.5,br=1,**ey(.1,.8,.3,.9,.3,.4))}),1,'hold'),(SNZ+1,KP(**{**b,**dict(p=(6,50),c=(50,40),h=(84,34),fl=(-70.,0.,0.),fr=(60.,0.,0.),bkl=1,yaw=.7,m=mo(16,.9,-1.),hl=(100.,-150.),kl='offen',hr=(140.,-290.),kr='offen',ar=-1.,br=1,wind=-.8,**ey(-.3,.6,-.6,.55,0,1.3))}),3,'snap'))(t)
def aimscene(c,t,k):
    lw=(3.6+1.4/k)/PS*.8;n=dict(neneq(SAD+20),at=(690.,QY));sh(c,690,QY+2,46);trolley_(c,628,QY+2,PS*1.15);oldie(c,'nene',n,lw,t);q=aimq(t);sh(c,480,QY+4,60);v=t>=H_
    def hand(G,wl,al,wr,ar):
        if t<SNZ: sticker(G.c,'frog',wr[0]+26,wr[1]-10,26,.2,.85,.7,lw=4.)
    kit(c,q,lw,t,hand=hand)
    cx_=372.;m_=0.;kw=dict(lid=.4,px=.5)
    if t>=TICK: u=clamp((t-TICK)/12.);kw=dict(lid=lerp(.4,.0,u) if t<SNZ-5 else 1.,py=-.6*u,m=.5*u,hy=-10*u+2*sin(t*1.8)*u,tilt=-.22*u,ear=.4*u,px=.2)
    if t>=SNZ: e=EASE['pop'](clamp((t-SNZ)/4.));kw=dict(sneeze=1.,m=1.,hx=36*(1-abs(e-.6)),hy=20.,tilt=.45,ear=1.)
    sh(c,cx_,QY+4,34);cat(c,dict(at=(cx_,QY+2),s=.80,tw=0.,**kw),lw,t)
    if t>=SNZ: u=clamp((t-SNZ)/6.);R=random.Random(3);[F(c,ell(cx_+60+u*R.uniform(60,340),QY-110-R.uniform(-60,70)*u,8*(1-u)+2,6*(1-u)+2),'#E8FFFA') for i in range(16)];[ln(c,[polar((cx_+50,QY-96),a,40+90*u),polar((cx_+50,QY-96),a,90+190*u)],7*(1-u)+1,'#FFFFFF') for a in(-.5,-.2,.1,.4)]
    if TICK<=t<SNZ: # what's in the pot
        [c.drawPath(blob([(636+i*9,690-i*20-(t*2%14)),(628+i*4,676-i*22-(t*2%14)),(640-i*30,664-i*16),(520-i*30,694-i*4),(430-i*4,732)],False),skia.Paint(AntiAlias=True,Color=col('#FFE2B0',.6),Style=skia.Paint.kStroke_Style,StrokeWidth=7,StrokeCap=skia.Paint.kRound_Cap)) for i in range(2)]
def flutter(t):
    u=clamp((t-I_)/float(SLAPF-I_));x=lerp(700.,2830.,u);y=640-240*sin(pi*u)+90*sin(u*13)*(1-u)+260*u**6*0;ty=930-104*1.2;y=lerp(y,ty,clamp((u-.8)/.2)**1.5);return x,y,cos(u*31),u*9
# ------------------------------------------------------------------ it takes effect
def frogq(t):
    """on the water, then not quite"""
    x,y=2270.,930.;g=EASE['soft'](clamp((t-WAVEG)/14.));e=EASE['pop'](clamp((t-EYE1)/7.));L_=EASE['pop'](clamp((t-LEGS)/12.));ri=-190*EASE['soft'](clamp((t-LEGS)/12.));cr=0.
    q=dict(at=(x,y+ri),s=1.2,g=g,ey=e,lg=L_,hf=(-300.,40-ri/1.2),ff=(420.,40-ri/1.2),px=.2,lid=0. if t>=EYE2 else .5)
    if EYE2+4<=t<LEGS: q['px']=-.8 if t<EYE2+10 else .8
    if CROAK-6<=t<CROAK: q['sy']=1-.06*(t-CROAK+6)/6.;q['m']=0.
    if t>=CROAK: u=t-CROAK;q['m']=clamp(u/3.)*(.9+.08*sin(t*2.)) if t<K else 0.;q['sy']=1.03
    return q
def kapin(c,t,k): pass
def change(c,t,k):
    q=frogq(t);water(c,-1000,4600,880,t);lw=5.4;x,y=q['at']
    if t<SLAPF+22: pass
    ferry(c,q,lw,t)
    if t<WAVEG+16: u=clamp((t-WAVEG)/16.);X,Y=x+470*1.2,930-104*1.2;[c.drawPath(ell(X,Y,1500*u*k_,1500*u*k_),skia.Paint(AntiAlias=True,Color=col('#9BEA6A',(1-u)*.9),Style=skia.Paint.kStroke_Style,StrokeWidth=34*(1-u)+2)) for k_ in(1.,.7)];t<WAVEG+4 and bang(c,X,Y,150,t)
    if t<LEGS+12: # the water he sits in
        lin(c,R_(-1000,944,5600,800),944,1400,[('#2F9FB0' if 0 else '#35A6B4'),'#1F7A98','#155A7C']);R=random.Random(4);[F(c,rrect(x-900+R.random()*1900,960+R.random()*260,60+80*R.random(),7,3),'#BFF2EC',.5) for i in range(40)]
        for f,X in((LEGS-6,x-390),(LEGS-4,x+390)):
            if f<=t<f+14: splash(c,X,944,(t-f)/14.,.9)
    else:
        lin(c,R_(-1000,1010,5600,800),1010,1400,['#35A6B4','#1F7A98','#155A7C']);[c.drawPath(ell(x+a,1016,120+8*sin(t*.4),14),skia.Paint(AntiAlias=True,Color=col('#E8FFFA',.8),Style=skia.Paint.kStroke_Style,StrokeWidth=7)) for a in(-300,500)]
    if CROAK<=t<CROAK+14: u=(t-CROAK)/14.;[c.drawPath(skia.Path(ell(x+720+i*80+150*u,y-40,60+i*40+120*u,130+i*60+200*u)),skia.Paint(AntiAlias=True,Color=col('#FFFFFF',.8*(1-u)),Style=skia.Paint.kStroke_Style,StrokeWidth=16*(1-u)+2)) for i in range(3)]
# ------------------------------------------------------------------ flies
FL=((0.,0.,0.),(60.,-40.,2.),(-50.,-60.,4.))
def flyp(t,i):
    a,b,p=FL[i];u=clamp((t-FLIES)/float(SITF-FLIES));x=lerp(1500.,700.,EASE['soft'](u))+a*(1-u*.6)+34*sin(t*.5+p);y=lerp(420.,560.,u)+b+26*cos(t*.7+p*2)
    if i==0 and t>=SITF: return 690+22,QY-196*PS*1.15*1.0+8
    return x,y
def snatch(c,t,k):
    """somebody has a fly on her scarf"""
    lw=5.;water(c,-1000,4600,880,t);tu=clamp((t-TURN)/6.);face=1 if tu<.5 else -1;sx=max(.10,abs(cos(tu*pi)));cr=EASE['soft'](clamp((t-CROU)/7.));lp=t>=LEAP;y=740.
    q=dict(at=(1760.,y+70*cr*(not lp)),face=face,sx=sx,s=1.1,g=1.,ey=1.,lg=1.,px=.6,py=.3 if t>=SITF else -.1,hf=(-300.,238.-64*cr),ff=(420.,238.-64*cr),pr=1. if t<SITF else 1.25,st=1)
    N_=dict(neneq(SAD+20),at=(690.,QY),px=.9,py=-.4,brow=1.1,m=mo(11,.9,-.4),tilt=0.,bob=0.)
    if TNG<=t<GULP+4:
        u=EASE['snap'](clamp((t-TNG)/3.)) if t<TNG+4 else 1-EASE['fall'](clamp((t-TNG-4)/5.));tp=(690+16,QY-150);loc=lambda p:((p[0]-q['at'][0])/q['s']*face,(p[1]-q['at'][1])/q['s']);T1=loc(tp);S0_=(440.,-20.);q['m']=.8 if t<GULP+1 else .4*(1-clamp((t-GULP-1)/3.));e=(lerp(S0_[0],T1[0],u),lerp(S0_[1],T1[1],u));q['tongue']=[(lerp(S0_[0],e[0],.5),lerp(S0_[1],e[1],.5)-60*sin(pi*u)*(1 if t<TNG+4 else -.4)),e] if u>.04 else None
        if t>=TNG+4: N_['at']=(q['at'][0]+q['s']*face*e[0]-10,q['at'][1]+q['s']*e[1]+110);N_['rot']=-30.;N_['m']=mo(12,1.2,-.8)
    if t>=GULP+2: N_=None;q['happy']=1 if GULP+2<=t<CROU else 0
    if lp: u=(t-LEAP)/16.;X=lerp(1760.,-700.,u);Y=740-1250*u+560*u*u;q.update(at=(X,Y),rot=lerp(26.,2.,u)*1.,hf=(-640.,330.),ff=(560.,60.),sx=1.08,s=1.1*(1+.9*u))
    if t<LEAP: [c.drawPath(ell(1760-face*a,1004,150,16),skia.Paint(AntiAlias=True,Color=col('#E8FFFA',.8),Style=skia.Paint.kStroke_Style,StrokeWidth=7)) for a in(300,-440)]
    t<LEAP and ferry(c,q,lw,t);LEAP<=t<LEAP+14 and splash(c,1800,1000,(t-LEAP)/14.,1.8)
    quay(c);bollard(c,560,QY+4,lw);kw=(3.6+1.4/k)/PS*.8
    if N_:
        sh(c,690,QY+2,46) if t<TNG+4 else None;tx=N_['at'][0]-62;trolley_(c,tx,QY+2 if t<TNG+4 else N_['at'][1]+10,PS*1.15,0 if t<TNG+4 else -.7);oldie(c,'nene',N_,kw,t)
    kq=Ch((K,KP(at=(480.,QY),s=PS,h=(0,-6),yaw=.7,m=mo(16,1.,-.8),hl=(-60.,-200.),kl='offen',hr=(70.,-220.),kr='offen',br=1,**ey(-.3,.8,-.4,.55,0,1.3)),1,'hold'),(SITF+2,KP(at=(480.,QY),s=PS,yaw=.7,m=mo(12,.5,-.6),hl=(-50.,-190.),kl='offen',hr=(60.,-190.),kr='offen',**ey(-.3,.9,.2,.6,0,1.2)),5,'soft'),(TNG+3,KP(at=(470.,QY),s=PS,c=(-26,6),h=(-46,12),yaw=.4,m=mo(18,1.,-1.),hl=(-90.,-240.),kl='offen',hr=(50.,-300.),kr='offen',bl=-1,br=1,wind=-1.,fl=(-60.,0.,0.),**ey(-.4,.9,.2,.5,0,1.4)),3,'snap'),(CROU,KP(at=(470.,QY),s=PS,yaw=.7,m=mo(12,.4,-.7),hl=(-50.,-190.),hr=(60.,-190.),**ey(-.2,.9,-.2,.6,0,1.2)),6,'soft'),(LEAP+3,KP(at=(470.,QY),s=PS,p=(0,60),c=(-6,74),h=(-10,84),yaw=.1,nod=-.7,m=mo(16,.9,-1.),hl=(-40.,-300.),kl='flach',hr=(44.,-300.),kr='flach',al=-.5,ar=-2.6,bl=-1,br=1,wind=-1.3,**ey(-.3,-.2,-1.,.5,0,1.3)),4,'pop'))(t)
    sh(c,480,QY+4,50);cat(c,dict(at=(372.,QY+2),s=.80,lid=.0 if t<LEAP+4 else .3,px=.8 if t<LEAP else -.4,py=-.3,ear=.6 if t<LEAP else 1.,pr=1.),kw,t);kit(c,kq,kw,t)
    if t<TNG: [fly1(c,*flyp(t,i),t,1.2) for i in range(3)]
    elif t<LEAP: [fly1(c,*flyp(t,i),t,1.2) for i in(1,2)]
    if TNG+2<=t<TNG+6: bang(c,706,QY-150,80,t)
    if lp: F(c,ell(q['at'][0]+0,QY+20,620,44),'#1E1A34',.30*(1-abs((q['at'][0]-400)/1500.)) if abs(q['at'][0]-400)<1500 else 0);ferry(c,q,lw*1.2,t)
def oops(c,t,k):
    kw=(3.6+1.4/k)/PS*.8;quay(c);bollard(c,560,QY+4,5.)
    if t<GO: kq=act(Ch((K2,KP(at=(470.,QY),s=PS,p=(0,40),c=(-6,50),h=(-10,56),yaw=-.7,m=mo(12,.5,-.7),hl=(-40.,-240.),kl='flach',hr=(44.,-240.),kr='flach',bl=-1,br=1,wind=-1.,**ey(-.3,-.9,-.7,.55,0,1.3)),1,'hold'),(OOPS,KP(at=(470.,QY),s=PS,yaw=.0,m=mo(20,.35,.2,0,1.),hl=(-46.,-186.),hr=(48.,-190.),**ey(-.1,.0,.2,.7,-.6,1.)),6,'pop'),(OOPS+8,KP(at=(470.,QY),s=PS,yaw=-.5,m=mo(20,.35,.3,0,1.),hl=(-46.,-186.),hr=(48.,-190.),**ey(.0,-.9,.8,.8,-.6,1.)),5,'soft'))(t),t)
    else: u=(t-GO)/float(L-GO);kq=run((t-GO)/3.6,at=(lerp(470.,-420.,u**1.3),QY),s=PS,face=-1,yaw=.6,m=mo(14,.4,-.3),**ey(-.05,.8,0.,.9,.5,0.))
    cx_=372.-0;sh(c,cx_,QY+4,34);sh(c,kq['at'][0],QY+4,50);cat(c,dict(at=(cx_,QY+2),s=.80,lid=.42,px=.8,py=-.7,ear=0.,tw=1.5*sin(t*.2)),kw,t) if t<GO+4 else cat(c,dict(at=(kq['at'][0]-0,kq['at'][1]-218),s=.7,face=-1,lid=.2,px=.6,ear=.7,pose='sit'),kw,t);kit(c,kq,kw,t)
# ------------------------------------------------------------------ over the roofs
HOPS=((L-14,-900.),(LA1,820.),(LA2,2500.),(LA3,4100.),(LA3+28,5900.))
def hop(t):
    """where he is: x, y of the feet, how far through, landing, start"""
    for (a,x0),(b,x1) in zip(HOPS,HOPS[1:]):
        if a<=t<b: return x0,x1,a,b
    return HOPS[-2][1],HOPS[-1][1],HOPS[-2][0],HOPS[-1][0]
def hopper(t,s=.86,base=790.,H0=900.):
    x0,x1,a,b=hop(t);n=b-a;w=7 if a>=LA1 else 0;q=dict(s=s,g=1.,ey=1.,lg=1.,px=.6)
    if t<a+w: # sits, gathers himself
        u=(t-a)/float(w);d=sin(pi*min(1,u*1.2)) if u<.8 else 0;q.update(at=(x0,base-170*s*1.+100*s*(1-abs(u-.4)/.6)*(.9)),hf=(-300.,170.-100*(1-abs(u-.4)/.6)*.9),ff=(420.,170.-100*(1-abs(u-.4)/.6)*.9),sy=.94,lid=.5 if u<.3 else 0.,py=-.4);return q,x0,1-u
    u=(t-a-w)/float(n-w);x=lerp(x0,x1,u);y=base-170*s-H0*4*u*(1-u);v=1-2*u;q.update(at=(x,y),rot=-26*v,hf=(lerp(-620.,-240.,EASE['soft'](u)),lerp(330.,240.,u)),ff=(lerp(560.,520.,u),lerp(60.,260.,u)),sx=1.04,py=-.5*v,m=.0);return q,x,0.
def bump(t): return max([0.]+[26*math.exp(-(t-f)/3.)*abs(cos((t-f)*.9)) for f in(LA1,LA2,LA3) if t>=f])
def hopscene(c,t,k):
    q,x,l=hopper(t)
    for f,(ff_,X) in zip((LA1,LA2,LA3),HOPS[1:4]):
        if f<=t<f+12: u=(t-f)/12.;puffs(c,X-260,786,u,10,170.,'#FFF6E6',.4,6.);puffs(c,X+360,786,u,8,120.,'#FFF6E6',.4,6.);R=random.Random(f);[F(c,poly([polar(ct,a+t*.6+i,24) for a in(0,1.2,3.1,4.3)]),('#D9654A','#A8443A','#F4E3C6')[i%3]) for i in range(16) for ct in[(X+R.uniform(-600,700)*(.6+u),760-R.uniform(300,760)*u+620*u*u)]]
    airborne=l==0;sh(c,x,792,560*(.6 if airborne else 1.),.24);ferry(c,q,7.,t)
    if airborne and q['at'][1]<300: pass
# ------------------------------------------------------------------ inside
def saloon(c,t,k):
    """on board there is weather"""
    N_=[N1,N1+18];y=0.
    a=M+2;u=((t-a)%14)/14.;fl=4*u*(1-u) if t>=a else 0.;fl=max(0.,fl);up=150*fl;til=6*cos(u*pi)
    F(c,R_(-1100,-700,2200,1400),'#F4E3C6');F(c,R_(-1100,250,2200,500),'#8A5A44');[F(c,R_(-1100+i*200,250,6,500),'#6E4636') for i in range(12)]
    for i in range(5): X=-900+i*400;F(c,rrect(X-150,-330,300,240,30),'#7A5240');F(c,rrect(X-134,-314,268,208,22),SKM);F(c,ell(X+((i*90+t*60)%420-210)*.5,-250+90*(1-fl),110,34),'#FFFFFF',.9);F(c,rrect(X-134,-140+160*(fl)-60,268,120 if fl<.5 else 0.1,0),'#6FB3B0') if 0 else None;[F(c,ell(X,-390,30,20),'#FFE2A0')]
    F(c,R_(-1100,-700,2200,280),'#D3B898');[ln(c,[(-880+i*400,-420),(-880+i*400+20*til*.4,-300-60*fl)],5,'#5A3E34') or [None] for i in range(5)];[c.drawPath(ell(-880+i*400+20*til*.4,-280-60*fl,20,24),skia.Paint(AntiAlias=True,Color=col('#E8E0D0'),Style=skia.Paint.kStroke_Style,StrokeWidth=9)) for i in range(5)]
    F(c,R_(-1100,150,2200,44),'#B4763E');F(c,R_(-1100,20,2200,34),'#C98A4A');F(c,R_(-1100,186,2200,14),'#7A4E2A')
    lw=5.6
    for i,(X,w,gr,s_) in enumerate(((-620.,'dede',.9,1.05),(-350.,'kap',.7,1.0),(340.,'dede',1.,.98),(620.,'kap',.8,1.04))):
        d=1.+.12*sin(i*2);yy=250-up*1.5*d;q=dict(at=(X,yy+70),s=1.25*s_,yaw=(.5,-.4,-.5,.3)[i],lid=.1 if fl>.2 else .5,green=gr*clamp((t-M)/14.),m=mo(10,.8*(fl>.2),-.8),brow=1.*fl,py=-.6*fl,hl=(-70.,-190.-60*fl) if w=='dede' else (-80.,-150.-80*fl),hr=(70.,-190.-60*fl) if w=='dede' else (80.,-150.-80*fl),kl='offen',kr='offen',bl=-1,br=1,rot=(til if i%2 else -til)*1.4,hat=2.2*fl if w=='kap' else 0.,civ=(i+1) if w=='kap' else 0);oldie(c,w,q,lw,t)
    # and somebody who likes it
    yy=250-up*1.35;trolley_(c,-150,yy+66,1.5,.08*sin(t),clamp(fl*1.4-.3));[F(c,ell(-158+dx,yy-140-120*fl+dy,17,12),'#5E8C3A') or edge(c,ell(-158+dx,yy-140-120*fl+dy,17,12),4) for dx,dy in((-34,0),(6,-22),(40,6))] if fl>.35 else None
    oldie(c,'nene',dict(at=(20.,yy+66),s=1.7,yaw=.1,lid=1. if fl>.3 else 0.,hap=1,m=mo(14,.7*fl,1.),brow=.6,hl=(-70.,-90.-60*fl),hr=(70.,-90.-60*fl),kl='offen',kr='offen',bl=-1,br=1,px=.1),lw,t)
def bridge(c,t,k):
    """and one who has seen higher seas"""
    a=N+4;u=clamp((t-a)/22.);fl=4*u*(1-u);F(c,R_(-1100,-700,2200,1400),'#8A5A44');[F(c,R_(-1100+i*150,-700,5,1400),'#6E4636') for i in range(16)]
    for X in(-640,0,640): F(c,rrect(X-290,-470,580,430,20),'#5A3A2E');F(c,rrect(X-270,-450,540,390,12),SKM);y=lerp(-260,200,fl);c.save();c.clipRect(skia.Rect.MakeLTRB(X-270,-450,X+270,-60));F(c,R_(X-280,y,560,500),'#6FB3B0');[F(c,R_(X-280+j*70,y-40-((j*37)%60),54,300),'#8CCBCB') for j in range(8)];F(c,ell(X-60+40*u,y-330,130,40),'#FFFFFF');c.restore()
    F(c,R_(-1100,170,2200,600),'#6E4636');F(c,R_(-1100,170,2200,26),'#C98A4A');[(F(c,ell(X,240,44,44),'#E8C66A'),F(c,ell(X,240,34,34),'#FFF6E6'),ln(c,[(X,240),polar((X,240),a_+t*.4,26)],5)) for X,a_ in((-520,0),(-400,2),(420,4))]
    wh=t*.02;c.drawPath(ell(-250,190,170,170),skia.Paint(AntiAlias=True,Color=col('#5A3222'),Style=skia.Paint.kStroke_Style,StrokeWidth=34));[ln(c,[(-250,190),polar((-250,190),wh+i*pi/4,214)],16,'#C98A4A') for i in range(8)];F(c,ell(-250,190,34,34),'#E8C66A')
    [F(c,p,cl) for p,cl in((rrect(340,120-330*fl,90,50,6),'#3E6FC4'),(rrect(490,130-250*fl,60,40,6),'#E8423F'))];ln(c,[(-820,60-280*fl),(-700,80-240*fl)],10,'#FFC83D')
    q=dict(at=(80.,480.),s=2.3,yaw=.25,lid=.42,px=.4,hat=2.3*fl*(1 if u<1 else 0),m=mo(10,0,.1),hl=(-90.,-110.),kl='ruhe',hr=(74.,-164.),kr='halt',ar=-.5,br=-1)
    if t>=N2: v=EASE['soft'](clamp((t-N2)/6.));q['hr']=(lerp(74.,40.,v),lerp(-164.,-206.,v));q['lid']=lerp(.42,1.,v)
    def hand(G,wl,al,wr,ar):
        teaglass(G.c,wr[0]+18,wr[1]+4,1.25,0,3.4,.8 if fl<.12 else .0)
        if fl>=.12: y=wr[1]-22-150*fl;G.group([(blob([(wr[0]+4,y),(wr[0]+18,y-16-8*sin(t)),(wr[0]+34,y-2),(wr[0]+20,y+16+6*sin(t*1.3))]),'#D8571E')],[(ell(wr[0]+13,y-5,5,4),'#FFC79A')],lw=3.4)
    oldie(c,'kap',q,5.,t,hand=hand)
