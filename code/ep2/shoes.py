"""Episode 2, "The Cord". Scene D, the slippers. Acted, not cycled. python3 shoes.py d1:0-30 ... -> /tmp/acts_d1.jpg"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from tight import *
import tight as TI
def lint2(c,x,y,s,w,u=1.,cook=False,**k): CH.lint(c,x,y,s,w,u,cook,**k);cookiebtn(c,x-46*s,y-42*s,21*s,.05,w*.8,0.,.25)      # his button is made of biscuit now
OFF=dict(hx=78.,hy=-66.,jaw=.0,lamp=0,lid=(0,0),lida=(0,0),look=(0,0))
def d1(v):
    """v 0..34. In the middle of a laugh: shff. The laugh stays where it is. Shff"""
    cam=(1050,600,1.90);w=lwz(cam);fr,c=room(cam);b=step(v,[(0,dict(hx=246,hy=-186,hr=.16,jaw=.16,look=(.8,-.2),lid=(.12,.12))),(4,dict(hx=246,hy=-178,hr=.18,jaw=.16,look=(.8,-.2),lid=(.12,.12))),(8,dict(hx=246,hy=-186,hr=.16,jaw=.10,look=(.6,-.1),lid=(0.,0.),pup=.6)),(12,dict(hx=246,hy=-186,hr=.16,jaw=.06,look=(-.95,-.1),lid=(0.,0.),pup=.6))])
    croc(c,560,s=1.40,t=v,tail=tail4(),bag=.7,pole=-.05,**b);nx,ny=1190.,step(v,[(0,G_-262.),(4,G_-252.),(8,G_-262.)])
    k=(v//4)%2
    q=step(v,[(0,dict(mouth='laugh',m=1.,eye=(.05,.05),sy=.95,sx=1.03,hN=(-130,-150,'open',-.3),hF=(140,-150,'open',.3),earN=(-.8,.6,1.),earF=(.7,.6,1.))),(4,dict(mouth='laugh',m=1.,eye=(.05,.05),sy=1.05,sx=.97,hN=(-130,-190,'open',-.3),hF=(140,-190,'open',.3),earN=(-.5,.2,1.05),earF=(.4,.2,1.05))),
        (8,dict(mouth='laugh',m=1.,eye=(1.2,1.2),pup=.55,look=(0.,0.),sy=1.05,sx=.97,hN=(-130,-190,'open',-.3),hF=(140,-190,'open',.3),earN=(-.12,.0,1.15),earF=(.12,.0,1.15))),(14,dict(mouth='laugh',m=1.,eye=(1.2,1.2),pup=.55,look=(-.95,-.05),sy=1.05,sx=.97,hN=(-130,-190,'open',-.3),hF=(140,-190,'open',.3),earN=(-.75,-.3,1.12),earF=(-.45,-.3,1.12))),(26,dict(mouth='laugh',m=1.,eye=(1.2,1.2),pup=.45,look=(-.95,-.05),sy=1.02,hN=(-130,-190,'open',-.3),hF=(140,-190,'open',.3),earN=(-.95,-.4,1.12),earF=(-.65,-.4,1.12)))])
    mo(c,nx-250,ny-24+(8 if 0 else 0),1.7,1,w,sh=False,**(dict(eye=(.05,.05),hN=(-40,-60),hF=(42,-60),tuft=(0.,.2,1.2),up=10*k) if v<8 else dict(eye=(1.25,1.25),look=(-.9,0.),hN=(-40,-60),hF=(42,-60),tuft=(-.5 if v>=14 else 0.,.0,1.3))))
    fl(c,nx+40,ny,1.42,1,w,sh=False,turn=.35,**q);return rend(fr,cam,.6)
def lintm(c,x,y,s,w,open_=0.): mo(c,x,y,s,1,w,button=True,heap=.92,sy=.44,sx=1.5,eye=(open_ or .05,.05),tuft=(1.5,1.4,.9)) if 0 else mo(c,x,y,s,1,w,heap=1.)
def slip_r(c,x,**k): HU.slippers(c,x,MO.SY,MO.SS,w=5.,sh='#3A2018',**k)
def d2(v):
    """v 0..46. Three things drop where they stand. Click"""
    if v>=12: return __import__('game').d2b(v)                 # B, from where nobody stands
    cam=(1050,620,1.0);w=lwz(cam);fr,c=room(cam);X=700.
    if v<4: b=dict(hx=246,hy=-186,hr=.16,jaw=.06,look=(-.95,-.1),lid=(0.,0.),pup=.6)
    else: b=step(v,[(4,dict(hx=200,hy=-190,hr=.3,jaw=.0,look=(-.4,.2),lid=(.5,.5))),(6,dict(OFF,hy=-40.,hx=84.,sy=.93,sx=1.04)),(8,dict(OFF,hy=-78.)),(10,dict(OFF))])
    croc(c,X,t=v,tail=[(-430,-440),(-560,-330),(-700,-60),(-1000,-10),(-1500,-20),(-2300,-30)],**{'bag':.7 if v<4 else .32,'pole':-.05,**b})
    nx=X+1.18*430;ny=G_-1.18*188
    if v<2: mo(c,nx-190,ny-16,1.3,1,w,sh=False,eye=(1.25,1.25),look=(-.9,0.),hN=(-40,-60),hF=(42,-60),tuft=(-.5,.0,1.3));fl(c,nx,ny,1.12,1,w,sh=False,turn=.35,mouth='laugh',m=1.,eye=(1.2,1.2),pup=.45,look=(-.95,-.05),hN=(-130,-190,'open',-.3),hF=(140,-190,'open',.3),earN=(-.95,-.4,1.12),earF=(-.65,-.4,1.12))
    elif v<6:
        y=step(v,[(2,ny-60),(4,ny+90)]);sq=(1.12,.92) if v<4 else (.7,1.25);fl(c,nx+110,y,1.12,1,w,sh=False,rot=.2,turn=.35,mouth='flat',eye=(.05,.05),sy=sq[0],sx=sq[1],hN=(-120,-220,'open',-.3),hF=(130,-220,'open',.3),earN=(-.2,-.5,1.1),earF=(.2,.5,1.1));mo(c,nx+330,y-20,1.3,1,w,sh=False,eye=(.05,.05),sy=sq[0],sx=sq[1],hN=(-40,-76),hF=(42,-76))
    else:
        j=step(v,[(6,.75),(8,1.15),(10,.96),(12,1.)]);c.save();c.translate(1370,G_+6);c.scale(2-j,j);lint2(c,0,0,1.1,w,1.,False);c.restore();c.save();c.translate(1620,G_+6);c.scale(2-j,j);mo(c,0,0,1.3,1,w,heap=1.);c.restore()
        6<=v<15 and [puffy(c,xx+g*(kk+13*(v-6)),G_-8,26,(v-6)/9.,i) for xx,kk in((1370,170),(1620,90)) for i,g in enumerate((-1,1))]
    if v>=16:                                                    # shff. And now one sees whose they are
        T=v-16;ST=HU.STRIDE*MO.SS;x=-560.+ST*T/24.;slip_r(c,x,step=(T/24.+.02)%1. or 1e-3)
    return rend(fr,cam)
def toe(c,x,y,s,up=0.,dark=0.):
    """a slipper that comes straight at us, from the floor. y = where the sole stands"""
    H_=1800./s;P=Pen(c,max(5.,7.*min(1.4,s)),None,3);D=lambda h:mix(h,'#241A24',dark) if dark else h;T=lambda L:[(x+q[0]*s,y-up*s+q[1]*s,*q[2:]) for q in L]
    c.drawPath(topath(ellp(x+20*s,y+6*s,250*s*(1-.2*min(1,up/160.)),26*s,30)),fillp('#3A1D14',.5))
    # the leg, a long way up
    P.shape(T([(-150,-250,0),(-176-.09*H_,-900-H_,0),(176+.09*H_,-900-H_,0),(150,-250,0)]),D('#D9DCE4'));[P.fill(T([(q,-250,0),(q*(1.17+.0006*H_),-900-H_,0),(q*(1.17+.0006*H_)+30,-900-H_,0),(q+26,-250,0)]),D('#8FA0BE')) for q in(-130,-66,-4,58,116)];P.shape(T([(-120,-170,0),(-124,-280,0),(124,-280,0),(120,-170,0)]),D('#E3A98A'))
    P.shape(T([(-190,-150),(-206,-206),(-160,-240),(-90,-226),(-30,-250),(40,-230),(110,-246),(176,-226),(204,-180),(184,-140)]),D('#E6E1D8'))
    X=P.shape(T([(-216,-20,0),(-230,-90),(-196,-160),(-110,-200),(0,-212),(110,-200),(196,-160),(230,-90),(216,-20,0)]),D('#8E3D3B'))
    P.clip(X,lambda:([P.fill(T([(q,-260,0),(q+34,-260,0),(q+46,20,0),(q-6,20,0)]),D('#A6544C'),.9) for q in(-190,-90,14,120)],[P.fill(T([(-260,yy,0),(0,yy-26),(260,yy,0),(260,yy+22,0),(0,yy-4),(-260,yy+22,0)]),D('#4E2A2C'),.6) for yy in(-150,-84)]))
    P.stroke(X,None,True);P.shape(T([(44,-116,0),(120,-126,0),(128,-62,0),(50,-54,0)]),D('#6E6A72'))
    P.shape(T([(-232,-24,0),(0,-30),(232,-24,0),(226,16),(120,24),(-120,24),(-226,16)]),D('#4A3A38'))
def toe(*a,**k):
    """B's slippers from the front: the same worn pair as from the side"""
    from slipfront import toe as t;return t(*a,**k)
def soleup(c,y,dark=.0):
    """the sole of it, right above us. Somebody has walked through half a life on that"""
    P=Pen(c,13.,None,2);X=P.shape([(-60,-80,0),(1980,-80,0),(1960,y-120),(1760,y-20),(1300,y+24),(960,y+30),(560,y+20),(170,y-24),(-40,y-130)],'#4A3A38');P.clip(X,lambda:[P.fill([(q,-80,0),(q+70,-80,0),(q+70+(960-q)*.08,y+60,0),(q+(960-q)*.08,y+60,0)],'#3B2D2E') for q in range(-20,1960,170)]);P.stroke(X,None,True)
    P.shape([(1240,y-190,0),(1420,y-206,0),(1440,y-110,0),(1256,y-98,0)],'#6A5552');c.drawPath(topath(ellp(620,y-170,90,44,20)),fillp('#CFA04C'));P.stroke(cr(ell(620,y-170,90,44,n=18),True),9.,True)
def d3(v):
    """v 0..66. From down there, along the lint: two soles. They come. One stays in the air above us"""
    cam3=Cam((1700,46,-1500),(-1100,240,-1340),1050,0);fr=Frame(WARM.deep);c=fr.c;room3(c,cam3,WARM,x0=-3600.,left=-3600.,z0=-9000.,rug=False,things=(('lamp',160,-260,1.1),('closet',-1150,-240,1.25)))
    T=(0,10,20,30,40);hop=max([0]+[(14,-9,5,-2)[(v-a)//2]*k for a,k in zip(T,(.2,.35,.6,1.,1.5)) if 0<=v-a<8]);c.save();c.translate(0,hop)
    POS=[(690.,640.,.30),(960.,676.,.44),(640.,726.,.66),(1130.,800.,1.02),(520.,900.,1.60)]
    n=max(i for i,a in enumerate(T) if v>=a);show=[i for i in(n-1,n) if i>=0]
    air=None
    if n+1<len(T) and v>=T[n]+4 and n>=1: u=(v-T[n]-4)/6.;a,b=POS[n-1],POS[n+1];air=(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u);show=[n]
    L=[(POS[i],0.) for i in show]+([(air,70.)] if air else [])
    if n==len(T)-1 and v>=46: L=[(POS[4],0.)]
    for (x,y,s),up in sorted(L,key=lambda q:q[0][2]): toe(c,x,y,s,up,.0)
    if v>=46: y=step(v,[(46,-60.),(48,170.),(50,330.),(52,380.),(54,366.),(62,366.)]);c.drawRect(skia.Rect(-10,-10,1930,1100),fillp('#1A1017',step(v,[(46,.12),(48,.25),(50,.34)])));soleup(c,y)
    # in front, very near: what's lying here is dust
    P=Pen(c,10.,None,1);X=P.shape([(760,1140,0),(800,1010),(880,960),(930,900,0),(980,930),(1090,880),(1220,872),(1330,900),(1410,860,0),(1424,916),(1560,900),(1700,930),(1800,900,0),(1810,960),(1900,990),(1990,1140,0)],FU);P.fill([(760,1180,0),(840,1050),(1200,980),(1600,1000),(1990,1100),(1990,1180,0)],FUD,1.,X);P.shape([(1660,960),(1760,900),(1880,850),(2000,846,0),(2000,900),(1900,930),(1800,980)],FU)
    e=step(v,[(0,.05),(12,.7),(16,.9),(28,.9),(32,.05),(46,.05),(56,.5),(60,.05)])
    if e>.1: Q=P.shape(ell(1160,1000,66,72*e,n=18),'#FBF6EA');P.fill(ell(1160-22+(0 if v<46 else 22),1000-(0 if v<46 else 26*e),19,26*min(1,e*1.2),n=14),INK,1.,Q)
    else: P.line([(1096,1004),(1130,990),(1190,990),(1226,1006)],11.,(.25,.25))
    c.restore();vignette(c,WARM,.6);return fr.arr()
def d4(v):
    """v 0..44. A vacuum cleaner. It's off. One lamp opens a crack: don't you move. It shuts again"""
    cam=(960,770,1.95);w=lwz(cam);fr,c=room(cam);o=step(v,[(0,0.),(12,.18),(14,.42),(16,.36),(34,.12),(36,0.)]);lk=(.95,.4) if v<26 else (0.,.35)
    croc(c,700,t=v,s=1.18,tail=[(-430,-440),(-560,-330),(-700,-60)],bag=.32,**dict(OFF,**({} if o<=0 else dict(lamp=1,lid=(1.,1.-o),look=lk,pup=.9))))
    lint2(c,1300,G_+6,1.1,w,1.,False,peek=1. if 20<=v<30 else 0.,look=(-.8,0.));mo(c,1520,G_+6,1.3,1,w,heap=1.)
    return rend(fr,cam,.6)
def d5(v):
    """v 0..40. A hand. It takes hold. One finger after the other"""
    cam=(420,350,1.75);w=lwz(cam);fr,c=room(cam);y=step(v,[(0,-300.),(2,-60.),(4,150.),(6,330.),(8,378.),(10,366.)]);p=step(v,[(0,.0),(12,.25),(16,.5),(20,.75),(24,1.)]);jy=step(v,[(0,0.),(8,9.),(10,-3.),(12,0.),(24,5.),(26,0.),(32,-10.),(34,-16.)])
    c.save();c.translate(0,jy);croc(c,760,t=v,bag=.32,tail=[(-430,-440),(-560,-330),(-700,-60),(-1000,-10)],**OFF);c.restore();HU.handdown(c,532,y+jy,1.05,.55+.45*p,1.,w=w*1.2,ring=1.,tilt=.30-.10*(1-p))
    for k,T in enumerate((12,16,20,24)):
        if T<=v<T+4: x_,y_=(470+34*k,372+jy);hits(c,x_,y_,34,64,(-2.6,-1.9,2.4),6)
    return rend(fr,cam)
def d6(v):
    """v 0..46. He knows what comes now. He looks at the two of them"""
    fr=Frame('#4E6270');c=fr.c;lampbg(c);o=step(v,[(0,0.),(4,.5),(6,1.),(20,1.),(21,.05),(23,1.),(34,.8)]);s=step(v,[(0,1.),(6,.45),(12,.55),(24,.8)]);px,py=step(v,[(0,(0.,.05)),(12,(0.,.05)),(24,(.50,.42)),(34,(.50,.44))]);q=(2,-2)[(v//2)%2] if v<14 else 0;c.save();c.translate(q,0)
    lamps(c,[(610,470,300,max(.02,o),0.,[(px,py,1.,s)]),(1330,500,232,max(.02,o),0.,[(px,py,1.,s)])]);c.restore();vignette(c,WARM,.55);return fr.arr()
def d7(v):
    """v 0..64. The slippers go round the corner. Nothing. Nothing. Snap"""
    if v>=26: return __import__('game').d7b(v)                 # B, from where nobody stands
    cam=(330,560,.86);w=lwz(cam);fr,c=room(cam);X=760.
    b=dict(hx=78.,hy=-70.,hr=.0,jaw=.0,look=(-.9,-.1),lid=(0.,0.),lida=(-.25,-.25),pup=.7) if v<46 else step(v,[(46,dict(hx=78.,hy=-110.,hr=-.06,jaw=.0,look=(-.9,-.1),lid=(0.,0.),pup=.35,sy=1.06)),(48,dict(hx=78.,hy=-92.,hr=-.02,jaw=.0,look=(-.9,-.1),lid=(0.,0.),pup=.4))])
    croc(c,X,t=v,bag=.32,tail=[(-430,-440),(-560,-330),(-700,-60),(-960,10),(-1040,-30),(-930,-60),(-860,-10),(-1060,24),(-1300,-20),(-1700,-20)],**b)
    ST=HU.STRIDE*MO.SS;x=140.-ST*v/24.
    if x>-1500: c.save();c.translate(x,0);c.scale(-1,1);c.translate(-x,0);HU.slippers(c,x,MO.SY,MO.SS,w=5.,sh='#3A2018',step=(v/24.+.02)%1. or 1e-3);c.restore()
    lint2(c,1420,G_+6,1.1,w,1.,False);return rend(fr,cam)
def loops(R3,x0=-80,x1=2000,y=850.,C=(470.,950.,1420.),lift=0.):
    """the cord on the floor with its loops. R3: how large they still are"""
    L=[(x0,y-40-lift*2)]
    for cx,r in zip(C,R3):
        if r<6: L.append((cx,y+6*(1-lift/200.)-lift));continue
        L.append((cx-r*1.6,y+4-lift));[L.append((cx+r*1.25*sin(a),y-.42*r+.42*r*cos(a)-lift)) for a in np.linspace(-.25,2*pi+.25,13)];L.append((cx+r*1.6,y+2-lift))
    return L+[(x1,y-60-lift*2.4)]
def d8(v):
    """v 0..58. Lazy loops from the wall to him. Somebody pulls. One less. One less. The last one lies round the leg of the table"""
    fr=Frame('#5F7180');c=fr.c;[c.drawRect(skia.Rect(i*260-60,-10,i*260+70,620),fillp('#6A7D8C')) for i in range(9)];c.drawRect(skia.Rect(-10,600,1930,1090),fillp('#9A6440'));c.drawRect(skia.Rect(-10,520,1930,606),fillp('#4F6070'));c.drawRect(skia.Rect(-10,602,1930,612),fillp(INK));c.drawRect(skia.Rect(-10,514,1930,524),fillp(INK))
    for i in range(9): c.drawPath(topath(np.array([(960+(i-4)*250,612),(966+(i-4)*250,612),(966+(i-4)*560,1090),(956+(i-4)*560,1090)],float)),fillp('#6B4028'))
    c.drawPath(topath(np.array([(300,612),(900,612),(700,1090),(-160,1090)],float)),fillp('#DDA45C',.55))
    A=step(v,[(0,(150,150,150)),(6,(170,150,150)),(8,(110,150,150)),(10,(56,156,150)),(12,(0,150,150)),(18,(0,168,150)),(20,(0,100,150)),(22,(0,46,156)),(24,(0,0,150)),(30,(0,0,130)),(32,(0,0,112)),(34,(0,0,104)),(40,(0,0,100)),(42,(0,0,0))]);lf=step(v,[(0,0.),(30,20.),(34,46.),(42,190.),(44,120.),(46,170.),(48,150.)]);j=(6,-6)[(v//2)%2]*(1. if v>=42 else .8 if v>=34 else 0.)
    P=Pen(c,9.,None,1);bend=step(v,[(0,0.),(32,6.),(34,16.),(38,22.),(42,-14.),(44,6.),(46,0.)]);K=loops([a*.86 for a in A],lift=lf);K=[(x,y+(j if 0<i<len(K)-1 else 0)) for i,(x,y) in enumerate(K)]
    # the leg of the table: the back half of the loop runs behind it
    def leg(): P.shape([(1340-bend,-60,0),(1346-bend*.6,420),(1376,700),(1392,858,0),(1450,858,0),(1466,700),(1494-bend*.6,420),(1500-bend,-60,0)],'#7A4E38');P.fill([(1450-bend*.6,-60,0),(1450-bend*.6,420),(1440,700),(1434,850,0),(1450,850,0),(1466,700),(1490-bend*.6,420),(1496-bend,-60,0)],'#5E3A2A');P.line([(1376-bend*.6,120),(1384-bend*.6,420),(1404,700)],7.,(.2,.3),'#A06A4E')
    c.drawPath(topath(ellp(1430,868,130,22,24)),fillp('#3A1D14',.45))
    X=cr(K,False,8)
    def cab(M,G=None): M=np.array(M);G=M if G is None else np.array(G);P.stroke(M,40.,False);P.stroke(G,25.,False,col='#4B4757');P.stroke(G-np.array([0,6]),5.,False,col='#6E697C')
    cab(X);leg()
    if A[2]>0: m=(X[:,0]>1420-1.4*A[2])&(X[:,1]>850-lf-.20*A[2]);idx=np.where(m)[0];seg=np.split(idx,np.where(np.diff(idx)>1)[0]+1);[cab(X[s],X[max(0,s[0]-4):s[-1]+5]) for s in seg if len(s)>3]
    if 42<=v<48: hits(c,1420,800,90,190,(-2.6,-2.1,-1.5,-.9,-.4),13)
    for T,x in((12,470),(24,950)):
        if T<=v<T+5: hits(c,x,y_:=846,30,76,(-2.2,-1.57,-.9),9)
    vignette(c,WARM,.6);return fr.arr()
def d9(v):
    """v 0..60. Tak. The light is on, and nobody is there. Behind him something red gets up. It hums, and it doesn't stop any more"""
    fr=Frame('#4E6270');c=fr.c;j=(3,-3)[(v//2)%2] if v>=12 else 0;k=step(v,[(0,0.),(8,-26.),(10,14.),(12,0.)]);up=step(v,[(0,0.),(22,.30),(24,.62),(26,.95),(28,.86),(30,.90)])
    c.save();c.translate(k,0);lampbg(c);c.restore();c.save();c.translate(k+j,j*.4);lampfoot(c)              # the hum shakes him, not the wall
    if up>0: P=Pen(c,12.,None,2);y=1000-920*up;X=P.shape([(620,1100,0),(560,880*.3+y*.7+130),(650,y+110),(860,y+10),(1000,y-16),(1160,y+20),(1360,y+130),(1430,880*.3+y*.7+140),(1380,1100,0)],'#8F3B3F');P.fill([(1040,1140,0),(1180,700),(1140,y+60),(1360,y+130),(1450,700),(1400,1140,0)],'#6C2A31',.8,X);[P.line([(960+q*.5,y+60),(960+q,y+260),(960+q*1.1,900)],8.,(.2,.3),'#6C2A31') for q in(-150,-10,140)];P.stroke(X,None,True);lampfoot(c)
    s=step(v,[(0,.8),(8,.8),(10,1.05),(12,.6),(13,.28),(14,.1),(15,0.)]);px,py=(.50,.44) if v<10 else (.0,.05);lamps(c,[(610,470,300,1.,0.,[(px,py,1.,s)] if s else None),(1330,500,232,1.,0.,[(px,py,1.,s)] if s else None)])
    c.restore();vignette(c,WARM,.55);return fr.arr()
def lampfoot(c):
    P=Pen(c,12.);P.shape([(-200,1240,0),(-60,1010),(420,900),(960,880),(1500,930),(1960,1080),(2100,1240,0)],EN);[P.shape([(x-60,820,0),(x+60,820,0),(x+74,930,0),(x-74,930,0)],'#7B7486') for x in(610,1330)]
def d10(v):
    """v 0..76. The small ones still lie there. He turns to them. Something begins to slide. One eye opens: oh, is it on again?"""
    cam=(1120,620,1.02);w=lwz(cam);fr,c=room(cam);X=560.;j=(2.5,-2.5)[(v//2)%2]
    b=step(v,[(0,dict(hx=90,hy=-120,hr=.0,jaw=.0)),(10,dict(hx=110,hy=-210,hr=-.10,jaw=.0)),(12,dict(hx=124,hy=-236,hr=-.14,jaw=.02)),(22,dict(hx=170,hy=-230,hr=.04,jaw=.04)),(24,dict(hx=204,hy=-214,hr=.12,jaw=.08)),(38,dict(hx=214,hy=-190,hr=.12,jaw=.30)),(40,dict(hx=226,hy=-170,hr=.10,jaw=.62)),(42,dict(hx=222,hy=-176,hr=.10,jaw=.56))])
    croc(c,X+j,t=v,taut=True,bag=1.25,**b)
    g=max(0,v-42)
    for i in range(9):                                           # crumbs, a feather of lint: on their way already
        u=(g*(.7+.5*hs(i,71))-3*i)/22.;x0=1180+620*hs(i,72);y0=G_+20+46*hs(i,73);xx=x0+(X+520-x0)*max(0.,min(1.,u))**1.6;yy=y0+(G_-120-y0)*max(0.,min(1.,u))**3.
        if u<1.: c.save();c.translate(xx,yy);c.rotate(40*i+v*20*(u>0));Pen(c,w*.8).shape([(-9,-6),(8,-8),(11,5),(-6,8)],'#C98F58' if i%2 else FU);c.restore()
    sx_=step(v,[(0,0.),(48,-6.),(54,-14.),(60,-26.),(66,-40.)]);q=(2,-2)[(v//2)%2] if v>=44 else 0
    lint2(c,1450+sx_+q,G_+6,1.1,w,1.,False,peek=0. if v<56 else 1.,look=(-.8,-.2),earup=0. if v<62 else .5);mo(c,1700+sx_*.6+q,G_+6,1.3,1,w,heap=1.)
    if v>=44: [dash(c,1300-60*i-((v*26+i*160)%380),G_-40-46*i,1180-60*i-((v*26+i*160)%380),G_-52-50*i,6,'#FFF1D8',.7) for i in range(4)]
    return rend(fr,cam)
SHOTS=[('d1',34),('d2',30),('d3',66),('d4',44),('d5',40),('d6',46),('d7',54),('d8',58),('d9',60),('d10',24)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
