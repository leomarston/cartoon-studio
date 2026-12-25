"""Episode 2, "The Cord". Scene A, the nail. Acted, not cycled. python3 nail.py n1:0-78 ... -> /tmp/acts_n1.jpg"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
import cord as CD
from cord import *
import acts as AC
from acts import step,seqp,smr,speed
from looks_a import denp,faceclose
from stage import Cam,plane,floorp,stand,blot
from places import SIL,outline,thing
from fluff2 import hand,arm,ear
from props_b import cookiebtn
TH='#A9A59A';THD='#87847C';THL='#C9C6BC'
def puffy(c,x,y,r,u,i=0): puff(c,x,y,r,u,i,5.,col='#B79AA6',sh='#8C7080')
def hits(c,x,y,r0,r1,A,w=12,col='#FFF1D0'): [dash(c,x+r0*cos(a),y+r0*sin(a),x+r1*cos(a),y+r1*sin(a),w,col,.95) for a in A]
# ---------------------------------------------------------------- 1: a pin, two fingers, a thimble
def side(c,j=0):
    """the wall from the side, as near as a nose"""
    c.drawColor(C('#35232E'));[c.drawPath(topath(np.array([(700+i*360,-20),(860+i*360,-20),(500+i*360,1100),(300+i*360,1100)])),fillp('#C98A55',.16)) for i in range(4)]
    P=Pen(c,9.);X=P.shape([(-60,-60,0),(430+j,-60,0),(430+j,1140,0),(-60,1140,0)],'#6B4A3A');P.clip(X,lambda:[P.stroke(cr([(60+i*88,-60),(74+i*88+26*sin(i*2.),420),(52+i*88,760),(80+i*88,1140)],False),7.,False,(.2,.2),col='#543729') for i in range(5)]);P.fill([(400+j,-60),(430+j,-60),(430+j,1140),(400+j,1140)],'#8A6350')
def thimb(c,x,y,a,s=1.,sq=0.):
    """a thimble as a hammer. Its mouth is at the back"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*(1-.30*sq),s*(1+.16*sq));P=Pen(c,9./s)
    X=P.shape([(0,-96),(26,-120),(250,-160),(270,-150,0),(270,150,0),(250,160),(26,120),(0,96)],TH);P.clip(X,lambda:(P.fill([(-10,60),(280,96),(280,200),(-10,200)],THD),[P.fill(ellp(46+i*44,-92+k*46+(22 if i%2 else 0)-i*3,9,9,9),THD) for i in range(4) for k in range(5)],P.fill([(20,-104),(240,-140),(240,-118),(20,-86)],THL)))
    P.stroke(X,None,True);P.shape([(256,-168,0),(296,-172,0),(296,172,0),(256,168,0)],THL);c.restore()
def pin(c,xh,y,w=9.):
    P=Pen(c,w);P.stroke(np.array([(425,y),(xh,y)],float),30.,False,(0,0));P.stroke(np.array([(425,y),(xh,y)],float),14.,False,(0,0),col='#D8D6D0');P.stroke(np.array([(440,y-3),(xh-20,y-3)],float),4.,False,(0,0),col='#FFFFFF');P.shape(ellp(xh+22,y,34,46,18),'#D9553F');P.fill(ellp(xh+12,y-16,9,13,10),'#F2A08A')
def palm(P,x,y):
    P.tube([(x+20,y+190),(x+34,y+400),(x+10,1180)],(150,140,170),FU,ends=(False,False))
    P.shape([(x-84,y+150),(x-40,y+96),(x+40,y+84),(x+110,y+120),(x+134,y+210),(x+104,y+300),(x+20,y+340),(x-64,y+316),(x-104,y+240)],FU)
    [P.shape(ellp(x-84+q*10,y+196+q*74,58,40,14),FU) for q in(1,0)];P.line([(x+40,y+250),(x+72,y+226),(x+84,y+186)],7.,(.2,.3))
def pinch(c,x,y,flat=0.,front=False):
    """thumb and finger from below, the pin between them. flat: what a thimble makes of the two"""
    P=Pen(c,9.)
    if not flat and not front: P.shape([(x-96,y+200),(x-108,y+90),(x-84,y-10),(x-44,y-62),(x+4,y-60),(x+22,y-18),(x-2,y+40),(x-20,y+120),(x-16,y+210)],FU);P.line([(x-104,y+70),(x-84,y+74),(x-70,y+68)],6.5,(.2,.3))
    elif not flat:
        palm(P,x,y);P.shape([(x+30,y+206),(x+24,y+130),(x-6,y+66),(x-22,y+14),(x-2,y-26),(x+40,y-30),(x+80,y+14),(x+112,y+84),(x+122,y+170),(x+96,y+230)],FU);P.fill(ellp(x+66,y+216,48,40,12),FU);P.line([(x+2,y-8),(x+26,y-14),(x+44,y+0)],6.,(.3,.4))
    else:
        k=flat;palm(P,x,y-30);P.shape([(x+60,y+176),(x+230*k,y+150),(x+300*k,y+70),(x+250*k,y+6),(x+60,y-16),(x-120,y-16),(x-300*k,y+8),(x-340*k,y+76),(x-270*k,y+150),(x-70,y+176)],'#C98DB4')
        [P.stroke(cr(ellp(x-210+i*70,y+58+(26 if i%2 else 0),13,10,10),True),6.,True,col='#A86C98') for i in range(7)]
def n1(v):
    """v 0..88. It goes in. It goes in. And then something else goes flat"""
    fr=Frame('#35232E');c=fr.c;hit=v in(8,9,24,25) or 42<=v<48;j=step(v,[(0,0),(8,10),(10,-6),(12,0),(24,18),(26,-10),(28,5),(30,0),(42,34),(44,-22),(46,14),(48,-6),(50,0)]);Y=520.
    c.save();c.translate(960,540);c.scale(1.04,1.04);c.translate(-960+j*.8,-540+j*.4)
    xh=step(v,[(0,1180.),(8,1090.),(10,1100.),(24,960.),(26,972.)]);tr=step(v,[(0,0),(10,9),(12,-5),(14,0),(26,13),(28,-8),(30,4),(32,0)]);px=step(v,[(0,820.),(8,790.),(24,740.)])
    if v>=36: tr=step(v,[(36,0),(42,16),(44,-14),(46,10),(48,-7),(50,4),(52,0)])
    side(c);sh=0 if v<30 or v>=42 else (v-30)/12.
    flat=0. if v<42 else 1.12 if v<44 else 1.
    if v<42: pinch(c,px,Y)
    pin(c,xh,Y+tr)
    if v<42: pinch(c,px,Y,0.,True)
    # where the thimble is: at rest before the head, back, forward. The third time it comes from outside the picture
    T=step(v,[(0,(1236.,0.,0.)),(2,(1330.,-10.,.10)),(4,(1520.,-60.,.26)),(6,(1560.,-74.,.30)),(8,(1136.,0.,0.)),(10,(1150.,0.,0.)),(14,(1180.,0.,0.)),(16,(1420.,-60.,.22)),(18,(1660.,-150.,.42)),(20,(1720.,-176.,.46)),(24,(1006.,0.,0.)),(26,(1022.,0.,0.)),(30,(1200.,-20.,.05)),(32,(1700.,-260.,.5)),(34,None)])
    if T and v<42: Pen(c,9.).tube([(T[0]+230*cos(T[2]),Y+T[1]+230*sin(T[2])),(T[0]+520,Y+T[1]+210),(T[0]+1000,Y+520)],(150,120,130),FU,ends=(False,False));thimb(c,T[0],Y+T[1],T[2],1.,1. if v in(8,9,24,25) else 0.)
    if v in(8,9,24,25): hits(c,xh+30,Y,80,(180,250)[v>=24],(-2.2,-1.75,-1.3,1.3,1.75,2.2))
    if v in(6,7,22,23): pass
    if 34<=v<42: c.drawPath(topath(np.array([(px-420+q*300*(1 if q>0 else 1)+0,Y+400) for q in(0,)]*0+ellp(px+20,Y+300,300*sh,40*sh,20))),fillp('#120A12',.0))
    if v>=42:
        fx=px-10;pinch(c,fx,Y+60,flat)
        y0=step(v,[(42,Y-190),(62,Y-190),(64,Y-206),(66,Y-250),(68,Y-420),(70,Y-900)])
        if y0>-300: Pen(c,9.).tube([(fx-10,y0+30),(fx+60,y0-300),(fx+260,y0-700)],(150,124,134),FU,ends=(False,False));c.save();c.translate(fx-10,y0+260);c.rotate(-90 if 0 else 0);thimb(c,0,-4,-pi/2,1.05,1. if v<44 else 0.);c.restore()
        if v<46: hits(c,fx-10,Y+60,330,440+20*(v-42),(-.35,-.1,.15,pi-.15,pi+.1,pi+.35),14)
    if 40<=v<42:                                                 # one stripe, from above
        c.save();c.translate(px-20,Y-300);c.scale(.82,2.3);thimb(c,0,130,-pi/2,1.,0.);c.restore()
    c.restore();vignette(c,WARM,.7);return fr.arr()
# ---------------------------------------------------------------- 2: nobody has seen that
def n2(v):
    """v 0..52. His face doesn't move. One ear does"""
    fr=Frame('#35232E');c=fr.c;[c.drawRect(skia.Rect(-60+i*300,-10,90+i*300,1090),fillp('#412D39')) for i in range(8)];[c.drawPath(topath(np.array([(500+i*420,-20),(620+i*420,-20),(260+i*420,1100),(80+i*420,1100)])),fillp('#C98A55',.36)) for i in range(4)]
    b=step(v,[(0,.3),(14,1.1),(16,2.0),(18,2.9),(20,3.8),(22,4.7),(24,5.5),(26,6.2),(34,-1.1),(36,.8),(38,.1),(40,.3)]);L=step(v,[(0,1.),(34,1.18),(36,.96),(38,1.02),(40,1.)]);a=step(v,[(0,.42),(34,.20),(36,.55),(38,.40),(40,.42)])
    ey=1.15 if v not in(44,45) else .05;tr=(3 if v%4<2 else -3) if 26<=v<34 else 0
    fl(c,960+tr,1190,3.7,1,8.5,sh=False,turn=0.,nod=0.,stance=0.,mouth='smile',m=1.,look=(0.,.05),pup=.62 if v<34 else .8,eye=(ey,ey),earN=(-.46,.3,1.),earF=(a,b,L),hN=(-150,-10,'rest',.2),hF=(150,-10,'rest',-.1))
    if 34<=v<38: hits(c,1290,240,190,270+20*(v-34),(-1.9,-1.35,-.8,-.3),12)
    vignette(c,WARM,.7);return fr.arr()
# ---------------------------------------------------------------- the hand that holds the thimble; his cheek with the biscuit, his ear with the seam, from the front
def cheek(c,x,y,s,w=8.5): cookiebtn(c,x-84*s,y-104*s,22*s,.05,w*.9,0.,.25);sewn_(c,x,y,s,w,1.,.42)
def wallside(c,x,y,s=1.,sw=0.,kind=None): pass
def farden(cam,things=ALL): w=lwz(cam);fr,c,PL=den(30,cam,things=things,cap_=False);outline(c,'cap',*CAPX,0,1.10);return fr,c,w
def denout(fr,a=.5): fr.end();vignette(fr.c,WARM,a);return fr.arr()
NX,NY=1128.,452.                                               # the next pin
def pinhead(c,x,y): c.drawPath(circle(x+2,y-54 if y==CKY-10 else y-2,8,8),fillp(INK));c.drawPath(circle(x+2,y-54 if y==CKY-10 else y-2,5,5),fillp('#D9553F'))
def corkw(c,x,y,a,s=1.05,w=4.6): Pen(c,w*.8).stroke(np.array([(x+2,y-52),(x+2,y-34)],float),5.,False,(0,0));c.drawPath(circle(x+2,y-54,8,8),fillp(INK));c.drawPath(circle(x+2,y-54,5,5),fillp('#D9553F'));c.save();c.translate(x+2,y-34);c.rotate(math.degrees(a));cork_(c,0,34*s,0.,s,w);c.restore()
CKX,CKY=1010.,452.
def n3(v):
    """v 0..64. Has anybody? One hand is as large as he is. Mote has"""
    cam=(850,610,1.42);fr,c,w=farden(cam);pinhead(c,CKX,CKY-10);pinhead(c,NX,NY);X=700;s=1.15
    b=dict(hide='N',mouth='smile',m=.6,hF=(104,-40,'rest',0.),hN=(-60,-90,'rest',.2),eye=(1.05,1.05),pup=.8,look=(0.,0.),earN=(-.5,.4,1.),earF=(.5,.4,1.),stance=0.,turn=0.)
    b.update(step(v,[(0,dict(look=(0.,.1))),(6,dict(turn=-.8,look=(-.95,.1),earN=(-.9,.2,1.05),earF=(.2,.3,1.))),(14,dict(turn=0.,look=(0.,-.2),eye=(.05,.05))),(16,dict(turn=.9,look=(.95,.2),earN=(-.2,.3,1.),earF=(.9,.2,1.05))),(20,dict(turn=.9,look=(.95,.25),mouth='grit',eye=(1.25,1.25),pup=.55,earN=(-.1,.0,1.2),earF=(.1,.0,1.2),sy=1.06,sx=.94)),
        (24,dict(turn=.9,look=(.95,.25),mouth='grit',eye=(1.25,1.25),pup=.55,earN=(-.15,.0,1.15),earF=(.15,.0,1.15))),(36,dict(turn=0.,look=(-.2,-.95),mouth='o',m=.55,earN=(-.5,.4,1.),earF=(.5,.4,1.))),(42,dict(turn=-.3,look=(-.4,-.95),mouth='o',m=.75,earN=(-1.0,.7,1.),earF=(.1,.3,1.),lean=-.05)),(48,dict(turn=.2,look=(.2,-.95),mouth='o',m=.5,earN=(-.1,.3,1.),earF=(1.0,.7,1.),lean=.05)),(54,dict(turn=-.3,look=(-.5,-.95),mouth='o',m=.75,earN=(-1.0,.7,1.),earF=(.1,.3,1.),lean=-.05)),(60,dict(turn=.9,look=(.95,.25),mouth='o',m=.5,earN=(-.3,.4,1.),earF=(.6,.4,1.)))]))
    k=step(v%12,[(0,3.55),(2,3.2),(4,3.4),(6,3.05)]);P=Pen(c,w/1.);shadow(c,X-70,FYM+2,120,12,'#1A1017',.4);P.tube([(X-60,FYM-80),(X-120,FYM-60),(X-150,FYM-110)],(24,26,34),'#B98FBC',ends=(False,False));hand(P,X-150,FYM-120,-pi/2-.16,'open',1,k,'#C98DB4')
    for q in (() if v%12>=4 else (0,1,2)): a=-2.5+q*.55;dash(c,X-160+cos(a)*150,FYM-190+sin(a)*150,X-160+cos(a)*196,FYM-190+sin(a)*196,6,'#FFD9C9',.9)
    fl(c,X,FYM,s,1,w,**b)
    q=dict(look=(-.8,.0),eye=(1.1,1.1),tuft=(.1,.4,1.1));q.update(step(v,[(0,{}),(20,dict(eye=(1.3,1.3),tuft=(-.05,.1,1.25))),(26,dict(look=(-.95,-.55),eye=(1.2,1.2))),(30,dict(look=(-.8,.2),eye=(1.2,1.2))),(38,dict(look=(-.9,-.6),lean=-.08)),(46,dict(look=(-.8,.2),lean=.06)),(54,dict(look=(-.9,-.6),lean=-.08)),(60,dict(look=(-.8,0.),eye=(.08,.08)))]))
    mo(c,1060,FYM,1.35,1,w,**q);return denout(fr)
def n4(v):
    """v 0..96. From the wall. It hangs. It doesn't hang"""
    from looks_a import armup
    cam=Cam((-20,760,120),(50,128,-640),1330,5);fr,c=denp(cam);near=v<8 or 22<=v<30 or 38<=v<62;Z=-620. if near else -800.;X=20 if near else 52;H4=v<8 or 24<=v<30 or 38<=v<62;blot(c,cam,X+30,Z,150,110,'#120A12',.5)
    hop=step(v,[(0,0),(8,40),(10,0),(22,44),(24,0),(36,30),(38,0),(62,24),(64,0)])
    b=step(v,[(0,dict(look=(.75,-.95),mouth='flat',eye=(1.05,1.05))),(8,dict(look=(.75,-.95),mouth='smile',eye=(.05,.05))),(10,dict(look=(.75,-.95),mouth='smile',eye=(1.,1.),hN=(-112,-84,'fist',1.1),eN=1.1,hF=(112,-84,'fist',-1.1),eF=-1.1,sy=1.05)),(14,dict(look=(.75,-.95),mouth='smile',eye=(.05,.05),hN=(-112,-84,'fist',1.1),eN=1.1,hF=(112,-84,'fist',-1.1),eF=-1.1,sy=1.05)),
        (18,dict(look=(.75,-.95),mouth='flat',eye=(1.2,.05),hN=(-112,-84,'fist',1.1),eN=1.1,hF=(112,-84,'fist',-1.1),eF=-1.1)),(22,dict(look=(.75,-.95),mouth='flat',eye=(1.1,1.1))),(30,dict(look=(.75,-.95),mouth='smile',eye=(1.05,1.05))),(34,dict(look=(.8,-.9),mouth='grit',eye=(1.2,1.2))),(38,dict(look=(.75,-.95),mouth='grit',eye=(1.,.7))),
        (62,dict(look=(.75,-.95),mouth='flat',eye=(1.2,1.2),earN=(-.2,.0,1.12),earF=(.2,.0,1.12))),(76,dict(look=(.75,-.95),mouth='o',m=.9,eye=(.05,.05),sy=.94,sx=1.06)),(80,dict(look=(.75,-.95),mouth='o',m=.5,eye=(1.15,1.15))),(84,dict(look=(.75,-.8),mouth='flat',eye=(1.,.72),earN=(-1.1,.8,1.),earF=(1.1,.8,1.)))])
    b={**dict(turn=.45,nod=.42,stance=0.,sy=1.,sx=1.,earN=(-.8,.4,1.),earF=(.5,.4,1.),hN=(-108,-40,'rest',.2),hF=(92,-60,'rest',0.),fN=(-40,0,0.),fF=(40,0,0.),btn=0,hide='NF' if H4 else '',bisc=21,sew=1),**b}
    with stand(c,cam,X,Z,k=.62,Y=hop): fluff(c,0,0,1.55,5.,1,seed=2,**b)
    a=step(v,[(0,.05),(2,-.04),(4,0.),(16,.30),(18,.72),(20,.50),(22,.58),(26,.2),(28,0.),(34,-.34),(36,-.70),(38,-.56),(40,-.2),(42,0.),(78,.26),(80,.74),(82,.50),(84,.60),(86,.55)])
    cx,cy=1300.,96.;KS=4.7;P=Pen(c,8.);
    # the cork, as large as a chest of drawers, on its pin
    c.save();c.translate(cx,cy);c.rotate(math.degrees(a));cork_(c,0,34*KS,0.,KS,9.);c.restore();P.shape(ellp(cx,cy-6,40,34,18),'#D9553F');P.fill(ellp(cx-12,cy-18,10,8,10),'#F2A08A')
    H=None
    if v<8 or 24<=v<30 or 38<=v<46: H=((cx-205-250*sin(a),cy+190,'flat',.1),(cx+70-250*sin(a),cy+400,'flat',-1.5))
    elif 46<=v<62: d=step(v,[(46,0),(48,26),(52,60),(56,104),(60,170)]);H=((cx-205-d*1.5,cy+190+d*.8,('flat','open','open','open')[min(3,(v-46)//4)],.1),(cx+70-d*.4,cy+400+d*1.3,('flat','flat','open','open')[min(3,(v-46)//4)],-1.5))
    if H: [armup(c,cam.p(X+(96,-118)[i],(118,126)[i],Z),q[:2],1.2,7.,q[2],q[3]) for i,q in enumerate(H)]
    for k,x,y,r,s in(('tooth',330,150,.1,4.2),('key',1780,120,1.3,4.2)): thing(c,k,x,y,r,s,6.)
    if 76<=v<82: [puffy(c,980+30*(v-76)+q,470-34*(v-76)-abs(q)*.2,46+10*(v-76),(v-76)/7.,i) for i,q in enumerate((-60,0,60))]
    if v in(16,17,34,35,78,79): hits(c,cx,cy,70,130,(-2.4,-1.9,-1.2,-.7),10)
    vignette(c,WARM,.7);return fr.arr()
def n5(v):
    """v 0..46. It isn't the cork that's crooked"""
    cam=(850,650,1.52);fr,c,w=farden(cam);A=.56;corkw(c,CKX,CKY-10,-A,1.25,w);X=770;s=1.15;S_=[(0,0.,0.),(8,-.06,1.),(14,.14,0.),(18,.34,0.),(22,.60,0.),(26,.92,0.),(30,1.16,1.)]
    r=step(v,[(a,b_) for a,b_,_ in S_]);b=step(v,[(0,dict(look=(.85,-.8),mouth='flat',hN=(-96,-36,'rest',.2),hF=(104,-40,'rest',-.1))),(8,dict(look=(.85,-.8),mouth='flat',hN=(-96,-36,'rest',.2),hF=(54,-92,'fist',2.4),eF=-.7,over='F')),(14,dict(look=(.8,-.9),mouth='flat',hF=(54,-92,'fist',2.4),eF=-.7,over='F')),(22,dict(look=(.6,-1.),mouth='flat',hF=(150,-30,'open',.4),hN=(-96,-60,'open',.2))),(30,dict(look=(.5,-1.),mouth='flat',hF=(170,-60,'flat',.2),hN=(-120,-90,'open',.2),earF=(.2,-.2,1.),earN=(-.2,.4,1.))),(36,dict(look=(.5,-1.),mouth='smile',m=.9,hF=(170,-60,'flat',.2),hN=(-120,-90,'open',.2),earF=(.2,-.2,1.),earN=(-.2,.4,1.)))])
    bl_=v in(32,33);b={**dict(eye=(1.1,1.1),earN=(-.55-.5*r,.6,1.),earF=(.4-.5*r,.6,1.)),**b};bl_ and b.update(eye=(.05,.05));up=max(0,sin(min(r,pi/2)))*34
    shadow(c,X+60*r,FYM+2,130,13,'#1A1017',.45);fl(c,X+30*r,FYM-up*.2,s,1,w,sh=False,rot=r,**b)
    if 30<=v<34: [dash(c,X+290+q*12,FYM-14-q*8,X+330+q*18,FYM-22-q*14,6,'#FFF1D0') for q in range(3)]
    return denout(fr)
def n6(v):
    """v 0..22. As he sees it: now it's straight. Everything else isn't"""
    from skia import Rect
    A=.56;n_=step(v,[(0,0.),(10,.10),(12,.02),(14,.08),(16,0.)]);fr=Frame('#1E131B');c=fr.c;c.save();c.translate(960,520);c.rotate(math.degrees(A+n_));c.translate(-960,-520);cam=(1010,470,2.15);c.save();c.translate(960,540);c.scale(cam[2],cam[2]);c.translate(-cam[0],-cam[1])
    from places import under;under(c,30,things=ALL);outline(c,'cap',*CAPX,0,1.10);corkw(c,CKX,CKY-10,-A,1.25,4.);c.restore();c.restore();vignette(c,WARM,.75);return fr.arr()
def hangmo(c,x,y,s,w,r=0.,**k):
    """it hangs by its one ear"""
    P=Pen(c,w);c.save();c.translate(x,y);c.rotate(math.degrees(r));c.translate(-x,-y);b=dict(tuft=(.0,.0,1.35),eye=(.06,.06),hN=(-26,-12),hF=(28,-12),fN=(-13,6),fF=(17,5),sy=1.10,sx=.94);b.update(k);mo(c,x,y+112*s*1.02,s,1,w,sh=False,**b);c.restore();c.drawPath(circle(x,y-2,9,9),fillp(INK));c.drawPath(circle(x,y-2,6.4,6.4),fillp('#D9553F'))
def walkp(k,face=1):
    """three drawings for one step: reach, down, over"""
    return (dict(fN=(-70,-6,.35),fF=(86,-20,-.35),sy=1.02,lean=.10,earN=(-.75,.2,1.),earF=(.1,.2,1.)),dict(fN=(-60,-14,.6),fF=(62,0,0.),sy=.90,sx=1.05,lean=.06,earN=(-.4,.7,1.),earF=(.5,.7,1.)),dict(fN=(20,-34,.2),fF=(20,0,0.),sy=1.06,sx=.96,lean=.04,earN=(-.6,.3,1.),earF=(.3,.3,1.)))[k%3]
def n7(v):
    """v 0..76. From the floor, near the wall. A hill goes past, content, dusting its hands off. When it has gone, one eye opens up there. And shuts. The hill comes back, on tiptoe, backwards"""
    fr=Frame('#4A3440');c=fr.c;VP=(1010.,-1500.);w=8.5
    for i in range(-6,12): x0=-200+i*230;c.drawPath(topath(np.array([(VP[0]+(x0-VP[0])*.62,-20),(VP[0]+(x0+115-VP[0])*.62,-20),(x0+115,900),(x0,900)])),fillp('#412D39'))
    [c.drawPath(topath(np.array([(620+i*430,-20),(760+i*430,-20),(420+i*560,900),(210+i*560,900)])),fillp('#C98A55',.40)) for i in range(-1,4)]
    P=Pen(c,7.);P.shape([(-40,770,0),(1960,770,0),(1960,890,0),(-40,890,0)],'#3A2832');c.drawRect(skia.Rect(-10,886,1930,1090),fillp('#5C4146'));[P.line([(960+(k-5)*200,890),(960+(k-5)*420,1090)],6.,(0,0),'#2B1B22') for k in range(11)];[c.drawPath(topath(np.array([(260+i*430,890),(380+i*430,890),(150+i*620,1090),(-30+i*620,1090)])),fillp('#C98A55',.5)) for i in range(4)]
    thing(c,'tooth',1370,44,.06,2.6,7.);thing(c,'domino',1700,60,-.05,2.6,7.);thing(c,'stamp',860,34,.05,2.5,7.);thing(c,'thimble',330,300,.02,2.7,7.);corkw(c,900,292,-.56,2.35,6.)
    sw=step(v,[(0,.12),(2,-.08),(4,.04),(6,0.),(18,.40),(20,-.30),(22,.22),(24,-.12),(26,.06),(28,0.),(58,.0)]);mx,my=1210.,236.
    c.save();c.translate(mx,my);c.scale(1.,.90);c.translate(-mx,-my);hangmo(c,mx,my,2.9,7.,sw,**step(v,[(0,{}),(36,dict(eye=(.55,.05),look=(.9,.2))),(39,dict(eye=(1.,1.),look=(.95,.3))),(42,dict(eye=(1.2,1.2),look=(-.2,.9),fN=(-22,-2),fF=(24,-4))),(46,dict(eye=(.05,.05)))]));c.restore();v<6 and hits(c,mx+4,my+230,170,(230,250,264)[v//2],(-2.6,-1.9,-1.2,-.5,.2,2.9),10)
    S=4.3;Y=1075.
    if v<36:                                                     # content, dusts his hands off, goes
        n=v//3;X=-420+290*n;b=dict(mouth='smile',m=.8,look=(.6,-.1),eye=(1.,1.) if 9<=v<30 else (.05,.05));b.update(walkp(n));z=(v//3)%2;b.update(hN=(112,-50-16*z,'flat',-.5),hF=(132,-66+18*z,'flat',2.2),eN=.5,eF=-.4)
        X<2700 and (c.drawPath(ellpth(X,Y+4,480,40),fillp('#1E0F14',.5)),fl(c,X,Y,S,1,w,sh=False,**b))
    elif v>=46:
        q=[(46,2330.),(50,2060.),(54,1850.),(58,1790.)];X=[x for a,x in q if v>=a][-1]
        if v<58: b=dict(turn=-.75,mouth='flat',look=(-.9,-.3),eye=(1.15,1.15),lean=-.12,fN=(-86,-26,-.5) if v%4<2 else (-86,-2,.2),fF=(30,0,0.),hN=(-120,-120,'open',.1),hF=(110,-120,'open',-.1),earN=(-.3,.0,1.1),earF=(.2,.0,1.1),eN=.3,eF=-.3);f_=1
        else: b=dict(mouth='flat',look=(.85,-.75) if v<66 else (.85,-.70),eye=(1.2,1.2) if v not in(64,65) else (.05,.05),hN=(-90,-50,'rest',.2),hF=(104,-40,'rest',-.1),earN=(-.5,.3,1.),earF=(.35,.3,1.),lean=.05);b.update(step(v-58,[(0,dict(sy=.90,sx=1.06)),(2,dict(sy=1.04,sx=.97)),(4,{}),(10,dict(hF=(70,-166,'point',2.6),eF=-.6,over='F',lean=.12))]));f_=-1
        c.drawPath(ellpth(X,Y+4,480,40),fillp('#1E0F14',.5));fl(c,X,Y,S,f_,w,sh=False,**b)
    vignette(c,WARM,.65);return fr.arr()
def n8(v):
    """v 0..52. Nose to button. He never found that"""
    cam=(1130,540,2.9);fr,c,w=farden(cam);w*=.9;hangmo(c,NX+20,NY-40,2.0,w,0.,eye=step(v,[(0,(.05,.05)),(26,(.45,.05)),(30,(.7,.05)),(34,(.05,.05))]),look=(.7,-.2))
    X=step(v,[(0,1440.),(2,1400.),(4,1410.)]);b=dict(turn=None,look=(.8,-.15),mouth='flat',eye=(1.15,1.15),earN=(-.6,.4,1.),earF=(.3,.4,1.),lean=.12,hF=(90,-40,'rest',-.1),hN=(-90,-40,'rest',.2));b.update(step(v,[(0,{}),(10,dict(look=(.8,-.35),lean=.20,eye=(1.15,.8))),(14,dict(look=(.8,.3),lean=.20,eye=(1.15,.8))),(20,dict(look=(.8,-.1),lean=.14,eye=(.05,.05))),(22,dict(look=(.8,-.1),lean=.14))
        ,(36,dict(look=(-.3,-.9),lean=.02,nod=.1,hF=(44,-96,'fist',2.4),eF=-.8,over='F')),(44,dict(look=(.1,.05),lean=0.,mouth='smile',nod=.05,hF=(120,-220,'point',-.4),eF=-.4,sy=1.05))]))
    fl(c,X,FYM-130,1.75,-1,w,sh=False,**b);return denout(fr,.6)
# the way round it: where the chalk goes
MOUT=[(-34,6),(-52,-6),(-60,-34),(-56,-66),(-38,-92),(-16,-104),(-14,-134),(-10,-166),(0,-190),(12,-166),(18,-134),(22,-104),(42,-90),(58,-64),(60,-34),(52,-6),(38,8),(18,12),(2,2),(-14,12),(-34,6)]
MOUT=[(a*.80,b*.80) for a,b in MOUT]
def chalkline(c,L,n,wd=9.): 
    X=cr(L,False,8);m=max(2,int(len(X)*n));Pen(c,5.,None,9).stroke(X[:m],wd,False,(.02,.02),col='#E6DCEB',a=.92,swell=1.5);return X[m-1]
def n9(v):
    """v 0..72. Order. Along the side, round the ear, down, and along the sole. It mustn't laugh"""
    fr=Frame('#4A3440');c=fr.c;[c.drawRect(skia.Rect(-60+i*380,-10,130+i*380,1090),fillp('#412D39')) for i in range(6)];[c.drawPath(topath(np.array([(700+i*560,-20),(880+i*560,-20),(400+i*560,1100),(150+i*560,1100)])),fillp('#C98A55',.40)) for i in range(-1,4)]
    S=6.2;x,y=960.,985.;n=step(v,[(0,.05),(2,.14),(4,.22),(6,.26),(10,.36),(12,.46),(14,.52),(18,.60),(20,.70),(22,.76),(26,.80),(28,.835),(30,.87),(32,.90),(34,.93),(36,.96),(38,1.)]);L=[(x+a*S,y+b*S) for a,b in MOUT]
    tick_=26<=v<38;tr=(7 if v%4<2 else -7) if tick_ else 0
    e=chalkline(c,L,n)
    b=dict(tuft=(.0,.0,1.35),hN=(-26,-12),hF=(28,-12),fN=(-13,6),fF=(17,5),sy=1.08,sx=.95,eye=(.06,.06));b.update(step(v,[(0,{}),(26,dict(eye=(1.2,1.2),look=(0.,.9),puff=1.1)),(30,dict(eye=(.10,.10),puff=1.7,slant=(.5,-.5),fN=(-24,-2),hN=(-20,-40),hF=(22,-40))),(38,dict(eye=(.7,.05),look=(.6,.4))),(42,dict(eye=(.06,.06))),]))
    r_=step(v,[(0,0.),(54,.16),(56,.30),(60,.24),(62,-.10),(64,.05),(66,0.)]);c.save();c.translate(x,y-127*S);c.rotate(math.degrees(r_));c.translate(-x,-(y-127*S));mo(c,x+tr,y,S,1,8.,sh=False,**b);c.restore();c.drawPath(circle(x,y-127*S,30,30),fillp(INK));c.drawPath(circle(x,y-127*S,23,23),fillp('#D9553F'));c.drawPath(circle(x-8,y-127*S-9,7,6),fillp('#F2A08A'))
    if v<42:                                                     # the hand and the stub of chalk
        P=Pen(c,8.);k=v>=38;ex,ey=(e[0]+(120 if k else 0),e[1]+(130 if k else 0));P.shape([(ex-16,ey-4,0),(ex+30,ey-30,0),(ex+128,ey+96,0),(ex+78,ey+128,0)],'#F1ECF4');P.shape([(ex+60,ey+70),(ex+120,ey+30),(ex+190,ey+60),(ex+300,ey+180),(ex+1000,ey+760,0),(ex+860,ey+980,0),(ex+170,ey+280),(ex+70,ey+180),(ex+40,ey+120)],FU);[P.line([(ex+66+i*30,ey+110-i*20),(ex+104+i*32,ey+150-i*18),(ex+118+i*32,ey+190-i*16)],7.,(.2,.3)) for i in range(3)]
        if v%4<2 and not k: [c.drawPath(circle(ex-20+40*hs(v,i),ey+20+50*hs(v,i+4),5,5),fillp('#E6DCEB',.8)) for i in range(5)]
    if 54<=v<66: [puff(c,1500-110*(v-54)*.6-120*i,560+60*sin(i*2.),90+16*(v-54),(v-54)/13.,i,6.,col='#D9CFDF',sh='#B2A3BC') for i in range(4)]
    vignette(c,WARM,.65);return fr.arr()
def n10(v):
    """v 0..44. Out of the wall, where the line is. It hangs in front of us, from behind. It looks round. It lets itself drop. And far down there somebody looks up at the place that has stayed empty"""
    from looks_a import moteback
    cam=Cam((-20,900,140),(-20,60,-560),1010,3);fr,c=denp(cam,bed=False);S=6.0;x,y=950.,1010.;X,Z=-20.,-470.;q=cam.p(X,0,Z);d=v-22
    if v<22:
        r=step(v,[(0,0.),(8,.07),(12,-.08),(16,0.),(18,.10),(20,-.12)]);b=step(v,[(0,{}),(16,dict(sy=1.05,fN=(-20,4),fF=(24,2))),(18,dict(sy=.98,sx=1.02,hN=(-36,-50),hF=(38,-50)))]);c.save();c.translate(x,y-127*S);c.rotate(math.degrees(r));c.translate(-x,-(y-127*S));moteback(c,x,y+4,S*.96,8.,**{**dict(tuft=(.0,.0,1.38),hN=(-26,-12),hF=(28,-12),fN=(-13,6),fF=(17,5),sy=1.08,sx=.95),**b});c.restore()
    else:
        f=step(d,[(0,(.42,3.0)),(2,(1.,1.5))]);blot(c,cam,X,Z,60,44,'#120A12',.5)
        b=step(d,[(0,dict(sy=1.3,sx=.8,tuft=(0.,0.,1.5),eye=(1.3,1.3),look=(0.,.9),hN=(-40,-70),hF=(42,-70))),(2,dict(sy=.42,sx=1.5,tuft=(1.4,1.2,1.),eye=(.05,.05))),(4,dict(sy=.62,sx=1.26,tuft=(.9,.9,1.),eye=(.05,.05))),(6,dict(sy=1.12,sx=.93,tuft=(-.1,.1,1.2),eye=(1.1,1.1),look=(0.,.2))),(8,dict(look=(0.,.1))),(12,dict(look=(-.9,.1))),(15,dict(look=(.9,.1))),(18,dict(look=(.0,-.95),tuft=(-.35,.3,1.1),eye=(1.2,1.2)))])
        if d<2: c.save();c.translate(x+(q[0]-x)*.5,y-300+(q[1]-y+300)*.6);mo(c,0,0,3.0,1,7.,sh=False,**b);c.restore()
        else:
            with stand(c,cam,X,Z,k=.62): mo(c,0,0,2.2,1,4.6,sh=False,**b)
        if 2<=d<9: [puffy(c,q[0]+g*(140+16*d),q[1]-6,34,(d-2)/7.,i) for i,g in enumerate((-1,1))]
    # what stays: the line, and the hole of the pin
    chalkline(c,[(x-a*S,y+b_*S) for a,b_ in MOUT],1.,17.);c.drawPath(circle(x,y-127*S,13,13),fillp('#1E0F14'));v<22 and Pen(c,6.).line([(x,y-127*S),(x+6,y-127*S+64)],9.,(0.,.2),'#D8D6D0')
    for k_,x_,y_,a,s_ in(('tooth',300,60,.1,5.2),('domino',1660,40,.12,5.4)): thing(c,k_,x_,y_,a,s_,7.)
    vignette(c,WARM,.7);return fr.arr()
def n11(v):
    """v 0..80. Small one, from behind. There is somebody on the wall who looks like it. It compares. And then it stands exactly like that"""
    from looks_a import moteback
    fr=Frame('#4A3440');c=fr.c;[c.drawRect(skia.Rect(-60+i*380,-10,130+i*380,1090),fillp('#412D39')) for i in range(6)];[c.drawPath(topath(np.array([(700+i*560,-20),(880+i*560,-20),(400+i*560,1100),(150+i*560,1100)])),fillp('#C98A55',.40)) for i in range(-1,4)]
    c.drawRect(skia.Rect(-10,850,1930,1090),fillp('#2F212B'));c.drawRect(skia.Rect(-10,846,1930,856),fillp(INK))
    S=4.3;x,y=1240.,800.;chalkline(c,[(x+a*S,y+b*S) for a,b in MOUT],1.,10.);c.drawPath(circle(x,y-127*S,20,20),fillp(INK));c.drawPath(circle(x,y-127*S,15,15),fillp('#D9553F'))
    b=dict(tuft=(-.10,.3,1.1),hN=(-34,-30),hF=(36,-30));bk_=v<50
    b.update(step(v,[(0,{}),(12,dict(tuft=(-.55,.6,1.05),lean=-.10)),(20,dict(tuft=(.45,.6,1.05),lean=.10)),(28,dict(tuft=(.0,.9,.9),sy=.84,sx=1.10)),(30,dict(tuft=(0.,0.,1.55),sy=1.22,sx=.88,hN=(-26,-16),hF=(28,-16))),(32,dict(tuft=(0.,0.,1.32),sy=1.07,sx=.96,hN=(-26,-14),hF=(28,-14))),
        (50,dict(tuft=(.5,.8,1.),sy=.92,sx=1.06,eye=(.05,.05))),(52,dict(tuft=(-.15,.1,1.2),sy=1.06,eye=(1.25,1.25),look=(0.,0.),hN=(-20,-17,),hF=(23,-17))),(62,dict(tuft=(.3,.4,1.1),eye=(.05,.05),hN=(-20,-17,),hF=(23,-17),sy=.94,sx=1.05)),(64,dict(tuft=(-.3,.4,1.15),eye=(.05,.05),hN=(-20,-17,),hF=(23,-17),sy=1.05,sx=.97,up=10)),(66,dict(tuft=(.3,.4,1.1),eye=(.05,.05),hN=(-20,-17,),hF=(23,-17),sy=.94,sx=1.05)),(68,dict(tuft=(-.1,.3,1.12),eye=(.05,.05),hN=(-20,-17,),hF=(23,-17)))]))
    c.drawPath(ellpth(720,1052,250,34),fillp('#120A12',.5));(moteback if bk_ else (lambda *q,**k: mo(*q[:4],1,q[4],sh=False,**k)))(c,720.,1046.,5.4,8.,**b)
    vignette(c,WARM,.65);return fr.arr()
def ellpth(x,y,a,b): p=skia.Path();p.addOval(skia.Rect(x-a,y-b,x+a,y+b));return p
SHOTS=[('n1',88),('n2',52),('n3',64),('n4',96),('n5',46),('n6',22),('n7',76),('n8',52),('n9',72),('n10',44),('n11',80)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
