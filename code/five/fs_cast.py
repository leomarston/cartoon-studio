"""FIVE O'CLOCK SHADOW: him, flat"""
import sys; sys.path[:0]=['/home/claude/show/five','/home/claude/show/next']
from nx_cast import *
import nx_cast,pl_cast,hr_cast,wm_cast,mp_cast,s0,h0,td_cast,act,pa_cast as _pc,cast as _cast
FSP='/home/claude/show/five/'; _kb6=nx_cast.kb
def kb(k):
    n='fs:'+k
    if n in td_cast._b: return n
    if os.path.exists(FSP+f'bg_{k}.png'): a=cv2.imread(FSP+f'bg_{k}.png',-1); td_cast._b[n]=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA if a.shape[2]==4 else cv2.COLOR_BGR2RGB); return n
    return _kb6(k)
s0.kb=kb; im=lambda k:tb(kb(k)); im3=lambda k:tb(kb(k))[:,:,:3]; s0.im3=im3; h0.im=im; h0.kb=kb; mp_cast.kb=kb; mp_cast.im=im; hr_cast.kb=kb; pl_cast.kb=kb; pl_cast.im=im; pl_cast.im3=im3; nx_cast.kb=kb; nx_cast.im=im; nx_cast.im3=im3
SHC=(104,82,158)                                                             # what colour a shadow is at five
def shad(fn,M_=None,a=.62,c=SHC,soft=0,clip=None,mul=True):
    """a layer for pic: fn is drawn on a sheet of its own, and only its outline is used. M_: 2x3, from that sheet to the picture"""
    def f(G):
        s=Sheet(); s.lw=.85; fn(s); s.c=None; al=np.ascontiguousarray(s.a[:,:,3])
        if M_ is not None: al=cv2.warpAffine(al,np.float32(M_),(W,H),flags=cv2.INTER_AREA if abs(M_[0][0])<.7 else cv2.INTER_LINEAR)
        if clip is not None: al=cv2.multiply(al,clip(al) if callable(clip) else clip,scale=1/255.)
        if soft: al=cv2.blur(al,(soft,soft))
        r=cv2.boundingRect((al>2).astype(np.uint8)); x,y,w,h=r
        if w<2 or h<2: return G
        q=al[y:y+h,x:x+w].astype(np.uint16); d=G[y:y+h,x:x+w]; o=G.copy(); k=[(256-((q*int(a*256*(1-cc/255.)))>>8))[...,None] for cc in c] if 0 else np.stack([256-((q*int(a*(255-cc)))//255) for cc in c],-1); o[y:y+h,x:x+w]=((d.astype(np.uint16)*k)>>8).astype(np.uint8); return o
    return g_(f)
from t0 import g as g_
def aff(c,x,y,kx=1.,ky=1.,shx=0.,shy=0.,ox=960.,oy=1000.,p=1.):
    """the sheet stands with (ox,oy) on (x,y) in the world. kx,ky: size; shx: leans by so much per height; shy: climbs by so much per width"""
    A=np.array([[kx,-shx,x-kx*ox+shx*oy],[shy,ky,y-shy*ox-ky*oy],[0,0,1.]]); C9=np.vstack([c.m(p),[0,0,1.]]); return (C9@A)[:2]
if __name__=='__main__':
    from ng0 import *
    c=C(1500,900,.9); G=c.bg('skya',.1); c.cut(G,'yard',1.,0,0,1.); M9=Mo(960,1000,.8,0,1); m=pose(P(MH,eyes=ey(.8,0,.2),x=dict(m='smile',cheek=.4)),M9.h(760,440,-120,'open',-1,1,60),M9.h(1200,520,-40,'open',1,1,60))
    F_=lambda s:mm(s,960,1000,.8,1,m,FT,0); X,Y=1500,1240
    G=pic(G,shad(F_,aff(c,X+30,Y,.62*.9,-.30,1.1)),shad(F_,aff(c,2050,1040,1.1,1.1))).a[:,:,:3]
    def A_(s): mm(s,X,Y,.5,1,m,FT,0)
    cv2.imwrite('/tmp/b.jpg',cv2.cvtColor(pic(G,c.L(A_)).a[:,:,:3],cv2.COLOR_RGB2BGR))
