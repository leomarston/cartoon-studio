"""DUST BUNNY, the chase test. Seven shots, wordless."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ink'))
from fluff import *;from vrumm import *;from fx import *;import room as R
RM=None
def rm():
    global RM
    RM=RM or R.Room();return RM
def on2(t): return t-t%2
def sg(k): return dict(k)
def upd(d,**k): return {**d,**k}
def shake(t,a,seed=0): return ((hs(t,seed)-.5)*2*a,(hs(t,seed+7)-.5)*2*a)
def shadow(c,x,y,rx,ry=26,a=.5): R.ground(c,x,y,rx,ry,a)
def bounce(t,p=8.): return abs(sin(pi*t/p))
MUNCH=dict(mouth='chew',chew=0.,eye=(.05,.05),earL=(-.42,-.35,1.),earR=(.55,.35,1.),armL=(-40,-86,'fist',0.),armR=(46,-84,'fist',0.),bendL=1.2,bendR=-1.2,cap=(0,0,-.12),turn=-.10)
HB=(1560,985,1.52);HV=(690,900,1.22);CK=(1262,884,112)
def held(c,x,y,s,bite=0,r=40,w=5.5):
    """both hands in front of the piece"""
    piece(c,x+3*s,y-94*s,r*s*(1-.12*bite),.1,w);[Ink(c,w).shape(circle(x+sd*48*s+3*s,y-90*s,18*s,16*s),FUR,FURS,None,(-4,-5)) for sd in(-1,1)]
# ------------------------------------------------------------------ 1: somebody wakes up behind the cookie
def s1(t):
    fr=Frame();c=fr.c;cam=KF(t,[(0,(1360,800,1.60)),(26,(1330,790,1.56)),(46,(975,560,1.),'io'),(92,(985,556,1.02))]);fr.world(cam);rm().draw(c);q=on2(t)
    x,y,s=HB;b=dict(MUNCH);ch=2*pi*q/8;b['chew']=ch;b['sy']=1+.025*sin(ch);b['sx']=1-.02*sin(ch);wag=.07*sin(ch);b['earL']=(-.42-wag,-.35,1.);b['earR']=(.55+wag,.35,1.)
    up=0
    if t>=48:                                                # politely, without looking: do you want a piece?
        a=KF(t,[(48,(-40,-86)),(52,(-58,-70),'out'),(57,(-46,-318),'back'),(61,(-46,-312)),(65,(-52,-330),'in'),(68,(-100,-352),'in'),(76,(-104,-360)),(78,(-120,-150),'in'),(82,(-96,-60),'out')]);b['armL']=(*a,'fist' if t<66 else 'open' if t>76 else 'fist',0.);b['bendL']=KF(t,[(48,1.2),(54,-.6),(66,-.2),(76,0.),(82,1.)])
    if 64<=t:                                                # the arm goes in, and the rest nearly too
        k=KF(t,[(64,0.),(68,1.,'in'),(76,1.12),(78,-.55,'in'),(82,.25,'out'),(86,-.08),(90,0.)]);j=(sin(t*2.6)*.05 if 67<t<77 else 0);b['sy']=1+.36*max(0,k)+.45*min(0,k)*.6+j;b['sx']=1-.17*max(0,k)-.40*min(0,k)*.6-j;up=62*max(0,k);b['up']=0;b['lean']=-.16*max(0,k)
        if up>4: f=.5+.4*sin(t*2.4);b['footL']=(-40,-6-14*f,-.5*f);b['footR']=(34,-6-14*(1-f),.5*(1-f))
    if t>=66: o=KF(t,[(66,0.05),(68,1.18,'out'),(77,1.15),(80,.05),(83,1.,'back')]);b['eye']=(o,o);b['look']=(-.45,-.15) if t<78 else (0,.05);b['pup']=.62 if t<78 else .9;b['mouth']='o' if t<78 else 'flat';b['earL']=KF(t,[(66,(-.5,-.3,1.)),(69,(-.9,.2,1.05)),(78,(-.7,.6,1.)),(82,(-.25,-.25,1.)),(86,(-.42,-.1,1.))]);b['earR']=KF(t,[(66,(.55,.35,1.)),(69,(1.1,.4,1.05)),(78,(.9,-.6,1.)),(82,(.25,.3,1.)),(86,(.45,.1,1.))])
    shadow(c,x+8,y+2,240-60*min(1,up/60),28,.5);R.cookie(c,CK[0],CK[1],CK[2],-.25,2);bunny(c,x,y-up,s,7.,**b)
    if t<48: held(c,x,y,s,min(3,t//16))
    elif t<64: ax,ay=b['armL'][:2];piece(c,x+(ax+2)*s,y+(ay-26)*s,34*s,.3+.1*sin(t));Ink(c,5.).shape(circle(x+(ax)*s,y+(ay+2)*s,17*s,15*s),FUR,FURS,None,(-4,-5));piece(c,x+3*s,y-94*s,27*s,.1);Ink(c,5.5).shape(circle(x+50*s,y-88*s,18*s,16*s),FUR,FURS,None,(-4,-5))
    ev=[(e,x+20*(hs(e,1)-.5),y-120,(hs(e,2)-.5)*9,-3-4*hs(e,3),4+4*hs(e,4)) for e in range(0,64,3)];crumbs(c,ev,t,floor=y+8+0,life=20)
    # the thing that was only a vacuum cleaner
    X,Y,S=HV;H=KF(t,[(0,(905,846,.02)),(22,(905,846,.02)),(27,(888,858,.10),'io'),(31,(862,850,.10)),(35,(1000,520,-.42),'in'),(39,(1130,318,-.18)),(46,(1346,330,.56),'out'),(55,(1322,346,.50)),(58,(1300,318,.42),'out'),(61,(1290,300,.36)),(64,(1322,352,.54),'in'),(67,(1346,372,.58),'out'),(76,(1338,352,.55)),(78,(1300,300,.35),'out'),(84,(1312,318,.42)),(92,(1322,330,.48))])
    lamp=0. if t<16 or t in(17,18) else 1.;lid=KF(t,[(16,.0),(19,.62),(24,.42),(40,.30),(54,.34),(56,.0,'out'),(61,.0),(64,.40),(78,.45),(84,.28),(92,.30)]);jaw=KF(t,[(0,.02),(22,.02),(26,.10),(40,.12),(47,.55),(55,.60),(58,.12,'out'),(61,.15),(63.5,1.,'out'),(66,.95),(68,.16,'in'),(76,.18+.05*sin(t*2)),(77,.8,'out'),(80,.10,'in'),(92,.16)]);look=KF(t,[(16,(.75,.15)),(30,(.8,.0)),(40,(.4,.7)),(55,(.6,.62)),(58,(.65,.35)),(61,(.65,.35)),(66,(.55,.6)),(80,(.1,-.1)),(86,(.6,.6))])
    lick=KF(t,[(82,0.),(85,1.,'out'),(89,.9),(92,0.)]);bl=(t-79)/13. if 79<=t<92 else (None);bl=None if bl is None else 1-bl
    ln=KF(t,[(22,0.),(28,-.10),(36,.10),(46,.04)]);sy=KF(t,[(22,1.),(28,.90),(34,1.07),(40,1.)])
    shadow(c,X,Y+2,330,34,.5);vacw(c,X,Y,S,H[0],H[1],H[2],w=7.5,jaw=jaw,lamp=lamp,lid=max(0,lid),lida=.30 if not 55<t<62 else 0.,look=look,pup=1. if not 55<t<62 else .7,tail=[(-250,-60),(-400,-10),(-620,-30),(-900,-10)],plug=False,swirl=t*.5,tongue=lick,bulge=bl,lean=ln,sy=sy,sx=2-sy,slack=KF(t,[(0,.9),(31,.9),(35,.55),(40,.8),(47,1.15)]))
    if 45<t<56 or t>84:                                      # drool
        lx,ly=lips(H[0],H[1],H[2],S,1,190,50)
        for i in range(2): d=(q*5+i*46)%92;Ink(c,4.5).shape(tf(curve([(0,-20,0),(10,3),(0,13),(-10,3)]),1.05,dx=lx-46+i*52,dy=ly+d*d*.045),'#BFF0FF')
    if 62<=t<68: lx,ly=lips(H[0],H[1],H[2],S);suck(c,lx,ly,.55,t,7,120,.8,5)
    if 64<=t<67: lx,ly=lips(H[0],H[1],H[2],S,1,120);u=(t-63)/4.;px,py=x+(-46)*s,y-338*s;piece(c,px+(lx-px)*u,py+(ly-py)*u,34*s*(1-.35*u),t)
    if 77<=t<83: puff(c,1470,560,40,(t-77)/6.,3)
    fr.end();return fr.arr()
# ------------------------------------------------------------------ 2: the slow look, and the take
def s2(t):
    fr=Frame();c=fr.c;cam=KF(t,[(0,(1430,632,1.55)),(33,(1425,622,1.62)),(36,(1440,530,1.0),'in')]);k=shake(t,5) if t>=36 else (0,0);fr.world((cam[0]+k[0],cam[1]+k[1],cam[2]));rm().draw(c);q=on2(t) if t<33 else t
    X,Y,S=HV;bob=6*sin(q*.35);H=KF(t,[(0,(1286,424,.42)),(33,(1296,432,.42))]);H=(H[0],H[1]+bob,H[2]);x,y,s=HB
    b=dict(BASE,turn=-.08,mouth='flat',armL=(-112,-46,'open',0.),armR=(112,-46,'open',0.),bendL=.5,bendR=-.5,cap=(0,0,-.12))
    b['look']=KF(q,[(0,(0,.05)),(8,(0,.05)),(17,(-.55,-.85),'io'),(26,(-.55,-.85)),(28,(0,.0))]);b['pup']=KF(q,[(0,.95),(26,.95),(29,.42,'out')]);o=1. if t not in(6,7) else .05;o=KF(t,[(27,o),(29,1.22,'out')]) if t>27 else o;b['eye']=(o,o)
    b['earL']=KF(q,[(0,(-.42,-.1,1.)),(18,(-.36,-.1,1.)),(27,(-.5,-.5,1.)),(31,(-1.5,-.4,.95))]);b['earR']=KF(q,[(0,(.45,.1,1.)),(18,(.5,.1,1.)),(27,(.6,.5,1.)),(31,(1.5,.4,.95))])
    if 29<=t<36: b['mouth']='wobble';b['brow']=(-.35,-.35);b['browa']=(-.35,.35);b['sweat']=.25
    if 20<=t<24: b['cap']=(0,[5,9,3,-3][t-20],-.12+[.1,.16,.06,-.03][t-20])
    if t>=32: sq=KF(t,[(32,0.),(35,-1.,'out'),(37,1.25,'in'),(39,.88),(41,1.04),(43,1.)]);b['sy']=1+.40*sq if sq>0 else 1+.34*sq;b['sx']=1-.20*sq if sq>0 else 1-.26*sq
    if t>=36:
        j=1 if t%2 else -1;b.update(mouth='scream',m=1.25,pup=.30,eye=(1.42+.04*j,1.42-.04*j),look=(0,0),brow=(.9,.9),browa=(-.3,.3),earL=(-.12+.05*j,.0,1.5),earR=(.14-.05*j,.0,1.5),spike=2.3,cap=(0,KF(t,[(36,-30),(39,-205,'out'),(46,-185)]),.3*sin(t)),armL=(-168,-250+8*j,'open',0.,1.15),armR=(168,-250-8*j,'open',0.,1.15),bendL=-1.,bendR=1.,sweat=.5+.1*(t-36),up=KF(t,[(36,20),(39,92,'out'),(46,84)]),footL=(-56,-70+8*j,-.6),footR=(56,-70-8*j,.6))
    else: b['up']=0
    shadow(c,x+8,y+2,240 if t<36 else 170,28,.5);R.cookie(c,CK[0],CK[1],CK[2],-.25,2)
    if t>=36: [dash(c,x+cos(a)*330,y-250+sin(a)*330,x+cos(a)*(470+40*(t%2)),y-250+sin(a)*(470+40*(t%2)),12) for a in np.linspace(-pi*.98,-.02*pi,11)+.06*(t%2)]
    if t<34: v=lambda:vacw(c,X,Y,S,H[0],H[1],H[2],w=7.,jaw=.46+.03*sin(q*.5),lid=.30,look=(.55,.68),tail=None,swirl=t*.4,tongue=0.)
    else: hu=ez('out',(t-33)/4.);v=lambda:vacw(c,X,Y,S,H[0]+(1300-H[0])*hu,H[1]+(300-H[1])*hu,H[2]+(.40-H[2])*hu,w=7.5,jaw=.25,lid=.10,lida=.05,pup=.7,look=(.6,.5),tail=[(-250,-60),(-400,-10),(-620,-30),(-900,-10)],plug=False)
    v();bunny(c,x,y,s,7.,**b)
    if t<21:
        lx,ly=lips(H[0],H[1],H[2],S,1,206,44);d=max(0,t-14);yy=min(ly+18+d*d*1.4,y-246*s);xx=lx+(x+2-lx)*min(1,d/6.);k=.3+.7*min(1,q/12.);t<20 and Ink(c,4.5).shape(tf(curve([(0,-24,0),(12,4),(0,16),(-12,4)]),1.15*k,dx=xx,dy=yy),'#BFF0FF')
    if 20<=t<26: [Ink(c,3.5).shape(circle(x+4+sd*(t-19)*11,y-246*s-26*sin((t-19)/7*pi),5,6),'#BFF0FF') for sd in(-1,1,.4)]
    fr.end();return fr.arr()
# ------------------------------------------------------------------ 3: the needle goes into the red; the scream
def s3(t):
    if t<13:
        fr=Frame('#FF3B30');c=fr.c;k=shake(t,KF(t,[(4,0.),(9,10.),(13,18.)]));c.save();c.translate(960+k[0],560+k[1]);z=KF(t,[(0,1.),(13,1.10)]);c.scale(z,z);I=Ink(c,11.)
        c.drawPath(ribbon([(-900,-330),(-500,-430),(-200,-456)],[8,40,8]),fillp('#FFFFFF',.85));I.shape(circle(0,0,372),CHR,CHRD,None,(-16,-18));I.shape(circle(0,0,322),CR,CRD,8.,(-14,-16))
        for a0,a1,col in((-2.6,-1.35,'#38B86B'),(-1.35,-.75,'#FFC928'),(-.75,.10,'#E8232B')): c.drawPath(ribbon([(cos(a)*250,sin(a)*250) for a in np.linspace(a0,a1,12)],[46]*12,3,False),fillp(col))
        for i in range(10): a=-2.6+i*.3;I.line([(cos(a)*220,sin(a)*220),(cos(a)*280,sin(a)*280)],9)
        a=KF(t,[(0,-2.55),(2,-2.62),(6,.06,'in'),(7,-.12),(8,.10),(9,-.02),(13,.10)])+(.05*(1 if t%2 else -1) if t>6 else 0)
        if 3<=t<=6: c.drawPath(poly([(0,0)]+[(cos(a-q)*240,sin(a-q)*240) for q in np.linspace(0,.9,8)],0),fillp('#1B0F22',.25))
        n=ribbon([(-60*cos(a),-60*sin(a)),(0,0),(250*cos(a),250*sin(a))],[34,40,6],6);I.shape(n,RED,REDD,8.,(-4,-6));I.shape(circle(0,0,46),HOSE,HOSED,8.,(-8,-9))
        if t>=8: [I.line([(150,40),(150+60*cos(q)+10,40+60*sin(q)),(150+130*cos(q+.2),40+130*sin(q+.2)),(150+230*cos(q),40+230*sin(q))],6,'#FFFFFF') for q in(-1.2,.2,1.5,2.7)]
        c.restore();return fr.arr()
    t-=13;fr=Frame('#FFB52E');c=fr.c;op=KF(t,[(0,.10),(3,.02),(6,1.16,'out'),(8,.96),(10,1.04),(22,1.10)]);k=shake(t,14 if t>=5 else 2);z=KF(t,[(0,1.0),(3,.94),(6,1.18,'out'),(17,1.30),(22,4.8,'in')])
    if t<5: c.clear(C('#5E1526'));radial(c,960,480,420,1300,26,2,'#7E2030',44)
    else: radial(c,960,520,250,1400,44,t//2,'#FF5A24',60);radial(c,960,520,420,1400,30,t//2+9,'#FFF0A0',26)
    c.save();c.translate(960+k[0],470+k[1]);c.scale(z,z);c.translate(0,-KF(t,[(17,0.),(22,110.)]));front(c,0,30,1.12,max(.0,op),t*.55,.34 if t<5 else .22,8.,(0,.35),1. if t<5 else .55);c.restore()
    if t>=5:                                                 # spit and wind towards us
        for i in range(16): a=hs(i,3)*2*pi;u=((t-5)*.12+hs(i,5))%1;r=200+900*u*u;c.drawPath(ribbon([(960+cos(a)*r,560+sin(a)*r*.8),(960+cos(a)*(r+90*u+20),560+sin(a)*(r+90*u+20)*.8)],[3,5+16*u],2),fillp('#FFFFFF',.9))
    return fr.arr()

# ------------------------------------------------------------------ 4: the chase
def bx(t): return 1560. if t<13 else KF(t,[(13,1560.),(14,1660.,'lin'),(15,1800.,'lin'),(16,1930.,'lin')]) if t<16 else 1930+59.5*(t-16)
def vx(t): return KF(t,[(0,690.),(14,690.),(20,900.,'in'),(30,bx(30)-1050,'io')]) if t<30 else bx(t)-1050
def camx(t): return KF(t,[(0,975.),(13,975.),(26,bx(26)-330,'io')]) if t<26 else KF(t,[(82,bx(82)-330),(95,6080.,'out')]) if t>82 else bx(t)-330
TS,TD,TP=38,52,72                                           # sock, duck, newspaper arrive
def mouthpos(t):
    g=t/8.*pi;X=vx(t);hop=abs(sin(g))*44 if t>16 else 0;return X,900-hop,g
def run(t,b):
    """the bunny at full speed, cookie over his head"""
    a=t*1.35;fl=lambda q:(72*cos(q),-14-34*max(0,sin(q)),-.5*sin(q+.6)-.1);b.update(turn=.45,lean=.30,mouth='scream',m=.75+.12*sin(t),eye=(1.18,1.18),pup=.6,look=(-.8,.05) if (t//16)%2==0 else (.6,.0),footL=fl(a),footR=fl(a+pi),armL=(-66,-250,'open',0.),armR=(84,-250,'open',0.),bendL=-.55,bendR=.55,back=True,earL=(-1.45+.16*sin(t*1.9),.18*sin(t*1.9+1),1.15),earR=(-1.30+.16*sin(t*1.9+.8),.2*sin(t*1.9+2),1.15),sy=1+.05*sin(2*a),sx=1-.04*sin(2*a),spike=1.5,up=14+10*abs(sin(a)),cap=(0,-4-5*abs(sin(a)),-.15));return b
def s4(t):
    fr=Frame();c=fr.c;sp=1. if 18<t<86 else 0.;k=shake(t,5*sp);cam=(camx(t)+k[0],560+k[1],1.);fr.world(cam)
    if sp and t>20:                                          # the room smears past
        for i,a in((-24,.34),(24,.34)): pass
    rm().draw(c,20<t<90);x=bx(t);y,s=985,1.52;X,Y,g=mouthpos(t);S=1.22;b=dict(BASE);shx=shake(t,3)
    # what lies about
    for (px,py,T0,fn) in ((bx(TS)-330,905,TS,'sock'),(bx(TD)-330,930,TD,'duck'),(bx(TP)-160,940,TP,'paper')):
        if t<T0-5: (sock(c,px,py-20,1.15,1.3) if fn=='sock' else duck(c,px,py-30,1.15,0) if fn=='duck' else paper(c,[(px-110,py-46),(px+100,py-60),(px+130,py+16),(px-90,py+30)]));
    # the vacuum
    jaw=KF(t,[(0,.4),(8,.95,'out'),(13,1.),(15,.0,'in'),(18,.1)]) if t<18 else (.12+.86*abs(sin(g+.6)) if t<TP else .30+.2*abs(sin(g)))
    if t<20: H=KF(t,[(0,(1300,300,.40)),(8,(1236,214,.12),'out'),(11,(1236,214,.12)),(14,(1420,640,.55),'in'),(16,(1410,626,.50)),(20,(1500,640,.18),'out')])
    else: H=KF(t,[(20,(vx(20)+600,640,.18)),(30,(X+640,560,.10))]) if t<30 else (X+640+34*sin(g*1.0),560-46*abs(sin(g+.5)),.10+.16*sin(g*2+.4))
    lid=.24;look=(.8,.2);ln=.0 if t<16 else .16;rot=0 if t<18 else .07*sin(g*2)
    if t>=88: H=(H[0]+KF(t,[(88,0.),(96,90.)]),H[1]+30,.05);jaw=.2
    bl=None
    for T0 in(TS,TD+22):
        if T0+1<=t<T0+13: bl=1-(t-T0-1)/12.
    d1=lambda:(shadow(c,X,902,330*(1-.2*abs(sin(g)) if t>16 else 1),32,.45),vacw(c,X,Y,S,H[0]+shx[0]*sp,H[1],H[2],w=7.5,rot=rot,jaw=jaw,lid=lid,look=look,lean=ln,sx=1+.06*sin(g*2) if t>18 else 1.,sy=1-.06*sin(g*2) if t>18 else 1.,wheel=t*1.7 if t>14 else 0,tail=[(-250,-60),(-400,-60-40*sin(g)),(-620,-30+40*sin(g+1)),(-1100,-10)] if t>16 else [(-250,-60),(-400,-10),(-620,-30),(-900,-10)],plug=False,swirl=t*.8,bulge=bl,slack=.95))
    if t>16:
        for i in range(5):                                   # dust behind the wheels
            e=t-(t%3)-i*3;u=(t-e)/15.
            if e>16: puff(c,vx(e)-150-20*hs(e,1),905,62+22*hs(e,2),u,e)
    # the bunny
    if t<4: a=KF(t,[(0,(-118,-120)),(3,(-172,-100),'out')]);b.update(mouth='scream',m=.9,eye=(1.2,1.2),pup=.4,look=(-.5,-.3),armL=(a[0],a[1],'open',0.),earL=(-.9,-.2,1.1),earR=(1.,.3,1.1),sy=.94,sx=1.04,turn=-.15);R.cookie(c,CK[0],CK[1],CK[2],-.25,2)
    if t<4: shadow(c,x,y+2,240,28,.5);d1();bunny(c,x,y,s,7.,**b)
    elif t<13:                                               # legs first, body later
        u=(t-4)/9.;b=run(t,b);b.update(lean=KF(t,[(4,-.10),(9,-.26,'out'),(13,-.30)]),legs=False,up=64+7*sin(t*2.6),look=(-.6,-.5),turn=.25,earL=(-.5+.2*sin(t*2.),-.2,1.1),earR=(.4+.2*sin(t*2.+1),.2,1.1));shadow(c,x,y+2,220,28,.5);d1();hx=x+14*sin(t*1.7);R.cookie(c,*KF(t,[(4,(1300,820)),(7,(hx+14,y-392*s),'back')]),CK[2],t*.1,2);feetwheel(c,hx+4,y+8,1.42,t,4);bunny(c,hx,y,s,7.,**b);[puff(c,x-120-40*i-10*(t%3),y-10,46+10*hs(i,t//2),((t+i*2)%7)/7.,i+t//7) for i in range(3)]
    elif t<16:                                               # gone: only a streak and a cap in the air
        d1();[streak(c,1330+70*(t-13)+50*hs(dy,1),x-40,y-dy,w_,cl,t) for dy,w_,cl in((205,190,FUR),(110,70,FURL),(330,60,PINK))]
        with stretch(c,x+60,y-150,0,1.55): b=run(t,b);R.cookie(c,x+60+26,y-352*s,CK[2],t*.1,2);bunny(c,x+60,y,s,6.,**b)
        for i in range(4): puff(c,1500+60*i,y-20-14*(i%2),70,(t-12+i)/12.,i)
    else:
        b=run(t,b)
        if t<24: [puff(c,1440+70*i,y-20-14*(i%2),74,(t-12+i)/12.,i) for i in range(4)]
        dive=KF(t,[(84,0.),(88,.35,'out'),(93,1.,'in')])
        if dive>0: b.update(sy=1-.70*dive,sx=1+.34*dive,lean=.3-.3*dive,armL=(60+60*dive,-262+190*dive,'flat',0.),armR=(140+60*dive,-262+200*dive,'flat',0.),footL=(-90-50*dive,-20,.4),footR=(-60-60*dive,-10,.2),up=20*(1-dive)+36*sin(pi*min(1,dive))*1.,mouth='grin' if dive>.7 else 'scream',cap=(0,0,0),look=(.8,.1))
        ox,oy=KF(dive,[(0,(20,-352*s)),(1,(190,-74*s))]) if dive>0 else (20+6*sin(t),-352*s-8*abs(sin(t*1.35)))
        shadow(c,x,y+2,200,24,.42);d1();t<88 and suck(c,lips(H[0],H[1],H[2],S)[0]+20,lips(H[0],H[1],H[2],S)[1],-.05,t,9,420,.7,7)
        for i in range(7): yy=y-60-70*i;L=180+160*hs(i,t//2);x0=x-190-70*hs(i,t//2+4);dash(c,x0-L,yy,x0,yy,7+6*hs(i,2),a=.75)
        if dive<.98:
            if dive>.55:                                     # clipped by the cupboard: he slides under it
                pass
            R.cookie(c,x+ox,y+oy,CK[2]*(1-.0*dive),t*.1+dive*.4,2) if dive<=0 else (c.save(),c.translate(x+ox,y+oy),c.scale(1,1-.55*dive),R.cookie(c,0,0,CK[2],t*.1,2),c.restore());bunny(c,x,y,s,7.,**b)
        for i in range(3):
            e=int(t/4)*4-i*4;u=(t-e)/12.;z=hs(e,1)
            if u<1 and dive<=0: Ink(c,4.).shape(tf(curve([(0,-17,0),(8,3),(0,12),(-8,3)]),1.25*(1-u*.5),rot=-1.2+1.2*u,dx=x-70-330*u-40*z,dy=y-430-120*z-140*u+330*u*u),'#BFF0FF')
        if t<30: q=KF(t,[(16,(1560,560)),(20,(1560,548)),(27,(bx(27),y-262*s),'in')]);
    # the cap comes late
    lx,ly=lips(H[0],H[1],H[2],S)
    for (px,py,T0,fn) in ((bx(TS)-330,905,TS,'sock'),(bx(TD)-330,930,TD,'duck')):
        if T0-5<=t<=T0: u=ez('in',(t-T0+5)/5.);qx,qy=px+(lx-px)*u,py-30+(ly-py+30)*u;ax=atan2(ly-py,lx-px);(sock if fn=='sock' else duck)(c,qx,qy,1.15*(1-.3*u),1.3*(1-u)+t*.5*u)
    if TD<t<TD+21: j=1-jaw;[None];duck(c,lx-10,ly+4,1.0,H[2]-.2,.55+.5*min(1,jaw*1.4))
    if TP-5<=t<TP: u=ez('in',(t-TP+5)/5.);px,py=bx(TP)-160,900;qx,qy=px+(H[0]+100-px)*u,py+(H[1]-90-py)*u;w_=120;paper(c,[(qx-w_,qy-90+40*sin(t)),(qx+w_,qy-110),(qx+w_-20,qy+90),(qx-w_+30,qy+110-40*sin(t))])
    if t>=TP: page(c,H,S,t)
    # something out of focus close to us, twice as fast
    if 20<t<92:
        for i,wx in enumerate((2310,4320)):
            sx_=cam[0]+(wx-cam[0])*3.4
            if abs(sx_-cam[0])<1500: c.drawPath(ribbon([(sx_-90,1200),(sx_-60,700),(sx_-70,-200)],[190,150,130],4),soft_('#3B1E1A',.96,16));c.drawPath(ribbon([(sx_-118,1200),(sx_-96,700),(sx_-104,-200)],[26,20,18],4),soft_('#7A4632',.9,9))
    fr.end();return fr.arr()
soft_=R.soft
def page(c,H,S,t,drop=0.):
    """the newspaper stuck over both lamps"""
    m=lambda X,Y:(H[0]+(X*cos(H[2])-Y*sin(H[2]))*S,H[1]+(X*sin(H[2])+Y*cos(H[2]))*S);f=10*sin(t*2.3);paper(c,[m(-64+f,-176-f),m(150,-168+f),m(150+f,-34),m(-40-f,-30+f)])

# ------------------------------------------------------------------ 5: the cupboard was not a door
CX=6560                                                      # its left side
def s5(t):
    fr=Frame();c=fr.c
    if t<2:                                                  # two frames of nothing but impact
        c.clear(C('#FFFFFF' if t==0 else '#1B0F22'));radial(c,1400,560,120,1700,34,t,'#FF5A24' if t==0 else '#FFE14A',90);burst(c,1400,560,430+90*t,13,.5,.1,'#FFE14A' if t==0 else '#FFFFFF',14.,t);fr.world((6130,590,1.10))
    else: k=shake(t,44*math.exp(-(t-2)*.22));fr.world((6130+k[0],590+k[1],1.10));rm().draw(c)
    S=1.22;hold=KF(t,[(2,1.),(8,1.),(14,0.,'io')]);bon=[(12,0),(17,1),(22,2)];hit=0.
    for T,_ in bon:
        if T<=t<T+5: hit=[1.,.8,-.35,.2,0.][t-T]
    if t<9:                                                  # flat against the wood, the hose folded up behind
        j=(1 if t%2 else -1)*KF(t,[(2,9.),(9,1.)]);sq=KF(t,[(0,.0),(3,1.,'out'),(5,.86),(9,.92)]);X=6120+70*sq+j;shadow(c,X,902,300,32,.5)
        vac(c,X,900,S,7.5,sx=1-.20*sq,sy=1+.17*sq,hx=292,hy=-400,neck=[(150,-214)]*3,hr=0.,headk=.001,nohose=True,tail=[(-190,-90),(-330,-200),(-600,-60),(-1300,-10)],plug=False,wheel=.4,lean=.10*sq)
        bellows(Ink(c,7.5),X+150*S*.86,CX-150,640,560,84,9,HOSE,HOSED)
        c.save();c.translate(CX-10+j*.4,590);c.scale(.62,1.72);head(Ink(c,6.4),-214,0,0.,{**VB,'jaw':.02,'lid':0.,'look':(0,.0),'pup':.42,'lamp':1.});c.restore()
        for i in range(9): a=-pi/2-(i-1)*.36+.4;r=130+70*(t-2);twinkle(c,CX-40+cos(a)*r,470+sin(a)*r,(30 if i%2 else 20)*(1-(t-2)/9.),t*.3+i) if t>=2 else None
        if 2<=t: [puff(c,CX-60-i*90,900-30*(i%2),80,(t-1)/12.,i) for i in range(4)]
    else:
        u=min(1.,(t-9)/5.);X=6190-250*ez('out',u);bx_=26*abs(sin(pi*u*1.5))*(1-u);H=KF(t,[(9,(CX-170,470,0.)),(13,(6330,700,.05),'in'),(15,(6330,745,.12)),(20,(6330,738,.10))]);H=(H[0]+8*sin(t*.5),H[1]+34*hit,H[2]+.05*sin(t*.5))
        shadow(c,X,902,330,32,.5);sh=KF(t,[(9,.8),(12,1.12),(15,.95),(18,1.)]);vacw(c,X,900-bx_,S,H[0],H[1],H[2],w=7.5,sx=sh,sy=2-sh,jaw=.34+.3*max(0,hit),dizzy=1.,lid=0.,swirl=t*.45,tongue=1.,tail=[(-250,-60),(-420,-40),(-640,-20),(-1300,-10)],plug=False,slack=.60)
        # the newspaper sails down
        if t<26: a=(t-9)*.35;qx,qy=6190-8*(t-9)+50*sin(a),300+38*(t-9);w_=100;paper(c,[(qx-w_,qy-30+30*sin(a)),(qx+w_,qy-40-30*sin(a)),(qx+w_+10,qy+40-30*sin(a)),(qx-w_,qy+50+30*sin(a))]) if qy<930 else paper(c,[(qx-110,880),(qx+100,866),(qx+130,936),(qx-90,950)])
        hx_,hy_=H[0]+75*S,H[1]-170*S
        for i,(T,_) in enumerate(bon):
            if T-6<=t<T: d=(T-t);plate(c,hx_+10*i,hy_-d*88,78,.2*(1 if i%2 else -1)+d*.12,.34)
            elif i<2 and T<=t<T+9:
                for q in range(6): d=t-T;a=-pi*(q+.5)/6;px,py=hx_+cos(a)*(30+30*d),hy_+sin(a)*(20+26*d)+2.6*d*d;p=tf(poly([(-26,-8,2),(4,-20,2),(26,2,2),(0,18,2)]),1.,rot=q+d*.5,dx=px,dy=py);Ink(c,4.5).shape(p,'#FFFFFF','#CFD9E8',None,(-4,-4))
                if t-T<2: burst(c,hx_,hy_,96,9,.5,T,'#FFE14A',6.,T)
            elif i==2 and t>=T: d=t-T;w_=min(.33,.10+.02*d);plate(c,hx_+6*sin(d*1.4),hy_-6,78,.20*sin(d*1.4)*(1-d/18.),.30)
        for i in range(4): a=t*.32+i*pi/2;zz=sin(a);t>14 and twinkle(c,H[0]+80+cos(a)*190,H[1]-190+zz*42,24+6*zz,t*.1)
    fr.end();return fr.arr()

# ------------------------------------------------------------------ 6: how long is a cable?
BX=9000.;C6=(9196,884,112)
def cool(t):
    """he leans on his cookie, one hand on its edge. flip=-1: looks to the left"""
    ch=.02*sin(t*.35);return dict(BASE,turn=.30,mouth='smile',m=1.1,lid=(.44,.44),look=(.5,.05),earL=(-.30,-.5+.1*sin(t*.3),1.),earR=(.42,.6+.1*sin(t*.3+1),1.),armL=(-122,-146,'fist',0.),bendL=.5,armR=(92,-50,'fist',0.),bendR=-1.,sy=1+ch,sx=1-ch,lean=-.10,cap=(0,0,.14))
def cable(X,Y,S,amp,t,x1=-2600,y1=-1000):
    """taut from the back of the machine to somewhere far left, singing like a string"""
    return [(-240,-70)]+[(-240+(x1+240)*u,-70+(y1+70)*u+amp*sin(pi*u*3)*cos(t*2.6)) for u in np.linspace(.08,1,14)]
def s6(t):
    fr=Frame();c=fr.c;r=KF(t,[(4,0.),(14,5.),(23,14.)]) if t<24 else 26*math.exp(-(t-24)*.28) if t<44 else 40*math.exp(-(t-65)*.25) if t>=65 else 0.;k=shake(t,r);cam=KF(t,[(0,(8800,590,1.14)),(12,(8760,585,1.10)),(23,(8330,520,.84),'io'),(56,(8320,520,.85)),(66,(8480,545,.93),'io'),(80,(8620,575,1.04),'io')]);fr.world((cam[0]+k[0],cam[1]+k[1],cam[2]));rm().draw(c)
    x,y,s=BX,985,1.52;b=cool(t-t%2);foot_=max(0,sin(t*.8)) if t<22 else 0;b['footR']=(46,0,-.35*foot_)
    if 6<=t<12: b['earR']=(.10,.0,1.12);b['earL']=(-.12,.0,1.12)
    if t>=10: a=KF(t,[(10,(92,-50)),(13,(70,-70),'out'),(17,(150,-196),'back'),(50,(150,-196)),(54,(70,-150),'io'),(57,(84,-168)),(58.5,(168,-160),'in'),(62,(160,-168)),(68,(150,-60)),(72,(96,-50))]);b['armR']=(*a,'fist' if t<14 or 52<=t<57.5 or t>=68 else 'point',0.);b['bendR']=.8 if t<64 else -.9
    if 24<=t<27: b['earL']=(-.75,-.9,1.);b['earR']=(-.35,-.6,1.)     # the wind of it
    if 46<=t<51: b['eye']=(.05,.05)
    if t>=62: b['look']=KF(t,[(62,(.5,.05)),(70,(.55,.05)),(73,(0,.05))]);b['lid']=(.30,.30);b['mouth']='grin' if t>=72 else 'smile';b['m']=1.
    if 72<=t<74: b['eye']=(1.,1.)
    shadow(c,x,y+2,230,28,.5);shadow(c,C6[0],y,120,20,.45);R.cookie(c,C6[0],C6[1]+0,C6[2],.35+.02*sin(t*.35),2);
    S=1.22;show=t>=13 and t<61
    if show:
        X=KF(t,[(13,6300.),(23,7850.),(24,7960.),(26,7928.,'out'),(29,7940.),(57,7940.),(58,7890.),(61,5400.,'in')]);HX=KF(t,[(13,6900.),(23,8500.),(24,8512.),(26,8496.),(28,8508.),(57,8508.),(58,8440.),(61,6000.,'in')]);tw=30*math.exp(-(t-24)*.16) if t>=24 else 0.
        up=0 if t<18 else KF(t,[(18,0.),(24,110.,'out'),(34,96.),(38,60.),(42,0.,'in'),(44,14.,'out'),(46,0.)]);HY=KF(t,[(13,600.),(24,650.),(57,650.)])+tw*.5*sin(t*2.6);rot=KF(t,[(18,0.),(24,-.10),(34,-.10),(42,0.)])
        jaw=1. if t<27 else KF(t,[(27,1.),(28.5,.05,'in'),(31,1.,'out'),(32.5,.05,'in'),(35,1.,'out'),(36.5,.05,'in'),(42,.20),(48,.10)]);look=KF(t,[(38,(.75,.2)),(42,(-.8,.0),'io'),(47,(-.8,.0)),(50,(.75,.1),'io')]);lid=KF(t,[(36,.22),(41,0.)]);lida=KF(t,[(36,.30),(41,-.25)])
        if t>=50: jaw=.16+.03*sin(t*2.);lid=.16;lida=-.35
        T=cable(X,900-up,S,tw*1.3,t) if t<57 else [(-240,-70),(-600,-90),(-1200,-60),(-2600,-20)]
        draw=lambda:vacw(c,X,900-up,S,HX,HY,.02+.0*t,w=7.5,rot=rot,jaw=jaw,lid=max(0,lid),lida=lida,look=look,pup=1. if t<40 else .7,tail=T,plug=False,slack=.12,swirl=t*.7,wheel=t*1.6 if t<24 else 38+t*.9 if t<36 else 71,sx=1.08 if 23<t<27 else 1.,sy=.94 if 23<t<27 else 1.)
        up<60 and shadow(c,X,902,330,30,.45*(1-up/80.))
        if 24<=t<38:
            for q in(-1,1): c.save();c.translate(X,900-up);c.scale(S,S);c.drawPath(curve([(px_,py_+q*tw*2.2*abs(sin(pi*i*3/14.))) for i,(px_,py_) in enumerate(cable(X,900-up,S,0.,0))],False),strokep(INK,7,.40));c.restore()
        if t<23 or t>=59:
            with stretch(c,X if t<23 else HX+250,760,0,(1.28 if t<20 else 1.08) if t<23 else 1.7): draw()
            for i in range(9): yy=520+i*48;dash(c,X-500-200*hs(i,t),yy,X+200,yy,9,a=.8)
        else: draw()
        if 24<=t<30: [dash(c,8790,640+dy*30,8790+(-60 if 0 else 90)+0,640+dy*62,9,a=.9) for dy in(-3,-1.6,1.6,3)]
    bunny(c,x,y,s,7.,flip=-1,**b)
    if 58<=t<62: burst(c,8748,738,[80,120,96,50][int(t)-58],9,.45,t,'#FFFFFF' if t<59 else '#FFE14A',6.,3)
    if t>=65:                                                # something heavy came to a stop, far left
        for i in range(6): puff(c,7690+90*(i%3)+20*i,900-90*(i//2),130,(t-65-i*.6)/15. if t>=65+i*.6 else -1,i)
        for i in range(7): d=t-65;a=-.25-1.0*hs(i,5);v_=34+26*hs(i,2);px,py=7600+cos(a)*v_*d,820+sin(a)*v_*d+1.9*d*d;py<960 and (Ink(c,5.).shape(tf(poly([(-24,-9,3),(24,-9,3),(24,9,3),(-24,9,3)]),1.,rot=d*.5+i,dx=px,dy=py),('#8FA3BA','#FF3B30','#4A4660')[i%3]))
    if t>=68: d=t-68;hx=KF(t,[(68,7560.),(80,8560.,'out')]);wob=0;Ie=Ink(c,7.);shadow(c,hx,952,80,14,.4);c.save();c.translate(hx,952-94);wheel(Ie,0,0,94,(hx-7560)/94.);c.restore()
    fr.end();return fr.arr()
# ------------------------------------------------------------------ 7: click
def s7(t):
    fr=Frame();c=fr.c;T1=21;k=shake(t,9*math.exp(-(t-T1)*.5) if t>=T1 else 0);cam=KF(t,[(0,(9170,680,1.36)),(24,(9190,672,1.38)),(40,(9120,690,1.46),'io')]);fr.world((cam[0]+k[0],cam[1]+k[1],cam[2]));rm().draw(c);x,y,s=BX+60,985,1.52;q=t-t%2
    ch=2*pi*q/8;b=dict(BASE,turn=.0,cap=(0,0,.12),earL=(-.42-.06*sin(ch),-.35,1.),earR=(.45+.06*sin(ch),.35,1.),bendL=1.1,bendR=-1.1)
    bite=2 if t<7 else 3;cy_=KF(t,[(0,-70.),(4,-60.,'out'),(7,-104.,'in'),(10,-66.,'out'),(40,-66.)]);b['armL']=(-86,cy_+6,'fist',0.);b['armR']=(86,cy_+6,'fist',0.)
    if t<7: b.update(mouth='scream',m=.95 if t>2 else .5,eye=(1.1,1.1),look=(0,.7),sy=KF(t,[(0,1.),(5,1.08),(7,.92,'in')]))
    elif t<30: b.update(mouth='chew',chew=ch,eye=(.05,.05),sy=1+.03*sin(ch),sx=1-.02*sin(ch))
    else:
        o=KF(t,[(30,.05),(32,1.05,'out')]);b.update(mouth='flat',eye=(o,o),pup=KF(t,[(30,.95),(37,.95),(39,.45,'out')]),look=KF(t,[(32,(0,.05)),(37,(-.80,-.02),'io'),(42,(-.80,-.02)),(44,(0,.05),'out')]),earL=KF(t,[(30,(-.42,-.35,1.)),(37,(-.55,.3,1.05)),(43,(-1.35,-.45,.95))]),earR=KF(t,[(30,(.45,.35,1.)),(37,(.30,.3,1.05)),(43,(1.35,.45,.95))]))
        if t>=43: b.update(mouth='gulp' if t<47 else 'wobble',eye=(1.2,1.2),brow=(-.35,-.35),browa=(-.35,.35),sweat=.2+.02*(t-43))
    SX,SY=9560,452;pl=t>=12
    def cabl():
        u=ez('in',(t-12)/(T1-12.)) if t<T1 else 1.;px=8300+(SX-46-8300)*u;py=250+(SY-250)*u-260*u*(1-u)*1.3;sag=KF(t,[(T1,0.),(T1+4,190.,'in'),(T1+7,120.,'out'),(T1+11,165.),(T1+16,150.)]) if t>=T1 else 40;P=[(8000,200),(8000+(px-8000)*.33,200+(py-200)*.33+sag*.8),(8000+(px-8000)*.68,200+(py-200)*.68+sag*.85),(px-70,py+(24 if t>=T1 else 0)),(px-20,py)];q_=curve(P,False);c.drawPath(q_,strokep(INK,30));c.drawPath(q_,strokep('#3A3650',17));spin=(t-T1)*.9 if t<T1 else 0.;plug(Ink(c,6.),px,py,spin,1.25)
    shadow(c,x,y+2,240,28,.5)
    HX,HY=KF(t,[(26,(8180,560)),(33,(8260,560)),(40,(8545,600),'out'),(46,(8560,604))]);on=t>=26 and t not in(28,29);a=.75 if t<28 else 1.
    if on:
        for lx,ly in((56,-137),(127,-127)): c.drawPath(poly([(HX+lx+20,HY+ly-34),(HX+lx+20,HY+ly+34),(10300,HY+620),(10300,HY-330)],0),R.soft('#FFE680',.26*a,14,skia.BlendMode.kScreen))
    if pl: cabl()
    if t>=T1 and t<T1+6: burst(c,SX-6,SY,[120,150,110,80,50,26][t-T1],10,.42,t,'#FFFFFF' if t==T1 else '#FFE14A',6.,2);[dash(c,SX+cos(a)*110,SY+sin(a)*110,SX+cos(a)*(170+16*(t-T1)),SY+sin(a)*(170+16*(t-T1)),10) for a in np.linspace(0,2*pi,9)[:-1]]
    bunny(c,x,y,s,7.,**b);R.cookie(c,x,y+(cy_-14)*s+34,96,.35,bite);[Ink(c,5.5).shape(circle(x+sd*78*s,y+(cy_+6)*s,19*s,17*s),FUR,FURS,None,(-4,-5)) for sd in(-1,1)]
    if t>=7: crumbs(c,[(7,x+40*(i-3.5),y-150,(i-3.5)*3.2,-9-5*hs(i,3),5+4*hs(i,4)) for i in range(8)]+[(e,x+30*(hs(e,1)-.5),y-150,(hs(e,2)-.5)*9,-3-4*hs(e,3),4+4*hs(e,4)) for e in range(10,30,3)],t,floor=y+8,life=24)
    if on: c.drawPath(poly([(HX+120,HY-190),(HX+120,HY-60),(10300,HY+700),(10300,HY-420)],0),R.soft('#FFDD55',.42*a,20,skia.BlendMode.kOverlay))
    if t>=33: vacw(c,7900,900,1.22,HX,HY,.10+.02*sin(t*.4),w=7.,jaw=KF(t,[(33,.1),(42,.12),(47,.42,'back')]),lid=.30,lida=.40,look=(.85,.15),tail=None,swirl=t*.4,slack=.8)
    fr.end()
    if t>=49:                                                # iris
        r=KF(t,[(49,1300.),(56,215.,'out'),(63,205.),(67,0.,'in')]);ex,ey=(x-cam[0])*cam[2]+960,(y-1.30*100*s*1.0-cam[1]-10)*cam[2]+540;p=skia.Path();p.addRect(skia.Rect(-10,-10,W+10,H+10));p.setFillType(skia.PathFillType.kEvenOdd);r>0 and p.addCircle(ex,ey,r);c.drawPath(p,fillp('#000000'))
    return fr.arr()
SHOTS=[('s1',92),('s2',46),('s3',35),('s4',96),('s5',34),('s6',80),('s7',74)]
