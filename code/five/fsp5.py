"""FIVE O'CLOCK SHADOW e: home"""
from fsb import *
from fsb import _pc
from fs_who import *
from fsp1 import hat9,chr9,tbl9,pot9,seatk,UPL,FEET,L3
from fsp2 import sm9_,walls,_cl
from fsp3 import at9
from fsp4 import key9,kp,do9,SNO9
import fsp2
C2=fsp2.C
gull=td_cast.gull
def c3():
    """home. forty metres long"""
    d=318; V=6.0; X0=1340; Y0=GY5+190; GX,GYY=4.2,.40; K=.5; PAN,END=78,176; GUL=X0+2940+V*206
    def f(i):
        x=X0+V*i; hx=x+700*GX+40; c=C2(gl(i,(0,x+260),(PAN,x+260),(END,hx-500),(d,hx-420)) if 0 else (x+260)+(hx-420-x-260)*S((i-PAN)/float(END-PAN)),gl(i,(0,930),(PAN,940),(END,1060),(d,1070)),gl(i,(0,.98),(PAN,.98),(END,1.12),(d,1.16))); c.pk=1
        # the street goes on and on
        G=c.bg('skya',.1,-400,-160,1.2); c.cut(G,'lane',1.,-120,0,1.); L=[]
        q=(i%56); kp0=kp(); u=(i%28)/28.
        def pz(j):
            """it walks, and does things, and he does them"""
            f_,dy=_pc.wk(j,20,62,34); n=(j//40)%4; t=j%40; b=dict(f=tuple((*a,0,0) for a in f_),dy=dy); s_=math.sin(j*2*math.pi/20.)
            arms=[dict(l=(-90-40*s_,-210,70),r=(96-40*s_,-210,60)),dict(l=(-90-40*s_,-210,70),r=(120,-600+10*math.sin(j*.8),-110),rh='open'),dict(l=(-220,-440+30*math.sin(j*.4),180),r=(220,-440-30*math.sin(j*.4),0),lh='open',rh='open'),dict(l=(-90-40*s_,-210,70),r=(210,-520,-40),rh='fist')][n]
            return b,arms,t
        def pose_t(j):
            b,a,t=pz(j); _,a0,_=pz(j-t-1) if j-t-1>=0 else (0,a,0); u=S(t/7.); mx=lambda p,q:tuple(m+(n-m)*u for m,n in zip(p,q)); p=kp(l=mx(a0['l'],a['l']),r=mx(a0['r'],a['r']),lh=a.get('lh','rest'),rh=a.get('rh','rest')); p.update(b); return p
        p1=pose_t(i+8); p2=pose_t(i)
        M9=Mo(960,1000,KS,0,1,p1['dy']); m9=pose(P(MH),hs(M9,*p1['l'],p1['lh'],-1),hs(M9,*p1['r'],p1['rh'],1))
        L.append(shad(lambda s:(mm(s,960,1000,KS,1,m9,p1['f'],0,dy=p1['dy'])),aff(c,x,Y0,.10*K/KS,-.02*K/KS,GX*K/KS,GYY*K/KS),.62,clip=lambda A:_cl(A,c.p(0,GY5)[1],0,None)))
        nx,ny=x-330,Y0+40; n=blink(i,SNO9(**T(i,(0,dict(px=.8,py=-.1,up=.4)),(34,dict(px=.0,py=.0,up=.45)),(60,dict(px=.8,py=-.1,up=.4)))),40,100)
        L.append(shad(lambda s:lion9(s,i,KU),aff(c,nx,ny+4,.10*K/KS,-.02*K/KS,2.2*K/KS,.34*K/KS),.62,clip=lambda A:_cl(A,c.p(0,GY5)[1],0,None)))
        m=blink(i,P(MH,eyes=ey(.8,.3,.35),x=dict(m='smile',cheek=.8)),50); fm,M_,m=do9(x,Y0,K,p2,m)
        # somebody who goes by the light
        gx,gy=GUL,GY5+212; dk=S((hx-120-gx)/60.); e=dict(px=.4,py=.1,up=.2) if dk<.3 else dict(px=.0,py=-.4,up=.05) if dk<1 and i<d else None
        t9=max(0,(hx-120-gx)/V); up=0.2 if t9<=0 else .0 if t9<26 else min(.98,(t9-26)/22.); e=dict(px=.4 if t9<=0 else .1,py=.2 if t9<=0 else -.7,up=up); pk=max(0,math.sin(i*.3))*(t9<=0)
        def FG(s): sn(s,n,nx,ny,.42,-1,0,cosy_=False,sh=False); fm(s); gull(s,gx,gy,1.02,-1,e,leg=0 if t9<44 else 3,r=-14*pk,sq=1-.03*math.sin(i*.12)*(t9>44)-.04*(t9>44)); 
        L.insert(0,None) if 0 else None
        # the light goes with the day
        w=S(i/float(d)); tint=(1-.10*w,1-.17*w,1-.06*w)
        return pic(G,*L,c.L(FG),fs_cast.g_(lambda G:cv2.multiply(G[:,:,:3],np.array([*tint,1.]))),vign(.2+.12*w))
    return d,f
XR,YR=1180,1130+130                                                           # his chair, at home
def lamp9(s,x,y,k=1.,i=0):
    """a paraffin lamp on a stool"""
    with s.at(x,y,0,k): [s.line([(q*60,-230),(q*76,0)],16,0,0) for q in(-1,1)]; [s.line([(q*60,-230),(q*76,0)],7,0,0,c='#a8714a') for q in(-1,1)]; s.shape([(-96,-250,1),(96,-250,1),(96,-226,1),(-96,-226,1)],'#a8714a',8); s.shape([(-52,-250),(-60,-292),(-24,-326),(24,-326),(60,-292),(52,-250)],'#5f8f9a',8.5); s.shape([(-30,-326),(-54,-380),(-32,-470),(32,-470),(54,-380),(30,-326)],'#fff3c0',8); f=3*math.sin(i*.7); s.shape([(-16,-342),(-20,-372),(f,-430-f),(20,-372),(16,-342)],'#ffb13a',6); s.ell(0,-358,8,14,'#fff6d0',0)
def warm(c,i):
    """light from the left, from one flame"""
    a=memo('fs:warm',lambda:(lambda yy,xx:np.clip(1.06-np.hypot((xx-640)/2300.,(yy-900)/1700.)*.62,.50,1.))(*np.mgrid[0:375,0:750]*4.).astype(np.float32)); fl=1+.012*math.sin(i*.9)+.01*math.sin(i*2.3); q=cv2.warpAffine((np.clip(cv2.resize(a,(3000,1500))*fl,0,1)*255).astype(np.uint8),c.m(1.),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.uint16)
    return fs_cast.g_(lambda G:((G[:,:,:3].astype(np.uint16)*np.stack([np.minimum(255,q+18),q,(q*200)>>8],-1))>>8).astype(np.uint8))
OFR=640
def RB(K=.5): return dict(K=K,yg=1130,gx=OFR/70.,gy=130/70.,ln=0.,wk=1.12,a=.66,col=(96,70,120))
def flp(s,fn):
    with s.at(0,0,0,-1,1): fn()
def table_r(s,X,Y,q=1.,cups=(),i=None):
    tbl9(s,X+300*q,Y,q); pot9(s,X+392*q,Y-212*q,.8*q)
def d1():
    """tea for three"""
    d=330; SIT,TK,PO,PU,HD,RE,DR,DN,TO,TE=20,44,66,96,116,134,150,190,214,262; K=.5
    def f(i):
        c=C2(gl(i,(0,1520),(HD,1500),(d,1530)),gl(i,(0,830),(d,825)),gl(i,(0,1.0),(HD,1.06),(d,1.12))); G=c.bg('room',1.); L=[]; X,Y=XR,YR
        # where the third cup is: with him, then on the table, then in the air
        A9=Mo(X,Y,K,0,1,196); pt=sm9_(i,TK,PU-4,7.)
        c3h=sm9_(i,TK+8,PU+4,7.); C3=(250,-216)                               # third cup's place
        drk=S((i-RE)/10.)*(1-S((i-DN)/10.)); toa=sm9_(i,TO,TE,8.)
        lift=lambda D:(C3[0]+(100-C3[0])*D,C3[1]+(-286-C3[1])*D); 
        c3p=lift(drk) if toa<=0 else (C3[0]+(190-C3[0])*toa,C3[1]+(-330-C3[1])*toa); c1p=(150,-216) if toa<=0 else (150+(170-150)*toa,-216-124*toa) 
        dr2=sm9_(i,TE-24,TE+30,8.); 
        if i>=TE-24: c3p=(190+(100-190)*dr2,-330+44*dr2) if i<TE+20 else (C3[0]+(100-C3[0])*dr2,C3[1]+(-286-C3[1])*dr2); c1p=(170+(100-170)*dr2,-340+54*dr2) if i<TE+20 else (150+(100-150)*dr2,-216+(-286+216)*dr2)
        e=T(i,(0,ey(.6,.3,.35)),(TK,ey(.7,.5,.3)),(PO,ey(.8,.6,.4)),(HD,ey(.95,-.2,.3)),(DR,ey(.95,-.2,.05)),(DN+4,ey(.0,.0,.3)),(TO,ey(.95,-.3,.2)),(TE,ey(.4,.4,.9)),(TE+34,ey(.95,-.2,.3))); x=T(i,(0,dict(m='smile',cheek=.5)),(TK,dict(m='tight')),(HD,dict(m='smile',cheek=.7)),(DR,dict(m='o',br=(16,0))),(DN+4,dict(m='smile',cheek=1.)))
        # hands
        px,py=(360,-250-90*pt) if 0 else (392+(300-392)*pt,-212-130*pt); pr=sm9_(i,PO,PU-10,5.)
        rh=(120,-190,20,'rest'); lh=(-60,-190,60,'rest')
        if pt>.05: rh=(px-70,py-40,10,'fist')
        if toa>.05 or dr2>.05: rh=(c1p[0]-34,c1p[1]-18,0,'fist')
        def him(M_,sh=0):
            r_=rh; l_=lh
            if sh and (drk>.02 or TO<=i<TE+46): r_=(c3p[0]-34,c3p[1]-18,0,'fist') 
            if sh and RE-8<=i<RE: r_=(200,-230,10,'open')
            m=blink(i,P(MH,eyes=e,x=x),36,DN+30); m['head']['r']=m['head'].get('r',0)-8*(drk if sh else 0)-8*dr2+(4*math.sin(i*.6) if DN+4<=i<TO and sh==0 else 0)*0
            m=pose(m,hs(M_,l_[0],l_[1],l_[2],l_[3],-1),hs(M_,r_[0],r_[1],r_[2],r_[3],1)); return sitl(M_,m,**UPL)
        S9=Mo(960,1000,KS,0,1,196); 
        nx=X+700; sip=sm9_(i,DN+16,DN+36)+sm9_(i,TE-24,TE+30); ne=T(i,(0,dict(px=.6,py=-.2,up=.45)),(PO,dict(px=.4,py=.0,up=.4)),(DR,dict(px=-.5,py=-.4,up=.05)),(DN+4,dict(px=.0,py=.0,up=.4)),(TO,dict(px=.6,py=-.3,up=.3)),(TE+10,dict(px=.0,py=.0,up=.6))); n=blink(i,SNO9(**ne),50,HD+10,DN+14,TO+20)
        def ob(s,X,Y,q,sh=0):
            chr9(s,X-26*q,Y,.98*q) if sh!=2 else None
        def tops(s,X,Y,q,sh=0):
            tbl9(s,X+300*q,Y,q); (pot9(s,X+392*q,Y-212*q,.8*q) if pt<=.05 else None)
            if not(sh and 0): cup(s,X+c1p[0]*q,Y+c1p[1]*q,.52*q,'#e8b04a',steam=None if sh else i,r=-14*dr2)
        def third(s,X,Y,q,sh=0):
            if i>=PO-14: u=S((i-PO+14)/6.); cup(s,X+c3p[0]*q,Y+c3p[1]*q-40*(1-u)*q,.52*q*max(.1,u),'#7fb0b8',steam=None if sh or i<PU else i+9,r=-16*(drk+dr2))
        def SH(s): q=KU; ob(s,960,1000,q); him(S9,1)(s); tops(s,960,1000,q,1); third(s,960,1000,q,1); pt>.05 and with_pot(s,960+px*q,1000+py*q,.8*q,38*pr)
        L+=bent(c,SH,X,Y,**RB()); lc=S((i-0)/1.); L+=bent(c,lambda s:at9(s,0,lambda:flp(s,lambda:lion9(s,i,KU*.80,0.))),nx,Y+10,**{**RB(.5),'gx':(OFR+60)/75.,'gy':140/75.})
        fh=him(A9)
        def FG(s): lamp9(s,640,1130+150,1.,i); ob(s,X,Y,1.); fh(s); snl(nx,Y+10,.44,1,n,sip,i,c='#c8707a')(s); tops(s,X,Y,1.); third(s,X,Y,1.); pt>.05 and (with_pot(s,X+px,Y+py,.8,38*pr),A9.sl(s,marm9(A9,rh)) if 0 else None); (pr>.6 and s.line([(X+px-58+0,Y+py-10),(X+C3[0]+6,Y+C3[1]-34)],9,0,0,c='#a8683a'))
        return pic(G,*L,c.L(FG),warm(c,i),glowl(c,640,1130+150-390,i),vign(.3))
    return d,f
def with_pot(s,x,y,k,r):
    """the pot, tipping towards him"""
    with s.at(x,y,-r,-k,k): pot9(s,0,0,1.)
def glowl(c,x,y,i):
    def f(G):
        X,Y=[int(q) for q in c.p(x,y)]; R=int(430*c.z*(1+.02*math.sin(i*.8))); R=R//2*2; g=memo(('fs:gw',R//8),lambda:(np.clip(1-np.hypot(*(np.mgrid[-R:R,-R:R]/float(R))),0,1)[...,None]**2*np.array([74,44,10])).astype(np.uint8)); r=g.shape[0]//2; G=G[:,:,:3].copy(); x0,y0,x1,y1=max(0,X-r),max(0,Y-r),min(W,X+r),min(H,Y+r)
        if x1>x0 and y1>y0: G[y0:y1,x0:x1]=cv2.add(G[y0:y1,x0:x1],g[y0-Y+r:y1-Y+r,x0-X+r:x1-X+r])
        return G
    return fs_cast.g_(f)
def d2():
    """and hers"""
    d=300; YW,UP_,GO,OUT,SP,LS,LK,US,IR=6,34,50,92,136,158,184,212,246; K=.5
    def f(i):
        X,Y=XR,YR; nx=X+700; c=C2(gl(i,(0,1530),(GO+10,1530),(SP-10,2170),(US,2180),(d,2090)),gl(i,(0,825),(GO+10,825),(SP-10,880),(US,880),(d,960)),gl(i,(0,1.12),(GO+10,1.12),(SP-10,1.30),(d,1.42))); G=c.bg('room',1.); L=[]
        yw=sm9_(i,YW+8,UP_,8.); yws=sm9_(i,YW-2,UP_-6,8.)
        def him(M_,j,y9):
            if j<GO-12: t=S((j-UP_)/10.); f9=lambda a,b:tuple(L3(p,q,1-t) for p,q in zip(a,b)); M_.dy=196*(1-t); m=P(MH,eyes=ey(.2,.2,.45+.5*y9),x=dict(m='o') if y9>.3 else dict(m='smile',cheek=.4)); m['head']['r']=m['head'].get('r',0)-14*y9; m=pose(m,hs(M_,-70-110*y9,-190-380*y9,60-170*y9,'fist' if y9>.2 else 'rest',-1),hs(M_,110+50*y9,-190-390*y9,20-90*y9,'fist' if y9>.2 else 'rest',1)); return sitl(M_,m,196*(1-t),kn=f9(((-30,240),(60,240)),UPL['kn']),ft=f9(((-60,0,0),(60,0,0)),UPL['ft']))
            w=max(0,j-GO); f_,dy=_pc.wk(w,17,66,36); N9=Mo(M_.x-w*11.*M_.k/.5,M_.y,M_.k,0,1 if w<=0 else -1,dy if w else 0); m=P(MH,eyes=ey(.7,.2,.5),x=dict(m='smile',cheek=.4)); s_=math.sin(w*.37); wv=sm9_(j,GO+12,GO+34,6.); m=pose(m,hs(N9,-90-30*s_,-200,70,'rest',-1),hs(N9,96+60*wv,-200-360*wv,60-150*wv,'open' if wv>.2 else 'rest',1)); return him9(N9,m,f_)
        TBC=lambda s,X,Y,q,sh:(tbl9(s,X+300*q,Y,q),pot9(s,X+392*q,Y-212*q,.8*q),cup(s,X+150*q,Y-216*q,.52*q,'#e8b04a',steam=None),cup(s,X+250*q,Y-216*q,.52*q,'#7fb0b8',steam=None))
        S9=Mo(960,1000,KS,0,1); j9=i-3
        def SH(s): q=KU; chr9(s,960-26*q,1000,.98*q); (him(S9,j9,yws)(s) if i<OUT+30 else None); TBC(s,960,1000,q,1)
        L+=bent(c,SH,X,Y,**RB())
        sip=sm9_(i,SP,SP+30)+sm9_(i,US+4,US+30); ls=sm9_(i,LS,LS+34)+sm9_(i,US+8,US+34)
        def LI(s):
            q=KU*.80; lion9(s,i,q,0.,cup9=ls if i>=LS-10 else 0.)
            with s.at(960,1000) if 0 else s.at(0,0): pass
        def LI2(s):
            q=KU*.80; cu=ls if i>=OUT+20 else None
            with s.at(960,1000,3*ls,-1,1):
                lion9(s,i,q,0.,cup9=cu)
                if cu is not None: cx,cy=(236+44*cu)*q,(-300-170*cu)*q; cup(s,cx+14*q,cy+14*q,.60*KU,steam=None,flip=-1,r=14*cu); lb(s,[(cx-6*q,cy-20*q),(cx-14*q,cy-70*q),(cx-4*q,cy-100*q)],[15*q,13*q,9*q])
        L+=bent(c,lambda s:LI2(s) if i>=0 else None,nx,Y+10,**{**RB(.5),'gx':(OFR+60)/75.,'gy':140/75.})
        ne=T(i,(0,dict(px=-.6,py=-.3,up=.4)),(GO,dict(px=-.7,py=-.1,up=.45)),(OUT+6,dict(px=.0,py=.0,up=.4)),(LS+10,dict(px=.0,py=.0,up=.3)),(LK,dict(px=.85,py=-.4,up=.15)),(US-4,dict(px=.0,py=.0,up=.45)),(US+34,dict(px=.0,py=.0,up=.6))); n=blink(i,SNO9(**ne),30,OUT+20,LK+18,US+42)
        def FG(s): lamp9(s,640,1130+150,1.,i); chr9(s,X-26,Y,.98); him(Mo(X,Y,K,0,1),i,yw)(s) if i<OUT+40 else None; TBC(s,X,Y,1.,0); snl(nx,Y+10,.44,1,n,sip,i,c='#c8707a')(s)
        o=pic(G,*L,c.L(FG),warm(c,i),glowl(c,640,1130+150-390,i),vign(.3))
        if i>=IR: x,y=c.p(nx-6,Y-90); r=gl(i,(IR,1300),(IR+24,230),(IR+38,215),(IR+48,0),(d,0)); return pic(iris(np.ascontiguousarray(o.a[:,:,:3]),x,y,r))
        return o
    return d,f
SHOTS=[c3,d1,d2]
