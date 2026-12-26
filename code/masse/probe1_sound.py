"""python3 probe1_sound.py <folder with the sounds> <silent film> <film with sound>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=136;m=start(sys.argv[1],N,9)
def stampf(f,db=0.,x=0.): p(I+'impactPunch_heavy_00%d'%(int(f)%5),f,db-2,.5,x);p(G+'ground_slam-2',f,db-5,.8,x);p(I+'impactSoft_heavy_001',f,db-2,.6,x)
def bruell(f,db=-1.,r=.62,l=30,n=2): p(G+'roar-%d'%n,f,db,r,0,cut=l,fade=.3);p(Y+'lowFrequency_explosion_000',f,db-6,1.,0,cut=l,fade=.4)
lauf(0,132,G+'wind-1',-24,.7,fi=.1,fo=.05);lauf(0,132,G+'hiss-1',-30,.6,fi=.1,fo=.1)
stampf(8,-4,.1);stampf(22,-5,-.1);p(G+'breath-2',30,-10,.55,0,cut=16,fade=.4)
p(G+'roar-4',36,-9,.42,0,cut=22,fade=.4);p(I+'impactSoft_medium_001',36,-14,.6);p(I+'impactSoft_heavy_002',55,-9,.5)
hui(58,-2,.55,.5);hui(62,0,.8,0.);p(G+'roar-5',60,-5,.75,0,cut=16,fade=.3);[p(I+'impactMining_00%d'%(i%5),64+i*2,-9-i,1.,R.uniform(-.6,.5)) for i in range(5)]
stampf(76,1,0.);p(G+'breath-3',82,-7,.5,0,cut=10,fade=.3);bruell(90,4,.50,30,2);bruell(91,-2,.72,28,5);lauf(90,120,G+'wind-2',-5,(1.4,.9),fi=.05,fo=.3)
p(Q+'cloth2',118,-9,.6);p(G+'roar-1',118,-9,.6,0,cut=8,fade=.3);hui(123,0,.7,-.2);stampf(131,5,0.);p(I+'impactPunch_heavy_002',131,3,.7);p(I+'impactGlass_heavy_002',131,-3,.8)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.08,.10,.25);print('loudness',lu)
