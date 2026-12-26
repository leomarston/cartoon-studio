"""python3 lang_sound.py <folder with the sounds> <silent film> <film with sound> <long_music.wav out of noten.py>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1904;m=start(sys.argv[1],N,91);A1,A2,B1,B2,B3,B4,B5,B6,B7,C1,C2,C3,C4,C5,C6,D1,D2,D3,D4,D5,D6,D7,E1,E2,E3,E4,F1,F2,F3,F4,G1,G2,G3=0,88,122,156,214,261,313,359,403,445,485,513,571,607,665,729,791,831,883,932,998,1020,1088,1160,1220,1282,1360,1439,1463,1548,1614,1696,1772
def quak(f,db=-5.,r=.45,x=0.): p(G+'frog-%d'%(1+int(f)%4),f,db,r,x);p(G+'roar-3',f,db-7,r*1.2,x,cut=16,fade=.2)      # the toad: a frog, much slower
def zunge(f,db=-3.,x=0.,r=1.): p(G+'whip-1',f-3,db,.75*r,x);p(G+'whoosh-4',f-4,db-3,.9*r,x);p(G+'squish-%d'%(1+int(f)%5),f,db-2,.8*r,x)
def hieb(f,db=0.,x=0.,r=1.): p(I+'impactPunch_heavy_00%d'%(int(f)%5),f,db,.8*r,x);p(I+'impactSoft_heavy_00%d'%(int(f)%5),f,db-2,.8*r,x);p(G+'ground_slam-%d'%(1+int(f)%5),f,db-4,1.*r,x)
def bumm(f,db=2.,x=0.,r=1.): hieb(f,db,x,.8*r);p(Y+'lowFrequency_explosion_000',f,db-3,.9*r,x,cut=30,fade=.6);p(Y+'explosionCrunch_00%d'%(int(f)%5),f,db-8,.6*r,x);p(I+'impactPlank_medium_00%d'%(int(f)%5),f,db-6,.6*r,x)
def broeckel(f,n=8,db=-14.,x=0.): [p(I+'impactMining_00%d'%R.randrange(5),f+2+i*1.8+R.uniform(0,1),db-i*.6,1.2+R.uniform(-.2,.4),x+R.uniform(-.3,.3)) for i in range(n)]
def schatt(f,db=-8.,r=.7,x=0.): p(Y+'forceField_00%d'%(int(f)%5),f,db,r,x,cut=22,fade=.4);p(G+'portal-%d'%(1+int(f)%4),f,db-5,r,x,cut=20,fade=.4)   # what a shadow sounds like
def lampe(f,db=-6.,r=1.,x=0.): p(U+'switch_003',f,db-2,1.2*r,x);p(I+'impactGlass_light_00%d'%(int(f)%5),f,db-7,1.4*r,x);p(G+'ding-1',f,db-14,1.1*r,x)
def lampe_weg(f,db=-8.,x=0.): p(U+'switch_003',f,db,.6,x);p(I+'impactMetal_medium_00%d'%(int(f)%5),f,db-4,.7,x)
def satz(f,l,db=-7.,x=0.,r=1.): p(Q+'cloth%d'%(1+int(f)%4),f,db-3,1.4,x);hui(f,db,1.3*r,x);schritt(f+l,db,x,1.1);p(Q+'cloth%d'%(1+int(f+1)%4),f+l,db-6,1.2,x)
def lauf_(a,b,per,db=-8.,x=0.):
    f=a;i=0
    while f<b: schritt(f,db-(2.5 if i%2 else 0),x+.05*(i%2),1.05);p(Q+'cloth%d'%(1+i%4),f+1,db-12,1.6,x);f+=per*(.54 if i%2==0 else .46);i+=1
def nacht(a,b,db=-27.): lauf(a,b,G+'crickets-2',db,1.,fi=.5,fo=.4);lauf(a,b,G+'wind-4',db-5,.6,fi=.5,fo=.4)
def ketten(a,b,st=3.,db=-12.,x=0.): [p(G+'chain-%d'%(1+int(f)%4),f,db,.8+.2*math.sin(f),x,cut=7,fade=.1) for f in np.arange(a,b,st)]
def stahl(f,db=-5.,x=0.,r=1.): p(G+'clang-%d'%(1+int(f)%4),f,db,.8*r,x);p(I+'impactMetal_heavy_00%d'%(int(f)%5),f,db-2,.7*r,x);p(Y+'impactMetal_00%d'%(int(f)%5),f,db-8,.7*r,x)
def verwandelt(a,h,cat=True): [schatt(a+i*6,-13+2*i,.6+.12*i) for i in range(4)];lauf(a,h,G+'wind-3',(-15),(.7,1.7),fi=.3,fo=.05);bumm(h,0,0,1.1);p(G+'whip-1',h,-4,.8)
# rabbits
nacht(A1,A2,-31);[p(Q+'cloth%d'%(1+i%4),A1+8+i*5.7,-17,1.8,.3) for i in range(5)];p(U+'drop_003',A1+18,-14,1.5);p(Q+'cloth2',A1+36,-10,1.3,.4);p(U+'drop_003',A1+36,-11,.9);[p(I+'impactWood_light_00%d'%(i%5),A1+42+i*3.9,-13,1.6,-.2) for i in range(2)]
hui(A1+50,-6,1.4,-.1);p(G+'chop_food-1',A1+53,-3,.9);schatt(A1+54,-10,1.1);[p(Q+'cloth%d'%(1+i%4),A1+59+i*3.5,-14,1.6,.4) for i in range(6)];hui(A1+66,-14,.8);p(U+'tick_002',A1+74,-10,1.1)
bumm(A2+12,-7,.7,.8);klirr(A2+13,-15,.4);broeckel(A2+12,5,-20);bumm(A2+24,-3,.6,.8);klirr(A2+25,-12,.4);broeckel(A2+24,7,-17);p(U+'drop_003',A2+22,-13,1.2)
# the lamps come on, and one goes
[lampe(B1+3+i*5,-7,1.+.12*i,-.6+.4*i) for i in range(4)];lauf(B1,B1+26,F+'fridge-1',-30,1.8,fi=.2,fo=.05);zunge(B1+26,0,-.1,.8);stahl(B1+27,-6);p(G+'electric-1',B1+27,-14,1.2,0,cut=9);hui(B1+29,-3,.7,-.5);broeckel(B1+27,6,-15)
hieb(B2+8,-3,-.3,.8);[p(I+'impactMetal_medium_00%d'%(i%5),B2+11+i*3.5,-9,.8,-.2) for i in range(3)];p(G+'squish-1',B2+19,-2,.45,-.2);p(G+'bubbles-2',B2+22,-7,.5,-.2);p(Y+'forceField_000',B2+27,-13,.6,-.2);quak(B2+38,-6,.42,-.2);nacht(B2,B3,-32)
p(Q+'creak1',B3+2,-9,.45,-.5);hui(B3+8,0,.5,-.3);lauf(B3+8,B3+22,G+'wind-3',-10,(1.6,.6),fi=.1,fo=.05);bumm(B3+22,5,.2,.7);klirr(B3+24,-7,.5);klirr(B3+27,-12,-.5);broeckel(B3+22,10,-12,.2);zunge(B3+33,-5,.4);lampe_weg(B3+34,-7,.5)
# and he
lauf_(B4,B4+9,4.5,-6);quietsch(B4+9,-9,1.7,0,1,8);p(U+'drop_003',B4+14,-12,1.2);p(Q+'cloth3',B4+24,-14,1.);schatt(B4+30,-13,.8,.3);[p(U+'drop_002',B4+f,-12,.7) for f in(34,42)]
[p(G+'pencil-1',B5+3+i*6.2,-19,1.5,.1,cut=4) for i in range(4)];p(G+'cat-2',B5+10,-15,1.2,.2);p(U+'drop_003',B5+25,-11,.8);p(Q+'cloth1',B5+32,-13,1.3)
lauf(B6,B6+12,G+'wind-4',-17,.8,fi=.1,fo=.2);schatt(B6+2,-10,.6,-.3);p(Q+'creak1',B6+10,-8,.5,cut=8);hui(B6+15,-5,.9,.2);p(G+'chop_food-2',B6+21,1,.65);p(G+'squish-2',B6+22,-5,.5);p(G+'bubbles-3',B6+28,-10,.6,-.3);p(U+'drop_003',B6+36,-9,1.4,.4);p(G+'cat-3',B6+37,-15,1.3,.4)
verwandelt(B7,B7+24);kralle(B7+27,-8);p(Q+'drawKnife1',B7+27,-10,1.3)
# small and big
hui(C1,-7,1.2,-.4);schritt(C1+6,-5,-.4,.8);plumps(C1+6,-9,-.4,1.3);[p(U+'tick_002',C1+20+i*4,-9,1.2+.1*(i%2),-.4) for i in range(4)];quak(C1+22,-9,.4,.3);p(Q+'creak1',C1+31,-9,.4,.3)
zunge(C2+7,1,-.2);bumm(C2+7,2,-.2);broeckel(C2+8,7,-12);satz(C2+5,15,-7,.2)
for i,h in enumerate((12,26,38,50)): zunge(C3+h,-1,-.5+.1*i,1.+.05*i);hieb(C3+h,-3,-.4);broeckel(C3+h,5,-14,-.3)
[satz(C3+a,l,-7,.05) for a,l in((2,12),(16,12),(29,11),(42,16))];lauf(C3,C4,G+'wind-4',-19,1.4,fi=.1,fo=.2)
p(G+'spring-2',C4+4,-7,.7);p(G+'squish-3',C4+4,-3,.8);lauf_(C4+7,C5,3.2,-8,-.1);[p(G+'squish-%d'%(1+i%5),C4+7+i*3.2,-9,1.3,-.1) for i in range(9)];lauf(C4,C5,G+'wind-4',-17,1.6,fi=.1,fo=.1);quak(C4+22,-8,.5,.3)
for i,h in enumerate((6,12,18)): hui(C5+h-2,-4,1.5);kralle(C5+h,-3);p(Q+'chop',C5+h,-6,1.2)
p(U+'tick_002',C5+26,-10,1.3);p(U+'drop_003',C5+36,-9,.7);lauf(C5+40,C6+1,G+'wind-3',-9,(.6,1.3),fi=.4,fo=.05);p(Q+'creak1',C5+46,-7,.4,.2);p(U+'drop_003',C5+43,-12,1.3)
p(G+'thunder-1',C6+1,-6,1.4,0,cut=20,fade=.3);p(G+'wind-1',C6+1,2,1.1,-.1,cut=30,fade=.5);p(G+'roar-2',C6+1,-6,.5,.2,cut=14,fade=.2);[hui(C6+4+i*5,-10,1.4+.1*i,.3-.2*i) for i in range(7)];p(Q+'cloth4',C6+19,0,.9);p(Q+'cloth2',C6+20,-3,1.2);p(G+'spring-4',C6+20,-12,1.1)
bumm(C6+38,3,-.2,1.1);broeckel(C6+38,12,-11,-.2);p(G+'dig-1',C6+39,-4,.8,-.2);p(Q+'cloth3',C6+46,-10,1.,-.2)
# but look
nacht(D1,D3,-29);broeckel(D1,4,-20);schatt(D1+3,-12,1.3);p(Q+'cloth1',D1+9,-13,1.2);p(U+'drop_002',D1+17,-9,.8);hui(D1+24,-10,.6);ketten(D1+26,D1+34,4.,-20,.2);p(Q+'creak3',D1+33,-13,.5,.3);hui(D1+37,-11,.5);p(Q+'creak1',D1+44,-14,.5);p(U+'drop_003',D1+53,-9,1.3)
[p(G+'drink-%d'%(1+i%2),D2+4+i*3.6,-9,.9,-.2,cut=4) for i in range(7)];lauf(D2+4,D2+29,G+'bubbles-1',-13,.7,fi=.1,fo=.1);[p(I+'impactMetal_light_00%d'%(i%5),D2+5+i*3.1,-15,1.2,.1) for i in range(8)];p(G+'chop_food-1',D2+29,-1,.6,-.2);p(G+'bubbles-3',D2+33,-8,.5,-.2);p(U+'drop_003',D2+33,-11,.8)
verwandelt(D3,D3+24);[(stahl(D3+24+i*4,-5+i,.1*i,1.-.06*i),ketten(D3+24+i*4,D3+27+i*4,2.,-13)) for i in range(4)];quietsch(D3+41,-19,.7,0,1,9)
lauf(D4,D4+20,G+'wind-3',-6,(1.8,.6),fi=.1,fo=.03);ketten(D4+12,D4+20,2.,-7,.1);hui(D4+12,-3,.7);stahl(D4+20,2,.2,.8);hieb(D4+20,0,.2);[p(Q+'creak1',D4+27+i*9,-7,.5-.05*i,.2,cut=9) for i in range(3)];p(G+'squish-1',D4+21,-4,.5,.3)
f=D5+2.
for i in range(14): x=.7*math.sin(i*1.7);hui(f,-7+min(5,i*.5),.55+.05*i,x);f+=max(2.8,7.2-.55*i)
lauf(D5,D5+56,G+'helicopter-1',-19,(.5,1.),fi=.6,fo=.1);[p(Q+'creak3',D5+4+i*8,-12,.6+.05*i) for i in range(6)];stahl(D5+55,-2,.2,.9);ketten(D5+55,D5+64,3.,-10,.2);quak(D5+60,-9,.5,.2)
# the sun
p(I+'impactBell_heavy_000',D6+13,-9,.45);p(U+'glass_001',D6+13,-12,.8);lauf(D6,D7+30,G+'wind-4',-24,.5,fi=.4,fo=.3);p(G+'crow-1',D6+4,-24,.8,.5)
[(schatt(D7+f,-9,1.4-.02*f,.1),p(G+'electric-1',D7+f,-20,.9,.1,cut=5)) for f in(8,11,15,18,21)];p(U+'drop_003',D7+22,-10,1.4,.2);p(U+'drop_003',D7+28,-7,.7,.2);lauf(D7+30,D7+40,G+'wind-3',-6,(1.5,.7),fi=.1,fo=.02);bumm(D7+40,6,0,.65);bumm(D7+41,0,.3,.9);broeckel(D7+41,14,-10);klirr(D7+45,-12,.5)
# nobody there
nacht(E1,E3,-27);broeckel(E1,4,-19);p(Q+'cloth1',E1+9,-12,1.1);schritt(E1+12,-12);p(U+'drop_003',E1+28,-12,1.);[(zunge(E1+20+i*7,-6,-.6+.3*i,1.1),lampe_weg(E1+21+i*7,-5,-.6+.3*i)) for i in range(5)];p(G+'squish-1',E1+58,-9,.45,.4)
[plumps(E2+f,-5,0,.5) for f in(1,)];p(U+'drop_002',E2+3,-8,.5);lauf(E2+10,E3+60,Y+'spaceEngineLow_002',-17,(.5,.8),fi=.6,fo=.5);p(Y+'forceField_002',E2+12,-8,.5,0,cut=30,fade=.4);quak(E2+14,-7,.36);p(U+'switch_003',E2+28,-3,.7);p(I+'impactPlate_heavy_001',E2+28,-6,.7);schatt(E2+41,-5,.5);p(Y+'lowFrequency_explosion_000',E2+41,-7,.7,0,cut=30,fade=.6)
p(U+'drop_002',E3+5,-9,.6);p(Q+'creak1',E3+5,-14,.5,cut=6);p(U+'drop_003',E3+21,-12,1.2);p(Q+'cloth3',E3+25,-13,1.2);schatt(E3+30,-11,.5,.3);p(Q+'cloth2',E3+42,-12,1.3);p(U+'drop_003',E3+53,-10,1.5)
# a rabbit
p(Q+'cloth4',E4+1,-9,1.4);[p(Q+'cloth%d'%(1+i%4),E4+8+i*3.5,-15,1.9) for i in range(2)];schatt(E4+16,-4,.6,.1);p(U+'drop_002',E4+24,-8,.6,.1);lauf(E4+30,E4+40,G+'wind-3',-13,.8,fi=.2,fo=.1);bumm(E4+42,2,.1,.8);bumm(E4+49,3,.1,.75);klirr(E4+43,-11,-.5);klirr(E4+50,-10,.5);p(G+'squish-1',E4+67,-2,.4);p(G+'bubbles-3',E4+69,-9,.5)
hui(F1+7,1,.5,-.2);p(Q+'cloth3',F1+7,-6,.5,-.2);zunge(F1+12,1,-.4);hieb(F1+12,0,-.5);broeckel(F1+12,6,-13,-.5);bumm(F1+26,4,.0,.7);broeckel(F1+26,8,-13);p(Q+'creak1',F1+36,-7,.4);p(G+'spring-3',F1+43,-6,.6);bumm(F1+47,7,.2,.8);p(G+'thunder-1',F1+47,-7,1.2,.2,cut=26,fade=.5);p(G+'slap-1',F1+47,-1,.6,.2);lauf(F1+52,F2,G+'wind-3',-9,(1.,2.2),fi=.1,fo=.2,x=.3)
p(Q+'cloth2',F2+5,-7,1.4);p(U+'pluck_001',F2+7,-7,.7);hui(F2+7,-5,1.3);[p(I+'impactWood_light_00%d'%(i%5),F2+12+i*5.7,-9,1.2) for i in range(2)]
# a wolf
schatt(F3+3,-3,.45,-.1);p(G+'ground_slam-3',F3+4,-3,.8,-.1);p(G+'roar-1',F3+10,-3,.65,-.1,cut=16,fade=.2);lauf(F3+4,F3+24,G+'wind-3',-7,(2.2,.7),fi=.2,fo=.02,x=.2);bumm(F3+24,6,0,.8);p(G+'chop_food-3',F3+24,3,.45);p(G+'squish-2',F3+25,-3,.5)
[(hui(F3+31+i*6.6,-5,.7,-.3 if i%2 else .3),p(I+'impactMetal_medium_00%d'%(i%5),F3+34+i*6.6,-7,.8,.1),klirr(F3+34+i*6.6,-11,.1)) for i in range(3)];hui(F3+53,1,.8,.1);p(G+'whip-1',F3+53,-7,.6);lauf(F3+54,F3+63,G+'wind-3',-10,(.8,1.6),fi=.1,fo=.02);bumm(F3+63,4,0,.9);p(G+'chop_food-3',F3+63,3,.5);[klirr(F3+68+i*6,-9,.1) for i in range(2)];p(G+'roar-2',F3+34,-8,.7,0,cut=30,fade=.3);p(G+'bubbles-1',F3+66,-6,.5,.1,cut=22,fade=.2)
for f in(3,9,15,21,27): p(G+'bubbles-2',F4+f,-4,.5+.03*f,.2);p(G+'pop-3',F4+f,-2,.6+.02*f,.2);quak(F4+f,-7,.5+.012*f,.2)
[(p(I+'impactMetal_medium_00%d'%(i%5),F4+5+i*2.6,-11,1.+.05*i,.3-.06*i),hui(F4+5+i*2.6,-13,1.2+.05*i,.3-.06*i)) for i in range(11)];schatt(F4+38,-10,.6);p(Y+'forceField_002',F4+34,-13,.7,.2,cut=20,fade=.5);nacht(F4+36,G1,-26);p(U+'drop_002',F4+45,-13,.7);p(U+'tick_002',F4+55,-12,.8)
# one here, one there
nacht(G1,N,-29)
for i,b in enumerate((14,20,26,31,36,42,47,56)): x=(-.7,-.35,0,.3,.6,.8,-.5,.1)[i];p(I+'impactMetal_heavy_00%d'%(i%5),G1+6+i*2.2,-6,1.2+.05*i,x);p(G+'clang-%d'%(1+i%4),G1+6+i*2.2,-10,1.2,x);p(I+'impactWood_heavy_00%d'%(i%5),G1+6+i*2.2,-9,1.,x);lampe(G1+b,-4,.9+.06*i,x)
[p(U+'switch_003',G1+60+i,-14,1.1,-.4+.3*i) for i in range(3)];lauf(G1+40,G2,F+'fridge-1',-31,1.8,fi=.3,fo=.2)
p(Q+'cloth1',G2+3,-14,1.1);[(p(G+'frog-%d'%(1+i),G2+a+1,-7,1.5,.2),p(G+'pop-3',G2+a+1,-5,1.7,.2),lampe(G2+a+2,-15,1.6,.2)) for i,a in enumerate((16,40))];p(U+'drop_003',G2+20,-13,1.4);p(Q+'cloth2',G2+44,-13,1.2);p(G+'squish-4',G2+54,-9,1.8,.2);p(G+'spring-5',G2+54,-16,1.6,.2);p(Q+'cloth4',G2+62,-13,1.5);p(G+'cat-1',G2+66,-17,1.1,-.3)
# home
lauf_(G3,G3+58,12.,-12);lauf_(G3+58,G3+76,12.,-12);[p(Q+'cloth%d'%(1+i%4),G3+24+i*24,-18,1.2) for i in range(2)];p(U+'drop_002',G3+81,-14,.6,.4);p(G+'frog-2',G3+84,-14,1.5,-.2);p(U+'drop_003',G3+92,-11,1.2);p(G+'whip-1',G3+97,-7,1.8,-.2);p(G+'squish-5',G3+100,-7,1.7,-.3);lampe_weg(G3+102,-3,-.4);p(Y+'forceField_002',G3+103,-17,1.4,-.2,cut=14,fade=.4);[p(U+'tick_002',G3+f,-9,.7,.3) for f in(112,)];p(G+'frog-3',G3+118,-12,1.7,-.2)
m.musik(sys.argv[4],1.,((0,1),(A2,1),(B2,1),(B3+20,0),(B5,2),(C2,0),(C6,0),(D1,3),(D3,1),(D5,0),(D6,4),(D7+36,1),(D7+44,-2),(E1+10,3),(E3,3),(E4+36,0),(F1,0),(F3+36,1),(F4+30,2),(G1,3),(G3,4),(N,4)),4.)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
