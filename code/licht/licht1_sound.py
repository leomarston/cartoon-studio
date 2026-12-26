"""python3 licht1_sound.py <folder with the sounds> <silent film> <film with sound> <licht1_music.wav>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1928;m=start(sys.argv[1],N,17);ar=np.arange;K='casino-audio/'
C=dict(zip(['s%d'%i for i in range(1,35)],(0,100,130,156,202,294,328,372,418,458,488,524,548,582,604,652,764,798,884,956,994,1090,1124,1208,1288,1342,1378,1436,1516,1586,1624,1696,1768,1860)));t=lambda s,f=0:C['s%d'%s]+f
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
lauf(0,884,G+'wind-1',-24,.8,fi=.2,fo=.2);lauf(0,100,G+'crickets-1',-28,1.,fi=.2,fo=.3);lauf(156,294,G+'crickets-1',-32,1.,fi=.2,fo=.2);lauf(1696,1912,G+'crickets-1',-28,1.,fi=.2,fo=.4);p(F+'owl-1',8,-18,1.,.4)
# they go out
summ(0,26,-22);[aus_(26+i*8,-10+1.2*i,-.1-.09*i,1.3-.07*i) for i in range(7)];knurr(84,-14,.6,-.1,14)
# she's here
hui(100,-3,.9);bums(108,0);stief(108,-1);stange(108,-2);p(G+'splash-1',109,-14,1.2);tuch(110,-6);[p(I+'impactPlate_light_001',112+i*5,-14-3*i,1.4) for i in range(2)];tuch(132,-10);an_(138,0,0.,.8);summ(138,296,-26);tuch(160,-13);tuch(182,-14);[tuch(168+i*13,-18) for i in range(3)]
tuch(t(5,16),-10,-.1);hui(t(5,18),-12,1.2);stange(t(5,32),-7,.1);an_(t(5,34),-2,.1);summ(t(5,36),t(7,26),-22);tuch(t(5,47),-12,-.1);knurr(t(5,62),-8,.42,.3,24,4);[p(U+'glass_001',t(5,64+3*i),-14,.7) for i in range(2)];p(I+'impactSoft_heavy_001',t(5,72),-10,.6,.3)
aug_=lambda f,db,r: p(U+'drop_003',f,db,r);aug_(t(6,14),-6,.9);knurr(t(6,6),-10,.4,.3,22,4);[p(G+'heartbeat-1',t(6,12)+i*10,-6,1.2,0,cut=9,fade=.2) for i in range(2)]
knurr(t(7,0),-6,.5,0,16,3);lauf(t(7,8),t(7,26),G+'wind-2',-10,(.6,1.4),fi=.2,fo=.02);bums(t(7,26),2,0.,.8);p(I+'impactGlass_heavy_002',t(7,26),0,.9);p(I+'impactMetal_heavy_002',t(7,26),-2,.7);aus_(t(7,26),-4);p(G+'squish-3',t(7,32),-10,.6);p(G+'squish-2',t(7,38),-12,.5)
p(Y+'forceField_003',t(8,8),-6,.7,.2,cut=20,fade=.4);[birn(t(8,10)+i*3,-14,.2,.8) for i in range(4)];tatze(t(8,16),-6,.2);stief(t(8,26),-7,-.3);stief(t(8,29),-9,-.3);stange(t(8,27),-10,-.2,1.3);hui(t(8,27),-8,1.3,-.3)
bruell(t(9,4),2,.55,0.,44,2);bruell(t(9,6),-4,.8,0.,36,5);lauf(t(9,6),t(10,30),G+'wind-2',-6,(1.4,1.),fi=.05,fo=.3);[tuch(t(10,2)+i*4,-8) for i in range(6)];stief(t(10,16),-12)
# they don't agree
tuch(t(11,1),-8,-.3);hui(t(11,4),-9,.8,-.4);hieb(t(11,12),1,-.1);bums(t(11,16),1,.2);p(G+'electric-1',t(11,16),-7,1.1,.2,cut=16,fade=.3);knurr(t(11,17),-3,.8,.3,16,1);[birn(t(11,17)+i*2,-11,.2) for i in range(5)];hui(t(12,2),-3,.6);bruell(t(12,2),-5,.7,0.,18,5);lauf(t(12,2),t(12,20),G+'whoosh-4',-4,(.4,1.),fi=.2,fo=.02)
hui(t(13,0),0,1.2,-.4);bums(t(13,6),4,-.3,.7);p(Y+'explosionCrunch_002',t(13,6),-4,.8,-.3);[p(I+'impactMining_00%d'%(i%5),t(13,8)+i*2.4,-7-i,1.,R.uniform(-.6,.3)) for i in range(6)];lauf(t(13,0),t(13,22),I+'impactPlate_light_001',-30,1.,x=.2);p(Q+'creak1',t(13,4),-14,2.,.1,cut=10,fade=.3);tuch(t(13,14),-9,.3)
hui(t(14,1),-3,.6,-.2);bums(t(14,8),3,.1);p(I+'impactPunch_heavy_002',t(14,8),2,.9,.1);stange(t(14,8),-3,.2);hui(t(14,9),0,1.1,.5);[p(G+'whoosh-4',t(14,12)+i*5,-10,1.4,.6) for i in range(2)]
hui(t(15,0),-4,1.3,-.5);bums(t(15,6),-2,-.2,1.1);lauf(t(15,6),t(15,22),K+'card-slide-3',-4,(1.,.5),fi=.02,fo=.2,x=0.);stief(t(15,20),-6,.2);stange(t(15,34),1,-.2);p(I+'impactMetal_medium_002',t(15,34),-6,.8,-.2);knurr(t(15,36),-13,.6,.6,12);tuch(t(15,30),-9)
# after it
for i,f in enumerate(ar(t(16,0),t(16,112),4.)): tatze(f,-6,.3)
for i,f in enumerate(ar(t(16,2),t(16,112),6.)): stief(f,-10,-.4)
for i in range(5):
    f=t(16,0)+(900+i*560-300-1000)/30.
    if t(16,2)<f<t(16,108): aus_(f,-3,.4,.9);p(I+'impactGlass_medium_00%d'%(i%5),f,-5,1.,.4);p(G+'squish-2',f+3,-9,.6,.4)
summ(t(16,0),t(16,112),-24);[hui(t(16,k),-8,1.5,-.2) for k in(8,34,56,78,100)];[knurr(t(16,20)+i*36,-9,.62,.4,14,1+i) for i in range(3)];lauf(t(16,0),t(16,112),G+'whoosh-1',-20,1.1,fi=.1,fo=.05)
hui(t(17,2),-6,.8);hieb(t(17,8),-2);stange(t(17,16),0,0.);an_(t(17,16),-2);lauf(t(17,16),t(18,84),Y+'thrusterFire_000',-9,(.9,1.4),fi=.02,fo=.02);lauf(t(17,16),t(18,60),G+'campfire-1',-16,1.3,fi=.02,fo=.1)
for i,f in enumerate(ar(t(18,0),t(18,82),6.)): tatze(f,-14+f*0+(f-t(18))*.15,0.)
[aus_(t(18,k),-12+k*.08,-.4,.9) for k in(8,24,42,58)];bruell(t(18,40),-7,.7,0.,30,5);bruell(t(18,64),1,.55,0.,24,2);bums(t(18,84),0,0.,.6)
# down there
hui(t(19,2),-2,.7,.3);bums(t(19,14),0,0.,.7);p(I+'impactMetal_heavy_001',t(19,14),-1,.5);[p(I+'impactMetal_medium_00%d'%(i%5),t(19,16)+i*3,-9-2*i,.6) for i in range(4)];p(G+'splash-1',t(19,16),-6,.7);lauf(t(19,0),t(19,72),G+'water_flow-1',-22,.9,fi=.1,fo=.05);knurr(t(19,28),-15,.45,0.,20,4);stief(t(19,34),-10,.3);[p(U+'glitch_00%d'%(1+i%4),t(19,40)+i*8,-19,1.2,.3) for i in range(4)];lauf(t(19,34),t(20,38),G+'electric-1',-26,1.5,fi=.1,fo=.1);p(G+'breath-2',t(20,14),-10,.9,0,cut=14,fade=.4);tuch(t(20,26),-13);p(G+'heartbeat-1',t(20,4),-7,1.1,0,cut=10,fade=.2)
lauf(t(21,0),t(22,34),G+'water_flow-2',-24,.8,fi=.1,fo=.1);[(p(G+'splash-2',f,-13,1.4+.1*(i%3),0,cut=10,fade=.3),stief(f,-15)) for i,f in enumerate(ar(t(21,2),t(21,94),8.))];[tropf(f,-9,x) for f,x in((t(21,10),.6),(t(21,34),-.5),(t(21,52),.3),(t(21,78),-.7))];[knurr(t(21,k),-17,r,x,8,4) for k,r,x in((31,.9,-.6),(37,1.,.7),(51,1.1,-.4),(61,1.,.5))];lauf(t(22,0),t(22,20),K+'chips-handle-1',-22,1.6,fi=.05,fo=.05);[birn(t(22,2)+i*4,-15,.3-.05*i,1.) for i in range(5)];birn(t(22,22),-4,0.);p(U+'glass_001',t(22,22),-9,1.2)
# who it was for
[knurr(t(23,4)+i*28,-17,.34,-.1,24,4) for i in range(3)];summ(t(23,0),t(24,0),-24,.8);[winz(t(23,30)+i*26,-19,1.8,.4,1+i) for i in range(2)];[winz(t(24,2)+i*9,-10,1.7-.06*i,0.,1+i%3) for i in range(2)];tuch(t(24,24),-12,.4);knurr(t(24,24),-15,.4,.4,16,4);birn(t(24,38),-6,.2);an_(t(24,40),-8,.2,1.5);winz(t(24,50),-8,2.3,0.,2);p(G+'pop-1',t(24,54),-13,2.)
tuch(t(25,2),-13);aug_(t(25,16),-10,1.1);p(G+'breath-2',t(25,30),-13,1.,0,cut=14,fade=.4);tuch(t(25,32),-11);stange(t(25,46),-12)
aug_(t(26,2),-8,.7);bruell(t(26,8),2,.55,.1,28,2);bruell(t(26,10),-5,.8,.1,22,5);stief(t(26,12),-6,-.4);hui(t(26,11),-6,1.2,-.4)
[aus_(t(27,6)+i*4.6,-9-i*.6,R.uniform(-.5,.4),1.6-.08*i) for i in range(9)];knurr(t(27,18),-11,.45,.1,14);[winz(t(27,34)+i*10,-10,1.7,.4,1+i) for i in range(2)];knurr(t(27,40),-15,.38,.1,20,4)
stief(t(28,9),-12,-.3);tuch(t(28,10),-9,-.3);[p(U+'switch_001' if 0 else U+'tick_002',t(28,24)+i*2,-11,.8+.1*i,-.2) for i in range(3)];stange(t(28,30),-9,-.3,1.3);tuch(t(28,48),-12,-.1);winz(t(28,52),-12,2.,.1,3);knurr(t(28,54),-18,.5,.4,12,4);summ(t(28,0),t(30,0),-27)
tuch(t(29,4),-13);stange(t(29,15),-14,0.,1.5);winz(t(29,18),-9,2.2,0.,2);[p(G+'cat-3',t(29,42)+i*14,-19,1.2,0,cut=12,fade=.3) for i in range(2)];p(G+'breath-2',t(29,44),-15,1.5,0,cut=14,fade=.4)
knurr(t(30,2),-15,.4,0.,14,4);aug_(t(30,6),-11,.8);lauf(t(30,22),t(30,37),G+'bubbles-1',-10,(.6,1.2),fi=.2,fo=.02);[birn(t(30,24)+i*2.4,-10,0.,.8) for i in range(6)]
p(G+'pop-3',t(31,4),0,.6,.3);p(G+'squish-1',t(31,4),-5,.6,.3);p(G+'splash-2',t(31,5),-12,.7,.3);[birn(t(31,14)+i*1.1,-9+R.uniform(-3,2),R.uniform(-.7,.1),R.uniform(.8,1.3)) for i in range(34)];lauf(t(31,8),t(31,48),K+'chips-handle-2',-13,1.2,fi=.1,fo=.2,x=-.3);p(G+'pop-1',t(31,49),-4,.9,-.3);[birn(t(31,50)+i*2,-9,-.3) for i in range(4)];knurr(t(31,54),-15,.5,.3,12,4)
# and on again
[an_(t(32,6)+i*4.4,-13+R.uniform(-3,2),R.uniform(-.8,.8),R.uniform(.9,1.4)) for i in range(13)];[p(Q+'creak2',t(33,4)+i*9,-13,1.7,0.,cut=4) for i in range(3)];an_(t(33,34),-1,0.);summ(t(33,36),t(34,52),-26);knurr(t(33,54),-14,.45,.2,16,4);winz(t(33,62),-13,2.2,-.4,2);tuch(t(33,42),-13)
hui(t(34,6),-6,1.,.4);tuch(t(34,8),-9,-.4);bums(t(34,14),2,0.,.9);p(G+'thunder-1',t(34,14),-16,1.2,0,cut=24,fade=.6)
m.musik(sys.argv[4],1.,((0,1),(26,0),(76,1),(100,0),(488,1),(588,0),(652,1),(760,0),(798,1),(880,0),(1124,1),(1206,0),(1436,1),(1584,0),(1696,1),(N,1)),4.)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.10,.25);print('loudness',lu);print(lv)
