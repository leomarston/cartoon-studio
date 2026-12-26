@shot('t18',72)
def t18(f):
    """one of them goes through"""
    g=two(f); im=bg('t18',cworld,CAMO); m=Mod(); u=keys(g,[(0,0),(14,1,'in')]) if g<14 else 1; wx,wy=-50,112
    if g<14:
        p=lp((-190,176,120),(wx,wy+30,-150),u); a=g*70; q=dict(HE0,root=tuple(V(p)-V(0,20,0)),R=(180,70,0),hd=tuple(V(p)+V(0,8,-70)),hea=(0,-60,0),Rh=tuple(V(p)+V(-46,30,30)),Lh=tuple(V(p)+V(46,30,30)),Rk='open',Lk='open',Ra=tuple(V(p)+V(-20,20,80)),La=tuple(V(p)+V(20,-6,84)),bk=1.,crest=1.2,face=dict(open=1.,es=1.5,pup=.5,brow=(2.,-.6))); heron(q,m); hd=V(p)+V(0,26,-110); scarf(m,[tuple(hd),tuple(hd+V(0,-2,24)),tuple(V(p)+V(0,6,-40)),tuple(V(p)+V(14,4,-20)),tuple(V(p)+V(0,-4,-14)),tuple(V(p)+V(-14,14,0)),tuple(V(p)+V(-30,30+8*math.sin(g),40))],1,dict(slant=.4),k=1.1,F=V(0,0,-1))
    else:
        # flat on the wall, arms and legs out; next to a pink mark somebody left
        fx=Fx(); sl=keys(g,[(34,0),(66,1,'in')]) if g>=34 else 0; wob=1+.12*math.exp(-(g-14)/5.)*math.cos((g-14)*1.4); c=CAMO.pr(V(wx,wy-64*sl,-198))[0]; k=CAMO.F/440.; Pt_=lambda x,y:(c[0]+x*k*wob,c[1]-y*k*wob*(1-.18*sl)); limb=lambda L,w,cc:(fx.ink(np.array([Pt_(*p) for p in L]),(w+4.4)*k,INK9,255) if 0 else fx.ink(np.array([Pt_(*p) for p in L]),np.full(len(L),(w+2.6)*k),INK9),fx.ink(np.array([Pt_(*p) for p in L]),np.full(len(L),w*k),cc))
        for L,w,cc in(([(-6,-14),(-26,-30),(-20,-58),(-34,-72)],2.6,'#d99048'),([(6,-14),(26,-34),(30,-60),(44,-70)],2.6,'#d99048'),([(-12,14),(-34,24),(-48,44),(-58,52)],4.4,'#7f92b8'),([(12,14),(34,20),(46,42),(58,54)],4.4,'#7f92b8')): limb(L,w,cc)
        for x,y,a in((-40,-74,-.5),(50,-72,.5)): e=Pt_(x,y); fx.poly(ell_(e[0],e[1],13*k,8*k,15,-a),INK9); fx.poly(ell_(e[0],e[1],10.6*k,5.8*k,15,-a),'#dfb948')
        for x,y in((-60,56),(60,58)): [fx.poly(ell_(*Pt_(x+8*math.cos(b),y+8*math.sin(b)),4.6*k,4.6*k),INK9) for b in(.4,1.2,2.,2.8)]; fx.poly(ell_(*Pt_(x,y),7*k,7*k),INK9); [fx.poly(ell_(*Pt_(x+8*math.cos(b),y+8*math.sin(b)),2.9*k,2.9*k),'#dfe4ee') for b in(.4,1.2,2.,2.8)]; fx.poly(ell_(*Pt_(x,y),5.2*k,5.2*k),'#dfe4ee')
        b_=[(0,28),(17,18),(18,-6),(10,-18),(-10,-18),(-18,-6),(-17,18)]; fx.blob([(c[0]+(x-c[0])*1.13,c[1]+(y-c[1])*1.13) for x,y in[Pt_(*p) for p in b_]],INK9); fx.blob([Pt_(*p) for p in b_],'#bd4153'); limb([(0,24),(6,34),(-6,48),(2,60)],5.2,'#7f92b8'); e=Pt_(2,68); fx.poly(ell_(e[0],e[1],17.6*k,15*k),INK9); fx.poly(ell_(e[0],e[1],15*k,12.4*k),'#7f92b8'); bk_=[(-4,64),(0,69),(4,64),(8,46),(0,41),(-8,46)] if 0 else [(-9,64),(2,69),(13,64),(2,59)]; fx.blob([(e[0]+(x-e[0])*1.24,e[1]+6+(y-e[1]-6)*1.3) for x,y in[Pt_(*p) for p in bk_]],INK9); fx.blob([Pt_(*p) for p in bk_],'#d99048')
        for s in(-1,1): q=Pt_(2+s*8.6,73); fx.poly(ell_(q[0],q[1],8.4*k,8.8*k),INK9); fx.poly(ell_(q[0],q[1],6.4*k,6.8*k),'#e4e0ea'); [fx.ink(np.array([(q[0]-4*k,q[1]-4*k*z),(q[0]+4*k,q[1]+4*k*z)]),1.3*k,INK9) for z in(1,-1)]
        for i in(-1,0,1): limb([(2+i*3,80),(2+i*9,92)],1.4,'#333a58')
        im=lay(im,fx)
    ow=CAMO.pr(V(wx,wy+30,-198))[0]
    if g<14: im=show(im,m,CAMO,LO(lw=4.8,ground=None))
    fx=Fx()
    if 14<=g<24: c=CAMO.pr(V(wx,wy,-190))[0]; star(fx,c[0],c[1],420-14*(g-14),seed=g//4,n=13,cols=(('#fff6de',1.),)) if g<17 else ploing(fx,c[0],c[1],400+12*(g-14),14,12); 
    # a ring where the towel went in
    if 14<=g<40: q=CAMO.pr(V(wx+10,wy+96,-198))[0]; u=(g-14)/26.; [fx.ink(np.array(ell_(q[0],q[1],(40+170*u+i*36),(30+120*u+i*26),40)+[ell_(q[0],q[1],(40+170*u+i*36),(30+120*u+i*26),40)[0]]),5*(1-u)+1,'#c8ffe4',int(230*(1-u))) for i in range(3)]
    if g>=64: c=CAMO.pr(V(wx,10,-186))[0]; dust(fx,c[0],c[1],min(1,(g-64)/10.),8,2,34,'#c89ab0',240)
    return gr(lay(im,fx),shake(f,14,20,12,2) if 14<=f<28 else (0,0))
def bface(fx,cam,Q,g,op=1.,sl=.30,look=(0,0),es=1.,froh=0):
    """whatever it moves into gets these two eyes"""
    P=lambda x,y:cam.pr(np.array([Q((x,y,-197))]))[0][0]
    if op>1.5: return
    for s in(-1,1):
        cx,cy=150+s*52+look[0]*14,232+look[1]*9; a,b=29*es,40*es; top=lambda u:cy+b*(op*2-1)+sl*s*u*a
        if op<=.12: q=[P(cx+a*u,cy+(8 if froh else -8)*(1-u*u)) for u in np.linspace(-1.1,1.1,9)]; fx.ink(np.array(q),7,INK9); continue
        q=[P(cx+math.cos(t)*a,min(cy+math.sin(t)*b,top(math.cos(t)))) for t in np.linspace(0,6.283,37)[:-1]]; o=[P(cx+math.cos(t)*(a+5),min(cy+math.sin(t)*(b+5),top(math.cos(t))+6)) for t in np.linspace(0,6.283,37)[:-1]]; fx.poly(o,'#c8ffe4'); fx.poly(q,INK9); fx.poly([P(cx-a*.32+math.cos(t)*a*.26,min(cy+b*.40,top(-.3)-b*.32)+math.sin(t)*b*.18) for t in np.linspace(0,6.283,13)[:-1]],'#fffdf6'); fx.ink(np.array([P(cx-a*1.35,top(-1.35)+2),P(cx+a*1.35,top(1.35)+2)]),8,INK9)
def teeth(m,cam,Q,Rm,T,g,sp=0.,open_=1.,h=74):
    """the rollers. they have come down"""
    if open_<.06: return
    i0=m.snap()
    for i,(x,c) in enumerate(((66,(BRSR,BRST)),(108,(BRSB,TOWW)),(150,(BRSR,BRST)),(192,(BRSB,TOWW)),(234,(BRSR,BRST)))):
        j0=m.snap(); hh=h*(1 if i in(0,4) else .82)*open_; roller(m,x,-212,g*sp+i,hh,20,c,'tt%d'%i); shift(m,j0,(0,180-hh-10,0))
    shift(m,i0,(0,0,200)); turn9(m,i0,Rm,(0,0,0)); shift(m,i0,tuple(V(T)+V(0,0,-200)))
def haunted(im,cam,g,T,Rm,fc={},sp=0.,jaw=1.,on=1,chunk=1,lw=4.4,foot=0.,dk=None):
    d=im.astype(np.float32); Q=cbuild(d,cam,T,Rm,on,420,1,chunk); im=np.clip(d,0,255).astype(np.uint8); m=Mod(); teeth(m,cam,Q,Rm,T,g,sp,jaw); im=show(im,m,cam,LO(lw=lw,ground=None)); fx=Fx(); bface(fx,cam,Q,g,**fc); im=lay(im,fx); return im,Q
CAMY=Cam((30,104,520),(48,176,-300),54)
@shot('t19',128)
def t19(f):
    """it moves in"""
    g=two(f); im=bg('t19',lambda c:cworld(c,bld=0),CAMY); fl=g<40; jt=((g//2)%2*2-1); up=keys(g,[(64,0),(80,34,'out'),(84,26,'io'),(98,26),(106,60,'out'),(128,54)]) if g>=64 else 0; tl=keys(g,[(40,0),(52,2,'io'),(64,-2),(80,5,'io'),(98,-4,'io'),(106,-9,'out')]) if g>=40 else 0; roar=g>=98
    pit=keys(g,[(84,0),(97,-7,'io'),(104,10,'out'),(128,7)]) if g>=84 else 0; T=(jt*(3 if 40<=g<64 or roar else 0),up,0); Rm=rot(0,pit,tl); op=0 if g<56 else keys(g,[(56,0),(60,1.,'snap')]); on=0 if (12<=g<16 or 20<=g<30 or 36<=g) and not(48<=g<50) else 1
    im,Q=haunted(im,CAMY,g,T,Rm,dict(op=op if not(68<=g<71) else 0,sl=.45 if g>=62 else 0,look=(keys(g,[(60,-1),(66,1,'io'),(74,0,'io')]) if 60<=g<74 else 0,0),es=1.+.12*roar) if g>=54 else dict(op=2.,es=0.001),sp=0 if g<40 else 1.6,jaw=keys(g,[(40,.05),(56,.5,'io'),(64,1.,'io'),(98,1.),(106,.75,'out')]) if g>=40 else .02,on=on,chunk=1 if up>1 else 0)
    # the towel runs through the wiring
    if g<44: u=g/44.; P_=lambda t:(lambda a:CAMY.pr(V(a[0],a[1],-196))[0])(lp((-60,190,0),(-300,190,0),t/.3) if t<.3 else lp((-300,190,0),(-330,120,0),(t-.3)/.2) if t<.5 else lp((-330,120,0),(330,40,0),(t-.5)/.3) if t<.8 else lp((330,40,0),(150,240,0),(t-.8)/.2)); fx=Fx(); L=np.array([P_(max(0,u-.02*i)) for i in range(10)]); fx.ink(L,np.linspace(17,5,10),'#eafff4',220); im=lay(im,fx); im=glow(im,L[0][0],L[0][1],210,'#a8ffd8',.55)
    if g>=56: q=CAMY.pr(np.array([Q((150,120,-190))]))[0][0]; im=glow(im,q[0],q[1],430,'#a8ffd8',.16+.06*math.sin(g*.4)+.16*roar)
    fx=Fx()
    if 40<=g<84: r=random.Random(3); u=(g-40)/44.; [fx.blob([(x+math.cos(q)*s*1.5,y+math.sin(q)*s*.8) for q in np.linspace(0,5.4,8)],'#c89ab0',int(200*(1-u))) for x,y,s in[((960+r.uniform(-1,1)*(380+500*u)),r.uniform(690,800)-60*u,r.uniform(30,80)*(1+u)) for _ in range(18)]]
    if roar: q=CAMY.pr(np.array([Q((150,110,-190))]))[0][0]; [fx.ink(np.array([(q[0]+math.cos(a)*(330+(g*26+i*90)%420),q[1]+math.sin(a)*(250+(g*26+i*90)%420*.7)) for a in np.linspace(a0-.22,a0+.22,9)]),np.sin(np.linspace(.2,2.94,9))*10,'#d8ffe8',int(230*(1-((g*26+i*90)%420)/420.))) for i in range(4) for a0 in(-2.7,-2.2,-.9,-.4)]
    return gr(lay(im,fx),shake(f,98,14,26,4) if f>=98 else (jt*3*(40<=g<64),0))
CAMZ=Cam((0,112,330),(0,96,0),46)
@shot('t20',84)
def t20(f):
    """in order of courage"""
    g=two(f); im=bg('t20',lambda _:cv2.GaussianBlur(cworld(Cam((200,110,-900),(200,110,-3000),52),bld=0),(0,0),2.),CAMZ) if 0 else bg('t20',lambda _:cv2.GaussianBlur(cworld(Cam((-1500,120,300),(-2600,130,-1300),50),bld=0),(0,0),2.),CAMZ); m=Mod(); sh_=2.2*math.sin(g*2.4); i1=keys(g,[(8,260),(24,62,'out')]) if g>=8 else 300; i2=keys(g,[(30,360),(44,128,'out')]) if g>=30 else 400
    o=seat(m,-70,20,20,dict(towel=0,straw=0,Rh=(-16,50,32),Lh=(18,56,34),Rk='claw',Lk='pinch',Rf=(.8,.1,.5),Lf=(-.5,.3,.5),hea=(0,-6,0),face=dict(open=.42 if not 52<=g<56 else 0,look=(.1,.5)))); ncup(m,V(o['arm']['R'][2]),1.15,BRSR,'c2'); sticks(m,V(o['arm']['L'][2]),V(o['arm']['L'][2])+V(-6,10,12),'s2')
    st=abs(math.sin(g*.8))*6*(g<24); ghost(m,(-70+i1,st+1,-34),rot(-20),.96,g,dict(open=1.,es=1.25,look=(-.4+.08*sh_,.4),mo=2,wav=1),ROS,(-36+sh_*.4,60,28),(26,54,30),sq=.94,wave=.3,lab=0) if g>=8 else None
    if g>=30: heron(HE(dict(root=(0,74,0),R=(0,14,sh_*.6),Rh=(-46,84,24+sh_),Lh=(-20,96,30+sh_),Rk='claw',Lk='claw',hd=(-12+sh_,142,18),hea=(-16,-8,0),Rkn=(-.5,0,1),Lkn=(.5,0,1),bk=.25+.2*((g//2)%2),crest=.9,face=dict(open=1.,es=1.4,pup=.5,look=(-.3,.4),brow=(1.8,-.5))),-70+i2,-70,-16),m)
    im=show(im,m,CAMZ,LO(lw=5.)); fx=Fx()
    # a shadow gets there first
    if g>=52: u=E_('io',(g-52)/30.); im=(im.astype(np.float32)*np.array([1-.5*u,1-.45*u,1-.28*u],np.float32)).astype(np.uint8)
    if 30<=g<44: q=CAMZ.pr(V(-70+i2+60,30,0))[0]; [fx.ink(np.array([(q[0]+60+i*20,q[1]-i*150),(q[0]+380+i*20,q[1]-i*150)],float),8,'#f6ead2',170) for i in range(4)]
    return gr(lay(im,fx),shake(f,60,8,6,2) if 60<=f<68 else shake(f,74,12,8,3) if f>=74 else (0,0))
CAM21=Cam((40,74,700),(60,176,-200),52)
def backs(m,g,sh_=0,cap=1,x0=0,z0=430):
    """the three of them from behind"""
    capw(CA(dict(towel=0,straw=0,Rh=(-34,44,14),Lh=(34,44,14)),x0-70,z0,184),m) if 0 else capy(CA(dict(towel=0,straw=0,Rh=(-30,48,22),Lh=(34,40,14)),x0-70,z0,186),m) if cap else None
    ghost(m,(x0+2,1,z0+26),rot(176),.9,g,dict(open=1.),ROS,(-30+sh_,58,24),(30+sh_,58,24),sq=.93,wave=.2,lab=0); heron(HE(dict(root=(0,72,0),R=(0,12,sh_*.7),Rh=(-24,86,30),Lh=(24,86,30),Rk='claw',Lk='claw',hd=(sh_,140,16),crest=.9,Rkn=(-.5,0,1),Lkn=(.5,0,1),face=dict(open=1.,es=1.3)),x0+72,z0+44,186),m)
def t21dust(im,g,land,T,z):
    fx=Fx()
    if land and g-land<16: u=(g-land)/16.; c=CAM21.pr(V(T[0],0,z-80))[0]; k9=CAM21.F/max(60,(V(0,0,z)-CAM21.p)@CAM21.f); r=random.Random(land); [fx.blob([(x+math.cos(q)*s*1.5,yy+math.sin(q)*s*.8) for q in np.linspace(0,5.4,8)],'#c89ab0',int(210*(1-u))) for x,yy,s in[(c[0]+r.uniform(-1,1)*(420+300*u)*k9,c[1]-r.uniform(0,90)*k9*u,r.uniform(30,70)*(.5+u)*k9) for _ in range(18)]]
    return lay(im,fx)
@shot('t21',98)
def t21(f):
    """a building in a hurry"""
    g=two(f); im=bg('t21',lambda c:cworld(c,bld=0),CAM21); hops=((6,28,-900,-560),(34,56,-560,-190),(62,84,-190,150)); z=-900; y=0; sq_=0; land=None
    for a,b,z0,z1 in hops:
        if g>=a: u=min(1,(g-a)/(b-a)); z=z0+(z1-z0)*u; y=150*math.sin(u*3.1416)
        if g>=b: land=b
    tl=9*math.sin(g*.285); pit=-8*math.sin(max(0,min(1,((g-6)%28)/22.))*6.283) if g>=6 else 0; T=(-185,y,z); Rm=rot(6,pit,tl if y>1 else 0); fx=Fx(); c=CAM21.pr(V(0+T[0],0,z-300))[0]; k=CAM21.F/max(60,(V(0,0,z-300)-CAM21.p)@CAM21.f); fx.poly(ell_(c[0],c[1],430*k,70*k),'#1c1840',int(150-60*y/150.)); im=lay(im,fx)
    im,Q=haunted(im,CAM21,g,T,Rm,dict(op=1.,sl=.45,look=(-.2,-.3 if g>60 else 0),es=1.),1.6,jaw=.55+.45*(y>40),on=0,chunk=1 if y>1 else 0); im=t21dust(im,g,land,T,z); m=Mod(); jb=(6*math.exp(-(g-land)/3.)*((g//2)%2*2-1) if land and g-land<14 else 0); i0=m.snap(); backs(m,g,2.*math.sin(g*2.4)); (shift(m,i0,(0,max(0,16*math.exp(-(g-land)/2.5)*math.sin((g-land)*.8)),0)) if land and g-land<10 else None); im=show(im,m,CAM21,LO(lw=4.8)); fx=Fx()
    im=lay(im,fx); return gr(im,shake(f,land,int(8+10*(land>=56)+8*(land>=84)),12,land) if land else (0,0))
CAM22=Cam((-26,112,650),(-14,136,-100),50)
@shot('t22',132)
def t22(f):
    """somebody has to clean it"""
    g=two(f); im=bg('t22',lambda c:cworld(c,bld=0),CAM22); m=Mod(); BT=V(40,0,40); inn=g>=70; ch=g>=100
    hop=E_('io',(g-100)/10.) if ch else 0; T=(BT[0]-250*hop,BT[1]+170*math.sin(min(1,hop)*3.1416)*(g<112)+(0 if g<112 else 0),BT[2]+120*hop); pit=6*math.sin(g*.3)*(g<60)+(keys(g,[(100,0),(106,-10,'io'),(112,12,'in'),(120,0,'io')]) if ch else 0); jt=((g//2)%2*2-1)*1.2*(g<60)
    lk=(-.5,-.6) if g<40 else (keys(g,[(40,-.5),(66,.2,'io')]),-.8) if g<72 else (0,-.9) if g<86 else (-1.,-.7); im,Q=haunted(im,CAM22,g,(T[0]+jt,T[1],T[2]),rot(0,pit,0),dict(op=1. if not 74<=g<78 else 0,sl=.45 if g<56 else 0. if g<98 else .4,look=lk,es=1.+.15*(56<=g<98)),1.4 if g<40 else .3,jaw=1. if g<36 else .5 if g<100 else 1. if g<112 else .9,on=0,chunk=1 if T[1]>1 else 0)
    # cup down, scrubbing brush up, ghost by the hand, in
    k_=keys(g,[(0,0),(10,1,'io')]); u=keys(g,[(26,0),(72,1,'io')]) if g>=26 else 0; X,Z=-150+(BT[0]+150+150)*u,250-300*u; w_=math.sin(g*.55)*(26<=g<72); yaw=keys(g,[(0,30),(20,30),(28,150,'io')])
    if g<74:
        pc=dict(towel=0,straw=0,root=(0,52+1.6*abs(w_),0),R=(0,0,3*w_),Ra=(-15,7+7*max(0,w_),14*w_),La=(15,7+7*max(0,-w_),-14*w_),Rh=(-30,50,24) if g>=14 else lp((-20,54,34),(-30,20,34),k_),Lh=(50,46,-8) if g>=20 else (30,40,20),Rk='fist',Lk='fist',face=dict(open=.42,look=(.3,.2))); o=capy(CA(pc,X,Z,yaw),m)[1]; w=V(o['arm']['R'][2])
        if g>=14: m.box(w+rot(yaw)@V(-2,4,10),rot(yaw,-20,0),(8,4,16),2,CARYD,'bs','b',None,0); [m.cone(w+rot(yaw)@V(-2+a*5,-1,10+b_*9),w+rot(yaw)@V(-2+a*5,-11,10+b_*9),2.6,3.2,TOWW,'bs',(a,b_),None,0) for a in(-1,1) for b_ in(-1,0,1)]
        gx,gz=X-74+30*u,Z+36+20*(1-u); ghost(m,(gx,1+5*abs(math.sin(g*.9))*(g>=26),gz),rot(24 if g<26 else 160),.92,g,dict(open=1.,es=1.2,look=(.3,.4),mo=2,wav=1),ROS,(-34,52,16),(36,56,8) if g<20 else tuple(rot(-(160 if g>=26 else 24))@(V(o['arm']['L'][2])-V(gx,1,gz))/.92),sq=.95,wave=.6*(g>=26),lab=0)
        if g>=10: ncup(m,V(-196,5,262),1.15,BRSR,'c2')
    else: ncup(m,V(-196,5,262),1.15,BRSR,'c2')
    # and somebody who'd rather wait outside
    if g<112:
        tp=keys(g,[(76,0),(98,-60,'io')]) if g>=76 else 0; s9=math.sin(g*.8)*(76<=g<98); q=dict(root=(0,82 if g<76 else 78,0),R=(0,0 if g<76 else 8,0),Rh=(-24,92,24),Lh=(24,92,24),Rk='claw',Lk='claw',hd=(0,164,14),hea=(20,0,0) if g<76 else (-30,0,0) if g<92 else (keys(g,[(92,-30),(97,24,'snap')]),-30,0),crest=.4+.6*(g>=92),bk=0 if g<96 else .9,Ra=(-10+12*s9,10+16*max(0,s9),0),La=(10+12*s9,10+16*max(0,-s9),0),face=dict(open=1.,es=1.1,look=(.7,0),brow=(1.,-.2)) if g<76 else dict(open=.8,look=(-.7,0),brow=(.5,0)) if g<92 else dict(open=1.,es=1.6,pup=.45,look=(.3,.9),brow=(2.,-.6)))
        heron(HE(q,-262+tp,150,24 if g<76 else -30 if g<92 else 14),m)
    if g>=112: pass
    # who has walked in is inside
    im=show(im,m,CAM22,LO(lw=4.6)) if g<106 else two_order(im,m,CAM22,g,T,pit); fx=Fx()
    if g>=112: u9=min(1,(g-112)/16.); c=CAM22.pr(V(T[0],0,T[2]-60))[0]; r=random.Random(5); [fx.blob([(x+math.cos(q)*s*1.5,yy+math.sin(q)*s*.8) for q in np.linspace(0,5.4,8)],'#c89ab0',int(210*(1-u9))) for x,yy,s in[(c[0]+r.uniform(-1,1)*(600+300*u9),c[1]+60-r.uniform(0,90)*u9,r.uniform(40,90)*(.5+u9)) for _ in range(20)]] if u9<1 else None
    return gr(lay(im,fx),shake(f,112,20,14,3) if f>=112 else (0,0))
def two_order(im,m,cam,g,T,pit):
    """it comes down over him"""
    im=show(im,m,cam,LO(lw=4.6)); return haunted(im,cam,g,T,rot(0,pit,0),dict(op=1.,sl=.45,look=(0,-.9)),1.4,jaw=1. if g<112 else .9,on=0,chunk=1 if T[1]>1 else 0)[0]
CAM23=Cam((0,112,330),(0,104,-120),52)
@shot('t23',136)
def t23(f):
    """inside, it's only laundry"""
    g=two(f); im=bg('t23',lambda c:ctun(c,dk=.5),CAM23); m=Mod(); gl9=.30+.08*math.sin(g*.3); at=keys(g,[(24,0),(44,1,'io'),(52,.75,'io'),(60,1.25,'snap')]) if g>=24 else 0; sp=1.2 if g<72 else 1.2+ (g-72)*.04
    for s,c in((-1,(BRSR,BRST)),(1,(BRSB,TOWW))): roller(m,s*112,-150,s*g*sp,190,32,c,'ro%d'%s)
    # it coils down from the ceiling, very big
    hd=V(4+14*math.sin(g*.12),158+8*math.sin(g*.2)-14*at,-130+170*at) if g<92 else V(0,112,-60); hr=1.7+.5*at; big=60<=g<76; L=[tuple(hd)]+[tuple(V(math.sin(i*.9+g*.09)*(30+i*7)*(1-.1*at),lerp_(hd[1]+8,212,i/9.),lerp_(hd[2]-16,-300,i/9.))) for i in range(1,10)]
    if g<104: scarf(m,L,1,dict(open=1.,slant=.45,look=(0,-.3),mw=5+3*big,mh=3.5+4*big,es=1.+.1*big),k=1.6,tag='sf',F=V(0,-.15,1),hr=hr/1.6)
    # him, her, and a brush
    ps=keys(g,[(78,0),(90,1,'io')]) if g>=78 else 0; run=keys(g,[(90,0),(104,1,'in')]) if g>=90 else 0; wd=big*1.; sh_=2.2*math.sin(g*2.4)*(g<84)
    o=capy(CA(dict(towel=0,straw=0,Rh=(-30,48,22),Lh=(34,44,14) if g<72 else lp((34,44,14),(50,64,34),min(1,ps*1.4)),Lk='open',Rk='fist',Lf=(.3,.3,1) if g>=72 else None,hea=(0,-6*wd,0)),-88,112,168),m)[1]; w=V(o['arm']['R'][2]); m.box(w+V(2,4,-10),rot(172,-20,0),(8,4,16),2,CARYD,'bs','b',None,0)
    gp=lp((74,1,120),(0,26,-40),run); br=g>=84; ghost(m,(gp[0]+sh_,gp[1]+4*abs(math.sin(g*.8))*(90<=g<104),gp[2]),rot(188-10*run),.92,g,dict(open=1.),ROS,lp((-28,60,26),(-46,92,26),run),lp((28,60,26),(46,92,26),run),sq=.92+.08*run,wave=.3+run,lab=0)
    if g<104: im=show(im,m,CAM23,LT(lw=5.,pal=tint(PALT,(.72,.80,.98),(.52,.58,.92)))); im=hal(im,CAM23,hd,560+200*big,gl9+.15*big)
    else: im=show(im,m,CAM23,LT(lw=5.,pal=tint(PALT,(.72,.80,.98),(.52,.58,.92)))); im=hal(im,CAM23,(0,110,-40),520,.4)
    fx=Fx()
    if big: q=CAM23.pr(hd)[0]; [fx.ink(np.array([(q[0]+math.cos(a)*(240+(g*30+i*110)%440),q[1]+math.sin(a)*(200+(g*30+i*110)%440*.7)) for a in np.linspace(a0-.2,a0+.2,9)]),np.sin(np.linspace(.2,2.94,9))*10,'#d8ffe8',int(230*(1-((g*30+i*110)%440)/440.))) for i in range(4) for a0 in(.4,1.1,2.0,2.7,-.3,-2.8)]
    if g>=102:                                             # soap, a lot of it
        r=random.Random(9); u=(g-102)/34.; L=[]
        for i in range(26): a=r.uniform(0,6.283); rr=r.uniform(.1,1); t=max(0,min(1,u*2.4-r.random()*.7)); L.append((960+math.cos(a)*rr*(300+700*u),560+math.sin(a)*rr*(200+420*u)-60*u,(60+170*r.random())*t*(1+.8*u))) if t>.05 else None
        puffs(fx,L,('#ffe9f0','#eeb0c8'))
    return gr(lay(im,fx),((f%3-1)*4*(60<=g<76)+((f//2%2*2-1)*3 if g>=104 else 0),(f//2%2*2-1)*4*(60<=g<76)),vig=.36)
def lerp_(a,b,t): return a+(b-a)*t
@shot('t24',74)
def t24(f):
    """and back"""
    g=f; cam=Cam((0,104,196),(0,98,0),46); im=bg('t24',lambda c:cv2.GaussianBlur(ctun(Cam((30,120,260),(20,100,-300),54),dk=.62),(0,0),3.),cam); t=E_('io',(g-14)/38.) if g>=14 else 0; MT=ROS if t<.6 else WHT; P_=lpal(PALT,{PNK:(PNK,SHT,t),PNKB:(PNKB,SHTB,t)}); m=Mod(); a=-g*32.
    ghost(m,(0,24+4*math.sin(g*.7),0),rot(a%360,0,5*math.sin(g*.5)),1.12,g,dict(open=0,mo=2,wav=1) if g<34 else dict(open=1.,mo=2,smile=.6,es=1.1),MT,(-44,96,12),(44,96,12),wave=2.2,hem=1.05,lab=0)
    th=np.linspace(0,1,40); rr=48-6*math.sin(g*.4); L=[V(math.sin(u*14+math.radians(a)*-1.3)*rr,34+u*88+4*math.sin(g*.6+u*8),math.cos(u*14+math.radians(a)*-1.3)*rr) for u in th]; al9=max(0,1-t*1.5)
    if al9>.1: scarf(m,[tuple(p) for p in L[::-3]],1,dict(open=1. if g<20 else .6,slant=.45 if g<20 else -.3,mw=5,mh=4.),k=1.1,tag='tw9',F=V(L[-1])*V(1,0,1))
    else: m.chain(L,[6.2]*40,SCW,'tw9','r',None,0); [m.cone(L[i],L[i]+nz(L[i]-L[j])*13,7,7,SCWB,'tw9',('e',i),None,0,cap=1.) for i,j in((0,1),(-1,-2))]
    im=show(im,m,cam,LT(pal=P_,lw=5.,ground=None)); im=hal(im,cam,(0,100,0),600,.45*(1-abs(t-.5)*1.6)); fx=Fx(); r=random.Random(2)
    for i in range(64): u=(g*.06+r.random())%1; q=r.uniform(0,6.283); x=960+math.cos(q)*(200+u*800); y=560+math.sin(q)*(230+u*440)+90*u*u; s=r.uniform(14,50)*(1-u*.4)*(1+.6*t); fx.poly(ell_(x,y,s+4,s+4,13),'#d87898'); fx.poly(ell_(x,y,s,s,13),'#ffb4c6'); fx.poly(ell_(x-s*.3,y-s*.34,s*.26,s*.18,9),'#ffffff')
    for k in range(5): q=-g*.55+k*1.256; fx.ink(np.array([(960+math.cos(q+v)*(560+30*k),540+math.sin(q+v)*(380+20*k)) for v in np.linspace(0,.9,14)]),np.sin(np.linspace(.1,3.05,14))*10,'#d8ffe8' if k%2 else '#ffffff',190)
    return gr(lay(im,fx),((f%4-1.5)*2,((f//2)%2*2-1)*2.5))
CAM25=Cam((60,110,640),(70,140,-200),50)
@shot('t25',138)
def t25(f):
    """something it ate"""
    g=two(f); im=bg('t25',lambda c:cworld(c,bld=0),CAM25); hc=[h for h in(16,34,50) if h<=g<h+8]; j=math.sin(min(1,(g-hc[0])/8.)*3.1416) if hc else 0; dn=g>=60; y=keys(g,[(0,0),(60,0),(64,14,'out'),(68,0,'in'),(70,6,'out'),(72,0,'in')]) if dn else 34*j; tl=keys(g,[(0,-3),(60,-3),(69,3,'io'),(74,-2,'io')]) if dn else 3*math.sin(g*.3); T=(0,y,0); Rm=rot(0,4*j,tl)
    fc=dict(op=1.,sl=0 if g<50 else -.2,look=(0,-.5+.5*j),es=1.+.25*j) if g<60 else dict(op=max(0,1-(g-60)/6.),sl=-.35,look=(0,-.6)) if g<72 else dict(op=2.,es=.001)
    im,Q=haunted(im,CAM25,g,T,Rm,fc,.4,jaw=.8+.2*j if g<60 else max(.02,.8-(g-60)/14.),on=1 if g>=74 and not 77<=g<79 else 0,chunk=1 if y>1 else 0) ; fx=Fx()
    # bubbles from the mouth, then the rest
    r=random.Random(6); c=CAM25.pr(np.array([Q((150,100,-190))]))[0][0]; [fx.poly(ell_(c[0]+r.uniform(-90,90)+20*math.sin(g*.2+i),c[1]-60-((g*5+i*47)%360),q,q),'#d87898' if k==0 else '#ffb4c6') for i in range(9) for k,q in((0,9+i%4*5+4),(1,9+i%4*5))] if g<60 else None
    fl=keys(g,[(72,0),(86,1.,'out'),(138,1.12)]) if g>=72 else 0; L=[]; r=random.Random(11)
    if g>=72:
        for i in range(34): a=(i+.5)/34*2-1; p=CAM25.pr(V(150+a*(130+300*fl)-60*fl,r.uniform(4,50)*(1-.4*abs(a))*fl,-190+380*fl*r.uniform(.2,1)))[0]; L.append((p[0]+6*math.sin(g*.2+i),p[1]+4*math.sin(g*.17+i*2),r.uniform(50,100)*min(1,fl*1.4)*max(.35,1-(max(0,g-104)/60.)))) 
    m=Mod(); hid=[]
    if g>=74:
        u=keys(g,[(74,0),(92,1,'out')]); i0=m.snap(); seat(m,0,0,0,dict(towel=1,straw=1,face=dict(open=.42 if not 104<=g<108 else 0),hea=(0,0,0))); recolor(m,i0,{TOWL:SCW,TOWW:SCWB}); turn9(m,i0,rot(-14),(0,0,0)); shift(m,i0,(150-130*u,24*math.sin(u*3.14)+16*max(.0,1-max(0,g-100)/30.),-170+330*u))
        gy=keys(g,[(80,-60),(104,54,'out'),(138,60)]) if g>=80 else -60; ghost(m,(196,gy+5*math.sin(g*.13),60),rot(-8),1.12,g,dict(open=0 if g<108 else 1.,froh=1,mo=2,smile=1.),WHT,lp((-40,46,16),(-46,90,20),E_('io',(g-96)/14.) if g>=96 else 0),lp((40,46,16),(46,90,20),E_('io',(g-96)/14.) if g>=96 else 0),lab=0) if g>=84 else None
    im=lay(im,fx); fx=Fx(); bk_=[p for i,p in enumerate(L) if i%2]; fr_=[p for i,p in enumerate(L) if not i%2]; puffs(fx,bk_,('#ffd4e0','#ee9cb8')) if bk_ else None; im=lay(im,fx); im=show(im,m,CAM25,LO(lw=4.8,ground=None)) if m.P else im; fx=Fx(); puffs(fx,fr_,('#ffd4e0','#ee9cb8')) if fr_ else None
    if 112<=g<130: q=CAM25.pr(V(196+(24 if g<120 else -20),gy+(120 if g<120 else 60),90))[0]; glint(fx,q,130*(1-abs((g-112)%8-4)/5.))
    return gr(lay(im,fx),shake(f,66,14,12,2) if 66<=f<82 else (0,-int(10*j)))
CAM26=Cam((0,118,260),(0,110,-20),46)
@shot('t26',118)
def t26(f):
    """the way it is supposed to be done"""
    g=two(f); im=bg('t26',lambda _:cv2.GaussianBlur(cworld(Cam((80,130,360),(120,140,-200),52)),(0,0),2.6),CAM26); m=Mod(); bo=g>=84; b=keys(g,[(10,0),(20,1,'io'),(32,1),(40,0,'io')]) if 10<=g<40 else 0; inh=keys(g,[(66,0),(80,1,'io'),(84,1)]) if g>=66 else 0; u=keys(g,[(84,0),(88,1.08,'out'),(92,1.,'io')]) if bo else 0; hm=[h for h in(48,56) if h<=g<h+5]; c=1-(g-hm[0])/5. if hm else 0
    if bo:
        d=min(1,u); im=(im.astype(np.float32)*np.array([1-.75*d,1-.72*d,1-.5*d],np.float32)).astype(np.uint8); fx=Fx(); [fx.poly([(960,500),(960+math.cos(a)*1500,500+math.sin(a)*1500),(960+math.cos(a+w)*1500,500+math.sin(a+w)*1500)],'#3c3a86',150) for a,w in[(i/22*6.283+.1*((g//2)%2),.10+.05*(i%3)) for i in range(22)]]; im=lay(im,fx)
    k=1.*(1-.16*inh)+2.15*u; jt=((g//2)%2*2-1)*3*bo*(g>=90); fc=dict(open=0 if g<8 else 1.,froh=1,look=(0,-.5*b),mo=2,smile=1.) if g<42 else dict(open=0,mw=4+3*c,mh=4+3*c) if hm else dict(open=.7,look=(0,.2),mo=2) if g<62 else dict(open=1.,look=(-.8 if g<66 else .8,0),mo=2) if g<72 else dict(open=0,mo=2) if not bo else dict(open=1.,es=1.15,slant=.25,mw=11,mh=15)
    ghost(m,(jt,26*(1-u)-120*u+6*math.sin(g*.13)*(1-u),0-30*u),rot(0,24*b+10*c-6*inh,0),k,g,fc,WHT,lp(lp((-40,46,16),(-10,52,38),b),(-46,112,22),u),lp(lp((40,46,16),(40,40,10),b),(46,112,22),u),sq=1-.10*inh+.06*u,lab=0,wave=1+u)
    im=show(im,m,CAM26,LO(lw=5.+2.5*u,ground=None)); im=glow(im,960,430,900,'#c8d8ff',.22*u) if bo else im; fx=Fx()
    if g<8: glint(fx,(960+150,300),130*(1-g/8.))
    return gr(lay(im,fx),shake(f,84,30,30,5) if bo else (0,0),vig=.18+.2*u)
@shot('t27',92)
def t27(f):
    """he has heard louder ones"""
    g=two(f); im=bg('t16',lambda _:cv2.GaussianBlur(cworld(Cam((60,110,340),(60,120,-200),52)),(0,0),2.4),CAMQ); m=Mod(); w=g<30; j=((g//2)%2*2-1); i0=m.snap(); q={**SIT,'towel':0 if w else 1,'straw':0,'Rh':(-16,50,32),'Lh':(18,56,34) if not 60<=g<70 else (9,66,42),'Rk':'claw','Lk':'pinch','Rf':(.8,.1,.5),'Lf':(-.5,.3,.5),'Rp':(0,0,-1),'Lp':(0,0,-1),'hea':(j*1.5*w,-6*w+(6 if 74<=g<80 else 0),0),'face':dict(open=.24 if w else .42 if not(36<=g<40 or 44<=g<48) else 0,look=(0,.1),bend=.12*((g//5)%2)*(g>=70),mouth='flat')}
    bucket(m,(0,0,0)); o=capy(CA(q,0,0,-4),m)[1]; h=o['f']; ncup(m,V(o['arm']['R'][2]),1.15,BRSR,'c2'); sticks(m,V(o['arm']['L'][2]),V(o['arm']['L'][2])+V(-8,8,14),'s2')
    if w: [m.chain([h(s*13,33,16)]+[tuple(V(h(s*16+s*t*20+3*math.sin(g*.9+t*7),34+6*math.sin(t*9-g*1.1),14-t*70)) ) for t in np.linspace(.1,1,8)],[5.4]*9,TOWL,'twx',s,None,0) for s in(-1,1)]; m.chain([h(math.sin(a)*22,33+2*math.cos(a),2+math.cos(a)*21) for a in np.linspace(-2.6,2.6,15)],[5.4]*15,TOWL,'twx','r',None,0)
    recolor(m,i0,{TOWL:SCW,TOWW:SCWB})
    # a noodle that changed its mind
    if g<62: r=o['h']; m.chain([r(-14+i*4+0,37+4*math.sin(i*.9),4+6*math.sin(i*.6)) for i in range(4)]+[r(3,36,16),r(4+1.5*math.sin(g*.3),30,20),r(5+3*math.sin(g*.3),20,34),r(6+4*math.sin(g*.3),10,38)],[1.7]*8,STAR9,'nu','n',None,0)
    im=show(im,m,CAMQ,LO(lw=5.2,ground=None)); fx=Fx()
    if w: r=random.Random(g//2); [fx.ink(np.array([(x+a*420,y+(y-520)*.35*a) for a in np.linspace(0,1,9)] if x>960 else [(x-a*420,y+(y-520)*.35*a) for a in np.linspace(0,1,9)]),np.sin(np.linspace(.1,3.0,9))*8,'#eef4ff',220) for x,y in[(r.choice((r.uniform(200,760),r.uniform(1160,1700))),r.uniform(60,1000)) for _ in range(15)]]
    return gr(lay(im,fx),((f%3-1)*5*w,(f//2%2*2-1)*5*w))
@shot('t28',96)
def t28(f):
    """the tip"""
    g=two(f); im=sill9(bg('s7',jarbg,CAMJ)); m=Mod(); jar(m,(-8,2,0),1.55,4); hn=lp((60,96,8),(4,62,8),keys(g,[(0,0),(14,1,'io'),(24,1),(38,-.4,'in')])) if g<38 else (90,130,8); m9=Mod(); iN=g>=26; bx=(4,hn[1]-12,14) if not iN else keys(g,[(26,V(4,54,14)),(38,V(2,16,22),'in'),(42,V(2,20,22),'out'),(46,V(2,16,22),'in')]); sc=g>=42
    if g<38: h=V(hn); [m.chain([h+V(46,30,-6),h+V(20,14,-2),h],[15,11,7.4],SHT,'ghx','a',(gq:=m.grp()),0),m.ell(h+V(-3,-5,1),np.eye(3),(6.4,8.6,6),SHT,'ghx','a',gq,4)]
    starp(m9,(-15 if not sc else -17+.8*math.sin(g*2.4),16+(3*abs(math.sin(g*.6)) if g>=42 and g<60 else 0),17),rot(0,0,4 if not sc else 12),.62 if not sc else .56); ghost(m9,(bx[0],bx[1]-6,bx[2]),rot(-6,0,3*math.sin(g*.3)),.15,g,dict(open=1.,es=1.3,look=(0,0) if g<50 or g>76 else (-.8,0),mw=5,mh=6) if g<50 or 56<=g<64 else dict(open=1.,look=(-.5,0),mo=2,smile=1.,es=1.2),WHT,(-44,100,20) if 56<=g<64 else (-40,46,16),(44,100,20) if 56<=g<64 else (40,46,16),lab=0)
    im=show(im,m,CAMJ,LO(ground=2.,lw=5.4)); im=show(im,m9,CAMJ,LO(ground=None,lw=3.6,pal=PALW)); q=CAMJ.pr(V(-8,20,16))[0]; im=glow(im,q[0],q[1],300,'#fff0b0',.14); fx=Fx()
    if 26<=g<34: c=CAMJ.pr(V(-8,48,14))[0]; ploing(fx,c[0],c[1],150+10*(g-26),9,8,'#eef4ff')
    if 56<=g<64: c=CAMJ.pr(V(-2,24,20))[0]; ploing(fx,c[0],c[1],100+8*(g-56),9,7,'#eef4ff')
    return gr(lay(im,fx))
def pinkheron(p,m): i0=m.snap(); r=heron(p,m); recolor(m,i0,PNKMAP); return r
CAM29=Cam((120,124,350),(118,108,-160),48)
def bubs(fx,cam,g,L,c=('#ffd4e0','#ee9cb8')): puffs(fx,[(*cam.pr(V(x,y,z))[0],r*(1+.03*math.sin(g*.2+x))) for x,y,z,r in L],c)
FOAM=[(20,4,-20,30),(44,3,30,22),(196,3,20,26),(262,5,-30,40),(232,3,50,20),(-20,3,60,24),(330,4,30,34),(120,2,80,18)]
@shot('t29',168)
def t29(f):
    """where was he, actually"""
    g=two(f); im=bg('t29',cworld,CAM29); m=Mod(); fx=Fx(); bubs(fx,CAM29,g,FOAM); im=lay(im,fx); z=keys(g,[(24,-560),(84,-30,'lin' if 0 else 'io')]) if g>=24 else -600; wl=24<=g<84; sees=g>=126
    p=hwalk(g*1.0,18,.8) if wl else dict(root=(0,86,0),hd=(0,168,12)); p.update(Rh=(-12,92,30),Lh=(16,98+4*math.sin(g*.8)*(g<100),34),Rk='claw',Lk='pinch',crest=.15,face=dict(open=.8,look=(.2*math.sin(g*.5),-.8),brow=(-.2,.5))); p['hea']=(0,22,0)
    if g>=92: p.update(hea=(keys(g,[(92,0),(98,44,'snap')]),keys(g,[(92,22),(98,0,'snap')]),0),face=dict(open=.7,look=(.6,0),brow=(.6,0)))
    if sees: u=keys(g,[(126,0),(130,1.2,'snap'),(136,1.,'io')]); p.update(crest=.15+.9*u,bk=.35*u,hd=(-4*u,170+4*u,10),hea=(40,0,0),face=dict(open=1.,es=1+.7*u,pup=.4,look=(.5,0),brow=(2.*u,-.5)),Lh=lp((16,98,34),(30,134,40),E_('io',(g-138)/12.) if g>=138 else 0),Lk='pinch' if g<138 else 'open',Lf=None if g<138 else (.1,1,.1),Lp=(0,0,-1) if g<138 else (-.4,0,-1))
    if g>=24:
        q=HE(p,116,z,0 if g<92 else keys(g,[(92,0),(98,20,'io')])); o=pinkheron(q,m)[1]; yw9=q['R'][0]; pad(m,V(o['arm']['R'][2])+rot(yw9)@V(9,10,3),rot(yw9)@rot(0,-30,0)@rot(180),1)
        for i in range(5): m.ell(V(116+(i*37%60-30),2+(i*7%4),z-10-i*16),np.eye(3),(7,5,7),PNK,'fo%d'%i,'f',None,0) if wl else None
    mir=keys(g,[(108,0),(118,1,'io')]) if g>=108 else 0; pc=dict(towel=1,straw=1,sw=2*math.sin(g*.2)*(g<60),Rh=lp((-30,44,20),(-52,96,22),mir),Rk='relax' if mir<=0 else 'fist',Lh=(28,44,20),hea=(keys(g,[(8,0),(16,-30,'io'),(60,-30),(70,-46,'io')]) if g>=8 else 0,0,0),face=dict(open=.42 if not(56<=g<60 or 100<=g<104 or 112<=g<115) else 0,look=(-.5,.1) if g>=8 else (0,0))); o2=capw(CA(pc,238,24,-14),m)[1]
    if mir>.3: w=V(o2['arm']['R'][2]); ax=nz(V(-1,.05,.42)); m.cone(w+V(0,2,0),w+V(0,14,0),2,2,CHR9,'mir','s',None,0); m.cone(w+V(0,34,0)-ax*1.5,w+V(0,34,0)+ax*1.5,22,22,CHR9,'mir','r',None,0,cap=1); m.cone(w+V(0,34,0)+ax*1.4,w+V(0,34,0)+ax*2.2,18.4,18.4,GLAS,'mir','g',None,0)
    im=show(im,m,CAM29,LO(lw=4.8)); fx=Fx()
    if 130<=g<140: c=CAM29.pr(V(112,176,z))[0]; ploing(fx,c[0],c[1],210+12*(g-130),13,10)
    if 118<=g<126 and mir>.9: c=CAM29.pr(w+V(-8,40,10))[0]; glint(fx,c,90*(1-abs(g-121)/5.))
    return gr(lay(im,fx),shake(f,130,8,8,2) if 130<=f<140 else (0,0))
CAM30=Cam((30,120,540),(30,120,-60),43)
def shades(m,o,up=0.,tag='sg'):
    h=o['h']; R=o['Rh']; dy=up*9
    for s in(-1,1): m.ell(h(s*8.2,9+dy,11.5-up*2),R@rot(s*16,0,0),(8.6,6.8,3.2),PUPL,tag,('l',s),None,0); m.ell(h(s*8.2-2.4,11.4+dy,14.6-up*2),R@rot(s*16,0,0),(2.2,1.4,.8),EYEW,tag,('g',s),None,0)
    m.cone(h(-4,10+dy,13.5-up*2),h(4,10+dy,13.5-up*2),1.5,1.5,PUPL,tag,'b',None,0)
def heart(fx,x,y,s,c,a=255): L=[(x+s*1.6*math.sin(t)**3,y-s*.1*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0,6.283,33)[:-1]]; fx.poly([(x+(p-x)*1.18,y+(q-y)*1.18) for p,q in L],INK9,a); fx.poly(L,c,a)
@shot('t30',184)
def t30(f):
    """somebody's type"""
    g=two(f); im=bg('t30',cworld,CAM30); m=Mod(); cx=keys(g,[(20,-760),(64,-30,'out'),(128,-14),(176,900,'in')]) if g>=20 else -900; stop=60<=g<130; bb=1.2*math.sin(g*1.4)*(1 if not stop else .4); leg=keys(g,[(182,0),(200,1,'io')]) if g>=182 else 0; fx=Fx(); bubs(fx,CAM30,g,[(x,y,z-60,r*.8) for x,y,z,r in FOAM]); im=lay(im,fx)
    lk=(max(-1,min(1,(cx-60)/300.)),-.2); nd=keys(g,[(128,0),(134,1,'snap')]) if g>=128 else 0
    p=dict(root=(0,86,0),hd=(0,170+3*leg,10),Rh=(-30,74,12),Lh=(30,74,12),hea=(34*lk[0]*(g<182),0,0) if g<190 else (0,0,0),crest=.3 if g<100 else .6,bk=0 if g<100 else .25*(g<150),face=dict(open=1.,es=1.15 if g<100 else 1.4 if g<150 else 1.,look=(lk[0]*.8,-.2) if g<182 else (0,-.9) if g<196 else (0,0),brow=(1.,-.2) if g<150 else (.3,0)),La=lp((10,10,0),(-2,62,-8),leg),Lkn=(.9*leg+.2,0,1-1.2*leg),Lft=(14,60*leg,0))
    pinkheron(HE(p,96,-40,0),m); capw(CA(dict(towel=1,straw=1,sw=2*math.sin(g*.2),hea=(24*lk[0]*(g<182) if g<200 else -30,0,0),face=dict(open=.42 if not(84<=g<88 or 208<=g<212) else 0,look=(lk[0]*.5,-.1) if g<200 else (-.6,-.3 if g>=206 else 0))),206,-44,0),m); im=show(im,m,CAM30,LO(lw=4.6)); m=Mod()
    if -800<cx<880:
        i0=m.snap(); beetle(m,cx,150,90,1.18,g,bb,1.,0,tag='fc',blink=0); recolor(m,i0,{CARY:MINT,CARYD:BRSB})
        up=keys(g,[(76,0),(84,1,'io'),(110,1),(118,0,'io')]) if 76<=g<118 else 0; ks=92<=g<112; w9=88<=g<104
        s=dict(root=(0,98+bb,0),R=(0,0,0),hd=(0,182+bb,12),hea=(0,0,0) if g<60 else (-90+0,2,0) if g<128 else (0,0,0),Rh=(-20,116,40),Lh=(14,118,40),Rk='fist',Lk='fist',Ra=(-9,40,30),La=(9,40,30),crest=.9,face=dict(open=1. if not w9 else 1.,look=(0,0),brow=(.4,-.4)),bk=.0 if not ks else .25)
        if stop: s['hea']=(keys(g,[(60,0),(70,-62,'io'),(120,-62),(128,0,'io')]) if g<128 else 0,0,0)
        if 76<=g<118: s['Lh']=lp((14,118,40),(22,176,24),up) if g<92 or g>=110 else (14,166,44) if g<98 else keys(g,[(98,(14,166,44)),(106,(60,150,40),'out')]); s['Lk']='pinch' if g<92 else 'open'
        if g>=134: s['Rh']=(-46,176,-10+20*math.sin(g*.7)) ; s['Rk']='open'; s['Rf']=(0,1,0)
        o=pinkheron(HE(s,cx-22,150,90 if not stop else 90),m)[1]; shades(m,o,up); im=show(im,m,CAM30,LO(lw=4.8))
    fx=Fx()
    if 98<=g<130: t=(g-98)/32.; a=CAM30.pr(V(cx+10,190,190))[0]; b=CAM30.pr(V(96,172,-30))[0]; q=a+(b-a)*min(1,t*1.25)+np.array([0,-110*math.sin(min(1,t*1.25)*3.14)]); heart(fx,q[0],q[1],24+10*t,'#ff6a88',int(255*min(1,(1-t)*4)))
    if 20<=g<60 or g>=132: c=CAM30.pr(V(cx-100,24,150))[0]; [fx.poly(ell_(c[0]-(24+i*40),c[1]-10*i+5*math.sin(g+i),12+6*i,10+5*i),'#e6dcec',150-36*i) for i in range(4) if (g//3+i)%3]
    im=lay(im,fx)
    return gr(im)
CAM31=Cam((130,112,330),(140,104,-40),44)
@shot('t31',104)
def t31(f):
    """it does have something"""
    g=two(f); im=bg('t31',cworld,CAM31); m=Mod(); leg=keys(g,[(20,0),(30,.25,'io'),(36,.2),(50,1.,'io')]) if g>=20 else 0; fx=Fx(); bubs(fx,CAM31,g,[(x,y,z-60,r*.7) for x,y,z,r in FOAM]); im=lay(im,fx)
    p=dict(root=(0,86,0),R=(0,0,-2*leg),hd=(2*leg,170+4*leg,10),Rh=(-30,74,12),Lh=(30,74,12),hea=(keys(g,[(0,42),(12,42),(20,0,'io')]) if g<62 else keys(g,[(62,0),(68,34,'snap')]),0,0),crest=.4,bk=0,face=dict(open=1.,es=1.1,look=(.5,0),brow=(1.,-.2)) if g<18 else dict(open=1.,look=(.1,-.95),brow=(.6,0)) if g<52 else dict(open=.55,look=(0,.0),brow=(.5,0)) if g<62 else dict(open=1.,es=1.1,look=(.7,0),brow=(-.4,1.)),La=lp((10,10,0),(-2,60,-4),leg),Lkn=(.9*leg+.2,0,1-1.2*leg),Lft=(14,60*leg,0))
    pinkheron(HE(p,86,-40,0),m); capw(CA(dict(towel=1,straw=1,sw=2*math.sin(g*.2),hea=(keys(g,[(0,30),(30,30),(40,-34,'io'),(76,-34),(84,0,'io')]),keys(g,[(36,0),(42,16,'io'),(50,0,'io')]) if 36<=g<50 else 0,0),face=dict(open=.42 if not(56<=g<60 or 88<=g<91) else 0,look=(.4,0) if g<32 else (-.5,-.8) if g<48 else (-.5,.4) if g<78 else (0,0))),206,-44,0),m); im=show(im,m,CAM31,LO(lw=5.))
    if g>=86: c=CAM31.pr(V(104,122,-40))[0]; r=keys(g,[(86,1500),(94,250,'out'),(98,250),(104,0,'in')]); a=np.zeros((H,W),np.uint8); cv2.circle(a,(int(c[0]),int(c[1])),int(max(1,r)),255,-1,cv2.LINE_AA); a=a[...,None]/255.; im=(im*a+np.array((26,20,48))*(1-a)).astype(np.uint8)
    return gr(im)
ORD2='t1 t2 t3 t4 t5 t6 t7 t8 t9 t10 t11 t12 t13 t14 t15 t16 t17 t18 t19 t20 t21 t22 t23 t24 t25 t26 t27 t28 t29 t30 t31'.split()
if __name__=='__main__':
    t=0
    for n in ORD2: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
