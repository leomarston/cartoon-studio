"""Episode 1, why it is a friend. The man strokes it by mistake, and leaves. It lies there and pushes its nose into the place where the hand was. Then there is another hand, the size of a lentil.
stroke, wag; and shake: who says good evening to a glove; and pull: where the chip comes from."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from light import *;import escape as ES
PA=(58,69,106,118,130)                                        # when the small hand comes down
def stroke(t):
    if t>=98: from curl import curl;return curl(t-98)              # B: it comes round, one shape
    cam=cuts(t,[(0,(1040,706,1.46),(1050,706,1.54)),(48,(1226,858,3.1),(1220,856,3.3)),(84,(1050,690,1.62),(1056,688,1.74))]);w=LW*min(1.,2.1/cam[2])*1.08;fr,c=nbegin(cam,1.)
    nz=max(math.exp(-((t-8)/3.6)**2),math.exp(-((t-22)/4.2)**2));sad=KF(t,[(28,0.),(38,1.,'io'),(84,1.),(86,0.)]);pt=sum(math.exp(-(t-T)*.45)*cos((t-T)*.9) for T in PA if t>=T);hap=KF(t,[(98,0.),(110,1.,'io'),(300,1.)]);pur=(1.5 if t%4<2 else -1.5)*hap
    k=dict(lamp=1.,hy=-66-44*nz+4*sad+3*pt,hr=-.02-.10*nz+.03*sad,hx=78+10*nz,look=KF(t,[(0,(-.10,-.98)),(24,(-.10,-.98)),(32,(.25,.75),'io'),(84,(.25,.75)),(87,(.95,.70),'io'),(300,(.95,.70))]),lid=(.14+.30*sad,)*2,lida=(-.10-.25*sad,.10+.25*sad),pup=1.25,bag=.32+.03*sin(t*.12))
    if 84<=t: o=KF(t,[(84,.44),(88,.0,'out'),(98,.0),(110,.46,'io'),(300,.46)]);k.update(lid=(o,o),lida=(0,0) if t<98 else (.10*hap,-.10*hap),low=.24*hap,pup=KF(t,[(84,1.2),(88,.62,'out'),(97,.62),(108,1.35,'io')]),bagsway=.05*sin(t*1.1)*hap,bag=.32+.16*hap+.05*sin(t*.5)*hap)
    if t in(16,17,62,63): k['lid']=(1.,1.)
    X=KF(t,[(0,1452.),(12,1452.),(32,1322.,'lin'),(38,1322.),(47,1296.,'io'),(300,1296.)]);wk=12<=t<32 or 38<=t<47;a=t*.9;up_=KF(t,[(49,0.),(55,1.,'io'),(300,1.)]);d_=max([0]+[1-abs(t-T)/3.2 for T in PA if abs(t-T)<3.2]);hit=max([0]+[math.exp(-((t-T)/2.4)**2) for T in PA])
    q=dict(eye=(bl(t,20,44),)*2,look=(-.8,-.7) if t<84 else (-.8,-.85),tuft=(.12+.4*hit,.45+.3*hit,1.1),hN=(-24,-22),hF=(28,-22))
    if wk: q.update(fN=(-13+11*sin(a),-7*max(0,cos(a))),fF=(17-11*sin(a),-7*max(0,-cos(a))),up=2*abs(sin(a)))
    if 32<=t<38: q.update(lean=-.06,tuft=(-.1,.2,1.2))
    if t>=49: q.update(hF=(28+30*up_-2*hit,-22-(64-40*hit)*up_+0),lean=.12*up_,sy=1+.05*up_*(1-hit),eye=(.08,.08) if t>=112 and t%40>2 else (bl(t,76),)*2)
    with nlayer(c):
        things(c,False);c.save();c.translate(pur,0);parked(c,t,**k);c.restore()
        # he would rather not look
        b=dict(hN=(-98,-36,'rest',.2),hF=(122,-34,'rest',-.1),eN=.8,eF=-.8,earF=(.05,.2,1.05),mouth='o' if t<102 else 'smile',m=.45,eye=(1.12,1.12) if t<30 else (bl(t,92),)*2,look=(-.9,.1))
        if t<48: v=KF(t,[(6,0.),(13,1.,'out'),(30,1.),(40,.4,'io')]);b.update(hN=(-98-44*v,-36-60*v,'open',.2-.2*v),eN=.4,lean=-.06*v,mouth='grit' if t<34 else 'flat')      # not there!
        if t>=84: b.update(lean=-.05*KF(t,[(84,0.),(90,1.,'io')]))
        X2=1552.;shadow(c,X2+10,G+2,120*1.12,14,'#4A4460',.5);hero(c,X2,G,1.12,w,1,(EA+.02*sin(t*.2),EB,EL),**b)
        shadow(c,X+4,G+8,50,8,'#4A4460',.5);mote(c,X+pur*.8,G+8,1.2,w*.92,-1,seed=2,**q)
        for T in PA:                                             # so light that only the dust notices
            for i in range(3): u=(t-T-i)/12.;0<u<1 and puff(c,X-50-12*i,G-60-26*u,6+2*i,u,i,2.6,col='#F6F2FA',sh='#CFC6DA')
    return nend(fr,cam,t,1.,40)
def wag(t):
    """what a cable is for"""
    from curl import curl;return curl(44+t)
    th=t*.62;wa=sin(th);cam=KF(t,[(0,(130,700,1.30)),(40,(120,700,1.35))]);w=LW;fr,c=nbegin(cam,1.);hit=math.exp(-((abs(wa)-1)/.10)**2)
    with nlayer(c):
        things(c,False);shadow(c,610,962,300,20,'#4A4460',.5);x0=-96.;tp=(x0+190*wa,G-150+126*abs(wa)**2.2)
        LO=lambda q:((q[0]-560)/1.62,(q[1]-960)/1.62);tail=[LO(q) for q in[(330,360),(170,640),(90,900),(20,952),(-50+10*wa,950),(x0+60+30*wa,926),(x0+96*wa,G-96+40*abs(wa)),tp]];vrm(c,560,960,1.62,t,sh=False,w=4.4,**{**PARK,'lamp':1.,'lid':(.46,.46),'lida':(.10,-.10),'low':.24,'pup':1.35,'look':(.95,.7),'bag':.48+.05*sin(t*.5),'bagsway':.08*sin(t*.62),'pole':.06*sin(t*.62),'plug':True,'tail':tail});shadow(c,x0+100*wa,G+4,70,8,'#4A4460',.35)
        Q=[(560,300),(250,560),(120,850),(40,952),(-30+10*wa,956),(x0+50+30*wa,930),(x0+96*wa,G-96+40*abs(wa)),tp];
        n=int(th/pi-.5) if th>pi/2 else -1
        for m in(n,n-1):
            if m<0: continue
            T=(m+.5)*pi/.62;u=(t-T)/14.;sx=x0+190*(1 if m%2==0 else -1)
            if 0<=u<1: [puff(c,sx+26*(i-1),G+2-10*i,40+8*i,u,i,4.,col='#F1ECF4',sh='#CFC6DA') for i in range(3)]
    return nend(fr,cam,t,1.,26)
def shake(t):
    """good evening"""
    cam=KF(t,[(0,(2110,640,1.12)),(56,(2090,640,1.17))]);fr,c=nbegin(cam,1.);w=4.8;y0=478.;s_=0.
    if 13<=t<38: s_=34*sin((t-13)/25.*6*pi)*sin(pi*(t-13)/25.)**.5
    wob=.10*math.exp(-(t-38)*.13)*sin((t-38)*.9) if t>=38 else 0;H=KF(t,[(0,(2330.,-420.)),(9,(2180.,y0-30),'out'),(12,(2172.,y0),'io'),(38,(2172.,y0)),(43,(2168.,y0-86),'io'),(48,(2150.,y0-100)),(56,(1840.,y0+40),'in')]);H=(H[0],H[1]+s_)
    with nlayer(c):
        ES.GLOVE[0]=False;things10(c,400,1.);ES.GLOVE[0]=True;c.save();c.translate(2170,ES.GR);c.scale(1-.10*s_/40.,1-s_/470.);c.rotate(math.degrees(wob));glove(c,0,0,.85,.05);c.restore()
    f=door(nend(fr,cam,t,1.,40,near=False),cam);pn=KF(t,[(0,.0),(8,.0),(12,.55,'io'),(38,.55),(42,.0,'io')]);tl=.10*sin((t-41)*1.1) if 41<=t<50 else 0.
    f=over(f,cam,lambda c:HU.handdown(c,H[0],H[1],1.45,pn,1.,w=w,tilt=tl)).arr()
    fr=Frame('#000000');fr.world(cam);snownear(fr.c,cam,1.);fr.end();g=fr.arr();m=(g.max(2)>12).astype(np.uint8)*255;g=lit_(g,[scr(cam,door_poly())]);m3=cv2.merge([m]*3);return cv2.add(cv2.bitwise_and(g,m3),cv2.bitwise_and(f,255-m3))
SHOTS=[('stroke',142),('wag',40),('shake',56)]
