"""python3 voll_sound.py <folder with the sounds> <silent film> <film with sound>
Everybody has an instrument. When their tickets are punched one after the other, it's a tune. The smallest has the music box, and at the end it has the whole tune for itself"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../pen'))
from foley import *
U='interface-sounds/';Y='sci-fi-sounds/';N=1718;m=Mix(sys.argv[1],N,55);p=m.p;R=m.R
S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14=0,124,246,410,470,610,738,788,910,1002,1142,1272,1400,1504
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
def wagen(a,b,db=-15.,r=1.,**k): lauf(a,b,Y+'spaceEngineLow_001',db,r,**k);lauf(a,b,G+'airplane-1',db-7,(r if not isinstance(r,tuple) else r[0])*.95,**k)
def quietsch(f,db=-8.,r=1.,x=0.,n=2,cut=None): p(F+'tire_skid-%d'%n,f,db,r,x,cut=cut,fade=.08)
def krach(f,db=0.,x=0.,r=1.): p(I+'impactMetal_heavy_00%d'%R.randrange(5),f,db-3,.8*r,x);p(I+'impactPlate_heavy_00%d'%R.randrange(5),f,db-3,.8*r,x);p(I+'impactSoft_heavy_001',f,db,.9*r,x);p(G+'ground_slam-2',f,db-2,r,x);p(G+'drum-5',f,db-2,.9*r,x)
def plopp(f,db=-5.,x=0.,r=1.): p(G+'pop-2',f,db,r,x);p(U+'drop_002',f+1,db-4,1.1*r,x)
def quatsch(f,db=-6.,r=1.,x=0.): p(G+'squish-%d'%R.randrange(1,6),f,db,r,x)
def federn(f,db=-10.,r=1.): p(G+'spring-5',f,db,r,0);p(Q+'creak2',f+1,db+1,.7*r,0,cut=9)
def bum(f,db=0.,x=0.,r=1.): p(I+'impactSoft_heavy_00%d'%R.randrange(5),f,db,r,x);p(G+'drum-5',f,db-3,.9*r,x);p(I+'impactPlank_medium_00%d'%R.randrange(5),f,db-6,.9*r,x)
def schlendern(a,b,db=-6.,st=6.,o=0,t0=0,be_=True):
    """a bass that has all morning"""
    L=(36,43,40,43, 41,48,45,48, 43,38,41,47, 36,43,40,47);f=a;i=t0
    while f<b-2:
        if i%2==0: ba(L[(i//2)%16]+o,f,db)
        elif be_: be(f,db-14)
        if i%4==2: p(G+'clap-1',f,db-18,1.3,.2)
        f+=st;i+=1
# 1  a morning. everybody has his own note
lauf(S1,S3,F+'traffic-2',-31,1.1);p(G+'bird-5',S1+6,-17,1.,-.5);p(G+'bird-3',S1+52,-18,1.,.5);schlendern(S1+2,S2-4,-7)
for f in(4,17,30,43): p(Q+'cloth4',S1+f,-15,1.6,.4);p(U+'drop_003',S1+f+3,-15,1.5,.4)          # the balloon hops
for f in(8,56): p(F+'drip-1',S1+f,-14,1.2,.2);p(G+'bubbles-3',S1+f+6,-13,1.1,.2)
ton(55,S1+26,7,-15,-.3);ton(52,S1+36,9,-16,-.3);ton(55,S1+54,7,-15,-.3)                       # that long neck
for i,(n,f) in enumerate(((72,14),(76,26),(79,38),(77,62),(76,74),(74,86),(72,98))): vi(n,S1+f,-13)
wagen(S1+92,S2+40,-16,(.7,.8),fi=1.);p(G+'leaves-2',S1+108,-14,1.1)
# 2  it comes, it groans
for f in(4,14,25,34): federn(S2+f,-9,.7)
quietsch(S2+27,-9,.8,-.3,3);p(G+'hiss-1',S2+40,-5,.85,0,cut=20,fade=.4);federn(S2+42,-6,.55);p(I+'impactPlate_medium_002',S2+41,-8,.6)
p(Q+'doorOpen_2',S2+49,-5,.9);quatsch(S2+53,-4,.7);p(G+'squish-3',S2+55,-5,.6);p(Q+'creak1',S2+54,-11,1.6,0,cut=8)
plopp(S2+60,1,0,.8);p(G+'spring-3',S2+60,-6,1.);hui(S2+60,-4,1.2);p(I+'impactSoft_medium_001',S2+69,-3,1.);step(S2+70,-4);p(Q+'cloth3',S2+78,-9,1.);p(I+'impactSoft_medium_002',S2+82,-10,1.5)
ba(43,S2+92,-6);ba(43,S2+104,-6);p(U+'tick_002',S2+104,-13,.9);ba(42,S2+117,-6);wah(S2+118,-13,.7,5);wah(S2+133-.0,-60,.6,5) if 0 else None
# 3  there's always room for one more. every push a tone higher
TAKT=[0,30,54,74,90];L_=(30,24,20,16,14)
for j in range(5):
    sf=30./L_[j];st=S3+TAKT[j]+12/sf;n=(36,38,40,41,43)[j]
    for k in range(4): step(st-9/sf+k*2.4/sf,-6,-.3+.06*k,1.1)
    bum(st,-1,0,1.+.06*j);quatsch(st+.5,-3,.8+.08*j);p(G+'squish-3',st+1,-4,.7+.08*j);federn(st+1,-8,.6+.05*j);wah(st,-8,.8+.08*j,4);ba(n,st,-1);ba(n+12,st,-6)
    p(I+'impactGlass_light_00%d'%j,st+2,-15,1.2,-.4);j<4 and p(Q+'cloth%d'%(1+j),st+8/sf,-13,1.2)
p(F+'drip-1',S3+54+12/1.5+2,-8,1.);p(G+'bubbles-3',S3+54+11,-7,1.)
p(Q+'cloth2',S3+108,-8,1.);step(S3+112,-7);step(S3+118,-7)
for i in range(5): quatsch(S3+122+i*4,-7+i,.9+.07*i)
p(Q+'doorClose_1',S3+130,-6,1.);p(I+'impactPlate_medium_001',S3+136,-2,.9);p(F+'duck-1',S3+137,-6,.8,0);[p(Q+'creak2',S3+139+i*3,-14,1.7,0,cut=3) for i in range(4)];plopp(S3+151,0,0,1.5);p(U+'drop_003',S3+151,-3,1.8)
# 4  it drives
wagen(S4-10,S5,-11,.7);schlendern(S4,S4+60,-3,4.75)
for k in range(4): federn(S4+k*19,-4,.65+.03*(k%2));p(I+'impactSoft_heavy_002',S4+k*19,-6,.7);p(I+'impactPlate_light_00%d'%(k%4),S4+k*19+2,-15,1.2,.3)
# 5  the tune
wagen(S5,S7+12,-21,.75);p(G+'pop-5',S5+20,-12,1.2);p(U+'tick_002',S5+24,-14,1.);hui(S5+34,-6,1.3);p(G+'spring-3',S5+35,-9,1.3);[p(Q+'cloth4',S5+38+i*2.4,-16,1.3+.05*i,-.5+.12*i) for i in range(9)]
LO=(('bass',62,-.6),('glas',68,-.5),('wolke',74,-.4),('hals',80,-.2),('oma',86,0.),('berg',92,.0),('kasten',98,.3),('kakt',104,.5),('kind',110,.6))
for (w,a,x),n in zip(LO,(48,76,67,60,79,43,48,81,84)):
    knips(S5+a,-3,x);hui(S5+a-3,-15,1.6,x)
    if w=='bass': ba(n,S5+a,0);ba(n-12,S5+a,-3)
    elif w=='glas': p(F+'drip-1',S5+a,-3,1.);vi(n,S5+a,-9,x)
    elif w=='wolke': p(U+'pluck_001',S5+a,0,hz(n)/440.,x)
    elif w=='hals': ton(n,S5+a,6,-8,x)
    elif w=='oma': p(I+'impactGlass_light_000',S5+a,-6,1.3,x);vi(n,S5+a,-9,x)
    elif w=='berg': ton(n,S5+a,7,-5,x);p(G+'drum-5',S5+a,-5,1.)
    elif w=='kasten': ton(n,S5+a,6,-6,x);p(I+'impactSoft_heavy_001',S5+a,-8,1.)
    elif w=='kakt': p(U+'pluck_001',S5+a,-3,hz(n)/440.,x)
    else: vi(n,S5+a,-3,x);p(F+'tambourine-1',S5+a,-9,1.2,x,cut=6)
    be(S5+a+3,-16)
schlendern(S5+2,S5+60,-8);ba(36,S5+116,-3);ba(43,S5+122,-5);vi(84,S5+116,-9);hui(S5+118,-10,1.)
# 6  down there
for f,db in((17,0),(33,0)): bum(S6+f,db-1,-.3 if f<20 else .3,.65);p(I+'footstep_wood_001',S6+f,-4,.5);p(U+'drop_003',S6+f+1,-11,1.7);p(I+'impactWood_light_002',S6+f+5,-14,2.)
for i,(n,f) in enumerate(((84,4),(88,10),(91,24),(88,40),(86,47),(84,54))): vi(n,S6+f,-12,0)
for i in range(4): p(G+'clock_tick-1',S6+38+i*5,-11,1.3 if i%2 else 1.1,.1)
p(Q+'cloth4',S6+58,-14,1.5);vi(91,S6+64,-13);[p(I+'impactSoft_medium_001',S6+f,-13,2.,.2) for f in(67,71)];quatsch(S6+76,-9,1.2);[p(U+'drop_003',S6+80+i*2.6,-13+.5*i,.9+.12*i,.1) for i in range(8)]
p(U+'switch_003',S6+101,-4,1.2);p(G+'bell-3',S6+101,-1,1.1,.1);p(G+'ding-1',S6+101,-7,1.,.1);p(Q+'cloth4',S6+109,-13,1.6);vi(96,S6+113,-13)
# 7  that's his job
wagen(S7,S7+13,-15,.8);p(G+'bell-3',S7+3,-5,1.1,.4);p(G+'pop-5',S7+7,-13,.8);p(I+'impactWood_heavy_001',S7+13,-1,.7);p(F+'tire_skid-4',S7+13,-1,1.,0,cut=30,fade=.3);p(F+'tire_skid-3',S7+25,-4,.85,.2);federn(S7+15,-5,.5);federn(S7+41,-7,.6);[p(I+'impactPlate_light_00%d'%(i%4),S7+26+i*3,-15,1.1,.3) for i in range(5)]
# 8  slowly now
bum(S8+3,-3,.3,.8);[quatsch(S8+1+i*2,-5,.7+.05*i,.1*i) for i in range(5)];p(Q+'creak1',S8+4,-5,.7,0,cut=18);p(F+'gasp-3',S8+22,-60,1.) if 0 else None
for i in range(12): p(U+'pluck_001',S8+22+i*3.5,-13+.5*i,hz(48+i)/440.,-.2);i%2==0 and p(G+'drumroll-1',S8+22+i*3.5,-30+i,1.,0,cut=7,fade=.05,fin=.03)
for i,f in enumerate((34,38,42)): p(G+'whoosh-4',S8+f,-12,1.5);vi((72,75,78)[i],S8+f+3,-8)
p(G+'heartbeat-1',S8+48,-6,1.);p(Q+'creak2',S8+63,-7,2.2,.2,cut=5);[p(Q+'creak2',S8+66+i*4,-13,2.3+.08*i,.2,cut=4) for i in range(4)]
for i,n in enumerate((60,64,67)): vi(n+12,S8+85+i*1.6,-10)
p(G+'breath-1',S8+92,-3,1.,-.3,cut=14,fade=.2);p(G+'breath-2',S8+92,-3,.7,.3,cut=14,fade=.2);p(G+'breath-1',S8+93,-6,.55,0,cut=12,fade=.2)
p(G+'gunshot-2',S8+104,-1,1.2,0) if 0 else p(G+'pop-1',S8+104,5,.7);p(I+'impactPunch_heavy_002',S8+104,2,.9);p(Y+'explosionCrunch_000',S8+104,-7,1.3);p(G+'drum-5',S8+104,2,.8);p(F+'trumpet-1',S8+104,-6,1.2,-.2,cut=12,fade=.08,tv=True);p(F+'trumpet-1',S8+105,-7,.8,.2,cut=12,fade=.08,frm=.4,tv=True);[p(G+'spring-%d'%(1+i%5),S8+106+i*3,-10,1.+.12*i,-.5+.2*i) for i in range(5)]
# 9  out
p(I+'impactPlate_heavy_002',S9+6,-1,.8);p(Q+'doorOpen_1',S9+6,-3,.8);federn(S9+4,-5,.5)
LAND=(('kind',8,.7),('oma',10,.4),('glas',13,.5),('kakt',16,.8),('bass',19,-.8),('kasten',22,-.5),('wolke',25,-.6),('hals',28,-.3),('berg',32,-.5),('krake',37,.3),('nob',41,0),('sch',46,0))
for i,(w,a,x) in enumerate(LAND):
    plopp(S9+a,-1,x*.4,.8+.05*i);hui(S9+a+1,-9,1.+.06*i,x);bum(S9+a+14,(-5 if w in('kind','oma','nob') else -1),x,1.2-.04*i);ba((48,47,45,43,41,40,38,36,33,36,38,31)[i],S9+a+14,-6)
p(F+'drip-1',S9+29,-4,1.,.5);p(G+'splash-2',S9+27,-10,1.3,.5);p(U+'pluck_001',S9+33,-1,.5,-.8);p(U+'pluck_001',S9+35,-4,.67,-.8);ton(43,S9+46,9,-7,-.5);wah(S9+61,-6,.7,8);p(I+'impactMetal_light_002',S9+52,-9,1.5,.3)
p(U+'drop_003',S9+76,-9,1.2,.2);[p(I+'impactSoft_medium_001',S9+76+f,-12-i*2,1.4,.2) for i,f in enumerate((0,9,14))];lauf(S9+60,S14,F+'traffic-2',-31,1.1,fi=1.)
plopp(S9+41+14+35,-6,0,1.3);p(U+'drop_003',S9+41+14+36,-9,1.4)
# 10  quiet
[p(I+'impactMetal_light_001',S10+f,-19,1.6,.3) for f in(6,)];p(G+'bird-5',S10+10,-18,1.,-.5)
for i in range(16): f=S10+8+i*4.75*1.;x=-.5+.05*i;p(I+'impactWood_light_00%d'%(i%5),f,-15 if f<S10+36 else -8,2.1,x);p(I+'footstep_wood_00%d'%(i%5),f,-18 if f<S10+36 else -12,1.9,x)
for i in range(4): f=S10+84+i*4.75;p(I+'impactWood_light_00%d'%(i%5),f,-9,2.1,.1);p(I+'footstep_wood_00%d'%(i%5),f,-13,1.9,.1)
for i,(n,f) in enumerate(((84,38),(88,47),(91,57),(96,66),(91,76),(88,85),(84,95))): vi(n,S10+f,-12,0)
hui(S10+102,-7,1.);[quatsch(S10+102+i*2,-9,.8+.1*i,-.6+.2*i) for i in range(6)];[bum(S10+112+i*1.3,-10,-.6+.24*i,1.2) for i in range(5)];ton(48,S10+116,10,-9);ton(55,S10+116,10,-12,-.2);p(Q+'cloth2',S10+120,-10,1.)
z11=lambda t:S11+float(np.interp(t,(0,50,72,92,114,128,150),(0,50,66,78,98,110,130)))
# 11  is this it?
for i in range(3): p(I+'impactWood_light_00%d'%i,z11(1+i*4.6),-9,2.1)
p(G+'heartbeat-1',z11(16),-16,1.);ba(43,z11(34),-8);vi(88,z11(36),-13);p(Q+'cloth4',z11(50),-14,1.5)
for i in range(5): p(G+'clock_tick-1',z11(54+i*5),-9,1.3 if i%2 else 1.1)
ba(43,z11(80),-8);vi(88,z11(80),-13)
for i in range(4): p(Q+'cloth4',z11(94+i*5),-14,1.7,.2*(-1)**i);p(U+'drop_003',z11(95+i*5),-10,1.1 if i%2 else 1.3)
p(Q+'cloth3',z11(114),-12,1.5);vi(91,z11(116),-10);vi(96,z11(119),-10);[p(I+'impactWood_light_00%d'%(i%5),z11(131+i*4.6),-9-2*i,2.1) for i in range(4)]
# 12  and it's gone
p(Q+'doorClose_1',S12+8,-4,1.);p(I+'impactPlate_medium_001',S12+13,-2,.9);p(G+'hiss-1',S12+16,-8,1.,0,cut=10,fade=.3);wagen(S12+18,S12+62,-9,(.9,1.5),fi=.2,fo=.7);p(G+'whoosh-4',S12+42,-6,.7,.6);p(G+'leaves-2',S12+50,-13,1.,.3)
p(U+'tick_002',S12+81,-9,.9);ba(36,S12+72,-5);p(F+'cricket-1',S12+76,-60,1.) if 0 else None
for r_,x,d in((1.25,-.4,-5),(.9,.4,-6),(.62,0,-5)): p(F+'trumpet-1',S12+91,d,r_,x,cut=30,fade=.3,tv=True)
p(G+'car_horn-1',S12+91,-10,.8);p(U+'pluck_001',S12+91,-2,.3,-.6);bum(S12+91,0);p(G+'spring-4',S12+92,-8,1.);p(F+'duck-1',S12+93,-9,1.2,.4);p(F+'drip-1',S12+95,-5,.9,.3)
# 13  but they had tickets
[ba(n,S13+f,-6) for n,f in((38,6),(41,14),(44,22))];[p(Q+'cloth%d'%(1+i%4),S13+17+i*1.5,-13,1.3,-.6+.12*i) for i in range(10)];ton(38,S13+16,14,-10);ton(44,S13+16,14,-13,-.2);wah(S13+32,-10,1.3,10);p(U+'drop_003',S13+36,-14,1.6);p(U+'drop_003',S13+41,-14,1.5)
hui(S13+46,-3,1.2);p(G+'spring-3',S13+46,-8,1.4)
f=S13+46;i=0
while f<S14-1: ba((41,48,45,48,46,53,50,48)[i%8],f,-2 if i%2==0 else -5);i%2==1 and be(f,-14);p(I+'footstep_concrete_00%d'%(i%5),f,-8,1.2,.3);p(I+'footstep_concrete_00%d'%((i+2)%5),f+1.4,-11,.8,-.3);i%4==0 and p(G+'drum-5',f,-6,1.1,-.4);i%4==2 and p(G+'drum-3',f,-7,1.3);quatsch(f+2,-16,1.3,-.4) if i%3==0 else None;f+=4.3;i+=1
ton(65,S13+50,6,-9,-.3);ton(69,S13+58,6,-9,-.3);ton(72,S13+67,12,-9,-.3);p(G+'laugh-2',S13+60,-14,1.4,.2,cut=22,fade=.3)
# 14  breakfast. the whole tune
lauf(S14,S14+96,Y+'spaceEngineLow_001',-24,1.);wagen(S14+132,N,-24,.9);p(I+'impactSoft_medium_001',S14+6,-6,1.4);p(G+'pop-5',S14+7,-12,1.5);[p(Q+'metalLatch',S14+f,-10,1.4) for f in(18,22)];p(Q+'cloth1',S14+26,-7,1.3)
for k,(w,db) in enumerate((('porcelain-5',-5),('impact',-5),('drip',-5))): pof(S14+35+k*9,-9,.1,1.3+.12*k)
p(F+'porcelain-5',S14+36,-6,1.3);p(I+'impactSoft_medium_002',S14+45,-9,1.6);p(F+'drip-1',S14+54,-9,1.4);p(G+'pour-1',S14+57,-6,1.2);p(F+'porcelain-1',S14+63,-6,1.4)
T_=((84,8),(88,14),(91,20),(96,28),(93,36),(91,42),(88,48),(89,56),(91,62),(93,68),(91,76),(88,82),(86,90), (84,98),(88,104),(91,110),(96,118),(98,124),(96,130),(93,136),(91,144),(89,150),(88,156),(86,162),(88,170),(84,178))
for n,f in T_: vi(n,S14+f,-9,0)
for i,n in enumerate((48,55,52,55,53,57,55,59, 48,55,52,55,53,57,55,47)): ba(n,S14+8+i*10.6,-9)
p(U+'tick_002',S14+110,-7,1.,.2);p(G+'ding-1',S14+111,-13,1.3,.2);p(F+'porcelain-1',S14+140,-7,1.7)
f=S14+134
while f<S14+196: p(I+'footstep_concrete_00%d'%R.randrange(5),f,-23,1.2,.5);p(I+'footstep_concrete_00%d'%R.randrange(5),f+1.7,-25,.8,.7);f+=4.3
wah(S14+146,-23,1.2,8,.6);p(F+'drink-1',S14+166,-60,1.) if 0 else p(G+'drink-1',S14+165,-9,1.3);p(G+'breath-2',S14+178,-15,1.6,0,cut=10,fade=.3)
for n in(60,72,76,79,84): vi(n,S14+204,-10)
ba(36,S14+204,-3);p(F+'porcelain-1',S14+207,-13,1.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.06,.13,.4);print('loudness',lu);print(lv)
