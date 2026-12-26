"""python3 schneckenfilm_sound.py <folder with the sounds> <silent film> <film with sound>
She has one tune, four notes, and she takes her time over them. Everybody else's music is too fast for her"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../pen'))
from foley import *
U='interface-sounds/';N=1578;m=Mix(sys.argv[1],N,33);p=m.p;R=m.R
S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12=0,112,230,350,476,598,748,944,1064,1204,1336,1466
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
def kriech(f,db=-15.,x=0.): p(G+'squish-3',f,db,.62,x,cut=14,fade=.25,fin=.12);p(G+'squish-1',f+5,db-5,.55,x,cut=10,fade=.2,fin=.1)
def ihr(f,st=16.,db=-11.,x=.1,o=0,n=4): [(vi(k+o,f+i*st,db,x),ba(k+o-24,f+i*st,db+4)) for i,k in enumerate((72,76,74,79)[:n])]
def motor(a,b,db=-20.,r=.8,fi=.2,fo=.3):
    f=a
    while f<b-2: l=min(b-f+4,96);p(G+'airplane-1',f,db,r,0,cut=l,fade=.35 if f+l<b else fo,fin=.35 if f>a else fi,frm=.4,bed=True);f+=86
def tick(a,b,st=12.,db=-16.):
    f=a;i=0
    while f<b: p(G+'clock_tick-1',f,db,1. if i%2 else .84,.4);f+=st;i+=1
# 1
motor(S1,S1+18,-10,1.,.1,.4);p(F+'tire_skid-1',S1+8,-19,.8,0,cut=12);neon(S1+16,-7);p(Q+'doorOpen_2',S1+20,-10,1.1);step(S1+26,-12)
p(Q+'cloth4',S1+30,-14,1.1);ba(48,S1+38,-7);p(Q+'cloth4',S1+45,-14,1.2);ba(47,S1+46,-7);p(Q+'cloth4',S1+60,-14,1.1);ba(48,S1+61,-7);wah(S1+53,-15,1.,3);p(Q+'cloth3',S1+68,-13,.9);p(G+'pop-5',S1+73,-11,1.2)
ihr(S1+78,9,-10)
# 2
for f in(6,40,74,108): kriech(S2+f,-9,.2)
hui(S2+14,-12,1.1,-.3);p(Q+'cloth4',S2+18,-11,1.,-.3);ihr(S2+26,18,-13)
f=S2+52
while f<S2+108: step(f,-5,-.4,.8);f+=11.4
# 3
tick(S3+2,S3+52);[p(Q+'creak2',S3+f,-17,1.6,0,cut=3) for f in(30,36,41,45)];[knips(S3+f,-8,.2) for f in(18,40)];ba(41,S3+28,-9);ba(40,S3+38,-9)
tick(S3+62,S3+118,12,-18);p(G+'breath-2',S3+78,-9,1.5,-.4,cut=18,fade=.3);p(G+'breath-1',S3+92,-7,.6,.2,cut=24,fade=.4);p(G+'pop-5',S3+68,-14,1.3);ihr(S3+56,16,-15)
# 4
p(Q+'cloth4',S4+4,-11,1.);p(I+'impactSoft_medium_001',S4+20,-8,1.);p(G+'drumroll-1',S4+22,-19,.9,.2,cut=44,fade=.3,env=(.4,.9))
for i in range(21): f=S4+23+i*3.3;p(I+'footstep_wood_00%d'%(i%5),f,-8,1.5+.1*(i%2),.4);i%3==0 and p(F+'tire_skid-1',f,-19,2.1+.1*(i%4),.4,cut=4);i%4==0 and wah(f,-13,.8+.03*i,2.4,.3)
for i in range(6): ba((41,42,43,44,45,46)[i],S4+24+i*11,-9)
vi(72,S4+62,-12,-.1);vi(76,S4+72,-12,-.1);p(G+'pop-5',S4+61,-13,1.3,-.1)
for i in range(5): p(G+'breath-%d'%(1+i%2),S4+93+i*6.6,-7,1.2,.3,cut=6,fade=.1)
ton(53,S4+94,10,-14)
# 5
p(Q+'cloth4',S5+2,-11,.9);wah(S5+14,-9,.7,4)
for i in range(16): p(Q+'creak2',S5+20+i*3.4,-13+.4*i,.7+.055*i,0,cut=5);i%2==0 and p(G+'squish-3',S5+20+i*3.4,-14,.7+.04*i,0,cut=6)
for i in range(6): p(U+'drop_003',S5+58+i*2.8,-13+i,1.5+.14*i,0)
p(G+'spring-5',S5+75,3,1.,0);p(G+'whip-1',S5+76,-1,1.,0);p(G+'squish-2',S5+76,-3,1.,0);hui(S5+75,-6,1.6);p(I+'impactSoft_heavy_001',S5+79,3,.9);p(G+'ground_slam-1',S5+79,1,1.);p(I+'impactPlank_medium_002',S5+79,-1,1.);p(G+'spring-5',S5+80,-11,.7)
p(G+'pop-5',S5+99,-10,.9);p(G+'pop-5',S5+93,-12,1.3);vi(76,S5+94,-13);vi(72,S5+101,-13);wah(S5+106,-13,.62,8)
# 6
for i,n in enumerate((65,69,72,77)): vi(n,S6+1+i*2,-10)
vi(84,S6+8,-7);pof(S6+15,-1,-.2,1.2);p(I+'impactPlate_light_001',S6+20,-6,1.5,-.1);p(I+'impactPlate_light_001',S6+23,-9,1.7,-.1);p(G+'drumroll-1',S6+24,-12,1.3,0,cut=14,fade=.03,env=(.3,1.))
p(I+'impactSoft_heavy_002',S6+40,2,1.1);p(G+'drum-5',S6+40,0,1.);hui(S6+40,-1,1.)
f=S6+42
while f<S6+126: p(I+'impactPlate_light_00%d'%R.randrange(4),f,-16,1.6+.004*(f-S6),0);p(U+'tick_002',f+1,-20,.8,0);f+=2.6
p(G+'airplane-2',S6+42,-9,1.5,0,cut=84,fade=.2,fin=.2)
for i in range(14): ba((41,48,45,48,43,50,46,50,45,52,48,52,46,53)[i],S6+46+i*5.6,-3);be(S6+48.8+i*5.6,-12);p(G+'drum-3',S6+46+i*5.6,-10,1.3)
hui(S6+72,-1,.8);p(F+'gasp-2',S6+80,-9,1.4,-.4);p(F+'gasp-3',S6+88,-9,.8,0);hui(S6+90,-7,1.2,-.4);hui(S6+116,-6,1.1,.4);p(F+'tire_skid-1',S6+125,-6,1.3,.3);p(I+'impactPlate_light_003',S6+128,-6,1.4,.3)
ton(53,S6+131,12,-10);ba(41,S6+131,-3);vi(72,S6+138,-12);vi(76,S6+144,-12)
# 7  time. a clock, and the tune again and again, every time a little further
for i in range(8):
    f=S7+i*24;hui(f-2,-17,.8+.05*i);p(U+'glass_006',f,-15,.8+.05*i)
    for j in range(4): p(G+'clock_tick-1',f+j*6,-14,1.1 if j%2 else .9,.4)
    vi((72,76,74,79)[i%4]+(12 if i>3 else 0),f+2,-9);vi((67,72,71,74)[i%4]+(12 if i>3 else 0),f+10,-13);ba((48,45,41,43,48,45,41,43)[i],f+2,-5);be(f+12,-20);kriech(f+6,-15,.3-.08*i)
    [p(U+'tick_001',f+4+j*5.7,-19,1.6+.1*(j%2),-.5) for j in range(4)]
for a in(S7+98,S7+122): p(G+'breath-1',a,-17,.5,0,cut=26,fade=.5,fin=.4)
for i,n in enumerate(('bird-5','bird-3')): p(G+n,S7+172+i*10,-14,1.,.3)
p(F+'snore-1',S7+74,-14,1.,.3,cut=26,fade=.3,frm=.7);p(F+'snore-1',S7+146,-14,.95,.3,cut=26,fade=.3,frm=.7)
# 8
for i in range(10): p(I+'impactWood_light_00%d'%(i%5),S8+4+i*4,-17,2.,.4)
kriech(S8+6,-9);p(G+'drumroll-1',S8+8,-15,.9,0,cut=38,fade=.05,env=(.2,1.));[p(U+'drop_003',S8+20+i*4,-12+i,1.+.12*i,0) for i in range(6)];p(G+'squish-5',S8+46,-4,.9)
for i,(n,f) in enumerate(((84,48),(88,52),(91,56),(96,60),(91,66),(88,70),(91,74),(96,78),(100,84))): vi(n-12,S8+f,-7)
for i in range(8): ba((48,55,52,55,53,57,55,48)[i],S8+48+i*5.4,-3);be(S8+50.7+i*5.4,-12);i%2 and p(G+'clap-1',S8+50+i*5.4,-10,1.+.04*i,.3*(-1)**i)
for i in range(3): p(I+'impactSoft_medium_001',S8+61+i*7.5,-7,1.,.3);wah(S8+56+i*7.5,-9,1.2+.1*i,3,.3)
p(I+'impactSoft_heavy_003',S8+100,-7,1.,.3);p(G+'breath-1',S8+104,-8,.9,.3)
# 9
p(Q+'doorOpen_1',S9+14,-6,1.9);p(Q+'creak3',S9+15,-11,1.7,0,cut=10)
for n in(72,79,84): p(G+'chime-3',S9+20,-15,hz(n)/467.,0,fin=.12)
[p(G+'pop-5',S9+28+i*10,-13,1.6+.1*i) for i in range(3)]
for k,r,a in((72,1.5,60),(86,1.2,74),(104,.8,88),(118,1.1,106)): hui(S9+a,-9,1.2*r,0);p(G+'squish-5',S9+k-3,-7,1.2*r);p(G+'pop-2',S9+k,3,.9*r);p(U+'drop_002',S9+k+1,-3,.9*r);vi({72:72,86:76,104:67,118:79}[k],S9+k,-9)
p(Q+'doorClose_1',S9+127,-4,1.9);p(Q+'metalLatch',S9+130,-12,1.8)
# 10 at home
for i,(k,f) in enumerate(((72,2),(76,14),(74,26),(79,38),(77,50),(76,62),(74,74),(72,90),(76,102),(79,112),(84,122))): vi(k,S10+f,-9,.15)
for i in range(11): ba((48,52,45,48,41,45,43,47,48,52,48)[i],S10+2+i*12,-6);be(S10+8+i*12,-22)
for f in(20,58,96): p(I+'impactGlass_light_00%d'%(f%5),S10+f,-14,1.4,.1);p(U+'glass_006',S10+f+1,-20,1.1,.1)
p(G+'laugh-2',S10+42,-20,.8,.3,cut=16,fade=.2);p(G+'pop-5',S10+76,-9,.8,.5);p(G+'pop-5',S10+100,-9,1.1,.5);[p(U+'tick_001',S10+4+j*7,-24,1.6,-.4) for j in range(18)]
# 11
p(G+'pop-5',S11+12,-10,.8);p(G+'pop-5',S11+21,-10,.9);p(G+'pop-5',S11+34,-10,.7);ba(41,S11+14,-6);ba(42,S11+22,-6);wah(S11+44,-14,.6,5)
for i,(k,f) in enumerate(((72,58),(76,64),(74,70),(79,78),(77,84),(76,90),(74,98),(72,106),(79,114))): p(U+'drop_003',S11+f,-15,hz(k+12)/738.,.1)          # very small, from inside
p(G+'squish-5',S11+77,-8,1.9);p(G+'pop-4',S11+80,-9,1.6);hui(S11+94,-10,.7);p(I+'impactSoft_medium_001',S11+103,-6,.7);p(G+'pop-3',S11+103,-8,.9);hui(S11+108,-13,.8)
# 12
p(Q+'doorClose_1',S12+7,-6,1.1);neon(S12+9,-9);motor(S12+13,S12+100,-12,.95,.6,.6);p(G+'bird-5',S12+20,-17,1.,-.5);p(G+'bird-3',S12+60,-17,1.,.5)
for i,(k,f) in enumerate(((72,16),(76,26),(74,36),(79,46),(84,58),(83,68),(79,78),(84,90))): vi(k,S12+f,-8);i%2==0 and ba((48,53,43,48)[i//2],S12+f,-4)
for n in(72,76,79): vi(n,S12+98,-11)
ba(48,S12+98,-4);p(U+'glass_001',S12+98,-12,1.)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.06,.13,.4);print('loudness',lu);print(lv)
