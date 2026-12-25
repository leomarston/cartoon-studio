"""6:05, by B. The same look out of the same mouth as at 1:07. Only that this time he looks round and laughs. python3 again.py 0,10,20"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from dawn import *
import chase as K
from chase import mouthrun,fback
def pair(c,x,y,s,w,t,up,lk):
    a=t*1.35;q=sin(a);AR=lambda sg:((sg*(136+6*sin(t*1.1+sg)),-120+18*sin(a+sg)),sg*-.5)
    # the little one: rides up there and looks at us the whole time
    wv=26*sin(t*1.25)
    ride=lambda yy: mote(c,x-4*s,y-(up+yy)*s,s*1.04,w,1,seed=2,eye=(.08,.08) if (t//12)%3==1 else (1.12,1.12),look=(0.,.10),hN=(-40,-78-6*q) if t<12 or t>=34 else (-42+wv*.5,-96),hF=(40,-80+6*q),tuft=(.1+.25*sin(t*1.9),-.4,1.2),fN=(-16,2),fF=(16,2),lean=.05*q)
    if lk<.5: ride(196);fback(c,x,y,s,w,t,up,seed=(t//3)%4,cook=False,capp=False,broken=True,arms=AR)
    else:
        kk=.5+.5*sin(t*2.7);b=dict(turn=0.,nod=.12,stance=0.,up=up,mouth='laugh',m=.95+.12*sin(t*1.1),eye=(1.05,1.05) if t<17 or t>=26 else (.05,.05),look=(0.,.05),fN=(-34,-6-46*max(0,q),-.2),fF=(36,-6-46*max(0,-q),.2),hN=(-134,-120+16*sin(a),'open',0.),hF=(134,-120-16*sin(a),'open',0.),eN=-.6,eF=.6,sy=1+.05*sin(t*2.7),btn=0,hide='ce',thread=t*.5)
        ride(196);hero(c,x,y,s,w,1,(1.15+.22*sin(t*1.7),-.35+.4*sin(t*1.7+1),EL),**b)
def r1(t):
    """he looks round, and laughs. And from up there somebody waves"""
    g=lambda c:nvig(c,.55)
    return dw(mouthrun(t,Z_=NIGHT,who=pair,floor=('#CFC7DB','#DDD6E6','#C2B9D2','#DDD6E6'),lk=[(0,0.),(11,0.),(14,1.,'out'),(33,1.),(36,0.,'in'),(60,0.)],out=g,layer=nlayer))
SHOTS=[('r1',46)]
if __name__=='__main__':
    F=[]
    for t in ([int(z) for z in sys.argv[1].split(',')] if len(sys.argv)>1 else range(0,46,6)): F.append(np.ascontiguousarray(r1(t)))
    sheet(F,'/home/claude/render/r1.jpg',2,960)
