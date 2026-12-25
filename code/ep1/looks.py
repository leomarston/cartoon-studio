"""New places for the camera inside shots that exist: the same frames, the same beats, seen from somewhere else. One function a setup, named after its shot. By B."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from stage import *
from stage import _n,_LT_
from vrumm2 import vac,VB,HEADS;import heads
from mote import mote
def ez_(t,a,b): return ez('io',(t-a)/float(b-a))
def mix2(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
# ------------------------------------------------------------------ the chase, by day
def c4_under(t):
    """t: 0..30. From the floor behind him. It has recognised him. A smile helps sometimes; the ears try it too. Then the jaw comes down"""
    import chase as CH
    z=1+.0022*t;cam=Cam((1830,60,-2400),(1240,800-1.5*t,-560),1000*z,-6);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,rug=False,left=-1500.);op=KF(t,[(0,0.),(24,.0),(28,.95,'in'),(40,1.)]);dn=KF(t,[(0,0.),(22,0.),(24,-.3,'out'),(28,1.,'in'),(40,1.)]);v=ez_(t,9,16)
    BX,BZ=1010.,-1240.;b_=cam.p(BX+40,215,BZ);blot(c,cam,BX-20,BZ,330,120)
    hx,hy=735+6*sin(t*.3)+50*max(0,dn),470-14*v+50*dn+5*sin(t*.2);k=.86+.12*max(0,dn)
    hose(c,[(b_[0]-16,b_[1]+30),(b_[0]+56,b_[1]-110),(hx-10,hy+150)],[126,160,280])
    with stand(c,cam,BX,BZ,k=.35): vac(c,0,0,1.75,4.6,1,nohead=True,bag=1.15+.05*sin(t*.5),pole=-.2,plug=False,tail=[(-380,-470),(-520,-440),(-700,-460),(-1500,-380)])
    monster_under(c,hx,hy,k,t,op=op,lid=(.02+.32*v,.02+.32*v),la=(.30*v-.05,-.30*v+.05),look=((.50,.12),(.42,.12)),pup=.42+.40*v,snarl=v,rot=-.05+.04*dn,w=5.6)
    sm=.16*max(0,sin((t-7)*.95))*(7<=t<13);j=2.2*sin(t*2.1)*(t>14)
    CH.fback(c,1395+j,1236,2.35,5.6,0,cook=True,still=-.12+sm*1.4-.30*(t>=24))
    lens(c,fr,WARM,.62);return fr.arr()
def bigbutton(c,x,y,r,k,rot=0.,w=6.,sh=.5,hole=.0):
    """his button, lying flat, so near that it is a table. k: how flat (ry/rx)"""
    P=Pen(c,w);h=r*.20;E=lambda q,dy=0.,n=30:[(x+q*r*cos(a),y+dy+q*r*k*sin(a)) for a in np.linspace(0,2*pi,n,endpoint=False)]
    c.drawPath(topath(np.array([(x+r*.10+1.10*r*cos(a),y+h*1.15+r*k*1.18*sin(a)) for a in np.linspace(0,2*pi,30,endpoint=False)])),fillp('#241318',sh))
    side=[(x+r*cos(a),y+h+r*k*sin(a)) for a in np.linspace(0,pi,18)]+[(x-r,y,0),(x+r,y,0)];X=P.shape(side,'#8E6528');P.shape(E(1.),'#D0A24A');c.save();c.clipPath(topath(P.pts(E(1.))),doAntiAlias=True);c.drawPath(topath(P.pts(E(.99,-r*k*.10))),fillp('#E4BD68',.55));c.restore();P.shape(E(.80,r*k*.03),'#B98A38',w*.8);P.shape(E(.76,r*k*.09),'#C9993F',w*.7,line=False)
    for sg in(-1,1): hx,hy=x+sg*r*.23*cos(rot),y+r*k*.06+sg*r*.23*k*sin(rot);P.shape([(hx+r*.105*cos(a),hy+r*.105*k*1.15*sin(a)) for a in np.linspace(0,2*pi,14,endpoint=False)],'#4A2F1A',w*.8)
def nearpaw(c,A,B,s,spread=1.,w=6.,col=FU,bend=(0,50),dr=pi/2):
    """an arm that comes at us: thin at the shoulder A, large at the hand B; dr = where the fingers point (pi/2 = down the picture)"""
    P=Pen(c,w);m=((A[0]+B[0])/2+bend[0],(A[1]+B[1])/2+bend[1]);P.tube([A,m,B],(34*s*.8,46*s,66*s),col,ends=(False,False));x,y=B;U=lambda f,q:(x+(cos(dr)*f-sin(dr)*q)*s,y+(sin(dr)*f+cos(dr)*q)*s*.80)
    for a,l,g in((-.95,96,30),(.85,92,-30),(-.30,124,12),(.28,122,-12)):
        a*=spread;P.tube([U(12,-g*.9),U(l*.55*cos(a)+16,-l*.62*sin(-a)),U(l*cos(a)+10,l*sin(a))],(42*s,46*s,42*s),col)
    P.shape([U(-34,-46),U(4,-56),U(40,-40),U(52,0),U(40,40),U(4,56),U(-34,46)],col,line=False);[P.line([U(-34,q*46),U(-6,q*55),U(24,q*50)],w,(.1,.5)) for q in(-1,1)];[P.line([U(66,q-3),U(46,q)],w*.8,(.1,.5)) for q in(-20,20)]
def c10_near(t):
    """t: 0..20. The camera lies beside the button. A hand comes; and from above, something that also wants it"""
    z=1+.002*t;cam=Cam((2660,62,-2130),(3330,250,-1050),1150*z,3);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM)
    u=ez('io',t/16.);X,Z=3352-40*u,-1330.;blot(c,cam,X,Z,190,70)
    with stand(c,cam,X,Z,k=.4): fluff(c,0,0,1.62,5.,-1,seed=(t//6)%3,**dict(btn=0,mouth='flat',look=(.55,.95) if t<13 else (.55,-.6),eye=(1.1,1.1),pup=.75 if t<13 else .5,sy=.70,sx=1.10,lean=.06,bend=.10,earN=(-1.15,-.2,1.),earF=(.95,-.2,1.) if t<13 else (.5,.2,1.05),hN=(-104,-34,'rest',.2),hF=(60,-70,'fist',.1),eN=.5,eF=.35,fN=(-46,0,0.),fF=(40,-3,0.),turn=.8,nod=-.1 if t<13 else .25))
    v=KF(t,[(0,0.),(13,1.,'io'),(20,1.03)]);d=KF(t,[(0,0.),(3,0.),(18,1.,'io')]);A=cam.p(X-150,96,Z)
    bigbutton(c,700,868,250,.27,.5)
    nearpaw(c,A,(A[0]-10-104*v,A[1]-46+92*v),.80+.25*v,.65+.35*v,w=6.2,bend=(6,30-60*(1-v)),dr=2.55-.15*v)
    c.save();c.translate(-330-20*d,-330+330*d+5*sin(t*.3));c.scale(3.5,3.5);HEADS['34'](Pen(c,6.6/3.5,None,1),{**VB,'lid':(.1,.1),'lida':(0,0),'look':(.7,.85),'jaw':.10+.04*d,'snarl':0.,'roll':t*.004},0,0,.10+.12*d);c.restore()
    lens(c,fr,WARM,.6);return fr.arr()
def headbehind(c,x,y,s,w,look=0.,tilt=0.):
    """the monster's head from behind: a dome, and two lamps that look at something else"""
    c.save();c.translate(x,y);c.rotate(math.degrees(tilt));c.scale(s,s);P=Pen(c,w/s,None,5)
    P.shape([(-236,30),(-228,84),(-120,116),(120,116),(228,84),(236,30)],RU)
    for ex,r in((-104,80),(100,74)): X=ex+26*look;P.shape([(X-22,-300,0),(X+22,-300,0),(X+34,-190),(X-34,-190)],GU);P.shape(ell(X+30*look,-330,r*1.1,r*1.14,22),LA);P.shape(ell(X,-330,r*1.12,r*1.12,22),GUL);P.shape(ell(X-10*look,-328,r*.62,r*.62,18),GU,w/s*.8);P.line([(X-r*.8,-372),(X-r*.3,-404),(X+r*.2,-410)],w/s,(.3,.4),'#A9A5B6')
    H=P.shape([(-250,40,0),(-262,-60),(-220,-160),(-120,-214),(0,-226),(120,-214),(220,-160),(262,-60),(250,40,0),(120,58),(0,62),(-120,58)],EN);light2(c,H,END,ENL,.45,.6,(22,-18),(0,9));P.clip(H,lambda:P.fill([(-300,10),(-120,26),(0,30),(120,26),(300,10),(300,90,0),(-300,90,0)],END));P.stroke(H,None,True);P.stroke(cr([(-256,6),(-120,26),(0,30),(120,26),(256,6)],False),w/s*.85,False,(.05,.05))
    [P.line(L,w/s,(.4,.4)) for L in([(-60,-150),(0,-164),(60,-150)],[(-90,-116),(0,-132),(90,-116)])];c.restore()
def c7_sofa(t):
    """t: 0..24. From the dark under the sofa: out there in the sun something golden rolls away, and somebody large looks after it"""
    import chase as CH
    XS,ZF,YC=3190.,-520.,232.;cam=Cam((4230+1.2*t,84,-96),(2700,190,-1080),1500,2);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,left=-1500.,z0=-20000.,rug=False,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.)))
    MX,MZ=2330.,-1330.;blot(c,cam,MX,MZ,330,110);v=ez('io',t/20.)
    with stand(c,cam,MX,MZ,k=.2): vac(c,0,0,.96,4.4,-1,hd='34',hx=150+40*v,hy=-66-10*v+4*sin(t*.2),hr=.10-.04*v,jaw=.10,lid=(.05,.05),lida=(-.1,-.1),look=(.55+.35*v,.75-.3*v),pup=.8,bag=.7,pole=-.1,plug=False,tail=[(-300,-420),(-520,-300),(-900,-120)],snarl=0.)
    # the button: a wheel of gold, going
    u=t/24.;bx,bz=2330-330*u,-1900-950*u;blot(c,cam,bx-20,bz,40,13)
    with stand(c,cam,bx,bz,k=.2): P=Pen(c,4.);r=36.;P.shape(ell(5,-r,r*.80,r),'#8E6528');P.shape(ell(-3,-r,r*.74,r),'#D3A94C');P.stroke(cr(ell(-3,-r,r*.5,r*.7),True),2.6,True,col='#8E6528');a=t*.75;[P.fill(ell(-3+q*r*.25*cos(a)*.74,-r+q*r*.25*sin(a),4.6,6),INK) for q in(-1,1)]
    # the sofa from below: ceiling, darkness, and the fringe with the sun behind it
    DK='#1B0E13'
    with plane(c,floorp(cam)): c.drawRect(skia.Rect(XS,0,9000,-ZF),fillp(DK,.80));c.drawPath(topath(np.array([(XS,60),(XS+130,90),(XS+150,-ZF),(XS,-ZF)])),fillp('#8A5638',.35))
    with plane(c,wallp(cam)): c.drawRect(skia.Rect(XS,-900,9000,0),fillp(DK))
    with plane(c,cam.m((0,YC,0),(1,0,0),(0,0,-1))): c.drawRect(skia.Rect(XS,-60,9000,-ZF),fillp(DK))
    def frg(M,L0,L1,part,at,seed):
        with plane(c,M):
            P=Pen(c,3.6);n=int((L1-L0)/42)
            for i in range(n):
                q=L0+i*42.;g=(q+20-at)/120.;f=part*(1 if g>0 else -1)*1.38*math.exp(-.5*abs(g)**3)+.05*sin(t*.3+i);ex,ey=q+20+sin(f)*142,cos(f)*142;nx,ny=cos(f),-sin(f);P.shape([(q,0,0),(q+38,0,0),(q+20+(ex-q-20)*.6+nx*14,ey*.6+ny*14),(ex,ey,0),(q+20+(ex-q-20)*.6-nx*14,ey*.6-ny*14)],('#6B4225','#5C3720')[(i+seed)%2],3.4)
    frg(cam.m((XS,YC,0),(0,0,-1),(0,-1,0)),0,-ZF,0.,999,0);frg(cam.m((XS,YC,ZF),(1,0,0),(0,-1,0)),0,1000,KF(t,[(0,.7),(5,1.,'back'),(99,1.)]),430.,1)
    LTD=_LT_('#8C7A8A','#000000');fx,fz=3440.,-300.;pk=ez('back',t/7.)
    with stand(c,cam,fx+60,fz+110,k=.3,tint=LTD): CH.crumbck(c,30,-92,86,-.3)
    with stand(c,cam,fx-20*pk,fz,k=.3,tint=LTD): c.save();c.scale(1.,.80);CH.fback(c,0,0,1.06,5.,0,cook=False,capp=True,still=.35-.30*pk+.05*sin(t*.5),arms=lambda sg:((-186,-236),.9) if sg<0 else ((96,-30),0.));c.restore()
    lens(c,fr,WARM,.7);return fr.arr()
def monster_away(c,cam,X,Z,t,s=1.2,tint=None):
    """it goes home, seen from behind: the bag last, and in the bag something round with two holes"""
    a=abs(sin(t*.35));sw=.035*sin(t*.35)
    blot(c,cam,X,Z,250*s,110*s)
    with stand(c,cam,X,Z,k=.25,s=s,tint=tint):
        headbehind(c,-46+10*sin(t*.35),-392-6*a,.80,5.,-.2+.2*sin(t*.12),.04*sin(t*.35));P=Pen(c,4.4)
        P.tube([(-30,-400),(-22,-320),(0,-240)],(84,88,92),RU);[P.stroke(cr([(-66+i*5,-376+i*34),(-26+i*4,-366+i*34),(16+i*5,-376+i*34)],False),4.,False,(.1,.1),RUL) for i in range(4)]
        X_=P.shape([(-150,-34),(-160,-130),(-120,-204),(0,-226),(120,-204),(160,-130),(150,-34)],GU);light2(c,X_,GUD,GUL,.45,.6,(14,-16),(-2,6));P.stroke(X_,None,True)
        for sg in(-1,1): P.shape(ell(sg*150,-44,27,48),RU);P.shape(ell(sg*156,-44,13,26),'#EBDDBE',3.4)
        c.rotate(math.degrees(sw));P.stroke(np.array([(36,-150),(66,-640)]),27,False);P.stroke(np.array([(36,-150),(66,-640)]),17,False,col=GUL);P.tube([(66,-640),(70,-700),(34,-744)],(26,30,26),RU)
        B=P.shape([(40,-560,0),(66,-560,0),(104,-470),(146,-330),(150,-200),(96,-104),(20,-92),(-58,-116),(-96,-210),(-78,-340),(-14,-470)],'#8F3B3F');light2(c,B,'#6C2A31','#B8615A',.55,.55,(18,-12),(-7,6));P.stroke(B,None,True);[P.line(L,3.6,(.1,.2),'#6C2A31') for L in([(44,-540),(0,-380),(-24,-150)],[(62,-540),(98,-380),(96,-150)])]
        bx,by=28+3*sin(t*.35),-232+4*a;P.shape(ell(bx,by,50,48,18),'#B25A55',4.);P.stroke(cr(ell(bx,by,34,32,18),True),3.4,True,col='#6C2A31');[P.fill(ell(bx+q*11,by+q*5,6,6.4,8),'#6C2A31') for q in(-1,1)];[P.line(L,3.4,(.2,.6),'#6C2A31') for L in([(bx-54,by+12),(bx-84,by+50)],[(bx+54,by+16),(bx+82,by+54)],[(bx,by-52),(bx+6,by-92)])]
def c14_away(t):
    """t: 0..30. He still holds the cookie out. It isn't wanted; and what goes there is his"""
    import chase as CH
    cam=Cam((3830,215,-1800),(2300,330,-1130),1340,-3);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,left=-1500.,z0=-9000.,rug=False,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.)));X=2700-34*t
    with plane(c,floorp(cam)): Pen(c,15.).stroke(cr([(X+60,1130),(X+380,1190),(X+700,1120+20*sin(t*.2)),(X+1100,1210),(X+1700,1180),(X+2600,1300)],False,8),15.,False,col='#2A2630')
    monster_away(c,cam,X,-1130.,t);u=ez('io',(t-8)/16.);bx,by=1330.,1190.;k=2.15
    CH.crumbck(c,bx-372,by-500+107*u,196,-.1);CH.fback(c,bx,by+20*u,k,5.8,0,cook=False,still=.28+.42*u,arms=lambda sg:((-126,-150+50*u),.5,'fist') if sg<0 else ((104,-40+10*u),0.))
    lens(c,fr,WARM,.62);return fr.arr()
# ------------------------------------------------------------------ the fishing, by night
NT=_LT_('#C2CAE4','#070812')
def teethrow(c,y,s,n=7,x0=-60.,dx=330.,w=7.,col='#EBDDBE',up=True,seed=0):
    """the monster's teeth, so near that they are a fence"""
    P=Pen(c,w);k=1 if up else -1
    for i in range(n): x=x0+i*dx;h=(250+60*(i%2)+30*hs(i,seed))*s;P.shape([(x-96*s,y+60*k,0),(x+96*s,y+60*k,0),(x+62*s,y-k*h*.66),(x+6*s,y-k*h,0),(x-54*s,y-k*h*.62)],col)
def night_(c,cam,**k): room(c,cam,NIGHT,**k)
def f3_low(t):
    """t: 0..26. Something bites. From the floor of the mouth: he hangs on the line with everything he has"""
    k=t*.86;p=ez('io',t/12.);z=1+.0018*t;cam=Cam((930,70,-2010),(1610,300,-1240),1180*z,-4);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam);X,Z=1560+26*p,-1290.;blot(c,cam,X+20,Z,170,70,'#0C0B14',.5);q=.5+.5*sin(k)
    b=dict(btn=0,hide='ck',turn=.10,sx=.80,sy=.96-.05*q,lean=.16*sin(k*.5),bend=-.10-.12*q,mouth='grit',m=.8,look=(-.05,.7),eye=(.05,.05) if q>.62 else (1.1,1.1),lid=(0,0),browa=(.4,-.4),brow=(-.05,-.05),earN=(-.55-.25*q,.9,1.02),earF=(.50+.25*q,.8,1.02),hN=(-14,-34-8*q,'fist',.2),hF=(30,-48-8*q,'fist',-.2),eN=1.1,eF=-1.1,over='F',fN=(-78,-22,.75),fF=(82,-20,-.75),thread=t*.09)
    with stand(c,cam,X,Z,k=.4,tint=NT): fluff(c,0,-6*q,1.62,5.2,-1,seed=(t//2)%3,**b)
    A=cam.p(X-12,84+12*q,Z-60);j=4*sin(t*2.7);w=lambda a,b_,n: [Pen(c,a).stroke(cr([(A[0],A[1]),((A[0]*.45+700*.55),(A[1]*.45+900*.55)+j),(560,1130)],False,8),a,False,col=b_) for _ in range(n)]
    w(13.,INK,1);w(7.,'#D9AE57',1)
    with nlayer(c): teethrow(c,1110,.92,7,-80,330)
    lens(c,fr,NIGHT,.7);return fr.arr()
def f5_back(t):
    """t: 0..28. The same line from the other end: how small he is, and what comes with it"""
    from shots3 import front;import chase as CH
    p=KF(t,[(0,.25),(12,.42,'io'),(16,.34),(28,1.,'io'),(60,1.)]);k=t*.8;z=1+.0016*t;cam=Cam((1720,430,-1700),(860,225,-1300),1230*z,3);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,left=-1500.);br=.5+.5*sin(t*.12);op=.40+.05*br;s_=.92;X,Z=830.,-1330.
    blot(c,cam,X-60,Z,430,190,'#0C0B14',.55)
    with stand(c,cam,X-420,Z+170,k=.3,tint=NT): vac(c,0,0,1.35,4.6,1,nohead=True,bag=.7+.4*br,pole=.1,plug=False,tail=[(-420,-420),(-560,-160),(-900,-30),(-1300,-16)])
    h=70+250*op;y=-(h+142)*s_
    with stand(c,cam,X,Z,k=.45,tint=NT):
        front(c,0,y,s_,op=op,sw=0.,lid=1.02,look=(0,0),pup=1.,snarl=0.,roll=t*.004);P=Pen(c,5.4);T=[(-96,y+h*.62),(-104,y+h+60),(-116-20*p,y+h+150+70*p),(-70,y+h+190+150*p),(0,y+h+204+170*p),(70,y+h+190+150*p),(116+20*p,y+h+150+70*p),(104,y+h+60),(96,y+h*.62)];S=P.shape(T,'#A5323F');P.clip(S,lambda:[P.stroke(np.array([(-170,y+h+i*46-30),(0,y+h+i*46+8),(170,y+h+i*46-30)]),9.,False,(.1,.1),col='#E9D7A6') for i in range(-2,9)])
        for i in range(8): X_=-175+i*50;hh=56+14*((i+1)%2);abs(X_)>110 and P.shape([(X_-22,y+h+98,0),(X_+22,y+h+98,0),(X_+14,y+h+92-hh*.7),(X_,y+h+92-hh,0),(X_-13,y+h+92-hh*.7)],CREAM)
        tip_=(0,y+h+184+165*p)
    U=_n(.55*np.array([0,1.,0])+.45*cam.u);tp=cam.p(*(np.array([X,0,Z])-U*(tip_[1])));q=.5+.5*sin(k);bx,by=1230+20*q,1150+16*p;f=(bx-30,by-430-12*q);j=3*sin(t*2.7)
    for a,col in((11.,INK),(5.6,'#D9AE57')): Pen(c,a).stroke(cr([tp,((tp[0]+f[0])/2,(tp[1]+f[1])/2+8+j),f],False,8),a,False,col=col)
    hk=Pen(c,5.);H=cr([(tp[0]+6,tp[1]-30),(tp[0]+20,tp[1]-10),(tp[0]+4,tp[1]+14),(tp[0]-16,tp[1]+4)],False,6);hk.stroke(H,14.,False);hk.stroke(H,7.,False,col='#D8D2C4')
    c.saveLayer(None,skia.Paint(ColorFilter=NT));c.save();c.translate(bx,by);c.rotate(3.5*sin(k)+4*p);c.translate(-bx,-by);P=Pen(c,6.)
    for sg in(-1,1): P.tube([(bx+sg*150,by-262),(bx+sg*246,by-330-20*q),(bx+sg*150,by-452-14*q)],(56,54,50),FU,ends=(True,True))
    CH.fback(c,bx,by,2.2,5.8,0,cook=False,capp=False,still=.62+.16*q,arms=0);c.restore();c.restore()
    lens(c,fr,NIGHT,.72);return fr.arr()
# ------------------------------------------------------------------ the snow
def falling(c,t,n=46,seed=5,a=.8,big=1.):
    """what still comes down: large where it is near"""
    for i in range(n):
        r=(3+9*hs(i,seed)**3)*big;x=(1980*hs(i,seed+1)+26*sin(t*.05+i))-30;y=(1140*hs(i,seed+2)+t*(1.1+r*.34))%1140-30;c.drawPath(circle(x,y,r,r*.86),fillp('#D9D3E4',a*(.5+.5*hs(i,seed+3))))
def lost(c,cam,L,tint=NT):
    """things that lie in the snow: (kind, X, Z, size, angle)"""
    for k,X,Z,s,a in sorted(L,key=lambda v:-v[2]):
        blot(c,cam,X,Z-10,60*s,16*s,'#4A4460',.45)
        with stand(c,cam,X,Z,Y=10,k=.45,tint=tint):
            c.save();c.rotate(a);P=Pen(c,4.6)
            if k=='domino': P.shape([(-34*s,-140*s,0),(34*s,-140*s,0),(34*s,10,0),(-34*s,10,0)],'#E9DFC8');P.line([(-26*s,-66*s),(26*s,-66*s)],3.,(0,0));[P.fill(ellp(x*s,y*s,7*s,7*s),INK) for x,y in((0,-104),(-16,-40),(16,-18))]
            elif k=='coin': P.shape(ellp(0,-8*s,46*s,15*s),'#C9973F');P.stroke(cr(ellp(0,-9*s,33*s,9*s),True),2.6,True,col='#8E6528')
            elif k=='die': P.shape([(-40*s,-78*s,0),(40*s,-78*s,0),(40*s,4,0),(-40*s,4,0)],'#E9DFC8');[P.fill(ellp(x*s,y*s,8*s,8*s),INK) for x,y in((-18,-58),(18,-18),(0,-38))]
            c.restore()
LOST=[('domino',960,-900,1.,14),('coin',1330,-1580,1.,0),('die',1960,-1050,1.1,-8),('coin',1050,-1300,.9,0),('coin',1880,-1620,1.,0)]
def l2_above(t):
    """t: 0..32. What it sees: two of them, not large, and its own shadow with the teeth in it"""
    from light import DR_,special,sear,hoodshade
    z=1+.0026*t;cam=Cam((1330,1080,-1560),(1580,60,-1350),1180*z,-7);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True,things=());X,Z=1610.,-1320.;lost(c,cam,LOST)
    u=ez('io',(t+36)/60.);tr=2.2*sin(t*1.45)
    # its shadow lies on the snow round them
    with plane(c,floorp(cam)): c.save();c.translate(X+40,-Z);c.rotate(20);c.scale(1.7,1.6);c.translate(30,-104);S=hoodshade(0,0,1.,1.+.25*u);c.drawPath(S,fillp('#2A2748',.55));c.restore()
    blot(c,cam,X-6,Z,120,40,'#2A2748',.45);blot(c,cam,X+174,Z-18,48,18,'#2A2748',.45)
    e=dict(DR_['cower']);e['ey']=[(*v[:5],v[5]*1.06,*v[6:]) for v in e['ey']];e['aF']=[(38,-84),(92,-92+3*sin(t*1.46)),(98,-142-10*u)];e['sy']=1.-.05*u
    with stand(c,cam,X,Z,k=.80,tint=NT):
        special(c,tr*.4,0,e,1.16,5.,-1,extra=dict(legN=lambda P:sear(P,[(30,-30),(78,-42+2*sin(t*1.45)),(128,-32+3*sin(t*1.45)),(176,-6)],.95)))
    with stand(c,cam,X+176,Z-20,k=.80,tint=NT): mote(c,0,0,1.26,4.8,-1,seed=2,eye=(1.25,1.25),look=(-.55,-.95),tuft=(-.1+.05*sin(t*1.4),.2,1.2),hN=(-30,-20),hF=(32,-22))
    falling(c,t,30,5);lens(c,fr,NIGHT,.75);return fr.arr()
def l5_under(t):
    """t: 0..26. What it sees from down there. One lamp says something. Then the other one"""
    cam=Cam((1530,40,-2140),(1160,640,-700),1040,5);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True,left=-1500.);hx,hy=880+5*sin(t*.2),430+6*sin(t*.13)
    a=1. if 12<=t<16 else .10;b=1. if 17<=t<21 else .10;u=max(0,(t-21)/5.);b_=cam.p(940,210,-1150)
    with nlayer(c): hose(c,[(b_[0]-20,b_[1]+40),(b_[0]+60,b_[1]-90),(hx,hy+160)],[116,150,250])
    with stand(c,cam,900,-1150,k=.35,tint=NT): vac(c,0,0,1.6,4.6,1,nohead=True,bag=.1,pole=.0,plug=False,tail=[(-300,-420),(-460,-160),(-700,-30),(-1100,-16)])
    with nlayer(c):
        monster_under(c,hx-60*u,hy-14*u,.90,t,op=0.,lid=(a,b),la=(-.03,.03),look=((.40-.8*u,.16),(.34-.8*u,.16)),pup=.95,snarl=0.,rot=.03-.05*u)
        cx,cy=1380.,1120.;P=Pen(c,5.6);j=1.6*sin(t*.3)
        # Button from behind: a ball, a tuft, two hands that it has only just learned
        S=[(cx+4,cy-330),(cx-10+j,cy-380),(cx-4+2*j,cy-440),(cx+34+3*j,cy-486)];P.shape([(cx-34,cy-300),(cx-46+j,cy-380),(cx-30+2*j,cy-452),(cx+52+3*j,cy-506,0),(cx+34+2*j,cy-440),(cx+42+j,cy-380),(cx+44,cy-300)],FU)
        P.shape([(cx-176,cy+40),(cx-190,cy-80),(cx-214,cy-124,0),(cx-168,cy-150),(cx-140,cy-236),(cx-60,cy-300),(cx+30,cy-316),(cx+120,cy-270),(cx+168,cy-196),(cx+218,cy-190,0),(cx+190,cy-110),(cx+196,cy+40)],FU);[P.line([(cx+a_,cy+b_) for a_,b_ in L],5.,(.4,.5)) for L in([(-96,-190),(-76,-176),(-74,-150)],[(66,-220),(88,-206),(92,-178)],[(-10,-110),(12,-98),(16,-74)])]
        for sg in(-1,1): P.shape([(cx+sg*166,cy-70),(cx+sg*214,cy-86),(cx+sg*236,cy-46),(cx+sg*208,cy-14),(cx+sg*170,cy-26)],FU)
    falling(c,t,44,9);lens(c,fr,NIGHT,.75);return fr.arr()
def frontface(c,lids,lk,on=True,up=0.,br=0.,heap=True,dy=0.,smile=0.):
    """its face from the front, chin in the snow, and we lie there too"""
    from stage import lamp_
    with nlayer(c):
        c.save();c.translate(960,770-10*up+br+dy);c.scale(1.06,1.06);P=Pen(c,5.6,None,4)
        for i,(ex,ey,r) in enumerate(((-196,-372,150),(182,-360,134))): e=ey-10*up;P.shape([(ex-r*.36,e+r*.8),(ex+r*.36,e+r*.8),(ex+r*.52,e+r*1.5),(ex-r*.52,e+r*1.5)],GU);lamp_(P,ex,e,r,lids[i],lk,1.15,1. if on else 0.,(-.10,.10)[i])
        P.shape([(-600,110,0),(-590,30),(-420,-10),(0,-30),(420,-10),(590,30),(600,110,0),(600,300,0),(-600,300,0)],RU)
        for i in range(13): u=-1+i/6.;X_=u*500;hh=(46+16*(i%2))*(1-.3*u*u);P.shape([(X_-24,-6-34*(1-u*u)+40*abs(u),0),(X_+24,-6-34*(1-u*u)+40*abs(u),0),(X_+14,hh*.7-34*(1-u*u)+40*abs(u)),(X_,hh-34*(1-u*u)+40*abs(u),0),(X_-13,hh*.7-34*(1-u*u)+40*abs(u))],CREAM,4.6)
        H=P.shape([(-622,64,0),(-640,-30),(-560,-170),(-360,-262),(0,-292),(360,-262),(560,-170),(640,-30),(622,64,0),(470,26),(240,0),(0,-10),(-240,0),(-470,26)],EN);light2(c,H,END,ENL,.4,.7,(26,-18),(0,10));P.clip(H,lambda:P.fill([(-700,0),(-560,-10),(-300,-46),(0,-60),(300,-46),(560,-10),(700,0),(700,120,0),(-700,120,0)],END));P.stroke(H,None,True);P.stroke(cr([(-632,10),(-560,-10),(-300,-46),(0,-60),(300,-46),(560,-10),(632,10)],False),5.,False,(.05,.05))
        for sd in(-1,1): P.line([(sd*46,-196),(sd*78,-214),(sd*108,-196)],7.4,(.2,.2));[P.line([(sd*(210+i*62),-214+i*20),(sd*(256+i*62),-222+i*28),(sd*(296+i*62),-194+i*34)],5.2,(.4,.4)) for i in range(3)];P.shape(ell(sd*616,70,40),GUL);P.line([(sd*616-18,58),(sd*616+18,84)],6.,(0,0))
        c.restore()
    # the snow that lies before it, and on its nose
    for k,(y,col,am) in enumerate(((905,SNC,26),(985,SNL,22))): X=np.array([(x,y-am*(sin(x*.0052+k*2)+.5*sin(x*.013+k))) for x in np.linspace(-40,1960,70)]);S=topath(np.vstack([X,[(1960,1200),(-40,1200)]]));c.drawPath(S,fillp(mix(SNC,SNL,.25+.35*k)));c.save();c.clipPath(S,doAntiAlias=True);c.drawPath(topath(np.vstack([X,(X+np.array([-8,20]))[::-1]])),fillp(SNL));c.restore();Pen(c,4.4).stroke(X,4.4,False,col=NIGHT.line)
    heap and [None];P=Pen(c,4.4);yy=770-10*up+br+dy;heap and P.shape([(700,yy-272),(740,yy-318),(830,yy-344),(920,yy-326),(990,yy-346),(1060,yy-318),(1090,yy-282),(980,yy-290),(860,yy-296)],SNL)
def l13_front(t):
    """t: 0..58, the whole shot. Its chin lies in the snow, and we lie there too. Dark. One lamp opens a crack; shuts; and then both look at what lies between them"""
    z=1+.0011*t;cam=Cam((980,150,-2300),(980,250,0),1180*z,1.2);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True)
    on=t>=16;a=KF(t,[(16,1.02),(20,1.02),(27,.62,'out'),(30,.62),(31,1.02),(33,1.02),(37,.20,'out'),(200,.20)]);b=KF(t,[(16,1.02),(24,1.02),(31,.62,'out'),(32,1.02),(34,1.02),(38,.20,'out'),(200,.20)]);lk=KF(t,[(20,(.0,.35)),(36,(.0,.35)),(42,(.0,-.55),'io'),(200,(.0,-.55))]);up=KF(t,[(36,0.),(44,1.,'io'),(200,1.)]);br=3*sin(t*.12)
    with stand(c,cam,900,-560,k=.2,tint=NT): vac(c,0,0,1.9,4.6,1,nohead=True,bag=.05,pole=.0,plug=False,tail=[(-300,-420),(-460,-160),(-700,-30),(-1100,-16)])
    frontface(c,(a,b),lk,on,up,br)
    falling(c,t,40,13);lens(c,fr,NIGHT,.75);return fr.arr()
# ------------------------------------------------------------------ first light
def d2_under(t):
    """t: 0..28. The picture from yesterday morning once more, from behind them. Only it isn't frightening now"""
    from dawn import dw,SHUT;from light import wrong,EA,EB,EL
    cam=Cam((1830,70,-2400),(1250,760,-560),1000*(1+.0012*t),-4);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True,left=-1500.);hx,hy=770+5*sin(t*.2),440+8*sin(t*.11);sh=any(a<=t<b for a,b in SHUT);nod=max([0]+[math.exp(-((t-a-2)/3.)**2) for a,_ in SHUT]);b_=cam.p(1050,215,-1240)
    with nlayer(c): hose(c,[(b_[0]-16,b_[1]+30),(b_[0]+56,b_[1]-110),(hx-10,hy+150)],[126,160,280])
    with stand(c,cam,1010,-1240,k=.35,tint=NT): vac(c,0,0,1.75,4.6,1,nohead=True,bag=.55,pole=-.1,plug=False,tail=[(-380,-470),(-520,-440),(-700,-460),(-1500,-380)])
    with nlayer(c):
        monster_under(c,hx,hy+22*nod,.88,t,op=.0,lid=(1.02,1.02) if sh else (.12,.12),la=(-.10,.10),look=((.46,.14),(.40,.14)),pup=1.15,snarl=0.,rot=-.04+.05*nod)
        import chase as CH
        CH.fback(c,1440,1250,2.25,5.6,0,cook=False,capp=False,broken=True,still=.10+.05*sin(t*.2),arms=lambda sg:((sg*104,-34),0.) if sg<0 else ((sg*112,-40),0.))
        cx,cy=1085.,1130.;P=Pen(c,5.4);j=2*sin(t*.25)
        S=[(cx-22,cy-190),(cx-30+j,cy-244),(cx-20+2*j,cy-292),(cx+34+3*j,cy-330,0),(cx+22+2*j,cy-286),(cx+28+j,cy-240),(cx+28,cy-190)];P.shape(S,FU);P.shape([(cx-112,cy+40),(cx-120,cy-50),(cx-138,cy-80,0),(cx-106,cy-96),(cx-88,cy-150),(cx-36,cy-190),(cx+20,cy-200),(cx+76,cy-172),(cx+108,cy-124),(cx+140,cy-120,0),(cx+122,cy-70),(cx+126,cy+40)],FU);[P.line([(cx+a_,cy+b2) for a_,b2 in L],4.6,(.4,.5)) for L in([(-60,-120),(-48,-112),(-46,-96)],[(42,-140),(56,-130),(58,-112)])]
    falling(c,t,26,21,.6);lens(c,fr,NIGHT,.6);return dw(fr.arr())
def d4_front(t):
    """t: 0..38. It counts, chin on the floor. One lamp looks where they've got to. Then it sees that we saw"""
    from dawn import dw
    cam=Cam((980,150,-2300),(980,250,0),1180*(1+.0008*t),1.2);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True);b=KF(t,[(0,1.02),(12,1.02),(15,.40,'out'),(26,.40),(28,1.02,'in'),(60,1.02)]);lk=KF(t,[(12,(.75,-.2)),(18,(.75,-.2)),(21,(.0,.0),'io'),(30,(.0,.0))]);br=8*max([0]+[math.exp(-((t-q)/2.2)**2) for q in(3,33)])
    with stand(c,cam,900,-560,k=.2,tint=NT): vac(c,0,0,1.9,4.6,1,nohead=True,bag=.55,pole=.0,plug=False,tail=[(-300,-420),(-460,-160),(-700,-30),(-1100,-16)])
    frontface(c,(1.02,b),lk,True,1.,br,False);falling(c,t,22,33,.6);lens(c,fr,NIGHT,.6);return dw(fr.arr())
SHOTS=[('c14_away',30),('c7_sofa',24),('c4_under',30),('c10_near',20),('f3_low',26),('f5_back',28),('l2_above',32),('l5_under',26),('l13_front',58),('d2_under',28),('d4_front',38)]
