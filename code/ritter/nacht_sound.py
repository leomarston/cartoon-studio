"""python3 nacht_sound.py <folder with the sounds> <silent film> <film with sound> <nacht_music.wav out of nacht_noten.py>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1664;m=start(sys.argv[1],N,31);A1,A2,A3,B1,B2,B3,C1,C2,C3,C4,D1,D2,D3,E1,E2,E3=0,92,158,270,354,434,550,654,740,858,942,1004,1126,1238,1378,1482
def blech(f,db=-9.,x=0.,r=1.): p(I+'impactPlate_light_00%d'%R.randrange(5),f,db,.9*r*R.uniform(.93,1.07),x);p(I+'impactMetal_light_00%d'%R.randrange(5),f+.4,db-5,.8*r,x)      # he's made of it
def tritt(f,db=-7.,x=0.,r=1.): p(I+'footstep_carpet_00%d'%R.randrange(5),f,db,.7*r,x);p(I+'impactPlate_medium_00%d'%R.randrange(5),f,db-4,.9*r*R.uniform(.94,1.06),x,cut=8);p(I+'impactSoft_medium_00%d'%R.randrange(5),f,db-3,.7*r,x);blech(f+2.5,db-9,x,1.2)
def quiet(f,db=-14.,x=0.,r=1.): p(Q+'creak3',f,db,1.2*r,x,cut=9)
def klonk(f,db=0.,x=0.,r=1.): p(I+'impactMetal_heavy_00%d'%(int(f)%5),f,db-1,.9*r,x);p(I+'impactPlate_heavy_00%d'%(int(f)%5),f,db-3,1.*r,x);p(I+'impactBell_heavy_00%d'%(int(f)%5),f,db-10,1.2*r,x)
def ting(f,db=0.,x=.05,r=1.): p(Q+'knifeSlice',f-1,db-6,1.1*r,x);p(I+'impactMetal_light_00%d'%(int(f)%5),f,db,1.3*r,x);p(I+'impactMetal_medium_00%d'%(int(f)%5),f,db-3,1.3*r,x);p(I+'impactPlate_heavy_00%d'%(int(f)%5),f,db-8,1.3*r,x)
def summ(a,b,db=-23.,r=1.,x=0.): lauf(a,b,F+'fridge-1',db,2.4*r,fi=.1,fo=.1,x=x);lauf(a,b,Y+'spaceEngineSmall_001',db-4,1.3*r,fi=.1,fo=.1,x=x);lauf(a,b,I+'footstep_carpet_003',db-3,2.2,fi=.1,fo=.1,x=x)           # it only cleans
def sog(f,l=8,db=-3.,x=0.,r=1.): lauf(f-8,f+l,G+'wind-3',db-3,(1.6*r,2.4*r),fi=.3,fo=.03,x=x);p(G+'whip-1',f+l-2,db-3,1.3*r,x);p(G+'pop-3',f+l,db+1,.7*r,x);p(G+'bubbles-1',f+l+1,db-6,.6*r,x,cut=8);[p(I+'impactPlate_light_00%d'%(i%5),f+l+2+i*1.6,db-9,.7,x) for i in range(4)]
def pieps(f,db=-9.,r=1.,x=0.): p(U+'confirmation_001',f,db,1.6*r,x)
def bart(f,db=-10.,x=0.,r=1.): p(G+'breath-2',f,db,1.1*r,x,cut=9)
def buerst(a,b,db=-12.,x=0.,r=1.,st=3.9): [p(Q+'cloth%d'%(1+i%4),f,db,1.6*r*R.uniform(.95,1.05),x) for i,f in enumerate(np.arange(a,b,st))]
def tapp(f,db=-6.,x=0.): p(I+'impactWood_light_001',f,db,.9,x);p(I+'impactPlate_light_001',f,db-6,1.2,x)
def funk(f,db=-8.,r=1.6): p(U+'glass_001',f,db,r);p(U+'glass_001',f+2,db-4,r*1.25)
def saal_(a,b,db=-33.): lauf(a,b,G+'wind-4',db,.6,fi=.3,fo=.3)
def ticken(a,b,db=-20.): [p(G+'clock_tick-1',f,db,(1. if i%2==0 else .86),.1) for i,f in enumerate(np.arange(a,b,12.))]
saal_(0,B2+31);saal_(B2+53,D1);saal_(D2,N)
# midnight
ticken(2,30,-9);[(p(G+'bell-1',f,-3,.42),p(I+'impactBell_heavy_002',f,-7,.5)) for f in(16,28,40)];p(U+'drop_003',44,-14,1.);p(U+'drop_003',50,-14,1.15);quiet(56,-18);quiet(61,-18,0,1.1);bart(68,-5,0,.8);p(I+'impactSoft_medium_002',69,-14,1.4);[p(I+'impactWood_light_00%d'%i,f,-5,1.4) for i,f in enumerate((77,83))];quiet(75,-8);quiet(81,-8,0,.9);blech(88,-13)
# his rounds
quiet(A2+2,-9);hui(A2+7,-10,.8);klonk(A2+12,-5,0,.8);tritt(A2+12,0,0,.8);[blech(A2+13+i*2,-11-i,.1*(-1)**i) for i in range(4)];[tritt(A2+f,-4,.03*i) for i,f in enumerate((22,33,44))];p(Q+'drawKnife2',A2+48,-10,1.);blech(A2+50,-9);quiet(A2+56,-13)
# he's really good
p(Q+'drawKnife1',A3+1,-7,.9);quiet(A3+14,-12,0,.8);[(hui(A3+f-1,1,1.3+.1*i,.2*(-1)**i),p(Q+'knifeSlice',A3+f,-1,.9+.1*i,.2),blech(A3+f+1,-9)) for i,f in enumerate((22,31,38))];p(I+'impactWood_light_002',A3+23,-10,2.,.2);quiet(A3+48,-14);[(p(Q+'cloth4',A3+f,-15,1.8,.2),p(I+'impactWood_light_00%d'%i,A3+f+12,-6,1.3+.12*i,.2),p(I+'impactMetal_light_001',A3+f+12,-14,1.9,.2)) for i,f in enumerate((56,61,66))];blech(A3+77,-13);bart(A3+94,-9,0,.8);[p(G+'hiss-1',A3+f,-12,1.6,.2,cut=5) for f in(102,104,106)];bart(A3+101,-4,.1,1.)
# something hums
p(U+'click_003',B1+3,-9,1.2,.3);pieps(B1+8,-9,1.,.3);summ(B1+8,B1+58,-20,1.,.2);tapp(B1+58,-2);pieps(B1+60,-14,.8);summ(B1+66,B2,-20,1.05)
# how it looks to him
summ(B2,B2+14,-29);blech(B2+7,-13);quiet(B2+14,-9,0,1.3);p(I+'impactMetal_medium_002',B2+21,0,1.1);p(I+'impactPlate_heavy_001',B2+21,-5,1.2);p(I+'impactMetal_light_002',B2+28,-6,1.);p(G+'thunder-1',B2+31,0,.7,0,cut=24,fade=.5);p(G+'roar-4',B2+31,-1,.45,0,cut=24,fade=.5);lauf(B2+31,B2+53,G+'wind-3',-8,.6,fi=.05,fo=.05);p(Y+'lowFrequency_explosion_000',B2+31,0,.6,0,cut=22,fade=.5);summ(B2+54,B2+80,-29);bart(B2+59,-10,0,.7);blech(B2+66,-9)
# he throws it down
summ(B3+16,B3+52,-23,1.,.3);p(I+'impactPlate_light_002',B3+8,-4,1.1,-.2);p(Q+'metalClick',B3+8,-6,1.,-.2);hui(B3+25,-3,1.,0);klonk(B3+34,-7,.1,1.4);blech(B3+36,-9,.1);sog(B3+48,6,-2,.2);[p(U+'error_00%d'%(1+i%3),B3+56+i*3,-15,1.3,.2) for i in range(3)];p(I+'impactPlate_light_003',B3+60,-10,.8,.2);pieps(B3+64,-7,1.,.2);p(G+'spring-3',B3+66,-5,1.1,.2);p(G+'pop-1',B3+66,0,1.2,.2);hui(B3+69,-9,1.4,.3);p(I+'footstep_carpet_002',B3+77,-9,1.2,.3);buerst(B3+76,B3+116,-15,.2,1.2,5.6);quiet(B3+86,-11,-.2);p(U+'drop_003',B3+100,-14,.8,-.2)
# first try
p(Q+'drawKnife2',C1+2,-6,1.);summ(C1+14,C1+40,-18,1.1);tritt(C1+13,-3);hui(C1+20,3,.9);klonk(C1+22,3,.1,.8);p(Q+'chop',C1+22,1,.7,.1);p(G+'spring-3',C1+23,-6,.6,.1);[p(Q+'creak1',C1+f,-7,1.,0,cut=6) for f in(32,42,50)];[blech(C1+f+1,-9) for f in(32,42,50)];tapp(C1+40,-3,-.4);summ(C1+46,C1+62,-17,1.15,-.2);sog(C1+62,8,1,-.1,.9);p(G+'spring-3',C1+86,-3,1.,.3);p(G+'pop-1',C1+86,1,1.,.3);blech(C1+88,-6,.3);quiet(C1+76,-14)
for i in range(2): tritt(C1+92+i*9,-6,.3,1.3);p(G+'spring-3',C1+92+i*9,-15,1.4,.3)
# so that's what it's for
[tritt(C2+f,-7,.3,1.3) for f in(0,9,18)];quiet(C2+4,-14);p(I+'impactPlate_light_002',C2+22,-7,1.2,.1);p(Q+'drawKnife1',C2+28,0,1.2,.1);p(U+'glass_001',C2+29,-6,1.3,.1);hui(C2+30,-7,1.3);[tritt(C2+30+i*8,-9,-.2,1.) for i in range(7)];pieps(C2+38,-9,1.,.2);[tritt(C2+f,-7,.2,1.3) for f in(45,54,63,72,81)];buerst(C2+58,C2+82,-7,.2,1.5,3.5);funk(C2+74,-7);funk(C2+78,-10,1.9)
# on one leg
tritt(C3+6,-5,-.2);hui(C3+11,-3,1.)
for i in range(8): f=C3+14+i*8;ting(f,2,.04*(-1)**i,(.9,1.,1.1,.95,1.2,.85,1.05,1.25)[i]);tritt(f,-3,-.15,1.1);tritt(f+4,-6,.2,1.4);hui(f-2,-3,1.2+.08*(i%3),.2*(-1)**i)
lauf(C3+79,C3+92,Q+'creak1',-4,(1.,1.5),fi=.05,fo=.05);lauf(C3+79,C3+92,Q+'knifeSlice',-13,.6,fi=.05,fo=.05);p(I+'impactSoft_medium_001',C3+92,-5,.8,.1);sog(C3+93,7,1,0,.95);hui(C3+95,-4,1.,-.2);tritt(C3+101,2,0,.7);klonk(C3+101,-1,0,.7);klonk(C3+103,-3,-.3,1.3);[blech(C3+105+i*2.4,-9-i,-.3,1.3) for i in range(4)];p(G+'spring-3',C3+103,-6,.9,.3);blech(C3+108,-5,.3,.9)
# and the rest
[(p(I+'impactPlate_medium_00%d'%(i%5),C4+f,-2,1.1+.1*i,.1),blech(C4+f+1,-8,.1)) for i,f in enumerate((12,18,24))];quiet(C4+26,-9,.2);summ(C4+28,C4+62,-19,1.1,.2);[sog(C4+f,7,1-i*.4,.1,1.+.12*i) for i,f in enumerate((34,43,50))];hui(C4+53,-4,1.4);klonk(C4+58,0,0,1.5);[blech(C4+60+i*2.2,-6-1.4*i,0,1.3) for i in range(6)];p(U+'drop_003',C4+76,-11,.8);p(U+'drop_003',C4+81,-13,1.)
# tadaa
[(hui(D1+f,-1,1.,.4*(-1)**i),klonk(D1+f+5,1,.2*(-1)**i,.8+.1*i)) for i,f in enumerate((4,13,21,27,35))];p(Q+'drawKnife1',D1+42,2,.9);p(I+'impactBell_heavy_001',D1+43,-3,1.2);p(U+'glass_001',D1+46,-5,1.5);pieps(D1+45,-4,1.2);lauf(D1,D2,F+'fridge-1',-26,1.6)
# he hasn't given up
[p(I+'impactMetal_light_00%d'%i,D2+f,-3,1.) for i,f in enumerate((4,8))];[(hui(D2+f,-9,1.5),p(I+'impactMetal_light_002',D2+f+8,-5,1.),p(I+'impactSoft_medium_002',D2+f+8,-7,1.2)) for f in(10,19)];klonk(D2+36,0,.2,1.5);p(I+'impactMetal_medium_001',D2+37,-1,1.3,.2);quiet(D2+40,-10,.2);[(blech(D2+53+i*2.8,-6,.2*(-1)**i,1.2),hui(D2+53+i*2.8,-11,1.3)) for i in range(6)];hui(D2+69,-1,1.);klonk(D2+81,-3,-.2,1.6);[blech(D2+83+i*2.6,-8-i,-.2,1.4) for i in range(4)];quiet(D2+84,-9,.1);tritt(D2+88,-9,.1);buerst(D2+93,D2+112,-9,-.1,1.7,2.9);funk(D2+112,-5);pieps(D2+114,-12,1.1)
# how the night goes
buerst(D3+2,D3+20,-6,0,1.3,3.9);funk(D3+17,-6);buerst(D3+29,D3+50,-6,0,1.6,3.5);ticken(D3+28,D3+56,-14);funk(D3+45,-6);lauf(D3+56,D3+84,Q+'cloth1',-4,(1.,1.3),fi=.05,fo=.1);lauf(D3+56,D3+84,I+'footstep_carpet_003',-8,1.9,fi=.05,fo=.1);hui(D3+57,-1,.8);[(hui(D3+89+i*3,-7,1.5),p(I+'impactWood_light_00%d'%i,D3+98+i*3,-4,1.2+.12*i)) for i in range(3)];funk(D3+105,-6)
# a crumb
bart(E1+5,-9,0,.6);bart(E1+13,-3,0,.8);p(I+'impactWood_light_003',E1+16,-12,2.2);p(I+'impactWood_light_001',E1+20,-14,2.4);quiet(E1+22,-16);buerst(E1+30,E1+39,-8,0,2.2,2.);p(I+'impactMetal_light_001',E1+40,-3,1.3);p(G+'chop_food-3',E1+42,-3,1.4);p(G+'chop_food-3',E1+46,-7,1.5,0,cut=4);p(U+'drop_003',E1+49,-7,1.4)
buerst(E1+54,E1+96,-13,0,2.2,1.65);summ(E1+54,E1+96,-26,.8);[(p(I+'impactMetal_light_001',E1+f-1,-6,1.4),p(G+'chop_food-3',E1+f,-4,1.5+.05*i)) for i,f in enumerate((64,76,86,94))];tapp(E1+96,0);blech(E1+97,-8,0,1.5);buerst(E1+106,E2,-13,0,2.2,1.65);summ(E1+106,E2,-26,.8);p(Q+'cloth2',E1+112,-11,1.3);p(I+'impactSoft_medium_001',E1+120,-6,1.1);blech(E1+121,-11,0,1.4)
# six
ticken(E2,E2+9,-8);p(G+'bell-1',E2+9,-1,.42);p(I+'impactBell_heavy_002',E2+9,-5,.5);buerst(E2+20,E2+25,-9,0,1.6,2.6);quiet(E2+25,-7);[tritt(E2+f,-2,.2-.1*i,1.1) for i,f in enumerate((32,36,40,44))];hui(E2+45,-3,.9);klonk(E2+51,-2,-.1,.8);tritt(E2+51,0,-.1);blech(E2+53,-9);p(U+'switch_003',E2+60,-6,.8);buerst(E2+62,E2+78,-10,0,2.4,1.3);p(I+'impactWood_light_002',E2+75,-7,.9,.1);p(Q+'cloth1',E2+77,-8,1.);p(U+'click_003',E2+82,-3,1.);pieps(E2+83,-9,.9);tuer_(E2+88,-3,.4,True);p(Q+'creak1',E2+92,-7,.8,.4,cut=12)
# somebody comes in in the morning
[(p(I+'footstep_carpet_00%d'%(i%5),E3+2+i*7,-4,1.1,.4-.07*i),p(Q+'cloth%d'%(1+i%4),E3+4+i*7,-14,1.2,.3)) for i in range(4)];p(I+'footstep_carpet_001',E3+30,-6,1.1,.1);p(Q+'cloth2',E3+39,-4,1.2);p(U+'drop_003',E3+47,-11,1.2);[p(U+'drop_003',E3+f,-14,1.5) for f in(54,57)];p(I+'impactWood_light_001',E3+62,-7,1.5);p(Q+'cloth3',E3+67,-6,1.1);p(G+'chop_food-3',E3+71,-8,1.4);buerst(E3+78,E3+92,-8,.1,1.8,2.4);p(U+'glass_001',E3+98,-9,1.2);p(Q+'cloth4',E3+101,-14,1.6);funk(E3+102,-8);[p(I+'footstep_carpet_00%d'%(i%5),E3+104+i*6,-8-2*i,1.1,.2+.1*i) for i in range(3)];tuer_(E3+120,-10,.5,False)
ticken(E3+112,E3+132,-19);p(U+'switch_003',E3+132,-6,1.2);pieps(E3+133,-6,1.,-.1);buerst(E3+128,E3+176,-13,.1,2.2,1.65);summ(E3+128,E3+180,-26,.8);quiet(E3+138,-9);p(G+'clap-1',E3+145,2,.9);klonk(E3+145,-6,0,1.6);blech(E3+146,-7)
m.musik(sys.argv[4],1.,((0,3),(30,2),(A2,1),(A3,1),(B1,2),(B2,2),(B2+31,1),(B2+53,2),(B3,2),(C1,2),(C2,2),(C3,1),(C3+14,2),(C3+78,2),(C4,2),(D1,1),(D2,2),(D3,1),(E1,2),(E2,3),(E2+20,1),(E3,2),(E3+72,2),(E3+130,0),(N,1)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
