"""OVERDUE 6, "Broken Back": a man of many parts. two, at the moment"""
from od5 import *
from odfrank import *
from od5 import _bg
SH6={}
def shot(name,n):
    def d(fn): SH6[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
def FT(m,x,z,yaw=0,tag='ft',y=0,**p): return ftop(fpl(p,x,z,yaw,y),m,tag)[1]
def FL(m,x,z,yaw=0,tag='fl',y=0,**p): return flegs(fpl(p,x,z,yaw,y),m,tag)[1]
def FW(m,x,z,yaw=0,tag='fw',y=0,sew=9,**p): return frank(fpl(p,x,z,yaw,y),m,tag,sew)[1]
def halfb(m,o,R,sd,k=1.,tag='hb',g=0,thr=1.):
    """half a book. sd -1: the beginning. sd 1: the rest. the torn side is towards the other one"""
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k; m.box(f(sd*.6,-3.2 if sd>0 else 3.2,0),R,(11.6*k,.9*k,17.6*k),.7*k,SKT,tag,'c',None,0); m.box(f(0,0,0),R,(10.8*k,2.5*k,16.4*k),.4*k,CRD,tag,'p',None,0); [m.world([f(sd*10.9,y,z) for z in np.linspace(-15.6,15.6,6)],.5,2) for y in(-1.2,.1,1.3)]
    m.box(f(-sd*11.4,0,0),R,(1.0*k,3.6*k,17.2*k),.6*k,SKTD,tag,'s',None,0)
    for j,z in enumerate((-13,-7.5,-2,3.5,9,14)): w=math.sin(g*.35+j*2.); thr and m.chain([f(-sd*11.6,(j%3-1)*1.4,z),f(-sd*13.4,(j%3-1)*1.4+.8,z+w*.6),f(-sd*(15.2+.7*(j%2)),(j%3-1)*1.4-1.6-abs(w)*.8,z+1.5+w)],[.55*k,.5*k,.35*k],THR,tag,('t',j),None,0)
def bolt(f,L,k=1.):
    """how bright the window is: a flash and what is left of it"""
    o=0.
    for t0 in L:
        if f>=t0: o=max(o,(1.-.0*(f-t0)) if f<t0+3 else .62*math.exp(-(f-t0-3)/7.))
    return o*k
def lit(im,a,c=(150,175,235)): return im if a<.02 else np.clip(im.astype(np.float32)*(1+.35*a)+np.array(c,np.float32)*a*.42,0,255).astype(np.uint8)
CQ1=Cam((-96,166,18),(-86,130,-200),44)
@shot('q1',256)
def q1(f):
    """it was one book, yesterday"""
    g=two(f); LG=146; dk=sm((g-LG)/3.); A1,F1,A2,F2=22,50,66,112; im=warm(bg('oq1',lambda c:odesk(c,-300.,1.,top=0),CQ1),bg('oq1d',lambda c:odesk(c,-300.,.42,top=0),CQ1),dk).copy(); pal=PALN if dk<.5 else PALD; X=-96; B0=V(-96,101,-176)
    cl=keys(g,[(0,0.),(A1,0.),(34,1.,'io'),(F1-6,1.),(F1,0.,'in'),(A2,0.),(A2+14,1.,'io'),(F2,1.),(F2+7,0.,'in')]); hold=30<=g<F1-6 or A2+6<=g<96; trem=1.4*math.sin(g*2.6)*(34<=g<F1-6); br=g>=F2
    # she shows him how it was. it isn't
    hs=dict(Rh=(-34-20*(1-cl),101,36),Lh=(34+20*(1-cl),101,36),Rk='relax',Lk='relax',Rf=(.7,0,.6),Lf=(-.7,0,.6),Rp=(1,0,-.4),Lp=(-1,0,-.4)); hs['Rh']=(-(19+16*(1-cl))+trem*.4,103,44); hs['Lh']=((19+16*(1-cl))-trem*.4,103,44); of=sm((g-96)/8.) if g>=96 else 0
    if g<A1: s=sm(g/9.); hs.update(Rh=lp((-46,120,36),(-35,103,44),s),Lh=lp((46,120,36),(35,103,44),s))
    if of and g<F2+6: hs.update(Rh=lp((-19,103,44),(-46,128,34),of),Lh=lp((19,103,44),(46,128,34),of),Rk='open',Lk='open',Rf=(-.2,1,.4),Lf=(.2,1,.4),Rp=(.4,0,1),Lp=(-.4,0,1))
    elif F2+6<=g: s=sm((g-F2-6)/8.); hs.update(Rh=lp((-46,128,34),(-34,99,30),s),Lh=lp((46,128,34),(34,99,30),s),Rf=(-.3,-.2,1),Lf=(.3,-.2,1),Rp=(0,-1,0),Lp=(0,-1,0)) if g<LG+16 else hs.update(Rh=(-44,130,28),Lh=(44,130,28),Rk='open',Lk='open',Rf=(-.4,1,.2),Lf=(.4,1,.2),Rp=(0,0,1),Lp=(0,0,1))
    fc=dict(mouth='flat',mw=.8,look=(-.4*math.cos(g*.24),-.8),brow=(1.2,1.)) if g<A1 else dict(mouth='grit',mw=1.1,look=(0,-.8),brow=(-1.2,.8)) if g<F1-4 else dict(mouth='flat',look=(0,-.8),brow=(1.4,.4)) if g<A2 else dict(mouth='zunge',look=(0,-.8),brow=(-.4,.9)) if g<96 else dict(mouth='smirk',mw=.8,look=(0,-.7) if g<104 else (.9,0),brow=(1.6,1.6)) if g<F2 else dict(mouth='flat',mw=.8,look=(.9,-.2),brow=(-.6,.2),open=.6) if g<LG else dict(mouth='o',wide=.8,brow=(1.8,1.5),look=(0,.5) if g<LG+26 else (0,-.7),pin=1)
    m=Mod(); G(m,X,-224,0,root=(0,83,0),che=(0,10-4*of+(2*math.sin(g*.5) if 34<=g<F1-6 else 0),0),hea=(0 if not(104<=g<LG) else 30,10 if g<104 else 2,0),face=fc,brv=[(3*i,-13*i,-3) for i in(1,2,3)],**hs); im=show(im,m,CQ1,LK(pal=pal,lw=5.2)); im=odtop(im,CQ1,1-.58*dk)
    m=Mod(); lampdesk(m); wb=2.2*math.sin(g*.8)*(96<=g<F2); jit=(1.2*math.sin(g*2.9)*(g>=LG+4)); po=sm((g-104)/7.)*(1-sm((g-F2-8)/8.))
    for sd in(-1,1):
        gap=11.6*1.05+(1-cl)*(14 if g<F1 else 12); tl=(1-cl)*4; fall=(g>=F1 and g<A2) or g>=F2; q9=bl((g-(F1-6 if g<A2 else F2))/6.) if fall else 0; bn=3*abs(math.sin((g-(F1 if g<A2 else F2+7))*.8))*math.exp(-max(0,g-(F1 if g<A2 else F2+7))/3.) if fall and q9>=1 else 0
        halfb(m,B0+V(sd*gap,.4+bn*(sd>0)+max(0,jit*sd),1.2*sd),rot(4*sd*(1-cl)+wb*.6,0,wb*.5-sd*tl*0),sd,1.05,'hb%d'%sd,g)
    # somebody has to try whether it holds
    co=V(-22,97,-150); pw=B0+V(20,10,8); cq=dict(o=tuple(co),yaw=-34,k=1.,g=g,tail=.5,face=dict(open=.55 if g<LG else 1.,look=(-.7,.1) if g<LG else (-.9,-.4),pup=.5 if g<LG else .35,mouth='cat'),hea=(-12,0,0),puff=.6*(g>=LG))
    if po>.02: cq['paws']=[tuple(lp(tuple(co+rot(-34)@V(-5.4,3,14)),tuple(pw),po)),tuple(co+rot(-34)@V(5.4,3,14))]
    cat(m,cq); im=show(im,m,CQ1,LK(pal=pal,ground=97.3,lw=5.2)); fx=Fx()
    if g>=LG+8:                                                 # and out of the one an arm, and out of the other a boot
        m=Mod(); u=sm((g-LG-8)/9.); u2=sm((g-LG-14)/9.); out=sm((g-LG-86)/12.); a0=B0+V(-24,2,0); a1=B0+V(24,2,0); gr_=math.sin(g*.42); i0=m.snap(); S1=.62
        PT=LG+36; pat=sm((g-PT)/8.)*(1-sm((g-PT-34)/8.)); hdp=V(X,176,-206); w1=lp(tuple(a0+V(-14+8*gr_,58*u,16)),tuple(hdp+V(-4,8+6*abs(math.sin(g*.55)),14)),pat); w1=V(w1)+V(-90,130,60)*out**1.5; el=ik(a0,w1,40,44,V(-1,.3,.2)); m.cone(a0,el,8.6,7.6,FCT,'ha','u',gg:=m.grp(),2); m.cone(el,el+(w1-el)*.2,7.6,8.,FCT,'ha','u',gg,2); i=m.cone(el+(w1-el)*.12,w1-nz(w1-el)*1.5,7.,5.6,FSP,'ha','f',None,0); m.decals.append(dict(o=el+(w1-el)*.6,R=frame(nz(w1-el),V(.3,0,1)),prims=[i],draw=lambda K:anchor(K,.8),obj='ha',mats=[FSP],shade=(.72,.62,.70),sc=.7)); ud=nz(w1-el); hand(m,w1,ud if pat<.5 else (.6,-.5,-.5),(0,.1,1) if pat<.5 else (0,-1,-.2),1,'open' if pat<.5 else 'relax','hh',g_mat=FSK,skin=FSK,sc=1.6)
        an=a1+V(8+7*math.sin(g*.5),56*u2+6*math.sin(g*.8),10)+V(100,140,60)*out**1.5; kn=ik(a1,an,34,34,V(1,.1,.4)); m.cone(a1,kn,8.4,7.,FTR,'lb','u',gg:=m.grp(),0); m.cone(kn,kn+(an-kn)*.5,7.,7.6,FTR,'lb','u',gg,2); u_=nz(an-kn); F=frame(-u_,V(.5,.2,1)); fo=lambda x,y,z:an+F@V(x,y,z)*.68; g9=m.grp(); m.cone(kn+(an-kn)*.42,kn+(an-kn)*.56,8.6,8.2,FBTD,'lb','cf',None,0,cap=1.); m.cone(kn+(an-kn)*.5,fo(0,-4,-1),7.2,6.4,FBT,'lb','b',g9,0); m.ell(fo(0,-8,4),F,(6.6,5.8,8.4),FBT,'lb','b',g9,3); m.box(fo(0,-10.4,14),F,(6.8,4.2,7.6),3.4,FBT,'lb','b',g9,3); m.box(fo(0,-15.4,6),F,(7,1.3,13.4),1.,FBTD,'lb','so',None,0)
        im=show(im,m,CQ1,LK(pal=pal,ground=None,lw=5.2)); 
        if g<LG+20: s=CQ1.pr(B0+V(0,16,10))[0]; t=(g-LG-8)/12.; [fx.ink([(s[0]+math.cos(b)*(150+120*t),s[1]+math.sin(b)*(90+80*t)),(s[0]+math.cos(b)*(230+170*t),s[1]+math.sin(b)*(150+120*t))],np.array([9.,2.])*(1-t)+1,'#dfe8ff') for b in np.linspace(-2.9,-.2,9)]
    im=lay(im,fx); p=CQ1.pr(V(50,132,-158))[0]; im=glow(im,p[0],p[1],420,'#ffd084',.24*(1-dk)) if dk<1 else im; im=lit(im,bolt(f,(LG,)))
    s1,s2,s3=shake(f,F1,5,5),shake(f,F2+6,6,6),shake(f,LG+8,10,8); return gr(im,(s1[0]+s2[0]+s3[0],s1[1]+s2[1]+s3[1]))
# ------------------------------------------------------------------ these are mine
CQ2=Cam((14,98,286),(10,88,0),50)
def hallw(key,cam,dk=.70,moon=1.3): return bg(key,lambda c:olib(c,dk,0,moon),cam)
HW=lambda **k:dict(dict(Rk='relax',Lk='relax',Rf=(0,-.35,1),Lf=(0,-.35,1),Rp=(0,-1,0),Lp=(0,-1,0)),**k)
def knuck(g,sp=.42,A=30,x=46,up=16,y=40,dy=5):
    """on his hands: they do the walking, and what is left of him swings through"""
    s=math.sin(g*sp); c=math.cos(g*sp); return HW(root=(3*s,y+dy*abs(c),0),Rh=(-x,9+max(0,c)*up,24+A*s),Lh=(x-2,9+max(0,-c)*up,24-A*s),che=(8*s,14,-4*s),hea=(-6*s,-10,3*s))
def step9(g,sp=.42,A=26,up=16,y=94,out=0.,bob=5):
    s=math.sin(g*sp); c=math.cos(g*sp); return dict(root=(0,y+bob*abs(c)-bob,0),Ra=(-15-4*out,17+max(0,c)*up,2+A*s),La=(12+4*out,11+max(0,-c)*up,2-A*s),Rft=(-10,14*max(0,c)-12*max(0,s)*(c<0),0),Lft=(12,14*max(0,-c)-12*max(0,-s)*(c>0),0),pel=(6*s,4,-3*s))
@shot('q2',232)
def q2(f):
    """so close"""
    g=two(f); im=hallw('oq2',CQ2,.80).copy(); m=Mod(); L0,T0=8,20; LX=92; NT=46; R1=84; S1=100; R2=124; S2=138; TN=168; GO=196
    # what he stands on, as a rule
    lx=LX+34*sm((g-S1)/8.)+34*sm((g-S2)/8.); ly=max(0,260*(1-g/float(L0))) if g<L0 else 0; sq=9*math.exp(-(g-L0)/4.)*math.cos((g-L0)*.5) if g>=L0 else 0; hopp=lambda t0:16*math.sin(math.pi*bl((g-t0)/8.)) if t0<=g<t0+8 else 0; hy=hopp(S1)+hopp(S2); tap=(g>=TN-26 and g<TN)*max(0,math.sin((g-TN+26)*.9))
    tr=180*sm((g-TN)/10.); go=max(0,g-GO); wa=step9(go,.5,30,18,94) if go>0 else {}
    LQ_=dict(root=(0,94-max(0,sq)-3*tap,0),Ra=(-17,17+hy,0),La=(14,11+hy+0*tap,2+6*tap),Lft=(20+10*tap,-24*tap,0),pel=(0,0,0),g=g); LQ_['root']=(0,LQ_['root'][1]+hy,0)
    if g<L0+16: LQ_['Rkn']=(-.8,0,1); LQ_['Lkn']=(.8,0,1)
    if go>0: LQ_.update(wa)
    FL(m,lx+go*5.2,-6,-10*(1-tr/180.)+ (tr if go<=0 else 90+90*(1-sm(go/8.))),'fl',ly,**LQ_)
    # and the rest of him
    ty=max(0,300*(1-(g-T0+10)/10.)) if g<T0 else 0; tx=-104+46*sm((g-62)/20.)+30*sm((g-R2+14)/12.)+30*sm((g-GO-8)/20.); wk=62<=g<82 or R2-14<=g<R2-2 or g>=GO+8; k_=knuck(g,.52,22,48,14,40,4) if wk else HW(root=(0,38-5*max(0,math.exp(-(g-T0)/4.)*math.cos((g-T0)*.6)) if g>=T0 else 60,0),Rh=(-48,9,26),Lh=(46,9,26),che=(0,10,0),hea=(0,-8,0))
    rc=lambda t0:sm((g-t0)/7.)*(1-sm((g-t0-19)/7.)); a1=rc(R1); a2=rc(R2); fl_=lambda t0:sm((g-t0-15)/4.)*(1-sm((g-t0-34)/10.)); f1_,f2_=fl_(R1),fl_(R2)
    bw=g<NT; hair=sm((g-T0)/3.)*(1-sm((g-NT+8)/5.)); 
    if a1>0 or a2>0 or f1_>0 or f2_>0:
        a=max(a1,a2); f9=max(f1_,f2_); k_=HW(**{**k_,'root':(18*a+16*f9,38-14*f9+6*a*(1-f9),4),'che':(14*a,10+30*f9+8*a,-10*a),'hea':(16*a,-14-20*f9,0),'Rh':(-40,9,26),'Lh':lp((46,9,26),(86,96,18),a*(1-f9)),'Lk':'open' if a>.4 and f9<.5 else 'relax','Lf':lp((0,-.35,1),(1,.1,.1),a*(1-f9)),'Lp':lp((0,-1,0),(0,-1,.3),a)}); 
        if f9>0: k_['Lh']=lp(k_['Lh'],(78,10,30),f9)
    if g>=TN+6 and g<GO+8: s=sm((g-TN-6)/8.); k_.update(hea=(20*s,6*s,0))
    fc=dict(eyes='zu',mouth='flat',mw=.6) if g<NT-10 else dict(mouth='o',mw=.8,look=(0,.6),brow=(1.6,1.4)) if g<NT else dict(mouth='flat',mw=.7,look=(-.6*math.cos((g-NT)*.35),0),brow=(1.4,1.)) if g<62 else dict(mouth='grins',look=(.9,-.1),brow=(1.9,1.2)) if g<S1+4 or R2-12<=g<S2+2 else dict(eyes='zu',mouth='grit',mw=.8) if S1+4<=g<S1+14 or S2+2<=g<S2+12 else dict(mouth='flat',mw=.8,look=(.9,.1),brow=(1.8,-.2)) if g<GO else dict(mouth='o',mw=.8,look=(.9,.1),brow=(1.9,.6))
    FT(m,tx,14,20,'ft',ty,g=g,hw=.0,face=fc,**k_); im=show(im,m,CQ2,LK(pal=PALD,lw=5.)); fx=Fx()
    if hair>0:                                                  # it's in his face
        pass
    for t0,x in((L0,LX),(T0,-104)):
        if t0<=g<t0+12: [dusty(fx,CQ2,(x+sx*34,5,20),(g-t0)/12.,.9,8,t0+sx) for sx in(-1,1)]
    for t0,x in((R1+17,-10),(R2+17,40)):
        if t0<=g<t0+10: dusty(fx,CQ2,(x+60,6,40),(g-t0)/10.,.6,7,t0)
    im=lay(im,fx); im=lit(im,bolt(f,(0,)),(120,140,200)); s1,s2=shake(f,L0,9,8),shake(f,T0,14,9); return gr(im,(s1[0]+s2[0],s1[1]+s2[1]))
# ------------------------------------------------------------------ after them
CQ3=Cam((-104,58,336),(24,92,-330),58)
@shot('q3',120)
def q3(f):
    """one runs, one walks on his hands, one has wheels"""
    g=float(f); im=hallw('oq3',CQ3).copy(); m=Mod(); zf=lambda t:-860+1290*(max(0,t)/80.)**1.12
    zl=zf(g); 
    if zl<330:                                                  # every fourth step is a leap
        cyc=22.; u=(g%cyc)/cyc; n=int(g/cyc); jp=bl((u-.45)/.5); 
        if u<.45: q=step9(g,.9,44,26,94,0,8); q['pel']=(6*math.sin(g*.9),10,0)
        else: h=58*4*jp*(1-jp); sp=math.sin(jp*math.pi); q=dict(root=(0,96+h,0),pel=(0,6-18*sp,0),Ra=(-18,17+h+34*sp,-62*sp),La=(14,11+h+44*sp,74*sp),Rft=(-10,54*sp,0),Lft=(8,44*sp,0),Rkn=(-.3,-.2,.6),Lkn=(.3,.6,.6))
        FL(m,34+18*math.sin(g*.07),zl,0,'fl',g=g,**q)
    zt=zf(g-15)
    if g>15 and zt<330: q=knuck(g,.62,52,50,34,44,16); q['che']=(q['che'][0],26,q['che'][2]); q['hea']=(0,-24,q['hea'][2]); FT(m,-30,zt,4,'ft',g=g,hw=.8+.2*math.sin(g*.6),face=dict(mouth='schrei',mw=.8,brow=(2.,.8),look=(.4,0)),**q)
    zg=zf(g-28)
    if g>28 and zg<340: q=pushpose(g,16,22,1.2); q.update(Rh=(-34+0*g,112,26-18*math.sin(g*.39)),Lh=(34,104,22+18*math.sin(g*.39)),Rk='fist',Lk='fist',face=dict(mouth='grit',brow=(-1.,.8),look=(0,0))); G(m,64,zg,0,**q)
    im=show(im,m,CQ3,LK(pal=PALD,lw=4.6 if g<60 else 5.4)); fx=Fx()
    for t0,x,z_ in((0,34,zl),(15,-30,zt),(28,64,zg)):
        if g>t0+4 and z_<250: [dusty(fx,CQ3,(x+(14 if q%2 else -14),5,z_-60*w-20),w,.42*bl((z_+1150)/900.)**1.5+.05,4,int(g*.11+q/3.)*3+q+t0) for q in range(2) for w in((g*.11+q/3.)%1.,)]
    im=lay(im,fx); a=5*bl((zt+600)/800.)*(zt<330); return gr(im,(a*math.sin(g*2.2),a*abs(math.cos(g*.62))*1.4))
# ------------------------------------------------------------------ what they would rather be doing
CQ4=Cam((0,104,-655),(0,122,-1200),50); BT=11.
def sitt(**k):
    """he can sit down. he is flat underneath"""
    return {**dict(root=(0,3,0),thr=0),**k}
def jig9(g):
    """the dance: sixteen beats of it. gives a pose, and where on the floor, and which way round"""
    b=g/BT; n=int(b); u=b-n; s=math.sin(math.pi*u); X=0; yw=0; h=0
    if n<4:                                                     # heel, toe, heel, toe, going sideways
        sd=1 if n%2==0 else -1; X=[-34,34][n%2]*sm(min(1,u*2.2))+[34,-34][n%2]*(1-sm(min(1,u*2.2))) if n else -34*sm(min(1,u*2.2)); h=20*max(0,math.sin(math.pi*min(1,u*2.2))); t=max(0,math.sin((u-.5)*12.57))*(u>.5)
        q=dict(root=(0,94+h-4*(1-s),0),pel=(8*sd,4,9*sd),Ra=(-17,17+h+(20*t if sd<0 else 0),4),La=(14,11+h+(20*t if sd>0 else 0),6),Rft=(-14,-30*t*(sd<0),0),Lft=(14,-30*t*(sd>0),0),Rkn=(-.7,0,1),Lkn=(.7,0,1))
    elif n<8:                                                   # up with it
        k=sm(min(1,u*2.4))*(1-sm(max(0,u-.62)/.38)); R_=n%2==0; h=7*s
        q=dict(root=(0,95+h,0),pel=(0,-8*k,(-7 if R_ else 7)*k),Ra=lp((-17,17+h,2),(-26,134,64),k) if R_ else (-13,17,0),La=lp((14,11+h,2),(24,136,66),k) if not R_ else (10,11,0),Rft=(-10,-64*k,0) if R_ else (-8,0,0),Lft=(12,-40*k,0) if not R_ else (10,0,0),Rkn=(-.4,.7,1),Lkn=(.4,.7,1))
    elif n<12:                                                  # down with everything
        k=sm(min(1,u*2.6)); R_=n%2==0; h=9*s; d_=sm(min(1,(b-8)*3)) if n==8 else 1; y=94-46*d_
        a,c=((-20,18+h,70),(-20,17,8)); q=dict(root=(0,y+h,0),pel=(0,-10,0),Ra=lp(c,a,k) if R_ else lp(a,c,k),La=lp((18,11,8),(20,14+h,74),k) if not R_ else lp((20,14+h,74),(18,11,8),k),Rft=(-14,-40*(k if R_ else 1-k),0),Lft=(14,-36*(k if not R_ else 1-k),0),Rkn=(-.9,.7,.7),Lkn=(.9,.7,.7))
    elif n<15:                                                  # and round
        v=(b-12)/3.; yw=1080*sm(v); h=0; q=dict(root=(4,101,0),pel=(0,0,0),La=(4,19,0),Lft=(0,48,0),Ra=(-20,62,14),Rft=(-60,30,0),Rkn=(-1,.1,.5),Lkn=(.2,0,1)) if .06<v<.94 else dict(root=(0,92,0))
    else:
        w=bl((b-15)/.9); h=40*4*w*(1-w); yw=0; q=dict(root=(0,94-14*sm((b-15.8)*3)+h,-6),pel=(-14,-6,0),La=(12,11+h,-14),Lft=(30,0,0),Ra=(-34,(20 if w>=1 else 30)+h,46),Rft=(-20,-46*sm((b-15.4)*3),0),Rkn=(-.4,.4,1),Lkn=(.6,.1,1))
    return q,X,yw
CQ4B=Cam((6,64,-850),(2,74,-1200),46)
@shot('q4',282)
def q4(f):
    """if one lets them"""
    g=two(f); m=Mod(); ZD=-1085; st=6; EN=st+int(BT*16.); CL=EN+18; TU=CL+20; CU=TU+22; b=(g-st)/BT; bop=abs(math.sin(math.pi*max(0,b)))*(b<16)
    if g<st: q,X,yw=dict(root=(0,94,0)),0,0
    else: q,X,yw=jig9(min(g,EN+int(BT*.8))-st)
    if g>=TU:
        t=sm((g-TU)/8.); q=dict(root=(0,lerp1(t,q['root'][1],94),0)); yw=-38*t; c_=sm((g-CU)/9.)*(1-sm((g-CU-20)/9.)); q.update(root=(0,94-22*c_,-4*c_),pel=(0,20*c_,0),La=(14-20*c_,11+3*c_,2-34*c_),Lft=(16,34*c_,0),Ra=(-17,17,2+8*c_),Rkn=(-.5,0,1),Lkn=(.9,0,.9)); sc_=g>=CU+36 and .5+.5*math.sin(g*.5) or 0; 
        if sc_: q.update(La=(10,12,14+14*(sc_-.5)),Lft=(-20,26,0),pel=(8,6,4))
    near=st+4*BT<=g<EN+int(BT*.9)+8; cam=CQ4B if near else CQ4; im=bg('oq4b' if near else 'oq4',lambda c:olib(c,.74 if near else .66,0,1.6),cam).copy(); lp9=cam.pr(V(X*.6,2,ZD))[0]; k9=cam.F/((V(0,0,ZD)-cam.p)@cam.f); fx=Fx(); [fx.blob([(lp9[0]+math.cos(a)*r*k9,lp9[1]+math.sin(a)*r*k9*(.30 if near else .22)) for a in np.linspace(0,6.283,49)[:-1]],'#cfe0ff',al) for r,al in((128,26),(112,34),(98,38))]; im=lay(im,fx)
    fr=CL<=g<TU; fr and q.update(root=(0,q['root'][1]+3*math.sin(g*2.4)*math.exp(-(g-CL)/5.),0))
    FL(m,X,ZD,yw,'fl',g=g,**q)
    # the house is full
    for i,(x,z,k) in enumerate(((-150,-1130,1.),(152,-1130,1.),(-206,-1010,1.02),(208,-1010,1.02))): plinth(m,x,z,92,'pl%d'%i); [bust,globe,lampg][i%3 if 0 else 0](m,(x,92+2.*bop*(i%2==0)+2*(1-bop)*(i%2)*(b<16),z),rot((26 if x<0 else -26),6*bop,5*math.sin(math.pi*max(0,b)+i)*(b<16)),1.12,'mb%d'%i)
    ny=near
    # the other half of him has never seen it from outside
    cp=CL<=g<CU+16; w=abs(math.sin((g-CL)*.62)); nd=6*bop; k_=sitt(root=(0,3,0),che=(0,4-2*bop,3*math.sin(math.pi*max(0,b)*.5)),hea=(0,-4+nd*.6,4*math.sin(math.pi*max(0,b)*.5)),Rh=(-44,14,34),Lh=(42,14,34),Rk='relax',Lk='relax',Rf=(0,-.3,1),Lf=(0,-.3,1),Rp=(0,-1,0),Lp=(0,-1,0))
    if cp: k_.update(Rh=(-7-26*w,62,44),Lh=(9+24*w,62,46),Rk='open',Lk='open',Rf=(.2,.9,.5),Lf=(-.2,.9,.5),Rp=(1,0,0),Lp=(-1,0,0),hea=(0,-6,3*math.sin(g*.3)))
    ny or FT(m,-148,-868,152,'ft',g=g,face=dict(mouth='smirk',look=(.2,0),brow=(1.8,1.6)),**k_)
    ny or G(m,128,-862,206,'gg',root=(0,83,0),Rh=(-10,118+2*bop,30),Lh=(10,114+2*bop,32),Rk='fist',Lk='fist',Rf=(.3,1,.1),Lf=(-.3,1,.1),che=(0,0,2*math.sin(math.pi*max(0,b)*.5)),hea=(6,2*bop,3*math.sin(math.pi*max(0,b)*.5)),face=dict(mouth='smirk'),brv=[(3*i,-13*i,-3) for i in(1,2,3)])
    ny or cat(m,dict(o=(74,0,-800),yaw=168,k=1.,g=g,tail=.5,hea=(0,0,6*math.sin(math.pi*max(0,b)*.5)),face=dict(open=.6)))
    im=show(im,m,cam,LK(pal=PALN if near else PALD,lw=5.2 if near else 4.8)); fx=Fx()
    if b<16:                                                    # every beat has a floor under it
        n=int(max(0,b)); t=(max(0,b)-n)*BT/8.; t<1 and n not in(12,13,14) and dusty(fx,cam,(X,3,ZD+16),t,.34,6,n)
    if 12<=b<15: c=cam.pr(V(X,60,ZD))[0]; [fx.ink([(c[0]+math.cos(a+g*.9)*r,c[1]+dy+math.sin(a+g*.9)*r*.2) for a in np.linspace(0,1.7,10)],np.sin(np.linspace(0,3.14,10))*6+.4,'#dfe8ff',170) for r,dy in((120,-70),(150,10),(130,90))]
    im=lay(im,fx); c=cam.pr(V(X,110,ZD))[0]; return gr(glow(im,c[0],c[1]-60,620 if near else 420,'#bcd4ff',.24))
# ------------------------------------------------------------------ hold on
def side6(zc): return Cam((-262,112,zc),(290,104,zc+36),54)
@shot('q5',150)
def q5(f):
    """a sleigh ride"""
    g=float(f); v=9.6; z0=-1150+v*g; cam=side6(z0+20); im=olib(cam,.72,0,1.3); m=Mod(); LS=0; BR=134; sp=1.; bk=sm((g-BR)/5.)
    # legs in front
    zl=z0+168-20*bk; cyc=20.; u=(g%cyc)/cyc; q=step9(g,.86,46,28,94,0,9); q['pel']=(5*math.sin(g*.86),16,0); q['root']=(0,q['root'][1],0)
    if bk>0: q=dict(root=(0,80,-26*bk),pel=(0,-24*bk,0),Ra=(-17,18,34),La=(14,13,38),Rft=(-10,-34,0),Lft=(10,-34,0))
    L=FL(m,0,zl,0,'fl',g=g,**q)
    # her, on the end of a cord
    zg=z0+28+10*math.sin(g*.13); lean=-20+5*math.sin(g*.21)+30*bk; sw=8*math.sin(g*.17); hy=106; q=dict(root=(sw,76,0),pel=(0,-10,0),che=(4*math.sin(g*.2),lean,3*math.sin(g*.17)),hea=(0,12,0),Rh=(-6+sw,104,44),Lh=(6+sw,100,42),Rk='fist',Lk='fist',Rf=(.2,.1,1),Lf=(-.2,.1,1),Ra=(-9,16,26+4*math.sin(g*.3)),La=(9,16,16-4*math.sin(g*.3)),Rft=(-6,-6,0),Lft=(6,-6,0),brv=[(3*i*math.sin(g*.3+i*.6),-4*i+4*math.sin(g*.44-i),-11*i) for i in(1,2,3)],sk=(0,4,-9),face=dict(mouth='schrei' if g<44 or g>BR else 'grins',mw=.9,brow=(1.6,1.4),look=(0,0),wide=.6*(g<44)))
    G(m,0,zg,0,**q); hnd=V(sw,103,zg+46); bl_=V(L['r'](0,0,-15)); m.chain([hnd+(bl_-hnd)*t+V(0,(-3+2.*math.sin(g*2.1+t*5))*math.sin(t*3.14),0) for t in np.linspace(0,1,9)],[1.1]*9,BLS,'cord','c',None,0); m.chain([V(L['r'](math.sin(a)*18.6,1.4,math.cos(a)*15)) for a in np.linspace(0,6.283,15)],[1.3]*15,BLS,'cord','w',None,0)
    # and the trolley on the end of her, with him on it, who rows
    zt=z0-92+7*math.sin(g*.11)+34*bk; by=2.*abs(math.sin(g*.7)); trolley(m,(0,by,zt),0,1.,1.5*math.sin(g*.7),g,1); [m.chain([V(s*12+sw*.6,88,zg-14),V(s*13,90,(zg+zt)/2+18),V(s*13,92+by,zt+34)],[1.]*3,BLS,'cd2',s,None,0) for s in(-1,1)]
    r=math.sin(g*.34); k_=sitt(root=(0,83+by,-6),che=(0,10+16*r,0),hea=(0,-6-10*r,0),Rh=(-52,92+by,30-40*r) if 0 else (-60,74+26*max(0,math.cos(g*.34)),20-52*r),Lh=(56,74+26*max(0,math.cos(g*.34)),20-52*r),Rk='relax',Lk='relax',Rf=(0,-1,.2),Lf=(0,-1,.2),thr=0)
    if g<44: k_.update(Rh=(-40,150,20),Lh=(40,152,22),Rk='open',Lk='open',Rf=(-.3,1,0),Lf=(.3,1,0),che=(0,-10,0),hea=(0,0,0))
    FT(m,0,zt,0,'ft',g=g,hw=.9+.2*math.sin(g*.7),face=dict(mouth='schrei' if g<44 or g>BR else 'grins',brow=(1.8,1.5),look=(0,0),wide=.6*(g<44)),**k_); 
    cat(m,dict(o=(0,82+by,zt+22),yaw=-34,k=.8,g=g,tail=.7,face=dict(open=.45,look=(-.2,0)),hea=(-10,0,0))) if 0 else None
    im=show(im,m,cam,LK(pal=PALD,lw=4.8)); fx=Fx(); [dusty(fx,cam,(-14,4,z_-30-60*w),w,.5,5,int(g*.12+q_/2.)*2+q_+i*9) for i,z_ in enumerate((zl,zg,zt)) for q_ in range(2) for w in((g*.12+q_/2.)%1.,)]
    streaks(fx,g,0.,9,'#cfe0ff',46,3) if 44<=g<BR else None; im=lay(im,fx); c=bl((g-BR-6)/7.)
    if c>0: fx=Fx(); star(fx,1240,560,1900*c**1.1,n=13,cols=(('#5a3a8a',1.),('#cfe0ff',.78),('#ffffff',.52)),seed=2.); im=lay(im,fx)
    return gr(im,shake(f,BR,16,10))
# ------------------------------------------------------------------ nearly
CQ6=Cam((0,112,330),(4,108,0),48)
@shot('q6',236)
def q6(f):
    """all there. only"""
    g=two(f); im=hallw('oq6',CQ6,.84).copy(); m=Mod(); CLR=16; DN=62; LK_=104; GO=128; BMP=206; z=0; go=max(0,g-GO); u=bl(go/float(BMP-GO)); z=-880*u**1.5
    look=sm((g-DN)/8.)*(1-sm((g-LK_)/8.)); tup=sm((g-26)/8.)*(1-sm((g-DN+6)/7.)); wk=step9(go,.62,30,20,94) if go else dict(root=(0,94,0)); 
    if g<BMP+6:
        i0=m.snap(); L=FL(m,0,z,180,'fl',g=g,cut=0,**wk); r9=L['r'](0,2.5,0); wv=16*math.sin(g*.8)
        T_=dict(root=(r9[0],r9[1],r9[2]-z),cut=0,che=(0,-4+26*look-8*bl(go/20.),0),hea=(0,-4+34*look,8*tup),Rh=(-60,84,12),Lh=(52,80,12),Rf=(0,-1,.2),Lf=(0,-1,.2))
        if tup>0: T_.update(Lh=lp((52,80,12),(44,150,44),tup),Lk=((82,98,62),)*4 and 'fist',Lf=lp((0,-1,.2),(-.6,.5,.4),tup),Lp=(0,0,-1))
        if go>0: T_.update(Rh=(-70,150+wv,20),Lh=(66,150-wv,20),Rk='open',Lk='open',Rf=(-.5,1,.1),Lf=(.5,1,.1),Rp=(0,0,1),Lp=(0,0,1))
        FT(m,0,z,0,'ft',g=g,face=dict(eyes='zu',mouth='flat') if g<CLR+4 else dict(mouth='grins',look=(0,0),brow=(1.8,1.6)) if g<DN else dict(mouth='flat',mw=.8,look=(0,-.9),brow=(1.8,1.2)) if g<LK_ else dict(mouth='o',mw=.8,look=(0,0),brow=(2.,1.)) if g<GO else dict(mouth='schrei',mw=.9,brow=(2.1,1.),pin=1,wide=.8),**T_); sewn(m,V(L['r'](0,4.6,0)),rot(0),4,1.,'sw')
        if tup>.5: h9=V(44,150,44)+V(-4,6,4); m.cone(h9+V(3,2,3),h9+V(3,17,3),2.9,2.6,FSL,'fth','t',None,0)
    else:                                                       # a long way off, two noises
        t=g-BMP-6; y1=max(0,60-60*(t/6.)**2) if t<6 else 0; FL(m,46,-880,70,'fl',g=g,root=(0,18+y1*.6,0),pel=(0,-80,0),Ra=(-17,30+y1,52),La=(14,24+y1,58),Rft=(0,-60,0),Lft=(0,-60,0)); FT(m,-40,-880,10,'ft',g=g,**sitt(face=dict(eyes='zu',mouth='flat'),Rh=(-50,8,30),Lh=(48,8,30),root=(0,3+y1,0),Rk='relax',Lk='relax',Rf=(0,-.3,1),Lf=(0,-.3,1)))
    # her: she sees it first
    pt=sm((g-DN+10)/7.)*(1-sm((g-GO-4)/8.)); hs=sm((g-BMP+2)/6.); q=dict(root=(0,83,0),Rh=lp((-24,79,4),(-52,96,34),pt),Rk='point' if pt>.5 else 'relax',Rf=lp((0,-1,.2),(-.9,-.3,.4),pt),Lh=lp(lp((24,79,4),(14,122,22),pt),(24,79,4),hs),Lk='relax',Lf=lp(lp((0,-1,.2),(-.6,.6,.3),pt),(0,-1,.2),hs),hea=(-30 if g<GO else -44,0,0),brv=[(3*i,-13*i,-3) for i in(1,2,3)],face=dict(mouth='flat',look=(-.7,.2),brow=(.6,1.)) if g<DN-10 else dict(mouth='o',mw=.8,look=(-.7,-.3 if g<GO else .2),brow=(1.8,1.4)) if g<BMP else dict(eyes='zu',mouth='grit',mw=.8) if g<BMP+12 else dict(mouth='flat',look=(-.7,.1),brow=(.4,1.2),open=.7))
    G(m,122,22,-34,**q); cat(m,dict(o=(72,0,92),yaw=-24 if g<GO else -140,k=1.02,g=g,tail=.5,face=dict(open=.55,look=(-.6,.5)),hea=(-12,-10,0)))
    im=show(im,m,CQ6,LK(pal=PALD,lw=5.)); fx=Fx()
    if g<CLR+10: [dusty(fx,CQ6,(x,60,40),.30+.70*g/(CLR+10.),1.6,14,x+300) for x in(-70,0,70)]
    if g>=BMP and g<BMP+14: dusty(fx,CQ6,(0,40,-860),(g-BMP)/14.,.7,10,7); 
    if BMP<=g<BMP+5: p=CQ6.pr(V(0,90,-860))[0]; star(fx,p[0],p[1],90*(1-(g-BMP)/6.),n=10,cols=(('#ffd45a',1.),('#fffbe6',.6)),seed=3)
    im=lay(im,fx)
    if g<6: im=lit(im,1-g/6.,(200,215,255))
    return gr(im,shake(f,BMP,8,8))
# ------------------------------------------------------------------ a loose end
CQ7=Cam((-16,72,236),(4,54,0),47)
def crossl(**k):
    """on the floor, with her legs folded"""
    return {**dict(root=(0,17,0),pel=(0,4,0),Ra=(17,9,24),La=(-15,9,30),Rft=(60,0,0),Lft=(-60,0,0),Rkn=(-1,.32,.5),Lkn=(1,.32,.5),brv=[(3*i,-11*i,-4) for i in(1,2,3)]),**k}
def needle(m,p,d,k=1.,tag='nd'): p=V(p); d=nz(d); m.cone(p-d*9*k,p+d*9*k,1.1*k,.35*k,HOF,tag,'n',None,0)
def spool(m,o,R,k=1.,tag='sp'): f=lambda x,y,z:V(o)+R@V(x,y,z)*k; m.cone(f(0,0,0),f(0,2,0),6*k,6*k,BTS,tag,'a',None,0,cap=.6*k); m.cone(f(0,2,0),f(0,10,0),4.6*k,4.6*k,THR,tag,'t',None,0,cap=.6*k); m.cone(f(0,10,0),f(0,12,0),6*k,6*k,BTS,tag,'b',None,0,cap=.6*k); [m.world([f(math.sin(a)*4.8,y,math.cos(a)*4.8) for a in np.linspace(0,6.283,19)],.7,2) for y in(3.6,5.2,6.8,8.4)]
@shot('q7',214)
def q7(f):
    """he's ticklish"""
    g=two(f); im=hallw('oq7',CQ7,.84).copy(); m=Mod(); P1,P2,P3=52,78,92; LKS=106; ID=134; ND=156; GL=182; X,Z=-52,34
    pl=lambda t:sm((g-t+5)/5.)*(1-sm((g-t-3)/5.)); pu=max(pl(P1),pl(P2),pl(P3)); idd=sm((g-ND+12)/9.); kd=9*math.exp(-(g-P1)/4.)*(g>=P1)+9*math.exp(-(g-P2)/4.)*(g>=P2)+9*math.exp(-(g-P3)/4.)*(g>=P3)
    hL=V(16,36,38); hR=V(-15,36,38)+V(4,0,0); pn=V(2,44,47)+V(-17,15,5)*pu if 34<=g<ID else None
    lk=dict(mouth='flat',mw=.8,look=(0,-.8),brow=(1.6,-.2)) if g<34 else dict(mouth='flat',mw=.7,look=(0,-.8),brow=(1.,1.4)) if g<P1+6 else dict(mouth='flat',mw=.7,look=(.9,.1),brow=(1.6,1.6)) if g<P2-10 else dict(mouth='zunge',mw=.8,look=(.8,.1),brow=(.4,1.4)) if g<LKS else dict(mouth='flat',mw=.8,look=(0,-.8) if (g-LKS)<8 or 16<=g-LKS<24 else (.9,.1),brow=(1.8,1.8),wide=.4) if g<ID else dict(mouth='grins',look=(0,0) if g<ND+4 else (-.6,.5),brow=(1.,1.6))
    hd=(30 if (P1+6<=g<P2-10 or P2-10<=g<LKS) else 0,10 if g<P1+6 else 0,0) if g<LKS else ((0,12,0) if (g-LKS)<8 or 16<=g-LKS<24 else (34,0,0)) if g<ID else (0,-4,0)
    q=crossl(che=(0,16-10*(g>=ID),0),hea=hd,face=lk,Rh=tuple(hR+V(-6,4,-2)),Lh=tuple(hL+V(6,4,-2)),Rk='claw',Lk='claw',Rf=(.7,.1,.7),Lf=(-.7,.1,.7),Rp=(1,.2,0),Lp=(-1,.2,0))
    if pn is not None: q.update(Rh=tuple(lp(q['Rh'],tuple(pn+V(-10,3,-3)),sm((g-34)/8.))),Rk='pinch',Rf=(.7,-.2,.6),Rp=(0,-.6,.8))
    if g>=ID: a=sm((g-ID-4)/7.); b=idd; q.update(Rh=tuple(lp(lp(tuple(hR+V(-6,4,-2)),(-14,104,-8),a),(-27,90,36),b)),Rk='pinch',Rf=lp((.6,.3,-.4),(0,1,.1),b),Rp=(1,0,.2))
    G(m,X,Z,10,**q); Rg=rot(10); W9=lambda v:V(X,0,Z)+Rg@V(v)
    for sd,h in((-1,hR),(1,hL)): halfb(m,W9(h+V(0,1,2)),Rg@rot(0,42,0),sd,.86,'hb%d'%sd,g)
    if pn is not None and g>=44: a,b=W9(hL+V(-9,3,3)),W9(pn+V(-1,0,2)); m.chain([a+(b-a)*t+V(0,-2*math.sin(t*3.14)*(1-pu),0) for t in np.linspace(0,1,7)],[.75]*7,THR,'pull','t',None,0)
    if g>=ND-6: nh=W9(V(q['Rh'])+V(1,14,3)); needle(m,nh,(.25,1,.1),1.1)
    if g>=ND-6: a=nh-nz(V(.25,1,.1))*9.; b=V(-118,14,66); m.chain([a+(b-a)*t+V(0,-26*math.sin(t*3.14),0) for t in np.linspace(0,1,13)],[.75]*13,THR,'thr','t',None,0)
    # him: something is pulling at him
    tk=max(0,1-abs(g-P1-6)/14.)*(g>=P1),max(0,1-abs(g-P2-8)/16.)*(g>=P2),max(0,1-abs(g-P3-9)/18.)*(g>=P3); t9=max(tk); sad=g<P1; wr=math.sin(g*1.5)*t9
    hop=9*(max(0,math.sin((g-P1)/6.*3.14)) if P1<=g<P1+6 else 0)+9*(max(0,math.sin((g-P2)/6.*3.14)) if P2<=g<P2+6 else 0)+10*(max(0,math.sin((g-P3)/6.*3.14)) if P3<=g<P3+6 else 0)
    k_=sitt(root=(0,3+hop,0),thr=1,che=(5*wr,18*(not sad and 0 or 1)*(1-.4*t9),7*wr),hea=(-26 if P1+4<=g else 0,12 if sad else -2,6*wr),Rh=(-36,10,36),Lh=(34,10,36),Rk='relax',Lk='relax',Rf=(0,-.3,1),Lf=(0,-.3,1),Rp=(0,-1,0),Lp=(0,-1,0))
    if t9>.15: k_.update(Rh=(-6+3*wr,26+hop,30),Lh=(26-3*wr,24+hop,26),Rk='claw',Lk='claw',Rf=(1,0,-.1),Lf=(-1,0,-.1),Rp=(0,0,-1),Lp=(0,0,-1))
    fc=dict(mouth='flat',mw=.7,look=(0,-.8),brow=(2.2,-.4),open=.75) if sad else dict(mouth='o',mw=.8,wide=1.,pin=1,brow=(2.2,2.),look=(0,.2)) if g<P1+7 or P2<=g<P2+4 else dict(eyes='froh',mouth='schrei',mw=1.,brow=(2.,2.)) if t9>.12 else dict(mouth='flat',mw=.7,look=(-.9,0),brow=(1.8,1.2)) if g<ID else dict(mouth='smirk',look=(-.9,.1),brow=(2.,1.6))
    FT(m,78,0,-14,'ft',g=g+8*t9*math.sin(g),face=fc,**k_)
    # they are not talking to anybody
    tap=max(0,math.sin(g*.5)); FL(m,170,-96,150,'fl',g=g,root=(0,94,0),Lft=(20,-22*tap,0),La=(18,11,8),pel=(0,0,4))
    cat(m,dict(o=(-122,0,40),yaw=30,k=1.,g=g,tail=.5,face=dict(open=.6,look=(.6,.3)),hea=(16,-4,0))); g>=ND-20 and spool(m,(-112,0,70),rot(20),1.1)
    im=show(im,m,CQ7,LK(pal=PALD,lw=5.2)); fx=Fx()
    for t0 in(P1,P2,P3):
        if t0<=g<t0+9: t=(g-t0)/9.; c=CQ7.pr(V(78,64,6))[0]; [fx.ink([(c[0]+sx*(150+40*t),c[1]+dy),(c[0]+sx*(180+80*t),c[1]+dy*1.5)],np.array([8.,2.])*(1-t)+1,'#fff0c8') for sx in(-1,1) for dy in(-50,0,50)]
    im=lay(im,fx)
    if g>=GL-8: fx=Fx(); p=CQ7.pr(W9(V(q['Rh'])+V(4,22,4)))[0]; a=max(0,1-abs(g-GL-4)/12.); a>0 and glint(fx,p,110*a); im=lay(im,fx)
    c=CQ7.pr(V(-20,60,0))[0]; return gr(glow(im,c[0],c[1],560,'#ffd9a0',.12))
# ------------------------------------------------------------------ in, out, and pull
CQ8A=Cam((0,118,56),(3,4,-9),39); CQ8B=Cam((0,96,318),(0,84,0),50)
def bookstitch(m,g,n,u,cl):
    """her lap: both halves and the thread. n whole stitches, u: how far the next one is, cl 0..1 closed"""
    O=V(0,4.4,0); R=rot(0,0,0); gp=11.6+12*(1-cl); f=lambda x,y,z:O+R@V(x,y,z)
    for sd in(-1,1): halfb(m,f(sd*gp,0,0),R,sd,.94,'hb%d'%sd,g,0)
    zs=[-13+4.4*i for i in range(7)]; 
    for i in range(min(n,7)): m.chain([f(-gp*.42-2.,3.6,zs[i]-1.6),f(0,4.6+.6*(1-cl),zs[i]),f(gp*.42+2.,3.6,zs[i]+1.6)],[1.15]*3,THR,'ss',i,None,0)
    if n<7:                                                    # over and down and up again
        z=zs[n]; x=(-gp*.42-2)+(gp*.84+4)*sm(min(1,u*1.6)); y=4+20*math.sin(math.pi*min(1,u*1.6))+(u>.62)*38*sm((u-.62)/.38); hx=x+(u>.62)*20*sm((u-.62)/.38); nh=f(hx,y+4,z); d=nz(V(.55,-.75+1.3*sm((u-.4)/.3),.25)); needle(m,nh,d,1.05); a=f(-gp*.42-2.,3.8,z-1.6) if u<.62 else f(gp*.42+2.,3.8,z+1.6); b=nh-d*9; m.chain([a+(b-a)*t+V(0,3*math.sin(t*3.14)*(1-u),0) for t in np.linspace(0,1,9)],[.75]*9,THR,'st','t',None,0); return nh,d
    return f(10,30,0),V(0,1,0)
@shot('q8',262)
def q8(f):
    """and pull"""
    g=two(f); A1,B1,A2,B2=0,44,100,132; Y1,Y2=54,80; YS=[140,152,164]; BIG=192; TB=214
    a_=g<B1 or A2<=g<B2
    if a_:
        cam=CQ8A; im=bg('oq8a',lambda c:olib(c,.9,0,1.),cam).copy(); m=Mod(); 
        if g<B1: u=bl((g-6)/32.); n=0; cl=.0+.20*sm((g-34)/6.)
        else: t=(g-A2)/8.; n=1+int(t); u=t-int(t); cl=.30+.10*t
        nh,d=bookstitch(m,g,n,u,min(1.,cl)); gp=11.6+12*(1-min(1.,cl)); wl=V(-gp-7,15,-13); wr=nh-d*5+V(9,11,-9)
        for S,w9,fw,pl_,kd,sh_ in((1,wl,(.35,-.35,.9),(0,-1,-.3),'relax',V(-58,46,-74)),(-1,wr,(-.62,-.62,.5),(-.4,-.1,-.9),'pinch',V(66,54,-70))): el=w9+(sh_-w9)*.5+V(0,6,0); u9=nz(w9-el); hand(m,w9,fw,pl_,S,kd,'hd%d'%S,g_mat=SKIN,sc=1.5); m.cone(el,w9-u9*1.5,5.4,3.8,SKIN,'ar%d'%S,'f',None,0); m.cone(sh_,el+(w9-el)*.45,8.6,6.8,CDG,'ar%d'%S,'s',None,0,cap=1.2); m.cone(el+(w9-el)*.40,el+(w9-el)*.52,7.4,7.2,CDGD,'ar%d'%S,'c',None,0,cap=1.)
        im=show(im,m,cam,LK(pal=PALN,lw=5.6)); return gr(im,shake(f,34,3,4) if g<B1 else (0,0))
    cam=CQ8B; im=hallw('oq8b',cam,.86).copy(); m=Mod(); pls=[Y1,Y2]+YS+[BIG]; amt=[.17,.17,.12,.12,.10,.32]; cl=sum(a*sm((g-t)/5.) for a,t in zip(amt,pls)); jk=sum(math.exp(-(g-t)/3.5)*(g>=t) for t in pls); fl=bl((g-BIG)/8.); done=g>=BIG+8
    XT,XL=78-60*cl,-190+172*cl; res=sum(max(0,1-abs(g-t-9)/9.) for t in pls[:-1])
    plx=-176; wb=0
    if not done:
        # the legs would rather not. heels in; and there is always something to hold on to
        hk=g>=B2 and g<BIG; ly=0+60*math.sin(math.pi*fl)*(g>=BIG); xl=XL if g<BIG else lp((-190+172*.68,0,0),(0,0,0),fl)[0]
        if not hk and g<BIG: q=dict(root=(-20,84,0),pel=(0,0,16+6*jk),Ra=(8,18,14),La=(26,12,-6),Rft=(60,-30,0),Lft=(70,-34,0),Rkn=(.3,.2,1),Lkn=(.3,.2,1)); q['root']=(-22-4*jk,82,0)
        elif g<BIG: q=dict(root=(-8,86,0),pel=(0,0,20+6*jk),Ra=(plx+18-xl,66+3*math.sin(g*1.7),18),La=(20,12,4),Rft=(-60,-10,20),Lft=(60,-30,0),Rkn=(-.2,.8,1),Lkn=(.4,.2,1))
        else: q=dict(root=(0,88+ly,0),pel=(0,0,30*(1-fl)),Ra=(-40*(1-fl)-17,30+ly,10),La=(-20*(1-fl)+14,20+ly,-10),Rft=(-30,30,0),Lft=(-20,40,0))
        L=FL(m,xl,0,0,'fl',g=g,thr=0,**q); yt=3+(90)*sm((g-BIG+3)/9.); XTT=XT if g<BIG-3 else lerp1(sm((g-BIG+3)/9.),78-60*.68,0); T_=FT(m,XTT,0,0,'ft',g=g,**sitt(root=(0,yt+7*jk,0),thr=0,che=(0,2,-14*(1-fl)),hea=(-24*(1-fl),0,-6*jk),Rh=(-86,62+yt*.8+8*math.sin(g*.5),26),Lh=(30,40+yt*.9,34) if g<B2 else (64,92+yt*.8,16),Rk='open',Lk='open' if g>=B2 else 'relax',Rf=(-1,.2,.1),Rp=(0,0,1),Lf=(.3,1,.1),Lp=(0,0,1),face=dict(mouth='grins' if g<BIG else 'schrei',look=(-.9,.1),brow=(2.,1.6)) if jk<.45 else dict(mouth='o',look=(-.8,0),brow=(2.2,2.),wide=.8,pin=1)))
        n=sum(1 for t in pls if g>=t-4)
        for i in range(min(7,1+n)):                             # what she sews there is sewn here
            a=(i-3)*.34; A=T_['c'](math.sin(a)*15,-1.2,math.cos(a)*11.6); B=L['r'](math.sin(a)*15,4.8,math.cos(a)*11.4); sg=(1-min(1,jk*1.6))*16*(g<BIG); m.chain([A+(B-A)*t+V(0,-sg*4*t*(1-t)+(1.6*math.sin(g*2.4+t*9+i) if jk>.2 else 0),0) for t in np.linspace(0,1,9)],[1.15]*9,THR,'sw%d'%i,'t',None,0)
        wb=8*jk*hk
    else:
        t=g-BIG-8; sq=10*math.exp(-t/4.)*math.cos(t*.6); lk=t<16; wg=max(0,math.sin((t-26)*.8))*(26<=t<44)
        FW(m,0,0,0,'fw',g=g,root=(0,96-max(0,sq),0),che=(0,-2-1*0+22*sm((t-18)/7.)*(1-sm((t-44)/7.)),0),hea=(0,30*sm((t-18)/7.)*(1-sm((t-44)/7.)),0),Rh=(-62,90 if t>10 else 120,16),Lh=(54,86 if t>10 else 120,16),Rk='open' if lk else 'relax',Lk='open' if lk else 'relax',Rf=(-.3,-1 if t>10 else .4,.2),Lf=(.3,-1 if t>10 else .4,.2),La=(14,11,2),Lft=(16,-34*wg,0),Rft=(-12,-20*max(0,math.sin((t-34)*.8))*(34<=t<44),0),face=dict(eyes='zu',mouth='grit',mw=.8) if t<8 else dict(mouth='o',mw=.8,look=(0,0),brow=(2.1,2.),wide=.6) if t<18 else dict(mouth='flat',mw=.8,look=(0,-.9),brow=(2.,1.6)) if t<44 else dict(mouth='grins',look=(0,0),brow=(2.,1.7)))
    plinth(m,plx,-6,92,'plA'); bust(m,(plx,92,-6),rot(20,0,wb*1.4),1.12,'mbA')
    im=show(im,m,cam,LK(pal=PALD if g<BIG+8 else PALN,lw=5.)); fx=Fx()
    for t in pls[:-1]:
        if t<=g<t+9: dusty(fx,cam,(XL+6,4,20),(g-t)/9.,.7,8,t)
    if BIG+8<=g<BIG+15: c=cam.pr(V(0,98,16))[0]; star(fx,c[0],c[1],360*(1-(g-BIG-8)/8.),n=12,cols=(('#a82640',1.),('#e8404a',.8),('#fff6de',.5)),seed=4)
    im=lay(im,fx); s1=shake(f,BIG+8,16,9); jx=3*jk*math.sin(g*2.); return gr(im,(s1[0]+jx,s1[1]))
# ------------------------------------------------------------------ now don't move
CQ9=Cam((-10,106,316),(-2,98,0),50)
def press(m,g,yaw=-20,x=128,z=70,look=(-.4,.2),op=.55):
    """a book under a cat is a book in a press"""
    halfb(m,V(x-9.6,4,z),rot(8),-1,1.,'pa',g,0); halfb(m,V(x+9.6,4,z),rot(8),1,1.,'pb',g,0); [m.chain([V(x-6,8.4,z-13+5*i),V(x,9.,z-12+5*i),V(x+6,8.4,z-11+5*i)],[1.1]*3,THR,'ps',i,None,0) for i in range(6)]; cat(m,dict(o=(x,8.6,z),yaw=yaw,k=1.02,g=g,tail=.5,face=dict(open=op,look=look),hea=(-10,-6,0)))
@shot('q9',222)
def q9(f):
    """glue takes twenty minutes"""
    g=two(f); im=hallw('oq9',CQ9,.86).copy(); m=Mod(); GD=40; ST=52; WT=84; TP=104; H1=130; B2_=146; H2=164; PG=190
    dab=math.sin(g*.42)*(g<GD); stop=sm((g-ST+6)/7.)*(1-sm((g-WT-6)/8.)); al=sm((g-PG)/5.)
    # the feet have heard something
    a=(g>=TP)*max(0,math.sin((g-TP)*.60)); b=(g>=B2_)*max(0,math.sin((g-B2_)*.60+1.6)); am=1+.9*sm((g-H2-8)/20.); hw=sm((g-H2)/18.); wob=math.sin((g-TP)*.60)*hw
    h1=sm((g-H1)/7.); h2=sm((g-H2)/7.); a*=1-.35*h1*(g<H2)
    q=dict(root=(5*wob,95+2*abs(wob),0),pel=(0,0,-7*wob),Ra=(-17,17+7*b*am,2),Rft=(-12,-20*b*am,0),La=(14,11+4*a*am,2),Lft=(16,-28*a*am,0),che=(0,24*max(h1,h2)-4*(1-max(h1,h2)),4*wob),hea=(0,16*sm((g-TP-8)/7.)*(1-sm((g-PG)/6.)),-3*wob),
        Rh=lp((-60,84,6),(-21,61+4*b*am,18),h2),Lh=lp((50,80,6),(20,62+3*a*am,17),h1),Rk='relax',Lk='relax',Rf=lp((0,-1,.05),(.5,-.6,.6),h2),Lf=lp((0,-1,.05),(-.5,-.6,.6),h1),Rp=lp((1,0,.1),(.2,-.6,-.7),h2),Lp=lp((-1,0,.1),(-.2,-.6,-.7),h1))
    if g<GD: q.update(Rh=(-70,132,6),Lh=(66,130,6),Rk='open',Lk='open',Rf=(-.6,1,.1),Lf=(.6,1,.1),Rp=(0,0,1),Lp=(0,0,1),che=(0,-6,0),hea=(-14,20,0))
    fc=(dict(eyes='froh',mouth='schrei',mw=.8,brow=(2.,2.)) if dab>.2 else dict(mouth='grins',mw=.9,look=(-.4,-.8),brow=(2.1,1.8))) if g<GD else dict(mouth='flat',mw=.8,look=(-.7,-.1),brow=(1.9,1.6)) if g<ST+20 else dict(mouth='flat',mw=.7,look=(0,0),brow=(1.6,1.6),wide=.3) if g<TP+8 else dict(mouth='o',mw=.7,look=(.2,-.9),brow=(2.1,1.6)) if g<H1 else dict(mouth='grit',mw=.9,look=(.2,-.8) if g<H2 else (0,-.8),brow=(1.9,.4)) if g<PG else dict(mouth='schrei',mw=.8,look=(-.4,-.2),brow=(2.2,1.8),wide=.8,pin=1)
    n=9 if g<PG else 8; T_=FW(m,8,-4,0,'fw',0,n,g=g,face=fc,**q)
    # her
    x,z=-94,30; bp=V(-24+6*dab,108+2*dab,14)-V(x,0,z); Gq=dict(root=(0,83,0),brv=[(-3*i,-13*i,-3) for i in(1,2,3)],Lh=(20,92,26),Lk='relax',Lf=(.3,-.2,1),Rh=(-24,79,4))
    if g<GD: Gq.update(pel=(46,0,0),che=(40,6,0),hea=(10,0,0),Lh=tuple(bp*V(.72,1,1)+V(-8,-6,2)),Lk='pinch',Lf=(.9,.2,-.2),Lp=(-.2,-.4,1),Rh=(6,86,30),Rk='claw',Rf=(.6,.1,.6),face=dict(mouth='zunge',look=(.3,.2),brow=(-.4,1.)))
    else: Gq.update(pel=(30,0,0),che=(24-10*al,0,0),hea=(24,0,0),Rh=lp((-24,79,4),(-34,150,20),al),Rk='open' if al>.4 else 'relax',Rf=lp((0,-1,.2),(-.3,1,.1),al),Lh=lp(lp((20,92,20),(36,122,36),stop),(40,144,24),al),Lk='open' if al>.4 or stop>.4 else 'relax',Lf=lp(lp((0,-1,.2),(.05,1,.1),stop),(.3,1,.1),al),Lp=lp((-1,0,.1),(.6,0,.8),stop),face=dict(mouth='flat',look=(.5,.4),brow=(.3,1.4)) if g<WT+10 else dict(mouth='smirk',mw=.8,look=(.9,-.4) if g<TP+14 else (.4,-.6),brow=(.6,1.2)) if g<TP+14 else dict(mouth='flat',mw=.8,look=(.4,-.6),brow=(1.2,1.6)) if g<H2 else dict(mouth='grit',mw=1.,look=(.5,-.1),brow=(1.8,1.)) if g<PG else dict(mouth='schrei',look=(.5,.2),brow=(2.,1.8),pin=1,wide=.8))
    G(m,x,z,0,**Gq); W9=lambda v:V(x,0,z)+V(v)
    if g<GD: h9=W9(Gq['Lh'])+V(4,2,0); d=nz(V(.9,.12,-.25)); m.cone(h9-d*8,h9+d*16,1.3,1.1,BLT,'br','h',None,0); m.cone(h9+d*15,h9+d*23,2.6,3.6,CRD,'br','b',None,0); 
    gp=W9((14,84,34)) if g<GD else V(-58,8,62); m.cone(gp+V(0,-8,0),gp+V(0,5,0),7.4,7.8,GLB,'pot','p',None,0,cap=1.); m.cone(gp+V(0,4.6,0),gp+V(0,6.4,0),6.6,6.6,CRD,'pot','g',None,0,cap=.6)
    press(m,g,-26,120,66,(-.5,.2) if g<PG else (-.5,.5),.5 if g<PG else 1.)
    im=show(im,m,CQ9,LK(pal=PALN,lw=5.)); fx=Fx()
    if g>=PG:                                                   # ping
        t=(g-PG)/26.; c=CQ9.pr(V(8,102,16))[0]; P=[(c[0]-60-520*t+dx,c[1]-40-520*t+760*t*t+dy) for dx,dy in((-20,8),(-4,-10),(12,8),(26,-8))]; t<1 and (fx.ink(P,15.,'#3a1830'),fx.ink(P,8.,'#e8404a')); g<PG+8 and rays_(fx,c[0]-40,c[1],g,9,70+8*(g-PG),'#fff0c8')
    for t0,n9 in((TP,99),(B2_,99)):
        if g>=t0 and ((g-t0)*.60%6.283)<.7 and g>t0+4: c=CQ9.pr(V(22 if t0==TP else -14,4,24))[0]; [fx.ink([(c[0]+sx*40,c[1]-4),(c[0]+sx*66,c[1]-16)],np.array([6.,2.]),'#fff0c8') for sx in(-1,1)]
    im=lay(im,fx); return gr(im,shake(f,PG,5,5))
# ------------------------------------------------------------------ unless
CQ10=Cam((6,150,190),(8,138,0),46)
def sway(b,amp=1.):
    """he and his feet, for once of the same opinion. b in beats"""
    s=math.sin(math.pi*b); c=math.cos(math.pi*b); bo=abs(math.sin(math.pi*b)); return dict(root=(9*s*amp,95-4*bo*amp,0),pel=(0,0,-6*s*amp),che=(5*s*amp,-3,7*s*amp),hea=(-3*s*amp,2,-9*s*amp),Ra=(-17,17+12*max(0,s)*amp,3),La=(14,11+12*max(0,-s)*amp,3),Rft=(-12,-12*max(0,s)*amp,0),Lft=(16,-12*max(0,-s)*amp,0))
@shot('q10',176)
def q10(f):
    """unless they both"""
    g=two(f); im=hallw('oq10',CQ10,.9).copy(); m=Mod(); TH=34; ND=48; AR=92; FR=130; b=g/BT; hw=1-sm((g-ND-20)/20.); lag=.5*hw; s=math.sin(math.pi*b); am=.45+.55*(1-hw); nod=sm((g-ND)/8.)
    p=sway(b,am); p['che']=(5*math.sin(math.pi*(b-lag))*am*nod,8*hw-3,7*math.sin(math.pi*(b-lag))*am*nod); p['hea']=(-4*math.sin(math.pi*b)*nod,(18*hw if g<TH else 6*hw)+5*abs(math.sin(math.pi*b))*nod,-9*math.sin(math.pi*(b-lag))*am*nod)
    a=sm((g-AR)/10.); fr=sm((g-FR)/8.); s2=math.sin(math.pi*b); Rh=lp((-46,70,14),(-56+6*s2,124+8*s2,34),a); Lh=lp((42,70,14),(52+6*s2,124-8*s2,34),a); Rh=lp(Rh,(-84,176+12*s2,16),fr); Lh=lp(Lh,(78,176-12*s2,16),fr)
    p.update(Rh=Rh,Lh=Lh,Rk='relax' if g<AR else 'fist' if g<FR else 'open',Lk='relax' if g<AR else 'fist' if g<FR else 'open',Rf=lp((.2,-1,.2),lp((.5,.8,.2),(-.4,1,.1),fr),a),Lf=lp((-.2,-1,.2),lp((-.5,.8,.2),(.4,1,.1),fr),a),Rp=lp((1,0,.1),(0,0,1),fr),Lp=lp((-1,0,.1),(0,0,1),fr))
    fc=dict(mouth='grit',mw=.9,look=(0,-.8),brow=(2.,.6)) if g<20 else dict(mouth='flat',mw=.8,look=(0,-.9),brow=(1.8,1.2)) if g<TH else dict(mouth='flat',mw=.7,look=(.0,.6),brow=(1.8,1.8)) if g<ND else dict(mouth='flat',mw=.8,look=(0,-.6),brow=(1.6,1.6)) if g<ND+16 else dict(mouth='smirk',mw=.9,look=(.5*s2,0),brow=(1.8,1.8)) if g<AR else dict(mouth='grins',mw=1.,eyes='froh' if g<FR else None,brow=(2.,1.8),look=(0,0))
    FW(m,8,0,0,'fw',0,9,g=g,hw=.15*fr,face=fc,**p); im=show(im,m,CQ10,LK(pal=PALN,lw=5.6)); 
    c=CQ10.pr(V(8,150,0))[0]; im=glow(im,c[0],c[1],640,'#ffd9a0',.10+.22*(1-hw)); return gr(im)
# ------------------------------------------------------------------ everybody
CQ11=Cam((0,96,366),(0,104,0),52)
def flyg(m,hands,yaw,g,face,sp=0.):
    """she is held by the hands, and the rest of her is flying"""
    i0=m.snap(); w=math.sin(g*.9); girl(gplace(dict(root=(0,83,0),Rh=(-9,163,8),Lh=(9,163,8),Rk='fist',Lk='fist',Rf=(0,1,.2),Lf=(0,1,.2),Ra=(-12-4*w,17,-4),La=(12+4*w,17,2),Rft=(-20,50,0),Lft=(20,50,0),hea=(0,-46,0),face=face,brv=[(3*i,-15*i,2*i) for i in(1,2,3)],bagl=(0,0,0),sk=(0,-2,0)),0,0,0),m,'')
    R=rot(yaw)@frame(V(0,.16+.05*w,-1),V(0,-1,-.16)); rotm(m,i0,V(0,163,8),R); shiftm(m,i0,V(hands)-V(0,163,8))
@shot('q11',268)
def q11(f):
    """together"""
    g=two(f); b=g/BT; n=int(b); u=b-n; m=Mod(); lm=[.15,.45,.75,1.][min(3,n)]; im=warm(hallw('oq11',CQ11,.86),bg('oq11l',lambda c:olib(c),CQ11),lm).copy(); bop=abs(math.sin(math.pi*b)); s=math.sin(math.pi*b)
    TOP=16.; END=19.
    if b<12:                                                    # the same steps, both of them, all three
        q,X,yw=jig9(g); q2,_,_=jig9(g); X0,G0=62,-78; sd=1 if n%2==0 else -1; k=sm(min(1,u*2.2)); up=q['root'][1]
        if n<4: ar=dict(Rh=lp((-52,up+10,16),(-70,up+76,20),k if sd<0 else 1-k),Lh=lp((46,up+10,16),(66,up+76,20),k if sd>0 else 1-k),Rk='open',Lk='open',Rf=(-.4,1,.1),Lf=(.4,1,.1),Rp=(0,0,1),Lp=(0,0,1),che=(0,-3,-7*sd*k),hea=(0,2,10*sd*k))
        elif n<8: ar=dict(Rh=(-78,up+62+10*s,14),Lh=(74,up+62-10*s,14),Rk='open',Lk='open',Rf=(-1,.2,.2),Lf=(1,.2,.2),Rp=(0,0,1),Lp=(0,0,1),che=(10*sd*k,6*k,0),hea=(0,-6*k,6*sd*k))
        else: ar=dict(Rh=(24,up+50,38),Lh=(-24,up+44,40),Rk='relax',Lk='relax',Rf=(1,.1,-.3),Lf=(-1,.1,-.3),Rp=(0,0,-1),Lp=(0,0,-1),Rel=(-1,.5,.4),Lel=(1,.5,.4),che=(0,-8,3*sd),hea=(0,4,6*sd*k))
        FW(m,X0+X,-8,-6,'fw',0,9,g=g,face=dict(mouth='grins' if n%4<2 else 'schrei',eyes='froh' if n>=8 else None,mw=1.,brow=(2.,1.8),look=(-.4,0)),**{**q,**ar})
        # her: same, on wheels. mirrored, because they are looking at each other
        r0=83+(q['root'][1]-94)*.86; gq=dict(root=(0,r0,0),brv=brw(g,.7,.4,30,.57,1.2),pel=(-q['pel'][0],q['pel'][1],-q['pel'][2]),che=(0,2,-ar['che'][2]),hea=(0,0,-ar['hea'][2]),face=dict(mouth='grins' if n%4<2 else 'schrei',eyes='froh' if n>=8 else None,look=(.5,0),brow=(1.6,1.6)))
        mir=lambda v,yy=0:(-v[0]*.72,(v[1]-(11 if yy else 0))*.86+(15 if yy else 0),v[2]*.8); gq.update(Ra=mir(V(q['La'])+V(0,6,0),1),La=mir(V(q['Ra']),1),Rft=(-q['Lft'][0],q['Lft'][1],0),Lft=(-q['Rft'][0],q['Rft'][1],0),Rkn=(-q['Lkn'][0],*q['Lkn'][1:]),Lkn=(-q['Rkn'][0],*q['Rkn'][1:]))
        hh=lambda v,sx:(sx*abs(v[0])*.62,r0+(v[1]-up)*.72+ (16 if n<8 else 6),v[2]*.9+6)
        if n<8: gq.update(Rh=hh(ar['Lh'],-1),Lh=hh(ar['Rh'],1),Rk='open',Lk='open',Rf=(-.5,1,.1),Lf=(.5,1,.1),Rp=(0,0,1),Lp=(0,0,1))
        else: gq.update(Rh=(16,r0+30,20),Lh=(-15,r0+25,22),Rk='relax',Lk='relax',Rf=(1,.1,-.3),Lf=(-1,.1,-.3),Rp=(0,0,-1),Lp=(0,0,-1),Rel=(-1,.5,.4),Lel=(1,.5,.4))
        G(m,G0-X*.8,4,10,**gq)
    elif b<TOP:                                                 # round
        v=(b-12)/4.; yw=150+1260*(v+.06*math.sin(v*math.pi)); st9=math.sin(g*1.); hz=54+0*v; hy=122+14*math.sin(v*3.14); R=rot(yw); FW(m,0,-20,yw,'fw',0,9,g=g,hw=.8,root=(0,95+2*abs(st9),0),pel=(0,-6,0),che=(0,-14,0),hea=(0,-2,0),Ra=(-20,17+7*max(0,st9),6),La=(17,11+7*max(0,-st9),8),Rh=(-10,hy,hz),Lh=(11,hy,hz),Rk='fist',Lk='fist',Rf=(0,.2,1),Lf=(0,.2,1),Rp=(1,0,0),Lp=(-1,0,0),face=dict(mouth='schrei',eyes='froh',brow=(2.,1.8)))
        flyg(m,V(0,0,-20)+R@V(0,hy+4,hz+12),yw,g,dict(mouth='schrei',brow=(1.8,1.6),look=(0,.3)))
    else:                                                       # up. and there
        t=(b-TOP)/2.; ct=sm((b-END+1)/.6); lk=t<1; q=dict(root=(0,95-10*math.sin(math.pi*bl((b-18)/.8))*(b>=18),0),Ra=(-22,17,4),La=(19,11,6),che=(0,-10*(1-ct),-3*ct),hea=(0,-26*(1-ct),-8*ct))
        q.update(Rh=lp((-24,196,30),(-92,150+4*math.sin(g*.5)*(b<21),20),ct),Lh=lp((26,196,30),(46,166,12),ct),Rk='open',Lk='open' if ct<.5 else 'relax',Rf=lp((-.1,1,.1),(-1,.5,.2),ct),Lf=lp((.1,1,.1),(.2,-.6,.6),ct),Rp=(0,0,1),Lp=(0,.3,1) if ct<.5 else (0,-.6,-.6)); T_=FW(m,-8,-10,0,'fw',0,9,g=g,hw=.4*(1-ct),face=dict(mouth='o',look=(0,.8),brow=(2.2,2.)) if lk else dict(mouth='grins',brow=(2.,1.8),eyes='froh' if g>236 else None,look=(0,0)),**q)
        sh=T_['c'](30,66,-2)
        if lk: y=lerp1(math.sin(min(1.,t*1.0)*math.pi),200,470); i0=m.snap(); girl(gplace(dict(root=(0,83,0),Rh=(-12,72,24),Lh=(12,72,24),Rk='fist',Lk='fist',Ra=(-8,52,20),La=(8,52,20),Rkn=(-.2,.3,1),Lkn=(.2,.3,1),Rft=(0,30,0),Lft=(0,30,0),face=dict(mouth='schrei',brow=(1.8,1.6))),0,0,0),m,''); rotm(m,i0,V(0,84,0),frame(V(0,math.cos(t*12.57),math.sin(t*12.57)),V(0,-math.sin(t*12.57),math.cos(t*12.57)))); shiftm(m,i0,V(sh[0]*t,y-84,-6))
        else: i0=m.snap(); kk=.5+.5*math.sin(g*.36); girl(gplace(dict(root=(0,83,0),che=(0,-6,5),hea=(0,0,6),Ra=(-9,47+3*kk,24),La=(9,47-3*kk,26),Rkn=(-.2,.6,1),Lkn=(.2,.6,1),Rft=(-6,20,0),Lft=(6,20,0),Rh=(-30,120,4),Rk='fist',Rf=(0,1,.1),Lh=(48,146,16),Lk='open',Lf=(.5,1,.1),Lp=(0,0,1),face=dict(mouth='grins',look=(0,0),brow=(1.4,1.6),eyes='froh' if g>236 else None),brv=[(3*i,-13*i,-3) for i in(1,2,3)]),0,0,-8),m,''); shiftm(m,i0,V(sh)+V(8,-76,4))
        if b>=18.4: cx=lerp1(sm((b-18.4)/1.4),210,96); cat(m,dict(o=(cx,0+10*abs(math.sin(g*.5))*(b<19.8),70),yaw=-60 if b<19.8 else -14,k=1.05,g=g,tail=.7,face=dict(open=.6 if g<244 else .1,look=(0,0)),hea=(0,-6,0)))
    if b<18.4: cat(m,dict(o=(-196 if b<12 else 206,0,20),yaw=30 if b<12 else -34,k=1.05,g=g,tail=.6,hea=(0,-3*bop,8*s),face=dict(open=.5)))
    for i,(x,z) in enumerate(((-172,-150),(172,-150))): plinth(m,x,z,92,'pl%d'%i); (bust if i==0 else bust)(m,(x,92+4*bop*(b<TOP+3),z),rot((20 if x<0 else -20),5*bop,8*s*(1 if i else -1)*(b<TOP+3)),1.14,'mb%d'%i)
    im=show(im,m,CQ11,LK(pal=PALN,lw=5.)); fx=Fx()
    if b<12 and u<.7 and n<12: [dusty(fx,CQ11,(x,3,20),u/.7,.36,6,n+int(x)) for x in(62,-78)]
    if 12<=b<TOP: c=CQ11.pr(V(0,120,-20))[0]; [fx.ink([(c[0]+math.cos(a-g*.5)*r,c[1]+dy+math.sin(a-g*.5)*r*.24) for a in np.linspace(0,1.5,12)],np.sin(np.linspace(0,3.14,12))*8+.4,'#fff0c8',190) for r,dy in((520,30),(450,-60),(560,110))]
    if 18<=b<18.8: c=CQ11.pr(V(sh)+V(0,20,0))[0]; rays_(fx,c[0],c[1],g,13,190,'#fff0c8')
    im=lay(im,fx); c=CQ11.pr(V(0,120,0))[0]; im=glow(im,c[0],c[1],760,'#ffd48c',.10+.10*lm); return gr(im,shake(f,int(18*BT),7,6))
# ------------------------------------------------------------------ and home
CQ12=Cam((-6,108,330),(10,84,0),47)
@shot('q12',204)
def q12(f):
    """in one piece"""
    g=two(f); im=bg('oq12',lambda c:olib(c),CQ12).copy(); m=Mod(); HI_=46; FO=92; T=[bl((g-FO-6)/8.),bl((g-FO-15)/8.),bl((g-FO-24)/7.)]; DG=FO+32; CL=DG+42; kn=sm((g-4)/12.); up=sm((g-HI_-14)/9.); pt=max(0,math.sin((g-66)*.7))*(66<=g<88); X,Z=-112,36
    m0=Mod(); kk=6*math.exp(-(g-HI_)/3.) if g>=HI_ else 0; e=kn; T_=FW(m0,46,0,-24,'fw',0,9,g=min(g,FO),root=(0,95-37*e,-4*e),che=(0,-3+26*e*(1-.6*up)+kk,0),hea=(0,14*e*(1-up)+kk,0),Ra=lp((-17,17,2),(-22,17,30),e),La=lp((14,11,2),(15,13,-34),e),Lft=(16,46*e,0),Rkn=lp((-.25,0,1),(-.3,.4,1),e),Lkn=lp((.25,0,1),(.2,-.7,.8),e),Rh=lp((-58,82,14),(-34,62,38),e) if not 62<=g else lp((-34,62,38),(-6,72+4*pt,34),sm((g-62)/6.)),Lh=lp((52,72,14),(40,40,30),e),Rk='relax',Lk='relax',Rf=(.3,-.8,.5) if g<62 else (1,-.2,.1),Rp=(0,-.4,-.9) if g>=62 else (1,0,.1),face=dict(mouth='smirk',mw=1.,look=(-.5,-.2) if g<HI_ else (-.4,1.2),brow=(1.9,1.7)) if g<HI_-3 or HI_+7<g<70 else dict(eyes='zu',mouth='flat') if g<HI_+8 else dict(mouth='grins',look=(-.5,-.2),brow=(2.,1.8)))
    b=V(T_['h'](.6,5.4,13.4)); Q=T_['Rh']@rot(0,-12,0)
    if g>=HI_: m0.box(b,Q,(10.4,5.,1.3),.6,INKR,'mk','m',None,0); m0.box(b+Q@V(0,0,.5),Q,(8.6,3.4,1.2),.5,FSK,'mk','n',None,0); [m0.box(b+Q@V(x9,0,1.),Q,(1.0,1.9,1.),.3,INKR,'mk',('d',x9),None,0) for x9 in(-5.4,-1.8,1.8,5.4)]
    if g<FO: im=show(im,m0,CQ12,LK(pal=PALN,lw=5.))
    else:
        if 'st6' not in _bg: st=sticker(m0,CQ12,LK(pal=PALN,lw=5.)); a8=st[...,3].astype(np.uint8); cs_,_h=cv2.findContours((a8>60).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); fl_=np.zeros((H,W),np.uint8); cv2.drawContours(fl_,cs_,-1,255,-1); ho=(fl_>0)&(a8<200); st[ho]=(250,242,224,255); ys,xs=np.where(st[...,3]>40); _bg['st6']=st; _bg['bx6']=(max(0,xs.min()-4),max(0,ys.min()-4),min(W,xs.max()+4),min(H,ys.max()+4))
        q_,cx,cy=foldpaint(_bg['st6'],_bg['bx6'],T)
    gx=X+46*(sm((g-HI_+16)/10.)-sm((g-HI_-12)/12.)); X0_=X; X=gx; r1=b-V(X,0,Z)+V(-9,9,12); rs=V(-26,96,16); up_=V(-26,142,8)
    hb=lp(tuple(rs),tuple(up_),sm((g-HI_+18)/9.)) if g<HI_-4 else lp(tuple(up_),tuple(r1),bl((g-HI_+4)/4.)) if g<HI_+8 else lp(tuple(r1),tuple(rs),sm((g-HI_-8)/9.)); hit=HI_-4<=g<HI_+8
    G(m,X,Z,0,pel=(48,0,0),che=(48,4*hit,0),hea=(40,-6 if g<FO+30 else 14,0),Rh=hb,Rk='fist',Rf=(.8,0,.1) if hit else (0,.6,.6),Lh=(20,86,16),Lk='relax',face=dict(mouth='zunge' if g<HI_ else 'smirk' if g<FO+30 else 'grins',look=(.4,.2) if g<FO+34 else (.4,-.7),brow=(.2,1.) if g<HI_ else (.6,1.3)),brv=[(-3*i,-13*i,-3) for i in(1,2,3)]); fd=nz(V(.72,-.35,-.1)); stampv(m,V(X,0,Z)+V(hb)+fd*(8 if hit else 3),frame(-fd,(0,0,1)) if HI_-12<=g<HI_+14 else rot(0),1.05)
    o9=1-bl((g-CL)/4.); bo=V(-34,0,84); tome(m,tuple(bo),rot(4),o9,1.3,c=SKT); 
    if o9<.5: [m.chain([bo+rot(4)@V(-2.4,3+3.4*j,z_-1.6),bo+rot(4)@V(-3.6,4.8+3.4*j,z_),bo+rot(4)@V(-2.4,6.4+3.4*j,z_+1.6)],[1.]*3,THR,'xs',(j,z_),None,0) for z_ in(-14,-5,5,14) for j in(0,1)]
    cat(m,dict(o=(152,0,96),yaw=-40,k=1.02,g=g,tail=.5,face=dict(open=.55,look=(-.6,.3) if g<DG else (-.7,-.4),pup=.5),hea=(-14,-6 if g<DG else 10,0)))
    im=show(im,m,CQ12,LK(pal=PALN,lw=5.)); fx=Fx()
    if g>=FO:
        if g<DG: im=paste(im,q_,cx,cy,0,1.)
        elif g<CL-2: u=(g-DG)/float(CL-2-DG); e=sm(u); tb=CQ12.pr(V(-4,22,84))[0]; 
        if DG<=g<CL-2:                                         # it dances the last bit as well
            hp=abs(math.sin(u*3*math.pi))*(1-u*.5); im=paste(im,q_,cx+(tb[0]-cx)*e,cy+(tb[1]-cy)*e**1.4-170*hp,14*math.sin(u*3*math.pi*1.)*(1-u),1-.62*e)
    if HI_<=g<HI_+9: t=(g-HI_)/9.; s=CQ12.pr(b)[0]; [fx.ink([(s[0]+math.cos(a)*(80+90*t),s[1]+math.sin(a)*(80+90*t)),(s[0]+math.cos(a)*(130+150*t),s[1]+math.sin(a)*(130+150*t))],np.array([9.,2.])*(1-t)+1,'#ff8a80') for a in np.linspace(.2,6.4,11)]
    g>=CL+3 and g<CL+14 and dusty(fx,CQ12,(-10,6,104),(g-CL-3)/11.,.6,8,3)
    im=lay(im,fx); s1,s3=shake(f,HI_,9,7),shake(f,CL+3,7,6); return gr(im,(s1[0]+s3[0],s1[1]+s3[1]))
# ------------------------------------------------------------------ page forty
IK6={FSK:('#f6ecd2','#c9b793',None),FSP:('#dcc9a0','#b09a74',None),FSL:('#b8a27c','#8f7a62',None),FSG:('#cbb793','#9d8868',None),FCT:('#75624f','#4a3c3c',None),FCTD:('#554440','#382c30',None),FTR:('#a89470','#75624f',None),FTRD:('#8a745c','#5a4840',None),FHR:('#3e3230','#261d1f',None),FST1:('#f6ecd2','#c9b793',None),FST2:('#a08a68','#75624f',None),THR:('#c8343c','#8a2434',None),SHF:('#f8f0d8','#cbb793',None),FBT:('#75624f','#4a3c3c',None),FBTD:('#4a3c3c','#2e2426',None),TOP:('#3e3230','#261d1f',None),BRSS:('#efe0c0','#b8a27c',None),CRD:('#fbf6ea','#d8c8b8',None),BLT:('#efe0c0','#b8a27c',None)}
def page6():
    if 'pg6' in _bg: return _bg['pg6'].copy()
    im,_=plate(0,0.,0); im=im.copy(); P=Pt(W,H,731)
    for s in(-1,1): P.fill(R(960 if s>0 else 176,88,784,916),'#efe2c4','#d8c4a0',tex=.09,line=4); P.air(960+s*30,540,120,520,'#7a5a44',.42)
    a=P.out()[...,:3]; im[90:1002,178:1742]=a[90:1002,178:1742]; x0,x1,y0,y1=250,1670,150,930; w,h=x1-x0,y1-y0; Q=Pt(w,h,746); rng=np.random.default_rng(8)
    Q.fill(R(0,0,w,h),'#e0d0aa','#c8b48c',tex=.07); [Q.line([(0,y),(w,y+3*math.sin(y))],1.8,'#b8a27c') for y in range(16,int(h*.52),13)]
    Q.fill(ring_(w*.82,h*.20,58,58),'#f8f0d8',line=3.2); Q.fill([(0,h*.60,1),(0,h*.44),(w*.16,h*.36),(w*.34,h*.46),(w*.56,h*.38),(w*.78,h*.47),(w,h*.40),(w,h*.60,1)],'#b8a27c','#a08a68',tex=.06,line=3.4)
    for hx,k in((w*.10,1.),(w*.70,.9),(w*.90,1.1)):             # a village that is still awake
        b=h*.60; Q.fill(R(hx-62*k,b-86*k,124*k,92*k),'#cdb98f','#a8946c',line=3.6); Q.fill([(hx-80*k,b-82*k,1),(hx,b-158*k,1),(hx+80*k,b-82*k,1)],'#75624f','#554440',tex=.06,line=3.8); [Q.fill(R(hx+q*k-13*k,b-60*k,26*k,30*k),'#fbf6ea',line=3.) for q in(-32,32)]; Q.fill(R(hx-11*k,b-40*k,22*k,44*k),'#554440',line=3.)
    Q.fill([(0,h*.585,1),(w*.5,h*.57),(w,h*.59,1),(w,h,1),(0,h,1)],'#d8c6a0','#b09a74',tex=.08,line=3.6); [Q.line([(x,y),(x+rng.uniform(16,44),y+1)],2.,'#a08a68') for x,y in((rng.uniform(0,w),rng.uniform(h*.64,h*.97)) for _ in range(120))]
    P_=[(x,h*.14+70*math.sin(math.pi*((x/w*3)%1.))) for x in np.linspace(0,w,61)]; Q.line(P_,3.4,'#4a3c3c')
    for i,(x,y) in enumerate(P_[2:-1:4]): Q.fill(ring_(x,y+20,13,17),'#fbf6ea' if i%2 else '#c8a878',line=3.)
    im[y0:y1,x0:x1]=Q.out()[:,:,:3]; fx=Fx(); [fx.ink([(a_,b_),((a_+c)/2,(b_+d)/2),(c,d)],np.array([5.,5.,5.]),'#4a3a3c') for a_,b_,c,d in((x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0))]
    # the seam down the middle: sewn
    [fx.ink([(950+sx*8,y-13),(970-sx*8+0,y+13)],np.array([6.,6.]),'#c8343c') for y in range(130,980,62) for sx in(-1,)]; im=lay(im,fx); _bg['pg6']=im; return im.copy()
@shot('q13',216)
def q13(f):
    """there are lanterns, and nobody goes home"""
    g=two(f); im=page6(); IK=dict(inkpal()); IK.update(IK6); m=Mod(); b=g/BT; n=int(b); u=b-n; cam=Cam((0,120,640),(0,112,0),44,shift=(-190,44)); c=bl((g-190)/8.)
    q,X,yw=jig9((b%8.)*BT)
    sd=1 if n%2==0 else -1; k=sm(min(1,u*2.2)); up=q['root'][1]; hp=q
    ar=dict(Rh=lp((-52,up+10,16),(-72,up+78,20),k if sd<0 else 1-k),Lh=lp((46,up+10,16),(68,up+78,20),k if sd>0 else 1-k),che=(0,-3,-7*sd*k),hea=(0,2,10*sd*k)) if n%8<4 else dict(Rh=(-80,up+64,14),Lh=(76,up+64,14),che=(10*sd*k,6*k,0),hea=(0,-6*k,6*sd*k))
    INKF[0]=1; i0=m.snap(); FW(m,X*.8,0,0,'fw',0,9,g=g,Rk='open',Lk='open',Rf=(-.5,1,.1),Lf=(.5,1,.1),Rp=(0,0,1),Lp=(0,0,1),face=dict(mouth='grins',eyes='froh' if (n//4)%2 else None,brow=(2.,1.8),look=(0,0)),**{**q,**ar}); rescale(m,i0,1.16,V(0,0,0)); im=show(im,m,cam,LL(pal=IK,lw=4.4,ground=0.,light=(-.3,.8,.6))); INKF[0]=0; fx=Fx()
    # the neighbours. drawn with the same pen, only a good deal quicker
    for i,(x,y,k9) in enumerate(((430,770,1.15),(1010,800,1.35),(1180,770,1.2),(1360,800,1.4),(1530,775,1.15),(560,700,.8),(1260,700,.8))): hh=14*abs(math.sin(math.pi*b+i*.4))*k9; mm(fx,x,y-hh,g+i*3,k9,('jubel' if 0 else 'run') if i%2 else 'walk',1 if i%2 else -1,'#4a3a3c')
    if g>=20: x=600+3.4*(g-20); mm(fx,x,986,g,.56,'run' if (g//44)%2 else 'walk',1,INKB); sdog(fx,x-62,986-8*abs(math.sin(g*.5)),g,.66,1,INKB,1)
    im=lay(im,fx)
    if c>0:
        if 'grn' not in _bg: P_=Pt(W,H,470); P_.fill(R(0,0,W,H),'#3f8a6a','#2a5e54',tex=.08); _bg['grn']=P_.out()[:,:,:3].copy()
        im[:,:948]=_bg['grn'][:,:948]; fx=Fx(); a=math.cos(c*3.14159); kk=1+.25*math.sin(c*3.14159); X=960-880*a; fx.poly([(960,-30),(X,540-600*kk),(X,540+600*kk),(960,1110)],'#d8c8ac' if a>0 else '#3c5488'); fx.ink([(960,-30),(X,540-600*kk),(X,540+600*kk),(960,1110)],8.); im=lay(im,fx)
        if c>=1:
            fx=Fx(); E=[(1400+math.cos(a)*170,540+math.sin(a)*210) for a in np.linspace(0,6.4,33)]; fx.blob(E[:-1],'#e8b84a'); fx.ink(E,7.); 
            for y in range(70,1040,118): [(fx.ink([(970-0*sx,y-26*sx),(1036,y+26*sx)],np.array([17.,17.]),'#4a1428'),fx.ink([(970,y-26*sx),(1036,y+26*sx)],np.array([10.,10.]),'#e8404a')) for sx in(-1,1)]
            im=lay(im,fx)
    return gr(im,shake(f,198,16,8))
# ------------------------------------------------------------------ and one with a ribbon in it
CQ14=Cam((-66,170,66),(-60,156,-200),50)
@shot('q14',304)
def q14(f):
    """it is always page forty"""
    g=two(f); LP=60; S0=44; NL=3; E0=S0+LP*NL; im=None; t=g-S0; r=t//LP if 0<=t<LP*NL else (-1 if t<0 else NL); u=(t%LP) if 0<=t<LP*NL else 0; last=r>=NL-1 and g>=S0+LP*(NL-1); JU,LD=14,30; CT=S0+LP*(NL-1)+19
    mins=-256.+ (0 if g<S0 else (u/float(LP))*5. if not(last and g>=CT) else 5.*20/LP); im=bg('oq14_%d'%int(mins*2),lambda c:odesk(c,mins,1.,top=0),CQ14).copy() if 0 else odesk(CQ14,mins*1.,1.,top=0); m=Mod(); X=-116; bx=V(-24 if 0 else 6,97,-150)
    back=max(0,1-u/7.) if r>=1 and u<7 and not(last and g>=CT) else 0
    # her: writing. looks. writes. looks. looks
    sc_=math.sin(g*1.1); see=(r==0 and u>=LD) or (r>=1 and u>=2) ; ct=last and g>=CT-8; reach=sm((g-CT+8)/7.) if last else 0; dn=sm((g-CT-24)/12.) if last else 0
    h_=dict(Rh=(-14+(5*sc_ if g<S0+LD else 0),103,34),Rk='pinch',Rf=(.2,-.5,.8),Rp=(0,-1,-.3),Lh=(30,99,30),Lk='relax',Lf=(-.4,-.2,1),Lp=(0,-1,0))
    cu=bl((u-JU)/float(LD-JU)); jump=u>=JU and r>=0; cp=V(-14,97,-146); gp=V(-14,0,-60)
    if last and g>=CT: cu=(19-JU)/float(LD-JU)
    p=lp(tuple(cp),(44,14,6),cu) if jump else tuple(cp); p=V(p)+V(0,20*4*cu*(1-cu),0)*jump
    if last and reach>0: h_.update(Lh=tuple(lp((30,99,30),tuple(V(p)-V(X,0,-224)+V(-9,12,-2)),reach)),Rh=tuple(lp((-14,103,34),tuple(V(p)-V(X,0,-224)+V(-17,20,6)),reach)),Rk='claw',Lk='claw',Rf=(.8,-.2,.4),Lf=(.8,.1,.5),Rp=(0,-.3,-1),Lp=(0,-.3,-1))
    if last and dn>0: p=lp(tuple(p),(-62,97,-168),dn); h_.update(Lh=tuple(V(p)-V(X,0,-224)+V(-4,16,-8)),Rh=tuple(V(p)-V(X,0,-224)+V(-15,22,0)))
    lk=(0,-1.) if g<S0+JU+2 else (.8,-.1-.7*cu) if r==0 and u<LD+16 else (0,-.9) if r==0 else (.9,-.1-.7*cu*(not last)) if g<CT+26 else (-.7,-.5) if g<CT+58 else (0,0)
    G(m,X,-224,0,root=(44*reach*(1-dn)+8*dn,83+5*reach*(1-dn),12*reach*(1-dn)),che=(24*reach*(1-dn),12-6*(see or last)+14*reach*(1-dn),-14*reach*(1-dn)),hea=(0 if lk[0]<.2 else 30,14 if lk[1]<-.8 and lk[0]<.2 else 2,0) if g<CT+26 else ((-34 if g<CT+58 else 0),2,0),face=dict(mouth='smirk' if g<S0+16 else 'flat' if r<=0 else 'o' if r==1 else 'zunge' if last and g<CT+4 else 'smirk' if last and g<CT+26 else 'flat',mw=.8,look=lk,brow=(.4,1.) if g<S0+16 else (1.6,1.6) if r>=1 and not last else (.2,1.4) if not last or g<CT+26 else (1.4,.2),wide=.6*(r==1)),brv=[(3*i,-13*i,-3) for i in(1,2,3)],**h_)
    im=show(im,m,CQ14,LK(pal=PALN,lw=5.2)); im=odtop(im,CQ14); m=Mod(); lampdesk(m); m.box((X-6,97.6,-176),rot(4),(14,.6,10),.3,CRD,'cd','c',None,0); g<S0+LD and pencil9(m,V(X,0,-224)+V(h_['Rh'])+V(2,-6,8),V(-.25,.8,-.3),.7)
    # the book. a ribbon in it, and dust on that
    tb=V(-204,97,-158); tome(m,tuple(tb),rot(16),0,1.2,c=GLB,t=1.5); R9=rot(16); k0=tb+R9@V(18,9.5,17)*1.2; w=math.sin(g*.2); m.chain([k0+R9@V(-4,0,-6),k0+R9@V(0,.4,3),k0+R9@V(3+w,-6,8),k0+R9@V(7+w,-12,12+w)],[1.7]*4,INKR,'rib','r',None,0,1,.35,(0,0,1)); [m.ell(k0+R9@V(-1+sx*6,1.6,4),R9@rot(0,0,sx*24),(5.4,2.8,2.2),INKR,'rib',('b',sx),None,0) for sx in(-1,1)]; m.ell(k0+R9@V(-1,1.8,5),R9,(2.2,2.2,2.2),INKR,'rib','k',None,0)
    # the cat gets down from the desk. the cat gets down from the desk. the cat gets down from the desk
    if u<LD+6 or r<0 or last or r>=NL:
        air=0<cu<1 and jump; cq=dict(o=tuple(p),yaw=-16+34*cu*(not last or g<CT),k=1.,g=g if not(last and g>=CT) else CT,tail=.5,face=dict(open=.5 if r<1 else .55,look=(.3,-.3) if jump else (0,0),pup=.5) if not last or g<CT else dict(open=.4,look=(0,0),pup=.5),hea=(0,10*(JU-6<=u<JU)+0,0),sq=1.-.16*(JU-5<=u<JU)*(r>=0)+.10*air)
        if last and g>=CT: cq.update(sq=1.16-.12*dn)
        cat(m,cq)
    im=show(im,m,CQ14,LK(pal=PALN,ground=97.3,lw=5.2)); fx=Fx()
    for i in range(NL):
        t0=S0+LP*i+LD
        if t0<=g<t0+4 and not(i==NL-1): pass
    im=lay(im,fx); p9=CQ14.pr(V(50,132,-158))[0]; im=glow(im,p9[0],p9[1],420,'#ffd084',.24)
    if back>0:                                                  # and again
        a=back; c=(int(CQ14.pr(k0)[0][0]),int(CQ14.pr(k0)[0][1])); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot(xx-c[0],yy-c[1]); ring=np.exp(-((d-(1-a)*2300)/130.)**2); off=ring*46*a**.3; ux=(xx-c[0])/(d+1); uy=(yy-c[1])/(d+1); im=cv2.remap(im,(xx+ux*off).astype(np.float32),(yy+uy*off).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); im=np.clip(im.astype(np.float32)+ring[...,None]*np.array((60,54,30),np.float32),0,255).astype(np.uint8)
    if g>=262: r_=keys(g,[(262,1700.),(280,170.,'out'),(290,170.),(297,0.,'in')]); c=CQ14.pr(k0)[0]; M=np.zeros((H,W),np.uint8); r_>1 and cv2.circle(M,(int(c[0]*16),int(c[1]*16)),int(r_*16),255,-1,cv2.LINE_AA,4); im=(im*(M[...,None]/255.)).astype(np.uint8)
    return gr(im)
ORDO6='q1 q2 q3 q4 q5 q6 q7 q8 q9 q10 q11 q12 q13 q14'
if __name__=='__main__':
    t=0
    for n in ORDO6.split(): print(n,t,SH6[n][0],end=' | '); t+=SH6[n][0]
    print(t,t/24)
