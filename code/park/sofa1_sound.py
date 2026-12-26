"""python3 sofa1_sound.py <folder with the sounds> <silent film> <film with sound> <sofa1_music.wav>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=760;m=start(sys.argv[1],N,11)
def tuch(f,db=-12.,x=0.,r=1.): p(Q+'cloth%d'%(1+int(f)%4),f,db,1.2*r,x)
def pop_(f,db=-6.,r=1.,x=0.): p(G+'pop-1',f,db,1.3*r,x);p(U+'drop_003',f,db-5,1.2*r,x)
def schmatz(f,db=-14.,x=.2): p(G+'squish-%d'%(1+int(f)%5),f,db,1.4,x,cut=4)
def klingel(a,b,db=-8.,x=-.3,r=1.): lauf(a,b,G+'alarm-1',db-9,1.5*r,fi=.01,fo=.05,x=x);[p(I+'impactBell_heavy_00%d'%(i%2),f,db-4,2.2*r,x,cut=5) for i,f in enumerate(np.arange(a,b,2.))]
def murmel(f,db=-10.,r=1.,x=0.): p(F+'duck-%d'%(1+int(f)%3),f,db,r,x,cut=3.2,fade=.1)
lauf(0,552,G+'crickets-3',-29,1.1,fi=.05,fo=.05);lauf(0,300,G+'bird-1',-25,1.,fi=.05,fo=.1);lauf(640,N-12,G+'crickets-3',-29,1.1,fi=.2,fo=.02);lauf(646,N-12,G+'bird-1',-26,1.,fi=.2,fo=.05);lauf(0,84,G+'leaves-3',-27,.8,fi=.1,fo=.1)
[schmatz(7+i*7.5) for i in range(10)];p(G+'leaves-1',66,-16,1.6,-.2,cut=6);p(U+'click_003',70,-16,1.4,-.2);p(Q+'cloth1',76,-20,1.3,-.2)
klingel(90,116,-5,0.);klingel(116,214,-19,-.4)
pop_(124,-13,1.2,.2);pop_(124,-13,1.,-.2);[p(U+'drop_003',f,-15,r,x) for f,r,x in((146,1.3,.2),(154,1.,-.2),(170,1.4,.2),(174,.9,-.2),(192,1.1,0))]
hui(212,-6,1.4);p(G+'slap-1',214,-6,1.5,-.2);p(G+'slap-1',215,-6,1.8,.2);tuch(212,-9);p(G+'pop-3',214,-5,1.3);[murmel(276+i*3,-13,(1.3,1.6)[i%2],.2) for i in range(7)];[murmel(278+i*3,-13,.7,-.2) for i in range(7)]
for i in range(4): hui(298+i*9,-8,1.5,.2*(-1)**i);tuch(300+i*9,-9,.2*(-1)**i);[murmel(301+i*9+k*2.6,-9,(1.5 if i%2==0 else .72)*(1+.06*k),.25*(-1)**i) for k in range(3)]
[hui(334+i*4,-9,1.6+.05*i,.25*(-1)**i) for i in range(9)];[murmel(335+i*2.2,-10,(1.5,.72)[i%2]*(1+.02*(i%5)),.25*(-1)**i) for i in range(16)];[p(I+'impactGlass_light_00%d'%(i%5),344+i*3.4,-19+i*.8,1.2,.5) for i in range(8)]
lauf(340,424,F+'traffic-2',-24,(.6,.9),fi=.4,fo=.02);bahn=[p(I+'impactPlate_medium_00%d'%(i%5),f,-17+i*.5,.8) for i,f in enumerate(np.arange(374,424,7.))];lauf(372,424,F+'generator-1',-18,(.6,.8),fi=.2,fo=.02);p(G+'steam_whistle-1',396,-10,1.2,-.3,cut=16,fade=.3)
klingel(424,552,-20,-.4);lauf(424,560,F+'traffic-2',-22,(.8,1.1),fi=.1,fo=.05);p(G+'breath-2',430,-10,.8,-.2,cut=14,fade=.4);p(G+'plastic-2',444,-9,.8,-.2,cut=5);p(G+'whip-1',449,-3,1.4,-.2,cut=8);p(G+'squish-1',450,-4,1.2,-.2);p(I+'impactMetal_medium_002',452,-2,1.3,-.4);p(G+'lever-1',452,-1,.9,-.4);p(G+'spring-2',455,-9,1.4,-.2);p(G+'pop-1',459,-4,1.1,-.2);p(G+'eat-2',460,-12,1.2,-.2,cut=5);tuch(470,-11,-.2);[p(I+'impactGlass_light_00%d'%(i%5),426+i*4,-22,1.2,.5) for i in range(30)]
p(Q+'creak1',484,-6,.8,-.3,cut=10,fade=.1);lauf(484,494,G+'whoosh-3',-6,(.8,1.7),fi=.2,fo=.02);p(I+'impactWood_heavy_002',494,2,1.1);p(I+'impactPunch_heavy_001',494,-1,1.);p(I+'impactWood_medium_001',494,-2,1.6,.2);p(G+'spring-4',495,-8,1.2);p(I+'impactWood_medium_003',503,-7,1.3);p(I+'impactWood_light_001',508,-13,1.3);[p(U+'drop_003',f,-15,r,x) for f,r,x in((506,1.4,-.2),(508,1.1,.2),(516,1.,.2),(520,.9,-.2))];p(G+'steam_whistle-1',536,-6,1.05,-.4,cut=20,fade=.3)
lauf(552,606,F+'traffic-2',-4,(1.,1.6),fi=.3,fo=.35,x=-.4);lauf(552,604,F+'generator-1',-7,(.8,1.1),fi=.2,fo=.4,x=-.4);[(p(I+'impactPlate_heavy_00%d'%(i%5),f,-7,.8,-.5),p(I+'impactMetal_medium_00%d'%(i%5),f+1.5,-9,.8,-.5)) for i,f in enumerate(np.arange(560,602,4.2))];lauf(564,612,G+'wind-3',-2,(1.,1.7),fi=.2,fo=.5);p(G+'steam_whistle-1',566,-4,1.,-.5,cut=16,fade=.3);hui(571,0,.6,-.4);[p(G+'leaves-%d'%(1+i%5),566+i*6,-9,1.4,-.4+.12*i) for i in range(7)];hui(572,-5,1.4,.3);hui(576,-6,1.6,.2);p(I+'impactGlass_medium_001',588,-9,1.2,.7);p(I+'impactGlass_light_002',592,-13,1.4,.7);klingel(552,592,-17,-.4)
lauf(604,650,G+'wind-4',-20,.9,fi=.3,fo=.6);[p(G+'leaves-%d'%(1+i%5),612+i*11,-20,1.2,.3*(-1)**i,cut=9,fade=.4) for i in range(7)];[p(U+'click_001',f,-13,1.4,x) for f,x in((644,.2),(646,-.2))];p(Q+'creak1',648,-11,1.1,-.3,cut=16,fade=.2);p(I+'impactWood_light_002',667,-9,1.,-.3);p(G+'breath-2',662,-13,.9,0,cut=16,fade=.4)
klingel(694,N-10,-11,-.4);pop_(698,-13,1.2,.2);pop_(698,-13,1.,-.2);hui(708,-6,1.4);p(G+'slap-1',710,-6,1.5,-.2);p(G+'slap-1',711,-6,1.8,.2);p(G+'pop-3',710,-5,1.3);tuch(708,-9)
m.musik(sys.argv[4],1.,((0,0),(214,1),(300,1),(424,0),(552,1),(632,0),(N,0)),4.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.10,.25);print('loudness',lu);print(lv)
