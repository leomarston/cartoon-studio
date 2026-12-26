"""python3 fahrschein_sound.py <folder with the sounds> <silent film> <film with sound>
120 beats a minute, twelve pictures a beat: his steps are the bass. Real recorded sounds only, played higher and lower"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../pen'))
from foley import *
U='interface-sounds/';N=1428;m=Mix(sys.argv[1],N,12);p=m.p;R=m.R
A,B_,C,D,E,F_,G7,H,I9,J,K_=0,104,216,316,530,614,876,930,1042,1126,1322
hz=lambda n:440*2**((n-69)/12.)
def ba(n,f,db=-6.): p(U+'pluck_001',f,db,hz(n)/440.,-.05);p(U+'drop_003',f,db-3,hz(n)/738.,0)      # the bass
def vi(n,f,db=-13.,x=.25): p(U+'drop_003',f,db,hz(n)/738.,x);p(G+'chime-3',f,db-9,hz(n)/467.,x);p(U+'glass_001',f,db-10,hz(n+12)/1917.,x)
def be(f,db=-20.,x=.3): p(F+'tambourine-1',f,db,1.25,x,cut=3)                                      # the brush
def sw(f,db=-22.): p(Q+'cloth2',f,db,2.1,-.3,cut=5)
def wah(f,db,r,l=2.6,x=0.): p(F+'trumpet-1',f,db,r,x,cut=l,frm=R.choice((.12,.35,.62,.9,1.2)),fade=.02,fin=.012,tv=True)
def ton(n,f,l,db=-15.,x=.1): p(F+'trumpet-3',f,db,hz(n)/588.,x,cut=l,fade=.05,fin=.01,tv=True)
def knips(f,db=0.,x=0.): p(G+'scissors-1',f-1,db-3,1.5,x,cut=6);p(I+'impactPlate_light_002',f,db-2,2.3,x);p(U+'switch_003',f,db-2,1.1,x);p(I+'impactTin_medium_002',f,db-5,1.9,x)
def step(f,db=-8.,x=0.,r=1.): p(I+'footstep_wood_00%d'%R.randrange(5),f,db,r*R.uniform(.95,1.05),x);p(I+'impactWood_light_00%d'%R.randrange(5),f,db-7,1.1*r,x)
def pof(f,db=-4.,x=0.,r=1.): p(G+'pop-3',f,db,1.2*r,x);p(G+'pop-1',f,db-5,1.5*r,x)
def hui(f,db=-9.,r=1.1,x=0.): p(G+'whoosh-4',f,db,r,x)
def neon(f,db=-12.): p(G+'hiss-1',f,db,.9,0,cut=16,fade=.25)
def walk(f0,n,seq,db=-6.,v=-13.,b=12.):
    """bass on every beat, brush behind it, swung"""
    for i in range(n): ba(seq[i%len(seq)],f0+i*b,db);i%2 and be(f0+i*b,-21);sw(f0+(i+.66)*b,-25)
MOLL=(36,43,39,42,41,48,46,43)
# the road: a motor, low, and the wheels on it
def motor(a,b,db=-19.,r=.8,fi=.2,fo=.3):
    f=a
    while f<b-2: l=min(b-f+4,96);p(G+'airplane-1',f,db,r,0,cut=l,fade=.35 if f+l<b else fo,fin=.35 if f>a else fi,frm=.4,bed=True);f+=86
for f0,f1 in((B_,E+84),(F_,G7+30),(I9,J),(K_,N-14)): motor(f0,f1)
for f in range(B_,G7,57): p(I+'impactSoft_medium_001',f+1,-22,.7,0,bed=True);p(Q+'metalClick',f+3,-27,1.3,.4,bed=True)
# 1  the stop
for f in(0,52): p(F+'traffic-1',f,-33,.8,0,cut=60,fade=.6,fin=.4,bed=True)
vi(79,4,-16);vi(82,10,-17);vi(78,18,-16);ba(36,4,-10);ba(35,18,-10)
p(G+'pop-5',16,-14,1.7);motor(A+20,A+58,-9,1.,.6,.5);p(F+'tire_skid-1',42,-19,.8,-.2,cut=12);neon(54,-6);p(Q+'metalLatch',58,-8,.8);p(Q+'doorOpen_2',57,-10,1.1,-.1)
p(G+'pop-5',62,-13,1.4);p(G+'spring-3',66,-12,1.7,.1);pof(74,-10,.1,1.5);p(G+'spring-3',76,-14,2.,.1);pof(85,-11,.1,1.7);p(Q+'doorClose_1',89,-8,1.1);neon(91,-14);motor(90,104,-10,.95,.3,.1)
vi(79,70,-17);vi(82,75,-17);vi(85,80,-17);vi(90,86,-18)
# 2  how important he is
S=B_
walk(S,4,(36,39,43,46),-3);[step(S+2+i*12,-5,.25-.05*i) for i in range(4)]
for f,n,l in((0,67,7),(8,70,3),(12,72,9),(24,70,7),(32,67,3),(36,66,10)): ton(n,S+f,l,-12)
p(Q+'cloth4',S+47,-11,1.1);ba(36,S+48,-3);ba(43,S+48,-6);p(F+'snore-1',S+20,-20,1.3,-.4,cut=40,fade=.3,frm=.72);p(Q+'cloth2',S+57,-13,1.2,-.3);p(K+'card-slide-3',S+61,-9,1.2,-.3)
hui(S+69,-11,1.2);p(G+'drumroll-1',S+69,-15,1.3,0,cut=11,fade=.05,env=(.4,1.));knips(S+82,4);ba(36,S+82,-1);vi(84,S+83,-12);vi(91,S+85,-14)
for i in range(4): p(K+'chip-lay-1',S+90+i*3,-19-i,1.6)
for i in range(3): hui(S+88+i*3,-17,1.9)
p(G+'pop-5',S+101,-9,1.2);p(F+'gasp-1',S+103,-9,.95);ba(35,S+102,-5)
# 3
S=C
vi(79,S+2,-13,-.2);vi(82,S+8,-14,-.2);step(S+3,-9,.4);step(S+12,-9,.3);p(Q+'cloth4',S+17,-11,.9,.2);ba(36,S+16,-4);ba(39,S+24,-5)
p(G+'pop-5',S+40,-12,1.6,-.2);p(Q+'cloth3',S+44,-13,1.6,-.1);[p(Q+'cloth1',S+47+i*3,-13,1.5) for i in range(3)];vi(79,S+46,-14);vi(83,S+49,-14);vi(86,S+52,-14)
wah(S+59,-8,.82,3);wah(S+63,-8,.74,4);hui(S+66,-13,1.3);wah(S+70,-9,.9,2);wah(S+73,-9,.9,2);wah(S+76,-8,1.02,4);ba(42,S+69,-5)
knips(S+89,-4,-.1);knips(S+93,-4,-.1);vi(78,S+90,-14);vi(77,S+95,-14)
# 4
S=D
pof(S+8,0,-.1,1.2);hui(S+3,-12,1.7);p(G+'pop-5',S+13,-10,1.2);p(F+'gasp-2',S+14,-9,.95)
for i,n in enumerate((48,51,54,53,48,51)): ba(n,S+18+i*4,-7)
p(Q+'cloth2',S+26,-13,1.3);p(Q+'creak2',S+33,-14,1.6,0,cut=6);p(G+'wing_flap-2',S+39,1,1.1,-.1);hui(S+38,-5,.9);p(F+'gasp-1',S+42,-4,1.05,.1);ba(36,S+41,0);vi(90,S+42,-10);vi(85,S+42,-12)
hui(S+46,-9,1.4);pof(S+52,-4,0,1.);p(G+'squish-3',S+54,-12,1.2,.1)
for i in range(4): step(S+56+i*5,-6,.1+.08*i,1.1);ba((48,51,53,54)[i],S+55+i*5,-6)
pof(S+65,-1,.2,1.3);p(I+'impactPlank_medium_002',S+66,-7,1.5,.2);p(Q+'cloth4',S+72,-12,1.)
p(I+'impactPlank_medium_001',S+82,-1,1.7,.1);p(I+'impactPlank_medium_001',S+89,-1,1.7,.1);p(I+'impactPlank_medium_002',S+94,-2,2.1,.2);p(I+'impactPlank_medium_002',S+98,-2,2.1,.2);p(G+'pop-5',S+95,-13,1.9,.2)
p(Q+'metalLatch',S+100,-5,1.2,.1);p(Q+'creak3',S+101,-7,1.,.1,cut=11);vi(78,S+107,-10);vi(77,S+107,-12);p(G+'pop-5',S+107,-12,1.8,.1)
p(Q+'doorClose_3',S+113.6,1,1.4,.1);p(I+'impactPlank_medium_003',S+113.6,1,1.2,.1);p(F+'gasp-2',S+115,-4,1.05,.1);ba(36,S+114,0)
p(G+'spring-5',S+119,-9,1.3,.1);hui(S+122,-7,1.3,-.1)
for i in range(4): step(S+129+i*5,-6,.2-.1*i,1.1);ba((48,51,53,54)[i],S+128+i*5,-6)
pof(S+138,-3,-.3,1.4);p(Q+'cloth4',S+147,-11,1.)
p(F+'snore-2',S+148,-15,1.3,-.3,cut=34,fade=.3,frm=.15);ba(36,S+150,-7);vi(82,S+166,-14,-.3);vi(78,S+174,-14,-.3);p(G+'pop-5',S+167,-15,2.,-.3);p(G+'pop-5',S+175,-15,1.8,-.3)
p(Q+'cloth3',S+178,-13,1.3,-.2);p(G+'pop-5',S+184,-8,1.1,-.3);p(F+'gasp-3',S+187,-9,.95,.1);ba(35,S+186,-6)
wah(S+197,-13,1.1,3);p(I+'impactSoft_medium_001',S+208,-8,1.4,-.2);vi(79,S+209,-15,-.2)
# 5
S=E
ton(66,S+2,5,-13);p(Q+'creak2',S+11,-9,.7,0,cut=12);p(F+'tire_skid-1',S+13,-3,.95,0);p(G+'car_horn-1',S+19,-14,.8,.6,cut=9)
p(F+'gasp-1',S+27,-5,1.,0);hui(S+27,-4,.8);p(I+'impactSoft_heavy_001',S+39,1,1.,.1);p(I+'impactPlank_medium_003',S+39,-2,.9,.1)
for i in range(11): R.choice((lambda f:p(I+'impactSoft_heavy_00%d'%(i%4),f,-2,1.1,.1),lambda f:p(I+'impactPlank_medium_00%d'%(i%4),f,-4,1.2,.1),lambda f:p(I+'impactTin_medium_00%d'%(i%4),f,-6,1.,.1)))(S+41+i*2.9);wah(S+42+i*2.8,-10,(1.2,.8,1.05,.9,1.3)[i%5],2);p(Q+'cloth%d'%(1+i%4),S+41+i*2.9,-9,1.3)
p(G+'drumroll-1',S+38,-13,1.2,0,cut=34);pof(S+72,2,.1,.8);p(G+'drum-5',S+72,-1,.9)
# 6  the mirror
S=F_
def beide(f,n,db=-7.): vi(n,S+f,db,-.4);vi(n+12,S+f+1.6,db-3,.4);ba(n-24,S+f,-4)
ba(36,S+5,-6);ba(36,S+9,-8);p(F+'gasp-1',S+13,-5,.95,-.3);p(F+'gasp-1',S+14.6,-7,1.25,.3);p(G+'drum-5',S+13,-3,1.)
beide(38,67);beide(52,70);beide(64,66,-11);beide(74,72,-5);beide(84,74,-5);[ (step(S+f,-7,-.3),step(S+f+1.5,-9,.3,1.15)) for f in(78,89,111)]
for f in(37,51,73,83,106): hui(S+f,-13,1.4,-.3);hui(S+f+1.5,-15,1.6,.3)
for i in range(3): ba(43-i,S+94+i*4,-9)
p(G+'drum-5',S+107,-3,1.1);vi(75,S+107,-6);vi(81,S+108.6,-8);p(G+'drumroll-1',S+117,-17,1.1,0,cut=34,fade=.4,env=(.3,.9))
p(I+'impactSoft_medium_001',S+129,-6,1.7);p(G+'pop-4',S+129.5,-4,1.);wah(S+134,-13,.7,5,-.2);wah(S+141,-13,.94,5,.2)
p(Q+'cloth4',S+148,-10,1.1,.3);ba(36,S+150,-2);ba(42,S+150,-5);p(G+'pop-5',S+152,-11,1.1,-.3)
for i in range(4): wah(S+164+i*3,-9,(1.,1.12,1.,1.18)[i],2,-.3)
p(Q+'cloth2',S+178,-10,1.3,-.3);p(Q+'cloth3',S+183,-10,1.4,-.3);pof(S+187,-6,-.2,1.6);ton(63,S+189,5,-14)
p(Q+'cloth2',S+196,-10,1.2,-.3);p(Q+'cloth1',S+201,-10,1.5,-.3);p(G+'pop-2',S+208,-5,.9,-.3);ton(62,S+211,6,-14);p(I+'impactWood_medium_002',S+216,-8,1.4,-.2)
p(Q+'clothBelt',S+222,-8,1.1,-.2);p(K+'chips-collide-1',S+225,-13,1.4,-.2)
for i in range(16): p(K+'chip-lay-%d'%(1+i%3),S+226+i*1.6,-15+R.uniform(-3,2),R.uniform(1.5,2.2),-.2+R.uniform(-.1,.1))
p(I+'impactSoft_medium_001',S+247,-4,1.1,-.2);ton(61,S+246,14,-11);ba(35,S+246,-3);p(G+'whip-1',S+252,-12,1.3,.2)
# 7
S=G7
vi(66,S+8,-9,0);ba(30,S+8,-2);ba(29,S+14,-2);p(Q+'cloth4',S+20,-9,.7,.2);p(Q+'metalLatch',S+27,-1,.7,.3);p(F+'tire_skid-1',S+30,-1,.8,0);p(I+'impactPlate_heavy_002',S+30,-3,.7,.2);p(G+'ground_slam-1',S+31,-3,1.,0);neon(S+44,-6)
# 8
S=H
p(F+'tire_skid-1',S,-14,.9,-.2,cut=9);neon(S+11,-6);p(Q+'doorOpen_2',S+13,-9,1.1);hui(S+21,-5,1.);p(I+'impactSoft_heavy_002',S+24,-1,1.2);p(F+'gasp-1',S+25,-5,1.05)
p(I+'impactSoft_heavy_003',S+34,0,1.1,-.1);[step(S+34+i*3,-6-i,-.1) for i in range(3)];p(Q+'cloth3',S+43,-11,1.2);p(Q+'doorClose_1',S+53,-3,1.);neon(S+55,-10)
for i in range(5): wah(S+57+i*2.6,-6,(1.2,.95,1.3,.9,1.25)[i],2.2,-.1)
motor(S+66,S+100,-7,.95,.5,.8)
for f,n,l in((78,63,8),(87,62,8),(96,61,15)): ton(n,S+f,l,-10);ba(n-24,S+f,-8)
# 9  everything on the beat
S=I9
for i in range(7):
    ba((48,52,55,57,58,57,55)[i],S+i*12,-3);ba((60,64,67,69,70,69,67)[i],S+6+i*12,-9);be(S+6+i*12,-15);p(G+'clap-1',S+6+i*12,-12,1.1);sw(S+i*12+8,-19);[vi(n,S+i*12+f,-10) for n,f in(((79,0),(76,8)),((82,0),(79,8)),((84,0),(81,4)),((79,0),(84,8)),((86,0),(82,8)),((84,0),(81,8)),((79,0),(88,8)))[i]];step(S+i*12,-8,.2,1.1)
    knips(S+6+i*12,-2,-.1);[p(K+'chip-lay-1',S+9+i*12+j*2,-19,1.8+.1*j,-.2) for j in range(2)]
# 10
S=J
for f,n in((0,'bird-5'),(30,'bird-3'),(66,'bird-1'),(100,'bird-5'),(150,'bird-3')): p(G+n,S+f,-17,1.,R.uniform(-.6,.6),cut=60,fade=.3,bed=True)
p(F+'snore-1',S+2,-8,1.05,-.2,cut=26,fade=.2,frm=.72);p(G+'pop-5',S+28,-17,1.9,-.1);p(F+'snore-1',S+32,-9,1.05,-.2,cut=16,fade=.1,frm=.72)
motor(S+18,S+56,-11,1.,.6,.4);p(F+'tire_skid-1',S+44,-20,.8,0,cut=11);p(F+'gasp-1',S+50,-6,1.,-.2);neon(S+55,-8);p(Q+'doorOpen_2',S+58,-10,1.1,.1)
p(Q+'cloth4',S+66,-11,1.,-.2);[step(S+74+i*7,-9,-.1) for i in range(3)];ba(36,S+70,-7);ba(39,S+77,-7);ba(43,S+84,-7);wah(S+97,-11,.8,4,.1);wah(S+102,-11,.72,4,.1)
p(Q+'cloth2',S+103,-12,1.3);ton(63,S+110,5,-14);p(G+'pop-5',S+119,-11,1.4);p(G+'leaves-5',S+122,-7,1.5);vi(79,S+121,-12);vi(82,S+125,-12);vi(87,S+129,-11)
knips(S+134,3,.05);vi(84,S+136,-9);vi(91,S+139,-10);ba(48,S+134,-3);wah(S+141,-12,1.2,3,-.1);pof(S+145,-10,.1,1.3);step(S+150,-9,.1);p(Q+'doorClose_1',S+153,-7,1.1,.1);neon(S+156,-12);motor(S+157,S+196,-9,.95,.4,.5)
for i,n in enumerate((79,82,87,91)): vi(n,S+160+i*8,-13);ba((48,52,55,57)[i],S+160+i*8,-7)
# 11
S=K_
for i in range(6): ba((48,55,52,57,53,55)[i],S+i*12,-7);be(S+6+i*12,-21);sw(S+8+i*12,-24);i<4 and step(S+3+i*12,-12,.3)
for f,n in((0,79),(8,82),(12,84),(24,87),(36,86),(44,84),(48,82),(60,79),(68,76)): vi(n,S+f,-10)
p(F+'snore-1',S+44,-17,1.3,-.4,cut=30,fade=.3,frm=.72);p(F+'snore-2',S+66,-12,.95,0,cut=30,fade=.3,frm=.15)
ba(48,S+92,-3);ba(55,S+92,-6);vi(84,S+92,-8);vi(88,S+92,-10);vi(91,S+92,-10);p(U+'glass_001',S+92,-12,1.)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.06,.13,.4);print('loudness',lu);print(lv)
