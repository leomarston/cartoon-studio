@shot('u17',172)
def u17(f):
    """it is not at all crowded inside"""
    g=two(f); I=cached('cwin',inside); cx9,cy9=int(2600*.62),int(1500*.46); a=g*.10; im=cv2.warpAffine(I[...,:3],cv2.getRotationMatrix2D((cx9,cy9),a*3,1.02),(I.shape[1],I.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); im=im[150:150+H,520:520+W].copy(); cam=Cam((0,100,560),(0,100,0),44); F=np.array([cx9-520.,cy9-150.])
    im=glow(im,F[0],F[1],420,'#fff2d8',.35)
    # everything he ever swept with
    m=Mod(); D=lambda i,r9,sp,y0:(math.cos(g*sp+i)*r9,y0+math.sin(g*sp*1.3+i*2)*16,-260+80*math.sin(i*3)); 
    for i,(r9,sp,y0) in enumerate(((190,.012,200),(240,-.010,40))): p=V(D(i*2.2,r9,sp,y0)); q=rot(g*1.1+i*70,g*.7+i*40,g*.9); broom(m,p+q@V(0,60,0),p-q@V(0,40,0),'brm%d'%i)
    boxk(m,D(4.1,230,.011,90),rot(g*1.2,g*.8,20),.8,1.); bucket(m,D(5.4,170,-.012,20),.9); cone9(m,D(2.6,250,.012,150),rot(0,g*1.5,g),.9)
    im=show(im,m,cam,LO(lw=3.6,ground=None,pal=tint(PALW,(.90,.84,1.0),(.70,.60,.95)))); im=cv2.addWeighted(im,1.,im,0,0)
    im=moon9(im,300,220+14*math.sin(g*.06),86,dict(look=(.5,-.3),mouth='wave',open=1. if g%60>3 else 0))
    tap=keys(g,[(64,0),(76,1,'io')]) if g>=64 else 0; tp=[h for h in(80,88) if h<=g<h+6]; tj=math.sin((g-tp[0])/6.*3.14) if tp else 0; fz=g>=96; back=keys(g,[(112,0),(122,1,'snap')]) if g>=112 else 0; bob=6*math.sin(g*.09)
    hq=dict(root=(-150,78+bob,0),R=(34,0,-4),hd=(-128,166+bob,12),hea=(30*(1-back)-110*back if g>=112 else (-30 if 20<=g<36 else 30),0,0),Rh=(-176,92+bob,26),Lh=lp((-116,84+bob,30),(-24+7*tj,132+bob,14),tap) if g<100 else (-24,132+bob,14),Rk='claw',Rf=(.6,.3,.3),Lk='relax' if tap<.4 else 'point',Lf=(1,-.05,0) if tap>.4 else None,Lp=(0,-1,0),Ra=(-168,14+bob+5*math.sin(g*.13),-8),La=(-138,8+bob-5*math.sin(g*.13),6),crest=.3 if not fz else 1.,bk=0 if not fz else .35 if g<122 else .7,face=dict(open=1.,look=(-.5 if 20<=g<36 else .5,0),brow=(.8,0)) if g<44 else dict(open=1.,es=1.2,look=(.8,0),brow=(1.,.1)) if not fz else dict(open=1.,es=1.4+.3*(g>=122),pup=.45,look=(.2,0) if g<112 else (-.4,.2),brow=(1.8,-.5)))
    m=Mod(); o=heron(dict(HE0,**hq),m)[1]; lk=LO(lw=5.); L=layer(m,cam,lk); jp=V(o['arm']['R'][2])+V(6,-12,8); z4=np.zeros((H,W,3),np.uint8); m=Mod(); jar(m,jp,.95,3); L=over4(L,layer(m,cam,LO(lw=4.))); m=Mod(); starp(m,jp+V(-5,10,11),rot(0,0,6),.38); ghost(m,jp+V(5.4,4,11.5),rot(0),.10,g,dict(open=1.,es=1.4,look=(.6,0),mo=1),WHT,lab=0); L=over4(L,layer(m,cam,LO(lw=3.,pal=PALW)))
    # the one ahead of him is him. and so is the one behind
    sh=cam.pr(V(o['f'](-15,16,4)))[0]; fg=cam.pr(V(-24+13,132,14)+V(0,0,0))[0]; s=.40; Fp=(fg-s*sh)/(1-s)
    if g<76: Fp=(cam.pr(V(-11,132,14))[0]-s*sh)/(1-s)
    for k in(4,3,2,1,0,-1):
        z=s**k; A=np.float32([[z,0,Fp[0]*(1-z)],[0,z,Fp[1]*(1-z)]]); 
        if k==-1 and g<58: continue
        dx=-W*1.0*(1-E_('io',(g-58)/14.)) if k==-1 else 0; A[0,2]+=dx; lyr=cv2.warpAffine(L,A,(W,H),flags=cv2.INTER_AREA if k>0 else cv2.INTER_LINEAR); 
        if k>0: b=np.array([150,110,190],np.float32); fz9=min(.6,.16*k); al=lyr[...,3:4].astype(np.float32)/255.; lyr[...,:3]=(lyr[...,:3]*(1-fz9)+b*al*fz9).astype(np.uint8)
        im=over(im,lyr)
    fx=Fx()
    if 96<=g<106: ploing(fx,sh[0]+30,sh[1]-240,170+8*(g-96),11,9)
    return gr(lay(im,fx),vig=.3)
CAMl=Cam((-60,96,700),(-20,176,-200),54)
def seat9(m,g,p={},x=-250,z=110,yaw=10,cup=1):
    o=seat(m,x,z,yaw,{**dict(straw=0,Rh=(-16,50,32),Rk='claw',Rf=(.8,.1,.5),Rp=(0,0,-1)),**p}); 
    if cup: ncup(m,V(o['arm']['R'][2]),1.15,BRSR,'c2')
    return o
@shot('u18',112)
def u18(f):
    """too much supper"""
    g=two(f); im=moonlit(bg('u18',bare,CAMl),.3); R_=176; wob_=math.sin(g*.28); hu=[h for h in(24,60) if h<=g<h+8]; q=math.sin((g-hu[0])/8.*3.14) if hu else 0
    m=Mod(); seat9(m,g,dict(Lh=(18,56,34),Lk='pinch',Lf=(-.5,.3,.5),Lp=(0,0,-1),face=dict(open=.42 if not 40<=g<44 else 0,look=(.6,.8)),hea=(26,-20,0))); c=CAMl.pr(V(150,R_*1.25,40))[0]
    im=pupw(im,CAMl,(150,0,40),R_,g=g,face=dict(open=.75,sad=.7,look=(-.2+.3*wob_,-.2),mouth='wave',blush=0) if not hu else dict(open=0,mouth='o'),tilt=.10*wob_,wag=0,sq=1-.05*q+.03*wob_,ln=.9,ringk=.96); im=show(im,m,CAMl,LO(lw=4.4,ground=0.)); fx=Fx()
    for i in range(4): t=((g+i*9)%36)/36.; x=c[0]+(-1 if i%2 else 1)*(150+60*t); y=c[1]-250+260*t*t; fx.poly(ell_(x,y,8,14),'#7fb0c8'); fx.poly(ell_(x,y,5.4,11),'#d8f4ff')
    # what's rolling about in there
    if hu: ploing(fx,c[0],c[1],470,14,11)
    return gr(lay(im,fx),shake(f,24,7,8,1) if 24<=f<34 else shake(f,60,9,8,3) if 60<=f<70 else (0,0))
@shot('u19',112)
def u19(f):
    """sit"""
    g=two(f); im=moonlit(bg('u18',bare,CAMl),.3); R_=176; wh=16<=g<34; pt=g>=44; st=keys(g,[(56,0),(62,26,'out'),(68,0,'in')]) if g>=56 else 0; hit=g>=68; jp=keys(g,[(68,0),(73,34,'out'),(79,0,'in')]) if hit else 0
    p=dict(root=(0,52+jp,0),Rh=(-14,80,46) if wh else (-28,50,24),Rk='pinch' if wh else 'relax',Lh=(28,48,24) if not pt else (54,66,30),Lk='relax' if not pt else 'point',Lf=(.5,-1,.2) if pt else None,Lp=(0,0,-1),Ra=(-15,7+jp,0),La=(15,7+jp,0),hea=(28,-12 if not hit else -8,0),face=dict(open=.42 if not(8<=g<11 or 88<=g<92) else 0,look=(.7,.5),mouth='o' if wh else 'flat'),jaw=0,straw=0)
    m=Mod(); capy(CA(p,-250,110,18),m); bucket(m,(-318,0,60)); ncup(m,V(-318,31,60),1.15,BRSR,'c2'); fc=dict(open=.75,sad=.7,look=(-.2,-.2),mouth='wave',blush=0) if g<18 else dict(open=1.,look=(-.8,-.3),mouth='o',es=1.1) if g<56 else dict(open=1.,look=(-.8,-.5),mouth='smile',sad=.35)
    im=pupw(im,CAMl,(150,st,40),R_,g=g,face=fc,tilt=.06*math.sin(g*.2) if g<18 else -.10,wag=0,sq=1-(.20*math.exp(-(g-68)/4.)*math.cos((g-68)*.9) if hit else 0),ln=.9); im=show(im,m,CAMl,LO(lw=4.4,ground=0.)); fx=Fx(); 
    if wh: q=CAMl.pr(V(-232,84,160))[0]; [fx.ink(np.array([(q[0]+30+i*46+((g*5)%46)+10*math.cos(t),q[1]-20*i*.4+(18+10*i)*math.sin(t)) for t in np.linspace(-1,1,9)]),np.sin(np.linspace(.2,2.94,9))*7,'#fff6de',230-40*i) for i in range(4)]
    if hit: dustw(fx,CAMl,(150,2,120),(g-68)/20.,22,3,60,420)
    return gr(lay(im,fx),shake(f,68,26,18,3) if 68<=f<88 else (0,0))
@shot('u20',100)
def u20(f):
    """a little something for the stomach"""
    g=two(f); cam=Cam((8,62,150),(12,46,0),37); im=moonlit(bgb('u20',((-160,90,340),(-200,110,-200),50),4.,cam),.3); fx=Fx(); fx.poly([(0,880),(W,860),(W,H),(0,H)],'#3f6fb8'); fx.poly([(0,880),(W,860),(W,880),(0,902)],'#7fb0f0'); fx.ink(np.array([(0,880),(W,860)],float),7,INK9); im=lay(im,fx); m=Mod(); red=min(1,max(0,(g-30)/40.)); k=2.3
    cupn(m,(-8,-6,0),k,'c2',BRSR); C0=V(-8,-6+14.4*k,0); r=random.Random(3); [m.chain([C0+V(math.cos(a+i*1.1)*(8-i)*1.3,1.5+i*.8+1.2*math.sin(a*2+i),math.sin(a+i*1.1)*(8-i)*1.1) for a in np.linspace(0,5.4,12)],[2.1]*12,STAR9 if red<.35+i*.12 else SAUCB,'nu',i,None,0) for i in range(4)]
    sk=[h for h in(24,34,44,54) if h<=g<h+10]; j=math.sin((g-sk[0])/10.*6.28) if sk else 0; inn=keys(g,[(4,150),(16,0,'out')]) if g<16 else 0; out=keys(g,[(70,0),(84,150,'in')]) if g>=70 else 0; B=V(36+inn*.5+out*.5,96+8*j+inn*.3+out*.3,0); Rb=rot(0,0,128)
    if g<84: bottle(m,B,Rb,1.5); hand(m,B+Rb@V(-9,3,2),nz(V(-.55,-.5,.3)),(-.4,.6,-.7),-1,'fist','hb',GLV,GLV,1.9); m.cone(B+Rb@V(-9,3,2)+V(4,3,-3),B+V(80,60,-30),10,15,FUR,'hb','a',None,0)
    im=show(im,m,cam,LO(lw=5.6,ground=None)); fx=Fx(); q0=cam.pr(B+Rb@V(0,44,0))[0]; q1=cam.pr(C0+V(0,3,4))[0]
    for h in(24,34,44,54):
        for i in range(3):
            t=(g-h-1-i*1.4)/6.
            if 0<=t<=1: p=q0+(q1-q0)*t*t; fx.poly(ell_(p[0],p[1],11,17),INK9); fx.poly(ell_(p[0],p[1],8,14),'#e2403c')
    if g>=64: [fx.poly(ell_(q1[0]+(i-2)*46+20*math.sin(g*.2+i),q1[1]-30-((g*6+i*60)%300),(20-i*2)*(1-((g*6+i*60)%300)/360.),(20-i*2)*(1-((g*6+i*60)%300)/360.)),'#ffb0a0',170) for i in range(5)]
    return gr(lay(im,fx))
@shot('u21',88)
def u21(f):
    """there's a good boy"""
    g=two(f); im=moonlit(bg('u18',bare,CAMl),.3); R_=176; up=keys(g,[(4,0),(14,1,'io')]) if g>=4 else 0; sl=20<=g<54; dn=g>=54; o_=None
    m=Mod(); p=dict(Rh=lp((-14,54,40),(30,112,30),up) if g<60 else lp((30,112,30),(-20,50,30),E_('io',(g-60)/12.)),Rk='claw',Rf=(.7,.3,.4),Rp=(0,0,-1),Lh=(28,46,22),hea=(28,-10,0),face=dict(open=.42 if not 66<=g<70 else 0,look=(.7,.5)),straw=0); o=capy(CA(p,-250,110,18),m)[1]; h=V(o['arm']['R'][2]); ncup(m,h,1.3,BRSR,'c2'); c=CAMl.pr(V(150,R_*1.25,40))[0]; q=CAMl.pr(h+V(0,14,8))[0]; mo=np.array([c[0]-20,c[1]+R_*.36])
    fc=dict(look=(-.8,-.3),mouth='o',es=1.05) if g<20 else dict(look=(-.8,-.2),mouth='o',es=1.1) if sl else dict(open=0,mouth='smile') if g<64 else dict(open=1.,look=(-.3,-.1),mouth='smile') if g<76 else dict(open=1.,look=(0,0),mouth='o',pup=.8,es=1.12); gu=54<=g<62
    im=pupw(im,CAMl,(150,0,40),R_,g=g,face=fc,tilt=-.10,wag=.5 if 62<=g<76 else 0,sq=1+(.06*math.sin((g-54)*.8) if gu else 0),ln=.9,ht=.12*max(0,(g-70)/18.)); im=show(im,m,CAMl,LO(lw=4.4,ground=0.)); fx=Fx()
    if sl:
        for i in range(4):
            t0=max(0,min(1,(g-20-i*2)/6.)); t1=max(0,min(1,(g-40-i*3)/8.)); T=np.linspace(t1,t0,30); P_=np.array([(q[0]+(mo[0]-q[0])*t+10*math.sin(t*9+g*.8+i),q[1]+(mo[1]-q[1])*t-190*math.sin(t*3.14)*(1+.12*i)) for t in T]); 
            if t0>t1: fx.ink(P_,9.,INK9); fx.ink(P_,5.6,'#e2503c' if i%2 else '#f0803c')
    if gu: ploing(fx,mo[0],mo[1]-60,420,12,9) if g<60 else None
    return gr(lay(im,fx))
@shot('u22',104)
def u22(f):
    """perhaps it was the sauce"""
    g=two(f); im=moonlit(bg('u22',lambda _:cv2.GaussianBlur(bare(Cam((80,110,420),(60,190,-200),52)),(0,0),2.),CAMQ),.3); ht=0 if g<24 else keys(g,[(24,0),(64,1.,'io')]); sh_=(g>=48)*(2+4*(g-48)/56.); jx,jy=sh_*((g//2)%2*2-1),sh_*.6*((g//4)%2*2-1); hc=[h for h in(66,82) if h<=g<h+8]; q=math.sin((g-hc[0])/8.*3.14) if hc else 0; R_=330*(1+.05*(g>=48)*(g-48)/56.)
    cols=tuple(lerp9(a,b,ht) for a,b in zip(RINGC,('#ff3020','#ff8a5a','#ffffff'))); fc=dict(open=1.,look=(0,0),mouth='o',pup=.9) if g<20 else dict(open=1.,look=(0,0),mouth='o',pup=max(.42,.9-(g-20)/60.),es=1.+.14*ht) if g<48 else dict(open=1.,look=(.1*math.sin(g),0),mouth='wave' if not hc else 'o',pup=.42,es=1.16,blush=0) if g<92 else dict(open=0,mouth='wave',blush=0)
    im=pup(im,(960+jx,560+jy),R_,g*(1+2*ht),fc,-.06,.3*ht,sq=1+.05*q,ln=.8,cols=cols,ht=ht); fx=Fx()
    if g>=48:                                              # it has to go somewhere
        u=min(1,(g-48)/16.)
        for s in(-1,1): puffs(fx,sorted([(960+s*(R_*.96+((g*.09+i/6.)%1)*420*u),560-60-((g*.09+i/6.)%1)*120+14*math.sin(i*2+g*.2),(22+70*((g*.09+i/6.)%1))*u*(1 if (g*.09+i/6.)%1<.7 else (1-(g*.09+i/6.)%1)/.3)) for i in range(6)],key=lambda p:p[2]))
        for s in(-1,1): t=((g+s*5)%14)/14.; x=960+s*(R_*.62+90*t); y=560-R_*.35-60*math.sin(t*3)+230*t*t; fx.poly(ell_(x,y,13,18),'#7fb0c8'); fx.poly(ell_(x,y,9,14),'#d8f4ff')
    return gr(lay(im,fx),(0,0),vig=.22)
@shot('u23',92)
def u23(f):
    """manners"""
    g=two(f); im=moonlit(bg('u16',bare,CAMg),.3); px=190; b=g>=12; R_=172*(1-.10*E_('io',g/12.)) if not b else keys(g,[(12,196),(18,230,'out'),(60,30,'io'),(92,24)]); c=CAMg.pr(V(px,max(R_*1.25,34),60))[0]; m=Mod(); q9=E_('io',(g-12)/6.) if b else 0
    p=dict(straw=0,sw=0,face=dict(open=.42 if g<12 or g>=70 else .22,look=(.8,.1)),hea=(28,-4+8*q9*(g<60),-6*q9*(g<60)),Rh=(-26,46,26),Lh=(26,46,26)); seat(m,-205,150,8 if not b else 8,p)
    if b:
        t=(g-12)/80.; W9=max(0,1-abs(g-16)/8.); im=glow(im,c[0],c[1],700,'#ffd890',.8*max(0,1-(g-12)/50.)); fx=Fx(); r=random.Random(4); [fx.poly([(c[0]+math.cos(a)*(120+((g*60+i*131)%900)),c[1]+math.sin(a)*(110+((g*60+i*131)%900)*.8)),(c[0]+math.cos(a+.012)*(120+((g*60+i*131)%900)+320),c[1]+math.sin(a+.012)*(110+((g*60+i*131)%900)*.8+260)),(c[0]+math.cos(a-.012)*(120+((g*60+i*131)%900)+320),c[1]+math.sin(a-.012)*(110+((g*60+i*131)%900)*.8+260))],'#fff0c8',200) for i,a in enumerate(np.linspace(0,6.283,37)[:-1])] if g<58 else None; im=lay(im,fx)
        fx=Fx(); [fx.ink(np.array(ell_(c[0],c[1],(200+q*34)*1.,(160+q*28),50)+[ell_(c[0],c[1],(200+q*34),(160+q*28),50)[0]]),max(1,26-q*.9),'#ffffff',int(max(0,230-q*7))) for q in((g-12)*1.3,(g-22)*1.3) if 0<q<30]; im=lay(im,fx)
        # everything comes back, long side first
        tb=max(0,1-(g-16)/34.); 
        if g>=16: im=bldl(im,CAMg,c,tb**.8,T=(-40,262+60*tb,0),Rb=rot(0,0,180),sw=2.2,Rm=1500.,lag=1.6)
        for i,(h0,x,y,z,fn) in enumerate(((14,-520,300,0,lambda m,p,a:broom(m,p+rot(0,0,a)@V(0,50,0),p-rot(0,0,a)@V(0,40,0),'b1')),(18,-120,430,40,lambda m,p,a:boxk(m,p,rot(a,a,20),1.,.6)),(22,430,380,0,lambda m,p,a:broom(m,p+rot(0,0,a)@V(0,50,0),p-rot(0,0,a)@V(0,40,0),'b2')),(26,-340,460,20,lambda m,p,a:bucket(m,p,1.)),(20,520,200,60,lambda m,p,a:cone9(m,p,rot(0,a,30),1.1)))):
            u=(g-h0)/26.
            if 0<u<1.6: a=u*560+i*40; pp=lerpv((px,70,60),(x,y,z),u)+V(0,150*math.sin(min(1,u)*3.14),0); m2=Mod(); fn(m2,pp,a); im=show(im,m2,CAMg,LO(lw=4.,ground=None))
        # and him. he takes a little longer
        if 24<=g<70: u=(g-24)/46.; P0=np.array(c); T_=np.linspace(0,1,40); L=np.stack([P0[0]+(-1500*u*T_)*1.0,P0[1]-520*np.sin(T_*3.0)*u+60*np.sin(T_*14-g*.6)*u],1); fx=Fx(); fx.ink(L,22,INK9); fx.ink(L,14,'#8fa3c4'); im=lay(im,fx); hx9,hy9=L[-1]; 
    fc=dict(open=0,mouth='wave',blush=0) if not b else dict(open=0,mouth='open',blush=0) if g<62 else dict(froh=1,mouth='smile') if g<78 else dict(look=(-.7,.2),mouth='smile')
    cols=RINGC if g>=50 else ('#ff3020','#ff8a5a','#ffffff'); im=pupw(im,CAMg,(px,0,60),R_,g=g,face=fc,tilt=-.08,wag=1. if g>=66 else .4,sq=(1-.12*E_('io',g/12.)) if not b else 1+.10*max(0,1-(g-12)/8.),ln=.7,ht=1-max(0,min(1,(g-20)/36.)),cols=cols)
    im=show(im,m,CAMg,LO(lw=4.4,ground=None))
    if b and g<16: im=cv2.addWeighted(im,.25,np.full_like(im,255),.75,0)
    return gr(im,shake(f,12,34,40,2) if b else (int(3*((f//2)%2*2-1)),0))
CAMm=Cam((-10,120,640),(-10,150,-200),52)
def upside(c): d=bare(c).astype(np.float32); cbuild(d,c,(-40,262,0),rot(0,0,180),1,420,0,0); return np.clip(d,0,255).astype(np.uint8)
def knotted(m,g,fc,hd=(168,96,130),tw=0.,hea=(0,0,0),bk=0.,crest=.3,lh=None):
    """he has come out rather long"""
    q=HE(dict(face=fc,bk=bk,crest=crest,Rh=(-30,74,12),Lh=(30,74,12) if lh is None else lh,Rk='relax',Lk='relax' if lh is None else 'open'),-300,60,10); w=lambda k,a:a*math.sin(g*.12+k)*tw; q['npts']=[(-300,190+w(0,3),40),(-262,262+w(1,5),0),(-196,300+w(2,5),-40),(-120,256+w(3,5),-20),(-116,190+w(4,4),20),(-60,140+w(5,4),50),(10,170+w(6,6),40),(56,236+w(7,6),20),(20,290+w(8,6),0),(-40,262+w(9,5),30),(-14,196+w(10,4),70),(60,120+w(11,4),100),(130,70+w(12,3),110)]; q['hd']=tuple(V(hd)+V(0,w(13,3),0)); q['hea']=hea; return heron(q,m)[1]
def jarhand(im,m,cam,o,g,fcg={},fcs=0.,near=0.): return im
@shot('u24',150)
def u24(f):
    """everything's still there. more or less"""
    g=two(f); im=moonlit(bg('u24',upside,CAMm),.25); im=signl(im,CAMm) if 0 else im; m=Mod(); u=E_('io',(g-10)/30.); mb=g-(24)
    # the moon goes home. nearly
    mu=E_('out',max(0,(g-4)/22.)); im=moon9(im,1500-20*mu,900-760*mu,82,dict(look=(0,0) if g>=40 else (0,.8),mouth='wave',open=0 if 30<=g<44 else 1.),0)
    [broom(m,V(-330+x,0,-90)+V(0,96,0),V(-330+x+18,14,-80),'bz%d'%x) for x in(0,)]; bucket(m,(300,0,110),1.); boxk(m,(330,0,-40),rot(30),1.,.4); cone9(m,(-196,262,-160) if 0 else (-60,0,150),rot(0,0,180) if 0 else np.eye(3),1.1)
    lk=dict(open=.6,look=(.2,-.2),brow=(.4,-.3)) if g<60 else dict(open=1.,look=(-.8,.1),brow=(1.,0),es=1.1) if g<96 else dict(open=1.,look=(.0,-.2),brow=(1.5,-.5),es=1.35,pup=.6)
    o=knotted(m,g,lk,hea=(0,0,0) if g<60 else (-50,-6,0) if g<96 else (8,0,0),tw=1.,crest=.3 if g<96 else .8,bk=0 if g<100 else .4)
    jh=g>=30; cp=dict(Lh=(18,56,34) if not jh else (40,92,30),Lk='pinch' if not jh else 'open',Lf=(-.5,.3,.5) if not jh else (0,.4,1),Lp=(0,0,-1) if not jh else (0,1,0),face=dict(open=.42 if not 70<=g<74 else 0,look=(-.4,.4) if g<100 else (0,0)),hea=(-16,-4,0) if g<100 else (0,0,0)); oc=seat9(m,g,cp,250,130,-10,cup=0); im=show(im,m,CAMm,LO(lw=4.4))
    jy=keys(g,[(12,420),(30,0,'in'),(33,8,'out'),(37,0,'in')]) if g<40 else 0; jp=V(oc['arm']['L'][2])+V(2,8+jy,8); im=jarin(im,CAMm,jp,1.,g,dict(open=1.,look=(math.sin(g*.5),math.cos(g*.5)),mo=2,wav=1) if g<80 else dict(open=1.,mo=2,smile=1),0.,0.) if g>=12 else im
    y,sq=hop(g,12,14) if 44<=g else (0,1); im=pupw(im,CAMm,(96,y,150) if 0 else (40,y,170),22,g=g,face=dict(froh=1,mouth='open',tongue=1) if g<110 else dict(look=(.8,.3),mouth='smile'),tilt=-.12,wag=1.,sq=sq,ln=.5); fx=Fx()
    if 30<=g<38: q=CAMm.pr(jp+V(0,20,0))[0]; ploing(fx,q[0],q[1],80+8*(g-30),8,7)
    if g<60: r=random.Random(6); [fx.poly(ell_(r.uniform(60,W-60),(r.uniform(-400,900)+g*7)%1000,r.uniform(3,7),r.uniform(3,7)),'#c89ab0',150) for _ in range(26)]
    return gr(lay(im,fx),shake(f,0,14,14,2) if f<14 else (0,0))
def mother(im,g,op,look=(0,-.6),fx_=960,fy=190,R0=560,close=0.,smile=0,gl=1.):
    """somebody's come to fetch him"""
    k=E_('io',op); d=np.zeros((H,W),np.uint8); cv2.ellipse(d,(int(fx_),int(fy)),(int(R0*1.62),int(R0*.98)),0,0,360,255,-1,cv2.LINE_AA); a=(cv2.GaussianBlur(d,(0,0),26).astype(np.float32)/255.)[...,None]*k; im=(im*(1-a)+np.array((13,10,28),np.float32)*a).astype(np.uint8); fx=Fx(); L=lambda t0,t1:np.array([(fx_+math.cos(t)*R0*1.98,fy+R0*.30+math.sin(t)*R0*.60) for t in np.linspace(t0,t1,70)]); wob_=lambda n:1+.12*np.sin(np.linspace(0,14,n)+g*.3)
    for w_,c_ in((74,INK9),(58,RINGC[0]),(36,RINGC[1]),(14,RINGC[2])): fx.ink(L(.0,math.pi),w_*wob_(70)*.5*k*(.35+.65*np.sin(np.linspace(0,math.pi,70))),c_,int(255*min(1,k*1.2)))
    im=lay(im,fx); fx=Fx(); E=R0*.30
    if k>.3:
        eo=min(1,(k-.3)/.6)*(1-close)
        for s in(-1,1):
            x,y=fx_+s*R0*.62,fy-R0*.02
            if eo<.12: fx.ink(np.array([(x+t*E*.95,y+(t*t-.5)*E*.5*(-1 if not smile else 1)) for t in np.linspace(-1,1,17)]),np.sin(np.linspace(.3,2.84,17))*R0*.026,'#fffdf4'); [fx.ink(np.array([(x+t*E*.95,y+(t*t-.5)*E*.5*(-1 if not smile else 1)),(x+t*E*1.25,y-E*.30)]),[7,2],'#fffdf4') for t in(-.7,0,.7)] if smile else None; continue
            top=y-E*1.1*(eo*2-1); P_=[(x+math.cos(t)*E,max(y+math.sin(t)*E*1.0,top)) for t in np.linspace(0,6.283,49)[:-1]]; fx.poly(P_,'#fffdf4'); f2=Fx(); px,py=x+look[0]*E*.4,y-look[1]*E*.4; f2.poly(ell_(px,py,E*.52,E*.58,30),'#1a1230'); f2.poly(ell_(px-E*.17,py-E*.2,E*.19,E*.21),'#ffffff'); f2.poly(ell_(px+E*.18,py+E*.22,E*.09,E*.09),'#ffd890'); mk=Fx(); mk.poly(P_,'#ffffff'); fx.a[:]=over4(fx.a,(f2.a.astype(np.uint16)*mk.a[...,3:4]//255).astype(np.uint8)); fx.ink(np.array([(x-E*1.02,top+E*.10),(x,top-E*.05),(x+E*1.02,top+E*.10)]),R0*.016,'#5a4a9a'); [fx.ink(np.array([(x+t*E*.8,top+abs(t)*E*.1),(x+t*E*1.15,top-E*.30+abs(t)*E*.08)]),[8,2],'#fffdf4') for t in(-.8,0,.8)]
    return lay(im,fx)
CAMo=Cam((0,40,560),(0,196,-200),56)
def low(c): d=bare(c).astype(np.float32); cbuild(d,c,(-40,262,0),rot(0,0,180),1,420,0,0); return np.clip(d,0,255).astype(np.uint8)
@shot('u25',122)
def u25(f):
    """all at once there are no stars"""
    g=two(f); im=moonlit(bg('u25',low,CAMo),.25+.55*E_('io',(g-8)/40.)); op=max(0,min(1,(g-10)/62.)); F9=np.zeros((H,W,3),np.uint8); sky=mother(im.copy(),g,op,(0,-.75) if g>=66 else (.6*math.sin(g*.1),-.4),960,205,490,close=1. if 84<=g<88 else 0)
    # the wash stands in front of her
    k9='cw_u25m'
    if k9 not in _bg: A=glass(lambda d:(cbuild(d,CAMo,(-40,262,0),rot(0,0,180),1,420,0,0),d)[1])[...,3]; gm=np.zeros((H,W),np.uint8); hy9=int(CAMo.pr(V(0,0,-3000))[0][1])-46; gm[hy9:]=255; _bg[k9]=cv2.GaussianBlur(np.maximum(A,gm),(0,0),.8)
    M9=(_bg[k9]/255.)[...,None]; im=(im*M9+sky*(1-M9)).astype(np.uint8); P9=tint(PALW,tuple(1-.42*op*k for k in(1.,1.,.55)),tuple(.8-.42*op*k for k in(1.,1.,.6))); m=Mod(); lu=keys(g,[(30,0),(46,1,'io')]) if g>=30 else 0
    seat9(m,g,dict(Lh=(28,46,22),Lk='relax',face=dict(open=.42,look=(-.1,1.*lu)),hea=(-8*lu,-30*lu,0),straw=1),262,170,-14,cup=0)
    knotted(m,g,dict(open=1.,es=1+.4*lu,pup=.55,look=(0,.9*lu),brow=(1.8*lu,-.4)),hea=(-10,-40*lu,0),tw=.6+lu,crest=.3+.7*lu,bk=.6*lu)
    im=show(im,m,CAMo,LO(lw=4.8,pal=P9)); y,sq=hop(g,10,26) if g>=66 else (0,1); im=pupw(im,CAMo,(40,y,190),24,g=g,face=dict(look=(0,.95),mouth='smile') if g<66 else dict(froh=1,mouth='open'),tilt=-.1,wag=1. if g>=50 else 0,sq=sq,ln=.3); 
    return gr(im,shake(f,8,5,60,1) if 8<=f<68 else (0,0),vig=.28)
CAMp=Cam((110,92,400),(118,82,120),46)
@shot('u26',188)
def u26(f):
    """goodbyes"""
    g=two(f); im=moonlit(bg('u26',lambda _:cv2.GaussianBlur(low(Cam((60,110,560),(60,120,-200),50)),(0,0),1.8),CAMp),.72); PN=tint(PALW,(.84,.84,1.04),(.62,.64,.96)); m=Mod(); A=g<64; pt=keys(g,[(20,0),(30,1,'io'),(50,1),(58,0,'io')]) if 20<=g<58 else 0
    X=keys(g,[(0,96),(14,150,'io'),(58,150),(74,92,'io')]); y,sq=(hop(g,7,12) if g<14 or 58<=g<74 else (0,1)); li=[h for h in(100,112) if h<=g<h+10]; lk=math.sin((g-li[0])/10.*3.14) if li else 0; hug=keys(g,[(146,0),(160,1,'io')]) if g>=146 else 0
    cp=dict(root=(0,48,0),R=(-16,6,0),hea=(-14 if A else -26,14,0),Lh=(28,46,22),Rh=lp((-30,48,20),(-54,64+3*math.sin(g*.8),26),pt),Rk='open' if pt>.3 else 'relax',Rf=(-.4,-.7,.4) if pt>.3 else None,Rp=(-.6,-.5,.2) if pt>.3 else (0,0,-1),face=dict(open=.42 if not 36<=g<40 else 0,look=(-.6,-.5)),straw=1); capy(CA(cp,232,110,-10),m)
    melt=g>=122; fc=dict(open=.55,look=(.6,-.3),brow=(-.5,1.1)) if g<88 else dict(open=.7,look=(.6,-.3),brow=(-.2,.5)) if g<100 else dict(open=0,brow=(.8,-.4)) if lk>.2 or 100<=g<122 else dict(open=1.,es=1.25,pup=1.25,look=(.5,-.4),brow=(1.8,-1.2)) if g<150 else dict(open=0,brow=(1.2,-1.2)); hd=lerpv((24,104,120),(62,88,142),hug)+V(-6*lk,2*lk,0); u_=dict(dict(HE0),root=(-420,86,60)); q=dict(HE0,root=(-300,86,60),face=fc,crest=.25,bk=.0,hd=tuple(hd),hea=(52-10*lk,2+14*hug,-6*lk),Ra=(-310,10,60),La=(-290,10,60),Rh=(-330,74,72),Lh=(-270,74,72)); q['npts']=[(-300,190,40),(-240,240,20),(-190,196,10),(-120,128+3*math.sin(g*.1),70),(-50,84+3*math.sin(g*.1+1),100)]; heron(q,m)
    im=show(im,m,CAMp,LO(lw=5.2,ground=None,pal=PN)); sad=74<=g<98
    fp=dict(froh=1,mouth='smile') if g<18 else dict(froh=1,mouth='open',tongue=1) if g<58 else dict(look=(-.6,.2),mouth='smile') if g<74 else dict(open=1.,sad=.75,look=(-.7,.5),mouth='wave',pup=1.3,es=1.12) if sad else dict(froh=1,mouth='open',tongue=1.) if g<122 else dict(look=(-.6,.45),mouth='smile',pup=1.25,es=1.08) if g<152 else dict(froh=1,mouth='smile')
    im=pupw(im,CAMp,(X-20*lk,y+44*lk,150),30,g=g,face=fp,tilt=-.12+.10*lk,wag=1. if (18<=g<58 or g>=100 and g<150) else .15,sq=sq*(1-.10*pt+.08*lk),ln=.75); fx=Fx()
    if lk>.4: c=CAMp.pr(V(56,96,150))[0]; [fx.poly(ell_(c[0]+x,c[1]+y9,7,10),'#d8f4ff') for x,y9 in((-14,-20),(10,-34),(22,-8))]
    if 126<=g<150: e=CAMp.pr(hd+V(4,8,14))[0]; fx.poly(ell_(e[0]+34,e[1]+10+keys(g,[(126,0),(148,70,'in')]),6,10),INK9); fx.poly(ell_(e[0]+34,e[1]+10+keys(g,[(126,0),(148,70,'in')]),4,8),'#d8f4ff')
    if 160<=g: c=CAMp.pr(V(76,112,150))[0]; t=(g-160)/28.; [heart(fx,c[0]+x+12*math.sin(t*6+x),c[1]-30-90*t-d,s,'#ff6a88',int(255*min(1,(1-t)*3))) for x,d,s in((-20,0,13),(24,-26,9))]
    return gr(lay(im,fx),vig=.26)
@shot('u27',148)
def u27(f):
    """up"""
    g=two(f); op=1. if g<92 else 1-E_('io',(g-92)/34.); im0=moonlit(bg('u25',low,CAMo),.25+.55*op); u=E_('io',(g-14)/62.) if g>=14 else 0; im=im0.copy(); sky=mother(im.copy(),g,op,(0,-.75),960,205,490,close=1. if g>=62 else 0,smile=1); M9=(_bg['cw_u25m']/255.)[...,None] if 'cw_u25m' in _bg else None
    if M9 is None: A=glass(lambda d:(cbuild(d,CAMo,(-40,262,0),rot(0,0,180),1,420,0,0),d)[1])[...,3]; gm=np.zeros((H,W),np.uint8); gm[int(CAMo.pr(V(0,0,-3000))[0][1])-46:]=255; _bg['cw_u25m']=cv2.GaussianBlur(np.maximum(A,gm),(0,0),.8); M9=(_bg['cw_u25m']/255.)[...,None]
    im=(im*M9+sky*(1-M9)).astype(np.uint8); P9=tint(PALW,tuple(1-.42*op*k for k in(1.,1.,.55)),tuple(.8-.42*op*k for k in(1.,1.,.6))); p0=CAMo.pr(V(40,30,190))[0]; p1=np.array([960.,470.]); q=p0+(p1-p0)*u+np.array([90*math.sin(u*3.14),0]); fx=Fx()
    if g<92: k=min(1,g/14.)*(1 if g<74 else max(0,1-(g-74)/14.)); im=glow(im,q[0],q[1],260,'#ffe0a0',.40*k); r=random.Random(5); [glint(fx,(q[0]+r.uniform(-90,90),q[1]+40+((g*4+i9*37)%260)),16*k*(1-((g*4+i9*37)%260)/260.)) for i9 in range(9)]; im=lay(im,fx)
    m=Mod(); wv=math.sin(g*.5)*10; look=-.9 if g<92 else -.5; seat9(m,g,dict(Lh=(34+0,104+0,20) if 24<=g<112 else (28,46,22),Lk='open' if 24<=g<112 else 'relax',Lf=(.2+.02*wv,1,.1) if 24<=g<112 else None,face=dict(open=.42,look=(-.2,.9)),hea=(-12,-30,0),straw=1),262,170,-14,cup=0); knotted(m,g,dict(open=1.,es=1.1,look=(.1,.9),brow=(1.4,-1.)) if g<96 else dict(open=.8,look=(.1,.7),brow=(1.2,-1.1)),hea=(-10,-38,0),tw=1.,crest=.2); im=show(im,m,CAMo,LO(lw=4.8,pal=P9))
    if g<82: r=24*CAMo.F/370.*(1-.55*u); im=pup(im,q,r*(1 if g<70 else max(.05,1-(g-70)/12.)),g,dict(look=(-.2,-.8),mouth='smile',es=1.1) if g<50 else dict(froh=1,mouth='open'),-.12,1.,ln=.3) if r*(1 if g<70 else max(0,1-(g-70)/12.))>3 else im
    fx=Fx()
    if 78<=g<92: glint(fx,(960,470),170*(1-abs(g-84)/8.))
    if g>=112: t=(g-112)/36.; y=300+430*t; x=1310+20*math.sin(t*9); fx.ink(np.array([(x-10*math.sin(a),y-a*70) for a in np.linspace(0,2,9)]),np.linspace(9,1,9),'#ffd890',180); fx.ink(np.array(ell_(x,y,22,8,24)+[ell_(x,y,22,8,24)[0]]),7,INK9); fx.ink(np.array(ell_(x,y,22,8,24)+[ell_(x,y,22,8,24)[0]]),4,'#ffc25a')
    return gr(lay(im,fx),vig=.26)
@shot('u28',84)
def u28(f):
    """she leaves something for the trouble"""
    g=two(f); im=moonlit(bg('u28',lambda c:cv2.GaussianBlur(low(Cam((160,120,330),(220,150,-200),46)),(0,0),4.5),CAMJ),.35); m=Mod(); hp=V(-2,-1,2); hand(m,hp+V(18,-26,2),nz(V(-.35,1,.1)),(-.7,.1,-.7),-1,'claw','hj',GLV,GLV,2.5); m.cone(hp+V(20,-30,2),hp+V(50,-90,-10),13,17,FUR,'hj','a',None,0); im=show(im,m,CAMJ,LO(lw=5.4,ground=None)); y=keys(g,[(4,120),(26,41,'in'),(30,48,'out'),(35,41,'in')]) if g>=4 else 140; hit=g>=26
    q=CAMJ.pr(V(-8,y,2))[0]; w=1+.0*g; tl=.10+(.22*math.exp(-(g-26)/8.)*math.sin((g-26)*.8) if hit else .3); rx,ry=214,42
    def rg(t0,t1,F):
        T=np.linspace(t0,t1,40); P_=np.stack([q[0]+np.cos(T)*rx*math.cos(tl)-np.sin(T)*ry*math.sin(tl),q[1]+np.cos(T)*rx*math.sin(tl)+np.sin(T)*ry*math.cos(tl)],1); [F.ink(P_,w_*(.8+.25*np.sin(T)),c_) for w_,c_ in((23,INK9),(17,RINGC[0]),(11,RINGC[1]),(4.5,RINGC[2]))]
    fx=Fx(); rg(math.pi,2*math.pi,fx); im=lay(im,fx); im=jarin(im,CAMJ,(-8,2,0),1.55,g,dict(open=1.,es=1.3,look=(0,.8)) if g<26 else dict(open=0,mo=1) if g<32 else dict(open=1.,es=1.3,look=(math.cos(g*.3),0),mo=2,smile=1.),.8*(26<=g<34),0.); fx=Fx(); rg(0,math.pi,fx); im=lay(im,fx); im=glow(im,q[0],q[1],330,'#ffc060',.34); fx=Fx()
    if hit and g<36: ploing(fx,q[0],q[1],270+10*(g-26),12,9,'#fff0b8')
    return gr(lay(im,fx))
@shot('u29',204)
def u29(f):
    """nobody saw that"""
    g=two(f); im=bg('u29',cworld,CAMa); m=Mod(); L=keys(g,[(0,-320),(40,-10,'io'),(58,60,'io')]); put=62<=g<96; w_=math.sin(g*.5)*(g<58 or 104<=g<132); see=g>=140; back=keys(g,[(104,0),(132,1,'io')]) if g>=104 else 0; X=L-110*back; bp=V(150,0,96); tip=.6*abs(w_)
    # on tiptoe, something behind his back
    q=dict(root=(0,84-22*(put)*E_('io',(g-62)/10.)*(1 if g<86 else 1-E_('io',(g-86)/10.)),0),hd=(0,168-34*put*E_('io',(g-62)/10.)*(1 if g<86 else 1-E_('io',(g-86)/10.)),14+40*put*E_('io',(g-62)/10.)*(1 if g<86 else 1-E_('io',(g-86)/10.))),Ra=(-10,10+22*max(0,w_),14*w_),La=(10,10+22*max(0,-w_),-14*w_),Rft=(-6,26,0),Lft=(6,26,0),Rh=(-20,82,-22),Lh=(18,82,-22),Rk='claw',Lk='claw',crest=.15,face=dict(open=.9,look=(math.copysign(.9,math.sin(g*.16)),0),brow=(.5,.2)),hea=(34*math.copysign(1,math.sin(g*.16)),0,0))
    yw=58 if g<58 else keys(g,[(58,58),(64,20,'io')]) if g<104 else -58 if g<132 else 10
    if put: q.update(Rh=(-4,60 if g<86 else 80,50),Lh=(30,60 if g<86 else 80,50),R=(0,24,0),face=dict(open=.7,look=(.3,-.8),brow=(1.,-.8)),hea=(6,20,0))
    if 132<=g: q.update(Rh=(-20,92,26),Lh=(20,92,26),face=dict(open=1.,look=(.3,0),brow=(.4,-.4)) if g<150 else dict(open=1.,es=1.35,look=(-.9,0),pup=.6,brow=(1.6,-.4)) if g<162 else dict(open=.4,look=(.4,.8),brow=(.3,.6)),hea=(0,0,0) if g<150 else (-44,0,0) if g<162 else (24,-20,0),crest=.1 if g<150 else .9 if g<162 else .1)
    sw=math.sin(g*.42) if g>=164 else 0
    if g>=162: q.update(R=(8*sw,12,0),Rh=(-14+22*sw,92,30),Lh=(8+30*sw,66,34),Rk='fist',Lk='fist',Rf=(.7,-.5,.4),Lf=(-.7,-.4,.4))
    p=HE(q,X,30,yw); o=heron(p,m)[1]; nb=V(o['f'](0,52,12)); m.box(nb,rot(yw+10,0,20),(7,4,3),1.4,BOXC,'plst','p',None,0) if 1 else None
    if 58<=g<86: bowl(m,lerpv(V(o['arm']['R'][2])*.5+V(o['arm']['L'][2])*.5+V(0,0,6),bp,E_('io',(g-64)/16.)),1.) if g>=62 else None
    if g>=86: bowl(m,bp,1.)
    if g>=162:                                             # what is left of the broom
        a,b=V(p['Rh']),V(p['Lh']); u9=nz(b-a); P_=[a-u9*30]+[a+(b-a)*t for t in(0,1)]+[V(X+44*sw*t+36*math.sin(t*9+g*.2)*(.4+t)-30*t+240*t*t,40-26*t+16*math.sin(t*11)*(1-t),60+34*t) for t in np.linspace(.12,1,14)]; m.chain(P_,[1.6]*len(P_),CARYD,'lbr','s',None,0); e=P_[-1]; d=nz(P_[-1]-P_[-2]); m.cone(e,e+d*22,3,9,SPNG_,'lbr','h',None,0,1.2,.6); m.cone(e-d*2,e+d*3,4,5,BRSR,'lbr','r',None,0)
    br=math.sin(g*.13); awake=g>=136; oc=seat(m,-200,-30,4,dict(face=dict(open=0 if not awake else (.42 if g>=146 else .2),look=(.9,0),mouth='flat'),hea=(0,10+2*br,6) if not awake else (keys(g,[(146,0),(152,30,'io')]) if g>=146 else 0,0,0),sw=2*br)); im=show(im,m,CAMa,LO(lw=4.4)); fx=Fx()
    if not awake: nb=oc['h'](6,14,34); qb=CAMa.pr(nb)[0]; r_=12+10*(.5+.5*br); bub(fx,qb[0]+r_*.8,qb[1]+r_*.3,r_)
    elif g<140: qb=CAMa.pr(oc['h'](6,14,34))[0]; ploing(fx,qb[0]+16,qb[1]+8,20,7,5)
    return gr(lay(im,fx))
CAMq=Cam((150,30,330),(120,84,-200),50)
@shot('u30',170)
def u30(f):
    """good boy"""
    g=two(f); im=bg('u30',cworld,CAMq); m=Mod(); lk=keys(g,[(60,0),(74,1,'io')]) if g>=60 else 0; sm=g>=96
    heron(HE(dict(root=(0,62,0),Ra=(-10,10,34),La=(10,10,34),hd=(0,146,12),hea=(20*lk,-26*lk,0),Rh=(-14,50,34),Lh=(14,50,34),crest=.15,face=dict(open=.7,look=(.4,.0),brow=(.2,.1)) if g<60 else dict(open=1.,look=(.3,.8),brow=(1.2,-.8),es=1.1) if not sm else dict(open=0 if 104<=g<108 else .9,look=(.3,.8),brow=(1.3,-1.))),-40,-60,10),m); m.cone((-40,0,-68),(-40,40,-68),15,15,BRSB,'st9','b',None,0,cap=1.4); seat(m,50,-50,-6,dict(sw=2*math.sin(g*.2),hea=(10*lk,-24*lk,0),face=dict(open=.42 if not 120<=g<124 else 0,look=(.3,.7*lk)))); im=show(im,m,CAMq,LO(lw=4.6))
    m=Mod(); B=V(150,0,130); bowl(m,B,1.5,0 if g>=140 else 1); im=show(im,m,CAMq,LO(lw=5.4)); q=CAMq.pr(B+V(0,16,0))[0]; sx,sy=1716,170; fx=Fx()
    # two stars that weren't there yesterday
    on=min(1,max(0,(g-44)/8.)); hap=g>=132; bl=(66<=g<70)
    if on>0:
        a=.35*math.sin(g*1.1)*(g>=70); T=np.linspace(0,6.283,40); R9=80*on; fx.ink(np.stack([sx+np.cos(T)*R9*1.0*math.cos(a)-np.sin(T)*R9*.26*math.sin(a),sy+30+np.cos(T)*R9*math.sin(a)+np.sin(T)*R9*.26*math.cos(a)],1),5.,'#ffc25a',int(230*on))
        for s in(-1,1):
            x=sx+s*25
            if hap or bl: fx.ink(np.array([(x-15,sy+(6 if hap else -3)),(x,sy-(8 if hap else -6)),(x+15,sy+(6 if hap else -3))]),7,'#fffdf4')
            else: fx.poly(ell_(x,sy,16*on,18*on),'#fffdf4'); fx.poly(ell_(x-3,sy+5,8.5*on,10*on),'#1a1230')
    # supper, from quite a long way off
    if 84<=g<146:
        for i in range(3):
            t1=max(0,min(1,(g-84-i*3)/16.)); t0=max(0,min(1,(g-124-i*4)/14.)); T=np.linspace(t0,t1,50)
            if t1>t0: P_=np.array([(q[0]+(i-1)*12*(1-t)+(sx-q[0])*t+26*math.sin(t*10+g*.5+i)*(t*(1-t)*3.4),q[1]+(sy+14-q[1])*t) for t in T]); wd=np.linspace(1-t0,1-t1,50)*7+2.4; fx.ink(P_,wd+2.6,INK9); fx.ink(P_,wd,'#f6d890')
    if 142<=g<152: [fx.ink(np.array([(sx+math.cos(a)*(74+3*(g-142)),sy+8+math.sin(a)*(60+3*(g-142))),(sx+math.cos(a)*(104+5*(g-142)),sy+8+math.sin(a)*(86+5*(g-142)))]),[4,1],'#fff0c8') for a in np.linspace(0,6.283,10)[:-1]]
    im=lay(im,fx); im=glow(im,sx,sy,150,'#ffd890',.22*on)
    if g>=152: r=keys(g,[(152,1700),(162,210,'out'),(164,210),(170,0,'in')]); a=np.zeros((H,W),np.uint8); cv2.circle(a,(sx,sy+10),int(max(1,r)),255,-1,cv2.LINE_AA); a=a[...,None]/255.; im=(im*a+np.array((26,20,48))*(1-a)).astype(np.uint8)
    return gr(im)
def heart(fx,x,y,s,c,a=255): L=[(x+s*1.6*math.sin(t)**3,y-s*.1*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0,6.283,33)[:-1]]; fx.poly([(x+(p-x)*1.18,y+(q-y)*1.18) for p,q in L],INK9,a); fx.poly(L,c,a)
ORD3='u1 u2 u3 u4 u5 u6 u7 u8 u9 u10 u11 u12 u13 u14 u15 u16 u17 u18 u19 u20 u21 u22 u23 u24 u25 u26 u27 u28 u29 u30'.split()
if __name__=='__main__':
    t=0
    for n in ORD3: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
