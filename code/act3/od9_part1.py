"""OVERDUE 9, "Coloured In": everything else can go. but not that"""
from od8 import *
from odqueen import *
from od8 import _bg
SH9={}
def shot(name,n):
    def d(fn): SH9[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
# ------------------------------------------------------------------ winter, indoors
SNW,SNS='#eef4ff','#b4c6f0'
def snowcap(P,x0,x1,y,h,rng,s=1.,ic=.5,col=0):
    """snow on a board, with a hanging edge and now and then an icicle"""
    n=max(3,int((x1-x0)/(34*s))); X=np.linspace(x0,x1,n+1); up=[(X[i],y-h*rng.uniform(.55,1.)) for i in range(n+1)]; dn=[(X[i]+rng.uniform(-6,6)*s,y+rng.uniform(4,20)*s) for i in range(n,-1,-1)]; P.fill([(x0,y,1)]+up+[(x1,y,1)]+dn,SNW,SNS,tex=.03,line=3.4)
    for i in range(n):
        if rng.random()<ic: a=X[i]+rng.uniform(4,20)*s; w=rng.uniform(6,11)*s; l=rng.uniform(28,84)*s; c=CFL[int(rng.integers(0,6))] if rng.random()<col else '#d8ecff'; P.fill([(a-w,y+6,1),(a+w,y+6,1),(a+rng.uniform(-3,3),y+l,1)],c,None if 0 else '#8fb4e8' if c=='#d8ecff' else c,line=2.6)
def scrib(P,cx,cy,w,h,c,rng,t=13.,a=None):
    """zigzag, zigzag"""
    n=int(h/(t*1.15)); th=a if a is not None else rng.uniform(-.6,.6); q=[]
    for i in range(n*2): x=(w/2*(1-.5*abs(i/(n*2.)-.5))+rng.uniform(-20,20))*(1 if i%2 else -1); y=-h/2+i*h/(n*2.); q.append((cx+x*math.cos(th)-y*math.sin(th),cy+x*math.sin(th)+y*math.cos(th)))
    P.line(q,t,c)
def shelfsnow(sd,col=1.):
    s=2.5; w,h=int(700*s),int(LH*s); a=cached('odw%d'%sd,lambda q=sd:shelfwall(q)).copy(); P=Pt(w,h,480+sd); rng=np.random.default_rng(70+sd); Y=lambda y:h-y*s
    for q in range(2):
        x0=q*350*s+10*s
        for y0,y1,rows in((10,226,5),(262,446,4)):
            rh=(y1-y0)/rows
            for j in range(rows): snowcap(P,x0+14*s,x0+316*s,Y(y0+j*rh+5),rng.uniform(16,34)*s*.5,rng,s*.8,.22,col)
    snowcap(P,0,w,Y(262),30*s,rng,s*1.2,.75,col); snowcap(P,0,w,Y(316),14*s,rng,s,.2,col); P.fill([(-20,h+20,1),(-20,Y(40),1)]+[(w*(i/14.),Y(34+18*math.sin(i*1.3+sd)+rng.uniform(-5,8))) for i in range(1,14)]+[(w+20,Y(40),1),(w+20,h+20,1)],SNW,SNS,tex=.04,line=4)
    if col>0: [scrib(P,rng.uniform(100,w-100),Y(rng.uniform(4,26)),rng.uniform(150,320),50,CFL[int(rng.integers(0,6))],rng) for _ in range(5)]
    b=P.out(); al=b[...,3:].astype(np.float32)/255.; c=a[...,:3].astype(np.float32)*np.array((.80,.86,1.06),np.float32); o=a.copy(); o[...,:3]=np.clip(c*(1-al)+b[...,:3].astype(np.float32),0,255).astype(np.uint8); return o
def floorsnow(col=1.):
    w,h=1450,1800; P=Pt(w,h,490); rng=np.random.default_rng(15); P.fill(R(-40,-40,w+80,h+80),SNW,'#d4e0fa',tex=.05)
    for _ in range(26): x,y=rng.uniform(0,w),rng.uniform(0,h); r=rng.uniform(80,240); P.fill([(x-r,y),(x-r*.5,y-r*.16),(x+r*.4,y-r*.14),(x+r,y+4),(x+r*.4,y+r*.10),(x-r*.4,y+r*.10)],'#dbe6fc',None,tex=.03)
    if col>0:
        for i,(x,y,ww,hh) in enumerate(((260,240,420,260),(1010,420,480,300),(420,760,520,240),(1120,980,380,320),(240,1240,360,280),(820,1420,560,240),(1180,1620,340,220),(560,130,300,150))): scrib(P,x,y,ww,hh,CFL[i%6],rng,17.)
    return P.out()
def ownt(cam,dk=1.,col=1.,lamps=0,moon=1.3):
    """the hall under snow. col=1: somebody has coloured the snow in"""
    k_='c' if col>0 else 'w'; d=np.zeros((H,W,3),np.float32); d[:]=(40,52,110); S0,S1=[cached('ods%s%d'%(k_,q),lambda q=q:shelfsnow(q,col)) for q in(0,1)]; F=cached('odsf'+k_,lambda:floorsnow(col)); C=cached('odc',oceil); fwd=cam.f[2]<0
    hang(d,cam,'odend1',cached('odend1',oend),(-LW,LH,LZ1) if fwd else (LW,LH,2000),(2*LW if fwd else -2*LW,0,0),(0,-LH,0),dark=dk)
    n=4; hs=F.shape[0]//n; ws=S0.shape[1]//2; zs=[(-1500+700*i,i) for i in (range(-1,6) if abs(cam.f[2])<.3 else range(5) if cam.p[2]<1900 else range(max(0,int((cam.p[2]+1500)/700)-6),int((cam.p[2]+1500)/700)+1))]; zs=zs if fwd else zs[::-1]
    for z,i in zs:
        for j in (range(n) if fwd else range(n-1,-1,-1)): hang(d,cam,'odc%d'%j,C[j*hs:(j+1)*hs],(-LW,LH,z+j*700/n),(2*LW,0,0),(0,0,700/n),dark=dk*.9); hang(d,cam,'odsf%s%d'%(k_,j),F[j*hs:(j+1)*hs],(-LW,0,z+j*700/n),(2*LW,0,0),(0,0,700/n),dark=min(1.1,dk*1.12))
        for j in((1,0) if fwd else (0,1)): hang(d,cam,'ods%s0%d'%(k_,j),S0[:,j*ws:(j+1)*ws],(-LW,LH,z+700-j*350),(0,0,-350),(0,-LH,0),dark=dk)
        for j in((0,1) if fwd else (1,0)): hang(d,cam,'ods%s1%d'%(k_,j),S1[:,j*ws:(j+1)*ws],(LW,LH,z+j*350),(0,0,350),(0,-LH,0),dark=dk*.9)
    if fwd and moon: p=cam.pr(V(34,300,LZ1))[0]; k=cam.F/((V(0,300,LZ1)-cam.p)@cam.f); d=glow(np.clip(d,0,255).astype(np.uint8),p[0],p[1],340*k,'#d4e4ff',.30*moon).astype(np.float32)
    return np.clip(d,0,255).astype(np.uint8)
def wbg(key,cam,dk=.86,col=1.): return bg(key+('c' if col else 'w'),lambda c:ownt(c,dk,col),cam).copy()
def qn(im,cam,x,z,yaw,g,cr=None,base=None,y=0,tag='qn',lw=5.,k=1.,**p):
    """her, on her own, with whatever crayon is left on her. gives the picture and the handles"""
    cr=ALLC if cr is None else cr; m=Mod(); q=dict(g=g,k=k,lipc=1. if cr.get(QSK,0)>.5 else 0.,cheek=1. if cr.get(QSK,0)>.5 else 0.); q.update(p); T_=QN(m,x,z,yaw,tag,y,**q); o=cam.pr(T_['c'](0,20,0))[0]; im=showq(im,m,cam,LK(pal=palq(cr,base or PALD),lw=lw),cr,g,o); return im,T_
# ------------------------------------------------------------------ the picture, and what a box of twelve has done to it
IK9={QSK:('#f4ead0','#c4b088',None),QSD:('#efe2c4','#b89c74',None),QHR:('#f8f0d8','#c8b48c',None),QGW:('#efe0c0','#b8a27c',None),QTR:('#fbf4e0','#d0bd94',None),QCR:('#f8f0d8','#c0aa80',None),QGL:('#efe2c4','#b8a27c',None),QHT:('#d8c6a0','#a08a68',None),QNS:('#efe2c4','#b89c74',None),QBK:('#5f4c40','#3e3030',None)}
X9,Y9=(250,1670),(150,930)
def winbase():
    """an engraving: a palace, a lot of weather"""
    if 'wb9' in _bg: return _bg['wb9']
    im,_=plate(0,0.,0); im=im.copy(); P=Pt(W,H,861)
    for s in(-1,1): P.fill(R(960 if s>0 else 176,88,784,916),'#efe2c4','#d8c4a0',tex=.09,line=4); P.air(960+s*30,540,120,520,'#7a5a44',.42)
    a=P.out()[...,:3]; im[90:1002,178:1742]=a[90:1002,178:1742]; w,h=X9[1]-X9[0],Y9[1]-Y9[0]; Q=Pt(w,h,866); rng=np.random.default_rng(21); Q.fill(R(0,0,w,h),'#c8b48c','#a89470',tex=.07)
    [Q.line([(0,y),(w*.3,y+rng.uniform(-3,3)),(w*.7,y+rng.uniform(-3,3)),(w,y)],2.2,'#8a745c') for y in range(10,int(h*.62),13)]
    for x,ww,hh in((.06,.22,.42),(.24,.26,.52),(.80,.26,.50),(.97,.24,.40),(.60,.2,.34)): X=w*x; Q.fill([(X-w*ww/2,h*.72,1),(X-w*ww*.2,h*(.72-hh*.6)),(X,h*(.72-hh),1),(X+w*ww*.16,h*(.72-hh*.62)),(X+w*ww/2,h*.72,1)],'#efe2c4','#a08a68',tex=.06,line=4); [Q.line([(X+w*ww*(.02+.055*j),h*(.72-hh*(.86-.11*j))),(X+w*ww*(.05+.06*j),h*(.72-hh*(.5-.09*j)))],2.2,'#75624f') for j in range(6)]
    # a palace of icicles
    for x,hh,ww in((.14,.40,30),(.19,.54,36),(.24,.36,28),(.76,.44,32),(.82,.60,38),(.88,.40,30)): X=w*x; Q.fill([(X-ww,h*.74,1),(X-ww*.8,h*(.74-hh*.72),1),(X,h*(.74-hh),1),(X+ww*.8,h*(.74-hh*.72),1),(X+ww,h*.74,1)],'#f8f0d8','#c0aa80',tex=.05,line=4); [Q.line([(X+ww*(.2+.2*j),h*.73),(X+ww*(.16+.18*j),h*(.74-hh*.66))],2.,'#8a745c') for j in range(3)]
    Q.fill([(0,h*.74),(w*.2,h*.71),(w*.5,h*.75),(w*.8,h*.71),(w,h*.74),(w,h,1),(0,h,1)],'#f4ead0','#c8b48c',tex=.06,line=5); [Q.line([(x,y),(x+rng.uniform(40,120),y+rng.uniform(-4,8))],2.4,'#b8a27c') for x,y in[(rng.uniform(0,w),rng.uniform(h*.78,h*.98)) for _ in range(60)]]
    im[Y9[0]:Y9[1],X9[0]:X9[1]]=Q.out()[:,:,:3]; _bg['wb9']=im; return im
def snowink(im,g,n=46,a=235):
    fx=Fx(); g_=random.Random(5)
    for j in range(n):
        x=X9[0]+20+(g_.uniform(0,1380)+g*.7*g_.uniform(.6,1.4))%1380; y=Y9[0]+10+(g_.uniform(0,760)+g*1.6*g_.uniform(.6,1.3))%760; r=g_.uniform(6,12); [fx.ink([(x-math.cos(q*1.047+j)*r,y-math.sin(q*1.047+j)*r),(x+math.cos(q*1.047+j)*r,y+math.sin(q*1.047+j)*r)],np.full(2,2.6),'#fbf6e6',a) for q in range(3)]
    return lay(im,fx)
def frame9(im):
    fx=Fx(); x0,x1,y0,y1=*X9,*Y9; [fx.ink([(a,b),((a+c)/2,(b+d)/2),(c,d)],np.array([5.,5.,5.]),'#4a3a3c') for a,b,c,d in((x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0))]; return lay(im,fx)
CPQ=Cam((0,120,500),(0,116,0),40,shift=(0,30))
def qpage(g,cr=None,sun=1.,sunk=None,heart=1,**p):
    """page nineteen"""
    cr=ALLC if cr is None else cr; im=snowink(winbase().copy(),g); m=Mod(); q=dict(g=g,lipc=1. if cr.get(QSK,0)>.5 else 0.,cheek=1. if cr.get(QSK,0)>.5 else 0.,Rh=(-40,150,30),Rk='open',Rf=(-.3,.9,.3),Rp=(.3,0,1),Lh=(36,100,26),look=(0,0),heart=heart); q.update(p); T_=QN(m,0,0,0,'qn',0,**q); IK=dict(inkpal()); IK.update(IK9); 
    if heart==2: IK[QHT]=ODP9[QHT]
    o=CPQ.pr(T_['c'](0,20,0))[0]; im=showq(im,m,CPQ,LL(pal=IK,lw=4.6,ground=None,light=(-.3,.8,.6)),cr,g,o,sp=15)
    if sun>0: im=sunny(im,1440+(sunk or {}).get('dx',0),300+(sunk or {}).get('dy',0),92,g,**{**dict(look=(-.4,.3),lit=.12),**{k:v for k,v in (sunk or {}).items() if k not in('dx','dy')}},pale=1-sun)
    return frame9(im),T_
# ------------------------------------------------------------------ the desk
CJ1b=Cam((-72,150,78),(-62,122,-180),39)
@shot('s1',232)
def s1(f):
    """bless you"""
    g=two(f); SNZ,PL,OPN=56,92,132; dk=sm((g-OPN)/5.); im=warm(bg('jq1',lambda c:odesk(c,-60.,1.,top=0),CJ1b),bg('jq1d',lambda c:odesk(c,-60.,.42,top=0),CJ1b),dk).copy(); pal=PALN if dk<.5 else PALD; m=Mod(); X=-82; Z=-224; op=sm((g-OPN)/8.); sh=.9*math.sin(g*1.9)*(g>OPN+30); bo=V(lp((-128,97,-158),(-84,97,-152),sm((g-PL)/12.))); hb=sm((g-PL+8)/8.)
    lk=(.8,-.2) if g<PL-6 else (-.2,-.8); fc=dict(mouth='smirk',look=lk,brow=(.2,1.2)) if g<SNZ else dict(mouth='grins',mw=.9,look=lk,brow=(1.6,1.6)) if g<PL else dict(mouth='flat',mw=.8,look=lk,brow=(.4,1.4)) if g<OPN else dict(mouth='o',wide=.8,look=(-.1,-.6),brow=(1.8,1.8),pin=1) if g<OPN+30 else dict(mouth='grit',look=(-.1,-.5),brow=(1.2,1.4))
    G(m,X,Z,0,root=(sh,83,0),che=(0,10,0),hea=(28 if g<PL-6 else 0,0 if g<PL-6 else 8,0),Rh=(-26,99,34) if hb<.5 else tuple(V(lp((-26,99,34),tuple(bo-V(X,0,Z)+V(-16,9,6)),hb))),Lh=(26,99,34) if hb<.5 else tuple(V(lp((26,99,34),tuple(bo-V(X,0,Z)+V(18,8+16*op,4)),hb))),Rk='relax',Lk='relax',Rf=(.2,-.3,1),Lf=(-.2,-.3,1),Rp=(0,-1,0),Lp=(0,-1,0),face=fc,brv=[(3*i,-13*i,-3) for i in(1,2,3)])
    im=show(im,m,CJ1b,LK(pal=pal,lw=5.2)); im=odtop(im,CJ1b,1-.5*dk); m=Mod()
    if op<=.02: crbook(m,bo,rot(8),1.08)
    else: tome(m,bo,rot(8),op,1.24,'cb',GLB,t=1.3)
    lampdesk(m); pre=sm((g-SNZ+18)/14.)*(g<SNZ); sn=math.exp(-(g-SNZ)/5.) if g>=SNZ else 0; ct=dict(o=(2,97,-146),yaw=-14,k=1.06,g=g,tail=.5+.4*dk,puff=.7*dk*(g>OPN)+.4*sn,ear=.5*sn,face=dict(open=.62 if g<SNZ-14 else 1. if g<SNZ-4 else .04 if g<SNZ+12 else .55 if g<OPN else 1.,look=(-.05,-.8) if g<SNZ else (0,0) if g<OPN else (-.8,.1),pup=.35 if g<SNZ else .5 if g<OPN else .3),hea=(0 if g<OPN else -20,-16*pre+26*sn,0),sq=1+.08*pre-.12*sn); h=cat(m,ct); np_=V(h(0,-3,14.6))
    if g<SNZ: flake9(m,np_+V(0,0,2),rot(-14,0,g*1.2),.62)
    im=show(im,m,CJ1b,LK(pal=pal,ground=97.3,lw=5.2)); fx=Fx()
    if g>=SNZ: # it goes off, in several colours
        t=g-SNZ; c0=CJ1b.pr(np_)[0]
        for j in range(9):
            a=-.2+j*.13+math.pi; v=(26+7*(j%4)); x=c0[0]+math.cos(a)*v*t*.9; y=c0[1]+40+math.sin(a)*v*t*.3-18*t+1.1*t*t; r=17; c=CFL[j%6]; t<34 and [fx.ink([(x-math.cos(q*1.047+t*.2)*r,y-math.sin(q*1.047+t*.2)*r),(x+math.cos(q*1.047+t*.2)*r,y+math.sin(q*1.047+t*.2)*r)],np.full(2,5.),c) for q in range(3)]
        t<8 and [fx.ink([(c0[0]-60-q*4,c0[1]+30+q*16),(c0[0]-150-t*10,c0[1]+30+q*34)],np.array([6.,2.])*(1-t/8.)+1,'#f0ecf8') for q in(-2,-1,0,1,2)]
    im=lay(im,fx); p9=CJ1b.pr(V(50,132,-158))[0]; im=glow(im,p9[0],p9[1],420,'#ffd084',.22*(1-dk)) if dk<1 else im
    if op>.02:
        s=CJ1b.pr(bo+V(0,12,0))[0]; im=glow(im,s[0],s[1],560+30*math.sin(g),'#a8dcff',.5*op); fx=Fx(); rays_(fx,s[0],s[1],g,13,150+90*op,'#d8f0ff'); u=sm((g-OPN-14)/70.)
        # ice, by a four-year-old, on its way across the desk
        rg=random.Random(4)
        for j in range(int(46*u)): a=rg.uniform(-.1,3.24); r0=rg.uniform(.1,1.)*u; pt=CJ1b.pr(V(bo[0]+math.cos(a)*170*r0*1.3,97.6,min(-112,bo[2]+math.sin(a)*70*r0)))[0]; frost(fx,pt[0],pt[1],52+30*rg.random(),-1.57+rg.uniform(-1.1,1.1),g,CFL[j%6],4,j)
        im=lay(im,fx); im=snowx(im,g-OPN,int(70*u),1.1,(9,-5),3,al=min(1.,u*2))
        # one can see her breath
        fx=Fx(); q=((g-OPN-34)%26)/26.; s2=CJ1b.pr(V(X+4,128,Z+34))[0]; g>OPN+34 and fx.blob([(s2[0]+60*q+math.cos(b)*(18+46*q),s2[1]+10-30*q+math.sin(b)*(12+28*q)) for b in np.linspace(0,6.283,14)[:-1]],'#eaf4ff',int(120*(1-q))); im=lay(im,fx)
    return gr(im,shake(f,OPN,6,6))
@shot('s2',176)
def s2(f):
    """page nineteen has been looking forward to this"""
    g=two(f); WK,TN,GO=34,66,128; z=1.02+.10*sm(g/120.); wk=WK<=g<WK+8; u=sm((g-GO)/20.); mood='froh' if g<TN else 'lach'; im,T_=qpage(g,sunk=dict(mood='zu' if wk else mood,look=(-.5,.3) if g<TN else (-1.,.35),rot9=.02*max(0,g-TN),dx=-gl9(g,TN,GO)*250,dy=40*math.sin(g*.16)*(g>=TN),lit=.12+.3*u),open=.62 if not(70<=g<74 or 100<=g<104) else .05,look=(0,0) if g<TN+10 else (.9,.3),brow=(0,.6) if g<TN+10 else (.8,1.2),mouth='shut' if g<TN+30 else 'wob'); im=cv2.warpAffine(im,np.float32([[z,0,980*(1-z)],[0,z,520*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if u>0: im=snowx(im,g,int(260*u),1.5+2.2*u,(16,-7),7); im=cv2.addWeighted(im,1-.8*u*u,np.full_like(im,(214,236,255)),.8*u*u,0)
    return gr(im,(3*math.sin(g*2.3)*u,0))
def gl9(g,a,b): return sm((g-a)/float(b-a))
# ------------------------------------------------------------------ her entrance
CS3=Cam((0,132,372),(-4,124,0),48)
@shot('s3',262)
def s3(f):
    """a queen. from behind"""
    g=two(f); TRN,FACE,LGH,SEE=74,92,118,196; im=wbg('s3',CS3); th=sm((g-TRN)/16.); yaw=178-190*th+6*math.sin(math.pi*th); arm=1-sm((g-TRN+4)/12.); im,T_=qn(im,CS3,70,-60,yaw,g,che=(0,-4*arm,0),hea=(10*sm((g-SEE)/8.)-26*sm((g-FACE-6)/8.)*0,-6*arm+2+6*sm((g-FACE)/8.),0),Rh=(-46-20*arm,112+66*arm,18),Lh=(46+20*arm,112+66*arm,18),Rk='open' if arm>.3 else 'relax',Lk='open' if arm>.3 else 'relax',Rf=(-.6,.5+.4*arm,.2) if arm>.3 else (0,-1,.2),Lf=(.6,.5+.4*arm,.2) if arm>.3 else (0,-1,.2),look=(-.3,-.5) if g<SEE else (-.7,-.5),brow=(.2,1.) if g<SEE else (-1.2,1.4),open=.5 if g<SEE else .8,hairw=.35*math.sin(math.pi*th),swg=(-10*math.sin(math.pi*th),0),mouth='shut' if g<SEE else 'sad'); m=Mod(); tr=.8*math.sin(g*1.9); hd=sm((g-LGH)/7.); sh9=hd*2.4*math.sin(g*1.5)
    fc=dict(mouth='o',wide=.8,look=(.7,.4),brow=(1.6,1.8),pin=1) if g<FACE+10 else dict(mouth='flat',mw=.8,look=(.8,.4),brow=(1.8,1.8)) if g<LGH else dict(eyes='zu',mouth='grit',mw=.9,brow=(1.6,1.4)) if g<SEE else dict(mouth='flat',mw=.9,look=(.8,.4),brow=(1.6,1.8))
    G(m,-96,40,34,root=(tr,83,0),che=(0,6+8*hd,0),hea=(-26*hd*(g<SEE)+4,-6+10*hd,0),Rh=(-24,84,8) if hd<.1 else tuple(lp((-24,84,8),(-6,122+sh9,24),hd)),Lh=(24,84,8) if hd<.1 else tuple(lp((24,84,8),(8,121+sh9,25),hd)),Rk='relax' if hd<.3 else 'open',Lk='relax' if hd<.3 else 'open',Rf=(0,-1,.2) if hd<.3 else (.9,.6,0),Lf=(0,-1,.2) if hd<.3 else (-.9,.6,0),Rp=(1,0,.1) if hd<.3 else (0,.1,-1),Lp=(-1,0,.1) if hd<.3 else (0,.1,-1),face=fc,brv=[(2*i,-13*i,-4-3*i*math.sin(g*.3)) for i in(1,2,3)])
    cat(m,dict(o=(-158,0,80),yaw=44 if g<FACE+16 else 172,k=1.02,g=g,tail=.6,puff=.35*(g<FACE),face=dict(open=.7,look=(.6,.5),pup=.5))); im=show(im,m,CS3,LK(pal=PALD,lw=5.)); im=snowx(im,g,110,1.,(-6,9),2)
    if g<26: im=cv2.addWeighted(im,1-.9*(1-g/26.),np.full_like(im,(214,236,255)),.9*(1-g/26.),0)
    return gr(im)
# ------------------------------------------------------------------ what she looks like
CS4=Cam((0,170,300),(0,168,0),44)
def pane(im,cam,o,w,h,u,g,face=None):
    """a sheet of ice. it grows. u: 0..1"""
    P_=[(-w,0),(-w*.9,h*.55),(-w*.5,h*.94),(-w*.1,h),(w*.4,h*.92),(w*.92,h*.6),(w,0)]; q=[tuple(cam.pr(V(o)+V(x*(.3+.7*u),y*u,0))[0]) for x,y in P_]; fx=Fx(); fx.poly(q,'#bfe4ff',150); im=lay(im,fx)
    if face is not None: im=face(im,q)
    fx=Fx(); [fx.ink([(x+dx,y+dy) for x,y in q],np.full(len(q),6.),c) for dx,dy,c in((0,0,'#3f8fe0'),(5,-4,'#6fb0f0'))]; [fx.ink([(q[1][0]+(q[4][0]-q[1][0])*a,q[1][1]+30+80*b),(q[1][0]+(q[4][0]-q[1][0])*(a+.16),q[1][1]-10+80*b)],np.array([3.,7.,3.])[:2],'#ffffff',190) for a,b in((.14,.5),(.22,.62),(.7,.9))]; return lay(im,fx)
@shot('s4',250)
def s4(f):
    """there's a mirror in every fairy tale"""
    g=two(f); GRW,LKN,TCH,SCR=22,54,86,150; im=wbg('s4',CS4,.82); x=-66; yaw=38-6*sm(g/20.); sc=g>=SCR; t=g-SCR; tch=sm((g-TCH)/8.)*(1-sm((g-SCR+4)/4.)); u=sm((g-GRW)/18.); lk=(.5,-.1)
    pose=dict(che=(0,2,0) if not sc else (0,-10,0),hea=(14,2+3*math.sin(g*.1),6*math.sin((g-LKN)*.09)*(LKN<g<TCH)) if not sc else (6,-14,3*math.sin(g*2.1)),Rh=(-40,110,22) if not sc else (-34,196,26),Lh=tuple(lp((44,108,26),(66,160,44),u)) if g<LKN+10 else tuple(lp((44,130,40),(10,190,30),tch)) if not sc else (34,196,26),Lk='open' if g<LKN+10 or sc else 'point' if 'point' in HANDS else 'relax',Rk='relax' if not sc else 'open',Lf=(.6,.7,.3) if g<LKN+10 else (-.5,.7,.1) if not sc else (.2,.9,.2),Rf=(0,-1,.2) if not sc else (-.2,.9,.2),Rp=(1,0,.1) if not sc else (.8,0,.5),Lp=(-1,0,.1) if not sc else (-.8,0,.5),look=lk if not sc else (0,.2),open=.55 if g<LKN else .9 if g<TCH+20 else 1.,brow=(.2,1.) if g<LKN+8 else (1.2,1.4),pup=1. if g<TCH else .6 if not sc else .3,mouth='shut' if g<LKN+8 else 'o' if g<TCH else 'wob' if not sc else 'schrei',hairw=0 if not sc else .7*min(1,t/6.))
    im,T_=qn(im,CS4,x,-20,yaw,g,**pose)
    def mir(im,q):
        pts=np.array(q); mk=np.zeros((H,W),np.uint8); cv2.fillPoly(mk,[np.round(pts*8).astype(np.int32)],255,cv2.LINE_AA,3); a=im.copy(); b,_=qn(np.full_like(im,(150,196,236)),CS4,118+0,-60,-34,g,tag='q2',lw=4.4,**{**pose,**dict(hea=(-pose['hea'][0],pose['hea'][1],-pose['hea'][2]),look=(-lk[0],lk[1]) if not sc else (0,.2),Lh=(40,110,22),Rh=tuple(V(pose['Lh'])*V(-1,1,1)),Lk='relax',Rk=pose['Lk'],Rf=tuple(V(pose['Lf'])*V(-1,1,1)),Lf=(0,-1,.2),Rp=(1,0,.1),Lp=(-1,0,.1))}); b=cv2.addWeighted(b,.80,np.full_like(b,(176,216,250)),.20,0); al=(mk/255.*min(1,max(0,(u-.6)/.4))).astype(np.float32)[...,None]; return np.clip(a*(1-al)+b*al,0,255).astype(np.uint8)
    if u>0 and not sc: im=pane(im,CS4,(104,58,20),66,196,u,g,mir if u>.6 else None)
    fx=Fx()
    if sc and t<30: # that was the mirror
        c0=CS4.pr(V(104,150,20))[0]; rg=random.Random(3)
        for j in range(26): a=rg.uniform(0,6.283); v=rg.uniform(14,46); px=c0[0]+rg.uniform(-120,120)+math.cos(a)*v*t; py=c0[1]+rg.uniform(-190,190)+math.sin(a)*v*t*.8+1.4*t*t; r=rg.uniform(14,40); b=t*.3*rg.choice((-1,1))+j; q=[(px+math.cos(b+k)*r*l,py+math.sin(b+k)*r*l) for k,l in((0,1.2),(2.2,.8),(4.1,1.))]; fx.poly(q,'#bfe4ff',220); fx.ink(q+[q[0]],np.full(4,4.),'#3f8fe0')
        s=CS4.pr(T_['h'](0,-2,20))[0]; [fx.ink([(s[0]+math.cos(a)*(150+t*6),s[1]+math.sin(a)*(130+t*6)),(s[0]+math.cos(a)*(240+t*16),s[1]+math.sin(a)*(200+t*14))],np.array([10.,3.])*(1-t/30.)+1,CFL[j%6]) for j,a in enumerate(np.linspace(0,6.283,17)[:-1])]
    im=lay(im,fx)
    if sc: # and everything gets some
        fx=Fx(); u9=sm(t/40.); rg=random.Random(8)
        for j in range(int(70*u9)): e=rg.choice((0,1,2,3)); px,py,a=(rg.uniform(0,W),0,1.57) if e==0 else (0,rg.uniform(0,H),0.) if e==1 else (W,rg.uniform(0,H),3.14) if e==2 else (rg.uniform(0,W),H,-1.57); frost(fx,px,py,rg.uniform(120,330)*min(1,u9*1.4),a,g,CFL[j%6],4,j+50)
        im=lay(im,fx)
    im=snowx(im,g,70 if not sc else 150,1.,(-6,9) if not sc else (-6-2*min(t,14),9),5); b=math.exp(-t/16.)*9 if sc else 0; return gr(im,(b*math.sin(g*2.7),b*math.cos(g*3.1)))
# ------------------------------------------------------------------ warm
def sun9(im,cam,p,R_,g,**k):
    """him, somewhere in the room"""
    s=cam.pr(V(p))[0]; r=R_*cam.F/((V(p)-cam.p)@cam.f); return sunny(im,s[0],s[1],r,g,**k),s,r
DRC=('#8fcf5a','#f4862a','#a04cc8','#f27aa8','#3f8fe0','#a04cc8','#8fcf5a','#f4862a')
def runs9(im,cam,T_,g,u,n=8,wind=0,drop=1,fl=0):
    """she runs. in the way that paint does. u: how much"""
    if u<=.01: return im
    fx=Fx(); rg=random.Random(6); h,c,b=T_['h'],T_['c'],V(T_['bot']); A=[(h(0,-15,9),0,1.),(h(-13,-20,4),1,1.),(h(13,-18,4),1,1.),(c(-11,28,13),2,1.5),(c(8,20,14),2,1.7),(c(1,-2,15),3,1.6),(b+V(-26,52,22),2,1.8),(b+V(14,66,24),5,2.0),(b+V(32,40,12),2,1.4),(h(-5,-6,15),6,.9),(h(6,-8,14),6,.9),(h(-9,20,6),7,1.)]
    for j,(p,ci,l) in enumerate(A[:n+4]):
        s=cam.pr(V(p))[0]; k=cam.F/((V(p)-cam.p)@cam.f); L=l*u*22*k*(.8+.2*math.sin(g*.13+j)); w=2.0*k; q=[(s[0]+math.sin(j+t*2.4)*1.2*k+wind*t*t*L*.4,s[1]+t*L) for t in np.linspace(0,1,7)]; c9=DRC[ci]; fx.ink(q,np.linspace(.5,1.5,7)*w+6,'#2a1c3a',255); fx.ink(q,np.linspace(.5,1.5,7)*w,c9); e=q[-1]; fx.blob([(e[0]+math.cos(a)*w*1.15,e[1]+math.sin(a)*w*1.4) for a in np.linspace(0,6.283,11)[:-1]],c9)
        if drop: # and drops
            per=26+int(rg.random()*22); t=(g+rg.random()*60)%per
            if t<16 and rg.random()<.4+u: y=e[1]+.09*k*t*t*2.2; x=e[0]+wind*t*3; ym=cam.pr(V(p[0],fl,p[2]))[0][1]; y<ym and fx.blob([(x,y-2.4*w),(x+w*1.1,y),(x,y+w*1.3),(x-w*1.1,y)],c9)
    return lay(im,fx)
def pud9(im,cam,p,r,g,seed=1,n=7):
    """what she has lost, on the floor"""
    fx=Fx(); rg=random.Random(seed)
    for j in range(n):
        a=rg.uniform(0,6.283); d=rg.uniform(0,.75)*r; c=V(p)+V(math.cos(a)*d*1.3,.2,math.sin(a)*d); q=rg.uniform(.35,.7)*r; fx.blob([tuple(cam.pr(c+V(math.cos(b)*q*(1+.16*math.sin(3*b+j)),0,math.sin(b)*q*.8*(1+.14*math.cos(2*b+j))))[0]) for b in np.linspace(0,6.283,17)[:-1]],DRC[(j*3+seed)%8],235)
    return lay(im,fx)
def warmer(im,s,k,r=900):
    """it does get warm next to him"""
    return glow(im,s[0],s[1],r,'#ffb84a',k)
CS5=Cam((0,160,318),(4,154,0),46)
@shot('s5',206)
def s5(f):
    """good morning"""
    g=two(f); UP,DR,TRN,SNG,NO=30,78,104,128,164; im=wbg('s5',CS5,.84); u=sm((g-UP)/40.); sn=sm((g-SNG)/12.)*(1-sm((g-NO)/5.)); by=6*math.sin(g*.12); no=sm((g-NO)/6.); im,s,r=sun9(im,CS5,V(-62+26*sn-46*no,40+162*u-8*sn+by*(1-sn)+10*no,-30),39,g,look=(.8,.1) if g<TRN+10 or no>.5 else (.9,-.1),mood='froh' if g<SNG-6 else 'selig' if g<NO else 'o' if g<NO+16 else 'froh',lit=.35*u+.3*sn,rot9=.03*g,sq=.35*sn*math.sin(g*.5)); im=warmer(im,s,.22*u+.12*sn)
    br=math.sin(g*.42)*(1-sm((g-UP-14)/12.)); tn=sm((g-TRN)/12.); ml=.10*sm((g-DR)/40.)+.10*sn
    im,T_=qn(im,CS5,40,20,-6,g,melt=ml,che=(0,6+4*br-10*no,-4*sn+8*no),hea=(-38*tn+10*no,10+3*br-14*tn*0-6*no,-6*tn+12*no),Rh=(-38,104+3*br,22) if no<.1 else tuple(lp((-38,104,22),(-52,150,38),no)),Lh=(38,104+3*br,22) if no<.1 else tuple(lp((38,104,22),(44,190,14),no)),Rk='fist' if g<UP+20 else 'relax' if no<.5 else 'open',Lk='fist' if g<UP+20 else 'relax' if no<.5 else 'open',Rf=(0,-1,.3) if no<.3 else (-.5,.8,.4),Lf=(0,-1,.3) if no<.3 else (.3,.9,.2),Rp=(1,0,.1) if no<.3 else (-.4,0,.9),Lp=(-1,0,.1),look=(0,.1) if g<UP+16 else (-.8,.1) if g<DR else (0,-1.) if g<TRN else (-1.,0),open=.5 if g<UP+16 else .75 if g<DR else .85 if g<TRN else .7 if g<SNG else 1.,brow=(-1.6,1.4) if g<UP+20 else (.6,1.2) if g<SNG else (1.6,1.6) if g<NO else (-1.6,1.8),pup=.9 if g<SNG else .45,mouth='grit' if g<UP+20 else 'shut' if g<DR else 'wob' if g<SNG else 'o' if g<NO else 'schrei' if g<NO+18 else 'grit')
    im=runs9(im,CS5,T_,g,.25*sm((g-DR+4)/50.)+.35*sn+.1*no,2); fx=Fx()
    if DR<=g<DR+22: t=g-DR; n_=CS5.pr(T_['h'](0,-3,17))[0]; q=min(1,t/9.); y=n_[1]+(0 if t<10 else 1.9*(t-10)**2); w=9*q; fx.blob([(n_[0],y-w*1.9),(n_[0]+w,y+2),(n_[0],y+w*1.3),(n_[0]-w,y+2)],'#2a1c3a'); fx.blob([(n_[0],y-w*1.5),(n_[0]+w*.7,y+2),(n_[0],y+w*.9),(n_[0]-w*.7,y+2)],'#8fcf5a')
    if SNG+4<=g<NO: # hearts, in wax
        for j in range(3):
            t=(g-SNG-4-j*9); 
            if 0<=t<30: x=s[0]-40+j*46+10*math.sin(t*.3+j); y=s[1]-r-30-t*5; q=(16+5*j)*(1-t/34.); fx.blob([(x,y+q),(x-q,y-q*.1),(x-q*.55,y-q*.9),(x,y-q*.35),(x+q*.55,y-q*.9),(x+q,y-q*.1)],'#e0304a')
    im=lay(im,fx); im=snowx(im,g,90,1.,(-6,9),12); return gr(im,shake(f,NO+2,5,8))
# ------------------------------------------------------------------ how to get rid of somebody who likes you
CS6=Cam((0,132,410),(0,122,0),48)
def cube9(im,cam,o,s,g,al=1.):
    """a block of ice"""
    o=V(o); q=lambda x,y,z:tuple(cam.pr(o+V(x*s,y*s,z*s))[0]); fx=Fx(); fx.poly([q(-1,-1,1),q(1,-1,1),q(1,1,1),q(-1,1,1)],'#a8d8ff',int(118*al)); fx.poly([q(-1,1,1),q(1,1,1),q(1.0,1.0,-1),q(-1,1,-1)],'#e4f4ff',int(170*al)); fx.poly([q(1,-1,1),q(1,-1,-1),q(1,1,-1),q(1,1,1)],'#6fb0f0',int(140*al)); im=lay(im,fx); fx=Fx(); E=[((-1,-1,1),(1,-1,1)),((1,-1,1),(1,1,1)),((1,1,1),(-1,1,1)),((-1,1,1),(-1,-1,1)),((-1,1,1),(-1,1,-1)),((1,1,1),(1,1,-1)),((-1,1,-1),(1,1,-1)),((1,-1,1),(1,-1,-1)),((1,-1,-1),(1,1,-1))]
    for j,(a,b) in enumerate(E): p0,p1=q(*a),q(*b); rg=random.Random(j+int(g//6)); [fx.ink([(p0[0]+rg.uniform(-4,4),p0[1]+rg.uniform(-4,4)),((p0[0]+p1[0])/2+rg.uniform(-4,4),(p0[1]+p1[1])/2+rg.uniform(-4,4)),(p1[0]+rg.uniform(-4,4),p1[1]+rg.uniform(-4,4))],np.full(3,6.),'#3f8fe0') for _ in (0,1)]
    [fx.ink([q(-.7+a,.1+a*.2,1),q(-.3+a,.7+a*.2,1)],np.full(2,9.),'#ffffff',200) for a in(0,.26)]; return lay(im,fx)
@shot('s6',318)
def s6(f):
    """one: ice. two: wind. three: literature"""
    g=two(f); B,C=104,204; im=wbg('s6',CS6,.84); m=Mod(); fx9=Fx(); X=84; base=dict(che=(0,2,0),hea=(0,0,0)); yaw=-34; sp=None; sk=dict(mood='froh',look=(.8,.1)); cube=0; ml=.12; inb=(False,1.); hands=dict(Rh=(-42,108,24),Lh=(42,108,24),Rk='relax',Lk='relax',Rf=(0,-1,.2),Lf=(0,-1,.2)); fc=dict(look=(-.2,0),brow=(-1.2,1.4),mouth='grit',open=.7); im2=None
    bob=7*math.sin(g*.13)
    if g<B: # one
        HIT,LND,GLW,OUT=18,40,62,86; w=sm(g/9.)*(1-sm((g-HIT-12)/8.)); fz=sm((g-HIT)/8.)*(1-sm((g-GLW)/24.)); fy=0 if g<LND-8 else min(1.,((g-LND+8)/8.)**2); up=sm((g-OUT+4)/12.); sp=V(-84,176+bob*(1-fz)-(134*fy)*(1-up),0); cube=fz; sk=dict(mood='froh' if g<8 else 'o' if g<HIT+6 else 'kalt' if g<GLW-4 else 'zu' if g<OUT else 'lach',look=(.8,.1),lit=.3+.5*sm((g-GLW+6)/14.)*(1-up)); hands.update(Rh=lp((-42,108,24),(-34,164,52) if g>=10 else (-30,190,-10),w),Rk='open' if w>.2 else 'relax',Rf=(-.1,.5,.9) if w>.2 else (0,-1,.2),Rp=(0,-.8,.5) if w>.2 else (1,0,.1)); base=dict(che=(0,-8*sm(g/9.)*(g<10)+12*w*(g>=10),0),hea=(0,-4,0)); fc=dict(look=(-.2,0),brow=(-1.4,1.4),mouth='schrei' if 8<=g<HIT+8 else 'grit' if g<LND else 'smile',open=.8 if g<LND else .55,eyes='zu' if LND+8<=g<GLW else None) if g<OUT else dict(look=(-.4,.2),brow=(1.4,1.4),mouth='o',open=1.,pup=.5)
        if LND+4<=g<GLW+8: q=math.sin((g-LND)*.9); hands=dict(Rh=(-9+5*q,128,38),Lh=(9-5*q,128,38),Rk='open',Lk='open',Rf=(.4,.8,.2),Lf=(-.4,.8,.2),Rp=(1,0,.1),Lp=(-1,0,.1))
        if 10<=g<HIT+12: im2=('blast',V(X,0,20)+rot(yaw)@V(hands['Rh']),sp)
    elif g<C: # two
        t=g-B; INH,BLW,GONE,BCK=0,16,44,66; in_=sm(t/12.)*(1-sm((t-BLW)/4.)); bl_=(BLW<=t<GONE); u=bl((t-BLW-3)/float(GONE-BLW-6)); a=t<GONE; bk=sm((t-BCK)/14.)
        if a: sp=V(-84+30*u*0+60*u,176+bob*(1-u)+40*math.sin(math.pi*u),-1500*u**1.7); sk=dict(mood='lach' if t<BLW else 'o' if u<.2 else 'lach',look=(.8,0),rot9=u*16)
        elif bk>0: sp=V(X+74,60+134*bk+bob*.6,-26); sk=dict(mood='zu' if t<BCK+18 else 'lach',look=(-1.,.1),lit=.3+.3*bk)
        pr=sm((t-GONE-4)/8.)*(1-sm((t-BCK-16)/4.)); hands=dict(Rh=(-36-8*in_,112+16*in_,30-20*in_),Lh=(36+8*in_,112+16*in_,30-20*in_),Rk='fist',Lk='fist',Rf=(0,-.6,.8),Lf=(0,-.6,.8)) if pr<.4 else dict(Rh=(-34,108,16),Lh=(34,108,16),Rk='relax',Lk='relax',Rf=(.5,-.8,.2),Lf=(-.5,-.8,.2)); base=dict(che=(26*pr,-14*in_+(14 if bl_ else 0)*sm((t-BLW)/3.)-4*pr,0),hea=(16*pr+30*sm((t-BCK-18)/5.),-10*in_+(8 if bl_ else 0)-6*pr,0)); fc=dict(look=(-.2,0),brow=(-1.2,1.4),mouth='shut' if t<BLW else 'o',open=.6) if t<GONE+4 else dict(eyes='zu',mouth='smile',brow=(.2,1.),open=.6) if t<BCK+16 else dict(look=(.9,0),mouth='wob',brow=(1.8,1.6),open=1.,pup=.4); ml=.14+.10*bk
        if bl_: im2=('wind',None,sp)
    else: # three
        t=g-C; TK,SN,HOP,BST=10,26,34,78; yaw=-34; ml=.24+.22*sm((t-HOP)/40.); sn=sm((t-SN+4)/5.); br=t>=BST; hp=(abs(math.sin(t*.75))*9*(HOP<=t<BST)); 
        if t<SN: u=sm(t/13.); v=sm((t-13)/12.); bc=V(X,0,20)+rot(yaw)@V(0,136,56); sp=V(lp(tuple(V(X+74-190*u,194+bob*.6+34*math.sin(math.pi*u),-26+46*u)),tuple(bc),v)); sk=dict(mood='lach' if t<13 else 'o',look=(.8*(1-v),-.1),lit=.4); inb=(t>=13,1-.42*v)
        elif br: v=bl((t-BST)/14.); sp=V(lp((30,138,60),(-56,196+bob,20),v)); sk=dict(mood='lach',look=(.6,-.1),lit=.7,sq=.8*math.exp(-(t-BST)/6.)*math.sin((t-BST)*1.1))
        wd=30*(1-sn)+0; hc=(0,132+hp*.6,46); hands=dict(Rh=(hc[0]-20-wd,hc[1],hc[2]),Lh=(hc[0]+20+wd,hc[1],hc[2]),Rk='claw',Lk='claw',Rf=(.5,.2,.9),Lf=(-.5,.2,.9),Rp=(1,0,-.1),Lp=(-1,0,-.1)) if t>=TK-4 and not br else dict(Rh=(-44,96,20),Lh=(44,96,20),Rk='open',Lk='open',Rf=(-.4,-.8,.3),Lf=(.4,-.8,.3)) if br else hands; base=dict(che=(0,8+3*math.sin(t*.75)*(HOP<=t<BST)-14*br*math.exp(-(t-BST)/10.),0),hea=(0,6-10*br,3*math.sin(t*1.5)*(HOP<=t<BST))); fc=dict(look=(-.2,-.2),brow=(-1.6,1.6),mouth='grit',open=.8) if t<HOP else dict(look=(-.1,-.7),brow=(1.2,1.6),mouth='grit' if t<HOP+22 else 'wob',open=1.,pup=.5) if t<BST else dict(look=(-.6,.1),brow=(1.9,1.),mouth='sad' if t>BST+10 else 'schrei',open=.8,pup=.7)
    ct=None
    if sp is not None and not inb[0]:
        im,s,r=sun9(im,CS6,sp,36*(1-.12*cube)*(1.22 if g>=C+78 else 1.),g,**sk); near=1 if sp[2]>-300 else max(0,1+(sp[2]+300)/500.); im=warmer(im,s,.20*near*(1-.8*cube),760)
        if cube>.02: im=cube9(im,CS6,(sp[0],sp[1] if cube>.98 else max(sp[1]-(1-cube)*30,44*cube),0),44*cube**.6,g)
    if g>=60 and g<B+30: im=pud9(im,CS6,(-84,0,6),36*sm((g-62)/24.),g,3,3)
    im,T_=qn(im,CS6,X,20,yaw,g,melt=ml,**{**base,**hands,**fc}); im=runs9(im,CS6,T_,g,(ml-.08)*1.7,3 if g<C else 8)
    if g>=C+6 and g<C+78: # the book: something large with a good lock
        t=g-C; sn=sm((t-26+4)/5.); hp=abs(math.sin(t*.75))*9*(34<=t<78)*.6; o=V(X,0,20)+rot(yaw)@V(0,134+hp,50); a=(1-sn)*52*sm((t-6)/6.); m=Mod(); R0=rot(yaw,0,3*math.sin(t*1.5)*(t>=34))
        for sd in(-1,1): A=R0@rot(sd*(90-a) if 0 else 0,0,0)@rot(sd*a,0,0); m.box(o+R0@V(sd*(4.6+ (20*math.sin(math.radians(a)))),0,8*math.cos(math.radians(a))*0+0),R0@rot(-sd*(90-a),0,0),(23,28,2.0),1.,PLU if 'PLU' in globals() else GLB,'bb',('l',sd),None,0); m.box(o+R0@V(sd*(2.6+19*math.sin(math.radians(a))),0,.4),R0@rot(-sd*(90-a),0,0),(21,26,1.6),.5,CRD,'bb',('p',sd),None,0)
        m.cone(o+R0@V(0,-28,-23),o+R0@V(0,28,-23),4.6,4.6,GLB,'bb','sp',None,0,.6,1,R0[:,2]); im=show(im,m,CS6,LK(pal=PALD,lw=5.)); s=CS6.pr(o)[0]
        if t>=34: k9=sm((t-34)/40.); im=glow(im,s[0],s[1],190+150*k9,'#ffc84a',.3+.5*k9); fx=Fx(); rays_(fx,s[0],s[1],g,11,110+60*k9,'#ffd61f'); [fx.blob([(s[0]+(-40+j*28)+12*math.sin(t*.2+j)+math.cos(b)*(14+q*26),s[1]-120-q*150+math.sin(b)*(12+q*22)) for b in np.linspace(0,6.283,13)[:-1]],'#5a5068',int(150*(1-q)*k9)) for j in range(4) for q in[((t*.035+j*.27)%1)]]; im=lay(im,fx)
    if inb[0] and sp is not None: im,s,r=sun9(im,CS6,sp,36*inb[1],g,**sk)
    if g>=C+78: # it was very dry reading
        t=g-C-78; fx=Fx(); c0=CS6.pr(V(X,0,20)+rot(yaw)@V(0,134,50))[0]; rg=random.Random(5)
        for j in range(26): a=rg.uniform(0,6.283); v=rg.uniform(8,30); q=t; x=c0[0]+math.cos(a)*v*min(q,14)+16*math.sin(q*.2+j); y=c0[1]+math.sin(a)*v*min(q,14)*.7+max(0,q-8)*5.; b=q*.12*(1 if j%2 else -1)+j; w=rg.uniform(16,30); P_=[(x+math.cos(b+z)*w*l,y+math.sin(b+z)*w*l*.8) for z,l in((.6,1),(2.4,.9),(3.8,1.1),(5.4,.8))]; fx.poly(P_,'#efe2c4' if j%3 else '#5a4a52',240); fx.ink(P_+P_[:1],np.full(5,3.),'#2a1c3a')
        t<10 and rays_(fx,c0[0],c0[1],g,15,160+30*t,'#ffe89a'); im=lay(im,fx)
    if im2 and im2[0]=='blast':
        fx=Fx(); a=CS6.pr(im2[1])[0]; b=CS6.pr(im2[2])[0]; u0,u1=bl((g-10)/6.),bl((g-24)/6.); rg=random.Random(int(g)//2)
        for q in range(5): P_=[(a[0]+(b[0]-a[0])*t+(rg.uniform(-26,26) if 0<t<1 else 0),a[1]+(b[1]-a[1])*t+(rg.uniform(-26,26)+ (q-2)*22*math.sin(math.pi*t))) for t in np.linspace(u1,u0,9)]; fx.ink(P_,np.linspace(4,13,9),('#3f8fe0','#bfe4ff','#6fb0f0','#ffffff','#3f8fe0')[q])
        im=lay(im,fx)
    if im2 and im2[0]=='wind':
        fx=Fx(); a=CS6.pr(T_['h'](0,-10,16))[0]; rg=random.Random(2); vp=CS6.pr(V(-24,186,-1500))[0]
        for j in range(60): p=((g*.045*rg.uniform(.8,1.3)+rg.random())%1.); e=(vp[0]+rg.uniform(-140,140),vp[1]+rg.uniform(-120,120)); mid=(300+rg.uniform(-120,120),a[1]+rg.uniform(-160,160)); q=lambda t:((1-t)**2*a[0]+2*t*(1-t)*mid[0]+t*t*e[0],(1-t)**2*a[1]+2*t*(1-t)*mid[1]+t*t*e[1]); x,y=q(p); x2,y2=q(max(0,p-.07)); w=11*(1-p)+3; j%2 and fx.ink([(x2,y2),(x,y)],np.array([1.,w]),'#f4f8ff',220); j%2==0 and [fx.ink([(x-math.cos(z*1.047+g*.2)*w*2,y-math.sin(z*1.047+g*.2)*w*2),(x+math.cos(z*1.047+g*.2)*w*2,y+math.sin(z*1.047+g*.2)*w*2)],np.full(2,w*.5),CFL[j%6]) for z in range(3)]
        im=lay(im,fx)
    im=snowx(im,g,90,1.,(-6,9),13); s0,s1=shake(f,18,5,8); a0,a1=shake(f,40,8,8); b0,b1=shake(f,C+24,6,6); c0,c1=shake(f,C+78,9,10); return gr(im,(s0+a0+b0+c0,s1+a1+b1+c1))
# ------------------------------------------------------------------ away
def sledge(m,o,g,k=1.,tag='sl'):
    """ice, scribbled together in passing. runs toward +z"""
    o=V(o); f=lambda x,y,z:o+V(x,y,z)*k; r=math.sin(g*.8)*1.2
    for s in(-1,1): m.chain([f(s*30,6,-52),f(s*30,5,0),f(s*30,5,44),f(s*30,12,66),f(s*28,30,78),f(s*26,42,68)],[4*k]*5+[3*k],QGL,tag,('r',s),None,0); [m.cone(f(s*30,6,z),f(s*26,24,z),2.6*k,2.6*k,QGL,tag,('p',s,z),None,0) for z in(-36,30)]
    m.box(f(0,25+r*.3,-4),rot(0),(32*k,3*k,50*k),1.6*k,QTR,tag,'d',None,0); m.box(f(0,44,-52),rot(0,-14,0),(32*k,22*k,3*k),2*k,QTR,tag,'b',None,0); m.chain([f(-26,40,69),f(0,46,72),f(26,40,69)],[2.6*k]*3,QGL,tag,'h',None,0)
def tracks9(im,cam,xs,z0,z1,cs,w=5.):
    """two lines, right to the end of the page"""
    fx=Fx()
    for x,c in zip(xs,cs):
        P_=[]
        for z in np.linspace(z0,z1,40):
            d=(V(x,.4,z)-cam.p)@cam.f
            if d>30: P_.append((cam.pr(V(x+2.5*math.sin(z*.05+x),.4,z))[0],w*cam.F/d))
        if len(P_)>2: fx.ink([tuple(p) for p,_ in P_],np.array([q for _,q in P_]),c,225)
    return lay(im,fx)
def clump(fx,cam,p,r,seed,g,al=255):
    """a lump of snow. somebody has got at it"""
    s=cam.pr(V(p))[0]; k=cam.F/max(40.,((V(p)-cam.p)@cam.f)); rg=random.Random(seed); R9=r*k; q=[(s[0]+math.cos(a)*R9*(1+.13*math.sin(3*a+seed)+.08*math.cos(5*a)),s[1]+math.sin(a)*R9*.86*(1+.1*math.cos(2*a+seed))) for a in np.linspace(0,6.283,19)[:-1]]; fx.blob([(s[0]+(x-s[0])*(1+4.5/max(R9,8)),s[1]+(y-s[1])*(1+4.5/max(R9,8))) for x,y in q],'#2a1c3a',al); fx.blob(q,'#aebfee',al); fx.blob([(s[0]-R9*.10+(x-s[0])*.84,s[1]-R9*.12+(y-s[1])*.80) for x,y in q],'#f2f6ff',al)
    if seed%3==0 and R9>16: c=CFL[(seed//3)%6]; n=7; th=rg.uniform(-.6,.6); fx.ink([(s[0]+math.cos(th)*((-1)**i*R9*.42)-math.sin(th)*(-R9*.4+i*R9*.8/n),s[1]+math.sin(th)*((-1)**i*R9*.42)+math.cos(th)*(-R9*.4+i*R9*.8/n)) for i in range(n+1)],np.full(n+1,max(3.,R9*.085)),c,al)
@shot('s7',196)
def s7(f):
    """she leaves. he comes too"""
    g=float(f); v=15.; z0=-1000+v*g; sw=8*math.sin(g*.09); cam=Cam((-120+sw,104+2*math.sin(g*1.2),z0+330),(8,136+2*math.sin(g*1.0),z0-60),54) if not 62<=g<106 else Cam((-104+sw,158+2*math.sin(g*1.2),z0+226),(-30,172+2*math.sin(g*1.0),z0-60),53); im=ownt(cam,.84,1.); im=tracks9(im,cam,(-30,30),z0-1500,z0+40,('#3f8fe0','#3f8fe0')); LB=(44,92); bk=sm((g-LB[0])/9.)*(1-sm((g-LB[1])/9.)); hop=abs(math.sin(g*.17)); HIT=74
    sx=46*math.sin(g*.085+2.6); sp=V(sx-40,150+46*hop+(40 if g>150 else 0)*0,z0-190+60*sm((g-100)/60.)); h_=g>=HIT and g<HIT+34
    # what it does to the shelves when somebody like him goes by
    fx=Fx(); rg=random.Random(12); av=sm((g-96)/60.); L=[]
    for j in range(170):
        zc=z0-260-rg.uniform(0,900); s=rg.choice((-1,1)); per=46; q=(g*1.+rg.uniform(0,per))%per; t0=rg.random(); zz=math.floor(zc/60.)*60+rg.uniform(-20,20); y=max(8,(120+rg.uniform(0,150))-.42*q*q); x=s*(192-min(q,26)*rg.uniform(1.,3.4)); L.append((zz,(x,y,zz),rg.uniform(9,22),j,rg.random()<.22+.78*av))
    for zz,p,r_,j,on in sorted(L): on and clump(fx,cam,p,r_,j,g)
    im=lay(im,fx)
    im,s,r=sun9(im,cam,sp,54,g,look=(.4,.35),mood='o' if h_ and g<HIT+12 else 'zu' if h_ else 'lach' if hop>.5 else 'froh',lit=.5,rot9=.25*math.sin(g*.085),sq=.5*(1-hop)-.2); im=warmer(im,s,.20,900)
    if h_: # it fits him, in a way
        t=g-HIT; q=1-sm((t-14)/18.); fx=Fx(); n=16; P_=[(s[0]+math.cos(a)*r*(.98+.09*math.sin(a*5+1)),s[1]-r*.42-math.sin(a)*r*.78*q) for a in np.linspace(0,3.1416,n)]+[(s[0]-r*(.9-.35*i)*.98,s[1]-r*.42+(r*(.10+.30*(1-q)) if i%2 else r*.02)) for i in range(1,5)]; 
        if q>.05: fx.blob([(x+(x-s[0])*.03,y-3) for x,y in P_],'#2a1c3a'); fx.blob(P_,'#eef4ff'); fx.ink([(s[0]-r*.5+j*r*.25,s[1]-r*(.62+.5*q*(1-abs(j-2)*.3))) for j in range(5)],np.full(5,r*.09),'#3f8fe0')
        im=lay(im,fx)
    by=2.2*abs(math.sin(g*.7)); thr=[(HIT-26,HIT-14),(HIT-14,HIT)]; th=sm((g-HIT+22)/8.)*(1-sm((g-HIT+9)/4.)); fl=sm((g-HIT+11)/4.)*(1-sm((g-HIT-2)/8.)); m=Mod(); sledge(m,(0,by,z0),g,1.08)
    T_=QN(m,0,z0-8,0,'qn',28+by,g=g,k=.96,lipc=1.,cheek=1.,melt=.22,pel=(0,8,0),che=(-70*bk+0,14+3*math.sin(g*.7),3*math.sin(g*.31)),hea=(-62*bk,4-6*bk,4*math.sin(g*.4)),Rh=tuple(lp((-24,104,58),(-54,158 if th<.5 else 176,-10),bk)),Rk='fist' if fl<.3 else 'open',Rf=(0,.2,1) if bk<.4 else (-.3,.8,-.4),Rp=(0,-1,.2),Lh=(24,104,58),Lk='fist',Lf=(0,.2,1),Lp=(0,-1,.2),look=(0,.1) if bk<.4 else (-.8,.1),brow=(-1.4,1.5) if bk<.5 or g<HIT else (1.4,1.6),open=.85,mouth='grit' if g<HIT+4 else 'o' if g<HIT+22 else 'schrei' if g>150 else 'wob',hairw=.95,swg=(0,-30),train=(0,-1),heart=1)
    im=showq(im,m,cam,LK(pal=palq(ALLC),lw=4.8),ALLC,g,cam.pr(T_['c'](0,20,0))[0]); im=runs9(im,cam,T_,g,.45,8,wind=-.2)
    if HIT-13<=g<HIT: u=(g-HIT+13)/13.; a=V(-54,190,z0-30); b=sp+V(0,14,50); p=a+(b-a)*u+V(0,34*4*u*(1-u),0); fx=Fx(); clump(fx,cam,p,11,3,g); im=lay(im,fx)
    # what comes off her, and stays behind
    fx=Fx(); rg=random.Random(4)
    for j in range(20): per=20; q=(g+rg.uniform(0,per))%per; p=V(rg.uniform(-44,44),rg.uniform(60,170)-1.1*q-.12*q*q,z0-50-15.*q); s2=cam.pr(p)[0]; w=2.8*cam.F/((p-cam.p)@cam.f); fx.blob([(s2[0]+math.cos(a)*w*1.4,s2[1]+math.sin(a)*w) for a in np.linspace(0,6.283,9)[:-1]],DRC[j%8])
    streaks(fx,g,0,9,'#e8f0ff',60,3,(300,1100)); im=lay(im,fx); im=snowx(im,g,80,1.1,(-26,7),14); b=.0+2.6*av; return gr(im,(b*math.sin(g*2.7),b*math.cos(g*3.1)))
# ------------------------------------------------------------------ and everybody else
def broom9(m,a,b,tag='br'):
    a,b=V(a),V(b); u=nz(b-a); m.cone(a-u*46,b,1.7,1.7,BTS,tag,'s',None,0); m.cone(b-u*3,b+u*15,4.6,8.4,LMPG,tag,'b',None,0,.5,1,.5); m.cone(b-u*5,b-u*1,4.4,4.8,INKR,tag,'k',None,0)
def scarfc(m,cam_,c,g,k=1.,w=1.,tag='scf'):
    """the cat has dressed for it. c: his neck"""
    c=V(c); m.chain([c+V(math.sin(a)*9.6,1.2*math.cos(a*2),math.cos(a)*8.6)*k for a in np.linspace(0,6.283,13)],[3.1*k]*13,INKR,tag,'r',None,0); P_=[c+V(-6-3*i+3*math.sin(g*.6-i*.8)*w*(i>0),2+2.6*math.sin(g*.75-i*.9)*w,-7-11*i)*k for i in range(5)]; m.chain(P_,[3.*k,3.4*k,3.6*k,3.8*k,4.*k],INKR,tag,'t',None,0,1,.4); [m.cone(P_[i]-V(0,0,.8),P_[i]+V(0,0,.8),4.*k,4.*k,CRD,tag,('s',i),None,0) for i in(2,3)]
@shot('s8',204)
def s8(f):
    """a trolley, two dictionaries, two brooms. and then the rest of the winter"""
    g=float(f); v=15.; z0=-760+v*g; sw=8*math.sin(g*.1); cam=Cam((130+sw,100+2*math.sin(g*1.2),z0+290),(-6,118+2*math.sin(g*1.0),z0-70),54) if not 70<=g<116 else Cam((46+sw,140+2*math.sin(g*1.2),z0+186),(12,136+2*math.sin(g*1.0),z0-40),50); LK9=74; SEE=92; CAT=168; im=ownt(cam,.86,1.); im=tracks9(im,cam,(-15,15,-34,34),z0-1500,z0+30,('#3f8fe0','#3f8fe0','#a9b8e8','#a9b8e8'),4.); ap=sm((g-34)/130.)
    # it is not only snow. it is the snow of five shelves
    if g>=20:
        fx=Fx(); zf=z0-1050+ (1050-176)*ap**.8+ (190*sm((g-CAT)/22.)); hg=170+90*ap; rg=random.Random(31); L=[]
        for j in range(120): u=rg.random(); d=rg.random(); a=g*.12+j; x=-205+410*u; y=(hg*(1-d)**.7)*(.72+.28*math.sin(u*9+g*.07)*1.)+8*math.sin(a); L.append((d,(x+10*math.cos(a),y+4,zf-170*(1-d)+30*d),rg.uniform(22,46),j))
        for d,p,r_,j in sorted(L): clump(fx,cam,p,r_,j,g)
        for j in range(26): q=(g*1.1+j*7)%34; clump(fx,cam,(-190+(j*67)%380,hg*.8+6*q-.5*q*q,zf+10+5*q),5+(j%4)*3,j,g)
        im=lay(im,fx); s=cam.pr(V(0,20,zf+60))[0]; fx=Fx(); [fx.blob([(cam.pr(V(-200+j*32+20*math.sin(g*.3+j),16+10*math.sin(g*.4+j),zf+50))[0][0]+math.cos(b)*90*(.5+ap),cam.pr(V(0,16,zf+50))[0][1]+math.sin(b)*52*(.5+ap)) for b in np.linspace(0,6.283,13)[:-1]],'#f2f6ff',120) for j in range(13)]; im=lay(im,fx)
    by=2.2*abs(math.sin(g*.8)); m=Mod(); zt=z0; trolley(m,(0,3.5+by,zt),180,1.,2*math.sin(g*.7),g,1,roll=2.4*math.sin(g*.45)); 
    for s in(-1,1): m.box((s*15,3+by*.4,zt+2),rot(0),(8.5,2.6,56),1.2,GLB if s>0 else INKR,'sk%d'%s,'b',None,0); m.box((s*15,3.2+by*.4,zt+2),rot(0),(7.6,1.7,56.8),.4,CRD,'sk%d'%s,'p',None,0); m.box((s*15,9+by*.4,zt+66),rot(0,-34,0),(8.5,2.6,12),1.2,GLB if s>0 else INKR,'sk%d'%s,'t',None,0)
    fast=1. if g<SEE else 1.9; ph=(g*.16 if g<SEE else SEE*.16+(g-SEE)*.34); st=math.sin(ph); lb=sm((g-LK9)/6.)*(1-sm((g-SEE-6)/5.)); yb=88+by; hR=V(-34,yb+28-10*st,-4-22*st); hL=V(34,yb+28-10*st,-4-22*st)
    fc=dict(mouth='smirk',brow=(-.6,1.2),look=(0,0)) if g<LK9 else dict(mouth='o',wide=.8,brow=(1.8,1.8),look=(-.8,0),pin=1) if g<SEE+4 else dict(mouth='schrei',brow=(1.6,1.6),look=(0,0),wide=.7)
    G(m,0,zt-12,0,root=(0,yb+13,0),pel=(0,-4,0),che=(-34*lb,10+12*st,0),hea=(-104*lb,-10-6*st,3*math.sin(g*.4)),Ra=(-15,yb+4,42),La=(15,yb+4,42),Rft=(-10,-10,0),Lft=(10,-10,0),Rh=tuple(hR),Lh=tuple(hL),Rk='fist',Lk='fist',Rf=(.4,.3,.9),Lf=(-.4,.3,.9),Rp=(1,0,0),Lp=(-1,0,0),face=fc,brv=[(4*math.sin(g*.5-i),-9*i,-9*i) for i in(1,2,3)])
    for s,h_ in((-1,hR),(1,hL)): a=V(0,0,zt-12)+h_; b=V(s*52,6+12*max(0,-st),zt-30-44*st); broom9(m,a,b,'br%d'%s)
    ct=dict(o=(0,yb,zt+34),yaw=0 if not(LK9+6<=g<SEE+4) else 60,k=.9,g=g,tail=.7,puff=.0 if g<LK9 else .8,ear=0 if g<LK9 else .4,face=dict(open=.5 if g<LK9 else 1.,look=(0,0),pup=.6 if g<LK9 else .3,mouth='cat' if g<LK9 else 'o') ); h=cat(m,ct); scarfc(m,cam,h(0,-16,-1),g,.9)
    im=show(im,m,cam,LK(pal=PALD,lw=4.8)); fx=Fx(); streaks(fx,g,0,9,'#e8f0ff',60,3,(300,1100)); im=lay(im,fx); im=snowx(im,g,80,1.1,(-26,7),15)
    if g>=CAT: # caught
        u=sm((g-CAT)/26.); fx=Fx(); rg=random.Random(77); L=[]
        for j in range(150): x=rg.uniform(-120,W+120); d=rg.random(); y=H+260-(H+620)*u*(.75+.45*rg.random())+d*300; L.append((d,x,y,rg.uniform(70,170)*(.8+.6*d),j))
        cc=Cam((0,0,cam.F),(0,0,0),54)
        for d,x,y,r_,j in sorted(L): R9=r_; q=[(x+math.cos(a)*R9*(1+.13*math.sin(3*a+j)),y+math.sin(a)*R9*.86*(1+.1*math.cos(2*a+j))) for a in np.linspace(0,6.283,17)[:-1]]; fx.blob([(x+(a-x)*(1+5/R9),y+(b-y)*(1+5/R9)) for a,b in q],'#2a1c3a'); fx.blob(q,'#aebfee'); fx.blob([(x-R9*.1+(a-x)*.84,y-R9*.12+(b-y)*.8) for a,b in q],'#f2f6ff'); j%3==0 and fx.ink([(x+(-1)**i*R9*.42,y-R9*.4+i*R9*.115) for i in range(8)],np.full(8,R9*.085),CFL[(j//3)%6])
        im=lay(im,fx); w=sm((g-CAT-20)/14.); im=cv2.addWeighted(im,1-w,np.full_like(im,(236,243,255)),w,0)
    b=1.+6*ap*(g>30); return gr(im,(b*math.sin(g*2.7),b*math.cos(g*3.1)))
