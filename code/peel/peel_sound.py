"""python3 peel_sound.py <folder with the sounds> <silent film> <film with sound> <peel_music.wav out of peel_noten.py>
Everything's paper. So everything rustles, slaps, and comes off with a zip"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
K_='casino-audio/';N=1456;m=start(sys.argv[1],N,71);A1,A2,B1,B2,C1,C2,D1,D2=0,158,342,666,868,998,1124,1308
def ratsch(a,b,db=-6.,x=0.,r=1.): lauf(a,b,G+'zipper-1',db,(.8*r,1.9*r),fi=.02,fo=.03,x=x);lauf(a,b,G+'paper-%d'%(1+int(a)%5),db-1,(1.*r,1.6*r),fi=.02,fo=.05,x=x);lauf(a,b,Q+'cloth4',db-5,(1.2*r,2.2*r),fi=.02,fo=.05,x=x)          # it comes off
def ab(f,db=-4.,x=0.,r=1.): pof(f,db,x,1.1*r);p(G+'page_turn-%d'%(1+int(f)%5),f,db-1,1.5*r,x);p(G+'whip-1',f,db-9,1.3*r,x)
def klatsch(f,db=-2.,x=0.,r=1.): p(G+'slap-1',f,db-2,1.*r,x);p(I+'impactSoft_medium_00%d'%(int(f)%5),f,db,1.3*r,x);p(K_+'card-place-%d'%(1+int(f)%4),f,db-3,.9*r,x);p(G+'paper-%d'%(1+int(f)%5),f+1,db-9,1.3*r,x,cut=8,fade=.2)        # and on
def zunge(f,l=3,db=-6.,x=0.): lauf(f-l,f,G+'zipper-1',db-2,(1.2,.7),fi=.02,fo=.02,x=x);hui(f-l,db-2,1.3,x);p(G+'slap-1',f,db,.8,x);p(G+'squish-%d'%(1+int(f)%5),f,db-7,1.5,x,cut=6)
def bau(f,db=-6.,x=0.,r=1.35): p(G+'dog-1',f,db,r,x,cut=7,fade=.1)
def wumm(f,db=0.,x=0.,r=1.): p(I+'impactSoft_heavy_00%d'%(int(f)%5),f,db,.7*r,x);p(I+'impactPunch_heavy_00%d'%(int(f)%5),f,db-1,.8*r,x);p(Y+'lowFrequency_explosion_000',f,db-6,1.1*r,x,cut=20,fade=.5)
def schlag(f,db=1.,x=0.,r=1.): p(I+'impactPunch_heavy_00%d'%(int(f)%5),f,db,1.*r,x);p(I+'impactPunch_medium_00%d'%((int(f)+2)%5),f,db-2,1.2*r,x);p(I+'impactPlank_medium_00%d'%(int(f)%5),f,db-5,.9*r,x);p(G+'pop-1',f,db-8,.7*r,x)
def boing(f,db=-4.,x=0.,r=1.): p(G+'spring-%d'%(1+int(f)%5),f,db,1.*r,x,cut=14,fade=.2);pof(f,db-7,x,1.5*r)
def wind(a,b,db=-26.,r=.8): lauf(a,b,G+'wind-4',db,r,fi=.2,fo=.2)
def knarz(f,db=-10.,x=0.,r=.5): p(Q+'creak1',f,db,r,x,cut=12,fade=.2)
def klick(f,db=-8.,x=0.,r=1.): p(I+'impactMetal_light_00%d'%(int(f)%5),f,db,1.3*r,x);p(U+'switch_003',f,db-2,.8*r,x)
def stampf(f,db=-4.,x=0.): p(I+'impactSoft_heavy_00%d'%(int(f)%5),f,db,.8,x);p(I+'footstep_wood_00%d'%(int(f)%5),f,db-3,.6,x)
def lappen(a,b,st=4.,db=-12.,x=0.): [p(G+'page_turn-%d'%(1+int(f)%5),f,db,1.*R.uniform(.9,1.2),x,cut=6,fade=.1) for f in np.arange(a,b,st)]                                                                     # paper wings
# somebody collects
lauf(0,52,F+'traffic-1',-30,.8,fi=.1,fo=.1);wind(0,52,-32);zunge(9,3,-1,.2);[knarz(f,-15,.1,1.+.05*i) for i,f in enumerate((11,14))];ratsch(18,34,-3,0);ab(34,-2,.1);p(I+'impactMetal_light_001',34,-9,.8);hui(35,-3,.7,.2);p(I+'impactPlate_light_001',46,-20,.9)
wind(52,100,-24,.7);lauf(52,65,G+'zipper-1',-7,(.7,1.3),fi=.02,fo=.02);hui(56,-5,.6);klatsch(65,1,-.1,.7);wumm(65,-3,-.1);knarz(68,-11,-.1,.6);p(U+'drop_003',74,-10,.7);p(K_+'card-slide-2',76,-10,1.4,.1);p(U+'glass_001',77,-16,2.);klick(88,-5,0,.7);[p(Q+'creak2',90+i*2,-13,.6+.05*i,0,cut=2) for i in range(5)]
for i,(f,e) in enumerate(((100,110),(110,119),(119,127),(127,138))): klatsch(f,-1,(-.3,.3,-.1,.3)[i],.9+.05*i);ratsch(f+1,e-1,-3,(-.2,.2,0,.2)[i],1.1-.08*(i==3)*3);ab(e-1,-4,(.2,-.2,0,-.2)[i],1.2-.1*i)
[(stampf(f,-2,-.5+.3*i),hui(f-4,-9,.7,-.5+.3*i)) for i,f in enumerate((138,145.5,153))];ratsch(140,158,-11,.3)
# five that work
wind(A2,A2+46,-24);[(stampf(A2+f,-14,-.1+.1*i)) for i,f in enumerate((0,7.5,15,22.5,30,37.5))];ratsch(A2,A2+44,-22,.1);[bau(A2+f,-7,.1,1.3+.05*(i%2)) for i,f in enumerate((23,29,34,40))];p(Q+'cloth2',A2+20,-14,1.,-.2)
p(Q+'bookOpen',A2+46,-4,1.);p(G+'page_turn-2',A2+47,-6,1.);[p(I+'impactWood_light_00%d'%i,A2+f,-9,1.5,-.1*i) for i,f in enumerate((60,66))];hui(A2+62,-13,1.5,-.2);ratsch(A2+70,A2+80,-6,-.2,1.3);ab(A2+79,-3,-.2,1.3);hui(A2+80,-8,1.3,.1)
hui(A2+93,-5,1.2);klatsch(A2+100,2,-.1);p(G+'spring-2',A2+100,-9,1.5);p(Y+'thrusterFire_000',A2+100,-5,1.2,0,cut=24,fade=.4);p(F+'firework-1',A2+101,-10,1.2,0,cut=20,fade=.3)
f=A2+114;lauf(f,f+34,Y+'thrusterFire_001',-10,(1.,1.5),fi=.05,fo=.1);lauf(f,f+46,G+'wind-3',-14,(1.,1.4),fi=.05,fo=.05);[p(K_+'card-slide-%d'%(1+i%8),f+14+i*4,-15+i*.8,1.5,0) for i in range(8)];bau(f+6,-9,-.1,1.5);[p(G+'pop-1',f+34+i*3.,-9,.8,0) for i in range(4)];lauf(f+34,f+46,Y+'thrusterFire_001',-13,(1.4,.5),fi=.05,fo=.2)
ab(f+46,-1,-.1,1.2);lappen(f+47,f+58,3.5,-13,-.2);p(U+'drop_003',f+48,-9,1.5);p(U+'drop_003',f+55,-10,1.1);p(G+'hiss-1',f+51,-16,2.,0,cut=5);lauf(f+60,f+70,G+'whoosh-3',-3,(1.6,.7),fi=.1,fo=.02);bau(f+61,-8,.1,1.8)
# he's rather tall
wumm(B1+5,-3,-.3,1.3);klatsch(B1+5,-5,-.3);p(I+'impactSoft_medium_002',B1+8,-6,1.5,-.5);bau(B1+9,-12,-.5,1.9);hui(B1+10,-3,.5,.3);wumm(B1+14,3,.3,.8);p(I+'impactPlate_heavy_001',B1+14,-3,.5,.3);knarz(B1+18,-9,.3,.5);knarz(B1+27,-6,.3,.4);klick(B1+31,-5,.2,.6);[bau(B1+f,-11,-.5,1.5) for f in(23,27,31)]
[bau(B1+34+f,-10,-.3,1.5) for f in(3,8)];hui(B1+37,-8,1.3);ab(B1+44,-4,.1,1.2);klatsch(B1+49,3,.1,.8);p(G+'spring-3',B1+49,-6,.8);lauf(B1+49,B1+56,G+'plastic-1',-10,.8,fi=.02,fo=.2);p(G+'squish-2',B1+55,-8,.7,.1);[bau(B1+f,-9,-.3,1.4) for f in(56,60)]
f=B1+64;[p(I+'footstep_concrete_00%d'%(i%5),f+i*2.7,-7,1.2,-.4+.08*i) for i in range(4)];hui(f+9,-2,1.);schlag(f+14,3,0);p(G+'spring-1',f+15,-9,.7,.1);[p(G+'clock_tick-1',f+16+i*1.1,-9,1.6-.1*i,.2) for i in range(7)];lauf(f+15,f+22,G+'zipper-1',-15,1.8,x=.2);p(I+'impactSoft_medium_001',f+21,-7,1.2,-.1)
hui(f+31,0,.8,.1);p(Q+'knifeSlice',f+32,-2,.7);p(Q+'drawKnife2',f+33,-6,.8);hui(f+36,-3,1.2);schlag(f+39,3,0,.9);p(I+'impactPlate_medium_001',f+39,-8,.6);hui(f+46,-1,1.3);schlag(f+49,4,.1,1.1);p(G+'whoosh-3',f+50,-4,1.2,.3);wumm(f+60,2,.4,.9);p(I+'impactPlank_medium_002',f+60,-3,.7,.4);p(I+'footstep_carpet_001',f+57,-6,1.,.1);p(K_+'card-slide-4',f+70,-5,1.3,0);p(U+'drop_003',f+71,-7,.9)
f=B1+140;p(U+'click_003',f,-6,.6);knarz(f+2,-7,0,.45);klick(f+4,-4,0,.6);zunge(f+9,3,1,0);[p(Q+'creak3',f+10+i*2,-9,1.1+.1*i,0,cut=2) for i in range(4)];ratsch(f+11,f+17,-3,-.1,1.2);ab(f+17,0,-.1);lappen(f+18,f+23,2.,-8,.1);p(I+'impactSoft_medium_003',f+22,-5,1.2,-.3);klatsch(f+24,2,.2,.7);p(G+'spring-3',f+24,-8,.6,.2)
hui(f+31,-3,.5,.1);knarz(f+32,-8,.1,.4);hui(f+37,0,.6);schlag(f+40,5,0,.8);wumm(f+40,1)
f=B1+184;p(I+'impactPlank_medium_003',f+2,-6,.6);krach(f+4,0,0,.9);wumm(f+4,2);[p(G+'paper-%d'%(1+i%5),f+4+i,-5,1.*R.uniform(.8,1.3),R.uniform(-.5,.5)) for i in range(6)];hui(f+7,-1,.7,-.4);p(I+'impactSoft_heavy_002',f+15,-4,1.,-.5);[p(K_+'card-place-%d'%(1+i%4),f+13+i*2,-15,1.6,.3) for i in range(4)];stampf(f+12,-6,.3);stampf(f+16,-5,.1);knarz(f+17,-10,0,.6);p(U+'drop_002',f+18,-3,.45);klick(f+27,-10,0,.6)
f=B1+214;klatsch(f+2,-2,-.2,1.2)
for i,x in enumerate((4,10,16,22,28,33)): boing(f+x,-1,.5*(-1)**(i+1),.85+.1*i);p(I+'impactPlank_medium_00%d'%(i%5),f+x,-7,1.1,.5*(-1)**(i+1))
[(hui(f+x-2,-3,.8,s),p(Q+'knifeSlice',f+x,-5,.8,s),p(I+'impactPlank_medium_001',f+x+1,-8,.7,s)) for x,s in((9,-.5),(15,.5),(21,-.5))]
f=B1+248;lauf(f,f+7,G+'whoosh-3',-1,(1.6,.8),fi=.1,fo=.02);schlag(f+7,5,0,.8);boing(f+8,0,0,.6);p(I+'impactPlate_heavy_002',f+7,-4,.8);hui(f+9,-4,1.5);[p(G+'clock_tick-1',f+10+i*1.6,-10,1.3-.08*i,.1) for i in range(4)]
f=B1+264;p(Q+'cloth1',f+2,-8,1.2,-.2);hui(f+3,-7,1.4,-.2);klick(f+13,-3,.2,.7);knarz(f+12,-9,.2,.5);hui(f+21,-2,1.2);boing(f+23,-1,.2);schlag(f+23,1,.2);hui(f+28,0,.8,-.1);p(Q+'knifeSlice',f+29,-1,.7);p(Q+'drawKnife2',f+29,-5,.9);hui(f+34,-2,1.4);boing(f+36,0,-.2,1.2);schlag(f+36,2,-.2);ratsch(f+38,f+44,-1,0,1.4);zunge(f+38,2,0);ab(f+42,0,.2,1.3)
p(G+'page_turn-3',B1+308,-6,.9);[p(G+'spring-4',B1+312+i*2,-13,1.5+.2*i,-.2) for i in range(3)];lappen(B1+312,B1+322,3.,-11,-.2)
# where he's ticklish
f=B2;stampf(f+1,-3,.2);knarz(f+5,-10,.2,.5);bau(f+4,-3,-.3,1.4);bau(f+8,-3,0,1.4);hui(f+3,-6,1.3,-.2);[p(I+'footstep_carpet_00%d'%i,f+11+i,-7,1.6,-.3) for i in range(4)];p(G+'squish-1',f+15,-2,1.2);klatsch(f+15,-4,0,1.4);p(G+'roar-2',f+16,-14,2.2,0,cut=10,fade=.1);ratsch(f+17,f+27,-5,0,.8);[p(Q+'creak3',f+17+i*2.4,-10,1.2+.1*i,0,cut=2) for i in range(4)]
quietsch(f+28,-3,1.5,0,2,8);p(G+'steam_whistle-1',f+28,-6,1.5,0,cut=8,fade=.1);wumm(f+28,-4);hui(f+37,-1,1.,-.1);bau(f+37,-5,0,2.);zunge(f+42,4,0,-.1);klatsch(f+42,1,-.1);klatsch(f+43,-2,-.1,1.2);klick(f+46,-6,.2,.7);[p(U+'drop_003',f+45+i*4.5,-14,1.5+.2*(i%2),-.1) for i in range(2)]
p(Q+'cloth2',f+57,-7,1.);hui(f+61,-4,1.3);klatsch(f+64,2,.2,.9);p(I+'impactMetal_medium_001',f+64,-6,.8,.2);klatsch(f+67,2,-.2,1.1);p(G+'wing_flap-1',f+68,-1,.8,-.2);lappen(f+68,f+74,2.,-8)
f=B2+74;lauf(f,f+68,G+'wind-3',-12,(1.1,1.5),fi=.05,fo=.05);[p(G+'wing_flap-%d'%(1+i%2),x,-9,1.1,.2) for i,x in enumerate(np.arange(f,f+68,7.))];lappen(f,f+68,7.,-13,.2);[(zunge(f+x,2,-2,-.2),hui(f+x+4,-3,.5,-.1)) for x in(1,20)];hui(f+34,-1,.8)
f=B2+112;[(lauf(f+h,f+h+5,G+'zipper-1',-5,(.8,1.7),fi=.02,fo=.05,x=s),hui(f+h,-2,.9+.05*i,s),p(I+'impactPlank_medium_00%d'%i,f+h+6,-10,.9,s*.6)) for i,(h,s) in enumerate(((3,-.6),(9,.6),(15,-.3),(21,.6),(25,-.6)))];[hui(f+x,-6,.6,(-1)**i*.7) for i,x in enumerate((0,6,12,18,24))]
f=B2+142;lauf(f,f+9,G+'whoosh-3',-2,(.6,1.4),fi=.2,fo=.02);krach(f+9,1,.1,1.1);p(I+'impactBell_heavy_001',f+9,-3,.8,.1);p(I+'impactMetal_heavy_001',f+9,0,.9,.1);wumm(f+9,0);[p(G+'clock_tick-1',f+11+i*1.1,-9,1.6-.1*i,.3) for i in range(5)]
f=B2+160;wind(f,f+26,-20,1.);zunge(f+4,3,0,.2);ratsch(f+4,f+7,-3,.1,1.5);ab(f+5,-1,.2);hui(f+7,-4,1.,.5);zunge(f+10,3,0,-.1);ratsch(f+10,f+13,-3,0,1.5);ab(f+11,-1,0);lappen(f+12,f+18,2.,-9,.4);p(U+'drop_003',f+17,-8,1.);lauf(f+20,f+26,G+'whoosh-3',-3,(1.5,.8),fi=.1,fo=.02)
wumm(B2+187,-2,0,1.2);p(Q+'bookPlace1',B2+189,0,.8);p(G+'page_turn-1',B2+190,-5,.8);p(G+'page_turn-4',B2+196,-13,.7)
# there was one thing left
f=C1;hui(f,-2,.5);p(G+'wing_flap-1',f+1,-3,.6);wumm(f+5,3,-.1,.8);knarz(f+10,-6,-.1,.4);klick(f+13,-4,-.1,.6);p(Q+'cloth1',f+14,-8,.7);p(K_+'card-slide-1',f+18,-6,.8,.2);ratsch(f+19,f+34,0,.2,.6);p(G+'thunder-1',f+30,-13,.7,0,cut=40,fade=.8);ab(f+34,-1,.2,.6);lappen(f+35,f+42,2.4,-7,.1);klatsch(f+42,0,-.3,.7);lauf(f+32,f+48,Y+'spaceEngineLow_002',-16,(1.,.4),fi=.1,fo=.4)
lauf(f+46,f+68,F+'fridge-1',-27,.5,fi=.2,fo=.1);p(U+'drop_002',f+52,-6,.45);p(U+'drop_002',f+58,-7,.55);p(U+'click_001',f+54,-12,.8);p(U+'click_001',f+55,-14,1.);knarz(f+60,-9,0,.4);zunge(f+66,4,0,-.2);zunge(f+70,3,1,0);ratsch(f+71,f+86,-6,-.1,.8);[p(Q+'creak3',f+74+i*3,-11,1.1+.05*i,0,cut=3) for i in range(5)];p(G+'heartbeat-1',f+92,-3,1.,0,cut=13,fade=.1);p(U+'drop_003',f+97,-6,1.4)
[p(U+'glass_001',f+x,-7,1.8) for x in(107,114)];p(K_+'card-slide-3',f+105,-11,1.2,-.2);p(K_+'card-slide-3',f+112,-11,1.4,-.2);klatsch(f+120,1,-.2,1.2);p(U+'pluck_001',f+121,-8,1.3)
# got it
f=C2;[p(I+'footstep_concrete_00%d'%(i%5),f+i*2.7,-5,1.2,-.4+.1*i) for i in range(4)];[stampf(f+x,-1,.3) for x in(1,6)];zunge(f+8,3,0,0);p(I+'impactPlank_medium_001',f+8,-5,.7,-.2);lauf(f+9,f+30,G+'whoosh-3',-9,.7,fi=.1,fo=.2);lauf(f+9,f+29,I+'footstep_carpet_001',-9,.5,fi=.05,fo=.1);lauf(f+9,f+29,U+'scratch_001',-15,.6,fi=.05,fo=.1);klatsch(f+27,2,-.2,1.2);p(G+'squish-1',f+27,-6,1.2,-.2)
f=C2+32;[p(Q+'creak1',f+1+i*4,-7,.9+.08*i,-.1,cut=4) for i in range(3)];ratsch(f+4,f+13,-9,-.1,.6);p(U+'drop_002',f+5,-3,.5);hui(f+14,-5,1.4);klick(f+17,-3,0,.8);quietsch(f+17,-7,1.4,0,2,4);[p(Q+'creak1',f+20+i*2,-6,1.2+.1*i,-.1,cut=2) for i in range(3)]
ratsch(f+26,f+46,2,-.1,.8);ratsch(f+27,f+46,-2,.2,1.1);[p(I+'footstep_concrete_00%d'%(i%5),f+26+i*2.6,-6,1.2,.02*i) for i in range(8)];[(pof(f+33+i*3,-3,(-.4,0,.4)[i],1.+.2*i),lappen(f+34+i*3,f+42,3.,-11,(-.4,0,.4)[i])) for i in range(3)];ratsch(f+46,f+57,2,0,1.2);[p(Q+'creak3',f+46+i*2,-9,1.4+.1*i,0,cut=2) for i in range(5)];ab(f+57,3,0,.8);p(G+'whip-1',f+57,0,.8);hui(f+58,0,.7,.4)
f=C2+92;lappen(f,f+9,2.5,-7,0);hui(f+2,-7,.6);p(I+'impactSoft_medium_001',f+9,-2,1.2,-.1);p(G+'paper-2',f+9,-4,.8,-.1);wumm(f+12,2,.3);p(I+'impactPlank_medium_002',f+12,-3,.6,.3);[p(I+'impactSoft_heavy_001',f+x,-5-2*i,.9,.3) for i,x in enumerate((21,30))];ab(f+21,-5,-.1,1.1);hui(f+21,-8,1.3);lauf(f+28,f+34,F+'generator-1',-18,(.5,.9),fi=.2,fo=.02,x=.3)
# everything back
f=D1;lauf(f,f+74,F+'generator-1',-20,(.6,1.3),fi=.05,fo=.1,x=.2);lauf(f,f+74,G+'zipper-1',-14,(.8,1.6),fi=.05,fo=.1,x=.2);KX=lambda T:-700+T*T*.9 if T<26 else 608.4-700+(T-26)*47
hin=lambda x:next((k for k in range(90) if (-700+k*k*.9*(k<26)+(608.4+(k-26)*47)*(k>=26))>=x),None)
for i,x in enumerate((-520,-300,330,560,760,1010,1330,1500,1760,2060,2330)):
    u=hin(x)
    if u is not None and u<70: klatsch(f+u+4,-3,-.1,1.+.06*(i%5));pof(f+u+4,-4,-.1,.8+.08*(i%5));hui(f+u,-10,1.3)
for k in range(-2,7):
    u=hin(k*430+210)
    if u is not None and u<69: wumm(f+u+5,-6,-.2,1.3);klatsch(f+u+5,-3,-.2,.7);p(I+'impactPlank_medium_00%d'%(k%5),f+u+5,-6,.7,-.2)
[p(I+'footstep_concrete_00%d'%(i%5),f+12+i*3.3,-11,1.3,-.2) for i in range(18)]
f=D1+74;lauf(f,f+8,G+'whoosh-3',-3,(1.5,.8),fi=.1,fo=.02,x=-.3);krach(f+8,0,0,1.1);wumm(f+8,0);p(G+'bicycle_horn-1',f+9,-6,.9,0,cut=6,fade=.1);[p(Q+'creak2',f+12+i*4,-9,1.2-.1*i,0,cut=3) for i in range(3)];hui(f+11,-6,1.3);p(I+'impactMetal_medium_002',f+16,-1,1.2);p(I+'impactMetal_light_002',f+20,-9,1.3)
f=D1+100;p(Q+'cloth2',f,-8,1.);hui(f+5,-1,.9);klatsch(f+12,4,.2,.7);wumm(f+12,0,.2,1.1);p(I+'impactBell_heavy_000',f+12,-8,1.2,.2);[p(U+'glass_001',f+13+i*2,-9-.5*i,1.4+.1*i,.2) for i in range(6)];p(I+'footstep_carpet_002',f+21,-4,1.,-.2);knarz(f+17,-14,.2,1.);p(U+'question_002' if 0 else U+'drop_003',f+30,-9,1.2,-.1);lauf(f+12,f+84,G+'crickets-1',-30,1.,fi=.4,fo=.2)
f=D1+138;bau(f+2,-9,.2,1.8);[p(Q+'creak3',f+3+i*1.5,-10,1.2,.1,cut=2) for i in range(2)];ratsch(f+6,f+12,0,.1,1.2);ab(f+12,-1,.1);wumm(f+17,-5,.2,1.5);p(I+'impactSoft_medium_002',f+17,-3,1.4,.2);[p(I+'footstep_carpet_00%d'%(i%5),f+20+i*2.8,-11,1.8,.2) for i in range(5)];hui(f+32,-5,1.5,.2);pof(f+34,0,.2,1.2);[bau(f+x,-6,.2,1.4) for x in(37,42)]
# six
f=D2;p(Q+'bookOpen',f,-5,1.);lappen(f+2,f+12,3.,-13,.2);hui(f+11,-5,1.1,.2);klatsch(f+14,4,.2,.8);wumm(f+14,-3,.2);p(U+'drop_002',f+19,-7,.6,.1);p(U+'drop_002',f+27,-8,.7,.1);p(U+'click_001',f+29,-12,1.,.1);p(U+'click_001',f+30,-14,1.2,.1)
f=D2+46;wind(f,f+42,-28);lauf(f,f+42,G+'crickets-1',-25,1.,fi=.1,fo=.2);[p(I+'footstep_carpet_00%d'%(i%5),f+14+i*2,-13,1.7,.1) for i in range(5)];p(Q+'cloth3',f+24,-13,1.2,0);[p(Q+'cloth3',f+28+i*5,-19,1.5,0) for i in range(3)]
f=D2+88;p(Q+'bookClose',f,0,.8);lauf(f+4,f+50,F+'fridge-1',-29,.5,fi=.2,fo=.02);p(U+'drop_002',f+12,-4,.45);p(U+'click_001',f+20,-11,.8);p(U+'drop_002',f+22,-8,.55);p(U+'click_001',f+25,-11,.8);p(U+'drop_002',f+30,-8,.5);ratsch(f+34,f+46,-9,.1,.6);klick(f+50,-2,0,.6)
m.musik(sys.argv[4],1.,((0,-3),(52,0),(A2,0),(A2+46,1),(A2+114,0),(A2+160,2),(B1,0),(B1+64,0),(B1+140,0),(B1+186,2),(B1+214,0),(B2,0),(B2+74,0),(B2+160,1),(C1,0),(C1+46,2),(C2,0),(D1,1),(D2,2),(N,2)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
