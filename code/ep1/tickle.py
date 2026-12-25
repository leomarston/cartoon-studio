"""Episode 1, in the closed mouth: he finds out what a mouth has at the back, and what one can do with an ear. Then the wind."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from escape import *
UV,UVD,UVL='#C4525C','#8E2B38','#E08A8C'
def uvula(c,x,y,L,a,sq=0.,w=6.,k=0.,face=False):
    """the thing that hangs at the back. a = how far it swings, sq = pulls itself up, k = curls"""
    P=Pen(c,w,None,2);n=7;S=[(x,y)];an=pi/2-a;st=L*(1-.42*sq)/n
    for i in range(n): S.append((S[-1][0]+cos(an)*st,S[-1][1]+sin(an)*st));an-=k*(i+1)/n*.8
    r=46*(1+.30*sq);P.shape([(x-150,y-70,0),(x+150,y-70,0),(x+96,y-6),(x+44,y+26),(x-44,y+26),(x-96,y-6)],MOU['gum']);P.tube(S,[62*(1+.3*sq),48,42,40,42,50,66,70],UV,ends=(False,False));e=S[-1];d=atan2(e[1]-S[-2][1],e[0]-S[-2][0]);cx,cy=e[0]+cos(d)*r*.45,e[1]+sin(d)*r*.45
    X=P.shape([(cx+cos(d+q)*r*(1.18 if abs(q)<.6 else 1.),cy+sin(d+q)*r*(1.12 if abs(q)<.6 else 1.)) for q in np.linspace(-pi,pi,17)[:-1]],UV);P.fill([(e[0]-cos(d)*r*.5+sin(d)*q*19,e[1]-sin(d)*r*.5-cos(d)*q*19) for q in(-1,1)]+[(e[0]+cos(d)*r*.2+sin(d)*q*20,e[1]+sin(d)*r*.2-cos(d)*q*20) for q in(1,-1)],UV)
    P.stroke(cr([(cx+cos(d+q)*r*.62-r*.1,cy+sin(d+q)*r*.62) for q in(1.9,2.5,3.1)],False),7.,False,(.3,.3),col=UVL);return cx,cy
def throat(c):
    """behind it, it goes down"""
    c.drawPath(topath(cr(ellp(300,470,250,300,20),True)),fillp('#1A0A14'));c.drawPath(topath(cr(ellp(290,500,180,230,20),True)),fillp('#0E050B'))
TT=(28,40,44,50,53,56,58)                                      # once. Look. Twice. And then there is no holding back
def tickle(t):
    to=1. if any(T<=t<T+2 for T in TT) else 0.;sn=1. if to else -1. if any(T+2<=t<T+4 for T in TT) else 0.
    fr=Frame('#000000');c=fr.c;tk=KF(t,[(28,0.),(32,1.,'io'),(60,1.),(66,0.,'io')]);tr=KF(t,[(27,0.),(30,.5,'out'),(34,.1),(41,.1),(44,.6,'out'),(48,.3),(51,.5),(60,1.,'in'),(80,1.)]);op=KF(t,[(0,0.),(56,0.),(76,.42,'io')])
    z=cuts(t,[(0,(700,560,1.34),(690,556,1.42)),(20,(590,560,1.62),(580,556,1.76)),(56,(760,560,1.16),(780,560,1.12))]);c.save();c.translate(960,540);c.scale(z[2],z[2]);c.translate(-z[0],-z[1]);behindteeth(c,t,12*tr*(t>=27)*(.4+.6*(t>=44)),op,back_=False);jx=(hs(t,5)-.5)*14*tr*(t>=27)
    with nlayerw(c):
        ph=t*1.55;X=KF(t,[(0,880.),(9,742.,'io'),(70,742.),(78,790.,'io')]);s=1.32;g=ty(X)+30
        # it hangs there and thinks of nothing. Then it is tickled
        sw=.10*sin(t*.12) if t<28 else tk*(.08+.20*to-.06*(sn<0))+.05*(1-tk);ux,uy=uvula(c,330+jx,190,250,sw*(-1 if t<28 else -1),KF(t,[(27,0.),(30,.80,'out'),(34,.62),(38,.10,'io'),(40,.0),(42,.75,'out'),(46,.85),(49,.45),(51,.8,'out'),(60,.6),(80,.35)]),6.,.42*tk*sn)
        b=dict(mouth='flat',eye=(bl(t,4),)*2,look=KF(t,[(0,(.7,.5)),(5,(.95,-.55),'io'),(20,(.95,-.55)),(24,(.95,-.2))]),earN=(-.45,.4,1.),earF=(.35,.3,1.),hN=(-98,-36,'rest',.2),hF=(118,-40,'rest',-.1),eN=.8,eF=-.8,sy=1+.012*sin(t*.12),turn=KF(t,[(0,1.),(6,1.5,'io'),(13,1.5),(16,.15,'io'),(20,.15),(24,1.7,'io'),(60,1.7),(64,.9,'io')]),nod=KF(t,[(0,0.),(6,.55,'io'),(13,.55),(16,0.,'io'),(24,.25,'io'),(60,.25),(64,0.)]))
        if t<9: a=t*.7;b.update(fN=(-20+30*cos(a),-3-24*max(0,sin(a)),0.),fF=(40-30*cos(a),-3-24*max(0,-sin(a)),0.))
        if 13<=t<20: b.update(mouth='smirk',look=(0.,-.05),lid=(.36,.36),lida=(.05,-.05),brow=(.02,.35),browa=(.1,-.1))      # he has an idea
        if 20<=t<64:                                             # the tip of an ear is made for this
            q=ez('io',(t-20)/7.);b.update(earF=(.35+(1.04+.16*sn+.02)*q,.3-(.50-.55*to)*q,1.+(.70+.10*to)*q),lean=.10*q,mouth='smirk' if t<60 else 'o',eye=(1.,1.),lid=(.30,.30) if t<56 else (0,0),lida=(.05,-.05),hN=(-90,-60,'open',.3));32<=t<39 and b.update(turn=.25,look=(-.75,.5),mouth='smirk')      # did you see that?
        if t>=58: b.update(look=KF(t,[(58,(.9,-.2)),(63,(-.8,-.3),'io')]),eye=(1.18,1.18),lid=(0,0),mouth='o',m=.6,earN=(-.1,-.1,1.12),earF=KF(t,[(58,(1.4,0.,1.2)),(64,(.1,.1,1.12),'back')]),brow=(.3,.3),browa=(-.3,.3))
        c.save();c.translate(700,ty(700)+4);c.rotate(1.1);bigsock(c,0,0,.62,6.);c.restore();shadow(c,X-20,g,130,14,'#12060C',.5);fluff(c,X,g-4*abs(sin(t*.7))*(t<9),s,5.6,-1,seed=1,**{**THIN,'thread':t*.09,**b})
        # the sock they came in lies behind; the little one sits where it sat, and it saw the thing first
        mx=560;q=dict(eye=(bl(t,11),)*2,look=(-.7,-.8),tuft=(.2,.6,1.05),hF=(46,-66) if t<16 else None,lean=.10 if t<16 else 0.);u=1. if any(T+1<=t<T+4 for T in(40,46,52)) else 0.
        if t>=30: q.update(look=(-.8,-.5),eye=(1.15,1.15) if t%14>1 else (.05,.05))
        if 40<=t<58: q.update(hN=(-40,-60),hF=(44,-62),up=26*u,tuft=(.2-.4*u,.6,1.15))
        if t>=58: q.update(look=(.8,-.4),eye=(1.3,1.3),tuft=(-.2,-.2,1.25),hN=(-34,-50),hF=(36,-52))
        duck(c,mx+92,ty(mx+92)+34,.60,0,1.);shadow(c,mx+8,ty(mx)+40,58,9,'#12060C',.5);mote(c,mx,ty(mx)+40,s,5.2,-1,seed=2,**q)
        if 28<=t<60 and sn!=0:                                             # what it feels
            for i in range(4): a=-.7+i*.5+.1*sin(t+i);r0=86+8*((t+i)%3);dash(c,ux+cos(a)*r0,uy+sin(a)*r0,ux+cos(a)*(r0+34),uy+sin(a)*(r0+34),7,'#F6E3A8',.9)
    c.restore();vigh(c,.7);return fr.arr()
def cling(t):
    """it breathes in. Everything goes the wrong way. And then, for a moment, nothing goes anywhere"""
    H=30;w_=KF(t,[(0,.5),(6,1.,'out'),(H-2,1.),(H+3,0.,'in'),(99,0.)]);fr=Frame('#000000');c=fr.c;z=1.10+.004*min(t,H);sh=10*w_;c.save();c.translate(960,540);c.scale(z,z);c.translate(-840,-560);behindteeth(c,t,sh,1.12,back_=False)
    v=t-H;sg=.16*math.exp(-max(0,v)*.06)*sin(max(0,v)*.42)
    with nlayerw(c):
        a=-(1.28+.05*sin(t*1.45))*w_+(0 if v<0 else sg);x0,y0=610.,150.
        # his whole weight hangs on it
        n=9;L=215*(1+.10*w_);P=Pen(c,6.,None,2);S=[(x0+sin(a*(i/n)**.6)*0,y0) for i in range(1)];an=pi/2-a*.35
        for i in range(n): S.append((S[-1][0]+cos(an)*L/n,S[-1][1]+sin(an)*L/n));an=pi/2-a*min(1,.45+.75*(i+1)/n)
        d=an;e=S[-1];s=1.12;cx,cy=e[0]+cos(d)*26,e[1]+sin(d)*26;fl=lambda u,o:(cx+cos(d)*u-sin(d)*o,cy+sin(d)*u+cos(d)*o)
        c.save();q=fl(150*s*1.0,0);c.translate(*fl(250*s,0));c.rotate(math.degrees(d-pi/2))
        k=1-w_;jj=3*sin(t*1.46)*w_
        fluff(c,0,0,s,5.4,1,seed=(t//3)%3 if w_>.5 else 1,**{**THIN,'thread':t*.2,'sx':.70+.02*jj},sy=1.12-.06*k,legs=True,mouth='scream' if v<0 else 'gulp' if v<8 else 'flat',m=.9+.1*sin(t),eye=(1.22,1.2) if v<10 else (bl(v,14),)*2,pup=.45 if v<0 else .8,look=(-.2,-.6) if v<6 else KF(v,[(6,(-.2,-.6)),(10,(.75,.35),'io'),(30,(.75,.35))]),turn=.4 if v<8 else 1.,nod=.1,earN=(-.10*w_-.55*k,.1+.6*k,1.2),earF=(.10*w_+.42*k,-.1+.6*k,1.2),hN=(-26,-262+jj,'fist',.2),hF=(34,-266-jj,'fist',-.2),eN=-.6,eF=.6,fN=(-30,20+10*sin(t*1.47)*w_,-.3*w_),fF=(44,18-10*sin(t*1.48)*w_,.3*w_))
        # and the little one holds on to his foot
        c.save();c.translate(20,30);c.rotate(math.degrees(.10*sin(t*1.3)*w_));mote(c,4,96,1.12,5.,1,seed=2,eye=(1.25,1.25) if v<12 else (bl(v,16),)*2,look=(0,-.5) if v<12 else (-.4,-.9),hN=(-16,-94),hF=(26,-96),tuft=(-.2*w_+.3*k,-.1+.6*k,1.25),fN=(-14,8+6*sin(t*1.44)*w_),fF=(20,8-6*sin(t*1.45)*w_));c.restore();c.restore()
        P.shape([(x0-150,y0-80,0),(x0+150,y0-80,0),(x0+96,y0-10),(x0+44,y0+18),(x0-44,y0+18),(x0-96,y0-10)],MOU['gum']);P.tube(S,[60,46,40,38,38,38,40,46,58,66],UV,ends=(False,False));r=44;P.shape([(cx+cos(d+q)*r,cy+sin(d+q)*r) for q in np.linspace(-pi,pi,17)[:-1]],UV);P.fill([fl(-46,-18),fl(-46,18),fl(-8,20),fl(-8,-20)],UV)
        for sg_ in(-1,1): f=fl(14,sg_*30);hand_=[fl(-6+q*17,sg_*(34 if q%2 else 38)) for q in range(3)];[P.shape([(h[0]+cos(d+u)*r1,h[1]+sin(d+u)*r2) for u,r1,r2 in zip(np.linspace(0,2*pi,9)[:-1],[17]*8,[15]*8)],FU,4.4) for h in hand_]      # his fingers round it
        # what does not hold on comes flying in
        for i in range(5):
            u=((t*.045+hs(i,2))%1);X_=1900-2100*u;Y_=430+260*hs(i,3)+40*sin(u*7+i)
            if w_>.6 and i<3: c.save();c.translate(X_,Y_);c.rotate(t*11+60*i);(coin(c,0,0,40,0,.8) if i==0 else brush_(c) if i==1 else specs_(c));c.restore()
    if w_>.05:
        for i in range(26): u=((hs(i,5)+t*(.05+.03*hs(i,6)))%1);X_=1960-2100*u;Y_=180+760*hs(i,7);Y2=Y_+(470-Y_)*u*.7;L_=150+170*hs(i,8);c.drawPath(ribbon([(X_,Y2),(X_-L_*.5,Y2+(470-Y2)*.05),(X_-L_,Y2+(470-Y2)*.1)],[2,9,2],3),fillp('#E3ECF8',.55*w_*sin(pi*u)))
    c.restore();vigh(c,.7);return fr.arr()
def brush_(c): from fishing import brushy;brushy(c,0,130,0,.8,5.)
def specs_(c): from fishing import specs;specs(c,0,0,.3,1.,5.)
SHOTS=[('tickle',78),('cling',48)]
