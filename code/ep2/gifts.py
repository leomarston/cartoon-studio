"""Episode 2, "The Cord". Beats 25 to 27: which one is he, presents, three knocks. python3 gifts.py p1:0-46 ... -> /tmp/acts_p1.jpg"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from shoes import *
from looks import mf_
from blink import face
SAG=('sag',1.)
def p1(v):
    """v 0..46. A perfect room. He rolls one step nearer. They go one step back. He sees that"""
    cam=Cam((-260,190,-2500),(330,330,-900),1060,2);fr=Frame(WARM.deep);c=fr.c;room3(c,cam,WARM,x0=-3000.,left=None,z0=-9000.,rug=False)
    Z,hop,op,lid,lk,y=step(v,[(0,(-820.,0.,.05,.10,(-.25,.45),-250)),(8,(-820.,0.,.05,.02,(-.25,.45),-262)),(12,(-900.,46.,.05,.05,(-.25,.5),-256)),(14,(-980.,0.,.05,.05,(-.25,.5),-236)),(16,(-980.,0.,.05,.05,(-.25,.5),-250)),(24,(-980.,0.,.02,.30,(-.25,.55),-246)),(28,(-980.,0.,.02,.48,(-.05,.95),-226)),(34,(-900.,0.,.02,.50,(.0,1.),-214)),(36,(-840.,0.,.02,.52,(.0,1.),-206))])
    blot(c,cam,560,Z-40,380,150,a=.5)
    with stand(c,cam,560,Z,Y=hop,k=.25,s=1.25): face(c,0,y+250,1.,-.2,((1-lid,lk,1.),(1-lid,lk,1.)))
    if 14<=v<22: [(lambda q:puffy(c,q[0],q[1],34+3*i,(v-14)/8.,i))(cam.p(560+g*(300+16*(v-14)),30,Z-60)) for i,g in enumerate((-1,1))]
    bk=step(v,[(0,0.),(16,-60.),(18,-130.),(20,-120.)]);st=step(v,[(0,-.25),(12,-.4),(16,1.3),(24,.9)]);hold=v>=16
    for who,x in(('f',-150.),('m',-420.)):
        z=-1690.+bk;blot(c,cam,x,z-10,(110,48)[who=='m'],(40,18)[who=='m'],a=.5)
        with stand(c,cam,x,z,k=.45):
            if who=='f': CH.fback(c,0,0,1.18,4.6,0,cook=False,capp=True,still=st,arms=lambda sg:((sg*92,-30),sg*.3,'rest') if sg>0 or not hold else ((-196,-70),.5,'fist'))
            else: moteback(c,0,0,1.45,4.4,**step(v,[(0,dict(tuft=(.1,.4,1.1),hN=(-30,-22),hF=(32,-22),lean=.06)),(16,dict(tuft=(.75,.2,1.2),hN=(-34,-26),hF=(36,-26),lean=.10)),(26,dict(tuft=(.55,.2,1.15),hN=(-30,-22),hF=(32,-22),lean=-.10))]))
    fr.end();vignette(c,WARM,.6);return fr.arr()
def p2(v):
    """v 0..36. He looks at them. He looks at the floor. He looks at anything else"""
    fr=Frame('#4E6270');c=fr.c;lampbg(c);o,px,py=step(v,[(0,(1.,-.18,.30)),(8,(.80,-.18,.34)),(12,(.56,-.10,.62)),(18,(.52,.0,.66)),(24,(.05,.0,.66)),(26,(.50,.62,.40)),(32,(.46,.62,.44))]);lamps(c,[(610,470,300,o,0.,[(px,py,1.,.95)]),(1330,500,232,o,0.,[(px,py,1.,.95)])]);vignette(c,WARM,.55);return fr.arr()
def p3(v):
    """v 0..62. Something is stuck in there. It has teeth as well. They go past his, one after the other"""
    cam=(1130,740,1.95);w=lwz(cam);fr,c=room(cam);T=10
    b=step(v,[(0,dict(hx=236,hy=-168,hr=.02,jaw=.03,look=(-.6,.5),lid=(.46,.46),lida=(-.35,-.35))),(6,dict(hx=236,hy=-150,hr=.10,jaw=.20,look=(-.6,.6),lid=(.46,.46),lida=(-.35,-.35)))])
    n=max(0,min(12,(v-T)//3));q=(v-T)%3 if T<=v<T+36 else 1;jit=(5,-4,0)[q] if T<=v<T+36 else 0;b=dict(b,hy=b['hy']+jit,hr=b['hr']+.004*jit);x=step(v,[(0,1150.),(T,1150.)])+22*n+(0,9,16)[q]*(T<=v<T+36);y=G_-116;a=.04
    if v>=46: x,y,a=step(v,[(46,(1450.,G_-60,.35)),(48,(1500.,G_+18,-.06)),(50,(1500.,G_+8,.05)),(52,(1500.,G_+18,.0))]);
    v>=48 and shadow(c,1500,G_+34,140,10,'#1A1017',.42)
    x>1190 and thing(c,'comb',x,y+jit*.6,a,1.25,w);croc(c,520,s=1.40,t=v,tail=tail4(),bag=1.05,pole=.05,**step(v,[(0,b),(46,dict(b,jaw=.05,hy=-160,hr=.02)),(50,dict(b,jaw=.02,hy=-176,hr=-.02,look=(-.9,-.1)))]))
    if T<=v<T+36 and q==0: hits(c,1330,G_-150,20,54,(-1.5,-.9,-.3),7)
    if 48<=v<54: hits(c,1500,G_+10,150,196,(3.0,3.4,.1,-.3),8)
    return rend(fr,cam,.6)
ROW=(('comb',470.,.0,1.05),('key',800.,.0,1.0),('stamp',1060.,.0,.92),('domino',1240.,.0,.62),('tooth',1392.,.0,1.05),('marble',1516.,.0,1.))
def floortop(c):
    for i in range(13): x=-60+i*170;c.drawRect(skia.Rect(x,-10,x+170,1090),fillp(('#9A6440','#935E3B','#A06A44')[i%3]));c.drawRect(skia.Rect(x-3,-10,x+3,1090),fillp('#6B4028'));[c.drawRect(skia.Rect(x,(y*430+i*173)%1290-60,x+170,(y*430+i*173)%1290-55),fillp('#6B4028')) for y in range(3)]
    c.drawPath(topath(np.array([(420,-20),(1180,-20),(1560,1100),(800,1100)])),fillp('#DDA45C',.55))
def p4(v):
    """v 0..112. From above: one after the other, in a row, by size, quicker and quicker. The key lies crooked. He goes back for that. He doesn't look at them once"""
    fr=Frame('#9A6440');c=fr.c;c.save();c.translate(960,540);c.scale(1.5,1.5);c.translate(-1130,-548);floortop(c);TT=(8,24,38,50,60,69);YL=560.
    done=sum(v>=t for t in TT);kx=step(v,[(0,-.50),(92,-.20),(94,.07),(96,0.)])
    for i,(k,x,a,s) in enumerate(ROW[:done]):
        r=a+(kx if k=='key' else 0);y=YL;s=s*1.28;d=v-TT[i];pop=1.+(.10 if d<2 else -.05 if d<4 else 0.);c.save();c.translate(x+22,y+26);c.rotate(math.degrees(r));c.restore();c.drawPath(topath(ellp(x+16,y+30,(170,120,70,44,40,40)[i],22,20)),fillp('#3A1D14',.35));thing(c,k,x,y,r,s*pop,5.5)
        d<8 and [puffy(c,x+g*((180,130,80,56,50,50)[i]+7*d),y+20,14,d/8.,j) for j,g in enumerate((-1,1))]
    # his hood from the ceiling, nose down the picture. it comes, puts something down, goes on
    KEY=[(0,(330.,-160.,0.)),(4,(470.,40.,0.)),(8,(470.,120.,0.)),(10,(470.,60.,0.)),(16,(640.,-20.,.18)),(20,(800.,50.,.0)),(24,(800.,126.,0.)),(26,(800.,60.,0.)),(32,(940.,0.,.18)),(36,(1060.,60.,0.)),(38,(1060.,130.,0.)),(40,(1060.,70.,0.)),(46,(1180.,40.,.14)),(50,(1240.,130.,0.)),(52,(1240.,70.,0.)),(58,(1330.,60.,.14)),(60,(1392.,130.,0.)),(62,(1392.,70.,0.)),(67,(1470.,60.,.14)),(69,(1516.,130.,0.)),(71,(1516.,60.,0.)),
        (78,(1500.,-10.,-.1)),(84,(1180.,-40.,-.35)),(86,(900.,-10.,-.25)),(90,(830.,60.,-.1)),(92,(812.,132.,.04)),(94,(796.,136.,-.03)),(96,(800.,130.,0.)),(100,(800.,40.,0.)),(104,(700.,-150.,.3)),(106,(560.,-420.,.5))]
    x,y,r=step(v,KEY);c.save();c.translate(x,y);c.rotate(90+math.degrees(r)*-1);c.scale(.92,.92);CD.hoodtop(c,0,0,1.,7.);c.restore()
    if 92<=v<98: hits(c,800,YL-60,60,110,(-2.3,-1.57,-.8),8)
    # and at the edge, two who watch
    from angles import fluff_top;pk=step(v,[(0,60.),(28,20.),(30,0.),(92,-14.),(94,-10.)]);fluff_top(c,1640,884+pk,7.,rot=2.5,s=1.15,sw=(0.,.12)[(v//20)%2]);from above import fuzz;Q=Pen(c,6.);mx,my=1400.,890.+pk*.7;fuzz(Q,mx,my,48,44,10,3,(2,5,8),FU,.2);a=-1.35+(0,.2)[(v//26)%2];Q.shape([(mx-10,my-8),(mx+30*cos(a)-8,my+30*sin(a)-6),(mx+76*cos(a),my+76*sin(a),0),(mx+34*cos(a)+10,my+34*sin(a)+8),(mx+8,my+8)],FU)
    c.restore();vignette(c,WARM,.5);return fr.arr()
def p5(v):
    """v 0..52. A hand that holds on. One finger, one more. It lets go"""
    cam=(1660,800,2.10);w=lwz(cam);fr,c=room(cam);X=1830.;M=step(v,[(0,1610.),(30,1580.),(32,1540.),(38,1506.),(40,1470.)]);up_=step(v,[(0,0.),(30,12.),(32,0.),(38,12.),(40,0.)])
    hd=step(v,[(0,(-108,-112,'fist',.1)),(14,(-104,-116,'flat',.1)),(18,(-106,-122,'open',.1)),(24,(-104,-134,'open',.0)),(28,(-104,-70,'open',.1)),(44,(-96,-40,'rest',.2))])
    P=0;fl(c,X,G_+10,1.50,-1,w,turn=1.,mouth='flat',browa=(-.28,.28),brow=(.05,.05),eye=(.05,.05) if v in(20,21) else (1.1,1.1),look=step(v,[(0,(.85,.05)),(10,(.6,.7)),(26,(.7,.45)),(38,(.9,.35))]),earN=(-.6,.7,1.),earF=(.45,.7,1.),hF=(-hd[0],hd[1],hd[2],-hd[3]),eF=-.6,over='F',hN=(-96,-36,'rest',.2))
    mo(c,M,G_+14,1.75,-1,w,up=up_,look=(.7,-.2) if v<18 else (.8,-.1),eye=(1.1,1.1),tuft=(-.75,.1,1.15) if v<18 else step(v,[(18,(.5,.4,1.2)),(20,(-.1,.4,1.1))]),lean=-.08 if v<18 else -.04,hN=(-24,-18),hF=(28,-18));return rend(fr,cam,.6)
def p6(v):
    """v 0..64. The last thing rolls all by itself. It stops at a toe. In it, upside down and very small, somebody who doesn't look over here"""
    fr=Frame('#C4894F');c=fr.c;c.drawRect(skia.Rect(-10,-10,1930,420),fillp('#A9713F'));[c.drawRect(skia.Rect(-10,y,1930,y+7),fillp('#6B4028')) for y in(150,415,760)];c.drawPath(topath(np.array([(-10,420),(1300,420),(1700,1090),(-10,1090)],float)),fillp('#E6B46C',.6))
    x=step(v,[(0,-260.),(2,120.),(4,420.),(6,660.),(8,850.),(10,1000.),(12,1110.),(14,1190.),(16,1240.),(18,1196.),(20,1226.),(22,1212.)]);r=250.;y=640.;th=(x+260)/r
    P=Pen(c,11.,None,1);c.drawPath(topath(ellp(x+70,y+r*.96,r*1.05,44,30)),fillp('#5A2E1A',.5));c.drawPath(topath(ellp(x+190,y+r*1.02,110,26,24)),fillp('#FFE9B8',.75))
    # his foot: what it stops at
    tw=step(v,[(0,0.),(16,16.),(18,-6.),(20,0.)]);P.shape([(1480+tw,900),(1470+tw,770),(1520+tw,680),(1640+tw,640),(1800,650),(2000,690,0),(2000,920,0)],LI);[P.line([(1560+tw+q*70,690-q*16),(1550+tw+q*66,750-q*10),(1556+tw+q*64,800-q*8)],8.,(.2,.4)) for q in(0,1)]
    X=P.pts(ell(x,y,r,r,n=26));p=topath(X);c.drawPath(p,fillp('#6FAEA4'));c.save();c.clipPath(p,doAntiAlias=True)
    # the room upside down; he in it
    c.drawRect(skia.Rect(x-r,y-r,x+r,y-20),fillp('#8DB38E'));c.drawRect(skia.Rect(x-r,y-20,x+r,y+r),fillp('#4F8283'));c.drawPath(topath(np.array([(x-150,y+30),(x-60,y+30),(x-110,y+r),(x-220,y+r)])),fillp('#BFD6A6',.8))
    c.save();c.translate(x,y);c.rotate(math.degrees(th)*(1. if v<22 else 1.));Q=Pen(c,7.);[Q.shape([(20*k-60,-200),(60+40*k,-60),(-30+50*k,80),(30+30*k,210),(80+30*k,200),(30+50*k,70),(120+40*k,-70),(20*k-10,-205)],col,.0,line=False) if 0 else c.drawPath(topath(cr([(20*k-60,-220),(60+40*k,-60),(-30+50*k,80),(30+30*k,230),(76+30*k,220),(24+50*k,70),(112+40*k,-70),(20*k-14,-225)],True)),fillp(col,.85)) for k,col in((-1,'#B8483C'),(1,'#D9A63E'))];c.restore()
    if v>=22:
        k=.58;lk=(-.7,-.2) if v<40 else (.35,.55) if v<50 else (-.7,-.2);c.save();c.translate(x-6,y-54);c.scale(k,-k);R_=Pen(c,13.);R_.shape([(-230,20,0),(-240,-80),(-150,-170),(20,-190),(170,-130),(240,-20),(230,40,0),(0,60)],EN);R_.shape([(-236,30,0),(0,66),(236,42,0),(210,96),(0,120),(-220,90)],'#2B2533')
        for ex,er in((-70,70),(80,54)): R_.shape(ell(ex,-236,er,er,n=16),'#F2C73E');R_.fill([(ex-er,-236+er*.0),(ex+er,-236),(ex+er,-236-er),(ex-er,-236-er)],END) if 0 else None;c.drawPath(topath(ellp(ex+lk[0]*er*.5,-236+lk[1]*er*.5,er*.26,er*.40,14)),fillp(INK))
        c.restore()
    c.restore();c.drawPath(topath(ellp(x-150,y-116,44,34,24)),fillp('#FFFFFF',.85));c.drawPath(topath(ellp(x-108,y-170,16,12,16)),fillp('#FFFFFF',.85));c.drawPath(topath(np.vstack([[(x+r*.95*cos(a),y+r*.95*sin(a)) for a in np.linspace(.2,1.5,16)],[(x+r*.82*cos(a),y+r*.82*sin(a)) for a in np.linspace(1.5,.2,16)]])),fillp('#FFFFFF',.35));P.stroke(X,None,True)
    if 16<=v<20: hits(c,1482,650,30,80,(-2.3,-1.6,-.9),10)
    vignette(c,WARM,.55);return fr.arr()
def p7(v):
    """v 0..104. His hood, as large as a wall. A hand. It stops a finger's width before it. Tock. A very small hand. Tick. Then nothing, for a long time. Then the third one. From inside"""
    if 60<=v<88: return __import__('game').p7c(v)                 # B, from where nobody stands
    fr=Frame('#5F7180');c=fr.c;[c.drawRect(skia.Rect(i*300-60,-10,i*300+90,900),fillp('#6A7D8C')) for i in range(8)];c.drawPath(topath(np.array([(1250,-10),(1700,-10),(1500,900),(1050,900)])),fillp('#E9CB8C',.5));c.drawRect(skia.Rect(-10,900,1930,1090),fillp('#A06A44'));c.drawRect(skia.Rect(-10,896,1930,906),fillp(INK))
    k1=max([0.]+[(1.,-.5,.3,-.1)[(v-a)//2]*m for a,m in((34,1.),(56,.35)) if 0<=v-a<8]);B=step(v,[(0,0.),(88,1.25),(90,.55),(92,.95),(94,.70),(96,.0)]);P=Pen(c,13.,None,2);dx=-10*k1
    H=[(-60,-60,0),(520+dx,-60,0),(700+dx,70),(806+dx,230)]+([(852+dx,360),(866+dx,470),(858+dx,600)] if B<=.02 else [(850+dx,350),(870+dx+60*B,420),(880+dx+190*B,500),(872+dx+60*B,590),(856+dx,650)])+[(806+dx,780),(700+dx,880),(560+dx,930,0),(-60,980,0)]
    X=P.shape(H,EN);P.clip(X,lambda:(P.fill([(-60,1000,0),(-60,800),(400,840),(660,760),(790,600),(840,420),(1200,420,0),(1200,1000,0)],END),P.fill([(420,-60,0),(620,80),(730,250),(778,420),(720,430),(660,270),(540,110),(360,-60,0)],ENL)));P.stroke(X,None,True)
    P.shape([(-60,976,0),(560+dx,926),(730+dx,900),(830+dx,800,0),(900+dx,850),(860+dx,970),(700+dx,1030),(-60,1100,0)],'#2B2533');[P.line(L,10.,(.2,.4)) for L in([(260,300),(330,330),(370,400)],[(200,420),(280,460),(310,530)])];P.shape(ell(120,760,74,74,n=18),'#7B7486');P.line([(70,730),(170,790)],10.,(.1,.1))
    # his hand
    h=step(v,[(0,None),(8,(1640.,470.)),(10,(1330.,500.)),(12,(1000.,520.)),(14,(912.,524.)),(16,(926.,524.)),(30,(1010.,516.)),(32,(1090.,506.)),(34,(868.,524.)),(36,(960.,520.)),(38,(1080.,512.)),(88,(1230.,470.)),(90,(1330.,440.)),(92,(1300.,452.))])
    if h:
        t_=((3,-3)[(v//2)%2] if 16<=v<30 else 0);hx,hy=h[0]+t_,h[1];P.tube([(2060,980),(1760,760),(hx+300,hy+130),(hx+180,hy+40)],(170,150,120,100),FU,ends=(False,False))
        F=[(hx,hy-58),(hx+30,hy-112),(hx+110,hy-140),(hx+210,hy-120),(hx+262,hy-50),(hx+262,hy+50),(hx+200,hy+112),(hx+100,hy+118),(hx+24,hy+76),(hx-10,hy+10)] if v<88 else None
        if F: P.shape(F,FU);[P.line([(hx+4+6*q,hy-40+46*q),(hx+58,hy-44+46*q),(hx+92,hy-36+44*q)],9.,(.2,.4)) for q in(0,1,2)];P.shape([(hx+70,hy+30),(hx+150,hy+10),(hx+190,hy+50),(hx+150,hy+96),(hx+70,hy+94),(hx+40,hy+62)],FU)
        else: hand(P,hx+230,hy+70,pi+.5,'open',-1,5.2,FU)
    m=step(v,[(0,None),(46,(1500.,960.)),(48,(1260.,840.)),(50,(1130.,770.)),(54,(1180.,770.)),(56,(890.,744.)),(58,(1010.,752.)),(60,(1064.,770.)),(88,(1180.,850.)),(90,(1240.,900.))])
    if m: mx,my=m;P.tube([(mx+560,my+420),(mx+260,my+170),(mx+60,my+24)],(66,58,50),FU,ends=(False,False));P.shape([(mx-34,my-10),(mx-14,my-42),(mx+30,my-50),(mx+66,my-24),(mx+70,my+20),(mx+36,my+48),(mx-10,my+44),(mx-36,my+22)],FU);P.line([(mx-20,my-2),(mx+6,my+2),(mx+20,my+14)],7.,(.3,.4))
    if 34<=v<39: hits(c,900,524,90,190,(-1.9,-1.3,1.2,1.8),13)
    if 56<=v<60: hits(c,900,744,44,92,(-1.6,-1.0,1.1),9)
    if 88<=v<94: hits(c,1090,500,100,240,(-1.25,-.65,-.1,.5,1.1),16)
    vignette(c,WARM,.55);return fr.arr()
def p8(v):
    """v 0..40. Did you? No. Did you? And then both of them look over there"""
    cam=(1660,790,2.05);w=lwz(cam);fr,c=room(cam)
    b=step(v,[(0,dict(turn=1.,look=(.9,-.1),eye=(1.25,1.25),pup=.6,mouth='o',m=.6,sy=1.08,sx=.95,earN=(-.1,.0,1.2),earF=(.1,.0,1.2),hF=(130,-150,'open',.1),hN=(-110,-120,'open',.1))),(4,dict(turn=1.,look=(.9,-.1),eye=(1.2,1.2),pup=.65,mouth='flat',earN=(-.15,.0,1.15),earF=(.15,.0,1.15),hF=(120,-130,'open',.1),hN=(-100,-60,'rest',.1))),(10,dict(turn=.5,look=(.45,.85),eye=(1.1,1.1),mouth='flat',earN=(-.5,.3,1.05),earF=(.0,.2,1.1),hF=(120,-60,'rest',.1),hN=(-100,-40,'rest',.1))),(20,dict(turn=.5,look=(.45,.85),eye=(1.1,1.1),mouth='smile',earN=(-.35,.3,1.05),earF=(.2,.2,1.05),hF=(120,-50,'rest',.1),hN=(-100,-40,'rest',.1))),(28,dict(turn=1.,look=(.9,-.25),eye=(1.15,1.15),mouth='smile',earN=(-.3,.1,1.1),earF=(.25,.1,1.1),hF=(120,-50,'rest',.1),hN=(-100,-40,'rest',.1)))])
    fl(c,1820,G_+10,1.50,-1,w,**b);q=step(v,[(0,dict(eye=(1.25,1.25),look=(-.9,-.1),tuft=(0.,.0,1.35),sy=1.10,sx=.94,hN=(-40,-50),hF=(44,-50))),(4,dict(eye=(1.2,1.2),look=(-.9,-.1),tuft=(-.1,.1,1.25))),(8,dict(eye=(1.15,1.15),look=(.8,-.7),tuft=(.35,.3,1.15),lean=.10)),(18,dict(eye=(.05,.05),look=(.8,-.7),tuft=(.35,.3,1.15),lean=.06)),(20,dict(eye=(1.15,1.15),look=(.8,-.7),tuft=(.35,.3,1.15),lean=.06)),(28,dict(eye=(1.2,1.2),look=(-.9,-.2),tuft=(-.35,.2,1.2),lean=-.08))]);mo(c,1540,G_+14,1.75,1,w,**q);return rend(fr,cam,.6)
def p9(v):
    """v 0..64. He tries very hard not to. Tooth by tooth. The bag begins to shake"""
    if v>=40: return __import__('game').p9b(v)                 # B, from where nobody stands
    fr=Frame('#5F7180');c=fr.c;[c.drawRect(skia.Rect(i*300-60,-10,i*300+90,1090),fillp('#6A7D8C')) for i in range(8)];c.drawPath(topath(np.array([(1250,-10),(1700,-10),(1300,1090),(850,1090)])),fillp('#E9CB8C',.5))
    A=step(v,[(0,0.),(34,3.),(40,6.),(46,10.),(52,15.),(58,22.)]);q=(1,-1)[(v//2)%2];P=Pen(c,11.,None,2);bg=step(v,[(0,0.),(34,.2),(40,.45),(46,.7),(52,1.),(58,1.3)])
    P.shape([(20-120*bg,1140,0),(-40-150*bg,820),(40-90*bg,520-80*bg),(210,360-120*bg),(420+60*bg,520-60*bg),(480+80*bg,820),(440+60*bg,1140,0)],'#8F3B3F')
    c.save();c.translate(330+A*q,40+A*.4*q);c.scale(1.10,1.10);sq=step(v,[(0,1.),(34,.97),(46,1.03),(58,1.07)]);c.translate(0,900);c.scale(2-sq,sq);c.translate(0,-900)
    lid=step(v,[(0,.42),(4,.30),(8,.18),(34,.45),(40,.9),(46,1.)]);HEADS_=dict(VB,lid=(lid,lid),lida=(-.2,-.2) if v<34 else (.35,.35),jaw=0.,lamp=1.,look=step(v,[(0,(-.7,.3)),(4,(.85,.35)),(34,(.85,.35))]),pup=1.)
    if v>=34: HEADS_['lips']=('puff',min(1.,.4+bg*.5))
    c.save();c.translate(KN.HX,KN.HY);c.scale(KN.HS_,KN.HS_);HEADS['34'](Pen(c,9./KN.HS_,None,1),HEADS_,0,0,0.);c.restore();v>=10 and grin(c,step(v,[(10,.10),(13,.24),(16,.42),(19,.62),(22,.84),(24,1.)]));c.restore()
    if v>=46: [puffy(c,330+1.1*(KN.HX+(330+14*i)*KN.HS_)+34*i+10*q,40+1.1*KN.HY-20-46*i,30+14*i,.18,i+(v//2)%3) for i in range(min(4,(v-44)//4))]
    vignette(c,WARM,.55);return fr.arr()
SHOTS=[('p1',46),('p2',36),('p3',62),('p4',112),('p5',52),('p6',64),('p7',104),('p8',40),('p9',64)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
