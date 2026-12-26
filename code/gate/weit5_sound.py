"""python3 weit5_sound.py <folder with the sounds> <silent film> <film with sound> <weit5_music.wav out of weit5_noten.py>
Early morning. One hears the lamp, a cricket, the clock. And air going in, more of it every time"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1500;m=start(sys.argv[1],N,91);S1,S2,S3,S4,S5,S6,S7,S8=0,136,326,464,640,850,1044,1294
def luft(f,l,db=-8.,r=1.,x=0.,aus=10): lauf(f,f+l,G+'breath-1',db,(.7*r,1.1*r),fi=.2,fo=.05,x=x);lauf(f,f+l,G+'wind-4',db-7,(.9*r,1.8*r),fi=.4,fo=.05,x=x);lauf(f+l,f+l+aus,G+'breath-2',db-3,(1.*r,.6*r),fi=.05,fo=.5,x=x)     # in. and out
def schmatz(f,db=-9.,x=0.,r=1.): p(G+'squish-%d'%(1+int(f)%5),f,db,1.5*r,x,cut=5);p(G+'eat-%d'%(1+int(f)%5),f,db-9,1.5*r,x,cut=4)
def gummi(f,db=-9.,x=0.,r=1.,l=6): p(G+'plastic-%d'%(1+int(f)%4),f,db,.8*r,x,cut=l,fade=.1);p(Q+'creak3',f,db-6,.8*r,x,cut=l,fade=.1)
def kopf_(f,db=-10.,x=0.,r=1.): hui(f,db,1.4*r,x);p(Q+'cloth%d'%(1+int(f)%4),f,db-2,1.4,x)
def aug(f,db=-10.,r=1.,x=0.): p(U+'drop_003',f,db,1.3*r,x);p(U+'click_001',f,db-6,1.2*r,x)
def tasse(f,db=-8.,r=1.,x=.2): p(I+'impactGlass_light_00%d'%(int(f)%5),f,db,.8*r,x);p(I+'impactPlate_light_00%d'%(int(f)%5),f,db-5,1.7*r,x)
def stein5(f,db=-3.,r=1.,x=0.): p(I+'impactMining_00%d'%(int(f)%5),f,db,.7*r,x);p(I+'impactSoft_heavy_00%d'%(int(f)%5),f,db-3,.6*r,x)
def grollen(a,b,db=-10.,r=.6): lauf(a,b,G+'thunder-1',db,r,fi=.2,fo=.2);lauf(a,b,Y+'lowFrequency_explosion_000',db-2,r*.8,fi=.1,fo=.3)
def tick5(a,b,db=-22.): [p(G+'clock_tick-1',f,db,(1. if i%2==0 else .86),-.2) for i,f in enumerate(np.arange(a,b,12.))]
def flatter(f,db=-12.,x=0.): p(G+'wing_flap-1',f,db,1.3,x)
def bahnhof(a,b,db=-9.,x=(0.,0.)): lauf(a,b,F+'generator-1',db-6,.7,fi=.15,fo=.2);lauf(a,b,F+'traffic-2',db-4,1.1,fi=.2,fo=.3);[(p(I+'impactPlate_medium_00%d'%(i%5),f,db-2,.7,.1*(-1)**i),p(I+'impactMetal_medium_00%d'%(i%5),f+.8,db-6,.8,.1*(-1)**i),p(I+'impactPlate_medium_00%d'%((i+1)%5),f+3.4,db-4,.66,.1*(-1)**i)) for i,f in enumerate(np.arange(a+4,b-2,11.))]
lauf(0,S5+78,G+'crickets-1',-30,1.,fi=.05,fo=.05);lauf(S5+78,S7,G+'crickets-1',-32,1.,fi=.05,fo=.1);lauf(S8+130,N-8,G+'crickets-1',-28,1.,fi=.2,fo=.02)
# five to six
p(F+'owl-1',10,-15,1.1,.1);lauf(54,S4,F+'fridge-1',-34,1.6,fi=.02,fo=.05);tick5(54,S2+100,-23)
p(Q+'cloth2',60,-14,1.3,.2);p(U+'drop_002',66,-16,1.6,.2);gummi(76,-14,.2);aug(78,-12,1.1,-.1);kopf_(76,-14,.2);kopf_(84,-13,.2);[tasse(88+i*3,-16,1.2+.1*i) for i in range(2)];p(U+'drop_003',91,-12,1.9,.2);schmatz(94,-15,.2);tasse(99,-10,1.);kopf_(90,-15,-.1);[p(G+'clock_tick-1',106+i*6,-9,1. if i%2==0 else .86) for i in range(5)];p(I+'impactMetal_light_001',118,-10,1.4)
# there's one coming
f=S2;[gummi(f+9+i*2.4,-15,.0,1.2+.05*i,3) for i in range(3)];aug(f+17,-5,1.2);p(G+'slap-1',f+24,-3,1.1);p(G+'squish-1',f+25,-6,1.);[gummi(f+30+i*2.6,-10+.3*i,0,.8+.05*i,4) for i in range(11)];lauf(f+30,f+58,G+'bubbles-2',-18,.7,fi=.1,fo=.1);aug(f+50,-6,1.6);p(G+'pop-1',f+58,-6,.7);gummi(f+61,-6,0,.6,5);luft(f+62,14,-3,.7,0,16);p(Q+'creak1',f+66,-8,.5,0,cut=14,fade=.2);hui(f+66,-4,.6);p(I+'impactSoft_medium_001',f+92,-6,1.1);schmatz(f+93,-7);schmatz(f+97,-7,0,1.1);schmatz(f+100,-10,0,1.2);p(U+'drop_003',f+88,-14,1.8)
f=S2+104;[p(U+'click_001',f+i*2,-15,1.1,-.1) for i in range(2)];aug(f+5,-7,1.3,-.1);kopf_(f+12,-6,-.1);kopf_(f+18,-7,-.1);p(Q+'cloth3',f+18,-9,1.4,-.1);gummi(f+30,-12,-.1,1.4,4);aug(f+37,-6,1.5,-.1);[gummi(f+42+i*2.4,-11,-.1,1.1+.04*i,3) for i in range(6)];luft(f+58,12,-3,1.,-.1,13);p(Q+'creak1',f+60,-8,.8,-.1,cut=12,fade=.2);kopf_(f+59,-4,-.1);schmatz(f+81,-9,-.1,1.2);aug(f+60,-9,1.,.2);aug(f+76,-7,.9,.2)
f=S3
for i,(x,l) in enumerate(((0,13),(13,13),(26,12),(38,12),(50,8),(58,8),(66,6),(72,6))):
    g=f+x;h=7 if i<4 else 2 if i<6 else 1;p(K_+'card-slide-1' if 0 else Q+'cloth1',g,-10,1.6,.2*(-1)**i);i<4 and gummi(g+3,-9,.1*(-1)**i,1.+.1*i,4);luft(g+h,(l-h)*.7,-3,(.7 if i%2==0 else 1.)*(1+.04*i),.1*(-1)**i,4);hui(g+h,-2,.8+.05*i,.2*(-1)**i);p(G+'pop-1',g+h,-7,.6+.08*i)
p(G+'slap-1',f+33,-6,1.2);p(U+'drop_003',f+82,-8,.8);p(I+'impactSoft_medium_002',f+82,-6,1.);[p(U+'drop_003',f+80+i*1.5,-14,1.6+.1*i,.2*(-1)**i) for i in range(4)];gummi(f+86,-9,.1,.9,6);gummi(f+88,-9,-.1,1.2,6);p(G+'breath-2',f+104,-13,.9,.1,cut=14,fade=.4);p(G+'breath-2',f+107,-13,1.2,-.1,cut=14,fade=.4);p(F+'owl-2',f+130,-16,1.1,-.4,cut=12,fade=.3)
# who else was looking
f=S4;aug(f+5,-5,1.7,-.1);gummi(f+15,-9,-.1,1.7,4);gummi(f+20,-9,-.1,1.8,4);luft(f+27,10,-6,1.7,-.1,8);flatter(f+28,-8,-.1);p(U+'glass_001' if 0 else U+'drop_002',f+46,-9,1.7,-.1);lauf(f+46,f+66,G+'whoosh-3',-9,(.8,1.3),fi=.3,fo=.2)
g=S4+56;lauf(g,g+76,G+'wind-4',-26,.6,fi=.2,fo=.1);p(U+'drop_002',g+8,-8,.6);p(U+'drop_002',g+12,-8,.55);p(U+'drop_002',g+18,-9,.6);gummi(g+23,-8,0,.4,6);gummi(g+28,-7,0,.42,6);luft(g+34,24,0,.45,0,14);lauf(g+36,g+58,G+'wind-3',-6,(.6,1.4),fi=.3,fo=.1);[p(U+'glass_001',g+42+i*1.3,-13,1.4+.06*i,.5*(-1)**i*(1-i/14.)) for i in range(13)];p(I+'impactSoft_heavy_001',g+64,-3,.7);schmatz(g+65,-6,0,.6);p(G+'pop-3',g+66,-2,1.2);p(U+'glass_001',g+67,-6,2.);schmatz(g+70,-9,0,.6)
g=S4+132;lauf(g,g+22,G+'wind-3',-10,(1.,1.5),fi=.05,fo=.2);[flatter(g+i*4,-12,.3*(-1)**i) for i in range(5)];p(Q+'cloth4',g+26,-8,1.1,-.1);p(Q+'cloth4',g+27,-8,1.3,.2);p(I+'impactSoft_medium_001',g+26,-9,1.6);kopf_(g+33,-6)
p(G+'steam_whistle-1',S4+165,-9,.8,.4,cut=16,fade=.3)
# six o'clock
f=S5;p(G+'bell-1',f,-7,1.1,-.2,cut=30,fade=.5);[p(Q+'creak2',f+i*2.3,-8,1.+.05*(i%4),.2,cut=3) for i in range(12)];[p(I+'impactMetal_light_00%d'%(i%5),f+i*3.5,-12,1.2,.2) for i in range(8)];kopf_(f+6,-6,-.1);blech_=p(I+'impactPlate_medium_002',f+24,-5,.8,-.4);p(Q+'creak1',f+4,-10,.7,-.4,cut=18,fade=.2);lauf(f+6,f+34,F+'generator-1',-14,(.5,.8),fi=.5,fo=.05,x=.5)
bahnhof(f+30,f+78,-5);hui(f+32,0,.6,.4);p(G+'steam_whistle-1',f+33,-5,.75,.2,cut=18,fade=.3);lauf(f+30,f+78,G+'wind-3',-8,1.3,fi=.05,fo=.1)
g=S5+78;bahnhof(g,g+44,-13);lauf(g,g+44,F+'traffic-2',-16,(1.,.6),fi=.05,fo=.5);aug(g+8,-4,.45);stein5(g+13,-8,.8);grollen(g+22,g+42,-8,.5);[stein5(g+27+i*3,-8+i,.7+.05*i,.2*(-1)**i) for i in range(5)];luft(g+33,18,2,.35,0,6);lauf(g+34,g+53,G+'wind-3',-2,(.7,1.5),fi=.2,fo=.03);p(G+'steam_whistle-1',g+42,-8,.9,0,cut=12,fade=.4);krach(g+54,2,0,.7);stein5(g+54,3,.5);p(I+'impactMining_001',g+55,2,.4);grollen(g+54,g+74,-5,.6);p(G+'bubbles-1',g+57,-4,.4);p(F+'burp-1' if 0 else G+'pop-3',g+58,-4,.4);[p(G+'steam_whistle-2',g+58+i*4,-17,1.3+.1*i,0,cut=5,fade=.2) for i in range(3)];stein5(g+64,-8,.9)
g=S5+154;aug(g+5,-7,1.4);gummi(g+9,-5,0,1.2,8);aug(g+24,-7,1.2);gummi(g+28,-4,0,.7,8);p(G+'pop-1',g+28,-5,.5);aug(g+41,-9,1.2,-.1);aug(g+42,-9,.9,.2);aug(g+47,-6,1.);p(F+'owl-3',g+44,-19,1.,-.4,cut=9,fade=.3)
# nobody can do it when he has to
f=S6;lauf(f,S7,G+'wind-4',-28,.6,fi=.1,fo=.1);[p(I+'footstep_concrete_00%d'%(i%5),f+i*3.,-8,1.1,.5-.08*i) for i in range(6)];[(p(I+'footstep_grass_00%d'%(i%5),f+i*5.7,-7,.8,.6-.15*i),p(G+'squish-%d'%(1+i),f+i*5.7,-15,1.2,.5-.1*i)) for i in range(4)];kopf_(f+16,-10,.2);p(Q+'cloth1',f+24,-12,1.3,.2);lauf(f+26,f+46,F+'generator-1',-24,.6,fi=.2,fo=.05);[stein5(f+x,-3,1.6,-.1) for x in(34,38,42)];grollen(f+44,f+56,-12,.7);p(U+'drop_002',f+46,-2,.42);aug(f+49,-7,1.4)
f=S6+56;gummi(f+6,-10,-.1,1.4,4);aug(f+14,-3,1.8);p(U+'glass_001',f+14,-7,1.7);[gummi(f+22+i*3,-11,-.1,1.4,2) for i in range(3)]
g=S6+86;[(luft(g+i*8,5,-10,1.2,-.1,3),p(G+'slap-1',g+2+i*3,-15,1.6,-.1)) for i in range(3)];p(U+'drop_002',g+14,-5,.4);stein5(g+15,-9,.7);[(gummi(g+28+i*4.5,-6,0,.7+.05*i,4),luft(g+28+i*9,5,-11,.7,0,3) if i<3 else None) for i in range(6)];p(U+'click_003',g+39,-6,.5);p(U+'click_003',g+42,-6,.6)
g=S6+140;[p(Q+'cloth%d'%(1+i%4),g+i*9.8,-14,1.2,.1) for i in range(4)];stein5(g+20,-14,.8);hui(g+27,-12,1.4,.3);tasse(g+34,2,1.,.3);tasse(g+37,-5,1.2,.35);tasse(g+40,-10,1.4,.4);p(U+'drop_002',g+36,-1,.42);stein5(g+36,-4,.8);aug(g+36,-5,1.5,.1);p(G+'breath-2',g+45,-13,1.,0,cut=9,fade=.3)
# and then it comes by itself
f=S7;lauf(f,S7+150,G+'bird-2',-29,1.,fi=.3,fo=.2);p(G+'breath-1',f+12,-10,1.1,-.2,cut=8,fade=.2);p(G+'breath-2',f+19,-8,1.,-.2,cut=18,fade=.5);p(U+'click_003',f+10,-11,.5);p(U+'click_003',f+13,-11,.6);p(Q+'cloth3',f+26,-14,1.2);gummi(f+28,-14,.2,.8,6)
g=S7+46;[gummi(g+12+i*3.4,-15,-.2,1.5,2) for i in range(4)];aug(g+20,-9,1.4,-.2);aug(g+29,-6,1.1,.3);luft(g+37,8,-10,1.1,-.2,2);aug(g+46,-7,1.6,-.2);aug(g+47,-9,1.,.3);[p(Q+'cloth%d'%(1+i%4),g+53+i*4,-12,1.5,.1) for i in range(4)];luft(g+59,6,-10,1.1,-.2,2);luft(g+68,13,-1,.9,-.2,12);p(Q+'creak1',g+70,-6,.8,-.2,cut=12,fade=.2);kopf_(g+70,-4,-.2);p(G+'pop-3',g+72,-6,1.,.3)
g=S7+128;gummi(g+5,-8,0,.9,4);luft(g+8,13,-1,.7,0,6);hui(g+11,-4,.6);stein5(g+12,-10,.9)
g=S7+150;grollen(g+2,g+24,-10,.5);[stein5(g+4+i*2.6,-9+i*.8,.7+.05*(i%3),.3*(-1)**i) for i in range(8)];krach(g+16,-2,0,.6);stein5(g+16,2,.5);luft(g+20,40,3,.33,0,8);lauf(g+22,g+44,G+'wind-3',0,(.8,1.5),fi=.2,fo=.2);[flatter(g+22+i*3,-10,.4*(-1)**i) for i in range(7)];lauf(g+30,g+68,F+'generator-1',-8,(.5,1.1),fi=.4,fo=.02);lauf(g+30,g+68,F+'traffic-2',-9,(.8,1.5),fi=.4,fo=.02);p(G+'steam_whistle-1',g+44,-2,.8,0,cut=24,fade=.3);[p(I+'impactPlate_medium_00%d'%(i%5),g+34+i*3.4,-10+i*.7,.7) for i in range(10)];aug(g+42,-5,1.2,.3);aug(g+42,-5,.9,-.3);hui(g+60,1,.6)
g=S7+218;bahnhof(g,S8,-4);lauf(g,S8,G+'wind-3',-7,1.4,fi=.02,fo=.15);[luft(g+2+i*4,4,-13,1.+.15*(i%4),.3*(-1)**i,3) for i in range(7)]
# good morning
f=S8;bahnhof(f,f+26,-20);lauf(f,f+26,F+'traffic-2',-20,(1.1,.7),fi=.02,fo=.7);lauf(f+20,f+130,G+'bird-1',-22,1.,fi=.3,fo=.2);lauf(f+40,f+126,G+'bird-3',-24,1.1,fi=.2,fo=.2);p(Q+'cloth2',f+9,-12,1.1,.1);p(Q+'cloth3',f+20,-10,1.,.1);p(I+'impactSoft_medium_001',f+27,-10,1.3,.1);p(Q+'creak2',f+29,-14,.7,.1,cut=6)
[(p(G+'breath-1',x,-12,.62,.1,cut=9,fade=.3),p(G+'breath-2',x+10,-14,.6,.1,cut=9,fade=.4)) for x in np.arange(f+32,f+146,20.)];p(U+'glass_001',f+58,-11,1.1,-.4);aug(f+58,-9,.7,-.4);luft(f+69,9,-12,.7,.1,8);aug(f+86,-10,.8,-.2);gummi(f+97,-9,-.1,.5,6);gummi(f+101,-9,-.1,.5,5);luft(f+104,16,-1,.5,-.1,18);p(G+'campfire-1',f+104,-14,.7,-.1,cut=22,fade=.4);lauf(f+119,f+142,G+'whoosh-3',-9,(.9,.5),fi=.1,fo=.4,x=-.3)
[p(G+'clock_tick-1',f+152+i*1.1,-8,1.+.02*i) for i in range(12)];p(I+'impactMetal_light_001',f+165,-9,1.3);aug(f+173,-4,.9,.1);aug(f+174,-5,1.3,-.1);[gummi(f+181+i*2.2,-10,0,1.+.05*i,3) for i in range(3)];luft(f+186,9,0,.7,0,2);hui(f+189,1,.6)
m.musik(sys.argv[4],1.,((0,0),(S2,-1),(S2+62,1),(S3,0),(S3+82,2),(S4,0),(S5,0),(S5+130,2),(S6,0),(S6+140,1),(S7,3),(S7+110,0),(S7+150,0),(S8,1),(S8+94,0),(S8+130,2),(N,0)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.13,.3);print('loudness',lu);print(lv)
