"""python3 neu_sound.py <folder with the sounds> <silent film> <film with sound> <neu_music.wav out of neu_noten.py>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1852;m=start(sys.argv[1],N,77);A1,A2,B1,B2,B3,C1,C3,C2,B4,D1,D2,D3,D4,E1,E1B,E1C,E2,E3,F1,F2,F3=0,104,196,312,384,462,558,618,684,762,878,947,1031,1119,1195,1234,1326,1388,1534,1676,1742
def lat(f,db=-9.,x=0.,r=.8): schritt(f,db,x,r);p(I+'footstep_carpet_00%d'%R.randrange(5),f+.5,db-4,.7*r,x)                       # big flat feet
def tapp(f,db=-11.,x=0.,r=1.5): p(I+'footstep_concrete_00%d'%R.randrange(5),f,db,r*R.uniform(.92,1.08),x,cut=4);p(Q+'creak2',f,db-9,2.1*R.uniform(.95,1.1),x,cut=3)   # sneakers
def hebel_(f,db=-2.,x=.2): p(G+'lever-1',f,db,1.1,x);p(I+'impactMetal_medium_001',f,db-3,1.,x);p(U+'switch_003',f,db-3,.8,x)
def waschen(a,b,db=-13.,r=1.,x=0.):                               # brushes, water, foam
    lauf(a,b,G+'water_flow-2',db,(1.1*r,1.4*r),fi=.1,fo=.15,x=x);lauf(a,b,G+'spray-1',db-5,1.1*r,fi=.1,fo=.15,x=x);lauf(a,b,Y+'spaceEngineLow_002',db-1,(.8*r,1.2*r),fi=.1,fo=.2,x=x);[p(Q+'cloth%d'%(1+i%4),f,db+1,1.7*r,x+.2*(-1)**i) for i,f in enumerate(np.arange(a,b,3.1))];[p(G+'bubbles-%d'%(1+R.randrange(5)),f,db-1,1.4*r,x,cut=12) for f in np.arange(a+3,b,9.)]
def band_(a,b,db=-24.,r=1.): lauf(a,b,Y+'spaceEngineSmall_001',db,r,fi=.1,fo=.15);[p(I+'impactMetal_light_00%d'%(i%5),f,db-1,.7*r,.2*(-1)**i) for i,f in enumerate(np.arange(a,b,6.))]
def gross(f,db=2.,x=0.,r=1.): p(I+'impactSoft_heavy_00%d'%(int(f)%5),f,db,.5*r,x);p(G+'ground_slam-%d'%(1+int(f)%5),f,db-1,.7*r,x);p(Y+'lowFrequency_explosion_000',f,db-2,.7*r,x,cut=34,fade=.7);p(I+'impactPlank_medium_00%d'%(int(f)%5),f,db-7,.4*r,x);[p(I+'impactMining_00%d'%R.randrange(5),f+3+i*2,-17-i,1.1+.1*i,x+.3*(i%2)) for i in range(4)]
def plopp(f,db=-6.,r=1.,x=0.): p(U+'drop_003',f,db,r,x);p(G+'pop-3',f,db-5,1.3*r,x)
def saegt(f,db=-13.,x=0.,l=22): p(G+'sawing-1',f,db,.42,x,cut=l*.55,fade=.4);p(G+'bubbles-1',f+l*.6,db-5,.8,x,cut=l*.4,fade=.4)
def summ(a,b,db=-24.,x=0.,r=1.): lauf(a,b,F+'generator-1',db,(2.6*r,2.9*r) if a%2 else (2.9*r,2.6*r),fi=.1,fo=.1,x=x)      # the fly. it's an engine, played too fast
def wueste(a,b,db=-31.): lauf(a,b,G+'wind-4',db,.8,fi=.3,fo=.3)
def blitz(f,db=-8.,x=.2): p(U+'glass_001',f,db,1.3,x);p(U+'glass_001',f+3,db-3,1.7,x);p(G+'ding-1',f,db-3,1.2,x)
def alt(a,b,db=-20.,x=0.): motor(a,b,db,.75);[(p(I+'impactMetal_light_00%d'%(i%5),f,db+3,.8,x),i%4==2 and p(G+'pop-1',f,db+7,.6,x)) for i,f in enumerate(np.arange(a,b,3.7))]
def stein(a,b,db=-12.,st=4.4,x=0.): [(p(I+'impactMining_00%d'%(i%5),f,db,.6,x),p(I+'impactWood_medium_00%d'%(i%5),f+1.4,db-3,.6,x),i%2 and p(Q+'creak1',f,db-4,.8,x,cut=5)) for i,f in enumerate(np.arange(a,b,st))]
wueste(0,D2,-32);wueste(D3,E1B,-30);wueste(E2,N,-32)
# what it does
hebel_(A1+4,-4,.1);band_(A1+6,A1+36,-24);alt(A1+8,A1+38,-19,-.2);waschen(A1+34,A1+66,-12);hui(A1+48,-13,1.5);p(U+'tick_002',A1+58,-9,1.2);p(I+'impactSoft_medium_001',A1+38,-7,.8);p(G+'wind-1',A1+63,-9,1.6,.1,cut=18,fade=.5);motor(A1+66,A1+100,-24,1.4);blitz(A1+80,-7);p(Q+'cloth2',A1+68,-15,1.2,-.3);hui(A1+70,-14,1.5,-.2)
# tonight
summ(A2,A2+72,-29,.4);p(Q+'cloth3',A2+8,-11,1.3,-.3);p(U+'glass_001',A2+12,-14,1.6,-.3);hui(A2+44,-12,1.3,-.3);[p(Q+'cloth4',A2+f,-13,1.9,-.3) for f in(61,65,69,73)];hui(A2+66,-7,1.6,.3);p(G+'whip-1',A2+67,-10,1.5,.3);p(G+'squish-2',A2+74,-10,1.4,.2);p(U+'drop_003',A2+80,-13,.8,.2)
# does that work with everything
hui(B1+4,-7,1.4,-.3);p(I+'impactSoft_medium_002',B1+6,-10,1.6,-.1);waschen(B1+11,B1+22,-12,1.1);p(U+'tick_002',B1+20,-9,1.2);blitz(B1+24,-8);hui(B1+33,-11,1.5,.1);p(G+'chop_food-3',B1+38,-4,1.3,.1);[p(G+'chop_food-3',B1+41+i*3,-12,1.4,.1,cut=4) for i in range(2)]
hui(B1+47,-7,1.2,-.3);p(I+'impactSoft_heavy_001',B1+49,-8,1.3,-.1);waschen(B1+50,B1+61,-12,1.1);blitz(B1+63,-8);tapp(B1+70,-6,.1,1.);p(Q+'cloth2',B1+69,-12,1.2,.1)
hui(B1+78,-7,1.3,-.3);[p(I+'impactWood_light_00%d'%i,B1+80+i*2,-9-2*i,1.5+.2*i,-.1) for i in range(3)];waschen(B1+82,B1+91,-12,1.2);p(G+'pop-1',B1+92,-5,1.1,.1);[p(I+'footstep_wood_00%d'%(i%5),B1+93+i*3.2,-12,1.6,.1+.02*i) for i in range(7)];summ(B1+92,B1+116,-30,.4)
# him
alt(B2,B2+46,-17,-.1);p(F+'tire_skid-2',B2+22,-16,.8,0,cut=8);p(I+'impactMetal_medium_002',B2+27,-8,.7);p(Q+'creak3',B2+29,-12,.9);hui(B2+30,-13,1.3);p(G+'pop-1',B2+45,-7,.6,-.2);saegt(B2+54,-10,0,20)
# one's too late, and one's too early
summ(B3,B3+78,-29,.3);[p(Q+'cloth%d'%(1+i%4),B3+24+i*2.2,-15,2.,-.2) for i in range(7)];p(Q+'creak3',B3+27,-13,.7,.2);p(G+'breath-2',B3+34,-13,.5,.2);tapp(B3+41,-9,-.2);hui(B3+50,-7,1.5,-.1);hebel_(B3+55,2);p(I+'impactMetal_heavy_001',B3+55,-6,1.2);band_(B3+56,C1,-22);p(Q+'creak3',B3+62,-12,.6,.2)
# good as new
band_(C1,C1+16,-20);waschen(C1+12,C1+36,-9);p(I+'impactSoft_heavy_002',C1+14,-6,.8);[p(I+'impactPlate_light_00%d'%(i%5),C1+15+i*4,-12,1.2,.2*(-1)**i) for i in range(5)];p(U+'tick_002',C1+29,-6,1.1);p(G+'wind-1',C1+34,-9,1.6,0,cut=18,fade=.5);motor(C1+34,C1+58,-24,1.4);blitz(C1+44,-7);p(G+'pop-3',C1+61,-2,1.2,.1);p(U+'glass_001',C1+63,-13,1.9,.1);[p(U+'drop_002',C1+f,-13,1.7,.1) for f in(68,72)];tapp(C1+65,-10,-.2)
# and she's early
[p(I+'footstep_concrete_00%d'%(i%5),C3+i*7.8,-12,1.7,-.1,cut=3) for i in range(3)];p(Q+'creak1',C3+24,-10,1.1,0,cut=9);p(Q+'cloth3',C3+24,-10,1.);p(Q+'cloth1',C3+36,-14,1.4);[p(G+'clock_tick-1',C3+37+i*4.6,-9,1.1 if i%2 else .9,.1) for i in range(4)];p(U+'click_003',C3+51,-10,1.1);summ(C3,C2,-30,.4)
# what does one do with it
[p(G+'squish-%d'%(1+i%5),C2+8+i*6,-11,1.5,0) for i in range(6)];[hui(C2+f,-11,1.7,.3) for f in(12,20,28,38)];tapp(C2+20,-10,.3);p(U+'drop_003',C2+28,-9,1.4,.3);p(I+'impactWood_light_001',C2+38,-10,1.2,.3);p(U+'confirmation_001',C2+49,-14,1.2,.3);hui(C2+56,-9,1.4,.3)
# so, back
[tapp(B4+i*4,-10,-.2) for i in range(3)];p(Q+'creak1',B4+10,-6,1.3,0,cut=12);p(Q+'creak3',B4+16,-6,1.2,0,cut=8);p(I+'impactWood_heavy_000',B4+25,-2,1.4);hebel_(B4+25,3,0);p(I+'impactMetal_heavy_002',B4+26,-3,1.3);p(G+'spring-3',B4+26,-8,1.2);band_(B4+27,D1,-15,1.3);p(G+'squish-3',B4+34,-6,1.1,.3);[kralle(B4+f,-10,.3) for f in(34,42,50)];p(I+'impactPlate_light_002',B4+40,-9,1.,0);hui(B4+56,-5,1.4,0);hui(B4+60,-7,1.7,.1);p(I+'impactMetal_light_001',B4+75,-7,1.,.2)
# not that far
band_(D1,D1+46,-14,1.5);lauf(D1,D1+22,F+'tire_skid-2',-22,.7,fi=.05,fo=.05,x=.2);[lat(D1+f,-7,.2) for f in(6,12,18)];waschen(D1+8,D1+48,-7,.8);[p(U+'tick_002',D1+8+i*2.4,-9,1.4-.05*i) for i in range(12)];p(I+'impactMetal_heavy_003',D1+38,-2,.6);p(G+'thunder-1',D1+38,-6,1.1,0,cut=30,fade=.7);[p(I+'impactPlate_heavy_00%d'%(i%5),D1+30+i*4,-8,.7,.3*(-1)**i) for i in range(4)];p(G+'wind-1',D1+46,-9,1.1,0,cut=18,fade=.5);stein(D1+47,D1+64,-10,4.4,-.2);gross(D1+48,-7,-.2,1.2);[lat(D1+f,-3,-.1,.55) for f in(64,69,74,79)];p(Q+'creak3',D1+66,-9,.5);[tapp(D1+f,-8,.1,1.) for f in(80,84,88)];p(I+'impactPlank_medium_002',D1+92,-5,.9,.2);[p(U+'drop_003',D1+f,-13,.7) for f in(98,106)]
# one could get used to it
[kralle(D2+f,-9,-.2) for f in(4,10)];hui(D2+18,-5,.9,.2);p(I+'impactPlank_medium_001',D2+22,-3,.7,.2);p(I+'impactMining_002',D2+22,-6,.7,.2);p(G+'clap-1',D2+40,3,.7);p(I+'impactPunch_medium_001',D2+40,-1,.8);p(Y+'lowFrequency_explosion_000',D2+40,-4,1.1,0,cut=22,fade=.5);[p(I+'impactPunch_medium_00%d'%i,D2+52+i*5,-9,.9) for i in range(3)]
# and he
for i,f in enumerate((4,12,20)): gross(D3+f,-3+2*i,0,1.1-.1*i);p(Q+'creak1',D3+f+2,-7,.5,0,cut=8);p(I+'impactPlate_heavy_00%d'%i,D3+f,-5,.6)
gross(D3+27,6,0,.7);p(Y+'explosionCrunch_002',D3+27,0,.8);[p(I+'impactPlate_medium_00%d'%(i%5),D3+28+i*2.6,-8-.4*i,R.uniform(.7,1.4),R.uniform(-.5,.5)) for i in range(14)];klirr(D3+30,-8);p(G+'roar-5',D3+42,2,.55,0,cut=34,fade=.6);p(G+'roar-4',D3+42,1,.45,0,cut=36,fade=.6);p(G+'thunder-1',D3+42,-7,.7,0,cut=36,fade=.7);lauf(D3+42,D3+78,G+'wind-3',-11,.8,fi=.1,fo=.4)
# she hasn't noticed anything
p(U+'click_003',D4+3,-10,1.2);[p(Q+'cloth4',D4+f,-15,2.1) for f in(5,8,11)];p(G+'roar-4',D4+13,-13,.5,-.4,cut=16,fade=.5);lauf(D4+12,D4+34,G+'wind-1',-8,1.2,fi=.1,fo=.5);p(U+'drop_003',D4+30,-13,1.1);gross(D4+38,-1,-.2,1.);p(G+'breath-2',D4+50,-6,.3,-.2,cut=18);[p(U+'glass_001',D4+a,-15,1.+.1*i) for i,a in enumerate((50,54,58))];p(Q+'chop',D4+62,-4,.7,-.1);p(G+'leaves-2',D4+62,-6,.8,-.1);p(I+'impactWood_light_003',D4+66,-9,1.,-.1);p(I+'impactWood_light_002',D4+69,-10,1.,-.1);gross(D4+76,0,-.1,.95)
# somebody has to hold him
for i,f in enumerate(np.arange(4,76,8.7)): gross(E1+f,-1,.2,.9+.05*(i%2))
[kralle(E1+f,-9,-.4) for f in np.arange(2,74,9)];lauf(E1,E1B,G+'dig-1',-17,.8,fi=.05,fo=.05,x=-.4);[tapp(E1+14+i*3.5,-8,-.4+.06*i,1.1) for i in range(13)];hui(E1+58,-5,1.2,.3);p(I+'impactPlank_medium_003',E1+66,-4,.9,.4);[p(I+'impactMining_001',E1+f,-9,.9,.4) for f in(67,70)]
# ow
[p(U+'drop_002',E1B+f,-7,1.6) for f in(1,4)];hui(E1B+4,0,.7);gross(E1B+12,2,0,1.2);p(G+'squish-3',E1B+12,0,.7);p(I+'impactPlank_medium_002',E1B+12,-1,1.1);p(G+'roar-5',E1B+18,-1,.8,.1,cut=18,fade=.4);hui(E1B+18,1,1.2);p(G+'spring-3',E1B+18,-7,.8)
# round, and round, and off
[gross(E1C+f,-4,.2,1.15) for f in(3,7.5,12,16.5)];p(G+'roar-5',E1C+2,-9,.75,.2,cut=16,fade=.3)
f=E1C+22.;s=15.;i=0
while f<E1C+68: hui(f,-3+min(4,i*.6),.55+.06*i,.5*(-1)**i);p(Q+'cloth1',f,-8,.6+.05*i,.5*(-1)**i);f+=s;s=max(4.6,s*.80);i+=1
lauf(E1C+22,E1C+70,G+'wind-3',-10,(.5,1.7),fi=.3,fo=.05);lauf(E1C+22,E1C+68,G+'dig-1',-18,1.1,fi=.1,fo=.05);p(G+'whip-1',E1C+68,-1,.7);hui(E1C+69,3,.8,-.2);p(G+'roar-5',E1C+69,-5,.8,-.2,cut=14,fade=.3);gross(E1C+84,7,-.3,.6);p(I+'impactMetal_heavy_002',E1C+84,-1,.6,-.3);p(I+'impactPlate_heavy_003',E1C+85,-3,.6,-.3)
# without a lever
[tapp(E2+i*3.5,-8,-.3+.05*i,1.1) for i in range(4)];[lat(E2+2+i*7,-5,.4-.1*i,.6) for i in range(3)];p(U+'drop_003',E2+13,-10,1.2,-.1);[tapp(E2+f,-9,-.1) for f in(22,25)];kralle(E2+29,-3,.1);p(G+'lever-2',E2+33,0,.9,.1);[p(I+'impactMetal_light_00%d'%(i%5),E2+31+i*2.2,-6,1.9+.1*i,.1) for i in range(5)];p(Y+'forceField_000',E2+31,-11,1.4,.1,cut=10,fade=.3);hebel_(E2+36,1);band_(E2+37,E3+16,-15,1.2);[p(I+'impactSoft_heavy_00%d'%i,E2+45+i*4,-5,.8,-.1) for i in range(3)];p(G+'squish-3',E2+50,-3,.6);p(Q+'creak1',E2+48,-6,.6,0,cut=8);plopp(E2+55,2,.6);p(I+'impactSoft_heavy_003',E2+56,-2,.7)
# now!
waschen(E3,E3+17,-12,.9);[p(U+'tick_002',E3+i*2.2,-7,1.+.04*i) for i in range(7)];hebel_(E3+16,1,.1);p(G+'ding-1',E3+18,-9,.6);p(G+'roar-3',E3+24,-7,.8,.2,cut=8,fade=.2);lat(E3+22,-7,.2,.7);hui(E3+37,-3,1.2,.1);[p(Q+'creak1',E3+f,-15,1.3,-.1,cut=3) for f in(37,40,43)]
waschen(E3+43,E3+61,-12,1.);[p(U+'tick_002',E3+46+i*1.8,-7,1.2+.04*i) for i in range(8)];hebel_(E3+60,1,.1);p(G+'ding-1',E3+62,-9,1.);[p(Q+'cloth4',E3+64+i*3,-10,2.2,.2) for i in range(4)];blitz(E3+74,-9);hui(E3+83,-3,1.4,.1)
waschen(E3+92,E3+136,-15,1.);[p(U+'tick_002',E3+93+i*4.,-8+.4*i,1.+.03*i) for i in range(11)];[p(Q+'creak3',E3+f,-12,1.1,.1,cut=6) for f in(100,107,114)];[p(I+'impactMetal_light_00%d'%(i%5),E3+101+i*2.,-17,2.2,.1) for i in range(9)];hebel_(E3+134,4,0);p(G+'ding-1',E3+137,1,1.2);p(G+'bell-1',E3+137,-6,1.4)
# there he is
p(G+'wind-1',F1,-9,1.5,.1,cut=18,fade=.5);band_(F1,F1+18,-19);saegt(F1+16,-9,.2,20);p(G+'breath-2',F1+23,-7,.8,-.2);p(G+'breath-2',F1+24,-10,1.5,0)
stein(F1+34,F1+56,-8,3.4);[tapp(F1+35+i*3.5,-9,-.4) for i in range(6)];[lat(F1+36+i*7,-7,-.4,.6) for i in range(3)];p(I+'impactPlank_medium_002',F1+55,-6,.8);[p(I+'footstep_concrete_00%d'%i,F1+f,-13,1.7,.3,cut=3) for i,f in enumerate((60,65,70))];p(U+'drop_002',F1+64,-13,.8);p(Q+'creak1',F1+78,-6,.8,.1,cut=9);gross(F1+82,-6,.1,1.6);p(I+'impactMining_003',F1+83,-2,.6,.1);[p(I+'impactMining_00%d'%(i%5),F1+88+i*7,-9-i*2,.7,.1+.06*i) for i in range(5)]
summ(F1+90,F1+108,-23,.2);p(Q+'cloth2',F1+98,-9,1.,0);p(G+'chop_food-3',F1+108,2,.7,.1);p(I+'impactWood_light_002',F1+108,-1,1.2,.1);p(G+'squish-1',F1+113,-9,.8,.1);p(G+'pop-1',F1+118,-3,1.,.1);summ(F1+118,F1+138,-19,.3,1.15);[p(U+'glass_001',F1+a,-14,1.4+.1*i,.1) for i,a in enumerate((122,126,130))];hui(F1+126,-9,1.1,.1);p(I+'impactPlank_medium_001',F1+138,-6,.9,.1);p(Q+'creak3',F1+138,-8,.8,.1)
# into the sunset
stein(F2,F2+64,-15,5.,.1);[p(I+'footstep_wood_00%d'%(i%5),F2+i*5.6,-13,.7,.2) for i in range(11)]
# the fly
summ(F3,F3+46,-24,.3);p(Q+'creak1',F3+6,-8,.7,0,cut=8);p(Q+'chop',F3+16,0,.7);p(I+'impactWood_heavy_001',F3+16,1,.7);gross(F3+17,-3,0,1.2);[p(I+'impactWood_light_00%d'%i,F3+20+i*3,-9,1.) for i in range(3)];hui(F3+38,-4,1.4,.1);p(G+'whip-1',F3+39,-5,1.2,.1);p(G+'squish-2',F3+47,-9,1.1,.1);summ(F3+44,F3+58,-27,-.4)
p(I+'impactPlate_light_001',F3+57,-10,1.6,-.4);waschen(F3+57,F3+72,-8,.8,-.2);band_(F3+57,F3+74,-17,1.3);[p(U+'tick_002',F3+58+i*1.4,-8,1.3-.06*i,-.2) for i in range(6)];gross(F3+66,2,-.2,.9);lauf(F3+66,N,F+'generator-1',-13,(1.3,1.7),fi=.2,fo=.2);[p(G+'wing_flap-%d'%(1+i%2),F3+67+i*3.4,-3,.8,-.3+.05*i) for i in range(12)];hui(F3+80,-2,.7,.1);p(I+'impactPlank_medium_004',F3+86,-4,1.1,.1);hui(F3+90,0,1.,.1);p(I+'impactWood_light_001',F3+98,-9,1.,.1);p(G+'ding-1',F3+104,-8,1.3)
m.musik(sys.argv[4],1.,((0,1),(A2,2),(B1,2),(B2,2),(B3,2),(C1,3),(C1+34,1),(C3,1),(C2,2),(B4,2),(D1,2),(D2,2),(D3,3),(D3+42,1),(D4,1),(E1,2),(E1B,1),(E1C,2),(E2,2),(E3,3),(F1,2),(F1+34,2),(F2,0),(F3,2),(F3+57,3),(N,2)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
