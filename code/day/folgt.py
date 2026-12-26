"""folgt.py: "It followed me home". python3 folgt.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/folgt.mp4
The sea is a dog. At night the moon takes it for a walk, in the day it's tied to a post. She throws it a ball. So it wants to play. But she has to go home. But the knot isn't very good. So it follows her.
But where the sea goes, all of it goes. So the town's under water and the beach has nothing in front of it. It only listens to him, but he's asleep up there. But he's round. And she has thrown a ball before"""
from meer import *
YG=1000
def KZ(c,z,x,y,a=0.): c.translate(960,540);a and c.rotate(math.degrees(a));c.scale(z,z);c.translate(-x,-y)
def NAH(c,t,L,*g):
    for a,b,z,x,y in L:
        if a<=t<b: return KZ(c,z*(1+.0012*(t-a)),x,y)
    KZ(c,*g)
def ruckeln(t,*T,s=16.):
    v=[(math.exp(-(t-a)*.24),t-a) for a in T if t>=a]
    if not v: return (0.,0.)
    e,d=max(v);return (s*e*sin(d*2.5),s*e*cos(d*2.1)*.8)
def an(c,x,y,s,f,q,t,S=1.,fx=1,**k): c.save();c.translate(x,y);c.scale(s*fx,s);o=f(c,q,t,S,**k);c.restore();return (x+o[0]*s*fx,y+o[1]*s) if isinstance(o,tuple) else o
def blaschen(c,x,y,t,n=3,s=1.):
    for i in range(n): u=((t+i*14)%42)/42.;Pic(c).fill(ell(x+u*40*s+10*sin(t*.3+i),y-u*120*s,(6+12*u)*s,(6+12*u)*s),'#FFFFFF',.75)
def funken(c,x,y,d,r=70.,n=8,cl='#FFFFFF',w=9.):
    if 0<=d<7: G=Pic(c);[G.line([polar((x,y),a,r*(.5+.16*d)),polar((x,y),a,r*(.8+.26*d))],w*(1-d/7.)+1.5,cl,(.9,.3),sm=False) for a in [i*2*pi/n+.2 for i in range(n)]]
def arm_b(q,x=70.,y=-150.): return dict(hr=(x,y),ar=-.2,kr='griff',br=-1,**q)
def trag(c,P,t,r=38.,dx=20.,dy=-12.,**k): o=P.draw(c,t,**k);w=P.welt(t,(o['hr'][0][0]+dx,o['hr'][0][1]+dy));ball(Fl(c,k.get('S',1.),k.get('tint'),k.get('tk',0.)),w[0],w[1],r*P.sc,.3);return w
SITZ=dict(head=(20.,-350.))
# ================================================================== 1  walkies (0-70)
def n1(t):
    g=sin(pi*lin(36,58,t));kn=.5+.5*sin(t*.10)
    def go(c):
        KZ(c,1.02+.06*sm(0,70,t),980,560);strand(c,t,760+16*sin(t*.07),nacht=.9)
        mond(c,1360,300+6*sin(t*.07),165,t,lid=(lerp(.35,1.,g),)*2,mouth='offen' if g>.25 else 'smile',J=.6+1.1*g,px=-.8,py=.6,cap=.12*sin(t*.08));o=an(c,520,900,.98,meer,dict(L=[(-560,-10),(-420,-60),(-240,-90),(-60,-96),(60,-100)],R=[60,100,112,96,70],head=(120.,-128.+5*sin(t*.10)),tilt=.10,lid=(1.,1.) if t<44 else (.5,.5),mund='zu',ohr=1.,pf=((-10.,0.,-60),(130.,6.,-50)),schw=(-560.,-60.,-2.0,1.1),wedel=.35,wf=.12,hbo=40),t)
        h=(1180+10*sin(t*.09),520+6*sin(t*.12));leine(Fl(c),[o,(o[0]+150,o[1]+110),(980,760),h],t);s0=(1360-140,370);G=Fl(c);G.group([(tube([s0,(1190,440),h],[17,15,14]),'#A8B0DE')]+[(z,'#E9EDFB') for z in handp(h,1.9,'griff',2.4,-1)])
        t<44 and blaschen(c,730,730,t)
    return board(go)
# ================================================================== 2  sit. stay (0-74)
def n2(t):
    n=.9*(1-sm(34,70,t));my=lerp(330,1560,EASE['in'](lin(50,72,t)));kn=t>=26;w=(t-6)*.5 if 6<=t<26 else 0.;pat=max(0.,sin((t-32)*.9)) if 32<=t<46 else 0.
    def go(c):
        KZ(c,1.12,960,600);strand(c,t,700+14*sin(t*.07),nacht=n,h=.18*sm(40,70,t));G=Fl(c);u=sm(52,74,t);u>0 and sonne(c,1760,760-380*u,130,t,px=-.6,py=.2,lid=(.3,.3),mouth='smile')
        o=an(c,520,960,1.02,meer,dict(head=(20.,-340.+16*pat),lid=(.1,.1) if not 32<=t<46 else (1.,1.),froh=1 if 32<=t<46 else 0,px=.8 if t<50 else .5,py=-.4 if t<50 else lerp(-.4,.9,sm(50,66,t)),mund='hechel' if t<50 else 'zu',J=.7+.2*sin(t*1.1),ohr=.8 if t<50 else .2,wedel=1. if t<50 else .15,wf=.9),t)
        pfahl(G,1090,980,1.12,knoten=1 if kn else 0);mx,my_=1370,my;mond(c,mx,my_,185,t,lid=(.45,.45) if t<48 else (.8,.8),mouth='smile' if t<44 else 'zu',px=-.8,py=.8,tag=.35*sm(40,70,t))
        P=(1090,980-150*1.12);h1=(P[0]+40*cos(w)+30*(not kn),P[1]+18*sin(w)-10) if t<30 else (lerp(1130,560,EASE['soft'](lin(30,35,t))),lerp(800,560-10,EASE['soft'](lin(30,35,t)))+22*pat) if t<46 else (lerp(560,1250,sm(46,52,t)),lerp(550,my_+90,sm(46,52,t)));h2=(P[0]+70-34*cos(w),P[1]+34-14*sin(w)) if t<28 else (lerp(1160,1560,sm(28,34,t)),lerp(846,my_+130,sm(28,34,t)))
        leine(G,[o,(o[0]+130,o[1]+150),(960,930),(P[0]-10,P[1])] if t>=26 else [o,(o[0]+130,o[1]+150),(980,900),h1],t)
        for s0,h,sg in(((mx-150,my_+80),h1,-1),((mx-40,my_+160),h2,1)): e=((s0[0]+h[0])/2+10,(s0[1]+h[1])/2+40);G.group([(tube([s0,e,h],[18,16,15]),'#A8B0DE')]+[(z,'#E9EDFB') for z in handp(h,atan2(h[1]-e[1],h[0]-e[0]),'griff' if t<28 else 'ruhe',2.5,sg)])
        funken(c,P[0]+8,P[1],t-26,60.)
    return board(go)
# ================================================================== 3  what's that (0-66)
def d1(t):
    # her ball: up, up, and away
    if t<30: k=(t%10)/10.;bp=(1452,900-190*4*k*(1-k)+60*0,0.);st=1-.25*(k<.1 or k>.9)
    else: u=lin(30,46,t);bp=(lerp(1420,846,EASE['out'](u)),lerp(930,922,u)-60*abs(sin(u*7))*(1-u),-u*9);st=1.
    ho=EASE['pop'](lin(44,52,t));P_=Sie([(0,lambda t:dict(hr=(66.,-190.+30*sin(t*.628)),ar=.6,kr='flach',yaw=.5,px=.5,py=.5+.4*sin(t*.628),mouth='smile',head=(2.,-262.+4*sin(t*.628)))),(27,dict(pel=(-14.,-108.),chest=(-24.,-168.),head=(-30.,-256.),fr=(-50.,-40.,-.6),hr=(40.,-180.),hl=(-70.,-190.),yaw=.6,px=.6,py=.8,mouth='zaehne'),3,'soft'),(30,dict(pel=(6.,-104.),chest=(-6.,-168.),head=(-10.,-254.),fr=(86.,-60.,-.7),hr=(-50.,-200.),hl=(60.,-190.),yaw=.7,px=.7,py=.4,mouth='offen'),2,'snap'),(42,dict(yaw=.6,px=.7,py=.4,mouth='zu'),6,'soft')],x=1540.,y=1000.,sc=1.22,face=-1)
    def go(c):
        NAH(c,t,[(47,66,2.0,760,820)],1.08,1080,640);strand(c,t,800+16*sin(t*.09));G=Fl(c);sonne(c,300,190,110,t,px=.5,py=.6,lid=(.3,.3));pfahl(G,1130,890,.86)
        if t>=20:                                                # only the top of its head
            y=lerp(150,0,ho if t>=44 else .52*sm(20,30,t));c.save();c.clipRect(skia.Rect.MakeLTRB(-200,-200,2200,890));meerkopf(G,{**M0,'head':(620.,870.+y),'k':.86,'ohr':lerp(1.,-1.,ho),'px':.9 if t<56 else .8,'py':.5 if t<56 else -.6,'lid':(.0,.0),'pr':lerp(.8,1.25,ho),'mund':'zu'},t);c.restore();schaumlinie(G,[(480+i*20,884+4*sin(i+t*.2)) for i in range(17)],11.,t)
        G.fill(ell(bp[0],1006 if t<30 else 966,40,7),'#E8C48A');ball(G,bp[0],bp[1]+20,44,bp[2],1/st,st);P_.draw(c,t)
    return board(go)
# ================================================================== 4  it brings it back (0-70)
def d2(t):
    zu=lin(10,24,t);bx=lerp(850,1390,EASE['out'](zu));auf=EASE['pop'](lin(34,42,t));sn=EASE['snap'](lin(7,11,t))*(1-sm(14,24,t))
    P_=Sie([(0,dict(yaw=.6,px=.8,py=.6,mouth='zu')),(18,dict(yaw=.6,px=.4,py=.95,nod=.5,mouth='zu'),4,'soft'),(28,dict(yaw=.6,px=.9,py=.1,mouth='o',brow=8.,head=(-4.,-264.)),3,'snap'),(40,dict(yaw=.6,px=.9,py=-.5,mouth='o',lid=(-.2,-.2),brow=14.,head=(-12.,-266.),hl=(-60.,-170.),hr=(50.,-170.),kl='offen',kr='offen'),3,'snap'),(56,dict(yaw=.6,px=.9,py=-.4,mouth='grins',lid=(0.,0.),brow=6.,hl=(-34.,-190.),hr=(34.,-190.),kl='faust',kr='faust',al=-1.2,ar=-1.9),5,'pop')],x=1480.,y=1000.,sc=1.25,face=-1)
    def go(c):
        NAH(c,t,[(0,17,1.9,870,800),(24,35,2.5,1470,715)],1.12,1000,620);strand(c,t,800+40*sn+14*sin(t*.09));G=Fl(c);pfahl(G,1130,890,.86)
        if t<34: c.save();c.clipRect(skia.Rect.MakeLTRB(-200,-200,2200,930));meerkopf(G,{**M0,'head':(620.+90*sn,870.+36*sn),'k':.86,'ohr':-1.+.8*sn,'px':.9,'py':.5 if t<16 else -.4,'lid':(0.,0.),'pr':1.2,'tilt':.12*sn},t);c.restore();schaumlinie(G,[(480+i*20,884+4*sin(i+t*.2)) for i in range(17)],11.,t)
        else:
            o=an(c,560,960,1.06,meer,dict(head=(20.,-350.+500*(1-auf)),L=None if auf>.98 else [(-330,-30+300*(1-auf)),(-250,-84+300*(1-auf)),(-130,-120+400*(1-auf)),(-10,-190+460*(1-auf)),(0,-230+500*(1-auf)),(0,-320+500*(1-auf))],R=None if auf>.98 else [40,96,126,112,86,64],pf=None if auf<.9 else M0['pf'],mund='hechel',J=.8+.25*sin(t*1.2),ohr=lerp(-1.,.7,sm(40,50,t)),px=.8,py=.1,lid=(0.,0.),wedel=1.,wf=1.1,schw=(-330.,-120.+400*(1-auf),-2.2,1.05),tilt=.08*sin((t-46)*.35)*(t>46)),t);auf>.8 and leine(G,[o,(o[0]+120,o[1]+150),(1000,900),(1130,760)],t);spritz(c,560,900,t-35,26,30.,3,1.5)
        ball(G,bx,936,44,bx*.02);P_.draw(c,t)
    return board(go)
# ================================================================== 5  fetch (0-100)
def wurf(a,**k):
    """she throws with everything she has. a: when it leaves her hand"""
    return [(a-14,dict(yaw=.4,px=.7,mouth='zaehne',hr=(-70.,-260.),ar=-2.2,kr='griff',hl=(70.,-190.),kl='offen',al=-.4,pel=(-26.,-100.),chest=(-44.,-160.),head=(-50.,-246.),fl=(-50.,0.,0.),fr=(40.,-34.,-.4),ang=.3),6,'soft'),(a-2,dict(yaw=.8,px=.9,mouth='schrei',hr=(110.,-230.),ar=-.1,kr='offen',hl=(-80.,-130.),pel=(22.,-98.),chest=(40.,-156.),head=(60.,-240.),fl=(-70.,-14.,.8),fr=(56.,0.,0.),ang=.3),3,'snap'),(a+7,dict(yaw=.7,px=.9,py=-.3,mouth='offen',hr=(60.,-250.),ar=-1.8,kr='flach',hl=(-54.,-108.),**k),7,'soft')]
def d3(t):
    A=16;lauf_=lin(24,44,t);rueck=lin(57,72,t);weg=t>=44 and t<62;da=t>=72
    P_=Sie([(0,dict(hr=(60.,-200.),kr='griff',yaw=.6,px=.7,mouth='grins'))]+wurf(A)+[(46,dict(yaw=.5,px=.8,py=.3,mouth='zu',hr=(56.,-108.)),4,'soft'),(56,dict(yaw=.5,px=.8,py=-.1,mouth='o',lid=(-.2,-.2),brow=12.,head=(-6.,-258.)),3,'snap'),(65,dict(yaw=.5,px=.8,py=-.6,mouth='zaehne',lid=(1.,1.),hl=(-50.,-220.),hr=(50.,-226.),kl='offen',kr='offen',al=-1.6,ar=-1.4,pel=(0.,-86.),chest=(0.,-146.),head=(0.,-222.),sq=.92),3,'snap'),(74,dict(yaw=0.,px=0.,py=0.,mouth='zu',lid=(1.,1.),haar=(0.,40.),hl=(-60.,-104.),hr=(62.,-104.),kl='offen',kr='offen',al=2.4,ar=.7),2,'snap'),(82,dict(yaw=.0,px=0.,py=0.,mouth='zu',lid=(0.,0.),haar=(0.,40.),hl=(-60.,-104.),hr=(62.,-104.),kl='offen',kr='offen',al=2.4,ar=.7),2,'snap'),(88,dict(yaw=.5,px=.8,py=-.3,mouth='offen',J=1.3,lid=(1.,1.),froh=1,haar=(0.,20.),hl=(-40.,-240.),hr=(50.,-250.),kl='faust',kr='faust'),4,'pop')],x=1420.,y=1000.,sc=1.25,face=-1)
    def go(c):
        sh=ruckeln(t,72,s=26.);zi=sm(28,44,t)*(1-sm(60,68,t));KZ(c,1.08-.12*zi,lerp(980,860,zi)+sh[0],620+sh[1]);le=1. if 40<=t<66 else 0.;strand(c,t,800+14*sin(t*.09) if t<30 else lerp(800,-2200,EASE['in'](lin(30,44,t))) if t<44 else lerp(-2200,860,EASE['in'](lin(62,72,t))),leer=1. if 30<=t<72 else 0.);G=Fl(c)
        if 34<=t<72:                                             # nobody told them
            k=EASE['pop'](lin(42,48,t));c.save();c.translate(420,800);c.rotate(math.degrees(-.34*k));G.group([(blob([(-150,-60,0),(150,-70,0),(110,10),(-100,14)]),'#F22E4E')],[(R4(-200,-66,400,24),'#FFFFFF'),(R4(-200,-10,400,40),'#B01850')]);G.group([(R4(-8,-200,12,150),'#C98A5A'),(poly([(8,-196),(100,-90),(8,-90)]),'#FFFFFF')]);c.restore()
            for i,(x,y) in enumerate(((760,900),(180,900),(620,760))): j=max(0.,sin((t-44)*.7+i*1.6))*(t>=44);fischchen(G,x,y-60*j,1.2,('#FF8A3A','#FFC72E','#FF7FB8')[i],'#D9602A',(.5*sin(t*1.1+i)),t)
        if t<44:
            u=EASE['in'](lauf_);q=dict(mund='hechel',J=.9,ohr=.5,px=.9,wedel=1.,wf=1.1,tilt=0.) if t<24 else None
            if t<A: o=an(c,560,960,1.02,meer,{**q,'head':(20.,-350.+14*sin(t*.9)),'py':-.3},t);leine(G,[o,(o[0]+120,o[1]+150),(1000,900),(1130,760)],t)
            elif t<26: an(c,560,960,1.02,meer,dict(mund='offen',ohr=-.8,px=-.9,py=-.7,tilt=-.3,head=(-20.,-340.),wedel=0.),t)
            else: x=lerp(300,-1700,u);an(c,x,900,1.02,meer,dict(L=[(700-300*u,60),(480,-60-60*sin(t*.9)),(200,-150),(-40,-170-40*sin(t*.9+1.)),(-160,-240)],R=[60,120,130,110,70],head=(-90.,-260.),mund='offen',ohr=.2,px=.9,schw=(620.,-60.,-2.6,1.2),pf=((-60.,30.,-190),(90.,60.,-170))),t,fx=-1);spritz(c,700+x*.2,900,t-27,24,30.,5,1.6)
            if t>=A: d=t-A;x_,y_=1290-d*62,690-d*34+d*d*1.1;y_<620 and ball(G,x_,y_,max(10.,44-d*1.7),-d*.5)
        if 57<=t<74:                                             # here it comes
            u=rueck**1.7;an(c,lerp(-900,980,u),lerp(800,1020,u),lerp(.45,1.6,u),meer,dict(L=[(-1300,40),(-900,-60),(-520,-120-70*sin(t*1.1)),(-220,-190),(-40,-250)],R=[260,260,220,170,100],head=(40.,-330.),mund='ball',ohr=-.9,px=.9,lid=(-.1,-.1),pr=1.3,brow=8.,pf=((-60.,-60.,-190),(80.,-110.,-190)),schw=None),t);spritz(c,lerp(-600,1200,u),940,max(0,t-66),20,34.,7,1.8)
        if da:
            o=an(c,560,960,1.06,meer,dict(mund='hechel',J=.9+.2*sin(t*1.2),px=.9,py=.1,wedel=1.,wf=1.2,ohr=.6,head=(20.,-350.+10*sin(t*.6)),tilt=.10*sin(t*.3)),t);leine(G,[o,(o[0]+120,o[1]+150),(1000,900),(1130,760)],t)
        trag(c,P_,t,36.,16.,-22.) if t<A else P_.draw(c,t);pfahl(G,1130,890,.86) if t<44 or da else pfahl(G,1130,890,.86)
        if da:                                                   # and that's how it's done
            h=P_.welt(t,(0.,-372.)) if t<88 else P_.welt(t,(0.,-376.));c.save();c.translate(h[0]+10,h[1]+8);G.group([(poly([polar((0,0),-pi/2+i*pi/5,(46 if i%2==0 else 20)) for i in range(10)]),'#FF8A3A')],[(poly([(-60,-60),(-8,-60),(-20,60),(-60,60)]),'#D9602A')]);[G.fill(ell(sg*8,-4,3.4,4.4),TIN) for sg in(-1,1)];c.restore();ball(G,1300,950,44,.4);[G.fill(ell(1420+u+4*sin(t+u),(760+((t*7+u*3)%260)),6,9),WAH) for u in(-90,-50,40,86)] if t<92 else None;spritz(c,1300,980,t-72,46,38.,9,2.)
    return board(go)
# ================================================================== 6  bigger (0-84)
def dampfer(G,x,y,s=1.,a=0.,t=0):
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(blob([(-330,-110,0),(330,-130,0),(280,20),(-270,24),(-330,-40)]),'#2B3A8A')],[(R4(-400,-20,800,70),'#F22E4E'),(R4(-400,-140,800,26),'#FFFFFF')]);G.group([(R4(-190,-190,380,80),'#FFFFFF'),(R4(-130,-250,240,64),'#FFFFFF')],[(R4(-190,-190,60,150),'#C9B8E8')]+[(ell(-140+i*56,-150,12,12),'#3A4E9A') for i in range(6)]);[G.group([(poly([(u,-250),(u+54,-250),(u+46,-360),(u-6,-360)]),'#F22E4E')],[(R4(u-20,-330,90,30),'#FFFFFF')]) for u in(-90,10)];[G.fill(ell(-60+u*100-30*v,-390-v*40-((t*2)%20),26+v*8,22+v*7),'#FFFFFF',.9-.2*v) for u in(0,1) for v in(0,1,2)];c.restore()
def leuchtturm(G,x,y,s=1.,a=0.,t=0):
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(poly([(-70,0),(70,0),(44,-420),(-44,-420)]),'#FFFFFF')],[(poly([(-80,-k*105),(80,-k*105),(76,-k*105-52),(-76,-k*105-52)]),'#F22E4E') for k in range(4)]+[(poly([(-90,20),(-34,20),(-16,-440),(-90,-440)]),'#7A5FC8',.35)]);G.group([(R4(-60,-436,120,18),'#2B3A8A'),(R4(-34,-500,68,66),'#FFE88A'),(poly([(-46,-498),(46,-498),(0,-552)]),'#F22E4E')]);b=sin(t*.35);G.fill(poly([(0,-468),(700*b,-560),(700*b,-380)]),'#FFF6C8',.5);c.restore()
def d4(t):
    i=t//28;T=t%28;kommt=EASE['out'](lin(8,14,T));x=lerp(-700,520,kommt)
    P_=Sie([(0,dict(yaw=.8,px=.9,py=-.3,mouth='offen',hr=(110.,-226.),ar=-.2,kr='offen',hl=(-80.,-130.),pel=(20.,-98.),chest=(36.,-158.),head=(54.,-242.),fl=(-66.,-10.,.7),fr=(56.,0.,0.))),(9,dict(yaw=.6,px=.9,py=-.7,mouth='o',lid=(-.2,-.2),brow=14.,hl=(-70.,-190.),hr=(70.,-190.),kl='offen',kr='offen'),2,'snap'),(17,[dict(yaw=.6,px=.9,py=-.4,mouth='offen',lid=(1.,1.),froh=1,hl=(-20.,-196.),hr=(24.,-196.),al=-1.,ar=-2.),dict(yaw=.5,px=.9,py=-.8,mouth='zaehne',hl=(-60.,-104.),hr=(60.,-240.),ar=-2.,kr='flach'),dict(yaw=.4,px=.9,py=-.9,mouth='zaehne',lid=(-.2,-.2),pr=.6,brow=14.,hl=(-60.,-104.),hr=(56.,-104.),kl='offen',kr='offen')][i],3,'pop')],x=1470.,y=1000.,sc=1.2,face=-1)
    def go(c):
        sh=ruckeln(T,14,s=14.+12*i);KZ(c,(1.05,.92,.80)[i],(1000,940,900)[i]+sh[0],(620,540,470)[i]+sh[1]);strand(c,t,lerp(-1500,820,kommt),leer=1.);G=Fl(c);pfahl(G,1130,890,.86)
        i>=1 and (c.save(),c.translate(1880,900),c.rotate(-16),G.group([(blob([(-120,-50,0),(120,-56,0),(90,10),(-80,12)]),'#F22E4E')],[(R4(-200,-54,400,20),'#FFFFFF')]),c.restore());i>=2 and leuchtturm(G,-160,800,1.0,-.12,t)
        T<9 and ball(G,1300-T*90,680-T*40+T*T*2.,max(12,42-T*3.),-T*.6)
        if T>=7:
            o=an(c,x,960,1.1+.12*i,meer,dict(head=(20.,-350.+(20*math.exp(-max(0,T-14)*.3)*sin((T-14)*1.4) if T>=14 else 0)),mund='ball',ohr=(-.4,-.1,.7)[i],px=.9,py=(-.2,-.5,-.95)[i],lid=(0.,0.),wedel=1.,wf=1.2,brow=6.*i),t);s=1.1+.12*i;H=(x+20*s,960-350*s-104*s+(20*math.exp(-max(0,T-14)*.3)*sin((T-14)*1.4)*s if T>=14 else 0));sw=.07*sin(t*.5)
            if i==0: c.save();c.translate(H[0]-6,H[1]+4);c.rotate(math.degrees(sw));G.group([(blob([(-120,-50,0),(120,-56,0),(90,10),(-80,12)]),'#F22E4E')],[(R4(-200,-54,400,20),'#FFFFFF'),(R4(-200,-8,400,40),'#B01850')]);c.restore()
            if i==1: leuchtturm(G,H[0]-6,H[1]+8,1.,sw,t)
            if i==2: dampfer(G,H[0],H[1]+4,1.15,sw,t)
            spritz(c,x+240,940,T-14,22,30.,i+3,1.6)
        P_.draw(c,T)
    return board(go)
# ================================================================== 7  but it's lunch (0-60)
def d5(t):
    if t<16: return board(lambda c:(KZ(c,1.75,1330,360),stadt(c,t,glocke=24*sin(t*.55),hinten=None)))
    T=t-16;gx=1300+0*T+230*0
    P_=Sie([(0,dict(yaw=.6,px=.5,py=-.7,mouth='o',hr=(60.,-190.),kr='griff',ar=-.4)),(8,dict(yaw=.5,px=.8,py=-.1,mouth='traurig',brow=6.,hr=(60.,-180.),kr='griff',ar=-.4),4,'soft'),(15,lambda t:dict(yaw=.5,px=.8,py=-.1,mouth='smile',hl=(-40.+16*sin(t*.9),-290.),al=-1.6,kl='offen',hr=(60.,-180.),kr='griff',ar=-.4),4,'soft')],x=1420.,y=1000.,sc=1.22,face=-1)
    geh=T>=28;Q_=Sie([(0,lambda t:dict(lauf(t,18.,8.,36.),hr=(60.,-180.),kr='griff',ar=-.4,mouth='zu',lid=(.2,.2)))],x=lambda t:1440.+15*(t-28),y=1000.,sc=1.22)
    def go(c):
        NAH(c,t,[(46,60,2.0,640,640)],1.10,1000,620);strand(c,t,800+14*sin(t*.09));G=Fl(c);pfahl(G,1130,890,.86);zieh=EASE['pop'](lin(30,36,T));o=an(c,560+40*zieh,960,1.06,meer,dict(head=(20.+46*zieh,-350.+20*zieh),mund='hechel' if T<8 else 'traurig',px=.9,py=.05,ohr=lerp(.4,1.,sm(6,16,T)),wedel=1.*(1-sm(6,18,T)),lid=(0.,0.) if T<12 else (.12,.12),pr=lerp(1.,1.45,sm(10,20,T)),tilt=.16*sm(12,22,T),brow=8*sm(10,20,T)),t)
        leine(G,[o,(o[0]+110,o[1]+lerp(150,36,zieh)),(1010,lerp(900,790,zieh)),(1130,760)],t);trag(c,Q_ if geh else P_,T)
    return board(go)
# ================================================================== 8  not a very good knot (0-52)
def d6(t):
    auf=EASE['snap'](lin(14,19,t));fall=EASE['in'](lin(19,26,t))
    def go(c):
        NAH(c,t,[(28,52,1.85,640,640)],2.7,1096,790);strand(c,t,800+14*sin(t*.09));G=Fl(c);pfahl(G,1130,890,.86,knoten=1 if t<16 else 0);z=1-.0;zit=3*sin(t*2.6)*(t<14)
        q=dict(head=(66.+zit*.3,-330.),mund='traurig',px=.9,py=.05,ohr=1.,lid=(.12,.12),pr=1.45,tilt=.16) if t<30 else dict(head=(20.,-340.),mund='zu',px=.8,py=.95,ohr=.2,lid=(.1,.1),pr=1.1) if t<38 else dict(head=(20.,-352.),mund='zu' if t<44 else 'hechel',px=.0 if t<44 else .9,py=-.0,ohr=-1.,lid=(0.,0.),pr=1.2,brow=8.,wedel=1. if t>=44 else 0.,wf=1.2)
        o=an(c,600 if t<19 else 570,960,1.06,meer,q,t)
        if t<16: leine(G,[o,(o[0]+110,o[1]+36+zit),(1010,790+zit),(1130,760)],t);k=1+.5*sm(4,14,t);[G.group([(ell(1130+u*k,765+v*k,a*k,b*k,an_),'#FFE9A0')],[(ell(1130+u*k-6,765+v*k+8,a*k,b*k,an_),'#E8C060')]) for u,v,a,b,an_ in((0,0,28,10,.1),(0,13,27,9,-.1),(22,3,20,12,.9),(24,16,17,10,-.7))] if t>4 else None
        else: e=(lerp(1130,980,auf)-60*fall,lerp(760,730,auf)+210*fall);leine(G,[o,(o[0]+110,o[1]+lerp(60,170,fall)),(lerp(1000,900,fall),lerp(780,950,fall)),e],t);funken(c,1130,760,t-16,44.,7,w=6.)
    return board(go)
# ================================================================== 9  is there somebody (0-136)
def zeitung(G,x,y,s=1.,a=0.):
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(poly([(-150,-110),(0,-96),(150,-110),(150,100),(0,114),(-150,100)]),'#F6F0E4')],[(poly([(-150,-110),(0,-96),(0,114),(-150,100)]),'#DAD0DC')]+[(R4(-130+sg*146,-84+k*30,(104,84,108,70,96,60)[k],10),'#A8A0B8') for k in range(6) for sg in(0,1)]);c.restore()
def strohhut(G,x,y,s=1.,a=0.): G.group([(move(blob([(-90,0),(0,-16),(90,0),(0,14)]),x,y,a,s),'#F2DFA8'),(move(blob([(-46,0,0),(-40,-52),(0,-62),(40,-52),(46,0,0)]),x,y,a,s),'#F2DFA8')],[(move(R4(-60,-22,120,18),x,y,a,s),'#17BFB4'),(move(R4(-120,-90,80,140),x,y,a,s),'#D9BE80')])
def e1(t):
    G1=((0,28),(50,72),(92,103));sch=sum(min(b,max(a,t))-a for a,b in G1);X=80+sch*9.;geht=any(a<=t<b for a,b in G1)
    P_=Sie([(0,lambda t:dict(lauf(t,16.,9.,40.),hr=(60.,-180.),kr='griff',ar=-.4,mouth='smile',lid=(.1,.1))),(28,dict(yaw=.7,px=.1,py=-.3,mouth='zu',hr=(60.,-180.),kr='griff',ar=-.4),3,'snap'),(35,dict(yaw=-.8,px=-.8,py=-.1,mouth='zu',hr=(60.,-180.),kr='griff',ar=-.4,tilt=-.06),4,'snap'),(44,dict(yaw=-.8,px=-.8,py=-.1,mouth='schief',lid=(.4,.1),hr=(60.,-180.),kr='griff',ar=-.4,tilt=-.12),4,'soft'),(50,lambda t:dict(lauf(t,16.,9.,40.),hr=(60.,-180.),kr='griff',ar=-.4,mouth='zu',lid=(.1,.1)),3),(72,dict(yaw=-.9,px=-.9,py=-.1,mouth='zaehne',hr=(60.,-180.),kr='griff',ar=-.4,ang=.3,head=(-10.,-256.),chest=(-8.,-168.)),2,'snap'),(82,dict(yaw=-.9,px=-.9,py=-.1,mouth='schief',lid=(.45,.45),ang=.0,hr=(60.,-180.),kr='griff',ar=-.4),5,'soft'),(92,lambda t:dict(lauf(t,16.,7.,34.),hr=(60.,-180.),kr='griff',ar=-.4,mouth='zu',lid=(.45,.45)),3),(103,dict(yaw=.7,px=.2,py=.0,mouth='zu',hr=(60.,-180.),kr='griff',ar=-.4),3,'snap'),(110,dict(yaw=.0,px=.0,py=.0,mouth='zu',lid=(.3,.3),hr=(60.,-180.),kr='griff',ar=-.4),4,'soft'),(118,dict(yaw=-.75,px=-.9,py=-.35,mouth='zu',lid=(.0,.0),hr=(60.,-180.),kr='griff',ar=-.4),5,'soft'),(128,dict(yaw=-.75,px=-.9,py=-.4,mouth='zaehne',lid=(-.2,-.2),pr=.6,brow=14.,hr=(60.,-180.),kr='griff',ar=-.4,head=(12.,-262.),chest=(8.,-172.)),2,'snap')],x=1320.,y=1010.,sc=1.18)
    leis=(0<=t<30) or (50<=t<71) or (92<=t<106)
    def go(c):
        NAH(c,t,[(118,136,2.15,1190,740)],1.14,960,620);gasse(c,1.,X,0.,t);G=Fl(c)
        # tiptoe
        nah=360*sm(92,106,t);sx=520+(60 if 50<=t<72 else 0)+nah
        def schleich():
            p=t*.42;a_,b_=max(0.,sin(p)),max(0.,-sin(p));an(c,sx,1000,.98,meer,dict(L=[(-1500,-60),(-1000,-90),(-620,-150-20*sin(p*2)),(-300,-170),(-60,-190),(60,-260)],R=[230,190,150,122,96,70],head=(110.,-350.-8*sin(p*2)),mund='zu',px=.9 if (t//9)%2 else -.2,py=.0,ohr=-.2,lid=(.05,.05),pf=((-30.+90*b_,-90.*b_,-170),(100.+90*a_,-90.*a_,-190)),schw=None,tilt=.04),t)
        if leis or 71<=t<74 and 0: schleich()
        elif 30<=t<50:                                           # that has always been there
            x,y=600,1010;q=dict(M0,head=(x+10.,y-330.),k=.86,tilt=-.42,ohr=.9,lid=(1.,1.),mund='o');G.group([(tube([(x-20,y-60),(x-14,y-250)],[74,58]),WA)],[(tube([(x-46,y-40),(x-40,y-250)],[56,40]),WAD)]);meerkopf(G,q,t);h=(x+130,y-420)
            for k in range(3): P=[(h[0]+(60+34*k)*u*2.2,h[1]-(150+26*k)*4*u*(1-u)*1.1+330*u*u) for u in np.linspace(0,1,9)];G.line(P,13.-2*k,WAH if k else '#FFFFFF',(.8,.5))
            [G.fill(ell(h[0]+(60+34*k)*((t*.05+k*.3)%1.)*2.2,h[1]-(150+26*k)*4.4*((t*.05+k*.3)%1.)*(1-((t*.05+k*.3)%1.))+330*((t*.05+k*.3)%1.)**2,9,11),'#FFFFFF') for k in range(3)]
            G.group([(blob([(x-250,y-96,0),(x+350,y-96,0),(x+300,y-20),(x+230,y+16,0),(x-150,y+16,0),(x-210,y-20)]),'#D8CFE6')],[(blob([(x-320,y-110,0),(x-60,y-110,0),(x-40,y+20,0),(x-320,y+20,0)]),'#A898CC'),(R4(x-300,y-100,700,22),'#F2ECFA')]);G.group([(ell(x+50,y-96,296,17),WA)],[(ell(x+30,y-92,220,9),WAH)]);spritz(c,h[0]+190,y-96,(t%12),7,9.,t//12,.8)
        elif 72<=t<92:                                           # and he's always read the paper
            an(c,330,1000,.96,dicker,dict(zeit=0,hut=1.,px=.9 if t<82 else -.2),t);an(c,640,1010,.98,meer,dict(head=(30.,-356.),mund='zu',ohr=1.,px=.9,lid=(.2,.2)),t);zeitung(G,790+3*sin(t*.4),700,1.08,.03*sin(t*.3));[G.group([(ell(x_,y_,34,26),WA)]+[(ell(x_-14+i*14,y_+14,11,10),FO) for i in range(3)]) for x_,y_ in((640,760),(944,756))];strohhut(G,676,556,1.0,-.10)
        elif t>=106:
            an(c,880,1010,.98,meer,dict(L=[(-1500,-60),(-1000,-90),(-560,-150),(-240,-190),(-20,-230),(30,-270)],R=[230,190,150,122,96,70],head=(96.,-330.),mund='hechel' if t>=126 else 'zu',J=.8+.2*sin(t*1.2),z=1.,px=.9,py=.1,ohr=.2,lid=(0.,0.),pr=1.2,pf=((-40.,0.,-170),(80.,0.,-190)),schw=None,tilt=.0),t)
        trag(c,P_,t)
    return board(go)
# ================================================================== 10  no (0-76)
TX=1845.6
def tuer(G,x,y=FY,auf=0.,cl='#2F9E94'):
    """her front door. auf: how far it's open"""
    if auf>0: G.fill(blob([(x-58,y,0),(x-58,y-170),(x,y-226),(x+58,y-170),(x+58,y,0)]),TIN);w=116*(1-auf);G.group([(poly([(x-58,y),(x-58,y-176),(x-58+w*.5,y-214*(1-.0)),(x-58+w,y-172),(x-58+w,y)]),cl)],[(poly([(x-90,y+10),(x-90,y-240),(x-46,y-230),(x-46,y+10)]),mixc(cl,TIN,.3))])
def e2(t):
    X=720;rein=lin(50,62,t);P_=Sie([(0,dict(yaw=-.7,px=-.8,py=-.2,mouth='zu',ang=.4,lid=(.15,.15),hl=(-150.,-190.),al=pi,kl='zeig',hr=(56.,-104.))),(5,lambda t:dict(yaw=-.7,px=-.8,py=-.2,mouth='offen',J=.8,ang=.5,lid=(.1,.1),hl=(-170.-14*max(0,sin(t*1.1)),-200.),al=pi+.1,kl='zeig',bl=-1,hr=(56.,-104.)),3,'snap'),(28,dict(yaw=-.6,px=-.8,py=.2,mouth='traurig',ang=-.3,lid=(0.,0.),hl=(-60.,-108.)),6,'soft'),(36,dict(yaw=-.4,px=-.5,py=.3,mouth='traurig',ang=-.4,brow=4.,hl=(-40.,-200.),kl='flach',al=-1.,head=(6.,-258.)),5,'soft'),(44,dict(yaw=.2,px=.0,py=.0,mouth='zaehne',lid=(1.,1.),hl=(-56.,-110.),tilt=.1),3,'snap')],x=lambda t:1010.+110*rein,y=lambda t:1000.-70*rein,sc=1.12)
    def go(c):
        NAH(c,t,[(18,36,2.1,520,690)],1.16,860,600);gasse(c,1.,X,0.,t);G=Fl(c);au=EASE['snap'](lin(47,52,t))*(1-EASE['snap'](lin(63,66,t)));dx=TX-X;au>.02 and tuer(G,dx,auf=.86*au)
        gibt=EASE['pop'](lin(18,24,t))*(1-sm(44,52,t));o=an(c,440,1000,1.0,meer,dict(head=(20.,-340.),mund='hechel' if t<6 or 18<=t<44 else 'traurig' if t>=44 else 'zu',J=.6,px=-.9 if 7<=t<17 else .9,py=0. if t<17 else -.2,ohr=.5 if t<44 else 1.,tilt=-.06 if 7<=t<17 else .10*gibt,lid=(0.,0.),pr=1.35 if t>=18 else 1.,brow=8. if t>=18 else 0.,pf=((-40.,0.),(lerp(60.,190.,gibt),-190.*gibt+20*sin(t*.4)*gibt,-150)),wedel=1. if t<44 else 0.,wf=1.1),t);leine(G,[o,(o[0]-40,o[1]+170),(o[0]-260,985),(o[0]-560,1000)],t)
        if t<62: q=P_;(trag(c,q,t) if rein<=.02 else (c.save(),c.clipRect(skia.Rect.MakeLTRB(-200,-200,dx+58,1400)) if rein>.5 else None,trag(c,q,t),c.restore() if rein>.0 else None)) if t<58 else None
        funken(c,dx,FY-120,t-65,120.)
    return board(go)
# ================================================================== 11  there's a hole in it (0-60)
def e3(t):
    X=720;dx=TX-X;kh=(dx+18,FY-70)
    def go(c):
        sh=(2*sin(t*2.3),0) if 34<=t<56 else (0,0);NAH(c,t,[(20,34,3.1,dx-60,790)],1.55,dx-250+sh[0],700);gasse(c,1.,X,0.,t);G=Fl(c);G.fill(ell(kh[0],kh[1],4.6,5.4),TIN);G.fill(poly([(kh[0]-2.6,kh[1]),(kh[0]+2.6,kh[1]),(kh[0]+4.6,kh[1]+13),(kh[0]-4.6,kh[1]+13)]),TIN)
        if t<34:
            kr=max(0.,sin(t*.95))*(t<16);se=sm(16,24,t);an(c,760,1000,1.0,meer,dict(head=(lerp(60.,96.,se),lerp(-340.,-176.,se)),tilt=.05*se,mund='traurig' if t<16 else 'zu',px=.9,py=.0 if t<16 else -.1,ohr=.9 if t<26 else -.4,lid=(.1,.1) if t<20 else (.6,.1),pr=1.2,pf=((-40.,0.),(lerp(210.,90.,se),(-150.-70*kr)*(1-se),-150)),wedel=.2 if t<26 else 1.),t)
        else:                                                    # it can do that. it's water
            u=EASE['in'](lin(34,40,t));f=lin(40,60,t);h=(lerp(870,kh[0]-8,u),lerp(824,kh[1]+4,u));wob=10*sin(t*1.5);d=lerp(1.,.30,sm(48,60,t))
            L=[(-900,940),(-300,930+wob),(200,900-wob),(560,860+wob),(820,840-wob),(kh[0]-90,kh[1]+10+wob*.5),(kh[0]-10,kh[1]+4)];R=[200*d,190*d,150*d,110*d,70*d,26*d,5.]
            if u<1: R=[200,190,150,120,90,60,34];L[-1]=h;L[-2]=(h[0]-90,h[1]+20)
            G.group([(tube(L,R),WA)],[(tube([(a-.3*r_,b+.5*r_) for (a,b),r_ in zip(L,R)],[r_*.78 for r_ in R]),WAD)]);Q=spline(L,20.);dd=np.linspace(0,1,len(Q));rr=np.interp(dd,np.linspace(0,1,len(R)),R);schaumlinie(G,[(float(p[0]),float(p[1]-r_*.98)) for p,r_ in zip(Q,rr)][:-6],13.*d,t*3)
            for i in range(5): v=(t*.03+i*.2)%1.;j=int(v*(len(Q)-1));fischchen(G,float(Q[j][0]),float(Q[j][1]),max(.12,min(.9,rr[j]/90.)),'#86E0F6','#5AC2EA',0,t,False)
            if u<1: meerkopf(G,{**M0,'head':h,'k':lerp(.95,.10,u),'px':.9,'mund':'zu','ohr':.6,'lid':(1.,1.)},t)
            else: spritz(c,kh[0]-4,kh[1],(t*3)%16,8,12.,t//5,.5,a0=-pi,a1=-1.6)
    return board(go)
# ================================================================== 12  lunch (0-120)
def zimmer(c,S=1.,t=0,tint=None,tk=0.):
    G=Fl(c,S,tint,tk);G.fill(R4(-300,-300,2600,1700),'#FFD7AE');G.fill(R4(-300,-300,2600,140+160),'#FFC792');[G.fill(R4(-300+i*220,0,14,900),'#FFCB9C') for i in range(12)];G.fill(R4(-300,900,2600,600),'#E08A5E');[G.fill(R4(-300,900+k*62,2600,6),'#C9744C') for k in range(5)];G.fill(R4(-300,884,2600,18),'#FFFFFF')
    G.group([(R4(300,190,300,330),'#7FD4F2')],[(R4(300,400,300,140),'#2CACE4')]);[G.fill(R4(*r),'#FFFFFF') for r in((284,174,332,16),(284,520,332,20),(284,174,16,350),(600,174,16,350),(442,190,14,330))];[G.group([(blob([(x0,170,0),(x0+90*sg,170,0),(x0+70*sg,340),(x0+20*sg,470),(x0,520,0)]),'#F22E4E')],[(R4(min(x0,x0+90*sg)+k*30,150,12,400),'#FF6E82') for k in range(3)]) for x0,sg in((276,1),(624,-1))]
    G.group([(R4(-60,640,420,40),'#FFFFFF'),(R4(-40,680,380,222),'#17BFB4')],[(R4(-60,664,420,16),'#C9D0EE'),(R4(140,690,8,220),'#0F8A86')]);G.group([(tube([(150,640),(150,560),(196,540),(232,566)],[11,11,11,10]),'#C9D0EE')]);G.group([(R4(118,600,64,14),'#A8B0DE')])
    G.group([(blob([(860,300),(1060,300),(1060,430),(860,430)]),'#8A5A34')]) if 0 else None
def e4(t):
    A,B,C_,D,E=12,30,46,62,68;hoch=EASE['soft'](lin(70,112,t));wy=lerp(1120,452,hoch) if t>=D+4 else 1400;auf=t>=D+4;bl=EASE['pop'](lin(56,59,t))*.5+EASE['pop'](lin(60,63,t))*.7 if t<D+4 else 0.
    ty=min(820.,wy+18*sin(t*.16)-10);kip=.05*sin(t*.16) if auf and wy<830 else 0.
    P_=Sie([(0,lambda t:dict(yaw=.0,px=.0,py=.7,mouth='zaehne' if (t//4)%2 else 'zu',lid=(.3,.3),hr=(40.,-190.+14*sin(t*.8)),kr='griff',ar=-1.4,hl=(-60.,-120.),kl='flach')),(15,dict(yaw=.4,px=.9,py=.3,mouth='zu',lid=(.1,.1),hr=(40.,-190.),kr='griff',ar=-1.4,hl=(-60.,-120.)),2,'snap'),(22,dict(yaw=.6,px=.9,py=.4,mouth='zaehne',lid=(.3,.3),ang=.4,hr=(170.,-170.),kr='flach',ar=1.4,hl=(-60.,-120.)),2,'snap'),(32,dict(yaw=-.8,px=-.9,py=-.1,mouth='zu',lid=(-.1,-.1),ang=.0,brow=6.,hr=(150.,-150.),kr='flach',ar=1.4,hl=(-60.,-120.)),2,'snap'),(48,dict(yaw=-.4,px=-.8,py=.2,mouth='o',lid=(-.1,-.1),brow=8.,hr=(130.,-150.),kr='flach',ar=1.4,hl=(-60.,-120.)),2,'snap'),(54,dict(yaw=.0,px=.0,py=.0,mouth='zu',lid=(.45,.45),brow=0.,hr=(80.,-120.),hl=(-70.,-120.)),4,'soft'),(59,dict(yaw=.8,px=.9,py=.0,mouth='o',lid=(-.2,-.2),pr=.7,brow=14.,hr=(80.,-120.),hl=(-70.,-120.)),2,'snap'),(D+3,dict(yaw=.6,px=.9,py=.1,mouth='schrei',lid=(-.2,-.2),pr=.6,brow=14.,hr=(90.,-260.),hl=(-90.,-260.),kl='offen',kr='offen',al=-2.,ar=-1.,haar=(-50.,-20.)),2,'snap'),(80,dict(pel=(0.,-60.),chest=(4.,-120.),head=(6.,-206.),yaw=.7,px=.8,py=-.2,mouth='zaehne',lid=(-.1,-.1),brow=10.,hr=(70.,-24.),hl=(-70.,-24.),kl='flach',kr='flach',fl=(-50.,0.,0.),fr=(54.,0.,0.)),5,'soft'),(104,dict(pel=(0.,-46.),chest=(4.,-100.),head=(6.,-176.),yaw=.6,px=.9,py=-.1,mouth='zu',lid=(.45,.45),brow=0.,hr=(70.,-24.),hl=(-70.,-24.),kl='flach',kr='flach',fl=(-50.,0.,0.),fr=(54.,0.,0.)),5,'soft')],x=960.,y=0.,sc=1.32)
    def go(c):
        sh=ruckeln(t,57,61,D+4,s=22.);NAH(c,t,[(13,28,1.95,1070,690)],1.0,960+sh[0],540+sh[1]);zimmer(c,1.,t);G=Fl(c)
        if not auf:                                              # the door. it's under pressure
            G.fill(blob([(1500,900,0),(1500,420),(1640,330),(1780,420),(1780,900,0)]),'#FFFFFF');b=60*bl;G.group([(blob([(1520,900,0),(1520-b*.6,660),(1520,430),(1640-b*.5,352-b*.2),(1760,430),(1760,900,0)]),'#2F9E94')],[(blob([(1500-b,900,0),(1500-b,300,0),(1566-b*.8,380),(1566-b,660),(1566,900,0)]),'#1F6E70'),(R4(1636-b*.4,340,8,560),'#1F6E70')]);G.fill(ell(1552-b*.5,660,14,14),'#FFC72E');k_=(1552-b*.5,700);G.fill(ell(*k_,7,8),TIN);G.fill(poly([(k_[0]-4,k_[1]),(k_[0]+4,k_[1]),(k_[0]+7,k_[1]+20),(k_[0]-7,k_[1]+20)]),TIN)
            if t>=50: l=EASE['snap'](lin(50,54,t));P=[(k_[0],k_[1]+4),(k_[0]-160*l,k_[1]-50*l+8*sin(t)),(k_[0]-380*l,k_[1]-40*l+90*l*l+10*sin(t*1.3))];G.line(P,18.,WAH,(.4,1.));spritz(c,*P[-1],(t*2)%18,10,14.,t//6,.8);G.fill(ell(1360,908,200*sm(50,62,t),16*sm(50,62,t)),WA)
        else: G.fill(blob([(1500,900,0),(1500,420),(1640,330),(1780,420),(1780,900,0)]),TIN)
        G.line([(1240,-60),(1240,170)],6.,TIN,(1,1),sm=False);la=.4*sin(t*.2)*(auf);c.save();c.translate(1240,170);c.rotate(math.degrees(la));G.group([(poly([(-30,0),(30,0),(110,80),(-110,80)]),'#FFC72E')],[(poly([(-120,-10),(-14,-10),(-46,90),(-120,90)]),'#D98A1E')]);G.fill(ell(0,86,30,20),'#FFF6C8');c.restore()
        # the tap
        if t>=B:
            u=EASE['pop'](lin(B,B+5,t))*(1. if not auf else max(0.,1-(t-D)/6.));u>.03 and (G.group([(tube([(232,574),(236,610),(250+20*u,640)],[10,14*u+2,26*u+2]),WA)]),meerkopf(G,{**M0,'head':(276.,650.),'k':.40*u,'px':.9,'mund':'hechel' if t>B+5 else 'zu','J':.9+.3*sin(t*1.2),'ohr':.3,'lid':(0.,0.)},t))
        # she, and what's on the table
        def tisch():
            c.save();c.translate(960,ty);c.rotate(math.degrees(kip));P_.y=lambda _:0.;c.save();c.translate(-960,190 if not auf else lerp(190,6,sm(D+4,D+14,t)));P_.draw(c,t);c.restore()
            def platte(): G.group([(R4(-330,0,660,26),'#FFFFFF'),(blob([(-330,20,0),(330,20,0),(330,96,0)]+[(330-55*k,(78 if k%2 else 100)) for k in range(1,12)]+[(-330,96,0)]),'#FFFFFF')],[(R4(-330+k*66,-4,30,130),'#F22E4E') for k in range(10)]);[G.group([(R4(x,96,26,(120 if auf else 1100-ty-96)),'#C98A5A')],[(R4(x,96,10,300),'#8A5A44')]) for x in(-300,274)] if not auf or 1 else None
            platte()
            if not auf:
                G.group([(ell(0,-6,92,18),'#FFFFFF')],[(ell(-20,-2,80,14),'#D8D0EE')]);G.group([(blob([(-70,-8,0),(-50,-44),(0,-58),(52,-42),(70,-8,0)]),'#FFD95A')],[(tube([(-50+k*24,-14),(-30+k*20,-44),(-6+k*18,-16)],[3,3,3]),'#E8A83A') for k in range(4)]);G.group([(blob([(-30,-46),(0,-66),(32,-46),(0,-34)]),'#F22E4E')])
                # a glass of water. only it isn't
                u=EASE['pop'](lin(A,A+5,t))*(1-EASE['snap'](lin(23,25,t)));u>.05 and (G.group([(tube([(200,-60),(200,-92*u-10)],[22,20*u+2]),WA)]),meerkopf(G,{**M0,'head':(202.,-108.*u-30*u),'k':.27*u,'px':-.9,'mund':'hechel','J':1.,'ohr':.2,'lid':(0.,0.)},t));G.group([(poly([(166,-96),(234,-96),(226,0),(174,0)]),'#D6F2FB')]);G.fill(poly([(169,-66),(231,-66),(226,-4),(174,-4)]),WA,.85);G.fill(poly([(176,-90),(186,-90),(190,-6),(182,-6)]),'#FFFFFF',.9);t>=24 and G.group([(ell(200,-100,52,9),'#FFFFFF')])
                v=EASE['pop'](lin(C_,C_+5,t));v>.05 and (G.group([(tube([(-210,-80),(-206,-130*v)],[20,18]),WA)]),meerkopf(G,{**M0,'head':(-204.,-150.*v),'k':.30*v,'px':.9,'mund':'hechel','J':1.,'ohr':.4,'lid':(0.,0.)},t));G.group([(blob([(-244,0,0),(-252,-50),(-232,-84,0),(-188,-84,0),(-168,-50),(-176,0,0)]),'#3E7FD0')],[(blob([(-280,10,0),(-280,-100,0),(-226,-90),(-232,-30),(-222,10,0)]),'#2A4FA0')]);v<.05 and [G.line([(-210,-84),(-210+a_,-150)],5.,'#3FA05A',(1,1)) or G.fill(ell(-210+a_,-158,15,15),cl) for a_,cl in((-30,'#FF7FB8'),(4,'#FFC72E'),(34,'#F22E4E'))]
            c.restore()
        tisch()
        if auf:                                                  # everything it's got
            flach(c,-300,2300,wy,t,r=18.,amp=16.);o=sm(D+4,D+9,t);sx=lerp(1900,1420,o);an(c,sx,wy+420,1.25,meer,dict(L=[(500,60),(260,-20),(80,-120),(0,-240)],R=[200,170,130,90],head=(-10.,-340.+14*sin(t*.3)),mund='hechel',J=.9+.2*sin(t*1.2),px=.9,py=.1,ohr=.6,lid=(0.,0.),pf=None,schw=None),t,fx=-1);flach(c,-300,2300,wy+60,t+9,r=0.,amp=18.);spritz(c,1560,780,t-D-4,46,44.,5,2.2,a0=-pi-.2,a1=-1.)
            for i,(x,cl) in enumerate(((200,'#FF8A3A'),(520,'#FFC72E'),(1700,'#FF7FB8'))): fischchen(G,(x+t*3)%2100-60,wy+190+60*sin(i*2.),1.3,cl,'#D9602A',0,t)
    return board(go)
# ================================================================== 13  and the others (0-84)
def schwimmer(c,t,X,wy):
    G=Fl(c);y=lambda x:wy+12*sin(x*.012+t*.10)
    def boje(x,f,s=1.,tief=0.):
        x-=X;(-500<x<2400) and (c.save(),c.translate(x,y(x)+tief+6*sin(t*.12+x)),c.rotate(math.degrees(.05*sin(t*.10+x))),c.scale(s,s),f(),c.restore())
    boje(520,lambda:(G.group([(blob([(-150,60,0),(-170,-120),(-120,-250),(-40,-250),(-30,-20),(130,-20),(150,60,0)]),'#8A5AB8')],[(blob([(-200,80,0),(-200,-260,0),(-130,-240),(-130,80,0)]),'#5E3A8A')]),c.save(),c.translate(20,150),dicker(c,dict(lid=.4),t),c.restore(),G.group([(blob([(-60,10),(150,-4),(160,70,0),(-140,70,0)]),'#8A5AB8')])),1.05,-10)
    boje(1180,lambda:(c.save(),c.translate(0,250),dame(c,dict(schirm=0.,lid=.6),t),c.restore(),G.group([(blob([(-190,-60,0),(-60,-44),(60,-44),(190,-60,0),(130,50),(0,90),(-130,50)]),'#FF7FB8')],[(poly([(-60+k*80,-70),(-20+k*80,-70),(-10+k*30,100),(-30+k*30,100)]),'#FFFFFF') for k in(-1,0,1)])),1.)
    boje(1850,lambda:(G.group([(rrect(-300,-40,600,150,8),'#C9783A')],[(R4(-300,60,600,60),'#8A4A34'),(R4(-6,-40,10,160),'#8A4A34')]),c.save(),c.translate(0,-36),radler(c,dict(ph=t*.5),t),c.restore()),1.)
    boje(2420,lambda:(G.group([(R4(-190,-14,380,30),'#2F9E94')],[(R4(-190,4,380,16),'#1F6E70')]),c.save(),c.translate(0,-12),c.scale(1.05,1.05),hund(c,dict(platt=0.,zunge=0.,lid=.55),t),c.restore()),1.)
def e5(t):
    X=lerp(0,1330,EASE['soft'](lin(4,80,t)));wy=690
    def go(c):
        KZ(c,1.0,960,540);c.save();c.translate(-X*.16-120,0);stadt(c,t);G=Fl(c);an(c,740,860,1.05,meer,dict(L=[(-500,200),(-200,60),(20,-60),(60,-200),(40,-300)],R=[150,170,140,110,84],head=(60.,-420.+10*sin(t*.3)),mund='hechel',J=.9+.2*sin(t*1.2),px=.5,py=.3,ohr=.4+.3*sin(t*.3),lid=(0.,0.),pf=None,schw=None,tilt=.08*sin(t*.3)),t)
        w=.4*sin(t*.55);P=[(1680,900),(1740,700),(1800+60*w,560),(1790+150*w,430)];G.group([(tube(P,[90,80,60,30]),WA)],[(tube([(p[0]-24,p[1]+20) for p in P],[70,60,44,18]),WAD)]);G.group([(ell(P[-1][0]+a,P[-1][1]+b,30,28),FO) for a,b in((0,0),(-28,-12),(24,-14),(4,-34),(-20,16),(24,14))],[(ell(P[-1][0]-20,P[-1][1]+20,40,26),FOD)])
        c.restore();flach(c,-300,2300,wy,t,r=15.,amp=9.,cl=('#3EBBEE','#2494D6'));schwimmer(c,t,X,wy+150);flach(c,-300,2300,wy+190,t+20,r=16.,amp=14.)
    return board(go)
# ================================================================== 14  there was something here (0-52)
def f1(t):
    def go(c):
        KZ(c,1.0+.03*sm(0,52,t),960,560);strand(c,t,800,leer=1.);G=Fl(c);leuchtturm(G,300,760,.62,-.16,t);dampfer(G,980,800,1.0,.16,t);pfahl(G,1330,890,.86,0);leine(G,[(1320,900),(1200,960),(1010,930),(860,985)],0)
        G.fill(ell(560,960,170,26),'#7FD4F2');k=[0 if t<16 else 1 if t<30 else -1 if t<42 else 0][0]
        for i,(x,cl) in enumerate(((470,'#FF8A3A'),(560,'#FFC72E'),(650,'#FF7FB8'))):          # three who'd like to know
            dy=-10*abs(sin(t*.3+i));c.save();c.translate(x,930+dy);c.rotate(-90);fischchen(G,0,0,1.5,cl,'#D9602A',0,t,False);c.restore();[G.fill(ell(x+sg*10+k*4,912+dy,8,9),'#FFFFFF') for sg in(-1,1)];[G.fill(ell(x+sg*10+k*8,912+dy,4,5),TIN) for sg in(-1,1)]
        x=lerp(1900,1450,sm(4,34,t));b=abs(sin(t*.8))*(t<34);G.group([(ell(x,975-8*b,52,34),'#F22E4E')]+[(tube([(x+sg*40,980-8*b),(x+sg*70,960-6*b),(x+sg*78,1000)],[6,6,4]),'#F22E4E') for sg in(-1,1)]+[(ell(x+sg*74,930-10*b,22,18),'#F22E4E') for sg in(-1,1)],[(ell(x-20,990-8*b,54,30),'#B01850')]);[G.fill(ell(x+sg*14-6*(t>36),950-8*b,9,11),'#FFFFFF') for sg in(-1,1)];[G.fill(ell(x+sg*14-9*(t>36),950-8*b,4,5),TIN) for sg in(-1,1)]
        c.save();c.translate(x+10,880-8*b);c.rotate(8*sin(t*.4));G.group([(rrect(-46,0,92,40,20),'#FFC72E')],[(R4(-46+k*30,-4,14,50),'#FFFFFF') for k in range(3)]);c.restore()          # with its towel
    return board(go)
# ================================================================== 15  both of them are round (0-112)
def mondtag(c,x,y,r,t,**q): mond(c,x,y,r,t,**{**dict(tag=.7,lid=(1.,1.),sky='#7FD4F2'),**q})
def dachszene(c,t,wy,kopf_=None,X=0.,nacht=0.):
    """the top of the tower. everything else is under water, down to wy"""
    G=Fl(c);himmel(G,0.,-900,2900,y1=2400);nacht>0 and c.drawRect(skia.Rect.MakeLTRB(-900,-900,2900,1400),G.pt('#1A2A78',nacht));R=random.Random(6);nacht>0 and [G.fill(ell(R.uniform(100,1900),R.uniform(60,600),z,z),'#FFFFFF',nacht) for z in(2.4,3.2,4.4)*14];G=Fl(c,1.,'#7A86C8',nacht*.75) if nacht>0 else G;[(G.group([(R4(x_,y_,170,500),WC[k%6][0])],[(R4(x_,y_,40,500),WC[k%6][1])]),G.group([(poly([(x_-10,y_),(x_+180,y_),(x_+150,y_-44),(x_+24,y_-44)]),'#F07A4A')],[(poly([(x_-40,y_+4),(x_+36,y_+4),(x_+60,y_-60),(x_-40,y_-60)]),'#B84A44')])) for k,(x_,y_) in enumerate([(-300+i*196,(1010 if i%2 else 1060)+20*(i%3)) for i in range(14)])]
    for x,w,h,ci in((-160,330,250,1),(260,280,330,3),(620,250,210,4),(1560,300,300,2),(1900,320,220,0)): a,b=WC[ci];y=1010-h;G.fill(R4(x,y,w,700),a);G.fill(R4(x,y,60,700),b);G.group([(poly([(x-20,y),(x+w+20,y),(x+w-40,y-80),(x+50,y-80)]),'#F07A4A')],[(poly([(x-60,y+4),(x+56,y+4),(x+90,y-100),(x-60,y-100)]),'#B84A44')])
    turm(G,1180,800,2.1,unten=1700)
def f2(t):
    A=22;weg=sm(28,36,t)*(1-sm(44,50,t));wy=860+300*weg-70*sm(48,56,t);da=t<27 or t>=48
    P_=Sie([(0,dict(yaw=-.5,px=-.8,py=-.2,mouth='zu',lid=(.5,.5),hr=(56.,-190.),kr='griff',ar=-.4)),(4,dict(yaw=-.3,px=-.3,py=0.,mouth='zaehne',lid=(1.,1.),haar=(40.,-70.),tilt=.16,hr=(56.,-190.),kr='griff',ar=-.4),2,'snap'),(12,dict(yaw=-.4,px=-.7,py=0.,mouth='schief',lid=(.45,.45),haar=(20.,-60.),hr=(-60.,-250.),ar=-2.,kr='griff'),4,'soft'),(A,dict(yaw=-.8,px=-.9,py=.2,mouth='offen',haar=(10.,-20.),hr=(-90.,-180.),ar=pi,kr='offen',near='l'),2,'snap'),(34,dict(yaw=-.5,px=-.6,py=.95,nod=.4,mouth='o',hl=(-60.,-108.),hr=(56.,-108.)),3,'snap'),(50,dict(yaw=-.4,px=-.6,py=.2,mouth='zu',lid=(1.,1.),haar=(30.,-40.),hr=(56.,-190.),kr='griff',ar=-.4),2,'snap'),(58,dict(yaw=.5,px=.5,py=.5,mouth='zu',hr=(60.,-190.),kr='griff',ar=-.6),4,'soft'),(68,dict(yaw=.5,px=.6,py=-.95,nod=-.5,mouth='zu',tilt=-.06,hr=(60.,-190.),kr='griff',ar=-.6),4,'soft'),(88,dict(yaw=.5,px=.6,py=-.8,nod=-.4,mouth='schief',lid=(1.,.1),hr=(84.,-330.),kr='griff',ar=-1.2),4,'soft'),(102,dict(yaw=.2,px=.0,py=-.1,mouth='grins',ang=.3,lid=(.1,.1),hr=(60.,-200.),kr='griff',ar=-.6),3,'pop')],x=1170.,y=796.,sc=1.02)
    def go(c):
        if 72<=t<86: KZ(c,1.0+.04*lin(72,86,t),960,540);G=Fl(c);himmel(G,0.,-900,2900,y1=2400);[wolke_(G,x,y,s) for x,y,s in((300,820,1.4),(1600,260,1.),(1500,900,1.8))];mondtag(c,960,470,260,t,blase=.9+.5*sin(t*.35),tag=.45);return
        sh=ruckeln(t,49,s=18.);NAH(c,t,[(86,112,1.95,1230,560)],1.12,1010+sh[0],560+sh[1]);dachszene(c,t,wy);t>=66 and mondtag(c,1560,210,86,t,blase=.6+.4*sin(t*.35),tag=.5)
        def hund_(z=None):
            le=EASE['snap'](lin(2,6,t))*(1-sm(8,13,t)) if t<20 else 0.;an(c,640,1050,1.25,meer,dict(L=[(-700,200),(-300,60),(-60,-60),(20,-170),(10,-230)],R=[190,190,150,112,86],head=(50.+70*le,-320.+(10*sin(t*.5))),mund='hechel' if le<.3 else 'offen',J=.9+.2*sin(t*1.2) if le<.3 else .6,z=1. if le<.2 else 0.,px=.9,py=-.1,ohr=.5 if t<A else -.6 if t<27 else .5,lid=(0.,0.),pf=None,schw=None,tilt=-.12*le),t)
            if le>.2: G=Fl(c);G.group([(tube([(860,740),(980,650),(1090+20*le,560-90*le),(1150,470)],[34,36,38,30]),'#FF7A9A')],[(tube([(870,744),(985,652),(1090+20*le,566-90*le)],[4,4,4]),'#D9486A')])
        da and hund_()
        if t<A or t>=49: trag(c,P_,t,34.,16.,-26.) if t<86 else trag(c,P_,t,34.,10.,-34.)
        else: P_.draw(c,t);d=t-A;G=Fl(c);d<16 and ball(G,1070-d*70,540-d*26+d*d*3.,max(16,36-d),-d*.6)
        if 27<=t<36: u=EASE['in'](lin(27,36,t));an(c,lerp(520,-1300,u),1000,1.25,meer,dict(L=[(900,160),(560,-40),(200,-150),(-40,-190),(-160,-250)],R=[160,170,150,110,80],head=(-90.,-290.),mund='offen',ohr=.2,px=.9,schw=None,pf=None),t,fx=-1)
        flach(c,-900,2900,wy,t,r=16.,amp=10.);G=Fl(c)
        if 30<=t<50: [G.fill(ell(x+3*sin(i),wy-300*weg+40+((t*16+i*53)%260),6,10),WAH) for i,x in enumerate((-60,40,150,300,380,480,660,760,1090,1140,1220,1280,1600,1720,1960,2060))]
        spritz(c,560,wy,t-49,40,36.,3,2.)
    return board(go)
def wolke_(G,x,y,s=1.): G.group([(ell(x,y,120*s,34*s),'#FFFFFF'),(ell(x-50*s,y-26*s,54*s,42*s),'#FFFFFF'),(ell(x+24*s,y-42*s,66*s,54*s),'#FFFFFF'),(ell(x+84*s,y-14*s,44*s,32*s),'#FFFFFF')],[(R4(x-300*s,y+4*s,600*s,60*s),'#D6EEF8')])
# ================================================================== 16  fetch! (0-84)
def g1(t):
    A=22;wp=sin(t*1.35)*sm(38,44,t)*(t<62);duck=sm(38,48,t)*(1-EASE['in'](lin(61,64,t)));auf=EASE['in'](lin(62,78,t));wy=790+330*sm(40,60,t)
    P_=Sie([(0,dict(yaw=.4,px=.5,py=-.8,mouth='zaehne',hr=(60.,-200.),kr='griff',ar=-.6)),(5,dict(pel=(0.,-78.),chest=(0.,-136.),head=(4.,-218.),sq=.94,yaw=.4,px=.4,py=-.9,nod=-.4,mouth='zaehne',lid=(.0,.3),hr=(66.,-60.),kr='griff',ar=1.,hl=(-60.,-60.),al=1.8,fl=(-34.,0.,0.),fr=(36.,0.,0.)),8,'soft'),(A-2,dict(pel=(0.,-128.),chest=(4.,-194.),head=(4.,-284.),sq=1.08,yaw=.4,px=.4,py=-.95,nod=-.6,mouth='schrei',hr=(40.,-330.),kr='offen',ar=-1.5,hl=(-40.,-310.),kl='offen',al=-1.7,fl=(-20.,-26.,.6),fr=(24.,-26.,.6)),3,'snap'),(32,dict(yaw=.4,px=.4,py=-.9,nod=-.5,mouth='offen',hr=(56.,-250.),kr='flach',ar=-1.8),5,'soft'),(46,dict(yaw=-.5,px=-.8,py=.2,mouth='grins'),4,'soft'),(64,dict(yaw=-.3,px=-.4,py=-.95,nod=-.5,mouth='offen',lid=(-.1,-.1),haar=(0.,-60.),hl=(-60.,-240.),hr=(60.,-240.),kl='offen',kr='offen'),3,'snap')],x=1170.,y=796.,sc=1.02)
    def go(c):
        if 30<=t<44:
            T=t-30;KZ(c,1.,960+(0 if T<5 else 8*sin(T*2.5)*math.exp(-(T-5)*.3)),540);G=Fl(c);himmel(G,0.,-900,2900,y1=2400);wolke_(G,300,820,1.4);wolke_(G,1500,900,1.8);dq=14*math.exp(-max(0,T-5)*.3)*cos((T-5)*1.6) if T>=5 else 0.;mondtag(c,960,470+dq,260,t,blase=1.2 if T<5 else 0.,tag=.45,mouth='o' if T>=5 else 'zu',cap=.5*(T>=5)*math.exp(-(T-5)*.2));b=(1010-40*max(0,T-5)*0,lerp(1200,560,T/5.)) if T<5 else (1010+26*(T-5),560-40*(T-5)+3.2*(T-5)**2);ball(G,b[0],b[1],54,T*.7);funken(c,1010,520,T-5,130.);T>=5 and [G.fill(ell(1010+cos(a)*(40+16*(T-5)),500+sin(a)*(40+16*(T-5)),8,8),'#FFFFFF',1-(T-5)/9.) for a in np.arange(0,6.2,.7)];return
        sh=ruckeln(t,62,s=26.);KZ(c,1.12-.16*sm(44,56,t),1010+sh[0]-120*sm(44,56,t),560+sh[1]+20*sm(44,56,t));dachszene(c,t,wy);G=Fl(c)
        if t<62:                                                 # its behind knows first
            an(c,640,1050,1.25,meer,dict(L=[(-560,-60-150*duck+30*wp),(-380,-40-170*duck+20*wp),(-160,-40),(-10,-130+60*duck),(20,-210+90*duck)] if t>=38 else [(-700,200),(-300,60),(-60,-60),(20,-170),(10,-230)],R=[120,180,170,120,88] if t>=38 else [190,190,150,112,86],head=(50.,-320.+120*duck),mund='hechel' if t<40 else 'zu',J=.9,px=.4 if t>=24 else .9,py=-.9 if t>=24 else -.1,ohr=lerp(.5,-1.,sm(24,28,t)),lid=(0.,0.),pr=1.3 if t>=38 else 1.,tilt=-.35*sm(24,30,t),pf=((100.,20.,-120),(210.,30.,-120)) if t>=44 else None,schw=(-560.+60*wp,-120.-160*duck,-1.5+.4*wp,1.1) if t>=40 else None),t)
        else:
            y=lerp(700,-1500,auf);G.group([(tube([(560,1500),(620,1000),(700+20*sin(t),lerp(900,200,auf)),(760,y+200)],[330,240,170,110]),WA)],[(tube([(500,1500),(560,1000),(650+20*sin(t),lerp(960,260,auf)),(720,y+260)],[250,180,120,70]),WAD)]);[schaumlinie(G,[(lerp(560,760,u)+sg*lerp(300,110,u),lerp(1400,y+200,u)) for u in np.linspace(0,1,9)],22.,t*2) for sg in(-1,1)];y>-700 and meerkopf(G,{**M0,'head':(790.,y+60.),'k':1.3,'tilt':-1.15,'mund':'bell','ohr':1.,'px':.9,'lid':(-.1,-.1),'hb':0},t);spritz(c,640,1000,t-62,60,50.,4,2.6)
            for i in range(7): fischchen(G,600+40*sin(i*2.),(1500-(t-62)*70-i*170)%1700-200,1.3,'#86E0F6','#5AC2EA',-pi/2,t,False)
        trag(c,P_,t,34.,16.,-26.) if t<A else P_.draw(c,t);flach(c,-900,2900,wy,t,r=16.,amp=10.) if t<62 else flach(c,-900,2900,wy+200*lin(62,70,t),t,r=16.,amp=20.)
        A<=t<30 and (lambda d:ball(G,1212,440-d*90,max(14,36-d*2.4),d*.5))(t-A)
    return board(go)
# ================================================================== 17  up there (0-70)
def g2(t):
    L_=EASE['soft'](lin(30,42,t));da=EASE['pop'](lin(16,26,t));nass=t>=42
    def go(c):
        sh=ruckeln(t,33,s=20.);KZ(c,1.0,960+sh[0],540+sh[1]);G=Fl(c);himmel(G,0.,-900,2900,y1=2400);wolke_(G,1640,300,1.);wolke_(G,200,240,1.2)
        lid=(1.,1.) if t<6 else (.6,1.) if t<12 else (.3,.4) if t<18 else (-.1,-.1) if t<31 else (1.,1.) if t<50 else (.45,.45);ko=-.10*sin(pi*lin(31,44,t))
        x,y=520,lerp(1700,660,da)
        def m(): mondtag(c,1130,470,255,t,tag=.45*(1-sm(6,24,t)),lid=lid,px=-.2 if t<12 else -.9,py=.6 if t<30 else .1,mouth='zu' if t<18 else 'o' if t<31 else 'zu',brow=0. if t<18 or t>50 else 14.,tilt=ko,cap=(.1 if t<34 else 0.)) if t<34 else kahl(c,1130,470,255,t,lid,ko)
        m()
        if da>.01: G.group([(tube([(300,1900),(380,1300),(440,y+280),(x-30,y+90)],[330,250,180,120]),WA)],[(tube([(240,1900),(320,1300),(390,y+330),(x-70,y+140)],[250,190,130,80]),WAD)]);schaumlinie(G,[(lerp(20,360,u),lerp(1500,y+100,u)) for u in np.linspace(0,1,8)],22.,t);schaumlinie(G,[(lerp(640,630,u),lerp(1500,y+160,u)) for u in np.linspace(0,1,8)],22.,t);G.line([(x-150,y+130),(x-40,y+190),(x+80,y+140)],30.,'#FFC72E',(1,1));meerkopf(G,{**M0,'head':(float(x),float(y)-40*L_),'k':1.45,'tilt':-.25-.25*sin(pi*L_),'mund':'offen' if t<30 or 30<=t<44 else 'ball','J':1.,'z':1. if t<30 else 0.,'ohr':.2,'px':.9,'py':-.3,'lid':(0.,0.) if not 32<=t<44 else (1.,1.),'froh':1 if 32<=t<44 else 0},t)
        if 28<=t<46:                                             # from the chin right up to the cap
            v=EASE['soft'](lin(29,42,t));e=(lerp(900,1230,v**1.4),lerp(690,150,v));m_=(lerp(860,1010,v),lerp(720,520,v));o=(x+190,y+60);G.group([(tube([o,((o[0]+m_[0])/2,(o[1]+m_[1])/2+50),m_,e],[60,78,92,70]),'#FF7A9A')],[(tube([o,((o[0]+m_[0])/2,(o[1]+m_[1])/2+54),m_,lerp2_(m_,e,.8)],[7,8,8,6]),'#D9486A')]);spritz(c,e[0],e[1],(t-29)%10,9,16.,t//10,1.2)
        if t>=34: d=t-34;hx,hy=1200+d*26,150-d*44+d*d*1.5;hy<1300 and muetze_(G,hx,hy,2.1,d*.24)
        if t<8: ball(G,1180+t*26,430-30*t+3.4*t*t,54,t*.6)
        if nass: [G.fill(ell(1130+u+3*sin(t*.4+u),560+((t*9+u*7)%300),9,14),WAH) for u in(-190,-120,-40,60,130,200)]
    return board(go)
lerp2_=lambda a,b,u:(lerp(a[0],b[0],u),lerp(a[1],b[1],u))
def muetze_(G,x,y,s=1.,a=0.):
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(blob([(-96,30,0),(-60,-26),(0,-48),(56,-26),(92,26,0),(0,0)]),'#3E6FE0'),(blob([(-84,10),(-50,-38),(-110,-46),(-160,30,0),(-126,0)]),'#3E6FE0')],[(poly([(u,-100),(u+14,-100),(u+4,60),(u-10,60)]),'#8FB0FF') for u in(-44,0,44)]);G.group([(tube([(-96,34),(0,6),(92,30)],[13,13,13]),'#FFFFFF')]);G.group([(ell(-162,34,17,17),'#FFFFFF')]);c.restore()
def kahl(c,x,y,r,t,lid,ko,tag=0.,**k):
    """the moon without its cap. there's one hair"""
    c.save();M=skia.Path();c.translate(x,y);c.rotate(math.degrees(ko));c.scale(r/120.,r/120.);G=Fl(c);A,AD='#E9EDFB','#A8B0DE';q={**dict(px=-.9,py=.1,mouth='zu',brow=0.,ang=0.,J=1.,pr=1.),**k}
    G.group([(ell(0,0,120,120),A)],[(poly([(-300,-300),(-300,300),(90,300),(20,90),(-50,40),(-66,-40),(-10,-140)]),AD)]+[(ell(u,v,a,a*.8),AD) for u,v,a in((64,50,20),(40,84,11),(86,6,9),(-20,-70,13),(30,-96,9))]);G.line([(6,-118),(20,-150),(44,-146),(40,-130)],5.,'#7A84C0',(1,.4))
    for i,sg in enumerate((-1,1)):
        ex,ey=q['px']*10+sg*34,-10+q['py']*8;l=lid[i];G.fill(ell(ex,ey+24,20,8),'#8A92C8',.6)
        if l>=.95: G.line([(ex-20,ey+4),(ex,ey-4),(ex+20,ey+4)],8.,TIN,(.5,.5))
        else: E=ell(ex,ey,22,27);G.fill(E,'#FFFFFF');u,v=ex+q['px']*10,ey+q['py']*11;G.clip(E,lambda:(G.fill(ell(u,v,9*q['pr'],11*q['pr']),TIN),G.fill(poly([(ex-50,ey-90),(ex+50,ey-90),(ex+50,ey-27+l*54-q['ang']*sg*20),(ex-50,ey-27+l*54+q['ang']*sg*20)]),AD)))
        if q['brow'] or q['ang']: br=q['brow'];G.line([(ex-18,ey-34-br+q['ang']*sg*14),(ex+18,ey-34-br-q['ang']*sg*14)],8.,'#7A84C0',(.6,.6),sm=False)
    mx=q['px']*12;m=q['mouth']
    if m=='zu': G.line([(mx-14,48),(mx-4,44),(mx+4,50),(mx+14,45)] if 1 else 0,7.,TIN,(.6,.6))
    elif m=='smile': G.line([(mx-22,42),(mx,54),(mx+22,42)],7.,TIN,(.5,.5))
    elif m=='traurig': G.line([(mx-20,54),(mx,44),(mx+20,54)],7.,TIN,(.5,.5))
    elif m=='o': G.fill(ell(mx,50,12,15),'#5A2A5E')
    c.restore()
# ================================================================== 18  what does it look like here (0-76)
def nachher(c,t,wasser=0.,nacht=0.,**k):
    """the town, once it's been there"""
    G=Fl(c);stadt(c,t,nacht=nacht,leer=1,**({'tint':'#7A86C8','tk':nacht*.7} if nacht>0 else {}));T_=dict(tint='#7A86C8',k=nacht*.7) if nacht>0 else {};G=Fl(c,1.,**T_);dampfer(G,960,640,.44,-.12,t);leuchtturm(G,1640,560,.34,.24,t);c.save();c.translate(560,880);c.rotate(14);G.group([(blob([(-60,-26,0),(60,-28,0),(44,5),(-40,6)]),'#F22E4E')],[(R4(-100,-28,200,10),'#FFFFFF')]);c.restore()
    c.save();c.translate(1180,742);c.scale(.26,.26);dicker(c,dict(lid=.4),t);c.restore()
    for x,y,cl in((720,700,'#FF8A3A'),(1420,880,'#FFC72E'),(820,960,'#FF7FB8')): fischchen(G,x,y-abs(14*sin(t*.4+x)),.9,cl,'#D9602A',.4*sin(t*.5+x),t)
def g3(t):
    def go(c):
        if t<26: KZ(c,1.36+.05*sm(0,26,t),1140,690);nachher(c,t);G=Fl(c);[G.fill(ell(620+((i*97)%1300),420+((t*14+i*61)%600),5,9),WAH) for i in range(40)];return
        T=t-26;sch=sm(8,14,T);nimm=EASE['soft'](lin(26,34,T));n=.9*sm(34,50,T)
        KZ(c,1.0,960,540);G=Fl(c);himmel(G,0.,-900,2900,y1=2400);wolke_(G,1640,240,1.);n>0 and c.drawRect(skia.Rect.MakeLTRB(-900,-900,2900,1400),G.pt('#1A2A78',n));R=random.Random(6);n>0 and [Pic(c).fill(ell(R.uniform(-100,2000),R.uniform(0,1000),z,z),'#FFFFFF',n*(.5+.5*sin(t*.15+i))) for i in range(60) for z in(R.choice((2.4,3.2,4.4)),)]
        kahl(c,1190,430,250,t,(.1,.1) if T<4 else (.35,.35) if T<24 else (.5,.5),0.,px=-.4 if T<6 else -.9,py=.9 if T<6 else .4,ang=.55*sch*(1-sm(22,28,T)),mouth='zu' if T<24 else 'smile' if T>36 else 'zu',brow=0.)
        x,y=500,640+30*sch;k=1.45;G.group([(tube([(300,1900),(380,1300),(430,y+290),(x-30,y+90)],[330,250,180,120]),WA)],[(tube([(240,1900),(320,1300),(380,y+340),(x-70,y+140)],[250,190,130,80]),WAD)]);schaumlinie(G,[(lerp(20,350,u),lerp(1500,y+100,u)) for u in np.linspace(0,1,8)],22.,t);schaumlinie(G,[(lerp(640,630,u),lerp(1500,y+170,u)) for u in np.linspace(0,1,8)],22.,t);G.line([(x-150,y+130),(x-40,y+190),(x+80,y+140)],30.,'#FFC72E',(1,1))
        meerkopf(G,{**M0,'head':(float(x),float(y)),'k':k,'tilt':.12*sch,'mund':'ball' if T<8 else 'traurig' if T<34 else 'smile','ohr':lerp(.2,1.,sch),'px':.9 if T<8 else .5 if T<20 else .9,'py':-.4 if T<8 else .9 if T<20 else -.6,'lid':(.0,.0),'pr':1.+.4*sch,'brow':8*sch},t)
        o=(x-30,y+190);h=(lerp(1000,760,nimm),lerp(1240,880,nimm)) if T<34 else (lerp(760,900,sm(34,42,T)),lerp(880,800,sm(34,42,T)));T>=24 and (G.group([(tube([(1010,600),(1000,760),h],[24,22,20]),'#A8B0DE')]+[(z,'#E9EDFB') for z in handp(h,2.4,'griff' if T>=33 else 'offen',3.4,-1)]))
        leine(G,[o,(o[0]+60,o[1]+160),(700,980),h if T>=33 else (740,900)],t,14.)
    return board(go)
# ================================================================== 19  home (0-120)
def g4(t):
    if t<56:
        x=lerp(1500,360,EASE['soft'](lin(0,56,t)))
        def go(c):
            KZ(c,1.0,960,540);nachher(c,t,nacht=.86);kahl(c,x-60,230+8*sin(t*.2),120,t,(.3,.3),.06*sin(t*.3),px=-.9,py=.4,mouth='smile');G=Fl(c);o=(x+40,870);p=t*.62;u=22*abs(sin(p))
            an(c,x+160,1056,.62,meer,dict(L=[(900,60),(640,-40-30*sin(p)),(380,-120),(120,-170-u),(-10,-210-u),(-60,-270-u)],R=[90,130,140,120,96,66],head=(-70.,-330.-u),mund='hechel',J=.8+.2*sin(t),px=.9,py=-.2,ohr=.3+.5*sin(p*2),pf=((-50.+70*sin(p),-50*max(0,cos(p)),-180),(70.-70*sin(p),-50*max(0,-cos(p)),-180)),schw=(880.,-20.,-2.4,1.3),wedel=1.,wf=1.2,tilt=.05*sin(p)),t,fx=-1) if 0 else an(c,x+160,1056,.62,meer,dict(L=[(-900,60),(-640,-40-30*sin(p)),(-380,-120),(-120,-170-u),(10,-210-u),(60,-270-u)],R=[90,130,140,120,96,66],head=(70.,-330.-u),mund='hechel',J=.8+.2*sin(t),px=.9,py=-.2,ohr=.3+.5*sin(p*2),pf=((50.+70*sin(p),-50*max(0,cos(p)),-180),(-70.-70*sin(p),-50*max(0,-cos(p)),-180)),schw=(-880.,-20.,-2.4,1.3),wedel=1.,wf=1.2,tilt=.05*sin(p)),t,fx=-1,tint='#8A96D8',tk=.35)
            leine(G,[(x+110,900),(x+30,800),(x-40,340)],t,7.);G.group([(z,'#E9EDFB') for z in handp((x-40,340),1.6,'griff',1.7,-1)]);[G.fill(ell(x+260+i*90+((t*3+i*17)%60),1064,40-i*3,6),WAH,.8) for i in range(8)]
        return board(go)
    T=t-56;kommt=EASE['pop'](lin(6,14,T));zug=EASE['in'](lin(46,52,T))
    P_=Sie([(0,lambda t:dict(yaw=-.6,px=-.8,py=.0,mouth='smile',hl=(-50.+18*sin(t*.8),-300.),kl='offen',al=-1.7,hr=(56.,-108.))),(9,dict(yaw=-.7,px=-.8,py=.1,mouth='o',lid=(-.1,-.1),brow=10.,hl=(-60.,-150.),hr=(56.,-150.),kl='offen',kr='offen'),2,'snap'),(18,dict(yaw=-.7,px=-.8,py=.2,mouth='smile',hl=(-44.,-160.),hr=(40.,-160.),kl='flach',kr='flach',al=-.3,ar=-2.8),4,'soft'),(28,dict(yaw=-.5,px=-.5,py=.0,lid=(1.,1.),froh=1,mouth='offen',tilt=.18,haar=(40.,-50.),hl=(-44.,-150.),hr=(40.,-150.),kl='flach',kr='flach',al=-.3,ar=-2.8),3,'snap'),(48,dict(yaw=-.7,px=-.9,py=.1,mouth='o',hl=(-44.,-150.),hr=(40.,-150.),kl='flach',kr='flach',al=-.3,ar=-2.8),2,'snap'),(55,dict(yaw=-.6,px=-.8,py=.0,mouth='smile',hl=(-40.,-140.),hr=(36.,-140.),kl='flach',kr='flach',al=-.3,ar=-2.8,lid=(.2,.2)),4,'soft')],x=1170.,y=796.,sc=1.02)
    def go(c):
        KZ(c,1.45,1000,600);dachszene(c,t,2000,nacht=.86);G=Fl(c,1.,'#8A96D8',.35);TT=dict(tint='#8A96D8',tk=.45);n=1.
        if kommt>0 and zug<1:
            x=lerp(-200,640,kommt)-1700*zug;le=EASE['snap'](lin(24,28,T))*(1-sm(34,40,T));an(c,x,1050,1.25,meer,dict(L=[(-900,300),(-500,100),(-60,-60),(20,-170),(10,-230)],R=[190,190,150,112,86],head=(60.+80*le,-330.+8*sin(t*.6)),mund='ball' if T<16 else 'hechel' if le<.3 else 'offen',J=.8,z=1. if le<.2 else 0.,px=.9,py=-.1,ohr=.4 if T<44 else -1.,lid=(0.,0.) if T<44 else (-.2,-.2),pr=1. if T<44 else .6,pf=None,schw=None,tilt=-.1*le+.3*zug),t,tint='#8A96D8',tk=.4);leine(G,[(x-30,790),(x-300,820),(x-700,560)] if T<44 else [(x-30,790),(x-700,640)],t,12.)
            if le>.2: G.group([(tube([(870,730),(980,650),(1090+20*le,560-90*le),(1140,480)],[34,36,38,30]),'#FF7A9A')],[(tube([(880,734),(985,652),(1090+20*le,566-90*le)],[4,4,4]),'#D9486A')])
        P_.draw(c,T,tint='#8A96D8',tk=.45)
        if T>=16: w=P_.welt(T,(-4.,-176.));ball(Fl(c,1.,'#8A96D8',.45),w[0],w[1],38,.3)
    return board(go)
# ================================================================== 20  the next day (0-150)
def h1(t):
    A,B,C_=40,64,74;D=86;nimm=EASE['pop'](lin(A,A+8,t));auf=EASE['in'](lin(B,C_,t));nebel=sm(C_,C_+5,t)*(1-.0*t);klar=sm(100,122,t);wp=sin(t*1.35)*sm(48,54,t)*(t<B)
    P_=Sie([(0,dict(yaw=-.6,px=-.8,py=-.1,mouth='smile',hr=(56.,-190.),kr='griff',ar=-.4)),(12,lambda t:dict(yaw=-.6,px=-.8,py=-.1,mouth='offen',J=.7,ang=.25,hl=(-60.,-230.+12*sin(t*1.1)),al=-1.6,kl='zeig',hr=(56.,-190.),kr='griff',ar=-.4),3,'snap'),(28,dict(yaw=-.5,px=-.7,py=.0,mouth='grins',hr=(56.,-190.),kr='griff',ar=-.4,ang=0.),4,'soft'),(A+2,dict(yaw=.3,px=.4,py=-.9,nod=-.4,mouth='o',hr=(60.,-230.),kr='offen',ar=-1.4),3,'snap'),(A+12,lambda t:dict(yaw=.3,px=.2,py=-.8,nod=-.3,mouth='zaehne',lid=(-.2,-.2),pr=.6,brow=14.,tilt=.12*sin(t*1.6),hl=(-80.+40*sin(t*1.2),-300.),hr=(80.+40*sin(t*1.2),-300.),kl='offen',kr='offen',al=-1.6,ar=-1.5),2,'snap'),(B+3,dict(pel=(0.,-86.),chest=(0.,-144.),head=(0.,-216.),yaw=.2,px=0.,mouth='zaehne',lid=(1.,1.),hl=(-40.,-240.),hr=(40.,-240.),kl='flach',kr='flach',al=.6,ar=2.6),3,'snap'),(108,dict(yaw=-.4,px=-.5,py=.6,nod=.3,mouth='zu',lid=(0.,0.),hl=(-60.,-104.)),5,'soft'),(124,dict(pel=(0.,-70.),chest=(-10.,-126.),head=(-20.,-204.),yaw=-.5,px=-.6,py=.8,nod=.4,mouth='smile',lid=(.1,.1),hl=(-90.,-20.),al=2.8,kl='flach',hr=(40.,-60.)),6,'soft')],x=1380.,y=1000.,sc=1.22)
    def go(c):
        sh=ruckeln(t,C_,s=30.);NAH(c,t,[(0,11,2.6,1130,800),(126,150,2.1,1230,880)],1.10,1000+sh[0],600+sh[1]);le=1. if t>=B+6 else 0.;strand(c,t,800+14*sin(t*.09) if t<B else lerp(800,-2200,lin(B,B+8,t)),leer=le);G=Fl(c);sy=250;ha=(lerp(1700,1450,nimm),lerp(330,690,nimm)) if t<A+8 else (lerp(1450,1300,sm(A+8,A+13,t)),lerp(690,250,sm(A+8,A+13,t)))
        nass=t>=C_;sonne(c,1640,sy,165,t,px=-.7,py=.3 if t<A+10 else -.1,lid=(.2,.2) if t<B else (-.2,-.2),mouth='smile' if t<A+10 else 'offen' if t<B else 'o' if t<C_+30 else 'traurig',hl=ha if t<C_ else (1440,420),hr=(1850,470),strahl=1. if not nass else .82,brow=0. if t<B else 12.,pr=1. if t<B else .7)
        pfahl(G,1130,890,.86,1,gross=1.)
        if t<B:
            d=sm(44,52,t);an(c,560,960,1.06,meer,dict(head=(20.,-350.+90*d),L=None if d<.02 else [(-330,-60-120*d+26*wp),(-230,-110-60*d+16*wp),(-110,-120),(0,-170),(20,-230+70*d),(0,-320+90*d)],mund='hechel' if t<44 else 'zu',J=.8+.2*sin(t*1.1),px=.9,py=-.1 if t<A else -.8,ohr=.6 if t<A+4 else -1.,wedel=1.,wf=1.1,tilt=-.22*sm(A,A+6,t),pr=1. if t<44 else 1.3,schw=(-330.+40*wp,-120.-120*d,-2.0,1.05),lid=(0.,0.)),t);leine(G,[(560,740),(720,890),(980,900),(1130,760)],t)
        elif t<C_+2: u=auf;h=(lerp(700,1500,u),lerp(620,330,u));G.group([(tube([(300,1100),(420,980),(620,800),h],[150,170,150,100]),WA)],[(tube([(270,1150),(380,1040),(580,860),(h[0]-40,h[1]+50)],[120,130,110,60]),WAD)]);schaumlinie(G,[(lerp(300,h[0],v),lerp(940,h[1]-90,v)-40*sin(pi*v)) for v in np.linspace(0,1,10)],16.,t);meerkopf(G,{**M0,'head':(h[0]+20.,h[1]),'k':1.15,'tilt':-.45,'mund':'bell','ohr':1.,'px':.9,'lid':(-.1,-.1)},t);spritz(c,560,960,t-B,30,34.,3,1.8)
        if t<A+2: trag(c,P_,t)
        else: P_.draw(c,t)
        if A+2<=t<C_+2: ball(G,ha[0]+(10 if t<A+8 else 0),ha[1]+40,46,t*.03)
        elif t>=C_+2: by=min(940,300+max(0,t-C_-18)**2*2.4);b2=t-C_-34;by=940-abs(60*sin(b2*.4)*math.exp(-b2*.12)) if b2>0 else by;ball(G,1210,by,44,.4+(t*.02 if t<120 else 2.4))
        if t>=C_:                                                # one can't throw the sea at the sun
            n_=1-klar;R=random.Random(5)
            for i in range(64): a=R.uniform(0,6.28);d=(1-math.exp(-(t-C_)*.10))*R.uniform(60,1500);x=1480+cos(a)*d-200*(1-math.exp(-(t-C_)*.05));y=380+sin(a)*d*.75;r=(80+R.uniform(170,330)*(1-math.exp(-(t-C_)*.2)));al=min(1.,(t-C_)*.4);k_=max(0.,n_*1.25-.25*((i*7)%10)/10.);(i>9) and k_>.03 and G.fill(ell(x,y-120*klar,r*k_,r*.8*k_),'#FFFFFF' if i%3 else '#E6F4FB',al)
            if klar>.0: [wolke_(G,x-60*(1-klar),y,s) for x,y,s in((420,240,2.0),(980,170,2.4),(200,420,1.3))]
            if t>=C_+8 and klar<.6: a_=1.
            if C_+10<=t<C_+30: [(G.fill(ell(1340+sg*30,660,17,21),'#FFFFFF'),G.fill(ell(1340+sg*30-4*(1 if (t//7)%2 else -1),662,8,10),TIN)) for sg in(-1,1)];[(G.fill(ell(1640+sg*46,230,30,38),'#FFFFFF'),G.fill(ell(1640+sg*46-9,236,13,16),TIN)) for sg in(-1,1)]
            if t>=104:                                           # what's left of it
                v=EASE['pop'](lin(112,118,t));an(c,1090,968,.30,meer,dict(head=(20.,-330.),k=1.35,fisch=0,mund='hechel' if t>=122 else 'zu',J=.9+.2*sin(t*1.3),px=.9 if t>=120 else 0.,py=-.2,ohr=.8,lid=(1.,1.) if t<114 else (0.,0.),pr=1.3,wedel=1. if t>=120 else 0.,wf=1.6,schaum=1.6),t) if t>=108 else None
                t>=122 and [G.fill(ell(x_,y0+((t*20+i*71)%560),5,16),WAH) for i,(x_,y0) in enumerate(((300,300),(420,260),(560,300),(860,240),(980,260),(1100,230),(1180,250),(180,440),(700,330),(380,420)))]
    return board(go)
SZ=[(n1,70),(n2,74),(d1,66),(d2,70),(d3,100),(d4,84),(d5,60),(d6,52),(e1,136),(e2,76),(e3,60),(e4,120),(e5,84),(f1,52),(f2,112),(g1,84),(g2,70),(g3,78),(g4,120),(h1,150)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}folgt_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'folgt.txt','w').write(''.join(f"file 'folgt_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'folgt.txt','-c','copy',OUT+'folgt.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);h=w*9//16;R_=[]
        for d in sys.argv[2:]:
            f=int(AB[int(d.split(':')[0])-1])+int(d.split(':')[1]) if ':' in d else int(d);a=cv2.resize(np.ascontiguousarray(frame(f)),(w,h),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
