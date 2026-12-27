# ------------------------------------------------------------------ the end of the hall
ZE=LZ1
def heap9(im,key,P_,sd=3):
    """a drift, near the camera"""
    if 'hp9'+key not in _bg:
        P=Pt(W,H,900+sd); rng=np.random.default_rng(sd); P.fill(P_,SNW,'#b4c6f0',tex=.05,line=7); xs=[p[0] for p in P_ if p[1]<H]; 
        for _ in range(9): x=rng.uniform(min(xs),max(xs)); y=rng.uniform(780,1060); r=rng.uniform(60,160); P.fill([(x-r,y),(x-r*.4,y-r*.2),(x+r*.5,y-r*.16),(x+r,y+5),(x+r*.3,y+r*.12),(x-r*.4,y+r*.12)],'#d8e4fc',None,tex=.03)
        for j in range(5): scrib(P,rng.uniform(min(xs)+60,max(xs)-120),rng.uniform(860,1030),rng.uniform(170,300),70,CFL[int(rng.integers(0,6))],rng,15.)
        a=P.out(); m_=np.zeros((H,W),np.uint8); c=curve([p[:2] for p in P_],True,9.)[0] if 0 else None; _bg['hp9'+key]=a
    a=_bg['hp9'+key]; al=a[...,3:4]/255.; return np.clip(im*(1-al)+a[...,:3],0,255).astype(np.uint8)
def nightc(im,k=1.): return np.clip(im.astype(np.float32)*np.array((1-.12*k,1-.06*k,1+.04*k),np.float32),0,255).astype(np.uint8)
CS9=Cam((-16,122,ZE+470),(-10,104,ZE),46)
def capsnow(m,c,k=1.,tag='cs'): c=V(c); g=m.grp(); m.ell(c,rot(8,0,6),(10*k,4.6*k,9*k),FRL,tag,'a',g,0); m.ell(c+V(3,3.4,0)*k,rot(0),(6*k,4*k,6*k),FRL,tag,'a',g,2*k)
@shot('s9',236)
def s9(f):
    """there she is"""
    g=two(f); CAT,GRL,SEE,SOF,BAG,ERA=22,46,82,118,156,192; im=wbg('s9',CS9,.9); sb=math.sin(g*.55); sun=V(-46+22*sm((g-90)/50.)-14*sm((g-150)/20.),176+5*math.sin(g*.1),ZE+70); im,s,r=sun9(im,CS9,sun,30,g,look=(.8,.35),mood='o' if g<84 else 'traurig',lit=.35); im=warmer(im,s,.13,620)
    im=pud9(im,CS9,(72,0,ZE+150),84,g,4,14); fl=sm((g-150)/8.)*(1-sm((g-170)/10.))
    im,T_=qn(im,CS9,72,ZE+110,-14,g,melt=.94,che=(0,20+3*sb,0),hea=(0,16+3*sb,2*sb),Rh=(-11,112+2*sb,33),Lh=(11,112+2*sb,33),Rk='open',Lk='open',Rf=(.35,.9,.1),Lf=(-.35,.9,.1),Rp=(0,.1,-1),Lp=(0,.1,-1),eyes='zu',mouth='sad',brow=(2.,.4)); im=runs9(im,CS9,T_,g,.8,8)
    fx=Fx()
    for j in range(7): # in every colour she has
        per=22; q=(g+j*9)%per; sd=(-1 if j%2 else 1); p=V(T_['h'](sd*(9+q*.9),-8,12))+V(0,10+.9*q-.16*q*q,0); s2=CS9.pr(p)[0]; w=2.*CS9.F/((p-CS9.p)@CS9.f); p[1]>2 and fx.blob([(s2[0],s2[1]-w*2),(s2[0]+w,s2[1]),(s2[0],s2[1]+w*1.2),(s2[0]-w,s2[1])],DRC[j%8])
    im=lay(im,fx)
    # the others come up for air
    m=Mod(); cu=bl((g-CAT)/5.)+.14*math.exp(-max(0,g-CAT-5)/4.)*(g>=CAT+5); gu=bl((g-GRL)/6.)+.10*math.exp(-max(0,g-GRL-6)/5.)*(g>=GRL+6); zf=ZE+236
    lkq=(.8,.1); shk=math.sin(g*2.2)*(CAT+16<=g<CAT+30)
    if g>=CAT: h=cat(m,dict(o=(-140,0+58*cu,zf-6),yaw=20 if g<SEE else 62,k=1.05,g=g,tail=.3,ear=.3 if g<CAT+30 else 0,face=dict(open=.0 if g<CAT+6 else 1. if g<CAT+16 else .1 if g<CAT+30 else .6,look=(0,0) if g<SEE else (.4,.1),pup=.4 if g<CAT+30 else .7),hea=(12*shk,0,10*shk))); scarfc(m,CS9,h(0,-16,-1),0,.98,0.); g<CAT+22 and capsnow(m,h(0,17,1),1.)
    if g>=GRL:
        X=-88; pf=GRL+12<=g<GRL+20; so=sm((g-SOF)/12.); bk=sm((g-BAG)/10.); er=sm((g-ERA)/7.)
        fc=dict(eyes='zu',mouth='flat',mw=1.2,brow=(.6,.6)) if g<GRL+12 else dict(eyes='zu',mouth='o',mw=1.1,brow=(1.6,1.6)) if pf else dict(mouth='flat',mw=.9,look=(0,0),brow=(-.6,.2),open=.6) if g<SEE else dict(mouth='flat',mw=.9,look=lkq,brow=(-1.2,1.)) if g<SOF else dict(mouth='flat',mw=.7,look=lkq,brow=(2.2,.6)) if g<BAG else dict(mouth='flat',mw=.7,look=(.2,-.8),brow=(1.2,1.)) if g<ERA-4 else dict(mouth='smirk',look=(.7,.1),brow=(.8,1.4))
        G(m,X,zf-18,0,root=(0,-6+62*gu,0),che=(14*sm((g-SEE)/8.),4,0),hea=(4+30*sm((g-SEE)/8.)-20*bk*(1-er),-4+4*so+10*bk*(1-er),3*so),Rh=lp((-30,40,22),(-18,92,30),bk) if er<.1 else lp((-18,92,30),(-18,92,30),1),Lh=lp(lp((30,40,22),(16,90,32),bk),(32,132,22),er),Rk='relax',Lk='relax' if er<.3 else 'pinch',Rf=(.5,0,.9) if bk>.2 else (0,-1,.2),Lf=(-.4,0,.9) if er<.4 else (.1,1,.1),Rp=(0,.8,.4),Lp=(0,.8,.4) if er<.4 else (0,0,1),face=fc,brv=[(2*i,-13*i,-4) for i in(1,2,3)]); R0=V(X,0,zf-18)
        if bk>.05: crbook(m,R0+V(lp((-14,44,24),(-14,90,40),bk)),rot(6,-28,0),.9)
        if er>.1: eraser(m,R0+V(lp((16,90,32),(33,143,24),er)),rot(-8,0,8),.9)
    im=show(im,m,CS9,LK(pal=PALD,lw=5.)); tg=getattr(CS9,'tag',''); im=heap9(im,'s9',[(-60,1140,1),(-60,640),(90,690),(240,650),(420,700),(560,680),(720,760),(860,850),(1010,960),(1120,1140,1)]) if tg=='' else heap9(im,'s9g',[(-60,1140,1),(-60,850),(160,820),(420,870),(700,820),(1000,850),(1300,800),(1600,880),(1980,900),(1980,1140,1)],5) if tg=='c1' else im
    fx=Fx()
    # a broom has survived
    p0=(600,760); a=-1.25+.06*math.sin(g*.5)*math.exp(-g/14.); 
    for t0,(x,y),n in((CAT,(300,700),9),(GRL,(620,720),12)):
        t=g-t0
        if 0<=t<26:
            rg=random.Random(t0)
            for j in range(n): vx=rg.uniform(-9,9); vy=rg.uniform(-20,-8); r_=rg.uniform(8,24)*(1-t/34.); xx=x+vx*t+rg.uniform(-60,60); yy=y-30+vy*t+1.5*t*t; fx.blob([(xx+math.cos(b)*(r_+4),yy+math.sin(b)*(r_+4)) for b in np.linspace(0,6.283,11)[:-1]],'#2a1c3a'); fx.blob([(xx+math.cos(b)*r_,yy+math.sin(b)*r_) for b in np.linspace(0,6.283,11)[:-1]],'#f2f6ff')
    if GRL+12<=g<GRL+44: # she had one in her mouth
        t=g-GRL-12; q=CS9.pr(V(-88,133-6,zf+4))[0]; x=q[0]+30+11*t; y=q[1]-6*t+.42*t*t; r_=17; [fx.ink([(x-math.cos(b*1.047+t*.3)*r_,y-math.sin(b*1.047+t*.3)*r_),(x+math.cos(b*1.047+t*.3)*r_,y+math.sin(b*1.047+t*.3)*r_)],np.full(2,5.),'#f27aa8') for b in range(3)]
    im=lay(im,fx); im=snowx(im,g,60,1.,(-3,7),16); w=1-sm((g-2)/16.); 
    if w>0: im=cv2.addWeighted(im,1-w,np.full_like(im,(236,243,255)),w,0)
    return gr(im)
# ------------------------------------------------------------------ page nineteen, again. with something in the hand
def rubhand(m,p,g,tag='rh'):
    """her hand, from below, and the eraser"""
    p=V(p); w=p+V(17,-17,16); e=w+V(150,-250,60); A=rot(0,-30,-24); eraser(m,p+V(0,0,6),rot(-10,-34,28),1.25); hand(m,w,(-.62,.62,-.36),(-.3,-.2,-1),-1,'pinch',tag,g_mat=SKIN,skin=SKIN,sc=1.75); u=nz(e-w); m.cone(w+u*4,w+u*18,8.4,9.4,CRD,tag+'c','c',None,0); m.cone(w+u*15,e,10.5,19,CDG,tag+'s','s',None,0)
def crumb9(fx,g,x,y,cs,n=14,seed=1,every=1.,ym=900):
    """crumbs of what it was"""
    rg=random.Random(seed)
    for j in range(n):
        per=rg.uniform(16,28); q=(g*every+rg.uniform(0,per))%per; vx=rg.uniform(-7,7); xx=x+rg.uniform(-60,60)+vx*q; yy=min(ym+rg.uniform(-16,24),y+rg.uniform(-40,40)-6*q+.85*q*q); a=rg.uniform(0,6.283)+q*.2; r_=rg.uniform(7,15); fx.ink([(xx-math.cos(a)*r_,yy-math.sin(a)*r_),(xx+math.sin(a)*3,yy),(xx+math.cos(a)*r_,yy+math.sin(a)*r_)],np.array([3.,6.5,3.]),cs[j%len(cs)])
@shot('s10',164)
def s10(f):
    """hold still"""
    g=two(f); ON,OFF,NX=18,82,132; cr=dict(ALLC); u=bl((g-ON)/float(OFF-ON)); cr[QSK]=1-u if u<1 else 0.; v=bl((g-NX-4)/26.); cr[QGW]=1-.45*v; rub=ON<=g<OFF; gr_=(4*math.sin(g*1.5),2.4*math.sin(g*.8)); th=(0,196,20); 
    lk=(.8*math.sin(g*1.5)*.5,-.2) if rub else (.4,.1) if g<ON else (0,0); wn=sm((g-OFF-8)/6.)*(1-sm((g-NX+4)/8.)); im,T_=qpage(g,cr=cr,sunk=dict(mood='o' if g<ON+20 else 'froh' if g>=OFF else 'kalt' if 0 else 'o',look=(-.8,.2)),lipc=max(0,1-u*1.4),cheek=max(0,1-u*1.6),eyes='zu' if rub and (g//10)%3!=2 or OFF<=g<OFF+6 else None,open=.7 if g<OFF else .95,look=lk if not wn>.5 else (.1,-.7),mouth='grit' if rub else 'wob' if g<ON else 'o' if g<OFF+34 else 'smile',brow=(1.2+.6*math.sin(g*1.5),1.2) if rub else (.8,1.2) if g<ON else (1.8,1.6),hea=(6*math.sin(g*1.5)*rub,0,3*math.sin(g*1.5+1)*rub),Rh=lp((-40,150,30),(-17,176,24),wn),Rf=(-.3,.9,.3) if wn<.5 else (.5,.85,.1),Rp=(.3,0,1) if wn<.5 else (.6,0,-.8))
    hd=V(T_['h'](0,0,18)); far=V(130,10,70); p=V(lp(tuple(far),tuple(hd+V(gr_[0]*2.6,gr_[1]*2.6-2,14)),sm((g-4)/12.))) if g<OFF else V(lp(tuple(hd+V(0,0,14)),(74,96,60),sm((g-OFF)/9.))) if g<NX-4 else V(lp((74,96,60),(18+10*math.sin(g*1.6),96+(-40)*v+6*math.sin(g*.9),46),sm((g-NX+4)/6.)))
    m=Mod(); rubhand(m,p,g); im=show(im,m,CPQ,LL(lw=5.2,ground=None,light=(-.3,.8,.6))); fx=Fx(); s=CPQ.pr(p)[0]
    if ON+2<=g<OFF+14: crumb9(fx,g-ON,s[0]-20,s[1]+20,('#8fcf5a','#8fcf5a','#e0304a','#8fcf5a'),int(4+14*min(1,(g-ON)/20.))*(g<OFF) or 5,3,ym=930)
    if g>=NX+2: crumb9(fx,g-NX,s[0]-20,s[1]+20,('#a04cc8','#b86ad8'),16,5,ym=930)
    im=lay(im,fx); z=1.42-.0*g; cx,cy=960,360; z=lerp1(sm((g-OFF+2)/30.),1.5,1.34); im=cv2.warpAffine(im,np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return gr(im)
# ------------------------------------------------------------------ and what was under it
CS11=Cam((-34,96,ZE+452),(2,136,ZE),50)
def sitgirl(m,x,z,yaw,g,rub=0.,look=0.,**k):
    """on her knees, with the book on them"""
    a=math.sin(g*1.5)*rub; q=dict(root=(0,30,0),pel=(0,4,0),che=(3*a,20-10*look,0),hea=(0,14-34*look,2*a),Ra=(-14,8,-30),La=(14,8,-30),Rkn=(-.3,-.2,1),Lkn=(.3,-.2,1),Rft=(-6,60,0),Lft=(6,60,0),Rh=(-22,44,34),Lh=(6+9*a,52+2*abs(a),40+5*a),Rk='relax',Lk='pinch',Rf=(.5,.1,1),Lf=(-.3,-.5,.8),Rp=(.6,.6,-.2),Lp=(0,-1,0)); q.update(k); G(m,x,z,yaw,**q); Rg=rot(yaw); o=V(x,0,z); bo=o+Rg@V(8,36,40); return Rg,o,bo,q
def openbook(m,bo,Rg,k=1.,tag='ob'):
    m.box(bo+Rg@V(-13,0,0)*k,Rg@rot(0,0,-5),(13*k,1.,17*k),.6,GLB,tag,'l',None,0); m.box(bo+Rg@V(13,0,0)*k,Rg@rot(0,0,5),(13*k,1.,17*k),.6,GLB,tag,'r',None,0); m.box(bo+Rg@V(-12.6,2,0)*k,Rg@rot(0,0,-7),(12*k,1.4,16*k),.5,CRD,tag,'pl',None,0); m.box(bo+Rg@V(12.6,2,0)*k,Rg@rot(0,0,7),(12*k,1.4,16*k),.5,CRD,tag,'pr',None,0)
STR9=((QTR,0),(QGW,10),(QGL,34),(QHR,46),(QCR,66))
@shot('s11',222)
def s11(f):
    """the rest of her"""
    g=two(f); ST,OP=14,132; cr=dict(ALLC); cr[QSK]=0.; [cr.__setitem__(m_,1-bl((g-ST-t)/34.)) for m_,t in STR9]; cr={k:(v if v>.02 else 0.) for k,v in cr.items()}; cr[QHT]=1.
    wh=sm((g-OP+14)/40.); a0=wbg('s11',CS11,.88); im=a0
    P0=CS11.pr(V(26,0,ZE+130))[0]
    if wh>0:
        b0=wbg('s11',CS11,.96,0.); 
        if 'rad9' not in _bg: yy,xx=np.mgrid[0:H,0:W].astype(np.float32); _bg['rad9']=np.hypot((xx-P0[0]),(yy-P0[1])*1.25)+60*np.sin(np.arctan2(yy-P0[1],xx-P0[0])*7)
        al=np.clip((wh*2300-_bg['rad9'])/160.,0,1)[...,None]; im=np.clip(a0*(1-al)+b0*al,0,255).astype(np.uint8)
    up=sm((g-26)/70.); pw=sm((g-OP)/12.); br=math.sin(g*.12); s=CS11.pr(V(26,150,ZE+80))[0]; im=glow(im,s[0],s[1],700,'#cfe4ff',.42*pw+.10*up)
    im,sn,r=sun9(im,CS11,V(134,186+5*math.sin(g*.1),ZE+30),27,g,look=(-.8,.2),mood='o' if g<OP+20 else 'froh',lit=.25)
    ms=dict(Rh=lp((-20,128,26),(-62-10*pw,120+34*pw,6),up),Lh=lp((20,128,26),(62+10*pw,120+34*pw,6),up),Rk='open',Lk='open',Rf=lp((.2,.9,.2),(-.9,-.1+.5*pw,.3),up),Lf=lp((-.2,.9,.2),(.9,-.1+.5*pw,.3),up),Rp=lp((.3,0,-1),(0,-.3,1),up),Lp=lp((-.3,0,-1),(0,-.3,1),up))
    im,T_=qn(im,CS11,26,ZE+90,-6,g,cr,k=1.12,melt=.90*(1-up),che=(0,14*(1-up)-4*pw,0),hea=(0,10*(1-up)-12*up*(1-pw)-2*pw,0),eyes='zu' if 30<=g<OP else None,open=.9 if g<30 else .62,look=(-.2,-.2) if g<30 else (0,-.1),pup=1. if g<30 else .75,brow=(1.6,1.4) if g<30 else (-.2,1.2),mouth='o' if g<30 else 'shut',lipc=0.,cheek=0.,hairw=(.35*up+.45*pw)*(.8+.2*br),swg=(8*math.sin(g*.2)*pw,-8*pw),heart=1,**ms); im=runs9(im,CS11,T_,g,.6*(1-bl((g-10)/50.)),4,drop=0) if g<60 else im
    fx=Fx(); rg=random.Random(9) # it comes off in curls, and goes round
    for j in range(170):
        t0=ST+rg.uniform(0,96); t=g-t0; h0=rg.uniform(10,215); dcol=CRY[STR9[min(4,int((t0-ST)/20))][0]][0]; a=rg.uniform(0,6.283)
        if 0<=t<62: a+=t*(.10+.05*rg.random()); R9=(26+2.4*t+rg.uniform(0,20)); p=V(26+math.cos(a)*R9,h0+.9*t+8*math.sin(t*.2+j),ZE+90+math.sin(a)*R9*.7); s2=CS11.pr(p)[0]; k=CS11.F/((p-CS11.p)@CS11.f); r_=k*rg.uniform(2.4,5.)*(1-t/80.); th=t*.3+j; (math.sin(a)>-.3 or abs(p[0]-26)>40 or h0>215) and fx.ink([(s2[0]-math.cos(th)*r_,s2[1]-math.sin(th)*r_),(s2[0]+math.sin(th)*r_*.5,s2[1]-math.cos(th)*r_*.5),(s2[0]+math.cos(th)*r_,s2[1]+math.sin(th)*r_)],np.array([.5,1.2,.5])*k*1.7,dcol,int(255*min(1,(62-t)/14.)))
    im=lay(im,fx); m=Mod(); lk=sm((g-104)/12.); rub=ST-6<=g<104; Rg,o,bo,_=sitgirl(m,-104,ZE+176,128,g,1. if rub else 0.,lk,face=dict(mouth='zunge',look=(0,-.6),brow=(-.6,1.)) if g<104 else dict(mouth='o',mw=.9,wide=.6,look=(.2,.5),brow=(1.9,1.8)),brv=[(-(2+8*pw)*i,-(13-6*pw)*i,-4) for i in(1,2,3)]); openbook(m,bo,Rg); a=math.sin(g*1.5)*rub; eraser(m,bo+Rg@V(-2+9*a,9,4+5*a),Rg@rot(0,-20,10+6*a),.8)
    ct=dict(o=(-168,0,ZE+206),yaw=118,k=1.02,g=g,tail=.6,puff=.7*pw,ear=.3*pw,face=dict(open=.7 if g<OP else 1.,look=(.2,.3),pup=.6 if g<OP else .35)); h=cat(m,ct); scarfc(m,CS11,h(0,-16,-1),g,1.,.4+pw); im=show(im,m,CS11,LK(pal=PALD,lw=5.)); 
    c9=1-sm((g-OP+6)/30.); im=snowx(im,g,70+int(130*pw),1.,(-5-9*pw,8),17,col=c9)
    if OP<=g<OP+16: fx=Fx(); s=CS11.pr(T_['c'](0,30,0))[0]; t=(g-OP)/16.; [fx.ink([(s[0]+math.cos(a)*(170+500*t),s[1]+math.sin(a)*(150+430*t)),(s[0]+math.cos(a)*(300+900*t),s[1]+math.sin(a)*(260+760*t))],np.array([10.,2.])*(1-t)+1,'#ffffff') for a in np.linspace(.1,6.38,21)[:-1]]; im=lay(im,fx)
    return gr(im,shake(f,OP,7,14))
# ------------------------------------------------------------------ one thing is left
CS12=Cam((0,116,ZE+425),(-4,122,ZE),50)
@shot('s12',262)
def s12(f):
    """there is a rule about crayon"""
    g=two(f); LK9,UP,RB,HB,ST=20,36,56,96,150; im=wbg('s12',CS12,.92,0.); pl=.62*bl((g-RB)/52.)*(1-sm((g-ST-8)/16.)); rub=RB<=g<ST-12; hd9=sm((g-ST+12)/12.); hb=(math.exp(-((g-HB)%22)/4.)+.6*math.exp(-((g-HB-6)%22)/4.))*(HB<=g<ST+30) if g>=HB else 0; so=sm((g-HB-8)/20.); sx=24
    im,sn,r=sun9(im,CS12,V(4-34*hd9,176+12*hd9+4*math.sin(g*.1)-6*pl,ZE+60),36,g,look=(-.7,.5) if g<RB+14 else (.9,.2) if g<ST+18 else (-.3,.4) if g<ST+60 else (.9,.1),mood='froh' if g<RB else 'o' if g<RB+18 else 'gross' if g<ST+18 else 'froh',pale=pl,lit=.35)
    bd=hd9; Rg_=rot(52); gh_=V(-52,0,ZE+128)+Rg_@V(6,56,44); qx,qz=112-66*bd,ZE+70+18*bd; wt=rot(46)@(gh_+V(11,12,-5)-V(qx,0,qz)); im,T_=qn(im,CS12,qx,qz,-46,g,{QHT:1.},k=1.06,kn=44*bd,che=(-8*bd,2+38*bd,-4*bd),hea=(-14+(10*so-10*bd)*(1-bd),4+18*so*(1-bd)+4*bd,0),Rh=lp((-36,112,22),(-20,128,30),so) if g<ST-12 else lp((-20,128,30),tuple(wt),hd9),Lh=lp((38,110,18),(38,84,34),hd9),Rk='relax' if so<.5 else 'open',Lk='relax',Rf=(0,-1,.2) if so<.4 else (.8,.4,.1) if g<ST-6 else (-.35,-.45,.8),Lf=(0,-1,.2),Rp=(1,0,.1) if so<.4 else (0,.1,-1) if g<ST-12 else (0,-1,-.2),lipc=0.,cheek=0.,open=.5 if g<HB else .8,look=(-.3,-.2) if g<HB-6 else (0,-.9) if g<HB+26 else (-.9,.3) if g<ST-12 else (-.5,-.6),brow=(-.6,1.2) if g<HB else (1.8,.8),pup=.8,mouth='shut' if g<HB else 'o' if g<HB+20 else 'sad' if g<ST-6 else 'shut' if g<ST+40 else 'smile',hb=hb,hairw=.10+.05*math.sin(g*.1),heart=1)
    if g>=HB-2: s=CS12.pr(T_['c'](-7.5,31,14))[0]; im=glow(im,s[0],s[1],150+90*hb,'#ff4a68',.35+.35*hb)
    m=Mod(); up=sm((g-LK9)/8.)*(1-sm((g-UP-6)/8.)); up2=sm((g-ST+2)/8.); rb_=1. if rub else 0.; er=sm((g-UP)/10.)
    Rg,o,bo,q=sitgirl(m,-52,ZE+128,52,g,0.,max(up,up2),face=dict(mouth='smirk',look=(0,-.6) if up<.5 else (.4,.6),brow=(.4,1.2)) if g<ST-2 else dict(mouth='o',mw=.8,look=(.5,.6),brow=(1.8,1.8)) if g<ST+36 else dict(mouth='smirk',look=(.5,.6),brow=(1.4,1.4)),Lh=(6+7*math.sin(g*1.5)*rb_,56+8*(1-er)*(g<UP+10)+1.5*abs(math.sin(g*1.5))*rb_,44+4*math.sin(g*1.5)*rb_),brv=[(2*i,-13*i,-4) for i in(1,2,3)]); openbook(m,bo,Rg); hL=o+Rg@V(q['Lh']); eraser(m,hL+Rg@V(-3,-2,10),Rg@rot(0,-24,10),.8)
    cat(m,dict(o=(-138,0,ZE+150),yaw=62,k=1.02,g=g,tail=.5,face=dict(open=.6,look=(.4,.4) if g<RB+20 else (.6,.5),pup=.6),hea=(0,-8,0))); im=show(im,m,CS12,LK(pal=PALD,lw=5.)); fx=Fx(); s=CS12.pr(hL+Rg@V(-3,-8,12))[0]; rub and crumb9(fx,g-RB,s[0],s[1],('#ffd61f','#f59a1c'),10,7,ym=s[1]+190); im=lay(im,fx)
    im=snowx(im,g,80,1.,(-5,8),18,col=0.); return gr(im)
# ------------------------------------------------------------------ a small one
CS13=Cam((0,158,ZE+350),(0,158,ZE),45)
@shot('s13',204)
def s13(f):
    """so that he keeps"""
    g=two(f); NR,NO,IN_,BL,DN,TCH=16,40,62,76,112,136; im=wbg('s13',CS13,.90,0.); nr=sm((g-NR)/18.)*(1-sm((g-NO)/6.)); cl=sm((g-TCH+6)/14.); sc=bl((g-BL-8)/26.); x=-58+16*nr+18*cl; y=164+4*math.sin(g*.11)
    im,sn,r=sun9(im,CS13,V(x,y,ZE+96),35,g,look=(.9,.05) if g<BL+30 else (.1,.9) if g<DN+16 else (.9,0),mood='froh' if g<NO else 'o' if g<BL+8 else 'kalt' if g<DN else 'froh' if g<TCH+6 else 'selig',scarf=sc,lit=.42-.22*sc,sq=.25*math.sin(g*2.2)*(BL+8<=g<DN)+.12*math.sin(g*.3)*cl,rot9=.012*g); im=warmer(im,sn,.20*(1-.8*sc)+.10*nr)
    inh=sm((g-IN_)/10.)*(1-sm((g-BL)/4.)); bl_=sm((g-BL)/5.)*(1-sm((g-DN+4)/8.)); fing=sm((g-NO+2)/6.)*(1-sm((g-IN_)/8.)); tc=sm((g-TCH)/12.); wt=rot(44)@(V(x+31,y-12,ZE+104)-V(58,0,ZE+76))
    im,T_=qn(im,CS13,58,ZE+76,-44,g,{QHT:1.},che=(0,2-9*inh+12*bl_-6*nr+3*tc,0),hea=(-6,3-7*inh+5*bl_+4*tc,-7*tc),Rh=lp(lp((-36,110,22),(-20,150,40),fing),tuple(wt),tc),Rk='relax' if fing<.4 and tc<.4 else 'point' if 'point' in HANDS and tc<.4 else 'open',Rf=(0,-1,.2) if fing<.4 and tc<.4 else (0,1,.1) if tc<.4 else (-.2,.75,.6),Rp=(1,0,.1) if fing<.4 and tc<.4 else (0,-.1,1) if tc<.4 else (-.9,0,.3),Lh=(38,110,18),Lk='relax',lipc=0.,cheek=0.,open=.8 if g<IN_ else .55 if g<DN else .75,eyes='zu' if tc>.7 and g<TCH+44 else None,look=(-.6,0) if not NO-20<=g<NO-4 else (0,-1.),brow=(.8,1.) if g<NO else (-.2,1.2) if g<BL else (.6,.9),mouth='shut' if g<NO-14 else 'o' if g<IN_ else 'shut' if g<BL else 'o' if g<DN else 'smile',pup=.95,hb=.7*math.exp(-((g-TCH)%24)/5.)*(g>=TCH+4),hairw=.10+.12*bl_)
    fx=Fx()
    if NO-24<=g<NO+4: # one drop. it is only water
        t=g-NO+24; n_=CS13.pr(T_['h'](0,-3.6,17))[0]; q=min(1,t/12.); yy=n_[1]+(0 if t<14 else 1.7*(t-14)**2); w=8*q; [fx.blob([(n_[0],yy-w*1.9*z),(n_[0]+w*z,yy+2),(n_[0],yy+w*1.3*z),(n_[0]-w*z,yy+2)],c) for z,c in((1.35,'#2a1c3a'),(1.,'#a8dcff'))]
    if g>=BL: # it does not take much
        a=V(CS13.pr(T_['h'](0,-10,16))[0]); b=V((sn[0]+r*.1,sn[1]+r*.8)); rg=random.Random(3)
        for j in range(46):
            per=26; t=(g-BL-rg.uniform(0,per))%per/float(per); t0=g-BL-t*per; 
            if not(0<=t0<30): continue
            e=b+V((rg.uniform(-.8,.8)*r,rg.uniform(-.2,.3)*r)); mid=(a+e)/2+V((0,-60+rg.uniform(-50,40))); p=(1-t)**2*a+2*t*(1-t)*mid+t*t*e; r_=(4+9*t)*(1.2-.5*t); [fx.ink([(p[0]-math.cos(z*1.047+g*.1)*r_,p[1]-math.sin(z*1.047+g*.1)*r_),(p[0]+math.cos(z*1.047+g*.1)*r_,p[1]+math.sin(z*1.047+g*.1)*r_)],np.full(2,r_*.28),'#ffffff',235) for z in range(3)]
    im=lay(im,fx); s=CS13.pr(T_['c'](-7.5,31,14))[0]; im=glow(im,s[0],s[1],130,'#ff4a68',.20+.3*math.exp(-((g-TCH)%24)/5.)*(g>=TCH+4)); im=snowx(im,g,70,1.,(-4,7),19,col=0.); return gr(im)
# ------------------------------------------------------------------ returned
CS14=Cam((-6,126,ZE+470),(6,104,ZE),51)
def folded9(key,m0,cam,T):
    if key not in _bg:
        st=sticker(m0,cam,LK(pal=palq({},PALD),lw=5.)); a8=st[...,3].astype(np.uint8); cs_,_h=cv2.findContours((a8>60).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); fl_=np.zeros((H,W),np.uint8); cv2.drawContours(fl_,cs_,-1,255,-1); ho=(fl_>0)&(a8<200); st[ho]=(250,242,224,255); ys,xs=np.where(st[...,3]>40); _bg[key]=st; _bg[key+'b']=(max(0,xs.min()-4),max(0,ys.min()-4),min(W,xs.max()+4),min(H,ys.max()+4))
    return foldpaint(_bg[key],_bg[key+'b'],T)
def mark9(im,cam,b,Q,k=1.):
    """RETURNED. in red, on the forehead"""
    m=Mod(); m.box(b,Q,(10.4*k,5.*k,1.3*k),.6*k,INKR,'mk','m',None,0); m.box(b+Q@V(0,0,.5)*k,Q,(8.6*k,3.4*k,1.2*k),.5*k,FRL,'mk','n',None,0); [m.box(b+Q@V(x9,0,1.)*k,Q,(1.0*k,1.9*k,1.*k),.3*k,INKR,'mk',('d',x9),None,0) for x9 in(-5.4,-1.8,1.8,5.4)]; return show(im,m,cam,LK(pal=PALD,lw=3.4,ground=None))
@shot('s14',236)
def s14(f):
    """both of them"""
    g=two(f); BOW,HIT,SC,HT2,FO=8,40,58,80,112; DG=FO+32; CL=DG+28; LT=CL+6; T=[bl((g-FO-6)/8.),bl((g-FO-15)/8.),bl((g-FO-24)/7.)]; lt=sm((g-LT)/7.); im=wbg('s14',CS14,.92,0.); im=warm(im,bg('s14l',lambda c:olib(c),CS14),lt).copy() if lt>0 else im; pal=PALD if lt<.5 else PALN; gg=min(g,FO); X,Z=-78,ZE+150; WX,WZ=46,ZE+96
    bw=sm((gg-BOW)/14.)*(1-sm((gg-HIT-14)/10.)); kk=6*math.exp(-(gg-HIT)/3.) if gg>=HIT else 0
    qk=dict(g=gg,lipc=0.,cheek=0.,kn=40*bw,che=(-6*bw,2+30*bw-kk,0),hea=(-6,2+12*bw-kk*.6,0),Rh=(-38,106-28*bw,24),Lh=(38,106-28*bw,24),open=.6,look=(-.6,-.2) if g<HIT+14 else (.7,0) if g<HT2+8 else (-.5,-.1),brow=(.2,1.),mouth='shut' if g<HIT+4 else 'smile',eyes='zu' if HIT-6<=gg<HIT+8 else None,pup=.9)
    m0=Mod(); T_=QN(m0,WX,WZ,-38,'qn',0,**qk); br_=V(T_['h'](0,11.5,14.5)); Q=T_['Rh']@rot(0,-30,0)
    if gg>=HIT:
        m0.box(br_,Q,(10.4,5.,1.3),.6,INKR,'mk','m',None,0); m0.box(br_+Q@V(0,0,.5),Q,(8.6,3.4,1.2),.5,FRL,'mk','n',None,0); [m0.box(br_+Q@V(x9,0,1.),Q,(1.0,1.9,1.),.3,INKR,'mk',('d',x9),None,0) for x9 in(-5.4,-1.8,1.8,5.4)]
    # him too. him too
    u2=sm((g-SC)/14.); sp=V(lp((138,172,ZE+70),(8,128,ZE+176),u2))+V(0,4*math.sin(g*.11)+3*abs(math.sin(g*.6))*(SC+12<=g<HT2-6),0); R9=25; hit2=HT2-4<=g<HT2+5; fd9=sm((g-FO-4)/14.); ssq=-.9*math.exp(-(g-HT2)/3.) if g>=HT2 else 0
    def him(im):
        if g>=DG+14: return im
        k9=1.; q=sp
        if g>=DG: u=bl((g-DG)/14.); q=V(lp(tuple(sp),(-10,30,ZE+196),u))+V(0,40*4*u*(1-u),0); k9=1-.72*u
        im,s,r=sun9(im,CS14,q,R9*k9,g,look=(-.8,-.1) if g<SC+8 else (-.5,.4) if g<HT2 else (.4,0),mood='froh' if g<SC else 'lach' if g<HT2-6 else 'zu' if g<HT2+8 else 'lach',scarf=1.,lit=.2,sq=ssq,rot9=.01*g+(3*bl((g-DG)/14.) if g>=DG else 0))
        if g>=HT2: # a small stamp. between the eyes and the rays
            fx=Fx(); w,h=r*.34,r*.17; cx,cy=s[0]-r*.04,s[1]-r*.58; P_=[(cx-w,cy-h,1),(cx+w,cy-h,1),(cx+w,cy+h,1),(cx-w,cy+h,1)]; fx.blob(P_,'#c81c3c'); fx.blob([(cx+(x-cx)*.74,cy+(y-cy)*.6,1) for x,y,_ in P_],'#f8ecd8'); [fx.ink([(cx+q_*w*.5,cy-h*.35),(cx+q_*w*.5,cy+h*.35)],np.full(2,r*.05),'#c81c3c') for q_ in(-1,-.33,.33,1)]; im=lay(im,fx)
        return im
    im=him(im) if u2<.5 else im
    if g<FO: im=show(im,m0,CS14,LK(pal=palq({},PALD),lw=5.))
    else: q_,cx,cy=folded9('st9',m0,CS14,T)
    m=Mod(); Yg=44; Rg=rot(Yg); Wl=lambda v:tuple(Rg.T@(V(v)-V(X,0,Z))); rs=(26,94,20); up_=(28,150,6); h1=HIT-4<=g<HIT+6; r1=Wl(br_+V(-8,12,5)); r2=Wl(sp+V(-9,28,6)); up2=(24,132,10)
    hb=lp(rs,up_,sm((g-HIT+18)/10.)) if g<HIT-4 else lp(up_,r1,bl((g-HIT+4)/4.)) if g<HIT+6 else lp(r1,up2,sm((g-HIT-6)/9.)) if g<HT2-4 else lp(up2,r2,bl((g-HT2+4)/4.)) if g<HT2+5 else lp(r2,rs,sm((g-HT2-5)/9.)); hit=h1 or hit2
    G(m,X,Z,Yg-12*sm((g-DG)/8.),root=(0,83,0),che=(0,4+10*hit,0),hea=(0,2+(8 if g>=DG else 0),0),Lh=hb,Lk='fist' if g>=HIT-22 and g<FO+10 else 'relax',Lf=(-.2,-.2,1) if hit else (0,.2,.9),Rh=(-24,80,8),Rk='relax',face=dict(mouth='smirk',look=(.4,.1),brow=(.8,1.2)) if g<HIT-14 else dict(mouth='zunge',look=(.4,.1),brow=(-.2,1.2)) if g<HIT+4 else dict(mouth='flat',mw=.6,look=(.3,-.2),brow=(1.6,.6)) if g<SC+16 else dict(mouth='smirk',look=(.3,-.3),brow=(1.4,1.4)) if g<FO else dict(mouth='grins',look=(.4,-.2) if g<DG else (.3,-.8),brow=(1.4,1.6)),brv=[(-3*i,-13*i,-3) for i in(1,2,3)])
    if HIT-22<=g<FO+10: fd=nz(V(.1,-.92,-.1) if hit else V(.2,-.8,.5)); stampv(m,V(X,0,Z)+Rg@V(hb)+fd*(8 if hit else 3),frame(-fd,(0,0,1)),1.05)
    o9=1-bl((g-CL)/4.); bo=V(-10,0,ZE+196); tome(m,tuple(bo),rot(4),o9,1.2,c=GLB); g>=CL and m.box(tuple(bo+V(20,10,22)),rot(4),(3.2,.5,9),.3,CRD,'bm','b',None,0)
    h=cat(m,dict(o=(-164,0,ZE+190),yaw=40,k=1.02,g=g,tail=.5,face=dict(open=.6,look=(.4,.3) if g<DG else (.6,-.3),pup=.5),hea=(8,-6 if g<DG else 8,0))); scarfc(m,CS14,h(0,-16,-1),0,1.,0.)
    im=show(im,m,CS14,LK(pal=pal,lw=5.)); im=him(im) if u2>=.5 else im; fx=Fx()
    if g>=FO:
        if g<DG: im=paste(im,q_,cx,cy,0,1.)
        elif g<CL-2: uu=(g-DG)/float(CL-2-DG); e=sm(uu); tb=CS14.pr(V(4,22,ZE+196))[0]; im=paste(im,q_,cx+(tb[0]-cx)*e+60*math.sin(uu*6)*(1-uu),cy+(tb[1]-cy)*e**1.4-150*math.sin(uu*math.pi),300*e,1-.70*e)
    for h0,p in((HIT,CS14.pr(br_)[0]),(HT2,CS14.pr(sp+V(0,14,6))[0])):
        if h0<=g<h0+9: t=(g-h0)/9.; z=1. if h0==HIT else .7; [fx.ink([(p[0]+math.cos(a_)*(70+90*t)*z,p[1]+math.sin(a_)*(70+90*t)*z),(p[0]+math.cos(a_)*(120+150*t)*z,p[1]+math.sin(a_)*(120+150*t)*z)],np.array([9.,2.])*(1-t)+1,'#ff8a80') for a_ in np.linspace(.2,6.4,11)]
    CL+3<=g<CL+14 and dusty(fx,CS14,(4,6,ZE+206),(g-CL-3)/11.,.6,8,3); im=lay(im,fx); im=snowx(im,g,70,1.,(-4,7),20,col=0.,al=1-sm((g-CL)/10.)) if g<CL+10 else im; s1,s2,s3=shake(f,HIT,8,7),shake(f,HT2,5,5),shake(f,CL+3,7,6); return gr(im,(s1[0]+s2[0]+s3[0],s1[1]+s2[1]+s3[1]))
# ------------------------------------------------------------------ page nineteen
@shot('s15',176)
def s15(f):
    """somebody of four was right about one thing"""
    g=two(f); IN,OUT=16,104; wk=62<=g<70; lk=(.9,.1) if g<52 else (0,0) if g<96 else (.8,-.1); im,T_=qpage(g,cr={},sunk=dict(mood='froh' if not 84<=g<100 else 'lach',scarf=1.,look=(-.9,.2) if g<80 else (0,0),lit=.14,blink9=(64,),dy=6*math.sin(g*.12)),heart=2,lipc=0.,cheek=0.,open=.62 if not 40<=g<45 else .05,look=lk,mouth='smile' if g>=30 else 'shut',brow=(.2,1.),Rh=(-38,108,24),Rk='relax',Rf=(0,-1,.2),Rp=(1,0,.1),Lh=(36,100,26) if g<70 else lp((36,100,26),(60,142,26),sm((g-70)/12.)),Lk='relax' if g<74 else 'open',Lf=(0,-1,.2) if g<74 else (.7,.7,.2),Lp=(-1,0,.1) if g<74 else (-.6,.4,.6),hea=(14*sm((g-6)/16.)*(g<60),0,-3*sm((g-70)/12.)))
    fx=Fx(); u=(g-IN)/float(OUT-IN); x=300+1500*u; yb=998-3*abs(math.sin(g*.9)); 
    if -.2<u<1.2: # the gentleman from the margin has heard about the snow
        mm(fx,x,yb-6,g,.86,'stand',1,INKB); [fx.ink([(x-62+d,yb+2+d*.1),(x+10+d,yb+1+d*.1),(x+58+d,yb-2),(x+72+d,yb-14)],np.array([4.,5.,4.,3.]),INKB) for d in(0,12)]; a=.5*math.sin(g*.45); [fx.ink([(x+22*sd,yb-44),(x+22*sd-34-22*a*sd,yb+4)],np.array([3.6,3.2]),INKB) for sd in(-1,1)]; sdog(fx,x-128,yb-4,g*.2,.74,1,INKB,1); fx.ink([(x-176,yb+4),(x-126,yb+4),(x-88,yb+1),(x-78,yb-9)],np.array([4.,5.,4.,3.]),INKB); fx.ink([(x-108,yb-28),(x-60,yb-34),(x-12,yb-46)],np.array([2.6,2.6,2.6]),INKB)
        [fx.ink([(max(180,x-200-q*90),yb+6+q%2*4),(max(180,x-120-q*90),yb+6+q%2*4)],np.full(2,2.6),'#a08a68',200) for q in range(5)]
    im=lay(im,fx); z=1.02+.07*sm(g/120.); im=cv2.warpAffine(im,np.float32([[z,0,1010*(1-z)],[0,z,980*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); c=bl((g-164)/8.)
    if c>0: fx=Fx(); a=math.cos(c*3.14159); X=960-880*a; fx.poly([(960,-30),(X,540-600),(X,540+600),(960,1110)],'#d8c8ac' if a>0 else '#2f5a9a'); im=lay(im,fx)
    return gr(im)
# ------------------------------------------------------------------ and nothing at all in the post
CTL=-54
def cup9(m,o,R,k=1.,full=1.,tag='cp'):
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k; m.cone(f(0,0,0),f(0,1.2,0),4.2*k,4.6*k,CRD,tag,'f',None,0,cap=.3*k); m.cone(f(0,-1.6,0),f(0,-.6,0),13.*k,14.*k,CRD,tag,'sc',None,0,cap=.3*k) if full>1 else None; m.cone(f(0,1,0),f(0,12,0),6.6*k,8.2*k,CRD,tag,'c',None,0,cap=.4*k); m.cone(f(0,11.4,0),f(0,12.1,0),7.2*k,7.2*k,BTS,tag,'t',None,0,cap=.15*k); m.chain([f(7.4,9.6,0),f(12.6,9.4,0),f(12.2,4.4,0),f(6.4,3.6,0)],[1.3*k]*4,CRD,tag,'h',None,0); m.chain([f(math.cos(a)*7.5,8.6,math.sin(a)*7.5) for a in np.linspace(0,6.283,15)],[.9*k]*15,INKR,tag,'r',None,0)
@shot('s16',330)
def s16(f):
    """there is something in the post. or there isn't"""
    g=two(f); DROP,HT=44,51; POK,TCH=84,98; DST,GONE=124,168; LFT,TIP,SWL,DWN=190,206,214,240; AH=254; IR=294; X=-140; im=onwall(odesk(CJ16,-46.-(g/24.),1.,top=0),CJ16,1); m=Mod(); bo=V(-92,97,-140); cb=V(-56,97.6,-130); wr=g<DROP-4; pk=sm((g-POK)/9.)*(1-sm((g-TCH-16)/8.)); bn=sm((g-TCH)/3.)*(1-sm((g-TCH-10)/5.)); ds=sm((g-DST+10)/7.)*(1-sm((g-DST-16)/9.)); tr=.8*math.sin(g*2.)*(g>=LFT+6)
    lft=sm((g-LFT)/12.)*(1-sm((g-DWN+10)/10.)); tp=sm((g-TIP)/7.)*(1-sm((g-DWN+12)/7.)); cp=cb+V(0,34*lft+1.*math.sin(g*.3)*lft,2*lft)
    lk=(.1,-.8) if wr else (.4,.7) if g<HT else (.7,-.5) if g<TCH else (.6,-.4) if g<DST-8 else (.6,-.5) if g<LFT else (.9,-.5+.9*lft) if g<IR-10 else (.6,.1)
    fc=dict(mouth='smirk',look=lk,brow=(.4,1.)) if wr else dict(mouth='flat',mw=.8,look=lk,brow=(1.6,1.6)) if g<HT+8 else dict(mouth='flat',mw=.7,look=lk,brow=(-.4,1.8)) if g<TCH else dict(mouth='o',mw=.8,look=lk,brow=(1.8,1.8)) if g<DST-10 else dict(mouth='o',mw=1.2,look=lk,brow=(.6,.8)) if g<DST+16 else dict(mouth='grins',look=lk,brow=(1.6,1.6)) if g<GONE else dict(mouth='flat',mw=.8,look=lk,brow=(.2,1.6)) if g<LFT+4 else dict(mouth='o',wide=.8,look=lk,brow=(1.9,1.9),pin=1)
    fp=V(-92+0*pk,110,-150)-V(X,0,-224); G(m,X,-224,0,root=(tr,83,0),che=(16*pk+14*ds,10+8*pk+14*ds-8*sm((g-LFT-4)/8.),0),hea=(0 if wr else 26,6 if wr else 8+8*ds-10*sm((g-LFT-4)/8.),0),Rh=(-16+3*math.sin(g*1.1)*wr,103,36),Rk='pinch' if wr else 'relax',Rf=(.2,-.5,.8),Rp=(0,-1,-.3),Lh=tuple(lp((26,99,34),tuple(fp+V(-6-3*bn,3,-4)),pk)),Lk='relax' if pk<.4 else 'point' if 'point' in HANDS else 'open',Lf=(-.2,-.3,1) if pk<.4 else (.5,-.25-.2*bn,.8),Lp=(0,-1,0),face=fc,brv=[(3*i,-13*i,-3) for i in(1,2,3)])
    im=show(im,m,CJ16,LK(pal=PALN,lw=5.2)); im=odtop(im,CJ16); m=Mod(); m.box((X-4,97.6,-176),rot(4),(14,.6,10),.3,CRD,'cd','c',None,0); wr and pencil9(m,V(X,0,-224)+V(-16+3*math.sin(g*1.1),96,44),V(-.25,.8,-.3),.7); lampdesk(m)
    jt=5*math.exp(-(g-HT)/2.5)*abs(math.cos((g-HT)*.9)) if g>=HT else 0
    # a slot, and what came through it
    fl=0 if g<HT+3 else (lerp1(bl((g-20)/24.),0,1)); np_=V(-22,97,-152)
    ct=dict(o=tuple(np_),yaw=-8,k=1.04,g=g,tail=.5+.3*(g>=LFT),puff=.8*sm((g-LFT-8)/6.),ear=.4*(g>=LFT+6),face=dict(open=.55 if g<HT else .8 if g<LFT else 1.,look=(-.1,-.7) if g<30 else (-.7,.5) if g<HT else (-.9,-.4) if g<LFT else (-.6,-.5+.8*lft),pup=.55 if g<LFT else .3,mouth='cat' if g<LFT else 'o'),hea=(0 if g<HT else -26 if g<LFT else -14,4 if g<HT else 8-14*lft,0)); h=cat(m,ct); 
    if g<LFT+500: cup9(m,cp+V(0,jt*.8,0),rot(0,0,CTL*tp),1.,1.)
    im=show(im,m,CJ16,LK(pal=PALN,ground=97.3,lw=5.)); fx=Fx()
    if g<30: # white ones melt
        q=CJ16.pr(V(h(0,-3,15)))[0]; u=bl((g-6)/14.); r_=17*(1-u); u<1 and [fx.ink([(q[0]-math.cos(b*1.047)*r_,q[1]-math.sin(b*1.047)*r_),(q[0]+math.cos(b*1.047)*r_,q[1]+math.sin(b*1.047)*r_)],np.full(2,5.),'#ffffff') for b in range(3)]; g>=16 and fx.blob([(q[0]+math.cos(b)*7,q[1]+10+max(0,g-22)**2*1.6+math.sin(b)*9) for b in np.linspace(0,6.283,11)[:-1]],'#cfe8ff')
    if HT<=g<HT+22: # where it isn't, there is a corner
        t=g-HT; rg=random.Random(6)
        for j in range(16): e=j%4; a=rg.uniform(-1,1); dx,dz=((-24,a*16),(24,a*16),(a*24,-16),(a*24,16))[e]; p=V(bo[0]+dx*(1+t*.05),98+t*.5,bo[2]+dz*(1+t*.05)); q=CJ16.pr(p)[0]; r_=(9+1.5*t)*(1-t/24.); fx.blob([(q[0]+math.cos(b)*r_*1.3,q[1]+math.sin(b)*r_) for b in np.linspace(0,6.283,12)[:-1]],'#d8c8c0',170)
        im=lay(im,fx); fx=Fx()
    # flour, or whatever that is on top of the clock
    dv=sm((g-DST-2)/7.)*(1-sm((g-DST-26)/22.))
    if DST-2<=g<DST+26:
        a=V(CJ16.pr(V(X+24,126,-190))[0]); b=V(CJ16.pr(bo+V(0,10,0))[0]); rg=random.Random(8)
        for j in range(34): t=(g-DST-rg.uniform(0,12)); 
        for j in range(34):
            t=(g-DST-(j*7%12)); 
            if 0<=t<16: u=t/16.; e=b+V((rg.uniform(-130,130),rg.uniform(-70,50))); p=a+(e-a)*u**.7; r_=(8+34*u)*(1-u*.4); fx.blob([(p[0]+math.cos(c)*r_,p[1]+math.sin(c)*r_*.8) for c in np.linspace(0,6.283,12)[:-1]],'#efe6e2',int(170*(1-u)))
    im=lay(im,fx)
    if dv>.02 or pk>.3:
        mb=Mod(); tome(mb,tuple(bo+V(-14,0,0)),rot(-14),0,1.2,'gb',VLVD,t=1.1); a=show(im.copy(),mb,CJ16,LK(pal=PALN,ground=97.3,lw=5.)); dm=(np.abs(a.astype(np.int16)-im.astype(np.int16)).sum(2)>12)[...,None]; a=np.where(dm,cv2.addWeighted(a,.52,np.full_like(a,(240,232,232)),.48,0),im).astype(np.uint8); al=.86*dv; 
        if al>.02: im=cv2.addWeighted(im,1-al,a,al,0)
    fx=Fx()
    if TCH<=g<TCH+9: q=CJ16.pr(V(-96,112,-150))[0]; t=(g-TCH)/9.; [fx.ink([(q[0]+math.cos(a)*(26+20*t),q[1]+math.sin(a)*(26+20*t)),(q[0]+math.cos(a)*(50+36*t),q[1]+math.sin(a)*(50+36*t))],np.array([6.,2.])*(1-t)+1,'#fff0c8') for a in np.linspace(-2.4,.9,6)]
    if dv>.02: # it slides off again
        rg=random.Random(4); [fx.blob([(q[0]+math.cos(c)*r_,q[1]+math.sin(c)*r_) for c in np.linspace(0,6.283,9)[:-1]],'#efe6e2',200) for j in range(22) for t in[(g*1.+j*5)%18] for r_ in[rg.uniform(3,7)] for q in[CJ16.pr(bo+V(rg.uniform(-26,26),max(1,22-1.5*t),rg.uniform(10,20)))[0]] if g>DST+20]
    # and somebody is thirsty
    if TIP+4<=g<DWN+22:
        lipp=cp+V(-9,9,0); pp=[lipp+V(-2,0,0),lipp+V(-6,-2,-2),lipp+V(-9,-9,-4),lipp+V(-8,-16,-5),lipp+V(-10,-23,-4),lipp+V(-8,-29,-2),lipp+V(-11,-33,-2)]; base=cb+V(0,34,2)+V(-9,9,0); pp=[p-cp+cb+V(0,34,2) for p in pp]; P_=np.array([CJ16.pr(p)[0] for p in pp]); c=curve([tuple(p) for p in P_],False,4.)[0]; n=len(c); u0=bl((g-DWN+8)/18.); u1=bl((g-TIP-4)/16.); i0,i1=int(u0*(n-1)),int(u1*(n-1)); 
        if i1>i0+2: q=c[i0:i1+1]; w=11+4*np.sin(np.arange(len(q))*.09-g*.9); fx.ink(q,w+7,'#2a1c3a'); fx.ink(q,w,'#a8602c'); fx.ink(q-(3,0),w*.25,'#e0a060')
        if u1>=1: e=c[-1]; r_=20*bl((g-TIP-18)/14.); [fx.blob([(e[0]+math.cos(a)*(r_+z)*1.25,e[1]+math.sin(a)*(r_+z)*.8) for a in np.linspace(0,6.283,15)[:-1]],c_) for z,c_ in((4,'#2a1c3a'),(0,'#a8602c'))] if g<DWN+18 else None
    if AH<=g<AH+26: # aah
        t=(g-AH)/26.; q=CJ16.pr(cb+V(-16,44,0))[0]; [fx.blob([(q[0]-30*t-j*20*(.4+t)+math.cos(a)*(10+26*t+j*3),q[1]-46*t-j*6+math.sin(a)*(9+22*t+j*3)) for a in np.linspace(0,6.283,13)[:-1]],'#f4ecf0',int(190*(1-t))) for j in range(3)]
    im=lay(im,fx); boom9=0; p9=CJ16.pr(V(50,132,-158))[0]; im=glow(im,p9[0],p9[1],420,'#ffd084',.22)
    if g>=IR: s=CJ16.pr(cb+V(-4,8,0))[0]; r_=keys(g,[(IR,1800.),(IR+14,150.,'out'),(IR+26,150.),(IR+33,0.,'in')]); M=np.zeros((H,W),np.uint8); r_>1 and cv2.circle(M,(int(s[0]*16),int((s[1]-20)*16)),int(r_*16),255,-1,cv2.LINE_AA,4); im=(im*(M[...,None]/255.)).astype(np.uint8)
    return gr(im,shake(f,HT,6,6))
# ------------------------------------------------------------------ and cut
def bg(k,fn,cam): return bgk('cw_'+k+getattr(cam,'tag',''),fn,cam).copy()
def cuts(name,cn,*T):
    """the same moment from somewhere else. T: (picture, camera or None for the wide one)"""
    n0,fn=SH9[name]; W0=globals()[cn]
    for j,(f0,c) in enumerate(T):
        if c is not None: c.tag='c%d'%j
    def g_(f):
        c=None
        for f0,q in T:
            if f>=f0: c=q
        globals()[cn]=c or W0
        try: return fn(f)
        finally: globals()[cn]=W0
    SH9[name]=(n0,g_); SH[name]=(n0,g_)
cuts('s1','CJ1b',(40,Cam((-8,128,-52),(3,119,-146),40)),(78,None),(178,Cam((-96,132,-98),(-84,121,-224),44)))
cuts('s3','CS3',(88,Cam((34,180,150),(66,182,-60),46)),(120,Cam((-52,112,204),(-112,98,30),42)),(194,None))
cuts('s5','CS5',(72,Cam((26,176,170),(34,186,20),44)),(106,None))
cuts('s6','CS6',(44,Cam((10,158,196),(74,170,20),46)),(62,Cam((-70,96,190),(-84,62,0),46)),(84,None),(168,Cam((46,176,200),(98,172,0),48)),(194,None),(238,Cam((36,154,200),(72,156,20),50)),(280,None))
cuts('s9','CS9',(84,Cam((40,140,ZE+268),(68,140,ZE+110),44)),(122,Cam((-66,120,ZE+356),(-92,118,ZE+218),44)),(158,None))
cuts('s11','CS11',(92,Cam((-6,150,ZE+262),(24,186,ZE+90),46)),(126,None),(196,Cam((-46,96,ZE+318),(-128,62,ZE+190),46)))
cuts('s12','CS12',(58,Cam((-30,160,ZE+262),(6,164,ZE+60),46)),(94,Cam((22,160,ZE+232),(98,158,ZE+70),46)),(136,None),(196,Cam((-22,104,ZE+296),(6,104,ZE+110),46)))
cuts('s13','CS13',(82,Cam((-34,158,ZE+262),(-20,164,ZE+96),46)),(114,None))
cuts('s14','CS14',(32,Cam((-26,150,ZE+260),(18,142,ZE+110),46)),(58,None),(74,Cam((-30,130,ZE+318),(-14,124,ZE+170),46)),(104,None))
cuts('s16','CJ16',(86,Cam((-96,126,-34),(-104,114,-170),44)),(114,None),(186,Cam((-78,134,-16),(-70,122,-150),44)),(262,None))
ORDO9='s1 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 s12 s13 s14 s15 s16'
if __name__=='__main__':
    t=0
    for n in ORDO9.split(): print(n,t,SH9[n][0],end=' | '); t+=SH9[n][0]
    print(t,t/24)
