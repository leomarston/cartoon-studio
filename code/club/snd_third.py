"""snd_third.py: The Third One. A bassoon that tries to be quiet, china, and a cup with a muted trumpet. python3 snd_third.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/club']
from snd_kit import *
import third as X
from third import *
N=END;FS='freesound/';IF='interface-sounds/';CS='casino-audio/'
def music():
    b=Band('third',N);n,seq,ch=b.n,b.seq,b.ch
    def cupt(f,v=78,s=5,low=False):      # the cup's tune: it is still here
        seq('mt',f,s,'G4 A#4 B4',v,s*.8);n('mt',f+3*s,s*2.6,'D5',v+8);n('wb',f+3*s,2,1,52)
        low and (n('tu',f,s,'G2',64),n('tu',f+2*s,s,'D2',60),n('tu',f+3*s,s*2,'G2',70))
    def sigh(f,v=58): seq('oca',f,9,'E5 D5 C5',v,9.);ch('gt',f,26,'C3 G3 E4',46)
    # careful
    seq('bn',14,9,'C3 r D#3 r G3 r D#3',58,5.);seq('pz',18,18,'G4 C4 G4',40,4.)
    n('cel',SHINE+1,16,'G6',66);n('tri',SHINE+1,10,0,44);seq('hp',SHINE-4,1.6,'C5 E5 G5 C6',44,10.)
    seq('pz',PUT-6,10,'C4 D4 D#4 E4 F4',44,3.);ch('tr',PUT-4,40,'G4',26);n('kal',PUT+31,8,'C6',44);sigh(EXH)
    seq('bn',P2+2,8,'C3 r D#3 r',56,5.);seq('bn',UP2,9,'G3 r D#3',50,5.)
    n('pz',APART,5,'C4',70);n('pz',APART+3,5,'C#4',74);n('clv',APART+4,1.5,0,40);n('wb',LL,1.5,0,54);n('wb',LR,1.5,2,54);seq('bn',HIDE-2,3,'G3 F3 D#3 D3 C3',60,2.6);seq('oca',WHIS+5,5,'G5 A5 G5 E5',50,4.4)
    # a glass
    ch('tr',GLA,PLING-GLA,'G4 G#4',30);seq('pz',GLA+4,11,'C4 r D4 r',40,3.);n('gl',PLING,16,'C7',62);seq('xy',PLING+4,1.2,'G5 F5 D#5 D5 C5 G4',52,1.2)
    n('cb',CRASH+18,14,'C2',44);n('pz',CRASH+28,4,'D#4',44)
    # tick. it climbs out
    for q,p in((40,'C5'),(50,'D#5'),(55,'F#5'),(61,'A5'),(68,'C6'),(78,'D#6')): n('xy',TICK+q,4,p,76);n('cel',TICK+q,12,p,60);n('pzb',TICK+q,4,'C2',52)
    ch('tr',TICK+24,54,'C4 F#4',38);n('scr',TICK+58,20,0,46);n('flx',EYE+2,14,0,40);seq('cel',EYE+3,2,'D#6 C6 A5',48,6.)
    # one, two ..
    seq('bn',SL1,4,'C3 D#3 F#3',54,3.);seq('bn',SL2,4,'D3 F3 G#3',54,3.);n('cb',KN-2,20,'C2',40)
    seq('xy',DREI,5,'C5 D#5 G5',86,4.);seq('pz',DREI,5,'C4 D#4 G4',70,4.);n('xy',F1,6,'C5',90);n('pz',F1,6,'C3',80);n('xy',F2,6,'D#5',90);n('pz',F2,6,'D#3',80);n('cui',H3+3,8,1,54);ch('tr',H3,40,'G4 A4',42);seq('cb',TURN,9,'C2 B1',56,9.)
    # the good china
    seq('hp',CAB-6,1.5,'C4 E4 G4 B4 C5 E5 G5 B5 C6 E6',58,24.);ch('st',CAB,48,'C4 E4 G4 C5',56);ch('hn',CAB,46,'C3 G3',46)
    for f,p in((CAB+12,'G6'),(CAB+22,'B6'),(CAB+31,'E6'),(CAB+40,'C7')): n('cel',f+1,14,p,58)
    ch('bs',HOR+3,9,'C3 F#3 B3 F4',104);n('tim',HOR+3,14,'C2',96);n('jc',HOR+3,18,0,70);ch('tr',HOR+8,22,'F#4 G4',40);n('wb',HOR+26,1.5,0,50);n('wb',HOR+33,1.5,2,50)
    cupt(CUPS+4,70,6,True);n('tri',CUPS+20,8,0,40);n('cui',CUPS+31,5,0,34)
    seq('cl',IDEA+3,2.2,'G4 A4 B4 C5 D5 E5',62,2.);n('cel',IDEA+16,12,'G6',66);n('tri',IDEA+16,8,1,40)
    # the attempts: a small jazz that thinks it can do it
    S=10.;L='G2 A#2 B2 D3 G2 F2 D2 E2 F2 A2 B2 C3 D3 C3 B2 A#2'.split()
    def groove(a,e,o=0):
        k=0;f=a
        while f<e-2: n('ub',f,S*.9,L[(k+o)%16],74);n('jh',f+S/2,1.5,k%3,34);k%2 and n('js',f,1.5,2,30);k%4==0 and n('jk',f,3,0,38);f+=S;k+=1
    groove(SHOW,DROP-6);seq('cl',SHOW+2,5,'D5 r D5 F5 r D5',56,4.);seq('kal',SHOW+18,5,'G5 F5 D5',52,5.);seq('cl',NOD,5,'B4 D5 r G5',54,4.)
    seq('sn',DROP-10,1.4,'1 1 1 1 1 1 1',30,1.4) if 0 else [n('sn',DROP-10+i*1.5,1.4,1,22+i*4) for i in range(7)]
    for f,p in((B1,'G5'),(B2,'D5'),(B3,'B4'),(B4,'G4')): n('xy',f,3,p,72)
    cupt(B4+4,72,4);seq('bn',TSK+4,6,'D3 r D3 r',52,3.)
    groove(FLO,SLAM-3,4);n('tim',SLAM,10,'G2',90);seq('rec',SLAM+1,1.2,'G5 A5 B5 C6 D6 E6 F6 G6',46,1.2);n('pz',SLAM+16,4,'D4',44);n('pz',SLAM+22,4,'E4',44);n('xy',HEAD,4,'G4',84);n('tu',HEAD,6,'G2',76);seq('mt',HEAD+8,4,'B4 D5',64,4.)
    groove(PAN,BANG-5,8);[n('sn',BANG-9+i*1.5,1.4,1,24+i*6) for i in range(5)];n('brk',BANG,14,0,70);n('gong',BANG,30,0,46);cupt(LOOKP+4,74,4)
    groove(WIN,THROW-6,0);seq('hp',THROW,1.2,'G4 B4 D5 G5 B5 D6 G6',48,10.);n('gl',TING+1,14,'D7',44);seq('oca',TING+12,7,'G5 B5 D6',56,8.);seq('rec',BACK,1.2,'G6 F6 E6 D6 C6 B5 A5 G5',44,1.2);n('xy',CATCH,4,'G4',84);cupt(CATCH+8,74,4,True)
    for f in range(CLK,LATE-4,3): n('clv' if (f//3)%2 else 'wb',f,1.2,(f//3)%3,38)
    for i,f in enumerate(HITS): ch('bs',f,4,('G3 B3 F4','G#3 C4 F#4','A3 C#4 G4')[i],92);n('jc',f,10,0,60);n('bd',f,6,0,80)
    # midnight
    T=13.;seq('gt',LATE+4,T/2,'C3 G3 D#4 G3 C3 G3 D#4 G3 G#2 D#3 C4 D#3 G2 D3 B3 D3',44,T);seq('bn',LATE+6,T,'G3 r F3 D#3 r',48,T*.95)
    seq('kal',PAT-2,9,'C5 E5 G5',50,12.);ch('st',PAT-2,34,'C4 E4 G4',34)
    # on tiptoe
    for i,f in enumerate((CARRY-1,CARRY+7,CARRY+16,CARRY+26,CARRY+33)): n('pz',f,4,('C4','D4','D#4','E4','F4')[i%5],52)
    ch('tr',PLACE-6,REL-PLACE+20,'G4 G#4',26);seq('pz',REL,5,'C5 D5 E5',44,3.);sigh(EXH2+1,60)
    ch('tr',SCR,PLINK-SCR,'C3 C#3',44);n('gl',PLINK,12,'C7',66)
    seq('xy',TIP,1.4,'C6 B5 A5 G5 F5',62,1.3);n('tim',TIP,8,'C2',74);n('xy',LAND1,3,'G4',80);n('tu',LAND1,5,'G2',72);n('xy',LAND2,3,'D5',70);n('xy',LAND3,3,'G5',60);n('clv',TIK,2,0,70);n('gl',TIK,10,'G6',40)
    seq('mt',TIK+7,4,'B4 D5',54,4.);n('tbf',LEAN-1,14,'G2',84);seq('tr',LEAN,5,'C5 B4 A#4 A4',52,5.);ch('bs',HOLD,6,'C3 F#3 B3',96);n('tim',HOLD,14,'C2',92)
    ch('tr',HOLD+6,UPR-HOLD+10,'C3 F#3 C4',50);seq('bn',HOLD+16,5,'C3 C#3 D3 D#3 E3 F3 F#3 G3',62,5.);seq('tb',UPR-4,5,'G2 A2 B2',60,5.);n('tu',WED+1,8,'C2',84);n('xy',WED+1,3,'C5',70);n('cui',WED+4,6,2,52)
    seq('pz',LET,5,'C5 D5 E5',46,3.);seq('oca',SMI,6,'E5 G5',56,8.);ch('gt',SMI,14,'C3 G3 E4',46)
    n('pzb',DOORS,4,'C2',60);ch('tr',DOORS+2,RUNC-DOORS,'B3 F4',58)
    # everything at once
    f0=RUNC;R='C5 B4 C5 D5 E5 D5 E5 F5 G5 F#5 G5 A5 G5 F5 E5 D5'.split();k=0;f=f0
    while f<BAL-1: n('st',f,1.4,R[k%16],64);k%2==0 and n('pz',f,2,('C3','G3')[(k//2)%2],58);k%4==0 and n('jk',f,3,0,50);n('jh',f,1.2,k%3,28);f+=2.;k+=1
    for f,p in zip((C1,C2,C3,C4,C5,C6,C7,C7+2),'C5 E5 G5 A5 C6 D6 E6 G6'.split()): n('xy',f,3,p,88);n('cel',f,8,p,50)
    ch('st',BAL,14,'C4 E4 G4 C5',84);n('sus',BAL,16,0,50);n('tim',BAL,8,'C2',80);ch('tr',BAL+10,JROLL-BAL-10,'B5 C6',26);seq('kal',JROLL+3,7,'G5 E5 C5',50,7.)
    # somebody is home
    T=8.;seq('hca',DOOR+6,T,'E5 G5 E5',58,T);ch('gt',DOOR+6,8,'C3',50);ch('gt',DOOR+14,6,'E4 G4',42);ch('gt',DOOR+22,6,'E4 G4',42);seq('kal',WAVE-6,4,'C6 E6 C6 E6',52,4.);n('tri',WAVE,8,0,44)
    n('cel',CALM+9,10,'E6',34)
    # it is very content with its work
    S=6.;P_='G5 E5 C5 A5 F5 D5 B5 G5 E5'.split()
    for i in range(6): f=PILE+i*S;f<FOLD-14 and (n('xy',f,2,P_[i],66),n('xy',f+2,2,P_[(i+2)%9],56),n('xy',f+4,2,P_[(i+4)%9],52),n('pz',f,3,('C3','F3','G3')[i%3],60),n('cui',f+3,2,i%3,30))
    seq('pz',FOLD-12,4,'C4 D#4',66,3.);n('xy',FOLD+5,5,'G5',94);n('cel',FOLD+5,12,'G6',60);ch('pz',FOLD+5,6,'C3 G3 E4',84);n('tri',FOLD+5,8,0,46);seq('bn',SLD,4,'G3 E3',52,3.);n('bn',BOW,8,'C3',54)
    # and then
    seq('bn',SIT+4,11,'G3 r D#3',46,9.);n('pz',GLK+10,4,'D4',40)
    seq('mt',FIND+1,5,'G4 A#4 B4',58,4.);n('mt',FIND+16,12,'D5',62);T=9.;ch('st',GIVE+4,30,'C4 E4 G4',40);n('cel',GIVE+4,12,'G6',52)
    f=POUR
    for i,(r_,c_) in enumerate((('C3','E4 G4'),('G2','F4 B4'),('C3','E4 G4'),('F2','F4 A4'),('C3','E4 G4'))):
        a=f+i*3*T/1.5;a<FALL-10 and (n('gt',a,8,r_,56),ch('gt',a+6,5,c_,40),ch('gt',a+12,5,c_,40))
    seq('oca',POUR+1,6,'E5 r F5 G5 r E5 D5 r r C5 r',58,6.5);ch('st',DRINK,20,'C4 G4 E5',36)
    [n('sn',FALL-8+i*1.3,1.3,1,20+i*3) for i in range(11)] if 0 else None;n('tbf',FALL-3,10,'G2',80);n('scr',FALL-6,14,0,56)
    ch('bs',BAM,8,'C3 G3 C4',90);n('tim',BAM,16,'C2',100);n('bd',BAM,10,0,100)
    f=CLEAR+18;n('gt',f,8,'C3',50);ch('gt',f+6,5,'E4 G4',38);ch('gt',f+12,5,'E4 G4',38);seq('oca',f,6,'E5 r F5 G5',52,6.5)
    cupt(END-26,82,4);n('tu',END-14,6,'C2',74);ch('pz',END-6,5,'C3 G3 C4',72);b.save()
def mix():
    k=Kit('third',N);P,SR=k.P,k.SR;J=(JX-BX)/1400.
    PL=lambda f,g=-10,r=1.,pan=0.,c=None,i=0:P(f,IM+'impactPlate_light_00%d'%(i%5),g,r,pan,cut=c)
    P(0,OG+'clock_tick-3',-30,1.,.2,cut=300,fo=.5)
    for i in range(6): P(4+i*10,RP+'cloth%d'%(1+i%4),-19,1.5,0,cut=7);P(8+i*10,IM+'impactPlate_light_002',-33,2.2,0,cut=2)
    P(SHINE,OG+'ding-2',-19,1.5,0);P(58,RP+'cloth2',-20,1.3,0,cut=8);P(PUT,RP+'cloth3',-20,1.2,.1,cut=10);PL(PUT+17,-10,1.25,.2);P(PUT+18,'clonk_1',-24,2.,.2)
    for i in range(3): P(PUT+24+i*3,OG+'pop-1',-25,2.4-.1*i,.2,cut=2)
    P(EXH,OG+'breath-3',-9,.9,0,cut=20);P(P2+4,OG+'splash-3',-19,1.4,-.3,cut=14);P(UP2-2,OG+'water_flow-1',-24,1.3,-.2,cut=20);PL(UP2-1,-19,1.1,-.2,None,1);[P(UP2+4+i*4,FS+'drip-%d'%(1+i%4),-19,1.2,0) for i in range(4)]
    P(CRK,'ice_1' if 0 else IM+'impactGlass_light_001',-8,1.7,0,cut=8);P(CRK+2,OG+'twig_snap-1',-15,1.7,0,cut=6);P(CRK+4,IM+'impactGlass_light_003',-15,2.,0,cut=6);PL(APART,-5,.9,0,None,3);P(APART,FS+'porcelain-2',-14,1.2,0,cut=10);P(APART+4,OG+'squish-1',-27,2.,0,cut=3)
    P(LL,OG+'whoosh-4',-23,2.,-.2);P(LR,OG+'whoosh-4',-23,2.1,.2);P(HIDE-10,FS+'porcelain-1',-18,1.3,0,cut=8);P(HIDE+4,RP+'handleSmallLeather',-14,1.,0);PL(HIDE+8,-15,1.,0,None,2)
    P(PLING,IM+'impactGlass_light_002',-4,1.5,.1);P(PLING,OG+'ding-1',-20,1.7,.1);P(CRASH,'crash_glass_03',-2,1.1,.1);P(CRASH,IM+'impactGlass_heavy_001',-4,1.1,.1);[P(CRASH+5+i*3,IM+'impactGlass_light_00%d'%(i%5),-17-i,1.6+.1*i,.1+.05*i) for i in range(5)];P(CRASH+1,FS+'gasp-1',-24,.7,0,cut=10) if 0 else None
    # tick
    for f in(TICK,TOCK): P(f,IF+'switch_002',-1,.7,0);P(f,OG+'clock_tick-1',-3,.8,0,cut=6)
    [P(TICK+6+i*3,IM+'impactGlass_light_00%d'%(i%5),-25,1.9,.05*i) for i in range(6)];P(TICK+26,OG+'pop-4',-9,1.4,.1);P(TICK+26,OG+'whoosh-4',-10,1.5,.2)
    for q,(nm,r) in((40,(IM+'impactGlass_medium_001',1.2)),(50,(IM+'impactGlass_heavy_002',1.4)),(55,(IM+'impactPlate_light_001',1.3)),(61,(IM+'impactPlate_light_003',1.2)),(68,(IM+'impactPlate_medium_001',1.2)),(78,(IM+'impactPlate_medium_002',1.35))): P(TICK+q,nm,-4,r,J);P(TICK+q-10,OG+'whoosh-%d'%(3+q%3),-15,1.7,J*.6,cut=9)
    [PL(TICK+80+i*2,-17-i*2,1.5,J,3,i) for i in range(5)];P(TICK+44,OG+'pop-1',-14,1.2,0,cut=3);[PL(TICK+42+i*4,-20,1.,0,3,i) for i in range(4)];P(EYE+1,OG+'pop-1',-13,1.8,J,cut=3);P(EYE+8,IF+'scroll_003',-14,1.3,J)
    for a in(SL1,SL2): P(a,RP+'cloth1',-9,1.4,J);[P(a+i*3,IF+'scroll_00%d'%(1+i),-13,.9+.1*i,J) for i in range(4)];PL(a+12,-15,1.7,J,3)
    P(KN+2,IM+'impactWood_medium_001',-3,1.5,J);P(KN+12,IM+'impactWood_medium_002',-3,1.5,J);P(KN+2,IM+'impactPlate_light_001',-14,1.6,J)
    for f in(DREI,DREI+3,DREI+6): PL(f,-12,1.8,J,4,f)
    PL(F1,-8,1.4,J,6,1);PL(F2,-8,1.2,J,6,2);P(H3+1,IM+'impactGlass_medium_002',-13,1.4,J,cut=8);P(H3+7,IM+'impactGlass_medium_003',-16,1.4,J,cut=8);P(TURN+1,'creak_1',-12,1.8,J,cut=12);PL(TURN+7,-13,1.5,J,5)
    for f in(CAB+12,CAB+22,CAB+31,CAB+40): P(f,OG+'ding-3',-24,2.,.2,cut=16)
    P(HOR+3,OG+'whoosh-4',-9,1.6,0);P(HOR+3,OG+'slap-1',-12,.9,0,cut=6);P(HOR+4,FS+'gasp-2',-16,.62,0,cut=14);P(HOR+26,OG+'whoosh-4',-20,2.,-.2);P(HOR+33,OG+'whoosh-4',-20,2.1,.2);P(CUPS+18,OG+'ding-2',-20,1.9,.2);P(CUPS+31,OG+'pop-1',-23,1.7,.2,cut=2);P(IDEA+15,OG+'pop-4',-13,1.6,0,cut=5)
    P(SHOW+1,'clonk_2',-20,1.3,.2);[PL(NOD+i*11,-19,1.6,J,3,i) for i in range(3)];P(NOD+13,OG+'whoosh-4',-18,1.5,.2);P(DROP-7,RP+'cloth3',-17,1.2,-.1,cut=6);P(DROP+1,OG+'whoosh-4',-14,1.1,.2,cut=7)
    D=lambda f,g,r,pan=.15:(P(f,'bonk_coconut_0%d'%(1+int(f)%4),g,r,pan),P(f,'clonk_%d'%(1+int(f)%5),g-5,r*1.1,pan),P(f,'boing_0%d'%(1+int(f)%5),g-15,1.5*r,pan,cut=9))
    D(B1,-2,1.);D(B2,-6,1.12);D(B3,-10,1.2);D(B4,-14,1.3);[P(TSK+4+i*5,IF+'tick_001',-12,.8,J) for i in range(5)]
    P(FLO+4,RP+'cloth2',-11,.9,0);P(SLAM-3,OG+'whoosh-3',-5,1.,0);D(SLAM,3,.8,0);P(SLAM,OG+'ground_slam-1',-6,1.1,0);P(SLAM+1,'boing_03',-7,1.1,0,cut=16);P(SLAM+3,OG+'whoosh-4',-9,1.8,0);P(SLAM+16,OG+'whoosh-4',-24,2.,-.1);P(HEAD-7,OG+'whoosh-2',-13,1.4,0,cut=8);D(HEAD,0,.95,0);P(HEAD,IM+'impactSoft_heavy_001',-5,1.1,0);P(HEAD+2,'squeak_toy_03',-17,.7,0,cut=6)
    P(PAN+4,RP+'cloth1',-13,1.,0);P(PAN+6,RP+'metalPot1',-15,1.1,0,cut=10);P(BANG-4,OG+'whoosh-3',-4,1.2,0);P(BANG,'bonk_pan_03',3,.85,.1);P(BANG,'gong_01',-13,1.6,.1,cut=40);P(BANG,'clang_pipe_02',-10,1.,.1,cut=30);[P(BANG+2+i*2,IM+'impactPlate_light_00%d'%(i%5),-20-i,1.5,.05,cut=2) for i in range(7)];P(LOOKP-2,OG+'whoosh-4',-17,1.2,.1);P(LOOKP+5,IM+'impactTin_medium_001',-16,1.3,.2,cut=8)
    P(WIN+3,RP+'cloth2',-12,.9,.1);P(THROW-3,OG+'whoosh-3',-3,1.3,-.1);P(THROW+4,OG+'whoosh-5',-10,1.6,-.4,cut=14);P(TING+1,OG+'ding-3',-19,2.2,-.5);P(WIN,OG+'crickets-1',-34,1.,-.6,cut=112);P(BACK-14,'boing_02',-19,.9,-.6,cut=14);P(BACK-13,FS+'chicken-2',-24,1.,-.7,cut=14);P(BACK,OG+'whoosh-5',-11,1.5,-.5,cut=12);P(CATCH,OG+'slap-1',-4,.8,-.2,cut=8);D(CATCH,-3,1.,-.2);P(CATCH+2,OG+'squish-2',-15,1.1,-.2,cut=8)
    [P(f,OG+'clock_tick-%d'%(1+(f//2)%4),-10,1.5,.1,cut=2) for f in range(CLK,LATE,2)]
    for i,f in enumerate(HITS): P(f,IM+'impactWood_heavy_00%d'%i,-1,.8,.1*(i-1));D(f-1,-3,.9+.1*i,(-.4,.4,-.4)[i]);P(f,OG+'ground_slam-%d'%(2+i),-6,1.,0);P(f-4,OG+'whoosh-4',-10,1.5,(-.5,.5,-.5)[i]);P(f+4,'crash_wood_0%d'%(1+i),-19,1.2,0,cut=16)
    # midnight
    P(LATE-2,OG+'clock_tick-3',-25,.9,.1,cut=96,fo=.5);P(LATE,OG+'crickets-1',-34,.9,-.6,cut=92,fo=.6);P(LATE+22,PLT:=IM+'impactPlate_light_004',-14,1.3,J,cut=5);P(SIGH,OG+'breath-2',-7,.7,0);[P(SIGH+10+i*3,IM+'impactWood_light_00%d'%i,-17-i*2,1.5,.1,cut=3) for i in range(4)];[P(WIPE+3+i*7,'squeak_toy_03',-24,1.8+.15*i,.1,cut=4) for i in range(3)];[P(PAT+3+i*6,IM+'impactWood_light_001',-13,1.6,.1,cut=3) for i in range(3)]
    for i,f in enumerate((CARRY-2,CARRY+7,CARRY+16,CARRY+26,CARRY+33)): P(f,IM+'footstep_carpet_00%d'%(i%5),-10,.9,-.1);P(f+1,RP+'creak%d'%(1+i%3),-22,1.5,-.1,cut=8)
    P(PLACE+2,RP+'cloth3',-13,.9,.1);P(PLACE+13,'clonk_3',-14,1.3,.2);[P(REL+2+i*4,OG+'pop-1',-22,2.4-.15*i,.2,cut=2) for i in range(3)];P(OK_,OG+'whoosh-4',-20,1.4,0);P(EXH2,OG+'breath-3',-8,.9,0,cut=20)
    [P(SCR+i*5,RP+'creak3',-10,1.9+.1*i,.1,cut=5) for i in range(4)];P(PLINK,OG+'spring-2',-9,1.7,.1,cut=8);P(PLINK,IM+'impactMetal_light_001',-7,1.6,.1);P(PLINK+8,IM+'impactMetal_light_003',-16,2.,.2)
    P(TIP,'crash_wood_02',-11,1.3,.1,cut=8);P(TIP+2,RP+'creak1',-9,1.3,.1,cut=8);P(OFF,OG+'whoosh-4',-11,1.2,.2);P(OFF+7,IM+'impactWood_medium_003',-8,1.,.1);D(LAND1,0,.95,.2);D(LAND2,-5,1.1,.25);D(LAND3,-9,1.2,.3);[P(LAND3+3+i*3,'clonk_%d'%(1+i%5),-17-i,1.2,.3,cut=3) for i in range(5)];P(TIK,IM+'impactWood_light_002',-3,1.7,.3);P(TIK+1,CS+'die-throw-1',-12,1.,.35,cut=8);P(TIK+3,IM+'impactWood_heavy_002',-7,.8,.4);[PL(TIK+4+i*2,-20,1.3,.4,3,i) for i in range(4)]
    P(LEAN-4,RP+'creak1',-2,.45,.4,cut=26);P(LEAN,'creak_1',-6,.6,.4,cut=20);[P(LEAN+i*2,FS+'porcelain-%d'%(1+i%5),-13,1.+.1*i,.4,cut=7) for i in range(6)];P(HOLD-6,OG+'whoosh-3',-8,1.2,.2);P(HOLD,IM+'impactSoft_heavy_002',0,.8,.3);P(HOLD,IM+'impactWood_heavy_000',-3,.8,.3);[P(HOLD+4+i*4,FS+'porcelain-%d'%(1+(i*2)%5),-17-i,1.2,.4,cut=6) for i in range(4)]
    P(HOLD+14,RP+'creak2',-5,.5,.4,cut=30);[P(HOLD+18+i*4,IM+'impactPlate_light_00%d'%(i%5),-20,1.2,.4,cut=4) for i in range(5)];P(UPR,RP+'cloth1',-13,.9,.2);P(WED-3,'clonk_4',-10,1.2,.3);P(WED-3,RP+'cloth4',-15,1.2,.3,cut=6);P(WED+2,IM+'impactWood_heavy_001',-3,.7,.4);D(WED+2,-5,.8,.3);P(WED+3,FS+'porcelain-3',-14,1.,.4,cut=9)
    [P(LET+2+i*3,OG+'pop-1',-22,2.3,.2,cut=2) for i in range(3)];P(PUH-6,OG+'breath-1',-11,.8,.1,cut=8);P(PUH+1,OG+'breath-3',-5,.75,.1,cut=22)
    P(DOORS-1,RP+'metalLatch',-5,1.3,.4);P(DOORS+3,RP+'creak3',-2,.6,.4,cut=22);[P(DOORS+6+i*2,FS+'porcelain-%d'%(1+i%5),-12,1.1,.4,cut=6) for i in range(5)]
    [P(RUNC+i*2,IM+'footstep_wood_00%d'%(i%5),-8,1.3,.2+.03*i) for i in range(6)];P(RUNC,OG+'whoosh-3',-9,1.3,.2)
    for i,(f,pn) in enumerate(((C1,.5),(C2,-.1),(C3,.5),(C4,-.1),(C5,.2),(C6,.4),(C7,.2),(C7+2,.5))): P(f-5,OG+'whoosh-4',-14,1.6+.05*i,pn);PL(f,-4,1.1+.07*i,pn,None,i);P(f,OG+'slap-1',-17,1.4,pn,cut=4);i%2 and P(f+2,FS+'porcelain-%d'%(1+i%5),-18,1.2,pn,cut=6)
    [P(BAL+4+i*4+(i%2),IM+'impactPlate_light_00%d'%(i%5),-22+(i%3),1.5+.1*(i%3),.4*(-1)**i,cut=3) for i in range(13)];P(BAL+8,OG+'breath-1',-18,1.,.2,cut=8);P(JROLL-12,'creak_1',-15,2.,-.5,cut=10);P(JROLL+4,RP+'cloth1',-10,1.3,0);[P(JROLL+4+i*4,IF+'scroll_00%d'%(4-i if i<4 else 1),-13,.9-.05*i,0) for i in range(4)]
    P(DOOR-3,RP+'doorOpen_1',-6,1.1,.5);P(DOOR+1,RP+'creak2',-12,1.4,.5,cut=12);[P(DOOR+8+i*5,IM+'footstep_carpet_00%d'%(i%5),-13,1.4,.5) for i in range(4)];P(WAVE+1,OG+'whoosh-4',-13,1.3,.4);[P(WAVE+3+i*5,OG+'whoosh-4',-19,1.7,.4) for i in range(3)];[P(WAVE+2+i*3,OG+'whoosh-5',-21,1.8+.1*i,.4,cut=6) for i in range(4)]
    # everything
    f=FACEG;P(f+1,'crash_plates_01',3,1.,-.2);P(f+3,'crash_glass_05',-3,.9,-.3);P(f+7,'crash_plates_04',2,.9,-.1);P(f+12,'crash_plates_03',0,1.05,-.3);P(f+15,'crash_wood_03',-7,.8,-.2);P(f+18,'crash_plates_06',-3,1.1,0);[P(f+4+i*2,FS+'porcelain-%d'%(1+i%5),-8-i*.6,.9+.05*(i%4),-.4+.06*i,cut=8) for i in range(14)];[P(f+26+i*3,IM+'impactPlate_light_00%d'%(i%5),-16-i,1.5+.1*i,-.2+.1*i,cut=5) for i in range(5)]
    [P(f+22+int(i*2.6),IM+'impactPlate_light_00%d'%(i%2),-15+min(4,i*.4),1.2+.02*i,-.4+.03*i,cut=3) for i in range(8)];[P(f+42+int(sum(2.6*.86**j for j in range(i))),IM+'impactPlate_light_00%d'%(i%3),-10-i*.5,1.2+.03*i,0,cut=3) for i in range(9)];P(CALM+9,OG+'pop-1',-22,1.8,0,cut=2)
    [P(PILE+i*3,FS+'porcelain-%d'%(1+i%5),-13,1.3+.05*(i%4),-.3,cut=4) for i in range(10)];[P(PILE+1+i*3,CS+'chips-stack-%d'%(1+i%6),-16,1.2,-.4,cut=5) for i in range(10)];PL(FOLD-12,-9,1.4,-.2,5,1);PL(FOLD-6,-9,1.3,-.2,5,2);PL(FOLD+5,-4,1.1,-.2,None,3)
    P(SLD,RP+'cloth1',-10,1.3,-.2);[P(SLD+i*3,IF+'scroll_00%d'%(4-i),-13,.9,-.2) for i in range(4)];P(BOW,'creak_1',-15,1.9,-.2,cut=8);P(BOW+3,PLT,-15,1.4,-.2,cut=4)
    P(TOCK+4,'crash_plates_02',-6,1.3,-.2,cut=20);[P(TOCK+3+i*2,IM+'impactPlate_medium_00%d'%(i%5),-11-i,1.3,-.2,cut=6) for i in range(5)]
    [P(SIT+i*5,IM+'footstep_carpet_00%d'%(i%5),-13,1.4,.5) for i in range(4)];[P(SIT+3+i*5,IM+'impactGlass_light_00%d'%(i%5),-25,1.5,.4,cut=3) for i in range(3)];P(GLK+2,RP+'metalPot2',-20,1.4,.4,cut=6);P(FIND-8,FS+'porcelain-4',-17,1.,-.2,cut=8);P(FIND-3,RP+'creak3',-16,1.6,0,cut=5);P(FIND,'cork_01',-3,.9,-.1);P(FIND+6,IM+'impactWood_heavy_001',-3,.65,.2);P(FIND+6,OG+'ground_slam-2',-11,1.,.2);P(FIND+11,RP+'creak1',-15,.8,.2,cut=10);P(FIND+18,RP+'creak2',-19,.9,.2,cut=8)
    P(GIVE+2,OG+'whoosh-4',-20,1.3,.1);P(GIVE+4,FS+'gasp-1',-20,1.25,.4,cut=12);P(POUR+7,OG+'pour-1',-10,1.1,.2,cut=17);P(POUR+22,RP+'metalPot3',-22,1.4,.4,cut=5);P(DRINK+5,OG+'drink-2',-10,.85,0,cut=10);P(DRINK+15,OG+'breath-3',-13,1.,0,cut=14);P(LEANB+5,RP+'creak1',-9,.7,.1,cut=14);P(FALL-8,RP+'creak3',-3,.42,.1,cut=16);P(FALL,OG+'whoosh-1',-4,.7,.1,cut=9)
    P(BAM,OG+'ground_slam-4',1,.8,0);P(BAM,'crash_wood_04',-1,.8,0);P(BAM,IM+'impactWood_heavy_003',0,.6,0);P(BAM+3,'crash_wood_01',-9,1.,.1,cut=20);[P(BAM+8+i*4,IM+'impactWood_light_00%d'%(i%5),-16-i*1.5,1.2,.1*i-.2,cut=4) for i in range(5)];[P(CLEAR+4+i*7,IM+'impactPlate_light_00%d'%i,-24-i,1.7,-.3,cut=4) for i in range(3)]
    P(CLEAR+36,OG+'pop-1',-24,1.6,0,cut=2);P(CLEAR+42,OG+'pop-1',-22,1.9,0,cut=2);P(END-8,OG+'pop-4',-9,1.2,0)
    c=[0,GLA,TICK,EYE-2,CAB,HOR,SHOW,FLO,PAN,WIN,CLK,LATE,CARRY,SCR,TIP,LEAN-2,DOORS,RUNC,BAL+8,FACEG,PILE,SIT,POUR,FALL-6,CLEAR,END];lv=[-23,-24,-24,-24,-20,-21,-22,-21,-21,-21,-20,-24,-25,-24,-21,-20,-23,-18,-24,-30,-21,-25,-21,-20,-22];nm='careful glass climb count china no idea floor pan window clock late shelf screw fall lean doors catch balance crash pile sit tea fall2 end'.split()
    k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
