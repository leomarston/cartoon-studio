"""python3 samt2_sound.py <folder with the sounds> <silent film> <film with sound> <samt2_music.wav out of samt2_noten.py>
Where there's wool there's a needle clicking somewhere. When it runs, one hears it run"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1454;m=start(sys.argv[1],N,57);A1,A2,A3,B1,B2,C1,V1,K1,Z1,S1,E1=0,104,208,304,428,612,838,960,1022,1134,1302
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
def masche(a,b,db=-17.,st=1.3,r=1.7,x=0.): [p(Q+'creak2',f,db,r*R.uniform(.94,1.06),x,cut=1.5) for f in np.arange(a,b,st)];[p(U+'click_00%d'%(1+int(f)%5),f,db-3,2.,x,cut=2) for f in np.arange(a,b,st*2)]                  # loops, one after the other
def stein_(f,db=-6.,x=0.,r=1.): p(I+'impactPlate_light_00%d'%(int(f)%5),f,db,2.*r,x);p(U+'glass_001',f+1,db-3,1.6*r,x)
# somebody's better
lauf(0,A1+104,Y+'forceField_000',-29,.6,fi=.2,fo=.1);summt(0,A2,-31);[(hui(f,-7,1.3+.05*i,.4*(-1)**i),stoff(f+1,-11,.3*(-1)**i),laser_(f+3,-15,.3*(-1)**i,1.+.05*i)) for i,f in enumerate((6,12,18,25,31,37,43))];hui(50,0,.8);hui(55,-1,.7);lauf(54,68,Q+'cloth1',-9,(1.6,.8),fi=.05,fo=.2);p(G+'wing_flap-1',56,-6,.8,0,cut=12,fade=.3);p(U+'glass_001',68,-10,1.5)
[p(I+'impactWood_light_00%d'%i,71+i*1.5,-11,2.) for i in range(2)];p(I+'impactPlate_light_001',75,-10,1.5);stein_(77,-8);p(U+'click_003',79,-6,1.4);p(Q+'cloth3',81,-10,2.);p(U+'drop_003',85,-10,1.6);p(I+'impactPlate_light_002',88,-8,1.2);hui(94,0,1.);p(G+'whip-1',95,-6,1.2)
# that's my trick
lauf(A2,A2+42,Y+'computerNoise_000',-31,.8,fi=.05,fo=.05);summt(A2,A2+42,-28);p(U+'switch_003',A2+1,-8,.7);p(Q+'cloth2',A2+16,-10,1.5,-.1);p(U+'drop_003',A2+17,-11,.9,-.1);[p(U+'drop_002',A2+50+i*.7,-14,1.2+.05*i,-.5+.2*i) for i in range(5)];hui(A2+52,-9,.9);[p(U+'pluck_001',A2+53+i*3,-13,1.6) for i in range(3)];p(G+'hiss-1',A2+61,-8,1.3,0,cut=9,fade=.3)
hui(A2+73,-4,1.2,.2);pfote(A2+77,-6,.2);stein_(A2+85,-7,.3);p(U+'glass_001',A2+88,-9,2.,.3);p(U+'drop_003',A2+93,-9,1.8,.2);hui(A2+99,-1,1.4,.5);p(Q+'cloth1',A2+99,-6,1.6,.4)
# he only wants to have a look
lauf(A3,A3+56,F+'fridge-1',-33,1.,fi=.2,fo=.1);[p(G+'clock_tick-1',A3+i*12,-23,1. if i%2 else .88,-.5) for i in range(5)];[nadel(A3+f,-14,.6) for f in np.arange(2,56,5.)];hui(A3+8,-9,1.3);pfote(A3+16,-6);[pfote(A3+18+i*3.5,-10-.3*i,-.05*i) for i in range(7)];[p(Q+'creak3',A3+f,-16,.9,-.2,cut=8) for f in(25,)];hui(A3+43,-4,1.2,-.4);p(I+'impactWood_medium_001',A3+49,-8,1.2,-.5);p(Q+'creak1',A3+50,-10,1.,-.5,cut=8)
hui(A3+59,-4,.6);p(Q+'cloth1',A3+58,-3,.6);p(I+'impactMetal_light_001',A3+67,-1,1.1,.2);zupf(A3+67,1.3,-1);p(Q+'cloth4',A3+67,-6,1.4);masche(A3+69,A3+80,-10,.9);[nadel(A3+81+i*3.6,-3,.1,1.+.15*(i%2)) for i in range(5)]
# is that a jumper
nacht(B1,B2+66,-29);[stein_(B1+f,-15,-.2,1.2) for f in(1,)];lauf(B1,B1+8,G+'whoosh-3',-6,(1.4,.7),fi=.1,fo=.02,x=.4);ziegel(B1+8,-3,.1);pfote(B1+8,-4,.1);p(U+'drop_003',B1+9,-11,1.4,-.2);hui(B1+16,-8,1.2);p(U+'glass_001',B1+28,-13,1.9);masche(B1+10,B1+16,-18)
lauf(B1+38,B1+60,Q+'cloth2',-19,.7,fi=.2,fo=.2);[p(U+'drop_002',B1+71,-9,1.6),p(G+'hiss-1',B1+74,-7,2.,-.1,cut=4)];[p(G+'bicycle_horn-1',B1+76+i*2.4,-15,(1.9,1.7,1.5,1.9,1.7,1.5)[i%6],-.1,cut=2,fade=.03) for i in range(17)];stein_(B1+85,-4,.1,.8);stein_(B1+88,-10,.1,.9);rumms(B1+96,-4,-.1,1.2);[ziegel(B1+96+i*6,-8,-.1) for i in range(5)];[p(I+'impactPunch_medium_00%d'%(i%5),B1+98+i*6,-9,1.6,-.1) for i in range(4)];p(U+'drop_003',B1+86,-12,.8,.2);stoff(B1+99,-10,.2);p(G+'hiss-1',B1+108,-1,1.4,.2,cut=11,fade=.3);p(G+'roar-5',B1+108,-8,1.8,.2,cut=9,fade=.3);masche(B1+108,B1+114,-7,.8);zupf(B1+109,1.6,-6)
# and now you
hui(B2+1,-3,1.3,-.3);p(I+'impactMetal_medium_003',B2+4,-6,1.4);[hui(B2+5+i*3.2,-5,1.2+.07*i,.5*(-1)**i) for i in range(5)];p(Q+'creak1',B2+8,-13,1.5,0,cut=5);p(Q+'creak1',B2+15,-13,1.6,0,cut=5);ziegel(B2+23,-7,.2);p(U+'glass_001',B2+26,-12,1.7,.2)
hui(B2+35,-3,1.1,-.3);p(I+'impactMetal_medium_003',B2+38,-6,1.2);[hui(B2+39+i*2.4,-5,1.1+.08*i,.5*(-1)**i) for i in range(7)];masche(B2+39,B2+56,-9,.8);p(Q+'creak1',B2+44,-13,1.4,0,cut=5);ziegel(B2+57,-6,.2);p(U+'drop_003',B2+63,-11,1.2,.2)
f=B2+66
for i,d in enumerate((12,12,9,9,8,8,6,6,4,4)): hui(f,-2,1.+.07*i,.4*(-1)**i);p(I+'impactPunch_medium_00%d'%(i%5),f+(3 if d>5 else 1),-4,1.1);p(G+'whip-1',f+1,-12,1.2+.05*i,.3*(-1)**i);i%2 and masche(f,f+d,-12,.8);f+=d
rumms(B2+149,0);p(I+'impactPlate_heavy_001',B2+149,-6,1.4);lauf(B2+148,C1,G+'electric-1',-19,1.2,fi=.05,fo=.05);p(G+'hiss-1',B2+152,-6,1.3,-.3,cut=20,fade=.3);p(G+'hiss-1',B2+158,-6,1.6,.3,cut=20,fade=.3);lauf(B2+150,C1,G+'roar-3',-15,1.7,fi=.1,fo=.05)
# over everything
nacht(C1,C1+124,-27);[(pfote(f,-6,.3*(-1)**i),i%2 and ziegel(f,-11,.3*(-1)**i)) for i,f in enumerate(np.arange(C1,C1+84,2.2))];[hui(C1+f,-4,1.1,.3*(-1)**i) for i,f in enumerate((4,8,15,20,28,33,40,45,54,59,69,74))];masche(C1,C1+84,-19,1.1);lauf(C1,C1+84,G+'wind-3',-19,1.2,fi=.2,fo=.1)
[(hui(C1+84+f,-2,1.1+.05*i,.6*(-1)**(i//2)),pfote(C1+92+f,-7,.6*(-1)**(i//2)),ziegel(C1+92+f,-11,.6*(-1)**(i//2))) for i,f in enumerate((0,4,10,14,20,24,30,34))];[zupf(C1+88+f,1.+.1*i,-10) for i,f in enumerate((4,14,24,34))]
hui(C1+123,0,.5);lauf(C1+124,C1+172,G+'wind-4',-18,.5,fi=.2,fo=.05);[(stein_(C1+124+f,-1,.2*(-1)**i,1.+.05*i),p(I+'impactPunch_medium_00%d'%(i%5),C1+124+f,-4,1.4),hui(C1+122+f,-7,1.6,.3*(-1)**i)) for i,f in enumerate((9,18,25,31,36))]
[(p(I+'impactWood_light_00%d'%(int(i)%5),f,-6,1.3,.2),i%2 and p(Q+'creak2',f,-13,1.5,.2,cut=2)) for i,f in enumerate(np.arange(C1+172,C1+226,2.))];lauf(C1+172,C1+226,G+'wind-3',-15,(1.,1.6),fi=.1,fo=.1);p(U+'drop_003',C1+212,-8,.8);hui(C1+214,-3,.7,-.2);masche(C1+172,C1+226,-16,.9)
# all of it
nacht(V1,K1,-27);hui(V1+2,-3,1.);p(I+'impactMetal_light_002',V1+5,-9,1.2);stein_(V1+9,-3,.1);p(U+'glass_001',V1+12,-6,2.);ziegel(V1+20,-7,.3);p(U+'drop_003',V1+29,-13,1.3,.2);p(U+'drop_002',V1+39,-8,1.6,.2);p(Q+'creak3',V1+55,-17,.9);p(Q+'creak3',V1+60,-13,1.);p(U+'drop_003',V1+66,-6,.8);p(U+'pluck_001',V1+66,-5,.6);hui(V1+71,-4,1.5);p(G+'slap-1',V1+72,-8,1.4);p(G+'pop-3',V1+72,-9,1.);[p(U+'glass_001',V1+90+i*2.2,-12-.3*i,1.3+.07*i,.6-.1*i) for i in range(13)]
# she's run out of wool
[nadel(K1+f,-1,.1,1.+.12*(int(i)%2)) for i,f in enumerate(np.arange(0,18,1.4))];lauf(K1,K1+18,Q+'cloth4',-17,1.6,fi=.05,fo=.02);zupf(K1+18,1.5,2);nadel(K1+18,-2);p(Q+'creak1',K1+20,-11,1.4,0,cut=6);[(zupf(K1+f,1.1+.1*i,-1),p(Q+'cloth2',K1+f,-7,1.2)) for i,f in enumerate((24,32))];lauf(K1+38,K1+46,Q+'creak1',-8,(1.,1.7),fi=.05,fo=.02);hui(K1+45,2,.9);zupf(K1+46,.8,2);p(G+'whip-1',K1+47,-2,.9)
# and back again
zupf(Z1+4,1.,2);hui(Z1+5,3,1.2,-.3);p(G+'whip-1',Z1+6,-1,1.1,-.3);hui(Z1+11,1,1.4,-.4);p(Q+'cloth1',Z1+9,-5,1.5);lauf(Z1+16,Z1+72,G+'wind-3',-6,(1.,1.6),fi=.1,fo=.02);[hui(Z1+20+i*5,-4,1.+.05*i,.5*(-1)**i) for i in range(10)]
p(I+'impactPlate_heavy_002',Z1+32,1,1.);p(I+'impactPlank_medium_002',Z1+32,0,.8);p(I+'impactMetal_heavy_001',Z1+47,0,1.3);[p(Q+'creak2',Z1+48+i*1.4,-8,1.6-.05*i,cut=2) for i in range(4)];p(I+'impactWood_heavy_001' if 0 else I+'impactPlank_medium_001',Z1+61,2,.7);p(I+'impactPlate_heavy_001',Z1+61,-1,.8);p(I+'impactMetal_medium_002',Z1+61,-4,.9)
hui(Z1+73,2,.8,-.3);p(I+'impactWood_medium_001',Z1+75,-2,1.,-.5);p(I+'impactGlass_light_001',Z1+75,-9,1.,-.5);[p(Q+'cloth%d'%(1+i%4),Z1+76+i*1.2,-8,1.4,-.5+.2*i) for i in range(6)];rumms(Z1+84,-1,.3)
for i in range(6): f=Z1+86+i*4;ting(f,2,0,.7+.08*i);p(I+'impactPunch_medium_00%d'%(i%5),f,1,.8);p(I+'impactSoft_heavy_00%d'%(i%5),f,1,.7);hui(f+1,-1,1.2+.1*i,.5*(-1)**i);[zupf(f+k*1.2,1.+.1*k,-13) for k in range(3)]
[nadel(Z1+106+i*.8,-7,.6*(-1)**i,1.+.02*i) for i in range(8)]
# two holes at the top
lauf(S1,E1,F+'fridge-1',-32,1.,fi=.3,fo=.1);[p(G+'clock_tick-1',S1+i*12,-22,1. if i%2 else .88,-.5) for i in range(14)];p(I+'impactSoft_medium_001',S1+1,-3,.9);p(Q+'creak2',S1+2,-9,.7,0,cut=6);hui(S1+7,-9,1.5);stein_(S1+15,-2,-.05);p(U+'glass_001',S1+19,-9,1.9);p(Q+'cloth3',S1+25,-13,1.5,-.1);p(Q+'cloth3',S1+27,-13,1.7,.1);p(U+'drop_003',S1+33,-9,1.2)
lauf(S1+44,S1+60,Q+'creak1',-8,(.8,1.5),fi=.1,fo=.02);lauf(S1+44,S1+60,Q+'cloth1',-11,(.8,1.3),fi=.1,fo=.02);[p(I+'footstep_carpet_00%d'%(i%5),S1+45+i*2,-11,1.6,.3*(-1)**i) for i in range(7)];p(G+'spring-3',S1+60,-3,.9);p(I+'impactWood_medium_001',S1+62,0,1.3);p(I+'impactSoft_medium_002',S1+62,-2,1.);p(G+'hiss-1',S1+71,-4,1.5,.1,cut=13,fade=.3);p(U+'drop_002',S1+85,-12,.9,.1)
[p(I+'footstep_carpet_00%d'%(int(i)%5),f,-13,1.4+.2*(i%2),.1) for i,f in enumerate(np.arange(S1+86,S1+134,6.28))];schnurr(S1+100,S1+168,-13,.1);p(I+'impactSoft_medium_001',S1+131,-10,1.1);schnurr(S1+156,S1+168,-15,-.1);[p(Q+'cloth%d'%(1+i%4),S1+142+i*.5,-9,1.5,-.5+.2*i) for i in range(5)];[nadel(S1+f,-13,.5) for f in np.arange(141,166,6.)]
# there's always somebody
nacht(E1,E1+34,-29);[p(I+'footstep_wood_00%d'%(i%5),E1+2+i*1.6,-12,2.,.4-.06*i) for i in range(6)];p(G+'squish-3',E1+11,-13,1.9);stein_(E1+13,-6,.2,.9);p(U+'drop_003',E1+16,-9,2.1);[p(I+'footstep_wood_00%d'%(i%5),E1+24+i*1.4,-11,2.1,-.1*i) for i in range(7)];schnurr(E1+34,E1+41,-14);p(U+'drop_002',E1+41,-8,1.);p(U+'drop_002',E1+43,-8,1.3);[p(Q+'cloth4',E1+48+i,-14,1.8,.1*(-1)**i) for i in range(2)];p(U+'click_003',E1+56,-8,1.2);hui(E1+63,1,1.2,-.3);pof(E1+64,-4);p(Q+'cloth1',E1+64,-4,1.4,-.2);[p(Q+'cloth%d'%(1+i%4),E1+67+i*.6,-9,1.5,-.5+.2*i) for i in range(5)]
[(pfote(f,-6,.1),pfote(f+.7,-8,.1),i%2 and ziegel(f,-12,.1)) for i,f in enumerate(np.r_[np.arange(E1+74,E1+98,1.9),np.arange(E1+104,E1+116,1.9)])];hui(E1+98,-3,1.);ziegel(E1+104,-5);[p(I+'footstep_wood_00%d'%(i%5),f,-15,2.1,-.4) for i,f in enumerate(np.arange(E1+74,E1+116,1.5))];masche(E1+100,E1+116,-15,1.)
p(I+'impactMetal_light_001',E1+116,0,1.1,.2);zupf(E1+116,1.3,0);p(Q+'cloth4',E1+117,-7,1.4);[(nadel(E1+f,-1,.1),nadel(E1+f+2.4,-3,.1,1.15)) for f in(129,134)]
m.musik(sys.argv[4],1.,((0,2),(54,2),(A2,3),(A2+42,2),(A3,2),(B1,2),(B1+66,2),(B2,2),(B2+66,2),(B2+146,-1),(C1,2),(C1+124,2),(C1+172,2),(V1,2),(V1+46,3),(K1,2),(K1+18,2),(Z1,2),(Z1+18,1),(Z1+86,1),(S1,2),(S1+86,3),(E1,3),(E1+74,2),(N,2)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
