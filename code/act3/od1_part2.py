# ------------------------------------------------------------------ over the top
def astride(q=None,**k):
    """sitting on something high: root at 0"""
    d=dict(root=(0,22,0),Ra=(-29,-34,14),La=(29,-34,14),Rft=(-20,10,0),Lft=(20,10,0),Rkn=(-1.2,.7,1),Lkn=(1.2,.7,1)); d.update(q or {}); d.update(k); return d
def Gat(m,p,yaw,tag='',**q): i0=m.snap(); G(m,p[0],p[2],yaw,tag,**q); shiftm(m,i0,V(0,p[1],0))
@shot('v14',84)
def v14(f):
    """the date stamp has a very long cord"""
    g=f; v=13.; z=-436+v*g; k0=sm((g-24)/20.); cam=Cam((-215,132+20*k0,z+300),(18,186+14*k0,z-70),47,roll=1.4*math.sin(g*.3)); im=dark9(cam); m=Mod(); fallbooks(m,g+20,z-80,z+900 if 0 else z+100,5,10,-1) if 0 else None
    TL=16; th=bl((g-TL)/14.); LP=V(0,318,130); duck=sm((g-20)/3.)*(1-sm((g-50)/8.)); land=g>=58; u=bl((g-32)/26.)
    H_,R9=mounted(m,dict(o=(70,0,z),yaw=0,ph=g/12.,g=g,neck=-2,head=-6,jaw=.4,tail=.6,ear=.4,pit=0 if g<58 else -4*math.exp(-(g-58)/5.)),dict(lean=14,g=g,fire=.001))
    cathead(m,R9,g,dict(open=1.,pup=.25,mouth='yowl' if duck<.5 and g<60 else 'cat',look=(0,.9) if 20<=g<34 else (.5,.2) if g<62 else (0,.2)),(0,-6*(1-duck),0) if g<60 else (150*sm((g-60)/6.)*0,0,0),1.5,dy=-34*duck,paw=duck<.5)
    zt=z-150 if g<34 else z-150+4*(g-34); trolley(m,(-60,2.2*abs(math.sin(g*.9)),zt),180,1.,3*math.sin(g*.8),g,1)
    A=V(-60,82,zt); E=V(70,H_['seat'][1]-30,z-46); 
    if g<32: P=A
    elif not land: P=lp(A if g<33 else V(-60,82,z-150),E,sm(u)); P=(P[0],P[1]+150*math.sin(math.pi*u)*(1 if u<1 else 0),P[2])
    else: b=g-58; P=(E[0],E[1]-0+3*math.sin(b*.9)*math.exp(-b/6.),E[2])
    if g<TL: w=g*1.0; q=dict(root=(0,72,0),pel=(-30,0,0),che=(-14,14,0),hea=(10,-6,0),Ra=(-9,15,-14),La=(9,15,14),Rh=(-30,146,-8),Rf=(0,1,0),Rk='fist',Lh=(30,96,34),Lk='open',face=dict(mouth='grit',brow=(-1.3,.9),look=(.4,.2)))
    elif g<32: a=sm((g-TL)/4.); q=dict(root=(0,70,6*a),pel=(10*a,0,0),che=(26*a,22*a,0),hea=(-10,-14,0),Ra=(-9,15,-18),La=(9,15,18),Rh=lp((-30,146,-8),(-8,118,56),a),Rf=(0,.3,1),Rk='open' if g<24 else 'fist',Lh=(34,96,-10),Lk='fist',face=dict(mouth='schrei' if 0 else 'yell',brow=(-1.3,.9),look=(.3,.4)))
    elif not land: q=dict(root=(0,60,0),pel=(0,-30+20*u,0),che=(0,-16,0),hea=(0,10,0),Ra=(-9,24+20*u,52-20*u),La=(9,40-10*u,38-10*u),Rh=(-4,140,18),Lh=(5,132,18),Rf=(0,1,.1),Lf=(0,1,.1),Rk='fist',Lk='fist',Rft=(-10,-30,0),Lft=(10,-30,0),face=dict(mouth='grins',brow=(.4,1.),look=(0,.1),open=1.),brv=brw(g,1.,1.4))
    else: q=astride(che=(0,4+10*math.exp(-(g-58)/4.),0),hea=(16,-4,-8),Rh=(-26,58,30),Lh=(28,60,30),Rk='open',Lk='open',Rf=(.3,.5,.8),Lf=(-.3,.5,.8),face=dict(mouth='grins',brow=(-.4,1.),look=(.2,.1)),brv=brw(g,.8,.6))
    q.setdefault('brv',brw(g,.9,.5)); Gat(m,P,0,**q); 
    if land: P=(P[0],P[1],P[2])
    H9=V(P)+V(q['Rh'])+V(0,5,0)
    if g<TL: w=g*1.05; p=H9+V(math.cos(w)*38,15,math.sin(w)*34); cordto(m,H9,p,-3); stampv(m,p,frame(nz(H9-p),(0,1,0)),1.1)
    elif g<TL+14:                                              # over the cat, up to the lamp
        t=(g-TL)/14.; C1=V(60,H_['seat'][1]+118,z+20); p=(1-t)**2*H9+2*t*(1-t)*(C1*1.0+V(0,20,0))+t*t*LP; cordto(m,H9,p,6*math.sin(t*9)); stampv(m,p,frame(nz(H9-p),(0,1,0)),1.2)
    elif not land: cordto(m,H9,LP,0,1.); [m.chain([LP+V(math.cos(a)*9,-6-b*3+a*.4,math.sin(a)*9) for a in np.linspace(0,6.283,9)],[.9]*9,BLS,'cord','w%d'%b,None,0) for b in(0,1)]; stampv(m,LP+V(10,-16,4),rot(20,0,30),1.1)
    elif g<70: t=(g-58)/12.; p=LP*(1-t)+H9*t; cordto(m,H9,p,10*(1-t)); stampv(m,p,frame(nz(p-H9+V(0,1,0)),(0,1,0)),1.1)
    im=show(im,m,cam,LD(lw=4.8)); fx=Fx(); streaks(fx,g,0 if 0 else math.radians(90),0); im=lay(im,fx); im=glowr(im,cam,V(R9['neck'])+V(0,0,-30),.35); fx=Fx()
    if g in(32,33): c=cam.pr(LP)[0]; ploing(fx,c[0],c[1],70,11,8)
    if 58<=g<63: c=cam.pr(V(E)+V(0,10,0))[0]; ploing(fx,c[0],c[1],210,13,10)
    return gr(lay(im,fx),shake(f,58,14,10))
# ------------------------------------------------------------------ give him back
@shot('v15',112)
def v15(f):
    """the cat stretches"""
    g=f; v=17.; z=-1000+v*g; cam=Cam((-190,236,z-14),(290,240,z-4),43,roll=1.2*math.sin(g*.3)); im=dark9(cam); m=Mod(); POP=58; st=sm((g-22)/30.)+.05*math.sin(g*2.4)*(38<=g<POP); fr=g>=POP
    pat=abs(math.sin((g-74)*.42)) if g>=74 else 0; mv=lambda v_:(lambda w_:w_(*v_)); rp=dict(lean=12-10*(g>=72),g=g,fire=.001 if not fr else 1.)
    if g>=72: h_=84+0*pat; rp.update(Rh=mv((-14-10*pat,h_,8)),Lh=mv((14+10*pat,h_,8)),Rf=(.35,1,.05),Lf=(-.35,1,.05),Rp=(1,0,0),Lp=(-1,0,0),Rk='open',Lk='open',rein=0)
    H_,R9=mounted(m,dict(o=(70,0,z+34),yaw=0,ph=g/12.,g=g,neck=-2,head=-6 if g<96 else -20,jaw=.4,tail=.6,ear=.3,mane=.8),rp); c=R9['c']; Rc=R9['Rc']; N=V(c(0,30,1)); S0=V(c(0,46,3)); gp=V(70,H_['seat'][1]-30,z-26+34-30)
    lean=-30*st if not fr else -30*math.exp(-(g-POP)/7.)+4; q=astride(che=(0,lean,0),hea=(0,-lean*.7-6,0),brv=brw(g,.9,.5))
    if not fr:
        h9=V(-0,40,0); HC=S0*(1-st)+(gp+V(0,104,-34))*st; HC=V(*HC); kk=1.5; dr_=nz(HC-N); al=sm((g-6)/8.); reach=lambda s:tuple(V(lp((s*28,50,26),V(HC-gp)+V(s*17,-6,-8),al)))
        q.update(Rh=reach(-1),Lh=reach(1),Rk='claw',Lk='claw',Rf=(.5,.1,.8),Lf=(-.5,.1,.8),Rp=(1,0,.2),Lp=(-1,0,.2),face=dict(mouth='grit',brow=(-1.4,.8),look=(0,.1),eyes='zu' if g>=36 else None))
        L=float(np.linalg.norm(HC-N)); w=.5+.5*math.exp(-L/70.); pts=[N+(HC-V(0,8,0)-N)*t+V(0,-8*math.sin(t*3.14)*st*0+math.sin(g*2.2+t*9)*1.2*st,0) for t in np.linspace(0,1,9)]; m.chain(pts,[17*(1-.52*math.sin(math.pi*t)*st)*1. for t in np.linspace(0,1,9)],CATB,'ctn','n',None,0)
        catR(m,dict(o=HC-Rc@V(0,42,3)*kk,k=kk,body=0,ear=.8,face=dict(open=1.,pup=.2 if g>14 else .5,mouth='cat' if g<14 else 'yowl' if g>=30 else 'sad',look=(-.6,.3) if g<22 else (0,.2),brow=None)),Rc@rot(-46,-8-10*st,6*math.sin(g*1.7)*st),'ct')
        [(m.cone(N+Rc@V(s*8,-2,8),N+Rc@V(s*17,-4+3*math.sin(g*1.4+s),21),6,5,CATB,'ctw%d'%s,'a',None,0),m.ell(N+Rc@V(s*17.6,-4+3*math.sin(g*1.4+s),23),Rc,(6,5,6),CATW,'ctw%d'%s,'p',None,0)) for s in(-1,1)]
    else:
        a=bl((g-POP)/8.); cp=gp+V(-4,22+26+40*4*a*(1-a)*.5,24); sq=1.+.25*math.sin((g-POP)*.9)*math.exp(-(g-POP)/6.); cat(m,dict(o=cp-V(0,6,0),yaw=-62,k=1.15,g=g,sq=sq,puff=.6*(g<90),ear=.3 if g<80 else 0,face=dict(open=1. if g<80 else .5,pup=.3 if g<80 else .5,look=(0,0) if g<86 else (.5,.4),mouth='cat'),tail=.6)); q.update(Rh=(-20,44,34),Lh=(20,50,34),Rk='open',Lk='open',Rf=(.8,.2,.5),Lf=(-.8,.2,.5),Rp=(.3,0,1),Lp=(-.3,0,1),face=dict(mouth='grins' if g<92 else 'o',brow=(.4,1.) if g<92 else (1.6,1.4),look=(.0,0),wide=0 if g<92 else .8),hea=(-20 if g<92 else 0,-4,0))
    Gat(m,gp,0,**q); im=show(im,m,cam,LD(lw=5.4,ground=None)); fx=Fx(); streaks(fx,g,0,8,'#c8d0ff',46,5,(300,1100)); 
    if POP<=g<POP+5: s=cam.pr(N)[0]; ploing(fx,s[0],s[1]-20,190,13,12)
    if pat>.9: s=cam.pr(N+V(0,34,0))[0]; ploing(fx,s[0],s[1],70,7,6)
    im=lay(im,fx); im=glowr(im,cam,N+V(0,26,0),.5) if fr else im; return gr(im,shake(f,POP,18,10))
# ------------------------------------------------------------------ brakes
CAM16=Cam((-190,84,440),(26,150,70),52)
@shot('v16',92)
def v16(f):
    """there is a wall"""
    g=two(f); im=bg('od16',dark9,CAM16).copy(); B=30; m=Mod()
    if g<B: z=-580+18*g; hp=dict(ph=g/12.,neck=-4,head=-8,jaw=.4)
    else: u=bl((g-B)/22.); z=-40+170*(1-(1-u)**2.2); a=sm((g-B)/4.)*(1-sm((g-64)/12.)); sk=(g<B+22)*1.5*math.sin(g*2.6); hp=dict(pit=-0+7*a,F=[(-17,0,44+40*a+sk,34*a),(17,0,50+40*a-sk,34*a),(-20,0,-44+34*a,20*a),(20,0,-38+34*a,20*a)],bob=-26*a,neck=2*a,head=-26*a,jaw=1.*a,ear=.9*a,eye=1.3)
    fly=g>=B+10; t=bl((g-B-10)/16.); a=sm((g-B)/4.); sad=sm((g-66)/10.)
    H_,R9=mounted(m,dict(o=(20,0,z),yaw=0,g=g,tail=.5,**hp),dict(lean=14 if g<B else -16*a*(1-sm((g-B-8)/6.))+30*sm((g-B-8)/6.)-8*sad,g=g)); R9
    if not fly: gp=V(20,H_['seat'][1]-30,z-46); Gat(m,gp,0,**astride(che=(0,6-20*a,0),hea=(14,0,0),Rh=(-34,50+60*a,20),Lh=(34,50+60*a,20),Rk='open',Lk='open',Rf=(-.2,1,.2),Lf=(.2,1,.2),face=dict(mouth='schrei',wide=1.,pin=1,brow=(2.,1.6)),brv=brw(g,1.-1.7*a,.8)))
    elif t<1: 
        p=arc(V(20,H_['seat'][1]-20,z-20),(-150,84,410),t,34); i0=m.snap(); G(m,0,0,0,'g',root=(0,60,0),pel=(0,50,20*t),che=(0,40,10),hea=(0,-20,0),Rh=(-52,84,40),Lh=(52,92,44),Rk='open',Lk='open',Rf=(-.6,.2,.8),Lf=(.6,.2,.8),Ra=(-26,60,-62),La=(24,44,-66),Rft=(-10,60,0),Lft=(10,60,0),face=dict(mouth='schrei',wide=1.,pin=1,brow=(2.,1.6)),brv=brw(g,1.2,1.)); shiftm(m,i0,V(p)-V(0,70,0))
        q=arc(V(40,H_['seat'][1]+20,z),(-40,150,410),bl(t*1.02),50); catR(m,dict(o=q,k=1.1,puff=1,ear=.9,paws=[tuple(V(q)+V(s*22,16+4*s,24)) for s in(-1,1)],face=dict(open=1.,pup=.2,mouth='yowl',brow=None)),rot(10,30,30*math.sin(t*5)),'ct')
    im=show(im,m,CAM16,LD(lw=5.)); im=glowr(im,CAM16,V(R9['neck'])+V(0,24,0),.45); fx=Fx()
    if B<=g<B+26:
        rng=np.random.default_rng(int(g)); 
        for x in(-14,14):
            s=CAM16.pr(V(20+x,3,z+80))[0]
            for i in range(7): a_=rng.uniform(-2.9,-.3); r_=rng.uniform(40,190)*(1-(g-B)/28.); fx.ink([(s[0],s[1]),(s[0]+math.cos(a_)*r_,s[1]+math.sin(a_)*r_*.6)],np.array([5.,.6]),('#ffe08a','#fff6d8')[i%2])
        for i in range(8): x=20+rng.uniform(-60,60); s=CAM16.pr(V(x,4,z+40-14*i))[0]; r_=(24+26*rng.random())*(1-i/12.); puffs(fx,[(s[0],s[1]-r_*.4,r_)],('#8a90c0','#4a4a80'))
    if g>=66: H=H_; s=CAM16.pr(H_['h'](0,2,50))[0]; [puffs(fx,[(s[0]+d*(30+3*((g-66)%14)),s[1]+4*((g-66)%14),18*(1-((g-66)%14)/14.))],('#d8e0ff','#9aa0d0')) for d in(-1,1)]
    return gr(lay(im,fx),shake(f,B,16,24))
# ------------------------------------------------------------------ return to desk
CAM17=Cam((-70,136,196),(-80,150,-200),53)
@shot('v17',116)
def v17(f):
    """the trolley knows the way"""
    g=two(f); im=bg('od17',lambda c:odesk(c,-2.,.74),CAM17).copy(); m=Mod(); lampg(m,(50,97,-158),rot(-8),1.1,0); tome(m,BKP,rot(12),1.,1.25); im=show(im,m,CAM17,LD(ground=97.3)); L=34; B=52; x=keys(g,[(0,-420),(L,-120),(B,-14,'lin'),(60,-26,'out')]) if g>=0 else 0
    if g<L: x=-420+300*(g/float(L))
    m=Mod(); sq=max(0,1-abs(g-L-2)/4.); rk=(5*math.sin((g-B)*.8)*math.exp(-(g-B)/6.) if g>=B else 0); trolley(m,(x,0,-56),-90 if 0 else 90,1.,0,g,1,roll=0); y=84-0*sq
    if g>=L-10:
        t=bl((g-L+10)/10.); yy=lp((0,420,0),(0,y,0),t*t)[1]; bn=26*4*bl((g-L)/12.)*(1-bl((g-L)/12.)) if g<L+12 else 0; dz_=g<92
        tl=sm((g-92)/8.); q=astride(root=(0,20-6*sq,0),Ra=(-24,8,44),La=(24,10,46),Rft=(-20,-60,0),Lft=(20,-60,0),Rkn=(-.8,1,0),Lkn=(.8,1,0),che=(-30*tl,-4+16*sq,0),hea=((8*math.sin(g*.35) if dz_ else -30*tl),4*math.cos(g*.35)*dz_+10*tl,10*math.sin(g*.35+1)*dz_),Rh=(-24,24,26) if t>=1 else (-46,100,20),Lh=(24,24,26) if t>=1 else (46,100,20),Rk='open',Lk='open',Rf=(0,.2,1) if t>=1 else (-.2,1,.1),Lf=(0,.2,1) if t>=1 else (.2,1,.1),face=dict(mouth='welle' if dz_ else 'o',look=(2*0+.7*math.cos(g*.5),.7*math.sin(g*.5)) if dz_ else (-.8,-.2),pin=1 if dz_ else 0,brow=(1.2,1.) if dz_ else (.8,1.4),wide=.4),brv=[(-3*i,-12*i,-5) for i in(1,2,3)])
        Gat(m,(x-8,yy+bn,-56),8,**q)
        t2=bl((g-L+4)/12.); y2=lp((0,430,0),(0,160,0),t2*t2)[1]; cy=2.*math.sin(g*.35)*dz_
        cat(m,dict(o=(x-8+cy,y2+bn,-54),yaw=6,k=1.0,g=g,sq=1-.3*max(0,1-abs(g-L-9)/4.),tail=.5,ear=.6 if g<L+30 else 0,face=dict(open=1. if g<L+24 else .5,pup=.3 if g<L+24 else .5,look=(0,0) if g<100 else (-.8,-.6),mouth='yowl' if g<L+8 else 'cat'))) if t2>0 else None
    im=show(im,m,CAM17,LD(lw=4.8)); fx=Fx()
    if L<=g<L+10: dusty(fx,CAM17,(x,96,-40),(g-L)/12.,.9,9,4)
    if B<=g<B+5: s=CAM17.pr(V(x+34,50,-56))[0]; ploing(fx,s[0],s[1],70,9,8)
    if L+14<=g<92 and g>=L+14:
        s=CAM17.pr(V(x-8,232,-50))[0]
        for i in range(4): a=g*.22+i*1.57; q_=(s[0]+math.cos(a)*170,s[1]-26+math.sin(a)*36); star(fx,q_[0],q_[1],26,n=5,cols=(('#241a38',1.25),('#ffe05a',1.)),seed=.2)
    return gr(lay(im,fx),shake(f,L,14,10))
# ------------------------------------------------------------------ the hole
@shot('v18',112)
def v18(f):
    """scissors, a long time ago"""
    g=two(f); im,s=plate(0,0.,g); k=1.+.9*E_('io',f/40.); cx,cy=s; o=lambda q:cv2.warpAffine(q,np.float32([[k,0,960*(1-0)-k*(960+(cx-960)*min(1,(k-1)/.9))],[0,k,540-k*(540+(cy-540)*min(1,(k-1)/.9))]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    E=[(cx+math.cos(a)*(54+5*math.sin(a*5)),cy+math.sin(a)*(62+4*math.cos(a*4))) for a in np.linspace(0,6.283,15)[:-1]]
    for t0,t1,kind in((36,68,0),(76,130,1)):                     # first she looks through it. then he does
        if not t0<=g<t1: continue
        e=keys(g,[(t0,0.),(t0+5,1.,'out'),(t1-5,1.),(t1,0. if kind==0 else 1.,'in')]); fx=Fx(); M=np.zeros((H,W),np.uint8); cv2.fillPoly(M,[np.int32([[x*16,y*16] for x,y in E])],255,cv2.LINE_AA,4); dx=130*(1-e)*(1 if kind==0 else -1); u=g-t0; lx=(-13 if 10<=u<16 else 13 if 16<=u<23 else 0); el=lambda rx,ry,x0=0.,y0=0.,n=19:[(cx+dx+x0+math.cos(a)*rx,cy+4+y0+math.sin(a)*ry) for a in np.linspace(0,6.283,n)[:-1]]
        fx.poly([(cx-110+dx,cy-90),(cx+110+dx,cy-90),(cx+110+dx,cy+90),(cx-110+dx,cy+90)],'#c4845a' if kind==0 else '#3a3448'); op=.12 if u in((25,26) if kind==0 else (24,25,26,27)) else 1.
        if kind==0: fx.blob(el(47,34*op),'#f6f1ea'); op>.5 and (fx.blob(el(20,21,lx),'#3f7a44'),fx.blob(el(17,18,lx),'#7fbf62'),fx.blob(el(9,10,lx),'#140a10'),fx.blob(el(4,4,lx-6,-7,9),'#ffffff')); fx.ink([(cx+dx+math.cos(a)*50,cy+2-math.sin(a)*38*op) for a in np.linspace(.0,3.14,13)],np.linspace(6,10,13),'#160d14'); fx.ink([(cx+dx-46,cy-44),(cx+dx,cy-60),(cx+dx+48,cy-48)],np.array([3.,9.,4.]),'#160d14'); q9=el(60,64); fx.ink([*q9,q9[0]],7,'#5a2a22')
        else: fx.blob(el(46,48*op),'#ffe05a'); fx.blob(el(13*(1 if op>.5 else 2),38*op,lx),'#1a1020'); fx.blob(el(6,8*op,lx-10,-16*op,9),'#ffffff')
        z=lay(im,fx); A=M[...,None]/255.; im=(im*(1-A)+z*A).astype(np.uint8); fx=Fx(); fx.ink([*E,E[0]],np.full(15,3.),INK9); im=lay(im,fx)
    return gr((o(im)*np.array((.86,.90,1.04))).clip(0,255).astype(np.uint8))
# ------------------------------------------------------------------ and there he sits
CAM19=Cam((-46,112,330),(6,112,0),48)
def bookpile(m,x,z,n=5,seed=1,tag='pi'):
    rng=np.random.default_rng(seed); y=0; cs=(INKR,GLB,LMPG,CDGD,SKT,BTS,COT)
    for i in range(n): h_=rng.uniform(9,12); m.box((x+rng.uniform(-4,4),y+h_*.5,z+rng.uniform(-3,3)),rot(rng.uniform(-14,14)),(26-i*.8,h_*.5,20-i*.6),1.4,cs[(i+seed)%7],tag,('b',i),None,0); y+=h_
    return y
def slump(m,g,s=1.,fire=.25,x=0,up=0.,tag='rd',**k):
    """sitting on books. s: how sad"""
    br=.8*math.sin(g*.12); q=dict(root=(x,64+0*up,4),pel=(8,0,0),che=(6,30*s+br,-4*s),Rh=(x-13,66-0*s,46),Lh=(x+15,64,44),Rk='relax',Lk='relax',Rf=(.7,-.5,.6),Lf=(-.7,-.5,.6),Rp=(0,-.3,-1),Lp=(0,-.3,-1),Ra=(x-22,20,44),La=(x+20,20,50),Rkn=(-.4,1,.5),Lkn=(.4,1,.5),g=g*.5,fire=fire,cape=[V(x,122,-20),V(x-2,84,-34),V(x-6,44,-46),V(x-12,20,-62)],lean=0); q.update(k); return rider(q,m,tag)[1]
def horseby(m,g,x=112,z=-58,yaw=-52,nz_=0.,**k): return horse({**dict(o=(x,0,z),yaw=yaw,F=STF,neck=-52,head=24+8*nz_*math.sin(g*.3),turn=-14,g=g*.5,mane=.55,tail=-.1,eye=.45,ear=.5),**k},m)[1]
BG19=lambda c:dark9(Cam((-40,112,240),(120,150,-600),50))
@shot('v19',150)
def v19(f):
    """nobody ever asks a monster"""
    g=two(f); im=bg('od19',BG19,CAM19).copy(); m=Mod(); bookpile(m,4,-6,6,2); up=sm((g-86)/10.); sg=math.sin(math.pi*bl((g-24)/22.)); R9=slump(m,g,1.-.55*up-.12*sg,.28+.1*math.sin(g*.3)+.3*up,che=(6-40*up,(30-18*up)-6*sg,-4)); horseby(m,g,nz_=1. if g<80 else 0,eye=.4 if g<86 else .8)
    im=glowr(im,CAM19,V(R9['neck'])+V(0,14,0),.5+.3*up); x=keys(g,[(50,-330),(74,-142,'out')]); st=sm((g-72)/6.)*(1-sm((g-82)/8.)); s2=sm((g-92)/14.); id_=g>=120
    if g>=48:
        q=dict(root=(0,83-2*st,0),pel=(60,0,0),che=(58,-10*st+4*s2,0),hea=(46,2+6*s2,-6*s2),face=dict(mouth='grit' if g<84 else 'flat' if g<120 else 'smirk',look=(.4,0) if g<120 else (0,.2),brow=(-1.2,.8) if g<84 else (-1.2+2.6*s2,.8+.2*s2) if g<120 else (.3,1.2),mw=1. if g<84 else .7),brv=[(-10*bl(1-(g-56)/30.)*i-3*i,-13*i,-2) for i in(1,2,3)],Lh=(20,104,30),Lk='relax',Lf=(-.9,.1,.3),Lp=(0,0,-1))
        if g<84: q.update(Rh=(-34,120,10),Rk='fist',Rf=(0,1,.1))
        elif g<120: q.update(Rh=lp((-34,120,10),(-26,76,8),s2),Rk='relax',Rf=(0,-1,.2))
        else: a=sm((g-120)/5.); q.update(Rh=lp((-26,76,8),(-26,146,22),a),Rk='point',Rf=(0,1,.1),Rp=(0,0,1))
        i0=m.snap(); G(m,x,30,0,**q); cat(m,dict(o=(x+22,84,56),yaw=48,k=.86,g=g,tail=-.3,face=dict(open=.5,look=(.3,0),pup=.45 if g<100 else .7),hea=(0,0,0)))
        if g<84: stampv(m,V(x,0,30)+rot(0)@V(-34,132,10),rot(0),.9)
    im=show(im,m,CAM19,LD(lw=5.)); fx=Fx()
    if 24<=g<50: t=(g-24)/26.; s=CAM19.pr(V(R9['neck'])+V(0,20,6))[0]; puffs(fx,[(s[0]+30+60*t,s[1]-30-110*t,26*(1-t)*min(1,t*5)+1)],('#b8f0d0','#5fb09a'))
    if g>=122: s=CAM19.pr(V(x-26,174,52))[0]; ploing(fx,s[0],s[1],34,9,7) if g<130 else None
    return gr(lay(im,fx))
# ------------------------------------------------------------------ an artist
CAM20=Cam((-100,162,24),(-100,132,-190),42)
CRY=(('#e8503c',INKR),('#5a3c9a',COT),('#f0b030',BLT),('#3f9a72',LMPG))
def crayon(m,tip,d,c,k=1.,tag='cr'): tip=V(tip); d=nz(d); m.cone(tip,tip+d*4*k,.5*k,2.*k,c,tag,'t',None,0); m.cone(tip+d*4*k,tip+d*20*k,2.*k,2.*k,c,tag,'b',None,0,cap=.3*k); m.cone(tip+d*7*k,tip+d*17*k,2.2*k,2.2*k,CRD,tag,'w',None,0,cap=.2*k)
@shot('v20',118)
def v20(f):
    """tongue out: it helps"""
    g=two(f); im=bg('od20w',lambda c:odesk(c,-5.,.86,top=0),CAM20).copy(); m=Mod(); dr=g<82; w=g*1.35; ci=int(g/14)%4; hx=-104+15*math.sin(w)*(.6+.4*math.sin(g*.31)); hz=-150+7*math.cos(w*1.3); a=sm((g-84)/7.)
    q=dict(root=(0,82,0),che=(-6,24-14*a,3*math.sin(g*.3)*dr),hea=(6,14-14*a,8*math.sin(g*.21)*dr),brv=[(3*i,-13*i,-3) for i in(1,2,3)],face=dict(mouth='zunge' if dr else 'grins',look=(-.2,-.9) if dr else (.7,0) if g<100 else (0,0),brow=(-.6,.6) if dr else (.4,1.)),Lh=(24,99,58) if dr else lp((24,99,58),(16,112,46),a),Lk='relax' if dr else 'pinch',Lf=(-.4,-.2,1) if dr else (0,1,.2),Lp=(0,-1,0) if dr else (0,0,-1))
    q['Rh']=(hx+100-10,110+2*math.sin(w*2),hz+226) if dr else lp((-14,108,72),(-30,100,40),a); q['Rk']='pinch' if dr else 'relax'; q['Rf']=(.3,-.8,.5) if dr else (-.2,-.2,1); q['Rp']=(.3,-.3,.8) if dr else (0,-1,0)
    # the card: flat on the desk with its back to nobody. then up, its back to us
    G(m,-100,-226,0,**q); im=show(im,m,CAM20,LK(lw=5.2)); im=odtop(im,CAM20,dk=.9); m=Mod()
    [crayon(m,(-60+i*13,99.4,-128+5*(i%2)),rot(60+i*25,0,0)@V(1,0,0),c,1.) for i,(h_,c) in enumerate(CRY) if not(dr and i==ci)]; lampdesk(m)
    if dr: m.box((-102,98,-150),rot(8),(17,.7,20),.5,CRD,'cd','c',None,0); crayon(m,(hx,98.8,hz),(-.15,.9,-.25),CRY[ci][1],1.1)
    else: m.box(V(-84,99+26*a,-172+4*a),rot(-14,-78*a,0),(17,.7,20),.5,CRD,'cd','c',None,0)
    lk=(-.8,-.6) if dr else (-.8,.1) if g<96 else (0,0); cat(m,dict(o=(-26,97,-150),yaw=-34 if g<98 else -8,k=.95,g=g,hea=(-16,8 if dr else 0,8*math.sin(g*.1)*dr),face=dict(open=.75 if g<90 else 1. if g<100 else (.05 if 104<=g<112 else .6),pup=.6 if g<98 else .5,look=lk),tail=.6+.3*math.sin(g*.2)))
    im=show(im,m,CAM20,LK(ground=97.3,lw=5.2)); fx=Fx()
    if dr:                                                       # the lines she is making, and bits of crayon
        s=CAM20.pr(V(hx,99,hz))[0]; rng=np.random.default_rng(int(g)); [fx.blob([(s[0]+rng.uniform(-50,50)+math.cos(b)*4,s[1]-rng.uniform(0,40)+math.sin(b)*4) for b in np.linspace(0,6.283,6)[:-1]],CRY[ci][0]) for _ in range(5)]
        n=int(g/3); r9=np.random.default_rng(2)
        for i in range(n): x0,z0=r9.uniform(-114,-92),r9.uniform(-164,-138); c=CRY[int(i*3/14)%4][0]; P=[CAM20.pr(V(x0+j*2.6*math.cos(i),98.9,z0+2.4*math.sin(j*2.+i)))[0] for j in range(4)]; fx.ink(P,3.2,c,210)
    p=CAM20.pr(V(50,132,-158))[0]; im=glow(lay(im,fx),p[0],p[1],420,'#ffd084',.26); return gr(im)
# ------------------------------------------------------------------ a face like that
PALE=dict(PALN)
def warm(im0,im1,u): return cv2.addWeighted(im0,1-u,im1,u,0) if 0<u<1 else (im1 if u>=1 else im0)
def lit9(k,fn,cam): return bg(k+'_l',lambda c:fn(c,olib),cam)
def cardon(m,R9,k=1.25,dy=0,mark=0,tag='cd',tilt=0,wink=0): Rc=R9['Rc']; o=V(R9['c'](0,27+dy,5)); cardhead(m,o,Rc@rot(0,0,tilt),k,tag=tag); (m.box(o+Rc@rot(0,0,tilt)@V(0,29.6,1.5)*k,Rc@rot(0,0,tilt-5),(7.6*k,2.6*k,.5*k),.4*k,INKR,tag+'k','m',None,0),[m.box(o+Rc@rot(0,0,tilt)@V(-4.5+i*3,29.6,2.2)*k,Rc@rot(0,0,tilt-5),(.9*k,1.5*k,.3*k),.2*k,CRD,tag+'k',('d',i),None,0) for i in range(4)]) if mark else None; return o
@shot('v21',206)
def v21(f):
    """a face like that opens every door"""
    g=two(f); POP=26; UP=86; w=bl((g-UP)/5.); bk=lambda c,fn=dark9:fn(Cam((-40,112,240),(120,150,-600),50)); a_=bg('od19',BG19,CAM19); b_=bg('od19l',lambda c:olib(Cam((-40,112,240),(120,150,-600),50)),CAM19); im=warm(a_,b_,w).copy(); m=Mod(); pal=PALD if g<UP+2 else PALN
    x=-128; jolt=math.exp(-(g-POP)/4.)*math.cos((g-POP)*1.2) if g>=POP else 0
    if g<UP:
        bookpile(m,4,-6,6,2); fe=sm((g-34)/8.); pt=math.sin(g*.9)*(42<=g<56); mir=sm((g-62)/7.); q=dict(che=(-34+0*mir,10-14*jolt*.4-4*fe,-4),fire=.25 if g<POP else .001)
        fe*=1-sm((g-58)/7.)
        if fe>0: q.update(Rh=(-26-2*pt,146+4*pt,40),Lh=(30+2*pt,146-4*pt,34),Rk='open',Lk='open',Rf=(.3,1,.05),Lf=(-.3,1,.05),Rp=(1,0,-.2),Lp=(-1,0,-.2)) if fe>=1 else q.update(Rh=lp((-9,66,46),(-26,146,40),fe),Lh=lp((19,64,44),(30,146,34),fe),Rk='open',Lk='open')
        R9=slump(m,g,.2,**q); horseby(m,g,eye=.8,nz_=0,neck=-46+18*fe); 
        if g>=POP: cardon(m,R9,1.25*(1+.18*jolt),tilt=8*jolt)
    else:
        u=bl((g-UP)/8.); y=102+26*4*u*(1-u); bow=keys(g,[(UP+22,0.),(UP+34,1.,'io'),(UP+46,1.),(UP+58,0.,'io')]); on=g>=UP+66; pat=abs(math.sin((g-UP-70)*.42)) if UP+70<=g<UP+86 else 0; th=sm((g-UP-92)/6.)
        q=dict(R=(-52,150,24),L=(52,150,24),Rf=(-.3,1,.1),Lf=(.3,1,.1),Rk='open',Lk='open') if g<UP+16 else dict(R=lp(lp((-66,150,8),(-10,96,40),bow),(-8,214,12),sm((g-UP-58)/7.)) if g<UP+68 else (-10,216-6*pat,14) if g<UP+88 else lp((-10,216,14),(-46,128,36),th),L=(30,98,-8),Rk='pinch' if g<UP+68 else 'open' if g<UP+88 else 'fist',Rf=(0,.6,1) if g<UP+66 else (.4,.4,.8) if g<UP+88 else (0,.4,1))
        P=dict(che=(-26,34*bow-6*(1-bow),0)); q.update(P); rd=standr(m,g,x=6,dy=y-102,cape=None,**q); o=cardon(m,rd,1.25); Rc=rd['Rc']
        if UP+16<=g<UP+66: hw=V(6,0,0)+V(q['R'] if 0 else (0,0,0)); hh=V(6+q['R'][0],q['R'][1],q['R'][2]); tric(m,hh+V(6,8,10),rot(-26,30*bow-10,16*(1-bow)),1.4)
        elif g>=UP+66: tric(m,V(o)+Rc@V(0,38,-3)*1.0+V(0,2.5*(1-pat)*(UP+70<=g<UP+86),0),Rc@rot(0,-6,0),1.4)
        pr=math.sin(g*.5)*(g<UP+22); horse(dict(o=(118,0,-70),yaw=-50,F=[(-12,34*max(0,pr),44,30*max(0,pr)),(12,34*max(0,-pr),50,30*max(0,-pr)),(-13,0,-50,0),(13,0,-42,0)],neck=0,head=6+4*math.sin(g*.4),turn=-10,g=g,mane=.8,tail=.4+.3*math.sin(g*.3),jaw=.5*(g<UP+24),eye=1. if (g//40)%2==0 or g%40>4 else .1),m)
    # her
    a=sm((g-14)/7.); pl=(10,66+40+60,52); Gq=dict(pel=(58,0,0),che=(52,0,0),hea=(20,-6,0),brv=[(-3*i,-13*i,-2) for i in(1,2,3)],Lh=(22,78,8),Lk='relax',face=dict(mouth='smirk',look=(.6,.3),brow=(.2,.9)))
    if g<POP+4: Gq.update(Rh=lp((-20,90,-22),(8,122,68),a),Rk='pinch',Rf=lp((0,-1,-.3),(.6,.5,.7),a),Rp=(.3,0,1),che=(52-20*a,8*a,0)); 
    elif g<60: Gq.update(Rh=(-24,100,20),Lh=(24,100,20),Rk='fist',Lk='fist',Rf=(0,1,.2),Lf=(0,1,.2),face=dict(mouth='grit',look=(.6,.3),brow=(1.2,.6),mw=.8))
    elif g<UP: mi=sm((g-60)/7.); Gq.update(Rh=lp((-20,84,10),(12,126,62),mi),Rk='fist',Rf=(0,1,.1),face=dict(mouth='flat',look=(.6,.3),brow=(1.0,1.2)))
    else: j=max(0,math.sin(g*.5))*(g<UP+20); Gq.update(root=(0,83+8*j,0),Ra=(-7,16+8*j,0),La=(7,16+8*j,0),Rh=(-36,140,16) if g<UP+20 else (-26,86,8),Lh=(36,140,16) if g<UP+20 else (14,104,30),Rk='fist' if g<UP+20 else 'relax',Lk='fist' if g<UP+20 else 'relax',Rf=(0,1,.1) if g<UP+20 else (0,-1,.2),Lf=(0,1,.1) if g<UP+20 else (-.7,.6,.3),face=dict(mouth='grins',look=(.6,.3),brow=(.3,1.1),eyes='froh' if UP+24<g<UP+50 or g>UP+96 else None))
    xx=x+24; 
    if g<POP: q9=gplace(dict(Gq),xx,34,0); ho=V(q9['Rh'])+V(4,2,6); cardhead(m,ho-V(0,2,0) if a>.3 else ho+V(-6,-8,-10),rot(200-20*a,0,-10+10*a),1.25)
    G(m,xx,34,0,**Gq)
    if 60<=g<UP: hm=V(xx,0,34)+V(lp((-20,84,10),(12,126,62),sm((g-60)/7.))); Rm=rot(62,0,0); m.cone(hm+V(0,-6,0),hm+V(0,12,0),2.4,2.2,BLT,'mr','h',None,0); m.cone(hm+V(0,28,0)-Rm[:,2]*1.4,hm+V(0,28,0)+Rm[:,2]*1.4,18,18,BLT,'mr','r',None,0,cap=1.); m.cone(hm+V(0,28,0)+Rm[:,2]*1.2,hm+V(0,28,0)+Rm[:,2]*2.2,14.6,14.6,WTR,'mr','g',None,0,cap=.4)
    cat(m,dict(o=(-52,0,96),yaw=26 if g<UP+70 else 0,k=1.05,g=g,face=dict(open=.55 if not UP<=g<UP+20 else 1.,look=(.6,.6) if g<UP+70 else (0,0),pup=.5),hea=(14,-14,0) if g<UP+70 else (0,0,0),tail=.5+.3*math.sin(g*.15)))
    im=show(im,m,CAM19,LK(lw=5.,pal=pal)); fx=Fx()
    if POP<=g<POP+5: s=CAM19.pr(V(R9['c'](0,46,6)))[0]; ploing(fx,s[0],s[1],170,13,10)
    if g>=UP: s=CAM19.pr(V(rd['c'](0,48,6)))[0]
    if UP<=g<UP+12: rays_(fx,s[0],s[1]+40,g,15,330,'#ffe9a0')
    if UP+66<=g<UP+71: ploing(fx,s[0],s[1]-110,110,9,8)
    if g>=UP+96: glint(fx,CAM19.pr(V(-34,142,48))[0],70*max(0,1-abs(g-UP-102)/6.)) if g<UP+108 else None
    return gr(lay(im,fx),shake(f,UP+8,8,8))
# ------------------------------------------------------------------ returned
CAM22=Cam((-20,112,322),(14,94,0),47)
BG22=lambda c:olib(Cam((-40,112,240),(120,150,-600),50))
def sticker(m,cam,lk,pad=15):
    """the figures alone, cut out of paper"""
    import cwhole; L=cwhole.layer(m,cam,lk); L=np.asarray(L); al=L[...,3].astype(np.uint8); d=cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*pad+1,2*pad+1))); d=cv2.GaussianBlur(d,(0,0),1.6); o=np.zeros((H,W,4),np.float32); o[...,:3]=(250,242,224); A=al[...,None]/255.; c=L[...,:3].astype(np.float32); o[...,:3]=o[...,:3]*(1-A)+(c if not L.dtype.kind=='f' else c); o[...,3]=d; return o
def foldpaint(st,box,steps):
    """steps: how far each fold has gone (0..1): side to side, top to bottom, side to side. gives picture + where its middle is"""
    x0,y0,x1,y1=box; q=st[y0:y1,x0:x1].copy(); cx,cy=(x0+x1)/2.,(y0+y1)/2.; bk=np.zeros_like(q)
    for i,t in enumerate(steps):
        if t<=0: break
        h,w=q.shape[:2]
        if i%2==0: a=q[:,:w//2]; b=q[:,w//2:]; k=math.cos(t*math.pi); ww=max(1,min(a.shape[1] if k<0 else b.shape[1],int(abs(k)*b.shape[1]))); bb=cv2.resize(b,(ww,h),interpolation=cv2.INTER_AREA); 
        else: a=q[h//2:]; b=q[:h//2]; k=math.cos(t*math.pi); ww=max(1,min(a.shape[0] if k<0 else b.shape[0],int(abs(k)*b.shape[0]))); bb=cv2.resize(b,(w,ww),interpolation=cv2.INTER_AREA)
        if k>=0:
            sh=np.array((1-.35*t,)*3+(1.,),np.float32); q=np.hstack([a,bb*sh]) if i%2==0 else np.vstack([bb*sh,a]); (cx:=cx) 
            if i%2==0: cx-= (w-q.shape[1])/2.
            else: cy+=(h-q.shape[0])/2.
        else:                                                    # its back is only paper
            back=np.zeros_like(bb); back[...,:3]=(236,224,200); back[...,3]=bb[...,3]; back=back[:,::-1] if i%2==0 else back[::-1]; q=a.copy(); al=back[...,3:4]/255.
            if i%2==0: s=q[:,q.shape[1]-ww:]; cx-=w/4.
            else: s=q[:ww]; cy+=h/4.
            s[...,:3]=s[...,:3]*(1-al)+back[...,:3]*al; s[...,3]=np.maximum(s[...,3],back[...,3])
            e=cv2.Canny(q[...,3].astype(np.uint8),60,160); e=cv2.dilate(e,np.ones((3,3),np.uint8)); q[e>0]=(58,40,56,255) if t>=1 else q[e>0]
    return q,cx,cy
def paste(im,q,cx,cy,ang=0.,k=1.):
    q=cv2.copyMakeBorder(q,8,8,8,8,cv2.BORDER_CONSTANT,value=(0,0,0,0)); A=q[...,3]; D=cv2.GaussianBlur(cv2.dilate(A,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))),(0,0),.8); al=(A/255.)[...,None]; q=np.dstack([q[...,:3]*al+np.array((44,30,46),np.float32)*(1-al),np.maximum(A,D)]).astype(np.float32)
    h,w=q.shape[:2]; M=cv2.getRotationMatrix2D((w/2.,h/2.),ang,k); M[:,2]+=(cx-w/2.,cy-h/2.); c=q.copy(); c[...,:3]*=c[...,3:4]/255.; o=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR); return np.clip(im*(1-o[...,3:4]/255.)+o[...,:3],0,255).astype(np.uint8)
def scene22(m,g,mark,parts='all'):
    """he bends down, so that she can reach"""
    lo=sm(g/10.); up=sm((g-46)/8.); 
    rd=standr(m,g,x=34,dy=-42+20*up,R=(-34,74+80*up,34-10*up),L=(34,62,10),che=(-34,36-30*up,6),Rk='relax' if g<46 else 'open',Rf=(0,-.6,.6) if g<46 else (-.2,1,.1),Ra=(-22,20,20),La=(26,20,-24),Rkn=(-.4,.4,1),Lkn=(.6,.2,1)); o=cardon(m,rd,1.25,mark=mark); tric(m,V(o)+rd['Rc']@V(0,40,-3)+V(0,0,0),rd['Rc']@rot(0,-14,0),1.3) if 0 else None
    H_=horse(dict(o=(128,0,-60),yaw=-44,F=STF,neck=2-8*up,head=6+4*math.sin(g*.3),turn=-10,g=g,mane=.7,tail=.3,eye=1.),m)[1]; return rd,o
@shot('v22',150)
def v22(f):
    """thump"""
    g=two(f); im=bg('od22',BG22,CAM22).copy(); HIT=24; FO=62; T=[bl((g-FO-6)/9.),bl((g-FO-16)/9.),bl((g-FO-26)/8.),bl((g-FO-35)/7.)]; fly=bl((g-FO-44)/22.); bx=(66,0,96); shut=0; q=None
    m0=Mod(); rd,o=scene22(m0,min(g,FO),g>=HIT)
    if g<FO: im=show(im,m0,CAM22,LK(lw=5.)) 
    else:
        if 'st22' not in _bg: _bg['st22']=sticker(m0,CAM22,LK(lw=5.)); ys,xs=np.where(_bg['st22'][...,3]>40); _bg['bx22']=(max(0,xs.min()-4),max(0,ys.min()-4),min(W,xs.max()+4),min(H,ys.max()+4))
        q,cx,cy=foldpaint(_bg['st22'],_bg['bx22'],T); B_=CAM22.pr(V(74,8,96))[0]; k=1.; a=0.
        if g<FO+6: k=1+.05*math.sin((g-FO)*1.4); a=3*math.sin((g-FO)*1.6)
        if fly>0: e=sm(fly); c=np.array((cx,cy))*(1-e)+B_*e+np.array((90*math.sin(fly*9)*(1-fly),-240*math.sin(math.pi*fly)*(1-fly*.4))); cx,cy=c; k=1-.62*e; a=200*fly+20*math.sin(fly*12)
    m=Mod(); A=(-2,150,42); hb=lp((-28,138,-6),(8,140,54),bl((g-HIT+4)/4.)) if g>=HIT-4 else lp((-24,96,16),(-28,138,-6),sm((g-6)/9.)); lift=sm((g-HIT-12)/7.)
    if g>=HIT+12: hb=lp((8,140,54),(-26,96,18),lift)
    lk=(.6,.1) if g<FO else (.7,-.2) if g<FO+44 else (.7,-.7); q2=dict(pel=(56,0,0),che=(50-16*(HIT-3<=g<HIT+12),8*(HIT-3<=g<HIT+12),0),hea=(16,-2 if g<FO+40 else 10,0),Rh=hb,Rk='fist',Rf=(.3,.2,.9) if HIT-4<=g<HIT+14 else (0,1,.1) if g<HIT else (0,-.6,.6),Lh=(24,84,16) if not 48<=g<FO else (30,146+4*math.sin(g*.9),20),Lk='relax' if not 48<=g<FO else 'open',Lf=(0,-1,.2) if not 48<=g<FO else (.1,1,.1),face=dict(mouth='zunge' if g<HIT else 'smirk' if g<FO else 'grins',look=lk,brow=(-.4,.8) if g<HIT+10 else (.4,1.1)),brv=[(-3*i,-13*i,-2) for i in(1,2,3)]); G(m,-96,34,0,**q2)
    sp=V(-96,0,34)+V(hb); fd=nz(V(.75,-.1,.35)); Rs=frame(-fd,(0,1,0)); stampv(m,sp+fd*(10 if HIT-4<=g<HIT+14 else 4),Rs if g<HIT+16 else rot(0),1.05)
    cl=bl((g-134)/4.); tome(m,(62,0,100),rot(4),1.-cl,1.25); hit2=g>=134; cat(m,dict(o=(122,0,84),yaw=-40,k=1.05,g=g,paws=[(96-14*sm((g-128)/5.),3+30*sm((g-126)/5.)*(1-sm((g-133)/3.))+13*sm((g-134)/3.),100),(112,3,104)],face=dict(open=.55 if g<FO else 1. if g<128 else .5,look=(-.6,.5) if g<FO+44 else (-.7,-.5),pup=.5 if g<FO else .8),hea=(-10,-8 if g<FO+44 else 8,0),tail=.5+.4*math.sin(g*.2)))
    im=show(im,m,CAM22,LK(lw=5.))
    if q is not None and fly<1: im=paste(im,q,cx,cy,a,k)
    fx=Fx(); s=CAM22.pr(V(o)+rd['Rc']@V(0,37,3))[0]
    if HIT<=g<HIT+7: star(fx,s[0]-20,s[1],220-22*(g-HIT),n=11,cols=(('#ffd45a',1.),('#fffbe6',.66)),seed=1) if g<HIT+2 else ploing(fx,s[0]-20,s[1],150+8*(g-HIT),13,10)
    if fly>=1 and g<134: im=glow(im,*CAM22.pr(V(74,8,100))[0],260,'#5fe39a',.5*(1-bl((g-128)/6.)))
    if 134<=g<144: dusty(fx,CAM22,(76,6,110),(g-134)/10.,.8,9,5)
    return gr(lay(im,fx),shake(f,HIT,18,10) if g<60 else shake(f,136,10,8))
# ------------------------------------------------------------------ complete
@shot('v23',76)
def v23(f):
    """nothing missing"""
    g=two(f); im,s=plate(1,0.,g); im=im.copy(); fx=Fx(); P=[(384,452),(520,440),(523,480),(387,492)]; fx.poly(P,'#d8343c'); fx.poly([(394,460),(511,450),(513,472),(397,482)],'#fbf4e2'); [fx.poly([(403+i*18,461-i*1.6),(413+i*18,460-i*1.6),(414+i*18,474-i*1.6),(404+i*18,475-i*1.6)],'#d8343c') for i in range(6)]; im=lay(im,fx)
    if 34<=g<42: fx=Fx(); fx.poly([(s[0]-16+math.cos(a)*15,s[1]-8+math.sin(a)*15) for a in np.linspace(0,6.283,15)[:-1]],'#e8d8ba'); fx.ink([(s[0]-30,s[1]-6),(s[0]-16,s[1]-1),(s[0]-2,s[1]-7)],5.); im=lay(im,fx); 
    k=1.+.62*(E_('io',f/44.)-E_('io',(f-42)/20.) if f>=42 else E_('io',f/44.)); im=cv2.warpAffine(im,np.float32([[k,0,1420*(1-k)],[0,k,420*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR); c=bl((g-58)/8.)
    if c>0:
        if 'grn' not in _bg: P_=Pt(W,H,470); P_.fill(R(0,0,W,H),'#3f8a6a','#2a5e54',tex=.08); _bg['grn']=P_.out()[:,:,:3].copy()
        im[:,:948]=_bg['grn'][:,:948]
        fx=Fx(); a=math.cos(c*3.14159); kk=1+.25*math.sin(c*3.14159); X=960-880*a; fx.poly([(960,-30),(X,540-600*kk),(X,540+600*kk),(960,1110)],'#d8c8ac' if a>0 else '#a82c38'); fx.ink([(960,-30),(X,540-600*kk),(X,540+600*kk),(960,1110)],8.); im=lay(im,fx)
        if c>=1: fx=Fx(); fx.blob([(1400+math.cos(a)*170,540+math.sin(a)*210) for a in np.linspace(0,6.283,25)[:-1]],'#e8b84a'); fx.ink([(1400+math.cos(a)*170,540+math.sin(a)*210) for a in np.linspace(0,6.4,33)],7.); im=lay(im,fx)
    return gr(im,shake(f,66,16,8))
# ------------------------------------------------------------------ there are more
def tentacle(m,base,tip,g,r0=9,tag='tn',curl=1.,n=16):
    """feeling its way"""
    A,B=V(base),V(tip); P=[]; 
    for t in np.linspace(0,1,n): b=A+(B-A)*t; b=b+V(4*math.sin(g*.3-t*5)*t*(1-t)*3,52*math.sin(math.pi*t)*(1-.2*t),0)+V(math.cos(g*.35)*3*t,math.sin(g*.35)*3*t,0); P.append(b)
    d=nz(P[-1]-P[-2]); up=V(0,1,0); [P.append(P[-1]+(d*math.cos(a)+up*math.sin(a))*(5-j*.6)*curl) for j,a in enumerate(np.linspace(.5,4.6,6))]
    N=len(P); rs=[r0*(1-i/(N-1.))**.8+1.3 for i in range(N)]; m.chain(P,rs,TNT,tag,'t',None,0); [m.ell(P[i]+V(0,-rs[i]*.55,rs[i]*.62),np.eye(3),(rs[i]*.42,rs[i]*.42,rs[i]*.36),CRD,tag,('s',i),None,0) for i in range(1,N-3,2)]
SPW=[(58,GLB,1.1),(100,LMPG,.9),(108,COT,1.2),(116,BLT,1.),(123,TG2,.8),(130,INKR,1.05),(136,SKT,1.25),(142,CDGD,.9)]
@shot('v24',262)
def v24(f):
    """nineteen, to be exact"""
    g=two(f); im=bg('od24w',lambda c:odesk(c,-24.,1.,top=0),CAM3).copy(); m=Mod(); tn=sm((g-160)/16.); FIN=196
    q=dict(root=(0,82,0),brv=[(3*i,-13*i,-3) for i in(1,2,3)],che=(-14,8,0),hea=(-10,4,0))
    if g<48: q=handson(q); a=sm((g-6)/10.); q.update(face=dict(mouth='smirk',look=(-.4,-.6),brow=(.2,1.),eyes='froh' if 20<g<44 else None),Rh=lp((-40,112,40),(-34,99,34),a)); by=0
    elif g<98: q=handson(q); q.update(hea=(-34,0,0),face=dict(mouth='flat',look=(-.6,-.2 if g>=70 else .4),brow=(1.,1.2)))
    elif g<FIN-14: j=(g%8<4)*2; q.update(che=(-10,-6,0),hea=(-34 if g<150 else -30,2+j*(g<148),0),Rh=(-34,120,24),Lh=(34,120,24),Rk='open',Lk='open',Rf=(-.2,1,.2),Lf=(.2,1,.2),face=dict(mouth='o' if g<160 else 'schrei' if g<174 else 'flat',look=(-.5,-.2),brow=(1.6,1.2),wide=.6))
    else: a=sm((g-FIN+14)/7.); b=sm((g-FIN-4)/6.); q.update(che=(-6,2,0),hea=(0,2-6*b,0),face=dict(mouth='smirk' if g<FIN+4 else 'grins',look=(0,0),brow=(-1.0,.9)),Rh=lp((-34,120,24),(-12,139,33),a*(1-b)) if g<FIN+4 else lp((-12,139,33),(-36,150,10),b),Rk='point' if g<FIN+4 else 'fist',Rf=(.45,.8,-.1) if g<FIN+4 else (0,1,.1),Rp=(0,0,-1) if g<FIN+4 else (1,0,.1),Lh=lp((34,120,24),(30,99,34),a),Lk='relax',Lf=(0,-.2,1),Lp=(0,-1,0))
    G(m,-62,-226,0,**q)
    if g>=FIN+10: H9=V(-62,0,-226)+V(q['Rh'])+V(0,6,0); w=g*1.0; p=H9+V(math.cos(w)*30,15,math.sin(w)*26); cordto(m,H9,p,-3); stampv(m,p,frame(nz(H9-p),(0,1,0)),1.)
    im=show(im,m,CAM3,LK()); im=odtop(im,CAM3); m=Mod(); lampdesk(m); im=show(im,m,CAM3,LK(ground=97.3)); m=Mod()
    # the first one goes to its place, and then ...
    if g<56: x=lp((-138,0,0),(-206,0,0),sm((g-22)/12.))[0]; tome(m,(x,97,-150),rot(12),0,1.25)
    else: tome(m,(-206,97,-150),rot(12),0,1.25)
    s0=V(-170,212,-262); st=[(-140,0),(-140,1),(-104,0),(-138,2),(-102,1),(-140,3),(-102,2),(-120,4)]; land=[]
    for i,(t0,c,k) in enumerate(SPW):
        if g<t0-14: continue
        tx,ly=st[i]; T_=V(tx+5*math.sin(i*2.),97+ly*13.4,-150+4*math.cos(i*3.)); u=bl((g-t0+14)/14.); land.append(t0)
        if u<1: p=arc(s0+V(0,0,10+16*min(1,u*3)),T_,u,20+8*(i%3)); R_=rot(12+40*(1-u)*(-1)**i,0,300*(1-u)*(-1)**i*(u>.2)); kk=(.5+.5*min(1,u*3))
        else: b=g-t0; p=T_+V(0,5*abs(math.sin(b*.8))*math.exp(-b/4.),0); R_=rot(10+17*math.sin(i*4.),0,0); kk=1.
        if i==0 and g>=152: p=p+V(1.2*math.sin(g*2.3),0,0)*(g<FIN)
        tome(m,p,R_,0,1.12*kk,tag='t%d'%i,c=c,t=k)
    CP=V(14,97,-140); hit=max([0]+[1-(g-t0)/6. for t0 in land if 0<=g-t0<6])
    if g>=156:
        tp=lp((-112,150,-134),(2,158,-126),tn) if g<FIN+40 else (2,158,-126); pt=9*abs(math.sin((g-176)*.33))*(176<=g<FIN+2); tentacle(m,(-122,140,-140),V(tp)+V(0,pt,0),g,8.5*min(1,(g-150)/10.))
    zc=g>=FIN+26; cat(m,dict(o=CP+V(0,7*hit,0),yaw=-24 if g<FIN+20 else -4,k=1.05,g=g,sq=1-.10*(pt<2 and 176<=g<FIN+2 if g>=156 else 0),face=dict(open=.55 if g<56 else 1. if g<70 else .7 if g<98 else 1. if g<150 else .55 if g<FIN+26 else max(.0,.55-.55*sm((g-FIN-34)/12.)),pup=.5 if g<98 or g>=150 else .28,look=(-.8,0) if g<FIN+20 else (0,0),brow=None),hea=(-20 if g<FIN+20 else 0,0,0),tail=.4+.3*math.sin(g*.16)))
    im=show(im,m,CAM3,LK(ground=97.3)); fx=Fx()
    for i,t0 in enumerate(land): dusty(fx,CAM3,(st[i][0]+16,100+st[i][1]*13,-134),(g-t0)/16.,.8,8,i) if g>=t0 else None
    p=CAM3.pr(V(50,132,-158))[0]; im=glow(lay(im,fx),p[0],p[1],420,'#ffd084',.26)
    if g>=FIN+30:                                              # the last word is his
        c=CAM3.pr(V(14,142,-136))[0]; r=keys(g,[(FIN+30,1500.),(FIN+42,230.,'io'),(FIN+54,215.),(FIN+62,0.,'in')]); M=np.zeros((H,W),np.uint8); r>1 and cv2.circle(M,(int(c[0]*16),int(c[1]*16)),int(r*16),255,-1,cv2.LINE_AA,4); im=(im*(M[...,None]/255.)).astype(np.uint8)
    k=0
    for t0 in land: sh=shake(f,t0,8,7); k=k or (sh if any(abs(q_)>.01 for q_ in sh) else 0)
    return gr(im,k or (0,0))
ORDO1='v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 v16 v17 v18 v19 v20 v21 v22 v23 v24'
if __name__=='__main__':
    t=0
    for n in ORDO1.split(): print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
