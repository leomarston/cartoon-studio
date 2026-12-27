"""OVERDUE 3: dog-ear"""
from odhound import *
from ep6 import _bg
WO3={}
def shot(name,n):
    def d(fn): WO3[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
def ebook(m,o,R,ear=0.,k=1.25,tag='db',c=BTS):
    """his book. one corner turned down (0) or up (1)"""
    o=V(o); tome(m,o,R,0,k,c=c,tag=tag); e0=o+R@V(22*k+1.5,12.6*k/1.25,15*k); u=nz(R@V(.72,.10-.9*(1-ear),.72)); m.chain([e0-u*4,e0+u*8,e0+u*17+V(0,-4*(1-ear),0)],[8.6,7.4,2.4],c,tag,('ear',1),None,0,.42,1.,(0,1,0))
def softfog(im,L,c=(176,200,210),a=.8,bl_=16):
    """round things that are not balls: blurred together"""
    if not L: return im
    M=np.zeros((H//4,W//4),np.uint8)
    for x,y,r in L: r>1 and cv2.circle(M,(int(x*4),int(y*4)),int(r*4),255,-1,cv2.LINE_AA,4)
    M=cv2.resize(cv2.GaussianBlur(M,(0,0),bl_/4.),(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)[...,None]/255.*a; return np.clip(im*(1-M)+np.array(c,np.float32)*M,0,255).astype(np.uint8)
def fogpour(im,g,cam,src,seed=1,n=60,amt=1.):
    """over the edge and down, slowly"""
    rng=np.random.default_rng(seed); L=[]
    for i in range(n):
        t0=rng.uniform(0,70); sp=rng.uniform(.012,.02)
        if g<t0*.6: continue
        u=((g-t0*.6)*sp)%1.; dx=rng.uniform(-1,1); y=src[1]+4-(src[1]+4)*min(1,(u*1.45)**2.2); p=cam.pr(V(src[0]+dx*34*(1+u*1.3),max(3,y),src[2]+30*u+rng.uniform(-6,12)))[0]; r=(14+34*u+10*rng.random())*math.sin(math.pi*min(1,u*.9+.06))*amt; L.append((p[0],p[1],r))
    return softfog(im,L)
def fogfront(im,g,lev,a=.96,c=(168,192,203),seed=4):
    """right in front of us, up to this height on the screen"""
    if lev>H+120: return im
    rng=np.random.default_rng(seed); L=[]
    for i in range(26): x=((i*83+g*(1.4+.8*(i%3))*(1 if i%2 else -1))%(W+300))-150; L.append((x,lev+60+rng.uniform(-46,46)+10*math.sin(g*.07+i),rng.uniform(80,140)))
    M=np.zeros((H//4,W//4),np.uint8); [cv2.circle(M,(int(x*4),int(y*4)),int(r*4),255,-1,cv2.LINE_AA,4) for x,y,r in L]; y1=int(max(0,lev+70)/4); M[y1:]=255; M=cv2.resize(cv2.GaussianBlur(M,(0,0),9),(W,H)).astype(np.float32)[...,None]/255.*a; t=np.linspace(1.06,.86,H)[:,None,None]; return np.clip(im*(1-M)+np.array(c,np.float32)*t*M,0,255).astype(np.uint8)
FGR=lambda im,cam,g,d,h=70,s=3,n=2:fog(im,cam,g,d,h,s,lay_=n) if d>.02 else im
HATK=dict(R9=None)
def hatgirl(m,x,z,yaw=0,k=1.,tag='',hat=1,dy=0,**p):
    """her, and the hat. the head's own place comes back from the rig"""
    q=gplace(p,x,z,yaw); i0=m.snap(); girl(q,m,tag); 
    if dy: shiftm(m,i0,V(0,dy,0))
    if hat:
        d=[d_ for d_ in m.decals[i0[1]:]][0]; stalker(m,V(d['o'])+V(d['R'])@V(0,3.4,-.4),d['R'],1.27,tag+'dsk')
    return q
def catbowl(m,p,tag='ct',hat=1):
    """doctor"""
    i0=m.snap(); cat(m,p,tag); d=m.decals[i0[1]]; k=p.get('k',1.)
    if hat: f=lambda x,y,z:V(d['o'])+d['R']@V(x,y,z)*k; m.ell(f(0,13,0),d['R'],np.array((9.4,8.4,9.2))*k,TWDD,tag+'bh','c',None,0); m.cone(f(0,10.4,0),f(0,11.8,0),13.6*k,13.8*k,TWDD,tag+'bh','b',None,0,cap=.6*k); m.cone(f(0,11.8,0),f(0,14.2,0),9.8*k,9.7*k,INKR,tag+'bh','r',None,0,cap=.3*k)
# ------------------------------------------------------------------ fog
CP1=Cam((-10,86,262),(6,78,0),44)
@shot('x1',176)
def x1(f):
    """the weather comes out of a book"""
    g=two(f); a=bg('ow16',lambda c:olib(Cam((-60,96,300),(110,120,-600),50)),CO16); b_=bg('ox1d',lambda c:dark9(Cam((-60,96,300),(110,120,-600),50)),CO16); LO_=96; fl=1 if LO_<=g<LO_+2 or LO_+5<=g<LO_+7 or g>=LO_+11 else 0; im=(b_ if fl else a).copy(); pal=PALD if fl else PALN; dn=min(1.,max(0,g-34)/110.); im=fog(im,CO16,g,.62*dn,40+120*dn,1); m=Mod(); w=max(0,math.sin(g*.5))*(g<30)
    trolley(m,(46,0,-14),90,1.,0,g,1); ebook(m,V(30+1.6*math.sin(g*2.2)*w,83,2),rot(-14),.35+.4*w)
    lo=dn*30; ey=(.5,(0,0)) if g<22 else (.8,(.6,.6)) if g<52 else (.6,(.2,.9)) if g<96 else (1.,(0,0)) if g<112 else (.55,(0,0)); up=0 if g<120 else 1
    cat(m,dict(o=(-34,0,60),yaw=12 if g<96 else 0,k=1.1,g=g,tail=.7,face=dict(open=ey[0] if not 78<=g<81 else 0,look=ey[1],pup=.5 if g<96 else .8),hea=(0,-6 if g<22 else 8 if g<96 else 0,0)))
    im=show(im,m,CO16,LK(pal=pal,lw=5.)); im=fogpour(im,g-20,CO16,(50,90,16),1) if g>20 else im
    # and slowly he goes under
    k=dn; im=fog(im,CO16,g*1.2,.95*k,14+120*k,5,(158,182,194),2) if k>.05 else im
    if g>=112: im=fogfront(im,g,1240-880*sm((g-112)/30.));
    if g>=112: fx=Fx(); e=CO16.pr(V(m.decals[-1]['o'])+m.decals[-1]['R']@V(0,2.4,11)*1.1)[0]; o_=0 if 150<=g<153 else 1; [o_ and (fx.blob([(e[0]+s*30+math.cos(a_)*25,e[1]+math.sin(a_)*26) for a_ in np.linspace(0,6.283,17)[:-1]],'#ffe05a'),fx.blob([(e[0]+s*30+math.cos(a_)*8,e[1]+math.sin(a_)*20) for a_ in np.linspace(0,6.283,13)[:-1]],'#1a1020')) for s in(-1,1)] if g>=138 else None; im=lay(im,fx)
    return gr(im)
# ------------------------------------------------------------------ elementary
def stripes(g,c=('#d8a24a','#c98a34'),ang=.5,sp=5.):
    """a wall of slanting bands, as in every changing room of the nineties"""
    k=('strp',c); 
    if k not in _bg: x=np.arange(W+800)[None]+np.arange(H)[:,None]*ang; m=((x//130)%2)[...,None]; A=np.array(col3(c[0]),np.uint8); B=np.array(col3(c[1]),np.uint8); _bg[k]=np.where(m>0,A,B).astype(np.uint8)
    o=int(g*sp)%260; im=_bg[k][:,o:o+W].copy(); return im
CQ=Cam((0,132,150),(0,132,0),44)
@shot('x2',150)
def x2(f):
    """the case requires a hat"""
    g=two(f); cut=0 if g<36 else 1 if g<66 else 2 if g<96 else 3; t=g-(0,36,66,96)[cut]; m=Mod(); fx=Fx(); b9=1+.10*math.exp(-t/3.)*math.cos(t*1.2)
    if cut==0:                                                  # the hat, from above
        im=stripes(g); y=60*(1-bl(t/8.))**2; q=gplace(dict(face=dict(mouth='smirk' if t<22 else 'grins',look=(0,.4) if t<10 else (0,0),brow=(.2,1.) if t<18 else (-.8,1.)),Rh=(-16,152,18) if 8<=t<26 else (-26,90,8),Rk='pinch' if t<26 else 'relax',Rf=(.4,.7,.2) if t<26 else (0,-1,.2),hea=(0,-4,-4 if t>14 else 0)),0,0,-8); girl(q,m); d=m.decals[0]; stalker(m,V(d['o'])+V(d['R'])@V(0,3.4+y,-.4),d['R'],1.27*(b9 if t>=8 else 1.)); im=show(im,m,CQ,LK(lw=6.,ground=None)); s=CQ.pr(V(0,168,0))[0]; 8<=t<13 and ploing(fx,s[0],s[1],300,13,12)
    elif cut==1:                                                # the pipe
        im=stripes(g,('#5a9a8a','#468676'),-.5); q=gplace(dict(face=dict(mouth='flat',look=(-.3,-.2) if t<14 else (0,0),brow=(-.6,1.),open=.8),hea=(14,0,0),Rh=(-24,120,34),Rk='pinch',Rf=(.7,.5,.1)),0,0,10); girl(q,m); d=m.decals[0]; Rh=V(d['R']); hc=V(d['o']); stalker(m,hc+Rh@V(0,3.4,-.4),Rh,1.27); mo=hc+Rh@V(-1.5,-11.8,14)*1.24; dn_=Rh@V(-.45,-.35,.85); m.chain([mo,mo+dn_*10,mo+dn_*18+V(0,-3,0),mo+dn_*22+V(0,2,0)],[1.5,1.6,2.,2.6],WOODB,'pp','s',None,0); bw=mo+dn_*22+V(0,3,0); m.cone(bw,bw+V(0,11,0),4.6,6.2,WOODB,'pp','b',None,0,cap=1.,mat2=BLT); im=show(im,m,CQ,LK(lw=6.,ground=None)); s=CQ.pr(bw+V(0,14,0))[0]
        for i in range(6): u=((t*.045+i*.17)%1.); r=(14+34*((i*7)%5)/5.)*min(1,u*4); x=s[0]+46*math.sin(u*5+i*2)-40*u; y=s[1]-u*520; t>4 and u<.96 and (fx.ink([(x+math.cos(a)*r,y+math.sin(a)*r) for a in np.linspace(0,6.283,25)],5.,'#241a38'),fx.blob([(x+math.cos(a)*(r-2),y+math.sin(a)*(r-2)) for a in np.linspace(0,6.283,21)[:-1]],'#d8f4fa',120),fx.blob([(x-r*.36+math.cos(a)*r*.22,y-r*.4+math.sin(a)*r*.28) for a in np.linspace(0,6.283,9)[:-1]],'#ffffff'))
    elif cut==2:                                                # the lens
        im=stripes(g,('#8a6ab8','#7858a4')); u=sm(t/7.); q=gplace(dict(face=dict(mouth='smirk',look=(0,0),brow=(-.6,1.)),Rh=lp((-30,70,30),(-15,117,40),u),Rk='fist',Rf=(.1,1,.1)),0,0,0); girl(q,m); d=m.decals[0]; stalker(m,V(d['o'])+V(d['R'])@V(0,3.4,-.4),d['R'],1.27); L9=V(q['Rh'])+V(1,34,4); lens(m,L9,rot(0),.95); im=show(im,m,CQ,LK(lw=6.,ground=None)); s=CQ.pr(L9)[0]; r=CQ.F/((L9-CQ.p)@CQ.f)*12.4*.95
        if t>=6:                                                # what is behind it, three times as large
            Z=2.6; ey=CQ.pr(V(d['o'])+V(d['R'])@V(-5.2,-3.4,14)*1.24)[0]; m2=Mod(); girl(q,m2); im2=show(stripes(g,('#8a6ab8','#7858a4')),m2,CQ,LK(lw=4.,ground=None)); A=cv2.warpAffine(im2,np.float32([[Z,0,s[0]-ey[0]*Z],[0,Z,s[1]-ey[1]*Z]]),(W,H),flags=cv2.INTER_LINEAR); M=np.zeros((H,W),np.uint8); cv2.circle(M,(int(s[0]*16),int(s[1]*16)),int(r*16),255,-1,cv2.LINE_AA,4); a=M[...,None]/255.; im=(im*(1-a)+A*a).astype(np.uint8); fx.ink([(s[0]+math.cos(a)*r*.8,s[1]+math.sin(a)*r*.8) for a in np.linspace(-2.6,-1.7,9)],np.sin(np.linspace(0,math.pi,9))*9+.4,'#ffffff',220)
        if 7<=t<12: ploing(fx,s[0],s[1],r+40,13,11)
    else:                                                       # and one for the doctor
        im=stripes(g,('#c8505a','#b4404e')); y=60*(1-bl(t/7.))**2; C=Cam((0,46,150),(0,42,0),40); p=dict(o=(0,0,0),yaw=0,k=1.25,g=g,sq=1-.10*max(0,1-abs(t-8)/4.),face=dict(open=.6 if t<8 else 0. if t<11 else .5,look=(0,.8) if t<8 else (0,0),pup=.5),tail=.5); catbowl(m,p,hat=t>=7)
        if t<7: d=m.decals[0]; q9=dict(p); m3=Mod(); catbowl(m3,p); f0=[c for c in m3.P if c.mat in(TWDD,INKR)]; 
        im=show(im,m,C,LK(lw=6.,ground=None))
        if t<7: m4=Mod(); hc=V(m.decals[0]['o'])+V(0,y,0); k=1.25; m4.ell(hc+V(0,13,0)*k,np.eye(3),np.array((9.4,8.4,9.2))*k,TWDD,'bh','c',None,0); m4.cone(hc+V(0,10.4,0)*k,hc+V(0,11.8,0)*k,13.6*k,13.8*k,TWDD,'bh','b',None,0,cap=.6*k); im=show(im,m4,C,LK(lw=6.,ground=None))
        s=C.pr(V(0,76,0))[0]; 7<=t<12 and ploing(fx,s[0],s[1],250,13,12)
    im=lay(im,fx)
    if t<2 and cut: im=cv2.addWeighted(im,.6,np.full_like(im,255),.4,0)
    return gr(im,(0,0),.10)
# ------------------------------------------------------------------ footprints
CO3A=Cam((40,84,270),(4,62,0),50)
def coatw(g,bt=22,amp=1.): return dict(Ra=(-7,15+9*max(0,math.sin(g/bt*6.283))*amp,16*math.cos(g/bt*6.283)*amp),La=(7,15+9*max(0,-math.sin(g/bt*6.283))*amp,-16*math.cos(g/bt*6.283)*amp))
@shot('x3',214)
def x3(f):
    """a very large clue"""
    g=two(f)
    if g<112:                                                  # the first one
        d=bg('ox3a',lambda c:dark9(Cam((60,96,300),(-60,70,-600),50)),CO3A).copy().astype(np.float32); PR=((-150,-150,20),(-40,-60,28),(6,64,24)); [paw9(d,Cam((60,96,300),(-60,70,-600),50) if 0 else CO3A,x,z,180-a,106) for x,z,a in PR]; im=np.clip(d,0,255).astype(np.uint8); im=fog(im,CO3A,g,.40,60,2); m=Mod()
        a=sm((g-6)/26.); b=sm((g-60)/9.); X=lp((210,0,0),(74,0,0),a)[0]; nod=4*math.sin(g*.3)*(g<36); q=dict(root=(0,72,0),pel=(-52,22,0),che=(-50,40,0),hea=(-44,20+nod,0),Rh=(-50,56,34),Rk='fist',Rf=(-.5,.6,.3),Lh=(-10,72,-24),Lk='relax',Ra=(2,15,18),La=(8,15,-14),Rft=(-60,0,0),Lft=(-40,0,0),Rkn=(-.8,0,.5),Lkn=(-.6,0,.6),face=dict(mouth='flat' if g<72 else 'o',look=(-.1,-.5) if g<72 else (.2,-.7),brow=(-.6,1.) if g<72 else (1.6,1.4),wide=0 if g<72 else .6),brv=[(6*i,-13*i,-6) for i in(1,2,3)]); hatgirl(m,X,20,0,**q); lens(m,V(X,0,20)+V(q['Rh'])+V(-16,20,10),rot(-34,10,34),1.1)
        # the doctor sits down in it, to compare
        cx=lp((-190,0,0),(4,0,0),sm((g-38)/20.))[0]; hp=abs(math.sin(g*.5))*5*(38<g<58); catbowl(m,dict(o=(cx,hp,66),yaw=70 if g<58 else 8,k=.86,g=g,tail=.5,face=dict(open=.55 if g<74 else 1. if g<96 else .5,look=(0,-.9) if 60<=g<96 else (0,0),pup=.5 if g<74 else .8),hea=(0,12*(60<=g<96),0)))
        im=show(im,m,CO3A,LK(pal=PALD,lw=5.)); im=FGR(im,CO3A,g,.40,44); return gr(im)
    t=g-112; C=Cam((-70,96,360),(56,214,-220),64); 
    if 'x3b' not in _bg:
        d=dark9(C).astype(np.float32); 
        for x,z,a in((20,170,60),(120,60,70),(214,-30,80)): paw9(d,C,x,z,180-a,96)
        pw=cached('odpawg',pawtex); 
        for y,z in((70,-110),(170,-60),(270,-130),(370,-80)): hang(d,C,'odpawg',pw,V(LW-1,y+46,z+46),V(0,0,-92),V(0,-92,0))
        for x,z in((210,-150),(110,-90),(10,-140),(-90,-80)): hang(d,C,'odpawg',pw,V(x+46,LH-1,z-46),V(0,0,92),V(-92,0,0))
        _bg['x3b']=np.clip(d,0,255).astype(np.uint8)
    im=fog(_bg['x3b'].copy(),C,g,.40,60,2); m=Mod(); u=bl((t-8)/50.); aim=lp((30,18,0),(24,-30,0),bl(u*2)) if u<.5 else lp((24,-30,0),(-10,-58,0),bl(u*2-1)); fz=t>=70
    # they follow it with their noses: along the floor, up the wall, over the ceiling ...
    q=dict(root=(0,82,0),pel=(150,0,0),che=(150-20*u,-22*max(0,u*1.6-.4)+0,0),hea=(150-110*u if 0 else 146+10*math.sin(u*3),aim[1],0),Rh=(18,120+30*u,-30),Rk='fist',Rf=(-.1,1,-.3),Lh=(-24,88,-10),brv=[(2*i,-13*i,3) for i in(1,2,3)],face=dict(mouth='o',look=(0,.6)))
    if fz: q.update(hea=(150,-14+6*math.sin(t*2.2),0),lag=(0,0,0)); sh=1.4*math.sin(t*2.6)
    else: sh=0
    hatgirl(m,-40+sh,70,0,**coatw(0),**{k_:v for k_,v in q.items()}); lens(m,V(-40+sh,0,70)+V(q['Rh'])+V(0,37,0),rot(160),1.); catbowl(m,dict(o=(-104-sh,0,86),yaw=168,k=.92,g=g,tail=.6 if not fz else 1.,puff=0 if not fz else .8,hea=(-10+20*u,-6-34*u,0),face={}))
    im=show(im,m,C,LK(pal=PALD,lw=5.)); im=FGR(im,C,g,.40,44)
    if t>=58:                                                  # ... and it comes down behind them
        a=sm((t-58)/20.); z=np.zeros((H,W),np.uint8); m2=Mod(); hound(dict(o=(0,0,0),yaw=180,k=1.,ears=(1.,0.)),m2); cel=draw(m2,Cam((0,140,420),(0,130,0),50),LK(ground=None))[0][...,3]; s=2.3; M=np.float32([[s,0,W*.46-W/2*s],[0,s,H*.86-H/2*s+(1-a)*900]]); sh_=cv2.warpAffine(cel,M,(W,H)); sh_=cv2.GaussianBlur(cv2.resize(sh_,(W//4,H//4)),(0,0),3); sh_=cv2.resize(sh_,(W,H)).astype(np.float32)[...,None]/255.*.55; im=(im*(1-sh_)+np.array((16,14,34),np.float32)*sh_).astype(np.uint8)
    return gr(im)
# ------------------------------------------------------------------ behind you
CP4=Cam((0,130,352),(0,166,-200),57)
def eyes9(im,cam,R9,k,op=1.,lookd=(0,0),fl=0):
    """two lights in the fog"""
    fx=Fx(); L=[cam.pr(R9['h'](s*13.5,8,24))[0] for s in(-1,1)]; r=np.linalg.norm(L[1]-L[0])*.30
    for p in L: im=glow(im,p[0],p[1],r*4.6,'#c8ffe2',.55*k*op)
    for s,p in zip((-1,1),L): E=[(p[0]+math.cos(a)*r,p[1]+math.sin(a)*r*.8*op) for a in np.linspace(0,6.283,19)[:-1]]; fx.blob(E,'#c8ffe2',int(255*k)); op>.3 and fx.blob([(p[0]+lookd[0]*r*.4+math.cos(a)*r*.24,p[1]+lookd[1]*r*.4+math.sin(a)*r*.42*op) for a in np.linspace(0,6.283,13)[:-1]],'#1a1426',int(255*k)); fx.poly([(p[0]-r*1.3,p[1]-r*(1.0 if s<0 else .45)*1.),(p[0]+r*1.3,p[1]-r*(.45 if s<0 else 1.)),(p[0]+r*1.3,p[1]-r*1.5),(p[0]-r*1.3,p[1]-r*1.5)],'#7f96a8',0)
    return lay(im,fx)
@shot('x4',206)
def x4(f):
    """do not turn round"""
    g=two(f); im=bg('ox4',lambda c:dark9(Cam((0,130,352),(0,166,-600),57)),CP4).copy(); TU=52; LE=84; HO=112; m=Mod(); br=math.sin(g*.14); rv=sm((g-HO+10)/12.); how=sm((g-HO)/7.)*(1-sm((g-176)/10.)); wv=how*math.sin(g*2.1)
    hp=dict(o=(16,0,-190),yaw=0,k=1.36,ears=(1.,0.),g=g,neck=-10-16*(1-how)+30*how,head=16-0*how-62*how,jaw=(.12+.05*br)*(1-how)+.95*how,brow=-1.*(1-how)+.6*how,eye=1.-.96*how,tail=.1,look=(0,-.5),bob=2*br); R9=hound(hp,m)[1]; im=glow(im,960,430,760,'#9fe8d8',.30*rv) if rv>0 else im
    im=show(im,m,CP4,LK(pal=PALD,lw=5.)); im=fog(im,CP4,g,.5,120,3)
    d=1-rv
    if d>.01: im=fogfront(im,g,-60+0*g,.93*d,(120,140,158),7); op=(0 if g<14 else sm((g-14)/6.)); op=op if not 40<=g<43 else .1; im=eyes9(im,CP4,R9,d,max(.05,op)) if op>0 else im
    # them
    m=Mod(); t=sm((g-TU)/18.); sh=1.3*math.sin(g*2.5)*(g<TU+30); blow=max(0,br)*(g<HO)*.6
    if g<HO-6: q=dict(root=(0,83,0),hea=(-150*t*.55,-4-26*t,0),che=(-60*t,0,0),face=dict(mouth='flat' if g<20 else 'welle' if t<.6 else 'o',look=(0,0) if g<24 else (-.9,.3),brow=(1.5,1.4),wide=.7,pin=1 if g>30 else 0),Rh=lp((-24,88,8),(-52,150,-14),sm((g-LE+10)/8.)),Rk='fist',Rf=(-.1,1,0),Lh=(24,88,8),brv=[((8+16*blow)*i,-13*i+4*blow*i,8*blow*i) for i in(1,2,3)])
    else: q=dict(root=(0,76,8*how),pel=(-150,0,0),che=(-160,-16*how,0),hea=(-170,-10*how,0),face={},Rh=(-34,150,20),Lh=(34,150,20),Rk='open',Lk='open',Rf=(-.3,1,.2),Lf=(.3,1,.2),Ra=(-14,15,16),La=(14,15,-8),brv=[(6*wv,-6*i*(1-how)+4*i*how,17*i*how+3) for i in(1,2,3)],sk=(0,0,14*how))
    hf=g<HO+8; q0=hatgirl(m,-46+sh+2*wv,66,0,hat=hf,**q); L9=V(-46,0,66)+V(q['Rh'])+V(0,36,-2); lens(m,L9,rot(-8),1.05) if g<HO-6 else None
    if not hf: u=(g-HO-8)/26.; d9=m.decals[0]; u<1 and stalker(m,V(d9['o'])+V(40*u,60*u*(1.6-u),150*u),rot(200*u,300*u,0),1.27)
    tc=sm((g-TU-6)/12.); bw=g<HO+14; catbowl(m,dict(o=(56-sh,0,84),yaw=-150*tc,k=1.0,g=g,tail=.8,puff=.3+.9*how,ear=.4+.6*how,face=dict(open=1. if g>=26 else .55,look=(0,0) if g<34 else (.9,.2),pup=.3),hea=(0,-24*tc,0),sq=1-.08*how),hat=bw)
    if not bw: u=(g-HO-14)/24.; u<1 and (m.ell((56+60*u,90+90*u*(1.5-u),84+150*u),rot(0,300*u),(9.4,8.4,9.2),TWDD,'fl','c',None,0),m.cone((56+60*u,87+90*u*(1.5-u),84+150*u),(56+60*u,88.4+90*u*(1.5-u),84+150*u),13.6,13.8,TWDD,'fl','b',None,0,cap=.6))
    im=show(im,m,CP4,LK(pal=PALD,lw=5.2)); fx=Fx()
    if LE<=g<HO-6:                                             # what the lens says is behind them
        s=CP4.pr(L9)[0]; r=CP4.F/((L9-CP4.p)@CP4.f)*12.4*1.05; E=[(s[0]+math.cos(a)*r,s[1]+math.sin(a)*r) for a in np.linspace(0,6.283,29)[:-1]]; z=Fx(); z.poly(E,'#241a38'); [z.poly([(s[0]-r+2*r*i/5.,s[1]-r*.9),(s[0]-r+2*r*(i+1)/5.,s[1]-r*.9),(s[0]-r+2*r*(i+.5)/5.,s[1]+r*(.10+.22*(i%2)))],'#fbf6ea') for i in range(5)]; [z.poly([(s[0]-r+2*r*(i+.5)/5.,s[1]+r),(s[0]-r+2*r*(i+1.5)/5.,s[1]+r),(s[0]-r+2*r*(i+1.)/5.,s[1]+r*(.30-.1*(i%2)))],'#fbf6ea') for i in range(4)]; M=np.zeros((H,W),np.uint8); cv2.circle(M,(int(s[0]*16),int(s[1]*16)),int(r*16),255,-1,cv2.LINE_AA,4); a=M[...,None]/255.; im=(im*(1-a)+lay(im,z)*a).astype(np.uint8)
    if how>.2:                                                 # the sound of it
        c=CP4.pr(R9['mouth'])[0]
        for i in range(6): r=((g*15+i*170)%1020)+60; al=int(190*(1-r/1080.)*how); fx.ink([(c[0]+math.cos(a)*r*1.25+7*math.sin(a*14+g),c[1]+math.sin(a)*r+7*math.cos(a*12+g)) for a in np.linspace(0,6.283,61)],8*(1-r/1300.),'#dffff2',al)
        for i in range(8): b=(g*1.4+i*31)%46; x=(-1 if i%2 else 1)*(262-b*3); y=300-.5*b*b*.5-i*8; b<34 and y>4 and None
    im=lay(im,fx); im=fog(im,CP4,g*1.3,.5,56,5,lay_=2); return gr(im,shake(f,HO,16*how+.01,80) if how>.05 else (0,0))
# ------------------------------------------------------------------ run
@shot('x5',168)
def x5(f):
    """he comes after them. or does he just run"""
    g=f; v=15.; z=-1150+v*g; cam=sideD(z-10,150,-284,55,1.4*math.sin(g*.3)); im=dark9(cam); m=Mod(); BU=(38,92,136); hit=max([0]+[1-abs(g-t)/7. for t in BU]); sh=math.sin(g*.9); TH=108
    fallbooks(m,g,-1050,1250,5,20); hx=74+96*max([0]+[math.sin(math.pi*bl((g-t+14)/22.)) for t in BU]); hp=dict(o=(hx,0,z-176),yaw=0,ph=g/12.,g=g,k=1.16,ears=(.9,.12+.12*abs(sh)),neck=-6,head=-2+10*sh,tilt=24*math.sin(g*.45),turn=26*math.sin(g*.45),jaw=.35+.25*abs(sh),eye=.35 if hit>.3 else 1.,brow=1.2,tail=.35,wag=.2); hound(hp,m)
    zg=z+150; trolley(m,(0,2.4*abs(math.sin(g*.9)),zg+62),180,1.,3*math.sin(g*.8),g,1,roll=2*math.sin(g*.6)); th=sm((g-TH)/8.); q=pushpose(g,13,30,1.6)
    if g<TH: lb=sm((math.sin(g*.11)-.2)*3); q.update(Rh=(-12,95,28),Lh=(12,95,28),Rk='fist',Lk='fist',Rf=(0,.2,1),Lf=(0,.2,1),hea=(-130*lb,-22,0),face=dict(mouth='schrei' if g<92 else 'grit',brow=(1.6,1.2) if g<92 else (-1.2,1.),look=(0,0),wide=.6))
    else:                                                       # there is one thing they all understand
        b=bl((g-TH-12)/6.); q.update(Lh=(12,95,28),Lk='fist',Lf=(0,.2,1),Rh=lp(lp((-12,95,28),(-34,140,-44),th),(-20,150,58),b),Rk='fist' if b<.6 else 'open',Rf=lp((0,1,-.2),(0,.4,1),b),hea=(0,-18,0),face=dict(mouth='grins',brow=(-1.2,1.),look=(0,.2)))
    G(m,0,zg,0,**q); hz=zg+62; catbowl(m,dict(o=(0,82+2.4*abs(math.sin(g*.9)),zg+76),yaw=-150 if g<TH-6 else -30,k=.98,g=g,puff=.6,ear=.5,tail=.8,face=dict(open=1.,pup=.3 if g<TH else .5,look=(0,.2),mouth='cat')),hat=0)
    if g>=TH:                                                   # a rolled-up map
        if g<TH+16: H9=V(0,0,zg)+V(q['Rh']); ax=nz(V(0,.35,1)) if g<TH+12 else nz(V(0,-.2,1)); a_,b_=H9-ax*34,H9+ax*34
        else: u=(g-TH-16); c=V(-8,150+9*u-.42*u*u,zg+58+20*u); an=u*.5; ax=V(0,math.sin(an),math.cos(an)); a_,b_=c-ax*34,c+ax*34
        m.cone(a_,b_,5.4,5.4,SAIL,'map','r',None,0,cap=.6); m.cone(a_+(b_-a_)*.46,a_+(b_-a_)*.54,5.8,5.8,INKR,'map','b',None,0,cap=.3)
    im=show(im,m,cam,LK(pal=PALD,lw=4.6)); im=fog(im,cam,g,.42,50,3,lay_=2) if 0 else im; fx=Fx(); streaks(fx,g,0,9,'#c8d0ff',52,3,(300,1100))
    for t in BU:
        if t<=g<t+9: s=cam.pr(V(230,150,z-150))[0]; ploing(fx,s[0],s[1],80+6*(g-t),9,9)
    for d,o in((0.,0),(.13,1),(.42,2),(.56,3)):
        a=(g/12.-d)%1.
        if a<.4: s=cam.pr(V(hx,3,z-176+(-60 if o<2 else 40)-v*a*12))[0]; r_=26*math.sin(math.pi*a/.4)+6; puffs(fx,[(s[0]+k_*r_*1.3,s[1]-abs(k_)*4,r_*(1-.3*abs(k_))) for k_ in(-1,0,1)],('#8a90c0','#4a4a80'))
    sk=(0,0)
    for t in BU: q_=shake(f,t,12,9); sk=q_ if abs(q_[0])+abs(q_[1])>.01 else sk
    return gr(lay(im,fx),sk)
# ------------------------------------------------------------------ good boy
CP6=Cam((-30,124,340),(24,150,-120),55)
SIT9=[(-24,0,40,0),(24,0,42,0),(-34,0,4,0),(34,0,4,0)]
def sitp(**k): return {**dict(F=SIT9,pit=36,bob=-34,neck=-14,head=50),**k}
def bigshelf(m,o,R,tag='bs'):
    """a stick"""
    f=lambda x,y,z:V(o)+R@V(x,y,z); m.box(f(0,0,-13),R,(150,42,1.6),1,BTSD,tag,'k',None,0); [m.box(f(0,y,0),R,(150,2.4,15),1,BTS,tag,('h',y),None,0) for y in(-42,0,42)]; [m.box(f(x,0,0),R,(2.6,43,15),1,BTS,tag,('v',x),None,0) for x in(-150,-50,50,150)]; rng=np.random.default_rng(8); cs=(INKR,GLB,BLT,LMPG,COT,TG2,CDGD,SKT); n=0
    for y0 in(-39,3):
        x=-146
        while x<142: w=rng.uniform(5,9); h_=rng.uniform(13,18); (m.box(f(x+w,y0+h_,2),R,(w*.92,h_,10),1.,cs[n%8],tag+'b',(y0,n%60),None,0) if not(40<x+w<60 or -60<x+w<-40) else None); x+=2*w+rng.uniform(0,2); n+=1
@shot('x6',260)
def x6(f):
    """fetch"""
    g=two(f); im=bg('ox6',lambda c:dark9(Cam((-30,124,340),(24,150,-700),55)),CP6).copy(); im=fog(im,CP6,g,.45,70,3); AR=48; DP=70; ST=84; PA=150; m=Mod(); fx=Fx(); X,Z=-150,40
    # them first: is he gone?
    lk=(.7,.1) if g<AR else (.5,.6) if g<DP else (.6,.6); q=dict(root=(0,83,0),pel=(40,0,0),che=(40,0,0),hea=(30 if g<AR else 34,0 if g<AR else -10,0),face=dict(mouth='flat' if g<28 else 'o',look=lk,brow=(1.,1.2) if g<DP+14 else (1.5,1.5),wide=.2 if g<AR else .6),Rh=(-24,86,10),Lh=(24,86,10),brv=[(-3*i,-13*i,-3) for i in(1,2,3)])
    if g>=PA+30: q.update(face=dict(mouth='flat',mw=.8,look=(.5,.6),brow=(1.8,1.0)),che=(46,-4,0)); a=sm((g-PA-60)/8.); q.update(Lh=lp((24,86,10),(12,126,30),a),Lk='pinch' if a>.5 else 'relax',Lf=(-.6,.7,.3)) if a>0 else None
    hop=7*4*bl((g-DP)/9.)*(1-bl((g-DP)/9.)) if DP<=g<DP+9 else 0; G(m,X,Z,0,**{**q,'root':(0,83+hop,0),'Ra':(-7,16+hop,0),'La':(7,16+hop,0)}); cat(m,dict(o=(X+66,hop*1.4,Z+52),yaw=30,k=1.,g=g,tail=.5,ear=.0,face=dict(open=.55 if g<AR or g>ST+20 else 1.,look=(.6,.6),pup=.5),hea=(10,-20*(g>=AR),0)))
    # him, with half the library in his mouth
    HX,HZ=78,-110
    if g>=AR:
        u=bl((g-AR)/18.); z9=lp((-820,0,0),(HZ,0,0),1-(1-u)**1.5)[0]; carry=g<DP; 
        if u<1: hp=dict(o=(HX*u+20*(1-u),0,z9),yaw=-10,ph=g/11.,g=g,k=1.24,ears=(1.,.05),tail=.9,wag=1.,jaw=.35,neck=6,head=2,happy=1)
        elif g<ST: s=sm((g-DP)/9.); hp=dict(o=(HX,0,HZ),yaw=-16,g=g,k=1.24,ears=(1.,.05),tail=.9,wag=1.,jaw=.35+.2*s,neck=6-26*s*(1-sm((g-DP-6)/6.)),head=2+18*s*(1-sm((g-DP-6)/6.)),happy=1,F=[(-24,0,46,0),(24,0,52,0),(-22,0,-46,0),(22,0,-40,0)])
        else:
            s=sm((g-ST)/7.); pn=sm((g-PA)/6.); sc=math.sin(g*2.1)*pn; pant=.5+.5*math.sin(g*1.1)
            hp=sitp(o=(HX,0,HZ),yaw=-16,g=g,k=1.24,ears=(1.-.35*pn,.05+.05*abs(sc)),tail=.7*(1-pn)-.7*pn,wag=1.*(1-pn),jaw=(.30+.14*pant)*(1-pn)+.08*pn,tongue=(1.)*(1-pn),happy=1-pn>.5,eye=1. if pn<.5 else .3 if int(g/7)%3 else .1,brow=0 if pn<.5 else 2.,look=(-.5,-.4),turn=-14+0*pn,tilt=-16*(1-pn)*sm((g-ST-22)/8.)+30*pn+5*sc,head=48+10*pn,neck=-14-8*pn)
            if pn>.4: b9=.5+.5*math.sin(g*.9); hp['F']=[(-24,0,40,0),(30+8*b9,104+26*b9,34,-60),(-34,0,4,0),(34,0,4,0)]        # it hurts just there
            if s<1: hp['bob']=-34*s; hp['pit']=36*s
        R9=hound(hp,m)[1]
        if carry: bigshelf(m,V(R9['mouth'])+V(0,-2,-2),rot(-10+0*u,0,4*math.sin(g*.6)))
        else: d=bl((g-DP)/8.); y=max(44,float(R9['mouth'][1]) if d<=0 else 210-166*d*d); bigshelf(m,(HX-6,y+1.5*max(0,6-abs(g-DP-10)),HZ+138),rot(-10,-90*0,0)); 
        if g>=PA+10: 
            t=((g-PA-10)%30)/30.; s_=CP6.pr(R9['earL'])[0]; [fx.ink([(s_[0]+math.cos(a)*(46+60*t),s_[1]+math.sin(a)*(40+52*t)) for a in np.linspace(a0,a0+.7,7)],np.sin(np.linspace(0,math.pi,7))*6*(1-t)+.3,'#ff8a7a') for a0 in(-2.6,-1.7,-.8)]
    im=show(im,m,CP6,LK(pal=PALD,lw=4.9)); 
    if DP+7<=g<DP+30: im=softfog(im,[(CP6.pr(V(HX-6+x,8,HZ+160))[0][0],CP6.pr(V(HX-6+x,8,HZ+160))[0][1]-10*math.sin(x)-2*(g-DP),(56+2.4*(g-DP))*(1-(g-DP-7)/24.)) for x in range(-170,171,28)],(170,176,206),.85)
    im=FGR(im,CP6,g,.4,46)
    # she looks at that through the lens
    if g>=PA+76:
        k=sm((g-PA-76)/7.); c=(int(W*.36),int(H*.47)); r=390*k; Z9=2.6; s_=CP6.pr(R9['earL'])[0]; A=cv2.warpAffine(im,np.float32([[Z9,0,c[0]-s_[0]*Z9+30],[0,Z9,c[1]-s_[1]*Z9-60]]),(W,H),flags=cv2.INTER_CUBIC); M=np.zeros((H,W),np.uint8); r>2 and cv2.circle(M,(c[0]*16,c[1]*16),int(r*16),255,-1,cv2.LINE_AA,4); a=M[...,None]/255.; im=(im*(1-a)+A*a).astype(np.uint8); fx.ink([(c[0]+math.cos(a)*r,c[1]+math.sin(a)*r) for a in np.linspace(0,6.283,61)],40.*k,'#241a38'); fx.ink([(c[0]+math.cos(a)*r,c[1]+math.sin(a)*r) for a in np.linspace(0,6.283,61)],27.*k,'#d8a24a'); fx.ink([(c[0]+math.cos(a)*r*.84,c[1]+math.sin(a)*r*.84) for a in np.linspace(-2.7,-1.7,13)],np.sin(np.linspace(0,math.pi,13))*16*k+.4,'#ffffff',200)
    return gr(lay(im,fx),shake(f,DP+7,20,14))
# ------------------------------------------------------------------ one corner
def cornerpic(up):
    """his book from above. the corner at the bottom right: 0 turned in, 1 flat"""
    if 'cb0' not in _bg:
        P=Pt(W,H,600); P.fill(R(0,0,W,H),'#8a2434','#5c1a30',tex=.09); P.fill([(430,70,1),(1390,70,1),(1390,1010,1),(430,1010,1)],'#8a5a3c','#5c3a34',tex=.07,line=8); P.fill([(500,130),(1320,130),(1320,950),(500,950)],'#7a4a34',line=3); P.fill([(512,142),(1308,142),(1308,938),(512,938)],'#8f5e40','#6a4234',tex=.06,line=3)
        P.fill(ring_(910,470,150,40),'#e8b84a','#a8703a',line=5); P.fill([(910-86,500,1),(910-60,420),(910-80,370,1),(910-34,398),(910+10,392),(910+30,350,1),(910+48,402),(910+92,440),(910+96,470),(910+40,486),(910+30,540),(910+44,570,1),(910-60,570,1),(910-52,530)],'#5c3a34',line=0) ; [P.fill(R(470,y,56,26),'#e8b84a','#a8703a',line=4) for y in(210,840)]; _bg['cb0']=P.out()[:,:,:3].copy()
    im=_bg['cb0'].copy(); L=250.; X,Y=1390,1010; u=max(0.,min(1.15,up)); fx=Fx()
    if u<1.0:                                                  # the triangle is somewhere else
        fx.poly([(X+12,Y-L),(X+12,Y+12),(X-L,Y+12)],'#6e1f30'); fx.poly([(X+12,Y-L),(X+4,Y-L),(X-L,Y+4),(X-L,Y+12)],'#5a1828'); a=math.pi*(1-u); c=math.cos(a)                                                   # 1 = flat, -1 = folded over
        tip=(X-L/2+(L/2)*c,Y-L/2+(L/2)*c); lift=26*math.sin(a); tip=(tip[0]-lift*.2,tip[1]-lift*1.4); fx.poly([(X,Y-L),tip,(X-L,Y)],'#b07a58' if c<0 else '#8a5a3c'); fx.ink([(X,Y-L),tip,(X-L,Y)],7.); fx.ink([(X,Y-L),(X-L,Y)],4.,'#3a2430')
    else: fx.ink([(X-20,Y-L+20),(X-L+20,Y-20)],3.4,'#5c3a34')
    return lay(im,fx)
def hand2(im,x,y,press,arm=(900,700),col_=CDG):
    """her finger, from below right"""
    cam=Cam((0,0,300),(0,0,0),40); k=cam.F/300.; m=Mod(); P=V((x-W/2)/k,-(y-H/2)/k,10-4*press); m.chain([P+V(46,-58,14),P+V(22,-26,12),P+V(6,-6,8),P],[12,8.4,7.2,6.4],SKIN,'f','f',None,0); m.chain([P+V(60,-50,10),P+V(44,-26,6),P+V(34,-20,2)],[9,7.6,6.4],SKIN,'f2','f',None,0); m.cone(P+V(48,-62,12),P+V(96,-128,0),15,20,CDG,'s','s',None,0,cap=2,mat2=CDGD); return show(im,m,cam,LK(lw=6.,ground=None))
CP7=Cam((56,196,130),(66,206,-120),50)
def headshot(im,g,ear,**k):
    m=Mod(); R9=hound(sitp(**{**dict(o=(40,0,-190),yaw=8,g=g,k=1.4,ears=(.95,ear),jaw=.12,brow=1.6,tail=0,look=(.0,-.2)),**k}),m)[1]; return m,R9
@shot('x7',226)
def x7(f):
    """up. down. up. down"""
    g=two(f)
    # what the finger does: (from, to, value)
    E9=[(0,.0),(34,.0),(44,1.0),(58,1.0),(62,.0),(92,.0),(98,1.),(108,1.),(111,0.),(124,0.),(128,1.),(134,1.),(136,0.),(146,0.),(149,1.),(153,1.),(155,.0),(226,.0)]; u=float(np.interp(g,[a for a,_ in E9],[b for _,b in E9])); vis=sm((g-14)/8.)*(1-sm((g-158)/8.))
    # which half of the picture: book, dog, book, dog
    CUT=((0,48,'b'),(48,82,'d'),(82,100,'b'),(100,226,'d')); sc=[c for a,b,c in CUT if a<=g<b][0]
    if sc=='b': im=cornerpic(u); a=math.pi*(1-u); c=math.cos(a); tx=1390-125+125*c-10; ty=1010-125+125*c-10-34*math.sin(a); im=hand2(im,lp((1900,1500),(tx,ty),vis)[0],lp((1900,1500),(tx,ty),vis)[1],1.) if vis>.02 else im; s=1.+.25; im=cv2.warpAffine(im,np.float32([[s,0,1300*(1-s)],[0,s,900*(1-s)]]),(W,H),flags=cv2.INTER_LINEAR); return gr(im)
    im=bg('ox7',lambda c:dark9(Cam((-20,150,330),(60,170,-700),50)),CP7).copy(); im=fog(im,CP7,g,.4,90,3); ear=u*.95+.02; bon=.10*math.sin(g*1.4)*(1 if any(0<=g-t<10 for t in(62,111,136,155)) else 0); up=u>.6; bl_=1. if not any(t<=g<t+3 for t in(70,118)) else .1
    ps=sm((g-160)/8.); lx=(.9,.7) if up and g<160 else (0,-.1) if g<160 else (-.9,-.4) if g<186 else (0,-.2); m,R9=headshot(im,g,max(0.,ear+bon),tilt=(-14 if up else 12)*(1-ps)+2*math.sin(g*.2),brow=2.0 if not up else 1.,eye=bl_,look=lx,jaw=.05 if g<160 else .1,happy=up,turn=-12*ps)
    im=show(im,m,CP7,LK(pal=PALD,lw=5.8)); fx=Fx(); s=CP7.pr(R9['earL'])[0]
    for t in(44,98,128,149):
        if t<=g<t+4: ploing(fx,s[0],s[1]-30,96,9,8)
    im=lay(im,fx)
    # below, small, the two who are doing it
    m=Mod(); q=dict(root=(0,66,0),pel=(120,24,0),che=(130,26,0),hea=(136 if g<160 else 40,-20 if not (g%200)>176 else 0,0),Rh=(26,70+14*u,-28),Rk='pinch',Rf=(-.2,-.2,-1),Lh=(-22,64,-26),Lk='relax',Ra=(-10,15,18),La=(12,15,-6),brv=[(2*i,-12*i,8*i) for i in(1,2,3)],face=dict(mouth='o' if g<160 else 'flat',look=(-.4,.7) if g<160 else (.4,-.4),brow=(1.6,1.5),wide=.5)); 
    if g>=100 or sc=='d': G(m,-52,-34,0,**q); ebook(m,(-14,70,-74),rot(-20,-40,0),u,1.1); cat(m,dict(o=(8,54,-30),yaw=170 if g<166 else -30,k=.9,g=g,tail=.7,hea=(0,-22 if g<166 else 0,0),face=dict(open=.6 if g<188 else .35,look=(-.6,.2) if g<188 else (0,0))))
    im=show(im,m,CP7,LK(pal=PALD,lw=5.8,ground=None)); return gr(im)
# ------------------------------------------------------------------ something warm and heavy
CP8=Cam((-24,132,326),(20,104,-120),56)
@shot('x8',250)
def x8(f):
    """the cat is an iron"""
    g=two(f); im=bg('ox8',lambda c:dark9(Cam((-24,120,300),(24,120,-700),55)),CP8).copy(); im=fog(im,CP8,g,.42,70,3); m=Mod(); PU=34; SIT=58; UPE=132; w=sm((g-UPE-26)/8.); HX=70
    ear=0. if g<UPE else min(1.,1.12*bl((g-UPE)/4.)); nn=.10*math.sin((g-UPE)*1.2)*math.exp(-max(0,g-UPE)/7.) if g>=UPE else 0; ls=g>=UPE+10
    tw=(.9,.6) if UPE+12<=g<UPE+26 else (-.9,-.3) if UPE+26<=g<UPE+42 else (.0,-.5); hp=sitp(o=(HX,0,-130),yaw=-14,g=g,k=1.24,ears=(.96+.06*math.sin(g*.9)*ls,max(0.,ear+nn)),brow=1.8 if g<UPE else 0.,eye=1. if not any(t<=g<t+3 for t in(20,84,UPE+2)) else .1,look=(-.5,-.5) if g<UPE else tw,tilt=8*math.sin(g*.05) if g<UPE else (-12 if tw[0]>0 else 12)*(g<UPE+42),turn=-10 if g<UPE else 20*tw[0],jaw=.08 if g<UPE+44 else .5,tongue=0 if g<UPE+44 else 1.,happy=g>=UPE,tail=-.3 if g<UPE else .9,wag=0 if g<UPE+30 else 1.3); R9=hound(hp,m)[1]
    # the book lies on the floor. she has an idea, it is looking the other way
    bk_=V(-30,0,110); sq=sm((g-SIT)/4.); ebook(m,bk_,rot(-10),min(1.,(.0 if g<SIT else sq*.9)),1.3)
    cx=lp((-150,0,96),(8,0,128),sm((g-PU-8)/12.)); 
    if g<PU: C=(-150,0,96); cp=dict(o=C,yaw=40,face=dict(open=.5,look=(.5,.3)))
    elif g<SIT: t=(g-PU)/float(SIT-PU); C=V(*lp((-150,0,96),(8,14,128),sm((t-.25)/.6)))+V(0,66*math.sin(math.pi*bl(t*1.05)),0); cp=dict(o=C,yaw=10,face=dict(open=1.,look=(0,0),pup=.8),sq=1.14,paws=[tuple(V(C)+V(s*8,-6,14)) for s in(-1,1)],tail=-.4)
    else: b=math.exp(-(g-SIT)/4.)*math.cos((g-SIT)*1.1); pur=g>=SIT+26; C=(8,13,128); cp=dict(o=C,yaw=0,sq=1-.16*b+(.012*math.sin(g*2.6) if pur else 0),face=dict(open=.5 if not pur else (.0 if g<UPE+4 else .3),look=(0,0),mouth='cat'),tail=.5+.2*math.sin(g*.12))
    cat(m,{**dict(k=1.08,g=g),**cp}); GX=lp((-168,0,0),(-96,0,0),sm((g-PU+6)/10.))[0]*1. if g<SIT else -96
    if g<PU-8: q=dict(pel=(40,0,0),che=(44,8,0),hea=(20,8,0),face=dict(mouth='flat',look=(.5,-.6) if g<20 else (-.2,-.3),brow=(.8,1.2) if g<20 else (-.4,1.1)),Rh=(-14,122,24),Rk='point',Rf=(.5,.8,.1),Lh=(22,92,20))
    elif g<SIT: q=dict(pel=(60,10,0),che=(66,30,0),hea=(50,10,0),face=dict(mouth='grins',look=(.4,-.4),brow=(-.6,1.)),Rh=tuple(V(C)-V(GX,0,60)+V(-13,22,-2)),Lh=tuple(V(C)-V(GX,0,60)+V(13,24,-6)),Rk='open',Lk='open',Rf=(.5,.2,.8),Lf=(-.2,.2,.9))
    elif g<UPE: q=dict(root=(0,60,0),pel=(56,10,0),che=(56,16,0),hea=(40,16,0),Ra=(-12,15,20),La=(12,15,-18),face=dict(mouth='zunge' if g<SIT+22 else 'smirk',look=(.5,-.5),brow=(-.3,1.)),Rh=(-6,72,40),Lh=(24,70,32),Rk='relax',Lk='relax')
    else: j=9*abs(math.sin((g-UPE)*.32))*(g<UPE+34); q=dict(root=(0,83+j,0),Ra=(-7,16+j,0),La=(7,16+j,0),pel=(20,0,0),che=(16,-4,0),hea=(30,-10,0),face=dict(mouth='grins',look=(.5,.6),brow=(.4,1.2)),Rh=(-34,142,16),Lh=(34,142,16),Rk='fist',Lk='fist',Rf=(0,1,.1),Lf=(0,1,.1)) if g<UPE+36 else dict(pel=(20,0,0),che=(16,0,0),hea=(20,-8,0),face=dict(mouth='smirk',eyes='froh',look=(.5,.6),brow=(.4,1.2)))
    q.setdefault('brv',[(-3*i,-13*i,-3) for i in(1,2,3)]); G(m,GX,60,0,**q); im=show(im,m,CP8,LK(pal=PALD,lw=5.)); fx=Fx(); s=CP8.pr(R9['earL'])[0]
    if UPE<=g<UPE+6: ploing(fx,s[0],s[1]-20,130,13,11)
    if SIT<=g<SIT+4: s2=CP8.pr(V(8,10,140))[0]; ploing(fx,s2[0],s2[1],150,9,8)
    if g>=SIT+26 and g<UPE+20:                                 # one hears it all over the building
        for i in range(3): t=((g*.03+i/3.)%1.); s2=CP8.pr(V(8,44,136))[0]; [fx.ink([(s2[0]+math.cos(a)*(120+120*t),s2[1]+math.sin(a)*(90+90*t)) for a in np.linspace(a0-.35,a0+.35,8)],np.sin(np.linspace(0,math.pi,8))*6*(1-t)+.3,'#ffe9b0',int(230*(1-t))) for a0 in(0.,math.pi)]
    im=lay(im,fx)
    if ls: 
        e0=sm((g-UPE-10)/20.); im=glow(im,s[0],s[1],300,'#ffe9b0',.25*e0)
    return gr(FGR(im,CP8,g,.36,44),shake(f,SIT,6,6))
# ------------------------------------------------------------------ thank you
CP9=Cam((-30,124,300),(20,136,-120),55)
@shot('x9',188)
def x9(f):
    """he says it the only way he knows"""
    g=two(f); im=bg('ox9',lambda c:dark9(Cam((-30,124,300),(20,136,-700),55)),CP9).copy(); im=fog(im,CP9,g,.36,60,3); m=Mod(); L1,L2,CT=20,66,112; wv=math.sin(g*.9)
    up1=[sm((g-t)/6.)*(1-sm((g-t-14)/8.)) for t in(L1,L2)]; a=up1[0]+up1[1]; c_=sm((g-CT)/6.)*(1-sm((g-CT-16)/8.)); dn=sm((g-4)/10.); tr=(-26*(1-c_)-8*c_)
    hp=dict(o=(66,0,-150),yaw=-26*(1-c_)-14*c_,g=g,k=1.24,ears=(1.,1.),F=[(-24,0,52,0),(24,0,56,0),(-22,0,-46,0),(22,0,-40,0)],pit=-14*dn,bob=-10*dn,neck=-24*dn,head=6+18*(1-a)-30*a+(20*c_),turn=-6,jaw=.45,tongue=.9*(1-a-c_*.5),happy=1,tail=1.,wag=1.5,brow=.4,look=(-.4,-.4)); R9=hound(hp,m)[1]; X,Z=-104,44; GL=max(0,a)
    # the tongue is as wide as she is
    hdp=V(X,150,Z); mo=V(R9['mouth'])
    if a>.05: u=max([bl((g-t)/18.) for t in(L1,L2) if g>=t]+[0]); u=max([bl((g-t)/16.) for t in(L1,L2) if t<=g<t+24]+[0]); tip=V(*lp((X+34,92,Z+26),(X+22,196,Z+20),u)); m.chain([mo,(mo+tip)/2+V(0,-14,10),tip,tip+V(-6,10,-4)],[13,15,16,9],TNG,'tg','t',None,0,1.,.34,(0,0,1))
    if c_>.05: tip=V(*lp((8,40,104),(4,92,96),bl((g-CT)/16.))); m.chain([mo,(mo+tip)/2+V(0,-10,6),tip,tip+V(-4,8,-3)],[12,14,15,8],TNG,'tg','t',None,0,1.,.34,(0,0,1))
    lft=9*a; wet=g>L1+12; q=dict(root=(0,83+lft,0),Ra=(-7,16+lft*1.2,0),La=(7,16+lft*1.6,0),pel=(30,0,0),che=(30,-10*a,-6*a),hea=(20,-24*a,-10*a),Rh=(-40,126,14) if a>.2 else (-26,96,16),Lh=(40,122,14) if a>.2 else (26,96,16),Rk='open',Lk='open',Rf=(-.6,.8,.1),Lf=(.6,.8,.1),face=dict(mouth='schrei' if a>.3 else 'grins',eyes='zu' if a>.2 else None,look=(.4,.1),brow=(1.,1.2)),brv=[(-4*i-10*a*i,-13*i+13*a*i,-3) for i in(1,2,3)])
    i0=m.snap(); G(m,X,Z,0,**q)
    if wet:                                                   # licked hair stays up
        d=m.decals[i0[1]]; [lock(m,m.grp(),[V(d['o'])+V(d['R'])@V(x,12,2),V(d['o'])+V(d['R'])@V(x*1.1+2,24,3),V(d['o'])+V(d['R'])@V(x*.7+5,36+3*math.sin(g*.5+x),0)],5.,'gl',x,(0,0,0),mat=HRG) for x in(-6,0,6)]
    # the doctor's turn
    mh=sm((g-CT-10)/4.); C=(6,8*c_,96); i1=m.snap(); cat(m,dict(o=C,yaw=10,k=1.1,g=g,tail=.6,puff=.4*c_,sq=1+.12*c_,face=dict(open=.5 if g<CT-4 else 1. if g<CT+4 else .05 if g<CT+18 else .5,look=(.5,.4) if g<CT+18 else (0,0),pup=.5,mouth='cat' if g<CT+20 else 'sad'),hea=(0,-20*c_,-8*c_)))
    if mh>0: d=m.decals[i1[1]]; [lock(m,m.grp(),[V(d['o'])+V(d['R'])@V(0,9,z)*1.1,V(d['o'])+V(d['R'])@V(1,9+15*mh,z)*1.1,V(d['o'])+V(d['R'])@V(4,9+(26-abs(z-2)*.8)*mh+1.4*math.sin(g*.6+z),z-3)*1.1],5.2,'ctm',z,(0,0,0),mat=CATB) for z in(7,1,-5)]
    im=show(im,m,CP9,LK(pal=PALD,lw=5.1)); fx=Fx()
    # and the tail is a fan: everything that was lying about takes off
    r9=np.random.default_rng(4)
    for i in range(16): t=((g*.022+i/16.)%1.); s=1 if i%2 else -1; p=CP9.pr(V(66+s*(60+190*t),150+130*math.sin(t*3)+r9.uniform(-40,40),-260+60*t))[0]; q9=20*(1-.5*t); an=g*.3+i; g>8 and fx.poly([(p[0]+q9*(x*math.cos(an)-y*.5*math.sin(an)),p[1]+q9*(y*.7*math.cos(an)+x*math.sin(an))) for x,y in((-1,-1.3),(1,-1.3),(1,1.3),(-1,1.3))],'#f4e8cc',210)
    for t in(L1,L2,CT):
        if t+3<=g<t+14: s=CP9.pr(V(X+10,160,Z+20) if t!=CT else V(6,80,104))[0]; rng=np.random.default_rng(int(g)); [fx.blob([(s[0]+dx+math.cos(b)*r_,s[1]+dy+math.sin(b)*r_*1.2) for b in np.linspace(0,6.283,9)[:-1]],'#d8f4fa',230) for dx,dy,r_ in[(rng.uniform(-120,120),rng.uniform(-130,60),rng.uniform(4,11)) for _ in range(7)]]
    im=lay(im,fx); return gr(FGR(im,CP9,g,.32,40))
# ------------------------------------------------------------------ paper dog
CP10=Cam((-20,112,318),(16,96,-60),50)
@shot('x10',270)
def x10(f):
    """sit. down. good night"""
    g=two(f); HIT=44; FO=70; T=[bl((g-FO-6)/8.),bl((g-FO-15)/8.),bl((g-FO-24)/7.)]; DG=FO+34; IN=212; li=sm((g-HIT-4)/6.); a_=bg('ox10',lambda c:dark9(Cam((-20,112,318),(16,96,-700),50)),CP10); b_=bg('ox10l',lambda c:olib(Cam((-20,112,318),(16,96,-700),50)),CP10); im=warm(a_,b_,li).copy(); im=fog(im,CP10,g,.34*(1-sm((g-HIT)/60.)),50,3) if g<HIT+60 else im; pal=PALD if li<.5 else PALN; m=Mod(); X,Z=-108,40
    ly=dict(o=(92,-30*sm(g/12.),-60),yaw=-52,g=g,k=1.15,ears=(.95,.95),F=[(-24,26,92,0),(24,26,98,0),(-30,26,-20,0),(30,26,-16,0)],pit=4,bob=-46*sm(g/12.),neck=-34,head=26-6*(HIT-12<g<HIT+10),turn=0,jaw=.06 if g<HIT+6 else .4,tongue=0 if g<HIT+6 else .8,happy=1,tail=.8,wag=.9,look=(-.3,.4) if g<HIT else (-.4,.2),brow=.6,eye=.05 if HIT-3<=g<HIT+3 else 1.)
    m0=Mod(); R9=hound({**ly,'g':min(g,FO)},m0)[1]; bw=V(R9['h'](0,24,8))
    if g>=HIT: Hd=R9['Hd']; m0.box(V(R9['h'](0,24.6,7)),Hd@rot(0,-62,0),(13,5.4,1.2),.6,INKR,'mk','m',None,0); m0.box(V(R9['h'](0,25.1,7.3)),Hd@rot(0,-62,0),(11,3.7,1.1),.6,HND,'mk','n',None,0)
    if g<FO: im=show(im,m0,CP10,LK(pal=pal,lw=5.)); q_=None
    else:
        if 'st10' not in _bg: st=sticker(m0,CP10,LK(lw=5.)); ys,xs=np.where(st[...,3]>40); _bg['st10']=st; _bg['bx10']=(max(0,xs.min()-4),max(0,ys.min()-4),min(W,xs.max()+4),min(H,ys.max()+4))
        q_,cx,cy=foldpaint(_bg['st10'],_bg['bx10'],T)
    hb=lp((-24,96,16),(-28,140,-6),sm((g-HIT+18)/9.)) if g<HIT-4 else lp((-28,140,-6),tuple(bw-V(X,0,Z)+V(-10,12,4)),bl((g-HIT+4)/4.)) if g<HIT+14 else lp(tuple(bw-V(X,0,Z)+V(-10,12,4)),(-26,96,16),sm((g-HIT-14)/7.)); pt=6*math.sin(g*.7)*(HIT+22<g<FO)
    if HIT+22<g<FO: hl=tuple(bw-V(X,0,Z)+V(-20,14+0*pt,-14+pt))
    q=dict(pel=(56,0,0),che=(56,4,0),hea=(40,6 if g<FO+30 else 16,0),Rh=hb,Rk='fist',Rf=(.8,-.2,.1) if HIT-4<=g<HIT+14 else (0,.6,.6),Lh=(20,86,16),Lk='relax',face=dict(mouth='zunge' if g<HIT else 'smirk' if g<FO+30 else 'grins',look=(.5,-.2) if g<FO+34 else (.3,-.7),brow=(.2,1.) if g<HIT else (.6,1.2)),brv=[(-3*i,-13*i,-3) for i in(1,2,3)]); G(m,X,Z,0,**q); fd=nz(V(.55,-.8,-.1)); stampv(m,V(X,0,Z)+V(hb)+fd*(8 if HIT-4<=g<HIT+14 else 3),frame(-fd,(0,0,1)) if g<HIT+16 else rot(0),1.05)
    cl=bl((g-IN-14)/4.); ebook(m,(20,0,118),rot(6),1.,1.2) if cl>=1 else tome(m,(20,0,118),rot(6),1.-cl,1.2,c=BTS)
    cat(m,dict(o=(108,0,112),yaw=-34,k=1.02,g=g,tail=.5,face=dict(open=.55 if g<DG+40 else 1. if g<DG+66 else .5,look=(-.6,.4) if g<DG else (-.7,-.5),pup=.5,mouth='cat'),hea=(-14,-8 if g<DG else 10,0)))
    # what comes out of the folding still has a tail
    if DG<=g<IN+10:
        u=(g-DG)/float(IN-DG); P9=[(.0,(66,0,30),-60),(.28,(20,0,70),-40),(.42,(76,0,96),60),(.62,(80,0,100),60),(.86,(10,0,60),150),(1.,(24,0,112),120)]; px=[np.interp(u,[a for a,_,_ in P9],[b[k_] for _,b,_ in P9]) for k_ in(0,2)]; yw=np.interp(u,[a for a,_,_ in P9],[c for _,_,c in P9]); snf=.42<u<.62; hp_=0 if snf else 7*abs(math.sin(g*.62)); jp=0
        if g>=IN-8: t=(g-IN+8)/18.; jp=46*4*t*(1-t); px=[lp((px[0],0,0),(34,0,0),bl(t))[0],lp((px[1],0,0),(116,0,0),bl(t))[0]]
        if not(g>=IN+9): odog(m,(px[0],hp_+jp,px[1]),yw,1.0*(1 if g<IN else 1-.5*bl((g-IN)/10.)),g,snf)
    im=show(im,m,CP10,LK(pal=pal,lw=5.)); fx=Fx()
    if q_ is not None and g<DG+2: e=sm((g-DG+6)/7.); tb=CP10.pr(V(66,18,30))[0]; k=1-.78*e; im=paste(im,q_,cx+(tb[0]-cx)*e,cy+(tb[1]-cy)*e,180*e,k)
    if HIT<=g<HIT+6: s=CP10.pr(bw)[0]; ploing(fx,s[0],s[1],150,13,10)
    if DG<=g<DG+5: s=CP10.pr(V(66,20,30))[0]; ploing(fx,s[0],s[1],84,10,8)
    im=lay(im,fx)
    if IN+2<=g<IN+16: s=CP10.pr(V(30,6,118))[0]; im=glow(im,s[0],s[1],240,'#c8ffe2',.5*(1-(g-IN-2)/14.))
    return gr(im,shake(f,HIT,12,8) if g<100 else shake(f,IN+18,8,6))
def odog(m,o,yaw=0,k=1.,g=0,sniff=0,tag='og'):
    """folded out of one page. it still wags"""
    R_=rot(yaw); f=lambda x,y,z:V(o)+R_@V(x,y,z)*k; nd=6*math.sin(g*.8) if sniff else 0; st=math.sin(g*.62)*(0 if sniff else 1)
    m.cone(f(0,20,-13),f(0,22,12),8.6*k,10*k,PAGB,tag,'b',None,0,.5,1.,(0,1,0),cap=.4*k)
    for x,z,s in((-4,11,1),(4,11,-1),(-4,-11,-1),(4,-11,1)): m.cone(f(x,19,z),f(x,0,z+5*st*s),4.6*k,1.6*k,PAGB,tag,('l',x,z),None,0,1.,.34,R_[:,0],cap=.3*k)
    hc=f(0,33+nd*.4-(4 if sniff else 0),19+(4 if sniff else 0)); m.cone(f(0,24,11),hc,6.4*k,7*k,PAGB,tag,'n',None,0,.4,1.,(0,1,0),cap=.3*k); m.cone(hc,hc+R_@V(0,-5+nd,16)*k,8.*k,2.2*k,PAGB,tag,'h',None,0,.6,1.,(0,1,0),cap=.3*k)
    [m.cone(hc+R_@V(s*4,4,-2)*k,hc+R_@V(s*7,18,-6)*k,4.4*k,.4*k,PAGB,tag,('e',s),None,0,1.,.3,R_[:,2]) for s in(-1,1)]; wg=math.sin(g*1.5)*12; m.cone(f(0,24,-16),f(wg,40,-26),3.4*k,.6*k,PAGB,tag,'t',None,0,1.,.4,R_[:,2])
# ------------------------------------------------------------------ in the picture, and in the margin
def moor():
    """a hill, a moon, and somebody singing at it"""
    if 'moor' not in _bg:
        im,_=plate(0,0.,0); im=im.copy(); hs=cv2.cvtColor(im,cv2.COLOR_RGB2HSV); red=((hs[...,0]<8)|(hs[...,0]>168))&(hs[...,1]>120)&(hs[...,2]>70); red[90:1005,190:1735]=False; hs[...,0][red]=12; hs[...,1][red]=130; hs[...,2][red]=np.clip(hs[...,2][red].astype(int)*.8,0,255); im=cv2.cvtColor(hs,cv2.COLOR_HSV2RGB)
        x0,y0,x1,y1=1010,140,1700,950; w,h=x1-x0,y1-y0; Q=Pt(w,h,610); rng=np.random.default_rng(5); Q.fill(R(0,0,w,h),'#e6d6b2','#cbb48a',tex=.08); Q.fill(ring_(w*.66,h*.25,128,34),'#f8f0d8',line=3.4); [Q.line([(rng.uniform(0,w*.8),y),(rng.uniform(w*.2,w),y+rng.uniform(-3,3))],1.6,'#8f7a62') for y in np.linspace(20,h*.55,40)]
        Q.fill([(0,h*.70,1),(w*.2,h*.60),(w*.5,h*.66),(w*.8,h*.56),(w,h*.62,1),(w,h,1),(0,h,1)],'#b39c78','#8f7a62',tex=.06,line=3); Q.fill([(0,h*.86,1),(w*.3,h*.76),(w*.62,h*.74),(w,h*.84,1),(w,h,1),(0,h,1)],'#8a745c','#5a4840',tex=.06,line=3.4); [Q.line([(x,y),(x+rng.uniform(-8,8),y-rng.uniform(12,34))],1.8,'#4a3a3c') for x,y in zip(rng.uniform(0,w,70),rng.uniform(h*.84,h,70))]; im[y0:y1,x0:x1]=Q.out()[:,:,:3]
        cam=Cam((0,150,620),(0,150,0),44,shift=(388,40)); m=Mod(); IK=dict(inkpal()); IK.update({HND:('#6a5648','#3e3230',None),HNDD:('#4a3a3a','#2e2426',None),HNDL:('#8a745c','#5a4840',None),HGL:('#f8f0d8','#d8c6a2',None),TNG:('#a08a6c','#75624f',None),TTH:('#f8f0d8','#d8c6a2',None),NOS:('#2e2426','#1e181a',None)})
        hound(sitp(o=(-34,-14,0),yaw=52,k=.80,ears=(1.,1.),jaw=.75,neck=30,head=-40,eye=.1,brow=.6,tail=.5),m); i0=m.snap(); catbowl(m,dict(o=(78,-14,40),yaw=16,k=.80,face=dict(open=.5,look=(0,0),pup=.5),tail=.6)); im=show(im,m,cam,LL(pal=IK,lw=4.4,ground=-14.,light=(.4,.7,.5)))
        fx=Fx(); [fx.ink([(a,b),((a+c)/2,(b+d)/2),(c,d)],np.array([5.,5.,5.]),'#4a3a3c') for a,b,c,d in((x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0))]; _bg['moor']=lay(im,fx)
    return _bg['moor']
def margin(fx,x,y,g,k=1.,pose='walk',look=0,c='#4a5a8a'):
    """the man somebody drew next to page nine. a pencil line and a hat"""
    L=lambda P,w=4.2: fx.ink([(x+a*k,y-b*k) for a,b in P],w*k**.5,c); s=math.sin(g*.75); b=abs(math.cos(g*.75))*3; j=lambda q:q+1.1*math.sin(g*.9+q)
    if pose=='walk': A,B=(12*s,-12*s); L([(0,34+b),(A*.6,18+b),(A,0+3*max(0,s))]); L([(0,34+b),(B*.6,18+b),(B,0+3*max(0,-s))]); L([(0,60+b),(-9*s*look,48+b),(12*look-6*s,46+b)]); L([(0,60+b),(9*s*look,50+b),(-6*look+8*s,42+b)])
    elif pose=='stand': b=0; L([(0,34),(-5,18),(-7,0)]); L([(0,34),(5,18),(7,0)]); L([(0,60),(-9,50),(-8,38)]); L([(0,60),(9,50),(8,38)])
    elif pose=='hush': b=0; L([(0,34),(-5,18),(-7,0)]); L([(0,34),(5,18),(7,0)]); L([(0,60),(-9,50),(-8,38)]); L([(0,60),(13,60),(5,72)])
    elif pose=='climb': b=0; L([(0,34),(-9,24+5*s),(-6,10+7*s)]); L([(0,34),(9,24-5*s),(6,10-7*s)]); L([(0,60),(-10,70-6*s),(-7,84-8*s)]); L([(0,60),(10,70+6*s),(7,84+8*s)])
    L([(0,34+b),(1,48+b),(0,64+b)]); L([(math.cos(a)*10+0,75+b+math.sin(a)*10.5) for a in np.linspace(0,6.5,21)]); fx.blob([(x+(look*3.4-2.6+math.cos(a)*1.5)*k,y-(76+b+math.sin(a)*2.)*k) for a in np.linspace(0,6.283,8)[:-1]],c); fx.blob([(x+(look*3.4+3.+math.cos(a)*1.5)*k,y-(76+b+math.sin(a)*2.)*k) for a in np.linspace(0,6.283,8)[:-1]],c)
    L([(-15,85+b),(15,85+b)]); L([(-9,85+b),(-8,99+b),(8,99+b),(9,85+b)])
@shot('x11',176)
def x11(f):
    """and who is that"""
    g=two(f); im=moor().copy(); fx=Fx(); c0=(453,466); T_=lambda P_:P_
    fx.poly([(384,452),(520,440),(523,480),(387,492)],'#d8343c'); fx.poly([(394,460),(511,450),(513,472),(397,482)],'#fbf4e2'); [fx.poly([(403+i*18,461-i*1.6),(413+i*18,460-i*1.6),(414+i*18,474-i*1.6),(404+i*18,475-i*1.6)],'#d8343c') for i in range(6)]
    # he has been standing in the outer margin the whole time
    MX=1719; base=700
    if g<76: margin(fx,MX+3,base,g,1.15,'stand',0 if g<58 else -1)
    elif g<96: margin(fx,MX+3,base,g,1.15,'hush',-1)
    else:
        u=(g-96); y=base+230*0-u*7.4; 
        if y>70: margin(fx,MX+3,y+0,g,1.15,'climb',0)
    im=lay(im,fx); k=1.+.9*(E_('io',(f-26)/34.)-E_('io',(f-128)/22.)); im=cv2.warpAffine(im,np.float32([[k,0,1760*(1-k)],[0,k,(640 if g<96 else 640-300*sm((g-96)/40.))*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR); c=bl((g-158)/8.)
    if c>0:
        if 'grn' not in _bg: P_=Pt(W,H,470); P_.fill(R(0,0,W,H),'#3f8a6a','#2a5e54',tex=.08); _bg['grn']=P_.out()[:,:,:3].copy()
        im[:,:948]=_bg['grn'][:,:948]; fx=Fx(); a=math.cos(c*3.14159); kk=1+.25*math.sin(c*3.14159); X=960-880*a; fx.poly([(960,-30),(X,540-600*kk),(X,540+600*kk),(960,1110)],'#d8c8ac' if a>0 else '#8a5a3c'); fx.ink([(960,-30),(X,540-600*kk),(X,540+600*kk),(960,1110)],8.); im=lay(im,fx)
        if c>=1: fx=Fx(); E=[(1400+math.cos(a)*170,540+math.sin(a)*210) for a in np.linspace(0,6.4,33)]; fx.blob(E[:-1],'#e8b84a'); fx.ink(E,7.); im=lay(im,fx)
    return gr(im,shake(f,166,16,8))
CP12=Cam((-30,120,300),(6,112,0),46)
@shot('x12',250)
def x12(f):
    """only the cat has seen it"""
    g=two(f); im=bg('ox12',lambda c:olib(Cam((-50,116,300),(110,130,-600),50)),CP12).copy(); fx=Fx()
    # a pencil line runs along the shelves behind them, on the backs of the books
    WX=lambda t:(LW-3,0,0)
    def onwall(z,y): z=z+70; return CP12.pr(V(LW-2,y,z))[0],CP12.F/((V(LW-2,y,z)-CP12.p)@CP12.f)*.92
    if 24<=g<172:
        if g<96: z=-60-3.4*(g-24)*1.; y=151; p,k=onwall(z,y); margin(fx,p[0],p[1],g,k*.86,'walk',-1,'#e4ecff')
        elif g<126: z=-60-3.4*72; p,k=onwall(z,151+1.4*(g-96)); margin(fx,p[0],p[1],g,k*.86,'climb',0,'#e4ecff')
        elif g<150: z=-60-3.4*72; p,k=onwall(z,194); margin(fx,p[0],p[1],g,k*.86,'hush',-1,'#e4ecff')
        else: z=-60-3.4*72-4.4*(g-150); p,k=onwall(z,194); margin(fx,p[0],p[1],g,k*.86,'walk',-1,'#e4ecff')
        p0=p
    im=lay(im,fx); m=Mod(); trolley(m,(70,0,-30),90,1.,0,g,1); ebook(m,(54,83,-20),rot(-12),1.,1.2); al=g>=150
    # he pulled one out on his way: it falls
    if g>=126: u=bl((g-138)/14.); zb=10-3.4*72; y9=212-(206)*u*u if g>=138 else 212; bk9(m,(LW-14-10*min(1,(g-126)/10.)-24*u,max(5,y9),zb+24),rot(70,90*u,200*u) if u<1 else rot(40,90,0),TG2,1.1)
    tn=sm((g-154)/8.)*(1-sm((g-184)/8.)); q=dict(pel=(10,0,0),che=(10+30*tn,2,0),hea=(6+44*tn,2-6*tn,0),Rh=(-20,104+3*math.sin(g*.3)*(g<120),26),Lh=(18,100,24),Rk='pinch',Lk='relax',Rf=(.7,.2,.6),Lf=(-.7,.1,.5),face=dict(mouth='smirk' if g<154 else 'o' if g<184 else 'flat',look=(0,-.6) if g<154 else (.8,.1) if g<184 else (0,0),brow=(.3,1.) if g<154 else (1.4,1.4),mw=.7),brv=[(-3*i,-13*i,-3) for i in(1,2,3)]); G(m,-64,-6,0,**q)
    if g<154: lens(m,V(-64,0,-6)+V(q['Rh'])+V(6,34,6),rot(0,0,-12),.72)     # polishing it
    C=(16,0,74); fol=(.2,.3) if g<24 else (.9,.35) if g<96 else (.95,.75) if g<150 else (.9,.6) if g<172 else (0,0); op=.55 if g<24 else .9 if g<172 else .55 if g<214 else max(0.,.55-.55*sm((g-216)/8.)); cat(m,dict(o=C,yaw=-4+(24 if 24<=g<176 else 0),k=1.08,g=g,tail=.5+.3*math.sin(g*.13),face=dict(open=op if not 184<=g<187 else 0,look=fol,pup=.6 if g<176 else .45),hea=(0,(-8 if 24<=g<96 else -16 if g<172 else 0)*(g>=24),0)))
    im=show(im,m,CP12,LK(lw=5.)); fx=Fx()
    if 152<=g<166: p=CP12.pr(V(LW-50,8,10-3.4*72+24))[0]; im=softfog(im,[(p[0]+x,p[1]-6-(g-152)*1.4,(16+1.2*(g-152))*(1-(g-152)/14.)) for x in(-50,-20,14,44)],(190,170,160),.7)
    if g>=204:
        c=CP12.pr(V(C)+V(0,46,8))[0]; r=keys(g,[(204,1500.),(217,250.,'io'),(234,232.),(246,0.,'in')]); M=np.zeros((H,W),np.uint8); r>1 and cv2.circle(M,(int(c[0]*16),int(c[1]*16)),int(r*16),255,-1,cv2.LINE_AA,4); im=(im*(M[...,None]/255.)).astype(np.uint8)
    return gr(im)
ORDO3='x1 x2 x3 x4 x5 x6 x7 x8 x9 x10 x11 x12'
if __name__=='__main__':
    t=0
    for n in ORDO3.split(): print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
