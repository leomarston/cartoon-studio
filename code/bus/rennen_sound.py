"""python3 rennen_sound.py <folder with the sounds> <silent film> <film with sound>
A chase has a bass that runs. It stops where somebody waits, where nobody weighs anything, and when he gets off"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../pen'))
from foley import *
U='interface-sounds/';Y='sci-fi-sounds/';N=2154;m=Mix(sys.argv[1],N,44);p=m.p;R=m.R
S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14,S15,S16,S17,S18,S19,S20,S21,S22=0,86,156,196,306,380,474,530,626,798,870,994,1084,1160,1226,1274,1414,1488,1588,1740,1832,2004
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
def schwarz(a,b,db=-13.,r=.8,**k): lauf(a,b,Y+'spaceEngineLarge_003',db,r,**k);lauf(a,b,F+'generator-1',db-8,.6,**k)
def quietsch(f,db=-8.,r=1.,x=0.,n=2,cut=None): p(F+'tire_skid-%d'%n,f,db,r,x,cut=cut,fade=.08)
def krach(f,db=0.,x=0.,r=1.): p(I+'impactMetal_heavy_00%d'%R.randrange(5),f,db-3,.8*r,x);p(I+'impactPlate_heavy_00%d'%R.randrange(5),f,db-3,.8*r,x);p(I+'impactSoft_heavy_001',f,db,.9*r,x);p(G+'ground_slam-2',f,db-2,r,x);p(G+'drum-5',f,db-2,.9*r,x)
def vorbei(f,x0=-.8,db=2.): p(G+'whoosh-4',f-3,db,.62,x0);p(G+'whoosh-2',f-1,db-2,.7,-x0);p(Y+'thrusterFire_000',f-2,db-9,1.1,0,cut=14,fade=.3,fin=.05);p(G+'airplane-2',f-3,db-6,1.6,0,cut=12,fade=.2,fin=.08)
RIFF=(38,38,45,38,41,38,45,48, 38,38,45,38,43,41,40,37)
def jagd(a,b,db=-3.,st=4.5,o=0,blech=(),t0=0):
    """the bass runs, the rest runs after it"""
    f=a;i=t0
    while f<b-1:
        n=RIFF[i%16]+o;ba(n,f,db if i%2==0 else db-3);i%2==1 and be(f,db-13);i%4==0 and p(G+'drum-5',f,db-6,1.15,0,cut=5);i%4==2 and (p(G+'drum-3',f,db-7,1.35,.1),p(G+'clap-1',f,db-15,1.2,.1));i%16 in(14,15) and p(G+'drum-3',f+2.2,db-10,1.5,.1);f+=st;i+=1
    for f,n,l in blech: ton(n,f,l,db-6,.2);ton(n-5,f,l,db-10,-.2)
# 1  a night, a lamp, an old lady
lauf(S1,S2+4,G+'crickets-1',-25,1.);neon(S1+2,-20);p(F+'snore-1',S1+0,-14,1.35,-.05,cut=14,fade=.2,frm=.7);p(G+'pop-5',S1+14,-15,1.4)
for i,(n,f) in enumerate(((74,16),(77,24),(81,32),(79,42),(77,50),(74,58))): vi(n,S1+f,-12)
[ba(n,S1+f,-10) for n,f in((38,16),(45,32),(43,50))];p(Q+'cloth4',S1+38,-10,1.2);wagen(S1+30,S2,-24,(.7,.95),fi=1.);p(G+'bicycle_bell-1',S1+48,-22,1.) if 0 else None
for f in(44,54): p(I+'impactSoft_medium_001',S1+f,-18,1.5)
p(U+'drop_002',S1+53,-15,1.5);p(U+'tick_002',S1+61,-18,1.)
# 2  something's behind us
wagen(S2,S2+44,-13,.95);wagen(S2+44,S3,-19,.95);p(G+'whoosh-4',S2+35,-11,.8);p(U+'switch_003',S2+47,-3,.7);p(I+'impactBell_heavy_000',S2+47,-9,.5);p(Y+'spaceEngineLarge_000',S2+47,-9,.6,0,cut=18,fade=.3,fin=.1);ton(38,S2+48,18,-10);ton(39,S2+48,18,-13,-.2);p(G+'roar-4',S2+60,-6,.7);schwarz(S2+58,S3,-9,(.6,1.2))
# 3
wagen(S3,S4,-20,.95);p(U+'drop_003',S3+12,-9,1.7);p(G+'pop-5',S3+13,-11,1.1);schwarz(S3+4,S4,-17,(.8,1.2),fi=.4);p(U+'tick_002',S3+29,-14,.8);ba(38,S3+29,-7)
# 4  side by side
wagen(S4,S4+100,-15,1.);schwarz(S4,S4+100,-14,.95);p(G+'whoosh-4',S4+18,-7,.7,.4);quietsch(S4+25,-15,.9,.4)
for f in(38,48): p(G+'roar-5',S4+f,-9,.8,.4)
p(U+'tick_002',S4+43,-10,1.2,-.4);p(U+'drop_003',S4+46,-9,1.4,-.4);ba(38,S4+40,-7);ba(39,S4+48,-7);ba(40,S4+56,-7);p(G+'whoosh-3',S4+61,-8,1.,.4)
krach(S4+66,2);quietsch(S4+67,-7,1.1,-.4);p(F+'trumpet-1',S4+66,-9,.9,-.2,cut=6,fade=.05,tv=True);jagd(S4+75,S4+110,-6,blech=((S4+93,62,8),));p(U+'tick_002',S4+77,-12,.9,-.4)
wagen(S4+98,S5,-9,1.3);schwarz(S4+98,S5,-9,1.3);vorbei(S4+107)
# 5  inside
for f in(2,14-.0): f<14 and step(S5+f,-9,-.3)
step(S5+9,-9,-.2);p(U+'pluck_001',S5+4,-12,1.);krach(S5+14,1);[p(I+'impactTin_medium_00%d'%(i%4),S5+15+i*1.9,-13-i,1.4+.1*i,.4-.2*i) for i in range(6)];hui(S5+14,-3,1.1);p(F+'gasp-2',S5+15,-7,1.3);p(I+'impactMetal_light_001',S5+21,-1,.9);p(I+'impactBell_heavy_002',S5+21,-9,1.2)
for i in range(3): hui(S5+22+i*3,-7,1.3+.1*i,.3*(-1)**i)
p(F+'tire_skid-3',S5+28,-9,1.1);hui(S5+31,-1,.8);lauf(S5+30,S6,G+'wind-1',-11,1.3);wagen(S5,S6,-17,1.05);jagd(S5+30,S6,-4,t0=8)
for i in range(16): p(Q+'cloth%d'%(1+i%4),S5+32+i*2.6,-14,1.6,-.2)
# 6  nobody
wagen(S6,S6+30,-19,1.);p(Q+'cloth4',S6+3,-10,1.);p(I+'impactGlass_light_001',S6+8,-9,.8,-.2);p(I+'impactGlass_light_003',S6+9,-9,.8,.2);p(G+'squish-3',S6+8,-12,1.6);[ba(n,S6+f,-7) for n,f in((38,12),(39,20))]
schwarz(S6+30,S6+66,-10,.8);p(G+'whoosh-4',S6+30,-9,.7);[p(Q+'creak2',S6+30+f,-10,.8+.1*i,0,cut=8) for i,f in enumerate((4,12,20))];p(U+'switch_003',S6+42,-3,.6,.4);p(G+'lever-1',S6+42,-5,.8,.4);p(G+'spring-5',S6+34,-15,1.6);p(Q+'creak1',S6+50,-6,1.,0,cut=14);ton(38,S6+32,30,-13);ton(44,S6+32,30,-16,-.2)
p(F+'gasp-1',S6+68,-4,1.2);p(G+'spring-5',S6+68,-4,1.3);wah(S6+69,-4,1.1,14);p(U+'drop_003',S6+68,-5,1.9);p(I+'impactSoft_medium_002',S6+71,-6,1.4);wagen(S6+66,S7,-19,1.)
# 7  he has time
wagen(S7,S7+36,-19,1.);[(p(I+'impactWood_medium_00%d'%i,S7+f,-6,1.5),p(G+'twig_snap-1',S7+f,-5,.9+.1*i)) for i,f in((0,10),(1,20))];p(Q+'cloth3',S7+27,-9,.8);p(G+'lever-1',S7+32,-2,1.);ba(38,S7+10,-7);ba(38,S7+20,-7)
p(G+'car_start-1',S7+33,-4,1.35,0,cut=22,fade=.3);hui(S7+36,0,.7);wagen(S7+36,S8,-7,(1.1,1.6));quietsch(S7+36,-7,1.,0,3);jagd(S7+37,S8,-3)
# 8  and she waits
lauf(S8,S8+20,G+'crickets-1',-24,1.);[p(I+'impactGlass_light_00%d'%(i%5),S8+8+i*2.1,-24+.7*i,1.6,.3) for i in range(7)];lauf(S8+4,S8+20,Y+'spaceEngineLow_003',-16,1.,fi=.6);vi(74,S8+2,-14);vi(77,S8+9,-14)
vorbei(S8+21,-.8,4);vorbei(S8+24,-.8,1);p(G+'whoosh-5',S8+22,0,.8)
for i in range(11): u=1-(1-i/11)**1.6;p(G+'whoosh-2',S8+24+38*(i/11)**1.5,-8-.6*i,1.7-.08*i,.5*(-1)**i)
p(G+'paper-2',S8+30,-13,1.);p(G+'leaves-2',S8+26,-12,1.2);[p(U+'drop_003',S8+30+i*4,-13,2.-.12*i,0) for i in range(9)];pof(S8+66,-6,0,.9);p(I+'impactSoft_medium_002',S8+66,-7,1.4);p(G+'pop-5',S8+74,-14,1.3);p(G+'pop-5',S8+82,-14,1.1);ba(38,S8+74,-9);vi(77,S8+84,-15);vi(74,S8+90,-15);lauf(S8+66,S9,G+'crickets-1',-24,1.)
# 9  round the town
wagen(S9,S10,-14,1.2);schwarz(S9,S10,-14,1.1);jagd(S9,S10,-2,blech=((S9+18,69,7),(S9+36,65,5),(S9+41,67,5),(S9+45,69,12),(S9+72,62,6),(S9+81,65,6),(S9+90,69,14),(S9+114,74,8),(S9+126,72,8),(S9+135,69,10),(S9+148,74,18)))
p(G+'whoosh-4',S9,-5,.8)
for f,r in((8,1.),(27,.9),(40,1.1),(68,1.2),(78,1.),(88,1.1),(99,.95)): quietsch(S9+f,-9,r,.4*(-1)**int(f),1 if f%2 else 2)
krach(S9+18,0);[krach(S9+114+f,-7,0,1.3) for f in(2,16,32)];[p(I+'impactMetal_light_00%d'%(i%5),S9+114+i*3,-12,1.2+.1*(i%3),.2) for i in range(11)];p(F+'frying_sizzle-1',S9+114,-9,1.8,0,cut=34,fade=.1);p(F+'tire_skid-4',S9+147,-5,1.05,0,cut=26,fade=.2)
for f in(66,100): p(G+'roar-5',S9+f,-8,.8,0)
# 10
lauf(S10,S10+14,G+'crickets-1',-25,1.);p(U+'drop_002',S10+4,-14,1.4);vi(74,S10+1,-15);p(I+'impactMetal_light_002',S10+9,-13,1.6,.2);lauf(S10+3,S10+14,Y+'spaceEngineLow_003',-16,1.1,fi=.4)
vorbei(S10+13,-.8,4);vorbei(S10+16,-.8,1);p(I+'impactBell_heavy_002',S10+15,-8,1.4,.2);lauf(S10+16,S10+58,G+'wind-1',-12,1.4,fo=.5)
for i in range(14): p(Q+'cloth%d'%(1+i%4),S10+17+i*2.8,-12-.3*i,1.7,.2)
p(G+'spring-2',S10+17,-14,1.2,.2);pof(S10+59,-3,.2,.7);p(I+'impactWood_medium_001',S10+60,-4,1.);p(U+'drop_002',S10+66,-15,1.3)
# 11  no road
wagen(S11,S11+15,-10,(1.2,1.5));schwarz(S11,S11+13,-10,(1.1,1.4));jagd(S11,S11+11,-2,blech=((S11+9,74,5),));hui(S11+12,-1,.7);p(G+'whoosh-1',S11+14,-3,.6)
lauf(S11+16,S11+96,G+'wind-2',-17,1.,fi=.4,fo=.3)
for i,(n,f) in enumerate(((86,18),(81,25),(77,32),(79,39),(74,46),(81,53),(86,60),(84,67),(81,74),(77,81),(74,86))): vi(n-0,S11+f,-9)
for f,n in((18,50),(39,46),(60,43),(81,45)): ba(n,S11+f,-8)
[p(I+'impactPlate_light_00%d'%(i%5),S11+58+i*8,-21,1.8,.3*(-1)**i) for i in range(4)];p(G+'pop-5',S11+74,-15,1.4);p(U+'drop_003',S11+90,-10,.8)
p(G+'whoosh-3',S11+95,-3,.7);krach(S11+101,3,-.3,.85);krach(S11+103,1,.3,.8);p(G+'thunder-1',S11+101,-12,1.3,0,cut=20,fade=.3);p(G+'spring-5',S11+103,-9,.5);quietsch(S11+108,-8,1.);wagen(S11+101,S12,-12,1.2);schwarz(S11+103,S12,-12,1.1);jagd(S11+108,S12,-3,t0=12)
# 12  the tunnel: everything twice
wagen(S12,S13,-12,1.25);schwarz(S12,S13,-11,1.15);jagd(S12,S12+78,-2,blech=((S12+20,62,5),(S12+26,65,5),(S12+32,69,5),(S12+38,74,12)))
for i in range(20): p(G+'whoosh-2',S12+i*4,-17,1.5,.5*(-1)**i)
quietsch(S12+21,-9,.8,-.3,3);p(G+'whoosh-4',S12+28,-5,.8)
for f in(58,66): p(I+'impactMetal_heavy_00%d'%(f%5),S12+f,-3,1.2);p(I+'impactPlate_heavy_001',S12+f+1,-5,1.5);p(G+'spring-3',S12+f+1,-9,1.2)
p(G+'roar-3',S12+74,0,.8);p(G+'whoosh-4',S12+79,1,.5);p(G+'roar-2',S12+77,-2,.7,0,cut=16,fade=.1)
# 13  the brakes
schwarz(S13,S13+30,-10,(1.2,.8));wagen(S13+10,S13+40,-12,(1.2,.8),fi=.4);p(F+'tire_skid-4',S13+6,-1,.9,.4,cut=30,fade=.25);p(F+'tire_skid-4',S13+25,0,1.12,-.3,cut=22,fade=.12,frm=1.);p(F+'tire_skid-3',S13+34,-5,.8,0);p(G+'hiss-1',S13+46,-3,.8,-.2,cut=20,fade=.4);p(I+'impactPlate_medium_002',S13+46,-6,.7);p(Q+'creak1',S13+49,-9,.6,0,cut=12);jagd(S13,S13+26,-3)
lauf(S13+46,S14,G+'wind-3',-19,.8,fi=.6);p(I+'impactTin_medium_001',S13+60,-13,1.3,.3);[p(I+'impactTin_medium_001',S13+60+i*2.6/(1+.1*i),-14-2*i,1.3+.1*i,.3) for i in range(1,5)]
# 14  eye to eye
for f,n in((0,38),(12,41),(24,37)): p(G+'whoosh-4',S14+f,-6,1.2);p(I+'impactSoft_heavy_002',S14+f+4,-1,.8);p(G+'drum-5',S14+f+4,0,.7);ton(n+12,S14+f+4,(62-f if f==24 else 11),-9)
p(G+'heartbeat-1',S14+34,-3,.9);p(G+'heartbeat-1',S14+50,-2,.9);schwarz(S14,S14+10,-14,.6);[p(U+'tick_002',S14+f,-13,.8) for f in(33,38)];p(Q+'creak2',S14+46,-12,1.7,0,cut=6)
# 15  he gets off
p(Q+'doorOpen_2',S15-3,-7,.9);p(G+'hiss-2',S15-3,-10,1.,0,cut=10,fade=.3);lauf(S15,S17,G+'wind-3',-21,.8)
for f in(9,21): p(I+'footstep_concrete_00%d'%(f%5),S15+f,2,.6);p(I+'impactSoft_heavy_003',S15+f,-2,.8);p(G+'drum-5',S15+f,-5,.7)
for f in(42,): p(I+'footstep_concrete_001',S15+f,-1,.7)
# 16  it roars
f=S16+2;i=0
while f<S16+35: p(I+'footstep_concrete_00%d'%(i%5),f,-3,.75,-.3);ba((38,45)[i%2],f,-9);f+=7.5;i+=1
schwarz(S16,S16+44,-9,.6);[p(G+'steam_whistle-1',S16+2+k*9,-24,.8,.3,cut=6,fade=.2) for k in range(5)];p(G+'breath-1',S16+42,1,.45,.2,cut=9,fade=.1)
p(G+'roar-2',S16+50,4,.72,.2,cut=48,fade=.4);p(G+'roar-3',S16+51,3,.60,.2,cut=46,fade=.4);p(G+'roar-1',S16+52,0,.9,.1,cut=42,fade=.3);p(G+'thunder-1',S16+50,-5,.9,0,cut=44,fade=.4);p(G+'car_horn-1',S16+51,-9,.34,.2);lauf(S16+50,S16+96,G+'wind-1',-3,1.4,fi=.1,fo=.4);krach(S16+50,-3)
for i in range(14): p(Q+'cloth%d'%(1+i%4),S16+53+i*3,-9,1.5,-.4)
p(I+'impactPlate_heavy_002',S16+97,-6,.8,.2);p(U+'tick_002',S16+110,-9,.8,.3);p(U+'tick_002',S16+126,-9,.8,.3)
for f in(116,121): knips(S16+f,2,-.1)
# 17
p(G+'pop-5',S17+2,-13,1.3);p(Q+'cloth4',S17+14,-9,1.1);p(I+'impactSoft_medium_002',S17+22,-5,1.6);p(G+'pop-1',S17+22,-9,1.);p(Q+'cloth3',S17+32,-10,1.3);p(U+'pluck_001',S17+38,-3,2.6);p(G+'spring-3',S17+38,-14,2.);p(Q+'cloth2',S17+46,-7,1.);ba(45,S17+50,-6);ba(38,S17+58,-6)
# 18  oh
[p(U+'tick_002',S18+f,-9,.7) for f in(6,12)];[p(Q+'creak2',S18+f,-11,.9,x,cut=5) for f,x in((17,-.3),(24,.3))];wah(S18+31,-13,.5,9);p(G+'hiss-1',S18+36,-11,1.,0,cut=16,fade=.4);p(Q+'creak1',S18+32,-9,.55,0,cut=18)
for i,(n,f) in enumerate(((74,34),(72,42),(69,50))): vi(n,S18+f,-12)
p(Q+'creak3',S18+65,-4,.8);p(Q+'creak2',S18+74,-4,.7);p(Q+'creak1',S18+83,-2,.6,0,cut=14);p(Q+'doorOpen_1',S18+92,-9,.7)
# 19  nobody has ever sat here
for i in range(5): step(S19+3+i*8.6,-5,.3-.1*i,.85);i%2 and p(Q+'creak2',S19+5+i*8.6,-15,.7,0,cut=6)
p(G+'spring-2',S19+44,-24,.7) if 0 else None
for i,(n,f) in enumerate(((69,8),(72,20),(77,32),(76,46),(72,58),(69,72),(70,86),(74,100),(77,112),(76,122))): vi(n,S19+f,-12);i%2==0 and ba((41,45,46,43,41)[i//2],S19+f,-9)
p(Q+'cloth1',S19+60,-8,.8,-.2,cut=12);p(G+'breath-2',S19+80,-16,1.2,0,cut=8,fade=.2);p(Q+'cloth4',S19+98,-13,1.);p(Q+'cloth3',S19+120,-9,.9);p(I+'impactSoft_medium_001',S19+127,-3,.8);p(G+'spring-5',S19+128,-11,.8);p(Q+'creak2',S19+129,-7,1.2,0,cut=8);p(G+'pop-5',S19+140,-13,1.2)
# 20  then something happens to it
p(U+'drop_003',S20+10,-2,1.6);p(G+'pop-4',S20+11,-6,1.1);p(I+'impactBell_heavy_004',S20+12,-14,1.6);p(U+'tick_002',S20+24,-10,1.)
for i,n in enumerate((65,69,72,77,81,84,89)): vi(n,S20+20+i*3.6,-10+.6*i)
[p(G+'spring-5',S20+34+k*7,-10,1.1+.1*k) for k in range(2)]
for i in range(6): f=S20+48+2+(230*i+230)/2300*24;p(U+'switch_003',f,-5,1.+.08*i,-.4+.15*i);vi((77,79,81,82,84,89)[i],f,-7,-.4+.15*i)
p(G+'magic-1',S20+50,-13,1.,0,cut=30,fade=.3);p(Y+'forceField_000',S20+50,-20,1.4,0,cut=24,fade=.3) if 0 else None
for k in range(3): pof(S20+76+k*8.7*.0+k*8.7,-7,0,.7);p(I+'impactPlate_light_002',S20+76+k*8.7,-10,.9);ba((41,48,53)[k],S20+76+k*8.7,-4)
p(G+'car_horn-1',S20+77,-7,1.2);wagen(S20+72,S21,-19,1.1,fi=.4)
# 21  morning
p(G+'bird-5',S21+2,-13,1.,-.5);p(G+'bird-3',S21+20,-14,1.,.5);p(G+'bird-5',S21+60,-17,1.1,.5);p(F+'snore-1',S21+4,-13,1.35,0,cut=24,fade=.3,frm=.7)
wagen(S21,S21+28,-16,(1.1,.8),x=-.3);wagen(S21,S21+28,-16,(1.2,.9),x=.3);quietsch(S21+18,-8,1.1,-.4,1);quietsch(S21+20,-8,1.3,.4,1);p(G+'hiss-1',S21+27,-10,1.,0,cut=12,fade=.3)
p(G+'car_horn-1',S21+31,-3,1.,-.4);p(G+'car_horn-1',S21+35,-3,1.26,.4);p(G+'pop-5',S21+34,-9,1.3)
for f in(46,60,74,81,88): hui(S21+f,-11,1.5);ba((41,45,48,45,48)[(46,60,74,81,88).index(f)],S21+f,-6)
[p(U+'tick_002',S21+f,-10,1.1,x) for f,x in((40,-.4),(52,.4),(84,-.4),(86,.4))];p(G+'whoosh-3',S21+91,-6,1.);p(I+'impactPlate_heavy_003',S21+95,-4,1.1);p(G+'squish-5',S21+96,-2,1.3);p(F+'gasp-3',S21+97,-9,1.3);[p(Q+'creak2',S21+100+i*4,-12,1.+.1*i,0,cut=5) for i in range(4)];p(G+'pop-2',S21+118,-1,1.);hui(S21+117,-6,.9)
p(G+'car_horn-1',S21+104,-12,1.,-.4,cut=3);p(G+'car_horn-1',S21+109,-12,1.26,.4,cut=3)
for i,n in enumerate((77,81,84,89)): vi(n,S21+130+i*3,-9)
[p(G+'spring-5',S21+f,-12,1.3) for f in(131,137,143)];wah(S21+136,-8,.62,10,-.4);p(G+'car_horn-1',S21+138,-8,1.5,.4);p(G+'roar-5',S21+153,-6,.9,-.4);wagen(S21+152,S22,-9,(1.,1.4),fi=.2);[p(I+'impactSoft_medium_00%d'%(i%4),S21+154+i*2.4,-14,1.,-.3) for i in range(7)]
# 22  and who drives?
RIFF=(41,41,48,41,45,41,48,53, 46,46,53,46,48,43,45,47)
vorbei(S22+1,.6,-1);wagen(S22,S22+140,-14,1.3);jagd(S22,S22+127,-1,blech=((S22+0,77,8),(S22+18,72,5),(S22+24,77,5),(S22+30,81,14),(S22+54,77,6),(S22+63,79,6),(S22+72,81,6),(S22+81,84,16),(S22+108,81,6),(S22+117,84,8)))
p(G+'laugh-2',S22+50,-9,1.35,.3,cut=30,fade=.2);p(G+'laugh-2',S22+84,-12,1.35,.3,cut=20,fade=.2);[p(F+'gasp-2',S22+f,-13,1.2) for f in(52,78)];quietsch(S22+40,-11,1.2,0,1);quietsch(S22+92,-11,1.1,0,2)
[p(I+'impactPlate_light_00%d'%(i%5),S22+46+i*5,-20,1.7,.3) for i in range(12)];p(G+'car_horn-1',S22+126,-4,1.26,.2,cut=4);p(G+'car_horn-1',S22+130,-3,1.26,.2)
for n in(65,69,72,77): vi(n,S22+144,-11)
ba(41,S22+144,-2);pof(S22+144,-6,0,.9);p(G+'drum-5',S22+144,-3,1.)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.06,.13,.4);print('loudness',lu);print(lv)
