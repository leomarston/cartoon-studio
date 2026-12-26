"""python3 capture_sound.py <folder with the sounds> <silent film> <film with sound>
What he shouts at her is a trumpet, cut into syllables. What she says is an owl"""
import sys
from foley import *
N=1042;m=Mix(sys.argv[1],N,8);p,step=m.p,m.step;R=m.R
A,B_,C,D,E,F_,H,J,L_=0,154,220,362,474,586,708,820,904
# a morning: a street far down, birds
for f in(0,300,600): p(F+'traffic-1',f,-33,1.,0,cut=(340 if f<600 else 304),fade=1.2,fin=1.2 if f else .3,bed=True)
for f,n,d in((4,'bird-5',-20),(60,'bird-3',-26),(150,'bird-1',-28),(262,'bird-5',-25),(470,'bird-3',-24),(560,'bird-1',-27),(700,'bird-5',-26),(812,'bird-3',-24)): p(G+n,f,d,1.,R.uniform(-.7,.7),bed=True)
def groove(f0,n,db=0.):
    for k in range(n):
        f=f0+11*k;p(G+'drum-3',f,-11+db,1.1,0,bed=True);p(F+'tambourine-1',f+5.5,-18+db,1.05,.3,cut=5,bed=True);p(I+'impactWood_medium_002',f+(8.25 if k%2 else 2.75),-15+db,1.9 if k%4<2 else 1.6,-.3,bed=True)
        if k%2: p(G+'drum-1',f+5.5,-14+db,1.,.1,bed=True)
def foot_(f,db,x=0.): p(I+'footstep_carpet_00%d'%R.randrange(5),f,db,1.05*R.uniform(.95,1.05),x);p(I+'impactPlate_light_00%d'%R.randrange(5),f,db-11,1.9,x)
def coo(f,db=-5.,r=1.12,x=.3,c=26): p(F+'owl-2',f,db,r,x,cut=c,fade=.12,frm=.08)
def peep(f,db=-9.,r=2.3,x=.2): p(F+'duck-1',f,db,r*R.uniform(.95,1.06),x);p(F+'duck-1',f+2.4,db-4,r*1.12,x)
def wah(f,db,r,l=2.6,x=-.25): p(F+'trumpet-1',f,db,r,x,cut=l,frm=R.choice((.12,.35,.62,.9,1.2)),fade=.02,fin=.012,tv=True)
# 1
groove(0,7,-2);[foot_(i*11,-9,-.1) for i in range(7)]
p(Q+'cloth3',80,-13,.8);p(G+'breath-3',83,-12,.95,0,cut=16,fade=.3,fin=.1);p(G+'wing_flap-2',91,-8,.8,.4);p(G+'wing_flap-2',95,-5,.75,.3);p(G+'wing_flap-2',99,-3,.72,.25);p(G+'whoosh-4',96,-8,.7,.2)
p(G+'ground_slam-1',103.6,1,.9,.3);p(I+'impactSoft_heavy_001',104,0,.9,.3);p(I+'impactPlate_heavy_001',104,-7,1.,.3);p(F+'gasp-1',106,-5,1.,-.2);foot_(112,-8,-.2)
p(Q+'creak3',130,-14,.7);coo(142,-6)
# 2
S=B_
p(Q+'cloth2',S+3,-12,1.,.3);p(G+'pop-5',S+12,-14,1.2,.3);p(G+'pop-5',S+19,-14,1.4,.3);coo(S+13,-12,1.3,.3,9);p(G+'whoosh-4',S+25,-8,1.5,.1);p(G+'pop-2',S+28.5,0,1.1,0);p(I+'impactTin_medium_000',S+28.5,-5,1.3,0);p(Q+'cloth2',S+31,-8,1.2,.3)
for f in(44,50,55.5): p(I+'impactSoft_medium_001',S+f,-10,1.4,-.1)
p(F+'gasp-1',S+57,-3,1.05,-.2)
# 3
S=C
p(Q+'cloth4',S+5,-11,1.2,-.3);p(Q+'cloth4',S+21,-11,1.3,-.3);p(Q+'cloth4',S+39,-12,1.2,-.3);p(Q+'cloth4',S+55,-11,1.3,-.3)
for f,r,l in((8,.80,3),(12,.92,2.4),(15,.84,4),(23,.95,3),(27,1.05,5),(40,.86,2.4),(43,.86,2.4),(46,.98,4.6),(57,.92,3),(61,1.08,6)): wah(S+f,-13,r,l)
coo(S+66,-9,1.25,.3,14);[p(G+'pop-5',S+f,-15,1.1,.3) for f in(9,26,43)]
p(G+'breath-2',S+79,-8,.8,-.2)
for i in range(11): wah(S+86+i*3,-7+(.25*i if i<8 else 1),(.74,.98,.82,1.12,.9,1.2,.84,1.06,1.26,.92,1.3)[i],2.8,-.2+.04*i);i%2==0 and step(S+87+i*3,-9,-.25)
coo(S+109,-2,1.1,.3,20)
p(I+'impactTin_medium_002',S+118.6,-3,1.2,.1);p(I+'impactTin_medium_000',S+125.6,-8,1.35,.1);p(Q+'cloth2',S+128,-6,1.2);p(G+'whoosh-4',S+127,-9,1.2);p(I+'impactSoft_heavy_002',S+132,-1,1.,.2);p(I+'impactTin_medium_003',S+132,-3,.9,.2);p(I+'impactSoft_heavy_000',S+136,-4,1.1,-.1);p(F+'gasp-2',S+137,-9,.95,-.1)
# 4
S=D
for i in range(8): p(Q+'cloth%d'%(1+i%4),S+2+i*4.4,-13,1.2,-.1);p(I+'footstep_carpet_00%d'%(i%5),S+i*4.4,-13,1.5,-.1)
p(F+'tire_skid-1',S+6,-20,1.6,-.1);p(F+'gasp-2',S+20,-11,.85,-.2);coo(S+14,-13,1.35,.3,8);p(G+'whoosh-4',S+31,-9,1.1,.2);p(G+'pop-1',S+37,-5,1.,.1);p(G+'whoosh-4',S+38,-6,.9,.1);p(F+'gasp-1',S+42,-6,1.15,0)
for i in range(4): p(Q+'creak2',S+45+i*5,-16,1.1+.1*(i%2),0,cut=5)
for i in range(6): p(G+'whoosh-4',S+62+i*4,-7+i*.4,1.35+.05*(i%2),(-.3,.3)[i%2]);p(Q+'cloth1',S+62+i*4,-10,1.3,(-.3,.3)[i%2]);p(I+'impactTin_medium_001',S+64+i*4,-16,1.4)
p(G+'spring-5',S+85,-8,1.1,0);p(G+'scream-1',S+86,-12,1.35,-.3,cut=17,fade=.1);p(G+'whoosh-4',S+90,-8,.8,-.5)
p(G+'leaves-1',S+103,1,1.,-.5);p(I+'impactSoft_heavy_003',S+104,-2,1.,-.5);p(G+'twig_snap-1',S+103,-4,.9,-.5);p(G+'leaves-3',S+108,-8,1.,-.5)
# 5
S=E
coo(S+2,-20,1.1,.6,14);p(G+'leaves-3',S+6,-3,1.2,-.2);p(G+'pop-3',S+8,-6,2.);p(F+'gasp-2',S+16,-12,.8,-.2);wah(S+22,-14,.72,5);p(G+'leaves-5',S+30,-16,1.)
groove(S+44,6,-4);[foot_(S+44+i*7.5,-10,.1) for i in range(9)];coo(S+70,-14,1.15,.3,12)
# 6
S=F_
p(Q+'cloth3',S+8,-13,.9,-.2);[peep(S+f,-10) for f in(3,8,13)];p(G+'leaves-3',S+20,-17,1.3,.2);p(I+'impactTin_medium_002',S+33,-4,1.25,.15);p(I+'impactTin_medium_000',S+37,-10,1.5,.15);[p(I+'impactTin_medium_001',S+f,-16,1.6,.15) for f in(50,53,56)]
p(G+'pop-4',S+57,-12,1.6,.15);peep(S+62,-4);peep(S+68,-8);coo(S+66,-11,1.2,-.3,14)
p(G+'leaves-5',S+76,-15,1.,-.2);wah(S+79,-15,.74,4);p(F+'gasp-1',S+85,-9,1.1,0);p(G+'breath-3',S+98,-9,.85,0,cut=20,fade=.4,fin=.1)
# 7
S=H
for i in range(4): step(S+i*5+1,-12,-.2)
p(Q+'cloth4',S+22,-13,1.1);[p(I+'impactTin_medium_001',S+f,-12,1.4,.2) for f in(29,33)];peep(S+38,-6);p(G+'pop-4',S+44,-3,1.1,.1);p(F+'gasp-2',S+45,-5,1.15,0);p(G+'pop-2',S+54,-6,1.2,.1);p(G+'breath-1',S+58,-10,.8)
p(Q+'cloth2',S+58,-13,1.,-.3);p(G+'paper-2',S+64,-9,1.4,-.3);coo(S+60,-13,1.3,-.3,8);p(G+'whoosh-4',S+70,-10,1.4,0);p(G+'pop-2',S+75,-4,.9,0);p(G+'spring-3',S+76,-13,1.2);coo(S+92,-9,1.12,-.3,20);peep(S+100,-6)
# 8: all in step
S=J
groove(S,8,1);[foot_(S+i*11,-9,-.4) for i in range(8)];[p(I+'footstep_carpet_00%d'%(i%5),S+i*11+1,-9,.7,.1) for i in range(8)];[peep(S+5+i*22,-10,2.3,.5) for i in range(4)];coo(S+8,-11,1.2,.1,10);coo(S+52,-11,1.2,.1,10)
# 9: he has a few of those
S=L_
p(F+'tambourine-1',S,-15,1.,0);p(Q+'cloth4',S+17,-11,1.,-.2)
for i,f in enumerate((25,27,28.6,30.4,33,37,40.5)): p(I+'impactTin_medium_00%d'%(i%5),S+f,-4-1.4*i,1.1+.09*(i%4),-.4+.05*i);p(K+'chips-handle-%d'%(3+i%2),S+f,-13-i,.9,-.4)
p(Q+'cloth3',S+40,-13,1.1,-.1);p(I+'impactTin_medium_000',S+52,-1,1.2,0);p(I+'impactPlate_light_003',S+52,-8,1.7,0)
for f in(18,44,66,82,94): p(G+'pop-5',S+f,-16,1.6 if f<90 else .9,.35)
p(Q+'creak3',S+112,-16,.6,-.1);p(I+'impactTin_medium_002',S+121,-8,1.3,-.5);p(I+'impactTin_medium_001',S+124,-12,1.45,-.5);p(I+'impactTin_medium_002',S+128,-17,1.5,-.5)
lu,lv=m.out(sys.argv[2],sys.argv[3],-16.5,.055,.12,.45);print('loudness',lu);print(lv)
