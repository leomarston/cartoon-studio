"""python3 folgt_sound.py <folder with the sounds> <silent film> <film with sound> <folgt_music.wav out of folgt_noten.py>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1718;m=start(sys.argv[1],N,111);n1,n2,d1,d2,d3,d4,d5,d6,e1,e2,e3,e4,e5,f1,f2,g1,g2,g3,g4,h1=0,70,144,210,280,380,464,524,576,712,788,848,968,1052,1104,1216,1300,1370,1448,1568
def latsch(f,db=-10.,x=0.,r=1.): p(I+'footstep_carpet_00%d'%R.randrange(5),f,db,1.35*r*R.uniform(.94,1.06),x);p(I+'footstep_concrete_00%d'%R.randrange(5),f+.6,db-7,1.7*r,x,cut=3)
def sand(f,db=-12.,x=0.,r=1.3): p(I+'footstep_snow_00%d'%R.randrange(5),f,db,r*R.uniform(.92,1.08),x)
def nass(f,db=-9.,x=0.,r=1.): p(G+'splash-%d'%(1+int(f)%5),f,db,r,x,cut=12,fade=.2);p(G+'squish-%d'%(1+int(f)%5),f,db-6,1.1*r,x)
def welle_(f,db=-12.,r=.9,x=0.,n=1): p(G+'ocean_wave-%d'%n,f,db,r,x,cut=60,fade=.8)
def platsch(f,db=0.,x=0.,r=1.): p(G+'splash-%d'%(1+int(f)%5),f,db,.7*r,x);p(G+'splash-%d'%(1+int(f+1)%5),f+1,db-3,.9*r,x);p(G+'ocean_wave-2',f,db-4,1.1*r,x,cut=40,fade=.6);p(Y+'lowFrequency_explosion_000',f,db-8,.9,x,cut=24,fade=.5)
def hechel(a,b,db=-15.,x=0.,st=8.): [p(G+'breath-2',f,db,1.25 if i%2 else 1.5,x,cut=6,fade=.1) for i,f in enumerate(np.arange(a,b,st/2.))]      # it pants. it's only waves
def ball_(f,db=-7.,x=0.,r=1.): p(I+'impactSoft_medium_00%d'%(int(f)%4),f,db,1.4*r,x);p(G+'pop-1',f,db-6,.8*r,x)
def schwanz(a,b,db=-14.,x=0.,st=6.): [p(G+'swim-1',f,db,1.3,x,cut=7,fade=.2,frm=R.uniform(0,1.)) for f in np.arange(a,b,st)]
def meer_(a,b,db=-24.): lauf(a,b,G+'ocean_wave-1',db,.8,fi=.6,fo=.5)
def schleck(f,db=-2.,x=0.,r=1.): p(G+'squish-3',f,db,.6*r,x);p(G+'squish-2',f+2,db-3,.7*r,x);p(G+'drink-1',f,db-7,.6*r,x,cut=10)
# walkies
meer_(n1,n2+60,-20);lauf(n1,n2+30,G+'crickets-2',-31,1.,fi=.4,fo=.4);[welle_(n1+6+i*26,-13,.7+.05*i,-.3,1+i%2) for i in range(3)];p(G+'breath-2',n1+34,-6,.42,.3,cut=26,fade=.4);[p(G+'bubbles-3',n1+10+i*14,-17,1.2,-.2) for i in range(3)]
# sit. stay
[p(Q+'cloth%d'%(1+i%4),n2+6+i*4,-10,1.2,.1) for i in range(5)];p(Q+'clothBelt',n2+24,-6,1.,.1);p(I+'impactWood_medium_002',n2+26,-7,1.2,.1);p(G+'bell-1',n2+27,-19,2.,.1);[nass(n2+32+i*3.5,-13,-.3,1.3) for i in range(4)];hechel(n2+2,n2+48,-17,-.3);schwanz(n2+2,n2+48,-15,-.4);hui(n2+52,-9,.6,.3);p(G+'rooster-1' if 0 else F+'rooster-1',n2+58,-17,1.,.6);[p(G+'seagull-%d'%(1+i),n2+64+i*30,-20,1.,.4-.4*i) for i in range(3)]
# what's that
meer_(d1,d4,-23);[ball_(d1+f,-5,.4,1.+.05*i) for i,f in enumerate((0,10,20))];[p(Q+'cloth%d'%(1+i),d1+4+i*10,-17,1.4,.4) for i in range(3)];hui(d1+28,-8,1.4,.3);ball_(d1+30,-1,.3,.8);[ball_(d1+a,-10-i*2,.2-.1*i,1.1) for i,a in enumerate((35,40,45))];p(G+'bubbles-3',d1+22,-13,.9,-.3);p(G+'bubbles-3',d1+27,-13,1.1,-.3);p(U+'drop_003',d1+44,-7,1.1,-.2);p(U+'drop_003',d1+47,-7,1.4,-.2);p(U+'drop_002',d1+56,-12,1.,-.2)
# it brings it back
nass(d2+7,-8,-.2,1.2);ball_(d2+10,-7,-.1);[sand(d2+12+i*3,-19,.1*i) for i in range(4)];ball_(d2+24,-12,.3);p(U+'drop_003',d2+28,-9,1.3,.3);platsch(d2+34,-2,-.2,1.2);[p(F+'drip-%d'%(1+i%4),d2+44+i*4,-14,1.1,-.2) for i in range(5)];hechel(d2+42,d3+14,-12,-.3);schwanz(d2+42,d3+14,-12,-.4);p(Q+'cloth2',d2+56,-14,1.5,.3)
# fetch
p(Q+'cloth4',d3+2,-11,1.1,.3);hui(d3+13,-2,1.3,.2);p(Q+'cloth1',d3+15,-8,1.4,.3);hui(d3+20,-13,1.9,-.4);platsch(d3+26,-1,-.4,1.);lauf(d3+26,d3+44,G+'water_flow-1',-6,(1.4,.6),fi=.1,fo=.3,x=-.5);p(G+'swim-1',d3+30,-8,.7,-.5);p(Q+'creak1',d3+42,-6,.8,-.2,cut=10);p(I+'impactWood_heavy_002',d3+48,-7,.8,-.2);[p(G+'slap-1',d3+44+i*3.4,-13,1.7+.1*(i%3),-.4+.2*(i%3)) for i in range(6)];p(G+'seagull-3',d3+50,-14,1.,.4)
lauf(d3+54,d3+73,Y+'lowFrequency_explosion_000',-9,.7,fi=.5,fo=.05);lauf(d3+56,d3+73,G+'water_flow-2',-4,(.6,1.4),fi=.5,fo=.05);platsch(d3+72,5,0,.75);platsch(d3+74,1,.2,1.1);[p(F+'drip-%d'%(1+i%4),d3+78+i*3,-10,1.+.1*(i%3),.3) for i in range(6)];p(G+'squish-4',d3+77,-9,1.5,.3);p(U+'tick_002',d3+82,-9,1.2,.3);hechel(d3+76,d4,-12,-.3);schwanz(d3+76,d4,-12,-.4)
# bigger
for i in range(3):
    a=d4+28*i;hui(a-1,-3,1.4,.2);lauf(a+3,a+13,G+'water_flow-2',-7,(.7,1.5),fi=.2,fo=.05,x=-.3);platsch(a+14,0+i,-.2,1.05-.12*i);[p(F+'drip-%d'%(1+k%4),a+18+k*3,-13,1.,-.1) for k in range(3)];schwanz(a+17,a+28,-13,-.4)
p(I+'impactWood_medium_003',d4+15,-5,.9,-.1);p(Q+'creak1',d4+44,-5,.7,-.1,cut=12);p(I+'impactMetal_heavy_001',d4+43,-5,.7,-.1);p(G+'steam_whistle-1',d4+72,-7,.8,-.1,cut=16,fade=.4);p(I+'impactMetal_heavy_003',d4+71,-3,.5,-.1);p(Q+'creak1',d4+73,-4,.5,-.1,cut=12)
# but it's lunch
for i in range(3): p(I+'impactBell_heavy_000',d5+i*6,0,.62);p(I+'impactBell_heavy_002',d5+i*6,-5,.9,.2)
meer_(d5+16,e1,-23);hechel(d5+16,d5+24,-13,-.3);p(U+'drop_003',d5+24,-11,.8,.3);p(G+'breath-2',d5+36,-9,.6,-.3);[sand(d5+44+i*8.5,-12,.3+.1*i) for i in range(6)];p(Q+'clothBelt2',d5+46,-9,.8,0);p(Q+'creak3',d5+47,-10,.7,-.1)
# not a very good knot
[p(Q+'creak2',d6+1+i*2.6,-9+.5*i,1.+.05*i,0,cut=5) for i in range(5)];lauf(d6,d6+14,Q+'creak3',-15,1.4,fi=.1,fo=.05);p(G+'pop-3',d6+16,-1,.9);p(G+'whip-1',d6+16,-8,1.3);p(Q+'cloth3',d6+25,-10,1.);p(U+'drop_002',d6+30,-11,1.,-.2);p(U+'drop_003',d6+38,-7,1.4,-.2);hechel(d6+44,e1,-10,-.2);schwanz(d6+44,e1,-11,-.3,4.)
# is there somebody
for a,b in((0,28),(50,72),(92,103)): [latsch(e1+f,-8-(3 if i%2 else 0),.25) for i,f in enumerate(np.arange(a+3,b,8.))];[nass(e1+f,-14,-.3,1.5) for f in np.arange(a+6,b+2,7.5)]
lauf(e1,e1+30,G+'water_flow-3',-23,1.,fi=.2,fo=.1);p(U+'drop_003',e1+28,-11,1.1,.3);p(G+'squish-1',e1+30,-6,1.2,-.3);p(I+'impactMining_001',e1+30,-7,.8,-.3);lauf(e1+31,e1+50,G+'water_flow-1',-9,1.5,fi=.05,fo=.05,x=-.1);p(G+'pigeon-1' if 0 else G+'bird-2',e1+40,-20,1.,.5);lauf(e1+50,e1+72,G+'water_flow-3',-22,1.,fi=.2,fo=.1);quietsch(e1+72,-14,1.9,.3,1,6);hui(e1+73,-6,1.5,.3);p(G+'page_turn-1',e1+72,-4,1.,-.2);p(G+'paper-1',e1+74,-7,1.,-.2);[p(G+'page_turn-%d'%(2+i),e1+82+i*6,-13,1.1,-.2) for i in range(2)];lauf(e1+92,e1+126,G+'water_flow-3',-19,(1.,.8),fi=.2,fo=.2);p(U+'drop_002',e1+110,-9,.8,.2);p(U+'drop_002',e1+118,-9,.7,.2);schleck(e1+126,-7,0,1.2);hechel(e1+127,e2,-8,-.1)
# no
[hui(e2+5+i*5.7,-12,1.7,-.1) for i in range(3)];p(Q+'cloth1',e2+8,-15,1.4,.1);nass(e2+22,-8,-.2,1.1);hechel(e2+20,e2+42,-12,-.2);schwanz(e2+2,e2+42,-14,-.4);p(G+'breath-2',e2+34,-11,.9,.2);tuer_(e2+48,-5,.3,True);[latsch(e2+50+i*4,-13,.3) for i in range(3)];tuer_(e2+65,0,.3,False);p(I+'impactWood_heavy_003',e2+65,-3,.8,.3);p(G+'breath-2',e2+70,-10,.6,-.2)
# there's a hole in it
[(p(Q+'creak2',e3+1+i*3.3,-9,.8,.2,cut=5),nass(e3+1+i*3.3,-14,.1,1.5)) for i in range(5)];p(U+'drop_003',e3+20,-9,.8);p(U+'drop_003',e3+26,-9,1.3);p(G+'squish-1',e3+34,-3,.7);lauf(e3+36,e4+2,G+'water_flow-2',-4,(.7,2.),fi=.2,fo=.05,x=.1);lauf(e3+38,e4,G+'toilet_flush-1',-9,1.3,fi=.2,fo=.1);[p(G+'bubbles-%d'%(1+i%5),e3+40+i*4,-10,1.2+.1*i,.1) for i in range(5)]
# lunch
[p(G+'dishes-%d'%(1+i%4),e4+2+i*5,-17,1.4,0,cut=6) for i in range(2)];p(G+'eat-1' if 0 else G+'squish-4',e4+6,-15,1.5);p(U+'drop_003',e4+12,-6,1.7,.2);p(G+'bubbles-3',e4+13,-10,1.6,.2);hechel(e4+15,e4+23,-14,.2,5.);p(F+'porcelain-1',e4+23,-3,1.2,.2);p(G+'bubbles-3',e4+25,-13,1.,.2);p(F+'gate-1' if 0 else Q+'creak2',e4+29,-8,1.2,-.4,cut=6);nass(e4+30,-6,-.4,1.4);p(U+'drop_003',e4+31,-7,1.4,-.4);hechel(e4+34,e4+60,-15,-.4,6.);p(U+'drop_003',e4+46,-6,1.5,-.1);nass(e4+46,-9,-.1,1.6);lauf(e4+50,e4+66,G+'spray-1',-9,1.3,fi=.05,fo=.05,x=.3)
p(Q+'creak1',e4+55,-3,.6,.5,cut=12);p(I+'impactWood_heavy_001',e4+57,-1,.7,.5);p(Q+'creak1',e4+59,-2,.5,.5,cut=10);p(I+'impactWood_heavy_002',e4+61,1,.6,.5);p(I+'impactPlank_medium_003',e4+66,3,.7,.4);p(I+'impactWood_heavy_004',e4+66,2,.6,.4);platsch(e4+67,4,.3,.7);lauf(e4+68,e5,G+'water_flow-2',-8,(.8,1.),fi=.05,fo=.2);klirr(e4+69,-6,-.2);p(F+'porcelain-3',e4+70,-4,1.,-.1);[p(G+'bubbles-%d'%(1+i%5),e4+78+i*6,-11,.7,.4*math.sin(i)) for i in range(7)];hechel(e4+84,e5,-10,.3);p(G+'breath-2',e4+106,-12,1.3,-.1)
# and the others
meer_(e5,f1,-16);[welle_(e5+4+i*20,-11,1.,(-.4,.4)[i%2],1+i%2) for i in range(4)];hechel(e5,f1,-13,-.2);schwanz(e5,f1,-11,.4,6.);p(G+'page_turn-2',e5+10,-9,1.,-.2);p(G+'bicycle_bell-1',e5+44,-6,1.,.2);[p(Q+'metalClick',e5+30+i*4,-18,1.2,.2) for i in range(9)];p(G+'dog-1',e5+72,-11,.8,.3);p(G+'seagull-2',e5+22,-13,1.,.4)
# there was something here
lauf(f1,f2,G+'wind-4',-19,.7,fi=.3,fo=.3);p(Q+'creak1',f1+3,-9,.4,.1,cut=18);[p(G+'slap-1',f1+3+i*5.2,-18,1.8,-.3) for i in range(9)];[p(U+'tick_002',f1+4+i*3.9,-13,1.5+.1*(i%2),.5) for i in range(8)];p(G+'steam_whistle-2',f1+20,-18,.7,.1,cut=14,fade=.5);p(U+'drop_003',f1+36,-9,.9,.4);p(Q+'cloth3',f1+44,-12,1.2,.4)
# both of them are round
meer_(f2,f2+28,-18);schleck(f2+2,-1,0,.8);p(U+'drop_003',f2+14,-13,1.,.1);hui(f2+21,-3,1.4,.1);platsch(f2+27,-2,-.4,1.);lauf(f2+28,f2+46,G+'water_flow-1',-6,(1.4,.5),fi=.1,fo=.3,x=-.3);[p(F+'drip-%d'%(1+i%4),f2+34+i*2.2,-12,1.+.1*(i%3),.5*math.sin(i*2.)) for i in range(7)];p(U+'drop_003',f2+37,-10,.8,.1);lauf(f2+42,f2+49,G+'water_flow-2',-6,(.8,1.5),fi=.2,fo=.05,x=-.3);platsch(f2+49,2,-.1,.85);meer_(f2+50,g1+62,-19);p(U+'drop_002',f2+58,-12,1.,.1);p(U+'drop_002',f2+66,-12,1.2,.1)
for a in(74,): p(G+'sawing-1',f2+a,-15,.42,0,cut=12,fade=.4)
p(U+'glass_001',f2+90,-10,1.4,.1);p(U+'glass_001',f2+102,-8,1.8,.1);hechel(f2+88,g1+36,-14,-.3)
# fetch!
p(Q+'cloth2',g1+5,-12,1.1,.1);hui(g1+20,0,1.3,.1);[hui(g1+23+i*3,-12-i*2,1.6+.15*i,.1) for i in range(4)];p(I+'impactBell_heavy_004',g1+35,-6,.5);ball_(g1+35,-1,0,.8);p(G+'pop-3',g1+35,-3,.6);p(G+'spring-3',g1+36,-10,1.2)
lauf(g1+40,g1+62,G+'water_flow-2',-8,(.6,1.3),fi=.3,fo=.05);[p(Q+'cloth%d'%(1+i%4),g1+40+i*2.4,-10,.7,-.3+.1*(i%2)) for i in range(9)];[nass(g1+42+i*4,-15,-.3,.8) for i in range(5)];platsch(g1+62,5,-.2,.7);p(G+'whoosh-4',g1+62,1,.6);lauf(g1+63,g2+16,G+'water_flow-2',-3,(.9,1.5),fi=.05,fo=.3);p(Y+'lowFrequency_explosion_000',g1+62,0,.7,0,cut=30,fade=.6)
# up there
ball_(g2,-9,.1,.8);lauf(g2,g3,G+'wind-4',-22,1.,fi=.2,fo=.3);[p(U+'drop_002',g2+f,-11,.7+.1*i,.2) for i,f in enumerate((6,12,18))];hechel(g2+18,g2+29,-9,-.3);schleck(g2+30,4,0,.6);p(G+'squish-1',g2+33,1,.5,.1);p(G+'squish-5',g2+38,0,.6,.2);p(G+'pop-3',g2+34,-3,.8,.2);[hui(g2+36+i*5,-14,1.3,.3+.1*i) for i in range(4)];[p(F+'drip-%d'%(1+i%4),g2+44+i*3.4,-10,.9+.1*(i%3),.2) for i in range(8)];ball_(g2+44,-10,-.2)
# what does it look like here
[p(F+'drip-%d'%(1+i%4),g3+1+i*1.9,-11,.9+.1*(i%4),.6*math.sin(i*2.)) for i in range(12)];p(Q+'creak1',g3+8,-9,.4,-.1,cut=14);[p(G+'slap-1',g3+4+i*6,-17,1.8,.3) for i in range(4)];p(G+'page_turn-3',g3+18,-11,1.);p(U+'drop_002',g3+32,-9,.7,.2);p(G+'breath-2',g3+38,-8,.7,-.3);p(G+'breath-2',g3+48,-7,.42,.2,cut=16,fade=.3);p(Q+'clothBelt',g3+59,-7,1.,0);p(U+'glass_001',g3+62,-14,.8);lauf(g3+60,h1,G+'crickets-2',-28,1.,fi=.6,fo=.3)
# home
[nass(g4+2+i*5.1,-9,.3-.05*i,1.2) for i in range(11)];lauf(g4,g4+56,G+'water_flow-3',-15,1.,fi=.2,fo=.3);schwanz(g4,g4+56,-15,.4);hechel(g4,g4+56,-17,0.);p(F+'owl-2',g4+30,-18,1.,.5);platsch(g4+62,-3,-.3,1.1);p(U+'drop_003',g4+65,-10,1.3,.2);ball_(g4+72,-7,0,1.);schleck(g4+80,-1,0,.8);p(Q+'cloth3',g4+92,-15,1.3,.1);p(G+'whip-1',g4+101,-3,1.1,-.2);hui(g4+102,0,.9,-.4);platsch(g4+106,-6,-.6,1.1);p(U+'drop_003',g4+104,-11,1.4,.2)
# the next day
meer_(h1,h1+66,-22);p(Q+'clothBelt2',h1+2,-9,.8,.1);p(Q+'creak3',h1+4,-12,1.,.1,cut=9);hechel(h1+8,h1+42,-13,-.3);schwanz(h1+8,h1+42,-13,-.4);p(G+'seagull-3',h1+22,-16,1.,-.5);hui(h1+39,-6,1.2,.4);p(G+'pop-1',h1+46,-9,1.,.3);[p(Q+'cloth%d'%(1+i%4),h1+48+i*2.4,-10,.8,-.3) for i in range(7)];[hui(h1+52+i*3,-14,1.7,.2) for i in range(4)];platsch(h1+64,3,-.3,.8);lauf(h1+64,h1+74,G+'water_flow-2',-3,(1.,1.7),fi=.05,fo=.03)
p(G+'hiss-1',h1+74,3,.8,.2);p(G+'hiss-2',h1+74,1,.7,.1);lauf(h1+74,h1+104,G+'hiss-1',-4,(1.,.6),fi=.02,fo=.8);lauf(h1+74,h1+90,F+'frying_sizzle-1',-5,1.,fi=.02,fo=.6);p(Y+'lowFrequency_explosion_000',h1+74,-1,.9,0,cut=30,fade=.7);[p(U+'drop_002',h1+f,-9,.9+.1*(i%2),(.3 if i%2 else .1)) for i,f in enumerate((85,88,93,96))]
p(G+'pop-3',h1+112,-6,1.6,.0);p(U+'drop_003',h1+114,-9,1.8,0.);ball_(h1+108,-12,.1,1.2);[p(F+'drip-%d'%(1+i%4),h1+122+i*2.6,-12,1.2+.1*(i%3),.5*math.sin(i*2.)) for i in range(10)];hechel(h1+123,N-2,-9,0.,4.);schwanz(h1+123,N-2,-15,-.1,3.);lauf(h1+122,N,G+'rain-1',-22,1.2,fi=.3,fo=.3);schleck(h1+138,-10,.1,1.8)
m.musik(sys.argv[4],1.,((0,3),(d1,2),(d3,0),(d3+44,3),(d3+72,-1),(d4,0),(d5,1),(d6,2),(e1,1),(e3,2),(e4,2),(e4+66,-1),(e5,1),(f1,4),(f2,2),(g1,1),(g1+62,-1),(g2,2),(g3,3),(g4,2),(h1,2),(h1+74,0),(h1+90,4),(N,4)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
