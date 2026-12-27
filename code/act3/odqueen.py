"""OVERDUE 9: the Snow Queen. she is made of ice and good manners. ninety-nine years ago somebody of four had a box of wax crayons"""
from od8 import *
from od8 import _bg
QSK,QSD,QHR,QGW,QTR,QCR,QGL,QHT,QNS,QBK=range(220,230)
# as she is meant to be; as paper, for somebody to colour in
ODP9={QSK:('#f4f6fd','#a8b4dc',None),QSD:('#dfe6f8','#97a6d4',None),QHR:('#eef3ff','#93a6dc','#ffffff'),QGW:('#c4d8f4','#6c84c4','#e8f2ff'),QTR:('#fbfdff','#a9b9e2',None),QCR:('#bfe6fb','#6fa8dc','#ffffff'),QGL:('#e6eefb','#93a4d6',None),QHT:('#e0304a','#96204c','#ff8a90'),QNS:('#dfe6f8','#97a6d4',None),QBK:('#4a5688','#2c3260',None)}
PAPER={k:('#fbf6ea','#d8cfe2',None) for k in ODP9}
P9=[dict(PALO),dict(PALN),dict(PALD),dict(PALG)]
def pals(cr=(),base=PALN):
    """cr: the materials that are still paper under the crayon"""
    d=dict(base); a,b={id(PALN):((.98,.96,1.0),(.92,.90,1.0)),id(PALD):((.90,.95,1.06),(.74,.82,1.04)),id(PALG):((1.02,.98,.90),(.94,.84,.88))}.get(id(base),((1,1,1),(1,1,1))); d.update(tint(ODP9,a,b)); q=tint(PAPER,a,b); d.update({k:q[k] for k in cr}); d[QHT]=ODP9[QHT]; return d
QQ=dict(root=(0,112,0),pel=(0,0,0),che=(0,2,0),hea=(0,0,0),Rh=(-34,112,20),Lh=(34,112,20),Rk='relax',Lk='relax',Rf=(0,-1,.2),Lf=(0,-1,.2),Rp=(1,0,.1),Lp=(-1,0,.1),Rel=(-1,-.4,-.4),Lel=(1,-.4,-.4),k=1.,g=0,look=(0,0),open=.62,brow=(0,.6),mouth='shut',eyes=None,melt=0.,heart=1,hb=0.,lipc=1.,swg=(0,0),pup=1.,train=(0,-1),hairw=0.,cheek=1.)
def qpl(p,x=0,z=0,yaw=0,y=0):
    q=dict(p); R=rot(yaw); T=V(x,y,z)
    for a in('root','Rh','Lh'): q[a]=tuple(R@V(q.get(a,QQ[a]))+T)
    for a in('Rf','Rp','Lf','Lp','Rel','Lel'): q[a]=tuple(R@V(q.get(a,QQ[a])))
    t=q.get('train',QQ['train']); t=R@V(t[0],0,t[1]); q['train']=(t[0],t[2])
    for a in('pel','che','hea'): b=q.get(a,QQ[a]); q[a]=(b[0]+yaw,*b[1:])
    return q
def qface(K,q):
    op=q['open']; lx,ly=q['look']; bi,bo=q['brow']; ps=q['pup']; INK9_='#231c2a'; lp=q['lipc']
    ci=lambda x,y,r,c,e=1.:K.fill([(x+math.cos(a)*r,y+math.sin(a)*r*e) for a in np.linspace(0,6.283,17)[:-1]],c)
    if q['cheek']>.02: # rouge, in circles, by somebody who presses hard
        for s in(-1,1): n=int(26*q['cheek']); K.line([(s*7.6+math.cos(j*.85)*(.8+j*.13),-4.6+math.sin(j*.85)*(.8+j*.12)) for j in range(max(3,n))],1.15,'#f0607a')
    for s in(-1,1):
        x=s*5.9; y=2.6
        if q['eyes']=='zu': K.line([(x-4.2,y-.4+s*.6),(x,y-1.7),(x+4.2,y-.4-s*.6)],1.1,INK9_); [K.line([(x+s*(1.6+1.5*j),y-1.4),(x+s*(2.6+2.*j),y-3.4)],.55,INK9_) for j in range(3)]
        else:
            h=7.0*max(.10,op); O=[(x-s*4.4,y-.6),(x-s*1.8,y+h*.62),(x+s*1.8,y+h*.72),(x+s*5.6,y+1.4+h*.20,1),(x+s*2.8,y-h*.62),(x-s*1.6,y-h*.66)]; K.fill(O,'#fdfeff'); K.clip(O); ci(x+lx*2.7+s*.4,y+ly*2.6,3.1*(.6+.4*ps),'#4f8fd8'); ci(x+lx*2.7+s*.4,y+ly*2.6,1.6*(.6+.4*ps),INK9_); ci(x+lx*2.7+s*.4-1.1,y+ly*2.6+1.2,.75,'#ffffff'); K.end()
            K.line([(x-s*4.7,y-.9),(x-s*1.8,y+h*.66),(x+s*1.8,y+h*.78),(x+s*6.5,y+2.0+h*.2)],1.5,INK9_,taper=False); K.line([(x+s*4.6,y+1.2),(x+s*2.4,y-h*.62),(x-s*1.2,y-h*.66)],.6,INK9_); K.line([(x+s*4.6,y+1.5+h*.2),(x+s*7.4,y+3.4+h*.2)],.9,INK9_)
        K.line([(x-s*3.8,y+7.6+2.2*bi),(x+s*.6,y+9.4+1.1*(bi+bo)),(x+s*6.0,y+7.2+2.4*bo)],1.05,INK9_)
    # the nose is one line. the mouth depends
    K.line([(-.3,1.4),(.5,-3.6),(-.9,-4.4)],.62,'#8f9ac4' if lp<.5 else INK9_)
    mo=q['mouth']; y=-9.6; red='#e0304a'; c_=red if lp>.02 else '#9db4e4'
    if lp>.02: # and lipstick, or thereabouts
        n=int(15*lp); K.line([((-1)**j*(6.8-abs(j-7)*.30+1.1*math.sin(j*2.1)),y+3.8-j*.58+.3*math.sin(j*1.7)) for j in range(max(3,n))],1.5,red,taper=False)
    if mo=='o': K.fill([(math.cos(a)*2.1,y+math.sin(a)*2.7) for a in np.linspace(0,6.283,15)[:-1]],'#7a1f38'); K.line([(math.cos(a)*2.2,y+math.sin(a)*2.8) for a in np.linspace(0,6.283,17)],.7,INK9_,taper=False)
    elif mo=='schrei': O=[(-4.6,y+2.4),(0,y+3.4),(4.6,y+2.4),(3.8,y-4.6),(0,y-6.4),(-3.8,y-4.6)]; K.fill(O,'#7a1f38'); K.clip(O); K.fill([(-4,y+3.6,1),(4,y+3.6,1),(3.4,y+1.5),(-3.4,y+1.5)],'#ffffff'); K.fill([(-2.6,y-6),(0,y-3.4),(2.6,y-6),(0,y-8)],'#d8566e'); K.end(); K.line(O+O[:1],.8,INK9_,taper=False)
    elif mo=='grit': O=[(-4.4,y+1.4,1),(4.4,y+1.4,1),(4.0,y-1.8,1),(-4.0,y-1.8,1)]; K.fill(O,'#ffffff'); K.line(O+O[:1],.7,INK9_,taper=False); [K.line([(x,y+1.3),(x,y-1.7)],.4,INK9_,taper=False) for x in(-2.4,-.8,.8,2.4)]
    else:
        d=dict(shut=0.,smile=1.5,sad=-1.7,wob=0.).get(mo,0.); K.fill([(-3.6,y+d*.7),(-1.4,y+1.5),(0,y+.9),(1.4,y+1.5),(3.6,y+d*.7),(0,y-1.9)],c_); K.line([(-4.2,y+d+.1),(-1.6,y-.1-(.5*d if d>0 else 0)),(0,y+.1),(1.6,y-.1-(.5*d if d>0 else 0)),(4.2,y+d+.1)] if mo!='wob' else [(-4,y),(-2,y+.9),(0,y-.7),(2,y+.9),(4,y-.2)],.75,INK9_)
def queen(p={},m=None,tag='qn'):
    """tall, and then a crown"""
    q={**QQ,**p}; m=m or Mod(); k=q['k']; G_=q['g']; ml=q['melt']; rt=V(q['root'])-V(0,40*ml*k+q.get('kn',0.)*k,0); fl=V(q['root'])[1]-112*k; Rp=rot(*q['pel']); Rc=rot(*q['che']); Rh=rot(*q['hea']); w=lambda i,a=1.:math.sin(G_*.22-i*.9)*a; r=lambda x,y,z:rt+Rp@V(x,y,z)*k; c0=rt+Rp@V(0,8,0)*k; c=lambda x,y,z:c0+Rc@V(x,y,z)*k
    # the gown: a bell with folds, longer behind
    ob=tag+'g'; g=m.grp(); sw=V(q['swg'][0],0,q['swg'][1])*k; bot=V(rt[0],fl+4*k,rt[2])+sw; top=c(0,2,0); wd=1+.55*ml; mid=(bot+top)/2+(top-bot)*.10; m.cone(mid,top,23*k*wd,11.6*k,QGW,ob,'s',g,0,1,.86,Rp[:,2]); m.cone(bot,mid,46*k*wd,23*k*wd,QGW,ob,'s',g,0,1,.9,Rp[:,2],cap=.05); td=V(q['train'][0],0,q['train'][1]); m.ell(bot+td*40*k+V(0,3,0)*k,frame((0,1,0),td),np.array((34,7,34))*k,QGW,ob,'s',g,6*k)
    H_=frame((0,1,0),Rp[:,2]); n=19
    for i in range(n): a=i/n*6.283; u=H_@V(math.sin(a),0,math.cos(a)*.92); e=max(0,float(u@td))**2; pt=bot+u*(46*wd+30*e)*k; pt[1]=fl+(4.5+1.2*math.sin(i*2.2+G_*.2))*k; m.ell(pt,frame((0,1,0),u),(9.4*k,6.2*k,4.4*k),QTR,ob+'h',('h',i),None,0)
    for a in(-1.0,-.42,.1,.62,1.1): u=H_@V(math.sin(a),0,math.cos(a)*.9); m.world([bot+u*46.6*k*wd+V(0,9,0)*k,mid+u*23.6*k*wd,(mid+top)/2+u*18.2*k],1.0,3.)
    # bodice
    g=m.grp(); m.cone(top,c(0,34,0),12.4*k,16.4*k,QGW,tag+'c','b',g,0,1,.80,Rc[:,2]); m.ell(c(0,38,-.5),Rc,np.array((19.5,12,13))*k,QGW,tag+'c','b',g,7*k); m.cone(c(0,3,1),c(0,.2,1),14.2*k,14.4*k,QTR,tag+'c','bl',None,0,1,.84,Rc[:,2]); m.cone(c(0,8,12.0),c(0,-16,16.),5.6*k,.8*k,QTR,tag+'c','st',None,0,1,.45,Rc[:,2])
    # what is on her chest and doesn't belong to her
    if q['heart']>0: b=1+.16*q['hb']; hh=c(-7.5,31,13.6); Rk_=Rc@rot(-12,-4,0); g=m.grp(); [m.cone(hh+Rk_@V(s*2.9,1.9,0)*k*b,hh+Rk_@V(0,-5.2,0)*k*b,4.1*k*b,.7*k,QHT,tag+'he','h',g,1.0*k,1,.5,Rk_[:,2]) for s in(-1,1)]
    # neck, collar like a frozen fan
    nb=c(0,46,-1); hc=nb+Rc@V(0,20,2)*k+Rh@V(0,15,2)*k; h=lambda x,y,z:hc+Rh@V(x,y,z)*k; m.cone(nb,h(0,-9,-1),5.2*k,4.8*k,QSK,tag+'n','n',None,0)
    for i in range(9): a=math.radians(-70+17.5*i); d=Rc@nz(V(math.sin(a)*1.10,math.cos(a)*.9+.30,-.40)); L_=(50+16*math.cos(a*1.0)+(5 if i%2 else -4))*(1-.45*ml); m.cone(c(0,42,-8)+d*8*k,c(0,42,-8)+d*L_*k*1.35-V(0,14*ml*abs(math.sin(a)),0)*k,7.4*k,.6*k,QTR,tag+'co',('f',i),None,0,1,.26,Rc[:,2])
    # head
    s0_=m.snap(); gh=m.grp(); oh=tag+'h'; hp=[m.ell(h(0,2,0),Rh,np.array((14.2,16.4,14.4))*k,QSK,oh,'h',gh,0),m.cone(h(0,-3,2.6),h(0,-16.4,6.2),10.6*k,2.9*k,QSK,oh,'h',gh,6*k)]
    # hair: a wave that stopped
    hw=q['hairw']; g=m.grp(); m.ell(h(0,9,-5),Rh,np.array((17,14.5,15.5))*k,QHR,tag+'r','c',g,0); m.ell(h(0,20,-8),Rh,np.array((14.5,12.5,13))*k,QHR,tag+'r','c',g,6*k); m.ell(h(2+w(1,.8),30-5*ml,-10),Rh,np.array((10.5,9.5,10))*k,QHR,tag+'r','c',g,5*k)
    for s in(-1,1):
        m.cone(h(s*2,17.2,10.5),h(s*13.8,5,6.5),5.4*k,4.6*k,QHR,tag+'r',('f',s),None,0,1,.7,Rh[:,2])
        for j,(x,z,L_) in enumerate(((14.6,3,26),(15.8,-3,34),(13.6,-9,40))): m.chain([h(s*x,2,z),h(s*(x+2+hw*6),-L_*.5,z-1-hw*10),h(s*(x+.6+w(j,1.2)+hw*16),-L_*(1-.5*hw),z-2-hw*26)],[4.0*k,3.0*k,.5*k],QHR,tag+'r',('i',s,j),None,0)
    # the crown is icicles, the right way up
    cy=17.5; tl=ml*14
    for i in range(9): a=math.radians(-100+25*i); u=Rh@V(math.sin(a),0,math.cos(a)*.95); L_=(26 if i==4 else 19 if i%2==0 else 12)*(1-.35*ml); b=h(0,cy,-2)+u*13.2*k; m.cone(b,b+(Rh@V(0,1,0)+u*(.16+.5*ml))*L_*k,3.5*k,.5*k,QCR,tag+'k',('c',i),None,0)
    m.chain([h(0,cy-.4,-2)+Rh@V(math.sin(a),0,math.cos(a)*.95)*13.6*k for a in np.linspace(-2.2,2.2,15)],[2.1*k]*15,QCR,tag+'k','b',None,0)
    m.decals.append(dict(o=hc,R=Rh,prims=hp,draw=lambda K,f_=q:qface(K,f_),obj=oh,mats=[QSK],far=60*k,sc=k,shade=(.72,.72,.90)))
    HK=q.get('hk',1.42); rescale(m,s0_,HK,h(0,-10,0)); h0=h(0,-10,0); h1=h; h=lambda x,y,z:h0+(h1(x,y,z)-h0)*HK
    # arms: a trumpet of a sleeve, a long glove
    for s,S in((-1,'R'),(1,'L')):
        A1,A2=36*k,37*k; sh=c(s*18.5,41,0); wr=V(q[S+'h']); el=ik(sh,wr,A1,A2,V(q[S+'el'])); oa=tag+'a'+S; u=nz(wr-el); F=frame(u,Rc[:,2]); g=m.grp(); m.ell(sh,Rc,np.array((9.5,9.5,9.5))*k,QGW,oa,'u',g,0); m.cone(sh,el,7.4*k,6.4*k,QGW,oa,'u',g,2*k); e2=el+(wr-el)*.62; m.cone(el,e2,6.6*k,12.5*k,QGW,oa,'u',g,2*k); m.cone(e2-V(0,1,0)*k,e2-V(0,26*(1-abs(u[1])*.8),0)*k-u*2*k,8*k,1.2*k,QGW,oa,'u',g,6*k,1,.6,u)
        [m.ell(e2+F@V(math.sin(a),0,math.cos(a))*12*k,frame(F@V(math.sin(a),0,math.cos(a)),u),(4*k,2.6*k,3.2*k),QTR,oa,('t',a),None,0) for a in np.linspace(0,6.283,11)[:-1]]
        m.cone(e2,wr,4.2*k,3.7*k,QGL,oa+'h','g',None,0); hand(m,wr,q[S+'f'],q[S+'p'],1 if s<0 else -1,q[S+'k'],oa+'h',g_mat=QGL,skin=QGL,sc=1.28*k)
    return m,dict(h=h,hc=hc,Rh=Rh,c=c,Rc=Rc,r=r,brow=h(0,9,14),top=h(0,46,-2),sh=c(0,46,0),bot=bot)
def QN(m,x,z,yaw=0,tag='qn',y=0,**p): return queen(qpl(p,x,z,yaw,y),m,tag)[1]
# ------------------------------------------------------------------ wax
CRY={QSK:('#8fcf5a',-38),QSD:('#8fcf5a',-38),QHR:('#f4862a',62),QGW:('#a04cc8',-52),QTR:('#f27aa8',20),QCR:('#f8cc2e',80),QGL:('#3f8fe0',-20),QHT:('#e0304a',40),QNS:('#8fcf5a',-38),QBK:('#4a5688',10)}
TW,TH_=2600,1700
def grain():
    if 'grn' not in _bg:
        r=np.random.default_rng(5); a=cv2.GaussianBlur(r.random((TH_,TW)).astype(np.float32),(0,0),1.15); b=cv2.GaussianBlur(r.random((TH_,TW)).astype(np.float32),(0,0),2.4); a=(a-a.mean())/a.std(); b=(b-b.mean())/b.std(); _bg['grn']=np.clip((a*.7+b*.5+1.15)*1.1,0,1).astype(np.float32)
    return _bg['grn']
def ctex(ang,seed,sp=17):
    """hatching with a wax crayon: how much of it is on the paper"""
    kk=('ctx',int(ang),seed,sp)
    if kk not in _bg:
        g=random.Random(seed*77+int(ang)*3+sp); D=int(math.hypot(TW,TH_))+80; a=np.zeros((D,D),np.float32); y=0; side=1
        while y<D:
            t=g.uniform(.66,.98)*sp; tilt=g.uniform(-14,14); xs=np.arange(-40,D+90,70); P=np.array([(x,y+tilt*(x/D-.5)*2+g.uniform(-2.6,2.6)) for x in xs]); c=curve([tuple(p) for p in P],False,12.)[0]; q=np.zeros((D,D),np.uint8) if 0 else None; y0=max(0,int(c[:,1].min()-t)); y1=min(D,int(c[:,1].max()+t)+1)
            if y1>y0: b=np.zeros((y1-y0,D),np.uint8); cv2.polylines(b,[np.round((c-(0,y0))*8).astype(np.int32)],False,255,max(2,int(t)),cv2.LINE_AA,3); v=g.uniform(.74,1.); a[y0:y1]=1-(1-a[y0:y1])*(1-b.astype(np.float32)/255.*v)
            y+=sp*g.uniform(.72,1.30)
        M_=cv2.getRotationMatrix2D((D/2,D/2),ang,1.); M_[0,2]+=TW/2-D/2; M_[1,2]+=TH_/2-D/2; a=cv2.warpAffine(a,M_,(TW,TH_)); a=cv2.GaussianBlur(a,(0,0),.9); gr=grain(); a=a*np.clip(gr*1.25+(a-.75)*1.2,0,1); _bg[kk]=np.clip(a,0,1).astype(np.float32)
    return _bg[kk]
def matm(m,cam): return run(m.arr(),len(m.P),cam.c(),W,H)[2]
def wax(mask,c,ang,g,org=(0,0),ex=20,amt=1.,sp=17,every=6):
    """a mask, scribbled over: past the edge, every line as far as it likes. alpha 0..1"""
    ys,xs=np.where(mask>.3)
    if not len(ys): return None
    pad=ex+16; y0,y1,x0,x1=max(0,ys.min()-pad),min(H,ys.max()+pad),max(0,xs.min()-pad),min(W,xs.max()+pad); sub=mask[y0:y1,x0:x1].astype(np.float32); sd=int(g//every)%3; tx=ctex(ang,sd,sp); ox,oy=(int(org[0])*-1+TW//2+x0)%(TW-(x1-x0)) if TW>(x1-x0) else 0,(int(org[1])*-1+TH_//2+y0)%(TH_-(y1-y0)) if TH_>(y1-y0) else 0; t=tx[oy:oy+(y1-y0),ox:ox+(x1-x0)]
    # which line of the hatching a point is on decides how far it goes over
    a=math.radians(-ang); dx,dy=math.cos(a),math.sin(a); yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); row=((-(xx-org[0])*dy+(yy-org[1])*dx)/sp); r=np.floor(row); j=lambda q:np.mod(np.sin(r*12.9898+q+sd*3.1)*43758.5453,1.).astype(np.float32); out=sub
    for s,q in((1,1.7),(-1,5.3)):
        o=(j(q)**1.6*(ex+6)-6)*s; X=xx-x0-o*dx; Y=yy-y0-o*dy; out=np.maximum(out*(1. if s>0 else 1.),cv2.remap(sub,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT))
    al=np.clip(cv2.GaussianBlur(out,(0,0),.9)*t,0,1)
    if amt<1: # rubbed out, in strokes
        n=_bg.setdefault('rubn',cv2.resize(cv2.GaussianBlur(np.random.default_rng(8).random((H//6,W//3)).astype(np.float32),(0,0),3.),(TW,TH_))); q=n[oy:oy+(y1-y0),ox:ox+(x1-x0)]; q=(q-n.min())/(n.max()-n.min()); al=al*np.clip((amt*1.3-.15-q)*7+.5,0,1)
    return (slice(y0,y1),slice(x0,x1)),al
def showq(im,m,cam,lk,cr,g=0,org=(960,540),ex=20,sp=17):
    """cr: material -> how much of the crayon is left (0..1)"""
    b,cel,T=comp(im,m,cam,lk); M=matm(m,cam); b=b.astype(np.float32); ca=cel[...,3].astype(np.float32)/255.
    for mt in(QTR,QGW,QHR,QSK,QGL,QCR,QHT):
        am=cr.get(mt,0.)
        if am<=.01 or mt not in CRY: continue
        mk=(M==mt)
        if mt==QSK: mk=mk
        w=wax(mk.astype(np.float32),CRY[mt][0],CRY[mt][1],g,org,ex if mt not in(QSK,QHT) else int(ex*.55),am,sp)
        if w is None: continue
        sl,al=w; c=np.array(col3(CRY[mt][0]),np.float32); x=b[sl]; ins=(M[sl]==mt)[...,None]; A=al[...,None]; L=x.max(2,keepdims=True)/255.
        # inside: the wax takes the light of the paper. outside: it simply lies on top
        out=c*(.52+.40*0+.0*L); b[sl]=np.where(ins,x*(1-A)+x*(c/250.)*A,x*(1-A*.94*(1-ca[sl][...,None]*.5))+c*.88*A*.94*(1-ca[sl][...,None]*.5))
    return np.clip(b,0,255).astype(np.uint8)
def palq(cr,base=PALN): return pals([k for k,v in cr.items() if v>.5],base)
ALLC={k:1. for k in(QTR,QGW,QHR,QSK,QGL,QCR,QHT)}
# ------------------------------------------------------------------ the sun out of the corner of the picture
def waxl(P_,w,c,g=0,seed=0,al=1.):
    """a line with a crayon. gives a layer (rgb float, alpha)"""
    pass
def sunny(im,x,y,r,g=0,look=(0,0),mood='froh',sq=0.,al=1.,scarf=0.,pale=0.,rot9=0.,lit=.5,blink9=(),boil=6):
    """somebody of four has drawn him. he is very fond of everyone"""
    a=np.zeros((H,W,4),np.uint8); fx=Fx(); sd=int(g//boil)%3; rg=random.Random(11+sd); ys=.12*sq; X=lambda a_,q:(x+math.cos(a_)*q*(1+ys),y+math.sin(a_)*q*(1-ys)); Y1,O1='#ffd61f','#f59a1c'
    if lit>0: im=glow(im,x,y,r*3.4,'#ffd060',lit*(1-pale*.8))
    n=13
    for i in range(n):
        a_=i/n*6.283+rot9+.03*math.sin(g*.2+i); l=(1.62+.26*math.sin(i*2.3+1)+.08*math.sin(g*.5+i*1.9))*r; p0,p1=X(a_,r*1.22),X(a_+rg.uniform(-.05,.05),l); fx.ink([p0,((p0[0]+p1[0])/2+rg.uniform(-3,3),(p0[1]+p1[1])/2+rg.uniform(-3,3)),p1],np.array([1.,1.,.8])*r*.075,O1 if i%2 else Y1)
    P_=[X(q,r*(1+.035*math.sin(q*3+1)+.02*math.sin(q*7+sd))) for q in np.linspace(0,6.283,40)[:-1]]; ln=fx.a.copy()
    # the disc, hatched
    mk=np.zeros((H,W),np.uint8); cv2.fillPoly(mk,[np.round(np.array(P_)*8).astype(np.int32)],255,cv2.LINE_AA,3); w=wax(mk.astype(np.float32)/255.,Y1,-34,g,(x,y),int(r*.16),1.,max(9,int(r*.17)),boil); o=im.astype(np.float32)
    gr=grain()[:H,:W][...,None]; la=ln[...,3:].astype(np.float32)/255.*np.clip(gr*1.1,0,1)*al*(1-.75*pale); o=o*(1-la)+ln[...,:3].astype(np.float32)/np.maximum(ln[...,3:].astype(np.float32),1.)*255.*la
    if w: sl,A=w; A=(A*al*(1-.8*pale))[...,None]; pm=(mk[sl].astype(np.float32)/255.*al*(1-.8*pale)*.55)[...,None]; o[sl]=o[sl]*(1-pm)+np.array((255,240,170),np.float32)*pm; o[sl]=o[sl]*(1-A)+np.array(col3(Y1),np.float32)*A
    fx=Fx(); T9=np.linspace(-.4,6.7,46); fx.ink([X(q,r*(1.0+.05*math.sin(q*2.6+sd)+.012*(q>6))) for q in T9],np.full(46,r*.085),O1)
    lx,ly=look; IK='#3a2418'; K9=(1.0,1.0)
    for s in(-1,1): [fx.ink([(x+s*r*.52+math.cos(j*.9)*r*(.03+j*.0085),y+r*.20+math.sin(j*.9)*r*(.03+j*.0075)) for j in range(17)],np.full(17,r*.05),'#f26a5a')]
    zu=mood in('zu','kalt','selig') or any(b_<=g<b_+4 for b_ in blink9)
    for s in(-1,1):
        ex_,ey_=x+s*r*.27+lx*r*.12,y-r*.16+ly*r*.10
        if zu: fx.ink([(ex_-r*.12,ey_+r*.03),(ex_,ey_-r*.07),(ex_+r*.12,ey_+r*.03)],np.full(3,r*.075),IK)
        else: h_=(.17 if mood!='gross' else .24)*r; fx.blob([(ex_+math.cos(q)*r*(.085 if mood!='gross' else .13),ey_+math.sin(q)*h_) for q in np.linspace(0,6.283,13)[:-1]],IK); fx.blob([(ex_-r*.03+math.cos(q)*r*.035,ey_-r*.07+math.sin(q)*r*.045) for q in np.linspace(0,6.283,9)[:-1]],'#fff6d8')
        if mood in('traurig','gross'): fx.ink([(ex_-s*r*.15,ey_-r*.33),(ex_+s*r*.15,ey_-r*.24)],np.full(2,r*.06),IK)
    my=y+r*.30+ly*r*.06; mx=x+lx*r*.10
    if mood in('froh','zu','selig'): fx.ink([(mx-r*.36,my-r*.10),(mx-r*.18,my+r*.13),(mx,my+r*.19),(mx+r*.18,my+r*.13),(mx+r*.36,my-r*.10)],np.full(5,r*.085),IK)
    elif mood=='lach': fx.blob([(mx-r*.38,my-r*.10,1),(mx+r*.38,my-r*.10,1),(mx+r*.2,my+r*.26),(mx,my+r*.32),(mx-r*.2,my+r*.26)],IK); fx.blob([(mx-r*.14,my+r*.24),(mx,my+r*.12),(mx+r*.14,my+r*.24),(mx,my+r*.30)],'#f26a5a')
    elif mood=='o': fx.blob([(mx+math.cos(q)*r*.10,my+r*.04+math.sin(q)*r*.13) for q in np.linspace(0,6.283,13)[:-1]],IK)
    elif mood=='kalt': fx.ink([(mx-r*.3+j*r*.1,my+(r*.05 if j%2 else -r*.05)) for j in range(7)],np.full(7,r*.07),IK)
    else: fx.ink([(mx-r*.26,my+r*.13),(mx,my-r*.02),(mx+r*.26,my+r*.13)],np.full(3,r*.085),IK)
    if scarf>0: # a small one
        sc=scarf; fx.blob([(x-r*.86,y+r*.62),(x,y+r*1.02),(x+r*.86,y+r*.62),(x+r*.80,y+r*.92),(x,y+r*1.32),(x-r*.80,y+r*.92)],'#eaf4ff',int(255*min(1,sc))); fx.blob([(x+r*.38,y+r*.98),(x+r*.66,y+r*.90),(x+r*.82,y+r*1.55),(x+r*.50,y+r*1.62)],'#eaf4ff',int(255*min(1,sc))); [fx.ink([(x+q*r,y+r*(.98-.36*q*q)),(x+q*r*.98,y+r*(1.26-.36*q*q))],np.full(2,r*.05),'#8fb4e8') for q in(-.6,-.3,0,.3,.6)]; fx.ink([(x-r*.86,y+r*.62),(x,y+r*1.02),(x+r*.86,y+r*.62)],np.full(3,r*.05),'#5a78b8'); fx.ink([(x+r*.80,y+r*.92),(x,y+r*1.32),(x-r*.80,y+r*.92)],np.full(3,r*.05),'#5a78b8')
    f=fx.a.astype(np.float32); fa=f[...,3:]/255.*al*(1-.7*pale); o=o*(1-fa)+f[...,:3]*al*(1-.7*pale); return np.clip(o,0,255).astype(np.uint8)
CFL=('#f4862a','#3f8fe0','#f27aa8','#6fc04a','#f8cc2e','#a04cc8')
def snowx(im,g,n=90,k=1.,wind=(-5,9),seed=1,col=1.,big=1.,al=1.):
    """it snows. in all the colours there were in the box. col: 0 = white, as it should be"""
    fx=Fx(); g_=random.Random(seed)
    for j in range(n):
        z=g_.uniform(.5,1.6)*big; vx,vy=wind[0]*z,wind[1]*z; x=(g_.uniform(0,2200)+vx*g+26*math.sin(g*.05+j))%2200-140; y=(g_.uniform(0,1300)+vy*g)%1300-110; r=(8+7*z)*k; c=CFL[j%6] if (j*37%100)/100.<col else '#f4f8ff'; a0=g*.03*(1 if j%2 else -1)+j
        [fx.ink([(x-math.cos(a0+q*1.047)*r,y-math.sin(a0+q*1.047)*r),(x+math.cos(a0+q*1.047)*r,y+math.sin(a0+q*1.047)*r)],np.full(2,r*.20),c,int(235*al)) for q in range(3)]
    return lay(im,fx)
def frost(fx,x,y,L,a,g,c='#f4862a',n=5,seed=1):
    """ice, by the same hand"""
    r=random.Random(seed); [fx.ink([(x,y),(x+math.cos(a+q)*L*l*.5+r.uniform(-4,4),y+math.sin(a+q)*L*l*.5),(x+math.cos(a+q)*L*l,y+math.sin(a+q)*L*l)],np.array([7.,5.,1.5])*L/90.,c) for q,l in[(r.uniform(-.7,.7),r.uniform(.6,1.1)) for _ in range(n)]]
if __name__=='__main__':
    cam=Cam((0,150,460),(0,118,0),46); im=olib(cam,.8,0,1.3); m=Mod()
    QN(m,-130,0,16,g=4,Lh=(56,150,34),Lk='open',Lf=(.4,.9,.3),Lp=(-1,.1,.2),look=(.3,.1)); G(m,30,60,-10,face=dict(mouth='zunge',look=(-.5,.6),brow=(1,1)))
    im=showq(im,m,cam,LK(pal=palq(ALLC),lw=4.8),ALLC,4,(700,540)); m=Mod(); cr={}
    QN(m,150,0,-14,tag='q2',g=9,lipc=0,cheek=0,Rh=(-30,150,40),Rk='open',Rf=(-.3,.9,.4),Rp=(.3,0,1),look=(-.4,0),mouth='smile'); im=showq(im,m,cam,LK(pal=palq(cr),lw=4.8),cr,4,(1200,540))
    im=sunny(im,960,220,90,4,(.3,.2)); im=sunny(im,1700,240,70,4,(-.3,.2),'kalt',scarf=1); im=snowx(im,4,40); cv2.imwrite('/tmp/a.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
