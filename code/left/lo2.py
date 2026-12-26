"""lo2.py: Leftovers 2, "First to Move". Whoever moves first takes out the rubbish. python3 lo2.py 10 40 .. -> /tmp/lo2.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/left']
from lo2_set import *
from lo1 import P,go,act,mtx,shk,bg,town,pic,sh,star,puffs,zoomlines,iris,WI
T_='/home/claude/test/'
SFX=dict(gus=250.,paw=450.,blip=665.,mag=868.);SFY=FY-92.;BGX,BGY=1310.,FY+30.
A=0;BURP=22;PULLB=42;FUM=46
B=70;N4=(80,90,100,110)
C=122;PT=136
D=160;D3,D2_,D1=168,178,188;FR1=198
E1=198;FLYON=214;E2=222;SWAT=246
F1=252;GOT=254;BEG=272
G1=292;G3,G2,G0=296,302,308;FR2=314
H1=314;I1=338;DUSK,NIGHT=346,358;EYS=368
J1=394;DOPEN=400;RIN=406;SEEN=432;WAVE=452;POKE=466;GRIN=478
K1=490;KL,KP,KS,KF,KW,KT,KB=496,503,510,517,524,532,548;KE=562
L1=562;SNF=570;GRN=578;PAT=596;TIP=608;SIGH=616
M1=632;PSH=636;GONEM=656
N1=668;OCT=684;PIG=704;TH1,TH2,TH3=728,740,752;LKU=744;RUNR=758;HAN=768;LFT=778
O1=792
P1=828;KIS=838;P2=856;POUR=866;P3=886;P4=910
Q1=926;MOM=932;PUT=940;CRY=948;THR=962
R1=972
S1=990;CRS=994;LND=1006
T1=1024;T2=1040;T3=1058;T4=1076
U1=1090;UP_=1102;EYE=1112;YWN=1118;LKT=1134;SNF2=1142;PFU=1150;CAS=1168;WLK=1176;WVE=1206;CLS=1218
V1=1226;V2=1238;HUR=1248;REA=1274;KNT=1288
W1_=1308;BEL=1324;OPN=1332;GR2=1342;SIT=1350;IRS=1366;END=1392
EW='gus blip mag paw'.split()
def E(l=0.,px=.4,py=0.,pr=1.,r=None): return dict(lid=(l,l if r is None else r),px=px,py=py,pr=pr)
def flatbg(c,name,have,hour,hole=False):
    bg(c,'f2_%s_%s_%d'%(name,hour,hole),lambda c_:(rooms(c_,have,hour),hole and loch(c_,hour)),.8,-700,-400,4500,1700)
def loch(c,hour='tag'):
    """somebody came in here. on a sofa"""
    x,y=1455.,250.;SK=dict(tag='#7ED3F5',abend='#FFB36B',nacht='#241C5C')[hour];p=rrect(x-300,y-40,600,190,40)
    for q in(ell(x-210,y-70,40,60),ell(x-75,y-70,50,56),ell(x+70,y-80,38,64),ell(x+205,y-76,48,60),rrect(x-330,y+20,120,140,30),rrect(x+210,y+20,120,140,30),ell(x+10,y-160,40,40),tube([(x-60,y-60),(x+10,y-150)],[20,24])): p=skia.Op(p,q,skia.PathOp.kUnion_PathOp)
    rd(c,p,34,'#8E5A48');F(c,p,SK);c.save();c.clipPath(p,True);R_(c,x-400,y+70,800,200,mixc(SK,'#FFFFFF',.35));[R_(c,x-330+i*64,y+150-h,52,h+20,mixc('#B9A0E8' if hour=='tag' else '#6E4FA8',SK,.2*(i%2))) for i,h in enumerate((60,110,40,130,80,120,50,100,70,120))];c.restore()
def FZ(w,**e):
    """like this, and for a long time"""
    q=dict(gus=dict(yaw=.35,hr=(62.,-138.),kr='zeig',ar=pi+.12,br=1,m=M(9,.35,0.),hl=(-34.,-60.),brow=.5),paw=dict(yaw=.2,hr=(96.,-226.),kr='faust',ar=-pi/2,br=1,big=1.,m=M(24,.5,.95),brow=.4,tilt=-.05),blip=dict(yaw=.15,hl=(-60.,-150.),hr=(60.,-150.),kl='offen',kr='offen',al=-2.,ar=-1.1,bl=-1,br=1,m=M(16,.6,.9)),mag=dict(yaw=-.1,hr=(52.,-205.),kr='platt',ar=-1.9,br=1,m=M(20,0,0,sh=1),tilt=.12,brow=.5,hl=(-40.,-60.)))[w];q=dict(q,**E(0.,.0,.0));q.update(e);return P(w,SFX[w],SFY,**q)
def couch(c,t,Q,x=560.,y=None,rot=0.,s=1.,over=None,live=False,under=None):
    y=FY-30 if y is None else y;c.save();c.translate(x,y);c.rotate(rot*57.3);c.scale(s,s);c.translate(-560,-(FY-30));under and under(c);sofa(c)
    for w in EW: (go if live else lambda c_,w_,q_,t_:hero(c_,w_,q_,7.,t_))(c,w,Q[w](t) if callable(Q[w]) else Q[w],t)
    sofa(c,False);over and over(c);c.restore()
def frz(t,e=lambda w,t:{}): return {w:FZ(w,**e(w,t)) for w in EW}
def look(px,py,**k): return lambda w,t:dict(px=px,py=py,**k)
def path(t,K): return tuple(Ch(*[(f,v[i],d,e) for f,v,d,e in K])(t) for i in(0,1))
def doorway(c,u,cl='#FFE9A8'):
    if u<=.02: return
    x,y,w,h=-332.,FY-640,224.,524.;R_(c,x,y,w,h,cl);k=w*(1-u);Pg(c,[(x,y),(x+k*.9+8,y+26*u),(x+k*.9+8,y+h+34*u),(x,y+h)],'#E57F3C');ln(c,[(x+k*.9+8,y+26*u),(x+k*.9+8,y+h+34*u)],6)
STK=[(1310,610),(1268,540),(1150,500),(1010,560),(880,640),(770,610),(668,656),(560,600),(455,650),(350,610),(262,664),(170,590),(60,520)]
SPK=spline([(float(a),float(b)) for a,b in STK],20.)
def wisp(c,t,a,b): n=len(SPK);i0,i1=int(n*max(0,a)),int(n*min(1,b));i1-i0>3 and fume(c,[tuple(map(float,p)) for p in SPK[i0:i1]],t)
def bagfly(c,t,R=1.):
    for i in range(2): a=t*(.36+.09*i)+i*3;fly(c,BGX+170*cos(a)*R,BGY-250+70*sin(a*1.7)+i*30,t)
def steam(c,t,n=3,x=BGX,y=BGY-290):
    for i in range(n): u=((t*.022+i/float(n))%1.);xx=x-60+i*60;fume(c,[(xx+18*sin(j*.9+i),y+60-u*170-j*20) for j in range(7)],t,12*(1-u)+2,.7*(1-u))
def note(c,x,y,s=1.): c.save();c.translate(x,y);c.scale(s,s);[F(c,ell(k*17,0,10,8,-.4),'#FFFFFF') for k in(-1,1)];ln(c,[(-9,-2),(-9,-42),(26,-48),(26,-4)],6,'#FFFFFF');c.restore()
def heart(c,x,y,s,cl='#FF4F7B'): F(c,blob([(x,y+22*s,0),(x-24*s,y),(x-18*s,y-18*s),(x,y-8*s,0),(x+18*s,y-18*s),(x+24*s,y)]),cl)
def bird(c,x,y,s=1.,f=1,t=0,cl='#8FA6D8',cd='#6C82B8',o=0.):
    c.save();c.translate(x,y);c.scale(s*f,s);G=Pic(c,5.5,(.8,1.),INK);[ln(c,[(k*8,-8),(k*8+2,0)],4,'#FF9A3C') for k in(-1,1)];G.group([(blob([(-58,-34,0),(-30,-46),(0,-54),(22,-78),(44,-70),(44,-44),(26,-14),(-10,-6),(-36,-20)]),cl)],[(blob([(-60,-20,0),(0,-22),(50,-40,0),(50,10,0),(-60,10,0)]),cd)]);G.group([(poly([(42,-66),(62,-58-6*o),(42,-54)]),'#FFB02E')],lw=4);o and G.group([(poly([(42,-56),(58,-48+4*o),(40,-50)]),'#FFB02E')],lw=4);F(c,ell(30,-64,6,7),WHI);F(c,ell(32,-64,3,3.6),INK);c.restore()
BASE=(.92,700.,570.)
# ------------------------------------------------------------------ it smells
def sA(t):
    y=lambda a,b:Ch((0,a,1,'hold'),(PULLB,b,16,'soft'))(t);k,cx,cy=y(1.9,BASE[0]),y(BGX,BASE[1]),y(720.,BASE[2]);sq=Ch((0,1.,1,'hold'),(BURP-6,.90,5,'soft'),(BURP,1.10,3,'snap'),(BURP+4,1.,7,'pop'))(t)
    def f(c):
        flatbg(c,'all',ALLP,'tag');couch(c,t,{w:P(w,SFX[w],SFY,yaw=.6,lid=(.42,.42),px=.5+.3*sin(t*.2),py=-.2,m=M(18,0,-.1)) for w in EW},live=True);sh(c,BGX,BGY,170);sack(c,BGX,BGY,dict(sq=sq),t);t>8 and steam(c,t);bagfly(c,t);t>=FUM and wisp(c,t,-.1+(t-FUM)*.009-.10,(t-FUM)*.013)
        if BURP<=t<BURP+14: u=(t-BURP)/14.;[F(c,ell(BGX+cos(a)*(30+130*u),BGY-300+sin(a)*(16+60*u)-60*u,34*(1-u)+4,28*(1-u)+4),'#A6D64A',.85) for a in np.arange(0,6.2,.8)]
    return pic(f,mtx(k,cx,cy))
def sB(t):
    """one after the other"""
    N_=dict(mag=N4[0],blip=N4[1],paw=N4[2],gus=N4[3]);cx=Ch((B,780.,1,'hold'),(N4[1]+4,460.,24,'soft'))(t)
    def Q(w):
        n=N_[w];x=SFX[w];hn=dict(gus=(24.,-140.),blip=(10.,-134.),paw=(-8.,-140.),mag=(14.,-134.))[w];side='hr' if w!='paw' else 'hl'
        return Ch((B,P(w,x,SFY,yaw=.6,lid=(.42,.42),px=.6,py=-.1,m=M(18,0,-.1)),1,'hold'),(n-4,P(w,x,SFY,yaw=.6,lid=(.2,.2),px=.8,py=.2,m=M(12,0,0),h=(8,-10),brow=.6),3,'soft'),(n,P(w,x,SFY,yaw=.1,lid=(0.,0.),px=0.,py=0.,pr=.6,eye=1.12,m=M(10,.8,-1.),h=(0,-14),sq=1.12,brow=1.2),3,'pop'),(n+5,P(w,x,SFY,yaw=.1,lid=(.45,.45),px=.6,py=.2,m=M(14,0,-1.),h=(-4,4),brow=.5,ang=-.6,wea='regen',rain=.6,**{side:hn,'k'+side[1]:'griff','a'+side[1]:(-2.2 if side=='hr' else -.9),'b'+side[1]:(1 if side=='hr' else -1)}),4,'pop'))(t)
    def f(c): flatbg(c,'all',ALLP,'tag');couch(c,t,{w:Q(w) for w in EW},live=True);wisp(c,t,-.05+(t-B)*.013,.30+(t-B)*.016)
    return pic(f,mtx(1.62,cx,610))
def KN(w,**k):
    """not me"""
    return P(w,SFX[w],SFY,**dict(dict(gus=dict(yaw=.6,px=.8,py=0.,hr=(70.,-112.),kr='zeig',ar=0.,br=-1,m=M(14,0,-.6),ang=.5,wea='blitz'),paw=dict(yaw=.3,px=.7,py=.1,hr=(112.,-150.),kr='zeig',ar=.05,br=-1,hl=(-66.,-118.),kl='zeig',al=pi,bl=1,m=M(22,.5,-.6),ang=.7),blip=dict(yaw=-.2,px=-.6,py=0.,hl=(-66.,-112.),kl='zeig',al=pi,bl=1,hr=(66.,-106.),kr='zeig',ar=0.,br=-1,m=M(14,.5,-.6)),mag=dict(yaw=-.5,px=-.8,py=0.,hl=(-76.,-116.),kl='zeig',al=pi,bl=1,m=M(18,0,-.8),ang=.5))[w],**k))
def sC(t):
    k=Ch((C,1.25,1,'hold'),(PT,1.45,5,'pop'))(t);cx=Ch((C,640.,1,'hold'),(PT,560.,5,'pop'))(t)
    def f(c):
        flatbg(c,'all',ALLP,'tag');Q={w:Ch((C,P(w,SFX[w],SFY,yaw=.8,lid=(.1,.1),px=1.,py=.1,brow=.5,m=M(12,0,-.5)),1,'hold'),(C+8,P(w,SFX[w],SFY,yaw=.0 if w in('blip','paw') else (.6 if w=='gus' else -.6),lid=(.3,.3),px=dict(gus=.9,paw=-.8,blip=.8,mag=-.9)[w],py=0.,brow=.0,m=M(12,0,-.3)),4,'soft'),(PT,KN(w),3,'snap'))(t) for w in EW}
        if t>=PT+3:
            for w in EW: j=2.4*sin(t*2.3+WI[w]*2);Q[w]['h']=(Q[w]['h'][0]+j,Q[w]['h'][1])
        couch(c,t,Q,live=True);sack(c,BGX,BGY,{},t);steam(c,t);bagfly(c,t)
        if PT<=t<PT+5: [star(c,x,SFY-112,44*(1-(t-PT)/6.),.3) for x in(350,560,770)]
    return pic(f,mtx(k,cx,620,shk(t,((PT,9),))))
def CNT(w,t,a,b,d,e):
    """three, two, one"""
    n='drei' if t<b else 'zwei' if t<d else 'zeig' if t<e else 'faust';po=max(0,1-min([abs(t-x) for x in(a,b,d,e) if t>=x] or [9])/4.)
    if w=='paw': return P(w,SFX[w],SFY,yaw=.1,lid=(.3,.3),ang=.4,px=.0,py=.0,m=M(16,0,-.2),hr=(74.,-250.-12*po),kr=n,ar=-pi/2,br=1,big=1.18+.1*po,h=(0,6*po))
    return P(w,SFX[w],SFY,yaw=dict(gus=.6,blip=-.5,mag=-.6)[w],px=dict(gus=.8,blip=-.7,mag=-.9)[w],py=-.5,lid=(.05,.05),brow=.5,m=M(10,0,-.2),h=(0,4*po))
def flash(c,t,f0):
    if f0<=t<f0+3: F(c,rrect(-3000,-3000,9000,9000,0),'#FFFFFF',(.62,.34,.14)[t-f0])
def sD(t):
    k=Ch((D,1.35,1,'hold'),(D1,1.55,10,'soft'))(t)
    def f(c): flatbg(c,'all',ALLP,'tag');couch(c,t,{w:Ch((D,KN(w),1,'hold'),(D+3,CNT(w,t,D3,D2_,D1,FR1-2),5,'pop'))(t) if t<D+9 else CNT(w,t,D3,D2_,D1,FR1-2) for w in EW},live=True)
    return pic(f,mtx(k,530,590))
FX_,FY2=882.,664.                           # where a fly sits on somebody
def flyA(t): return path(t,((E1,(BGX-60,BGY-300),1,'hold'),(E1+3,(1050.,480.),8,'soft'),(E1+11,(FX_,FY2),6,'soft')))
def sE(t):
    e=lambda w,t:dict(px=clamp((flyA(t)[0]-SFX[w])/220.,-1,1) if w!='mag' or t<FLYON else .12,py=clamp((flyA(t)[1]-650)/160.,-1,1) if w!='mag' or t<FLYON else .1)
    Q=frz(t,e)
    if t<E2:
        def f(c): flatbg(c,'all',ALLP,'tag');couch(c,t,Q);sack(c,BGX,BGY,{},t);steam(c,t);fly(c,*flyA(t),t,1.2,t>=FLYON);flash(c,t,FR1)
        return pic(f,mtx(1.12,640,600))
    tr=min(1.,(t-E2)/18.);x_=FX_+9*sin((t-E2)*.35);s=dict(px=(x_-874)/20.,py=.2,pr=.55,lid=(0.,0.),sweat=clamp((t-E2-6)/14.)*.9,brow=.9,h=(1.8*tr*sin(t*2.6),0))
    if t>=SWAT-2: u=clamp((t-SWAT+2)/2.);s.update(hr=(lerp(52,16,u),lerp(-205,-150,u)),kr='platt',ar=lerp(-1.9,-2.6,u),ex='>' if t>=SWAT else '',m=M(18,.9,-1.),sq=.88 if t>=SWAT else 1.,sweat=0.)
    Q['mag'].update(s)
    def f(c):
        flatbg(c,'all',ALLP,'tag');couch(c,t,Q);t<SWAT and fly(c,x_,FY2-2,t,1.5,True)
        if t>=SWAT: star(c,880,650,90*(1-(t-SWAT)/7.),.2,'#FFE95C');fly(c,900+(t-SWAT)*26,600-(t-SWAT)*30,t,1.5)
    return pic(f,mtx(2.5,850,650,shk(t,((SWAT,16),))))
def sF(t):
    """that was moving"""
    def Q(w):
        if w=='mag': return Ch((F1,P(w,SFX[w],SFY,yaw=-.2,hr=(16.,-150.),kr='platt',ar=-2.6,br=1,lid=(0.,0.),pr=.6,px=-.5,py=0.,m=M(12,0,-.8),brow=1.),1,'hold'),(BEG,P(w,SFX[w],SFY,yaw=-.5,hl=(-20.,-128.),hr=(20.,-128.),kl='flach',kr='flach',al=-1.4,ar=-1.75,bl=1,br=-1,lid=(.05,.05),px=-.7,py=-.4,m=M(20,0,1.),brow=1.,pr=1.2),5,'pop'))(t)
        n=dict(gus=GOT,paw=GOT+1,blip=GOT+2)[w];L_=dict(gus=dict(yaw=.8,px=1.,hr=(72.,-116.),kr='zeig',ar=0.,br=-1,m=M(16,.8,1.),wea='sonne'),paw=dict(yaw=.7,px=1.,hr=(118.,-150.),kr='zeig',ar=0.,br=-1,m=M(28,.9,1.),ang=.3),blip=dict(yaw=.7,px=1.,hr=(70.,-112.),kr='zeig',ar=0.,br=-1,m=M(18,.8,1.)))[w]
        q=Ch((F1,FZ(w,px=.9,py=0.),1,'hold'),(n,P(w,SFX[w],SFY,**L_),3,'snap'),(BEG+6,P(w,SFX[w],SFY,**dict(L_,kr='ruhe',ar=None,hr=(48.,-60.) if w!='paw' else (100.,-70.),lid=(.45,.45),m=M(14,0,-.3),wea='wolke',px=.8,py=0.)),6,'soft'))(t)
        if n+3<=t<BEG+4: q['h']=(q['h'][0],q['h'][1]-7*abs(sin(t*.9+WI[w])));q['lid']=(1.,1.) if (t//3+WI[w])%3==0 else (.0,.0)
        if t>=BEG+6 and w=='mag': pass
        return q
    k=Ch((F1,1.12,1,'hold'),(BEG,1.4,7,'soft'))(t)
    def f(c): flatbg(c,'all',ALLP,'tag');couch(c,t,{w:Q(w) for w in EW},live=True);sack(c,BGX,BGY,{},t);steam(c,t);t<BEG and [star(c,x,SFY-120,40*(1-(t-GOT)/5.),.3,'#FFE95C') for x in(960,) if GOT<=t<GOT+5]
    return pic(f,mtx(k,lerp(640,700,sm(BEG,BEG+7,t)),600))
def sG(t):
    def f(c): flatbg(c,'all',ALLP,'tag');couch(c,t,{w:CNT(w,t,G3,G2,G0,FR2-2) for w in EW},live=True)
    return pic(f,mtx(2.1,520,560))
# ------------------------------------------------------------------ and nobody does
HOUR=lambda t:'tag' if t<DUSK or t>=1000 else 'abend' if t<NIGHT else 'nacht'
TINT=dict(tag=None,abend='#FFC79E',nacht='#8088D8')
def spi(t): return path(t,((I1,(380.,-60.),1,'hold'),(I1+1,(350.,560.),9,'soft'),(I1+12,(560.,590.),7,'soft'),(I1+22,(620.,-80.),10,'soft')))
WEBA,WEBB=(316.,664.),(520.,590.)
def sH(t):
    k=Ch((H1,1.16,1,'hold'),(H1+1,1.05,4,'pop'),(I1,BASE[0],20,'soft'))(t)
    def f(c):
        h=HOUR(t);flatbg(c,'all',ALLP,h);Q=frz(t,look(.95*cos(t*.13) if t>=I1 else (.9 if (t-H1)//8%2 else -.9),.0));t>=I1+12 and None;couch(c,t,Q);t>=I1+14 and web(c,WEBA,WEBB,sm(I1+14,I1+22,t)+.01);sack(c,BGX,BGY,{},t);steam(c,t);bagfly(c,t)
        if t>=I1: x,y=spi(t);ln(c,[(x,-400),(x,y)],2.4,'#FFFFFF',.8);spider(c,x,y,t)
        TINT[h] and MUL(c,TINT[h]);flash(c,t,FR2)
    return pic(f,mtx(k,lerp(600,BASE[1],sm(I1,I1+20,t)),lerp(600,BASE[2],sm(I1,I1+20,t))))
def sI(t):
    """only the eyes are allowed"""
    u=(t-EYS)/float(J1-EYS);fx=lerp(1010,110,u);fy=596+26*sin(t*.45)
    def f(c): flatbg(c,'all',ALLP,'nacht');couch(c,t,{w:FZ(w,px=clamp((fx-SFX[w])/90.,-1,1),py=clamp((fy-655)/90.,-1,1)) for w in EW});web(c,WEBA,WEBB);MUL(c,TINT['nacht']);fly(c,fx,fy,t,1.6)
    return pic(f,mtx(2.0,lerp(760,360,EASE['soft'](u)),640))
def R_ch(*K): return Ch(*K)
def walkr(t,x0,x1,a,b,y=FY+70,st=5.,tip=True,**k):
    u=clamp((t-a)/float(b-a));d=1 if x1>x0 else -1;x=lerp(x0,x1,u);ph=(t-a)/st*pi*(0<u<1);q=dict(at=(x,y),face=d,b=(4,-10*abs(sin(ph))),fl=(-24+34*cos(ph),-34*max(0,sin(ph)),.3*sin(ph)),fr=(26-34*cos(ph),-34*max(0,-sin(ph)),-.3*sin(ph)),hl=(-20,-150),hr=(54,-150),kl='ruhe',kr='ruhe',al=1.2,ar=1.2,bl=1,br=1,h=(8,8),m=M(14,0,.7),lid=.3,px=.6);q.update(k);return q
def sJ(t):
    """at night, somebody with a sack"""
    do=sm(DOPEN,DOPEN+6,t)*(1-.0);k=Ch((J1,.92,1,'hold'),(SEEN,1.15,10,'soft'),(POKE-6,1.7,8,'soft'),(GRIN,1.45,6,'soft'))(t);cx=Ch((J1,352.,1,'hold'),(SEEN,240.,10,'soft'),(POKE-8,300.,8,'soft'))(t);cy=Ch((J1,570.,1,'hold'),(SEEN,640.,10,'soft'),(POKE-8,620.,8,'soft'))(t)
    if t<SEEN: q=walkr(t,-230,40,RIN,SEEN-2,y=lerp(FY-60,FY+90,clamp((t-RIN)/18.)),st=6.5,px=.7*cos((t-RIN)*.2))
    else:
        X=40.;X2=140.;fro=dict(at=(X,FY+90),face=1,yaw=.5,px=.7,py=-.2,lid=0.,pr=.55,brow=1.,hl=(-66.,-200.),hr=(66.,-200.),kl='offen',kr='offen',bl=-1,br=1,m=M(12,.5,-.8),tail=1.)
        q=Ch((SEEN,fro,1,'hold'),(WAVE-6,dict(at=(X,FY+90),face=1,yaw=.6,px=.8,py=-.2,lid=.3,pr=1.,brow=.2,hl=(-40.,-80.),hr=(66.,-160.),kl='ruhe',kr='ruhe',bl=1,br=1,m=M(12,0,-.3),tail=0.),6,'soft'),(WAVE,dict(at=(X,FY+90),face=1,yaw=.6,px=.9,py=-.3,lid=.0,pr=1.,brow=.6,hl=(-40.,-80.),hr=(78.,-214.),kl='ruhe',kr='offen',bl=1,br=1,m=M(12,0,.2),tail=0.),4,'pop'),(POKE-8,dict(at=(X2,690.),face=1,yaw=.6,px=.9,py=-.5,lid=.2,pr=1.,brow=.4,h=(16.,0.),hl=(-40.,-80.),hr=(76.,-100.),kl='ruhe',kr='zeig',ar=.3,bl=1,br=1,m=M(10,0,.3),tail=0.),7,'soft'),(POKE,dict(at=(X2,690.),face=1,yaw=.6,px=.9,py=-.5,lid=.2,pr=1.,brow=.4,h=(20.,0.),hl=(-40.,-80.),hr=(104.,-62.),kl='ruhe',kr='zeig',ar=.45,bl=1,br=1,m=M(10,0,.3),tail=0.),2,'snap'),(POKE+5,dict(at=(X2,690.),face=1,yaw=.6,px=.9,py=-.5,lid=.0,pr=1.,brow=.8,h=(4.,0.),hl=(-40.,-80.),hr=(76.,-110.),kl='ruhe',kr='zeig',ar=0.,bl=1,br=1,m=M(16,.4,.8),tail=.4),5,'pop'),(GRIN,dict(at=(X2,690.),face=1,yaw=-.1,px=-.1,py=.0,lid=.3,pr=1.,ang=.6,brow=.4,h=(0.,0.),hl=(-14.,-118.),hr=(14.,-118.),kl='griff',kr='griff',bl=1,br=-1,m=M(30,0,1.6),tail=.8),6,'pop'))(t)
        if WAVE<=t<WAVE+10: q['hr']=(78+22*sin((t-WAVE)*1.2),-214)
        if POKE-8<=t<POKE-1: u_=(t-POKE+8)/7.;q['at']=(q['at'][0],q['at'][1]-110*4*u_*(1-u_))
        if t>=GRIN+4: q['hl']=(-14,-118+4*sin(t*1.6));q['hr']=(14,-118-4*sin(t*1.6))
    ex=q['at'][0];pk=POKE<=t<POKE+4
    def e(w,t):
        d=dict(px=clamp((ex-SFX[w])/260.,-1,1),py=.1)
        if t>=GRIN: d.update(px=dict(gus=.9,paw=-.8,blip=-.9,mag=-.9)[w])
        if w=='gus' and pk: d.update(sq=.93,pr=.5)
        if w=='gus' and t>=POKE: d.update(px=0.,py=.4)
        return d
    def f(c):
        flatbg(c,'all',ALLP,'nacht');couch(c,t,frz(t,e));web(c,WEBA,WEBB);sack(c,BGX,BGY,{},t);MUL(c,TINT['nacht']);doorway(c,do);do>.1 and Pg(c,[(-332,FY-118),(-108,FY-118),(420,1500),(-260,1500)],'#FFE9A8',.22*do);t<POKE-8 and sh(c,ex,q['at'][1],70);t>=RIN and ratz(c,q,t)
        if pk: star(c,276,SFY-158,40*(1-(t-POKE)/5.),.2)
    return pic(f,mtx(k,cx,cy))
# ------------------------------------------------------------------ everything
STG=((KL,'lamp',(1090,420)),(KP,'pic',(470,170)),(KS,'cup',(1950,300)),(KS,'sink',(2350,700)),(KF,'fridge',(3200,480)),(KW,'win',(1455,240)))
def sK(t):
    have=[p for p in ALLP if not any(n==p and t>=f for f,n,_ in STG)];have=[p for p in have if not(p=='paper' and t>=KB) and not(p=='floor' and t>=KE)];nm=''.join(p[0:2] for p in have);n=sum(1 for f in(KL,KP,KS,KF,KT+13,KW,) if t>=f)
    # the paper comes off from the right, the floor from the left
    XP=lerp(3700,-700,clamp((t-KT)/14.)) if KT<=t<KB else None;XF=lerp(-700,3700,clamp((t-KB)/12.)) if KB<=t<KE else None
    def f(c):
        flatbg(c,nm,tuple(have),'nacht')
        if XP is not None: c.save();c.clipRect(skia.Rect.MakeLTRB(XP,-500,4000,1700));flatbg(c,'nop',('floor',),'nacht');c.restore()
        if XF is not None: c.save();c.clipRect(skia.Rect.MakeLTRB(-900,-500,XF,1700));flatbg(c,'bare',(),'nacht');c.restore()
        couch(c,t,frz(t,lambda w,t:dict(px=clamp((HX-SFX[w])/500.,-1,1),py=-.1)));web(c,WEBA,WEBB);sack(c,BGX,BGY,{},t);MUL(c,TINT['nacht'],.75);n and loot(c,-80,FY+140,n,1.15)
        for f_,nn,(x,y) in STG:
            if f_-1<=t<f_+8: (puffs(c,x,y,(t-f_+1)/9.,10,170.,'#FFF6E6',.8),puffs(c,x,y,(t-f_+1)/9.,6,80.,'#FFF6E6',.8))
        if XP is not None: G=Pic(c,9,(1,1.4),INK);G.group([(rrect(XP-60,-60,110,FY-60,40),'#8DB9A0')],[(rrect(XP,-80,60,FY,0),'#7CA891')]);ratz(c,dict(walkr(t,3700,-700,KT,KT+14,FY+60,2.),hl=(20,-230),hr=(60,-160),kl='griff',kr='griff',bl=-1,br=1,s=1.5),t)
        elif XF is not None: G=Pic(c,9,(1,1.4),INK);[G.group([(rrect(XF-20-i*34,FY-250+i*50,560,30,6),'#C79E68')]) for i in range(5)];ratz(c,dict(walkr(t,-700,3700,KB,KB+12,FY+80,2.),hl=(-30,-190),hr=(60,-190),kl='offen',kr='offen',bl=-1,br=1,s=1.5),t)
        else: # you hardly see him
            i=[j for j,(f_,_,_) in enumerate(STG) if t>=f_-3];x0,y0=(STG[i[-1]][2] if i else (240,700));[ratz(c,dict(walkr(t,HX-100,HX,0,1,FY+80),at=(HX,FY+80),fl=(-40+50*sin(t*1.9),-30,0),fr=(40-50*sin(t*1.9),-20,0),s=1.5,face=1 if HV>=0 else -1),t)];[R_(c,HX-HV*.8 if HV>0 else HX,FY-90+j*46,abs(HV)*.8,10,'#FFFFFF',5,.5) for j in range(4) if abs(HV)>30]
    K=[(K1,120.,1,'hold')]+[(f_-6,float(x),6,'soft') for f_,x in((KL,1090),(KP,470),(KS,2150),(KF,3200),(KW,1455))]+[(KT-6,3700.,6,'soft')];hx=Ch(*K);HX=hx(t);HV=hx(t)-hx(t-1);XP is not None and (HX:=XP) ;XF is not None and (HX:=XF)
    kx_=lambda s:754+(clamp((hx(s) if s<KT else (lerp(3700,-700,clamp((s-KT)/14.)) if s<KB else lerp(-700,3700,clamp((s-KB)/12.))))/4400.+.16)*1592);return pic(f,mtx(.66,sum(kx_(t+d) for d in(-3,-2,-1,0,1))/5.,450,shk(t,((KB+11,12),))))
def sL(t):
    """not that one"""
    if t>=SIGH:
        def f(c): flatbg(c,'bare',(),'nacht');couch(c,t,{w:FZ(w,**Ch((SIGH,dict(px=1.,py=-.1,lid=(0.,0.),brow=.9),1,'hold'),(SIGH+6,dict(px=.5,py=.6,lid=(.45,.45),brow=-.1),6,'soft'))(t)) for w in EW});web(c,WEBA,WEBB);MUL(c,TINT['nacht'],.7)
        return pic(f,mtx(1.75,570,630))
    X=1130.;q=Ch((L1,dict(at=(X,FY+70),face=1,yaw=.6,px=.9,py=0.,lid=0.,brow=.5,hl=(-50.,-120.),hr=(70.,-150.),kl='ruhe',kr='offen',br=1,m=M(20,.3,1.),green=0.,puff=0.,h=(0.,0.),b=(0.,0.),pr=1.,ang=0.),1,'hold'),(SNF,dict(at=(X,FY+70),face=1,yaw=.7,px=.9,py=.2,lid=.3,brow=.2,hl=(-50.,-120.),hr=(90.,-160.),kl='ruhe',kr='offen',br=1,m=M(8,0,0.),green=0.,puff=0.,h=(22.,-4.),b=(8.,0.),pr=1.,ang=0.),4,'soft'),(GRN,dict(at=(X-20,FY+70),face=1,yaw=.1,px=.0,py=0.,lid=0.,brow=1.2,hl=(-50.,-120.),hr=(16.,-160.),kl='ruhe',kr='griff',br=1,m=M(7,0,-1.),green=1.,puff=1.,h=(-10.,-8.),b=(-6.,0.),pr=.5,ang=0.),5,'pop'),(PAT-6,dict(at=(X-10,FY+70),face=1,yaw=.6,px=.8,py=.2,lid=.4,brow=.2,hl=(10.,-166.),hr=(78.,-150.),kl='griff',kr='flach',br=1,m=M(9,0,-.6),green=.9,puff=.6,h=(-6.,0.),b=(0.,0.),pr=1.,ang=-.4),6,'soft'))(t)
    if t>=PAT: q['hr']=(80,-150+16*abs(sin((t-PAT)*.55)));q['kr']='flach'
    if t>=TIP: q=walkr(t,X-10,900,TIP,TIP+16,FY+70,4.,green=.8,hl=(10,-166),kl='griff')
    e=lambda w,t:dict(px=.95,py=.0,brow=Ch((L1,.4,1,'hold'),(SNF,1.1,4,'pop'))(t),pr=1.15)
    def f(c):
        flatbg(c,'bare',(),'nacht');couch(c,t,frz(t,e));sack(c,BGX,BGY,dict(sq=1.+(.03*sin((t-PAT)*1.1) if PAT<=t<TIP else 0)),t);MUL(c,TINT['nacht'],.7);steam(c,t,4);bagfly(c,t);sh(c,q['at'][0],q['at'][1],70);ratz(c,q,t)
        if SNF<=t<GRN+4: fume(c,[(BGX-20-i*16,BGY-250+10*sin(i*.7+t*.5)-i*1.5) for i in range(1+int(9*clamp((t-SNF)/6.)))],t,16)
    k=Ch((L1,1.2,1,'hold'),(GRN,1.75,6,'pop'),(PAT-4,1.35,8,'soft'))(t);return pic(f,mtx(k,Ch((L1,1060.,1,'hold'),(GRN,1150.,6,'pop'))(t),Ch((L1,680.,1,'hold'),(GRN,740.,6,'pop'),(PAT-4,700.,8,'soft'))(t)))
def sM(t):
    dx=-Ch((M1,0.,1,'hold'),(PSH,60.,5,'soft'),(PSH+5,1700.,GONEM-PSH-5,'fall'))(t)
    def f(c):
        flatbg(c,'bare',(),'nacht');sack(c,BGX,BGY,{},t);couch(c,t,frz(t,lambda w,t:dict(px=.9,py=.1)),x=560+dx,over=lambda c_:web(c_,WEBA,WEBB));steam(c,t);MUL(c,TINT['nacht'],.7);doorway(c,1.) if 560+dx>420 or 560+dx<-900 else None;ph=t*.8;ratz(c,dict(at=(1090+dx,FY+50),face=-1,b=(20,0),h=(18,14),hl=(64,-150),hr=(70,-120),kl='flach',kr='flach',al=0.,ar=0.,bl=-1,br=1,fl=(-70+26*sin(ph),0,0),fr=(-20-26*sin(ph),0,0),lid=.4,ang=.4,m=M(14,0,-.4),yaw=.6,px=.7),t);bagfly(c,t)
    return pic(f,mtx(.92,700,570))
# ------------------------------------------------------------------ out there
OA=[[(-60,110),(-150,250),(-260,220),(-330,100)],[(60,110),(150,250),(280,230),(360,90)],[(-100,90),(-280,100),(-380,-60),(-330,-200)],[(-30,120),(-60,300),(-180,330),(-300,320)],[(30,120),(70,300),(190,340),(320,310)],[(-90,60),(-240,-20),(-300,-140),(-430,-200)],[(90,60),(240,-20),(300,-140),(430,-200)]]
def claw(c,y,part):
    """from above, over the back of the sofa, between the heads"""
    G=Pic(c,13,(1.4,1.8),INK)
    if part=='back': G.group([(blob([(330,-330+y),(300,-480+y),(400,-640+y),(440,-1000+y),(440,-2600+y,0),(720,-2600+y,0),(720,-1000+y),(750,-640+y),(830,-480+y),(800,-330+y),(560,-270+y)]),BB)],[(blob([(640,-2600+y,0),(640,-900+y),(700,-560+y),(660,-260+y,0),(900,-260+y,0),(900,-2600+y,0)]),BBD),(ell(480,-470+y,70,50),BBL)])
    else:
        for x in(352,560,768): G.group([(tube([(x,-400+y),(x,-270+y),(x,-196+y)],[44,40,34]),BB)],[(tube([(x+16,-400+y),(x+16,-270+y),(x+14,-190+y)],[26,22,18]),BBD)]);G.group([(ell(x,-182+y,19,22),'#FFF6E6')],lw=8)
def sN(t):
    v=20.;xc=950+v*(min(t,RUNR)-N1);yb=FY+190;th=shk(t,((TH1,16),(TH2,26),(TH3,38)));hop=sum(max(0,sin((t-f)/7.*pi))*a if f<=t<f+7 else 0 for f,a in((TH1,16),(TH2,30),(TH3,44)));lift=max(0,t-LFT)**1.7*9;cx=xc+80;ph=t*.55 if t<RUNR else RUNR*.55;hy_=Ch((HAN,-1500.,1,'hold'),(HAN+1,-60.,8,'soft'))(t)-lift
    e=lambda w,t:(dict(px=clamp((1900-xc-SFX[w]+560)/600.,-1,1),py=-.8) if OCT<=t<PIG+6 else dict(px=.1,py=-.95,pr=.7) if t>=TH2 else dict(px=.8,py=0.))
    rx=xc+690
    def rq():
        if t<TH1: q=dict(at=(rx,yb+4),b=(14,-6*abs(sin(ph))),h=(12,10),fl=(-30+34*cos(ph),-20*max(0,sin(ph)),0),fr=(24-34*cos(ph),-20*max(0,-sin(ph)),0),hl=(-60,-112),hr=(-50,-96),kl='griff',kr='griff',al=pi,ar=pi,lid=.35,px=.7,m=M(14,0,.9));return q
        if t<RUNR: return dict(at=(rx,yb+4-hop*.6),yaw=-.3 if t<LKU else -.5,px=-.4,py=-.9 if t>=LKU else 0.,pr=.6,brow=1.1,hl=(-60,-112),hr=(20,-160),kl='griff',kr='ruhe',m=M(12,.7,-.8))
        return dict(walkr(t,rx,rx+1500,RUNR,RUNR+26,yb+4,2.6),lid=0.,pr=.6,brow=1.1,hl=(-70,-210),hr=(60,-210),kl='offen',kr='offen',bl=-1,br=1,al=None,ar=None,m=M(18,1.,-.6))
    q=rq();shw=sm(TH2,RUNR+4,t)
    def f(c):
        town(c);wv=.5*sin(t*.5);A_=[list(map(tuple,a)) for a in OA];A_[6]=[(90,60),(230,-40),(290+20*wv,-170),(360+90*wv,-300)];A_[5]=[(-90,60),(-230,-40),(-290-20*wv,-170),(-360+90*wv,-300)];octo(c,dict(at=(1900,250),s=.62,A=A_,px=.2,py=.6,m=M(46,.8 if t<PIG+14 else 0.,1. if t<PIG+14 else -.8),brow=.6 if t<PIG+14 else -.4,lid=0. if t<PIG+14 else .3,front=4),9.,t)
        shw>.02 and F(c,ell(xc,yb-10,1500*shw,300*shw),INK,.42)
        r_=lift>0
        if not r_: sh(c,xc,yb,480)
        if t<RUNR: ln(c,[(xc+400,yb-60-hop),(lerp(xc+400,rx,.5),yb-50),(rx-60,yb-108)],8,'#C9703C')
        c.save();c.translate(xc-560,yb-62-(FY-30));t>=HAN and claw(c,FY+hy_+60,'back');c.restore()
        c.save();c.translate(0,-hop-lift);karren(c,xc,yb-6,t,ph);couch(c,t,frz(t,e),x=xc,y=yb-62,over=lambda c_:(web(c_,WEBA,WEBB),t>=PIG and bird(c_,868 if t>=PIG+8 else lerp(1500,868,(t-PIG)/8.),548 if t>=PIG+8 else lerp(100,548,(t-PIG)/8.),1.,-1,t)));c.restore()
        c.save();c.translate(xc-560,yb-62-(FY-30));t>=HAN and claw(c,FY+hy_+60,'front');c.restore()
        if q: sh(c,q['at'][0],yb+4,70);t<RUNR and loot(c,q['at'][0]-26,q['at'][1]-168,6,.62);t>=RUNR and loot(c,q['at'][0]-26,q['at'][1]-168+6*sin(t*1.7),6,.62);ratz(c,q,t)
    return pic(f,mtx(.80,cx,510,th))
def houses(c,y,cl='#7E62C9',cd='#5E46A6',seed=2,x0=-600,x1=4600):
    R=random.Random(seed);x=x0
    while x<x1: w=R.choice((220,300,360));h=R.choice((160,240,320,400));R_(c,x,y-h,w,h+900,cl);R_(c,x+w-40,y-h,40,h+900,cd);R_(c,x-8,y-h-12,w+16,18,cd);[R_(c,x+26+i*62,y-h+30+j*70,34,40,'#FFE9A0' if (i+j*3+int(x))%4 else cd) for i in range(int((w-60)//62)) for j in range(int(h//70)+2)];x+=w+R.choice((10,30))
HLD=(1500.,240.)
def sO(t):
    """oh! dolls"""
    y=Ch((O1,900.,1,'hold'),(O1+1,0.,9,'soft'))(t);w_=4*sin(t*.9);k=Ch((O1,.42,1,'hold'),(O1+14,.52,16,'soft'))(t);bl=t%26 in(20,21)
    def f(c):
        R_(c,-3000,-3000,9000,2010,'#5AC8F2');town(c);babs(c,2560,60,dict(s=2.1,px=-.75,py=.35,m=M(84,.8,1.),brow=1.,yaw=-.4,drool=.4+.3*sin(t*.2),lid=0.,cheek=1.,tilt=.05*sin(t*.35)),t);X,Y=HLD[0],HLD[1]+y;fist(c,X+20,Y+240,.12,2.6,'back',1);couch(c,t,frz(t,look(.95,-.2,pr=.6,brow=1.1)),x=X,y=Y+w_,s=1.35,rot=-.05+.04*sin(t*.6),over=lambda c_:web(c_,WEBA,WEBB));fist(c,X+20,Y+240,.12,2.6,'front',1);fist(c,3420,700,-.5+.1*sin(t*.4),2.6,'all',-1,.7);houses(c,FY+330)
    return pic(f,mtx(k,2050,60,shk(t,((O1+8,10),))))
def dolls(c,w,x,y,s,rot,t,e,ang=0.,f=1,fs=1.):
    """somebody holds one of them round the middle"""
    c.save();c.translate(x,y);c.rotate(rot*57.3);fist(c,0,30*s,ang,.58*s*fs,'back',f,lw=9);c.save();c.scale(s,s);hero(c,w,dict(FZ(w,**e),at=(0.,75.)),7.,t);c.restore();fist(c,0,30*s,ang,.58*s*fs,'front',f,lw=9);c.restore()
def sP(t):
    if t<P2: # these two like each other
        u=EASE['fall'](clamp((t-P1-2)/float(KIS-P1-2)));d=lerp(640,190,u);d+=0 if t<KIS else 26*abs(sin((t-KIS)*.55));sm_=t>=KIS
        def f(c):
            burst(c,'#FFC2D6','#FFD3E2',t);babs(c,960,1000,dict(s=1.5,px=0.,py=.7,m=M(80,.0 if t<KIS else .5,1.2),brow=1.,cheek=1.,body=False,ex='zu' if sm_ and (t-KIS)%12>5 else ''),t);y=760.
            dolls(c,'gus',960-d,y,2.0,.06,t,dict(px=.9,py=0.,pr=.5,brow=1.2,lid=(0,0),wea='regen',m=M(9,.35,0)),0.,1);dolls(c,'paw',960+d+10,y+16,2.0,-.06,t,dict(px=-.9,py=0.,pr=.5,brow=1.2,m=M(24,.5,.95),hr=(96.,-226.)),0.,-1)
            if sm_: [heart(c,960+(i-2)*90+20*sin(t*.3+i),420-(t-KIS)*(9+2*i)-i%2*60,1.6+.3*(i%3)) for i in range(5)]
        return pic(f,mtx(1.,960,560,shk(t,((KIS,8),))))
    if t<P3: # there's tea
        pu=t>=POUR;bow=lambda c,x,y,cl:Pic(c,6,(1,1.3),INK).group([(blob([(x,y),(x-40,y-26,0),(x-44,y+24,0)]),cl),(blob([(x,y),(x+40,y-26,0),(x+44,y+24,0)]),cl),(ell(x,y,11,11),cl)])
        def f(c):
            burst(c,'#BFEAF7','#D3F3FC',t);babs(c,960,470,dict(s=1.3,px=-.2,py=.8,m=M(70,.6,1.),brow=1.,cheek=1.,tilt=.06*sin(t*.3)),t);G=Pic(c,9,(1,1.4),INK)
            for w,x in(('gus',330.),('paw',640.),('blip',1290.),('mag',1590.)):
                hero(c,w,dict(FZ(w,px=.0 if w!='mag' else -.2,py=-.8 if w=='mag' and pu else .3,pr=.6,brow=1.1),at=(x,950.),s=1.7),7.,t);hy=950-1.7*dict(gus=250,paw=236,blip=250,mag=290)[w];bow(c,x+(0 if w!='mag' else 0),hy+20 if w!='mag' else hy+90,('#FF4F7B','#FFE05C','#FF9AB5','#4BB8FF')[WI[w]])
            G.group([(rrect(140,900,1640,60,20),'#FFFDF6')],[(rrect(140,930,1640,40,0),'#DDE4F2')]);G.group([(rrect(880,950,160,300,10),'#B9A0E8')]);[(c.save(),c.translate(x,902),dish(c,'tasse',1.25,cl,'#A8573A',6.,1.),c.restore()) for x,cl in((470,'#FF9AB5'),(800,'#9BE0FF'),(1130,'#FFD66B'),(1440,'#8FE3B0'))]
            kx,ky=1400,330;tl=-.0+.62*sm(POUR-6,POUR,t);fist(c,kx-120,ky-30,2.6,1.2,'back',1);c.save();c.translate(kx,ky);c.rotate(tl*57.3);c.translate(0,60);dish(c,'kanne',2.5,'#FF6FA8','#A8573A',9.,1.);c.restore();fist(c,kx-120,ky-30,2.6,1.2,'front',1)
            if pu: x0,y0=kx+236,ky+66;F(c,tube([(x0,y0),(x0+10,y0+90),(1600,560)],[11,13,16]),'#B9742E');[F(c,ell(1600+cos(a+t*.8)*70,556+sin(a)*26,14,11),'#B9742E') for a in np.arange(0,6.2,.8)];F(c,tube([(1530,560),(1512,680),(1520,820)],[14,12,8]),'#B9742E',.9);F(c,tube([(1672,560),(1690,690),(1680,800)],[14,12,8]),'#B9742E',.9)
        return pic(f,mtx(1.,960,540))
    if t<P4: # this one tastes of iron
        su=14*sin((t-P3)*.9)
        def f(c):
            burst(c,'#FFE9A8','#FFF2C6',t);babs(c,1060,880,dict(s=1.75,px=-.35,py=.75,lid=.28,m=M(40,0,0.),brow=.2,cheek=1.,yaw=-.2,body=False),t);mx,my=1060-.2*60*1.75,880-80*1.75
            c.save();c.clipRect(skia.Rect.MakeLTRB(-100,-100,mx-4,1300));c.translate(mx+40+su,my+4);c.rotate(-86);hero(c,'mag',dict(FZ('mag',px=.2,py=.6,pr=.5,brow=1.2,lid=(0,0)),at=(0.,0.),s=1.9),7.,t);c.restore();G=Pic(c,11,(1.4,1.8),INK);G.group([(tube([(mx-2,my-100),(mx+30,my-60),(mx+30,my+60),(mx-2,my+100)],[17,22,22,17]),'#FF9AB5')]);[F(c,ell(mx-20-i*26,my+116+((t*7+i*40)%150),9,13),'#BFEFFF') for i in range(4)]
        return pic(f,mtx(1.,960,540))
    u=(t-P4)/float(Q1-P4);x=lerp(-300,2300,u);y=620-330*sin(u*pi)+90*sin(u*9)
    def f(c): grad_=R_(c,0,0,1920,1080,'#4BB8FF');R_(c,0,620,1920,460,'#8FD8FF');[[F(c,ell((x_-u*2600)%2600-300+a*s,y_+b*s,r*s,r*.6*s),'#FFFFFF') for a,b,r in((-100,10,64),(-20,-14,84),(70,-4,74),(140,14,46))] for x_,y_,s in((300,250,1.2),(1300,760,1.6),(2100,180,1.),(900,900,1.3))];[R_(c,x-700-i*70,y-40+i*50,420,12,'#FFFFFF',6,.8) for i in range(4)];dolls(c,'blip',x,y+60,1.7,1.2-1.2*u,t,dict(m=M(16,.9,-.6)),-.5,1)
    return pic(f,mtx(1.,960,540))
def sQ(t):
    """bedtime"""
    s_=sm(MOM,MOM+6,t);cr=t>=CRY;w=.12*sin((t-MOM)*.55);thr=clamp((t-THR)/9.)
    def f(c):
        R_(c,-3000,-3000,9000,2010,'#5AC8F2');town(c);q=dict(s=2.1,px=.5,py=-.9,yaw=.2,brow=.7,ang=-.5,m=M(50,0,-1.1),cheek=1.) if not cr else dict(s=2.1,ex='zu',m=M(110,1.3,-.8),brow=1.,ang=-.6,tear=1.,tilt=.07*sin(t*1.1),cheek=1.)
        if t<PUT: q=dict(s=2.1,px=.2,py=-.7,m=M(40,0,.2),brow=1.)
        X,Y=1500.,240.;v=max(0,t-THR);up=EASE['snap'](thr);babs(c,2360,60,q,t);X+=0;yy=Y+lerp(0,160,sm(THR-6,THR,t))-up*760;fist(c,X+20,yy+240,.12,2.6,'back',1);v<2 and couch(c,t,frz(t,look(.6,-.6,pr=.6,brow=1.1)),x=X,y=yy,s=1.35,over=lambda c_:web(c_,WEBA,WEBB));fist(c,X+20,yy+240,.12,2.6,'front',1,open_=.9*(v>=2));fist(c,3260,660-up*500,-.4,2.6,'all',-1,.7)
        if v>=2: z=v-2;couch(c,t,frz(t,look(0.,.9,pr=.5,brow=1.2)),x=X-z*60,y=yy-300-z*330,s=1.3*(1-.06*z),rot=-.25*z)
        houses(c,FY+330);MUL(c,'#8A86D8',.75*s_);G=Pic(c,16,(1.4,1.8),INK);px,py=lerp(4300,3150,s_)+260*w,lerp(-1700,-560,s_);G.group([(tube([(px+1400,py-900),(px+520,py-420),(px+120,py-60),(px-60,py+150)],[330,230,150,118]),'#5FB8A6')],[(tube([(px+1500,py-700),(px+640,py-300),(px+230,py+20),(px+60,py+230)],[240,160,100,80]),'#439686')]) if s_>0 else None;s_>0 and G.group([(ell(px-90,py+190,70,88,-.6),'#FF4F7B')])
        if cr: [R_(c,2360+k*300,-560+i*20,0,0,'#FFF') for k in(-1,1) for i in range(0)]
    return pic(f,mtx(.44,2050,-60,shk(t,((CRY,14),(CRY+5,14),(CRY+10,14)))))
def sR(t):
    u=(t-R1)/float(S1-R1);x=lerp(2300,-300,u);y=700-520*4*u*(1-u)*.9+60
    def f(c): R_(c,-100,-100,2200,1300,'#2C2466');R_(c,-100,700,2200,500,'#3C2F80');[star(c,(i*397)%1920,(i*211)%620,5+i%3*2,0.,'#FFF6DC',4) if 0 else F(c,ell((i*397)%1920,(i*211)%640,2.5+i%3,2.5+i%3),'#FFF6DC') for i in range(46)];F(c,ell(960,330,250,250),'#FFF3C4');[F(c,ell(960+a,330+b,r,r),'#F3DF9E') for a,b,r in((-90,-60,40),(60,40,56),(110,-110,26),(-40,120,30))];houses(c,1010,'#1D1746','#15103A',4,-100,2100);couch(c,t,frz(t,look(-.7,.5,pr=.6,brow=1.1)),x=x,y=y,s=.62,rot=-u*2*pi,over=lambda c_:web(c_,WEBA,WEBB))
    return pic(f,mtx(1.,960,540))
# ------------------------------------------------------------------ home
def sS(t):
    z=clamp((t-CRS)/float(LND-CRS));x,y=lerp(1455,560,z),lerp(250,FY-30,z)-230*4*z*(1-z)*(1-z);bo=[(LND,60,8),(LND+8,22,6)];h=sum(a*4*((t-f)/d)*(1-(t-f)/d) for f,a,d in bo if f<=t<f+d)
    def f(c):
        flatbg(c,'bare',(),'abend',t>=CRS);sack(c,BGX,BGY,dict(sq=.93 if CRS<=t<CRS+4 else 1.),t)
        if t>=CRS: couch(c,t,frz(t,look(0.,0.,pr=.6 if t<LND+14 else 1.)),x=x,y=y-h,rot=-(1-z)*pi*2 if z<1 else 0.,s=lerp(.72,1.,z),over=lambda c_:web(c_,WEBA,WEBB));R=random.Random(3);[(c.save(),c.translate(1455+R.uniform(-300,300)+(t-CRS)*R.uniform(-22,22),220+R.uniform(-80,80)-(t-CRS)*R.uniform(4,20)+.9*(t-CRS)**2*1.6),c.rotate((t-CRS)*R.uniform(-20,20)),R_(c,-60,-28,120,56,'#B8745A',5),rd(c,rrect(-60,-28,120,56,5),6),c.restore()) for _ in range(12)]
        steam(c,t);MUL(c,TINT['abend'],.8);t>=LND and puffs(c,560,FY,(t-LND)/12.,14,400.,'#E7D6C2',.2);CRS<=t<CRS+6 and star(c,1455,250,420*(1-(t-CRS)/7.),.2)
    return pic(f,mtx(.92,750,540,shk(t,((CRS,26),(LND,20)))))
TOPS=dict(gus=(250.,566.),paw=(452.,578.),blip=(665.,590.),mag=(868.,540.))
def years(c,t,dust=1.):
    """what has settled on them"""
    G=Pic(c,6,(.8,1.1),INK)
    if T2<=t<T3:
        u=sm(T2,T2+10,t);[G.group([(blob([(x-w*.5,y+10*1,0),(x-w*.4,y-h*u),(x,y-h*1.35*u),(x+w*.4,y-h*u),(x+w*.5,y+10,0),(x,y+3)]),'#FFFFFF')],[(blob([(x+w*.1,y-h*2,0),(x+w*.2,y),(x+w,y+20,0),(x+w,y-h*2,0)]),'#D6E4F5')]) for x,y,w,h in((TOPS['paw'][0],TOPS['paw'][1]+6,150,46),(TOPS['mag'][0]-37,540,50,30),(TOPS['mag'][0]+37,540,50,30),(570,555,120,26),(140,712,110,34),(980,712,110,34),(TOPS['gus'][0],578,110,30))] if u>.1 else 0
    if t>=T3:
        u=EASE['pop'](clamp((t-T3)/8.));px,py=546.,556. # a nest on the fist
        c.save();c.translate(px,py);c.scale(u,u);G2=Pic(c,6,(.8,1.1),INK);t>=T3+4 and bird(c,2,-14,.95,1,t,'#FFD23C','#F0A91E',.8*(sin(t*.8)>0));G2.group([(blob([(-54,-26,0),(-40,8),(0,18),(40,8),(54,-26,0),(0,-16)]),'#B9742E')],[(blob([(6,-30,0),(20,4),(4,24,0),(70,24,0),(70,-30,0)]),'#8A5220')]);[ln(c,[(-50+i*17,-20+(i%2)*7),(-30+i*15,-6+(i%3)*5)],4,'#7A4418') for i in range(6)];c.restore()
        for i,(x,h,cl) in enumerate(((222,40,'#FF6FA8'),(254,60,'#FFFFFF'),(284,38,'#FFE05C'))): y=574;ln(c,[(x,y),(x+3*sin(t*.2+i),y-h*u)],6,'#4FA94A');[F(c,ell(x+3*sin(t*.2+i)+cos(a)*11*u,y-h*u+sin(a)*11*u,8*u,8*u),cl) for a in np.arange(0,6.2,2*pi/5)];F(c,ell(x+3*sin(t*.2+i),y-h*u,6*u,6*u),'#F5A91E')
    if t>=T4: # and dust
        [F(c,ell(x,y,w,7),'#C9C2D8',.9) for x,y,w in((868-37,542,17),(868+37,542,17),(452,584,50),(140,716,44),(980,716,44),(560,FY-140,300))];web(c,(700,640),(832,560),.7);web(c,(985,730),(1180,650),.8)
def sT(t):
    k='tag';wd=t<T2
    def f(c):
        flatbg(c,'bare',(),'abend' if t<T2 else 'tag',True);wn=T2<=t<T3;couch(c,t,frz(t,lambda w,t:dict(px=.9 if (t//11)%2 else -.9,py=.1,**(dict(wea='regen',rain=.0) if wn else dict(wea='bogen') if T3<=t<T4 else {}))),over=lambda c_:(web(c_,WEBA,WEBB),years(c_,t)));sack(c,BGX,BGY,dict(sq=1.+.03*(t>=T3)+.05*(t>=T4),s=1.+.06*(t>=T2)+.08*(t>=T3)+.08*(t>=T4)),t);steam(c,t,3+(t>=T3)*2,BGX,BGY-310)
        R=random.Random(5)
        if t<T2:
            for i in range(26): u=((t*.030+R.random())%1.);x=1700-u*1900+R.uniform(-200,200);y=100+R.uniform(-60,60)+u*900+40*sin(u*9+i);c.save();c.translate(x,y);c.rotate(u*500+i*40);F(c,blob([(-20,0,0),(0,-10),(20,0,0),(0,10)]),R.choice(('#FF7A3C','#FFB02E','#D8503F')));c.restore()
            MUL(c,TINT['abend'],.6)
        elif t<T3: [F(c,ell(1800-((t*.026+R.random())%1.)*2200,R.uniform(-100,1000)+((t*.03+R.random())%1.)*160,R.uniform(5,11),R.uniform(5,11)),'#FFFFFF') for _ in range(90)];MUL(c,'#BFD3FF',.8)
        elif t<T4: [F(c,ell(R.uniform(0,1700)+30*sin(t*.1+i),(R.uniform(0,1000)+t*3)%1000,6,4),'#FFC2D6') for i in range(26)];Pg(c,[(1200,60),(1720,60),(900,1100),(100,1100)],'#FFF6C9',.22)
        else: Pg(c,[(1200,60),(1720,60),(900,1100),(100,1100)],'#FFE9A8',.20);[F(c,ell((R.uniform(0,1500)+t*1.2)%1500,R.uniform(100,900)+8*sin(t*.1+i),3.5,3.5),'#FFFFFF',.7) for i in range(30)]
        [F(c,rrect(-900,-600,4000,3000,0),'#FFF6E6',(1-(t-q)/5.)*.8) for q in(T1,T2,T3,T4) if q<=t<q+5]
    return pic(f,mtx(BASE[0]+.0008*(t-T1),700,570))
def bagw(t):
    q=Ch((U1,dict(sq=1.,up=0.,eye=0.,lid=0.,px=0.,py=0.,brow=0.,ang=0.,m=M(20,0,.2),hl=(-130.,-50.),hr=(130.,-50.),kl='ruhe',kr='ruhe',tilt=0.),1,'hold'),(UP_-6,dict(sq=.84,up=0.,eye=0.,lid=0.,px=0.,py=0.,brow=0.,ang=0.,m=M(20,0,.2),hl=(-130.,-50.),hr=(130.,-50.),kl='ruhe',kr='ruhe',tilt=0.),5,'soft'),(UP_,dict(sq=1.06,up=1.,eye=0.,lid=0.,px=0.,py=0.,brow=0.,ang=0.,m=M(20,0,.2),hl=(-130.,-50.),hr=(130.,-50.),kl='ruhe',kr='ruhe',tilt=0.),6,'pop'),(EYE,dict(sq=1.,up=1.,eye=1.,lid=.5,px=0.,py=0.,brow=0.,ang=0.,m=M(20,0,.2),hl=(-130.,-50.),hr=(130.,-50.),kl='ruhe',kr='ruhe',tilt=0.),5,'pop'),(YWN,dict(sq=1.10,up=1.,eye=1.,lid=.8,px=0.,py=0.,brow=.8,ang=-.3,m=M(24,1.1,0.),hl=(-150.,-260.),hr=(150.,-260.),kl='offen',kr='faust',tilt=-.08),7,'soft'),(YWN+11,dict(sq=1.,up=1.,eye=1.,lid=.3,px=0.,py=0.,brow=.2,ang=0.,m=M(20,0,.2),hl=(-134.,-60.),hr=(134.,-60.),kl='ruhe',kr='ruhe',tilt=0.),6,'soft'),(LKT,dict(sq=1.,up=1.,eye=1.,lid=.1,px=-1.,py=-.1,brow=.6,ang=0.,m=M(14,0,-.2),hl=(-134.,-60.),hr=(134.,-60.),kl='ruhe',kr='ruhe',tilt=-.05),5,'soft'),(SNF2,dict(sq=1.06,up=1.,eye=1.,lid=.3,px=-1.,py=0.,brow=.4,ang=0.,m=M(8,0,0.),hl=(-134.,-60.),hr=(134.,-60.),kl='ruhe',kr='ruhe',tilt=-.14),5,'soft'),(PFU,dict(sq=.94,up=1.,eye=1.,lid=.45,px=-.6,py=.2,brow=.3,ang=-.6,m=M(18,0,-1.),hl=(-160.,-170.),hr=(20.,-112.),kl='offen',kr='griff',tilt=.10),4,'pop'),(CAS,dict(sq=1.,up=1.,eye=1.,lid=.35,px=-.7,py=0.,brow=.2,ang=.3,m=M(18,0,-.4),hl=(-134.,-70.),hr=(146.,-60.),kl='ruhe',kr='faust',tilt=0.),6,'pop'))(t)
    if PFU+3<=t<CAS-3: q['hl']=(-160+20*sin(t*1.1),-170)
    q['case']=t>=CAS+2;return q
def sU(t):
    """enough is enough"""
    x=Ch((U1,BGX,1,'hold'),(WLK,-150.,WVE-WLK-2,'lin'))(t);w=WLK<=t<WVE-2;q=bagw(t);wv=t>=WVE;dc=sm(CLS-2,CLS+3,t)
    if w: q.update(ph=(t-WLK)*.62,px=.3,py=0.,tilt=.05*sin((t-WLK)*.62),face=-1,hl=(-140,-80),hr=(146,-60+6*sin(t*.6)),lid=.45,ang=0.,m=M(16,0,.2))
    if wv: q.update(face=1,px=.8,py=0.,lid=.1,brow=.7,hl=(-140,-70),hr=(150,-60),m=M(24,.5,1.));q.update(face=-1,px=-.8,hl=(-150-20*sin(t*.9),-250),kl='offen')
    y=lerp(BGY,FY+130,sm(WLK,WLK+8,t));y=lerp(y,FY-60,sm(WVE-10,WVE-2,t));cx=Ch((U1,980.,1,'hold'),(WLK,260.,WVE-WLK,'soft'))(t);k=Ch((U1,1.12,1,'hold'),(LKT,1.22,8,'soft'),(WLK,1.0,20,'soft'))(t);X_=1.22*(1.+.0)
    def f(c):
        flatbg(c,'bare',(),'tag',True);doorway(c,(sm(WVE-16,WVE-10,t))*(1-dc),'#FFE9A8')
        def bag_(): sh(c,x,y,150);sack(c,x,y,dict(q,s=1.22 if t<WVE-12 else lerp(1.22,1.,sm(WVE-12,WVE-2,t))),t);steam(c,t,3,x,y-400)
        if t<CLS-1 and t>=WVE-8: bag_()
        couch(c,t,frz(t,lambda w,t:dict(px=clamp((x-SFX[w])/200.,-1,1),py=.0,pr=1.15 if t>=UP_ else 1.,brow=.9 if t>=UP_ else .4)),over=lambda c_:(web(c_,WEBA,WEBB),years(c_,t)))
        if t<WVE-8: bag_()
        Pg(c,[(1200,60),(1720,60),(900,1100),(100,1100)],'#FFE9A8',.16);CLS<=t<CLS+5 and star(c,-120,FY-370,50*(1-(t-CLS)/6.),.2)
    return pic(f,mtx(k,cx,620,shk(t,((CLS,5),))))
# ------------------------------------------------------------------ yes!
def sV(t):
    if t<HUR:
        def f(c): flatbg(c,'bare',(),'tag',True);couch(c,t,{w:FZ(w,**(dict(px=1.,py=.2,pr=1.) if t<V2 else dict(px=dict(gus=.9,paw=.9,blip=-.9,mag=-.9)[w],py=0.,pr=1.1,brow=1.,m=M(20,0,1.) if w!='gus' else M(16,0,1.)))) for w in EW},over=lambda c_:(web(c_,WEBA,WEBB),years(c_,t)))
        return pic(f,mtx(1.62,570,630))
    if t<REA:
        u=t-HUR
        def f(c):
            R_(c,-2000,-2000,6000,4000,'#FFE05C');burst(c,'#FFE05C','#FFEB8C',t,18,560,700);R_(c,-400,FY-40,3000,800,'#A79FB0');sofa(c)
            for w in EW:
                j=abs(sin((u+WI[w]*3)*.36))*170;s=sin((u+WI[w]*3)*.36);q=P(w,SFX[w],SFY-j+20,yaw=.3*s,tilt=.12*s,hl=(-52,-190),hr=(52,-190) if w!='paw' else (84,-250),kl='offen',kr='offen' if w!='paw' else 'faust',ar=None if w!='paw' else -1.3,bl=-1,br=1,ex='star' if w!='blip' else '',lid=(0,0),m=M(22,1.,1.),wea='sonne',brow=1.,cheek=.6,fl=(-24,-20,0),fr=(24,-10,0),cape=.8);hero(c,w,q,7.,t)
            sofa(c,False);R=random.Random(8)
            for i in range(34): a=R.uniform(-2.9,-.2);v=R.uniform(18,44);x_=560+R.uniform(-380,380)+cos(a)*v*u*.8;y_=640+sin(a)*v*u+1.15*u*u;c.save();c.translate(x_,y_);c.rotate(u*R.uniform(-30,30));F(c,rrect(-12,-7,24,14,3),R.choice(('#FF4F7B','#4BE3FF','#8FE3B0','#FFFFFF','#8A3BE8')));c.restore()
            bird(c,560+u*30,480-u*26,1.,1,t,'#FFD23C','#F0A91E',1.)
        return pic(f,mtx(1.05,560,620,shk(t,((HUR,14),))))
    def Q(w):
        fr=P(w,SFX[w],SFY,yaw=.1,hl=(-52.,-190.),hr=(52.,-190.) if w!='paw' else (84.,-250.),kl='offen',kr='offen' if w!='paw' else 'faust',bl=-1,br=1,ar=None if w!='paw' else -1.3,lid=(0.,0.),px=0.,py=0.,pr=.5,m=M(20,.8,.9),brow=1.2,wea='sonne')
        return Ch((REA,fr,1,'hold'),(REA+6,dict(fr,px=dict(gus=.9,paw=-.9,blip=.9,mag=-.9)[w],m=M(16,.3,.2),wea='wolke'),4,'soft'),(KNT,KN(w),3,'snap'))(t)
    k=Ch((REA,1.05,1,'hold'),(REA+1,1.3,4,'pop'),(KNT,1.5,4,'pop'))(t)
    def f(c):
        flatbg(c,'bare',(),'tag',True);q={w:Q(w) for w in EW}
        if t>=KNT+3:
            for w in EW: q[w]['h']=(q[w]['h'][0]+2.4*sin(t*2.3+WI[w]*2),q[w]['h'][1])
        couch(c,t,q);flash(c,t,REA);KNT<=t<KNT+5 and [star(c,x,SFY-112,44*(1-(t-KNT)/6.),.3) for x in(350,560,770)]
    return pic(f,mtx(k,560,610,shk(t,((KNT,9),))))
def erde(c,t):
    """under a tree somewhere"""
    p=skia.Path();p.addRect(skia.Rect.MakeLTRB(-1200,-900,3600,2300));q=blob([(-420,860),(-470,300),(-240,-60),(400,-180),(1100,-170),(1560,-40),(1700,360),(1640,1000),(1200,1120),(-200,1120)]);F(c,skia.Op(p,q,skia.PathOp.kDifference_PathOp),'#5A3A2E');rd(c,q,16,'#3E261E');R=random.Random(9);[F(c,ell(x,y,r,r*.7),'#6E4A3A') for x,y,r in[(R.uniform(-1000,3000),R.choice((R.uniform(-600,-240),R.uniform(1160,1500))),R.uniform(12,34)) for _ in range(40)]];[F(c,tube([(x,-400),(x+20,-200),(x-10+w,-110),(x+w*1.6,-60)],[26,18,10,4]),'#3E261E') for x,w in((60,20),(560,-26),(980,30),(1400,-30))]
def sessel(c,x,y,front=False):
    G=Pic(c,7,(1,1.4),INK)
    if not front: G.group([(rrect(x-110,y-250,220,200,50),'#F0A91E')],[(rrect(x+30,y-260,100,220,0),'#C9831A')])
    else: G.group([(rrect(x-120,y-104,240,70,24),'#FFD23C')],[(rrect(x+40,y-110,100,80,0),'#F0A91E')]);[G.group([(rrect(x+k*118-34,y-150,68,130,28),'#FFD23C')]) for k in(-1,1)]
def sW(t):
    """he has it nice now"""
    do=sm(OPN,OPN+5,t);k=Ch((W1_,.80,1,'hold'),(GR2-2,1.05,6,'pop'))(t);bx=Ch((OPN,-220.,1,'hold'),(OPN+4,130.,14,'soft'),(SIT-4,300.,8,'soft'))(t);gr=clamp((t-GR2)/5.);X=700.
    def f(c):
        flatbg(c,'den',ALLP,'nacht');G=Pic(c,7,(1,1.3),INK);MUL(c,'#FFD9A8',.55);do>.02 and doorway(c,do,'#3C2F80')
        if do>.3: q=dict(up=1.,eye=1.,lid=.1,px=.7,py=0.,brow=.8,m=M(28,.7 if t<SIT else 0.,1.),hl=(-134,-60),hr=(146,-60) if t<SIT else (150,-240),kr='faust' if t<SIT else 'offen',case=t<SIT,ph=(t-OPN)*.6 if t<OPN+18 else 0.);sh(c,bx,lerp(FY-60,FY+90,sm(OPN+4,OPN+14,t)),140);sack(c,bx,lerp(FY-60,FY+90,sm(OPN+4,OPN+14,t)),q,t);t>=SIT and koffer(c,bx-230,FY+20);steam(c,t,3,bx,FY-290)
        sh(c,X,FY+60,170);sessel(c,X,FY+60)
        q=dict(at=(X,FY-14),face=-1,yaw=.3,lid=.6 if t<BEL else 0.,px=.2,py=.2,m=M(18,0,1.1),brow=.2,hl=(-46,-90),hr=(52,-128),kr='griff',ar=-.6,br=-1,fl=(-30,-30,0),fr=(30,-30,0),h=(0,2*sin(t*.2)))
        if t>=BEL: q.update(yaw=.7,px=.9,py=-.1,brow=.8,m=M(12,0,0.))
        if t>=GR2: q.update(green=gr,puff=gr,pr=.5,m=M(8,0,-1.),brow=1.2,h=(-10*gr,-6*gr),hl=(-50,-150),kl='offen',al=-2.,bl=-1)
        ratz(c,q,t,7.,hand=(lambda c_,o:(c_.save(),c_.translate(o[1][0][0]+26,o[1][0][1]+16),dish(c_,'tasse',.7,'#FF9AB5','#A8573A',5.,1.),c_.restore())) if t<GR2 else None);sessel(c,X,FY+60,True);erde(c,t)
        if BEL<=t<BEL+8: [ln(c,[polar((-100,FY-690),a,30),polar((-100,FY-690),a,56+4*(t%2))],7,'#FFE95C') for a in(-2.4,-1.9,-1.3,-.8)]
    o=pic(f,mtx(k,Ch((W1_,600.,1,'hold'),(GR2-2,520.,6,'pop'))(t),Ch((W1_,480.,1,'hold'),(GR2-2,600.,6,'pop'))(t)));return o
SH=((W1_,sW),(V1,sV),(U1,sU),(T1,sT),(S1,sS),(R1,sR),(Q1,sQ),(P1,sP),(O1,sO),(N1,sN),(M1,sM),(L1,sL),(K1,sK),(J1,sJ),(EYS,sI),(H1,sH),(G1,sG),(F1,sF),(E1,sE),(D,sD),(C,sC),(B,sB),(A,sA))
def frame(t):
    for f,n in SH:
        if t>=f: o=n(t);break
    if t<10: o=iris(o,960,540,1300*sm(0,10,t)**1.3+2)
    if t>=IRS: r=max(lerp(1300,150,sm(IRS,IRS+10,t)) if t<END-9 else 150*(1-sm(END-9,END-4,t)),0.);o=iris(o,int((700-520)*1.05+960),int((FY-215-600)*1.05+540),r)
    return o
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'lq_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/lo2.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/lo2.jpg',frame,[int(x) for x in sys.argv[1:]],760,3)
