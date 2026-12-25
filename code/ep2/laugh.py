"""Episode 2, "The Cord". Beats 28 to 33: he laughs, slippers, a finger, a bed, one more outline. python3 laugh.py q1:0-90 ... -> /tmp/acts_q1.jpg"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from gifts import *
from cord import snowroom,lintfall,light_lump,NH,snowfloor,mbig,nair,nvig
DU=dict(col='#EFE6F2',sh='#CFC3DC')
def q0(v):
    """v 0..44. From behind the two, from the floor. Ha. The ears lie flat. Ha HA. He breathes in, and it pulls"""
    cam=Cam((-120,110,-2560),(200,520,-900),1120,-3);fr=Frame(WARM.deep);c=fr.c;room3(c,cam,WARM,x0=-3000.,left=None,z0=-9000.,rug=False);Z=-1230.
    HA=dict(op=1.2,lid=1.,y=-300,sl=20.,bag=.9);HU_=dict(op=.0,lid=1.,y=-236,sl=6.,bag=1.15)
    b=step(v,[(0,HU_),(6,dict(HU_,y=-224,bag=1.25)),(8,HA),(10,dict(HA,y=-290,op=1.05)),(12,dict(HA,y=-296,op=1.1)),(15,dict(HU_,y=-240)),(20,dict(HU_,y=-220,bag=1.3)),(22,dict(HA,op=1.35,y=-316)),(24,dict(HA,op=1.15,y=-302)),(26,dict(HU_,op=.4,y=-262)),(28,dict(HA,op=1.4,y=-322)),(30,dict(HA,op=1.2,y=-306)),(34,dict(HU_,y=-250,bag=1.3)),(36,dict(HU_,y=-262,bag=1.55,lid=.35)),(38,dict(HU_,y=-272,bag=1.8,lid=.2)),(40,dict(HU_,y=-280,bag=2.05,lid=.1)),(42,dict(HU_,y=-284,bag=2.2,lid=.05))])
    blot(c,cam,470,Z-40,460,170,a=.5)
    with stand(c,cam,470,Z,k=.25,s=1.55): mf_(c,v,sw=0.,look=(-.25,.5),pup=.9,snarl=.0,**b)
    ha=8<=v<15 or 22<=v<34;inn=v>=36
    for T,k in((8,.8),(22,1.),(28,1.2)):                          # it comes over our heads
        if T<=v<T+12: z=v-T;[(lambda q:puffy(c,q[0],q[1],(46+26*z)*k*(.7+.5*hs(i,3)),z/13.,i+T,**DU))(cam.p(470+(i-2.5)*(70+46*z)*k,235+(40+40*z)*(hs(i,5)-.25)*k+9*z,Z-120-70*z)) for i in range(6)]
    for who,x in(('f',-170.),('m',-470.)):
        z=-1780.+(-26 if ha else 14 if inn else 0);blot(c,cam,x,z-10,(110,48)[who=='m'],(40,18)[who=='m'],a=.5);q=(v//2)%2
        with stand(c,cam,x,z,k=.45):
            if who=='f': CH.fback(c,0,0,1.18*(1.+.03*inn),4.6,0,cook=False,capp=True,still=(1.45+.2*q if ha else -.75-.1*q if inn else -.2),arms=lambda sg:((sg*(150 if ha else 92),-70 if ha else -30),sg*(.8 if ha else .3),'open' if ha else 'rest'))
            else: moteback(c,0,0,1.45,4.4,**(dict(tuft=(1.35+.15*q,.2,1.25),hN=(-46,-40),hF=(48,-40),lean=-.22) if ha else dict(tuft=(-.45-.1*q,.2,1.35),hN=(-30,-22),hF=(32,-22),lean=.20) if inn else dict(tuft=(.05,.35,1.15),hN=(-30,-22),hF=(32,-22),lean=0.)))
    if inn: 
        M=cam.p(470,430,Z-100);[(lambda a0,r0:dash(c,M[0]+r0*cos(a0),M[1]+r0*sin(a0),M[0]+(r0-90)*cos(a0),M[1]+(r0-90)*sin(a0),6.,'#FFF1D8',.7))(2*pi*hs(i,7),1100-((v//2*2)*70+900*hs(i,8))%800) for i in range(14)]
    fr.end();vignette(c,WARM,.6);return fr.arr()
WALL=sorted([(-140+300*(i+.5*(j%2))+110*(hs(i,j+60)-.5),1000-265*j+120*(hs(i,j+70)-.5),(300+130*hs(i,j+80)),i+j*3,(i+.5*(j%2))/7.*7+3*hs(i,j+90)) for j in range(5) for i in range(8)],key=lambda q:q[4])
def white(c,u):
    """u: it comes from the left and in the end there's nothing else"""
    for x,y,r,i,T in WALL:
        z=u-T*1.3
        if z>=0: h=min(1.,(z+2)/8.);puffy(c,x-420*(1-h)**2,y+160*(1-h),r*(.35+.65*h),.08,i,**DU)
    if u>=17: c.drawRect(skia.Rect(-20,-20,1940,1100),fillp('#EFE6F2',(.45,.8,1.)[min(2,(u-17)//2)]))
WIDE=(1080,500,.90)
def q1(v):
    """v 0..50. The third one is the dust of the whole house. They fly, they laugh, they come past us"""
    if v<8: return q1a(v)
    cam=WIDE;w=lwz(cam)*1.1;fr,c=room(cam);X=560.;q=(v//2)%2;T0=8
    dn=dict(hx=214,hy=-120,hr=.18,jaw=.0,lid=(1.,1.),lida=(.3,.3),lips=('puff',.9),bag=2.0,sy=.92,sx=1.05)
    b=step(v,[(0,dn),(4,dict(dn,hy=-102,hr=.28,sy=.86,sx=1.10,bag=2.2)),(8,None)]) or dict(hx=180+8*q,hy=-290-8*q,hr=-.42,jaw=1.25-.08*q,lid=(1.,1.),lida=(-.2,-.2),bag=max(.4,1.5-.05*(v-T0)))
    u=v-T0;croc(c,X+(6*(-1)**(v//2) if u>=0 else 0),t=v,tail=tail4(),pole=-.05-.2*(u>=0),**b);mx,my=X+330,G_-330
    def two(x,y,s,r,x2,y2,s2,r2):
        fl(c,x,y,1.12*s,1,w,sh=False,rot=r,turn=.4,mouth='laugh',m=1.,eye=(.05,.05) if q else (1.1,1.1),hN=(-140,-200,'open',-.4) if q else (-150,-150,'open',-.3),hF=(140,-206,'open',.4) if q else (150,-150,'open',.3),fN=(-60,10,.3),fF=(66,6,-.3),earN=(-1.2,-.2+.4*q,1.1),earF=(-.7,-.2+.4*q,1.1));mo(c,x2,y2,1.3*s2,1,w,sh=False,rot=r2,eye=(.05,.05),hN=(-40,-72),hF=(42,-72),tuft=(-1.0,.2,1.3))
    if u<0: s_=step(v,[(0,0.),(4,-20.)]);fl(c,1440+s_,G_,1.12,-1,w,turn=1.,look=(.85,-.3),mouth='flat',eye=(1.25,1.25),pup=.8,earN=(.5,.1,1.15),earF=(.8,.1,1.12),lean=.14 if v>=4 else .05);mo(c,1640+s_*1.4,G_+4,1.3,-1,w,eye=(1.2,1.2),look=(-.9,-.3),tuft=(-.7,.1,1.3),lean=-.16)
    else:
        for i in range(26):
            z=u-i*.55
            if z<0: continue
            d=1-math.exp(-z*.20);x=mx+(300+2300*hs(i,81))*d*(.5+.06*z);y=my+(hs(i,82)-.35)*900*d;puffy(c,x,y,(80+170*hs(i,83))*(.5+d*.9),.12,i,**DU)
        for i in range(12):
            z=u-4-i*1.4
            if z>0: d=1-math.exp(-z*.14);puffy(c,X-420-(200+700*hs(i,84))*d,G_-420-(260*hs(i,85)-60)*d,(60+110*hs(i,86))*(.5+.8*d),.12,i+30,**DU)
        p=step(u,[(0,(1540.,G_-60,1.,.3,1740.,G_-120,1.,.4)),(2,(1640.,G_-240,1.05,.8,1850.,G_-330,1.1,1.2)),(4,(1700.,G_-400,1.2,1.5,1900.,G_-520,1.3,2.2)),(6,(1690.,G_-500,1.45,2.3,1840.,G_-640,1.6,3.2)),(8,(1600.,G_-480,1.8,3.2,1720.,G_-700,2.0,4.2)),(10,(1450.,G_-360,2.3,4.2,1560.,G_-680,2.5,5.2)),(12,(1260.,G_-120,3.0,5.2,1330.,G_-560,3.2,6.3)),(14,(1040.,G_+260,3.8,6.1,1000.,G_-420,4.2,7.4)),(16,(700.,G_+900,4.8,6.6,500.,G_-200,5.4,8.5)),(18,None)])
        p and two(*p);u>=15 and (c.save(),c.translate(cam[0],cam[1]),c.scale(1/cam[2],1/cam[2]),c.translate(-960,-540),white(c,u-15),c.restore())
    return rend(fr,cam)
def q1a(v):
    """v 0..8. From the front, from the floor: all of the house is in there now, and wants out"""
    from pull import low3
    from blink import face
    cam3=Cam((1200,20,-1500),(-1100,560,-1330),900,0);fr,c=low3(cam3);j=(7,-7)[(v//2)%2];pf,sq=step(v,[(0,(.75,1.)),(2,(.95,.98)),(4,(1.15,.95)),(6,(1.3,.90))]);P=Pen(c,12.,None,2)
    k=1.+.10*pf;X=P.shape([(440-110*k,1000,0),(380-140*k,560),(520-90*k,170-60*k),(960,60-110*k),(1400+90*k,170-60*k),(1540+140*k,560),(1480+110*k,1000,0)],'#8F3B3F');light2(c,X,'#6C2A31','#B8615A',.5,.5,(36,-30),(-16,14));P.stroke(X,None,True);[P.line([(960+g*150,60),(960+g*330,420),(960+g*360,900)],8.,(.2,.3),'#6C2A31') for g in(-1,1)]
    face(c,960+j,1030+20*(1-sq),1.66,-.2,((.02,(0,0),1.),(.02,(0,0),1.)),puff=pf,squash=sq,rr=(1.-.10*pf,1.-.10*pf),rivet=.6*pf,brow=0.)
    [0 and Pen(c,9.).line([(960+g*(560+40*pf),250-30*i),(960+g*(640+60*pf),226-44*i)],9.,(.2,.4),'#3F6F6A') for g in(-1,1) for i in range(2)];vignette(c,WARM,.65);return fr.arr()
def q2a(v):
    """v 0..32. It gets thinner. From the corner of the ceiling, very far: it has snowed indoors. One green hood. Two ears. A tuft"""
    from pull import low3
    cam3=Cam((2300,1750,-3900),(150,60,-900),1000,0);fr,c=low3(cam3,rug=False,things=(('lamp',160,-260,1.1),('closet',-1150,-240,1.25),('pot',2420,-340,1.)))
    pr=lambda x,z,y=0.: cam3.p(x,y,z)[:2]
    # the snow: up against the walls, in waves, and over everything that lay there
    wall_=lambda z:[pr(-3600,q,50) for q in range(-3700,int(z),250)];back_=[pr(-3600+266*i,-60,60+46*sin(i*1.3)) for i in range(28)];c.drawPath(topath(np.vstack([cr(back_,False,6),[(2400,1300),(-900,1400),(-900,900)],wall_(-60)])),fillp('#D6CBD8'));Pen(c,4.4).stroke(cr(back_,False,6),None,False,(.05,.05),col='#5B4C66')
    for r,(z,cl) in enumerate(((-520,'#DDD3DE'),(-1050,'#E3DAE4'),(-1650,'#E9E1EA'),(-2300,'#EEE7EF'))): L=[pr(-3600+235*i,z,34+30*sin(i*1.1+r*2.)) for i in range(30)];c.drawPath(topath(np.vstack([cr(L,False,6),[(2600,1400),(-900,1400),(-900,900)],wall_(z)])),fillp(cl));Pen(c,3.6).stroke(cr(L,False,6),None,False,(.05,.05),col='#A99CBE',a=.8)
    with plane(c,floorp(cam3)): [c.drawPath(topath(np.array([(a,300),(a+420,300),(a+900,2300),(a+380,2300)],float)),fillp('#FFF0D0',.42)) for a in(-260,520)]
    p=cam3.p(-160,0,-1250);k=cam3.k(-160,0,-1250);c.drawPath(topath(ellp(p[0]+20,p[1]+4,330*k,46*k,24)),fillp('#8E83A6',.5))
    c.save();c.translate(p[0],p[1]);c.scale(k*1.25,k*1.25);mon(c,0,0,1.18,1,0,w=5./k/1.25,**{'hd':'34','hx':190,'hy':-150,'hr':.05,'jaw':.0,'bag':.42,'pole':-.05,'look':(.3,.6),'lid':(1.,1.),'lida':(.0,.0),'tail':[(-430,-440),(-560,-330),(-700,-60),(-1000,-10),(-1500,-20),(-2300,-30)]});c.restore()
    e=step(v,[(0,0.),(16,.5),(18,1.1),(20,1.)]);e2=step(v,[(0,0.),(22,1.1),(24,1.)]);m=step(v,[(0,0.),(28,1.3),(30,1.)])
    for X,Z,wh in((900,-1330,0),(1270,-1390,1)):
        u=cam3.p(X,0,Z);kk=cam3.k(X,0,Z)*1.45;c.save();c.translate(u[0],u[1]);c.scale(kk,kk);Q=Pen(c,4.4/kk)
        if wh==0: e>0 and ear(Q,-26,-54,-.35,.3,1.15*e);e2>0 and ear(Q,30,-54,.42,.3,1.1*e2)
        elif m>0: Q.shape([(-12,-40),(-8,-40-70*m),(10,-40-128*m,0),(20,-40-60*m),(16,-40)],FU)
        kx=(210,140)[wh];h=(92,66)[wh];Q.shape([(-kx,20,0),(-kx*.8,-h*.3),(-kx*.35,-h*.92),(kx*.05,-h),(kx*.45,-h*.8),(kx*.85,-h*.2),(kx,20,0)],'#F4EFF6');Q.fill([(-kx*.96,22,0),(-kx*.4,-h*.1),(kx*.3,0),(kx*.96,22,0)],'#D5CADF');c.restore()
    [lintbit(c,1920*hs(i,1),(1080*hs(i,2)+v//2*9*(.6+hs(i,3)))%1080,7+7*hs(i,4),v*.05+i,3.2,i) for i in range(34)]
    a=step(v,[(0,1.),(2,.92),(4,.8),(6,.62),(8,.42),(10,.24),(12,.1),(14,0.)]);a>0 and c.drawRect(skia.Rect(-20,-20,1940,1100),fillp('#EFE6F2',a));vignette(c,WARM,.45);return fr.arr()
def ridge(c,x,k,h,col='#DCD2DA',hi='#EFE8EE',w=4.6,ln='#5B4C66'):
    """a heap one can sit behind: only the top of it has a line, below it's the floor"""
    T=[(x-230*k,G_+44),(x-180*k,G_+4),(x-100*k,G_-h*.8),(x-10*k,G_-h),(x+88*k,G_-h*.76),(x+184*k,G_+6),(x+232*k,G_+46)];S=cr(T,False,8);p=fillp(col);C_=lambda a:skia.Color(int(col[1:3],16),int(col[3:5],16),int(col[5:7],16),a);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,G_+8),skia.Point(0,G_+58)],[C_(255),C_(0)]));c.drawPath(topath(np.vstack([S,[(x+232*k,G_+60),(x-230*k,G_+60)]])),p);c.drawPath(topath(np.vstack([S[6:-6],(S[6:-6]*np.array([.97,1])+np.array([x*.03,22]))[::-1]])),fillp(hi,.9));Pen(c,w).stroke(S,None,False,(.12,.12))
def q2(v):
    """v 0..56. It gets thinner. The same picture, but it has snowed. An ear. Another one. A tuft. Two lamps"""
    if v<32: return q2a(v)
    cam=(1240,650,1.22);fr,c=snowroom(cam);w=lwz(cam);lintfall(c,cam,v,60);l=step(v,[(0,1.),(34,.5),(36,.0),(44,1.),(46,0.)])
    croc(c,560,G_+10,t=v,tail=tail4(),hx=190,hy=-150+(-20 if v>=34 else 0),hr=.02,jaw=.02 if v<36 else .10,look=(.8,.2),lid=(l,l),lida=(-.1,-.1),low=.18 if v>=36 else 0.,bag=.42,pole=0.)
    e=step(v,[(0,0.),(16,.35),(18,1.05),(20,1.)]);e2=step(v,[(0,0.),(22,1.05),(24,1.)]);m=step(v,[(0,0.),(28,1.3),(30,1.)]);X=1360.;X2=1640.;out=v>=38
    if not out:
        c.save();c.translate(X,G_-34);c.scale(1.12,1.12);R_=Pen(c,w);e>0 and ear(R_,-26,-30,-.35,.3,1.05*e);e2>0 and ear(R_,30,-30,.42 if v<32 else .75,.3 if v<32 else .8,1.0*e2);c.restore()
        m>0 and (c.save(),c.clipRect(skia.Rect(0,-900,3000,G_+8)),mo(c,X2,G_+30,1.35,-1,w,sh=False,eye=(.05,.05),tuft=(.1,.3,1.1*m),hN=(-20,-14),hF=(22,-14)),c.restore())
    else:
        u=step(v,[(38,-26.),(40,6.),(42,0.)]);c.save();c.clipRect(skia.Rect(0,-900,3000,G_+8));fl(c,X,G_+46+u,1.12,1,w,sh=False,turn=.4,mouth='laugh',m=.7,look=(-.7,-.35),eye=(1.1,1.1) if v>=40 else (.05,.05),earN=(-.35,.3,1.05),earF=(.42,.3,1.),hN=(-150,-150,'open',-.2),hF=(150,-150,'open',.2));mo(c,X2,G_+44+u*.8,1.35,-1,w,sh=False,eye=(1.1,1.1) if v>=40 else (.05,.05),look=(-.6,-.4),tuft=(.1,.3,1.1),hN=(-44,-74),hF=(46,-74));c.restore()
    ridge(c,X,1.10,84 if not out else 40);ridge(c,X2,.72,74 if not out else 26)
    if 38<=v<46: [puffy(c,x+g*(70+16*(v-38)),G_-70-12*(v-38),26,(v-38)/8.,i,**DU) for x in(X,X2) for i,g in enumerate((-1,1))]
    a=step(v,[(0,1.),(2,.92),(4,.8),(6,.62),(8,.42),(10,.24),(12,.1),(14,0.)]);
    if a>0:
        c.save();c.translate(cam[0],cam[1]);c.scale(1/cam[2],1/cam[2]);c.translate(-960,-540);c.drawRect(skia.Rect(-20,-20,1940,1100),fillp('#EFE6F2',a));c.restore()
    return rend(fr,cam)
def q3(v):
    """v 0..92. Shff. All of it for nothing? He scratches one ankle with the other foot"""
    cam=(1330,650,1.22);fr,c=snowroom(cam);w=lwz(cam);lintfall(c,cam,v,40);X0=1800.;ST=HU.STRIDE*MO.SS;XF=1090.;XM=1290.
    if v<8: b=dict(hx=190,hy=-170,hr=.02,jaw=.10,look=(-.9,-.1) if v>=4 else (.8,.2),lid=(0.,0.),pup=.6 if v>=4 else 1.)
    else: b=step(v,[(8,dict(OFF,hy=-40.,hx=84.)),(10,dict(OFF,hy=-76.)),(12,dict(OFF))])
    croc(c,600,G_-10,t=v,tail=tail4(),bag=.32,**b)
    if v<8: fl(c,XF,G_+16,1.05,1,w,turn=.4,mouth='laugh' if v<4 else 'flat',m=.7,look=(-.7,-.3) if v<4 else (.95,-.1),eye=(1.2,1.2),pup=.6 if v>=4 else 1.,earN=(-.2,.0,1.12),earF=(.2,.0,1.12));mo(c,XM,G_+20,1.24,1,w,eye=(1.2,1.2),look=(-.8,-.2) if v<4 else (.9,-.1),tuft=(0.,.0,1.3))
    else: j=step(v,[(8,.7),(10,1.15),(12,1.)]);c.save();c.translate(XF-60,G_+16);c.scale(2-j,j);lint2(c,0,0,.86,w);c.restore();mo(c,XM,G_+20,1.24,1,w,heap=1.);8<=v<16 and [puffy(c,XF+g*(170+14*(v-8)),G_,28,(v-8)/8.,i,**DU) for i,g in enumerate((-1,1))]
    T1=30
    def shoes(x,**k): c.save();c.translate(x,0);c.scale(-1,1);c.translate(-x,0);HU.slippers(c,x,MO.SY-10,MO.SS,w=5.,sh='#8E83A6',**k);c.restore()
    if v>=6:
        if v<T1: u=(T1-v)/24.;shoes(X0+HU.HALT*MO.SS+ST*u,step=(1.70-u)%1. or 1e-3)
        elif v<T1+8: h=(v-T1)/8.;shoes(X0+HU.HALT*MO.SS*(1-h),halt=max(1e-3,h))
        else: s_=(v-44)/42.;shoes(X0,scratch=s_ if 0<s_<1 else 0.)
    return rend(fr,cam)
def q3b(v):
    """v 0..58. From the lint, as it was in the morning. One slipper goes up and scratches the other ankle. Something small falls off it. It falls on us"""
    from shoes import toe
    cam3=Cam((1700,46,-1500),(-1100,240,-1340),1050,0);fr=Frame(WARM.deep);c=fr.c;room3(c,cam3,WARM,x0=-3600.,left=-3600.,z0=-9000.,rug=False,things=(('lamp',160,-260,1.1),('closet',-1150,-240,1.25)))
    hop=step(v,[(0,16.),(2,-8.),(4,0.)]);c.save();c.translate(0,hop)
    S=lambda y0,a,k: cr([(-60,y0+a*.3),(260,y0-a),(560,y0+a*.2),(900,y0-a*.8),(1260,y0+a*.3),(1600,y0-a),(1980,y0)],False,8)
    def drift_(y0,a,k,col,ln=5.): X=S(y0,a,k);c.drawPath(topath(np.vstack([X,[(1980,1200),(-60,1200)]])),fillp(col));Pen(c,ln).stroke(X,None,False,(.05,.05),col='#5B4C66')
    drift_(612,14,0,'#C9BCCB');drift_(668,18,1,'#D8CDD9');T=16;st=16<=v<42
    toe(c,560,892,1.42,0.,0.);k=(v-T)//4
    if v<T: toe(c,1170,840,1.16,0.,0.)
    drift_(842,20,2,'#E4DAE4')
    if v>=T:                                                     # up it goes. across. and down, and up, and down
        x,y,r=step(v,[(T,(1150.,760.,-4.)),(T+2,(1040.,640.,-14.)),(T+4,(890.,500.,-24.)),(T+6,(880.,590.,-22.)),(T+8,(890.,480.,-26.)),(T+10,(880.,590.,-22.)),(T+12,(890.,480.,-26.)),(T+14,(880.,600.,-22.)),(T+18,(890.,490.,-26.)),(T+20,(880.,600.,-22.)),(T+24,(1020.,660.,-10.)),(T+26,(1150.,780.,-3.)),(T+28,(1170.,840.,0.))]);c.save();c.translate(x,y);c.rotate(r);toe(c,0,0,1.26,60. if v<T+28 else 0.,0.);c.restore();v>=T+28 and drift_(842,20,2,'#E4DAE4')
        if T+4<=v<T+22 and (v//2)%2: hits(c,770,600,150,200,(2.6,3.1,3.6),9)
    P=Pen(c,10.,None,1);X=P.shape([(760,1140,0),(800,1010),(880,960),(930,900,0),(980,930),(1090,880),(1220,872),(1330,900),(1410,860,0),(1424,916),(1560,900),(1700,930),(1800,900,0),(1810,960),(1900,990),(1990,1140,0)],FU);P.fill([(760,1180,0),(840,1050),(1200,980),(1600,1000),(1990,1100),(1990,1180,0)],FUD,1.,X);P.shape([(1660,960),(1760,900),(1880,850),(2000,846,0),(2000,900),(1900,930),(1800,980)],FU)
    e,lx,ly=step(v,[(0,(.05,0.,0.)),(8,(.5,-.4,-.3)),(12,(.9,-.6,-.5)),(38,(1.05,-.4,-.9)),(42,(1.05,0.,-1.)),(46,(.05,0.,0.)),(50,(.55,.0,-.8)),(52,(.8,.1,-1.))])
    if e>.1: Q=P.shape(ell(1160,1000,66,72*e,n=18),'#FBF6EA');P.fill(ell(1160+22*lx,1000+26*ly*e*.8,19,26*min(1,e*1.2),n=14),INK,1.,Q)
    else: P.line([(1096,1004),(1130,990),(1190,990),(1226,1006)],11.,(.25,.25))
    if v>=34: x,y=step(v,[(34,(800.,560.)),(36,(850.,600.)),(38,(960.,640.)),(40,(1060.,730.)),(42,(1110.,820.)),(44,(1140.,900.)),(46,(1160.,948.)),(50,(1160.,934.)),(52,(1160.,926.))]);puff(c,x,y,34,.10,3,7.,**DU)
    c.restore();[lintbit(c,1920*hs(i,1),(1080*hs(i,2)+v//2*7*(.6+hs(i,3)))%1080,9+8*hs(i,4),v*.05+i,3.6,i) for i in range(16)];vignette(c,WARM,.6);return fr.arr()
def groove(c,L,closed=False,wd=74.):
    P=Pen(c,5.);X=cr(L,closed);P.stroke(X,wd+16,closed,(.0,.0),col='#F6F0F8');P.stroke(X,wd,closed,(.0,.0),col='#A99CBE');P.stroke(X+np.array([0,8]),max(4.,wd-20),closed,(.0,.0),col='#BBAFCE')
def dustground(c):
    for i in range(9): X=[(-60,-40+i*150+30*sin(i*1.7)),(500,-80+i*150+24*sin(i*2.3)),(1100,-30+i*150+30*sin(i*.9)),(1980,-70+i*150)];S=cr(X,False,8);c.drawPath(topath(np.vstack([S,(S+np.array([8,30]))[::-1]])),fillp('#D3C8DE',.7))
    c.drawPath(topath(np.array([(980,-20),(1640,-20),(1100,1100),(440,1100)])),fillp('#FFF0D0',.34))
    for i in range(26): x,y=1920*hs(i,31),1080*hs(i,32);r=16+26*hs(i,33);c.drawPath(topath(cr([(x-r,y+r*.3),(x-r*.4,y-r*.5),(x+r*.5,y-r*.4),(x+r,y+r*.35)],True)),fillp('#F2ECF6',.9));Pen(c,3.4).stroke(cr([(x-r,y+r*.35),(x-r*.2,y+r*.62),(x+r,y+r*.4)],False),None,False,(.2,.3),col='#B4A8C6')
FACE=[('eye',[(760+170*cos(a),262+150*sin(a)) for a in np.linspace(-1.2,2*pi-1.2,24)],60.),('eye',[(1130+122*cos(a),310+112*sin(a)) for a in np.linspace(-1.2,2*pi-1.2,22)],52.),
    ('top',[(430,560),(560,470),(800,452),(1100,470),(1360,560),(1500,690),(1470,800)],54.),('low',[(1470,800),(1300,860),(1050,880),(760,850),(520,790),(420,700),(430,560)],54.),('lip',[(440,610),(620,712),(860,752),(1110,742),(1330,690),(1490,640)],44.)]
TEETH=[(640,735),(800,765),(960,772),(1120,764),(1280,726)]
def face(c,u):
    """u 0..6: how far the finger has come. one eye, the other one, a long mouth, teeth. Returns where it is"""
    end=None
    for i,(k,L,wd) in enumerate(FACE):
        z=min(1.,u-i)
        if z<=0: break
        X=cr(L,False,8);n=max(2,int(len(X)*z));groove(c,[tuple(p) for p in X[:n:3]]+[tuple(X[n-1])],False,wd);end=tuple(X[n-1])
    if u>5:
        for j,(x,y) in enumerate(TEETH):
            if u-5>=(j+1)/5.-1e-6: groove(c,[(x-34,y),(x,y+62,0),(x+34,y+2)],False,26);end=(x+34,y+2)
    return end
def q4(v):
    """v 0..112. From above. A finger comes down into the best dust in years. A circle. Another circle. Well, look at that"""
    fr=Frame('#E4DBEA');c=fr.c;dustground(c)
    u=step(v,[(0,0.)]+[(16+2*k,min(1.,(k+1)/8.)) for k in range(8)]+[(36+2*k,1+min(1.,(k+1)/6.)) for k in range(6)]+[(52+2*k,2+min(1.,(k+1)/5.)) for k in range(5)]+[(64+2*k,3+min(1.,(k+1)/5.)) for k in range(5)]+[(76+2*k,4+min(1.,(k+1)/3.)) for k in range(3)]+[(84+3*k,5+(k+1)/5.) for k in range(5)])
    e=face(c,u)
    # the hand, from the right. it hovers, touches, draws, goes
    T=step(v,[(0,(2300.,-300.)),(4,(1700.,60.)),(6,(1200.,120.)),(8,(960.,96.)),(10,(880.,96.)),(12,(830.,112.)),(32,(1080.,180.)),(34,(1180.,196.)),(48,(700.,480.)),(50,(440.,548.)),(82,(700.,690.)),(100,(1500.,560.)),(104,(1900.,200.)),(108,(2500.,-300.))])
    dr=any(a<=v<b for a,b in((16,32),(36,48),(52,82),(84,100)));x,y=e if dr and e else T
    if x<2200: P=Pen(c,9.,None,2);up=0 if dr else 26;c.save();c.translate(x+10,y-6-up);fingerhand(c,P);c.restore()
    vignette(c,WARM,.35);return fr.arr()
def fingerhand(c,P):
    """one finger, seen from above; the tip at 0,0. The rest of the man is up on the right"""
    SK='#D39A78';SD_='#B87E60'
    c.save();c.translate(60,70);c.drawPath(topath(cr([(0,0),(120,-60),(420,-140),(760,-300),(1500,-700),(1700,-420),(900,-20),(500,70),(160,60)],True)),fillp('#6E5F88',.28));c.restore()
    X=P.pts([(520,-300,0),(1500,-900,0),(1760,-560,0),(760,30,0)]);p=topath(X);c.drawPath(p,fillp(HU.PY));c.save();c.clipPath(p,doAntiAlias=True);[c.drawPath(topath(np.array([(520+240*u,-300+330*u),(520+240*(u+.085),-300+330*(u+.085)),(1500+260*(u+.085),-900+340*(u+.085)),(1500+260*u,-900+340*u)])),fillp(HU.PYS)) for u in np.arange(.03,1.,.17)];[P.line([(700+i*230,-330-i*150),(780+i*230,-270-i*150),(800+i*230,-200-i*150)],6.,(.2,.4),'#6E7FA0') for i in range(3)];c.restore();P.stroke(X,None,True);P.shape([(470,-268,0),(590,-336,0),(820,20,0),(700,84,0)],'#6E2E30')
    P.shape([(250,-190),(420,-292),(560,-300),(700,-160),(740,-10),(620,90),(440,120),(300,60)],SK)
    for i,(a,b,r) in enumerate((((330,60),(250,130),46),((420,100),(350,190),46),((530,110),(480,200),44))): P.tube([(a[0]+60,a[1]-60),a,b],(r*1.9,r*1.9,r*1.7),SK);
    P.shape([(16,24),(-20,8),(-18,-22),(20,-42),(140,-96),(270,-176),(360,-160),(350,-70),(250,-30),(120,6)],SK);P.shape([(6,-22),(44,-44),(66,-26),(46,-4),(12,4)],'#EFC7AC',5.);[P.line(L,6.,(.3,.4),SD_) for L in([(140,-86),(156,-54),(150,-24)],[(262,-150),(286,-110),(280,-60)],[(430,-230),(520,-200),(590,-130)])]
    P.shape([(262,64),(240,96),(262,120),(290,96)],'#EFC7AC',5.) if 0 else None;P.stroke(cr([(382,60),(420,84),(462,86)],False),20.,False);P.stroke(cr([(382,60),(420,84),(462,86)],False),12.,False,col='#E0B24A')
def blanket(c,x,y,rx,ry,h,w=5.,lay=False):
    """a corner of the best dust in years, pulled up to the chin"""
    T=[(x-rx,y-ry*.30*h),(x-rx*.55,y-ry*(.30+.30*h)),(x-rx*.05,y-ry*(.22+.40*h)),(x+rx*.5,y-ry*(.32+.32*h)),(x+rx,y-ry*.26*h)];S=cr(T,False,8);B=cr([(x+rx,y-ry*.26*h),(x+rx*.93,y+ry*.36),(x+rx*.52,y+ry*.90),(x,y+ry),(x-rx*.52,y+ry*.90),(x-rx*.93,y+ry*.36),(x-rx,y-ry*.30*h)],False,8);c.drawPath(topath(np.vstack([S,B])),fillp('#EDE6F3'));c.drawPath(topath(np.vstack([S[4:-4],(S[4:-4]+np.array([0,ry*.16]))[::-1]])),fillp('#FBF8FD'));Pen(c,w).stroke(S,None,False,(.1,.1));[Pen(c,w*.7).stroke(cr([(x+rx*a_,y+ry*b_),(x+rx*(a_+.12),y+ry*(b_+.16)),(x+rx*(a_+.30),y+ry*(b_+.18))],False),None,False,(.2,.4),col='#A99CBE') for a_,b_ in((-.55,.15),(.18,.30),(-.18,.55))]
def q5(v):
    """v 0..114. Shoes gone. Nobody? One ear, from the left. He looks at it. A jump, and he lies in one eye. The small one takes the other. Blanket"""
    from angles import fluff_top
    from above import fuzz
    fr=Frame('#E4DBEA');c=fr.c;dustground(c);face(c,6.);P=Pen(c,6.)
    F=step(v,[(0,None),(6,(120.,330.,1.57,1.)),(10,(210.,320.,1.57,1.)),(14,(300.,312.,1.57,1.)),(28,(300.,312.,2.4,1.)),(36,(330.,306.,1.3,1.)),(40,(300.,312.,1.57,.9)),(44,(420.,250.,1.57,1.25)),(46,(600.,220.,2.4,1.5)),(48,(740.,240.,3.6,1.35)),(50,None)])
    M=step(v,[(0,None),(18,(150.,520.)),(22,(240.,500.)),(26,(330.,480.)),(58,(520.,430.)),(62,(700.,455.)),(66,(860.,430.)),(70,(980.,370.)),(72,(1070.,300.,1.3)),(74,None)])
    for i in range(6):
        x=80+i*42;(F and F[0]>x or v>=48) and c.drawPath(topath(ellp(x,326-6*i*.5+(-1,1)[i%2]*30,14,9,10)),fillp('#A99CBE',.8))
    for i in range(20):
        x=150+i*50;y=(520-.22*(x-150)) if x<900 else 355-.4*(x-900);v>=18 and (M and M[0]>x or v>=74) and x<1020 and c.drawPath(topath(ellp(x,y+(-1,1)[i%2]*13+20,7,5,8)),fillp('#A99CBE',.8))
    # flat on their backs: from up here one sees the faces. and they are what the drawing was missing. it looks right. it looks left
    sd=step(v,[(0,(0.,0.)),(88,(44.,4.)),(90,(38.,2.)),(102,(-44.,4.)),(104,(-38.,2.))])
    if v>=50:
        j=step(v,[(50,1.14),(52,.94),(54,1.02),(56,1.)]) if v<88 else step(v,[(88,.95),(90,1.),(102,.95),(104,1.)]);c.save();c.translate(762+sd[0],352+sd[1]);c.rotate(sd[0]*.35);inbed(c,.74*j,v,'f',step(v,[(50,dict(eye=(1.2,1.2),mouth='o',look=(0.,-.2))),(57,dict(eye=(1.,1.),mouth='smile',look=(.0,-.2))),(66,dict(eye=(1.,1.),mouth='smile',look=(.9,.1))),(80,dict(eye=(1.,1.),mouth='smile',look=(.0,-.3))),(88,dict(eye=(.05,.05),mouth='smile',look=(.8,0.)))]));c.restore()
    if v>=74: j=step(v,[(74,1.2),(76,.9),(78,1.04),(80,1.)]) if v<88 else step(v,[(88,.95),(90,1.),(102,.95),(104,1.)]);c.save();c.translate(1130+sd[0]*.74,360+sd[1]);c.rotate(sd[0]*.35);inbed(c,1.02*j,v,'m',dict(eye=(1.2,1.2) if v<88 else (.05,.05),look=(-.6,.0)));c.restore()
    if F:
        x,y,r,s_=F;air=44<=v<50;g=1.7 if air else 1.;c.drawPath(topath(ellp(x+26*g,y+34*g+(60 if air else 0),110,88,24)),fillp('#6E5F88',.30));fluff_top(c,x,y,6.5,rot=r,s=s_*1.02,sw=(0.,.12)[(v//4)%2],earsd=.5 if air else 0.)
    if M:
        x,y=M[:2];up=18 if (v//2)%2 and (18<=v<28 or 58<=v<74) else 0;c.drawPath(topath(ellp(x+12,y+20,50,38,18)),fillp('#6E5F88',.3));y-=up*.5;[P.shape(ell(x+g*16,y+44,13,15,n=10),LI) for g in(-1,1)];fuzz(P,x,y,52,47,10,3,(2,5,8),FU,.2);a=-1.2 if v<72 else -.4;P.shape([(x-11,y-9),(x+33*cos(a)-9,y+33*sin(a)-7),(x+80*cos(a),y+80*sin(a),0),(x+37*cos(a)+11,y+37*sin(a)+9),(x+9,y+9)],FU)
    for T,X,Y,rr in((50,760,262,180),(74,1130,310,128)):
        if T<=v<T+7: [puffy(c,X+(rr+16*(v-T))*cos(a),Y+(rr*.9+14*(v-T))*sin(a),rr*.16,(v-T)/8.,i,**DU) for i,a in enumerate(np.linspace(0,2*pi,10)[:-1])]
    vignette(c,WARM,.35);return fr.arr()
def inbed(c,k,v,who,q):
    if who=='f': fl(c,0,0,k,1,4.4,sh=False,turn=.35,**{**dict(m=.6,earN=(-.75,.3,1.),earF=(.75,.3,1.),hN=(-140,-150,'open',-.2),hF=(140,-150,'open',.2),fN=(-34,2,-.3),fF=(38,0,.3)),**q})
    else: mo(c,0,0,k,1,4.4,sh=False,**{**dict(tuft=(.3,.3,1.1),hN=(-40,-60),hF=(42,-60)),**q})
def q5b(v):
    """v 0..72. Nearer, still from above. A corner of the best dust in years, up to the chin. Two of them. The sun goes"""
    fr=Frame('#E4DBEA');c=fr.c;c.save();c.translate(960,540);c.scale(2.05,2.05);c.translate(-925,-292);dustground(c);face(c,6.)
    br=step(v,[(0,0.),(34,2.),(50,0.),(64,2.)]);c.save();c.translate(724,354);inbed(c,.80,v,'f',step(v,[(0,dict(eye=(.6,.6),mouth='smile',look=(-.8,.2),hN=(-120,-60,'open',.2),hF=(120,-60,'open',-.2))),(8,dict(eye=(.6,.6),mouth='smile',look=(.0,.8),hN=(-104,-40,'fist',.2),hF=(104,-40,'fist',-.2))),(12,dict(eye=(1.,1.),mouth='smile',look=(.0,.4),hN=(-92,-84,'fist',.2),hF=(92,-84,'fist',-.2))),(20,dict(eye=(.6,.6),mouth='smile',look=(.9,.1),hN=(-92,-84,'rest',.2),hF=(92,-84,'rest',-.2))),(36,dict(eye=(.35,.35),mouth='smile',look=(.9,.1),hN=(-92,-84,'rest',.2),hF=(92,-84,'rest',-.2))),(42,dict(eye=(.05,.05),mouth='smile',look=(.4,.1),hN=(-92,-84,'rest',.2),hF=(92,-84,'rest',-.2)))]));c.restore()
    v>=10 and blanket(c,726,364,132,74,step(v,[(10,.5),(12,1.2),(14,.95),(16,1.)])+.03*br,4.4)
    mh=step(v,[(0,0.),(24,.6),(26,1.3),(28,.9),(30,1.)]);c.save();c.translate(1108,366);inbed(c,1.04,v,'m',dict(eye=(1.2,1.2) if v<48 else (.05,.05),look=(-.5,.3) if v<22 else (-.7,.0),tuft=(.3,.3,1.1) if v<48 else (.8,.6,1.05),hN=(-40,-24),hF=(42,-24)));c.restore();mh and blanket(c,1112,374,90,46,mh+.03*br,4.)
    c.restore();n=step(v,[(0,0.),(38,.12),(44,.28),(50,.42),(56,.55),(62,.66)]);n>0 and c.drawRect(skia.Rect(-10,-10,1930,1090),fillp('#2A2C54',.66*n));vignette(c,WARM,.35);return fr.arr()
def q6(v):
    """v 0..88. Night, down on the floor. He hasn't moved. He looks at the two in the bed. One lamp goes out. The other one has one more look"""
    cam=(1050,690,1.65);fr=Frame('#000000');fr.world(cam);c=fr.c;NH.back(c,cam);snowfloor(c,cam,1.);w=lwz(cam);a=step(v,[(0,.30),(34,.42),(40,1.)]);b=step(v,[(0,.12),(34,.30),(52,.12),(60,.42),(66,.7),(72,1.)]);br=step(v,[(0,0.),(24,-4.),(48,0.),(72,-4.)]);z=step(v,[(0,0.),(20,-3.),(44,0.),(68,-3.)])
    mbig(c,20,x=600,s=1.45,hx=150,hy=-78+br,hr=.04+(.02 if v>=72 else 0.),jaw=.0,look=step(v,[(0,(.0,-.1)),(12,(.8,.65))]),lid=(a,b),lida=(0,.1),bag=.5)
    N_=dict(col='#ADA6BF',hi='#C4BDD4',ln='#3A3150')
    ridge(c,1330,1.25,96,**dict(N_,col='#978FAC',hi='#A9A1BD'))
    fl(c,1290,G_-14+z,1.05,-1,w,sh=False,eye=(.05,.05),mouth='smile',hN=(-70,-24,'rest',.3),hF=(80,-26,'rest',-.2),earN=(-1.0,1.2,1.),earF=(1.0,1.2,1.));mo(c,1486,G_-22+z*.7,1.24,-1,w,sh=False,eye=(.05,.05),lean=.2,tuft=(.9,1.,1.));ridge(c,1300,.92,60+z,**N_);ridge(c,1490,.62,40+z,**N_)
    lintfall(c,cam,v,30);nair(c,cam,v);fr.end();nvig(c,.6);return fr.arr()
O=[(262,-74),(150,-28),(0,-40),(-100,-84),(-128,-60),(-140,-6),(-330,0),(-350,-70),(-290,-110),(-226,-112),(-262,-190),(-232,-280),(-200,-300),(-172,-250),(-160,-120),(-108,-116),(-60,-170),(-40,-214),(60,-236),(170,-214),(250,-150)]
def chalkface(c,n):
    """n: how many teeth it already has"""
    P=Pen(c,3.4,None,5);T_=lambda L:[(860+q*1.30,752+r_*1.30) for q,r_,*_z in L];ln=lambda L,cl=False,wd=11.:P.stroke(cr(T_(L),cl),wd,cl,(.0,.02),col='#DCCFE6',a=.95);c.drawPath(topath(cr(T_(O),True)),fillp('#8A6E84',.30));ln(O[:-1]+[(236,-164)]);ln(ellp(-2,-280,50,52,16),True);ln(ellp(98,-270,38,40,16),True);ln([(-84,-104),(20,-112),(140,-120),(246,-124)],wd=8.);[ln(ellp(x,2,r,r,12),True,8.) for x,r in((-290,30),(-168,16))];TT=[(x,-110-.06*x) for x in(-40,14,68,122,176)];e=None
    for i,(x,y) in enumerate(TT):
        z=min(1.,n-i)
        if z<=0: break
        L=[(x,y),(x+13,y+26,0),(x+26,y-2)];L=L if z>=1 else L[:2];ln(L,wd=7.);e=T_([L[-1]])[0]
    return e or T_([TT[0]])[0]
def q7(v):
    """v 0..132. In the den. One more outline, a very big one. The last teeth. Tock, tock, tock, from outside. So he has learned it. Lamps in the dark behind the fringe"""
    from cord import den,FYM,ALL
    cam=(900,500,1.12);w=lwz(cam);j=v>=64;jolt=step(v,[(0,0.),(64,7.),(66,-4.),(68,0.),(72,7.),(74,-4.),(76,0.),(84,9.),(86,-5.),(88,0.)]);fr,c,PL=den(30,(cam[0],cam[1]+jolt,cam[2]),things=ALL,cap_=False);y=FYM
    n=step(v,[(0,3.),(4,3.5),(6,4.)]);e=chalkface(c,n);dr=v<14;FX=step(v,[(0,0.),(14,1200.),(18,1270.)]) or e[0]+128;q=lambda x_,y_:((FX-x_)/1.15,(y_-y)/1.15)
    r0=dict(hF=(*q(e[0]+6,e[1]+4),'fist',.2),eF=.4,over='F',hN=(-90,-40,'rest',0.),lean=.05,look=(.7,-.5),mouth='smile',m=.5)
    st_=dict(hN=(-90,-40,'rest',0.),mouth='smile',m=.5);kn=dict(turn=1.,hN=(-90,-40,'rest',0.),hF=(92,-40,'rest',0.),mouth='flat')
    if v<64: fl(c,FX,y,1.15,-1,w,**step(v,[(0,r0),(14,dict(st_,look=(.7,-.5),lean=-.04)),(18,dict(st_,look=(.8,-.6),lean=-.10,earN=(-.5,.4,1.),earF=(.3,.4,1.))),(30,dict(st_,look=(.8,-.5),eye=(1.1,.7),lean=.06,earN=(-.2,.3,1.),earF=(.6,.3,1.))),(40,dict(st_,look=(.8,-.6),mouth='laugh',m=.4,lean=-.06,hF=(70,-130,'fist',.2)))]))
    else: fl(c,FX,y,1.15,1,w,**step(v,[(64,dict(kn,turn=.5,look=(-.3,-.1),eye=(1.25,1.25),pup=.8,earN=(-.05,.0,1.15),earF=(.10,.0,1.12),sy=1.05)),(68,dict(kn,look=(.9,-.1),eye=(1.2,1.2),earN=(.1,.05,1.1),earF=(.5,.1,1.08))),(84,dict(kn,look=(.9,-.1),eye=(1.2,1.2),earN=(-.2,.05,1.12),earF=(.6,.05,1.1),lean=.05)),(106,dict(kn,look=(.9,-.2),mouth='smile',m=.6,earN=(-.3,.4,1.),earF=(.6,.5,1.),lean=.02)),(118,dict(turn=1.,look=(.9,-.2),mouth='smile',m=.6,earN=(-.4,.4,1.),earF=(.5,.5,1.),hF=(92,-40,'rest',0.),hN=(-215,-150,'open',-.3)))]))
    mo(c,640,y+24,1.24,1,w,**step(v,[(0,dict(look=(.2,-.9),tuft=(-.1,.4,1.2))),(64,dict(look=(.9,-.2),tuft=(0.,.0,1.35),eye=(1.25,1.25),up=14.)),(66,dict(look=(.9,-.2),tuft=(0.,.0,1.35),eye=(1.25,1.25))),(104,dict(look=(.9,-.2),tuft=(.3,.3,1.15),hN=(-40,-72),hF=(42,-72))),(112,dict(look=(.9,-.2),tuft=(.1,.3,1.15)))]))
    if v>=94:                                                    # two lamps
        from vrumm2 import eye as veye,VB
        l=step(v,[(94,.8),(98,.45),(102,.06),(122,.06),(128,.0),(136,1.),(138,.06)]);lk=step(v,[(94,(-.8,.2)),(106,(-.85,.35)),(118,(-.95,-.25))]);P=Pen(c,w,None,2);[veye(P,{**VB,'look':lk,'lid':(l,l),'lida':(-.2,-.2) if v<122 else (.05,.05),'pup':1.2},x,y_,r_,i,i==1) for i,(x,y_,r_) in enumerate(((1562,560,64),(1586,430,48)))]
    fr.end()
    for T in(64,72,84):
        if T<=v<T+4: hits(c,1840,500,40,120,(2.6,pi,3.7),9)
    vignette(c,WARM,.5)
    return fr.arr()
def q7b(v):
    """v 0..96. From the empty place, out. The last tooth, very near. Then behind him: tock, tock, tock. Two lamps in the fringe. He steps aside. It's for you"""
    from wall import tassels
    from looks_a import armup
    fr=Frame('#2A1A24');c=fr.c;T=(34,42,56);j=0
    for t in T: j+=step(v-t,[(0,9.),(2,-5.),(4,0.)]) if 0<=v-t<6 else 0
    c.save();c.translate(0,j);c.drawRect(skia.Rect(-10,-40,1930,620),fillp('#332029'));c.drawRect(skia.Rect(-10,610,1930,1120),fillp('#5C4146'));[c.drawPath(topath(np.array([(960+(i-5)*170,610),(960+(i-5)*170+85,610),(960+(i-5)*520+260,1120),(960+(i-5)*520,1120)])),fillp('#543A40')) for i in range(-3,13)]
    # there's the front door
    c.drawPath(topath(np.array([(-40,90),(1010,170),(1010,612),(-40,760)])),fillp('#E3AE66'));[c.drawPath(topath(np.array([(60+i*170,700-22*i),(140+i*170,700-22*i),(700+i*300,1120),(520+i*300,1120)])),fillp('#C98A55',.62)) for i in range(5)]
    kn=[t for t in T if 0<=v-t<6];l=step(v,[(0,1.),(66,.8),(70,.45),(74,.04)]);lk=step(v,[(66,(.7,.1)),(74,(.7,.0)),(84,(.95,-.05))])
    if v>=66: P=Pen(c,9.,None,2);from_=((330.,470.,150.),(640.,452.,112.));from vrumm2 import eye as veye,VB;P.shape([(80,700),(120,560),(330,500),(640,480),(860,560),(900,690)],EN);[veye(P,{**VB,'look':lk,'lid':(l,l),'lida':(-.1,-.1),'pup':1.15 if v<84 else 1.4},x,y,r,i,i==1) for i,(x,y,r) in enumerate(from_)]
    o=step(v,[(0,0.),(66,110.),(70,250.),(72,350.),(74,320.)]);P=Pen(c,9.,None,3);n=8
    for i in range(n):
        x=-40+131*(i+.5);y0=94+76*(x+40)/1050;yt=700-96*(x+40)/1050+14*sin(i*1.7);d=x-480;sw=(1 if d>0 else -1)*o*math.exp(-(d/520.)**2)+(14*(-1)**(v//2) if kn else 0);P.shape([(x-68,y0-4,0),(x+68,y0+4,0),(x+60+sw*.5,y0+(yt-y0)*.6),(x+sw*1.2,yt,0),(x-60+sw*.5,y0+(yt-y0)*.6)],('#7A3A34','#6A302D')[i%2])
    P.shape([(-40,-60,0),(1960,-60,0),(1960,60),(1010,174,0),(-40,96,0)],'#5A2829')
    # him. nearer than anybody has been
    X=step(v,[(0,1180.),(76,1240.),(78,1330.),(80,1400.),(82,1390.)]);s=2.75;Y=1240.
    b=step(v,[(0,dict(turn=.2,look=(-.75,-.75),mouth='smile',m=.5,lean=-.05)),(14,dict(turn=.1,look=(-.55,-.7),mouth='smile',m=.6,lean=.06)),(20,dict(turn=.1,look=(-.1,-.7),eye=(.05,.05),mouth='smile',m=.6,lean=.05)),(23,dict(turn=.0,look=(-.1,-.8),mouth='smile',m=.8,lean=.05)),(34,dict(turn=.0,look=(0.,-.1),mouth='flat',eye=(1.3,1.3),pup=.75,earN=(-.12,.0,1.15),earF=(.12,.0,1.15),sy=1.05)),(38,dict(turn=.6,look=(.9,.0),mouth='flat',eye=(1.2,1.2),earN=(.2,.1,1.1),earF=(.6,.1,1.1))),(56,dict(turn=.6,look=(.9,-.05),mouth='flat',eye=(1.25,1.25),earN=(-.1,.0,1.14),earF=(.4,.0,1.14))),(68,dict(turn=.6,look=(.9,-.15),mouth='smile',m=.4,eye=(1.1,1.1),earN=(-.3,.4,1.),earF=(.6,.5,1.))),(76,dict(turn=.3,look=(-.6,-.6),mouth='smile',m=.6,earN=(-.6,.4,1.),earF=(.5,.4,1.)))])
    fl(c,X,Y,s,-1 if 38<=v<76 else 1,7.,sh=False,**{**dict(eye=(1.05,1.05),hN=(-90,-46,'rest',.2),hF=(92,-46,'rest',-.2),earN=(-.5,.5,1.),earF=(.5,.5,1.),hide='N' if v<14 else ''),**b})
    # the line, seen from behind: we're in his mouth, and it's a nice place
    Q=Pen(c,5.,None,5);ln=lambda L,wd=24.:Q.stroke(cr(L,False),wd,False,(.0,.02),col='#DCCFE6',a=.95);U=lambda x:(x,250-.030*(x-200)+18*sin(x*.003));z=step(v,[(0,.30),(2,.55),(4,1.),(6,1.45),(8,2.)]);ln([U(x) for x in(2000,1500,1000,600,330)]);ln([(330,U(330)[1]),(250,330),(236,520),(300,760),(560,960),(1000,1034),(1500,1050),(2000,1030)])
    for x in(1780,1430,1080): ln([(x-104,U(x-104)[1]+6),(x,U(x)[1]+190,0),(x+104,U(x+104)[1]+6)],20.)
    x=730.;A,B_,C_=(x+104,U(x+104)[1]+6),(x,U(x)[1]+190),(x-104,U(x-104)[1]+6);pt=(A[0]+(B_[0]-A[0])*min(1,z),A[1]+(B_[1]-A[1])*min(1,z)) if z<=1 else (B_[0]+(C_[0]-B_[0])*(z-1),B_[1]+(C_[1]-B_[1])*(z-1));ln([A,pt] if z<=1 else [A,(*B_,0),pt],20.)
    if v<14: hx,hy=(pt[0]+34,pt[1]+60) if v<10 else (980,820);Pk=Pen(c,8.);Pk.shape([(hx-46,hy-56,0),(hx-20,hy-76,0),(hx+40,hy,0),(hx+4,hy+26,0)],'#F1ECF4');armup(c,(1010,1010),(hx+44,hy+40),2.0,8.,'fist',-.3)
    c.restore()
    for t in T:
        if 0<=v-t<4: hits(c,470,330,150,250,(-2.7,-2.,-1.2,-.5),13)
    vignette(c,WARM,.6);return fr.arr()
def q8(v):
    """v 0..74. One lamp, as near as it gets. What's drawn on the wall is in it. He looks at that for a while. Then the light goes out"""
    fr=Frame('#4A2A2E');c=fr.c
    for i in range(12): x=-80+i*190;c.drawPath(topath(np.array([(x,-20),(x+150,-20),(x+138,1100),(x+12,1100)])),fillp(('#7A3532','#6C2E2D')[i%2]))
    X,Y,r=940,560,430;o,low,pu=step(v,[(0,(.92,0.,(-.30,.10,1.,.80))),(10,(1.,0.,(-.22,.04,1.,.95))),(12,(1.,0.,(-.22,.04,1.,1.12))),(26,(.80,.0,(-.22,.10,1.,1.12))),(32,(.72,.24,(-.22,.10,1.,1.14))),(54,(.40,.24,(-.22,.12,1.,1.14))),(56,(.03,.0,(-.22,.16,1.,1.1)))])
    c.save();c.translate(X+r*1.02,Y-r*.98);c.restore();lamps(c,[(X+640,Y-60,300,o,low,[pu])],14.);lamps(c,[(X,Y,r,o,low,[pu])],16.)
    if o>.1:                                                     # the wall, bent, small, the wrong way round
        c.save();p=topath(np.array(ellp(X,Y,r*.96,r*.96,60)));c.clipPath(p,doAntiAlias=True);t=Y-r+2*r*(1-o);b_=Y+r-2*r*low;q=[(X-r*1.3,t+r*.06),(X,t-r*.08),(X+r*1.3,t+r*.06),(X+r*1.3,b_+r*.06),(X,b_-(r*.30 if low>0 else -r*.3)),(X-r*1.3,b_+r*.06)];c.clipPath(topath(np.vstack([cr(q[:3],False,10),cr(q[3:],False,10)])),doAntiAlias=True)
        W=cr([(X+16,Y-236),(X+190,Y-250),(X+350,Y-180),(X+404,Y+10),(X+350,Y+176),(X+190,Y+216),(X+26,Y+196),(X+56,Y-10)],True);c.drawPath(topath(W),fillp('#4B3149',.92));c.save();c.clipPath(topath(W),doAntiAlias=True);c.translate(X+228,Y-16);c.rotate(4);c.scale(-.45,.45);c.translate(-860,-600);chalkface(c,5);c.restore();c.restore()
        P=Pen(c,5.);fx=X+92;fy=Y+150;[P.shape([(fx+g*10-9,fy-54),(fx+g*26,fy-104,0),(fx+g*10+11,fy-50)],FU) for g in(-1,1)];P.shape(ell(fx,fy-24,34,34,n=16),FU);P.shape(ell(X+300,Y+142,15,15,n=12),FU)
    n=step(v,[(0,0.),(62,.35),(64,.7),(66,1.)]);n>0 and c.drawRect(skia.Rect(-10,-10,1930,1090),fillp('#0E080D',n));vignette(c,WARM,.55);return fr.arr()
SHOTS=[('q0',44),('q1',50),('q2',56),('q3',30),('q3b',58),('q4',112),('q5',114),('q5b',72),('q6',88),('q7',46),('q7b',96),('q8',74)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
