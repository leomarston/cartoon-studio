"""snd_shh2.py: bedtime. A lullaby that goes out, comes back, and stays. python3 snd_shh2.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon']
from snd_kit import *
import numpy as np
from snd_shh import snore
from shh2 import OUTT,EYES,POV,BACK,UP,HIT,GHOST,BUMP,E1,E2,PULL,PROUD,CREAK,CLING,DOWN,GO,ALONE,RET,SIT,OPEN,FACE,ALL,NIGHT,SHUTM,POPEYE,REOP,END
N=END
def music():
    from snd2d import I;I.update(tk=(0,116,0.,1.25,.25))
    b=Band('shh2',N);n,seq,ch=b.n,b.seq,b.ch
    for f,p in((4,'E3 B3'),(14,'G3 D4'),(24,'A3 E4')): seq('stk',f,.01,'+'.join(p.split()),80,6.);n('tk',f,4,'E2',64);n('clv',f,1.5,0,46)
    n('hp',46,14,'E4',44);n('kal',48,8,'B4',44);seq('rec',68,1.8,'E5 G5 A5 B5 D6 E6',52,1.8)
    # the lullaby
    T=11.;seq('gt',84,T/2,'E3 B3 E4 G#4 B4 G#4 E4 B3 C#3 G#3 C#4 E4 G#4 E4 C#4 G#3',48,T*1.6);seq('kal',95,T,'E5 r B4 G#4 A4 r G#4',50,T*1.2)
    n('cb',OUTT,24,'E2',60);n('pz',OUTT,4,'Eb3',50)
    # dark
    ch('tr',EYES+4,60,'E4 F4',26);n('clv',190,1.4,1,34);seq('pz',200,12,'F3 E3',46,4.);n('bn',212,10,'Bb2',34);n('cb',226,14,'F2',44)
    n('gong',POV,40,0,40);ch('st',POV+4,30,'E3 F3 Bb3',44);ch('tr',POV+14,22,'E4 Bb4 F5',70);ch('tb',POV+18,14,'E2 Bb2 E3',78);n('tim',POV+16,20,'E2',70)
    ch('tr',BACK,18,'E5 F5',44);n('tk',BACK+17,5,'E2',74);seq('stk',BACK+17,3,'E3 G3 A3',80,3.)
    seq('rec',UP,1.5,'B4 D5 E5 G5',54,1.5);n('tk',UP+12,4,'E2',60)
    for f in(UP+33,UP+41): n('pz',f,4,('A3','Bb3')[f>UP+35],70);n('xy',f,2,'E5',40)
    ch('tr',HIT-20,18,'E4 F4 Bb4 E5',60);n('sus',HIT-14,12,0,60);ch('bs',HIT,5,'E3 Bb3 E4 F4',104);n('jc',HIT,10,0,90);n('tk',HIT,8,'C2',110)
    # a coat goes for a walk
    S=6.
    for k in range(9): f=GHOST+k*S;(f<BUMP) and (n('tu',f,3,('E2','B1','E2','B1','F2','B1','F2','B1','E2')[k],74),n('xy',f+S/2,1.5,('G5','E5','F5','B4')[k%4],52),n('sn',f+S/2,1.5,1,34))
    seq('bn',GHOST,S/2,'E3 G3 Bb3 G3 F3 G3 Bb3 A3 E3 G3 Bb3 G3 F3 E3 D3 C3',66,2.6);n('tk',BUMP,6,'C2',96);n('cui',BUMP+1,8,1,60)
    n('wb',E1+2,1.5,0,46);n('wb',E1+12,1.5,2,46);n('slp',E2,3,0,54);n('cel',E2+8,8,'E6',44);n('slp',PULL-1,3,0,60);seq('fl',PULL,1.2,'E6 D6 C6 B5 A5 G5',46,1.3)
    ch('st',PULL+8,18,'E4 G4',30);seq('stk',PROUD+1,2.5,'E4 B4',84,6.);n('clv',PROUD+10,1.5,0,40);ch('bs',CLING,3,'E4 F4 B4',84);seq('xy',CLING,1.2,'E5 F5 G5 A5 B5',70,1.3)
    n('hp',556,12,'E4',42);n('pz',DOWN,4,'B3',46)
    # she goes. he waits
    for f in(GO+14,GO+30): n('tk',f,5,'E2',66)
    n('cb',GO+36,40,'E2',36);seq('kal',ALONE+6,16,'E5 B4',34,16.);ch('tr',ALONE+8,30,'E4 F4',22)
    n('tk',RET,8,'C2',90);n('gong',RET,16,0,30);n('tk',SIT,8,'C2',90);n('cb',SIT+6,20,'E2',44);n('wb',SIT+12,1.5,1,40)
    # light
    ch('sus',OPEN-6,1,'0',1) if 0 else n('scr',OPEN-14,16,0,50);seq('hp',OPEN,2.,'E3 B3 E4 G#4 B4 D#5 E5 G#5 B5 E6',66,30.);ch('st',OPEN+4,60,'E4 G#4 B4 E5',46);ch('hn',OPEN+6,40,'E3 B3',40)
    T=12.;f0=FACE-2;seq('oca',f0,T,'B4 E5 G#5 F#5 E5 r C#5 E5 B4 r r r',60,T*.98);seq('gt',f0,T/2,'E3 B3 E4 G#4 B4 G#4 E4 B3 A2 E3 A3 C#4 E4 C#4 A3 E3 E3 B3 E4 G#4 B4 E5 B4 G#4',50,T*1.6);ch('st',f0+4*T,40,'A3 C#4 E4',38);n('tri',FACE+24,6,0,40);n('cel',FACE+24,8,'B6',44)
    seq('cel',ALL,4,'E6 G#6 B6 G#6 E6 F#6 G#6 B6 G#6 F#6 E6 B5',40,12.);ch('st',ALL,44,'E4 G#4 B4 E5 G#5',50);seq('oca',ALL+6,T,'G#5 B5 A5 G#5 F#5 E5',62,T);ch('st',ALL+44,30,'A3 C#4 F#4 A4',44)
    # good night
    T=11.;f1=NIGHT+2;seq('gt',f1,T/2,'E3 B3 E4 G#4 B4 G#4 E4',44,T*1.6);seq('kal',f1+T,T,'E5 B4 G#4',44,T*1.3)
    n('cb',SHUTM+4,18,'E2',44);n('wb',POPEYE,1.5,1,48);seq('hp',REOP,2,'E4 G#4 B4 E5',50,20.)
    f2=REOP+8;seq('gt',f2,T/2,'E3 B3 E4 G#4 B4 E5 B4 G#4 E4 B3 E3',42,T*2);seq('oca',f2+6,T,'E5 B4 G#4 E4',42,T);n('cel',END-20,16,'E6',38);b.save()
def mix():
    k=Kit('shh2',N);P,SR=k.P,k.SR
    for f in range(0,N,150): P(f,OG+'crickets-1',(-30 if f<GO else -26),1.,.4,cut=160,fi=.6,fo=.8)
    for q in range(3): k.raw(4+q*48,snore(SR,.8,False,q),-13,-.4);k.raw(28+q*48,snore(SR,.8,True,q),-17,-.4)
    for f in(4,14,24): P(f,OG+'whoosh-4',-9,1.9,0);P(f+1,RP+'cloth%d'%(1+f%4),-11,1.6,0,cut=6)
    P(46,RP+'cloth2',-15,1.2,0,cut=8);P(68,OG+'whoosh-4',-11,1.6,.1);P(83,IM+'impactSoft_heavy_001',-6,1.2,.2);P(85,RP+'cloth1',-8,.9,.2)
    for a,g in((120,0),(154,4)): k.raw(a,snore(SR,.62,False,a),-8+g,-.4);P(a+14,OG+'breath-3',-6+g,.55,-.4,cut=16);P(a+15,OG+'whoosh-4',-14+g,.6,-.1);P(a+16,OG+'campfire-1',-20+g,1.4,0,cut=10)
    P(142,OG+'pop-1',-19,2.,.2,cut=3);P(166,OG+'pop-1',-19,2.,.2,cut=3);P(OUTT,OG+'spray-1',-14,1.2,0,cut=6);P(OUTT,OG+'pop-4',-8,.8,0);P(OUTT+1,OG+'hiss-2',-20,1.2,0,cut=14)
    for f in(188,191,224,227): P(f,OG+'pop-1',-22,2.4,0,cut=2)
    P(196,RP+'creak3',-13,.7,-.6);P(208,RP+'creak2',-12,.6,.6);P(EYES+20,OG+'heartbeat-1',-9,1.,0);P(EYES+42,OG+'heartbeat-1',-7,1.05,0);P(POV-2,OG+'wind-1' if 0 else OG+'leaves-3',-19,.6,.4,cut=30)
    P(POV+14,RP+'creak1',-7,.5,.3,cut=24);P(POV+16,OG+'roar-3',-15,.6,.3,cut=22);P(POV+16,OG+'whoosh-4',-6,.6,.3)
    for f in(BACK,BACK+7,BACK+14): P(f,OG+'heartbeat-1',-5,1.25,0)
    P(BACK+17,RP+'cloth3',-9,1.4,0);P(UP,OG+'whoosh-4',-8,1.6,.1);P(UP,RP+'cloth1',-7,1.2,.1);P(UP+1,RP+'drawKnife1',-15,1.3,.2);P(UP+12,IM+'impactSoft_medium_001',-6,1.2,.2)
    for f in(UP+33,UP+41): P(f,IM+'footstep_carpet_002',-9,1.6,.2);P(f-5,RP+'creak3',-20,1.4,.2,cut=6)
    P(HIT-20,RP+'cloth2',-12,1.3,.2);P(HIT-10,OG+'whoosh-4',-4,1.5,.2);P(HIT,IM+'impactSoft_heavy_002',1,.9,.3);P(HIT,RP+'cloth4',0,.8,.3);P(HIT+1,IM+'impactWood_heavy_001',-4,1.,.3);P(HIT+4,OG+'spring-1',-14,1.2,.3,cut=12);P(GHOST-1,IM+'impactWood_light_002',-6,.8,.2)
    for q,f in enumerate(range(GHOST,BUMP,3)): P(f,IM+'footstep_carpet_00%d'%(q%5),-10,1.7,.3-.05*q);q%3==0 and P(f,RP+'cloth%d'%(1+q%4),-14,1.1,.3-.05*q,cut=8)
    P(BUMP,IM+'impactSoft_heavy_000',0,.9,-.1);P(BUMP,OG+'spring-5',-6,.8,-.1,cut=16);P(BUMP,'squeak_toy_03',-8,.7,-.1,cut=8);[P(f,IM+'impactWood_light_00%d'%(q%5),-25,2.6,0,cut=2) for q,f in enumerate(range(BUMP+8,PULL,3))]
    P(E1,OG+'squish-1',-14,1.5,-.3,cut=5);P(E1+10,OG+'squish-1',-14,1.7,-.2,cut=5)
    for a in(E2-5,PULL-6): P(a,OG+'whoosh-4',-7,1.8,-.1);P(a+5,OG+'squish-3',-3,1.2,0);P(a+13,OG+'pop-4',-11,.9,-.2)
    P(PULL,RP+'cloth4',-5,1.1,0);[P(f,IM+'impactWood_light_001',-24,2.8,0,cut=2) for f in range(PULL+5,PROUD-6,3)];P(PROUD,OG+'whoosh-4',-12,1.8,0);P(PROUD+3,RP+'cloth2',-11,1.5,0,cut=6)
    P(CREAK-2,RP+'creak1',-7,.7,.5);P(CLING,OG+'whoosh-4',-7,1.7,0);P(CLING+7,IM+'impactSoft_medium_004',-4,1.1,-.1);P(CLING+7,'squeak_toy_02',-14,1.2,-.1,cut=4);P(556,OG+'squish-1',-15,1.4,-.2,cut=5);P(DOWN+9,IM+'impactSoft_medium_002',-8,1.3,0)
    P(GO+4,OG+'spring-2',-13,.7,-.3,cut=10);P(GO+8,RP+'doorOpen_2',-6,1.1,-.6);P(GO+14,OG+'ground_slam-1',-3,.9,-.4);P(GO+18,OG+'spring-2',-14,.75,-.5,cut=10);P(GO+30,OG+'ground_slam-1',-4,.95,-.6);P(GO+31,OG+'leaves-2',-14,1.,-.7)
    for f in(ALONE+4,ALONE+22): P(f,OG+'heartbeat-1',-9,1.1,0)
    P(ALONE+10,OG+'frog-1',-19,1.,-.8);P(ALONE+18,OG+'squish-3',-21,1.4,-.7);P(ALONE+25,OG+'squish-3',-21,1.6,-.7);P(ALONE+32,OG+'squish-3',-20,1.3,-.7)
    P(RET,OG+'ground_slam-1',1,.9,-.5);P(RET,IM+'impactSoft_heavy_000',1,.8,-.5);P(RET+8,OG+'spring-2',-12,.7,-.4,cut=10);P(SIT,OG+'ground_slam-1',1,.95,-.2);P(SIT,OG+'squish-2',-6,.8,-.2);P(SIT+9,OG+'squish-1',-15,1.4,-.2,cut=5);[P(f,OG+'fly-1' if 0 else 'switch_click_03',-26,2.4,-.2,cut=2) for f in range(RET+2,OPEN,4)]
    P(OPEN,OG+'magic-1',-10,1.,-.1,cut=50);P(OPEN,OG+'squish-4',-8,.7,-.1,cut=10);P(OPEN+4,OG+'chime-1',-16,1.2,0,cut=40)
    bz=lambda d,s:(lambda t,r:np.sin(2*np.pi*(196+7*np.sin(2*np.pi*5.1*t+s))*t)*(.5+.5*np.sin(2*np.pi*23*t+s))*np.sin(np.pi*t/d)**.7*.25)(np.arange(int(d*SR))/SR,s)
    for q,(f,d) in enumerate(((OPEN+10,1.6),(OPEN+34,2.),(FACE+2,1.1),(ALL,2.4),(ALL+30,2.2),(NIGHT+10,2.),(REOP+20,2.2))): k.raw(f,bz(d,q),-17,(-.4,.3,0.,.5,-.5,.2,.4)[q])
    P(FACE+24,OG+'pop-1',-18,2.2,0,cut=3);P(ALL,RP+'cloth2',-16,1.4,0,cut=8);P(ALL+4,OG+'magic-3',-19,1.2,.2,cut=40)
    P(SHUTM,OG+'squish-4',-15,.7,-.2,cut=12);P(SHUTM+14,OG+'pop-4',-13,.8,-.2);P(POPEYE,OG+'pop-3',-11,1.6,.2,cut=4);P(REOP-4,OG+'squish-1',-15,1.4,-.2,cut=5);P(REOP,OG+'squish-4',-12,.8,-.2,cut=8);P(REOP+1,OG+'magic-1',-19,1.2,-.1,cut=30)
    k.raw(REOP+34,snore(SR,.9,False,3),-16,-.3);k.raw(REOP+58,snore(SR,.9,True,3),-20,-.3)
    k.fx*=1.3;k.room*=1.3
    S_=[('kata',68,-26),('bed',52,-26),('snore',52,-28),('dark',68,-36),('monster',36,-26),('brave',30,-30),('sneak',40,-29),('leap',20,-26),('hit',18,-23),('ghost',48,-24),('bump',38,-31),('tongue',38,-29),('proud',18,-28),('cling',40,-30),('go',56,-32),('alone',42,-39),('back',42,-30),('light',30,-24),('face',56,-24),('all',76,-22),('night',40,-27),('shut',28,-33),('sleep',END-REOP,-27)]
    print(sum(s[1] for s in S_),END);k.out(S_,air=.5)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
