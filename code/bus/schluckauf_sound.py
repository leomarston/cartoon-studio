"""python3 schluckauf_sound.py <folder with the sounds> <silent film> <film with sound>
The tune wants to be a lullaby. Every hiccup tears a hole into it"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../pen'))
from foley import *
U='interface-sounds/';N=1328;m=Mix(sys.argv[1],N,21);p=m.p;R=m.R
S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13=0,94,186,290,406,556,656,726,818,910,1038,1126,1188
hz=lambda n:440*2**((n-69)/12.)
def ba(n,f,db=-6.): p(U+'pluck_001',f,db,hz(n)/440.,-.05);p(U+'drop_003',f,db-3,hz(n)/738.,0)
def vi(n,f,db=-13.,x=.25): p(U+'drop_003',f,db,hz(n)/738.,x);p(G+'chime-3',f,db-9,hz(n)/467.,x);p(U+'glass_001',f,db-10,hz(n+12)/1917.,x)
def be(f,db=-20.,x=.3): p(F+'tambourine-1',f,db,1.25,x,cut=3)
def wah(f,db,r,l=2.6,x=0.): p(F+'trumpet-1',f,db,r,x,cut=l,frm=R.choice((.12,.35,.62,.9,1.2)),fade=.02,fin=.012,tv=True)
def ton(n,f,l,db=-15.,x=.1): p(F+'trumpet-3',f,db,hz(n)/588.,x,cut=l,fade=.05,fin=.01,tv=True)
def step(f,db=-8.,x=0.,r=1.): p(I+'footstep_wood_00%d'%R.randrange(5),f,db,r*R.uniform(.95,1.05),x);p(I+'impactWood_light_00%d'%R.randrange(5),f,db-7,1.1*r,x)
def hui(f,db=-9.,r=1.1,x=0.): p(G+'whoosh-4',f,db,r,x)
def neon(f,db=-12.): p(G+'hiss-1',f,db,.9,0,cut=16,fade=.25)
def pof(f,db=-4.,x=0.,r=1.): p(G+'pop-3',f,db,1.2*r,x);p(G+'pop-1',f,db-5,1.5*r,x)
def hick(f,db=0.,x=0.,r=1.,gross=0.):
    """a gasp cut off short, a cork, a spring. gross: how much of the bus comes along"""
    p(F+'gasp-1',f-.8,db-1,1.9*r,x,cut=3.4,fade=.02);p(G+'pop-2',f+1.2,db,1.35*r,x);p(U+'drop_003',f+1.4,db+1,1.5*r,x,);p(G+'spring-3',f+2,db-11,1.7*r,x,cut=14,fade=.2)
    if gross>0: p(I+'impactSoft_heavy_001',f+1,db-8+8*gross,1.,x);p(I+'impactPlank_medium_002',f+1,db-10+8*gross,1.1,x);[p(I+'impactTin_medium_00%d'%(i%4),f+2+i*1.7,db-20+7*gross-i,1.5+.1*i,.5-.25*i) for i in range(5)]
def motor(a,b,db=-20.,r=.8,fi=.2,fo=.3):
    f=a
    while f<b-2: l=min(b-f+4,96);p(G+'airplane-1',f,db,r,0,cut=l,fade=.35 if f+l<b else fo,fin=.35 if f>a else fi,frm=.4,bed=True);f+=86
def lied(f0,n0=0,n=12,db=-14.,st=8.,b=True):
    """a slow waltz in F. it never gets to its end"""
    for i,k in enumerate((77,72,81,79,None,76,74,70,79,77,None,None,81,77,84,82,79,76,77,None,None)[n0:n0+n]):
        if k: vi(k,f0+i*st,db)
        if b and (i+n0)%3==0: ba((41,36,46,41,36,41,41)[(i+n0)//3],f0+i*st,-8)
        elif b: be(f0+i*st,-23)
motor(S1,S7+16);motor(S8,S9+16);motor(S11+42,S12+36,-20);motor(S12+44,S13+100,-21)
# 1
lied(S1+2,0,7,-13);p(F+'snore-1',S1+4,-14,1.35,-.1,cut=44,fade=.3,frm=.7);hick(S1+54,-2);p(G+'pop-5',S1+63,-14,1.5);p(G+'pop-5',S1+72,-14,1.3);hick(S1+80,0,0,.95,.5)
# 2
lied(S2+0,6,2,-13);hick(S2+16,-1,-.3,1.,.5);p(G+'squish-1',S2+27,-12,1.2,.2);p(I+'impactSoft_medium_001',S2+27,-12,1.4,-.3);p(U+'drop_002',S2+20,-10,1.8,.3);p(U+'drop_002',S2+36,-4,1.2,.3);p(G+'squish-5',S2+36,-9,1.6,.3)
hick(S2+46,1,-.3,.92,1.);p(G+'squish-3',S2+61,-9,1.,.3);p(I+'impactSoft_heavy_002',S2+60,-7,1.3,-.3);p(U+'drop_002',S2+50,-8,2.1,.3)
for i in range(6): p(U+'drop_003',S2+56+i*3.6,-17+i,2.2-.17*i,.3)                          # it comes down again
p(U+'drop_002',S2+80,-2,1.1,.3);p(G+'squish-5',S2+80,-7,1.5,.3);vi(77,S2+84,-14)
# 3
for i in range(3): step(S3+3+i*7.5,-3,.4-.1*i,.9);ba((41,44,46)[i],S3+3+i*7.5,-5)
for i in range(3): wah(S3+27+i*5,-8,(.9,.82,.9)[i],3,.1)
wah(S3+42,-9,.75,4,.1);hick(S3+48,1,-.2,.9,1.);p(I+'impactSoft_heavy_003',S3+66.5,-1,1.,.1);step(S3+67,-5,.1);p(I+'impactSoft_medium_001',S3+72,-9,1.7,.1);p(G+'pop-5',S3+74,-12,1.2,.1)
for i,n in enumerate((65,69,72,77)): vi(n,S3+82+i*2,-10)
vi(84,S3+89,-6);p(I+'impactBell_heavy_000',S3+89,-14,2.1,.1)
# 4
lied(S4+2,0,6,-15);p(U+'glass_006',S4+4,-13,1.);p(I+'impactGlass_light_002',S4+16,-10,1.2)
for i in range(7): p(G+'bubbles-3',S4+22+i*4,-9,1.1+.06*i,-.2);p(F+'drip-2',S4+24+i*4,-15,1.1+.08*i,-.2,cut=4)
p(Q+'cloth4',S4+56,-13,1.1,.2);[p(G+'clock_tick-1',S4+58+i*5,-13,1.,.4) for i in range(3)]
hick(S4+72,1,-.3,.88,.7);p(G+'splash-1',S4+73.6,2,1.,.2);p(G+'splash-4',S4+74,1,.9,.2);p(G+'splash-5',S4+76,-6,1.,.2)
for i,f in enumerate((86,92,99,105,111)): p(F+'drip-2',S4+f,-9-i,1.+.1*(i%3),.2,cut=6)
ton(60,S4+88,6,-13);ton(59,S4+96,9,-13);p(G+'pop-5',S4+99,-11,1.3,.2)
# 5
for i,f in enumerate((10,19,28)): p(I+'impactWood_medium_002',S5+f,-8,1.4,.1);ba((41,42,43)[i],S5+f,-6)
p(G+'drumroll-1',S5+16,-15,1.1,0,cut=22,fade=.05,env=(.3,1.));p(G+'pop-5',S5+22,-12,1.5,-.4);p(G+'roar-2',S5+38,2,.8,-.3,cut=40,fade=.5);p(G+'ground_slam-1',S5+40,-2,.8,-.2);p(G+'drum-5',S5+40,-1,.9);p(F+'gasp-2',S5+41,-9,1.1,.2);p(G+'scream-1',S5+44,-15,1.4,.4,cut=9,fade=.1)
for f,n in((54,41),(59,40)): ba(n,S5+f,-6)
vi(77,S5+66,-13);[p(I+'impactSoft_medium_001',S5+71+i*7.8,-12,1.8,-.1) for i in range(3)];[vi(n,S5+70+i*8,-14) for i,n in enumerate((81,79,77,84))];p(G+'pop-5',S5+75,-13,1.2,-.3);p(G+'breath-1',S5+92,-14,.8,-.3)
hick(S5+108,2,-.1,.85,1.);p(G+'spring-5',S5+109,-7,1.3,-.4);p(G+'whoosh-4',S5+110,-5,1.9,-.6)
for i in range(6): wah(S5+129+i*2.4,-15,1.5+.06*(i%2),1.6,.3)
p(U+'drop_002',S5+130,-8,1.1,.1);vi(77,S5+140,-15)
# 6  four pages
for i in range(4): hui(S6+i*10,-11,1.2+.1*i,-.6+.4*i);p(I+'impactPlank_medium_00%d'%i,S6+i*10+4,-4,1.2+.08*i,-.6+.4*i);p(F+'gasp-3',S6+i*10+7,-10,(1.5,.8,1.7,1.)[i],-.6+.4*i,cut=9);ba(41+2*i,S6+i*10+4,-4)
for i in range(14): p(Q+'creak2',S6+40+i*2.5,-19+i*.9,.9+.07*i,-.5+.08*i,cut=4)
for i in range(18): p(U+'tick_001',S6+40+i*2,-15+.3*i,1.+.03*i,0)
hick(S6+76,3,0,.8,1.)
for i in range(4): p(G+'breath-%d'%(1+i%3),S6+79+i*.8,-5,(1.4,.7,1.6,1.)[i],-.6+.4*i,cut=16,fade=.3)
# 7
p(Q+'creak2',S7+8,-6,.6,0,cut=8);p(G+'spring-5',S7+15,0,.8,0);p(G+'ground_slam-1',S7+16,1,1.);hui(S7+17,-2,.6)
for i,n in enumerate((65,69,72,77,81,84)): vi(n,S7+22+i*2.6,-11)
for i in range(7): p(U+'drop_003',S7+38+i*2,-14+i,2.1-.2*i)
p(G+'ground_slam-1',S7+51.5,4,.8);p(I+'impactPlate_heavy_001',S7+52,0,.7);p(I+'impactTin_medium_001',S7+52,-1,.8);p(F+'tire_skid-1',S7+53,-9,.8);p(G+'spring-5',S7+53,-9,.6)
for i,f in enumerate((60,65,68)): p(I+'impactPlate_light_002',S7+f,-7-i*2,1.6,.4)
# 8  no floor
for i,n in enumerate((77,81,84,88,86,84,81,79)): vi(n,S8+2+i*6,-10-.3*i,.4*np.sin(i))
ch=[p(G+'chime-3',S8+2,-15,hz(n)/467.,0,fin=.3) for n in(53,60)];p(F+'gasp-1',S8+6,-12,1.4,-.3);wah(S8+16,-14,1.1,4,0);wah(S8+27,-14,1.2,4,0)
hui(S8+50,-2,.7);p(I+'impactSoft_heavy_000',S8+58,3,.9,.2);p(I+'impactPlank_medium_001',S8+58,1,.9,-.2);p(G+'ground_slam-1',S8+58,2,.9);[p(I+'impactTin_medium_00%d'%(i%4),S8+59+i*2,-7-i,1.2+.1*i,.2*i-.4) for i in range(5)];p(F+'gasp-2',S8+59,-8,.9,.2)
hui(S8+66,-9,1.4,.2);p(G+'squish-3',S8+73,3,.8,.2);p(G+'squish-2',S8+73.5,0,.9,.2);p(G+'splash-4',S8+74,-8,.7,.2);p(U+'drop_002',S8+81,0,1.,.2);p(G+'squish-5',S8+81,-7,1.6,.2);p(U+'drop_002',S8+90,-7,1.2,.2)
# 9  he has had enough
p(G+'pop-5',S9+8,-9,.7);p(F+'tire_skid-1',S9+14,-3,.8);neon(S9+19,-6);p(G+'pop-5',S9+24,-9,.6);ba(29,S9+26,-1);p(Q+'cloth4',S9+40,-8,.6,.1)
for i in range(4): p(Q+'creak3',S9+56+i*8,-7,.55+.03*i,0,cut=9);ba((29,28,27,26)[i],S9+58+i*9,-3)
for f0 in(S9+24,): p(G+'drumroll-1',f0+30,-20,.6,0,cut=40,fade=.4,env=(.2,1.))
# 10 nobody has ever seen his face
for i,(k,r,x) in enumerate(((20,1.8,-.3),(27,1.,0.),(34,.75,.5),(41,1.5,-.6))): p(F+'gasp-3',S10+k,-11,r,x,cut=8);p(U+'drop_003',S10+k,-9,1.6-.25*i,x)
p(G+'airplane-1',S10,-15,.5,0,cut=96,fade=.6,fin=.4,frm=.4)
for i in range(6): p(G+'drum-3',S10+44+i*9,-10-.4*i,.6);p(G+'drum-3',S10+47+i*9,-14-.4*i,.6)                   # a heart, or four
for i in range(6): p(K+'chip-lay-1',S10+50+i*3.4,-24,1.3)
p(U+'drop_002',S10+79,-3,.9,.1);p(U+'drop_002',S10+88,-11,1.3,.1);p(Q+'cloth4',S10+90,-10,.6,.4);p(Q+'creak3',S10+92,-12,.6,.4,cut=8)
for i,f in enumerate((104,108,112,116)): p(G+'pop-5',S10+f,-11,(1.9,1.3,.9,1.6)[i],(-.3,0,.5,-.6)[i])
# 11 quiet
p(G+'clock_tick-1',S11+6,-14,1.,.4);p(G+'clock_tick-1',S11+14,-14,1.,.4);p(G+'pop-5',S11+11,-14,1.4);p(G+'pop-5',S11+21,-14,1.5);p(G+'clock_tick-1',S11+24,-14,1.,.4);vi(77,S11+33,-10);vi(81,S11+36,-10)
for i,k in enumerate((77,81,84,86,84,81,84,89)): vi(k,S11+42+i*6,-9);ba((41,45,48,50,48,45,48,53)[i],S11+42+i*6,-5);be(S11+45+i*6,-15)
for i in range(6): p(G+'clap-1',S11+45+i*7.5,-12,1.+.05*(i%2),.4*(-1)**i)
wah(S11+58,-10,1.2,3);wah(S11+62,-9,1.5,5);p(I+'impactBell_heavy_000',S11+64,-12,2.1)
# 12 oh no
neon(S12+2,-14);lied(S12+4,12,4,-13)
hick(S12+36,3,0,.42,1.);hick(S12+36.5,-3,0,.55);p(I+'impactPlate_heavy_002',S12+37,-3,.8);p(G+'pop-5',S12+44,-9,.6);p(G+'pop-5',S12+54,-10,.7)
# 13 good night
for i,k in enumerate((14,36,58,80,102)): d=-1-1.3*i;hick(S13+k,d,-.6+.32*i,.45+.0*i);p(G+'spring-5',S13+k+1,d-9,.9,-.6+.32*i);p(I+'impactPlate_heavy_001',S13+k+15,d-6,.9,-.6+.32*i);p(G+'ground_slam-1',S13+k+15,d-8,1.1,-.6+.32*i)
for i,(f,n) in enumerate(((2,77),(8,72),(24,81),(30,79),(46,76),(52,74),(68,70),(74,79),(90,77),(96,81))): vi(n,S13+f,-12);i%2==0 and ba((41,36,46,41,36)[i//2],S13+f,-8)
p(U+'glass_001',S13+105,-6,1.3,.4);vi(89,S13+105,-7,.4)
for n,f in((65,120),(69,122),(72,124),(77,126)): vi(n,S13+f,-9)
ba(41,S13+120,-4)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.,.06,.13,.4);print('loudness',lu);print(lv)
