"""what every part of THE ECHO needs"""
import sys; sys.path[:0]=['/home/claude/show/echo','/home/claude/show/five','/home/claude/show/next']
from ec_cast import *
from ec_cast import _pc
import ec_cast
from w0 import rt
im=ec_cast.im; im3=ec_cast.im3; kb=ec_cast.kb; s0.kb=kb; s0.im3=im3
gyh=lambda x:1180. if x<1700 else 1180+((x-1700)/1500.)**2*620                # the hill at home
SK=dict(d='sky1',s='sky2',e='sky3',n='sky4'); SX_=dict(d='',s='s',e='e',n='n')
HORN=dict(p=.20,ox=700,oy=90,sc=.42)                                           # the mountain over there, behind the hill
def ledge(c,H9=HORN,dx=0,dy=0): return c.p(H9['ox']+(970+dx)*H9['sc'],H9['oy']+(545+dy)*H9['sc'],H9['p'])
def out9(c,t='d',home=1,H9=HORN):
    """the hill, the valley, the mountain"""
    G=c.bg(SK[t],.05,-160,-120,1.2); q=SX_[t]; c.cut(G,'far1'+q,.13,120,360,.62); c.cut(G,'horn'+q,H9['p'],H9['ox'],H9['oy'],H9['sc']); c.cut(G,'vale'+q,.32,-300,470,.62); home and c.cut(G,'home'+('n' if t=='n' else ''),1.,0,0,1.); return G
def crt(c,t='d'):
    """up there. the valley is on the left, a long way down"""
    q=SX_[t]; G=c.bg(SK[t],.05,-160,-120,1.2); c.cut(G,'far1'+q,.12,-260,430,.80); c.cut(G,'vale'+q,.26,-700,690,.60); c.cut(G,'court'+q,1.,0,0,1.); return G
def frm9(c,t): return out9(c,t)
def sheet9(c,fn): return c.L(fn)
def scr(fn): return fn
def tostep(q,n): return int(q//n)*n
def tw(i): return i//2*2
def pt(c,X,Y): return c.p(X,Y)
def mouth9(M_,m,dx=170,dy=250):
    """where a noise leaves him"""
    h=m['head']; f_=h['v']=='f'; x,y=(dx,dy) if not f_ else (0,246); x,y=rt(x*h['sx'],y*h['sy'],h['r']); return M_.w(h['x']+x,h['y']+y)
def big9(M_,m,o=70,r=-14,**k):
    """he calls"""
    return P(m,head=dict(r=r),mouth='sleep' if 0 else 'shut',open=o,eyes=ey(0,0,.98),x=dict(jaw=.3,**k))
def flight(c,i,a,b,X0,Y0,k0,H9=HORN,h=260,p=1.5,end=None,k1=.07):
    """a..b: over to the mountain. where it is and how big, on the screen"""
    t=S((i-a)/float(b-a))**p if 0 else max(0,min(1,(i-a)/float(b-a))); t=1-(1-t)**p; x0,y0=c.p(X0,Y0); x1,y1=end or ledge(c,H9); x,y=arcp(t,(x0,y0),(x1,y1),h*(c.z)); return x,y,(k0*c.z)*(1-t)**1.6+k1*c.z*(1-(1-t)**1.6),t
def wlk(mk,i,per=22,A=70,l=40,m=None,r=0): f_,dy=_pc.wk(i,per,A,l); return mk(dy,r),f_,m
def shg(s,x,y,rx,ry=22,a=70): s.flat([(x+math.cos(q)*rx,y+math.sin(q)*ry) for q in np.linspace(0,6.283,25)[:-1]],'#2f4a3c',a)
def table9(s,X,Y,i,egg=1,lit=1,spoon_=None,cupx=None,cups=1,opened=0,boil=1.):
    """garden table: the stove, the egg cup"""
    tbl9(s,X,Y,1.15); stov(s,X-60,Y-246,.72,i,egg,boil=boil*lit); cups and (egg9(s,X+76,Y-248,.55,1,top=not opened) if cups==2 else s.shape([(X+76-30,Y-300),(X+76-26,Y-276),(X+64,Y-264),(X+56,Y-248),(X+96,Y-248),(X+88,Y-264),(X+76+26,Y-276),(X+76+30,Y-300)],'#5f9fd8',6))
def spn(s,x,y,a=0,k=1.):
    with s.at(x,y,a,k): s.line([(0,0),(0,-92)],13,0,0); s.line([(0,0),(0,-92)],5.5,0,0,c='#d8dfe4'); s.ell(0,-112,19,25,'#d8dfe4',7)
def L9(c,*F): return [c.L(f) for f in F]
