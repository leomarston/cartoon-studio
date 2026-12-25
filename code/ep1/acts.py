"""Moments that were a cycle and are now acted: a pose, a hold, the next one. Every drawing is set by hand, so life.py keeps its hands off this file.
python3 acts.py name:from-to[:step] ... -> /tmp/acts_<name>.jpg"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'chase2','..'+os.sep+'toon2','.')]
import inside as I,apart as A,escape as E,hall as HL
from inside import *
from apart import home,homeend,homecookie,trail,LOOSE,CKX,SH_X,EVC,MOC,NS,cork_,REST,wire
from morning import FY,GY,WARM,bedback,bedfront,outline,CAPX,botcap,vignette,thing
from props_b import cookiebtn
import fluff2,mote as _mo
from jump import jump,ears,step
fluff=fluff2.fluff;mote=_mo.mote
LWZ=lambda cam:LW*min(1.,1.95/cam[2])
def P_(t,L):
    """L: [(frame, dict)...]: the pose from that frame on. One drawing in between is not needed: dicts may give their own"""
    r=L[0][1]
    for a,v in L:
        if t>=a: r=v
    return r
def mixd(a,b,u):
    f=lambda x,y:y if isinstance(x,str) or isinstance(y,str) or x is None or y is None else tuple(f(p,q) for p,q in zip(x,y)) if isinstance(x,tuple) else x+(y-x)*u
    return {k:(f(a[k],b[k]) if k in a and k in b else a.get(k,b.get(k))) for k in {**a,**b}}
def seqp(t,L,base):
    """poses with a little too far and back: at its frame the pose is 70 % there, two frames later 112 %, then 100 %"""
    i=max([j for j,(a,_) in enumerate(L) if t>=a] or [0]);a,b=L[i];b={**base,**b}
    if i==0: return b
    o={**base,**L[i-1][1]};v=t-a;return mixd(o,b,.70) if v<2 else mixd(o,b,1.12) if v<4 else b
def smr(c,x,y,h,ang,k,f):
    """a stripe of somebody: long in the direction of flight"""
    c.save();c.translate(x,y-h);c.rotate(ang);c.scale(1+k,1-.5*k);c.rotate(-ang);c.translate(-x,-(y-h));f();c.restore()
def speed(c,x0,y0,x1,y1,n=5,w=9,col='#E9DCC4',a=.6,sp=34,seed=0):
    d=math.hypot(x1-x0,y1-y0)+1e-6;nx,ny=-(y1-y0)/d,(x1-x0)/d
    for i in range(n): o=(i-(n-1)/2.)*sp;u,v=.25*hs(i,seed+1),.75+.25*hs(i,seed+2);dash(c,x0+(x1-x0)*u+nx*o,y0+(y1-y0)*u+ny*o,x0+(x1-x0)*v+nx*o,y0+(y1-y0)*v+ny*o,w,col,a)
# ================================================================ the monster's belly
def him(c,x,t=0,s=1.,flip=1,y=None,sh=True,w=LW,**k):
    q={**THIN,**k};g=gy(x) if y is None else y;sh and I.shadow(c,x+16,g+5,112*s*q['sx'],14*s,SH,.5);return fluff(c,x,g+5,s,w,flip,seed=1,**q)
def it(c,x,t=0,s=1.,flip=-1,y=None,sh=True,w=LW,**k): g=gy(x) if y is None else y;sh and I.shadow(c,x+6,g+5,44*s*(1-.3*min(1,k.get('up',0)/60.)),8*s,SH,.5);return mote(c,x,g+5,s,w,flip,seed=2,**k)
def i3(t):
    """how big is it? near, his eyes, far, tiny. No zoom"""
    if 26<=t<46:
        from looks_a import faceclose;u=t-26;fr=Frame('#000000');o=step(u,[(0,.62),(4,.62),(6,1.02),(8,1.12),(10,1.08)]);lk=step(u,[(0,(.1,.5)),(4,(.1,.2)),(6,(.0,-.8)),(8,(0.,-1.))]);faceclose(fr.c,0,(o,o),lk,960,step(u,[(0,560),(6,500),(8,520)]),1.05,brow=0.,pup=step(u,[(0,1.),(6,.7),(8,.55)]),stripe=False)
        q=skia.Paint(Color=C('#C9584A',.30),BlendMode=skia.BlendMode.kMultiply);fr.c.drawRect(skia.Rect(0,0,1920,1080),q);HL.vigh(fr.c,.75);return fr.arr()
    cam=(200,-200,1.55) if t<26 else (330,-620,.70) if t<62 else (330,-140,1.75) if 96<=t<114 else (350,-1090,.375);v=t if t<26 else t-20;fr,c=begin(cam,0 if t<26 else t);up=step(t,[(0,0.),(12,.55),(14,1.08),(16,1.)]);sq=step(t,[(0,1.),(10,.93),(12,1.06),(14,.98),(16,1.)])
    j=0.
    if t>=100: r=jump(t,[(100,0,0,70,4,2)],0);j=r['up'];sq=r['sy']
    I.shadow(c,190,gy(170)+5,104,14,SH,.5);back(c,170,gy(170)+5-j,1.,LW,0,look=up,sy=sq,earN=(-.42,-.1,1.),earF=(.30,.2,1.))
    if t>=62:                                                    # a crumb comes down from all the way up. Plink
        yy=min(gy(470)-16,-1960+.0+ (t-62)*52.);b_=0
        if yy>=gy(470)-16: u=(t-100)/7.;b_=70*4*u*(1-u) if 0<=u<1 else 0
        from props_b import lintbit;lintbit(c,470+(34*min(1,max(0,(t-100)/7.))),yy-b_,46,t*.3 if t<107 else .4,4.,5,FU)
    I.flakes(c,[(26,230,-140,.7,9),(70,110,-150,-.6,10)],t);return finish(fr,cam,t,90,.7)
def i5(t):
    """up the hill. It takes three goes"""
    cam=(900,-368,1.10);k=0
    if 78<=t<84: k=(9,-6,3)[(t-78)//2]
    fr,c=begin((cam[0],cam[1]+k,cam[2]),t);f_=dict(mouth='flat',look=(.8,-.35),eye=(1.,1.),hN=(-92,-46,'rest',.2),hF=(116,-46,'rest',-.1),eN=.8,eF=-.8);b=dict(f_);lie=0.;sm=None;x=640.;up=0.;vis=True
    if t<16:                                                     # hop, hop
        r=jump(t,[(0,560.,700.,66,4,2),(8,700.,868.,80,4,2)],560.);x,up=r['x'],r['up'];b.update(sy=r['sy'],sx=r['sx'],lean=.16,**ears(r))
        if r['phase']=='air': b.update(fN=(-64,14,-.4),fF=(70,-6,.3),hN=(-110,-96,'open',-.3),hF=(140,-100,'open',.2),eN=-.5,eF=.5)
    elif t<28:                                                   # and down again on his belly, faster than he came
        x=step(t,[(16,850.),(18,760.),(20,652.),(22,640.)]);lie=step(t,[(16,.4),(18,1.)])
        b.update(sy=step(t,[(16,.86),(18,.62),(22,.70)]),sx=step(t,[(16,1.05),(18,1.34),(22,1.14)]),mouth='grit' if t<22 else 'flat',eye=(1.2,1.2) if t<22 else (.06,.06) if t in(24,25) else (1.,1.),look=(.8,.1) if t<22 else (.1,.1),hN=(40,-30,'open',.3),hF=(176,-34,'open',.1),earN=(.9,.5,1.),earF=(1.2,.4,1.),fN=(-70,4,.4),fF=(-20,6,.4),lean=.16,over='')
        if t<22: [puff(c,x+90+50*i,gy(x+90+50*i)-10,30+8*i,(t-15-i)/11.,i,col='#A08A9B',sh='#7A6177') for i in range(4)]
    elif t<58:                                                   # with a run-up in his behind
        r=jump(t,[(28,640.,1010.,190,6,4)],640.);x,up=r['x'],r['up'];b.update(sy=r['sy'],sx=r['sx'],lean=.14,**ears(r))
        if t<32: b.update(look=(.8,-.6),mouth='grit',eye=(.8,.8),rot=.03*(1 if t%4<2 else -1),hN=(-120,-70,'fist',.4),hF=(80,-60,'fist',-.4))
        elif r['phase']=='air': b.update(fN=(-70,26,-.5),fF=(60,16,.1),hN=(-60,-190,'open',-.2),hF=(150,-196,'open',.2),eN=-.6,eF=.6,mouth='grit')
        elif t<44: b.update(mouth='smile',look=(.8,-.4))
        if t>=44:                                                # proud. Too early
            u=(t-44)/14.;x=1010.-370.*u;b.update(sy=1.,sx=1.,lean=0.,rot=-.02,mouth='smile' if t<48 else 'flat',look=(.8,-.4) if t<47 else (.0,.05),eye=(1.,1.) if t<54 else (.55,.55),earN=(-.36,.3,1.),earF=(.24,.2,1.),hN=(-92,-46,'rest',.2),hF=(116,-46,'rest',-.1),up=0)
            [puff(c,x-96-24*i,gy(x-96)-2,14+5*i,((t-44-3*i)%9)/9.,i,col='#A08A9B',sh='#7A6177') for i in range(2) if t>=46+3*i]
    elif t<62: b.update(mouth='flat',look=(.0,.05),eye=(.55,.55))
    elif t<66: x=(560.,150.)[(t-62)//2];sm=(180.,.55);b.update(look=(-.9,.1),mouth='grit',sy=.92);speed(c,x+420,gy(x+300)-90,x+130,gy(x)-90,5,9)
    elif t<72: vis=False                                         # nobody. Only the star
    elif t<78:
        k_=(t-72)//2;x=(180.,560.,960.)[k_];up=(330.,470.,300.)[k_];sm=((-22.,.55),(-2.,.62),(26.,.50))[k_];b.update(mouth='laugh',m=.8,look=(.8,.2),eye=(1.15,1.15),hN=(-110,-170,'open',-.3),hF=(170,-140,'open',.2),eN=-.6,eF=.5,earN=(-1.2,-.3,1.15),earF=(-.9,-.3,1.15),fN=(-90,10,-.7),fF=(-20,20,-.6));xb=x-330;speed(c,xb,gy(560)-up*.8-130,x-120,gy(560)-up-110,5,9,sp=38)
    else:
        v=t-78;x=1190.;S=((.52,1.40),(.66,1.24),(1.10,.93),(1.03,.98),(1.,1.))[min(4,v//2)];b.update(sy=S[0],sx=S[1],eye=(.05,.05) if v<4 else (1.1,1.1),look=(.85,-.3),mouth='grit' if v<4 else 'smile',earN=((1.2,1.,1.) if v<2 else (.5,.8,1.) if v<4 else (-.6,.0,1.05) if v<6 else (-.36,.3,1.)),earF=((1.4,.9,1.) if v<2 else (.7,.7,1.) if v<4 else (.0,-.1,1.05) if v<6 else (.24,.2,1.)))
        if v<10: [puff(c,x+q*(90+14*v),gy(x+q*90)-14,46-2*v,v/10.,i,col='#A08A9B',sh='#7A6177') for i,q in enumerate((-1,1,-1.5,1.4))]
    if vis:
        g=gy(x);sl=atan2(gy(x+30)-gy(x-30),60.);sm is None and I.shadow(c,x+16,g+5,112*b.get('sx',.8)*(1-.4*min(1,up/160.)),14,SH,.5)
        f=lambda:(c.save(),c.translate(x,g),c.rotate(math.degrees(sl*(.55+.45*lie)) if up<40 else 0),c.translate(-x,-g),him(c,x,t,y=g-up,sh=False,**{**b,'sx':b.get('sx',1.)*.76}),c.restore())
        smr(c,x,g-up,110,sm[0],sm[1],f) if sm else f()
    I.flakes(c,[(18,800,gy(800)-60,-.8,9),(20,720,gy(720)-60,-.5,11),(34,760,gy(760)-160,-.6,9),(64,520,gy(520)-60,-.8,10),(80,1120,gy(1120)-60,-.8,10),(80,1270,gy(1270)-60,.8,9)],t,life=60);z=46 if t%16<8 else 34;star(c,1462,-372,z,0);star(c,1462,-372,22,9,'#FFFFFF')
    return finish(fr,cam,t,60)
# ---------------------------------------------------------------- 8, 9: the hand is already there
def i9a(t):
    """t 0..28. Two fingers on the rim. Nobody moves. Then they close"""
    x=MX2;g=gy(x)+5;cam=(x-44,g-54,5.0);fr,c=begin(cam,0,king_=False);w=lwz(cam)*1.12;bx,by=x-5,g-39;tw=step(t,[(0,0.),(22,.20),(24,.40),(26,.34)]);sq=step(t,[(0,0.),(22,.5),(24,1.),(26,.8)])
    b=dict(turn=1.9,btn=0,mouth='flat',eye=(.05,.05) if t in(12,13,14,15) else (1.,1.),look=(.9,.55),browa=(-.2,.2),brow=(.02,.02),hN=(-98,-36,'rest',.2),hF=(20,-60,'rest',0.),over='',earN=(-.62,.9,1.),earF=(.10,.9,1.),lean=.10);fluff(c,x-208,g+16,1.12,w,1,seed=1,**{**THIN,'thread':0.,**b})
    q=dict(eye=(.05,.05) if t in(6,7) else (1.,1.) if t<22 else (1.2,1.2),look=step(t,[(0,(.8,-.8)),(8,(-.5,.3)),(16,(.8,-.8)),(22,(.3,-.3))]),tuft=step(t,[(0,(.25,.7,1.)),(22,(-.1,.2,1.1)),(24,(-.2,.0,1.18)),(26,(-.12,.1,1.12))]),tilt=-tw,hF=None,sx=1+.05*sq,sy=1-.04*sq);it(c,x,t,w=w,y=g-5,**q)
    hx,hy=bx-19,by+3;a_=-.30-.30*tw;s_=.74;W_=(hx-60*s_*cos(a_)+3*s_*sin(a_),hy-60*s_*sin(a_)-3*s_*cos(a_));Q=Pen(c,w);sarm(Q,[(x-238,g-74),((x-238+W_[0])/2+4,(g-74+W_[1])/2+16),W_],(19,15,13));shand(Q,*W_,a_,'pinch',1,s_)
    return finish(fr,cam,0,12,front=False)
# ================================================================ home, but not in one piece
def hin(c,x,y=FY,s=1.15,w=LW,flip=-1,sh=True,seed=0,**k): sh and shadow0(c,x-6*flip,y+2,112*s*k.get('sx',1.)*(1-.4*min(1,k.get('up',0)/140.)),14*s,'#1A1017',.5);return fluff(c,x,y,s,w,flip,seed=seed,**{**dict(btn=0,hide='ck'),**k})
def trudge(o=1.,B=False,far=False,**k):
    e=dict(DR_['trudgeB' if B else 'trudgeA']);
    if far: e['lN'],e['lF']=e['lF'],e['lN']
    e['ey']=[(*v[:5],v[5]*o,*v[6:]) for v in e['ey']];e.update(k);return e
def a1(t):
    """home. Every step is one too many, and between two steps he forgets the next"""
    cam=(1210,690,1.42);fr,c,PL=home(0,cam,sl=-90.,lc='#D08048',fc=('#DE9A55','#BC7444'));outline(c,'cap',*CAPX,0,1.10);bedback(c);bedfront(c,up=.1);w=LWZ(cam)*1.04
    # where he stands: step (three drawings), stand
    X=step(t,[(0,1700.),(2,1668.),(4,1640.),(14,1610.),(16,1570.),(18,1548.),(34,1500.),(36,1430.),(38,1395.)]);stp=t in(0,1,2,3,14,15,16,17,34,35,36,37);B=t<14 or 14<=t<16 or t>=36
    kx=step(t,[(0,1494.),(2,1462.),(4,1434.),(14,1428.),(16,1448.),(18,1452.),(20,1440.),(22,1434.),(24,CKX)]);ky=step(t,[(0,FY-86.),(14,FY-96.),(16,FY-150.),(18,FY-184.),(20,FY-176.)]);ka=step(t,[(0,.0),(2,-.35),(4,-.6),(14,-.8),(16,-.4),(18,.25),(20,-.05),(22,.16),(24,.10)])
    trail(c,max(0,int((1750-X)/62.)),1770,X+70);homecookie(c,kx,ky,ka)
    if t<50:                                                     # stooped
        dn=step(t,[(0,0.),(6,.05),(8,.08),(14,0.),(20,.05),(24,.09),(34,0.),(40,.06),(44,.12)]);o=step(t,[(0,1.),(8,.6),(14,1.),(24,.5),(30,.1),(34,1.),(42,.4),(46,.1)])
        e=trudge(o,B,far=16<=t<36);e['sy']=1-dn;e['sx']=1+dn*.6;e['rot']=.05 if stp else 0.
        if t<14: e['aF']=[(62,-92),(104,-96),(142,-98)];e['hF']=('flat',.1,1,1.)
        elif t<18: e['aF']=[(62,-92),(118,-124),(168,-150)];e['hF']=('flat',.3,1,1.)
        shadow0(c,X+8,FY+3,128,14,'#1A1017',.5);special(c,X,FY+1,e,1.15,w,-1)
    else:                                                        # he doesn't sit down. It sits him down
        r=jump(t,[(48,1395.,1130.,46,4,2)],1395.);b=dict(LOOSE,mouth='flat',look=(.3,.8),eye=(.7,.7),hN=(-86,-30,'rest',.2),hF=(112,-32,'rest',-.1),eN=.8,eF=-.8)
        if t<54: b.update(sy=.92*r['sy'],sx=1.02*r['sx'],up=r['up'],earN=(-1.2,.2,1.1),earF=(-.2,.1,1.1));X=r['x']
        else:
            X=1130.;v=t-54;S=step(v,[(0,(.56,1.42)),(2,(.62,1.34)),(12,(.90,1.08)),(14,(.98,1.0)),(16,(.95,1.02))]);b.update(sy=S[0],sx=S[1],look=(.3,.9) if v<16 else (-.55,.55),eye=(.05,.05) if v<4 or 20<=v<22 else (.6,.6) if v<12 else (.8,.8),earN=step(v,[(0,(-1.7,.3,1.)),(2,(-1.3,1.4,1.)),(12,(-.5,.8,1.05)),(14,(-.66,1.05,1.)),(16,(-.62,1.0,1.))]),earF=step(v,[(0,(1.6,-.3,1.)),(2,(1.25,1.3,1.)),(12,(.36,.8,1.05)),(14,(.5,1.0,.98)),(16,(.46,.95,.98))]))
        hin(c,X,w=w,**b)
    I.flakes(c,[(4,1660,FY-120,.3,9),(18,1560,FY-140,-.3,10),(38,1400,FY-120,.3,11),(56,1060,FY-60,-1.6,11),(56,1210,FY-60,1.6,12),(58,1130,FY-150,.4,9)],t,life=46)
    if 54<=t<62: [puff(c,1130+q*(110+9*(t-54)),FY-10,26,(t-54)/9.,i,col='#B98A6A',sh='#8A5E4C') for i,q in enumerate((-1,1))]
    return homeend(fr,cam,0,14)
def a2_search(t):
    """t 0..58. It must be somewhere. Four places, each a drawing one can read, and then he knows"""
    cam=(1170,766,2.05);fr,c,PL=home(0,cam,sl=-110.,lc='#D08048',fc=('#DE9A55','#BC7444'));w=LWZ(cam)*1.04;X=SH_X;homecookie(c);T0=[0,8,16,24,32,40]
    base=dict(LOOSE,stance=0.,turn=0.,nod=0.,fN=(-46,0,0.),fF=(46,0,0.),mouth='grit',eye=(1.15,1.15),pup=.8,hN=(-90,-60,'open',.2),hF=(90,-60,'open',-.2),eN=.6,eF=-.6)
    L=[(0,dict(hN=(-94,-106,'flat',.4),hF=(26,-236,'flat',-2.9),eN=.7,eF=.9,look=(0.,-1.),sy=.92,sx=1.05,nod=.2,earN=(-.9,.6,1.),earF=(.8,.6,1.))),                       # the place itself. No
       (8,dict(hN=(-62,-246,'fist',-.3),hF=(100,-90,'open',-.2),eN=.2,look=(-.3,-1.),nod=.5,sy=1.06,sx=.95,mouth='o',m=.6,earN=(-1.1,.6,1.),earF=(1.0,.6,1.),hide='ck')),       # under the cap
       (16,dict(hN=(-160,-150,'fist',-.6),hF=(-6,-176,'point',2.9),eN=.3,eF=.6,over='F',turn=-.8,look=(-.95,-.15),lean=-.16,earN=(-1.75,-.1,1.15),earF=(.2,.5,1.))),   # in the ear
       (24,dict(hN=(-104,-150,'fist',-.9),hF=(148,-196,'open',.4),eN=.2,eF=.5,turn=.9,nod=-.12,look=(.8,.6),lean=.16,earN=(-.5,.9,1.),earF=(.9,.7,1.),mouth='flat')),      # under the arm
       (32,dict(hN=(-46,-64,'open',.4),hF=(50,-64,'open',-.4),look=(0.,.9),mouth='scream',m=1.25,sy=1.12,sx=.92,eye=(1.3,1.3),pup=.5,earN=(-.2,.1,1.2),earF=(.2,.1,1.2)))]  # nowhere
    if t<40:
        b=seqp(t,L,base);i=max(j for j,(a,_) in enumerate(L) if t>=a);v=t-L[i][0]
        if i==0 and v>=4: b['sy']*=1.03 if t%4<2 else .97
        if i==4 and v>=4: b['sway']=3*(1 if t%4<2 else -1);b['rot']=.02*(1 if t%4<2 else -1)
        if i==2 and v>=4: b['hF']=(-6-(7 if t%4<2 else 0),-176,*b['hF'][2:])
    else:                                                        # everything hangs. Nothing moves but what falls
        k=step(t,[(40,0.),(42,1.12),(44,1.),(50,1.)]);d=step(t,[(40,0.),(50,.55),(52,1.1),(54,1.)]);b=dict(base,mouth='flat',eye=(1.15-.35*d,1.15-.35*d) if t<46 or t>=48 else (.05,.05),pup=1.,hN=(-78+4*d,-60*(1-k)-30-6*d,'rest',.2),hF=(94-6*d,-60*(1-k)-34-6*d,'rest',-.1),eN=.8,eF=-.8,look=(0.-.1*d,.2+.6*d),sy=1.04-.12*k+.0*d-.03*d,sx=.94,earN=(-.2-.60*k,.1+.8*k,1.),earF=(.2+.46*k,.1+.8*k,.98),turn=None if t>=52 else .3,stance=1. if t>=52 else 0.)
        if t>=52: b.pop('fN');b.pop('fF')
    EV=[(4,-60,-110,-1.4),(6,60,-120,1.2),(10,10,-240,.5),(12,-30,-250,-.8),(18,-130,-180,-1.2),(20,-150,-150,-.4),(26,-110,-120,-.9),(28,-96,-100,.3),(33,-110,-170,-1.5),(33,120,-170,1.6),(35,-60,-200,-.7),(35,70,-200,.8),(37,0,-210,.2),(39,-100,-120,-.5),(39,110,-120,.6)]
    for i,(a,x,y,vx) in enumerate(EV):                           # it is lint, but it does fall: up a little, down, one small hop, and it lies
        u=t-a
        if 0<=u<24:
            fx,fy=X-x*1.15-vx*2.6*min(u,16),FY+y*1.15-7.5*u+.95*u*u;fl_=FY+6+22*hs(i,8)
            if fy>fl_: fy=fl_-(10 if 1<=int(u)%4<3 and u<16 else 0)
            lintbit(c,fx,fy,(11+4*hs(i,1))*1.15,.5*u*(1 if vx>0 else -1) if fy<fl_-1 else i,3.,i)
    n=sum(t>=a+24 for a,*_ in EV);trail(c,n,X-190,X+200,9)
    cp=None if not 8<=t<16 else step(t-8,[(0,(-30,-236,.0)),(2,(-60,-286,-.5)),(4,(-56,-276,-.4))]);capon=not 8<=t<16
    hin(c,X,w=w,thread=.0,**{**b,'hide':'k' if 0 else 'ck'}) if not capon else hin(c,X,w=w,thread=0.,**{**b,'hide':b.get('hide','k')})
    if cp: botcap(c,X-cp[0]*1.15,FY+cp[1]*1.15,-cp[2],1.05,w)
    return homeend(fr,cam,0,8)
def a7_out(t):
    """t 0..47. Ready. Gone. And what he went for hangs in the air"""
    cam=(1080,650,1.20);k=dict(things=tuple(k for k in NS if k!='marble'),lit=.75,sl=150.,lc=MOC,fc=('#5A5F86','#454A70'));fr,c,PL=home(sway_(t),cam,**k);w=LWZ(cam)*1.04;bedback(c);bedfront(c,up=.0);homecookie(c);trail(c,22,SH_X+80,1740);trail(c,14,SH_X-190,SH_X+200,9);cork_(c,*REST[0],w);thing(c,'thimble',*REST[1],w);thing(c,'marble',SH_X-232,FY-34,-6.3,1.0,w);outline(c,'cap',*CAPX,0,1.10);botcap(c,*CAPX,0.,1.05)
    X0=866.;hk=None
    b=dict(LOOSE,sx=.86,sy=.97,hide='ck',look=(.85,.0),eye=(.95,.95),earN=(-.35,.4,1.02),earF=(.20,.3,1.02),hN=(-80,-36,'rest',.2),hF=(96,-92,'fist',.1),eN=.8,eF=-.5,mouth='flat')
    if t<14:
        q=step(t,[(0,1.),(8,.66),(12,.60)]);
        if t<8: b.update(sy=step(t,[(0,.97),(2,1.10),(4,1.04)]),mouth='smile',eye=(.7,.7),lean=-.05,look=(.9,-.1))
        else: b.update(sy=q,sx=.86*(1.16+.06*(t>=12)),lean=-.12,look=(.95,0.),mouth='grit',eye=(1.1,1.1),earN=(-.2,.3,1.),earF=(.35,.2,1.),hN=(-110,-50,'fist',.3))
        hin(c,X0,flip=1,w=w,**b);hk=(X0+(b['hF'][0]+4)*1.15,FY+(-92-30)*1.15*(1. if t<8 else .86),-.1)
    else:
        if t<18:
            x=(1150.,1640.)[(t-14)//2];b.update(sy=.86,sx=.95,lean=.2,look=(.95,0.),mouth='grit',eye=(1.2,1.2),hF=(130,-60,'open',.1),earN=(-1.5,-.2,1.15),earF=(-1.2,-.2,1.15),fN=(-90,0,-.6),fF=(80,-6,.3));smr(c,x,FY,100,0,.62,lambda:hin(c,x,flip=1,w=w,sh=False,**b));speed(c,x-420,FY-90,x-120,FY-90,6,9,'#C9C4DC',.6)
        HX_,HY_=970.,FY-141.;fl=FY-26.
        if t<24: hk=(HX_,HY_+(2 if t in(18,19) else 0),-.1)       # it hasn't noticed yet
        elif t<27: hk=(HX_,HY_+60.,.3)
        elif t<44:
            hk=(HX_+step(t,[(24,0),(28,12),(30,18)]),fl-step(t,[(26,0.),(28,26.),(30,0.)]),step(t,[(26,1.2),(28,1.9),(30,1.62)]))
    # the arm: long, thin, and it knows where the floor is but not where the hook is
    if t>=34:
        U=step(t,[(34,(1330,FY-110)),(36,(1170,FY-14)),(38,(1120,FY-70)),(40,(1010,FY-26)),(42,(1010,FY-30)),(44,(1420,FY-150)),(46,(1900,FY-190))]);kd='flat' if t<40 else 'fist'
        S=(2140,FY-130);Q=Pen(c,w*1.05);m=((1560+U[0])/2,min(S[1],U[1])-(130 if t<44 else 20));arm_long(Q,S,m,U,kd)
        if t>=42: hk=(U[0]-52,U[1]-(6 if t<44 else 20),1.62 if t<44 else 1.2)
    hk and wire(c,*hk,1.30 if t<14 else 1.62,1.,w*.9)
    if 26<=t<28 or 36<=t<38: x=960 if t<30 else 1140;[dash(c,x+q*50,FY-16,x+q*92,FY-34,7,'#E6E2F2') for q in(-1,1)]
    I.flakes(c,[(16,930,FY-100,1.6,11),(16,1050,FY-140,2.2,10),(18,1300,FY-90,1.4,10),(18,1180,FY-60,1.,9)],t,life=40);return homeend(fr,cam,0,14,nk=1.)
def arm_long(P,S,m,U,kind):
    A_=cr([S,m,((m[0]+U[0]*2)/3,(m[1]+U[1]*2)/3-10),U],False,10);P.tube([tuple(A_[i]) for i in np.linspace(0,len(A_)-1,7).astype(int)],(34,31,28,26,24,23,22),FU,ends=(False,False));fluff2.hand(P,U[0],U[1],pi+.25 if kind=='flat' else pi+.5,kind,-1,1.75)
SW=[0.]
def sway_(t): return 0.
shadow0=I._sh0
# ================================================================ the belly laughs
def tumble(c,x,y,s,a,f):
    """round its own middle"""
    c.save();c.translate(x,y);c.rotate(a);f();c.restore()
def e1_bounce(t):
    """t 0..90. Small. Higher. And the third time only one of them comes down"""
    HIT=[(12,20.),(26,44.),(48,30.)];amp=sum(a*math.exp(-(t-T)*.26) for T,a in HIT if T<=t<T+16);E.quake(amp,t*1.57)
    cam=(1300,-505,1.22) if not 52<=t<78 else (1312,-505,2.15);k=(hs(t,1)-.5)*26*math.exp(-(t-26)*.4) if 26<=t<34 else 0;fr=Frame('#000000');cam=(cam[0],cam[1]+k,cam[2]);fr.world(cam);c=fr.c;hall(c,cam,0,0.,1.);stagethings(c);w=LWZ(cam);X=FX+40;M=MX2+6
    r=jump(t,[(2,0,0,70,6,4),(14,0,0,235,10,2),(78,0,0,1150,16,4)],0);q=jump(t,[(4,0,0,84,4,2),(14,0,0,150,8,4)],0);g=gy(X)+5;gm=gy(M)+5
    b=dict(mouth='laugh',m=.9,eye=(1.,1.),look=(.7,.4),hN=(-104,-60,'open',-.1),hF=(130,-64,'open',.1),eN=.6,eF=-.6,sy=r['sy'],sx=r['sx'],**ears(r));d=dict(eye=(1.1,1.1),look=(.8,-.5),tuft=(.25,.7,1.),sy=q['sy'],sx=q['sx'],hN=(-34,-24),hF=(38,-26));rot=0.;up=r['up'];mu=q['up'];on=False;sm=None;mrot=0.
    if r['phase']=='air': b.update(hN=(-118,-186,'open',-.2),hF=(150,-190,'open',.2),eN=-.7,eF=.7,fN=(-50,18,-.3),fF=(66,14,.3))
    if q['phase']=='air': d.update(hN=(-44,-64),hF=(48,-66),fN=(-24,4),fF=(28,4))
    if 16<=t<26: rot=(20,100,180,262,330)[(t-16)//2];b.update(eye=(.05,.05),hN=(-70,-40,'fist',.3),hF=(100,-44,'fist',-.3),fN=(-30,-12,0.),fF=(40,-14,0.),sy=.94,sx=1.02,mouth='laugh')
    if t<2: b.update(mouth='smile',look=(.75,.6),hN=(-98,-36,'rest',.2),hF=(112,-40,'rest',-.1))
    if t>=26:                                                    # he comes down, and that is a seesaw
        u=t-26
        if u<20:
            b.update(mouth='laugh' if u<6 else 'smile' if u<10 else 'flat',eye=(.05,.05) if u<4 else (1.,1.) if u!=16 and u!=17 else (.05,.05),look=(.75,.6) if u<10 else (.75,.75) if u<12 else (.55,-1.) ,hN=(-98,-36,'rest',.2),hF=(112,-40,'rest',-.1),eN=.8,eF=-.8)
            if u>=10: b.update(earN=(-.36,.3,1.),earF=(.24,.2,1.),nod=.35 if u>=12 else 0.,sy=1. if u!=12 and u!=13 else 1.05)
            mu=(260.,700.,1400.)[min(2,u//2)];sm=.45 if u<4 else None;d.update(eye=(1.3,1.3),look=(0.,1.),tuft=(.0,.0,.9),hN=(-20,-12),hF=(24,-12),sy=1.2,sx=.85);mrot=0
        else:
            u=t-46;on=u>=2;S=step(u,[(0,(1.,1.)),(2,(.50,1.42)),(4,(.62,1.28)),(6,(1.08,.94)),(8,(.97,1.02)),(10,(1.,1.))]);b.update(sy=S[0],sx=S[1],nod=0.,look=(.55,-1.) if u<2 else (0.,0.),mouth='flat',eye=(1.,1.) if u<2 else (.05,.05) if u<6 else (1.25,1.25) if u<8 else (1.,1.),hN=(-98,-36,'rest',.2) if not 2<=u<6 else (-150,-20,'open',.6),hF=(112,-40,'rest',-.1) if not 2<=u<6 else (170,-20,'open',-.6),eN=.8,eF=-.8,earN=(-1.45,.2,1.) if 2<=u<6 else (-.85,.8,1.),earF=(1.4,-.1,1.) if 2<=u<6 else (.78,.8,1.))
            d.update(eye=(1.2,1.2),look=(0.,1.),sy=step(u,[(0,1.35),(2,.60),(4,.74),(6,1.1),(8,1.)]),sx=step(u,[(0,.78),(2,1.34),(4,1.2),(6,.94),(8,1.)]),tuft=step(u,[(0,(-.1,-.1,1.3)),(2,(1.2,.9,1.)),(4,(.8,.8,1.)),(6,(-.1,.3,1.1)),(8,(.25,.7,1.))]),hN=(-30,-18),hF=(34,-18))
            if u<2: mu=330.
            if u>=16: b.update(look=(.15,-1.));d.update(eye=(1.,1.),look=(0.,.9))
            if 22<=u<32: z=(u-22)//2%2;b.update(mouth='laugh',m=1.,eye=(.05,.05),sy=(1.05,.95)[z],sx=(.97,1.03)[z],look=(0.,0.));d.update(eye=(.08,.08),sy=(.94,1.06)[z])
            if u>=32: b.update(sy=r['sy'],sx=r['sx'],mouth='laugh' if t>=82 else 'grit',m=1.,eye=(1.,1.),look=(.1,-1.),**ears(r));d.update(eye=(1.2,1.2),sy=1.,hN=(-36,-20),hF=(40,-20))
            if t>=82: b.update(hN=(-118,-190,'open',-.2),hF=(150,-194,'open',.2),eN=-.7,eF=.7,fN=(-50,18,-.3),fF=(66,14,.3));d.update(hN=(-44,-64),hF=(48,-66))
    I.shadow(c,X+16,g,100*(1-.45*min(1,up/200.)),14,SH,.5)
    if t<26 or (26<=t<30): I.shadow(c,M+4,gm,44*(1-.5*min(1,mu/160.)),8,SH,.5)
    if rot: tumble(c,X,g-up-105,1.,rot,lambda:fluff(c,0,105,1.,w,1,seed=1,**{**THIN,**b,'sx':b['sx']*.80}))
    else: fluff(c,X,g-up,1.,w,1,seed=1,**{**THIN,**b,'sx':b['sx']*.80})
    if on: mote(c,X+8,g-up-202*b['sy'],1.,w*.95,-1,seed=2,**d)
    elif t<46 and mu<1300 or t>=46:
        mx,my=(M,gm-mu) if t<46 else (X+8,g-mu-150)
        if t>=46: speed(c,mx,my-420,mx,my-90,4,8,sp=26)
        smr(c,mx,my,36,90,sm,lambda:mote(c,mx,my,1.,w*.95,-1,seed=2,**d)) if sm else mote(c,mx,my,1.,w*.95,-1,seed=2,**d);26<=t<30 and speed(c,mx,gm-30,mx,my+40,4,8,sp=26)
    if 26<=t<34: [puff(c,X+q*(120+14*(t-26)),gy(X+q*(120+14*(t-26)))-14,44,(t-26)/8.,i,col='#A08A9B',sh='#7A6177') for i,q in enumerate((-1,1,-1.4,1.5))]
    if 48<=t<54: [dash(c,X+cos(a)*(70+9*(t-48)),g-150+sin(a)*(60+8*(t-48)),X+cos(a)*(104+16*(t-48)),g-150+sin(a)*(90+14*(t-48)),7,'#F6E3B0') for a in(-2.8,-2.3,-.8,-.35)]
    f=finish(fr,cam,t,34);E.quake(0,0);return f
def hangs(t,i,h,T1=30,fall=6):
    """thrown up at 8, stands in the air from 16, falls from T1: height, and how far it has turned (0..1)"""
    if t<8: return 0.,0.
    u=step(t,[(8,.30),(10,.62),(12,.85),(14,1.03),(16,1.)])
    if t>=T1: v=min(1.,(t-T1+2)/float(fall));u=1-v*v
    return h*u,step(t,[(8,.3),(10,.6),(12,.85),(14,1.04),(16,1.)]) if t<T1 else max(0.,u)
def e3a(t):
    """hic. Everything is in the air, and there it stays until they look down"""
    amp=(58*math.exp(-(t-8)*.16) if t>=8 else 0)+(44*math.exp(-(t-44)*.24) if t>=44 else 0);E.quake(amp if t<16 or t>=44 else 0.,t*1.57);k=((hs(t,1)-.5)*50*math.exp(-(t-8)*.4) if t>=8 else 0)+((hs(t,2)-.5)*36*math.exp(-(t-44)*.4) if t>=44 else 0)
    cam=(620,-420,.95) if t<12 else (610,-520,1.0) if t<20 else (655,-625,2.0) if t<36 else (610,-520,1.0) if t<40 else (590,-420,1.0);cam=(cam[0],cam[1]+k,cam[2]);fr=Frame('#000000');fr.world(cam);c=fr.c;hall(c,cam,0,2.*sin(t*1.57)*min(1,amp/40.),1.)
    H=lambda i,h,T1,f=6:hangs(t,i,h,T1,f)
    for i,(x,r,a,f) in enumerate(((-420,40,.05,.40),(-352,38,-.12,.42),(-385,36,.02,.40),(520,38,-.18,.42),(900,36,.2,.4))): h,u=H(i,430+90*hs(i,1),40+2*i);coin(c,x+60*u*(hs(i,3)-.5),gy(x)+10-(14 if i==2 else 0)-h,r,a+u*2.2*(hs(i,4)-.5),f+(1-f)*u)
    h,u=H(1,500,40);die(c,250+20*u,gy(250)-14-h,1.05,-.18+1.1*u);h,u=H(2,560,44);thing(c,'domino',-190,gy(-190)-36-h,.42-1.3*u,1.1);h,u=H(3,380,42);KH=h;king(c,60,gy(60)+8-h,.98,.03+.85*u,crown=False)
    h,u=H(4,640,48,8);rx,ry=52+18*u,gy(60)-188-h;[ring(c,rx,ry,1.05,-.1+.9*u,4.6,q) for q in(False,True)]
    X0,M0,SX=580.,752.,650.;up=0.;w=LWZ(cam);sg=gy(SX)-30
    b=dict(mouth='o',m=.8,eye=(1.2,1.2),look=(.1,.1),hN=(-124,-150,'open',-.2),hF=(150,-154,'open',.2),eN=-.6,eF=.6,earN=(-.5,.4,1.05),earF=(.4,.4,1.05),fN=(-46,18,-.4),fF=(62,14,.4));d=dict(eye=(1.2,1.2),look=(0.,0.),hN=(-42,-54),hF=(46,-56),tuft=(.1,.3,1.15),fN=(-24,4),fF=(28,4))
    ra=rb=0.;sy_=None;sit=False
    if t<8:                                                      # they have come down in a sock, and find that quite good
        sit=True;S=step(t,[(0,(1.,1.)),(6,(.80,1.12))]);sy_=sg+(14 if t>=6 else 0);b.update(sy=S[0],sx=S[1],hN=(-94,-70,'open',.2),hF=(122,-70,'open',-.2),eN=.6,eF=-.6,fN=(-40,0,0.),fF=(56,0,0.),mouth='smile',eye=(1.05,1.05) if t<6 else (1.25,1.25),look=(.8,.4) if t<4 else (0.,.9),earN=(-.36,.3,1.05) if t<6 else (.1,.5,1.),earF=(.24,.2,1.05) if t<6 else (.6,.5,1.));d.update(sy=S[0],sx=S[1],eye=(1.1,1.1),look=(-.8,-.7) if t<4 else (0.,.8),tuft=(.25,.7,1.),hN=(-36,-40),hF=(40,-42),fN=(-15,0),fF=(15,0));fy=sy_-22;my=sy_-16;boat(c,SX,sy_,.62,0.,5.)
    elif t<16:
        u=(t-8)//2;h=(150.,340.,470.,540.)[u];fy=gy(X0)-h;my=gy(M0)-h*1.06+30;ra=(-6,-14,-20,-24)[u];rb=(20,48,70,80)[u];b.update(sy=(1.3,1.2,1.08,1.)[u],sx=(.78,.86,.95,1.)[u],earN=((-.1,.9,1.) if u<2 else (-.4,.2,1.1)),earF=((.7,.9,1.) if u<2 else (.4,.2,1.1)),mouth='o');boat(c,SX+60*(1-u/3.),sg-(60.,150.,215.,250.)[u],.62,(.0,.2,.3,.34)[u],5.);u<2 and speed(c,X0,gy(X0)-20,X0,fy+20,5,9)
    elif t<36:
        fy=gy(X0)-530;my=gy(M0)-530;ra=-22;rb=76;boat(c,SX,sg-244,.62,.33,5.);lk=step(t,[(16,(.1,.1)),(18,(.15,1.)),(24,(.95,.05)),(28,(0.,.05))]);b.update(look=lk,mouth='o' if t<20 else 'flat',eye=(1.2,1.2),pup=1. if t<18 else .7);d.update(look=(0.,0.) if t<20 else (0.,1.) if t<24 else (.8,-.4),eye=(1.2,1.2) if t not in(24,25) else (.08,.08))
        b.update(earN=(-.5,.4,1.05) if t<20 else (-.15,.1,1.12),earF=(.4,.4,1.05) if t<20 else (.12,.1,1.12))
    else:
        v=t-36;T_=[(0,0),(2,1),(4,2),(6,3)];j=min(4,v//2)
        if v<4: fy=(gy(X0)-470,gy(X0)-330)[j];my=fy+10;sy_=sg-(230.,216.)[j];b.update(sy=(1.18,1.34)[j],sx=(.88,.76)[j],eye=(1.25,1.25),look=(0.,1.),mouth='scream',m=1.1,hN=(-60,-230,'open',-.1),hF=(80,-234,'open',.1),earN=(-.12,.0,1.25),earF=(.10,.0,1.25));d.update(sy=1.2,sx=.86,tuft=(0.,.05,1.3),hN=(-30,-80),hF=(34,-82),eye=(1.3,1.3))
        else:
            sit=True;sy_=sg-step(v,[(4,150.),(6,60.),(8,-6.),(10,8.),(12,0.)]);q=step(v,[(4,(.62,1.25)),(6,(.90,1.04)),(8,(.46,1.42)),(10,(.60,1.3)),(12,(.72,1.18)),(16,(1.12,.92)),(18,(.97,1.02)),(20,(1.,1.))]);b.update(sy=q[0],sx=q[1],hN=(-94,-70,'open',.2),hF=(122,-70,'open',-.2),eN=.6,eF=-.6,fN=(-40,0,0.),fF=(56,0,0.),mouth='grit' if v<16 else 'smile',eye=(.05,.05) if v<16 or v in(26,27) else (1.1,1.1),look=(0.,0.) if v<20 else (.8,.4),earN=(-1.4,.5,1.) if v<12 else (-1.,.9,1.) if v<16 else (-.36,.3,1.05),earF=(1.35,.4,1.) if v<12 else (.95,.8,1.) if v<16 else (.24,.2,1.05))
            d.update(sy=q[0],sx=q[1],eye=(.08,.08) if v<18 else (1.15,1.15),look=(.8,-.7),tuft=(1.1,1.,1.) if v<14 else (-.1,.2,1.15) if v<18 else (.25,.7,1.),hN=(-36,-40),hF=(40,-42),fN=(-15,0),fF=(15,0));fy=sy_-22;my=sy_-16
        boat(c,SX,sy_,.62,.18 if v<4 else 0.,5.)
    tr=lambda f,x,y,a,h:tumble(c,x,y-h,1.,a,lambda:f(h))
    tr(lambda h:fluff(c,0,h,1.,w,1,seed=1,**{**THIN,**b,'sx':b.get('sx',1.)*.76}),X0,fy,ra,110);tr(lambda h:mote(c,0,h,1.,w,-1,seed=2,**d),M0,my,rb,36)
    if sit: sockfront(c,SX,sy_)
    if t>=44 and t<52: [puff(c,SX+q*(230+12*(t-44)),gy(SX+q*(230+12*(t-44)))-10,44,(t-44)/8.,i,col='#A08A9B',sh='#7A6177') for i,q in enumerate((-1,1,-1.2,1.3))]
    f=finish(fr,cam,t if t<16 or t>=36 else 16,60);E.quake(0,0);return f
def sockfront(c,sx,sy_):
    c.save();c.translate(sx,sy_);P=Pen(c,5.);X=P.shape(R_([(-372,-292,0),(-250,-150),(-80,-84),(90,-74),(240,-124),(372,-292,0),(420,-200),(300,-70),(80,0),(-140,-20),(-320,-140)],0,0,0,.62),'#D9CFBB');P.clip(X,lambda:([P.fill(R_([(q_,-420,0),(q_+52,-420,0),(q_+70,60,0),(q_+10,60,0)],0,0,0,.62),'#5B7D66') for q_ in(-380,-270,-160,-50,60)],P.fill(R_([(290,-440,0),(520,-440,0),(520,-120,0),(330,-250)],0,0,0,.62),'#5B7D66')));c.restore()
from escape import boat,king,things10,nbegin,nend,looseeyes,nlayer,ball,bellyear,wrong,EA,EB,EL,SNC
from fluff2 import ear,clip_
def e12_pump(t):
    """t 0..66. Like a snowman, and then with the pump: every stroke gives one thing, and what is there stays"""
    cam=(1330,800,1.75);w=LW*1.05;fr,c=nbegin(cam,1.);G=962.;X=1420.;s=1.12;d=dict(eye=(1.,1.),look=(.7,-.5),tuft=(.2,.6,1.05));T=[30,37,44,51,58];n=sum(t>=z for z in T)
    with nlayer(c):
        things10(c,400,1.);mr=0.;up=0.
        if t<16: looseeyes(c,1386,930,1.,step(t,[(0,(-.9,-.1)),(6,(-.9,-.3)),(10,(-.9,-.5))]),0. if t not in(6,7) else 1.)      # his eyes still lie there, and see it coming. It rolls over them
        if t<28:                                                 # push. Push. PUSH. Three goes, and it is bigger each time
            J=[(0,1250.,.26),(2,1268.,.32),(4,1290.,.40),(10,1306.,.44),(12,1332.,.56),(14,1356.,.66),(20,1372.,.72),(22,1396.,.86),(24,1424.,1.04),(26,X,1.)];bx,g=step(t,[(a,(x,g_)) for a,x,g_ in J]);go=t in(0,1,2,3,12,13,14,15,22,23,24,25);pre=t in(10,11,20,21)
            ball(c,bx,G,s,g,(bx-1250)*.021 if t<26 else 0.,w);mx=bx-104*s*g-(40 if pre else 30);d.update(lean=.42 if go else -.10 if pre else .22,sy=.92 if go else .78 if pre else 1.,sx=1.05 if go else 1.14 if pre else 1.,hN=(30,-44),hF=(52,-54),fN=(-34,-4),fF=(4,0),eye=(.08,.08) if go else (.8,.8),slant=(.5,-.5),look=(.6,0.),tuft=(-.4,-.3,1.1) if go else (.7,.8,1.))
        else:
            v=t-(T[n-1] if n else 28);sq=1. if n==0 else step(v,[(0,.80),(2,1.13),(4,1.),(5,1.)]);hit=n>0 and v<2
            c.save();c.translate(X,G);c.scale(1/sq**.6,sq);c.translate(-X,-G);z=lambda i:0. if n<i else (.55 if v<2 else 1.14 if v<4 else 1.) if n==i else 1.
            if n<5:
                if n>=2: c.save();c.translate(X,G);c.scale(s,s);ear(Pen(c,w/s,None,1),34,-196,.16-.25*(n==2 and v<2),.35,.96*z(2));c.restore()
                ball(c,X,G,s,1.,0.,w)
                if n>=3: bellyear(c,X,G,s,lambda a,b_:(a,b_),EA,EB,EL*z(3),w)
                if n>=1: looseeyes(c,X+14*s,G-147*s,s*(z(1) if n==1 else 1.),((0.,0.) if v<4 else (-.7,.1)) if n==1 else (.2,-1.) if n==2 else (.6,.9) if n==3 else (-.7,.6),1. if n>=1 and hit and n>1 else 0.,48,w)
                if n>=4: c.save();c.translate(X,G);c.scale(s,s);clip_(Pen(c,w/s,None,1),-70,-62,-.7,z(4));c.restore()
            else: wrong(c,X,G,s,w,(EA,EB,EL),mouth='o' if v<6 else 'flat',m=.7,eye=(1.25,1.25) if v<6 else (1.,1.),look=(.1,0.) if v<6 else (-.75,.3),earF=(.16,.35,.96),hN=(-126,-90,'open',.0) if v<4 else (-98,-36,'rest',.2),hF=(150,-90,'open',0.) if v<4 else (122,-34,'rest',-.1),eN=.4 if v<4 else .8,eF=-.4 if v<4 else -.8)
            c.restore()
            if n and v<4: r0=(150+26*v)*s;[dash(c,X+cos(a)*r0,G-120*s+sin(a)*r0,X+cos(a)*(r0+46-8*v),G-120*s+sin(a)*(r0+46-8*v),7,'#F0ECF4') for a in np.linspace(0,2*pi,9)[:-1]]
            # the little one is the pump: up, and with both feet on it
            nx=[z_ for z_ in T if z_>t];to=(nx[0]-t) if nx else 99;mx=X-168
            if hit: up=0.;d.update(sy=.62,sx=1.3,tuft=(1.1,.9,1.),eye=(.08,.08),hN=(20,-14),hF=(40,-16));mx=X-150
            elif to<=2: up=95.;d.update(sy=1.22,sx=.85,tuft=(-.2,-.1,1.2),hN=(24,-70),hF=(44,-74),lean=.2);mx=X-158
            elif to<=4: up=120.;d.update(sy=1.05,sx=.96,tuft=(-.3,-.3,1.15),hN=(-26,-66),hF=(44,-72));mx=X-168
            elif n==0 or n==5: d.update(look=(.8,-.7),hN=(-34,-18),hF=(38,-18));mx=X-176
            else: d.update(sy=1.08,sx=.96);mx=X-172
        shadow0(c,mx+6,G+8,50*(1-.4*min(1,up/120.)),8,'#4A4460',.5);mote(c,mx,G+8,1.2,w,1,seed=2,up=up,**d)
    return nend(fr,cam,0,1.,70)
# ================================================================ morning
def m3_start(t):
    """t 0..20. Out of bed: he doesn't walk, he falls out, and looks up at once"""
    import morning as MO;cam=(810,668,1.52);w=LWZ(cam)*1.04;fr,c,PL=MO.den(0,cam,things=MO.ALL+('clip','button'),cap_=True);bedback(c);bedfront(c,up=step(t,[(0,2.3),(2,1.7),(4,.7),(6,-.15),(8,.1)]));r=jump(t,[(0,560.,870.,120,4,0)],560.);v=t-4
    b=dict(MO.SAG,mouth='flat',eye=(.75,.7),look=(.5,-.1),hN=(-100,-40,'rest',.2),hF=(120,-44,'rest',-.1),eN=.8,eF=-.8,hide='ck',earN=(-.45,.9,1.),earF=(.38,.8,.98))
    if t<4: b.update(sy=1.12,sx=.92,lean=.22,hN=(-110,-150,'open',0.),hF=(150,-110,'open',.2),eN=-.5,eF=.4,fN=(-70,20,-.5),fF=(50,22,.2),eye=(.05,.05),earN=(-1.2,.0,1.05),earF=(-.6,.1,1.05),mouth='o',m=.5)
    else: S=step(v,[(0,(.52,1.45)),(2,(.62,1.32)),(4,(1.0,1.0)),(6,(.90,1.08)),(8,(.94,1.05))]);b.update(sy=S[0]*.95,sx=S[1]*1.02,eye=(.05,.05) if v<4 or v in(8,9) else (.75,.7),earN=(1.1,.9,1.) if v<4 else (-.2,.6,1.) if v<6 else (-.55,.9,1.),earF=(1.3,.8,1.) if v<4 else (.5,.6,1.) if v<6 else (.38,.8,.98),look=(.5,-.1) if v<10 else (-.45,-1.),nod=0. if v<10 else .3)
    hin(c,r['x'],flip=1 if t<14 else -1,w=w,up=r['up'],**b)
    if 4<=t<12: [puff(c,870+q*(110+9*(t-4)),FY-10,26,(t-4)/8.,i,col='#D8A070',sh='#B57E54') for i,q in enumerate((-1,1))]
    return MO.denend(fr,cam,0)
def m6_run(v):
    """v 0..34. He has seen it. The legs are off already, the rest is still thinking"""
    import morning as MO;X=2600.;cam=(X-150,752,1.62);fr,c=MO.day(cam);w=LWZ(cam);b=dict(MO.IMP,look=(.95,0.),mouth='o',m=.6,eye=(1.25,1.25),btn=19,hide='')
    if v<6: S=step(v,[(0,(1.14,.92)),(2,(.80,1.16)),(4,(.74,1.20))]);b.update(sy=S[0],sx=S[1],mouth='o' if v<2 else 'grit',hN=(-120,-90,'fist',.3),hF=(120,-94,'fist',-.3),eN=.5,eF=-.5,lean=0. if v<2 else -.10,earN=(-.1,.0,1.2) if v<2 else (-.4,.5,1.),earF=(.1,.0,1.2) if v<2 else (.2,.5,1.));hin(c,X,GY,1.15,w,-1,**b)
    elif v<18:                                                   # on the spot
        j=(v//2)%2;up=26+4*j;sg=1.15;P=Pen(c,w)
        shadow0(c,X,GY+2,120,14,'#1A1017',.45)
        for q in(-1,1): cx_=X+q*34;c.drawPath(topath(np.array([(cx_+40*cos(a),GY-30+32*sin(a)) for a in np.linspace(0,2*pi,24,endpoint=False)])),fillp(LI,.45));[Pen(c,w).stroke(np.array([(cx_+(20+12*k)*cos(a),GY-30+(16+10*k)*sin(a)) for a in np.linspace(v*.9+k*2.,v*.9+k*2.+2.2,9)]),3.6,False,(.3,.3)) for k in range(2)]
        for k in range(4): a=-v*.75+k*pi/2+(.4 if k%2 else 0);c.save();c.translate(X+(-34 if k%2 else 34)+38*cos(a),GY-28+30*sin(a));c.scale(-1.15,1.15);fluff2.foot(Pen(c,w/1.15),0,0,-a*.6,1,.9);c.restore()
        b.update(legs=False,up=up,mouth='grit',lean=-.16-.03*j,hN=(-128,-100-14*j,'open',.3),hF=(140,-104+14*j,'open',-.3),eN=.5,eF=-.5,earN=(-1.1-.12*j,-.2,1.08),earF=(-.8+.12*j,-.2,1.08),sy=.96);hin(c,X,GY,1.15,w,-1,sh=False,**b)
        [puff(c,X+70+34*((v-4-3*i)%12),GY-16-8*i,20+16*i,((v-4-3*i)%12)/12.,i,col='#D8B48A',sh='#B08A64') for i in range(3) if v>=6+2*i]
    elif v<22: k=(v-18)//2;x=X-(230.,760.)[k];b.update(mouth='grit',sy=.84,sx=1.,lean=.22,hN=(60,-80,'open',.1),hF=(150,-60,'open',.1),earN=(-1.6,-.2,1.2),earF=(-1.35,-.2,1.2),fN=(-100,-4,-.7),fF=(90,-8,.3));smr(c,x,GY,100,0,.66,lambda:hin(c,x,GY,1.15,w,-1,sh=False,**b));speed(c,x+140,GY-100,x+430,GY-100,6,10,'#FFF0D2',.7)
    if v>=18: u=v-18;[puff(c,X+dx+u*q*3,GY-r*.5-u*1.2,r+2.5*u,u/13.,i,col='#D8B48A',sh='#B08A64') for i,(dx,r,q) in enumerate(((60,60,1),(-10,46,-.4),(130,42,1.6),(20,34,.2)))]
    I.flakes(c,[(18,X-40,GY-190,-1.2,11),(19,X-200,GY-120,-2.,9)],v,life=40);return MO.dayend(fr,cam,0)
def m7_pov(v):
    """v 0..28. What he sees. It gets larger, and he has two hands and no idea"""
    import human as HU;from looks_a import armup;fr=Frame('#000000');c=fr.c;P=Pen(c,7.);R=(620,250,1080,520)
    F=lambda L,col:c.drawPath(topath(np.array(L,float)),fillp(col));x0,y0,x1,y1=R
    F([(-10,-10),(1930,-10),(x1,y0),(x0,y0)],'#6E7F8C');F([(-10,1090),(1930,1090),(x1,y1),(x0,y1)],'#56646F');F([(-10,-10),(x0,y0),(x0,y1),(-10,1090)],'#61717D');F([(1930,-10),(x1,y0),(x1,y1),(1930,1090)],'#4E5B66');F([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],'#D9CDB4')
    for a,b_ in(((-10,-10),(x0,y0)),((1930,-10),(x1,y0)),((1930,1090),(x1,y1)),((-10,1090),(x0,y1))): P.stroke(np.array([a,b_],float),6.,False,(0,0))
    for k in range(1,9): q=k/9.;[P.stroke(np.array([(-10+1940*q,-10),(x0+(x1-x0)*q,y0)],float),3.,False,(0,0),col='#5C6B78'),P.stroke(np.array([(-10,-10+1100*q),(x0,y0+(y1-y0)*q)],float),3.,False,(0,0),col='#52616D')]
    F([(-10,120),(330,215),(330,330),(-10,380)],'#FFE3A6');F([(-10,440),(330,350),(330,440),(-10,640)],'#FFE3A6');P.stroke(np.array([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],float),7.,True);P.shape([(850+46*cos(a),385+34*sin(a)) for a in np.linspace(0,2*pi,18,endpoint=False)],'#F4E9C8');P.shape([(850+20*cos(a),385+15*sin(a)) for a in np.linspace(0,2*pi,14,endpoint=False)],'#C9A24A')
    # two trouser legs as high as towers, a belly, and an arm that comes over it
    for L_ in([(1980,1240),(1330,1240),(1150,560),(1330,520)],[(1500,1300),(940,1300),(1010,590),(1160,560)]):
        X=P.shape([(*q,0) for q in L_],'#E4E0D6');P.clip(X,lambda:[P.fill([(L_[1][0]+(L_[0][0]-L_[1][0])*q,1300,0),(L_[1][0]+(L_[0][0]-L_[1][0])*(q+.07),1300,0),(L_[2][0]+(L_[3][0]-L_[2][0])*(q+.07),500,0),(L_[2][0]+(L_[3][0]-L_[2][0])*q,500,0)],'#6F86A8') for q in np.arange(.04,1.,.16)]);P.stroke(np.array(L_,float),8.,True)
    X=P.shape([(930,640),(1000,520),(1150,455),(1330,470),(1440,560),(1400,650),(1180,690),(1010,690)],'#E4E0D6');P.clip(X,lambda:[P.stroke(cr([(960+k*62,720),(975+k*56,560),(1010+k*46,440)],False),15.,False,(0,0),col='#6F86A8') for k in range(8)])
    P.tube([(1110,520),(960,500),(850,560)],(58,48,36),'#E4E0D6',ends=(False,False));P.shape([(872,520),(832,540),(842,598),(884,590)],'#8C2F36');hand_=[(850,548),(800,540),(752,560),(730,596),(744,606),(768,588),(752,630),(768,638),(792,600),(790,646),(808,648),(820,604),(836,636),(850,628),(848,590)];P.shape(hand_,'#D9A07A')
    # and it
    s_=step(v,[(0,.55),(2,.62),(4,.74),(6,.92),(8,1.2),(10,1.55),(12,2.05),(14,2.8),(16,3.9),(18,5.4),(20,7.6),(22,10.6),(24,15.),(26,21.)]);u=min(1.,max(0,s_-.55)/6.);x,y=780+190*u,640-60*u;rot=v*17.
    if s_>1.5: q=min(1.,(s_-1.5)/6.);c.drawColor(C('#2A1B22',.34*q))
    c.save();c.translate(x,y);c.rotate(rot);HU.crumb(c,0,-40*s_,s_);c.restore()
    # his hands: left? right? left?
    if v>=6:
        hx=step(v,[(6,700),(8,560),(10,820),(12,1220),(14,1330),(16,960),(18,540),(20,420),(22,650),(24,900)]);up=step(v,[(6,240),(8,0),(12,-40),(14,0),(18,-40),(20,0),(24,-60)]);tl=step(v,[(6,0),(8,-.1),(12,.2),(14,.12),(18,-.2),(20,-.12),(24,0.)]);k_='open'
        for sg in(-1,1): armup(c,(960+sg*250,1230),(hx+sg*(190 if v<24 else 300),800+up+(26 if sg*tl>0 else 0)),2.0,9.,k_,-pi/2+sg*.18+tl)
    vignette(c,WARM,.6);return fr.arr()
def i6a(t):
    """t 0..66. He wants it. First he looks whether anybody is looking. And then it looks at him"""
    cam=(1408,-404,3.0);fr,c=begin(cam,0,king_=False);w=LW*.62;g=gy(PX)+5;o=.05 if t in(40,56,57) else .6 if t in(41,) else 1.
    j=step(t,[(0,0.),(58,-5.),(60,0.),(62,-8.),(64,-14.)]);c.save();c.clipRect(skia.Rect(1000,-2000,2000,g-1));button(Pen(c,w),PX+28,g-10+j,20.5,.42,None if t<40 else (o,o),(0,0),(0,0) if t<48 else (-.7,-.3),flat=.92);c.restore();dust(c,PX+4,g+2,34,13,2);dust(c,PX+54,g+3,40,17,1)
    x=HX;gh=gy(x)+5
    B0=dict(turn=1.5,mouth='flat',look=(.9,.05),eye=(1.,1.),lean=.14,bend=.10,hN=(-92,-40,'rest',.2),eN=.8,eF=-.35,earN=(-.70,.6,1.),earF=(.05,.5,1.),hF=(108,-44,'rest',-.1));HH=lambda X,Y,k,r:(X-x,Y-gh,k,r)
    L=[(0,dict()),(8,dict(hF=HH(1240,-520,'open',-.5),lean=.02,sy=1.05,look=(.9,.2))),(12,dict(hF=HH(1376,-424,'open',.2),lean=.26,sy=.97,look=(.95,.3))),
       (22,dict(hF=HH(1376,-424,'open',.2),lean=.22,look=(-.95,.0),turn=.4,earN=(-.4,.2,1.05),earF=(.3,.2,1.05))),(29,dict(hF=HH(1376,-424,'open',.2),lean=.22,look=(.0,.05),turn=.9)),
       (34,dict(hF=HH(1398,-412,'rest',.3),lean=.32,sy=.95,look=(.95,.35),eye=(.8,.8))),
       (42,dict(hF=HH(1296,-470,'open',-.6),lean=-.16,sy=1.20,sx=.92,look=(.95,.3),eye=(1.3,1.3),pup=.6,mouth='o',m=.7,earN=(-.12,.0,1.22),earF=(.10,.0,1.22),hN=(-110,-110,'open',-.2))),
       (50,dict(hF=HH(1300,-462,'open',-.5),lean=-.10,sy=1.08,sx=.96,look=(.95,.3),eye=(1.22,1.22),pup=.7,mouth='o',m=.45,earN=(-.16,.1,1.15),earF=(.12,.1,1.15),hN=(-104,-90,'open',-.2)))]
    b=seqp(t,L,B0);
    if t in(30,31): b['eye']=(.05,.05)
    him(c,x,t,y=gh-5,w=w,**{**b,'sx':b.get('sx',1.)*.78})
    if t<38: star(c,PX+38,g-24,20*(1-t/60.) if t%8<4 else 11,0)
    if 42<=t<48: [dash(c,x+30+cos(a)*(120+7*(t-42)),gh-210+sin(a)*(70+6*(t-42)),x+30+cos(a)*(150+12*(t-42)),gh-210+sin(a)*(92+10*(t-42)),4,'#F6E3B0') for a in(-2.7,-2.2,-.9,-.4)]
    return finish(fr,cam,0,26,front=False)
def show(G,args):
    for a in args:
        n,r,*q=a.split(':');x,y=map(int,r.split('-'));st=int(q[0]) if q else 2;F=[]
        for t in range(x,y,st): f=cv2.resize(G[n](t),(480,270),interpolation=cv2.INTER_AREA).copy();cv2.putText(f,str(t),(6,22),0,.7,(255,255,255),2);F.append(f)
        while len(F)%4: F.append(np.zeros_like(F[0]))
        S=np.vstack([np.hstack(F[i:i+4]) for i in range(0,len(F),4)]);cv2.imwrite(f'/tmp/acts_{n}.jpg',cv2.cvtColor(S,cv2.COLOR_RGB2BGR),[1,86])
if __name__=='__main__': show(globals(),sys.argv[1:])
