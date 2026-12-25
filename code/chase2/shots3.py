"""DUST BUNNY, second drawing, recut after Claude B's critique. 452 frames."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ink'))
from fluff2 import *;from vrumm2 import vac,plug,cablep,ENL,EN,END,GU,GUL,GUD,RU,RUL,LA,BR,CR,MO as VMO,ell;from heads import yanked;from fx2 import *;from set2 import *
HO=House([(-9000,WARM),(6100,COOL)],[('lamp',160,690,1.1),('pot',2420,730,1.),('sofa',3150,716,1.05),('shelf',4900,700,1.),('cupb',6700,862,1.)],[(1020,1920),(4560,5200),(8620,9520)],[])
BS,VS=1.30,1.18;LW=4.9
def on2(t): return t-t%2
def shk(t,a,seed=0): return ((hs(t,seed)-.5)*2*a,(hs(t,seed+7)-.5)*2*a)
def begin(cam): fr=Frame();fr.world(cam);HO.back(fr.c,cam);return fr,fr.c
def finish(fr,cam,t,a=.6): HO.front(fr.c,cam);HO.air(fr.c,cam,t,a);fr.end();vignette(fr.c,HO.zone(cam[0]),.5);return fr.arr()
def bun(c,x,y,s=BS,flip=1,t=0,sh=True,**k): sh and shadow(c,x-6*flip,y+2,150*s/1.3*(1-.3*min(1,k.get('up',0)/80.)),17,a=.42);return fluff(c,x,y,s,LW,flip,seed=(t//3)%4,**k)
def vacu(c,x,y,s=VS,t=0,sh=True,up=0.,**k): sh and shadow(c,x+30,y+2,250*(1-.25*min(1,up/90.)),20,a=.45);return vac(c,x,y-up,s,LW,seed=(t//3)%4,**k)
def tip(x,y,s,k,u=290,v=23):
    """a point in the mouth, in the world"""
    a=k['hr'];return x+(k['hx']+u*cos(a)-v*sin(a))*s,y+(k['hy']+u*sin(a)+v*cos(a))*s
W2=lambda x,y,s,q:(x+q[0]*s,y+q[1]*s)
CHEW=dict(mouth='chew',chew=0.,puff=1.,eye=(.05,.05),hN=(22,-62,'fist',-.5),hF=(104,-58,'fist',2.6),eN=.8,eF=-.9,over='F',earN=(-.50,.75,1.),earF=(.46,-.55,1.),bend=.05)
BX0,BY,VX0,VY=1430,962,860,905;CX0,CY0=1716,892
TAILR=[(-420,-420),(-560,-160),(-700,-30),(-1100,-16)]

CLIPS=dict()
def n1(t):
    """awake, rears up, gets fed"""
    cam=KF(t,[(0,(1490,772,1.74)),(15,(1465,766,1.70)),(31,(1190,590,1.12),'io'),(70,(1200,588,1.16))]);fr,c=begin(cam);q=on2(t);ch=2*pi*q/8;b=dict(CHEW);b['chew']=ch;b['sy']=1+.022*sin(ch);b['sx']=1-.018*sin(ch);w=.06*sin(ch-.8);b['earN']=(-.42-w,.6+w,1.);b['earF']=(.46+w,-.55-w,1.);b['thread']=q*.12;b['sway']=.5*sin(ch)
    X,Y=VX0,VY
    H=KF(t,[(0,(70,-64,0.)),(13,(70,-64,0.)),(16,(64,-74,-.05),'io'),(19,(46,-52,.10),'io'),(25,(120,-350,-.28),'io'),(31,(128,-372,.30),'out'),(37,(126,-366,.27)),(40,(92,-404,.16),'out'),(43.4,(88,-408,.14)),(45,(130,-408,.40),'in'),(48,(120,-360,.46),'out'),(56,(112,-370,.42)),(58,(110,-410,.28),'out'),(63,(112,-392,.22)),(70,(124,-384,.30))])
    k=dict(hx=H[0],hy=H[1]+(5*sin(q*.4) if t>31 else 0),hr=H[2],tail=TAILR,plug=False,spin=t*.4,roll=t*.07,pup=.65 if 38<t<44 else 1.)
    k['lamp']=0. if t<8 or t in(9,10) else 1.;ld=KF(t,[(8,.0),(11,.66),(15,.44),(26,.32),(37,.36),(39,.0,'out'),(43,.0),(45,.42),(58,.46),(63,.30),(70,.32)]);k['lid']=(ld,ld);k['lida']=((.30,)*2 if not 38<t<44 else (-.12,)*2)
    k['look']=KF(t,[(8,(.75,.1)),(20,(.8,.0)),(27,(.4,.7)),(37,(.6,.62)),(39,(.55,.5)),(43,(.55,.5)),(47,(.5,.6)),(60,(.1,-.1)),(65,(.6,.6))])
    k['jaw']=KF(t,[(0,.0),(12,.0),(15,.10),(26,.12),(31,.42),(37,.48),(39.5,.10,'out'),(43,.12),(45,1.1,'out'),(47.5,1.),(49,.20,'in'),(56,.20+.05*sin(t*1.45)),(57.5,.85,'out'),(60,.10,'in'),(70,.18)]);k['hd']='side' if t<28 else 'low' if t<44 else '34' if t<59 else 'low'
    if t>=59: k['look']=KF(t,[(59,(.1,-.1)),(63,(.45,.85))]);k['jaw']=KF(t,[(59,.3),(61,.10),(70,.22)])
    if 28<=t<44: k['look']=KF(t,[(28,(.4,.8)),(37,(.5,.86)),(39,(.35,.7)),(44,(.35,.75))])
    k['snarl']=KF(t,[(12,0.),(15,1.),(37,1.),(39,0.),(43,0.),(45,1.)])
    k['bag']=KF(t,[(0,.42),(12,.42),(16,.55),(19,.40),(29,1.22),(37,1.05),(43,1.12),(45,1.45,'out'),(49,1.2),(58,.95),(70,1.08)])+.05*sin(q*.5);k['pole']=KF(t,[(13,0.),(19,.35),(26,-.45),(32,-.18),(44,-.22),(47,-.45),(58,-.05),(70,-.18)]);k['lean']=KF(t,[(13,0.),(18,-.12),(26,.14),(32,.08),(70,.08)]);k['sy']=KF(t,[(13,1.),(18,.90),(23,1.08),(29,1.)]);k['sx']=2-k['sy'];k['bagsway']=.12*sin(q*.35);k['bulge']=1-(t-59)/7. if 59<=t<66 else None
    if t>=65: k['inside']=(('p',.42+.40*min(1,(t-65)/5.),.55,30),)
    up=0.
    if t>=33:                                                # politely, without looking, well away from the ears
        a=KF(t,[(33,(22,-62,-.5)),(36,(-60,-52,.3),'out'),(40,(-152,-206,.1),'back'),(43,(-150,-202,.1)),(45,(-156,-214,.1),'in'),(48,(-196,-262,0.),'in'),(56,(-200,-268,0.)),(58,(-160,-130,0.),'in'),(61,(-128,-70,0.),'out'),(70,(-120,-62,0.))]);b['hN']=(a[0],a[1],'fist' if t<57 else 'open',a[2]);b['eN']=KF(t,[(33,.8),(38,-.9),(46,-.5),(56,0.),(61,.7)]);b['over']='F'
    if t>=45:
        z=KF(t,[(45,0.),(48,1.,'in'),(56,1.14),(58,-.55,'in'),(61,.25,'out'),(64,-.08),(67,0.)]);jj=.05*sin(t*1.46) if 47<t<57 else 0;b['sy']=1+.22*max(0,z)+.27*min(0,z)+jj;b['sx']=1-.11*max(0,z)-.24*min(0,z)-jj;up=70*max(0,z);b['bend']=.05-.30*max(0,z)+.06*min(0,z);b['taper']=.10-.15*max(0,z);b['lean']=-.10*max(0,z)
        if up>4: f=.5+.45*sin(t*1.47);b['fN']=(-30,-4+18*f-10,.5*f);b['fF']=(38,-4+18*(1-f)-10,-.4*(1-f))
    if t>=47: o=KF(t,[(46,.05),(48,1.14,'out'),(57,1.1),(59,.05),(62,1.,'back')]);b.update(eye=(o,o),look=(-.65,-.70) if t<58 else KF(t,[(61,(-.8,.25)),(65,(-.8,.25)),(67,(.05,.05),'out')]),pup=.62 if t<58 else .95,mouth='scream' if t<58 else 'flat',m=.55,puff=0.,earN=KF(t,[(46,(-.42,.6,1.)),(49,(-.30,-.6,1.08)),(58,(-.5,.9,1.)),(61,(-.25,-.3,1.)),(65,(-.40,.4,1.))]),earF=KF(t,[(46,(.46,-.5,1.)),(49,(1.0,.5,1.05)),(58,(.9,-.9,1.)),(61,(.25,.3,1.)),(65,(.42,-.3,1.))]),hF=(116,-40,'rest',0.),eF=-1.,over='')
    shadow(c,CX0,990,84,12,a=.35);infront=33<=t<47;infront and vacu(c,X,VY,t=t,**k);cookie(c,CX0,CY0,100,-.3,2);bun(c,BX0,BY,t=t,up=up,**b);at=lambda q_:W2(BX0,BY,BS,(q_[0],q_[1]-up))
    if t<33: piece(c,*at((66,-64)),42*(1-.12*min(3,t//10)),.1)
    elif t<45: hx_,hy_=at(b['hN'][:2]);piece(c,hx_-8,hy_-34,40,.3+.1*sin(t));t<44 and piece(c,*at((84,-62)),30,.2)
    crumbs(c,[(e,at((60,-60))[0]+20*(hs(e,1)-.5),at((60,-66))[1],(hs(e,2)-.5)*9,-3-4*hs(e,3),3.4+3.4*hs(e,4)) for e in range(0,44,3)],t,floor=BY+6)
    infront or vacu(c,X,Y,t=t,**k);lx,ly=tip(X,Y,VS,k,*((290,23) if k['hd']!='low' else (240,110)))
    if 30<t<38 or t>63:
        for i in range(2): d=(q*5+i*46)%92;drop(c,lx-60+i*44,ly+44+d*d*.045,.9)
    if 43<=t<49: suck(c,lx,ly,.55,t,7,110,.8,5)
    if 45<=t<48: hx_,hy_=W2(BX0,BY,BS,(-162,-244));u=ez('out',(t-44)/2.5);tx_,ty_=tip(X,Y,VS,k,196,56);piece(c,hx_+(tx_-hx_)*u,hy_-34+(ty_-hy_+34)*u,42,t)
    if 57<=t<63: puff(c,lx+4,ly+24,36,(t-57)/6.,3)
    return finish(fr,cam,t)
def n2(t):
    """a look, a drop, and up"""
    q=on2(t) if t<16 else t;cam=KF(t,[(0,(1384,552,1.52)),(16,(1380,546,1.57)),(20,(1330,562,1.02),'in')]);k_=shk(t,5) if t>=20 else (0,0);cam=(cam[0]+k_[0],cam[1]+k_[1],cam[2]);fr,c=begin(cam);bob=5*sin(q*.35)
    k=dict(hd='34',hx=112,hy=-396+bob,hr=.20,jaw=KF(q,[(0,.24),(6,.30),(16,.72,'io')])+.03*sin(q*.5),lid=(.32,.32),lida=(.32,.32),look=(.6,.62),snarl=1.,bag=1.08+.10*sin(q*.33),pole=-.18,lean=.08,tail=TAILR,plug=False,roll=t*.05,bagsway=.1*sin(q*.3),inside=(('p',.82,.55,30),))
    b=dict(mouth='flat',hN=(-112,-38,'rest',.3),hF=(124,-40,'rest',-.2),eN=.8,eF=-.8,bend=.02,thread=q*.1);b['look']=KF(q,[(0,(.05,.05)),(3,(.05,.05)),(7,(-.75,-.80),'io'),(12,(-.75,-.80)),(14,(.05,.0))]);b['pup']=KF(q,[(0,.95),(12,.95),(14,.42,'out')]);o=.05 if t in(2,3) else 1.;o=KF(t,[(12,1.),(14,1.16,'out')]) if t>12 else o;b['eye']=(o,o)
    b['earN']=KF(q,[(0,(-.40,.4,1.)),(8,(-.36,.3,1.)),(13,(-.5,.9,1.)),(16,(-1.25,-.7,.95))]);b['earF']=KF(q,[(0,(.42,-.3,1.)),(8,(.46,-.4,1.)),(13,(.6,-.7,1.)),(16,(1.25,.8,.95))])
    if 14<=t<20: b.update(mouth='wobble',brow=(-.05,-.05),browa=(-.45,.42),hN=(30,-52,'fist',-.4),hF=(96,-52,'fist',2.9),over='F',eN=.7,eF=-.7)
    if 10<=t<14: b['cap']=(0,[5,9,3,-3][t-10],[.1,.16,.06,-.03][t-10])
    if t>=16: s_=KF(t,[(16,0.),(19,-1.,'out'),(21,1.25,'in'),(23,.88),(25,1.04),(27,1.)]);b['sy']=1+.34*s_ if s_>0 else 1+.30*s_;b['sx']=1-.18*s_ if s_>0 else 1-.24*s_;b['taper']=-.10*s_ if s_>0 else .1-.2*s_
    if t>=20: j=1 if t%2 else -1;b.update(mouth='scream',m=1.30,es=1.14,eye=(1.22+.04*j,1.22-.04*j),pup=.34,look=(.05,0.),brow=(.5,.5),browa=(-.35,.3),earN=(-.16+.05*j,-.15,1.42),earF=(.18-.05*j,.1,1.42),hN=(-158,-214+7*j,'open',-.2,1.15),hF=(184,-218-7*j,'open',.2,1.15),eN=-1.,eF=1.,over='',cap=(-6,KF(t,[(20,-24),(23,-150,'out'),(30,-132)]),.4*sin(t)),up=KF(t,[(20,20),(23,92,'out'),(30,82)]),fN=(-38,30+7*j,-.4),fF=(52,30-7*j,.45),bend=-.10)
    if t>=17: hu=ez('out',(t-17)/5.);k.update(hx=112-40*hu,hy=k['hy']-24*hu,hr=.20-.10*hu,jaw=.72-.5*hu,lid=(.32-.24*hu,)*2,lida=(.32-.30*hu,)*2,pup=1-.3*hu,snarl=1-hu)
    vacu(c,VX0,VY,t=t,**k);cookie(c,CX0,CY0,100,-.3,2)
    if t>=20: [dash(c,BX0+cos(a)*270,BY-230+sin(a)*270,BX0+cos(a)*(390+40*(t%2)),BY-230+sin(a)*(390+40*(t%2)),9) for a in np.linspace(-pi*.98,-.02*pi,11)+.06*(t%2)]
    bun(c,BX0,BY,t=t,**b);lx,ly=tip(VX0,VY,VS,k,268,60)
    if t<10: d=max(0,t-5);drop(c,lx+(BX0+4-lx)*min(1,d/4.),min(ly+16+d*d*3.4,BY-228*BS),1.15*(.3+.7*min(1,q/5.)))
    if 10<=t<16: [drop(c,BX0+4+sd*(t-9)*11,BY-236*BS-26*sin((t-9)/7*pi),.35) for sd in(-1,1,.4)]
    return finish(fr,cam,t,.45)
def front(c,x,y,s,op=1.,sw=0.,lid=.3,look=(0,.3),pup=1.,snarl=1.,roll=0.,sl=52.):
    """the hood from the front, screaming at us"""
    c.save();c.translate(x,y);c.scale(s,s);P=Pen(c,5.4/s);h=70+250*op
    # lower jaw: bumper
    P.shape([(-292,10),(-286,h*.7),(-236,h+92),(-120,h+142),(120,h+142),(236,h+92),(286,h*.7),(296,-40,0),(-296,-40,0)],RU);P.line([(-262,h*.66),(-216,h+70),(-112,h+116),(112,h+116),(216,h+70),(262,h*.66)],4.,(.1,.1),RUL)
    M=P.shape([(-262,-60,0),(262,-60,0),(250,h*.62),(200,h+62),(100,h+96),(-100,h+96),(-200,h+62),(-250,h*.62)],VMO)
    def ins():
        cy=h*.40
        for i in range(4): P.stroke(np.array([(cos(t-sw+i*pi/2)*(10+t*56),cy+sin(t-sw+i*pi/2)*(8+t*46)) for t in np.linspace(.2,4.8,30)]),15.,False,(.5,.1),col=('#4B1B33','#5E2238')[i%2])
        P.fill(ell(0,cy,26,22),'#0C0408')
        X=P.shape([(-196,h*.98+6),(-150,h*.72),(0,h*.64),(150,h*.72),(196,h*.98+6),(150,h+70),(-150,h+70)],'#A5323F')
        P.clip(X,lambda:[P.stroke(np.array([(-230+q*52+((roll*52)%52)-16,h+70),(-230+q*52+((roll*52)%52)+4,h*.82),(-230+q*52+((roll*52)%52)+30,h*.60)]),7.,False,(.1,.1),col=BR) for q in range(10)])
    P.clip(M,ins)
    for i in range(9): X=-200+i*50;d=1-abs(i-4)*.06;hh=(64+16*(i%2))*d;P.shape([(X-23,-44,0),(X+23,-44,0),(X+15,hh*.72),(X+2,hh,0),(X-12,hh*.72)],CR)
    for i in range(8): X=-175+i*50;hh=(56+14*((i+1)%2));P.shape([(X-22,h+98,0),(X+22,h+98,0),(X+14,h+92-hh*.7),(X,h+92-hh,0),(X-13,h+92-hh*.7)],CR)
    # hood
    H=P.shape([(-304,-6),(-318,-70),(-262,-158),(-150,-214),(0,-228),(150,-214),(262,-158),(318,-70),(304,-6),(230,-34),(120,-52),(0,-58),(-120,-52),(-230,-34)],EN);P.clip(H,lambda:P.fill([(-330,-44),(-230,-72),(0,-96),(230,-72),(330,-44),(330,30,0),(-330,30,0)],END));P.stroke(cr([(-312,-46),(-230,-72),(0,-96),(230,-72),(312,-46)],False),4.4,False,(.05,.05))
    for sd in(-1,1): [P.line([(sd*(30+i*34),-128-i*5),(sd*(52+i*36),-146-i*8),(sd*(80+i*36),-140-i*2)],5.,(.4,.4)) for i in range(3)] if snarl else None;P.shape(ell(sd*300,-8,25),GUL);P.line([(sd*300-10,-18),(sd*300+10,2)],4.6,(0,0))
    for sd in(-1,1):
        X,Y,r=sd*104,-292,84;P.shape([(X-28,Y+r-8),(X+28,Y+r-8),(X+40,Y+r+40),(X-40,Y+r+40)],GU);P.shape(ell(X,Y,r+14),GUL);e=P.shape(ell(X,Y,r),LA,4.6)
        def eye_(): px,py=X+look[0]*36,Y+look[1]*36;P.fill(ell(px,py,20*pup,27*pup),INK);P.fill(ell(px+7*pup,py-11*pup,5*pup,7*pup),'#FBF7EE');yy=Y-r+2*r*lid;P.fill([(X-150,Y-170,0),(X+150,Y-170,0),(X+150,yy-sd*sl,0),(X,yy-6),(X-150,yy+sd*sl,0)],END);P.line([(X-150,yy+sd*sl),(X,yy-6),(X+150,yy-sd*sl)],6.4,(0,0))
        P.clip(e,eye_)
    c.restore()

def rays(c,x,y,r0,r1,n,seed,col,w=26,a=1.,turn=0.):
    """the same rays all the time, slowly turning: speed without flicker"""
    c.save();c.rotate(turn,x,y);radial(c,x,y,r0,r1,n,seed,col,w,a);c.restore()
def n3(t):
    """the needle, ten frames; the mouth, sixteen"""
    if t<10:
        fr=Frame(GU);c=fr.c;k=shk(t,KF(t,[(3,0.),(6,9.),(10,18.)]));c.save();c.translate(960+k[0],560+k[1]);z=KF(t,[(0,1.),(10,1.10)]);c.scale(z,z);P=Pen(c,5.4);P.fill([(-1000,300),(0,250),(1000,300),(1000,700,0),(-1000,700,0)],GUD)
        for i in range(5): P.line([(560+i*66,-300),(576+i*66,-160)],15.,(.15,.15))
        P.shape(ell(0,0,372),GUL);P.shape(ell(0,0,322),CR)
        for a0,a1,col in((-2.6,-1.35,'#6E9A5E'),(-1.35,-.75,'#E0A93A'),(-.75,.10,'#B8382F')): P.stroke(np.array([(cos(a)*250,sin(a)*250) for a in np.linspace(a0,a1,16)]),44.,False,col=col,swell=0)
        for i in range(10): a=-2.6+i*.3;P.stroke(np.array([(cos(a)*220,sin(a)*220),(cos(a)*282,sin(a)*282)]),7.,False)
        a=KF(t,[(0,-2.55),(1,-2.64),(4.5,.06,'in'),(5.5,-.12),(6.5,.10),(10,.06)])+(.05*(1 if t%2 else -1) if t>5 else 0)
        if 2<=t<=4: c.drawPath(topath(np.array([(0,0)]+[(cos(a-q)*240,sin(a-q)*240) for q in np.linspace(0,1.1,8)])),fillp('#17131C',.22))
        ca,sa=cos(a),sin(a);T=lambda L:[(q[0]*ca-q[1]*sa,q[0]*sa+q[1]*ca,*q[2:]) for q in L];P.shape(T([(-64,-16),(-64,16),(20,17),(256,2,0),(256,-2,0),(20,-17)]),'#B8382F');P.shape(ell(0,0,46),GU)
        if t>=6: [P.stroke(np.array([(150,40),(150+60*cos(q)+10,40+60*sin(q)),(150+130*cos(q+.2),40+130*sin(q+.2)),(150+230*cos(q),40+230*sin(q))]),4.,False,(0,.4)) for q in(-1.2,.2,1.5,2.7)]
        c.restore();vignette(c,WARM,.5);return fr.arr()
    t-=10;fr=Frame('#D98A2E');c=fr.c;op=KF(t,[(0,.0),(2,.0),(4,1.14,'out'),(6,.95),(8,1.03),(16,1.08)]);k=shk(t,13 if t>=3 else 2);z=KF(t,[(0,.92),(2,.88),(4,1.12,'out'),(11,1.22),(16,4.6,'in')])
    if t<3: c.clear(C('#2A141C'));radial(c,960,480,420,1300,26,2,'#4A2028',44)
    else: rays(c,960,520,250+5*t,1400,44,4,'#B4471F',60,1.,.8*t);rays(c,960,520,420+5*t,1400,30,13,'#F3CF7A',24,.8,-.6*t)
    c.save();c.translate(960+k[0],500+k[1]);c.scale(z,z);c.translate(0,-KF(t,[(11,0.),(16,130.)]));front(c,0,24,1.08,max(.0,op),t*.55,.36 if t<3 else .24,(0,.35),1. if t<3 else .6,roll=t*.4);c.restore()
    if t>=3:
        for i in range(15): a=hs(i,3)*2*pi;u=((t-3)*.12+hs(i,5))%1;r=200+900*u*u;c.drawPath(ribbon([(960+cos(a)*r,560+sin(a)*r*.8),(960+cos(a)*(r+90*u+20),560+sin(a)*(r+90*u+20)*.8)],[2,4+13*u],2),fillp('#FFF4DC',.9))
    return fr.arr()

# ------------------------------------------------------------------ 4: the chase, with a story
def bx(t):
    if t<13: return float(BX0)
    if t<16: return KF(t,[(13,1430.),(14,1540.,'lin'),(15,1710.,'lin'),(16,1880.,'lin')])
    if t<44: return 1880+59.5*(t-16)
    return (KF(t,[(66,0.),(69.5,96.,'out'),(73,10.,'io'),(76.5,150.,'out'),(79.5,60.,'io'),(83,236.,'out'),(94,0.,'io')]) if 66<=t<94 else 0.)+KF(t,[(66,4360.),(84,4960.,'lin'),(90,5330.,'lin'),(99,5985.,'lin'),(107,6900.,'lin'),(112,7300.)])
def vx(t):
    if t<30: return KF(t,[(0,860.),(14,860.),(20,1010.,'in'),(30,bx(30)-900,'io')])
    if t<44: return bx(t)-KF(t,[(30,900.),(35,870.),(39,800.,'in'),(41,840.),(44,1040.,'io')])
    return (KF(t,[(66,0.),(69,40.,'out'),(73,-86.,'io'),(76.5,20.),(79.5,-104.,'io'),(83,30.,'out'),(92,0.)]) if 66<=t<92 else 0.)+KF(t,[(66,3180.),(84,3700.,'lin'),(90,3930.,'io'),(100,4830.,'in'),(112,5760.,'lin')])
def camx(t):
    if t<26: return KF(t,[(0,1290.),(13,1300.),(26,bx(26)-300,'io')])
    if t<44: return bx(t)-300
    return KF(t,[(66,4050.),(84,4720.,'lin'),(92,5180.,'io'),(100,5930.,'io'),(106,6110.,'out')])
def runpose(t):
    """full speed, the cookie over his head"""
    a=t*1.35;fl=lambda q:(74*cos(q)+6,-8-38*max(0,sin(q)),-.55*sin(q+.6)-.05);k=.5+.5*sin(2*a)
    return dict(bend=.30,lean=.16+.03*sin(2*a),mouth='scream',m=.80+.12*sin(t),eye=(1.12,1.10),pup=.62,look=(-.92,-.05) if (t//16)%2==0 else (.75,.0),brow=(.25,.25),browa=(-.3,.25),fN=fl(a),fF=fl(a+pi),hN=(-22,-226+8*k,'open',.55),hF=(114,-222+8*k,'open',-.55),eN=-1.35,eF=1.35,over='n',earN=(-1.45+.14*sin(t*1.48),-.45+.35*sin(t*1.44+1),1.12),earF=(-1.22+.14*sin(t*1.45+.8),-.45+.35*sin(t*1.46+2),1.12),sy=1+.05*sin(2*a),sx=1-.04*sin(2*a),up=12+12*abs(sin(a)),cap=(0,-3-5*abs(sin(a)),0.),thread=t*1.1)

TS,TP=28,83
def cupboard_over(c,cam):
    """draws the cupboard again in front of somebody who slides under it; the dark gap stays open"""
    d=dk(862);x=cam[0]+(6700-cam[0])*d;yb=862-138*d;c.save();c.clipRect(skia.Rect(x-40,-2000,x+1090*d,yb+2));HO.thing(c,cam,'cupb',6700,862,1.,COOL);c.restore()
    for X in(26,930):                                        # the legs
        c.save();c.clipRect(skia.Rect(x+(X-8)*d,yb-4,x+(X+96)*d,866));HO.thing(c,cam,'cupb',6700,862,1.,COOL);c.restore()
def n4(t):
    if 44<=t<66: return n4front(t-44)
    sp=1. if 18<t<44 or t>86 else .4 if t>=66 else 0.;k_=shk(t,4*sp);zoom=KF(t,[(0,1.10),(13,1.08),(26,1.16,'io'),(39,1.22),(44,1.14)]) if t<44 else KF(t,[(66,1.22),(82,1.26),(92,1.12,'io'),(112,1.10)]);cam=(camx(t)+k_[0],KF(t,[(0,585.),(14,590.),(26,604.),(33,600.),(38,552.,'io'),(43,590.),(112,600.)])+k_[1],zoom);fr,c=begin(cam);x=bx(t);y,s=BY-4,BS;X=vx(t);g=t/8.*pi;hop=abs(sin(g))*34 if t>16 else 0
    tug=66<=t<84;PX=5010.                                    # the newspaper lies in his way
    if t<TS-5 and t<44: px=bx(TS)-300;shadow(c,px,921,90,9,a=.35);sock(c,px,885,1.0,1.3)
    if 66<=t<76: shadow(c,PX,958,120,10,a=.35);paper(c,[(PX-110,894),(PX+100,880),(PX+130,956),(PX-90,970)])
    # the beast
    if t<18: jaw=KF(t,[(0,.45),(8,1.05,'out'),(13,1.15),(15,.02,'in'),(18,.12)])
    elif t<44: jaw=KF(t,[(31,.10+1.0*abs(sin(31/8.*pi+.6))),(35,.75),(38,1.15,'out'),(39.2,.02,'in'),(42,.14)])+(.05*sin(t*1.47) if t>40 else 0) if t>31 else .10+1.02*abs(sin(g+.6))
    elif t<84: jaw=.10+.05*sin(t*1.48)
    else: jaw=KF(t,[(83,.1),(85,1.1,'out'),(89,.5),(93,.15)])+.18*abs(sin(g))
    if t<20: H=KF(t,[(0,(104,-388,.16)),(8,(56,-420,-.02),'out'),(11,(52,-424,-.04)),(14,(300,-196,.42),'in'),(16,(300,-182,.36)),(20,(230,-146,.05),'out')])
    elif t<44:
        r=(290+22*sin(g),-160-30*abs(sin(g+.5)),.02+.14*sin(g*2+.4));H=KF(t,[(20,(230,-146,.05)),(30,r)]) if t<30 else KF(t,[(31,r),(35,(270,-140,.16),'io'),(38,(330,-318,-.10),'out'),(39.2,(352,-322,.02)),(44,(270,-170,.04),'io')])
    elif t<84: H=(286+10*sin(t*1.3),-196+8*sin(t*1.44),-.10)
    else: r=(290+22*sin(g),-170-24*abs(sin(g)),.04+.10*sin(g*2));H=KF(t,[(83,(286,-196,-.10)),(86,(210,-250,-.34),'out'),(92,r)]) if t<92 else r
    bl=1-(t-TS-1)/9. if TS+1<=t<TS+10 else 1-(t-41)/8. if 41<=t<49 else None;ins=[('p',.82,.55,30)]
    if t>TS+10: ins.append(('s',.60,.75,32))
    if t>49: ins.append(('c',.38,.55,34))
    br=sin(g*2);k=dict(hx=H[0]+shk(t,2)[0]*sp,hy=H[1],hr=H[2],jaw=jaw,lid=(.26,.26),lida=(.34,.34),look=(.8,.1),snarl=1.,bag=(1.0+.16*br) if t>16 else KF(t,[(0,1.05),(8,1.4),(14,.7,'in'),(16,.8)]),bagsway=(.20+.12*br) if t>16 else 0.,pole=KF(t,[(0,-.2),(9,-.5,'out'),(14,.5,'in'),(18,.5)]) if t<18 else (-.35+.08*sin(t*1.1) if tug else .48+.12*br),lean=0. if t<14 else -.10 if tug else .16,wheel=t*1.5 if 14<t<66 or t>86 else t*.35,sx=1+.05*br if t>18 else 1.,sy=1-.05*br if t>18 else 1.,rotb=0 if t<18 else -.04 if tug else .05*sin(g*2),tail=TAILR if t<17 else [(-540,-430-30*sin(g)),(-760,-330+50*sin(g+1)),(-1040,-250-40*sin(g+2)),(-1500,-160)],plug=False,roll=t*.12,inside=ins,bulge=bl)
    k['hd']='34' if t<13 else 'side'
    d1=lambda:vacu(c,X,VY,t=t,up=hop if not tug else 0,**k);lx,ly=tip(X,VY-(hop if not tug else 0),VS,k)
    if t>16 and not tug:
        for i in range(5):
            e=t-(t%3)-i*3;u=(t-e)/15.
            if e>16 and not 44<=e<88: puff(c,vx(e)-130-20*hs(e,1),908,52+20*hs(e,2),u,e)
    bite=2 if t<39 else 3
    if t<4:
        a=KF(t,[(0,(140,-120)),(3,(196,-92),'out')]);cookie(c,CX0,CY0,100,-.3,2);d1();bun(c,x,y+4,t=t,mouth='scream',m=.8,eye=(1.15,1.12),pup=.45,look=(-.6,-.5),brow=(.3,.3),browa=(-.35,.3),earN=(-.9,-.6,1.1),earF=(.7,.6,1.1),hN=(-120,-130,'open',0.),hF=(a[0],a[1],'open',.3),eN=-.8,eF=.5,sy=.94,sx=1.04)
    elif t<13:
        b=runpose(t);b.update(lean=KF(t,[(4,-.04),(9,-.18,'out'),(13,-.22)]),bend=KF(t,[(4,.05),(9,-.20,'out'),(13,-.26)]),legs=False,up=74+7*sin(t*1.45),look=(-.7,-.6),earN=(-1.42+.12*sin(t*1.46),.5,1.05),earF=(1.30+.12*sin(t*1.47+1),-.5,1.05));d1();hx=x+12*sin(t*1.48);ck=KF(t,[(4,(CX0,CY0-40)),(7,(hx+34,y-b['up']*s-323*s),'back')]);shadow(c,hx-6,y+2,150,17);feetwheel(c,hx+8,y+4,1.30,t);cookie(c,*ck,100,t*.1,2);bun(c,hx,y,t=t,sh=False,**b);[puff(c,x-110-40*i-10*(t%3),y-8,42+10*hs(i,t//2),((t+i*2)%7)/7.,i+t//7) for i in range(3)]
    elif t<16:
        d1();[streak(c,1240+70*(t-13)+50*hs(dy,1),x-20,y-dy,w_,cl,t) for dy,w_,cl in((178,170,FU),(92,60,LI),(300,54,PK))]
        with stretch(c,x+40,y-130,0,1.5): b=runpose(t);cookie(c,x+80,y-340*s,100,t*.1,2);bun(c,x+40,y,t=t,**b)
        for i in range(4): puff(c,1310+64*i,y-16-14*(i%2),66,(t-12+i)/12.,i)
    elif t<44:
        b=runpose(t);lp_=(t-19.5)/7.
        if 0<lp_<1: a_=sin(pi*lp_);b.update(up=20+120*a_,fN=(-60-70*a_,-14-20*a_,.75*a_),fF=(70+76*a_,-14-26*a_,-.55*a_),sx=1.+.12*a_,sy=1.-.07*a_,bend=.22,look=(.75,.5),mouth='laugh' if .2<lp_<.85 else 'scream',m=1.1,earN=(-1.2-.35*a_,-.7,1.15),earF=(-.95-.4*a_,-.7,1.15))
        if t<24: [puff(c,1310+64*i,y-16-14*(i%2),66,(t-12+i)/12.,i) for i in range(4)]
        if 38<=t<43: b.update(look=(-.2,-.9),eye=(1.22,1.2),pup=.4,brow=(.45,.45))
        suck(c,lx+10,ly,-.02,t,8,360,.7,5);oy=-338*s-(8 if 36<t<40 else 0)
        for i in range(6): yy=y-50-66*i;L=170+150*hs(i,t//2);x0=x-170-70*hs(i,t//2+4);dash(c,x0-L,yy,x0,yy,6+5*hs(i,2),a=.6)
        if t<39: cookie(c,x+46+4*sin(t),y-b['up']*s+oy,100,-.3+.06*sin(t),bite);bun(c,x,y,t=t,**b);d1()
        else: d1();cookie(c,x+46+4*sin(t),y-b['up']*s+oy,100,-.3+.06*sin(t),bite);bun(c,x,y,t=t,**b)
        if t>=39: crumbs(c,[(39,x-20+40*i-59.5*0,y-335*s,(i-2.5)*5-10,-10-6*hs(i,3),5+4*hs(i,4)) for i in range(6)],t,life=16)
        for i in range(3):
            e=int(t/4)*4-i*4;u=(t-e)/12.;z=hs(e,1)
            if u<1: drop(c,x-60-300*u-40*z,y-380-100*z-130*u+320*u*u,1.0*(1-u*.5),-1.2+1.2*u)
        if TS-5<=t<=TS: u=ez('in',(t-TS+5)/5.);px=bx(TS)-300;sock(c,px+(lx-px)*u,885+(ly-855)*u,1.05*(1-.3*u),1.3*(1-u)+t*.5*u)
    elif t<84:                                               # caught by an ear: rubber
        b=runpose(t);a=KF(t,[(66,0.),(71,0.),(74,1.,'io'),(76,1.),(79,-1.,'io'),(81,1.4,'in'),(84,.6)]);hF=(170+30*max(0,a),-70+60*max(0,a),'open',.4) if t<76 else KF(t,[(76,(200,-10,'fist',.3)),(79,(110,-250,'fist',-.6),'io'),(81,(-60,-262,'open',0.),'in'),(84,(-40,-220,'open',0.))])
        b.update(legs=False,up=74+6*sin(t*1.44),bend=.18+.06*sin(t*1.45),lean=.22,look=(-.95,-.15) if t<71 or t>77 else (.7,.8),eye=(1.18,1.16),pup=.55,mouth='grit' if t<80 else 'scream',m=.8,hN=(-6,-60,'fist',0.),eN=.6,hF=hF,eF=.7 if t<78 else -.7,over='n',earF=(-.9+.1*sin(t*1.46),-.3,1.1),lid=(.0,.0))
        b['hide']='e';e0=bender(b['bend'],210.,0.,b['sx'],b['sy'],-.10,b['lean'])(np.array([[-22.,-192.]]))[0];eb=(x+e0[0]*s,y-b['up']*s+e0[1]*s);mx,my=lx-40,ly-14;dx,dy=mx-eb[0],my-eb[1];L_=hypot(dx,dy);ux,uy=dx/L_,dy/L_;nx,ny=-uy,ux;sg=10*sin(t*1.47)
        P=Pen(c,LW,None,t//3);th=min(1.25,(640./max(300.,L_))**1.25)*KF(t,[(66,1.),(84,.72)]);w_=[(0,17),(.10,24*th**.4),(.35,20*th),(.65,16*th),(.9,13*th),(1.,11)];pt=lambda u,o:(eb[0]+dx*u+nx*(o+sg*sin(pi*u)),eb[1]+dy*u+ny*(o+sg*sin(pi*u)));P.shape([pt(u,o) for u,o in w_]+[pt(u,-o) for u,o in w_[::-1]],FU);P.fill([pt(u,o*.5) for u,o in w_[1:]]+[pt(u,-o*.5) for u,o in w_[1:][::-1]],PK);[P.line([pt(.5+q*.07,-9),pt(.5+q*.07+.012,0),pt(.5+q*.07,9)],2.4,(.4,.4)) for q in(-2,-1,0,1,2)]
        shadow(c,x-6,y+2,150,17);feetwheel(c,x+8,y+4,1.30,t);bun(c,x,y,t=t,sh=False,**b);d1();cookie(c,x+4,y-b['up']*s-62*s,86,-.3+.05*sin(t),3);Pen(c,LW*.9).shape(ellp(x-60,y-b['up']*s-66*s,20,18),FU)
        if t>=76:
            hx_,hy_=W2(x,y-b['up']*s,s,hF[:2]);u=ez('out',(t-81)/2.5) if t>81 else 0;tx,ty=X+(k['hx']+112)*VS,VY+(k['hy']-196)*VS;qx,qy=hx_+(tx-hx_)*u,hy_-30+(ty-hy_+30)*u;w_=60+50*u;r_=t*.9;paper(c,[(qx-w_*cos(.3),qy-60-14*sin(r_)),(qx+w_,qy-66+14*sin(r_)),(qx+w_-10,qy+62),(qx-w_+12,qy+70)])
        for i in range(3):
            e=int(t/4)*4-i*4;u=(t-e)/12.;z=hs(e,1)
            if u<1: drop(c,x+20-200*u+60*z,y-420-60*z-130*u+320*u*u,1.0*(1-u*.5),-1.2+1.2*u)
        [puff(c,x-110-34*i-10*(t%3),y-8,40+10*hs(i,t//2),((t+i*2)%7)/7.,i+t//7) for i in range(3)]
    else:                                                    # free
        b=runpose(t);d1();t>=TP and page(c,X,VY-hop,k,t);sl=KF(t,[(96,0.),(99,.4,'out'),(102,1.,'in')]);snap=math.exp(-(t-84)*.35)*sin((t-84)*1.9) if t<96 else 0.;b['earN']=(-1.3+1.3*snap,-.4+1.6*snap,1.1+.5*abs(snap));b['look']=(-.9,-.1) if t<88 else (.8,.1);b['m']=.8
        y2=y-KF(t,[(99,0.),(107,66.,'lin')]) if t>99 else y
        if sl>0: b.update(sy=1-.62*sl,sx=1+.30*sl,bend=.30*(1-sl),lean=.16+.10*sl,hN=(80+40*sl,-262+190*sl,'flat',0.),hF=(150+70*sl,-258+196*sl,'flat',0.),fN=(-90-60*sl,-20,.5),fF=(-50-50*sl,-8,.2),up=20*(1-sl)+30*sin(pi*min(1,sl)),mouth='grit' if sl>.6 else 'scream',look=(.8,.1),over='',earN=(-1.5,-.2,1.1),earF=(-1.45,-.1,1.1),cap=(0,0,0.),hide='c' if sl>.8 else '')
        ox,oy=(46+4*sin(t),-338*s) if sl<=0 else KF(sl,[(0,(46,-338*s)),(1,(262,-52*s))])
        for i in range(5): yy=y2-50-(66 if sl<.5 else 22)*i;L=170+150*hs(i,t//2);x0=x-190-70*hs(i,t//2+4);dash(c,x0-L,yy,x0,yy,6+5*hs(i,2),a=.6)
        cookie(c,x+ox,y2-b['up']*s+oy,96*(1-.12*sl),-.3+sl*.4,3,sq=1-.52*sl);bun(c,x,y2,t=t,**b);t>=99 and cupboard_over(c,cam)
        if 100<=t<108: [puff(c,x-190-60*i,y2-6,40,((t-100)+i)/9.,i) for i in range(3)]
    return finish(fr,cam,t,.5)
def page(c,X,Y,k,t):
    a=k['hr'];m=lambda u,v:(X+(k['hx']+u*cos(a)-v*sin(a))*VS,Y+(k['hy']+u*sin(a)+v*cos(a))*VS);f=9*sin(t*1.48);paper(c,[m(4+f,-266-f),m(212,-256+f),m(214+f,-132),m(18-f,-130+f)])

def n4front(t):
    """from the front: he runs at us, the mouth fills the picture"""
    fr=Frame(WARM.wall2);c=fr.c;k=shk(t,6);c.save();c.translate(k[0],k[1]);vx_,vy_=960.,400.;P=Pen(c,3.2,None,1)
    c.drawRect(skia.Rect(-60,-60,1980,700),fillp(WARM.dark));[c.drawPath(topath(np.array(q)),fillp(col)) for q,col in(([(0-60,-60),(620,200),(620,470),(-60,1100)],WARM.wall),([(1980,-60),(1300,200),(1300,470),(1980,1100)],WARM.wall2),([(620,200),(1300,200),(1300,470),(620,470)],WARM.deep))]
    for sd in(-1,1):                                         # wall stripes and skirting rush by
        for i in range(9): z=((i/9.+t*.045)%1)**2.2;x0=960+sd*(340+1100*z);h=1.;yt,yb_=200-260*z*1.2,470+630*z*1.1;c.drawPath(topath(np.array([(x0,yt),(x0+sd*(14+130*z),yt-26*z-4),(x0+sd*(14+130*z),yb_+60*z+4),(x0,yb_)])),fillp(WARM.motif if sd<0 else WARM.wall,.38))
        c.drawPath(topath(np.array([(960+sd*340,440),(960+sd*340,470),(960+sd*1100,1168),(960+sd*1100,1000)])),fillp(WARM.base));P.stroke(np.array([(960+sd*340,470),(960+sd*1100,1168)]),4.,False,col=WARM.line)
    F=topath(np.array([(620,470),(1300,470),(2100,1210),(-180,1210)]));c.drawPath(F,fillp(WARM.fl));c.save();c.clipPath(F,doAntiAlias=True)
    for i in range(-9,10): a0,a1=960+i*46,960+i*330;c.drawPath(topath(np.array([(a0,470),(a0+46,470),(a1+330,1210),(a1,1210)])),fillp((WARM.fl2,WARM.fl3,WARM.fl)[i%3]));c.drawPath(topath(np.array([(a0-.8,470),(a0+.8,470),(a1+4,1210),(a1-4,1210)])),fillp(WARM.gap,.9))
    for i in range(3): z=((i/3.+t*.05)%1)**2.4;y0,y1=470+720*z,470+720*min(1,z*1.5+.05);w0,w1=(340+1100*z)*.62,(340+1100*min(1,z*1.5+.05))*.62;c.drawPath(topath(np.array([(960-w0*.2,y0),(960+w0,y0),(960+w1,y1),(960-w1*.2,y1)])),fillp(WARM.flit,.85))
    for i in range(10): z=((hs(i,3)+t*.12)%1)**2.4;yy=470+720*z;xx=960+(hs(i,5)-.5)*2*(340+1100*z);c.drawRect(skia.Rect(xx,yy,xx+60+320*z,yy+2+6*z),fillp(WARM.gap,.85))
    c.restore()
    grab=t>=14;g=t/4.*pi;op=KF(t,[(0,.75),(4,1.0),(8,.8),(12,1.15,'out'),(14,.0,'in'),(16,.06),(22,.05)]);sc=KF(t,[(0,.80),(12,1.16),(14,1.24,'in'),(22,1.30)]);hy_=KF(t,[(0,430.),(12,400.),(14,470.,'in'),(22,474.)])-12*abs(sin(g))
    front(c,960,hy_,sc,max(0,op),t*.5,.24,(0,.55),.8,roll=t*.35)
    sy_=6*sin(t*1.44);bxx=960+46*sin(t*.55)*(0 if grab else 1)-(20 if grab else 0);by=1046-10*abs(sin(t*1.45));s=1.78
    b=dict(bend=.02+.05*sin(t*1.46),mouth='scream',m=.95+.15*sin(t),eye=(1.14,1.12),pup=.55,look=(-.05,-.85) if t>6 else (.0,.1),brow=(.3,.3),browa=(-.35,.3),legs=False,up=96,hN=(-24,-18,'fist',-.2),hF=(108,-18,'fist',2.8),eN=1.,eF=-1.,over='F',earN=(-.55+.10*sin(t*1.47),-.6,1.15),earF=(.50+.10*sin(t*1.48+1),.5,1.15),sway=sin(t),sy=1+.05*sin(t*1.44))
    if grab: st=KF(t,[(14,1.2),(16,1.9,'out'),(18,1.7),(22,2.0)]);b.update(earN=(-.06+.02*sin(t*1.45),.0,st),eye=(1.3,1.28),pup=.32,es=1.08,m=1.2,sy=1.10+.04*sin(t*1.46),look=(0.,-.2))
    c.drawPath(topath(np.array([(bxx-330,1056),(bxx-120,1010),(bxx+210,1014),(bxx+250,1050),(bxx+60,1090),(bxx-220,1104)])),fillp(WARM.deep,.5));feetwheel(c,bxx+10,by+8,1.85,t);fluff(c,bxx,by,s,5.6,seed=(t//3)%4,**b);cookie(c,bxx+42*s,by-96-54*s,118,-.3+.05*sin(t*1.47),3,5.6);[Pen(c,5.2).shape(ellp(bxx+(42+sd*66)*s,by-96-60*s,19*s,17*s),FU) for sd in(-1,1)]
    if t<13:
        for i in range(4): e=int(t/3)*3-i*3;u=(t-e)/10.;z=hs(e,1);u<1 and drop(c,bxx+(z-.5)*380+(z-.5)*400*u,by-470-220*u+300*u*u,1.5*(1-.4*u))
    if t>=14: [dash(c,960+cos(a)*300,300+sin(a)*170,960+cos(a)*(400+30*(t%2)),300+sin(a)*(240+20*(t%2)),10) for a in np.linspace(-pi*.9,-pi*.1,7)] if t<18 else None
    rays(c,960,430,900,1500,26,3,'#FFE9B8',26,.28,.6*t);c.restore();vignette(c,WARM,.6);return fr.arr()

# ------------------------------------------------------------------ 5: the cupboard was not a door
CC=(6110,600,1.10);EDGE=CC[0]+(6700-CC[0])*dk(862)
import vrumm2 as _v
IN3=[('p',.82,.55,30),('s',.60,.75,32),('c',.38,.55,34)]
HO5=House(HO.zones,[q for q in HO.things if q[0]!='cupb'],HO.lights,[])
def cupb5(c,t):
    """hit at the bottom left: leans over, thinks about it, comes back"""
    d=dk(862);u=max(0,t-2);a=4.6*math.exp(-u*.13)*cos(u*.62);a=max(a,-.9);c.save();c.translate(EDGE+1040*d,862);c.rotate(max(0,a));c.translate(-EDGE-1040*d,-862);a<0 and (c.translate(EDGE,862),c.rotate(a),c.translate(-EDGE,-862));HO.thing(c,CC,'cupb',6700,862,1.,COOL);c.restore()
def eyesgap(c,t):
    """two eyes in the dark under the cupboard"""
    if t<28: return
    P=Pen(c,3.6);op=0. if t in(28,35,36) else 1.;up=0.;k_=1.25
    for ex,rx,ry in((EDGE+190,25*k_,27*k_),(EDGE+246,17*k_,23*k_)):
        if op: X=P.shape(ellp(ex,812+up,rx,ry),WH);P.clip(X,lambda:P.fill(ellp(ex-rx*.42,808+up,rx*.34,ry*.44),INK))
        else: P.line([(ex-rx,812),(ex,808),(ex+rx,812)],5.,(.2,.2),WH)
def n5(t):
    S=VS
    if t<2:
        fr=Frame('#F3E6C8' if t==0 else '#17131C');c=fr.c;radial(c,1500,560,120,1800,34,t,'#B4471F' if t==0 else '#F6D24A',90);fr.world(CC);cam=CC;d=dk(862);x=cam[0]+(6700-cam[0])*d;P=Pen(c,6.);P.shape([(x,-300,0),(x+1040*d,-300,0),(x+1040*d,862-138*d,0),(x,862-138*d,0)],'#5E8791' if t==0 else '#F3E6C8');P.shape([(x+26*d,862-140*d,0),(x+112*d,862-140*d,0),(x+86*d,862,0),(x+48*d,862,0)],'#3B5660' if t==0 else '#F3E6C8');burst(c,EDGE-20,560,330+70*t,13,.5,.1,'#F6D24A' if t==0 else '#B8382F',9.,t)
    else:
        k_=shk(t,42*math.exp(-(t-2)*.22));cam=CC;cw=KF(t,[(22,(CC[0],CC[1],CC[2])),(29,(6300,690,1.42),'io'),(40,(6312,694,1.46))]);fr=Frame();c=fr.c;fr.world((cw[0]+k_[0],cw[1]+k_[1],cw[2]));HO5.back(c,CC);cupb5(c,t)
    bon=[(12,0),(17,1),(22,2)];hit=0.
    for T,_ in bon:
        if T<=t<T+5: hit=[1.,.8,-.35,.2,0.][t-T]
    if t<9:
        j=(1 if t%2 else -1)*KF(t,[(2,8.),(9,1.)]);sq=KF(t,[(0,0.),(3,1.,'out'),(5,.86),(9,.92)]);X=EDGE-400+60*sq+j;shadow(c,X+60,907,250,20)
        vac(c,X,VY,S,LW,seed=t//2,hx=40,hy=-9999,sx=1-.14*sq,sy=1+.14*sq,pole=.95,bag=1.5-.2*(t%2),bagsway=.5,lean=.10*sq,nohead=True,tail=[(-420,-560),(-640,-380),(-900,-420),(-1500,-160)],plug=False,wheel=.4,inside=IN3)
        P=Pen(c,LW);n=9
        for i in range(n): u=i/(n-1);x0,x1=X+44,EDGE-80;P.shape(ellp(x0+(x1-x0)*u,VY-112*S,(x1-x0)/n*.8,56*(1.12 if i%2 else .92)),RU)
        kx,ky,ox_,oy_=.46*S,1.30*S,EDGE+84+j*.4,VY-128*S;f_=dict(_v.VB);f_.update(jaw=.02,lid=(0,0),look=(0,0),pup=.45,lamp=1.);_v.head(Pen(c,LW*1.05,lambda X:X*np.array([kx,ky])+np.array([ox_,oy_]),t//2),f_,-350,30,0.)
        if t>=2:
            for i in range(9): a=-pi/2-(i-1)*.36+.4;r=130+66*(t-2);twinkle(c,EDGE-60+cos(a)*r,VY-200+sin(a)*r,(28 if i%2 else 18)*(1-(t-2)/9.),t*.3+i)
            [puff(c,EDGE-60-i*90,905-30*(i%2),74,(t-1)/12.,i) for i in range(4)]
            a=t*.7;qx,qy=EDGE-260-26*(t-2),470-34*(t-2);w_=92;paper(c,[(qx-w_*cos(a*.5),qy-60),(qx+w_*cos(a*.5),qy-50+20*sin(a)),(qx+w_*cos(a*.5),qy+60),(qx-w_*cos(a*.5),qy+66+20*sin(a))])
    else:
        u=min(1.,(t-9)/5.);X=EDGE-400-240*ez('out',u);hopb=24*abs(sin(pi*u*1.5))*(1-u);H=KF(t,[(9,(150,-190,0.)),(13,(160,-94,.05),'in'),(15,(160,-66,.08)),(20,(160,-74,.07))]);sh=KF(t,[(9,.86),(12,1.10),(15,.95),(18,1.)])
        k=dict(hx=H[0]+7*sin(t*.5),hy=H[1]+28*hit,hr=H[2]+.05*sin(t*.5),hd='34',jaw=.34+.3*max(0,hit),dizzy=1.,lid=(0,0),spin=t*.45,sx=sh,sy=2-sh,bag=KF(t,[(9,.9),(14,.45),(34,.55)]),pole=KF(t,[(9,.9),(13,-.35),(17,.55),(22,.30)]),bagsway=.2*sin(t*.6),tail=[(-420,-380),(-560,-160),(-760,-30),(-1300,-16)],plug=False,inside=IN3,roll=t*.02);vacu(c,X,VY,t=t,up=hopb,**k)
        if t<28:
            a=(t-9)*.35;qx,qy=EDGE-470-6*(t-9)+50*sin(a),232+40*(t-9);w_=100
            paper(c,[(qx-w_,qy-30+30*sin(a)),(qx+w_,qy-40-30*sin(a)),(qx+w_+10,qy+40-30*sin(a)),(qx-w_,qy+50+30*sin(a))]) if qy<930 else paper(c,[(qx-110,900),(qx+100,886),(qx+130,956),(qx-90,970)])
        hx_,hy_=X+(k['hx']+112)*S,VY-hopb+(k['hy']-262)*S
        for i,(T,_) in enumerate(bon):
            if T-6<=t<T: d=T-t;plate(c,hx_+10*i,hy_-d*88,74,.2*(1 if i%2 else -1)+d*.12,.34)
            elif i<2 and T<=t<T+9:
                P=Pen(c,3.4)
                for q in range(6): d=t-T;a=-pi*(q+.5)/6;px,py=hx_+cos(a)*(30+30*d),hy_+sin(a)*(20+26*d)+2.6*d*d;r=q+d*.5;P.shape([(px+m[0]*cos(r)-m[1]*sin(r),py+m[0]*sin(r)+m[1]*cos(r),0) for m in((-24,-8),(4,-18),(24,2),(0,16))],'#EDE6D6')
                if t-T<2: burst(c,hx_,hy_,92,9,.5,T,'#F6D24A',4.,T)
            elif i==2 and t>=T: d=min(6,t-T);plate(c,hx_+6*sin(d*1.4)*(1-d/6.),hy_-2,74,.24*sin(d*1.4)*(1-d/6.),.30)
        for i in range(4): a=t*.32+i*pi/2;zz=sin(a);t>14 and twinkle(c,hx_+cos(a)*190,hy_-26+zz*42,22+6*zz,t*.1)
        eyesgap(c,t)
    if t<2: fr.end();return fr.arr()
    HO.air(c,CC,t,.4);fr.end();vignette(c,HO.zone(cam[0]),.5);return fr.arr()
# ------------------------------------------------------------------ 6: how long is a cord?
BC,CK3=9040.,(9268.,892.,96.)
def cool(t):
    ch=.018*sin(t*.35);return dict(bend=-.14,mouth='smirk',lid=(.44,.42),lida=(.05,-.02),look=(-.55,.10),brow=(.02,.22),browa=(.12,-.12),earN=(-.25,-.85+.12*sin(t*.3),1.),earF=(.40,.9+.12*sin(t*.3+1),1.),hN=(-100,-48,'fist',2.2),eN=-1.5,hF=(136,-138,'fist',.4),eF=-.6,sy=1+ch,sx=1-ch,thread=t*.05)
def wheelx(c,x,y,a,tip_=0.):
    """the lost wheel; tip_ 0 = upright, 1 = flat on the floor"""
    r=47*.84*VS*1.25;c.save();c.translate(x,y-r*(1-tip_)-6);c.scale(1,1-.72*tip_);_v.wheel(Pen(c,LW),0,0,r,a);c.restore()
def n6(t):
    r=KF(t,[(4,0.),(12,5.),(22,13.)]) if t<23 else 24*math.exp(-(t-23)*.30) if t<44 else 36*math.exp(-(t-62)*.25) if t>=62 else 0.;k_=shk(t,r);cam=KF(t,[(0,(9010,716,1.66)),(11,(8990,706,1.60)),(20,(8400,570,.94),'io'),(34,(8390,570,.94))]) if t<35 else KF(t,[(35,(8680,690,1.19)),(54,(8700,694,1.24)),(57,(8790,690,1.24),'out'),(66,(8830,670,1.22),'io'),(84,(8960,664,1.30),'io')]);cam=(cam[0]+k_[0],cam[1]+k_[1],cam[2]);fr,c=begin(cam);x,y=BC,BY;b=cool(t-t%2)
    if t<20: b['fF']=(44,-3,-.30*max(0,sin(t*.8)))
    if 6<=t<13: b.update(earN=(-.05,.1,1.12),earF=(.14,-.1,1.12))
    if 13<=t<22: b.update(look=(-.9,.0),lid=(.30,.30))
    if 22<=t<30: w=math.exp(-(t-22)*.3);b.update(earN=(.55+.9*w,.7+.6*w,1.05),earF=(1.0+.5*w,.6,1.05),sway=2.*w,eye=(.05,.05) if t<25 else (1.,1.),bend=-.14+.24*w,cap=(10*w,-8*w,.2*w))   # the wind of it
    if 30<=t<42: b.update(look=(-.9,.12))
    if t>=42:
        a=KF(t,[(42,(-100,-48,2.2)),(45,(-70,-62,1.),'out'),(49,(-128,-150,-.1),'io'),(51,(-120,-148,-.1)),(52.5,(-166,-152,-.05),'in'),(57,(-158,-160,-.1)),(63,(-120,-60,1.)),(66,(-100,-48,2.2))]);b['hN']=(a[0],a[1],'point' if 45<=t<61 else 'fist',a[2]);b['eN']=-.8 if t<61 else -1.5;b['look']=(-.85,.0);b['over']='' if t<61 else ''
    lit=KF(t,[(61,0.),(62,1.),(64,.7),(72,0.)]) if t>=61 else 0.
    if 55<=t<62: b.update(earN=(-1.25,-.5,1.1),earF=(-.85,-.5,1.1),lean=-.10,bend=-.22,sway=-1.2,look=(-.92,0.),lid=(.12,.12))
    if t>=62: w=math.exp(-(t-62)*.16);b.update(earN=(.55+.95*w,.6+.6*w,1.08),earF=(1.0+.5*w,.6,1.08),sway=2.4*w,bend=-.14+.40*w,cap=(14*w,-10*w,.25*w),lid=(.62,.60) if t<72 else (.36,.34),lida=(-.10,.08) if t<72 else (.04,-.02),look=(-.7,.05) if t<76 else (.05,.05),mouth='flat' if t<72 else 'smirk',brow=(-.25,-.25) if t<72 else (.02,.22))
    shadow(c,CK3[0],990,80,12,a=.35);cookie(c,CK3[0],CK3[1],CK3[2],.35+.02*sin(t*.35),3)
    if 11<=t<59:
        X=KF(t,[(11,6900.),(21,8060.),(22,8164.),(24,8126.,'out'),(27,8136.),(54,8136.),(55,8090.),(58,5600.,'in')]);tw=30*math.exp(-(t-22)*.20) if t>=22 else 0.;up=0 if t<16 else KF(t,[(16,0.),(22,150.,'out'),(30,140.),(37,60.),(40,0.,'in'),(42,14.,'out'),(44,0.)]);rb=KF(t,[(16,0.),(22,-.08),(30,-.08),(40,0.)])
        H=KF(t,[(11,(250,-150,0.)),(22,(290,-150,-.04)),(38,(290,-160,-.02)),(44,(270,-176,.05)),(54,(270,-176,.05))]);jaw=1.15 if t<26 else KF(t,[(26,1.15),(27.5,.02,'in'),(30,1.15,'out'),(31.5,.02,'in'),(36,.20),(44,.12)]);look=KF(t,[(33,(.75,.2)),(36,(-.85,-.15),'io'),(41,(-.85,-.15)),(44,(.75,.1),'io')]);ld=KF(t,[(32,.24),(36,.0)]);la=KF(t,[(32,.32),(36,-.25)])
        if t>=44: ld,la=.14,-.35
        q=lambda u:u;pole=KF(t,[(11,.6),(21,.95),(22,1.15),(26,1.05),(40,.9)]);A=(-560,-250);far=(-2400,-150)
        cord=[(A[0]*0+(-380-60*u*0)+(far[0]+380)*u,-330+(far[1]+330)*u+tw*sin(pi*u*4)*cos(t*1.48)) for u in np.linspace(.03,1,16)] if 21<=t<55 else [(-520,-360),(-900,-280),(-1500,-200),(-2400,-150)]
        if t>=35: pole=KF(t,[(35,.10),(54,-.02)]);cord=[(-330,-476),(-480,-470+4*sin(t*1.44)),(-900,-452),(-2000,-420)]
        k=dict(hd='34' if t<22 else 'side',hx=H[0],hy=H[1]+tw*.3*sin(t*1.45),hr=H[2],jaw=jaw,look=look,lid=(ld,ld),lida=(la,la),pup=1. if t<34 else .7,snarl=1. if t<33 else 0.,bag=1.05+(.1*sin(t) if t<33 else 0),pole=pole,bagsway=.35 if t<24 else .1*sin(t*.5),rotb=rb,tail=cord,plug=False,wheel=t*1.6 if t<22 else 35+t*.9 if t<34 else 65,sx=1.06 if 21<t<25 else 1.,sy=.95 if 21<t<25 else 1.,inside=IN3,roll=t*.1 if t<33 else 3.)
        if 22<=t<36:
            for sg in(-1,1): c.save();c.translate(X,VY-up);c.scale(VS,VS);Pen(c,3.).stroke(cr([(px_,py_+sg*tw*2.2*abs(sin(pi*4*i/15.))) for i,(px_,py_) in enumerate([(-380+(far[0]+380)*u,-330+(far[1]+330)*u) for u in np.linspace(.03,1,16)])],False),5.,False,a=.45);c.restore()
        d_=lambda:vacu(c,X,VY,t=t,up=up,sh=up<120,**k)
        if t>=55:
            hx1={55:8900,56:8560,57:7900,58:7000}[int(t)];yanked(c,hx1-1500,hx1,VY+40,1.18,t,LW)
            for i in range(9): yy=430+i*52;dash(c,hx1+40,yy,hx1+260+240*hs(i,t),yy,7,a=.7)
        elif t<21:
            with stretch(c,X,740,0,1.22 if t<18 else 1.08): d_()
            for i in range(9): yy=430+i*52;dash(c,X-560-200*hs(i,t),yy,X+160,yy,7,a=.7)
        else: d_()
    bun(c,x,y,t=t,**b)
    if 52<=t<55: burst(c,8786,756,[70,104,84,44][int(t)-52],9,.45,t,'#F3E6C8' if t<53 else '#F6D24A',4.,3)
    if t>=62:
        for i in range(6): puff(c,8090+100*(i%3)+20*i,925-96*(i//2),140,(t-62-i*.6)/15. if t>=62+i*.6 else -1,i)
        P=Pen(c,3.4)
        for i in range(7): d=t-62;a=-.25-1.0*hs(i,5);v_=34+26*hs(i,2);px,py=8060+cos(a)*v_*d,800+sin(a)*v_*d+1.9*d*d;r=d*.5+i;py<960 and P.shape([(px+m[0]*cos(r)-m[1]*sin(r),py+m[0]*sin(r)+m[1]*cos(r),0) for m in((-24,-9),(24,-9),(24,9),(-24,9))],(GUL,EN,GU)[i%3])
    if t>=66: wx=KF(t,[(66,7700.),(80,8806.,'out'),(82,8784.),(84,8790.)]);shadow(c,wx,962,54,9,a=.35);wheelx(c,wx,962,(wx-7700)/58.)
    if lit>0: c.drawRect(skia.Rect(cam[0]-1200,-900,cam[0]+1200,1500),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(cam[0]-900,0),skia.Point(cam[0]+500,0)],[C('#FFE9A8',.75*lit),C('#FFE9A8',0.)]),BlendMode=skia.BlendMode.kScreen))
    return finish(fr,cam,t,.5)
# ------------------------------------------------------------------ 7: the wheel
WX0=7760.                                                    # where the wreck lies
def wreck(c,t,wake=0.):
    """the monster lies on the floor, lamps out; wake 0..1 = it lifts its head and finds him"""
    u=ez('io',wake);sh=2.5*sin(t*1.46) if 0<wake<.5 else 0;ld=KF(wake,[(0,.0),(.2,.62),(.5,.44),(1.,.28)]);k=dict(hx=150+80*u+sh,hy=-62-170*u,hr=.06-.10*u,jaw=KF(wake,[(0,.10),(.5,.04),(1.,.42)]),hd='34',nowheel=True,rotb=-.055+.055*0,lamp=1. if wake>0 else 0.,lid=(ld,ld),lida=(.32,.32),look=(.9,.0),snarl=1. if wake>.6 else 0.,bag=.30+.75*u,pole=1.25-1.0*u,lean=0.,tail=[(-520,-60),(-760,-20),(-1100,-14)],plug=False,inside=IN3,wheel=0,sy=.94+.06*u,roll=t*.06*u);vacu(c,WX0,VY,t=t,**k)
    P=Pen(c,LW);d=9 if t>=57 else 0;px_=WX0-276;P.tube([(WX0-96,872),(WX0-170,888),(px_+30,900+d)],(16,16,16),GU);P.shape([(px_-58,930),(px_-54,912),(px_+54,912),(px_+60,930)],GU);P.shape([(px_-48,914),(px_-44,894+d),(px_+44,890+d),(px_+48,914)],'#C23A30')
def wheelpath(t):
    """out from behind him, a lazy bow, back to the wreck: x, ground line, size, tip"""
    return KF(t,[(0,(8790.,962.,1.,0.)),(5,(8790.,962.,1.,0.)),(9,(8750.,896.,.92,0.),'io'),(17,(9060.,836.,.82,0.),'lin'),(24,(9340.,832.,.80,0.),'out'),(31,(9080.,806.,.77,0.),'in'),(40,(8400.,840.,.84,0.),'lin'),(50,(7560.,884.,.94,0.),'out'),(53,(7478.,892.,.95,.16),'io'),(55,(7486.,892.,.95,.32)),(57,(7486.,890.,.95,1.),'in'),(200,(7486.,890.,.95,1.))])
def jawshadow(c,x,y,th):
    """what the lamps throw on the wall when a mouth closes in front of them"""
    for sg in(-1,1):
        L=[(-300,-420*0-10),(-40,0)]
        for i in range(9): X=30+i*112;h=(92 if i%2==0 else 70)*(1-.02*i);L+=[(X,4),(X+50,h),(X+100,4)]
        L+=[(1090,-20),(1040,-150),(760,-330),(300,-430),(-300,-420)];ca,sa=cos(th),sin(th);c.drawPath(topath(np.array([(x+q[0]*ca+(q[1])*sa,y-sg*0+(-1 if sg<0 else 1)*(q[0]*sa-q[1]*ca)) for q in L])),fillp('#000000'))
def n7(t):
    tn=t;cam=KF(t,[(0,(9080,664,1.34)),(24,(9040,660,1.32)),(32,(8820,640,1.20),'io'),(48,(7780,660,1.22),'io'),(72,(7810,664,1.30))]) if t<72 else KF(t,[(72,(9040,650,1.34)),(107,(9010,656,1.42))]);k_=shk(t,9*math.exp(-(t-57)*.6)) if 57<=t<64 else (0,0);cam=(cam[0]+k_[0],cam[1]+k_[1],cam[2]);fr,c=begin(cam);x,y,s=BC,BY,BS;q=t-t%2;ch=2*pi*q/8
    wx,wy,wsz,tp=wheelpath(t);path=sum(hypot(wheelpath(i)[0]-wheelpath(i-1)[0],wheelpath(i)[1]-wheelpath(i-1)[1])*(1 if wheelpath(i)[0]>=wheelpath(i-1)[0] else -1) for i in range(1,int(t)+1))
    def wh():
        shadow(c,wx,wy,50*wsz,8,a=.35);c.save();c.translate(wx,wy);c.scale(wsz,wsz);c.translate(-wx,-wy);c.save();c.translate(wx,wy);c.rotate(math.degrees(.10*sin(t*.9))*(1 if t>30 else .4));c.translate(-wx,-wy);wheelx(c,wx,wy,path/58.,tp);c.restore();c.restore()
    if cam[0]<8700: wreck(c,t,KF(t,[(64,.12),(66,.16),(71,1.,'io')]) if t>=64 else 0.)
    if tn>=72: t=tn-5
    if wy<900 or t<8: wh()
    b=dict(CHEW);b['chew']=ch;b['bend']=.02;cy_=KF(t,[(0,-52.),(4,-44.,'out'),(7,-88.,'in'),(10,-54.,'out'),(110,-54.)]);b.update(hN=(-20,cy_-4,'fist',-.3),hF=(120,cy_-2,'fist',2.7),eN=.9,eF=-.9,sway=.5*sin(ch))
    if t<7: b.update(mouth='scream' if t>2 else 'smile',m=.95,puff=0.,eye=(1.1,1.1),look=(.1,.75),sy=KF(t,[(0,1.),(5,1.08),(7,.92,'in')]))
    elif t<76: b.update(sy=1+.025*sin(ch),sx=1-.02*sin(ch))
    else:
        o=KF(t,[(76,.05),(78,1.05,'out')]);b.update(mouth='flat',puff=.0,eye=(o,o),pup=KF(t,[(76,.95),(81,.95),(83,.45,'out')]),look=KF(t,[(78,(.05,.05)),(82,(-.92,-.02),'io'),(86,(-.92,-.02)),(88,(.05,.05),'out')]),earN=KF(t,[(76,(-.50,.75,1.)),(81,(-.30,-.3,1.05)),(87,(-1.2,-.7,.95))]),earF=KF(t,[(76,(.46,-.55,1.)),(81,(.25,.2,1.05)),(87,(1.2,.8,.95))]))
        if t>=87: b.update(mouth='gulp' if t<91 else 'wobble',m=1.,eye=(1.14,1.12),brow=(-.05,-.05),browa=(-.45,.42),cap=(0,-3 if t<91 else 0,0.))
    on=tn>=74;zl=COOL
    if on:                                                   # his two lamps find him: two circles on the wall, and a shadow
        gr=KF(t,[(69,.55),(72,1.06,'out'),(74,1.)]);sw=8*sin(t*.35);U2=skia.Path()
        for cx_,cy2,r_ in((x-70+sw,560,350*gr),(x+300+sw,590,330*gr)): U2=skia.Op(U2,circle(cx_,cy2,r_*1.12,r_),skia.kUnion_PathOp)
        c.save();c.clipRect(skia.Rect(-1e5,-2000,1e5,Y0));c.drawPath(U2,fillp('#E9D27C',.90));c.save();c.clipPath(U2,doAntiAlias=True);c.saveLayer(None,skia.Paint(Alphaf=.62,ColorFilter=skia.ColorFilters.Blend(C('#1F3A3C'),skia.BlendMode.kSrcIn)));fluff(c,x+190,Y0+236,s*1.62,LW,seed=(t//3)%4,**{**b});t>=79 and jawshadow(c,x-520,Y0-230,KF(t,[(79,1.05),(86,.62,'io'),(88,.60),(92,.20,'in'),(94,.24),(200,.24)]));c.restore();c.restore();c.restore()
        c.save();c.clipRect(skia.Rect(-1e5,Y0,1e5,2000));[c.drawPath(topath(np.array([(x-1500,770+q),(x-1500,800+q),(x+620,1010+q*2.2),(x+760,Y0+4+q*.4)])),fillp('#E9D27C',.55)) for q in(0,60)];c.restore()
    bite=3
    if cam[0]>8300:
        bun(c,x,y,t=t,**b);cookie(c,x+50*s,y+(cy_)*s+18,96,.35,bite);[Pen(c,LW*.9).shape(ellp(x+(50+sd*70)*s,y+cy_*s+6,19*s,17*s),FU) for sd in(-1,1)]
        if t>=7: crumbs(c,[(7,x+66+36*(i-3.5),y-86*s,(i-3.5)*3.2,-9-5*hs(i,3),4.4+3.4*hs(i,4)) for i in range(8)]+[(e,x+66+26*(hs(e,1)-.5),y-84*s,(hs(e,2)-.5)*9,-3-4*hs(e,3),3.4+3.4*hs(e,4)) for e in range(10,76,4)],t,floor=y+6,life=22)
    if not (wy<900 or t<8): wh()
    if 57<=t<61: [dash(c,7486+cos(a)*90,884+sin(a)*60,7486+cos(a)*(130+14*(t-57)),884+sin(a)*(96+12*(t-57)),7) for a in np.linspace(-pi,0,7)]
    if on: c.drawRect(skia.Rect(cam[0]-1200,-900,cam[0]+1200,1500),skia.Paint(Color=C('#FFDD88',.16),BlendMode=skia.BlendMode.kOverlay))
    HO.air(c,cam,t,.4);fr.end();vignette(c,COOL,.5)
    if t>=92:
        r=KF(t,[(92,1300.),(98,235.,'out'),(102,226.),(105,0.,'in')]);ex,ey=(x+34-cam[0])*cam[2]+960,(y-128*s-cam[1])*cam[2]+540;p=skia.Path();p.addRect(skia.Rect(-10,-10,W+10,H+10));p.setFillType(skia.PathFillType.kEvenOdd);r>0 and p.addCircle(ex,ey,r);c.drawPath(p,fillp('#000000'))
    return fr.arr()
def R_soft(h,a,b): return skia.Paint(AntiAlias=True,Color=C(h,a),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,b),BlendMode=skia.BlendMode.kScreen)
SHOTS=[('n1',70),('n2',30),('n3',26),('n4',112),('n5',40),('n6',84),('n7',112)]
