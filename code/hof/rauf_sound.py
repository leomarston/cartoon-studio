"""python3 rauf_sound.py <folder with the sounds> <silent film> <film with sound>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=170;m=start(sys.argv[1],N,9);B=50;C=100
def stampf(f,db=0.,x=0.): p(I+'impactPunch_heavy_00%d'%(int(f)%5),f,db-3,.5,x);p(G+'ground_slam-2',f,db-6,.85,x);p(I+'impactSoft_heavy_001',f,db-3,.6,x)
def bruell(f,db=-1.,r=.62,l=30,n=2): p(G+'roar-%d'%n,f,db,r,0,cut=l,fade=.3)
def blech(f,db=0.,r=1.,x=0.): p(I+'impactMetal_heavy_00%d'%(int(f)%5),f,db,.7*r,x);p(I+'impactPlate_heavy_00%d'%(int(f)%5),f,db-2,.8*r,x);p(G+'clang-2',f,db-10,.7*r,x,cut=20,fade=.4)
lauf(0,168,G+'wind-1',-27,.8,fi=.1,fo=.05);lauf(0,168,F+'fridge-1',-34,1.2,fi=.1,fo=.1)
[stampf(f,-9+i*1.8,.15) for i,f in enumerate((4,10,16,22))];p(G+'roar-5',2,-11,.7,.1,cut=20,fade=.3);bruell(26,-1,.62,12,2);hui(27,-6,.7);hui(34,-2,.55,.1)
blech(38,4,.8);stampf(38,3);p(I+'impactPunch_heavy_002',38,3,.7);[p(I+'impactPlate_light_00%d'%(i%5),41+i*2,-12-2*i,1.) for i in range(4)];lauf(38,49,K+'card-slide-3' if 0 else 'casino-audio/card-slide-3',-6,(.8,.5),fi=.02,fo=.2)
blech(B+4,1,.95,-.2);p(I+'impactMetal_medium_002',B+5,-4,.5);p(Q+'creak1',B+8,-13,1.1,-.1,cut=16,fade=.4);p(G+'roar-4',B+12,-17,.5,-.4,cut=20,fade=.4);p(U+'tick_002',B+25,-14,.8);p(U+'tick_002',B+37,-16,.7);p(Q+'cloth2',B+41,-14,1.)
p(Q+'cloth1',C+3,-10,.9);p(Q+'creak2',C+7,-14,.9,.1,cut=10,fade=.3);p(G+'roar-1',C+9,-15,1.1,-.3,cut=8,fade=.3);hui(C+13,1,.6,.2);p(G+'whoosh-1',C+13,-2,.7)
blech(C+18,5,.7);p(I+'impactPunch_heavy_004',C+18,4,.6);bruell(C+19,-5,1.0,22,5);hui(C+21,-5,.8,-.3)
blech(C+44,-3,.55,-.8);p(G+'ground_slam-4',C+44,-2,.7,-.8);p(I+'impactGlass_heavy_002',C+46,-10,.9,-.8);[p(I+'impactMetal_light_00%d'%(i%5),C+48+i*4,-14-2*i,.8,-.7) for i in range(4)];p(Q+'metalClick' if 0 else I+'impactMetal_light_002',C+34,-13,.7,.2);p(G+'breath-2',C+56,-16,.8,.2,cut=10,fade=.4)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.10,.25);print('loudness',lu)
