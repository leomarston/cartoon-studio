"""Episode 1, "The Button", 1:15 to 1:55: the chase, and the button rolls. Twelve shots, by B.
The new joke: the plank that talks. It creaks, and in half a second there is nothing in the room but a vacuum cleaner and some lint."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from shots3 import *
from light import lump as lump_,PARK,LE
import night,human as HU,morning as MO
BS,BY=1.15,962                                               # his size and his line, as in the morning
_R=lambda k:House([(-90000,WARM)],[(k,-1150,690,1.),('lamp',160,690,1.1),('pot',2420,730,1.),('sofa',3150,716,1.05),('shelf',4900,700,1.)],MO.LGT,[])
KINDS['gap2']=(lambda b,z:MO.gapdoor(b,z,.62),(-50,-1510,660,40))
HD,HGAP,HGAP2=_R('closet'),MO.HM,_R('gap2')                  # the door: open for good, a hand's width, half
BT=19.                                                       # his button
KB=dict(btn=BT)
def cuts(t,L):
    """hard cuts: [(from frame, camera at its start, camera at its end)]"""
    for i,q in enumerate(L):
        e=L[i+1][0] if i+1<len(L) else q[0]+60
        if t<e or i+1==len(L): u=min(1.,(t-q[0])/float(e-q[0]));return tuple(a+(b-a)*u for a,b in zip(q[1],q[2]))
def shake(cam,t,a): k=shk(t,a);return (cam[0]+k[0],cam[1]+k[1],cam[2])
PX=1420.                                                     # the plank that talks
def plank(c,cam,dip=0.):
    f=lambda X,y:cam[0]+(X-cam[0])*dk(y);MO.plankd(c,cam,max(0.,min(1.,dip)));P=Pen(c,3.6);a,b=PX-60,PX+110
    if dip>.05: [P.line([(f(q,y),y),(f(q+s_*26,y-10),y-14),(f(q+s_*46,y-16),y-34)],4.,(.1,.5),'#FFF4DC') for q,y,s_ in((a-10,880,-1),(b+10,880,1),(a-14,960,-1),(b+14,960,1))]
def dbeg(cam,dip=0.,house=None): fr=Frame();fr.world(cam);(house or HD).back(fr.c,cam);plank(fr.c,cam,dip);return fr,fr.c
def crumbck(c,x,y,r=90.,rot=0.): c.save();c.translate(x,y);c.rotate(math.degrees(rot));HU.crumb(c,0,-40*r/62.,r/62.);c.restore()
def dend(fr,cam,t,a=.6): HD.air(fr.c,cam,t,a);fr.end();vignette(fr.c,WARM,.5);return fr.arr()
def fb(c,x,y=BY,s=BS,flip=1,t=0,sh=True,w=LW,**k): sh and shadow(c,x-6*flip,y+2,150*s/1.3*(1-.3*min(1,k.get('up',0)/80.)),17*s/1.3,a=.42);return fluff(c,x,y,s,w,flip,seed=(t//3)%4,**{**KB,**k})
def mon(c,x,y=VY,s=VS,flip=1,t=0,sh=True,up=0.,w=LW,**k): sh and shadow(c,x+30*flip,y+2,250*s/VS*(1-.25*min(1,up/90.)),20*s/VS,a=.45);return vac(c,x,y-up,s,w,flip,seed=(t//3)%4,**{**dict(plug=False,tail=TAILR),**k})
def tipm(x,y,s,k,flip=1,u=290,v=23): q=tip(0,y,s,k,u,v);return x+flip*q[0],q[1]
def up_cookie(c,x,y,s,t,up=0.,flip=1,dx=0.,dy=0.,r=90): crumbck(c,x+flip*(46+4*sin(t))*s+dx,y-up*s-(262*s+28*s/BS)+dy,r*s/BS,.06*sin(t)*flip)
def runner(c,x,y,t,s=BS,flip=1,w=LW,**o):
    b={**runpose(t),**o};up_cookie(c,x,y,s,t,b['up'],flip);fb(c,x,y,s,flip,t,w=w,**b)
    for i in range(5): yy=y-(50+66*i)*s/1.3;L=(150+130*hs(i,t//2))*s/1.3;x0=x-flip*(170+70*hs(i,t//2+4))*s/1.3;dash(c,x0-flip*L,yy,x0,yy,5+4*hs(i,2),a=.55)
def gallop(t,ph=0.):
    """the beast at full speed"""
    g=t/8.*pi+ph;br=sin(g*2);return dict(hd='side',hx=290+22*sin(g),hy=-165-28*abs(sin(g+.5)),hr=.02+.12*sin(g*2+.4),jaw=.12+.95*abs(sin(g+.6)),lid=(.26,.26),lida=(.34,.34),look=(.8,.1),snarl=1.,bag=1.0+.16*br,bagsway=.20+.12*br,pole=.48+.12*br,lean=.16,wheel=t*1.5,sx=1+.05*br,sy=1-.05*br,rotb=.05*sin(g*2),roll=t*.12,tail=[(-540,-430-30*sin(g)),(-760,-330+50*sin(g+1)),(-1040,-250-40*sin(g+2)),(-1500,-160)]),abs(sin(g))*34
def sweat(c,x,y,t,s=1.,flip=1,n=3):
    for i in range(n):
        e=int(t/4)*4-i*4;u=(t-e)/12.;z=hs(e,1)
        if u<1: drop(c,x-flip*(40+90*u+40*z)*s,y-(300+90*z+90*u-260*u*u)*s,.9*s*(1-u*.5),-flip*(1.2-1.2*u))
def lint(c,x,y,s,w=LW,u=1.,cook=True,capx=-176,earup=0.,peek=0.,look=(0,0),t=0):
    """nothing here but dust. And a cookie, but that's always there"""
    LE[:]=[.95+.45*(1-earup)-1.05*earup+.04*sin(t*.3)*earup,.12+.2*earup];cook and crumbck(c,x+22*s,y-122*s,80*s/BS,.18)
    shadow(c,x,y+2,170*s/1.3*1.2,15,a=.42);lump_(c,x,y,s,w,u,peek,look);LE[:]=[]
    P=Pen(c,3.6);r=BT*s;bx_,by_=x-46*s,y-42*s;P.shape(ellp(bx_,by_,r,r*.92,16),'#C9A24A',w*.7);P.stroke(cr(ellp(bx_,by_,r*.7,r*.64,14),True),w*.45,True,col='#8E6528');[P.fill(ellp(bx_+q,by_+q*.6,3.4*s,3.4*s,8),INK) for q in(-5*s,5*s)]
    if capx:
        X,Y=x+capx*s,y-2;n=9;z=[]
        for i in range(n+1):
            a=pi-pi*i/n;z.append((X+41*s*cos(a),Y-6*s+10*s*sin(a),0))
            if i<n: a=pi-pi*(i+.5)/n;z.append((X+43*s*cos(a),Y-2*s+11*s*sin(a)))
        P.shape([(X-31*s,Y-25*s),(X-40*s,Y-12*s)]+z+[(X+40*s,Y-12*s),(X+31*s,Y-25*s),(X+16*s,Y-32*s),(X-16*s,Y-32*s)],CA,w*.9);P.shape(ellp(X,Y-25*s,29*s,8*s),CAL,w*.6)
# ------------------------------------------------------------------ 1: caught
def c1(t):
    """he stands with one foot in the air. The closet opens. He tips his cap"""
    cam=cuts(t,[(0,(1040,590,.86),(1060,594,.90)),(38,(1300,660,1.40),(1310,662,1.46)),(66,(1180,600,1.00),(1200,600,1.02))]);cam=shake(cam,t,9*math.exp(-(t-66)*.12) if t>=66 else 0);CR_=48
    dip=max(0.,math.exp(-(t-CR_)*.35)*cos((t-CR_)*1.1)) if t>=CR_ else 0.;fr,c=dbeg(cam,dip,HGAP if t<6 else HGAP2 if t<9 else HD);x,y=1490.,BY
    if t<8: MO.gaplamps(c,cam,(1,1),(.85,.05),lid=(.18,.18))
    # it comes out of the dark
    u=ez('in',(t-8)/26.);yg=700+205*u;q=dk(yg)/dk(VY);Xw=-850+(870+850)*u;X=cam[0]+(Xw-cam[0])*q if t<34 else 870.;k,hop=gallop(t)
    if t>=8:
        if t>=32:
            z=math.exp(-(t-32)*.28);H=KF(t,[(32,(290,-190,.05)),(36,(176,-262,.10),'out'),(66,(182,-268,.12)),(68,(150,-300,-.06),'out'),(70,(250,-262,.10),'in'),(90,(256,-262,.10))]);k=dict(hd='34',hx=H[0],hy=H[1]+3*sin(t*.4),hr=H[2],jaw=KF(t,[(32,.8),(37,.20),(66,.14),(68,.05),(70,1.1,'in'),(90,1.0)]),lid=(.22,.22),lida=(.28,.28),look=(.75,.10),snarl=1.,bag=1.05+.1*sin(t*.4),pole=-.25*z+.1,lean=.10*z+.04,tail=TAILR,roll=t*.12,wheel=2.);hop=0
            if 48<=t<56: k.update(look=(.62,.9),lid=(.30,.30),lida=(.05,.05))                                  # both look at the plank
            if 56<=t<66: k.update(look=(.75,.05),lid=(.20,.20),lida=(-.10,-.10) if t<63 else (.1,.1),jaw=.06)    # it doesn't know that one: a greeting
        mon(c,X,yg if t<34 else VY,VS*(q if t<34 else 1.),1,t,up=hop*q,w=LW*max(.8,q),**k)
        if t<34 and t>10: [puff(c,X-120*q-40*i,yg-10,46*q,((t+i*3)%9)/9.,i+t//9) for i in range(2)]
    b=dict(mouth='grit',hN=(-78,-226,'flat',-.9),hF=(96,-230,'flat',.9),eN=-.5,eF=.5,earN=(-.10,.0,1.14),earF=(.10,.0,1.14),eye=(1.05,1.05),pup=.7,look=(-.98,-.05),fN=(-46,-44,-.25),fF=(44,0,0.),lean=.10+.010*sin(t*.9),sy=1.04)
    if t>=12: b['earN']=KF(t,[(12,(-.10,.0,1.14)),(18,(-1.0,-.5,1.05),'io')]);b['earF']=KF(t,[(12,(.10,.0,1.14)),(18,(.85,.6,1.05),'io')])
    if t>=34: b['look']=(-.92,-.35);b['brow']=(.2,.2);b['browa']=(-.3,.25);b['mouth']='wobble'
    if t>=42: f=KF(t,[(42,1.),(CR_,0.,'in')]);b['fN']=(-30-16*f,-44*f,-.25*f);b['lean']=.10*f        # very slowly, the foot
    if CR_<=t<56: b.update(look=(-.2,.95),mouth='grit',eye=(1.1,1.1),earN=(-1.2,-.8,1.),earF=(1.1,.9,1.))
    if 56<=t<66:                                             # one paw off the cookie, two fingers at the cap
        a=KF(t,[(56,(-78,-226,0.)),(59,(-52,-226,.5),'out'),(61,(-58,-254,.3)),(65,(-54,-230,.5))]);cp=KF(t,[(58,0.),(61,-26.,'out'),(65,-2.)]);b.update(over='',eN=-1.1,hN=(a[0]+6,a[1]+10,'fist',a[2]),cap=(-6,cp,-.22 if cp<-6 else 0.),mouth='smile',look=(-.85,-.30),eye=(1.,1.),lid=(.12,.12),earN=(-.5,.5,1.),earF=(.4,.4,1.),bend=-.05)
    ck=(0.,0.)
    if t>=66:
        j=1 if t%2 else -1;z=KF(t,[(68,0.),(71,1.,'out')]);b.update(mouth='scream' if t>=69 else 'flat',m=1.1,eye=(1.2,1.18),pup=.45,look=(-.9,-.3),earN=(.55+.9*z,.5,1.12),earF=(1.0+.5*z,.4,1.12),lean=.10*z,bend=.18*z,sway=2*z+.5*j,fN=(-26,0,0.),hN=(-34,-262,'open',0.),hF=(128,-258,'open',0.),eN=-.7,eF=.7,over='n',sy=1.)
        if t>=78: r=runpose(t);r.update(legs=False,up=60+6*sin(t*2.6),lean=-.16,bend=-.18);b=r
    if t<82 or True:
        xx=x if t<84 else x+60*(t-84)**1.35;up=b.get('up',0.);crumbck(c,xx+8,y-up*BS-262*BS*b.get('sy',1.)-22) if t<69 else up_cookie(c,xx,y,BS,t,up)
        if t>=78 and t<84: shadow(c,xx,y+2,150,17,a=.4);feetwheel(c,xx+8,y+4,1.30,t);fb(c,xx,y,t=t,sh=False,**b);[puff(c,x-110-40*i-10*(t%3),y-8,42+10*hs(i,t//2),((t+i*2)%7)/7.,i+t//7) for i in range(3)]
        else: fb(c,xx,y,t=t,**b)
        if t>=84: [puff(c,1430+60*i,y-16-14*(i%2),62,(t-83+i)/12.,i) for i in range(4)]
    if t<48 and t>14: sweat(c,x,y,t,1.1)
    if t>=70: lx,ly=tipm(X,VY,VS,k,1,230,80);[dash(c,lx+20+40*i,ly-90+46*i+8*sin(t*2+i),lx+150+60*i,ly-110+46*i+8*sin(t*2+i),7) for i in range(5)]
    return dend(fr,cam,t)
# ------------------------------------------------------------------ 2: to the sofa and back
def c2(t):
    """he turns on the spot. The other one doesn't"""
    x=KF(t,[(0,1560.),(25,3060.,'lin'),(33,3300.,'out'),(37,3300.)]) if t<37 else 3300-8*(t-37)**1.6 if t<43 else 3300-8*6**1.6-62*(t-43)
    X=KF(t,[(0,620.),(26,2140.,'lin'),(42,3290.,'lin'),(47,3520.,'out'),(51,3500.),(56,3300.,'in'),(72,2200.,'lin')]);IM=46
    cam=(KF(t,[(0,1700.),(24,2900.,'lin'),(34,3130.,'out')]),600,KF(t,[(0,1.02),(24,1.02),(34,.93,'io')]));cam=shake(cam,t,22*math.exp(-(t-IM)*.25) if t>=IM else 4 if t<26 else 0);fr,c=dbeg(cam)
    k,hop=gallop(t);fl=1
    if 26<=t<IM: k.update(jaw=.9,look=(.4,.8) if t>36 else (.8,.1),lid=(.1,.1) if t>38 else (.26,.26),lida=(-.2,-.2) if t>38 else (.34,.34),pole=.5+.3*(t>38));hop*=.5
    if t>=IM:
        z=math.exp(-(t-IM)*.30);hop=0;k.update(hd='34',hx=300-90*z*(t<51),hy=-250,hr=-.05,jaw=.05,lid=(.0,.0),lida=(0,0),pup=.35,look=(.0,.0),sx=1-.22*z,sy=1+.16*z,pole=1.1*z,bag=1.4-.4*z,lean=.05)
        if t>=51: fl=-1 if t>=55 else 1;k2,hop=gallop(t);k=k2 if t>=57 else {**k,'jaw':.4,'lid':(.3,.3),'lida':(.4,.4)};hop=60*sin(pi*(t-51)/8.) if t<59 else hop
    b=None
    if 25<=t<37:                                             # heels in
        s_=ez('out',(t-25)/8.);b=dict(mouth='grit',eye=(1.15,1.12),pup=.6,look=(.9,.0) if t<31 else (-.9,0.),hN=(-34,-262,'open',0.),hF=(128,-258,'open',0.),eN=-.7,eF=.7,over='n',lean=-.34*(1-.6*max(0,(t-31)/6.)),bend=-.20,fN=(70,-8,-.45),fF=(120,-8,-.45),earN=(-.1+.9*s_,.7,1.1),earF=(.5+.7*s_,.7,1.1),sy=.92,sx=1.06)
    duck=37<=t<47
    t>=IM and fringe(c,cam,3150,.9*math.exp(-(t-IM)*.09)*sin((t-IM)*.8),t)
    d1=lambda:mon(c,X,VY,VS,fl,t,up=max(0,hop),**k)
    def d2():
        if b: up_cookie(c,x,BY,BS,t);fb(c,x,BY,t=t,**b);[puff(c,x+90+20*i,BY-10,44,((t-25)*.5+i)%7/7.,i) for i in range(3)]
        elif t<25: runner(c,x,BY-4,t)
        else: q=1. if duck else 0.;o=dict(sy=.72,sx=1.16,look=(.7,-.8)) if duck else {};runner(c,x,BY+(16 if duck else 0),t,flip=-1,**o)
    d1();d2()
    if t<26 or t>=59:
        for i in range(4):
            e=t-(t%3)-i*3;u=(t-e)/13.
            if e>0: xe=KF(e,[(0,620.),(26,2140.,'lin')]) if t<26 else X+60*i;puff(c,xe-(130+20*hs(e,1))*fl,908,48+18*hs(e,2),u,e)
    if IM<=t<IM+3: burst(c,3830,560,[150,120,70][t-IM],11,.5,t,'#F3E6C8',5.,2)
    if t>=IM: [puff(c,3700+70*i,700-46*(i%2),70,(t-IM-i*.5)/13.,i,rise=1.) for i in range(4)]
    return dend(fr,cam,t)
def fringe(c,cam,X,wind,t,who=None,part=0.,at=128.):
    """the fringe of the sofa, alive. wind -1 streams to the left, who() is drawn behind it, in the dark"""
    d=dk(716.);q=d*1.05;x=cam[0]+(X-cam[0])*d;c.save();c.translate(x,716);c.scale(q,q);c.drawRect(skia.Rect(6,-190,1534,-14),fillp(WARM.deep));c.restore();who and who();c.save();c.translate(x,716);c.scale(q,q);P=Pen(c,3.4)
    for i in range(38):
        Z=14+i*40;g_=(Z+16-at)/70.;f=(part*(1 if g_>0 else -1)*1.15*math.exp(-.5*g_*g_) if part else 0.)+wind*(1.+.22*sin(t*1.7+i*1.3))*(1-.012*i if wind<0 else 1.);a=min(1.25,abs(f)*1.15)*(1 if f>0 else -1);L=108;ex,ey=Z+16+sin(a)*L,-166+cos(a)*L;nx,ny=cos(a),-sin(a);sw=6*sin(t*1.9+i)*min(1,abs(wind))
        P.shape([(Z,-170,0),(Z+32,-170,0),(Z+16+(ex-Z-16)*.6+nx*11,-166+(ey+166)*.6+ny*11+sw),(ex,ey+sw,0),(Z+16+(ex-Z-16)*.6-nx*11,-166+(ey+166)*.6-ny*11+sw)],('#C9893F','#B77835')[i%2],3.2)
    P.shape([(0,-198,0),(1540,-198,0),(1540,-156,0),(0,-156,0)],'#6F2D30',3.4);c.restore()
# ------------------------------------------------------------------ 3: creak
CAM3=(1600,600,.88)
ML,MX3=1440.,2210.
def c3(t):
    """in full flight onto the plank that talks. Half a second. Then slippers"""
    T=20;P_=32;S0=46;cam=CAM3;dip=math.exp(-(t-T)*.22)*cos((t-T)*.9) if t>=T else 0.
    v=33.;sx_=120+v*(t-S0);st=(t-S0)*v/(HU.STRIDE*1.12)+.42;TS=S0+26;dip=dip if t<TS else math.exp(-(t-TS)*.2)*cos((t-TS)*.8);cam=shake(cam,t,10*math.exp(-(t-T)*.4) if T<=t<T+8 else 0);fr,c=dbeg(cam,max(0.,dip))
    x=2680-62*t if t<T else ML;X=x+800 if t<T else KF(t,[(T,2240.),(T+4,MX3,'out')])
    k,hop=gallop(t)
    if S0<=t<S0+100: c.save();HU.slippers(c,sx_,858,1.12,st,w=4.6);c.restore()                              # behind them, he doesn't look
    if t<P_:
        if t>=T:                                             # frozen, exactly as they were
            j=(1 if t%2 else -1)*max(0,2-(t-T)*.4);k,_=gallop(T-1);k.update(jaw=.55,lid=(.02,.02),lida=(-.1,-.1),pup=.35,look=(.1,.92) if t<T+6 else (.75,-.75),bag=1.25,hx=k['hx']+j);hop=18
        mon(c,X,VY,VS,-1,t if t<T else 0,up=hop,**k)
        if t<T: runner(c,x,BY,t,flip=-1)
        else: b=runpose(T-1);j=(1 if t%2 else -1)*max(0,2-(t-T)*.4);b.update(eye=(1.25,1.25),pup=.35,look=(.15,.95) if t<T+6 else (.8,-.7),mouth='grit',fN=(-30,-2,0.),fF=(70,-60,-.4),earN=(-.25,-.2,1.2),earF=(.2,.2,1.2),up=0);up_cookie(c,x+j,BY,BS,0,0,-1);fb(c,x+j,BY,flip=-1,**b)
        if T<=t<T+9:
            for i in range(3): r=46+34*i+13*(t-T);Pen(c,4.).stroke(np.array([(ML+cos(a)*r*1.9,BY+8+sin(a)*r*.32) for a in np.linspace(-.5,.5,8)]),6.*(1-(t-T)/9.)+.6,False,(.4,.4),col='#FFF4DC');Pen(c,4.).stroke(np.array([(ML-cos(a)*r*1.9,BY+8+sin(a)*r*.32) for a in np.linspace(-.5,.5,8)]),6.*(1-(t-T)/9.)+.6,False,(.4,.4),col='#FFF4DC')
    else:
        d=t-P_;u=min(1.,d/3.);z=math.exp(-d*.42)*cos(d*1.3);pk=dict(PARK);pk.update(pole=.25*z,bagsway=.25*z,hr=-.04*z,sy=1-.07*z,bag=.32+.5*max(0,1-d/5.),tail=TAILR)
        if d<3: pk.update(hx=290+(78-290)*u,hy=-180+(180-66)*u,jaw=.3*(1-u),lamp=1. if d<2 else 0.)
        PK=(S0+46,S0+66)                                     # one lamp, a slit, follows the slippers
        if PK[0]<=t<PK[1]: l=KF(t,[(PK[0],1.),(PK[0]+4,.70),(PK[1]-5,.70),(PK[1],1.)]);pk.update(lamp=1.,lid=(l,1.),look=KF(t,[(PK[0],(.6,.3)),(PK[1],(-.8,.3))]),pup=.8)
        mon(c,MX3,VY,VS,-1,0,**pk);e=KF(t,[(S0+4,0.),(S0+9,1.,'back'),(S0+20,1.),(S0+25,-.06,'in'),(S0+28,0.)])
        if d<2: fb(c,ML,BY,flip=-1,sy=.55,sx=1.25,eye=(.05,.05),mouth='flat',earN=(-1.4,-.5,1.),earF=(1.4,.5,1.),up=0)
        lint(c,ML,BY,BS,u=1+.22*z if d>=2 else .7,earup=max(0,e),t=t) if d>=2 else None
        if d<16: puff(c,ML,BY-40,110,(d+1)/16.,4);puff(c,MX3-120,VY-30,90,(d+1)/14.,7)
    if TS<=t<TS+8: [Pen(c,4.).stroke(np.array([(ML+sg*cos(a)*r*1.9,880+sin(a)*r*.3) for a in np.linspace(-.5,.5,8)]),5.*(1-(t-TS)/8.)+.6,False,(.4,.4),col='#FFF4DC') for sg in(-1,1) for r in(60+11*(t-TS),96+11*(t-TS))]
    return dend(fr,cam,t)
# ------------------------------------------------------------------ 4: after you
def tiptoe(t,T0,n,per):
    """n careful steps: how far (0..1), how high, which foot"""
    u=max(0.,min(n-1e-6,(t-T0)/float(per)));i=int(u);f=u-i;return (i+ez('io',min(1.,f/.7)))/n,sin(pi*min(1.,f/.7)) if 0<u<n-1e-5 else 0.,i%2,f
def c4(t):
    """nobody wants to wake him. They pass each other on tiptoe, with a nod"""
    cam=CAM3 if t<74 else (KF(t,[(74,1600.),(84,1760.,'io'),(104,2300.,'in')]),600,KF(t,[(74,.88),(84,.98,'io')]));cam=shake(cam,t,8 if 82<=t<90 else 0);fr,c=dbeg(cam);N0=22;n=5;per=8
    # it
    d,h,_,f=tiptoe(t,N0,n,per);X=MX3-1010*d;fl=-1;k=dict(hd='34',hx=150,hy=-300,hr=.10,jaw=.04,lid=(.30,.30),lida=(-.05,-.05),look=(.1,.9),snarl=0.,bag=1.15,pole=-.15,lean=-.04,tail=[(-380,-470),(-520,-440+20*sin(t*.5)),(-700,-460),(-1500,-380)],wheel=-X/60.,roll=0.)
    if t<N0:
        o=KF(t,[(2,1.),(6,.72),(9,.72),(12,.0,'out')]);u=ez('io',(t-10)/9.);k.update(hx=78+72*u,hy=-66-234*u,hr=.10*u,lamp=0. if t<2 else 1.,lid=(o,1.) if t<10 else (o,o),lida=(0,0),look=(-.8,.2) if t<18 else (.0,.95),bag=.32+.83*u,pole=-.15*u,jaw=.04*u,tail=TAILR if t<12 else k['tail'])
    ang=.11*(h>0) if t<N0+n*per else 0.
    if 34<=t<48: a=math.sin(pi*(t-34)/14.);k.update(look=(.35,.95),hr=.10+.22*a,hy=-300+26*a,lid=(.30+.5*a,.30+.5*a))      # after you
    if t>=62: k.update(look=(.6,.1),lid=(.0,.0) if t>=68 else (.3,.3),pup=.4 if t>=68 else 1.,lida=(-.15,-.15) if t>=68 else (0,0))
    if t>=72:
        fl=1 if t>=74 else -1;z=KF(t,[(72,0.),(74,1.),(77,0.)]);k.update(sx=1-.35*z,look=(.8,.1),lid=(.02,.02),pup=.4,tail=TAILR)
        if t>=80: H=KF(t,[(80,(110,-330,-.06)),(83,(270,-250,.10),'in'),(90,(276,-240,.08))]);k.update(hx=H[0],hy=H[1],hr=H[2],jaw=KF(t,[(80,.05),(83,1.15,'in')]),snarl=1.,lid=(.24,.24),lida=(.32,.32),pup=.8,bag=1.3)
    hop=0;Xm=X
    if t>=88: k,hop=gallop(t);Xm=X+2.2*(t-88)**2+10*(t-88)
    # he
    d2,h2,ft,f2=tiptoe(t,N0+3,n,per);x=ML+880*d2;fb_=dict(hN=(-34,-262,'open',0.),hF=(128,-258,'open',0.),eN=-.7,eF=.7,over='n',mouth='flat',look=(.3,.75),eye=(1.,1.),lean=.04,bend=.06,earN=(-1.05,-.8,1.),earF=(.95,.8,1.));a=42*h2;fb_['fN']=(-26+40*(1-2*f2)*(ft==1),-a*(ft==1),-.25*h2*(ft==1));fb_['fF']=(44+40*(1-2*f2)*(ft==0)*0,-a*(ft==0)-3,-.25*h2*(ft==0));fb_['sy']=1+.10*h2;fb_['sx']=1-.06*h2;flp=1
    mb=lambda:mon(c,Xm,VY,VS,fl,t//2*2 if t<72 else t,up=hop,rotb=k.pop('rotb',0.)+ang*(-1 if fl<0 else 1)*-1,**k)
    mb()
    if t<N0-8: e=KF(t,[(3,0.),(7,1.,'back')]);lint(c,ML,BY,BS,earup=e,peek=KF(t,[(7,0.),(10,1.)]),look=(.6,-.2),t=t)
    else:
        if t<N0: z=KF(t,[(14,0.),(17,1.15,'out'),(20,1.)]);fb_.update(sy=.5+.5*z,sx=1.25-.25*z,look=(.9,-.2) if t<19 else (-.1,.95),earN=(-1.3+.8*z,-.4,1.),earF=(1.3-.9*z,.4,1.),mouth='flat',fN=(-26,0,0.),fF=(44,-3,0.));t<17 and puff(c,x,BY-60,90,(t-13)/9.,3)
        if 36<=t<50: a=sin(pi*(t-36)/14.);fb_.update(bend=.06+.20*a,look=(.0,-.85) if a<.5 else (.1,-.2),mouth='smile',lid=(.3*a,.3*a))
        if 65<=t<72: fb_.update(look=(.05,.05),eye=(1.05,1.05),pup=.7 if t<68 else .4,mouth='flat',earN=(-.3,-.1,1.1),earF=(.25,.1,1.1))
        if t>=72: flp=-1 if t<84 else 1;fb_.update(look=(.9,-.1),eye=(1.2,1.2),pup=.38,mouth='flat' if t<83 else 'scream',m=1.1,earN=(-.3,-.1,1.25),earF=(.2,.1,1.25),sy=KF(t,[(72,.8),(74,1.10,'out'),(77,1.)]),sx=KF(t,[(72,1.1),(74,.93),(77,1.)]),fN=(-26,0,0.),fF=(44,-3,0.),lean=0.,bend=0.)
        if t>=84:
            xx=x+30*(t-84)+3.4*(t-84)**1.7;runner(c,xx,BY,t);[puff(c,x-60+60*i,BY-16-14*(i%2),60,(t-84+i)/12.,i) for i in range(3)]
        else: up_cookie(c,x,BY,BS,0,0,flp);fb(c,x,BY,t=t//2*2,flip=flp,**fb_)
    if 83<=t<88: lx,ly=tipm(Xm,VY,VS,k,1,230,80);[dash(c,lx+20+40*i,ly-90+46*i,lx+170+60*i,ly-110+46*i,7) for i in range(5)]
    return dend(fr,cam,t)
# ------------------------------------------------------------------ the button, on its own from here on
SE,CE=.36,.93                                                # how steeply we look at the floor
def button3(c,x,y,r,th=pi/2,ph=1.2,sp=0.,w=4.2,lift=0.):
    """a real disc: th = how upright (pi/2 rolls, 0 lies flat), ph = where it leans or faces, sp = turned around its own middle. (x,y) = where it touches the floor"""
    st,ct,sf,cf=sin(th),cos(th),sin(ph),cos(ph);n=np.array([st*cf,st*sf,ct]);u=np.array([-sf,cf,0.]);v=np.cross(n,u);pr=lambda q:(x+q[0],y-lift-(q[2]*CE)+q[1]*SE)
    if n[1]*CE+n[2]*SE<0: n=-n                                # we always see the face that looks at us
    C0=np.array([0,0,r*st]);T=np.linspace(0,2*pi,20,endpoint=False);R=lambda k,o:[pr(C0+n*o+r*k*(cos(a+sp)*u+sin(a+sp)*v)) for a in T];P=Pen(c,w);th_=r*.13
    A,B=np.array(R(1.,-th_)),np.array(R(1.,th_));import cv2 as _c;H=_c.convexHull(np.vstack([A,B]).astype(np.float32))[:,0,:];X=cr([tuple(q) for q in H],True,3);c.drawPath(topath(X),fillp('#9A7430'));P.stroke(X,w,True)
    F=cr([tuple(q) for q in B],True,4);c.drawPath(topath(F),fillp('#D3A94C'));P.stroke(F,w*.55,True,col='#6E4E1E');P.stroke(cr(R(.72,th_*1.05),True,4),w*.5,True,col='#8E6528')
    for a0 in(0.,pi): m=C0+n*th_*1.1+r*.27*(cos(a0+sp)*u+sin(a0+sp)*v);P.fill([pr(m+r*.13*(cos(a)*u+sin(a)*v)) for a in np.linspace(0,2*pi,9,endpoint=False)],INK)
def bshadow(c,x,y,r,k=1.): shadow(c,x-r*.3,y+2,r*(1.05*k+.15),r*.30,a=.42)
fs=lambda y:BS*dk(y)/dk(962.)
ms=lambda y:VS*dk(y)/dk(905.)
BR_=19*BS
FLAT=dict(sy=.42,sx=1.26,bend=0.,lean=.24,over='',cap=(0,0,0.),hide='')
SX0=3150.
def edge(cam): return cam[0]+(SX0-cam[0])*dk(716.)
MX5,MY5=2490.,800.
# ------------------------------------------------------------------ 5: nearly through
C5=(3050,650,2.05)
MX5B=2430.
def stuck(c,cx,cy,q,t,a,w,**k):
    """he lies on his belly, head to the right; (cx,cy) is the middle of him"""
    c.save();c.translate(cx,cy);c.rotate(math.degrees(a));at=fluff(c,-2*q,110*q,q,w,1,seed=(t//3)%4,**{**KB,**k});c.restore()
def c5(t):
    """he dives for the fringe. The front half is home"""
    cam=(C5[0]+KF(t,[(0,-110.),(14,0.,'io')]),C5[1],KF(t,[(0,1.72),(14,2.05,'io'),(62,2.16)]));cam=shake(cam,t,3. if t>20 else 9*math.exp(-(t-15)*.6) if t>=15 else 0);fr,c=dbeg(cam);e=edge(cam);w=LW*min(1.,1.95/cam[2])
    X=KF(t,[(3,1650.),(16,2390.,'out'),(20,MX5B+26),(24,MX5B)]);k,hop=gallop(t);wd=KF(t,[(16,0.),(22,-1.,'in'),(62,-1.05)])
    if t>=14: u=min(1.,(t-14)/6.);k.update(hx=290,hy=-150+5*sin(t*1.7),hr=-.02+.02*sin(t*2.1),jaw=KF(t,[(14,.5),(20,1.2,'out')])+.04*sin(t*2.7),bag=KF(t,[(14,1.),(22,1.45),(62,1.6)])+.05*sin(t*1.9),bagsway=.05,pole=.2,rotb=-.02,wheel=9.,sx=1.,sy=1.,lid=(.2,.2),lida=(.4,.4),tail=TAILR);hop*=1-u
    Y=720+222*(1-ez('io',t/11.));q=fs(Y);Q=fs(716)*1.12
    def he():
        d=t-11
        if d<0: return
        xx=KF(t,[(11,e-120),(15,e+34,'out'),(18,e+16),(23,e-6,'io'),(30,e+12),(38,e-14),(46,e+4),(54,e-20),(62,e-12)])+(1.6*sin(t*3.1) if t>20 else 0);yy=KF(t,[(11,634.),(13,622.),(15,650.,'in'),(200,650.)]);a=KF(t,[(11,.45),(15,1.36,'out'),(200,1.36)])+(.05*sin(t*.9) if t>18 else 0);kk=t*1.45;st=1 if t>=20 else 0
        # feet: two of them, very busy, his back end round and in the way
        b=dict(mouth='grit',eye=(1.1,1.1),look=(.8,.0),pup=.6,earN=(.25,.2,1.05),earF=(.35,.2,1.05),hN=(-60+20*sin(t*.8),-226,'flat',.2),hF=(104-20*sin(t*.8),-232,'flat',-.2),eN=-.6,eF=.6,fN=(-40-16*cos(kk),14+18*sin(kk),.5*sin(kk)),fF=(40+16*cos(kk),14-18*sin(kk),-.5*sin(kk)),sway=-1.6*st+.6*sin(t*2.),thread=t*.9,sy=1+(.10+.02*sin(t*2.6))*st,sx=1-.05*st)
        cq=KF(t,[(11,(e-40,560.,-.2)),(14,(e+70,690.,1.4),'in'),(19,(e+196,686.,3.6),'out'),(200,(e+196,686.,3.6))]);crumbck(c,cq[0],cq[1],64*fs(714)/BS*1.15,cq[2])       # the cookie goes first
        stuck(c,xx,yy,Q,t,a,w,**b)
    shadow(c,e-20,720,120,12,a=.4) if t>=13 else None
    if t>=9: fringe(c,cam,SX0,wd,t,he if t>=11 else None)
    if t<11: runner(c,e-170-420*(1-t/11.),Y,t,q,w=LW*.9)
    mon(c,X,MY5,ms(MY5),1,t,up=hop*.8,w=w,**k);lx,ly=tipm(X,MY5,ms(MY5),k,1,250,40)
    if t>=17:
        for i in range(10):
            u=((t*.09+i/10.)%1);x0=e-60-(e-80-lx)*u;y0=(588+13*i)*(1-u)+(ly-24+5*i)*u;L=46+60*u;dash(c,x0,y0,x0-L,y0+(ly-y0)*.12,4.4,a=.8*sin(pi*u))
        for i in range(4): u=((t*.05+i*.25+.1)%1);x0=e-70-(e-100-lx)*u;y0=(690-22*i)*(1-u)+ly*u;r=6+4*hs(i,2);Pen(c,2.8).shape([(x0-r*1.4,y0),(x0,y0-r),(x0+r*1.3,y0+r*.2),(x0+r*.2,y0+r)],FU)
        if t<21: puff(c,e-40,704,34,(t-14)/8.,3)
    return dend(fr,cam,t)
# ------------------------------------------------------------------ 6: pop
def c6(t):
    """only one thing holds on outside"""
    PT=46;fr=Frame('#6A4436');c=fr.c;k=shk(t,KF(t,[(0,2.),(PT-1,7.)]) if t<PT else 26*math.exp(-(t-PT)*.5));c.save();z=1+.0016*t;c.translate(960+k[0],540+k[1]);c.scale(z,z);c.translate(-960,-540)
    for i in range(12): c.drawRect(skia.Rect(-100+i*190,-100,-10+i*190,760),fillp('#7B5240'))
    c.drawPath(topath(np.array([(-100,742),(2100,742),(2100,1200),(-100,1200)])),fillp('#8A5638'));Pen(c,5.).stroke(np.array([(-100,742),(2100,742)]),5.,False,col=WARM.line)
    for i in range(16): u=((t*.10+hs(i,3))%1);y=70+960*hs(i,1);x=1250-1500*u;dash(c,x,y,x-220-120*hs(i,2),y+(560-y)*.06,8,a=.7)
    S=5.3;D=(1090.,560.);gx,gy=D[0]+34*S,D[1]+104*S;pull=KF(t,[(0,0.),(8,.4),(26,.8),(PT-1,1.),(PT,0.,'in'),(PT+3,-.25,'out'),(PT+8,0.)]);op=t>=PT
    b=dict(btn=0,mouth='grit' if t<PT+3 else 'o',m=1.,eye=(.05,.05) if t<PT else (1.2,1.15),pup=.5,look=(-.5,.8),earN=(1.2,.3,1.),earF=(1.3,.2,1.),hN=(120,-20,'fist',0.),hF=(200,-60,'fist',0.),thread=t*1.2,sway=-3*pull+sin(t*2.3),lean=-.05*pull,sx=1+.05*pull,hide='c')
    fluff(c,gx,gy,S,8.,1,seed=(t//3)%4,**b);P=Pen(c,8.)
    # what is behind the button: a hole, two threads
    d=KF(t,[(0,0.),(4,0.),(9,86.,'out'),(12,26.,'in'),(18,170.,'out'),(22,112.,'io'),(29,286.,'out'),(33,262.),(PT-1,322.,'lin')]) if t<PT else 322+250*(t-PT);j=(5*sin(t*4.1) if t>14 else 0)*(t<PT);bx_,by_=D[0]-d,D[1]+j-(0 if t<PT else 40*(t-PT));SN=31
    P.fill(ellp(D[0],D[1],62,50),FUD);G='#D9AE57'
    def th(a,bb,snap,sg):
        if snap: u=ez('out',(t-snap)/5.);L=[(a[0],a[1]),(a[0]-70*(1-.4*u),a[1]+10*sg+30*u),(a[0]-60+50*u,a[1]+60*u+20*sin(t*.9)*u),(a[0]-90+110*u,a[1]+110*u+16*sin(t*.9+1)*u)];X=cr(L,False)
        else: m=(a[0]+bb[0])/2,(a[1]+bb[1])/2+(8*sin(t*5.3+sg)*(d>90))+max(0,60-d*.6);X=cr([a,m,bb],False)
        P.stroke(X,15.,False);P.stroke(X,8.5,False,col=G)
    r=19*S;ph=.35+.25*sin(t*.7);h1,h2=(bx_-20,by_-20),(bx_+20,by_+20);a1,a2=(D[0]-6,D[1]-14),(D[0]+4,D[1]+16)
    th(a1,h1,SN if t>=SN else 0,-1);th(a2,h2,PT if t>=PT else 0,1)
    if SN<=t<SN+3: [dash(c,D[0]-d*.5+cos(a)*30,D[1]-20+sin(a)*30,D[0]-d*.5+cos(a)*(80+24*(t-SN)),D[1]-20+sin(a)*(80+24*(t-SN)),9) for a in np.linspace(0,2*pi,7)[:-1]]
    if t>=PT-1 and t<PT+3: burst(c,D[0]-150,D[1],[0,250,330,240][max(0,t-PT+1)],12,.5,t*.3,'#F6D24A' if t!=PT else '#FFF4DC',8.,2)
    if bx_>-300:
        P.shape(ellp(bx_,by_,r,r*.97,18),'#C9A24A',9.);P.stroke(cr(ellp(bx_,by_,r*.72,r*.70,18),True),5.,True,col='#8E6528');a_=.0 if t<PT else .5*(t-PT);[P.fill(ellp(bx_+sg*(27*cos(a_+.8)),by_+sg*(27*sin(a_+.8)),14,14),INK) for sg in(-1,1)];t<PT and [P.stroke(cr([(bx_+sg*19,by_+sg*19),(bx_+sg*8,by_+sg*8)],False),8.,False,col=G) for sg in((1,) if t>=SN else (-1,1))]
    # the fringe, streaming past
    for i in range(6): y=-30+i*52;x0=2010-i*8;L=560+60*sin(t*1.7+i);P.shape([(x0,y-38),(x0-L*.55,y-34+30*sin(t*1.3+i)),(x0-L,y+10+46*sin(t*1.3+i),0),(x0-L*.55,y+34+30*sin(t*1.3+i)),(x0,y+38)],('#C9893F','#B77835')[i%2],7.)
    c.restore();vignette(c,WARM,.6);return fr.arr()
# ------------------------------------------------------------------ 7: it lands on its edge
def peeker(c,cam,t,u,look,cookie_=True,**k):
    """under the sofa, the fringe parted like a curtain. u 0..1 comes to light"""
    e=edge(cam);x=e+128*dk(716)*1.05;q=fs(714)*.98
    def f():
        cookie_ and crumbck(c,e+196,684,64*q/BS*1.15,-.3)
        if u>.02: fluff(c,x+(1-u)*26,716+30*(1-u),q,LW*.86,-1,seed=(t//6)%3,**{**dict(btn=0,mouth='flat',look=look,eye=(1.08*min(1.,.2+u),)*2,pup=.7,sy=.80,sx=1.06,earN=(-1.5,-.3,.95),earF=(1.5,.3,.95),hN=(-92,-34,'rest',.1),hF=(112,-36,'rest',.0),cap=(0,2,0.),thread=t*.05),**k})
    return f
C7=(2930,600,1.18)
def c7(t):
    """home he is. And up there something golden turns"""
    cam=C7;cam=shake(cam,t,10*math.exp(-t*.4));fr,c=dbeg(cam);e=edge(cam);u=KF(t,[(36,0.),(42,1.,'out')]);wd=-1.*math.exp(-t*.16)*cos(t*.75)-.42*KF(t,[(36,0.),(40,1.),(60,1.)])*0
    TL=30;p=lambda t:(KF(t,[(0,e-60),(TL,2470.,'lin'),(38,2400.,'lin'),(44,2352.,'lin'),(64,2140.,'lin')]),650-0 if t<=0 else (650+(934-650)*(t/TL)-600*4*(t/TL)*(1-t/TL) if t<TL else 934-(46*sin(pi*(t-TL)/8.) if t<38 else 14*sin(pi*(t-38)/6.) if t<44 else 0)))
    fringe(c,cam,SX0,wd,t,peeker(c,cam,t,u,(.95,.10) if t<46 else (.95,.25)),u)
    if t<4: streak(c,e-80,e+60,690,34,FU,t)
    if t<14: puff(c,e-20,706,54,t/14.,5)
    bx_,by_=p(t);X=MX5;k=dict(hd='34',hx=250-60*ez('io',t/14.),hy=-190-70*ez('io',t/14.),hr=.02,jaw=1.0 if t<1 else KF(t,[(1,.4),(3,.0,'in'),(8,.12),(60,.10)]),snarl=0.,lid=(.05,.05),lida=(-.1,-.1),pup=.75,bag=1.5-.6*min(1.,t/12.),pole=.1,look=KF(t,[(3,(.7,.2)),(8,(.5,-.9),'io'),(18,(-.6,-.9),'io')]),tail=TAILR)
    if t>=20: v=KF(t,[(20,0.),(25,1.,'out')]);k.update(hd='back',hx=150-70*v,hy=-270-26*v,hr=-.02,nd=-.2,nk=1.2,look=KF(t,[(20,(.2,-.9)),(TL,(.75,.75),'in'),(60,(.90,.45))]),lida=(-.1,-.1),jaw=.12)
    front_=t>=12
    def bt():
        if t>=TL-14: bshadow(c,bx_,937,BR_,max(.4,1-(937-by_)/300.))
        for i in range(1,4):
            if t<TL and t-i*1.2>0: q=p(t-i*1.2);dash(c,bx_,by_-BR_,q[0],q[1]-BR_,7-i*1.5,'#FFE9A8',.8)
        a=t*.9 if t<TL else TL*.9+(2470-bx_)/BR_;button3(c,bx_,by_,BR_*1.12,pi/2 if t>=TL else pi/2+.9*sin(t*.55),1.25 if t>=TL else 1.1+t*.35,a,4.2)
        if TL<=t<TL+4: [dash(c,bx_+cos(q)*34,by_-10+sin(q)*30,bx_+cos(q)*(58+9*(t-TL)),by_-10+sin(q)*(50+9*(t-TL)),6) for q in np.linspace(-pi,0,6)]
        t<TL and t%7<3 and twinkle(c,bx_+12,by_-BR_-14,18,t*.2)
    mon(c,X,MY5,ms(MY5),1,t,w=4.6,**k);bt()
    return dend(fr,cam,t)
# ------------------------------------------------------------------ 8: the only thing that moves
def rollx(t): return 2260-19.5*t+.055*t*t
def c8(t):
    """through the whole room, on its edge"""
    if t>=88: return watch(t-88)
    bx_=rollx(t);cam=(bx_+KF(t,[(0,-96.),(88,34.,'io')]),905,3.9);on=1360<bx_<1530;T0=next(i for i in range(200) if rollx(i)<1530);T1=next(i for i in range(200) if rollx(i)<1360);dip=KF(t,[(T0,0.),(T0+3,.55,'out'),(T1,.55),(T1+4,0.)]);hopb=5*sin(pi*(t-T0)/5.) if T0<=t<T0+5 else 0;fr,c=dbeg(cam,dip);y=946.
    bshadow(c,bx_,y,BR_);[dash(c,bx_+34+30*i,y-14-13*i,bx_+90+48*i,y-14-13*i,3.6,'#FFE9A8',.5) for i in range(3)];lean=.10*sin(t*.16);button3(c,bx_,y,BR_*1.12,pi/2-lean,1.28+.12*sin(t*.11),(2260-bx_)/BR_,3.4,hopb)
    if T0<=t<T0+8: [Pen(c,3.).stroke(np.array([(bx_+sg*cos(a)*r*1.5,y+4+sin(a)*r*.32) for a in np.linspace(-.5,.5,7)]),3.*(1-(t-T0)/8.)+.5,False,(.4,.4),col='#FFF4DC') for sg in(-1,1) for r in(34+4*(t-T0),52+4*(t-T0))]
    lit=1020<bx_-(-200)<2100 and hs(int(t/9),3)>.45
    if lit and t%9<5: twinkle(c,bx_+9,y-BR_*1.9,[4,8,10,7,3][t%9],t*.1,'#FFF1C0',1.2)
    return dend(fr,cam,t)
def watch(t):
    """both of them. Nobody breathes"""
    cam=(2850,610,1.42);fr,c=dbeg(cam);L=KF(t,[(0,(.92,.25)),(12,(.96,.30)),(24,(.55,.80),'io'),(36,(-.25,.92),'io'),(48,(-.70,.80),'io')]);fringe(c,cam,SX0,.0,t,peeker(c,cam,t,1.,L),1.)
    if t<20: k=dict(hd='back',hx=80,hy=-296,hr=-.02,nd=-.2,nk=1.2,look=L)
    else: v=KF(t,[(20,0.),(28,1.,'io')]);k=dict(hd='34',hx=100+20*v,hy=-296+40*v,hr=.0+.14*v,look=(-L[0],L[1]))
    k.update(lid=(.0,.0) if t not in(8,9) else (1.,1.),lida=(-.1,-.1),pup=.75,jaw=.08,bag=.62+.02*sin(t*.2),pole=.05,tail=TAILR,snarl=0.);mon(c,MX5,MY5,ms(MY5),1,0,w=4.6,**k);return dend(fr,cam,t)
# ------------------------------------------------------------------ 9: it lies down
BP=(2930.,968.)
def spin(t,T=30,E=78):
    """a coin that runs out: how upright, where it leans"""
    if t<T: return pi/2-.10,1.25
    u=(t-T)/float(E-T);u=min(1.,u);th=(pi/2-.10)*(1-u)**.62;ph=1.25+ (9*u+16*u**3.2+0*u)*1.6;return th if u<1 else 0.,ph
def c9(t):
    cam=KF(t,[(0,(2880,650,1.22)),(22,(2880,652,1.22)),(48,(2930,932,4.1),'io'),(110,(2932,934,4.3))]);fr,c=dbeg(cam);w_=LW*min(1.,2./cam[2])
    x=KF(t,[(0,2230.),(30,BP[0],'out')]);y=KF(t,[(0,1006.),(30,BP[1],'io')]);L=((x-3180)/760.,.7)
    fringe(c,cam,SX0,0.,t,peeker(c,cam,t,1.,(min(.9,max(.45,-L[0]*1.2)),.75)),1.)
    k=dict(hd='34',hx=120,hy=-256,hr=.14,look=(KF(t,[(0,(-.5,.9)),(30,(.65,.85))])),lid=(.0,.0),lida=(-.1,-.1),pup=.75,jaw=.08,bag=.62,pole=.05,tail=TAILR,snarl=0.);mon(c,MX5,MY5,ms(MY5),1,0,w=4.6,**k)
    th,ph=spin(t);bshadow(c,x,y,BR_,1.);j=0
    if 60<=t<78: [Pen(c,2.6).stroke(cr(ellp(x,y+2,BR_*(1.25+.22*i),BR_*(.44+.08*i),16),True),2.2,True,col='#FFE9A8',a=.35) for i in range(2)] if t%4<2 else None
    button3(c,x,y,BR_*1.12,th,ph,(x-2230)/BR_+(.35*(t-30) if 30<t<78 else 17 if t>=78 else 0),3.4)
    if t>=84: q=t-84;q<9 and twinkle(c,x+14,y-14,[6,14,20,24,22,17,11,7,3][q],.1*q,'#FFF1C0',2.6)
    return dend(fr,cam,t)
# ------------------------------------------------------------------ 10: a fair offer
MX10,MY10=2440.,868.
FX10,FY10=3390.,905.
def c10(t):
    """he offers the cookie for it"""
    SL=76;CLK=98;cam=cuts(t,[(0,(2900,640,1.14),(2900,644,1.17)),(44,(3085,632,1.68),(3088,634,1.76)),(74,(2900,650,1.18),(2900,654,1.24))]);fr,c=dbeg(cam);q=fs(FY10);x,y=FX10,FY10;sw=0.
    # it
    k=dict(hd='34',hx=226,hy=-262+3*sin(t*.2),hr=.14,look=(.62,.88),lid=(.06,.06),lida=(-.06,-.06),pup=.85,jaw=.07,bag=.62+.03*sin(t*.2),pole=.05,tail=TAILR,snarl=0.)
    if 12<=t<48: k.update(look=KF(t,[(12,(.62,.88)),(16,(.95,.10),'io'),(48,(.95,.10))]),lid=(.10,.10))
    if t>=48: k.update(look=KF(t,[(48,(.95,.10)),(56,(.95,.10)),(59,(.62,.90),'io'),(66,(.62,.90)),(70,(-.75,-.35),'io'),(200,(-.75,-.35))]),lid=KF(t,[(48,(.10,.10)),(60,(.10,.10)),(66,(.46,.46)),(200,(.46,.46))]),lida=(-.02,-.02))
    if t>=68: k.update(hr=KF(t,[(68,.14),(72,.02,'io')]),hy=-262-10*min(1,(t-68)/4.))                   # it isn't even looking
    if SL-2<=t<SL+4: k['jaw']=KF(t,[(SL-2,.07),(SL,.55,'out'),(SL+2,.55),(SL+3,.0,'in')])
    bl=1-(t-SL-4)/16. if SL+4<=t<SL+20 else None;ins=()
    if t>=CLK: z=math.exp(-(t-CLK)*.35)*cos((t-CLK)*1.4);k.update(bagsway=.35*z,bag=.70+.16*z,pole=.05+.10*z);ins=(('b',.86,.55,15),);k['look']=(-.75,-.35) if t<CLK+4 else KF(t,[(CLK+4,(-.75,-.35)),(CLK+8,(-.9,.5),'io')]);k['lid']=(.30,.30)
    k['inside']=ins
    # he
    b=dict(btn=0,mouth='flat',look=(.72,.80),eye=(1.05,1.05),pup=.8,earN=(-.5,.7,1.),earF=(.3,.6,1.),hN=(-84,-30,'rest',0.),hF=(112,-36,'rest',0.),bend=.04,thread=t*.07);cp=(x+130*q,y-88*q,90*q/BS,.0)
    cp=(x+175*q,y-90*q)                                       # the cookie leans behind him
    if 12<=t: b['look']=KF(t,[(12,(.72,.80)),(16,(.90,-.35),'io')])
    if 20<=t<37: a=KF(t,[(20,(-84,-30,0.)),(25,(-22,-60,-.6),'out'),(37,(-22,-60,-.6))]);b.update(hN=(a[0]+(3*sin(t*1.5) if t>25 else 0),a[1]-8,'point',-1.5),eN=1.2,brow=(.12,.12),browa=(-.35,.30),earN=(-.8,.9,1.),earF=(.6,.8,1.))
    if t>=37:
        u=KF(t,[(37,0.),(41,-.12,'io'),(47,1.05,'out'),(50,1.)]);d_=KF(t,[(SL+3,0.),(CLK,0.),(CLK+3,.35,'out'),(124,.42)]);b.update(hN=(60+92*u,-96-26*u+40*d_,'flat',-.2),hF=(120+66*u,-110-20*u+40*d_,'flat',-.3),eN=.6,eF=-.4,over='F',lean=.05+.09*u-.05*d_,mouth='smile' if t<SL+3 else 'flat',brow=(.10,.10),browa=(-.30,.25),earN=(-.4,.5,1.),earF=(.25,.4,1.));cp=(x-(60+148*u)*q,y-(110+62*u-40*d_)*q)
        if 56<=t<66: b['look']=(.80,.50)
    if t>=SL+3: b.update(eye=(1.18,1.18),pup=.42,look=(.92,-.25),earN=(-.2,.1,1.1),earF=(.15,.1,1.1))
    if t>=CLK: z=math.exp(-(t-CLK)*.25);b.update(eye=(1.05,1.05) if t<CLK+8 else (1.,1.),pup=.6,look=(.95,-.1),earN=(-.5-.7*(1-z),.9,1.),earF=(.4+.6*(1-z),.9,1.),mouth='wobble' if t>CLK+6 else 'flat',m=.7)
    fringe(c,cam,SX0,0.,t,None)
    if t<37: crumbck(c,cp[0],cp[1],90*q/BS,.12)
    # the button on the floor, then not any more
    BPX,BPY=2990.,962.
    mon(c,MX10,MY10,ms(MY10),1,0,w=4.7,bulge=bl,**k);lx,ly=tipm(MX10,MY10,ms(MY10),k,1,225,96)
    if t<SL: bshadow(c,BPX,BPY,BR_);button3(c,BPX,BPY,BR_*1.12,0.,.9,17.,4.)
    elif t<SL+3: u=ez('in',(t-SL+1)/3.5);button3(c,BPX+(lx-BPX)*u,BPY+(ly-BPY)*u-60*sin(pi*u),BR_*1.12,1.2,t*.9,t*1.1,4.)
    if SL-1<=t<SL+3: [dash(c,BPX+20-(BPX-lx)*v,BPY-(BPY-ly)*v+16*sg,BPX+20-(BPX-lx)*(v+.28),BPY-(BPY-ly)*(v+.28)+16*sg,6) for v,sg in((.05,-1),(.3,1),(.5,-1))]
    shadow(c,x+4,y+2,150*q/1.3,15,a=.42);fluff(c,x,y,q,LW,-1,seed=(t//6)%3,**b)
    if t>=37: crumbck(c,cp[0],cp[1],90*q/BS,-.05+.02*sin(t*.3));[Pen(c,LW*.9).shape(ellp(cp[0]+sg*62*q,cp[1]+46*q,17*q,15*q),FU) for sg in(-1,1)]
    if CLK<=t<CLK+7:
        gx,gy=MX10-250*ms(MY10),MY10-215*ms(MY10);[dash(c,gx+cos(a)*70,gy+sin(a)*60,gx+cos(a)*(96+10*(t-CLK)),gy+sin(a)*(84+10*(t-CLK)),6) for a in np.linspace(0,2*pi,8)[:-1]]
    return dend(fr,cam,t)
# ------------------------------------------------------------------ 11: what's left
def c11(t):
    if t<46:
        cam=(2560,600,.84);fr,c=dbeg(cam);X=MX10-(KF(t,[(0,0.),(8,60.,'in'),(46,1330.,'lin')]));k=dict(hd='side',hx=230,hy=-215+4*abs(sin(t*.35)),hr=-.02,look=(.6,.2),lid=(.44,.44),lida=(0,0),jaw=.04,bag=.74+.03*sin(t*.3),bagsway=.08*sin(t*.35),pole=.12,wheel=t*.6,inside=(('b',.86,.55,15),),tail=[(-420,-400),(-700,-160),(-1100,-20),(-2000,-10)]);mon(c,X,MY10,ms(MY10),-1,0,w=4.6,**k)
        q=fs(FY10);x,y=FX10,FY10;b=dict(btn=0,mouth='flat',look=(.95,-.1),eye=(bl_(t,20),)*2,pup=.75,hN=(152,-104,'flat',-.2),hF=(186,-114,'flat',-.3),eN=.6,eF=-.4,over='F',lean=.09,earN=(-1.15,.9,1.),earF=(1.0,.9,1.),thread=t*.05);fringe(c,cam,SX0,0.,t);shadow(c,x+4,y+2,150*q/1.3,15,a=.42);fluff(c,x,y,q,LW,-1,seed=(t//8)%3,**b);cp=(x-208*q,y-146*q);crumbck(c,cp[0],cp[1],90*q/BS,-.05);[Pen(c,LW*.9).shape(ellp(cp[0]+sg*62*q,cp[1]+46*q,17*q,15*q),FU) for sg in(-1,1)]
        return dend(fr,cam,t)
    t-=46;cam=KF(t,[(0,(3350,742,2.0)),(64,(3364,752,2.2))]);fr,c=dbeg(cam);w=LW*.95;q=fs(FY10);x,y=FX10,FY10;fringe(c,cam,SX0,0.,t);u=KF(t,[(0,0.),(6,0.),(18,1.,'in')]);z=math.exp(-(t-18)*.4)*cos((t-18)*1.3) if t>=18 else 0.
    b=dict(btn=0,mouth='flat',look=KF(t,[(0,(.95,-.1)),(20,(.9,.2)),(27,(.0,.0),'io'),(31,(-.75,.80),'io'),(70,(-.75,.80))]),eye=(bl_(t,24,48),)*2,pup=.8,hN=(152-60*u,-104+76*u,'flat',.1),hF=(186-60*u,-114+80*u,'rest',.1),eN=.6,eF=-.6,over='F' if u<1 else '',lean=.09*(1-u),bend=KF(t,[(18,0.),(32,.10,'io')]),earN=(-1.15,.9+.15*z,1.),earF=KF(t,[(0,(1.0,.9,1.)),(36,(1.0,.9,1.)),(42,(1.55,1.1,1.),'in')]),brow=(.08,.08),browa=(-.34,.30),thread=t*.09)
    if t>=28: a=KF(t,[(28,(92,-28,.1)),(36,(8,-78,-.9),'io')]);b.update(hN=(a[0]-(10 if t<36 else 0),a[1],'flat',a[2]-1.2),eN=1.1)
    shadow(c,x+4,y+2,150*q/1.3,15,a=.42);cx_=x-(208-20*u)*q;cy_=y-146*q+(146-78)*q*u-5*abs(z)*(t>=18)
    fluff(c,x,y,q,w,-1,seed=(t//8)%3,**b);shadow(c,cx_,y+4,84*q*u+2,9*u+1,a=.35*u);crumbck(c,cx_,cy_,90*q/BS,-.05-.22*u);u<1 and [Pen(c,w*.9).shape(ellp(cx_+sg*62*q,cy_+46*q,17*q,15*q),FU) for sg in(-1,1)]
    if 18<=t<26: [dash(c,cx_+sg*70,y-6,cx_+sg*(100+5*(t-18)),y-14,4.) for sg in(-1,1)]
    if t>=40: v=(t-40)/24.;fx,fy=x+(60+34*sin(v*5.))*q,y-(150-150*min(1.,v)**1.2)*q;r=13*q;a=.6*sin(v*5+1);P=Pen(c,w*.7);P.shape(R_([(-16,0),(-6,-9,0),(2,-7),(15,-10,0),(12,3),(3,10),(-7,6,0)],a,fx,fy,q*1.15),FU)      # the first flake
    return dend(fr,cam,t)
def R_(L,a,x=0,y=0,s=1.): ca,sa=cos(a),sin(a);return [(x+(q[0]*ca-q[1]*sa)*s,y+(q[0]*sa+q[1]*ca)*s,*q[2:]) for q in L]
def bl_(t,*T): return min([1.]+[(.05 if abs(t-q)<=1 else .5) for q in T if abs(t-q)<=2])
SHOTS=[('c1',92),('c2',70),('c3',138),('c4',104),('c5',62),('c6',58),('c7',64),('c8',146),('c9',98),('c10',124),('c11',112)]
if __name__=='__main__':
    import time;N=dict(SHOTS);q=sys.argv[1] if len(sys.argv)>1 else 'c1';F=[]
    for t in ([int(z) for z in sys.argv[2].split(',')] if len(sys.argv)>2 else range(0,N[q],max(1,N[q]//20))):
        f=np.ascontiguousarray(globals()[q](t)).copy();cv2.putText(f,f'{q} {t}',(20,60),0,2.,(255,255,255),5);F.append(f)
    sheet(F,f'/home/claude/render/{q}.jpg',5 if len(F)>8 else 2,480 if len(F)>8 else 960)
