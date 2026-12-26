"""st2.py: Stickup 2, "Mind the Mole". A ring falls through a grating. python3 st2.py 10 40 .. -> /tmp/st2.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/stick']
from st2_set import *
import st1 as S1
from st1 import KP,ey,act,run,puffs,bang,streaks,rays,sh,mat,layer,over_,put,iris,SITK,heart,trolley_,simit,sky2,bm,skq,tint
T_='/home/claude/test/'
A=0;C2=32;TRE=40;FLA=52;UPT=56;T1_=70;T2_=78;T3_=85;GRT=92;SPIN=96;DROP=112
D=120;CRY=128;ARM=136;KSEE=146;KSM=154
E=162;CLK=172;PUT=182;HND=186;LKL,LKR=196,204
F_=212;DIG=216;BT=230;BNE=238;OUTC=248;SHK=258;FLIT=264;THRG=280;OOPS=284
G=292;STOPG=314;HITG=320
H=326;WAV=328;SNO=338;EYS=350;P1_,P2_=360,365;SNF=372
I_=386;OPI=392;INI=402;CLI=418
J=424;DIP=434;GONE=450
K=456;MD=548
L=552;RUM=570;BRK=582;LEV=594;OPL=602;WLK=612;INL=630;CLL=636;OFL=642
M=654;BRKM=668;OPM=684;INM=704;OFM=714
N=724;BRKN=732;OPN_=746;OFN=764
O=772;SW=804
P=824;JMP=848;Q=856;R=888;CUR=916;SLP=928;LANDK=936;OPR=950;LKO=958
S=968;MANY=974;LCAT=988;NOS=998;SPK=1004
T=1016;TIP=1022;HUG=1034;TAKE=1050;STK_=1062;PAT=1076;WAKE=1092;UPP=1104
U=1116;RUMU=1126;BOOM=1136;LANDU=1150;OPU=1160;WALK=1166;SLDK=1176;GIVE=1192;ONF=1206
V=1222;CLIK=1250;W1=1254;W2=1286;HOLE=1300;WAVEK=1310
X=1330;DRAW=1340;STA=1362;Y=1382;NPOP=1398;END=1420
PLC=(.7,-600,-1100,5400,2300,lambda c:plaza(c));CUT_=(.62,-600,-800,8400,3100,lambda c:cutaway(c));STC=(.6,-900,-600,4200,2300,lambda c:station(c))
BG=dict(plz=PLC,cut=CUT_,stn=STC,bath=(.6,-900,-600,3800,2400,roomf('bath')),opera=(.6,-900,-900,3800,2700,roomf('opera')),musea=(.6,-900,-900,3800,2700,roomf('musea')),nest=(.65,-2200,-900,4400,2600,lambda c:nest(c)))
def bg(n): return bm('s2'+n,*BG[n])
MQ=dict(g=1.,ey=1.,paw=1.)
def tunnel(c,tr,t,r,s,y0=None,back=None,cl='#2E1C28'):
    """what is left behind it"""
    n=int((back or 4000)/50);P=[]
    for i in range(-1,n):
        a=tr.at(t,i*50.);b=tr.at(t,i*50.+20.);P.append((a[0]-0,a[1]-92*s));
        if a==tr.P[0].tolist(): break
    c.save();y0 is not None and c.clipRect(skia.Rect.MakeLTRB(-9000,y0,19000,9000));F(c,tube(P,[r]*len(P)),mixc(cl,'#000000',.3));F(c,tube([add(p,(0,-6)) for p in P],[r-9]*len(P)),cl);c.restore()
def dirt(c,x,y,t,t0,n=16,s=1.,dur=22.,cl=('#8A5A3C','#6E4430','#A8785A')):
    u=(t-t0)/dur
    if not 0<=u<1: return
    R=random.Random(int(t0))
    for i in range(n): vx=R.uniform(-520,520)*s;vy=R.uniform(420,1000)*s;X=x+vx*u;Y=y-vy*u+1150*s*u*u;r=R.uniform(10,28)*s*(1-.5*u);F(c,poly([polar((X,Y),a+t*.4+i,r) for a in(0,1.3,2.5,4.2)]),cl[i%3])
def heap(c,x,y,w,u=1.): G=Pic(c,5.);G.group([(B([(x-w,y+6,0),(x-w*.6,y-50*u),(x-w*.2,y-78*u),(x+w*.25,y-70*u),(x+w*.65,y-44*u),(x+w,y+6,0)]),'#8A5A3C')],[(B([(x+w*.1,y-90,0),(x+w*.2,y+10,0),(x+w*1.1,y+10,0),(x+w*1.1,y-90,0)]),'#6E4430'),(ell(x-w*.4,y-24*u,16,11),'#A8785A'),(ell(x+w*.05,y-44*u,12,9),'#A8785A')])
def doorbox(X,Y,s): return X-73*s,Y-160*s,70*s,126*s
def goin(c,t,t0,x0,t1,door,f,sy=1.):
    """walks up to the door and is gone. f(x, y, step)"""
    dx,dy,dw,dh=door;cx=dx+dw*.5
    if t<t1: u=clamp((t-t0)/float(t1-t0));f(lerp(x0,cx,u),None,t*.55 if t>=t0 else None)
    elif t<t1+9: c.save();c.clipRect(skia.Rect.MakeLTRB(dx+3,dy+3,dx+dw-3,dy+dh-2));f(cx+(t-t1)*dw*.10,dy+dh+4,t*.55);c.restore()
def goout(c,t,t0,door,x1,t1,f):
    dx,dy,dw,dh=door;cx=dx+dw*.5
    if t<t0: return
    if t<t0+4: c.save();c.clipRect(skia.Rect.MakeLTRB(dx+3,dy-60,dx+dw-3,dy+dh-2));f(cx-dw*.6+(t-t0)*dw*.15,dy+dh+2,t*.55);c.restore()
    else: u=clamp((t-t0-4)/float(t1-t0-4));f(lerp(cx,x1,u),None,t*.55 if u<1 else None)
# ------------------------------------------------------------------ the square
PY=880.;BX,DX_,FX,KX=1500.,1330.,900.,2080.
def ringp(t):
    """x, y, turn, squeezed, sparkle"""
    h=damq(t)
    if t<UPT: return h['at'][0]+h['hr'][0]*.92+18,h['at'][1]+h['hr'][1]*.92-22,0.,1.,.5+.5*sin(t*.6)
    x0,y0=1424.,620.
    for (a,xa,ya),(b,xb,yb,hh) in zip(((UPT,x0,y0),(T1_,1370.,864.),(T2_,1310.,864.),(T3_,1262.,864.)),((T1_,1370.,864.,300.),(T2_,1310.,864.,120.),(T3_,1262.,864.,50.),(GRT,1140.,828.,0.))):
        if t<b: u=(t-a)/float(b-a);return lerp(xa,xb,u),lerp(ya,yb,u)-hh*4*u*(1-u),t*.5,cos(t*.7),0.
    if t<DROP: u=(t-GRT)/float(DROP-GRT);return 1126.+10*cos(t*.8)*(1-u),826.+3*sin(t*.8)*(1-u),0.,cos(t*(1.5-u)),1. if (t//4)%2 else 0.
    return 1126.,826+(t-DROP)**2*3.,0.,1.,0.
def damq(t):
    b=dict(at=(DX_,PY),s=.88)
    if t<D:
        tr=3*sin(t*2.6) if TRE<=t<FLA else 0
        return Ch((0,dict(b,yaw=.5,px=.6,m=mo(13,0,1.),brow=.4,hl=(-46.,-140.),hr=(60.,-196.),kr='halt',ar=-.4,br=1,h=(0.,0.),c=(0.,0.),lid=0.),1,'hold'),(TRE,dict(b,yaw=.6,px=.7,py=.3,m=mo(9,.2,-.4),brow=1.,hl=(-46.,-140.),hr=(96.,-226.),kr='halt',ar=-.3,br=1,h=(4.,0.),c=(4.,0.),lid=0.),7,'soft'),(FLA+1,dict(b,yaw=.2,px=-.6,py=0.,pr=.5,m=mo(13,1.,-.6),brow=1.6,hl=(-90.,-270.),kl='offen',bl=-1,hr=(86.,-300.),kr='offen',ar=-1.,br=1,h=(0.,-12.),c=(0.,-6.),lid=-.1),2,'snap'),(UPT+3,dict(b,yaw=.4,px=.3,py=-.9,pr=.7,m=mo(12,.8,-.5),brow=1.5,hl=(-60.,-250.),kl='offen',bl=-1,hr=(96.,-290.),kr='offen',ar=-1.,br=1,h=(4.,-4.),c=(0.,0.),lid=-.1),5,'soft'),(T1_,dict(b,face=1,yaw=-.5,px=-.6,py=.8,pr=.7,m=mo(12,.7,-.6),brow=1.4,hl=(-70.,-180.),kl='offen',bl=1,hr=(60.,-180.),kr='offen',ar=-1.,br=1,h=(-10.,8.),c=(-6.,4.),lid=0.),5,'soft'),(GRT+2,dict(b,yaw=-.6,px=-.8,py=.8,pr=.6,m=mo(9,.4,-.8),brow=1.5,hl=(-90.,-110.),kl='offen',bl=1,hr=(-30.,-110.),kr='offen',ar=2.4,br=1,h=(-60.,40.),c=(-34.,22.),lid=0.),7,'soft'))(t)|(dict(hr=(96.+tr,-226.+tr*.6)) if tr else {})
    b=dict(at=(GRX+170.,PY-6),s=.88,face=-1);LY=dict(p=(-70.,96.),c=(40.,150.),h=(96.,140.),fl=(-150.,-4.,1.2),fr=(-120.,-4.,1.2))
    return Ch((D,dict(b,**LY,yaw=.5,tilt=.3,px=.4,py=.6,m=mo(9,.3,-.8),brow=1.3,hl=(60.,-10.),hr=(130.,30.),kr='offen',ar=1.4,br=1,lid=0.),1,'hold'),(ARM,dict(b,**LY,yaw=.2,tilt=.36,px=0.,py=-.2,m=mo(11,0,.2,.6),brow=.8,hl=(60.,-10.),hr=(136.,44.),kr='offen',ar=1.4,br=1,lid=.6),6,'soft'))(t)
def gelq(t):
    b=dict(at=(BX,PY),s=.88)
    if t<D: return Ch((0,dict(b,face=-1,yaw=.5,px=.6,m=mo(13,0,1.1),brow=.5,hl=(-60.,-130.),hr=(76.,-188.),kr='flach',ar=.2,br=-1,h=(0.,0.),lid=.0,veil=0.),1,'hold'),(FLA+2,dict(b,face=-1,yaw=.4,px=.5,py=0.,pr=.6,m=mo(11,.8,-.4),brow=1.5,hl=(-70.,-250.),kl='offen',bl=-1,hr=(80.,-250.),kr='offen',br=1,h=(0.,-10.),lid=-.1,veil=1.),3,'snap'),(UPT+3,dict(b,face=-1,yaw=.4,px=.4,py=-.9,pr=.7,m=mo(11,.7,-.3),brow=1.4,hl=(-60.,-220.),kl='offen',bl=-1,hr=(70.,-220.),kr='offen',br=1,h=(0.,-4.),lid=-.1,veil=.4),5,'soft'),(T1_,dict(b,face=-1,yaw=.6,px=.8,py=.7,pr=.7,m=mo(11,.7,-.6),brow=1.4,hl=(-40.,-262.),kl='flach',al=-1.3,bl=1,hr=(60.,-262.),kr='flach',ar=-1.8,br=1,h=(10.,4.),lid=0.,veil=0.),5,'soft'),(GRT+3,dict(b,face=-1,yaw=.7,px=.9,py=.8,pr=.6,m=mo(8,.4,-.8),brow=1.5,hl=(24.,-196.),kl='flach',al=-1.3,bl=1,hr=(100.,-198.),kr='flach',ar=-1.8,br=1,h=(60.,34.),c=(34.,18.),lid=0.,veil=.6),7,'soft'))(t)
    return Ch((D,dict(b,face=-1,yaw=.4,px=.6,py=.8,m=mo(8,.2,-.9),brow=1.2,ang=-.6,hl=(-46.,-258.),kl='flach',al=-1.3,bl=1,hr=(50.,-258.),kr='flach',ar=-1.8,br=1,h=(0.,6.),lid=.1,veil=0.),1,'hold'),(CRY,dict(b,face=-1,yaw=.0,px=.0,py=.2,m=mo(13,.7,-1.1),brow=1.2,ang=-.9,hl=(-26.,-262.),kl='flach',al=-1.2,bl=1,hr=(30.,-262.),kr='flach',ar=-1.9,br=1,h=(0.,10.),lid=1.,veil=0.),7,'soft'))(t)
def tears(c,x,y,t): [F(c,ell(x+sg*(18+26*u),y-60*u+150*u*u,7*(1-.4*u),9*(1-.4*u)),'#8FE4F2') for sg in(-1,1) for u in[((t*.07+i*.5)%1.) for i in(0,1)]]
def square(c,t,k):
    lw=(3.6+1.5/k)/.88;tram(c,dict(at=(2600.+t*.7,772.),s=.80,sn=1.,look=.3),5.,t);pigeon(c,dict(at=(3020.,772.),s=.9,el=1.,lid=.45),4.6,t);table_(c,3350,860);table_(c,3560,872,'#3E9FD0')
    q=damq(t);g=gelq(t)
    # the one with the camera
    if t<D:
        fq=dict(at=(FX,PY+6),s=.88,yaw=.5,m=mo(9,0,.2),lid=1.,hl=(40.,-240.),kl='halt',al=-.4,bl=1,hr=(92.,-242.),kr='halt',ar=-1.,br=1,h=(8.,0.),brow=.3)
        if t>=T1_: fq.update(lid=0.,px=.8,py=.6,m=mo(9,.4,-.5),brow=1.,hl=(-30.,-130.),kl='ruhe',al=None,hr=(60.,-130.),kr='ruhe',ar=None)
        sh(c,FX,PY+10,70);folk(c,'foto',fq,lw,t);cp=(FX+(62 if t<T1_ else 40)*.88,PY+6-(238 if t<T1_ else 128)*.88);camera_(c,cp[0]+10,cp[1],.95,4.4)
        if FLA<=t<FLA+5: [F(c,poly([polar((cp[0]+44,cp[1]-34),a+i*pi/8,(230 if i%2==0 else 90)*(1-(t-FLA)/6.)) for i in range(16)]),'#FFFFFF',.95) for a in(.1,)]
    if t>=D: sh(c,GRX+200,PY,150)
    else: sh(c,DX_,PY+4,60)
    sh(c,BX,PY+4,74);folk(c,'gelin',g,lw,t);t>=CRY+4 and tears(c,BX,PY-272*.88,t);folk(c,'damat',q,lw,t)
    if t<DROP+4 and t<D: r=ringp(t);c.save();t>=DROP and c.clipRect(skia.Rect.MakeLTRB(0,0,5000,832));ring_(c,r[0],r[1],12.,r[2],r[3],max(0,r[4]),3.6);c.restore()
    for f,x in((T1_,1370),(T2_,1310),(T3_,1262)):
        if f<=t<f+4: st_star(c,x,860,34*(1-(t-f)/5.),'#FFFFFF',t*.5,4,.3,0)
    if t<E: # on the bench
        b=dict(at=(KX,PY-10),s=.80,**SITK);kq=Ch((0,KP(**{**b,**dict(yaw=-.4,m=mo(10,0,.4),hl=(-40.,-206.),kl='halt',al=-2.,bl=1,hr=(50.,-120.),**ey(.2,-.8,0.))}),1,'hold'),(UPT+4,KP(**{**b,**dict(yaw=-.5,m=mo(10,.4,-.3),hl=(-40.,-190.),kl='halt',al=-2.,bl=1,hr=(50.,-120.),**ey(-.1,-.9,-.4,.8,0,.8))}),5,'soft'),(GRT,KP(**{**b,**dict(yaw=-.6,m=mo(9,.2,-.5),hl=(-40.,-160.),kl='halt',al=-2.,bl=1,hr=(50.,-120.),**ey(-.1,-.9,.4,.8,0,.9))}),6,'soft'),(KSEE,KP(**{**b,**dict(yaw=-.5,m=mo(10,0,-.6),hl=(-40.,-130.),kl='ruhe',hr=(50.,-120.),**ey(.05,-.9,.2,1.,-.5,.6))}),6,'soft'),(KSM,KP(**{**b,**dict(yaw=-.2,tilt=-.05,m=mo(20,0,1.2),hl=(-40.,-130.),kl='ruhe',hr=(50.,-120.),**ey(.3,-.3,0.,1.,.5,-.2))}),6,'pop'))(t);sh(c,KX+20,PY-4,80);kit(c,act(kq,t),lw,t,hand=(lambda G,wl,al,wr,ar:simit(G.c,wl[0]-8,wl[1]-16,26,1)) if t<KSEE else None);sh(c,KX-150,PY,44);cat(c,dict(at=(KX-150,PY-2),s=.92,face=-1,lid=.4,px=.7,py=0. if t<GRT else .3,tw=1.5*sin(t*.12)),lw*.9,t)
# ------------------------------------------------------------------ a cat with tools
def catpaws(c,x,y,s,a,b,u,lw):
    """on the front legs. a, b: how they turn"""
    for sg,r in((-1,a),(1,b)): paw(c,x+sg*34*s,y-6*s,r,.40*s*u,lw,1)
def catshot(c,t,k):
    """that's what it is for"""
    lw=5.2;x=1380.;y=PY-6;KXX=1190.;on=t>=PUT;b=dict(at=(KXX,PY),s=.80,p=(-8,84),c=(16,92),h=(30,96),fl=(-84.,0.,0.),fr=(66.,0.,0.),bkl=1,bkr=-1)
    kq=Ch((E,KP(**{**b,**dict(yaw=.6,m=mo(19,0,1.),hl=(20.,-70.),kl='flach',hr=(112.,-180.),kr='halt',ar=-.3,br=1,**ey(.15,.8,.1,1.,.3))}),1,'hold'),(PUT-3,KP(**{**b,**dict(yaw=.6,m=mo(17,.2,1.),hl=(20.,-70.),kl='flach',hr=(120.,-150.),kr='halt',ar=.2,br=1,**ey(.1,.8,.4,1.,.3))}),4,'soft'),(PUT,KP(**{**b,**dict(c=(40,100),h=(66,108),yaw=.7,m=mo(16,.4,.6),hl=(20.,-70.),kl='flach',hr=(150.,-54.),kr='flach',ar=.6,br=1,**ey(.3,.8,.8))}),3,'snap'),(HND+3,KP(**{**b,**dict(yaw=.6,m=mo(21,.4,1.2),hl=(-20.,-150.),kl='offen',hr=(90.,-150.),kr='offen',br=1,**ey(-.05,.8,.3,1.,0.,.7))}),5,'pop'))(t)
    sh(c,KXX,PY+4,90);kit(c,act(kq,t),lw,t,hand=(lambda G,wl,al,wr,ar:sticker(G.c,'mole',wr[0]+20,wr[1]-10,27,.2,.95,.7,lw=4.)) if t<PUT else None)
    cq=dict(at=(x,y),s=1.25,face=-1,lid=.4,px=.8,py=-.1,tw=1.5*sin(t*.12))
    if CLK<=t<PUT: cq.update(lid=.62,py=.2,hx=8,tilt=-.08,ear=.4)
    if on: u=EASE['pop'](clamp((t-HND)/6.));cq.update(lid=0. if t<LKL+16 else .5,ear=.8 if t<LKL else .3,px=(.0 if t<LKL else .9 if t<LKR else -.9),py=.9 if t>=LKL-4 else 0.,hy=4)
    sh(c,x,PY,60);cat(c,cq,lw*.95,t)
    if on:
        u=EASE['pop'](clamp((t-HND)/6.));t<HND+99 and catpaws(c,x-6,y-14,1.25,(pi*.74+.9*sm(LKR,LKR+3,t)*(1-sm(LKR+8,LKR+12,t))+.1*sin(t*.4)),(pi*.26-1.1*sm(LKL,LKL+3,t)*(1-sm(LKL+7,LKL+10,t))-.1*sin(t*.4)),u,lw);PUT<=t<PUT+4 and bang(c,x-30,y-20,80,t,'#B98A62');sticker(c,'mole',x-6,y-70,20,.1,1.,.4,lw=3.6)
def digshot(c,t,k):
    """a hole, and what's in it"""
    lw=5.;hx=1390.;y=PY-10;dn=clamp((t-DIG)/12.);b=dict(at=(1170.,PY),s=.80)
    F(c,ell(hx,y+4,96*min(1,dn*2),22*min(1,dn*2)),'#2E1C28')
    kq=Ch((F_,KP(**{**b,**dict(yaw=.6,m=mo(19,0,1.1),hl=(-46.,-176.),hr=(60.,-190.),kr='zeig',ar=.8,br=1,**ey(.1,.8,.5))}),1,'hold'),(DIG+3,KP(**{**b,**dict(c=(-10,0),h=(-18,0),yaw=.5,m=mo(16,.6,.4),hl=(-60.,-230.),kl='offen',bl=-1,hr=(70.,-300.),kr='offen',br=1,**ey(-.05,.8,.4,1,0,.9))}),5,'pop'),(BT+6,KP(**{**b,**dict(yaw=.4,m=mo(12,.3,-.3),hl=(-40.,-210.),kl='halt',hr=(40.,-212.),kr='halt',al=-.6,ar=-2.5,br=1,bl=-1,**ey(.0,.5,.7,1,0,.8))}),5,'pop'),(OUTC+4,KP(**{**b,**dict(yaw=.6,m=mo(17,.1,.9),hl=(-46.,-176.),hr=(50.,-180.),**ey(.1,.8,.4))}),6,'soft'),(FLIT+2,KP(**{**b,**dict(c=(10,0),h=(20,2),yaw=.3,m=mo(15,.8,-.6),hl=(-60.,-230.),kl='offen',bl=-1,hr=(80.,-280.),kr='offen',br=1,**ey(-.3,-.2,-.6,.6,0,1.3))}),4,'pop'),(THRG,KP(**{**b,**dict(yaw=-.5,m=mo(20,.35,.1),hl=(-46.,-186.),hr=(48.,-190.),**ey(-.1,-.7,.6,.8,-.6,1.))}),6,'soft'))(t)
    sh(c,1170,PY+4,60);kit(c,act(kq,t),lw,t)
    inh=EASE['fall'](clamp((t-DIG-4)/8.))*(1-EASE['pop'](clamp((t-OUTC)/6.)));c.save();p=skia.Path();p.addRect(skia.Rect.MakeLTRB(-2000,-2000,6000,y+6));c.clipPath(skia.Op(p,ell(hx,y+4,96,22),skia.PathOp.kUnion_PathOp) if dn>0 else p,True);cy_=y+230*inh
    cq=dict(at=(hx,cy_),s=1.25,face=-1,lid=.35,px=.6,py=.4)
    if t<DIG: pass
    elif t<OUTC: cq.update(at=(hx,cy_+5*sin(t*2.6)),rot=6*sin(t*2.2),hy=10,lid=.1,m=.3)
    elif t<SHK: cq.update(lid=.55,px=.0,py=.7,ear=.6,hy=2)
    elif t<FLIT+4: cq.update(rot=9*sin(t*2.6),lid=1.,ear=.5)
    else: cq.update(lid=.8,hy=8+3*sin(t*1.4),tilt=.2,py=.5)
    cat(c,cq,lw*.95,t)
    if t>=OUTC: [F(c,ell(hx+a,cy_-b_,r,r*.8),'#6E4430') for a,b_,r in((-24,40,9),(18,64,7),(30,24,8),(-34,120,6),(26,140,7))] if t<FLIT+30 else None
    if t<FLIT+1: sw=t*1.9 if DIG<=t<OUTC else t*1.6 if t>=SHK else 0;catpaws(c,hx-6,cy_-14,1.25,pi*.74+.9*sin(sw),pi*.26+.9*sin(sw+pi*.8),1.,lw)
    c.restore()
    if DIG<=t<OUTC:
        R=random.Random(t);[F(c,poly([polar((hx+sg*(40+210*u)*(1 if i%2 else .7),y-20-420*u+520*u*u),a+i+t*.3,22-10*u) for a in(0,1.4,2.7,4.4)]),('#8A5A3C','#6E4430','#A8785A')[i%3]) for i in range(20) for sg in[(-1,1)[i%2]] for u in[((t*.09+i*.137)%1.)]]
    heap(c,hx+150,PY+8,90,clamp((t-DIG)/20.)) if t>=DIG+4 else None
    for f,kd in((BT,0),(BNE,1)): # not that. nor that
        if f<=t<f+99:
            u=(t-f)/14.;x=lerp(hx,1190.+60*kd,min(1,u));yy=(y-520*4*u*(1-u)*.8-190*u) if u<1 else y-200+0
            if u<1 or kd==0 or t<f+10:
                if kd==0: 
                    if u<1: X,Y,a=x,yy,u*9
                    else: X,Y,a=1174.,PY-420*.8-8,.1
                    c.save();c.translate(X,Y);c.rotate(math.degrees(a));G=Pic(c,5.);G.group([(B([(-26,-50,0),(6,-50,0),(8,-6),(44,2),(44,20,0),(-26,20,0)]),'#8A5CD6')],[(R_(-30,10,90,14),INK),(R_(-30,-54,40,14),'#FFF1DC')]);c.restore()
                elif u<1.15: c.save();c.translate(x,yy);c.rotate(u*500);G=Pic(c,5.);G.group([(tube([(-46,0),(46,0)],[8,8],False),'#F6EACB')]+[(ell(sx,sy,12,12),'#F6EACB') for sx in(-48,48) for sy in(-8,8)]);c.restore()
    if t>=FLIT: # a flick of the wrist
        u=clamp((t-FLIT)/float(THRG-FLIT));X=lerp(hx-40,GRX+10,u);Y=lerp(PY-60,828.,u)-300*4*u*(1-u)*.75;t<THRG and sticker(c,'mole',X,Y,27,u*6,cos(t*.9),.9,lw=4.2)
    elif t>=OUTC-2: sticker(c,'mole',hx-6,cy_-70,20,.1,1.,.4,lw=3.6)
# ------------------------------------------------------------------ on the platform
MX_=1650.
def sway(t): return MX_
def stnpeople(c,t,lw=5.):
    """waiting"""
    b_=lambda x,y,st:dict(at=(x,1085.),s=.82,yaw=-.2,hl=(-30.,-190.),kl='griff',al=-1.,bl=1,hr=(44.,-190.),kr='griff',ar=-2.1,br=-1,lid=.3,py=.5,step=st)
    door=doorbox(MX_,960.,1.9);np_=lambda G,wl,al,wr,ar:(G.group([(B([(wl[0]-6,wl[1]-50,0),(7,wl[1]-44,0),(wr[0]+6,wr[1]-50,0),(wr[0]+6,wr[1]+34,0),(7,wr[1]+40,0),(wl[0]-6,wl[1]+34,0)]),'#FFF6E6')],[(R_(7,wl[1]-60,60,110),'#D3C6B8')]+[(R_(wl[0]+4+j*36,wl[1]-34+i*14,26,5),'#8F98AE') for j in range(2) for i in range(5)]))
    def biz(x,y,st): folk(c,'biz',dict(b_(x,0,st),at=(x,1085. if y is None else y),s=.80),lw,t,hand=np_)
    def nen(x,y,st): trolley_(c,x-60,(1095. if y is None else y),1.05,.1 if st else 0.,0,t);oldie(c,'nene',dict(at=(x,1095. if y is None else y),s=1.05,yaw=.4,px=.4,py=-.3,m=mo(13,0,1.),brow=.6,step=st,hl=(-74.,-66.),hr=(70.,-140.) if SNF<=t<INI else (62.,-60.),kr='offen' if SNF<=t<INI else 'ruhe',br=1),lw,t)
    if t<INI+18: goin(c,t,INI-2,1250.,INI+8,door,biz) if t>=I_ else (sh(c,1250,1090,60),biz(1250.,None,None))
    if t<INI+22: goin(c,t,INI,1130.,INI+13,door,nen) if t>=I_ else (sh(c,980,1100,60),nen(980.,None,None))
def arrival(c,t,k):
    if t<STOPG: u=(t-G)/float(STOPG-G);x=MX_-2400*(1-u)**2
    else: x=MX_
    metro(c,dict(s=1.9),t,None,(x,960.),3,5.4);platform(c);stnpeople(c,t)
    if t>=G+4 and t<HITG: u=(t-G-4)/float(HITG-G-4);X=lerp(1190.,MX_+262,u)+90*sin(u*11)*(1-u);Y=lerp(-210.,960-118*1.0,u**1.2);sticker(c,'mole',X,Y,40,u*5,cos(t*.6),.9,lw=5.)
    if t>=HITG: bang(c,MX_+262,842,150*(1-(t-HITG)/7.),t,'#B98A62');sticker(c,'mole',MX_+262-12,866.,50,-.1,1.,1.,lw=5.)
    if t<STOPG: streaks(c,t,x-1600,x+400,640,900,10,a=.4)
def morph(t):
    g=EASE['soft'](clamp((t-WAV)/12.));q=dict(g=g,ey=EASE['pop'](clamp((t-SNO)/8.)),paw=EASE['pop'](clamp((t-P1_)/7.)),lid=1. if t<EYS else .45 if t>=EYS+6 else .0,px=.4 if t<SNF else .1,sniff=1. if t>=SNF or SNO+8<=t<EYS else 0.,s=1.9);q['px']=-.6 if EYS+4<=t<EYS+9 else .5
    if P1_<=t<P2_+8: a=.5+.9*sin((t-P1_)*.9);q['pr_']=((155-50,-30),.7-a,1.)
    return q
def change(c,t,k):
    metro(c,morph(t),t,None,(MX_,960.),2,5.6);platform(c)
    if WAV<=t<WAV+14: u=(t-WAV)/14.;[c.drawPath(ell(MX_+170,866,900*u*k_,900*u*k_),skia.Paint(AntiAlias=True,Color=col('#B98A62',(1-u)*.9),Style=skia.Paint.kStroke_Style,StrokeWidth=26*(1-u)+2)) for k_ in(1.,.65)]
    for f in(P1_,P2_):
        if f<=t<f+4: bang(c,MX_+210,930,90,t)
def board1(c,t,k):
    d=EASE['soft'](clamp((t-OPI)/6.))*(1-EASE['soft'](clamp((t-CLI)/6.)));metro(c,dict(MQ,s=1.9,door=d,lid=.45,sniff=1. if t<OPI else 0.,happy=1 if OPI+6<=t<INI+12 else 0),t,None,(MX_,960.),2,5.6);platform(c);stnpeople(c,t)
JT=Trail(lambda t:(MX_+165*1.9+(0 if t<J+4 else 30*(t-J-4)+1.2*(t-J-4)**2),960+(0 if t<DIP else 5.2*(t-DIP)**1.7)),J-60,GONE+6)
def leaves(c,t,k):
    """not the usual way"""
    c.save();c.clipRect(skia.Rect.MakeLTRB(-900,-900,3400,1010));tie(c,960,-900,3300);metro(c,dict(MQ,s=1.9,dig=1. if t>=DIP-4 else 0.,lid=.3),t,JT,None,3,5.6);c.restore();platform(c);x,y=JT.at(t,0)
    if t>=DIP: heap(c,2280,1012,240,clamp((t-DIP)/6.));[dirt(c,2280,980,t,f,14,1.3) for f in(DIP,DIP+5,DIP+10,DIP+15)]
# ------------------------------------------------------------------ through the town, from below
KT=Trail(lambda t:(600+52*(t-K)+0,1480+330*sin((t-K)*.075+.6)-90*sin((t-K)*.031)),K-40,MD+20)
KP0=lambda t:(600+52*(t-K))
def under(c,t,k):
    s=1.15;tunnel(c,KT,t,118*s,s,None,4200);x,y=KT.at(t,0);d=1.;metro(c,dict(MQ,s=s,dig=1.,lid=.3,sniff=.4),t,KT,None,3,5.8)
    R=random.Random(t//2);[F(c,poly([polar((x+90+R.uniform(-80,120),y-100+R.uniform(-190,190)),a+R.random()*6,R.uniform(10,30)) for a in(0,1.4,2.6,4.3)]),('#A8785A','#8A5A3C')[i%2]) for i in range(12)]
    # up there
    hx=x-150;hh=lerp(30,92,clamp((1750-y)/700.));G=Pic(c,5.);G.group([(B([(hx-420,792,0),(hx-200,790-hh*.6),(hx,790-hh),(hx+170,790-hh*.5),(hx+320,792,0),(hx+320,824,0),(hx-420,824,0)]),'#E8D9C2')],[(B([(hx+20,790-hh,0),(hx+60,826,0),(hx+340,826,0),(hx+340,760,0)]),'#C4B196')],lw=4.6);[ln(c,[(hx-120+i*70,790-hh*(.8-.2*abs(i-1))),(hx-100+i*70,806),(hx-126+i*70,822)],4,'#6E5A4A') for i in range(4)]
    kx=hx-190;ky=790-hh*.62;q=skq(t,kx,ky,s=.46,yaw=.6,nod=.5,m=mo(14,.5,-.4),hl=(-90.,-210.),kl='offen',bl=-1,hr=(92.,-190.),kr='zeig',ar=.9,br=1,**ey(-.05,.6,.8,1,.4,.3));c.save();c.translate(kx,ky);c.rotate(-14);c.translate(-kx,-ky);board(c,kx,ky+2,0,.54,0.,t,5.,t);kit(c,q,5.4/.7,t);cat(c,dict(at=(kx-24,ky-158),s=.42,lid=.4,px=.6,py=.6,ear=.5),5.6,t);c.restore()
    # what hops
    for i in range(9): X=700+i*620;u=clamp(1-abs(X-hx)/520.);j=abs(sin(t*.9+i))*46*u;(folk if i%3 else oldie)(c,('nene','biz','bad','foto')[i%4] if i%3==0 and i%4==0 else ('biz','foto','biz')[i%3] if i%3 else 'dede',dict(at=(X,800-j-hh*u*.5),s=.42,face=-1 if X>hx else 1,yaw=.3,brow=1.2*u,m=mo(9,.9*u,-.3 if u>.1 else .4),hl=(-70.,-240.) if u>.2 else None,hr=(70.,-240.) if u>.2 else None,kl='offen' if u>.2 else 'ruhe',kr='offen' if u>.2 else 'ruhe',bl=-1 if u>.2 else 1,br=1 if u>.2 else -1),6.4,t)
# ------------------------------------------------------------------ three stops
def visit(X,t0,tl,tof,sl=1.7):
    """up through the floor, level, and down again"""
    F0=165*sl
    def f(t):
        if t<tl: u=clamp((t-t0)/float(tl-t0));v=1-(1-u)**1.5;x=lerp(X-1900,X+F0,v);return (x,800.+950*clamp((X-320-x)/1500.)**1.35)
        if t<tof: return (X+F0+.0001*(t-tl),800.)
        w=t-tof;return (X+F0+26*w+1.6*w*w,800+2.2*w**1.9)
    return Trail(f,t0-4,tof+22,8)
LTR=visit(1050.,BRK-14,LEV,OFL);MTR=visit(1500.,BRKM-12,BRKM+12,OFM);NTR=visit(1100.,BRKN-12,BRKN+8,OFN)
def through(c,t,tr,X,brk,lev,of,op,cl,riders=None,q=None,s=1.7):
    """the train and its mess. gives back the door"""
    if t>=brk-14: tunnel(c,tr,t,118*s*.9,s,836,5000)
    d=EASE['soft'](clamp((t-op)/6.))*(1-EASE['soft'](clamp((t-cl)/5.)));mq=dict(MQ,s=s,dig=1. if t<lev or t>=of else 0.,door=d,sniff=1. if lev<=t<of else 0.,lid=.4,happy=0);q and mq.update(q)
    c.save();
    if t>=brk-14: metro(c,mq,t,tr,None,3,5.6)
    c.restore()
    if t>=brk: hx=X-430;heap(c,hx,812,330,clamp((t-brk)/5.));heap(c,X+440,812,210,clamp((t-brk-4)/5.)) if t>=of else None;dirt(c,hx+160,800,t,brk,20,1.5);dirt(c,hx,800,t,brk+4,14,1.2)
    if t>=of: dirt(c,X+430,800,t,of+2,16,1.3);dirt(c,X+430,800,t,of+7,14,1.2)
    return doorbox(X,800.,s)
def bath(c,t,k):
    X=1050.;TX0=820.;sing=t<RUM;u=clamp((t-BRK)/6.);pushed=t>=BRK
    tx=TX0+(0 if not pushed else 900*EASE['soft'](clamp((t-BRK)/10.)));ty=800-(0 if not pushed else 330*4*clamp((t-BRK)/12.)*(1-clamp((t-BRK)/12.)));ta=0 if not pushed else 14*sin(clamp((t-BRK)/12.)*pi)+6*(t>=BRK+12);wl_=1-EASE['soft'](clamp((t-RUM-2)/8.));out=t>=WLK
    d=through(c,t,LTR,X,BRK,LEV,OFL,OPL,CLL)
    def bader(x,y,st): folk(c,'bad',dict(at=(x,806. if y is None else y),s=1.02,face=-1 if t<INL and st else 1,yaw=.5,lid=.35,px=.5,m=mo(9,0,.1),step=st,hl=(-60.,-110.),hr=(56.,-128.),kr='flach',br=-1),5.2,t,hand=lambda G,wl,al,wr,ar:duck(G.c,wr[0]+10,wr[1]-8,.8,0,4.4))
    c.save();c.translate(tx,ty);c.rotate(ta)
    if not out:
        up=0 if not pushed else 40*sin(clamp((t-BRK)/12.)*pi);bq=Ch((L,dict(yaw=.2,lid=1.,hap=1,m=mo(15,.9,.2),brow=.6,hl=(-90.,-250.),kl='offen',bl=-1,hr=(110.,-190.),kr='flach',br=1,py=0.,px=0.),1,'hold'),(RUM+2,dict(yaw=.0,lid=0.,hap=1,m=mo(10,.2,-.3),brow=1.,hl=(-90.,-170.),kl='flach',bl=-1,hr=(100.,-170.),kr='flach',br=1,py=.9,px=0.),4,'pop'),(BRK,dict(yaw=.2,lid=-.1,hap=1,m=mo(13,1.1,-.6),brow=1.6,hl=(-100.,-280.),kl='offen',bl=-1,hr=(100.,-280.),kr='offen',br=1,py=-.2,px=.3),3,'snap'),(LEV+4,dict(yaw=-.7,lid=.05,hap=1,m=mo(9,0,-.2),brow=1.,hl=(-90.,-170.),kl='flach',bl=-1,hr=(100.,-170.),kr='flach',br=1,py=.0,px=-.8),6,'soft'),(OPL+4,dict(yaw=-.6,lid=.35,hap=1,m=mo(9,0,.2,.5),brow=(.6),hl=(-90.,-170.),kl='flach',bl=-1,hr=(100.,-170.),kr='flach',br=1,py=.0,px=-.6),6,'soft'))(t);folk(c,'bad',dict(bq,at=(0.,-6.-up),s=1.02,legs=0),5.2,t)
        if wl_>.02: F(c,B([(-236,-150-24*wl_,0),(-80,-158-30*wl_+5*sin(t*.5)),(90,-150-28*wl_-5*sin(t*.5)),(236,-150-24*wl_,0),(236,-120,0),(-236,-120,0)]),'#8FE4F2',.9);[F(c,ell(-190+i*46,-176*wl_-8*(i%3),30-(i%3)*6,24-(i%3)*5),'#FFFFFF') for i in range(9) if wl_>.4];wl_>.05 and duck(c,150+10*sin(t*.3),-172*wl_-0,.8,(t-RUM)*40 if t>=RUM+2 else 6*sin(t*.4),4.4)
    tub(c,0,0,5.2);c.restore()
    if L<=t<RUM: [note(c,TX0+120+i*46+10*sin(t*.3+i),470-((t*3+i*40)%120),1.,i) for i in range(3)]
    if RUM<=t<BRK: [F(c,ell(TX0+R_x,806,30,8),'#6E4430',.5) for R_x in(-200,150)]
    if out: goin(c,t,WLK,tx-60 if t<INL else 0,INL,d,bader)
def note(c,x,y,s,i=0,cl=INK): F(c,ell(x,y,13*s,10*s,-.4),cl);ln(c,[(x+11*s,y-4),(x+11*s,y-52*s)],5,cl);ln(c,[(x+11*s,y-52*s),(x+30*s,y-40*s)],7,cl) if i%2 else None
def opera(c,t,k):
    X=1500.;DX0=1120.;F(c,poly([(DX0-40,-900),(DX0+60,-900),(DX0+240,810),(DX0-220,810)]),'#FFF6D8',.20);F(c,ell(DX0+10,806,230,26),'#FFF6D8',.30);d=through(c,t,MTR,X,BRKM,BRKM+12,OFM,OPM,INM+6)
    lk=BRKM+4<=t<OPM+4;o=1.15+.12*sin(t*1.4)
    def div(x,y,st): folk(c,'diva',dict(at=(x,806. if y is None else y),s=1.02,yaw=.5 if t>=BRKM+2 else 0.,lid=1. if not lk else .1,px=.9,brow=.9,m=mo(17,o,.1),step=st,hl=(-120.,-250.),kl='offen',bl=-1,hr=(116.,-250.+8*sin(t*.5)),kr='offen',br=1,bob=-3*abs(sin(t*.5)) if st else 0.),5.4,t)
    if t<INM+9: goin(c,t,OPM+4,DX0,INM,d,div)
    if t<INM: [note(c,(DX0 if t<OPM+4 else lerp(DX0,d[0],(t-OPM-4)/float(INM-OPM-4)))+150+i*60+14*sin(t*.3+i),430-((t*4+i*50)%190),1.3,i,'#FFE9B8') for i in range(4)]
    # the stalls: they think it's meant to be like that
    cl=t>=BRKM+8
    for i in range(16): x=-150+i*150;b_=10*abs(sin(t*.8+i*1.3)) if cl else 0;F(c,ell(x,1130-b_,58,66),'#1A0A18');F(c,rrect(x-84,1170-b_,168,200,50),'#1A0A18');[F(c,p,'#1A0A18') for sg in(-1,1) for p in[tube([(x+sg*70,1200),(x+sg*(66 if cl else 74),1080 if cl else 1230),(x+sg*(10+26*abs(sin(t*1.1+i))) if cl else x+sg*70,1010 if cl else 1260)],[18,14,12])] if cl]
    if cl: [F(c,ell(lerp(300+i*260,900+i*60,u),lerp(1000,600,u)-260*4*u*(1-u),16,14),('#E8423F','#FF9DB4','#FFFFFF')[i%3]) for i in range(6) for u in[clamp((t-BRKM-10-i*3)/16.)] if 0<u<1]
def museum(c,t,k):
    X=1100.;DX0=1060.;d=through(c,t,NTR,X,BRKN,BRKN+8,OFN,OPN_,OFN-4);G=Pic(c,5.)
    # somebody who should be watching
    cx=1820.;G.group([(R_(cx-46,700,92,14),'#8A5E48'),(R_(cx-46,560,12,150),'#8A5E48'),(R_(cx-40,714,10,88),'#8A5E48'),(R_(cx+28,714,10,88),'#8A5E48')]);folk(c,'foto',dict(at=(cx+6,806.),s=1.0,p=(0.,40.),c=(-6.,44.),h=(-2.,54.),fl=(26.,0.,0.),fr=(60.,0.,0.),lid=1.,tilt=.2,m=mo(8,.35+.2*sin(t*.2),0),hl=(-20.,-90.),hr=(36.,-96.)),5.,t)
    F(c,R_(DX0-420,770,840,32),'#8A5E48') if t<BRKN else None
    if t<BRKN: dino(c,DX0,770.,1.35,4.8,.0,t)
    elif t<OPN_-2: u=clamp((t-BRKN)/8.);dino(c,DX0+20,770-240*sin(pi*min(1,u*.62))-0*u if u<1 else 800-184*1.7+6,1.35 if 1 else 1,4.8,.6*abs(sin(t*.9)),t,6*sin(t*.8)*(1-clamp((t-BRKN-8)/6.)))
    else: # it packs itself
        u=clamp((t-OPN_+2)/14.);BN='#F6EACB';dx,dy=d[0]+d[2]/2,d[1]+d[3]-20
        if u<1:
            R=random.Random(3)
            for i in range(26): v=clamp(u*1.7-i*.026);x0,y0=DX0-380+i*30,480-90*sin(i*.5);x=lerp(x0,dx,v);y=lerp(y0,dy,v**2)-160*4*v*(1-v)*.4;v<1 and (c.save(),c.translate(x,y),c.rotate(i*40+t*24),Pic(c,4.6).group([(tube([(-30,0),(30,0)],[7,7],False),BN)]+[(ell(a,b,9,9),BN) for a in(-32,32) for b in(-6,6)]),c.restore())
            v=clamp(u*1.2);v<1 and (c.save(),c.translate(lerp(DX0+290,dx,v),lerp(150,dy,v**2)-120*4*v*(1-v)*.5),c.rotate(v*300),c.scale(1.2,1.2),Pic(c,4.6).group([(B([(-30,-6),(-20,-46),(30,-58),(100,-30),(160,-14),(166,14),(120,24),(30,28),(-16,24)]),BN)]+[(poly([(46+j*20,20),(60+j*20,20),(54+j*20,40)]),BN) for j in range(6)]),F(c,ell(16,-22,15,17),INK),F(c,ell(70,-12,14,8),INK),c.restore())
# ------------------------------------------------------------------ on board
def inside(c,t,k):
    """nobody looks at anybody. it's the underground"""
    sy=8*sin(t*.55);F(c,R_(-1200,-700,2400,1400),'#8E7888');F(c,R_(-1200,-700,2400,230),'#6E5A6A');F(c,R_(-1200,260,2400,500),'#4C3C4C');[F(c,R_(-1200+i*170,260,6,500),'#3E3040') for i in range(15)]
    for i in range(6): X=-1000+i*420;F(c,rrect(X-150,-380,300,270,34),'#4C3C4C');F(c,rrect(X-134,-364,268,238,26),'#3C2622');c.save();c.clipPath(rrect(X-134,-364,268,238,26),True);R=random.Random(i);[F(c,ell(X-134+((R.uniform(0,900)-t*38)%900)-300,-364+R.uniform(0,238),R.uniform(14,40),R.uniform(10,28)),('#6E4430','#8A5A3C','#A8785A')[j%3]) for j in range(9)];(i+t//22)%5==0 and F(c,rrect(X-90,-280,160,40,20),'#F6EACB');c.restore()
    F(c,R_(-1200,96,2400,48),'#F59AA6');F(c,R_(-1200,-40,2400,40),'#F59AA6');F(c,R_(-1200,140,2400,16),'#CC6478');ln(c,[(-1200,-440),(1200,-440)],10,'#C9D2DE');[ (ln(c,[(-980+i*280,-440),(-980+i*280+sy,-360)],6,'#C9D2DE'),c.drawPath(ell(-980+i*280+sy,-334,24,28),skia.Paint(AntiAlias=True,Color=col('#FFC83D'),Style=skia.Paint.kStroke_Style,StrokeWidth=10))) for i in range(8)]
    lw=5.6;r=lambda ph:2.4*sin(t*.55+ph);by=lambda ph:4*abs(sin(t*.9+ph))
    np_=lambda G,wl,al,wr,ar:(G.group([(B([(wl[0]-8,wl[1]-56,0),(6,wl[1]-48,0),(wr[0]+8,wr[1]-56,0),(wr[0]+8,wr[1]+40,0),(6,wr[1]+46,0),(wl[0]-8,wl[1]+40,0)]),'#FFF6E6')],[(R_(6,wl[1]-70,70,130),'#D3C6B8')]+[(R_(wl[0]+4+j*38,wl[1]-38+i*15,27,6),'#8F98AE') for j in range(2) for i in range(5)]))
    dino(c,470.,262-by(2),1.10,5.,.10+.08*sin(t*.4),t,r(1.));
    folk(c,'biz',dict(at=(-700.,330-by(0)),s=1.12,rot=r(0),p=(0.,40.),c=(0.,42.),h=(0.,48.),fl=(16.,0.,0.),fr=(60.,0.,0.),lid=.4,py=.6 if not SW<=t<SW+12 else 0.,px=0. if not SW<=t<SW+12 else .9,yaw=0. if not SW<=t<SW+12 else .5,brow=.0 if not SW<=t<SW+12 else .8,hl=(-36.,-170.),kl='griff',al=-1.,bl=1,hr=(44.,-170.),kr='griff',ar=-2.1,br=-1,m=mo(8,0,-.1)),lw,t,hand=np_)
    trolley_(c,-470,330-by(1),1.5,0.,0.,t);oldie(c,'nene',dict(at=(-330.,330-by(1)),s=1.5,rot=r(.4),yaw=.2,px=.4,m=mo(13,0,1.),brow=.5,hl=(-74.,-66.),hr=(62.,-60.),lid=0.),lw,t)
    folk(c,'bad',dict(at=(-40.,330-by(.6)),s=1.12,rot=r(.8),yaw=.2,lid=.4,px=-.3,m=mo(8,0,.2),hl=(-70.,-120.),hr=(40.,-140.),kr='flach',ar=-.2,br=-1),lw,t,hand=lambda G,wl,al,wr,ar:duck(G.c,wr[0]+14,wr[1]-8,.85,0,4.4));[F(c,ell(-60+a,330-by(.6)-170+((t*3+a*5)%160),6,8),'#8FE4F2') for a in(-30,10,50)]
    o=.5+.5*abs(sin(t*.3));folk(c,'diva',dict(at=(250.,336-by(1.4)),s=1.12,rot=r(1.2),yaw=-.1,lid=1.,m=mo(9,o*.8,.3),brow=.7,hl=(-90.,-150.),hr=(96.,-(330.+0)),kr='griff',ar=-pi/2,br=1),lw,t);[note(c,300+i*50+10*sin(t*.3+i),-190-((t*2+i*40)%90),1.,i) for i in range(2)]
# ------------------------------------------------------------------ after it
