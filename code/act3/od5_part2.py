@shot('z14',232)
def z14(f):
    """neighbours"""
    g=two(f); im=twoplates(); IK=dict(inkpal()); IK.update(IK5); m=Mod(); ck=sm((g-46)/14.)*(1-sm((g-92)/12.)); CLK=66; ht=sm((g-108)/8.)*(1-sm((g-132)/8.)); si=.5+.5*math.sin(g*.12) if g<44 else 0; hitk=max(0,1-abs(g-CLK-1)/3.)
    cL,cR=Cam((0,130,640),(0,120,0),44,shift=(-250,10)),Cam((0,130,640),(0,120,0),44,shift=(262,10)); lk=lambda:LL(pal=IK,lw=4.4,ground=0.,light=(-.3,.8,.6))
    k=1.22; i0=m.snap(); chair9(m,(0,0,-6),rot(26),1.,'cj'); 
    hd_=(34,96+16*si,30); Lh=lp(hd_,(86,120,26),ck); Lh=(Lh[0]-2*hitk,Lh[1],Lh[2]); q=dict(root=(0,40,2),pel=(26,0,0),che=(26-4*ck,-4+4*ck,-16*ck),hea=(26-6*(1-ck)+22*ck,2-6*si,0),Rh=lp((-30,58,34),(-30,150,20),ht) if 1 else 0,Lh=Lh,Lk='pinch',Rk='relax' if ht<.4 else 'pinch',Rf=(0,-.3,1) if ht<.4 else (0,1,.1),Lf=(.3,.5,.4),Lp=(-1,0,.1),Ra=(-2,12,64),La=(28,12,56),Rft=(12,0,0),Lft=(40,0,0),Rkn=(.2,.6,1),Lkn=(.5,.6,1),g=g*.5,hat=0 if ht>.35 else 1,face=dict(mouth='flat' if g<44 else 'smirk',mw=.8,look=(0,-.3) if g<40 else (.6,.1) if g<148 else (0,-.4),eyes='froh' if CLK<g<96 or ht>.5 else None,brow=(.8,1.2)))
    gent({**GQ,**q},m,'jk'); cup9(m,V(q['Lh'])+V(3,8,3),1.,rot(0,0,14*ck-20*si)); ht>.35 and tophat(m,V(q['Rh'])+V(4,4,3),rot(20,10,14),1.26,'h1'); rescale(m,i0,k,V(0,0,0)); im=show(im,m,cL,lk())
    m=Mod(); i0=m.snap(); chair9(m,(0,0,-14),rot(-26),1.06,'cy',INKR,1.25); hd_=(-46,90+18*(1-si)*(g<44),50); Rh=lp(hd_,(-90,116,34),ck); Rh=(Rh[0]+2*hitk,Rh[1],Rh[2])
    q=dict(hy=1.,root=(0,44,0),pel=(-26,0,0),che=(-26+4*ck,8,12*ck),hea=(-26-18*ck,-8+8*ck,0),Rh=Rh,Lh=lp((56,56,50),(56,140,40),ht),Rk='pinch',Lk='relax' if ht<.4 else 'pinch',Rf=(-.2,.6,.4),Rp=(1,0,.1),Lf=(0,-.3,1) if ht<.4 else (0,1,.1),Ra=(-34,13,52),La=(12,13,60),Rft=(-34,0,0),Lft=(-14,0,0),Rkn=(-.5,.4,1),Lkn=(.2,.4,1),g=g*.5,hat=0 if ht>.35 else 1,hatd=(-4,0,0),face=dict(mouth='smirk',mw=.9,look=(-.1,-.3) if g<40 else (-.6,.1) if g<148 else (0,-.4),eyes='froh' if CLK<g<96 or ht>.5 else None,brow=(.6,1.)))
    gent({**GQ,**q},m,'yd'); cup9(m,V(Rh)+V(-6,14,8),1.,rot(180,0,14*ck),'cu2'); ht>.35 and tophat(m,V(q['Lh'])+V(-2,8,8),rot(-20,10,-14),1.24,'h2'); rescale(m,i0,k*.98,V(0,0,0)); im=show(im,m,cR,lk()); fx=Fx()
    if CLK<=g<CLK+9: t=(g-CLK)/9.; [fx.ink([(960+math.cos(a)*(50+40*t),560+math.sin(a)*(50+40*t)),(960+math.cos(a)*(80+90*t),560+math.sin(a)*(80+90*t))],np.array([6.,1.6])*(1-t)+1,'#4a3a3c') for a in np.linspace(0,6.283,11)[:-1]]
    # the lodger from the thin book next door is walking his dog
    if g>=112:
        x=250+6.2*(g-112) if g<150 else 250+6.2*38 if g<174 else 250+6.2*38+6.2*(g-174); st_=150<=g<174; mm(fx,x,990,g,.56,'hush' if st_ and g>156 else 'stand' if st_ else 'walk',1,INKB); sdog(fx,x-62,990,g,.66,1,INKB,1 if st_ else 1); fx.ink([(x-6,966),(x-22,972),(x-44,962)],2.2,INKB)
    im=lay(im,fx); c=bl((g-206)/8.)
    if c>0:
        if 'grn' not in _bg: P_=Pt(W,H,470); P_.fill(R(0,0,W,H),'#3f8a6a','#2a5e54',tex=.08); _bg['grn']=P_.out()[:,:,:3].copy()
        im[:,:948]=_bg['grn'][:,:948]; fx=Fx(); a=math.cos(c*3.14159); kk=1+.25*math.sin(c*3.14159); X=960-880*a; fx.poly([(960,-30),(X,540-600*kk),(X,540+600*kk),(960,1110)],'#d8c8ac' if a>0 else '#8a4a34'); fx.ink([(960,-30),(X,540-600*kk),(X,540+600*kk),(960,1110)],8.); im=lay(im,fx)
        if c>=1: fx=Fx(); E=[(1400+math.cos(a)*170,540+math.sin(a)*210) for a in np.linspace(0,6.4,33)]; fx.blob(E[:-1],'#e8b84a'); fx.ink(E,7.); im=lay(im,fx)
    return gr(im,shake(f,214,16,8))
# ------------------------------------------------------------------ and one for the cat
CZ15=Cam((-64,166,54),(-60,150,-200),49)
@shot('z15',300)
def z15(f):
    """nothing is ever wasted"""
    g=two(f); FL=186; fl=(1. if FL<=g<FL+4 else .55 if FL+4<=g<FL+8 else 0); im=bg('oz15',lambda c:odesk(c,-256.,1.,top=0),CZ15).copy(); B0,B1,UP=54,112,106; TH=134; TA=148; T1,T2=200,214; m=Mod(); X=-116; wr=g<34 or 160<=g<FL
    sc_=math.sin(g*1.1); h_=dict(Rh=(-14+5*sc_,103,34+2*math.cos(g*.9)),Rk='pinch',Rf=(.2,-.5,.8),Rp=(0,-1,-.3),Lh=(30,99,30),Lk='relax',Lf=(-.4,-.2,1),Lp=(0,-1,0)); thr=sm((g-TH+8)/6.)*(1-sm((g-TA-6)/8.))
    fc=dict(mouth='smirk',mw=.8,look=(0,-1.),brow=(.4,1.)) if wr else dict(mouth='flat',mw=.8,look=(.9,-.1),brow=(.2,1.4),open=.8) if g<B0+10 else dict(mouth='flat',mw=.8,look=(.9,.0+.6*bl((g-UP)/30.)),brow=(1.2,1.4)) if g<TA+8 else dict(mouth='o',mw=.8,look=(-.9,.2),brow=(1.8,1.4),wide=.5) if g<T2+8 else dict(mouth='flat',mw=.8,look=(-.9,-.6),brow=(1.4,.8)) if g<T2+30 else dict(mouth='flat',mw=.9,look=(0,0),brow=(1.6,.6),open=.75)
    q=dict(root=(0,83,0),che=(0,12 if wr else 4,0),hea=((0,18,0) if wr else (30*(g<TA+8),0,0) if g<FL else (-34,4,0)),face=fc,brv=[(3*i,-13*i,-3) for i in(1,2,3)],**h_)
    if thr>0: q['Lh']=lp((30,99,30),(52,150,40),thr); q['Lk']='fist'; q['Lf']=(.3,1,.2)
    G(m,X,-224,0,**q); im=show(im,m,CZ15,LK(pal=PALN,lw=5.2)); im=odtop(im,CZ15); m=Mod(); lampdesk(m); wr and pencil9(m,V(X,0,-224)+V(q['Rh'])+V(2,-6,8),V(-.25,.8,-.3),.7); m.box((X-6,97.6,-176),rot(4),(14,.6,10),.3,CRD,'cd','c',None,0)
    # he has kept a piece
    u=bl((g-B0)/(B1-B0)); chw=math.sin(g*.75)*(g<B0-8); ly=0 if g<UP else 34*sm((g-UP)/30.)+3*math.sin(g*.13); hy_=3*math.sin(g*.09)*bl((g-UP)/30.); co=V(-6+hy_+6*bl((g-UP)/30.),97+ly,-146); dg=bl((g-UP)/16.); Rk_=(0,-16*dg,4*math.sin(g*.11)*dg)
    h=cat(m,dict(o=tuple(co),yaw=-16,k=1.,g=g,tail=.4*(1-dg)-.15*dg,R=Rk_,face=dict(open=.5 if g<B0-8 else .55 if g<UP else .75 if g<UP+24 else .45,look=(-.5 if g<40 else 0,0 if g<UP else -.4 if g<UP+24 else 0),pup=.5),hea=(-6 if g<40 else 8,3*chw-10*dg,3*chw*.5),sq=1.-.02*chw+.10*dg)); mo=h(0,-6.4,12.6); rb=3+29*u**.8; bc=V(mo)+nz(V(.05,.9,.35))*(rb*.96)
    if g>=TH:                                                   # she has a cord for that
        a=V(X,0,-224)+V(q['Lh'])+V(0,4,0); w9=co+V(0,16,0); t=bl((g-TH)/8.); 
        if g<TA+4: e=a+(w9-a)*t; m.chain([a+(e-a)*s_+V(0,22*math.sin(s_*3.14)*(1-bl((g-TH-6)/8.)),0) for s_ in np.linspace(0,1,9)],[.9]*9,BLS,'cord','c',None,0)
        else: a=V(50,118,-158); m.chain([a+(w9-a)*s_+V(0,-3*math.sin(s_*3.14),0) for s_ in np.linspace(0,1,7)],[.9]*7,BLS,'cord','c',None,0); m.cone(V(50,116,-158),V(50,119,-158),2.6,2.6,BLS,'cord','k',None,0,cap=.6)
        if t>=1: m.chain([co+V(math.sin(b)*15.6,15+1.5*math.sin(b*2),-1+math.cos(b)*15.6) for b in np.linspace(0,6.283,15)],[1.2]*15,BLS,'cord','w',None,0)
    # and something has come home in two pieces
    for t0,sd in((T1,-1),(T2,1)):
        if g>=t0-7: t=bl((g-t0+7)/7.); p=lp((-196,190,-246),(-206+24*(sd>0)+6,97,-160+16*(sd>0)),t); y=p[1]+26*math.sin(t*3.14)*(1-t*.3); bn=max(0,3*math.exp(-(g-t0)/3.)*abs(math.sin((g-t0)*.9))) if g>=t0 else 0; Q=rot(18*sd+(1-t)*160,(1-t)*200,0); o9=V(p[0],y+bn+4.6,p[2]); m.box(o9,Q,(11,3.6,17),.8,SKT if 1 else 0,'hb%d'%sd,'c',None,0); m.box(o9+Q@V(-sd*1.2,0,0),Q,(10.6,2.8,16),.5,CRD,'hb%d'%sd,'p',None,0); [m.cone(o9+Q@V(-sd*11,yy,z_),o9+Q@V(-sd*(13+1.5*(j%2)),yy,z_+3),1.2,.3,CRD,'hb%d'%sd,('t',j),None,0) for j,(yy,z_) in enumerate(((0,-12),(1,-5),(-1,2),(1,9)))]
    im=show(im,m,CZ15,LK(pal=PALN,ground=97.3,lw=5.2)); 
    if g>=B0: im=bubble9(im,CZ15,tuple(bc),rb,.5,.02*math.sin(g*.3),g)
    fx=Fx(); [dusty(fx,CZ15,(-196+10*(t0==T2),100,-146),(g-t0)/9.,.5,7,t0) for t0 in(T1,T2) if t0<=g<t0+9]; p=CZ15.pr(V(50,132,-158))[0]; im=glow(lay(im,fx),p[0],p[1],420,'#ffd084',.24)
    if fl: im=np.clip(im.astype(np.float32)*(1-.25*fl)+np.array((70,90,140),np.float32)*fl*.8,0,255).astype(np.uint8)
    if g>=242: r=keys(g,[(242,1700.),(262,190.,'out'),(270,190.),(277,0.,'in')]); c=CZ15.pr(V(h(0,4,0))+V(0,10,0))[0]; M=np.zeros((H,W),np.uint8); r>1 and cv2.circle(M,(int(c[0]*16),int(c[1]*16)),int(r*16),255,-1,cv2.LINE_AA,4); im=(im*(M[...,None]/255.)).astype(np.uint8)
    s1,s2=shake(f,T1,6,5),shake(f,T2,6,5); return gr(im,(s1[0]+s2[0],s1[1]+s2[1]) if g<242 else (0,0))
ORDO5='z1 z2 z3 z4 z5 z6 z7 z8 z9 z10 z11 z12 z13 z14 z15'
if __name__=='__main__':
    t=0
    for n in ORDO5.split(): print(n,t,SH5[n][0],end=' | '); t+=SH5[n][0]
    print(t,t/24)
