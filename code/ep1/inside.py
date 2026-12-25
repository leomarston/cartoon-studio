"""Episode 1, "The Button", 3:35 to 4:55: inside the bag. Twelve shots."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from hall import *
from vrumm2 import RU,RUL
SH='#33101A';LW=4.8;ACT=[1]
on2=lambda t:t-t%2
def bl(t,*T):
    """1 = open; shuts for four frames at every time in T"""
    for a in T:
        if a<=t<a+4: return (.35,.05,.05,.5)[int(t-a)]
    return 1.
def cuts(t,L):
    """[(first frame, camera at the start, camera at the end)]: cuts, each with a slow push"""
    for i,(a,p,q) in enumerate(L):
        e=L[i+1][0] if i+1<len(L) else 10**6
        if a<=t<e: return KF(t,[(a,p),(min(e,a+90),q,'lin')])
lwz=lambda cam:LW*min(1.,1.95/cam[2])
_sh0=shadow
def shadow(c,x,y,rx,ry=20,col='#1C1012',a=.40):
    """in here the ground is a hill: the shadow lies on it, follows the slope and never climbs the wall"""
    if abs(y-gy(x))>26: return _sh0(c,x,y,rx,ry,col,a)
    o=y-gy(x);L=[(x-rx*1.42,ry*1.35),(x-rx*1.10,ry*.25),(x-rx*.55,-ry*.55),(x+rx*.30,-ry*.75),(x+rx*.92,-ry*.35),(x+rx*.98,ry*.15),(x+rx*.45,ry*.75),(x-rx*.35,ry*1.05),(x-rx*.95,ry*1.75)];T=[]
    for i,(u,v) in enumerate(L):
        u2,v2=L[(i+1)%len(L)]
        for k in range(5): q=k/5.;X=u+(u2-u)*q;T.append((X,gy(X)+max(1.5,o+v+(v2-v)*q)))
    c.drawPath(topath(np.array(T)),fillp(col,a))
def begin(cam,t,shade=None,crown=True,light=1.,king_=True): fr=Frame('#000000');fr.world(cam);hall(fr.c,cam,t,0.,light,shade);king_ and stagethings(fr.c,crown);return fr,fr.c
def finish(fr,cam,t,n=42,a=.62,front=True): snow(fr.c,cam,t,n);front and hallfront(fr.c,cam,t);fr.end();vigh(fr.c,a);return fr.arr()
THIN=dict(btn=0,hide='c',sx=.74)                              # the thread is used up
def bunny(c,x,t=0,s=1.,flip=1,y=None,sh=True,w=LW,**k):
    q={**THIN,'thread':t*.09,**k};g=gy(x) if y is None else y;sh and shadow(c,x+24*flip*0+16,g+5,112*s*q['sx'],14*s,SH,.5);return fluff(c,x,g+5,s,w,flip,seed=1,**q)
def small(c,x,t=0,s=1.,flip=-1,y=None,sh=True,w=LW,**k): g=gy(x) if y is None else y;sh and shadow(c,x+6,g+5,44*s*(1-.3*min(1,k.get('up',0)/60.)),8*s,SH,.5);return mote(c,x,g+5,s,w,flip,seed=2,**k)
from props_b import lintbit
def flakes(c,ev,t,col=FU,life=70):
    """what he loses: small tufts that take their time. ev=(start,x,y,vx,size)"""
    for e,x,y,vx,r in ev:
        d=t-e
        if 0<=d<life:
            X=x+vx*d+14*sin(d*.11+e);Y=y-10*sin(min(1,d/12.)*pi)+.016*d*d*1.2;r_=r*min(1,(d+3)/5.)*(1-.6*max(0,(d-life+16)/16.));a=.5*sin(d*.09+e);lintbit(c,X,Y,r_*1.15,a,min(3.2,max(1.,r_*.22)),int(e),col)
CM=np.array([[.60,.09,.08,0],[.07,.64,.12,0],[.12,.16,.78,8]],np.float32)
from poses import P as PO,blend
from special import special,D as DR_,mix as dmix,sarm,shand
from hide import hide
def cold(f,k):
    """when the button is gone the warmth goes out of the hall"""
    return f if k<=0 else cv2.addWeighted(cv2.transform(f,CM),min(1.,k),f,1-min(1.,k),0)
def threads(c,x,y,t,s=1.): [Pen(c,3.4).line([(x+q*s,y),(x+q*3*s,y+14*s+3*sin(t*.1+q)),(x+q*2*s,y+34*s),(x+q*4*s,y+46*s+4*sin(t*.1+q))],3.,(0,.4),'#C9A24A') for q in(-3,4)]
def back(c,x,y,s=1.,w=LW,t=0,look=0.,sx=.9,sy=1.,earN=(-.42,-.1,1.),earF=(.30,.2,1.)):
    """Fluff from behind. look: 0 straight ahead, 1 right up into the vault"""
    c.save();c.translate(x,y);c.scale(s,s);W=bender(0.,210.,0.,sx,sy*(1-.05*look),-.10,0.);P=Pen(c,w/s,W,1);[foot(P,*f) for f in((26,0,0.,.9),(-28,0,0.,-.9))]
    if look<.5: ear(P,-34,-196,*earN);ear(P,30,-196,*earF)
    B=P.shape([(-q[0],*q[1:]) for q in body(.3*sin(t*.05),1)],FU);[P.line([(-a_,b_) for a_,b_ in L[0]],P.w*.8,(.45,.55)) for L in FUZZ];[P.line(L,P.w*.8,(.45,.55)) for L in([(-50,-120),(-42,-112),(-42,-100)],[(-20,-70),(-10,-66),(-6,-56)],[(20,-150),(28,-144),(30,-132)])]
    if look>=.5: ear(P,-36,-170,-1.0+.05*sin(t*.07),-.9,1.);ear(P,34,-172,.92-.05*sin(t*.07),.9,1.)          # the head lies back, the ears hang
    P.shape([(-18,-34),(-30,-50),(-14,-60),(-8,-76,0),(4,-62),(22,-60),(24,-44),(32,-32,0),(10,-24)],LI);P.shape([(-94,-66),(-110,-48),(-104,-30),(-90,-34),(-82,-52)],FU,P.w*.9);P.shape([(94,-66),(108,-48),(102,-30),(88,-34),(80,-52)],FU,P.w*.9);clip_(P,*(W(np.array([[62.,-64.]]))[0]),.5,.9);c.restore()

# ------------------------------------------------------------------ 1: through the neck
def i1(t):
    fr=Frame('#120A12');c=fr.c;cx,cy=960+90*sin(t*.13),520+50*cos(t*.17);ph=(t*.55)%1;red=ez('in',t/36.);n=15
    for k in range(n,-1,-1):
        r=46*1.42**(k-ph);u=k/float(n);X=cx+(960-cx)*u*1.1;Y=cy+(540-cy)*u*1.1;w=skia.Path();col=mix(mix('#4A4553','#1D1A25',.34+.44*((k+int(t*.55))%2)),'#8E3B3F',red*.55*(1-u*.4));c.drawPath(circle(X,Y,r*1.12,r),fillp(col));Pen(c,3+r*.012).stroke(np.array([(X+r*1.12*cos(a),Y+r*sin(a)) for a in np.linspace(0,2*pi,60,endpoint=False)]),3+r*.012,True,col='#100B14')
    c.drawPath(circle(cx,cy,34,30),fillp('#07040A'));s=KF(t,[(0,.50),(30,1.30,'in'),(36,2.4,'in')]);x=KF(t,[(0,cx),(36,960)]);y=KF(t,[(0,cy+60),(30,820),(36,1160,'in')])
    c.save();c.translate(x,y);c.rotate(math.degrees(.34*sin(t*.33)));fluff(c,0,0,s,5.4,1,seed=(t//3)%4,**{**THIN,'sx':.70,'sy':1.12},mouth='scream',m=.9+.15*sin(t),eye=(1.2,1.18),pup=.45,look=(.05,.3),brow=(.3,.3),browa=(-.35,.3),earN=(-.12+.12*sin(t*1.3),.1,1.25),earF=(.10+.12*sin(t*1.3+1),-.1,1.25),hN=(-120,-190+8*sin(t*1.5),'open',-.2),hF=(150,-196-8*sin(t*1.5),'open',.2),eN=-.9,eF=.9,fN=(-40,16+8*sin(t),-.3),fF=(56,12-8*sin(t),.3));c.restore()
    for i in range(16): a=hs(i,3)*2*pi;u=(hs(i,5)-t*.05)%1;r=90+900*u*u;c.drawPath(ribbon([(960+cos(a)*r,540+sin(a)*r*.8),(960+cos(a)*(r+120*u+20),540+sin(a)*(r+120*u+20)*.8)],[2,3+9*u],2),fillp('#E9DCC4',.55))
    if t>=33: c.drawColor(C('#C9584A',(t-32)/4.))
    vigh(c,.7);return fr.arr()
# ------------------------------------------------------------------ 2: down into the dust
def mound(c,x,u,k=1.):
    """dust thrown up around him, in front"""
    g=gy(x);w=170*k;h=46*u;X=cr([(x-w*1.5,gy(x-w*1.5)+3,1),(x-w,g-h*.5),(x-w*.55,g-h*1.05),(x-w*.12,g-h*.62),(x+w*.30,g-h*1.1),(x+w*.8,g-h*.55),(x+w*1.4,gy(x+w*1.4)+3,1)],False,7);c.drawPath(topath(np.vstack([X,[(x+w*1.4,gy(x+w*1.4)+30),(x+w*.7,gy(x+w*.7)+34),(x,gy(x)+36),(x-w*.7,gy(x-w*.7)+34),(x-w*1.5,gy(x-w*1.5)+30)]])),fillp(B_.fl3));Pen(c,4.6).stroke(X,5.,False,(.12,.12),col=B_.line)
def i2(t):
    x=170;cam=KF(t,[(0,(250,-300,1.10)),(7,(250,-300,1.10)),(9,(244,-226,1.18)),(70,(244,-226,1.18))]);k=(hs(t,1)-.5)*30*math.exp(-(t-8)*.25) if t>=8 else 0;cam=(cam[0],cam[1]+k,cam[2]);fr,c=begin(cam,t);g=gy(x)
    dig=KF(t,[(8,232.),(30,226.),(38,226.),(43,96.,'back'),(47,104.),(56,104.),(61,-6.,'back'),(66,0.)])
    if t<8:
        yy=KF(t,[(1,-1000.),(7,g-150.,'lin'),(8,g+120.,'lin')])
        with stretch(c,x,yy,pi/2,1.35): bunny(c,x,t,y=yy,sh=False,mouth='scream',m=1.,eye=(1.2,1.2),pup=.4,earN=(-.05,0,1.2),earF=(.05,0,1.2),hN=(-90,-210,'open',0.),hF=(110,-214,'open',0.),eN=-.8,eF=.8,sx=.84)
    else:
        c.save();c.clipRect(skia.Rect(-3000,-3000,3000,g+6));q=dict(mouth='flat',puff=0.)
        tw=lambda a:KF(t,[(18,0.),(21,a,'back'),(26,a),(29,-a*.8,'back'),(36,-a*.8),(38,0.)])
        q.update(earN=(-.22+tw(.42),.12,1.),earF=(.16+tw(.36),.10,1.),hN=(-104,-60,'rest',.3),hF=(126,-60,'rest',-.2),eN=.8,eF=-.8)
        if t>=38: q.update(eye=(bl(t,38,51),)*2,look=KF(t,[(44,(.1,.1)),(47,(-.7,0.)),(51,(-.7,0.)),(54,(.6,-.1)),(60,(.3,-.3)),(66,(.5,-.9))]),earN=(-.5,.6,1.),earF=(.44,-.4,1.))
        if 47<=t<56: j=sin(t*1.45);q.update(rot=.05*j,sway=2.*j,earN=(-.5+.4*j,.6*j,1.),earF=(.44+.4*j,-.5*j,1.),eye=(.05,.05))
        if t>=61: q.update(mouth='o' if t>63 else 'flat',m=.5)
        bunny(c,x,t,y=g+dig,sh=False,**q);c.restore();mound(c,x,KF(t,[(8,2.4,'out'),(14,1.),(43,1.),(46,1.5),(56,1.1),(64,.55)]))
        [puff(c,x+dx,g-20-20*(i%2),r,(t-8-i*.5)/22.,i,col='#A08A9B',sh='#7A6177') for i,(dx,r) in enumerate(((-150,90),(-60,120),(60,130),(150,95),(0,150)))]
        crumbs(c,[(8+int(3*hs(i,7)),x+(i-6)*22+30*hs(i,8),g-30-70*hs(i,9),(i-6)*2.6,-7-13*hs(i,2),2.5+5*hs(i,3)) for i in range(13)],t,g=.8,col='#A08A9B',floor=g+10,life=26)
    flakes(c,[(48+i*1.5,x+(-60 if i%2 else 80)+20*hs(i,1),g-150-60*hs(i,2),(-2.2 if i%2 else 2.4)*(1+hs(i,3)),9+6*hs(i,4)) for i in range(7)],t)
    return finish(fr,cam,t,30)
# ------------------------------------------------------------------ 3: the hall
def i3(t): from acts import i3;return i3(t)                       # near, his eyes, far, tiny: cuts, no zoom
def i3_(t):
    cam=KF(t,[(0,(200,-190,1.55)),(16,(200,-196,1.52)),(104,(330,-1075,.385),'io'),(176,(350,-1100,.372))]);sh=None;fr,c=begin(cam,t,shade=sh);up=ez('io',(t-8)/22.)
    shadow(c,190,gy(170)+5,104,14,SH,.5);back(c,170,gy(170)+5,1.,LW,t,look=up,earN=(-.42+.02*sin(t*.08),-.1,1.),earF=(.30-.02*sin(t*.08),.2,1.))
    flakes(c,[(26,230,-140,.7,9),(70,110,-150,-.6,10),(128,240,-120,.6,9)],t);return finish(fr,cam,t,90,.7)
# ------------------------------------------------------------------ 4: the king
def walk(t,sp=.52,lift=26,st=44):
    a=t*sp;f=lambda q:(st*cos(q)+8,-3-lift*max(0,sin(q)),-.45*sin(q)-.05);return dict(fN=f(a),fF=f(a+pi),up=7*abs(sin(a)),rot=.03*sin(a),hN=(-92-20*sin(a),-52,'fist',.3),hF=(116+20*sin(a),-54,'fist',-.1),eN=.8,eF=-.8)
def i4(t):
    if 40<=t<62: from looks_a import i4_top;return i4_top((t-40)*1.45)
    if t>=62: from acts6 import i4_crown;return i4_crown(t-62)            # what the king sees
    cam=(118,-165,1.57) if t<84 else KF(t,[(84,(118,-165,1.57)),(92,(190,-190,1.48),'io')]);fr,c=begin(cam,t,king_=False)
    for x,r,a,f in((-420,40,.05,.40),(-352,38,-.12,.42),(-385,36,.02,.40),(620,38,-.18,.42)): coin(c,x,gy(x)-(14 if x==-385 else 0)+10,r,a,f)
    die(c,330,gy(330)-14,1.05,-.18);thing(c,'domino',-250,gy(-250)-36,.42,1.1)
    x=KF(t,[(0,268.),(12,206.,'lin'),(200,206.)]);b=dict(mouth='smile',eye=(bl(t,16,74),)*2,look=(.45,-.1),earN=(-.36,.3,1.),earF=(.26,.2,1.),hN=(-96,-40,'rest',.2),hF=(120,-44,'rest',-.1),eN=.8,eF=-.8)
    if t<12: import gait;[b.setdefault(q,THIN.get(q,1.)) for q in('sx','sy')];x=gait.on(b,gait.gait(t,0,268.,206.,2,6,1.,-1))
    bw=KF(t,[(20,0.),(28,1.,'io'),(40,1.),(47,0.,'io')])                                                             # he bows as he bows to every single thing at home
    if bw>0: b.update(bend=.62*bw,lean=.10*bw,look=(.45-.2*bw,-.1+.7*bw),eye=((1-.95*bw),)*2 if bw>.5 else b['eye'],hN=(-96+110*bw,-40-34*bw,'flat',.2),hF=(120-190*bw*0+20*bw,-44-10*bw,'open',.2*bw),earN=(-.36+.9*bw,.3+.6*bw,1.),earF=(.26+.8*bw,.2+.6*bw,1.),over='')
    sl=KF(t,[(30,0.),(35,1.,'in'),(38,.86),(62,.86),(68,0.,'io')])                                                   # the wind of the ears: the crown slides over the eyes
    if 50<=t<72: a=KF(t,[(50,(120,-44,0.)),(58,(150,-150,-.2),'io'),(62,(152,-148,-.2)),(68,(156,-178,-.3),'io'),(72,(130,-70,0.),'io')]);b.update(hF=(a[0]+16,a[1]-6,'point',a[2]),eF=-.6,look=(.8,-.15),mouth='flat' if t<64 else 'smile')
    if t>=80: b.update(look=KF(t,[(80,(.45,-.1)),(86,(-.85,-.3),'io')]),earN=KF(t,[(80,(-.36,.3,1.)),(86,(-.9,-.3,1.05),'back')]),earF=KF(t,[(80,(.26,.2,1.)),(86,(-.2,-.2,1.05),'back')]),mouth='o' if t>84 else 'smile',m=.4)
    kx,ky=-40,gy(-40)+8;shadow(c,kx-20,ky+2,96,12,SH,.5);T=lambda q:R_([q],.03,kx,ky,.98)[0];fx_=1;ry=-192+30*sl;ra=-.10+.22*sl*(1 if t<62 else 1)
    c.save();c.translate(2*kx,0);c.scale(-1,1);ring(c,*T((-6,ry-4)),1.03,ra,4.6,False);knight(c,kx,ky,.98,.03);ring(c,*T((-6,ry)),1.03,ra,4.6,True);c.restore()
    bunny(c,x,t,flip=-1,**b)
    flakes(c,[(30,190,-150,-.6,9),(66,270,-120,.7,9)],t);return finish(fr,cam,t,30)
# ------------------------------------------------------------------ 5: up the hill
def star(c,x,y,r,t,col='#F9E7B0'):
    k=.75+.25*sin(t*.5);P=[]
    for i in range(8): a=i*pi/4+.12*sin(t*.07);rr=r*k if i%2==0 else r*.16;P.append((x+cos(a)*rr,y+sin(a)*rr*1.15))
    c.drawPath(topath(np.array(P)),fillp(col))
def i5(t):
    if 72<=t<96: from looks_b import i5_crest;return i5_crest(t-72)   # from behind the thing that glitters
    if ACT[0]: from acts import i5;return i5(t)                  # three goes, none of them a walk
    cam=KF(t,[(0,(1010,-330,.86)),(96,(1090,-360,.98),'io')]);fr,c=begin(cam,t);slip=KF(t,[(44,0.),(50,60.,'in'),(54,64.),(66,0.,'io')]);x=KF(t,[(0,560.),(44,900.,'lin'),(54,900.),(96,1190.,'lin')])-slip;g=gy(x);sl=atan2(gy(x+30)-gy(x-30),60.)
    b=dict(mouth='flat',look=(.8,-.35),eye=(bl(t,20,70),)*2,earN=(-.75,.2,1.),earF=(-.25,.2,1.),lean=.16);b.update(walk(t,.60,30,46))
    if 44<=t<56: b.update(mouth='grit',hN=(-60,-10,'open',.5),hF=(150,-20,'flat',.4),fN=(-60,6,.3),fF=(10,4,.3),up=0,lean=.34,eye=(1.1,1.1),earN=(.3,.4,1.),earF=(.6,.4,1.),look=(.7,.2));[puff(c,x-40-26*i,g+6,34,(t-45-i)/12.,i,col='#A08A9B',sh='#7A6177') for i in range(4)]
    c.save();c.translate(x,g);c.rotate(math.degrees(sl*.55));c.translate(-x,-g);bunny(c,x,t,**b);c.restore()
    flakes(c,[(4+i*9,560+i*36,gy(560+i*36)-90-40*hs(i,2),-.8-.5*hs(i,1),9+4*hs(i,3)) for i in range(10)],t,life=90);star(c,1462,-372,46+12*sin(t*.3),t);star(c,1462,-372,22,t+9,'#FFFFFF')
    return finish(fr,cam,t,60)
# ------------------------------------------------------------------ 6: the button blinks
PX=1452.
def dust(c,x,y,w,h,seed=0):
    X=cr([(x-w,y+4),(x-w*.6,y-h*.5),(x-w*.2,y-h*(.9+.1*sin(seed))),(x+w*.25,y-h*.8),(x+w*.65,y-h*.46),(x+w,y+4)],False,7);S=topath(np.vstack([X,[(x+w,y+10),(x-w,y+10)]]));c.drawPath(S,fillp('#C39A98'));c.save();c.clipPath(S,doAntiAlias=True);c.drawPath(topath(np.vstack([X,(X+np.array([-6,8]))[::-1]])),fillp('#E0B9A2'));c.restore();Pen(c,2.6).stroke(X,2.8,False,(.15,.15),col=B_.line)
def bighand(c,x,y,rot,kind,s=1.,frm=None,w=LW*.62,mir=1): P=Pen(c,w,None,1);S=frm or (x-220,y-90);arm(P,S,(x,y),.35,kind,rot,mir,s,(26,22,18))
HX=1196.
def reacher(c,t,H,kind,rot,w,x=HX,**k):
    """he stands there himself, at the left edge, and reaches over: H = the hand in the world"""
    g=gy(x)+5;lean=.16+.0006*max(0,H[0]-x-150);b=dict(hF=(H[0]-x,H[1]-g,kind,rot),eF=-.35,lean=lean,bend=.10,hN=(-92,-40,'rest',.2),eN=.8,mouth='flat',look=(.9,.05),eye=(bl(t,30,84),)*2,earN=(-.70,.6,1.),earF=(.05,.5,1.),turn=1.5);b.update(k);bunny(c,x,t,y=g-5,w=w,**b)
def i6up(t):
    """the first look, from down there. t = 80..122"""
    cx=1450.;cam=(1422,-516,2.36);fr=Frame('#000000');fr.world(cam);c=fr.c;c.save();c.translate(2*cx,0);c.scale(-1,1);hall(c,(2*cx-cam[0],cam[1],cam[2]),t,0.,1.,None);c.restore();w=lwz(cam)
    k=KF(t,[(80,0.),(88,1.,'io'),(300,1.)]);tr=1.2*sin(t*1.46)*(t<100);a=dict(DR_['down']);h=KF(t,[(80,0.),(98,1.,'io'),(300,1.)]);o=bl(t,92,112);to=KF(t,[(103,0.),(106,1.,'back'),(300,1.)])
    a['aF']=[(72,-80),(70-2*h,-46+8*h),(92+20*h+tr*.6,-30-34*h)];a['hF']=('point',.55-.05*h,1,1.1);a['order']=('hair','earF','earN','body','spot','face','armN','armF');a['aN']=[(-104,-70),(-146,-44),(-142,-4)];a['ey']=[(*q[:5],q[5]*o*(1.06 if t<104 else 1.16),*q[6:]) for q in a['ey']];a['mouth']='o' if t<106 else 'smile';a['m']=.5+.4*k;a['mz']=(0,-74,0.,1.18,.95,1.0);a['sy']=.90+.10*k-.03*to;a['eN']=[(x_-10*to*i,y_) for i,(x_,y_) in enumerate(a['eN'])];a['eF']=[(x_+8*to*i,y_+(10*i*to)) for i,(x_,y_) in enumerate(a['eF'])]
    X,Y=1340.,-352.;shadow(c,X+10,Y+4,170,20,SH,.5);special(c,X,Y,a,1.42,w,1)
    # its back, close to us; it holds up a hand
    mx,my=1700.,-262.;r=KF(t,[(86,0.),(103,1.,'io'),(300,1.)]);tip=(X+(150-54*h+tr)*1.42+92,Y+(-54)*1.42+40);S_=2.05;q=dict(button=False,tuft=KF(t,[(80,(-.1,-.5,1.12)),(96,(-.35,-.6,1.2),'io'),(104,(-.35,-.6,1.2)),(108,(.2,.5,1.1),'back'),(300,(.2,.5,1.1))]),lean=.06*r,hN=(-30-15*r,-22-60*r),sway=.5*sin(t*.2));mote(c,mx,my,S_,w*1.05,1,seed=2,**q)
    if 104<=t<112: px,py=mx-47*S_-6,my-88*S_;[dash(c,px+cos(v)*16,py+sin(v)*16,px+cos(v)*(30+3*(t-104)),py+sin(v)*(30+3*(t-104)),3.4,'#F6E3A8') for v in np.linspace(-2.8,-.3,5)]
    snow(c,cam,t,14);fr.end();vigh(c,.62);return fr.arr()
def i6(t):
    if 20<=t<40: from looks_b import i6_rim;return i6_rim(t-20)       # does this belong to anybody?
    if t<66: from acts import i6a;return i6a(t)                  # he wants it, and first he looks whether anybody is looking
    if t>=80: return i6up(t)
    cam=KF(t,[(0,(1408,-404,3.0)),(60,(1412,-404,3.15)),(76,(1400,-416,2.75),'io'),(120,(1398,-416,2.8))]);fr,c=begin(cam,t,king_=False);g=gy(PX)+5
    up=KF(t,[(66,46.),(72,-26.,'out'),(77,0.,'in'),(200,0.)]);sq=KF(t,[(71,1.),(73,1.16),(77,.84),(81,1.06),(86,1.)]);o=bl(t,40,57,62,98) if t>=40 else 1.
    q=dict(eye=(o,o),tilt=KF(t,[(66,-.5),(74,0.)]),look=KF(t,[(66,(0.,-.2)),(80,(0.,0.)),(86,(.9,-.5),'io'),(200,(.9,-.5))]),tuft=KF(t,[(66,(.9,1.9,.4)),(72,(.2,.3,1.35),'back'),(77,(.5,1.2,1.)),(82,(.1,.5,1.12)),(88,(.25,.7,1.))]),sy=sq,sx=2-sq)
    if t<40: q['look']=(0,0)
    if 78<=t<88: j=sin(t*1.46);q.update(rot=.10*j,sway=1.5*j)
    if t>=88: r=KF(t,[(88,0.),(98,1.,'io')]);q.update(lean=.16*r,hF=KF(t,[(90,(38,-26)),(104,(64,-56),'io'),(200,(64,-56))]))
    if t<67:                                                     # only the button looks out of the dust, tilted
        j=KF(t,[(57,0.),(59,-4.),(61,0.),(63,-6.),(67,-12.)]);c.save();c.clipRect(skia.Rect(1000,-2000,2000,g-1));button(Pen(c,LW*.62),PX+28,g-10+j,20.5,.42,None if t<40 else (o,o),(0,0),(0,0) if t<48 else (-.7,-.3),flat=.92);c.restore();dust(c,PX+4,g+2,34,13,2);dust(c,PX+54,g+3,40,17,1)
    else: small(c,PX+30,t,flip=-1,y=g-5+max(0,up)*.4,sh=True,up=max(0,-up),w=LW*.62,**q)
    if 67<=t<74: dust(c,PX+28,g,KF(t,[(66,70.),(70,120.)]),KF(t,[(66,32.),(74,2.)]),1)
    crumbs(c,[(67+int(2*hs(i,6)),PX+28+(i-4)*9+8*hs(i,7),g-12-20*hs(i,8),(i-4)*1.1,-3-5*hs(i,2),1.4+2.4*hs(i,3)) for i in range(9)],t,g=.55,col='#A08A9B',floor=g,life=20)
    H=KF(t,[(2,(1210,-560,.5)),(24,(1372,-424,.2),'io'),(39,(1392,-414,.2)),(43,(1376,-426,.0),'out'),(60,(1374,-426,.05)),(68,(1330,-452,-.1),'out'),(84,(1336,-440,.1)),(96,(1366,-404,.35),'io'),(200,(1366,-404,.35))]);kind='open' if t<84 else 'flat';u_=KF(t,[(0,0.),(66,0.),(70,1.,'out'),(80,.5),(96,.2,'io')]);reacher(c,t,(H[0]+1.5*sin(t*.2),H[1]),kind,H[2],LW*.62,look=(.85,.25) if t<67 else (.95,.15),eye=(1.,1.) if t<40 else (1.18,1.18) if t<66 else (1.28,1.28) if t<86 else (bl(t,104),)*2,mouth='flat' if t<40 else 'o',m=.35+.4*u_,earN=(-.70+.5*u_,.6-.6*u_,1.+.1*u_),earF=(.05,.5-.5*u_,1.+.1*u_),lean=.18-.22*u_)
    if t<38: star(c,PX+38,g-24,20*(1-t/60.),t)
    return finish(fr,cam,t,26,front=False)
# ------------------------------------------------------------------ 7: the mirror
FX,MX=1262.,1512.
def i7(t):
    if t<26: from acts3 import i7_touch;return i7_touch(t)          # his own face. Nearer. Tock
    if 62<=t<78: from acts2 import i7_wave;return i7_wave(t-62)       # so that is a hand. Large
    if 116<=t<146: from acts2 import i7_bow;return i7_bow(max(0,t-118))      # over his back
    cam=cuts(t,[(0,(1370,-430,2.15),(1376,-428,2.25)),(35,(1420,-398,3.5),(1420,-398,3.5)),(62,(1392,-466,1.80),(1392,-464,1.84)),(77,(1486,-392,3.0),(1484,-392,3.1)),(117,(1390,-452,1.86),(1384,-452,1.92))]);w=lwz(cam);fr,c=begin(cam,t);br=.012*sin(t*.12)
    b=dict(mouth='flat',eye=(bl(t,8,96),)*2,look=(.75,.45),earN=(-.36,.3,1.),earF=(.24,.2,1.),hN=(-98,-36,'rest',.2),hF=(120,-40,'rest',-.1),eN=.8,eF=-.8,sy=1+br)
    q=dict(eye=(bl(t,16,72),)*2,look=(.8,-.6),tuft=(.25+.05*sin(t*.1),.7,1.),sy=1-br*1.5)
    a=KF(t,[(22,0.),(30,1.,'back'),(46,1.),(54,0.,'io')]);b.update(rot=.20*a,look=(.75-.1*a,.45),earN=(-.36+.5*a,.3+.4*a,1.),earF=(.24+.4*a,.2+.4*a,1.))
    m=KF(t,[(36,0.),(43,1.,'back'),(52,1.),(56,1.7,'in'),(60,0.,'back')]);q.update(rot=.34*m,tuft=(.25+.6*m,.7+.5*m,1.),fN=(-13,-8*max(0,m-1)))
    w_=KF(t,[(64,0.),(70,1.,'back'),(86,1.),(92,0.,'io')])                                                          # he waves with his hand
    if w_>0: b.update(hF=(120+34*w_,-40-190*w_,'open',.35*sin(t*.9)*w_),eF=.6,mouth='smile')
    f_=KF(t,[(78,0.),(84,1.,'back'),(96,1.),(100,1.25),(104,0.,'in')])                                              # the little one waves with a foot
    if f_>0: q.update(fN=(-13-24*f_,-34*f_+6*sin(t*.95)*f_),rot=-.20*f_,tuft=(-.1,-.4,1.1),hN=(-34,-18),hF=(38,-30))
    if 102<=t<116: r=KF(t,[(102,-.25),(106,-1.5,'in'),(110,-1.35),(116,0.,'back')]);q.update(rot=r,up=6*sin(pi*min(1,(t-102)/6.)),eye=(1.3,1.3),fN=(-20,-10),fF=(22,-12),tuft=(-.8,-.8,1.1))
    bw=KF(t,[(118,0.),(126,1.,'io'),(138,1.),(146,0.,'io')])
    if bw>0: b.update(bend=.60*bw,look=(.5,.45+.4*bw),eye=(1-.95*bw if bw>.6 else 1.,)*2,hN=(-98+112*bw,-36-34*bw,'flat',.2),hF=(120+24*bw,-40-14*bw,'open',.2*bw),earN=(-.36+.95*bw,.3+.6*bw,1.),earF=(.24+.85*bw,.2+.6*bw,1.),mouth='smile')
    if 134<=t<172:                                               # bows, bows on, and goes right over
        u=KF(t,[(134,0.),(142,.95,'io'),(146,1.05),(156,2*pi+.25,'in'),(160,2*pi-.12),(164,2*pi)]);dx=KF(t,[(142,0.),(158,-74.,'io'),(200,-74.)]);q.update(rot=u,eye=(1.,1.) if t>158 else (.1,.1) if t<146 else (1.25,1.25),tuft=(.2+.5*sin(u),.8,1.1),hN=(-34,-14),hF=(36,-14),up=26*sin(pi*min(1,max(0,(t-144)/13.))),by=-39.)
        if 146<=t<158: q['cyc']=1
    dx=KF(t,[(142,0.),(158,-74.,'io'),(200,-74.)])
    if t>=164: q.update(up=30*abs(sin((t-164)*.42)),hN=(-40,-58),hF=(44,-60),eye=(1.15,1.15),tuft=(.2+.5*cos((t-164)*.42),.6,1.1),sy=1+.08*cos((t-164)*.84))
    if t>=158: l_=ez('out',(t-158)/6.);b.update(mouth='laugh',m=.9+.15*sin(t*.9),eye=(.05,.05),sy=1+.035*sin(t*.9),sx=.90-.03*sin(t*.9),hN=(-64+30*0,-66,'fist',-.3),hF=(96,-62,'fist',2.6),eN=.9,eF=-.9,over='F',bend=-.10*l_,earN=(-.6+.1*sin(t*.9),.5,1.),earF=(.42+.1*sin(t*.9+1),.4,1.))
    if t>=176: b.update(mouth='smile',eye=(bl(t,182),)*2,sy=1.,sx=1.,bend=0.,over='',look=(.8,.4),hN=(-98,-36,'rest',.2),hF=(120,-40,'rest',-.1),earN=(-.36,.3,1.),earF=(.24,.2,1.));q.update(up=0.,sy=1.,hN=(-46,-54),hF=(50,-56),tuft=(-.1,.2,1.15))   # and then both of them just look
    r=q.get('rot',0.);abs(r)<.5 and shadow(c,MX+6,gy(MX)+5,44*(1-.3*min(1,q.get('up',0)/60.)),8,SH,.5)
    if t<62:                                                     # flat on his belly in front of it; whoever tilts his head gets a tilted head back
        kk=.5-.5*cos(t*.16);e=dmix(DR_['bellyA'],DR_['bellyB'],a);o=bl(t,8,58);e['ey']=[(*v[:5],v[5]*o,*v[6:]) for v in e['ey']];e['lN']=dmix({'l':DR_['bellyA']['lN']},{'l':DR_['bellyB']['lN']},kk)['l'];e['lF']=dmix({'l':DR_['bellyA']['lF']},{'l':DR_['bellyB']['lF']},kk)['l'];sl_=atan2(gy(FX+70)-gy(FX-90),160.);e['rot']=sl_;shadow(c,FX-20,gy(FX-20)+5,150,14,SH,.5);special(c,FX-18,gy(FX-18)+6,e,1.,w,1)
    else: bunny(c,FX,t,w=w,**b)
    cy=q.pop('cyc',0);r=q.pop('rot',0.)
    if abs(r)>.6:                                                # turning over: round its own middle, not round its feet
        x=MX+dx;g=gy(x)+5;shadow(c,x+6,g,44,8,SH,.5);c.save();c.translate(x,g-36-q.get('up',0));c.rotate(-math.degrees(r));q['up']=0;mote(c,0,36,1.,w,-1,seed=2,**q);c.restore()
    else: small(c,MX+dx,t,rot=r,w=w,sh=abs(r)>=.5,**q)
    flakes(c,[(60,1320,-560,.6,9),(150,1200,-520,-.6,10),(170,1330,-520,.8,9)],t);return finish(fr,cam,t,34)
# ------------------------------------------------------------------ 8: mine
MX2=MX-74.
def i8(t):
    if 30<=t<60: from acts2 import i8_match;return np.ascontiguousarray(i8_match(t-30)[:,::-1]) if t<44 else i8_match(t-30)    # here something is missing (he looks to the right here). And there it is
    if t>=98: from shoulder import shoulder;return shoulder(t-98)                                              # by B
    cam=cuts(t,[(0,(1356,-444,2.75),(1356,-444,2.75)),(30,(1268,-452,2.75),(1270,-450,2.85)),(54,(1424,-396,3.3),(1426,-396,3.5))]);w=lwz(cam);fr,c=begin(cam,t,king_=False);br=.012*sin(t*.12)
    b=dict(mouth='smile',eye=(bl(t,10,96),)*2,look=(.2,.5),earN=(-.36,.3,1.),earF=(.24,.2,1.),hN=(-98,-36,'rest',.2),hF=(116,-60,'open',-.1),eN=.8,eF=-.8,sy=1+br);q=dict(eye=(bl(t,30,84),)*2,look=(.8,-.6),tuft=(.25+.05*sin(t*.1),.7,1.))
    # a flake leaves his hand; he looks after it
    if t<28: b.update(hF=(128,-104,'open',.1),look=KF(t,[(0,(.6,.3)),(10,(.7,.0),'io'),(24,(.9,-.6))]),mouth='smile' if t<12 else 'flat')
    if t>=28: b.update(look=KF(t,[(28,(.9,-.6)),(34,(-.3,.75),'io'),(44,(-.3,.75)),(50,(.8,.55),'io'),(92,(.8,.55)),(98,(.5,.6))]),mouth='flat',earN=KF(t,[(28,(-.36,.3,1.)),(40,(-.7,.9,1.)),(92,(-.7,.9,1.)),(112,(-1.1,1.0,1.))]),earF=KF(t,[(28,(.24,.2,1.)),(40,(.5,.8,1.)),(92,(.5,.8,1.)),(112,(.85,1.0,1.))]))
    if 24<=t<54: b.update(turn=1.)
    if 30<=t<50: b.update(hN=(-52,-96,'point',.4),eN=1.2)                                                      # here something is missing
    if 50<=t<78: a=KF(t,[(50,(92,-60)),(57,(112,-66),'back'),(78,(112,-66))]);b.update(hF=(a[0],a[1],'point',.25+.04*sin(t*.5)),eF=-.3)
    if 60<=t<92: q.update(look=KF(t,[(60,(.8,-.6)),(66,(.1,.9),'io'),(74,(.1,.9)),(78,(.8,-.6),'io')]),hF=KF(t,[(62,(34,-22)),(68,(16,-34),'io'),(76,(16,-34)),(200,(16,-34))])if t<88 else None,puff=KF(t,[(74,0.),(80,1.3,'back'),(90,.3)]),tuft=(.1,.3,1.15))      # this? mine!
    if t>=92: a=KF(t,[(92,(104,-44,.1)),(104,(104,-16,-1.2),'io'),(200,(104,-16,-1.2))]);b.update(hF=(a[0],a[1],'flat',a[2]),eF=-.5,brow=(.05,.05),browa=(-.35,.35),mouth='smile')
    if t>=106: k=KF(t,[(106,0.),(116,1.,'io')]);q.update(hF=(30+20*k,-20+7*k),hN=(-10+42*k,-20+9*k),lean=.10*k,look=(.8,-.75))
    shadow(c,MX2+6,gy(MX2)+5,44*(1-.3*min(1,q.get('up',0)/60.)),8,SH,.5);bunny(c,FX,t,w=w,**b);small(c,MX2,t,w=w,sh=False,**q);flakes(c,[(4,FX+146,gy(FX)-118,.9,11),(44,FX-90,gy(FX)-120,-.5,10),(96,FX+60,gy(FX)-170,.5,10),(112,FX-70,gy(FX)-60,-.5,9)],t);return finish(fr,cam,t,30)
# ------------------------------------------------------------------ 9: he takes it
def i9(t):
    if t<28: from acts import i9a;return i9a(t)                  # the hand is already there
    if 28<=t<54: from looks_a import i9_pov;return i9_pov(t-28)
    x=MX2;g=gy(x)+5;cam=KF(t,[(0,(x-44,g-54,5.0)),(60,(x-46,g-52,5.35)),(62,(x-54,g-52,5.2)),(110,(x-66,g-54,4.8))]);fr,c=begin(cam,t,king_=False);w=lwz(cam)*1.12;tw=KF(t,[(22,0.),(34,.35,'io'),(40,.35),(54,1.0,'io'),(60,1.05)]);gone=t>=61
    pull=KF(t,[(52,0.),(60,1.,'in'),(61,1.),(64,-.30,'out'),(74,0.,'io')]);bx,by=x-5,g-39
    # him: only the edge of him. One eye, and it looks at what the hand does
    b=dict(turn=1.9,btn=0,mouth='flat',eye=(bl(t,8,46),)*2 if t<61 else (bl(t,92),)*2,look=(.9,.55) if t<66 else KF(t,[(66,(.9,.55)),(82,(.75,.05),'io'),(200,(.75,.05))]),browa=(-.2,.2),brow=(.02,.02),hN=(-98,-36,'rest',.2),hF=(20,-60,'rest',0.),over='',earN=(-.62,.9,1.),earF=(.10,.9,1.),lean=.10-.10*min(1,max(0,t-61)/8.));q_=dict(b);X=x-208-10*max(0,min(1,(t-61)/6.));fluff(c,X,g+16,1.12,w,1,seed=1,**{**THIN,'thread':t*.09,**q_})
    q=dict(eye=(bl(t,12,46),)*2,look=KF(t,[(0,(.8,-.8)),(18,(.8,-.8)),(26,(.3,-.3),'io'),(200,(.3,-.3))]),tuft=(.25+.05*sin(t*.1)-.2*pull,.7,1.+.12*max(0,pull)),tilt=-tw,hF=None,lean=-.06-.34*max(0,pull)*1. if 0 else .30*max(0,pull)-.25*max(0,-pull),sx=1+.16*max(0,pull),sy=1-.06*max(0,pull)); t>=50 and q.update(hN=(-30-8*max(0,pull),-20-18*max(0,pull)))
    if gone: q.update(button=False,sy=KF(t,[(61,.94),(64,1.10,'out'),(72,1.)]),tuft=KF(t,[(61,(.2,.7,1.12)),(65,(-.5,-.6,1.15)),(78,(.3,.9,.95)),(104,(.9,1.4,.85),'io')]))
    if 54<=t<61: q['button']=False
    small(c,x,t,w=w,y=g-5,**q);P=Pen(c,w*.62)
    off=0. if t<54 else 26*pull if t<61 else KF(t,[(61,26.),(63,44.,'out'),(70,50.),(88,76.,'io'),(300,76.)]);oy=0. if t<61 else KF(t,[(61,0.),(70,-3.),(88,6.,'io'),(300,6.)]);sx_=x-5-10*max(0,pull)
    if t>=54:                                                    # the place where the face was; and lint that doesn't want to let go
        P.fill([(sx_+17*cos(a),by+15*sin(a)) for a in np.linspace(0,2*pi,18,endpoint=False)],FUD);[P.line([(sx_+a_,by+b_),(sx_+a_*.5,by+b_*.4),(sx_+a_*.1-2,by+b_*.1+2)],1.3,(.1,.4)) for a_,b_ in((-15,-7),(14,-8),(12,10),(-11,11),(1,-15))]
        if off<44:
            for k_,(v,r_) in enumerate(((-12,3.6),(-5,4.4),(3,4.8),(10,3.8))): n_=max(.9,r_*(1-off/52.));A=[(sx_-1,by+v),(sx_-off*.5,by+v*.78+2*sin(k_*2+t)),(bx-off+3,by+oy+v*.9)];P.stroke(cr(A,False,8),n_+1.5,False);P.stroke(cr(A,False,8),n_,False,col=FU)
        elif t<72: u=(t-63)/9.;[P.line([(sx_-4,by+v),(sx_-14*(1-u)-4,by+v+5*sin(k_+t)),(sx_-24*(1-u)-4,by+v*1.3+8*u)],1.6*(1-.5*u),(0,.6),FU) for k_,v in enumerate((-9,-1,8))]
        button(Pen(c,w),bx-off,by+oy,20.5,-tw,None if gone else (.06,.06),w=w)
    H=KF(t,[(0,(bx-150,by+44)),(15,(bx-19,by+3),'io'),(200,(bx-19,by+3))]);hx,hy=H[0]-off,H[1]+oy;a_=-.30-.30*tw+.25*min(1,max(0,t-61)/10.);s_=.74;W_=(hx-60*s_*cos(a_)+3*s_*sin(a_),hy-60*s_*sin(a_)-3*s_*cos(a_));Q=Pen(c,w);v_=max(0,min(1,(off-50)/46.)) if t>=61 else 0.;sarm(Q,[(x-238,g-74),((x-238+W_[0])/2+4-8*v_,max((g-74+W_[1])/2+16+14*v_,g-60)),W_],(19,15,13));shand(Q,*W_,a_,'pinch' if t>=9 else 'open',1,s_)
    if t<54 and t>=15:                                           # the fingertip lies over the rim
        pass
    flakes(c,[(61,sx_-6,by-6,-.7,2.6),(61,sx_-3,by+4,-.35,3.4),(62,sx_-8,by+10,-.5,2.2),(62,sx_,by-12,.2,2.8)],t,life=40)
    return finish(fr,cam,t,12,front=False)
# ------------------------------------------------------------------ 10: nobody there any more
def i10(t):
    if t<44: return i10c(t*54/44.)
    if t<106: from above import above;return cold(above(t-44),KF(t,[(60,0.),(106,.55,'io')]))
    from acts3 import i10_low;return i10_low(t-106)                  # from down there, where it lies
def i10c(t):
    x=MX2;g=gy(x)+5;cam=KF(t,[(0,(1424,-404,2.7)),(180,(1430,-396,3.1))]);fr,c=begin(cam,t,king_=False)
    sr=KF(t,[(6,0.),(14,-.16,'io'),(26,-.16),(36,.18,'io'),(48,.18),(54,0.,'io')]);q=dict(button=False,rot=sr,tuft=(.35-1.6*sr+.03*sin(t*.12),.8,1.),sy=1+.012*sin(t*.14))
    if 54<=t<82: k=KF(t,[(54,0.),(60,1.,'io'),(78,1.),(82,0.)]);j=3*sin(t*.8);q.update(hN=(-30+24*k,-22-16*k+j*k),hF=(34-24*k,-22-16*k-j*k),tuft=(.5,1.2,.95))    # feels for it
    f=KF(t,[(84,0.),(98,.30,'io'),(104,.28),(122,1.,'io')]);fl=KF(t,[(110,0.),(128,1.,'io')]);q.update(sy=q['sy']*(1-.52*f),sx=1+.42*f,heap=f,tuft=(q['tuft'][0]+.9*f+.55*fl,q['tuft'][1]+.9*f,1-.15*f) if t>=84 else q['tuft'],sway=1.6*f,fN=(-13-14*f,2*f),fF=(17+14*f,1+2*f))
    small(c,x,t,w=LW*.6,y=g-5,**q);P=Pen(c,2.8);yy=g-39*q['sy']+8*f
    if t<104: a_=max(0,1-f*2.6);a_>0 and P.fill([(x-5+17*cos(a)*(1+.5*f)+sr*-34,yy+15*a_*sin(a)) for a in np.linspace(0,2*pi,14,endpoint=False)],FUD)
    flakes(c,[(88,x+34,g-30,.35,5),(100,x-40,g-26,-.35,5.5),(116,x+50,g-18,.3,4.5)],t,life=80);return finish(fr,cam,t,14,front=False)
# ------------------------------------------------------------------ 11: whole again
def i11(t):
    if 8<=t<52: from acts6 import i11_heap;return i11_heap(t-8)          # past the one who isn't there
    if 112<=t<150: from acts6 import i11_cheek;return i11_cheek(t-112)   # his cheek, his button, his eye
    if 150<=t<170: from acts2 import i11_peek;return i11_peek(t-150)  # through his own ears
    return cold(i11_(t),KF(t,[(0,1.),(51,1.),(56,.35,'out'),(72,.45),(100,1.,'io')]))
def i11_(t):
    cam=cuts(t,[(0,(FX+66,-470,1.95),(FX+70,-470,2.05)),(72,(640,-1010,.40),(660,-1000,.41)),(110,(FX+52,-467,2.4),(FX+52,-467,2.4))]);wide=72<=t<110;fr,c=begin(cam,t,king_=wide);on=t>=52;pl=KF(t,[(51,0.),(54,1.3,'out'),(58,.8),(62,1.05),(66,1.)]) if on else 0.
    b=dict(btn=19. if on else 0,sx=.90+.10*pl,sy=1+.012*sin(t*.12)+.06*max(0,pl-1),mouth='flat',eye=(bl(t,20,88),)*2,look=(.55,.3),earN=(-.5,.5,1.),earF=(.36,.4,1.),hN=(-98,-36,'rest',.2),hF=(112,-104,'fist',-.3),eN=.8,eF=-.7);g=gy(FX)+5
    if t<52:
        b.update(turn=1.);ru=KF(t,[(22,0.),(26,1.,'io'),(40,1.),(44,0.)]);bx_,by_=KF(t,[(0,(118,-130)),(8,(108,-120),'io'),(20,(108,-120)),(26,(44,-54),'io'),(40,(44,-54)),(46,(-10,-108),'io'),(50,(-32,-104)),(200,(-32,-104))]);bx_+=9*sin(t*1.1)*ru;by_+=5*cos(t*1.1)*ru;b.update(hF=(bx_+30,by_+18,'fist',2.4 if t>22 else 2.0),eF=-.9,over='F',look=(.45,.35) if t<22 else (.0,.8) if t<42 else (-.5,.7),mouth='o' if 10<t<20 else 'flat',m=.45,puff=.9 if 8<t<12 else 0.)
    else: b.update(mouth='smile',look=KF(t,[(52,(-.4,.6)),(60,(.3,0.)),(200,(.3,0.))]) if t<74 else (.7,.35),bend=-.10*KF(t,[(54,0.),(60,1.,'back'),(72,0.)]),earN=(-.28,.2,1.04),earF=(.20,.2,1.04),hF=(120,-40,'rest',-.1),eF=-.8)
    bw=KF(t,[(74,0.),(82,1.,'io'),(92,1.),(100,0.,'io')])
    if bw>0: b.update(bend=.60*bw,look=(.5,.45+.4*bw),eye=(1-.95*bw if bw>.6 else 1.,)*2,hN=(-98+112*bw,-36-34*bw,'flat',.2),hF=(120+24*bw,-40-14*bw,'open',.2*bw),earN=(-.28+.9*bw,.3+.6*bw,1.),earF=(.20+.85*bw,.2+.6*bw,1.))
    if t>=100: w_=ez('io',(t-118)/14.);b.update(look=(.9,.55),earN=(-.28-.7*w_,.2+.8*w_,1.),earF=(.20+.55*w_,.2+.8*w_,1.),mouth='smile' if t<122 else 'flat',lid=(.22*w_,)*2,lida=(-.12*w_,)*2,brow=(.02,.02),browa=(-.3*w_,.3*w_))
    hd=0.
    if t>=126: hd=KF(t,[(126,0.),(136,1.,'io'),(300,1.)]);q_=ez('io',(t-126)/12.);b.update(sy=1-.16*q_,sx=1+.06*q_,bend=.14*q_,nod=-.32*q_,turn=.88,mouth='flat',look=(.3,.4),lid=(0,0) if hd>.6 else b['lid'],eye=b['eye'] if hd<.7 else (.05,.05),over='')
    if wide: b.update(btn=26.)
    small(c,MX2,t,y=gy(MX2)+3,w=lwz(cam)*(1. if not wide else 1.6),button=False,sy=.48,sx=1.42,heap=1.,fN=(-27,2),fF=(31,3),tuft=(1.8,1.7,.85))
    if hd<=0: bunny(c,FX,t,w=lwz(cam)*(1. if not wide else 1.6),**b)
    elif t<134: shadow(c,FX+16,g,112*b['sx'],14,SH,.5);hide(c,FX,g,1.,lwz(cam),hd,0.,seed=1,**{**THIN,'thread':t*.09,**b})
    else:                                                        # a ball, and in it somebody who doesn't want to have done it. Then one eye has to look after all
        k=KF(t,[(148,0.),(154,1.,'io'),(300,1.)]);a=dmix(DR_['grief'],DR_['peek'],k);a['sy']=KF(t,[(134,1.10),(137,.90,'out'),(142,1.,'io'),(300,1.)])*(1+.012*sin(t*1.46)*(k<.5));a['sx']=2-a['sy'] if t<142 else 1.
        if k>.3: a['ey']=[(36,-116,25,31,.05,bl(t,160),.85,.55 if t<166 else .5,.14,-.14,.10),None]
        shadow(c,FX+16,g,112,14,SH,.5);special(c,FX+1.2*sin(t*1.46)*(k<.6),g+2,a,1.,lwz(cam),1)
    if t<52: P=Pen(c,3.4);button(P,FX+bx_,g+by_,19.,.4+.1*sin(t*.3),None,w=3.4)
    if 52<=t<58: [dash(c,FX-32+cos(a)*46,g-104+sin(a)*46,FX-32+cos(a)*(74+6*(t-52)),g-104+sin(a)*(74+6*(t-52)),6,'#F6E3A8') for a in np.linspace(0,2*pi,9)[:-1]]
    return finish(fr,cam,t,26 if not wide else 90)
# ------------------------------------------------------------------ 12: he gives it back
def behind(t):
    """from behind: he goes to it. We don't see his face, only the ears"""
    cx=1450.;cam=(1443,-466,1.79);fr=Frame('#000000');fr.world(cam);c=fr.c;c.save();c.translate(2*cx,0);c.scale(-1,1);hall(c,(2*cx-cam[0],cam[1],cam[2]),t,0.,1.,None);c.restore();G_=lambda x:gy(2*cx-x);w=LW
    mx=1330.;k_=min(3,(t%8)//2) if t<16 else 3;x=1640.-40.*(t//8 if t<16 else 2)-(40.*(.25,.6,.9,1.)[k_] if t<16 else 0.);u=ez('io',(t-16)/14.);st_=(.7,1.5,.8,0.)[k_] if t<16 else 0.;r_=(4.,6.5,3.,0.)[k_]*(1 if t<8 else -1) if t<16 else 0.;mg=G_(mx)+5;shadow(c,mx+4,mg,58,8,SH,.5);mote(c,mx,mg,1.,w*.9,1,seed=2,button=False,sy=.48,sx=1.42,heap=1.,fN=(-27,2),fF=(31,3),tuft=(1.8,1.7,.85))
    g=G_(x)+5;shadow(c,x+14,g,104,14,SH,.5);dn=.07 if t<18 and k_==3 else 0.;le=(-.10,-.22,.0,.24)[k_]*(t<18);c.save();c.translate(x,g);c.rotate(r_);c.translate(-x,-g);back(c,x,g-7*st_,1.,w,t,look=0.,sy=1-.13*u+.03*st_-dn,sx=.92+.05*u-.02*st_+dn*.7,earN=(-.50-.50*u-le,.35+.75*u-.8*le,1.),earF=(.36+.44*u-le,.35+.65*u-.8*le,1.));c.restore()
    flakes(c,[(4,1600,G_(1600)-190,-.5,10),(18,1500,G_(1500)-160,.4,9)],t);snow(c,cam,t,30);fr.end();vigh(c,.7);return fr.arr()
def i12(t):
    if 84<=t<108: from acts2 import i12_pov;return i12_pov(t-84)      # it wakes up
    if t>=140: from acts6 import i12_hug;return i12_hug(t-140)           # as far round him as its arms go
    f=behind(t) if t<34 else i12_(t);return cold(f,KF(t,[(0,1.),(104,1.),(116,-.02,'out'),(300,-.02)]))
def i12_(t):
    cam=cuts(t,[(0,(1370,-440,1.86),(1372,-438,1.92)),(34,(1300,-442,2.7),(1302,-440,2.8)),(63,(1384,-420,2.2),(1390,-416,2.3)),(88,(1424,-390,3.3),(1426,-390,3.5)),(135,(1374,-438,1.90),(1378,-430,2.10))]);w=lwz(cam);fr,c=begin(cam,t,king_=False);X=FX+KF(t,[(0,0.),(14,44.,'io'),(200,44.)]);g=gy(X)+5;mg=gy(MX2)+5;off=t>=52;kn=KF(t,[(12,0.),(24,1.,'io'),(136,1.),(148,.35,'io')])
    b=dict(btn=0 if off else 19.,sx=KF(t,[(51,1.),(54,.86,'out'),(58,.90)]),sy=(1-.10*kn)*(1+.012*sin(t*.1)),bend=.22*kn,mouth='flat',eye=(bl(t,18),)*2,look=(.75,.75),earN=(-1.0,1.0,1.),earF=(.80,1.0,1.),hN=(-98,-34,'rest',.2),hF=(120,-32,'rest',-.1),eN=.8,eF=-.8,brow=(.03,.03),browa=(-.35,.35),lid=(.15,.15),lida=(-.10,-.10))
    if t<14: b.update(walk(t,.5,16,30));b['hF']=(116,-40,'rest',0.)
    if t<70: b['turn']=1.
    if 28<=t<42: b['look']=(-.35,.75)                              # looks at his button
    bx,by=MX2-X-5,-22.
    B=KF(t,[(52,(-34.,-104.)),(59,(34.,-88.),'io'),(63,(44.,-80.)),(74,(bx-2.,by-6.),'io'),(200,(bx-2.,by-6.))])
    if 40<=t<68: a=KF(t,[(40,(-98,-34)),(47,(-54,-96),'io'),(52,(-52,-100)),(59,(16,-82),'io'),(61,(16,-82)),(68,(-98,-34),'io')]);b.update(hN=(a[0],a[1],'fist',-.4),eN=.9,look=(-.35,.6) if t<54 else (.4,.6))
    if 52<=t<106: a=KF(t,[(52,(120,-34)),(59,(62,-78),'io'),(63,(70,-72)),(74,(bx-30,by-4),'io'),(99,(bx-30,by-4+.6*sin(t*1.47))),(106,(96,-28),'io')]);b.update(hF=(a[0],a[1],'fist' if t<69 else 'flat' if t<102 else 'rest',2.3 if t<69 else -1.25 if t<102 else .1),eF=-.9 if t<69 else -.5,over='F' if t<70 else '',look=b['look'] if t<62 else (.6,.7))
    if t>=90: b.update(look=(.6,.75) if t<98 else (.8,.7),lid=KF(t,[(100,(.15,.15)),(106,(0.,0.))]),brow=KF(t,[(100,(.03,.03)),(106,(.4,.4),'out'),(140,(.1,.1))]),earN=KF(t,[(104,(-1.0,1.0,1.)),(112,(-.42,.2,1.05),'back')]),earF=KF(t,[(104,(.8,1.0,1.)),(112,(.26,.2,1.05),'back')]))
    if t>=106 and t<172: b['hF']=(96,-28,'rest',.1);b['eF']=-.8
    pl=KF(t,[(78,0.),(88,1.,'io'),(103,1.),(108,0.,'back')])
    if pl>0: b=blend(b,dict(sy=.82,bend=.56,lean=.20,nod=-.35,turn=1.45,fN=(-66,-2,.3),fF=(-10,-1,.3),earN=(-.85,-1.0,1.05),earF=(1.05,1.3,1.03)),pl,keep=('hF','hN'));b['look']=(.75,.55)
    if t>=118: b.update(mouth='smile')
    if t>=150: b.update(mouth='laugh',m=.6,eye=(.05,.05),sy=1+.03*sin(t*.7),bend=.10)
    # the little one: a heap; a heap with a face; somebody
    r=KF(t,[(104,0.),(112,1.18,'out'),(117,.92),(122,1.)]);f=1-r;o1=KF(t,[(94,.05),(97,1.,'out')]);o2=KF(t,[(101,.05),(104,1.1,'out')]);q=dict(button=t>=78,sy=1-.52*f,sx=1+.42*f,heap=max(0,f),sway=1.6*max(0,f),fN=(-13-14*f,2*f),fF=(17+14*f,1+2*f),tuft=(.35+1.45*f,.8+.9*f,1-.15*f),eye=(o1,o2),look=(.6,-.6) if t>98 else (0,0),by=-39+4*f,tilt=.4*max(0,f))
    if 97<=t<101: q['look']=(-.6,0.)
    if 122<=t<134: u=KF(t,[(122,0.),(127,-.18,'io'),(129,.30,'out'),(134,0.)]);q.update(rot=u,eye=(.05,.05) if t<131 else (1.2,1.2),puff=1.4*max(0,-u/.18) if t<128 else 0.,tuft=(.35-2*u,.8,1.1));t>=128 and puff(c,MX2-44,mg-40,26,(t-128)/9.,3,col='#C9B4C4',sh='#A08A9B')
    dx=0.
    if t>=136: u=KF(t,[(136,0.),(142,.95,'io'),(145,1.02),(152,1.55,'in'),(156,1.42),(166,0.,'back')]);q.update(rot=u,hN=(-34,-14),hF=(36,-14),eye=(.1,.1) if t<146 else (1.1,1.1))
    if t>=166: dx=KF(t,[(166,0.),(176,-8.,'io')]);q.update(rot=0,fN=(-13+9*sin(t*1.2),-5*max(0,cos(t*1.2))),fF=(17-9*sin(t*1.2),-5*max(0,-cos(t*1.2)))) if t<176 else q.update(rot=.16,lean=.08,eye=(.08,.08),tuft=(.9+.05*sin(t*.3),1.2,.95),sy=.97)
    if t>=172: a=KF(t,[(172,(96,-30)),(182,(140,-104),'io')]);b.update(hF=(a[0],a[1]+5*abs(sin(max(0,t-182)*.35)),'flat',.55),eF=-.7,over='')
    if t>=172: a=((100,-60,'open',-.3),(168,-176,'open',.2),(212,-120,'flat',1.0),(176,-64,'rest',.4))[min(3,(t-172)//2)] if t<176 else (160,-70,'rest',.4);b.update(hF=a,eF=-.45 if t>=176 else .3,over='F' if t<176 else '')      # the arm goes up, over its head, and round it
    front_=172<=t<176;hug=t>=176
    r_=q.pop('rot',0.);x=MX2+dx;shadow(c,x+6,mg,44*(1-.3*min(1,q.get('up',0)/60.)),8,SH,.5);front_ or bunny(c,X,t,w=w,**b)
    if abs(r_)>.6: c.save();c.translate(x,mg-30);c.rotate(-math.degrees(r_));mote(c,0,30,1.,w*.9,-1,seed=2,**q);c.restore()
    else: small(c,x,t,rot=r_,y=mg-5,w=w*.9,sh=False,**q)
    front_ and bunny(c,X,t,w=w,**b)
    if hug:                                                      # the arm lies behind it. What one sees is a hand on the other side
        from special import fingers;fingers(c,x+37,mg-32,w*.9,.86,pi+.12,3)
    if 52<=t<78: button(Pen(c,w*.7),X+B[0],g+B[1],19.5,.4,None,w=w*.7)
    flakes(c,[(56,X-70,g-150,-.6,11),(60,X+60,g-170,.5,9),(66,X-90,g-90,-.8,10)],t);return finish(fr,cam,t,30)
SHOTS=[('i1',36),('i2',70),('i3',136),('i4',100),('i5',96),('i6',122),('i7',190),('i8',132),('i9',104),('i10',160),('i11',170),('i12',196)]
