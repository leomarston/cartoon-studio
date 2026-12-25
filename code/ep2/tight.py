"""Episode 2, "The Cord". Scene C, the cord goes tight. Acted, not cycled. python3 tight.py c1:0-36 ... -> /tmp/acts_c1.jpg"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from knock import *
import knock as KN
SLACK=[(-430,-440),(-560,-330),(-700,-60),(-1000,-10),(-1500,-20),(-2300,-30)]
LIFT=[(-430,-440),(-640,-380),(-900,-200),(-1250,-170),(-1600,-280),(-2300,-460)]
LINE=[(-430,-440),(-900,-485),(-1500,-540),(-2300,-620)]
def mixl(a,b,u): return [(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u) for p,q in zip(a,b)]
def c1(v):
    """v 0..44. The best throw there ever was. Up. He goes back for it, one step, and one more. Tak"""
    if v>=20: return __import__('game').c1b(v)                 # B, from where nobody stands
    cam=(1090,430,.80);w=lwz(cam)*1.1;fr,c=room(cam);X=step(v,[(0,770.),(20,820.),(22,850.),(28,905.),(30,945.),(36,952.),(38,938.),(40,945.)]);hop=step(v,[(0,0.),(20,16.),(22,0.),(28,16.),(30,0.)])
    dn=dict(hx=250,hy=-150,hr=.24,jaw=0.);ov=dict(hx=205,hy=-270,hr=-.42,jaw=.04)
    b=step(v,[(0,dict(dn,look=(.6,-.5),lid=(.1,.1))),(2,dict(hx=258,hy=-92,hr=.46,jaw=0.,sy=.88,sx=1.08,look=(.6,.0),lid=(.55,.55))),(10,dict(hx=258,hy=-78,hr=.52,jaw=0.,sy=.84,sx=1.11,look=(.6,.0),lid=(.7,.7))),(12,dict(hx=165,hy=-372,hr=-.82,jaw=.12,sy=1.14,sx=.92,look=(.3,-1.),lid=(0.,0.))),(14,dict(ov,look=(.3,-1.),lid=(0.,0.))),(20,dict(ov,hr=-.5,jaw=.3,look=(.25,-1.),lid=(0.,0.))),(28,dict(ov,hr=-.5,jaw=.75,look=(.25,-1.),lid=(0.,0.))),(30,dict(ov,hx=195,hr=-.46,jaw=.9,look=(.25,-1.),lid=(0.,0.))),
        (36,dict(hx=150,hy=-262,hr=-.62,jaw=.6,look=(.25,-1.),lid=(0.,0.),sx=1.06)),(38,dict(hx=212,hy=-262,hr=-.40,jaw=.95,look=(.25,-1.),lid=(0.,0.))),(40,dict(hx=200,hy=-268,hr=-.44,jaw=.9,look=(.25,-1.),lid=(0.,0.)))])
    q=(3,-3)[(v//2)%2] if v>=36 else 0;tl=step(v,[(0,SLACK),(20,mixl(SLACK,LIFT,.5)),(22,LIFT),(28,mixl(LIFT,LINE,.55)),(30,mixl(LIFT,LINE,.8)),(36,LINE)])
    if v>=36: tl=[(x,y+(q*2 if 0<i<len(tl)-1 else 0)) for i,(x,y) in enumerate(tl)]
    c.save();c.translate(0,-hop);croc(c,X,t=v,tail=tl,bag=.8,pole=-.10 if v<36 else -.34,**b);c.restore()
    if v<12:
        s_=v>=2;fl(c,1205.,step(v,[(0,770.),(2,836.),(10,856.)]),1.12,1,w,sh=False,**(dict(turn=.2,sy=.55,sx=1.32,mouth='smile',eye=(.05,.05),hN=(-140,-20,'open',.2),hF=(150,-20,'open',-.2),earN=(-1.5,.6,1.),earF=(1.5,.6,1.)) if s_ else dict(turn=.2,mouth='laugh',m=.8,eye=(1.1,1.1),hN=(-140,-120,'open',-.2),hF=(150,-120,'open',.2))));mo(c,1205.,step(v,[(0,430.),(2,664.),(10,694.)]),1.35,1,w,sh=False,eye=(.05,.05),sy=.6 if s_ else 1.,sx=1.35 if s_ else 1.,tuft=(1.,1.,1.) if s_ else (0.,.1,1.2),hN=(-44,-40),hF=(46,-40))
    if 12<=v<18: [dash(c,1230+g,-60+20*i,1230+g,560-80*i,14,'#FFF1D0',.9-.1*(v-12)) for i,g in enumerate((-90,-30,40,100))]
    if 12<=v<14: fl(c,1235.,140.,1.12,1,w,sh=False,turn=.2,mouth='laugh',m=1.,eye=(1.2,1.2),sy=1.3,sx=.84,earN=(-2.2,-.3,1.),earF=(2.2,.3,1.),hN=(-120,-30,'open',.2),hF=(124,-30,'open',-.2));mo(c,1240.,-240.,1.35,1,w,sh=False)
    for T in(22,30):
        if T<=v<T+8: [puffy(c,X+g*(70+12*(v-T)),G_-4,24,(v-T)/8.,i) for i,g in enumerate((-1,1))]
    if 36<=v<40: x0,y0=X-430*1.18,G_-440*1.18;hits(c,x0,y0,60,120,(-2.6,-2.,-1.2,-.6,.6),9)
    return rend(fr,cam)
def jamb(c,j=0):
    """the edge of the closet, as near as a nose: wood, and years of paint"""
    c.drawColor(C('#120D16'));P=Pen(c,9.,None,1);c.drawRect(skia.Rect(1180,-10,1930,1090),fillp('#5F7180'));[c.drawRect(skia.Rect(1260+i*190,-10,1350+i*190,1090),fillp('#6A7D8C')) for i in range(4)]
    X=P.shape([(760,-60,0),(1180,-60,0),(1180,1140,0),(760,1140,0)],'#8A5B41');P.clip(X,lambda:([c.drawRect(skia.Rect(760,-10,846,1090),fillp('#6B4433')),c.drawRect(skia.Rect(1120,-10,1180,1090),fillp('#A8734F'))],[P.stroke(cr([(880+i*62,-60),(894+i*62+16*sin(i*2.),360),(874+i*62,700),(890+i*62,1140)],False),4.,False,(.1,.1),col='#6B4433') for i in range(4)]));P.stroke(X,None,True)
    P.shape([(1096,430,0),(1180,400,0),(1180,560,0),(1120,540)],'#C99A70')   # where it has already rubbed the paint off
def cablep_(c,L,j=0.):
    L=[(x,y+j*(0<i<len(L)-1)) for i,(x,y) in enumerate(L)];X=cr(L,False,10);P=Pen(c,9.);P.stroke(X,62.,False);P.stroke(X,44.,False,col='#4B4757');P.stroke(X-np.array([0,10]),8.,False,col='#6E697C')
def c2(v):
    """v 0..16. The edge of the closet. Round it lies the cord, and it hums"""
    fr=Frame('#120D16');c=fr.c;jamb(c);j=(7,-7,4,-4)[v%4]*(1. if v<10 else .6)
    P=Pen(c,9.);cablep_(c,[(-80,150),(420,330),(740,444),(960,490),(1186,474),(1440,430),(2000,340)],j);
    P.shape([(1160,440),(1206,446),(1212,500),(1164,512)],'#4B4757')
    [Pen(c,6.).stroke(cr([(x,y-g*62),(x+70,y-g*(74+8*(v%2))),(x+140,y-g*62-8)],False),6.,False,(.3,.3),col='#FFE9C4',a=.8) for x,y in((240,262),(1440,430),(1660,396)) for g in(-1,1)]
    [puffy(c,1110+40*i,560+34*v+60*i,14-2*i,min(.95,v/18.+.1*i),i) for i in range(3)];[c.drawPath(topath(np.array([(1130+30*i+6*v,600+30*v+24*i),(1146+30*i+6*v,606+30*v+24*i),(1136+30*i+6*v,622+30*v+24*i)],float)),fillp('#C99A70')) for i in range(4)]
    vignette(c,WARM,.6);return fr.arr()
def lamps(c,L,w=12.):
    """both lamps, so near that nothing else fits in. L=[(x,y,r,open,low,pupil(x,y,sx,s))]"""
    for x,y,r,o,low,pu in L:
        P=Pen(c,w);P.shape(ell(x,y,r*1.17,r*1.17,n=24),'#7B7486');P.fill([(x+r*1.10*cos(a),y+r*1.10*sin(a)) for a in np.linspace(.3,2.6,14)]+[(x+r*.98*cos(a),y+r*.98*sin(a)) for a in np.linspace(2.6,.3,14)],'#575064');X=P.shape(ell(x,y,r,r,n=24),EN);p=topath(X);c.save();c.clipPath(p,doAntiAlias=True)
        t=y-r+2*r*(1-o);b=y+r-2*r*low;q=[(x-r*1.3,t+r*.06),(x,t-r*.08),(x+r*1.3,t+r*.06),(x+r*1.3,b+r*.06),(x,b-(r*.30 if low>0 else -r*.3)),(x-r*1.3,b+r*.06)]
        c.save();c.clipPath(topath(np.vstack([cr(q[:3],False,10),cr(q[3:],False,10)])),doAntiAlias=True);c.drawPath(p,fillp('#F2C73E'));c.drawPath(topath(ellp(x-r*.42,y-r*.42,r*.30,r*.24,20)),fillp('#FFE896',.95));c.drawPath(topath(ellp(x-r*.10,y-r*.60,r*.09,r*.08,14)),fillp('#FFE896',.95))
        for k in (pu or ()): c.drawPath(topath(ellp(k[0]*r+x,k[1]*r+y,r*.25*k[3]*k[2],r*.38*k[3],24)),fillp(INK));k[3]*k[2]>.4 and c.drawPath(topath(ellp(k[0]*r+x-r*.07,k[1]*r+y-r*.15,r*.06,r*.08,12)),fillp('#FFF6D8'))
        c.restore();o<.98 and P.stroke(cr(q[:3],False,10),w,False);low>0 and P.stroke(cr(q[3:],False,10),w,False);c.restore();P.stroke(X,None,True)
def lampbg(c,dy=0.):
    c.drawColor(C('#4E6270'));[c.drawRect(skia.Rect(i*230-60,-10,i*230+55,1090),fillp('#566B79')) for i in range(10)];c.drawPath(topath(np.array([(1100,-10),(1560,-10),(1160,1090),(700,1090)])),fillp('#E9CB8C',.55));P=Pen(c,12.)
    P.shape([(-200,1240,0),(-60,1010+dy),(420,900+dy),(960,880+dy),(1500,930+dy),(1960,1080+dy),(2100,1240,0)],EN);[P.shape([(x-60,820+dy,0),(x+60,820+dy,0),(x+74,930+dy,0),(x-74,930+dy,0)],'#7B7486') for x in(610,1330)]
def c3(v):
    """v 0..34. They look up, so happy. And then nobody is in there. The light is on, that's all"""
    fr=Frame('#4E6270');c=fr.c;lampbg(c);s=step(v,[(0,1.),(10,1.08),(12,.62),(13,.30),(14,.10),(15,0.)]);lw=step(v,[(0,.20),(10,.12),(12,0.)]);ty=step(v,[(0,-.42),(4,-.46),(10,-.46)]);o=1.
    j=(4,-4)[(v//2)%2] if v<12 else 0;lamps(c,[(610,470+j*.5,300,o,lw,[(.12,ty,1.,s)] if s else None),(1330,500+j*.5,232,o,lw,[(.10,ty,1.,s)] if s else None)])
    if v<10:                                                     # what is mirrored in there: two small ones, high up
        for x,y,r in((610,470,300),(1330,500,232)): [c.drawPath(topath(ellp(x+(.34+.16*k)*r,y-(.52-.10*k+.02*(v//2))*r,(.05,.03)[k]*r,(.06,.035)[k]*r,10)),fillp(FU)) for k in(0,1)]
    vignette(c,WARM,.55);return fr.arr()
def c4(v):
    """v 0..30. From up there. It hangs still for a moment, and looks down into two empty lamps"""
    from angles import fluff_top
    fr=Frame('#9A6440');c=fr.c;P=Pen(c,5.)
    for i in range(16): x=-60+i*130;c.drawRect(skia.Rect(x,-10,x+130,1090),fillp(('#9A6440','#935E3B','#A06A44')[i%3]));c.drawRect(skia.Rect(x-2,-10,x+2,1090),fillp('#6B4028'));[c.drawRect(skia.Rect(x,(y*390+i*173)%1290-60,x+130,(y*390+i*173)%1290-56),fillp('#6B4028')) for y in range(3)]
    c.drawPath(topath(np.array([(520,-20),(1180,-20),(1480,1100),(820,1100)])),fillp('#DDA45C',.55));q=(3,-3)[(v//2)%2]
    # he, small, far below: mouth open, lamps full of nothing, and behind him a line
    k=.62;hx,hy=880.,390.;dx_,dy_=180.,-260.;Pen(c,5.).stroke(np.array([(-60,520.+q+dy_),(300+dx_,600.-q+dy_)]),16.,False);Pen(c,5.).stroke(np.array([(-60,520.+q+dy_),(300+dx_,600.-q+dy_)]),7.,False,col='#4B4757')
    P.shape([(x_+dx_,y_+dy_) for x_,y_ in((260,540),(380,530),(420,650),(380,760),(250,750),(220,650))],'#8F3B3F')
    Q=Pen(c,6.);R=lambda L:[(hx+a*k,hy+b*k,*r) for a,b,*r in L];Q.shape(R([(190,-200),(300,-220),(470,-120),(500,0),(470,120),(300,220),(190,200)]),'#2B2533');Q.shape(R([(190,-160),(300,-176),(430,-96),(450,0),(430,96),(300,176),(190,160)]),'#5A1726');Q.shape(R([(200,-80),(340,-92),(410,0),(340,92),(200,80)]),'#B23A48');CD.hoodtop(c,hx,hy,k,6.)
    for sg in(-1,1): R_=84 if sg<0 else 74;P.shape(ell(hx+60*k,hy+sg*88*k,R_*k*1.05,R_*k*1.03,n=20),'#7B7486');P.shape(ell(hx+60*k,hy+sg*88*k,(R_-13)*k,(R_-15)*k,n=20),'#F2C73E');c.drawPath(topath(ellp(hx+60*k-18,hy+sg*88*k-16,11,8,10)),fillp('#FFE896'))
    # Fluff: still on his way up, and he finds it wonderful
    x,y,s,r=step(v,[(0,(1430.,640.,1.45,.4)),(4,(1444.,616.,1.58,.9)),(8,(1452.,604.,1.66,1.3)),(12,(1454.,600.,1.69,1.5)),(18,(1454.,600.,1.69,1.6)),(22,(1450.,608.,1.62,1.9)),(26,(1440.,626.,1.48,2.4))]);c.drawPath(topath(ellp(x-190,y+230,80,66,20)),fillp('#3A1D14',.28));fluff_top(c,x,y,7.,rot=r,s=s,sw=(.25,-.25)[(v//2)%2])
    # and the small one, right in front of us, from behind
    b=step(v,[(0,dict(tuft=(.9,.3,1.3),hN=(-46,-60),hF=(48,-60),sy=1.08)),(6,dict(tuft=(.1,.2,1.2),hN=(-50,-50),hF=(52,-50))),(12,dict(tuft=(-.1,.05,1.2),hN=(-46,-30),hF=(48,-30))),(14,dict(tuft=(-.35,.3,1.15),hN=(-36,-20),hF=(38,-20),lean=-.12)),(26,dict(tuft=(-.2,-.4,1.35),hN=(-50,-70),hF=(52,-70),sy=1.1,sx=.92))]);yy=step(v,[(0,1230.),(2,1170.),(4,1130.),(6,1112.),(24,1120.),(26,1170.),(28,1270.)])
    c.save();c.translate(500,yy);moteback(c,0,0,6.4,10.,**b);c.restore();vignette(c,WARM,.55);return fr.arr()
def c5(v):
    """v 0..10. It slips off. Tak"""
    fr=Frame('#120D16');c=fr.c;jamb(c);y=step(v,[(0,0.),(2,-40.),(4,60.),(6,260.),(8,700.)])
    if v<2: cablep_(c,[(-80,150),(420,330),(740,444),(960,490),(1186,474),(1440,430),(2000,340)])
    else: cablep_(c,[(-80,150+y*1.2),(420,300+y*1.4),(820,330+y*1.5),(1180,360+y*1.3),(1520,520+y*1.2),(2000,560+y)])
    if v<6: hits(c,1180,460,90,190+20*v,(-2.0,-1.4,-.8,-.2,.4),13)
    vignette(c,WARM,.6);return fr.arr()
def c6(v):
    """v 0..40. They drop in again like two coins. They spin, they stand. He blinks. He sees who is coming"""
    fr=Frame('#4E6270');c=fr.c;lampbg(c);A=step(v,[(0,None),(2,(.0,-1.1,1.,1.)),(4,(.0,.62,1.,1.)),(6,(.0,.30,1.,1.)),(8,(.0,.58,.75,1.)),(10,(.0,.44,.25,1.)),(12,(.0,.36,.85,1.)),(14,(.0,.24,.2,1.)),(16,(.0,.12,1.,1.))]);B=step(v,[(0,None),(4,(.0,-1.1,1.,1.)),(6,(.0,.62,1.,1.)),(8,(.0,.32,1.,1.)),(10,(.0,.56,.6,1.)),(12,(.0,.42,.15,1.)),(14,(.0,.30,.9,1.)),(16,(.0,.20,.3,1.)),(18,(.0,.12,1.,1.))])
    o=step(v,[(0,1.),(20,.55),(21,.04),(23,.6),(24,1.)]);lw=0.
    if v>=28: A=(.05,step(v,[(28,-.46),(34,-.30),(36,-.10)]),1.,step(v,[(28,.75),(30,.9),(34,1.1)]));B=(.05,A[1],1.,A[3])
    lamps(c,[(610,470,300,o,lw,[A] if A else None),(1330,500,232,o,lw,[B] if B else None)])
    if v>=30: x,y,s=step(v,[(30,(1180.,-60.,1.4)),(32,(1120.,90.,2.2)),(34,(1050.,300.,3.4)),(36,(980.,640.,5.2)),(38,(960.,980.,7.6))]);c.save();c.translate(x,y);mo(c,0,0,s,1,9.,sh=False,eye=(1.2,1.2) if v<36 else (.05,.05),look=(0.,.6),tuft=(0.,-.2 if (v//2)%2 else .2,1.35),hN=(-50,-70),hF=(52,-70));c.restore()
    vignette(c,WARM,.55);return fr.arr()
def c7(v):
    """v 0..36. Softly. On the nose. And next to it somebody comes down who has nobody to catch him"""
    if v>=14: return __import__('game').c7b(v)                 # B, from where nobody stands
    cam=(1120,640,1.12);w=lwz(cam);fr,c=room(cam)
    b=step(v,[(0,dict(hx=230,hy=-250,hr=.05,jaw=0.,look=(.6,-.9),lid=(0.,0.))),(4,dict(hx=244,hy=-190,hr=.16,jaw=0.,look=(.75,-.2),lid=(.1,.1))),(6,dict(hx=248,hy=-150,hr=.22,jaw=0.,look=(.75,-.1),lid=(.2,.2))),(8,dict(hx=246,hy=-162,hr=.20,jaw=0.,look=(.75,-.15),lid=(.15,.15))),(18,dict(hx=246,hy=-162,hr=.20,jaw=0.,look=(.95,.3),lid=(.0,.0))),(20,dict(hx=242,hy=-172,hr=.16,jaw=.04,look=(.95,.45),lid=(.0,.0)))])
    croc(c,640,t=v,tail=tail4(),bag=.7,pole=-.05,**b);S=1.18;nx=640+S*(b['hx']+ (250*cos(b['hr'])+20*sin(b['hr'])));ny=G_+S*(b['hy']+250*sin(b['hr'])-52)
    y=step(v,[(0,ny-420),(2,ny-150),(4,ny)]) if v<4 else ny;q=step(v,[(0,dict(eye=(1.2,1.2),look=(-.3,.7),hN=(-46,-70),hF=(48,-70),tuft=(0.,.1,1.35))),(4,dict(eye=(.05,.05),sy=.74,sx=1.22,tuft=(.9,.9,1.),hN=(-46,-14),hF=(48,-14))),(6,dict(eye=(.05,.05),sy=.86,sx=1.10,tuft=(.4,.8,1.))),(8,dict(eye=(1.1,1.1),look=(-.8,-.5),tuft=(.1,.4,1.1)))])
    mo(c,nx,y,1.3,-1,w,sh=False,**q)
    if v>=14:
        yy=step(v,[(14,120.),(16,560.),(18,G_),(20,G_)]);z=step(v,[(14,dict(turn=.2,mouth='laugh',m=1.,eye=(1.15,1.15),sy=1.15,sx=.9,hN=(-140,-200,'open',-.4),hF=(150,-200,'open',.4),earN=(-.2,-.3,1.15),earF=(.2,.3,1.15))),(18,dict(turn=.2,sy=.22,sx=1.7,mouth='laugh',m=.8,eye=(.05,.05),hN=(-150,-6,'open',.1),hF=(160,-6,'open',-.1),earN=(-1.5,.2,1.),earF=(1.5,.2,1.))),(20,dict(turn=.2,sy=.30,sx=1.55,mouth='laugh',m=.8,eye=(.05,.05),hN=(-150,-6,'open',.1),hF=(160,-6,'open',-.1),earN=(-1.5,.2,1.),earF=(1.5,.2,1.))),(28,dict(turn=-.3,sy=1.16,sx=.9,mouth='laugh',m=.8,eye=(1.15,1.15),look=(-.6,-.4),hN=(-110,-220,'open',-.2),hF=(120,-220,'open',.2),earN=(-.2,.0,1.12),earF=(.2,.0,1.12))),(30,dict(turn=-.5,mouth='laugh',m=.8,eye=(1.15,1.15),look=(-.8,-.4),hN=(-120,-180,'open',-.2),hF=(130,-190,'open',.2),earN=(-.5,.3,1.05),earF=(.4,.3,1.05)))]);fl(c,1620.,yy,1.12,1,w,sh=v>=18,**z)
        18<=v<26 and [puffy(c,1620+g*(190+16*(v-18)),G_-8,30,(v-18)/8.,i) for i,g in enumerate((-1,1))]
    return rend(fr,cam)
def c8(v):
    """v 0..86. My turn, my turn. The small one doesn't hear it. It looks at the lamps. It looks at the edge of the door. It looks at the lamps"""
    cam=(1010,640,2.05);w=lwz(cam);fr,c=room(cam);b=step(v,[(0,dict(hx=246,hy=-162,hr=.16,jaw=.10,look=(.95,.25),lid=(.12,.12),lida=(.1,.1))),(40,dict(hx=246,hy=-162,hr=.16,jaw=.16,look=(.95,.2),lid=(.22,.22),lida=(.15,.15)))]);bl_=v in(30,31,62,63);bl_ and b.update(lid=(1.,1.))
    croc(c,520,s=1.45,t=v,tail=tail4(),bag=.7,pole=-.05,**b);nx,ny=1172.,G_-226.
    q=step(v,[(0,dict(eye=(1.1,1.1),look=(-.75,-.7),tuft=(.1,.4,1.1))),(26,dict(eye=(.05,.05),look=(-.75,-.7),tuft=(.0,.4,1.1))),(28,dict(eye=(1.2,1.2),look=(-.98,.1),tuft=(-.55,.2,1.2),lean=-.12)),(48,dict(eye=(.05,.05),look=(-.98,.1),tuft=(-.4,.2,1.2),lean=-.06)),(50,dict(eye=(1.2,1.2),look=(-.75,-.75),tuft=(-.15,.1,1.25),sy=1.05)),(78,dict(eye=(.55,.55),look=(-.75,-.75),tuft=(.3,.7,1.05),sy=.97))])
    mo(c,nx,ny,1.75,-1,w,sh=False,hN=(-28,-16),hF=(30,-16),**q)
    # and he, from the right: pushes, points at himself, both arms up
    x=step(v,[(0,1760.),(2,1600.),(4,1468.),(6,1440.),(8,1452.)]);z=step(v,[(0,dict(mouth='laugh',m=.8,look=(.8,-.3),lean=.14,hN=(-60,-170,'open',-.2),hF=(130,-190,'open',.1))),(10,dict(mouth='laugh',m=.7,look=(.8,-.4),hN=(-20,-96,'point',2.9),eN=.7,hF=(110,-40,'rest',0.))),(18,dict(mouth='laugh',m=.7,look=(.8,-.4),hN=(-20,-96,'point',2.9),eN=.7,hF=(110,-40,'rest',0.),sy=.93,sx=1.05)),(20,dict(mouth='laugh',m=.9,look=(.8,-.5),hN=(-110,-240,'open',-.2),hF=(120,-240,'open',.2),sy=1.10,sx=.94,up=26)),(24,dict(mouth='laugh',m=.9,look=(.8,-.5),hN=(-110,-230,'open',-.2),hF=(120,-230,'open',.2))),
        (36,dict(mouth='smile',look=(.8,-.4),hN=(-96,-150,'open',-.2),hF=(110,-150,'open',.2))),(44,dict(mouth='smile',look=(.8,-.05),hN=(-96,-60,'rest',.1),hF=(104,-50,'rest',0.),earN=(-.55,.6,1.),earF=(.4,.6,1.))),(58,dict(mouth='flat',look=(.8,-.05),hN=(-96,-60,'rest',.1),hF=(104,-50,'rest',0.),earN=(-.7,.8,1.),earF=(.5,.8,1.)))])
    fl(c,x,G_+30,1.5,-1,w,**{**dict(turn=1.,eye=(.05,.05) if v in(40,41,70,71) else (1.1,1.1),earN=(-.4,.4,1.),earF=(.3,.4,1.)),**z});return rend(fr,cam,.6)
def c9(v):
    """v 0..20. What it looks at: the edge of the door. The cord lies on the floor. The paint is off, and not only since today"""
    fr=Frame('#120D16');c=fr.c;jamb(c);c.drawRect(skia.Rect(-10,850,1930,1090),fillp('#9A6440'));c.drawRect(skia.Rect(-10,844,1930,854),fillp(INK));[c.drawPath(topath(np.array([(960+i*330,854),(968+i*330,854),(980+i*620,1090),(964+i*620,1090)],float)),fillp('#6B4028')) for i in range(-4,5)]
    P=Pen(c,8.);[P.shape(L,'#C99A70') for L in([(1120,300,0),(1180,286,0),(1180,360,0),(1132,350)],[(1104,620,0),(1180,604,0),(1180,700,0),(1118,690)])];y=step(v,[(0,-620.),(2,-330.),(4,-60.),(6,-120.),(8,0.)]);b_=step(v,[(0,1.),(6,.5),(8,0.)]);cablep_(c,[(-80,950+y*1.0),(420,974+y*.9+60*b_),(820,952+y*.8),(1180,970+y*.6-50*b_),(1520,944+y*.8),(2000,966+y*1.1)]);4<=v<12 and [puffy(c,x,940,20,(v-4)/8.,i) for i,x in enumerate((330,1240,1660))]
    if 12<=v<18: hits(c,1190,320 if v<15 else 650,24,60,(-.9,-.3,.3,.9),7)
    vignette(c,WARM,.6);return fr.arr()
def c8b(v): return c8(v+(44 if v<8 else 54))
SHOTS=[('c1',44),('c2',16),('c3',34),('c4',30),('c5',10),('c6',40),('c7',36),('c8',42),('c9',26),('c8b',32)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
