"""python3 schein_sound.py <folder with the sounds> <silent film> <film with sound> <schein_music.wav>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stairs'))
from laute import *
N=404;m=start(sys.argv[1],N,11);K='casino-audio/';B,C,D=130,256,322
def papier(f,db=-8.,x=0.,n=1): p(G+'paper-%d'%n,f,db,1.1,x,cut=12,fade=.3);p(K+'card-slide-%d'%(1+int(f)%8),f,db-2,1.,x)
def lid(f,x=-.4,db=-17.): p(U+'tick_002',f,db,.7,x)
def schnauf(f,db=-8.,r=.62,x=.3,n=2,l=12): p(F+'pig-%d'%n,f,db,r,x,cut=l,fade=.3)
lauf(0,N,G+'wind-1',-30,.9,fi=.05,fo=.05)
lid(5);schnauf(9,-10);p(G+'breath-1',15,-7,.5,.3,cut=14,fade=.2);lauf(16,28,G+'wind-1',-14,(.8,1.6),fi=.3,fo=.1)
p(G+'roar-1',29,1,.66,.2,cut=40,fade=.25);p(G+'roar-2',29,-2,.55,.2,cut=40,fade=.25);p(Y+'lowFrequency_explosion_000',29,-9,1.,0,cut=36,fade=.4);lauf(29,68,G+'wind-1',-7,1.7,fi=.03,fo=.2,x=-.4);[p(Q+'cloth%d'%(1+i%4),31+i*4,-13,1.5,-.5) for i in range(9)];[p(F+'drip-%d'%(1+i%4),33+i*7,-14,1.3,-.4) for i in range(5)]
p(Q+'cloth3',67,-12,1.2,-.5);p(F+'drip-2',76,-8,.9,-.4);lid(80,db=-14);p(F+'drip-3',88,-11,1.1,-.4)
hui(94,-14,1.4,-.2);papier(98,-7,0.,2);p(U+'drop_002',106,-12,.7,.3)
[p(U+'drop_002',B+f,-15,r,.2) for f,r in((8,.8),(14,.65),(18,.8),(24,.55))];knurr(B+27,-13,.55,.2,14);p(G+'breath-1',B+42,-10,.6,.2,cut=8,fade=.2);hui(B+49,-5,.9)
p(G+'eat-1',B+53,1,.7,0);p(I+'impactWood_heavy_002',B+53,-2,.8);p(I+'impactSoft_heavy_001',B+53,-4,.9);p(G+'paper-3',B+53,-1,1.3,-.1,cut=12,fade=.3);p(G+'page_turn-2',B+56,-6,1.5,-.2)
[(p(G+'eat-%d'%(2+i%4),B+62+i*8,-3-i*.4,.75,.1),p(G+'paper-%d'%(1+i%5),B+62+i*8,-12,1.5,.1,cut=6,fade=.3)) for i in range(5)]
p(G+'squish-1',B+101,-8,.6,.1);p(U+'drop_003',B+103,-6,.42,.1);schnauf(B+112,-9,.6,.2,4,14)
lid(C+12,-.1);lid(C+18,-.1);p(F+'drip-1',C+27,-12,1.,-.2);lid(C+34,-.1);hui(C+38,-13,1.3,.3);papier(C+43,-6,.4,4)
hui(D+6,-14,1.1,-.1);hui(D+13,-10,.7,-.1);p(Q+'bookPlace1',D+18,2,.8,-.1);p(I+'impactPlank_medium_002',D+18,-1,.7,-.1);p(I+'impactSoft_heavy_003',D+18,-2,.8,-.1);p(G+'page_turn-4',D+20,-8,1.2,-.1)
p(Q+'cloth2',D+27,-9,1.1,.4);p(F+'pig-1',D+31,-11,1.25,.3,cut=12,fade=.4);lid(D+40);p(U+'drop_002',D+48,-13,.9,.3);p(U+'drop_002',D+60,-13,.75,.3)
m.musik(sys.argv[4],1.,((0,1),(N,1)),4.)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.5,.05,.10,.2);print('loudness',lu)
