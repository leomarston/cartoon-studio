"""Night Wash 2: it rubs off"""
from cw1 import *
from cwghost import *
from ep10 import recolor
W2={}
for P_ in(PALW,PALT): P_.update(GHP)
PALS.update(tint(GHP,(.90,.90,1.02),(.84,.84,1.02)))
def shot(name,n):
    def d(fn): W2[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
def lerpc(a,b,t): a,b=[tuple(int(c[i:i+2],16) for i in(1,3,5)) for c in(a,b)]; return '#%02x%02x%02x'%tuple(int(p+(q-p)*t) for p,q in zip(a,b))
def lpal(P,mp):
    """a palette with some colours on their way to others: {material:(colour a, colour b, t)}"""
    Q=dict(P)
    for k,(a,b,t) in mp.items(): Q[k]=(lerpc(P[a][0],P[b][0],t),lerpc(P[a][1],P[b][1],t),None)
    return Q
def fogs(fx,g,x0,x1,y0,n=9,al=90,seed=3,h=34,c='#d8d0ec'):
    r=random.Random(seed)
    for i in range(n): x=r.uniform(x0,x1)+18*math.sin(g*.05+i*1.7); y=y0+r.uniform(-1,1)*h; l=r.uniform(150,340); th=r.uniform(12,26); fx.blob([(x-l,y),(x-l*.55,y-th),(x-l*.1,y-th*.6),(x+l*.35,y-th*1.15),(x+l,y-2),(x+l*.4,y+th*.7),(x-l*.3,y+th*.8)],c,al)
def dust(fx,x,y,u,n=12,seed=1,s0=60,c='#a8988e',wd=260):
    r=random.Random(seed); [fx.poly(ell_(x+r.uniform(-1,1)*wd*(.3+u),y-r.uniform(-.2,1)*110*(.3+u),r.uniform(.4,1)*s0*(1-u)+2,r.uniform(.4,1)*s0*(1-u)+2),c,int(230*(1-u*.7))) for _ in range(n)] if u<1 else None
def pad(m,h,R,flip=0.,tag='pad'): h=V(h); m.box(h,R,(12,16,1.2),1.,CARYD,tag,'b',None,0); m.box(h+R@V(0,-.6,1.6),R,(10.4,13.6,.5),.4,TOWW,tag,'p',None,0); m.box(h+R@V(0,14.4,2.2),R,(4.4,2.2,1.4),.8,CHR9,tag,'c',None,0); [m.box(h+R@V(-1,8-i*4.6,2.4),R,(6.6-(i%2)*2,.7,.3),.2,PUPL,tag,('l',i),None,0) for i in range(4)] if not flip else None
def pin(m,o,R=None,tag='pin'): R=np.eye(3) if R is None else R; o=V(o); [m.box(o+R@V(s*1.6,0,0),R@rot(0,0,-s*6),(1.5,7,2),.6,BRST,tag,s,None,0) for s in(-1,1)]; m.cone(o+R@V(-4,2,0),o+R@V(4,2,0),1.2,1.2,CHR9,tag,'f',None,0)
def capw(p,m):
    """him, with the towel after the accident"""
    i0=m.snap(); r=capy(p,m); recolor(m,i0,{TOWL:SCW,TOWW:SCWB}); return r
CAM2=Cam((-60,96,760),(-60,150,-200),46)
@shot('t1',128)
def t1(f):
    """fog, out here"""
    g=two(f); im=bg('s1',cworld,CAM1); m=Mod(); sw=math.sin(g*.42); fr=g<98; x=-230+14*math.sin(g*.05)
    q=dict(root=(0,84,0),R=(8*sw,16,0),hd=(4*sw,160,30),hea=(6*sw,20,0),Rh=(-14+22*sw,92,30),Lh=(8+30*sw,66,34),Rk='fist',Lk='fist',Rf=(.7,-.5,.4),Lf=(-.7,-.4,.4),face=dict(open=.62,look=(.2*sw,-.7),brow=(0,.3)))
    if not fr: q=dict(root=(0,86,0),hd=(0,170,12),hea=(keys(g,[(98,0),(106,30,'io')]),0,0),Rh=(-20,90,24),Lh=(16,66,30),Rk='fist',Lk='fist',Rf=(.7,-.5,.4),Lf=(-.7,-.4,.4),crest=.5,face=dict(open=1.,look=(0,-.1),brow=(.8,.2),es=1.1))
    p=HE(q,x,20,0); heron(p,m); broom(m,V(p['Rh'])*1.6-V(p['Lh'])*.6,(x+(44*sw if fr else 10),16,52)); lk=g>=74; seat(m,58,30,-14,dict(face=dict(open=.42 if not 40<=g<44 else 0.,look=(keys(g,[(74,0),(80,-1.,'snap'),(112,-1),(116,0,'snap')]) if lk else 0,0)),sw=.6*math.sin(g*.1)))
    gx=keys(g,[(20,-1000),(98,-430,'io'),(128,-400,'io')]) if g>=20 else -1000; im0=im; fx=Fx(); fw=keys(g,[(0,-1500),(60,-260,'io'),(128,300,'io')]); fogs(fx,g,fw-1000,fw+300,690,12,120); im=lay(im,fx)
    if g>=20: ghost(m,(gx,30+9*math.sin(g*.11),-70),rot(24),1.24,g,dict(open=.62,look=(.6,.1),mo=2,wav=0),DTY,(-40,44+4*math.sin(g*.1),20),(40,44-4*math.sin(g*.1),20),lean=(-22,-4),dirt=1.)
    im=show(im,m,CAM1,LO(lw=4.0)); fx=Fx(); fogs(fx,g*1.3,fw-1000,fw+180,800,11,120,5,46)
    if fr and sw>0: [fx.blob([(CAM1.pr(V(x+60+i*34,10+8*math.sin(g+i),60))[0][0]+a*18,CAM1.pr(V(x+60+i*34,10+12*i,60))[0][1]+b*10) for a,b in((-1,0),(-.3,-1),(.8,-.6),(1,.4),(0,1))],'#e6e0f4',170) for i in range(3)]
    return gr(lay(im,fx))
CAMB=Cam((-10,138,300),(-14,128,-20),46)
def bgB(k,c=((-60,150,380),(-40,150,-200),52),b=2.4): return bg(k,lambda _:cv2.GaussianBlur(cworld(Cam(*c)),(0,0),b),CAMB)
@shot('t2',84)
def t2(f):
    """very old linen"""
    g=two(f); im=bgB('t2'); m=Mod(); bo=g>=44; sh_=1.4*math.sin(g*2.3)*(8<=g<44); u=keys(g,[(44,0),(48,1.18,'out'),(53,1.,'io')]) if bo else 0; an=keys(g,[(30,0),(42,1,'io')]) if 30<=g<44 else 0
    fc=dict(open=.6,look=(.7,.2),mo=2) if g<30 else dict(open=.35,slant=.30,look=(.6,.1),mo=2,wav=1) if not bo else dict(open=1.,es=1.25,look=(.35,0),mw=9+3*u,mh=12+6*u,slant=.10)
    ghost(m,(-84+26*u,36+6*math.sin(g*.13)-8*an+16*u,-70+44*u),rot(26,8*u,0),1.24*(1+.12*u),g,fc,DTY,lp((-40,46,18),(-40,30,10),an) if not bo else lp((-40,46,18),(-46,116,30),u),lp((40,46,18),(40,30,10),an) if not bo else lp((40,46,18),(46,116,30),u),sq=1-.12*an+.10*u,dirt=1.,lean=(-10,-6*u))
    hq=dict(hd=(sh_,170,10),hea=(-8 if g<20 else keys(g,[(20,-8),(26,28,'io'),(34,28),(42,-34,'io')]) if not bo else -30,0,0),Rh=(-14,104,24),Lh=(12,96,28),Rk='fist',Lk='fist',crest=.3+.2*(g>=8),face=dict(open=1.,look=(-.2,-.2),brow=(.6,.1)) if g<34 else dict(open=1.,look=(-.7,.2),brow=(.9,-.2),es=1.1))
    if bo: hq.update(hd=(18+4*math.sin(g*2.1)*(g<60),182-8*(g>=52),4),bk=keys(g,[(44,0),(47,1.1,'out'),(84,.8,'io')]),crest=keys(g,[(44,.5),(47,1.5,'out'),(54,1.2,'io')]),Rh=(-36,112,20),Lh=(36,120,16),Rk='open',Lk='open',Rf=(-.4,1,.2),Lf=(.4,1,.2),face=dict(open=1.,es=keys(g,[(44,1.),(47,1.9,'out'),(54,1.6,'io')]),pup=.4,look=(-.5,.1),brow=(2.2,-.7)))
    heron(HE(hq,66,16,-10),m); im=show(im,m,CAMB,LO(lw=5.,ground=None)); fx=Fx()
    if g<44: [fogs(fx,g,-100,900,1010,8,140,7,40)]; t=(g%22)/22.; q=CAMB.pr(V(66,166,60))[0]; [fx.poly(ell_(q[0]-40-120*t-i*26,q[1]+30-40*t+i*8,(16+26*t)*(1-i*.2),(12+18*t)*(1-i*.2)),'#eef0fa',int(170*(1-t))) for i in range(3)] if g>=8 else None
    else: fogs(fx,g,-300-30*(g-44),500-30*(g-44),1010,8,140,7,40); q=CAMB.pr(V(66,176,20))[0]; (ploing(fx,q[0],q[1]-20,230+16*(g-44),12,10) if g<54 else None)
    return gr(lay(im,fx),shake(f,44,16,14,3) if bo else (0,0))
@shot('t3',104)
def t3(f):
    """what came off"""
    g=two(f); im=bgB('t2'); m=Mod(); ck=[h for h in(18,30,40) if h<=g<h+6]; c=(1-(g-ck[0])/6.) if ck else 0; dn=keys(g,[(12,1.),(26,0,'io')]) if g>=12 else 1.
    fc=dict(open=1.,es=1.25,look=(.35,0),mw=12,mh=18,slant=.10) if g<14 else dict(open=.0 if c>.2 else .7,look=(.5,0),mw=5+4*c,mh=4+4*c) if g<48 else dict(open=.55,look=(.2,-.2) if g<76 else (.6,.1),mo=2,wav=1,slant=-.25)
    ghost(m,(-58-22*(1-dn),52*dn+36*(1-dn)+4*math.sin(g*.13)-6*c,-26-30*(1-dn)),rot(26,8*dn+16*c,0),1.24*(1+.12*dn),g,fc,DTY,lp((-40,46,18),(-46,116,30),dn) if g<48 else (-22,52,34),lp((40,46,18),(46,116,30),dn) if g<14 else lp((22,66,40),(40,46,18),keys(g,[(48,0),(58,1,'io')]) if g>=48 else 0),sq=1+.10*dn-.16*c,dirt=1.,lean=(-10,-6*dn))
    ld=g>=48; hq=dict(hd=(18-10*(g>=48),176 if g<48 else 166,4+8*ld),hea=(-30 if g<56 else keys(g,[(56,-30),(62,0,'io')]) if g<80 else keys(g,[(80,0),(85,-34,'snap')]),0 if g<56 else keys(g,[(56,0),(64,34,'io')]) if g<80 else keys(g,[(80,34),(85,-2,'snap')]),0),bk=keys(g,[(0,.8),(30,.3,'io'),(56,0,'io')]),crest=keys(g,[(0,1.2),(30,.7,'io'),(60,.1,'io')]),Rh=(-30,104,20) if g<56 else (-26,84,14),Lh=(30,108,16) if g<56 else (26,84,14),Rk='open' if g<56 else 'fist',Lk='open' if g<56 else 'fist',face=dict(open=1.,es=keys(g,[(0,1.6),(30,1.2,'io')]),pup=.5 if g<20 else .8,look=(-.5,.1),brow=(keys(g,[(0,2.2),(44,.8,'io')]),-.3)) if g<56 else dict(open=.7,look=(0,-.9),brow=(.2,.2)) if g<80 else dict(open=.5,look=(-.8,0),brow=(-.7,1.2)))
    heron(HE(hq,66,16,-10),m); im=show(im,m,CAMB,LO(lw=5.,ground=None)); fx=Fx()
    for h in(18,30,40): 
        if h<=g<h+16: q=CAMB.pr(V(-60,130,20))[0]; u=(g-h)/16.; [fx.poly(ell_(q[0]+90+(60+i*46)*u*3,q[1]-20+20*math.sin(i*2.1)-60*u*(i%3-.6),(30-3*i)*(.4+u),(26-3*i)*(.4+u)),'#a8988e',int(220*(1-u))) for i in range(6)]
    # a clod, on its way to the boots
    if 34<=g<54: t=(g-34)/24.; q=CAMB.pr(V(-30+70*t,150+40*t-420*t*t,30))[0]; fx.blob([(q[0]+math.cos(a+t*9)*s,q[1]+math.sin(a+t*9)*s*.8) for a,s in((0,34),(1,28),(2.1,36),(3.2,26),(4.1,34),(5.2,30))],INK9); fx.blob([(q[0]+math.cos(a+t*9)*s,q[1]+math.sin(a+t*9)*s*.8) for a,s in((0,29),(1,23),(2.1,31),(3.2,21),(4.1,29),(5.2,25))],'#6a5a58')
    if 54<=g<62: [fx.poly(ell_(1300+math.cos(a)*(60+18*(g-54)),1060+math.sin(a)*(60+20*(g-54)),12,12),'#6a5a58') for a in(-2.6,-2.1,-1.6,-1.1,-.6)]
    return gr(lay(im,fx),shake(f,54,6,6,2) if 54<=f<62 else (0,0))
CAMF=Cam((6,86,158),(8,74,0),46)
@shot('t4',84)
def t4(f):
    """one finger"""
    g=two(f); im=bg('t4',lambda _:cv2.GaussianBlur(cworld(Cam((-160,110,330),(-60,150,-200),52)),(0,0),3.2),CAMF); m=Mod(); t=keys(g,[(12,0),(28,1.,'io')]) if g>=12 else 0; fx_=lp((-60,52,60),(-22,58,36),keys(g,[(0,0),(10,1,'io')])) if g<12 else lp((-22,58,36),(26,55,36),t) if g<30 else keys(g,[(30,(26,55,36)),(40,(50,92,52),'io')])
    sh=g>=50; e=(max(-1,min(1,fx_[0]/36.)),-.5 if g<30 else .1) if g<50 else (0,-.8); fc=dict(open=.75,look=e,mo=2,wav=1) if not sh else dict(open=.0 if 60<=g<64 else .55,look=e if g<64 else (.4,.1),slant=-.42,mo=2,smile=-.8,es=1.05)
    ghost(m,(0,8+2*math.sin(g*.13),0),rot(4 if g<40 else 8),1.,g,fc,DTY,(-42,40,14) if not sh else lp((-42,40,14),(-10,50,38),E_('io',(g-50)/8.)),(42,40,14) if not sh else lp((42,40,14),(14,42,40),E_('io',(g-50)/8.)),dirt=1.,sq=1-.05*E_('io',(g-50)/8.) if sh else 1.,clean=((-20,46),(24,43),t) if t>0 else None,lab=0)
    if g<72: w=V(*fx_); d=V(.1,.2,-1) if g<30 else lp((.1,.2,-1),(-.1,1,-.1),E_('io',(g-30)/8.)); hand(m,w+V(12,-6,14) if g<30 else w+V(0,-8,0),nz(V(-.7,.45,-.6)) if g<30 else nz(V(-.2,1,.0)),(0,0,-1) if g<30 else (-.2,0,1),1,'point','hdX',FEAW,FEAW,1.35); h=w+V(12,-6,14) if g<30 else w+V(0,-8,0); m.cone(h+V(3,-3,3),h+V(70,-60,60),4.4,7,FEA,'hdX','a',None,0); (m.ell(h+V(-2.6,15,1.4),np.eye(3),(3.3,4,3.3),DIRT,'hdX','d',None,0) if g>=34 else None)
    im=show(im,m,CAMF,LO(lw=5.6,ground=None)); fx=Fx()
    if 28<=g<36: q=CAMF.pr(V(0,54,34))[0]; glint(fx,(q[0]+160,q[1]-24),110*(1-abs(g-31)/6.))
    return gr(lay(im,fx))
CAMT=Cam((-150,128,430),(-40,122,-160),46)
@shot('t5',120)
def t5(f):
    """ghosts are not in it"""
    g=two(f); im=bg('t5',cworld,CAMT); m=Mod(); fl=[h for h in(24,40,54) if h<=g<h+5]; no=g>=66; hx_=-206
    # he looks it up; she, the ghost, is being taken care of behind his back
    u=keys(g,[(30,0),(112,1.,'io')]) if g>=30 else 0; X=lambda t:(-60+230*t,-40-150*t); cx,cz=X(u); w_=math.sin(g*.5)*(30<=g<112)
    gx,gz=X(max(0,u-.24)) if u>.24 else (-140+100*u*4*.2+60*0,-40); gx=keys(g,[(0,-90),(30,-90)]) if g<30 else (cx-96); gz=-60 if g<30 else cz+4
    pc=dict(root=(0,52+1.6*abs(w_),0),R=(0,4,3*w_),Ra=(-15,7+7*max(0,w_),14*w_),La=(15,7+7*max(0,-w_),-14*w_),Rh=(-52,44,-20) if g>=26 else lp((-40,36,14),(-46,60,16),E_('io',(g-12)/12.) if g>=12 else 0),Rk='fist',Lh=(38,40,16+10*w_),face=dict(open=.42,look=(0,0))); yw=keys(g,[(12,10),(26,-60,'io'),(34,88,'io')]) if g>=12 else 10
    cp=CA(pc,cx if g>=12 else cx,cz,yw); o=capy(cp,m)[1]; h=V(o['arm']['R'][2]); on=g>=24
    ghost(m,(gx,30+7*math.sin(g*.14),gz),rot(16 if not on else 60),1.16,g,dict(open=.6,look=(.4,-.2),mo=2,wav=1,slant=-.3) if not on else dict(open=.8,look=(.6,.1),mo=2),DTY,(-34,46,18),(40,46,18) if not on else tuple(rot(-60)@(h-V(gx,30+7*math.sin(g*.14),gz))/1.16),lean=(0,0) if not on else (-6,-26*(g>=34)),dirt=1.,clean=((-20,46),(24,43),1),lab=g<42)
    q=dict(hd=(0,164,20),hea=(0,22 if g<82 else keys(g,[(82,22),(90,0,'io')]),0),Rh=(-12,92,30),Lh=(16,96,34) if fl==[] and g<84 else (22,112,28) if g<84 else lp((22,112,28),(22,138,40),E_('io',(g-84)/8.)),Rk='claw',Lk='pinch',Lf=(-.3,1,.2) if g>=84 else None,crest=.15 if not no else .4,face=dict(open=.8,look=(.2*math.sin(g*.5),-.8),brow=(-.2,.6)) if not no else dict(open=.9,look=(0,-.7),brow=(.8,-.1)) if g<82 else dict(open=1.,look=(.55,-.35),brow=(.9,0),es=1.1))
    p=HE(q,hx_,60,28); o2=heron(p,m)[1]; R9=rot(28)@rot(0,-30,0); pad(m,V(o2['arm']['R'][2])+rot(28)@V(9,10,3),R9@rot(180),1); 
    if g>=42: L_=V(o2['arm']['L'][2])+rot(28)@V(0,10,4) if g>=66 else V(o2['arm']['R'][2])+rot(28)@V(26,16,2); m.box(L_,rot(28,0,10+6*math.sin(g*.3)*(g<84)),(11,7,.7),.5,EYEW,'lbl','l',None,0); [m.box(L_+rot(28)@V(a,b,1),rot(28,0,z_),(5,.7,.3),.2,BRSR,'lbl',('x',z_),None,0) for a,b,z_ in((0,0,38),(0,0,-38))]
    if fl: t=(g-fl[0])/5.; m.box(V(o2['arm']['R'][2])+rot(28)@V(9,24+10*t,-2-16*t),R9@rot(0,-120*t,0),(10.4,13.6,.4),.3,TOWW,'pg','p',None,0)
    im=show(im,m,CAMT,LO(lw=4.6)); fx=Fx()
    if no and g<82: qh=CAMT.pr(V(hx_,206,70))[0]; [fx.ink(np.array([(qh[0]+i*46-46+9*math.sin(t*6.3+i),qh[1]-10-t*50) for t in np.linspace(0,1,9)]),np.sin(np.linspace(.2,3,9))*7,'#f6ead2',220) for i in range(3)]
    return gr(lay(im,fx))
@shot('t6',64)
def t6(f):
    """the label"""
    g=two(f); im=bgB('t6',((-160,150,240),(60,130,-200),46),4.5); fx=Fx(); pl=0; sl=2.4*math.sin(g*.5); x0,y0=960+pl,520+sl
    st=pl*.0; L=[(1530+pl,y0-190,1),(520+pl*.55*(g<56)+pl*(g>=56),y0-215,1),(500+pl*.55*(g<56)+pl*(g>=56),y0+185,1),(1530+pl,y0+200,1)]; [fx.fill(L,'#fbf7ec',line=9,lc='#2a1c2c') if hasattr(fx,'fill') else fx.poly([p[:2] for p in L],'#2a1c2c')]; fx.poly([(L[0][0],L[0][1]+8),(L[1][0]+9,L[1][1]+9),(L[2][0]+9,L[2][1]-9),(L[3][0],L[3][1]-8)],'#fbf7ec'); [fx.ink(np.array([(1524,y0-170+i*44),(1566+14*math.sin(i*2.1),y0-172+i*44+10*math.sin(i*1.3)),(1600+26*math.sin(i*3.7),y0-150+i*44+16*math.sin(i*2.9+g*.3))],float),5,'#a89c98') for i in range(9)]
    # a tub with water, crossed out. it could not be clearer
    dx=L[1][0]-520; tub=lambda c,w:[fx.ink(np.array(q,float)+np.array([dx,sl]),w,c) for q in([(760,440),(800,650),(1160,650),(1200,440)],[(772,500)]+[(772+i*13,500+13*math.sin(i*.78)) for i in range(1,33)])]; tub('#3a4266',20)
    if g>=0: k=keys(g,[(0,1)]); [fx.ink(np.array([a,b],float)+np.array([dx,sl]),26,'#d4495c') for a,b in(((730,390),(1230,700)),((1230,390),(730,700)))]
    if g<54:
        hx9,hy9=470+dx,y0-10; th=[(hx9-560,hy9+190),(hx9-200,hy9+120),(hx9-20,hy9+60),(hx9+70,hy9+26),(hx9+92,hy9+66),(hx9+40,hy9+118),(hx9-120,hy9+200),(hx9-560,hy9+420)]; fx.blob(th,INK9); fx.blob([(x-5,y+9 if i<4 else y-9) for i,(x,y) in enumerate(th)],'#e6ebf2'); q9=[(hx9+58,hy9+40),(hx9+84,hy9+58),(hx9+50,hy9+84),(hx9+26,hy9+62)]; fx.blob(q9,'#c8ccdc'); fx.ink(np.array([(hx9-40,hy9+150),(hx9-90,hy9+170),(hx9-160,hy9+206)],float),6,'#b8c0d6')
    im=lay(im,fx); return gr(im,shake(f,0,8,6,1) if f<6 else (0,0))
@shot('t7',56)
def t7(f):
    """too late"""
    g=two(f); im=bgB('t7',((-160,150,300),(-140,150,-200),50),3.); m=Mod(); cam=Cam((0,158,150),(0,152,0),46); a=E_('snap',(g-16)/5.) if g>=16 else 0; go=keys(g,[(40,0),(56,260,'in')]) if g>=40 else 0
    q=dict(hd=(0+8*a,164+10*a,14),hea=(keys(g,[(0,0),(16,0),(20,34,'snap')]) if g<40 else 60,keys(g,[(0,20),(8,20),(12,0,'snap')]),0),Rh=(-14,104,40) if g<16 else (-30,130,10),Lh=(14,104,40) if g<16 else lp((14,104,40),(56,150,34),a),Rk='pinch' if g<16 else 'open',Lk='pinch' if g<16 else 'open',Lf=(.7,.5,.4) if g>=16 else None,Rf=(-.4,.8,.2) if g>=16 else None,bk=1.*a,crest=.2+1.1*a,face=dict(open=keys(g,[(0,.8),(8,.8),(12,1,'snap')]),es=keys(g,[(8,1.),(13,1.75,'out'),(18,1.6,'io')]) if g>=8 else 1.,pup=.45 if g>=8 else 1.,look=(0,-.8) if g<8 else (0,0) if g<16 else (.8,0),brow=(.4,0) if g<8 else (2.,-.5)))
    heron(HE(q,go,0,0 if g<40 else 60),m); im=show(im,m,cam,LO(lw=5.6,ground=None)); fx=Fx()
    if 8<=g<16: ploing(fx,960,300,330+14*(g-8),13,11)
    if g>=40: [fx.ink(np.array([(960+go*7-300-i*40,260+i*130),(960+go*7-900-i*60,262+i*130)],float),9,'#f6ead2',150) for i in range(6)]
    return gr(lay(im,fx),shake(f,8,8,6,2) if 8<=f<16 else (0,0))
CAMU=Cam((-112,118,330),(26,108,-60),52)
@shot('t8',92)
def t8(f):
    """drip dry"""
    g=two(f); im=bg('s16',ctun,CAMU); m=Mod(); pr=keys(g,[(30,0),(36,1,'io'),(40,1.2,'snap'),(48,.3,'io')]) if g>=30 else 0; mv=keys(g,[(46,0),(92,1.,'in')]) if g>=46 else 0; z=-10-620*mv; sw=5*math.sin(g*.3)*(1+1.4*(mv>0)); Y=196
    # the chain in the ceiling, two pegs
    m.chain([V(30,214,320),V(30,214,-900)],[1.6,1.6],CHR9,'ch','c',None,0); oy=Y-128*1.12
    ghost(m,(30,oy-2,z),rot(-14,-sw if mv else 0,sw*.3),1.12,g,dict(open=0,froh=1,mo=2,smile=1.) if 8<=g<26 or g>=46 else dict(open=.8,look=(-.6,.1),mo=2,smile=.8),DTY,(-34,120,2),(34,120,2),lean=(0,10*mv),dirt=1.,hem=.9,clean=((-20,46),(24,43),1),lab=0)
    for s in(-1,1): h=V(30,oy,z)+rot(-14)@V(s*36,126,2)*1.12; pin(m,h+V(0,5,0),rot(-14)); m.chain([h+V(0,10,0),V(30,214,z)+V(s*20,0,0)],[1.,1.],CHR9,'ch',('w',s),None,0)
    m.box((-140,96,-60),rot(90),(15,20,6),3,CHR9,'pan','b',None,0); m.ell((-133 if g<40 else -136,96,-60),np.eye(3),(5,9,9),BRSR,'pan','k',None,0)
    arm=lp((-38,50,20),(-46,76,-12),min(1,pr)); p=dict(root=(0,52,0),Rh=arm,Lh=(28,46,24),Rk='open' if g>=30 else 'relax',Rf=(-1,0,0) if g>=30 else None,face=dict(open=.42 if not 20<=g<23 else 0,look=(.3,.2) if g<30 else (-.6,.1) if g<46 else (.5,.1)),sw=2*math.sin(g*.2)); capy(CA(p,-88,-44,10),m)
    if g>=66: run=(g-66)*.8; hx9=keys(g,[(66,-330),(80,-10,'out'),(92,20)]); heron(HE(dict(R=(0,24 if g<80 else -10,0),hd=(10,160,50) if g<80 else (0,172,8),hea=(0,-6,0),Ra=(-9,10+20*max(0,math.cos(run)),30*math.sin(run)) if g<80 else (-10,10,-10),La=(9,10+20*max(0,-math.cos(run)),-30*math.sin(run)) if g<80 else (10,10,30),Rh=(-20,130,60),Lh=(26,140,64),Rk='open',Lk='open',Rf=(0,.4,1),Lf=(0,.4,1),bk=1.,crest=1.1,face=dict(open=1.,es=1.5,pup=.5,look=(.2,0),brow=(1.8,-.6))),hx9,120,90 if g<80 else 150),m)
    im=show(im,m,CAMU,LT()); fx=Fx()
    if 40<=g<46: c=CAMU.pr(V(-128,96,-52))[0]; ploing(fx,c[0],c[1],90+8*(g-40),8,8)
    return gr(lay(im,fx))
CAMV=Cam((10,120,330),(0,104,-80),50)
@shot('t9',104)
def t9(f):
    """he only leaned over"""
    g=two(f); im=bg('t9',ctun,CAMV); m=Mod(); hm=math.sin(g*.5); ct=g>=50; ph=keys(g,[(50,0),(56,.35,'snap'),(62,.5),(68,1.2,'in')]) if ct else 0; off=g>=68
    ghost(m,(34+3*hm,40+3*math.sin(g*.9),-70),rot(18*math.sin(g*.42),0,4*hm),1.12,g,dict(open=0,froh=1,mo=3 if (g//10)%2 else 2,smile=1.),DTY,(-34,120+4*hm,2),(34,120-4*hm,2),dirt=max(.15,1-g/90.),hem=.95,wave=1.6,lab=0); [m.chain([V(34+s*38,170,-70),V(34+s*20,240,-70)],[1.2,1.2],CHR9,'ch',s,None,0) for s in(-1,1)]
    sw=16*math.sin(g*.5); roller(m,122+sw*.1,-96,g*1.5,196,36,(BRSB,TOWW),'ro1'); rx=-104; roller(m,rx,-60,-g*(1.5 if g<56 or g>=68 else .35),196,36,(BRSR,BRST),'ro-1')
    # he scrubs. then something pulls
    cx=-30-10*min(1,ph)*(not off); sc=math.sin(g*.8)
    pc=dict(root=(0,52,0),R=(0,0,10*min(1,ph)*(not off)),Lh=(34+6*sc,74+16*sc,-34) if g<50 else (30,50,20) if off else (24,60,26),Lk='fist',Rh=(-30,52,20) if not off else keys(g,[(68,(-30,52,20)),(84,(-12,72,30),'io')]),Rk='relax',hea=(0,0,14*min(1,ph)*(not off)) if not off else (0,keys(g,[(74,0),(82,26,'io'),(94,26),(100,0,'io')]) if g>=74 else 0,0),face=dict(open=.42 if g<50 else .7 if g<68 else .42 if not 90<=g<93 else 0,look=(.4,.2) if g<50 else (-1,0) if g<68 else (0,-.8) if g<94 else (0,0)),sw=2*sc,towel=1 if not ct else 0)
    yw=150 if g<44 else keys(g,[(44,150),(50,14,'io')]) if g<50 else 6; o=capy(CA(pc,cx,36,yw),m)[1]
    if g<50: w=V(o['arm']['L'][2]); m.box(w+V(4,2,-6),rot(yw,0,20),(15,4,7),2,CARYD,'bs','b',None,0); [m.cone(w+V(4+i*5-10,2,-8),w+V(4+i*5-10,2,-20),2.6,3.2,TOWW,'bs',i,None,0) for i in range(5)]
    if ct and not off:
        n=o['f'](0,33,0); t=min(1,ph); P_=[n+V(math.cos(a)*22,2*math.sin(a),math.sin(a)*21) for a in np.linspace(.3,4.1,9)]+[n+V(-34-10*t,4,14),V(rx+34,92,-30+16*(1-t)),V(rx+16,96,-26)]; m.chain(P_,[5.2]*len(P_),TOWL,'tw9','r',None,0)
    im=show(im,m,CAMV,LT()); fx=Fx(); r=random.Random(8)
    for i in range(46): t=(g*.05+r.random())%1; a=r.uniform(0,6.283); s0=r.choice((-1,1)); c=CAMV.pr(V(34+s0*70,r.uniform(20,170),-60))[0]; q=(c[0]+math.cos(a)*t*230,c[1]+math.sin(a)*t*150+180*t*t); s=r.uniform(10,28)*(1-t*.5); fx.poly(ell_(q[0],q[1],s+3,s+3,11),'#7fb0c8'); fx.poly(ell_(q[0],q[1],s,s,11),'#f4fbff')
    if off and g<82: u=(g-68)/14.; c=CAMV.pr(V(rx,100,-20))[0]; a=u*14; fx.ink(np.array([(c[0]+math.cos(a-q)*(170-60*u),c[1]-260*u+math.sin(a-q)*60) for q in np.linspace(0,2.6,18)]),np.linspace(30,14,18),INK9); fx.ink(np.array([(c[0]+math.cos(a-q)*(170-60*u),c[1]-260*u+math.sin(a-q)*60) for q in np.linspace(.05,2.55,18)]),np.linspace(21,8,18),'#ef7a4a'); (ploing(fx,c[0]+140,c[1]+20,120+14*(g-68),9,9) if g<76 else None)
    return gr(lay(im,fx),((f//2%2*2-1)*2.4*(50<=g<68),0))
@shot('t10',66)
def t10(f):
    """and then it rubbed off"""
    g=f; cam=Cam((0,104,196),(0,98,0),46); im=bg('t10',lambda c:cv2.GaussianBlur(ctun(Cam((30,120,260),(20,100,-300),54)),(0,0),3.),cam); t=E_('io',(g-12)/38.) if g>=12 else 0; MT=DTY if t<.6 else ROS; P_=lpal(PALT,{SHD:(SHD,PNK,min(1,t*1.15)),SHDB:(SHDB,PNKB,t),TOWL:(TOWL,SCW,t),TOWW:(TOWW,SCWB,t)}); m=Mod(); a=g*32.
    ghost(m,(0,24+4*math.sin(g*.7),0),rot(a%360,0,5*math.sin(g*.5)),1.12,g,dict(open=0,froh=0,mo=2,wav=1) if g<44 else dict(open=0,froh=1,mo=2,smile=1),MT,(-26,112,2),(26,112,2),dirt=max(0,.5-t),wave=2.2,hem=1.05,lab=0)
    # the towel goes round, two and a half times
    th=np.linspace(0,1,40); rr=46-6*math.sin(g*.4); L=[V(math.sin(u*15.7-math.radians(a)*1.3)*rr*(1+.06*math.sin(u*9+g)),34+u*96+4*math.sin(g*.6+u*8),math.cos(u*15.7-math.radians(a)*1.3)*rr) for u in th]; m.chain(L,[6.2]*40,TOWL,'tw9','r',None,0); [m.cone(L[i],L[i]+nz(L[i]-L[j])*13,7,7,TOWW,'tw9',('e',i),None,0,cap=1.) for i,j in((0,1),(-1,-2))]
    im=show(im,m,cam,LT(pal=P_,lw=5.,ground=None)); fx=Fx(); r=random.Random(2); FC=lerpc('#f4fbff','#ffd0dc',t); FD=lerpc('#7fb0c8','#d87898',t)
    for i in range(54): u=(g*.06+r.random())%1; q=r.uniform(0,6.283); x=960+math.cos(q)*(200+u*760); y=560+math.sin(q)*(230+u*420)+90*u*u; s=r.uniform(12,42)*(1-u*.4); fx.poly(ell_(x,y,s+4,s+4,13),FD); fx.poly(ell_(x,y,s,s,13),FC); fx.poly(ell_(x-s*.3,y-s*.34,s*.26,s*.18,9),'#ffffff')
    for k in range(5): q=g*.55+k*1.256; fx.ink(np.array([(960+math.cos(q+v)*(560+30*k),540+math.sin(q+v)*(380+20*k)) for v in np.linspace(0,.9,14)]),np.sin(np.linspace(.1,3.05,14))*10,lerpc('#ffffff','#ffb8cc',t),190)
    return gr(lay(im,fx),((f%4-1.5)*2,((f//2)%2*2-1)*2.5))
CAMX=Cam((96,132,420),(128,112,-200),46)
def steamy(fx,cam,g,x0,x1,z,n=12,seed=4,c=('#eef4ff','#b8c8e4'),y=30,k=1.):
    r=random.Random(seed); L=[]
    for i in range(n): p=cam.pr(V(x0+(x1-x0)*(i+.5)/n+10*math.sin(g*.08+i),y*r.uniform(.2,1.2)+6*math.sin(g*.11+i*2),z+r.uniform(-20,30)))[0]; L.append((p[0],p[1],r.uniform(40,90)*k))
    puffs(fx,L,c)
@shot('t11',104)
def t11(f):
    """as good as new"""
    g=two(f); im=bg('t11',cworld,CAMX); m=Mod(); z=keys(g,[(0,-620),(40,-70,'out')]); zz=max(.0,1-g/40.); ey=g>=62
    ghost(m,(150,26,z),rot(-4+3*math.sin(g*.2)*zz,0,4*math.sin(g*.3)*zz),1.06,g,dict(open=0,froh=1,mo=2,smile=1.) if not ey else dict(open=1.,look=(keys(g,[(62,0),(68,-.8,'snap'),(82,-.8),(86,.8,'snap')]),0) if g<96 else (0,0),mo=2,smile=.5,es=1.05),ROS,(-34,118,2),(34,118,2),lab=0,hem=.92,wave=.6)
    for s in(-1,1): h=V(150+s*38,26+124*1.06,z); pin(m,h+V(0,5,0)); m.chain([h+V(0,10,0),V(150+s*18,215,z-20)],[1.,1.],CHR9,'ch',s,None,0)
    dr=g>=44; heron(HE(dict(Rh=(-16,92,26),Lh=(14,96,32),Rk='claw',Lk='pinch',hd=(0,166,14),hea=(10 if not dr else 24,6 if not dr else 0,0),bk=0 if not dr else keys(g,[(44,0),(52,.95,'out')]),crest=.2 if not dr else keys(g,[(44,.2),(52,.9,'out')]),face=dict(open=.9,look=(.2,-.4),brow=(.6,.2)) if not dr else dict(open=1.,es=1.35,pup=.5,look=(.6,-.1),brow=(1.6,-.4))),-22,-60,20),m)
    capy(CA(dict(towel=0,Rh=(-26,46,22),Lh=(26,46,22),hea=(-20 if g>=30 else 0,0,0),face=dict(open=.42 if not 70<=g<74 else 0,look=(-.6,.1)),sw=2*math.sin(g*.15)*(g<44)),300,-60,-14),m); im0=im; im=show(im,m,CAMX,LO(lw=4.8)); fx=Fx(); k=max(0,1-g/70.); steamy(fx,CAMX,g,40,260,-180,14,4,('#ffe4ee','#e8a8c4'),70,.4+k) if k>.02 else None
    if 48<=g<62: q=CAMX.pr(V(150+(20 if g<55 else -22),130 if g<55 else 70,-40))[0]; glint(fx,q,120*(1-abs((g-48)%7-3)/4.))
    return gr(lay(im,fx))
@shot('t12',74)
def t12(f):
    """the mirror"""
    g=two(f); cam=Cam((0,110,240),(0,106,0),44); im=bgB('t12',((40,150,340),(-40,150,-200),50),3.2); sk=g>=20; op=keys(g,[(20,0),(24,1.2,'out'),(30,1.,'io')]) if sk else 0; iy=keys(g,[(0,-120),(10,0,'out')]); 
    # what's in it
    c2=Cam((0,96,150),(0,86,0),46); q=np.zeros((H,W,3),np.uint8); q[:]=(150,190,206); fx=Fx(); fx.poly([(0,H),(W*.55,0),(W*.8,0),(W*.3,H)],'#d8eef4',150); fx.poly([(W*.42,H),(W*.95,0),(W,0),(W,60),(W*.5,H)],'#d8eef4',110); q=lay(q,fx); mm=Mod(); ghost(mm,(0,0,0),rot(-8*(1-op)),1.,g,dict(open=.9,look=(.2,.1),mo=2,smile=1.) if g<14 else dict(open=0 if g<18 else 1.,look=(0,0),mo=2,smile=.4) if not sk else dict(open=1.,es=1+.5*op,look=(0,-.7) if 40<=g<54 else (0,0),mw=5+5*op,mh=5+10*op,mo=1),ROS,lp((-40,46,16),(-26,70,34),op),lp((40,46,16),(26,70,34),op),lab=0); q=show(q,mm,c2,LT(lw=6.,ground=None)); mk=Fx(); cx,cy,rr=960,470+iy*4,330; mk.poly(ell_(cx,cy,rr,rr,60),'#ffffff'); s=rr/430.; Mq=np.float32([[s,0,cx-960*s],[0,s,cy-540*s]]); q=cv2.warpAffine(q,Mq,(W,H),borderMode=cv2.BORDER_REPLICATE)
    fx=Fx(); fx.poly(ell_(cx,cy,rr+44,rr+44,60),INK9); fx.poly(ell_(cx,cy,rr+36,rr+36,60),'#c4ccd8'); fx.poly(ell_(cx,cy,rr+14,rr+14,60),'#8a94ac'); fx.poly(ell_(cx,cy,rr+6,rr+6,60),INK9); im=lay(im,fx); a=mk.a[...,3:4]/255.; im=(im*(1-a)+q*a).astype(np.uint8)
    # two hands that hold it, and the back of the one who's looking
    m=Mod(); sc9=cam.F/240.; P=lambda x,y,z=0:V((x-960)*240/cam.F,110-0+(540-y)*240/cam.F-4*0,z); [(hand(m,P(cx+s*(rr+70),cy+170,4),nz(V(-s*.55,.7,.3)),(-s*.3,0,1),s,'claw','hm%d'%s,FEAW,FEAW,1.35),m.cone(P(cx+s*(rr+76),cy+186,4),P(cx+s*(rr+330),H+260,30),4.6,7,FEA,'hm%d'%s,'a',None,0)) for s in(-1,1)]
    im=show(im,m,cam,LO(lw=5.,ground=None)); fx=Fx()
    if 22<=g<30: ploing(fx,cx,cy,rr+70+10*(g-22),16,11)
    return gr(lay(im,fx),shake(f,22,8,8,2) if 22<=f<32 else (0,0))
CAMG=Cam((60,96,420),(70,80,-60),46)
@shot('t13',116)
def t13(f):
    """he used to be good at this"""
    g=two(f); im=bg('t13',cworld,CAMG); m=Mod(); hop=[(70,82),(86,96)]; y=0; X=96
    if g<44: pre=keys(g,[(0,0),(16,1,'io'),(24,1.0),(30,-.2,'snap')]); u=keys(g,[(26,0),(31,1,'snap')]) if g>=26 else 0
    fr=g>=34; fy=keys(g,[(34,60),(42,0,'in')]) if g>=34 else 60
    if g<42:
        ghost(m,(X,14+fy*.9-46*.0,-40),rot(-24,0,0),1.06*(1+.08*u),g,dict(open=.4,slant=.35,look=(-.6,0),mo=2,wav=1) if g<26 else dict(open=1.,es=1.2,slant=.12,look=(-.5,0),mw=8,mh=14) if g<36 else dict(open=1.,es=1.4,look=(0,-.9),mw=4,mh=5),ROS,lp((-34,30,30),(-44,118,24),u),lp((34,30,30),(44,118,24),u),sq=1-.10*pre+.1*u-.0*fr,lab=0,wave=1. if not fr else 0.)
    else:
        for a,b in hop:
            if a<=g<b: y=30*math.sin((g-a)/(b-a)*3.1416)
        heap(m,(X,y,-20),rot(-14),1.05,g,dict(open=0,mo=2) if g<54 else dict(open=1.,look=(0,.5) if g<70 else (0,-.4) if y>0 else (-.5,.4),es=1.1,mo=2,wav=1 if g>=98 else 0),ROS,up=y*.5+(keys(g,[(42,-8),(48,2,'io')]) if g<48 else 0))
    look=dict(open=1.,es=1.1,look=(.6,.1),brow=(1.,.1)) if g<34 else dict(open=1.,look=(.55,-.6),brow=(.8,-.1),es=1.1) if g<100 else dict(open=.45,look=(-.1,-.9),brow=(-.2,.4)); wd=E_('io',(g-100)/8.) if g>=100 else 0
    heron(HE(dict(Rh=(-26,80,14),Lh=(24,86,22),hd=(0,164,16+8*(g>=42)),hea=(26 if g<100 else 0,(4 if g<34 else 26),0),bk=.3 if g<42 else .1,crest=.3,face=look),-30,-40,24),m); capy(CA(dict(towel=0,Rh=(-26,46,22),Lh=(26,46,22),hea=(-22,8 if g>=42 else 0,0),face=dict(open=.42 if not 62<=g<65 else 0,look=(-.4,-.5 if g>=42 else .1)),sw=0),222,-60,-14),m); im=show(im,m,CAMG,LO(lw=4.8)); fx=Fx()
    if 42<=g<56: c=CAMG.pr(V(X,4,0))[0]; dust(fx,c[0],c[1],(g-42)/14.,12,3,54,'#d8b0c4',300)
    for a,b in hop:
        if b<=g<b+8: c=CAMG.pr(V(X,4,0))[0]; dust(fx,c[0],c[1],(g-b)/8.,7,b,30,'#d8b0c4',240)
    if 26<=g<34: c=CAMG.pr(V(X,120,0))[0]; ploing(fx,c[0],c[1],250+10*(g-26),12,9)
    return gr(lay(im,fx),shake(f,42,6,8,2) if 42<=f<50 else (0,0))
CAMK=Cam((250,110,190),(322,104,-200),48)
@shot('t14',92)
def t14(f):
    """nor at this"""
    g=two(f); im=bg('t14',cworld,CAMK); m=Mod(); WX=420-60; hit_=g>=30; m0=keys(g,[(0,0),(10,-14,'io'),(30,210,'in')]) if g<30 else 0; b=math.sin(g*1.3); wx=322
    if not hit_: ghost(m,(wx-60+m0*.28,2+4*abs(b)*(g>=10),20-m0),rot(170),1.05,g,dict(open=0,mo=2),ROS,(-40,60+8*b,-10),(40,60-8*b,-10),sq=.92,lab=0,wave=.8*(g>=10))
    else:
        # a star of cloth on the wall, and then gravity
        sl=keys(g,[(44,0),(74,1,'in')]) if g>=44 else 0; fx=Fx(); c=CAMK.pr(V(wx,112-86*sl,-198))[0]; k=CAMK.F/390.; wob=1+.10*math.exp(-(g-30)/5.)*math.cos((g-30)*1.4); P0=[(0,64),(18,40),(54,62),(44,26),(40,4),(48,-34),(20,-22),(4,-50),(-16,-24),(-46,-36),(-38,2),(-44,28),(-56,58),(-18,40)]; sq_=1-.45*sl; Q=[(c[0]+x*k*wob*(1+.25*sl),c[1]-y*k*wob*sq_) for x,y in P0]; fx.blob([(x+(x-c[0])*.045,y+(y-c[1])*.045) for x,y in Q],INK9); fx.blob(Q,'#e899ae'); fx.blob([(c[0]+(x-c[0])*.62+18,c[1]+(y-c[1])*.62+26) for x,y in Q],'#c46f94',150)
        if g>=36: [fx.ink(np.array([(c[0]+s*36+q,c[1]-48*sq_+(-abs(q)*.5 if g<44 else abs(q)*.4)) for q in(-16,0,16)],float),8,'#241a2c') for s in(-1,1)]; fx.ink(np.array([(c[0]+q,c[1]+14+5*math.sin(q*.2)) for q in range(-24,25,6)],float),7,'#241a2c')
        if sl>0: [fx.ink(np.array([(c[0]+i*50,CAMK.pr(V(wx,140,-198))[0][1]+abs(i)*30),(c[0]+i*50,c[1]-80*sq_)],float),6,'#c8f0e0',120) for i in(-2,-1,0,1,2)]
        im=lay(im,fx); 
    im=show(im,m,CAMK,LO(lw=5.)) if m.P else im; fx=Fx()
    if 30<=g<40: c=CAMK.pr(V(wx,112,-190))[0]; star(fx,c[0],c[1],360-14*(g-30),seed=g//4,n=13,cols=(('#fff6de',1.),)) if g<33 else ploing(fx,c[0],c[1],330+12*(g-30),13,11)
    if g>=74: c=CAMK.pr(V(wx,8,-186))[0]; dust(fx,c[0],c[1],min(1,(g-74)/12.),8,2,34,'#d8b0c4',240)
    return gr(lay(im,fx),shake(f,30,18,12,2) if 30<=f<44 else (0,0))
CAML=Cam((-20,120,190),(-14,104,-60),48)
def hal(im,cam,p,r,k,c='#a8ffd8'): q=cam.pr(V(p))[0]; return glow(im,q[0],q[1],r,c,k) if k>0 else im
@shot('t15',118)
def t15(f):
    """something was left over"""
    g=two(f); im=bg('t15',lambda c:(ctun(c,dk=.72)),CAML); m=Mod(); rx=-6; roller(m,rx,-60,0,196,36,(BRSB,TOWW),'ro1'); up=keys(g,[(46,0),(50,.12,'snap'),(54,.05),(62,.22,'snap'),(68,.18),(90,1,'io')]) if g>=46 else 0; tw=.5*math.sin(g*1.9)*(46<=g<70)
    # over the pole it hangs, and drips
    hx9=rx+58; A=[V(rx-46,96,4),V(rx-42,132,-6),V(rx-14,150,-14),V(rx+22,146,-12)]; hng=V(rx+42,96+tw*4,6); hd=V(rx+66-4*up,96+36*up,26+30*up); L=[lp(hng,hd,min(1,up*2.2)) if up<.45 else tuple(hd),lp((rx+44,112,2),(rx+80,96+36*up,30),up),lp((rx+40,126,-2),(rx+60,96+6*up,22),up),lp((rx+34,138,-8),(rx+34,112,10),up),(rx+4,148,-14),(rx-22,142,-10),(rx-42,122,0),(rx-46+3*math.sin(g*.3)*up,86,6),(rx-50+8*math.sin(g*.3)*up,56,12)]
    op=0 if g<76 else keys(g,[(76,0),(80,1.,'snap')]); fc=dict(open=op,look=(0,0) if g<92 else (.5 if g<104 else 0,0),slant=.45 if g>=92 else .1,mw=0 if g<92 else 3.4,mh=2.4); scarf(m,L,1 if up>.12 else 0,fc,k=1.25,tag='sf',F=(-.2,-.1,1)) if g>=46 else scarf(m,L,0,k=1.25,tag='sf')
    if g<46 or up<=.12: e=V(L[0]); u=nz(V(L[0])-V(L[1])); [m.cone(e+u*(i*6-4),e+u*(i*6),8.2,8.4,SCWB,'sf',('hb',i),None,0,cap=1.) for i in range(2)]
    im=show(im,m,CAML,LT(lw=5.2,pal=tint(PALT,(.82,.90,1.0),(.70,.78,1.0)))); fx=Fx()
    for t0 in(6,22,38): 
        if t0<=g<t0+14: t=(g-t0)/24.; q=CAML.pr(V(hng[0],84-420*t*t,14))[0]; fx.poly(ell_(q[0],q[1],9,15),INK9); fx.poly(ell_(q[0],q[1],6,11),'#ffb0c4')
    im=lay(im,fx); im=hal(im,CAML,hd,520,.42*max(0,(g-70)/40.)) if g>=70 else im; return gr(im,vig=.34)
CAMQ=Cam((6,96,236),(4,84,0),42)
@shot('t16',150)
def t16(f):
    """boo"""
    g=two(f); im=bg('t16',lambda _:cv2.GaussianBlur(cworld(Cam((60,110,340),(60,120,-200),52)),(0,0),2.4),CAMQ); m=Mod(); ch=(g//5)%2; on=g>=40; bo=84<=g<104; bl=g>=104
    rc=keys(g,[(20,0),(28,1,'io'),(34,1.),(46,.0,'io')]) if 20<=g<46 else 0; q={**SIT,'towel':0,'straw':0,'Rh':(-16,50,32),'Lh':(18,56,34) if not rc else lp((18,56,34),(56,40,6),rc),'Rk':'claw','Lk':'pinch' if not rc else 'open','Rf':(.8,.1,.5),'Lf':None,'hea':(0,8 if g<100 else 0,0),'face':dict(open=.42 if not(60<=g<64 or 116<=g<120) else 0,look=(0,-.6) if not 126<=g<150 else (.9,.2),bend=.12*ch)}; q['Rp']=(0,0,-1); q['Lp']=(0,0,-1) if not rc else (0,1,0); q['Lf']=(-.5,.3,.5) if not rc else (1,.1,.2)
    if 126<=g: q['hea']=(keys(g,[(126,0),(134,22,'io')]),0,0)
    q['root']=(0,63,0); bucket(m,(0,0,0)); o=capy(CA(q,0,0,-4),m)[1]; h=o['f']; ncup(m,V(o['arm']['R'][2]),1.15,BRSR,'c2'); sticks(m,V(o['arm']['L'][2]),V(o['arm']['L'][2])+V(-8,8,14),'s2') if not rc else None
    # it slides up beside him, he takes it for his towel, because it is
    if on:
        t=keys(g,[(40,0),(54,1,'io')]) if g<54 else 1; n=[h(math.sin(a)*24,32+2*math.cos(a),2+math.cos(a)*23) for a in np.linspace(-2.7,2.4,9)]; pk=keys(g,[(56,0),(66,1,'io')]) if g>=56 else 0; dr=keys(g,[(104,0),(114,1,'io')]) if bl else 0; bu=keys(g,[(84,0),(88,1.2,'snap'),(92,1.,'io')]) if bo else 0
        hd=h(34+6*pk,44+16*pk-22*dr-4*bu,26+4*pk+10*bu); L=[tuple(hd),tuple(h(35,36+6*pk-16*dr,18))]+[tuple(x) for x in n[::-1]]+[tuple(h(-13,20,28)),tuple(h(-14,6+3*math.sin(g*.2),32))]
        if t<1: src=[V(120-6*i,8+6*math.sin(i*1.2+g*.4),30) for i in range(len(L))]; L=[lp(src[i],L[i],min(1,max(0,t*1.6-i*.05))) for i in range(len(L))]
        fc=dict(open=1. if g>=54 else .8,look=(-.4,-.1),slant=.35,mw=0) if not bo and not bl else dict(open=1.,es=1.12,slant=.2,look=(-.5,.35),mw=5*bu,mh=4.6*bu) if bo else dict(open=.55,slant=-.3,look=(-.3,-.4),mw=0); scarf(m,L,1,fc,k=1.05,tag='sf',F=V(-.5,0,1),hr=1.+.25*bu)
    im=show(im,m,CAMQ,LO(lw=5.2,ground=None)); im=hal(im,CAMQ,hd,360,.24) if on and not bl else im; fx=Fx()
    if 84<=g<94: c=CAMQ.pr(V(hd))[0]; ploing(fx,c[0],c[1],170+12*(g-84),11,9,'#d8ffe8')
    if 8<=g%30<12 and not rc and g<84: pass
    return gr(lay(im,fx))
CAMN=Cam((0,140,430),(0,156,-60),50)
@shot('t17',112)
def t17(f):
    """this one screams"""
    g=two(f); im=bg('t17',cworld,CAMN); m=Mod(); u=keys(g,[(6,0),(24,1,'in')]) if g>=6 else 0; on=g>=24; lf=keys(g,[(52,0),(64,70,'io'),(88,96,'io'),(112,340,'in')]) if g>=52 else 0; sp=(g-64)*34. if g>=64 else 0; hx9=-60; wb=math.sin(g*1.1)
    q=dict(Rh=(-12,92,28),Lh=(14,96,32),Rk='claw',Lk='pinch',hd=(0,164,18),hea=(0,18 if g<12 else 0,0) if g<12 else (34,0,0),crest=.2 if g<12 else 1.,face=dict(open=.8,look=(.1,-.7),brow=(0,.4)) if g<12 else dict(open=1.,es=1.4,pup=.5,look=(.6,.1),brow=(1.7,-.4)),bk=0 if g<14 else .7)
    if on:
        a=.5*wb if g<52 else 0; q=dict(root=(0,86+lf,0),R=(0,0,5*wb*(g<52)),Rh=(-16+4*wb,128+lf,24),Lh=(18+4*wb,132+lf,24),Rk='fist',Lk='fist',Rf=(.4,.6,-.2),Lf=(-.4,.6,-.2),hd=(10*wb,(158 if g<52 else 178)+lf,10),hea=(10*wb,-10,8*wb),bk=1.,crest=1.2,face=dict(open=1.,es=1.6,pup=.45,look=(0,-.8 if g>=52 else .2),brow=(2.,-.6)),Ra=(-10,10 if lf<8 else lf-2+14*math.sin(g*.9),0 if lf<8 else 16*math.sin(g*.9)),La=(10,10 if lf<8 else lf-2-14*math.sin(g*.9),0 if lf<8 else -16*math.sin(g*.9)),twist=1.)
    q=HE(q,hx9,0,14 if g<64 else 14+sp%360); o=heron(q,m)[1]
    if not on: pad(m,V(o['arm']['R'][2])+V(9,10,3),rot(14)@rot(0,-30,0)@rot(180),1)
    elif g<44: t=(g-24)/24.; pad(m,V(hx9+20+40*t,96+90*t-300*t*t if 96+90*t-300*t*t>3 else 3,50),rot(200*t,60*t if 96+90*t-300*t*t>3 else 90,120*t),1)
    if u<1: hd=V(330-330*u,40+120*u+90*math.sin(u*3.14),60-20*u); L=[tuple(hd)]+[(330-330*max(0,u-.05*i)+i*6*(1-u),max(9,40+120*max(0,u-.05*i)+90*math.sin(max(0,u-.05*i)*3.14)-i*1.5),60-20*u+5*math.sin(i+g*.5)) for i in range(1,9)]; scarf(m,L,1,dict(open=1.,slant=.4,mw=5,mh=4.5),k=1.2,tag='sf',F=V(-1,.1,.8))
    else:
        nk=V(q['root'])+V(0,48,4); R9=rot(q['R'][0]); fl=math.sin(g*.7); L=[R9@V(math.sin(a)*13,2+a*2.2,math.cos(a)*13)+nk for a in np.linspace(-4.6,2.6,12)]; hd=nk+R9@V(44,34+8*fl,16) if g<52 else nk+R9@V(6,100+4*fl,-14); L=[tuple(hd),tuple((hd+L[-1])/2+R9@V(6,8,2))]+[tuple(p) for p in L[::-1]]+[tuple(L[0]+R9@V(-20,-8+6*fl,8)),tuple(L[0]+R9@V(-42,-20-8*fl,4))]
        scarf(m,L,1,dict(open=1.,slant=.42,look=(-.4,-.2) if g<52 else (0,-.3),mw=5,mh=4.5),k=1.15,tag='sf',F=V(-.5,0,1) if g<52 else V(0,-.2,1),hr=1.15)
    im=show(im,m,CAMN,LO(lw=4.8)); im=hal(im,CAMN,hd,330,.22); fx=Fx()
    if g>=72: c=CAMN.pr(V(hx9,130+lf,0))[0]; [fx.ink(np.array([(c[0]+math.cos(q_+g*.6)*(210+i*40),c[1]+(i-1.5)*130+math.sin(q_+g*.6)*40) for q_ in np.linspace(0,2.4,16)]),np.sin(np.linspace(.1,3.05,16))*8,'#f6ead2',200) for i in range(4)]
    if 24<=g<32: c=CAMN.pr(V(hx9,140,20))[0]; ploing(fx,c[0],c[1],190+12*(g-24),11,10)
    return gr(lay(im,fx),shake(f,24,8,8,1) if 24<=f<34 else (0,0))
CAMO=Cam((-40,110,250),(-20,102,-200),50)
