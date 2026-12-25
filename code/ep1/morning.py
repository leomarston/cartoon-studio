"""Episode 1, "The Button", 0:00 to 1:15: a morning under the sofa, a slipper to walk behind, a cookie, a plank. Nine shots. Slippers and hand by B."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from places import *;from night import closet,_LT as _LT_
import set2 as S2
from set2 import House,dk,Y0,HZ,WARM,COOL,KINDS,vignette
from vrumm2 import vac;import heads
import human as HU
from closeups import heels
LW=4.8;CAPX=(700,470)
def hs(i,k=0.): return (sin(i*127.1+k*311.7)*43758.5453)%1
def cuts(t,L): i=max(j for j,q in enumerate(L) if t>=q[0]);T,a,b=L[i];e=L[i+1][0] if i+1<len(L) else T+90;u=(t-T)/max(1,e-T);return tuple(x+(y-x)*u for x,y in zip(a,b))
def bl(t,*T): return min([1.]+[(.05 if abs(t-q)<=1 else .5) for q in T if abs(t-q)<=2])
def lwz(cam,k=1.95): return LW*min(1.,k/cam[2])
from props_b import lintbit
def flakes(c,ev,t,col=FU,life=60):
    for t0,x,y,dr,r in ev:
        u=t-t0
        if 0<=u<life: X=x+dr*u*1.2+10*sin(u*.13+t0);Y=y+u*1.5;a=sin(u*.1+t0);lintbit(c,X,Y,r*1.2,.9*a,min(3.,.8+r*.14),int(t0),col)
# ---------------------------------------------------------------- under the sofa
ALL=('comb','key','marble','tooth','domino','stamp','thimble')
FULL=ALL+('clip','button')                                    # before he gets dressed
def den(t,cam,things=ALL,lit=1.,cap_=True):
    fr=Frame('#000000');fr.world(cam);c=fr.c;PL=under(c,t,things=things,lit=lit)
    if cap_: botcap(c,*CAPX,0,1.05)
    return fr,c,PL
def botcap(c,x,y,a=0.,s=1.,w=4.):
    """his cap, when he isn't wearing it"""
    P=Pen(c,w);n=9;z=[];T=lambda L:R_(L,a,x,y,s)
    for i in range(n+1):
        t=pi-pi*i/n;z.append((41*cos(t),4+12*sin(t),.0))
        if i<n: t2=pi-pi*(i+.5)/n;z.append((43*cos(t2),9+13*sin(t2)))
    P.shape(T([(-31,-15),(-40,-2)]+z+[(40,-2),(31,-15),(16,-23),(-16,-23)]),CA);[P.line(T([(38*cos(pi-pi*i/n),6+11*sin(pi-pi*i/n)),(31*cos(pi-pi*i/n),-6+8*sin(pi-pi*i/n))]),P.w*.55,(0.,.5)) for i in range(1,n)];P.shape(T([(29*cos(q),-15+8.5*sin(q)) for q in np.linspace(0,2*pi,12,endpoint=False)]),CAL,P.w*.6)
def denend(fr,cam,t,n=26,a=.6):
    from places import denfront;denfront(fr.c,t);lint(fr.c,t,n,'#E0B98A',seed=3);fr.end();vignette(fr.c,U_,a);return fr.arr()
def him(c,x,y,s,w,flip=1,t=0,sh=True,**k): sh and shadow(c,x-6*flip,y+2,112*s*k.get('sx',1.),14*s,'#1A1017',.5);return fluff(c,x,y,s,w,flip,seed=(t//4)%3,**{**dict(btn=0,hide='ck',thread=t*.09),**k})
SAG=dict(sx=1.10,sy=.86,bend=-.06,earN=(-1.05,1.2,1.),earF=(1.0,1.1,.98))              # without the button: a heap that can stand, just about
def bedheap(c,x,y,s,w,br=0.,t=0,ear_=0.):
    """asleep: lint, from which nobody would say hello"""
    c.save();c.translate(x,y);c.scale(s,s);P=Pen(c,w/s,None,1);c.save();c.scale(1.12+.02*br,.56+.07*br);P2=Pen(c,w/s*1.2,None,1);P2.shape(body(0,1),FU);[P2.line(L[0],P2.w*.8,(.45,.55)) for L in FUZZ];c.restore()
    if ear_>0: ear(P,-20,-96-8*br,-1.2+.9*ear_+.10*br,.5+.5*(1-ear_),.25+.67*min(1,ear_))
    c.restore()
BED=(560,862)
def m1(t): return m1_(float(np.interp(t,(0,40,104),(0,50,144))))
def m1_(t):
    """light comes in, and nobody is here"""
    lit=KF(t,[(0,.0),(50,1.,'io'),(200,1.)]);cam=KF(t,[(0,(960,540,1.0)),(20,(960,540,1.0)),(144,(720,640,1.42),'io')]);fr,c,PL=den(t,cam,things=FULL,lit=lit);w=lwz(cam);br=sin(t*.105)
    bedback(c);bedheap(c,BED[0]+20,BED[1]-86,1.0,w,br,t);bedfront(c)
    f=denend(fr,cam,t);k=KF(t,[(0,0.),(6,0.),(46,1.,'io'),(200,1.)])
    if k<1: g=cv2.transform(f,np.array([[.42,.10,.10,0],[.08,.44,.12,0],[.10,.14,.62,6]],np.float32));f=cv2.addWeighted(f,k,g,1-k,0);t<14 and (f:=cv2.convertScaleAbs(f,alpha=t/14.))
    return f
def bedback(c,x=BED[0],y=BED[1],s=1.12): P=Pen(c,4.6);T=lambda L:R_(L,0,x,y,s);P.shape(T([(-190,-62,0),(170,-70,0),(214,-34,0),(-160,-24,0)]),'#3A2832');P.shape(T([(-186,-58),(-160,-104),(-96,-96),(-40,-112),(40,-104),(110,-116),(176,-90),(206,-40),(120,-30),(-40,-24),(-150,-28)]),'#D9CDD3');P.line(T([(-150,-84),(-126,-70),(-90,-74)]))
def bedfront(c,x=BED[0],y=BED[1],s=1.12,bl_=1.,up=0.):
    P=Pen(c,4.6);T=lambda L:R_(L,0,x,y,s)
    if bl_>0: P.shape(T([(10-20*up,-118-50*up),(96,-140-40*up),(190,-108),(224,-40),(228,0,0),(60,10),(40,-40)]),'#7E8FA3');[P.line(T([(50+i*44,-116+i*6-30*up),(76+i*42,-56),(86+i*42,2)]),3.2,(.1,.2),'#56657A') for i in range(4)]
    P.shape(T([(-190,-62,0),(-160,-24,0),(-160,44,0),(-190,4,0)]),'#7D5A3B');F=P.shape(T([(-160,-24,0),(214,-34,0),(214,36,0),(-160,46,0)]),'#A97C4C');P.clip(F,lambda:(P.fill(T([(-130,-16,0),(120,-22,0),(120,30,0),(-130,38,0)]),'#8E3E3A'),P.fill(T([(54,-6),(20,-14),(-20,10),(0,24),(44,20)]),'#D9A63E')))
def m2(t):
    if 62<=t<100: from looks_a import m2_eye;return m2_eye(max(0,t-64))
    """first an arm, then an ear, then the rest"""
    cam=KF(t,[(0,(600,700,1.95)),(60,(600,690,2.0)),(74,(600,650,1.80),'io'),(140,(600,648,1.84))]);w=lwz(cam)*1.05;fr,c,PL=den(t,cam,things=FULL);x,y=BED[0]+20,BED[1]-86;bedback(c);br=sin(t*.105+15)
    if t<62:
        bedheap(c,x,y,1.0,w,br if t<34 else .3*br,t,KF(t,[(36,0.),(42,1.,'back'),(62,1.)]))
        if t>=10:                                                # an arm that belongs to nobody yet: it feels its way along the edge
            a=KF(t,[(10,(70,-40)),(16,(120,-150),'out'),(24,(150,-190),'io'),(31,(215,-130),'io'),(35,(230,-96),'in'),(38,(230,-96)),(44,(236,-100)),(56,(190,-88),'io'),(62,(170,-80))]);k='open' if t<30 else 'fist' if t<34 else 'flat';c.save();c.translate(x,y);P=Pen(c,w,None,1);arm(P,(70,-50),a,-.8,k,(-1.2 if t<24 else .2)+(.25*sin(t*.9) if 16<t<24 else 0),1);c.restore()
    else:
        u=t-62;z=KF(u,[(0,.62),(5,1.22,'out'),(10,.86),(15,.94)]);b=dict(SAG,sy=.86*z,sx=1.10*(2-z) if z>.7 else 1.3,mouth='flat',eye=(.05,.05) if u<14 else (.5,.45) if u<40 else (.7,.7),look=(.1,.2),hN=(-104,-40,'rest',.2),hF=(130,-44,'rest',-.1),eN=.8,eF=-.8)
        pe=KF(u,[(18,0.),(22,1.,'back'),(80,1.)]);pf=KF(u,[(26,0.),(30,1.,'back'),(80,1.)]);b.update(earN=(-1.05+.6*pe,1.2-.3*pe,1.),earF=(1.0-.62*pf,1.1-.3*pf,.98))
        if 34<=u<62: g=KF(u,[(34,0.),(40,1.,'io'),(54,1.),(61,0.,'io')]);b.update(mouth='scream' if g>.3 else 'o',m=.4+.7*g,eye=(.05,.05),sy=.86+.12*g,hN=(-104-30*g,-40-150*g,'fist',-.6*g),hF=(130+34*g,-44-150*g,'fist',.6*g),eN=.8-1.6*g,eF=-.8+1.6*g,earN=(-.45-.5*g,.9,1.),earF=(.38+.5*g,.8,1.))                 # the yawn
        if u>=62: b.update(eye=(bl(t,132),)*2,look=KF(u,[(62,(.1,.2)),(68,(.5,-.5),'io')]))
        if t>=134: q_=(.70,.52,.50)[min(2,(t-134)//2)];b.update(sy=q_,sx=1.02+.62*(.86-q_),eye=(1.15,1.15) if t<136 else (.05,.05),look=(.9,.2),earN=(-1.35,.5,1.) if t<138 else (-1.7,.2,1.),earF=(-.5,.6,1.) if t<138 else (-1.2,.2,1.),mouth='grit',hN=(-120,-20,'flat',.2),hF=(140,-20,'flat',-.1))       # he makes himself flat before he goes
        him(c,x-56,y+8,1.05,w,1,t,sh=False,legs=False,**b)
    bedfront(c,up=-.35 if t>=136 else KF(t,[(58,0.),(64,1.,'out'),(72,.1),(80,.2)]) if t>=58 else .08*br)
    t>=62 and flakes(c,[(63,x-150,y-150,-.8,9),(64,x+70,y-170,.8,10),(64,x-40,y-230,.2,8)],t)
    return denend(fr,cam,t)
# ---------------------------------------------------------------- 3: cap, clip, button
def brass(c,x,y,r,a=0.,w=4.,dull=0.,sx=1.):
    P=Pen(c,w,None,5);E=lambda q,n=20:[(x+q*r*sx*cos(v+a),y+q*r*sin(v+a)) for v in np.linspace(0,2*pi,n,endpoint=False)];P.shape(E(1.),mix('#D0A548','#8F7F58',dull));P.stroke(cr(E(.72),True),w*.6,True,col=mix('#8E6528','#6E6348',dull));[P.fill([(x+(dx*cos(a)-dx*sin(a))*r*sx+.17*r*sx*cos(v),y+(dx*sin(a)+dx*cos(a))*r+.19*r*sin(v)) for v in np.linspace(0,2*pi,10,endpoint=False)],INK) for dx in(-.24,.24)]
def star4(c,x,y,r,a=0.,col='#FFF3CF'): c.drawPath(topath(np.array([(x+(r if i%2==0 else r*.22)*cos(a+i*pi/4),y+(r if i%2==0 else r*.22)*sin(a+i*pi/4)) for i in range(8)])),fillp(col))
def walkb(t,sp=.75,st=26.,h=16.): a=t*sp;return dict(fN=(-26+st*cos(a),-3-h*max(0,sin(a)),-.3*max(0,sin(a))),fF=(44-st*cos(a),-3-h*max(0,-sin(a)),-.3*max(0,-sin(a))),up=5*abs(sin(a)))
FY=900.
def loc(X,s,wx_,wy,flip=-1,y=FY): return ((wx_-X)/s*flip,(wy-y)/s)
def m3(t):
    if t<20: from acts import m3_start;return m3_start(t)            # he doesn't walk out of bed, he falls out
    if 20<=t<56: from looks_a import m3_wall;return m3_wall(t-20)
    if 96<=t<144: from acts2 import m3_button;return m3_button(t-96)   # as near as one can get
    return m3_(float(np.interp(t,(0,56,86,208),(0,56,78,200))))
def m3_(t):
    cam=cuts(t,[(0,(810,668,1.52),(812,668,1.60)),(78,(866,800,3.0),(866,798,3.2)),(136,(860,730,2.2),(860,728,2.3)),(154,(880,738,1.75),(880,734,1.85))]);w=lwz(cam)*1.04;s_=1.15;X=KF(t,[(0,600.),(20,870.,'io'),(300,870.)]);gone=t>=32
    fr,c,PL=den(t,cam,things=ALL+(('clip',) if t<60.5 else ())+(('button',) if t<71 else ()),cap_=not gone);bedback(c);bedfront(c,up=.1);held=None;b=dict(SAG,mouth='flat',eye=(.75,.7) if t<44 else (1.,1.),look=(.5,-.7),hN=(-100,-40,'rest',.2),hF=(120,-44,'rest',-.1),eN=.8,eF=-.8,hide='ck' if t<44 else 'k' if t<68 else '',earN=(-.45,.9,1.),earF=(.38,.8,.98));br_=None
    if t<20: b.update(walkb(t,.72,24,10),look=(.6,.0),sy=.86+.03*sin(t*1.44))
    capat=None
    if 20<=t<44:
        q=loc(X,s_,CAPX[0]+6,CAPX[1]+26);h=KF(t,[(20,(120,-44)),(28,q,'io'),(32,q),(34,(q[0]+4,q[1]+14)),(41,(18,-236),'io'),(44,(12,-214),'in')]);b.update(hF=(h[0],h[1],'open' if t<30 else 'fist',1.2),eF=.35,sy=KF(t,[(20,.86),(28,1.0,'io'),(36,.90),(44,.88)]),look=(.45,-.9) if t<36 else (.1,-.95),fN=(-26,-0,0));t>=30 and (capat:=(X-h[0]*s_,FY+h[1]*s_-18))
    if 44<=t<56: z=math.exp(-(t-44)*.3)*cos((t-44)*.9);b.update(sy=.86-.10*z,sx=1.10+.08*z,hF=KF(t,[(44,(34,-214)),(48,(34,-216)),(55,(120,-44),'io')])+('flat',1.2),look=(0.,-.9) if t<50 else (.1,.1),cap=(0,0,KF(t,[(44,.0),(47,-.18),(51,.10),(54,0.)])))
    if 56<=t<78:                                                 # everything has its place on the wall, and then its place on him: the clip, the button
        q1=loc(X,s_,800,480);q2=loc(X,s_,884,478);h=KF(t,[(56,(100,-60)),(59.5,q1,'io'),(61,q1),(65,(-66,-66),'io'),(67,(-74,-62)),(70.5,q2,'io'),(72,q2),(76,(70,-190),'io'),(78,(96,-60),'io')]);on_=t<68
        b.update(hF=(h[0],h[1],'fist',1.2 if t<62 or t>=69 else 2.8),eF=.35 if t<62 or t>=69 else -.8,over='F' if 62.5<=t<69 else '',look=(.25,-.9) if t<61 else (-.7,.6) if t<68 else (0.,-.95) if t<73 else (.6,-.2),sy=KF(t,[(56,.88),(59.5,.99,'io'),(62,.92),(66,.88),(70.5,1.0,'io'),(78,.90)]),hide='ck' if t<66 else 'k' if 0 else '' if t>=66 else 'k',mouth='flat')
        if t<66: b['hide']='k'
        if 60.5<=t<66: held='clip'
        elif t>=71: held='button'
    if 78<=t<136:                                                # breathe on it, and rub
        ho=KF(t,[(78,(96,-52)),(84,(96,-52)),(90,(84,-74),'io'),(104,(84,-74)),(109,(34,-42),'io'),(200,(34,-42))]);d=KF(t,[(78,1.),(110,1.),(131,0.),(200,0.)]);rb=110<=t<132;r_=(15*cos(t*1.5),7*sin(t*1.5)) if rb else (0,0)
        b.update(look=(.05,.95),eye=(.62,.6),hide='',hN=(ho[0]-46+r_[0]*.3,ho[1]+10,'fist',-.2),hF=(ho[0]+36+r_[0],ho[1]+8+r_[1],'fist',2.9),eN=.8,eF=-.9,over='F',mouth='flat',sy=.88+.012*sin(t*.2))
        if 86<=t<104: g=KF(t,[(86,0.),(91,1.,'io'),(94,1.),(97,.0,'in')]) if t<97 else 0;b.update(mouth='o',m=.5+.35*(t<94),sy=.88+.07*g,lean=.06*(t>=94),eye=(.4,.4) if t<94 else (.62,.6))
        br_=(X-ho[0]*s_+r_[0]*.4,FY+ho[1]*s_+r_[1]*.4,18.5*s_*1.0,.3*sin(t*1.5) if rb else 0.,d)
    if 136<=t<154: h=KF(t,[(132,(60,-90)),(142,(96,-236),'io'),(154,(96,-232))]);b.update(look=(.65,-.85),eye=(1.,1.),hF=(h[0],h[1],'fist',-1.1),eF=.4,hide='',mouth='smile',sy=.92,hN=(-100,-40,'rest',.2));br_=(X-h[0]*s_-8,FY+h[1]*s_-14,18.5*s_,.05,0.)
    if t>=154:
        CL=170;b.update(hide='',mouth='flat')
        if t<CL: h=KF(t,[(154,(110,-150)),(159,(112,-64),'io'),(164,(14,-44),'io'),(167,(20,-52)),(170,(-22,-98),'in')]);b.update(hF=(h[0],h[1],'fist',2.9),eF=-.7,over='F',look=(-.6,.6),sy=.90,mouth='grit' if t>=164 else 'flat');br_=(X-(h[0]-18)*s_,FY+(h[1]-8)*s_,18.5*s_,0.,0.)
        else:                                                    # click, and there he is
            u=t-CL;z=KF(u,[(0,.80),(3,1.24,'out'),(7,.93),(11,1.05),(15,1.)]);b.update(btn=19,sy=z,sx=1.04 if u>=15 else 2-z if z>.85 else 1.2,bend=0.,earN=KF(u,[(0,(-.45,.9,1.)),(3,(-.10,-.1,1.22),'out'),(8,(-.40,.6,.98)),(14,(-.30,.45,1.))]),earF=KF(u,[(0,(.38,.8,.98)),(4,(.06,-.1,1.20),'out'),(9,(.26,.5,.96)),(15,(.16,.35,.96))]),eye=(1.15,1.15) if u<8 else (bl(t,190),)*2,look=(0,0) if u<10 else (.1,.05),mouth='o' if u<6 else 'smile',m=.4,hN=KF(u,[(0,(-100,-40)),(3,(-140,-100),'out'),(12,(-96,-44),'io')])+('open' if u<8 else 'rest',.2),hF=KF(u,[(0,(-28,-106)),(4,(150,-104),'out'),(12,(118,-44),'io')])+('open' if u<8 else 'rest',-.1))
    him(c,X,FY,s_,w,-1,t,**b);held and thing(c,held,X-(b['hF'][0]+6)*s_,FY+(b['hF'][1]-10)*s_,.2,1.05,w);capat and botcap(c,*capat,.1*sin(t*.4),1.12,w)
    if br_:
        brass(c,br_[0],br_[1],br_[2],br_[3],w,br_[4]);fg=KF(t,[(94,0.),(98,1.,'out'),(108,.9),(124,0.)]) if 94<=t<124 else 0
        if fg>0: X_=cr(ellp(br_[0]-2,br_[1]+2,br_[2]*.95*fg+3,br_[2]*.72*fg+2),True);c.drawPath(topath(X_),fillp('#EFE3D2',.55*fg))
        if 78<=t<154: P=Pen(c,w);c.save();c.translate(X,0);c.scale(-1,1);c.translate(-X,0);c.restore()
    if 94<=t<104: [puff(c,X-70*s_-(t-94)*4-10*k,FY-86*s_+(t-94)*(1+k),8+5*k,(t-94)/11.,k,2.4,col='#EADFD6',sh='#CDBFC0') for k in range(2)]
    if 142<=t<151: u=(t-142)/9.;star4(c,br_[0]-14,br_[1]-14,34*sin(pi*u),u*.8)
    if t>=170: flakes(c,[(170,X-90,FY-190,-1.6,11),(170,X+110,FY-170,1.7,10),(171,X-20,FY-260,-.6,9),(171,X+60,FY-270,.9,11),(172,X+130,FY-90,1.4,8)],t);t<178 and [dash(c,X+cos(a)*150,FY-120+sin(a)*150,X+cos(a)*(178+7*(t-170)),FY-120+sin(a)*(178+7*(t-170)),7,'#F6E3B0') for a in np.linspace(.2,2*pi+.2,9)[:-1]]
    return denend(fr,cam,t,18)
# ---------------------------------------------------------------- 4: good morning, everybody. And one place is empty
def cork_(c,x,y,a=0.,s=1.,w=4.): P=Pen(c,w);T=lambda L:R_(L,a,x,y,s);P.shape(T([(-24,-34,0),(24,-34,0),(19,30,0),(-19,30,0)]),'#C39A66');[P.fill(T([(u+4*cos(v),v0+3*sin(v)) for v in np.linspace(0,2*pi,7,endpoint=False)]),'#8E6A40') for u,v0 in((-8,-12),(7,-2),(-4,12),(9,-22))]
MAPN,MAPO=[92,100,108,114,118,124,131,136,142,158,166,178,184,214],[92,102,118,130,138,146,158,166,178,196,202,216,222,252]          # his search for what might fit, forty frames shorter
def m4(t):
    if t>=184: from looks_a import m4_out;return m4_out(t-184)
    if 14<=t<64: from looks_b import m4_stretch;return m4_stretch(t-14)  # up to the ceiling, for one second
    if 92<=t<142: from looks import m4_wall;return m4_wall(t-92)      # we are the empty place
    if t>92: t=int(round(float(np.interp(t,MAPN,MAPO))))
    cam=cuts(t,[(0,(850,620,1.36),(850,620,1.42)),(92,(1060,752,2.0),(1060,750,2.1)),(222,(1150,668,1.36),(1200,668,1.40))]);w=lwz(cam)*1.04;s_=1.15;OUT=(990,672);th=[k for k in ALL if not(t>=84 and k=='thimble')];fr,c,PL=den(t,cam,things=th,cap_=False);bedback(c);bedfront(c,up=.1)
    outline(c,'cap',*CAPX,0,1.10);X=KF(t,[(0,980.),(66,980.),(78,690.,'io'),(88,690.),(92,1150.),(222,1150.),(226,1150.),(252,1690.,'in')]);b=dict(btn=19,hide='',sx=1.04,mouth='smile',eye=(bl(t,8,72),)*2,look=(.7,-.5),hN=(-98,-40,'rest',.2),hF=(118,-44,'rest',-.1),eN=.8,eF=-.8);fl_=-1;held=None
    B=KF(t,[(12,0.),(22,1.,'io'),(50,1.),(60,0.,'io')])
    if 8<=t<62: b.update(bend=-.32*B,lean=-.10*B,look=(.7,-.5+.9*B),eye=(1-.95*B if B>.6 else 1.,)*2,hF=(118-26*B,-44-210*B,'fist',.4+.9*B),eF=-.8+1.2*B,hN=(-98+40*B,-40-46*B,'flat',-.4*B),cap=(52*B,-52*B,.42*B),earN=(-.30-.5*B,.45+.3*B,1.),earF=(.16+.7*B,.35,.96))
    if 66<=t<78: import gait;b.update(look=(.8,.1));b.setdefault('earN',(-.30,.45,1.));b.setdefault('earF',(.16,.35,.96));X=gait.on(b,gait.gait(t,66,980.,690.,3,4,s_,-1))
    if 78<=t<80: X=690.
    if 78<=t<92: q=loc(X,s_,574,478);h=KF(t,[(78,(118,-44)),(83,q,'io'),(85,q),(91,(118,-56),'io')]);b.update(hF=(h[0],h[1],'fist',1.),eF=.3,look=(.7,-.7));held=('thimble',X-h[0]*s_-4,FY+h[1]*s_-14) if t>=84 else None
    if 92<=t<222:
        q=loc(X,s_,OUT[0]+20,OUT[1]+6);k='thimble' if t<136 else 'cork';z=KF(t,[(92,0.),(102,1.,'io'),(118,1.),(126,0.,'io'),(136,0.),(144,1.,'io'),(158,1.),(166,0.,'io'),(200,0.),(206,1.,'io'),(216,1.),(222,0.,'io')]);PT_=11*max(math.exp(-((t-209)/1.8)**2),math.exp(-((t-215)/1.8)**2));h0=(120,-52) if t<166 else (118,-44);h=(h0[0]+(q[0]-h0[0])*z,h0[1]+(q[1]-h0[1])*z);b.update(hF=(h[0],h[1],'fist' if t<166 else 'flat',1.),eF=.3 if z>.3 else -.7,look=(.6,-.8) if z>.3 else (.5,.3),mouth='flat',over='F')
        if 104<=t<118 or 146<=t<158: T0=104 if t<120 else 146;b.update(lean=-.07,bend=-.05,look=(.55,-.7),rot=.05*sin((t-T0)*.45),eye=(1.,.72),brow=(.10,.0),browa=(.0,.25))                                                       # one steps back and looks, like in a museum
        if 118<=t<130 or 158<=t<166: b.update(look=(.6*sin((t-118 if t<140 else t-158)*.9),-.1),earN=(-.55,.8,1.),earF=(.40,.7,1.))
        if 128<=t<138: h=KF(t,[(128,(120,-52)),(133,(20,-34),'io'),(136,(-52,-40),'io'),(138,(-40,-40))]);b.update(hF=(h[0],h[1],'fist',2.6),eF=-.8,look=(-.3,.8));held=(k,X-h[0]*s_-4,FY+h[1]*s_-16) if t<135 else None                     # what doesn't fit goes into the lint; that's where he keeps things
        if t<128 or 138<=t<166: held=(k,X-h[0]*s_-4,FY+h[1]*s_-16)
        if 166<=t<178: h=KF(t,[(166,(120,-52)),(170,(20,-34),'io'),(173,(-52,-40),'io'),(178,(118,-44),'io')]);b.update(hF=(h[0],h[1],'fist' if t<173 else 'rest',2.6 if t<173 else -.1),eF=-.8,look=(-.3,.8));held=(k,X-h[0]*s_-4,FY+h[1]*s_-16) if t<172 else None
        if 176<=t<200: g=KF(t,[(176,0.),(182,1.,'back'),(192,1.),(199,0.,'io')]);b.update(hF=(118+44*g,-44-66*g,'open',-.3*g),hN=(-98-34*g,-40-66*g,'open',.3*g),eN=.8-.9*g,eF=-.8+.9*g,sy=1-.05*g,look=(.1,-.1),brow=(.35*g,.35*g),browa=(-.2,.2),earN=(-.30-.5*g,.45,1.),earF=(.16+.5*g,.35,.96),over='')
        if 200<=t<222: q=loc(X,s_,OUT[0]+16,OUT[1]-66);b.update(mouth='smile',look=(.75,-.05),hF=(h0[0]+(q[0]-h0[0])*z,h0[1]+(q[1]-h0[1])*z+PT_,'flat',.5),eF=.3)        # one day. He pats it on the head, although there is nobody
        if t>=218: b.update(earF=(.02,.0,1.14),look=(-.9,-.1),eye=(1.1,1.1))
    if t>=222: fl_=1;b.update(earN=(-.1-.9*ez('io',(t-226)/8.),.2,1.12),earF=(.05-.9*ez('io',(t-226)/8.),.1,1.12),look=(.9,0.),mouth='smile');t>=226 and b.update(walkb(t,1.15,46,34),lean=.16)
    if held:
        k,hx,hy=held;(thing(c,'thimble',hx,hy-10,.05,1.10,w) if k=='thimble' else cork_(c,hx,hy-14,-.1,1.1,w))
    him(c,X,FY,s_,w,fl_,t,**b)
    if held and t<92 or held and t>=92:
        k,hx,hy=held;(thing(c,'thimble',hx,hy-10,.05,1.10,w) if k=='thimble' else cork_(c,hx,hy-14,-.1,1.1,w));fingers(c,hx+6,hy+4,w,1.02,.05)
    return denend(fr,cam,t,18)
# ---------------------------------------------------------------- the room by day
def gapdoor(b,z,open_=.20):
    """the closet door, open a hand's width"""
    b.area(cor([(-30,-1500),(640,-1500),(640,0),(-30,0)]),'#6B4433');b.area(cor([(20,-1500),(590,-1500),(590,0),(20,0)]),'#120D16');x0=20+570*open_
    b.area([(x0,-1500,0),(590,-1500,0),(590,0,0),(x0,18,0)],'#8A5B41');w_=590-x0;[b.area([(x0+w_*.13,y0_,0),(590-w_*.13,y0_,0),(590-w_*.13,y1_,0),(x0+w_*.13,y1_,0)],'#7A4E38') for y0_,y1_ in((-1500,-750),(-690,-60))];b.area([(x0+30+11*cos(t),-640+13*sin(t)) for t in np.linspace(0,2*pi,10,endpoint=False)],'#D8A648')
    b.area([(x0-12,-1500,0),(x0,-1500,0),(x0,18,0),(x0-12,12,0)],'#5E3B2A',False)
KINDS['gap']=(gapdoor,(-50,-1510,660,40))
LGT=[(1020,1920),(-500,60)]
HM=House([(-90000,WARM)],[('gap',-1150,690,1.),('lamp',160,690,1.1),('pot',2420,730,1.),('sofa',3150,716,1.05),('shelf',4900,700,1.)],LGT,[])
def gaplamps(c,cam,on=(0.,0.),look=(0,0),X=-1150,y=690,lid=(.0,.0),peek=0.,lw=1.):
    """two dark lamps in the crack, one over the other, because he holds his head at an angle to see out"""
    from vrumm2 import eye as veye,VB
    d=dk(y);x=cam[0]+(X-cam[0])*d;c.save();c.translate(x,y);c.scale(d,d);c.clipRect(skia.Rect(22,-1500,122,0));P=Pen(c,4.6/d*.8*lw,None,2)
    for i,(ex,ey,r) in enumerate(((58,-300,50),(96,-404,38))): p={**VB,'lamp':1. if on[i]>.5 else 0.,'look':look,'lid':(lid[0],lid[1]),'lida':(.12,.12)};veye(P,p,ex+peek,ey,r,i,i==1)
    c.restore()
def day(cam,house=None): fr=Frame('#000000');fr.world(cam);HM.back(fr.c,cam);return fr,fr.c
def dayend(fr,cam,t,a=.5): HM.air(fr.c,cam,t);fr.end();vignette(fr.c,WARM,a);return fr.arr()
PLK=1420.
def plankd(c,cam,dip=0.):
    f=lambda X,y:cam[0]+(X-cam[0])*dk(y);X0=PLK-60;L=[(f(X0,770),770),(f(X0+170,770),770),(f(X0+170,1090),1090),(f(X0,1090),1090)];dip>0 and c.drawPath(shift(topath(np.array(L)),6*dip,9*dip),fillp('#3A2018'));c.drawPath(topath(np.array(L)),fillp('#B98352'));P=Pen(c,3.6);P.stroke(np.array(L),3.4,True,col=WARM.line);[c.drawCircle(f(X0+q,y),y,5*dk(y),fillp(WARM.line)) for q in(26,144) for y in(792,1060)]
GAPCAM=(-610,500,1.52)
def gappic(t,cam=GAPCAM,on=(0,0),look=(0,0),lid=(0,0)):
    """the picture that comes back at the end"""
    fr,c=day(cam);gaplamps(c,cam,on,look,lid=lid);return fr,c
def gleam(c,cam,u):
    """not on. Only: something in there is made of glass"""
    d=dk(690);x=cam[0]+(-1150-cam[0])*d;c.save();c.translate(x,690);c.scale(d,d);c.clipRect(skia.Rect(22,-1500,122,0));k=sin(pi*min(1,max(0,u+.08)));q=-30+60*u;c.save();c.clipPath(circle(58,-300,50,50),doAntiAlias=True);c.drawPath(topath(np.array([(58+q-16,-360),(58+q+6,-360),(58+q-24,-240),(58+q-46,-240)])),fillp('#EFE3B4',.9*k));c.restore();star4(c,84+q*.3,-326,30*k,.2,'#F6E9BE');c.restore()
def m5(t):
    """from under the fringe: over there"""
    cam=(GAPCAM[0],GAPCAM[1],GAPCAM[2]);fr,c=gappic(t,cam);52<=t<58 and gleam(c,cam,(t-52)/6.);HM.air(c,cam,t);fr.end();vignette(c,WARM,.5)
    # in front: the fringe, dark, and the back of his head
    lift=KF(t,[(0,0.),(12,1.,'back'),(200,1.)]);sw=6*sin(t*.07)
    for i in range(-1,14):
        x=70+i*142+3*sin(i*2.2);k=math.exp(-((x-1230)/260.)**2)*lift;Pen(c,5.).shape([(x-70,-40,0),(x+66,-40,0),(x+58+sw*.4+70*k*(1 if x>1230 else -1),168-120*k),(x+18+sw+90*k*(1 if x>1230 else -1),282-190*k,0),(x-44+sw*.4+70*k*(1 if x>1230 else -1),170-120*k)],('#4A2126','#3E1B21')[i%2])
    c.drawPath(topath(np.array([(-10,-20),(1930,-20),(1930,60),(-10,44)])),fillp('#34161C'))
    up=KF(t,[(4,300.),(14,-14.,'out'),(18,0.),(82,0.),(88,40.,'io'),(98,520.,'in'),(200,520.)]);tw=KF(t,[(20,0.),(26,-.16,'io'),(38,-.16),(44,.12,'io'),(70,.12),(76,0.,'io')])
    ea=KF(t,[(18,(-.30,.45)),(30,(-.62,.2),'io'),(44,(-.20,.3),'io'),(56,(-.52,.95),'io'),(200,(-.52,.95))]);eb=KF(t,[(18,(.26,.4)),(30,(.0,.2),'io'),(44,(.46,.2),'io'),(56,(.50,.95),'io'),(200,(.50,.95))])
    c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#B49AA8')));c.save();c.translate(1230,1270+up);c.rotate(math.degrees(tw*.30));c.scale(2.3,2.3);P=Pen(c,3.2,None,3);ear(P,-40,-196,ea[0],ea[1],1.0);ear(P,30,-198,eb[0],eb[1],1.0);P.line([(-40,-190),(-66,-226),(-104,-232),(-128,-206),(-112,-186)],2.2,(.0,.35));c.save();c.scale(-1,1);P=Pen(c,3.2,None,1);P.shape(body(0,1),FU);[P.line([(a*1.1-10,b) for a,b in L[0]],2.6,(.45,.55)) for L in FUZZ];c.restore();botcap(c,-4,-214,.05+tw*.2,1.05,3.2);c.restore();c.restore()
    return fr.arr()
# ---------------------------------------------------------------- 6: behind a slipper, exactly in step
GY,SY,SS=962.,1012.,1.12
def slip_(c,x,**k): c.save();c.translate(x,0);c.scale(-1,1);c.translate(-x,0);HU.slippers(c,x,SY,SS,w=5.,sh='#3A2018',**k);c.restore()
from special import special,D as DR_,mix as dmix,fingers
def carry(c,X,y,s,w,flip,A,B,k,t,dx=0.,dy=0.,rot=0.,sq=0.,cr_=0.,**k_):
    """he and the cookie, two of a size. A, B = two of the three drawings, k = between them; the cookie lies on both palms"""
    a=dmix(DR_[A],DR_[B],k);a['rot']=rot;a['sy']=1-sq;a['sx']=1+.7*sq;a['spot']=(*a['spot'][:3],19.);a.update(k_);h1,h2=a['aN'][-1],a['aF'][-1];mx,my=(h1[0]+h2[0])/2+dx,(h1[1]+h2[1])/2-26+dy;tl_=atan2(h2[1]-h1[1],h2[0]-h1[0])*.8+cr_
    def ck(P): c.save();c.translate(mx,my);c.rotate(math.degrees(tl_));c.scale(1/s*1.0*flip,1/s) if 0 else None;HU.crumb(c,0,-58,1.45/s);c.restore()
    shadow(c,X-6*flip,y+2,150*s/1.3,17,a=.42);special(c,X,y,a,s,w,flip,extra=dict(earF=ck));return a
def bnd(c,x,s,w,flip,t,y=GY,sh=True,**k): sh and shadow(c,x-6*flip,y+2,150*s/1.3*(1-.3*min(1,k.get('up',0)/80.)),17,a=.42);return fluff(c,x,y,s,w,flip,seed=(t//3)%3,**{**dict(btn=19,hide='',thread=t*.09),**k})
IMP=dict(mouth='flat',hN=(-92,-66,'fist',2.4),eN=-.9,hF=(66,-60,'fist',2.6),eF=-.8,lean=.06,earN=(-.62,.7,1.),earF=(-.24,.7,.98),brow=(.05,.05))     # hands on his back, an important person
PER=34.
def m6(t):
    X1=1960.;STR=HU.STRIDE*SS;HL=HU.HALT*SS;T1=1.70*PER;T2=T1+15;xs=lambda q:X1+HL+STR*(1.70-q/PER) if q<T1 else X1+HL*(1-min(1,(q-T1)/15.))
    s_=1.15
    if 27<=t<57: return heels(t)                              # by B: from the floor, behind the heel
    if t>=184: from acts import m6_run;return m6_run(t-184)     # the legs are off already, the rest is still thinking
    if 148<=t<184: from looks_b import m6_shade;return m6_shade(t-148)  # the shade goes, he stays
    if t<148:
        x=xs(t);cx=KF(t,[(0,xs(0)+120),(10,xs(10)+190),(30,xs(30)+230),(58,xs(58)+230),(76,X1+300,'out'),(148,X1+294)]);cam=(cx,692,1.0) if t<104 else (X1+560,782,1.95);fr,c=day(cam);w=lwz(cam)
        if t<T1: k=dict(step=max(1e-3,t/PER))
        elif t<T2: k=dict(halt=max(1e-3,(t-T1)/15.))
        else: k=dict(scratch=(t-88)/52. if 88<t<140 else 0.)
        # his landings are the slipper's landings
        LD=[(.20+.5*i)*PER for i in range(4)]+[T1+15];LX_=[xs(q)+(790 if q<T1 else 640) for q in LD];LX_[0]=xs(LD[0])+600;i=sum(t>=q for q in LD)-1;b=dict(IMP,look=(.8,.0),eye=(1.,1.));up=0.;X=LX_[max(0,i)]
        if 0<=i<4:
            u=(t-LD[i+1]+10.)/10.                                    # he waits on his toes, and jumps when the slipper does
            if u>0: u=min(1,u);X=LX_[i]+(LX_[i+1]-LX_[i])*u;up=118*4*u*(1-u);b.update(fN=(-60,-16+30*u,-.25),fF=(86,-26+24*u,-.2),sy=1.06,sx=.96,earN=(-.62+.5*(u-.5),.7,1.),earF=(-.24+.5*(u-.5),.7,.98))
            else: v_=t-LD[i];z=math.exp(-v_*.45);an_=ez('io',(u*10+5)/5.) if u>-.5 else 0.;b.update(sy=.98-.14*z-.10*an_,sx=1.+.10*z+.05*an_,look=(.8,.15) if v_<7 else (.7,-.55),earN=(-.62-.25*z,.7+.4*z,1.),earF=(-.24+.2*z,.7+.3*z,.98))
        elif i==4: z=math.exp(-(t-T2)*.35);b.update(sy=1-.12*z,sx=1+.10*z,look=(.8,.3) if t<98 else (.1,.6))
        if t>=100:                                               # now it itches here too
            u=min(1,(t-100)/9.);r_=sin((t-109)*.62) if t>=109 else 0;b.update(fF=(20,-2,0.),over='L' if u>.25 else '',fN=(-26-74*u-7*r_,-94*u-10*r_*u,-1.0*u+.16*r_*u),lean=.10*u,rot=-.05*u+.02*r_,up=0,look=(.4,.8) if t<120 else (.2,.3),eye=(.62,.6) if t>=118 else (1.,1.),mouth='flat' if t<118 else 'smile',sy=1+.02*r_)
        if t>=8: up=b.pop('up',up) if t>=100 else up;t<LD[0]+3 and i<0 or bnd(c,X,s_,w*1.03,-1,t,up=up,**{q:v for q,v in b.items() if q!='up'})
        slip_(c,x,**k)
        if t<LD[0]+3:                                            # out from under the fringe
            u=ez('out',t/(LD[0]+2));X=LX_[0]+260*(1-u);c.save();bnd(c,X,s_,w*1.03,-1,t,up=70*sin(u*pi),**{**b,'sx':1.1-.1*u,'sy':.8+.2*u});c.restore()
        return dayend(fr,cam,t)
    u=t-148;X=X1+640;cam=(X-330,560,.80);fr,c=day(cam);w=lwz(cam)
    x=X1-60-STR*(u/PER);b=dict(IMP);r_=sin((t-109)*.62);b.update(fF=(20,-2,0.),over='L',fN=(-100-7*r_,-94-10*r_,-1.0+.16*r_),lean=.10,rot=-.05+.02*r_,eye=(.05,.05),mouth='smile',look=(.2,.3))
    if u>=20: b.update(eye=(.7,1.05) if u<26 else (1.15,1.15),look=(.2,.3) if u<26 else (.95,-.05),mouth='smile' if u<28 else 'o',m=.45,fN=(-100,-94,-1.0),rot=-.05,earN=(-.62,.7,1.) if u<28 else (-.10,.0,1.12),earF=(-.24,.7,.98) if u<28 else (.12,.0,1.12))
    up=0.
    if u>=36:
        v=u-36;X=X-1.6*v**1.9 if v<34 else X-1.6*34**1.9;a=v*1.15;b=dict(IMP,look=(.95,0.),mouth='grit',lean=.20,hN=(-120,-90,'open',.3),hF=(130,-90,'open',-.3),eN=.5,eF=-.5,fN=(-26+56*cos(a),-3-40*max(0,sin(a)),-.4*max(0,sin(a))),fF=(44-56*cos(a),-3-40*max(0,-sin(a)),-.4*max(0,-sin(a))),earN=(-1.1,-.3,1.05),earF=(-.8,-.3,1.05));up=8*abs(sin(a))
    bnd(c,X,s_,w*1.03,-1,t,up=up,**b);slip_(c,x,step=(u/PER+.30)%1. or 1e-3)
    return dayend(fr,cam,t)
# ---------------------------------------------------------------- 7: something round falls from the sky
CKX=1640.
from jump import step as step_
def m7(t):
    if 54<=t<82: from acts import m7_pov;return m7_pov(t-54)     # what he sees
    if 142<=t<192: from acts2 import m7_top;return m7_top(max(0,t-146))     # from above: a biscuit with ears
    far=28<=t<54
    if far: t+=28
    if t<56:
        cam=(1880,330,1.37);fr,c=day(cam);HM.air(c,cam,t);fr.end();vignette(c,WARM,.5);u=max(0.,(t-2)/60.);g_=2+HU.RUBGO*60;hx,hy=900+3*sin(t*.09),800+4*sin(t*.11)
        ck=lambda:HU.crumb(c,hx,hy-14,2.3);v=t-g_
        if v>=0: fy=1.7*v*v;c.save();c.translate(0,fy);c.rotate(v*2.4,hx,hy+60);ck();c.restore()
        HU.rub(c,hx,hy,1.95,u,6.4,ck);return fr.arr()
    u=t-56;s_=1.15;cam=cuts(u,[(0,(1790,716,1.06),(1790,716,1.10)),(86,(1640,800,1.75),(1630,798,1.85))]);fr,c=day(cam);w=lwz(cam);PLKd=plankd(c,cam);SX=2220.
    if u>=136:                                                   # and there he goes: a heel, a trouser leg, out of the picture
        c.save();c.translate(0,-86);d_=step_(u,[(136,0.),(140,60.),(142,170.),(146,300.),(148,430.)]);u<150 and slip_(c,1090-d_,step=.62+.0009*d_);c.restore()
    elif u>=86: c.save();c.translate(0,-86);u<150 and slip_(c,SX-120-HU.STRIDE*SS*(u-86)/PER,step=((u-86)/PER+.30)%1. or 1e-3);c.restore()      # he passes behind him
    else: slip_(c,SX)
    X=KF(u,[(0,CKX+110),(6,CKX+110),(11,CKX-80,'io'),(15,CKX-80),(19,CKX+50,'io'),(23,CKX,'io'),(200,CKX)]);cy=KF(u,[(0,-160.),(26,GY-262*s_,'in')]) if not far else -900.;b=dict(mouth='o',m=.5,look=(.2,-1.),eye=(1.15,1.15),hN=(-96,-196,'open',-.4),hF=(120,-200,'open',.4),eN=-.6,eF=.6,earN=(-.75,.6,1.),earF=(.6,.6,1.));up=0.;fl_=-1
    if u<26 and u%8<4: b.update(fN=(-40,-10,0.))
    if 26<=u: 
        z=math.exp(-(u-26)*.26);b.update(sy=1-.38*z*cos((u-26)*.7),sx=1+.30*z*cos((u-26)*.7),mouth='flat' if u<34 else 'smile',eye=(.05,.05) if u<32 else (1.,1.),look=(.1,-1.) if u<50 else (.4,-.6),hN=(-78,-226,'flat',-.9),hF=(96,-230,'flat',.9))
    fl_=-1 if u<52 else 1                                        # he turns round and bows to the man
    B=KF(u,[(56,0.),(63,1.,'io'),(80,1.),(86,0.,'io')])
    if 52<=u<86: b.update(look=(.6,-.8+1.4*B),bend=.10*B,lean=.20*B,eye=(1-.95*B if B>.6 else 1.,)*2,hN=(-58+34*B,-228+14*B,'fist',.62),hF=(86+36*B,-228+30*B,'fist',-.62),eN=-1.05,eF=1.05,over='nr',mouth='smile',earN=(-1.0-.3*B,-.2,1.),earF=(1.0-.3*B,.2,1.))
    if u>=86: b.update(look=(.3,-.9),eye=(bl(u,108,126),)*2,rot=.03*sin(u*.22),hN=(-78,-226+3*sin(u*.22),'flat',-.9),hF=(96,-230-3*sin(u*.22),'flat',.9))
    if 26<=u<52 or u>=86:
        if u<52: z=u-26;st=math.exp(-z*.24)*cos(z*.72);o=0. if u<33 else 1.;carry(c,X,GY,s_,w*1.03,-1,'carryA','carryB',KF(u,[(26,0.),(38,.0),(46,.45,'io'),(60,.45)]),t,sq=.34*st if st>0 else .16*st,rot=.03*sin(u*.5)*(u>32),cr_=.10*sin(u*.55),**(dict(ey=[(18,-108,28,30,0,.0,0,0,0,0,0),(66,-110,18.5,26,0,.0,0,0,0,0,0)]) if u<33 else {}))
        else: q_=(u-86)/64.*2*pi;k=.5-.5*cos(q_*1.5);carry(c,X,GY,s_,w*1.03,1,'carryC','carryA',k,t,rot=-.045+.09*k,cr_=.16*sin(q_*1.5+.6),dx=6*sin(q_*1.5))
        if 26<=u<34: [dash(c,X+cos(a)*130,GY-300+sin(a)*90,X+cos(a)*(160+6*(u-26)),GY-300+sin(a)*(112+5*(u-26)),7,'#FFF0C8') for a in(-2.7,-2.2,-.95,-.45)]
        return dayend(fr,cam,t)
    52<=u<86 or bnd(c,X,s_,w*1.03,fl_,t,**b)
    sy_=b.get('sy',1.);q=(X+fl_*((14 if 52<=u<86 else 8)+50*B),(cy if u<26 else GY-(282 if 52<=u<86 else 262)*s_*sy_+34*B)-22);c.save();c.translate(*q);c.rotate((u*9 if u<26 else 0)+(4*sin(u*.22) if u>=86 else 0)+fl_*16*B);HU.crumb(c,0,-40*1.45,1.45);c.restore()
    52<=u<86 and bnd(c,X,s_,w*1.03,fl_,t,**b)                # the biscuit stands behind the cap, and two fists hold it
    if 26<=u<34: [dash(c,X+cos(a)*130,GY-300+sin(a)*90,X+cos(a)*(160+6*(u-26)),GY-300+sin(a)*(112+5*(u-26)),7,'#FFF0C8') for a in(-2.7,-2.2,-.95,-.45)]
    return dayend(fr,cam,t)
# ---------------------------------------------------------------- 8: the plank
def m8(t):
    if 88<=t<146: from looks_b import m8_foot;return m8_foot(t-88)   # from the near end of the plank
    if 54<=t<88:
        cam=(GAPCAM[0]-60,GAPCAM[1]+30,1.52);on=(t>=66,t>=74);fr,c=gappic(t,cam,on,KF(t,[(66,(0.,0.)),(78,(0.,0.)),(81,(.85,.05),'io'),(90,(.85,.05))]),lid=(.0,.0) if t<77 else (.18,.18));return dayend(fr,cam,t)
    s_=1.15;cam=cuts(t,[(0,(1635,799,1.8),(1635,799,1.8)),(88,(1470,800,1.80),(1464,804,1.95))]);fr,c=day(cam);w=lwz(cam);dip=KF(t,[(37,0.),(39,1.,'out'),(98,1.),(128,0.,'io')]);plankd(c,cam,dip)
    X=KF(t,[(0,1640.),(6,1640.),(16,1570.,'io'),(24,1570.),(36,1490.,'io'),(200,1490.)]);G=GY;b=dict(mouth='smile',look=(.5,.2),eye=(bl(t,4),)*2,hN=(-78,-226,'flat',-.9),hF=(96,-230,'flat',.9),eN=-.5,eF=.5,earN=(-.75,.6,1.),earF=(.6,.6,1.));B=0.
    if t<37: B=max(0,sin(pi*min(1,max(0,(t-2)/16.))))*.8+max(0,sin(pi*min(1,max(0,(t-20)/16.))))*.8;b.update(lean=.16*B,bend=.08*B,look=(.6,.3),eye=(1-.95*B if B>.6 else 1.,)*2);k=6<=t<16 or 24<=t<37;u=((t-6)/10. if t<16 else (t-24)/12.);k and b.update(fN=(-26-46*sin(u*pi/2) if u<1 else -26,-26*sin(u*pi),.1),fF=(44+20*(1-u),-2,0.))
    if t>=36: b.update(look=(.6,.3) if t<42 else KF(t,[(42,(.6,.3)),(45,(-.98,-.05),'io'),(54,(-.98,-.05))]) if t<54 else (-.98,-.05) if t<92 else (-.35,.95),eye=(1.18,1.18) if t<92 else (1.05,1.05),pup=.7,mouth='grit' if t<126 else 'flat',earN=(-.12,.0,1.12),earF=(.10,.0,1.12),fN=(-60,0,0.),fF=(44,0,0.),sy=1.04)
    if t>=92:                                                    # very, very slowly. It still talks, only backwards
        u=KF(t,[(98,0.),(128,1.,'io'),(200,1.)]);tr=1.2*sin(t*1.45)*(t<130);b.update(fN=(-60+14*u+tr,-44*u,-.25*u),lean=.10*u,hN=(-78,-226+tr,'flat',-.9),earN=(-.35,.5+.2*u,1.05),earF=(.3,.5+.2*u,1.05))
        if t>=130: b.update(look=KF(t,[(130,(-.35,.95)),(136,(.05,.0),'io'),(146,(.05,.0)),(150,(-.98,-.05),'io')]),mouth='smile' if t<146 else 'grit',earN=(-.35,.6,1.05) if t<146 else (-.10,.0,1.14),earF=(.3,.6,1.05) if t<146 else (.10,.0,1.14))
    if t<37:                                                     # backwards, bowing: one foot feels for the floor
        ph=KF(t,[(0,0.),(6,0.),(11,1.,'io'),(16,2.,'io'),(24,2.),(30,3.,'io'),(36,4.,'io'),(99,4.)]);k=1-abs((ph%2)-1);carry(c,X,G,s_,w*1.03,1,'carryA','carryB' if ph<2 else 'carryC',k,t,rot=.10*B,cr_=.18*sin(ph*pi)+.10*B,dx=8*sin(ph*pi),mouth='grit')
    else:
        tr=(1.6*sin(t*1.46) if t<130 else 0);jo=KF(t,[(37,0.),(39,1.,'out'),(46,0.,'io'),(300,0.)]);u=KF(t,[(98,0.),(128,1.,'io'),(200,1.)]);lk=b['look'];e=1.16 if t<92 else 1.02;o=bl(t,64,112,140);mo='grit' if t<126 else 'smile' if 134<=t<146 else 'flat' if t<146 else 'grit'
        a=dmix(DR_['carryA'],DR_['carryC'],.35*(1-u));E=[(*q[:4],q[4],o*e,max(-1,min(1,lk[0])),max(-1,min(1,lk[1])),0,0,0) for q in a['ey']];ln=((-44+4*u,-34),(-92-24*u,-30-34*u),(-58-40*u+tr*(u>0),3-46*u,-.05-.25*u if u<.02 else -.05*(1-u)+.0,-1,1.))
        carry(c,X,G,s_,w*1.03,1,'carryA','carryC',.35*(1-u),t,sq=-.10*jo,cr_=.05*sin(t*.30)*(t>92)+.02*tr,dx=0,mouth=mo,ey=E,lN=ln,br=None if 134<=t<146 else a['br'])
    if 37<=t<46: [dash(c,1430+q*70,1000,1430+q*(100+4*(t-37)),986,6,'#FFF0C8') for q in(-1,1.3)]
    return dayend(fr,cam,t)
SHOTS=[('m1',104),('m2',140),('m3',208),('m4',214),('m5',98),('m6',218),('m7',206),('m8',156)]
