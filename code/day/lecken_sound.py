"""python3 lecken_sound.py <folder with the sounds> <silent film> <film with sound> <lick_music.wav out of noten.py>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1978;m=start(sys.argv[1],N,81);A1,A2,A3,A4,A5,A6,A7,A8,B1,B2,B3,B4,C1,C2,C3,C4,D1,D2,D3,D4,D5,E1,E2,E3,E4,E5=0,36,62,120,154,214,306,364,404,500,604,692,804,846,886,942,1026,1114,1214,1280,1356,1428,1532,1624,1678,1782
def latsch(f,db=-10.,x=0.,r=1.): p(I+'footstep_carpet_00%d'%R.randrange(5),f,db,1.35*r*R.uniform(.94,1.06),x);p(I+'footstep_concrete_00%d'%R.randrange(5),f+.6,db-7,1.7*r,x,cut=3)      # flip-flops
def rennt(a,b,per,db=-9.,x=0.):
    f=a;i=0
    while f<b: latsch(f,db-(3 if i%2 else 0),x+.05*(i%2));f+=per*(.58 if i%2==0 else .42);i+=1        # one foot comes down harder
def tropf(f,db=-9.,r=1.,x=0.): p(G+'bubbles-3',f,db,1.7*r,x);p(U+'drop_002',f,db-6,1.6*r,x)
def klecks(f,db=-6.,r=1.,x=0.): p(G+'squish-%d'%(1+int(f)%5),f,db,1.1*r,x);p(I+'impactSoft_medium_00%d'%(int(f)%4),f,db-7,1.5*r,x)
def heiss(a,b,db=-26.): lauf(a,b,G+'crickets-4',db,1.6,fi=.4,fo=.3);lauf(a,b,F+'fridge-1',db-4,2.2,fi=.4,fo=.3)       # noon hums
def quatsch(f,db=-6.,r=1.,x=0.): p(G+'squish-1',f,db,.7*r,x);p(G+'bubbles-2',f+1,db-4,.8*r,x)
# noon
heiss(A1,A3,-25);p(G+'seagull-3',A1+8,-22,1.,.5);[p(G+'breath-2',A2+f,-16,.8+.05*i) for i,f in enumerate((4,13,22))];lauf(A2+2,A2+26,F+'fridge-1',-24,3.,fi=.1,fo=.1)
# three scoops
heiss(A3,A5,-31);[(klecks(A3+f,-1,1.+.12*i,.1),p(U+'pluck_001',A3+f,-9,hz(65+4*i)/440.)) for i,f in enumerate((10,20,30))];[latsch(A3+f,-13,-.2) for f in(4,11,19,27,34)];hui(A3+40,-12,1.3);p(I+'impactSoft_medium_001',A3+47,-9,1.6);p(U+'drop_003',A3+52,-10,1.5)
p(Q+'cloth4',A4+4,-15,1.5);p(G+'breath-2',A4+6,-13,1.3);tropf(A4+15,-6);klecks(A4+21,-7,1.4)
# the rule
heiss(A5,A6,-27);[p(Q+'cloth%d'%(1+i%4),A5+f,-12,1.6,-.2+.1*i) for i,f in enumerate((7,23,37,50))];[tropf(A5+f,-3,1.+.1*(i%3),.1) for i,f in enumerate((15,19,23,28,43,47,51))];[p(G+'bubbles-1',A5+f,-17,1.4,0,cut=11,fade=.2) for f in(13,41)]
# the shade goes
p(U+'drop_003',A6+8,-12,1.4);lauf(A6+24,A6+52,G+'wind-4',-26,.5,fi=.2,fo=.1);[(latsch(A6+24+f,-3,-.1),latsch(A6+26+f,-7)) for f in(9,15,21)];[latsch(A6+52+f,-6,-.1*i) for i,f in enumerate((5,11,17,22))];p(I+'impactSoft_heavy_002',A6+73,-9,1.4);p(Q+'cloth3',A6+73,-10,1.2);tropf(A6+82,-8)
# who's doing that
heiss(A7,A8,-28);p(I+'impactPlate_medium_001',A7+13,-5,.6,-.4);p(I+'impactPlate_medium_002',A7+15,-5,.6,.4);p(Q+'creak1',A7+16,-11,.6,cut=12);lauf(A7+16,A7+56,G+'campfire-1',-15,.8,fi=.3,fo=.2);p(U+'drop_003',A7+22,-12,.6);hui(A7+33,-6,.6);quatsch(A7+36,-4,.8);[hui(A7+44+i*7,-17,1.4,.4) for i in range(2)]
p(Q+'metalClick',A8+9,-9,1.5);p(U+'drop_002',A8+13,-7,1.);p(U+'tick_002',A8+12,-9,1.4);p(Q+'cloth2',A8+20,-8,1.5);[tick(A8+24,A8+33,3.,-14)];hui(A8+33,-3,1.4,.2);rennt(A8+34,B1+12,4.,-5,.1)
# a big one
quietsch(B1+12,-13,1.9,-.2,1,8);[p(I+'footstep_concrete_00%d'%(i%5),B1+8+i*8.7,-6,.7,.3) for i in range(6)];[latsch(B1+18+i*8.7,-12,-.1,1.1) for i in range(5)];[p(Q+'bookFlip1',B1+f,-11,1.2,.4) for f in(20,54)];p(G+'breath-2',B1+37,-13,1.3,-.1)
p(Q+'creak1',B1+54,-6,.6,.3,cut=13);p(Q+'cloth1',B1+55,-6,.6,.3);plumps(B1+65,-4,-.1,1.4);p(U+'drop_002',B1+68,-13,.7);tropf(B1+80,-9);tropf(B1+90,-9)
# the wrong way, and back
[p(I+'footstep_concrete_00%d'%(i%5),B2+4+i*9.2,-7,.85,.3) for i in range(6)];[p(Q+'creak2',B2+6+i*9.2,-13,.7,.3,cut=6) for i in range(6)];[latsch(B2+2+i*9.2,-13,-.1,1.1) for i in range(5)];p(U+'drop_003',B2+31,-10,1.3);p(U+'drop_003',B2+36,-9,1.6)
p(G+'bicycle_bell-1',B2+40,-4,1.,-.5);[p(I+'impactMetal_light_00%d'%(i%5),B2+36+i*2.2,-19,1.8,-.4+.02*i,cut=3) for i in range(30)];hui(B2+55,-4,1.3);rennt(B2+58,B3,2.6,-6,-.1);lauf(B2+58,B3,G+'wind-4',-17,1.6,fi=.1,fo=.1);p(G+'bicycle_bell-1',B2+92,-9,1.05,.6);[p(G+'breath-2',B2+66+i*8,-13,1.5,-.1) for i in range(5)]
# from above
rennt(B3,B4+12,3.3,-9);[p(Q+'cloth%d'%(1+i%4),B3+3+i*7.5,-15,1.5,.3*math.sin(i)) for i in range(12)];p(G+'seagull-1',B3+20,-13,1.,.3);p(G+'seagull-4',B3+58,-13,1.,-.3);hui(B3+42,-6,1.2);p(I+'impactSoft_medium_003',B3+54,-8,1.3);p(G+'dog-1',B3+56,-11,1.2,.2)
# the smallest. and he comes nearer
quietsch(B4+11,-13,1.9,0,1,7);p(I+'impactMetal_light_003',B4+13,-8,.7);p(Q+'cloth4',B4+2,-10,1.);tick(B4+20,B4+60,9.,-15);p(G+'seagull-3',B4+56,-9,1.2,.1);[p(Q+'cloth%d'%(1+i%4),B4+62+i*4,-11,1.1,-.1*i) for i in range(4)]
lauf(B4+36,C2,G+'campfire-1',(-14),.7,fi=1.2,fo=.4);lauf(B4+40,C2,Y+'spaceEngineLow_002',-17,(.5,.9),fi=1.,fo=.4);p(Q+'creak1',B4+62,-5,.5,.1,cut=20);[p(Q+'creak3',B4+72+i*7,-7,.7-.06*i,.1) for i in range(5)];p(G+'bubbles-1',B4+76,-9,.6,.1,cut=34,fade=.3);[tropf(B4+80+i*5,-5,1.-.03*i,.1) for i in range(6)];p(U+'drop_003',B4+62,-10,.7)
# he can't help it
[tropf(C1+4+i*3.4,-2,1.1-.05*i) for i in range(8)];p(G+'bubbles-1',C1+4,-7,1.1,0,cut=24,fade=.2);p(G+'hiss-1',C1+14,-10,1.,0,cut=12,fade=.2);hui(C1+26,-3,.9,.3);klecks(C1+31,-8,.9)
p(I+'impactSoft_heavy_001',C2+5,-4,.8);p(U+'drop_003',C2+17,-10,.6);[p(G+'hiss-1',C2+22+i*6,-17,1.6,-.2+.4*(i%2),cut=7,fade=.2) for i in range(3)];heiss(C2,D2,-28)
tropf(C3+14,-9);tropf(C3+34,-9);p(U+'drop_003',C3+40,-15,1.2)
# she holds it up
p(Q+'cloth4',C4+6,-11,1.3);hui(C4+12,-9,1.3);quatsch(C4+15,-6,.6,.2);[p(G+'bubbles-5',C4+18+i*6,-13,.6,.2) for i in range(5)];[tropf(C4+24+i*4,-4,1.-.04*i,-.1) for i in range(6)];p(U+'drop_003',C4+46,-9,1.1);quatsch(C4+54,-8,.8,.2);p(G+'breath-2',C4+60,-10,.5,.2);p(G+'breath-2',C4+64,-13,1.2,-.1)
# who works nights
for f in(0,14): p(G+'bubbles-1',D1+f,-13,.8,0,cut=12,fade=.3);p(G+'breath-2',D1+f+2,-13,.45)
p(G+'seagull-3',D1+18,-20,1.,.4);tropf(D1+54,-6,.8);p(U+'drop_003',D1+65,-7,1.8);p(U+'glass_001',D1+73,-10,1.2);hui(D1+81,-5,1.4);rennt(D1+82,D3+9,3.1,-5);lauf(D2,D3,G+'wind-4',-24,1.,fi=.2,fo=.2);[hui(D2+10+i*20,-13,.6,(-.4 if i%2 else .4)) for i in range(5)];[p(G+'breath-2',D2+8+i*9,-13,1.5) for i in range(10)]
# ding
hui(D3+10,-6,1.2);p(Q+'creak1',D3+15,-4,.8,-.1,cut=14);p(Q+'cloth3',D3+15,-7,1.2,-.1)
for f in(27,42,57): p(I+'impactBell_heavy_000',D3+f,3,.55);p(I+'impactBell_heavy_002',D3+f,-1,.8,.2);p(I+'impactBell_heavy_004',D3+f,-4,.4,-.2);p(G+'ding-3',D3+f,-4,.6)
hui(D3+33,-8,1.);hui(D3+47,-9,.9);[p(Q+'creak2',D3+f,-10,.7,-.1,cut=6) for f in(22,36,50,62)]
p(I+'impactBell_heavy_000',D4+4,-7,.55);p(G+'pop-1',D4+8,-1,.8);p(I+'impactBell_heavy_000',D4+20,-7,.55);p(U+'drop_003',D4+12,-11,.8);p(U+'drop_003',D4+21,-7,1.2);tick(D4+30,D4+44,3.5,-7);p(U+'drop_002',D4+36,-5,.9);hui(D4+45,-8,.7);[p(I+'impactSoft_medium_00%d'%(i%4),D4+51+i*3.5,-5,.9,-.2+.08*i) for i in range(8)];hui(D4+52,-3,.8,.3)
# and it gets dark
[p(I+'impactSoft_medium_00%d'%(i%4),D5+i*3.5,-6,.9,-.5+.07*i) for i in range(7)];quietsch(D5+23,-14,.7,0,1,8);p(Y+'lowFrequency_explosion_000',D5+25,-7,.6,0,cut=50,fade=.8);p(G+'wind-3',D5+26,-9,.7);lauf(D5+34,E2+20,G+'crickets-2',-22,1.,fi=1.,fo=.6);[p(U+'switch_003',D5+36+i*3,-15,1.1+.1*i,-.4+.15*i) for i in range(7)];p(F+'owl-2',D5+50,-14,1.,.5)
# just one lick
p(Q+'cloth4',E1+8,-13,1.3,-.3);p(I+'impactPlate_medium_001',E1+20,-11,.7,.1);p(I+'impactPlate_medium_003',E1+24,-11,.7,.5);quatsch(E1+38,-7,.6,.2);[p(G+'bubbles-5',E1+42+i*5,-15,.5+.03*i,.2-.06*i) for i in range(6)];p(G+'squish-3',E1+75,1,.7,-.2);p(G+'squish-2',E1+76,-3,.8,-.2);p(U+'pluck_001',E1+76,-6,1.2,-.2);hui(E1+80,-5,1.2);quatsch(E1+89,-6,.9,.2)
# that goes to one's head
[p(G+'squish-4',E2+3+i*6,-8,.7) for i in range(3)];p(G+'chime-3',E2+12,-9,1.2);p(G+'chime-1',E2+22,-10,1.);p(U+'drop_003',E2+34,-6,1.6);[p(G+'ice-%d'%(1+i%4),E2+36+i*5,-2,1.+.12*i,-.2+.1*i) for i in range(5)];[p(I+'impactGlass_light_00%d'%(i%5),E2+44+i*1.6,-10,1.6,-.3+.6*(i%2)) for i in range(24)];p(G+'ground_slam-1',E2+56,-3,1.2);p(G+'whoosh-4',E2+56,0,.6);lauf(E2+56,E3+8,G+'wind-1',-8,1.2,fi=.1,fo=.3)
# in July
lauf(E3,N,G+'wind-4',-27,.8,fi=.3,fo=.5);p(U+'drop_003',E3+16,-14,.9,-.3);[p(I+'footstep_snow_00%d'%(i%5),E4+3+i*11,-7,1.2,.1) for i in range(9)];[p(G+'bubbles-2',E4+6+i*11,-15,1.6,.1) for i in range(4)]
p(G+'bicycle_bell-1',E4+4,-7,1.,.5);lauf(E4,E4+40,I+'footstep_snow_002',-14,.6,fi=.1,fo=.3,x=.5);hui(E4+30,-3,.7,-.5);lauf(E4+30,E4+86,G+'wind-3',-10,1.,fi=.3,fo=.3);[p(I+'footstep_snow_00%d'%(i%5),E4+32+i*3,-7,.7,-.6+.07*i) for i in range(18)]
# and she
[p(I+'footstep_snow_00%d'%(i%5),E5+18+i*8,-15,1.7,.1) for i in range(5)];p(U+'drop_003',E5+50,-9,1.5);p(U+'tick_002',E5+74,-7,1.2);quatsch(E5+80,-6,.7,-.3);quatsch(E5+83,-9,1.1,.3);p(G+'seagull-3',E5+84,-13,1.1,.3);p(U+'drop_003',E5+113,-13,1.1);p(G+'squish-3',E5+134,-4,1.);p(G+'ice-3',E5+142,-3,1.3);[p(I+'impactGlass_light_00%d'%(i%5),E5+143+i*1.6,-12,1.8,.2*(i%2)) for i in range(9)];hui(E5+160,-8,1.3);quatsch(E5+165,-5,.8,-.3);quatsch(E5+168,-7,1.1,.3);p(G+'pop-3',E5+191,-3,.8)
m.musik(sys.argv[4],-1.,((0,1),(A5,1),(A8,0),(B1,2),(B4,2),(B4+20,0),(C1,2),(C2,1),(D2,3),(D3+20,-2),(D4,0),(D5,3),(E2,2),(E3,3),(N,4)),4.)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
