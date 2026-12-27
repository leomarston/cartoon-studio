"""what every part of FIVE O'CLOCK SHADOW needs"""
import sys; sys.path[:0]=['/home/claude/show/five','/home/claude/show/next']
from fs_cast import *
import fs_cast,ng0,pa_cast as _pc
from ng0 import *
from ngp4 import cupr
from fs_bg import YG,GY5
from w0 import rt
SHC_=fs_cast.SHC; im=fs_cast.im; im3=fs_cast.im3; kb=fs_cast.kb; s0.kb=kb; s0.im3=im3
def wr(X,Y,K=.5,flip=1,r0=0):
    """somewhere in the world"""
    def mk(dy=0,r=0,dx=0,up=0,fl=None): f=flip if fl is None else fl; return Mo(X+dx*K/.5*flip,Y-up*K/.5,K,(r+r0)*1,f,dy)
    return mk
KS=.62; KU=KS/.5
def cn(flip=1,ks=KS): return wr(960,1000,ks,flip)                                   # on the sheet, for shadows
def u9(M_,dx,dy): u,v=rt(dx*M_.k/.5*M_.flip,dy*M_.k/.5,M_.r) if M_.r else (dx*M_.k/.5*M_.flip,dy*M_.k/.5); return M_.x+u,M_.y+v
def hs(M_,dx,dy,a=0,h='rest',side=1,b=60): x,y=u9(M_,dx,dy); return M_.h(x,y,(a if M_.flip>0 else 180-a)+M_.r,h,side,1,b)
def bent(c,fn,X,Y,K=.5,yg=YG,gx=1.7,gy=.55,wk=1.12,ln=.22,a=.60,al=None,top=None,ks=KS,col=SHC_):
    """fn drawn on the sheet (feet at 960,1000, size .8), lying on the ground from X,Y to the wall and then going up it"""
    q=K/ks; h0=max(0.,(Y-yg)/gy); yy=c.p(0,yg)[1]; msk=lambda up:(lambda A:_cl(A,yy,up,al))
    L=[]
    if h0>1: L.append(shad(fn,aff(c,X,Y,q,gy*q,gx*q),a,col,clip=msk(0)))
    L.append(shad(fn,aff(c,X+h0*gx-h0*ln*wk,yg+h0*wk,q*wk,q*wk,ln*q*wk),a,col,clip=msk(1))); return L
def _cl(A,yy,up,al):
    o=np.full(A.shape,255,np.uint8); y=int(round(max(0,min(H,yy)))); 
    if up: o[y:]=0
    else: o[:y]=0
    return o if al is None else cv2.multiply(o,al,scale=1/255.)
def onwall(c,fn,X,yg=YG,K=.56,ln=0.,a=.60,kx=1.,ky=1.,al=None): q=K/KS; return shad(fn,aff(c,X,yg,q*kx,q*ky,ln*q),a,clip=al)
def gsh(c,fn,X,Y,K=.5,gx=1.7,gy=-.30,a=.5): q=K/KS; return shad(fn,aff(c,X,Y,q,gy*q,gx*q),a)
def him9(M_,m,feet=FT,pre=None,post=None,dy=None,arms=(),socks=None):
    def f(s): pre and pre(s); mm(s,M_.x,M_.y,M_.k,M_.flip,m,feet,M_.r,dy=M_.dy if dy is None else dy,**({} if socks is None else dict(socks=socks))); post and post(s); [M_.sl(s,m[a]) for a in arms if m.get(a)]
    return f
def sheln(M_): return M_
def snl(X,Y,K=.42,flip=1,n=None,sip=0.,i=0,c='#e8b04a',cup9=1,r=0):
    """her, with tea. fn(s)"""
    S_=Sn(X,Y,K,0,flip); n=n or nn(eyes=dict(px=-.5,py=.1,up=.45),mouth='shut'); q=K/.42
    def f(s):
        if cup9: hx,hy=X-(74-16*sip)*q*flip,Y-(84+70*sip)*q; m=P(n,af=S_.h(hx+16*q*flip,hy+10*q,-150 if flip>0 else -30,'open','af',1,60)); sn(s,m,X,Y,K,flip,cosy_=False,sh=False); cup(s,hx,hy,.44*q,c,flip=-flip,steam=i,r=-18*sip*flip)
        else: sn(s,n,X,Y,K,flip,cosy_=False,sh=False)
    return f
def evening(G,a=.0): return G
def scn(c,plate='yard',sky='skya'): G=c.bg(sky,.08,-200,-160,1.2) if plate in('lane',) else c.bg(sky,.08); c.cut(G,plate,1.,0,0,1.); return G
def alp(c,plate): M_=c.m(1.); return cv2.warpAffine(im(plate)[:,:,3],M_,(W,H),flags=cv2.INTER_LINEAR)
def leg9(s,M_,hip,kn,ft,a=0,shoe_=True,wd=(124,112,104,100)):
    """a leg with a real knee. rig units from the middle of him: x forwards, y up from the ground"""
    lw=s.lw; s.lw=lw/M_.k**.62
    with s.at(M_.x,M_.y,M_.r,M_.k*M_.flip,M_.k):
        q=[(hip[0],-hip[1]),((hip[0]+kn[0])/2.,-(hip[1]+kn[1])/2.-6),(kn[0],-kn[1]),((kn[0]*.45+ft[0]*.55),-(kn[1]*.45+ft[1]*.55)),(ft[0],-ft[1]-34),(ft[0]+math.sin(math.radians(a))*10,-ft[1]-22)]; s.limb(q,[wd[0],wd[1],wd[1]*.96,wd[2],wd[3],wd[3]],MF['fur'],9.5); shoe_ and td_cast.shoe(s,ft[0],-ft[1],a)
    s.lw=lw
import act as _act9
MF=_act9.M if hasattr(_act9,'M') else {'fur':'#8a5a36'}
def sitl(M_,m,drop=205,kn=((250,232),(300,226)),ft=((236,0,0),(330,0,0)),hx=(-30,50),pre=None,post=None,arms=()):
    """sitting, seen from the side: legs forward"""
    def f(s):
        pre and pre(s); h=445-drop; [leg9(s,M_,(hx[j],h+10),kn[j],ft[j][:2],ft[j][2]) for j in(0,1)]; mm(s,M_.x,M_.y,M_.k,M_.flip,m,FT,M_.r,dy=drop,legs=False); post and post(s); [M_.sl(s,m[a]) for a in arms if m.get(a)]
    return f
def L3(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b))
# ------------------------------------------------------------------ one outline into another
def sil(key,fn,N9=420,k=.5):
    """the outline of what fn draws on the sheet"""
    def mk():
        s=Sheet(); s.lw=.85; fn(s); s.c=None; a=cv2.copyMakeBorder((s.a[:,:,3]>110).astype(np.uint8),2,2,2,2,cv2.BORDER_CONSTANT); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); c=max(cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[:,0].astype(float)-2
        return resa(c,N9)
    return memo(('sil',key),mk)
def resa(c,N9=420,at=None):
    """N9 points with equal gaps, beginning under the middle"""
    c=np.asarray(c,float)
    if np.sum(c[:,0]*np.roll(c[:,1],-1)-np.roll(c[:,0],-1)*c[:,1])<0: c=c[::-1]
    x0=(c[:,0].min()+c[:,0].max())/2. if at is None else at[0]; y0=c[:,1].max() if at is None else at[1]; j=int(np.argmin((c[:,0]-x0)**2+(c[:,1]-y0)**2)); c=np.roll(c,-j,0); c=np.vstack([c,c[:1]]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; u=np.linspace(0,L[-1],N9,endpoint=False); return np.stack([np.interp(u,L,c[:,0]),np.interp(u,L,c[:,1])],1)
def mrf(a,b,t,curl=0.):
    t=max(0.,min(1.,t)); 
    if t<=0: return a
    if t>=1: return b
    N_=len(a); u=np.linspace(0,1,N_); w=np.clip(t*1.6-.6*np.abs(np.sin(u*math.pi)),0,1); w=(w*w*(3-2*w))[:,None]; p=a+(b-a)*w
    if curl: c=p.mean(0); q=p-c; r=np.radians(curl*np.sin(math.pi*t))*(np.hypot(q[:,0],q[:,1])/400.); p=c+np.stack([q[:,0]*np.cos(r)-q[:,1]*np.sin(r),q[:,0]*np.sin(r)+q[:,1]*np.cos(r)],1)
    return p
def ply(p,w=0): return lambda s:s.shape([(float(x),float(y),1) for x,y in p],'#222222',w)
# ------------------------------------------------------------------ the mole
VL,VLL,PNK='#5b5468','#7a7288','#f0a898'
def mole(s,x,y,k=1.,flip=1,i=0,al=None,ar=None,look=0.,mouth='flat',walk=None,r=0,gl9=0.,nose=0.,squ=0.):
    """he can't see a thing. 420 high. al/ar: hands (dx,dy,angle) from his feet"""
    lw=s.lw; s.lw=lw/k**.62
    with s.at(x,y,r,k*flip*(1+squ*.12),k*(1-squ*.12)):
        f=walk or ((-46,0),(46,0)); [s.shape([(a-40,b-22),(a-44,b+2),(a+50,b+4),(a+60,b-10),(a+30,b-30)],PNK,8) for a,b in f]
        A=lambda q:q
        def hand(h,sg,bk):
            hx,hy,a=h; sx,sy=sg*78,-238; mx,my=(sx+hx)/2-sg*14,(sy+hy)/2+26; s.ell(sx,sy,32,32,VL,8); s.limb([(sx,sy),(mx,my),(hx,hy)],[62,54,46],VL,8,join=1.12)
            with s.at(hx,hy,a): s.shape([(-24,-30),(30,-44),(64,-34),(58,-20),(78,-10),(66,2),(76,18),(54,20),(52,36),(20,38),(-24,26)],PNK,8); [s.line([(28,q*18-2),(50,q*20-2)],5,0,0) for q in(-.7,.4)]
        if al: hand(al,-1,1)
        s.shape([(-100,-30),(-126,-160),(-110,-300),(-64,-388),(0,-410),(64,-388),(108,-300),(124,-160),(96,-30),(0,-8)],VL,9.5)
        B=[(-126,-160),(-116,-262),(-60,-246),(0,-232),(62,-246),(114,-262),(124,-160),(110,-74),(0,-54),(-114,-74)]; s.shape(B,'#d9a03c',8); s.line([(0,-232),(2,-58)],6,0,0); [s.ell(16,q,7,7,'#fbf2dc',5) for q in(-196,-150,-104)]
        s.line([(-64,-262),(-54,-150),(-60,-92)],20,0,0); s.line([(-64,-262),(-54,-150),(-60,-92)],12,0,0,c='#fbf2dc'); s.line([(70,-262),(78,-170),(72,-120)],20,0,0); s.line([(70,-262),(78,-170),(72,-120)],12,0,0,c='#fbf2dc'); [s.line([(q-8,y9),(q+3,y9)],4,0,0) for q,y9 in((-56,-190),(-54,-160),(-58,-130),(-60,-106),(76,-200),(78,-170),(74,-140))]
        hx,hy=16*look,-320
        s.shape([(hx-30,hy-4),(hx+30,hy-24),(hx+96+nose*20,hy-14),(hx+126+nose*24,hy+8),(hx+90,hy+32),(hx+20,hy+44),(hx-30,hy+30)],VLL,8.5); s.ell(hx+126+nose*24,hy+4,23,20,PNK,8); [s.line([(hx+84,hy+16+q*6),(hx+128,hy+34+q*10)],4,0,1) for q in(0,1)]
        if mouth=='smile': s.line([(hx+22,hy+24),(hx+50,hy+40),(hx+86,hy+30)],6,1,1)
        elif mouth=='o': s.ell(hx+60,hy+34,14,15,'#5a2a30',7)
        else: s.line([(hx+30,hy+32),(hx+80,hy+28)],6,1,1)
        g=gl9; s.line([(hx-60,hy-34-20*g),(hx+70,hy-40-26*g)],8,0,0); [ (s.ell(hx+q,hy-32-24*g,31,30,'#2a2436',8),s.line([(hx+q-14,hy-40-24*g),(hx+q-4,hy-50-24*g)],6,1,1,c='#a89cc0')) for q in(-14,62)]
        [s.line([(q,-404),(q*1.5,-436-6*(q==0))],6,0,1) for q in(-14,0,14)]
        if ar: hand(ar,1,0)
    s.lw=lw
def hook9(s,x,y,h,a=0,k=1.): 
    with s.at(x,y,a,k): s.line([(0,0),(0,-h)],15,0,0); s.line([(0,0),(0,-h)],8,0,0,c='#c98a4a'); s.line([(0,-h),(4,-h-26),(26,-h-30),(32,-h-10)],9,0,0)

def iris(o,x,y,r): Mk=np.zeros((H,W),np.uint8); cv2.circle(Mk,(int(x*8),int(y*8)),int(max(0,r)*8),255,-1,cv2.LINE_AA,3); return cv2.multiply(o,cv2.merge([Mk]*3),scale=1/255.)
