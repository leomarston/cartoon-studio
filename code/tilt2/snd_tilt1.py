"""snd_tilt1.py: One Inch. A guitar, a hand that claps, a trumpet that is too proud, and a polka on two small wheels. python3 snd_tilt1.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/tilt2']
from snd_kit import *
from tilt1 import *
N=END;FS='freesound/';IF='interface-sounds/'
def music():
    from snd2d import I;I.update(ac=(0,21,.18,.9,.25),kt=(128,0,-.25,1.1,.22))
    b=Band('tilt1',N);n,seq,ch=b.n,b.seq,b.ch
    # a horse's pace
    T=10.5
    def hab(a,e,v=58):       # the guitar of the plain: low note, chord, chord
        C=[('E2','B3 E4 G#4'),('E2','B3 E4 G#4'),('F2','A3 C4 F4'),('F2','A3 C4 F4'),('G2','B3 D4 G4'),('F2','A3 C4 F4'),('E2','B3 E4 G#4'),('E2','B3 D4 G#4')];k=0;f=a
        while f<e-6: r,c=C[k%8];n('gt',f,9,r,v);n('gt',f+T*1.5,5,c.split()[0],v-12);ch('gt',f+T*2,7,c,v-8);n('gt',f+T*3,6,c.split()[2],v-14);f+=T*4;k+=1
    def polka(a,e,v=54,tp=0,s=8.):    # two small wheels
        M='G4 E4 C5 E4 G4 E4 C5 r A4 F4 D5 F4 B4 G4 C5 r'.split();k=0;f=a
        while f<e-3: M[k%16]!='r' and n('cl',f,s*.55,M[k%16],v,);k%2==0 and n('pz',f,5,('C3','G2','F2','G2')[(k//4)%4],v-4);k%2==1 and ch('ac',f,3,('E4 G4','E4 G4','F4 A4','F4 B4')[(k//4)%4],v-14);f+=s;k+=1
    hab(12,KNOCK-8,58);seq('tp',30,T,'B4 r C5 B4 r A4 G#4 r',52,T*1.2);[n('gui',SCR+3+i*7,5,i%3,50) for i in range(6)];seq('fl',BIRDS,1.6,'E6 G#6 B6 E6 G#6 B6 E6',46,1.4)
    n('bn',BOW1+4,12,'E2',58);n('bn',BOW1+20,8,'B2',50)
    for f,p in((K1,0),(K2,0),(K3,0)): n('wb',f,2,p,66);n('pzb',f,5,'E2',66)
    for i in range(4): n('clv',K3+18+i*8,1.5,0,36-4*i)
    seq('pz',GO,8,'B3 G#3 F3',50,4.);n('cui',EY1,4,1,40);n('cui',EY2,4,2,40);seq('mt',TURN,4,'B4 E5',60,5.)
    ch('tr',FACE,30,'E2 B2',48);n('scr',FACE+12,22,0,46)
    for i,p in enumerate('E2 F2 G2 G#2 B2 D3 E3'.split()): n('tb',UP-4+i*4,5,p,70+i*5);n('tu',UP-4+i*4,5,p.replace('3','2').replace('2','1') if 0 else p,60+i*4)
    n('tim',UP-4,30,'E2',74);ch('bs',UP+24,20,'E3 G#3 B3 E4',98);n('jc',UP+24,20,0,66);n('tim',UP+24,14,'E2',96)
    seq('tu',BOWM,9,'E2 B1',64,9.);seq('bn',BOWP,8,'B3 E3',58,7.)
    # a duel, with everything that belongs to it
    def paso(a,e,v=70,s=6.,tr=0):
        R=['E3','E3','F3','E3'];M='E5 r F5 E5 D5 C5 B4 r C5 D5 C5 B4 A4 G#4 B4 r'.split();k=0;f=a
        while f<e-2:
            k%2==0 and n('tu',f,4,('E2','B1')[(k//2)%2],v-6);k%2==1 and (ch('gt',f,4,'E4 G#4 B4',v-8),n('clp',f,1.5,k%3,v-22));n('kt',f,1.5,'C#6',v-24);n('kt',f+s/2,1.5,'C#6',v-32);M[k%16]!='r' and n('tp',f,s*.8,M[k%16],v-2);f+=s;k+=1
    [n('sn',BACK+4+i*2,1.6,1,18+i*1.2) for i in range(20)];n('clp',BACK+44,2,0,50) if 0 else None;paso(CHG,FING-1,74,5.5)
    for i in range(int((FLICK-6-FING)/5)): n('pz',FING+i*5,3,('E4','F4')[i%2],58);n('kt',FING+i*5,1.2,'C#6',36);i%4==0 and n('cui',FING+i*5,4,0,40)
    seq('cl',FING+14,9,'G#4 r B4 r',46,8.);n('slp',FLICK,3,0,86);seq('xy',FLICK+1,1.5,'E6 D6 C6 B5 A5 G#5 F5 E5 D5',70,1.4);n('tim',SLIDE-12,8,'B2',66);n('clv',SLIDE+6,1.5,0,44)
    paso(CH2,UNDER+20,74,5.5);seq('bn',UNDER+24,4,'E3 F3 G#3',52,3.);n('tp',POKE,5,'B5',92);ch('bs',POKE,5,'F3 B3 E4 G#4',104);n('jc',POKE,12,0,66);seq('pic',POKE+2,1.4,'E6 F6 G#6 B6',60,1.3)
    n('tim',LAND-9,16,'E2',104);n('bd',LAND-9,10,0,100);n('tbf',LAND+4,12,'E3',72);seq('tu',GRAB-6,5,'E2 F2 G#2',64,4.6);seq('hp',GRAB+3,1.5,'E3 G#3 B3 E4 G#4 B4 E5 G#5 B5',58,10.)
    seq('bn',LIFT+4,8,'E3 G#3 E3',50,6.);n('cui',LIFT+18,6,1,42)
    # a girl, an apple, two wheels
    n('kal',BRE+6,8,'B4',40);n('tri',TRI,10,0,46);n('tri',TRI+4,10,0,40);seq('pic',WHI,3,'E6 B6',70,4.);n('whs',WHI,8,0,66)
    polka(ROAD,PANIC,60,0,7.);seq('xy',PANIC,1.4,'E5 F5 G5 G#5 A5 A#5 B5 C6 C#6 D6',74,1.3);ch('tr',PANIC,FRZ-PANIC,'E4 F4 B4',56);n('clv',FRZ,2,0,72);n('wb',FRZ+1,2,1,54)
    polka(FRZ+10,ARR-6,44,0,8.);n('pz',ARR,5,'C4',44);n('pz',ARR+8,5,'G3',44);n('cel',CAPH,8,'E5',44);n('cel',CAPH+3,8,'G5',40)
    n('vn',SEE,WATCH-SEE-4,'B5',30);n('cb',SEE,20,'E2',44);seq('cel',TIPH,6,'E6 C6',52,8.);[n('clv',WATCH+i*6,1.5,0,34) for i in range(3)];polka(LEAVE+8,GONE-4,50,0,6.)
    # it laughs
    n('cui',OPENS,4,1,40);n('cui',OPENS+7,4,2,40);seq('bn',OPENS+12,6,'G3 E3',46,6.);seq('xy',TICK_,2.2,'E5 G5 E5 G5 F5 A5 F5 A5 G5 B5 G5 B5',56,2.)
    for i in range(6): n('tu',LAUGH+i*3.2,2.2,('E2','G2','E2','F2','D2','E2')[i],78);n('bn',LAUGH+i*3.2,2.,('E3','G3','E3','F3','D3','E3')[i],64)
    f=SPIN-2;k=0;g=5.
    while f<BELL-2: n('gt',f,3,('E3','B3','E4','G#4','B4','G#4','E4','B3')[k%8],64);n('kt',f,1.2,'C#6',40);k%3==0 and n('tp',f,3,('E5','F5','G#5','A5','B5','C6','D6','E6')[(k//3)%8],62);g=max(2.4,g-.18);f+=g;k+=1
    n('tim',DROP+14,8,'B2',70);n('tbf',FALLS+4,20,'G2',84);n('tri',BELL,8,0,56);n('tri',BELL+3,8,0,50);n('clv',BELL+4,2,0,66)
    # one inch
    n('vn',INCH,BACKP-INCH-6,'E6',28);ch('tr',INCH,BACKP-INCH-6,'E5 F5',24);seq('pz',INCH+4,8,'E3 F3 E3',40,4.);n('mt',PEEK+6,10,'B4',46)
    polka(BACKP,J1-8,50,0,8.);seq('pz',J1-2,2,'C4 E4 G4 C5',54,2.4);n('pz',J1+13,5,'C3',56);seq('pz',J2-2,2,'C4 E4 G4 B4 D5',56,2.4);n('pz',J2+13,5,'G2',58);seq('cl',J2+16,5,'E4 D#4 D4',44,5.)
    seq('gt',HELP,6,'E3 B3 E4 G#4',60,8.);n('mt',HELP+6,8,'E5',58);seq('hp',HELP+22,3,'E3 G#3 B3 E4 G#4 B4 E5 G#5 B5',50,9.);n('cel',J3+8,8,'E6',50)
    seq('tb',PULL,5,'E3 D#3 D3 C#3 C3',62,5.4);ch('tr',PULL,TONK-PULL,'E4 G4 A#4',44)
    n('tim',TONK,24,'E2',112);n('bd',TONK,14,0,108);ch('bs',TONK,5,'E2 B2 E3',96);n('gong',TONK,40,0,52);n('jc',TONK,18,0,60)
    seq('mt',TONK+12,5,'G4 A4',44,5.);seq('cb',HEADT,8,'E2 F2 F#2',48,9.);n('flx',HEADT+4,14,0,40);polka(RIDE2+4,FLAT-4,54,0,6.5)
    # he has won
    n('pz',FLAT+4,5,'E4',48);n('pz',FLAT+10,5,'B4',48);seq('tp',MUS,3.5,'B4 E5 G#5',84,3.4);n('tp',MUS+7,0 or 1,'B5',1) if 0 else None;n('tp',MUS+10.5 if 0 else MUS+7,12,'B5',90);ch('bs',MUS+7,12,'E3 G#3 B3',80);n('cym',MUS+7,16,0,52)
    for i in range(3): f=DANCE+i*7;ch('gt',f,4,'E3 B3 E4 G#4',76);n('clp',f+3.5,1.5,i%3,54);n('kt',f,1.2,'C#6',52);n('kt',f+1.8,1.2,'C#6',44);n('kt',f+3.5,1.2,'C#6',52);n('clp',f,1.5,(i+1)%3,60)
    n('gt',DANCE+22,12,'E2',70);ch('gt',DANCE+22,14,'E3 B3 E4 G#4 B4',74);n('kt',DANCE+22,1.2,'C#6',60)
    n('tu',FEEL,8,'E2',54);n('tu',FEEL+8,8,'D2',50);n('cel',DAISY+3,12,'B5',48);T2=11.;seq('oca',DAISY+6,T2,'B4 G4 A4 F#4',50,T2);seq('gt',DAISY+6,T2/2,'E3 B3 G4 B3 D3 A3 F#4 A3',44,T2)
    seq('oca',GIVE+4,T2,'G#4 B4 E5',56,T2);seq('gt',GIVE+4,T2/2,'E3 B3 E4 G#4 B4 G#4',48,T2);n('cel',PIN,16,'E6',58);ch('st',PIN,40,'E4 G#4 B4',44);n('bn',BOW3+4,10,'E3',50)
    T3=13.;f=SLEEP+2;seq('gt',f,T3/2,'E3 B3 E4 G#4 E4 B3 A2 E3 A3 C#4 A3 E3 B2 F#3 B3 D#4 B3 F#3 E3 B3 E4 G#4',44,T3*1.4);seq('oca',f+T3,T3,'B4 r C#5 A4 r B4 r G#4',46,T3);ch('st',COVER,50,'E4 G#4 B4 E5',36);n('cel',COVER+4,14,'G#5',38);n('tri',COVER+10,8,0,28)
    # and in the morning
    polka(P2R-6,CAPO-12,52,0,7.5);n('hp',DAWN,14,'C4',44);seq('hp',DAWN,2.,'C4 E4 G4 C5 E5 G5',46,14.);n('pz',CAPO,5,'E4',48);n('pz',TAKE,5,'G4',50);n('cel',TAKE,8,'C6',46);n('cui',TAKE+2,4,1,30);n('pz',CAPB-4,5,'G4',48);n('cel',CAPB-2,8,'E6',46)
    polka(OFF2+4,HALT-2,54,0,6.5);n('clv',HALT,2,0,70);n('cb',HALT+2,12,'C2',40);ch('tr',SLOW,PEEP-SLOW,'G4 G#4',34);n('bn',SLOW+6,14,'G#2',44);n('wb',PEEP,2,1,58);n('wb',PEEP+16,2,0,62)
    ch('gt',END-14,10,'E3 B3 E4 G#4 B4',82);ch('bs',END-14,5,'E3 G#3 B3 E4',86);n('kt',END-14,1.2,'C#6',60);n('kt',END-12,1.2,'C#6',52);n('kt',END-10,1.2,'C#6',60);n('clp',END-10,1.5,0,60);b.save()
def mix():
    k=Kit('tilt1',N);P,SR=k.P,k.SR;IM_=IM
    for f in range(0,N,150): P(f,OG+'crickets-%d'%(1+(f//150)%3) if f<DAWN-20 else OG+'forest-1',-36 if f<1500 else -30 if f<DAWN-20 else -30,1.,.2,cut=160,fi=.6,fo=.8)
    for f in range(0,N,220): P(f,OG+'wind-%d'%(1+(f//220)%2),-37,.8,-.2,cut=230,fi=1.,fo=1.)
    clop=lambda f,g,pan=0.,r=1.:(P(f,'bonk_coconut_0%d'%(1+int(f)%4),g,r,pan,cut=5))
    f=0.;i=0
    while f<KNOCK-2: clop(f,-13 if i%2 else -16,-.3+f*.002,(1.,1.12)[i%2]);f+=5.25;i+=1
    creakS=lambda f,g,r,pan=0.,c=14:P(f,RP+'creak%d'%(1+int(f)%3),g,r,pan,cut=c)
    creakS(SCR,-14,.7,.5);[P(SCR+3+i*7,OG+'sawing-1',-22,1.5,.5,cut=5) for i in range(6)];creakS(BIRDS+6,-15,.8,.5);[P(BIRDS+i*2,OG+'wing_flap-1',-17,1.3+.1*i,.5,cut=6) for i in range(4)]
    P(BOW1,RP+'handleSmallLeather',-17,1.1,-.1);P(BOW1+3,RP+'metalPot1',-21,1.4,-.1,cut=7);P(BOW1+20,RP+'metalPot2',-20,1.3,-.1,cut=6)
    for f in(K1,K2,K3): P(f,IM+'impactWood_heavy_00%d'%(f%5),-3,.9,.1);P(f,IM+'impactWood_medium_002',-6,.8,.1);P(f,OG+'wood_chop-1',-16,.7,.1,cut=8)
    [P(K3+18+int(i*7),IM+'footstep_concrete_00%d'%(i%5),-22,1.4,-.1) for i in range(4)];[P(GO+i*8,IM+'impactMetal_light_00%d'%i,-17,1.3,-.2,cut=4) for i in range(3)]
    for f,r in((EY1,1.),(EY2,1.15)): P(f,RP+'doorOpen_1',-12,1.5*r,.1,cut=6);P(f+3,IM+'impactWood_light_002',-9,1.1*r,.1);creakS(f,-15,1.6*r,.1,6)
    [P(FACE+8+i*9,IM+'impactWood_light_00%d'%i,-24,1.6,0,cut=2) for i in range(2)]
    # it stands up
    P(UP-8,OG+'ground_slam-3',-9,.55,.1,cut=30);creakS(UP-4,-3,.42,.1,30);creakS(UP+6,-5,.55,.2,24);P(UP,'crash_wood_03',-10,.55,.1,cut=26);P(UP+4,OG+'thunder-1',-17,.8,.1,cut=40);[P(UP+2+i*3,IM+'impactMining_00%d'%(i%5),-12-i,.7,.1,cut=8) for i in range(7)];P(UP+26,OG+'breath-1',-10,.4,.1,cut=30);P(UP+10,OG+'whoosh-1',-10,.5,.1);P(STAND,IM+'impactWood_heavy_002',-9,.6,.1)
    creakS(BOWM,-7,.5,.1,20);P(BOWM+4,OG+'whoosh-2',-15,.5,.1);P(BOWP,RP+'metalPot1',-18,1.4,-.2,cut=7);creakS(BACK-6,-12,.6,.1,12)
    st=lambda f,g=-14,pan=0.:(P(f,IM+'impactMetal_light_00%d'%(int(f)%5),g,1.25+.05*(int(f)%3),pan,cut=3),P(f,IM+'footstep_grass_00%d'%(int(f)%5),g+4,1.1,pan))
    [st(BACK+i*7.5,-16,-.3) for i in range(5)];[P(BACK+42+i*5,'footstep_heel_01',-22,1.,-.5,cut=3) for i in range(2)]
    f=CHG
    while f<FING: st(f,-11,-.4+.4*(f-CHG)/24);f+=4.5
    P(FING,IM+'impactBell_heavy_001',-8,1.5,-.1);P(FING,'bonk_pan_02',-9,1.3,-.1,cut=6);f=FING+1
    while f<FLICK: st(f,-13,-.1);f+=3.
    [P(FING+18+i*7,OG+'sawing-1',-26,2.,.2,cut=4) for i in range(3)];P(FLICK-9,RP+'creak3',-10,1.8,-.1,cut=8);P(FLICK,IM+'impactBell_heavy_003',-3,1.6,-.1);P(FLICK,'boing_02',-10,1.2,-.1,cut=14);P(FLICK+1,OG+'whoosh-3',-6,1.4,-.4);P(SLIDE-12,'body_fall_02',-10,1.1,-.5);P(SLIDE-12,'clang_pipe_01',-15,1.4,-.5,cut=8);P(SLIDE-11,OG+'dig-1',-12,1.2,-.5,cut=12)
    f=CH2
    while f<UNDER+20: st(f,-11,-.4+.6*(f-CH2)/42);f+=4.2
    creakS(CH2+8,-8,.5,.1,14);P(UNDER,OG+'whoosh-4',-12,.8,.1);P(UNDER+24,RP+'metalPot3',-17,1.4,.3,cut=5);P(POKE-2,OG+'whoosh-4',-13,1.8,.3);P(POKE,OG+'arrow-1',-9,1.2,.3);P(POKE,'squeak_toy_03',-13,.5,.2,cut=7);P(POKE+1,OG+'whoosh-1',-8,.7,.1);creakS(POKE,-5,1.4,.1,8)
    P(LAND-9,OG+'ground_slam-1',2,.7,.1);P(LAND-9,'crash_wood_05',-6,.6,.1,cut=20);P(LAND-9,IM+'impactMining_001',-4,.6,.1);[P(LAND-5+i*3,IM+'impactMining_00%d'%(i%5),-15-i,1.,.1,cut=6) for i in range(4)];creakS(LAND+4,-9,.6,.1,10);creakS(GRAB-6,-7,.7,.2,12);P(GRAB+2,OG+'slap-1',-9,.7,.3,cut=6);P(GRAB+3,RP+'metalPot1',-9,1.2,.3,cut=8);P(GRAB+4,OG+'whoosh-2',-7,.9,.3);creakS(LIFT-10,-8,.9,.2,12)
    [P(LIFT+4+i*12,RP+'metalPot%d'%(1+i%3),-22,1.5,.3,cut=5) for i in range(3)];[creakS(LIFT+2+i*12,-18,1.4,.3,8) for i in range(3)]
    # the girl
    P(BRE+3,'bite_apple_01',-6,1.1,.1);[P(BRE+8+i*4,OG+'eat-%d'%(1+i),-15,1.3,.1,cut=4) for i in range(2)];BL=lambda f,g,pan:(P(f,OG+'bicycle_bell-1',g,1.1,pan,cut=26))
    BL(TRI,-17,.7);P(WHI+1,'gse_none' if 0 else OG+'steam_whistle-1',-30,2.4,.1,cut=10)
    [P(f,'click_1',-25,1.6,.5-.4*(f-ROAD)/30,cut=2) for f in range(ROAD,PANIC,4)];P(PANIC,'squeak_toy_03',-17,.6,0,cut=6);creakS(PANIC,-5,1.2,0,8);creakS(PANIC+7,-5,1.4,0,6);P(FRZ,IM+'impactWood_heavy_001',-2,.9,0);P(FRZ+2,IM+'impactPlank_medium_001',-4,1.3,0);P(FRZ+4,IM+'impactPlank_medium_002',-4,1.4,0);P(FRZ,RP+'metalPot1',-11,1.6,.3,cut=4)
    [P(f,'click_1',-22,1.6,.5-.3*(f-FRZ)/44,cut=2) for f in range(FRZ+4,ARR-10,4)];P(ARR-14,'balloon_squeak' if 0 else FS+'tire_skid-1',-25,1.8,.3,cut=8);P(ARR,IM+'footstep_grass_001',-12,1.,.3);P(ARR+14,IM+'impactMetal_light_002',-13,1.3,.2,cut=6);P(CAPH-10,RP+'cloth1',-17,1.4,.3);P(CAPH,IM+'impactSoft_medium_001',-12,1.5,.3);P(CAPH+7,OG+'breath-2',-14,1.1,.3,cut=14);P(DRINK,'cork_02',-10,1.2,.3);[P(DRINK+12+i*5,OG+'drink-%d'%(1+i%3),-13,1.1+.05*i,.3,cut=4) for i in range(3)];P(SEE-3,FS+'gasp-2',-15,1.2,.3,cut=8);[P(SEE+3+i*4,FS+'drip-%d'%(1+i),-15,1.2,.3) for i in range(3)]
    P(TIPH-2,RP+'metalPot2',-13,1.5,.3,cut=5);P(TIPH+22,IM+'impactBell_heavy_001',-20,1.8,.3,cut=8);[P(WATCH+i*4,OG+'clock_tick-%d'%(1+i%2),-15,1.4,.3,cut=3) for i in range(4)];P(LEAVE+4,IM+'impactMetal_light_001',-15,1.3,.2,cut=5);[P(f,'click_1',-21,1.6+.01*(f-LEAVE),.2-.8*(f-LEAVE)/40,cut=2) for f in range(LEAVE+14,GONE,3)]
    # it laughs, it turns, it falls
    for f in(OPENS,OPENS+7): P(f,RP+'doorOpen_1',-12,1.6,.1,cut=6);P(f+2,IM+'impactWood_light_002',-10,1.2,.1)
    P(OPENS+14,OG+'breath-3',-9,.4,.1,cut=26);[P(TICK_+i*3,OG+'pencil-1',-21,1.8,.2,cut=3) for i in range(5)];[(P(LAUGH+int(i*3.2),IM+'impactPlank_medium_00%d'%(i%5),-9,1.5,.1,cut=3),creakS(LAUGH+int(i*3.2),-13,1.7,.1,4)) for i in range(6)]
    f=SPIN-2;g=6.;i=0
    while f<BELL-4: P(f,OG+'whoosh-%d'%(1+i%2),-9,.7+.04*i,(-.4,.4)[i%2],cut=8);i%2 and creakS(f,-13,1.+.05*i,0,5);g=max(3.2,g-.25);f+=g;i+=1
    P(DROP,OG+'whoosh-4',-11,1.,.4);P(DROP+14,'body_fall_01',-8,1.1,.4);P(DROP+14,'clang_pipe_02',-12,1.3,.4,cut=9);P(FALLS,RP+'creak1',-1,.4,0,cut=28);P(FALLS+8,'crash_wood_01',-13,.6,0,cut=18);P(BELL-10,OG+'whoosh-1',-9,.6,0)
    BL(BELL,-9,-.6);P(BELL+1,IM+'impactWood_heavy_003',-6,1.1,0);P(BELL+2,IM+'impactPlank_medium_003',-7,1.5,0);P(BELL+4,RP+'metalPot1',-16,1.6,.3,cut=4)
    [P(INCH+4+i*12,OG+'heartbeat-1',-10,1.15,0) for i in range(3)];creakS(INCH+10,-16,1.9,0,10);P(PEEK,RP+'handleSmallLeather',-18,1.2,.2);[P(PEEK+4+i*5,IM+'impactMining_002',-24,2.,-.1,cut=3) for i in range(2)]
    [P(f,'click_1',-21,1.6,-.7+.4*(f-BACKP)/20,cut=2) for f in range(BACKP,J1-28,4)];P(J1-26,IM+'impactMetal_light_002',-14,1.3,-.3,cut=6);[P(J1-24+i*5,IM+'footstep_grass_00%d'%(i%5),-12,1.1,-.2+.1*i) for i in range(4)]
    for a,j in((J1,86),(J2,110)): P(a-1,OG+'whoosh-4',-14,1.5,.2);P(a+6,FS+'chop_food-4' if 0 else OG+'whoosh-5',-20,1.9,.2,cut=5);P(a+13,IM+'footstep_grass_003',-9,.9,.2);P(a+13,IM+'impactSoft_heavy_001',-12,1.2,.2)
    P(J2+16,OG+'breath-2',-13,1.1,.2,cut=14);[st(HELP+i*6,-14,-.2+.1*i) for i in range(4)];P(HELP+22,RP+'metalPot3',-15,1.2,.1,cut=6);P(HELP+30,RP+'cloth2',-14,1.,.1);P(J3,OG+'whoosh-3',-9,1.1,.1);creakS(J3,-13,1.6,.1,8);P(J3+8,OG+'slap-1',-10,.9,.2,cut=6)
    P(PULL,RP+'creak1',0,.36,.1,cut=30);creakS(PULL+8,-4,.5,.1,18);[P(PULL+3+i*5,RP+'creak3',-9,.7-.05*i,.1,cut=7) for i in range(4)]
    P(TONK,OG+'ground_slam-4',4,.65,0);P(TONK,IM+'impactWood_heavy_003',1,.5,0);P(TONK,'crash_wood_05',-5,.55,0,cut=24);P(TONK,IM+'impactMining_003',-3,.5,0);[P(TONK+5+i*4,IM+'impactMining_00%d'%(i%5),-15-i,1.1,.1,cut=6) for i in range(5)];P(TONK+2,RP+'metalPot1',-9,1.4,0,cut=8);P(TONK+8,RP+'cloth1',-16,1.4,.2)
    P(HEADT,RP+'creak3',-13,.7,0,cut=20);P(RIDE2-5,RP+'cloth3',-18,1.3,.2,cut=5);[P(RIDE2+4+i*5,IM+'footstep_grass_00%d'%(i%5),-14,1.1,.1-.15*i) for i in range(6)];BL(RIDE2+30,-22,-.8)
    # he has won
    P(FLAT+4,RP+'doorOpen_1',-12,1.6,.1,cut=6);P(FLAT+10,RP+'doorOpen_1',-12,1.7,.1,cut=6);P(MUS-1,OG+'whoosh-4',-16,1.7,-.2);P(MUS+1,'boing_ruler_01',-17,1.8,-.2,cut=8);[(st(DANCE+7+i*7,-9,-.2),P(DANCE+7+i*7,RP+'metalPot%d'%(1+i),-13,1.4,-.2,cut=5)) for i in range(3)]
    creakS(FEEL-4,-9,.6,.1,16);P(DAISY-6,OG+'pop-4',-11,1.4,.1,cut=5);creakS(DAISY,-10,.8,.2,12);P(DAISY+16,OG+'breath-3',-12,.42,.1,cut=26);creakS(GIVE-2,-10,.6,0,14);P(PIN,OG+'pop-1',-11,1.6,-.2,cut=3);P(BOW3+3,RP+'metalPot1',-17,1.4,-.2,cut=7)
    for i,f in enumerate(range(SLEEP+8,DAWN-20,34)): P(f,FS+'snore-1',-19,1.5,-.2,cut=22,fi=.1,fo=.3)
    creakS(CLOTH-8,-13,.6,-.1,14);P(CLOTH+1,'cloth_rip_01',-15,1.2,-.1,cut=6);P(CLOTH+6,OG+'whoosh-5',-17,.8,-.2);P(COVER+2,'cloth_rustle_01',-11,.9,-.2);[clop(NIB-26+i*5,-19,-.5) for i in range(5)];[P(NIB+4+i*11,OG+'eat-%d'%(1+i%4),-18,.8,-.3,cut=5) for i in range(3)]
    # and in the morning
    P(DAWN,FS+'rooster-1',-17,1.05,.5,cut=50);[P(DAWN+10+i*37,OG+'bird-%d'%(1+i%5),-26,1.,(-.5,.5)[i%2],cut=24) for i in range(6)];[P(DAWN+6+i*22,OG+'eat-%d'%(1+i%4),-23,.8,-.4,cut=5) for i in range(9)]
    [P(f,'click_1',-21,1.6,.6-.3*(f-DAWN)/40,cut=2) for f in range(DAWN,CAPO-16,4)];BL(DAWN+6,-20,.6);P(CAPO-6,IM+'impactMetal_light_002',-14,1.3,.2,cut=6);P(CAPO-2,RP+'cloth1',-17,1.4,.3);creakS(CAPO+4,-13,1.1,.1,10);P(TAKE,IM+'impactSoft_medium_001',-13,1.5,.2);P(TAKE+6,'cork_02',-12,1.2,.3);[P(DR2+6+i*5,OG+'drink-%d'%(1+i%3),-13,1.1,.3,cut=4) for i in range(3)];creakS(CAPB-4,-15,1.2,.1,8);P(CAPB+3,RP+'cloth2',-16,1.4,.3,cut=6);creakS(CAPB+9,-14,1.,.1,10)
    [P(f,'click_1',-21,1.7,.1-.7*(f-OFF2)/46,cut=2) for f in range(OFF2+6,HALT-2,3)];P(HALT-3,FS+'tire_skid-1',-20,1.9,-.5,cut=8);creakS(SLOW,-17,2.,-.5,12);P(PEEP,RP+'doorOpen_1',-14,1.8,.2,cut=5);P(PEEP+15,IM+'impactPlank_medium_001',-5,1.4,.2);P(PEEP+17,OG+'pop-1',-22,1.6,-.5,cut=2)
    c=[0,KNOCK,FACE,UP-4,BOWM,BACK,FING,CH2,LIFT,BRE,ROAD,PANIC,FRZ+4,SEE-4,WATCH,OPENS,TICK_,BELL,BACKP,HELP,PULL,HEADT,FLAT,DANCE+26,SLEEP,DAWN,HALT,END];nm='ride knock face up bow back finger under lift girl road panic freeze see watch open laugh inch cap help pull tilt won daisy sleep dawn halt'.split();lv=[-21,-24,-24,-19,-23,-20,-22,-19,-23,-27,-21,-20,-26,-28,-23,-24,-19,-28,-23,-22,-21,-23,-19,-22,-22,-22,-22]
    k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.7)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
