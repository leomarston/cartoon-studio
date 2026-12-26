"""python3 licht_sound.py <folder with the sounds> <silent film> <film with sound> [music.wav out of noten_a.py; without it a small band of pops and plucks plays]
In the light things only fall, and a clock ticks. The chase only plays in the dark. In the end they play her tune, in three-four time"""
import sys,os,math;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../pen'))
from foley import *
U='interface-sounds/';Y='sci-fi-sounds/';N=1740;m=Mix(sys.argv[1],N,66);p=m.p;R=m.R
S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13=0,118,186,332,396,572,698,890,972,1064,1196,1402,1528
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
RIFF=(40,40,43,40,46,45,43,38, 40,40,43,47,46,43,41,39)
def jagd(a,b,db=-2.,st=4.4,t0=0,o=0,blech=()):
    f=a;i=t0
    while f<b-1:
        ba(RIFF[i%16]+o,f,db if i%2==0 else db-2);i%2==1 and be(f,db-15);i%4==0 and p(G+'drum-5',f,db-3,.9,0,cut=7);i%4==2 and p(G+'drum-3',f,db-6,1.1,.1);i%8==6 and p(G+'drum-3',f+2.2,db-9,1.3,.2);i%16==15 and p(I+'impactMetal_medium_001',f,db-10,.7,.3);f+=st;i+=1
    for f,n,l in blech: ton(n,f,l,db-6,.2);ton(n-6,f,l,db-9,-.2)
IHR=((79,0),(83,1),(86,2),(84,3),(83,4),(79,5),(81,6),(79,8),(83,9),(86,10),(88,11),(86,12),(83,14))
def lied(f0,st,db=-9.,o=0,n=13,b=True,db2=-7.):
    for k,i in IHR[:n]: vi(k+o,f0+i*st,db,.1);b and i%2==0 and ba((43,50,48,50,43,50,45,50)[(i//2)%8]+o,f0+i*st,db2)
MU=sys.argv[4] if len(sys.argv)>4 else None
if MU: ba=vi=be=ton=lied=jagd=tick=lambda *a,**k:None                 # Claude A's score plays all that
# 1  rain
lauf(S1,S2+10,G+'rain-2',-23,1.,fo=.3);lauf(S1,S2,G+'wind-1',-24,.8);lauf(S1,S1+34,F+'generator-1',-15,(1.5,1.1),fo=.3);p(F+'tire_skid-2',S1+24,-17,1.2);p(G+'splash-3',S1+20,-13,.8,-.2);p(U+'drop_003',S1+44,-15,1.2);p(Q+'cloth4',S1+44,-15,1.2)
for i,(n,f) in enumerate(((40,50),(43,62),(46,74),(45,88))): ba(n,S1+f,-6);ton(n+12,S1+f,11,-15,.1)
p(G+'thunder-1',S1+66,-8,.8,.3,cut=60,fade=.6)
# 2  the door
p(Q+'creak1',S2+3,-4,.6,0,cut=16);p(Q+'doorOpen_1',S2+4,-3,.8);p(G+'wind-3',S2+6,-13,.8);[schritt(S2+f,-10,.1) for f in(18,27)];p(Q+'doorClose_2',S2+40,-7,.8);lauf(S2+8,S2+42,G+'rain-2',-30,1.);p(Q+'cloth3',S2+42,-9,1.);p(F+'fridge-1',S2+44,-26,1.,0,cut=16);an(S2+59,2)
# 3  her tune
tick(S3+4,S4+44,12.,-16);lied(S3+4,9.,-7);lied(S3+130,7.6,-9,0,8)
for i in range(10): schritt(S3+i*12.,-8,-.3+.06*i)
for i in range(9): schritt(S3+114+i*7.,-10,.2,1.1)
# 4  the light goes out by itself
aus(S4+44,3);p(G+'breath-1',S4+52,-12,1.2);[p(I+'impactWood_light_001',S4+f,-20,1.6,.3) for f in(10,20,30)];lauf(S4+44,S6,G+'wind-4',-32,.6,fi=.8)
# 5  eyes
p(I+'footstep_concrete_001',S5+5,-7,.9);p(U+'drop_003',S5+20,-18,1.4);[auge(S5+f,n,x) for f,n,x in((24,40,-.4),(34,43,-.2),(40,46,0.),(46,39,-.6))]
kralle(S5+60,-3,0);p(I+'impactMetal_light_001',S5+66,-7,.7);p(Q+'cloth1',S5+66,-5,.6);p(I+'impactSoft_medium_002',S5+69,-7,.6);rad(S5+71,S5+84,-3,0,4);p(G+'breath-3',S5+84,1,.55,.1,cut=16,fade=.25)
for i in range(9): f=S5+100+i*8;p(G+'heartbeat-1',f,-10+.7*i,1.) if i%2==0 else None;ba(28+i//2,f,-12+.6*i)
lauf(S5+98,S6,Y+'spaceEngineLow_002',-15,(.5,.9),fi=1.);knurr(S5+122,-12,.42,-.2,40);p(Q+'creak1',S5+118,-12,.5,-.3,cut=14);p(G+'breath-3',S5+136,-9,.5,-.2,cut=28,fade=.4);rad(S5+120,S5+158,-15,-.4,7);p(U+'drop_002',S5+148,-7,1.3);[p(I+'impactWood_light_00%d'%i,S5+158+i*3,-13,1.6,.3) for i in range(4)];ton(39,S5+140,32,-13);ton(45,S5+140,32,-15,-.2)
# 6  one has a coat round one's neck
an(S6-1,3);p(Q+'cloth1',S6+2,0,.8);plumps(S6+6,-3,-.1,1.1);p(I+'impactSoft_medium_001',S6+7,-6,1.5);plumps(S6+7,-3,-.4,.8);[p(Q+'creak2',S6+8+i*4,-14-i*2,1.6,-.4,cut=4) for i in range(3)];p(I+'impactSoft_medium_002',S6+6,-8,1.2,.3)
p(U+'tick_002',S6+17,-14,1.);p(U+'drop_003',S6+27,-9,1.4);p(Q+'cloth4',S6+50,-7,1.2);p(U+'drop_003',S6+38,-13,1.2);hui(S6+63,-9,1.);p(Q+'cloth2',S6+62,-6,.8);p(I+'impactMetal_light_003',S6+71,-9,1.2,-.2)
tick(S6+20,S6+112,lambda f:12. if f<S6+88 else 6.,-13);[vi(n,S6+f,-11) for n,f in((79,74),(83,80),(86,86))];p(G+'spring-3',S6+98,-9,1.4);p(F+'gasp-2',S6+98,-60,1.);ba(39,S6+98,-3);hui(S6+108,-5,1.2);[schritt(S6+114+i*5.5,-5,.2) for i in range(3)]
# 7  from button to button
[schritt(S7+i*5,-6,-.4+.06*i) for i in range(4)];tick(S7,S7+18,5.,-11);aus(S7+18,3);quietsch(S7+18,-10,1.5,0,1);jagd(S7+22,S7+56,-1,t0=0,blech=((S7+24,64,6),(S7+38,65,6),(S7+46,68,9)))
knurr(S7+26,-2,.8,-.5,26);[schritt(S7+24+i*5,-7,.1) for i in range(5)];rad(S7+28,S7+54,-8,-.3,4);[p(I+'footstep_wood_00%d'%(i%5),S7+26+i*3,-6,.5,-.5) for i in range(10)];hui(S7+45,-3,1.1)
an(S7+56,3);plumps(S7+58,-1,-.5,.8);p(I+'impactPlate_medium_001',S7+59,-5,.9,-.7);plumps(S7+60,-1,-.4,1.);p(F+'porcelain-5',S7+62,-3,.7,-.4);p(Q+'cloth1',S7+58,-1,.7,-.1);[p(Q+'creak2',S7+60+i*4,-8-2*i,1.5,.1,cut=4) for i in range(4)];[p(I+'impactWood_medium_00%d'%i,S7+61+i*2,-9,1.4,-.7) for i in range(3)];p(U+'tick_002',S7+65,-11,1.);p(U+'drop_003',S7+75,-12,.9);tick(S7+66,S7+84,5.,-11)
aus(S7+84,3);jagd(S7+86,S7+118,0,t0=2,o=1,blech=((S7+88,65,6),(S7+97,66,6),(S7+106,69,12)));knurr(S7+88,-1,.75,-.3,28);knurr(S7+101,-4,1.,-.1,16);[schritt(S7+84+i*3.1,-6,.2,1.2) for i in range(11)];[p(I+'footstep_wood_00%d'%(i%5),S7+86+i*2.7,-6,.5,-.4) for i in range(11)]
an(S7+118,4);p(U+'drop_003',S7+122,-9,1.5);p(Q+'creak2',S7+126,-6,.9,-.1,cut=10)
for i,f in enumerate((130,133,136,138.5,141,143,145,147,149,151,153,156,159)): plumps(S7+f,-2-.7*max(0,i-6),-.2-.05*i,1.1-.04*i);i%2==0 and p(I+'impactPlate_medium_00%d'%(i%5),S7+f,-9-.5*i,1.2-.05*i,-.3-.05*i);ba((52,51,50,48,47,46,45,43,42,41,40,38,36)[i],S7+f,-7);i%3==0 and p(I+'impactWood_medium_00%d'%(i%5),S7+f+1,-9-i*.5,1.3,-.5)
p(F+'porcelain-4',S7+160,-7,.7,-.6);p(I+'impactPlate_heavy_002',S7+163,-9,.7,-.6);[p(I+'impactPlate_light_001',S7+166+i*(5-.5*i),-14-2*i,1.1,-.6) for i in range(4)]
tick(S7+150,S8,8.,-14);lied(S7+176,4.,-9,0,4,False)
# 8  the last button
aus(S8,4);p(Q+'cloth3',S8+4,-8,1.1);[(p(U+'click_002',S8+f,-2,.7),p(I+'impactWood_light_002',S8+f,-6,1.5),p(G+'electric-1',S8+f+1,-22,1.6,0,cut=5)) for f in(10,17,21,25)];p(I+'impactMetal_light_004',S8+33,-14,1.);lauf(S8,S9,G+'wind-4',-30,.6,fi=.5)
[auge(S8+44+f,n,x) for f,n,x in((10,40,-.5),(14,43,-.3),(17,46,-.6),(20,45,-.4),(24,51,-.2))];p(G+'spring-3',S8+60,-10,1.5);ton(39,S8+58,16,-11);p(F+'trumpet-1',S8+75,-7,1.25,0,cut=8,fade=.08,tv=True);hui(S8+76,-4,1.2)
# 9  round and round
jagd(S9,S9+84,0,4.2,0,2,blech=((S9+8,66,6),(S9+25,67,6),(S9+42,70,6),(S9+58,73,8),(S9+70,78,16)));[schritt(S9+i*4.,-8,.4*math.sin(i*.8),1.2) for i in range(21)];[p(I+'footstep_wood_00%d'%(i%5),S9+2+i*3.1,-9,.5,-.4*math.sin(i*.6)) for i in range(26)]
for i in range(9): p(Q+'cloth%d'%(1+i%4),S9+24+i*6.6,-17+1.1*i,.6,0);hui(S9+25+i*6.6,-20+1.2*i,.6)
knurr(S9+60,2,.55,0,34);p(G+'roar-1',S9+66,-2,.6,0,cut=24,fade=.2)
# 10  no further
[schritt(S10+i*5,-6,.4-.1*i) for i in range(5)];quietsch(S10+20,-13,1.6,-.2,1)
for f in(26,33,40): p(I+'impactWood_heavy_00%d'%(f%5),S10+f,0,1.,-.2);p(I+'impactPlank_medium_001',S10+f,-3,.7,-.2);p(I+'impactPlate_light_002',S10+f+1,-14,.8,-.2)
ba(39,S10+48,-2);p(U+'drop_003',S10+47,-8,1.6)
for i in range(5): p(G+'drum-5',S10+58+i*8,-4+.8*i,.65);ba(28+i,S10+58+i*8,-2+.5*i)
knurr(S10+58,-3,.5,-.2,40);knurr(S10+70,-3,.65,.3,28);p(G+'zombie-2',S10+64,-9,.6,.4);p(G+'breath-3',S10+60,-5,.45,0,cut=38,fade=.3);kralle(S10+76,-6,-.6);kralle(S10+84,-6,.6);[ton(n,S10+60,37,-9,x) for n,x in((40,0.),(46,-.3),(51,.3))]
[p(I+'impactWood_light_00%d'%(i%5),S10+98+i*1.8,-15,1.9,.1) for i in range(18)];[p(G+'heartbeat-1',S10+100+i*11,-7,1.1) for i in range(3)]
# 11  he ordered it
p(Q+'metalLatch',S11+2,-3,.8);p(Q+'creak1',S11+5,-2,.5,0,cut=16);p(Q+'creak3',S11+14,-5,.6);[p(I+'impactSoft_heavy_00%d'%i,S11+f,-4,.6,-.2) for i,f in enumerate((26,34))];p(Q+'creak2',S11+28,-9,.5,0,cut=10);p(G+'breath-2',S11+30,-3,.7);p(G+'breath-2',S11+36,-3,.75);p(Q+'cloth2',S11+42,-8,.7);p(I+'impactSoft_medium_001',S11+51,-9,1.3);p(U+'drop_003',S11+72,-9,1.3);hui(S11+58,-12,.7)
[ba(n,S11+f,-6) for n,f in((43,60),(50,72),(43,84),(48,96))];ton(55,S11+64,12,-12,-.2);ton(59,S11+80,16,-12,-.2);p(Q+'clothBelt',S11+100,-8,.8)
for i,(f,n) in enumerate(((118,79),(124,83),(130,86),(139,91))): p(Q+'handleCoins2',S11+f+5.5,-2,1.1+.06*i);p(I+'impactMetal_light_00%d'%i,S11+f+6,-9,2.1);vi(n,S11+f+6,-6)
p(Q+'cloth3',S11+148,-8,.8);hui(S11+152,-13,.9)
for i,(k,b) in enumerate(((79,0),(83,1),(86,2),(84,3),(83,4),(79,5),(81,6))): ton(k-24,S11+150+b*6.5,5,-9,.2);b%2==0 and ba((43,50,48,45)[b//2],S11+150+b*6.5,-5)
[p(I+'impactSoft_medium_00%d'%(i%4),S11+154+i*6,-10,.7,.3-.05*i) for i in range(8)];rad(S11+170,S11+200,-15,.3,6);p(I+'impactWood_light_002',S11+190,-14,1.6);schritt(S11+194,-10);schritt(S11+201,-10,-.1);vi(86,S11+178,-14);vi(91,S11+184,-14)
# 12  dinner: her tune, in three-four time
def walzer(f0,n,st=8.,db=-9.,o=0,start=0):
    if MU: return
    M=(83,None,86, 91,None,88, 86,None,83, 79,None,None, 81,None,84, 88,None,86, 84,None,81, 78,None,None, 83,None,86, 91,None,93, 95,None,91, 88,None,None);B_=(43,38,43,40,45,38,42,38,43,38,43,40)
    for i in range(n):
        j=i+start;k=M[j%36];k and vi(k+o,f0+i*st,db,.1)
        if j%3==0: ba(B_[(j//3)%12],f0+i*st,db+3)
        else: p(U+'pluck_001',f0+i*st,db-7,hz((59,62)[j%2])/440.,.2);p(F+'tambourine-1',f0+i*st,db-14,1.2,.3,cut=3)
walzer(S12+2,18);lauf(S12,S13+14,G+'campfire-1',-30,1.)
for i in range(13): p(G+'eat-%d'%(1+i%5),S12+4+i*10,-5,.6+.12*(i%4),(-.5,.4,.1,.6)[i%4])
p(Q+'cloth4',S12+14,-13,1.5);p(G+'eat-1',S12+24,-4,1.2,-.2);p(G+'laugh-2',S12+62,-6,1.3,-.2,cut=34,fade=.2);p(G+'zombie-4',S12+70,-13,1.3,.4);p(F+'burp-2',S12+104,-8,.7,.3)
# 13  and once more, light
walzer(S13,2,8.,-9.,0,18);p(G+'laugh-2',S13,-8,1.3,-.2,cut=13,fade=.1,frm=.8);p(G+'leaves-3',S13+4,-13,1.4,-.4);an(S13+14,3);plumps(S13+16,-5,.4,1.2);p(I+'impactSoft_medium_003',S13+15,-7,.9,.2)
for f,x in((22,-.1),(23.5,.3),(24.5,.2)): p(G+'squish-%d'%(1+int(f)%5),S13+f,-3,1.2,x);p(I+'impactSoft_medium_00%d'%(int(f)%4),S13+f,-7,1.6,x)
tick(S13+30,S13+114,12.,-13);p(U+'tick_002',S13+40,-14,1.);p(U+'tick_002',S13+57,-14,1.1);p(U+'drop_003',S13+73,-12,1.3);[vi(n,S13+f,-11) for n,f in((79,84),(83,92),(86,100))];p(Q+'cloth4',S13+101,-11,1.2)
aus(S13+118,1);walzer(S13+122,3,8.,-9.,0,18);[p(G+'eat-%d'%(1+i%5),S13+121+i*6,-6,.7+.12*(i%4),(-.5,.4,.1,.6)[i%4]) for i in range(4)]
walzer(S13+146,6,8.,-12.,0,21);lauf(S13+142,N,G+'crickets-2',-30,1.)
for f in(162,186): p(U+'switch_003',S13+f,-13,.8)
for f in(176,192): p(U+'switch_003',S13+f,-13,.55)
for n in(67,71,74,79,83): vi(n,S13+196,-11)
ba(43,S13+196,-4)
# never quite nothing: the house breathes, the lamp hums
lauf(S10+90,S12,G+'wind-4',-24,.55,fi=.5,fo=.4);lauf(S13+15,S13+118,F+'fridge-1',-23,1.5,fi=.05,fo=.05);lauf(S6,S6+126,F+'fridge-1',-27,1.5,fi=.05,fo=.05)
p(G+'breath-2',S11+58,-5,.6,-.2);p(G+'breath-2',S11+65,-4,.65,-.2);p(U+'drop_003',S11+84,-12,1.7);p(U+'drop_002',S11+94,-9,1.1);p(Q+'creak2',S11+96,-13,.5,-.2,cut=10)
p(G+'squish-2',S13+59,-15,.9,.2);p(Q+'cloth4',S13+86,-16,1.3)
MU and m.musik(MU,-4.,((0,0),(700,0),(718,3),(752,3),(756,0),(782,0),(786,3),(814,3),(818,0),(966,0),(974,4),(1060,4),(1068,0),(1396,0),(1406,2),(1540,2),(1546,0),(1644,0),(1650,3),(1740,3)))
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.09,.18,.4);print('loudness',lu);print(lv)
