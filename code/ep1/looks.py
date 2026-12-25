"""New places for the camera inside shots that exist: the same frames, the same beats, seen from somewhere else. One function a setup, named after its shot. By B."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from stage import *
from vrumm2 import vac
def ez_(t,a,b): return ez('io',(t-a)/float(b-a))
def mix2(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
# ------------------------------------------------------------------ the chase, by day
def c4_under(t):
    """t: 0..30. From the floor behind him. It has recognised him. A smile helps sometimes; the ears try it too. Then the jaw comes down"""
    import chase as CH
    z=1+.0022*t;cam=Cam((1830,60,-2400),(1240,800-1.5*t,-560),1000*z,-6);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,rug=False,left=-1500.);op=KF(t,[(0,0.),(24,.0),(28,.95,'in'),(40,1.)]);dn=KF(t,[(0,0.),(22,0.),(24,-.3,'out'),(28,1.,'in'),(40,1.)]);v=ez_(t,9,16)
    BX,BZ=1010.,-1240.;b_=cam.p(BX+40,215,BZ);blot(c,cam,BX-20,BZ,330,120)
    hx,hy=735+6*sin(t*.3)+50*max(0,dn),470-14*v+50*dn+5*sin(t*.2);k=.86+.12*max(0,dn)
    hose(c,[(b_[0]-6,b_[1]+16),(b_[0]+44,b_[1]-60),(b_[0]+70,b_[1]-150),(hx-90,hy+280),(hx-10,hy+120)],[126,130,150,220,300])
    with stand(c,cam,BX,BZ,k=.35): vac(c,0,0,1.75,4.6,1,nohead=True,bag=1.15+.05*sin(t*.5),pole=-.2,plug=False,tail=[(-380,-470),(-520,-440),(-700,-460),(-1500,-380)])
    monster_under(c,hx,hy,k,t,op=op,lid=(.02+.32*v,.02+.32*v),la=(.30*v-.05,-.30*v+.05),look=((.50,.12),(.42,.12)),pup=.42+.40*v,snarl=v,rot=-.05+.04*dn,w=5.6)
    sm=.16*max(0,sin((t-7)*.95))*(7<=t<13);j=2.2*sin(t*2.1)*(t>14)
    CH.fback(c,1395+j,1236,2.35,5.6,0,cook=True,still=-.12+sm*1.4-.30*(t>=24))
    lens(c,fr,WARM,.62);return fr.arr()
SHOTS=[('c4_under',30)]
