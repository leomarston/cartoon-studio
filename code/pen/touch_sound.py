"""python3 touch_sound.py <folder with the sounds> <silent film> <film with sound>
The music is water: one drop, played faster for a high note and slower for a low one. Every bubble brings the tune, every pop cuts it off"""
import sys
from foley import *
U='interface-sounds/';N=1236;m=Mix(sys.argv[1],N,8);p,step=m.p,m.step;R=m.R
A,B_,C,D,E,F_,H,J,L_,O,P_=0,126,184+4,246,342,428,584,720,876,1002,1152
hz=lambda n:440*2**((n-69)/12.)
def dr(n,f,db=-10.,pan=0.): p(U+'drop_003',f,db,hz(n)/738.,pan)                                   # a drop
def gl(n,f,db=-18.,pan=.1): p(U+'glass_001',f,db,hz(n+12)/1917.,pan)                             # its shine
def ch(n,f,db=-22.,pan=0.,fin=.02): p(G+'chime-3',f,db,hz(n)/467.,pan,fin=fin)                   # what stays in the room
def tune(f0,st,L,db=-10.,pan=0.):
    for i,n in enumerate(L):
        if n: dr(n,f0+i*st,db,pan);gl(n,f0+i*st,db-9,pan)
def pop_(f,db=0.,x=.2,r=1.): p(G+'pop-2',f,db,1.15*r,x);p(G+'pop-4',f,db-4,.9*r,x);p(G+'splash-4',f+.6,db-11,1.7*r,x)
def ping(f,k,db=-4.,x=0.): p(U+'pluck_002',f,db,.80*2**(k/12.),x);p(I+'impactTin_medium_000',f,db-6,1.9*2**(k/12.),x)
def tip_(f,db=-14.,x=0.): p(I+'footstep_carpet_00%d'%R.randrange(5),f,db,1.7*R.uniform(.94,1.06),x);p(I+'impactPlate_light_00%d'%R.randrange(5),f,db-7,2.3,x)
def wet_(f,db=-14.,x=0.): p(G+'squish-%d'%R.choice((1,5)),f,db,1.5*R.uniform(.9,1.1),x,cut=4);p(I+'footstep_carpet_00%d'%R.randrange(5),f,db-3,1.5,x)
# the room: a tap that doesn't quite close, foam that whispers
for f in range(0,1140,104): p(F+'drip-1',f+R.uniform(0,30),-25,R.uniform(.9,1.1),R.uniform(-.8,.8),cut=10,bed=True)
for f in range(0,1140,100): p(G+'bubbles-1',f,-39,.9,.4,fade=.5,fin=.5,bed=True)
# 1
for i in range(8): tip_(1+i*7.5,-11,-.3+.03*i)
tune(3,7.5,(74,78,81,78,74,78,81),-15,-.2)                        # she hums it herself
for f,n in((16,93),(27,90),(38,86),(50,81)): dr(n,f,-14,.35);ch(n-12,f,-27,.35)
p(F+'tire_skid-1',54,-19,1.9,0,cut=9);p(F+'gasp-1',57,-9,1.6,0)
p(Q+'cloth2',69,-17,1.5);ch(74,70,-19);ch(78,72,-22)
tune(84,8,(86,None,90,None,93),-14,.1);p(Q+'cloth3',85,-19,1.5);p(Q+'cloth3',101,-19,1.6);p(F+'gasp-3',110,-16,1.7,0,cut=8)
# 2
S=B_
ch(62,S,-15,0,.3);ch(69,S+2,-18,.2,.3);tune(S+6,8,(81,None,86,None,90,None),-12)
for f in(15,35): p(G+'pop-5',S+f,-19,1.7)
p(Q+'cloth4',S+41,-15,1.4,.3);tune(S+44,6,(81,86,90),-12)
# 3
S=C
pop_(S+5,3,.2);p(F+'gasp-2',S+6,-6,1.65,-.1);[p(F+'drip-2',S+9+i*3,-14-i*2,1.3+.15*i,.1*i,cut=4) for i in range(4)]
p(G+'pop-5',S+26,-14,1.3);p(Q+'cloth2',S+26,-16,1.5);p(I+'impactWood_medium_002',S+43,-9,1.7);dr(54,S+44,-9)
# 4
S=D
tune(S+2,6,(93,90,86,81),-15,.3);p(G+'pop-5',S+6,-15,1.7)
dr(86,S+14,-7);gl(86,S+14,-11);p(U+'drop_003',S+17,-9,1.7)
p(G+'breath-3',S+22,-7,1.5,0,cut=10,fin=.15,fade=.08);p(Q+'creak3',S+29,-14,1.6,0,cut=8)
for i in range(5): tip_(S+38+i*7,-12,-.1);dr((66,67,69,70,71)[i],S+34+i*7,-12);
for i in range(5): p(Q+'creak2',S+69+i*1.4,-25+i,1.7+.1*i,0,cut=3)
ping(S+74.6,7,0,.1);pop_(S+77,3,.2,1.05);p(F+'gasp-2',S+79,-8,1.6);dr(54,S+89,-9);p(I+'impactWood_medium_002',S+88,-10,1.6)
# 5: three pages, slammed on the table
S=E
for i,a in enumerate((0,20,40)):
    p(G+'whoosh-4',S+a-3,-10,1.3+.1*i,(-.6,0,.6)[i]);p(I+'impactPlank_medium_00%d'%(1+i),S+a+3,-4,1.1,(-.6,0,.6)[i]);p(G+'drum-5',S+a+3,-8,1.2,(-.6,0,.6)[i],cut=10)
    for k in range(3): p(G+'drum-3',S+a+3+k*5,-13,1.2+.1*k,0);p(F+'tambourine-1',S+a+5.5+k*5,-20,1.1,.2,cut=4)
    pop_(S+(17,37,57)[i],2,(-.6,0,.6)[i],1.+.08*i)
[tip_(S+3+i*4,-12,-.6) for i in range(3)];p(Q+'cloth4',S+15,-11,1.4,-.6);tune(S+23,4,(81,83,81),-13);p(F+'gasp-1',S+38,-9,1.7,0);tune(S+42,4,(86,85,86,None),-14,.6);p(F+'gasp-3',S+58,-8,1.6,.6)
for i,f in enumerate((65,68,71)): p(I+'impactWood_medium_002',S+f,-4,(1.9,1.7,1.35)[i],(-.6,0,.6)[i]);dr((66,62,54)[i],S+f,-9,(-.6,0,.6)[i])
# 6
S=F_
ch(59,S,-19,0,.4);dr(66,S+3,-14);dr(62,S+12,-15);p(G+'breath-1',S+16,-11,1.4);dr(59,S+23,-13)
p(F+'drip-4',S+27,-14,1.4);p(G+'squish-5',S+33,-7,1.6,0);p(G+'pop-5',S+43,-14,1.4)
p(G+'whoosh-4',S+44,-7,.62,0,fin=.12);p(F+'gasp-1',S+53,-6,1.7)
p(G+'splash-4',S+57.6,3,.75);p(G+'squish-3',S+58,1,.8);p(I+'impactSoft_heavy_001',S+57.7,4,.9);p(G+'splash-1',S+58,-1,.9);p(G+'squish-2',S+62,-8,1.);p(G+'bubbles-1',S+62,-14,1.,0,cut=80,fade=.8)
for i in range(4): p(G+'pop-4',S+68+i*4.5,-17-i,1.4+.2*i,(-.3,.3)[i%2])
p(G+'spring-3',S+84.5,-7,1.5);p(G+'squish-4',S+92,-4,1.2);p(G+'squish-5',S+100,-10,1.1)
p(G+'pop-5',S+107,-13,.9);p(G+'squish-1',S+117,-6,1.1);p(G+'splash-4',S+122,-12,1.3);[p(F+'drip-2',S+f,-15,1.1+.1*i,.1,cut=5) for i,f in enumerate((127,134,142,149))]
p(G+'breath-1',S+143,-8,1.35);dr(57,S+146,-11)
# 7
S=H
for f,n in((3,93),(9,90),(15,86),(21,81),(27,78),(33,74),(39,69)): dr(n,S+f,-15,.2)
p(F+'gasp-1',S+9,-5,1.7);p(G+'squish-5',S+21,-10,1.5);p(Q+'cloth3',S+20,-13,1.4);p(Q+'creak2',S+32,-20,1.6,0,cut=9)
dr(62,S+44,-2);dr(69,S+51,-9);dr(74,S+57,-14);p(G+'spring-3',S+44,-17,1.9)
p(G+'pop-5',S+62,-12,1.7);p(G+'pop-5',S+74,-14,1.9);p(F+'gasp-3',S+76,-13,1.75,0,cut=9)
tune(S+82,5.5,(74,78,81,86,90),-13);p(Q+'cloth2',S+92,-17,1.5);ch(74,S+106,-14);ch(81,S+108,-17);p(G+'laugh-1',S+121,-17,1.9,0,cut=14,fade=.1)
# 8: the waltz. six bars of 26 pictures
S=J;b=26/3.
BASS=(50,55,57,59,57,50);CH=((66,69),(67,71),(67,73),(66,71),(67,73),(66,69))
MEL=((78,81,86),(83,None,79),(76,79,85),(81,None,78),(79,76,85),(86,None,90))
for k in range(6):
    f=S+k*26
    dr(BASS[k],f,-3);p(I+'impactSoft_medium_001',f,-13,.8);ch(BASS[k]+12,f,-21,0,.03)
    for j in(1,2):
        if k<5: [dr(n,f+j*b,-14,(-.35,.35)[i]) for i,n in enumerate(CH[k])];p(F+'tambourine-1',f+j*b,-23,1.2,.3,cut=4)
    for j,n in enumerate(MEL[k]):
        if n: dr(n,f+j*b,-6,.1);gl(n,f+j*b,-13,.15);ch(n-12,f+j*b,-24,.1);(k in(1,3)) and j==0 and dr(n+3 if k==1 else n-2,f+b*1.5,-10,.1)
for i in range(11): wet_(S+i*5.2,-17,.3*np.sin(i))
wet_(S+63,-8);p(G+'whoosh-4',S+64,-15,1.3);wet_(S+86,-5);p(G+'splash-4',S+86,-13,1.5)
[p(G+'whoosh-4',S+93+i*7,-20,1.6+.05*i,(-.3,.3)[i%2]) for i in range(5)];wet_(S+128,-8);p(G+'pop-5',S+139,-13,1.9);ch(74,S+139,-15);ch(81,S+139,-18)
# 9
S=L_
tune(S+2,8.7,(78,81,86,83),-15);ch(62,S,-22,0,.3)
ping(S+32,0,-2,-.1);p(G+'pop-5',S+36,-13,1.7)
tune(S+47,6,(79,76),-17);ping(S+59.4,2,-1,-.2);p(F+'gasp-3',S+63,-12,1.7,0,cut=8);ping(S+68.4,4,0,-.3);p(F+'gasp-1',S+73,-6,1.7)
for i,f in enumerate((77.4,84.4,90.6,95.2)): ping(S+f,(5,7,8,10)[i],-1,-.2)
dr(66,S+80,-14);dr(65,S+88,-14);dr(62,S+95,-13)
for i,f in enumerate((99,101.4,103.4,105,106.4,107.8,109.4,111.6,114)): ping(S+f,11+i,-7-.4*i,R.uniform(-.3,.3))
p(G+'breath-2',S+107,-7,1.5,0,cut=8);tune(S+108,4.5,(74,78,81,86),-11,.1);ch(62,S+108,-15)
# 10
S=O
for f,n in((2,90),(9,86),(16,83),(23,81),(30,78)): dr(n,S+f,-13,-.1);ch(n-12,S+f,-27)
p(F+'gasp-1',S+26,-9,1.,-.2);p(Q+'cloth4',S+39,-12,1.1,-.2);p(G+'laugh-2',S+42,-19,1.1,-.2,cut=10,fade=.1)
for i in range(6): p(Q+'creak2',S+49+i*2.6,-22+i,1.+.06*i,-.2,cut=4);dr(66+i,S+49+i*2.6,-15+i*.6,-.1)
p(I+'impactWood_medium_002',S+66,-5,1.2,-.2);dr(54,S+77,-9,.4);p(G+'pop-5',S+77,-15,1.5,.4);p(Q+'cloth3',S+89,-13,1.1,-.2)
[p(F+'trumpet-1',S+92+i*2.4,-22,(1.5,1.68,1.9,1.68)[i],-.2,cut=2.2,frm=.35,tv=True) for i in range(4)]
dr(74,S+103,-14);dr(71,S+109,-14);p(U+'drop_003',S+114,-9,1.2,-.1);p(F+'gasp-2',S+113,-13,.95,-.2)
pop_(S+124,4,-.1);p(F+'gasp-1',S+130,-7,1.05,-.2);p(Q+'cloth2',S+129,-10,1.2,-.2)
# 11
S=P_
p(F+'drip-1',S+6,-15,1.,.3,cut=10);p(Q+'creak3',S+14,-9,.8);dr(50,S+15,-8);p(Q+'drawKnife2',S+24,0,1.1);p(G+'spring-5',S+25,-13,1.6);p(I+'impactPlate_heavy_001',S+25,-9,1.5)
for i,f in enumerate((34,37.5,41,44,46.6,48.8,50.6,52)): p(G+'drum-5',S+f,-9+i*1.1,.9+.05*i,0,cut=5);tip_(S+f,-9+i)
p(G+'whoosh-4',S+44,-1,.7,0);p(G+'scream-1',S+48,-5,1.3,-.1,cut=8,fade=.03,env=(.4,1.))
dr(86,S+72,-9);gl(86,S+72,-13)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.5,.15,.30,.45);print('loudness',lu);print(lv)
