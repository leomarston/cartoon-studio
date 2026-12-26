"""python3 nebel1_sound.py <folder with the sounds> <silent film> <film with sound> <nebel1_music.wav>
What the fog says is wind and sea, slowed down. What the small one says was once a cat"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
from math import sin,cos,pi
N=2182;m=start(sys.argv[1],N,23);ar=np.arange;K='casino-audio/'
C=dict(zip(['s%d'%i for i in range(1,31)],(0,92,196,242,300,364,448,498,570,634,742,776,830,872,950,1026,1098,1136,1174,1250,1290,1414,1488,1544,1606,1664,1744,1832,1922,2054)));t=lambda s,f=0:C['s%d'%s]+f
def aus_(f,db=-6.,x=0.,r=1.): p(U+'switch_003',f,db,.8*r,x);p(I+'impactGlass_light_00%d'%(int(f)%5),f,db-6,1.5*r,x);p(Y+'forceField_002',f,db-8,1.6*r,x,cut=6,fade=.1)
def an_(f,db=-4.,x=0.,r=1.): p(U+'switch_003',f,db,.7*r,x);p(G+'ding-1',f+1,db-12,.8*r,x);p(Y+'forceField_000',f,db-6,1.2*r,x,cut=16,fade=.4);p(Y+'thrusterFire_002',f,db-12,1.8*r,x,cut=7,fade=.2)
def summ(a,b,db=-26.,r=1.): lauf(a,b,F+'fridge-1',db,1.5*r,fi=.1,fo=.1)
def stief(f,db=-8.,x=0.): p(I+'footstep_concrete_00%d'%(int(f)%5),f,db,.9,x);p(I+'impactSoft_medium_00%d'%(int(f)%5),f,db-6,1.2,x)
def stange(f,db=-6.,x=0.,r=1.): p(I+'impactMetal_light_00%d'%(int(f)%5),f,db,.9*r,x);p(I+'impactPlate_light_00%d'%(int(f)%5),f,db-6,.8*r,x)
def birn(f,db=-10.,x=0.,r=1.): p(I+'impactGlass_light_00%d'%(int(f*3)%5),f,db,1.3*r,x)
def bruell(f,db=-1.,r=.62,x=0.,l=30,n=2): p(G+'roar-%d'%n,f,db,r,x,cut=l,fade=.4);p(Y+'lowFrequency_explosion_000',f,db-6,1.,x,cut=l,fade=.4)
def knurr(f,db=-8.,r=.5,x=0.,l=16,n=3): p(G+'roar-%d'%n,f,db,r,x,cut=l,fade=.3)
def bums(f,db=0.,x=0.,r=1.): p(I+'impactPunch_heavy_00%d'%(int(f)%5),f,db-1,.8*r,x);p(G+'ground_slam-2',f,db-3,r,x);p(I+'impactSoft_heavy_001',f,db-2,.9*r,x)
def hieb(f,db=-1.,x=0.,r=1.): p(G+'whoosh-4',f,db,.8*r,x);p(Y+'thrusterFire_003',f,db-4,1.4*r,x,cut=12,fade=.3);p(Y+'laserLarge_002',f+1,db-12,.7*r,x)
def tatze(f,db=-6.,x=0.): p(I+'impactSoft_heavy_00%d'%(int(f)%5),f,db,.8,x);p(I+'footstep_concrete_00%d'%(int(f)%5),f,db-4,.55,x)
def tropf(f,db=-14.,x=0.): p(F+'drip-%d'%(1+int(f)%4),f,db,1.,x,cut=10,fade=.3)
def winz(f,db=-12.,r=1.9,x=0.,n=1): p(G+'cat-%d'%n,f,db,r,x,cut=9,fade=.2)
def tuch(f,db=-12.,x=0.,r=1.): p(Q+'cloth%d'%(1+int(f)%4),f,db,1.2*r,x)
def schwall(f,l=22,db=-7.,r=(.5,.9),x=0.): lauf(f,f+l,G+'wind-2',db,r,fi=.25,fo=.35,x=x);p(G+'ocean_wave-2',f,db-6,r[0]*1.2,x,cut=l+8,fade=.5)
def kichern(a,e,db=-12.,x=0.,r=2.5):
    f=a;i=0
    while f<e: p(G+'cat-%d'%(1+i%3),f,db-(i%4)*1.2,r+.28*((i*5)%4)/3.+.1*(i%2),x,cut=2.6,fade=.15);f+=3. if i%4<3 else 6.;i+=1
def tapp(f,db=-12.,x=0.,r=1.6): p(I+'impactSoft_medium_00%d'%(int(f)%5),f,db,r,x);p(G+'squish-2',f,db-8,1.9,x,cut=4)
def zittern(a,e,db=-18.,x=0.,r=1.5): [p(I+'impactPlank_medium_00%d'%(i%5),f,db+R.uniform(-2,2),r*R.uniform(.9,1.15),x,cut=2) for i,f in enumerate(ar(a,e,1.7))]
lauf(0,300,G+'crickets-1',-29,1.,fi=.1,fo=.4);lauf(200,1500,G+'wind-1',-25,.7,fi=.1,fo=.3);lauf(1500,1922,G+'crickets-1',-33,1.,fi=.3,fo=.2);lauf(1922,2170,G+'crickets-1',-28,1.,fi=.1,fo=.1);p(F+'owl-1',14,-17,1.,-.4)
# it comes up the river
schwall(18,70,-12,(.4,.6));lauf(10,92,G+'ocean_wave-1',-16,.5,fi=.2,fo=.2);p(F+'owl-2',60,-22,1.,.5)
for i,f in enumerate(ar(t(2,2),t(2,104),16.)): tatze(f,-5,-.1);stange(f+8,-24,-.1,1.6)
tuch(t(2,50),-13,-.1);hui(t(2,60),-15,1.4);an_(t(2,70),-1,.1);[winz(t(2,78),-14,2.4,0.,2),winz(t(2,84),-15,2.7,0.,1)];summ(t(2,72),t(2,104),-27)
tapp(t(3,2),-14);tuch(t(3,14),-13);winz(t(3,17),-17,1.9,0.,3);p(U+'drop_003',t(3,26),-8,1.3);winz(t(3,28),-10,1.5,0.,1);schwall(t(3,16),32,-11,(.5,.8),-.4)
schwall(t(4,0),56,-5,(.45,1.1));lauf(t(4,0),t(4,58),G+'ocean_wave-3',-11,(.5,.8),fi=.1,fo=.1);[aus_(t(4,k),-14+2.2*i,-.3,1.4-.1*i) for i,k in enumerate((14,28,38,46,52))]
tuch(t(5,22),-10);tuch(t(5,28),-13);p(G+'breath-2',t(5,30),-11,1.1,0,cut=12,fade=.4);schwall(t(5,20),44,-10,(.5,.7));p(G+'heartbeat-1',t(5,46),-8,1.1,0,cut=9,fade=.2)
# something's out there
[tatze(t(6,4)+i*8,-15+4*sin(i*.35),.8-1.6*i/10.) for i in range(10)] if 0 else None
[p(I+'impactSoft_heavy_00%d'%(i%5),t(6,4)+i*8,-13+3*(1-abs(i-5)/5.),.5,.8-1.6*i/9.) for i in range(10)];knurr(t(6,34),-8,.4,0.,26,4);p(F+'wolf_howl-1',t(6,2),-20,.7,.6,cut=50,fade=.5);zittern(t(6,20),t(6,82),-21);[p(G+'heartbeat-1',t(6,6)+i*16,-9,1.1,0,cut=9,fade=.2) for i in range(5)]
zittern(t(7,0),t(7,50),-13,0.,1.7);winz(t(7,24),-14,1.7,0.,2);tropf(t(7,20),-14);tropf(t(7,40),-16);[p(U+'tick_002',t(7,k),-13,.8) for k in(16,20,38)]
schwall(t(8,0),30,-3,(.4,1.3));p(Y+'forceField_003',t(8,4),-14,.5,0,cut=26,fade=.4);knurr(t(8,26),-4,.5,0.,14,3);bruell(t(8,36),0,.6,0.,26,2);p(F+'wolf_howl-2',t(8,36),-12,1.2,0,cut=24,fade=.4);lauf(t(8,56),t(8,72),G+'whoosh-4',-4,(.5,1.),fi=.2,fo=.02);bums(t(8,71),-4,0.,.7)
zittern(t(9,0),t(9,16),-16,-.2);tuch(t(9,17),-10,-.2);hui(t(9,22),-2,.8,-.1);p(G+'spring-2',t(9,22),-12,.6,-.1);bums(t(9,34),4,0.,.75);p(G+'squish-1',t(9,34),-4,.6);stange(t(9,35),-6,-.4);[stange(t(9,39)+i*3,-14-3*i,-.4,1.2) for i in range(3)];tapp(t(9,42),-8);p(G+'breath-3',t(9,50),-14,1.2,-.3,cut=12,fade=.4);p(Q+'creak1',t(9,48),-15,1.4,-.2,cut=10,fade=.3)
# away
for i,f in enumerate(ar(t(10,0),t(10,108),6.)): tatze(f,-5,.2);tatze(f+2,-9,.3)
for i,f in enumerate(ar(t(10,1),t(10,108),4.5)): p(I+'impactSoft_medium_00%d'%(i%5),f,-10,.6,-.5)
[p(G+'whoosh-4',t(10,k),-11,1.5,-.2) for k in(6,28,50,72,94)];[bruell(t(10,k),-6,.8,-.5,14,(2,5,1)[i]) for i,k in enumerate((8,44,82))];[aus_(t(10,10)+i*21,-10,-.4,1.) for i in range(5)];winz(t(10,20),-13,2.,.2,1);kichern(t(10,72),t(10,86),-15,.2);tuch(t(10,31),-12);tuch(t(10,74),-11)
tuch(t(11,2),-9);hui(t(11,6),-10,.9);hieb(t(11,14),2,-.2);an_(t(11,14),-6);p(Y+'thrusterFire_000',t(11,14),-6,1.2,-.3,cut=20,fade=.4)
hieb(t(12,2),-2,.2);p(Y+'laserLarge_002',t(12,10),-7,.6);bums(t(12,10),-1,0.,1.2);p(G+'hiss-1',t(12,10),-3,.8,0,cut=18,fade=.4);[p(U+'glass_001',t(12,16)+i*3,-15,1.2-.1*i) for i in range(3)];winz(t(12,20),-16,.8,0.,3) if 0 else None;schwall(t(12,28),24,-2,(.5,1.2));knurr(t(12,38),-5,.42,0.,16,3)
lauf(t(13,0),t(13,12),G+'whoosh-1',-3,(.5,.9),fi=.1,fo=.02);hui(t(13,7),-5,.9,.4);bums(t(13,12),6,-.2,.6);p(Y+'explosionCrunch_002',t(13,12),-3,.7,-.2);[p(I+'impactMining_00%d'%(i%5),t(13,14)+i*2.4,-8-i,1.,R.uniform(-.6,.3)) for i in range(6)];tatze(t(13,29),-5,.6);[p(G+'whoosh-4',t(13,14)+i*5,-13-i,1.8,-.1-.1*i) for i in range(5)];winz(t(13,16),-10,2.2,-.2,1)
# somebody's missing
[(tapp(t(14,k),d,-.1,1.3),p(G+'pop-1',t(14,k),d-4,1.4+.2*i,-.1)) for i,(k,d) in enumerate(((8,-3),(18,-7),(25,-10)))];[p(U+'pluck_001',t(14,28)+i*4,-19,1.8+.2*(i%2)) for i in range(5)];winz(t(14,40),-17,2.,0.,3);winz(t(14,62),-14,1.7,0.,1)
[tatze(t(15,2)+i*4,-5,-.4+.1*i) for i in range(4)];lauf(t(15,12),t(15,28),K+'card-slide-3',-3,(.8,.45),fi=.02,fo=.2);p(I+'impactSoft_heavy_001',t(15,24),-7,.7);stief(t(15,20),-9,.3);stange(t(15,22),-10,.3)
[(p(I+'impactSoft_medium_00%d'%(i%5),t(15,34)+i*7.5,-7,1.),tuch(t(15,34)+i*7.5,-13)) for i in range(3)];tuch(t(15,33),-15,.3);knurr(t(15,40),-15,.7,0.,8,1);bums(t(15,62),-3,0.,1.2);p(G+'breath-2',t(15,62),-6,.8,.2,cut=10,fade=.3);knurr(t(15,62),-4,1.1,0.,12,5)
schwall(t(16,4),60,-4,(.35,.9));lauf(t(16,8),t(17,38),Y+'lowFrequency_explosion_000' if 0 else G+'ocean_wave-4',-12,.4,fi=.2,fo=.3);knurr(t(16,44),-3,.36,0.,30,3);[p(G+'heartbeat-1',t(17,2)+i*14,-8,1.3,0,cut=9,fade=.2) for i in range(3)];winz(t(17,16),-13,2.1,0.,3)
knurr(t(18,0),-6,.5,0.,8,3);bruell(t(18,7),4,.48,0.,34,2);bruell(t(18,8),-2,.7,0.,30,5);lauf(t(18,6),t(19,20),G+'wind-2',-3,(1.5,.9),fi=.04,fo=.35);[tuch(t(19,1)+i*4,-14) for i in range(4)]
# an argument
winz(t(19,24),-14,2.,0.,3);p(G+'breath-1' if 0 else G+'breath-2',t(19,32),-10,2.,0,cut=11,fade=.2);bruell(t(19,44),-6,2.6,0.,10,2);winz(t(19,44),-4,1.4,0.,1);tapp(t(19,53),-7);p(U+'pluck_001',t(19,56),-14,1.2)
[p(U+'tick_002',t(20,k),-10,.6) for k in(8,14)];knurr(t(20,18),-11,.7,0.,14,4);p(Q+'creak1',t(20,18),-14,.7,0,cut=12,fade=.3);schwall(t(20,0),26,-14,(.6,.4))
for i,k in enumerate((10,42,74,104)): schwall(t(21,k-2),16,-7,(.7,1.3),.3);knurr(t(21,k+11),-7,(.9,.6,.5,.45)[i],.3,14,(1,3,4,2)[i])
[p(U+'click_001' if 0 else U+'tick_002',t(21,22)+i*1.6,-15,1.2+.2*(i%3),.4) for i in range(11)];p(G+'pop-1',t(21,24),-10,1.8,-.4);kichern(t(21,25),t(21,42),-11,-.4);kichern(t(21,56),t(21,74),-9,-.4);tapp(t(21,92),-8,-.4);kichern(t(21,86),t(22,30),-7,-.4,2.7)
lauf(t(22,12),t(22,40),G+'hiss-2',-7,(1.1,.5),fi=.05,fo=.4,x=.2);p(G+'squish-3',t(22,37),-10,.8,.2);p(G+'pop-2',t(22,38),-9,.7,.2);winz(t(22,46),-17,.9,.2,3);winz(t(22,54),-14,2.2,-.3,2)
for i,f in enumerate(ar(t(23,0),t(23,30),4.)): tatze(f,-3,-.4)
bruell(t(23,3),-5,.9,-.3,22,5);[p(G+'whoosh-4',t(23,k),-9,1.3,-.2) for k in(2,16)];lauf(t(23,30),t(23,46),K+'card-slide-3',-1,(.9,.45),fi=.02,fo=.2);quietsch(t(23,31),-17,1.3,0.,2,12);stange(t(23,40),-11,0.);p(U+'drop_003',t(23,46),-11,.9)
[(p(I+'impactSoft_medium_00%d'%(i%5),t(24,10)+i*7,-15,1.6,.1),p(G+'squish-2',t(24,10)+i*7,-19,1.5,.1)) for i in range(5)];winz(t(24,18),-19,.9,.2,3);winz(t(24,41),-12,1.2,.2,1);winz(t(24,47),-12,2.5,-.2,2)
p(G+'breath-2',t(25,12),-15,1.1,0,cut=14,fade=.4);tuch(t(25,27),-11);tuch(t(25,33),-14);an_(t(25,44),-5,.2,1.4);summ(t(25,0),t(28,80),-28)
# it learns
stange(t(26,2),-9,-.4,1.3);tuch(t(26,6),-11,-.4);p(U+'switch_003',t(26,14),-6,.6);p(Y+'forceField_000',t(26,14),-13,1.4,0,cut=16,fade=.4);[p(G+'wing_flap-%d'%(1+i%2),t(26,18)+i*15,-14,1.2,.2) for i in range(4)];winz(t(26,20),-14,1.2,.2,1);kichern(t(26,36),t(26,52),-16,0.)
schwall(t(27,2),22,-8,(.8,1.6),.2);p(G+'magic-2',t(27,8),-14,1.1,.2);[p(G+'wing_flap-%d'%(1+i%2),t(27,22)+i*12.5,-7-5*sin(pi*i/5.),.9,.5-.2*i) for i in range(6)];p(G+'bird-1',t(27,26),-13,.8,.5);p(G+'bird-2',t(27,60),-14,.8,-.3);kichern(t(27,30),t(27,46),-14,0.);[tapp(t(27,12)+i*12,-17) for i in range(6)]
schwall(t(28,2),20,-9,(.8,1.4),0.);tuch(t(28,6),-11,-.4);[(p(G+'spring-3',t(28,22)+i*17,-13,1.1+.1*i,-.1+.25*i),tapp(t(28,38)+i*17,-6,.1+.25*i,.9)) for i in range(4)];knurr(t(28,26),-14,.9,-.4,10,1);kichern(t(28,30),t(28,50),-15,-.1);[tapp(t(28,10)+i*10.5,-17,-.1) for i in range(8)]
# the best seats there are
lauf(t(29,0),t(29,132),G+'ocean_wave-1',-13,.7,fi=.1,fo=.2);p(F+'wolf_howl-1',t(29,24),-13,.42,-.2,cut=60,fade=.6);p(F+'wolf_howl-2',t(29,84),-15,.5,.3,cut=46,fade=.5);[an_(t(29,6)+i*6.5,-17+R.uniform(-3,2),R.uniform(-.8,.8),R.uniform(.9,1.4)) for i in range(18)];winz(t(29,54),-17,2.4,.2,2);p(F+'owl-3',t(29,112),-22,1.,.6)
winz(t(30,8),-17,2.2,.1,3);schwall(t(30,30),22,-13,(.5,.8));bruell(t(30,50),1,.65,0.,20,2);hui(t(30,56),-3,.8,.1);p(G+'spring-2',t(30,56),-12,.6);bums(t(30,66),4,-.2,.75);p(G+'squish-1',t(30,66),-4,.6,-.2);tapp(t(30,65),-9,.3);zittern(t(30,70),t(30,96),-17,-.2);kichern(t(30,70),t(30,110),-9,.3,2.6);winz(t(30,102),-12,.8,0.,1);hui(t(30,100),-14,.7)
m.musik(sys.argv[4],1.,((0,1),(364,0),(448,1),(498,0),(570,1),(634,1),(740,0),(950,1),(966,0),(1290,1),(1400,0),(1488,1),(1518,0),(1544,1),(1606,1),(1680,1),(2050,0),(2120,1),(N,1)),4.)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.10,.25);print('loudness',lu);print(lv)
