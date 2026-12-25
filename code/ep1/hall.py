"""The inside of the bag, as large as a church. World units: Fluff is about 210 high, he stands on gy(x). Everything lost lies here at its true size next to him: a spoon is a tower, a sock a hammock, a chess knight a king of his own height.
hall(c,cam,t,breath) back to front; hallfront(c,cam,t) what is nearer than the figures; both between fr.world(cam) and fr.end()"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from places import *
YB,TOP=-150.,3000.
G0=cr([(-4200,-160),(-3000,-60),(-1900,60),(-900,40),(-300,10),(150,0),(560,-30),(900,-150),(1230,-300),(1450,-352),(1660,-330),(1950,-190),(2400,-60),(3200,-140),(4400,-60)],False,14)
WV=[0.,0.]                                                    # the floor is a belly: height of the wave, phase
wave=lambda x:WV[0]*np.sin(np.asarray(x)*.0105-WV[1])
gy=lambda x:float(np.interp(x,G0[:,0],G0[:,1])+wave(x))
RI=[-1.75,-1.28,-.90,-.60,-.36,-.13,.10,.33,.57,.86,1.24,1.72]
SEC=['#3A141D','#46181F','#571F27','#68272D','#762D31','#80333A','#843538','#7A2F33','#672529','#501C24','#3E151D']
def rib(i,q,br): a=q*pi/2;return 1700*RI[i]*(1+.022*br*(1-q))*cos(a)**.72+140*q,YB-TOP*sin(a)*(1+.012*br)
def layer(c,cam,d):
    """things further away slide less: call inside save/restore"""
    c.translate(cam[0]*(1-d),(cam[1]-0)*(1-d)*.55)
def hall(c,cam,t=0,breath=0.,light=1.,shade=None):
    z=B_;zo=cam[2];c.save();layer(c,cam,.62);c.drawRect(skia.Rect(-9000,-9000,9000,3000),fillp('#26090F'));P=Pen(c,5.);n=len(RI);Q=np.linspace(0,1,26)
    for i in range(n-1):
        L=[rib(i,q,breath) for q in Q];R=[rib(i+1,q,breath) for q in Q];S=topath(np.array(L+R[::-1]));c.drawPath(S,fillp(SEC[i]));at=lambda u,q:(lambda a,b:(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u))(rib(i,q,breath),rib(i+1,q,breath))
        c.save();c.clipPath(S,doAntiAlias=True)
        # it gets dark upwards, in cut steps that do not meet at the seams
        for q0,a in((.40+.07*hs(i,1),.26),(.58+.06*hs(i,2),.34),(.74+.05*hs(i,3),.45)): c.drawPath(topath(np.array([at(0,q0),at(.5,q0+.025*(hs(i,4)-.5)),at(1,q0+.04*(hs(i,5)-.5)),at(1,1),at(0,1)])),fillp('#1C070C',a))
        # the light from outside: one patch, broken by the folds
        LQ={5:(.16,.36),6:(.10,.47),7:(.13,.43),8:(.22,.35)}.get(i)
        if LQ and light>0:
            a0,b0=LQ;o=.02*(hs(i,7)-.5);c.drawPath(topath(np.array([at(.0 if i!=5 else .30,a0+.02),at(.5,a0+.012),at(1. if i!=8 else .55,a0+.03+o),at(1. if i!=8 else .70,b0-.02),at(.45,b0-.012),at(.0 if i!=5 else .18,b0-.03+o)])),fillp('#C05A44',light))
            if i in(6,7): c.drawPath(topath(np.array([at(.12 if i==6 else 0,a0+.07),at(1. if i==6 else .62,a0+.05),at(1. if i==6 else .50,b0-.09),at(.22 if i==6 else 0,b0-.07)])),fillp('#DB7E55',light))
        # weave: a few groups of short threads
        for k in range(16):
            u,q=.12+.70*hs(i,k,1),.05+.62*hs(i,k,2);x,y=at(u,q)
            ty=hs(i,k,9);r_=.8+.7*hs(i,k,8)
            if ty<.30: [c.drawRect(skia.Rect(x,y+m*15,x+60+50*hs(i,k,m),y+m*15+3.5),fillp('#1C070C',.20)) for m in range(2+k%3)]
            elif ty<.62: Pen(c,4.,None,k).stroke(cr([(x,y),(x+30*r_,y+90*r_),(x+18*r_,y+190*r_),(x+54*r_,y+300*r_)],False,7),7.*r_,False,(.3,.6),col='#1C070C',a=.34);Pen(c,4.,None,k).stroke(cr([(x+12,y+6),(x+42*r_,y+92*r_),(x+30*r_,y+188*r_),(x+62*r_,y+280*r_)],False,7),4.*r_,False,(.3,.6),col='#C9655A',a=.22)          # a fold
            elif ty<.84: L_=[(x+34*r_*(1+.30*((m*7)%3-1))*cos(m*.70),y+24*r_*(1+.30*((m*5)%3-1))*sin(m*.70)) for m in range(9)];c.drawPath(topath(cr(L_,True,4)),fillp('#8D7488',.26));Pen(c,3.).stroke(cr([(x+20*r_,y),(x+60*r_,y+10),(x+78*r_,y+46*r_)],False,6),3.,False,(0,.5),col='#8D7488',a=.3)          # lint that stayed up there
            else: Q_=[(x,y),(x+88*r_,y-8),(x+96*r_,y+78*r_),(x+8,y+84*r_)];c.drawPath(topath(np.array(Q_)),fillp('#1C070C',.16));[Pen(c,3.).stroke(np.array([(Q_[a_][0]+(Q_[(a_+1)%4][0]-Q_[a_][0])*q_+dx,Q_[a_][1]+(Q_[(a_+1)%4][1]-Q_[a_][1])*q_+dy),(Q_[a_][0]+(Q_[(a_+1)%4][0]-Q_[a_][0])*q_-dx,Q_[a_][1]+(Q_[(a_+1)%4][1]-Q_[a_][1])*q_-dy)]),3.4,False,(0,0),col='#D9A08C',a=.35) for a_ in range(4) for q_ in(.15,.5,.85) for dx,dy in([(0,9)] if a_%2==0 else [(9,0)])]          # a patch
        if shade is not None:                                        # somebody walks by outside
            c.drawPath(topath(np.array([(shade-420,-9000),(shade+300,-9000),(shade+420,200),(shade-520,200)])),fillp('#1C070C',.36))
        c.restore()
    for i in range(n):
        X=np.array([rib(i,q,breath) for q in np.linspace(0,1,40)]);P.stroke(X,30.,False,(0,.75),col='#1C070C');P.stroke(X+np.array([9,0]),7.,False,(0,.7),col='#A6483F' if 3<i<9 else '#5E242A')
        for k in range(1,34): x,y=rib(i,k/42.,breath);P.stroke(np.array([(x-34,y-8),(x+30,y+12)]),8.,False,(.2,.2),col='#1C070C')
    c.restore()
    # far hills with what sticks out of them, all one dark colour
    for d,col,edge,yy,am,sd in((.74,'#5B2731','#6F323A',-300,130,1.),(.86,'#6B4152','#855668',-150,110,4.)):
        c.save();layer(c,cam,d);X=np.array([(x,yy-am*sin(x*.0017+sd)-am*.5*sin(x*.0041+sd*2)) for x in np.linspace(-6200,6200,120)]);h=lambda x:float(np.interp(x,X[:,0],X[:,1]))
        if d<.8:
            fl=lambda L:c.drawPath(topath(np.array(L)),fillp('#431A24'))
            for x,k in((-1500,1.5),(1050,1.2),(2150,1.7)): y=h(x);fl([(x-16*k,y+40),(x-10*k,y-330*k),(x-52*k,y-400*k),(x-60*k,y-500*k),(x-20*k,y-575*k),(x+34*k,y-560*k),(x+60*k,y-470*k),(x+40*k,y-385*k),(x+14*k,y-330*k),(x+16*k,y+40)])
            for x,a in((-820,-.2),(560,.24),(-2300,.3)): y=h(x);fl(R_([(-24,60),(24,60),(24,-620),(0,-690),(-24,-620)],a,x,y))
        if d>.8: midthings(c,h)
        c.drawPath(topath(np.vstack([X,[(6200,3000),(-6200,3000)]])),fillp(col));c.save();c.clipPath(topath(np.vstack([X,[(6200,3000),(-6200,3000)]])),doAntiAlias=True);c.drawPath(topath(np.vstack([X,(X+np.array([-30,46+26*sin(sd)]))[::-1]])),fillp(edge));c.restore();Pen(c,5.).stroke(X,6.,False,col=z.line)
        c.restore()
    if light>0:                                                  # the light falls slanting onto the top of the hill, with a cut edge
        for a_,o in((.15,0),(.13,70)): c.drawPath(topath(np.array([(620+o,-2300),(1010-o*.6,-2300),(1800-o*1.5,-120),(1180+o*1.6,-120)])),skia.Paint(AntiAlias=True,Color=C('#F09A62',a_*light),BlendMode=skia.BlendMode.kScreen))
    # the hill the story stands on
    GW=np.c_[G0[:,0],G0[:,1]+wave(G0[:,0])]
    c.drawPath(topath(np.vstack([GW,[(4400,3000),(-4200,3000)]])),fillp(z.fl2));c.save();c.clipPath(topath(np.vstack([GW,[(4400,3000),(-4200,3000)]])),doAntiAlias=True);c.drawPath(topath(np.vstack([GW,(GW+np.array([-34,46]))[::-1]])),fillp(z.fl3))
    if light>0: L0=np.array([(x,gy(x)-4) for x in np.linspace(1160,1800,24)]);c.drawPath(topath(np.vstack([L0,cr([(1830,-190),(1700,-120),(1560,-150),(1400,-110),(1270,-160),(1190,-200)],False,6)])),fillp('#C39A98',.80*light));c.drawPath(topath(np.vstack([L0[2:-2],(L0[2:-2]+np.array([-20,30]))[::-1]])),fillp('#E0B9A2',.85*light))
    for i in range(150): x=-3300+i*48+40*hs(i,1);y=gy(x)+60+430*hs(i,2)**1.3;Pen(c,3.4).stroke(cr([(x,y),(x+20,y-13),(x+46,y-4)],False,4),3.4,False,(.4,.5),col=z.gap,a=.6)
    c.restore();Pen(c,4.6).stroke(GW,5.2*min(1.,1.9/zo),False,col=z.line)
def spoon(c,x,y,s,a,w=5.):
    P=Pen(c,w);T=lambda L:R_(L,a,x,y,s);P.shape(T([(-13,80),(-9,-240),(-14,-300),(-44,-350),(-58,-430),(-40,-510),(0,-540),(40,-510),(58,-430),(44,-350),(14,-300),(9,-240),(13,80)]),'#9A96A0');P.shape(T([(-36,-430),(-26,-498),(0,-518),(28,-496),(38,-430),(24,-370),(0,-350),(-24,-370)]),'#77727F',w*.7);P.line(T([(-3,-240),(-3,20)]),w*.8,(.2,.4),'#C6C2CA')
def glove(c,x,y,s,a=0.,w=5.):
    """a rubber glove that has stood up"""
    P=Pen(c,w);T=lambda L:R_(L,a,x,y,s);P.shape(T([(-96,60),(-84,-60),(-104,-190),(-176,-280),(-214,-352),(-190,-384),(-150,-350),(-104,-286),(-92,-420),(-98,-520),(-72,-546),(-48,-520),(-44,-410),(-28,-420),(-26,-560),(0,-590),(26,-560),(28,-420),(42,-410),(58,-530),(84,-552),(106,-524),(96,-400),(106,-380),(140,-470),(166,-480),(180,-452),(150,-330),(112,-200),(90,-70),(100,60)]),'#B98A45');[P.line(T(L),w*.8,(.3,.4)) for L in([(-46,-408),(-42,-360),(-44,-330)],[(28,-416),(28,-370),(24,-340)],[(98,-384),(88,-340),(80,-320)],[(-100,-284),(-84,-250),(-80,-210)],[(-60,-30),(0,-20),(64,-34)])]
def reel(c,x,y,s,a=0.,col='#7F9C93',dark=None,w=5.):
    P=Pen(c,w);T=lambda L:R_(L,a,x,y,s);q=dark or '#A97C4C';P.shape(T(cor([(-90,-24),(90,-24),(90,0),(-90,0)])),q);X=P.shape(T([(-72,-24,0),(-78,-90),(-72,-176,0),(72,-176,0),(78,-90),(72,-24,0)]),dark or col)
    if not dark: P.clip(X,lambda:[P.line(T([(-84,-30-i*13),(0,-38-i*13),(84,-28-i*13)]),w*.6,(0,0),'#5C776F') for i in range(12)])
    P.shape(T(cor([(-90,-200),(90,-200),(90,-176),(-90,-176)])),q)
def pencil(c,x,y,s,a,w=5.):
    P=Pen(c,w);T=lambda L:R_(L,a,x,y,s);X=P.shape(T(cor([(-18,60),(18,60),(18,-430),(-18,-430)])),'#8E4A45');P.clip(X,lambda:P.fill(T(cor([(-18,60),(-6,60),(-6,-430),(-18,-430)])),'#A75A50'));P.shape(T([(-18,-430,0),(-9,-440),(0,-430),(9,-440),(18,-430,0),(5,-486,0),(-5,-486,0)]),'#E0C79A');P.fill(T([(-5,-484,0),(5,-484,0),(0,-504,0)]),INK)
def die(c,x,y,s,a=0.,w=4.):
    P=Pen(c,w);T=lambda L:R_(L,a,x,y,s);P.shape(T(cor([(-28,-28),(28,-28),(28,28),(-28,28)])),'#E9DFC8');P.shape(T([(28,-28,0),(48,-42,0),(48,12,0),(28,28,0)]),'#BFB297');P.shape(T([(-28,-28,0),(-8,-42,0),(48,-42,0),(28,-28,0)]),'#F4ECD9');[P.fill(T([(q+5*cos(t),r+5*sin(t)) for t in np.linspace(0,2*pi,8,endpoint=False)]),INK) for q,r in((-14,-14),(14,14),(0,0))]
def ring(c,x,y,s,a=0.,w=4.,front=True):
    """as a crown: the back half goes behind the head"""
    P=Pen(c,w);T=lambda L:R_(L,a,x,y,s);R=np.linspace(0,pi,14) if front else np.linspace(pi,2*pi,14);X=np.array(T([(31*cos(t),10*sin(t)) for t in R]));P.stroke(X,10.+w*1.6,False);P.stroke(X,10.,False,col='#E0B455');P.stroke(X+np.array([0,-2.5]),2.4,False,(.2,.3),col='#F6E3A8')
    if front: P.shape(T([(-9,4,0),(-5,-9,0),(5,-9,0),(9,4,0),(0,15,0)]),'#9ED0D6',w*.8);P.line(T([(-9,4),(9,4)]),w*.6,(0,0))
def king(c,x,y,s=.95,a=0.,w=4.6,crown=True):
    crown and ring(c,*R_([(-6,-196)],a,x,y,s)[0],s*1.05,a-.10,w,False);knight(c,x,y,s,a,w);crown and ring(c,*R_([(-6,-192)],a,x,y,s)[0],s*1.05,a-.10,w,True)
def bigsock(c,x,y,s,w=5.):
    """slung between two things, a hammock"""
    P=Pen(c,w);T=lambda L:R_(L,0,x,y,s);X=P.shape(T([(-420,-300,0),(-396,-372,0),(-300,-270),(-120,-170),(80,-150),(250,-210),(330,-330),(400,-372),(452,-330),(420,-200),(300,-70),(80,0),(-140,-20),(-320,-140)]),'#D9CFBB');P.clip(X,lambda:([P.fill(T([(q,-420,0),(q+52,-420,0),(q+70+q*.05,60,0),(q+10+q*.05,60,0)]),'#5B7D66') for q in(-380,-270,-160,-50,60)],P.fill(T([(290,-440,0),(520,-440,0),(520,-120,0),(330,-250)]),'#5B7D66')));P.line(T([(-300,-160),(-120,-70),(80,-50),(240,-110)]),w*.8,(.4,.4))
def midthings(c,h):
    for x,s,a in((-620,1.25,-.10),(2240,1.1,.16)): spoon(c,x,h(x)+40,s,a)
    glove(c,700,h(700)+60,1.05,.06);pencil(c,-1300,h(-1300)+30,1.2,.22);reel(c,-160,h(-160)+20,1.1,-.06);pencil(c,1720,h(1720)+40,1.05,-.30);bigsock(c,-960,h(-960)-150,.92)
def stagethings(c,crown=True,coins=True):
    """lies on the hill of the story"""
    if coins:
        for x,r,a,f in((-420,40,.05,.40),(-352,38,-.12,.42),(-385,36,.02,.40),(620,38,-.18,.42)): coin(c,x,gy(x)-(14 if x==-385 else 0)+10,r,a,f)
    die(c,330,gy(330)-14,1.05,-.18);thing(c,'domino',-250,gy(-250)-36,.42,1.1);shadow(c,-40+20,gy(-40)+10,96,12,'#33101A',.5);king(c,-40,gy(-40)+8,.98,.03,crown=crown)
def hallfront(c,cam,t=0,dark='#2A1220'):
    """nearer than the figures, nearly black"""
    c.save();c.translate(cam[0]*(1-1.28),0);X=np.array([(x,330+70*sin(x*.0021+1)+34*sin(x*.006)) for x in np.linspace(-6200,6200,140)]);c.drawPath(topath(np.vstack([X,[(6200,3000),(-6200,3000)]])),fillp(dark));Pen(c,6.).stroke(X,7.,False,col='#12060C')
    reel(c,-1500,360,2.6,-.12,dark=dark);reel(c,2350,360,2.4,.10,dark=dark);c.restore()
def snow(c,cam,t,n=60,seed=0,col='#C9B4C4',k=1.):
    """lint falls in the picture's own frame, near and far"""
    hw,hh=960/cam[2]+80,540/cam[2]+80
    for i in range(n):
        d=.6+.9*hs(i,seed+4);sp=(1.1+1.5*hs(i,seed+1))*d;x=(hs(i,seed+3)*2*hw-cam[0]*(d-1)+30*sin(t*.03*sp+i))%(2*hw)-hw+cam[0];y=(hs(i,seed+2)*2*hh+t*sp)%(2*hh)-hh+cam[1];r=k*(2.4+5.5*hs(i,seed+5)**2)*d;c.drawPath(topath(cr([(x-r*1.3,y),(x,y-r*.8),(x+r*1.4,y-r*.2),(x+r*.3,y+r*.9)],True,4)),fillp(col,.9))
def vigh(c,a=.62): c.drawRect(skia.Rect(0,0,1920,1080),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(960,560),1260,[C('#1C070C',0.),C('#1C070C',0.),C('#1C070C',a)],[0,.5,1.])))
if __name__=='__main__':
    import time;F=[]
    for cam in((420,-720,.50),(300,-190,1.0),(1450,-520,1.25)):
        q=time.time();fr=Frame('#000000');c=fr.c;fr.world(cam);hall(c,cam,0,0.);stagethings(c);x=240 if cam[0]<1000 else 1270;shadow(c,x+20,gy(x)+4,110,13,'#33101A',.5);fluff(c,x,gy(x)+4,1.,4.8,seed=1,btn=0,hide='c',look=(.4,-.9),eye=(1.1,1.1),mouth='o',m=.6,sx=.9,earN=(-.9,-.3,1.),earF=(-.45,-.2,1.))
        if cam[0]>1000: mote(c,1500,gy(1500)+4,1.,4.6,flip=-1,seed=1,look=(.4,-.4))
        snow(c,cam,20);hallfront(c,cam);fr.end();vigh(c);F.append(fr.arr());print(time.time()-q)
    sheet(F,'hall.png',1,1500)
