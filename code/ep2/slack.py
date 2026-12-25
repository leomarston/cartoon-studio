"""Episode 2, "The Cord". Scenes T and U: knock, knock, and slack (beats 23, 24). By B. Acted, not cycled. python3 slack.py t1:0-24 ... -> /tmp/acts_t1.jpg
U5 is the hinge of the film: a small hand that holds on too long"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from knot2 import *
from slipfront import toe
def t1(v):
    """v 0..30. The shoes stop. One toe taps him. Tock"""
    cam3=Cam((900,60,-1500),(1300,300,-700),1010,-2);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));q=hum(v,3.);d=(1.,.5,-.3,.1)[(v-12)//2] if 12<=v<20 else 0.;X,Y=1290.,980.
    c.drawPath(topath(ellp(X,Y+14,440,40,26)),fillp('#3A1D14',.5))
    knotball(c,X+q+26*d,Y+6,2.55,v,(0.,.1) if v<12 else (-.9,-.2) if v<22 else (.0,-.9),(.5,.5) if v<12 else (.95,.95),.75 if v<12 else .5,wheels=(0,0,0,0),sq=1-.10*d,w=8.)
    x=step(v,[(0,420.),(6,400.),(10,380.),(12,556.),(14,500.),(18,430.),(20,420.)]);a=step(v,[(0,0.),(6,-.10),(10,-.16),(12,.04),(14,0.)]);c.save();c.translate(x-330,Y+20);c.rotate(math.degrees(a));HU.foot(c,0,0,1.75,0.,(-60,-1500),8.,0.,1.,0.) if False else None;c.restore()
    c.save();c.translate(x,Y+20);c.scale(1.7,1.7);c.rotate(math.degrees(a));HU.slippers(c,-250,0,1.,w=5.);c.restore()
    if 12<=v<16: hits(c,X-400,Y-250,40,120,(-2.8,-2.2,-1.6,1.9,2.5),13)
    vignette(c,WARM,.6);return fr.arr()
def fist_(c,x,y,s,w=8.,bent=1.):
    """his hand from above, one finger bent: that's how one knocks"""
    HU.handdown(c,x,y,s,.92,1.,w=w,ring=1.,tilt=.18)
def t2(v):
    """v 0..36. The hand comes from above. Knock, knock. Two. That isn't our knock"""
    cam3=Cam((900,420,-1500),(1300,330,-700),1010,0);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));q=hum(v,3.);K=(12,20);d=max([0]+[(1.,.5,-.2)[(v-a)//2] for a in K if 0<=v-a<6]);X,Y=960.,1130.
    c.drawPath(topath(ellp(X,Y-4,420,40,26)),fillp('#3A1D14',.5));kb=.86 if d>.5 else 1.
    knotball(c,X+q,Y,2.5,v,(-.35,-.95),(1.,1.) if d<.5 else (.2,.2),.5,wheels=(0,0,0,0),sq=1-.09*d,w=8.,bagk=kb)
    hy=step(v,[(0,-420.),(4,-120.),(6,40.),(8,90.),(10,60.),(12,306.),(14,250.),(16,96.),(18,60.),(20,306.),(22,250.),(24,120.),(30,110.)]);HU.handdown(c,X-190,hy,1.75,.95,1.,w=8.,ring=1.,tilt=.12)
    for a in K:
        if a<=v<a+4: hits(c,X-200,330,60,150,(-2.9,-2.5,-.6,-.2,.2,2.9),13)
    vignette(c,WARM,.55);return fr.arr()
def eyed(c,x,y,r,look,w=5.,sc=1.):
    P=Pen(c,w)
    for sg in(-1,1): P.shape(ell(x+sg*r*1.05,y,r,r*1.15*sc,n=14),'#FBF6EA');P.fill(ell(x+sg*r*1.05+look[0]*r*.45,y+look[1]*r*.5,r*.42,r*.5,n=10),INK)
def bag_(v,Z=1.,ctr=(960,540),rot=0.):
    """v 0..96. Inside. Dark, a line of light in the seam. Everybody is in here, pressed together: comb, key, stamp, two dominoes, the marble, the tooth on top, a sock, twelve crumbs, a fly, a flower, and one with eight shoes. The wall dents in. Knock. Knock. Nobody says anything. The domino leans"""
    fr=Frame('#3A1822');c=fr.c;W=9. if Z==1. else 11.5/Z;c.save();c.translate(960,540);c.rotate(rot);c.scale(Z,Z);c.translate(-ctr[0],-ctr[1]);P=Pen(c,W);K=(8,16);d=max([0]+[(1.,.45,.0,-.15)[(v-a)//2] for a in K if 0<=v-a<8]);j=lambda i:(-(26+14*hs(i,3))*(1. if any(a+2<=v<a+4 for a in K) else .4 if any(a+4<=v<a+6 for a in K) else 0.))
    # the bag from inside: folds, warm red, very near
    for i in range(12): c.drawPath(topath(cr([(-60+i*180,-20),(-10+i*180+40*sin(i),360),(-70+i*180+30*sin(i*2.),760),(-30+i*180,1100),(60+i*180,1100),(70+i*180,760),(80+i*180,360),(70+i*180,-20)],True,6)),fillp(('#6A2A36','#54202C')[i%2]))
    c.drawPath(topath(np.array([(1130,-20),(1190,-20),(900,1100),(560,1100)],float)),fillp('#F2C98A',.17));X=cr([(1160,-20),(1146,200),(1170,420),(1150,560)],False);P.stroke(X,22.,False,(.1,.4),col='#F2C98A');[P.stroke(np.array([(1130.,40.+i*90),(1194.,60.+i*90)]),7.,False,(.1,.1),col='#1A0A10') for i in range(6)]
    # the dent: from up on the left
    if d>0: D=P.shape([(300,-60,0),(360,120*d),(470,250*d),(560,300*d),(650,250*d),(740,110*d),(800,-60,0)],'#6C2A31');P.line([(430,120*d),(550,210*d),(660,120*d)],7.,(.3,.3),'#8F3B3F');hits(c,560,300*d+20,40,110,(.6,1.2,1.9,2.5),12)
    LK=(0.,-1.) if v<30 else None;lean=step(v,[(0,0.),(28,.05),(32,.10),(38,.18),(44,.30),(48,.44),(50,.52),(54,.50)]);l2=step(v,[(0,0.),(50,.05),(54,.12),(60,.20),(64,.26),(66,.22)]);see=lambda x,y:(LK if LK else ((lambda a,b:(a/(math.hypot(a,b)+1),b/(math.hypot(a,b)+1)))(1190+lean*300-x,560-y)))
    big=lambda k,x,y,a,s:(c.save(),c.translate(x,y+j(int(x))),c.rotate(math.degrees(a)),thing(c,k,0,0,0.,s,W*.9),c.restore())
    big('comb',420,905,-.22,5.4);big('key',760,960,.12,4.6);big('stamp',560,690,.16,4.4)
    # the sock. It lies over everything like somebody on a sofa
    y0=j(5);P.shape([(150,520+y0,0),(270,486+y0,0),(330,700+y0),(470,790+y0),(480,880+y0),(330,890+y0),(210,800+y0)],'#8FA0BE');P.shape([(140,524+y0,0),(276,484+y0,0),(286,540+y0,0),(160,580+y0,0)],'#EFE7DA')
    # the crumbs: all twelve in one row, one behind the other's back
    for i in range(12):
        x=690+(i%6)*92+(46 if i>5 else 0);y=(830 if i<6 else 762)+j(i+20);lk=see(x,y);crumb_(c,x,y,1.45,i,1.,lk,1.,5.,1.)
    big('marble',1640,900,0.,4.6);big('tooth',1500,640,-.12,4.2);flower(c,1010,690+j(7),1.9,.4,.8,'#D9695C')
    # the fly, on its back, delighted
    c.save();c.translate(1330,950+j(8));P=Pen(c,7.);P.shape(ell(0,0,70,40,n=16),'#2F3440');P.shape(ell(-76,-6,34,32,n=14),'#3C4250');P.shape([(20,10),(90,30),(160,10),(110,-14)],'#CFE0E6');[P.shape(ell(-88+g*22,-12,15,16,n=12),'#B4574E') for g in(0,1)];c.restore()
    # two dominoes, upright, far too near each other
    for i,(x,y,a) in enumerate(((1190,790,lean),(1420,800,l2))):
        c.save();c.translate(x,y+j(30+i));c.rotate(math.degrees(a));P=Pen(c,W);P.shape([(-66,-280,0),(66,-280,0),(66,0,0),(-66,0,0)],'#E9DFC8');P.line([(-50,-140),(50,-140)],6.,(0,0));[P.fill(ell(a_*30,b_,11,11,n=10),INK) for a_,b_ in((-1,-230),(1,-190),(0,-210),(-1,-90),(1,-90),(-1,-46),(1,-46))];c.restore()
    if 50<=v<54: hits(c,1360,560,20,70,(-2.4,-1.57,-.8),10)
    # the one with eight shoes, under the ceiling. One leg is long enough
    sx,sy=1640,300+j(9)*.6;lk=(-.9,.8) if v>=30 else (-.8,-.6);P=Pen(c,W);reach=step(v,[(0,0.),(60,.3),(62,.7),(64,1.0)]);[P.stroke(cr([(sx+g*56,sy-10+i*16),(sx+g*(140+18*i),sy-100+52*i),(sx+g*(190+10*i),sy+6+54*i)],False),q_,False,(.0,.2),col=k_) for g in(-1,1) for i in range(4) if not(g<0 and i==2 and reach) for q_,k_ in((17.,INK),(8.,'#75688E'))]
    if reach: tx,ty=1500+l2*290-(1-reach)*0,560.;[P.stroke(cr([(sx-56,sy+22),(sx-170,sy+20),(sx-150+(tx-sx+150)*reach,sy+120+(ty-sy-120)*reach)],False),q_,False,col=k_) for q_,k_ in((17.,INK),(8.,'#75688E'))];P.shape(ell(sx-150+(tx-sx+150)*reach,sy+120+(ty-sy-120)*reach,22,14,n=10),'#B4574E')
    P.shape(ell(sx,sy,94,86,n=22),'#544B6B');eyed(c,sx,sy-12,32,lk,8.);P.line([(sx-20,sy+44),(sx,sy+40),(sx+20,sy+44)],6.,(.2,.2),'#9A90A6')
    if v>=66 and v<70: hits(c,1500,560,30,74,(-2.,-1.2,.2),9)
    c.restore();c.drawRect(skia.Rect(-10,-10,1930,1100),fillp('#120610',.02));vignette(c,WARM,.72);return fr.arr()
def t3(v):
    """v 0..46. All of it, see bag_"""
    return bag_(v)
def t3b(v):
    """v 0..50. Near. One domino on the other, the other on the tooth, the tooth on the marble. Eight shoes are quicker"""
    return bag_(v+46,1.72,(1372,548),-4.)
def t4(v):
    """v 0..30. The hand. It turns round: well then. The ring scratches the wrist"""
    cam3=Cam((900,420,-1500),(1300,330,-700),1010,0);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));X,Y=1120.,1130.;q=hum(v,3.);c.drawPath(topath(ellp(X,Y-4,420,40,26)),fillp('#3A1D14',.5));knotball(c,X+q,Y,2.5,v,(-.75,-.75) if v<20 else (-.6,-.3),(1.,1.),.5,wheels=(0,0,0,0),w=8.)
    a=step(v,[(0,0),(6,1),(8,2),(10,3),(22,4),(24,5),(26,6)]);y=(110.,60.,150.,130.,40.,-160.,-460.)[a]
    if a==0: HU.handdown(c,520,y,1.7,.95,1.,w=8.,ring=1.,tilt=.12)
    elif a in(1,): HU.handdown(c,520,y,1.7,.4,1.,w=8.,ring=1.,tilt=.5)
    else: c.save();c.translate(560,y+300);c.rotate((62,54,50,30,10)[min(4,a-2)]);HU.rub(c,0,0,1.75,0.,8.);c.restore()
    vignette(c,WARM,.55);return fr.arr()
def t5(v):
    """v 0..52. From the floor, along the shoes. They turn on the spot. Shff. Shff. And leave the only thing he has ever left there: a grey patch"""
    cam3=Cam((1700,46,-1500),(-1100,240,-1340),1050,0);fr,c=low3(cam3)
    if v>=22: P=Pen(c,7.);k=1.;c.drawPath(topath(np.array([(700+260*cos(a)*(1+.08*sin(5*a)),830+46*sin(a)*(1+.1*sin(4*a))) for a in np.linspace(0,2*pi,40)])),fillp('#8C837C',.85));[P.line([(x,y),(x+50,y+5)],6.,(.2,.3),'#6E665F') for x,y in((520,820),(640,850),(760,816),(860,842))]
    if v<8: toe(c,560,800,1.02);toe(c,850,830,1.14)
    elif v<14: toe(c,540,800,1.02,30. if v<11 else 0.);toe(c,850,830,1.14)
    elif v<22: x=(850,830,800,790)[(v-14)//2];heel_(c,560,806,.90,0.,0.,w=8.);toe(c,850,830,1.14,34. if v<18 else 0.)
    elif v<50:                                                   # and away, two steps, smaller
        u=v-22;n=u//10;f=(u%10)//2;S=(1.,.72,.50)[min(2,n)];Yg=(816.,738.,690.)[min(2,n)];mv=n%2
        for i,x in enumerate((-170,170)): a=(0.,.5,.9,.5,0.)[f] if i==mv else 0.;h=(0.,30.,60.,30.,0.)[f]*S if i==mv else 0.;heel_(c,700+40*n+x*S,Yg-(8 if i else 0),S*.95,a,h,w=max(5.,8.*S),flip=1 if i else -1)
    # what is lying here in front, near: his rivet. It stayed
    P=Pen(c,9.);P.shape(ell(1240,1000,60,30,n=18),'#6E697C');P.shape(ell(1240,986,60,30,n=18),'#8E899C');P.line([(1206,982),(1274,990)],9.,(0,0))
    for a in(11,18):
        if a<=v<a+7: [puffy(c,(540,850)[a>12]+g*(250+14*(v-a)),820,38,(v-a)/7.,i) for i,g in enumerate((-1,1))]
    vignette(c,WARM,.6);return fr.arr()
def t6(v):
    """v 0..32. Far. He's round, and he's alone, and he hums"""
    cam3=Cam((1500,900,-3300),(-300,170,-700),1000,0);fr,c=low3(cam3,rug=True,things=(('lamp',160,-260,1.1),('closet',-1150,-240,1.25)));p=cam3.p(-300,0,-1300);k=cam3.k(-300,0,-1300);P=Pen(c,5.);j=hum(v,2.);L=[(-60,p[1]-120+j),(p[0]-120,p[1]-36-j)];P.stroke(np.array(L),13.,False);P.stroke(np.array(L),6.,False,col='#4B4757')
    c.drawPath(topath(ellp(p[0]+10,p[1]+4,190*k*1.25,24*k*1.25,20)),fillp('#3A1D14',.5));knotball(c,p[0]+hum(v,2.),p[1],k*1.35,v,(-.6,0.) if v<14 else (.6,0.) if v<22 else (0.,.0),(.7,.7),.7,wheels=(0,0,0,0),w=5.);vignette(c,WARM,.5);return fr.arr()
def u1(v):
    """v 0..70. The cord, quite near. A line. Dust dances on it. Nothing. Snap. The hum sits down. One loop, one more, lazy. One stays standing, as if it was thinking. And tips over"""
    fr=Frame('#5F7180');c=fr.c;[c.drawRect(skia.Rect(i*260-60,-10,i*260+70,560),fillp('#6A7D8C')) for i in range(9)];c.drawRect(skia.Rect(-10,540,1930,1090),fillp('#9A6440'));c.drawRect(skia.Rect(-10,460,1930,546),fillp('#4F6070'));Pen(c,8.).stroke(np.array([(-10.,546.),(1930.,546.)]),8.,False)
    for i in range(9): c.drawPath(topath(np.array([(960+(i-4)*250,550),(966+(i-4)*250,550),(966+(i-4)*560,1090),(956+(i-4)*560,1090)],float)),fillp('#6B4028'))
    c.drawPath(topath(np.array([(300,550),(900,550),(700,1090),(-160,1090)],float)),fillp('#DDA45C',.55));P=Pen(c,9.,None,1);SN=18
    def cab(M): M=np.array(M);c.drawPath(topath(np.vstack([M+np.array([14,16]),(M+np.array([14,40]))[::-1]])),fillp('#3A1D14',.35));P.stroke(M,40.,False);P.stroke(M,25.,False,col='#4B4757');P.stroke(M-np.array([0,6]),5.,False,col='#6E697C')
    if v<SN:
        j=(7,-7)[(v//2)%2];y=lambda x:700+.02*(x-960)+j*sin((x+60)/2040.*pi);cab([(x,y(x)) for x in np.linspace(-60,1980,40)]);[lintbit(c,200+i*230,y(200+i*230)-44-(26 if (v//2+i)%2 else 6),13+6*hs(i,3),i+v*.3,4.,i) for i in range(8)]
        if v>=SN-2: [dash(c,-20+60*i,640+30*i,160+60*i,650+30*i,10,'#FFF1D0',.9) for i in range(3)]
    else:
        u=v-SN;sag=step(u,[(0,30.),(2,120.),(4,190.),(6,176.)]);R3=(step(u,[(0,0),(6,30),(8,110),(10,150),(12,140)]),step(u,[(0,0),(14,36),(16,120),(18,168),(20,156)]),step(u,[(0,0),(20,50),(22,130),(24,150)]));Y0=700+sag
        L=[(-60,Y0-50)]
        for i,(cx,r) in enumerate(zip((430,900,1420),R3)):
            if i==2 and r: 
                st=step(u,[(20,1.),(38,.96),(42,.86),(44,.5),(46,.16),(48,.30),(50,.22)]);tilt=step(u,[(20,.0),(30,.08),(38,.18),(42,.5),(44,1.),(46,1.)]);L.append((cx-r*1.2,Y0+4));L+=[(cx+r*1.05*sin(a)+(-cos(a)+1)*r*.6*tilt*(1 if st>.4 else .5),Y0-r*1.25*st+r*1.25*st*cos(a)) for a in np.linspace(-.25,2*pi+.25,17)];L.append((cx+r*1.2,Y0+2))
            elif r: L.append((cx-r*1.6,Y0+4));L+=[(cx+r*1.25*sin(a),Y0-.42*r+.42*r*cos(a)) for a in np.linspace(-.25,2*pi+.25,13)];L.append((cx+r*1.6,Y0+2))
            else: L.append((cx,Y0+8))
        L.append((1990,Y0-40));cab(cr(L,False,8))
        for i in range(8): z=min(1.,u/14.);lintbit(c,200+i*230+20*sin(i),660-60*sin(min(1.,z*1.4)*pi)+230*z*z+20*(i%3),13+6*hs(i,3),i,4.,i)
        if 44+0<=u<50: [puffy(c,1420+g*170,Y0+20,36,(u-44)/6.,i) for i,g in enumerate((-1,1))]
    vignette(c,WARM,.55);return fr.arr()
def u2(v):
    """v 0..64. Mouth and hose let go of each other: plopp. Everything goes out of him that isn't a thing: air. A very long one. He gets his size back, in the wrong order: one lamp, the bag, the neck, the other lamp"""
    cam3=Cam((1300,120,-1700),(-300,330,-1000),1010,3);fr,c=low3(cam3);X,Y=960.,950.;c.drawPath(topath(ellp(X,Y+12,420,40,26)),fillp('#3A1D14',.5))
    if v<10: sq=step(v,[(0,1.),(4,1.06),(6,1.12),(8,1.2)]);knotball(c,X+hum(v,5.),Y+4,2.2,v,(0.,.3),(.4,.4) if v<6 else (.05,.05),.6,wheels=(0,0,0,0),sq=sq,w=8.)
    else:
        u=v-10;r1=step(u,[(0,.62),(12,1.5),(14,1.22),(16,1.28),(48,1.06),(50,1.)]);r2=step(u,[(0,.60),(40,1.55),(42,1.25),(46,1.04),(50,1.)]);pf=step(u,[(0,-.9),(2,.5),(4,.1),(10,-.4),(18,-.2),(30,0.),(34,.12),(36,0.)]);sq=step(u,[(0,1.3),(2,.7),(4,.9),(6,.82),(20,.86),(24,1.12),(26,.98),(30,1.02),(34,1.)])
        S=step(u,[(0,.92),(20,1.02),(24,1.22),(26,1.16),(30,1.28)]);op=step(u,[(0,.9),(2,.55),(4,.30),(18,.24),(24,.12),(30,-.2)]);shk_=hum(v,6.) if u<22 else 0
        if u>=20:                                                # the bag comes back like a balloon
            P=Pen(c,9.);k=step(u,[(20,.6),(22,1.2),(24,1.0),(26,1.06)]);P.shape([(X-60*k,Y-560*S),(X-240*k,Y-640*S*k**.3),(X-300*k,Y-900*S*k**.5),(X-120*k,Y-1040*S*k**.5),(X+120*k,Y-1040*S*k**.5),(X+300*k,Y-900*S*k**.5),(X+230*k,Y-640*S*k**.3),(X+60*k,Y-560*S)],'#8F3B3F') if False else None
        if u>=28: tube_(c,[(X-40,Y-20),(X-330,Y-60),(X-420,Y-260),(X-300,Y-330)],96,8.,40.) if False else None
        face(c,X+shk_,Y+20,S,op,((1. if u>=12 else .4,(0.,.1),.7 if u>=12 else .4),(1. if u>=40 else .4,(0.,.1),.7 if u>=40 else .4)),puff=pf,squash=sq,rr=(r1,r2))
        if u<22: [(lambda a,k:dash(c,X+cos(a)*150*k,Y-230+sin(a)*90*k,X+cos(a)*(320+90*k),Y-230+sin(a)*(200+60*k),14,'#F6EFE4',.85))(-.2+.42*i+(.1 if (v//2)%2 else 0),1.+.8*((v*3+i*5)%9)/9.) for i in range(9)]
        if u<18: [puffy(c,X+g*(260+30*(u%9)+60*i),Y-60-40*i,60+16*i,((u+i*3)%9)/9.,i,w=6.) for i,g in enumerate((-1,1,-1,1))]
        if u in(0,1,2,3): hits(c,X,Y-240,330,520,np.linspace(.2,2*pi+.2,13)[:-1],16)
        for T,(xx,yy) in((12,(X-190,Y-620)),(24,(X,Y-560)),(40,(X+190,Y-620))):
            if T<=u<T+4: hits(c,xx,yy,190,270,(-2.5,-2.,-1.2,-.6),12)
    vignette(c,WARM,.6);return fr.arr()
def u3(v):
    """v 0..76. The pupils spin like at the fair. They stand. One looks at the big one, one at the small one. He's back! He's glad. Then he sees the floor"""
    fr=Frame('#4E6270');c=fr.c;lampset(c,None,None,0.);c.restore()
    if v<18: a=v*.9;pa=(.42*cos(a),.42*sin(a),1.,.8);pb=(.42*cos(-a*1.2+1),.42*sin(-a*1.2+1),1.,.8);o1=o2=1.;lo=0.
    else:
        pa=step(v,[(18,(-.5,.30,1.,.8)),(28,(-.5,.32,1.,.95)),(44,(0.,.52,1.,.7)),(50,(.40,.52,1.,.62)),(56,(-.40,.54,1.,.62)),(62,(0.,.56,1.,.50))]);pb=step(v,[(18,(.5,.38,1.,.8)),(28,(.5,.38,1.,.95)),(44,(0.,.52,1.,.7)),(50,(.40,.52,1.,.62)),(56,(-.40,.54,1.,.62)),(62,(0.,.56,1.,.50))]);o1=o2=step(v,[(18,1.),(24,.05),(26,1.),(62,.92),(66,.82),(70,.74)]);lo=step(v,[(18,0.),(28,.08),(30,.13),(44,.06),(46,0.)])
    lamps(c,[(610,470,300,o1,lo,[pa]),(1330,500,232,o2,lo,[pb])])
    for x,y,r in((610,470,300),(1330,500,232)):                  # in the glass, from 28: two whom he knows; from 44: boards, and nothing on them
        if 28<=v<44: inglass(c,x,y,r,lambda:(fl(c,-40,120,.80,1,4.,sh=False,turn=.2,eye=(1.,1.),mouth='flat'),mo(c,120,126,1.1,1,4.,sh=False,eye=(1.,1.))),120)
        if v>=46: inglass(c,x,y,r,lambda:[c.drawPath(topath(np.array([((i-4)*70-3,60),((i-4)*70+3,60),((i-4)*190+7,320),((i-4)*190-7,320)],float)),fillp('#6B4028',.9)) for i in range(9)],150)
    vignette(c,WARM,.55);return fr.arr()
def u4(v):
    """v 0..56. From the corner of the ceiling, very far. A perfect room. He is in the middle of it. This is where the music isn't"""
    cam3=Cam((2300,1750,-3900),(150,60,-900),1000,0);fr,c=low3(cam3,rug=True,things=(('lamp',160,-260,1.1),('closet',-1150,-240,1.25),('pot',2420,-340,1.)))
    with plane(c,floorp(cam3)):
        for i in range(12): c.drawPath(topath(np.array([(-2400+i*420,250),(-2230+i*420,250),(-1900+i*420,3400),(-2070+i*420,3400)],float)),fillp('#FFF1D0',.17))
    p=cam3.p(-160,0,-1250);k=cam3.k(-160,0,-1250);hd_=step(v,[(0,0.),(22,-14.),(26,0.),(34,16.)]);c.drawPath(topath(ellp(p[0]+20,p[1]+4,330*k,46*k,24)),fillp('#3A1D14',.45))
    c.save();c.translate(p[0],p[1]);c.scale(k*1.25,k*1.25);mon(c,0,0,1.18,1,0,w=5./k/1.25,**{'hd':'34','hx':196+hd_,'hy':-160 if v<40 else -130,'hr':.10 if v<40 else .22,'jaw':.0,'bag':.9,'pole':-.05,'look':(.3,.6),'lid':(.2,.2) if v<40 else (.45,.45),'lida':(.15,-.15),'tail':[(-430,-440),(-560,-330),(-700,-60),(-1000,-10),(-1500,-20),(-2300,-30)]});c.restore()
    for X,Z,kind in((1720,-1150,0),(1430,-1230,1)):
        q=cam3.p(X,0,Z);kk=cam3.k(X,0,Z);c.save();c.translate(q[0],q[1]);(fl(c,0,0,1.15*kk,-1,3.4,turn=.9,look=(.9,0.),mouth='flat') if kind==0 else mo(c,0,0,1.3*kk,-1,3.2,look=(.8,0.)));c.restore()
    vignette(c,WARM,.45);return fr.arr()
def u5(v):
    """v 0..96. Near, the two. The small one takes a step towards him. A hand holds it by the tuft. He isn't looking at his hand. He didn't want to do that"""
    cam3=Cam((700,110,-2100),(1700,330,-700),1180,-1);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));X,Y,S=1180.,1090.,2.9;w=8.5
    b=step(v,[(0,dict(turn=-.6,look=(-.9,-.15),eye=(1.05,1.05),earN=(-.5,.4,1.),earF=(.3,.4,1.))),(20,dict(turn=-.6,look=(-.9,-.15),eye=(1.15,1.15),pup=.8,earN=(-.25,.2,1.08),earF=(.15,.2,1.08))),(46,dict(turn=-.6,look=(-.9,-.15),eye=(1.1,1.1),pup=.8,earN=(-.4,.4,1.04),earF=(.2,.3,1.04))),(56,dict(turn=-.35,look=(-.7,.75),eye=(1.1,1.1),pup=.8,earN=(-.6,.6,1.),earF=(.3,.5,1.))),(72,dict(turn=-.35,look=(-.7,.80),eye=(1.2,1.2),pup=.6,earN=(-1.0,.9,1.),earF=(.8,.9,1.)))])
    c.drawPath(topath(ellp(X+16,Y-6,300,26,24)),fillp('#3A1D14',.45));bl_=v in(38,39,64,65)
    # the small one: goes; is held; looks up along the arm
    mx=step(v,[(0,790.),(8,740.),(10,700.),(12,694.),(20,640.),(22,596.),(24,612.),(26,604.)]);up=(16,30,10)[(v-8)//2] if 8<=v<14 else (18,20,0)[(v-20)//2] if 20<=v<26 else 0;held=v>=22
    hx,hy=mx+6,Y-70-2.6*150
    hold=held and v<88
    fl(c,X,Y,S,1,w,sh=False,**{**dict(stance=0.,mouth='flat',hF=(100,-34,'rest',-.2)),**b,'eye':(.05,.05) if bl_ else b['eye'],'hide':'N' if (hold or 14<=v) else '','hN':(-100,-34,'rest',.2)})
    c.drawPath(topath(ellp(mx+8,Y-4,150,16,20)),fillp('#3A1D14',.4));mo(c,mx,Y-up,3.2,-1,7.5,sh=False,eye=(1.,1.) if v not in(50,51) else (.05,.05),look=(.8,0.) if v<34 else (-.6,-.9) if v<74 else (.8,.0),tuft=(.1,.4,1.15) if not held else (.35,.0,1.30),lean=0. if not held else .10,fN=(-24,0) if held and v<34 else (-13,0),fF=(6,-6) if held and v<34 else (17,-1),hN=(-30,-20),hF=(32,-20))
    # the arm. Long before he knows it
    A=(X-78*S,Y-112*S);g=step(v,[(0,None),(14,.35),(18,.70),(20,.90),(22,1.),(88,1.)])
    if g is not None:
        B=(A[0]+(mx-8-A[0])*g,A[1]+(Y-3.2*128+74-A[1])*g+(-70 if g<1 else 0));P=Pen(c,w);P.tube([A,((A[0]+B[0])/2+10,(A[1]+B[1])/2+(60 if g<1 else 22)),B],(66,58,52),FU,ends=(False,False));op=v>=84
        hand(P,B[0]-4,B[1],pi+.05,'fist' if g>=1 and not op else 'open',1,3.0,FU)
        if v in(22,23,24): hits(c,B[0],B[1],70,130,(-2.4,-1.6,-.8),10)
    vignette(c,WARM,.6);return fr.arr()
SHOTS=[('t1',30),('t2',36),('t3',46),('t3b',50),('t4',30),('t5',52),('t6',32),('u1',70),('u2',64),('u3',76),('u4',56),('u5',96)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
