"""Episode 2, "The Cord". Scene E, nobody at home (beat 9). By B. Acted, not cycled. python3 pull.py e1:0-34 ... -> /tmp/acts_e1.jpg
The camera is where nobody stands. The lamps have no pupils in here, not once"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from shoes import *
from vrumm2 import RUL
from looks import mf_,snap
from angles import fluff_top
WIND='#FFF1D8'
def low3(cam,rug=False,things=(('lamp',160,-260,1.1),('closet',-1150,-240,1.25))): fr=Frame(WARM.deep);c=fr.c;room3(c,cam,WARM,x0=-3600.,left=-3600.,z0=-9000.,rug=rug,things=things);return fr,c
def hum(v,a=3.): return (a,-a)[(v//2)%2]
def pull_(c,M,v,n=14,sd=0,u=1.,box=(-60,1980,-40,1100),w=6.,near=.0):
    """what is on its way. Lines that all know where they are going: into M"""
    for i in range(n):
        a=((v//2*2)*.055*(.8+.5*hs(i,sd+4))+hs(i,sd+1))%1.;q=int(4*hs(i,sd+2));e=hs(i,sd+3);x0=(box[0],box[1],box[0]+(box[1]-box[0])*e,box[0]+(box[1]-box[0])*e)[q];y0=(box[2]+(box[3]-box[2])*e,box[2]+(box[3]-box[2])*e,box[3],box[2])[q]
        k=near+(1-near)*a**1.6;k2=min(1.,k+.05+.13*a);A=(x0+(M[0]-x0)*k,y0+(M[1]-y0)*k);B=(x0+(M[0]-x0)*k2,y0+(M[1]-y0)*k2)
        if i%3 and a<.9: dash(c,A[0],A[1],B[0],B[1],w*(1.2-a),WIND,.75*u)
        elif a<.93: lintbit(c,B[0],B[1],(15-10*a)*u,v*.3+i,3.4,i)
def shut_(c,g=0.):
    """the mouth is shut. No teeth, no temper. g 0..1: a crack, and it's dark in there"""
    c.save();c.translate(0,-250);c.scale(.98,.98);P=Pen(c,5.4);d=34*max(0.,g);A=lambda x:-57+24*(x/230.)**2
    P.shape([(-292,-14,0)]+[(x,A(x)) for x in(-230,-120,0,120,230)]+[(292,-14,0),(290,70),(238,130),(120,176),(-120,176),(-238,130),(-290,70)],'#1A0E16')
    P.shape([(-296,-8+d,0)]+[(x,A(x)+7+d) for x in(-230,-120,0,120,230)]+[(296,-8+d,0),(292,76+d*.4),(240,146+d*.4),(120,190+d*.4),(-120,190+d*.4),(-240,146+d*.4),(-292,76+d*.4)],RU);P.line([(-264,72+d*.5),(-218,120+d*.5),(-112,156+d*.5),(112,156+d*.5),(218,120+d*.5),(264,72+d*.5)],4.,(.1,.1),RUL)
    [(P.shape(ell(sg*292,-26,22,22,n=14),'#7B7486'),P.line([(sg*292-11,-33),(sg*292+11,-19)],4.,(0,0))) for sg in(-1,1)];c.restore()
def faceM(c,x,y,s,v,op=.0,sl=0.,sw=0.,wob=2.): c.save();c.translate(x+hum(v,wob),y);c.scale(s,s);mf_(c,0,op=op,lid=-.03,look=(0.,0.),sw=sw,pup=0.,bag=1.25,snarl=0.,sl=sl);op<-.05 and shut_(c,(op+.24)/.24);c.restore()
def e0(v):
    """v 0..52. From down there, the place of the soles. Where the sole was, now a hood comes. It hums. One eye opens: oh, it's on again! How nice"""
    cam3=Cam((1700,46,-1500),(-1100,300,-1340),1050,0);fr,c=low3(cam3)
    # three heaves, each one nearer, and then right above us
    x,y,s=step(v,[(0,(900.,700.,.98)),(4,(890.,730.,1.12)),(6,(900.,716.,1.08)),(14,(870.,800.,1.62)),(16,(880.,776.,1.54)),(24,(850.,940.,2.55)),(26,(864.,900.,2.40))]);k=v>=24
    c.drawPath(topath(ellp(x+20,min(1010,y+70),330*s,40*s,30)),fillp('#3A1D14',.5));faceM(c,x,y+30*s,s,v,op=step(v,[(0,-.24),(26,-.24),(30,-.16),(32,-.06)]),wob=1.5*s)
    for T,xx in((4,900),(14,880),(24,860)):
        if T<=v<T+8: [puffy(c,xx+g*(200+150*(T>10)+90*(T>20)+16*(v-T)),850+70*(T>10)+60*(T>20),34+16*(T>10),(v-T)/8.,i) for i,g in enumerate((-1,1))]
    if k: c.drawRect(skia.Rect(-10,-10,1930,1100),fillp('#1A1017',.20))
    if v>=30: pull_(c,(870,930),v,10,3,1.,(300,1980,700,1100))
    # the lint in front. What sticks out of it already points somewhere
    d=step(v,[(0,0.),(30,.12),(34,.30),(40,.55)]);P=Pen(c,10.,None,1);h=lambda x,y,a:(x-60*d,y+10*d,0)
    X=P.shape([(760,1140,0),(800,1010),(880,960),h(930-20*d,900,0),(980,930),(1090,880),(1220,872),(1330,900),h(1410-90*d,860+30*d,0),(1424,916),(1560,900),(1700,930),h(1800-110*d,900+24*d,0),(1810,960),(1900,990),(1990,1140,0)],FU);P.fill([(760,1180,0),(840,1050),(1200,980),(1600,1000),(1990,1100),(1990,1180,0)],FUD,1.,X)
    P.shape([(1660,960),(1760-60*d,900-60*d),(1880-150*d,850-90*d),(2000-250*d,846-120*d,0),(2000-200*d,900-40*d),(1900-80*d,930-10*d),(1800,980)],FU);cookiebtn(c,900-0,1040,52,.05,9.,0.,.25)
    e=step(v,[(0,.05),(12,.05),(36,.42),(38,1.),(48,.05),(50,1.)])
    if e>.1: Q=P.shape(ell(1160,996,74,82*e,n=18),'#FBF6EA');P.fill(ell(1160-34,996-30*e,20,28*min(1,e*1.2),n=14),INK,1.,Q)
    else: P.line([(1096,1004),(1130,990),(1190,990),(1226,1006)] if v<36 or v>=48 else [(1096,996),(1160,1012),(1226,996)],11.,(.25,.25))
    if 12<=v<16: P.line([(1090,1000),(1160,984),(1230,1000)],11.,(.2,.2))
    vignette(c,WARM,.6);return fr.arr()
def e1(v):
    """v 0..36. From behind the two of them. Knock, knock, knock. That's how one plays that. And the lamps?"""
    cam3=Cam((1820,150,-1560),(-1100,380,-1330),1050,3);fr,c=low3(cam3);x,y,s=880.,770.,1.62;c.drawPath(topath(ellp(x+20,y+66,330*s,44*s,30)),fillp('#3A1D14',.5));faceM(c,x,y+30*s,s,v,op=-.10,wob=3.);pull_(c,(890,800),v,9,7,.9,(200,1980,640,1100))
    K=(8,13,18);dn=any(a<=v<a+2 for a in K);up=any(a-3<=v<a for a in K);st=step(v,[(0,.30),(5,.05),(20,-.12),(28,.45)])
    P=Pen(c,8.);c.drawPath(topath(ellp(1230,1046,290,26,24)),fillp('#3A1D14',.5));c.drawPath(topath(ellp(1590,1050,120,14,20)),fillp('#3A1D14',.5))
    c.save();c.translate(1220,1040);c.scale(1.,.975 if dn else 1.);CH.fback(c,0,0,2.15,8.,0,cook=False,capp=True,still=st,arms=lambda sg:((sg*98,-34),sg*.3,'rest') if sg>0 else ((-132,-6) if dn else (-138,-96) if up else (-112,-40),-.4,'fist' if v<26 else 'rest'));c.restore()
    if dn: hits(c,1220-132*2.15,1036,34,92,(-2.7,-2.1,-1.5,-.9),11)
    ln=step(v,[(0,0.),(24,.22),(30,.05)]);moteback(c,1590,1046,3.6,8.,tuft=step(v,[(0,(.1,.4,1.1)),(8,(-.1,.1,1.25)),(24,(-.6,.4,1.1)),(30,(.2,.6,1.05))]),lean=-ln,sy=.94 if dn else 1.,hN=(-30,-20),hF=(32,-20))
    vignette(c,WARM,.6);return fr.arr()
def e2(v):
    """v 0..40. Perhaps he hasn't seen who it is. The smile from the photograph. A small wave. And his fur lies down on one side, all by itself"""
    cam3=Cam((720,96,-2150),(1720,360,-700),1180,-6);fr,c=low3(cam3,things=(('lamp',1180,-260,1.1),('pot',2420,-340,1.)));w=9.
    f=step(v,[(0,0),(20,1),(23,2),(30,3)]);wv=6<=v<18;q=(v//3)%2
    b=dict(turn=-.25,mouth='smile',m=1.3,look=(-.35,-.35),eye=(1.05,1.05),pup=.9,sy=1.02,earN=(-.42,.3,1.05),earF=(.34,.3,1.05),hN=(-104,-34,'rest',.2),hF=(104,-34,'rest',-.2))
    if 3<=v<20: b.update(mouth='laugh',m=.62,eye=(.05,.05) if v<9 else (1.05,1.05),sy=1.05,look=(-.35,-.35))
    if wv: b.update(hN=((-146,-168,'open',-.5),(-128,-176,'open',.05))[q],eN=-.5)
    if f==1: b.update(mouth='smile',look=(-.95,.35),earN=(-.62,.2,1.05),earF=(.10,.2,1.05))
    if f==2: b.update(mouth='smile',look=(-.95,.35),turn=-.45,earN=(-.95,-.3,1.10),earF=(-.25,-.3,1.10),lean=-.04)
    if f==3: b.update(mouth='smile',m=1.1,look=(-.35,-.35) if v<36 else (.0,.0),eye=(1.2,1.2),pup=.62,earN=(-1.10,-.5,1.14),earF=(-.45,-.5,1.14),lean=-.06)
    X,Y,S=930.,1130.,3.3;c.drawPath(topath(ellp(X+20,Y-20,430,40,24)),fillp('#3A1D14',.45))
    if f>=1:                                                     # what doesn't want to stay any more: it lies flat, and it lies to the left
        n=(0,4,7,9)[f];P=Pen(c,w)
        for i in range(n):
            a=-.85+.21*(i if i%2 else -i)*.55;bx,by=X-(92+6*hs(i,3))*S*cos(a),Y+(-112+94*sin(a))*S;L=(70,130,176)[min(2,f-1)]*(.7+.5*hs(i,5))+(8 if (v//2+i)%2 else 0);P.shape([(bx+70,by-26,0),(bx-L*.4,by-20+6*sin(i)),(bx-L,by-4+10*sin(i*2.),0),(bx-L*.4,by+16),(bx+70,by+30,0)],FU)
    fl(c,X,Y,S,1,w,sh=False,**b)
    pull_(c,(-900,500),v,10 if f else 4,5,.9,(-60,1980,60,1040));vignette(c,WARM,.6);return fr.arr()
def topfloor():
    fr=Frame('#9A6440');c=fr.c
    for i in range(16): x=-60+i*130;c.drawRect(skia.Rect(x,-10,x+130,1090),fillp(('#9A6440','#935E3B','#A06A44')[i%3]));c.drawRect(skia.Rect(x-2,-10,x+2,1090),fillp('#6B4028'));[c.drawRect(skia.Rect(x,(y*390+i*173)%1290-60,x+130,(y*390+i*173)%1290-56),fillp('#6B4028')) for y in range(3)]
    c.drawPath(topath(np.array([(520,-20),(1180,-20),(1480,1100),(820,1100)])),fillp('#DDA45C',.55));return fr,c
def e3(v):
    """v 0..26. From the ceiling. The dust between them begins to walk. It draws lines, and all the lines go to the same place"""
    fr,c=topfloor();k=.98;hx,hy=290.+hum(v,2.),560.;M=(hx+440*k,hy)
    Pen(c,5.).stroke(np.array([(-60,hy+20),(hx-60,hy+6)]),18.,False);Pen(c,5.).stroke(np.array([(-60,hy+20),(hx-60,hy+6)]),9.,False,col='#4B4757')
    # thirteen lines, each with its grains. First they lie about; then they have a direction; then they go
    al=step(v,[(0,0.),(4,.25),(6,.6),(8,.86),(10,1.)]);go=max(0,(v//2*2)-8)*.013*(1+.05*max(0,v-8))
    for i in range(13):
        a=-1.16+2.32*i/12.;R=1640.;x0,y0=M[0]+R*cos(a),M[1]+R*.92*sin(a);cv=lambda u:(M[0]+(x0-M[0])*u,M[1]+(y0-M[1])*u+90*sin(a*2.)*sin(u*pi))
        al>.5 and Pen(c,3.).stroke(np.array([cv(u) for u in np.linspace(.10,1.,24)]),3.4+3*(al>.9),False,(.0,.5),col='#7A4A2C')
        for j in range(24):
            u=((j+.5*hs(i*31+j,5))/24.-go)%1.;x,y=cv(.06+.94*u);sc=(1-al)*(1.+.6*u);x+=(hs(i*7+j,8)-.5)*330*sc;y+=(hs(i*7+j,9)-.5)*260*sc
            if -20<x<1940 and -20<y<1100: q=(6+8*hs(i*7+j,2))*(.6+.6*u);(lintbit(c,x,y,q*1.5,i+j+v*.2,3.,j) if j%6==0 else (c.save(),c.translate(x,y),c.rotate(math.degrees(math.atan2(y0-M[1],x0-M[0]))*al),c.drawPath(topath(ellp(0,0,q*(1+.9*al),q*.62,8)),fillp(('#6E4A80','#54301F','#4E3A5C')[j%3])),c.restore()))
    P=Pen(c,6.);R_=lambda L:[(hx+a*k,hy+b*k,*r) for a,b,*r in L];P.shape(R_([(150,-200),(260,-214),(410,-120),(440,0),(410,120),(260,214),(150,200)]),'#2B2533');P.shape(R_([(150,-160),(260,-176),(386,-96),(408,0),(386,96),(260,176),(150,160)]),'#1E0A12');CD.hoodtop(c,hx,hy,k,7.)
    for sg in(-1,1): r=84 if sg<0 else 74;P.shape(ell(hx+60*k,hy+sg*88*k,r*k*1.05,r*k*1.03,n=20),'#7B7486');P.shape(ell(hx+60*k,hy+sg*88*k,(r-13)*k,(r-15)*k,n=20),'#F2C73E');c.drawPath(topath(ellp(hx+60*k-18,hy+sg*88*k-16,13,10,10)),fillp('#FFE896'))
    e=step(v,[(0,.5),(8,.2),(12,-.5),(14,-.9),(18,-1.3),(20,-1.62),(22,-1.45),(24,-1.52)]);rt=step(v,[(0,pi*.5),(10,pi*.5),(12,pi*.62),(18,pi*.40)]);c.drawPath(topath(ellp(1540,640,150,120,20)),fillp('#3A1D14',.35));fluff_top(c,1500,590,7.,rot=rt,s=1.35,earsd=e)
    c.drawPath(topath(ellp(1530,846,70,54,20)),fillp('#3A1D14',.35));c.save();c.translate(1506,820);fz=__import__('above').fuzz;Q=Pen(c,6.);fz(Q,0,0,60,54,11,5,(1,4,7),FU,.3);Q.shape([(-20,-10),(-62-20*(v>14),-24,0),(-24,14)],FU);Q.shape(ell(-44,18,17,32,n=14),'#D0A24A');[Q.fill(ell(-48,18+q_,4,5,n=8),INK) for q_ in(-10,10)];c.restore()
    vignette(c,WARM,.6);return fr.arr()
def foot_(c,x,y,s,w,grip=0.,flip=1):
    """a foot, as near as only a crumb ever sees it. grip 0..1: the toes would like to stay"""
    c.save();c.translate(x,y);c.scale(s*flip,s);P=Pen(c,w/s,None,2);P.tube([(40,-250),(34,-150),(20,-60)],(70,64,60),FU,ends=(False,False))
    P.shape([(-150,0,0),(-160,-40-14*grip),(-128,-78-22*grip),(-70,-84),(0,-104),(60,-92),(86,-44),(84,0,0)],LI);[P.line([(x_,-6),(x_-8-6*grip,-44-20*grip),(x_+6,-66-24*grip)],w/s*.8,(.1,.3)) for x_ in(-118,-82)]
    if grip>.4: [P.line([(-150+i*36,4),(-164+i*36,16)],w/s*.8,(.1,.6)) for i in range(3)]
    c.restore()
def e4(v):
    """v 0..30. Four feet. They stand. They stand quite still. It's the floor that is walking"""
    fr=Frame('#9A6440');c=fr.c;sh=step(v,[(0,0.),(6,10.),(8,34.),(10,66.)]) if v<12 else 66.+34.*((v-10)//2)+3.*((v-10)//2)**2*.6
    c.drawRect(skia.Rect(-10,-10,1930,330),fillp('#5F7180'));[c.drawRect(skia.Rect(((i*300+sh*.35)%2700)-400,-10,((i*300+sh*.35)%2700)-250,330),fillp('#6A7D8C')) for i in range(9)];c.drawRect(skia.Rect(-10,210,1930,330),fillp('#4F6070'));c.drawRect(skia.Rect(-10,324,1930,336),fillp(INK));c.drawRect(skia.Rect(-10,204,1930,214),fillp(INK))
    # boards that run past: their seams, their nails
    for r,(y0,y1,k,cl) in enumerate(((336,430,.45,'#A06A44'),(430,570,.62,'#935E3B'),(570,780,.86,'#A06A44'),(780,1090,1.25,'#9A6440'))):
        c.drawRect(skia.Rect(-10,y0,1930,y1),fillp(cl));c.drawRect(skia.Rect(-10,y1-4,1930,y1+3),fillp('#6B4028'))
        for i in range(4): x=((i*760+r*310+sh*k*1.6)%3000)-500;c.drawPath(topath(np.array([(x,y0),(x+7*k,y0),(x-(y1-y0)*.22+9*k,y1),(x-(y1-y0)*.22,y1)])),fillp('#5C3622'));[c.drawPath(topath(ellp(x+g*46*k,y0+(y1-y0)*.45,8*k,5*k,10)),fillp('#5C3622')) for g in(-1,1)]
    c.drawPath(topath(np.array([(700+sh*.2,336),(1300+sh*.2,336),(900+sh*.4,1090),(-100+sh*.4,1090)])),fillp('#DDA45C',.45))
    g=step(v,[(0,0.),(8,.5),(12,1.)]);q=hum(v,3.)*(v>=10)
    c.drawPath(topath(ellp(800,906,560,34,24)),fillp('#3A1D14',.45));foot_(c,1090+q,896,2.05,10.,g);foot_(c,650+q,920,2.25,11.,g)
    P=Pen(c,11.,None,1);B=[(-140,-200,0),(-60,60),(40,220),(110,250)];X=P.shape([(120+q,-120,0),(130+q,80),(196+q,250),(270+q,262),(330+q,330),(430+q,330),(500+q,392),(640+q,380),(760+q,420),(900+q,392),(1030+q,404),(1120+q,340),(1230+q,330),(1290+q,240),(1400+q,196),(1420+q,40),(1470+q,-120,0)],FU);P.fill([(120,-140,0),(300,120),(620,270),(900,290),(1200,200),(1500,-140,0),(1500,600,0),(100,600,0)],FUD,.55,X);P.fill([(470+q,-120,0),(480+q,150),(640+q,290),(800+q,310),(960+q,250),(1010+q,-120,0)],LI,1.,X);P.stroke(X,None,True)
    c.drawPath(topath(ellp(1570,936,190,18,24)),fillp('#3A1D14',.45));mo(c,1570+q,932,5.0,-1,10.,sh=False,eye=(1.,1.) if not 10<=v<12 else (.05,.05),look=(.2,.95) if v<20 else (-.9,-.6),tuft=(.1,.5,1.1) if v<8 else (.7,.4,1.1),hN=(-30,-20),hF=(32,-20),lean=.10*g)
    if v>=8:                                                     # what it costs: small waves of dust in front of the heels
        for i,(x,s) in enumerate(((960,1.),(520,1.1),(1500,.55),(1430,.5))): u=((v+i*3)%8)/8.;puffy(c,x-150*s-60*u*s-0,900-10*s,46*s*(1-.4*u),u,i,w=6.)
    # a crumb comes along, passes, is gone. It has understood
    if v>=14: x=2050-150*((v-14)//2)*1.6;P=Pen(c,8.);y=1000-26*((v//2)%2);P.shape([(x-34,y-16,0),(x+10,y-34,0),(x+36,y-4,0),(x+8,y+26,0),(x-28,y+18,0)],'#C08B4F');P.fill(ell(x,y-4,8,7,n=8),'#5A3A2C')
    pull_(c,(-1400,700),v,8 if v>=8 else 0,11,.8,(-60,1980,420,1060),8.);vignette(c,WARM,.6);return fr.arr()
def e5(v):
    """v 0..34. It isn't angry. That would be something. Tak. Tak. Tak. It's only open"""
    cam3=Cam((1200,20,-1500),(-1100,560,-1330),900,0);fr,c=low3(cam3);T=(4,11,18);op=step(v,[(0,-.10),(4,.24),(6,.16),(11,.62),(13,.52),(18,1.18),(20,1.04),(22,1.08)]);k=max([0]+[(16,-10,5)[(v-a)//2] for a in T if 0<=v-a<6])
    c.save();c.translate(0,k);faceM(c,960,560,2.05,v,op=op,wob=4.)
    # the way it goes in there: rings, darker and darker
    h=(70+250*op)*.98*2.05;y=560+(-250)*2.05*0+h*.45-90
    c.restore();[hits(c,960+sg*640,600+k,20,90,((-.6,0.,.6) if sg>0 else (pi-.6,pi,pi+.6)),13) for sg in(-1,1) if any(a<=v<a+4 for a in T)]
    if v>=11: pull_(c,(960,640),v,(8,14,26)[(v>=18)+(v>=24)],21,1.,(-160,2080,-140,1240),9.)
    if v>=18: c.drawRect(skia.Rect(-10,-10,1930,1100),fillp('#1A1017',.12))
    vignette(c,WARM,.75);return fr.arr()
E6P=[dict(b=dict(lean=.30,rot=.12,mouth='grit',look=(.9,0.),hN=(-130,-150,'open',-.4),hF=(150,-110,'open',.3),fN=(-90,-10,-.5),fF=(96,-34,.4),earN=(-1.6,-.4,1.12),earF=(-1.2,-.4,1.12)),up=26),
     dict(b=dict(lean=.10,rot=-.10,turn=0.,mouth='scream',m=1.,look=(0.,0.),hN=(-160,-190,'open',-.4),hF=(160,-190,'open',.4),fN=(-110,-46,-.6),fF=(110,-46,.6),earN=(-1.5,-.4,1.12),earF=(-.6,-.4,1.12)),up=60),
     dict(b=dict(rot=1.25,mouth='grit',look=(.9,-.2),hN=(60,-300,'flat',-1.2),hF=(130,-120,'flat',.6),fN=(-80,20,-.8),fF=(40,-30,.5),earN=(-.9,-.4,1.12),earF=(-.5,-.4,1.12)),up=70),
     dict(b=dict(rot=1.25,mouth='scream',m=.8,look=(.9,-.2),hN=(-90,-60,'flat',.8),hF=(90,-300,'flat',-1.),fN=(-30,-34,.4),fF=(80,16,-.6),earN=(-.8,-.5,1.12),earF=(-.4,-.5,1.12)),up=78),
     dict(b=dict(lean=-.35,rot=-.25,turn=1.4,mouth='grit',look=(-.9,.2),eye=(1.3,1.3),pup=.5,hN=(-150,-60,'open',.6),hF=(150,-40,'open',-.6),fN=(-20,-60,-.7),fF=(100,-6,.2),earN=(-1.7,-.2,1.12),earF=(-1.4,-.2,1.12)),up=20),
     dict(b=dict(lean=.42,rot=.22,mouth='grit',look=(.9,0.),eye=(1.2,1.2),hN=(-60,-40,'fist',.2),hF=(170,-160,'open',.5),fN=(-120,-40,-.8),fF=(70,-4,.2),earN=(-1.8,-.5,1.14),earF=(-1.5,-.5,1.14)),up=40)]
def e6(v):
    """v 0..30. Away! They run as hard as they can. Each drawing another way of running, and all of them stay where they are. The small one simply walks. It is exactly as fast"""
    cam3=Cam((560,210,-2350),(1750,300,-900),1120,7);fr,c=low3(cam3,things=(('lamp',900,-260,1.1),('pot',2620,-340,1.)));i=min(9,v//3);d=E6P[(0,1,2,3,4,5,1,2,5,4)[i]];b=dict(d['b']);b.setdefault('eye',(1.15,1.15));b.setdefault('turn',.8)
    dr=step(v,[(0,0.),(12,-20.),(18,-60.),(24,-130.)]);X,Y,S=1160.+dr,960.,1.9;c.drawPath(topath(ellp(X,Y+6,220,20,24)),fillp('#3A1D14',.4))
    [puffy(c,X-40-70*j-14*(v%6),Y-14,58-10*j,((v+j*2)%6)/6.,j) for j in range(3)]
    c.save();c.translate(X+(-14,10,0)[i%3],Y-d['up']*S*.5);fl(c,0,0,S,1,7.,sh=False,**b);c.restore()
    k=(v//4)%2;mx=1570.+dr*.5;c.drawPath(topath(ellp(mx,Y+34,90,11,20)),fillp('#3A1D14',.4));mo(c,mx,Y+28,2.4,1,7.,sh=False,eye=(1.,1.) if not 16<=v<18 else (.05,.05),look=(.8,-.1),tuft=(-1.1,.3,1.1),fN=((-26,0) if k else (2,-8)),fF=((26,0) if not k else (0,0)),up=3*k,hN=(-30+8*k,-20),hF=(32-8*k,-20))
    pull_(c,(-1200,760),v,18,31,1.,(-60,1980,40,1060),8.);vignette(c,WARM,.6);return fr.arr()
def flag_(c,X0,Y,s,w,v,L=1.,**k):
    """he hangs in the wind like washing: feet at X0, head to the right. L = how long"""
    c.save();c.translate(X0,Y);c.rotate(90);fl(c,0,0,s,1,w,sh=False,**{**dict(turn=0.,stance=0.,sy=L,sx=1.06/L**.42,fN=(-34,10,.2),fF=(34,16,-.2),earN=(-2.55,.5,1.05),earF=(2.35,.5,1.05)),**k});c.restore()
def e7(v):
    """v 0..72. Something that is screwed to the house. The hand holds. The rest of him leaves. And then his cap leaves too, and for that one needs a hand"""
    cam3=Cam((800,330,-2050),(1420,420,-700),1180,-4);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));PX=1660.;j=hum(v,3.)
    # the pole of the lamp, nearer than in all the years
    pb=step(v,[(0,0.),(4,-16.),(6,-30.),(12,-42.),(46,26.),(48,-16.),(50,8.),(52,0.)]);P=Pen(c,9.);P.shape([(PX-40,-40,0),(PX-26,-40,0),(PX-26+pb,520),(PX-22,1100,0),(PX+22,1100,0),(PX+26+pb,520),(PX+26,-40,0),(PX+40,-40,0)],'#C08A3E');P.line([(PX+8,-40),(PX+8+pb,520),(PX+8,1100)],7.,(0,0),'#E9C27A')
    HX_,HY_=PX+pb,372.
    letgo=v>=46;L=step(v,[(0,.0),(4,1.02),(6,1.34),(8,1.24),(14,1.62),(16,1.50),(24,1.80),(26,1.70)]);s=2.05
    x1=step(v,[(0,0.),(4,1240.),(6,1200.),(14,1180.),(24,1150.)])          # where his shoulders are
    HEAD=196*s*L
    if v<4:                                                      # only a hand comes along. It finds something
        for i,(x,y) in enumerate(((1120,430),(1420,470))[:1+v//2]): i==v//2 and (P.tube([(-180,y+120),(x*.5,y+50),(x+14,y)],(60,66,72),FU,ends=(False,False)),hand(P,x,y,0.,'open',1,4.6,FU))
    elif not letgo:
        X0=x1-150*s*L;Y=600.+(3 if (v//2)%2 else -3)
        lk=(0.,-1.) if v<30 else (.95,.2) if v<36 else (.9,-.6);m='grit' if v<34 else 'o' if v<38 else 'scream'
        capoff=v>=30
        # the arm: long, longer. And four fingers, white from holding on
        P=Pen(c,8.);S0=(X0+118*s*L,Y-104*s);P.tube([S0,((S0[0]+HX_)/2,(S0[1]+HY_)/2-10+j),(HX_-40,HY_)],(58,44,56),FU,ends=(True,False));[P.shape([(HX_-60,HY_-50+i*34),(HX_+26,HY_-56+i*34),(HX_+40,HY_-38+i*34),(HX_+26,HY_-20+i*34),(HX_-60,HY_-18+i*34)],FU) for i in range(4 if v<42 else 2)]
        flag_(c,X0,Y,s,8.,v,L,mouth=m,m=.8,look=(lk[1]*-1. if 0 else lk[0],lk[1]),eye=(1.2,1.2) if v>=30 else (.8,.8) if v<22 else (.05,.05),pup=.6,hN=(-60,-250,'none',0.),hide='Nc' if capoff else 'N',hF=(118,-30,'open',-.3) if v<40 else (110,-300,'open',.4),eF=.3)
        if v in(4,5,6): hits(c,HX_,HY_,70,140,(-1.2,-.5,.2,.9),12)
        # the small one passes. No, it doesn't: a foot
        if v>=10:
            mx,my,r=step(v,[(10,(1300.,250.,-.2)),(12,(900.,330.,-.5)),(14,(X0-20.,Y+110.,-1.2)),(16,(X0-210.,Y+90.,-1.45)),(18,(X0-240.,Y+70.,-1.57))]);c.save();c.translate(mx,my+j);c.rotate(math.degrees(r+(.0 if v>=14 else 0)));mo(c,0,60,2.5,1,7.,sh=False,eye=(1.1,1.1) if v>=14 else (1.2,1.2),look=(0.,-.9) if v>=14 else (.6,0.),tuft=(.0,.0,1.5) if v>=14 else (.9,.4,1.1),hN=(-48,-50),hF=(50,-50),fN=(-18,8),fF=(20,8));c.restore()
        # and the cap. It takes its time
        if capoff:
            cx,cy,ca=step(v,[(30,(x1+240.,Y-40.,80)),(32,(x1+220.,Y-150.,60)),(36,(x1+90.,Y-250.,20)),(40,(x1-60.,Y-262.,-10)),(44,(x1-170.,Y-250.,-30))]);c.save();c.translate(cx,cy);c.rotate(ca);c.scale(3.1,3.1);__import__('morning').botcap(c,0,0,0,1.,2.6);c.restore()
    elif v<64:                                                   # got it! It's quiet all at once. He looks at what he has in his hands. He looks at what he hasn't
        bx=step(v,[(46,900.),(48,860.),(50,850.)]);lk=(0.,.95) if v<54 else (.95,.1) if v<59 else (0.,.0);q=0
        by=step(v,[(46,690.),(48,672.),(50,680.)]);c.drawPath(topath(ellp(bx,1010,170,16,24)),fillp('#3A1D14',.34));fl(c,bx,by,2.05,1,8.,sh=False,turn=.0 if v<54 or v>=59 else .5,stance=0.,mouth='smile' if v<54 else 'flat' if v<59 else 'smile',m=.9 if v<54 else .6,look=lk,eye=(1.,1.) if v<54 else (1.25,1.25),pup=1. if v<54 else .55,hide='c',sy=1. if v<54 else 1.05,earN=(-.4,.4,1.) if v<54 else (-.1,.0,1.14),earF=(.4,.4,1.) if v<54 else (.12,.0,1.14),hN=(-40,-92,'fist',.3),hF=(44,-92,'fist',-.3),eN=.6,eF=-.6,fN=(-36,4,.2),fF=(36,4,-.2),over='NF')
        c.save();c.translate(bx+2,by-86*2.05);c.scale(3.1,3.1);__import__('morning').botcap(c,0,0,.05,1.,2.6);c.restore()
        P=Pen(c,8.);[P.shape(ell(bx+g*78,by-84*2.05,34,30,n=12),FU) for g in(-1,1)]
        mo(c,bx-300,by+70,2.5,1,7.,sh=False,eye=(1.05,1.05),look=(.8,-.4),tuft=(-.4,.4,1.1),hN=(-30,-22),hF=(32,-22),fN=(-14,6),fF=(16,6))
    elif v<68: x=(560.,-300.)[(v-64)//2];[dash(c,x+500+90*i,560+70*i,x-200+90*i,560+70*i,64-9*i,(FU,FU,LI,'#3F86B5')[i],.95) for i in range(4)]
    if not 46<=v<64:
        pull_(c,(-1500,600),v,16,41,1.,(-60,1980,40,1060),8.)
        for i,(T,y,k_) in enumerate(((18,240,'coin'),(24,860,'die'),(34,300,'coin'))):          # who else is travelling today
            u=v-T
            if 0<=u<14: x=2000-230*(u//2*2)*.72;c.save();c.translate(x,y+20*sin(u));c.rotate(-u*34);P=Pen(c,7.);(P.shape(ell(0,0,44,30,n=18),'#D0A24A'),P.stroke(cr(ell(0,0,31,20,n=16),True),4.,True,col='#8E6528')) if k_=='coin' else (P.shape([(-34,-34,0),(34,-34,0),(34,34,0),(-34,34,0)],'#E9DFC8'),[P.fill(ell(a*17,b*17,5,5,n=8),INK) for a,b in((-1,-1),(1,1),(0,0))]);c.restore()
    vignette(c,WARM,.6);return fr.arr()
SHOTS=[('e0',52),('e1',36),('e2',40),('e3',26),('e4',30),('e5',34),('e6',30),('e7',72)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
