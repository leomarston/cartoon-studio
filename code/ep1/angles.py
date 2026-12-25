"""Episode 1, the fishing: three pictures that are not a side view. The lamp, very close. The two of them from straight above. From between the teeth, him facing us."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from night import *;from night import _LT as _LT_
from escape import behindteeth,ty,cuts,vigh
from vrumm2 import EN,ENL,END,GU,GUL,GUD,RU,RUL,LA
from above import fuzz,shade_
LW=4.8
def hook(c,x,y,a=0.,s=1.,w=LW): P=Pen(c,w*.8);X=cr(R_([(0,-26),(8,-20),(9,4),(2,20),(-10,18),(-12,4),(-8,-4)],a,x,y,s),False,6);P.stroke(X,4.2*s+P.w*1.2,False);P.stroke(X,4.2*s,False,col='#D8D2C4')
def lampclose(t):
    """one lamp. In the glass: the window, and somebody who would rather be a plant"""
    fr=Frame('#35334B');c=fr.c;z=1.02+.0011*t;c.save();c.translate(960,540);c.scale(z,z);c.translate(-960,-540)
    for i in range(9): c.drawRect(skia.Rect(-60+i*240,-60,60+i*240,1200),fillp('#3D3B55'))
    for x in(-140,470,1330,1700): c.drawPath(topath(np.array([(x+130,-80),(x+430,-80),(x+210,430),(x-90,430)])),fillp('#5A6582',.75))
    with nlayer(c):
        P=Pen(c,9.,None,2);cx,cy,R=900.,560.,400.;br=6*sin(t*.10)
        P.shape([(-80,1160,0),(-60,1010+br),(420,940+br),(1000,915+br),(1560,940+br),(1990,1010+br),(2000,1160,0)],EN);[P.line([(1320+q*60,1010+q*18+br),(1420+q*66,985+q*12+br),(1540+q*70,1000+q*14+br)],7.,(.2,.4)) for q in(0,1,2)]
        def lamp(cx,cy,R,op,pl,pr,near):
            P.shape([(cx-R*.40,cy+R*.86),(cx+R*.40,cy+R*.86),(cx+R*.46,cy+R*1.34),(cx-R*.46,cy+R*1.34)],GU);P.shape(ellp(cx,cy,R*1.13,R*1.13,26),GU);P.fill([(cx+cos(a)*R*1.09,cy+sin(a)*R*1.09) for a in np.linspace(.2,2.5,14)]+[(cx+cos(a)*R*.98,cy+sin(a)*R*.98) for a in np.linspace(2.5,.2,14)],GUD);X=P.shape(ellp(cx,cy,R,R,26),LA)
            def ins():
                P.fill([(cx-R*1.1,cy+R*.45),(cx,cy+R*.62),(cx+R*1.1,cy+R*.30),(cx+R*1.1,cy+R*1.1),(cx-R*1.1,cy+R*1.1)],'#D9AE3E')
                P.fill([(cx+pl[0]*R+pr*.62*cos(a),cy+pl[1]*R+pr*sin(a)) for a in np.linspace(0,2*pi,18)[:-1]],INK)
                if near:
                    # what the lamp sees, small and bent: him, against the window
                    c.save();c.translate(cx+R*.54,cy+R*.68);c.rotate(7);c.scale(.84,.84);p=skia.Paint(Alphaf=.80);p.setColorFilter(skia.ColorFilters.Blend(C('#7A5A20'),skia.BlendMode.kSrcIn));c.saveLayer(None,p);k=KF(t,[(0,0.),(24,0.),(26,1.18,'out'),(29,.94),(31,1.),(52,1.),(57,0.,'io'),(90,0.)]);j=1.2*sin(t*1.45)*(31<=t<50)
                    fluff(c,0,0,.86,4.4,-1,seed=1,btn=0,hide='ck',turn=.2,sx=.60+.03*k,sy=.94+.12*k,stance=0.,fN=(-34*(1-.5*k),0,0.),fF=(34*(1-.5*k),0,0.),eye=(1.,1.),earN=(-.35-.55*k,.4+.8*k,1.),earF=(.26+.6*k,.35+.8*k,1.),hN=(-84-46*k+j,-46-150*k,'rest' if k<.4 else 'open',.2-1.0*k),hF=(96+34*k+j,-46-164*k,'rest' if k<.4 else 'open',-.1+1.0*k),eN=.8-1.5*k,eF=-.8+1.5*k,thread=0.);c.restore();c.restore()
                # the window lies on the glass, bent
                for a0,a1 in((-2.62,-2.32),(-2.24,-1.98)): c.drawPath(topath(np.array([(cx+cos(a)*R*r,cy+sin(a)*R*r) for r,A in((.92,np.linspace(a0,a1,7)),(.58,np.linspace(a1-.05,a0+.05,7))) for a in A])),fillp('#FFF6DC',.55))
                y=cy-R+2*R*op;L=[(cx-R*1.2,cy-R*1.3,0),(cx+R*1.2,cy-R*1.3,0),(cx+R*1.2,y-R*.10,0),(cx+R*.5,y+R*.03),(cx,y+R*.06),(cx-R*.5,y+R*.03),(cx-R*1.2,y-R*.10,0)];P.shape(L,EN);[P.line([(cx-R*(.72-.1*q),y-R*(.16+.15*q)),(cx,y-R*(.07+.15*q)),(cx+R*(.72-.1*q),y-R*(.16+.15*q))],6.,(.35,.35)) for q in range(3)]
            P.clip(X,ins)
        op=KF(t,[(0,1.02),(5,1.02),(7,.93,'io'),(9,1.0,'io'),(14,.56,'io'),(26,.54),(30,.36,'io'),(43,.38),(56,1.02,'io'),(90,1.02)]);pl=(KF(t,[(0,-.05),(15,-.05),(20,-.42,'io'),(22,-.42),(26,.10,'io'),(90,.10)]),KF(t,[(0,.25),(26,.25),(30,.16,'io'),(90,.2)]))
        lamp(1700,470,300,min(1.02,op+.16) if t<40 else 1.02,(pl[0]*.9,pl[1]),62,False);lamp(cx,cy+br*.6,R,op,pl,KF(t,[(0,92.),(26,92.),(31,64.,'io'),(90,80.)]),True)
    c.restore();lint_=[(hs(i,1),hs(i,2),hs(i,3)) for i in range(16)];[c.drawPath(circle((1920*a+18*sin(t*.05+i))%1920,1080*b+t*.5,3+4*r,2.6+3*r),fillp('#C9C4DC',.45)) for i,(a,b,r) in enumerate(lint_)];nvig(c,.75);return fr.arr()
def fluff_top(c,x,y,w,rx=98.,ry=88.,earsd=0.,rot=0.,arms=True,s=1.,sw=0.):
    """him from straight above, facing the way of rot (0 = down the picture)"""
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s,s);P=Pen(c,w/s);e=.55*earsd
    P.shape([(20,62),(52,66),(64,84),(42,94),(18,84)],LI);P.shape([(-52,64),(-20,68),(-14,86),(-38,96),(-60,82)],LI)
    if arms: P.tube([(rx*.6,22),(rx*.98,44),(rx*.92,74)],(23,19,18),FU);P.tube([(-rx*.6,22),(-rx*.98,44),(-rx*.92,74)],(23,19,18),FU)
    fuzz(P,0,0,rx,ry,11,3,(1,4,7,9),FU,.2)
    for sg,a in((-1,-2.45-e+sw),(1,-.62+e+sw)):
        q=lambda r,o:(rx*.31*sg+cos(a)*r-sin(a)*o,-22+sin(a)*r+cos(a)*o);P.shape([q(0,-22),q(52,-34),q(118,-24),(*q(166,0),0),q(118,22),q(52,30),q(0,20)],FU);P.fill([q(28,-14),q(66,-20),q(112,-13),(*q(146,0),0),q(112,12),q(66,16),q(28,10)],FUD)
    [P.line(L,4.,(.4,.5)) for L in([(-36,30),(-26,38),(-24,50)],[(14,38),(24,42),(28,52)],[(-12,-46),(-2,-42),(2,-32)])];c.restore()
def together(t,go=False):
    """from the ceiling: how big it is, and how big he is"""
    z=KF(t,[(0,1.22),(48,1.06,'io')]);fr=Frame('#403D4B');c=fr.c;c.save();c.translate(960,560);c.scale(z,z);c.rotate(-7);c.translate(-960,-560)
    for i in range(-3,14): x=i*176-60;c.drawRect(skia.Rect(x,-500,x+176,1700),fillp(('#494553','#403D4B','#524D5C')[i%3]));Pen(c,4.).stroke(np.array([(x,-500),(x,1700)],float),4.,False,col='#24212F');[c.drawRect(skia.Rect(x,y-2,x+176,y+2),fillp('#24212F')) for y in(140+431*(i%3),980+97*(i%4))]
    for a,b in((520,900),(950,1330)): c.drawPath(topath(np.array([(a,-420),(b,-420),(b+300,1500),(a+300,1500)])),fillp('#8C9DB8',.80));[c.drawRect(skia.Rect(-1,-1,0,0),fillp('#000000'))]
    c.drawPath(topath(np.array([(480,430),(1700,430),(1712,474),(492,474)])),fillp('#494553',.9))
    br=sin(t*.10);sw=.10*sin(t*.10+.8);HX,HY=560.,600.;SD='#17151F'
    def hood(P,k=1.):
        T=lambda L:[(HX+q[0]*1.24*(1+.012*br),HY+q[1]*1.24*(1+.02*br),*q[2:]) for q in L];return T,[(-250,-96),(-210,-168),(-60,-206),(130,-196),(270,-140),(338,-50),(338,50),(270,140),(130,196),(-60,206),(-210,168),(-250,96)]
    FX_=1290.;x=FX_+(KF(t,[(0,0.),(28,0.),(36,-46.,'io'),(80,-46.)]) if not go else 40-5.6*max(0,t-3));y=606.+(5*sin(t*.9) if go else 0);lk=KF(t,[(0,0.),(8,0.),(13,-.55,'io'),(20,-.55),(25,.55,'io'),(29,.55),(33,0.,'io')]) if not go else .22*sin(t*.9)
    up=0.;sqz=1.;sd=.25+.9*max(0,-br)*.4;RO=pi/2+lk*.5
    if go:                                                       # courage goes away again, on two hops. And comes back
        from jump import step as S_
        x=S_(t,[(0,1150.),(6,1196.),(8,1240.),(12,1300.),(14,1350.),(22,1350.),(24,1290.),(26,1236.)]);y=S_(t,[(0,606.),(6,600.),(8,606.),(12,612.),(14,606.),(24,602.),(26,606.)])
        up=S_(t,[(0,0.),(6,1.),(8,0.),(12,1.),(14,0.),(24,1.),(26,0.)]);sqz=S_(t,[(0,1.),(4,.92),(6,1.12),(8,.90),(10,1.),(12,1.12),(14,.86),(16,.95),(18,.97),(22,.92),(24,1.12),(26,.94)])
        RO=S_(t,[(0,pi/2),(2,pi/2+.35),(4,0.),(6,-pi/2),(20,-pi/2+.5),(22,pi/2)]);sd=S_(t,[(0,.2),(2,.9),(4,.5),(6,0.),(8,1.1),(10,.4),(12,0.),(14,1.4),(16,1.2),(20,.9),(22,.0),(24,-.2),(26,.8)]);sw=0.;lk=0.
    # shadows, away from the window
    c.save();c.translate(64,86);T,H=hood(None);c.drawPath(topath(cr(T(H),True,8)),fillp(SD,.55));c.drawRect(skia.Rect(-600,HY-120,HX-250,HY+120),fillp(SD,.55));c.restore()
    with shade_(c,x+16+26*up,y+34+44*up,-1.75,.42,SD,.60): fluff(c,0,0,1.02*(1. if not go else 2-sqz),5.,-1 if RO>0 or not go else 1,seed=1,btn=0,hide='ck',sx=.58,turn=1.,earN=(-.55-3*sw,.6,1.),earF=(.36-3*sw,.5,1.),hN=(-76,-40,'rest',.2),hF=(90,-42,'rest',-.1),eN=.8,eF=-.8)
    with nlayer(c):
        P=Pen(c,7.,None,1)
        # the hose, and a bit of what it hangs on
        P.tube([(HX-900,HY-40),(HX-620,HY+30),(HX-430,HY+18),(HX-280,HY)],(150,150,146,146),RU);[P.line([(HX-820+i*62,HY-96+20*sin(i*.6)+i*3),(HX-800+i*62,HY-20+20*sin(i*.6)+i*3),(HX-822+i*62,HY+66+20*sin(i*.6)+i*2)],6.,(.15,.15),RUL) for i in range(9)]
        T,H=hood(P)
        for i in range(9):                                       # tips of teeth, all round the front
            a=-1.05+i*2.1/8;r=(334*cos(a)*.86+66,206*sin(a)*1.02);q=lambda u,v:(r[0]+cos(a)*u-sin(a)*v,r[1]+sin(a)*u+cos(a)*v);P.shape(T([(*q(-30,-19),0),(*q(-30,19),0),(*q(38+4*(i%2),0),0)]),CR_:='#EBDDBE',5.)
        P.shape(T([(u*1.035+4,v*1.03) for u,v in H]),GUD,6.);X=P.shape(T(H),EN);P.clip(X,lambda:P.fill(T([(-300,120),(-60,150),(150,140),(290,70),(400,40),(400,300),(-300,300)]),END))
        for sg in(-1,1): P.shape(T(ellp(60,sg*88,84 if sg<0 else 74,82 if sg<0 else 72,20)),GU);P.shape(T(ellp(60,sg*88,70 if sg<0 else 61,68 if sg<0 else 59,20)),EN);P.line(T([(88 if sg<0 else 82,sg*88-52),(108 if sg<0 else 100,sg*88),(88 if sg<0 else 82,sg*88+52)]),6.,(.3,.3))
        [P.line(T(L),6.,(.2,.4)) for L in([(188,-80),(214,-40),(216,4)],[(226,-66),(248,-30),(250,10)],[(-150,-120),(-100,-134),(-50,-128)],[(-160,110),(-108,126),(-54,122)],[(186,40),(200,72),(196,104)])]
        fluff_top(c,x,y,5.4,64*(1. if not go else 2-sqz),72*sqz,sd,RO,s=1.02*(1+.09*up),sw=sw*1.6)
        if go and t in(8,9,14,15,26,27): [c.drawPath(circle(x+88*cos(a_),y+92*sin(a_),13,12),fillp('#A9A6BE',.8)) for a_ in np.linspace(.3,2*pi+.3,8)[:-1]]
    for i in range(30): xx=2200*hs(i,11)-140+18*sin(t*.05+i);yy=1300*hs(i,12)-100+12*cos(t*.04+i);r=2.6+4*hs(i,13)**2;c.drawPath(circle(xx,yy,r,r*.8),fillp('#C9C4DC',.5))
    for k in range(3):                                           # his breath moves the lint on the floor
        u=((t*.9-k*16)%48)/48.;xx=HX+470+190*u;c.drawPath(ribbon([(xx,HY-70+140*v+10*sin(v*9+k)) for v in np.linspace(0,1,8)],[1,3,5,6,6,5,3,1],3),fillp('#C9D3EA',.38*sin(pi*u)))
    c.restore();nvig(c,.8);return fr.arr()
def waiting(t):
    """from between the teeth: he sits out there with his thread, taps his foot. On the tongue the hook passes a toothbrush"""
    from fishing import brushy,line_
    fr=Frame('#000000');c=fr.c;z=1.03+.0014*t;c.translate(960,540);c.scale(z,z);c.translate(-965,-560);S_=1.16;FX_,FY_=1330.,930.;got=t>=17;p=ez('io',(t-18)/7.)
    hx=KF(t,[(0,560.),(4,560.),(9,690.,'io'),(12,690.),(17,770.,'io'),(20,764.),(30,900.,'in')]);hy=ty(hx)-22-26*p;tap=max(0,sin(t*.95));H=(-58-4*p,-104-26*p)
    def out():
        c.drawPath(topath(np.array([(560,880),(1990,850),(1990,1240),(560,1240)])),fillp('#5F6E8B'));b=dict(sx=.72,sy=.96,stance=0.,turn=KF(t,[(0,.15),(5,.15),(9,-.55,'io'),(14,-.55),(18,.0,'io')]),nod=-.12 if t<17 else .1,look=KF(t,[(0,(0.,.1)),(5,(.2,.1)),(9,(-.7,-.1)),(14,(-.7,-.1)),(18,(0.,.35)),(60,(0.,.35))]),eye=(1.,1.) if t<17 else (1.2,1.2),lid=(.34,.34) if t<16 else (0,0),mouth='flat' if t<17 else 'o' if t<21 else 'grit',m=.5,fN=(-42,0,0.),fF=(42,-2,-.42*tap*(t<16)),earN=(-.5,.7,1.) if t<17 else (-.12,-.1,1.12),earF=(.4,.6,1.) if t<17 else (.12,.1,1.12),hN=(H[0],H[1],'fist',.3),hF=(H[0]+64,H[1]+34-10*p,'fist',2.6),eN=.9,eF=-.7,over='F',lean=.0)
        c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#A6AFCE','#05060E')));shadow(c,FX_,FY_+2,110,12,'#0C0B14',.4);fluff(c,FX_,FY_,S_,5.4,1,seed=1,**{**dict(btn=0,hide='ck',thread=t*.09),**b});c.restore()
    behindteeth(c,t,0,1.02+.05*sin(t*.1),(0.,0.),out);from escape import tongueduck;tongueduck(c)
    bx=830+150*max(0,p) if got else 830.;c.drawPath(topath(cr(ellp(bx+30,ty(bx)+20,190,15),True)),fillp('#5E1826',.55));brushy(c,bx+190,ty(bx+100)-2-24*p,-1.62+.04*sin(t*1.46)*(got),1.25,5.)
    h=(FX_+H[0]*S_,FY_+H[1]*S_);sag=90*(1-p) if got else 96;line_(c,[h,((h[0]+hx)/2,(h[1]+hy)/2+sag),(hx+4,hy-20)],4.2);hook(c,hx,hy+4,.25,1.6,5.);vigh(c,.72);return fr.arr()
SHOTS=[('lampclose',64),('together',48),('waiting',26)]
