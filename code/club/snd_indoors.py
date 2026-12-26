"""snd_indoors.py: Never Indoors. The elevator plays its own little bossa and never stops for anybody. python3 snd_indoors.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/club']
from snd_kit import *
import indoors as X
from indoors import *
N=END;FS='freesound/';IF='interface-sounds/'
TUNE='A4 r C5 D5 r C5 A4 r G4 r A#4 C5 r A#4 G4 r A4 r C5 F5 r E5 C5 r D5 C5 A#4 G4 F4 r r r'
CHO=(('F2','C3','A3 C4 E4'),('G2','D3','A#3 D4 F4'),('A2','E3','G3 C4 E4'),('C3','G2','A#3 D4 E4'))
def tr_(s,k): 
    NN='C C# D D# E F F# G G# A A# B'.split();o=[]
    for p in s.split():
        if p=='r': o.append(p);continue
        m=NN.index(p[:-1])+12*int(p[-1])+k;o.append(NN[m%12]+str(m//12))
    return ' '.join(o)
def music():
    b=Band('indoors',N);n,seq,ch=b.n,b.seq,b.ch
    def tune(i,f,s,v,e=9999,k=0,dl=.95):
        for j,p in enumerate(tr_(TUNE,k).split()*3):
            if p!='r' and f+j*s<e: L=2 if (TUNE.split()*3)[(j+1)%96]=='r' else 1;n(i,f+j*s,min(s*L*dl,e-f-j*s+2),p,v+(6 if j%4==0 else 0))
    def bossa(f,s,e,v=1.,gt='gt',per=True):
        j=0
        while f+j*s<e:
            t=f+j*s;r5=CHO[(j//8)%4];q=j%8
            if q in(0,3,4,7): n('ub',t,s*1.6,r5[0 if q in(0,3) else 1],62*v)
            if q in(0,3,6) or (j%16==10): ch(gt,t,s*1.1,r5[2],42*v)
            if per: n('cab',t,1.2,j%2,(30 if j%2 else 22)*v);(j%16 in(0,3,6,10,12)) and n('clv',t,1.4,0,30*v)
            j+=1
    def run(f,s,last=False,v=66): seq('xy',f,s,'C5 D5 E5 F5 G5 A5 B5',v,s*.9,3);last and (n('xy',f+7*s,8,'C6',104),n('cel',f+7*s,16,'C7',74),n('tri',f+7*s,12,0,56),ch('st',f+7*s,20,'C4 E4 G4 C5',70))
    # one second late
    seq('pz',18,4.6,'C3 G3 C3 G3 C3 G3 C3',62,3.);run(LATE_-26,3.6);n('tim',SHUT+2,8,'C2',60);n('wb',LATE_+6,2,1,50)
    seq('bn',LOOKC+2,6,'E3 D#3',52,5.);seq('kal',HAIRT+3,4,'G5 A5 G5',44,4.);seq('pz',OFF1+3,2.6,'C3 D3 E3 F3 G3 A3 B3',60,2.)
    # the elevator's bossa
    S=5.5;bossa(CARA,S,BANG-6,.92);tune('vib',CARA+S*0,S,54,BANG-7);n('kal',D1,4,'C6',36);n('kal',D2,4,'A5',36)
    seq('pz',RE-2,8,'D4 D#4 E4 F4',50,3.);n('cel',PROUD+2,12,'A5',60);n('cel',PROUD+5,12,'C6',56);n('pz',OUT_+7,5,'F#4',72);n('pz',OUT_+10,5,'B3',64);n('wb',LOOKS,1.5,0,48);seq('oca',HIDE+4,5,'G5 A5 G5 E5',46,4.4)
    ch('tr',CREAK,BANG-CREAK-1,'E3 F3',34);ch('tr',CREAK+16,BANG-CREAK-17,'A#3 B3',46)
    ch('bs',BANG,8,'F3 B3 E4 A#4',108);n('tim',BANG,16,'F2',104);n('jc',BANG,24,0,78);seq('xy',BANG+4,1.2,'E6 C6 A5 F5 D5 B4',56,1.2)
    # a tradesman
    seq('cl',TICK+9,5,'E4 r D#4',44,4.);seq('tu',ROLL1-8,8,'F2 C2 F2 C2 F2 C2',62,6.);seq('bn',ROLL1-2,3,'C3 F3 A3',60,2.6);n('xy',ROLL1+4,2,'C5',60);seq('bn',ROLL2-2,3,'D3 G3 A#3',60,2.6);n('xy',ROLL2+4,2,'D5',60)
    n('cb',PALM,16,'F2',46);n('pz',PALM+10,4,'C4',44);n('pz',UP_+2,4,'C#4',44);seq('bn',AGAIN-4,5,'F3 E3',52,4.);ch('tr',AGAIN+6,SNAP-AGAIN-6,'G4 G#4',40)
    n('cym',SNAP,18,0,44);ch('bs',SNAP,5,'C3 G3 C4',72);seq('hp',SNAP+2,1.3,'C4 E4 G4 A#4 C5 E5 G5 C6',52,14.);n('cel',DROP1,10,'E6',64);n('cel',DROP1+4,12,'C6',56)
    # its bossa again: rain or no rain
    bossa(POUR+2,S,H7,1.02);tune('cl',POUR+2,S,58,H7-2);tune('gl',NICE,S,34,H7-2) if 0 else None;n('tri',NICE+4,10,0,40);n('sus',SNAP2,18,0,54);ch('st',SNAP2,30,'F3 C4 E4',42)
    seq('pz',H7+2,4,'C3 G3 C3 G3 C3 G3',60,3.);run(H7+6,3.);n('wb',ARR7+7,2,0,44);seq('bn',PASS-8,7,'A3 G3 F3 E3',50,6.);n('pz',FEET+2,5,'D#4',58);n('wb',FEET+10,2,1,44);seq('pz',OFF7,2.4,'C3 D3 E3 F3 G3 A3 B3',62,2.)
    # up to the chin, then over it
    bossa(FULLA,S,PUFF+4,.94);tune('cl',FULLA,S,54,PUFF+2);n('xy',POKE+3,2,'G5',50);n('xy',POKE+8,2,'C5',56);seq('hp',PUFF,1.4,'C6 A5 F5 D5 C5 A4 F4 D4',46,12.)
    T=7.5;tune('vib',UNDER,T,50,PRESS-4,-12);ch('sl',UNDER,PRESS-UNDER,'F3 C4',28);n('clv',KNOCK+3,2,0,56);n('clv',KNOCK+9,2,0,56);seq('kal',FISH,4.5,'E5 G5 E5 G5 A5 G5 E5 D5',50,5.)
    ch('tr',PRESS-6,CAMEOFF-PRESS+4,'B3 C4',34);n('pz',CAMEOFF,5,'F#4',74);n('wb',CAMEOFF+9,2,0,46);n('cb',CAMEOFF+12,8,'F2',50)
    ch('bs',FALL,7,'F3 B3 E4',96);n('tim',FALL,12,'F2',92);seq('st',FALL+2,1.4,'F6 E6 D6 C6 B5 A5 G5 F5 E5 D5 C5 B4 A4 G4 F4 E4',66,1.4)
    # first!
    n('sn',LOB,10,0,20);seq('st',LOB,1.5,'C6 B5 A5 G5 F5 E5 D5 C5',58,1.5);n('tim',LAND,6,'C2',72);run(LAND+2,1.9,True,60)
    f=FIRST+7;seq('mt',f,3.5,'C5 E5 G5 r C5 E5',74,3.);ch('pz',f,4,'C3 G3',62);ch('pz',f+7,4,'C3 G3',62);ch('pz',f+14,4,'F3 A3',58);seq('kal',COMB+3,4,'G5 A5 G5',46,4.);ch('st',DING-5,8,'C4 E4 G4',50)
    ch('tr',OPEN,SPL-OPEN-4,'F#3 G3',36);n('cb',OPEN,30,'C2',46);n('pz',OPEN+9,4,'F#4',54);n('pz',TURN+2,4,'G4',50);seq('cel',WAVE+2,6,'E6 C6',62,9.);seq('hp',SPL-5,.9,'C4 E4 G4 C5 E5 G5 C6',60,8.)
    ch('bs',SPL,14,'C3 G3 C4 F#4',104);n('cym',SPL,40,0,76);n('tim',SPL,20,'C2',104);ch('st',SPL+2,16,'C4 D#4 F#4 A4',70);seq('hp',SPL+6,1.1,'C6 A5 F#5 D#5 C5 A4 F#4 D#4 C4',56,10.)
    # wet
    seq('bn',WET+2,8,'E3 D#3 D3',50,6.);n('clv',WET+12,2,0,60);n('clv',WET+18,2,0,60);seq('hp',POPP+1,2.6,'C6 A5 F5 E5 C5 A4 F4 E4 C4',50,14.);tune('cel',POPP+4,4.6,50,SNAP3-6)
    n('cym',SNAP3,18,0,50);ch('bs',SNAP3,6,'C3 G3 C4',80);n('tim',SNAP3+3,16,'C2',74);S=5.;bossa(SNAP3+8,S,W1-2,.86);tune('cl',SNAP3+8,S,52,W1-2)
    for a,p in((W1,'C4 D4 E4 F4'),(W2,'F4 E4 D4 C4')): seq('pz',a,3.6,p,64,2.6);seq('tu',a+8,4,'F2 C2 F2',66,3.);n('xy',a+20,2,'C5',56)
    ch('tr',THINK-2,IDEA-THINK,'G4 A4',28);n('pz',THINK+8,4,'E4',40);n('cel',IDEA,16,'A6',72);n('tri',IDEA,12,1,46);seq('cl',IDEA+5,3.,'C5 D5 E5 F5',52,2.6)
    # a day at the beach
    S=5.2;f=SUN+4
    def beach(a,e,v=1.):
        j=0
        while a+j*S<e:
            t=a+j*S;r5=CHO[(j//8)%4];j%4==0 and n('ub',t,S*2,r5[(j//4)%2],64*v);j%4==2 and ch('stk',t,S,r5[2],48*v);j%4==3 and ch('stk',t,S*.8,r5[2],36*v);n('shk',t,1.2,j%2,(32 if j%2 else 20)*v);j+=1
    beach(f,SPIT-2);tune('oca',f,S,58,SHOW1-2);tune('rec' if 0 else 'fl',SHOW1,S,60,SPIT-2);n('wb',WRIG+2,2,0,44)
    for a in(SHOW1-10,SHOW2-6,SHOW3-4): seq('st',a,1.5,'F4 G4 A4 A#4 C5 D5 E5',54,1.4)
    for a in(SHOW1+10,SHOW2+10): n('mt',a,4,'F#4',70);n('mt',a+4,6,'F4',66)
    seq('bn',SHOW3+7,3,'C3 D3 E3 F3 G3',56,2.6);n('tbf',SPIT+2,12,'G2',78);seq('hp',SPIT,1.1,'F4 A4 C5 F5 A5 C6 F6',56,10.);ch('st',SPIT+10,10,'F4 A4 C5',56)
    # nobody
    seq('cel',TINY+2,7,'C6 A5 F5',44,9.);n('cel',POPC-2,14,'E6',52);n('pz',POPC,4,'E4',40)
    T=8.;seq('vn',DRY+2,T,'A4 r C5 D5 C5 A4',50,T*1.7);ch('sl',DRY+2,40,'F3 C4',30);seq('vn',DOWN2+4,7,'G4 F4 D4',48,8.);ch('sl',DOWN2+2,34,'D3 A3 F4',32);n('bn',DOWN1,6,'A3',40);n('bn',DOWN2,6,'G3',40);n('cb',FOLD+2,14,'D2',44)
    # one thing that stays whole
    T=6.5;seq('gt',PICK-2,T,'D3 A3 F4 A3',46,T);ch('tr',GIVE-2,12,'E4 F4',24);n('cel',GIVE+6,14,'C6',56);n('pz',GIVE+13,4,'E4',36);ch('st',GIVE+17,22,'F3 C4 A4 F5',62);n('cel',GIVE+17,14,'F6',62);n('hp',GIVE+17,16,'F4',58);seq('oca',GIVE+18,4,'A5 C6',50,6.)
    # the real thing
    T=7.;seq('gt',STREET+4,T,'D3 A3 D4 F4 C3 G3 C4 E4',42,T);seq('bn',STREET+14,8,'D4 C4 A3',42,7.);n('pz',OPEN2,4,'C4',56);n('cel',PALM2+8,10,'C6',56);n('cel',PALM2+12,10,'E6',56);seq('hp',JOY-7,1.1,'F3 A3 C4 F4 A4 C5 F5',56,14.);ch('st',JOY,20,'F3 C4 A4 C5 F5',84);ch('bs',JOY,8,'F3 A3 C4',72);n('sus',JOY-6,20,0,52)
    S=4.3;f=GO;e=SUNN
    j=0
    while f+j*S<e+26:
        t=f+j*S;r5=CHO[(j//8)%4];j%2==0 and n('ub',t,S*1.8,r5[(j//2)%2],82);j%2==0 and n('tu',t,S*1.5,r5[(j//2)%2],50);j%2==1 and ch('gt2',t,S*.8,r5[2],56);j%4==2 and n('js',t,2,1,46);n('jh',t,1.2,j%3,30);j%8==0 and n('jk',t,3,0,56);j+=1
    tune('tp',f,S,72,e+26);tune('cl',f,S,60,e+26,12);tune('st',f,S,58,e+26,0,.6);seq('hp',SUNN,1.,'C4 F4 A4 C5 F5 A5 C6 F6',62,16.);n('tri',SUNN+8,16,0,54);ch('st',STOPW+6,18,'F4 A4 C5 F5',70);ch('hn',STOPW+6,18,'F3 C4',56)
    seq('st',LEAVE+2,2.2,'C5 D5 E5 F5 G5 A5 A#5 C6',54,2.);seq('pz',LEAVE+2,4.4,'F3 A3 C4 F4 A4',58,3.);n('xy',LEAVE+22,3,'F5',60)
    n('pz',ALONE+10,5,'E4',50);n('cb',ALONE+6,30,'F2',36);n('pz',LOOKUP+3,5,'D#4',48);n('wb',CAMLK+4,2,0,46);seq('bn',RS1-2,3,'C3 F3 A3',62,2.6);n('xy',RS1+4,2,'C5',62);seq('bn',RS2-2,3,'D3 G3 A#3',62,2.6);n('xy',RS2+4,2,'D5',62);ch('tr',RS2+4,SNAP4-RS2-4,'G4 G#4',42);n('scr',HANDUP-4,12,0,48)
    ch('bs',SNAP4+1,10,'F3 C4 F4 A4',98);n('tim',SNAP4+1,20,'F2',104);n('cym',SNAP4+1,30,0,56);b.save()
def mix():
    k=Kit('indoors',N);P,SR=k.P,k.SR;foot=lambda f,g=0,p=0.,hi=True,w='wood':P(f,IM+'footstep_%s_00%d'%(w,int(f*3)%5),-13+g,1.5 if hi else .9,p)
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L,fi=(fi if f==a else .3),fo=(fo if f+L>=b else .5));f+=seg
    # hall 12
    P(8,RP+'doorOpen_1',-8,1.2,.5);[foot(KG1.t0+i*KG1.T,2,.5-.4*i/6.) for i in range(1,KG1.n+1)];P(SHUT-20,IF+'open_002',-24,.5,0);P(SHUT-20,'vac_stop',-26,.8,0,cut=20);P(SHUT,IM+'impactMetal_heavy_001',-7,.8,0);P(SHUT+1,IM+'impactMetal_medium_002',-9,1.,0);P(LATE_-3,'squeak_2',-9,1.3,.1,cut=9);P(LATE_+2,OG+'slap-1',-17,1.4,0,cut=5)
    [P(SHUT+14+i*7,OG+'clock_tick-2',-22,.8,0,cut=4) for i in range(5)];[P(HAIRT+4+i*4,RP+'cloth1',-16,1.9,0,cut=4) for i in range(3)];P(HAIRT+13,OG+'ding-3',-26,2.2,0,cut=14);[foot(KG1b.t0+i*KG1b.T,2,-.1-.1*i) for i in range(1,8)];P(OFF1+2,OG+'whoosh-4',-14,1.5,-.1)
    # in the car
    bed('vac_loop',CARA,BANG+3,-37,.45);bed('vac_loop',TICK,H7,-39,.45);[P(CARA+3+i*46,IF+'switch_001',-24,.7,0) for i in range(5)]
    P(D1,FS+'drip-1',-6,1.1,-.1);P(D2,FS+'drip-2',-6,1.,-.1);P(D1,OG+'splash-4',-32,1.6,-.1,cut=6);P(STR,OG+'pop-1',-10,1.9,-.1,cut=3);[P(RE+2+i*4,RP+'cloth4',-20,1.4,-.1,cut=5) for i in range(5)];P(BUT,IF+'click_003',-6,1.,-.1);P(BUT+4,OG+'breath-3',-15,.9,-.1,cut=14);P(OUT_,'cork_01',-9,1.5,-.1);P(OUT_+1,RP+'cloth2',-15,1.4,-.1,cut=6);P(OUT_+9,OG+'pop-1',-18,1.,-.1,cut=2)
    P(LOOKS,OG+'whoosh-4',-24,2.,-.1);P(HIDE,RP+'cloth3',-14,1.2,-.1,cut=12)
    for a,r in((CREAK,1.),(CREAK+13,1.1),(CREAK+25,.9)): P(a,RP+'creak%d'%(1+a%3),-6,r,-.05,cut=9);P(a,'rubber_stretch_0%d'%(1+a%4),-12,1.2,-.05,cut=9);P(a+1,RP+'cloth4',-10,.8,-.05,cut=8)
    P(BANG,OG+'whoosh-1',-3,1.2,0,cut=9);P(BANG,'pop_balloon_01',-3,.7,0);P(BANG,OG+'wing_flap-1',-2,.8,0,cut=10);P(BANG,OG+'ground_slam-2',-6,1.1,0);P(BANG+2,IM+'impactSoft_heavy_001',-2,.8,-.5);P(BANG+2,IM+'impactSoft_heavy_002',-4,1.1,.5);P(BANG+3,'bonk_pan_03',-7,1.4,.2);P(BANG+5,'squeak_3',-14,1.,.5,cut=6)
    P(TICK,IF+'switch_002',-1,.7,0);P(TICK,OG+'clock_tick-1',-3,.8,0,cut=6);P(TICK+4,OG+'pop-1',-14,1.5,0,cut=2);P(TICK+9,OG+'pop-1',-14,1.8,0,cut=2);P(TICK+9,OG+'whoosh-4',-22,1.9,-.2);P(TICK+16,OG+'whoosh-4',-22,2.,.2);P(TICK+21,RP+'cloth1',-11,1.1,0)
    for a in(ROLL1,ROLL2): P(a-6,RP+'cloth2',-10,1.2,0,cut=6);P(a+1,'zip_0%d'%(1+a%4),-13,1.1,0,cut=8);P(a+2,RP+'cloth3',-7,1.4,0,cut=8);P(a+5,IF+'click_002',-18,1.,0)
    P(PALM-9,OG+'wing_flap-2',-15,.9,0,cut=10);P(PALM,OG+'whoosh-4',-18,1.3,.2);P(PALM+12,OG+'clock_tick-3',-22,.8,.2,cut=5);P(UP_-2,OG+'whoosh-4',-24,1.8,0);P(AGAIN+4,OG+'whoosh-4',-16,1.2,.2);P(SNAP,IM+'impactWood_light_002',-1,1.9,.2);P(SNAP,OG+'twig_snap-1',-4,1.3,.2,cut=5);P(SNAP+1,OG+'thunder-1',-12,1.4,0,cut=46,fo=1.);P(SNAP+1,OG+'magic-2',-20,1.,0,cut=20);P(SNAP+1,OG+'whoosh-3',-9,.8,0)
    P(DROP1,FS+'drip-3',-6,1.2,.3);bed(OG+'rain-1',POUR-2,SNAP2+3,-17,1.05,.5,.3);bed(OG+'rain-2',SNAP2,H7,-11,1.,.3,.1);P(SNAP2,IM+'impactWood_light_002',-2,1.9,.2);P(SNAP2,OG+'twig_snap-1',-5,1.3,.2,cut=5);P(SNAP2+2,OG+'thunder-1',-5,1.1,0,cut=60,fo=1.);[P(POUR+4+i*5,IM+'impactMetal_light_00%d'%(i%5),-24,1.9+.1*(i%3),.2,cut=3) for i in range(6)]
    P(PLEASE+3,OG+'whoosh-4',-20,1.3,0);[P(GBA.t0+i*GBA.T,OG+'splash-%d'%(1+i%5),-20,1.3,-.2,cut=8) for i in (1,2)];[P(GTO.t0+i*GTO.T,OG+'splash-%d'%(1+(i+2)%5),-21,1.6,.2,cut=8) for i in (1,2,3)];P(STEP+20,RP+'cloth3',-16,1.,0,cut=8);P(STEP+21,'squeak_1',-22,1.2,0,cut=5);P(NICE+5,OG+'breath-3',-15,.9,-.1,cut=18);bed(OG+'water_flow-2',SNAP2+6,H7,-22,1.,.4,.1)
    # hall 7
    [P(H7+2+i*3,IM+'footstep_wood_00%d'%(i%5),-10,1.5,-.6+.05*i) for i in range(4)];[foot(KG2.t0+i*KG2.T,2,-.4+.08*i) for i in range(1,KG2.n+1)];P(ARR7,'squeak_2',-13,1.4,-.1,cut=6);bed('vac_loop',ARR7-6,FEET+6,-29,.5,.5,.5);bed(OG+'water_flow-1',PASS-14,OFF7,-23,.9,.4,.4);bed(OG+'rain-1',PASS-18,PASS+14,-27,.7,.3,.4);[P(PASS+2+i*4,OG+'splash-%d'%(1+i%5),-20,1.5,0,cut=8) for i in range(4)];P(PASS+8,OG+'spray-1',-23,1.,0,cut=18);P(FEET,OG+'squish-1',-11,1.3,-.1,cut=6);P(FEET+5,OG+'squish-2',-12,1.4,-.1,cut=6);[foot(KG2b.t0+i*KG2b.T,1,-.2-.12*i) for i in range(1,6)];[P(KG2b.t0+i*KG2b.T,OG+'squish-%d'%(1+i%5),-15,1.5,-.2-.12*i,cut=5) for i in range(1,6)]
    # full
    bed(OG+'rain-2',FULLA,UNDER+6,-12,1.,.1,.3);bed(OG+'water_flow-2',FULLA,UNDER,-18,1.,.1,.3);P(POKE+3,OG+'slap-1',-17,1.7,-.3,cut=4);P(POKE+8,IM+'impactSoft_medium_001',-10,1.2,-.3);P(POKE+9,'squeak_1',-15,1.1,-.2,cut=5)
    for i,(a,r) in enumerate(((PUFF,.9),(PUFF+2,1.35),(PUFF+4,1.2))): P(a,FS+'gasp-%d'%(1+i),-9,r,(-.3,0.,.3)[i],cut=12)
    P(UNDER+2,OG+'splash-1',-8,.7,0,cut=30);P(UNDER+4,OG+'swim-1',-12,.7,0,cut=50);bed(OG+'bubbles-1',UNDER+8,FALL,-20,.7,.5,.2);P(UNDER+14,OG+'bubbles-3',-14,.9,-.3,cut=20);P(KNOCK-4,OG+'bubbles-5',-15,1.2,.3,cut=14);P(KNOCK+3,IM+'impactWood_medium_001',-7,.8,.3);P(KNOCK+9,IM+'impactWood_medium_002',-7,.8,.3);P(FISH,OG+'pop-4',-11,1.4,.3,cut=5);[P(FISH+3+i*7,OG+'bubbles-%d'%(1+i%5),-17,1.7,.3-.2*i,cut=8) for i in range(5)]
    P(PRESS,OG+'bubbles-2',-15,1.1,-.2,cut=12);P(PRESS+4,IF+'click_004',-7,.6,-.2);P(CAMEOFF,OG+'spring-1',-9,1.2,-.2,cut=9);P(CAMEOFF,'cork_02',-9,1.1,-.2);P(CAMEOFF+10,OG+'bubbles-4',-17,1.4,-.2,cut=9)
    P(FALL-7,OG+'electric-1',-19,1.,0,cut=7);P(FALL-4,'twang_cable_02',-4,.7,0);P(FALL,'whistle_fall_01',-9,1.1,0,cut=24);P(FALL,OG+'whoosh-1',-5,.7,0,cut=22);bed(OG+'bubbles-1',FALL,LOB,-10,1.1,.1,.1);P(FALL+1,IM+'impactMetal_heavy_002',-7,.6,0);[P(FALL+4+i*5,'clang_pipe_0%d'%(1+i%3),-14,.7,.2*(-1)**i,cut=6) for i in range(4)]
    # first
    P(LOB,'whistle_fall_02',-15,1.4,-.5,cut=11);P(LOB+2,OG+'whoosh-4',-9,1.,-.4);P(LAND,IM+'impactSoft_heavy_001',-3,1.2,-.2);P(LAND,IM+'footstep_concrete_001',-3,1.,-.2);P(LAND+1,'squeak_4',-9,1.1,0,cut=11);bed('vac_loop',LOB,DING,-27,.7,.2,.2);bed('whoosh_long_02',LAND+6,DING-2,-22,.8,.3,.2)
    for i in range(3): P(FIRST+13+i*7,IM+'footstep_concrete_00%d'%i,-9,1.4,0);P(FIRST+13+i*7,OG+'slap-1',-20,1.6,0,cut=4)
    [P(COMB+3+i*4,RP+'cloth1',-15,1.9,0,cut=4) for i in range(3)];P(DING-5,OG+'breath-1',-17,1.4,0,cut=6);P(DING,OG+'bell-1',-9,1.3,0,cut=30);P(DING,'ding_01',-7,1.,0);P(OPEN,IF+'open_002',-14,.5,0);P(OPEN,IM+'impactMetal_medium_001',-13,.8,0);bed(OG+'bubbles-1',OPEN,SPL,-15,.8,.1,.1);P(OPEN+3,OG+'swim-1',-17,.6,0,cut=30);P(TURN+2,RP+'cloth1',-18,1.5,0,cut=6);[P(WAVE+3+i*6,RP+'cloth4',-20,2.,0,cut=3) for i in range(2)];P(SPL-7,'rubber_stretch_02',-11,.7,0,cut=9)
    P(SPL-3,OG+'ocean_wave-1',-1,1.2,0,cut=50,fo=.6);P(SPL,OG+'splash-1',2,.6,0);P(SPL+2,OG+'splash-3',-1,.7,.3);P(SPL+5,OG+'splash-5',-3,.8,-.3);P(SPL,OG+'ground_slam-3',-5,.8,0);[P(SPL+3+i*3,OG+'bubbles-%d'%(1+i),-10,1.2,.1*i,cut=8) for i in range(4)];P(SPL+13,OG+'water_flow-3',-9,1.,0,cut=44,fo=1.2)
    for a,nm,g,pn in((SPL+11,IM+'impactSoft_heavy_001',-4,.1),(SPL+14,'bonk_pan_04',-6,-.5),(SPL+16,IM+'impactSoft_medium_001',-9,-.2),(SPL+18,IM+'footstep_concrete_002',-8,.3)): P(a,nm,g,1.,pn)
    P(WET,OG+'breath-2',-13,.8,0,cut=16);[P(WET+2+i*4,FS+'drip-%d'%(1+i%4),-13-(i%3)*2,1.+.1*(i%4),-.5+.12*i) for i in range(9)];P(WET+12,IM+'impactWood_medium_001',-5,1.1,.3);P(WET+18,IM+'impactWood_medium_002',-5,1.1,.3);P(WET+13,OG+'splash-4',-12,1.4,.3,cut=10);P(WET+18,RP+'cloth1',-15,1.8,-.2,cut=5)
    P(POPP+2,OG+'wind-1',-22,1.3,0,cut=26,fo=.6);P(POPP+20,OG+'wing_flap-2',-17,.8,0,cut=8);P(SNAP3,IM+'impactWood_light_002',0,1.9,.2);P(SNAP3,OG+'twig_snap-1',-3,1.3,.2,cut=5);P(SNAP3+1,OG+'thunder-1',-3,1.,0,cut=80,fo=1.4);P(SNAP3+1,OG+'whoosh-3',-9,.7,0)
    # rain, less and less
    c=[(SNAP3+7,W1+4,-13),(W1+4,W1+20,-19),(W1+20,W2+4,-14),(W2+4,W2+20,-20),(W2+20,SUN+6,-15),(SUN+6,WRIG,-18),(WRIG,SHOW1+10,-21),(SHOW1+10,SHOW2+10,-25),(SHOW2+10,SPIT,-29)]
    for a,b_,db in c: bed(OG+'rain-2',a,b_+5,db,1.,.25,.25)
    for a,ps in((W1,.5),(W2,.4),(IDEA+8,.5)): [P(a+i*5,OG+'squish-%d'%(1+i%5),-14,1.3,ps,cut=6) for i in range(1,4)];P(a+7,OG+'wing_flap-1',-14,1.,ps,cut=8);P(a+7,OG+'whoosh-4',-15,1.,ps)
    P(IDEA,OG+'ding-2',-13,1.7,.3);P(SUN+8,IM+'impactSoft_medium_002',-10,.9,.4);P(SUN+8,OG+'splash-4',-13,1.1,.4,cut=12);P(SUN+16,OG+'breath-3',-13,.95,.4,cut=22);P(SUN+9,OG+'wing_flap-1',-15,1.,.3,cut=8);[P(WRIG+i*3,'squeak_%d'%(1+i%3),-14,1.4,.4,cut=4) for i in range(3)]
    [P(a,'squeak_toy_03',-17,1.5+.1*i,-.4,cut=4) for i,a in enumerate(range(GRIN+16,SHOW1+2,6))];[P(a,'squeak_toy_03',-17,1.5+.1*(i%3),-.4,cut=4) for i,a in enumerate(range(SHOW2+6,SPIT,8))];[P(a,OG+'drink-%d'%(1+i%5),-19,1.4,-.2,cut=6) for i,a in enumerate(range(GRIN+20,SHOW2,11))];[P(a,OG+'bubbles-%d'%(1+i%5),-16,.9,.1,cut=9) for i,a in enumerate(range(GRIN+18,SHOW3,10))]
    for a,pn in((SHOW1-9,-.3),(SHOW2-5,-.1),(SHOW3-3,.1)): P(a,OG+'whoosh-3',-11,1.4,pn,cut=10);P(a+2,OG+'wing_flap-1',-11,1.2,pn,cut=8)
    P(SHOW1+9,OG+'slap-1',-13,1.3,-.4,cut=5);P(SHOW1+10,'boing_02',-14,1.4,-.4,cut=9);P(SHOW2+10,'squeak_2',-13,1.4,-.2,cut=5);P(SHOW2+18,IM+'footstep_concrete_001',-11,1.4,-.3);P(SHOW3+8,OG+'breath-1',-13,.7,.1,cut=8);P(SPIT-4,'rubber_stretch_03',-14,1.1,.1,cut=5);P(SPIT,OG+'spray-1',-5,1.,.1,cut=14);P(SPIT,OG+'splash-3',-7,1.4,.1,cut=14);P(SPIT+2,OG+'wing_flap-1',-9,.9,.1,cut=8);P(SPIT+3,OG+'whoosh-2',-11,1.3,.1,cut=8)
    P(TINY,OG+'whoosh-4',-20,1.,0);P(POPC-14,OG+'pop-1',-19,2.2,0,cut=2);P(POPC-2,FS+'drip-4',-5,1.2,.2);P(POPC,OG+'pop-3',-7,1.3,0,cut=5);P(DRY+3,OG+'clock_tick-3',-25,.8,0,cut=40,fo=.4);[P(DRY+6+i*13,FS+'drip-%d'%(1+i%4),-19,.9,.3*(-1)**i) for i in range(5)];[P(GT4.t0+i*GT4.T,OG+'squish-%d'%(1+i%5),-17,1.2,.5-.08*i,cut=6) for i in range(1,GT4.n+1)]
    for a in(DOWN1,DOWN2): P(a-5,RP+'cloth2',-11,.9,0,cut=7);P(a+1,RP+'cloth3',-9,.9,0,cut=9);P(a+4,IF+'click_002',-20,.8,0)
    P(DOWN2+9,OG+'breath-2',-14,.8,0,cut=16);P(FOLD,OG+'wing_flap-2',-9,.9,0,cut=7);P(FOLD+4,IF+'switch_002',-2,.7,0);P(FOLD+4,OG+'clock_tick-1',-4,.8,0,cut=6);P(CLACK,IM+'impactWood_medium_003',-2,1.2,0);P(CLACK+3,IM+'impactWood_light_001',-9,1.3,0);P(CLACK+6,IM+'impactWood_light_003',-15,1.4,0)
    P(PICK-3,RP+'cloth1',-14,.9,.1);P(PICK+2,IM+'impactWood_light_004',-16,1.2,.1);P(GIVE-7,RP+'cloth3',-15,1.2,.2,cut=8);P(GIVE-3,OG+'breath-1',-17,.8,.1,cut=8);P(GIVE+5,IF+'click_003',-3,1.,.1);P(GIVE+5,IM+'impactWood_light_002',-14,2.,.1);P(GIVE+18,OG+'breath-3',-13,.95,.1,cut=14)
    # outside
    bed(OG+'rain-2',STREET-2,SUNN+10,-10,1.,.1,1.2,90);bed(OG+'rain-3',STREET,SUNN+4,-17,1.,.1,.8,80);P(STREET,RP+'doorOpen_2',-9,1.,0);P(STREET+20,OG+'thunder-1',-17,.6,-.4,cut=110,fo=2.);P(HOLDUP+2,OG+'whoosh-4',-15,1.2,.1);P(OPEN2,OG+'wing_flap-1',-3,.9,.1,cut=9);P(OPEN2,'pop_balloon_02',-12,.7,.1);P(OPEN2,IF+'switch_002',-5,.7,.1);P(OPEN2+5,OG+'pop-1',-16,1.5,.1,cut=2);[P(PALM2+1+i*3,FS+'drip-%d'%(1+i%4),-12,1.2,.3) for i in range(4)]
    P(JOY,OG+'whoosh-3',-9,1.2,.1);P(JOY+1,OG+'wing_flap-2',-9,1.,.1,cut=8);[P(JOY+2+i*4,'ding_0%d'%(1+i%5),-24,1.9,.2*(-1)**i,cut=9) for i in range(4)]
    for w,g,pn,r in(('b',-2,.2,.8),('tove',-4,0.,1.2),('esi',-7,-.2,1.6),('ketut',-3,-.5,1.4)): G=GG[w];[(P(G.t0+i*G.T,OG+'splash-%d'%(1+i%5),-20+g,1.3*r,pn,cut=6),P(G.t0+i*G.T,IM+'footstep_concrete_00%d'%(i%5),-14+g,r,pn)) for i in range(1,G.n+1)]
    P(SUNN,OG+'wind-1',-19,1.2,0,cut=36,fo=.8);[P(STOPW+4+i*11,OG+'bird-%d'%(1+i%5),-19-(i%3)*2,1.,(-1)**i*.5,cut=22) for i in range(10)];P(STOPW+13,FS+'gasp-1',-19,1.3,0,cut=8);[P(STOPW+6+i*9,FS+'drip-%d'%(1+i%4),-20,1.1,.4*(-1)**i) for i in range(6)]
    for w,g,pn,r in(('b',-2,.3,.8),('tove',-4,.2,1.2),('esi',-7,.2,1.6),('ketut',-3,.1,1.4)): G=GL[w];[P(G.t0+i*G.T,IM+'footstep_concrete_00%d'%(i%5),-13+g-i*.6,r,min(.8,pn+.08*i)) for i in range(1,min(G.n,11))]
    P(ALONE+1,OG+'whoosh-4',-18,1.3,.2);P(CAMLK,OG+'whoosh-4',-25,1.7,0)
    for a in(RS1,RS2): P(a-6,RP+'cloth2',-8,1.2,0,cut=6);P(a+1,'zip_0%d'%(1+a%4),-12,1.1,0,cut=8);P(a+2,RP+'cloth3',-5,1.4,0,cut=8);P(a+5,IF+'click_002',-16,1.,0)
    P(HANDUP-1,OG+'whoosh-4',-14,1.2,.2);P(SNAP4,IM+'impactWood_light_002',2,1.9,.2);P(SNAP4,OG+'twig_snap-1',-1,1.3,.2,cut=5);P(SNAP4+2,OG+'thunder-1',4,.9,0,cut=60)
    c=[0,CARA,CREAK,BANG,TICK,POUR,H7,FULLA,UNDER,FALL,LOB,OPEN,SPL,WET,SNAP3,SUN,SPIT,TINY,FACES,STREET,JOY,SUNN,LEAVE+8,SNAP4,END];lv=[-21,-22,-22,-18,-23,-21,-22,-21,-24,-19,-20,-24,-18,-23,-21,-20,-20,-25,-23,-23,-18,-18,-23,-17];nm='late lift creak bang job rain seven full under fall first open splash wet lobby beach spit nobody whole street joy sun alone snap'.split()
    k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
