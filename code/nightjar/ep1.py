"""ep1.py: AS LOUD AS YOU ARE. python3 ep1.py still s1 0 20 40 | render s1 | all"""
from attic import *
PT_=V(4.2,1.39,0)      # where the pot stands on the old chimney
def ink(c,cam,lw=4.6): return Ink(c,cam,L=LGT,lw=lw)
def lampq(p,d,g,l=(-.60,.80),**k): return dict(p=p,d=d,g=g,l=l,**k)
def bgA(I,potn=True,town_=True):
    sky(I);town(I);tower(I,TW,.12,bell=0.);B.draw(I);A.draw(I)
    if potn: pot(I,PT_,.26,I.lw*.8)
def rimclip(c,I,p,r,h):
    """whoever is inside the pot can only be seen above its front edge"""
    u=V(0,1,0);H_=hull(I.cam(np.vstack([ring(p,u,r*.80,8),ring(p+u*h*.8,u,r*.62,8),ring(p+u*h*.76,u,r*.84,8),ring(p+u*h,u,r*.84,8)])));M=hull(I.cam(ring(p+u*h,u,r*.64,8)));z=skia.Path();z.setFillType(skia.PathFillType.kEvenOdd);z.addRect(skia.Rect.MakeXYWH(-50,-50,2020,1180));[z.addPoly([skia.Point(float(x),float(y)) for x,y in q],True) for q in(H_,M)];c.clipPath(z,True)
PR,PH=.26,.546                       # the pot
TOP=PT_+V(0,PH,0);SZ=.42             # its rim; how big somebody is who has heard nothing
eh=lambda **k:deep(E0,**k)
# ------------------------------------------------------------------ 1. the town, and somebody on a roof
class S1:
    n=90
    def __init__(s):
        X=-3.6;s.bg=Bg(bgA);Q0=deep(CROUCH,at=(X,0,0),yaw=-42.,fl=(.20,0,.09,0,16,0),fr=(-.20,0,-.11,28,-12,0),pole=lampq((.36,-.04,-.16),(.16,1.,-.04),(None,.0),(-.44,.92)),hl=(.36,-.26,.10),hd=(6,10,0),lid=(.62,.62),mc=.3);Q1=deep(Q0,hd=(-22,-6,0),ch=(2,18,0),lid=(.05,.05),px=.95,brow=.7,frown=.1)
        Q2=deep(Q1,pel=(.04,.50,0),ch=(20,30,0),pr=(10,24,0),hd=(-34,-4,0),frown=.5,lid=(.12,.12),pole=lampq((.36,.04,-.16),(.62,.9,.10),(None,.0),(-.44,.92)))
        s.T=Track((0,Q0),(56,Q1,7,'pop'),(74,Q2,9,'pop'))
        s.yaw=Ch((0,lambda t:200-3.1*t+16*sin(t*.16)),(47,4.,6,'pop'));s.ar=Ch((0,lambda t:160-2.6*t-20*sin(t*.12)),(45,2.,5,'snap'))
        def pose(t):
            q=s.T(t);q['pel']=(q['pel'][0],q['pel'][1]+breath(t,.007,40),q['pel'][2]);v=max(0,1-(t-50)/9.)*sin(t*2.4)*5 if t>=50 else 0
            q['squall']=dict(yaw=s.yaw(t)+v,arrow=s.ar(t)+v*1.4,jaw=(1. if 50<=t<55 else 0.),neck=Ch((0,0.),(48,-.7,4,'pop'),(58,0.,8))(t),lid=Ch((0,.5),(46,0.,3))(t),wing=Ch((0,0.),(48,.8,3,'pop'),(56,0,8))(t),tail=Ch((0,0.),(48,1.,3,'pop'),(57,0.,8))(t),rod=Ch((0,.30),(47,.46,4,'pop'))(t));return q
        s.a=Actor(pose,lambda t:(-.012-.006*sin(t*.21),.002+.004*sin(t*.3),-.004))
    def cam(s,t): u=ez(t,0,90);g=ez(t,26,72);h=V(-3.6,.76,0);k=lerp(4.7,4.0,u);p=h-V(.40,.235,-1.)*k;az=rad(lerp(44.,38.5,g));return Cam(p,p+V(sin(az),lerp(.215,.150,g),-cos(az)),fov=lerp(50,33,g),roll=lerp(-6,-4,g))
    def __call__(s,c,t):
        cam=s.cam(t);s.bg(c,cam,4.4);I=ink(c,cam);s.a.draw(I,t,sh=(A.top(),WDD),lw=lerp(3.6,5.4,ez(t,26,72)));q,J,_=s.a.at(t);b,u=J['socket'];waves(I,b+u*.66+V(.14,0,0),-cam.f+V(.5,0,0),t-51,13,1.25,.10,2)
# ------------------------------------------------------------------ 2. he has something; so has she
class S2:
    n=60
    def __init__(s):
        X=-3.6;s.bg=Bg(lambda I:(sky(I),town(I)));base=deep(STAND,at=(X,0,0),yaw=0.,pel=(0,.60,0),pr=(0,14,0),ch=(-2,14,0),lid=(.45,.45),fl=(.18,0,.10,0,10,0),fr=(-.18,0,-.10,0,-10,0),pole=lampq((.24,-.31,.33),(.10,1.,-.06),(.0,None),(-.42,.12)),mc=.1,hr=(.10,-.40,-.22),hd=(-66,12,2),px=-.2,py=-.4)
        a=deep(base,hd=(-14,-2,-3),px=.75,py=0.,lid=(.02,.02),brow=.8,frown=-.1);b=deep(a,hd=(-18,2,-7),lid=(.34,.28),brow=(0.,.9),frown=.45,mc=1.,smirk=.8,ms=-.9,mw=1.15,px=.6);d=deep(b,pole=lampq((.28,.0,.34),(.16,1.,-.10),(.0,None),(-.42,.16)),ch=(4,12,0));e=deep(d,pole=lampq((.28,.0,.34),(.16,1.,-.10),(.0,None),(-.50,.40)))
        s.T=Track((0,base),(9,a,6,'pop'),(25,b,8,'pop'),(35,d,6,'pop'),(43,e,3,'pop'));s.o=Ch((0,0.),(47,.40,3,'pop'),(51,1.,4,'pop'))
        def pose(t):
            q=s.T(t);q['pel']=(q['pel'][0],q['pel'][1]+breath(t),0);q['open']=s.o(t);w=max(0,1-t/12.)*sin(t*2.4)*6;q['squall']=dict(yaw=Ch((0,-10.),(20,-34.,5,'pop'),(33,-8,6,'pop'))(t)+w,arrow=2.+w*1.4,lid=Ch((0,0.),(22,.45,4),(33,.2,4))(t),neck=Ch((0,-.5),(20,.5,5,'pop'),(33,0,6,'pop'))(t),jaw=0.,bx=.6,rod=.46,s=1.25);return q
        s.a=Actor(pose,lambda t:(-.008,.002+.003*sin(t*.3),0))
    def cam(s,t): u=ez(t,0,60);return Cam((-1.85+.10*u,1.16,1.72-.10*u),(-3.40,1.29,-.15),fov=lerp(29,27.5,u),roll=5)
    def __call__(s,c,t): cam=s.cam(t);s.bg(c,cam,5.);I=ink(c,cam,6.);s.a.draw(I,t,lw=6.4)
# ------------------------------------------------------------------ 3. somebody lives in the old chimney
class S3:
    n=68
    def __init__(s):
        s.bg=Bg(lambda I:(sky(I,msize=1.25,md=(.42,.135,-1.),clouds=1),town(I),tower(I,TW,.12,bell=0.),A.draw(I)));h=lambda **k:eh(yaw=-78.,**k);hands=dict(el=(-.2,.3,.9),er=(-.2,.3,-.9))
        s.edge=TOP+V(-.045,0,.190)                                # where he can stand: the front of the rim
        s.at=Ch((0,-.62),(5,-.36,12,'soft'),(28,-.17,5,'pop'))
        s.T=Ch((0,h(lid=(0.,0.),hl=(.02,-.2,.12),hr=(.02,-.2,-.12),aiml=(.2,.2,1.),aimr=(.2,.2,-1.))),(12,h(hl=(.02,-.2,.12),hr=(.02,-.2,-.12),aiml=(1.,.3,.9),aimr=(.9,.2,.7),px=-.6),5,'pop'),(20,h(hl=(.02,-.2,.12),hr=(.02,-.2,-.12),aiml=(1.,.1,-.7),aimr=(.5,.2,-1.),px=.6),5,'pop'),
            (28,h(hl=(.15,-.07,.17),hr=(.15,-.07,-.17),aiml=(1.,.3,.4),aimr=(1.,.3,-.4),fan=(.6,.6),gl='flat',gr='flat',**hands),5,'pop'))
        s.U=Ch((0,h(pel=(0,.34,0),hl=(.16,-.16,.2),hr=(.16,-.16,-.2))),(45,h(pel=(0,.38,0),ch=(0,16,0),hl=(.20,-.10,.30),hr=(.20,-.10,-.30),gl='open',gr='open'),3,'soft'),(49,h(pel=(0,.46,0),hl=(.10,-.28,.22),hr=(.10,-.28,-.22),mc=.6),6,'pop'),(57,h(pel=(0,.46,0),hd=(-8,0,-16),ch=(-6,2,-8),hl=(.12,-.24,.24),hr=(.10,-.26,-.22),mc=1.3,aiml=(.7,.9,.5),aimr=(1.,.2,-.7),px=-.3),7,'pop'))
    def cam(s,t): u=ez(t,0,72);return Cam((3.18+.08*u,2.12,2.30-.20*u),(4.14,2.19,0),fov=33,roll=5)
    def __call__(s,c,t):
        cam=s.cam(t);s.bg(c,cam,5.);I=ink(c,cam,6.);I.sh*=.75;bl=1. if 36<=t<38 or 66<=t<68 else 0.
        pot(I,PT_,PR,6.,h=PH)
        if t<40:
            q=s.T(t);q=deep(q,at=tuple(TOP+V(0,s.at(t),0)),lid=(max(bl,q['lid'][0]),)*2);c.save();rimclip(c,I,PT_,PR,PH);echo(I,q,6.,sz=SZ);c.restore()
            if t>=28:   # his hands lie on the rim, outside
                c.save();H_=hull(cam(np.vstack([ring(PT_,V(0,1,0),PR*.8,8),ring(TOP,V(0,1,0),PR*.84,8)])));M=hull(cam(ring(TOP,V(0,1,0),PR*.64,8)));c.clipPath(path(H_),True);c.clipPath(path(M),skia.ClipOp.kDifference,True);hands(I,q);c.restore()
        else:
            u=clamp((t-40)/6.);p=lerpv(TOP+V(0,-.17,0),s.edge,sm(0,1,u))+V(0,.16*sin(pi*u),0);q=s.U(t);q=deep(q,at=tuple(p),lid=(max(bl,q['lid'][0]),)*2);
            if u<.45: c.save();rimclip(c,I,PT_,PR,PH);echo(I,q,6.,sz=SZ);c.restore()
            else: u>=1 and shadow(I,lambda k:echo(k,q,6.,sz=SZ),ORD,None,p=TOP,far=.3) if False else None;echo(I,q,6.,sz=SZ)
def hands(I,q): echo(I,dict(q,only='arm'),6.,sz=SZ)
# ------------------------------------------------------------------ 4. on tiptoe
class S4:
    n=56
    def __init__(s):
        s.bg=Bg(lambda I:(sky(I),town(I),A.draw(I)));s.S=Steps3(lr([(-30,0,-1.7,0,.07),(-20,1,-1.2,0,-.07),(3,0,-.65,0,.07,13,.30),(66,1,.05,0,-.07,56,.40)]))
        base=deep(STAND,yaw=0.,pr=(0,22,0),ch=(0,34,0),hd=(0,4,0),pole=lampq((.18,-.14,-.12),(1.,.30,.10),(.20,-.14),(-.50,.72)),open=1.,lid=(.2,.2),frown=.35,mw=.7,mc=-.1);fr=deep(base,ch=(0,18,-6),hd=(0,0,6),lid=(-.05,-.05),pu=.7,brow=1.,frown=-.3,mw=.5,mc=-.4,pole=lampq((.12,.04,-.36),(.34,1.,-.12),(None,.0),(-.50,.72)),hl=(.10,.12,.42),el=(-.4,-.8,.5),gl='open',wl=(.1,.75,.7,.8,-.1,0));d=deep(base,ch=(0,30,0),lid=(.3,.3),mc=.5)
        s.T=Track((-40,base),(14,fr,5,'pop'),(43,d,8,'soft'))
        def pose(t):
            q=s.T(t);x=1.3+Ch((-40,-3.0),(-8,-2.35,12,'soft'),(6,-1.86,9,'soft'),(50,-1.60,14,'soft'))(t);w=sin(t*1.25)*(.5+.5*sin(t*.3)) if 18<t<44 else 0;q['at']=(x,0,0);q['pel']=(-.02,.62+.05*sm(8,16,t)-.06*sm(46,58,t),.0+.012*w);q['ch']=(q['ch'][0]+3*w,q['ch'][1],q['ch'][2]+4*w);feet(q,s.S,t,8,-8)
            if 6<t<52:   # one leg in the air and no idea where to put it
                u=sm(6,14,t)*(1-sm(46,58,t)*.6);q['fr']=(x+.34+.02*w,.30*u+.02*w,.09,-12*u,-8,0);q['dnr']=False
            elif t>=52: q['fr']=(x+.36,.12-.06*sm(52,60,t),.09,-8,-8,0)
            q['squall']=dict(yaw=2+3*w,arrow=2+5*w,lid=Ch((0,.3),(14,0.,3),(44,.4,6))(t),neck=Ch((0,0.),(14,-.6,4,'pop'),(44,.2,8))(t),bx=.7,s=1.25);return q
        s.a=Actor(pose,lambda t:(-.006,.002,0));h=lambda **k:eh(yaw=-50.,at=tuple(TOP+V(.02,0,.19)),**k);r=dict(pel=(0,.46,0),hl=(.10,-.28,.22),hr=(.10,-.28,-.22))
        s.E=Ch((0,h(aiml=(.7,.9,.5),aimr=(1.,.2,-.7),hd=(-8,0,-10),**r)),(6,h(aiml=(-.4,.5,-1.),aimr=(-.7,.2,-1.),fan=(.5,.8),hd=(-24,0,6),**r),4,'snap'),(22,h(aiml=(-.2,.7,-1.),aimr=(-1.,.4,-.5),fan=(.5,.9),hd=(-34,-4,10),**r),4,'snap'),(33,h(aiml=(-.4,.2,-1.),aimr=(-.8,.0,-.8),fan=(.5,1.),hd=(-30,4,-4),**r),4,'snap'),(43,h(aiml=(1,.4,.8),aimr=(1.,.4,-.1),hd=(14,0,-6),**r),7,'pop'))
    def cam(s,t): u=ez(t,0,60);return Cam((6.35-.12*u,2.55,1.70),(2.15,1.72,-.20),fov=31,roll=-6)
    def __call__(s,c,t):
        cam=s.cam(t);s.bg(c,cam,5.);I=ink(c,cam,5.);s.a.draw(I,t,lw=4.2,sh=(A.top(),WDD));pot(I,PT_,PR,7.,h=PH);echo(I,s.E(t),7.,sz=SZ)
# ------------------------------------------------------------------ 5. the plank
class S5:
    n=28;P=V(.45,0,.07)
    def __init__(s):
        s.bg=Bg(lambda I:(sky(I,stars=0),town(I),A.draw(I)));s.b=Bits(3).add(12.5,7,(.75,.02,.05),(.030,.036,.004),.016,(.014,.040),(WD,WD),.005,30,.05).add(12.5,4,(.28,.02,.06),(-.026,.034,.006),.012,(.012,.032),(WD,WD),.005,30,.04)
    def cam(s,t): return Cam((1.18,.20,1.10),(.48,.17,-.02),fov=42,roll=7,shake=shake(t,12,12,5))
    def __call__(s,c,t):
        cam=s.cam(t);s.bg(c,cam,7.);I=ink(c,cam,8.);y=Ch((0,.62),(2,.10,8,'soft'),(11,0.,1.5,'fall'))(t);pit=Ch((0,30.),(3,24.,6),(11,0.,1.5,'fall'))(t);dn=clamp((t-11)/1.5)
        P=s.P+V(0,y-(.025 if t>=12 else 0),0);yk=.7+y*.6;q={**T0,**deep(STAND,at=(P[0]-.1,0,0),pel=(-.02,.70+y*.10,0),pr=(0,18,0),ch=(0,30,0),fr=(P[0]-.05,P[1],P[2],pit,-6,0),fwr=True,fl=(-.05,0,-.07,20,6,0),fwl=True,hl=(.4,-.1,.2),hr=(.4,-.1,-.2))};J=solve(q)
        fr=lambda ink_:tove(ink_,q,J)
        shadow(I,fr,WDD,[A.top()])
        if t>=12:   # it gives: a broken plank, two teeth, a black mouth
            g=out3((t-12)/4.);f=s.P;d=.055*g;Z=[(-.33,.27),(-.05,.05),(-.16,-.02),(.10,-.10),(.02,-.17),(.20,-.27)];L=[f+V(x-.02-d*(1-abs(z)*2),.004,z+.07) for x,z in Z];R=[f+V(x+.05+d*(1-abs(z)*1.2),.004,z+.07) for x,z in Z];I.flat(L+R[::-1],INK);I.line3(R,I.lw*.6,MOON,t=(.4,.3))
            for z0,ln_ in((.12,.5),(-.12,.62)): I.line3([f+V(.10,.004,z0),f+V(.10+ln_*g,.004,z0-.02)],I.lw*.8)
        waves(I,s.P+V(.05,.02,.02),(.10,1,.25),t-12,13,1.7,.30,3,lag=2.);tove(I,q,J,None,8.);s.b.draw(I,t)
# ------------------------------------------------------------------ 6. it has heard that
class S6:
    n=46
    def __init__(s):
        s.bg=Bg(lambda I:(sky(I,msize=1.25,md=(.42,.20,-1.)),town(I),tower(I,TW,.12,bell=0.),A.draw(I)));h=lambda **k:eh(yaw=-78.,**k);s.e0=TOP+V(-.045,0,.190);s.e1=TOP+V(-.02,0,.06)
        a=h(hd=(6,0,-12),ch=(-6,2,-8),hl=(.12,-.24,.24),hr=(.10,-.26,-.22),mc=1.2,aiml=(1,.4,.8),aimr=(1.,.4,-.1))
        b=h(pel=(0,.36,0),fan=(1,1),aiml=(.0,.1,-1.),aimr=(-.1,.1,-1.),eye=1.12,pu=.6,px=-.8,hl=(.20,.05,.26),hr=(.20,.05,-.26),gl='open',gr='open',ch=(-10,-4,0))
        d=h(pel=(0,.30,0),pr=(0,10,0),ch=(0,26,0),hd=(0,20,0),ear=(.5,.5),lid=(1.,1.),frown=.4,hl=(.16,-.16,.20),hr=(.16,-.16,-.20),mc=-.6)
        e=h(pel=(0,.49,0),pr=(0,-6,0),ch=(0,-12,0),hd=(0,-8,0),fan=(1.,1.),ear=(-.1,-.1),aiml=(1,.4,.9),aimr=(1,.4,-.9),hl=(-.06,.10,.38),hr=(-.06,.10,-.38),el=(-.2,-.8,.5),er=(-.2,-.8,-.5),gl='open',gr='open',eye=1.2,pu=.7,mo=1.);f=deep(e,mo=0.,ch=(4,6,6),hd=(-6,10,10),hl=(.16,-.24,.30),hr=(.19,-.04,-.10),wr=(.1,.9,.5),ear=(0.,.12),aiml=(1,.3,.4),aimr=(1,.3,-.3),eye=1.05,mc=-.3,px=-.5,py=-.2,pel=(0,.45,0))
        s.T=Ch((0,a),(4,b,4,'snap'),(11,d,4,'soft'),(16,e,5,'pop'),(33,f,7,'pop'));s.z=Ch((0,SZ),(12,.36,3,'soft'),(15,1.02,8,'big'),(33,1.05,6))
    def cam(s,t): u=ez(t,10,26,'soft');return Cam(lerpv((3.22,2.12,2.15),(2.35,1.95,3.95),u),lerpv((4.14,2.19,0),(4.20,2.42,0),u),fov=lerp(33,36,u),roll=lerp(5,-6,u),shake=shake(t,17,18,6))
    def __call__(s,c,t):
        cam=s.cam(t);s.bg(c,cam,5.);I=ink(c,cam,6.);I.sh*=.75;q=s.T(t);z=s.z(t);jt=(sin(t*3.1)*.014 if 6<t<16 else 0);p=lerpv(s.e0,s.e1,sm(14,20,t));q['at']=tuple(p+V(jt,0,0));m=p+V(-.03,z*.74,z*.15)
        pot(I,PT_,PR,5.5,h=PH)
        for b_ in range(3):   # the crack arrives from the left
            u=(t+1.5-b_*2.4)/10.
            if 0<u<1: wave(I,(lerp(2.5,4.9,u),2.05,.05),(1.,.05,.35),.18+.62*u,.15*(1-u*.75))
        echo(I,q,5.5,sz=z,shells=0 if t<17 else 1,pulse=(t*.09)%1. if t>=17 else 0.,shell_w=1.2)
        waves(I,m+V(-.1,0,.3),cam.pos-m,t-17,14,2.8,.24,3)
# ------------------------------------------------------------------ 7. nearly
def spin(I,p,up,r=PR,h=PH,lw=5.): pot(I,p,r,lw,up=up,h=h)
class S7:
    n=90
    def __init__(s):
        s.bg=Bg(lambda I:(sky(I,msize=1.1,md=(.02,.17,-1.)),town(I),tower(I,TW,.12,bell=0.),B.draw(I),A.draw(I)))
        s.S=Steps3(lr([(-16,1,.2,0,-.08),(-9,0,.95,0,.09),(-2,1,1.75,0,-.10,6,.22),(6,0,2.40,0,.12,6,.22),(15,1,3.02,0,-.02,6,.20),(27,0,2.62,0,.13,6,.12),(38,1,3.02,0,-.05,7,.10),(66,1,2.80,0,-.10,6,.08)]))
        w=deep(WIND,yaw=0.,pole=lampq((.04,.16,.04),(-.80,.62,.30),(.22,-.16),(-.42,.80)),open=1.,squall=None);hit=deep(LUNGE,yaw=0.,ch=(-30,6,0),pr=(-20,8,0),hd=(0,-6,0),pole=lampq((.24,.13,-.02),(1.,.50,.42),(.24,-.18),(-.42,.80)));aft=deep(hit,ch=(-24,-2,0),pole=lampq((.22,.05,-.02),(1.,.30,.36),(.22,-.18),(-.42,.80)),lid=(-.05,-.05),pu=.7,frown=-.1,brow=.8,mouth='line',mw=.6,mc=-.2,px=.9,py=.2,hd=(-30,-4,0))
        re=deep(STAND,yaw=0.,ch=(10,22,0),pr=(0,12,0),hd=(-32,-4,0),pole=lampq((-.02,-.10,-.34),(.30,1.,-.25),(None,.05),(-.50,.72)),open=1.,hl=(.42,.17,.12),wl=(1.,.25,-.1),gl='open',el=(-.2,-.9,.5),lid=(-.05,-.05),pu=.6,brow=1.,frown=-.4,mouth='open',mo=.35,mw=.6,mc=-.3,px=.9,py=.2)
        dn=deep(re,ch=(0,34,0),pr=(0,18,0),hd=(-36,24,0),hl=(.36,.02,.18),py=-.6,mouth='line',mc=-.4);wi=deep(re,ch=(-8,20,0),pr=(-6,8,0),hd=(-34,14,0),hl=(.12,-.02,.24),gl='open',wl=(.3,.9,.2),lid=(1.05,1.05),frown=.5,brow=0.,mouth='open',mo=.45,mw=1.3,mc=.2,pole=lampq((.04,-.06,-.30),(.2,1.,-.1),(None,.05),(-.50,.72)));pk=deep(wi,ch=(-6,2,0),hd=(-28,-10,0),lid=(1.05,.1),brow=(0.,1.),mouth='line',mc=-.5,mw=.9,pu=.6,px=.9,py=.5,pr=(0,2,0));big=deep(pk,lid=(-.1,-.1),brow=1.,frown=-.5,mouth='open',mo=.5,mw=.6,hd=(-24,-18,0),ch=(-6,-6,0),pu=.5)
        s.T=Track((0,w),(12,hit,4,'snap'),(20,aft,5),(27,re,7,'pop'),(45,dn,6),(56,wi,3,'snap'),(68,pk,5),(76,big,5,'pop'))
        s.X=Ch((-16,-.6),(-14,1.95,18,'lin'),(5,2.16,6,'soft'),(12,2.62,5,'out'),(24,2.66,6),(34,2.80,8),(56,2.70,5,'pop'))
        def pose(t):
            q=s.T(t);x=s.X(t);cr=Ch((0,.0),(5,-.05,5),(12,-.02,3),(18,.0,6),(27,.10,6),(45,.05,6),(56,-.10,3,'pop'),(68,.02,6))(t);q['at']=(x,0,0);q['pel']=(0.,min(q['pel'][1],.72)+cr*.6,0.);feet(q,s.S,t,10,-14);q['squall']=dict(yaw=Ch((0,0.),(20,6,5),(46,-18,6),(60,4,6))(t),arrow=0.,lid=Ch((0,.3),(24,0.,3),(56,1.,3),(68,.0,4))(t),neck=Ch((0,0.),(27,-.5,4,'pop'),(45,.9,6),(56,-.8,3),(70,-.3,5))(t),wing=Ch((0,0.),(56,.8,3,'pop'),(70,.2,6))(t),s=1.15);return q
        s.a=Actor(pose);s.L_=V(6.05,0,.0)
        h=lambda **k:eh(yaw=-120.,**k);pre=h(pel=(0,.45,0),ch=(4,6,6),hd=(0,6,6),hl=(.16,-.24,.30),hr=(.19,-.04,-.10),wr=(.1,.9,.5),aiml=(1,.3,.4),aimr=(1,.3,-.3),mc=-.3,px=-.5);cr=h(pel=(0,.26,0),pr=(0,20,0),ch=(0,28,0),hd=(0,-6,0),hl=(-.16,-.10,.28),hr=(-.16,-.10,-.28),fan=(.5,.5),eye=1.15,pu=.6)
        fly=h(yaw_=0,pel=(0,.50,0),ch=(0,-14,0),hd=(0,-14,0),fl=(.14,.10,.34,-10,30,0),fr=(.02,.18,-.34,30,-30,0),hl=(-.02,.26,.42),hr=(-.02,.26,-.42),el=(-.2,.6,.8),er=(-.2,.6,-.8),gl='open',gr='open',eye=1.2,pu=.6,mouth='open',mo=.4,ear=(.5,.5));fly.pop('yaw_');sq=h(pel=(0,.24,0),pr=(0,10,0),ch=(0,16,0),hd=(0,-4,0),hl=(.10,-.16,.34),hr=(.10,-.16,-.34),fl=(.03,0,.18,0,20,0),fr=(-.03,0,-.18,0,-20,0),lid=(.5,.5));lo=h(pel=(0,.44,0),hd=(24,4,0),ch=(8,8,0),hl=(.10,-.28,.24),hr=(.16,-.16,-.18),aiml=(1,.2,.4),aimr=(1,.2,-.2),px=-.5);ld=deep(lo,hd=(20,34,0),ch=(8,22,0),py=-.6);hr_=h(pel=(0,.38,0),fan=(1.,1.),aiml=(.6,-.6,.6),aimr=(.6,-.6,-.6),eye=1.2,pu=.5,hl=(.16,.02,.32),hr=(.16,.02,-.32),gl='open',gr='open');bg_=h(pel=(0,.50,0),ch=(0,-10,0),hd=(0,2,0),fan=(1,1),hl=(-.02,.12,.42),hr=(-.02,.12,-.42),el=(-.2,-.8,.5),er=(-.2,-.8,-.5),gl='open',gr='open',eye=1.05,pu=.6,mo=1.,mouth='open',fl=(.05,0,.13,0,20,0),fr=(-.05,0,-.13,0,-20,0));sc=deep(bg_,mo=0.,ch=(0,14,0),hd=(4,22,0),hl=(.20,-.06,.20),hr=(.20,-.06,-.20),wl=(.3,.9,-.2),wr=(.3,.9,.2),eye=1.1,mc=-.5,py=-.4,aiml=(1,.1,.4),aimr=(1,.1,-.4),ear=(.1,.3))
        s.E=Ch((0,pre),(9,cr,4,'soft'),(13,fly,3,'snap'),(25,sq,2,'snap'),(29,lo,6,'pop'),(46,ld,6),(57,hr_,3,'snap'),(63,bg_,6,'pop'),(78,sc,6,'pop'));s.z=Ch((0,1.05),(58,.96,5),(63,2.7,9,'big'))
        s.b=Bits(9).add(56,16,(4.5,-4.2,4.6),(.0,.20,-.035),.055,(.07,.16),(OR,OR,ORD),.013,44,.25)
        # the pot goes round on its foot like a coin, then over the edge
        s.sm=None
    def potpos(s,t):
        if t<16: return PT_,V(0,1,0)
        if t<46: u=(t-16)/30.;a=.95*(t-16)*(1-.38*u);am=lerp(.62,.30,min(1,u*1.6))+(.55*max(0,(u-.75)*4));e=lerpv(PT_,PT_+V(.20,0,.34),u);up=nz(V(sin(a)*am*(1-max(0,(u-.8)*5)),1,cos(a)*am+max(0,(u-.8)*5)*.9));lift=PR*.80*float(np.sqrt(max(0,1-up[1]**2)));return e+V(0,lift,0),up
        a=t-46;p=PT_+V(.20,.10,.40)+V(.004*a,0,.075*a)-V(0,1,0)*(.012*a*a);g=.9+.21*a;return p,nz(V(.1,cos(g),sin(g)))
    def cam(s,t): u=ez(t,46,56);v=ez(t,60,72);return Cam(lerpv(lerpv((3.45,1.30,5.9),(3.65,1.75,6.3),u),(3.7,1.0,7.4),v),lerpv(lerpv((3.95,1.30,0),(4.15,1.15,0),u),(4.35,1.72,0),v),fov=40,roll=lerp(5,-5,v),shake=[a+b for a,b in zip(shake(t,16,18,5),shake(t,57,22,7))])
    def __call__(s,c,t):
        cam=s.cam(t);s.bg(c,cam,4.6);I=ink(c,cam,5.);p,up=s.potpos(t);z=s.z(t);q=s.E(t);e0=TOP+V(-.02,0,.06)
        if t<13: at=e0
        elif t<25: u=(t-13)/12.;at=lerpv(e0,s.L_,u)+V(0,1.15*sin(pi*u)*(1-u*.25),0)
        else: at=s.L_
        q['at']=tuple(at+V((sin(t*3.1)*.02 if 57<t<64 else 0),0,0));I2=ink(c,cam,5.);I2.sh*=.8;f=lambda k:echo(k,q,4.8,sz=z)
        if t>=20: shadow(I,f,WDD,[A.top()])
        behind=t<46
        if behind and t>=16: spin(I,p,up)
        if t<16: spin(I,p,up)
        # the rings that come up from the street
        if t>=57:
            for b_ in range(3):
                u=(t-57-b_*3)/15.
                if 0<u<1: wave(I,V(4.6,-4.6+6.2*out3(u),3.4-2.8*u),(0,1,.22),.6+4.2*out3(u),.55*(1-u)**.7,ph=b_)
        elint(t,q,[],z);echo(I2,q,4.8,sz=z,shells=1 if z<1.6 else 2,pulse=(t*.09)%1.,shell_w=1.1,dark=.45*sm(1.2,2.6,z))
        # the lamp goes through the air
        s.a.draw(I,t,lw=4.4,sh=(A.top(),WDD),smear=('armr','arml','fingr','fingl') if 12<=t<=15 else None)
        if 12<=t<=16:
            Po,Pi=[],[]
            for k in range(7):
                g=deep(s.a.pose(t-1.1+1.1*k/6.));J=solve({**T0,**g});c0,d=J['pole'];Po.append(c0+d*1.10);Pi.append(c0+d*.80)
            swoosh(I,Po,Pi)
        if not behind: spin(I,p,up)
        if 16<=t<18: burst(I,cam.one(PT_+V(-.22,.36,.1)),150 if t==16 else 210,t)
        s.b.draw(I,t)
def burst(I,p,r,seed=0,n=9,cols=('#FFF9E6',LM),lw=None):
    """a hit: one star of light, two pictures long"""
    R=random.Random(seed);a0=R.uniform(0,6);P=[];Q=[]
    for i in range(n*2): a=a0+i*pi/n;k=r*(R.uniform(.8,1.25) if i%2==0 else .38);P.append((p[0]+k*cos(a),p[1]+k*sin(a)));Q.append((p[0]+k*.55*cos(a),p[1]+k*.55*sin(a)))
    I.c.drawPath(path(np.array(P)),I.stroke(INK,(lw or I.lw)*2));I.poly2(np.array(P),cols[1]);I.poly2(np.array(Q),cols[0])
# ------------------------------------------------------------------ 8. it runs as she runs
AL=Box((26,0,0),90.,9.,3.6,16,0,win=.7,det=2,seed=9,ch=[(-44+i*7.3,(1.9,2.6)[i%2],1.5+.3*(i%3),.8,1+i%2) for i in range(12)]+[(-41+i*12.6,-3.9,3.1,.9,2) for i in range(7)])
VR=.205
class S8:
    n=84;TS=5;ES=7
    def __init__(s):
        s.S=Steps3(lr([(k*s.TS,k%2,VR*k*s.TS+.24,0,.075*(1 if k%2==0 else -1),4,.26) for k in range(-6,15)]+[(76,1,VR*74+.42,0,-.05,4,.2)] if False else [(k*s.TS,k%2,VR*k*s.TS+.24,0,.075*(1 if k%2==0 else -1),7,.30) for k in range(-6,15)]+[(75,1,VR*75+.10,0,-.075,7,.24),(76,0,VR*76+.10,0,.075,6,.24)]));s.jump=75
        def pose(t):
            u=(t/(2.*s.TS))%1.;q=run_q(u);x=VR*t;c_=ez(t,60,70);q=deep(STAND,**q);q.update(at=(x,0,0),yaw=0.,pole=lampq((-.02,-.16,-.31),(1.,.22+.10*sin(2*pi*u),-.06),(None,.04),(-.62,.72)),open=.35,wr=(.5,-1.,.1),lid=(.28-.30*c_,)*2,brow=.6*c_,mouth='open' if t>50 else 'line',mo=.45*ez(t,50,58),mc=.7*ez(t,50,58),mw=1.1,frown=.7,er=(-1.,.1,-.5));q['pel']=(q['pel'][0],q['pel'][1]-.02-.05*ez(t,71,75),q['pel'][2])
            if t<s.jump: feet(q,s.S,t,4,-4)
            else:   # off
                a=t-s.jump;v=ez(a,0,6,'out');j=two(q,deep(JUMP,open=.35),v);j['at']=(x,.055*a-.004*a*a+.0,0);q=j;q['pel']=(q['pel'][0],q['pel'][1],0);f0=s.S.foot(0,t);f1=s.S.foot(1,t);l0=V(*JUMP['fl'][:3]);l1=V(*JUMP['fr'][:3]);g=lambda f,l,p:tuple(lerpv(f[:3],V(x+l[0],q['at'][1]+l[1],-l[2]),v))+(lerp(f[3],p,v),0,0);q['fl'],q['fr']=g(f0,l0,-20),g(f1,l1,60);q['fwl']=q['fwr']=True;q['dnl']=q['dnr']=False
            q['squall']=dict(yaw=8*sin(t*1.3),arrow=6*sin(t*1.7),lid=.1,neck=.5+.5*sin(2*pi*u*2),wing=.35+.35*sin(t*2.1),tail=.6*sin(t*1.9),bx=.6,s=1.2,hop=.02*abs(sin(2*pi*u)));return q
        s.a=Actor(pose,lambda t:(-.050,.006*sin(t*1.1),.004*sin(t*.7)))
        s.X=Ch((-30,3.3),(20,3.5,10),(30,10.5,28,'soft'))
        s.EF=[];k=0;t=-14
        while t<66: s.EF.append((t,k%2,s.ex(t)+(.60 if t<28 else .84),0,.17*(1 if k%2==0 else -1),9 if t<28 else 7,.62));k+=1;t+=s.ES if t<21 else 5 if t<28 else 4
        s.ES_=Steps3(lr(s.EF));s.b=Bits(4);[s.b.add(f[0],6,(f[2],.02,f[4]),(VR*.8,.10,.03 if f[1] else .05),.045,(.07,.14),(RF,RFD,WD),.011,26,.25) for f in s.EF if f[0]>-4]
    def ex(s,t): return VR*t+s.X(t)
    def eq(s,t):
        u=((t+14)/(2.*s.ES))%1.;q=mimic(run_q(u),yaw=0.,lid=(0,0),fan=(.6,.6),ear=(.42+.16*sin(4*pi*u),.5-.16*sin(4*pi*u)),aiml=(-1.,.3,.5),aimr=(-1.,.3,-.6),frown=0.,eye=1.1,pu=.7,mouth='line',mc=-.4);q['pel']=(0,.40+.02*cos(4*pi*u+2.4),0);q['gl']=q['gr']='open';q['hd']=(Ch((0,0.),(8,58.,6,'pop'),(24,0,6))(t),6,0);q['px']=.7*ez(t,8,12)*(1-ez(t,24,28));q['at']=(s.ex(t),0,0);return efeet(q,s.ES_,t,2.7)
    def cam(s,t):
        x=VR*t;k=ez(t,46,70);hit=[f[0] for f in s.EF if 0<=t-f[0]<4 and f[0]<58];sh=shake(t,hit[-1],9,3) if hit else (0,0);return Cam((x+7.0-3.0*k,.55+.10*k,2.3-.9*k),(x+2.6-2.4*k,1.48-.53*k,-.30+.25*k),fov=lerp(56,44,k),roll=9-15*k,shake=sh)
    def __call__(s,c,t):
        cam=s.cam(t);x=VR*t;I=ink(c,cam,4.6);sky(I,drift=0);town(I);AL.draw(I);q,D=s.eq(t);z=2.7;e=lambda k:echo(k,q,5.,sz=z);sp=t
        speed(I,t,9,'#4FA9A0',3,rad(-8 if t<60 else 6),.9,30,420)
        for f in s.EF:
            if 0<=t-f[0]<13: waves(I,(f[2]+.1,.03,f[4]),(0,1,0),t-f[0],12,2.3,.34,2)
        far=cam.z(q['at'])>-1.2;gx=cam.z(V(q['at'])+V(0,1.4,0))
        s.a.draw(I,t,sh=(AL.top(),WDD),lw=lwf(cam,(x,1.,0)),smear=('footl','bootl','bootr','legl','legr') if t%5 in(3,4) and t<s.jump else None)
        s.b.draw(I,t)
        if gx>.9:
            shadow(I,e,WDD,[AL.top()]);elint(t,q,D,z);echo(I,q,clamp(lwf(cam,(q['at'][0],1.6,0),.8),3,8),sz=z,shells=2,pulse=(t*.10)%1.,shell_w=.8,dark=.45)
# ------------------------------------------------------------------ 9. four metres of nothing, seen from the bottom
def two_(a,b,u): return mixv(a,b,u)
class S9:
    n=76
    def __init__(s):
        def bg(I):
            sky(I,md=(.035,.80,-1.),msize=1.75,clouds=0);[I.flat([I.cam.pos+V(*p)*40 for p in L],SKY3) for L in([(-5,4.0,-6),(-2.6,4.5,-6),(-1.9,4.9,-6),(-.9,4.6,-6),(.6,4.35,-6),(-1.,4.1,-6),(-3,3.8,-6)],[(5,6.,-6),(2.2,6.6,-6),(1.2,6.5,-6),(3.,5.7,-6)])];A.draw(I);B.draw(I)
            for (y,z0,zz,sg,nn,cs) in((-1.9,2.2,2.5,.35,1,((1,3,1.0,'#E8562A','#8F2A22'),(4,5,.7,BO,BOD),(7,8,.8,RF,RFD))),(-3.5,3.4,3.1,.4,2,((2,4,.9,'#E9B44C','#8E5A2A'),(6,8,.8,BO,BOD)))):
                w=wire((6.9,y,z0),(11.1,y-.3,zz),sg,10);I.line3(w,I.lw*.55,t=(1,1));[cloth(I,w,a,b,h,cl,cd,.10*nn%.3,cut=(nn+a)%2) for a,b,h,cl,cd in cs]
        s.bg=Bg(bg)
        s.S=Steps3(lr([(-13,1,2.1,0,-.08),(-6,0,3.05,0,.08,7,.3),(1,1,4.0,0,-.08,7,.3),(8,0,5.0,0,.08,7,.3),(15,1,5.95,0,-.08,7,.3),(22,0,6.62,0,.09,7,.2),(28,1,6.42,0,-.10,5,.12)]));st=deep(STAND,pel=(0,.66,0),pr=(0,14,0),ch=(0,20,0),pole=lampq((-.02,-.12,-.34),(1.,.35,-.06),(None,.04),(-.62,.72)),open=.35)
        run=deep(st,**{k:v for k,v in run_q(.1).items()});stop=deep(st,pel=(-.10,.62,0),pr=(0,-12,0),ch=(0,-18,8),hd=(0,16,0),hl=(-.10,.22,.40),el=(-.5,.2,.8),gl='open',wl=(-.3,.8,.5));low=deep(st,pel=(.02,.40,0),pr=(0,30,0),ch=(0,40,0),hd=(0,-10,0),hl=(-.38,-.10,.26),el=(-1,.3,.4),gl='fist')
        jp=deep(JUMP,open=.35,hl=(.22,.05,.22));jp2=deep(jp,hl=(.32,.08,.22),fl=(.40,.10,.10,-14,0,0),fr=(.10,.30,-.12,20,0,0),pr=(6,-2,0),ch=(-6,2,0));ld=deep(st,pel=(-.03,.42,0),pr=(0,22,0),ch=(0,30,0),hd=(0,-4,0),hl=(.34,.16,.34),gl='open');wob=deep(ld,pel=(-.10,.60,0),pr=(0,-10,0),ch=(0,-20,10),hd=(0,10,0),hl=(-.16,.30,.40),el=(-.4,.4,.8),wl=(-.4,.8,.4));fin=deep(st,pel=(.02,.68,0),pr=(0,10,0),ch=(0,10,0),hd=(0,20,0),hl=(.1,-.3,.25))
        s.T=Track((0,run),(20,stop,6,'pop'),(29,low,5,'soft'),(35,jp,5,'pop'),(46,jp2,6,'soft'),(51,ld,3,'snap'),(56,wob,6,'pop'),(67,fin,7))
        s.J0,s.J1=35,51;e9=lambda t:12.0+max(0,t-24)*.24;s.R9=Steps3(lr([(-30,0,12.10,-.5,.32),(-30,1,11.92,-.5,-.32)]+[(28+7*k,(k+1)%2,e9(28+7*k)+.56,-.5,.17*(-1 if k%2==0 else 1),8,.62) for k in range(6)]))
        def pose(t):
            q=s.T(t)
            if t<s.J0: x=follow(s.S,t);q['at']=(x,0,0);feet(q,s.S,t,6,-6)
            elif t<s.J1: u=(t-s.J0)/(s.J1-s.J0);v=u+.05*sin(2*pi*u);q['at']=(lerp(6.52,11.30,v),lerp(0,-.5,u)+1.15*4*u*(1-u)*(1.05-.1*u),0);w=clamp((t-s.J0)/2.);[q.update({f:tuple(lerp(a,b,w) for a,b in zip(((.10 if f=='fl' else -.10),0,(.09 if f=='fl' else -.10),20,0,0),q[f]))}) for f in('fl','fr')]
            else: q['at']=(11.30+.02*sin((t-51)*.8)*(t<66),-.5,0);[q.update({f:(x_,-.5,z_,p_,0,0),'fw'+f[1]:True}) for f,x_,z_,p_ in(('fl',11.42,-.10,0.),('fr',11.20,.09,0.))]
            q['squall']=dict(yaw=30*sin(t*.9) if t>s.J0 else 8*sin(t*1.2),arrow=0,lid=0.,wing=.5+.5*sin(t*1.8),neck=-.4,s=1.15);return q
        s.a=Actor(pose,lambda t:(-.030 if t<51 else -.004,.018 if s.J0<t<s.J1 else 0,0));s.b=Bits(2).add(20,7,(6.95,-.06,.05),(.035,.0,.01),.02,(.05,.10),(RF,RFD,WD),.010,40,.12).add(18,9,(11.2,-.5,.05),(-.035,.02,.02),.03,(.06,.13),(RF,RFD),.010,40,.2).add(52,5,(11.1,-.6,.05),(-.02,.0,.02),.02,(.05,.10),(RF,RFD),.010,30,.1)
    def cam(s,t): u=ez(t,0,60);return Cam((8.55+.75*u,-4.1,6.9),(8.80+.60*u,.92,0),fov=lerp(43,38,u),roll=lerp(-7,6,u),shake=[a+b for a,b in zip(shake(t,18,20,7),shake(t,51,9,5))])
    def __call__(s,c,t):
        cam=s.cam(t);s.bg(c,cam,5.);I=ink(c,cam,5.);z=2.7
        if t<62:   # the big one first
            u=(t-1)/17.;v=clamp(u);x=lerp(5.6,12.0,v);y=lerp(0,-.5,v)+1.3*4*v*(1-v);st=dict(yaw=0.,fan=(1,1),aiml=(-1,.2,.5),aimr=(-1,.2,-.5),px=.2,py=-.3,gl='open',gr='open')
            fl=eh(pel=(0,.46,0),pr=(0,10,0),ch=(0,12,0),fl=(.36,.24,.16,-20,0,0),fr=(-.36,.24,-.16,50,0,0),hl=(.10,.24,.42),hr=(-.10,.24,-.42),el=(-.2,.4,.9),er=(-.2,.4,-.9),**dict(st,ear=(.6,.6)));sq=eh(pel=(0,.30,0),ch=(0,24,0),hl=(.16,-.08,.36),hr=(.16,-.08,-.36),**dict(st,ear=(.1,.1)))
            q=two_(fl,sq,sm(.9,1.05,u)) if u<1.2 else two_(sq,eh(pel=(0,.44,0),ch=(0,10,0),hl=(.2,-.2,.3),hr=(-.2,-.2,-.3),**st),sm(20,25,t));x+=max(0,t-24)*.24
            if t>=24:
                q=mimic(run_q(((t-28)/14.+.5)%1.),yaw=0.,fan=(1,1),ear=(.5,.5),aiml=(-1,.3,.5),aimr=(-1,.3,-.5),gl='open',gr='open');q['pel']=(0,.40+.02*cos(4*pi*((t-28)/14.+.5)+2.4),0)
            q['at']=(x,y,0);D=[]
            if t>=18: q,D=efeet(q,s.R9,t,z)
            if x<16.5: elint(t,q,D,z);echo(I,q,5.,sz=z,shells=2,pulse=(t*.10)%1.,dark=.45)
        waves(I,(11.9,-.5,.2),(.0,.55,1.),t-18,14,3.0,.35,3)
        s.a.draw(I,t,lw=4.6);waves(I,(11.35,-.45,.2),(.0,.55,1.),t-51,11,1.1,.14,2);s.b.draw(I,t)
        if t>=57:   # and one tile that has had enough
            a=t-57;o=V(11.25,-.42,.32);e_=V(10.75,-3.7,4.75);v=a/11.;p=lerpv(o,e_,v*v*.8+.2*v)+V(0,.10*abs(sin(a*1.1)),0) if a<11 else e_+(cam.pos-e_)*min(.955,((a-11)/7.)**1.3*.955);n=nz(cam.pos-p);e1=nz(np.cross(n,V(.2,.3,1.)));e2=np.cross(n,e1);an=a*.27;e1,e2=e1*cos(an)+e2*sin(an),e2*cos(an)-e1*sin(an);w=.21;f1=.35+.65*abs(cos(a*.35));P=[p+e1*w*.62+e2*w*f1,p-e1*w*.62+e2*w*f1,p-e1*w*.62-e2*w*f1*.8,p-e2*w*f1*1.12,p+e1*w*.62-e2*w*f1*.8]
            if cam.z(p)>.16: I.solid([Part([x_-n*.03 for x_ in P],RFD,None,flat=True),Part(P,RF,RFD,.22,flat=True)],clamp(cam.px(p)*.016,4,26),rim=False)
# ------------------------------------------------------------------ 10. that was loud
class S10:
    n=44
    def __init__(s):
        s.far=Bg(lambda I:(sky(I),town(I)));s.S=Steps3(lr([(-30,0,12.62,-.5,.10),(-30,1,12.36,-.5,-.09),(32,1,12.95,-.5,-.09,6,.2),(37,0,13.95,-.5,.08,7,.3),(42,1,14.95,-.5,-.08,7,.3)]))
        st=deep(STAND,yaw=0.,pel=(0,.66,0),pr=(0,10,0),ch=(0,10,0),pole=lampq((.02,-.10,-.36),(.30,1.,-.08),(None,.05),(-.50,.72)),open=.35);wi=deep(st,pel=(0,.52,0),ch=(0,30,0),pr=(0,16,0),hd=(0,26,0),hl=(.04,.20,.22),el=(-.3,-.4,.9),gl='open',wl=(-.1,1.,-.4));pk=deep(st,ch=(0,2,0),hd=(0,-10,0),hl=(.10,-.32,.26));go=deep(st,pel=(.02,.62,0),pr=(0,24,0),ch=(0,34,0),hd=(0,0,0),hl=(-.30,-.10,.24),el=(-1,-.1,.5),gl='fist',pole=lampq((-.02,-.12,-.33),(1.,.3,-.06),(None,.04),(-.62,.72)))
        s.T=Track((0,st),(2,wi,3,'snap'),(16,pk,6,'pop'),(28,go,6,'pop'))
        def pose(t): q=s.T(t);x=follow(s.S,t,2);q['at']=(x,-.5,0);feet(q,s.S,t,8,-8);w=max(0,1-abs(t-7)/8.)*sin(t*2.6);q['squall']=dict(yaw=14*w,arrow=10*w,lid=Ch((0,.2),(3,1.,2),(16,0.,4))(t),neck=Ch((0,0.),(3,-.9,3),(17,.2,6))(t),wing=Ch((0,0.),(3,1.,3),(17,0.,6))(t),s=1.2);return q
        s.a=Actor(pose,lambda t:(.03 if 3<t<9 else -.004,0,0))
        st=dict(yaw=0.,gl='open',gr='open');s.E=Ch((0,eh(pel=(0,.46,0),ch=(0,4,0),hd=(0,0,0),hl=(.1,-.2,.26),hr=(-.1,-.2,-.26),aiml=(.6,.3,.8),aimr=(.6,.3,-.8),**st)),(9,eh(pel=(0,.38,0),ch=(0,10,0),aiml=(-1,.1,.5),aimr=(-1,.1,-.5),fan=(1,1),hl=(.1,.1,.34),hr=(.1,.1,-.34),**st),3,'snap'),(13,eh(pel=(0,.52,0),ch=(0,-14,0),hd=(0,-16,0),aiml=(-1,.3,.5),aimr=(-1,.3,-.5),fan=(1,1),hl=(-.1,.24,.4),hr=(-.1,.24,-.4),el=(-.2,.4,.9),er=(-.2,.4,-.9),**st),6,'big'),(23,eh(pel=(0,.28,0),pr=(0,24,0),ch=(0,34,0),hd=(0,-10,0),hl=(-.3,-.1,.3),hr=(-.3,-.1,-.3),aiml=(-1,.2,.5),aimr=(-1,.2,-.5),ear=(.4,.4),**st),4,'soft'),(27,eh(pel=(0,.48,0),pr=(0,20,0),ch=(0,20,0),hd=(0,-20,0),fl=(.1,-.02,.2,40,0,0),fr=(-.2,.05,-.2,60,0,0),hl=(.34,.30,.3),hr=(.34,.34,-.3),el=(-.2,.3,.9),er=(-.2,.3,-.9),aiml=(-1,.2,.5),aimr=(-1,.2,-.5),ear=(.7,.7),**st),3,'snap'),(38,eh(pel=(0,.26,0),pr=(0,20,0),ch=(0,30,0),hd=(0,10,0),hl=(.3,-.2,.3),hr=(.3,-.2,-.3),aiml=(-1,.2,.5),aimr=(-1,.2,-.5),**st),3,'snap'));s.z=Ch((0,2.6),(11,3.5,9,'big'))
    def cam(s,t): u=ez(t,0,44);return Cam((9.9+.6*u,1.05,2.75-.2*u),(19.5,1.35,-1.2),fov=48,roll=-7,shake=shake(t,1,20,6))
    def __call__(s,c,t):
        cam=s.cam(t);s.far(c,cam,4.6);I=ink(c,cam,4.6);q=s.E(t);z=s.z(t);u=clamp((t-27)/12.);g=V(18.6+max(0,min(t,20))*.03,-.5,0);at=lerpv(g,V(26.6,1.6,-1.2),u)+V(0,2.0*sin(pi*u),0);q['at']=tuple(at);e=lambda:echo(I,q,clamp(lwf(cam,at+V(0,1.5,0),1.),3,6),sz=z,shells=2,pulse=(t*.10)%1.,dark=.5)
        inn=u>.72
        if inn: tower(I,TW,0.,bell=0.,front=False);e();tower_front(I,TW)
        else: tower(I,TW,0.,bell=0.)
        B.draw(I);not inn and e();s.a.draw(I,t,sh=(B.top(),WDD),lw=6.)
        for b_ in range(3):   # it comes up from the alley, over her, and on
            v=(t+3-b_*3)/15.
            if 0<v<1: wave(I,(9.+13*v,.2+.9*v,0),(1,.12,.05),1.0+1.7*v,.34*(1-v)**.6,ph=b_,ref=(0,1,0))
# ------------------------------------------------------------------ 11. he goes backwards
class S11:
    n=60
    def __init__(s):
        s.bg=Bg(lambda I:(sky(I,msize=1.15,md=(.30,.115,-1.)),town(I)));st=dict(yaw=208.,gl='open',gr='open')
        lk=eh(pel=(0,.34,0),pr=(0,14,0),ch=(0,20,0),hd=(8,12,0),hl=(.24,-.18,.30),hr=(.22,-.2,-.28),aiml=(1,.0,.3),aimr=(1,.0,-.3),lid=(.12,.12),frown=-.3,mc=-.4,**st);bk=deep(lk,pel=(0,.36,0),ch=(0,6,0),hd=(14,4,0),hl=(.10,-.10,.36),hr=(.12,-.06,-.36));no=deep(bk,hd=(-24,2,0),aiml=(-1,.3,.6),aimr=(-.8,.4,-.9),px=-.9,mc=-.2,lid=(.0,.0),pu=.7);w=deep(bk,hd=(4,6,-10),lid=(.4,.4),mc=.5,aiml=(1,.3,.4),aimr=(1,.3,-.4),px=.2)
        hit=deep(bk,pel=(.10,.30,0),pr=(0,30,0),ch=(0,44,0),hd=(0,40,0),eye=1.35,pu=.35,lid=(-.1,-.1),hl=(.3,.2,.4),hr=(.3,.2,-.4),fan=(1.4,1.4),ear=(.5,.5),mouth='open',mo=.5);sw=deep(hit,pel=(0,.46,0),pr=(0,-4,0),ch=(0,-12,0),hd=(0,-14,0),mo=1.,ear=(-.1,-.1),hl=(-.05,.24,.44),hr=(-.05,.24,-.44),el=(-.2,.4,.9),er=(-.2,.4,-.9),pu=.5)
        s.T=Ch((0,lk),(5,bk,5),(16,no,4,'snap'),(25,w,5,'pop'),(31,hit,2,'snap'),(40,sw,8,'big'));s.z=Ch((0,2.75),(38,4.3,12,'big'),(50,6.4,9,'soft'))
        s.X=Ch((0,25.62),(4,25.86,5,'pop'),(11,26.14,4,'pop'))
        s.B=Ch((0,lambda t:1.2*sin(t*.25)),(14,30.,8,'out'),(22,-9.,9,'fall'),(31,lambda t:26*math.exp(-(t-31)/22.)*sin((t-31)*.42)-3,3,'lin'))
    def cam(s,t): u=ez(t,0,30);v=ez(t,40,60);return Cam((28.5-1.*v,3.0-.5*v,7.0+1.7*v),(26.85,3.95+.6*v,-1.2),fov=lerp(41,38,u)+6*v,roll=lerp(4,7,u)-13*v,shake=shake(t,31,34,9))
    def __call__(s,c,t):
        cam=s.cam(t);z=s.z(t);hit=t in(31,32)
        if hit:   # the hit: two pictures without a town
            c.drawPaint(skia.Paint(Color=col('#2A0A3A')));I=ink(c,cam,6.);p=cam.one((26.95,4.7,-.6));P=[(p[0]+(2400 if i%2==0 else 520+90*(t-31))*cos(i*pi/13+.1*(t-31)),p[1]+(2400 if i%2==0 else 520+90*(t-31))*sin(i*pi/13+.1*(t-31))) for i in range(26)];I.poly2(np.array(P),LM);P=[(p[0]+(1500 if i%2==0 else 330)*cos(i*pi/13+.12),p[1]+(1500 if i%2==0 else 330)*sin(i*pi/13+.12)) for i in range(26)];I.poly2(np.array(P),'#FFB9D2')
        else: s.bg(c,cam,5.);I=ink(c,cam,5.)
        q=s.T(t);j=(.05*math.exp(-(t-33)/9.)*((t%2)*2-1) if t>=33 else 0);q['at']=(s.X(t)+j,1.6-max(0,z-4.3)*.35,-1.2+max(0,z-4.3)*.25);e=lambda:echo(I,q,5.6,sz=z,shells=2 if t<33 else 3,pulse=(t*(.10 if t<33 else .3))%1.,dark=.5+.5*sm(33,48,t))
        if hit: bellp(I,TW+V(0,4.2,0),s.B(t),5.);e();return
        tower(I,TW,0.,bell=s.B(t),front=False);e();z<4.6 and tower_front(I,TW)
        if t>=33: waves(I,(27.0,4.2,-.4),(cam.pos-V(27,4.2,-.4)),t-32,20,7.5,.75,5,lag=3.)
# ------------------------------------------------------------------ 12. as loud as a bell
HER=V(17.0,-.5,0)
GY=219.5
class S12:
    n=84
    def __init__(s):
        s.far=Bg(lambda I:(sky(I),town(I)));s.S=Steps3(lr([(-14,1,14.4,-.5,-.08),(-7,0,15.4,-.5,.08,7,.3),(0,1,16.35,-.5,-.08,7,.3),(6,0,17.12,-.5,.10,6,.2),(13,1,16.82,-.5,-.11,5,.1),(36,0,16.62,-.5,.10,6,.14),(43,1,16.24,-.5,-.10,6,.14)]))
        st=deep(STAND,yaw=30.,pole=lampq((.02,-.10,-.36),(.30,1.,-.10),(None,.05),(-.50,.72)),open=.4);run=deep(st,yaw=0.,pel=(0,.66,0),pr=(0,16,0),ch=(0,26,0),hl=(-.2,-.1,.24),gl='fist');stop=deep(st,pel=(-.12,.58,0),pr=(0,-10,0),ch=(0,-18,0),hd=(0,-10,0),hl=(-.02,.12,.42),gl='open',wl=(-.1,.9,.4),el=(-.5,-.6,.6));up=deep(st,pel=(-.05,.66,0),pr=(0,-6,0),ch=(0,-14,0),hd=(6,-34,0),hl=(-.10,-.20,.34),gl='open',wl=(-.4,-.5,.7));br=deep(st,pel=(-.10,.54,0),pr=(0,18,0),ch=(-18,26,0),hd=(0,6,0),hl=(.30,.30,.02),wl=(-.1,.3,-1.,.8,.2,0),el=(.3,.2,.9),gl='open',pole=lampq((-.02,-.12,-.36),(.10,1.,-.20),(None,.05),(-.50,.72)))
        s.T=Track((0,run),(5,stop,5,'pop'),(16,up,8),(40,br,5,'pop'),(66,up,10))
        def pose(t):
            q=s.T(t);q['at']=(follow(s.S,t,2)-(.10 if t>4 else 0)*sm(4,10,t),-.5,0);feet(q,s.S,t,10,-14);tr=sin(t*2.7)*(.4+.6*sm(20,40,t));q['squall']=dict(yaw=18+8*tr,arrow=30+6*tr,lid=0,neck=-.5*sm(6,14,t),wing=.3+.3*sin(t*2.2),tail=.5*sin(t*2.5),s=1.2);return q
        s.a=Actor(pose,lambda t:(-.075-.02*sin(t*1.4),.016,.045) if 42<=t<68 else (-.004,0,0))
        st=dict(yaw=GY,gl='open',gr='open');c0=eh(pel=(0,.34,0),pr=(0,16,0),ch=(0,24,0),hd=(0,20,0),hl=(.2,-.2,.34),hr=(.2,-.2,-.34),ear=(.4,.4),lid=(.6,.6),**{**st});ri=eh(pel=(0,.52,0),ch=(0,-10,0),hd=(0,-10,0),hl=(.0,.26,.46),hr=(.0,.26,-.46),el=(-.2,.3,.9),er=(-.2,.3,-.9),fan=(1,1),lid=(.1,.1),frown=.4,**st);lo=eh(pel=(0,.40,0),pr=(0,20,0),ch=(0,32,0),hd=(0,30,0),hl=(.30,.02,.44),hr=(.30,.06,-.44),wl=(.7,-.7,.1),wr=(.7,-.7,-.1),el=(-.1,.5,.9),er=(-.1,.5,-.9),fan=(1,1),aiml=(1,-.1,.4),aimr=(1,-.1,-.4),lid=(.28,.28),frown=.8,pu=.6,**st);bo=deep(lo,mo=1.,mouth='open',mw=1.25,pel=(0,.42,0),ch=(0,24,0),hd=(0,16,0),hl=(.16,.16,.48),hr=(.16,.16,-.48),lid=(.05,.05),pu=.5,fan=(1.3,1.3));s.E=Ch((-6,c0),(0,ri,10,'big'),(18,lo,12,'soft'),(40,bo,5,'big'),(64,lo,9,'soft'));s.z=Ch((0,6.4),(1,9.4,9,'big'),(10,12.2,8,'big'),(19,15.,10,'big'),(40,15.8,8))
    def cam(s,t): u=ez(t,0,30);r_=max(0,1-abs(t-14)/14.);return Cam((14.0+.25*u,.02+.1*u,2.75),(24.,lerp(2.9,4.75,u),-4.3),fov=lerp(50,60,u),roll=lerp(-6,7,u),shake=(6*r_*sin(t*2.9)+(10*sin(t*2.6) if 42<t<62 else 0),6*r_*sin(t*3.7)+(8*sin(t*3.3) if 42<t<62 else 0)))
    def __call__(s,c,t):
        cam=s.cam(t);s.far(c,cam,4.6);I=ink(c,cam,5.);I.rim=LM;q=s.E(t);z=s.z(t);q['at']=(25.5,-6.4,-7.);echo(I,q,6.,sz=z,shells=4,pulse=(t*.12)%1.,dark=1.,shell_w=.72);tower(I,TW,0.,bell=18*math.exp(-t/40.)*sin(t*.42+1.2));B.draw(I)
        J=solve(dict(q,at=(0,0,0)),B_=PE);m=V(q['at'])+(J['head']+J['Rh']@V(.14,-.08,0))*z
        s.a.draw(I,t,lw=6.,sh=(B.top(),WDD))
        for b_ in range(5):
            u=(t-42-b_*4.2)/17.
            if 0<u<1: p=lerpv(m,cam.pos+V(0,-.4,0),u*.93);wave(I,p,cam.pos-m,.5+4.6*u,.75*(1-u)+.10,ph=b_*.2)
# ------------------------------------------------------------------ 13. nobody move
class S13:
    n=78
    def __init__(s):
        s.bg=Bg(lambda I:(sky(I,moon=0),town(I),A.draw(I),B.draw(I)));p=tuple(HER);fl,fr=(.16,0,.16,0,18,0),(-.16,0,-.13,0,-22,0)
        a=deep(STAND,at=p,yaw=26.,pel=(-.02,.70,0),pr=(0,2,0),ch=(0,-4,0),hd=(-8,-22,0),fl=fl,fr=fr,pole=lampq((.06,-.18,-.33),(.10,1.,-.14),(None,.02),(-.50,.72)),open=.4,hl=(.14,-.24,.24),gl='open',wl=(.8,-.4,.5),lid=(-.05,-.05),pu=.55,brow=1.,frown=-.6,mouth='open',mo=.35,mw=.75,mc=-.6)
        ea=deep(a,hd=(20,-12,14),px=.95,py=.5,lid=(.12,.12),brow=.2,frown=.1,mouth='line',mc=-.4);gr=deep(ea,hd=(30,-10,12),frown=.8,lid=(.30,.30),mc=-.2,gl='fist',ch=(8,-2,4),el=(.6,.1,1.));st=deep(gr,hd=(8,-2,6),lid=(-.05,-.05),px=-.2,py=.5,frown=-.2,brow=.6,mc=-.1,mw=.6);up=deep(st,hd=(-10,-20,0),pu=.7,px=0,py=.3);th=deep(up,hd=(-12,-18,-8),lid=(.22,.22),frown=.3,brow=(.9,.0),px=.6,py=.6,mc=.4,ms=.6)
        sh=deep(th,pole=lampq((.06,-.20,-.33),(.10,1.,-.14),(None,.02),(-.50,.72)),hd=(-8,-14,4),lid=(.08,.08),px=0,py=.4,brow=.6,frown=-.1,mc=0,mw=.45)
        s.T=Track((0,a),(15,ea,5,'pop'),(23,gr,4,'pop'),(33,st,6),(42,up,7),(50,th,6,'pop'),(60,sh,6,'pop'));s.mix=Ch((0,0.),(22,1.,4,'pop'))
        s.shh=Ch((0,0.),(59,1.,7,'pop'))
        def pose(t):
            q=s.T(t);b=(.012*sin(t*.55) if t<34 else .004*sin(t*.12));q['pel']=(q['pel'][0],q['pel'][1]+b,0);tr=sin(t*2.9)*(1-sm(25,27,t));sq=dict(yaw=26-22+18*tr,arrow=26+14*sin(t*2.2)*(1-sm(25,27,t)),lid=Ch((0,0.),(26,.0,2),(30,.55,5),(62,.2,4))(t),neck=-.3+.25*tr,wing=.35+.35*sin(t*3.1)*(1-sm(25,27,t)),tail=.6*sin(t*2.6)*(1-sm(25,27,t)),jaw=(.5+.5*sin(t*2.9))*(1-sm(24,26,t)),bx=.2 if t<34 else .8,s=1.3,rod=.27);q['sqt']=.72;q['squall']=sq
            J=solve({**T0,**q,'pole':None});K=J['chest']+J['Rc']@V(-.03,-.01,-.245);b_=HER+V(.04,0,.225);q['pole']=dict(world=1,p=tuple(K),d=tuple(K-b_),g=(None,None if t>=59 else -.30),l=(-ln(K-b_)+.03,.02));q['open']=.0
            u=s.mix(t)
            if u>0:   # her left hand closes round his beak
                J=solve({**T0,**q});b0,u0=J['socket'];bk_,f_=beak(dict(sq,base=b0-u0*.10,up=u0,yaw=sq['yaw']));Rc=J['Rc'];W0=J['chest']+Rc@V(*q['hl'][:3]);d_=nz(V(0,1,0)*.8+f_*-.35);n_=nz(perp(-f_,d_));W1=bk_-d_*.075-n_*.018;p=lerpv(W0,W1,u)+Rc@V(.10,0,.06)*sin(pi*clamp(u));q['hl']=tuple(p);q['hwl']=True;L=Rc.T;q['wl']=tuple(lerpv(V(.8,-.4,.5),L@d_,clamp(u)))+tuple(lerpv(V(0,0,-1),L@n_,clamp(u)));q['gl']=tuple(lerp(a_,b_,clamp(u*1.2-.2)) for a_,b_ in zip(FING['open'],(1.0,1.15,1.15,.8)));s.pin=(t,W1)
            v=s.shh(t)
            if t>=59: h0=J['Rc'].T@(s.rel(t)-J['chest']);h1=V(*HUSH['hr']);q['hr']=tuple(lerpv(h0,h1,v)+V(.10,0,-.06)*sin(pi*clamp(v)));q['wr']=tuple(lerpv(V(.6,.2,.2),V(-.16,1.,.12),clamp(v)))+(-.1,.1,1.);q['gr']='shh' if v>.5 else 'fist';q['er']=(-.1,-.9,-.6)
            return q
        s.W=None
        def rel(t):
            if s.W is None: J=solve({**T0,**pose(58)});s.W=J['wrir']
            return s.W
        s.rel=rel;s.a=Actor(pose,lambda t:(0,0,0))
    def cam(s,t):
        u=ez(t,0,60);r_=(1-sm(24,28,t));return Cam((19.25-.35*u,1.62-.10*u,1.05),(17.02,.62+.10*u,.0),fov=39,roll=-7+5*u,shake=(5*r_*sin(t*2.9),5*r_*sin(t*3.7)))
    def __call__(s,c,t):
        cam=s.cam(t);s.bg(c,cam,5.);I=ink(c,cam,6.);I.rim=LM;I.L=nz(V(.6,.75,-.25));I.tint=('#3A1450',.16);q,J,_=s.a.at(t);b,u=J['socket'];bp,_f=beak(dict(q['squall'],base=b-u*.10,up=u))
        for k in range(3,28,6): waves(I,bp,cam.pos-bp,t-k,9,.62,.07,1)
        s.a.draw(I,t,lw=6.6,sh=(B.top(),WDD))
# ------------------------------------------------------------------ 14. sh
class S14:
    n=110;Z=[(0,15.8),(32,7.6),(47,3.3),(61,1.35),(74,SZ)]
    HD=[(0,V(23.0,5.3,-4.6)),(32,V(21.6,3.7,-3.0)),(47,V(19.4,2.05,-.9)),(61,V(18.9,.55,-.02)),(74,V(18.25,-.5+.84*SZ,.02))]
    def __init__(s):
        s.far=Bg(lambda I:(sky(I,md=(.02,.30,-1.)),town(I)));p=tuple(HER);s.K=None
        a=deep(HUSH,at=p,yaw=8.,pel=(-.02,.70,0),pr=(0,2,0),ch=(0,4,0),hd=(-26,-16,4),fl=(.16,0,.16,0,18,0),fr=(-.16,0,-.13,0,-22,0),hl=(.06,-.36,.26),gl='rest',wl=None,lid=(.05,.05),px=.75,py=.4,brow=.6,mw=.5)
        b=deep(a,pel=(0,.62,0),ch=(0,10,0),hd=(-24,-2,4),py=0,lid=(.12,.12));d=deep(b,pel=(.02,.48,0),pr=(0,14,0),ch=(0,20,0),hd=(-22,8,2),py=-.4,brow=.4,fl=(.16,0,.16,0,18,0));e=deep(d,pel=(.03,.40,0),ch=(0,30,0),hd=(-26,10,-8),hr=(.16,-.30,-.24),wr=None,gr='rest',lid=(.18,.18),mc=1.1,mw=1.1,frown=-.3)
        s.T=Track((0,a),(47,b,9,'pop'),(63,d,10,'soft'),(94,e,10,'pop'))
        def pose(t):
            q=s.T(t);
            if t<94: q['wr']=HUSH['wr'];q['gr']='shh'
            elif q.get('wr') is not None: q['wr']=None
            q['pel']=(q['pel'][0],q['pel'][1]+breath(t,.004,52),q['pel'][2]);feet_=(('fl',.16,-.16),('fr',-.16,.13));R=basis(8.);[q.update({f:(HER[0]+x*R[0,0],-.5,z_,0.,8+(18 if f=='fl' else -22),0),'fw'+f[1]:True}) for f,x,z_ in feet_]
            J=solve({**T0,**q,'pole':None});K=J['chest']+J['Rc']@V(-.03,-.01,-.245);b_=HER+V(-.06,0,.225);q['pole']=dict(world=1,p=tuple(K),d=tuple(K-b_),g=(None,None),l=(-ln(K-b_)+.03,.02))
            q['squall']=dict(yaw=8-6*sm(0,30,t),arrow=2+4*sin(t*.1)*sm(30,60,t),lid=Ch((0,.1),(34,0.,4),(60,.4,8),(100,.55,8))(t),neck=Ch((0,-.6),(34,-.2,8),(63,.4,8))(t),bx=.7,by=Ch((0,.6),(60,-.6,12))(t),s=1.15);return q
        s.a=Actor(pose,lambda t:(-.002,0,0))
        st=dict(yaw=212.,ear=(0,0));lo=eh(pel=(0,.42,0),pr=(0,16,0),ch=(0,24,0),hd=(0,22,0),hl=(.24,-.10,.42),hr=(.24,-.10,-.42),el=(-.2,.3,.9),er=(-.2,.3,-.9),gl='open',gr='open',fan=(1,1),aiml=(1,-.1,.4),aimr=(1,-.1,-.4),lid=(.2,.2),frown=.5,pu=.6,**st);w=deep(lo,hd=(0,20,14),lid=(.0,.0),frown=-.3,aiml=(1,.0,.1),aimr=(1,.0,-.1),pu=.8,mc=-.2)
        sh=deep(w,hd=(0,16,4),hr=(.180,-.085,.035),wr=(-.05,1.,.0,-1.,0,.1),gr='shh',er=(-.1,-.6,-.9),hl=(.10,-.24,.30),gl='rest',mw=.6,mc=0.);r_=deep(sh,pr=(0,6,0),ch=(0,8,0),hd=(0,4,0),lid=(.15,.15),aiml=(1,.3,.4),aimr=(1,.3,-.4),fan=(.3,.3),pel=(0,.45,0),frown=0.);en=deep(r_,hd=(0,-14,8),lid=(.05,.05),py=.5,mc=.8,pu=1.)
        s.E=Ch((0,lo),(8,w,8,'soft'),(19,sh,9,'pop'),(47,r_,14,'soft'),(80,en,8,'pop'));s.z=Ch(*[(f,z)+(() if k==0 else (6,'pop')) for k,(f,z) in enumerate(s.Z)])
    def hd(s,t):
        P=s.HD;o=P[0][1]
        for f,p in P[1:]:
            u=clamp((t-f)/7.);o=lerpv(o,p,EASE['soft'](u))+V(0,.35*sin(pi*u)*(1 if 0<u<1 else 0)*min(1.,ln(p-o)*.2),0)
        return o
    def at(s,t,q,z): J=solve(dict(q,at=(0,0,0)),B_=PE);return s.hd(t)-J['head']*z
    def cam(s,t): u=ez(t,30,80);v=ez(t,0,32);return Cam(lerpv((15.5,1.0,7.9),(17.75,.36,3.35),u),lerpv((19.35,2.55-.15*v,-1.2),(17.62,.10,0),u),fov=lerp(48,34,u),roll=lerp(-6,3,u))
    def __call__(s,c,t):
        cam=s.cam(t);s.far(c,cam,4.6);I=ink(c,cam,5.);k_=1-sm(30,76,t);I.rim=mixc(MOON,LM,k_);q=s.E(t);z=s.z(t);at=s.at(t,q,z);q['at']=tuple(at);dk=clamp((math.log(max(z,.5))-math.log(1.))/(math.log(9.)-math.log(1.)));n=4 if t<32 else 3 if t<47 else 2 if t<61 else 1 if t<74 else 0
        def e():
            I2=ink(c,cam,5.);I2.rim=I.rim;I2.sh*=.8;J=echo(I2,q,clamp(cam.px(at+V(0,z*.5,0))*z*.014,3.,6.),sz=z,shells=n,pulse=(t*.05)%1. if t<61 else 0.,dark=dk,shell_w=.72 if z>4 else 1.)
            for (f,z1),(f0,z0) in zip(s.Z[1:],s.Z[:-1]):   # what it was peels off and goes out
                a=t-f
                if 0<=a<9: u=a/10.;q0=dict(s.E(f));q0['at']=tuple(s.hd(f+.01)-solve(dict(q0,at=(0,0,0)),B_=PE)['head']*z0);w=cam.px(s.hd(f))*z0*.030;echo(I2,q0,4.,sz=z0,hollow=(w*(1-u)**.8+1.,w*1.6*out3(u)))
        big=z>2.2
        if big: e()
        tower(I,TW,0.,bell=2*sin(t*.2)*math.exp(-t/30.));B.draw(I)
        not big and shadow(I,lambda k:echo(k,q,5.,sz=z),WDD,[B.top()],p=(0,-.5,0))
        s.a.draw(I,t,lw=lwf(cam,HER+V(0,.8,0),1.05),sh=(B.top(),WDD))
        if not big: e()
# ------------------------------------------------------------------ 15. come in
def up_(v): return clamp(v)
class S15:
    n=86;L0=V(17.78,-.5+.222,.02)
    def __init__(s):
        s.bg=Bg(lambda I:(sky(I,md=(.10,.16,-1.),msize=1.1),town(I),tower(I,TW,.05,bell=0.),B.draw(I)));p=(16.92,-.5,0.);K0=deep(KNEEL,at=p,yaw=-6.,fl=(.22,0,.15,0,14,0),fr=(-.24,0,-.12,62,-10,0),ch=(-4,32,0),hd=(-14,6,0),lid=(.22,.22),mc=.5,px=.5,py=-.5)
        fz=deep(K0,ch=(-4,22,0),hd=(-14,-2,0),lid=(-.1,-.1),pu=.55,brow=1.,frown=-.5,mw=.6,mc=-.5,mouth='line');ok=deep(K0,hd=(-14,8,-10),lid=(.30,.30),mc=1.1,mw=1.1,frown=-.3);up=deep(K0,pel=(-.04,.36,0),ch=(-8,10,0),hd=(-20,-4,-6),lid=(.18,.18),mc=1.3,mw=1.2,frown=-.35,brow=.5,py=.3,px=.6);wk=deep(up,lid=(1.02,.18),hd=(-26,0,-12),smirk=.6)
        s.T=Track((0,K0),(15,fz,3,'snap'),(33,ok,8,'soft'),(64,up,10,'soft'),(77,wk,4,'pop'))
        s.o=Ch((0,.0),(5,.34,9,'lin'),(14,.36,2),(34,.80,8,'soft'),(54,.10,7,'soft'));s.lift=Ch((0,0.),(61,1.,12,'pop'))
        def pose(t):
            q=s.T(t);q['pel']=(q['pel'][0],q['pel'][1]+breath(t,.003,50)*(t<14 or t>34),0);v=clamp(s.lift(t),-.06,1.04);p0=s.L0-V(.20,-.012,0);d0=V(1,-.03,0);p1=V(17.23,.03,.05);d1=nz(V(.22,1.,-.05));w=clamp(v);d=nz(lerpv(d0,d1,v));q['pole']=dict(world=1,p=tuple(lerpv(p0,p1,v)),d=tuple(d),g=(lerp(-.24,-.03,w),lerp(-.48,-.21,w)),l=(-.80,.10),roll=5.7+39.*w);q['open']=s.o(t);q['wl']=q['wr']=None;q['squall']=dict(yaw=-6.,arrow=2,lid=Ch((0,.3),(15,0.,2),(33,.5,8),(66,.75,8))(t),neck=Ch((0,.4),(15,-.7,3,'snap'),(33,.5,8))(t),bx=.7,by=-.5,s=1.15);return q
        s.a=Actor(pose,lambda t:(-.002,0,0));st=dict(yaw=205.)
        a=eh(pel=(0,.44,0),hd=(0,2,8),lid=(.1,.1),mc=.4,hl=(.10,-.28,.20),hr=(.16,-.16,-.16),**st);big=eh(pel=(0,.48,0),ch=(0,-10,0),hd=(0,-6,0),fan=(1,1),eye=1.15,pu=.5,mo=.7,mouth='open',hl=(.0,.1,.36),hr=(.0,.1,-.36),gl='open',gr='open',**st);sh=eh(pel=(0,.42,0),ch=(0,8,0),hd=(0,6,4),hr=(.180,-.085,.035),wr=(-.05,1.,.0,-1.,0,.1),gr='shh',er=(-.1,-.6,-.9),hl=(.10,-.26,.24),lid=(.05,.05),mw=.6,**st);lk=eh(pel=(0,.40,0),ch=(0,16,0),hd=(0,14,0),hl=(.12,-.2,.24),hr=(.12,-.2,-.24),aiml=(1,0,.2),aimr=(1,0,-.2),mc=.8,**st)
        s.E=Ch((0,a),(14,big,4,'pop'),(24,sh,7,'pop'),(37,lk,6,'pop'));s.z=Ch((0,.36),(14,.66,5,'pop'),(25,.34,10,'pop'),(38,.25,14,'soft'),(50,.19,6))
        s.S=Steps3(lr([(-9,0,18.30,-.5,-.05),(-9,1,18.30,-.5,.05),(41,0,18.18,-.5,-.03,5,.05),(44,1,18.07,-.5,.03,5,.05),(47,0,17.97,-.44,-.02,5,.05),(50,1,17.88,-.36,.03,5,.05),(53,0,17.86,-.34,-.02,5,.05)]))
    def cam(s,t): u=ez(t,58,76);v=ez(t,0,55);return Cam(lerpv((18.25-.1*v,.02,2.15-.25*v),(18.35,.42,1.75),u),lerpv((17.70+.02*v,-.12,0),(17.28,.30,0),u),fov=lerp(37,36,u),roll=lerp(4,-4,u))
    def __call__(s,c,t):
        cam=s.cam(t);s.bg(c,cam,5.);I=ink(c,cam,6.);q=s.E(t);z=s.z(t);x=follow(s.S,t,1);inn=t>=52;q['at']=(x,-.5+max(0,.14*sm(17.99,17.87,-x+35.86) if 0 else .16*clamp((18.02-x)/.15)),0)
        q,D=efeet(q,s.S,t,z)
        qa,J,_=s.a.at(t);c0,d=J['pole'];base=c0+d*.13
        shadow(I,lambda k:s.a.draw(k,t,lw=5.),WDD,[B.top()],p=(0,-.5,0))
        E=lambda:echo(ink(c,cam,5.),q,clamp(cam.px(q['at'])*z*.016,2.6,6),sz=z)
        if not inn: shadow(I,lambda k:echo(k,q,5.,sz=z),WDD,[B.top()],p=(0,-.5,0))
        if t<49 or t<52: 
            s.a.draw(I,t,lw=7.);E()
        else:
            v=s.lift(t);qq=eh(yaw=205.+82*clamp(v),pel=(0,.34,0),ch=(0,10,0),hl=(.12,-.16,.2),hr=(.12,-.16,-.2),ear=(.80*(1-.75*up_(v)),.80*(1-.75*up_(v))),lid=(.1,.1),mc=.8,aiml=(1,.3,.3),aimr=(1,.3+.5*sin(t*.3)*(t>70),-.3))
            up=clamp(v);bb=lerpv(base+V(.105,-.062,0),base+d*.035,up);qq['at']=tuple(bb);s.inside=qq
            q2=dict(qa);q2['pole']=dict(qa['pole'],**{'in':lambda *a:echo(ink(c,cam,5.),qq,3.4,sz=.135+.030*clamp(v))});tove(I,q2,J,s.a.at(t)[2],7.)
        for k in range(2): waves(I,base+d*.10,(.2,.2,1.),t-9-k*3,9,.55,.05,1)
        if 14<=t<30: waves(I,V(q['at'])+V(-.05,z*.7,.05),cam.pos-V(q['at']),t-16,11,1.1,.09,2)
        if t<52: elint(t,q,D,z)
# ------------------------------------------------------------------ 16. good night
class S16:
    n=134
    def __init__(s):
        s.bg=Bg(lambda I:(attic(I)))
        sl=deep(STAND,at=(BX+.02,.55,BZ+.06),yaw=0.,pel=(0,.10,0),pr=(0,-88,0),ch=(0,-70,0),hd=(-46,-40,-14),fl=(.74,.02,.05,-78,0,0),fr=(.50,.0,-.10,-20,0,0),kl=(.2,1,.1),kr=(.2,1,-.2),hl=(.13,-.22,.04),hr=(.15,-.20,-.10),el=(-.1,-.6,.9),er=(-.1,-.5,-.9),gl='flat',gr='flat',wl=(.1,-.8,-.5,-1,0,0),wr=(.1,-.9,.4,-1,0,0),lid=(1.05,1.05),frown=-.2,mc=.3,mw=.7,pack=False,squall=None);sh=deep(sl,hr=(.215,-.005,-.045),wr=(-.10,1.,.10,-.1,.1,1.),er=(.1,-.9,-.6),hd=(-40,-34,-8),mw=.45,mc=0.,brow=.4);bk=deep(sl,mc=1.2,mw=1.2)
        s.T=Track((0,sl),(86,sh,8,'pop'),(120,bk,11,'soft'),lead=.5)
        def pose(t): q=s.T(t);q['ch']=(q['ch'][0],q['ch'][1]+1.8*sin(2*pi*t/58.),q['ch'][2]);q['gr']='shh' if 89<=t<122 else 'flat';return q
        s.a=Actor(pose);h=lambda **k:eh(yaw=-66.,at=tuple(JAR+V(0,.04,0)),**k)
        ze=h(pel=(0,.30,0),ch=(0,14,0),hd=(0,16,8),ear=(.75,.8),lid=(1.,1.),hl=(.14,-.18,.12),hr=(.14,-.18,-.12),mc=.5);wk=h(pel=(0,.42,0),hd=(-30,-6,0),ear=(.1,.1),aiml=(.6,.4,1.),aimr=(.9,.4,.8),fan=(.6,.8),px=.8,hl=(.12,-.2,.2),hr=(.12,-.2,-.2))
        co=h(pel=(0,.46,0),ch=(0,-14,0),hd=(20,-10,0),ear=(.25,.0),aiml=(1,.3,.5),aimr=(.7,.7,.4),hl=(-.02,.36,.10),wl=(-.2,1.,-.4),el=(-.1,.2,1.),hr=(-.16,-.06,-.26),wr=(-1,.3,-.2),er=(-.4,-.2,-.9),gl='open',gr='open',mo=.75,mouth='open',lid=(.35,.35),frown=-.2);cq=deep(co,mo=0.,mc=1.3,hd=(26,-4,0),lid=(.3,.3),px=.7);sq=h(pel=(0,.32,0),ch=(0,10,0),hd=(6,10,0),ear=(.8,.8),lid=(.0,.0),pu=.7,hr=(.185,-.085,-.010),wr=(-.05,1.,.0,-1.,0,.1),gr='shh',er=(-.1,-.6,-.9),hl=(.12,-.2,.2),mw=.5)
        s.E=Ch((0,ze),(28,wk,4,'snap'),(38,co,4,'pop'),(48,cq,6,'pop'),(66,co,4,'pop'),(74,cq,5,'pop'),(91,sq,4,'snap'),(112,ze,14,'soft'));s.z=Ch((0,.25),(30,.275,4),(37,.335,4,'big'),(54,.30,8),(65,.35,4,'big'),(92,.235,5,'snap'))
        s.y=Ch((0,196.),(18,214.,8,'soft'),(23,200.,4,'pop'),(52,232.,7,'pop'),(60,226.,3),(80,222.,4,'pop'),(91,251.,5,'snap'),(119,243.,9))
    def cam(s,t): u=ez(t,0,138);return Cam((.16-.06*u,1.44-.02*u,3.42-.32*u),(.06-.02*u,1.13+.03*u,0),fov=40,roll=lerp(-3,0,u))
    def blink(s,t):
        q=lambda i:1. if (t+i*17)%61<3 else 0.
        return lambda i:max(q(i),sm(94+3*[3,1,5,0,4,2][i],98+3*[3,1,5,0,4,2][i],t))
    def sq(s,t):
        sq1=22<=t<30;sq2=58<=t<65;return dict(base=tuple(PERCH+V(0,.20,0)),yaw=s.y(t)+(6*sin(t*2.6) if sq1 or sq2 else 0),arrow=s.y(t)-14+5*sin(t*.2)*(t<90),lid=Ch((0,.95),(17,.5,4),(23,.2,3),(33,.0,3),(52,.35,4),(80,.0,4),(91,0.,2),(116,.9,14))(t),neck=Ch((0,.7),(18,-.8,5,'pop'),(30,.1,6,'pop'),(52,.8,5,'pop'),(58,-.5,3,'pop'),(66,.6,5),(80,-1.,6,'pop'),(91,.0,3,'snap'),(118,.7,14))(t),jaw=1. if sq1 or sq2 else Ch((0,0),(82,.7,5),(90,0,1))(t),wing=Ch((0,0.),(20,.5,4),(31,0,5),(58,.7,3,'pop'),(66,.1,5),(80,1.,6,'pop'),(91,0.,2))(t),tail=Ch((0,-.3),(20,.6,5),(31,0,5),(80,1.2,6,'pop'),(91,0.,2))(t),bx=Ch((0,.3),(33,.9,3),(52,.9,4),(91,.4,3))(t),by=Ch((0,0),(33,-.5,3),(91,0,3))(t),rod=.24,s=1.55,hop=Ch((0,0.),(80,.05,5,'pop'),(91,0.,3))(t))
    def __call__(s,c,t):
        cam=s.cam(t);s.bg(c,cam,5.);I=Ink(c,cam,L=LW,lw=5.);bl=s.blink(t);shelves(I,bl);wallthings(I);bench(I)
        IT=Ink(c,cam,L=nz(V(.25,.55,-.8)),lw=5.);s.a.draw(IT,t,lw=4.4);s.blanket(IT,t);table(I)
        # the stand, the jar
        solidbox(I,PERCH,basis(10),(-.13,.13),(0,.07),(-.13,.13),BE,BED,5.,L=LW);I.solid([limb(PERCH+V(0,.06,0),PERCH+V(0,.24,0),.026,.024,BR,BRD,n=8)],5.)
        squall(Ink(c,cam,L=nz(V(-.3,.6,-.8)),lw=5.),s.sq(t),5.5)
        glass(I,JAR,JR,JH,5.5,True);IE=Ink(c,cam,L=nz(V(-.2,.6,-.6)),lw=4.);IE.sh*=.8;q=s.E(t);echo(IE,q,3.8,sz=s.z(t));glass(I,JAR,JR,JH,5.5,False)
        b0=beak(s.sq(t))[0]+V(0,0,.05)
        for k in(23,59): waves(I,b0,V(.1,.05,1),t-k,12,.55,.055,2)
        for k in(38,66): waves(I,JAR+V(0,.33,.30),V(.05,.05,1),t-k,12,.55,.055,2)
    def blanket(s,I,t):
        J=s.a.at(t)[1];ch=J['chest'];c0=ch+V(.10,.02,0);U=V(0,1,0);z0,z1=BZ+.06,BZ+.415;br=ch[1]
        bp=[(c0[0],br+.085),(J['pel'][0],J['pel'][1]+.12)]+[(J['knee'+k_][0],J['knee'+k_][1]+.075) for k_ in 'lr']+[(p[0]+(.05 if a_>.1 else .08),p[1]+.09) for k_ in 'lr' for a_ in(.27,.0) for p in [J['foot'+k_][0]+J['foot'+k_][1]@V(a_,.05,0)]];xe=max(p[0] for p in bp)+.05;H_=hull(np.array(bp+[(c0[0],.56),(xe,.56)]));up=sorted([tuple(p) for p in H_ if p[1]>.60],key=lambda p:p[0]);xs=np.linspace(c0[0],xe,6);ys=np.interp(xs,[p[0] for p in up],[p[1] for p in up]);T=[V(x_,y_,z0) for x_,y_ in zip(xs,ys)];T[-1]=V(xe,.565,z0);E=[V(T[-1][0]+.02,.555,z1),V(T[3][0]*.4+T[4][0]*.6,.60,z1),V(T[1][0]*.5+T[2][0]*.5,.62,z1-.02),V(c0[0]-.03,.60,z1-.04)]
        I.solid([Part(np.array(T+E),'#E8562A','#8F2A22',.40,flat=True,amt=.9)],5.);F=[E[0],E[1]+V(0,-.02,0),E[2]+V(0,-.03,0),E[3]+V(0,-.02,.0),V(E[3][0]+.02,.30,z1+.03),V(E[2][0],.24,z1+.05),V(E[1][0]-.05,.33,z1+.04),V(E[0][0]-.03,.27,z1+.05)];I.solid([Part(np.array(F),'#E8562A','#8F2A22',.40,flat=True,amt=.6)],5.)
        m=lambda a,b,u:V(a)*(1-u)+V(b)*u
        for u0,u1,h in((.18,.30,BO),(.62,.70,BO)): I.flat([m(T[0],T[1],u0*1.0+.4)+V(0,.0,.01) if 0 else m(F[3],F[4],u0),m(F[2],F[5],u0),m(F[1],F[6],u0),m(F[0],F[7],u0),m(F[0],F[7],u1),m(F[1],F[6],u1),m(F[2],F[5],u1),m(F[3],F[4],u1)],h)
        I.line3([T[3],m(T[3],E[1],.7)],3.4,t=(.8,.1));I.line3([T[1],m(T[1],E[2],.6)],2.8,t=(.6,.1))
SH=dict(s1=S1,s2=S2,s3=S3,s4=S4,s5=S5,s6=S6,s7=S7,s8=S8,s9=S9,s10=S10,s11=S11,s12=S12,s13=S13,s14=S14,s15=S15,s16=S16)
