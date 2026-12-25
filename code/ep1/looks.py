"""New places for the camera inside shots that exist: the same frames, the same beats, seen from somewhere else. One function a setup, named after its shot. By B."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from stage import *
from stage import _n,_LT_
from vrumm2 import vac,VB,HEADS;import heads
from mote import mote
def ez_(t,a,b): return ez('io',(t-a)/float(b-a))
def snap(t,L,over=.16,ant=.0):
    """from pose to pose as the shows do it: stands still until the frame, is there two frames later, a little too far, back, still. L=[(frame,value),...]"""
    v=L[0][1]
    for i in range(1,len(L)):
        a,b=L[i-1][1],L[i][1];d=t-L[i][0]
        if d<-2: break
        k=-ant if d in(-2,-1) else 0. if d<0 else (.45,1.+over,1.+over*.6,1.-over*.25)[int(d)] if d<4 else 1.
        v=tuple(p+(q-p)*k for p,q in zip(a,b)) if isinstance(b,tuple) else a+(b-a)*k
    return v
def pulse(t,T,n=8):
    """tugs: every n frames one jerk that holds, and gives way at the end. 0..1"""
    q=(t-T)%n;return (.55,1.12,1.,1.,1.,1.,.7,.25)[int(q*8/n)] if t>=T else 0.
def mix2(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
# ------------------------------------------------------------------ the chase, by day
def c4_under(t):
    """t: 0..30. From the floor behind him. It has recognised him. A smile helps sometimes; the ears try it too. Then the jaw comes down"""
    import chase as CH
    cam=Cam((1830,60,-2400),(1240,790,-560),1020,-6);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,rug=False,left=-1500.);op=snap(t,[(0,0.),(24,.95)],.12);dn=snap(t,[(0,0.),(21,-.45),(24,1.)],.10);v=snap(t,[(0,0.),(13,1.)],.22)
    BX,BZ=1010.,-1240.;b_=cam.p(BX+40,215,BZ);blot(c,cam,BX-20,BZ,330,120)
    sh=(4*sin(t*2.6)*(t>=25),5*cos(t*2.2)*(t>=25));hx,hy=735+50*max(0,dn)+sh[0],470-14*v+50*dn+sh[1];k=.86+.12*max(0,dn)
    hose(c,[(b_[0]-16,b_[1]+30),(b_[0]+56,b_[1]-110),(hx-10,hy+150)],[126,160,280])
    with stand(c,cam,BX,BZ,k=.35): vac(c,0,0,1.75,4.6,1,nohead=True,bag=1.15,pole=-.2,plug=False,tail=[(-380,-470),(-520,-440),(-700,-460),(-1500,-380)])
    monster_under(c,hx,hy,k,t,op=op,lid=(.02+.32*v,.02+.32*v),la=(.30*v-.05,-.30*v+.05),look=((.50,.12),(.42,.12)),pup=.42+.40*v,snarl=v,rot=-.05+.04*dn,w=5.6)
    sm=.26*(6<=t<8 or 10<=t<12);j=2.4*(1 if t%4<2 else -1)*(t>15)
    CH.fback(c,1395+j,1236,2.35,5.6,0,cook=True,still=-.12+sm*1.4+snap(t,[(0,0.),(24,-.36)],.3))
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
    cam=Cam((2660,62,-2130),(3330,250,-1050),1160,3);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM)
    u=snap(t,[(0,0.),(1,.5),(8,1.)],.12);X,Z=3352-40*u,-1330.;blot(c,cam,X,Z,190,70)
    with stand(c,cam,X,Z,k=.4): fluff(c,0,0,1.62,5.,-1,seed=(t//6)%3,**dict(btn=0,mouth='flat',look=(.55,.95) if t<13 else (.55,-.6),eye=(1.1,1.1),pup=.75 if t<13 else .5,sy=.70,sx=1.10,lean=.06,bend=.10,earN=(-1.15,-.2,1.),earF=snap(t,[(0,(.95,-.2,1.)),(13,(.45,.2,1.06))],.3),hN=(-104,-34,'rest',.2),hF=(60,-70,'fist',.1),eN=.5,eF=.35,fN=(-46,0,0.),fF=(40,-3,0.),turn=.8,nod=-.1 if t<13 else .25))
    v=snap(t,[(0,0.),(2,.55),(9,1.)],.14);d=snap(t,[(0,0.),(5,.45),(12,1.)],.08);A=cam.p(X-150,96,Z)
    bigbutton(c,700,868,250,.27,.5)
    nearpaw(c,A,(A[0]-10-104*v,A[1]-46+92*v),.80+.25*v,.65+.35*v,w=6.2,bend=(6,30-60*(1-v)),dr=2.55-.15*v)
    c.save();c.translate(-330-20*d,-330+330*d);c.scale(3.5,3.5);HEADS['34'](Pen(c,6.6/3.5,None,1),{**VB,'lid':(.1,.1),'lida':(0,0),'look':(.7,.85),'jaw':.10+.04*d,'snarl':0.,'roll':t*.004},0,0,.10+.12*d);c.restore()
    lens(c,fr,WARM,.6);return fr.arr()
def headbehind(c,x,y,s,w,look=0.,tilt=0.):
    """the monster's head from behind: a dome, and two lamps that look at something else"""
    c.save();c.translate(x,y);c.rotate(math.degrees(tilt));c.scale(s,s);P=Pen(c,w/s,None,5)
    P.shape([(-236,30),(-228,84),(-120,116),(120,116),(228,84),(236,30)],RU)
    for ex,r in((-104,80),(100,74)): X=ex+26*look;P.shape([(X-22,-300,0),(X+22,-300,0),(X+34,-190),(X-34,-190)],GU);P.shape(ell(X+30*look,-330,r*1.1,r*1.14,22),LA);P.shape(ell(X,-330,r*1.12,r*1.12,22),GUL);P.shape(ell(X-10*look,-328,r*.62,r*.62,18),GU,w/s*.8);P.line([(X-r*.8,-372),(X-r*.3,-404),(X+r*.2,-410)],w/s,(.3,.4),'#A9A5B6')
    H=P.shape([(-250,40,0),(-262,-60),(-220,-160),(-120,-214),(0,-226),(120,-214),(220,-160),(262,-60),(250,40,0),(120,58),(0,62),(-120,58)],EN);light2(c,H,END,ENL,.45,.6,(22,-18),(0,9));P.clip(H,lambda:P.fill([(-300,10),(-120,26),(0,30),(120,26),(300,10),(300,90,0),(-300,90,0)],END));P.stroke(H,None,True);P.stroke(cr([(-256,6),(-120,26),(0,30),(120,26),(256,6)],False),w/s*.85,False,(.05,.05))
    [P.line(L,w/s,(.4,.4)) for L in([(-60,-150),(0,-164),(60,-150)],[(-90,-116),(0,-132),(90,-116)])];c.restore()
def undersofa(c,cam,XS,ZF,YC,part_,at_,t):
    # the sofa from below: ceiling, darkness, and the fringe with the sun behind it
    DK='#1B0E13'
    with plane(c,floorp(cam)): c.drawRect(skia.Rect(XS,0,9000,-ZF),fillp(DK,.80));c.drawPath(topath(np.array([(XS,60),(XS+130,90),(XS+150,-ZF),(XS,-ZF)])),fillp('#8A5638',.35))
    with plane(c,wallp(cam)): c.drawRect(skia.Rect(XS,-900,9000,0),fillp(DK))
    with plane(c,cam.m((0,YC,0),(1,0,0),(0,0,-1))): c.drawRect(skia.Rect(XS,-60,9000,-ZF),fillp(DK))
    def frg(M,L0,L1,part,at,seed):
        with plane(c,M):
            P=Pen(c,3.6);n=int((L1-L0)/42)
            for i in range(n):
                q=L0+i*42.;g=(q+20-at)/120.;f=part*(1 if g>0 else -1)*1.38*math.exp(-.5*abs(g)**3)+.05*sin(i*1.7);ex,ey=q+20+sin(f)*142,cos(f)*142;nx,ny=cos(f),-sin(f);P.shape([(q,0,0),(q+38,0,0),(q+20+(ex-q-20)*.6+nx*14,ey*.6+ny*14),(ex,ey,0),(q+20+(ex-q-20)*.6-nx*14,ey*.6-ny*14)],('#6B4225','#5C3720')[(i+seed)%2],3.4)
    frg(cam.m((XS,YC,0),(0,0,-1),(0,-1,0)),0,-ZF,0.,999,0);frg(cam.m((XS,YC,ZF),(1,0,0),(0,-1,0)),0,1000,part_,at_,1)
def buttonback(P,cx,cy,k=1.,j=0.,hands=True):
    """Button from behind: a ball and a tuft"""
    q=lambda L:[(cx+a[0]*k,cy+a[1]*k,*a[2:]) for a in L]
    P.shape(q([(-34,-300),(-46+j,-380),(-30+2*j,-452),(52+3*j,-506,0),(34+2*j,-440),(42+j,-380),(44,-300)]),FU);P.shape(q([(-176,40),(-190,-80),(-214,-124,0),(-168,-150),(-140,-236),(-60,-300),(30,-316),(120,-270),(168,-196),(218,-190,0),(190,-110),(196,40)]),FU);[P.line(q(L),P.w*.9,(.4,.5)) for L in([(-96,-190),(-76,-176),(-74,-150)],[(66,-220),(88,-206),(92,-178)],[(-10,-110),(12,-98),(16,-74)])]
    if hands: [P.shape(q([(sg*166,-70),(sg*214,-86),(sg*236,-46),(sg*208,-14),(sg*170,-26)]),FU) for sg in(-1,1)]
def c7_sofa(t):
    """t: 0..24. From the dark under the sofa: out there in the sun something golden rolls away, and somebody large looks after it"""
    import chase as CH
    XS,ZF,YC=3190.,-520.,232.;cam=Cam((4240,84,-96),(2700,190,-1080),1500,2);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,left=-1500.,z0=-20000.,rug=False,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.)))
    MX,MZ=2330.,-1330.;blot(c,cam,MX,MZ,330,110);v=snap(t,[(0,0.),(11,1.)],.2)
    with stand(c,cam,MX,MZ,k=.2): vac(c,0,0,.96,4.4,-1,hd='34',hx=150+40*v,hy=-66-10*v,hr=.10-.04*v,jaw=.10,lid=(.05,.05),lida=(-.1,-.1),look=(.55+.35*v,.75-.3*v),pup=.8,bag=.7,pole=-.1,plug=False,tail=[(-300,-420),(-520,-300),(-900,-120)],snarl=0.)
    # the button: a wheel of gold, going
    u=t/24.;bx,bz=2330-330*u,-1900-950*u;blot(c,cam,bx-20,bz,40,13)
    with stand(c,cam,bx,bz,k=.2): P=Pen(c,4.);r=36.;P.shape(ell(5,-r,r*.80,r),'#8E6528');P.shape(ell(-3,-r,r*.74,r),'#D3A94C');P.stroke(cr(ell(-3,-r,r*.5,r*.7),True),2.6,True,col='#8E6528');a=t*.75;[P.fill(ell(-3+q*r*.25*cos(a)*.74,-r+q*r*.25*sin(a),4.6,6),INK) for q in(-1,1)]
    undersofa(c,cam,XS,ZF,YC,snap(t,[(0,.55),(1,1.)],.2),430.,t)
    LTD=_LT_('#8C7A8A','#000000');fx,fz=3440.,-300.;pk=snap(t,[(0,0.),(1,1.)],.25)
    with stand(c,cam,fx+60,fz+110,k=.3,tint=LTD): CH.crumbck(c,30,-92,86,-.3)
    with stand(c,cam,fx-20*pk,fz,k=.3,tint=LTD): c.save();c.scale(1.,.80);CH.fback(c,0,0,1.06,5.,0,cook=False,capp=True,still=.35-.30*pk+snap(t,[(0,0.),(12,.24)],.4),arms=lambda sg:((-186,-236),.9) if sg<0 else ((96,-30),0.));c.restore()
    lens(c,fr,WARM,.7);return fr.arr()
def monster_away(c,cam,X,Z,t,s=1.2,tint=None,wag=None,hd=None,bulge=False,Y=0.):
    """it goes home, seen from behind: the bag last, and in the bag something round with two holes"""
    a=abs(sin(t*.35)) if wag is None else abs(wag);sw=.035*sin(t*.35) if wag is None else .30*wag
    blot(c,cam,X,Z,250*s,110*s)
    with stand(c,cam,X,Z,Y=Y,k=.25,s=s,tint=tint):
        headbehind(c,-46+10*sin(t*.35),-392-6*a,.80,5.,-.2+.2*sin(t*.12),.04*sin(t*.35)) if hd is None else headbehind(c,*hd);P=Pen(c,4.4)
        P.tube([(-30,-400),(-22,-320),(0,-240)],(84,88,92),RU);[P.stroke(cr([(-66+i*5,-376+i*34),(-26+i*4,-366+i*34),(16+i*5,-376+i*34)],False),4.,False,(.1,.1),RUL) for i in range(4)]
        X_=P.shape([(-150,-34),(-160,-130),(-120,-204),(0,-226),(120,-204),(160,-130),(150,-34)],GU);light2(c,X_,GUD,GUL,.45,.6,(14,-16),(-2,6));P.stroke(X_,None,True)
        for sg in(-1,1): P.shape(ell(sg*150,-44,27,48),RU);P.shape(ell(sg*156,-44,13,26),'#EBDDBE',3.4)
        c.rotate(math.degrees(sw));P.stroke(np.array([(36,-150),(66,-640)]),27,False);P.stroke(np.array([(36,-150),(66,-640)]),17,False,col=GUL);P.tube([(66,-640),(70,-700),(34,-744)],(26,30,26),RU)
        B=P.shape([(40,-560,0),(66,-560,0),(104,-470),(146,-330),(150,-200),(96,-104),(20,-92),(-58,-116),(-96,-210),(-78,-340),(-14,-470)],'#8F3B3F');light2(c,B,'#6C2A31','#B8615A',.55,.55,(18,-12),(-7,6));P.stroke(B,None,True);[P.line(L,3.6,(.1,.2),'#6C2A31') for L in([(44,-540),(0,-380),(-24,-150)],[(62,-540),(98,-380),(96,-150)])]
        bx,by=(28+3*sin(t*.35),-232+4*a) if wag is None else (28.,-232.+10*a)
        if wag is not None and not bulge: [P.line(L,3.6,(.2,.4),'#6C2A31') for L in([(10,-300),(24,-220),(14,-140)],[(66,-330),(74,-240),(58,-150)])];return
        P.shape(ell(bx,by,50,48,18),'#B25A55',4.);P.stroke(cr(ell(bx,by,34,32,18),True),3.4,True,col='#6C2A31');[P.fill(ell(bx+q*11,by+q*5,6,6.4,8),'#6C2A31') for q in(-1,1)];[P.line(L,3.4,(.2,.6),'#6C2A31') for L in([(bx-54,by+12),(bx-84,by+50)],[(bx+54,by+16),(bx+82,by+54)],[(bx,by-52),(bx+6,by-92)])]
def c14_away(t):
    """t: 0..30. He still holds the cookie out. It isn't wanted; and what goes there is his"""
    import chase as CH
    cam=Cam((3830,215,-1800),(2300,330,-1130),1340,-3);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,left=-1500.,z0=-9000.,rug=False,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.)));LU=(2,11,20)                                    # it goes home the way one goes home: a lurch, a stop. In the middle the board that talks
    G_=snap(t,[(0,0.),(2,.30),(11,.62),(20,.92)],.05);X=2700-1010*G_;mv=max([0]+[(.6,1.,.7,.3)[t-a] for a in LU if 0<=t-a<4]);bk=max([0]+[(.5,1.,.5)[t-a-3] for a in LU if 0<=t-a-3<3]);hop=(0,26,34,10,0)[t-12] if 12<=t<17 else 0
    with plane(c,floorp(cam)): Pen(c,15.).stroke(cr([(X+60,1130),(X+380,1190),(X+700,1120+0),(X+1100,1210),(X+1700,1180),(X+2600,1300)],False,8),15.,False,col='#2A2630')
    monster_away(c,cam,X,-1130.,t,wag=.55*mv-.35*bk,hd=(-46-34*mv+20*bk,-392+20*mv-14*bk+(18 if hop else 0),.80,5.,(-.2,.35,-.35)[sum(t>=a for a in LU)-1] if t>=2 else -.2,-.10*mv+.05*bk),bulge=True,Y=hop);u=snap(t,[(0,0.),(12,.5),(20,1.)],.2);ef=snap(t,[(0,0.),(14,.5),(22,1.)],.3);bx,by=1330.,1190.;k=2.15
    CH.crumbck(c,bx-372,by-500+200*u,196,-.1);CH.fback(c,bx,by+20*u,k,5.8,0,cook=False,still=.28+.42*ef,arms=lambda sg:((-126,-150+93*u),.5,'fist') if sg<0 else ((104,-40+10*u),0.))
    lens(c,fr,WARM,.62);return fr.arr()
def mf_(c,t=0,op=.5,lid=.2,look=(0,.2),sw=0.,pup=1.,y=-250,bag=1.,snarl=1.,sl=52.):
    """the whole of it from the front, at 0,0"""
    from shots3 import front
    P=Pen(c,4.6);B=P.shape([(-20,-640,0),(20,-650,0),(110,-560),(150*bag,-420),(150*bag,-260),(60,-190),(-70,-200),(-140*bag,-300),(-130*bag,-450)],'#8F3B3F');light2(c,B,'#6C2A31','#B8615A',.5,.5,(16,-14),(-7,6));P.stroke(B,None,True)
    X_=P.shape([(-140,-30),(-150,-130),(-110,-200),(0,-222),(110,-200),(150,-130),(140,-30)],GU);light2(c,X_,GUD,GUL,.45,.6,(14,-16),(-2,6));P.stroke(X_,None,True)
    for sg in(-1,1): P.shape(ell(sg*144,-44,28,48),RU);P.shape(ell(sg*150,-44,14,26),'#EBDDBE',3.4)
    P.tube([(0,-120),(6,-180),(0,y)],(120,130,150),RU);c.rotate(3.*sw);front(c,0,y,.98,op=op,sw=t*.1,lid=lid,look=look,pup=pup,snarl=snarl,roll=t*.05,sl=sl)
def monster_front(c,cam,X,Z,t,s=1.,op=.5,lid=.2,look=(0,.2),hop=0.,tint=None,sw=0.,pup=1.,y=-250,bag=1.,snarl=1.,sl=52.):
    """it comes at us: the face, and behind it motor, neck and bag"""
    from shots3 import front
    blot(c,cam,X,Z,300*s,120*s)
    with stand(c,cam,X,Z,Y=hop,k=.25,s=s,tint=tint):
        mf_(c,t,op,lid,look,sw,pup,y,bag,snarl,sl)
def c1_door(t):
    """t: 0..26. We stand in front of him. He holds quite still. Behind him a door that never shuts, and what comes out of it"""
    import chase as CH
    cam=Cam((2010,205,-1870),(-150,355,-800),1350,-3);fr=Frame(WARM.deep);c=fr.c;u=ez('in',t/26.);room(c,cam,WARM,left=-1500.,z0=-9000.,rug=False,things=(('lamp',160,-260,1.1),('closet',-1150,-240,1.25)))
    X=-820+1500*u;Z=-420-1010*min(1.,u*1.5);g=(t+8)/8.*pi
    if t>=6: [(lambda q:puff(c,q[0],q[1],60*cam.k(X,0,Z),((t+i*3)%9)/9.,i+t//9))(cam.p(X-190+190*i,50,Z+40)) for i in range(3)]
    if t>=2: monster_front(c,cam,X,Z,t,1.16,op=.12+.62*abs(sin(g+.6)),lid=.26,look=(.10,.15),hop=36*abs(sin(g)),sw=sin(g))
    k=1.;sx_=1.8*(1 if t%4<2 else -1)*(t>8);b=dict(turn=.12,sx=.94,mouth='grit',m=.8,look=(.0,.0) if t<6 else (.85,.0) if t<19 else (.0,.05),eye=(1.12,1.12),pup=.8 if t<6 else .55 if t<19 else .40,earN=snap(t,[(0,(-.62,.25,1.10)),(6,(-1.0,-.5,1.05)),(19,(-1.2,-.7,1.0))],.3),earF=snap(t,[(0,(.66,-.2,1.10)),(7,(.95,.6,1.05)),(20,(1.15,.8,1.0))],.3),fN=(-40,-34*(1-ez('io',(t-14)/8.)),-.2),fF=(40,0,0.),sy=1.03,btn=19.,**CH.ON(7.))
    c.save();c.translate(1440+sx_,1210);c.scale(2.28,2.28);CH.crumbck(c,7,-300,82);fluff(c,0,0,1.,5.6/2.28,1,seed=(t//4)%3,**b);c.restore()
    for i in range(3):
        v=((t+i*7)%20)/20.;drop(c,1440+[-250,240,205][i]*1.05,640+[40,-20,150][i]+260*v*v,1.7*(1-.4*v))
    lens(c,fr,WARM,.62);return fr.arr()
def c1_gulp(t):
    """t: 0..10. It comes. It doesn't stop in front of the lens"""
    from shots3 import front
    u=(0,.05,.11,.19,.30,.45,.66,.95,1.35,1.9)[min(9,t)];fr=Frame(WARM.deep);c=fr.c;cam=Cam((2300,210,-1650),(900,330,-1150),1250-40*t,(-1)**t*1.4);room(c,cam,WARM,left=-1500.,z0=-9000.,rug=False,things=(('lamp',160,-260,1.1),('closet',-1150,-240,1.25),('pot',2420,-340,1.)));k=.62*math.exp(1.62*u);sh=(7*sin(t*2.7),7*cos(t*2.2))
    if u<1.2:
        q=.62*math.exp(1.2*u);P=Pen(c,5.);X,Y=960,900+60*u;P.shape([(X-150*q,Y),(X-160*q,Y-120*q),(X,Y-230*q),(X+160*q,Y-120*q),(X+150*q,Y)],GU);[P.shape(ell(X+sg*150*q,Y-20*q,28*q,52*q),RU) for sg in(-1,1)]
        B=P.shape([(X+20*q,Y-720*q,0),(X+110*q,Y-600*q),(X+160*q,Y-430*q),(X-150*q,Y-430*q),(X-90*q,Y-620*q)],'#8F3B3F')
    front(c,960+sh[0],520-30*u+sh[1]-(.30*k*250 if u<1 else .55*k*250),k*1.30,op=.55+.75*min(1.,u*1.6),sw=t*.25,lid=.20,look=(0,.25),pup=.7,snarl=1.,roll=t*.06)
    for i in range(16): a=2*pi*hs(i,91);r0=420+500*hs(i,92)+t*46;dash(c,960+cos(a)*r0*1.3,540+sin(a)*r0,960+cos(a)*(r0+190)*1.3,540+sin(a)*(r0+190),7,'#FFF1D2',.6)
    lens(c,fr,WARM,.5+.4*min(1,u));return fr.arr()
def c1_down(t):
    """t: 0..18. From inside the crack between two boards. Something has creaked, and two of them bend down and look at us. Then at each other"""
    fr=Frame(WARM.deep);c=fr.c;cam=Cam((1500,30,-1900),(1450,1500,-900),900,8);room(c,cam,WARM,rug=False,things=(('pot',2420,-340,1.),('lamp',160,-260,1.1)))
    v=snap(t,[(0,0.),(1,1.)],.10);sd=t>=9;j=2*(1 if t%4<2 else -1)*(t>=9)
    monster_under(c,560,1010-560*v,1.02,t,op=0.,lid=(.16,.16),la=(-.04,.04),look=((.0,.18),(.0,.18)) if not sd else ((.88,.05),(.88,.05)),pup=.95 if not sd else .6,snarl=0.,rot=.10,w=5.8,neck_=([(120,1300),(150,1000),(330,820),(540,1090-560*v)],[150,170,230,300]))
    c.save();c.translate(1410+j,1660-560*v);c.rotate(-9);c.scale(2.9,2.9);CH_().crumbck(c,6,-318,96);b=dict(turn=-.10,sx=1.0,sy=1.,btn=19.,mouth='flat' if not sd else 'grit' if t<13 else 'smile',m=.8,look=(.0,.62) if not sd else (-.92,-.05),eye=(1.1,1.1),pup=.85 if not sd else .5,earN=snap(t,[(0,(-1.0,-.4,1.05)),(9,(-.55,.2,1.12)),(13,(-.9,.2,1.05))],.3),earF=snap(t,[(0,(.95,-.4,1.05)),(9,(.55,.2,1.12)),(13,(.9,.2,1.05))],.3),fN=(-40,0,0.),fF=(40,0,0.),nod=.0,**CH_().ON(7.));fluff(c,0,0,1.,5.8/2.9,1,seed=(t//6)%3,**b);c.restore()
    # the two boards: we lie in the gap
    P=Pen(c,6.)
    for L,col in(([(-40,-60,0),(1960,-60,0),(1960,70),(1300,96),(620,84),(-40,120)],'#4A2B22'),([(-40,1140,0),(1960,1140,0),(1960,960),(1420,985),(700,968),(-40,1000)],'#4A2B22')): X=P.shape(L,col);light2(c,X,'#241318','#8A5638',.6,.7,(0,24 if col and L[0][1]<0 else -24),(0,-9 if L[0][1]<0 else 9));P.stroke(X,None,True)
    for i in range(7): x=160+i*290;c.drawPath(ribbon([(x,36+10*(i%2)),(x+70,44),(x+150,38)],[1,5,1],3),fillp('#241318',.6));c.drawPath(ribbon([(x-60,1030),(x+30,1022),(x+120,1030)],[1,5,1],3),fillp('#241318',.6))
    lens(c,fr,WARM,.75);return fr.arr()
def CH_(): import chase;return chase
def c8_eyes(t):
    """t: 0..40. Two faces, one thought. Whatever rolls out there: four eyes go with it"""
    cam=Cam((2890,88,-2260),(2925,236,-700),1680,0);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,rug=False)
    # left; then with it, in jerks, to the right, and down
    lk=(-.92,.10) if t<16 else (-.45,.22) if t<20 else (.02,.30) if t<24 else (.50,.42) if t<30 else (.62,.72);bl=1. if t in(8,9) else 0.;bl2=1. if t in(11,12) else 0.
    monster_front(c,cam,2590,-1010.,0,1.04,op=-.21,lid=1.02 if bl else .04,look=(lk[0]*1.05,lk[1]),hop=0.,sw=snap(t,[(0,-1.2),(20,0.),(24,1.2)],.3),pup=.85,y=-190,bag=.95,snarl=0.,sl=0.)
    X,Z=3262.,-560.;blot(c,cam,X,Z,150,50)
    with stand(c,cam,X,Z,k=.2):
        fluff(c,0,0,1.06,4.6,-1,seed=0,btn=0,mouth='flat',turn=snap(t,[(0,.4),(20,.05),(24,-.35)],.3),look=(-lk[0],lk[1]),eye=(.05,.05) if bl2 else (1.12,1.12),pup=.75,sy=.80,sx=1.06,earN=(-1.5,-.3,.95),earF=(1.5,.3,.95),hN=(-92,-34,'rest',.1),hF=(112,-36,'rest',.0),cap=(0,2,0.))
    with plane(c,cam.m((3190,262,-566),(1,0,0),(0,-1,0))):       # the fringe hangs over his forehead
        P=Pen(c,3.6);P.shape([(-30,-26,0),(1500,-26,0),(1500,8,0),(-30,8,0)],'#6F2D30')
        for i in range(34): q=-6+i*42.;g=(q+20-76)/64.;f=(1 if g>0 else -1)*1.15*math.exp(-.5*abs(g)**3);ex,ey=q+20+sin(f)*128,cos(f)*128;nx,ny=cos(f),-sin(f);P.shape([(q,4,0),(q+38,4,0),(q+20+(ex-q-20)*.6+nx*13,ey*.6+ny*13),(ex,ey,0),(q+20+(ex-q-20)*.6-nx*13,ey*.6-ny*13)],('#C9893F','#B77835')[i%2])
    lens(c,fr,WARM,.6);return fr.arr()
def c10_up(t):
    """t: 0..20. What the button sees. It goes up"""
    u=ez('in',(t-7)/13.);cam=Cam((2930,20,-1700),(2700,1500,-900),900,-12+6*u);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,rug=False);o=snap(t,[(0,0.),(1,1.)],.12);sh=(4*sin(t*2.6),4*cos(t*2.1))
    monster_under(c,900-30*u+sh[0],440+170*u+sh[1],1.12+2.3*u,t,op=1.05*o+.25*u,lid=(.18,.18),la=(.10,-.10),look=((.15,.35),(.10,.35)),pup=.8,snarl=1.,rot=.08*(1-u),w=5.8,neck_=([(160,1300),(120,980),(260,700),(700,520)],[170,200,260,330]) if u<.35 else None)
    if u<.9: v=snap(t,[(0,.6),(4,1.),(12,.8)],.2);nearpaw(c,(2040,1010),(1560-150*v,930-60*v),1.7,.9+.2*v,w=6.4,bend=(0,60),dr=3.5)
    if t>=3:
        for i in range(20):
            q=((t*.11+hs(i,51))%1);a=2*pi*hs(i,52);r=1200*(1-q)**1.4+30;x,y=900+cos(a)*r,560+170*u+sin(a)*r*.8;dash(c,x+cos(a)*(60+90*(1-q)),y+sin(a)*(50+70*(1-q)),x,y,3+5*(1-q),'#FFF1D2',.75)
        for i in range(9): q=((t*.09+hs(i,61))%1);a=2*pi*hs(i,62);r=1000*(1-q)**1.4+30;x,y=900+cos(a)*r,560+170*u+sin(a)*r*.8;Pen(c,3.6).shape([(x+cos(b_+i)*(9+18*(1-q))*(1+.3*sin(b_*3)),y+sin(b_+i)*(8+15*(1-q))) for b_ in np.linspace(0,2*pi,9)[:-1]],FU)
    lens(c,fr,WARM,.6+.3*u);return fr.arr()
def c13_front(t):
    """t: 0..24. He explains it. He explains it well. It is not somebody who listens"""
    cam=Cam((3480,170,-1960),(2560,300,-950),1240,3);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,rug=False,left=-1500.,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.)));bl=t in(18,19)                       # it looks round at its own bag: that? in there?
    monster_front(c,cam,2560,-1090.,0,1.36,op=-.20,lid=1.02 if bl else .20 if 10<=t<19 else .44,look=(-.88,-.30) if 10<=t<19 else (.42,.30),hop=0.,sw=snap(t,[(0,0.),(10,-1.3),(19,.9)],.3),pup=.9,y=-215,bag=1.0,snarl=0.,sl=0.)
    pt=t//6%2;bx,by=1390.,1210.;ar=snap(t,[(0,(-150,-150)),(1,(-190,-230)),(7,(-120,-150)),(9,(-200,-236)),(15,(-130,-140)),(17,(-150,-250))],.25)
    CH_().crumbck(c,bx+330,by-330,190,.2);CH_().fback(c,bx,by,2.2,5.8,0,cook=False,still=snap(t,[(0,-.1),(9,.12),(17,-.2)],.4),arms=lambda sg:((ar[0],ar[1]),.6,'point' if t<15 else 'open') if sg<0 else ((112,-60),0.))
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
    pl=pulse(t,1);p=snap(t,[(0,0.),(9,.5),(17,1.)],.2);cam=Cam((930,70,-2010),(1610,300,-1240),1200,-4);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam);X,Z=1560+26*p,-1290.;blot(c,cam,X+20,Z,170,70,'#0C0B14',.5);q=pl
    b=dict(btn=0,hide='ck',turn=.10,sx=.80,sy=.96-.05*q,lean=.14*(1 if (t-1)//8%2 else -1)*pl,bend=-.10-.12*q,mouth='grit',m=.8,look=(-.05,.7),eye=(.05,.05) if q>.62 else (1.1,1.1),lid=(0,0),browa=(.4,-.4),brow=(-.05,-.05),earN=(-.55-.25*q,.9,1.02),earF=(.50+.25*q,.8,1.02),hN=(-14,-34-8*q,'fist',.2),hF=(30,-48-8*q,'fist',-.2),eN=1.1,eF=-1.1,over='F',fN=(-78,-22,.75),fF=(82,-20,-.75),thread=t*.09)
    with stand(c,cam,X,Z,k=.4,tint=NT): fluff(c,0,-6*q,1.62,5.2,-1,seed=(t//2)%3,**b)
    A=cam.p(X-12,84+12*q,Z-60);j=4*sin(t*2.7);w=lambda a,b_,n: [Pen(c,a).stroke(cr([(A[0],A[1]),((A[0]*.45+700*.55),(A[1]*.45+900*.55)+j),(560,1130)],False,8),a,False,col=b_) for _ in range(n)]
    w(13.,INK,1);w(7.,'#D9AE57',1)
    with nlayer(c): teethrow(c,1110,.92,7,-80,330)
    lens(c,fr,NIGHT,.7);return fr.arr()
def f5_back(t):
    """t: 0..28. The same line from the other end: how small he is, and what comes with it"""
    from shots3 import front;import chase as CH
    p=snap(t,[(0,.2),(2,.42),(9,.36),(12,.70),(20,1.)],.14);cam=Cam((1720,430,-1700),(860,225,-1300),1250,3);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,left=-1500.);br=.5+.5*sin(t*.12);op=.40+.05*br;s_=.92;X,Z=830.,-1330.
    blot(c,cam,X-60,Z,430,190,'#0C0B14',.55)
    with stand(c,cam,X-420,Z+170,k=.3,tint=NT): vac(c,0,0,1.35,4.6,1,nohead=True,bag=.7+.4*br,pole=.1,plug=False,tail=[(-420,-420),(-560,-160),(-900,-30),(-1300,-16)])
    h=70+250*op;y=-(h+142)*s_
    with stand(c,cam,X,Z,k=.45,tint=NT):
        front(c,0,y,s_,op=op,sw=0.,lid=1.02,look=(0,0),pup=1.,snarl=0.,roll=t*.004);P=Pen(c,5.4);T=[(-96,y+h*.62),(-104,y+h+60),(-116-20*p,y+h+150+70*p),(-70,y+h+190+150*p),(0,y+h+204+170*p),(70,y+h+190+150*p),(116+20*p,y+h+150+70*p),(104,y+h+60),(96,y+h*.62)];S=P.shape(T,'#A5323F');P.clip(S,lambda:[P.stroke(np.array([(-170,y+h+i*46-30),(0,y+h+i*46+8),(170,y+h+i*46-30)]),9.,False,(.1,.1),col='#E9D7A6') for i in range(-2,9)])
        for i in range(8): X_=-175+i*50;hh=56+14*((i+1)%2);abs(X_)>110 and P.shape([(X_-22,y+h+98,0),(X_+22,y+h+98,0),(X_+14,y+h+92-hh*.7),(X_,y+h+92-hh,0),(X_-13,y+h+92-hh*.7)],CREAM)
        tip_=(0,y+h+184+165*p)
    U=_n(.55*np.array([0,1.,0])+.45*cam.u);tp=cam.p(*(np.array([X,0,Z])-U*(tip_[1])));q=pulse(t,2);bx,by=1230+20*q,1150+16*p;f=(bx-30,by-430-12*q);j=3*sin(t*2.7)
    for a,col in((11.,INK),(5.6,'#D9AE57')): Pen(c,a).stroke(cr([tp,((tp[0]+f[0])/2,(tp[1]+f[1])/2+8+j),f],False,8),a,False,col=col)
    hk=Pen(c,5.);H=cr([(tp[0]+6,tp[1]-30),(tp[0]+20,tp[1]-10),(tp[0]+4,tp[1]+14),(tp[0]-16,tp[1]+4)],False,6);hk.stroke(H,14.,False);hk.stroke(H,7.,False,col='#D8D2C4')
    c.saveLayer(None,skia.Paint(ColorFilter=NT));c.save();c.translate(bx,by);c.rotate(4.*(1 if (t-2)//8%2 else -1)*q+4*p);c.translate(-bx,-by);P=Pen(c,6.)
    for sg in(-1,1): P.tube([(bx+sg*150,by-262),(bx+sg*246,by-330-20*q),(bx+sg*150,by-452-14*q)],(56,54,50),FU,ends=(True,True))
    CH.fback(c,bx,by,2.2,5.8,0,cook=False,capp=False,still=.62+.16*q,arms=0);c.restore();c.restore()
    lens(c,fr,NIGHT,.72);return fr.arr()
def f1_snout(t):
    """t: 6..32. Beside the sleeper's head. It fills half the room. Far off in the moonlight somebody very small, with a hook. A step. Smack, says the mouth. Nobody has taken a step"""
    from fishing import hook
    cam=Cam((640,95,-2360),(1760,235,-1150),1190,2);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam);Z=-1360.
    ph='low' if t<9 else 'up' if t<12 else 'plant' if t<15 else 'up2' if t<17 else 'ice' if t<25 else 'plant2'
    X={'low':2070.,'up':2040.,'plant':1960.,'up2':1930.,'ice':1930.,'plant2':1850.}[ph];jaw=(.20,.44,.52,.06,.30,.05,.16)[t-17] if 17<=t<24 else .16
    b=dict(low=dict(sy=.74,sx=1.10,bend=.30,lean=.12,fN=(-50,0,0.),fF=(44,0,0.),hN=(-96,-40,'rest',.2),hF=(150,-60,'fist',.2),earN=(-.9,.5,1.),earF=(-.5,.5,1.)),
        up=dict(sy=1.02,sx=.92,bend=.18,lean=.04,fN=(66,-74,-.5),fF=(6,0,0.),hN=(-104,-92,'open',.3),hF=(146,-96,'fist',.1),earN=(-.45,.3,1.05),earF=(-.1,.3,1.05)),
        plant=dict(sy=.76,sx=1.12,bend=.32,lean=.20,fN=(92,0,0.),fF=(-24,0,0.),hN=(-110,-46,'rest',.2),hF=(156,-52,'fist',.2),earN=(-1.05,.5,1.),earF=(-.7,.5,1.)),
        up2=dict(sy=1.02,sx=.92,bend=.18,lean=.04,fF=(74,-78,-.5),fN=(6,0,0.),hN=(-104,-92,'open',.3),hF=(146,-96,'fist',.1),earN=(-.45,.3,1.05),earF=(-.1,.3,1.05)),
        ice=dict(sy=1.14,sx=.84,bend=0.,lean=-.06,fF=(74,-78,-.5),fN=(6,0,0.),hN=(-112,-140,'open',.5),hF=(136,-120,'fist',.0),earN=(-.12,.0,1.14),earF=(.08,.0,1.14)),
        plant2=dict(sy=.76,sx=1.12,bend=.32,lean=.20,fF=(92,0,0.),fN=(-24,0,0.),hN=(-110,-46,'rest',.2),hF=(156,-52,'fist',.2),earN=(-1.05,.5,1.),earF=(-.7,.5,1.)))[ph]
    ic=ph=='ice';b.update(btn=0,hide='ck',mouth='grit' if ic else 'flat',look=(.9,-.1),eye=(1.28,1.28) if ic else (1.,1.),pup=.5 if ic else 1.,turn=None);b.pop('turn')
    if ic and t in(18,20): b['lean']+=.02
    blot(c,cam,X,Z,150 if ph[:2]!='up' else 110,46,'#0C0B14',.5)
    with stand(c,cam,X,Z,k=.3,tint=NT): fluff(c,0,0,1.42,4.8,-1,seed=1,**b);hook(c,-b['hF'][0]*1.42*b['sx']-8,(b['hF'][1]-20)*1.42,.2,1.3)
    dz=10 if t in(18,19) else 0
    with nlayer(c): c.save();c.translate(-150,760-dz);c.scale(2.9,2.9);HEADS['34'](Pen(c,6.4/2.9,None,1),{**VB,'lid':(1.,1.),'lida':(0,0),'look':(0,0),'jaw':jaw,'snarl':0.,'roll':0.},0,0,.04-.02*(dz>0));c.restore()
    if t in(20,21,22): [dash(c,900+cos(a)*150,760+sin(a)*110,900+cos(a)*230,760+sin(a)*170,9,'#C9D3EA',.8) for a in(-.6,-.1,.4)]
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
def lostreal(c,cam,L,k=.45,tint=NT):
    """the same things that lie in the snow in the other pictures: (name, X, Z, size)"""
    from places import thing,knight;from hall import glove,duck
    import escape as ES
    F=dict(knight=lambda:knight(c,0,0,1.05,.02),glove=lambda:glove(c,0,0,.85,.05),duck=lambda:duck(c,0,-38,1.22,0),reel=lambda:ES.reel(c,0,8-66,.52,.0),specs=lambda:(c.translate(0,-30),ES.lost_(c,'specs')),domino=lambda:thing(c,'domino',0,-46,.52,.82),die=lambda:ES.die(c,0,-30,1.42,.1),coin=lambda:ES.coin(c,0,-10,38,.1,.42))
    for n,X,Z,s in sorted(L,key=lambda v:-v[2]):
        blot(c,cam,X,Z-8,80*s if n!='glove' else 130*s,24*s,'#4A4460',.45)
        with stand(c,cam,X,Z,Y=4,k=k,tint=tint): c.save();c.scale(s,s);F[n]();c.restore()
LOST=[('domino',960,-900,1.,14),('coin',1330,-1580,1.,0),('die',1960,-1050,1.1,-8),('coin',1050,-1300,.9,0),('coin',1880,-1620,1.,0)]
def l2_above(t):
    """t: 0..32. What it sees: two of them, not large, and its own shadow with the teeth in it"""
    from light import DR_,special,sear,hoodshade
    cam=Cam((1330,1080,-1560),(1580,60,-1350),1200,-7);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True,things=());X,Z=1610.,-1320.;lostreal(c,cam,[('duck',1000,-1520,1.),('domino',1130,-1130,1.),('coin',1330,-1640,1.),('knight',1870,-1010,1.),('coin',1880,-1560,1.),('coin',1240,-1290,1.)])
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
    cam=Cam((1530,40,-2140),(1160,640,-700),1040,5);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True,left=-1500.);hx,hy=880,430
    a=1. if 12<=t<16 else .10;b=1. if 17<=t<21 else .10;u=snap(t,[(0,0.),(22,1.)],.15);b_=cam.p(940,210,-1150)
    with nlayer(c): hose(c,[(b_[0]-20,b_[1]+40),(b_[0]+60,b_[1]-90),(hx,hy+160)],[116,150,250])
    with stand(c,cam,900,-1150,k=.35,tint=NT): vac(c,0,0,1.6,4.6,1,nohead=True,bag=.1,pole=.0,plug=False,tail=[(-300,-420),(-460,-160),(-700,-30),(-1100,-16)])
    with nlayer(c):
        monster_under(c,hx-60*u,hy-14*u,.90,t,op=0.,lid=(a,b),la=(-.03,.03),look=((.40-.8*u,.16),(.34-.8*u,.16)),pup=.95,snarl=0.,rot=.03-.05*u)
        cx,cy=1380.,1120.;P=Pen(c,5.6);j=snap(t,[(0,0.),(13,9.),(18,-6.)],.4)
        # Button from behind: a ball, a tuft, two hands that it has only just learned
        S=[(cx+4,cy-330),(cx-10+j,cy-380),(cx-4+2*j,cy-440),(cx+34+3*j,cy-486)];P.shape([(cx-34,cy-300),(cx-46+j,cy-380),(cx-30+2*j,cy-452),(cx+52+3*j,cy-506,0),(cx+34+2*j,cy-440),(cx+42+j,cy-380),(cx+44,cy-300)],FU)
        P.shape([(cx-176,cy+40),(cx-190,cy-80),(cx-214,cy-124,0),(cx-168,cy-150),(cx-140,cy-236),(cx-60,cy-300),(cx+30,cy-316),(cx+120,cy-270),(cx+168,cy-196),(cx+218,cy-190,0),(cx+190,cy-110),(cx+196,cy+40)],FU);[P.line([(cx+a_,cy+b_) for a_,b_ in L],5.,(.4,.5)) for L in([(-96,-190),(-76,-176),(-74,-150)],[(66,-220),(88,-206),(92,-178)],[(-10,-110),(12,-98),(16,-74)])]
        for sg in(-1,1): P.shape([(cx+sg*166,cy-70),(cx+sg*214,cy-86),(cx+sg*236,cy-46),(cx+sg*208,cy-14),(cx+sg*170,cy-26)],FU)
    falling(c,t,44,9);lens(c,fr,NIGHT,.75);return fr.arr()
def dustprint(c,x,y,rot=0.,s=1.,hand=True):
    """dust on its forehead, and in the dust a hand. It is all that's left of it"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);P=Pen(c,4.6)
    P.shape([(-330,34),(-300,-30),(-236,-74),(-120,-112),(0,-128),(130,-120),(250,-88),(318,-40),(338,20),(290,58),(214,50),(150,84),(60,72),(-20,104),(-110,84),(-190,92),(-262,66)],'#F3EFF9');P.fill([(-300,30),(-240,58),(-190,76),(-110,68),(-20,88),(60,56),(150,68),(214,36),(290,44),(326,16),(300,66),(214,58),(150,92),(60,80),(-20,112),(-110,92),(-190,100),(-262,74)],'#CFC5DC')
    if not hand: c.restore();return
    H=lambda L:P.shape(L,EN,3.6)
    for a,b,l,w_ in((-52,-46,150,21),(-60,-6,176,22),(-50,34,160,21),(-26,68,120,18)):
        q=.10+.06*(b/40.);ca,sa=-cos(q),sin(q);H([(a+sa*-w_*0-0,b-w_),(a+ca*l*.6,b+sa*l*.6-w_*1.02),(a+ca*l,b+sa*l-w_*.6),(a+ca*(l+w_*.8),b+sa*l+w_*.1),(a+ca*l,b+sa*l+w_*.8),(a+ca*l*.6,b+sa*l*.6+w_*1.0),(a,b+w_)])
    H([(-62,-70),(10,-84),(90,-66),(128,-20),(126,34),(80,76),(0,92),(-46,84),(-70,20)]);P.fill([(-40,-50),(20,-62),(80,-46),(100,0),(90,40),(40,62),(-20,66),(-44,20)],ENL,.55);H([(40,-70),(6,-104),(-50,-128),(-78,-116),(-66,-92),(-20,-70),(10,-50)])
    c.restore()
def ridge_(c):
    """the snow in front of it, very near to us"""
    for k,(y,col,am) in enumerate(((905,SNC,26),(985,SNL,22))): X=np.array([(x,y-am*(sin(x*.0052+k*2)+.5*sin(x*.013+k))) for x in np.linspace(-40,1960,70)]);S=topath(np.vstack([X,[(1960,1200),(-40,1200)]]));c.drawPath(S,fillp(mix(SNC,SNL,.25+.35*k)));c.save();c.clipPath(S,doAntiAlias=True);c.drawPath(topath(np.vstack([X,(X+np.array([-8,20]))[::-1]])),fillp(SNL));c.restore();Pen(c,4.4).stroke(X,4.4,False,col=NIGHT.line)
def frontface(c,lids,lk,on=True,up=0.,br=0.,heap=True,dy=0.,smile=0.,ridge=True,pup=1.15):
    """its face from the front, chin in the snow, and we lie there too"""
    from stage import lamp_
    with nlayer(c):
        c.save();c.translate(960,770-10*up+br+dy);c.scale(1.06,1.06);P=Pen(c,5.6,None,4)
        for i,(ex,ey,r) in enumerate(((-196,-372,150),(182,-360,134))): e=ey-10*up;P.shape([(ex-r*.36,e+r*.8),(ex+r*.36,e+r*.8),(ex+r*.52,e+r*1.5),(ex-r*.52,e+r*1.5)],GU);lamp_(P,ex,e,r,lids[i],lk[i] if isinstance(lk[0],tuple) else lk,pup,1. if on else 0.,(-.10,.10)[i])
        P.shape([(-600,110,0),(-590,30-84*smile),(-420,-10-40*smile),(0,-30),(420,-10-40*smile),(590,30-84*smile),(600,110,0),(600,300,0),(-600,300,0)],RU)
        q_=smile;arch=lambda u:(-34*(1-u*u)+40*abs(u))*(1-q_)+(30*(1-u*u)-46*abs(u)**1.6)*q_
        for i in range(13): u=-1+i/6.;X_=u*500;hh=(46+16*(i%2))*(1-.3*u*u);P.shape([(X_-24,-6+arch(u),0),(X_+24,-6+arch(u),0),(X_+14,hh*.7+arch(u)),(X_,hh+arch(u),0),(X_-13,hh*.7+arch(u))],CREAM,4.6)
        L_=[(470,26-62*q_),(240,24*q_),(0,-10+42*q_),(-240,24*q_),(-470,26-62*q_)];E_=[(-560,-10-52*q_),(-300,-46+14*q_),(0,-60+40*q_),(300,-46+14*q_),(560,-10-52*q_)]
        H=P.shape([(-622,64-90*q_,0),(-640,-30-30*q_),(-560,-170),(-360,-262),(0,-292),(360,-262),(560,-170),(640,-30-30*q_),(622,64-90*q_,0)]+L_,EN);light2(c,H,END,ENL,.4,.7,(26,-18),(0,10));P.clip(H,lambda:P.fill([(-700,0-70*q_)]+E_+[(700,0-70*q_),(700,120,0),(-700,120,0)],END));P.stroke(H,None,True);P.stroke(cr([(-632,10-70*q_)]+E_+[(632,10-70*q_)],False),5.,False,(.05,.05))
        if q_>.3: [P.line([(sd*(560+18*q_),-96),(sd*(604+14*q_),-120),(sd*(640+8*q_),-100)],6.4,(.2,.2)) for sd in(-1,1)]
        for sd in(-1,1): P.line([(sd*46,-196),(sd*78,-214),(sd*108,-196)],7.4,(.2,.2));[P.line([(sd*(210+i*62),-214+i*20),(sd*(256+i*62),-222+i*28),(sd*(296+i*62),-194+i*34)],5.2,(.4,.4)) for i in range(3)];P.shape(ell(sd*616,70-60*smile,40),GUL);P.line([(sd*616-18,58-60*smile),(sd*616+18,84-60*smile)],6.,(0,0))
        heap in('print','dust') and dustprint(c,10,-150,0.,.94,heap=='print')
        c.restore()
    # the snow that lies before it, and on its nose
    for k,(y,col,am) in enumerate(((905,SNC,26),(985,SNL,22)) if ridge else ()): X=np.array([(x,y-am*(sin(x*.0052+k*2)+.5*sin(x*.013+k))) for x in np.linspace(-40,1960,70)]);S=topath(np.vstack([X,[(1960,1200),(-40,1200)]]));c.drawPath(S,fillp(mix(SNC,SNL,.25+.35*k)));c.save();c.clipPath(S,doAntiAlias=True);c.drawPath(topath(np.vstack([X,(X+np.array([-8,20]))[::-1]])),fillp(SNL));c.restore();Pen(c,4.4).stroke(X,4.4,False,col=NIGHT.line)
    P=Pen(c,4.4);yy=770-10*up+br+dy;heap and heap not in('print','dust') and P.shape([(700,yy-272),(740,yy-318),(830,yy-344),(920,yy-326),(990,yy-346),(1060,yy-318),(1090,yy-282),(980,yy-290),(860,yy-296)],SNL)
def l13_front(t):
    """t: 0..58, the whole shot. Dark. The hand has gone, its print is still there. Once more, please? It holds its head out. Nobody. It looks where the hand went; and then up at the print"""
    cam=Cam((980,150,-2300),(980,250,0),1200,1.2);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True);on=t>=26
    sm=snap(t,[(0,.75),(12,1.),(29,.45),(43,.0),(50,-.12)],.08);rise=snap(t,[(0,0.),(10,18.),(12,-86.),(22,-86.),(24,12.),(27,0.),(50,16.)],.10);ln=snap(t,[(0,2.2),(12,3.6),(24,0.),(33,2.6),(43,0.)],.15)
    a=snap(t,[(0,1.02),(26,.50),(31,.12),(43,.20),(50,.46)],.0);b=snap(t,[(0,1.02),(29,.30),(31,.12),(43,.20),(50,.46)],.0);bl=t in(41,42);lk=snap(t,[(0,(.0,-.4)),(26,(.0,-.55)),(32,(.92,-.45)),(43,(-.02,-.98)),(52,(.0,.55))],.0);lk=((lk[0]+.16*(t>=43)*(t<52),lk[1]),(lk[0]-.16*(t>=43)*(t<52),lk[1]))
    with stand(c,cam,900,-560,k=.2,tint=NT): vac(c,0,0,1.9,4.6,1,nohead=True,bag=.05,pole=.0,plug=False,tail=[(-300,-420),(-460,-160),(-700,-30),(-1100,-16)])
    c.save();c.translate(960,900);c.rotate(ln);c.translate(-960,-900);frontface(c,(1.02,1.02) if bl else (a,b),lk,on,0.,0.,'print',dy=rise,smile=max(0.,sm),ridge=False);c.restore();ridge_(c)
    if 12<=t<24:                                                 # the place where a hand would have to be
        for i in range(3): q=((t-12)-3*i)/8.;0<=q<1 and puff(c,820+140*i,470-26*q,16+8*i,q,i,3.,col='#F6F2FA',sh='#CFC6DA')
    falling(c,t,40,13);lens(c,fr,NIGHT,.75);return fr.arr()
def l7_door(t):
    """t: 0..28. What somebody sees who comes in at night and turns on the light: a vacuum cleaner, and some lint. Nothing else"""
    import light as LI_
    cam=Cam((4460,1280,-1560),(1620,-40,-1290),1640,2);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True,left=-1500.,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.),('sofa',3150,-280,1.05)))
    lostreal(c,cam,[('duck',1330,-1890,1.),('domino',1590,-1830,1.),('knight',2150,-900,1.),('reel',2480,-980,1.),('die',2640,-1560,1.),('glove',2820,-900,1.),('coin',1900,-1700,1.),('coin',2360,-1780,1.),('coin',2900,-1330,1.),('coin',1240,-800,1.)])
    MX,MZ=1500.,-1300.;blot(c,cam,MX,MZ,330,200,'#4A4460',.5);k=cam.k(MX,0,MZ)
    with stand(c,cam,MX-260,MZ+60,k=.3,tint=NT): vac(c,0,0,1.25,4.,1,nohead=True,bag=.32,pole=0.,plug=False,tail=[(-300,-420),(-460,-160),(-700,-30),(-1100,-16)])
    with stand(c,cam,MX,MZ,k=.5): c.save();c.scale(.42,.42);c.translate(-960,-1010);frontface(c,(0.,0.),(0,0),False,0.,0.,False,ridge=False);P=Pen(c,9.);P.shape([(240,1130),(300,1010),(420,960),(560,985),(720,950),(900,975),(1080,948),(1250,980),(1420,955),(1600,1000),(1700,1130),(960,1180)],SNL,line=False);P.stroke(cr([(240,1130),(300,1010),(420,960),(560,985),(720,950),(900,975),(1080,948),(1250,980),(1420,955),(1600,1000),(1700,1130)],False),9.,False,(.1,.1),col=NIGHT.line);c.restore()
    X,Z=2130.,-1330.;blot(c,cam,X,Z,150,60,'#4A4460',.5)
    with stand(c,cam,X,Z,k=.6,tint=NT): LI_.lump(c,0,0,1.25,4.6,1.);LI_.mheap(c,-215,8,4.4)
    falling(c,t,26,71,.6,.8);lens(c,fr,NIGHT,.6);f=fr.arr()
    # the light from the door, and whoever stands in it
    G=lambda L:np.array([cam.p(max(-1490.,4440-d),6,-1500+z) for d,z in L]);D=KF(t,[(0,-1500.),(2,-1500.),(12,-820.,'io'),(16,-820.),(26,-120.,'io'),(60,-120.)])            # two steps, on the frames of the two steps
    wedge=G([(330,-560),(900,-660),(2400,-1080),(3900,-1500),(5900,-1950),(5900,1420),(3900,1290),(2400,1000),(900,600),(330,470)])
    M=[(120,-260),(820,-170),(900,-330),(1420,-300),(1800,-250),(1960,-90),(2010,-150),(2140,-176),(2240,-150),(2300,-190),(2420,-250),(2560,-262),(2640,-330),(2720,-318),(2730,-240),(2660,-205),(2600,-130),(2500,20),(2360,130),(2240,160),(2120,168),(2010,140),(1960,90),(1800,250),(1420,310),(900,330),(820,190),(120,250),(120,60),(800,36),(800,-30),(120,-70)]
    man=G([(max(120,d+D),z*1.05) for d,z in M]);return LI_.lit_(f,[wedge],[cr([tuple(q) for q in man],True,5)] if t>=2 else [],1.,[])
def l15_nose(t):
    """t: 0..26. It has just been patted. Now it finds two more, right in front of its nose"""
    import chase as CH
    cam=Cam((980,150,-2300),(980,250,0),1200,-1.5);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True);on=t>=7;bl=t in(7,8) or t in(17,18)
    lk=((.10,.62),(.05,.62)) if not on else ((.42,.36),(-.36,.36));dy=snap(t,[(0,0.),(8,26.)],.3)
    with stand(c,cam,900,-560,k=.2,tint=NT): vac(c,0,0,1.9,4.6,1,nohead=True,bag=.15,pole=.0,plug=False,tail=[(-300,-420),(-460,-160),(-700,-30),(-1100,-16)])
    frontface(c,(1.02,1.02) if bl else (.50,.50) if not on else (.22,.22),lk,True,1.,0.,'print',dy-30,pup=1.15 if not on else 1.3)
    j=2.*(1 if t%4<2 else -1)*(t>=9);e=snap(t,[(0,0.),(9,1.)],.4)
    with nlayer(c):
        CH.fback(c,1130+j,1165,1.42,5.6,0,cook=False,capp=False,broken=True,still=.10-.22*e,arms=lambda sg:((-104-30*e,-40-30*e),.2) if sg<0 else ((106,-34),0.));hp=snap(t,[(0,0.),(16,.5),(21,1.)],.1);up_=40*(t in(15,16,20,21));buttonback(Pen(c,5.),850+j*.6*(t<15)+34*hp,1108-78*hp-up_,.62-.10*hp,-8*e+10*(hp>0))
    falling(c,t,40,83);lens(c,fr,NIGHT,.72);return fr.arr()
# ------------------------------------------------------------------ first light
def d2_under(t):
    """t: 0..28. The picture from yesterday morning once more, from behind them. Only it isn't frightening now"""
    from dawn import dw,SHUT;from light import wrong,EA,EB,EL
    cam=Cam((1830,70,-2400),(1250,760,-560),1010,-4);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True,left=-1500.);hx,hy=770,440;sh=any(a<=t<b for a,b in SHUT);nod=max([0]+[math.exp(-((t-a-2)/3.)**2) for a,_ in SHUT]);b_=cam.p(1050,215,-1240)
    with nlayer(c): hose(c,[(b_[0]-16,b_[1]+30),(b_[0]+56,b_[1]-110),(hx-10,hy+150)],[126,160,280])
    with stand(c,cam,1010,-1240,k=.35,tint=NT): vac(c,0,0,1.75,4.6,1,nohead=True,bag=.55,pole=-.1,plug=False,tail=[(-380,-470),(-520,-440),(-700,-460),(-1500,-380)])
    with nlayer(c):
        monster_under(c,hx,hy+22*nod,.88,t,op=.0,lid=(1.02,1.02) if sh else (.12,.12),la=(-.10,.10),look=((.46,.14),(.40,.14)),pup=1.15,snarl=0.,rot=-.04+.05*nod)
        import chase as CH
        CH.fback(c,1440,1250,2.25,5.6,0,cook=False,capp=False,broken=True,still=.10+snap(t,[(0,0.),(18,.12)],.5),arms=lambda sg:((sg*104,-34),0.) if sg<0 else ((sg*112,-40),0.))
        cx,cy=1085.,1130.;P=Pen(c,5.4);j=snap(t,[(0,0.),(20,8.)],.5)
        S=[(cx-22,cy-190),(cx-30+j,cy-244),(cx-20+2*j,cy-292),(cx+34+3*j,cy-330,0),(cx+22+2*j,cy-286),(cx+28+j,cy-240),(cx+28,cy-190)];P.shape(S,FU);P.shape([(cx-112,cy+40),(cx-120,cy-50),(cx-138,cy-80,0),(cx-106,cy-96),(cx-88,cy-150),(cx-36,cy-190),(cx+20,cy-200),(cx+76,cy-172),(cx+108,cy-124),(cx+140,cy-120,0),(cx+122,cy-70),(cx+126,cy+40)],FU);[P.line([(cx+a_,cy+b2) for a_,b2 in L],4.6,(.4,.5)) for L in([(-60,-120),(-48,-112),(-46,-96)],[(42,-140),(56,-130),(58,-112)])]
    falling(c,t,26,21,.6);lens(c,fr,NIGHT,.6);return dw(fr.arr())
def d4_front(t):
    """t: 0..38. It counts, chin on the floor. One lamp looks where they've got to. Then it sees that we saw"""
    from dawn import dw
    cam=Cam((980,150,-2300),(980,250,0),1190,1.2);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True);b=KF(t,[(0,1.02),(12,1.02),(15,.40,'out'),(26,.40),(28,1.02,'in'),(60,1.02)]);lk=KF(t,[(12,(.75,-.2)),(18,(.75,-.2)),(21,(.0,.0),'io'),(30,(.0,.0))]);br=8*max([0]+[math.exp(-((t-q)/2.2)**2) for q in(3,33)])
    with stand(c,cam,900,-560,k=.2,tint=NT): vac(c,0,0,1.9,4.6,1,nohead=True,bag=.55,pole=.0,plug=False,tail=[(-300,-420),(-460,-160),(-700,-30),(-1100,-16)])
    frontface(c,(1.02,b),lk,True,1.,br,False);falling(c,t,22,33,.6);lens(c,fr,NIGHT,.6);return dw(fr.arr())
def from_l6_cap(c,t):
    from light import snowcap
    snowcap(c,8,-206*1.5*.88,1.7,-.10+.10*(1 if t%4<2 else -1),4.)
def l6_wind(t):
    """t: 0..20. Between the teeth we look at them, and everything flies towards us: snow, coins, an ear. They hold on"""
    from light import wrong,EA,EB,EL
    cam=Cam((820,120,-1890),(1560,215,-1240),1250,-4+1.2*sin(t*.9));fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True);X=1500-2.4*t;Z=-1290.;j=sin(t*2.3);blot(c,cam,X,Z,200,70,'#4A4460',.5)
    with stand(c,cam,X,Z,k=.35,tint=NT):
        c.save();c.scale(-1,1);wrong(c,0,0,1.5,5.2,(EA+.35+.10*j,EB+.3*sin(t*1.9),EL),mouth='grit',m=.9,look=(.6,.1),eye=(1.05,1.05),lid=(.25,.25),browa=(-.4,.4),brow=(.02,.02),earF=(.85+.08*j,.5+.2*sin(t*2.1),1.05),hN=(-92,-10,'flat',.2),hF=(150,-54,'fist',-.1),eN=.7,eF=-.5,lean=-.16,bend=-.10,sy=.88+.02*j,sx=1.02,fN=(-46,-6,.3),fF=(66,-10,-.35));from_l6_cap(c,t);c.restore()
        mote(c,-268,-62-6*sin(t*2.),1.65,5.,-1,seed=2,eye=(1.25,1.25),look=(-.3,.1),tuft=(1.0+.12*j,.4,1.25),hN=(-20,-46),hF=(56,-40),rot=1.15+.10*j,up=0,fN=(-26,6),fF=(30,8))
    for i in range(18):                                          # the wind, and what it brings
        u=((t*.075+hs(i,31))%1);a0=(960+900*(hs(i,32)-.5)*.5,520+260*(hs(i,33)-.5));a1=(960+2600*(hs(i,32)-.5),560+1900*(hs(i,33)-.5));v=u**2.2;x,y=a0[0]+(a1[0]-a0[0])*v,a0[1]+(a1[1]-a0[1])*v;L=.10+.12*u;x2,y2=a0[0]+(a1[0]-a0[0])*max(0,v-L*v),a0[1]+(a1[1]-a0[1])*max(0,v-L*v);dash(c,x2,y2,x,y,3+9*v,'#E6E1F0',.75) if i%3 else c.drawPath(circle(x,y,5+20*v,4+17*v),fillp('#D9D3E4',.9))
    for i,(k,ph) in enumerate((('c',.1),('c',.55),('d',.8))):
        u=((t*.045+ph)%1);v=u**2;x=1100+(300+1300*(i-1))*v;y=600+(700-1300*(i==1))*v;r=16+70*v;c.save();c.translate(x,y);c.rotate(t*24+i*80);c.saveLayer(None,skia.Paint(ColorFilter=NT));P=Pen(c,4.6);(P.shape(ell(0,0,r,r*.62),'#C9973F'),P.stroke(cr(ell(0,0,r*.72,r*.42),True),3.,True,col='#8E6528')) if k=='c' else (P.shape([(-r*.7,-r*.7,0),(r*.7,-r*.7,0),(r*.7,r*.7,0),(-r*.7,r*.7,0)],'#E9DFC8'),[P.fill(ell(q*r*.36,q*r*.36,r*.12),INK) for q in(-1,0,1)]);c.restore();c.restore()
    with nlayer(c):
        P=Pen(c,7.);P.shape([(-60,-60,0),(1980,-60,0),(1980,90),(1500,34),(960,12),(420,34),(-60,90)],END)
        for i in range(8): x=20+i*270+8*j;h=230+60*(i%2)-90*math.exp(-((x-960)/420.)**2);P.shape([(x-88,20,0),(x+88,20,0),(x+56,h*.66),(x+4,h,0),(x-52,h*.62)],CREAM)
        teethrow(c,1130+8*j,.80,8,-60,285)
    lens(c,fr,NIGHT,.7);return fr.arr()
def d5_front(t):
    """t: 0..24. They run at us, and what runs behind them laughs as well"""
    from dawn import dw;from light import wrong,EA,EB,EL
    go=44.*t;a=t*1.35;cam=Cam((2700+go,210,-1640),(1500+go,330,-1240),1150,-4+1.5*sin(t*.8));fr=Frame(NIGHT.deep);c=fr.c;room(c,cam,NIGHT,snow=True,left=-1500.,z0=-9000.,things=(('pot',2420,-340,1.),('sofa',3150,-280,1.05),('lamp',160,-260,1.1)));g=t*.55
    # step, air, step, air; a look back; the jaws come, he is up; they shut on nothing; down, and on
    PH=[(0,'L'),(3,'air'),(5,'R'),(8,'air'),(10,'back'),(14,'tuck'),(19,'land'),(21,'L')];ph=[k for q,k in PH if t>=q][-1];since=t-[q for q,k in PH if t>=q][-1]
    mop=snap(t,[(0,.40),(5,.62),(8,.40),(13,1.25),(16,-.30),(20,.25)],.08);mz=snap(t,[(0,0.),(13,150.),(17,60.),(20,0.)],.10);X=1560+go+mz
    monster_front(c,cam,X,-1210.-mz*.2,t,1.34*(1+.0006*mz),op=mop,lid=-.05 if t<16 or t>=20 else .55,look=(.0,.25) if t<13 else (.35,-.5) if t<20 else (.0,.25),hop=(0.,16.,30.,16.)[(t//2)%4]*(t<12),tint=NT,sw=(.6,-.6)[(t//4)%2],pup=1.15,snarl=0.,bag=1.1)
    if 16<=t<19: M_=cam.p(X,330,-1240);[dash(c,M_[0]+cos(q)*(250+34*(t-16)),M_[1]+sin(q)*(170+26*(t-16)),M_[0]+cos(q)*(330+56*(t-16)),M_[1]+sin(q)*(235+44*(t-16)),9,'#F6E3B0') for q in np.linspace(.3,2*pi+.3,9)[:-1]]
    for i in range(5):
        u=((t*.09+i/5.)%1);q=cam.p(X-420+210*i,30,-1330);puff(c,q[0],q[1]-30*u,74*cam.k(X,0,-1330)*(1.-.3*u),u,i+int(t*.09+i/5.),4.,col='#F1ECF4',sh='#CFC6DA')
    up={'L':10.,'R':10.,'air':(40.,52.)[min(1,since)],'back':14.,'tuck':(90.,170.,196.,186.,120.)[min(4,since)],'land':0.}[ph];s_=1.36*(1. if t<21 else (1.06,1.16,1.30)[t-21]);bx=2090+go+(0 if t<21 else 40*(t-20));blot(c,cam,bx,-1330.,150*(1-up/420.),50,'#4A4460',.5)
    F={'L':dict(fN=(-52,-74,-.9),fF=(44,2,.1),lean=.10,sy=1.),'R':dict(fN=(-44,2,-.1),fF=(56,-78,.9),lean=-.10,sy=1.),'air':dict(fN=(-66,-34,-.7),fF=(66,-34,.7),lean=0.,sy=1.10),'back':dict(fN=(-50,-46,-.6),fF=(46,2,.1),lean=.04,sy=.97),'tuck':dict(fN=(-34,-22,-.2),fF=(34,-22,.2),lean=.0,sy=1.16 if since<2 else .92),'land':dict(fN=(-62,0,.0),fF=(62,0,.0),lean=.0,sy=.70)}[ph]
    H={'L':((-138,-96),(150,-170)),'R':((-150,-170),(138,-96)),'air':((-156,-160),(156,-160)),'back':((-128,-110),(136,-130)),'tuck':((-120,-190),(120,-190)),'land':((-150,-40),(150,-40))}[ph];eu={'air':.35,'tuck':-.25,'land':.55}.get(ph,0.)
    with stand(c,cam,bx,-1330.,Y=up,k=.35,tint=NT):
        c.save();c.scale(-1,1);ea,eb=EA-.12+eu,EB+.3*eu;wrong(c,0,0,s_,5.4,(ea,eb,EL),turn=.25 if ph!='back' else -.55,sx=2-F['sy'] if ph!='air' else .95,mouth='laugh' if ph!='tuck' else 'scream',m=1.,eye=(1.08,1.08) if ph not in('land',) else (.05,.05),look=(.1,.1) if ph!='back' else (-.95,-.1),earF=(-.45-1.1*eu,-.3,1.1),hN=(*H[0],'open',.3),hF=(*H[1],'open',-.3),eN=-.6,eF=.6,**{k:v for k,v in F.items()})
        S=[];X_,Y_,an=104.,-40.,ea-pi/2;st=152*EL/8.
        for i in range(5): X_+=cos(an)*st;Y_+=sin(an)*st;an+=eb*(.25+1.7*i/8.)/8*1.35
        mote(c,(X_-8)*s_,(Y_-6)*s_,s_*1.05,4.8,1,seed=2,eye=(.08,.08) if ph=='tuck' else (1.15,1.15),look=(.0,.1),hN=(-34,-88-20*(ph=='tuck')),hF=(38,-92-20*(ph=='tuck')),tuft=(-.3-.5*eu,-.4,1.2),fN=(-18,2),fF=(22,2));c.restore()
    for i in range(16):
        u=((t*.05+hs(i,41))%1);v=u**2.4;x=960+(hs(i,42)-.5)*2600*(.2+v);y=300+(hs(i,43)-.3)*1500*(.15+v);c.drawPath(circle(x,y,3+13*v,2.6+11*v),fillp('#D9D3E4',.8))
    lens(c,fr,NIGHT,.6);return dw(fr.arr())
def d6_two(t):
    """t: 0..30. The same darkness as yesterday, the same fringe. This time there are two of them; and it looks in, and lets it be"""
    from dawn import dw;import chase as CH
    XS,ZF,YC=3190.,-520.,232.;cam=Cam((4240,84,-96),(2700,190,-1080),1500,2);fr=Frame(NIGHT.deep);c=fr.c;room(c,cam,NIGHT,left=-1500.,z0=-20000.,rug=False,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.)))
    bk=KF(t,[(0,0.),(13,0.),(30,1.,'in')]);ld=1.02 if 8<=t<11 else .06;tl=.10*sin(pi*min(1,max(0,(t-2)/9.)))
    monster_front(c,cam,2420-800*bk,-1660+60*bk,t*.3,.98,op=-.2,lid=ld,look=(.12,.30-.2*bk),hop=0,tint=NT,sw=tl*10,pup=1.15,y=-205-40*bk,snarl=0.,bag=.9,sl=-18.)
    undersofa(c,cam,XS,ZF,YC,1.,440.,t);LTD=_LT_('#7A7298','#04040C');fx,fz=3440.,-300.
    with stand(c,cam,fx+10,fz,k=.3,tint=LTD): c.save();c.scale(1.,.84);CH.fback(c,0,0,1.06,5.,0,cook=False,capp=False,broken=True,still=.04+snap(t,[(0,0.),(10,.14)],.5),arms=lambda sg:((-96,-30),0.) if sg<0 else ((98,-32),0.));c.restore()
    with stand(c,cam,fx+30,fz-190,k=.3,tint=LTD): buttonback(Pen(c,4.4),0,-8,.34,snap(t,[(0,0.),(12,10.)],.5))
    lens(c,fr,NIGHT,.6);return dw(fr.arr())
# ------------------------------------------------------------------ and three more, whole stretches
def c3_run(t):
    """t: 0..20. We are the plank. It comes nearer, all of it; and then somebody steps on us"""
    import chase as CH
    cam=Cam((1500,46,-2050),(2750,330,-900),1080,-3+2.2*(t%2) if t>=16 else -3);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,rug=False);u=ez('in',min(1.,t/17.));g=t/5.*pi
    MX,MZ=3900-1330*u,-1000-330*u
    [(lambda q:puff(c,q[0],q[1],64*cam.k(MX,0,MZ),((t+i*3)%9)/9.,i+t//9))(cam.p(MX-190+190*i,50,MZ+40)) for i in range(3)]
    monster_front(c,cam,MX,MZ,t,1.22,op=.30+.62*abs(sin(g*.9+.5)),lid=.18,look=(-.2,.30),hop=40*abs(sin(g*.9)),sw=1.4*sin(g*.9))
    X,Z=2900-1180*u,-1120-720*u;f=(t//3)%4;up=(18,46,18,46)[f];l=1 if f<2 else -1;blot(c,cam,X,Z,95,40);A=[(-44,-66,-.35),(40,-2,0.)] if l>0 else [(-40,-2,0.),(44,-66,.35)]
    if t<18:
        with stand(c,cam,X,Z,Y=up,k=.45,s=1.12):
            c.rotate(5*l);CH.crumbck(c,7,-318,86,.06*l);fluff(c,0,0,1.,4.8,1,seed=(t//3)%3,**dict(turn=-.10,sy=1.04 if f%2 else .96,mouth='o' if t<9 else 'grit',m=1.,look=(-.1,.1) if t<11 else (-.1,.95),eye=(1.15,1.15),pup=.55 if t<11 else .38,earN=(-1.0-.3*(f%2),-.3,1.08),earF=(.95+.3*(f%2),-.3,1.08),fN=A[0],fF=A[1],btn=19.,**CH.ON(7.)))
    # his foot, from below
    if t>=15:
        q=(t-15)/4.;v=min(1.,q);k=(.9,1.7,3.1,4.6,4.9)[min(4,t-15)];fx,fy=cam.p(1650,190*(1-v)+10,-1910);fx,fy=fx+(960-fx)*v,fy+(500-fy)*v;P=Pen(c,6.4)
        S=[(-150,40),(-168,-40),(-120,-118),(-30,-140),(70,-132),(150,-80),(172,10),(140,92),(40,128),(-80,116)];P.shape([(fx+a*k,fy+b*k) for a,b in S],FU)
        P.shape([(fx+a*k*.66,fy+(b*.62+22)*k) for a,b in S],'#C9A9C4',5.);[P.shape(ell(fx+a*k,fy+b*k,30*k,25*k),'#C9A9C4',5.) for a,b in((-104,-58),(-38,-92),(40,-92),(108,-54))]
        [dash(c,960+cos(a)*(620+30*i%90),540+sin(a)*(420+30*i%90),960+cos(a)*1000,540+sin(a)*760,8,'#FFF1D2',.5) for i,a in enumerate(np.linspace(0,2*pi,14))]
    lens(c,fr,WARM,.62);return fr.arr()
def l11_front(t):
    """t: 0..68. From the front: nobody at home. A hand pats it on the head. Something in its face would like that to go on"""
    import light as LI_,human as HU
    cam=Cam((980,150,-2300),(980,250,0),1190,1.2);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True);T=(0,14);hit=sum((1.,.62,-.25,.12)[t-q] for q in T if 0<=t-q<4)
    sm=snap(t,[(0,0.),(24,.55),(30,1.),(52,.30),(57,0.)],.10);l=snap(t,[(0,1.02),(36,.66),(45,1.02)],.0);b=snap(t,[(0,1.02),(56,.60),(62,1.02)],.0)
    with stand(c,cam,900,-560,k=.2,tint=NT): vac(c,0,0,1.9,4.6,1,nohead=True,bag=.32,pole=.0,plug=False,tail=[(-300,-420),(-460,-160),(-700,-30),(-1100,-16)])
    dy=30*hit+(12 if t<40 else 12-12*ez('io',(t-44)/8.));frontface(c,(l,b),((.45,-.75),(.75,-.85)),t>=34 and (l<1 or b<1),0.,0.,'dust' if t<44 else 'print',dy=dy,smile=sm)
    [puff(c,960+q_,520+6*k_,60,(t-q)/13.,3+k_,4.,col='#E4DEEA',sh=SNC) for q in T for k_,q_ in enumerate((-210,230)) if 0<=t-q<13]
    falling(c,t,22,61,.6);lens(c,fr,NIGHT,.6);f=LI_.lit_(fr.arr(),[np.array([(-60,-60),(1980,-60),(1980,1140),(-60,1140)])],[],1.,[])
    u=KF(t+15,LI_.PT);f2=LI_.over(f,(960,540,1.),lambda c:(c.save(),c.translate(975,500+dy),c.rotate(-20),c.translate(-975,-500-dy),HU.pat(c,975+(0 if u>=0 else -u*900),500+dy+(0 if u>=0 else u*900),1.5,max(0.,u),w=5.4),c.restore()));return f2.arr()
def TW_(t):
    """a tail runs down: quick, quick, slower, too late. It has noticed that somebody is looking"""
    return snap(t,[(0,-.9),(1,1.),(4,-1.),(7,1.),(10,-1.),(14,.95),(19,-.8),(25,.55)],.16)
def d1_tail(t):
    """t: 0..40. We stand behind it. A dog has a tail for this. It has the bag"""
    from dawn import dw;import chase as CH
    cam=Cam((1330,330,-2700),(1800,265,-900),1230,2);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True);w_=TW_(t)
    fx,fz=2110.,-1240.
    blot(c,cam,fx,fz,150,60,'#4A4460',.5)
    import light as LI_;sd=1 if w_>0 else -1;bl=t in(9,10,29,30)
    with stand(c,cam,fx,fz,k=.4,tint=NT): LI_.hero(c,0,0,1.55,4.8,1,(LI_.EA+.10*w_,LI_.EB,LI_.EL),look=(-.75,-.35) if t<12 else (-.55-.30*sd,-.40),eye=(.05,.05) if bl else (1.08,1.08),mouth='flat' if t<8 else 'o' if t<16 else 'smile',m=.5,earF=(.05,.2,1.05),hN=(-98,-36,'rest',.2),hF=(122,-34,'rest',-.1),eN=.8,eF=-.8,lean=-.04*sd*(t>=12))
    with stand(c,cam,fx-270,fz-60,k=.4,tint=NT): mote(c,0,0,1.6,4.8,-1,seed=2,look=(-.85,-.55),eye=(1.05,1.05),tuft=(.1+.35*w_,.4,1.05),hN=(-30,-22),hF=(30,-22),sy=1+.05*abs(w_))
    monster_away(c,cam,1360.,-1480.,t,1.08,NT,wag=w_,hd=(70-8*w_,-318+6*abs(w_),.92,5.,snap(t,[(0,.55),(27,-.35),(35,.75)],.1),.10-.05*w_+.12*snap(t,[(0,0.),(27,-1.),(35,.3)],.1)))
    falling(c,t,24,81,.6);lens(c,fr,NIGHT,.6);return dw(fr.arr())
def heap(c,x,y,n,r,w=12.,k=.20,seed=0):
    """a heap of thread, lying right in front of us. n turns, each a little askew"""
    for i in range(n):
        q=1-.5*(i/18.)**1.4;a=np.linspace(0,2*pi,34);cx=x+9*sin(i*2.3+seed);cy=y-i*w*1.02+4*cos(i*1.7);rr=r*q*(1+.05*sin(i*1.3))
        L=[(cx+rr*cos(v),cy+rr*k*sin(v)+5*sin(2*v+i)) for v in a];P=Pen(c,w)
        c.drawPath(topath(np.array(L)),fillp('#8A6A32'));P.stroke(cr(L[:-1],True,6),w+6,True,col=INK);P.stroke(cr(L[:-1],True,6),w-1,True,col='#D9AE57' if i%3 else '#C99A45')
def f2_heap(t):
    """t: 0..49. From the floor beside the hook. A thread that is longer than one thinks: at the fourth pull it stands before him like a wall"""
    from shots3 import front
    from fluff2 import hand
    cam=Cam((1900,70,-2150),(1010,330,-1230),1180,3);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,left=-1500.);T=(7,17,28,38);n=sum(t>=q for q in T);u=t-T[n-1] if n else 0;nx=T[n]-t if n<4 else 99
    e=0. if not n else (.30,.80,1.14,1.05,.98)[u] if u<5 else 1.;e=e if nx>3 or not n else (.06,.22,.62)[nx-1]
    X,Z=690.,-1060.;blot(c,cam,X-60,Z,430,190,'#0C0B14',.55);br=.5+.5*sin(t*.12);op=.34+.04*br;s_=1.05;h=70+250*op;y=-(h+142)*s_
    with stand(c,cam,X-420,Z+170,k=.3,tint=NT): vac(c,0,0,1.45,4.6,1,nohead=True,bag=.7+.4*br,pole=.1,plug=False,tail=[(-420,-420),(-560,-160),(-900,-30),(-1300,-16)])
    with stand(c,cam,X,Z,k=.45,tint=NT): front(c,0,y,s_,op=op,sw=0.,lid=1.02,look=(0,0),pup=1.,snarl=0.,roll=t*.004)
    HX,HZ=1330.,-1420.;blot(c,cam,HX,HZ,170,70,'#0C0B14',.5);jolt=n and u<4;sx=.86-.05*n+(.05*(u<2) if n else 0)
    with stand(c,cam,HX,HZ,k=.4,tint=NT): fluff(c,0,0,1.5,5.,1,seed=1,**dict(btn=0,hide='ck',turn=.25,sx=sx,sy=1.+(.05 if jolt and u<2 else -.03 if jolt else 0),lean=-.10*e,mouth='flat' if n<1 else 'o' if u<4 else 'grit' if u<8 else 'flat',m=.45,look=(.45,.62) if n<3 else (.30,.35),eye=(1.22,1.22) if jolt or n>3 else (1.,1.) if t not in(3,4) else (.05,.05),pup=.62 if jolt or n>3 else 1.,browa=(-.3*e,.3*e),brow=(.03,.03),earN=(-.38-.25*e,.3,1.02),earF=(.32+.25*e,.4,1.02),hN=(-92,-44,'fist',.1),hF=(4,-96,'fist',.1),fN=(-46,0,0.),fF=(46,0,0.),thread=t*.09))
    F=cam.p(HX+70,120,HZ-50);S_=cam.p(HX+92,168,HZ-40);B=(F[0]+40+(1530-F[0])*e,F[1]+(560-F[1])*e-90*sin(pi*min(1,max(0,e))));k=1.05+1.35*max(0,e)
    hx,hy=760.,1000.
    def th(L,w=10.): L=cr(L,False,8);P=Pen(c,w);P.stroke(L,w+6,False,col=INK);P.stroke(L,w-1,False,col='#D9AE57')
    N=(0,3,7,12,18)[n] if u>=2 or not n else (0,3,7,12,18)[n-1]
    hk=Pen(c,9.);H=cr([(300,1010),(250,930),(330,868),(430,900),(440,968),(404,1000)],False,8);hk.stroke(H+np.array([10,16]),22,False,col='#0C0B14');hk.stroke(H,32.,False);hk.stroke(H,19.,False,col='#D8D2C4')
    if N: heap(c,hx,hy,N,300+16*n,24.,.21)
    top=hy-max(0,N-1)*24.5
    if n: th([B,((B[0]+hx+150)/2,(B[1]+top)/2+60*(1-e)),(hx+60,top-8),(hx-70,top+20)],16.)
    th([F,((F[0]+B[0])/2,(F[1]+B[1])/2+26*(1-min(1,e))),B],8.+6*max(0,e))
    c.saveLayer(None,skia.Paint(ColorFilter=NT));P=Pen(c,6.2);P.tube([S_,((S_[0]+B[0])/2+26,(S_[1]+B[1])/2-34),B],(40,54+10*e,40*k),FU,ends=(True,False));hand(P,B[0],B[1],.15+.5*e,'fist',1,1.55*k,FU);c.restore()
    lens(c,fr,NIGHT,.7);return fr.arr()
def hoodtop(c,x,y,rot,s,w=7.,jaw=.0,ld=.3):
    """its head from the ceiling, looking the way of rot (0 = to the right)"""
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s,s*(1 if cos(rot)>=0 else -1));P=Pen(c,w/s);H=[(-250,-96),(-210,-168),(-60,-206),(130,-196),(270,-140),(338,-50),(338,50),(270,140),(130,196),(-60,206),(-210,168),(-250,96)]
    P.shape([(u*1.035+4+40*jaw,v*1.03) for u,v in H],GUD,6./s)
    for i in range(9): a=-1.05+i*2.1/8;r=(334*cos(a)*.86+66,206*sin(a)*1.02);q=lambda u,v:(r[0]+cos(a)*u-sin(a)*v,r[1]+sin(a)*u+cos(a)*v);P.shape([(*q(-30,-19),0),(*q(-30,19),0),(*q(38+4*(i%2),0),0)],'#EBDDBE',5./s)
    X=P.shape(H,EN);light2(c,X,END,ENL,.4,.7,(10,-24),(-4,9));P.stroke(X,None,True)
    for sg in(-1,1):
        r=84 if sg<0 else 74;P.shape(ell(70,sg*88,r+6,r+4),GU);P.shape(ell(84,sg*88,r*.80,r*.84),'#F2C73E');P.fill(ell(120,sg*88,20,26),INK);S=P.shape([(84-r*.80,sg*88,0),(84-r*.7,sg*88-r*.6),(84-r*.1,sg*88-r*.84),(84+r*(.0+ld),sg*88-r*.72,0),(84+r*(.12+ld),sg*88),(84+r*(.0+ld),sg*88+r*.72,0),(84-r*.1,sg*88+r*.84),(84-r*.7,sg*88+r*.6)],EN)
    [P.line(L,5./s,(.2,.4)) for L in([(214,-80),(240,-40),(242,4)],[(-150,-120),(-100,-134),(-50,-128)],[(-160,110),(-108,126),(-54,122)])];c.restore()
def c4_top(t):
    """t: 28..62 of the shot. From the ceiling: two who don't want to wake him go round each other, and round the one plank that talks"""
    import chase as CH;from angles import fluff_top
    N0,n,per=22,5,8;d,h,_,f=CH.tiptoe(t,N0,n,per);d2,h2,ft,f2=CH.tiptoe(t,N0+4,n,per);fr=Frame('#8A5638');c=fr.c;c.save();c.translate(960,540);c.rotate(-6);c.translate(-960,-540);W_=196
    for i in range(-3,14): x=i*W_-60;c.drawRect(skia.Rect(x,-500,x+W_,1700),fillp(('#95603C','#8A5638','#A26A43')[i%3]));Pen(c,4.).stroke(np.array([(x,-500),(x,1700)],float),4.,False,col='#4A2B22');[c.drawRect(skia.Rect(x,y-2,x+W_,y+3),fillp('#4A2B22')) for y in(140+431*(i%3),980+97*(i%4))]
    for a,b in((180,640),(720,1180)): c.drawPath(topath(np.array([(a,-420),(b,-420),(b+300,1500),(a+300,1500)])),fillp('#E2B26A',.55))
    c.drawPath(topath(np.array([(60,560),(1500,560),(1508,600),(68,600)])),fillp('#95603C',.95))
    # the plank
    P=Pen(c,6.);Q=[(842,290,0),(1034,284,0),(1040,690,0),(848,696,0)];c.drawPath(topath(np.array([(a+14,b+16) for a,b,_ in Q])),fillp('#241318',.5));X=P.shape(Q,'#C58B55');[P.fill(ell(a,b,7,7),'#4A2B22') for a,b in((874,326),(1004,322),(876,658),(1008,654))];[P.line(L,3.6,(.2,.4),'#8A5638') for L in([(900,370),(906,480),(896,580)],[(970,340),(962,440),(972,540)])]
    MX=1500-1230*d;MY=290-90*sin(pi*min(1,max(0,d)));X=330+1220*d2;Y=690+110*sin(pi*min(1,max(0,d2)));SD='#241318'
    dx,dy=X-MX,Y-MY;lookm=math.atan2(dy,dx) if dx>0 else math.atan2(dy,dx);am=pi-.55*max(-1.,min(1.,(pi-lookm)));rh=math.atan2(-(MX-X),MY-Y);rh=rh-2*pi if rh>0 else rh;rh=-pi/2+.75*(rh+pi/2);nod=.10*sin(pi*(t-34)/14.) if 34<=t<48 else 0.
    up=.035*h;U2=.06*h2
    # shadows, away from the window
    sh=lambda L:c.drawPath(topath(np.array(L)),fillp(SD,.42))
    c.save();c.translate(58+40*h,74+50*h);c.translate(MX,MY);c.rotate(math.degrees(am));sh([(-190,-90),(-60,-150),(200,-120),(262,0),(200,120),(-60,150),(-190,90)]);c.restore();sh([(X+46+30*h2+100*cos(a),Y+62+40*h2+92*sin(a)) for a in np.linspace(0,2*pi,24,endpoint=False)])
    # what comes behind it: cord, bag, motor, neck. It is still where the head was a step ago
    bx,by=MX+470+30*sin(t*.4)*0,MY+10-40*d;sh([(bx+60+190*cos(a),by+80+110*sin(a)) for a in np.linspace(0,2*pi,20,endpoint=False)])
    C=cr([(bx+260,by+10),(bx+420,by-110+30*sin(d*5)),(bx+640,by-30),(bx+900,by-190),(2300,60)],False,8);Pen(c,1.).stroke(C,16.,False,col='#2A2630')
    P=Pen(c,6.4);P.tube([(bx-90,by),(MX+230,MY+18-14*h),(MX+90,MY)],(84,88,92),RU);[P.line([(MX+160+i*42,MY-44+8*(i%2)),(MX+150+i*42,MY),(MX+162+i*42,MY+46)],5.,(.15,.15),RUL) for i in range(5)]
    for sg in(-1,1): P.shape([(bx-70,by+sg*104-16,0),(bx+50,by+sg*104-16,0),(bx+50,by+sg*104+16,0),(bx-70,by+sg*104+16,0)],RU)
    X_=P.shape([(bx-130,by-60),(bx-90,by-104),(bx+80,by-104),(bx+110,by),(bx+80,by+104),(bx-90,by+104),(bx-130,by+60)],GU);light2(c,X_,GUD,GUL,.45,.6,(6,-20),(-2,8));P.stroke(X_,None,True)
    B=P.shape([(bx+10,by-52),(bx+120,by-96),(bx+250,by-70),(bx+290,by),(bx+250,by+70),(bx+120,by+96),(bx+10,by+52),(bx-20,by)],'#8F3B3F');light2(c,B,'#6C2A31','#B8615A',.5,.55,(4,-18),(-2,7));P.stroke(B,None,True);P.line([(bx+20,by-6),(bx+130,by-14),(bx+270,by-4)],4.,(.1,.2),'#6C2A31')
    hoodtop(c,MX,MY,am-nod,.74*(1+up),6.4,.0,.3)
    # him: a cookie with ears and feet
    c.save();sg=1 if ft else -1;fluff_top(c,X,Y,5.8,98,92,-.35+.3*h2,rh,True,1.12*(1+U2),0.)
    c.restore();g=lambda a,r:(X+cos(rh+a)*r*(1+U2),Y+sin(rh+a)*r*(1+U2));CH.crumbck(c,X,Y,104*(1+U2),rh)
    P=Pen(c,5.6);[P.shape(ell(*g(a,100),27,24),FU) for a in(0.,pi)]
    if h>0 and f>.3: [Pen(c,5.).stroke(np.array([(MX+cos(a)*r*1.4,MY+sin(a)*r) for a in np.linspace(q,q+.6,6)]),5.,False,(.4,.4),col='#FFF4DC') for r in(210,) for q in(.4,2.2)]
    c.restore();nvig(c,.55);return fr.arr()
def f7_cave(t):
    """t: 0..32. Somebody has to fetch it. From behind him: it is asleep, it is open, and it is a cave"""
    from shots3 import front;import chase as CH
    cam=Cam((1420,60,-2560),(880,400,-1300),1180,-3);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,left=-1500.);br=.5+.5*sin(t*.12);op=snap(t,[(0,.98),(26,1.16)],.10)+.03*br;s_=1.42;X,Z=850.,-1330.;h=70+250*op;y=-(h+142)*s_
    blot(c,cam,X-40,Z,560,220,'#0C0B14',.55)
    with stand(c,cam,X-420,Z+240,k=.3,tint=NT): vac(c,0,0,1.8,4.6,1,nohead=True,bag=.7+.4*br,pole=.1,plug=False,tail=[(-420,-420),(-560,-160),(-900,-30),(-1300,-16)])
    with stand(c,cam,X,Z,k=.35,tint=NT):
        front(c,0,y,s_,op=op,sw=0.,lid=1.02,look=(0,0),pup=1.,snarl=0.,roll=t*.004)
    # his way: four steps, stop. look up. look up higher
    from jump import step as S_
    w_=S_(t,[(0,.14),(2,.33),(4,.47),(6,.66),(8,.81),(10,1.)]);X2,Z2=1215-215*w_,-2010+330*w_;walk=t<10;leg=S_(t,[(0,pi/2),(2,0.),(4,-pi/2),(6,0.),(8,pi/2),(10,0.)]);sq=S_(t,[(0,1.06),(2,.92),(4,1.06),(6,.92),(8,1.06),(10,.88),(12,1.02),(14,1.)]);a=0.;blot(c,cam,X2,Z2,90,36,'#0C0B14',.55);G=lambda q:cam.p(X2+q,0,Z2-10)
    with plane(c,floorp(cam)): c.drawPath(topath(np.array([(X2-60,-Z2),(X2+60,-Z2),(X2+420,-Z2-900),(X2+150,-Z2-900)])),fillp('#0C0B14',.32))
    gr=snap(t,[(0,0.),(22,.6),(25,1.)],.12);lk=snap(t,[(0,0.),(13,.55),(17,1.),(23,.2)],.15);s2=1.0
    with stand(c,cam,X2,Z2,Y=(16 if leg else 0),k=.4,tint=NT):
        c.rotate((6 if leg>0 else -6 if leg<0 else 0) if walk else -3*lk);c.scale(2-sq,sq);P=Pen(c,5.)
        CH.fback(c,0,0,s2,5.,0,cook=False,capp=False,still=S_(t,[(0,.0),(2,.5),(4,.0),(6,.5),(8,.0),(10,.7),(12,.05)]) if t<13 else .05+.5*lk,leg=leg,arms=lambda sg:((-112,-36),.0) if sg<0 else ((112+34*gr,-36-66*gr),.0,'fist' if gr>.8 else 'open') if gr>.05 else ((112,-36),0.))
    with nlayer(c):                                              # breath, warm: it moves the lint on the floor
        for k in range(3): u=((t*1.1+k*12)%36)/36.;Q=cam.p(X+90+380*u,24,Z-260-520*u);c.drawPath(ribbon([(Q[0]-130-60*u+30*i*(1+u),Q[1]-6*sin(i*1.1+k)) for i in range(9)],[1,3,5,6,6,6,5,3,1],3),fillp('#C9D3EA',.34*sin(pi*u)))
    lens(c,fr,NIGHT,.75);return fr.arr()
def nesttop(t,go,ld,tw,cl=1.,er=.10,br=0.):
    """the ring from the ceiling. go: how far the back end is still away; cl: how far the cord has come round; er: his ears; ld: its lids"""
    from angles import fluff_top,fuzz
    fr=Frame(SNC);c=fr.c;c.save();c.translate(960,540);c.rotate(-5);c.translate(-960,-540);SD='#4A4460';
    c.drawPath(topath(np.array([(1130,-300),(1520,-300),(1010,1400),(620,1400)])),fillp('#EFEBF6',.75));c.drawPath(topath(np.array([(1620,-300),(1900,-300),(1390,1400),(1110,1400)])),fillp('#EFEBF6',.75))
    for i in range(13):
        y=-40+i*98;X=[(x,y+26*sin(x*.0046+i*1.7)+12*sin(x*.011+i*.9)) for x in np.linspace(-120,2040,44)];a,b=int(3+22*hs(i,5)),int(16+20*hs(i,6));Pen(c,3.6).stroke(np.array(X[a:a+b]),3.6,False,(.3,.4),col=NIGHT.line)
    HX,HY=520.,590.;MX,MY=1440.+480*go,590.-230*go;sh=lambda L:c.drawPath(topath(cr(L,True,6) if len(L)>6 else np.array(L)),fillp(SD,.42))
    O=(40,58);sh([(HX-280+O[0],HY-90+O[1]),(HX-190+O[0],HY-190+O[1]),(HX+130+O[0],HY-180+O[1]),(HX+330+O[0],HY-40+O[1]),(HX+320+O[0],HY+80+O[1]),(HX+120+O[0],HY+200+O[1]),(HX-190+O[0],HY+190+O[1])]);sh([(MX+150*cos(a)+O[0],MY+150*sin(a)+O[1]) for a in np.linspace(0,2*pi,12,endpoint=False)]);sh([(1090+240*cos(a)+24,640+130*sin(a)+34) for a in np.linspace(0,2*pi,12,endpoint=False)])
    for x,y,r,k in((250,250,30,0),(1690,900,32,1),(420,930,28,0),(1560,190,30,1)): sh([(x+r*cos(a)+8,y+r*sin(a)+10) for a in np.linspace(0,2*pi,10,endpoint=False)])
    with nlayer(c):
        P=Pen(c,4.6)
        for x,y,r,k in((250,250,30,0),(1690,900,32,1),(420,930,28,0),(1560,190,30,1)):
            if k: P.shape([(x-38,y-22,0),(x+34,y-30,0),(x+40,y+22,0),(x-32,y+30,0)],'#EBDDBE');[P.fill(ell(x+a,y+b,5,5),INK) for a,b in((-18,-4),(14,-10),(18,10))]
            else: P.shape(ell(x,y,r,r),'#C98A4A');P.stroke(cr(ell(x,y,r*.68,r*.68),True),3.4,True)
        # the ring: neck over the top, tail round below
        P=Pen(c,6.6);N=[(HX-190,HY),(HX-290,HY-170-10*go),(HX-120,HY-360),(HX+280,HY-440-20*go),(MX-150,MY-380),(MX+30,MY-220),(MX+10,MY-60)];NN=cr(N,False,10);P.tube([tuple(q) for q in NN],[128+5*br]*len(NN),RU);d_=np.gradient(NN,axis=0);d_/=np.maximum(1e-6,np.hypot(d_[:,0],d_[:,1]))[:,None]
        for i in range(3,len(NN)-3,3): n_=np.array([-d_[i][1],d_[i][0]]);P.line([tuple(NN[i]+n_*54),tuple(NN[i]+d_[i]*13),tuple(NN[i]-n_*54)],4.6,(.15,.15),RUL)
        T=cr([mix2(p_,q_,cl) for p_,q_ in zip([(MX+30,MY+110),(MX+120,MY+260),(MX+330,MY+330+tw),(MX+560,MY+260-tw),(MX+760,MY+330+tw)],[(MX-20,MY+110),(MX-40-60*go,MY+290),(MX-330,MY+370-40*go),(HX+400,HY+300+tw),(HX+230,HY+250+tw)])],False,8);Pen(c,1.).stroke(T,24.,False,col=INK);Pen(c,1.).stroke(T,14.,False,col='#3A3546');q=mix2((MX+760,MY+330+tw),(HX+230,HY+250+tw),cl);P=Pen(c,5.4);P.shape([(q[0]+14,q[1]-26),(q[0]-44,q[1]-24),(q[0]-60,q[1]),(q[0]-44,q[1]+24),(q[0]+14,q[1]+26)],'#EBDDBE');[P.tube([(q[0]-58,q[1]+a),(q[0]-92,q[1]+a)],(11,11),GUL) for a in(-12,12)]
        c.save();c.translate(MX,MY);c.rotate(-62-20*go);P=Pen(c,6.4)
        for sg in(-1,1): P.shape([(-74,sg*106-17,0),(50,sg*106-17,0),(50,sg*106+17,0),(-74,sg*106+17,0)],RU)
        X_=P.shape([(-130,-60),(-90,-106),(80,-106),(112,0),(80,106),(-90,106),(-130,60)],GU);light2(c,X_,GUD,GUL,.45,.6,(6,-20),(-2,8));P.stroke(X_,None,True);B=P.shape([(0,-50),(110,-98),(260,-78-6*br),(312,0),(260,78+6*br),(110,98),(0,50),(-30,0)],'#8F3B3F');light2(c,B,'#6C2A31','#B8615A',.5,.55,(4,-18),(-2,7));P.stroke(B,None,True);P.line([(16,-6),(130,-14),(290,-4)],4.4,(.1,.2),'#6C2A31');c.restore()
        # the two in the middle
        P=Pen(c,5.);X,Y=1130.,618.;fluff_top(c,X,Y,5.6,104,92,er,.30,True,1.26*(1+.012*br),0.);x,y=X-206,Y+34;c.save();c.translate(x,y);c.scale(1.12+.02*br,1.12+.02*br);fuzz(Pen(c,4.8),0,0,54,49,9,5,(1,4,7),FU,.24);P=Pen(c,4.8);P.shape([(-14,-40),(-26,-78),(-4,-100),(16,-122,0),(14,-84),(16,-42)],FU);P.shape(ell(4,20,31,20),'#D0A24A');P.stroke(cr(ell(4,20,23,14),True),3.,True,col='#8E6528');[P.fill(ell(4+a,20,4.2,3.4),'#4A2F1A') for a in(-8,8)];c.restore()
        hoodtop(c,HX,HY,.08,.84*(1+.008*br),6.6,.0,max(0.,1.25*ld-.02));dustprint(c,HX+196,HY+12,-84.,.36)
    for i in range(34): xx=2200*hs(i,11)-140+18*sin(t*.05+i);yy=1300*hs(i,12)-100+12*cos(t*.04+i);r=2.6+4*hs(i,13)**2;c.drawPath(circle(xx,yy,r,r*.8),fillp('#FFFFFF',.55))
    c.restore();nvig(c,.6);return fr.arr()
def d1_nest(t):
    """t: 0..24. That's how they slept, from the ceiling: a ring of monster, and in the ring two bits of lint. Then a crack of light wakes the ring"""
    from dawn import dw
    return dw(nesttop(t,0.,KF(t,[(0,1.02),(17,1.02),(19,.52,'out'),(30,.45)]),11*sin(t*1.6)*(8<=t<15),1.,.10,sin(t*.26)))
def l15_ring(t):
    """t: 0..38. From the ceiling: its back end comes round behind them, in three goes, and the cord shuts the ring. It isn't a trap. It's a bed"""
    go=snap(t,[(0,1.7),(2,1.05),(7,.42),(12,0.)],.07);cl=snap(t,[(0,0.),(17,.45),(20,1.)],.10);ld=snap(t,[(0,.12),(14,.30),(24,.62),(33,.90)],.0);er=snap(t,[(0,.0),(3,-.75),(13,-.35),(20,-.75),(27,.10)],.25)
    return nesttop(t,go,ld,16*sin(t*1.3)*(t<17)+9*math.exp(-max(0,t-20)*.3)*sin(t*1.5)*(t>=20),cl,er,sin(t*.26)*(t>24))
def d8_marble(t):
    """t: 0..27. Every morning he looks into the marble whether his button is on straight. This morning too. In the glass: him, somebody small, and a biscuit that is on straight"""
    import dawn as DA;from props_b import marble,cookiebtn,lintbit
    from morning import den
    cam=(955.,DA.FYM-70,3.1);w=DA.lwz(cam);fr,c,PL=den(t,cam,things=(),cap_=False);DA.asleft(c,w,True);f=DA.denend(fr,cam,t,14)
    fr=Frame('#000000');c=fr.c;c.drawImage(skia.Image.fromarray(cv2.cvtColor(f,cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType),0,0);c.drawPath(topath(np.array([(1010+560*cos(a),985+70*sin(a)) for a in np.linspace(0,2*pi,40,endpoint=False)])),fillp('#1A1017',.55))
    from jump import step as S_
    z=S_(t,[(0,.60),(2,.76),(4,1.02),(6,.98)]);zs=S_(t,[(0,.86),(2,1.16),(4,.84),(6,1.)]);zu=S_(t,[(0,0.),(2,46.),(4,0.)]);on=snap(t,[(0,0.),(20,1.)],.2);v=(t-7)*1.5;rub=7<=t<18;q=(8*cos(v),6*sin(v)) if rub else (0,0);bl=t in(5,6)
    def who():
        c.save();c.translate(975,800-zu);c.scale(1.18*z*(2-zs),1.12*z*zs)
        b=dict(hide='',sx=1.02,sy=.97+.03*on,turn=.25,mouth='o' if t<4 else 'flat' if t<7 else 'smile',m=.5+.5*on,look=(-.05,.25) if t<7 else (-.45,.35) if t<20 else (.0,.1),eye=(.05,.05) if bl else (1.15,1.15) if t<4 else (.86,.84) if rub else (1.,1.),earN=(-.62+.12*on,.6,1.02),earF=(.55-.1*on,.5,1.0),hN=(-88+q[0],-92+q[1],'fist',.3) if rub else (-98,-36,'rest',.2),hF=(112,-40,'rest',-.1),eN=.4 if rub else .8,eF=-.8)
        DA.hero_(c,0,0,1.62,6.,1,t,False,**b);cookiebtn(c,-34*1.62,-104*1.62*(.97+.03*on),24*1.62,.05+.06*sin(v)*rub,5.4,0.,1-.6*min(1,max(0,t-7)/10.))
        if rub: P=Pen(c,5.6);x,y=(-88+q[0])*1.62,(-92+q[1])*1.62;P.shape(ell(x+4,y+4,30,27),FU);[P.line([(x-10+i*13,y-16),(x-8+i*13,y-2)],4.4,(.1,.4)) for i in range(3)]
        c.save();c.translate(-250,34);c.scale(1.5,1.5);mote(c,0,0,1.24,5.,1,seed=2,look=(.7,-.7),eye=(.05,.05) if t in(13,14) else (1.,1.),tuft=(.25,.6,1.),hN=(-28,-22),hF=(30,-22));c.restore();c.restore()
    marble(c,1000,545,455,t,who,10.)
    if t>=20: [dash(c,1000+cos(a)*(500+9*(t-20)),545+sin(a)*(500+9*(t-20)),1000+cos(a)*(560+16*(t-20)),545+sin(a)*(560+16*(t-20)),9,'#F6E3B0') for a in np.linspace(.35,2*pi+.35,11)[:-1]] if t<25 else None
    for i in range(6):                                           # what comes off when one polishes a biscuit
        T=8+1.6*i;u=t-T
        if 0<=u<12: x,y=700+22*i+5*u*(-1)**i,820+9*u+1.1*u*u;y<1030 and Pen(c,4.4).shape(ell(x,y,7+4*hs(i,3),6+4*hs(i,4)),'#C08B4F')
    lens(c,fr,WARM,.35);return fr.arr()
def d9_walk(t):
    """t: 0..44. A very small one with something very large, on the way through a very large hall. We walk behind it, on the floor"""
    from dawn import homecookie
    cam=Cam((420,54,-2150),(-1090,470,-330),1180,2.5);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,left=-1500.,z0=-9000.,rug=False,things=(('lamp',160,-260,1.1),('closet',-1000,-240,1.25)))
    # three careful steps, every one a step: a foot up, a foot down. It tips, and the feet run after it. Then quickly, before it does that again
    n_=min(21,int(t)//2);K=(.4,1.,1.5,2.,2.5,3.,3.,3.,3.1,3.2,3.2)[n_] if n_<11 else 3.2+.58*(n_-10);g=(472./.893**K-300)/1010.;UP=n_%2==0 if n_<6 else n_ in(6,8) if n_<11 else n_%2==1;hop=1. if UP else 0.
    sg=(1 if (n_//2)%2 else -1) if n_<11 else (1 if (n_//2)%2 else -1);tip=(0.,.03,-.04,.05,.12,.26,.52,.66,-.44,-.26,.04)[n_] if n_<11 else (.05 if n_%2 else -.05);ln=(0.,0.,0.,0.,-3.,-6.,-11.,-13.,10.,6.,0.)[n_] if n_<11 else 0.;SDX=(0.,0.,0.,0.,0.,6.,44.,78.,40.,-14.,0.)[n_] if n_<11 else 0.
    # who sits in the gap, with the lights off
    c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#8A8FB0','#07060C')));P=Pen(c,5.)
    for x,y,r in((1252,372,86),(1352,430,74)): P.shape([(x-22,y+r*.8),(x+22,y+r*.8),(x+32,y+r*1.7),(x-32,y+r*1.7)],GU);P.shape(ell(x,y,r,r*1.02),GU);P.shape(ell(x-5,y,r*.80,r*.84),'#8C8798')
    X_=P.shape([(1128,740,0),(1130,640),(1176,560),(1270,516),(1375,520,0),(1375,760,0),(1250,744)],EN);P.shape([(1128,740,0),(1250,744),(1375,760,0),(1375,792,0),(1250,776),(1124,770,0)],END);[P.shape([(x-17,776,0),(x+17,778,0),(x+2,826,0)],'#EBDDBE') for x in(1160,1214,1268,1322,1366)];c.restore();c.save();c.restore()
    X=215-800*g+SDX+(10*sg if UP else 0);Z=-1850+1010*g;blot(c,cam,X,Z,78-14*hop,32)
    with plane(c,floorp(cam)): c.drawPath(topath(np.array([(X-76,-Z-46),(X+64,-Z-26),(X+330,-Z+330),(X+300,-Z+470),(X+180,-Z+500),(X+60,-Z+200)])),fillp('#241318',.30))
    with stand(c,cam,X,Z,Y=17*hop,k=.35,s=1.34):
        c.rotate(6.*sg*hop+ln);c.scale(.95 if UP else 1.05,1.07 if UP else .93);P=Pen(c,3.8);lift=0.
        for q in(-1,1): l=(26 if q==sg else -9)*hop;P.tube([(q*17,-26),(q*22,-14-l*.6),(q*23,-6-l)],(12,11,10),FU,ends=(True,True));P.shape([(q*25-19,3-l),(q*25-15,-11-l),(q*25,-16-l),(q*25+15,-11-l),(q*25+20,2-l),(q*25+10,8-l),(q*25-10,8-l)],LI)
        from above import fuzz
        fuzz(P,0,-62,57,50,12,3,(1,4,7,9),FU,.12);[P.line(L,3.4,(.4,.5)) for L in([(-30,-78),(-22,-74),(-21,-64)],[(22,-86),(30,-82),(31,-72)],[(-4,-48),(4,-44),(5,-35)])];P.shape(ell(3,-30,11,9),LI,3.);c.save();c.translate(4*sg*hop+60*tip,-168-3*hop);c.rotate(4*sg*hop+math.degrees(tip));c.scale(-.84,.84);homecookie(c,0,0,0.,sh=False,hole=True);c.restore();j=6*sg*hop
        P.shape([(-15,-90),(-20+j*.5,-122),(-8+j,-150),(24+1.6*j,-176,0),(14+j,-142),(17+j*.5,-112),(16,-90)],FU);P.line([(-2,-100),(-3+j*.5,-122),(6+j,-144)],3.,(.4,.6))
        for q in(-1,1): hy_=-128+q*46*tip;hx_=q*50+30*tip;P.tube([(q*46,-46),(q*70+14*tip,-84+q*20*tip),(hx_+2*q,hy_+2)],(16,15,14),FU,ends=(True,True));P.shape(ell(hx_,hy_,12,11),FU)
    lens(c,fr,WARM,.62);return fr.arr()
def f4_glasses(t):
    """t: 0..20. What one sees with them on. To the right: nothing. To the left: oh. That's what they look like, then"""
    from shots3 import front
    u=snap(t,[(0,0.),(8,1.)],.06);br=.5+.5*sin(t*.2);cam=Cam((1650,250,-1640),(1960-1130*u,300-10*u,-560-740*u),1000,1.5);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,left=-1500.);op=.40+.10*br;s_=1.30;h=70+250*op;y=-(h+142)*s_;X,Z=760.,-1370.
    if t>=7:
        blot(c,cam,X-40,Z,520,220,'#0C0B14',.55)
        with stand(c,cam,X-420,Z+170,k=.3,tint=NT): vac(c,0,0,1.7,4.6,1,nohead=True,bag=.7+.4*br,pole=.1,plug=False,tail=[(-420,-420),(-560,-160),(-900,-30),(-1300,-16)])
        with stand(c,cam,X,Z,k=.4,tint=NT): front(c,0,y,s_,op=op,sw=0.,lid=1.02,look=(0,0),pup=1.,snarl=0.,roll=t*.004)
    f=fr.arr();sm=0 if t not in(8,9) else 90
    if sm: f=cv2.blur(f,(sm*2+1,1))
    d=24+3*sin(t*.5);M=lambda dx:np.float32([[1,0,dx],[0,1,0]]);two=cv2.addWeighted(cv2.warpAffine(f,M(-d),(1920,1080),borderMode=cv2.BORDER_REFLECT),.5,cv2.warpAffine(f,M(d),(1920,1080),borderMode=cv2.BORDER_REFLECT),.5,0);out=cv2.addWeighted(two,.80,np.zeros_like(two),0,0)
    j=(0,14,-6,3)[t-8] if 8<=t<12 else 0;z=1.55+.55*snap(t,[(0,0.),(11,1.)],.15);R=392
    for cx,ox in((512+j,960-105),(1408+j,960+105)):
        cy=560+j*.4;S=np.float32([[z,0,cx-ox*z],[0,z,cy-575*z]]);g=cv2.warpAffine(f,S,(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);m=np.zeros((1080,1920),np.uint8);cv2.ellipse(m,((float(cx),float(cy)),(2.*R,1.92*R),0),255,-1,cv2.LINE_AA);m3=cv2.merge([m]*3);out=cv2.add(cv2.multiply(g,m3,scale=1/255.),cv2.multiply(out,255-m3,scale=1/255.))
    fr=Frame('#000000');c=fr.c;c.drawImage(skia.Image.fromarray(cv2.cvtColor(out,cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType),0,0)
    with nlayer(c):
        P=Pen(c,8.)
        for cx in(512+j,1408+j):
            cy=560+j*.4;E=ellp(cx,cy,R+10,R*.96+10,40);P.stroke(cr(E,True),62.,True,col=INK);P.stroke(cr(E,True),46.,True,col='#B0763C');P.stroke(cr(ellp(cx-5,cy-7,R+16,R*.96+16,40),True),12.,True,col='#CF9556')
            c.drawPath(topath(np.array([(cx-250,cy-170),(cx-130,cy-290),(cx-86,cy-262),(cx-214,cy-134)])),fillp('#DCE8F2',.30));c.drawPath(topath(np.array([(cx-206,cy-104),(cx-52,cy-250),(cx-30,cy-234),(cx-188,cy-84)])),fillp('#DCE8F2',.30))
        Q=cr([(512+j+R*.98,500),(960+j,424),(1408+j-R*.98,500)],False,10);P.stroke(Q,62.,False,col=INK);P.stroke(Q,46.,False,col='#B0763C')
        for a,b in(((100+j,500),(-60,470)),((1820+j,500),(1980,470))): P.stroke(np.array([a,b],float),62.,False,col=INK);P.stroke(np.array([a,b],float),46.,False,col='#B0763C')
    nvig(c,.75);return fr.arr()
def f6_cheek(t):
    """t: 0..34. From between the teeth. The last bit of thread, an empty place in his cheek, and nobody else there who could go"""
    cam=Cam((1010,140,-1980),(1590,335,-1240),1300,-2.5);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam);X,Z=1520.,-1420.;blot(c,cam,X,Z,190,74,'#0C0B14',.5);br=sin(t*.22)
    H=snap(t,[(0,(66,-60)),(2,(104,-172)),(14,(116,-140)),(17,(112,-44))],.12);N=snap(t,[(0,(-96,-40)),(19,(-44,-96))],.14);e=snap(t,[(0,(-.42,.36)),(3,(-.30,.26)),(14,(-.62,.58)),(20,(-1.25,1.20)),(29,(-.9,.85))],.2);bl=t in(12,13,25,26)
    lk=(.02,-.05) if t<2 else (.80,-.05) if t<14 else (.62,.70) if t<19 else (-.80,.50) if t<27 else (-.42,-.60)
    with stand(c,cam,X,Z,k=.4,tint=NT):
        fluff(c,0,0,1.78,5.4,1,seed=1,**dict(btn=0,hide='c',sx=.66,sy=.99-.05*snap(t,[(0,0.),(20,1.)],.3),turn=.05,mouth='flat',m=.8,look=lk,eye=(.05,.05) if bl else (1.08,1.08),pup=1. if t<27 else .72,browa=(-.30,.30) if t>=19 else (0,0),brow=(.03,.03) if t>=19 else (0,0),earN=(e[0]+.03*br,.7,1.02),earF=(e[1]+.03*br,.7,1.02),hF=(H[0],H[1],'fist' if t<14 else 'open' if t<18 else 'rest',.2),hN=(N[0],N[1],'flat' if t>=19 else 'rest',.35),eN=.9 if t>=19 else .8,eF=-.8,thread=t*.09))
        P=Pen(c,3.4);k=1.78;gx,gy=(H[0]*.80+4)*k*1.0,(H[1]+14)*k
        if t<14: L=[(gx,gy),(gx-9,gy+34),(gx+6,gy+66),(gx-6+7*sin(t*.5),gy+104)]
        else: v=min(1.,(t-14)/9.);gy=-128*k*(1-v)-8*v;gx=70*k+12*sin(t*.9);L=[(gx,gy),(gx-24,gy+10-30*(1-v)),(gx+12,gy+18-20*(1-v)),(gx-14,gy+24)] 
        P.stroke(cr(L,False),9.,False,col=INK);P.stroke(cr(L,False),4.8,False,col='#D9AE57')
    with nlayer(c):
        P=Pen(c,7.);b=6*sin(t*.12);P.shape([(-60,-60,0),(1980,-60,0),(1980,70),(1500,16),(960,-4),(420,16),(-60,70)],END)
        for i in range(8): x=20+i*270;h=250+66*(i%2)-150*math.exp(-((x-960)/420.)**2)+b;P.shape([(x-88,-6,0),(x+88,-6,0),(x+56,h*.66),(x+4,h,0),(x-52,h*.62)],CREAM)
        teethrow(c,1140-b,.80,8,-60,285)
    lens(c,fr,NIGHT,.72);return fr.arr()
def l3_sword(t):
    """t: 0..20. What it sees: somebody very small, with one of his own ears for a sword. And it points at us"""
    import light as LI_
    u=snap(t,[(0,0.),(2,1.)],.22);tr=(1 if t%4<2 else -1)*(t>5);cam=Cam((1330,300,-2140),(1610,190,-1290),1210,-5);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True)
    lostreal(c,cam,[('knight',2010,-900,1.),('reel',2330,-960,1.),('die',2250,-1330,1.),('coin',1950,-1500,1.),('coin',1250,-1180,1.),('domino',1180,-900,1.)])
    X,Z=1625.,-1330.;blot(c,cam,X,Z,230,90,'#4A4460',.55);pk=snap(t,[(0,0.),(9,1.)],.25)
    with stand(c,cam,X+215+75*pk,Z+90,k=.4,tint=NT): mote(c,0,0,1.75,4.8,1,seed=2,look=(-.6,-.5),eye=(1.2,1.2),tuft=(.1+.1*pk,.4,1.15),hN=(-30,-40),hF=(30,-24),lean=-.16*pk)
    with stand(c,cam,X,Z,k=.4,tint=NT):
        fluff(c,2*tr,0,1.72,5.2,1,seed=(t//4)%3,**dict(btn=0,hide='ce',over='n',turn=-.06,sx=1.06,sy=.90+.05*(1-u),lean=.10*u,mouth='grit',m=1.,look=(-.08,.12),eye=(1.18,1.18) if t not in(12,13) else (.05,.05),pup=.55,brow=(.28,.28),browa=(-.42,.42),earF=(.50+.25*u,-.5,1.06),earN=(-.5,0,1.),hN=(-6,-104,'fist',0.),hF=(150,-30,'flat',.2),eN=.4,eF=-.3,fN=(-92,2,-.25),fF=(96,2,.25)))
        LI_.snowcap(c,6,-206*1.72*.90,1.9,.02*tr,5.)
    # the sword. It is an ear; one can see that it is soft
    F=cam.p(X-190,150,Z-70);F=(F[0]+2*tr,F[1]);T=(F[0]+(300-F[0])*u-60*(1-u),F[1]+(800-F[1])*u-300*(1-u)+7*tr);bend=26*sin(t*1.45)*(t>4)
    d=np.array([T[0]-F[0],T[1]-F[1]],float);L=max(1.,np.hypot(*d));d/=L;n_=np.array([-d[1],d[0]]);A=lambda a,w,b=0.:tuple(np.array(F)+d*L*a+n_*(w+b*bend))
    k=1.9*u;S=[A(-.05,-16),A(.10,-40-10*k),A(.36,-84-50*k,.3),A(.66,-104-96*k,.7),A(.90,-66-80*k,1.),(*A(1.10,6,1.5),0),A(.90,66+80*k,1.),A(.66,104+96*k,.7),A(.36,84+50*k,.3),A(.10,40+10*k),A(-.05,16)]
    c.saveLayer(None,skia.Paint(ColorFilter=NT));P=Pen(c,8.);P.shape(S,FU);P.fill([A(.14,-8),A(.38,-40-30*k,.3),A(.66,-54-58*k,.7),A(.86,-30-40*k,1.),(*A(.99,6,1.35),0),A(.86,34+40*k,1.),A(.66,58+58*k,.7),A(.38,42+30*k,.3),A(.14,10)],FUD);P.line([A(.12,0),A(.40,4,.3),A(.78,6,.9)],6.,(.1,.6))
    from fluff2 import hand
    Sh=cam.p(X-90,175,Z-30);P=Pen(c,6.4);P.tube([Sh,((Sh[0]+F[0])/2-10,(Sh[1]+F[1])/2+40),F],(50,58,62),FU,ends=(False,False));hand(P,F[0],F[1],-1.2,'fist',1,2.5,FU);c.restore()
    if t in(2,3): [dash(c,F[0]+(T[0]-F[0])*.2+n_[0]*q,F[1]+(T[1]-F[1])*.2+n_[1]*q,T[0]+n_[0]*q*1.8,T[1]+n_[1]*q*1.8,9,'#E6E1F0',.7) for q in(-210,-130,150,230)]
    with nlayer(c): c.drawPath(topath(np.array([(0,0),(1920,0),(1920,1080),(0,1080)],float)),fillp('#0B0A1C',.16))
    falling(c,t,22,37,.6);lens(c,fr,NIGHT,.75);return fr.arr()
def l9_peek(t):
    """t: 0..24. Through a crack, from where the lint lies: a hand like a house, and it holds something small up to the light"""
    import light as LI_,human as HU
    cam=Cam((1500,40,-1760),(1760,900,-760),1120,4);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=False,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.)))
    f=LI_.lit_(fr.arr(),[np.array([(-60,-60),(1980,-60),(1980,1140),(-60,1140)])],[],1.,[])
    v=snap(t,[(0,0.),(3,.45),(10,1.)],.10);S=2.75-.70*v;x,y=940+40*v,760-250*v;tw=.10*snap(t,[(0,0.),(13,1.),(18,-.4)],.25)
    def him(c):
        c.save();c.translate(x,y);c.rotate(math.degrees(tw)+8);c.translate(-x,-y)
        HU.rub(c,x,y,S,0.,5.6,obj=lambda:(c.save(),c.translate(x+4*S,y-3*S),c.rotate(-20+30*v),LI_.ring(c,0,0,1.75*S,0.,5.6,False),LI_.ring(c,0,0,1.75*S,0.,5.6,True),c.restore()));c.restore()
    fr=LI_.over(f,(960,540,1.),him);f=fr.arr();fr=Frame('#000000');c=fr.c;c.drawImage(skia.Image.fromarray(cv2.cvtColor(f,cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType),0,0)
    if 14<=t<20:
        q=(t-14)/6.;r=150*sin(pi*q);X=x+30*S;Y=y-34*S;c.drawPath(topath(np.array([(X+cos(a)*(r if i%2==0 else r*.16),Y+sin(a)*(r if i%2==0 else r*.16)) for i,a in enumerate(np.linspace(-pi/2,1.5*pi,9)[:-1])])),fillp('#FFF8E4'))
    # his lids, from inside: fur, and what grows on it
    o=snap(t,[(0,0.),(1,.72),(9,1.),(22,.45),(23,0.)],.05);bk=.35 if t in(11,12) else 0;o=max(0.,o-bk);W=np.linspace(-80,2000,34);j=3*sin(t*.6)
    for up in(1,0):
        base=[(x_,(540-(470*o)*(1-((x_-960)/1250.)**2)+j) if up else (540+(395*o)*(1-((x_-960)/1200.)**2)+j)) for x_ in W];L=[]
        for i,(x_,y_) in enumerate(base): h_=hs(i,3 if up else 5);k=(4+60*h_**2)*(1 if up else -1);L+=[(x_,y_),(x_+14+22*hs(i,6),y_+k,0)] if h_>.28 else [(x_,y_)]
        L+=[(2100,-200 if up else 1300,0),(-200,-200 if up else 1300,0)];P=Pen(c,8.);P.shape(L,'#6B5570' if up else '#7A6480')
        for i in range(9): a=100+i*215;y0=(540-(470*o)*(1-((a-960)/1250.)**2)) if up else (540+(395*o)*(1-((a-960)/1200.)**2));d=-1 if up else 1;P.line([(a,y0+d*60),(a+26,y0+d*(86+30*hs(i,8))),(a+18,y0+d*(130+30*hs(i,9)))],7.,(.2,.5),'#4C3A54')
    nvig(c,.5);return fr.arr()
def c10_theft(t):
    """t: 0..26. The camera still lies beside the button. His fingers are on it. The air wants it too. It slides, it slips off, it looks back once; and then the mouth is shut"""
    import chase as CH
    from fluff2 import hand
    SH=23;q=9*math.exp(-(t-SH)*.5) if t>=SH else 0;cam=Cam((2660,62,-2130),(3330,250,-1050),1160,3);fr=Frame(WARM.deep);c=fr.c;c.save();c.translate(q*cos(t*2.6),q*sin(t*2.1));room(c,cam,WARM)
    X,Z=3312.,-1330.;blot(c,cam,X,Z,190,70);out=t>=11;sl=snap(t,[(0,0.),(2,.18),(5,.42),(8,.72),(11,1.)],.18);tr=3*sin(t*2.7)*(t<23)
    with stand(c,cam,X-26*sl*(not out)+20*(12<=t),Z,k=.4): fluff(c,0,0,1.62,5.,-1,seed=(t//3)%3,**dict(btn=0,mouth='flat' if t<2 else 'grit' if t<11 else 'o',m=.7,look=(.75,.55) if t<2 else (.80,.75) if t<11 else (.90,.10) if t<18 else (.92,-.35) if t<24 else (.85,-.45),eye=(1.1,1.1) if t<11 else (1.28,1.28),pup=.75 if t<2 else .55 if t<11 else .34,sy=.70-.05*sl*(not out),sx=1.10+.08*sl*(not out),lean=.06+.12*sl*(not out)-.10*(out),bend=.10,earN=(-1.15,-.2,1.) if t<2 else (.10+.12*sin(t*2.1),.5,1.08) if t<SH else (-.55,.1,1.1),earF=(.65,-.2,1.) if t<2 else (.55+.12*sin(t*2.3),.5,1.08) if t<SH else (.55,.1,1.1),over='n',hN=(-8,-90,'fist',.2),hF=(60,-70,'fist',.1),eN=.5,eF=.35,fN=(-46,0,0.),fF=(40,-3,0.),turn=.8,nod=.05))
    # its mouth, in at the upper left
    op=snap(t,[(0,.10),(1,.80)],.06) if t<SH-1 else .42 if t<SH else 0.;gx,gy=-190+(10*sin(t*2.4)*(t<SH)),150+(46*(t>=SH)*math.exp(-(t-SH)*.4) if t>=SH else 0);K=2.55
    c.save();c.translate(gx,gy);c.scale(K,K);HEADS['34'](Pen(c,6.4/K,None,1),{**VB,'lid':(.16,.16),'lida':(.12,.12),'look':(.75,.8),'jaw':max(0.,op),'snarl':.6*(t<SH),'roll':t*.03},0,0,.06-.05*(t>=SH));c.restore()
    MX_,MY_=300.,330.                                             # where it goes in
    if 1<=t<SH-1:                                                # the air
        for i in range(16):
            u=((t*.12+hs(i,71))%1);x0,y0=1500+500*hs(i,72),500+520*hs(i,73);v=u**1.4;x,y=x0+(MX_-x0)*v,y0+(MY_-y0)*v-90*sin(pi*v);v2=max(0.,v-.13);x2,y2=x0+(MX_-x0)*v2,y0+(MY_-y0)*v2-90*sin(pi*v2);dash(c,x2,y2,x,y,3.+4*v,'#FFF1D2',.75*sin(pi*min(1,u*1.1)))
        for i in range(5): u=((t*.10+hs(i,81))%1);x0,y0=1250+350*hs(i,82),700+260*hs(i,83);x,y=x0+(MX_-x0)*u**1.4,y0+(MY_-y0)*u**1.4;Pen(c,3.6).shape([(x+cos(b_+i)*(15-8*u)*(1+.3*sin(b_*3)),y+sin(b_+i)*(13-7*u)) for b_ in np.linspace(0,2*pi,9)[:-1]],FU)
    A=cam.p(X-150,96,Z);bx,by=742-150*sl,868.
    if not out:                                                  # under his fingertips
        tilt=.27+.05*sl;c.save();c.translate(bx+tr,by);c.rotate(-3-7*sl);bigbutton(c,0,0,250-10*sl,tilt,.5);c.restore()
        [dash(c,bx+250+30*i,by+40+16*i,bx+330+50*i*(1+sl),by+46+18*i,6,'#4A2B22',.8) for i in range(2) if t>=3];B=(bx+205+tr,by-34);nearpaw(c,A,B,1.0,.75+.15*sl,w=6.2,bend=(20-30*sl,18-40*sl),dr=2.72)
    else:
        u=t-11
        if t<18: hx,hy=[(600,760),(640,640),(655,612),(668,604),(650,616),(662,606),(655,612)][min(6,u)];r=(205,190,182,182,182,182,182)[min(6,u)];CH.button3(c,hx+4*sin(t*2.9),hy+4*cos(t*2.3),r,pi/2+.10*sin(t*2.6),(.9,1.25,1.05,1.32,1.12,1.28,1.18)[min(6,u)],.25*sin(t*1.9),7.4)
        elif t<21:                                               # and gone, long as a noodle
            k=(t-18)/2.;hx,hy=655+(MX_-655)*k,560+(MY_-560)*k;L=(1.0,1.9,1.5)[t-18];r=(180,120,70)[t-18];c.save();c.translate(hx,hy);c.rotate(math.degrees(atan2(MY_-560,MX_-655)));c.scale(L,1/L**.6);CH.button3(c,0,r*.7,r,pi/2,1.15,.3,7.);c.restore();[dash(c,hx+90+110*k+i*10,hy+80+90*i,560+60*i,640+80*i,9,'#FFF1D2',.8) for i in(-1,0,1)]
        P=Pen(c,6.2);cl=snap(t,[(11,0.),(12,1.)],.2);B=(A[0]-150-70*(t<13)+30*(t>=SH),A[1]+44);P.tube([A,((A[0]+B[0])/2,(A[1]+B[1])/2+34),B],(34,46,60),FU,ends=(False,False))
        hand(P,B[0],B[1],-1.35,'fist' if t<SH+1 else 'open',1,2.5,FU)
        if t in(12,13,14): [dash(c,B[0]-60+cos(a)*70,B[1]+sin(a)*70,B[0]-60+cos(a)*(110+16*(t-12)),B[1]+sin(a)*(110+16*(t-12)),7,'#FFF1D2',.9) for a in(2.4,3.14,3.9)]
    if t>=SH: [dash(c,430+cos(a)*(250+40*(t-SH)),330+sin(a)*(180+30*(t-SH)),430+cos(a)*(340+60*(t-SH)),330+sin(a)*(250+46*(t-SH)),9,'#FFF1D2',.9) for a in(-.2,.35,.9,1.45)] if t<SH+4 else None
    c.restore();lens(c,fr,WARM,.6);return fr.arr()
def f5_in(t):
    """t: 0..10. In up to the ears. Nothing moves. He takes a look round, with his eyes only"""
    from escape import tongueduck,behindteeth
    from fishing import hook
    fr=Frame('#000000');c=fr.c;j=(16,-9,5,-2)[t-2] if 2<=t<6 else 0;c.save();c.translate(960+j,540+j*.5);c.scale(1.12,1.12);c.translate(-900,-570)
    def out(): c.drawPath(topath(np.array([(560,880),(1990,850),(1990,1240),(560,1240)])),fillp('#5F6E8B'))
    behindteeth(c,t,0,1.12+.03*(t>=2),(1100.,0.),out);tongueduck(c)
    if t<2: X,Y=((1720,700),(1210,730))[t];sx_=(1.7,1.5)[t]
    else: X,Y,sx_=1050.,800.,(.80,1.12,.97,1.,1.)[min(4,t-2)]
    lk=(.9,.05) if t<4 else (.85,-.55) if t<7 else (.15,.10);bl=t==6;s_=1.9
    with nlayer(c):
        c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#CDCBD8','#04060E')));c.save();c.translate(X,Y);c.rotate(14.);c.scale(sx_,1/sx_**.5);c.translate(0,150)
        fluff(c,0,0,s_,5.4/1.0,-1,seed=1,**dict(btn=0,hide='ck',sx=.92,sy=.92,mouth='scream' if t<2 else 'grit' if t<5 else 'flat',m=.9,look=lk,eye=(.05,.05) if bl else (1.28,1.28),pup=.42,earN=(1.35,.4,1.08),earF=(1.65,.3,1.08),hN=(-6,-100,'fist',.2),hF=(170,-150+(4*sin(t*2.4) if t<5 else 0),'open',0.),eN=.3,eF=-.3,over='nF',fN=(-120,-70,1.2),fF=(-100,-40,1.2),turn=.9));c.restore();c.restore()
        if t<2: [dash(c,X+180+60*i,Y-160+110*i,X+620+80*i,Y-150+110*i,10,'#C9D3EA',.7) for i in range(4)]
    # the fence stands in front of him again
    with nlayer(c):
        P=Pen(c,5.6)
        for i in range(4): x=1010+i*150;h=150+36*(i%2);P.shape([(x-52,1130,0),(x+52,1130,0),(x+34,1130-h*.8-40),(x+3,1130-h-60,0),(x-30,1130-h*.78-40)],CREAM)
    c.restore();nvig(c,.72);return fr.arr()
def e5_out(t):
    """t: 0..30. From outside, at night: its closed mouth, from very near. Something in there would like to come out"""
    from fluff2 import hand
    fr=Frame('#000000');c=fr.c;c.drawColor(C('#160A14'));N=lambda a:max(0.,1-abs(t-a)/2.)
    # what one sees between the teeth. Three goes, each one different: a hand, both hands, the whole face
    fc=snap(t,[(0,0.),(7,1.),(20,.35),(24,0.)],.16);pr=(3*(1 if t%2 else -1)) if 8<=t<17 else 0.;sq=.06*sin(t*2.7)*(8<=t<17)
    with nlayer(c):
        c.drawPath(topath(cr([(-60,830),(400,770),(960,750),(1520,770),(1980,830)],False).tolist()+[(1980,1200),(-60,1200)]),fillp('#7A2A36'))
        if fc>.02:
            c.save();c.translate(960+pr,1560-420*fc);c.scale(4.1*(1+sq),4.1*(1-sq))
            fluff(c,0,0,1.,5.6/4.1,1,seed=1,**dict(btn=0,hide='ck',turn=0.,sx=1.02,sy=1.,mouth='grit' if t<17 else 'flat',m=.9,look=(0,0) if t<17 else (-.85,.0) if t<19 else (.85,.0) if t<21 else (0.,.1),eye=(.05,.05) if 8<=t<14 else (1.08,1.08),pup=.6,browa=(.35,-.35) if t<17 else (-.3,.3),brow=(.02,.02),earN=(-.9,.2,1.),earF=(.9,.2,1.),hN=(-10,-90,'fist',0.),hF=(10,-90,'fist',0.),over='n'));c.restore()
        P=Pen(c,8.);k=1+.02*N(8)
        # the fence
        for i in range(9): x=-20+i*245;h=560+70*(i%2);P.shape([(x-128,60,0),(x+128,60,0),(x+104,h*.55),(x+66,h*.86),(x+6,h+30,0),(x-58,h*.86),(x-100,h*.55)],mix('#B9B2AA','#EBDDBE',.75));P.line([(x+60,160),(x+52,h*.5)],5.,(.3,.5),'#A79C8E')
        for i in range(9): x=100+i*245;h=480+60*((i+1)%2);y0=1080;P.shape([(x-124,y0,0),(x+124,y0,0),(x+98,y0-h*.52),(x+54,y0-h*.84),(x+2,y0-h-26,0),(x-52,y0-h*.84),(x-96,y0-h*.52)],mix('#A79F98','#DCCFB2',.75));P.line([(x+54,y0-60),(x+46,y0-h*.45)],5.,(.3,.5),'#998E82')
        P.shape([(-80,-80,0),(2000,-80,0),(2000,250),(1500,176),(960,150),(420,176),(-80,250)],EN);P.clip(P.shape([(-80,120,0),(-80,250),(420,176),(960,150),(1500,176),(2000,250),(2000,120)],END,line=False) if 0 else topath(np.array([(-80,250),(420,176),(960,150),(1500,176),(2000,250),(2000,170),(1500,96),(960,70),(420,96),(-80,170)])),lambda:c.drawColor(C(END))) if 0 else P.shape([(-80,166,0),(420,92),(960,66),(1500,92),(2000,166,0),(2000,250,0),(1500,176),(960,150),(420,176),(-80,250,0)],END)
        P.shape([(-80,1200,0),(-80,960),(420,1010),(960,1026),(1500,1010),(2000,960),(2000,1200,0)],RU)
        # fingers round the teeth
        g1=snap(t,[(0,0.),(2,1.),(21,1.),(24,.0)],.2);g2=snap(t,[(0,0.),(5,1.),(20,1.),(23,.0)],.2);dn=max(0,t-17)*9.
        for sg,g,x0,y0_ in((-1,g1,690,560),(1,g2,1232,590)):
            if g>.05:
                for j in range(4): y=y0_+j*52+dn+pr*sg*.7;L=(96-10*abs(j-1.3))*min(1.15,g);P.shape([(x0-sg*56,y-24,0),(x0+sg*(L*.2),y-28),(x0+sg*(L*.8),y-22),(x0+sg*L,y),(x0+sg*(L*.8),y+22),(x0+sg*(L*.2),y+26),(x0-sg*56,y+24,0)],FU)
        # the nose comes through
        if fc>.8: nz=(960+pr,668+(1-fc)*420);P.shape(ell(nz[0],nz[1],66*(1+sq),44),'#4A3A55');P.fill(ell(nz[0]-20,nz[1]-14,18,8),'#8A78A0')
        if 8<=t<16: [dash(c,960+sg*(330+16*(t%3)),600+q*70,960+sg*(410+30*(t%3)),590+q*92,8,'#E6E1F0',.8) for sg in(-1,1) for q in(-1,0,1)]
    c.drawPath(topath(np.array([(1240,-60),(1720,-60),(1250,1140),(770,1140)])),fillp('#C9D3EA',.13));nvig(c,.7);return fr.arr()
def e5_duck(t):
    """t: 0..26. On the tongue, right beside the duck. It squeaks. Behind it somebody has an idea, and one can watch it arrive"""
    from fx2 import duck
    fr=Frame('#000000');c=fr.c;c.drawColor(C('#2A1020'));S=(10,18);sq=max([0]+[(.55,1.,.45,-.25,.08)[t-q] for q in S if 0<=t-q<5])
    if 1:
        P=Pen(c,6.)
        # the fence behind them, from below
        c.drawPath(topath(np.array([(-60,-60),(1980,-60),(1980,900),(-60,900)])),fillp('#8FA6C8'))
        for i in range(8): x=-60+i*300;P.shape([(x-150,-90,0),(x+150,-90,0),(x+116,250),(x+16,470+50*(i%2),0),(x-104,250)],'#C6BBB4')
        for i in range(8): x=90+i*300;P.shape([(x-150,900,0),(x+150,900,0),(x+112,560),(x+6,330+50*(i%2),0),(x-108,560)],'#A89C9A')
        T=cr([(-60,800),(420,742),(960,730),(1500,752),(1980,820)],False);P.shape([tuple(q) for q in T]+[(1980,1200,0),(-60,1200,0)],'#8E2B38');P.fill([tuple(q) for q in T]+[(q[0]-20,q[1]+40) for q in T[::-1]],'#B4434C');[P.stroke(cr([(-120+i*300,1130),(-40+i*290,960),(70+i*270,860),(180+i*250,780)],False),11.,False,(.1,.2),col='#D9C49A') for i in range(8)]
        # him, above them. looks; looks again; and then the ears go up
        id_=snap(t,[(0,0.),(19,.45),(21,1.)],.16);lk=(-.35,.85) if t<11 else (-.35,.85) if t<14 else (.0,-.55) if t<19 else (-.25,.55);bl=t in(5,16)
        c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#CDB9CC','#0C0508')));c.save();c.translate(1240,1010-26*id_);c.rotate(-5);c.scale(3.1,3.1)
        fluff(c,0,0,1.,5.8/3.1,-1,seed=1,**dict(btn=0,hide='ck',sx=.72,sy=.96+.06*id_,turn=.35,mouth='flat' if t<11 else 'o' if t<20 else 'smile',m=.6+.4*id_,look=(-lk[0]*-1,lk[1]) if 0 else (lk[0]*-1,lk[1]),eye=(.05,.05) if bl else (1.+.22*(id_>.5),)*2,pup=1. if t<20 else .8,earN=snap(t,[(0,(-.62,.7,1.)),(10,(-.35,.2,1.06)),(14,(-.62,.7,1.)),(21,(-.12,-.05,1.14))],.3),earF=snap(t,[(0,(.50,.7,1.)),(10,(.25,.2,1.06)),(14,(.50,.7,1.)),(21,(.14,-.05,1.14))],.3),hN=(-98,-36,'rest',.2),hF=(120,-40,'rest',-.1),eN=.8,eF=-.8,thread=t*.09));c.restore();c.restore()
        # Button, and the duck, as large as he is
        c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#CDB9CC','#0C0508')));mote(c,330,1000,4.4,6.,1,seed=2,eye=(1.25,1.25) if sq>.3 else (1.,1.) if t not in(7,) else (.05,.05),look=(.55,.35) if t<21 else (.75,-.45),tuft=(.15-.25*max(0,sq),.4,1.1+.10*max(0,sq)),hN=(-30,-24),hF=(56,-40+10*max(0,sq)),lean=.05)
        k=1-.40*sq;c.save();c.translate(690,1010);c.scale(2.7*(1+.18*sq),2.7*k);duck(c,0,-62,1.05,0,1.);c.restore()
        P=Pen(c,6.);y_=1010-250*k*.98;[P.shape([(560+q*44,y_-14,0),(590+q*44,y_-24),(618+q*44,y_-4),(612+q*44,y_+20),(580+q*44,y_+26),(556+q*44,y_+12,0)],FU) for q in(0,1)];c.restore()
    if sq>.4: [dash(c,740+cos(a)*300,800+sin(a)*250,740+cos(a)*(390+30*sq),800+sin(a)*(330+30*sq),11,'#F6E3A8') for a in(-2.3,-1.85,-1.4,-.95,-.5)]
    if t>=21: [dash(c,1180+cos(a)*420,470+sin(a)*330,1180+cos(a)*(500+18*(t-21)),470+sin(a)*(400+18*(t-21)),10,'#F6E3A8',.9) for a in(-2.6,-2.2,-.9,-.5)] if t<26 else None
    nvig(c,.72);return fr.arr()
def d8_hole(t):
    """t: 0..28. From behind the biscuit, where the light comes from. Somebody works at it from the other side. Three tugs, and there's a window"""
    import dawn as DA;from morning import den
    from fx2 import cookie
    cam=(1235.,DA.FYM-120,3.0);fr,c,PL=den(t,cam,things=(),cap_=False);f=DA.denend(fr,cam,t,10);f=cv2.convertScaleAbs(f,alpha=.62)
    fr=Frame('#000000');c=fr.c;c.drawImage(skia.Image.fromarray(cv2.cvtColor(f,cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType),0,0);T=(4,11,18);O=21;out=t>=O
    tg=0.
    for i,q in enumerate(T):
        if 0<=t-q<4 and not out: tg=(.5,1.,.7,.2)[t-q]*(.6,.8,1.2)[i]
    CX,CY,K=850.-14*tg,452.+6*tg,6.5;a=-.10-.03*tg+(.05*math.exp(-(t-O)*.35)*cos((t-O)*1.5) if out else 0);R=82*K;hx,hy,hr=CX+39*K,CY+31*K,27.5*K
    c.save();c.translate(CX,CY);c.rotate(math.degrees(a)+0.);c.translate(-CX,-CY);n=22;H=[(hx+(hr+9*sin(i*2.3))*cos(v),hy+(hr+9*sin(i*3.1))*sin(v)) for i,v in enumerate(np.linspace(0,2*pi,n,endpoint=False))];HP=topath(np.array(H))
    # whoever is on the other side
    if out:
        c.save();c.clipPath(HP,doAntiAlias=True);c.drawColor(C('#C98A5A'));c.drawPath(topath(np.array([(hx-260,hy+40),(hx+260,hy-60),(hx+260,hy+10),(hx-260,hy+120)])),fillp('#8A5A52'));c.drawPath(topath(np.array([(hx-260,hy+170),(hx+260,hy+50),(hx+260,hy+110),(hx-260,hy+240)])),fillp('#8A5A52'))
        u=t-O
        if u<2: r=(.75,.45,.3)[u];X,Y=hx-(0,60,96)[u],hy+(20,40,52)[u];c.save();c.translate(X,Y+60*r);c.rotate((20,120,250)[u]);mote(c,0,40*r*2,1.9*r*2,5.,1,seed=2,eye=(1.2,1.2),look=(0,0),tuft=(-.4,.4,1.1),hN=(-40,-60),hF=(44,-60));c.restore()
        else: v=snap(t,[(O+1,0.),(O+2,1.)],.16);X,Y=hx+4,hy+600-318*v;c.save();c.translate(X,Y);mote(c,0,0,5.6,6.,1,seed=2,eye=(1.25,1.25) if t!=O+5 else (.05,.05),look=(-.1,-.05),tuft=(.1,.4,1.1),hN=(-30,-24),hF=(30,-24));c.restore()
        c.restore();c.save();c.clipPath(HP,skia.ClipOp.kDifference,True)
    cookie(c,CX,CY,R,0.,0,w=9.);D=topath(np.array([(CX+R*cos(v),CY+R*sin(v)) for v in np.linspace(0,2*pi,60)]));c.save();c.clipPath(D,doAntiAlias=True);c.drawPath(D,fillp('#3A1C18',.34));c.drawPath(topath(np.array([(CX-R*1.1,CY-R),(CX-R*.30,CY-R),(CX-R*.72,CY+R),(CX-R*1.1,CY+R)])),fillp('#F0C27A',.30));c.restore()
    out and c.restore()
    P=Pen(c,7.)
    if not out:                                                  # it gives, a little more each time
        n_=sum(t>=q for q in T);dx,dy=-20*tg,8*tg
        if n_: P.stroke(cr(H,True,4)[:int((.34,.68,1.)[n_-1]*88)],9.+5*(tg>.6),False,(.1,.2))
        for i in range(n_*3): v=i*2.2+.7;p0=(hx+hr*cos(v),hy+hr*sin(v));P.line([p0,(p0[0]+(26+14*hs(i,4))*cos(v+.3),p0[1]+(26+14*hs(i,4))*sin(v+.3)),(p0[0]+(58+30*hs(i,5))*cos(v),p0[1]+(58+30*hs(i,5))*sin(v))],6.,(.0,.6))
        if tg>.3: [P.shape(ell(hx+q[0]+dx,hy+q[1]+dy,17,15),FU) for q in((-hr*.98,-30),(-hr*1.02,6),(-hr*.94,42))] if n_>=2 else None
    else: P.stroke(cr(H,True,4),9.,True)
    c.restore()
    if out: k=.42+.10*math.exp(-(t-O)*.5);c.drawPath(topath(np.array([(hx-hr*.7,hy-hr*.72),(hx+hr*.8,hy-hr*.6),(hx+hr+560,1160),(hx-hr*.5+120,1160)])),fillp('#F6D79A',k*.55))
    if O<=t<O+5: [dash(c,hx+cos(v)*(hr+30+22*(t-O)),hy+sin(v)*(hr+30+22*(t-O)),hx+cos(v)*(hr+90+42*(t-O)),hy+sin(v)*(hr+90+42*(t-O)),10,'#F6E3B0') for v in np.linspace(0,2*pi,11)[:-1]]
    for i in range(16):
        T_=T[i%3] if i<9 else O;u=t-T_
        if 0<=u<13: vx,vy=9*(hs(i,1)-.5)*2,-9-7*hs(i,2);x,y=hx+hr*cos(i*2.4)+vx*u,hy+hr*sin(i*2.4)*.6+vy*u+1.7*u*u;y<1100 and Pen(c,4.6).shape(ell(x,y,8+7*hs(i,3),7+6*hs(i,4)),'#C08B4F')
    lens(c,fr,WARM,.55);return fr.arr()
def l5_who(t):
    """t: 0..44. It has turned round: who's there? We stand where nobody stands. And behind it somebody very small would like to know that too"""
    from shots3 import front
    cam=Cam((1180,330,-2560),(1330,290,-900),1240,2);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True)
    lostreal(c,cam,[('knight',2560,-820,1.),('die',2420,-1120,1.),('coin',900,-1300,1.),('coin',1900,-960,1.),('domino',1610,-900,1.),('duck',700,-900,1.)])
    # Fluff, behind the knight, as flat as he can, one arm out: come here. And when it looks down: lint
    ph=0 if t<9 else 1 if t<20 else 2 if t<31 else 3;hX,hZ=2190.,-1210.;blot(c,cam,hX,hZ,150,54,'#4A4460',.5)
    from light import hero as LH_,lump as LL_,snowcap as snowcap_,EA,EB,EL
    with stand(c,cam,hX,hZ,k=.35,tint=NT):
        if ph==3 and t<40: LL_(c,0,0,1.5,4.8,1.);snowcap_(c,40,-104,1.5,.05)
        else:
            pop=t>=41;LH_(c,0,0,1.42*(1. if not pop else 1.),4.8,1,(EA,EB,EL),mouth='grit',m=.8,look=(-.9,.25) if not pop else (-.9,-.3),eye=(1.15,1.15),pup=.6,sy=(.80,.72,.84,.62)[ph],sx=(1.06,1.12,1.02,1.16)[ph],lean=(-.10,-.26,-.18,0.)[ph],earF=(-.35-.3*(ph==1),.5,1.),hN=((-130,-56),(-196,-40),(-168,-84),(-98,-30))[ph]+('open',.1),hF=(110,-20,'flat',-.1),eN=.4,eF=-.8);snowcap_(c,6,-212*1.42*(.80,.72,.84,.62)[ph],1.58,-.05)
    # Button, far behind. Leans to the left, to the right, stands on tiptoe
    ln=snap(t,[(0,0.),(9,-.34),(20,.38),(31,0.)],.18);tp=snap(t,[(0,0.),(31,1.),(38,0.)],.2);bX,bZ=1830.,-1290.;blot(c,cam,bX,bZ,70,28,'#4A4460',.5)
    with stand(c,cam,bX,bZ,Y=16*tp,k=.35,tint=NT): mote(c,0,0,2.15,4.8,1,seed=2,eye=(1.15,1.15) if t not in(17,18) else (.05,.05),look=(-.8,-.35),tuft=(.15-.9*ln,.45,1.1+.12*tp),lean=ln,hN=(-30,-24-20*tp),hF=(32,-24-20*tp),sy=1+.12*tp)
    X,Z=1130.,-1560.;blot(c,cam,X,Z,330,150,'#4A4460',.5);u=snap(t,[(0,0.),(1,.6),(3,1.)],.12);nod=snap(t,[(0,0.),(9,-1.),(20,1.),(31,.0)],.18)
    lk=snap(t,[(0,(.9,.1)),(4,(.0,.15)),(10,(-.85,.10)),(21,(.88,.10)),(31,(.0,.95)),(38,(.0,-.35))],.06);bl=t in(7,8,27,28,36);ld=snap(t,[(0,.10),(10,.34),(21,.34),(31,.05)],.1)
    with stand(c,cam,X,Z,k=.35,s=1.12,tint=NT):
        P=Pen(c,4.6);B=P.shape([(-250,-60),(-300,-180),(-270,-420),(-190,-560,0),(-150,-560,0),(-120,-430),(-100,-220),(-130,-70)],'#8F3B3F');light2(c,B,'#6C2A31','#B8615A',.5,.5,(16,-14),(-7,6));P.stroke(B,None,True);[P.line(L,4.,(.1,.2),'#6C2A31') for L in([(-180,-540),(-230,-300),(-240,-100)],[(-160,-540),(-160,-300),(-170,-100)])]
        X_=P.shape([(-150,-34),(-160,-130),(-120,-204),(0,-226),(120,-204),(160,-130),(150,-34)],GU);light2(c,X_,GUD,GUL,.45,.6,(14,-16),(-2,6));P.stroke(X_,None,True)
        for sg in(-1,1): P.shape(ell(sg*150,-44,27,48),RU);P.shape(ell(sg*156,-44,13,26),'#EBDDBE',3.4)
        # the neck, wound up once
        P.tube([(0,-190),(96,-226),(60,-290),(-40,-280),(-30,-340)],(92,94,98,104,120),RU);[P.stroke(cr(L,False),4.4,False,(.12,.12),RUL) for L in([(-20,-236),(30,-216),(76,-222)],[(28,-300),(76,-284),(112,-262)],[(-36,-318),(10,-300),(62,-318)],[(-96,-364),(-50,-344),(4,-352)],[(-96,-408),(-46,-392),(8,-404)])]
        c.rotate(3.2*nod);front(c,-20+30*nod,-318-14*(t in(4,5)),.88*(.86+.14*u),op=-.22,sw=0.,lid=1.02 if bl else ld,look=lk,pup=.80 if t<31 else 1.,snarl=0.,roll=0.,sl=-20.)
    falling(c,t,34,51,.7);lens(c,fr,NIGHT,.7);return fr.arr()
def d3_dash(t):
    """t: 0..24. It is counting. Where? There? They look at each other, crouch, and go; straight through us"""
    from dawn import dw
    import light as LI_
    cam=Cam((1500,130,-2360),(1560,235,-1000),1240,-2);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True);GO=8
    lostreal(c,cam,[('knight',2250,-900,1.),('domino',820,-1050,1.),('coin',1080,-1450,1.),('coin',2060,-1500,1.),('reel',2480,-1000,1.)]);X,Z=1640.,-1240.
    def dust_():                                                 # what stays behind
        for i in range(7):
            q=(t-GO-.4*i)/13.;a0=-3.0+i*.98
            if 0<=q<1: x,y=cam.p(X-260+95*i,40+30*(i%3),Z);puff(c,x+cos(a0)*150*q,y-90*q-30*(i%2),(120+34*(i%3))*(1.1-.2*q),q,i,4.8,col='#E4DEEA',sh=SNC)
        if t>=GO+2:
            for i in range(9): u=t-GO-2;x,y=960+1500*(hs(i,1)-.5)*(.5+.05*u),120+700*hs(i,2)+u*u*1.2*hs(i,3)+4*u;y<1100 and c.drawPath(circle(x,y,10+16*hs(i,4),9+14*hs(i,4)),fillp('#EDE8F2',.95))
    if t>=GO: dust_()
    if t<GO+4:
        u=(0.,.0,.30,1.,2.3)[max(0,min(4,t-GO+1))] if t>=GO-1 else 0.;cr_=1. if GO-3<=t<GO else 0.;K=math.exp(1.02*u);sx,sy=cam.p(X,0,Z);x=sx+(960-sx)*min(1,u);y=sy+(1500-sy)*min(1.,u*.55)+u*180;k=cam.k(X,0,Z)*1.62*K
        t<GO+1 and blot(c,cam,X,Z,220,80,'#4A4460',.5);c.saveLayer(None,skia.Paint(ColorFilter=NT));lk=(.8,.0) if t<2 else (-.8,.0) if t<4 else (-.35,.55) if t<GO-3 else (.0,.1)
        c.save();c.translate(x,y);c.scale(k,k);LI_.hero(c,0,0,1.,5.6/max(1.,k),1,(LI_.EA+.25*(u>0),LI_.EB,LI_.EL),look=lk,eye=(1.15,1.15),pup=.8,mouth='flat' if t<GO-3 else 'grit' if t<GO else 'scream',m=.9,sy=1-.24*cr_+.10*(u>0),sx=1+.16*cr_-.06*(u>0),earF=(.05,.2,1.05) if u==0 else (.85,.4,1.15),hN=(-98,-36,'rest',.2) if t<GO else (-150,-150,'open',0.),hF=(122,-34,'rest',-.1) if t<GO else (165,-140,'open',0.),eN=.8,eF=-.8);c.restore()
        # Button: on his head as soon as it matters
        bx,by,bk=(x-250*k/1.62*1.05,y+10,k*.80) if t<GO-1 else (x+30*k,y-215*k,k*.72);c.save();c.translate(bx,by);c.scale(bk,bk);mote(c,0,0,1.,5.2/max(1.,bk),1,seed=2,look=(.8,.0) if t<2 else (-.8,0) if t<4 else (.6,-.5) if t<GO-3 else (0,.1),eye=(1.2,1.2),tuft=(.1-.5*(u>0),.4,1.1),sy=1-.22*cr_,sx=1+.12*cr_,hN=(-30,-24) if t<GO-1 else (-44,-60),hF=(30,-24) if t<GO-1 else (46,-60));c.restore();c.restore()
        if t>=GO: [dash(c,960+cos(a)*(430+60*u),540+sin(a)*(330+40*u),960+cos(a)*1250,540+sin(a)*900,12,'#FFFFFF',.8) for a in np.linspace(.2,2*pi+.2,15)[:-1]]
    falling(c,t,26,27,.7);lens(c,fr,NIGHT,.6);return dw(fr.arr())
def m4_wall(t):
    """t: 0..50. From the wall, where the empty place is. He holds things up to it. We are the empty place"""
    from looks_a import denp
    from places import SIL,thing
    from morning import cork_
    from fluff2 import hand
    cam=Cam((60,610,150),(90,270,-560),1010,3);fr,c=denp(cam);X,Z=48,-520;blot(c,cam,X+26,Z,160,120,'#120A12',.5)
    hold=(2<=t<14) or (24<=t<42);k_='thimble' if t<20 else 'cork';sq=(4<=t<12) or (27<=t<33) or (35<=t<40)
    lk=(.0,-.35) if t<2 else (.05,-.30) if t<14 else (-.8,.1) if t<18 else (.8,.1) if t<22 else (.0,-.35) if t<43 else (.0,-.25);ey=(1.1,1.1) if not sq else (1.12,.10);bl=t in(15,22,23,46)
    v=snap(t,[(0,0.),(2,1.),(14,0.),(24,1.),(42,0.)],.14);l_=snap(t,[(0,0.),(4,.06),(9,-.06),(14,0.),(27,-.06),(35,.07),(42,0.)],.3)
    with stand(c,cam,X,Z,k=.72): fluff(c,0,0,1.62,5.,1,seed=(t//8)%3,**dict(btn=19,hide='',turn=0.,nod=.30,stance=0.,sx=1.02,sy=.98,lean=l_,mouth='flat' if hold or t>=43 else 'o' if 14<=t<18 else 'smile',m=.6,look=lk,eye=(.05,.05) if bl else ey,brow=(.10,.0) if sq else (0,0),browa=(.0,.25) if sq else (0,0),earN=snap(t,[(0,(-.55,.4,1.04)),(14,(-.95,.7,1.)),(24,(-.55,.4,1.04)),(43,(-1.1,.8,1.))],.25),earF=snap(t,[(0,(.50,.4,1.04)),(14,(.90,.7,1.)),(24,(.50,.4,1.04)),(43,(1.05,.8,1.))],.25),hN=(-98,-40,'rest',.2),hF=(4,-96,'fist',.1) if v>.1 else (118,-44,'rest',-.1),eN=.8,eF=-.8,fN=(-40,0,0.),fF=(40,0,0.)))
    # the arm that comes at us, and what it holds
    A=cam.p(X-105,150,Z+30);B=(A[0]+(1290-A[0])*v+40*(1-v),A[1]+(850-A[1])*v+160*(1-v));ro=snap(t,[(0,.0),(6,.20),(10,-.16),(24,.0),(33,pi)],.10);P=Pen(c,6.4);v>.1 and P.tube([A,((A[0]+B[0])/2+60,(A[1]+B[1])/2+60),B],(44,58,56+26*v),FU,ends=(False,False))
    if v>.15:
        x,y=B[0]-130,B[1]-170;c.save();c.translate(x,y);c.rotate(math.degrees(ro));(thing(c,'thimble',0,0,0.,5.6,8.) if k_=='thimble' else cork_(c,0,0,0.,5.8,8.));c.restore()
        P=Pen(c,6.8);[P.shape([(B[0]+30,B[1]-120+i*62,0),(B[0]-60,B[1]-150+i*64),(B[0]-128,B[1]-146+i*64),(B[0]-140,B[1]-116+i*64),(B[0]-96,B[1]-92+i*62),(B[0]+30,B[1]-66+i*60,0)],FU) for i in range(3)];P.shape([(B[0]-50,B[1]-170),(B[0]+60,B[1]-160),(B[0]+110,B[1]-40),(B[0]+80,B[1]+80),(B[0]-20,B[1]+90),(B[0]-10,B[1]-30)],FU,line=False);P.stroke(cr([(B[0]-50,B[1]-168),(B[0]+60,B[1]-160),(B[0]+110,B[1]-40),(B[0]+84,B[1]+76)],False),6.8,False,(.05,.05))
    # the empty place itself: we look out through it
    L=np.array(SIL['empty'],float)[:,:2] if 'empty' in SIL else None
    if L is not None:
        cx,cy=(L[:,0].min()+L[:,0].max())/2,(L[:,1].min()+L[:,1].max())/2;S_=930./(L[:,1].max()-L[:,1].min());Q=np.array([(960-(a-cx)*S_,548+(b-cy)*S_) for a,b in L]);O=topath(cr([tuple(q) for q in Q],True,8));c.save();c.clipPath(O,skia.ClipOp.kDifference,True);c.drawColor(C('#1A1018',.62));c.restore();Pen(c,10.,None,3).stroke(cr([tuple(q) for q in Q],True,8),13.,True,col='#C9BCC6',a=.85,swell=1.5)
    nvig(c,.55);return fr.arr()
def e6_under(t):
    """t: 0..60. Something squeaks. Was that him? We lie under the motor, between the wheels. It comes to have a look; upside down"""
    from stage import lamp_
    S=(6,13,30,37,50,56);sq=max([0]+[1-(t-q)/5. for q in S if 0<=t-q<5]);fr=Frame(NIGHT.deep);c=fr.c;cam=Cam((900,52,-1500),(1300,150,-300),900,0);night_(c,cam,left=-1500.)
    dn=snap(t,[(0,0.),(16,.42),(20,1.),(46,1.),(48,.62),(52,.95)],.14);sw=snap(t,[(0,0.),(22,-.10),(32,.12),(39,0.)],.2)
    lk=snap(t,[(0,(0,0)),(21,(-.8,.0)),(27,(-.8,.0)),(31,(.8,.05)),(38,(.0,-.75)),(48,(.0,.0)),(51,(.0,-.8))],.05);bl=t in(24,25,43,44,49)
    with nlayer(c):
        c.save();c.translate(1000+260*sw,250-900*(1-dn));c.rotate(180+math.degrees(sw)*.5);K=1.12
        c.scale(K,K*(1+.05*sq))
        # its face, the wrong way up: so the lamps hang down
        P=Pen(c,5.6/K,None,4);X=P.shape([(-430,40,0),(-440,-40),(-380,-160),(-230,-236),(0,-262),(230,-236),(380,-160),(440,-40),(430,40,0),(300,8),(0,-10),(-300,8)],EN);light2(c,X,END,ENL,.4,.7,(20,16),(0,-8));P.stroke(X,None,True)
        P.shape([(-420,10,0),(-300,-20),(0,-36),(300,-20),(420,10,0),(430,150,0),(-430,150,0)],RU);[P.shape([(-20+i*74-330+20,-8+18*abs(i-4.5)/4.5,0),(26+i*74-330+20,-8+18*abs(i-4.5)/4.5,0),(4+i*74-330+20,48+12*(i%2)+12*abs(i-4.5)/4.5,0)],CREAM,4.6) for i in range(9)]
        for i,(ex,ey,r) in enumerate(((-150,-330,122),(156,-322,108))): P.shape([(ex-r*.36,ey+r*.8),(ex+r*.36,ey+r*.8),(ex+r*.52,ey+r*1.5),(ex-r*.52,ey+r*1.5)],GU);lamp_(P,ex,ey,r,1.02 if bl else (.10 if sq<.5 else .0),(-lk[0],-lk[1]),.95-.35*sq,1.,(-.08,.08)[i])
        [P.line([(sd*40,-190),(sd*66,-206),(sd*92,-190)],6.6,(.2,.2)) for sd in(-1,1)];c.restore()
        # the belly of the motor, the wheels left and right: our roof
        P=Pen(c,8.);b=10*sq*sin(t*3.);X=P.shape([(-60,-60,0),(1980,-60,0),(1980,250+b),(1560,318+b),(960,336+b),(360,318+b),(-60,250+b)],GUD);P.clip(X,lambda:P.fill([(-60,200+b),(360,268+b),(960,286+b),(1560,268+b),(1980,200+b),(1980,-80),(-60,-80)],'#2A2731'));P.stroke(X,None,True);[P.stroke(np.array([(620+i*96,196+b),(640+i*96,262+b)]),15.,False,(.1,.1),col='#17151C') for i in range(8)];[P.shape(ell(x,236+b,20,17),GUL) for x in(420,1500)]
        for x,r in((150,330),(1790,318)): P.shape(ell(x,770,r,r*1.03),RU);P.stroke(cr(ell(x,770,r*.80,r*.83),True),6.,True,col=RUL);P.shape(ell(x,770,r*.60,r*.62),'#EBDDBE');P.shape(ell(x,770,r*.16,r*.16),GU);[P.shape([(x+cos(a)*r*.26-sin(a)*22,770+(sin(a)*r*.26+cos(a)*22),0),(x+cos(a)*r*.50-sin(a)*30,770+(sin(a)*r*.50+cos(a)*30),0),(x+cos(a)*r*.50+sin(a)*30,770+(sin(a)*r*.50-cos(a)*30),0),(x+cos(a)*r*.26+sin(a)*22,770+(sin(a)*r*.26-cos(a)*22),0)],'#8C8390') for a in np.linspace(.3,2*pi+.3,6)[:-1]]
    for q in S:                                                  # one sees it, since one may not hear it
        u=t-q
        if 0<=u<7: [dash(c,960+cos(a)*(150+42*u),330+sin(a)*(90+34*u),960+cos(a)*(230+58*u),330+sin(a)*(150+50*u),11,'#F6E3A8',1-u/8.) for a in(.35,.85,1.57,2.29,2.79)]
    lens(c,fr,NIGHT,.72);return fr.arr()
def e2_bag(t):
    """t: 0..42. Its bag, from very near. It is asleep. The bag isn't: in there somebody dances, and one can read it from outside"""
    fr=Frame(NIGHT.deep);c=fr.c;cam=Cam((700,140,-1500),(1500,260,-400),1000,-3);night_(c,cam,left=-1500.);br=sin(t*.15)
    # far behind, asleep
    with nlayer(c):
        c.save();c.translate(1545,640-10*br);c.scale(1.65,1.65*(1+.02*br));HEADS['34'](Pen(c,6./1.65,None,1),{**VB,'lid':(1.,1.),'lida':(0,0),'look':(0,0),'jaw':.10+.05*max(0,br),'snarl':0.,'roll':0.},0,0,.05);c.restore()
        P=Pen(c,8.);k=1+.02*br
        # who presses where: (from, to, kind, x, y, size, turn)
        A=[(0,9,'fist',560,430,1.,-.3),(5,14,'fist',905,360,1.,.3),(12,22,'ears',720,330,1.15,0.),(20,30,'foot',980,700,1.2,.5),(20,30,'small',470,690,1.,0.),(28,42,'face',700,520,1.35,0.),(33,42,'small',985,560,1.1,0.)]
        g=lambda a,b:(0. if not a<=t<b else (.55,1.18,.92,1.)[t-a] if t-a<4 else .45 if t==b-1 else 1.)
        push=sum(g(a,b)*(x-740)/900. for a,b,k_,x,y,z,r in A)*26
        S=[(690+push*.3,-120,0),(860+push*.3,-120,0),(960+push,140),(1130+push+18*g(20,30),470),(1150+push+30*g(20,30),760),(1010+push,980),(760,1040),(470+push,1000),(330+push-24*g(20,30),780),(350+push,480),(560+push*.6,140)]
        c.drawPath(topath(cr([(x+46,y+40) for x,y,*_ in S],True,6)),fillp('#0C0B14',.45));B=P.shape(S,'#8F3B3F');light2(c,B,'#6C2A31','#A5504C',.55,.6,(46,-30),(-14,12));P.stroke(B,None,True)
        [P.line([(760+q*50+push*.3,-60),(740+q*170+push,420),(740+q*150+push,900)],6.,(.1,.2),'#6C2A31') for q in(-1.05,0,1.05)]
        P.clip(B,lambda:None)
        HI,LO='#BC6A60','#5E232A'
        for a,b,kind,x,y,z,r in A:
            v=g(a,b)
            if v<=0: continue
            c.save();c.translate(x+push,y);c.rotate(math.degrees(r));c.scale(z*(.6+.4*v),z*(.6+.4*v));Q=Pen(c,7./z);lump=lambda L,hl:(c.drawPath(topath(cr([(p_+12,q_+16) for p_,q_ in L],True,6)),fillp(LO,.8)),c.drawPath(topath(cr(L,True,6)),fillp('#9C4646')),c.drawPath(topath(cr([(p_*.72-10,q_*.72-14) for p_,q_ in L],True,6)),fillp(HI,.55)),hl())
            if kind=='fist': lump(ellp(0,0,96,84,18),lambda:[Q.line([(-46+i*32,-52+6*abs(i-1.5)),(-42+i*32,-18+6*abs(i-1.5))],6.,(.1,.4),LO) for i in range(4)])
            if kind=='foot': lump([(-150,30),(-120,-40),(-20,-62),(90,-56),(150,-10),(120,46),(-20,62)],lambda:[Q.line([(70+i*24,-34+i*14),(100+i*18,-20+i*14)],6.,(.1,.4),LO) for i in range(2)])
            if kind=='ears': [(c.save(),c.rotate(q*24),lump([(-34+q*60,90),(-46+q*60,-20),(-26+q*60,-150),(q*60,-190),(26+q*60,-150),(46+q*60,-20),(34+q*60,90)],lambda:None),c.restore()) for q in(-1,1)]
            if kind=='small': lump(ellp(0,0,64,58,14),lambda:(Q.stroke(cr(ellp(2,2,36,32,14),True),5.,True,col=LO),[Q.fill(ellp(2+q*12,2,5,6,8),LO) for q in(-1,1)]))
            if kind=='face':
                lump([(-150,40),(-158,-60),(-90,-150),(20,-166),(120,-130),(160,-30),(140,70),(40,130),(-80,124)],lambda:None);[(c.drawPath(topath(cr(ellp(q*46-6,-52,36,48,16),True)),fillp(HI,.65)),Q.stroke(cr(ellp(q*46-6,-52,36,48,16),True),6.,True,col=LO),Q.fill(ellp(q*46-6+(8 if t<35 else -10),-48,9,13,10),LO)) for q in(-1,1)]
                Q.shape([(-26,4),(18,2),(-2,30)],LO);Q.line([(-4,32),(-4,56)],6.,(0,0),LO);Q.line([(-70,52),(-40,74),(-4,60),(32,74),(62,50)],6.4,(.2,.2),LO)
            c.restore()
        for a,b,*_ in A:
            if a<=t<a+4: x,y=[(q[3],q[4]) for q in A if q[0]==a][0];[dash(c,x+push+cos(v)*(170+26*(t-a)),y+sin(v)*(150+24*(t-a)),x+push+cos(v)*(220+40*(t-a)),y+sin(v)*(196+38*(t-a)),9,'#F6D9C8',.8) for v in np.linspace(.4,2*pi+.4,7)[:-1]]
    lens(c,fr,NIGHT,.7);return fr.arr()
def c5_noodle(t):
    """t: 0..32. From under the sofa, from the biscuit's side. He holds on to it. And there's a lot of him, all the way back to the mouth"""
    import chase as CH
    from fluff2 import hand
    cam=Cam((3640,190,-1640),(2300,285,-820),1130,-4);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,left=-1500.,z0=-9000.,rug=False,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.)));j=(1 if t%2 else -1)
    # three pulls: it wins a bit, he wins a bit, it wins a lot
    g=snap(t,[(0,.25),(8,.62),(16,.42),(23,1.)],.14);X,Z=2010.,-1130.;sh=5*sin(t*2.7)
    monster_front(c,cam,X,Z,t,1.30,op=.92+.10*sin(t*1.3),lid=.12,look=(.30,.25),hop=0,sw=.4*sin(t*2.1),pup=.8)
    M=cam.p(X+40,230,Z-60);HX,HY=1290.-90*g+sh,600.+4*j;n=16;P=Pen(c,6.);L=[];W=[]
    for i in range(n): u=i/(n-1.);w_=(1-u)**1.6;x=M[0]+(HX-M[0])*u**1.25;y=M[1]+(HY+70-M[1])*u**1.25+40*sin(u*8-t*1.9)*(1-u)*u*3;L.append((x,y));W.append(34+190*u**2.2-26*g*u*(1-u)*3)
    for sg in(-1,1): a=t*2.1+(sg>0)*pi;x,y=M[0]+sg*26+14*cos(a),M[1]-16+30*sin(a);P.shape([(x-26,y+8),(x-22,y-14),(x+4,y-24),(x+28,y-12),(x+28,y+10),(x,y+20)],LI)
    P.tube(L,W,FU);[P.line([(L[i][0]-W[i]*.30,L[i][1]+4),(L[i][0]-W[i]*.12,L[i][1]+14),(L[i][0]-W[i]*.08,L[i][1]+30)],4.6,(.3,.5)) for i in(6,8,10,12)]
    k=2.05;c.save();c.translate(HX,HY+250);c.scale(k*(1-.07*g),k*(1+.05*g));bl=t in(12,13)
    b=dict(turn=-.05,sx=1.,sy=.98,legs=False,mouth='grit' if t<23 else 'scream',m=1.,look=(-.2,.35) if t<8 else (-.85,.05) if t<16 else (0.,.45) if t<23 else (.0,.1),eye=(.05,.05) if bl else (1.1+.15*g,)*2,pup=.45,browa=(.35,-.35),brow=(.02,.02),earN=(-1.35-.1*g+.05*j,.25,1.05),earF=(1.35+.1*g+.05*j,.25,1.05),btn=19.,hN=(-8,-96,'fist',.0),hF=(8,-96,'fist',.0),over='n');fluff(c,0,0,1.,5.8/k,1,seed=(t//2)%3,**b);c.restore()
    # the biscuit, right at the front, and what holds it
    CX,CY=1400.+sh*.4,1030.-24*g;P=Pen(c,6.6)
    for sg in(-1,1): P.tube([(HX+sg*150,HY+120),(HX+sg*310,HY+170-20*g),(CX+sg*250,CY-110)],(50,58,62),FU,ends=(False,False))
    CH.crumbck(c,CX,CY+60,300,.05*sin(t*.9))
    for sg in(-1,1):
        for i in range(4): a=-pi/2+sg*(.72+i*.20);x,y=CX+cos(a)*286,CY+60+sin(a)*286;P.shape([(x+cos(a+q)*r1-0,y+sin(a+q)*r1) for q,r1 in((0.,34),(1.2,28),(2.2,40),(pi,62),(-2.2,40),(-1.2,28))],FU)
    # the fringe above us
    P=Pen(c,6.);P.shape([(-80,-80,0),(2000,-80,0),(2000,60),(-80,40)],'#7A2C2E')
    for i in range(24): x=-30+i*84;h=120+46*hs(i,3)+(26*sin(t*1.7+i))*.5;lean=-34-22*sin(t*1.9+i*.8);P.shape([(x-34,36,0),(x+34,40,0),(x+16+lean*.6,h*.7),(x+lean,h,0),(x-14+lean*.6,h*.7)],'#C98A4A' if i%2 else '#B87A3E')
    for i in range(12): u=((t*.13+hs(i,91))%1);x0,y0=1900*hs(i,92),300+700*hs(i,93);dash(c,x0+(M[0]-x0)*u,y0+(M[1]-y0)*u,x0+(M[0]-x0)*min(1,u+.12),y0+(M[1]-y0)*min(1,u+.12),6*(1-u)+2,'#FFF1D2',.7)
    lens(c,fr,WARM,.62);return fr.arr()
def l8_top(t):
    """t: 0..46. From straight above: two shoes, and beside them some lint. One shoe has an itch. And where will it come down?"""
    import light as LI_
    from acts2 import sliptop
    from above import fuzz
    fr=Frame(SNC);c=fr.c;DN=32;hit=t-DN;k_=(10,-7,4,0)[hit] if 0<=hit<4 else 0;c.save();c.translate(960,540+k_);c.rotate(4);c.translate(-960,-540);SD='#4A4460'
    c.drawPath(topath(np.array([(-100,-300),(700,-300),(1500,1400),(500,1400)])),fillp('#EFEBF6',.6))
    for i in range(14):
        y=-60+i*92;X=[(x,y+24*sin(x*.0046+i*1.7)+11*sin(x*.011+i*.9)) for x in np.linspace(-120,2040,44)];a,b=int(3+22*hs(i,5)),int(16+20*hs(i,6));Pen(c,3.6).stroke(np.array(X[a:a+b]),3.6,False,(.3,.4),col=NIGHT.line)
    sh=lambda L,al=.42:c.drawPath(topath(cr(L,True,6)),fillp(SD,al))
    # the lint: flat, untidy, nobody
    pk=snap(t,[(0,0.),(36,1.),(44,0.)],.1);tr=(2.2*(1 if t%2 else -1)) if DN-10<=t<DN or 0<=hit<6 else 0.;LX_,LY_=560.+tr,600.
    sh([(LX_+250*cos(a)+22,LY_+112*sin(a)+30) for a in np.linspace(0,2*pi,12,endpoint=False)])
    with nlayer(c):
        P=Pen(c,5.4)
        for an,l_,wd in((-2.75,250,44),(2.62,230,40)): ca,sa=cos(an),sin(an);q=lambda r,o:(LX_+ca*r-sa*o,LY_+sa*r*.8+ca*o);P.shape([q(70,-wd*.7),q(150,-wd),q(l_,-wd*.5),(*q(l_+60,6),0),q(l_,wd*.6),q(150,wd),q(70,wd*.7)],FU);P.fill([q(110,-wd*.4),q(180,-wd*.5),q(l_-6,0),q(180,wd*.5),q(110,wd*.4)],FUD)
        c.save();c.translate(LX_+20,LY_);c.rotate(-6);fuzz(P,0,0,205,96,15,3,(1,3,5,8,10,13),FU,.24);[P.line(L,4.6,(.4,.5)) for L in([(-110,-20),(-92,-10),(-90,10)],[(40,-46),(58,-38),(62,-16)],[(-20,30),(0,38),(8,56)],[(110,10),(126,20),(124,38)])]
        if pk>.05: E=P.shape(ell(-30,-16,44,44*pk),'#FBF6EA');P.clip(E,lambda:P.fill(ell(-30+(20 if t>=38 else -4),-16,15,17),INK));P.line([(-70,-20-30*pk),(-30,-30-34*pk),(12,-20-30*pk)],5.,(.2,.3))
        c.restore()
        x,y=LX_-250,LY_+92;fuzz(Pen(c,4.8),x,y,60,46,10,5,(1,4,7),FU,.3);P=Pen(c,4.8);P.shape(ell(x+6,y+4,30,22),'#D0A24A');P.stroke(cr(ell(x+6,y+4,22,15),True),3.2,True,col='#8E6528');[P.fill(ell(x+6+q,y+4,4,4.4),'#4A2F1A') for q in(-8,8)]
        for x,y in((900,250),(330,300),(1010,880)): P.shape(ell(x,y,34,30),'#C98A4A');P.stroke(cr(ell(x,y,23,20),True),3.4,True)
    c.restore();nvig(c,.4);f=LI_.lit_(fr.arr(),[np.array([(-60,-60),(1980,-60),(1980,1140),(-60,1140)])],[],1.,[]);fr=Frame('#000000');c=fr.c;c.drawImage(skia.Image.fromarray(cv2.cvtColor(f,cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType),0,0);c.save();c.translate(960,540+k_);c.rotate(4);c.translate(-960,-540)
    # the shoes. One stands. The other goes: rub, rub; stop; up; over the lint; no, beside it
    SX,SY=1330.,330.;c.drawPath(topath(np.array([(SX+350*cos(a)+30,SY+166*sin(a)+44) for a in np.linspace(0,2*pi,40)])),fillp('#5A3A2C',.42))
    fx,fy,fl=[snap(t,L,.12) for L in([(0,1500.),(4,1590.),(8,1480.),(12,1600.),(20,1420.),(24,870.),(DN,1240.)],[(0,440.),(4,470.),(8,440.),(12,474.),(20,560.),(24,610.),(DN,770.)],[(0,70.),(20,150.),(24,230.),(DN,0.)])]
    under=0<=t<20
    f0=lambda:sliptop(c,SX,SY,-3+(1.5 if t%8<4 else -1.5)*(t<16),1.10,0.)
    def f1(): c.drawPath(topath(np.array([(fx+(330-fl*.2)*cos(a)+40+fl*.45,fy+(158-fl*.1)*sin(a)+54+fl*.6) for a in np.linspace(0,2*pi,40)])),fillp('#5A3A2C',.42 if fl<20 else .28));sliptop(c,fx,fy,snap(t,[(0,-24.),(4,-15.),(8,-25.),(12,-14.),(20,-4.),(24,3.),(DN,2.)],.1),1.10*(1+fl/900.),fl)
    c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#F8E8D2','#030100')));f0();f1();c.restore()
    if 0<=hit<9:
        for i in range(7): a=2.2+i*.42;puff(c,1240+cos(a)*(330+20*hit),770+sin(a)*(170+16*hit),46+10*(i%3),hit/9.,i,4.6,col='#FFF4D8',sh='#E2BE94')
    c.restore();return fr.arr()
def d6_hit(t):
    """t: 0..11. They're in. It comes after them, and the sofa is lower than it is"""
    from dawn import dw;import chase as CH
    XS,ZF,YC=3190.,-520.,232.;cam=Cam((4240,84+(8 if t in(2,4) else -5 if t==3 else 0),-96),(2700,190,-1080),1500,2);fr=Frame(NIGHT.deep);c=fr.c;room(c,cam,NIGHT,left=-1500.,z0=-20000.,rug=False,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.)))
    k=(0.,.45,1.,1.,1.,1.,1.,1.,.97,.88,.74)[min(10,t)];X=2380+470*k;Z=-1500+340*k;sx,sy=((1.,1.),(.92,1.1),(1.62,.58),(1.56,.62),(1.46,.70),(1.40,.72),(1.38,.74),(1.36,.75),(1.24,.82),(1.12,.92),(1.04,.97))[min(10,t)];hit=t>=2
    blot(c,cam,X,Z,330,120,'#0C0B14',.5)
    with stand(c,cam,X,Z,k=.25,s=1.06,tint=NT):
        c.scale(sx,sy);mf_(c,0,op=.95 if t<2 else -.3,lid=.05 if t<2 else 1.02 if t<8 else .55,look=(.2,.3) if t<8 else (-.5+.5*(t%2),.4),sw=(0.,0.,2.,-1.5,1.,0.,0.,0.,0.,0.,0.)[min(10,t)],pup=.8,y=-215,bag=.9,snarl=1. if hit else .2,sl=0. if hit else 40.)
        if t>=5:                                                 # and then its own bag comes over the top
            b=(-560.,-330.,-120.,-150.,-134.,-120.)[min(5,t-5)];P=Pen(c,5.);B=P.shape([(-60,b-330,0),(60,b-330,0),(150,b-170),(190,b+10),(110,b+120),(-110,b+120),(-190,b+10),(-150,b-170)],'#8F3B3F');light2(c,B,'#6C2A31','#B8615A',.5,.5,(16,-14),(-7,6));P.stroke(B,None,True);[P.line([(q*30,b-300),(q*80,b-100),(q*60,b+90)],4.,(.1,.2),'#6C2A31') for q in(-1,0,1)]
    undersofa(c,cam,XS,ZF,YC,1.,440.,t+(17*t if 2<=t<6 else 0));LTD=_LT_('#7A7298','#04040C');fx,fz=3440.,-300.
    # the two: skid past us on their bellies and stay lying
    u=(0.,.55,.9,1.04,1.,1.)[min(5,t)];jm=(0,0,34,48,22,0)[min(5,t)]
    with stand(c,cam,fx-520*(1-u)+10,fz-420*(1-u),Y=jm,k=.3,tint=LTD): c.save();c.scale(1.+.12*(t<3),.84-.16*(t<3)+.10*(t==3));CH.fback(c,0,0,1.06,5.,0,cook=False,capp=False,broken=True,still=(.55 if t<2 else -.35 if t<6 else .04),arms=lambda sg:((-96,-30),0.) if sg<0 else ((98,-32),0.));c.restore()
    with stand(c,cam,fx-560*(1-u)+30,fz-190-420*(1-u),Y=jm*1.3,k=.3,tint=LTD): buttonback(Pen(c,4.4),0,-8,.34,(26. if t<2 else -20. if t<6 else 0.))
    if hit and t<9:
        q=cam.p(X,200,Z)
        for i in range(10): a=2*pi*i/10+.2;r=260+58*(t-2);t<6 and dash(c,q[0]+cos(a)*r,q[1]+sin(a)*r*.62,q[0]+cos(a)*(r+90),q[1]+sin(a)*(r+90)*.62,10,'#F6E3B0')
        for i in range(14): x=1920*hs(i,31);y=60+(t-2)*(26+30*hs(i,32))+90*hs(i,33);c.drawPath(circle(x,y,4+8*hs(i,34),4+7*hs(i,34)),fillp('#8A82A8',.8))
    lens(c,fr,NIGHT,.6);return dw(fr.arr())
SHOTS=[('d6_hit',11),('l8_top',46),('c5_noodle',32),('e2_bag',42),('e6_under',60),('m4_wall',50),('d3_dash',24),('l15_ring',38),('l5_who',44),('d8_hole',28),('e5_duck',26),('e5_out',30),('f5_in',10),('c10_theft',26),('l9_peek',24),('l3_sword',20),('f4_glasses',20),('f6_cheek',34),('d9_walk',44),('d8_marble',27),('d1_nest',24),('f7_cave',32),('c4_top',34),('f2_heap',49),('c3_run',20),('l11_front',68),('d1_tail',40),('c1_gulp',10),('l7_door',28),('l15_nose',26),('c1_down',18),('c8_eyes',40),('c10_up',20),('c13_front',24),('d6_two',30),('l6_wind',20),('d5_front',24),('c1_door',26),('f1_snout',22),('c14_away',30),('c7_sofa',24),('c4_under',30),('c10_near',20),('f3_low',26),('f5_back',28),('l2_above',32),('l5_under',26),('l13_front',58),('d2_under',28),('d4_front',38)]
