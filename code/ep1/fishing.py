"""Episode 1, "The Button", 2:45 to 3:25: he fishes in the sleeping mouth, and then he goes in himself. Seven shots."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from escape import *;from night import _LT as _LT_
MX0,GY=300.,955.                                            # the monster; the line he walks on
S0=1.18
def snore(t): u=(t%64)/64.;return ez('io',u/.45) if u<.45 else 1-ez('io',(u-.45)/.42) if u<.87 else 0.
def wind(t): return -cos(2*pi*((t%64)/64.-.225))*-1                    # +1 = he breathes in, -1 = out
def sleeper(c,t,w=LW,j=None,**k):
    a=snore(t);out=(t%64)/64.>.45;fl=.05*sin(t*1.45) if out and (t%64)/64.<.85 else 0;q=dict(hx=150,hy=-78-10*a,hr=.06-.05*a,jaw=(.16+.46*a if j is None else j)+fl,lid=(1.,1.),lida=(0,0),bag=.55+.55*a,bagsway=.05*sin(t*.1),pole=.12-.10*a,sy=1+.03*a,sx=1-.02*a,look=(0,0),roll=t*.002,inside=(('btn',.72,.62,38),));q.update(k);vrm(c,MX0,t=t,w=w,**q)
def zz(c,t):
    return                                                       # nobody could tell what the rings were
    """what a snore looks like without letters: a small ring of dust that leaves the nose"""
    for k in range(3):
        u=((t-k*64)%192-30)/60.
        if 0<u<1: x,y=MX0+520+90*u+16*sin(u*9),760-190*u;r=(9+16*u);Pen(c,3.4).stroke(cr(ellp(x,y,r*1.1,r),True),3.6*(1-u)+.8,True,col='#8C93B4')
from special import special,D as SD_,mix as smix,fingers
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
from poses import P as PO,blend
def tl(M):
    """another clock: M=(new frame, old frame)"""
    a,b=[q for q,_ in M],[r for _,r in M]
    def deco(f): return lambda t:f(int(round(float(np.interp(t,a,b)))))
    return deco
@tl(((0,0),(28,36),(42,56),(54,72),(88,112)))
def f1(t):
    if 12<=t<38: from looks import f1_snout;return f1_snout(t-6)
    cam=cuts(t,[(0,(1010,610,.80),(1000,612,.82)),(38,(1330,790,1.45),(1322,790,1.52)),(59,(1040,610,.84),(1010,614,.86)),(77,(1060,800,1.62),(1054,800,1.68))]);fr,c=nbegin(cam);plank(c,cam);X=KF(t,[(0,2030.),(36,1580.,'lin'),(60,1580.),(74,1236.,'lin'),(200,1236.)])
    b=dict(mouth='flat',look=(.7,.1),eye=(bl(t,46),)*2,earN=(-.5,.4,1.),earF=(.35,.3,1.),hN=(-86,-60,'rest',.3),hF=(70,-150,'fist',.2),eN=.8,eF=-.8,lean=-.02);up=0.
    if t<36:
        q_=.5+.5*sin(t*.52-1.2);b=blend(b,PO['creep'],1.,keep=('hF',));b.update(sy=.50+.16*(1-q_),sx=1.04+.34*q_,bend=.50+.18*(1-q_),hN=(46+34*q_,-4,'flat',.1),hF=(150+44*q_,-34,'fist',.3),fN=(-84-40*q_,-2,.5),fF=(-44-34*q_,-1,.4),eye=(1.,1.),look=(.9,-.1))
    if 0: a=t*.42;b.update(fN=(-20+40*cos(a),-3-46*max(0,sin(a)),-.5*max(0,sin(a))),fF=(40-40*cos(a),-3-46*max(0,-sin(a)),-.5*max(0,-sin(a))),up=5*abs(sin(a)),hN=(-80,-110+12*sin(a),'rest',.5),eye=(1.05,1.05))
    if 36<=t<44: b=blend(PO['creep'],b,ez('back',(t-36)/8.))
    if 36<=t<58: b.update(look=KF(t,[(38,(.3,.9),'io'),(46,(.3,.9)),(51,(.9,-.2),'io'),(56,(.9,-.2)),(58,(.4,.7))]),mouth='flat',earN=(-.7,.6,1.),earF=(.5,.5,1.))
    if 58<=t<76:
        u=(t-60)/14.;up=230*4*max(0,min(1,u))*(1-max(0,min(1,u)))/1.15 if t>=60 else 0;b.update(sy=.80 if t<60 else 1.12,sx=.98 if t<60 else .80,mouth='flat',earN=(-.3+.9*(u-.5),.2,1.1),earF=(.2+.9*(u-.5),.2,1.1),fN=(-50,-4+10*(t>=60),-.3),fF=(70,-10+14*(t>=60),.2),hN=(-110,-150,'open',0.),eye=(1.1,1.1))
    if t>=74: z=math.exp(-(t-74)*.3);b.update(sy=1-.22*z,sx=.86+.12*z,look=(.9,-.2),eye=(1.15,1.15) if t<90 else (bl(t,96),)*2,earN=(-.3-.5*z,.3,1.),earF=(.2+.5*z,.3,1.),mouth='grit' if t<88 else 'flat')
    up=b.pop('up',up)
    with nlayer(c):
        sleeper(c,t);TT=38<=t<59 or t>=77
        if not TT: h=wx(X,1.15,b['hF'][:2]);fbun(c,X,t,up=up,w=LW*1.05,**b);hook(c,h[0]-10,h[1]-up*1.15-24,.2,1.1)
        else:
            if t<59: k=KF(t,[(38,0.),(42,1.,'out'),(52,1.),(56,.15,'io'),(59,0.)]);wb=(sin((t-40)*.95)*math.exp(-abs(t-46)*.10) if t>=40 else 0)
            else: k=KF(t,[(77,0.),(81,1.,'out'),(110,1.)]);wb=sin((t-78)*1.05)*math.exp(-(t-78)*.13)
            a=smix(SD_['sneakA'],SD_['sneakB'],k) if k<.5 or 1 else 0;a['order']=SD_['sneakB']['order'];a['rot']=.07*wb;a['sy']=1+.02*wb;lk=(.85,.15) if t>=59 else KF(t,[(38,(.4,.95)),(47,(.4,.95)),(51,(.95,-.25),'io'),(59,(.95,-.25))]);o=bl(t,55,96)
            a['ey']=[(*q[:5],q[5]*o*(1.1 if 40<t<50 or 78<=t<90 else 1.),*lk,0,0,0) for q in a['ey']];a['mouth']='grit' if 40<=t<50 or 78<=t<90 else 'flat'
            shadow(c,X-10,GY+3,118,13,'#0C0B14',.45);special(c,X,GY,a,1.15,LW*1.05,-1);ca,sa=cos(-a['rot']),sin(-a['rot']);qx,qy=a['aF'][-1][0]+58,a['aF'][-1][1]+4;hook(c,X-(qx*ca+qy*sa)*1.15,GY+(-qx*sa*-1+qy*ca)*1.15+20,.2,1.1)
    zz(c,t);flakes(c,[(10+i*14,X+90,GY-120,.7,8) for i in range(6)] if 0 else [(8,1990,850,.6,9),(28,1690,840,.6,9),(66,1400,700,.8,10),(80,1300,820,.7,9)],t)
    return nend(fr,cam,t)
f1_old=f1
def f1(t):
    if t>=30: from acts4 import f1_plank;return f1_plank(t-30)       # one toe on the board that talks; then over it, on one foot
    return f1_old(t)
BX_=1100.
@tl(((0,0),(44,61),(45,62),(94,118)))
def f2(t):
    """his breath: in, out. and a thread that is longer than one thinks"""
    cam=cuts(t,[(0,(960,770,1.45),(970,770,1.52)),(62,(1080,800,2.1),(1080,798,2.2))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);v=wind(t);X=BX_-34*v*(t<62);g=lambda k:.55*v*(1 if t<62 else .4)*k
    b=dict(mouth='flat',look=(.8,-.1),eye=(bl(t,20),)*2,earN=(-.30+g(1.5),.2+.6*v*(t<62),1.02),earF=(.24+g(1.4),.2+.6*v*(t<62),1.02),lean=.16*v*(t<62),hN=(-100,-40,'rest',.2),hF=(138,-84,'fist',-.2) if t<62 else (92,-70,'fist',.2),eN=.8,eF=-.6)
    if t<62 and abs(v)>.6: b.update(eye=(.95,.95),mouth='grit' if v<-.75 else 'flat')
    hk=None
    if t>=62:
        P_=[70,82,94,106];n=sum(t>=q for q in P_);u=(t-P_[n-1])/12. if n else 0;u=min(1,u);pull=ez('out',min(1,u*1.5)) if n else 0;sx=.86-.04*max(0,n-1)-.04*(n>0)*ez('io',u*1.6)+.05*(n>0)*sin(min(1,u*1.6)*pi)
        b.update(look=(-.80,.45) if t>=66 else (-.4,.5),sx=sx,mouth='flat' if n<1 else 'o' if u<.3 else 'grit' if u<.75 else 'flat',m=.4,hN=(-66/sx*.8-62*pull,-106-6*pull,'fist',.1),eN=.3,hF=(34,-58,'flat',2.6),eF=-.9,over='F',lean=.10*pull,earN=(-.35+.35*pull,.4+.3*pull,1.),earF=(.3+.25*pull,.4,1.),eye=(1.,1.) if n<1 or u>.35 else (1.18,1.18),browa=(-.3*pull,.3*pull),brow=(.04,.04))
    with nlayer(c):
        sleeper(c,t,w);fbun(c,X,t,w=w*1.05,**b)
        if t<62: h=wx(X,1.15,b['hF'][:2]);hook(c,h[0]-24,h[1]-26,.2,1.15,w);fingers(c,h[0]-23,h[1]+2,w*.9,.95,.15,3,-1)
        else:
            q0=wx(X,1.15,(-34*sx/.86,-104));h2=wx(X,1.15,b['hN'][:2]);L=max(0,n-1)+pull*(n>0);line_(c,[q0,((q0[0]+h2[0])/2,(q0[1]+h2[1])/2+10*(1-pull)),h2],3.2);gx=1310.
            if n: line_(c,[h2]+[(h2[0]+(gx-h2[0])*k/4.+(16*sin(k*2.1+t*.2) if k<4 else 0),h2[1]+(GY+4-h2[1])*(k/4.)**1.3) for k in range(1,5)],3.2)
            [line_(c,[(gx+(34+3*i)*cos(a+i),GY+8+(7+.7*i)*sin(a+i)-3.4*i) for a in np.linspace(0,2*pi,12)],3.) for i in range(int(L*1.9))];hook(c,gx+78,GY-2,1.5,1.1,w)
    if t<62: zz(c,t)
    flakes(c,[(74,X+40,830,.8,8),(86,X+60,840,.7,8),(98,X+30,820,.9,9)],t)
    if t<62:                                                     # one sees the wind
        for i in range(9): u=((hs(i,1)+t*.05*(1 if v>0 else -1))%1);y=800+190*hs(i,3);x=880+620*u;a=.5*abs(v)*sin(pi*u);dash(c,x,y,x+90,y-4,5,'#C9D3EA',a)
    return nend(fr,cam,t)
f2_=f2
def f2(t):
    if t<45: return f2_(t)
    from looks import f2_heap;return f2_heap(t-45)                # from the floor: the heap
def mouthp(t,j): return MX0+(150+205)*S0,905-(78-52)*S0-10
def angler(t,**k): return {**dict(sx=.72,mouth='flat',look=(.8,.05),eye=(bl(t,40),)*2,earN=(-.36,.3,1.),earF=(.26,.25,1.),hN=(-4,-62,'fist',-.3),hF=(96,-70,'fist',.1),eN=.9,eF=-.8,over='F',sy=.94),**k}
def cast(t,t0,X,s=1.15):
    """the hook flies from his hand into the mouth"""
    a=wx(X,s,(60,-250));m=mouthp(t,0);u=min(1,max(0,(t-t0)/8.));return a[0]+(m[0]-a[0])*u,a[1]+(m[1]-a[1])*u-120*4*u*(1-u)*.5
def pull(c,X,t,p,k,w,sx=.86,up=0.,o=1.,**k_):
    """p 0..1 = how far he leans, k = the rhythm. gives back both fists in the world"""
    q=max(0.,min(1.,p*.75+.25*sin(k)));a=smix(SD_['pullA'],SD_['pullB'],q);a['sx']=sx;a['mouth']='grit';a.update(k_);a['ey']=[(*e[:5],(1.05*(1-q) if q<.62 else 0.)*o,*e[6:]) for e in a['ey']];shadow(c,X+30,GY+3,112,14,'#0C0B14',.45);special(c,X,GY-up,a,1.15,w,-1)
    f=lambda h:(X-(h[0]+20)*1.15*sx,GY-up+(h[1]-4)*1.15);return f(a['aF'][-1]),f(a['aN'][-1])
def f3(t):
    """throws; sits and taps his foot, seen from between the teeth; and pulls"""
    if t<28: return f3_(t*33/27.)
    if t<54: from angles import waiting;return waiting(t-28)
    if 54<=t<70: from looks import f3_low;return f3_low(max(0,t-56))
    return f3_(58+(t-54)*57/46.)
def f3_(t):
    X=1190.;cam=cuts(t,[(0,(960,760,1.40),(966,762,1.46)),(34,(1120,800,2.0),(1120,798,2.1)),(58,(1000,760,1.42),(1004,758,1.46))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);T=[14,58,80];b=angler(t);tug=0;m=mouthp(t,0);hk=None;tt=t+20
    if t<T[0]: a=t*.75;b.update(hF=(70+20*sin(a),-190,'fist',.0),eF=.5,look=(.5,-.7),earN=(-.5+.2*sin(a),.4,1.),earF=(.3+.2*sin(a),.4,1.));h=wx(X,1.15,b['hF'][:2]);hk=(h[0]+70*cos(-a*1.3),h[1]-30+26*sin(-a*1.3))
    elif t<T[0]+8: b.update(hF=(150,-150,'open',-.1),eF=.4,lean=.12);hk=cast(t,T[0],X)
    elif t<T[1]: b.update(fF=(50,-3,-.22*max(0,sin(t*.7))),look=(.8,.05) if t<44 else (.05,.05));t>=46 and b.update(eye=(.95,.95),lid=(.3,.3))
    elif t<T[2]:
        k=(t-T[1])*.9;p=ez('io',(t-T[1]-4)/16.);tug=1;b.update(lid=(0,0),eye=(1.18,1.18) if t<T[1]+5 else (1.,1.),earN=(-.1,-.1,1.12) if t<T[1]+5 else (.25,.4,1.05),earF=(.1,.1,1.12) if t<T[1]+5 else (.7,.4,1.05),lean=-.30*p,bend=-.20*p,sy=.94-.06*p,browa=(.35*p,-.35*p),mouth='o' if t<T[1]+5 else 'grit',m=.6,hF=(110-40*p+18*sin(k),-90,'fist',.1),hN=(40-60*p-18*sin(k),-84,'fist',-.2),fF=(76*p+44*(1-p),-4,-.35*p),fN=(-26,0,0.))
    else:                                                        # the thread gives, and he goes over backwards. Sits. Looks up
        from looks import snap
        X=1190.+snap(t,[(79,30.),(80,84.),(84,128.)],.10);u_=int(t-80)
        b.update(look=KF(t,[(80,(.2,-.9)),(88,(.2,-.9)),(94,(-.9,.4),'io'),(112,(-.9,.4))]),mouth='o' if t<90 else 'flat',m=.6,sx=KF(t,[(80,.72),(86,.66,'io'),(200,.66)]),earN=(-.45,.7,.98),earF=(.3,.4,.98),lid=(0,0) if t<100 else (.28,.28),lean=0)
        if u_<4: b.update(rot=(.30,.62,.80,.50)[u_],up=(26,58,44,14)[u_],sx=.80,sy=1.08,mouth='scream',eye=(1.25,1.25),fN=(-96,-34,.6),fF=(104,-48,-.6),hN=(-120,-130,'open',.2),hF=(130,-150,'open',-.2),over='',earN=(-1.1,-.2,1.1),earF=(-.8,-.2,1.1))
        elif u_<11: b.update(sy=(.62,.74,.94,.90)[min(3,(u_-4)//2)],sx=(1.0,.88,.70,.74)[min(3,(u_-4)//2)],fN=(-92,-4,.5),fF=(96,-6,-.4),hN=(-104,-20,'flat',.2),hF=(118,-20,'flat',-.1),over='',eye=(.05,.05) if u_<6 else (1.15,1.15),look=(.2,-.95),mouth='grit' if u_<6 else 'o')
    with nlayer(c):
        sleeper(c,tt,w,j=.52 if T[0]+4<=t<T[2] else None)
        if t>=T[2]:                                              # a toothbrush
            u=min(1,(t-T[2])/14.);x=m[0]+(1550-m[0])*u;y=m[1]+(GY+6-m[1])*u-460*4*u*(1-u)*.8;u<.16 and [dash(c,m[0]-40+30*i,m[1]+18*i-10,x+40+20*i,y+18*i-10,8,'#C9D3EA',.8) for i in(-1,0,1)];a=-5.4*(1-u)+1.35+(0 if u<1 else .18*math.exp(-(t-94)*.3)*sin((t-94)*1.2));brushy(c,x+(110 if u==1 else 60),y-(4 if u==1 else -30),a,.95,w)
        if tug and t>=T[1]+3: h,h2=pull(c,X+30*p,t,p,(t-T[1])*.95,w*1.05);line_(c,[h2,((h[0]+h2[0])/2,max(h[1],h2[1])+16),h],3.2)
        else: fbun(c,X,t,w=w*1.05,**b);h=wx(X,1.15,b['hF'][:2]);h2=wx(X,1.15,b['hN'][:2]);q0=wx(X,1.15,(-34,-104));line_(c,[q0,h2,h],3.2)
        if t<T[2]:
            e=hk or (m[0]+20,m[1]);sag=0 if tug else 46;line_(c,[h,((h[0]+e[0])/2,(h[1]+e[1])/2+sag),e],3.2);hk and hook(c,e[0],e[1]+8,.3,1.1,w)
            if tug: [dash(c,h[0]-30-50*i,h[1]-34+6*i,h[0]-50-50*i,h[1]-60+6*i,5,'#F0ECF4') for i in range(3)] if (t//3)%2 else None
    if t<30 or t>=T[1]:                                          # the thread he has pulled out: it lies where he sat down
        with nlayer(c):
            for i in range(5): Pen(c,3.4).stroke(cr(ellp(1352-3*i+(5 if i%2 else 0),GY+4-11*i,72-7*i,15-1.5*i,20),True),11.,True);Pen(c,3.4).stroke(cr(ellp(1352-3*i+(5 if i%2 else 0),GY+4-11*i,72-7*i,15-1.5*i,20),True),5.6,True,col='#D9AE57')
    zz(c,tt) if t<T[1] else None
    return nend(fr,cam,t)
def f4in(t):
    fr=Frame('#000000');c=fr.c;w=5.;z=1.06;c.translate(960,540);c.scale(z,z);c.translate(-950,-560);hx,hy=KF(t,[(0,(1360.,330.)),(9,(720.,600.),'in'),(11,(690.,690.)),(13,(640.,672.),'io'),(15,(612.,690.),'in')]) if t<15 else KF(t,[(15,(612.,690.)),(17,(612.,690.)),(20,(700.,676.),'out'),(22,(700.,680.)),(29,(1420.,300.),'in'),(40,(1500.,240.))]);got=t>=15;ro=(6*sin(t*1.46)*(17<=t<22),0)
    FX_,FY_,S_=1500.,905.,.94
    def out():
        c.drawPath(topath(np.array([(560,880),(1990,850),(1990,1240),(560,1240)])),fillp('#5F6E8B'));b=angler(t,sx=.66,look=(.75,.35),mouth='flat' if t<17 else 'grit',thread=t*.09)
        if t<9: b.update(hF=(150,-150,'open',-.1),eF=.4,lean=.12)
        elif t>=17: p=ez('io',(t-17)/8.);k=t*.9;b.update(hF=(110-40*p+18*sin(k),-90,'fist',.1),hN=(40-60*p-18*sin(k),-84,'fist',-.2),lean=-.24*p,bend=-.12*p,earN=(.25*p,.4,1.05),earF=(.3+.4*p,.4,1.05))
        else: b.update(look=(.85,.2),eye=(1.08,1.08))
        c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#9AA4C8','#05060E')));shadow(c,FX_,FY_+2,90,10,'#0C0B14',.4);fluff(c,FX_,FY_,S_,w,-1,seed=1,**{**dict(btn=0,hide='ck'),**b});c.restore();h=(FX_-b['hF'][0]*S_,FY_+b['hF'][1]*S_);line_(c,[h,((h[0]+hx)/2,(h[1]+hy)/2+(70 if t<17 else 0)),(hx,hy-26)],4.)
    behindteeth(c,t,0,1.04,(0.,0.),out);tongueduck(c)
    sp=1.55 if t<22 else 1.55-.5*(t-22)/8.;q=(600.,ty(600)-26.) if not got else (hx-12,hy+26+3*sin(t*1.47));shad=ty(min(1000,q[0]));got and t>=22 or c.drawPath(topath(cr(ellp(q[0],shad+16,150,14),True)),fillp('#5E1826',.6));specs(c,q[0],q[1],-.10 if not got else .12*sin(t*1.3)+(.5*(t-22)/8. if t>=22 else 0),sp,w,.30);line_(c,[(hx+4,hy-26),(hx+120,hy-26-60*(t<17)-(26 if t>=17 else 0))],4.);hook(c,hx,hy,.2,1.5,w)
    if 22<=t: [dash(c,hx-160-60*i,hy+60+26*i,hx-60-40*i,hy+30+18*i,8,'#D9C6CE',.5) for i in range(3)]
    vigh(c,.72);return fr.arr()
def f4(t):
    """a pair of glasses. The first half from where they lie"""
    if t<30: return f4in(t)
    if 56<=t<74: from looks import f4_glasses;return f4_glasses(t-56)
    t-=2;X=1190.;cam=cuts(t,[(0,(1000,760,1.42),(1004,758,1.46)),(34,(1160,770,2.3),(1160,768,2.45)),(82,(1040,770,1.5),(1040,770,1.54))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);m=mouthp(t,0);b=angler(t,sx=KF(t,[(0,.66),(82,.66),(90,.60,'io'),(200,.60)]),look=(.8,.05));tt=t+140
    if t<8: hk=cast(t,0,X);b.update(hF=(150,-150,'open',-.1),eF=.4,lean=.12)
    elif t<16: hk=(m[0]+20,m[1])
    elif t<28: p=ez('io',(t-16)/12.);k=t*.9;hk=(m[0]+20,m[1]);b.update(eye=(1.1,1.1),earN=(.25*p,.4,1.05),earF=(.3+.4*p,.4,1.05),lean=-.24*p,bend=-.12*p,mouth='grit',hF=(110-40*p+18*sin(k),-90,'fist',.1),hN=(40-60*p-18*sin(k),-84,'fist',-.2),fF=(76*p+44*(1-p),-4,-.35*p),fN=(-26,0,0.))
    else: hk=None
    on=36<=t<70
    if 26<=t<88: b['turn']=1.
    if t>=28: b.update(hF=(116,-40,'rest',-.1),hN=(-98,-36,'rest',.2),over='',sy=1.,look=(.3,-.8) if t<36 else (0,0),mouth='flat',eye=(1.,1.))
    if on: b.update(es=1.34,eye=(1.12,1.12) if t not in(50,51,52) else (.05,.05),pup=1.3,look=KF(t,[(36,(0,0)),(54,(0,0)),(58,(.7,0.),'io'),(64,(-.7,0.),'io'),(70,(0,0),'io')]),mouth='o' if t<44 else 'smile',m=.4,earN=(-.6,.8,1.),earF=(.5,.8,1.),bend=.03)
    if t>=70: b.update(look=KF(t,[(70,(0,0)),(76,(-.7,.7),'io'),(90,(-.85,.6)),(94,(.8,.0),'io')]),hN=KF(t,[(70,(-50,-150)),(80,(-120,-60),'io'),(88,(-176,-16),'io'),(93,(-150,-20)),(99,(-88,-38),'io')])+('fist' if t<88 else 'open',.1),eN=.7,lid=(.15,.15) if t>=92 else (0,0),mouth='flat')
    with nlayer(c):
        sleeper(c,tt,w,j=.52 if 4<=t<28 else None);brushy(c,1660,GY+2,1.35,.95,w);fbun(c,X,t,w=w*1.05,**b);h=wx(X,1.15,b['hF'][:2]);h2=wx(X,1.15,b['hN'][:2]);q0=wx(X,1.15,(-34,-104))
        if hk: line_(c,[q0,h2,h],3.2);line_(c,[h,((h[0]+hk[0])/2,(h[1]+hk[1])/2+(0 if t>=16 else 40)),hk],3.2);t<8 and hook(c,hk[0],hk[1]+8,.3,1.1,w)
        G=(X-40*1.15,GY-148*1.15)
        if 28<=t<36: u=(t-28)/8.;specs(c,m[0]+(G[0]-m[0])*u,m[1]+(G[1]-m[1])*u-260*4*u*(1-u),5*(1-u),1.10,w)
        elif on: specs(c,G[0]+2,G[1]-4+(4*math.exp(-(t-36)*.4)*sin((t-36)*1.6)),.03,1.12,w,.18)
        elif t>=70: h=wx(X,1.15,b['hN'][:2]);u=ez('out',(t-88)/8.);t>=90 and shadow(c,1392+70*u,GY+14,96,9,'#0C0B14',.45);specs(c,*((h[0]+10,h[1]) if t<88 else (1400+70*u,GY-24-14*sin(pi*u))),.5*(1-min(1,(t-70)/18.)),1.,w)
    return nend(fr,cam,t)
def tongue_(c,A,B,w,k=0.):
    n=9;P=Pen(c,w);Q=[(A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u+k*34*sin(u*pi*2)+(1-k)*20*sin(u*pi)) for u in np.linspace(0,1,n)];P.tube(Q,[86,80,72,66,62,60,62,58,34],'#A5323F',ends=(False,True));X=cr(Q,False,6);d=np.gradient(X,axis=0);l=np.hypot(d[:,0],d[:,1])+1e-9
    for i in range(3,len(X)-6,6): nx,ny=d[i][1]/l[i],-d[i][0]/l[i];P.stroke(cr([(X[i][0]+nx*24,X[i][1]+ny*24),(X[i][0]+d[i][0]/l[i]*10,X[i][1]+d[i][1]/l[i]*10),(X[i][0]-nx*24,X[i][1]-ny*24)],False),4.,False,(.1,.1),col='#D9C49A')
def f5(t):
    """third try. And then a lamp goes on"""
    if 16<=t<44: from looks import f5_back;return f5_back(t-16)
    if t<62: return f5_(t)
    if 68<=t<72: from acts5 import f5_wind;return f5_wind(t-68)     # and then there is a wind
    if t<72: from looks import f5_in;return f5_in(t-62)         # in, up to the ears
    if t<78: return f5_(64+t-72)                                # and out again, backwards
    if t<136: from angles import lampclose;return lampclose(t-72)
    return f5_(88+(t-136)*35/34.)
def f5_(t):
    """third try: something big, and it is still attached"""
    X=1190.;cam=cuts(t,[(0,(1200,740,2.5),(1200,740,2.5)),(16,(1000,770,1.45),(1000,770,1.45)),(74,(1010,790,1.75),(1014,790,1.80))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);m=mouthp(t,0);b=angler(t,sx=.60);hk=None;tt=t+20;X2=X;up=0.
    if t<8: hk=cast(t,0,X);b.update(hF=(150,-150,'open',-.1),eF=.4,lean=.12)
    elif t<18: hk=(m[0]+20,m[1])
    elif t<58:
        p=KF(t,[(18,0.),(30,.4,'io'),(34,.34),(46,1.,'io'),(58,1.06)]);k=t*.8;X2=X+150*p;tip=(m[0]+40+230*p+5*sin(k*2),m[1]-34*p);b.update(eye=(1.1,1.1) if t<44 else (1.2,1.2),earN=(.35*p,.4,1.05),earF=(.3+.5*p,.4,1.05),lean=-.36*p,bend=-.22*p,sy=.94-.08*p,browa=(.4*p,-.4*p),mouth='grit' if t<48 else 'o',m=.7,hF=(110-30*p+14*sin(k),-90,'fist',.1),hN=(40-50*p-14*sin(k),-84,'fist',-.2),fF=(84*p+44*(1-p),-4,-.35*p),fN=(-26+14*sin(k),0,0.),look=(.8,.0))
    elif t<64: u=(t-58)/6.;X2=1340+(985-1340)*ez('in',u);up=60*sin(pi*u);b.update(eye=(1.25,1.25),mouth='scream',m=1.,lean=.4,earN=(-1.2,-.3,1.15),earF=(-.9,-.3,1.15),hF=(170,-130,'fist',.1),hN=(120,-120,'fist',.1),fN=(-90,-20,.4),fF=(-40,-30,.4),look=(.8,0.));tip=(m[0]+270-250*ez('in',u),m[1]-30)
    else:
        z=math.exp(-max(0,t-67)*.3);X2=985.+KF(t,[(64,-70.),(65,60.),(66,110.),(68,60.),(80,40.),(92,40.),(104,92.,'io')]);up=(20.,70.,34.,0.)[min(3,t-64)];b.update(hF=(116,-40,'rest',-.1),hN=(-98,-36,'rest',.2),over='',sy=1-.25*z,sx=.56+.30*z,eye=(1.2,1.2) if t<92 else (bl(t,104),)*2,look=(.9,-.4) if t<92 else (-.3,.8),mouth='grit' if t<80 else 'flat',earN=(-.9+.35*min(1,(t-64)/30.),1.1,.96),earF=(.6,.6,.98))
        if 96<=t<110: b.update(hN=(-86,-14,'open',.3) if t<104 else (-74,-66,'fist',.3),eN=.6,look=(-.6,.9),lean=-.05)          # the clip goes back where it lives
        if t>=110: b.update(hide='c',look=(-.3,.8))
        if t>=114: b.update(hF=(66,-96,'fist',2.2),eF=-.8,over='F',hN=(-60,-92,'fist',-.3),hide='c')
    out_=64<=t<70                                                # three drawings: a stripe between the teeth, flat on the floor, and not a move
    if out_:
        q_=(t-64)//2;X2=(985.,1052.,1036.)[q_];up=(74.,0.,0.)[q_];b.update(sy=(.92,.62,1.10)[q_],sx=(.62,.98,.52)[q_],mouth='grit',eye=((1.2,1.2),(.05,.05),(1.3,1.3))[q_],pup=.6,look=(.9,-.3) if q_<2 else (.9,-.75),lean=(.30,0.,-.06)[q_],hF=((170,-90,'open',.1),(150,-16,'flat',.1),(116,-40,'rest',-.1))[q_],hN=((120,-150,'open',.1),(-150,-16,'flat',.1),(-98,-36,'rest',.2))[q_],earN=((.9,.1,1.15),(-1.3,.9,1.),(-.12,.0,1.2))[q_],earF=((1.2,.1,1.15),(1.2,.9,1.),(.14,.0,1.2))[q_],fN=((70,-30,-.5),(-50,0,0.),(-26,0,0.))[q_],fF=((110,-46,-.7),(80,0,0.),(44,0,0.))[q_])
    with nlayer(c):
        brushy(c,1660,GY+2,1.35,.95,w);shadow(c,1462,GY+14,96,9,'#0C0B14',.45);specs(c,1470,GY-24,0,1.,w);j=.52 if 4<=t<64 and not out_ else (.62,.03,.0)[(t-64)//2] if out_ else .52 if 4<=t<64 else KF(t,[(64,.66),(66,.60),(67,.02,'in'),(69,.16),(71,.02),(84,.05),(120,.10)]);sleeper(c,tt,w,j=j,hr=.06 if t<64 or t>84 else .02+.06*sin(t*1.1))
        if 18<=t<64: tongue_(c,(m[0]-40,m[1]+18),tip,w,.2 if t<46 else 0.);hook(c,tip[0]-4,tip[1]-14,1.7,1.1,w)
        if 20<=t<58: h,h2=pull(c,X2+20*p,t,p,k*1.15,w*1.05,sx=.80);q0=h2;up=0.
        elif out_ and t<66:
            from acts import smr,speed
            smr(c,X2,GY,170,-9,.55,lambda:fbun(c,X2,t,up=up,w=w*1.05,sh=False,**b));speed(c,790,GY-250,1130,GY-196,5,9,'#CFE3EC',.75,sp=40);shadow(c,X2+20,GY+3,110,11,'#0C0B14',.3);h=wx(X2,1.15,b['hF'][:2]);h2=q0=h
        else: fbun(c,X2,t,up=up,w=w*1.05,**b);h=wx(X2,1.15,b['hF'][:2]);h2=wx(X2,1.15,b['hN'][:2]);q0=wx(X2,1.15,(-34,-104))
        if t<64: e=hk or (tip[0]+6,tip[1]-18);line_(c,[q0,h2,(h[0],h[1]-up)],3.2);line_(c,[(h[0],h[1]-up*1.15),((h[0]+e[0])/2,(h[1]+e[1])/2+(30 if t<18 else 0)),e],3.2);t<8 and hook(c,e[0],e[1]+8,.3,1.1,w)
        elif t>=114: line_(c,[h2,((h[0]+h2[0])/2,h[1]+18),h],3.2);line_(c,[h,(h[0]-12,h[1]+30),(h[0]-4,h[1]+52)],3.2)
        if 66<=t<68: [puff(c,X2+q*150,GY-6,34,.25,i,4.2,col='#8F8CA8',sh='#6F6C8C') for i,q in enumerate((-1,1))];[dash(c,X2+q*150,GY-70-20*r,X2+q*(196+10*r),GY-90-34*r,7,'#CFE3EC',.8) for q in(-1,1) for r in(0,1)]
        if 66<=t<92: a=(t-66);x=1000+a*7.;y=min(GY-10,700+a*a*1.5);hook(c,x,y,a*.6 if y<GY-10 else 1.5,1.1,w)
        elif 92<=t<104: hook(c,1120,GY-10,1.5,1.1,w)
    return nend(fr,cam,t)
def f6(t):
    if t<24: return f6_(t*36/24.)
    if t<58: return bump_(t-24)
    if t<92: from looks import f6_cheek;return f6_cheek(t-58)
    if t<110: return courage(t-58)
    from angles import together;return together(t-110,True)
def bump_(t):
    """in the cloth, with every breath: his button"""
    import vrumm2 as V
    cam=(136,702,2.42);w=LW*.9;fr,c=nbegin(cam);tt=t+42
    with nlayer(c): sleeper(c,tt,w);q=V.LASTIN[0]
    if q:
        x,y=MX0+q[0]*S0,905+q[1]*S0;tw=max(0,sin(pi*(t-9)/12.)) if 9<=t<21 else 0
        if tw>0: from inside import star;star(c,x-12,y-12,34*tw,t,'#E9F0FF');star(c,x-12,y-12,16*tw,t+9,'#FFFFFF')
    return nend(fr,cam,t)
def courage(t):
    """the last bit of thread. The empty place in his cheek. Now or never"""
    X=1010.;cam=cuts(t,[(0,(1040,800,2.35),(1036,798,2.5)),(34,(1016,790,2.0),(1010,784,2.16))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);tt=t+4;v=wind(tt)*.35
    b=dict(sx=.60,sy=.97,mouth='flat',look=(.75,-.05),eye=(bl(t,5),)*2,earN=(-.55+v,1.1,.96),earF=(.36+v,.9,.98),hN=(-78,-40,'rest',.2),hF=(90,-42,'rest',-.1),eN=.8,eF=-.8);thread_=None
    if t<34:
        h=KF(t,[(0,(90,-42)),(4,(74,-96),'io'),(14,(74,-96)),(18,(92,-70),'io'),(23,(90,-42),'io')]);hn=KF(t,[(16,(-78,-40)),(21,(-52,-92),'io'),(30,(-52,-92)),(34,(-60,-80))]);b.update(hF=(h[0],h[1],'fist' if t<14 else 'open' if t<18 else 'rest',.2),hN=(hn[0],hn[1],'flat' if t>=18 else 'rest',.3),turn=1.,look=(.55,.2) if t<14 else (.5,.9) if t<18 else (-.75,.45),sy=.97-.07*ez('io',(t-8)/20.),earN=(-.75,1.2,.96),earF=(.60,1.1,.98));t<14 and (thread_:=wx(X,1.15,(h[0]+10,h[1]+4)))
    else:
        u=t-34;br=KF(u,[(0,0.),(7,1.15,'io'),(10,1.),(18,1.)]);b=blend(dict(b,turn=1.,sy=.90,earN=(-.75,1.2,.96),earF=(.60,1.1,.98)),dict(PO['brave'],sx=.80),br);b.update(eye=(.05,.05) if 2<=u<7 else (1.,1.),mouth='flat',up=0);b['sy']+=.05*math.exp(-abs(u-9)*.4)
        if u<7: b.update(look=(.3,-.3),lid=(0,0))
    with nlayer(c):
        brushy(c,1660,GY+2,1.35,.95,w);shadow(c,1462,GY+14,96,9,'#0C0B14',.45);specs(c,1470,GY-24,0,1.,w);sleeper(c,tt,w);fbun(c,X,t,w=w*1.05,hide='c',**b)
        if thread_: x,y=thread_;line_(c,[(x,y),(x-8,y+18),(x+2,y+36),(x-6,y+52+3*sin(t*.4))],3.)
        elif 14<=t<26: u=(t-14)/12.;x,y=wx(X,1.15,(84,-90));Y=y+(GY-y)*u;line_(c,[(x-18*u,Y),(x-26*u,Y+14),(x-10*u,Y+26),(x-24*u,Y+38)],3.)
    if t<34: zz(c,tt)
    return nend(fr,cam,t)
def f6_(t):
    """nobody else is going to do it"""
    X=KF(t,[(0,1077.),(37,1077.),(38,1010.),(128,1010.),(136,960.,'io'),(200,960.)]);cam=cuts(t,[(0,(1014,790,1.80),(1014,790,1.80)),(38,(1500,560,.62),(1490,560,.64)),(66,(1040,760,2.35),(1036,760,2.55)),(124,(930,800,1.95),(925,800,2.0))]);w=LW*min(1.,1.95/cam[2])*(1.5 if 38<=t<66 else 1.);fr,c=nbegin(cam);tt=t+4;v=wind(tt)*.35
    b=dict(sx=.56,mouth='flat',look=(.8,.0),eye=(bl(t,14,112),)*2,earN=(-.55+v,1.15,.96),earF=(.30+v,.35,1.),hN=(-76,-40,'rest',.2),hF=(90,-42,'rest',-.1),eN=.8,eF=-.8,sy=1+.012*sin(t*.12))
    held=t<38                                                    # the thread is still in his hands. He looks at it; it is short
    if held: b.update(hF=(66,-96,'fist',2.2),eF=-.8,over='F',hN=(-60,-92,'fist',-.3),eN=.6)
    if 28<=t<66: b.update(look=KF(t,[(28,(.8,0.)),(35,(-.9,-.1),'io'),(66,(-.9,-.1))]),earN=(-.7,.5,1.),earF=(.1,.5,1.))
    if 66<=t<124:
        b.update(look=KF(t,[(66,(-.6,0.)),(74,(.7,.05),'io')]))
        a=KF(t,[(80,(-76,-40)),(90,(-16,-216),'io'),(94,(-22,-206)),(98,(-10,-212)),(102,(-20,-206)),(108,(-16,-210)),(118,(-76,-40),'io'),(200,(-76,-40))]);b.update(hN=(a[0],a[1],'flat' if 84<t<114 else 'rest',-.9 if 84<t<114 else .2),eN=-.9 if 84<t<114 else .8)
        if t>=92: d=ez('io',(t-94)/14.);b.update(look=(.7-.6*d*(t<112),.05-.95*d*(t<112)),earN=(-.42-.6*d,.4+.7*d,1.),earF=(.30+.5*d,.35+.7*d,1.),browa=(-.35*d,.35*d),brow=(.03,.03))
    if t>=124: z=KF(t,[(116,0.),(126,1.,'io')]);b.update(earN=(-1.02+.75*z,1.1-.9*z,1.),earF=(.8-.6*z,1.05-.85*z,1.),look=(.9,.1),sy=1+.05*sin(pi*min(1,max(0,(t-126)/14.))),mouth='flat',lean=.10*z)
    with nlayer(c): brushy(c,1660,GY+2,1.35,.95,w);shadow(c,1462,GY+14,96,9,'#0C0B14',.45);specs(c,1470,GY-24,0,1.,w);sleeper(c,tt,w);fbun(c,X,t,w=w*1.05,hide='c',**b)
    if held:
        h=wx(X,1.15,b['hF'][:2]);h2=wx(X,1.15,b['hN'][:2])
        with nlayer(c): line_(c,[h2,((h[0]+h2[0])/2,h[1]+18),h],3.2);line_(c,[h,(h[0]-12,h[1]+30),(h[0]-4,h[1]+52)],3.2)
    zz(c,tt);return nend(fr,cam,t)
def front_(c,part,w,**k):
    """only the hood with its teeth, or only the lower lip with its teeth: they stand in front of him"""
    from vrumm2 import VB,HEADS;p={**VB,'lid':(1.,1.),'lida':(0,0),**k,'front':part};c.save();c.translate(MX0,905);c.scale(S0,S0);HEADS['34'](Pen(c,w/S0,None,1),p,p['hx'],p['hy'],p['hr']);c.restore()
@tl(((0,0),(62,76)))
def f7(t):
    """he goes in"""
    if t<32: from looks import f7_cave;return f7_cave(t)
    from vrumm2 import rot
    cam=cuts(t,[(0,(820,776,1.72),(770,772,1.98))]);w=LW*min(1.,1.95/cam[2])*1.04;fr,c=nbegin(cam);k=dict(hx=150,hy=-158+3*sin(t*.09),hr=-.04,jaw=KF(t,[(0,.74),(30,.92,'io'),(76,.94)]));v=sin(t*.16)
    with nlayer(c):
        a_=snore(30+t*.3);sleeper(c,30,w,**k)
        TW=lambda X:(MX0+X[0]*S0,905+X[1]*S0);j=k['jaw'];ro=-.04-.62*j*.62;ux,uy=rot([(231*1.16,36*1.16)],ro,k['hx'],k['hy'])[0];tx,tY=TW((ux,uy))                                  # a tooth to hold on to
        x=KF(t,[(0,1010.),(9,905.,'lin'),(27,905.),(33,890.,'io'),(42,790.,'io'),(54,700.,'io'),(90,690.)]);y=KF(t,[(0,GY),(33,GY),(38,GY-104.,'out'),(43,GY-74.,'in'),(49,GY-84.,'io'),(61,GY+190.,'io'),(90,GY+190.)]);d=KF(t,[(35,0.),(52,1.,'io')]);du=KF(t,[(25,0.),(31,1.,'io')]);s_=1.10-.12*d
        b=dict(btn=0,hide='c',sx=.56+.14*du,sy=1-.34*du,mouth='flat',look=(.9,.0),earN=(-.55-.2*v,1.0,.96),earF=(.30-.2*v,.5,.98),hN=(-78,-44,'rest',.2),hF=(92,-60,'rest',-.1),eN=.8,eF=-.8,thread=t*.1,eye=(1.1,1.1) if t not in(22,23) else (.05,.05))
        if t<9: a=t*.7;b.update(fN=(-20+30*cos(a),-3-28*max(0,sin(a)),0.),fF=(40-30*cos(a),-3-28*max(0,-sin(a)),0.),up=4*abs(sin(a)))
        if 9<=t<25: b.update(look=KF(t,[(9,(.9,0.)),(13,(.55,-.9),'io'),(17,(.55,-.9)),(21,(.9,.15),'io')]))
        # one hand goes up to a tooth and stays there
        hold=ez('io',(t-14)/8.)*(t<55);tgt=((x-tx)/s_,(tY+34-y)/s_)
        if t>=14: b.update(hF=(92+(tgt[0]-92)*hold,-60+(tgt[1]+60)*hold,'fist',-1.2*hold),eF=-.35)
        if du>0: b.update(earN=(-.55-1.05*du,1.0-.8*du,.96),earF=(.30-1.55*du,.5-.4*du,.98),bend=.10*du,lean=.10*du,look=(.9,.2),browa=(-.25*du,.25*du),brow=(.05,.05))
        if 32<=t<56: a=(t-32)*.42;b.update(fN=(-30+34*cos(a),-3-44*max(0,sin(a)),-.4*max(0,sin(a))),fF=(56-34*cos(a),-3-44*max(0,-sin(a)),-.4*max(0,-sin(a))),hN=(-110,-120,'open',.2))
        if t<33: shadow(c,x-10,GY+3,90,14,'#0C0B14',.45)
        if t<70:
            c.save()
            if t>=39: DL=rot([(q[0]*1.16,q[1]*1.16) for q in [(-24,30),(56,46),(128,68),(184,86),(240,78),(286,50),(306,4)]],-.04+.62*j*.55,k['hx'],k['hy']);Q=[TW(q) for q in DL];c.clipPath(topath(np.array([(-500,Q[0][1])]+Q+[(2400,Q[-1][1]),(2400,-900),(-500,-900)])),doAntiAlias=True)          # inside: nothing of him under the lip
            c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#%02X%02X%02X'%(int(255-205*d),int(255-215*d),int(255-190*d)),'#%02X%02X%02X'%(int(10*d),int(5*d),int(12*d)))));
            if 23<=t<43:
                e_=KF(t,[(23,0.),(30,1.,'back'),(99,1.)]);a_2=dict(SD_['climb']);f_=a_2['lF'];hx_,hy_=tgt[0]*1.0,tgt[1];a_2['sx']=.88;a_2['lF']=(f_[0],(60-6*(1-e_),-54+24*(1-e_)),(98-42*(1-e_),-32+32*(1-e_)+(3*sin(t*1.46) if t<34 else 0),.06*e_,1,1.));a_2['aF']=[(66,-124),(66+(hx_/.88-66)*.62,-124+(hy_+124)*.40),(hx_/.88,hy_+6)];a_2['hF']=('fist',-.2,1,1.);kk=KF(t,[(34,0.),(43,1.,'io')]);a_2['lN']=(a_2['lN'][0],(-52-20*kk,-32-20*kk),(-36-46*kk,-2-24*kk,.55*kk,1,1.));special(c,x,y,a_2,s_,w*1.05,-1)
            else:
                fluff(c,x,y,s_,w*1.05,-1,seed=1,**b)
                if t>=45:                                        # two ears still look over the fence
                    from special import sear
                    dn=KF(t,[(45,60.),(50,0.,'out'),(60,6.),(68,150.,'in'),(80,150.)]);tw_=5*sin(t*.5);PQ=Pen(c,w*1.05);sear(PQ,[(702,900+dn),(706,846+dn),(724+tw_,800+dn),(762+tw_,772+dn)],.92);sear(PQ,[(668,900+dn),(664,840+dn),(652-tw_,792+dn),(616-tw_,764+dn)],.95)
            c.restore();c.restore()
        t>=35 and front_(c,'low',w,**k);t>=29 and front_(c,'up',w,**k)
        if t>=30:                                                # the last we see of him
            r=KF(t,[(62,0.),(64,1.,'in'),(70,1.)]);sl=KF(t,[(52,0.),(60,12.,'io'),(66,60.,'in')]);P=Pen(c,w*1.05)
            if t<55: c.save();c.clipRect(skia.Rect(tx-90,tY-40,tx+80,tY+90));c.translate(tx+4,tY+30+sl);c.scale(1.02,1.02);[P.shape([(-30,-13+q*13-2*q,0),(-26,-18+q*13),(4,-20+q*13),(17,-13+q*13),(4,-5+q*13),(-26,-6+q*13)],FU) for q in range(3-int(t>=62)-int(t>=64))];c.restore()
    return nend(fr,cam,t)
def f8(t):
    """the fence shuts. In the dark there are two eyes. Then not even those"""
    u=t if t<57 else 57 if t<78 else 57+(t-78)*23/16.
    if t<54: from acts3 import f8_walk;return f8_walk(t)             # on tiptoe
    f=f8_(u,t)
    return f
def f8_(t,T):
    """from inside: the night is a gap between two rows of teeth, and it closes"""
    fr=Frame('#000000');c=fr.c;op=KF(t,[(0,1.05),(10,1.12),(50,1.0),(55,.0,'in'),(57,.10,'out'),(60,.0)]);sh=16*max(0,1-(t-55)/7.) if t>=55 else 0;c.save();z=1.10+.0009*t;c.translate(960,540);c.scale(z,z);c.translate(-900,-570);behindteeth(c,t,sh,op,(KF(t,[(0,1100.),(62,960.),(72,860.),(80,300.)]),KF(t,[(60,0.),(68,110.,'io'),(76,120.),(82,60.)])));tongueduck(c);X=KF(t,[(0,1010.),(14,1010.),(24,860.,'lin'),(34,760.,'lin'),(64,760.),(72,700.,'io'),(80,-200.,'in')])
    s=1.28;a=t*.65;walk_=14<=t<34;d=KF(t,[(0,1.),(30,.35),(55,.35),(58,.8)])
    b=dict(sx=.58,btn=0,hide='c',thread=t*.1,mouth='flat',look=(.85,-.2),eye=(1.12,1.12) if t not in(40,41) else (.05,.05),earN=(-.35,.3,1.),earF=(.25,.3,1.),hN=(-88,-50,'open',.2),hF=(112,-58,'open',-.1),eN=.8,eF=-.8);fl_=-1
    if walk_: b.update(fN=(-20+36*cos(a),-3-30*max(0,sin(a)),0.),fF=(40-36*cos(a),-3-30*max(0,-sin(a)),0.),up=5*abs(sin(a)))
    if 34<=t<54: b.update(look=KF(t,[(34,(.85,-.2)),(38,(.5,-.9),'io'),(46,(.5,-.9)),(52,(.9,.2),'io')]))
    if t>=55: b.update(look=(-.9,-.1),eye=(1.25,1.25),earN=(-.1,-.1,1.15),earF=(.1,.1,1.15),mouth='gulp' if t<64 else 'scream',m=1.,sy=1+.12*max(0,1-(t-55)/6.))
    if t>=70: b.update(lean=.3,hN=(-150,-120,'open',0.),hF=(170,-150,'open',0.),earN=(1.2,.3,1.15),earF=(1.4,.3,1.15))
    lift=KF(t,[(62,0.),(70,70.,'io'),(80,30.)]) if t>=62 else 0
    if T>=58 and t<74: b['eye']=(.02,.02)                        # in the dark only the shining ones, not four
    with nlayerw(c):
        shadow(c,X-20,ty(max(0,X))+32,110,14,'#12060C',.5);c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#%02X%02X%02X'%(int(255-150*d),int(255-150*d),int(255-120*d)),'#04060E')));fluff(c,X,ty(max(0,X))+30-(lift*.4 if t<74 else 0),s,5.6,fl_,seed=1,**b);c.restore()
    if T>=56:
        c.drawColor(C('#07040A',KF(T,[(56,0.),(58,.93),(78,.93),(86,.80)])))                              # dark
        ex,ey=X-38*s,ty(max(0,X))+30-(lift*.4 if t<74 else 0)-150*s;lx=KF(T,[(58,-.8),(62,-.8),(65,.8,'io'),(69,.8),(72,0.,'io'),(76,0.),(79,.8,'io')]);o=0. if T<59 or 66<=T<=67 else 1. if T<72 else 1.25;P=Pen(c,3.)
        if o>0: [(c.drawPath(topath(cr(ellp(ex+q*r_,ey,(26 if q<0 else 21)*s*.95,(36 if q<0 else 31)*s*o,18),True)),fillp('#DCE2F2')),c.drawPath(topath(cr(ellp(ex+q*r_+lx*9*s,ey+(4 if T<72 else -6)*s,9*s,13*s,14),True)),fillp('#07040A'))) for q,r_ in((-1,28*s),(1,24*s))]
    c.restore();vigh(c,.75);return fr.arr()
@tl(((0,0),(36,38),(37,44),(62,84)))
def f9(t):
    """gone. and the night goes on"""
    cam=cuts(t,[(0,(820,760,1.35),(816,756,1.40)),(40,(1000,560,.66),(1000,560,.66))]);w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);tt=t+64
    with nlayer(c):
        brushy(c,1660,GY+2,1.35,.95,w);shadow(c,1462,GY+14,96,9,'#0C0B14',.45);specs(c,1470,GY-24,0,1.,w)
        if t<40: sleeper(c,30,w,hy=-96,hr=.0+.03*sin(t*.9)*(t<16),jaw=KF(t,[(0,.02),(4,.16),(7,.02),(11,.14),(14,.02),(18,.05),(40,.05)]),bulge=1-(t-10)/18. if 10<=t<28 else None,bag=KF(t,[(0,.70),(26,.70),(30,.95,'back'),(36,.80)]))
        else: sleeper(c,tt,w)
    flakes(c,[(-4,880,740,.45,10),(6,930,700,.30,12)],t,life=150);t>=40 and zz(c,tt);return nend(fr,cam,t)
SHOTS=[('f1',88),('f2',94),('f3',100),('f4',102),('f5',170),('f6',138),('f7',62),('f8',94),('f9',62)]
