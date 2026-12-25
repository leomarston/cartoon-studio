"""After the second reader: the body does it, not the picture. python3 acts3.py name:from-to ..."""
from acts2 import *
import acts as _A
import escape as ES,light as LI_,fishing as FI
from escape import behindteeth,tongueduck,ty,nlayerw
from light import hoodshade,hero as whero,EA,EB,EL
LG=962.
# ---------------------------------------------------------------- over the tongue, on tiptoe
def f8_walk(t):
    """t 0..55. One foot. Wait. The other foot. Wait. And somebody has been here before: a duck"""
    fr=Frame('#000000');c=fr.c;s=1.28
    J=[(0,1010.),(24,930.),(40,842.)];X=step(t,J);hit=max(a for a,_ in J if t>=a);z=t-hit;dent=step(z,[(0,40.),(2,54.),(4,34.),(6,38.)]) if hit else 30.;twitch=(0 if not 28<=t<32 else (9 if t<30 else -5))
    c.save();c.translate(960,540);c.scale(1.12,1.12);c.translate(-900,-570);behindteeth(c,0,twitch,1.06 if not 28<=t<34 else .97,(X+10,-dent));tongueduck(c)
    d=1.-.65*min(1.,t/16.);b=dict(sx=.60,btn=0,hide='c',thread=0.,mouth='flat',look=(.85,-.1),eye=(1.12,1.12),earN=(-.35,.3,1.),earF=(.25,.3,1.),hN=(-88,-50,'open',.2),hF=(112,-58,'open',-.1),eN=.8,eF=-.8)
    if t<6: S=step(t,[(0,(.70,1.2)),(2,(.80,1.1)),(4,(1.05,.96))]);b.update(sy=S[0],sx=.60*S[1],earN=(.6,.8,1.),earF=(.9,.7,1.))
    elif t<14: b.update(look=(.9,-.2) if t<10 else (-.9,-.1),turn=None if t<10 else .3)
    up_=lambda k:dict(fF=(40+66*k,-46*k,-.62*k),hN=(-138,-138,'open',-.3),hF=(140,-176,'open',.1),eN=.3,eF=-.3,sy=1.+.08*k,lean=-.10,earN=(-.9,.0,1.05),earF=(-.45,.0,1.05),look=(.8,.6),mouth='grit')
    if 14<=t<24: b.update(up_(.55 if t<16 else 1.1 if t<18 else 1.));t>=20 and b.update(lean=.10)
    if 24<=t<30: S=step(z,[(0,(.78,1.14)),(2,(.88,1.06)),(4,(.96,1.02))]);b.update(sy=S[0],sx=.60*S[1],hN=(-120,-90,'open',-.1),hF=(136,-96,'open',.1),mouth='grit',eye=(.05,.05) if z<2 else (1.12,1.12),look=(.4,.8),earN=(.2,.7,1.),earF=(.6,.6,1.))
    if 28<=t<34: b.update(sy=1.08,sx=.56,hN=(-120,-120,'open',-.2),hF=(136,-126,'open',.2),mouth='flat',eye=(1.3,1.3),pup=.6,look=(.45,-1.),earN=(-.1,.0,1.2),earF=(.1,.0,1.2))
    if 34<=t<40: b.update(up_(.6 if t<36 else 1.));b['lean']=.10
    if 40<=t<46: S=step(z,[(0,(.78,1.14)),(2,(.90,1.05)),(4,(1.,1.))]);b.update(sy=S[0],sx=.60*S[1],hN=(-110,-80,'open',.1),hF=(130,-84,'open',-.1),look=(.8,.4),earN=(.2,.7,1.) if z<4 else (-.35,.3,1.),earF=(.6,.6,1.) if z<4 else (.25,.3,1.),mouth='grit' if z<4 else 'flat')
    if t>=46: b.update(look=(.95,.45),lean=.14,mouth='flat' if t<50 else 'smile',eye=(1.2,1.2) if t<50 else (1.,1.),earN=(-.6,.1,1.08),earF=(-.1,.1,1.08),hF=(112,-58,'open',-.1) if t<50 else (120,-150,'open',-.2),eF=-.8 if t<50 else .5)
    with nlayerw(c):
        y=ty(X)+30+dent*.55;shadow0(c,X-20,y+2,110,14,'#12060C',.5);c.saveLayer(None,skia.Paint(ColorFilter=FI._LT_('#%02X%02X%02X'%(int(255-150*d),int(255-150*d),int(255-120*d)),'#04060E')));fluff(c,X,y,s,5.6,-1,seed=1,**b);c.restore()
        if t in(24,25,26,27,40,41,42,43): [Pen(c,5.).shape([(X+q*70-7,y-6),(X+q*(84+8*z),y-34-6*z),(X+q*(96+8*z)-6,y-10-4*z)],'#CFE3EC') for q in(-1,1)]
    c.restore();vigh_(c,.75);return fr.arr()
vigh_=HL.vigh
# ---------------------------------------------------------------- the rescue
def l1_rescue(v):
    """v 0..42. One eye. Both eyes. And then he doesn't think, his arm does"""
    X,s=1420.,1.12;mx0=X-196.
    cam=(mx0+16,888,4.3) if v<12 else (1392,818,2.42);w=LW*min(1.12,1.95/cam[2])*1.05*(1.25 if cam[2]>3 else 1.);fr,c=nbegin(cam,1.);tr=1.5*(1 if v%4<2 else -1)
    with nlayer(c):
        LI_.things(c)
        q=dict(tuft=(.8,.8,1.05),eye=(.08,.08),hN=(-34,-14),hF=(36,-14),look=(.2,-.6));r=1.62;mx=mx0;my=LG+8;ms=1.2;fl=1;late=False;ea=(EA-.10,EB,EL)
        if v<12: q.update(eye=(.08,.08) if v<2 else (1.1,.08) if v<6 else (1.25,1.25),tuft=(.8,.8,1.05) if v<6 else (.2,.3,1.15));r=1.62 if v<10 else 1.3
        elif v<26: r=step(v,[(12,.9),(14,-.16),(16,.05),(18,0.)]);q.update(look=(-.7,-.8),tuft=(-.1,.1,1.25),eye=(1.25,1.25),hN=(-32,-34),hF=(34,-34))
        b=dict(mouth='grit',eye=(1.15,1.15),pup=.6,look=(-.7,-.9),earF=(-.3,.2,1.05),hN=(-98,-36,'rest',.2),hF=(122,-34,'rest',-.1),eN=.8,eF=-.8);fw=1
        if v<18: b.update(mouth='flat' if v<14 else 'grit',look=(-.75,-.9))
        elif v<22: b.update(look=(-.95,.75),mouth='o',m=.5,eye=(1.25,1.25),turn=.2)                     # it
        elif v<24: b.update(look=(-.95,.7),turn=-.4,lean=-.16,sy=.92,hN=(-150,-70,'open',.3),eN=.2,mouth='grit')
        elif v<26: b.update(look=(-.95,.6),turn=-.6,lean=-.28,sy=.90,sx=1.06,hN=(-172,-44,'fist',.1),eN=.1,mouth='grit')
        elif v<28:                                               # one stripe of Button, over his back
            late=True;b.update(look=(-.4,-.6),turn=0.,lean=.10,sy=1.14,sx=.90,mouth='grit',eye=(.05,.05),hN=(-40,-250,'fist',-.4),eN=-.5);mx,my=X+6,LG-262;q.update(sy=1.,sx=1.,eye=(1.3,1.3),look=(0,0),hN=(-40,-60),hF=(44,-62))
        else:
            fw=-1;k=v-28;S=step(k,[(0,(.80,1.16)),(2,(.94,1.05)),(4,(1.04,.98)),(6,(1.,1.))]);b=dict(mouth='grit',eye=(1.2,1.2),pup=.55,look=(.75,-.95),sy=S[0],sx=S[1],lean=step(k,[(0,.26),(2,.10),(4,.16)]),earF=(.5,.4,1.) if k<4 else (-.2,.1,1.08),hF=(168,-120,'open',.3) if k<4 else (150,-100,'open',.25),eF=.4,hN=(-128,-52,'open',.3),eN=.5,rot=.012*(1 if v%4<2 else -1)*(k>=6))
            mx=X+step(k,[(0,150.),(2,128.),(4,118.)]);r=step(k,[(0,-.5),(2,.18),(4,0.)]);fl=-1;q.update(look=(.3,.3) if k<6 else (.7,-.9),eye=(.08,.08) if k<2 else (1.25,1.25),tuft=(1.1,.9,1.) if k<4 else (-.1,.2,1.2),hN=(-30,-34),hF=(20,-40),sy=S[0],sx=S[1],lean=0. if k<8 else .14);ea=(EA-.10,EB,EL)
        def small_():
            shadow0(c,mx+6,LG+8,50,8,'#4A4460',.5 if my>LG-40 else .2)
            f=lambda:(c.save(),c.translate(mx,my-30),c.rotate(math.degrees(r)),mote(c,0,30,ms,w,fl,seed=2,**q),c.restore())
            smr(c,mx,my-30,0,-12,.55,f) if late else f()
        def big_(): shadow0(c,X+20*fw,LG+2,120*s,14,'#4A4460',.5);whero_(c,X,LG,s,w,fw,ea,**b)
        if fw<0 or v<24: (small_(),big_()) if fw<0 else (big_(),small_())
        else: big_();small_()
        if 28<=v<34: [puff(c,X+q_*(130+10*(v-28)),LG-6,26,(v-28)/6.,i,col='#E4DEEA',sh=SNC) for i,q_ in enumerate((-1,1.3))]
        if v in(26,27): speed(c,mx0+30,LG-60,X-60,LG-290,4,8,'#F0ECF4',.7,sp=26)
    S=hoodshade(1420. if v>=12 else 1400.,880,.56);c.drawPath(S,fillp('#0B0A1C',.50));return nend(fr,cam,v,1.,50)
def whero_(c,x,y,s,w,flip,ea,**k):
    f=lambda:wrong_(c,x,y,s,w,ea,**k)
    if flip>0: f()
    else: c.save();c.translate(x,0);c.scale(-1,1);c.translate(-x,0);f();c.restore()
def wrong_(c,x,y,s,w,be,**k): at=fluff(c,x,y,s,w,1,seed=1,**{**THIN,'hide':'ce','sx':.98,**k});bellyear(c,x,y-k.get('up',0.)*s,s,at,*be,w=w);return at
# ---------------------------------------------------------------- home
def d7_home(t):
    """t 0..34. Three hops, each smaller than the last, and then he has arrived, all of him"""
    import dawn as DA;from morning import den,ALL
    cam=(1030,652,1.30);w=DA.lwz(cam)*1.04;th=tuple(k for k in ALL if k not in('thimble','marble'));fr,c,PL=den(0,cam,things=th,cap_=True);DA.asleft(c,w);bedback(c);bedfront(c,up=.0);s=1.15;F=DA.FYM
    r=jump(t,[(0,1760.,1370.,130,4,0),(8,1370.,1070.,86,4,2),(16,1070.,850.,40,4,2)],1760.);X=r['x'];e=ears(r,-1,((-.40,.3,1.),(.16,.35,1.)))
    b=dict(btn=0,hide='c',mouth='smile',look=(.8,0.),eye=(1.05,1.05),hN=(-98,-36,'rest',.2),hF=(118,-40,'rest',-.1),eN=.8,eF=-.8,sx=1.*r['sx'],sy=r['sy'],up=r['up'],earF=e['earF']);ea=(EA+(.45 if r['phase']=='land' and r['u']<4 else -.35 if r['phase']=='air' else 0.),EB,EL)
    if r['phase']=='air': b.update(hN=(-120,-150,'open',-.2),hF=(150,-150,'open',.2),eN=-.5,eF=.5,fN=(-60,14,-.4),fF=(70,2,.3),mouth='laugh',m=.8)
    if t>=22:                                                    # home. Flat
        z=t-22;S=step(z,[(0,(.46,1.40)),(2,(.52,1.34)),(8,(.92,1.04)),(10,(1.05,.97))]);b.update(sy=S[0],sx=S[1],up=0.,eye=(.05,.05) if z<8 else (1.,1.),mouth='smile',look=(.5,-.3) if z<8 else (.4,-.7),hN=(-150,-14,'open',.5) if z<8 else (-98,-36,'rest',.2),hF=(170,-14,'open',-.5) if z<8 else (118,-40,'rest',-.1),earF=(1.5,.1,1.) if z<8 else (.1,.3,1.05),lean=0.);ea=(EA+.35 if z<8 else EA,EB,EL)
    DA.hero_(c,X,F,s,w,-1,0,ea=ea,**{**b,'thread':0.})
    if 22<=t<30: [puff(c,X+q*(130+9*(t-22)),F-12,28,(t-22)/8.,i,col='#D8A070',sh='#B57E54') for i,q in enumerate((-1,1))]
    # the little one on foot. It has been a long night: step, and stand, and step
    T=[(0,1800.),(4,1752.),(10,1690.),(16,1628.),(22,1560.),(28,1484.),(34,1403.)];mx=step(t,T);z=t-max(a for a,_ in T if t>=a);side=1 if [a for a,_ in T if t>=a][-1]%12<6 else -1
    q=dict(eye=(1.,1.) if t<26 else (.45,.45),look=(-.5,.1),tuft=(.25,.7,1.),hN=(-26,-20),hF=(28,-20),rot=.10*side*(1.3 if z<2 else 1.),lean=.05*side,fN=(-13,-12 if z<2 and side>0 else 0),fF=(17,-12 if z<2 and side<0 else 0),sy=.95 if z<2 else 1.02)
    if t>=26: q.update(hF=(16,-46),sy=1.08)                      # a yawn without a mouth
    shadow0(c,mx+4,F+1,46,7,'#1A1017',.5);mote(c,mx,F,1.24,w*.98,-1,seed=2,**q);return A_den(fr,cam)
def A_den(fr,cam):
    from morning import denend;return denend(fr,cam,0,18)
# ---------------------------------------------------------------- the belly
def i7_touch(t):
    """t 0..26. His own face this time. Nearer. Nearer. Tock"""
    cam=(1412,-404,3.35);fr,c=begin(cam,0,king_=False);w=LWZ(cam);from inside import MX
    L=[(0,dict()),(5,dict(lean=-.10,sy=1.05,sx=.96,look=(.95,.15),x=-14.)),(8,dict(lean=.42,bend=.24,sy=.98,sx=.98,x=52.,look=(.95,.45),earN=(-1.25,.0,1.05),earF=(-.7,.0,1.05),hN=(-140,-60,'open',.2),hF=(70,-14,'flat',.2),eF=-.5)),
       (12,dict(lean=.40,bend=.24,sy=.97,sx=1.,x=52.,look=(1.,.35),eye=(.8,.8),earN=(-1.05,.2,1.),earF=(-.5,.2,1.),hN=(-140,-60,'open',.2),hF=(70,-14,'flat',.2),eF=-.5)),
       (17,dict(lean=-.16,sy=1.14,sx=.92,x=-10.,look=(.9,.3),eye=(1.25,1.25),mouth='o',m=.6,earN=(-.1,.0,1.2),earF=(.1,.0,1.2),hN=(-120,-90,'open',0.),hF=(112,-120,'open',.1))),
       (22,dict(lean=.02,x=0.,look=(.9,.35),eye=(1.05,1.05),mouth='smile'))]
    b=seqp(t,L,dict(x=0.,turn=1.9,nod=0.,lean=.04,bend=0.,sy=1.,sx=1.,mouth='flat',look=(.9,.25),eye=(1.,1.),earN=(-.45,.4,1.),earF=(.15,.35,1.),hN=(-98,-36,'rest',.2),hF=(116,-40,'rest',-.1),eN=.8,eF=-.8));x=FX+36+b.pop('x')
    q=dict(eye=(1.,1.),look=(-.9,-.5),tuft=(.25,.7,1.),hN=(-30,-20),hF=(34,-20));M=MX-34
    if 6<=t<10: q.update(look=(-1.,-.2),eye=(1.2,1.2),lean=-.06)
    if 10<=t<17: q.update(look=(-.3,.1),eye=(1.05,1.05) if t<13 else (.08,.08),sx=.92 if t<12 else .97,sy=1.05 if t<12 else 1.01,lean=-.12 if t<12 else -.07,tuft=(-.5,-.3,1.1),rot=-.05)
    if t>=17: q.update(eye=(1.3,1.3) if t<22 else (1.,1.),sy=1.12 if t<20 else 1.,sx=.92 if t<20 else 1.,tuft=(-.05,.1,1.25) if t<22 else (.25,.7,1.))
    near=8<=t<17
    if near: it(c,M+22,t,w=w,**q);him(c,x-22,t,w=w,**{**b,'sx':b['sx']*.80})      # his cheek lies on the button, not the button on his face
    else: him(c,x,t,w=w,**{**b,'sx':b['sx']*.80});it(c,M,t,w=w,**q)
    if 9<=t<13: hx,hy=M-34,gy(M)-46;[dash(c,hx+cos(a)*(26+5*(t-9)),hy+sin(a)*(26+5*(t-9)),hx+cos(a)*(46+8*(t-9)),hy+sin(a)*(46+8*(t-9)),4,'#F6E3B0') for a in(-2.4,-1.9,-1.4,-.9)]
    return finish(fr,cam,0,20,front=False)
def i10_low(v):
    """v 0..54. From down there, where it lies. He has it now. He looks at it. He looks here"""
    cam=(1400,-440,2.0);fr,c=mirhall(cam,0);w=LWZ(cam);c.drawPath(topath(cr([(700,-262),(1100,-330),(1400,-346),(1750,-326),(2200,-250),(2200,-60),(700,-60)],True)),fillp('#B58F9F'));Pen(c,w).stroke(cr([(700,-262),(1100,-330),(1400,-346),(1750,-326),(2200,-250)],False),w*1.2,False,(0,0))
    X,Y=1500.,-338.;L=[(0,dict()),(14,dict(look=(-.75,.55),nod=-.1)),(26,dict(look=(-.05,.75),nod=-.35,earN=(-.75,.8,1.),earF=(.55,.7,1.),mouth='flat',sy=.96)),(38,dict(look=(.55,.25),nod=-.1,earN=(-.62,.6,1.),earF=(.46,.55,1.),mouth='smile',sy=.98,hF=(118,-112,'fist',-.3))),(48,dict(look=(-.8,.5),nod=-.15,earN=(-.70,.7,1.),earF=(.50,.6,1.),mouth='smile',sy=.98,hF=(118,-112,'fist',-.3)))]
    b=seqp(v,L,dict(btn=0,hide='c',turn=.2,nod=-.2,mouth='smile',look=(.35,.35),eye=(1.,1.),lid=(0.,0.),brow=(0.,0.),browa=(0.,0.),hN=(-98,-36,'rest',.2),hF=(118,-112,'fist',-.3),eN=.8,eF=-.5,earN=(-.36,.3,1.),earF=(.24,.2,1.),sx=1.,sy=1.))
    if v in(20,21): b['eye']=(.05,.05)
    I._sh0(c,X+10,Y+4,130,14,SH,.5);fluff(c,X,Y,1.05,w,1,seed=1,**{**b,'sx':b['sx']*.80});h=b['hF'];button(Pen(c,w*.8),X+(h[0]+10)*1.05,Y+(h[1]-20)*1.05,20.,.2,None,w=w*.8)
    # in front, large and flat, what is left
    k=5.4;mote(c,1090,-190,k*.62,w*1.3,1,seed=2,button=False,sy=.48,sx=1.42,heap=1.,fN=(-27,2),fF=(31,3),tuft=(1.8,1.7,.85));v>=8 and lintbit(c,1240+18*sin(v*.12),min(-206.,-420+4.6*(v-8)),15,v*.06,3.,4)
    f=finish(fr,cam,v,26,front=False);return cold(f,.55+.45*min(1.,v/44.))
if __name__=='__main__': _A.show(globals(),sys.argv[1:])
