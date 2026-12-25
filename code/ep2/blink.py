"""Episode 2, "The Cord". Scene F, for one blink (beat 10). By B. Acted, not cycled. python3 blink.py f1:0-34 ... -> /tmp/acts_f1.jpg
The only scene in which the lamps have pupils although the cord is tight. It costs him everything"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from pull import *
from vrumm2 import GUL
def lampf(P,c,x,y,r,o,look,pup,low=0.):
    """one lamp of the face from the front. o 0..1 open"""
    P.shape(ell(x,y,r+14,r+14,n=22),GUL);X=P.shape(ell(x,y,r,r,n=22),EN)
    def ins():
        t=y-r+2*r*(1-o);b=y+r-2*r*low;P.fill([(x-r*1.2,t+r*.08,0),(x,t-r*.06),(x+r*1.2,t+r*.08,0),(x+r*1.2,b,0),(x,b-r*.3*(low>0)),(x-r*1.2,b,0)],'#F2C73E')
        P.fill(ell(x-r*.36,y-r*.40,r*.26,r*.22,n=12),'#FFE896')
        if pup: px,py=x+look[0]*r*.46,y+look[1]*r*.46;P.fill(ell(px,py,r*.25*pup,r*.35*pup,n=16),INK);pup>.4 and P.fill(ell(px-r*.07,py-r*.13*pup,r*.06,r*.08,n=10),'#FFF6D8')
        P.fill([(x-r*1.3,y-r*1.3,0),(x+r*1.3,y-r*1.3,0),(x+r*1.3,t+r*.08,0),(x,t-r*.06),(x-r*1.3,t+r*.08,0)],EN);o<.99 and P.line([(x-r*1.2,t+r*.08),(x,t-r*.06),(x+r*1.2,t+r*.08)],6.,(0,0))
    P.clip(X,ins);P.stroke(X,None,True)
def face(c,x,y,s,op=-.2,L=((1.,(0,0),1.),(1.,(0,0),1.)),puff=0.,squash=1.,rr=(1.,1.),rivet=0.,tilt=0.,g=0.,brow=0.):
    """him from the front. L: for each lamp (open, look, pupil). puff 0..1: what is in there wants to come out"""
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(s*(1+.10*puff),s*squash)
    hid=puff<-.02 or min(rr)<.97
    if hid:                                                # the lamps move together: the old ones must not stay where they were
        X=Pen(c,5.);Q=X.shape([(-20,-600,0),(-6,-640),(16,-610),(34,-646),(54,-600),(116,-520),(140,-400,0),(-140,-400,0),(-110,-500)],'#8F3B3F');c.save();c.clipRect(skia.Rect(-900,-436,900,900));puff<0 and c.scale(1+.075*puff,1.)
    mf_(c,0,op=op,lid=-.03,look=(0,0),sw=0.,pup=0.,bag=1.25+.35*puff,snarl=0.,sl=0.);hid and c.restore()
    if op<-.05: shut_(c,g)
    c.translate(0,-250);c.scale(.98,.98);P=Pen(c,5.4)
    if puff>.02:                                                 # cheeks. A machine hasn't got any. Now it has
        for sg in(-1,1):
            r=60+110*puff;X=P.shape(ell(sg*(236+44*puff),10-6*puff,r,r*.92,n=20),RU);P.clip(X,lambda:P.fill(ell(sg*(236+44*puff)-26,-16-6*puff,r*.62,r*.5,n=16),'#3E3848'));P.stroke(X,None,True);P.line([(sg*(236+44*puff-r*.4),20),(sg*(236+44*puff),34),(sg*(236+44*puff+r*.4),18)],4.,(.3,.3),RUL)
    if abs(puff)>.02 or hid:
        H=P.shape([(-304,-6),(-330-30*puff,-78),(-290-40*puff,-176-22*puff),(-160,-226-44*puff),(0,-240-56*puff),(160,-226-44*puff),(290+40*puff,-176-22*puff),(330+30*puff,-78),(304,-6),(230,-34),(120,-52),(0,-58),(-120,-52),(-230,-34)],EN);P.clip(H,lambda:P.fill([(-380,-44),(-230,-72),(0,-96),(230,-72),(380,-44),(380,30,0),(-380,30,0)],END));P.stroke(H,None,True);P.stroke(cr([(-326,-46),(-230,-72),(0,-96),(230,-72),(326,-46)],False),4.4,False,(.05,.05))
        [P.line([(sg*(150+30*i),-170-8*i),(sg*(176+30*i),-186-8*i),(sg*(204+30*i),-176-4*i)],4.6,(.4,.4)) for sg in(-1,1) for i in range(2)]
    for sg in(-1,1): ry=-8-(26*rivet);P.shape(ell(sg*(300+30*puff),ry,25,25,n=16),GUL);P.line([(sg*(300+30*puff)-10,ry-10+6*rivet),(sg*(300+30*puff)+10,ry+10-6*rivet)],4.6,(0,0));rivet>.1 and P.fill([(sg*(300+30*puff)-9,ry+24,0),(sg*(300+30*puff)+9,ry+24,0),(sg*(300+30*puff)+9,8,0),(sg*(300+30*puff)-9,8,0)],'#7B7486')
    for k,sd in enumerate((-1,1)):
        r=84*rr[k];X=sd*(104+22*puff+26*(rr[k]-1));Y=-292-52*puff-60*(rr[k]-1);P.shape([(X-28,Y+r-12),(X+28,Y+r-12),(X+40,-206-40*puff),(X-40,-206-40*puff)],GU);lampf(P,c,X,Y,r,*L[k])
        if brow: P.line([(X-r*.9,Y-r*1.30-14*sd*brow),(X,Y-r*1.42),(X+r*.9,Y-r*1.30+14*sd*brow)],7.,(.3,.3))
    c.restore()
def inmouth(c,j=1.,cam3=None):
    """what one sees when one is in there: his teeth from behind, and outside the day"""
    c.save();c.clipPath(topath(np.array([(0,0),(1920,0),(1920,1080),(0,1080)],float)));CD.maw(c,j);c.restore()
def outside():
    cam3=Cam((640,170,-2600),(1700,240,-700),900,4);return low3(cam3,things=(('lamp',900,-260,1.1),('pot',2620,-340,1.)))
def f0(v):
    """v 0..52. From in there. Two are coming. One of them doesn't fit through. The other one does, and stops right in front of us, in the air, as if somebody had asked it something"""
    fr,c=outside();HIT=8;j=1.12;sh=(14,-9,5,-2)[(v-HIT)//2] if HIT<=v<HIT+8 else 0
    F=step(v,[(0,(1240.,430.,.5,.5)),(2,(1180.,450.,.85,.1)),(4,(1220.,500.,1.4,-.3)),(6,(1290.,560.,2.1,-.1))]) if v<HIT else None
    M_=step(v,[(0,(900.,330.,.55,.0)),(2,(860.,360.,.95,.5)),(4,(800.,420.,1.7,1.2)),(6,(740.,520.,2.9,2.0)),(8,(640.,620.,4.2,2.8)),(10,(590.,660.,5.4,3.6)),(12,(570.,670.,6.0,4.4)),(14,(566.,670.,6.3,5.1)),(18,(566.,670.,6.4,5.6)),(22,(566.,670.,6.4,6.05)),(26,(566.,670.,6.4,2*pi))])
    if F: x,y,s,r=F;c.save();c.translate(x,y);c.rotate(math.degrees(r));fl(c,0,110*s,s,1,min(8.,4+2*s),sh=False,turn=0.,stance=0.,mouth='scream',m=1.,eye=(1.25,1.25),pup=.5,hN=(-150,-170,'open',-.4),hF=(150,-170,'open',.4),fN=(-90,-6,-.4),fF=(90,-6,.4),earN=(-.9,.6,1.1),earF=(.9,.6,1.1),hide='c');c.restore()
    else:                                                        # against the fence, flat, all four of them outside
        q=v-HIT;S=step(q,[(0,(1.36,.80)),(2,(1.22,.90)),(4,(1.28,.86)),(6,(1.26,.87))]);c.save();c.translate(1300,560+sh*.6);fl(c,0,250,2.55,1,8.5,sh=False,turn=0.,stance=0.,sx=S[0],sy=S[1],mouth='o' if q<18 else 'flat',m=.9,eye=(.05,.05) if q<6 else (1.2,1.2),pup=.7,look=(0.,0.) if q<18 else (-.9,.35),hN=(-176,-210,'open',-.4),hF=(176,-206,'open',.4),eN=-.3,eF=.3,fN=(-120,-20,-.6),fF=(120,-20,.6),earN=(-1.25,.4,1.1),earF=(1.25,.4,1.1),hide='c');c.restore()
    if v<14 or v>=30: pull_(c,(960,600),v,10,51,.9,(-60,1980,-40,1100),7.)
    c.save();c.translate(0,sh);inmouth(c,j);c.restore()
    if F is None:
        if HIT<=v<HIT+4: hits(c,1300,560,480,640,np.linspace(.2,2*pi+.2,9)[:-1],16)
    x,y,s,r=M_;y+=(6,-6)[(v//4)%2]*(v>=14);u=v-26
    c.save();c.translate(x,y);c.rotate(math.degrees(r));mo(c,0,56*s,s,1,min(11.,4+1.2*s),sh=False,eye=(1.1,1.1) if v not in(34,35) else (.05,.05),look=(0.,.0) if u<12 else (.0,-.55),tuft=(.5,.5,1.2) if v<26 else (.1,.4,1.15) if v<38 else (-.1,.0,1.35),hN=(-48,-40) if v<26 else (-34,-24),hF=(50,-40) if v<26 else (36,-24),fN=(-16,8),fF=(18,8));c.restore()
    vignette(c,WARM,.8);return fr.arr()
def lampbg2(c): lampbg(c)
def f1(v):
    """v 0..34. Two empty lamps. In both of them, quite small, somebody with a button. Two coins drop in, spin, stand. He's there"""
    fr=Frame('#4E6270');c=fr.c;j=hum(v,3.) if v<16 else 0;lampbg(c);c.save();c.translate(j,j*.4);P=Pen(c,12.,None,2);X=P.shape([(620,1100,0),(566,500),(700,200),(860,110),(1000,84),(1160,120),(1330,230),(1430,520),(1380,1100,0)],'#8F3B3F');P.fill([(1040,1140,0),(1180,700),(1140,200),(1330,240),(1450,700),(1400,1140,0)],'#6C2A31',.8,X);P.stroke(X,None,True);lampfoot(c)
    a=step(v,[(0,None),(14,(.0,-1.1,1.,1.)),(16,(.0,.55,1.,.95)),(18,(-.10,.22,1.,.8)),(20,(-.12,.28,.18,.8)),(22,(-.12,.28,.7,.8)),(24,(-.10,.30,1.,.62)),(28,(-.06,.32,1.,.46))]);b=step(v,[(0,None),(16,(.0,-1.1,1.,1.)),(18,(.0,.55,1.,.95)),(20,(-.10,.24,.4,.8)),(22,(-.12,.28,1.,.8)),(24,(-.10,.30,1.,.62)),(28,(-.06,.32,1.,.46))])
    lamps(c,[(610,470,300,1.,0.,[a] if a else None),(1330,500,232,1.,0.,[b] if b else None)])
    for x,y,r in((610,470,300),(1330,500,232)):                  # who is standing in there
        k=r/300.;c.save();c.clipPath(topath(np.array(ell(x,y,r*.96,r*.96,n=40),float)),doAntiAlias=True);c.saveLayerAlpha(None,150);mo(c,x+104*k,y+206*k,1.8*k,1,5.,sh=False,eye=(1.,1.),look=(0.,-.6),tuft=(.1,.4,1.2) if v<24 else (-.1,.1,1.35),hN=(-30,-20),hF=(32,-20));c.restore();c.restore()
    c.restore();v in(16,17,18,19) and hits(c,(610,1330)[v>=18],(470,500)[v>=18],330,400,(-2.4,-1.9,-1.2,-.7),14)
    vignette(c,WARM,.55);return fr.arr()
def f2(v):
    """v 0..60. Not this one. The jaw is pulled open, and he pulls it shut. A hand's width. It's pulled open again. Then he puts all of himself on top"""
    cam3=Cam((1500,130,-1500),(-1100,330,-1330),1050,-3);fr,c=low3(cam3);T=[(0,(1.05,0.)),(6,(1.0,0.)),(12,(.62,.02)),(14,(.50,.03)),(20,(.86,-.02)),(22,(.98,-.03)),(30,(.70,.02)),(34,(.52,.05)),(40,(.60,-.09)),(42,(.60,-.09)),(44,(.08,.20)),(46,(-.12,.26)),(48,(-.08,.14)),(50,(-.12,.18)),(52,(-.10,.16))]
    op,lean=step(v,T);pulling=12<=v<20 or 30<=v<40;q=(5,-5)[(v//2)%2]*(1. if pulling else .35);sq=step(v,[(0,1.),(12,1.05),(20,.96),(30,1.08),(40,1.18),(44,.80),(46,.72),(48,.84),(50,.80)])
    pp=step(v,[(0,.5),(6,.34),(40,.42),(44,.05),(48,.4)]);lk=step(v,[(0,(0.,.0)),(4,(0.,.95)),(44,(0.,.95)),(50,(0.,.9))]);o=step(v,[(0,1.),(12,.86),(20,1.),(30,.72),(40,1.),(44,.02),(48,.7)])
    x,y,s=960.,838.,1.36;c.drawPath(topath(ellp(x,y+96,420,44,30)),fillp('#3A1D14',.5))
    face(c,x+q,y+30,s,op,((o,lk,pp),(o*(.92 if pulling else 1.),lk,pp)),puff=0. if v<46 else .10,squash=sq,rivet=step(v,[(0,0.),(12,.3),(20,0.),(30,.6),(40,.1),(46,1.),(50,.7)]),tilt=(.8 if (v//2)%2 else -.8)*pulling,g=.0,brow=.0)
    if v<44 or v>=52: pull_(c,(960,700),v,(16 if op>.8 else 9) if v<44 else 0,61,1.,(-160,2080,-140,1240),8.)
    if op>.05:                                                   # and there it stands, on the tongue, and looks up
        yy=y+30+(-250+ (70+250*op)*.98*.80)*s*sq;mo(c,x+q,yy,1.75,1,6.,sh=False,eye=(1.05,1.05),look=(0.,-.9),tuft=(-.2,.2,1.3),hN=(-30,-22),hF=(32,-22))
    # and he, who has just come off the fence, on his behind, both arms out: that's mine!
    e=step(v,[(0,.6),(6,.1),(14,-.2),(30,.3),(44,-.35),(50,.05)]);k=step(v,[(0,.0),(10,1.),(44,1.),(50,0.)]);c.drawPath(topath(ellp(1590,1036,210,20,24)),fillp('#3A1D14',.45));CH.fback(c,1580,1030,1.5,6.5,0,cook=False,capp=False,still=e,arms=lambda sg:((sg*(98+34*k),-34-110*k),sg*.3,'open' if k else 'rest'))
    for a in(20,44,46):
        if a<=v<a+4: [hits(c,960+sg*520,640,20,100,((-.6,0.,.6) if sg>0 else (pi-.6,pi,pi+.6)),14) for sg in(-1,1)]
    if 44<=v<54: [puffy(c,960+sg*(250+22*(v-44)),y+90,62-3*(v-44),(v-44)/10.,i,w=6.) for i,sg in enumerate((-1,1))]
    vignette(c,WARM,.65);return fr.arr()
def f3(v):
    """v 0..42. From in there. The fence comes down. It stops as high above the floor as somebody small is tall. Pat, pat. And then the floor pushes, very carefully"""
    fr,c=outside();j=step(v,[(0,.74),(4,.40),(6,.12),(8,.20),(26,.16),(34,-.10),(36,-.25)]);sh=(12,-8,4)[(v-6)//2] if 6<=v<12 else 0;c.save();c.translate(0,sh)
    # the light from outside gets thinner
    c.drawRect(skia.Rect(-10,-10,1930,1100),fillp('#F2D9A0',.18));P=Pen(c,9.);low=step(v,[(0,430.),(4,640.),(6,800.),(8,770.),(10,780.),(28,772.),(34,860.),(36,980.)])
    # tongue
    P.shape([(-80,1200,0),(-80,960),(300,900),(960,876),(1620,900),(2000,960),(2000,1200,0)],'#A5323F',9.);ph=step(v,[(0,0.),(26,20.),(28,60.),(30,110.),(32,170.),(34,230.)])
    for i in range(13): X=-60+i*166;hh=1-((X-960)/1250.)**2;P.stroke(cr([(X-46+ph*.05,1130),(X-16,990-44*hh),(X+30,900-8*hh)],False),13.,False,(.0,.5),col='#E9D7A6')
    # it stands there with its back to us, and above it the last tooth
    mx=960.;my=step(v,[(0,930.),(26,926.),(28,900.),(30,872.),(32,846.),(34,None)]);ms=step(v,[(0,4.4),(26,4.4),(28,3.8),(30,3.1),(32,2.4),(34,1.)]);pat=v in(14,15,18,19)
    if my is not None:
        c.save();c.clipRect(skia.Rect(0,0,1920,1080));moteback(c,mx,my,ms,9.,tuft=(.1,.4,1.2) if v<4 else (1.3,.9,.7) if v<12 else (.3,.5,1.),sy=1. if v<4 or v>=12 else .84,lean=0. if v<26 else -.1,hN=(-30,-20) if v<26 else (-46,-40),hF=(32,-20) if not 12<=v<22 else (30,-150 if pat else -128) if v<26 else (48,-40));c.restore()
    # the teeth from behind, and behind them, up there, the hood that weighs so much
    for i in range(9): X=-10+i*245+ (0 if i!=4 else -10);h=(236+44*(i%2))*1.05;y0=low-h*.98;P.shape([(X-84,y0-60,0),(X+84,y0-60,0),(X+58,y0+h*.62),(X+4,y0+h,0),(X-56,y0+h*.62)],'#EBDDBE',9.);P.line([(X-34,y0+h*.12),(X-26,y0+h*.44)],6.,(.3,.5),'#C2AE86')
    P.shape([(-80,-120,0),(2000,-120,0),(2000,low-210),(1660,low-250),(960,low-266),(260,low-250),(-80,low-210)],'#3A1424',10.);[P.line([(300+i*330,low-300),(330+i*330,low-330),(372+i*330,low-306)],7.,(.3,.3),'#5E2238') for i in range(5)]
    [P.shape([(960+sg*1040,-100,0),(960+sg*1040,1200,0),(960+sg*930,1200),(960+sg*900,820),(960+sg*890,560),(960+sg*902,280),(960+sg*950,-100)],'#3A1424',9.) for sg in(-1,1)]
    if v in(14,15,18,19): hits(c,mx+110,600,30,80,(-2.4,-1.57,-.7),9)
    c.restore()
    if v>=34: c.drawRect(skia.Rect(-10,-10,1930,1100),fillp('#0E060C',step(v,[(34,.45),(36,.80),(38,.94)])));v>=36 and [c.drawPath(topath(np.array([(200+i*245,986),(330+i*245,986),(300+i*245,998),(240+i*245,998)],float)),fillp('#F2D9A0',.8-.35*(v>=38))) for i in range(6)]
    vignette(c,WARM,.8);return fr.arr()
def f4(v):
    """v 0..60. It's shut. Everything goes on behind it. He gets rounder. He looks at the two of them, and shakes his head, as little as one can: go. Go!"""
    cam3=Cam((1660,120,-1480),(-1100,360,-1330),1050,3);fr,c=low3(cam3);x,y,s=760.,880.,1.20;u=step(v,[(0,.12),(6,.26),(12,.42),(18,.55),(30,.72),(42,.90),(52,1.05)]);q=hum(v,2.+4.*u)
    sk=step(v,[(0,0.),(22,-2.4),(24,2.4),(26,-2.4),(28,1.6),(30,0.),(40,-3.2),(42,3.2),(44,-3.2),(46,2.),(48,0.)]);lk=step(v,[(0,(0.,.6)),(10,(.75,.75)),(20,(.75,.70)),(22,(.45,.7)),(24,(.95,.7)),(26,(.45,.7)),(28,(.75,.7)),(40,(.5,.7)),(42,(.95,.7)),(44,(.5,.7)),(46,(.75,.7)),(54,(.75,.6))])
    c.drawPath(topath(ellp(x,y+76,360+90*u,40,30)),fillp('#3A1D14',.5));face(c,x+q,y+20,s,-.12,((step(v,[(0,.7),(6,1.)]),lk,.62),(step(v,[(0,.7),(6,.92)]),lk,.62)),puff=u,squash=1.+.03*((v//2)%2),rr=(1.+.34*u,1.-.10*u),rivet=u,tilt=sk)
    for i in range(3):                                           # drops. It isn't warm in here
        z=((v+i*9)%26)/26.
        if v>=8: drop(c,x+(-430,410,-380)[i],430+50*i+330*z*z,2.8*(1-.3*z))
    # the two in front of him, from behind. They don't go. How could they
    e=step(v,[(0,.5),(8,.0),(22,.2),(24,-.1),(40,.3),(42,-.25)]);P=Pen(c,8.);c.drawPath(topath(ellp(1410,1060,260,24,24)),fillp('#3A1D14',.5));CH.fback(c,1400,1052,1.75,7.,0,cook=False,capp=False,still=e,arms=lambda sg:((sg*98,-34),sg*.3,'rest') if v<30 or sg<0 else ((sg*128,-60),sg*.3,'open'));c.save();c.translate(1360,1052);c.restore()
    moteback(c,1700,1056,3.0,7.,tuft=step(v,[(0,(1.2,.9,.9)),(8,(.1,.4,1.2)),(24,(-.4,.3,1.2)),(42,(-.7,.2,1.2))]),lean=-.0 if v<44 else -.16,hN=(-30,-20),hF=(32,-20) if v<44 else (44,-46))
    vignette(c,WARM,.65);return fr.arr()
def f5(v):
    """v 0..26. What can't get in at the front looks for another way. The curtain leans over to him. One corner of the rug stands up. A sock leaves the picture"""
    cam=(1130,650,1.32);w=lwz(cam);fr,c=room(cam);X=760;k=step(v,[(0,.4),(4,1.),(6,.85),(8,.95)]);q=hum(v,4.)
    P=Pen(c,w*1.2);cx=1720.;L=[(cx-110,-180,0),(cx+190,-180,0),(cx+170-90*k,300),(cx+60-330*k,640+40*sin(v)),(cx-40-560*k,790+30*sin(v*1.3),0),(cx-170-480*k,700),(cx-150-250*k,520),(cx-130-40*k,240)];Q=P.shape(L,'#B5653F');[P.line([(cx-50+58*i,-170),(cx-30+46*i-90*k,330),(cx-60+40*i-330*k,620)],w,(.1,.3),'#8E4A3C') for i in range(4)]
    croc(c,X+q,t=v,s=1.30,tail=TIGHT,pole=-.22,hx=190,hy=-190,hr=.06,jaw=0.,bag=1.25+.32*k,lamp=1,lid=(0.,0.),lida=(0,0),look=(.8,.4),pup=.55,sx=1.05+.05*k,sy=1.0+.04*((v//2)%2),lips=('clench',1.))
    hx=X+1.3*190;P=Pen(c,w*1.1);P.shape([(1500,1010,0),(1420-40*k,960-60*k),(1330-60*k,900-190*k),(1262-60*k,840-250*k,0),(1390-20*k,900-120*k),(1640,964),(2300,980,0),(2300,1050,0)],'#7E5A6B');P.line([(1420-30*k,930-60*k),(1560,980),(1800,1010)],w,(.2,.2),'#C9A77A')
    a=step(v,[(0,None),(6,(1960.,820.,.2)),(8,(1660.,700.,.9)),(10,(1420.,640.,1.8)),(12,(1190.,660.,2.6)),(14,(1080.,700.,3.0)),(16,(1050.,712.,3.1))])
    if a: c.save();c.translate(a[0],a[1]);c.rotate(math.degrees(a[2]));P=Pen(c,w);P.shape([(-26,-90,0),(26,-90,0),(30,10),(96,36),(104,74),(40,84),(-26,60)],'#8FA0BE');P.fill([(-26,-90,0),(26,-90,0),(27,-66,0),(-26,-66,0)],'#EFE7DA');c.restore()
    pull_(c,(X+260,760),v,8,71,.9,(1100,2300,80,1040),7.);return rend(fr,cam,.6)
def f6(v):
    """v 0..52. He knows it before it comes. He looks at them for as long as he can"""
    fr=Frame('#4E6270');c=fr.c;j=hum(v,2.+(v>=20)*2.);lampbg(c);c.save();c.translate(j,j*.4);P=Pen(c,12.,None,2);X=P.shape([(560,1100,0),(500,500),(660,170),(850,70),(1000,50),(1180,90),(1380,220),(1500,540),(1440,1100,0)],'#8F3B3F');P.fill([(1040,1140,0),(1180,700),(1140,160),(1380,240),(1500,700),(1460,1140,0)],'#6C2A31',.8,X);P.stroke(X,None,True);lampfoot(c)
    s=step(v,[(0,.62),(10,.70),(40,.70),(42,.44),(44,.20),(46,0.)]);px,py=step(v,[(0,(.44,.36)),(8,(.48,.42)),(14,(.46,.40)),(24,(.50,.43)),(40,(.50,.43))]);fade=step(v,[(0,1.),(14,.80),(20,.62),(26,.46),(32,.34),(40,.24)]);low=step(v,[(0,.0),(10,.05),(24,.09),(42,0.)])
    o=1. if v not in(6,7) else .05
    # the pupils are drawn by hand here: they get paler, they don't get smaller. That is the difference
    lamps(c,[(610,470,300*1.04,o,low,None),(1330,500,232,o,low,None)])
    if s and o>.5:
        for x,y,r in((610,470,312),(1330,500,232)): c.drawPath(topath(ellp(x+px*r,y+py*r,r*.25*s,r*.38*s,24)),fillp(INK,fade));c.drawPath(topath(ellp(x+px*r-r*.07,y+py*r-r*.13*s,r*.055,r*.075,12)),fillp('#FFF6D8',min(1.,fade*1.4)))
    c.restore();vignette(c,WARM,.55);return fr.arr()
SHOTS=[('f0',52),('f1',34),('f2',60),('f3',42),('f4',60),('f5',26),('f6',52)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
