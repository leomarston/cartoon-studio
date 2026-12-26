"""python3 nacht_sound.py <folder with the sounds> <silent film> <film with sound> <nacht_music.wav>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=1840;m=start(sys.argv[1],N,14);ar=np.arange
def tuch(f,db=-12.,x=0.,r=1.): p(Q+'cloth%d'%(1+int(f)%4),f,db,1.2*r,x)
def aug(f,db=-14.,r=1.,x=0.): p(U+'drop_003',f,db,1.2*r,x)
def patsch(f,db=-14.,x=0.): p(G+'squish-%d'%(1+int(f)%5),f,db,1.5,x,cut=3.5);p(I+'footstep_grass_00%d'%(int(f)%5),f,db,1.2,x)
def huf(f,db=-13.,x=0.): p(I+'footstep_grass_00%d'%(int(f)%5),f,db,1.,x)
def murmel(f,db=-10.,r=1.,x=0.): p(F+'duck-%d'%(1+int(f)%3),f,db,r,x,cut=3.2,fade=.1)
def zirp(f,db=-14.,x=.4,r=2.2): [p(G+'crickets-1',f+i*3,db,r,x,cut=2.4,fade=.05) for i in range(3)]
def nacht(a,b,db=-31.): lauf(a,b,G+'crickets-3',db,.8,fi=.05,fo=.05);lauf(a,b,G+'wind-4',db-3,.6,fi=.05,fo=.05)
def kissen(f,db=-8.,x=0.): p(I+'impactSoft_medium_00%d'%(int(f)%5),f,db,1.1,x);tuch(f,db-1,x,.8)
nacht(0,96,-27);nacht(96,534,-36);nacht(534,822,-28);nacht(822,884,-37);nacht(1398,1562,-31);nacht(1562,1684,-40);nacht(1728,1836,-34);[p(G+'clock_tick-1',f,-24,1.,.2,cut=4) for f in list(ar(100,340,24.))+list(ar(1564,1690,24.))]
p(U+'switch_003',34,-6,.9,-.4);p(U+'click_002',34,-10,.8,-.4);[p(G+'breath-2',f,-19,.45,.3,cut=20,fade=.5) for f in(2,46)];[p(G+'breath-2',f,-19,.6,-.4,cut=16,fade=.5) for f in(98,)]
[zirp(f,-13+i*.4) for i,f in enumerate((128,162,199,222,248,270))];[aug(f,-13,r,-.3) for f,r in((138,1.1),(141,1.5),(200,1.2),(214,.9),(224,1.1),(250,1.3),(262,.9),(272,1.2))]
kissen(284,-6);tuch(290,-9);zirp(298,-14);kissen(312,-7);p(G+'squish-2',314,-10,1.4);zirp(326,-13);[p(G+'clock_tick-1',340+i*1.6,-10,1.2+.02*i,0,cut=2) for i in range(13)];kissen(362,-6);p(G+'squish-1',363,-8,1.1);zirp(376,-13);tuch(392,-6);kissen(394,-10);aug(404,-13,1.4);zirp(408,-13);[zirp(424+i*8,-12+i*.5) for i in range(6)];p(G+'squish-3',424,-10,1.);lauf(424,476,Q+'creak2',-23,(1.2,2.2),fi=.2,fo=.02)
zirp(478,-11);p(G+'spring-2',490,-4,1.);hui(490,-4,1.2);kissen(492,-3);p(Q+'creak1',493,-7,1.1,-.3,cut=10,fade=.3);hui(506,-2,1.,.1);hui(508,-2,.8,.3);tuch(507,-5);tuch(511,-6,.3);p(Q+'doorOpen_1',511,-1,1.,.6);p(I+'impactWood_heavy_001',513,-3,1.,.6);p(Q+'creak1',518,-11,.9,.6,cut=16,fade=.4)
# 7 to 9
for i,s in enumerate((0,9,18,27,36,45,78,87,96)): huf(534+s,-12,-.2+.03*i);patsch(536+s,-13,.03*i);tuch(534+s,-18)
[zirp(f,-12,.6) for f in(538,556,574,612,626)];[p(Q+'creak2',f,-17,1.2,-.1,cut=5) for f in(594,602)];p(G+'twig_snap-1',580,-7,1.1,.1);aug(590,-13,1.2);aug(640,-14,1.);hui(646,-14,1.4,.2)
lauf(700,716,G+'leaves-3',-15,1.,fi=.3,fo=.2,x=-.4);lauf(708,724,G+'leaves-3',-15,1.2,fi=.3,fo=.2,x=.4);aug(732,-12,1.3,-.3);aug(736,-12,1.,.3);hui(753,0,.8,-.3);lauf(753,760,G+'whoosh-3',-5,(.9,1.9),fi=.1,fo=.02);p(I+'impactGlass_heavy_002',760,1,1.1);p(I+'impactGlass_medium_001',760,-2,.8);plumps(760,-2);p(I+'impactGlass_light_003',764,-9,1.3);aug(776,-12,1.1);aug(794,-14,1.3,-.3);aug(796,-14,1.,.3);[tuch(f,-18,.4) for f in(802,810)];murmel(808,-15,.75,-.3)
# 10, 11
p(G+'breath-2',848,-14,.6,0,cut=20,fade=.5);tuch(826,-13);p(G+'spring-4',880,-3,.7);p(I+'impactWood_heavy_002',881,-1,.9);p(Q+'creak1',884,-5,1.,0,cut=12,fade=.3);[p(I+'impactWood_medium_00%d'%(i%5),880+f,-7+-i,1.) for i,f in enumerate((6,12,18))];kissen(882,-3);murmel(881,-4,.8);aug(896,-12,1.1);p(Q+'doorOpen_1',916,-3,1.5,-.2);[p(I+'impactWood_light_00%d'%i,918+i,-6,1.,-.2+.2*i) for i in(0,1)];aug(930,-10,1.4);murmel(947,-6,.75);murmel(949,-7,1.1)
# the band: what one hears besides the notes
for a,e,db in((976,1072,-13),(1156,1324,-12)): [(p(I+'footstep_grass_00%d'%(i%5),f,db,.9,R.uniform(-.5,.5)),i%2 and p(F+'tambourine-1',f,db-6,1.3,.4,cut=3),R.random()<.3 and murmel(f+R.uniform(0,6),db-1,R.uniform(1.6,2.6),R.uniform(-.7,.7))) for i,f in enumerate(ar(a,e,12.))]
[huf(1073+i*3.4,-8,-.5+.12*i) for i in range(3)];patsch(1080,-7,-.1);[murmel(1086+i*3.1,-5,(.72,.8,.66,.85,.7)[i%5],-.2) for i in range(7)];aug(1108,-10,1.2);[p(I+'footstep_grass_00%d'%(i%5),1120+i*12,-5,1.,.1) for i in range(3)];[p(I+'footstep_wood_001',1138+i*12,-9,1.2,-.3) for i in range(2)];[hui(f,-14,1.4,R.uniform(-.3,.3)) for f in ar(1156,1216,12.)];[hui(f,-15,1.3,-.4) for f in ar(1252,1324,12.)]
# 15, 16
p(G+'breath-2',1328,-9,.4,0,cut=18,fade=.4);p(G+'pop-3',1350,-2,.8);p(U+'drop_003',1356,-9,.6);aug(1364,-9,.55);aug(1368,-8,.5);murmel(1369,-6,.42);tuch(1368,-12,0,.5);hui(1377,-9,.6)
for f in(1398,1408,1418): hui(f-5,-3,.8);p(G+'ground_slam-1',f,3,.9);p(I+'impactWood_heavy_00%d'%(int(f)%5),f,2,.8);p(Y+'lowFrequency_explosion_000',f,-6,1.,0,cut=12,fade=.4);[p(I+'impactWood_light_00%d'%i,f+2+i*1.5,-12,1.1,.3) for i in range(3)]
hui(1421,-6,1.4);p(I+'impactBell_heavy_002',1400,-19,.8,.4,cut=20,fade=.5);lauf(1438,1450,G+'wind-3',-10,(.5,.8),fi=.3,fo=.3);[aug(f,-14,r,x) for f,r,x in((1442,1.2,-.4),(1444,1.,-.3),(1446,1.5,.2),(1448,.8,.5))];lauf(1456,1474,G+'hiss-1',-13,.7,fi=.3,fo=.5);murmel(1478,-7,.4);lauf(1490,1500,G+'wind-3',-13,(.8,.5),fi=.2,fo=.4)
# 17
[(p(U+'switch_003',1514+i*5,-9,1.5+.05*i,-.6+.2*i),p(U+'click_001',1514+i*5,-12,1.6,-.6+.2*i)) for i in range(7)];[p(I+'footstep_grass_00%d'%(i%5),1520+i*3.3,-14,1.3,-.2+.06*i) for i in range(12)];lauf(1520,1556,G+'wing_flap-1',-17,1.6,fi=.1,fo=.4);plumps(1532,-13,.2,1.5);plumps(1542,-14,.1,1.6);aug(1540,-14,1.,-.4);murmel(1546,-16,.8,-.5)
# 18, 19
aug(1578,-13,1.1);aug(1594,-14,.9);aug(1618,-13,1.2);aug(1630,-14,1.);aug(1660,-15,1.1);aug(1664,-14,1.4,.3);p(U+'click_001',1672,-16,1.6,.4);[zirp(f,-19,.3,1.7) for f in(1684,1704,1724)];aug(1696,-10,.8,-.3);p(G+'breath-2',1698,-12,.6,-.3,cut=22,fade=.5);p(G+'breath-2',1708,-15,.45,-.4,cut=20,fade=.5)
[zirp(f,-16,-.6,1.7) for f in(1730,1750,1770)];aug(1752,-8,.5);murmel(1765,-9,.38);p(G+'breath-2',1776,-7,.4,0,cut=14,fade=.4);hui(1789,-5,.6);p(I+'impactSoft_heavy_002',1793,-1,.8);tuch(1793,-5,0,.6);[p(G+'crickets-1',f+i*3,-26,1.7,-.6,cut=2.4,fade=.05) for f in(1806,1818) for i in range(3)]
m.musik(sys.argv[4],1.,((0,0),(490,1),(534,0),(880,1),(1072,0),(1156,1),(1324,0),(1384,1),(1398,0),(N,0)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.10,.25);print('loudness',lu);print(lv)
