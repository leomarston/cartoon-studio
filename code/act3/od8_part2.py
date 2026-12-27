# ------------------------------------------------------------------ and that is the end of the hall
CJ10=Cam((0,108,300),(0,92,0),50)
def heap(m,seed=3,n=26,g=0,t=99,x0=0,z0=0,r=120):
    rng=np.random.default_rng(seed); cs=(INKR,GLB,BLT,LMPG,COT,TG2,CDGD,SKT)
    for i in range(n): a=rng.uniform(0,6.283); d=r*rng.random()**.6; y=max(4+3*(1-d/r)*(i%4),200+rng.uniform(0,160)-.9*max(0,t-rng.uniform(0,16))**2); m.box((x0+math.cos(a)*d,y,z0+math.sin(a)*d*.5),rot(rng.uniform(0,360),(90 if y<20 else t*20)+rng.uniform(-9,9),rng.uniform(-8,8)),(9,12,3),.6,cs[i%8],'hp%d'%i,'b',None,0)
@shot('j10',214)
def j10(f):
    """of all the books in the building"""
    g=two(f); BN=10; BK=54; SE=84; LK_=112; BK2=132; IDE=158; im=hallw('jq10',CJ10,.62,1.2).copy(); shd=sm((g-34)/60.); m=Mod(); t=g-BN
    if g<BN: u=g/float(BN); im=np.clip(im.astype(np.float32)*.9,0,255).astype(np.uint8)
    im=np.clip(im.astype(np.float32)*(1-.30*shd),0,255).astype(np.uint8)
    dz=170*(1-sm(g/float(BN)))*(g<BN); bn=8*math.exp(-max(0,t)/4.)*abs(math.cos(max(0,t)*.7)) if t>=0 else 0
    heap(m,3,26,g,t,0,30,150) if g>=BN else None; trolley(m,(118,14,-30-dz),20,1.,0,g,0,'tr',72)
    # her, sitting in it
    see=g>=SE; bo_=g>=BK+12; lk=(0,.6) if g<BK else (0,-.9) if g<LK_ else (.95,.2) if g<BK2 else (0,-.9) if g<IDE-8 else (.95,.2) if g<IDE+20 else (0,-.4); bh=math.exp(-(g-BK)/3.)*(g>=BK); id_=sm((g-IDE)/6.)
    G(m,-54,30-dz,14,root=(0,24+bn-3*bh,0),pel=(0,-14,0),che=(0,2+8*bh,0),hea=(0 if not(LK_<=g<BK2 or IDE-8<=g) else 40,-4+(14 if see and lk[1]<-.5 else 0)+12*bh,0),Ra=(-16,16,58),La=(14,16,60),Rkn=(-.3,1,.2),Lkn=(.3,1,.2),Rft=(-10,-30,0),Lft=(10,-30,0),Rh=(-32,16,22) if not see else lp((-32,16,22),(-19,42,42),sm((g-SE)/7.)) if g<IDE else lp((-19,42,42),(-24,98,30),id_),Lh=(30,16,22) if not see else lp((30,16,22),(19,42,42),sm((g-SE)/7.)),Rk='relax' if g<IDE else 'point',Lk='relax',Rf=(.2,-.4,1) if g<IDE else lp((.2,-.4,1),(0,1,.1),id_),Lf=(-.2,-.4,1),Rp=(0,-1,0) if g<IDE else lp((0,-1,0),(0,0,1),id_),Lp=(0,-1,0),face=dict(eyes='zu',mouth='grit') if g<BN+14 or BK<=g<BK+8 else dict(mouth='o',wide=.8,look=lk,brow=(1.9,1.7),pin=1) if g<BK else dict(mouth='flat',mw=.8,look=lk,brow=(-1.6,.4)) if g<SE else dict(mouth='flat',mw=.7,look=lk,brow=(.6,1.6)) if g<LK_+6 else dict(mouth='o',mw=.8,look=lk,brow=(1.6,1.8),wide=.5) if g<IDE-8 else dict(mouth='smirk',look=lk,brow=(-.6,1.5)),brv=[(4*i,-10*i,2) for i in(1,2,3)])
    # the book: first on her head, then in her lap
    if g>=BK-12:
        if g<BK: p=V(-52,82+300*(1-(g-BK+12)/12.)**1.,28); R=rot(20,30,0); op=.2
        elif g<BK+12: u=(g-BK)/12.; p=V(lp((-52,82,28),(-44,33,62),u))+V(0,30*4*u*(1-u),0); R=rot(14,80*u-0,0); op=.3+.7*u
        else: p=V(-44,33,62); R=rot(14,18,0) if not see else rot(14,30,0); op=1.
        tome(m,tuple(p),R,op,1.05,c=INKR,tag='jb')
    # him
    T_=WF(m,58,16-dz,-14,'wf',g=g,root=(0,46+bn,0),pel=(0,-60,0),che=(0,-2,-6),hea=(-30*(g>=SE)+0,-6-8*(g<BK)*1.,8),Ra=(-22,14,66),La=(20,14,70),Rft=(-16,-46,0),Lft=(16,-46,0),Rh=(-46,20,26) if not 30<=g<SE else (-34,120+2*math.sin(g*2.2),30),Lh=(46,20,22) if not 30<=g<SE else (34,120+2*math.sin(g*2.4),30),Rk='relax' if not 30<=g<SE else 'claw',Lk='relax' if not 30<=g<SE else 'claw',Rf=(0,-.2,1) if not 30<=g<SE else (.6,.5,.2),Lf=(0,-.2,1) if not 30<=g<SE else (-.6,.5,.2),Rp=(0,-1,0),Lp=(0,-1,0),look=(0,.7) if g<SE else (-.8,-.2) if g<IDE else (0,-.5),eyes='zu' if g<BN+16 else None,brow=(1.8,1.6),pup=.45 if g<SE else .8,ears=(.3,.2),tail=-10,cap=1,jaw=.1)
    cat(m,dict(o=(-150,18,44-dz),yaw=30,k=1.,g=g,tail=.5,face=dict(open=.5,look=(.4,.5) if g<SE else (.7,-.1),pup=.5))); m.box((-150,9,44-dz),rot(20),(18,9,15),1.,GLB,'cbk','b',None,0)
    im=show(im,m,CJ10,LK(pal=PALD,lw=5.)); fx=Fx()
    if g<BN+8 and g>=BN: rays_(fx,960,560,g,15,320+30*(g-BN),'#fff0c8')
    if BN<=g<BN+16: [dusty(fx,CJ10,(x,20,40),(g-BN)/16.,1.1,9,int(x)) for x in(-90,0,90)]
    if BK<=g<BK+7: s=CJ10.pr(V(-52,96,40))[0]; rays_(fx,s[0],s[1],g,9,90+14*(g-BK),'#fff0c8')
    im=lay(im,fx); s1,s2=shake(f,BN,18,10),shake(f,BK,4,5); q_=1.6*shd*(g<SE); return gr(im,(s1[0]+s2[0]+q_*math.sin(g*2.1),s1[1]+s2[1]+q_*math.cos(g*2.7)))
# ------------------------------------------------------------------ page twelve
IK8={WLF:('#8f7a62','#5f4c40',None),WLFD:('#5f4c40','#3e3030',None),WLFL:('#cdb98f','#a08a68',None),GWN:('#efe2c4','#cbb793',None),GWND:('#d8c6a0','#b8a27c',None),FRL:('#f8f0d8','#d8c6a0',None),RBNP:('#b8a27c','#8a745c',None),SPC:('#554440','#382c30',None),WTNG:('#a08a68','#75624f',None),WNOS:('#2e2426','#1c1418',None),WEYE:('#fbf6ea','#d8c8b0',None),WIRI:('#8a745c','#5a4840',None)}
def bedpage():
    if 'pg8' not in _bg: _bg['pg8'],T8,cam=bedwith(g=4,che=(0,4,0),hea=(-14,2,2),look=(-.5,-.2),brow=(1.2,1.5),smile=1); _bg['nose8']=tuple(cam.pr(V(T8['h'](0,6,47)))[0])
    return _bg['pg8'].copy()
def bedwith(qy=0,**k):
    """him, in it. qy: how far the quilt has gone up"""
    im,o,brd=bedbase(); im=im.copy(); IK=dict(inkpal()); IK.update(IK8); m=Mod(); cam=Cam((0,150,400),(0,150,0),44,shift=(80,10)); T8=WF(m,0,0,0,'wf',**{**dict(jam=0,Rh=(-30,104,40),Lh=(30,104,40),Rk='relax',Lk='relax',Rf=(.5,.3,.6),Lf=(-.5,.3,.6),Rp=(0,-.6,-.6),Lp=(0,-.6,-.6),tail=-10),**k}); t_=show(im.copy(),m,cam,LL(pal=IK,lw=4.4,ground=None,light=(-.3,.8,.6))); im[:790]=t_[:790]
    if qy>1: r=np.where(o[...,3].max(1)>10)[0]; r0,r1=r[0],r[-1]+1; q=np.zeros_like(o); n_=int(min(qy,r0-4)); q[r0-n_:r1]=cv2.resize(o[r0:r1],(W,r1-r0+n_),interpolation=cv2.INTER_AREA); o=q
    al=o[...,3:].astype(np.float32)/255.; im=np.clip(im*(1-al)+o[...,:3]*al,0,255).astype(np.uint8); fx=Fx(); [fx.ink([(a_,b_),((a_+c)/2,(b_+d)/2),(c,d)],np.array([5.,5.,5.]),'#4a3a3c') for a_,b_,c,d in brd]; return lay(im,fx),T8,cam
def bedbase():
    """somebody else's bed. somebody else's nightgown"""
    if 'bb8' in _bg: return _bg['bb8']
    im,_=plate(0,0.,0); im=im.copy(); P=Pt(W,H,831)
    for s in(-1,1): P.fill(R(960 if s>0 else 176,88,784,916),'#efe2c4','#d8c4a0',tex=.09,line=4); P.air(960+s*30,540,120,520,'#7a5a44',.42)
    a=P.out()[...,:3]; im[90:1002,178:1742]=a[90:1002,178:1742]; x0,x1,y0,y1=250,1670,150,930; w,h=x1-x0,y1-y0; Q=Pt(w,h,846); rng=np.random.default_rng(18)
    Q.fill(R(0,0,w,h),'#e0d0aa','#c8b48c',tex=.07); [Q.line([(x,0),(x+2,h*.74)],2.,'#c8b48c') for x in range(14,w,26)]; Q.fill([(0,h*.74,1),(w,h*.75,1),(w,h,1),(0,h,1)],'#b89c74','#9a7e5c',tex=.07,line=4); [Q.line([(x,h*.75),(x-60,h)],2.4,'#8a6e50') for x in range(40,w+60,90)]
    # window with a moon, a clock, slippers
    wx,wy=w*.13,h*.14; Q.fill(R(wx-16,wy-16,212,252),'#8a745c',line=4); Q.fill(R(wx,wy,180,220),'#75624f','#5a4840',tex=.05); Q.fill(ring_(wx+118,wy+66,34,24),'#f8f0d8'); Q.line([(wx+90,wy),(wx+90,wy+220)],7,'#efe2c4'); Q.line([(wx,wy+110),(wx+180,wy+110)],7,'#efe2c4')
    Q.fill([(w*.86,h*.14,1),(w*.92,h*.08),(w*.98,h*.14,1),(w*.98,h*.40,1),(w*.86,h*.40,1)],'#8a745c','#6a5644',tex=.05,line=4); Q.fill(ring_(w*.92,h*.21,38,24),'#f8f0d8',line=3.4); Q.line([(w*.92,h*.21),(w*.92,h*.21-26)],4,'#3e3030'); Q.line([(w*.92,h*.21),(w*.92+16,h*.21+8)],4,'#3e3030')
    # the bed
    bx0,bx1,by=w*.27,w*.83,h*.93; Q.fill([(bx0-26,by+30,1),(bx0-26,h*.20),(bx0+20,h*.13),(w*.55,h*.07),(bx1-20,h*.13),(bx1+26,h*.20),(bx1+26,by+30,1)],'#8a6e50','#6a5240',tex=.07,line=5); Q.fill([(bx0+10,by,1),(bx0+10,h*.24),(w*.55,h*.14),(bx1-10,h*.24),(bx1-10,by,1)],'#75593f','#5a4434',tex=.05,line=3.6); [Q.fill(ring_(x,h*.17,24,18),'#a88a64',line=4) for x in(bx0-6,bx1+6)]
    Q.fill([(bx0+60,h*.44),(bx0+110,h*.36),(w*.55,h*.34),(bx1-110,h*.36),(bx1-60,h*.44),(bx1-70,h*.60),(bx0+70,h*.60)],'#f8f0d8','#d8c6a0',tex=.04,line=4)
    im[y0:y1,x0:x1]=Q.out()[:,:,:3]
    fx=Fx(); X0,X1=x0+bx0+16,x0+bx1-16; Y=716; Q2=Pt(W,H,850); Q2.fill([(X0-20,y0+by+24,1),(X0-26,Y+30),(X0+60,Y-10),(960+76,Y-30),(X1-60,Y-10),(X1+26,Y+30),(X1+20,y0+by+24,1)],'#cbb793','#a8946c',tex=.06,line=6); Q2.fill([(X0-26,Y+44),(X0+60,Y-10),(960+76,Y-30),(X1-60,Y-10),(X1+26,Y+44),(X1-60,Y+56),(960+76,Y+40),(X0+60,Y+56)],'#f8f0d8','#d8c6a0',tex=.03,line=5)
    for i in range(6):
        for j in range(2): cx,cy=X0+70+i*(X1-X0-140)/5.,Y+96+j*66; Q2.fill([(cx-44,cy-26,1),(cx+44,cy-26,1),(cx+44,cy+28,1),(cx-44,cy+28,1)],('#a08a68','#efe2c4','#8a745c')[(i+j)%3],line=3.); Q2.line([(cx-30,cy),(cx+30,cy)],2.6,'#75624f'); Q2.line([(cx,cy-18),(cx,cy+20)],2.6,'#75624f')
    _bg['bb8']=(im,Q2.out(),((x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0))); return _bg['bb8']
def jamspot(im,x,y,k=1.,wob=0.,pull=None):
    """the real thing. on paper"""
    fx=Fx(); B=[(x+k*r_*math.cos(a)*(1+wob*math.sin(3*a)),y+k*r_*.84*math.sin(a)*(1+wob*math.cos(2*a))) for a,r_ in zip(np.linspace(0,6.283,15)[:-1],(78,64,86,70,60,88,74,62,80,92,66,72,84,64))]; fx.blob([(a+7*k,b+10*k) for a,b in B],'#7a1028',110); fx.blob(B,'#c81c3c'); fx.ink(B+[B[0]],6.5*k,'#6a0c26'); fx.blob([(x+k*(-14+34*math.cos(a)),y+k*(-20+20*math.sin(a))) for a in np.linspace(0,6.283,15)[:-1]],'#e8405a'); fx.blob([(x+k*(-30+11*math.cos(a)),y+k*(-34+7*math.sin(a))) for a in np.linspace(0,6.283,11)[:-1]],'#ffe0e0'); [fx.blob([(x+k*(dx+r_*math.cos(a)),y+k*(dy+r_*math.sin(a))) for a in np.linspace(0,6.283,11)[:-1]],'#c81c3c') for dx,dy,r_ in((120,-40,14),(140,30,8),(-126,52,11),(-92,92,17),(60,104,9),(166,-70,6))]; [fx.blob([(x+k*(dx+3.4*math.cos(a)),y+k*(dy+2.6*math.sin(a))) for a in np.linspace(0,6.283,8)[:-1]],'#f0c890') for dx,dy in((20,18),(-6,34),(38,-12),(-44,6),(6,-2),(48,30))]
    if pull: fx.ink([(x,y),((x+pull[0])/2,(y+pull[1])/2+14),pull],np.array([34.,12.,22.])*k,'#c81c3c')
    return lay(im,fx)
@shot('j11',96)
def j11(f):
    """there it is. and it has been there since breakfast, ninety-nine years ago"""
    g=two(f); im=bedpage(); X,Y=_bg['nose8']; TP=40; im=jamspot(im,X,Y,.66,0); up=sm((g-TP-4)/12.); 
    # a finger, that comes away again rather slowly
    vis=sm((g-14)/12.); tx,ty=lp((1900,1400),(X+16,Y+18),vis); tx+=150*up; ty+=170*up; press=1. if TP-6<=g<TP+6 else 0
    if g>=TP and up<.96: im=jamspot(im,X,Y,.66,0,(tx,ty))
    # the last three to leave
    fx=Fx()
    for j in range(5):
        a=g*.05+j*1.3; R_=118+18*math.sin(j*2.); x,y=X+math.cos(a)*R_*1.2,Y+math.sin(a)*R_*.8; d=a+math.pi/2; [fx.blob([(x+math.cos(d)*dx+math.cos(b)*r_,y+math.sin(d)*dx*.8+math.sin(b)*r_*.86) for b in np.linspace(0,6.283,10)[:-1]],'#1c1024') for dx,r_ in((-14,9),(0,6),(14,9.4))]; [fx.ink([(x+math.cos(d)*dx-math.sin(d)*sx*5,y+math.sin(d)*dx*.8+math.cos(d)*sx*5),(x+math.cos(d)*(dx+3*math.sin(g*1.6+j+dx))-math.sin(d)*sx*17,y+math.sin(d)*dx*.8+math.cos(d)*sx*15)],np.array([2.6,2.2]),'#1c1024') for dx in(-6,0,7) for sx in(-1,1)]
    im=lay(im,fx); im=hand2(im,tx,ty,press) if vis>.02 else im
    z=1+.22*sm(g/80.); im=cv2.warpAffine(im,np.float32([[z,0,(X-60)*(1-z)],[0,z,(Y+60)*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return gr(im)
# ------------------------------------------------------------------ say aah
CJ12=Cam((-6,118,300),(-10,112,0),50)
def bookv(m,c,face,up,k=1.15,jam=0.,g=0,tag='jv'):
    """open, held up: face = where the pages look"""
    y=nz(V(face)); z=nz(V(up)-y*np.dot(V(up),y)); x=np.cross(y,z); R=np.stack([x,y,-z],1) if np.linalg.det(np.stack([x,y,-z],1))>0 else np.stack([-x,y,-z],1); m.box(V(c)-y*2.2*k,R,(23*k,1.1*k,16.4*k),.8*k,VLV,tag,'c',None,0)
    for s in(-1,1): m.box(V(c)+R@V(s*11*k,0,0),R,(10.6*k,1.9*k,15*k),.6*k,CRD,tag,('p',s),None,0)
    m.box(V(c)+R@V(-11*k,2.0*k,-1*k),R,(8*k,.3,11*k),.2,BRDW,tag,'im',None,0); m.box(V(c)+R@V(-11*k,2.5*k,2*k),R,(6.4*k,.3,5.*k),.2,FRL,tag,'im2',None,0); m.ell(V(c)+R@V(-11*k,2.6*k,-4*k),R,(3.2*k,.5*k,3*k),WLF,tag,'im3',None,0)
    for j in range(5): m.world([V(c)+R@V((4+0*j)*k,2.1*k,(-10+4.6*j)*k),V(c)+R@V((18-3*(j%2))*k,2.1*k,(-10+4.6*j)*k)],1.6,1.6)
    if jam>.03: g_=m.grp(); [m.ell(V(c)+R@V((-11+dx)*k,2.9*k,(-3.6+dz)*k),R,(r_*k*jam**.5,1.2*k,r_*.86*k*jam**.5),JAM,tag+'j',('j',i),g_,1.) for i,(dx,dz,r_) in enumerate(((0,0,4.6),(3.6,1.6,2.8),(-3.6,2,2.6)))]
    return lambda x_,z_:V(c)+R@V((-11+x_)*k,3*k,z_*k)
@shot('j12',272)
def j12(f):
    """he has never been able to reach the one on his face"""
    g=two(f); SHO,MIM,GOT,LIC,CLN,POPN,SHD,MAW,SNF,END=8,26,62,84,128,140,160,196,206,250; im=hallw('jq12',CJ12,.62,1.2).copy(); shd=sm((g-SHD)/24.); im=np.clip(im.astype(np.float32)*(1-.34*shd),0,255).astype(np.uint8)
    WX,GX=62,-74; lk_=bl((g-LIC)/float(CLN-LIC)); lick=LIC-6<=g<CLN+8; clean=1-sm((g-LIC-14)/float(CLN-LIC-18)); jn=1. if g<POPN else 0.
    # the big one, coming down from the left
    if g>=SHD:
        dn=sm((g-SHD)/float(MAW-SHD)); sn=math.sin((g-SNF)*1.0)*(SNF<=g<SNF+30); cr=sm((g-END)/22.); k=1.62; im,_L=antwolf(im,CJ12,g,(1.-.45*sm((g-SNF-28)/10.))*(1-cr),12,**wpl(dict(k=k,root=(0,94*k*.98-60*cr,0),che=(0,lerp1(dn,-8,38)+3*sn-10*sm((g-SNF-30)/12.),0),hea=(4*sn,lerp1(dn,-10,14)+9*sn+20*sm((g-SNF-34)/10.),0),jaw=(.3+.7*dn)*(1-.8*sm((g-SNF)/8.)),ears=(1-.8*sm((g-SNF-30)/8.),)*2,Rh=lp((-60*k,170*k,30*k),(-30*k,112*k-8*sn,86*k),dn),Lh=lp((60*k,176*k,30*k),(70*k,124*k+8*sn,80*k),dn),Rk='claw',Lk='claw',Rf=lp((-.2,1,.4),(.2,-.6,1),dn),Lf=lp((.2,1,.4),(-.2,-.6,1),dn),Rp=(0,-.6,.6),Lp=(0,-.6,.6),tail=-10),-168,-120,40))
    m=Mod(); sh=g>=SHD+12
    # her, on her knees, with the book
    mim=sm((g-MIM)/6.)*(1-sm((g-GOT)/6.)); mw=math.sin((g-MIM)*.55)*mim; ho=sm((g-SHO)/7.); bc=V(lp((-34,84,34),(-4,112,46),ho))+V(0,-2*mw,0)-V(6*sm((g-CLN-6)/8.),10*sm((g-CLN-6)/8.),0); Rg=rot(46); W=lambda v:tuple(Rg.T@(V(v)-V(GX,0,22))); cow=sm((g-SHD-14)/8.)*(1-sm((g-END+6)/10.))
    J=bookv(m,bc,(.80,.10,.62),(0,1,.05),1.15,clean,g)
    G(m,GX,22,46,root=(0,52-6*cow,0),pel=(0,0,0),Ra=(-10,10,-26),La=(10,14,30),Rkn=(-.1,-.4,1),Lkn=(.1,.2,1),Rft=(-8,60,0),Lft=(6,0,0),che=(0,6+10*cow,0),hea=(4,-10-6*mw+(26*cow),0),Rh=W(bc+V(-10,-14,14)),Lh=W(bc+V(4,-14,-16)),Rk='relax',Lk='relax',Rf=W(V(GX,0,22)+V(.4,.9,.2)),Lf=W(V(GX,0,22)+V(.4,.9,.2)),Rp=W(V(GX,0,22)+V(.6,-.1,-.6)),Lp=W(V(GX,0,22)+V(.6,-.1,.6)),face=dict(mouth='zunge',mw=1.2,look=(.5,.4),brow=(1.,1.6)) if mim>.4 else dict(mouth='grins' if g<MIM else 'flat',look=(.5,.4),brow=(.8,1.6)) if g<LIC+6 else dict(mouth='grit',mw=.8,look=(.4,.1),brow=(1.9,1.2)) if g<CLN+4 else dict(mouth='smirk',look=(.5,.5),brow=(.6,1.4)) if g<SHD+10 else dict(eyes='zu',mouth='grit') if g<SNF+14 else dict(mouth='flat',mw=.7,look=(-.6,.7),brow=(1.8,1.8),open=.8) if g<END else dict(mouth='o',mw=.8,look=(-.6,.6),brow=(1.8,1.8)),brv=[(-3*i,-10*i,-6) for i in(1,2,3)])
    # him. it goes from the bottom to the top and takes its time
    TA=lp((0,0,10),(0,0,-10),sm(lk_)); tgt=J(*TA[::2]); q=dict(root=(0,87,0),pel=(0,0,0),che=(-30,16,0),hea=(-52,10,0),g=g,look=(.0,-.3) if g<GOT else (0,-.4),brow=(1.4,1.6) if g<GOT else (.6,1.4) if g<LIC else (1.8,1.8),pup=.8,ears=(1.,1.),Rh=(-40,70,26),Lh=(40,70,20),tail=.4,wag=.1,jam=jn,Ra=(-20,17,4),La=(20,17,4))
    if g<MIM+6: q.update(hea=(-52,-2,0))
    if GOT<=g<LIC-6: q.update(hea=(-52+30*(g<GOT+9),4,6))
    nz_=sm((g-LIC+8)/8.)*(1-sm((g-CLN-2)/8.)); q['che']=(-30,12+16*nz_,0); q['hea']=(q['hea'][0],q['hea'][1]+(26-34*sm(lk_))*nz_,0)
    if lick:
        L=wolf(wpl(dict(q,jam=0),WX,-4,0),Mod(),'x')[1]; loc=lambda P:tuple(L['Rh'].T@(V(P)-L['hc'])); a=sm((g-LIC+6)/6.)*(1-sm((g-CLN)/7.)); t3=V(loc(tgt)); st=V(0,-13,36); tpv=t3+V(0,0,-1.5); mid=(st+tpv)/2+V(0,-13,0); en=V(loc(tgt+V(0,7-3*lk_,0))); q['tongue']=[tuple(st*(1-a)+p*a) for p in(st+(mid-st)*.35,mid,tpv,en)]; q['jaw']=.55*a; q['open']=.62 if g>LIC+4 else 1.; q['look']=(0,-.4)
    if CLN+6<=g<POPN: q.update(jaw=.0,look=(0,-.5),pup=.6)
    if POPN<=g<SHD+14: q.update(look=(0,-.75) if g<POPN+14 else (.5,.4),pup=1.,brow=(1.9,1.9),Rh=lp((-40,70,26),(-14,142,60),sm((g-POPN-8)/7.)),Rk='point' if g>=POPN+10 else 'relax',Rf=lp((0,-1,.2),(.1,.9,.1),sm((g-POPN-8)/7.)),Rp=(0,.1,-1),hea=(-30,2,0),che=(-14,4,0),wag=.8,smile=1.)
    if g>=SHD+14: c9=sm((g-SHD-14)/8.); r9=sm((g-SNF-22)/10.); q.update(che=(-20,6+16*c9*(1-r9),0),hea=(-46*r9-10,10*c9*(1-r9)-18*r9,0),eyes='zu' if g<SNF+22 else None,look=(-.4,.4),brow=(1.8,1.8),ears=(.3,.3) if g<SNF+24 else (1.,1.),Rh=lp((-40,70,26),(-30,150,30),c9*(1-r9)),Lh=lp((40,70,20),(34,150,28),c9*(1-r9)),Rk='claw',Lk='claw',Rf=(.5,.6,.2),Lf=(-.5,.6,.2),Rp=(0,-.4,-.8),Lp=(0,-.4,-.8)) if g<SNF+34 else q.update(che=(-20,2,0),hea=(-50,-14,0),look=(-.2,.4),brow=(1.8,1.8))
    T_=WF(m,WX,-4,0,'wf',**q); cat(m,dict(o=(-160,0,70),yaw=40,k=1.,g=g,tail=.5,face=dict(open=.55,look=(.5,.4) if g<SHD+6 else (.4,.9) if g<END else (.4,.6),pup=.5)))
    im=show(im,m,CJ12,LK(pal=PALD if g<400 else PALN,lw=5.2)); fx=Fx()
    if LIC+4<=g<CLN: s=CJ12.pr(tgt)[0]; (g//4)%2==0 and [fx.ink([(s[0]+math.cos(a_)*34,s[1]+math.sin(a_)*30),(s[0]+math.cos(a_)*58,s[1]+math.sin(a_)*52)],np.array([5.,1.5]),'#ffc0c8') for a_ in(-2.6,-1.6,-.6,.4)]
    if POPN<=g<POPN+9: s=CJ12.pr(V(T_['h'](0,8,46)))[0]; t=(g-POPN); rays_(fx,s[0],s[1],g,13,70+18*t,'#ff9ab0'); rays_(fx,s[0],s[1],g+3,9,40+22*t,'#fff6de')
    if POPN+9<=g<SHD+10: s=CJ12.pr(V(T_['h'](2,8,52)))[0]; b=abs(math.sin((g-POPN)*.35)); fx.ink([(s[0]-22*b,s[1]-14),(s[0]+22*b,s[1]-14)],np.array([1.,1.]),'#ffffff'); fx.ink([(s[0],s[1]-14-26*b),(s[0],s[1]-14),(s[0],s[1]-14+26*b)],np.array([.6,6.*b+.4,.6]),'#ffffff'); fx.ink([(s[0]-26*b,s[1]-14),(s[0],s[1]-14),(s[0]+26*b,s[1]-14)],np.array([.6,6.*b+.4,.6]),'#ffffff')
    im=lay(im,fx); 
    if g>=SHD: im=np.clip(im.astype(np.float32)*(1-.10*shd*(1-sm((g-END)/16.))),0,255).astype(np.uint8)
    a=2.4*shd*(g<MAW); return gr(im,(a*math.sin(g*2.3),a*math.cos(g*2.9)))
# ------------------------------------------------------------------ several thousand disappointed customers
CJ13=Cam((8,72,312),(6,88,0),52)
def antsad(m,p,g,j,k,yaw,sad=0.,hop=0.):
    """close to. sad: the feelers hang. hop: they don't"""
    R=rot(yaw); q=V(p)+V(0,hop,0); f=lambda x,y,z:q+R@V(x,y,z)*k; t='as%d'%j; w=math.sin(g*1.1+j); hy=3.4-1.4*sad; m.ell(f(0,2.6,-4.4),R,(2.5*k,2.2*k,3.1*k),ANT,t,('b',0),None,0); m.ell(f(0,2.6,-.4),R,(1.5*k,1.5*k,1.7*k),ANT,t,('b',1),None,0); m.ell(f(0,hy,3.1),R,(2.7*k,2.4*k,2.3*k),ANT,t,('b',2),None,0)
    for s in(-1,1): m.ell(f(s*1.15,hy+.6,4.9),R,(.85*k,1.*k,.6*k),WEYE,t,('e',s),None,0); m.ell(f(s*1.1,hy+.5-.35*sad,5.5),R,(.42*k,.5*k,.4*k),WNOS,t,('p',s),None,0); m.chain([f(s*1.,hy+2.,3.6),f(s*2.2,hy+4.4-2.4*sad,4.6),f(s*(3.4+.2*w),hy+5.6-5.6*sad,5.6+1.2*sad)],[.34*k,.3*k,.46*k],ANT,t,('a',s),None,0); [m.chain([f(s*1.,2.2,dz),f(s*3.2,3.2,dz*1.3),f(s*4.6,-hop/k*.6,dz*1.7+.3*w)],[.36*k,.32*k,.3*k],ANT,t,('l',dz,s),None,0) for dz in(-1.8,.2,2.)]
def breadj(m,o,R,k=1.,tag='brj'):
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k; g=m.grp(); m.box(f(0,1.6,0),R,(13*k,1.8*k,11*k),1.6*k,BRDW,tag,'b',g,0); [m.ell(f(s*7,1.6,-10),R,(7.4*k,1.8*k,5*k),BRDW,tag,'b',g,2*k) for s in(-1,1)]; m.box(f(0,1.5,.6),R,(13.8*k,1.3*k,11.8*k),1.2*k,CRST,tag,'c',None,0); g=m.grp(); m.box(f(0,3.4,1),R,(10*k,1.2*k,8*k),1.1*k,JAM,tag,'j',g,0); m.ell(f(-5,3.6,-6),R,(5.6*k,1.3*k,4.4*k),JAM,tag,'j',g,2*k); m.ell(f(5,3.6,-5),R,(5*k,1.3*k,4.6*k),JAM,tag,'j',g,2*k); [m.ell(f(x,4.8,z),R,(1.3*k,.3*k,.9*k),JAML,tag,('l',x),None,0) for x,z in((-6,-5),(3,2))]
@shot('j13',252)
def j13(f):
    """there's a jar in the desk. there has always been a jar in the desk"""
    g=two(f); FL=34; SAD=58; HAND=96; PUT=122; JOY=130; LFT=166; OFF=182; im=hallw('jq13',CJ13,.66,1.2).copy(); lt=sm((g-JOY)/8.); im=warm(im,bg('jq13l',lambda c:olib(c),CJ13),lt).copy() if lt>0 else im; pal=PALD if lt<.5 else PALN; m=Mod()
    # what falls when a wolf is let go of
    bl9=sm((g-FL)/10.); fx=Fx(); rng=np.random.default_rng(9)
    if g<SAD+6:
        for i in range(520):
            x=rng.uniform(-190,190); z=rng.uniform(-260,40); y0=rng.uniform(40,420); t0=rng.uniform(-16,8); t=g-t0; y=y0-.55*max(0,t)**2; 
            if y<2: y=2; 
            fade=g>FL+8 and rng.random()<(g-FL-8)/20.; 
            if fade: continue
            q=CJ13.pr(V(x,y,z))[0]; r9=CJ13.F/((V(x,y,z)-CJ13.p)@CJ13.f)*1.7; a=i*2.4+(t*.5 if y>2 else 0); ca,sa=math.cos(a),math.sin(a)*(1. if y>2 else .5); [fx.blob([(q[0]+ca*dx*r9+math.cos(b)*r_*r9,q[1]+sa*dx*r9+math.sin(b)*r_*r9*.9) for b in np.linspace(0,6.283,8)[:-1]],'#1c1028') for dx,r_ in((-2.6,1.7),(0,1.2),(2.6,1.8))]
    # the front row
    fr=sm((g-FL)/14.); sad=sm((g-SAD)/10.)*(1-sm((g-PUT-2)/5.)); 
    if fr>0:
        for j in range(9):
            jx=(j-4)*27+((j*37)%9-4); jz=104+((j*53)%23-11); mv=sm((g-JOY-10-j)/18.); ho=9*abs(math.sin(g*.5+j*.8))*(PUT+4<=g<LFT) ; bx=lerp1(mv,jx,-4+(j-4)*7.6); bz=lerp1(mv,jz,112+(6 if j%2 else -8)); ll=0
            yaw=lerp1(mv,(j-4)*-7+8*math.sin(g*.07+j)*(1-sad),90 if g>=LFT-6 else (0 if abs(j-4)<2 else -60*(1 if j>4 else -1)))
            go=max(0,g-OFF)*3.; antsad(m,(bx+go,0,bz),g,j,2.6*(1-.12*mv),yaw,sad,ho*(1-mv*.6))
    # the sandwich
    if g>=HAND:
        a=sm((g-HAND)/14.); up=sm((g-LFT)/8.); go=max(0,g-OFF)*3.; bp=V(lp((-40,92,60),(-4,1,112),sm((g-HAND-8)/16.)))+V(go,(20+1.2*math.sin(g*1.5))*up,0); breadj(m,bp,rot(8,3*math.sin(g*.9)*up,2*math.sin(g*.7)*up),1.15)
    # hers
    X=-66; cr=sm((g-HAND+10)/12.)*(1-sm((g-JOY+2)/14.)); Rg=rot(26); W=lambda v:tuple(Rg.T@(V(v)-V(X,0,44))); hp=W(V(lp((-40,92,60),(-4,1,112),sm((g-HAND-8)/16.)))+V(-14,5,4)) if HAND-4<=g<JOY+4 else None
    G(m,X,44,26,root=(0,83-34*cr,0),pel=(0,10*cr,0),che=(0,6+34*cr,0),hea=(-10*(g<HAND)+6,2+4*(g<HAND)-10*cr,0),Ra=lp((-8,16,0),(-9,14,-20),cr),La=lp((8,16,0),(9,16,18),cr),Rh=hp if hp else (-24,79,6),Lh=(24,79,6) if not(SAD<=g<HAND) else (30,92,22),Rk='pinch' if hp else 'relax',Rf=(.6,-.4,.7) if hp else (0,-1,.2),Rp=(0,-1,0) if hp else (1,0,.1),Lk='relax' if not(SAD<=g<HAND) else 'open',Lf=(0,-1,.2) if not(SAD<=g<HAND) else (.6,.1,.8),Lp=(-1,0,.1) if not(SAD<=g<HAND) else (0,1,.1),face=dict(eyes='zu',mouth='grit') if g<16 else dict(mouth='o',mw=.8,look=(.3,-.6),brow=(1.8,1.8)) if g<SAD else dict(mouth='flat',mw=.7,look=(.2,-.8),brow=(1.9,.2)) if g<HAND else dict(mouth='smirk',look=(.2,-.8),brow=(.8,1.4)) if g<LFT else dict(mouth='grins',look=(.2+.6*sm((g-OFF)/30.),-.8),brow=(1.4,1.6)),brv=[(-3*i,-12*i,-3) for i in(1,2,3)])
    WF(m,74,0,-16,'wf',g=g,jam=0,root=(0,94,0),che=(0,8+10*(SAD<=g),0),hea=(-14,6+18*sm((g-FL)/10.),0),look=(-.2,-.5),brow=(1.8,1.8) if g<PUT else (1.,1.4),Rh=(-46,86,26),Lh=(46,86,26),tail=.4,wag=.8*(g>=PUT),ears=(.4,.4) if g<20 else (1.,1.),smile=1. if g>=PUT else 0,eyes='zu' if g<14 else None); cat(m,dict(o=(-150,0,30),yaw=36,k=1.,g=g,tail=.5,face=dict(open=.55,look=(.4,-.2),pup=.5)))
    im=show(im,m,CJ13,LK(pal=pal,lw=5.)); im=lay(im,fx)
    fx=Fx(); PUT+4<=g<PUT+12 and [fx.ink([(CJ13.pr(V((j-4)*27,34,104))[0][0]+dx,CJ13.pr(V((j-4)*27,34,104))[0][1]-10),(CJ13.pr(V((j-4)*27,34,104))[0][0]+dx*1.7,CJ13.pr(V((j-4)*27,34,104))[0][1]-34)],np.array([5.,1.5]),'#fff0c8') for j in range(9) for dx in(-14,0,14)]; im=lay(im,fx); return gr(im)
# ------------------------------------------------------------------ thank you very much
CJ14=Cam((-4,118,340),(-2,90,0),50)
@shot('j14',282)
def j14(f):
    """now that he knows it works"""
    g=two(f); LK9,LKE,RE,CP,BOW,HI_,FO=14,48,54,80,96,118,146; DG=FO+32; CL=DG+30; AN=CL+10; UP=CL+30; im=bg('jq14',lambda c:olib(c),CJ14).copy(); m=Mod(); m0=Mod(); T=[bl((g-FO-6)/8.),bl((g-FO-15)/8.),bl((g-FO-24)/7.)]; gg=min(g,FO); X,Z=-70,30; WX=52
    # he says it the way wolves say it
    a=sm((gg-LK9+6)/6.)*(1-sm((gg-LKE)/6.)); u=bl((gg-LK9)/float(LKE-LK9)); bw=sm((gg-BOW)/9.); co=sm((gg-CP)/8.); kk=7*math.exp(-(gg-HI_)/3.) if gg>=HI_ else 0
    q=dict(root=(0,90-6*bw,0),che=(-34,20*a+34*bw-kk,0),hea=(-56+14*bw,14*a+6-26*u*a+20*bw-kk*.6,0),g=gg,jam=0,look=(-.2,-.3),brow=(1.2,1.6),smile=1.,tail=.4,wag=.8,Rh=(-46,86,26),Lh=(44,88,26),cap=0 if co>.55 else 1,spec=1,pup=.9)
    if gg>=CP: q.update(Rh=lp(lp((-46,86,26),(-16,206,10),sm((gg-CP)/7.)),(-20,96,46),sm((gg-CP-9)/8.)),Rk='claw' if co<.6 else 'fist',Rf=(.3,.8,-.2) if gg<CP+9 else (.4,.2,.8),Rp=(0,-.6,-.7))
    if gg>=HI_: q.update(eyes='zu' if gg<HI_+10 else None)
    Rg=rot(40); face0=V(X,0,Z)+Rg@V(9,121,20)
    if a>.02:
        L=wolf(wpl(q,WX,0,0),Mod(),'x')[1]; tgt=V(lp(tuple(face0+V(0,-9,0)),tuple(face0+V(-2,24,-6)),sm(u))); loc=lambda P:V(L['Rh'].T@(V(P)-L['hc'])); st=V(0,-13,36); t3=loc(tgt); en=loc(tgt+V(-1,6,-1)); q['tongue']=[tuple(st*(1-a)+p*a) for p in(st+(t3-st)*.3+V(0,-6,0),st+(t3-st)*.66+V(0,-7,0),t3,en)]; q['jaw']=.6*a; q['look']=(-.3,-.1); q['open']=.7
    T_=WF(m0,WX,0,0,'wf',**q); hd_=V(WX,0,0)+V(q['Rh'])
    if co>.55: m0.ell(hd_+V(-2,4,8),rot(0,20,30),(13,9,12),FRL,'cph','c',None,0); [m0.ell(hd_+V(-2,4,8)+rot(0,20,30)@V(math.sin(b)*13,-5,math.cos(b)*12),np.eye(3),(5,4,3),FRL,'cph',('f',b),None,0) for b in np.linspace(0,6.283,10)[:-1]]
    b=V(T_['h'](0,19,13.5)); Q=T_['Rh']@rot(0,-34,0)
    if gg>=HI_: m0.box(b,Q,(10.4,5.,1.3),.6,INKR,'mk','m',None,0); m0.box(b+Q@V(0,0,.5),Q,(8.6,3.4,1.2),.5,WLF,'mk','n',None,0); [m0.box(b+Q@V(x9,0,1.),Q,(1.0,1.9,1.),.3,INKR,'mk',('d',x9),None,0) for x9 in(-5.4,-1.8,1.8,5.4)]
    if g<FO: im=show(im,m0,CJ14,LK(pal=PALN,lw=5.))
    else: q_,cx,cy=folded('st8',m0,CJ14,T)
    Yg=40; W=lambda v:tuple(Rg.T@(V(v)-V(X,0,Z))); rs=(26,96,20); up_=(28,150,6); hit=HI_-4<=g<HI_+6; r1=W(b+V(-9,12,4)); hb=lp(rs,up_,sm((g-HI_+18)/10.)) if g<HI_-4 else lp(up_,r1,bl((g-HI_+4)/4.)) if g<HI_+6 else lp(r1,rs,sm((g-HI_-6)/9.)); wet=LK9+4<=g; pu=9*u*a
    G(m,X,Z,Yg-8*sm((g-DG)/8.),root=(0,83+2*a*u,0),che=(0,6-4*a+10*hit,0),hea=(0,4-pu*1.6+(8 if g>=DG else 0),-7*a*u),Lh=hb,Lk='fist' if g>=HI_-22 or g<0 else 'relax',Lf=(-.2,-.2,1) if hit else (0,.2,.9),Rh=(-24,80,8) if not(RE+2<=g<RE+20) else (-12,122+3*math.sin(g*.9),26),Rk='relax',Rf=(0,-1,.2) if not(RE+2<=g<RE+20) else (.6,.6,-.2),Rp=(1,0,.1) if not(RE+2<=g<RE+20) else (.2,0,-1),face=dict(mouth='flat',mw=.7,look=(.5,.5),brow=(1.2,1.6)) if g<LK9 else dict(eyes='zu',mouth='grit',mw=1.1,brow=(1.6,1.6)) if g<LKE+4 else dict(mouth='flat',mw=.8,look=(0,0),brow=(.2,.2),open=.6) if g<RE+20 else dict(mouth='smirk',look=(.5,.4),brow=(1.,1.5)) if g<HI_-14 else dict(mouth='zunge',look=(.4,.1),brow=(-.2,1.2)) if g<HI_+4 else dict(mouth='smirk',look=(.4,.1),brow=(1.4,1.4)) if g<FO else dict(mouth='grins',look=(.4,-.3) if g<DG else (.3,-.8),brow=(1.4,1.6)),brv=[(-3*i,-13*i+3*a*i,-3) for i in(1,2,3)])
    if g>=HI_-22: fd=nz(V(.1,-.92,-.1) if hit else V(.2,-.8,.5)); stampv(m,V(X,0,Z)+Rg@V(hb)+fd*(8 if hit else 3),frame(-fd,(0,0,1)),1.05)
    # the book, and the people who are taking it
    o9=1-bl((g-CL)/4.); go=max(0,g-UP)*3.1; lf=sm((g-UP+6)/6.); bo=V(-18+go,(9+1.*math.sin(g*1.4))*lf,92); tome(m,tuple(bo),rot(4,0,1.6*math.sin(g*.7)*lf),o9,1.25,c=VLVD)
    if g>=AN:
        for j in range(8): ap=sm((g-AN-j)/16.); tx=bo[0]-4+j*5.2-go*0; tz=86+(14 if j%2 else -4); sx=-250 if j%2 else 250; x=lerp1(ap,sx,tx-go)+go; antsad(m,(x,0,tz),g,j,1.9,90 if g>=UP-6 or j%2 else -90,0.,4*abs(math.sin(g*.6+j))*(1-ap))
    cat(m,dict(o=(-164,0,74),yaw=36,k=1.02,g=g,tail=.5,face=dict(open=.6 if g<DG else .55,look=(.4,.2) if g<DG else (.6,-.3) if g<UP+20 else (.9,-.3),pup=.5),hea=(10,-6 if g<DG else 8,0))); im=show(im,m,CJ14,LK(pal=PALN,lw=5.)); fx=Fx()
    if g>=FO:
        if g<DG: im=paste(im,q_,cx,cy,0,1.)
        elif g<CL-2: uu=(g-DG)/float(CL-2-DG); e=sm(uu); tb=CJ14.pr(V(-6,22,92))[0]; im=paste(im,q_,cx+(tb[0]-cx)*e+60*math.sin(uu*6)*(1-uu),cy+(tb[1]-cy)*e**1.4-150*math.sin(uu*math.pi),300*e,1-.70*e)
    if HI_<=g<HI_+9: t=(g-HI_)/9.; s=CJ14.pr(b)[0]; [fx.ink([(s[0]+math.cos(a_)*(70+90*t),s[1]+math.sin(a_)*(70+90*t)),(s[0]+math.cos(a_)*(120+150*t),s[1]+math.sin(a_)*(120+150*t))],np.array([9.,2.])*(1-t)+1,'#ff8a80') for a_ in np.linspace(.2,6.4,11)]
    if LK9+6<=g<LKE and (g//4)%2==0: s=CJ14.pr(face0+V(0,-9+30*u,0))[0]; [fx.ink([(s[0]+math.cos(a_)*44,s[1]+math.sin(a_)*40),(s[0]+math.cos(a_)*72,s[1]+math.sin(a_)*66)],np.array([5.,1.5]),'#d8ecff') for a_ in(-2.8,-2.2,2.6)]
    if LKE<=g<RE+22: s=CJ14.pr(face0)[0]; [fx.blob([(s[0]+dx+r_*math.cos(c_),s[1]+dy+((g-LKE)*1.6+i*17)%70+r_*1.3*math.sin(c_)) for c_ in np.linspace(0,6.283,10)[:-1]],'#cfe6fa',220) for i,(dx,dy,r_) in enumerate(((-34,-10,6),(22,6,5),(40,-26,5.4)))]
    CL+3<=g<CL+14 and dusty(fx,CJ14,(4,6,108),(g-CL-3)/11.,.6,8,3); im=lay(im,fx); s1,s3=shake(f,HI_,8,7),shake(f,CL+3,7,6); return gr(im,(s1[0]+s3[0],s1[1]+s3[1]))
# ------------------------------------------------------------------ breakfast in bed
@shot('j15',200)
def j15(f):
    """he's not hungry"""
    g=two(f); IN=14; ARR=70; SEE=84; HID=112; PK=150; PEEK=164; hd9=sm((g-HID)/7.); pk=sm((g-PEEK)/8.); tb=.5+.5*math.sin(g*.5)
    qy=(232*hd9-34*pk*0)*1.; look=(-.2+.3*math.sin(g*.08),.1) if g<SEE else (-.7,-.8); im,T8,cam=bedwith(qy,g=g,che=(0,4-2*math.sin(g*.12),0),hea=((6*math.sin(g*.06) if g<SEE else -26),2+(8 if g>=SEE else 0),2),look=look,brow=(1.,1.4) if g<SEE else (2.,2.),pup=.9 if g<SEE else .4,smile=1. if g<SEE else 0,eyes='zu' if g<IN+30 else None,happy=1 if g<IN+30 else 0,ears=(1.,1.) if g<HID else (1-.5*hd9,1-.5*hd9))
    fx=Fx(); x=-90+ (600)*bl((g-IN)/float(ARR-IN)); yb=996
    for c9 in(0,):
        mm(fx,x+130 if 0 else x,yb,g,.92,'walk' if g<ARR else 'stand',1,INKB) if 0 else mm(fx,x,yb,g if g<ARR else 0,.92,'walk',1,INKB); lift=sm((g-ARR)/8.); tx,ty=x+44,yb-62-70*lift; fx.ink([(tx-34,ty),(tx+40,ty)],np.array([6.,6.]),INKB); fx.ink([(tx-22,ty+20-6*lift),(tx-34,ty+2)],np.array([4.,4.]),INKB)
        tq=[(tx-20,ty-3),(tx-20,ty-18),(tx+22,ty-18),(tx+22,ty-3)]; fx.blob(tq,'#e8d0a0'); fx.ink(tq+[tq[0]],3.6,INKB); fx.blob([(tx+1+17*math.cos(a),ty-19+5*math.sin(a)) for a in np.linspace(0,6.283,13)[:-1]],'#c81c3c')
    sdog(fx,x-92,yb-7*abs(math.sin(g*.5))*(g<ARR),g,.8,1,INKB,1); im=lay(im,fx)
    z=1.06+.10*sm(g/90.); im=cv2.warpAffine(im,np.float32([[z,0,900*(1-z)],[0,z,980*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); c=bl((g-188)/8.)
    if c>0: fx=Fx(); a=math.cos(c*3.14159); X=960-880*a; fx.poly([(960,-30),(X,540-600),(X,540+600),(960,1110)],'#d8c8ac' if a>0 else '#8a1c34'); im=lay(im,fx)
    return gr(im)
# ------------------------------------------------------------------ and the jar back, washed
def crbook(m,o,R,k=1.,tag='cb'):
    """somebody had a box of twelve"""
    tome(m,tuple(o),R,0,1.15*k,tag,GLB,t=1.3); f=lambda x,z,y=17.2:V(o)+R@V(x,y,z)*k; [m.chain([f(3+4.1*i,-12+(8 if i%2 else 0)+2*(i%3)) for i in range(6)],[1.5*k]*6,WSP,tag+'s','a',None,0,1.,.5,R[:,1]),m.chain([f(4+3.6*i,2+(9 if i%2 else 0)) for i in range(6)],[1.4*k]*6,INKR,tag+'s','b',None,0,1.,.5,R[:,1]),m.chain([f(12+6*math.cos(a),4+6*math.sin(a),18.) for a in np.linspace(0,9,16)],[1.2*k]*16,LMPG,tag+'s','c',None,0,1.,.5,R[:,1])]
def flake9(m,p,R,k=1.,tag='flk'):
    for i in range(6):
        d=R@V(math.cos(i*1.0472),math.sin(i*1.0472),0); n=R@V(-math.sin(i*1.0472),math.cos(i*1.0472),0); mt=(WSP,WSP,FRL,FRL,FRL,WSP)[i]; m.cone(V(p),V(p)+d*8*k,.9*k,.8*k,mt,tag,('a',i),None,0); [m.cone(V(p)+d*5*k,V(p)+d*7.4*k+n*s*2.8*k,.7*k,.6*k,mt,tag,('b',i,s),None,0) for s in(-1,1)]
CJ16=Cam((-84,154,104),(-88,122,-170),45)
@shot('j16',276)
def j16(f):
    """it's a very good jar"""
    g=two(f); ARR,SET,SAL,LV,DROP=46,54,70,92,146; FLK=164; LAND=226; im=onwall(odesk(CJ16,-40.-(g/24.),1.,top=0),CJ16,1); m=Mod(); X=-140; dr=bl((g-DROP)/7.); wr=g<30
    look=(0,-.8) if g<34 else (.5,-.7) if g<DROP-2 else (-.8,-.5) if g<FLK+10 else (.3,.3) if g<LAND else (.8,-.2)
    G(m,X,-224,0,root=(0,83,0),che=(0,10+4*(SAL<=g<LV),0),hea=(0 if g<34 else 24 if g<DROP-2 else -30 if g<FLK+10 else 24,6 if g<34 else 8 if g<DROP-2 else 2 if g<FLK+10 else -4,0),Rh=(-16+3*math.sin(g*1.1)*wr,103,36),Rk='pinch',Rf=(.2,-.5,.8),Rp=(0,-1,-.3),Lh=(26,99,34) if not(SAL+4<=g<LV+8) else (22,122,30),Lk='relax' if not(SAL+4<=g<LV+8) else 'open',Lf=(-.4,-.2,1) if not(SAL+4<=g<LV+8) else (-.1+.3*math.sin(g*.8),1,.1),Lp=(0,-1,0) if not(SAL+4<=g<LV+8) else (0,0,1),face=dict(mouth='smirk',look=look,brow=(.4,1.)) if g<34 else dict(mouth='grins',mw=.8,look=look,brow=(1.6,1.6)) if g<DROP-2 else dict(mouth='o',wide=.7,look=look,brow=(1.9,1.7)) if g<FLK else dict(mouth='flat',mw=.8,look=look,brow=(1.2,1.8)),brv=[(3*i,-13*i,-3) for i in(1,2,3)])
    im=show(im,m,CJ16,LK(pal=PALN,lw=5.2)); im=odtop(im,CJ16); m=Mod(); m.box((X-4,97.6,-176),rot(4),(14,.6,10),.3,CRD,'cd','c',None,0); wr and pencil9(m,V(X,0,-224)+V(-16+3*math.sin(g*1.1),96,44),V(-.25,.8,-.3),.7); lampdesk(m)
    # four of them. one is in charge
    ax=lerp1(sm(g/float(ARR)),116,-64)+ (0 if g<LV else 3.4*(g-LV)); sl=sm((g-SAL)/4.)*(1-sm((g-LV+4)/4.)); hold=g<SET
    for j in range(4): dx=(-22,-8,8,24)[j]; antsad(m,(ax+dx+(6 if j==0 and not hold else 0),97.4,-126+(7 if j%2 else -4)),g,j,1.9,(-90 if g<SAL-6 else -40) if g<LV else 90,0.,2*abs(math.sin(g*.7+j))*(g<ARR or g>=LV)+3.4*sl*abs(math.sin((g-SAL)*.7)))
    jp=V(ax-1,97.4+9.6+.6*math.sin(g*1.4),-127) if hold else V(-67,97.4+6*(1-bl((g-SET)/4.)),-146); jamj(m,jp,1.05); g>=SET+6 and None
    if g>=DROP: o_=V(lp((-186,186,-236),(-216,97,-156),dr))+V(0,30*4*dr*(1-dr),0); crbook(m,o_,rot(16,60*(1-dr),0),1.)
    # it comes down slowly, as they do. half of it is orange
    cn=V(-27,131,-127); cpos=V(-22,97,-152)
    if g>=FLK: u=bl((g-FLK)/float(LAND-FLK)); p=V(lp((-190,132,-140),tuple(cn),u))+V(0,62*math.sin(math.pi*u**.8)*(1-u*.3),0)+V(9*math.sin(g*.13)*(1-u),4*math.sin(g*.21)*(1-u),0); flake9(m,p,rot(20*math.sin(g*.07),10,g*3.*(1-u)),1.25)
    lkc=(.0,0) if g<ARR-20 else (-.2,-.7) if g<LV+20 else (-.8,.1) if g<FLK else (lerp1(bl((g-FLK)/float(LAND-FLK)),-.9,0),lerp1(bl((g-FLK)/float(LAND-FLK)),.5,-.1)); c_=cat(m,dict(o=tuple(cpos),yaw=-8,k=1.04,g=g,tail=.5,face=dict(open=.55 if g<LAND else 1.,look=lkc,pup=.5 if g<LAND-20 else .9,mouth='cat'),hea=(-10 if DROP<=g<FLK+20 else 0,4 if g<FLK else -4,0)))
    im=show(im,m,CJ16,LK(pal=PALN,ground=97.3,lw=5.)); fx=Fx(); boom_(fx,CJ16,(-196,98,-140),g-DROP-7,.7); s=CJ16.pr(cn)[0]
    if LAND<=g<LAND+8: rays_(fx,s[0],s[1],g,9,54+8*(g-LAND),'#ffe0a0')
    im=lay(im,fx); p9=CJ16.pr(V(50,132,-158))[0]; im=glow(im,p9[0],p9[1],420,'#ffd084',.22)
    if g>=242: r_=keys(g,[(242,1800.),(256,150.,'out'),(266,150.),(273,0.,'in')]); M=np.zeros((H,W),np.uint8); r_>1 and cv2.circle(M,(int(s[0]*16),int((s[1]-20)*16)),int(r_*16),255,-1,cv2.LINE_AA,4); im=(im*(M[...,None]/255.)).astype(np.uint8)
    s2=shake(f,DROP+7,6,6); return gr(im,s2)
ORDO8='j1 j2 j3 j4 j5 j6 j7 j8 j9 j10 j11 j12 j13 j14 j15 j16'
if __name__=='__main__':
    t=0
    for n in ORDO8.split(): print(n,t,SH8[n][0],end=' | '); t+=SH8[n][0]
    print(t,t/24)
