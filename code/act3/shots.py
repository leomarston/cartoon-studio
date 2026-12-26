from anim import *
import functools
BG={}
def bgof(name,cam,**k):
    if name not in BG: BG[name]=street(cam,**k)
    return BG[name].copy()
SH={}
def shot(name,n):
    def d(fn): SH[name]=(n,fn); return fn
    return d
two=lambda f:f//2*2
# ---------------------------------------------------------------- 1. it arrives
S1K0=dict(root=(40,900,-60),rot=(-14,-6,4),lid=30,Rh=(-140,980,40),Lh=(230,960,20),Ra=(-20,800,-70),La=(110,820,-90),Rf=(-.2,-1,.5),Lf=(.2,-1,.5),claw=dict(R=40,L=40),frown=20)
S1L=P(S1K0,root=(40,112,-60),rot=(-14,14,0),lid=6,Rh=(-150,44,70),Lh=(215,44,50),Ra=(-38,14,-60),La=(118,14,-84),claw=dict(R=50,L=50),Rf=(0,-1,.3),Lf=(0,-1,.3))
S1U=P(S1L,root=(40,166,-60),rot=(-14,2,2),lid=20); S1I=P(S1L,root=(40,150,-60),rot=(-14,6,0),lid=14); S1A=P(S1L,root=(40,128,-76),rot=(-14,24,-2),lid=2,frown=30)
S1R=P(S1L,root=(40,160,-40),rot=(-14,-6,-3),lid=54,Rh=(-190,150,40),Lh=(255,170,30),Rf=(-.5,.2,1),Lf=(.5,.3,1),claw=dict(R=60,L=60),frown=34)
S1W=P(S1L,root=(56,150,-70),rot=(-34,4,8),lid=26,Rh=(-40,250,120),Lh=(230,60,10),Rf=(.4,.6,.7),claw=dict(R=24,L=44)); S1H=P(S1L,root=(20,138,-60),rot=(6,8,-10),lid=40,Rh=(-250,70,-40),Lh=(235,110,30),Rf=(-1,-.2,-.1),claw=dict(R=30,L=46)); S1E=P(S1H,rot=(12,4,-12),Rh=(-262,120,-90),Rf=(-1,.3,-.3),lid=30)
S1T=[(12,S1K0),(18,S1L,'in'),(22,S1L),(27,S1U,'out'),(32,S1I,'io'),(36,S1I),(42,S1A,'io'),(48,S1R,'snap'),(64,S1R),(70,S1W,'io'),(74,S1W),(78,S1H,'in'),(84,S1E,'out')]
@shot('s1',90)
def s1(f):
    cam=Cam((-150,38,420),(20,165,-60),58,roll=5); im=bgof('s1',cam); g=two(f); p=keys(g,S1T)
    if 48<=g<64: j=(g//2)%2*2-1; p=P(p,rot=(p['rot'][0]+j*1.2,p['rot'][1]+j*1.0,p['rot'][2]),lid=p['lid']+j*4)
    m,o=skip(p) if g>=8 else (Mod(),None)
    # the parked car
    hop=0 if g<18 else max(0,math.sin((g-18)/8*math.pi))*16 if g<26 else 0; c0=V(-250,hop,-330); R=rot(8,-hop*.3,hop*.35)
    if g>=78: t=(g-78)/24.; c0=V(-250-900*t,240*t-300*t*t+10,-330-500*t); R=rot(8+t*210,t*60,-t*330)
    if g<94: car(c0,R,m)
    im,cel,T=comp(im,m,cam,look(g0=9)); fx=Fx()
    for a in PUF1: a.draw(fx,cam,g)
    for b in BIT1: b.draw(fx,cam,g)
    if 50<=g<62:                                              # the roar pushes the air
        q,_,_=cam.pr(o['mouth']); rays(fx,q[0],q[1],g,26,430,1500,'#ffe9cf',(2,9),a=150)
    if 77<=g<=80: q,_,_=cam.pr(V(-240,80,-250)); star(fx,q[0],q[1],250 if g<80 else 170,seed=g)
    im=lay(im,fx); s=shake(f,18,26,16)
    if 48<=f<64: s=((f%4-1.5)*3,((f//2)%2*2-1)*5)
    if f>=78: s=shake(f,78,18,10,3)
    return grade(im,s)
PUF1=[Puff(40,4,-50,16,46,420,.22,24,seed=3,born=18),Puff(-60,4,20,8,34,300,.5,20,seed=5,born=19),Puff(-250,20,-300,9,34,260,.6,18,seed=8,born=78)]
BIT1=[Bits(40,6,-40,16,330,8,seed=2,born=18,up=1.2),Bits(-250,80,-270,14,420,8,seed=6,born=78,cols=('#8fc4d6','#c4c6d4','#4c86a8'),up=.8)]
# ---------------------------------------------------------------- 2. he slides in
def yaw180(p):
    """turn a whole pose round and put it somewhere"""
    return p
def place(p,x=0,z=0,yaw=0,dy=0):
    q=dict(D); q.update(p); R=rot(yaw); T=V(x,dy,z); o=dict(q)
    for k in('root','Rh','Lh','Ra','La'): o[k]=tuple(R@V(q[k])+T)
    for k in('Rf','Rp','Lf','Lp','tailh'):
        if q.get(k) is not None: o[k]=tuple(R@V(q[k]))
    for k in('pel','che','hea','Rft','Lft'): a=q[k]; o[k]=(a[0]+yaw,a[1],a[2])
    return o
RUN=dict(root=(0,66,0),pel=(0,16,0),che=(8,26,0),hea=(0,6,0),Rh=(-18,92,34),Lh=(24,84,-30),Rel=(-1,-.6,-.6),Lel=(1,.1,-1),Rf=(.2,.6,.8),Rp=(1,0,0),Lf=(.1,-.6,-.6),Lp=(-1,0,0),Rk='fist',Lk='fist',Ra=(-7,34,-44),La=(7,14,38),Rft=(0,70,0),Lft=(0,-14,0),face=dict(brow=(-1.2,.6),mouth='grit'))
RUN2=dict(root=(0,72,0),pel=(0,16,0),che=(-8,26,0),hea=(0,6,0),Rh=(-24,84,-30),Lh=(18,92,34),Rel=(-1,.1,-1),Lel=(1,-.6,-.6),Rf=(-.1,-.6,-.6),Rp=(1,0,0),Lf=(-.2,.6,.8),Lp=(-1,0,0),Rk='fist',Lk='fist',Ra=(-7,14,38),La=(7,34,-44),Rft=(0,-14,0),Lft=(0,70,0),face=dict(brow=(-1.2,.6),mouth='grit'))
RPA=dict(RUN,root=(0,62,0),Ra=(-7,40,-20),La=(7,9,2),Rft=(0,50,0),Lft=(0,0,0),Rh=(-24,82,6),Lh=(26,80,4)); RPB=dict(RUN2,root=(0,62,0),La=(7,40,-20),Ra=(-7,9,2),Lft=(0,50,0),Rft=(0,0,0),Rh=(-26,80,4),Lh=(24,82,6))
def runc(f,per=16):
    """a whole stride in `per` frames"""
    u=(f%per)/per*4; K_=[RUN,RPB if 0 else dict(RPA),RUN2,dict(RPB)]; i=int(u); return mix(K_[i],K_[(i+1)%4],u-i)
SKID=dict(root=(10,54,0),pel=(-52,-8,14),che=(-40,2,18),hea=(-6,6,4),Rh=(-44,96,-6),Lh=(46,46,-22),Rel=(-.6,-.5,-1),Lel=(.8,.6,-.6),Rf=(-.6,.6,.3),Rp=(0,-1,.3),Lf=(.4,-1,-.2),Lp=(-.3,0,-1),Rk='open',Lk='open',Ra=(-40,9,24),La=(34,9,-14),Rft=(-60,-6,0),Lft=(-50,0,0),face=dict(brow=(-1.4,.6),mouth='grit',look=(.3,0)))
STAND=dict(root=(0,70,0),pel=(-24,2,-4),che=(-22,6,4),hea=(-4,-6,2),Rh=(-30,72,14),Lh=(32,70,8),Rel=(-1,-.2,-.6),Lel=(1,-.2,-.6),Rf=(.1,-1,.3),Rp=(1,0,.2),Lf=(-.1,-1,.3),Lp=(-1,0,.2),Rk='fist',Lk='fist',Ra=(-20,9,8),La=(21,9,-8),Rft=(-34,0,0),Lft=(14,0,0),face=dict(brow=(-1.4,.7),mouth='flat'))
def p2(f):
    if f<12: return place(runc(f+2,14),470-34*f,430-9*f,-104)
    A=place(SKID,470-34*12,430-9*12,-160); K_=[(12,A),(26,place(SKID,-36,300,-172),'out'),(29,place(P(SKID,root=(6,50,0)),-38,299,-172)),(38,place(P(STAND,root=(0,74,0)),-40,298,-176),'out'),(43,place(STAND,-40,298,-176),'io')]
    return keys(f,K_)
L2=None
@shot('s2',58)
def s2(f):
    global L2
    if L2 is None: L2=Loose(p2,60,wind=lambda f:(90,10,120),d=(1,.1,.3))
    cam=Cam((-60,26,70),(-24,84,300),52,roll=-5); im=bgof('s2',cam); g=two(f); m,o=boy(L2(p2(g),g)); im,cel,T=comp(im,m,cam,look((.45,.72,-.55),rim=((.5,.3,.8),.66,'#ffa86a',.8))); fx=Fx()
    for a in PUF2: a.draw(fx,cam,g)
    for b in BIT2: b.draw(fx,cam,g)
    return grade(lay(im,fx),shake(f,12,7,10))
PUF2=[Puff(40-i*17,3,322-i*5,3,12,90,.5,16,seed=20+i,born=12+i*2,dirs=(-50,60)) for i in range(7)]; BIT2=[Bits(30-i*22,4,318,5,150,3,seed=30+i,born=13+i*3,dirs=(100,260),up=1.3) for i in range(4)]
# ---------------------------------------------------------------- 3. the eyes
S3P=dict(root=(0,72,0),pel=(-10,2,0),che=(-12,4,0),hea=(-6,0,0),Rh=(-30,72,14),Lh=(30,72,14))
EYES=[(0,dict(open=1.,wide=.7,look=(.1,.5),brow=(.6,1.2),mouth='flat',mw=.7),'io'),(8,dict(open=1.,wide=.8,look=(.1,.5),brow=(.7,1.3),mouth='flat',mw=.7),'io'),(12,dict(open=.25,wide=0.,look=(0,.2),brow=(-.6,.3),mouth='flat',mw=.8),'io'),(16,dict(open=.80,wide=0.,look=(-.1,.1),brow=(-1.8,.9),mouth='smirk',mw=1.),'snap'),(30,dict(open=.74,wide=0.,look=(-.1,.1),brow=(-1.9,1.),mouth='smirk',mw=1.),'io')]
def p3(f): t=E_('io',(f-9)/8); return P(S3P,face=keys(f,EYES),hea=(-6,-2+7*t-(3*math.sin(max(0,min(1,(f-8)/5))*math.pi)),1+3*t))
L3=None
@shot('s3',32)
def s3(f):
    global L3
    if L3 is None: L3=Loose(p3,34,wind=lambda f:(-260,30,-160) if f<14 else (-150,20,-120),d=(-1,.1,-.4))
    g=two(f); z=E_('io',f/32.); cam=Cam((26-4*z,122,104-20*z),(1,131,0),20,roll=-4); im=bgof('s3',Cam((60,120,300),(-60,190,-300),40,roll=-4)); im=cv2.GaussianBlur(im,(0,0),7); m,o=boy(L3(p3(g),g)); im,cel,T=comp(im,m,cam,look((-.55,.62,.6),lw=6.4,rim=((.75,.3,-.5),.62,'#ffa86a',.8),ground=None)); return grade(im)
# ---------------------------------------------------------------- 4. the chilli
B4=dict(root=(0,72,0),pel=(16,2,0),che=(20,2,-2),hea=(4,2,4),Lh=(34,74,8),Lel=(1,-.2,-.6),Rel=(-1,-.9,.1),Rk='pinch')
def face4(f): return keys(f,[(0,dict(open=.8,brow=(-1.6,.8),mouth='smirk',look=(-.5,0)),'io'),(16,dict(open=.8,brow=(-1.6,.8),mouth='smirk',look=(-.6,-.2)),'io'),(20,dict(open=.95,brow=(-1.2,.9),mouth='bite',mh=1.35,look=(-.7,-.5)),'snap'),(24,dict(open=.3,brow=(-1.4,.2),mouth='grit',look=(0,0)),'snap'),(28,dict(open=.5,brow=(-1.0,.4),mouth='flat',mw=.7),'io'),(32,dict(open=.55,brow=(-1.0,.5),mouth='grit',mh=.7,mw=.8),'io'),(36,dict(open=.5,brow=(-.9,.5),mouth='flat',mw=.6),'io'),(40,dict(open=.5,brow=(-.9,.5),mouth='flat',mw=.5),'io'),(43,dict(open=1.,wide=1.1,brow=(1.0,1.6),mouth='flat',mw=.45,look=(0,.2),pin=1),'snap')])
def p4(f):
    h=keys(f,[(0,(4,2,4)),(15,(4,-4,6),'io'),(20,(0,10,2),'in'),(24,(4,14,0),'out'),(28,(6,4,3),'io'),(32,(6,8,3),'io'),(36,(6,4,3),'io'),(40,(5,6,2),'io'),(43,(2,-7,0),'snap')]); return P(B4,hea=h,face=face4(f),che=(20,2+(3 if 18<=f<26 else 0),-2))
L4=None
def hold4(f,o):
    """where the stalk is"""
    mo=o['head']+o['Rh']@V(-.4,-11.4,13.2); d=nz(o['Rh']@V(.55,.18,-1)); return mo,d
@shot('s4',56)
def s4(f):
    global L4
    if L4 is None: L4=Loose(p4,58,wind=(-110,15,-90),d=(-1,.0,-.4))
    g=two(f); cam=Cam((-64-4*E_('io',f/56),112,112-6*E_('io',f/56)),(-7,119,8),33,roll=5); im=bgof('s4',Cam((-60,120,300),(60,190,-300),46,roll=5)); im=cv2.GaussianBlur(im,(0,0),5.5); p=L4(p4(g),g)
    _,o=boy(P(p,Lh=(30,90,30))); mo,_=hold4(g,o); L_=16.; bite=0 if g<22 else .5
    tip=keys(g,[(0,mo+V(30,-46,24)),(8,mo+V(3.4,-1.0,6.5),'out'),(12,mo+V(2.6,-1.6,5.6),'io'),(16,mo+V(3.6,-1.2,6.6),'io'),(20,mo+V(-1.2,0,-3.6),'in'),(22,mo+V(-1.2,0,-3.6)),(29,mo+V(14,-22,10),'out'),(60,mo+V(15,-26,10),'io')]); dd=nz(mix(V(-.62,.10,-.74),V(-.55,.72,-.35),E_('io',(g-22)/7))); st=tip-dd*(L_+4.2); Fd=nz(V(-.95,.16,-.28)); Pn=nz(V(-.20,-.12,-1)); w=wrist_for(st+dd*1.4,Fd,Pn,-1); m,o=boy(P(p,Lh=tuple(w),Lf=tuple(Fd),Lp=tuple(Pn),Lk='pinch',Lel=(.9,-.9,.1),Rk='fist',Rh=(-32,72,8),Rel=(-1,-.2,-.6))); pepper3(m,st,dd,(0,1,0),L_,bite)
    im,cel,T=comp(im,m,cam,look((-.55,.68,.5),lw=5.6,rim=((.8,.3,-.45),.66,'#ffa86a',.8),ground=None)); fx=Fx()
    if 8<=g<16:
        q,_,_=cam.pr(st+dd*(8+ (g-8)*1.1)+V(-1,2.2,1)); r=(20,46,30,12)[(g-8)//2]; 
        for a in(0,1): fx.poly([(q[0]-r*(1 if a else .16),q[1]-(r*.16 if a else r)),(q[0]+r*.16,q[1]-r*.16),(q[0]+r*(1 if a else .16),q[1]+(r*.16 if a else r)),(q[0]-r*.16,q[1]+r*.16)],'#fff8e0')
    if 22<=g<34:
        for k in range(9): a=random.Random(k); t=(g-20)/24.; q,_,_=cam.pr(mo+V(a.uniform(-34,14)*t*2,a.uniform(-6,34)*t*2-190*t*t,a.uniform(0,30)*t)); r=a.uniform(4,10); fx.blob([(q[0]+math.cos(i)*r,q[1]+math.sin(i)*r*.7) for i in np.linspace(0,5.2,6)],a.choice(('#d8402c','#f0e2b0','#a02a30')))
    return grade(lay(im,fx),shake(f,22,8,6,2))
# ---------------------------------------------------------------- 5. what a chilli does
def face5(f): return keys(f,[(0,dict(open=1.,wide=1.1,brow=(1.0,1.6),mouth='flat',mw=.45,look=(0,.2),pin=1)),(10,dict(open=1.,wide=1.2,brow=(1.2,1.8),mouth='flat',mw=.4,look=(0,.2),pin=1)),(16,dict(open=.95,wide=.6,brow=(-1.2,1.4),mouth='grit',mw=1.0,mh=1.2,look=(0,.2),pin=1),'snap'),(28,dict(open=1.,wide=1.2,brow=(-1.8,1.6),mouth='grit',mw=1.15,mh=1.6,look=(0,.3),pin=1),'in')])
def p5(f): j=(f//2%2*2-1)*(0 if f<8 else min(1.6,(f-8)*.09)); return dict(root=(0,72,0),pel=(4,0,0),che=(4,2,0),hea=(6+j,keys(f,[(0,2),(12,5,'io'),(16,9,'out'),(28,-9,'io')]),j*1.2),Rh=(-28,86,24),Lh=(28,86,24),Rk='fist',Lk='fist',face=face5(f))
L5=None
@shot('s5a',36)
def s5a(f):
    global L5
    if L5 is None: L5=Loose(p5,38,wind=lambda f:(-60,60+f*9,-60),d=(-1,.1,-.4))
    g=two(f); z=E_('in',f/36.); cam=Cam((-20,122,96-14*z),(0,130,0),25-2*z,roll=-3+3*z); bg=cv2.GaussianBlur(bgof('s4',Cam((-60,120,300),(60,190,-300),46,roll=5)),(0,0),5.5); k=E_('io',(g-8)/16.); im=bg
    if k>0: im=cv2.addWeighted(bg,1-k,hot(g,('#ff9a3c','#c23a2c','#4a1838')),k,0)
    m,o=boy(L5(p5(g),g)); lv=keys(g,[(6,-24.),(12,-9,'out'),(16,-6,'io'),(26,14,'io')]); lk=look((-.55,.62,.6),lw=6.,ground=None,rim=((.75,.2,-.5),.6,'#ffb060',.4+.5*k)); lk.pal=dict(lk.pal); lk.pal[255]=('#ffb03c','#ff7a22',None); lk.pal[CHI]=('#de4630','#8c2038','#ffb070')
    # the ears and the back of the neck go last
    lk.wipe=[(o['head'],o['Rh'][:,1],lv,{SKIN:CHI},1.5)] if g>=6 else None; im,cel,T=comp(im,m,cam,lk); fx=Fx()
    if g>=20:
        for sd in(-1,1):
            q,_,_=cam.pr(o['head']+o['Rh']@V(sd*13.2,-3,0)); L_=(g-18)*26; 
            steam(fx,jet(q[0],q[1],sd,-.28,(g-14)*20,g,seed=sd))
    if 12<=g:                                                # sweat
        for i in range(5): rr=random.Random(i); u=((g*.045+rr.random())%1); q,_,_=cam.pr(o['head']+o['Rh']@V(rr.uniform(-9,9),9-u*24,12.5)); fx.blob(drop(q[0],q[1],0,-24,8,0,0),'#d8f0f4')
    return grade(lay(im,fx),((g//2%2*2-1)*min(7,max(0,g-14)*.5),0))
@shot('s5b',16)
def s5b(f):
    """the fist"""
    g=two(f); gr=E_('back',(g-4)/6.); cam=Cam((-44,20,96),(0,12,4),36,roll=8); m=Mod(); m.cone(V(26,-64,-10),V(4,-6,0),10+8*gr,5+3.6*gr,SKIN if g<4 else CHI,'arm','f',None,0); W_=V(4,-6,0)
    if g<4: hand(m,W_,(-.15,1,.05),(.35,.1,.9),1,'claw' if g<2 else 'fist','hand',sc=1.9); m.cone(V(12,-26,-4),V(5,-10,-1),12.5,11.5,TRIM,'cuff',0,None,0,cap=2,mat2=DARK); m.cone(V(30,-74,-12),V(11,-25,-4),17,15,JACK,'slv',0,None,0)
    else:
        w=nz(V(4,-6,0)-V(26,-64,-10)); hand(m,W_,(-.15,1,.05),(.35,.1,.9),1,'fist','hand',CHI,CHI,1.9+.95*gr); m.cone(W_-w*12,W_-w*1,9.6*gr+3,10.6*gr+3,GREEN,'arm','w',None,0,cap=2)
        for i in range(8): F_=frame(-w,(0,0,1)); an=i/8*6.283; d=F_@V(math.sin(an),0,math.cos(an)); m.cone(W_-w*9+d*8,W_-w*(20+6*gr)+d*(12+9*gr),5*gr+.5,.5,GREEN,'arm',('wl',i),None,0)
    im=hot(g,('#ffe27a','#f58a2e','#b02a34'),spin=2.2); im,cel,T=comp(im,m,cam,look((-.55,.68,.5),lw=6.5,ground=None,pal={**DUSK,CHI:('#de4630','#8c2038','#ffb070')},rim=((.7,.1,-.4),.55,'#ffd070',.8))); fx=Fx()
    if g>=4:
        q,_,_=cam.pr(V(2,14,0)); src=[(q[0]+(i-2.5)*150,q[1]+250-abs(i-2.5)*20,130-abs(i-2.5)*12) for i in range(6)]; fb=Fx(); flames(fb,src,g,(0,-1),1.3,seed=4); im=lay(hot(g,('#ffe27a','#f58a2e','#b02a34'),spin=2.2),fb,.4); im=over(im,cel); rays(fx,q[0],q[1],g,30,620,1500,'#fff6d8',(6,22),a=220)
    return grade(lay(im,fx),shake(f,4,14,12))
CROUCH=dict(root=(0,44,0),pel=(-10,24,0),che=(-14,44,0),hea=(-10,34,0),Rh=(-16,64,34),Lh=(16,62,36),Rel=(-1,-.4,.2),Lel=(1,-.4,.2),Rf=(.8,.2,-.4),Rp=(0,0,-1),Lf=(-.8,.2,-.4),Lp=(0,0,-1),Rk='fist',Lk='fist',Ra=(-16,9,10),La=(16,9,-8),Rkn=(-.5,0,1),Lkn=(.5,0,1),Rft=(-24,0,0),Lft=(24,0,0),face=dict(open=0,mouth='grit'))
HX=dict(root=(0,112,0),pel=(0,-10,0),che=(0,-22,0),hea=(0,-24,0),Rh=(-74,170,-10),Lh=(74,170,-10),Rel=(-.6,-.6,-.6),Lel=(.6,-.6,-.6),Rf=(-.5,.8,.2),Rp=(0,0,1),Lf=(.5,.8,.2),Lp=(0,0,1),Rk='open',Lk='open',Ra=(-34,22,-6),La=(34,22,-6),Rft=(-20,40,0),Lft=(20,40,0),face=dict(mouth='yell',brow=(-1,0)))
HP=dict(root=(0,84,0),pel=(-20,6,0),che=(-30,12,6),hea=(-14,4,-3),Rh=(-56,98,34),Rel=(-1,-.5,-.4),Rf=(.45,.6,.6),Rp=(.9,0,-.4),Lh=(58,130,26),Lel=(1,-.6,-.4),Lf=(.05,1,.2),Lp=(-1,.1,.1),Ra=(-40,8,14),La=(42,8,-18),Rft=(-34,0,0),Lft=(26,0,0),face=dict(mouth='grin',brow=(-1,0),open=1.,look=(-.6,0)))
def p5c(f): return keys(f,[(12,HX),(15,P(HX,root=(0,120,0))),(20,P(HP,root=(0,72,0),che=(-30,22,6),hea=(-14,16,-3)),'in'),(25,P(HP,root=(0,88,0)),'out'),(30,HP,'io'),(46,P(HP,che=(-30,9,6),Lh=(59,133,26)),'io')])
L5c=None
@shot('s5c',50)
def s5c(f):
    global L5c
    if L5c is None: L5c=Loose(p5c,52,True,wind=(150,60,-120),d=(1,.4,-.4))
    g=two(f); cam=Cam((-40,36,236),(2,104,0),48,roll=-7)
    if g<12:                                                  # white-hot, changing shape
        im=hot(g,('#fff6c8','#ffb03c','#d8481e'),spin=3.); m=boy(dict(CROUCH))[0] if g<8 else chilli(P(HX,root=(0,60 if g<10 else 96,0),Rh=(-40,120,10) if g<10 else HX['Rh'],Lh=(40,120,10) if g<10 else HX['Lh'],Ra=(-24,9,0) if g<10 else HX['Ra'],La=(24,9,0) if g<10 else HX['La'],che=(0,30,0) if g<10 else HX['che'],hea=(0,20,0) if g<10 else HX['hea']))[0]; cel,T,O=draw(m,cam,look(ground=None),lines=False); fx=Fx(); q,_,_=cam.pr(V(0,60,0)); flames(fx,[(q[0]+(i-3)*(80+g*10),q[1]+230,100+g*5) for i in range(7)],g,(0,-1),1.2+g*.05,seed=9); im=lay(im,fx,.3); im=over(im,sil(cel,'#fffdf0',('#ff8a2a',5))); return grade(im,((g//2%2*2-1)*7,(g//4%2*2-1)*5))
    bg=bgof('s5c',cam); m,o=chilli(L5c(p5c(g),g)); lk=look((-.5,.72,.55),rim=((.55,-.1,-.55),.56,'#ffc060',.9)); 
    im=bg; q=lambda P_:cam.pr(V(P_))[0]
    fb=Fx(); c=q(V(0,0,-30)); k=1 if g<30 else max(.55,1-(g-30)/40.); flames(fb,[(c[0]+(i-4)*112,c[1]+30-abs(i-4)*9,86*k*(1.2-abs(i-4)*.13)) for i in range(9)],g,(0,-1),1.25*k,seed=21,wind=(.25,0)); im=glow(im,c[0],c[1]-120,760,'#ff8a3a',.55*k); im=lay(im,fb,.45); im,cel,T=comp(im,m,cam,lk); fx=Fx()
    # fists and stem burn
    for S_ in('R','L'): a=q(o['arm'][S_][2]+V(0,10,0)); flames(fx,[(a[0]-26,a[1]-4,30),(a[0]+22,a[1]-8,30)],g,(.10,-1),1.0,seed=31 if S_=='R' else 47,n=2) if g>=20 else None
    if 20<=g<30: 
        for i in range(2): pass
    for a in PUF5: a.draw(fx,cam,g)
    for i in range(16):                                      # embers
        r=random.Random(i); u=((g/24.*.8+r.random())%1); x=c[0]+r.uniform(-620,620)+math.sin(g*.2+i)*18; y=c[1]+60-u*820; s_=r.uniform(3,8)*(1-u*.6); fx.blob([(x-s_,y),(x,y-s_*1.5),(x+s_,y),(x,y+s_)],'#ffd070')
    fin=lay(im,fx,.35)
    if g==12: w=np.full_like(fin,255); w[:]=col3('#fff3cf'); fin=cv2.addWeighted(fin,.25,w,.75,0)
    return grade(fin,shake(f,20,20,14,4))
PUF5=[Puff(sd*46,3,0,7,24,170,.3,16,seed=40+sd,born=20,dirs=(-60,60) if sd>0 else (120,240)) for sd in(-1,1)]
# ---------------------------------------------------------------- 6. it takes a good look, then it charges
S6A=P(S1L,root=(0,150,-420),rot=(0,4,0),Rh=(-160,60,-300),Lh=(160,60,-300),Ra=(-60,14,-430),La=(60,14,-430),Rf=(0,-1,.3),Lf=(0,-1,.3),lid=8,claw=dict(R=44,L=44),frown=4)
S6T=[(0,S6A),(6,P(S6A,rot=(4,2,17),root=(0,146,-420),lid=20,frown=-14),'io'),(18,P(S6A,rot=(5,2,19),root=(0,146,-420),lid=22,frown=-14)),(23,P(S6A,rot=(0,22,0),root=(0,118,-440),lid=2,frown=34),'io'),(26,P(S6A,rot=(0,24,0),root=(0,112,-446),lid=0,frown=36)),
 (32,P(S6A,rot=(4,-10,4),root=(0,230,-330),lid=50,frown=36,Rh=(-150,240,-170),Lh=(170,260,-190),Ra=(-50,90,-400),La=(60,84,-400),Rf=(-.2,-.4,1),Lf=(.2,-.4,1)),'out'),(37,P(S6A,rot=(4,16,4),root=(0,136,-190),lid=30,frown=36,Rh=(-130,34,-90),Lh=(140,34,-90),Ra=(-60,60,-290),La=(60,60,-290)),'in'),(40,P(S6A,rot=(-4,20,-4),root=(0,140,-110),lid=26,frown=36,Rh=(-130,34,-60),Lh=(140,34,-60),Ra=(-56,16,-120),La=(56,16,-120)),'lin'),
 (46,P(S6A,rot=(-4,-14,-4),root=(0,210,60),lid=60,frown=36,Rh=(-170,250,190),Lh=(180,250,190),Ra=(-50,90,0),La=(60,90,0),Rf=(-.1,-.1,1),Lf=(.1,-.1,1),claw=dict(R=62,L=62)),'out'),(50,P(S6A,rot=(-4,-4,-4),root=(0,185,170),lid=66,frown=36,Rh=(-190,220,300),Lh=(200,220,300),Ra=(-50,80,60),La=(60,80,60),Rf=(-.1,-.1,1),Lf=(.1,-.1,1),claw=dict(R=62,L=62)),'lin')]
PUF6=[Puff(0,4,-60,10,40,320,.3,18,seed=60,born=37),Puff(0,4,-430,8,34,240,.3,14,seed=61,born=28)]; BIT6=[Bits(0,6,-60,14,340,8,seed=62,born=37,up=1.2)]
@shot('s6',50)
def s6(f):
    cam=Cam((60,46,420),(-4,150,-200),52,roll=-5); im=bgof('s6',cam); g=two(f); p=keys(g,S6T); m,o=skip(p); im,cel,T=comp(im,m,cam,look(g0=9,lw=4.2 if g<40 else 5.6,rim=((.2,.5,-.8),.72,'#ffa86a',.7))); fx=Fx()
    for a in PUF6: a.draw(fx,cam,g)
    for b in BIT6: b.draw(fx,cam,g)
    if g>=42: q,_,_=cam.pr(o['mouth']); rays(fx,q[0],q[1],g,40,560,1600,'#ffe9cf',(3,14),a=190)
    return grade(lay(im,fx),shake(f,37,20,13,6) if f<44 else ((f%4-1.5)*5,((f//2)%2*2-1)*6))
# ---------------------------------------------------------------- 7. so does he
def big(p,k=1.33,**kw):
    o=dict(HD)
    for a,b in p.items():
        o[a]=tuple(np.array(b)*k) if a in('root','Rh','Lh','Ra','La') else b
    o.update(kw); return o
def p7(f): q=runc(f,12); h=big(q,1.32,face=dict(mouth='yell',brow=(-1,0),look=(0,0)),hea=(0,4,0)); h['pel']=(0,24,0); h['che']=(h['che'][0],40,0); return place(h,0,-34*f,180) if 0 else place(h,0,300-30*f,180)
def hplace(p,x=0,z=0,yaw=0,dy=0): r=place(p,x,z,yaw,dy); return r
L7=None
@shot('s7',36)
def s7(f):
    global L7
    if L7 is None: L7=Loose(p7,38,True,wind=(0,40,420),d=(0,.1,1))
    g=two(f); zc=300-30*f; cam=Cam((235-30*E_('io',f/36.),52,zc-70+46*math.sin(f*.12)),(0,96,zc-26),50,roll=6+1.2*math.sin(f*1.3)); im=lines(street(cam),math.radians(-6),46); p=L7(p7(g),g); m,o=chilli(p); im,cel,T=comp(im,m,cam,look((.55,.72,.35),lw=5.,rim=((-.5,.25,.8),.62,'#ffb060',.9))); fx=Fx()
    fb=Fx(); 
    for S_ in('Ra','La'):
        a=V(p[S_]); 
        for i in range(4): q,_,_=cam.pr(a+V(0,2+i*4,14+i*24)); flames(fb,[(q[0],q[1],46-8*i)],g,(-.93,-.36),1.15,seed=70+i+(9 if S_=='Ra' else 0),n=2)
    for i in range(7): q,_,_=cam.pr(V(0,3,zc+60+i*44)); flames(fb,[(q[0],q[1]+8,40-i*2)],f,(-.5,-.86),1.1,seed=90+i+int(zc//44),n=2)
    im=lay(im,fb,.4); im=over(im,cel); q,_,_=cam.pr(o['stem']); flames(fx,[(q[0]-6,q[1]+4,26)],g,(-.95,-.3),1.5,seed=77,n=2); rr=random.Random(f*7)
    for i in range(15): y=rr.uniform(0,H); x=rr.uniform(-200,W); l=rr.uniform(300,1100); t=rr.uniform(1.5,5); fx.poly([(x,y),(x+l,y-t-l*.1),(x+l*1.15,y-l*.115),(x+l,y+t-l*.1)],'#ffe9cf',150)
    return grade(lay(im,fx,.3))
# ---------------------------------------------------------------- 8. over the arm
S8B=P(S1L,root=(0,150,-200),rot=(0,2,0),Rh=(-150,60,-90),Lh=(120,60,-60),Ra=(-60,14,-215),La=(60,14,-190),Rf=(0,-1,.3),Lf=(0,-1,.3),lid=16,frown=34)
S8T=[(0,P(S8B,Lh=(130,390,-90),Lf=(0,.5,.8),rot=(6,-14,-6),lid=40,claw=dict(R=44,L=66))),(3,P(S8B,Lh=(130,400,-100),Lf=(0,.6,.8),rot=(6,-16,-6),lid=44,claw=dict(R=44,L=66)),'io'),(8,P(S8B,Lh=(60,26,60),Lf=(-.1,-.7,.8),rot=(-6,20,6),lid=10,claw=dict(R=44,L=40),root=(0,134,-190)),'in'),(12,P(S8B,Lh=(60,24,60),Lf=(-.1,-.7,.8),rot=(-6,18,6),lid=12,claw=dict(R=44,L=40),root=(0,136,-190)),'out'),(20,P(S8B,Lh=(66,24,54),Lf=(-.1,-.7,.8),rot=(-4,-16,4),lid=34,frown=-16,claw=dict(R=44,L=40),root=(0,150,-200)),'io'),(34,P(S8B,Lh=(66,24,54),Lf=(-.1,-.7,.8),rot=(-4,-20,4),lid=46,frown=-20,claw=dict(R=44,L=40),root=(0,150,-206)),'io')]
TK=dict(HD,root=(0,70,0),pel=(0,34,0),che=(6,62,0),hea=(0,30,0),Rh=(-34,92,36),Lh=(34,92,36),Rel=(-1,-.4,-.4),Lel=(1,-.4,-.4),Rf=(.2,-.6,.7),Lf=(-.2,-.6,.7),Ra=(-14,34,14),La=(14,38,6),Rft=(0,40,0),Lft=(0,40,0),face=dict(mouth='yell',brow=(-1,0)))
SQ=dict(HD,root=(0,52,0),pel=(0,30,0),che=(0,54,0),hea=(0,10,0),Rh=(-46,80,-56),Lh=(46,80,-56),Rel=(-.6,.4,-1),Lel=(.6,.4,-1),Rf=(0,-.2,-1),Lf=(0,-.2,-1),Ra=(-14,8,-16),La=(14,8,14),face=dict(mouth='grin',brow=(-1,0)))
HANG=dict(HD,root=(0,90,0),pel=(24,-8,0),che=(52,-10,-6),hea=(4,16,0),Rh=(-54,166,-52),Rel=(-1,.3,-.6),Rf=(.1,.8,.3),Rp=(.5,-.2,.8),Lh=(46,130,66),Lel=(1,-.2,-.2),Lf=(-.1,.2,1),Lp=(0,-1,0),Lk='open',Rk='fist',Ra=(-18,22,-40),La=(20,40,22),Rft=(-10,60,0),Lft=(10,30,0),face=dict(mouth='yell',brow=(-1,0)))
DIVE=P(HANG,che=(-20,40,0),hea=(0,-10,0),Rh=(-20,150,96),Rf=(.1,-.1,1),Rp=(0,-1,0),Lh=(50,120,-40),Lk='fist',Lf=(0,-.2,-1),Ra=(-14,46,-60),La=(18,44,-40),pel=(0,44,0))
def p8(f): return keys(f,[(0,hplace(big(RUN,1.32,face=dict(mouth='yell',brow=(-1,0))),0,250,180)),(4,hplace(SQ,0,150,180),'out'),(6,hplace(SQ,0,146,180)),(9,hplace(P(TK,root=(0,84,0)),-10,110,180,70),'out'),(13,hplace(P(TK,che=(6,80,0),pel=(0,70,0)),-10,86,180,190),'lin'),(18,hplace(HANG,-6,62,180,232),'out'),(28,hplace(P(HANG,Rh=(-58,164,-58)),-6,46,180,236),'io'),(32,hplace(DIVE,-4,-40,180,170),'in')])
L8=None
PUF8=[Puff(60,3,70,10,34,300,.4,18,seed=80,born=8),Puff(0,3,150,6,20,170,.4,14,seed=81,born=6)]; BIT8=[Bits(20,4,70,22,380,7,seed=82,born=8,up=1.5,life=40,dirs=(90,270))]
@shot('s8',32)
def s8(f):
    global L8
    if L8 is None: L8=Loose(p8,34,True,wind=(0,30,160),d=(0,.2,1))
    g=two(f); z=E_('io',(f-8)/16.); cam=Cam((430-30*z,46-10*z,-20),(0,138+74*z,-34),58+2*z,roll=-6+4*z); im=street(cam); m,o=skip(keys(g,S8T)); chilli(L8(p8(g),g),m); im,cel,T=comp(im,m,cam,look((.5,.75,.3),g0=8,lw=4.2,rim=((-.6,.35,.5),.66,'#ffa86a',.7))); fx=Fx()
    for a in PUF8: a.draw(fx,cam,g)
    for b in BIT8: b.draw(fx,cam,g)
    if g in(8,10): q,_,_=cam.pr(V(70,14,80)); star(fx,q[0],q[1],210 if g==8 else 130,seed=3,cols=(('#ffd9a0',1.),('#fff6de',.6)))
    p=p8(g); w,_,_=cam.pr(V(p['Rh'])+V(0,8,0)); 
    if g>=16: flames(fx,[(w[0]-18,w[1]+16,34),(w[0]+20,w[1]+14,34)],g,(0,-1),1.2,seed=85)
    return grade(lay(im,fx,.25),shake(f,8,24,14,8))
# ---------------------------------------------------------------- 9. the fist
PNA=dict(HD,root=(8,78,0),pel=(20,8,0),che=(-34,4,-6),hea=(-4,4,4),Rh=(-62,134,-44),Rel=(-1,0,-.6),Rf=(.1,.5,.8),Rp=(.3,-1,0),Lh=(30,128,66),Lel=(1,-.4,-.2),Lf=(-.2,.3,1),Lp=(0,-1,0),Lk='open',Ra=(-40,12,-44),La=(32,12,26),face=dict(mouth='yell',brow=(-1,0)))
PNB=P(PNA,che=(56,16,-12),hea=(-8,4,8),Rh=(-20,126,98),Rel=(-1,-.3,-.2),Rf=(-.08,.03,1),Rp=(.15,-1,0),Lh=(52,112,-26),Lk='fist',Lf=(-.4,.4,-.7))
def p9(f): return keys(f,[(0,PNA),(3,PNA),(6,PNB,'in'),(14,P(PNB,Rh=(-19,126,107)),'out')])
L9=None
@shot('s9',14)
def s9(f):
    global L9
    if L9 is None: L9=Loose(p9,16,True,wind=(40,60,-330),d=(.2,.2,-1))
    g=two(f); cam=Cam((-20,106,150),(4,128,0),68,roll=-12+3*(g>=6)); im=hot(g*2,('#ffd766','#e8602c','#6a1836'),n=21,cx=850,cy=430,spin=1.5); m,o=chilli(L9(p9(g),g)); w,_,_=cam.pr(o['arm']['R'][2]+V(0,6,14)); fb=Fx(); 
    if g>=6: flames(fb,[(w[0]+math.cos(a)*230,w[1]+math.sin(a)*190,96) for a in np.linspace(0,6.283,9)[:-1]],g,(.55,-.83),1.5,seed=95)
    im=lay(im,fb,.35); rf=Fx(); rays(rf,w[0],w[1],g,44,420,1700,'#fff0c8',(6,26),a=210); im=lay(im,rf); im,cel,T=comp(im,m,cam,look((-.4,.7,.6),lw=6.,ground=None,rim=((.6,-.2,-.35),.5,'#ffc060',.95),pal={**DUSK,CHI:('#e04a32','#8a2038','#ffb070')})); fx=Fx()
    if g>=6: flames(fx,[(w[0]-130,w[1]+90,50),(w[0]+150,w[1]+60,54),(w[0]+10,w[1]-190,44)],g,(.5,-.86),1.2,seed=97)
    return grade(lay(im,fx,.2),shake(f,6,16,8,9))
# ---------------------------------------------------------------- 10. it lands
@shot('s10',16)
def s10(f):
    g=two(f); cam=Cam((-215,120,300),(-6,186,-30),54,roll=9); q=P(S8B,root=(0,150,-60),rot=(10+g*.5,-12,16),lid=24+g,jaw=0,frown=-26,Rh=(-190,270,-60),Lh=(210,250,-70),Rf=(-.4,.6,.5),Lf=(.4,.6,.5),claw=66,Ra=(-60,60,-20),La=(60,50,-20)); m,o=skip(q); w,_,_=cam.pr(V(6,168,20))
    if g<4:                                                   # two graphic drawings, nothing else
        a,b=(('#fff2c4','#2a1026') if g<2 else ('#2a1026','#ffb347')); im=np.zeros((H,W,3),np.uint8); im[:]=col3(a); fx=Fx(); rays(fx,w[0],w[1],g,34,300,1800,b,(10,46)); im=lay(im,fx); cel,T,O=draw(m,cam,look(ground=None),lines=False); im=over(im,sil(cel,b)); fx=Fx(); star(fx,w[0],w[1],520 if g<2 else 640,seed=5,n=13,cols=(('#ff7a22' if g<2 else '#fff2c4',1.),('#fffdf0' if g<2 else '#e8502a',.62))); return lay(im,fx)
    im=hot(g*2,('#ffd766','#e8602c','#6a1836'),n=19,cx=w[0],cy=w[1],spin=2.); 
    # his arm, right through the front of it
    a=V(130,96,250); b=V(20,164,52); m.cone(a,b,17,11,CHI,'pa','f',(gg:=m.grp()),0); m.ell(a+(b-a)*.35,frame(b-a,(0,0,1)),(17,40,15),CHI,'pa','f',gg,4); u=nz(b-a); m.cone(b-u*16,b-u*4,13,14,GREEN,'pa','w',None,0,cap=2); hand(m,b,u,(.2,-1,.1),1,'fist','ph',CHI,CHI,2.6); im,cel,T=comp(im,m,cam,look((-.5,.7,.5),g0=9,lw=5.4,ground=None,rim=((.6,.2,-.4),.6,'#ffc060',.8))); fx=Fx(); R_=(0,0,620,560,470,390,320,260)[g//2]; star(fx,w[0]-30,w[1]-6,R_*.6,seed=5+g,n=13); rays(fx,w[0],w[1],g,30,480,1800,'#fff0c8',(5,24)); BIT10.draw(fx,cam,g)
    return grade(lay(im,fx,.2),((g//2%2*2-1)*14,(g//4%2*2-1)*12))
BIT10=Bits(10,170,40,30,520,11,seed=101,born=2,up=.9,cols=('#d8a13a','#8f93a8','#a8662f'),g=300,life=40)
# ---------------------------------------------------------------- 11. goodbye
def k11(g):
    u=g/34.; z=keys(g,[(0,-60),(16,-1300,'lin'),(26,-1900,'lin'),(34,-2200,'out')]); y=keys(g,[(0,200),(7,330,'out'),(16,120,'in'),(21,240,'out'),(26,110,'in'),(30,140,'out'),(34,74,'in')]); sp=keys(g,[(0,-20),(16,-330,'lin'),(26,-500,'lin'),(34,-548,'out')]); fl=max(0,1-g/40.); R=rot(8,sp,10*fl); f=lambda a,b,c:tuple(V(20,y,z)+R@V(a,b,c)); w=math.sin(g*.9)*40*fl
    return P(S8B,root=(20,y,z),rot=(8,sp,10*fl),lid=30+20*math.sin(g*.7)*fl,Rh=f(-210,90+w,60),Lh=f(210,80-w,70),Rf=tuple(R@V(-.4,.4,.8)),Lf=tuple(R@V(.4,.4,.8)),Ra=f(-70,-140,40+w),La=f(70,-140,40-w),claw=60,frown=-24)
LAND=dict(HD,root=(0,40,0),pel=(16,24,0),che=(24,56,8),hea=(6,8,0),Rh=(-34,8,40),Rel=(-1,.3,-.2),Rf=(0,-.3,1),Rp=(0,-1,0),Rk='fist',Lh=(58,96,-40),Lel=(.8,.4,-.6),Lf=(.5,.6,-.4),Lp=(0,0,1),Lk='open',Ra=(-26,8,-36),La=(30,8,26),Rkn=(-.7,-.2,1),Lkn=(.7,.2,1),Rft=(-20,30,0),Lft=(24,0,0),face=dict(mouth='flat',brow=(-1,0)))
UP=dict(HD,root=(0,94,0),pel=(8,2,0),che=(14,2,-2),hea=(10,0,0),Rh=(-46,88,4),Lh=(46,88,2),Rf=(0,-1,.2),Lf=(0,-1,.2),Ra=(-24,8,2),La=(24,8,-4))
def p11(f): return keys(f,[(12,hplace(P(LAND,root=(0,70,0),Ra=(-20,30,-20),La=(24,36,14),Rh=(-50,120,0)),-90,150,176,330)),(20,hplace(LAND,-90,150,176),'in'),(22,hplace(P(LAND,root=(0,34,0)),-90,150,176)),(28,hplace(LAND,-90,150,176),'io'),(34,hplace(LAND,-90,150,176)),(44,hplace(UP,-90,150,180),'io')])
L11=None
PUF11=[Puff(-90,3,150,9,24,220,.3,17,seed=110,born=20)]+[Puff(20,4,z,8,44,300,.5,20,seed=111+i,born=b) for i,(z,b) in enumerate(((-1300,16),(-1900,26),(-2200,34)))]; BIT11=[Bits(0,240,-160,18,340,12,seed=115,born=0,up=1.0,dirs=(200,340),cols=('#8f93a8','#a8662f','#39364a'),life=50),Bits(20,8,-1300,14,420,16,seed=116,born=16,up=1.4,life=40)]
@shot('s11',54)
def s11(f):
    global L11
    if L11 is None: L11=Loose(p11,56,True,wind=lambda f:(-40,60,60) if f<20 else (-120,30,40),d=(-.4,.6,.4))
    cam=Cam((60,62,430),(-6,120,-300),50,roll=4); im=bgof('s11',cam); g=two(f); m,_=skip(k11(g)); 
    if g>=12: chilli(L11(p11(g),g),m)
    im,cel,T=comp(im,m,cam,look(g0=9,lw=4.4,rim=((-.2,.45,-.85),.6,'#ffa86a',.85))); fx=Fx()
    for a in PUF11: a.draw(fx,cam,g)
    for b in BIT11: b.draw(fx,cam,g)
    if g<8: q,_,_=cam.pr(V(k11(g)['root'])); rays(fx,q[0],q[1],g,26,300,1500,'#ffe9cf',(3,12),a=190)
    if g>=20: 
        a=V(p11(g)['Rh']); w,_,_=cam.pr(a); k=max(0,1-(g-20)/22.)
        if k>.1: flames(fx,[(w[0]-16,w[1]+10,30*k),(w[0]+18,w[1]+10,30*k)],g,(0,-1),1.1,seed=118)
    return grade(lay(im,fx,.2),shake(f,16,8,8,11) if f<20 else shake(f,20,18,12,12) if f<34 else shake(f,34,6,8,13))
# ---------------------------------------------------------------- 12. cool as anything
BLOWH=dict(HD,root=(0,92,0),pel=(-14,2,-4),che=(-18,4,4),hea=(-26,2,6),Rh=(-30,128,38),Rel=(-1,-.7,.1),Rf=(.1,1,.1),Rp=(.6,0,-.8),Lh=(40,92,14),Lel=(1,-.2,-.7),Lf=(-.6,-.5,.5),Lp=(-.6,0,-.7),Ra=(-24,8,6),La=(26,8,-6),Rft=(-34,0,0),Lft=(18,0,0),face=dict(mouth='flat',open=.55,brow=(-.6,0),look=(-.6,-.4)))
BLOWB=dict(D,root=(0,70,0),pel=(-14,2,-4),che=(-18,2,4),hea=(-22,-4,8),Rh=(-22,98,30),Rel=(-1,-.7,.1),Rf=(.1,1,.1),Rp=(.6,0,-.8),Rk='fist',Lk='fist',Lh=(24,76,14),Lel=(1,-.2,-.7),Lf=(-.6,-.5,.5),Lp=(-.6,0,-.7),Ra=(-17,9,6),La=(18,9,-6),Rft=(-34,0,0),Lft=(18,0,0),face=dict(mouth='smirk',open=.42,brow=(-.4,1.0),look=(-.5,-.2)))
def p12(f): b=math.sin(f/24.*3)*1.2; return P(BLOWH,hea=(-26,2+(-7 if f<8 else 0)+b,6),face=dict(BLOWH['face'],mouth='flat' if f>=8 else 'grin')) if f<24 else P(BLOWB,root=(0,keys(f,[(24,64),(28,72,'out'),(32,70,'io')]),0),hea=(-22,-4+b,8))
L12={}
PUF12=[Puff(0,60,20,12,40,240,.7,17,seed=120,born=22,c=('#ffe3cf','#c98c9a')),Puff(0,120,20,9,34,190,.7,16,seed=121,born=22,c=('#ffe3cf','#c98c9a'))]
@shot('s12',50)
def s12(f):
    g=two(f); h=g<24
    if h not in L12: L12[h]=Loose(p12,52,h,wind=(110,20,-60),d=(1,-.2,-.5))
    cam=Cam((-50,86,270),(2,98,0),40,roll=-3); im=bgof('s12',cam); p=L12[h](p12(g),g); m,o=(chilli if h else boy)(p); im,cel,T=comp(im,m,cam,look(lw=4.8,rim=((.5,.3,-.8),.62,'#ffa86a',.8))); fx=Fx(); w,_,_=cam.pr(V(p['Rh'])+V(2,22 if h else 14,0))
    if g<22:                                                  # a thread of smoke, blown sideways
        pts=[]; bl=E_('io',(g-8)/5.)
        for i in range(16): u=i/15.; pts.append((w[0]+math.sin(u*7-g*.5)*16*u-bl*u*210,w[1]-u*150*(1-.45*bl)))
        q=g1(np.array(pts),1.,False); fx.ink(q,np.linspace(8,1.5,16)*(1.2-.4*bl),'#f0e2da',200)
    for a in PUF12: a.draw(fx,cam,g)
    return grade(lay(im,fx))
# ---------------------------------------------------------------- 13. it was still a chilli
def face13(f): return keys(f,[(0,dict(open=.42,brow=(-.4,1.0),mouth='smirk',look=(-.5,-.2))),(12,dict(open=.42,brow=(-.4,1.0),mouth='smirk',look=(-.5,-.2))),(14,dict(open=.12,brow=(.4,.6),mouth='flat',mw=.5,look=(0,0)),'snap'),(17,dict(open=1.,wide=.9,brow=(1.0,1.6),mouth='flat',mw=.5,look=(0,.2),pin=1),'snap'),(26,dict(open=1.,wide=1.1,brow=(1.1,1.7),mouth='flat',mw=.4,look=(0,-.6),pin=1)),(32,dict(open=1.,wide=1.2,brow=(1.6,.4),mouth='grit',mw=1.15,mh=1.5,look=(0,.2),pin=1),'snap'),(40,dict(open=1.,wide=1.3,brow=(1.7,.3),mouth='grit',mw=1.2,mh=1.6,look=(0,.2),pin=1)),(42,dict(open=0.,wide=0,brow=(1.2,-.6),mouth='yell',mw=1.25,mh=1.5,look=(0,.2),pin=1),'snap')])
def p13(f):
    x=0 if f<56 else -(f-56)**1.7*3.2; j=(f//2%2*2-1)*(1.4 if 28<=f<42 else 2.2 if f>=42 else 0); return dict(root=(x,72+(3 if 14<=f<16 else 0),0),pel=(4,0,0),che=(4-(40 if f>=56 else 0),-4 if f>=42 and f<56 else 2,0),hea=(8+j-(50 if f>=56 else 0),keys(f,[(0,-4),(12,-4),(14,8,'snap'),(17,-2,'snap'),(38,4,'io'),(41,14,'io'),(43,-34,'snap')]),4+j),Rh=(x-30,76,14) if f<30 else (x-20,106,24),Lh=(x+30,76,14) if f<30 else (x+20,106,24),Rf=(.1,-1,.3) if f<30 else (.3,1,-.2),Lf=(-.1,-1,.3) if f<30 else (-.3,1,-.2),Rk='fist' if f<30 else 'claw',Lk='fist' if f<30 else 'claw',Rel=(-1,-.5,-.4),Lel=(1,-.5,-.4),face=face13(f))
L13=None
@shot('s13',64)
def s13(f):
    global L13
    if L13 is None: L13=Loose(p13,66,wind=lambda f:(-60,10,-60) if f<40 else (-40,200,-60),d=(-1,-.2,-.4))
    g=two(f); cam=Cam((-20,118,146),(0,126,0),32,roll=0); im=cv2.GaussianBlur(bgof('s13',Cam((60,120,300),(-60,200,-300),46,roll=-2)),(0,0),4.5); m,o=boy(L13(p13(g),g)); lk=look((-.55,.62,.6),lw=5.4,ground=None,rim=((.75,.2,-.5),.62,'#ffa86a',.7)); lk.pal=dict(lk.pal); lk.pal[255]=('#ffb03c','#ff7a22',None); lk.pal[37]=('#de4630','#8c2038','#ffb070')
    if g>=20: lk.wipe=[(o['head'],o['Rh'][:,1],keys(g,[(20,-22),(38,15,'io')]),{SKIN:CHI},1.4 if g<38 else 0)]
    if g>=42: k=min(1,(g-40)/4.); im=cv2.addWeighted(im,1-.55*k,np.clip(im.astype(np.float32)*[1.3,.85,.6]+[60,20,0],0,255).astype(np.uint8),.55*k,0)
    im,cel,T=comp(im,m,cam,lk); fx=Fx(); mo=o['head']+o['Rh']@V(0,-11.8,13.5); q,_,_=cam.pr(mo)
    if g==14 or g==16: fx.blob(drop(q[0]+6,q[1]-4,40,-46,20 if g==14 else 12,6,1),'#ff7a22'); fx.blob(drop(q[0]+6,q[1]-4,24,-28,11 if g==14 else 6,4,1),'#ffe07a')
    if 30<=g<42:
        for sd in(-1,1):
            e,_,_=cam.pr(o['head']+o['Rh']@V(sd*13.2,-3,0))
            steam(fx,jet(e[0],e[1],sd,-.24,300,g,r1=62,seed=sd))
    if 42<=g<56:                                              # straight up
        d=nz(o['Rh']@V(0,0,1)); e2,_,_=cam.pr(mo+d*30+V(0,20,0)); ux,uy=nz(np.r_[e2-q,0])[:2]; src=[]
        for i in range(11): u=i/10.; src.append((q[0]+ux*u*760,q[1]+uy*u*760,34+u*150)); 
        for c,k in FIRE:
            ed=[]; n=22
            for sd in(1,-1):
                rng=range(n+1) if sd>0 else range(n,-1,-1)
                for i in rng: u=i/float(n); w_=(24+u*250+math.sin(u*16-g*1.7+sd)*30*u)*k; ed.append((q[0]+ux*u*1000*1.0-uy*sd*w_,q[1]+uy*u*1000+ux*sd*w_))
            fx.blob(ed,c)
        flames(fx,[(q[0]+ux*u*640-uy*sd*(30+u*180),q[1]+uy*u*640+ux*sd*(30+u*180),30+50*u) for u in(.15,.35,.55,.8) for sd in(-1,1)],g,(ux,uy),1.4,seed=130,cols=FIRE[:2])
    if g>=56:
        for i in range(5): u=i/4.; y=300+i*150; fx.poly([(0,y),(W,y-6),(W,y+6)],'#fff0dc',120)
    return grade(lay(im,fx,.35),((g//2%2*2-1)*8,(g//4%2*2-1)*8) if 42<=g<56 else (0,0))
# ---------------------------------------------------------------- 14. water
KN=dict(D,root=(0,36,0),pel=(0,40,0),che=(0,62,0),hea=(0,30,0),Rkn=(-.4,-.2,1),Lkn=(.4,-.2,1),Ra=(-14,6,-34),La=(14,6,-34),Rft=(-6,50,0),Lft=(6,50,0),Rh=(-15,40,44),Lh=(15,40,44),Rel=(-1,.2,-.3),Lel=(1,.2,-.3),Rf=(.5,0,.8),Rp=(.8,0,-.4),Lf=(-.5,0,.8),Lp=(-.8,0,-.4),Rk='claw',Lk='claw',face=dict(open=0,mouth='yell',mw=.9,brow=(.8,-.4)))
def p14(f): b=(f//4%2); q=P(KN,root=(0,36+b*1.6,0),hea=(0,30-b*3,0)); r=place(q,-128,60,116); 
def p14(f):
    b=(f//4%2) if f<46 else 0; t=E_('snap',(f-50)/5.); q=P(KN,root=(0,36+b*1.6,0),hea=(0,28-b*3,0),face=KN['face'] if f<48 else dict(open=1.,wide=1.0,brow=(1.0,1.6),mouth='flat',mw=.5,pin=1,look=(-.7,.2))); r=place(q,-92,150,76); h=r['hea']; r['hea']=(h[0]+t*70,h[1]*(1-t)-6*t,0); return r
SKR=dict(SKD,bare=1,root=(170,70,-330),rot=(-24,0,3),lid=0,frown=10)
L14=None
@shot('s14',88)
def s14(f):
    global L14
    if L14 is None: L14=Loose(p14,90,wind=(-30,10,20),d=(-.6,-.6,.2))
    cam=Cam((-30,72,480),(50,84,-60),42,roll=2); im=bgof('s14',cam); g=two(f); lid=keys(g,[(56,0),(62,7,'io'),(74,7),(77,0,'in')]); m,_=skip(P(SKR,lid=lid,frown=12,tag='k')); nz_=hydrant(m,42,176,-94); boy(L14(p14(g),g),m); lk=look(g0=7,lw=4.0,rim=((-.2,.45,-.85),.62,'#ffa86a',.8)); lk.pal=dict(lk.pal); on=(56<=g<60) or (62<=g<76); lk.pal[LAMP]=('#fff1a8','#ffd860',None) if on else ('#6a6480','#4a4462',None); im,cel,T=comp(im,m,cam,lk); fx=Fx()
    # the jet, from the hydrant to his mouth and off his face
    a,_,_=cam.pr(nz_); p=p14(g); _,o=boy(p); mo=o['head']+o['Rh']@V(0,-11,13); b,_,_=cam.pr(mo); t=np.linspace(0,1,16); md=((a[0]+b[0])/2,(a[1]+b[1])/2-20); q=np.stack([(1-t)**2*a[0]+2*t*(1-t)*md[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*md[1]+t*t*b[1]],1); wv=np.sin(t*14-g*1.6)*3; 
    fx.ink(q,17+wv+2.5,INK); fx.ink(q,17+wv,'#8fc4d6'); fx.ink(q-[0,4],9+wv*.6,'#d9f1f2')
    r=random.Random(g)
    for i in range(16): an=r.uniform(-2.6,-.3); d=r.uniform(16,110); x,y=b[0]+math.cos(an)*d,b[1]+math.sin(an)*d*.8+18; s_=r.uniform(3,9); fx.blob([(x+math.cos(k)*s_,y+math.sin(k)*s_*1.2) for k in np.linspace(0,5.4,7)],'#d9f1f2')
    h,_,_=cam.pr(o['head']+V(-4,13,0)); steam(fx,jet(h[0],h[1]-4,-.22,-1,230 if g<50 else 150,g,n=8,r0=5,r1=34 if g<50 else 20))
    w,_,_=cam.pr(V(-46,1,132)); 
    fin=grade(lay(im,fx)); 
    if on:
        for sd in(-1,1): e,_,_=cam.pr(V(170,70,-330)+rot(-24,0,3)@V(sd*50,68,66+12)); fin=glow(fin,e[0],e[1],90,'#ffe27a',.55)
    if f>=82: fin=(fin*max(0,1-(f-81)/4.)).astype(np.uint8)
    return fin
def sheet(names,step=6,out='/tmp/sh.jpg',w=480,cols=4):
    T_=[]
    for nm in names:
        n,fn=SH[nm]
        for f in range(0,n,step): im=cv2.resize(fn(f),(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(im,'%s %d'%(nm,f),(6,16),0,.45,(255,255,255),1,cv2.LINE_AA); T_.append(im)
    while len(T_)%cols: T_.append(T_[0]*0)
    cv2.imwrite(out,cv2.cvtColor(np.vstack([np.hstack(T_[i:i+cols]) for i in range(0,len(T_),cols)]),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,90])
if __name__=='__main__':
    import sys,time
    t=time.time()
    if sys.argv[1]=='one': cv2.imwrite('/tmp/one.png',cv2.cvtColor(SH[sys.argv[2]][1](int(sys.argv[3])),cv2.COLOR_RGB2BGR))
    else: sheet(sys.argv[2:],int(sys.argv[1]))
    print(round(time.time()-t,1),'s')
