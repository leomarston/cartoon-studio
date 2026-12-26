"""snd_cup3.py: Undercup 3, Dark House. In the dark there is only what you hear, so the music is made of the noises. python3 snd_cup3.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/cup']
from snd_kit import *
from cup3 import *
import snd_cup2 as U2
CS,NS,PS,LS,SS,QS,XS,KS,MS,GS,HS,IS,OS=C,N,P,L,S,Q,X_ if 'X_' in globals() else 0,K,M1,G,H,I,O;N=END;FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/'
up=U2.up;TU,HA_,CH=U2.TU,U2.HA_,U2.CH
def music():
    b=Band('cu3',N);n,seq,ch=b.n,b.seq,b.ch
    def son(a,e,s=3.1,tune=TU,har=HA_,k=0,v=88,bar=0,drums=True,lead=('mar',),back=True,low=True):
        i=0
        while a+i*6*s<e-1:
            f=a+i*6*s;B_=(i+bar)%len(tune);r5,r2,c=CH[har[B_]]
            for j,p in enumerate(tune[B_].split()):
                t=f+j*s
                if p!='r' and t<e-1: [n(l,t,s*.95,up(p,k),v-(10 if q else 0)) for q,l in enumerate(lead)];len(lead)==1 and low and n(lead[0],t,s*.95,up(p,k-12),v-24)
            if back:
                for t,g in((0,r5),(3,r2)): f+t*s<e-1 and n('ub',f+t*s,s*2.4,up(g,k),88)
                for t in(1,2,4,5): f+t*s<e-1 and ch('gt2',f+t*s,s*.7,' '.join(up(x,k) for x in c.split()),56)
            if drums:
                for t,i_,v_ in((0,'caj',84),(2,'cng',62),(3,'caj',72),(4,'cng',68),(5,'cng',56)): f+t*s<e-1 and n(i_,f+t*s,2,0,v_)
                for t in range(6): f+t*s<e-1 and n('shk',f+t*s,1.2,0,38 if t%3 else 54)
            i+=1
    # the notch
    seq('mar',2,3.4,'A4 r E4 C5 r B4',64,3.);seq('ub',2,10.2,'A2 E2',72,8.);[n('xy',SCR+3+i*1.2,1.1,p,50) for i,p in enumerate(('A5','G#5','G5','F#5','F5','E5','D#5'))];n('clv',TAPA,3,0,76);n('clv',TAPB,3,0,82);n('pzb',TAPB,6,'E2',76);son(LOOKK-2,GIVE,3.1,v=62,drums=False);n('kal',GIVE,10,'E5',58);n('kal',GIVE+4,10,'A5',58)
    ch('sl',OPENS,B-OPENS,'A2 E3 B3',50);n('cb',OPENS,20,'E2',58);son(B,SHUT-2,2.9,v=74);ch('tr',SHUT,BOOM-SHUT,'A2 D#3 A3',70);n('tim',BOOM,30,'A1',118);n('gong',BOOM,60,0,82);n('bd',BOOM,10,0,116);ch('bs',BOOM,8,'A1 E2',96)
    # one light
    ch('ch',CS,LEAN-CS,'A3 E4 A4',46);seq('kal',CS+2,4.,'E5 C5',50,8.);seq('fl' if 0 else 'cel',LEAN,1.6,'E6 D#6 D6 C#6 C6 B5',50,2.)
    # none. every pair of eyes has a note
    n('cb',D+2,E-D-4,'A1',34)
    for f,p in((D+7,'E6'),(D+15,'E6')): n('pz',f,2,p,46)
    for f,p in((GEY,'A4'),(GEY+1,'E5'),(DEY,'C6'),(DEY+1,'E6'),(LR+1,'E5'),(LR+4,'C5'),(LR+8,'D#5'),(LR+11,'B4')): n('mar',f,3,p,56)
    for f,p in((EY1,('D3','G#3')),(EY2,('F3','B3')),(EY3,('D#5','A5'))): [n('mar',f+i,8,x,74) for i,x in enumerate(p)];n('cl',f+1,7,p[0],50)
    for i in range(17): n('xy',CEIL+i*1.0,2,('E5','F5','G#5','A5','B5','C6','D6','D#6','E6')[(i*5)%9],44+i);n('pz',CEIL+i,2,('A4','C5','D#5','F#5')[i%4],40+i)
    ch('tr',KOLD-6,16,'A2 D#3 F#3 C4',62);n('gong',KOLD,30,0,54);n('clv',KOLD+8,2,0,46)
    # by ear: drums, nothing else has any business here
    for i in range(int((GO1-KO)/2.6)): n(('cng','caj')[i%3==0],KO+i*2.6,2,0,(92,60,70)[i%3]);i%2==0 and n('shk',KO+i*2.6,1.4,0,50)
    n('tim',KO,8,'A2',100);[n('mar',f,5,p,88) for f,p in((B1,'A3'),(B2,'C4'),(B3,'E4'))];n('gong',BONK,24,0,58);n('tim',BONK,10,'E2',104);seq('xy',BONK+3,1.6,'E6 C6 D#6 B5',50,1.6);seq('jso' if 0 else 'cl',YEL,1.2,'A5 C6 D#6 F#6 D#6 C6',62,1.4);ch('mar',GO1,16,'A3 D4 F4 A4',84);n('bn',GO1+2,5,'D2',62);n('tri',GO1,16,0,70)
    for f,p in((K1,'D5'),(K2,'C#5'),(K3,'C5')): n('cel',f,12,p,72);n('tri',f,8,0,56);n('ub',f,8,up(p,-36),78)
    # an idea needs a shoe
    n('cb',GS,IDE-GS,'E2',48);ch('sl',GS+2,IDE-GS-2,'E3 G#3',46);n('clv',EMB,2,0,54);n('clv',SHO_,2,0,60);seq('hp',IDE,1.,'E5 G#5 B5 E6',72,4.);n('tri',IDE,10,0,62)
    ch('tr',HS,LIT1-HS,'E4 G#4 B4',72);[n('sn',SL1+i*1.4,1.4,0,40+i*4) for i in range(10)];seq('vn',SL1,1.4,'E5 F5 F#5 G5 G#5 A5 A#5 B5 C6 C#6',64,1.6)
    def tableau(f,e,v=90):
        """somebody has switched the band on, in the middle of a bar"""
        ch('br' if 0 else 'tp',f,6,'A4 C5 E5',v-8);n('tb',f,6,'A3',v-6);n('tu',f,6,'A1',v-4);n('cym' if 0 else 'jc',f,20,0,v-24);n('bd',f,8,0,v+10);ch('mar',f,8,'A3 C4 E4 A4',v)
    tableau(LIT1,T1B);seq('mar',LIT1+10,3.4,'E5 r C5 r A4',58,2.4);n('bn',LIT1+22,4,'A2',58);seq('pz',T1B,3.2,'A4 r',52);[n('pz',SEE1+i*4,3,p,54+i*4) for i,p in enumerate(('E4','F4','F#4'))];ch('tr',SEE1+8,PEEK-SEE1-8,'F4 B4 D5',60);n('cl',PEEK,6,'D#4',60);n('clv',PEEK,2,0,60)
    # again
    n('tim',TH1,8,'A2',92);n('mar',TH2,5,'D4',88);n('tim',TH2+5,8,'E2',90);[n('cng',I_f+i*2.6,2,0,72-(i%3)*12) for I_f in(IS+4,) for i in range(6)];ch('tr',SL2,LIT2-SL2,'E4 G#4 B4',74);seq('vn',SL2,1.4,'E5 F5 F#5 G5 G#5 A5 A#5 B5',66,1.6);tableau(LIT2,T2B,94);seq('mar',LIT2+10,3.4,'E5 r D#5 r E5',60,2.4);n('bn',LIT2+20,4,'E2',58)
    [n('pz',f,4,p,60) for f,p in((L1,'A4'),(L2,'C5'),(L3,'E5'))];[n('clv',f+4,2,0,48) for f in(L1,L2,L3)];seq('hp',IDE2,1.,'A4 C5 E5 A5 C6 E6 A6',74,5.);n('tri',IDE2,12,0,66)
    # the sea parts
    son(KS,SHOT-9,2.65,v=92,lead=('mar','tp'));[n('jc' if 0 else 'tri',GKt,6,0,44) for GKt in range(KS,SHOT-10,16)];ch('tr',SHOT-9,9,'E4 G#4 D5',72);n('caj',SHOT,4,0,104);seq('hp',SHOT,1.1,'A4 C5 E5 A5 C6 E6 A6 C7',72,3.);ch('mar',THRU,12,'A4 C#5 E5 A5',92);n('tri',THRU,16,0,78);[n('tp',THRU+f,d,p,84) for f,d,p in((0,3,'A4'),(3,3,'C#5'),(0,1,'E5'))]
    def tink(f,p): n('cel',f,14,p,84);n('cel',f,14,up(p,12),64);n('tri',f,10,0,64);n('ub',f,8,up(p,-36),80)
    tink(K4,'A5')
    # dark, light, tink. dark, light, tink.
    for m,fl,k_,kk,v in((M1,FL1,0,K5,'B5'),(M2,FL2,2,K6,'C#6'),(M3,FL3,4,K7,'E6')):
        n('cng',m,2,0,80);n('cng',m+2.7,2,0,70);n('caj',m+5.3,2,0,90);ch('mar',fl,6,' '.join(up(x,k_) for x in 'A3 C#4 E4 A4'.split()),96);ch('tp',fl,5,' '.join(up(x,k_) for x in 'A4 C#5 E5'.split()),86);n('tb',fl,6,up('A3',k_),84);n('tu',fl,6,up('A1',k_),86);n('bd',fl,8,0,100);n('jc',fl,18,0,64);[n('mar',fl+5.4+i*2.7,2.6,up(x,k_),84) for i,x in enumerate(('E5','C#5','E5'))];tink(kk,v)
    n('gong',TIPO,40,0,70);seq('hp',TIPO,1.,'A4 C#5 E5 A5 C#6 E6 A6',66,5.)
    # four to three
    son(NS,KNK-1,2.6,['E5 A5 C#6 E6 C#6 A5'],['Am'],v=94,lead=('mar','tp'),back=False);[n('tu',NS+i*7.8,5,('A1','E2')[i%2],86) for i in range(3)];n('caj',KNK,4,0,30);ch('tr',KNK+2,LOOKS-KNK,'A3 D#4',50);seq('mar',LOOKS+7,3.,'E5 D#5 D5 C#5',66,3.);n('bn',LOOKS+8,8,'A1',66);n('pz',GASP,4,'A2',56)
    # looking for it
    n('cb',OS+2,PUTD-OS,'A1',44);seq('pz',PUTD,4.,'E4 D#4 E4',50,3.);seq('bn',SITS-3,3.,'A2 F2',64,3.);n('tu',SQU,10,'A1',84);n('bn',SQU,9,'A1',82);n('clv',SQU+10,2,0,46);n('clv',SQU+16,2,0,46);seq('cl',FEEL,3.,'E4 F4 E4',52,3.);seq('pz',UP,3.,'A3 C4 D#4 F#4',58,3.);[n('mar',SEEN+i*1.4,3,p,58) for i,p in enumerate(('C5','D#5','F#5','A5'))];seq('vc' if 0 else 'cl',PEEL+3,1.1,'E4 F4 F#4 G4 G#4 A4 A#4 B4 C5',58,1.4);n('pz',OFF,5,'E6',84);seq('hp',IDE3,1.,'E5 G#5 B5 E6',72,4.);n('tri',IDE3,10,0,62)
    # longer
    son(ROL0,ROL1,2.35,v=72,lead=('pz','kal'));seq('st',ROL0,6.2,'A3 B3 C4 D4 E4 F4 G#4 A4 B4',52,6.4);ch('mar',ROL1,10,'A4 C5 E5 A5',84);n('tri',ROL1,14,0,66)
    # let's see
    ch('sl',QS-2,TAKE-QS,'A2 E3 C4',48);seq('pz',TAKE,5.,'E4 F4 F#4',54,3.);n('clv',SETD,3,0,66);ch('tr',MEAS,LKID-MEAS,'E4 A#4',52);[n('pz',THINL+i*4,3,p,52) for i,p in enumerate(('B4','C5','C#5'))];n('cel',LKID+3,14,'A5',56);n('cel',LKID+5,14,'E6',56);ch('ch',LKID+3,LCAN-LKID,'A3 C#4 E4',46);n('clv',LCAN+3,2,0,48);n('kal',NODP,8,'C#5',62);n('kal',NODP+5,8,'E5',62)
    [n('xy',GO+i*1.9,1.6,('A5','G#5','A5','B5')[i%4],58) for i in range(12)];n('cb' if 0 else 'ub',GO,6,'A2',70);n('ub',GO+11,6,'E2',70)
    # it's only human
    seq('cl',BOWS,5.2,'A5 G5 F5 E5 D5 C5 B4 A4 G4 F4 E4',58,6.);seq('st',BOWS,10.4,'E4 D4 C4 B3 A3 G#3',46,10.6);n('pz',TCH,6,'A2',70);n('clv',TCH+6,2,0,44)
    for i,p in enumerate(('A4','E4','C5','E4','A4','E4')): n('mar',ROLB+i*3.6,3,p,56)
    ch('mar',ARCH,14,'A4 C#5 E5 A5',88);n('tri',ARCH,18,0,78);n('cel',ARCH+2,14,'E6',70);son(JOY,IR+4,2.8,['E5 A5 C#6 E6 C#6 A5','E5 r A5 A5 r r'],['Am','Am'],v=88,lead=('mar','tp'),back=False);n('caj',IR+4,3,0,80);ch('mar',DARK-1,8,'A3 E4 A4',74)
    b.save()
def mix():
    k=Kit('cu3',N);P=k.P
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L_=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L_,fi=(fi if f==a else .3),fo=(fo if f+L_>=b else .5));f+=seg
    cr=lambda f,g=-13,r=1.,pn=0.:P(f,IM+'impactMining_00%d'%(int(f)%5),g,r,pn,cut=6)
    bed(OG+'wind-1',0,CS,-29,.7);bed(OG+'campfire-1',0,PUF,-27,1.3,.1,.05)
    [P(SCR+3+i*2.4,IM+'impactMining_00%d'%(i%5),-14+i*.5,1.5+.05*i,.05,cut=3) for i in range(4)];P(SCR+3,RP+'creak2',-14,1.7,.05,cut=9);[P(f,IM+'impactWood_light_000',-6,1.4,.1,cut=5) for f in(TAPA,TAPB)];[P(f,'crunch_02',-22,1.8,-.3,cut=3) for f in(LOOKK,GIVE-7,GIVE)];P(GIVE+1,IM+'impactSoft_medium_001',-15,1.3,.1,cut=4)
    bed('rumble_2',OPENS,OPENS+12,-8,.7,.05,.1,40);P(OPENS,RP+'creak1',-10,.5,.1,cut=13)
    for i in range(9): P(B+3+i*3.6,IM+'footstep_concrete_00%d'%(i%5),-19,1.1,.2-.03*i,cut=4)
    bed('rumble_2',SHUT,BOOM,-6,.8,.05,.03,40);P(BOOM,OG+'ground_slam-2',1,.7,0);P(BOOM,RP+'doorClose_4',1,.55,0);P(BOOM+1,'rumble_01',-8,.6,0,cut=36);[P(BOOM+3+i*3,IM+'impactMining_002',-20-i*2,1.4,.3-.2*i,cut=4) for i in range(4)]
    P(LEAN,OG+'wind-2',-10,1.3,.3,cut=12);P(PUF,OG+'breath-2',-7,1.5,.1,cut=6);P(PUF+1,OG+'steam-2' if 0 else OG+'breath-2',-18,2.4,.1,cut=12)
    bed(OG+'wind-1',D,HS,-33,.45,.6,.2);bl=lambda f,p=0.,g=-19,r=2.4:P(f,'pop_2',g,r,p,cut=2)
    [bl(f,p) for f,p in((D+7,0),(D+15,0),(GEY,-.3),(DEY,.3),(EY1,-.6),(EY2,.6),(EY3,.4))];[P(f,OG+'breath-1',-20,.5,p,cut=14) for f,p in((EY1+3,-.6),(EY2+4,.6))];[bl(CEIL+i,-.9+.11*i,-21,2.7+.05*(i%5)) for i in range(17)];P(KOLD+1,FS+'gasp-2',-13,1.3,0,cut=6);P(KOLD+8,'gulp_1',-12,1.4,0)
    # the match, as heard by somebody who can't see it
    P(E+2,IF+'click_002',-20,.8);kk=lambda f,g=-5,r=1.,pn=0.:(P(f,IM+'impactPunch_medium_00%d'%(int(f)%5),g,r,pn,cut=7),P(f,IM+'impactPunch_heavy_001',g-7,1.1*r,pn,cut=6))
    kk(KO,0,.95,.3);[kk(f,-6,1.2,p) for f,p in((B1,.1),(B2,-.2),(B3,-.4))];[P(KO+2+i*4.2,OG+'wing_flap-1' if 0 else RP+'cloth%d'%(1+i%4),-14,.9+.1*(i%3),.3-.07*i,cut=5) for i in range(11)];[P(KO+4+i*3.1,IM+'footstep_concrete_00%d'%(i%5),-17,1.1+.1*(i%2),.3-.05*i,cut=3) for i in range(13)]
    P(BONK,IM+'impactWood_heavy_002',1,.7,-.4);P(BONK,IM+'impactPunch_heavy_001',-3,.8,-.4);P(BONK+3,'boing_1',-15,1.2,-.4,cut=12);P(YEL,OG+'dog_yelp-1' if 0 else 'squeak_2',-3,1.3,.3,cut=6);P(YEL+5,'squeak_1',-8,1.6,.3,cut=5);P(YEL,IM+'impactSoft_heavy_001',-10,1.1,.3,cut=5);P(GO1,IM+'impactMetal_light_001',-8,.7,-.6,cut=14);P(GO1+3,IM+'impactSoft_medium_001',-13,1.,-.6,cut=4)
    def pb(f,s,g=-5): P(f,IM+'impactMetal_light_00%d'%(int(f)%5),g,1.2,s*.5,cut=12);P(f+1,IM+'impactMining_001',g-9,1.7,s*.5,cut=3);P(f+2,RP+'creak3',g-12,1.5,0,cut=9)
    [pb(f,s,-4 if f not in(K7,) else -1) for f,s in PEB];[P(K_-2,'squeak_4',-20,2.2,.3,cut=3) for K_ in(K1,K3)]
    # sparks
    P(EMB,IF+'tick_002',-18,1.,.1);P(IDE,'pop_1',-13,1.7,0,cut=3);[P(HS+i*2.5,IM+'footstep_concrete_00%d'%(i%5),-12+i,1.2,-.3+.1*i,cut=3) for i in range(3)]
    for a,b_ in((SL1,LIT1),(SL2,LIT2)): P(a,OG+'scissors-1',-6,.7,0,cut=8);[P(a+i*1.7,IM+'impactMetal_light_00%d'%(i%5),-13,1.7+.1*(i%3),.0,cut=2) for i in range(int((b_-a)/1.7))];bed(OG+'campfire-1',a,b_,-12,2.2,.02,.03,30);P(b_,OG+'fire_whoosh-1' if 0 else OG+'whoosh-4',-7,1.2,0,cut=14);P(b_,IM+'impactPunch_heavy_002',-7,.8,0,cut=8)
    bed(OG+'campfire-1',LIT1,BLW1,-24,1.3,.03,.03);[P(LIT1+3+i*2.,RP+'cloth%d'%(1+i%4),-14,1.1+.1*i,-.4+.25*i,cut=5) for i in range(4)];[P(LIT1+4+i*2,'squeak_%d'%(1+i%4),-18,1.8+.1*i,-.6+.3*i,cut=3) for i in range(5)];P(SEE1+8,'gulp_1',-11,1.3,0);P(PEEK,'pop_2',-14,1.7,.1,cut=2);P(BLW1-5,OG+'breath-1',-10,.9,.1,cut=5);P(BLW1,OG+'breath-2',-5,1.2,.1,cut=7)
    kk(TH1,-3,.95,0);kk(TH2,-5,1.2,.3);P(TH2+5,IM+'impactWood_heavy_001',-4,.8,-.4);[P(IS+3+i*3.1,IM+'footstep_concrete_00%d'%(i%5),-16,1.15,-.2+.06*i,cut=3) for i in range(7)];bed(OG+'campfire-1',LIT2,LS,-24,1.3,.03,.03);[P(LIT2+3+i*2.,RP+'cloth%d'%(1+i%4),-14,1.1+.1*i,-.4+.25*i,cut=5) for i in range(4)];[P(LIT2+4+i*2,'squeak_%d'%(1+i%4),-18,1.7+.1*i,.6-.3*i,cut=3) for i in range(5)];P(IDE2,'pop_1',-13,1.7,0,cut=3)
    # everybody shuts his eyes as she passes
    [P(KS+1+i*7,IM+'footstep_concrete_00%d'%(i%5),-13,1.15,0,cut=4) for i in range(13)];[P(KS+7+i*14,IM+'impactSoft_medium_00%d'%(i%5),-14,1.2,.1,cut=4) for i in range(6)]
    for x,nm,dy in ROW:
        f=next((t for t in range(KS,SHOT) if GKW(t)[0]['at'][0]+80>x-500),KS);P(f,RP+'cloth%d'%(1+int(x)%4),-9,.8 if nm=='gro' else 1.1,.4,cut=6);P(f+1,'squeak_%d'%(1+int(x)%4),-16,1.1 if nm=='gro' else 1.6 if nm!='win' else 2.2,.4,cut=4)
    P(SHOT-1,OG+'whoosh-3',-13,1.2,.1);kk(SHOT,-2,1.,.1);P(SHOT+1,OG+'whoosh-1',-13,1.3,.2);P(THRU,IM+'impactMetal_light_002',-9,.8,.3,cut=12);P(THRU+5,IM+'impactSoft_medium_001',-15,1.,.4,cut=4)
    for m,fl in((M1,FL1),(M2,FL2),(M3,FL3)): kk(m+1,-7,1.1,-.1);P(m+5,IM+'impactPunch_medium_002',-9,.9,.2,cut=5);P(fl,OG+'whoosh-4',-10,1.3,0,cut=12);P(fl,IM+'impactPunch_heavy_002',-8,.9,0,cut=8);bed(OG+'campfire-1',fl,fl+15,-25,1.3,.03,.03);P(fl+2,RP+'cloth2',-14,1.1,.3,cut=5);P(fl+1,IM+'impactMetal_light_000',-13,.9,.2,cut=9)
    P(FL2+1,'squeak_3',-10,1.2,0,cut=5);P(FL3+4,RP+'creak1',-17,1.4,0,cut=8);P(TIPO,RP+'creak2',-8,.7,0,cut=12);P(TIPO+7,IM+'impactMetal_heavy_001',-12,.8,-.3,cut=14)
    # knock knock
    bed(OG+'campfire-1',NS,GASP,-25,1.4,.03,.03);[P(NS+i*7.5,IM+'impactSoft_medium_00%d'%(i%5),-13,1.,0,cut=5) for i in range(3)];[P(f,RP+'doorClose_4',-1,.8,-.7,cut=7) for f in(KNK,KNK2)];[P(f,IM+'impactWood_heavy_000',-2,.7,-.7,cut=8) for f in(KNK,KNK2)];P(LOOKS+7,FS+'gasp-1',-13,1.3,0,cut=6);P(GASP-6,OG+'breath-1',-10,1.6,0,cut=5);P(GASP-1,OG+'breath-2',-7,1.7,0,cut=6)
    bed(OG+'wind-1',OS,QS,-32,.45,.3,.1);P(PUTD,IM+'impactSoft_medium_001',-14,1.6,0,cut=3);[P(PUTD+3+i*3,IM+'footstep_concrete_00%d'%(i%5),-19,1.,.2,cut=3) for i in range(4)];P(SQU,OG+'squish-1',-1,.9,.1,cut=10);P(SQU,IM+'impactSoft_heavy_001',-6,.8,.1,cut=7);P(SQU+4,'pop_1',-14,1.7,.1,cut=2);P(FEEL+5,OG+'squish-1',-13,1.6,.1,cut=5);P(UP+2,OG+'squish-1',-9,1.2,.1,cut=8);P(UP+1,RP+'cloth2',-16,1.1,.1,cut=5);[bl(SEEN+i*2,-.5+.3*i,-19) for i in range(4)]
    [P(PEEL+3+i*2.1,'squeak_%d'%(1+i%4),-11,.8+.12*i,.05,cut=4) for i in range(5)];P(OFF,'pop_2',-1,1.1,0,cut=4);P(OFF,OG+'slap-1',-8,1.4,.1,cut=4);P(OFF+1,'boing_1',-14,1.7,0,cut=8);P(IDE3,'pop_1',-13,1.7,0,cut=3)
    for i in range(8): P(ROL0+i*7,RP+'cloth%d'%(1+i%4),-14,1.7+.05*i,(-.1,.1)[i%2],cut=5);P(ROL0+3+i*7,OG+'squish-1',-20,1.8,0,cut=3)
    # outside again
    bed('rumble_2',QS-3,QS+9,-9,.7,.05,.1,40);bed(OG+'wind-1',QS,DARK,-30,.7);P(TAKE,'crunch_02',-17,1.8,-.2,cut=4);P(SETD,IM+'impactWood_light_001',-12,1.8,-.1,cut=3);P(MEAS+5,IM+'impactWood_light_000',-12,1.5,-.1,cut=4);P(THINL+2,RP+'creak3',-20,1.3,-.2,cut=9);[P(LKID+4+i,OG+'ding-1' if 0 else OG+'ding-2',-20,2.2,.2+.1*i,cut=8) for i in range(2)];[P(NODP+i*4.5,'crunch_02',-19,1.7,-.2,cut=3) for i in range(2)];[P(GO+i*1.6,IM+'footstep_concrete_00%d'%(i%5),-15,1.4,.1+.05*i,cut=2) for i in range(15)]
    [P(BOWS+6+i*8,RP+'creak%d'%(1+i%3),-22+i*.6,1.9-.1*i,-.1,cut=8) for i in range(6)];[P(BOWS+10+i*12,'crunch_02',-22,1.4,-.4,cut=3) for i in range(4)];P(TCH,IM+'impactSoft_medium_001',-12,1.8,.1,cut=3);P(TCH+4,'pop_1',-18,1.2,-.4,cut=3);bl(EYES,.3,-17);bl(EYES+19,.3,-19)
    bed('rumble_01',ROLB,STB,-20,1.9,.1,.3,40);P(ARCH,IM+'impactMetal_light_001',-14,1.3,0,cut=10);P(JOY,FS+'gasp-1' if 0 else 'squeak_3',-9,1.7,.3,cut=6);[P(JOY+i*9.2,RP+'cloth%d'%(1+i%4),-14,1.5,.3,cut=5) for i in range(4)];[P(JOY+4+i*9.2,'squeak_%d'%(1+i%4),-14,2.,.3,cut=4) for i in range(3)];P(POINT+3,'crunch_02',-14,1.8,-.3,cut=4)
    c=[0,SCR,LOOKK,OPENS,B,SHUT,CS,D,CEIL,E,KO,BONK,F_,GS,HS,LIT1,T1B,IS,LIT2,T2B,KS,LS,MS,M2,M3,NS,KNK,OS,SQU,PEEL,PS,QS,GO,R,TCH,ROLB,ARCH,JOY,END]
    lv=[-25,-24,-25,-23,-20,-15,-26,-29,-25,-30,-18,-17,-21,-27,-18,-18,-25,-19,-17,-24,-17,-21,-17,-17,-17,-17,-21,-29,-22,-23,-20,-25,-22,-24,-28,-24,-19,-18]
    assert len(lv)==len(c)-1,(len(lv),len(c));k.fx*=2.;k.out([('p%02d'%i,c[i+1]-c[i],lv[i]) for i in range(len(lv))],1.)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
