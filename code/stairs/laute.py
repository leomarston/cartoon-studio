"""laute.py: what makes a noise in this house. from laute import *; m,p=start(folder, pictures, seed)"""
import sys,os,math;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../pen"))
from foley import *
U="interface-sounds/";Y="sci-fi-sounds/";_m=[None];R=random.Random(66)
def p(*a,**k): _m[0].p(*a,**k)
def start(folder,n,seed=66): m=Mix(folder,n,seed);_m[0]=m;return m
hz=lambda n:440*2**((n-69)/12.)
def ba(n,f,db=-6.): p(U+'pluck_001',f,db,hz(n)/440.,-.05);p(U+'drop_003',f,db-3,hz(n)/738.,0)
def vi(n,f,db=-13.,x=.25): p(U+'drop_003',f,db,hz(n)/738.,x);p(G+'chime-3',f,db-9,hz(n)/467.,x);p(U+'glass_001',f,db-10,hz(n+12)/1917.,x)
def be(f,db=-20.,x=.3): p(F+'tambourine-1',f,db,1.25,x,cut=3)
def wah(f,db,r,l=2.6,x=0.): p(F+'trumpet-1',f,db,r,x,cut=l,frm=R.choice((.12,.35,.62,.9,1.2)),fade=.02,fin=.012,tv=True)
def ton(n,f,l,db=-15.,x=.1): p(F+'trumpet-3',f,db,hz(n)/588.,x,cut=l,fade=.05,fin=.01,tv=True)
def step(f,db=-8.,x=0.,r=1.): p(I+'footstep_wood_00%d'%R.randrange(5),f,db,r*R.uniform(.95,1.05),x);p(I+'impactWood_light_00%d'%R.randrange(5),f,db-7,1.1*r,x)
def hui(f,db=-9.,r=1.1,x=0.): p(G+'whoosh-4',f,db,r,x)
def neon(f,db=-12.): p(G+'hiss-1',f,db,.9,0,cut=16,fade=.25)
def pof(f,db=-4.,x=0.,r=1.): p(G+'pop-3',f,db,1.2*r,x);p(G+'pop-1',f,db-5,1.5*r,x)
def knips(f,db=0.,x=0.): p(G+'scissors-1',f-1,db-3,1.5,x,cut=6);p(I+'impactPlate_light_002',f,db-2,2.3,x);p(U+'switch_003',f,db-2,1.1,x)
def lauf(a,b,n,db=-14.,r=1.,fi=.05,fo=.08,x=0.):
    """something that runs on and on. r may be a pair: it goes from here to there"""
    f=a;L=112
    while f<b-1:
        q=r if not isinstance(r,tuple) else r[0]+(r[1]-r[0])*(f-a)/max(1,b-a);s=L/q if not isinstance(r,tuple) else min(L/q,26);l=min(b-f+4,s);p(n,f,db,q,x,cut=l,fade=.12 if f+l<b else fo,fin=.12 if f>a else fi,frm=R.uniform(0,.5),bed=True);f+=s-4
def quietsch(f,db=-8.,r=1.,x=0.,n=2,cut=None): p(F+'tire_skid-%d'%n,f,db,r,x,cut=cut,fade=.08)
def krach(f,db=0.,x=0.,r=1.): p(I+'impactMetal_heavy_00%d'%R.randrange(5),f,db-3,.8*r,x);p(I+'impactPlate_heavy_00%d'%R.randrange(5),f,db-3,.8*r,x);p(I+'impactSoft_heavy_001',f,db,.9*r,x);p(G+'ground_slam-2',f,db-2,r,x);p(G+'drum-5',f,db-2,.9*r,x)
def an(f,db=0.): p(U+'switch_003',f,db-1,.8);p(G+'lever-2',f,db,.7);p(I+'impactMetal_light_002',f,db-8,.8);p(G+'ding-1',f+1,db-22,.6);lauf(f,f+26,F+'fridge-1',-30,1.6,fi=.02,fo=.6)
def aus(f,db=0.): p(U+'switch_003',f,db,.55);p(G+'lever-1',f,db,.5);p(I+'impactPlate_heavy_001',f,db-6,.5);p(Y+'lowFrequency_explosion_000',f,db-9,1.,0,cut=26,fade=.5);p(I+'impactBell_heavy_000',f,db-15,.4)
def tick(a,b,st=12.,db=-15.):
    f=a;i=0
    while f<b: p(G+'clock_tick-1',f,db,1.05 if i%2==0 else .88,.3);f+=st(f) if callable(st) else st;i+=1
def schritt(f,db=-8.,x=0.,r=1.): p(I+'footstep_concrete_00%d'%R.randrange(5),f,db,1.05*r*R.uniform(.95,1.05),x);p(I+'footstep_wood_00%d'%R.randrange(5),f,db-6,.8*r,x)
def plumps(f,db=0.,x=0.,r=1.): p(I+'impactSoft_heavy_00%d'%R.randrange(5),f,db,r,x);p(I+'impactPlank_medium_00%d'%R.randrange(5),f,db-5,.9*r,x)
def rad(a,b,db=-10.,x=0.,st=5.): [p(Q+'creak2',f,db,1.5+.12*math.sin(f),x,cut=4) for f in np.arange(a,b,st)]
def knurr(f,db=-5.,r=.6,x=0.,l=None): p(G+'roar-%d'%R.choice((2,3)),f,db,r,x,cut=l,fade=.3)
def auge(f,n,x=0.): p(U+'drop_002',f,-7,.55,x);p(I+'impactBell_heavy_00%d'%(int(f)%5),f,-15,.7,x);ba(n,f,-5)
def kralle(f,db=-10.,x=0.): p(Q+'knifeSlice',f,db,.8,x);p(Q+'drawKnife2',f,db-3,.7,x)
def motor(a,b,db=-20.,r=.8,fi=.2,fo=.3): lauf(a,b,F+'generator-1',db,r,fi=fi,fo=fo);lauf(a,b,Y+'spaceEngineLow_002',db-7,(r*.9 if not isinstance(r,tuple) else r[0]*.9),fi=fi,fo=fo)
def hupe(f,db=-4.,r=1.,x=0.,l=None): p(G+'car_horn-1',f,db,r,x,cut=l,fade=.05);p(G+'car_horn-1',f,db-3,r*1.26,x,cut=l,fade=.05)
def spitz(f,db=-14.,x=0.): p(I+'footstep_concrete_00%d'%R.randrange(5),f,db,1.5*R.uniform(.95,1.05),x,cut=4);p(Q+'creak2',f-1,db-6,1.7*R.uniform(.9,1.1),x,cut=5)
def tuer_(f,db=-4.,x=0.,auf=True): p(Q+('doorOpen_1' if auf else 'doorClose_2'),f,db,.75,x);p(I+'impactMetal_medium_00%d'%R.randrange(5),f+(0 if auf else 1),db-4,.6,x);p(Q+'metalLatch',f,db-6,.8,x)
def trab(a,b,st,db=-12.,x=0.,r=.5):
    f=a
    while f<b: p(I+'footstep_wood_00%d'%R.randrange(5),f,db+R.uniform(-3,1),r*R.uniform(.85,1.2),x+R.uniform(-.2,.2));f+=st*R.uniform(.8,1.2)
def welle(f,db=-14.,r=.8,x=0.,n=1): p(G+'ocean_wave-%d'%n,f,db,r,x,fin=.4,fade=.6)
def klirr(f,db=-8.,x=0.): p(Q+'handleCoins2',f,db,1.3,x);p(I+'impactMetal_light_00%d'%R.randrange(5),f,db-6,2.2,x)
