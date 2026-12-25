"""python3 paw_sound.py <folder with the sounds> <silent film> <film with sound>"""
import sys
from foley import *
m=Mix(sys.argv[1],843);p,step,roll,slam=m.p,m.step,m.roll,m.slam;gl=lambda f,db,r=1.,pan=0.,k=0:p(I+'impactGlass_medium_00%d'%k,f,db,r,pan)
# the night: crickets, far, and a clock somewhere. Both stop when she opens her eyes and come back when she's a cat
for f in(0,300): pass
p(G+'crickets-1',0,-27,.9,.3,cut=192,fade=1.2,fin=.5,bed=True);p(G+'crickets-4',560,-27,.95,.3,fade=1.5,fin=2.5,bed=True)
for i,f in enumerate(range(6,190,24)): p(G+('clock_tick-3','clock_tick-4')[i%2],f,-25,.8,.6)
# A
p(Q+'cloth4',7,-14,1.,-.5);gl(11,-9,1.3,-.4,1);roll(11,24,0,516,p0=-.4,p1=.4);step(24,-13,.4,True);gl(24,-13,1.5,.4,3);p(Q+'cloth4',31,-16,1.4,.5);gl(34,-10,1.35,.4,4);roll(34,52,0,516,p0=.4,p1=-.4);gl(52,-14,1.4,-.4,1)
p(Q+'cloth3',58,-9,.9,-.5);p(Q+'creak2',61,-13,.9,-.5);p(G+'whoosh-4',77,-7,1.2,-.4);gl(80,-3,1.1,-.4,0);roll(80,85,0,540,db=-7,p0=-.4,p1=.4)
gl(85,1,1.5,.4,4);p(I+'impactPlate_light_003',85,-2,1.8,.4);p(G+'spring-5',85.5,-10,1.2,.4);p(F+'gasp-1',87,-10,1.7,.5);step(95,-6,.5,True);p(I+'impactSoft_medium_001',95,-6,1.2,.5)
gl(100,-7,1.2,.1,1);gl(106,-12,1.3,.1,3);gl(112,-15,1.4,.05,1);roll(112,130,0,300,db=-17,p0=.05);p(F+'gasp-1',94,-8,1.,-.5)
# B: tiptoe
B=134
for i in range(7): step(B+3+i*6.5-(1 if i%2 else 0),-13,-.5+.08*i,True);p(I+'impactWood_medium_002',B+3+i*6.5,-19,2.4 if i%2 else 2.0,-.5+.08*i)
p(Q+'cloth4',B+40,-14,1.5);gl(B+45,-11,1.4,0,1);p(G+'pop-2',B+47,-14,1.5)
p(G+'bell-2',B+55,-8,.8,.4);p(G+'bell-2',B+57.5,-13,.9,.4);p(G+'sting-1',B+57,-7,1.,.2,cut=60,fade=.6,env=(.5,1.));p(Q+'creak2',B+58,-9,.5,.3);p(G+'drum-5',B+64,-5,.8,0);p(F+'gasp-1',B+66,-9,1.7,-.05);p(G+'pop-5',B+73,-14,.7,.3);p(G+'heartbeat-1',B+62,-8,1.4)
# C
C=212
p(G+'drum-4',C,-2,1.,0);p(F+'gasp-1',C+1,-3,.95);[p(Q+'cloth4',C+5+i*4,-11,1.3) for i in range(4)];p(F+'gasp-2',C+17,-1,.9)
# D: the paw. 238 = its picture 0; the blow from below lies between 274 and 284
D=238
p(G+'roar-5',D,-9,.7,.4);[p(Q+'drawKnife1',D+6+i*1.6,-15,1.+.1*i,.2) for i in range(4)];p(G+'whoosh-3',D+8,-20,.8,.1,cut=16,frm=1.6)
slam(D+20.5,2,.05);p(F+'gasp-1',D+17,-9,1.8,0)
[step(D+18+i*2,-13,.05+.1*i,True) for i in range(5)];p(F+'gasp-2',D+33,-10,1.7,.3)
p(G+'whoosh-1',D+35,-3,.9,0,cut=11,env=(.2,1.2));p(G+'roar-5',D+36,-8,.8,0,cut=10)
slam(D+45.5,2,.35);[step(D+43+i*2,-13,.3-.12*i,True) for i in range(6)]
p(G+'whoosh-4',D+62,-2,.65,.4);[p(I+'impactPlank_medium_00%d'%(i%5),D+64+i*1.2,-11,1.3+.05*i,.6-.08*i) for i in range(8)];[p(Q+'drawKnife2',D+64+i*3,-17,.8,.4-.2*i) for i in range(3)];p(G+'spring-3',D+66,-9,1.3,0)
[step(D+60+i*4.5,-5,-.7+.09*i) for i in range(5)];p(F+'gasp-3',D+62,-9,1.1,-.4,cut=12)
p(Q+'cloth2',D+79,-3,1.,-.2);p(G+'pop-2',D+80,-7,1.,-.2);[step(D+82+i*3.4,-4,-.25-.09*i) for i in range(6)]
slam(D+89.5,3,-.35)
# E
E=337
p(G+'whoosh-1',E,-12,.8,.3,cut=16,env=(1.,.2));[step(E+i*3,-10,.7-.15*i) for i in range(5)];p(I+'impactSoft_heavy_002',E+15,-4,1.1,-.1);p(G+'breath-2',E+17,-7,.8,-.1)
for f,d,x in((31,-1,.2),(47,1,0.),(63,3,-.15)): slam(E+f,d,x);p(F+'gasp-1',E+f+1,-8-d,1. if f!=47 else 1.7,-.3)
p(Q+'cloth3',E+70,-7,.6,.2);p(G+'whoosh-4',E+71,-13,.5,.3)
p(G+'roar-2',E+84,-8,.62,.2,cut=48,fade=.8,fin=.4,env=(1.,.7));p(G+'drum-5',E+93,-3,.8,.1)
p(Q+'creak3',E+102,-11,.6,.1);p(Q+'creak1',E+108,-8,.55,.1)
for f in(106,125,142): p(G+'heartbeat-1',E+f,-3-(f>140)*5,1.05)
for i in range(13): p(I+'impactGlass_light_00%d'%(i%5),E+109+i*1.7,-23,1.7,-.2)
gl(E+132,-10,1.5,-.2,1);gl(E+137.5,-5,1.2,-.2,4);gl(E+140,-13,1.3,-.2,3);roll(E+140,E+166,0,560,db=-8,p0=-.2,p1=.05,every=46);p(G+'chime-2',E+138,-15,1.2,.1)
# F
S=503
gl(S+9,-4,1.2,0,0);p(I+'impactSoft_medium_001',S+8.5,-8,1.3);roll(S+10,S+22,0,900,db=-9,ease=1.,p0=.1,p1=.9)
for i in range(6): p(I+'impactSoft_heavy_00%d'%(i%5),S+12+i*3.2,-9-i*2,1.25,.3+.1*i)
[p(G+'bell-2',S+11+i*2.6,-13-i*1.6,.85+.05*(i%2),.3+.1*i) for i in range(6)]
roll(S+34,S+60,0,1000,db=-13,p0=.7,p1=-.3,every=48);gl(S+60,-9,1.4,-.35,1);step(S+60,-18,-.35)
p(G+'whoosh-4',S+68,-14,.7,.2);p(I+'impactSoft_heavy_001',S+77,-3,1.1,.25);p(G+'bell-2',S+77,-9,.85,.25);p(G+'bell-2',S+80,-14,.95,.25);p(F+'gasp-1',S+78,-8,1.05,-.4)
p(G+'cat-2',S+88,-3,1.08,.25)
[p(I+'impactSoft_medium_00%d'%(i%5),S+105+i*6.3,-13,1.2,.1) for i in range(6)]
p(G+'pop-4',S+106,-13,1.2,-.4);p(Q+'cloth2',S+119,-10,1.,-.4);p(G+'breath-1',S+121,-12,.8,-.4);p(Q+'cloth4',S+137,-14,1.,-.4);gl(S+150,-8,1.3,-.3,0);roll(S+150,S+168,0,560,db=-12,p0=-.3,p1=.05)
# G
Z=671
for i,(a,b,d) in enumerate(((6,30,-1),(46,66,1),(70,92,-1),(106,126,1))): x=-.35*d*-1;gl(Z+a,-12,1.25 if d>0 else 1.05,-.35 if d>0 else .1,i%4);roll(Z+a,Z+b,0,290,db=-16,p0=-.35 if d>0 else .1,p1=.1 if d>0 else -.35,every=44)
p(I+'impactSoft_medium_001',Z+6,-11,1.2,.1);p(I+'impactSoft_medium_003',Z+70,-11,1.2,.1)
for f in(30,92): p(G+'pop-2',Z+f-3,-14,1.6,.15);step(Z+f+7,-15,.15,True)
p(F+'snore-1',Z+14,-9,1.25,.25,frm=.7,cut=76,fade=.5,fin=.3);p(F+'snore-1',Z+88,-8,1.25,.25,frm=.7,cut=80,fade=.9,fin=.3)
p(G+'cat-1',Z+112,-17,.9,.25);p(G+'bell-2',Z+132,-18,.8,.2)
lu,lv=m.out(sys.argv[2],sys.argv[3],-17.,.09,.2,.62);print('loudness',lu);print(lv)
