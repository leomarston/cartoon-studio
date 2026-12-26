"""snd_shh.py: a small band that tries to be quiet too. python3 snd_shh.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon']
from snd_kit import *
import numpy as np
from shh1 import TS,HIC,EYE,WIDE,COIN,GIVE,NAP,GAPE,OUT,END,SLP
N=END
def music():
    from snd2d import I;I.update(tk=(0,116,0.,1.25,.25))
    b=Band('shh',N);n,seq,ch=b.n,b.seq,b.ch
    # night
    seq('dan',4,9,'E4 G4 A4 D5 E5',44,24.);n('cb',4,60,'E2',34);[n('wb',18+k*3.5,1.4,k%3,30+2*k) for k in range(8)];seq('rec',46,1.7,'E6 D6 B5 A5 G5 E5 D5',50,1.8);n('tk',58,10,'E2',92);n('stk',59,10,'E3',84);n('stk',66,14,'B2',60)
    n('clv',112,2,0,56);n('clv',124,2,0,58);n('stk',136,3,'D4',70);n('stk',139,3,'E4',74);n('stk',142,12,'A3',80)
    ch('st',150,24,'E5 G#5 B5',44);seq('hp',150,2.2,'E4 G#4 B4 E5 G#5 B5 E6',54,20.);n('cel',164,14,'B6',44)
    n('tu',178,16,'E2',52);n('tu',196,9,'B1',44)
    # on tiptoe
    P=('E3','G3','A3','Bb3','A3','G3','F#3')
    for k,f in enumerate(TS): n('pz',f,4,P[k],74);n('xy',f,2,P[k].replace('3','5'),44);k<6 and n('pz',f+8.5,3,('B3','D4','E4','F4','E4','D4')[k],44)
    for f,v in((262,112),(296,122)): n('tk',f,16,'C2',v);n('bd',f,8,0,v);n('gong',f,24,0,40);ch('tb',f,8,'E2 Bb2',78)
    n('cb',306,26,'F2',50);seq('cl',312,6,'E4 Eb4 D4 Db4',50,6.);ch('bs',341,4,'E3 Bb3 E4 G4',100);n('xy',341,3,'Bb5',80)
    # shh
    n('stk',357,4,'E4',80);n('stk',361,14,'E3',70);n('wb',375,1.5,2,50);n('wb',385,1.5,0,50);seq('tb',392,4.4,'E2 F2 F#2 G2 G#2',74,4.6,6)
    n('jc',411,3,0,60);seq('tu',416,3.6,'E3 D3 C3 B2 A2 G2',66,3.6);ch('tr',440,24,'E4 F4',40);n('hp',480,10,'E4',44)
    for f,p in((487,'E3 G3'),(497,'A3 C4'),(504,'A3 C4'),(510,'E3 B3')): seq('stk',f,.01,'+'.join(p.split()),82,6.);n('clv',f,1.5,0,52)
    # he's off
    seq('xy',520,2.6,'E5 G5 A5 G5 E5 G5 A5 B5 A5 G5',62,2.2);[n('jh',520+k*2.6,1.5,k%2,40) for k in range(10)];seq('rec',547,1.4,'B4 D5 E5 G5 A5',56,1.4);n('tk',556,5,'E2',60);seq('rec',560,1.6,'D5 E5 G5 A5 B5 D6',60,1.6);n('tk',572,6,'E2',74);n('stk',573,10,'E3',74)
    seq('pz',600,3,'E4 G4 A4',52,2.6);n('cel',618,4,'E6',40)
    # one centimetre
    ch('tr',654,36,'E4 F4 B4',40);ch('tr',670,20,'E5 F5',52);[n('cb',654+k*9,5,'E2',44+4*k) for k in range(4)];ch('bs',690,3,'E3 Bb3 F4',96);n('slp',690,4,0,90)
    n('bn',716,8,'E3',50);n('bn',725,12,'Eb3',46)
    seq('kal',732,4.5,'E4 G4 E4',50,8.);n('tu',745,7,'E2',74);n('cel',754,10,'G6',44)
    # he counts to ten. to five
    for k in range(6): f=778+7*k;n('tk',f,6,'C2',72+7*k);n('stk',f,4,('E3','F3','E3','F3','G3','G#3')[k],74+6*k);n('jr',f+3.5,2,0,40+5*k)
    ch('bs',822,4,'E3 G3 Bb3 D4',98);ch('tr',824,14,'G4 Bb4 D5 F5',70);[n('sn',824+k*1.,1,1,24+4*k) for k in range(13)]
    for k,f in enumerate((846,852,858,864,876)): n('xy',f,3,('E5','G5','A5','B5','E6')[k],92);n('tk',f,4,'E2',60+6*k);n('stk',f,5,('E3','G3','A3','B3','E4')[k],84)
    ch('st',878,18,'E5 B5',40);n('tri',876,14,0,56);n('bn',926,14,'B2',44)
    ch('st',958,14,'E4 F4 F#4 G4',56);n('tim',958,14,'E2',60);n('tu',HIC,10,'E1',110);ch('tb',HIC,10,'E2 F2 Bb2',96);n('jc',HIC,10,0,70)
    n('jc',EYE+2,8,0,90);ch('bs',EYE+2,5,'E4 F4 Bb4 E5',104);n('vsl',EYE+3,16,0,70)
    n('cb',WIDE,40,'E2',34);n('wb',1034,1.5,2,46);n('clv',1048,1.5,0,40)
    # he isn't like that
    T=9.6;seq('gt',COIN+18,T/2,'E3 B3 E4 G#4 B4 G#4 E4 B3 A2 E3 A3 C#4 E4 C#4 A3 E3 B2 F#3 B3 D#4',56,T*1.4);seq('oca',COIN+22,T,'B4 E5 G#5 F#5 E5 r C#5 E5 B4',58,T*.95);n('cel',COIN+20,8,'E6',50);n('tk',1112,4,'E2',44);n('kal',1126,6,'B4',54);n('kal',1136,6,'E5',58)
    n('hp',NAP+2,18,'E4',44);n('hp',NAP+12,18,'B3',40)
    n('cb',GAPE+4,20,'E2',50);seq('tb',GAPE+5,3,'E2 F#2 G#2 B2',60,3.);n('xy',GAPE+16,3,'E5',60);n('bn',GAPE+30,12,'Eb3',56);n('wb',GAPE+31,1.5,1,44);n('pz',GAPE+42,3,'B3',60)
    seq('rec',OUT,1.7,'B4 D5 E5 G5 A5 B5',58,1.7);n('tk',OUT+13,5,'E2',66);n('stk',OUT+14,10,'E3',72)
    # three dumplings, two friends
    f0=OUT+30;seq('gt',f0,T/2,'E3 B3 E4 G#4 B4 G#4 E4 B3 A2 E3 A3 C#4 E4 C#4 A3 E3 F#2 C#3 F#3 A3 C#4 A3 F#3 C#3 B2 F#3 B3 D#4',52,T*1.4);seq('kal',f0+T,T/2,'G#4 r B4 r E5 r B4 r C#5 r A4 r E4',46,T);seq('xy',OUT+104,1.4,'E5 G#5 B5 E6',60,1.6);n('slp',OUT+112,3,0,50);n('cel',OUT+124,8,'B5',44)
    f1=END-SLP;seq('gt',f1-6,T/2,'E3 B3 E4 G#4 B4 E5 B4 G#4 E4 B3 G#3 E3',46,T*2);seq('oca',f1+6,T,'E5 B4 G#4 E4',44,T*1.1);n('cel',END-22,18,'E6',40);n('pz',END-4,4,'E3',62);n('wb',END-4,2,0,46);b.save()
def snore(SR,d,out,seed=1):
    """in: a small saw in his nose. out: a whistle that has lost its way"""
    from scipy.signal import butter,sosfilt
    r=np.random.RandomState(seed);L=int(d*SR);t=np.arange(L)/SR;u=t/d
    if not out: f=31+5*np.sin(2*np.pi*.8*u);p=np.cumsum(f)/SR;im=np.maximum(0,np.sin(2*np.pi*p))**9;w=im*(r.randn(L)*.6+np.sin(2*np.pi*118*t)+.5*np.sin(2*np.pi*236*t));y=sosfilt(butter(2,[90,1500],'band',fs=SR,output='sos'),w)*np.sin(np.pi*u**.8)**.8
    else: w=sosfilt(butter(2,[500,2600],'band',fs=SR,output='sos'),r.randn(L))*.35;f=880-260*u+18*np.sin(2*np.pi*6*t);y=(w+.10*np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*u**.6)**1.4
    return y/np.abs(y).max()*.5
def burp(SR,d=.62):
    from scipy.signal import butter,sosfilt
    r=np.random.RandomState(4);L=int(d*SR);t=np.arange(L)/SR;u=t/d;f=(74-26*u)*(1+.10*np.convolve(r.randn(L),np.ones(900)/900,'same')*9);p=np.cumsum(f)/SR;s=2*(p%1)-1;s=s*(1+.5*(np.sin(np.pi*p)>0));x=0.
    for c,b,g in((330+160*np.sin(np.pi*.6),90,1.),(780,140,.6),(1500,260,.22),(140,60,.7)): x=x+g*sosfilt(butter(2,[max(40,c-b),c+b],'band',fs=SR,output='sos'),s+.12*r.randn(L))
    e=np.minimum(1,t/.03)*np.minimum(1,(d-t)/.10)*(1+.35*np.sin(2*np.pi*11*t));y=np.tanh(x/np.abs(x).max()*2.4)*e;return y/np.abs(y).max()*.75
def coinspin(SR,d=.70):
    L=int(d*SR);y=np.zeros(L+8000);x=0.;gap=.070
    while x<d-.02:
        k=int(x*SR);m=6000;q=np.arange(m)/SR;y[k:k+m]+=(np.sin(2*np.pi*2710*q)+.6*np.sin(2*np.pi*4350*q+1)+.35*np.sin(2*np.pi*6120*q))*np.exp(-q/.045)*(.35+.65*x/d);gap*=.93;x+=max(.018,gap)
    return y[:L]/np.abs(y).max()*.4
def mix():
    k=Kit('shh',N);P,foot,SR=k.P,k.foot,k.SR
    for f in range(0,N,150): P(f,OG+'crickets-1',-25,1.,-.4,cut=160,fi=.6,fo=.8)
    # she and he: who sleeps, snores
    for q in range(22):
        f=q*72.
        if 440<=f<466 or HIC-10<=f<NAP or f>N-20: continue
        g=-15 if not 172<=f<206 else -6
        if 206<=f<620: g=-19
        if f>=END-SLP: g=-13
        k.raw(f+1,snore(SR,1.25,False,q),g,.4);k.raw(f+36,snore(SR,1.2,True,q),g-3,.4)
    for q in range(8): P(18+3.5*q,IM+'footstep_wood_00%d'%(q%5),-13,1.7,-.7+.08*q);
    P(46,OG+'whoosh-4',-9,1.4,-.4);P(58,IM+'impactSoft_heavy_001',-2,1.2,-.3);P(58,RP+'cloth3',-10,1.2,-.3);P(60,OG+'leaves-1',-20,1.4,-.3,cut=8)
    for f in(112,124): P(f,OG+'pop-1',-19,2.,0,cut=3)
    P(136,RP+'knifeSlice',-22,1.3,0,cut=8);P(150,OG+'magic-1',-22,1.2,0,cut=26);P(172,OG+'whoosh-4',-9,1.2,.2)
    for q,f in enumerate(TS): P(f,IM+'footstep_carpet_00%d'%(q%5),-9,1.6,-.1);P(f-9,RP+'cloth%d'%(1+q%4),-20,1.6,-.1,cut=6)
    for f,g in((262,0),(296,3)): P(f-18,OG+'spring-2',-12,.7,-.5,cut=10);P(f,OG+'ground_slam-1',2+g,.9,-.3);P(f,IM+'impactSoft_heavy_000',2+g,.7,-.3);P(f,OG+'squish-2',-6,.7,-.3);P(f+1,OG+'dishes-1',-13+g,1.2,.4,cut=16);P(f+1,IM+'impactWood_medium_001',-10,.9,.3);P(f+11,IM+'footstep_carpet_001',-8,1.5,0)
    P(320,OG+'whoosh-4',-14,.8,0);P(341,OG+'pop-3',-6,1.4,0);P(341,'squeak_toy_02',-13,1.4,0,cut=4);P(349,IM+'impactSoft_medium_001',-7,1.3,0)
    P(361,OG+'hiss-1',-15,1.5,.05,cut=16);P(374,OG+'squish-1',-17,1.8,-.2,cut=4);P(384,OG+'squish-1',-17,2.,-.1,cut=4)
    P(392,'balloon_squeak',-13,.7,-.1,cut=16);P(410,OG+'whoosh-4',-8,1.5,0);P(415,IM+'impactSoft_heavy_003',-3,1.1,-.1);P(415,'squeak_toy_03',-9,.7,-.1,cut=8);P(417,OG+'hiss-3',-13,.8,-.1,cut=22);P(438,OG+'pop-2',-11,1.2,0);P(446,IM+'footstep_carpet_002',-8,1.4,0)
    P(447,OG+'bubbles-1',-10,1.6,0,cut=5);P(448,OG+'pop-5',-5,1.5,0);k.raw(450,snore(SR,.5,False,50),-9,0.);P(462,OG+'pop-1',-16,1.,0,cut=4);k.raw(468,snore(SR,1.2,True,51),-12,.4)
    for f in(487,497,504,510): P(f,OG+'whoosh-4',-15,2.1,0);P(f+1,RP+'cloth%d'%(1+f%4),-12,1.5,0,cut=6)
    P(505,OG+'squish-1',-15,1.7,-.2,cut=5);[P(521+2.6*q,IM+'footstep_carpet_00%d'%(q%5),-11,1.8,-.1+.05*q) for q in range(10)];P(547,OG+'whoosh-4',-11,1.7,.1);P(556,IM+'footstep_wood_001',-6,1.2,.1);P(560,OG+'whoosh-4',-11,1.8,.2);P(572,IM+'footstep_wood_003',-4,1.1,.2);P(572,OG+'dishes-1',-22,1.5,.3,cut=8)
    [P(601+3*q,IM+'footstep_wood_00%d'%(q%5),-15,1.8,.1) for q in range(3)];P(618,IM+'impactMetal_light_001',-13,2.,.1);k.raw(619,coinspin(SR,.62),-5,.1);P(634,OG+'slap-1',-6,1.2,.1);P(634,IM+'impactWood_light_001',-8,1.,.1)
    [P(643+2.4*q,IM+'footstep_wood_00%d'%(q%5),-15,1.9,.1) for q in range(4)];P(655,OG+'heartbeat-1',-6,1.,0);P(672,OG+'heartbeat-1',-4,1.15,0);P(660,'rubber_stretch_01',-22,1.5,0,cut=26)
    P(686,OG+'whoosh-4',-2,1.7,-.4);P(690,OG+'squish-3',1,1.1,.1);P(690,OG+'slap-1',-3,.9,.1);P(693,'twang_cable_03',-10,1.4,-.2,cut=8);P(698,OG+'clap-1',-10,1.4,.1);P(714,OG+'pop-1',-15,1.8,.1,cut=3)
    [P(707+7*q,OG+'eat-%d'%(1+q%5),-11,.8,-.2,cut=7) for q in range(5)];P(745,OG+'drink-2',-4,.7,0,cut=10);P(753,OG+'squish-1',-13,1.2,0,cut=5)
    for q in range(6): f=778+7*q;P(f,IM+'impactWood_medium_00%d'%(q%5),-6+q,1.,.1);P(f,OG+'dishes-%d'%(1+q%4),-20+1.6*q,1.3,.4,cut=8)
    P(822,RP+'creak3',-5,1.1,.4,cut=16);P(826,OG+'pop-3',-9,1.3,.1);[P(830+1.8*q,IM+'footstep_wood_00%d'%(q%5),-9,2.,.1+.04*q) for q in range(5)]
    for q,f in enumerate((846,852,858,864,876)): P(f,IM+'impactWood_medium_00%d'%q,-1,1.2+.08*q,.1);P(f-6,OG+'whoosh-4',-15,1.6+.1*q,.2)
    P(864,'slide_whistle_down_02',-21,1.4,.1,cut=12);P(884,RP+'creak1',-15,1.4,.1,cut=14);P(906,RP+'creak2',-17,1.5,.1,cut=12);P(926,OG+'breath-2',-13,1.4,.1,cut=20)
    P(958,OG+'breath-3',-6,.7,-.2,cut=14);k.raw(HIC,burp(SR,.66),-1.,-.1);P(HIC,OG+'ground_slam-2',-9,.8,-.1)
    P(EYE+1,OG+'spring-5',-5,1.,0,cut=16);P(EYE+2,OG+'pop-5',-5,1.1,0);P(EYE+11,IM+'impactSoft_heavy_002',-6,.9,0)
    P(1034,OG+'squish-1',-16,1.6,-.2,cut=5);P(1044,OG+'drink-1',-17,.8,-.2,cut=8);P(COIN+14,RP+'cloth2',-11,.9,.2);P(COIN+18,RP+'handleCoins',-7,1.1,0,cut=12);P(COIN+31,RP+'cloth4',-12,.9,.3)
    P(GIVE+3,RP+'cloth1',-11,.8,.4);P(GIVE+14,IM+'impactWood_medium_002',-4,1.,.2);[(P(f+3,IM+'impactSoft_medium_003',-5,1.,-.1),P(f+3,'squeak_toy_05',-15,.8,-.1,cut=4)) for f in(1126,1136)];P(GIVE+44,RP+'cloth3',-13,.9,.3)
    k.raw(NAP+4,snore(SR,1.1,False,60),-8,.0);P(NAP+16,OG+'bubbles-2',-18,1.4,0,cut=6)
    P(GAPE+5,OG+'squish-4',-3,.7,0,cut=12);P(GAPE+7,RP+'creak1',-14,.7,0,cut=12);[P(GAPE+18+q*7,OG+'pop-1',-19,2.2+.2*(q%2),(-.2,.2)[q%2],cut=2) for q in range(5)];P(GAPE+18,OG+'pop-3',-18,1.5,0,cut=3)
    P(OUT,OG+'pop-2',-6,1.,0);P(OUT+13,IM+'impactSoft_medium_002',-5,1.2,.2);P(OUT+5,OG+'squish-5',-9,.8,-.1,cut=8);P(OUT+57,OG+'squish-1',-14,1.5,.2,cut=5);P(OUT+92,OG+'breath-2',-15,1.6,.2,cut=12)
    P(OUT+105,OG+'whoosh-4',-9,1.8,.2);P(OUT+108,OG+'whoosh-4',-6,1.9,.1);P(OUT+112,OG+'squish-3',-2,1.2,.2);P(OUT+118,OG+'pop-4',-9,.9,0);[P(OUT+121+8*q,OG+'eat-%d'%(1+q%5),-14,.8,-.1,cut=7) for q in range(3)];[P(OUT+139+6*q,OG+'eat-%d'%(1+(q+2)%5),-13,1.5,.2,cut=5) for q in range(5)]
    k.fx*=1.4;k.room*=1.4
    k.out([('roof',96,-29),('eyes',54,-30),('dumpling',56,-27),('tiptoe',56,-25),('boom',78,-24),('shh',52,-27),('sac',54,-25),('hush',40,-33),('stay',34,-26),('run',80,-25),('coin',54,-28),('nearly',36,-26),('gone',42,-29),('chew',46,-29),('rage',44,-22),('fall',58,-21),('balance',76,-31),('hic',32,-22),('eyes2',22,-22),('stare',44,-34),('kind',94,-24),('nap',26,-28),('gape',50,-27),('friends',168,-24),('sleep',78,-26)],air=.5)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
