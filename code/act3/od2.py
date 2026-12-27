"""OVERDUE 2: the last page"""
from odwater import *
from ep6 import _bg
WO2={}
def shot(name,n):
    def d(fn): WO2[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
BLU=GLB
def raft(m,x,z,yaw,h,g,load=1,tag='tr',amp=1.,dy=0):
    """the trolley, as a boat. gives the height of the deck"""
    b=3.*math.sin(g*.13+x*.01)*amp+dy; y=h-64+b; trolley(m,(x,y,z),yaw,1.,3.*math.sin(g*.11)*amp,g,load,roll=2.6*math.sin(g*.16+1)*amp,tag=tag); return y+82
def onhead(m,x,deck,z,g,face=None,yaw=0,k=.92,**p):
    """the only dry place"""
    cat(m,dict(o=(x,deck+160,z+1),yaw=yaw,k=k,g=g,tail=.7,face=face or dict(open=.5),**p))
def drip9(fx,cam,p,r=9,c='#bff2ec'): s=cam.pr(V(p))[0]; k=cam.F/((V(p)-cam.p)@cam.f)*.16*r; q=[(s[0]+math.sin(a)*k*(1-.55*max(0,math.cos(a))),s[1]-math.cos(a)*k*(1.5 if math.cos(a)>0 else 1.)) for a in np.linspace(0,6.283,17)[:-1]]; fx.blob([(x*1.+0,y) for x,y in q],'#241a38'); fx.blob([(s[0]+(x-s[0])*.76,s[1]+(y-s[1])*.76) for x,y in q],c)
def splash9(fx,cam,p,t,k=1.,n=11,seed=0):
    """water thrown up from p. t 0..1"""
    if not 0<=t<1: return
    rng=np.random.default_rng(seed); s=cam.pr(V(p))[0]; K=cam.F/((V(p)-cam.p)@cam.f)*k
    for i in range(n):
        a=-math.pi*(.08+.84*i/(n-1.)); v=rng.uniform(.7,1.2); x=s[0]+math.cos(a)*K*52*v*t; y=s[1]+math.sin(a)*K*92*v*t*(1-t)*2.2-K*4; r=min(15.,K*rng.uniform(2.4,6)*(1-t)**.6*min(1,t*5+.2)); r>2 and (fx.blob([(x+math.cos(b)*(r+3),y+math.sin(b)*(r+3)) for b in np.linspace(0,6.283,9)[:-1]],'#1d4a6a'),fx.blob([(x+math.cos(b)*r,y+math.sin(b)*r) for b in np.linspace(0,6.283,9)[:-1]],'#d8f8f4'))
    fx.ink([(s[0]+math.cos(b)*K*(20+60*t),s[1]+math.sin(b)*K*(6+16*t)) for b in np.linspace(0,6.283,25)],min(6.,max(1.,K*3.2*(1-t))),'#bff2ec')
def jet9(fx,a,b,w0,w1,g,cs=('#1d5a7a','#5fc4d0','#d8f8f4')):
    """a hose, more or less"""
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/(np.linalg.norm(b-a)+1e-6); n_=np.array([-d[1],d[0]]); L=np.linalg.norm(b-a); N=16
    for c,k in zip(cs,(1.,.82,.34)):
        U=[];Lw=[]
        for i in range(N): t=i/(N-1.); w=(w0+(w1-w0)*t)*k*(1+.12*math.sin(t*16-g*1.9)); p=a+d*L*t+n_*math.sin(t*5-g*.8)*w0*.12; U.append(p+n_*w); Lw.append(p-n_*w)
        fx.poly(U+Lw[::-1],c)
# ------------------------------------------------------------------ plip
CO1=Cam((-10,66,250),(0,62,0),40)
BGO=lambda c:olib(Cam((-60,96,230),(110,120,-600),50))
@shot('w1',168)
def w1(f):
    """something on the trolley is not quite dry"""
    g=two(f); im=bg('ow1',BGO,CO1).copy(); m=Mod(); trolley(m,(0,0,-10),90,1.,0,g,1); tome(m,(-24,83,-4),rot(-16),0,1.1,c=BLU); mv=sm((g-88)/8.); cx=-8-34*mv; T=[(16,30,-8),(48,60,-8),(100,112,-42),(140,150,-42)]
    fl=0; op=0.; lk=(0,.9); 
    for t0,t1,x in T: fl=max(fl,1-abs(g-t1-1)/4.) if g>=t1 else fl
    if g<30: op=0.
    elif g<60: op=1. if g<36 else .5
    elif g<88: op=.55; lk=(0,.9)
    elif g<112: op=.0 if g>=98 else .5
    else: op=.5; lk=(0,.9) if g<128 else (0,0)
    cat(m,dict(o=(cx,0,46),yaw=0,k=1.12,g=g,sq=1-.08*max(0,fl),tail=.25 if g<98 else .1,ear=.35 if g>=60 else 0,face=dict(open=op,look=lk,pup=.45,mouth='cat' if g<112 else 'sad'),hea=(0,-12*(op>.2)*(g<128),0)))
    im=show(im,m,CO1,LK(lw=5.)); fx=Fx()
    for i,(t0,t1,x) in enumerate(T):
        if g<t0-10: continue
        if i and i==2 and 0: x=x
        if g<t0: drip9(fx,CO1,(x,80,44),2+7*(g-t0+10)/10.)
        elif g<t1: u=(g-t0)/float(t1-t0); drip9(fx,CO1,(x,80-26*u*u,46),9)
        elif g<t1+10: splash9(fx,CO1,(x,54,52),(g-t1)/10.,.5,9,i)
    fx2=fx; s=CO1.pr(V(-24,84,30))[0]
    return gr(lay(im,fx))
# ------------------------------------------------------------------ do not open
CO2=Cam((0,128,190),(-2,126,0),41)
@shot('w2',196)
def w2(f):
    """she opens it a little. somebody looks out"""
    g=two(f); im=bg('ow2',lambda c:olib(Cam((-50,116,300),(90,140,-600),50)),CO2).copy(); m=Mod(); wet=g>=118; sh=0
    o1=sm((g-22)/6.)*(1-sm((g-58)/2.)); o2=sm((g-92)/3.)*(1-sm((g-128)/3.)); op=.16*o1+.42*o2; sh=(1.6*math.sin(g*2.3) if g>=146 else 0)*(1+ (g-146)/40. if g>=146 else 0)
    b0=V(26+sh,126,12); sq_=g>=150
    q=dict(root=(-34,83,0),pel=(62,0,0),che=(66,2,0),hea=(4,4,0),brv=[(-2*i,-13*i,-3) for i in(1,2,3)],face=dict(mouth='flat',look=(0,.05),brow=(.4,1.)),Rk='open',Lk='open')
    hR,hL=b0+V(-6,-22,27),b0+V(4,-22,-25)
    if 22<=g<58: q['hea']=(10+4*o1,8,0); q['face']=dict(mouth='flat' if g<34 else 'o',look=(0,0),brow=(1.0,1.2),wide=.4*(g>=34),mw=.8)
    elif 58<=g<92: q['hea']=(2 if g<72 else -40,0,0); q['face']=dict(mouth='flat',look=(0,.1) if g<72 else (-.2,0),brow=(1.4,.6),open=1.)
    elif 92<=g<130: q['che']=(66,-20*o2,0); q['hea']=(4,-14*o2,0); q['face']=dict(mouth='zu' if 0 else 'grit',eyes='zu',look=(0,0))
    elif 130<=g<150: q['hea']=(-46,4,0); q['face']=dict(dust=2,mouth='flat',look=(0,0),brow=(.2,.2))
    elif g>=150: q['che']=(66,10,0); q['hea']=(6,6,3*math.sin(g*1.7)); q['face']=dict(mouth='grit',brow=(1.4,1.),look=(0,.1),wide=.5)
    q.update(Rh=tuple(hR),Lh=tuple(hL),Rf=(.5,.8,-.3),Lf=(.5,.8,.3),Rp=(.1,.2,-1),Lp=(.1,.2,1)); girl({**gplace({},0,0),**q,'Ra':(-44,16,8),'La':(-26,16,-6),'Rft':(58,0,0),'Lft':(72,0,0),'Rkn':(1,0,.4),'Lkn':(1,0,-.2),'bagl':(0,0,0)},m)
    # the book, held upright, opening towards her
    e=op; A=rot(0,0,0); Rb=np.stack([V(0,1,0),V(1,0,0),V(0,0,1)],1)@np.eye(3); w_=22*1.7; 
    for s_,sg in((0,1),(1,-1)):                                # two boards hinged at the bottom
        a=sg*e*1.0; d_=V(math.sin(a),math.cos(a),0); nn=V(math.cos(a),-math.sin(a),0); c_=b0+V(0,-18,0)+d_*w_*.5+nn*sg*6.0; Fz=np.stack([nn,d_,V(0,0,1)],1); m.box(c_+nn*sg*2.6,Fz,(1.7,w_*.5+1.4,24),.8,BLU,'bk',('l',s_),None,0); m.box(c_-nn*sg*.6,Fz,(4.,w_*.5,22.4),.5,CRD,'bk',('p',s_),None,0)
    m.cone(b0+V(0,-19,-24),b0+V(0,-19,24),8.4,8.4,BLU,'bk','s',None,0,1.,.6,(0,1,0),cap=.6)
    cat(m,dict(o=(74,0,60),yaw=-50,k=1.05,g=g,face=dict(open=.55 if g<92 else 1.,look=(-.4,.9),pup=.45 if g<92 else .25),hea=(-10,-22,0),ear=.0 if g<92 else .7)); im=show(im,m,CO2,LK(lw=5.2)); fx=Fx(); mouth=CO2.pr(b0+V(0,18,16))[0]
    if o1>.3: im=glow(im,mouth[0],mouth[1],260,'#5fe0e8',.6*o1)
    if 32<=g<58:                                                # the eye
        k=sm((g-32)/4.)*(1-sm((g-56)/2.)); 
        for q_ in(0,): X,Y=mouth[0]+4,mouth[1]-6; op9=.12 if 45<=g<48 else 1.; fx.blob([(X+math.cos(a)*44*k,Y+math.sin(a)*38*k*op9) for a in np.linspace(0,6.283,17)[:-1]],'#241a38'); fx.blob([(X+math.cos(a)*38*k,Y+math.sin(a)*32*k*op9) for a in np.linspace(0,6.283,17)[:-1]],'#fff4c8'); op9>.5 and fx.blob([(X-13+(9 if g>=50 else 0)+math.cos(a)*16*k,Y+math.sin(a)*7*k) for a in np.linspace(0,6.283,13)[:-1]],'#2a1238')
    if o2>.4:                                                   # good evening
        hd=CO2.pr(V(-20,150,6))[0]; jet9(fx,mouth+[0,4],hd,24*o2,58*o2,g); rng=np.random.default_rng(int(g)); L=[(hd[0]-20+rng.uniform(-90,40),hd[1]+rng.uniform(-110,110),rng.uniform(16,46)) for _ in range(12)]; puffs(fx,L,('#e6fbf8','#8fd0d8'))
    if 128<=g<196:
        for i in range(5): t=((g*.045+i*.2)%1.); drip9(fx,CO2,(-34+13*(i-2),(108,96,120,92,110)[i]-60*t*t,20),4)
    if g>=150:
        for i in range(6): a=i*1.05+g*.5; s=CO2.pr(b0+V(4*math.cos(a),6*math.sin(a),16*math.cos(a*2)))[0]; r=60+30*math.sin(g*1.3+i); fx.ink([(s[0]+math.cos(a)*40,s[1]+math.sin(a)*44),(s[0]+math.cos(a)*(40+r),s[1]+math.sin(a)*(44+r)+10)],np.array([7.,1.]),'#bff2ec')
    return gr(lay(im,fx),shake(f,92,10,30) if g<130 else shake(f,146,3+(g-146)*.16,60) if g>=146 else (0,0))
# ------------------------------------------------------------------ under pressure
CO3=Cam((0,92,326),(0,112,0),52)
@shot('w3',118)
def w3(f):
    """a good place to sit"""
    g=two(f); im=bg('ow3',lambda c:olib(Cam((-50,96,360),(30,150,-600),56)),CO3).copy(); m=Mod(); UP=52; u=max(0,(g-UP)/1.); y=0 if g<UP else min(360,1.1*u**1.55); sq=.5+.5*math.sin(g*2.2); amp=0 if g<14 else (g-14)/38. if g<UP else 1.
    if g>=UP+4: y+=7*math.sin(g*.9)
    j=2.*amp*math.sin(g*2.6); hop=26*4*bl(g/10.)*(1-bl(g/10.)) if g<10 else 0
    b_=V(j,y+1,0); tome(m,b_+V(-15,0,0),rot(4+j,2*math.sin(g*1.9)*amp,3*math.sin(g*2.3)*amp),.0,1.4,c=BLU); sy=y+18+hop
    q=astride(root=(0,20+2*amp*sq,0),Ra=(-24,-2 if g<UP else -30-8*math.sin(g*.5),46 if g<UP else 34),La=(24,-2 if g<UP else -26+8*math.sin(g*.5),44 if g<UP else 36),Rft=(-16,0 if g<UP else 40,0),Lft=(16,0 if g<UP else 40,0),Rkn=(-.6,1,.4),Lkn=(.6,1,.4),che=(0,6-10*(g>=UP),2*math.sin(g*2.1)*amp),hea=(0 if g<UP else 10,-2 if g<UP else 24,2*math.sin(g*2.4)*amp),Rh=(-30,20,8) if g<UP else (-44,66+6*math.sin(g*.8),16),Lh=(30,20,8) if g<UP else (44,66-6*math.sin(g*.8),16),Rk='relax' if g<UP else 'open',Lk='relax' if g<UP else 'open',Rf=(0,-1,.2) if g<UP else (-.6,.8,.1),Lf=(0,-1,.2) if g<UP else (.6,.8,.1),face=dict(mouth='smirk' if g<24 else 'welle' if g<UP else 'schrei',look=(0,0) if g<UP else (0,-.9),brow=(.2,1.) if g<24 else (1.6,1.4),wide=0 if g<24 else .8,open=1.),brv=[(-3*i,-12*i,-4) for i in(1,2,3)])
    gy=(0,sy,0); Gat(m,gy,0,**q); cat(m,dict(o=(-96,0,40),yaw=34,k=1.05,g=g,sq=1.,ear=.0 if g<UP else .6,face=dict(open=.55 if g<UP else 1.,look=(.6,min(.9,.1+y*.01)),pup=.5 if g<UP else .25),hea=(16,-min(34,y*.4),0))); im=show(im,m,CO3,LK(lw=5.))
    fx=Fx(); c=CO3.pr(b_+V(0,2,16))[0]
    if g>=14 and g<UP:
        for i in range(7): a=-.5+i*.17+math.pi*(i%2); r=(50+90*amp)*(.7+.3*math.sin(g*1.7+i*2)); s=CO3.pr(b_+V(22*(1 if i%2==0 else -1),6,16))[0]; fx.ink([(s[0],s[1]),(s[0]+(1 if i%2==0 else -1)*r,s[1]-r*.35*math.sin(i*1.3)+r*r*.0012)],np.array([9.*amp+2,1.]),'#bff2ec')
    if g>=UP:                                                   # up she goes
        z=Fx(); b0=CO3.pr(V(0,0,0))[0]; t0=CO3.pr(b_+V(0,3,0))[0]; w=70+10*math.sin(g*.9); L=[]; Rr=[]; N=12
        for i in range(N): t=i/(N-1.); y_=b0[1]+(t0[1]-b0[1])*t; ww=w*(1.5-.7*t)*(1+.12*math.sin(t*9-g*1.6)); L.append((b0[0]-ww,y_)); Rr.append((b0[0]+ww,y_))
        for k_,c_ in((1.,'#1d5a7a'),(.84,'#5fc4d0'),(.34,'#d8f8f4')): z.poly([(b0[0]+(x-b0[0])*k_,y9) for x,y9 in L]+[(b0[0]+(x-b0[0])*k_,y9) for x,y9 in Rr[::-1]],c_)
        rng=np.random.default_rng(int(g)//2); pf=[(b0[0]+rng.uniform(-260,260),b0[1]+rng.uniform(-30,24),rng.uniform(26,62)) for _ in range(13)]; im=lay(im,z)
        m2=Mod(); tome(m2,b_+V(-15,0,0),rot(4+j,2*math.sin(g*1.9),3*math.sin(g*2.3)),0,1.4,c=BLU); Gat(m2,gy,0,**q); im=show(im,m2,CO3,LK(lw=5.,ground=None)); puffs(fx,pf,('#e6fbf8','#8fd0d8')); puffs(fx,[(t0[0]+rng.uniform(-110,110),t0[1]+26+rng.uniform(-8,16),rng.uniform(16,34)) for _ in range(7)],('#e6fbf8','#8fd0d8'))
    return gr(lay(im,fx),shake(f,UP,14,60) if g>=UP else shake(f,14,2+5*amp,60) if g>=14 else (0,0))
# ------------------------------------------------------------------ high water
CO4=Cam((40,150,520),(-10,150,-300),52)
@shot('w4',104)
def w4(f):
    """it comes round the corner"""
    g=f; WZ=-1500+19.5*max(0,g-8); lamp=g<26; im=bg('ow4%d'%lamp,(lambda c:olib(c)) if lamp else (lambda c:olib(c,.74,0,1.3)),CO4).copy(); h=112
    zf=min(WZ,460); m=Mod(); on=WZ<430
    if zf>-1480: im=water(im,CO4,h,g*2,z1=zf-40,bright=.86)
    # the wall of water
    if zf>-1480 and zf<470:
        fx=Fx(); N=26; T=[];M_=[];B=[]
        for i in range(N): x=-LW+2*LW*i/(N-1.); w_=14*math.sin(i*.9+g*.5)+8*math.sin(i*2.1-g*.7); T.append(CO4.pr(V(x,h+66+w_,zf-10))[0]); M_.append(CO4.pr(V(x,h+20+w_*.6,zf+34))[0]); B.append(CO4.pr(V(x,0,zf+10+w_))[0])
        fx.poly(T+B[::-1],'#154a72'); fx.poly([(a+(c-a)*.12) for a,c in zip(T,M_)]+[tuple(q) for q in M_[::-1]],'#2f98a8'); K=CO4.F/max(40,(V(0,0,zf)-CO4.p)@CO4.f); rng=np.random.default_rng(int(g)//2)
        for i in range(0,N,1): a=T[i]; b=B[i]; fx.ink([tuple(M_[i]),tuple((np.array(M_[i])+b)/2+[4,0]),tuple(b)],np.array([1.,K*3,1.]),'#5fc4d0',160)
        puffs(fx,[(t[0]+rng.uniform(-9,9)*K,t[1]+rng.uniform(-4,10)*K,rng.uniform(9,20)*K) for t in T for _ in(0,1)],('#e6fbf8','#8fd0d8')); puffs(fx,[(t[0]+rng.uniform(-9,9)*K,t[1]+rng.uniform(-6,6)*K,rng.uniform(8,18)*K) for t in B for _ in(0,1)],('#e6fbf8','#8fd0d8')); im=lay(im,fx)
        # and on top of it, them
        zc=zf-30; d_=h+58+6*math.sin(g*.5); i0=m.snap(); trolley(m,(-10,d_-60,zc),186,1.,-16+4*math.sin(g*.4),g,1,roll=8*math.sin(g*.3)); dk=d_+22; q=dict(root=(0,66,0),pel=(20,0,0),che=(10,10,-6*math.sin(g*.3)),hea=(-10,-6,0),Ra=(-16,14,12),La=(16,14,-10),Rkn=(-.7,.2,1),Lkn=(.9,.2,.8),Rh=(-54,112+10*math.sin(g*.45),6),Lh=(54,112-10*math.sin(g*.45),6),Rk='open',Lk='open',Rf=(-1,.2,0),Lf=(1,.2,0),Rp=(0,-1,0),Lp=(0,-1,0),face=dict(mouth='schrei' if g<70 else 'grins',wide=.6,brow=(1.6,1.2),look=(0,-.2)),brv=brw(g,.9,1.2)); Gat(m,(-10,dk,zc),0,**q); onhead(m,-10,dk-12,zc,g,dict(open=1.,pup=.2,mouth='yowl'),0,.95,puff=1,ear=.8)
        im=show(im,m,CO4,LK(lw=4.8,pal=PALN if lamp else PALD,ground=None)) if zf<380 else im
    if g>92: fx=Fx(); rng=np.random.default_rng(int(g)); u=(g-92)/12.; puffs(fx,[(rng.uniform(0,W),H-(H*1.25)*u*rng.uniform(.5,1.15),rng.uniform(120,260)) for _ in range(46)],('#e6fbf8','#b8e4e8')); im=lay(im,fx)
    return gr(im,shake(f,10,4+min(14,g*.12),90))
# ------------------------------------------------------------------ calm
HH=112
def bookin(m,p,R,c,k=1.,op=1.,tag='hb'): tome(m,V(p),R,op,k,tag=tag,c=c)
def fbowl(m,x,z,h,g,face=0,tag='fbw',k=1.1): bowl(m,(x,h-13+2*math.sin(g*.12+x),z),rot(-6+8*math.sin(g*.05),4*math.sin(g*.1),4*math.sin(g*.13)),k,g=g,tag=tag,face=face)
CO5=Cam((-20,178,452),(4,204,-60),50)
@shot('w5',176)
def w5(f):
    """somebody else is looking for something to read"""
    g=two(f); im=flood(CO5,HH,g); 
    # the arms, far back first. each one: when, where from, which shelf, where it takes the book
    A=[(26,(120,60,-230),(262,250,-250),(150,90,-190),LMPG),(64,(-150,60,-170),(-266,220,-160),(-170,84,-110),BLT),(96,(190,60,-90),(268,190,-40),(196,84,-10),INKR)]; m=Mod()
    for i,(t0,b,sh_,dn,c) in enumerate(A):
        if g<t0: continue
        a=sm((g-t0)/18.); hold=sm((g-t0-26)/8.); back=sm((g-t0-34)/18.); aw=sm((g-t0-52)/10.); s=np.sign(b[0]); tip=lp(lp((b[0],70,b[2]),(sh_[0]-s*14,sh_[1],sh_[2]),a),dn,back); tip=lp(tip,(b[0],60,b[2]),aw); md=(b[0]-s*70*a*(1-aw),HH+30+120*a*(1-back*.5)*(1-aw),b[2]+10); md2=((tip[0]+md[0])/2-s*8,max(tip[1],md[1])+44*a*(1-aw),(tip[2]+md[2])/2)
        p,d=tent(m,[b,md,md2,tip],16,'t%d'%i,9*s if g>t0+18 and aw<.5 else 0,(0,0,1),18)
        if g>=t0+22 and aw<.95: op=sm((g-t0-40)/6.); bookin(m,V(p)+V(-s*8,-4-op*4,10),rot(90*s*(1-op)-10*s,50*op,0),c,1.05,op,'h%d'%i)
    # them
    tn=sm((g-118)/10.); dk=raft(m,-8,120,80,HH,g); lk=(0,-.1) if g<50 else (.7,0) if g<84 else (-.7,0) if g<112 else (0,0); q=dict(root=(0,83,0),Ra=(-10,16,6),La=(11,16,-6),pel=(10*math.sin(g*.03),0,2*math.sin(g*.16)),che=(-10,2,-3*math.sin(g*.16)),hea=((0,30,-34)[0 if g<50 else 1 if g<84 else 2] if g<118 else 150*tn*0+(-60 if 0 else 0),-4,3*math.sin(g*.16)),Rh=(-20,96,14),Lh=(20,96,14),Rk='relax',Lk='relax',face=dict(mouth='flat' if g<118 else 'o',look=lk,brow=(.8,1.) if g<118 else (1.7,1.5),wide=.2 if g<118 else .9),brv=[(-2*i,-13*i,-3) for i in(1,2,3)])
    Gat(m,(-8,dk,120),0,**q); onhead(m,-8,dk,120,g,dict(open=.6 if g<30 else 1. if g<128 else .55,look=lk if g<118 else (0,-.2),pup=.5 if g<30 else .8,mouth='cat'),0)
    fbowl(m,-160+1.3*g,170,HH,g,1 if g>100 else 0)
    im=wshow(im,m,CO5,LK(pal=PALD,lw=4.8),HH,g); fx=Fx()
    for i,(t0,b,*_) in enumerate(A): splash9(fx,CO5,(b[0]*.98,HH,b[2]),(g-t0)/14.,1.2,9,i); splash9(fx,CO5,(b[0]*.98,HH,b[2]),(g-t0-56)/12.,.8,7,i+5)
    return gr(lay(im,fx))
# ------------------------------------------------------------------ a reader
CO6=Cam((-30,150,430),(6,230,-260),55)
KO=V(6,196,-400)
def armset(m,g,L,tag='k',r0=22):
    """L: (base, mid, mid, tip, curl, book colour or None, open, book yaw)"""
    for i,(b,c1,c2,tp,cu,bk,op,yw) in enumerate(L):
        w=6*math.sin(g*.11+i*1.7); p,d=tent(m,[b,V(c1)+V(w,0,0),V(c2)+V(w*.6,w*.4,0),tp],r0,'%s%d'%(tag,i),cu,(0,0,1),20)
        if bk is not None: bookin(m,V(p)+V(0,-8,16),rot(yw,56,0),bk,1.8,op,'%sb%d'%(tag,i))
@shot('w6',212)
def w6(f):
    """he has read them all. not one of them is the right one"""
    g=two(f); im=flood(CO6,HH,g); rise=keys(g,[(8,0.),(38,1.08,'out'),(48,1.)]); o=KO+V(0,-330*(1-rise),0); m=Mod(); fx=Fx(); sc=g>=54
    # he reads: left, right, left, right. turns to the end. no.
    BEAT=[(54,0),(84,1),(108,2),(128,3),(144,4),(157,5),(168,6),(177,7),(185,8)]; cur=max([0]+[i for t,i in BEAT if g>=t]); t0=BEAT[cur][0] if sc else 0; dur=(BEAT[cur+1][0] if cur<8 else 212)-t0; u=(g-t0)/float(dur); side=1 if cur%2 else -1; CB=(LMPG,BLT,INKR,CDGD,GLB,COT,TG2,SKT,INKR)
    rd=u<.62; lx=side*.35+.32*math.sin(g*(.55+.12*cur)); fc=dict(open=.35+.65*rise if g<54 else (.62 if rd else .5),look=(0,-.1) if not sc else (lx,-.55) if rd else (side*.4,-.5),brow=0 if not sc else (-.2 if rd else -1.),mouth=0 if rd or not sc else .35,pup=1.) if g<196 else dict(open=.9,look=(-.1,-.75),brow=-1.2,mouth=.1)
    kraken(m,o,rot(10*side*sc*(g<196),2+ (4 if rd else -4)*sc,0),1.38,fc,g); L=[]
    for s in(-1,1):
        me=sc and side==s and g<196; toss=me and u>=.70; ph=0 if toss else 1
        b=(s*150,50,-300); tip=V(s*66,214,-180) if not toss else V(s*220,330,-160); tip=V(*lp((s*84,206,-205),(s*230,340,-150),sm((u-.70)/.16))) if me else V(s*150,250,-190); L.append((b,V(s*210,170,-260)*1.,V(s*190,300 if not me else 270,-210),tip*1.+V(0,-330*(1-rise)*0,0),10*s,(CB[cur] if me and not toss else CB[(cur+1)%9] if sc and not me else None),1. if me else 0.,-10*s))
    for j,(s,x,z) in enumerate(((-1,176,-150),(1,186,-160),(-1,120,-60),(1,140,-40))): h_=250+30*math.sin(g*.09+j*2) if j<2 else 176+26*math.sin(g*.12+j); L.append(((s*x*.9,50,z),(s*(x+44),h_*.7,z),(s*(x+30),h_+24,z+16),(s*(x-22),h_+10*math.sin(g*.2+j),z+26),9*s,None,0,0))
    ry=lambda p:(p[0],HH-60+(p[1]-HH+60)*max(.0,min(1.06,rise)),p[2]); L=[(b,ry(a_),ry(c_),ry(t_),cu,bk,op,yw) for b,a_,c_,t_,cu,bk,op,yw in L]; armset(m,g,L)
    # what he has finished with
    for i,(t,ii) in enumerate(BEAT):
        d_=(BEAT[i+1][0] if i<8 else 212)-t; tt=(g-t-d_*.74)/22.; s=1 if i%2 else -1
        if 0<tt<1: bookin(m,arc((s*200,330,-150),(s*(60+20*(i%3)),HH-6,60+30*(i%4)),tt,60),rot(tt*200,tt*400,tt*260),CB[i],1.25,.6,'to%d'%i)
        if 1<=tt<1.6: splash9(fx,CO6,(s*(60+20*(i%3)),HH,60+30*(i%4)),(tt-1)/.6,1.2,9,i)
        if tt>=1.1: bookin(m,(s*(60+20*(i%3)),HH-7+2*math.sin(g*.13+i),60+30*(i%4)),rot(40*i+g*.4,0,6*math.sin(g*.1+i)),CB[i],1.1,1. if i%2 else 0.,'fl%d'%i)
    im=wshow(im,m,CO6,LK(pal=PALD,lw=4.8),HH,g); m=Mod(); X=-128; rk=1+1.6*(8<=g<70)*(1-(g-8)/62.)
    dk=raft(m,X,214,64,HH,g,amp=rk); Gat(m,(X,dk,214),0,root=(0,80,0),Ra=(-10,14,4),La=(11,14,-6),pel=(166,0,0),che=(160,-8,2*math.sin(g*.2)),hea=(158,-16,0),Rh=(-24,100,-16),Lh=(24,100,-16),Rk='relax',Lk='relax',brv=[(2*i*math.sin(g*.1),-13*i,2) for i in(1,2,3)]); onhead(m,X,dk-2,214,g,None,176)
    im=wshow(im,m,CO6,LK(pal=PALD,lw=5.),HH,g)
    if 6<=g<44:                                                 # the sea comes up with him
        for i in range(5): splash9(fx,CO6,((-140,-60,10,84,150)[i],HH,-290+20*(i%2)),(g-8-2*i)/24.,2.6,9,i+30)
        c=CO6.pr(V(10,HH,-280))[0]; rng=np.random.default_rng(int(g)); puffs(fx,[(c[0]+rng.uniform(-330,330),c[1]+rng.uniform(-40,20),rng.uniform(34,74)*(1-max(0,g-28)/18.)) for _ in range(16) if g<44],('#e6fbf8','#8fd0d8'))
    return gr(lay(im,fx),shake(f,8,12,34))
# ------------------------------------------------------------------ overdue
MK=dict(mark=1)
CO7=Cam((-34,222,306),(-28,224,0),48)
@shot('w7',150)
def w7(f):
    """who is stamping whom"""
    g=two(f); im=bg('ow7',lambda c:olib(Cam((c.p[0],c.p[1],c.p[2]+60),tuple(c.p+c.f*400),50),.74,0,1.3),CO7).copy(); im=water(im,CO7,HH,g,bright=.86); m=Mod(); TH=30; CA=44; m1=g>=86; m2=g>=106; X=-60
    dk=raft(m,X,0,60,HH,g); 
    if g<TH: w=g*1.05; q=dict(che=(18,2,0),Rh=(-34,148,-6),Rf=(0,1,.1),Rk='fist',Lh=(30,112,26),Lk='fist',Lf=(.4,.6,.6),face=dict(mouth='grit',brow=(-1.4,.9),look=(.8,.3)),hea=(24,-8,0))
    elif g<CA+8: a=sm((g-TH)/4.); q=dict(che=(56*a,4,0),Rh=lp((-34,148,-6),(40,126,30),a),Rf=(.9,.3,.3),Rk='fist',Lh=(16,96,-24),Lk='relax',face=dict(mouth='grit' if g<CA else 'flat',brow=(-1.4,.9) if g<CA else (.8,1.),look=(.8,.4)),hea=(40,-10,0))
    else: b=sm((g-CA-8)/8.); q=dict(che=(56-50*b,2,0),Rh=lp((40,126,30),(-24,84,10),b),Rf=lp((.9,.3,.3),(0,-1,.2),b),Rk='open' if g<CA+18 else 'relax',Lh=(24,84,10),Lk='relax',face=dict(mouth='flat' if g<86 else 'o' if g<90 else 'flat',mw=.8,brow=(1.2,1.2),look=(.5,.7) if g<72 else (.1,.9) if g<100 else (.6,.9) if g<122 else (0,0),wide=.3,**(MK if m1 else {})),hea=(30-24*b,-14*b*(g<86)+(-10*(1-abs(g-87)/3.) if abs(g-87)<3 else 0)*-1,0))
    q.update(root=(0,83,0),Ra=(-11,16,8),La=(12,16,-6),pel=(q['che'][0]*.4,0,0),brv=[(-3*i,-13*i,-3) for i in(1,2,3)]); Gat(m,(X,dk,0),0,**q)
    o_=.5 if g<TH else 1. if g<CA+30 else .55; cy=-3*max(0,1-abs(g-107)/3.); cat(m,dict(o=(X,dk+159+cy,1),yaw=10,k=.92,g=g,tail=.6,sq=1-.12*max(0,1-abs(g-107)/3.),face=dict(open=o_ if not 105<=g<109 else 0.,look=(.8,0) if g<98 else (.8,.5) if g<122 else (0,0),pup=.5)))
    if m2: Rk=rot(10); hc=V(X,dk+159+cy,1)+Rk@V(0,42,3)*.92; m.box(hc+Rk@V(0,9.6,11.6)*.92,Rk@rot(0,-38,0),(5.,1.9,.5),.4,INKR,'mk','m',None,0); [m.box(hc+Rk@V(-3+j*2,9.9,12.4)*.92,Rk@rot(0,-38,0),(.5,1.1,.3),.2,CRD,'mk',j,None,0) for j in range(4)]
    H9=V(X,dk,0)+V(q['Rh'])+V(0,5,0)
    # the arm that catches it, and the one that knows how to use it
    ca=sm((g-CA+8)/7.); tipA=lp((190,120,-60),(92,252,10),ca) if g<CA+12 else lp((92,252,10),(70,262,30),sm((g-CA-12)/10.)); st=None
    if g>=CA-8: tent(m,[(230,60,-70),(214,220,-60),(150,310,-20),tipA],15,'a1',-8 if g>=CA else 0,(0,0,1),20)
    if g<TH: w=g*1.05; p=H9+V(math.cos(w)*36,15,math.sin(w)*30); cordto(m,H9,p,-3); stampv(m,p,frame(nz(H9-p),(0,1,0)),1.1)
    elif g<CA: t=(g-TH)/float(CA-TH); p=arc(H9,(92,246,14),t,20); cordto(m,H9,p,4*math.sin(t*9)); stampv(m,p,frame(nz(p-H9)*-1,(0,1,0)),1.1)
    else:
        P0=V(tipA)+V(-4,-10,6); insp=sm((g-CA-6)/8.)*(1-sm((g-76)/6.)); T1=V(X,dk,0)+V(0,166,20); T2=V(X,dk,0)+V(8,216,18); tg=T1 if g<94 else T2; up=V(18,26,26); 
        if g<76: st=P0+V(0,2*math.sin(g*.5),0); Rs=rot(40*insp+g*4*insp,-30*insp,180*0)
        else:
            t1=g-(86 if g<94 else 106); near=max(0,1-abs(t1)/5.); st=tg+up*(1-sm(near)); Rs=frame(nz(V(.25,.55,.8)),(0,1,0))
            if g>=112: st=V(*lp(tg+up,(120,250,10),sm((g-112)/10.)))
        stampv(m,st,Rs,1.1); cordto(m,H9 if g<CA+18 else V(X+17,dk+92,12),st+Rs@V(0,20,0),16)
        a2=sm((g-CA-14)/12.); base=V(190,60,40); tb=lp((190,80,30),tuple(st+Rs@V(2,20,-2)),a2) if a2<1 else tuple(st+Rs@V(2,20,-2)); a2>0 and tent(m,[base,(224,220,30),(V(tb)+V(110,70,-6)),tb],13,'a2',0,(0,0,1),20)
    im=wshow(im,m,CO7,LK(pal=PALD,lw=5.2),HH,g); fx=Fx()
    if CA<=g<CA+5: s=CO7.pr(V(92,250,14))[0]; ploing(fx,s[0],s[1],90,9,8)
    for t_,p_ in((86,V(X,dk+168,20)),(106,V(X,dk+216,18))):
        if t_<=g<t_+5: s=CO7.pr(p_)[0]; ploing(fx,s[0],s[1],86,11,8)
    return gr(lay(im,fx),shake(f,86,6,5) if g<100 else shake(f,106,6,5))
# ------------------------------------------------------------------ all hands
@shot('w8',150)
def w8(f):
    """every boat needs a sail"""
    g=f; v=11.5; z=-900+v*g; jc=0
    for t0,_ in((34,1),(92,1)):
        u=(g-t0)/26.; jc=26*4*u*(1-u) if 0<u<1 else jc
    cam=Cam((-236,206+jc,z+262),(44,206+jc,z+6),54,roll=2.2*math.sin(g*.12)); im=flood(cam,HH,g); m=Mod(); fx=Fx(); X=30
    J=[(34,1),(92,1)]; jy=0; jr=0
    for t0,_ in J:
        u=(g-t0)/26.
        if 0<u<1: jy=4*62*u*(1-u); jr=-26*math.cos(u*math.pi)
    # what comes up in front of them
    for i,(t0,kind) in enumerate(((22,0),(46,1),(74,0),(80,0),(112,1),(128,1))):
        zz=-900+v*(t0+24); up=sm((g-t0)/10.)*(1-sm((g-t0-46)/12.))
        if not 0<g-t0<58: continue
        splash9(fx,cam,(60,HH,zz),(g-t0)/14.,1.8,9,i)
        if kind==0: tent(m,[(150,60,zz-60),(150,HH+110*up,zz-40),(150,HH+110*up,zz+30),(150,60,zz+60)],20,'c%d'%i,0,(-1,0,0),20) if 0 else tent(m,[(10,60,zz-46),(10,HH+86*up-20,zz-34),(10,HH+86*up-20,zz+26),(10,60,zz+44)],19,'c%d'%i,0,(-1,0,0),20)
        else: sl=sm((g-t0-14)/7.); tent(m,[(150,50,zz+30),(160,HH+190*up,zz+20),(110-60*sl,HH+250*up*(1-.35*sl),zz-10),(40-60*sl,HH+240*up*(1-sl)+4,zz-20)],21,'c%d'%i,10*(sl<.5),(-1,0,0),20)
        if kind==1 and g-t0>=20: splash9(fx,cam,(-10,HH,zz-20),(g-t0-20)/14.,3.,13,i+9)
    y0=HH-64+jy+3*math.sin(g*.2); R_=rot(180,-jr if 0 else 0,0); i0=m.snap(); trolley(m,(X,y0,z),0 if 0 else 180,1.,jr,g,1,roll=3*math.sin(g*.3)); dk=y0+82; cs,sn=math.cos(math.radians(jr)),math.sin(math.radians(jr)); on=lambda zz_,yy_:V(X,y0+48+ (yy_)*cs+zz_*sn,z+zz_*cs-yy_*sn)
    # the mast is a window pole, the sail is the map of the world
    mb,mt=on(20,34),on(8,210); m.cone(mb,mt,2.,1.8,BTS,'ms','m',None,0); bw=16+6*math.sin(g*.5); 
    Sx=[on(16-0,190),on(16,78)]; ax=nz(mt-mb); fw=nz(np.cross(V(1,0,0),ax))*-1; fw=fw if fw[2]>0 else -fw; Rm=np.stack([V(1,0,0),ax,np.cross(V(1,0,0),ax)],1); gg=m.grp(); c0=(Sx[0]+Sx[1])/2
    for r_ in range(9):
        t=(r_+.5)/9.; b=math.sin(t*math.pi)*bw+4; m.box(Sx[0]*(1-t)+Sx[1]*t+fw*b,Rm@rot(0,(t-.5)*-46,0),(50,9.5,1.8),1.6,SAIL,'sa','s',gg,7)
    for (dx,dy,rx,ry) in((-31,27,15,9),(-22,0,6,14),(2,30,8,5),(12,5,11,17),(33,25,15,11),(37,-21,9,6),(-4,-37,30,4)): t=.5-dy/112.; m.ell(Sx[0]*(1-t)+Sx[1]*t+V(dx,0,0)+fw*(math.sin(t*math.pi)*bw+5.6),Rm@rot(0,(t-.5)*-46,0),(rx,ry,1.),GLBL,'sa',('l',dx),None,0)
    [m.cone(p_+V(-52,0,0),p_+V(52,0,0),1.7,1.7,BTS,'ms',('y',i),None,0) for i,p_ in enumerate((Sx[0]+ax*4,Sx[1]-ax*4))]
    lean=8*math.sin(g*.24); P=on(-26,36); q=dict(root=(0,74,0),pel=(-26,0,0),che=(-20,-10-jr*.4,lean),hea=(14,-4,0),Ra=(-14,15,-10),La=(14,15,14),Rkn=(-.8,.2,1),Lkn=(.8,.2,1),Lh=(13,128,40),Rh=(-16,112,38),Rk='fist',Lk='fist',Rf=(.2,.6,.8),Lf=(-.2,.6,.8),face=dict(mouth='grins' if g<44 or 60<g<110 else 'schrei',brow=(-1.1,1.),look=(-.2,.1)),brv=brw(g,1.1,1.),sk=(0,3,-8)); Gat(m,tuple(P),0,**q); hd_=V(P)+V(0,158,2); cat(m,dict(o=tuple(hd_),yaw=-20,k=.92,g=g,ear=.7,puff=.7,face=dict(open=1.,pup=.22,look=(-.2,.4),mouth='yowl' if jy>30 else 'cat'),R=(0,0,4*math.sin(g*.5))))
    im=wshow(im,m,cam,LK(pal=PALD,lw=4.8),HH,g); 
    if jy<10: b=cam.pr(V(X,HH,z+50))[0]; rng=np.random.default_rng(int(g)//2); puffs(fx,[(b[0]+rng.uniform(-60,40),b[1]-rng.uniform(-4,30),rng.uniform(12,34)) for _ in range(9)]+[(b[0]-120-60*j+rng.uniform(-20,20),b[1]+rng.uniform(-6,10),rng.uniform(8,22)) for j in range(6)],('#e6fbf8','#8fd0d8'))
    for t0,_ in J: splash9(fx,cam,(X-30,HH,-900+v*(t0+26)),(g-t0-26)/16.,3.,13,t0)
    streaks(fx,g,0,7,'#c8f0ff',50,4,(300,1000)); return gr(lay(im,fx),shake(f,0,4,150))
# ------------------------------------------------------------------ nowhere left to sail
CO9=Cam((0,196,-960),(0,206,-1400),50)
@shot('w9',196)
def w9(f):
    """and in the middle of it all, somebody very small"""
    g=two(f); im=flood(CO9,HH,g); m=Mod(); BO=66; bx=keys(g,[(BO,-250),(BO+70,-26,'lin'),(BO+80,-20,'out')]); bu=max(0,1-abs(g-BO-76)/5.); zR=-1300+keys(g,[(0,90),(12,0,'out')]); clo=sm((g-12)/44.); calm=sm((g-BO-10)/14.); mu=1-calm
    # the arms close in. then they have to see what that is
    for i,(s,by,ty,z) in enumerate(((-1,300,284,-1170),(1,300,276,-1180),(-1,220,210,-1130),(1,214,196,-1120),(-1,150,150,-1060),(1,150,146,-1070))):
        reach=lp((s*330,by+30,z),(s*(74+10*(i%3)),ty,z-60),clo); w=mu*7*math.sin(g*.5+i*1.3); tp=V(*reach)+V(w,mu*5*math.sin(g*.7+i),0); 
        if calm>0: d=V(bx,HH+12,-1200)-tp; d=d/np.linalg.norm(d); tp=tp+(d*26+V(-s*-14,0,0))*calm+V(0,4*math.sin(g*.2+i),0)*calm
        tent(m,[(s*330,by-60 if i<2 else by-20,z+40),(s*262,by+34,z+20),((s*200+tp[0])/2,by+40-30*calm,z-20),tp],27,'a%d'%i,0,(0,-.4,1),18)
    kn=2*math.sin(g*2.2)*mu*(g>30); dk=raft(m,0,zR,90,HH,g,dy=0); pick=sm((g-BO-90)/9.); up=sm((g-BO-106)/9.); lx=max(-1,min(1,bx/170.)) if g>=BO else 0
    q=dict(root=(0,83-26*pick*(1-up),0),pel=(0,20*pick*(1-up),0),Ra=(-13,16,8),La=(13,16,8),che=(0,-6*mu+44*pick*(1-up),0),hea=(26*lx*calm,(-6+20*calm)*(1-up)+14*up,0),Rh=lp((-46,120+kn,14),(-22,86,16),calm),Lh=lp((46,120-kn,14),(22,86,16),calm),Rk='open' if calm<.5 else 'relax',Lk='open' if calm<.5 else 'relax',Rf=lp((-.6,.6,.5),(0,-1,.3),calm),Lf=lp((.6,.6,.5),(0,-1,.3),calm),face=dict(mouth='grit' if g<BO+6 else 'flat',eyes=None,look=(lx*.9,-.5*calm),brow=(1.6,1.2) if calm<.5 else (1.2,1.3),wide=.6*mu),brv=[(-3*i,-13*i,-3) for i in(1,2,3)])
    if pick>0: q['Rh']=lp((-22,86,16),(-16,14 if 0 else 24,52),pick) if up<=0 else lp((-16,24,52),(-14,112,34),up); q['Rf']=(.2,-.8,.6) if up<.5 else (.4,.5,.6); q['Rk']='pinch'
    Gat(m,(0,dk,zR),0,**q); hy=dk+159-(26*pick*(1-up))-30*pick*(1-up); hz=zR+1+34*pick*(1-up); cat(m,dict(o=(0,hy,hz),yaw=0,k=.92,g=g,tail=.6,ear=.6*mu,puff=.7*mu,face=dict(open=1. if g<BO+100 else .6,look=(lx*.9,-.7*calm),pup=.25+.4*calm,mouth='yowl' if 20<g<BO else 'cat'),hea=(20*lx*calm,16*calm*(1-up),0)))
    bp=V(bx,HH+1.5+1.5*math.sin(g*.2),zR+92) 
    if up>0 or pick>=1: bp=V(0,dk,zR)+V(q['Rh'])+V(6,8,10)
    if g>=BO-4: boat(m,bp,82 if up<=0 else 60,1.5,roll=5*math.sin(g*.16),pit=4*math.sin(g*.23)-14*bu)
    im=wshow(im,m,CO9,LK(pal=PALD,lw=4.8),HH,g); fx=Fx()
    if g>=BO and pick<1: p=CO9.pr(V(bx-20,HH,zR+92))[0]; [fx.ink([(p[0]-10-26*j,p[1]-3-5*j),(p[0]-24-30*j,p[1]),(p[0]-10-26*j,p[1]+5+5*j)],np.array([.6,3.,.6]),'#bff2ec') for j in range(3)]
    if BO+76<=g<BO+81: p=CO9.pr(V(-14,HH+14,zR+80))[0]; ploing(fx,p[0],p[1],46,8,6)
    if calm>.3: p=CO9.pr(bp+V(0,10,0))[0]; im=glow(im,p[0],p[1],190,'#ffe9b0',.34*calm)
    return gr(lay(im,fx),shake(f,0,8,8) if g<20 else (0,0))
# ------------------------------------------------------------------ the last page
def lastpage():
    """torn off along the left. how it ends"""
    if 'lp9' not in _bg:
        P=Pt(760,980,490); w,h=760,980; rng=np.random.default_rng(12); L=[(26+rng.uniform(-12,12),y) for y in np.linspace(24,h-24,24)]; P.fill([*L,(w-24,h-24,1),(w-24,24,1)],'#efe2c4','#d8c4a0',tex=.10,line=5); [P.fill(ring_(rng.uniform(60,700),rng.uniform(60,920),rng.uniform(4,14),9),'#b89a70',a=.25) for _ in range(16)]
        x0,y0,x1,y1=96,80,694,900; Q=Pt(x1-x0,y1-y0,491); W_,H_=x1-x0,y1-y0; Q.fill(R(0,0,W_,H_),'#e6d6b2','#cbb48a',tex=.08); Q.fill(ring_(W_*.74,H_*.17,62,30),'#f6ecd2',line=3); [Q.line([(rng.uniform(0,W_*.7),y),(rng.uniform(W_*.3,W_),y+rng.uniform(-3,3))],1.5,'#8f7a62') for y in np.linspace(14,H_*.40,36)]
        [Q.fill([(0,H_*(.44+.10*j),1),*[(W_*t,H_*(.44+.10*j)+11*math.sin(t*19+j*2)) for t in np.linspace(.05,.95,12)],(W_,H_*(.44+.10*j),1),(W_,H_,1),(0,H_,1)],('#b39c78','#a08a6c','#8a745c')[j],tex=.05,line=2.6) for j in range(3)]
        im=P.out(); im[y0:y1,x0:x1,:3]=Q.out()[:,:,:3]; _bg['lp9']=im
        cam=Cam((0,120,560),(0,120,0),44); m=Mod(); IK=dict(inkpal()); IK[KRK]=('#c8b490','#8f7a62',None); IK[KRKD]=('#8f7a62','#6a5644',None); IK[KRKS]=('#efe0c0','#c8b490',None); IK[LIDK]=('#a08a6c','#75624f',None); IK[EYK]=('#efe0c0','#c8b490',None); IK[EYP]=('#44363a','#2a2024',None); IK[SAIL]=('#efe0c0','#c8b490',None); IK[WOODB]=('#75624f','#44363a',None)
        kraken(m,(-26,84,-60),rot(16,8,-16),.86,dict(open=0.,brow=.4,mouth=0),0); 
        m.cone((44,44,26),(44,30,26),34,20,WOODB,'sh','h',None,0,1.,.5,(0,0,1),cap=3); m.cone((44,44,26),(44,132,26),2.2,1.6,WOODB,'sh','m',None,0); m.box((44,108,28),rot(0),(24,16,1.4),1.,SAIL,'sh','s',None,0); m.box((44,74,28),rot(0),(30,15,1.4),1.,SAIL,'sh','t',None,0)
        tent(m,[(-70,20,30),(10,-6,70),(92,16,66),(104,60,40)],15,'l1',9,(0,.3,1),20); tent(m,[(60,20,-30),(110,60,-20),(112,120,6),(70,140,24)],13,'l2',8,(-.4,0,1),20); cel,T_,O_=draw(m,cam,LL(pal=IK,lw=4.6,ground=None,light=(-.3,.8,.6)))
        ys,xs=np.where(cel[...,3]>0); c=cel[max(0,ys.min()-4):ys.max()+4,max(0,xs.min()-4):xs.max()+4]; k=min((x1-x0-20)/c.shape[1],(y1-y0-190)/c.shape[0]); c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); X=x0+(x1-x0-c.shape[1])//2; Y=y1-c.shape[0]-34; r=im[Y:Y+c.shape[0],X:X+c.shape[1],:3]; a=c[...,3:4]/255.; r[:]=np.clip(r*(1-a)+c[...,:3],0,255)
        for A,B in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))): cv2.line(im,A,B,(74,58,60,255),6,cv2.LINE_AA)
    return _bg['lp9']
def creases(q,a=.5):
    h,w=q.shape[:2]; o=q.astype(np.float32).copy()
    for p0,p1 in(((w//2,20),(w//2,h-20)),((24,h//2),(w-24,h//2)),((24,h//2),(w//2,h//4)),((w-24,h//2),(w//2,h//4)),((24,h*3//4),(w-24,h*3//4))): L=np.zeros((h,w),np.uint8); cv2.line(L,p0,p1,255,3,cv2.LINE_AA); L=cv2.GaussianBlur(L,(0,0),2.2)/255.*(q[...,3]>0); o[...,:3]=o[...,:3]*(1-a*L[...,None])+np.array((120,96,90))*a*L[...,None]
    return o
CO10=Cam((0,190,300),(0,190,0),44)
@shot('w10',176)
def w10(f):
    """so that is where it went"""
    g=two(f); LOW=120; im=flood(CO10,HH,g) if g>=LOW-4 else bg('ow10',lambda c:flood(c,HH,0),CO10).copy(); b9=cv2.GaussianBlur(im,(0,0),5); im=b9; m=Mod(); fx=Fx()
    if g>=LOW-4:                                               # who is that, behind it
        near=1.; kraken(m,(0,150,-120),rot(0,4,0),1.9,dict(open=1.,look=(0,-.05),pup=.55 if g<LOW+18 else .55+1.1*sm((g-LOW-18)/10.),brow=0 if g<LOW+18 else 1.2,mouth=0),g); im=wshow(im,m,CO10,LK(pal=PALD,lw=6.),HH,g)
    T=[1-bl((g-34)/9.),1-bl((g-24)/9.),1-bl((g-14)/9.)] if g>=14 else [1,1,1]; dn=sm((g-LOW)/9.); q=creases(lastpage(),.55)
    if g<14: m=Mod(); boat(m,(0,176,150),66+5*math.sin(g*.2),2.6,roll=4*math.sin(g*.3)); im=show(im,m,CO10,LK(lw=6.,ground=None))
    else:
        q2,cx,cy=foldpaint(q,(0,0,q.shape[1],q.shape[0]),T); s=.98; cx=W/2+(cx-q.shape[1]/2.)*s*(1-0); cy=H/2+10+(cy-q.shape[0]/2.)*s+560*dn; sh=0 if g<LOW+12 else 3*math.sin(g*2.3); im=paste(im,q2,cx+sh,cy,1.4*math.sin(g*.09),s)
    if g>=44:                                                  # her thumbs
        hw=.98*380; m=Mod(); cam=Cam((0,0,300),(0,0,0),40); k=cam.F/300.
        for s in(-1,1): X=s*(hw-6)/k; Y=-(150+560*dn)/k; m.chain([(X+s*34,Y-22,4),(X+s*8,Y-6,9),(X-s*8,Y+3,9)],[11,10,7.6],SKIN,'th%d'%s,0,None,0); m.cone((X+s*30,Y-20,2),(X+s*70,Y-44,-10),13,17,CDG,'sl%d'%s,'s',None,0,cap=2,mat2=CDGD)
        im=show(im,m,cam,LK(lw=5.4,ground=None))
    if g<14: pass
    if LOW+18<=g<LOW+24: rays_(fx,W/2,420,g,15,520)
    return gr(lay(im,fx),shake(f,LOW+18,9,8))
# ------------------------------------------------------------------ may I
CO11=Cam((0,212,322),(0,228,-200),54)
def pageob(m,o,Rm,k=1.,tag='pg',face=1):
    """the page as a thing. face: which way the picture is"""
    o=V(o); m.box(o,Rm,(19*k,25*k,.8*k),.5*k,PAGB,tag,'p',None,0); z=1.3*k*face; m.box(o+Rm@V(1.5*k,0,z*.6),Rm,(14*k,20*k,.5*k),.3*k,CRD,tag,'f',None,0); m.ell(o+Rm@V(6*k,12*k,z),Rm,(3.6*k,3.6*k,.6*k),PAGB,tag,'m',None,0); m.ell(o+Rm@V(-2*k,-4*k,z),Rm,(7*k,9*k,.7*k),SAIL,tag,'k',None,0); m.box(o+Rm@V(1.5*k,-15*k,z),Rm,(13*k,4*k,.4*k),.3*k,SAIL,tag,'s',None,0)
KFAR=V(0,190,-330)
def girlup(m,g,X,Z,**q): dk=raft(m,X,Z,80,HH,g); Gat(m,(X,dk,Z),0,**{**dict(root=(0,83,0),Ra=(-11,16,6),La=(12,16,-6),brv=[(2*i*math.sin(g*.08),-13*i,-3) for i in(1,2,3)]),**q}); return dk
@shot('w11',300)
def w11(f):
    """eight arms, and not one pair of glasses"""
    g=two(f); im=flood(CO11,HH,g); m=Mod(); DR=22; TK=70; FB=120; GV=206; soft=sm((g-6)/12.); 
    # his face
    if g<TK: fc=dict(open=1.,look=(-.18,-.55),pup=.6+.9*soft,brow=1.4*soft,mouth=.25*soft)
    elif g<FB: fc=dict(open=.34 if g<TK+30 else .22,look=(0,-.12),pup=1.,brow=-.5,mouth=0)
    elif g<GV-30: fc=dict(open=.8,look=(0,0),pup=1.2,brow=.3,mouth=.1)
    elif g<GV: fc=dict(open=.5,look=(0,-.6),pup=1.2,brow=1.6,mouth=0)
    else: fc=dict(open=.95,look=(-.18,-.6),pup=1.9,brow=2.0,mouth=.05+.1*(g>GV+40))
    if 40<=g<43 or 190<=g<193 or 250<=g<253: fc['open']=.05
    lean=sm((g-TK)/10.)*(1-sm((g-GV)/10.)); kraken(m,KFAR+V(0,-6*lean+4*math.sin(g*.08),30*lean),rot(0,6*lean,5*math.sin((g-GV)*.12)*(g>=GV)),1.32,fc,g)
    # the arms that held books: they let go of them, one after another
    for i,(s,x,y,z,c) in enumerate(((-1,150,300,-190,LMPG),(1,156,308,-200,INKR),(-1,196,226,-120,BLT),(1,200,232,-130,GLB))):
        t=(g-DR-i*5)/18.; dp=sm(t*2); tp=(s*(x-26*dp*0),y-56*dp-26*soft*dp,z); wv=5*math.sin(g*.1+i); L=[(s*(x+30),40,z-30),(s*(x+62),y*.72+wv,z-20),(s*(x+48),y+34-40*dp+wv,z-6),V(tp)+V(0,wv,0)]
        if g>=GV and i<2: continue                                 # two of them have manners
        if TK-16<=g<GV and i==1: continue
        tent(m,L,20,'a%d'%i,8*s*(1-dp) if dp<1 else 0,(0,0,1),18)
        if t<=0: bookin(m,V(tp)+V(-s*8,wv-8,14),rot(-s*14,56,0),c,1.5,1.,'b%d'%i)
        elif t<1: bookin(m,V(tp)*V(1,0,1)+V(-s*8,y-8-(y-HH)*t*t,14),rot(-s*14+90*t,56+200*t,0),c,1.5,.6,'b%d'%i)
        else: bookin(m,(tp[0]-s*8+10*math.sin(i),HH-7+2*math.sin(g*.13+i),z+14),rot(50*i,0,4*math.sin(g*.1+i)),c,1.3,1.*(i%2),'b%d'%i)
    m.names.setdefault('x',1); im=wshow(im,m,CO11,LK(pal=PALD,lw=5.),HH,g); m=Mod(); fx=Fx()
    X,Z=-86,96; hold=g<TK-6; take=sm((g-TK+12)/8.); back=sm((g-GV)/12.)
    # her
    sh=1.6*math.sin(g*2.4)*(g<44)
    if hold: q=dict(pel=(150,0,0),che=(158,-8,0),hea=(150,-18,0),Rh=(16+sh,146+sh,-34),Lh=(-14+sh,146+sh,-36),Rk='pinch',Lk='pinch',Rf=(-.2,1,-.2),Lf=(.2,1,-.2))
    elif g<GV+22: q=dict(pel=(150,0,0),che=(152,-6,0),hea=(150,-20,4*math.sin(g*.1)),Rh=(24,92,-16),Lh=(-24,92,-16),Rk='relax',Lk='relax')
    else: a=sm((g-GV-26)/8.); yes=sm((g-GV-58)/8.); nod=3*math.sin((g-GV)*.5)*(g>GV+66); q=dict(pel=(120,0,0),che=(110-20*a,0,0),hea=(96-66*a*(1-yes)+40*yes,-10+nod,0),Rh=lp((24,92,-16),(6,120,16),a*(1-yes)),Rk='point' if a>.3 and yes<.5 else 'relax',Rf=(-.4,.4,-.8) if a>.3 and yes<.5 else (0,-1,.2),Lh=(-22,92,-14) if yes<.2 else lp((-22,92,-14),(-4,124,-40),yes),Lk='relax' if yes<.5 else 'pinch',Lf=(0,-1,-.2) if yes<.5 else (.3,.8,-.4),face=dict(mouth='flat' if g<GV+50 else 'smirk',brow=(1.4,1.4) if g<GV+58 else (.2,1.2),look=(-.2,.1),wide=.4))
    dk=girlup(m,g,X,Z,**q); onhead(m,X,dk,Z,g,None if g<GV+26 else dict(open=.6,look=(.3,.3)),172 if g<GV+26 else 120)
    # the page, and who has it
    P1=V(X,dk,Z)+V(1+sh,164+sh,-42); P2=V(20,232,-140); P3=V(6,226,-60)
    if g<TK-6: pageob(m,P1,rot(0,-6,0),1.05,face=-1)
    else:
        nr=0
        if g<FB: pp=V(*lp(P1,P2,sm((g-TK+6)/10.))); nr=sm((g-TK-14)/6.)-1.7*sm((g-TK-28)/7.)+.9*sm((g-TK-40)/6.); pp=pp+V(0,2*nr,-46*nr)
        elif g<GV: pp=P2+V(-40,-26,10)
        else: pp=V(*lp(P2+V(-40,-26,10),V(-34,224,24),back))+V(0,2.5*math.sin(g*.35),0); 
        if g>=GV+58: pp=V(*lp(tuple(pp),tuple(V(X,dk,Z)+V(4,150,-50)),sm((g-GV-58)/8.)))
        Rp=rot(0,-8,0); pageob(m,pp,Rp,1.05,face=-1 if g<GV else (-1)); rl=sm((g-GV-64)/8.)
        if g<GV: tent(m,[(150,60,-150),(196,170,-140),(140,236,-120),pp+V(19,-4,2)],15,'pa',0,(0,0,1),18)
        else:                                                    # with two arms, politely
            for s in(-1,1): tent(m,[(s*150+10,60,-150),(s*150+10,190,-110),(s*70+10*(1-s*0),206-30*rl,-50+0*back),V(*lp(tuple(pp+V(s*19,-14,1)),(s*66,190,-30),rl))],14,'pg%d'%s,0,(0,0,1),18)
    # somebody lends him an eye
    if FB<=g<GV-20:
        up=sm((g-FB-6)/10.); dn=sm((g-GV+44)/12.); bw=V(*lp((190,150,-60),(60,222,-150),up*(1-dn))); bowl(m,bw-V(0,24,0),rot(4*math.sin(g*.2)),2.1,g=g*.8,face=1 if FB+30<g<FB+52 else 0,tag='fbx'); tent(m,[(220,60,-150),(250,190,-130),(190,230,-90),bw+V(26,-20,20)],15,'fa',0,(0,0,1),18)
    im=wshow(im,m,CO11,LK(pal=PALD,lw=5.),HH,g)
    for i in range(4): x,z=((-150,-176),(156,-186),(-196,-106),(200,-116))[i]; splash9(fx,CO11,(x,HH,z),(g-DR-i*5-18)/14.,1.6,9,i)
    if g>=GV+12:                                               # please
        for s in(-1,1): 
            e=CO11.pr(KFAR+V(s*46*1.32+16,20*1.32,112))[0]; 
    return gr(lay(im,fx))
# ------------------------------------------------------------------ once upon a time
KS=(112,146,-210); KY=-26
def ship(m,o,yaw=0,k=1.,roll=0,tag='sh'):
    R_=rot(yaw,0,roll); o=V(o); f=lambda x,y,z:o+R_@V(x,y,z)*k; m.cone(f(0,14,0),f(0,0,0),34*k,20*k,WOODB,tag,'h',None,0,1.,.5,R_[:,2],cap=3*k); m.cone(f(0,14,0),f(0,102,0),2.2*k,1.6*k,WOODB,tag,'m',None,0); m.box(f(0,78,2),R_,(24*k,16*k,1.4*k),1.*k,SAIL,tag,'s',None,0); m.box(f(0,44,2),R_,(30*k,15*k,1.4*k),1.*k,SAIL,tag,'t',None,0)
def dream(i):
    """what it says on the page, the way he sees it"""
    key='drm%d'%i
    if key not in _bg:
        lastpage(); w,h=720,460; Q=Pt(w,h,500+i); rng=np.random.default_rng(i); Q.fill(R(0,0,w,h),'#f2e8cc','#dccaa2',tex=.07); Q.fill(ring_(w*(.80,.62,.80)[i],h*.24,46,30),'#fbf4dc',line=3); [Q.line([(rng.uniform(0,w*.7),y),(rng.uniform(w*.3,w),y+rng.uniform(-2,2))],1.4,'#b8a07c') for y in np.linspace(12,h*.55,14)]
        [Q.fill([(0,h*(.66+.12*j),1),*[(w*t,h*(.66+.12*j)+8*math.sin(t*22+j*2)) for t in np.linspace(.05,.95,12)],(w,h*(.66+.12*j),1),(w,h,1),(0,h,1)],('#cbb48e','#b89f7a','#a08a6a')[j],tex=.05,line=2.4) for j in range(3)]
        im=Q.out()[:,:,:3].copy(); cam=Cam((0,110,520),(0,110,0),40); m=Mod(); IK=dict(inkpal()); IK.update({KRK:('#b8a07c','#8a745c',None),KRKD:('#8f7a62','#6a5644',None),KRKS:('#f2e8cc','#c8b490',None),LIDK:('#a08a6c','#75624f',None),EYK:('#fbf4dc','#d8c8a4',None),EYP:('#44363a','#2a2024',None),SAIL:('#fbf4dc','#d8c8a4',None),WOODB:('#75624f','#44363a',None),BLT:('#8a745c','#6a5644',None)})
        if i==0: kraken(m,(-150,70,-60),rot(34),.72,dict(open=1.,look=(.6,.1),brow=2.,pup=1.4)); tent(m,[(-60,0,0),(-20,70,10),(20,96,20),(62,84,20)],12,'l1',0,(0,-1,.4),18); ship(m,(176,30,20),18,.62,-6)
        elif i==1: kraken(m,(-120,74,-60),rot(30),.80,dict(open=1.,look=(.6,.0),brow=1.4,pup=1.9,mouth=.4)); ship(m,(60,26,40),-24,.86,5); [tent(m,[(-60+30*j,0,20),(-50+20*j,40+30*j,40),(-20+20*j,60+40*j,40),(-4+16*j,46+70*j,40)],10,'l%d'%j,8,(0,0,1),16) for j in(0,)]
        else: kraken(m,(-40,58,-60),rot(18,8,-16),.92,dict(open=0.,brow=.4)); ship(m,(44,22,30),0,.9); tent(m,[(-90,10,40),(0,-12,80),(96,10,76),(112,60,46)],15,'l1',9,(0,.3,1),20)
        cel,T_,O_=draw(m,cam,LL(pal=IK,lw=6.4,ground=None,light=(-.3,.8,.6))); c=cv2.resize(cel,(w,int(w*H/W)),interpolation=cv2.INTER_AREA); y0=(h-c.shape[0])//2+26; a=np.zeros((h,w,4),np.uint8); sy=max(0,y0); a[sy:min(h,y0+c.shape[0])]=c[sy-y0:sy-y0+min(h,y0+c.shape[0])-sy]; al=a[...,3:4]/255.; im=np.clip(im*(1-al)+a[...,:3],0,255).astype(np.uint8); _bg[key]=im
    return _bg[key]
def bubble9(im,pic,cx,cy,k,g,tail=None):
    """a thought, with a picture in it"""
    if k<=.02: return im
    w,h=pic.shape[1]*k,pic.shape[0]*k; n=26; E=[]
    for i in range(n): a=i/n*2*math.pi; r=1.06+.05*(1 if i%2 else -1)+.012*math.sin(g*.2+i); E.append((cx+math.cos(a)*w*.54*r,cy+math.sin(a)*h*.60*r))
    fx=Fx(); 
    if tail: 
        for j,(t,r) in enumerate(((.25,24),(.55,16),(.82,9))): x=cx+(tail[0]-cx)*(.42+.58*t); y=cy+(tail[1]-cy)*(.42+.58*t); fx.blob([(x+math.cos(b)*(r*k+5),y+math.sin(b)*(r*k+5)) for b in np.linspace(0,6.283,13)[:-1]],'#241a38'); fx.blob([(x+math.cos(b)*r*k,y+math.sin(b)*r*k) for b in np.linspace(0,6.283,13)[:-1]],'#fbf4e2')
    fx.blob([(cx+(x-cx)*1.035,cy+(y-cy)*1.05) for x,y in E],'#241a38'); fx.blob(E,'#fbf4e2'); o=lay(im,fx); M=np.zeros((H,W),np.uint8); q=curve(E,True)[0]; q=np.array(q); q=np.array([cx,cy])+(q-np.array([cx,cy]))*.93; cv2.fillPoly(M,[np.int32(q*16)],255,cv2.LINE_AA,4); A=cv2.warpAffine(pic,np.float32([[k*1.12,0,cx-w*.56],[0,k*1.24,cy-h*.62]]),(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); a=M[...,None]/255.; return (o*(1-a)+A*a).astype(np.uint8)
CO12=Cam((-40,214,318),(4,204,-160),52)
def readset(m,g,face,sit=1,hairw=0.,page=1,arm=0.,lamp=1,q9=None,kd=(0,0,0)):
    """him, her in an armchair that he is, the cat, the lamp"""
    kraken(m,V(KS)+V(kd)+V(0,3*math.sin(g*.07),0),rot(KY,10,-4),1.28,face,g); 
    s9=V(-108,168+3*math.sin(g*.07+.6),30); tent(m,[(-214,50,-60),(-226,150,-20),(-176,166,24),(-108,148+3*math.sin(g*.07+.6),34),(-44,160,20),(-22,216+4*math.sin(g*.1),-6)],21,'chair',12,(0,.5,1),26)
    [tent(m,[(230,60,-90),(214,HH+26,-40),(150,HH+18,-30),(84,HH+20,-46)],20,'f1',-10,(0,.2,1),20),tent(m,[(40,70,-160),(26,HH+14,-104),(70,HH+16,-76),(128,HH+16,-70)],18,'f2',10,(0,.2,1),18)]
    if lamp: lp0=V(-150,300+3*math.sin(g*.09),-20); tent(m,[(-250,60,-130),(-262,240,-110),(-226,330,-70),lp0+V(0,46,0)],14,'la',0,(0,0,1),18); lampg(m,lp0,rot(-14,0,6),1.25,1); 
    if sit:
        q=astride(root=(0,18,0),pel=(34,-6,0),che=(30,-4,2*math.sin(g*.1)),hea=(18,6,3*math.sin(g*.08)),Ra=(-13,-20,38),La=(9,-16,40),Rft=(20,20,0),Lft=(44,14,0),Rkn=(-.3,1,.8),Lkn=(.3,1,.8),Rh=lp((-13,46,45),(-40,96+8*math.sin(g*.3),26),arm),Rk='relax' if arm<.5 else 'open',Rf=(.5,-.4,.6) if arm<.5 else (-.3,1,.3),Lh=(29,46,42),Lk='pinch',Lf=(-.4,.5,.6),face=dict(mouth='smirk',look=(.2,-.5),brow=(.4,1.1)),brv=[(-4*i-hairw*14*i,-11*i+hairw*9*i,-3-2*i) for i in(1,2,3)]); q.update(q9 or {}); Gat(m,tuple(s9),0,**q)
        if page: pageob(m,s9+V(8,46,49),rot(14,-34,-3),.92,face=-1)
        cat(m,dict(o=tuple(s9+V(4,20,34)),yaw=26,k=.72,g=g,sq=.86,tail=.2,face=dict(open=.3 if face.get('open',1)>.3 else 0.,look=(.4,.2)),hea=(6,-6,8)))
    return s9
@shot('w12',318)
def w12(f):
    """how it ends"""
    g=two(f); im=flood(CO12,HH,g); m=Mod(); fx=Fx(); sl=sm((g-176)/50.); ya=sm((g-222)/8.)*(1-sm((g-246)/8.)); as_=g>=256
    pcs=((22,96),(100,172),(176,300)); cur=[i for i,(a,b) in enumerate(pcs) if a<=g<b]; ci=cur[0] if cur else -1
    fc=dict(open=max(.0,.95-.75*sl) if not as_ else max(0.,.20-.2*sm((g-256)/10.)),look=(-.55,.05),pup=1.5 if g<100 else 1.9 if g<176 else 1.2,brow=(1.8 if ci==0 else 1.2 if ci==1 else .5),mouth=.95*ya+(.35 if 104<=g<130 else 0)); 
    if ya>.3: fc['open']=.05
    if any(t<=g<t+3 for t in(60,140,190)): fc['open']=.05
    # his other arms are tidying up, without looking
    cb=(LMPG,INKR,GLB,BLT,COT)
    for i,(t0,s,z,y) in enumerate(((30,1,-330,300),(76,-1,-300,250),(120,1,-280,196),(164,-1,-340,300),(206,1,-300,250))):
        u=(g-t0)/46.
        if not 0<u<1: continue
        r=sm(u*2.6)*(1-sm((u-.66)*3)); ins=u<.56; tp=V(*lp((s*180,70,z+30),(s*266,y,z),r)); p,d=tent(m,[(s*170,50,z+40),(s*150,HH+60+90*r,z+36),((s*170+tp[0])/2,max(tp[1],HH)+44*r,z+20),tp],16,'ty%d'%i,0,(0,0,1),18)
        if ins: bookin(m,V(p)+V(0,-6,10),rot(-90*s*0+90*s,0,90),cb[i],1.1,0,'tb%d'%i)
    readset(m,g,fc,hairw=ya*(1.2+.3*math.sin(g*1.6)),arm=(1 if g<176 else 0)*sm((g-22)/8.)*(.5+.5*math.sin(g*.11)))
    im=wshow(im,m,CO12,LK(pal=PALD,lw=4.8),HH,g); c=CO12.pr(V(-140,250,20))[0]; im=glow(im,c[0],c[1],760,'#ffce80',.34); c2=CO12.pr(V(-150,HH,60))[0]
    for i,(a,b) in enumerate(pcs):
        if a-2<=g<b+8:
            k=sm((g-a+2)/7.)*(1-sm((g-b)/7.)); k*=1+.1*math.exp(-max(0,g-a-4)/3.)*math.sin(g*1.3); im=bubble9(im,dream(i),W*.60,H*.245,.66*k,g,(W*.36,H*.40))
    if ya>.2: rng=np.random.default_rng(int(g)); [fx.ink([(x,y),(x-120,y+rng.uniform(-6,6)),(x-240,y+rng.uniform(-10,10))],np.array([1.,6.,.6]),'#d8f4f8',170) for x,y in [(rng.uniform(500,1200),rng.uniform(380,640)) for _ in range(7)]]
    if g>=262:                                                  # breathing
        t=((g-262)%40)/40.; s=CO12.pr(V(KS)+V(-30,-6,90))[0]; r=10+34*math.sin(math.pi*min(1,t*1.15)); fx.blob([(s[0]+math.cos(b)*(r+4),s[1]+math.sin(b)*(r+4)) for b in np.linspace(0,6.283,17)[:-1]],'#241a38'); fx.blob([(s[0]+math.cos(b)*r,s[1]+math.sin(b)*r) for b in np.linspace(0,6.283,17)[:-1]],'#bfeaf2',220); fx.blob([(s[0]-r*.35+math.cos(b)*r*.2,s[1]-r*.4+math.sin(b)*r*.26) for b in np.linspace(0,6.283,9)[:-1]],'#ffffff')
    return gr(lay(im,fx),shake(f,224,5,24) if 224<=f<250 else (0,0))
# ------------------------------------------------------------------ very quietly
CO13=Cam((-92,238,232),(30,208,-160),45)
@shot('w13',150)
def w13(f):
    """the softest stamp in the world"""
    g=two(f); im=flood(CO13,HH,g); m=Mod(); HIT=70; ap=sm((g-10)/30.); hi=sm((g-HIT+14)/12.); aw=sm((g-HIT-22)/12.); br=2.5*math.sin(g*.07); sm_=g>=HIT+6
    kraken(m,V(KS)+V(0,br,0),rot(KY,10,-4),1.28,dict(open=0.,brow=.4 if not sm_ else .8,mouth=0.),g); tent(m,[(230,60,-90),(190,HH+22,-30),(90,HH+16,-20),(10,HH+18,-40),(-50,HH+20,-60)],22,'f1',-10,(0,.2,1),24)
    F0=V(KS)+V(0,br,0)+rot(KY,10,-4)@V(-6,82,58)*1.28; if_=F0
    X=lp((-150,0,0),(-52,0,0),ap)[0]; st=abs(math.sin(g*.26))*(10<g<40); P=(X,HH+34+br*.6,-22+0*ap); hx=V(P)
    tgt=V(F0)-hx+nz(V(-.7,.25,.6))*13; rh=lp((-6,100,34),tuple(tgt*V(1,1,1)),hi*(1-aw)); 
    q=dict(root=(0,79+3*st,0),pel=(86,6*hi*(1-aw),0),che=(84,10*ap+16*hi*(1-aw),0),hea=(80,-6+6*hi,0),Ra=(-4,14+10*max(0,math.sin(g*.26))*(10<g<40),10),La=(4,14+10*max(0,-math.sin(g*.26))*(10<g<40),-12),Rh=rh,Rk='fist',Rf=(.7,.1,-.3),Lh=(16,132,26) if g<HIT+8 else (22,100,26),Lk='point' if g<HIT+8 else 'relax',Lf=(-.1,1,.1),Lp=(-1,0,0),face=dict(mouth='flat' if g<HIT+8 else 'smirk',mw=.6,look=(.3,.2),brow=(1.0,1.2) if g<HIT+8 else (.5,1.2),eyes='froh' if g>HIT+44 else None),brv=[(-2*i,-13*i,-3) for i in(1,2,3)])
    Gat(m,P,0,**q); fd=nz(V(.7,-.25,-.6)); s0=hx+V(rh); stampv(m,s0+fd*4,frame(-fd,(0,1,0)),1.05)
    if g>=HIT: Rm=rot(KY,10,-4); m.box(F0+Rm@V(0,0,1.6),Rm,(14,6.,1.),.6,INKR,'mk','m',None,0); m.box(F0+Rm@V(0,0,2.),Rm,(12,4.2,1.),.4,KRK,'mk','n',None,0); [m.box(F0+Rm@V(-7.5+i*3,0,2.5),Rm,(.9,2.8,.8),.3,INKR,'mk',('d',i),None,0) for i in range(6)]
    cat(m,dict(o=(X-46+10*ap,HH+30+br*.6,6),yaw=60,k=.95,g=g,tail=.6,face=dict(open=.55 if g<HIT-6 or g>HIT+10 else 1.,look=(.5,.4),pup=.5 if g<HIT-6 else .7),hea=(14,-10,0))) if 1 else None
    im=wshow(im,m,CO13,LK(pal=PALD,lw=5.2),HH,g); c=CO13.pr(V(-80,280,0))[0]; im=glow(im,c[0],c[1],820,'#ffce80',.28); fx=Fx()
    if HIT<=g<HIT+4: s=CO13.pr(F0)[0]; ploing(fx,s[0],s[1],84,8,6)
    t=((g-6)%44)/44.; s=CO13.pr(V(KS)+rot(KY,10,-4)@V(0,-16,76)*1.28)[0]; r=10+40*math.sin(math.pi*min(1,t*1.15)); fx.blob([(s[0]+math.cos(b)*(r+4),s[1]+math.sin(b)*(r+4)) for b in np.linspace(0,6.283,17)[:-1]],'#241a38'); fx.blob([(s[0]+math.cos(b)*r,s[1]+math.sin(b)*r) for b in np.linspace(0,6.283,17)[:-1]],'#bfeaf2',220); fx.blob([(s[0]-r*.35+math.cos(b)*r*.2,s[1]-r*.4+math.sin(b)*r*.26) for b in np.linspace(0,6.283,9)[:-1]],'#ffffff')
    return gr(lay(im,fx))
# ------------------------------------------------------------------ and home
CO14=Cam((-20,204,372),(10,184,-200),57)
@shot('w14',262)
def w14(f):
    """he folds himself. down goes the sea"""
    g=two(f); FO=10; T=[bl((g-FO-6)/10.),bl((g-FO-17)/10.),bl((g-FO-28)/9.)]; BT=FO+40; DV=118; DR=140; h=HH if g<DR else HH*(1-sm((g-DR)/54.)); wv=1 if h>4 else 0; li=sm((g-198)/6.)
    base=(flood(CO14,h,g) if wv else bg('ow14d',lambda c:olib(c,.74,0,1.3),CO14).copy()) if li<1 else bg('ow14l',olib,CO14).copy()
    if 0<li<1: base=warm(base,bg('ow14l',olib,CO14),li)
    im=base; pal=PALD if li<.5 else PALN; m=Mod(); fx=Fx()
    # the open book is lying on the water, and later on the carpet
    bkp=V(96,h+1.5+1.5*math.sin(g*.12)*wv,-10); shut=sm((g-232)/5.); 
    if g>=DV+6 and g<DR+60: sp=g*14
    else: sp=0
    tome(m,bkp-V(0,2*wv,0),rot(16+0*sp),1.-shut,1.5,c=BLU)
    # her, and the cat in his place
    X,Z=-110,70; ylow=max(0,h-64+3*math.sin(g*.13)*wv) if h>64 else 0; trolley(m,(X,ylow,Z),70,1.,2*math.sin(g*.11)*wv*(h>64),g,1); dk=ylow+82; lk=(.8,.1) if g<DV else (.8,-.4) if g<206 else (0,0); wav=BT+8<=g<DV-10
    q=dict(root=(0,83,0),Ra=(-11,16,6),La=(12,16,-6),pel=(36,0,0),che=(44,0,0),hea=(28 if g<206 else -30,4 if g<206 else -6,0),Rh=(-24,86,10),Lh=(24,86,10) if not wav else (34,146+5*math.sin(g*.5),16),Lk='relax' if not wav else 'open',Lf=(0,-1,.2) if not wav else (.1+.3*math.sin(g*.5),1,.1),face=dict(mouth='smirk',look=lk,brow=(.6,1.2),eyes='froh' if g>=236 else None),brv=[(-3*i,-13*i,-3) for i in(1,2,3)]); Gat(m,(X,dk,Z),0,**q)
    D0=218; dr=bl((g-D0)/10.) if g>=D0 else 0; splat=g>=D0+10; cat(m,dict(o=(X,dk+159,Z+1),yaw=24 if g<206 else 0,k=.92,g=g,tail=.6,sq=1-.1*max(0,1-abs(g-D0-11)/3.),face=dict(open=.55 if not splat else (0. if g<D0+15 else .5),look=lk if g<206 else (0,.8 if not splat else 0),pup=.6,mouth='cat' if not splat else 'sad'),hea=(16 if g<206 else 0,0,0)))
    # his last boat
    if g>=BT:
        u=(g-BT)/float(DV-BT); 
        if u<1: a=-2.4+u*4.6; r=150*(1-.55*u); bp=V(*lp((60,HH+1.5,-150),(96,HH+1.5,-10),sm(u)))+V(math.sin(a)*46*(1-u),0,0); bp[1]=HH+2+1.6*math.sin(g*.2)+(34*4*bl((u-.8)/.2)*(1-bl((u-.8)/.2)) if u>.8 else 0); boat(m,bp,20+60*u+10*math.sin(g*.1),1.5,roll=6*math.sin(g*.17),pit=4*math.sin(g*.21)-(40*bl((u-.8)/.2) if u>.8 else 0))
    lk9=LK(pal=pal,lw=4.8); im=wshow(im,m,CO14,lk9,h,g) if wv else show(im,m,CO14,LK(pal=pal,lw=4.8))
    if g<BT+6:                                                 # paper
        if 'st14' not in _bg: m2=Mod(); kraken(m2,(60,146,-190),rot(-14,8,-3),1.15,dict(open=0.,brow=.8),0); m2.box(V(60,146,-190)+rot(-14,8,-3)@V(-4,82,60)*1.15,rot(-14,8,-3),(13,5.6,1.),.6,INKR,'mk','m',None,0); m2.box(V(60,146,-190)+rot(-14,8,-3)@V(-4,82,60.6)*1.15,rot(-14,8,-3),(11,3.8,1.),.6,KRK,'mk','n',None,0); tent(m2,[(170,70,-90),(150,HH+22,-40),(60,HH+18,-30),(-30,HH+20,-50)],19,'f1',-10,(0,.2,1),22); st=sticker(m2,CO14,LK(pal=PALD,lw=4.8)); y0=int(CO14.pr(V(60,HH-6,-60))[0][1]); st[y0:,:,3]*=0; ys,xs=np.where(st[...,3]>40); _bg['st14']=st; _bg['bx14']=(max(0,xs.min()-4),max(0,ys.min()-4),min(W,xs.max()+4),min(H,ys.max()+4))
        bx=_bg['bx14']; q9,cx,cy=foldpaint(_bg['st14'],bx,T); e=sm((g-BT)/6.); tb=CO14.pr(V(38,HH+12,-150))[0]; k=1.; a=3*math.sin(g*1.6) if FO<=g<FO+6 else 0
        if g>=BT-8: e=sm((g-BT+8)/10.); cx,cy=cx+(tb[0]-cx)*e,cy+(tb[1]-cy)*e-120*math.sin(math.pi*e); k=1-.72*e; a=220*e
        if g<BT+2: im=paste(im,q9,cx,cy,a,k)
        elif g<BT+6: ploing(fx,tb[0],tb[1],60,9,7)
    s=CO14.pr(bkp+V(6,6,0))[0]
    if DV-4<=g<DR+58: im=glow(im,s[0],s[1],420,'#8fe8ff',.5*min(1,(g-DV+4)/6.)*(1-sm((g-DR-44)/12.)))
    if DR-10<=g<DR+56 and h>4:                                 # down the plughole
        K=CO14.F/((bkp-CO14.p)@CO14.f); am=min(1,(g-DR+10)/14.)*min(1,h/30.)
        for j in range(4):
            P=[]; 
            for t in np.linspace(0,1,26): a=t*5.2+j*1.57-g*.34; r=(26+150*t)*am; p=CO14.pr(bkp+V(math.cos(a)*r,1.,math.sin(a)*r))[0]; P.append(tuple(p))
            fx.ink(P,np.linspace(5.,.6,26)*am,'#d8f8f4')
    if D0<=g<D0+10: drip9(fx,CO14,(X+1,h+dk+159+78-28*dr*dr-h,Z+12),7)
    if D0+10<=g<D0+20: splash9(fx,CO14,(X+1,dk+159+52,Z+12),(g-D0-10)/10.,.4,7,3)
    if 232<=g<240: dusty(fx,CO14,(110,4,10),(g-233)/9.,.7,8,2) if g>=234 else None
    return gr(lay(im,fx),shake(f,236,7,6))
# ------------------------------------------------------------------ whole again
@shot('w15',104)
def w15(f):
    """with a bit of tape"""
    g=two(f)
    if 'pl15' not in _bg:
        im,_=plate(0,0.,0); im=im.copy(); 
        if 'grn' not in _bg: P_=Pt(W,H,470); P_.fill(R(0,0,W,H),'#3f8a6a','#2a5e54',tex=.08); _bg['grn']=P_.out()[:,:,:3].copy()
        d=cv2.absdiff(im,_bg['grn']); 
        hs=cv2.cvtColor(im,cv2.COLOR_RGB2HSV); red=((hs[...,0]<8)|(hs[...,0]>168))&(hs[...,1]>120)&(hs[...,2]>70); red[90:1005,190:1735]=False; hs[...,0][red]=104; hs[...,2][red]=np.clip(hs[...,2][red].astype(int)+30,0,255); im=cv2.cvtColor(hs,cv2.COLOR_HSV2RGB)      # his book is blue
        P=Pt(800,930,493); P.fill(R(0,0,800,930),'#efe2c4','#d8c4a0',tex=.09); pg=P.out()[:,:,:3]; im[82:1002,966:1734]=cv2.resize(pg,(768,920)); fx=Fx(); fx.ink([(960,80),(960,1004)],np.array([5.,5.]),'#4a3a3c'); im=lay(im,fx); q=creases(lastpage(),.45); im=paste(im,q,1352,545,.8,.90); fx=Fx()
        for (x,y,a) in((1012,170,-24),(1012,900,20),(1690,150,30)):
            c_,s_=math.cos(math.radians(a)),math.sin(math.radians(a)); P4=[(x+u*c_-v*s_,y+u*s_+v*c_) for u,v in((-78,-22),(78,-22),(78,22),(-78,22))]; fx.poly(P4,'#f8f0c0',190); fx.ink([*P4,P4[0]],2.4,'#a8986a')
        pc=[(384,452),(520,440),(523,480),(387,492)]; im=lay(im,fx); _bg['pl15']=im
    im=_bg['pl15'].copy(); on=g>=22; fx=Fx()
    if on: sc=1+.5*max(0,1-(g-22)/3.); c0=(453,466); T_=lambda P_:[(c0[0]+(x-c0[0])*sc,c0[1]+(y-c0[1])*sc) for x,y in P_]; fx.poly(T_([(384,452),(520,440),(523,480),(387,492)]),'#d8343c'); fx.poly(T_([(394,460),(511,450),(513,472),(397,482)]),'#fbf4e2'); [fx.poly(T_([(403+i*18,461-i*1.6),(413+i*18,460-i*1.6),(414+i*18,474-i*1.6),(404+i*18,475-i*1.6)]),'#d8343c') for i in range(6)]
    im=lay(im,fx); k=1.+.5*(E_('io',(f-30)/34.)-E_('io',(f-70)/16.)); im=cv2.warpAffine(im,np.float32([[k,0,1400*(1-k)],[0,k,640*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR); c=bl((g-88)/8.)
    if c>0:
        im[:,:948]=_bg['grn'][:,:948]; fx=Fx(); a=math.cos(c*3.14159); kk=1+.25*math.sin(c*3.14159); X=960-880*a; fx.poly([(960,-30),(X,540-600*kk),(X,540+600*kk),(960,1110)],'#d8c8ac' if a>0 else '#3a7ab0'); fx.ink([(960,-30),(X,540-600*kk),(X,540+600*kk),(960,1110)],8.); im=lay(im,fx)
        if c>=1: fx=Fx(); E=[(1400+math.cos(a)*170,540+math.sin(a)*210) for a in np.linspace(0,6.4,33)]; fx.blob(E[:-1],'#e8b84a'); fx.ink(E,7.); im=lay(im,fx)
    return gr(im,shake(f,22,8,5) if g<60 else shake(f,96,16,8))
# ------------------------------------------------------------------ next
CO16=Cam((-14,96,262),(4,84,0),44)
@shot('w16',236)
def w16(f):
    """that one has an ear"""
    g=two(f); im=bg('ow16',lambda c:olib(Cam((-60,96,300),(110,120,-600),50)),CO16).copy(); m=Mod(); trolley(m,(46,0,-14),90,1.,0,g,1); wh=[(52,64),(84,98),(112,124)]; w=max([math.sin(math.pi*(g-a)/(b-a)) for a,b in wh if a<=g<b]+[0]); ev=sm((g-46)/4.); jig=2.2*math.sin(g*2.2)*w
    # the brown book with one corner turned down
    o=V(30+jig,83,2); Rb=rot(-14+jig,0,1.6*jig); tome(m,o,Rb,0,1.25,c=BTS,tag='db'); ear=.35+.5*w; e0=o+Rb@V(22*1.25+1.5,12.6,15*1.25); u=nz(Rb@V(.72,.18-1.0*(1-ear)*.9,.72)); m.chain([e0-u*4,e0+u*8,e0+u*17+V(0,-4*(1-w),0)],[8.6,7.4,2.4],BTS,'db',('ear',1),None,0,.42,1.,(0,1,0)); 
    # her, wringing out the braid. him, in a towel
    wr=math.sin(g*.36); q=dict(root=(0,83,0),pel=(16,0,0),che=(14,2,2*wr),hea=(10,4,3*wr),Rh=(-10-4*wr,112,30),Lh=(16+4*wr,100,32),Rk='fist',Lk='fist',Rf=(.8,-.2,.4),Lf=(-.8,.1,.4),face=dict(mouth='flat',look=(0,-.5),brow=(.4,1.)),brd=None,brv=[(-20,-14,18),(-20,-26,36),(4,-40,46),(22,-54,42)])
    if g>=54: a=sm((g-56)/8.); q.update(hea=(10+34*a,2,0),face=dict(mouth='o' if g<150 else 'smirk',mw=.8,look=(.8,-.1),brow=(1.2,1.3) if g<150 else (-.6,1.),wide=.3))
    if g>=152: a=sm((g-152)/6.); q.update(brv=[(-3*i,-13*i,-3) for i in(1,2,3)],Rh=lp((-10,112,30),(-34,134+3*math.sin(g*.9),18),a),Rk='fist',Rf=(0,1,.1),Lh=(26,88,12),Lk='relax',Lf=(0,-1,.2),face=dict(mouth='grins',look=(.7,-.1) if g<176 else (0,0),brow=(-.8,1.)),hea=(44-40*sm((g-174)/8.),0,0))
    G(m,-52,-6,0,**q); (stampv(m,V(-52,0,-6)+rot(0)@V(q['Rh'])+V(0,-2,6),rot(0),.95) if g>=154 else None)
    C=V(8,0,66); al=g>=54; op=.5 if g<54 else 1. if g<76 else .6; op=op if g<196 else max(0.,.6-.6*sm((g-206)/10.)); h=cat(m,dict(o=C,yaw=-6 if not al or g>=186 else 26,k=1.08,g=g,tail=0,ear=.45,face=dict(open=op,look=(0,.1) if not al or g>=186 else (.4,.7),pup=.45,mouth='sad' if g<54 else 'cat'),hea=(0,-14*(al and g<186),0),sq=.94)); gg=m.grp(); m.cone(C+V(0,2,-2),C+V(0,30,0),23,15.5,CDGD,'tw','b',gg,2,cap=3); m.cone(C+V(0,28,0),C+V(0,37,0),16.5,13.6,CDG,'tw','c',gg,3,cap=3)
    im=show(im,m,CO16,LK(lw=5.)); fx=Fx()
    if g<150:
        for i in range(3):
            t=((g*.05+i*.33)%1.); drip9(fx,CO16,(-46+10*(i-1),70-58*t*t,38),5)
    if w>.2: s=CO16.pr(o+V(20,16,10))[0]; [fx.ink([(s[0]+math.cos(a)*(120+14*j),s[1]+math.sin(a)*(80+14*j)) for a in np.linspace(-2.2,-.9,9)],np.sin(np.linspace(0,math.pi,9))*5*w+.4,'#fff6de') for j in(0,2,4)]
    im=lay(im,fx)
    if g>=196:
        c=CO16.pr(C+V(0,46,8))[0]; r=keys(g,[(196,1500.),(208,250.,'io'),(222,232.),(232,0.,'in')]); M=np.zeros((H,W),np.uint8); r>1 and cv2.circle(M,(int(c[0]*16),int(c[1]*16)),int(r*16),255,-1,cv2.LINE_AA,4); im=(im*(M[...,None]/255.)).astype(np.uint8)
    return gr(im)
ORDO2='w1 w2 w3 w4 w5 w6 w7 w8 w9 w10 w11 w12 w13 w14 w15 w16'
if __name__=='__main__':
    t=0
    for n in ORDO2.split(): print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
