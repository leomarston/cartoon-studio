"""python3 neun_sound.py <folder with the sounds> <silent film> <film with sound> <neun_music.wav out of noten.py>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=2093;m=start(sys.argv[1],N,99);A1,A2,B1,B2,B3,B4,B5,B6,C1,C2,C3,C4,C5,D1,D2,D3,D4,D5,D6,E1,E2,E3,E4,E5,F1,F2,F3,F4,G1_,G2_=0,78,132,202,242,329,393,449,511,555,615,681,719,781,845,937,979,1129,1199,1265,1341,1411,1461,1535,1613,1717,1747,1865,1925,2031
def lat(f,db=-9.,x=0.,r=.8): p(I+'footstep_grass_00%d'%R.randrange(5),f,db,r*R.uniform(.92,1.08),x);p(I+'footstep_carpet_00%d'%R.randrange(5),f+.5,db-6,.7*r,x)          # big flat feet
def tapp(f,db=-10.,x=0.,r=1.4): p(I+'footstep_grass_00%d'%R.randrange(5),f,db,r*R.uniform(.92,1.08),x);p(I+'footstep_concrete_00%d'%R.randrange(5),f,db-9,1.7*r,x,cut=3)
def laubs(f,db=-9.,x=0.,r=1.,n=1): [p(G+'leaves-%d'%(1+R.randrange(5)),f+i*3,db-i,r*R.uniform(.9,1.1),x,cut=16,fade=.3) for i in range(n)]
def plopp(f,db=-6.,r=1.,x=0.): p(U+'drop_003',f,db,r,x);p(G+'pop-3',f,db-5,1.3*r,x)
def kugel_(f,db=-3.,x=0.,r=1.): p(I+'impactPlank_medium_00%d'%(int(f)%5),f,db-3,.8*r,x);p(I+'impactSoft_heavy_00%d'%(int(f)%5),f,db,1.1*r,x);p(I+'impactWood_medium_00%d'%(int(f)%5),f,db-6,.9*r,x)
def golf_(f,db=0.,x=0.): p(I+'impactWood_light_001',f,db,1.5,x);p(I+'impactPlate_light_002',f,db-5,2.2,x);p(U+'click_003',f,db-3,1.2,x)
def gross(f,db=2.,x=0.,r=1.): p(I+'impactSoft_heavy_00%d'%(int(f)%5),f,db,.5*r,x);p(G+'ground_slam-%d'%(1+int(f)%5),f,db-1,.7*r,x);p(Y+'lowFrequency_explosion_000',f,db-2,.7*r,x,cut=34,fade=.7);p(I+'impactPlank_medium_00%d'%(int(f)%5),f,db-7,.4*r,x);[p(I+'impactMining_00%d'%R.randrange(5),f+3+i*2,-17-i,1.1+.1*i,x+.3*(i%2)) for i in range(5)]
def park(a,b,db=-30.): lauf(a,b,G+'forest-2',db,1.,fi=.3,fo=.3);lauf(a,b,G+'wind-4',db-3,.6,fi=.3,fo=.3)
def hoehe(a,b,db=-24.): lauf(a,b,G+'wind-4',db,.8,fi=.3,fo=.3)
def schnarch(f,db=-13.,x=0.,l=22): p(G+'sawing-1',f,db,.42,x,cut=l*.55,fade=.4);p(G+'bubbles-1',f+l*.6,db-5,.8,x,cut=l*.4,fade=.4)      # he saws
def schuettel(f,db=-12.,x=0.): p(Q+'cloth%d'%(1+int(f)%4),f,db,1.2,x)
# all of it
park(A1,C3+28,-29);[laubs(A1+f,-20,R.uniform(-.6,.6),1.2) for f in(6,24,50)];[schuettel(A1+f,-12,-.3) for f in(1,16,28)];p(U+'drop_003',A1+17,-13,.8,-.3);p(Q+'cloth4',A1+42,-11,1.,-.2);p(I+'impactWood_medium_002',A1+61,-4,1.1,-.1);p(Q+'creak2',A1+62,-15,1.,-.1,cut=6);[hui(A1+f,-15,1.5,.3) for f in(61,62.5)];[lat(A1+66+i*5,-14,-.4,1.) for i in range(3)]
# the time it takes
hui(A2+3,-13,.9,-.3);p(Q+'creak1',A2+9,-10,1.2,.2,cut=7);hui(A2+12,-8,1.);p(I+'impactWood_heavy_002',A2+20,-5,1.1,.2);lauf(A2+20,B1,Q+'bookFlip3',-27,2.2,fi=.05,fo=.2);hui(A2+24,-5,.8,-.3);p(Q+'cloth1',A2+30,-3,.7,-.2);p(Q+'creak3',A2+31,-6,.8,-.2);p(I+'impactSoft_heavy_001',A2+30,-4,.8,-.2);p(Q+'creak3',A2+39,-13,.7,-.2);schnarch(A2+38,-10,-.2,20)
# not me
[p(U+'drop_002',B1+f,-14,1.+.1*i,(-.3 if i%2 else .3)) for i,f in enumerate((14,17))];lat(B1+44,-6,-.4);tapp(B1+45,-6,.4);hui(B1+48,-10,.7);p(I+'impactWood_heavy_001',B1+55,-2,.9);laubs(B1+55,-3,0,.9,3);[p(I+'impactWood_light_002',B1+f,-12,1.) for f in(60,63)]
# or
hui(B2+3,-9,1.4);p(U+'glass_001',B2+8,-9,1.3);p(U+'pluck_001',B2+9,-9,1.5);hui(B2+19,-6,1.1,-.2);p(I+'impactMetal_light_003',B2+22,-7,1.1,-.3)
# this is how it's done
[p(Q+'cloth%d'%(1+int(i)%4),B3+f,-13-(.0),1.4+.02*i) for i,f in enumerate(np.r_[np.arange(8,24,4.2),np.arange(28,44,2.9),np.arange(47,57,1.65)])];[tapp(B3+f,-14) for f in(9,13,17,21,29,32,35,38,41)];p(G+'breath-2',B3+36,-12,.5,-.4);p(Q+'creak2',B3+58,-11,1.4,0,cut=6);hui(B3+63,0,1.3);golf_(B3+67,3);p(G+'whip-1',B3+67,-6,1.4);hui(B3+71,-3,1.6,.5)
# where it goes
lauf(B4,B4+34,I+'footstep_carpet_002',-19,2.,fi=.1,fo=.2);[p(I+'impactPlate_light_00%d'%(i%5),B4+3+i*3.4,-13,2.2,.1) for i in range(5)];[hui(B4+f,-11,.8,.1) for f in(4,12)];golf_(B4+17,-3,-.1);[p(I+'impactWood_light_00%d'%(i%5),B4+18+i*1.3,-8,1.2+.15*i,-.1) for i in range(5)];golf_(B4+23,-6,.1);[p(I+'impactPlate_light_00%d'%(i%5),B4+34+i*3,-17-i,2.4,.1) for i in range(5)];p(G+'pop-1',B4+53,-2,1.2,.1);p(I+'impactTin_medium_002',B4+54,-3,.8,.1);p(I+'impactTin_medium_003',B4+58,-10,.6,.1);p(I+'impactTin_medium_001',B4+62,-15,.5,.1)
# yes
hui(B5+2,-6,1.4,-.2);tapp(B5+13,-3,-.2,1.);laubs(B5+13,-9,-.2);[(tapp(B5+12+i*6,-4,-.2+.1*(i%2),1.1),hui(B5+11+i*6,-10,1.5,-.2)) for i in range(4)];hui(B5+38,-6,1.7,-.1);p(Q+'creak3',B5+37,-13,.7,.3);p(I+'impactWood_light_001',B5+45,-9,.9,.3);p(G+'breath-2',B5+50,-12,.6,.3)
# give it back
[p(I+'impactTin_medium_00%d'%(i%5),B6+3+i*4,-14,.7,.1) for i in range(4)];[p(Q+'cloth%d'%(1+i%4),B6+2+i*4,-13,1.4,.1) for i in range(4)];hui(B6+20,-11,1.3,.1);p(U+'drop_003',B6+22,-12,1.);tapp(B6+31,-12,.1);hui(B6+42,-9,1.5,.1);p(U+'drop_003',B6+47,-9,.7,-.3);p(G+'breath-2',B6+55,-11,.5,-.3)
# in
p(Q+'creak3',C1+3,-12,.6,-.1);plopp(C1+9,-7,.6);p(Q+'cloth1',C1+7,-13,.8);[tapp(C1+5+i*11.4,-15,.3,1.6) for i in range(4)];[p(G+'squish-%d'%(1+i%5),C1+22+i*5,-15,1.3) for i in range(4)]
# what's down there
lauf(C2,C2+60,Y+'spaceEngineLow_002',-20,(.35,.5),fi=.1,fo=.05);[p(G+'squish-%d'%(1+i%5),C2+3+i*5,-8,.8+.05*i,.3*math.sin(i)) for i in range(7)];[p(G+'drip-1' if 0 else F+'drip-%d'%(1+i%4),C2+8+i*15,-14,.7,.4) for i in range(4)];[p(Q+'cloth%d'%(1+i%4),C2+12+i*3.5,-17,1.9) for i in range(7)];p(Q+'creak1',C2+34,-6,.3,0,cut=16);p(G+'bubbles-1',C2+44,-8,.4,0,cut=16,fade=.3);p(G+'squish-2',C2+53,-4,.6);hui(C2+53,-9,.8);p(Q+'creak1',C2+53,-4,.25,0,cut=16)
# it breathes in
p(Q+'creak1',C3+4,-8,.35,.1,cut=10);p(G+'breath-2',C3+4,-6,.35,.1,cut=12);p(Q+'creak1',C3+14,-6,.3,.1,cut=12);p(G+'breath-2',C3+14,-4,.32,.1,cut=14);p(U+'drop_003',C3+20,-11,1.3,.3);lauf(C3+28,C3+52,G+'wind-3',-5,(.4,1.5),fi=.5,fo=.03);lauf(C3+30,C3+52,G+'leaves-3',-9,(1.,2.),fi=.4,fo=.03);[laubs(C3+30+i*3,-10,.6*math.sin(i*2.),1.3) for i in range(7)];lauf(C3+34,C3+52,Q+'creak1',-15,.6,fi=.2,fo=.05)
# bless you
p(G+'thunder-1',C4+2,0,1.1,0,cut=46,fade=.8);p(Y+'explosionCrunch_002',C4+2,-2,.8);p(Y+'lowFrequency_explosion_000',C4+2,2,.8,0,cut=44,fade=.8);p(G+'wind-1',C4+2,3,1.4,0,cut=40,fade=.7);p(G+'roar-5',C4+2,-6,.5,0,cut=20,fade=.3);p(I+'impactSoft_heavy_000',C4+2,2,.5);laubs(C4+4,-4,0,.8,8);[hui(C4+9+i*3,-9,1.4-.08*i,.5*math.sin(i*2.)) for i in range(7)]
# look at that
park(C5,D1+16,-30);hui(C5+2,-3,.6,-.2);p(I+'impactSoft_heavy_003',C5+8,1,.7,-.2);p(I+'impactPlank_medium_002',C5+8,-5,.6,-.2);[kugel_(C5+f,d,.3,r) for f,d,r in((14,-2,1.),(22,-6,1.1),(28,-9,1.2),(32,-13,1.3))];p(Q+'cloth3',C5+26,-10,1.,-.2);hui(C5+33,-9,1.5,.3);plopp(C5+40,-13,1.3,-.2);plopp(C5+46,-13,1.5,.3);[p(U+'glass_001',C5+a,-17,1.5+.12*i,.4*math.sin(i)) for i,a in enumerate((38,42,46,50))]
# five. and up
hui(D1+4,-8,1.3);p(G+'clap-1',D1+8,2,1.);p(I+'impactPunch_medium_001',D1+8,-6,1.4);tapp(D1+13,-9,.2);lauf(D1+14,D1+58,Y+'lowFrequency_explosion_000',-14,.6,fi=.5,fo=.2);lauf(D1+14,D1+60,G+'wind-3',-19,(.5,.9),fi=.5,fo=.3);[p(I+'impactPlank_medium_00%d'%(i%5),D1+16+i*5,-15,.5+.03*i,.5*math.sin(i)) for i in range(8)];p(G+'wing_flap-1',D1+31,-10,1.,.2);p(G+'crow-1',D1+36,-13,1.3,.2);p(G+'wing_flap-2',D1+43,-13,1.,.1);p(U+'drop_003',D1+40,-13,.8);p(U+'drop_003',D1+50,-11,1.4)
# it wasn't a hill
gross(D2+5,2,0,.9);lauf(D2+4,D2+24,G+'dig-1',-6,.6,fi=.05,fo=.3);gross(D2+29,4,0,.75);lauf(D2+28,D2+50,G+'dig-2' if 0 else G+'dig-1',-5,.5,fi=.05,fo=.3);[p(I+'impactMining_00%d'%R.randrange(5),D2+8+i*2.2,-13+R.uniform(-3,2),R.uniform(.6,1.4),R.uniform(-.5,.5)) for i in range(24)];[p(Q+'creak1',D2+a,-7,.3,0,cut=16) for a in(6,32)];p(G+'roar-4',D2+54,0,.38,0,cut=36,fade=.6);lauf(D2+52,D2+80,G+'wind-3',-11,.5,fi=.3,fo=.4);p(U+'drop_002',D2+66,-7,.4);p(U+'drop_002',D2+88,-10,.4);[p(G+'bird-%d'%(1+i),D2+62+i*7,-19,1.2,.5) for i in range(3)]
# and he
hoehe(D3,D5,-24);schnarch(D3+3,-7,-.1,20);schnarch(D3+24,-7,-.1,20);[p(Q+'creak3',D3+a,-11,.8,-.1,cut=12) for a in(2,20,38)];lauf(D3,D4+10,Q+'bookFlip3',-25,2.2,fi=.05,fo=.1)
# one, two, three
gross(D4+12,2,0,.9);klirr(D4+12,-10,-.1);p(I+'impactWood_medium_001',D4+13,-6,1.1,-.2);hui(D4+15,-6,1.1);hui(D4+19,-5,1.4,.1);p(Q+'cloth2',D4+28,-6,1.,.2);laubs(D4+27,-12,.2);p(I+'impactWood_heavy_003',D4+30,-3,1.2,.3);p(G+'squish-1',D4+34,-14,1.5,.3);p(G+'breath-2',D4+42,-12,1.3,.3)
gross(D4+50,3,0,.8);p(Q+'chop',D4+50,-5,.8,.5);p(I+'impactWood_heavy_000',D4+50,-6,1.1,.5);[hui(D4+51+i*3,-8,1.2+.1*i,.4-.1*i) for i in range(5)];p(G+'whip-1',D4+61,-4,1.3,.0);p(G+'squish-3',D4+66,-1,1.3,.2);p(I+'impactWood_medium_003',D4+66,-7,1.2,.2);p(G+'slap-1',D4+67,-8,1.3,.2);hui(D4+70,-9,1.4,.1)
gross(D4+90,4,0,.7);p(Q+'cloth1',D4+90,-3,.6,-.3);p(Q+'creak3',D4+90,-5,1.1,-.3);hui(D4+91,-3,.7,-.3);[tapp(D4+93+i*3.5,-6,.3-.12*i,1.1) for i in range(5)];[lat(D4+93+i*6.5,-5,.2-.15*i,.8) for i in range(3)];p(I+'impactWood_light_001',D4+92,-7,1.,.4);p(G+'squish-1',D4+109,-3,.6);p(I+'impactSoft_heavy_002',D4+109,-1,.9);p(Q+'cloth3',D4+109,-4,.8);schnarch(D4+120,-6,0,22);p(G+'breath-2',D4+128,-14,1.3,.1)
# a hat
hoehe(D5,E1,-25);p(Q+'cloth4',D5+11,-7,1.2);plopp(D5+15,-8,.9);lauf(D5+17,D5+30,Q+'creak1',-22,.5,fi=.1,fo=.05);p(U+'drop_002',D5+16,-9,.9);p(U+'drop_002',D5+26,-9,1.2);hui(D5+31,-1,1.6);p(I+'impactSoft_medium_001',D5+34,-5,1.2);p(Q+'cloth2',D5+34,-7,1.2);schnarch(D5+38,-7,0,22);p(G+'breath-2',D5+43,-9,.7,-.3);p(G+'breath-2',D5+45,-10,1.4,.3);p(U+'glass_001',D5+57,-9,1.4,-.2);schnarch(D5+61,-12,0,20)
# the same, only bigger
[p(G+'squish-%d'%k,D6+f,-8,.4) for k,f in((2,8),(3,13))];p(Q+'creak1',D6+18,-10,.3,0,cut=10);hui(D6+20,-8,1.3);hui(D6+32,-13,1.);p(Q+'cloth4',D6+42,-9,1.2);plopp(D6+45,-9,.8);[p(Q+'cloth%d'%(1+i%4),D6+52+i*4,-15,1.6,.2) for i in range(4)]
# who's the ball
hoehe(E1,E4,-24);p(Q+'cloth1',E1+3,-11,.8,-.2);p(Q+'cloth3',E1+8,-1,.7,-.2);p(I+'footstep_carpet_001',E1+9,-2,.5,-.2);p(G+'zipper-1',E1+8,-6,.8,-.2,cut=8);hui(E1+19,-10,.9);p(Q+'cloth2',E1+27,-9,1.1,.2);hui(E1+29,-9,1.1,-.2);p(I+'impactMetal_light_003',E1+31,-9,1.1,-.1);p(U+'drop_003',E1+34,-9,1.5,.2);[hui(E1+42+i*2.1,-14,1.7,.2) for i in range(7)];p(G+'breath-2',E1+58,-9,1.1,.2);hui(E1+64,-9,1.5,.2);p(Q+'creak1',E1+66,-9,1.3,.2,cut=5);kugel_(E1+69,-5,.2);plopp(E1+75,-8,1.3,.2)
# this is how he does it
[lat(E2+f,-9,-.2+.1*(i%2),.7) for i,f in enumerate(np.r_[np.arange(5,24,7.4),np.arange(27,42,5.)])];[p(Q+'cloth%d'%(1+i%4),E2+4+i*7.4,-11,.7,-.2) for i in range(3)];[p(U+'drop_002',E2+f,-15,1.6,.1) for f in(26,38)];p(Q+'creak1',E2+43,-8,.7,-.2,cut=8);hui(E2+47,3,.8);kugel_(E2+52,6,0,.8);p(I+'impactWood_heavy_002',E2+52,2,.9);golf_(E2+52,0);p(G+'whip-1',E2+52,-3,.9);p(Y+'lowFrequency_explosion_000',E2+52,-4,1.,0,cut=20,fade=.5);hui(E2+57,0,1.,.5);plopp(E2+68,-10,1.2,.1)
# through five, up nine
lauf(E3-10,E3+30,I+'footstep_carpet_003',-7,(1.4,1.9),fi=.05,fo=.05);lauf(E3-10,E3+30,G+'wind-3',-10,(1.1,1.6),fi=.05,fo=.05);lauf(E3-8,E3+40,Q+'cloth1',-13,1.2,fi=.1,fo=.2);p(I+'impactWood_heavy_004',E3+9,2,.8);p(I+'impactPlank_medium_004',E3+9,1,1.);klirr(E3+10,-10);[p(I+'impactWood_medium_00%d'%(i%5),E3+10+i*1.7,-7,1.2+.05*i,-.05*i) for i in range(11)];hui(E3+30,3,.9);p(G+'spring-3',E3+31,-8,.9);lauf(E3+31,E4+4,G+'wind-3',-10,(1.5,.8),fi=.05,fo=.3)
# good night
hui(E4+4,-5,1.,.6);hui(E4+12,1,.7,.5);lauf(E4+12,E4+26,Q+'cloth3',-5,1.,fi=.05,fo=.1);p(G+'whip-1',E4+24,-4,.7,-.5);p(I+'impactSoft_heavy_002',E4+26,-2,.8,-.4);p(U+'drop_002',E4+26,-9,.4);hui(E4+36,-4,.9,.5);p(Q+'creak3',E4+45,-5,.9,.5);p(Q+'cloth2',E4+45,-6,1.,.5);[p(Q+'creak3',E4+53+i*9,-12,.8,.5,cut=9) for i in range(3)];hoehe(E4,F1,-24);p(G+'roar-4',E4+60,-7,.33,.1,cut=20,fade=.3)
# don't breathe in
p(G+'roar-4',E5,-3,.30,0,cut=30,fade=.5);lauf(E5+10,E5+38,G+'wind-3',-3,(.5,1.6),fi=.5,fo=.1);lauf(E5+12,E5+36,Q+'cloth1',-12,1.6,fi=.2,fo=.1);p(Q+'creak3',E5+20,-7,.6,.2);p(G+'whip-1',E5+34,0,1.1,.2);p(G+'squish-3',E5+37,-1,1.1,.2);hui(E5+39,2,1.2,.1);p(G+'spring-3',E5+38,-6,1.3,.1);p(I+'impactSoft_heavy_000',E5+47,4,.5);p(I+'impactPlank_medium_002',E5+47,2,.45);p(G+'chop_food-3',E5+47,0,.4);p(I+'impactSoft_medium_002',E5+49,-7,1.3,.1);[p(G+'squish-%d'%(1+i),E5+54+i*6.4,-5,.4,.1) for i in range(3)];p(G+'bubbles-1',E5+60,-7,.35,.1,cut=20,fade=.3)
# like a dog
hoehe(F1,F1+80,-26);gross(F1+15,1,-.2,.9);gross(F1+29,2,0,.85);[(hui(F1+36+i*8,-1,.5+.05*i,(-.4,.4,-.3)[i]),p(I+'impactSoft_heavy_00%d'%i,F1+40+i*8,-2,.5)) for i in range(3)];p(Q+'creak1',F1+60,-6,.25,0,cut=20);lauf(F1+64,F1+76,G+'wind-3',-5,(1.4,.6),fi=.1,fo=.02);gross(F1+76,7,0,.55);gross(F1+77,2,.2,.8);[p(I+'impactMining_00%d'%R.randrange(5),F1+79+i*2.4,-13-i*.6,R.uniform(.6,1.3),R.uniform(-.5,.5)) for i in range(10)];p(G+'breath-2',F1+85,-3,.25,0,cut=24,fade=.4)
# time's up
park(F2,G2_+17,-29);[p(I+'impactWood_light_00%d'%(i%5),F2+1+i*1.5,-12,1.4,-.1) for i in range(5)];p(I+'impactWood_medium_001',F2+7,-5,1.2,-.1);p(Q+'cloth3',F2+12,-15,1.5,-.3);[tick(F2+9,F2+24,3.6,-9)];p(U+'glass_001',F2+24,-6,1.);p(G+'bell-1',F2+24,-10,1.6)
# very nice
[p(G+'breath-2',F3+2+i*7.8,-10-i*1.2,(.7 if i%2 else 1.4),(.3 if i%2 else .1)) for i in range(7)];[tapp(F3+3+i*9,-10,-.5+.08*i,.9) for i in range(4)];p(U+'drop_003',F3+30,-14,.8,-.3);p(U+'drop_003',F3+44,-14,.8,-.3);p(U+'drop_003',F3+54,-9,1.3,-.3);[p(U+'glass_001',F3+a,-16,1.5+.1*i) for i,a in enumerate((34,40,46))];hui(F3+68,-9,1.2,-.3);p(G+'pop-3',F3+70,-7,1.5,-.3);[p(U+'drop_002',F3+f,-12,.8,-.3) for f in(92,102)];p(Q+'cloth2',F3+110,-11,1.2,-.3)
# oh yes. those
laubs(F4+4,-19,-.2,1.4);laubs(F4+13,-17,-.2,1.5);p(U+'tick_002',F4+20,-9,1.4,-.3);p(U+'drop_003',F4+28,-10,1.2);lauf(F4+28,F4+41,G+'wind-3',-5,(1.8,.6),fi=.2,fo=.02);lauf(F4+30,F4+44,G+'leaves-3',-4,(1.8,.9),fi=.2,fo=.1);p(I+'impactSoft_heavy_001',F4+42,5,.5);p(I+'footstep_snow_002',F4+42,2,.4);p(Y+'lowFrequency_explosion_000',F4+42,-2,1.,0,cut=24,fade=.6);laubs(F4+42,-1,0,.7,5);[laubs(F4+50+i*5,-16,.4*math.sin(i),1.2) for i in range(3)]
# or
laubs(G1_+8,-6,-.2,1.1,2);hui(G1_+11,-10,1.2,-.2);p(I+'impactWood_medium_001',G1_+21,-7,1.2,-.2);laubs(G1_+28,-9,-.2,1.);schnarch(G1_+34,-9,-.2,22);laubs(G1_+37,-14,.2,1.4);laubs(G1_+58,-14,.1,1.4);schnarch(G1_+62,-11,-.2,22);p(U+'drop_003',G1_+74,-11,1.5,.1);[p(G+'squish-%d'%(1+i%5),G1_+83+i*5,-7+i,1.4) for i in range(5)]
# bless you
f=G2_+18;p(G+'thunder-1',f,1,1.1,0,cut=40,fade=.8);p(Y+'lowFrequency_explosion_000',f,3,.8,0,cut=40,fade=.8);p(G+'wind-1',f,2,1.4,0,cut=36,fade=.6);p(I+'impactSoft_heavy_000',f,3,.5);laubs(f+2,-5,0,.9,8);[hui(f+5+i*4,-9,1.5-.06*i,.5*math.sin(i*2.)) for i in range(6)];p(U+'switch_003',G2_+57,-8,.7)
m.musik(sys.argv[4],1.,((0,1),(A2,2),(B1,2),(B3,2),(B4,0),(B5+40,2),(C1,3),(C2,3),(C3+28,0),(C4,0),(C5,1),(D1,0),(D1+20,2),(D2,0),(D3,4),(D4,1),(D5,3),(D6,3),(E1,2),(E2,2),(E3,0),(E4,1),(E5,1),(F1,1),(F2,3),(F3,3),(F4,2),(G1_,4),(G2_,1),(N,2)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
