"""wer.py: who's in "Cat burglar". A tall black cat who can do anything, and an old lady with a ball of wool. python3 wer.py -> /tmp/samt.jpg
Every pose is put down point by point (elbow, wrist, knee, heel, toes, the bend of the back, how thick each of them is), not turned out of joints. So a paw can be as big as the picture"""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H_,'../stairs'))
from pik import *
EASE.setdefault('in',lambda u:u*u*u)
HA['zeig']=((0.,1.,1.),.20,(-1.5,-.12))                        # the first finger, and the thumb out to the side, so that nobody can take it for another one
EASE['hau']=lambda u:(-.16*sin(pi*u/.34) if u<.34 else (lambda v:1+.14*sin(pi*min(1.,v*1.25))*(1-v) if v>.35 else (v/.35)**1.6*1.09)((u-.34)/.66))      # back a little, then all at once
lin2=lambda a,b,u:(lerp(a[0],b[0],u),lerp(a[1],b[1],u))
TK='#0A0920';KB,KD,KL='#2E2A5E','#1A1738','#4F4A9C';WB,WD='#F1F3FF','#9FA8D8';MO='#BFE0FF';GU,GUD='#E8B23A','#A8702A';ROT,ROTD,ROTH='#E8313F','#9C1A34','#FF7A6E'
FELL=(KB,KD,KL,WB,WD);AUG=('#F6E552','#A9E04E')
class Pn(Pic):
    """a pen with the moon in it: an edge on the side the light comes from"""
    def __init__(s,c,lw=4.6,rand=MO,r=(5.,4.),ink=TK): super().__init__(c,lw,(1.,1.4),ink);s.rand,s.r=rand,r
    def group(s,parts,shade=(),lw=None,root=None,ink=None,rand=True):
        super().group(parts,shade,lw,root,ink)
        if s.rand is None or not rand: return
        c=s.c;B=skia.Rect.MakeEmpty();[B.join(p.getBounds()) for p,_ in parts];B=B.makeOutset(3,3);c.saveLayer(B,None);k=skia.Paint(AntiAlias=True,Color=col(s.rand));[c.drawPath(p,k) for p,_ in parts];c.translate(*s.r);k=skia.Paint(AntiAlias=True,Color=col('#000000'),BlendMode=skia.BlendMode.kDstOut);[c.drawPath(p,k) for p,_ in parts];c.restore()
# ------------------------------------------------------------------ he
Q0=dict(sp=((0.,-196.),(6.,-250.),(10.,-318.),(16.,-366.)),sr=(37.,29.,42.,19.),hd=(22.,-418.),ti=0.,ya=.6,no=0.,hs=1.,
 al=((-52.,-262.),(-40.,-192.)),ar=((66.,-262.),(60.,-190.)),pl='ruhe',pr='ruhe',wl=1.6,wr=1.5,gl=1.,gr=1.,bl=1,br=-1,
 ll=((-14.,-110.),(-44.,-50.),(-26.,-10.)),lr=((40.,-112.),(16.,-50.),(42.,-10.)),fl=0.,fr=0.,sl=1.,sr_=1.,
 sw=((-70.,-150.),(-150.,-170.),(-190.,-250.),(-160.,-320.)),lid=(.32,.32),un=.1,px=.4,py=0.,pu=.15,br_=0.,an=.25,mu='zu',J=1.,ohr=0.,kr=0.,rot=0.,sq=1.,vl=0,vr=1,kopfvor=0,flip=1)
PK=('sp','al','ar','ll','lr','sw','hd');SPAET=dict(al=1.,ar=1.2,sw=2.6,hd=-.6,lid=-1.2,px=-1.4,py=-1.4,ohr=1.5,ll=.0,lr=.0,gl=1.,gr=1.,wl=1.4,wr=1.4)
def pf(x,y,a,s=1.,fl=1):
    """a back foot. (x,y): the heel's end, a: where the toes point"""
    P=[(-16,-12),(-18,8),(-6,16,0),(44,17,0),(56,6),(46,-10),(20,-16)];return [move(blob([(p[0]*s,p[1]*s*fl)+tuple(p[2:]) for p in P]),x,y,a)]
def krall(G,w,a,kind,s=1.,fl=1):
    for i in range(4):
        k=i-1.5;b=polar(w,a+k*.30*fl,44*s);e=polar(b,a+k*.42*fl,22*s);n=(-sin(a)*5*s,cos(a)*5*s);G.group([(poly([add(b,n),e,(b[0]-n[0],b[1]-n[1])]),'#FFFFFF')],lw=2.2,rand=False)
def katze(c,q,t=0,rand=MO,r=(5.,4.),lw=4.6,vor=None,hinter=None):
    q={**Q0,**q};KB,KD,KL,WB,WD=q.get('fell') or FELL;pul=q.get('pul',0);rs=q.get('rest',1.);PU,PUD=q.get('puf') or (ROT,ROTD);G=Pn(c,lw,rand,r);c.save();c.rotate(math.degrees(q['rot']));c.scale(1/max(.3,q['sq'])**.5,q['sq']);S=q['sp'];R=q['sr'];H,B,C,N=S;ac=atan2(C[1]-B[1],C[0]-B[0])+pi/2;ah=atan2(B[1]-H[1],B[0]-H[0])+pi/2;out=dict(q);fp=q['flip']
    def bein(k,near):
        K,F,Z=q[k][:3];f=q['f'+k[1]];s=q['sl' if k=='ll' else 'sr_'];h=add(H,rot((13*fp if near else -13*fp,8),ah));cl,cd=(KB,KD) if near else (mixc(KB,KD,.75),KD)
        P=[h,K,F,Z];d=atan2(Z[1]-F[1],Z[0]-F[0]);G.group([(tube(P,[34,30*(.6+.4*s),14*s,13*s]),cl)],[(tube([add(p,(-13,7)) for p in P],[27,20,9,8]),cd)]+([(tube([add(h,(14,-14)),add(K,(9,-10))],[7,3]),KL)] if near else []),root=[(h[0],h[1],34)] if near else None)
        w0=lin2(F,Z,.35);G.group([(tube([w0,Z],[15.5*s,15*s]),WB if near else mixc(WB,WD,.5))]+[(p,WB if near else mixc(WB,WD,.5)) for p in pf(Z[0],Z[1],f,s,1 if cos(f)>=0 else -1)],[(move(R4(-40*s,(5 if cos(f)>=0 else -26)*s,120*s,21*s),Z[0],Z[1],f),WD)],lw=lw*.9);G.line([polar(polar(Z,f,34*s),f+pi/2*(1 if cos(f)>=0 else -1),2*s),polar(polar(Z,f,50*s),f+pi/2*(1 if cos(f)>=0 else -1),4*s)],lw*.6,'#5A6096',sm=False)
    def arm(k,near):
        E,W_=q[k][:2];s=q['gl' if k=='al' else 'gr'];wi=q['wl' if k=='al' else 'wr'];kind=q['pl' if k=='al' else 'pr'];b=q['bl' if k=='al' else 'br'];o=add(C,rot((26*fp if near else -24*fp,2),ac));cl,cd=(KB,KD) if near else (mixc(KB,KD,.75),KD);m=lin2(E,W_,.48)
        fs=1. if rs>=1. else max(0.,(rs-.62)/.38)                 # rest: how much of it is still there. first the sleeves go
        if pul and fs>=.97:                                      # he's got sleeves now
            cl,cd=(PU,PUD) if near else (mixc(PU,PUD,.6),PUD);L=spline([o,E,W_],5.);n=len(L);aa=[atan2(*(L[min(n-1,i+1)]-L[max(0,i-1)])[::-1]) for i in range(n)];st=[(tube([polar(L[i],aa[i]-pi/2,40),polar(L[i],aa[i]+pi/2,40)],[6,6],False),'#F6EBD2') for i in (int(n*.45),int(n*.66))]
            G.group([(tube([o,E,W_],[29,27,24]),cl)],st+[(tube([add(o,(-10,11)),add(E,(-8,11)),add(W_,(-5,9))],[17,14,11]),cd,.75)],root=[(o[0],o[1],29)] if near else None);w1=polar(W_,wi,20*s);G.group([(ell(w1[0],w1[1],27*s,22*s,wi),cl),(ell(*add(polar(W_,wi,8*s),rot((0,-20*s*b),wi)),9*s,13*s,wi-.5*b),cl)],[(ell(w1[0]-6*s,w1[1]+12*s,24*s,12*s),cd,.75)]);G.group([(tube([polar(W_,wi-pi/2,20*s),polar(W_,wi+pi/2,20*s)],[9*s,9*s],False),'#F6EBD2')]);out['w'+k[1]]=W_;return
        G.group([(tube([o,E,W_],[24,18*(.7+.3*s),11*s]),cl)],[(tube([add(o,(-9,8)),add(E,(-7,7)),add(W_,(-4,5))],[16,11,6]),cd)]+([(tube([add(o,(8,-10)),add(E,(6,-8))],[5,2]),KL)] if near else []),root=[(o[0],o[1],25)] if near else None)
        wc=WB if near else mixc(WB,WD,.5);G.group([(tube([m,W_],[(15.5+3*(s-1))*min(s,1.6),14*s]),wc)]+[(p,wc) for p in handp(W_,wi,kind,1.02*s,b)],[(ell(W_[0]-6*s,W_[1]+15*s,20*s,12*s),WD)],lw=lw*.9)
        if q['kr']>0: krall(G,W_,wi,kind,s*q['kr'],b)
        if pul and fs>.05:
            L=spline([o,E,lin2(E,W_,.6)],5.);L=L[:max(3,int(len(L)*fs))];n=len(L);cl_,cd_=(PU,PUD) if near else (mixc(PU,PUD,.6),PUD);aa=[atan2(*(L[min(n-1,i+1)]-L[max(0,i-1)])[::-1]) for i in range(n)];G.group([(tube(L,list(np.linspace(29,25,n)),False),cl_),(ell(o[0],o[1],29,29),cl_)],[(tube([polar(L[i],aa[i]-pi/2,40),polar(L[i],aa[i]+pi/2,40)],[6,6],False),'#F6EBD2') for i in(int(n*.45),int(n*.8))]+[(tube([add(L[0],(-10,11)),add(L[n//2],(-9,11)),add(L[-1],(-7,10))],[16,15,14]),cd_,.75)],root=[(o[0],o[1],29)] if near else None);out['e'+k[1]]=tuple(L[-1])
        out['w'+k[1]]=W_
    def schwanz():
        L=[add(H,rot((-18*fp,-4),ah)),*q['sw']];Q_=spline(L,7.);n=len(Q_);Q_=Q_+np.stack([np.zeros(n),np.linspace(0,1,n)**1.4*9*np.sin(t*.22-np.linspace(0,3.4,n))],1);i=int(n*.80);G.group([(tube(Q_,[12,13,13,12],False),KB),(tube(Q_[i:],[13.5,15,12,4],False),WB)]+([(tube(Q_[int(n*.38):int(n*.80)],[17,17],False),PU)] if pul and rs>.9 else []),[(tube(Q_+np.array([-3.,6.]),[7,7,7,6],False),KD),(tube(Q_[i+1:]+np.array([-3.,7.]),[8,8,6,2],False),WD)]);out['tip']=tuple(Q_[-1])
    q.get('sv') or schwanz();hinter and hinter(G,q,out)
    not q['vl'] and arm('al',False);bein('ll',False)
    # the body: one brush stroke, thick at the chest, thin at the waist
    nf=lambda p,a,x:add(p,rot((x*fp,0),a));G.group([(tube([H,B,C,N],[R[0],R[1],R[2],R[3]]),KB)],[(tube([nf(H,ah,-20),nf(B,ah,-18),nf(C,ac,-24),nf(N,ac,-9)],[30,22,31,13]),KD),(tube([nf(B,ah,22),nf(C,ac,20),nf(N,ac,8)],[7,24,17]),WB),(tube([nf(B,ah,28),nf(C,ac,5),nf(N,ac,-6)],[3,10,9]),WD)])
    if pul:                                                      # it fits. that's the worst of it
        L=spline([lin2(H,B,.1),B,C,lin2(C,N,.75)],5.);n=len(L);W2=np.interp(np.linspace(0,1,n),[0,.3,.62,1],[R[0]+9,R[1]+11,R[2]+7,R[3]+9]);k0=0 if rs>=.62 else min(n-4,int(n*(1-rs/.62)));L=L[k0:];W2=W2[k0:];n=len(L);aa=[atan2(*(L[min(n-1,i+1)]-L[max(0,i-1)])[::-1]) for i in range(n)]
        st=[(tube([polar(L[i],aa[i]-pi/2,70),add(L[i],rot((0,7),ah)),polar(L[i],aa[i]+pi/2,70)],[6.5,6.5,6.5]),'#F6EBD2') for i in ((int(n*.24),int(n*.42),int(n*.60)) if k0==0 else (int(n*.5),))]+[(tube([polar(L[i],aa[i]-pi/2,70),polar(L[i],aa[i]+pi/2,70)],[1.3,1.3],False),PUD) for i in range(3,n,3)]
        G.group([(tube(L,list(W2),False),PU)],st+[(tube([add(L[i],rot((-30*fp,0),aa[i]+pi/2)) for i in(0,n//3,2*n//3,n-1)],[20]*4),PUD,.55)]);G.group([(tube([polar(L[0],aa[0]-pi/2,W2[0]-9),polar(L[0],aa[0]+pi/2,W2[0]-9)],[11,11] if k0==0 else [5,5],False),'#F6EBD2' if k0==0 else PU)]);out['saum']=tuple(L[0]);e=lin2(C,N,.95);G.group([(tube([polar(e,ac+pi,21),polar(e,ac,21)],[13,13],False),'#F6EBD2')])
    # a belt, a strap, a bag
    if q.get('gurt',1) and (not pul or rs<.62):
        z=add(lin2(H,B,.55),(0,0));zz=[nf(z,ah,-36),add(nf(z,ah,0),rot((0,7),ah)),nf(z,ah,36)];sh=add(C,rot((-26*fp,-26),ac));cc=Pn(c,3.,None);cc.group([(tube([sh,lin2(sh,z,.5),nf(z,ah,22)],[5,5,5]),GU)],[(tube([add(sh,(-3,5)),add(nf(z,ah,22),(-3,5))],[4,4]),GUD)]);cc.group([(tube(zz,[6,6,6]),GU)]);bg=nf(z,ah,-14);cc.group([(move(rrect(-17,-6,34,34,8),bg[0],bg[1],ah),GU)],[(move(R4(-30,14,60,30),bg[0],bg[1],ah),GUD),(move(R4(-30,-10,60,17),bg[0],bg[1],ah),mixc(GU,'#FFFFFF',.25))]);out['bag']=bg
    bein('lr',True);q['vl']==0 and q['vr']==0 and arm('ar',True)
    if q['kopfvor']: q['vr'] and arm('ar',True);q['vl'] and arm('al',True);kopf(G,q,t,lw)
    else: kopf(G,q,t,lw);q['vl'] and arm('al',True);q['vr'] and arm('ar',True)
    q.get('sv') and schwanz();vor and vor(G,q,out);c.restore();return out
def kopf(G,q,t=0,lw=4.6):
    KB,KD,KL,WB,WD=q.get('fell') or FELL;A1_,A2_=q.get('auge') or AUG;c=G.c;c.save();c.translate(*map(float,q['hd'][:2]));c.rotate(math.degrees(q['ti']));c.scale(q['hs'],q['hs']);y_,n_=q['ya'],q['no'];X,Y=y_*19,n_*13;d=1 if y_>=0 else -1;o=q['ohr'];zu=.05*sin(t*.31)
    def ohr(sg):
        k=1-.18*max(0,sg*y_);x=sg*40*k-X*.35;a=sg*(.10+.85*o)+(zu if sg>0 else -zu*.6);tip=rot((sg*13,-74*(1-.25*abs(o))),a);b1,b2=(x-sg*30,-32),(x+sg*24,-16);T=(x+tip[0],-34+tip[1]);P=[b1,((b1[0]+T[0])/2-sg*3,(b1[1]+T[1])/2),T,((b2[0]+T[0])/2+sg*5,(b2[1]+T[1])/2),b2]
        if sg<0: m=lin2(T,b2,.42);P=[P[0],P[1],T,lin2(T,b2,.30),add(m,(12,4)),lin2(T,b2,.52),b2]                    # a piece is missing. he doesn't talk about it
        G.group([(poly(P),KB)],[(poly([lin2(b1,b2,.24),lin2(T,lin2(b1,b2,.5),.24),lin2(b1,b2,.80)]),'#8E5BA8'),(poly([lin2(b1,b2,.24),lin2(T,lin2(b1,b2,.5),.24),lin2(b1,b2,.45)]),'#5B3478')])
    ohr(-d);ohr(d)
    sk=blob([(-55-X*.1,-22),(-62,8),(-82+X*.15,24,0),(-60,26),(-66+X*.2,44,0),(-38+X*.4,40),(X*.7,56+Y*.5),(38+X*.4,40),(66+X*.2,44,0),(60,26),(82+X*.15,24,0),(62,8),(55-X*.1,-22),(30,-50),(-X*.1,-55),(-30,-50)])
    G.group([(sk,KB)],[(blob([(-110,-70,0),(-22+X*.3,-70,0),(-34+X*.5,-10),(-24+X*.7,24),(-6+X*.8,80,0),(-110,80,0)]),KD),(blob([(X*.9-8,-40),(X*.9+20,-46),(X*.9+24,-26),(X*.9+4,-20)]),KL,.0)])
    mx,my=X*1.45,24+Y
    # eyes. they do most of the work
    for i,sg in enumerate((-1,1)):
        k=1-.24*max(0,sg*y_);x,y=X*1.2+sg*28*(1-.10*abs(y_)),-8+Y;c.save();c.translate(x,y);c.scale(sg*k,1);gr=1+.22*max(0,q['pu']-.6);E=blob([(-21*gr,9*gr,0),(-15*gr,-9*gr),(2,-18*gr),(20*gr,-13*gr),(27*gr,-4*gr,0),(18*gr,11*gr),(0,16*gr)]);l=q['lid'][i];an=q['an']
        if l>.93: G.line([(-22,2),(0,10),(25,-2)] if q['mu']!='selig' else [(-22,8),(0,-6),(25,3)],lw*2.,TK);G.line([(-20,2),(0,9),(23,-2)] if q['mu']!='selig' else [(-20,7),(0,-6),(23,2)],lw*.95,'#C9C4FF');c.restore();continue
        G.fill(move(E,0,0,0,1.18),TK)
        def in_():
            G.fill(R4(-60,-60,120,120),A1_);G.fill(R4(-60,2,120,60),A2_);pu=q['pu'];u,v=sg*q['px']*(13-4*pu)-q.get('schiel',0.)*12,q['py']*9-1;G.fill(ell(u,v,lerp(3.0,16.5,pu)*gr,lerp(14,17,pu)*gr),TK);G.fill(ell(u+sg*lerp(4,7,pu),v-lerp(6,7,pu),lerp(3.2,5.6,pu),lerp(3.2,5.6,pu)),'#FFFFFF');pu>.6 and G.fill(ell(u-sg*6,v+7,3.,3.),'#FFFFFF')
            if l>-.7: yy=-20*gr+l*38*gr;G.fill(poly([(-60,-90),(60,-90),(60,yy-an*30),(-60,yy+an*30)]),KD);G.line([(-60,yy+an*30),(60,yy-an*30)],4.,TK,(1,1),sm=False)
            if q['un']>0: G.fill(blob([(-60,60,0),(60,60,0),(60,17-q['un']*24,0),(0,13-q['un']*24),(-60,17-q['un']*24,0)]),KD)
        G.clip(E,in_);c.restore()
        yb=y-31-q['br_'];c.save();c.translate(x,yb);c.scale(sg*k,1);G.fill(blob([(-14,8+an*14,0),(0,-3+an*4),(20,-3-an*12,0),(6,6)]),q.get('braue','#8F88E0'));c.restore()
    # muzzle
    m=q['mu'];J=q['J'];op=m in('schrei','selig','fauch');dn=(22*J if op else 0)
    if op:
        p=blob([(mx-21,my+4,0),(mx,my+1),(mx+22,my+3,0),(mx+18,my+14+dn*.7),(mx+2,my+16+dn),(mx-16,my+14+dn*.7)]);G.group([(p,'#4A1238')],[(ell(mx+2,my+18+dn,15,11*J),'#F0687E')]+[(poly([(mx+u-6,my),(mx+u+6,my),(mx+u,my+16)]),'#FFFFFF') for u in(-11,13)]+([(poly([(mx+u-5,my+20+dn),(mx+u+5,my+20+dn),(mx+u,my+7+dn)]),'#FFFFFF') for u in(-8,11)] if m=='fauch' else []),lw=lw*.8,rand=False)
    ch=[] if op else [(ell(mx*.95,my+15,14,10),WB)];G.group(ch+[(ell(mx-13,my+2-(4 if m in('schrei','fauch') else 0),19,14,.14),WB),(ell(mx+13,my+2-(4 if m in('schrei','fauch') else 0),19,14,-.14),WB)],[(ell(mx-22,my+10,16,10),WD),(ell(mx+14,my+17,16,6),WD)],lw=lw*.75,rand=False)
    ny=my-10-(4 if m in('schrei','fauch') else 0);G.fill(blob([(mx-10,ny-4,0),(mx+10,ny-4,0),(mx+3,ny+6),(mx-3,ny+6)]),'#E88AA8');G.line([(mx,ny+5),(mx,ny+12)],3.,TK,sm=False)
    if m=='zu': G.line([(mx-14,my+7),(mx-6,my+10),(mx,my+4),(mx+6,my+10),(mx+14,my+7)],3.6)
    elif m=='schief': G.line([(mx-10,my+8),(mx,my+6),(mx+12,my+8),(mx+27,my-5)],4.);G.group([(poly([(mx+13,my+7),(mx+20,my+3),(mx+19,my+14)]),'#FFFFFF')],lw=1.6,rand=False)
    elif m=='gerade': G.line([(mx-14,my+8),(mx+15,my+8)],3.8,sm=False)
    elif m=='traurig': G.line([(mx-14,my+12),(mx,my+5),(mx+14,my+12)],3.8)
    elif m=='o': G.group([(ell(mx,my+12,7*J,8*J),'#4A1238')],lw=2.8,rand=False)
    elif m=='zaehne': G.group([(blob([(mx-24,my+1,0),(mx,my+5),(mx+26,my-1,0),(mx+18,my+17),(mx-14,my+18)]),'#FFFFFF')],[(tube([(mx-30,my+10),(mx+30,my+9)],[1.5,1.5]),TK)]+[(tube([(mx+u,my-4),(mx+u,my+22)],[1.3,1.3]),TK) for u in(-14,-5,4,13)],lw=3.,rand=False)
    for sg in(-1,1):
        for j in(0,1): a=(.12-j*.30)+.05*sin(t*.5+j);G.line([(mx+sg*26,my+3-j*6),(mx+sg*58,my+2-j*13+8*sin(a)),(mx+sg*92,my+8-j*26+14*sin(a))],2.4,'#DDE6FF',(1.,.2),.9)
    q.get('zier') and q['zier'](G,X,Y)
    c.restore()
# ------------------------------------------------------------------ how he gets from one pose to the next
def _n(p):
    o={}
    for k,v in p.items():
        if k in PK: o[k]=np.array([z[:2] for z in v],float) if k!='hd' else np.array(v[:2],float)
        elif isinstance(v,(tuple,list)) and v and isinstance(v[0],(int,float)): o[k]=np.array(v,float)
        elif isinstance(v,(int,float)) and not isinstance(v,bool) and k not in('bl','br','vl','vr','kopfvor','flip','sv','pul','gurt'): o[k]=float(v)
        else: o[k]=v
    return o
def zw(a,b,u):
    """between two poses. what flies, flies in an arc"""
    o={}
    for k in b:
        x,y=a.get(k),b[k]
        if isinstance(y,(np.ndarray,float)) and x is not None and not isinstance(x,str):
            z=x+(y-x)*u
            if k in('al','ar','ll','lr') and 0<u<1:
                d=y[-1]-x[-1];l=hypot(*d)
                if l>60: m=(a['sp'][2 if k[0]=='a' else 0]+b['sp'][2 if k[0]=='a' else 0])/2;n=np.array([-d[1],d[0]])/l;n=n if np.dot(n,(x[-1]+y[-1])/2-m)>=0 else -n;h=n*l*.20*4*u*(1-u);z=z.copy();z[-1]+=h;z[-2]+=h*.6
            o[k]=z
        else: o[k]=y if u>.45 or x is None else x
    return o
class Fig:
    """keys: (picture, pose or f(t), how long it takes, how). zwei: drawn every two pictures, like on TV"""
    def __init__(s,K,x=0.,y=0.,sc=1.,face=1,fn=None,base=Q0,zwei=2,schlepp=1.,**o):
        s.b=_n({**base,**o});s.K=[(k[0],k[1],k[2] if len(k)>2 else 8,k[3] if len(k)>3 else 'soft') for k in K];cl=lambda v:v if callable(v) else (lambda t:v);s.x,s.y,s.f,s.sc=cl(x),cl(y),cl(face),cl(sc);s.fn=fn or katze;s.z=zwei;s.schl=schlepp;s.C={}
    def _p(s,i,t): p=s.K[i][1];return {**s.b,**_n(p(t) if callable(p) else p)}
    def roh(s,t):
        i=0
        for j,k in enumerate(s.K):
            if t>=k[0]: i=j
        T0,_,d,e=s.K[i];b=s._p(i,t)
        if i==0 or t>=T0+d: return b
        return zw(s.roh_vor(i,t),b,EASE[e](lin(T0,T0+d,t)))
    def roh_vor(s,i,t):
        T0,_,d,e=s.K[i-1];b=s._p(i-1,t);t1=s.K[i][0]
        return b if i-1==0 or t1>=T0+d else zw(s._p(i-2,t) if i>=2 else b,b,EASE[e](lin(T0,T0+d,t1)))
    def at(s,t):
        t=t if s.z<2 else int(t//s.z)*s.z
        if t in s.C: return s.C[t]
        q=dict(s.roh(t));S_={}
        for k,d in SPAET.items():
            if k in q and d: S_.setdefault(d,s.roh(max(0,t-d)));q[k]=S_[d].get(k,q[k]) if k!='hd' else q['sp'][3]+S_[d]['hd']-S_[d]['sp'][3]      # early, but still on his neck
        # it breathes, and what hangs on it comes later
        b=sin(2*pi*t/44.);sp=q['sp'].copy();sp[2][1]-=2.*b;sp[3][1]-=2.6*b;q['sp']=sp;q['hd']=q['hd']+np.array([0.,-3.*b])
        if s.schl:
            v=[((s.x(t-2*j)-s.x(t-2*j-2))*s.f(t)/s.sc(t)/2,(s.y(t-2*j)-s.y(t-2*j-2))/s.sc(t)/2) for j in range(4)];sw=q['sw'].copy()
            for j in range(4): w=sum(v[:j+1][i][0] for i in range(j+1))/(j+1),sum(v[:j+1][i][1] for i in range(j+1))/(j+1);g=min(3.2,.9*(j+1))*s.schl;sw[j]-=np.array([max(-46,min(46,w[0])),max(-46,min(46,w[1]))])*g
            q['sw']=sw
        s.C[t]=q;return q
    def welt(s,t,p): return s.x(t)+p[0]*s.sc(t)*s.f(t),s.y(t)+p[1]*s.sc(t)
    def draw(s,c,t,rand=MO,r=(5.,4.),vor=None,hinter=None,wisch=1.,**k):
        q={**s.at(t),**_n(k)};sc,f=float(s.sc(t)),float(s.f(t));c.save();c.translate(float(s.x(t)),float(s.y(t)));c.scale(sc*f,sc)
        if wisch and t>=2:
            p=s.at(t-1 if s.z<2 else t-s.z);G=Pic(c)
            for kk,cl in(('al',WB),('ar',WB),('ll',WB),('lr',WB)):
                a,b=p[kk][-1],q[kk][-1];l=hypot(*(b-a))
                if l>90: m=q['sp'][2 if kk[0]=='a' else 0];M=(a+b)/2;n=M-m;n=n/(hypot(*n)+1e-6);M=M+n*l*.22;Q_=spline([a,M,b],8.);G.fill(tube(Q_,[1,10,24*q.get('gr' if kk=='ar' else 'gl',1.)],False),cl,.55*wisch)
        o=s.fn(c,{a:(tuple(map(tuple,b)) if isinstance(b,np.ndarray) and b.ndim==2 else tuple(b) if isinstance(b,np.ndarray) else b) for a,b in q.items()},t,rand,(r[0]*f,r[1]),vor=vor,hinter=hinter);c.restore();return o
