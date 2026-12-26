"""python3 samt_sound.py <folder with the sounds> <silent film> <film with sound> <samt_music.wav out of samt_noten.py>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1928;m=start(sys.argv[1],N,55);A1,A2,A3,B1,B2,B3,C1,C2,C3,C4,D1,D2,D3,D4,D5,E1,E2,E3,E4,F1,F2,F3,F4,G1_,G2_=0,74,202,300,356,422,470,516,618,684,762,846,898,970,1038,1102,1170,1218,1342,1434,1460,1494,1606,1702,1860
def pfote(f,db=-14.,x=0.,r=1.3): p(I+'footstep_carpet_00%d'%R.randrange(5),f,db,r*R.uniform(.92,1.08),x)                        # you don't hear him. almost
def ziegel(f,db=-12.,x=0.): p(I+'footstep_concrete_00%d'%R.randrange(5),f,db,1.4*R.uniform(.92,1.08),x,cut=4);p(I+'impactPlate_light_00%d'%R.randrange(5),f,db-9,.9,x,cut=5)
def stoff(f,db=-12.,x=0.,r=1.2): p(Q+'cloth%d'%(1+int(f)%4),f,db,r,x)
def nadel(f,db=-8.,x=-.1,r=1.): p(I+'impactMetal_light_00%d'%(int(f)%5),f,db,2.3*r,x,cut=5);p(U+'click_003',f,db-4,1.5*r,x)
def ting(f,db=-2.,x=.05,r=1.): p(Q+'knifeSlice',f-1,db-5,1.2*r,x);p(I+'impactMetal_light_00%d'%(int(f)%5),f,db,1.5*r,x);p(I+'impactMetal_medium_00%d'%(int(f)%5),f,db-4,1.7*r,x)
def snick(f,db=-3.,x=.2): p(Q+'drawKnife1',f,db,1.6,x,cut=9);p(Q+'knifeSlice',f+1,db-3,1.4,x);p(U+'glass_001',f+2,db-10,1.9,x)
def zupf(f,r=1.,db=-7.,x=-.2): p(U+'pluck_001',f,db,.6*r,x);p(U+'pluck_002',f,db-4,.5*r,x)
def rumms(f,db=0.,x=0.,r=1.): p(I+'impactSoft_heavy_00%d'%(int(f)%5),f,db,.7*r,x);p(I+'impactPunch_medium_00%d'%(int(f)%5),f,db-3,.8*r,x);p(Y+'lowFrequency_explosion_000',f,db-6,1.1*r,x,cut=20,fade=.5)
def nacht(a,b,db=-31.): lauf(a,b,G+'wind-4',db,.7,fi=.3,fo=.3)
def summt(a,b,db=-32.): lauf(a,b,F+'fridge-1',db,1.5,fi=.2,fo=.2)
def schnurr(a,b,db=-17.,x=.2): [p(Q+'creak2',f,db,.35,x,cut=2.4) for f in np.arange(a,b,2.1)];lauf(a,b,F+'generator-1',db-9,.5,fi=.2,fo=.2,x=x)     # a door that creaks very slowly, over and over
def laser_(f,db=-10.,x=0.,r=1.): p(Y+'laserSmall_00%d'%(int(f)%5),f,db-3,.5*r,x,cut=8);p(U+'switch_003',f,db,1.2*r,x)
# what he's after
[laser_(f,-9,x,r) for f,x,r in((8,-.5,1.),(12,.6,1.1),(15,0,.95),(18,.1,1.2),(20,0,1.05),(22,.5,1.3))];lauf(8,A3,Y+'forceField_000',-33,.6,fi=.2,fo=.4);summt(0,B1,-30);hui(A1+36,-9,.8);stoff(A1+46,-9);p(Q+'creak3',A1+48,-17,.7);p(U+'drop_003',A1+52,-13,1.3);p(U+'glass_001',A1+27,-13,1.5,.3)
# how he gets there
for f,r in((A2+21,1.2),(A2+41,1.1),(A2+62,1.3),(A2+106,1.2)): hui(f,-6,r);stoff(f+1,-11)
[pfote(A2+f,-8) for f in(25,26,46,47,84,85,112,113)];hui(A2+76,-9,1.);p(I+'impactSoft_medium_001',A2+84,-7,1.);p(U+'click_003',A2+116,-4,.8,.2);p(I+'impactWood_light_001',A2+116,-6,1.8,.2)
# a fair exchange
hui(A3+6,-12,1.2);p(U+'glass_001',A3+13,-9,.9,.1);p(Q+'creak3',A3+17,-15,1.4,.1);p(I+'impactPlate_light_001',A3+17,-13,1.5,.1);stoff(A3+27,-13);p(I+'impactPlate_light_002',A3+34,-9,2.,.1);p(U+'glass_001',A3+43,-7,1.6);p(U+'glass_001',A3+46,-10,2.);p(Q+'cloth2',A3+50,-11,1.5);p(I+'impactWood_light_002',A3+60,-10,1.8,.1);p(I+'impactPlate_light_001',A3+71,-5,1.2,.1);p(U+'glass_001',A3+72,-8,1.1,.1);hui(A3+76,-13,1.5);pfote(A3+89,-10);hui(A3+92,-1,1.5);p(G+'whip-1',A3+93,-9,1.4)
# the way home, and only because he can
nacht(B1,B3,-29);t=B1
[(pfote(f,-9,.1),pfote(f+1.3,-11,.1),i%2 and ziegel(f,-17,.1)) for i,f in enumerate(np.r_[np.arange(B1,B1+11,3.67),np.arange(B1+19,B1+38,3.67),np.arange(B1+46,B1+56,3.67)])];hui(B1+11,-6,1.);ziegel(B1+19,-9);hui(B1+38,-6,1.1);ziegel(B1+46,-9);hui(B2+3,-7,1.2);p(I+'impactMetal_medium_003',B2+6,-9,1.3);[p(Q+'creak1',B2+f,-14,1.5,.1*(-1)**i,cut=5) for i,f in enumerate((7,12,17))];[hui(B2+f,-6,1.+.1*i,.4*(-1)**i) for i,f in enumerate((8,12,16,19))];[hui(B2+24+i*5,-9,1.4-.08*i,.3-.15*i) for i in range(4)];ziegel(B2+44,-7,-.1);p(Q+'creak3',B2+46,-15,1.3);p(Q+'creak3',B2+52,-17,1.4);p(U+'glass_001',B2+58,-9,1.7,-.1)
hui(B3+2,-4,.8);p(I+'impactMetal_medium_001',B3+8,-6,.8);p(G+'lever-2',B3+8,-10,1.2);p(Q+'creak3',B3+12,-14,1.1);hui(B3+26,-10,1.7);p(U+'glass_001',B3+31,-16,2.);p(I+'impactPlate_light_002',B3+38,-9,2.);p(U+'glass_001',B3+40,-8,1.7)
# somebody's still up
nacht(C1,D1,-32);summt(C1,C4+78,-33)
for f in(C1+12,C1+22,C1+32): nadel(f,-3,-.1);nadel(f+2.5,-5,-.05,1.15);p(I+'footstep_carpet_001',f+7,-13,1.6,.15)
for i,(a,l) in enumerate(((0,14),(32,9),(56,7),(75,5))): nadel(C2+a+1,-5,-.2);nadel(C2+a+3,-7,-.2,1.15);p(I+'footstep_carpet_002',C2+a+l*.6,-9,1.5)
p(U+'drop_002',C2+20,-15,1.4);p(U+'drop_002',C2+27,-13,1.1);hui(C2+44,-15,1.5);p(U+'drop_002',C2+51,-12,1.2);hui(C2+65,-9,1.6);p(I+'impactPunch_medium_001',C2+68,-4,1.4);p(G+'clap-1',C2+68,-6,1.3);[p(U+'drop_002',C2+a,-13,.8+.04*i) for i,a in enumerate((80,84,88))]
# and there he goes
[stoff(C3+4+i*3.7,-13,.1*(-1)**i,1.7) for i in range(6)];p(Q+'creak3',C3+24,-11,1.2);hui(C3+27,-3,1.4);p(I+'impactMetal_light_002',C3+27,-9,.9);hui(C3+32,0,.9);rumms(C3+36,-3,.1,1.2);p(I+'impactSoft_medium_002',C3+37,-6,1.3);[(stoff(C3+38+i*3.1,-8,.2*(-1)**i,1.4),pfote(C3+39+i*3.1,-9,.2*(-1)**i)) for i in range(9)];[nadel(C3+f,-12,-.3) for f in np.arange(4,64,5.)]
# nothing happened
schnurr(C4,C4+20);nadel(C4+20,0,-.2);p(U+'pluck_001',C4+21,-9,1.);p(Q+'cloth1',C4+21,-9,.9);p(U+'drop_003',C4+28,-9,1.2);hui(C4+37,-4,1.3);[pfote(C4+f,-8,.2) for f in(41,43)];stoff(C4+40,-9);[pfote(C4+58+i*5,-11,.2+.03*i) for i in range(4)];[nadel(C4+f,-13,-.3) for f in np.arange(46,78,5.)]
# over all of it
nacht(D1,E1+53,-29)
[(pfote(f,-9),pfote(f+1.3,-11),i%2 and ziegel(f,-17)) for i,f in enumerate(np.r_[np.arange(D1,D1+8,3.67),np.arange(D1+17,D1+31,3.67),np.arange(D1+53,D1+58,3.67),np.arange(D1+83,D1+84,3.67)])];hui(D1+8,-6,1.);ziegel(D1+17,-9);hui(D1+31,-7,1.2);[hui(D1+f,-7,1.1,.4*(-1)**i) for i,f in enumerate((36,42,47))];p(I+'impactMetal_medium_003',D1+35,-10,1.3);[zupf(D1+f,1.2,-15) for f in(12,40,46,66)];hui(D1+58,-7,1.2);p(I+'impactMetal_light_003',D1+64,-6,.8);[p(Q+'creak2',D1+65+i*2.4,-9,1.2+.1*i,0,cut=3) for i in range(5)];hui(D1+76,-7,1.2)
# click
p(G+'breath-2',D2+2,-11,1.3);stoff(D2+6,-14);nadel(D2+14,-3,-.4);zupf(D2+15,1.3,-4);p(Q+'cloth4',D2+16,-9,1.3);p(U+'drop_003',D2+20,-12,1.);nadel(D2+32,0,-.4);zupf(D2+33,1.,-2);hui(D2+33,0,1.1,-.2);rumms(D2+38,-2,-.1,1.2);ziegel(D2+38,-3,-.1);p(I+'impactPlate_medium_001',D2+40,-10,1.)
# it makes a sound
[(zupf(D3+f,r,-3),hui(D3+f-2,-17,1.8)) for f,r in((12,1.19),(21,1.),(29,.79),(33,.89))];stoff(D3+44,-10);p(G+'chop_food-3',D3+49,-4,1.2);p(U+'pluck_001',D3+55,2,.5);p(G+'spring-3',D3+55,-2,1.2);[p(U+'pluck_002',D3+55+i*1.4,-6-i*1.2,.6 if i%2 else .63) for i in range(13)]
# running
[(pfote(f,-6,.3),ziegel(f+.8,-13,.3)) for f in np.arange(D4,D4+28,1.7)];lauf(D4,D4+28,Q+'creak1',-15,1.1,fi=.2,fo=.05);p(I+'impactMetal_light_001',D4+12,-13,.7);[nadel(D4+29+i*4,-3,-.1,1.+.1*(i%2)) for i in range(4)];[(pfote(f,-4,.1),ziegel(f+.8,-10,.1)) for f in np.arange(D4+44,D4+68,1.7)];lauf(D4+44,D4+68,Q+'creak1',-11,(1.1,1.6),fi=.1,fo=.05);lauf(D4+44,D4+68,G+'dig-1',-19,1.3,fi=.1,fo=.1)
# he only has to let go
lauf(D5,D5+53,Q+'creak1',-23,.9,fi=.2,fo=.05);p(U+'drop_002',D5+6,-12,1.);p(U+'confirmation_001',D5+12,-15,1.2);hui(D5+20,-11,1.3);p(Q+'creak3',D5+31,-9,1.5);p(U+'drop_003',D5+37,-13,.9);p(U+'drop_003',D5+42,-12,.7);stoff(D5+47,-5,0,1.);p(I+'impactSoft_medium_001',D5+48,-7,1.2);schnurr(D5+48,D5+53,-12);zupf(D5+53,.8,0);hui(D5+53,4,1.3,-.3);p(G+'whip-1',D5+54,-3,1.1,-.3);pof(D5+57,-13)
# all the way back
f=E1;s=2.6
while f<E1+18: nadel(f,-3,.2*(-1)**int(f),1.+.02*(f-E1));f+=s;s=max(1.1,s*.93)
[hui(E1+a,0,r,-.2) for a,r in((18,1.3),(28,1.2),(41,1.1))];p(I+'impactMetal_heavy_001',E1+22,-2,1.4);[p(Q+'creak2',E1+23+i*1.4,-8,1.6-.05*i,cut=2) for i in range(4)];p(I+'impactMetal_medium_002',E1+31,-3,1.1);[hui(E1+31+i*2.2,-3,1.1+.1*i,.5*(-1)**i) for i in range(4)];p(I+'impactPlate_heavy_002',E1+45,1,.9);p(I+'impactPlank_medium_002',E1+45,1,.8);p(Y+'explosionCrunch_002',E1+45,-2,1.1);[p(I+'impactMining_00%d'%(i%5),E1+46+i*1.3,-6-i*.7,R.uniform(.8,1.4),.3*(-1)**i) for i in range(8)];hui(E1+53,-1,.8);rumms(E1+58,3,.1,1.);p(I+'impactPlate_heavy_001',E1+58,-7,.7);[p(I+'impactMining_00%d'%(i%5),E1+61+i*2,-13-i,1.2) for i in range(4)]
# now he's angry
nacht(E2,G1_,-32);[nadel(E2+f,-9,-.3) for f in np.arange(2,46,4.5)];p(I+'footstep_carpet_002',E2+6,-9,.9);stoff(E2+10,-10);p(G+'roar-3',E2+12,-9,1.5,.2,cut=16,fade=.3);snick(E2+17,-1);snick(E2+21,0,-.0);p(U+'glass_001',E2+28,-9,1.8);p(G+'roar-5',E2+36,-3,1.7,.2,cut=12,fade=.3);p(G+'hiss-1',E2+36,-5,1.5,.2,cut=11,fade=.3)
# she still doesn't look
p(G+'hiss-1',E3+4,-8,1.6,.2,cut=8,fade=.3);hui(E3+4,1,1.1,.3);p(Q+'creak3',E3+8,-10,1.);p(Q+'cloth1',E3+8,-10,.9);hui(E3+10,3,.9);[pfote(E3+f,-6,-.4) for f in(17,18)];quietsch(E3+17,-16,1.4,-.4,2,8);p(I+'impactPlate_light_001',E3+21,-13,1.,-.4);hui(E3+32,2,1.,-.2);p(G+'whip-1',E3+37,-3,1.);p(Q+'creak3',E3+34,-9,1.2);p(Q+'cloth4',E3+34,-9,.9);[pfote(E3+f,-6,.4) for f in(46,47)];quietsch(E3+46,-16,1.5,.4,2,8)
for i in range(9): ting(E3+58+i*4,1,.05*(-1)**i,(1.,.9,1.12,.95,1.05,.88,1.1,.97,1.2)[i]);hui(E3+56.5+i*4,-6,1.5+.1*(i%3),.2*(-1)**i)
p(U+'drop_003',E3+96,-2,1.5);p(I+'impactWood_light_001',E3+95,-3,1.6);p(U+'drop_002',E3+102,-13,1.3);[pfote(E3+f,-8,.3) for f in(110,112,114)];p(G+'roar-3',E3+111,-12,1.4,.3,cut=10,fade=.3);hui(E3+117,3,1.4,.3)
# one moment
lauf(E4,E4+16,G+'wind-3',-4,(.8,1.8),fi=.1,fo=.02);snick(E4+2,-5);p(G+'roar-5',E4+4,-5,1.4,0,cut=12,fade=.1);p(I+'impactWood_light_002',E4+20,-7,1.5,-.1);p(U+'drop_003',E4+20,-9,1.2,-.1);[p(G+'clock_tick-1',E4+32+i*7,-11,1. if i%2 else .85,.2) for i in range(7)];[p(U+'click_003',E4+30+f,-7,1.,-.2) for f in(8,17,26)];p(U+'drop_002',E4+43,-14,1.2,.2);p(U+'confirmation_001',E4+70,-14,1.1,-.1);hui(E4+78,4,.9,.1);p(G+'whip-1',E4+80,-2,.8);p(G+'roar-5',E4+78,-5,1.4,.1,cut=10,fade=.1)
# she looks up
p(U+'glass_001',F1+8,-5,.8);p(Q+'drawKnife1',F1+9,-6,1.1);p(Y+'lowFrequency_explosion_000',F1+9,-4,.8,0,cut=16,fade=.5)
for i in range(6): f=F2+i*4;ting(f,2,0,.7+.08*i);p(I+'impactPunch_medium_00%d'%(i%5),f,1,.8);p(I+'impactSoft_heavy_00%d'%(i%5),f,1,.7);hui(f+1,-1,1.2+.1*i,.5*(-1)**i);[zupf(f+k*1.2,1.+.1*k,-13) for k in range(3)]
[nadel(F2+24+i*.8,-7,.6*(-1)**i,1.+.02*i) for i in range(13)];p(Q+'cloth1',F2+24,-1,.7);hui(F2+26,-3,.8);p(Q+'cloth3',F3+1,-1,.7);hui(F3+2,-4,.8)
# it fits
p(U+'drop_003',F3+13,-12,1.);p(Q+'cloth4',F3+21,-13,1.8,.1);[p(Q+'cloth4',F3+f,-13,2.1,.1) for f in(31,38)];hui(F3+48,-7,1.3,.1);p(Q+'cloth2',F3+51,-9,1.1,.1);p(U+'drop_003',F3+56,-11,.8,.1);p(Q+'creak3',F3+74,-13,1.,.1);p(Q+'creak1',F3+80,-11,.8,.2,cut=8);hui(F3+86,-7,.8,.2);rumms(F3+92,1,.2,1.);p(I+'impactPlank_medium_002',F3+92,-5,.8,.2);p(I+'impactSoft_medium_001',F3+97,-10,1.,.2);[nadel(F3+f,-15,-.3) for f in np.arange(12,60,8.)]
# that's that
p(Q+'cloth2',F4+3,-12,1.);p(I+'footstep_carpet_001',F4+11,-5,.9,-.1);[p(I+'footstep_carpet_00%d'%(i%5),F4+14+i*4.5,-9,1.1,.02*i) for i in range(3)];p(Q+'cloth1',F4+27,-8,.9,.1);p(Q+'creak3',F4+29,-15,1.,.1);p(U+'glass_001',F4+41,-5,1.3,.1);p(I+'impactPlate_light_002',F4+41,-5,1.7,.1);p(I+'impactWood_light_001',F4+49,-7,1.2,.1);hui(F4+50,-11,1.6,.1);p(I+'impactPlate_light_003',F4+55,-9,1.9,.1);p(U+'glass_001',F4+58,-7,1.6,.1);p(Q+'cloth3',F4+66,-14,1.3,.1);[p(I+'footstep_carpet_00%d'%(i%5),F4+68+i*4.5,-9-i,1.1,.2+.05*i) for i in range(6)];p(U+'switch_003',F4+86,-5,.8,-.2);p(G+'hiss-1',F4+86,-18,1.,-.2,cut=5);p(U+'switch_003',F4+90,-4,.6,-.2)
# a warm room
lauf(G1_,G2_,F+'fridge-1',-31,1.,fi=.3,fo=.1);[p(G+'clock_tick-1',G1_+i*12,-24,1. if i%2 else .88,-.5) for i in range(13)];[p(I+'footstep_carpet_00%d'%(i%5),G1_+2+i*4.5,-9,1.1,-.5+.08*i) for i in range(5)];p(I+'impactSoft_medium_001',G1_+26,-3,.9,-.1);p(Q+'creak2',G1_+27,-9,.7,-.1,cut=6);[p(I+'footstep_carpet_00%d'%(i%5),G1_+36+i*4.5,-9,1.1,-.1+.1*i) for i in range(5)];hui(G1_+43,-9,1.5,.1);p(I+'impactPlate_light_002',G1_+50,-5,1.7,.1);p(U+'glass_001',G1_+51,-7,1.4,.1);p(I+'impactSoft_medium_002',G1_+61,-7,.8,.5);p(Q+'creak3',G1_+61,-11,.8,.5)
p(U+'drop_002',G1_+65,-12,1.);p(U+'drop_002',G1_+73,-12,1.1);[p(Q+'cloth%d'%(1+i%4),G1_+84+i*.5,-7,1.5,-.5+.2*i) for i in range(6)];[p(U+'drop_003',G1_+93,-13,.7+.05*i,-.5+.2*i) for i in range(6)];lauf(G1_+104,G1_+120,I+'footstep_carpet_003',-9,(1.6,1.9),fi=.1,fo=.2,x=.1);lauf(G1_+124,G1_+140,I+'footstep_carpet_003',-9,(1.9,1.6),fi=.1,fo=.2,x=.1);[nadel(G1_+f,-11,.5) for f in np.arange(66,154,6.)]
for i in range(4): schnurr(G1_+140+i*1.3,G2_,-19,-.5+.3*i)
# click, click
nacht(G2_,N,-28);hui(G2_+2,-4,.9);rumms(G2_+8,-7,0,1.3);ziegel(G2_+8,-7);p(Q+'cloth1',G2_+9,-9,.9);[ (nadel(G2_+f,-2,.3),nadel(G2_+f+2.5,-4,.3,1.15)) for f in(27,36,45)];p(U+'drop_002',G2_+29,-11,1.2);p(U+'drop_002',G2_+39,-11,.9);p(U+'drop_002',G2_+49,-10,.7)
m.musik(sys.argv[4],1.,((0,2),(A2,1),(A3,2),(B1,1),(B3,2),(C1,2),(C2,2),(C3,2),(C3+36,1),(C4,2),(D1,1),(D2,2),(D3,2),(D4,2),(D5,2),(E1,2),(E2,2),(E3,2),(E3+58,2),(E3+94,2),(E4,1),(E4+16,2),(F1,1),(F2,1),(F3,3),(F4,1),(G1_,1),(G2_,2),(N,2)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
