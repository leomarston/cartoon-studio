"""Night Wash 3: good boy"""
from cwhole import *
from ep6 import _bg
W3={}
def pad(m,h,R,flip=0.,tag='pad'): h=V(h); m.box(h,R,(12,16,1.2),1.,CARYD,tag,'b',None,0); m.box(h+R@V(0,-.6,1.6),R,(10.4,13.6,.5),.4,TOWW,tag,'p',None,0); m.box(h+R@V(0,14.4,2.2),R,(4.4,2.2,1.4),.8,CHR9,tag,'c',None,0); [m.box(h+R@V(-1,8-i*4.6,2.4),R,(6.6-(i%2)*2,.7,.3),.2,PUPL,tag,('l',i),None,0) for i in range(4)] if not flip else None
def shot(name,n):
    def d(fn): W3[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
def dustw(fx,cam,p,u,n=10,seed=1,s0=30,wd=140,c='#c89ab0'):
    if not 0<=u<1: return
    q=cam.pr(V(p))[0]; r=random.Random(seed); [fx.blob([(x+math.cos(a)*s*1.5,y+math.sin(a)*s*.8) for a in np.linspace(0,5.4,8)],c,int(210*(1-u))) for x,y,s in[(q[0]+r.uniform(-1,1)*wd*(.5+u),q[1]-r.uniform(0,40)*u,r.uniform(.5,1.2)*s0*(.5+u)) for _ in range(n)]]
def hop(g,per=12,h=16):
    """he has no legs, so he bounces. (height, squash)"""
    u=(g%per)/per; y=4*u*(1-u)*h; return y,1+.16*math.sin(u*3.14)-.16*(u<.12 or u>.9)
def bub(fx,x,y,r): fx.poly(ell_(x,y,r+3,r+3),'#7fb0c8'); fx.poly(ell_(x,y,r,r),'#eafaff',170); fx.poly(ell_(x-r*.35,y-r*.35,r*.25,r*.18),'#ffffff')
CAMa=Cam((-30,104,640),(-20,144,-200),48)
@shot('u1',116)
def u1(f):
    """a delivery"""
    g=two(f); im=bg('u1',cworld,CAMa); m=Mod(); ty=keys(g,[(20,900),(58,0,'lin' if 0 else 'in')]) if g>=20 else 900; bx=150; bz=70; hit=g>=58; j=keys(g,[(58,0),(61,14,'out'),(65,0,'in')]) if hit else 0
    # he stands to attention with a cloth over his arm; the other one is asleep, sitting up
    hq=dict(Rh=(-26,90,18),Lh=(20,84,26),Rk='fist',Lk='fist',hd=(0,172,10),hea=(0,-2,0),crest=.1,face=dict(open=.9 if not 30<=g<33 else 0,look=(0,.1),brow=(-.1,.5)))
    if 44<=g<58: hq.update(hea=(24,-26,0),face=dict(open=1.,look=(.4,.7),brow=(.9,-.1)))
    if hit: u=keys(g,[(58,0),(61,1.2,'snap'),(68,1.,'io')]); hq.update(hea=(38,8,0),crest=.1+.9*u,face=dict(open=1.,es=1+.5*u,pup=.55,look=(.6,-.4),brow=(1.6*u,-.4)),hd=(-6*u,172+8*max(0,1.2-abs(u-1.2)*8)*0,8),bk=.3*u if g<84 else .05)
    heron(HE(hq,-150,20,6),m); br=math.sin(g*.13); o=seat(m,-30,40,-10,dict(face=dict(open=0,mouth='flat'),hea=(0,10+2*br,6),sw=2*br)); 
    if ty<880: R9=rot(18+ty*.02,0,ty*.06) if not hit else rot(18); boxk(m,(bx,ty+j,bz),R9,1.); im2=None
    im=show(im,m,CAMa,LO(lw=4.4)); fx=Fx(); nb=o['h'](6,14,34); q=CAMa.pr(nb)[0]; r_=(12+10*(.5+.5*br)) if g<58 or g>=90 else 0
    if r_>1: bub(fx,q[0]+r_*.8,q[1]+r_*.3,r_)
    if 58<=g<61: ploing(fx,q[0]+16,q[1]+8,20,7,5)
    if 24<=g<58: c=CAMa.pr(V(bx,ty+44,bz))[0]; [fx.ink(np.array([(c[0]+x,c[1]-a) for a in np.linspace(10,240,9)]),np.sin(np.linspace(.1,3.05,9))*7,'#f6ead2',190) for x in(-50,-10,34)]
    if hit: dustw(fx,CAMa,(bx,2,bz),(g-58)/18.,12,2,26,130)
    return gr(lay(im,fx),shake(f,58,10,8,2) if 58<=f<68 else (0,0))
CAMb=Cam((150,74,250),(150,30,60),40)
def bgb(k,c=((90,120,360),(130,120,-200),52),b=2.6,cam=None): return bg(k,lambda _:cv2.GaussianBlur(cworld(Cam(*c)),(0,0),b),cam or CAMb)
@shot('u2',92)
def u2(f):
    """there is something in it"""
    g=two(f); im=bgb('u2'); m=Mod(); sh_=[h for h in(16,22,46,51,56) if h<=g<h+5]; a=4*math.sin(g*2.6)*bool(sh_); y=6*bool(sh_)*abs(math.sin(g*1.3)); f_=boxk(m,(150,y,60),rot(10,0,a),1.5,0); im=show(im,m,CAMb,LO(lw=5.,ground=0.)); fx=Fx()
    # two eyes at the air holes; they blink one after the other
    for i,x in enumerate((-15,15)):
        q=CAMb.pr(f_(x,24,28))[0]; r=26
        if g>=30 and not(g>=80): 
            op=min(1,(g-30-i*5)/3.) if g>=30+i*5 else 0; bl=(62<=g<65) or (i==1 and 70<=g<73); lk=(-.6 if g<44 else .6 if g<58 else 0)
            if op>0 and not bl: fx.poly(ell_(q[0],q[1],r*.96,r*.96*op),'#fffdf4'); fx.poly(ell_(q[0]+lk*r*.3,q[1],r*.54,r*.6*op),'#1a1230'); fx.poly(ell_(q[0]+lk*r*.3-5,q[1]-6*op,5,5*op),'#ffffff')
    if g>=80: 
        for x in(-15,15): q=CAMb.pr(f_(x,24,28))[0]; glint(fx,q,26*(1-abs(g-83)/8.))
    if sh_: q=CAMb.pr(f_(0,44,20))[0]; ploing(fx,q[0],q[1],190,9,8)
    im=lay(im,fx); im=glow(im,*CAMb.pr(f_(0,24,28))[0],260,'#ffb060',.16*(g>=30)); return gr(im)
CAMc=Cam((150,96,300),(150,64,40),44)
def lean2(m,g,hq={},cq={}):
    """both of them bending over it"""
    heron(HE({**dict(root=(0,86,0),R=(0,26,0),hd=(20,120,74),hea=(20,22,0),Rh=(-26,60,34),Lh=(26,70,40),Rk='claw',Lk='claw',crest=.4,face=dict(open=1.,look=(.2,-.7),brow=(.6,.1))),**hq},70,-60,30),m); capy(CA({**dict(root=(0,50,0),R=(0,10,0),Rh=(-26,50,34),Lh=(26,50,34),hea=(0,20,0),towel=1,straw=1,face=dict(open=.42,look=(-.1,-.6))),**cq},234,-30,-24),m)
@shot('u3',112)
def u3(f):
    """oh"""
    g=two(f); im=bgb('u3',((150,150,420),(150,130,-200),50),2.2,CAMc); m=Mod(); op=keys(g,[(20,0),(30,1.08,'out'),(36,1.,'io')]) if g>=20 else 0; up=keys(g,[(44,0),(56,.55,'io'),(70,.55),(80,1.12,'out'),(88,1.,'io')]) if g>=44 else 0; st=g>=80
    bq=dict(face=dict(open=.42 if not(60<=g<64) else 0,look=(-.1,-.6)),hea=(0,20,0)); hq=dict(hea=(20,26,0),face=dict(open=1.,look=(.2,-.7),brow=(.6,.1),es=1.+.25*(g>=30))) if g<80 else dict(hea=(20,14,0),hd=(16,136,62),crest=.6,face=dict(open=1.,es=1.3,pup=1.25,look=(.2,-.5),brow=(1.3,.0)))
    lean2(m,g,hq,bq); m2=Mod(); f_=boxk(m2,(150,0,70),rot(4),1.25,op); im=show(im,m,CAMc,LO(lw=5.,ground=None)); c=CAMc.pr(V(150,30+44*up,66))[0]; R_=30*CAMc.F/235.
    fc=dict(look=(0,.9) if g<70 else (-.5,.6) if g<76 else (.5,.6)) if g<80 else dict(look=(-.3 if (g//10)%2 else .3,.6),mouth='smile',es=1.12,pup=1.15)
    if up>0: q=pup(im.copy(),c,R_,g,fc,-.16,1.*st,ln=.0,sq=1+.08*(up>1)) ; yb=int(CAMc.pr(f_(0,40,-25))[0][1]); im=q
    im=show(im,m2,CAMc,LO(lw=5.,ground=None)); im=glow(im,960,560,560,'#ffb060',.20*op); fx=Fx()
    if 80<=g<92: ploing(fx,c[0],c[1],R_*1.9+8*(g-80),12,9,'#fff0b8')
    if g>=88: [glint(fx,(c[0]+x,c[1]+y),34*max(0,math.sin((g-88+i*5)*.4))) for i,(x,y) in enumerate(((-230,-120),(240,-90),(190,-190)))]
    return gr(lay(im,fx))
@shot('u4',104)
def u4(f):
    """small, but hungry"""
    g=two(f); im=bgb('u2'); cam=CAMb; c=cam.pr(V(150,34,66))[0]; R_=27*cam.F/190.; t=keys(g,[(26,0),(34,.10,'io'),(40,.10),(64,1.,'in')]) if g>=26 else 0; sn=10<=g<26
    def bx(m): boxk(m,(150,0,60),rot(8),1.5,1.)
    if g<66:
        m=Mod(); bx(m); cl=layer(m,cam,LO(lw=5.)); fr=cl.copy(); fr[:int(cam.pr(V(150,58,100))[0][1])]=0
        im=over(im,suck(cl,c,t,1.6,800,2.0)) if t>0 else over(im,cl); fc=dict(look=(-.7 if (g//5)%2 else .7,-.3),mouth='wave') if sn else dict(look=(0,-.3)) if g<10 else dict(open=1.,mouth='open',es=1.1,look=(0,.0)); im=pup(im,c,R_,g,fc,-.14,.3,ln=.5+t); im=over(im,suck(fr,c,t,1.6,800,2.0) if t>0 else fr) if t<.12 else im
    else:
        gu=66<=g<74; u=(g-66)/8.; c2=(c[0],c[1]+keys(g,[(74,0),(82,60,'in'),(85,44,'out'),(90,60,'in')]) if g>=74 else c[1]); im=pup(im,c2,R_*(1.06),g,dict(open=0,mouth='wave') if gu else dict(froh=1,mouth='open' if 86<=g<92 else 'smile') if g>=80 else dict(es=1.2,look=(0,0),mouth='o'),-.14,1.*(g>=80),sq=1+(.14*math.sin(u*6.28) if gu else .10*(82<=g<85)*-1),shadow=cam.pr(V(150,0,66))[0][1]); fx=Fx()
        if 86<=g<104: v=(g-86)/18.; [fx.poly(ell_(c2[0]+(30+90*v)*s,c2[1]+R_*.2-60*v,(8+14*v),(8+14*v)),'#ffd890',int(230*(1-v))) for s in(.6,1.2)]; star(fx,c2[0]+20,c2[1]+R_*.22,30*(1-v),seed=2,n=7) if v<.4 else None
        im=lay(im,fx)
    return gr(im)
@shot('u5',132)
def u5(f):
    """page forty: animals"""
    g=two(f); cam=Cam((40,104,430),(46,96,-60),46); im=bg('u5',cworld,cam); m=Mod(); hx9=-70; sh=[h for h in(6,14) if h<=g<h+5]; bk=g>=26; pt=g>=66; tp=[h for h in(66,78,90) if h<=g<h+6]; j=(1-(g-tp[0])/6.) if tp else 0
    q=dict(Rh=(-12,92,30),Lh=(16,96,34) if not sh else (22,112,28),Rk='claw',Lk='pinch',hd=(0,164,18),hea=(0,22,0),crest=.2,face=dict(open=.8,look=(0,-.8),brow=(-.2,.6)))
    if bk: q.update(Rh=(6,104,46),Lh=(30,104,40),Rk='claw',Lk='claw',hea=(30,6,0),face=dict(open=.75,look=(.6,-.5),brow=(-.5,1.2)),hd=(0,170,12))
    if pt: q.update(Rh=(-10,96,30),Lh=(66+8*j,112+4*j,24),Lk='point',Lf=(1,.05,.1),Lp=(0,-1,0),hea=(40,0,0),hd=(4,172+4*j,16),bk=.7*(j>0)+.1,crest=.4+.4*j,face=dict(open=.8,look=(.8,-.4),brow=(-.8,1.3)))
    p=HE(q,hx9,20,16); o=heron(p,m)[1]; w=V(o['arm']['R'][2]); R9=rot(16)
    if not bk: pad(m,w+R9@V(9,10,3),R9@rot(0,-30,0)@rot(180),1)
    elif not pt:
        # he turns it round: a small dog, crossed out
        b=w+R9@V(12,14,8); R8=rot(38); m.box(b,R8,(17,21,1.2),1.,CARYD,'pad','b',None,0); m.box(b+R8@V(0,-.6,1.6),R8,(15,18.4,.5),.4,TOWW,'pad','p',None,0); m.box(b+R8@V(0,20,2.2),R8,(4.4,2.2,1.4),.8,CHR9,'pad','c',None,0); D=lambda x,y,z=2.6:b+R8@V(x,y-1,z)
        m.ell(D(0,-1),R8,(7,4.4,.8),PUPL,'dg','b',None,0); m.ell(D(8,5),R8,(3.8,3.6,.8),PUPL,'dg','h',None,0); [m.cone(D(x,-3),D(x,-9),1.2,1.1,PUPL,'dg',('l',x),None,0,1,.5) for x in(-5,-2,3,6)]; m.cone(D(-6,1),D(-11,7),1.1,.7,PUPL,'dg','t',None,0,1,.5); m.cone(D(6.4,8),D(5.4,3.4),1.6,1.,PUPL,'dg','e',None,0,1,.5); [m.cone(D(-11*s,-11,4),D(11*s,11,4),1.5,1.5,BRSR,'dx',s,None,0,1,.4) for s in(-1,1)]
    else: pad(m,w+R9@V(9,10,3),R9@rot(0,-30,0)@rot(180),1)
    capy(CA(dict(face=dict(open=.42 if not 50<=g<53 else 0,look=(-.4,-.2) if g<66 else (0,.0)),hea=(-20 if g<100 else 0,4,0),sw=2*math.sin(g*.2)),206,-30,-14),m); im=show(im,m,cam,LO(lw=4.6))
    # he looks where the finger points; there is nothing there; he looks back
    lk=(-.5,.7) if g<44 else (-.6,.4) if g<68 else (.9,.1) if g<84 else (-.6,.6) if g<96 else (-.5,.7); y=0; sq=1
    if g<26: y,sq=hop(g,9,7)
    im=pupw(im,cam,(92,y,70),21,g=g,face=dict(look=lk,mouth='smile' if g<32 or g>=100 else 'wave',froh=0,sad=.55 if 96<=g<104 else 0,es=1.1 if g>=100 else 1.,pup=1.2 if g>=100 else 1.),tilt=.16 if 68<=g<84 else -.12,wag=1. if g<30 or g>=104 else 0,sq=sq); fx=Fx()
    if 26<=g<34: c=cam.pr(w)[0]; ploing(fx,c[0]+30,c[1]-40,120+8*(g-26),8,8)
    return gr(lay(im,fx))
CAMe=Cam((60,96,410),(60,88,-60),44)
@shot('u6',140)
def u6(f):
    """shoo"""
    g=two(f); im=bg('u6',cworld,CAMe); PX=130; R_=22+5*E_('io',(g-40)/10.)+(6*E_('io',(g-94)/10.) if g>=94 else 0) if g>=40 else 22; cp=CAMe.pr(V(PX,R_*1.25,70))[0]; hx9=-74; second=62<=g<100; t=0
    # push, push - gone. another one. gone
    if g<62: ps=[h for h in(6,18) if h<=g<h+10]; u=math.sin((g-ps[0])/10.*3.14) if ps else 0; t=keys(g,[(30,0),(50,1,'in')]) if g>=30 else 0; has=g<50; pull=keys(g,[(28,0),(38,1,'io')]) if g>=28 else 0
    elif second: u=0; pull=1; t=keys(g,[(82,0),(96,1,'in')]) if g>=82 else 0; has=72<=g<96
    else: u=0; pull=0; has=0
    fo=V(PX-34+10*u-hx9 if g<62 else PX-40-hx9,14,56); em=(50<=g<62) or g>=96
    q=dict(Rh=(8+14*u,100,36),Lh=(34+16*u,78,46),Rk='fist',Lk='fist',Rf=(.7,-.4,.4),Lf=(.7,-.6,.4),R=(26,14+8*u,0),hd=(16+10*u,162,34),hea=(20,10,0),crest=.4,face=dict(open=.9,look=(.6,-.6),brow=(-.6,1.1)))
    if g>=30 and has: q.update(R=(26,-6,0),hea=(20,6,0),hd=(4,166,18),crest=1.,bk=.6,face=dict(open=1.,es=1.4,pup=.6,look=(.6,-.6),brow=(1.6,-.4)))
    if em: q.update(R=(16,0,0),hd=(0,170,14),hea=(10,24 if g<60 or g>=104 else 0,0),Rh=(4,96,40),Lh=(34,86,42),face=dict(open=1.,es=1.2,look=(.1,-.8),brow=(1.2,-.2)) if g<60 or 100<=g<112 else dict(open=.6,look=(0,-.6),brow=(-.4,.8)),bk=.2,crest=.6)
    if g>=116: q.update(Rh=(-30,74,12),Lh=(30,74,12),Rk='relax',Lk='relax',Rf=None,Lf=None,hd=(-4,150,26),hea=(keys(g,[(116,0),(126,-34,'io')]),18,0),face=dict(open=.45,look=(-.4,-.2),brow=(.2,-.3)),bk=0)
    if 62<=g<72: q.update(R=(-20,0,0),Rh=(-44,96,10),Lh=(6,86,30),hea=(-30,0,0),face=dict(open=.7,look=(-.6,0),brow=(-.6,1.2)),Rk='fist')
    m=Mod(); o=heron(HE(q,hx9,20,0),m)[1]; capy(CA(dict(face=dict(open=.42 if not 104<=g<108 else 0,look=(-.5,0)),hea=(-24,0,0),sw=2*math.sin(g*.2)),240,-60,-16),m); im=show(im,m,CAMe,LO(lw=4.6))
    if has or t>0 and t<1:
        a,b=V(o['arm']['R'][2]),V(o['arm']['L'][2]); foot=V(hx9,0,0)+fo; 
        def br(m): u9=nz(b-a); broom(m,a-u9*26,lerpv(b+nz(foot-b)*30,foot,1) if 1 else foot)
        mm=Mod(); br(mm); cl=layer(mm,CAMe,LO(lw=4.6)); im=over(im,suck(cl,cp,t,1.4,700,1.6) if t>0 else cl)
    fc=dict(look=(-.7,.2),mouth='smile',froh=1 if u>.4 else 0) if g<28 else dict(look=(-.6,.1),mouth='open',es=1.1) if g<50 or 80<=g<96 else dict(open=0,mouth='wave') if g<56 or 96<=g<102 else dict(froh=1,mouth='open',tongue=1) if g<66 or g>=104 else dict(look=(-.8,.3),es=1.1)
    im=pupw(im,CAMe,(PX+8*u,0,70),R_,g=g,face=fc,tilt=-.12,wag=1. if not(30<=g<50 or 80<=g<96) else .2,ln=.6+1.2*(0<t<1),sq=1+.12*math.sin((g-50)*.8)*(50<=g<58)+.12*math.sin((g-96)*.8)*(96<=g<104)); fx=Fx()
    if 50<=g<56 or 96<=g<102: ploing(fx,cp[0],cp[1],R_*4.4,9,8)
    return gr(lay(im,fx))
def lerpv(a,b,t): return V(a)*(1-t)+V(b)*t
CAMf=Cam((-60,96,420),(-10,100,-200),52)
def moonlit(im,k): return np.clip(im.astype(np.float32)*np.array([1-.32*k,1-.30*k,1-.16*k],np.float32),0,255).astype(np.uint8)
@shot('u7',196)
def u7(f):
    """fetch"""
    g=two(f); im=bg('u7',lambda c:cworld(c,bld=0),CAMf) if 0 else bg('u7',lambda c:cworld(Cam((-1500,96,420),(-1450,100,-200),52),bld=0),CAMf); cam=CAMf; m=Mod(); th=22; mz=(1330,190); gone_=g>=84
    # the moon was up there all the time
    if g<74: im=moon9(im,*mz,74,dict(look=(-.3,-.5),open=1. if not 40<=g<43 else 0)) 
    elif g<84: u=(g-74)/10.; im=moon9(im,mz[0]-60*u*u,mz[1]+430*u*u,74*(1-.75*u),dict(look=(0,-.8),mouth='o'))
    if g>=78: im=moonlit(im,E_('io',(g-78)/12.))
    w=keys(g,[(6,0),(16,1,'io'),(20,1.15),(24,-.6,'snap'),(36,0,'io')]) if g>=6 else 0; hd=(-24,54,26)
    pc=dict(straw=1,sw=2*math.sin(g*.2),Rh=lp((-26,54,26),(-50,104,-10),max(0,w)) if w>=0 else lp((-26,54,26),(6,76,52),-w/.6),Rk='fist' if g<22 else 'relax',Lh=(28,46,20) if g<174 else lp((28,46,20),(40,46,40),E_('io',(g-174)/10.)),Lk='relax' if g<174 else 'open',R=(20 if g<130 else 0,0,-6*max(0,w)),hea=(26 if g<150 else 10,0 if g<150 else 14,0),face=dict(open=.42 if not(60<=g<64 or 112<=g<116) else 0,look=(.5,.2) if g<150 else (.3,-.6)))
    o=capy(CA(pc,-150,40,16),m)[1]; h=V(o['arm']['R'][2])
    if 3<=g<th: sponge(m,h+V(0,6,4),rot(20,0,10),.9)
    im=show(im,m,cam,LO(lw=4.8)); fx=Fx()
    # sponge and dog towards the horizon
    P=lambda u:V(-130+420*u,0,60-2300*u); 
    if th<=g<58: u=(g-th)/36.; p=P(u)+V(0,90+170*math.sin(u*3.14)*1.2-90*u,0); q,_,z=cam.pr(p); s=16*cam.F/float(z); a=g*.9; B=[(q[0]+math.cos(a+b)*s*l,q[1]+math.sin(a+b)*s*l) for b,l in((.5,1.1),(2.64,1.1),(3.64,1.1),(5.78,1.1))]; fx.poly([(q[0]+(x-q[0])*1.22,q[1]+(y-q[1])*1.22) for x,y in B],INK9); fx.poly(B,'#f2c24a'); im=lay(im,fx); fx=Fx()
    if g<26: y,sq=hop(g,8,10) if g>=8 else (0,1); im=pupw(im,cam,(-60,y,70),25,g=g,face=dict(look=(-.7,.4+.4*(w>.3)),mouth='open',tongue=1),tilt=-.12,wag=1.,sq=sq)
    elif g<74: u=E_('in' if 0 else 'io',(g-26)/48.); y,sq=hop(g,6,26); im=pupw(im,cam,P(u)+V(70*(1-u),y,0),25,g=g,face=dict(open=0,look=(0,0),mouth='none'),tilt=.1*math.sin(g),sq=sq,ln=.6); q=cam.pr(P(u))[0]; k=1-u; [fx.poly(ell_(q[0]+(i*17%50-25)*k*2,q[1]-6*k*i,(16-3*i)*k+1,(12-2*i)*k+1),'#c89ab0',150) for i in range(4)]
    # it takes a moment. then it's dark, and he has brought something
    if 84<=g<118: fx.ink(np.array([(60,40),(60,40.1)]),1,'#ffffff') if 0 else None
    if g>=112:
        u=keys(g,[(112,0),(146,1,'io')]); y,sq=hop(g,9,18*(1-.4*u)) if g<148 else (0,1); p=lerpv((420,0,-1500),(20,0,70),u); q,_,z=cam.pr(p+V(0,40+y,0)); s=cam.F/float(z); pull=-1; mr=96*s; dr=g>=148; my=cam.pr(V(p[0],0,p[2]))[0][1]; mx=q[0]+(40*s+mr*.92); by=my-mr if not dr else my-mr+keys(g,[(148,-24),(154,0,'in'),(157,-8,'out'),(160,0,'in')])
        fx2=Fx(); fx2.poly(ell_(mx,my,mr*.95,mr*.16),'#1c1840',130); im=lay(im,fx2); im=glow(im,mx,by,mr*2.2,'#fff0d0',.34); im=moon9(im,mx,by,mr,dict(look=(-.6,-.6) if g<166 else (-.5,.3),mouth='wave' if g<166 else 'o',open=1. if not 168<=g<171 else 0),0); im=pup(im,q,30*s,g,dict(look=(.2,.2),mouth='open') if not dr else dict(look=(-.7,.5),mouth='open',tongue=1,froh=1 if g>=176 else 0),.10,.4 if not dr else 1.,sq=sq,ln=.4,shadow=my)
        if 154<=g<166: fx=Fx(); dustw(fx,cam,(110,2,70),(g-154)/12.,10,3,26,170)
    return gr(lay(im,fx),shake(f,154,10,8,2) if 154<=f<164 else (0,0))
@shot('u8',72)
def u8(f):
    """two opinions"""
    g=two(f); cam=Cam((0,124,250),(0,112,0),46); im=moonlit(bgb('u8',((-60,140,360),(-40,140,-200),52),2.4,cam),1); m=Mod(); u=keys(g,[(4,0),(9,1.2,'snap'),(16,1.,'io')]) if g>=4 else 0
    heron(HE(dict(hd=(-4*u,170+6*u,8),hea=(18,4,0),bk=.9*u,crest=.2+1.*u,Rh=(-34,96,16),Lh=lp((34,96,16),(18,186,10),keys(g,[(36,0),(44,1,'io')]) if g>=36 else 0),Rk='open',Lk='open',Rf=(-.4,.8,.3),Lf=(.4,.8,.3) if g<36 else (-.6,.6,.2),face=dict(open=1.,es=1+.7*u,pup=.45,look=(.5,-.6),brow=(2.*u,-.5))),-54,0,6),m); nd=[h for h in(30,40) if h<=g<h+8]
    capy(CA(dict(hea=(6,10*math.sin((g-nd[0])/8.*3.14) if nd else 0,0),Lh=(40,46,16),face=dict(open=.42 if not 20<=g<23 else 0,look=(.2,-.5)),sw=2*math.sin(g*.2)),52,20,-6),m); im=show(im,m,cam,LO(lw=5.2,ground=None,pal=tint(PALW,(.80,.80,1.02),(.66,.68,1.0)))); im=glow(im,1750,1000,700,'#fff0d0',.30); return gr(im)
def swirl9(fx,c,g,n,r0,r1,s0,seed=1,turn=2.4,sp=.045,cols=('#7fb0c8','#eafaff')):
    """bubbles and drops, all going the same way in the end"""
    r=random.Random(seed)
    for i in range(n):
        u=(g*sp+r.random())%1; a=r.uniform(0,6.283)+turn*u*u*2; d=r0+(r1-r0)*(1-u)**1.5; s=s0*r.uniform(.4,1.2)*(1-u*.75)*min(1,(1-abs(2*u-1))*4+.2); x,y=c[0]+math.cos(a)*d,c[1]+math.sin(a)*d*.8; fx.poly(ell_(x,y,s+3,s+3,13),cols[0]); fx.poly(ell_(x,y,s,s,13),cols[1]); fx.poly(ell_(x-s*.3,y-s*.34,s*.26,s*.18,9),'#ffffff')
def tub9(m,o,k=1.,tag='tub'): o=V(o); m.cone(o,o+V(0,34,0)*k,50*k,56*k,BRSB,tag,'b',None,0,cap=2.4*k,mat2=BRSB); [m.cone(o+V(0,y,0)*k,o+V(0,y+4,0)*k,(51+y*.18)*k,(51.6+y*.18)*k,CHR9,tag,('r',y),None,0,cap=1.2*k) for y in(5,24)]
CAMh=Cam((20,116,350),(26,84,20),46)
@shot('u9',132)
def u9(f):
    """bath day"""
    g=two(f); im=moonlit(bg('u9',lambda _:cv2.GaussianBlur(cworld(Cam((80,130,420),(80,120,-200),52)),(0,0),1.6),CAMh),.5); m=Mod(); shk=84<=g<112; R_=33; px=60; ap=0; cc=V(px,54,40); wet=g<84; sc=math.sin(g*.8)
    pc=dict(Rh=(-20,60,34),Lh=(44+8*sc,92+10*sc,30) if g<84 else (30,54,22),Lk='fist',Rk='fist',straw=1,sw=2*sc,face=dict(open=.42 if not shk else 0,look=(.5,0)),hea=(24,0,0) if g<84 else (-10,0,-6),R=(16,6,0)); o=capy(CA(pc,-46,10,24),m)[1]; w=V(o['arm']['L'][2]); c=CAMh.pr(cc)[0]
    if g<84: m3=Mod(); m3.box(w+V(12,6,8),rot(24,0,-30+10*sc),(6,15,8),2,CARYD,'bs','b',None,0); [m3.cone(w+V(18+(i%2)*2,-4+i*4,8),w+V(27,-8+i*4,8),2.6,3.2,TOWW,'bs',i,None,0) for i in range(5)]
    tub9(m,(px,0,40)); im=show(im,m,CAMh,LO(lw=4.8)); rs=R_*CAMh.F/float(CAMh.pr(cc)[2]); m2=Mod(); tub9(m2,(px,0,40)); fr=layer(m2,CAMh,LO(lw=4.8)); fr[:int(CAMh.pr(V(px,34,96))[0][1])]=0; mk=Fx(); q=CAMh.pr(V(px,34,40))[0]; ex=56*CAMh.F/330.; mk.poly([(q[0]-ex*1.2,q[1])]+[(q[0]+math.cos(a)*ex*1.0,q[1]+math.sin(a)*ex*.27) for a in np.linspace(math.pi,0,24)]+[(q[0]+ex*1.2,q[1]),(q[0]+ex*1.2,H),(q[0]-ex*1.2,H)],'#ffffff'); fr2=(layer(m2,CAMh,LO(lw=4.8)).astype(np.uint16)*mk.a[...,3:4]//255).astype(np.uint8)
    fc=dict(froh=1,mouth='open',tongue=1) if g<40 else dict(look=(-.5,.3),mouth='smile') if g<60 else dict(froh=1,mouth='open') if g<84 else dict(open=0,mouth='wave') if shk else dict(froh=1,mouth='open',tongue=1); tw=.6*math.sin(g*2.2)*shk; im=pup(im,(c[0]+14*math.sin(g*2.2)*shk,c[1]),rs,g,fc,-.10+tw,1.,ln=.8,sq=1+.05*math.sin(g*.5)); im=over(im,fr2); fx=Fx()
    if g<84: swirl9(fx,c,g,46,rs*.7,560,26,3); im=lay(im,fx); im=over(im,suck(layer(m3,CAMh,LO(lw=4.8)),c,.16+.05*sc,1.2,600,2.0)); fx=Fx()
    # a hat of foam, until it goes the way of everything else
    if g<84: u=(g%28)/28.; hh=[(c[0]+x*rs*(1-u*.8),c[1]-rs*(1.0-.5*u)+y*rs,z*rs*(1-u)) for x,y,z in((-.5,.1,.32),(0,-.12,.40),(.45,.08,.30),(.1,-.44,.24))]; puffs(fx,hh) if u<.86 else None
    if shk: r=random.Random(5); [bub(fx,c[0]+math.cos(a)*(80+v*((g-84)%14)*7),c[1]+math.sin(a)*(60+v*((g-84)%14)*6)+((g-84)%14)**2*.6,s) for a,v,s in[(r.uniform(0,6.28),r.uniform(.5,1.4),r.uniform(8,26)) for _ in range(40)]]
    im=lay(im,fx)
    if g>=100:
        # the heron has been told it was his turn to hold the towel
        m=Mod(); x9=keys(g,[(100,420),(108,158,'out')]) if g<108 else 158; bl=118<=g<122; heron(HE(dict(hd=(0,166,12),hea=(-26,0,0),Rh=(-20,96,30),Lh=(20,96,30),Rk='fist',Lk='fist',bk=0,crest=0,face=dict(open=.5 if not bl else 0,look=(-.5,-.1),brow=(-.6,.9))),x9,60,-10),m); im=show(im,m,CAMh,LO(lw=4.8)); fx=Fx(); r=random.Random(8); L=[]
        for y,wd,n in((186,12,4),(150,10,3),(122,16,5),(100,24,6),(78,22,5)):
            for i in range(n): p=CAMh.pr(V(x9+(i/(n-1.)*2-1)*wd,y+r.uniform(-5,5),88))[0]; L.append((p[0],p[1]+2*math.sin(g*.2+i),r.uniform(24,42)))
        puffs(fx,L); im=lay(im,fx)
        if g>=122: fx=Fx(); p=CAMh.pr(V(x9-34,150,90))[0]; bub(fx,p[0]-(g-122)*3,p[1]-(g-122)*5,15); im=lay(im,fx)
    return gr(im,((f//2%2*2-1)*3*shk,0))
CAMi=Cam((120,104,330),(-40,104,-200),50)
JP=(-205,89,-178)
def jarin(im,cam,p,k=1.,g=0,fcg={},fcs=0.,near=0.,R=None):
    """the tips so far: a star, and a small boo"""
    p=V(p); m=Mod(); jar(m,p,k,3); im=show(im,m,cam,LO(lw=4.4,ground=None)); m=Mod(); sh_=.7*math.sin(g*2.6)*fcs*k
    starp(m,p+V(-5.4+2.6*near+sh_,10,11)*k,rot(0,0,6-8*near),.40*k); ghost(m,p+V(5.6-2.6*near-sh_,4,11.5)*k,rot(-8*near),.105*k,g,{**dict(open=1.,es=1.3,look=(0,0),mo=2),**fcg},WHT,(-40,46+20*near,16),(40,46,16),lab=0); im=show(im,m,cam,LO(lw=3.2,ground=None,pal=PALW)); q=cam.pr(p+V(0,14,0)*k)[0]; return glow(im,q[0],q[1],60*k*cam.F/max(40,float(cam.pr(p)[2]))+20,'#fff0b0',.20)
@shot('u10',96)
def u10(f):
    """bigger. and there's something up there"""
    g=two(f); im=moonlit(bg('u10',cworld,CAMi),.3); im=jarin(im,CAMi,JP,1.9,g); q=CAMi.pr(V(JP)+V(0,28,0))[0]; fx=Fx(); [glint(fx,(q[0]+x,q[1]+y),30*max(0,math.sin(g*.25+i*2))) for i,(x,y) in enumerate(((-36,-30),(38,-18),(6,-54)))]; im=lay(im,fx)
    y,sq=hop(g,14,12) if g<28 else (0,1); see=g>=40; R_=44; dr=g>=60
    fc=dict(froh=1,mouth='smile') if g<28 else dict(look=(.7,.1),mouth='smile') if g<40 else dict(look=(-.95,.6),mouth='o',es=1.12,pup=1.25) if g<60 else dict(look=(-.95,.6),mouth='open',tongue=1,es=1.12,pup=1.35)
    im=pupw(im,CAMi,(86,y,60),R_,g=g,ln=.55,face=fc,tilt=-.14,wag=1. if g<28 or dr else 0,sq=sq*(1+.05*math.sin(g*.6)*dr)); fx=Fx(); c=CAMi.pr(V(86,55,60))[0]
    if 40<=g<50: ploing(fx,c[0],c[1],330+10*(g-40),12,9)
    if dr: t=((g-60)%18)/18.; fx.poly(ell_(c[0]-14,c[1]+80+200*t*t,7,12),'#7fb0c8'); fx.poly(ell_(c[0]-14,c[1]+80+200*t*t,4.6,9),'#d8f4ff')
    return gr(lay(im,fx))
@shot('u11',84)
def u11(f):
    """two who'd like to stay in the jar"""
    g=two(f); im=moonlit(bg('u11',jarbg,CAMJ),.3); up=keys(g,[(8,0),(26,1,'io')]) if g>=8 else 0; near=E_('snap',(g-40)/5.) if g>=40 else 0
    if up>0: im=pup(im,(1340,1010-560*up),300,g,dict(look=(-.8,-.5),mouth='open',tongue=1,es=1.1,pup=1.2) if g<64 else dict(look=(-.8,-.5),froh=1,mouth='open',tongue=1),-.1,.8,ln=.8)
    im=sill9(im); im=jarin(im,CAMJ,(-20,2,0),1.55,g,dict(open=1.,es=1.3,look=(0,0)) if g<30 else dict(open=1.,es=1.5,look=(.7,.4),mo=1,mw=5,mh=7),1. if g>=30 else 0,near); fx=Fx()
    if 40<=g<50: q=CAMJ.pr(V(-20,20,16))[0]; ploing(fx,q[0],q[1],150+10*(g-40),10,8)
    if g>=48: r=random.Random(2); [fx.poly(ell_(q0[0]+x,q0[1]-30+((g*3+i*20)%50),4,8),'#d8f4ff') for q0 in[CAMJ.pr(V(-20,30,16))[0]] for i,x in enumerate((-44,46))]
    return gr(lay(im,fx))
@shot('u12',88)
def u12(f):
    """no. that's not for you"""
    g=two(f); cam=Cam((-60,120,300),(-50,112,-40),46); im=moonlit(bg('u12',lambda _:cv2.GaussianBlur(cworld(Cam((-140,130,360),(-140,130,-200),52)),(0,0),2.2),cam),.3); m=Mod(); u=keys(g,[(0,-130),(9,0,'out')]) if g<9 else 0; no=[h for h in(24,32,40) if h<=g<h+6]; a=math.sin((g-no[0])/6.*3.14)*14 if no else 0; run=g>=66
    q=dict(R=(14,0,0),Rh=(-8,96,34),Rk='claw',Rf=(.7,.3,.3),Lh=(40,136+a*.6,34) if 16<=g<60 else (12,92,36),Lk='point' if 16<=g<60 else 'claw',Lf=(-.1*a*.1,1,.2) if 16<=g<60 else (-.7,.3,.3),hd=(0,172,12),hea=(36,2,0),crest=.6,bk=.5 if no else .05,face=dict(open=.8,look=(.7,-.2),brow=(-.7,1.2)) if g<56 else dict(open=1.,es=1.35,pup=.55,look=(.7,0),brow=(1.8,-.5)))
    if run: q.update(root=(0,80,0),R=(-60,0,0),hd=(-6,164,0),hea=(20,0,0))
    o=heron(HE(q,-112+u,0,0),m)[1]; jp=V(o['f'](0,-4,30)); im=show(im,m,cam,LO(lw=5.2)); im=jarin(im,cam,jp,1.1,g,dict(open=1.,es=1.5,look=(.7,0),mo=1),1.,1.)
    m=Mod(); hand(m,V(o['arm']['R'][2]),nz(V(.8,.2,.5)),(0,0,-1),1,'claw','hj',FEAW,FEAW,1.24); im=show(im,m,cam,LO(lw=5.2,ground=None))
    y,sq=hop(g,10,16) if g>=20 else (0,1); fc=dict(look=(-.8,.3),mouth='smile',es=1.1) if g<24 else dict(look=(-.8,.5),mouth='smile',froh=0) if g<46 else dict(froh=1,mouth='open',tongue=1); g0=1+.35*E_('io',(g-44)/20.) if g>=44 else 1
    im=pupw(im,cam,(56,y,40),42*g0,g=g,face=fc,tilt=-.1,wag=.3 if g<24 else 1.,sq=sq); return gr(im)
CAMg=Cam((-20,116,640),(-20,136,-200),52)
def nosign(c,b=1): return cworld(c,bld=b,sg=0)
def signl(im,cam,c=None,t=0.,on=1,**k):
    S9=cached('cwsign%d'%on,lambda:cw_sign(on)); k9='cw_sg%d%s'%(on,(tuple(cam.p),))
    if k9 not in _bg: _bg[k9]=glass(lambda d:(hang(d,cam,'cwsign%d'%on,S9,(-560,520,-150),(235,0,0),(0,-520,0)),d)[1])
    l=_bg[k9]; return over(im,l if t<=0 else suck(l,c,t,**k))
def bldl(im,cam,c=None,t=0.,T=(0,0,0),Rb=None,key=1,**k):
    """the whole wash as a sheet of glass, to be pulled"""
    k9='cw_bl'+str(tuple(cam.p))+str(T)+str(None if Rb is None else np.round(Rb,2).tolist())
    if k9 not in _bg or not key: _bg[k9]=glass(lambda d:(cbuild(d,cam,T,Rb,1,420,0,0),d)[1])
    l=_bg[k9]; return over(im,l if t<=0 else suck(l,c,t,**k))
def runner(m,g,x,z,yw,k=0,jarh=1):
    """at a run, with somebody else's savings"""
    a=g*.95; s,c=math.sin(a),math.cos(a); o=heron(HE(dict(root=(0,84+5*abs(c),0),R=(0,22,0),hd=(2*s,150+5*abs(c),58),hea=(0,-4,0),Ra=(-9,12+34*max(0,c),42*s-6),La=(9,12+34*max(0,-c),-42*s-6),Rft=(-4,30*max(0,-s),0),Lft=(4,30*max(0,s),0),Rh=(-8,104,34),Lh=(12,100,36),Rk='claw',Lk='claw',Rf=(.7,.2,.3),Lf=(-.7,.2,.3),bk=.8,crest=1.1,face=dict(open=1.,es=1.45,pup=.5,look=(0,0),brow=(1.8,-.5))),x,z,yw),m)[1]; return o
@shot('u13',150)
def u13(f):
    """he thinks it's a game"""
    g=f; h=two(f); im=moonlit(bg('u13',nosign,CAMg),.3); im=signl(im,CAMg); m=Mod(); L=g<72; X=keys(g,[(0,-560),(64,640,'lin' if 0 else 'io')]) if L else keys(g,[(78,620),(146,-560,'io')]); X=(-560+1240*(g/66.)) if L else (640-1240*((g-78)/68.)); px=X-260 if L else X+300; R_=58 if L else 76; seat(m,-40,-60,4,dict(sw=0 if 1 else 0,face=dict(open=.42 if not 84<=h<88 else 0,look=(max(-1,min(1,(X+40)/300.)),0)),hea=(max(-40,min(40,(X+40)/9.)),0,0)))
    if -620<X<700: o=runner(m,h,X,40 if L else 70,78 if L else -78)
    if L: bucket(m,(230,0,60)) if px<120 else None
    else: (cone9(m,(70,0,70),np.eye(3),1.3) if px>200 else None,)
    im=show(im,m,CAMg,LO(lw=4.4))
    if -620<X<700: im=jarin(im,CAMg,V(o['f'](0,-2,30)),1.,h,dict(open=1.,es=1.5,mo=1),1.,1.)
    y,sq=hop(g,16,54); 
    if -800<px<900:
        c=CAMg.pr(V(px,R_*1.25+y,60))[0]
        for x0,fn in(((230,lambda m:bucket(m,(230,0,60))),) if L else ((70,lambda m:cone9(m,(70,0,70),np.eye(3),1.3)),)):
            t=max(0,min(1,(((px+110-x0) if L else (x0-px+90))+0)/150.)); im=gone(im,CAMg,fn,c,t,1.5,700,None,1.6) if 0<t<1 else im
        im=pupw(im,CAMg,(px,y,60),R_,g=h,face=dict(look=(.8 if L else -.8,.1),mouth='open',tongue=1),tilt=(-.2 if L else .2),wag=.8,sq=sq); fx=Fx(); 
        if (g%16)<9 and g>4: dustw(fx,CAMg,(px-(30 if L else -30),2,60),(g%16)/9.,8,g//16,30,110); 
        im=lay(im,fx)
    return gr(im,(0,0 if (g%16)>4 or not(-600<px<600) else 5-(g%16)))
CAMk=Cam((-90,118,440),(-118,136,-100),56)
@shot('u14',134)
def u14(f):
    """holding on"""
    g=two(f); im=moonlit(bg('u14',nosign,CAMk),.3); px=84; R_=70+12*E_('io',g/134.); c=CAMk.pr(V(px,R_*1.25,60))[0]; tg=[h for h in(30,56,82,104) if h<=g<h+10]; pk=math.sin((g-tg[0])/10.*3.14) if tg else 0; rh=abs(c[0]-CAMk.pr(V(-446,150,-60))[0][0]); t=(2.5*rh/1700.+.02+.10*g/134.+.16*pk)/3.5; sb=.33+.07*g/134.+.05*pk
    im=bldl(moonlit(bg('u14b',lambda c_:cworld(c_,bld=0),CAMk),.3),CAMk,c,.045+.03*pk,sw=.5,Rm=1500.,lag=1.2) if 0 else im; im=signl(im,CAMk,c,sb,sw=.5,Rm=1700.,lag=1.6)
    m=Mod()
    # flat out in the air, one hand on the pole, one round the jar
    fl=6*math.sin(g*.9); o_=V(-372,122,-60); 
    def he(m): return heron(dict(HE0,root=tuple(o_),R=(0,0,-78+fl*.4),hd=(-438,196+fl*.4,-40),hea=(24,10,0),Rh=(-436,150,-66),Lh=(-444,118,-66),Rk='fist',Lk='fist',Rf=(-.4,.8,.2),Lf=(-.4,.8,.2),Ra=(-296,136+fl,-60),La=(-300,104-fl,-50),Rkn=(.2,1,.3),Lkn=(.2,1,.3),Rft=(90,0,0),Lft=(90,0,0),bk=.9,crest=1.1,face=dict(open=1.,es=1.5,pup=.5,look=(.7,-.3),brow=(1.8,-.6))),m)[1]
    mm=Mod(); he(mm); cl=layer(mm,CAMk,LO(lw=4.4)); im=over(im,suck(cl,c,t,.5,1700,2.5))
    fc=dict(froh=1,mouth='open',tongue=1) if pk>.2 or g<24 else dict(look=(-.9,.2),mouth='open',es=1.1); im=pupw(im,CAMk,(px,0,60),R_,g=g,face=fc,tilt=-.08,wag=.5+.7*(pk>0),sq=1+.06*pk,ln=1+.5*pk); fx=Fx(); r=random.Random(4)
    for i in range(16):                                    # small stuff that's already given up
        u=(g*.03+r.random())%1; y=r.uniform(-260,240); x0=-900; p=(c[0]+(x0)*(1-u)**1.0,c[1]+y*(1-u)); s=r.uniform(5,13)*(1-u*.6); fx.blob([(p[0]+math.cos(a+g*.4+i)*s*k,p[1]+math.sin(a+g*.4+i)*s*k) for a,k in((0,1),(1.2,.7),(2.4,1.1),(3.8,.8),(5,1))],('#9a5f7c','#c89ab0','#7a4a72')[i%3])
    for i in range(7): u=(g*.05+i/7.)%1; y=(-230+77*i)*(1-u); fx.ink(np.array([(c[0]-880*(1-u)+q*170*(1-u*.7),c[1]+y*(1-q*.18)) for q in np.linspace(0,1,9)]),np.sin(np.linspace(.1,3.05,9))*6*(1-u*.5),'#f6ead2',150)
    return gr(lay(im,fx),(int(4*pk),0))
CAMQ=Cam((6,96,236),(4,84,0),42)
@shot('u15',120)
def u15(f):
    """not the noodles"""
    g=two(f); im=moonlit(bg('u15',lambda _:cv2.GaussianBlur(cworld(Cam((60,110,340),(60,120,-200),52)),(0,0),2.4),CAMQ),.3); m=Mod(); p=[h for h in(28,44,60) if h<=g<h+8]; j=math.sin((g-p[0])/8.*3.14) if p else 0; win=g>=80; wv=lambda k,a=1:a*math.sin(g*.9+k)
    q={**SIT,'towel':0,'straw':0,'Rh':(-16+4*j,52,34),'Lh':(20+10*j*(not win),52,36) if not win else (18,56,34),'Rk':'claw','Lk':'claw' if not win else 'relax','Rf':(.8,.1,.5),'Lf':(-.8,.1,.5),'Rp':(0,0,-1),'Lp':(0,0,-1),'R':(0,0,-7*j if not win else 0),'hea':(12*j if not win else 0,2,-6*j*(not win)),'face':dict(open=.42 if not 14<=g<17 and not 96<=g<100 else 0,look=(.9,.1) if g<80 else (0,0),bend=.12*((g//5)%2)*(g>=84))}
    bucket(m,(0,0,0)); o=capy(CA(q,0,0,-4),m)[1]; h=o['f']; r=o['h']; cupn(m,V(o['arm']['R'][2])+V(6,0,8),1.3,'c2',BRSR); mo=r(4,8,36)
    # his towel points the way; so does supper
    m.chain([h(math.sin(a)*22,33+2*math.cos(a),2+math.cos(a)*21) for a in np.linspace(-2.6,2.6,15)],[5.4]*15,TOWL,'twx','r',None,0); [m.chain([h(8+s*4,32,18)]+[tuple(V(h(20+t*(54+8*s),33+s*5+wv(t*6+s,4*t),16-t*10))) for t in np.linspace(0,1,8)],[5.2]*9,TOWL,'twx',s,None,0) for s in(-1,1)]
    if g<84:
        E=V(270,120+wv(0,6),10); C0=V(o['arm']['R'][2])+V(6,16,8)
        for i in range(4):
            a0=mo if i<2 else C0+V(i*2-5,0,0); sl=(1-j*.5); m.chain([tuple(a0*(1-t)+E*t+V(0,(10*math.sin(t*3.1)*sl*(1 if i%2 else -1)+wv(t*7+i*2,5*t)),0)) for t in np.linspace(0,1,16)],[1.8]*16,STAR9,'nu',i,None,0)
    elif g<96: u=(g-84)/12.; [m.chain([tuple(mo+V((1-u)*t*170,-math.sin(t*3)*14+wv(t*9+i,16*(1-u)*t),4)) for t in np.linspace(0,1,14)],[1.8]*14,STAR9,'nu',i,None,0) for i in range(2)]
    im=show(im,m,CAMQ,LO(lw=5.2,ground=None)); fx=Fx()
    for i in range(9): u=(g*.06+i/9.)%1; y=90+i*108; fx.ink(np.array([(200+1700*u+q*260,y+(520-y)*u*.4) for q in np.linspace(0,1,9)]),np.sin(np.linspace(.1,3.05,9))*7,'#f6ead2',150) if g<84 or i%3==0 else None
    if 78<=g<88: c=CAMQ.pr(mo)[0]; ploing(fx,c[0]+30,c[1],110+10*(g-78),10,8)
    return gr(lay(im,fx),(int(3*j),0))
def bare(c): return cworld(c,bld=0,sg=0)
@shot('u16',150)
def u16(f):
    """and then there was nothing"""
    g=two(f); im=moonlit(bg('u16',bare,CAMg),.3); px=236; R_=keys(g,[(0,92),(24,104,'io'),(40,104),(96,150,'io'),(150,172,'io')]); c=CAMg.pr(V(px,R_*1.25,60))[0]; tb=keys(g,[(44,0),(96,1,'in')]) if g>=44 else 0; ts=keys(g,[(26,.0),(66,1,'in')]) if g>=26 else 0; th=keys(g,[(0,.30),(30,1.,'in')])
    if g<94:
        L9=None; im=bldl(im,CAMg,c,tb,sw=1.6,Rm=1500.,lag=1.8)
    im=signl(im,CAMg,c,.40+.6*ts,sw=1.4,Rm=1700.,lag=1.6) if ts<1 else im
    m=Mod(); lift=0; seat(m,-205,150,8,dict(sw=0,towel=0,straw=0,face=dict(open=.42 if not(70<=g<74 or 122<=g<125) else 0,look=(.8,.1)),hea=(30,-4,0))); m.chain([V(-205,97,150)+rot(8)@V(math.sin(a)*22,2*math.cos(a),2+math.cos(a)*21) for a in np.linspace(-2.6,2.6,15)],[5.4]*15,TOWL,'twx','r',None,0); wv=lambda k:5*math.sin(g*.9+k); k9=1 if g<104 else max(0,1-(g-104)/16.); [m.chain([V(-205+16,96,168),V(-183+30*k9,96-20*(1-k9)+wv(s),170),V(-177+70*k9,97-42*(1-k9)+wv(s+1)*k9+s*4,172),V(-177+108*k9,99-60*(1-k9)+wv(s+2)*k9+s*7,172)],[5.2]*4,TOWL,'twx',s,None,0) for s in(-1,1)]
    mc=m
    if g<32:
        def he(m): return heron(dict(HE0,root=(-372,122,-60),R=(0,0,-78),hd=(-438,196,-40),hea=(24,10,0),Rh=(-420,170,-66),Lh=(-424,118,-66),Rk='open',Lk='open',Rf=(-.8,.5,.2),Lf=(-.8,.5,.2),Ra=(-296,136,-60),La=(-300,104,-50),Rkn=(.2,1,.3),Lkn=(.2,1,.3),Rft=(90,0,0),Lft=(90,0,0),bk=1.,crest=1.1,face=dict(open=1.,es=1.6,pup=.45,look=(.7,-.3),brow=(2.,-.6))),m)[1]
        mm=Mod(); he(mm); im=over(im,suck(layer(mm,CAMg,LO(lw=4.4)),c,th,1.,1500,1.4))
    gu=[h for h in(30,64,94) if h<=g<h+8]; q=math.sin((g-gu[0])/8.*6.28) if gu else 0; fc=dict(look=(-.8,.2),mouth='open',es=1.1) if g<30 or 40<=g<62 or 74<=g<94 else dict(open=0,mouth='wave') if gu else dict(froh=1,mouth='open',tongue=1) if g<112 else dict(look=(-.6,-.3),mouth='wave',sad=.4,es=1.05)
    im=pupw(im,CAMg,(px,0,60),R_,g=g,face=fc,tilt=-.08,wag=1. if g<112 else 0,sq=1+.10*q,ln=1.+.6*(44<=g<94)); im=show(im,mc,CAMg,LO(lw=4.4,ground=None)); fx=Fx(); r=random.Random(4)
    if g<100:
        for i in range(9): u=(g*.06+i/9.)%1; y=(-330+82*i)*(1-u); fx.ink(np.array([(c[0]-1250*(1-u)+q9*230*(1-u*.7),c[1]+y*(1-q9*.18)) for q9 in np.linspace(0,1,9)]),np.sin(np.linspace(.1,3.05,9))*7*(1-u*.5),'#f6ead2',160)
    if gu: ploing(fx,c[0],c[1],R_*2.7,12,10)
    return gr(lay(im,fx),shake(f,44,6,50,2) if 44<=f<96 else (0,0))
def inside():
    w,h=2600,1500; P=Pt(w,h,390); P.fill(R(0,0,w,h),'#1a1440','#120e2c',tex=.03); cx,cy=w*.62,h*.46; cols=('#2c2068','#48308c','#7a48a8','#b868b8','#f09ab8','#ffd0b0','#fff2d8')
    for i,c in enumerate(cols):
        r=(1-i/7.)**1.35*1500+26; pts=[]
        for a in np.linspace(0,6.283,90)[:-1]: k=1+.16*math.sin(a*3+i*.9)+.05*math.sin(a*7-i*1.7); pts.append((cx+math.cos(a+i*.34)*r*k,cy+math.sin(a+i*.34)*r*k*.62))
        P.fill(pts,c,cols[min(6,i+1)],tex=.04)
    rng=np.random.default_rng(3); [P.fill(ring_(rng.uniform(0,w),rng.uniform(0,h),rng.choice([1.6,2.4,3.6]),7),'#fff6dc') for _ in range(240)]; P.al[:]=1; return P.out(1.4)
