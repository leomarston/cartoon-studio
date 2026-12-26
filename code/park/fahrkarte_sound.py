"""python3 fahrkarte_sound.py <folder with the sounds> <silent film> <film with sound> <fahrkarte_music.wav>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1780;m=start(sys.argv[1],N,15);ar=np.arange
def tuch(f,db=-12.,x=0.,r=1.): p(Q+'cloth%d'%(1+int(f)%4),f,db,1.2*r,x)
def aug(f,db=-14.,r=1.,x=0.): p(U+'drop_003',f,db,1.2*r,x)
def patsch(f,db=-13.,x=0.): p(G+'squish-%d'%(1+int(f)%5),f,db,1.5,x,cut=3.5);p(I+'footstep_carpet_00%d'%(int(f)%5),f,db,1.2,x)
def huf(f,db=-12.,x=0.): p(I+'footstep_wood_00%d'%(int(f)%5),f,db,1.2,x)
def bein(f,db=-13.,x=0.,r=1.): p(I+'footstep_concrete_00%d'%(int(f)%5),f,db,.8*r,x);p(U+'click_005',f,db-8,.8*r,x)
def tapp(f,db=-19.,x=0.): p(U+'tick_00%d'%(1,2,4)[int(f)%3],f,db,1.5,x);p(I+'footstep_concrete_00%d'%(int(f)%5),f,db-3,1.9,x)
def zack(f,db=0.,x=0.,r=1.): p(I+'impactPlate_heavy_00%d'%(int(f)%5),f,db-3,1.1*r,x);p(I+'impactMetal_medium_00%d'%(int(f)%5),f,db-3,1.2*r,x);p(G+'lever-1',f,db-1,1.2*r,x);p(I+'impactWood_medium_00%d'%(int(f)%5),f,db-5,.9*r,x)
def murmel(f,db=-10.,r=1.,x=0.): p(F+'duck-%d'%(1+int(f)%3),f,db,r,x,cut=3.2,fade=.1)
def tuer_(f,db=-6.,x=0.,auf=1): p(Q+('doorOpen_1' if auf else 'doorClose_%d'%(1+int(f)%4)),f,db,1.2,x);p(I+'impactWood_medium_00%d'%(int(f)%5),f,db-(8 if auf else 2),1.1,x)
def lauf_(a,b,wer='lks',db=-9.,x0=0.,x1=0.):
    for i,f in enumerate(ar(a,b,2.)): x=x0+(x1-x0)*(f-a)/max(1,b-a);'l' in wer and huf(f,db,x);'k' in wer and i%2==0 and patsch(f,db-1,x);'s' in wer and bein(f+.5,db,x)
    'k' in wer and murmel(a+2,db-1,.75,x0);'l' in wer and murmel(a+4,db-2,1.5,x0)
def zug(a,b,db=-20.): lauf(a,b,F+'traffic-2',db,.8,fi=.06,fo=.06);lauf(a,b,F+'generator-1',db-5,.7,fi=.06,fo=.06);[(p(I+'impactPlate_medium_00%d'%(i%5),f,db+3,.62),p(I+'impactPlate_medium_00%d'%((i+2)%5),f+4,db+1,.66)) for i,f in enumerate(ar(a+2,b-4,24.))]
lauf(0,58,F+'traffic-2',-5,(1.1,1.4),fi=.15,fo=.05);lauf(0,58,F+'generator-1',-8,1.,fi=.1,fo=.05);[p(I+'impactPlate_heavy_00%d'%(i%5),f,-9,.8,-.3+.02*i) for i,f in enumerate(ar(3,58,5.))];p(G+'steam_whistle-1',6,-6,1.05,.2,cut=20,fade=.3);zug(58,466);zug(518,768);zug(768,1000,-23);zug(1138,1390);zug(1482,1664);lauf(1664,1768,F+'traffic-2',-7,1.2,fi=.05,fo=.15);[p(I+'impactPlate_heavy_00%d'%(i%5),f,-11,.8) for i,f in enumerate(ar(1666,1764,6.))]
# 2, 3
[patsch(60+i*14,-20,.3) for i in range(5)];tuer_(120,-5,-.6);bein(129,-8,-.5);bein(135,-7,-.5);p(Q+'creak2',134,-15,1.2,-.5,cut=6);hui(138,-11,1.1,-.5);[aug(150+i,-13,r,-.4+.2*i) for i,r in enumerate((.8,1.1,1.3,1.6,1.2))]
for i,f in enumerate((184,204,224)): zack(f,1,.1,1.+.05*i);p(G+'pop-1',f+4,-12,2.,.1);hui(f-6,-14,1.3)
# 4
for f in(242,276,310): zack(f,-9,-.7)
tuch(248,-13,-.1);p(G+'pop-1',251,-10,1.3,-.1);p(G+'paper-1',264,-9,1.4,.1,cut=8);[tuch(f,-10,.3) for f in(270,274,278,282)];hui(288,-11,1.2,.3);murmel(290,-10,1.1,.3);aug(296,-10,1.4,-.1);aug(308,-12,1.);aug(311,-13,.8);[p(F+'drip-1',f,-14,1.4,R.uniform(-.2,.4),cut=6) for f in(298,307,316,325)]
# 5, 6
[bein(f,-8,-.6+.03*(f-334)) for f in(336,343,350)];p(Q+'creak2',353,-15,.9,-.2,cut=7);zack(364,0,-.1);p(G+'paper-1',360,-12,1.4,-.1,cut=6);p(G+'pop-1',368,-12,2.);p(Q+'creak2',373,-15,1.1,-.2,cut=6);aug(384,-13,.9);tuch(391,-12,-.1);hui(397,-9,1.2,.1);p(I+'impactSoft_medium_001',401,-9,1.4,.3);tuch(401,-12,.3);[bein(420+i*8,-8,0+.15*i) for i in range(4)];murmel(434,-15,.7,-.1);hui(446,-3,1.3,.5);p(G+'whip-1',446,-10,.9,.5,cut=6);aug(448,-8,1.6,.2);[p(F+'drip-1',f,-12,1.4,.2,cut=6) for f in(452,460)]
lauf(468,480,Q+'creak2',-15,(1.2,.7),fi=.1,fo=.1);[p(G+'heartbeat-1',f,-6,1.1,0,cut=8,fade=.1) for f in(492,502)];[p(F+'drip-1',f,-12,1.3,.3,cut=6) for f in(494,503)];p(U+'click_003',508,-2,.8);p(G+'pop-1',508,-7,.8);p(U+'click_001',511,-8,1.2)
# 7
aug(518,-6,1.8);hui(522,0,1.,.3);hui(524,-1,.8,.5);lauf_(523,532,'lk',-7,.2,.9);p(G+'pop-3',523,-3,.9,.2);lauf_(530,542,'s',-6,.2,1.);hui(530,-2,1.2,.4);tuch(533,-6,.3);plumps(536,-8,.3,1.4);p(I+'impactSoft_medium_002',535,-10,1.5,.5);tuer_(556,-9,-.6);[tapp(562+i*4,-15,-.7+.03*i) for i in range(9)];p(G+'paper-1',597,-13,1.6,-.4,cut=6);p(U+'click_003',604,-5,1.8,-.4);p(I+'impactPlate_light_001',604,-8,2.4,-.4)
# 8
lauf_(632,646,'lk',-6,-.8,.9);hui(634,-3,1.);p(G+'spring-2',639,-9,1.2);[p(I+'impactGlass_light_00%d'%(i%5),639+i*2.2,-9+R.uniform(-3,1),R.uniform(1.1,1.7),-.1) for i in range(19)];lauf_(650,664,'s',-5,-.8,.9);hui(651,-3,1.1);murmel(642,-9,.9,0);murmel(658,-9,1.);[p(I+'impactGlass_light_00%d'%(i%5),680+i*4,-15-i*2,1.3,-.1) for i in range(4)];p(G+'breath-2',693,-11,.8,0,cut=16,fade=.4);[tapp(700+i*4,-15,-.8+.05*i) for i in range(8)];aug(725,-13,1.1);p(U+'click_003',731,-8,1.8,-.3);hui(733,-10,1.);[p(I+'impactGlass_heavy_00%d'%(i%5),740+i*1.2,-2-i*.7,1.+.06*i,-.1) for i in range(8)];p(I+'impactGlass_medium_002',740,0,.9,-.1);[p(I+'impactGlass_light_00%d'%(i%5),750+i*2.6,-12-i,1.5,-.1) for i in range(5)]
# 9: every door by itself
X=lambda i: max(-1.,min(1.,(i-2)*.42))
for a,d,i,j,w in [(0,9,-1,1,'b'),(9,10,-1,1,'s'),(26,9,0,3,'b'),(37,10,2,4,'s'),(50,9,4,1,'k'),(53,9,3,0,'l'),(64,10,4,2,'s'),(78,9,1,4,'l'),(82,9,0,3,'k'),(90,10,3,0,'s'),(103,9,3,0,'b'),(103,9,0,3,'s')]:
    f=768+a;i>=0 and tuer_(f-1,-6,X(i));lauf_(f,f+d,{'b':'lk'}.get(w,w),-8,X(i),X(j));hui(f+1,-9,1.1,X(i));tuer_(f+d+2,-3,X(j),0)
[tuer_(894,-5,X(i)) for i in range(5)];[aug(902+k*8+i*.7,-12,(.8,1.1,1.4,.7,1.2)[i],X(i)) for k in(0,1) for i in range(5)];[tuer_(924+i*.4,-2,X(i),0) for i in range(5)];p(Q+'creak1',934,-9,1.,X(1),cut=10,fade=.3);p(Q+'creak1',942,-10,1.2,X(0),cut=10,fade=.3);[(tuch(936+i*8,-15,X(1)),bein(938+i*8,-15,X(0))) for i in range(5)];aug(971,-6,1.7);aug(972,-8,1.1);hui(975,0,1.,.3);lauf_(976,984,'lk',-6,.2,.9);lauf_(984,998,'s',-5,0.,1.);hui(985,-2,1.2,.3)
# 10: under water
p(G+'splash-1',1000,-4,.9);lauf(1000,1138,G+'bubbles-1',-15,.7,fi=.05,fo=.05);[p(G+'bubbles-%d'%(1+i%5),1004+i*9,-9,R.uniform(.7,1.2),R.uniform(-.7,.7),cut=8,fade=.3) for i in range(14)];[p(G+'swim-1',1008+i*28,-10,.8,-.4+.2*i,cut=22,fade=.3) for i in range(4)];[p(G+'swim-1',1022+i*28,-12,1.1,-.2+.2*i,cut=20,fade=.3) for i in range(4)];[p(I+'footstep_snow_00%d'%(i%5),1054+i*12,-9,.6,-.8+.1*i) for i in range(7)];[p(G+'paper-1',f,-20,.8,x,cut=8) for f,x in((1040,-.3),(1088,.2))]
# 11
tuer_(1140,-3,-.6);lauf_(1142,1149,'lk',-6,-.5,-.1);p(I+'impactWood_heavy_003',1148,2,.9,-.4);tuer_(1148,0,-.4,0);p(G+'breath-2',1172,-8,.8,0,cut=16,fade=.4);murmel(1172,-14,.7);[(zack(1190+i*5,-1+i*.15,-.4,.92+.02*i),p(G+'wood_chop-1',1190+i*5,-7,1.4,-.4,cut=5)) for i in range(12)];aug(1191,-6,1.7,.1);lauf_(1192,1206,'lk',-10,0.,.5);p(Q+'creak1',1258,-5,.8,-.4,cut=10,fade=.2);p(I+'impactWood_heavy_001',1270,0,.8,-.3);p(I+'impactWood_medium_002',1275,-8,1.,-.3);hui(1270,-5,1.2,-.3);murmel(1284,-7,.45,-.2)
# 12 to 14
[bein(f,-7,-.4+.02*(f-1294)) for f in(1295,1302)];p(G+'paper-1',1312,-10,1.4,0,cut=8);[p(Q+'creak2',f,-14,1.,-.2,cut=4) for f in(1330,1334,1338)];hui(1342,-10,1.2);murmel(1344,-6,.45,-.2);lauf(1352,1361,Q+'creak2',-10,(.7,1.4),fi=.1,fo=.02);zack(1362,-1,0.);aug(1366,-9,1.4,.4);p(U+'click_003',1373,-4,1.8,-.4);p(U+'click_003',1377,-4,1.8,-.4);aug(1378,-7,.9,-.2)
[(p(U+'tick_002',1398+i*16,-6,1.3),p(I+'footstep_concrete_002',1398+i*16,-10,1.9)) for i in range(3)];murmel(1412,-8,2.6);murmel(1416,-8,2.8);aug(1437,-6,.7);[p(F+'drip-1',f,-10,1.2,x,cut=6) for f,x in((1444,-.5),(1453,.4),(1463,-.4),(1472,.5))];[aug(f,-9,r) for f,r in((1452,.9),(1462,1.1),(1472,.8))];p(G+'heartbeat-1',1440,-9,1.,0,cut=12,fade=.2);[tuch(f,-8,-.2) for f in(1484,1488,1492,1496)];p(G+'pop-1',1500,-5,1.,-.2);p(G+'pop-1',1501,-6,1.2,-.1);murmel(1503,-9,.55,-.2);aug(1511,-12,1.);aug(1522,-12,1.3,.3);aug(1523,-13,.9,.3)
# 15, 16
[tapp(1539+i*4,-12,-.7+.05*i) for i in range(8)];murmel(1574,-13,2.7);hui(1582,-8,1.7);p(I+'impactPlate_light_002',1591,-7,1.8,.1);p(U+'glass_001',1591,-12,1.4,.1);lauf(1604,1626,Q+'creak2',-19,(2.,1.3),fi=.1,fo=.05,x=.1);p(I+'impactSoft_medium_001',1626,-12,1.7,.1);[tapp(1603+i*4,-12,.1+.08*i) for i in range(8)];aug(1636,-8,1.8,.5);murmel(1639,-7,2.7,.5);aug(1644,-9,1.);hui(1649,0,1.,.2);p(G+'pop-3',1650,-3,.9);hui(1651,-1,.8,.4);lauf_(1650,1660,'lks',-6,.1,1.)
p(G+'steam_whistle-1',1668,-6,1.05,.2,cut=20,fade=.3);[(murmel(1676+i*7,-13,(.75,1.5,.5)[i%3],-.6+.1*i)) for i in range(12)];[p(I+'footstep_wood_00%d'%(i%5),1672+i*2.2,-17,1.1,-.8+.04*i) for i in range(38)]
m.musik(sys.argv[4],1.,((0,1),(58,0),(523,1),(562,0),(622,1),(676,0),(768,1),(926,0),(976,1),(1000,0),(1138,1),(1152,0),(1190,1),(1294,0),(1664,1),(N,1)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.10,.25);print('loudness',lu);print(lv)
