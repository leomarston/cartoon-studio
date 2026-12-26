"""python3 fahrt_sound.py <folder with the sounds> <silent film> <film with sound> <ride_music.wav out of noten_b.py>"""
from laute import *
N=2432;m=start(sys.argv[1],N,71);S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14,S15=0,104,160,366,538,800,996,1068,1144,1320,1424,1660,1916,2092,2242
# 1  he's very quiet. the van isn't
lauf(S1,S2+6,G+'crickets-2',-29,1.,fo=.3);p(F+'owl-2',S1+48,-15,1.,.5)
for a in(2,16,30): p(Q+'creak1',a,-6,.55,-.3,cut=14);p(Q+'creak2',a+3,-9,.7,0.,cut=10);p(I+'footstep_concrete_001',a,-9,.8,-.5);p(I+'footstep_concrete_003',a+7,-11,.8,-.4);p(I+'impactMetal_light_00%d'%(a%5),a+5,-13,.6)
p(Q+'creak3',S1+44,-7,.6);p(I+'impactPlate_medium_001',S1+46,-9,.6);p(U+'drop_003',S1+57,-12,1.2);p(U+'drop_003',S1+69,-12,.95);p(U+'switch_003',S1+88,0,1.1);p(G+'lever-1',S1+88,-3,1.3);p(U+'glass_001',S1+89,-17,.8)
# 2  the door
p(Q+'creak1',S2+3,-4,.55,0,cut=18);p(Q+'doorOpen_1',S2+4,-4,.8);p(G+'wind-3',S2+6,-15,.8);[spitz(S2+f,-9,.1) for f in(26,38)];lauf(S2+40,S2+56,F+'fridge-1',-24,(1.4,2.2),fi=.3,fo=.05)
# 3  on tiptoe. when he looks, nobody has moved
lauf(S3,S4,G+'wind-4',-31,.6,fi=.4,fo=.3)
for f in(12,42): spitz(S3+f,-6,.1)
p(U+'drop_002',S3+14,-15,.55,-.3);knurr(S3+20,-15,.45,-.3,26);p(Q+'cloth1',S3+24,-10,.6,-.3);kralle(S3+38,-15,-.3)
hui(S3+50,-7,1.2,-.1);p(Q+'cloth3',S3+53,-6,.8,-.3);p(U+'tick_002',S3+66,-15,1.);p(U+'tick_002',S3+78,-15,.9)
[p(Q+'creak2',S3+f,-19,.6,.1,cut=5) for f in(88,94,100)];p(U+'drop_002',S3+96,-10,.55,-.3);kralle(S3+99,-13,-.4);hui(S3+106,-5,1.3,-.1);p(Q+'cloth3',S3+109,-6,.8,-.3)
[(p(Q+'cloth4',S3+f,-5,1.2,-.2),p(Q+'creak3',S3+f+2,-15,.8,-.2)) for f in(132,140)]
[p(Q+'cloth%d'%(1+i%4),S3+162+i*2.9,-14,1.9) for i in range(15)];knurr(S3+160,-15,.7,.4,30);p(G+'leaves-3',S3+168,-15,1.,.5)
# 4  one, two, three. then the parade
for i,x in enumerate((-.1,0.,.1)):
    f=S4+13*i;hui(f+1,-7,1.3,.4);p(Q+'cloth%d'%(i+1),f+4,-3,1.,x);p(U+'pluck_001',f+6,-6,(.8,1.,1.25)[i],x);hui(f+8,-4,1.1,x);i<2 and p(I+'impactMetal_light_00%d'%i,f+7,-8,1.3,x);i==2 and p(I+'impactPlate_light_001',f+4,-7,.9,x)
P=S4+39;lauf(P,S5,G+'crickets-2',-31,1.)
for a,e in((P,P+62),(P+96,P+133)):
    f=a;i=0
    while f<e: schritt(f,-9,.3,.85);p(I+'impactSoft_heavy_00%d'%(i%5),f+1.5,-9,.6,.1);p(I+'footstep_wood_00%d'%(i%5),f+2.6,-11,.6,-.1);p(I+'impactPlate_light_00%d'%(i%5),f+3.6,-14,.7,-.3);i%3==0 and rad(f,f+5,-17,-.6,5);f+=8.2;i+=1
    trab(a,e,2.2,-19,-.5,1.3)
hui(P+63,-6,1.2,-.1);p(I+'impactSoft_heavy_002',P+66,-7,.8);p(Q+'cloth1',P+67,-9,.8,-.2);p(Q+'creak3',P+72,-13,.6);p(U+'tick_002',P+78,-14,1.);hui(P+91,-9,1.)
# 5  every time he opens it
lauf(S5,S6,G+'crickets-2',-33,1.);[p(Q+'cloth2',S5+1+i*3,-15,1.9,-.3) for i in range(4)]
def zu(f,db=-1.): p(Q+'creak3',f-5,db-10,.7);tuer_(f,db,0.,False);p(I+'impactPlate_heavy_001',f,db-4,.7);p(I+'impactSoft_heavy_001',f,db-5,.8)
def auf(f,db=-3.): p(Q+'metalLatch',f-5,db,.8,-.2);p(Q+'creak1',f-4,db-3,.8,0,cut=12);tuer_(f-2,db-2)
def rumms(a,b,n,db,seed=1):                                       # they're busy in there
    Z=random.Random(seed)
    for i in range(n): f=Z.uniform(a,b);p((I+'impactPlank_medium_00%d',I+'impactWood_medium_00%d',I+'impactPlate_medium_00%d',I+'impactSoft_heavy_00%d')[i%4]%Z.randrange(5),f,db+Z.uniform(-5,1),Z.uniform(.6,1.3),Z.uniform(-.3,.6))
    rad(a,b,db-6,.1,4);lauf(a,b,F+'generator-1',db-14,.5,fi=.1,fo=.05)
zu(S5+21);p(I+'impactSoft_medium_001',S5+27,-13,1.4,-.4);[p(U+'drop_002',S5+f,-15,.6,.2) for f in(34,39,43)];rumms(S5+44,S5+64,9,-9,2);knurr(S5+50,-14,1.1,.2,12);p(U+'drop_003',S5+58,-11,1.4,-.3)
auf(S5+79);p(U+'drop_003',S5+92,-13,1.);[p(Q+'cloth4',S5+92+i*4,-16,1.8,-.4) for i in range(3)];zu(S5+119)
rumms(S5+123,S5+139,16,-6,3);[p(F+'porcelain-%d'%(1+i%5),S5+126+i*4,-13,1.3,.2) for i in range(3)];auf(S5+145,-1);[p(I+'impactGlass_light_00%d'%i,S5+149+i,-7,.9+.1*i,.1) for i in range(3)];p(F+'porcelain-4',S5+151,-8,1.3,.2)
p(F+'porcelain-5',S5+163,-3,1.3,-.1);[p(I+'impactGlass_light_00%d'%(i%5),S5+163+(6.2,11.5,15.5,18.5,20.8)[i],-8-2*i,1.1,-.15) for i in range(5)];zu(S5+181,0)
rumms(S5+184,S5+193,22,-3,4);p(G+'spring-3',S5+187,-7,.8,.2);knurr(S5+185,-8,1.2,.1,9);auf(S5+197,2)
[p(Q+'creak2',S5+200+i*7.4,-7-i*.7,.8+.1*(i%2),.1,cut=7) for i in range(6)];p(U+'tick_002',S5+212,-13,1.);[p(Q+'creak2',S5+226+i*4.5,-9,.6,0,cut=5) for i in range(6)];p(Q+'metalLatch',S5+252,-6,.9);[spitz(S5+f,-11,-.5) for f in(256,261)]
# 6  in front it's quiet
motor(S6,S7,-19,.8,.1,.02);lauf(S6,S7,G+'wind-4',-30,.9)
for f in(18,26,33,39,44): p(U+'drop_002',S6+f,-10,.55,-.2)
hui(S6+62,-7,1.1);p(Q+'cloth3',S6+66,-7,.8,-.4);p(U+'tick_002',S6+78,-14,1.);p(G+'leaves-3',S6+94,-7,.9,-.4);p(Q+'cloth2',S6+100,-13,.7,-.4);p(G+'breath-2',S6+104,-9,.7,-.4);p(Q+'metalLatch',S6+111,-6,1.3,-.4);hui(S6+116,-6,1.2);p(G+'leaves-2',S6+118,-12,1.,-.4)
for f,d in((141,-8),(152,-8),(171,-6)): p(G+'electric-1',S6+f,d,1.2,.1,cut=7,fade=.1);p(U+'switch_003',S6+f,d-3,1.6)
[p(I+'impactPlate_light_00%d'%(i%5),S6+160+i*3,-6,1.8,.1) for i in range(4)];p(G+'electric-1',S6+177,-6,.7,0,cut=8,fade=.2);p(G+'lever-2',S6+181,-1,.6);p(U+'switch_003',S6+181,-3,.5);[auge(S6+182+i*2,n,x) for i,(n,x) in enumerate(((40,-.5),(43,-.2),(46,.1),(45,.3)))];p(G+'heartbeat-1',S6+186,-3,1.)
# 7  all of them
for a,d in((S7,0.),(S7+48,2.)):
    e=26 if a==S7 else 24;p(F+'trumpet-1',a,-3+d,1.25,0,cut=e,fade=.1,tv=True);p(F+'trumpet-1',a+1,-6+d,.94,.3,cut=e,fade=.1,tv=True);p(G+'roar-1',a,-3+d,.9,-.4,cut=e,fade=.1);p(G+'roar-2',a,-5+d,1.4,.4,cut=e,fade=.1);p(G+'roar-3',a,-6+d,1.8,.2,cut=e,fade=.1);p(I+'impactPlate_heavy_001',a,-4,.7);p(I+'impactBell_heavy_000',a,-9,.6)
for f in(30,40): p(U+'tick_002',S7+f,-11,1.1);
p(G+'crickets-2',S7+27,-17,1.,0,cut=20,fade=.1)
# 8  out
motor(S8,S8+30,-9,(1.3,.8),.02,.2);[quietsch(S8+f,-7,r,x,1,12) for f,r,x in((2,1.1,-.2),(9,1.3,.2))];quietsch(S8+20,-1,.85,0,1);p(I+'impactPlate_heavy_002',S8+36,-4,.6);p(Q+'creak1',S8+37,-7,.6,cut=12);motor(S8+36,S9,-24,.6,.1,.2);lauf(S8+38,S9,G+'crickets-2',-30,1.)
p(G+'pop-1',S8+44,3,.6,.2);p(U+'pluck_001',S8+44,0,.7,.2);hui(S8+46,-3,1.3,.3);plumps(S8+58,-3,.5,1.2);[p(I+'footstep_concrete_00%d'%(i%5),S8+58+i*2.4,-6,1.1,.5+.05*i) for i in range(8)]
p(Q+'metalLatch',S8+49,-4,.8,-.2);p(Q+'metalClick',S8+50,-3,.7,-.2);rad(S8+50,S8+55,-8,-.2,2);[p(U+'drop_002',S8+f,-11,.6,-.2) for f in(55,58,61,63)]
# 9  over the fields
lauf(S9,S11,G+'crickets-2',-30,1.);[p(I+'footstep_concrete_00%d'%(i%5),S9+i*2.6,-6,1.15,.4) for i in range(16)];trab(S9,S9+54,1.7,-9,-.3,.55);[plumps(S9+i*4.3,-9,-.2,.7) for i in range(12)];rad(S9,S9+54,-10,-.6,3);trab(S9,S9+54,1.3,-17,-.6,1.4);knurr(S9+6,-6,.8,-.3,24);knurr(S9+26,-6,1.1,-.4,20)
p(I+'impactMetal_medium_002',S9+40,-3,.9,.4);hui(S9+42,-4,.9,.4);krach(S9+49,-2,.5,.9);[p(Q+'cloth%d'%(1+i),S9+50+i*2,-8,1.,.6) for i in range(3)]
Q9=S9+56;[plumps(Q9+f,-9,x,.8) for f,x in((2,-.5),(5,.5),(8,-.4),(11,.5),(14,0.),(17,-.2))];[p(G+'heartbeat-1',Q9+10+i*9,-5+i*.4,1.1) for i in range(8)];p(G+'breath-3',Q9+16,-8,.55,-.4,cut=30,fade=.3);p(G+'breath-3',Q9+34,-8,.7,.4,cut=26,fade=.3);p(Q+'cloth1',Q9+48,-3,.5,-.3);p(Q+'creak1',Q9+50,-9,.45,-.3,cut=14);kralle(Q9+58,-6,-.1)
hui(Q9+73,-9,1.2);klirr(Q9+77,1,.1);p(G+'ding-1',Q9+77,-14,1.2,.1);[klirr(Q9+90+i*9,-14,.1) for i in range(3)]
# 10  oh
p(U+'drop_003',S10+14,-10,1.5,.4);klirr(S10+30,-9,.2);p(U+'drop_003',S10+44,-11,1.1,.4);[p(Q+'creak2',S10+48+i,-13,.7+.1*i,-.5+.2*i,cut=5) for i in range(5)];p(Q+'cloth3',S10+49,-11,.8,-.1);[p(I+'footstep_wood_00%d'%(i%5),S10+22+i*7.5,-15,1.5,.2) for i in range(10)]
klirr(S10+76,-3,.3);p(Q+'cloth4',S10+78,-13,1.2,.4);klirr(S10+88,-1,.3);[p(Q+'creak2',S10+90+i*3,-13,1.2+.2*i,-.4+.2*i,cut=4) for i in range(4)]
# 11  the song: they stamp and clap
motor(S11-6,S12+8,-20,.95,.3,.8);lauf(S11,S12,G+'wind-4',-27,1.2,fi=.3,fo=.5);p(Q+'doorClose_2',S11-4,-6,.9)
trab(S11,S11+92,1.5,-19,.5,1.4);rad(S11,S11+56,-17,-.6,5);hui(S11+55,-3,.8);[p(I+'impactSoft_heavy_00%d'%i,S11+74+i,-2-i,.8,-.2+.2*i) for i in range(3)];krach(S11+75,-8,0,.8);[p(Q+'creak2',S11+76+i*3,-10-2*i,.8,0,cut=5) for i in range(4)];rad(S11+76,S11+92,-15,-.6,5)
for i in range(11): plumps(S11+92+i*5.5,-13,(-.3,.3)[i%2],.9)
hupe(S11+94,-13,1.,0,4);hupe(S11+138,-13,1.,0,3);hupe(S11+143,-12,1.,0,4)
lauf(S11+146,S11+236,F+'generator-1',-21,1.7,fi=.6,fo=.6,x=-.2);p(Q+'cloth4',S11+178,-8,1.,0.);p(U+'drop_003',S11+166,-11,1.5,-.2)
[(p(Q+'handleCoins2',S11+191+3*i,-2,1.1+.06*i,-.1),p(I+'impactMetal_light_00%d'%i,S11+191+3*i,-9,2.1)) for i in range(4)];hupe(S11+214,-9,1.7,-.2,4);hupe(S11+219,-9,1.7,-.2,4)
# 12  as far as the road goes
for i,(f,n) in enumerate(((0,1),(44,4),(86,1),(128,3),(170,4),(214,1),(256,4),(300,3),(338,1))): welle(S12+f,-13 if i else -16,.75,(-.4,.3)[i%2],n)
lauf(S12,S13+60,G+'wind-1',-30,.8,fi=1.,fo=.8);klirr(S12+20,-22);[p(I+'impactSoft_medium_00%d'%(i%4),S12+60+i*5,-19,.6,-.4+.2*i) for i in range(4)];p(Q+'cloth4',S12+84,-15,1.4,.1)
T=S12+56;lauf(T+96,T+200,F+'fridge-1',-36,2.,fi=1.5,fo=1.)
for f,n in((120,'cloth3'),(124,'creak3'),(133,'cloth1')): p(Q+n,T+f,-11,.9,.2 if f>122 else -.3)
p(G+'leaves-3',T+140,-15,1.,-.3);[p(Q+'cloth4',T+150+i*5,-17,1.7,.1) for i in range(3)];p(Q+'cloth2',T+176,-7,1.3,.1);p(I+'impactSoft_medium_001',T+179,-9,1.6,.1)
# 13  it's only furniture
[p(G+'seagull-%d'%n,S13+f,db,1.,x) for n,f,db,x in((1,8,-19,-.5),(3,34,-22,.5),(2,150,-24,.4))];p(U+'tick_002',S13+84,-16,1.,.2);p(Q+'cloth4',S13+118,-12,1.2);p(Q+'cloth1',S13+150,-7,1.2);p(Q+'cloth2',S13+158,-8,1.3)
# 14  home
motor(S14,S14+58,-19,.8,.3,.4);[p(G+'bird-%d'%n,S14+f,-18,1.,x) for n,f,x in((1,6,-.4),(5,30,.4))]
h=S14+54;p(Q+'cloth3',h+1,-7,1.);p(I+'impactMetal_light_001',h+4,-4,1.2,.1);[p(Q+'creak2',h+6+i*4,-15-2*i,1.4,.1,cut=4) for i in range(3)];[p(Q+'cloth4',h+34+i*6,-14,1.5,.1) for i in range(3)];p(I+'impactSoft_medium_002',h+57,-11,1.4,-.2);[spitz(h+f,-9,-.2) for f in(84,94)]
# 15  who's hooting there
lauf(S15,N,G+'crickets-2',-32,1.);tick(S15+2,S15+38,12.,-13)
hupe(S15+20,-10,1.,.4,5);hupe(S15+27,-10,1.,.4,7);motor(S15+18,S15+66,-28,.7,.5,.1);p(Q+'creak1',S15+36,-5,.8,-.4,cut=9);p(Q+'cloth1',S15+37,-6,1.,-.4);plumps(S15+44,-9,-.3,1.1);[p(I+'footstep_wood_00%d'%i,S15+45+i*3,-5,1.,-.2+.1*i) for i in range(5)];p(I+'impactGlass_light_001',S15+59,-7,.7,.3)
V=S15+66;motor(V,V+60,-17,.8,.05,.05);hupe(V+8,-3,1.,.3,6);hupe(V+30,-3,1.,.3,4);hupe(V+35,-3,1.,.3,8);rad(V+40,V+58,-14,-.5,5);[plumps(V+i*5,-14,0,.9) for i in range(12)]
motor(S15+126,S15+188,-29,.7,.1,.2);p(U+'drop_003',S15+133,-13,1.3);p(Q+'cloth4',S15+143,-12,1.1,-.2);p(I+'impactMetal_light_002',S15+146,-14,1.3,-.2);hupe(S15+157,-15,1.,.5,5);p(Q+'cloth3',S15+162,-10,1.);[p(I+'footstep_wood_00%d'%(i%5),S15+168+i*3,-4,1.,.1+.1*i) for i in range(6)];p(Q+'doorOpen_1',S15+184,-4,.9,.5)
m.musik(sys.argv[4],-2.,((0,0),(S4+38,0),(S4+42,2),(S5,2),(S5+6,0),(S7-2,0),(S7,3),(S8,2),(S8+56,3),(S9+50,3),(S9+58,0),(S11-4,0),(S11,4),(S12-4,4),(S12+4,3),(S13,3),(S15+60,2),(S15+66,4),(N,4)),4.)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.09,.15,.35);print('loudness',lu);print(lv)
