"""python3 lennon_sound.py <folder with the sounds> <silent film> <film with sound> <lennon_music.wav>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=470;m=start(sys.argv[1],N,31);DI='digital-audio/';S1,S2,S3,S4,S4B,S2U,S4C,S5,S6,S7=0,74,132,166,206,236,268,284,314,384
def klick(f,db=0.,r=1.,x=0.): p(U+'switch_003',f,db-2,.62*r,x);p(G+'lever-2',f,db-2,.75*r,x);p(I+'impactMetal_light_00%d'%(int(f)%5),f,db-8,1.1*r,x);p(G+'clock_tick-2',f,db-4,.8*r,x)
lauf(0,S2,G+'wind-1',-31,.9,fi=.05,fo=.1);p(G+'bird-2',6,-22,1.,.6);hui(29,-10,1.1,-.2);p(Q+'cloth2',31,-10,1.,-.1);p(I+'impactMetal_medium_001',34,-9,1.3);p(I+'impactSoft_medium_002',34,-8,1.);p(G+'chime-3',37,-15,1.6,0,cut=16,fade=.4);klick(68,-9)
[klick(S2+t,0,1.-i*.08) for i,t in enumerate((8,20,32,44))];[p(DI+'phaserDown%d'%(1+i%3),S2+t+1,-17,1.-i*.12,0,cut=9,fade=.3) for i,t in enumerate((8,20,32,44))];lauf(S2,S3,Y+'forceField_000',-20,(1.,.7),fi=.2,fo=.05);p(G+'electric-1',S2+45,-13,1.,0,cut=14,fade=.3)
p(G+'magic-2',S3,-7,1.);p(Y+'forceField_002',S3,-6,1.3,0,cut=16,fade=.4);p(DI+'phaserDown2',S3+4,-7,.8);p(DI+'highDown',S3+7,-9,1.);[pof(S3+t,-9,0,1.+i*.35) for i,t in enumerate((8,12,16,20))];p(G+'pop-3',S3+20,-4,2.)
lauf(S4,S2U,G+'forest-1',-24,.7,fi=.05,fo=.1);[p(I+'footstep_concrete_00%d'%(i%5),S4+10+i*7,-18,1.7) for i in range(2)];p(G+'ground_slam-2',S4+22,-7,.6,.3);p(G+'ground_slam-2',S4+34,-3,.55,.1);p(I+'impactMetal_light_002',S4+23,-16,.8,-.6);p(I+'impactMetal_light_003',S4+35,-13,.8,-.6)
p(G+'spring-3',S4B+4,-13,1.4);p(U+'drop_002',S4B+5,-10,.8);p(Q+'cloth3',S4B+16,-10,1.);p(I+'impactMetal_medium_001',S4B+19,-8,1.3);lauf(S4B+2,S4C,G+'wind-1',-20,(.6,1.2),fi=.4,fo=.1)
[klick(S2U+t,1,.85+i*.1) for i,t in enumerate((4,11,18,25))];[p(DI+'phaserUp%d'%(1+i),S2U+t+1,-15,.8+i*.12,0,cut=8,fade=.3) for i,t in enumerate((4,11,18,25))];p(G+'campfire-1',S2U+25,-6,1.1,0,cut=22,fade=.4)
hui(S4C,-1,.55);p(G+'whoosh-1',S4C,-2,.5);p(G+'magic-4',S4C+4,-6,1.);p(Y+'forceField_002',S4C+4,-5,.8,0,cut=26,fade=.4);p(DI+'powerUp5',S4C+6,-9,.8)
p(DI+'phaserUp6',S5,-8,.6);[hui(S5+t,-4,.8-i*.08) for i,t in enumerate((2,6,10))];p(G+'ground_slam-1',S5+14,4,.55);p(G+'ground_slam-4',S5+15,2,.45);p(Y+'lowFrequency_explosion_000',S5+14,1,.8,0,cut=40,fade=.4);p(I+'impactGlass_heavy_002',S5+16,-7,.7,.5);p(G+'leaves-2',S5+15,-6,.8,-.6);p(G+'car_horn-1',S5+22,-17,1.2,.7,cut=8,fade=.2);p(G+'car_horn-1',S5+27,-18,1.5,-.7,cut=6,fade=.2)
hui(S6,-2,.5);p(G+'ground_slam-3',S6+8,1,.5);lauf(S6,S7,G+'wind-1',-19,.7,fi=.1,fo=.1);[p(G+'bird-%d'%(1+i%5),S6+14+i*13,-17,1.1,(-.6,.5,-.2,.6)[i%4]) for i in range(4)];p(G+'helicopter-1',S6+20,-26,1.2,.7,cut=44,fade=.4);p(G+'car_horn-1',S6+40,-21,1.4,-.6,cut=7,fade=.2);p(G+'ding-2',S6+58,-20,1.6)
[(pof(S7+2+i*3,-6,-.5+i*.2,1.7-i*.2),p(I+'impactPlank_medium_00%d'%(i%5),S7+2+i*3,-8+i,1.3-i*.12,-.5+i*.2)) for i in range(6)];[klick(S7+14+i*3.4,-9+i,1.+i*.05,.3) for i in range(6)];hui(S7+22,-12,1.5,-.6);p(I+'impactSoft_medium_001',S7+27,-9,1.4,-.6);p(I+'impactMetal_heavy_001',S7+34,-4,.8);p(G+'ground_slam-1',S7+40,1,.7);p(I+'impactPlank_medium_002',S7+40,-2,.7);p(G+'bell-2' if 0 else G+'ding-1',S7+66,-3,1.)
m.musik(sys.argv[4],1.,((0,1),(N,1)),3.)
lu,lv=m.out(sys.argv[2],sys.argv[3],-14.6,.05,.10,.25);print('loudness',lu)
