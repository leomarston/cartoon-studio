"""Episode 1, "The Button", 4:40 to 5:40: a ticklish belly, the way out, the sneeze, the snow. Thirteen shots. The monster from the front (sneeze.py) is by B."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from inside import *;from night import *
from sneeze import sneeze;from vrumm2 import vac;import heads
from heads import tooth
import hall as HL
LW=4.8
def quake(a,ph): HL.WV[0]=a;HL.WV[1]=ph
def hop(t,T,h,d=12.): u=(t-T)/d;return h*4*u*(1-u) if 0<=u<=1 else 0.
def vrm(c,x,y=905,s=1.18,t=0,up=0.,sh=True,w=LW,**k): sh and shadow(c,x+30,y+2,250*(1-.25*min(1,up/90.)),20,a=.45);return vac(c,x,y-up,s,w,seed=1,**{**dict(tail=[(-420,-420),(-560,-160),(-900,-30),(-1300,-16)],plug=False,hd='34'),**k})
# ------------------------------------------------------------------ 1: the floor is ticklish
def e1(t):
    if 92<=t<114: from looks_b import e1_up;return e1_up(t-92)          # where the way out is: here comes the other end of the seesaw
    if t<44: from looks_a import e1_back;return e1_back(t)
    if t>=66: from acts import e1_bounce;return e1_bounce(t-66)      # small, higher, and the third time only one comes down
    J=[(14,24.),(47,14.)]+[(74+k*13,34.+3*k) for k in range(6)];amp=sum(a*math.exp(-(t-T)*.16) for T,a in J if t>=T and t-T<26);quake(min(58.,amp),t*.95)
    cam=cuts(t,[(0,(1378,-430,2.10),(1376,-432,2.0)),(66,(1290,-500,1.18),(1300,-500,1.26))]);w=lwz(cam);fr=Frame('#000000');fr.world(cam);c=fr.c;hall(c,cam,t,1.6*sin(t*.95)*min(1,amp/30.)+0.,1.);stagethings(c);X=FX+44;g=gy(X)+5
    up=0.;b=dict(mouth='smile',eye=(bl(t,24),)*2,look=(.75,.6),earN=(-.40,.3,1.),earF=(.28,.2,1.),hN=(-98,-36,'rest',.2),hF=(112,-40,'rest',-.1),eN=.8,eF=-.8,sy=1+.012*sin(t*.12));q=dict(eye=(bl(t,31),)*2,look=(.7,-.5),tuft=(.25+.05*sin(t*.1),.7,1.));u=0.
    if t<16: u=hop(t,2,34);q.update(hN=(-40,-58),hF=(44,-60),eye=(1.15,1.15),tuft=(.1+.02*u,.6,1.1))
    if 14<=t<40: j=math.exp(-(t-14)*.1)*sin(t*.95);b.update(look=(.3,.9),mouth='o',m=.5,eye=(1.12,1.12),earN=(-.62,-.2,1.04),earF=(.5,.2,1.04),rot=.05*j,up=8*abs(j));q.update(look=(.2,.8),eye=(1.25,1.25),tuft=(-.1,.2,1.2),rot=-.09*j)
    if 40<=t<49: q.update(rot=-.20*sin(pi*(t-40)/9.),fN=(-26,-16*sin(pi*(t-40)/9.)),look=(.2,.8))
    if 47<=t<66: j=math.exp(-(t-47)*.1)*sin(t*.95);b.update(rot=.03*j,up=5*abs(j),look=KF(t,[(47,(.3,.9)),(56,(.75,.5),'io')]),mouth='smile');q.update(look=(.8,-.7),rot=-.05*j)
    if t>=56 and t<66: q.update(eye=(.08,.08))
    if t>=66:
        k=(t-74)//13 if t>=74 else -1;v=(t-61)%26;up=hop((t-61)%26,0,92,13.);u=hop((t-74)%26,0,120,13.) if t>=74 else 0;f_=up/92.
        b.update(mouth='laugh',m=1.,eye=(1.,1.) if (t//30)%2 else (.05,.05),look=(.7,.4),hN=(-118,-120-60*f_,'open',-.1),hF=(150,-126-60*f_,'open',.1),eN=-.7,eF=.7,sy=.88+.2*f_ if up>0 else .84,earN=(-.35+.5*(1-f_),.3,1.1),earF=(.25+.4*(1-f_),.3,1.1),fN=(-34,-2+20*f_,-.2),fF=(50,-4+18*f_,.2))
        q.update(hN=(-42,-60),hF=(46,-62),eye=(1.15,1.15) if (t//13)%2 else (.08,.08),tuft=(.2-.012*u,.6,1.15),rot=.25*sin(t*.4))
    bunny(c,X,t,y=g-5,up=up if t>=66 else b.pop('up',0.),w=w,**b);small(c,MX2-8,t,up=u,w=w*.95,**q)
    if t<74: flakes(c,[(18,X-80,g-140,-.5,10)],t)
    r=finish(fr,cam,t,34);quake(0,0);return r
# ------------------------------------------------------------------ 2: it laughs in its sleep
def nbegin(cam,k=0.,front=False): fr=Frame('#000000');fr.world(cam);NH.back(fr.c,cam);snowfloor(fr.c,cam,k);return fr,fr.c
def nend(fr,cam,t,k=0.,lint_=0,a=.6,near=True): near and snownear(fr.c,cam,k);lint_ and lintfall(fr.c,cam,t,lint_);nair(fr.c,cam,t);fr.end();nvig(fr.c,a);return fr.arr()
def dance(t,on=1.):
    """two bumps in the bag, and they aren't lying still. By B"""
    a=t*.575;h1,h2=abs(sin(a))*on,abs(cos(a))*on;return (('him',.84-.13*h1,70+5*sin(a)*on,42-3*h1),('btn',.84-.17*h2,12-5*sin(a)*on,22))
def e2(t):
    if t<42: from looks import e2_bag;return e2_bag(t)            # it is asleep. The bag isn't
    cam=cuts(t,[(0,(330,640,1.05),(350,640,1.12))]);fr,c=nbegin(cam);g_=1. if t<42 else 0.;w=sin(t*1.15);h=t-58
    k=dict(hx=150+6*w*g_,hy=-128+8*w*g_,hr=.10+.03*w*g_,jaw=.10+.10*max(0,w)*g_,lid=(1.,1.),lida=(0,0),bag=.95+.16*w*g_,bagsway=.10*sin(t*1.45)*g_,sx=1-.04*w*g_,sy=1+.05*w*g_,pole=.05+.07*w*g_,low=.0,look=(0,0))
    if t>=42: o=KF(t,[(42,1.),(45,.05,'out')]);k.update(lid=(o,o),look=KF(t,[(46,(.2,.2)),(49,(-.85,0.),'io'),(53,(-.85,0.)),(56,(.8,0.),'io')]),jaw=.08,hy=-150,lida=(-.12,-.12),pup=.8)
    up=0.
    if h>=0:                                                     # hic
        up=KF(h,[(0,0.),(3,110.,'out'),(8,0.,'in')]) if h<8 else 0.;z=KF(h,[(0,1.),(2,1.30,'out'),(6,1.1),(8,.80,'in'),(12,1.)]);k.update(sy=z,sx=2-z,jaw=KF(h,[(0,.08),(1,.75,'out'),(3,.02,'in')]),bag=KF(h,[(0,.95),(2,.45,'out'),(9,1.1)]),lid=(0,0),pup=.5,hy=-150-80*max(0,1-abs(h-3)/4.),hr=-.25*max(0,1-abs(h-3)/4.),pole=KF(h,[(0,.05),(3,-.6,'out'),(9,.4),(12,.1)]),look=(0,.1))
    k['inside']=dance(t,g_) if h<2 else ()                       # one can see it from outside
    with nlayer(c): vrm(c,300,t=t,up=up,**k)
    return nend(fr,cam,t,near=False)
# ------------------------------------------------------------------ 3: a hiccup, from inside
def boat(c,x,y,s,a=0.,w=5.): c.save();c.translate(x,y);c.rotate(math.degrees(a));bigsock(c,0,0,s,w);c.restore()
def fly(t,T,h,d): """up fast, hang, down"""; u=(t-T)/d;return 0. if not 0<=u<=1 else h*sin(pi*u**.62)
def e3(t):
    H1,H2=8,64;a=(60*math.exp(-(t-H1)*.12) if H1<=t<H2 else 0)+(70*math.exp(-(t-H2)*.10) if t>=H2 else 0);quake(a,t*.9)
    cam=KF(t,[(0,(620,-420,.95)),(H1,(620,-420,.95)),(30,(620,-560,.92),'out'),(H2,(590,-420,1.0)),(H2+4,(610,-620,.95)),(90,(640,-1900,.80),'io')]);k=(hs(t,1)-.5)*50*math.exp(-min(abs(t-H1) if t>=H1 else 99,abs(t-H2) if t>=H2 else 99)*.3);cam=(cam[0],cam[1]+k,cam[2])
    fr=Frame('#000000');fr.world(cam);c=fr.c;hall(c,cam,t,2.2*sin(t*.9)*min(1,a/40.)+0.,1.)
    # the way out: the neck, high up
    e=lambda r1,r2:circle(640,-2330,r1,r2);c.drawPath(e(330,150),fillp('#17131C'));c.drawPath(e(300,132),fillp('#4A4553'));c.drawPath(e(262,112),fillp('#0B080F'));Pen(c,6.).stroke(np.array([(640+330*cos(q),-2330+150*sin(q)) for q in np.linspace(0,2*pi,60,endpoint=False)]),7.,True)
    y=lambda x,h,d=54,D=0:gy(x)-fly(t,H1+D,h,d)
    for i,(x,r,q,f) in enumerate(((-420,40,.05,.40),(-352,38,-.12,.42),(-385,36,.02,.40),(520,38,-.18,.42),(900,36,.2,.4))): h_=fly(t,H1,430+70*hs(i,1),50+8*hs(i,2));sp=h_/430.;coin(c,x+60*sp*(hs(i,3)-.5),gy(x)+10-(14 if i==2 else 0)-h_,r,q+sp*4*(hs(i,4)-.5),f+(1-f)*abs(sin(t*.3+i))*min(1,sp*2))
    die(c,250,y(250,520)-14,1.05,-.18+.12*max(0,t-H1)*(t<H1+54));thing(c,'domino',-190,y(-190,560)-36,.42+.09*max(0,t-H1)*(t<H1+54),1.1)
    h_=fly(t,H1,380,52);king(c,60,gy(60)+8-h_,.98,.03+.9*sin(min(1,h_/380.)*1.2),crown=h_<20);h_>=20 and (ring(c,70,gy(60)-190-h_*1.35,1.05,-.1+t*.3,4.6,False),ring(c,70,gy(60)-190-h_*1.35,1.05,-.1+t*.3,4.6,True))
    # the two of them turn in the air like in a slow dream, and the sock comes by
    X0,M0=560,760;air=t>=H1;rise=KF(t,[(H1,0.),(H1+16,520.,'out'),(44,560.),(52,470.,'io'),(H2,470.),(H2+3,560.,'in'),(H2+12,2300.,'in'),(H2+16,2700.,'lin')]) if air else 0.
    sit=ez('io',(t-42)/10.);sy_=KF(t,[(H1,40.),(24,-250.,'out'),(46,-392.,'io'),(52,-430.,'io'),(200,-430.)])-(rise-470. if t>=52 else 0.);sx=KF(t,[(H1,900.),(30,760.,'io'),(48,650.,'io'),(200,650.)]);sy_+=(gy(650)+400.)*max(0.,1-max(0,t-H2)/5.) if t>=60 else 0.
    b=dict(mouth='smile',eye=(1.,1.),look=(.7,.2));q=dict(eye=(1.,1.),look=(.6,-.4))
    if air: b.update(mouth='o' if t<30 else 'smile',m=.6,eye=(1.15,1.15) if t<30 else (bl(t,54),)*2,look=(.2,.8) if t<34 else (.6,.6) if t<52 else (.05,.05),hN=(-120+26*sit,-130+60*sit,'open',0.),hF=(146-24*sit,-134+64*sit,'open',0.),eN=-.6,eF=.6,earN=(-.6-.3*sin(t*.12),.5,1.05),earF=(.5+.3*sin(t*.12),.5,1.05),fN=(-40,16*(1-sit),-.3),fF=(56,12*(1-sit),.3));q.update(eye=(1.2,1.2) if t<52 else (bl(t,55),)*2,hN=(-42,-52),hF=(46,-54),tuft=(.2+.5*sin(t*.15),.5,1.15))
    if t>=H2: b.update(mouth='scream',m=1.2,eye=(1.25,1.25),pup=.45,sy=1.18,sx=.82,earN=(-.12,.1,1.3),earF=(.12,-.1,1.3),hN=(-60,-30,'fist',0.),hF=(100,-30,'fist',0.));q.update(eye=(.08,.08),hN=(-34,-92),hF=(38,-94),tuft=(0.,.1,1.3),sy=1.15,sx=.9)
    ra=KF(t,[(H1,0.),(30,-.55,'out'),(44,-.5),(52,0.,'io')]) if air else 0.;rb=KF(t,[(H1,0.),(30,1.9,'out'),(44,1.7),(52,0.,'io')]) if air else 0.
    fx_=X0+(20*sit);mx=M0-6*sit;fy=gy(X0)-rise if not air or t<H2 else sy_-96;fy=fy*(1-sit)+(sy_-118)*sit if air else fy;my=gy(M0)-rise*1.08;my=my*(1-sit)+(sy_-112)*sit if air else my
    if t>=20: boat(c,sx,sy_,.62,KF(t,[(20,.5),(48,0.,'io')]),5.)
    def turn(f,x,yy,a_,h): c.save();c.translate(x,yy-h);c.rotate(math.degrees(a_));f(0,h);c.restore()
    not air and (shadow(c,X0+16,gy(X0)+5,110,14,SH,.5),shadow(c,M0+6,gy(M0)+5,44,8,SH,.5))
    turn(lambda x,yy:fluff(c,x,yy,1.,LW,1,seed=1,**{**THIN,'thread':t*.09,**b}),fx_,fy,ra,110);turn(lambda x,yy:mote(c,x,yy,1.,LW,-1,seed=2,**q),mx,my,rb,36)
    if t>=20 and sit>.3: c.save();c.translate(sx,sy_);c.scale(1,1);P=Pen(c,5.);X=P.shape(R_([(-372,-292,0),(-250,-150),(-80,-84),(90,-74),(240,-124),(372,-292,0),(420,-200),(300,-70),(80,0),(-140,-20),(-320,-140)],0,0,0,.62),'#D9CFBB');P.clip(X,lambda:([P.fill(R_([(q_,-420,0),(q_+52,-420,0),(q_+70,60,0),(q_+10,60,0)],0,0,0,.62),'#5B7D66') for q_ in(-380,-270,-160,-50,60)],P.fill(R_([(290,-440,0),(520,-440,0),(520,-120,0),(330,-250)],0,0,0,.62),'#5B7D66')));c.restore()
    if t>=H2:
        for i in range(12): x=640+(i-5.5)*90;L=300+200*hs(i,t//2);y0=sy_+80+120*hs(i,3);dash(c,x,y0+L,x,y0,9,'#E9DCC4',.6)
    if t>=86: c.save();c.restore()
    r=finish(fr,cam,t,60);quake(0,0);return r
# ------------------------------------------------------------------ 4: up the neck, one of them loves it
def e4(t):
    LN=lambda q:KF(max(0.,q),[(0,-.10),(7,-.16,'io'),(13,-.10),(20,.60,'io'),(28,.62),(38,-.44,'io'),(46,-.30),(54,-.10,'io')]);le=LN(t);lag=LN(t-4.5);fwd=LN(t+3.)
    fr=Frame('#120A12');c=fr.c;cx,cy=960+430*fwd,490-90*abs(fwd);ph=1-(t*.62)%1;n=15
    for k in range(n,-1,-1): r=46*1.42**(k-1+ph);u=k/float(n);X=cx+(960-cx)*u*1.1;Y=cy+(540-cy)*u*1.1;col=mix('#4A4553','#1D1A25',.34+.44*((k-int(t*.62))%2));c.drawPath(circle(X,Y,r*1.12,r),fillp(col));Pen(c,3+r*.012).stroke(np.array([(X+r*1.12*cos(a),Y+r*sin(a)) for a in np.linspace(0,2*pi,60,endpoint=False)]),3+r*.012,True,col='#100B14')
    c.drawPath(circle(cx,cy,40,36),fillp('#1A1018'));x=960-330*le;y=1000-60*abs(le)+16*sin(t*.9);j=5*sin(t*1.46)
    c.save();c.translate(x,y+30);c.rotate(math.degrees(le));c.scale(1.2,1.2);s=1.75;d=(le-lag)*1.5
    b=dict(mouth='scream',m=1.1+.15*sin(t),eye=(1.22,1.2),pup=.42,look=(.05,.15),brow=(.4,.4),browa=(-.4,.35))
    if 26<=t<40: b=dict(mouth='grit',eye=(1.05,1.05),pup=.8,look=KF(t,[(26,(.05,.15)),(29,(-.05,-1.),'io'),(37,(-.05,-1.)),(40,(0.,0.),'io')]),brow=(.45,.1),browa=(-.1,.35))      # up there somebody is enjoying this
    if t>=40: b=dict(mouth='o' if t<44 else 'scream',m=.8 if t<44 else 1.25,eye=(1.3,1.28),pup=.36,look=(0.,0.),brow=(.5,.5),browa=(-.45,.4))
    fluff(c,0,-20+j*.4,s,6.4,1,seed=1,**{**THIN,'sy':1.02},**b,bend=-.35*le,earN=(-1.15+.12*sin(t*1.3)-d,-.5-d,1.1),earF=(1.1+.12*sin(t*1.3+1)-d,.5-d,1.1),hN=(-84,-78,'fist',.3),hF=(140,-80,'fist',2.8),eN=.9,eF=-.9,over='F',legs=False)
    mote(c,16-40*le,-206*s+j,1.5,5.6,1,seed=2,eye=(1.2,1.2) if 14<=t<24 else (.08,.08),look=(0,0),lean=.5*le,hN=(-46+30*le,-78+4*sin(t*1.47)),hF=(50+30*le,-80-4*sin(t*1.48)),tuft=(.1+.3*sin(t*1.1)-1.3*d,-.3-d,1.3),fN=(-20,6),fF=(26,6))
    P=Pen(c,7.);X=P.shape([(-250,-118),(-262,-60),(-216,60),(-90,150),(110,150),(236,60),(282,-60),(268,-118),(170,-86),(10,-72),(-150,-86)],'#D9CFBB');P.clip(X,lambda:(P.fill([(-300,-20),(0,40),(300,-20),(300,300,0),(-300,300,0)],'#5B7D66'),P.fill([(-300,-96),(0,-52),(300,-96),(300,-66),(0,-20),(-300,-66)],'#5B7D66')));P.line([(-180,60),(-60,104),(90,104),(200,56)],5.,(.4,.4))
    c.restore()
    for i in range(18): a=hs(i,3)*2*pi;u=(hs(i,5)+t*.06)%1;r=90+1000*(1-u)**2;c.drawPath(ribbon([(cx+cos(a)*r,cy+sin(a)*r*.8),(cx+cos(a)*(r+150*(1-u)+20),cy+sin(a)*(r+150*(1-u)+20)*.8)],[2,3+10*(1-u),2],2),fillp('#E9DCC4',.5))
    vigh(c,.7);return fr.arr()
# ------------------------------------------------------------------ 5: closed
MOU=dict(back='#2A1020',mid='#3A1628',gum='#5E2338')
def behindteeth(c,t,sh=0.,op=0.,bump=(0.,0.),mid=None,back_=True):
    """inside the mouth: the tongue is the floor, the teeth a fence with moonlight behind"""
    c.clear(C(MOU['back']));c.save();c.translate((hs(t,1)-.5)*2*sh,(hs(t,2)-.5)*2*sh);P=Pen(c,6.)
    c.drawPath(topath(np.array([(620,120),(1990,-140),(1990,1200),(620,900)])),fillp('#8FA6C8'));c.drawPath(topath(np.array([(620,120),(1990,-140),(1990,240),(620,330)])),fillp('#B4C6DE'));mid and mid()                    # whoever stands outside
    P.shape([(-40,-60,0),(1990,-60,0),(1990,60),(1500,120),(1000,210),(560,250),(200,230),(-40,180,0)],MOU['mid']);[P.stroke(cr([(80+i*330,-40),(130+i*320,60),(150+i*310,150+8*i)],False),5.,False,(.1,.6),col='#1C0A16') for i in range(6)]
    from tickle import throat,uvula
    throat(c)
    if back_:
        c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#9A8AA0','#0C0508')));uvula(c,330,190,250,-.10*sin(t*.12),0.);c.restore()
    # teeth, small at the back, huge in front; closed they lock into each other
    n=9
    for i in range(n):
        u=i/(n-1.);x=640+1330*u**1.35;w=66+178*u;h=330+330*u;y0=238-190*u-op*(120+90*u);P.shape([(x-w*.52,y0-60,0),(x+w*.52,y0-60,0),(x+w*.40,y0+h*.62),(x+w*.05,y0+h,0),(x-w*.34,y0+h*.62)],mix('#8A7F86','#D8CFC4',u**.7));P.line([(x+w*.16,y0+30),(x+w*.12,y0+h*.4)],4.,(.3,.5),'#8A7F86')
    GT=[(x_,(238-190*u_-op*(120+90*u_))) for u_,x_ in((u_,640+1330*u_**1.35) for u_ in np.linspace(0,1,9))];P.shape([(560,60-op*120,0)]+[(560,262-op*120)]+[(x_+ (20 if q%2 else -20),y_+(44 if q%2 else 14)) for q,(x_,y_) in enumerate(GT)]+[(2040,60),(2040,-120,0)],MOU['gum']);P.line([(700,176-op*130),(1100,104-op*160),(1600,-4-op*190)],5.,(.3,.5),'#8A4058')
    for i in range(n-1):
        u=(i+.5)/(n-1.);x=640+1330*u**1.35;w=64+172*u;h=250+280*u;y0=800+190*u+op*(110+90*u);P.shape([(x-w*.52,y0+520,0),(x+w*.52,y0+520,0),(x+w*.38,y0-h*.62),(x,y0-h,0),(x-w*.36,y0-h*.62)],mix('#746A74','#BFB5AE',u**.7))
    tb_=lambda x_:float(np.interp(x_,[-60,160,520,900,1240,1560],[800,752,742,764,820,930]))-bump[1]*math.exp(-((x_-bump[0])/170.)**2);TP=[(x_,tb_(x_)) for x_ in np.linspace(-60,1560,24)];T=P.shape([(-60,1500,0)]+TP+[(1700,1140),(1860,1500,0)],'#8E2B38')
    P.clip(T,lambda:(P.fill(TP+[(x_-24,y_+42) for x_,y_ in TP[::-1]],'#B4434C'),[P.stroke(cr([(-40+i*190,1130),(40+i*190,960),(60+i*196,860),(130+i*192,744+i*i*2.4)],False),9.,False,(.1,.2),col=BR_T) for i in range(9)]))
    c.restore()
BR_T='#D9C49A'
def tongueduck(c,x=250,w_='#CDB9CC'):
    """has been lying there for years. Later somebody will sit on it"""
    c.saveLayer(None,skia.Paint(ColorFilter=_LT_(w_,'#0C0508')));shadow(c,x+4,ty(x)+36,60,9,'#12060C',.5);duck(c,x,ty(x)+4,.60,0);c.restore()
def ty(x): return float(np.interp(x,[-60,160,520,900,1240,1560],[800,752,742,764,820,930]))
def e5(t):
    if 14<=t<46: from looks import e5_out;return e5_out(min(29,t-14))      # from outside: a fence, and somebody at it
    if 62<=t<92: from looks import e5_duck;return e5_duck(min(25,t-62))
    fr=Frame('#000000');c=fr.c;sq=[(54,1.),(72,1.),(80,1.),(92,1.),(99,1.),(106,1.)];s_=max([max(0,1-(t-T)/5.) for T,_ in sq if t>=T] or [0.]);jolt=14*max([max(0,1-(t-T)/7.) for T in(60,86) if t>=T] or [0.])+(16*max(0,1-(t-8)/6.) if t>=8 else 0)
    z=cuts(t,[(0,(960,540,1.0),(980,560,1.06)),(46,(790,640,1.6),(800,640,1.7)),(88,(960,560,1.12),(980,570,1.2))]);c.save();c.translate(960,540);c.scale(z[2],z[2]);c.translate(-z[0],-z[1]);behindteeth(c,t,jolt)
    k=ez('out',t/8.);bx=KF(t,[(0,-300.),(8,690.,'lin'),(11,650.),(200,640.)]);
    with nlayerw(c):
        c.save();c.translate(bx,ty(max(0,min(1000,bx)))+20);c.rotate(math.degrees(-.1 if t<8 else .02));bigsock(c,0,0,.62,6.);c.restore()
        X=KF(t,[(0,-330.),(8,800.,'lin'),(10,840.),(13,800.,'out'),(24,980.,'io'),(44,980.),(50,880.,'io'),(200,880.)]);M=KF(t,[(0,-180.),(8,960.,'lin'),(10,985.),(14,930.,'out'),(30,560.,'io'),(200,560.)]);s=1.35
        b=dict(mouth='flat',eye=(bl(t,46),)*2,look=(.8,-.4),earN=(-.5,.4,1.),earF=(.3,.3,1.),hN=(-98,-36,'rest',.2),hF=(120,-40,'rest',-.1),eN=.8,eF=-.8);q=dict(eye=(bl(t,40),)*2,look=(.4,-.3),tuft=(.2,.6,1.05));fl_=1;mf=1
        if t<8: b.update(mouth='scream',eye=(1.2,1.2),earN=(-1.3,-.3,1.1),earF=(-1.0,-.3,1.1),lean=-.1);q.update(eye=(.08,.08),hN=(-40,-70),hF=(44,-72),tuft=(-.8,-.5,1.2))
        elif t<14: z_=math.exp(-(t-8)*.4);b.update(sx=.90-.30*z_,sy=1+.24*z_,mouth='grit',eye=(.05,.05));q.update(sx=1-.3*z_,sy=1+.2*z_,eye=(.1,.1))
        elif t<44: a=t*.8;b.update(mouth='grit',lean=.30,bend=.10,hN=(108,-150+4*sin(a),'flat',-.9),hF=(158,-120-4*sin(a),'flat',-.9),eN=.5,eF=-.4,over='nF' if 0 else 'F',look=(.8,-.6),fN=(-90+34*((a/pi)%1),2,.2),fF=(-10+40*(((a/pi)+.5)%1),2,.1),earN=(-.9+.1*sin(a),.3,1.),earF=(-.4+.1*sin(a),.3,1.),brow=(.0,.0),browa=(.3,-.3))
        if 14<=t<46: mf=-1
        if t>=46:
            fl_=-1;b.update(look=(.6,.5),mouth='flat' if t<62 else 'o' if t<66 else 'smile',m=.5);q.update(look=(.2,.6))
            if s_>.2: b.update(earN=(-.2,-.2,1.08),earF=(.14,-.1,1.08),eye=(1.12,1.12))
            if t>=88: b.update(hF=(130,-150,'point',-.2),eF=-.5,mouth='smile',look=(.7,.3),earN=(-.25,.2,1.05),earF=(.2,.2,1.05))
        shadow(c,X+20,ty(X)+30,130,15,'#12060C',.5);fluff(c,X,ty(X)+30,s,5.6,fl_,seed=1,**{**THIN,'thread':t*.09,**b})
        if t>=34:                                                # the duck lay here all the time
            u=ez('io',(t-34)/8.);q.update(hN=(22,-20+6*s_),hF=(52,-34+6*s_),eye=(1.2,1.2) if s_>.2 else q['eye'],tuft=(.1-.3*s_,.4,1.1+.1*s_),lean=.06)
        shadow(c,M+8,ty(M)+40,58,9,'#12060C',.5);mote(c,M,ty(M)+40,s,5.2,mf,seed=2,**q)
        if t>=20: X_=M+(54 if mf>0 else 54);duck(c,M+92 if t>=46 else M-70,ty(M)+34-10*(1 if t>=40 else 0),.60,0,1-.42*s_)
    if s_>.3:
        for a in(-2.4,-1.9,-1.4,-.9): dash(c,M+92+cos(a)*70,ty(M)+10+sin(a)*70,M+92+cos(a)*(100+30*(1-s_)),ty(M)+10+sin(a)*(100+30*(1-s_)),7,'#F6E3A8')
    c.restore();vigh(c,.7);return fr.arr()
class nlayerw:
    """darkness of the mouth: a little moon, a little red"""
    def __init__(s,c): s.c=c
    def __enter__(s): s.c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#CDB9CC','#0C0508')))
    def __exit__(s,*a): s.c.restore()
from night import _LT as _LT_
# ------------------------------------------------------------------ 6: who squeaks?
def e6(t):
    if t>=16: from looks import e6_under;return e6_under(t)        # it has a look under itself
    cam=(380,600,1.30);fr,c=nbegin(cam);S=[6,13,30,37,50,56];s_=max([max(0,1-(t-T)/6.) for T in S if t>=T] or [0.])
    k=dict(hx=150,hy=-190-14*s_,hr=.06-.05*s_,jaw=.05,lid=(.22,.22),lida=(.10,.10),look=KF(t,[(0,(.2,.1)),(8,(.2,.1)),(13,(-.9,-.1),'io'),(26,(-.9,-.1)),(34,(.9,-.2),'io'),(46,(.9,-.2)),(54,(.55,.95),'io')]),bag=.9+.05*sin(t*.3),pole=.05,pup=1-.35*s_)
    if t>=9 and t<28: k.update(hr=-.10,hx=130)
    if t>=54: k.update(lid=(.05,.05),lida=(-.2,-.2),jaw=.09,hr=.18)
    with nlayer(c):
        vrm(c,300,t=t,**k)
        if s_>.3: hx_,hy_=300+(150+190)*1.18,905-160*1.18;[dash(c,hx_+cos(a)*170,hy_+sin(a)*110,hx_+cos(a)*(210+30*(1-s_)),hy_+sin(a)*(150+30*(1-s_)),8,'#F6E3A8') for a in(-.5,-.1,.3,.7)]
    return nend(fr,cam,t,near=False)
# ------------------------------------------------------------------ 7: ah... ah...
def bodyback(c,x,y,s,u,t):
    """what one sees of him behind his own head"""
    P=Pen(c,6.);T=lambda L:R_(L,0,x,y,s);g=1+.10*max(0,u-1);P.stroke(cr(T([(-150,60),(-190,-300),(-230,-640)]),False),24*s,False);P.stroke(cr(T([(-150,60),(-190,-300),(-230,-640)]),False),14*s,False,col=GUL_);P.shape(T([(-196,-470),(-330*g,-300),(-400*g,-60),(-340*g,150),(-150,220),(0,120),(-60,-200)]),'#8F3B3F');P.line(T([(-230,-400),(-300*g,-120),(-250*g,140)]),5.,(.1,.3),'#6C2A31')
    P.shape(T([(-240,330),(-250,120),(-150,20),(120,10),(230,110),(236,330)]),'#55515F');[P.shape(T(ellp(q,330,58,64)),RU) for q in(-190,190)];[P.shape(T(ellp(q,330,34,38)),'#C9BFA6',4.) for q in(-190,190)];P.tube(T([(0,160),(0,40),(0,-60)]),(150*s,150*s,150*s),RU);[P.stroke(cr(T([(-74,140-i*44),(0,152-i*44),(74,140-i*44)]),False),4.,False,(.1,.1),col=RUL) for i in range(4)]
GUL_='#7C7889'
def frontset(t,z=1.): fr=Frame('#000000');cam=(560,560,.86*z);fr.world(cam);NH.back(fr.c,cam);nair(fr.c,cam,t);fr.end();return fr,fr.c
def uof(t): return KF(t,[(0,0.),(8,1.,'io'),(16,1.),(22,.6,'io'),(26,.6),(34,2.,'out'),(40,2.05),(48,1.4,'io'),(54,1.4),(84,3.,'io'),(88,3.05),(91,4.,'io'),(400,4.)])
def e7(t):
    fr,c=frontset(t,1+.002*t);u=uof(t);z=1.0+.0024*t+(.06 if t>=91 else 0)
    with nlayer(c): y=720-40*max(0,min(3,u))*(1 if u<3.2 else 0)*.5;bodyback(c,960,900,1.25*z,u,t);sneeze(c,960,y,1.30*z,u,t)
    nvig(c,.62);return fr.arr()
# ------------------------------------------------------------------ 8: even the clock waits
def e8(t):
    fr=Frame('#000000');cam=(1400,-60,1.5);fr.world(cam);NH.back(fr.c,cam);nair(fr.c,cam,t);fr.end();c=fr.c;P=Pen(c,6.)
    a=.34*sin(t*.42+.4) if t<11 else .34*sin(11*.42+.4)+.012*(1 if t%2 else -1)*(1 if t<30 else 0)
    with nlayer(c):
        P.shape([(700,150),(960,60),(1220,150),(1200,720,0),(720,720,0)],'#8A5B41');P.shape([(760,470,0),(1160,470,0),(1160,1010,0),(760,1010,0)],'#6B4433');P.shape([(792,500,0),(1128,500,0),(1128,980,0),(792,980,0)],'#241A24')
        px,py=960+sin(a)*400,470+cos(a)*400;P.stroke(np.array([(960,470),(px,py)]),12.,False,col='#C99B45');P.shape(ellp(px,py,62,62),'#D0A24A');P.stroke(cr(ellp(px,py,40,40),True),4.,True,col='#8E6528')
        P.shape(ellp(960,310,170,170,20),'#E6DCC6');P.stroke(cr(ellp(960,310,146,146,24),True),4.,True,col='#A08F74')
        for i in range(12): q=i*pi/6;P.stroke(np.array([(960+cos(q)*120,310+sin(q)*120),(960+cos(q)*138,310+sin(q)*138)]),8. if i%3==0 else 4.,False)
        P.stroke(np.array([(960,310),(960-62,310-62)]),11.,False);P.stroke(np.array([(960,310),(960+10,310-112)]),8.,False);P.shape(ellp(960,310,12,12),'#B8382F')
    nvig(c,.7);return fr.arr()
# ------------------------------------------------------------------ 9: the sneeze
def rays(c,x,y,r0,r1,n,seed,col,w,a,turn):
    """the same rays all the time, slowly turning: speed without flicker"""
    c.save();c.rotate(turn,x,y);radial(c,x,y,r0,r1,n,seed,col,w,a);c.restore()
def e9(t):
    T=16;fr,c=frontset(t,1.2);u=4. if t<T else KF(t,[(T,4.),(T+2,5.,'in'),(99,5.)]);k=shk(t,0 if t<T else 34*math.exp(-(t-T)*.05)) if 1 else (0,0)
    if t>=T: c.drawColor(C('#8FA3C4',.35));rays(c,960,640,260+3*(t-T),1500,46,3,'#C4BFD6',46,.60,.7*(t-T));rays(c,960,640,300+3*(t-T),1500,30,9,'#6B7FA8',30,.6,-.5*(t-T))
    c.save();c.translate(k[0],k[1])
    with nlayer(c): zz=1.62 if t<T else 1.62+.02*(t-T);bodyback(c,960,(700 if t<T else 640)+180*zz/1.3,1.25*zz/1.3,min(u,4.),t);sneeze(c,960,700 if t<T else 640,zz,u,t)
    c.restore()
    if t>=T:
        d=t-T;O=lambda i,a,sp,f,D=0:(lambda e:e>0 and (lambda r,s:(c.save(),c.translate(960+cos(a)*r,760+sin(a)*r*.8),c.rotate(e*(9+8*hs(i,2))*(1 if i%2 else -1)),c.scale(s,s),f(),c.restore()))(26*sp*e**1.35,.12+.045*e**1.45))(d-D)
        with nlayer(c):
            for i in range(9): O(i+20,hs(i,5)*2*pi,1.1+.4*hs(i,6),lambda:coin(c,0,0,44,0,.6),i%4+1)
            O(1,-2.5,1.05,lambda:spoon(c,0,200,.8,0),1);O(2,-.5,1.,lambda:pencil(c,0,200,.8,0),2);O(3,-2.9,1.35,lambda:glove(c,0,250,.8),1);O(4,2.7,1.1,lambda:knight(c,0,90,1.),1);O(5,.35,1.1,lambda:thing(c,'domino',0,0,0,1.2),2);O(6,3.5,1.2,lambda:die(c,0,0,1.4),3);O(7,-1.9,1.2,lambda:duck(c,0,0,1.,0),4);O(8,.9,1.05,lambda:bigsock(c,0,160,.5),3)
            # and the two of them; one of them holds, one doesn't
            e=d-5
            if e>0:
                s=.16+.055*e**1.28;x,y=960-30*e*.6,800-14*e
                if e<15: c.save();c.translate(x,y);c.rotate(8*sin(e*.6));fluff(c,0,110*s,s,6/s*.9 if s>.9 else LW,1,seed=t%4,**{**THIN,'sx':.86},mouth='scream',m=1.2,eye=(1.25,1.25),pup=.4,earN=(-.3,.1,1.25),earF=(.3,-.1,1.25),hN=(-150,-190,'open',0.),hF=(176,-194,'open',0.),eN=-.8,eF=.8,fN=(-60,30,-.4),fF=(80,26,.4));c.restore()
                else:                                            # poof
                    e2=e-15
                    for i in range(11): a=i*2.4+.5*hs(i,1);r=(50+62*e2)*(.8+.6*hs(i,2));q=(.62,.44,.30,.21)[i%4]*s*(.9+.03*e2);tuftball(c,x+cos(a)*r,y-20+sin(a)*r*.85,q,a+e2*(.10 if i%2 else -.13),i)
                    for i in range(14): a=i*2*pi/14+.4*hs(i,4);r=(70+88*e2)*(.6+.6*hs(i,5));hx,hy=x+cos(a)*r,y-20+sin(a)*r*.85;L_=60+50*hs(i,6);a+=1.2*(hs(i,7)-.5)+e2*.08;c.drawPath(ribbon([(hx-cos(a)*L_,hy-sin(a)*L_),(hx+sin(a)*L_*.35,hy-cos(a)*L_*.35),(hx+cos(a)*L_,hy+sin(a)*L_)],[2,6,2],6),fillp(FUD))
                    looseeyes(c,x-30,y+26*e2,1.6*1.17**e2,(.9,0.) if e2<4 else (0.,0.),0.,apart=60+(44+7*e2)*e2)
                s=.14+.05*e**1.3;c.save();c.translate(1000+52*e,790-20*e);c.rotate(e*16);mote(c,0,36*s,s*1.3,LW*1.1,1,seed=2,eye=(1.25,1.25),look=(0,0),hN=(-44,-62),hF=(48,-64),tuft=(-.2,-.2,1.2));c.restore()
        with nlayer(c):
            for ln in(1,0):                                          # one cloud: only its rim is a line, inside there are only edges of shadow
                for i in range(20):
                    q=d-29-i*.45
                    if q>0: a=hs(i,1)*2*pi;puff(c,960+cos(a)*q*(20+40*hs(i,2)),640+sin(a)*q*(12+26*hs(i,2)),90+q*q*3.2*(.6+.8*hs(i,3))+q*16,.16+.012*min(q,8),i,5.*ln,col='#F0ECF4',sh='#CFC6DA')
        d>40 and c.drawColor(C(SNL,min(1,(d-40)/6.)))
    return fr.arr()
def tuftball(c,x,y,s,rot,i=0):
    """a piece of him: the same ragged edge, only smaller"""
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s*(1 if i%2 else -1),s*(.82+.3*hs(i,8)));P=Pen(c,5.2/s**.8,None,1);P.shape([(a,b+110,*r) for a,b,*r in body(0,1+i%2)],FU);[P.line([(a,b+110) for a,b in L[0]],P.w*.75,(.45,.55)) for L in FUZZ[:4 if s>.6 else 2]];c.restore()
def looseeyes(c,x,y,s,look=(0,0),shut=0.,apart=48,w=LW):
    """what is left of him when the lint is gone"""
    c.save();c.translate(x,y);c.scale(s,s);P=Pen(c,w/s*1.0)
    for i,(ex,rx,ry) in enumerate(((0,28.,38.),(apart,18.5,31.))):
        if shut>.8: P.line([(ex-rx*.95,8),(ex-rx*.3,-3),(ex+rx*.35,-3),(ex+rx*.95,7)],P.w*1.2,(.25,.25));continue
        X=P.shape([(ex+rx*cos(a),ry*sin(a)) for a in np.linspace(0,2*pi,14,endpoint=False)],WH);pr=10.2 if i==0 else 8.2;P.clip(X,lambda:(P.fill([(ex+look[0]*(rx-pr*.75)+pr*cos(a)*.92,look[1]*(ry-pr*1.2)+pr*1.42*sin(a)) for a in np.linspace(0,2*pi,12,endpoint=False)],INK),shut>0 and P.fill([(ex-60,-90,0),(ex+60,-90,0),(ex+60,-ry+2*ry*shut,0),(ex-60,-ry+2*ry*shut,0)],FU)))
    c.restore()
def shk(t,a,seed=0): return ((hs(t,seed)-.5)*2*a,(hs(t,seed+7)-.5)*2*a)

# ------------------------------------------------------------------ 10: thirty years come down
GR=932.
def arc(t,t0,d,a,b,h):
    u=(t-t0)/d;u=min(1.,max(0.,u));return a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u-h*4*u*(1-u),u
GLOVE=[True]
CY_=[-44,40,-58,24,-50,-30,62,20,-46]                          # some lie near, some far
RINGTHERE=[True]                                             # until somebody finds it
def lost_(c,k):
    from fishing import specs,brushy
    specs(c,0,-22,.12,.86,4.6) if k=='specs' else brushy(c,120,-8,-1.52,.9,4.6)
KNI=[1770,0.]                                                 # where the knight stands, and how far it leans
PEN=[True]
def things10(c,t,k):
    """where everything lands. After the flight it stays, with a cap of snow"""
    M=(760,600)
    def it(t0,d,to,h,sp,f,cap_=None,lip=None):
        if t<t0: return
        x,y,u=arc(t,t0,d,M,to,h);w=0 if u<1 else 9*math.exp(-(t-t0-d)*.25)*sin((t-t0-d)*1.1);c.save();c.translate(x,y);c.rotate(sp*(1-u)*360+w);f();c.restore()
        if cap_ and k>.5: a=min(1,(k-.5)*2.5);w_,yy,*q_=cap_;q_=(q_+[0,0])[:2];P=Pen(c,3.2);P.shape(R_([(-w_,4),(-w_*.7,-16*a),(-w_*.1,-25*a),(w_*.6,-15*a),(w_,4),(w_*.3,8),(-w_*.3,10)],q_[1],x+q_[0],y+yy,1.),'#FFFFE9')
        if lip and k>.45 and u>=1:                               # it has snowed since: nothing simply stands on top, everything stands in it
            a=min(1,(k-.45)*2.2);w_,yy=lip;P=Pen(c,3.4,None,int(w_));L=[(-w_,16),(-w_*.72,2-8*a),(-w_*.30,-5-13*a),(w_*.16,-2-9*a),(w_*.58,-4-10*a),(w_,14)];X_=cr([(to[0]+q,to[1]+yy+v) for q,v in L],False,7);c.drawPath(topath(np.vstack([X_,[(to[0]+w_*.8,to[1]+yy+26),(to[0],to[1]+yy+32),(to[0]-w_*.8,to[1]+yy+26)]])),fillp('#EAD3C9'));c.drawPath(topath(np.vstack([X_,(X_+np.array([-4,9]))[::-1]])),fillp('#FFFFE9'));P.stroke(X_,3.5,False,(.16,.16),col=INK)
    it(3,26,(3420,640),330,-1.6,lambda:spoon(c,0,60,1.,.5),None,(70,66));PEN[0] and it(2,24,(2452,652),420,1.3,lambda:pencil(c,0,-10,.86,.17),None,(56,24))
    it(7,27,(2700,GR-36),470,-1.5,lambda:bigsock(c,0,0,.40));it(10,24,(2010,GR-66),420,1.7,lambda:reel(c,0,8,.52,.0),(46,-104),(66,4));it(6,25,(2370,GR-72),360,2.1,lambda:lost_(c,'specs'));it(5,26,(560,GR+30),300,-1.7,lambda:lost_(c,'brush'));GLOVE[0] and it(6,30,(2170,GR),520,-1.1,lambda:glove(c,0,0,.85,.05),None,(108,24))
    it(4,22,(KNI[0],GR),360,2.2,lambda:knight(c,0,0,1.05,.02+KNI[1]),(34,-205) if KNI[1]==0 else None,(76,-4) if KNI[1]==0 else None);it(8,26,(838,GR+64),500,-2.4,lambda:duck(c,0,-38,1.22,0),(40,-150,48),(104,14));it(5,28,(1064,GR-52),430,1.8,lambda:thing(c,'domino',0,-30,.52,.82),(31,-74,30,.50),(50,8));it(9,24,(1956,GR+58),380,-1.9,lambda:die(c,0,-30,1.42,.1),(44,-90),(66,8))
    for i in range(9): it(4+i,20+3*(i%4),((690,985,1152,1560,1676,1862,2052,2330,2540)[i],GR+CY_[i]),260+260*hs(i,3),2.5*(1 if i%2 else -1),lambda:coin(c,0,-10,38*(1+CY_[i]/260.),.1*(i%3-1),.42*(1-(i in(1,6))*.0)))
    if t>=10 and RINGTHERE[0]:                                   # the ring takes its time
        x,y,u=arc(t,10,44,M,(1600,GR+18),700)
        if u<1: ring(c,x,y,1.1,t*.5,4.6,False);ring(c,x,y,1.1,t*.5,4.6,True)
        else:
            z=math.exp(-(t-54)*.06);ring(c,x,y-14*z,1.1,.7*z*sin((t-54)*.9),4.6,False);ring(c,x,y-14*z,1.1,.7*z*sin((t-54)*.9),4.6,True)
def e10(t):
    if 50<=t<98: from acts5 import e10_heaps;return e10_heaps(t-50)      # three heaps, each of them lands, and the third one is all the rest
    return e10_(t)
def e10_(t,kk=None):
    if t>=98: from acts2 import e10_front;return e10_front(t-98)     # one flake, and it takes its time
    k=0. if kk is None else kk;k_=shk(t,26*math.exp(-t*.10));cam=cuts(t,[(0,(1540,430,.50),(1512,444,.527)),(98,(400,560,2.05),(404,556,2.16))]);cam=(cam[0]+k_[0],cam[1]+k_[1],cam[2]);fr,c=nbegin(cam,k)
    with nlayer(c):
        rec=math.exp(-t*.09);j=KF(t,[(0,1.15),(10,.9),(18,.06,'io')]);ld=KF(t,[(0,1.),(20,1.),(26,.35,'out'),(200,.35)]);lk=KF(t,[(26,(.2,0.)),(44,(.8,-.4),'io'),(66,(.8,-.4)),(76,(-.9,.3),'io'),(97,(-.9,.3)),(98,(.9,.35)),(103,(.9,.35)),(108,(.5,-.85),'io'),(114,(-.2,-.75)),(120,(.25,-.35)),(124,(0.,-.05)),(131,(0.,-.05)),(134,(.0,-.95),'io'),(200,(.0,-.95))])
        if t>=104: ld=KF(t,[(104,.35),(108,.10,'io'),(123,.10),(125,1.,'in'),(129,1.),(132,.30,'io'),(139,.30),(140,1.),(142,1.),(144,.26),(200,.26)])
        vrm(c,300-150*(1-rec),t=t,up=0,hd='34',hx=130-40*rec,hy=-190-90*rec,hr=-.28*rec+.10*(1-rec),jaw=j,lid=(ld,ld),lida=(-.10,-.10),look=lk,bag=KF(t,[(0,.0),(200,-.12)]),pole=-.75*rec+.35*(1-rec),lean=-.18*rec,rotb=-.10*rec,pup=.8)
        things10(c,t,k)
        if t>=102:                                               # one flake, and it takes its time: the only thing he does after the biggest sneeze of his life
            lx,ly,lr=424,436,72;fx,fy=KF(t,[(102,(560,250)),(108,(500,300),'io'),(114,(392,344),'io'),(120,(452,392),'io'),(124,(426,430),'io'),(200,(426,430))]);z=1.
            if t>=124: fy=ly+KF(t,[(124,-4.),(129,-4.),(132,-46.,'io'),(139,-46.),(140,-10.),(142,-10.),(144,-52.),(200,-52.)]);z=1.12
            c.save();c.translate(fx,fy);c.rotate(18*sin(t*.35)*(t<124));c.scale(1.6*z,1.6/z);P=Pen(c,3.);P.shape([(-15,3),(-13,-4),(-8,-4),(-7,-10),(-1,-8),(3,-12),(7,-7),(12,-7),(12,-2),(16,2),(11,5),(9,9),(3,7),(-2,11),(-6,7),(-11,8)],'#F4F0F8',2.4);P.stroke(cr([(9,-6),(17,-14),(28,-13),(33,-4)],False),1.7,False,(.0,.4));c.restore()
        for i in range(16):
            u=(t-i*.5)/34.;0<u<1 and puff(c,820+3300*(1-(1-u)**2.2)*(.35+.65*hs(i,1)),640+(hs(i,2)-.5)*520*u+120*u,130+190*hs(i,3),u,i,5.,col='#F0ECF4',sh='#CFC6DA')
    near=nend(fr,cam,t,k,int(60+260*min(1,t/16.)))
    if t<9: near=cv2.addWeighted(near,t/9.,np.full_like(near,np.array(rgb(SNL),np.uint8)),1-t/9.,0)
    return near
# ------------------------------------------------------------------ 11: hush
def e11(t):
    if t>=98: from looks_a import e11_snow;return e11_snow(t-98)
    k=1.;cam=cuts(t,[(0,(2240,562,1.0),(2240,562,1.0)),(26,(1720,640,1.30),(1720,640,1.30)),(48,(1250,720,1.5),(1250,720,1.5))]);fr,c=nbegin(cam,k);G=962.
    with nlayer(c):
        things10(c,400,k);x=1236;tuftup=KF(t,[(64,60.),(69,34.,'back'),(80,34.),(83,-10.,'back'),(87,0.)])
        looseeyes(c,1386,930,1.,KF(t,[(96,(-.9,-.1)),(120,(-.9,-.1)),(124,(0,0)),(140,(0,0))]),1. if t<100 or t in(108,109,121,122) else 0.) if t>=60 else None
        if t>=64:
            q=dict(eye=(bl(t,95),)*2,look=(0,0),tuft=(.1+.5*sin((t-64)*.5)*(t<80),.4,1.2));j=0
            if 87<=t<96: j=sin(t*1.44);q.update(eye=(.08,.08))
            if t>=96: q.update(look=KF(t,[(96,(.8,.1)),(200,(.8,.1))]));
            if t>=102: z=KF(t,[(102,0.),(104,1.,'out'),(110,.2)]);q.update(eye=(1.3,1.3),sy=1+.16*z,sx=1-.1*z,tuft=(-.2,-.1,1.2+.2*z),hN=(-38,-50),hF=(42,-52))
            c.save();c.clipRect(skia.Rect(0,-2000,4000,G+4));mote(c,x,G+tuftup,1.3,5.,1,seed=2,rot=.14*j,sway=2*j,**q);c.restore()
    if 82<=t<100: puff(c,1236,950,60,.30+(t-82)/12.,2,4.,col='#E4DEEA',sh=SNC)
    return nend(fr,cam,t,k,150)
# ------------------------------------------------------------------ 12: put together again, more or less
def ball(c,x,y,s,g,rot=0.,w=LW):
    c.save();c.translate(x,y-104*s*g);c.rotate(math.degrees(rot));c.scale(s*g,s*g);P=Pen(c,w/(s*g),None,1);X=P.shape([(a,b+110,*r) for a,b,*r in body(0,1)],FU);abs(rot)<.05 and (formshade(c,X,1),P.stroke(X,None,True));[P.line([(a,b+110) for a,b in L[0]],P.w*.8,(.45,.55)) for L in FUZZ];c.restore()
EA,EB,EL=1.05,-.35,1.0                                        # where the second ear ends up: a handle, by B
def bellyear(c,x,y,s,at,a,b,l,w=LW,px=104,py=-40):
    c.save();c.translate(x,y);c.scale(s,s);q=at(px,py);P=Pen(c,w/s,None,1);ear(P,q[0],q[1],a,b,l);an=a-pi/2;ex,ey=q[0]+cos(an)*17,q[1]+sin(an)*17;nx,ny=-sin(an),cos(an);O=[]
    for i,(u,v) in enumerate(((-24,-15),(-27,-2),(-15,9),(-7,4),(4,15),(11,5),(21,10),(25,-3),(20,-14))): O.append((ex+nx*u+cos(an)*v,ey+ny*u+sin(an)*v,*((0,) if i in(3,5) else ())))
    P.shape(O+[(q[0]+nx*16-cos(an)*20,q[1]+ny*16-sin(an)*20),(q[0]-nx*16-cos(an)*20,q[1]-ny*16-sin(an)*20)],FU,P.w*.85);c.restore()
def wrong(c,x,y,s,w,be,**k):
    at=fluff(c,x,y,s,w,1,seed=1,**{**THIN,'hide':'ce','sx':.98,**k});up=k.get('up',0.);bellyear(c,x,y-up*s,s,at,*be,w=w);return at
def e12(t):
    if t<66: from acts import e12_pump;return e12_pump(t)            # every stroke gives one thing, and what is there stays
    if 100<=t<127: from looks_a import e12_ear;return e12_ear(t-100)
    cam=cuts(t,[(0,(1330,800,1.75),(1340,798,1.80)),(66,(1330,800,1.75),(1330,800,1.75)),(127,(1232,911,5.2),(1232,911,5.2)),(158,(1330,790,1.50),(1330,788,1.56))]);w=LW*min(1.12,1.95/cam[2])*1.05*(1 if cam[2]<3 else 1.25);fr,c=nbegin(cam,1.);G=962.;X=1420.;s=1.12
    with nlayer(c):
        things10(c,400,1.)
        c.drawPath(topath(np.array([(1150,968),(1160,956),(X-60,950),(X-40,972)])),fillp('#9A8FAC',.6)) if t>4 else None
        MX_=1200.;q=dict(eye=(bl(t,58,104),)*2,look=(.7,-.5),tuft=(.2+.05*sin(t*.12),.6,1.05));mf=1
        if t<30:                                                 # like a snowman
            u=t/30.;bx=1250+(X-1250)*ez('io',u);g=.26+.74*u;ball(c,bx,G,s,g,t*.24,w);mx=bx-104*s*g-34;a=t*1.1;q.update(lean=.30,hN=(30,-44),hF=(52,-54),fN=(-22+14*sin(a),-7*max(0,cos(a))),fF=(8-14*sin(a),-7*max(0,-cos(a))),eye=(.8,.8),slant=(.5,-.5),look=(.5,0.))
        elif t<66:
            T=[30,38,46,54];n=sum(t>=z for z in T);z=min(1,(t-T[n-1])/4.);sq=1+.10*sin(min(1,(t-T[n-1])/5.)*pi)*(1);ball(c,X,G,s,1.,30*.24,w) if 0 else None
            c.save();c.translate(X,G);c.scale(1/sq**.6,sq);c.translate(-X,-G);at=lambda a_,b_:(a_,b_)
            if n>=2: c.save();c.translate(X,G);c.scale(s,s);ear(Pen(c,w/s,None,1),34,-196,.16-.3*(1-z),.35,.96*z);c.restore()
            ball(c,X,G,s,1.,0.,w)
            if n>=3: bellyear(c,X,G,s,at,EA,EB,EL*z,w)
            n>=1 and looseeyes(c,X+14*s,G-147*s,s,(-.7,.1) if t<46 else (.2,.9) if t<54 else (-.7,.2),1. if t in(35,36,51,52) else 0.,48,w)
            if n>=4: c.save();c.translate(X,G);c.scale(s,s);clip_(Pen(c,w/s,None,1),-70,-62,-.7,1.);c.restore()
            c.restore();mx=[X-190,X-150,X-170,X-160][n-1];h_=hop(t,T[n-1]-5,[150,170,20,10][n-1],10.) if t-T[n-1]<6 else 0;h2=hop(t,(T+[62])[n]-5,[170,20,10,0][min(3,n)] if n<4 else 0,10.) if n<4 and t>=(T+[62])[n]-5 else 0
            q.update(up=max(h_,h2),hN=(-20,-64),hF=(54,-70),eye=(1.1,1.1));z<1 and [dash(c,X+cos(a)*150*s,G-120*s+sin(a)*150*s,X+cos(a)*(190+20*z)*s,G-120*s+sin(a)*(190+20*z)*s,6,'#F0ECF4') for a in np.linspace(0,2*pi,9)[:-1]]
        else:
            mx=X-196;up=0.;z=1.;b=dict(sy=.70+.30*z,sx=.98*(1.20-.20*z),mouth='flat',eye=(bl(t,138),)*2,look=(.1,0.),earF=(.16,.35,.96),hN=(-98,-36,'rest',.2),hF=(122,-34,'rest',-.1),eN=.8,eF=-.8);ea=EA+.04*sin(t*.13);eb=EB;el=EL
            if t<72: b.update(eye=(1.2,1.2),mouth='flat')
            if 78<=t<94: b.update(look=(-.8,.45))
            if t>=94: b.update(look=KF(t,[(94,(.8,0.)),(99,(.35,.95),'io'),(126,(.35,.95)),(131,(-.85,.35),'io')]))
            if 102<=t<122:                                       # what is that doing here: a handle, so one lifts it
                l_=KF(t,[(107,0.),(111,1.,'io'),(116,1.),(118,.9)]) if t>=107 else 0.;ea=EA-.62*l_;eb=EB+.15*l_;h_=KF(t,[(101,(122,-34)),(107,(192,-108),'io')]) if t<107 else (192-34*l_,-108-46*l_);b.update(hF=(h_[0],h_[1],'fist' if t>=105 else 'open',-.6-.3*l_),eF=-.5,mouth='o' if t<112 else 'flat',m=.45,brow=(.3,.3))
                if t>=118: b.update(hF=(182,-96,'open',-.3))
            if 118<=t<138: q_=math.exp(-(t-118)*.16);ea=EA+.62*q_*-cos((t-118)*.85);eb=EB+.5*q_*sin((t-118)*.85)
            if t>=122: b.update(mouth='flat' if t<158 else 'smile',earF=(.05,.2,1.) if t<158 else (.2,.3,1.),look=KF(t,[(122,(.45,.7)),(126,(-.85,.35),'io')]))
            if 122<=t<158: q.update(hN=(-46+34*min(1,max(0,(t-128)/6.)),-52+32*min(1,max(0,(t-128)/6.))),hF=(48-32*min(1,max(0,(t-128)/6.)),-56+36*min(1,max(0,(t-128)/6.))),eye=(1.1,1.1) if t<130 else (.08,.08),**(lambda k:(dict(puff=1.7,rot=.09,sy=1.08,sx=.96,tuft=(-.10,.1,1.25)),dict(puff=1.1,rot=-.05,sy=.92,sx=1.05,tuft=(.35,.6,1.1)),dict(puff=1.4,rot=0.,sy=1.03,sx=1.,tuft=(.05,.2,1.2)))[k])(2 if t<132 else {0:0,1:1,2:0,3:1,4:2,5:2,6:2,7:0,8:1,9:0,10:1,11:0,12:1}[min(12,(t-132)//2)]))
            v=t-10                                                       # from here on in the wide picture
            bw=KF(v,[(156,0.),(164,1.,'io'),(176,1.),(184,0.,'io')])
            if bw>0: b.update(bend=-.34*bw,lean=-.10*bw,look=(-.6,.45+.4*bw),eye=(1-.95*bw if bw>.6 else 1.,)*2,hN=(-98+112*bw,-36-34*bw,'flat',.2),hF=(122+24*bw,-34-14*bw,'open',.2*bw),earF=(.2-.9*bw,.3-.4*bw,1.));ea=EA+.7*bw;eb=EB+.5*bw
            if 166<=t<192:                                       # a bow, as he has bowed to every thing on his wall: up, down to the knees, and it lasts
                from jump import step as S_
                b.update(bend=0.,lean=0.);b.update(S_(t-166,[(0,dict(sy=1.12,sx=.93,look=(-.8,.5),eye=(1.05,1.05),hN=(-120,-110,'open',.0),eN=.1,hF=(140,-110,'open',.0),eF=-.1,earF=(.05,.0,1.1))),(4,dict(sy=.80,sx=1.10,bend=-.42,lean=-.26,nod=-.35,look=(-.6,.9),eye=(.05,.05),hN=(-6,-40,'flat',.3),eN=.5,over='n',hF=(176,-84,'open',.1),eF=-.2,earF=(-1.5,.9,1.05))),
                    (6,dict(sy=.86,sx=1.06,bend=-.40,lean=-.24,nod=-.35,look=(-.6,.9),eye=(.05,.05),hN=(-6,-42,'flat',.3),eN=.5,over='n',hF=(170,-76,'open',.1),eF=-.2,earF=(-1.25,.7,1.))),(20,dict(sy=1.08,sx=.95,look=(-.85,.35),eye=(1.05,1.05),hN=(-98,-50,'rest',.2),hF=(122,-50,'rest',-.1),earF=(.3,.0,1.08))),(22,dict(look=(-.85,.35),eye=(1.,1.),hN=(-98,-36,'rest',.2),hF=(122,-34,'rest',-.1),earF=(.2,.3,1.)))]))
                ea=EA+S_(t-166,[(0,-.2),(4,-.9),(6,-.7),(20,.15),(22,0.)]);eb=EB
            if t>=158 and v<176: q.update(eye=(.08,.08),puff=1.2,hN=(-12,-20),hF=(16,-20),tuft=(.05,.2,1.2),rot=.05*sin(t*1.48))
            if v>=176: u=KF(v,[(176,0.),(184,.95,'io'),(188,1.02),(193,1.62,'in')]);q.update(rot=u,hN=(-34,-14),hF=(36,-14),eye=(.1,.1),tuft=(.2+.6*u,.8,1.05))
            if v>=196: b.update(mouth='laugh',m=.7,eye=(.05,.05),sy=1+.03*sin(t*.8))
            shadow(c,X+20,G+2,120*s,14,'#4A4460',.5);wrong(c,X,G,s,w,(ea,eb,el),**b)
        r=q.pop('rot',0.);shadow(c,mx+6,G+8,50,8,'#4A4460',.5)
        if r>.6: c.save();c.translate(mx,G+8-30);c.rotate(math.degrees(r));mote(c,0,30,1.2,w,1,seed=2,**q);c.restore()
        else: mote(c,mx,G+8,1.2,w,1,seed=2,rot=r,**q)
    if t>=202: puff(c,mx+50,G-4,50,.25+(t-202)/11.,3,4.,col='#E4DEEA',sh=SNC)
    return nend(fr,cam,t,1.,70)
def e2b(t): return e2(56+t)
def e3a(t): from acts import e3a;return e3a(t)                # everything hangs until they look down
def e3b(t): return e3(62+t)
def e5b(t): from tickle import tickle;return tickle(t)
def e7b(t): from tickle import cling;return cling(t)
def e7s(t): return e7(int(round(float(np.interp(t,(0,40,52,80,88),(0,46,54,88,98))))))
def e9s(t): return e9(t+8)
SHOTS=[('e1',156),('e2',72),('e3a',62),('e2b',12),('e3b',30),('e4',52),('e5',92),('e6',60),('e5b',78),('e7s',88),('e7b',48),('e9s',56),('e10',150),('e11',138),('e12',232)]
