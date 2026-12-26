"""pik.py: how this house is drawn. Corners instead of curves, one hard shadow, and a light that is on or off.
L: 1 the light is on, 0 it's off. In the dark every colour sinks into one blue, and an edge stays: cold from the window, warm from whatever is in the box"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../bus'))
from show import *
NA='#0C1238';TI='#060818';KALT='#57D3E6';WARM='#FFB04A';AU='#FFD93B'
class Pik(Pic):
    def __init__(s,c,lw=4.2,L=1.,rand=None,r=(6.,4.),tief=.80,ink=None):
        """rand: colour of the edge that's lit, r: from where (the edge is on the other side)"""
        super().__init__(c,lw,(.9,1.3),ink or ('#1A1524' if L>.5 else TI));s.L,s.rand,s.r,s.t=L,rand,r,tief*(1-L)
    def f(s,cl): return mixc(cl,NA,s.t) if isinstance(cl,str) and s.t>0 else cl
    def group(s,parts,shade=(),lw=None,root=None,ink=None,rand=True):
        if s.rand is None or not rand: return super().group([(p,s.f(q)) for p,q in parts],[(q[0],s.f(q[1]))+tuple(q[2:]) for q in shade],lw,root,ink)
        super().group([(p,s.f(q)) for p,q in parts],[(q[0],s.f(q[1]))+tuple(q[2:]) for q in shade],lw,root,ink)
        c=s.c;B=skia.Rect.MakeEmpty();[B.join(p.getBounds()) for p,_ in parts];B=B.makeOutset(3,3);c.saveLayer(B,None);k=skia.Paint(AntiAlias=True,Color=col(s.rand));[c.drawPath(p,k) for p,_ in parts];c.translate(*s.r);k=skia.Paint(AntiAlias=True,Color=col('#000000'),BlendMode=skia.BlendMode.kDstOut);[c.drawPath(p,k) for p,_ in parts];c.restore()
    def fill(s,p,cl,a=1.,hell=False): s.c.drawPath(p,s.pt(cl if hell else s.f(cl),a))
    def line(s,P,w=None,c_=None,taper=(.35,.35),a=1.,sm=True,hell=False): super().line(P,w,(c_ if hell or c_ is None else s.f(c_)),taper,a,sm)
def eck(P,k=0.): return poly(P)
def aug(G,x,y,a,b,sl=0.,px=0.,py=0.,lid=0.,cl=AU,pr=1.,schein=True):
    """an eye that shines in the dark: a slanted almond. sl: how angry"""
    p=blob([(x-a,y+sl*b*.6,0),(x-a*.3,y-b*(1-lid)),(x+a*.6,y-b*(1-lid)*.8),(x+a,y-sl*b*.6,0),(x+a*.3,y+b*.8),(x-a*.5,y+b*.7)])
    if schein: G.fill(ell(x,y,a*2.1,b*2.2),cl,.12,True)
    if lid>=.96: G.line([(x-a,y),(x,y+b*.3),(x+a,y)],4.,cl,(.4,.4),hell=True);return
    G.fill(p,cl,1.,True);G.clip(p,lambda:G.fill(ell(x+px*a*.55,y+py*b*.5,a*.20*pr,b*.62*pr),TI,1.,True))
def krallen(G,w,a,cl,s=1.,n=3,sp=.34,l=46.,ck='#F1EAD8'):
    """a paw with long nails"""
    for i in range(n): g=a+(i-(n-1)/2)*sp;b=polar(w,g,12*s);G.group([(poly([polar(b,g+pi/2,7*s),polar(b,g+.25,l*s*.6),polar(b,g,l*s),polar(b,g-pi/2,7*s)]),ck)],lw=G.lw*.8,rand=False)
    G.group([(ell(*w,17*s,15*s),cl)])
def zaehne(x0,y0,x1,y1,n,h,cl='#F1EAD8',sg=1):
    """a row of them along a line, pointing to the side sg"""
    d=np.array([x1-x0,y1-y0]);l=np.hypot(*d)+1e-6;e=d/l;q=np.array([-e[1],e[0]])*sg;o=[]
    for i in range(n): a=np.array([x0,y0])+d*i/n;b=np.array([x0,y0])+d*(i+1)/n;m=(a+b)/2+q*h*(1. if i%2==0 else .72);o.append((poly([tuple(a),tuple(b),tuple(m)]),cl))
    return o
