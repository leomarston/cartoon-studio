"""Episode 1, "The Button", 2:45 to 3:25: he fishes in the sleeping mouth, and then he goes in himself. Seven shots."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from escape import *;from night import _LT as _LT_
MX0,GY=300.,955.                                            # the monster; the line he walks on
S0=1.18
def snore(t): u=(t%64)/64.;return ez('io',u/.45) if u<.45 else 1-ez('io',(u-.45)/.42) if u<.87 else 0.
def wind(t): return -cos(2*pi*((t%64)/64.-.225))*-1                    # +1 = he breathes in, -1 = out
def sleeper(c,t,w=LW,j=None,**k):
    a=snore(t);out=(t%64)/64.>.45;fl=.05*sin(t*2.7) if out and (t%64)/64.<.85 else 0;q=dict(hx=150,hy=-78-10*a,hr=.06-.05*a,jaw=(.16+.46*a if j is None else j)+fl,lid=(1.,1.),lida=(0,0),bag=.55+.55*a,bagsway=.05*sin(t*.1),pole=.12-.10*a,sy=1+.03*a,sx=1-.02*a,look=(0,0),roll=t*.002);q.update(k);vrm(c,MX0,t=t,w=w,**q)
def zz(c,t):
    """what a snore looks like without letters: a small ring of dust that leaves the nose"""
    for k in range(3):
        u=((t-k*64)%192-30)/60.
        if 0<u<1: x,y=MX0+520+90*u+16*sin(u*9),760-190*u;r=(9+16*u);Pen(c,3.4).stroke(cr(ellp(x,y,r*1.1,r),True),3.6*(1-u)+.8,True,col='#8C93B4')
def fbun(c,x,t,s=1.15,y=GY,up=0.,w=LW,sh=True,**k): sh and shadow(c,x-10,y+3,112*s*k.get('sx',.86),14*s,'#0C0B14',.45);return fluff(c,x,y,s,w,-1,seed=1,**{**dict(btn=0,hide='ck',sx=.86,thread=t*.09),'up':up,**k})
wx=lambda x,s,q:(x-q[0]*s,GY+q[1]*s)
def line_(c,L,w=3.4): Pen(c,w).stroke(cr(L,False,8),w,False,col='#D9AE57')
def hook(c,x,y,a=0.,s=1.,w=LW): P=Pen(c,w*.8);X=cr(R_([(0,-26),(8,-20),(9,4),(2,20),(-10,18),(-12,4),(-8,-4)],a,x,y,s),False,6);P.stroke(X,4.2*s+P.w*1.2,False);P.stroke(X,4.2*s,False,col='#D8D2C4')
def brushy(c,x,y,a,s=1.,w=LW):
    P=Pen(c,w);T=lambda L:R_(L,a,x,y,s);P.shape(T([(-20,-250),(20,-250),(24,-180),(20,-150,0),(-20,-150,0),(-24,-180)]),'#E9E3D6',w*.8) if 0 else None
    P.shape(T([(-9,0),(-13,-120),(-8,-200),(-12,-290),(0,-306),(12,-290),(9,-200),(13,-120),(9,0),(0,8)]),'#C4604F');[P.shape(T([(9+0,-288+i*15,0),(44,-290+i*15,0),(44,-279+i*15,0),(10,-277+i*15,0)]),('#E9E3D6','#9FC3C9')[i%2],w*.6) for i in range(6)]
def specs(c,x,y,a,s=1.,w=LW,glass=.25):
    P=Pen(c,w);T=lambda L:R_(L,a,x,y,s)
    for q in(-44,44): X=P.pts(T(ellp(q,0,38,36)),True);c.drawPath(topath(X),fillp('#BFD9E4',glass));P.stroke(X,9.,True);P.stroke(X,4.4,True,col='#B0763C')
    X=np.array(T([(-8,-4),(0,-12),(8,-4)]));P.stroke(cr(X,False),9.,False);P.stroke(cr(X,False),4.4,False,col='#B0763C');[(P.stroke(np.array(T([(q*82,-6),(q*104,-14)])),9.,False),P.stroke(np.array(T([(q*82,-6),(q*104,-14)])),4.4,False,col='#B0763C')) for q in(-1,1)]
PLK=1420.
def plank(c,cam):
    """the one that talks"""
    f=lambda X,y:cam[0]+(X-cam[0])*dk(y);X0=PLK-60;L=[(f(X0,770),770),(f(X0+170,770),770),(f(X0+170,1090),1090),(f(X0,1090),1090)];c.drawPath(topath(np.array(L)),fillp('#5E5767'));P=Pen(c,3.6);P.stroke(np.array(L),3.4,True,col=NIGHT.line);[c.drawCircle(f(X0+q,y),y,5*dk(y),fillp(NIGHT.line)) for q in(26,144) for y in(792,1060)]
def f1(t):
    cam=KF(t,[(0,(1010,610,.80)),(110,(980,620,.86))]);fr,c=nbegin(cam);plank(c,cam);X=KF(t,[(0,2130.),(36,1580.,'lin'),(60,1580.),(74,1236.,'lin'),(200,1236.)])
    b=dict(mouth='flat',look=(.7,.1),eye=(bl(t,46),)*2,earN=(-.5,.4,1.),earF=(.35,.3,1.),hN=(-86,-60,'rest',.3),hF=(70,-150,'fist',.2),eN=.8,eF=-.8,lean=-.02);up=0.
    if t<36: a=t*.42;b.update(fN=(-20+40*cos(a),-3-46*max(0,sin(a)),-.5*max(0,sin(a))),fF=(40-40*cos(a),-3-46*max(0,-sin(a)),-.5*max(0,-sin(a))),up=5*abs(sin(a)),hN=(-80,-110+12*sin(a),'rest',.5),eye=(1.05,1.05))
    if 36<=t<58: b.update(look=KF(t,[(38,(.3,.9),'io'),(46,(.3,.9)),(51,(.9,-.2),'io'),(56,(.9,-.2)),(58,(.4,.7))]),mouth='flat',earN=(-.7,.6,1.),earF=(.5,.5,1.))
    if 58<=t<76:
        u=(t-60)/14.;up=230*4*max(0,min(1,u))*(1-max(0,min(1,u)))/1.15 if t>=60 else 0;b.update(sy=.80 if t<60 else 1.12,sx=.98 if t<60 else .80,mouth='flat',earN=(-.3+.9*(u-.5),.2,1.1),earF=(.2+.9*(u-.5),.2,1.1),fN=(-50,-4+10*(t>=60),-.3),fF=(70,-10+14*(t>=60),.2),hN=(-110,-150,'open',0.),eye=(1.1,1.1))
    if t>=74: z=math.exp(-(t-74)*.3);b.update(sy=1-.22*z,sx=.86+.12*z,look=(.9,-.2),eye=(1.15,1.15) if t<90 else (bl(t,96),)*2,earN=(-.3-.5*z,.3,1.),earF=(.2+.5*z,.3,1.),mouth='grit' if t<88 else 'flat')
    up=b.pop('up',up)
    with nlayer(c):
        sleeper(c,t);h=wx(X,1.15,b['hF'][:2]);fbun(c,X,t,up=up,w=LW*1.05,**b);hook(c,h[0]-10,h[1]-up*1.15-24,.2,1.1)
    zz(c,t);flakes(c,[(10+i*14,X+90,GY-120,.7,8) for i in range(6)] if 0 else [(8,1990,850,.6,9),(28,1690,840,.6,9),(66,1400,700,.8,10),(80,1300,820,.7,9)],t)
    return nend(fr,cam,t)
BX_=1100.
def f2(t):
    """his breath: in, out. and a thread that is longer than one thinks"""
    cam=cuts(t,[(0,(960,770,1.45),(970,770,1.52)),(62,(1080,800,2.1),(1080,798,2.2))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);v=wind(t);X=BX_-34*v*(t<62);g=lambda k:.55*v*(1 if t<62 else .4)*k
    b=dict(mouth='flat',look=(.8,-.1),eye=(bl(t,20),)*2,earN=(-.30+g(1.5),.2+.6*v*(t<62),1.02),earF=(.24+g(1.4),.2+.6*v*(t<62),1.02),lean=.16*v*(t<62),hN=(-100,-40,'rest',.2),hF=(92,-70,'fist',.2),eN=.8,eF=-.8)
    if t<62 and abs(v)>.6: b.update(eye=(.95,.95),mouth='grit' if v<-.75 else 'flat')
    hk=None
    if t>=62:
        P_=[70,82,94,106];n=sum(t>=q for q in P_);u=(t-P_[n-1])/12. if n else 0;u=min(1,u);sx=.86-.025*n;pull=ez('io',u) if n else 0
        b.update(look=(-.35,.6),sx=sx,mouth='flat' if n<1 else 'grit' if u<.6 else 'flat',hF=(20+96*pull,-100-10*pull,'fist',.3),eF=-.6,over='F',hN=(-40+20*(1-pull),-96+10*pull,'fist',-.4),eN=.7,rot=-.05*pull,earN=(-.35-.2*pull,.4,1.),earF=(.3-.2*pull,.4,1.),eye=(1.,1.))
    with nlayer(c):
        sleeper(c,t,w);fbun(c,X,t,w=w*1.05,**b)
        if t<62: h=wx(X,1.15,b['hF'][:2]);hook(c,h[0]-10,h[1]-24,.2,1.1,w)
        else:
            q0=wx(X,1.15,(-34,-104));h1=wx(X,1.15,b['hF'][:2]);h2=wx(X,1.15,b['hN'][:2]);line_(c,[q0,((q0[0]+h1[0])/2,(q0[1]+h1[1])/2+6),h1],3.2);L=max(0,n-1)+pull*(n>0);L_=[h1]+[(h1[0]-20-24*sin(i*1.9)-6*i,h1[1]+18+i*15) for i in range(1,int(4+L*3))]+[(h1[0]-60-14*L,GY+6)];line_(c,L_,3.2);[line_(c,[(h1[0]-60-14*L+34*cos(a+i)*(1+.12*i),GY+8+7*sin(a+i)*(1+.12*i)-3*i) for a in np.linspace(0,2*pi,12)],3.) for i in range(int(L*1.6))];hook(c,h1[0]-70-16*L,GY-2,1.5,1.1,w)
    if t<62: zz(c,t)
    flakes(c,[(74,X+40,830,.8,8),(86,X+60,840,.7,8),(98,X+30,820,.9,9)],t)
    if t<62:                                                     # one sees the wind
        for i in range(9): u=((hs(i,1)+t*.05*(1 if v>0 else -1))%1);y=800+190*hs(i,3);x=880+620*u;a=.5*abs(v)*sin(pi*u);dash(c,x,y,x+90,y-4,5,'#C9D3EA',a)
    return nend(fr,cam,t)
def mouthp(t,j): return MX0+(150+205)*S0,905-(78-52)*S0-10
def angler(t,**k): return {**dict(sx=.76,mouth='flat',look=(.8,.05),eye=(bl(t,40),)*2,earN=(-.36,.3,1.),earF=(.26,.25,1.),hN=(-4,-62,'fist',-.3),hF=(96,-70,'fist',.1),eN=.9,eF=-.8,over='F',sy=.94),**k}
def cast(t,t0,X,s=1.15):
    """the hook flies from his hand into the mouth"""
    a=wx(X,s,(60,-250));m=mouthp(t,0);u=min(1,max(0,(t-t0)/8.));return a[0]+(m[0]-a[0])*u,a[1]+(m[1]-a[1])*u-120*4*u*(1-u)*.5
def f3(t):
    X=1190.;cam=cuts(t,[(0,(960,760,1.40),(966,762,1.46)),(34,(1120,800,2.0),(1120,798,2.1)),(58,(1000,760,1.42),(1004,758,1.46))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);T=[14,58,80];b=angler(t);tug=0;m=mouthp(t,0);hk=None;tt=t+20
    if t<T[0]: a=t*.75;b.update(hF=(70+20*sin(a),-190,'fist',.0),eF=.5,look=(.5,-.7),earN=(-.5+.2*sin(a),.4,1.),earF=(.3+.2*sin(a),.4,1.));h=wx(X,1.15,b['hF'][:2]);hk=(h[0]+70*cos(-a*1.3),h[1]-30+26*sin(-a*1.3))
    elif t<T[0]+8: b.update(hF=(150,-150,'open',-.1),eF=.4,lean=.12);hk=cast(t,T[0],X)
    elif t<T[1]: b.update(fF=(50,-3,-.22*max(0,sin(t*.7))),look=(.8,.05) if t<44 else (.05,.05));t>=46 and b.update(eye=(.95,.95),lid=(.3,.3))
    elif t<T[2]:
        k=(t-T[1])*.9;p=ez('io',(t-T[1]-4)/16.);tug=1;b.update(lid=(0,0),eye=(1.18,1.18) if t<T[1]+5 else (1.,1.),earN=(-.1,-.1,1.12) if t<T[1]+5 else (.25,.4,1.05),earF=(.1,.1,1.12) if t<T[1]+5 else (.7,.4,1.05),lean=-.24*p,bend=-.12*p,mouth='o' if t<T[1]+5 else 'grit',m=.6,hF=(110-40*p+18*sin(k),-90,'fist',.1),hN=(40-60*p-18*sin(k),-84,'fist',-.2),fF=(76*p+44*(1-p),-4,-.35*p),fN=(-26,0,0.))
    else: b.update(look=KF(t,[(80,(.2,-.9)),(88,(.2,-.9)),(94,(-.9,.4),'io'),(112,(-.9,.4))]),mouth='o' if t<90 else 'flat',m=.6,earN=(-.4,.3,1.),earF=(.3,.3,1.),lid=(0,0) if t<100 else (.28,.28),lean=0)
    with nlayer(c):
        sleeper(c,tt,w,j=.52 if T[0]+4<=t<T[2] else None)
        if t>=T[2]:                                              # a toothbrush
            u=min(1,(t-T[2])/14.);x=m[0]+(1440-m[0])*u;y=m[1]+(GY+6-m[1])*u-460*4*u*(1-u)*.8;a=-5.4*(1-u)+1.35+(0 if u<1 else .18*math.exp(-(t-94)*.3)*sin((t-94)*1.2));brushy(c,x+(110 if u==1 else 60),y-(4 if u==1 else -30),a,.95,w)
        fbun(c,X,t,w=w*1.05,**b);h=wx(X,1.15,b['hF'][:2]);h2=wx(X,1.15,b['hN'][:2]);q0=wx(X,1.15,(-34,-104));line_(c,[q0,h2,h],3.2)
        if t<T[2]:
            e=hk or (m[0]+20,m[1]);sag=0 if tug else 46;line_(c,[h,((h[0]+e[0])/2,(h[1]+e[1])/2+sag),e],3.2);hk and hook(c,e[0],e[1]+8,.3,1.1,w)
            if tug: [dash(c,h[0]-30-50*i,h[1]-34+6*i,h[0]-50-50*i,h[1]-60+6*i,5,'#F0ECF4') for i in range(3)] if (t//3)%2 else None
    zz(c,tt) if t<T[1] else None
    return nend(fr,cam,t)
def f4(t):
    """a pair of glasses"""
    X=1190.;cam=cuts(t,[(0,(1000,760,1.42),(1004,758,1.46)),(34,(1160,770,2.3),(1160,768,2.45)),(82,(1040,770,1.5),(1040,770,1.54))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);m=mouthp(t,0);b=angler(t,sx=.72,look=(.8,.05));tt=t+140
    if t<8: hk=cast(t,0,X);b.update(hF=(150,-150,'open',-.1),eF=.4,lean=.12)
    elif t<16: hk=(m[0]+20,m[1])
    elif t<28: p=ez('io',(t-16)/12.);k=t*.9;hk=(m[0]+20,m[1]);b.update(eye=(1.1,1.1),earN=(.25*p,.4,1.05),earF=(.3+.4*p,.4,1.05),lean=-.24*p,bend=-.12*p,mouth='grit',hF=(110-40*p+18*sin(k),-90,'fist',.1),hN=(40-60*p-18*sin(k),-84,'fist',-.2),fF=(76*p+44*(1-p),-4,-.35*p),fN=(-26,0,0.))
    else: hk=None
    on=36<=t<70
    if t>=28: b.update(hF=(116,-40,'rest',-.1),hN=(-98,-36,'rest',.2),over='',sy=1.,look=(.3,-.8) if t<36 else (0,0),mouth='flat',eye=(1.,1.))
    if on: b.update(es=1.34,eye=(1.12,1.12) if t not in(50,51,52) else (.05,.05),pup=1.3,look=KF(t,[(36,(0,0)),(54,(0,0)),(58,(.7,0.),'io'),(64,(-.7,0.),'io'),(70,(0,0),'io')]),mouth='o' if t<44 else 'smile',m=.4,earN=(-.6,.8,1.),earF=(.5,.8,1.),bend=.03)
    if t>=70: b.update(look=KF(t,[(70,(0,0)),(76,(-.3,.8),'io'),(90,(-.3,.8)),(94,(.8,.0),'io')]),hF=KF(t,[(70,(60,-140)),(80,(130,-60),'io'),(92,(120,-10),'io'),(98,(116,-40),'io')])+('fist',.1),eF=-.7,lid=(.15,.15),mouth='flat')
    with nlayer(c):
        sleeper(c,tt,w,j=.52 if 4<=t<28 else None);brushy(c,1550,GY+2,1.35,.95,w);fbun(c,X,t,w=w*1.05,**b);h=wx(X,1.15,b['hF'][:2]);h2=wx(X,1.15,b['hN'][:2]);q0=wx(X,1.15,(-34,-104))
        if hk: line_(c,[q0,h2,h],3.2);line_(c,[h,((h[0]+hk[0])/2,(h[1]+hk[1])/2+(0 if t>=16 else 40)),hk],3.2);t<8 and hook(c,hk[0],hk[1]+8,.3,1.1,w)
        G=(X-40*1.15,GY-148*1.15)
        if 28<=t<36: u=(t-28)/8.;specs(c,m[0]+(G[0]-m[0])*u,m[1]+(G[1]-m[1])*u-260*4*u*(1-u),5*(1-u),1.10,w)
        elif on: specs(c,G[0]+2,G[1]-4+(4*math.exp(-(t-36)*.4)*sin((t-36)*1.6)),.03,1.12,w,.18)
        elif t>=70: h=wx(X,1.15,b['hF'][:2]);u=min(1,(t-70)/22.);specs(c,*(h if t<92 else (X-138,GY-24)),-.3+.3*u,1.0 if t<92 else 1.,w)
    return nend(fr,cam,t)
def tongue_(c,A,B,w,k=0.):
    n=9;P=Pen(c,w);Q=[(A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u+k*34*sin(u*pi*2)+(1-k)*20*sin(u*pi)) for u in np.linspace(0,1,n)];P.tube(Q,[86,80,72,66,62,60,62,58,34],'#A5323F',ends=(False,True));X=cr(Q,False,6);d=np.gradient(X,axis=0);l=np.hypot(d[:,0],d[:,1])+1e-9
    for i in range(3,len(X)-6,6): nx,ny=d[i][1]/l[i],-d[i][0]/l[i];P.stroke(cr([(X[i][0]+nx*24,X[i][1]+ny*24),(X[i][0]+d[i][0]/l[i]*10,X[i][1]+d[i][1]/l[i]*10),(X[i][0]-nx*24,X[i][1]-ny*24)],False),4.,False,(.1,.1),col='#D9C49A')
def f5(t):
    """third try: something big, and it is still attached"""
    X=1190.;cam=cuts(t,[(0,(1000,770,1.40),(1004,768,1.50)),(74,(1010,790,1.75),(1014,790,1.80))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);m=mouthp(t,0);b=angler(t,sx=.68);hk=None;tt=t+20;X2=X;up=0.
    if t<8: hk=cast(t,0,X);b.update(hF=(150,-150,'open',-.1),eF=.4,lean=.12)
    elif t<18: hk=(m[0]+20,m[1])
    elif t<58:
        p=KF(t,[(18,0.),(30,.4,'io'),(34,.34),(46,1.,'io'),(58,1.06)]);k=t*.8;X2=X+150*p;tip=(m[0]+40+230*p+5*sin(k*2),m[1]-34*p);b.update(eye=(1.1,1.1) if t<44 else (1.2,1.2),earN=(.35*p,.4,1.05),earF=(.3+.5*p,.4,1.05),lean=-.30*p,bend=-.14*p,mouth='grit' if t<48 else 'o',m=.7,hF=(110-30*p+14*sin(k),-90,'fist',.1),hN=(40-50*p-14*sin(k),-84,'fist',-.2),fF=(84*p+44*(1-p),-4,-.35*p),fN=(-26+14*sin(k),0,0.),look=(.8,.0))
    elif t<64: u=(t-58)/6.;X2=1340+(985-1340)*ez('in',u);up=60*sin(pi*u);b.update(eye=(1.25,1.25),mouth='scream',m=1.,lean=.4,earN=(-1.2,-.3,1.15),earF=(-.9,-.3,1.15),hF=(170,-130,'fist',.1),hN=(120,-120,'fist',.1),fN=(-90,-20,.4),fF=(-40,-30,.4),look=(.8,0.));tip=(m[0]+270-250*ez('in',u),m[1]-30)
    else:
        z=math.exp(-(t-64)*.3);X2=985.+KF(t,[(64,0.),(92,0.),(104,92.,'io')]);b.update(hF=(116,-40,'rest',-.1),hN=(-98,-36,'rest',.2),over='',sy=1-.25*z,sx=.68+.25*z,eye=(1.2,1.2) if t<92 else (bl(t,104),)*2,look=(.9,-.4) if t<92 else (-.3,.8),mouth='grit' if t<80 else 'flat',earN=(-.9+.5*min(1,(t-64)/30.),.6,1.),earF=(.6,.6,1.))
        if 96<=t<110: b.update(hN=(-86,-14,'open',.3) if t<104 else (-74,-66,'fist',.3),eN=.6,look=(-.6,.9),lean=-.05)          # the clip goes back where it lives
        if t>=110: b.update(hide='c',look=(-.3,.8))
        if t>=114: b.update(hF=(66,-96,'fist',2.2),eF=-.8,over='F',hN=(-60,-92,'fist',-.3),hide='c')
    with nlayer(c):
        brushy(c,1550,GY+2,1.35,.95,w);specs(c,1330,GY-24,0,1.,w);j=.52 if 4<=t<64 else KF(t,[(64,.5),(66,.02,'in'),(69,.30),(72,.02),(76,.26),(79,.02),(84,.05),(120,.10)]);sleeper(c,tt,w,j=j,hr=.06 if t<64 or t>84 else .02+.06*sin(t*1.1))
        if 18<=t<64: tongue_(c,(m[0]-40,m[1]+18),tip,w,.2 if t<46 else 0.);hook(c,tip[0]-4,tip[1]-14,1.7,1.1,w)
        fbun(c,X2,t,up=up,w=w*1.05,**b);h=wx(X2,1.15,b['hF'][:2]);h2=wx(X2,1.15,b['hN'][:2]);q0=wx(X2,1.15,(-34,-104))
        if t<64: e=hk or (tip[0]+6,tip[1]-18);line_(c,[q0,h2,(h[0],h[1]-up)],3.2);line_(c,[(h[0],h[1]-up*1.15),((h[0]+e[0])/2,(h[1]+e[1])/2+(30 if t<18 else 0)),e],3.2);t<8 and hook(c,e[0],e[1]+8,.3,1.1,w)
        elif t>=114: line_(c,[h2,((h[0]+h2[0])/2,h[1]+18),h],3.2);line_(c,[h,(h[0]-12,h[1]+30),(h[0]-4,h[1]+52)],3.2)
        if 66<=t<92: a=(t-66);x=1000+a*7.;y=min(GY-10,700+a*a*1.5);hook(c,x,y,a*.6 if y<GY-10 else 1.5,1.1,w)
        elif 92<=t<104: hook(c,1120,GY-10,1.5,1.1,w)
    return nend(fr,cam,t)
def f6(t):
    """nobody else is going to do it"""
    X=KF(t,[(0,1010.),(128,1010.),(136,960.,'io'),(200,960.)]);cam=cuts(t,[(0,(1000,790,1.72),(1000,788,1.80)),(38,(1500,560,.62),(1490,560,.64)),(66,(1040,760,2.35),(1036,760,2.55)),(124,(930,800,1.95),(925,800,2.0))]);w=LW*min(1.,1.95/cam[2])*(1.5 if 38<=t<66 else 1.);fr,c=nbegin(cam);tt=t+4;v=wind(tt)*.35
    b=dict(sx=.68,mouth='flat',look=(.8,.0),eye=(bl(t,14,112),)*2,earN=(-.42+v,.4,1.),earF=(.30+v,.35,1.),hN=(-90,-40,'rest',.2),hF=(108,-42,'rest',-.1),eN=.8,eF=-.8,sy=1+.012*sin(t*.12))
    if 28<=t<66: b.update(look=KF(t,[(28,(.8,0.)),(35,(-.9,-.1),'io'),(66,(-.9,-.1))]),earN=(-.7,.5,1.),earF=(.1,.5,1.))
    if 66<=t<124:
        b.update(look=KF(t,[(66,(-.6,0.)),(74,(.7,.05),'io')]))
        a=KF(t,[(80,(-90,-40)),(90,(-16,-216),'io'),(94,(-22,-206)),(98,(-10,-212)),(102,(-20,-206)),(108,(-16,-210)),(118,(-90,-40),'io'),(200,(-90,-40))]);b.update(hN=(a[0],a[1],'flat' if 84<t<114 else 'rest',-.9 if 84<t<114 else .2),eN=-.9 if 84<t<114 else .8)
        if t>=92: d=ez('io',(t-94)/14.);b.update(look=(.7-.6*d*(t<112),.05-.95*d*(t<112)),earN=(-.42-.6*d,.4+.7*d,1.),earF=(.30+.5*d,.35+.7*d,1.),browa=(-.35*d,.35*d),brow=(.03,.03))
    if t>=124: z=KF(t,[(116,0.),(126,1.,'io')]);b.update(earN=(-1.02+.75*z,1.1-.9*z,1.),earF=(.8-.6*z,1.05-.85*z,1.),look=(.9,.1),sy=1+.05*sin(pi*min(1,max(0,(t-126)/14.))),mouth='flat',lean=.10*z)
    with nlayer(c): brushy(c,1550,GY+2,1.35,.95,w);specs(c,1330,GY-24,0,1.,w);sleeper(c,tt,w);fbun(c,X,t,w=w*1.05,hide='c',**b)
    zz(c,tt);return nend(fr,cam,t)
def f7(t):
    """onto the lip"""
    cam=cuts(t,[(0,(800,800,1.75),(790,800,1.85))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam)
    with nlayer(c):
        brushy(c,1550,GY+2,1.35,.95,w);specs(c,1330,GY-24,0,1.,w);sleeper(c,30,w,hy=-150,hr=-.02,jaw=KF(t,[(0,.66),(40,.84)]))
        x=KF(t,[(0,960.),(8,900.,'lin'),(18,800.,'io'),(30,760.,'io'),(60,760.)]);y=KF(t,[(0,GY),(8,GY),(13,GY-70,'out'),(18,GY-30.,'in'),(26,GY-62,'io'),(30,GY-52),(60,GY-52)]);d=KF(t,[(18,0.),(34,1.)])
        c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#%02X%02X%02X'%(int(255-80*d),int(255-90*d),int(255-70*d)))));b=dict(btn=0,hide='c',sx=.68,mouth='flat',look=(.9,.1) if t<30 else (.9,.5),earN=(-.4,.3,1.),earF=(.25,.3,1.),hN=(-90,-60,'open',.2),hF=(116,-70,'flat',-.2),eN=.8,eF=-.8,thread=t*.1,eye=(1.1,1.1))
        if 7<=t<20: b.update(hN=(-110,-150,'open',0.),hF=(130,-150,'open',0.),earN=(-.1,.3,1.1),earF=(.5,.3,1.1))
        fluff(c,x,y,1.10,w*1.05,-1,seed=1,**b);c.restore()
    return nend(fr,cam,t)
def f8(t):
    """from inside: the night is a gap between two rows of teeth, and it closes"""
    fr=Frame('#000000');c=fr.c;op=KF(t,[(0,1.05),(10,1.12),(50,1.0),(55,.0,'in'),(57,.10,'out'),(60,.0)]);sh=16*max(0,1-(t-55)/7.) if t>=55 else 0;c.save();z=1.10+.0009*t;c.translate(960,540);c.scale(z,z);c.translate(-900,-570);behindteeth(c,t,sh,op,(KF(t,[(0,1100.),(62,960.),(72,860.),(80,300.)]),KF(t,[(60,0.),(68,110.,'io'),(76,120.),(82,60.)])));X=KF(t,[(0,1010.),(14,1010.),(24,860.,'lin'),(34,760.,'lin'),(64,760.),(72,700.,'io'),(80,-200.,'in')])
    s=1.28;a=t*.65;walk_=14<=t<34;d=KF(t,[(0,1.),(30,.35),(55,.35),(58,.8)])
    b=dict(sx=.68,btn=0,hide='c',thread=t*.1,mouth='flat',look=(.85,-.2),eye=(1.12,1.12) if t not in(40,41) else (.05,.05),earN=(-.35,.3,1.),earF=(.25,.3,1.),hN=(-88,-50,'open',.2),hF=(112,-58,'open',-.1),eN=.8,eF=-.8);fl_=-1
    if walk_: b.update(fN=(-20+36*cos(a),-3-30*max(0,sin(a)),0.),fF=(40-36*cos(a),-3-30*max(0,-sin(a)),0.),up=5*abs(sin(a)))
    if 34<=t<54: b.update(look=KF(t,[(34,(.85,-.2)),(38,(.5,-.9),'io'),(46,(.5,-.9)),(52,(.9,.2),'io')]))
    if t>=55: b.update(look=(-.9,-.1),eye=(1.25,1.25),earN=(-.1,-.1,1.15),earF=(.1,.1,1.15),mouth='gulp' if t<64 else 'scream',m=1.,sy=1+.12*max(0,1-(t-55)/6.))
    if t>=70: b.update(lean=.3,hN=(-150,-120,'open',0.),hF=(170,-150,'open',0.),earN=(1.2,.3,1.15),earF=(1.4,.3,1.15))
    lift=KF(t,[(62,0.),(70,70.,'io'),(80,30.)]) if t>=62 else 0
    with nlayerw(c):
        shadow(c,X-20,ty(max(0,X))+32,110,14,'#12060C',.5);c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#%02X%02X%02X'%(int(255-150*d),int(255-150*d),int(255-120*d)),'#04060E')));fluff(c,X,ty(max(0,X))+30-(lift*.4 if t<74 else 0),s,5.6,fl_,seed=1,**b);c.restore()
    c.restore();vigh(c,.75);t<3 and c.drawColor(C('#0A0912',.0));return fr.arr()
def f9(t):
    """gone. and the night goes on"""
    cam=cuts(t,[(0,(820,760,1.35),(816,756,1.40)),(40,(820,640,1.02),(800,630,.96))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);tt=t+64
    with nlayer(c):
        brushy(c,1550,GY+2,1.35,.95,w);specs(c,1330,GY-24,0,1.,w)
        if t<40: sleeper(c,30,w,hy=-96,hr=.0+.03*sin(t*.9)*(t<16),jaw=KF(t,[(0,.02),(4,.16),(7,.02),(11,.14),(14,.02),(18,.05),(40,.05)]),bulge=1-(t-10)/18. if 10<=t<28 else None,bag=KF(t,[(0,.70),(26,.70),(30,.95,'back'),(36,.80)]))
        else: sleeper(c,tt,w)
    flakes(c,[(-4,880,740,.45,10),(6,930,700,.30,12)],t,life=150);t>=40 and zz(c,tt);return nend(fr,cam,t)
SHOTS=[('f1',112),('f2',118),('f3',116),('f4',100),('f5',124),('f6',146),('f7',40),('f8',82),('f9',118)]
