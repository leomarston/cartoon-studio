"""Episode 1, "The Button", 1:15 to 1:55: the chase, and the button rolls. Twelve shots, by B.
The new joke: the plank that talks. It creaks, and in half a second there is nothing in the room but a vacuum cleaner and some lint."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from shots3 import *
from props_b import lintbit
from light import lump as lump_,PARK,LE
import night,human as HU,morning as MO
from closeups import dead,offer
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
def cord(T,s=1.):
    """turned to the left it has the cord behind it and then under it: the socket stays where it is"""
    if T[-1][0]>0: return T
    a,b=T[0],T[1];return [a,(b[0]*.86,b[1]),(b[0]*.66,-40),(-150,-14),(500,-12),(1400,-16),(4200,-12)]
def mon(c,x,y=VY,s=VS,flip=1,t=0,sh=True,up=0.,w=LW,**k):
    if flip<0: k['tail']=cord(k.get('tail',TAILR))
    sh and shadow(c,x+30*flip,y+2,250*s/VS*(1-.25*min(1,up/90.)),20*s/VS,a=.45);return vac(c,x,y-up,s,w,flip,seed=(t//3)%4,**{**dict(plug=False,tail=TAILR),**k})
def tipm(x,y,s,k,flip=1,u=290,v=23): q=tip(0,y,s,k,u,v);return x+flip*q[0],q[1]
def up_cookie(c,x,y,s,t,up=0.,flip=1,dx=0.,dy=0.,r=90): crumbck(c,x+flip*(46+2*sin(t))*s+dx,y-up*s-306*s+dy,r*s/BS,.04*sin(t)*flip)   # it stands on the cap, and two fists hold the rim
_RP=runpose
def runpose(t): b=_RP(t);k=8*(.5+.5*sin(2*t*1.35));b.update(hN=(-40,-236+k,'fist',.62),hF=(130,-234+k,'fist',-.62),eN=-1.15,eF=1.15,over='nr');return b
ON=lambda x=8.,y=-300.,r=78.,sp=1.: dict(hN=(x-r*.92*sp,y+r*.86,'fist',.55),hF=(x+r*.92*sp,y+r*.86,'fist',-.55),eN=-1.0,eF=1.0,over='nr')                     # where the fists go if the cookie's middle is at (x,y)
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
    if 8<=t<34: from looks_b import c1_door;return c1_door(t-8)
    if 48<=t<66: from looks import c1_down;return c1_down(t-48)
    if t>=82: from looks import c1_gulp;return c1_gulp(t-82)
    cam=cuts(t,[(0,(1040,590,.86),(1060,594,.90)),(34,(1300,660,1.40),(1310,662,1.46)),(66,(1180,600,1.00),(1200,600,1.02))]);cam=shake(cam,t,9*math.exp(-(t-66)*.12) if t>=66 else 0);CR_=48
    dip=max(0.,math.exp(-(t-CR_)*.35)*cos((t-CR_)*1.1)) if t>=CR_ else 0.;fr,c=dbeg(cam,dip,HGAP if t<6 else HGAP2 if t<9 else HD);x,y=1490.,BY
    if t<8: MO.gaplamps(c,cam,(1,1),(.85,.05),lid=(.18,.18))
    # it comes out of the dark
    u=ez('in',(t-8)/26.);yg=700+205*u;q=dk(yg)/dk(VY);Xw=-850+(870+850)*u;X=cam[0]+(Xw-cam[0])*q if t<34 else 870.;k,hop=gallop(t)
    if t>=8:
        if t>=32:
            z=math.exp(-(t-32)*.28);H=KF(t,[(32,(290,-190,.05)),(36,(176,-262,.10),'out'),(66,(182,-268,.12)),(68,(150,-300,-.06),'out'),(70,(250,-262,.10),'in'),(90,(256,-262,.10))]);k=dict(hd='34',hx=H[0],hy=H[1]+3*sin(t*.4),hr=H[2],jaw=KF(t,[(32,.8),(37,.20),(66,.14),(68,.05),(70,1.1,'in'),(90,1.0)]),lid=(.22,.22),lida=(.28,.28),look=(.75,.10),snarl=1.,bag=1.05+.1*sin(t*.4),pole=-.25*z+.1,lean=.10*z+.04,tail=TAILR,roll=t*.12,wheel=2.);hop=0
            if 36<=t<66: k.update(jaw=.08,lips=('clench',KF(t,[(36,0.),(42,1.,'io'),(48,1.),(50,0.,'io'),(66,0.)])) if t<50 else ('sag',KF(t,[(50,0.),(54,.8,'out'),(63,.8),(66,0.,'in')])))
            if 48<=t<56: k.update(look=(.62,.9),lid=(.30,.30),lida=(.05,.05))                                  # both look at the plank
            if 56<=t<66: k.update(look=(.75,.05),lid=(.20,.20),lida=(-.10,-.10) if t<63 else (.1,.1),jaw=.06)    # it doesn't know that one: a greeting
        mon(c,X,yg if t<34 else VY,VS*(q if t<34 else 1.),1,t,up=hop*q,w=LW*max(.8,q),**k)
        if t<34 and t>10: [puff(c,X-120*q-40*i,yg-10,46*q,((t+i*3)%9)/9.,i+t//9) for i in range(2)]
    b=dict(mouth='grit',**ON(7.),earN=(-.62,.25,1.10),earF=(.66,-.2,1.10),eye=(1.05,1.05),pup=.7,look=(-.98,-.05),fN=(-46,-44,-.25),fF=(44,0,0.),lean=.10+.010*sin(t*.9),sy=1.04)
    if t>=12: b['earN']=KF(t,[(12,(-.62,.25,1.10)),(18,(-1.0,-.5,1.05),'io')]);b['earF']=KF(t,[(12,(.66,-.2,1.10)),(18,(.85,.6,1.05),'io')])
    if t>=34: b['look']=(-.92,-.35);b['brow']=(.2,.2);b['browa']=(-.3,.25);b['mouth']='wobble'
    if t>=42: f=KF(t,[(42,1.),(CR_,0.,'in')]);b['fN']=(-30-16*f,-44*f,-.25*f);b['lean']=.10*f        # very slowly, the foot
    if CR_<=t<56: b.update(look=(-.2,.95),mouth='grit',eye=(1.1,1.1),earN=(-1.2,-.8,1.),earF=(1.1,.9,1.))
    if 56<=t<66:                                             # one paw off the cookie, two fingers at the cap
        a=KF(t,[(56,(-65,-240,0.)),(59,(-52,-226,.5),'out'),(61,(-58,-254,.3)),(65,(-54,-230,.5))]);cp=KF(t,[(58,0.),(61,-26.,'out'),(65,-2.)]);b.update(over='',eN=-1.1,hN=(a[0]+6,a[1]+10,'fist',a[2]),cap=(-6,cp,-.22 if cp<-6 else 0.),mouth='smile',look=(-.85,-.30),eye=(1.,1.),lid=(.12,.12),earN=(-.5,.5,1.),earF=(.4,.4,1.),bend=-.05)
    ck=(0.,0.)
    if t>=66:
        j=1 if t%2 else -1;z=KF(t,[(68,0.),(71,1.,'out')]);b.update(mouth='scream' if t>=69 else 'flat',m=1.1,eye=(1.2,1.18),pup=.45,look=(-.9,-.3),earN=(.55+.9*z,.5,1.12),earF=(1.0+.5*z,.4,1.12),lean=.10*z,bend=.18*z,sway=2*z+.5*j,fN=(-26,0,0.),hN=(-40,-236,'fist',.62),hF=(130,-234,'fist',-.62),eN=-1.15,eF=1.15,over='nr',sy=1.)
        if t>=78: r=runpose(t);r.update(legs=False,up=60+6*sin(t*1.45),lean=-.16,bend=-.18);b=r
    if t<82 or True:
        xx=x if t<84 else x+60*(t-84)**1.35;up=b.get('up',0.);crumbck(c,xx+8,y-up*BS-300*BS*b.get('sy',1.)) if t<69 else up_cookie(c,xx,y,BS,t,up)
        if t>=78 and t<84: shadow(c,xx,y+2,150,17,a=.4);feetwheel(c,xx+8,y+4,1.30,t);fb(c,xx,y,t=t,sh=False,**b);[puff(c,x-110-40*i-10*(t%3),y-8,42+10*hs(i,t//2),((t+i*2)%7)/7.,i+t//7) for i in range(3)]
        else: fb(c,xx,y,t=t,**b)
        if t>=84: [puff(c,1430+60*i,y-16-14*(i%2),62,(t-83+i)/12.,i) for i in range(4)]
    if t<48 and t>14: sweat(c,x,y,t,1.1)
    if t>=70: lx,ly=tipm(X,VY,VS,k,1,230,80);[dash(c,lx+20+40*i,ly-90+46*i+8*sin(t*1.46+i),lx+150+60*i,ly-110+46*i+8*sin(t*1.47+i),7) for i in range(5)]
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
    if 34<=t<IM: hop=KF(t,[(34,0.),(40,205.,'out'),(IM,60.,'in')]);k.update(bagsway=.3,wheel=3.)                 # the big leap
    b=None
    if 25<=t<37:                                             # heels in
        s_=ez('out',(t-25)/8.);b=dict(mouth='grit',eye=(1.15,1.12),pup=.6,look=(.9,.0) if t<31 else (-.9,0.),hN=(-40,-236,'fist',.62),hF=(130,-234,'fist',-.62),eN=-1.15,eF=1.15,over='nr',lean=-.34*(1-.6*max(0,(t-31)/6.)),bend=-.20,fN=(70,-8,-.45),fF=(120,-8,-.45),earN=(-1.2+.5*s_,-.35+.9*s_,1.1),earF=(-1.0+.5*s_,-.35+.9*s_,1.1),sy=.92,sx=1.06)
    duck=37<=t<48
    t>=IM and fringe(c,cam,3150,.9*math.exp(-(t-IM)*.09)*sin((t-IM)*.8),t)
    d1=lambda:mon(c,X,VY,VS,fl,t,up=max(0,hop),**k)
    def d2():
        if b: up_cookie(c,x,BY,BS,t);fb(c,x,BY,t=t,**b);[puff(c,x+90+20*i,BY-10,44,((t-25)*.5+i)%7/7.,i) for i in range(3)]
        elif t<25: runner(c,x,BY-4,t)
        elif duck:                                           # flat on the belly, underneath, the cookie rolls ahead
            ck=x-175*BS-6*(t-37);kk=((t-37)//2)%2;shadow(c,ck,BY+4,90,13,a=.4)
            if t<39:                                             # thrown round: one drawing, very long, the feet still where he was
                shadow(c,x,BY+4,200,14,a=.35);crumbck(c,ck+40,BY-150,90,.6);fb(c,x+40,BY-46,flip=-1,t=t,**{**FLAT,'sx':1.55,'sy':.66,'rot':-.30,'mouth':'scream','look':(.6,-.4),'eye':(1.25,1.25),'pup':.5,'hN':(110,-90,'open',-.2),'hF':(170,-120,'open',-.2),'earN':(-1.7,-.3,1.15),'earF':(-1.5,-.3,1.15),'fN':(-150,-40,-.6),'fF':(-140,26,-.2)});[dash(c,x+150+30*i,BY-160+44*i,x+330+40*i,BY-190+44*i,8) for i in range(4)];return
            crumbck(c,ck,BY-88,90,-(t-37)*.75);fb(c,x,BY+6,flip=-1,t=t,**{**FLAT,'mouth':'grit','look':(.5,-.9),'eye':(1.1,1.1),'pup':.5,'hN':(70,-46,'open',-.2),'hF':(150,-60,'open',-.2),'eN':.4,'eF':-.3,'earN':(-1.5,-.2,1.),'earF':(-1.3,-.2,1.),'fN':(-104,-4-52*kk,-.3-.5*kk),'fF':(-92,-56+52*kk,-.8+.5*kk)});[dash(c,x+110+30*i,BY-20-26*i,x+260+50*i,BY-20-26*i,5) for i in range(3)]
        else: runner(c,x,BY,t,flip=-1)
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
        Z=14+i*40;g_=(Z+16-at)/70.;f=(part*(1 if g_>0 else -1)*1.15*math.exp(-.5*g_*g_) if part else 0.)+wind*(1.+.22*sin(t*1.48+i*1.3))*(1-.012*i if wind<0 else 1.);a=min(1.25,abs(f)*1.15)*(1 if f>0 else -1);L=108;ex,ey=Z+16+sin(a)*L,-166+cos(a)*L;nx,ny=cos(a),-sin(a);sw=6*sin(t*1.44+i)*min(1,abs(wind))
        P.shape([(Z,-170,0),(Z+32,-170,0),(Z+16+(ex-Z-16)*.6+nx*11,-166+(ey+166)*.6+ny*11+sw),(ex,ey+sw,0),(Z+16+(ex-Z-16)*.6-nx*11,-166+(ey+166)*.6-ny*11+sw)],('#C9893F','#B77835')[i%2],3.2)
    P.shape([(0,-198,0),(1540,-198,0),(1540,-156,0),(0,-156,0)],'#6F2D30',3.4);c.restore()
# ------------------------------------------------------------------ 3: creak
CAM3=(1600,600,.88)
ML,MX3=1440.,2210.
def c3(t):
    """in full flight onto the plank that talks. Half a second. Then slippers"""
    if t<20: from looks import c3_run;return c3_run(t)
    if 82<=t<120: return dead(t-82)                          # from the floor: two who aren't there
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
HOLD=(78,22)
def c4(t):
    """... and then a look, a second too long. Both know"""
    if 28<=t<62: from looks import c4_top;return c4_top(t)
    if 76<=t<106: from looks import c4_under;return c4_under(t-76)
    a,n=HOLD;return c4_(t,-1) if t<a else c4_(a,t-a) if t<a+n else c4_(t-n+2,-1)
def c4_(t,ho=-1):
    """nobody wants to wake him. They pass each other on tiptoe, with a nod"""
    cam=CAM3 if t<74 else (KF(t,[(74,1600.),(84,1760.,'io'),(104,2300.,'in')]),600,KF(t,[(74,.88),(84,.98,'io')]));cam=shake(cam,t,8 if 82<=t<90 else 0);fr,c=dbeg(cam);N0=22;n=5;per=8
    # it
    d,h,_,f=tiptoe(t,N0,n,per);X=MX3-1010*d;fl=-1;k=dict(hd='34',hx=150,hy=-300,hr=.10,jaw=.04,lid=(.30,.30),lida=(-.05,-.05),look=(.1,.9),snarl=0.,bag=1.15,pole=-.15,lean=-.04,tail=[(-380,-470),(-520,-440+20*sin(t*.5)),(-700,-460),(-1500,-380)],wheel=-X/60.,roll=0.)
    if t<N0:
        o=KF(t,[(2,1.),(6,.72),(9,.72),(12,.0,'out')]);u=ez('io',(t-10)/9.);k.update(hx=78+72*u,hy=-66-234*u,hr=.10*u,lamp=0. if t<2 else 1.,lid=(o,1.) if t<10 else (o,o),lida=(0,0),look=(-.8,.2) if t<18 else (.0,.95),bag=.32+.83*u,pole=-.15*u,jaw=.04*u,tail=TAILR if t<12 else k['tail'])
    ang=.11*(h>0) if t<N0+n*per else 0.
    if 34<=t<48: a=math.sin(pi*(t-34)/14.);k.update(look=(.35,.95),hr=.10+.22*a,hy=-300+26*a,lid=(.30+.5*a,.30+.5*a))      # after you
    if t>=62: k.update(look=(.6,.1),lid=(.0,.0) if t>=68 else (.3,.3),pup=.4 if t>=68 else 1.,lida=(-.15,-.15) if t>=68 else (0,0))
    if 70<=t<72: k.update(hy=k['hy']+(34,62)[t-70],hr=k['hr']-.10,sx=(1.05,1.10)[t-70],sy=(.96,.92)[t-70],lid=(1.,1.) if t==71 else (.3,.3),bagsway=.10)                 # it ducks first
    if t>=72:
        fl=1 if t>=74 else -1;u_=t-74;k.update(look=(.8,.1),lid=(.02,.02),pup=.4,tail=TAILR if t>=75 else k['tail'])
        if 0<=u_<5 and ho<0: k.update(hx=k['hx']+(120,64,-22,8,0)[u_],sx=(1.14,1.06,.97,1.,1.)[u_],hr=k['hr']+(.12,.05,-.03,0.,0.)[u_],bagsway=(-.5,-.28,.16,-.06,0.)[u_],lean=(.10,.05,0.,0.,0.)[u_])
        if ho>=0: v=ez('io',(ho-7)/7.);k.update(lid=(.02+.24*v,)*2,lida=(-.1+.40*v,)*2,pup=.4+.4*v,bag=1.15+.05*sin(ho*.5),look=(.8,.1),hy=k['hy']+3*sin(ho*.4),jaw=.05+.03*v,lips=('clench',v),snarl=1. if v>.6 else 0.)      # it remembers what it was about
        if t>=80: H=KF(t,[(80,(110,-330,-.06)),(83,(270,-250,.10),'in'),(90,(276,-240,.08))]);k.update(hx=H[0],hy=H[1],hr=H[2],jaw=KF(t,[(80,.05),(83,1.15,'in')]),snarl=1.,lid=(.24,.24),lida=(.32,.32),pup=.8,bag=1.3)
    hop=0;Xm=X
    if t>=88: k,hop=gallop(t);Xm=X+2.2*(t-88)**2+10*(t-88)
    # he
    d2,h2,ft,f2=tiptoe(t,N0+3,n,per);x=ML+880*d2;fb_=dict(**ON(12.,-302.),mouth='flat',look=(.3,.75),eye=(1.,1.),lean=.04,bend=.06,earN=(-1.05,-.8,1.),earF=(.95,.8,1.));a=42*h2;fb_['fN']=(-26+40*(1-2*f2)*(ft==1),-a*(ft==1),-.25*h2*(ft==1));fb_['fF']=(44+40*(1-2*f2)*(ft==0)*0,-a*(ft==0)-3,-.25*h2*(ft==0));fb_['sy']=1+.10*h2;fb_['sx']=1-.06*h2;flp=1
    def mb():
        if t in(72,73) and ho<0:                                 # and is round before one has seen how: once from the front, wide
            from looks import mf_
            q_=t-72;shadow(c,Xm,VY+3,330,22,a=.42);c.save();c.translate(Xm+(-26,40)[q_],VY);c.scale(VS*1.02*(1.10,1.24)[q_],VS*1.02*(.97,.93)[q_]);mf_(c,t,op=-.2,lid=.0,look=((-.5,.1),(.75,.1))[q_],sw=(-1.6,1.8)[q_],pup=.45,snarl=0.,sl=-10.);c.restore();[dash(c,Xm-300+40*i,VY-130-110*i,Xm+330+30*i,VY-140-110*i,7,'#FFF1D2',.75) for i in range(4)];return
        mon(c,Xm,VY,VS,fl,t//2*2 if t<72 else t,up=hop,rotb=k.pop('rotb',0.)+ang*(-1 if fl<0 else 1)*-1,**k)
    mb()
    if t<N0-8: e=KF(t,[(3,0.),(7,1.,'back')]);lint(c,ML,BY,BS,earup=e,peek=KF(t,[(7,0.),(10,1.)]),look=(.6,-.2),t=t)
    else:
        if t<N0: z=KF(t,[(14,0.),(17,1.15,'out'),(20,1.)]);fb_.update(sy=.5+.5*z,sx=1.25-.25*z,look=(.9,-.2) if t<19 else (-.1,.95),earN=(-1.3+.8*z,-.4,1.),earF=(1.3-.9*z,.4,1.),mouth='flat',fN=(-26,0,0.),fF=(44,-3,0.));t<17 and puff(c,x,BY-60,90,(t-13)/9.,3)
        if 36<=t<50: a=sin(pi*(t-36)/14.);fb_.update(bend=.06+.20*a,look=(.0,-.85) if a<.5 else (.1,-.2),mouth='smile',lid=(.3*a,.3*a))
        if 65<=t<72: fb_.update(look=(.05,.05),eye=(1.05,1.05),pup=.7 if t<68 else .4,mouth='flat',earN=(-.70,.15,1.1),earF=(.72,-.15,1.1))
        if t>=72: flp=-1 if t<84 else 1;fb_.update(look=(.9,-.1),eye=(1.2,1.2),pup=.38,mouth='flat' if t<83 else 'scream',m=1.1,earN=(-.72,.2,1.2),earF=(.74,-.2,1.2),sy=KF(t,[(72,.8),(74,1.10,'out'),(77,1.)]),sx=KF(t,[(72,1.1),(74,.93),(77,1.)]),fN=(-26,0,0.),fF=(44,-3,0.),lean=0.,bend=0.)
        if ho>=0: fb_.update(sy=1.,sx=1.,mouth='flat' if ho<5 else 'smile' if ho<12 else 'wobble',m=.7,look=(.9,-.1) if ho<14 else (.9,-.25),pup=.38,lid=(.0,.0),earN=(-.72-.25*max(0,sin((ho-6)*.7))*(6<=ho<11),.2,1.2),brow=(.2,.2) if ho>=5 else (0,0),browa=(-.3,.25))        # a smile. That was worth a try
        if t>=84:
            xx=x+30*(t-84)+3.4*(t-84)**1.7;runner(c,xx,BY,t);[puff(c,x-60+60*i,BY-16-14*(i%2),60,(t-84+i)/12.,i) for i in range(3)]
        else: sy_=fb_.get('sy',1.);up_cookie(c,x,BY,BS,0,0,flp,dx=-34*BS*flp,dy=306*BS*(1-sy_)*.85);fb_['hN']=(fb_['hN'][0],fb_['hN'][1]*(.15+.85*sy_),*fb_['hN'][2:]);fb_['hF']=(fb_['hF'][0],fb_['hF'][1]*(.15+.85*sy_),*fb_['hF'][2:]);fb(c,x,BY,t=t//2*2,flip=flp,**fb_)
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
# ------------------------------------------------------------------ two views that aren't from the side
def fback(c,x,y,s,w,t,up=0.,seed=0,cook=True,capp=True,broken=False,arms=None,still=None,leg=None):
    """him from behind, running away from us: soles, a stub of a tail, the ears. broken = the second ear hangs, as after the sneeze"""
    from fluff2 import body,arm,cap,BASE,FUZZ,LI,PKD
    if cook: crumbck(c,x+2*sin(t*.9)*s,y-(up+304)*s,84*s,.07*sin(t*.9))
    c.save();c.translate(x,y-up*s);c.scale(s,s);W=bender(.05*sin(t*1.35),210.,0.,1-.04*sin(t*1.45),1+.05*sin(t*1.46),-.10,0.);P=Pen(c,w/s,W,seed);at=lambda X,Y:tuple(W(np.array([[X,Y]],float))[0]);a=leg if leg is not None else t*1.35 if still is None else 0.                         # still = he stands; the number moves his ears
    for sg,ph in((-1,0.),(1,pi)):
        q=a+ph;l=max(0.,sin(q));fx,fy=sg*(34+16*l),-4-64*l;h=at(sg*28,-26);P.warp=None;P.tube([h,((h[0]+fx)/2+sg*14,(h[1]+fy)/2+8),(fx,fy-10)],(23,20,18),FU,ends=(False,False));k=.42+.58*l
        P.shape([(fx+sg*q_[0]*1.0,fy+q_[1]*k) for q_ in((-24,6),(-22,-14),(-10,-27),(8,-29),(24,-17),(27,4),(18,17),(-10,18))],LI)
        if l>.3: P.fill([(fx+sg*q_[0],fy+q_[1]*k) for q_ in((-12,8),(-10,-4),(2,-8),(12,-2),(12,10),(0,14))],PK,.55);[P.fill([(fx+sg*(q_+4*cos(b)),fy+(-17+3.5*sin(b))*k) for b in np.linspace(0,2*pi,7)[:-1]],PK,.55) for q_ in(-9,3,14)]
        P.warp=W
    for sg in(-1,1):                                         # ears, from behind: no pink
        L=1.12;an=-pi/2+sg*((1.05 if cook else .42)+(.16*sin(t*1.47+sg) if still is None else still));S=[];X,Y=sg*27,-198;b_=sg*(.55+(.35*sin(t*1.48+sg+1) if still is None else .8*still))
        if broken and sg>0: X,Y,an,b_=-88,-44,-pi/2-1.15+.22*sin(t*1.44),.35+.4*sin(t*1.45+1)
        for i in range(9): S.append((X,Y,an));X+=cos(an)*19*L;Y+=sin(an)*19*L;an+=b_*(.25+1.7*i/8)/8*1.35
        wd=[15,22,27,29.5,29,26,20,12,3];lf=[(q[0]+sin(q[2])*v,q[1]-cos(q[2])*v) for q,v in zip(S,wd)];rt=[(q[0]-sin(q[2])*v,q[1]+cos(q[2])*v) for q,v in zip(S,wd)];P.shape(lf+[(X,Y)]+rt[::-1],FU);P.line([q[:2] for q in S[1:6]],P.w*.7,(.4,.6))
    B=P.shape(body(1.2*sin(t*1.35),seed),FU);[P.line([(sg*(q[0]-4),q[1]) for q in L_[0]],P.w*.8,(.45,.55)) for L_ in FUZZ[:4] for sg in(-1,1)]
    P.shape([(-20,-40),(-27,-54),(-14,-62),(-7,-75,0),(4,-64),(20,-64),(25,-50),(18,-37),(2,-33)],LI,P.w*.9)
    for sg in(-1,1) if arms!=0 else ():
        q=arms(sg) if arms else ((sg*(78 if cook else 62),(-240 if cook else -222)-6*sin(t*1.46)),sg*(1.1 if cook else 1.3));arm(P,at(sg*66,-112),*q[:2],q[2] if len(q)>2 else 'fist' if cook and not arms else 'open',0. if arms else -sg*(.6 if cook else .5),sg)
    capp and cap(P,c,{**BASE,'turn':0.,'nod':0.,'cap':(0,-2,0.)},W,at);c.restore()
def cA(t):
    """from inside: teeth above, teeth below, and in the middle he runs. He looks round once. That was one time too many"""
    return mouthrun(t)
def mouthrun(t,Z_=None,who=None,floor=None,lk=None,out=None,speed=1.,layer=None):
    """the look out of the mouth. Z_ the zone (colours), who(c,x,y,s,w,t,up,lk) draws whoever runs, floor=(four colours) if something lies there, layer(c) a context that tints everything that isn't wall or floor"""
    import contextlib;layer=layer or (lambda c:contextlib.nullcontext())
    WARM=Z_ or globals()['WARM'];FL=floor or (WARM.fl,WARM.fl3,WARM.fl2,WARM.fl3)
    g=(t+4)/8.*pi;br=sin(g*2);fr=Frame(FL[0]);c=fr.c;k_=shk(t,6);sw=26*sin(t*.31);c.save();c.translate(960+k_[0]+sw,540+k_[1]);c.rotate(1.6*sin(t*.31+.6));z_=1.03+.02*br;c.scale(z_,z_);c.translate(-960,-540)
    F_,H,VX=900.,395.,960.;pr=lambda X,Y,Z:(VX+F_*X/Z,H+F_*Y/Z);GY=1.;go=t*.42*speed;ZW=9.4-.11*t;Q=lambda L,col,a=1.:c.drawPath(topath(np.array([pr(*q) for q in L])),fillp(col,a))
    # the floor: boards across, coming at us
    for i in range(int(go/.5)-1,int((go+ZW)/.5)+1):
        a,b=i*.5-go,(i+1)*.5-go;a=max(.32,a);b=min(ZW,b)
        if b>a: Q([(-2.,GY,a),(9.,GY,a),(9.,GY,b),(-2.,GY,b)],FL[i%4]);p0,p1=pr(-2.,GY,a),pr(9.,GY,a);Pen(c,3).stroke(np.array([p0,p1]),max(1.,7./a),False,col=WARM.gap if not floor else FL[2],a=.8)
    for i in range(int(go/3.2)-1,6):                            # patches of sun on it
        a,b=i*3.2+.9-go,i*3.2+2.3-go;a=max(.32,a);b=min(ZW,b);b>a and Q([(-1.1,GY,a),(.95,GY,a),(.75,GY,b),(-1.3,GY,b)],WARM.flit if not floor else '#F6F2FB',.8)
    # the wall on the left
    Q([(-2.,GY,.3),(-2.,GY,ZW),(-2.,-6.,ZW),(-2.,-6.,.3)],WARM.wall)
    for i in range(int(go/.9)-1,int((go+ZW)/.9)+1):
        a,b=max(.32,i*.9-go),min(ZW,i*.9+.45-go);b>a and Q([(-2.,GY,a),(-2.,GY,b),(-2.,-6.,b),(-2.,-6.,a)],WARM.wall2,.7)
    for i in range(int(go/3.2)-1,6): a,b=max(.32,i*3.2+.9-go),min(ZW,i*3.2+2.3-go);b>a and Q([(-2.,.1,a),(-2.,.1,b),(-2.,-3.4,b),(-2.,-3.4,a)],WARM.lit,.75)
    Q([(-2.,GY,.3),(-2.,GY,ZW),(-2.,.62,ZW),(-2.,.62,.3)],WARM.base);Pen(c,4).stroke(np.array([pr(-2.,.62,.32),pr(-2.,.62,ZW)]),5.,False,(.0,.8),col=WARM.line);Pen(c,4).stroke(np.array([pr(-2.,GY,.32),pr(-2.,GY,ZW)]),5.,False,(.0,.8),col=WARM.line)
    with layer(c):
        # the far end, and the sofa, sideways on. That's where he wants to be
        Q([(-2.,GY,ZW),(9.,GY,ZW),(9.,-6.,ZW),(-2.,-6.,ZW)],WARM.wall2);Q([(-2.,GY,ZW),(9.,GY,ZW),(9.,.62,ZW),(-2.,.62,ZW)],WARM.base)
        Z=ZW-1.6;P=Pen(c,4.);Q([(-1.35,GY-.02,Z),(1.75,GY-.02,Z),(1.75,.72,Z),(-1.35,.72,Z)],WARM.deep);R=lambda L,col,w=4.:P.shape([(*pr(q[0],q[1],Z),*q[2:]) for q in L],col,w)
        for i in range(13): X=-1.32+i*.235;R([(X,.60,0),(X+.22,.60,0),(X+.11+.05*sin(t*1.2+i),.97,0)],('#C9893F','#B77835')[i%2],2.4)
        R([(-1.4,.64,0),(-1.42,-1.6),(-1.2,-2.0),(-.85,-2.0),(-.62,-1.5),(-.55,-.62,0),(1.3,-.60),(1.72,-.40),(1.8,-.05),(1.8,.64,0)],'#A5383F');P.line([pr(-.5,-.52,Z),pr(.6,-.40,Z),pr(1.6,-.36,Z)],3.,(.2,.3));R([(-1.4,.66,0),(1.8,.66,0),(1.8,.42,0),(-1.4,.42,0)],'#7E2A32',3.)
        # he
        lk=KF(t,lk or [(0,0.),(9,0.),(12,1.,'out'),(20,1.),(23,0.,'in'),(60,0.)]);Zh=KF(t,[(0,1.75),(9,2.05,'io'),(18,1.62,'io'),(24,2.1,'io'),(40,3.7,'in')]);Xh=.10*sin(t*.45)+KF(t,[(0,-.10),(20,.12,'io'),(40,.02,'io')]);x,y=pr(Xh,GY,Zh);s=F_/Zh*.78/215.;up=9+11*abs(sin(t*1.35));w=max(3.2,5.2*min(1.2,s/1.6))
        shadow(c,x,y+4,112*s,15*s,a=.42);[puff(c,x+(60 if i%2 else -60)*s+20*(i-1.5)*s,y+10*s,(30+16*hs(i,t//3))*s,((t*1.3+i*2.3)%8)/8.,i+t//8,rise=.5) for i in range(4)]
        sq=1-.55*min(1.,4*lk*(1-lk));c.save();c.translate(x,0);c.scale(sq,1);c.translate(-x,0)
        if who: who(c,x,y,s,w,t,up,lk)
        elif lk<.5: fback(c,x,y,s,w,t,up,seed=(t//3)%4)
        else:
            a=t*1.35;kk=.5+.5*sin(t*1.47);crumbck(c,x+2*sin(t*.9)*s,y-(up+306)*s,84*s,.07*sin(t*.9));fluff(c,x,y,s,w,1,seed=(t//3)%4,**{**KB,'turn':0.,'nod':.12,'stance':0.,'up':up,'mouth':'flat' if t<14 else 'scream','m':1.05+.15*sin(t),'brow':(.28,.28),'browa':(-.34,.34),'eye':(1.12,1.12) if t<15 else (1.28,1.28),'pup':.6 if t<15 else .36,'look':(0.,.05),'fN':(-34,-6-46*max(0,sin(a)),-.2),'fF':(36,-6-46*max(0,-sin(a)),.2),'hN':(-78,-238-6*kk,'fist',.75),'hF':(78,-238-6*kk,'fist',-.75),'eN':-1.1,'eF':1.1,'over':'nr','earN':(-1.05-.1*lk,-.30+.3*sin(t*1.48),1.10),'earF':(1.05+.1*lk,.30+.3*sin(t*1.44+1),1.10),'sy':1+.05*sin(t*1.45)})
        c.restore()
        # the pull: everything that is loose comes our way
        for i in range(16):
            u=(hs(i,2)+t*(.075+.03*hs(i,7)))%1;an=hs(i,4)*2*pi;r0,r1=120+900*u*u,120+900*u*u+60+300*u;cx,cy=960,600;dash(c,cx+cos(an)*r0*1.2,cy+sin(an)*r0*.7,cx+cos(an)*r1*1.2,cy+sin(an)*r1*.7,2+7*u,a=.75*sin(pi*min(1,u)))
        for i in range(5):
            u=(hs(i,12)+t*.06)%1;an=-.6+hs(i,14)*2*pi;q=8+46*u*u;X,Y=x+cos(an)*(190*s+800*u*u),y-150*s+sin(an)*(170*s+500*u*u);Pen(c,4.).shape(R_([(-1.2,0,0),(-.3,-.8),(.2,-.5),(1.1,-.7,0),(.8,.3),(.2,.9),(-.5,.5,0)],t*.3+i,X,Y,q),FU)
    c.restore()
    with layer(c):
        # and now us: gums, teeth, the roller
        j=.62+.38*abs(sin(g+.6));top=64-58*j+18;bot=1010+58*j;P=Pen(c,9.);G_='#3A1424'
        rl=bot-6;c.drawPath(topath(np.array([(-40,-60),(1960,-60),(1960,1140),(-40,1140)])),fillp("#2A1020",0.))
        P.shape([(-80,1200,0),(-80,rl-60),(300,rl-128),(960,rl-152),(1620,rl-128),(2000,rl-60),(2000,1200,0)],'#A5323F',9.)
        for i in range(13): u=((i/13.+t*.11)%1);X=-120+u*2160;hh=1-((X-960)/1250.)**2;P.stroke(cr([(X-46,1130),(X-16,rl-60-44*hh),(X+30,rl-148*hh-4)],False),13.,False,(.0,.5),col='#E9D7A6')
        for i in range(9):                                         # below: the comb
            X=20+i*235;e=((X-960)/960.)**2;h=128*(.75+.35*hs(i,3))+60*e;yb=1100+40*j;P.shape([(X-62,yb+60,0),(X-50,yb-h*.7),(X,yb-h-34,0),(X+50,yb-h*.7),(X+62,yb+60,0)],'#EBDDBE',9.)
        P.shape([(-80,1220,0),(-80,1090+50*j),(400,1112+40*j),(960,1118+40*j),(1520,1112+40*j),(2000,1090+50*j),(2000,1220,0)],'#2B2732',9.)
        for i in range(9):
            X=-10+i*245;e=((X-960)/960.)**2;h=(236+44*(i%2))*(1.+.25*e)*(1.25-.45*j);y0=top-30+150*e;P.shape([(X-84,y0-60,0),(X+84,y0-60,0),(X+58,y0+h*.62),(X+4,y0+h,0),(X-56,y0+h*.62)],'#EBDDBE',9.);P.line([(X-34,y0+h*.12),(X-26,y0+h*.44)],6.,(.3,.5),'#C2AE86')
        P.shape([(-80,-120,0),(2000,-120,0),(2000,top+190),(1660,top+60),(1300,top+12),(960,top),(620,top+12),(260,top+60),(-80,top+190)],G_,10.);P.line([(120,top+70),(560,top-10),(960,top-26),(1360,top-10),(1800,top+70)],7.,(.3,.3),'#6A2A3C')
        for sg in(-1,1): P.shape([(960+sg*1040,-100,0),(960+sg*1040,1200,0),(960+sg*(905+30*j),1200),(960+sg*(868+36*j),820),(960+sg*(860+40*j),560),(960+sg*(872+40*j),280),(960+sg*930,-100)],G_,9.)
    (out or (lambda c_: vignette(c_,WARM,.55)))(c);return fr.arr()
def cB(t):
    """down where the wheel is. The wheel is what one sees when one is that small"""
    X=1230+30.*t;cam=(X+KF(t,[(0,40.),(30,170.)]),628,1.34);cam=shake(cam,t,8);fr,c=dbeg(cam);q=fs(868)
    fringe(c,cam,SX0,-.10*sin(t*.4),t);runner(c,1520+29.*t,868,t,q,w=LW*.9);HD.air(c,cam,t,.6);fr.end();vignette(c,WARM,.35);k=shk(t,7)
    WX=KF(t,[(0,-560.),(8,330.,'out'),(18,400.,'io'),(27,640.,'in')])+k[0];b=16*abs(sin(t*.9));R=430.;WY=690-b+k[1]*.6;P=Pen(c,11.);a=t*.62
    shadow(c,WX+30,1112,560,46,a=.5)
    # the belly of the thing, hanging over it
    P.shape([(WX-1500,-80,0),(WX+660,-80,0),(WX+720,60),(WX+700,230),(WX+610,330),(WX+240,352),(WX-300,340),(WX-1500,360,0)],'#55515F');P.shape([(WX-1500,366,0),(WX-300,346),(WX+240,358),(WX+612,334),(WX+640,300),(WX+560,250),(WX-1500,262,0)],'#37333F',9.);[P.line([(WX-120+i*120,20),(WX-96+i*120,160)],12.,(.2,.2)) for i in range(5)]
    for i in range(12): x_=WX+700+i*84;yn=120-16*i+14*sin(t*.9+i*.8);P.shape(ellp(x_,yn,72,158,14),'#2B2732',10.);P.line([(x_+18,yn-104),(x_+36,yn),(x_+20,yn+110)],7.,(.3,.3),'#4A4553')                         # the neck, reaching forward
    P.shape(ellp(WX,WY,R,R,26),'#2B2732',13.);[P.line([(WX+cos(a+i*pi/9)*R*.86,WY+sin(a+i*pi/9)*R*.86),(WX+cos(a+i*pi/9+.05)*R*.97,WY+sin(a+i*pi/9+.05)*R*.97)],15.,(0,0),'#4A4553') for i in range(18)]
    P.shape(ellp(WX,WY,R*.64,R*.64,22),'#EBDDBE',11.);c.save();c.clipPath(topath(cr(ellp(WX,WY,R*.63,R*.63,22),True)),doAntiAlias=True);c.drawPath(topath(cr(ellp(WX+26,WY+46,R*.60,R*.60,22),True)),fillp('#EBDDBE'));c.restore()
    for i in range(5): u=a+i*2*pi/5;P.shape([(WX+cos(u+d_)*R*r_,WY+sin(u+d_)*R*r_) for d_,r_ in((-.34,.30),(-.22,.52),(0,.56),(.22,.52),(.34,.30),(0,.26))],'#C2AE86',8.)
    P.shape(ellp(WX,WY,R*.17,R*.17,16),'#7C7889',10.);P.line([(WX-R*.10*cos(a),WY-R*.10*sin(a)),(WX+R*.10*cos(a),WY+R*.10*sin(a))],12.,(0,0))
    for i in range(8): u=((t*.16+i/8.)%1);puff(c,WX-120-760*u-60*hs(i,2),1060-50*hs(i,3)-90*u,80+60*hs(i,4),u*.9+.05,i,w=7.)
    for i in range(5): y_=420+130*i;x0=WX-R-60-260*hs(i,t//2);dash(c,x0-520,y_,x0,y_,11,a=.5)
    return fr.arr()
# ------------------------------------------------------------------ 5: nearly through
C5=(3050,650,2.05)
MX5B=2430.
def longbody(L,t):
    """the outline of somebody who is being pulled like a rubber band: the head stays a ball, behind it everything gets long and thin"""
    def f(sway=0.,seed=0):
        V=[-86,-60,-38,-16,8,30,54,78];q=lambda a,r:(2+96*r*cos(math.radians(a)),-110+97*r*sin(math.radians(a)));O=[]
        for m,a in enumerate(V[:-1]): d=V[m+1]-a;h=.06+.05*hs(m,3);O+=[(*q(a,.985),0),q(a+d*.2,1+h*.6),q(a+d*.5,1+h),q(a+d*.82,1+h*.66)]
        hw=lambda u:26+70*(1-ez('io',min(1.,u*1.5)))+14*math.exp(-((u-.93)/.10)**2)+(1-u)*4;cy=lambda u:-110+16*u+7*sin(u*5.2-t*1.46)*u
        def edge_(sg,U,k0):
            R=[]
            for m,(u,v) in enumerate(zip(U[:-1],U[1:])):
                pt=lambda z,o:(2-(L+60)*z,cy(z)+sg*(hw(z)*.985+o));h=6+7*hs(m+k0,5);R+=[(*pt(u,0),0),pt(u+(v-u)*.22,h*.6),pt(u+(v-u)*.52,h),pt(u+(v-u)*.82,h*.7)]
                if hs(m+k0,8)>.62: R[-1:]=[(pt(v,0)[0]-(16 if v>u else -2),pt(v,h+13)[1],0)]                      # wisps, all of them blown the same way
            return R
        U=[0.,.14,.27,.40,.53,.66,.79,.92];O+=edge_(1,U,0);x=2-(L+60);y=cy(1.);O+=[(x+16,y+30,0),(x-8,y+27),(x-34,y+22,0),(x-10,y+12),(x-46,y+2,0),(x-12,y-8),(x-32,y-24,0),(x-6,y-26),(x+16,y-30,0)];return O+edge_(-1,U[::-1],20)
    return f
def stretched(c,hx,hy,q,L,t,w,**k):
    """head and arms are home. The rest isn't. (hx,hy) = where the ball would stand, L = how much longer than usual"""
    import fluff2 as F;SX,SY=1.10,.70;P=Pen(c,w/q);c.save();c.translate(hx,hy);c.scale(q,q);ex,ey=(2-(L+60))*SX,(-94+7*sin(5.2-t*1.46))*SY
    for sg,ph in((1,0.),(-1,2.4)):                          # feet: flying in the wind, soles towards the teeth
        fl=sin(t*1.46+ph);fx,fy=ex-84-8*fl,ey+sg*24+20*fl;a_=pi/2+.30*fl;T_=lambda u,v:(fx+(u*sg*cos(a_)-v*sin(a_))*.92,fy+sg*8+(u*sg*sin(a_)+v*cos(a_))*.92);P.tube([(ex+44,ey+sg*8),(ex-10,ey+sg*14+5*fl),((ex+fx)/2+4,(ey+fy)/2+sg*8),T_(-3,-24),T_(-3,-10)],(26,21,19,18,18),FU,ends=(False,False));F.foot(P,fx,fy+sg*8,a_,sg,.92)
    c.restore();old=F.body;F.body=longbody(L,t)
    try: fluff(c,hx,hy,q,w,1,seed=1+(t//3)%2,**{**KB,'turn':1.,'nod':0.,'sx':SX,'sy':SY,'taper':0.,'es':.92,'legs':False,'hide':'c','form':.8,**k})
    finally: F.body=old
def c5(t):
    if 22<=t<54: from looks_b import c5_noodle;return c5_noodle(t-22)   # from the biscuit's side
    """he dives for the fringe. The front half is home"""
    cam=(C5[0]+KF(t,[(0,-110.),(14,-60.,'io')]),C5[1],KF(t,[(0,1.66),(14,1.84,'io'),(62,1.95)]));cam=shake(cam,t,3. if t>20 else 9*math.exp(-(t-15)*.6) if t>=15 else 0);fr,c=dbeg(cam);e=edge(cam);w=LW*min(1.,1.95/cam[2])
    X=KF(t,[(3,1560.),(16,2235.,'out'),(20,MX5B-128),(24,MX5B-150)]);k,hop=gallop(t);wd=KF(t,[(16,0.),(22,-1.,'in'),(62,-1.05)])
    if t>=14: u=min(1.,(t-14)/6.);k.update(hx=290,hy=-150+5*sin(t*1.46),hr=-.02+.02*sin(t*1.47),jaw=KF(t,[(14,.5),(20,1.2,'out')])+.04*sin(t*1.48),bag=KF(t,[(14,1.),(22,1.45),(62,1.6)])+.05*sin(t*1.44),bagsway=.05,pole=.2,rotb=-.02,wheel=9.,sx=1.,sy=1.,lid=(.2,.2),lida=(.4,.4),tail=TAILR);hop*=1-u
    Y=720+222*(1-ez('io',t/11.));q=fs(Y);Q=fs(716)*.98
    def he():
        if t<11: return
        GX=e+306*Q                                               # the foot of the sofa: what he holds on to
        Pen(c,4.).shape([(GX-24,592,0),(GX+26,592,0),(GX+17,718,0),(GX-14,718,0)],'#4A2C28')
        cq=KF(t,[(11,(e-40,560.,-.2)),(14,(e+110,690.,1.4),'in'),(19,(e+372,686.,3.6),'out'),(200,(e+372,686.,3.6))]);crumbck(c,cq[0],cq[1],64*fs(714)/BS*1.15,cq[2])       # the cookie goes first
        L=KF(t,[(14,0.),(18,40.,'in'),(23,215.,'out'),(30,186.,'io'),(38,232.,'io'),(45,206.,'io'),(53,250.,'io'),(62,240.,'io')]);xx=KF(t,[(11,e-130),(15,e+112*Q,'out'),(200,e+112*Q)])+(1.5*sin(t*1.46) if t>20 else 0);yy=KF(t,[(11,690.),(13,664.),(15,718.,'in'),(200,718.)]);pl=ez('io',(t-14)/6.);ww=.10*sin(t*1.46)
        b=dict(mouth='grit',eye=(1.12,1.12),look=(-.88,.10),pup=.55,brow=(.2,.2),browa=(-.32,.28),earN=(-1.30-.18*pl+ww,-.25+ww,1.08),earF=(-1.12-.20*pl-ww,-.20,1.08),hN=(150+30*pl,-52,'fist',.1),hF=(168+30*pl,-104,'fist',-.1),eN=.55,eF=-.35,over='F',thread=t*.9)
        stretched(c,xx,yy,Q,L,t,w,**b)
    shadow(c,e-120,722,230,12,a=.36) if t>=16 else None
    if t>=9: fringe(c,cam,SX0,wd,t,he if t>=11 else None)
    if t<11: runner(c,e-170-420*(1-t/11.),Y,t,q,w=LW*.9)
    mon(c,X,MY5,ms(MY5),1,t,up=hop*.8,w=w,**k);lx,ly=tipm(X,MY5,ms(MY5),k,1,250,40)
    if t>=17:
        ox=e-300
        for i in range(10):
            u=((t*.09+i/10.)%1);x0=ox-10-(ox-lx)*u;y0=(598+14*i)*(1-u)+(ly-24+5*i)*u;Ld=40+50*u;dash(c,x0,y0,x0-Ld,y0+(ly-y0)*.12,4.4,a=.8*sin(pi*u))
        for i in range(5):
            u=((t*.05+i*.2+.1)%1);x0=e-120-(e-120-lx)*u;y0=(690-26*i)*(1-u)+ly*u;lintbit(c,x0,y0,7+4*hs(i,2),t*.2+i,2.6,i)
        if t<21: puff(c,e-40,704,34,(t-14)/8.,3)
    return dend(fr,cam,t)
# ------------------------------------------------------------------ 6: pop
def c6(t):
    """only one thing holds on outside"""
    PT=46;fr=Frame(WARM.wall2);c=fr.c;k=shk(t,KF(t,[(0,2.),(PT-1,7.)]) if t<PT else 26*math.exp(-(t-PT)*.5));c.save();z=1.02 if t<18 else 1.10 if t<34 else 1.20;c.translate(960+k[0],540+k[1]);c.scale(z,z);c.translate(-960,-540)
    for i in range(12): c.drawRect(skia.Rect(-100+i*190,-100,-10+i*190,760),fillp(WARM.wall))
    c.drawPath(topath(np.array([(-100,742),(2100,742),(2100,1200),(-100,1200)])),fillp('#8A5638'));Pen(c,5.).stroke(np.array([(-100,742),(2100,742)]),5.,False,col=WARM.line)
    for i in range(16): u=((t*.10+hs(i,3))%1);y=70+960*hs(i,1);x=1250-1500*u;dash(c,x,y,x-220-120*hs(i,2),y+(560-y)*.06,8,a=.7)
    S=5.3;D=(1090.,560.);gx,gy=D[0]+34*S,D[1]+104*S;pull=KF(t,[(0,0.),(8,.4),(26,.8),(PT-1,1.),(PT,0.,'in'),(PT+3,-.25,'out'),(PT+8,0.)]);op=t>=PT
    b=dict(btn=0,mouth='grit' if t<PT+3 else 'o',m=1.,eye=(.05,.05) if t<PT else (1.2,1.15),pup=.5,look=(-.5,.8),earN=(1.2,.3,1.),earF=(1.3,.2,1.),hN=(120,-20,'fist',0.),hF=(200,-60,'fist',0.),thread=t*1.2,sway=-3*pull+sin(t*1.48),lean=-.05*pull,sx=1+.05*pull,hide='c',turn=1.,nod=0.)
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
    for i in range(6): y=-30+i*52;x0=2010-i*8;L=560+60*sin(t*1.44+i);P.shape([(x0,y-38),(x0-L*.55,y-34+30*sin(t*1.3+i)),(x0-L,y+10+46*sin(t*1.3+i),0),(x0-L*.55,y+34+30*sin(t*1.3+i)),(x0,y+38)],('#C9893F','#B77835')[i%2],7.)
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
    if t>=40: from looks import c7_sofa;return c7_sofa(t-40)
    cam=C7;cam=shake(cam,t,10*math.exp(-t*.4));fr,c=dbeg(cam);e=edge(cam);u=0.;wd=-1.*math.exp(-t*.16)*cos(t*.75)-.42*KF(t,[(36,0.),(40,1.),(60,1.)])*0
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
PLX0,PLW=PX-60.,170.
def seesaw(c,cam,a):
    """the plank that talks can do something else: a = how far its left side is up"""
    if a<=0: return
    f=lambda X,y:cam[0]+(X-cam[0])*dk(y);ya,yb=770,1078;h=78*a;A,B=PLX0,PLX0+PLW;c.drawPath(topath(np.array([(f(A,ya),ya),(f(B,ya),ya),(f(B,yb),yb),(f(A,yb),yb)])),fillp('#23120F'))
    P=Pen(c,3.6);u=9*a;top=[(f(A+u,ya),ya-h*dk(ya)),(f(B,ya),ya+3*a),(f(B,yb),yb+5*a),(f(A+u,yb),yb-h*dk(yb))]
    side=[top[0],top[3],(top[3][0]-3,top[3][1]+20*dk(yb)),(top[0][0]-3,top[0][1]+17*dk(ya))];c.drawPath(topath(np.array(side)),fillp('#7E5432'));P.stroke(np.array(side),3.,True,col=WARM.line)      # its edge
    fr_=[top[3],top[2],(top[2][0],top[2][1]+15),(top[3][0],top[3][1]+19)];c.drawPath(topath(np.array(fr_)),fillp('#8F6239'));P.stroke(np.array(fr_),3.,True,col=WARM.line)                    # and the end that looks at us
    c.drawPath(topath(np.array(top)),fillp('#C08A58'));c.drawPath(topath(np.array([top[0],(top[0][0]*.7+top[1][0]*.3,top[0][1]*.7+top[1][1]*.3),(top[3][0]*.7+top[2][0]*.3,top[3][1]*.7+top[2][1]*.3),top[3]])),fillp('#D3A06A',.55));P.stroke(np.array(top),3.4,True,col=WARM.line)
    for q in(26,144):
        for y in(792,1060): k=1-q/PLW;c.drawCircle(f(A+q,y),y-h*k*dk(y),5*dk(y),fillp(WARM.line))
def rollx(t): return KF(t,[(0,2104.),(32,1534.,'lin'),(45,1446.,'out'),(47,1445.),(57,1534.,'in'),(90,2330.,'lin')])
def c8(t):
    """through the whole room, on its edge. Up onto the plank that talks. The plank says: no"""
    if t>=90: from looks import c8_eyes;return c8_eyes(t-90)
    bx_=rollx(t);a=KF(t,[(33,0.),(40,1.,'back'),(56,1.),(60,0.,'in'),(63,.16,'out'),(66,0.,'in')]);cx=KF(t,[(0,2008.),(30,1500.,'lin'),(44,1448.,'out'),(54,1462.,'io'),(66,1660.,'in'),(90,2270.,'lin')]);cam=(cx,KF(t,[(0,905.),(18,905.),(32,951.,'io'),(60,951.),(76,905.,'io')]),KF(t,[(0,3.9),(18,3.9),(32,3.15,'io'),(60,3.15),(76,3.9,'io')]));cam=shake(cam,t,3*math.exp(-(t-60)*.5) if t>=60 else 0);fr,c=dbeg(cam);seesaw(c,cam,a);y=946.
    on=PLX0<bx_<PLX0+PLW;k=max(0.,min(1.,1-(bx_-PLX0)/PLW));lift=78*a*k*dk(y) if on else 0.;y_=y-lift;v=rollx(t+.5)-rollx(t-.5);sl=-.42*a if on else 0.
    bshadow(c,bx_,y_,BR_)
    if abs(v)>6: sg=-1 if v>0 else 1;[dash(c,bx_+sg*(34+30*i),y_-14-13*i,bx_+sg*(90+48*i),y_-14-13*i,3.6,'#FFE9A8',.5) for i in range(3)]
    lean=.10*sin(t*.16);c.save();c.translate(bx_,y_);c.rotate(math.degrees(-sl*.6));c.translate(-bx_,-y_);button3(c,bx_,y_,BR_*1.12,pi/2-lean,1.28+.12*sin(t*.11),(2260-bx_)/BR_,3.4,0.);c.restore()
    if 33<=t<41: [Pen(c,3.).stroke(np.array([(PLX0-14+cos(q)*r*1.2,y-34*a-60*z+sin(q)*r*.6) for q in np.linspace(pi-.6,pi+.6,7)]),3.2*(1-(t-33)/8.)+.5,False,(.4,.4),col='#FFF4DC') for z in(0,1) for r in(16+3*(t-33),30+3*(t-33))]
    if 60<=t<66: [dash(c,PLX0-6,y-50+46*i,PLX0-30-8*(t-60),y-58+52*i,3.6) for i in range(3)];puff(c,PLX0-10,y+20,16,(t-59)/8.,3)
    if t%23<5 and (t<30 or t>62): twinkle(c,bx_+9,y_-BR_*1.9,[4,8,10,7,3][t%23],t*.1,'#FFF1C0',1.2)
    return dend(fr,cam,t)
def watch(t):
    """both of them. Nobody breathes"""
    cam=(2850,610,1.42);fr,c=dbeg(cam);L=KF(t,[(0,(.92,.25)),(16,(.94,.25)),(30,(.86,.55),'io'),(48,(.72,.75),'io')]);fringe(c,cam,SX0,.0,t,peeker(c,cam,t,1.,L),1.)
    if t<20: k=dict(hd='back',hx=80,hy=-296,hr=-.02,nd=-.2,nk=1.2,look=L)
    else: v=KF(t,[(20,0.),(28,1.,'io')]);k=dict(hd='34',hx=100+20*v,hy=-296+40*v,hr=.0+.14*v,look=(-L[0],L[1]))
    k.update(lid=(.0,.0) if t not in(8,9) else (1.,1.),lida=(-.1,-.1),pup=.75,jaw=.08,bag=.62+.02*sin(t*.2),pole=.05,tail=TAILR,snarl=0.);mon(c,MX5,MY5,ms(MY5),1,0,w=4.6,**k);return dend(fr,cam,t)
# ------------------------------------------------------------------ 9: it lies down
BP=(2930.,968.)
def spin(t,T=26,E=66):
    """a coin that runs out: how upright, where it leans"""
    if t<T: return pi/2-.10,1.25
    u=(t-T)/float(E-T);u=min(1.,u);th=(pi/2-.10)*(1-u)**.62;ph=1.25+ (9*u+16*u**3.2+0*u)*1.6;return th if u<1 else 0.,ph
def c9(t):
    cam=KF(t,[(0,(2880,650,1.22)),(22,(2880,652,1.22)),(44,(2930,932,4.1),'io'),(110,(2932,934,4.3))]);fr,c=dbeg(cam);w_=LW*min(1.,2./cam[2])
    x=KF(t,[(0,2230.),(26,BP[0],'out')]);y=KF(t,[(0,1006.),(26,BP[1],'io')]);L=((x-3180)/760.,.7)
    fringe(c,cam,SX0,0.,t,peeker(c,cam,t,1.,(min(.9,max(.45,-L[0]*1.2)),.75)),1.)
    k=dict(hd='34',hx=120,hy=-256,hr=.14,look=(KF(t,[(0,(-.5,.9)),(26,(.65,.85))])),lid=(.0,.0),lida=(-.1,-.1),pup=.75,jaw=.08,bag=.62,pole=.05,tail=TAILR,snarl=0.);mon(c,MX5,MY5,ms(MY5),1,0,w=4.6,**k)
    th,ph=spin(t);bshadow(c,x,y,BR_,1.);j=0
    if 50<=t<66: [Pen(c,2.6).stroke(cr(ellp(x,y+2,BR_*(1.25+.22*i),BR_*(.44+.08*i),16),True),2.2,True,col='#FFE9A8',a=.35) for i in range(2)] if t%4<2 else None
    button3(c,x,y,BR_*1.12,th,ph,(x-2230)/BR_+(.35*(t-26) if 26<t<66 else 17 if t>=66 else 0),3.4)
    if t>=70: q=t-70;q<9 and twinkle(c,x+14,y-14,[6,14,20,24,22,17,11,7,3][q],.1*q,'#FFF1C0',2.6)
    return dend(fr,cam,t)
# ------------------------------------------------------------------ 10: two of them, one button
MX10,MY10=2440.,868.
FX10,FY10=3390.,905.
BMP=('btn',.72,.62,38)                                       # his button, seen from outside: a bump in the cloth
def inpos():
    """where the bump in the bag was drawn last, in the world"""
    import vrumm2 as V;q=V.LASTIN[0] or (-250,-215);return MX10+q[0]*ms(MY10),MY10+q[1]*ms(MY10)
def c10(t):
    """a very small hand, on tiptoe. A very big nose, likewise. They look at each other. Then it's gone, and everybody saw where to"""
    if 12<=t<32: from looks import c10_near;return c10_near(t-12)
    if 46<=t<72: from looks import c10_theft;return c10_theft(t-46)
    OP=46;SL=57;IN=67;SH=69;cam=KF(t,[(0,(2930,712,1.38)),(28,(2926,712,1.42),'io'),(SL,(2924,712,1.45)),(90,(2926,712,1.46))]);cam=shake(cam,t,7*math.exp(-(t-SH)*.5) if t>=SH else 0);fr,c=dbeg(cam);w=LW*.92
    H=KF(t,[(0,(40,-330,-.04)),(8,(40,-330,-.04)),(20,(150,-250,.12),'io'),(32,(176,-196,.13),'io'),(OP-3,(172,-200,.10)),(OP+3,(178,-222,.04),'out'),(SL,(180,-218,.05)),(IN-2,(186,-206,.07),'io'),(SH,(190,-190,.12),'in'),(SH+4,(176,-216,.02),'out'),(99,(170,-226,.0))])
    k=dict(hd='34',hx=H[0],hy=H[1]+2*sin(t*.3),hr=H[2],look=(.72,.85),lid=(.04,.04),lida=(-.08,-.08),pup=.85,jaw=.07,bag=.62+.02*sin(t*.2),pole=.05,tail=TAILR,snarl=0.)
    if 32<=t<46: k.update(look=(.98,-.02),lid=(.0,.0),pup=.6)                                  # oh. You
    if OP-2<=t<IN: k.update(look=(.72,.85) if t<SL+3 else (.78,.55),lid=(.16,.16),lida=(.12,.12))
    if t>=OP: k['jaw']=KF(t,[(OP,.07),(OP+4,.80,'out'),(SL,.74),(IN,.86,'io'),(SH-1,.86),(SH,.0,'in')])
    if t>=IN: k.update(look=(.9,.0) if t>=SH+1 else (.7,.4),lid=(.40,.40) if t>=SH+1 else (.1,.1),lida=(.0,.0))
    if t>=SH: k['bulge']=None;k['jaw']=.0
    d,h,_,f=tiptoe(t,1,3,9);x=3474.-276*d if t<30 else 3198.;y=958.;q=fs(958.)*.98
    R=KF(t,[(0,112.),(9,140.,'io'),(18,150.,'io'),(28,168.,'io'),(46,168.),(50,160.,'io'),(SL+4,160.),(SL+8,206.,'in'),(99,204.)]);hy=KF(t,[(0,-16.),(OP+1,-16.),(OP+5,-50.,'io'),(SL+4,-56.),(SL+8,-2.,'in'),(SH+8,-2.),(SH+12,-44.,'io'),(99,-44.)])
    b=dict(btn=0,mouth='flat',look=(.85,.75),eye=(1.08,1.08),pup=.75,sy=.62+.05*h,sx=1.17-.03*h,lean=.12,bend=.10,earN=(-1.25,-.2,1.),earF=(-.95+.1*h,-.2,1.),hN=(20,-8,'flat',.1),hF=(R-14*h,hy-22*h,'open',-.1),eN=.5,eF=.35,thread=t*.07,fN=(-46,0,0.),fF=(6,-3,0.),turn=1.45,nod=-.15)
    if 32<=t<46: b.update(look=(.70,-.75),pup=.5,mouth='flat' if t<39 else 'smile',earN=(-.7,.3,1.05),earF=(-.2,.3,1.05),turn=1.25,nod=.30)
    if OP<=t<SL+2: b.update(look=(.80,-.45),eye=(1.16,1.16),pup=.45,mouth='flat',earN=(-.30,.1,1.1),earF=(.05,.1,1.1),turn=1.3,nod=.18)                     # that is a large opening
    if t>=SL+2: v=KF(t,[(SL+2,0.),(IN,1.),(99,1.)]);b.update(eye=(1.20,1.20),pup=.45,look=(.80,.60-1.05*v) if t<IN+2 else (.85,.75),earN=(-.25,.1,1.1),earF=(.15,.1,1.1),turn=1.35,nod=.25*v if t<IN+2 else -.10,mouth='o' if t<IN else 'flat',m=.5)
    if t>=SH+13: b.update(look=(.65,-.80),pup=.4,turn=1.2,nod=.32,mouth='o',m=.6)
    # floor: the shadow of the head goes over the button first
    lx,ly=tipm(MX10,MY10,ms(MY10),k,1,225,96);dn=min(1.,max(0.,(H[1]+330)/160.));shadow(c,lx-60,966,(150+80*dn),20+8*dn,a=.10+.30*dn)
    if t<SL: bshadow(c,BP[0],BP[1],BR_);button3(c,BP[0],BP[1],BR_*1.12,0.,.9,17.,3.6)
    if t in range(3,11): twinkle(c,BP[0]+14,BP[1]-14,[8,14,19,21,18,12,8,4][t-3],.1*t,'#FFF1C0',2.4)
    shadow(c,x+4,y+4,170*q,15,a=.42);fluff(c,x,y,q,w,-1,seed=(t//6)%3,**b);mon(c,MX10,MY10,ms(MY10),1,0,w=w,**k)
    if SL<=t<SH:                                             # it trembles, hops, turns round once in the air as if it wanted to say something, and in
        u=min(1.,(t-SL)/float(IN-SL));h_=sin(pi*min(1.,u*1.02));bx_=BP[0]+(lx-22-BP[0])*ez('io',u);by_=BP[1]+(ly-6-BP[1])*u**1.5-120*h_*(1-.35*u);u<.9 and bshadow(c,bx_,BP[1],BR_,.5);button3(c,bx_,by_,BR_*1.12,pi/2*min(1.,u*3),1.2+t*.55,17+t*.6,3.8)
        if .1<u<.95: [dash(c,bx_+(BP[0]-bx_)*v+q_*9,by_+(BP[1]-by_)*v*.8+20,bx_+(BP[0]-bx_)*(v+.3)+q_*9,by_+(BP[1]-by_)*(v+.3)*.8+20,4.4,a=.7) for v,q_ in((.15,-1),(.35,1))]
    if OP+2<=t<SH-1:
        for i in range(6): u=((t*.10+i/6.)%1);x0,y0=BP[0]+70-22*i,BP[1]-4;dash(c,x0+(lx-x0)*u,y0+(ly-y0)*u,x0+(lx-x0)*min(1,u+.22),y0+(ly-y0)*min(1,u+.22),4.,a=.7*sin(pi*u))
    if SL+8<=t<SL+14: hx_,hy_=x-(R+26)*q,y;[dash(c,hx_+sg*(34+5*(t-SL-5)),hy_-4,hx_+sg*(58+9*(t-SL-5)),hy_-14,4.) for sg in(-1,1)]
    return dend(fr,cam,t)
# ------------------------------------------------------------------ 11: down
def c11(t):
    """one swallow. It goes down the neck, through the machine, and drops into the bag. Plop. There it sits"""
    PL=36;cam=(2790,455,2.35) if t<11 else (2500,640,1.75) if t<PL-4 else KF(t,[(PL-4,(2500,640,1.75)),(PL-1,(2235,640,2.85)),(90,(2235,640,2.85))]);cam=shake(cam,t,6*math.exp(-(t-PL)*.4) if t>=PL else 1.5 if 24<=t<PL else 0);fr,c=dbeg(cam);w=LW*.9
    H=KF(t,[(0,(176,-226,.0)),(5,(150,-318,-.34),'io'),(9,(146,-326,-.38)),(13,(176,-262,.10),'in'),(17,(170,-272,.05),'out'),(90,(170,-272,.05))]);bl=KF(t,[(8,1.06),(12,.86,'in'),(24,-.05,'lin')]) if 6<=t<25 else None
    k=dict(hd='34',hx=H[0],hy=H[1],hr=H[2],lips=('puff',KF(t,[(0,0.),(3,1.,'out'),(9,1.05),(12,0.,'in'),(60,0.)])) if t<12 else ('sag',KF(t,[(12,.9),(20,.0,'io'),(60,0.)])),look=(.3,-.6) if t<10 else (.6,.2),lid=(.42,.42) if t<8 else (.96,.96) if t<16 else (.40,.40),lida=(0,0),jaw=.0,bag=.62,pole=.05,tail=TAILR,snarl=0.,bulge=bl)
    if 23<=t<PL-2: j=1 if t%2 else -1;k.update(sx=1+.05*j,sy=1-.05*j,lean=.02*j)                 # rattle, rattle
    if t>=PL-7: k['pole']=.05+.12*sin((t-PL+7)*1.2)*math.exp(-(t-PL+7)*.10)
    if t>=PL-4:
        u=t-(PL-4);z=math.exp(-max(0,t-PL)*.22)*cos(max(0,t-PL)*1.1) if t>=PL else 0.;tt=KF(t,[(PL-4,.18),(PL,BMP[1],'in'),(99,BMP[1])]);k.update(bag=.66+.20*z,bagsway=.30*z,inside=((BMP[0],tt,KF(t,[(PL-4,.15),(PL,BMP[2],'in'),(99,BMP[2])]),BMP[3]*(1+.18*max(0.,z))),))
    mon(c,MX10,MY10,ms(MY10),1,0,w=w,**k)
    gx,gy=inpos();
    if PL<=t<PL+7: [dash(c,gx+cos(a)*62,gy+sin(a)*54,gx+cos(a)*(84+8*(t-PL)),gy+sin(a)*(74+7*(t-PL)),4.4) for a in np.linspace(0,2*pi,9)[:-1]]
    if PL+9<=t<PL+18: i=t-PL-9;gx-=14;gy-=20;twinkle(c,gx,gy,[6,12,18,21,19,15,10,6,3][i],.12*i,'#FFF1C0',2.2)
    return dend(fr,cam,t)
def c12(t):
    """he has seen it"""
    cam=(3150,842,2.65);fr,c=dbeg(cam);x,y=3198.,958.;q=fs(958.)*.98;w=LW*.85;fringe(c,cam,SX0,0.,t);d=KF(t,[(0,0.),(10,0.),(17,1.,'io'),(50,1.)])
    b=dict(btn=0,mouth='o' if t<10 else 'wobble',m=.55 if t<10 else .7,look=KF(t,[(0,(.65,-.80)),(9,(.65,-.80)),(12,(.80,-.62),'io'),(50,(.80,-.62))]),eye=(bl_(t,9)*1.1,)*2,pup=.5,sy=.62+.10*d,sx=1.17-.06*d,lean=.12-.03*d,bend=.08,earN=(-.25-.95*d,.1+.8*d,1.08),earF=(.15+.75*d,.1+.8*d,1.08),hN=(20,-8,'flat',.1),hF=(204-34*d,-44+34*d,'open',-.1),eN=.5,eF=.35,thread=t*.07,fN=(-46,0,0.),fF=(6,-3,0.),turn=1.15,nod=.30,brow=(.12*d,.12*d),browa=(-.32,.28))
    shadow(c,x+4,y+4,170*q,15,a=.42);fluff(c,x,y,q,w,-1,seed=(t//6)%3,**b);return dend(fr,cam,t)
# ------------------------------------------------------------------ 13: a fair offer
def ck_(c,p,q,t=0.,rot=-.05,w=LW*.9,grip=True): crumbck(c,p[0],p[1],90*q/BS,rot);grip and [Pen(c,w).shape(ellp(p[0]+sg*62*q,p[1]+46*q,17*q,15*q),FU) for sg in(-1,1)]
def c13(t):
    """my button, there. Your cookie, here. It looks at the cookie. It has nothing against cookies"""
    if 14<=t<36: from looks import c13_front;return c13_front(t-14)
    if 48<=t<88: return offer(t-48)                          # over its snout, down on him
    if t>=88: from looks_b import c13_no;return c13_no(t-88)    # thank you, no
    cam=cuts(t,[(0,(2850,640,1.10),(2850,642,1.12)),(48,(3010,590,1.46),(3014,594,1.54)),(88,(2850,650,1.12),(2850,652,1.14))]);fr,c=dbeg(cam);q=fs(FY10);y=FY10;x=KF(t,[(0,3560.),(10,FX10,'out')])
    k=dict(hd='34',hx=200,hy=-280+3*sin(t*.2),hr=.05,look=(.9,.10),lid=(.40,.40),lida=(0,0),pup=.85,jaw=.03,bag=.64+.03*sin(t*.2),pole=.05,tail=TAILR,snarl=0.,inside=(BMP,))
    if 14<=t<36: k.update(look=(.85,.25),lid=(.24,.24))
    if 24<=t<33: k.update(look=(-.9,.35),lid=(.2,.2),hr=.02)                                              # that? in there?
    # it bends down to the cookie, sniffs, thinks
    if t>=52: H=KF(t,[(52,(200,-280,.05)),(60,(262,-236,.12),'io'),(80,(262,-236,.12)),(88,(196,-296,-.03),'io'),(120,(196,-296,-.03))]);sn=5*sin((t-62)*1.6) if 62<=t<74 else 0;k.update(hx=H[0]+sn,hy=H[1]-abs(sn)*.6,hr=H[2],look=KF(t,[(52,(.9,.1)),(58,(.85,.55),'io'),(74,(.85,.55)),(77,(.95,-.05),'io'),(83,(.95,-.05)),(87,(-.75,-.25),'io'),(130,(-.75,-.25))]),lid=(lambda v:(v,v))(KF(t,[(52,.30),(58,.12,'io'),(74,.12),(80,.34,'io'),(87,.52,'io'),(130,.52)])))
    if 62<=t<74: k['bag']=.64+.05*sin((t-62)*1.6)
    if 88<=t<94: k.update(jaw=.10 if t<92 else .03)
    # he
    b=dict(btn=0,mouth='flat',look=(.92,-.45),eye=(1.05,1.05),pup=.7,earN=(-.5,.7,1.),earF=(.3,.6,1.),hN=(-84,-30,'rest',0.),hF=(112,-36,'rest',0.),bend=.04,thread=t*.07);cp=(x+150*q,y-88*q);gr=False;rot=.12
    if t<11: a=t*1.3;b.update(fN=(-26+34*cos(a),-20*max(0,sin(a)),0.),fF=(44-34*cos(a),-20*max(0,-sin(a)),0.),lean=.14,mouth='grit',look=(.9,-.3));rot=(FX10-x)/(90*q/BS)*-1.+.12;b['hN']=(-96,-96,'open',2.9);b['eN']=-.6
    if 12<=t<36:                                             # that there
        a=KF(t,[(12,(112,-36,0.)),(17,(176,-150,-.35),'out'),(36,(176,-150,-.35))]);j=12*max(0,sin((t-17)*.9)) if 17<=t<33 else 0;b.update(hF=(a[0]+j,a[1]-j*.5,'point',.0),eF=-.5,over='F',brow=(.12,.12),browa=(.30,-.30),earN=(-.8,.9,1.),earF=(.1,.8,1.),mouth='flat',lean=.05)
        if t>=26: h=KF(t,[(26,(-84,-30,0.)),(31,(6,-80,-2.0),'io'),(40,(6,-80,-2.0))]);b.update(hN=(h[0]+(4*sin(t*1.45) if t>31 else 0),h[1],'point',h[2]+.2),eN=1.1,turn=1.)               # ... belongs here
    if t>=36:
        u=KF(t,[(36,0.),(40,-.12,'io'),(47,1.05,'out'),(50,1.)]);d_=KF(t,[(88,0.),(96,.0),(104,.30,'io'),(130,.36)]);b.update(hN=(60+92*u,-96-26*u+40*d_,'flat',-.2),hF=(120+66*u,-110-20*u+40*d_,'flat',-.3),eN=.6,eF=-.4,over='F',lean=.05+.09*u-.05*d_,mouth='smile' if t<90 else 'flat',brow=(.10,.10),browa=(-.30,.25),earN=(-.4,.5,1.),earF=(.25,.4,1.),look=(.80,-.30));cp=(x-(60+148*u)*q,y-(110+62*u-40*d_)*q);gr=True;rot=-.05+.02*sin(t*.3)
        if t>=90: z=min(1.,(t-90)/8.);b.update(earN=(-.4-.75*z,.5+.4*z,1.),earF=(.25+.75*z,.4+.5*z,1.),look=(.92,-.35))
    fringe(c,cam,SX0,0.,t,None)
    if t<36: ck_(c,cp,q,t,rot,grip=False)
    mon(c,MX10,MY10,ms(MY10),1,0,w=LW if t<48 or t>=88 else LW*.95,**k)
    if 62<=t<74:                                             # it smells good, that much one can say
        lx,ly=tipm(MX10,MY10,ms(MY10),k,1,300,10)
        for i in range(4): u=((t*.13+i/4.)%1);dash(c,cp[0]-70*q-(cp[0]-70*q-lx)*u,cp[1]-30+22*i+(ly-cp[1])*u*.5,cp[0]-70*q-(cp[0]-70*q-lx)*min(1,u+.3),cp[1]-30+22*i+(ly-cp[1])*min(1,u+.3)*.5,4,a=.7*sin(pi*u))
    shadow(c,x+4,y+2,150*q/1.3,15,a=.42);fluff(c,x,y,q,LW,-1,seed=(t//6)%3,**b)
    if t>=36: ck_(c,cp,q,t,rot)
    if t<8: puff(c,x+240*q,y-14,54,(t+1)/9.,3)
    if 14<=t<33 and (t-17)%7<3: gx,gy=inpos();[dash(c,gx+cos(a)*56,gy+sin(a)*48,gx+cos(a)*78,gy+sin(a)*66,4.) for a in np.linspace(0,2*pi,8)[:-1]]
    return dend(fr,cam,t)
# ------------------------------------------------------------------ 14: what's left
def c14(t):
    if 16<=t<46: from looks import c14_away;return c14_away(t-16)
    if t<46:
        cam=(2560,600,.84);fr,c=dbeg(cam);from looks import snap;gx_=snap(t,[(0,40.),(1,190.),(9,400.)],.06);mv=max([0]+[(.5,1.,.5,.2)[t-a] for a in(1,9) if 0<=t-a<4]);X=MX10-gx_;k=dict(hd='side',hx=230+34*mv,hy=-215+16*mv,hr=-.02+.10*mv,look=(.6,.2),lid=(.44,.44),lida=(0,0),jaw=.04,bag=.74,bagsway=-.34*mv+.10*(t in(5,6,13,14)),pole=.12+.22*mv,wheel=gx_*.02,inside=(BMP,),tail=[(-420,-400),(-700,-160),(-1100,-20),(-2000,-10)]);mon(c,X,MY10,ms(MY10),-1,0,w=4.6,**k)
        q=fs(FY10);x,y=FX10,FY10;b=dict(btn=0,mouth='flat',look=(.95,-.1),eye=(bl_(t,20),)*2,pup=.75,hN=(152,-104,'flat',-.2),hF=(186,-114,'flat',-.3),eN=.6,eF=-.4,over='F',lean=.09,earN=(-1.15,.9,1.),earF=(1.0,.9,1.),thread=t*.05);fringe(c,cam,SX0,0.,t);shadow(c,x+4,y+2,150*q/1.3,15,a=.42);fluff(c,x,y,q,LW,-1,seed=(t//8)%3,**b);cp=(x-208*q,y-146*q);crumbck(c,cp[0],cp[1],90*q/BS,-.05);[Pen(c,LW*.9).shape(ellp(cp[0]+sg*62*q,cp[1]+46*q,17*q,15*q),FU) for sg in(-1,1)]
        return dend(fr,cam,t)
    t-=46;cam=(3356,746,2.1);fr,c=dbeg(cam);w=LW*.95;q=fs(FY10);x,y=FX10,FY10;fringe(c,cam,SX0,0.,t);u=KF(t,[(0,0.),(6,0.),(18,1.,'in')]);z=math.exp(-(t-18)*.4)*cos((t-18)*1.3) if t>=18 else 0.
    b=dict(btn=0,mouth='flat',look=KF(t,[(0,(.95,-.1)),(20,(.9,.2)),(27,(.0,.0),'io'),(31,(-.75,.80),'io'),(70,(-.75,.80))]),eye=(bl_(t,24,48),)*2,pup=.8,hN=(152-60*u,-104+76*u,'flat',.1),hF=(186-60*u,-114+80*u,'rest',.1),eN=.6,eF=-.6,over='F' if u<1 else '',lean=.09*(1-u),bend=KF(t,[(18,0.),(32,.10,'io')]),earN=(-1.15,.9+.15*z,1.),earF=KF(t,[(0,(1.0,.9,1.)),(36,(1.0,.9,1.)),(42,(1.55,1.1,1.),'in')]),brow=(.08,.08),browa=(-.34,.30),thread=t*.09,turn=1.)
    if t>=28: a=KF(t,[(28,(92,-28,.1)),(36,(8,-78,-.9),'io')]);b.update(hN=(a[0]-(10 if t<36 else 0),a[1],'flat',a[2]-1.2),eN=1.1)
    shadow(c,x+4,y+2,150*q/1.3,15,a=.42);cx_=x-(208-20*u)*q;cy_=y-146*q+(146-78)*q*u-5*abs(z)*(t>=18)
    fluff(c,x,y,q,w,-1,seed=(t//8)%3,**b);shadow(c,cx_,y+4,84*q*u+2,9*u+1,a=.35*u);crumbck(c,cx_,cy_,90*q/BS,-.05-.22*u);u<1 and [Pen(c,w*.9).shape(ellp(cx_+sg*62*q,cy_+46*q,17*q,15*q),FU) for sg in(-1,1)]
    if 18<=t<26: [dash(c,cx_+sg*70,y-6,cx_+sg*(100+5*(t-18)),y-14,4.) for sg in(-1,1)]
    if t>=40: v=(t-40)/24.;fx,fy=x+(60+34*sin(v*5.))*q,y-(150-150*min(1.,v)**1.2)*q;r=13*q;a=.6*sin(v*5+1);P=Pen(c,w*.7);P.shape(R_([(-16,0),(-6,-9,0),(2,-7),(15,-10,0),(12,3),(3,10),(-7,6,0)],a,fx,fy,q*1.15),FU)      # the first flake
    return dend(fr,cam,t)
def R_(L,a,x=0,y=0,s=1.): ca,sa=cos(a),sin(a);return [(x+(q[0]*ca-q[1]*sa)*s,y+(q[0]*sa+q[1]*ca)*s,*q[2:]) for q in L]
def bl_(t,*T): return min([1.]+[(.05 if abs(t-q)<=1 else .5) for q in T if abs(t-q)<=2])
def c2b(t): return c2(t+12)
SHOTS=[('c1',92),('cA',36),('c2b',58),('c3',138),('c4',124),('cB',26),('c5',62),('c6',58),('c7',64),('c8',130),('c9',82),('c10',88),('c11',60),('c12',28),('c13',106),('c14',108)]
if __name__=='__main__':
    import time;N=dict(SHOTS);q=sys.argv[1] if len(sys.argv)>1 else 'c1';F=[]
    for t in ([int(z) for z in sys.argv[2].split(',')] if len(sys.argv)>2 else range(0,N[q],max(1,N[q]//20))):
        f=np.ascontiguousarray(globals()[q](t)).copy();cv2.putText(f,f'{q} {t}',(20,60),0,2.,(255,255,255),5);F.append(f)
    sheet(F,f'/home/claude/render/{q}.jpg',5 if len(F)>8 else 2,480 if len(F)>8 else 960)
