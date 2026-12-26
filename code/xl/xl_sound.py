"""python3 xl_sound.py <folder with the sounds> <silent film> <film with sound> <xl_music.wav out of xl_noten.py>
She's got her headphones on: the town's far away and dull (W). From the moment one side's off, it's all there"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1824;m=start(sys.argv[1],N,47);A1,A2,A3,A4,B1,B2,B3,C1,C2,C3,C4,C5,C6=0,124,236,374,588,736,870,922,1090,1240,1356,1572,1684;OHR=C1+91
def sohle(f,db=-7.,x=0.,r=1.): p(I+'footstep_concrete_00%d'%R.randrange(5),f,db,1.2*r*R.uniform(.95,1.06),x);p(I+'footstep_carpet_00%d'%R.randrange(5),f,db-3,1.4*r,x)
def leute(a,b,db=-22.,x=0.,st=1.7): [p(I+'footstep_concrete_00%d'%R.randrange(5),f+R.uniform(-.5,.5),db+R.uniform(-3,2),.75*R.uniform(.85,1.25),x+R.uniform(-.5,.5)) for f in np.arange(a,b,st)]       # everybody's running
def bumm(f,db=-4.,x=0.,r=1.): p(G+'ground_slam-3',f,db,.6*r,x);p(Y+'lowFrequency_explosion_000',f,db-2,.7*r,x,cut=26,fade=.6);p(I+'impactSoft_heavy_002',f,db-3,.5*r,x)
def blas(a,b,db=-10.,x=0.): lauf(a,b,G+'breath-2',db-12,1.8,fi=.1,fo=.02,x=x);lauf(a,b,I+'footstep_carpet_003',db-6,(1.2,1.9),fi=.1,fo=.02,x=x);p(Q+'cloth1',a,db-6,2.2,x)
def platz(f,db=-3.,x=0.): p(G+'pop-1',f,db,1.5,x);p(G+'slap-1',f,db-10,1.8,x)
def fell_(f,db=-10.,x=0.,r=1.): p(Q+'cloth%d'%(1+int(f)%4),f,db,.55*r,x);p(G+'leaves-%d'%(1+int(f)%5),f,db-7,.6*r,x,cut=16,fade=.4)
def heli_(a,b,db=-20.,r=1.,x=0.): lauf(a,b,G+'helicopter-2',db,r,fi=.15,fo=.15,x=x)
def wind(a,b,db=-26.,r=.8): lauf(a,b,G+'wind-4',db,r,fi=.2,fo=.2)
def karton_(f,db=-7.,x=0.,r=1.): p(G+'paper-%d'%(1+int(f)%5),f,db,.8*r,x,cut=9,fade=.2);p(I+'impactSoft_medium_00%d'%(int(f)%5),f,db-1,1.4*r,x)
def atem(f,db=-8.,x=0.,r=.4,l=None): p(G+'breath-2',f,db,r,x,cut=l,fade=.2);p(G+'wind-3',f,db-9,r*1.4,x,cut=l or 22,fade=.4,fin=.2)
def pling(f,db=-7.,x=0.): p(U+'confirmation_002',f,db,1.2,x);p(U+'glass_001',f,db-6,1.5,x)
def roller(a,b,db=-13.,x=-.1): lauf(a,b,I+'footstep_concrete_002',db-6,1.3,fi=.03,fo=.05,x=x);[(p(I+'footstep_concrete_00%d'%R.randrange(5),f,db,.75,x),p(I+'footstep_concrete_00%d'%R.randrange(5),f+1.6,db-2,.8,x)) for f in np.arange(a+3,b,12.)]
def zisch(f,db=-10.,x=0.): p(G+'hiss-1',f,db,1.2,x,cut=12,fade=.4)
def helis(a,b,k=0.): heli_(a,b,-19+k,1.,-.4);heli_(a,b,-21+k,.88,.4)
# on her way
p(U+'click_003',0,-6,1.);roller(1,A2,-11);leute(2,A2,-24,.3);p(G+'siren-1',6,-31,.75,.5,cut=110,fade=.6,fin=.5);p(G+'car_horn-1',20,-28,.8,.6,cut=9);p(G+'car_horn-1',29,-30,.95,-.6,cut=7);hui(74,-8,.8);bumm(77,-14);blas(84,104,-8,.1);platz(106,-2,.1);roller(92,95,-6)
# up there
sohle(A2+3,-7);wind(A2,A2+58,-24);hui(A2+8,-9,.5);bumm(A2+34,-15,0,.8);heli_(A2+18,A2+58,-31,.8);[p(Y+'explosionCrunch_000',A2+f,-27,.8,.2,cut=9,fade=.4) for f in(26,42)]
p(Q+'cloth2',A2+58,-7,1.4);pling(A2+59,-8);p(U+'click_003',A2+77,-3,1.);p(U+'confirmation_001',A2+79,-9,1.4);wind(A2+84,A3,-25);blas(A2+100,A2+110,-9);platz(A2+111,-9)
# the lift
[p(U+'click_002',A3+f,-15,.9,.1) for f in(4,9,14,19,24)];sohle(A3+6,-13,-.1,1.3);sohle(A3+12,-13,-.1,1.3);sohle(A3+18,-13,-.1,1.3);p(G+'ding-1',A3+25,-3,1.,.1);p(Q+'metalLatch',A3+30,-4,.7,.1);lauf(A3+30,A3+38,I+'impactMetal_light_003',-13,.5);[p(I+'impactSoft_medium_00%d'%i,A3+39+i,-13,1.2) for i in range(3)]
hui(A3+44,-1,.8,.1);leute(A3+45,A3+76,-14,0.,1.2);[(p(I+'impactSoft_medium_00%d'%(i%5),A3+47+i*3.5,-9,1.1,.2*(-1)**i),hui(A3+47+i*3.5,-13,1.4,.3*(-1)**i)) for i in range(7)];[p(G+'spring-3',A3+50+i*8,-15,1.4) for i in range(3)];p(U+'drop_003',A3+74,-10,1.)
sohle(A3+80,-6);sohle(A3+86,-6,.1);p(G+'chain-2',A3+87,-6,.8,.1,cut=12);p(G+'twig_snap-1',A3+88,0,.6,.1);krach(A3+88,-5,.1);hui(A3+89,1,.6,.1);lauf(A3+89,A3+112,G+'whoosh-3',-9,(1.3,.5),fi=.05,fo=.1);p(U+'drop_003',A3+101,-10,1.3);bumm(A3+116,2,0,.9);krach(A3+116,-2);[p(I+'impactMetal_medium_00%d'%i,A3+119+i*3,-10-i*2,.8) for i in range(4)];zisch(A3+118,-8);p(G+'whip-1',A3+121,-9,.7);sohle(A3+128,-6,.2);sohle(A3+134,-6,.3)
# against the stream
tuer_(A4,-4,.3);leute(A4+2,A4+84,-14,0.,1.);[sohle(A4+f,-7,.1) for f in(5,12,19,25)];[p(I+'impactSoft_medium_00%d'%(i%5),A4+20+i*4,-10,1.1) for i in range(4)];hui(A4+32,-3,1.3);p(I+'impactWood_medium_001',A4+36,-2,1.2);[(p(I+'footstep_wood_00%d'%R.randrange(5),f,-8+.05*(f-A4-34),1.2*R.uniform(.95,1.05)),p(I+'impactMetal_light_00%d'%R.randrange(5),f,-19,.7)) for f in np.arange(A4+38,A4+84,4.4)]
leute(A4+84,A4+154,-14,.3,1.2);S_=A4+84;[(p(I+'footstep_wood_00%d'%R.randrange(5),S_+f,-5,1.3),p(I+'impactMetal_light_002',S_+f,-18,.7)) for f in(0,4.5,9,13.5,30,34.5,69)];[(hui(S_+a,-4,r_),p(I+'impactWood_medium_00%d'%i,S_+b,-1,1.15),p(I+'impactMetal_light_001',S_+b,-12,.7)) for i,(a,b,r_) in enumerate(((16,28,1.1),(38,50,1.2),(56,68,1.5)))];p(G+'cat-2',S_+45,-13,1.1,.2);p(G+'whoosh-5',S_+57,-4,1.4)
B_=A4+154;[(hui(B_+i*10+1,-5,1.1+.07*i,.25*(-1)**i),p(I+'impactWood_medium_00%d'%(i%5),B_+i*10+10,-3,1.1+.05*i,.25*(-1)**i),p(I+'impactMetal_light_00%d'%(i%5),B_+i*10+10,-13,.8+.06*i,.25*(-1)**i)) for i in range(6)];leute(B_,B1,-20,0.,2.);p(I+'impactWood_medium_001',B_,-3,1.,.2)
# a mirror
wind(B1,B2,-30);[sohle(B1+f,-9,-.2+.004*f,.95) for f in range(4,46,8)];lauf(B1+2,B1+48,Q+'cloth1',-19,.45,fi=.2,fo=.2);fell_(B1+4,-10,.3);p(I+'impactGlass_medium_002',B1+30,-13,.6,-.4);p(Q+'creak3',B1+32,-14,.5,-.4,cut=16);p(I+'impactSoft_heavy_001',B1+30,-12,.6,-.4)
p(G+'squish-2',B1+56,-7,.55);p(U+'drop_002',B1+58,-7,.5);[p(I+'footstep_carpet_00%d'%i,B1+f,-13,2.,.1) for i,f in enumerate((66,69,72,75))];p(U+'glass_001',B1+80,-13,1.7,.1);blas(B1+90,B1+100,-11,.1);p(G+'squish-1',B1+98,-8,.5);p(G+'squish-2',B1+103,-9,.55);[p(F+'drip-%d'%(1+i%4),B1+f,-6+i,.6,.1*(-1)**i) for i,f in enumerate((92,99,107,116))];[sohle(B1+f,-9,.1+.003*f,.95) for f in range(116,148,8)];p(I+'impactGlass_medium_001',B1+122,-12,.55,.4);fell_(B1+118,-11,.3)
# a piece is missing
[sohle(B2+f,-5,-.2) for f in(1,6,11)];quietsch(B2+11,-7,1.2,0,1);[p(I+'footstep_concrete_00%d'%i,B2+15+i*3,-8,1.5) for i in range(3)];[p(Q+'cloth%d'%(1+i%4),B2+14+i*2.6,-10,1.7) for i in range(4)]
wind(B2+20,B2+116,-17,.7);[(hui(B2+27+i*2.4,-9,1.7),p(U+'drop_002',B2+27+i*2.4,-9,1.2-.12*i)) for i in range(4)];p(G+'car_horn-1',B2+34,-33,.8,.3,cut=6);[p(I+'impactPlate_light_001',B2+48+i*1.3,-20-i,1.6,.1) for i in range(3)];blas(B2+60,B2+65,-13)
[sohle(B2+f,-4,-.3+.02*(f-66)) for f in(67,71,75,79,83)];karton_(B2+74,-4,0,.9);hui(B2+75,0,.9);p(G+'whoosh-5',B2+84,-2,.7);[(p(Q+'cloth%d'%(1+i),B2+86+i*7,-8,1.1)) for i in range(4)];sohle(B2+112,0,.2,.8);p(I+'impactSoft_heavy_002',B2+112,-5,1.1,.2);karton_(B2+116,-2,.2,1.1);p(U+'drop_003',B2+118,-8,1.4);[p(I+'footstep_concrete_00%d'%i,B2+116+i*3,-14-i,1.7) for i in range(3)]
# it's getting cold
p(Q+'cloth3',B3+2,-9,1.3);zisch(B3+4,-20);p(U+'drop_003',B3+12,-7,.7);[p(G+'heartbeat-1',B3+f,-6,1.2,0,cut=10) for f in(4,13,21)];hui(B3+30,-2,.7);krach(B3+34,3);p(Q+'doorOpen_1',B3+34,-2,.5);bumm(B3+34,-1);p(I+'impactMetal_heavy_002',B3+36,-2,.6);hui(B3+37,-1,.6,.5);[p(I+'impactMetal_medium_00%d'%i,B3+42+i*4,-9-3*i,.7,.5) for i in range(3)]
# the roof. dull till she takes one side off
wind(C1,OHR,-27);wind(OHR,C1+134,-17);helis(C1,OHR,-8.);helis(OHR,C1+116,1.);heli_(C1+116,C1+134,-25);sohle(C1+2,-7,-.4);[sohle(C1+f,-8,-.4+.006*f) for f in range(24,60,8)];atem(C1+22,-14,.2,.3,26);[bumm(C1+f,-16,.3,.8) for f in(14,36)]
[sohle(C1+60+f,-8,-.1) for f in(0,)];[(p(I+'impactSoft_medium_00%d'%i,C1+68+a,-2,.9),p(Q+'cloth2',C1+68+a,-11,1.)) for i,a in enumerate((2,7,12))];p(U+'drop_003',C1+84,-11,1.);p(I+'impactPlate_light_001',C1+91,-6,1.6,.1);p(U+'switch_003',C1+91,-6,1.)
fell_(C1+101,-3);lauf(C1+101,C1+116,Q+'creak1',-15,(.5,.4),fi=.1,fo=.1);bumm(C1+114,-7);atem(C1+116,-3,0.,.32,14);p(G+'roar-3',C1+117,-13,.42,0,cut=12,fade=.4)
p(G+'roar-2',C1+126,2,.62,0,cut=40,fade=.35);p(G+'roar-1',C1+126,0,.5,-.1,cut=42,fade=.35);p(G+'roar-3',C1+127,-2,.45,.1,cut=40,fade=.4);lauf(C1+134,C2+3,G+'wind-3',0,.6,fi=.05,fo=.3);bumm(C1+127,-2);[p(G+'splash-1',C1+139+i*7,-14,1.6,.3*(-1)**i,cut=6) for i in range(3)];[p(Q+'cloth%d'%(1+i%4),C1+140+i*3,-10,1.6) for i in range(8)];p(G+'pop-1',C1+139,-5,1.1)
# is that all
wind(C2,C2+34,-25);p(F+'drip-2',C2+3,-9,1.);p(G+'squish-2',C2+6,-6,1.5);p(U+'drop_003',C2+7,-12,1.2);p(Q+'cloth4',C2+12,-12,1.4);karton_(C2+20,-8,.1);hui(C2+20,-12,1.4)
atem(C2+36,-9,0.,.35,10);[(p(G+'breath-2',C2+43+i*5,-3,.62,0,cut=5,fade=.2),p(Q+'cloth1',C2+43+i*5,-12,.9)) for i in range(3)];p(U+'drop_002',C2+52,-9,.5);p(G+'squish-1',C2+54,-14,.5);p(G+'roar-4',C2+53,-13,.75,0,cut=9,fade=.4);fell_(C2+70,-9,.3);p(I+'impactSoft_heavy_002',C2+76,-3,.8);p(I+'impactSoft_medium_001',C2+76,-5,.7)
fell_(C2+93,-10,.3);[p(I+'footstep_carpet_00%d'%(i%5),C2+110+i*2,-13,.9,.2) for i in range(4)];karton_(C2+113,-9,.1);lauf(C2+116,C2+136,Q+'cloth1',-13,(.6,.9),fi=.1,fo=.2);hui(C2+118,-9,.6)
# he's waited for that
wind(C3,C3+66,-30);p(I+'impactSoft_heavy_001',C3+1,-11,.8);karton_(C3+10,-3,0,1.);p(Q+'cloth3',C3+12,-9,1.4);p(U+'glass_001',C3+17,-8,1.2);p(U+'glass_001',C3+20,-11,1.6);zisch(C3+16,-20)
p(G+'breath-2',C3+36,-7,.5,0,cut=11,fade=.3);p(G+'squish-1',C3+42,-15,.6);p(F+'drip-1',C3+58,-5,.6);p(F+'drip-3',C3+64,-9,.6)
hui(C3+67,-8,.7);p(G+'chop_food-3',C3+75,0,.6);[p(G+'chop_food-%d'%(1+i%3),C3+78+i*4.5,-6,.55) for i in range(3)];p(G+'breath-2',C3+93,-6,.45,0,cut=14,fade=.4);[p(I+'impactSoft_heavy_00%d'%i,C3+94+i*7,-9,.7) for i in range(3)];p(G+'roar-4',C3+93,-12,.6,0,cut=12,fade=.5)
# that's why
wind(C4,C4+56,-24);p(Q+'cloth2',C4+30,-11,1.2);[p(U+'glass_001',C4+f,-19,1.2,-.3) for f in(12,24)];p(I+'impactPlate_light_001',C4+20,-16,1.,-.3);p(G+'paper-2',C4+8,-16,1.2,-.3,cut=8)
p(Q+'cloth3',C4+57,-8,1.3);p(G+'paper-1',C4+61,-6,1.4,0,cut=6);p(G+'spring-3',C4+65,-9,1.5);p(I+'impactPlate_light_002',C4+65,-11,1.8);p(G+'squish-2',C4+70,-11,1.5);[p(I+'footstep_carpet_00%d'%i,C4+72+i*2,-8,1.8) for i in range(3)];p(F+'matchstick-2',C4+74,-4,1.2,0,cut=12,fade=.3);p(I+'impactSoft_medium_001',C4+78,-6,1.8);p(U+'glass_001',C4+79,-7,1.4);wind(C4+56,C4+100,-29)
helis(C4+100,C4+134,-5.);wind(C4+100,C4+116,-28);atem(C4+103,-12,0.,.5,9);lauf(C4+116,C4+135,G+'wind-3',-4,(.6,1.7),fi=.3,fo=.02);lauf(C4+116,C4+135,G+'breath-2',-8,(.35,.6),fi=.3,fo=.02);[hui(C4+118+i*4,-9,.8+.15*i) for i in range(4)]
hui(C4+136,3,.6);p(G+'wind-3',C4+136,3,.8,0,cut=40,fade=.6);p(G+'wind-1',C4+136,0,.7,0,cut=40,fade=.6);[(hui(C4+137+i*2,-4,1.2+.2*i,.6*(-1)**i),p(G+'helicopter-2',C4+136,-12,1.5+.2*i,.6*(-1)**i,cut=12,fade=.5)) for i in range(3)];p(U+'drop_003',C4+136,-9,.7)
lauf(C4+146,C4+192,G+'wind-4',-9,(1.,.5),fi=.02,fo=.5);[p(U+'switch_00%d'%(1+i%7),C4+151+i*2.1,-9-.45*i,.9*R.uniform(.8,1.1),R.uniform(-.7,.7)) for i in range(18)];p(G+'lever-1',C4+151,-3,.5);p(Y+'forceField_000',C4+152,-17,.5,0,cut=30,fade=.6);p(U+'glass_001',C4+197,-13,1.2);p(U+'glass_001',C4+204,-15,1.7,.3);p(U+'glass_001',C4+210,-16,2.1,-.3)
# one can see something now
wind(C5,C6,-31,.6);lauf(C5,C6+58,G+'crickets-1',-33,.9,fi=.3,fo=.3);[(hui(C5+f,-17,1.8),p(U+'glass_001',C5+f,-13,2.2)) for f in(26,70)];fell_(C5+15,-10,-.2);p(I+'impactSoft_heavy_001',C5+33,-12,.7,-.3)
for i,x_ in enumerate((-.4,-.6,.4,.6,-.8,.8)): f=C5+40+i*11;[p(I+'footstep_carpet_00%d'%R.randrange(5),f+j*4,-15+j,1.3,x_) for j in range(4)];p(Q+'cloth2',f+15,-14,1.1,x_);p(I+'impactSoft_medium_001',f+16,-14,1.2,x_)
# the next one, please
p(Q+'cloth4',C6,-9,1.4);pling(C6+1,-7);pling(C6+11,-10);[p(F+'drip-2',C6+f,-16,1.3,.1) for f in(6,14,20)];p(Q+'cloth2',C6+24,-11,1.2);p(U+'drop_002',C6+30,-9,.5,.3);p(U+'click_003',C6+38,-7,1.);p(G+'breath-2',C6+42,-6,.5,.3,cut=12,fade=.3);[p(I+'impactSoft_heavy_00%d'%i,C6+43+i*5,-9,.8,.3) for i in range(3)]
hui(C6+57,2,.6);wind(C6+58,N-6,-19);[(bumm(C6+58+f,-2,0,1.1),p(I+'impactPlank_medium_00%d'%(i%5),C6+58+f,-6,.6),hui(C6+59+f,-5,.7)) for i,f in enumerate((0,11,22,33))]
lauf(C6+92,N,G+'ocean_wave-1',-19,.8,fi=.2,fo=.4);p(G+'splash-3',C6+97,-6,.8,.6);p(G+'whoosh-3',C6+94,-4,.7,-.3);[p(F+'drip-%d'%(1+i%4),C6+104+i*7,-14,.9,.6) for i in range(4)];hui(C6+131,-7,.8)
m.musik(sys.argv[4],1.,((0,3),(A2,3),(A3,3),(A3+87,1),(A3+124,2),(A4,3),(B1,3),(B1+60,3),(B2,2),(B2+66,3),(B3,2),(B3+33,1),(C1,3),(OHR,-2),(C1+116,0),(C1+130,-1),(C2,1),(C2+34,2),(C3,3),(C4,3),(C4+110,1),(C4+134,0),(C4+150,2),(C5,3),(C6,2),(C6+58,2),(N,2)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
