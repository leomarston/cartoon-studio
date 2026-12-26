"""python3 xl2_sound.py <folder with the sounds> <silent film> <film with sound> <xl2_music.wav out of xl2_noten.py>
The small one's voice is a bicycle horn and a toy trumpet. The last part's almost nothing: that's the joke, so one has to hear every drop"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1682;m=start(sys.argv[1],N,53);A1,A2,B1,B2,B3,C1,C2,C3,D1=0,172,296,468,674,806,974,1224,1438
def sohle(f,db=-7.,x=0.,r=1.): p(I+'footstep_concrete_00%d'%R.randrange(5),f,db,1.2*r*R.uniform(.95,1.06),x);p(I+'footstep_carpet_00%d'%R.randrange(5),f,db-3,1.4*r,x)
def bumm(f,db=-4.,x=0.,r=1.): p(G+'ground_slam-3',f,db,.6*r,x);p(Y+'lowFrequency_explosion_000',f,db-2,.7*r,x,cut=26,fade=.6);p(I+'impactSoft_heavy_002',f,db-3,.5*r,x)
def meer(a,b,db=-24.,r=.9): lauf(a,b,G+'ocean_wave-1',db,r,fi=.2,fo=.2);lauf(a,b,G+'water_flow-2',db-9,.7*r,fi=.2,fo=.2)
def plitsch(f,db=-6.,x=0.,r=1.,n=None): p(G+'splash-%d'%(n or R.choice((1,2,4,5))),f,db,r*R.uniform(.92,1.08),x)
def platsch(f,db=0.,x=0.,r=1.): p(G+'splash-3',f,db,.6*r,x);p(G+'splash-1',f,db-1,.7*r,x);p(I+'impactSoft_heavy_001',f,db-3,.6*r,x);p(Y+'lowFrequency_explosion_000',f,db-8,.8,x,cut=20,fade=.6)
def moew(f,db=-8.,x=0.,r=1.,n=None): p(G+'seagull-%d'%(n or R.randrange(1,6)),f,db,r,x,cut=16,fade=.3)
def fluegel(f,db=-12.,x=0.,r=1.,k=3): [p(Q+'cloth%d'%(1+i%4),f+i*3,db,1.7*r,x) for i in range(k)]
def karton_(f,db=-7.,x=0.,r=1.): p(G+'paper-%d'%(1+int(f)%5),f,db,.8*r,x,cut=9,fade=.2);p(I+'impactSoft_medium_00%d'%(int(f)%5),f,db-1,1.4*r,x)
def napf(f,db=-2.,x=0.,r=1.): p(G+'pop-2',f,db,r,x);p(G+'squish-3',f,db-7,1.3*r,x,cut=7);p(U+'drop_003',f+1,db-9,.9*r,x)
def arm_(f,db=-3.,x=0.,r=1.): p(G+'splash-1',f,db,.6*r,x);lauf(f-1,f+10,G+'whoosh-3',db-5,(.5*r,.9*r),fi=.1,fo=.2,x=x);p(G+'squish-1',f+4,db-8,.6*r,x);p(I+'impactSoft_heavy_00%d'%(int(f)%5),f,db-4,.6*r,x)
def weinen(a,b,db=-4.,x=-.3):
    f=a;i=0
    while f<b-2: l=min(b-f,R.uniform(9,13));p(G+'bicycle_horn-1',f,db,(.62,.70,.58,.66)[i%4],x,cut=l,fade=.15);wah(f,db-3,(1.5,1.7,1.4,1.6)[i%4],l,x);p(F+'trumpet-1',f,db-6,(1.0,1.12,.94,1.06)[i%4],x,cut=l,frm=.35,fade=.1,tv=True);f+=l+1.2;i+=1
def pst(f,db=-6.,x=0.): p(G+'hiss-1',f,db,1.5,x,cut=9,fade=.35)
def brumm(a,b,db=-10.,r=(.5,.7)): lauf(a,b,Y+'spaceEngineLow_002',db,r,fi=.4,fo=.1);lauf(a,b,G+'wind-3',db-8,.35,fi=.4,fo=.1)
meer(0,A2+124,-27);meer(B1,B3,-25);meer(B3,C3+214,-31,.7);meer(D1,D1+182,-34,.7)
# the harbour
lauf(0,14,G+'whoosh-3',-5,(1.2,.5),fi=.2,fo=.02,x=-.3);bumm(14,2);[plitsch(16+i*2,-7,.3+.2*i,.8) for i in range(3)];[p(I+'impactWood_medium_00%d'%i,16+i*5,-9,.7,.5) for i in range(3)];[p(Q+'creak%d'%(1+i%3),18+i*8,-15,.8,.4,cut=9) for i in range(3)];p(G+'bell-1',19,-20,1.4,.6);sohle(30,-14);p(G+'breath-2',34,-9,.55,0,cut=9,fade=.3)
p(Q+'cloth1',56,-11,.6);p(F+'drip-2',62,-14,.7);p(Q+'cloth2',72,-12,.6);p(F+'drip-1',84,-1,.6);p(U+'glass_001',85,-12,1.8);[p(U+'glass_001',86+i*1.5,-15+i,1.4+.12*i) for i in range(5)];hui(93,0,.7);plitsch(93,-5,.1,1.2)
hui(103,-2,1.4,.3);[p(I+'footstep_concrete_00%d'%i,98+i*1.6,-6,.7,.2+.1*i) for i in range(5)];p(U+'drop_003',112,-10,1.3);hui(115,-9,1.5);sohle(120,-2);karton_(121,-12);hui(132,-3,.9,.3);[p(I+'impactWood_light_00%d'%(i%5),142+i*2.4,-11,.8,.2) for i in range(12)];p(Q+'creak3',146,-10,.7,.2,cut=18);p(I+'impactPlate_light_001',141,-6,.6,.2)
# she knows
p(Q+'cloth3',A2+8,-14,1.4);p(Q+'cloth3',A2+17,-14,1.4);p(U+'confirmation_001',A2+24,-14,1.3);p(U+'glass_001',A2+38,-7,1.5);hui(A2+50,-5,1.);p(G+'spring-3',A2+52,-6,.7);p(G+'squish-2',A2+52,-6,.6);p(I+'impactSoft_heavy_002',A2+52,-3,.8);[p(I+'footstep_carpet_002',A2+f,-13,.6) for f in(60,72)];p(G+'squish-3',A2+72,-16,.7,0,cut=6)
hui(A2+98,-4,1.3);p(I+'impactSoft_medium_001',A2+100,0,.9);p(G+'spring-3',A2+100,-8,.8);lauf(A2+103,A2+117,Q+'creak3',-10,(.6,.4),fi=.1,fo=.05);lauf(A2+106,A2+118,G+'whoosh-3',-7,(1.,.5),fi=.2,fo=.05);platsch(A2+117,4,.2,.8)
# at sea
plitsch(B1,-3,0,.7,3);[p(F+'drip-%d'%(1+i%4),B1+8+i*4,-11,.8) for i in range(4)];p(U+'drop_003',B1+13,-11,.7);p(U+'drop_003',B1+21,-10,1.);[plitsch(B1+f,-13,.1,1.3) for f in range(32,50,8)];[p(G+'squish-3',B1+f,-21,.5,0,cut=5) for f in(36,44)]
fluegel(B1+58,-12,.3,1.,3);moew(B1+60,-13,.4,1.1,2);p(I+'impactSoft_medium_001',B1+66,-9,1.5);[p(I+'footstep_carpet_00%d'%i,B1+72+i*2,-17,2.) for i in range(3)];p(Q+'cloth3',B1+69,-14,1.4);lauf(B1+81,B1+95,I+'footstep_carpet_003',-13,(1.2,1.9),fi=.1,fo=.02);p(G+'pop-1',B1+95,2,1.4);p(G+'slap-1',B1+95,-8,1.8);moew(B1+97,-3,.2,1.5,1);fluegel(B1+97,-8,.3,1.4,4)
for i,f in enumerate((108,112,116)): fluegel(B1+f-7,-13,.3*(-1)**i,1.2,2);p(I+'impactSoft_medium_00%d'%i,B1+f,-7,1.5+.1*i);moew(B1+f+1,-15,.2*(-1)**i,1.2,3+i)
p(U+'drop_003',B1+124,-12,.8);[moew(B1+134+i*2.2,-15+.45*i,R.uniform(-.8,.8),R.uniform(.8,1.3)) for i in range(17)];lauf(B1+136,B2,G+'wing_flap-1',-14,1.,fi=.3,fo=.05)
# they're hungry too
[plitsch(B2+f,-6,.2*(-1)**i,1.1) for i,f in enumerate(np.arange(1,62,4.5))];[moew(B2+f,-7,.4*(-1)**i,R.uniform(1.,1.4)) for i,f in enumerate((3,8,14,22,26,33,38,43,47,50))];[hui(B2+f,-6,1.3,.4*(-1)**i) for i,f in enumerate((3,8,14,22,26,33,38,43,47,50))];[(p(Q+'cloth%d'%(1+i%4),B2+f,-7,1.3),hui(B2+f,-8,1.6)) for i,f in enumerate((8,17,26,34,44,52))];karton_(B2+28,-8);karton_(B2+46,-8);lauf(B2,B2+62,G+'swim-1',-13,1.4,fi=.1,fo=.05);lauf(B2,B2+104,G+'wing_flap-1',-17,1.2,fi=.1,fo=.05)
[(platsch(B2+62+i*6,-9,.4*(-1)**i,1.2),hui(B2+62+i*6,-7,.8,.4*(-1)**i)) for i in range(7)];[moew(B2+63+i*3.4,-7,R.uniform(-.8,.8),R.uniform(.8,1.4)) for i in range(12)]
hui(B2+103,0,.5);p(G+'whoosh-5',B2+104,-3,.5);lauf(B2+104,B2+156,G+'wind-4',-19,.5,fi=.2,fo=.05)
for i,f in enumerate((12,18,23,28,32,36,39)): p(G+'clap-1',B2+104+f,-2,1.1+.07*i,-.4+.12*i);p(G+'chop_food-3',B2+104+f,-3,1.2+.05*i,-.4+.12*i,cut=6);hui(B2+100+f,-9,.9,-.4+.12*i);p(G+'squish-3',B2+105+f,-9,1.4,-.4+.12*i,cut=5)
karton_(B2+156,3,.2,.9);p(I+'impactSoft_heavy_001',B2+156,-1,1.1,.2);p(U+'glass_001',B2+158,-11,1.5,.2)
[p(F+'drip-%d'%(1+i),B2+174+i*5,-14,.8,.2*(-1)**i) for i in range(3)];[(p(F+'burp-%d'%(1+i%4),B2+172+f,-11,1.6+.15*i,.3*(-1)**i)) for i,f in enumerate((6,14,20))];p(G+'squish-1',B2+196,-13,.9,.3);plitsch(B2+203,-7,.3,1.3)
# what's left
wind_=lambda a,b,db=-27.: lauf(a,b,G+'wind-4',db,.6,fi=.3,fo=.3)
wind_(B3,C1);p(Q+'cloth1',B3+18,-13,.6);[p(I+'footstep_carpet_001',B3+22+i*4,-17,.9) for i in range(3)];hui(B3+35,-8,1.7,.2);p(G+'slap-1',B3+37,-1,1.2,.2);p(U+'drop_003',B3+39,-10,.7);p(G+'breath-2',B3+48,-9,.5,0,cut=11,fade=.3)
p(F+'drip-3',B3+66,-13,.6);lauf(B3+66,B3+110,G+'whoosh-3',-19,(.5,.25),fi=.4,fo=.3);brumm(B3+82,C1+4,-11,(.35,.5));p(G+'bubbles-2',B3+92,-13,.5);p(G+'squish-1',B3+114,-3,.35);p(I+'impactSoft_heavy_002',B3+114,-3,.4);p(G+'heartbeat-1',B3+118,-5,.7,0,cut=14)
# she's rather big
[p(G+'bubbles-%d'%(1+i%5),C1+i*8,-12,.8,(.6,-.6,.3,-.3,.8,-.8)[i],cut=9) for i in range(6)];[arm_(C1+8+i*8,-3+.4*i,(.6,-.6,.3,-.3,.8,-.8)[i],1.-.05*i) for i in range(6)];[p(Q+'cloth%d'%(1+i%4),C1+10+i*8,-12,1.) for i in range(6)];hui(C1+62,-5,.9);p(I+'impactSoft_medium_001',C1+64,-5,.7)
[p(I+'impactWood_light_00%d'%(i%5),C1+66+i*2,-13,1.1) for i in range(12)];lauf(C1+74,C1+94,G+'wind-3',-15,(.3,.5),fi=.4,fo=.1);bumm(C1+94,-3,0,.8);lauf(C1+92,C1+132,G+'water_flow-1',-6,(.6,.9),fi=.1,fo=.4);lauf(C1+92,C1+128,G+'ocean_wave-2',-7,.6,fi=.1,fo=.4);brumm(C1+92,C1+128,-13,(.6,.4));[p(F+'drip-%d'%(1+i%4),C1+126+i*5,-10-i*.6,.6,.5*(-1)**i) for i in range(8)]
p(G+'squish-2',C1+128,-5,.4);p(G+'roar-4',C1+128,-13,.35,0,cut=16,fade=.5);p(G+'squish-1',C1+136,-8,.6,.3);plitsch(C1+137,-9,.3,.8);[p(G+'clock_tick-1',C1+f,-13,.6,.3) for f in range(140,168,6)];[(p(I+'impactGlass_light_00%d'%i,C1+146+i*7,-3,1.,.3),p(G+'clock_tick-1',C1+146+i*7,0,.8,.3)) for i in range(3)]
# that's all there is
karton_(C2+6,-4);p(Q+'cloth3',C2+8,-10,1.4);p(U+'glass_001',C2+13,-14,2.2);p(U+'drop_003',C2+20,-12,1.1);p(G+'breath-2',C2+36,-6,.28,0,cut=22,fade=.4);p(G+'squish-1',C2+42,-10,.4);p(Q+'creak3',C2+49,-13,.4,0,cut=12);p(U+'drop_002',C2+56,-9,.4)
hui(C2+66,-6,1.,.2);hui(C2+68,-9,1.6,.1);p(F+'burp-2',C2+75,-3,1.3,.5);p(I+'footstep_carpet_001',C2+82,-20,2.2,.4);p(G+'seagull-3',C2+83,-14,1.1,.5,cut=6)
brumm(C2+92,C2+132,-5,(.35,.75));[p(I+'impactGlass_light_00%d'%(i%5),C2+98+i*3,-19+i,.7) for i in range(10)];p(G+'squish-2',C2+108,-3,.5);p(U+'drop_003',C2+108,-7,.6);p(I+'impactWood_medium_002',C2+109,-8,.7);p(G+'bubbles-3',C2+122,-10,1.2);p(G+'pop-3',C2+133,-1,.9,-.3);plitsch(C2+134,-5,-.3,1.2);p(U+'drop_003',C2+138,-10,1.7,-.3)
weinen(C2+146,C2+199.5,-1,-.3);lauf(C2+146,C2+199,G+'spray-1',-17,1.2,fi=.05,fo=.02,x=-.3);lauf(C2+146,C2+199,G+'wind-3',-13,.8,fi=.05,fo=.02);p(I+'impactPlate_light_001',C2+165,-2,1.6,.3);p(U+'switch_003',C2+165,-3,1.,.3);karton_(C2+184,-5,.3);hui(C2+192,-1,1.5,.1);lauf(C2+192,C2+200,G+'whoosh-4',-9,(1.4,2.),fi=.05,fo=.05)
p(G+'chop_food-3',C2+200,1,1.);p(G+'pop-3',C2+200,-1,.7);[p(G+'chop_food-%d'%(1+i%3),C2+210+i*5,-9,1.3) for i in range(5)];p(G+'squish-2',C2+236,-8,1.1);p(F+'burp-1',C2+237,-8,2.1);p(U+'drop_003',C2+242,-13,1.5)
# he's soft
p(U+'glass_001',C3+8,-8,1.6);p(U+'glass_001',C3+12,-10,2.);p(G+'squish-3',C3+8,-13,1.3);p(G+'spring-3',C3+26,-5,1.2,-.2);plitsch(C3+26,-7,-.3,1.4);hui(C3+27,-6,1.3);p(G+'squish-1',C3+35,1,.8);p(G+'slap-1',C3+35,-2,.7);[napf(C3+36+i*1.4,-12,.2*(-1)**i,1.2) for i in range(5)]
[p(G+'squish-3',C3+52+i*4,-17,1.2,cut=5) for i in range(2)];p(G+'breath-2',C3+60,-8,1.1,0,cut=11,fade=.3);[p(G+'breath-2',C3+f,-17,1.3,0,cut=14,fade=.5) for f in(76,96,116)];p(U+'drop_002',C3+68,-13,.6);p(G+'squish-2',C3+92,-10,.45);p(U+'glass_001',C3+101,-10,1.7);p(G+'breath-2',C3+106,-7,.3,0,cut=22,fade=.5);p(G+'squish-1',C3+118,-12,.5,.2);pst(C3+126,-9)
p(G+'squish-1',C3+136,-10,.6,.3);[napf(C3+134+f,-3-.4*i,.3*(-1)**i,1.+.06*i) for i,f in enumerate((10,19,28,37,46))];lauf(C3+180,C3+196,Q+'creak1',-11,(1.,1.7),fi=.1,fo=.02);napf(C3+196,5,.1,.8);p(G+'cork' if 0 else G+'pop-1',C3+196,2,.8,.1);[p(G+'breath-2',C3+f,-14,1.3,0,cut=13,fade=.5) for f in(202,)]
# nobody makes a sound
[p(G+'breath-2',D1+f,-19,1.3,-.3,cut=14,fade=.5) for f in(4,26,48)];[p(G+'swim-1',D1+f,-24,1.,.3,cut=12,fade=.5) for f in(6,22,40)];fluegel(D1+58,-13,.4,1.,4);p(I+'impactSoft_medium_001',D1+70,-11,1.4,.3);plitsch(D1+70,-15,.3,1.5);p(I+'impactWood_light_001',D1+74,-14,.7)
lauf(D1+77,D1+91,G+'breath-2',-4,(1.1,1.8),fi=.2,fo=.02,x=.3);hui(D1+90,-1,1.4);p(G+'slap-1',D1+92,2,1.);p(G+'squish-2',D1+92,-1,.8);p(I+'impactSoft_heavy_001',D1+92,-1,1.);p(G+'seagull-2',D1+93,-17,.7,.2,cut=5);[p(F+'drip-%d'%(1+i%4),D1+100+i*8,-15,1.7,.2) for i in range(3)];p(G+'breath-2',D1+104,-17,1.3,-.5,cut=12,fade=.5);p(G+'squish-3',D1+110,-19,1.,0,cut=5)
p(G+'breath-2',D1+121,-5,.5,-.2,cut=13,fade=.4);p(G+'breath-2',D1+123,-9,.9,-.4,cut=9,fade=.4);p(Q+'cloth2',D1+136,-20,1.3)
[(p(U+'confirmation_002',D1+140+f,-1,1.2),p(U+'glass_001',D1+140+f,-3,1.5),lauf(D1+140+f,D1+146+f,F+'bee-1',-15,1.2,fi=.05,fo=.1)) for f in(0,8)]
p(G+'breath-2',D1+184,-14,1.3,0,cut=6,fade=.3);p(G+'pop-2',D1+190,-3,1.7);p(U+'drop_003',D1+196,-9,1.6);p(U+'drop_003',D1+204,-8,1.3);lauf(D1+208,D1+216,G+'breath-2',-3,(1.2,1.9),fi=.1,fo=.02)
weinen(D1+216,D1+243,2,0.)
m.musik(sys.argv[4],1.,((0,2),(56,3),(A2,3),(B1,2),(B1+50,2),(B2,2),(B2+104,3),(B2+172,4),(B3,4),(B3+62,3),(C1,1),(C1+64,2),(C1+92,1),(C2,3),(C2+92,1),(C2+146,-3),(C2+166,-2),(C2+199,3),(C3,3),(C3+92,3),(C3+134,4),(D1,3),(D1+56,3),(D1+92,3),(D1+158,1),(D1+182,3),(N,2)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
