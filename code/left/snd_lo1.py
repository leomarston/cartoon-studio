"""snd_lo1.py: Leftovers 1, Eight Arms. Loud when there's a world to save, very quiet when there's washing-up. python3 snd_lo1.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/left']
from snd_kit import *
from lo1 import *
PSC=P;NN_=N_;N=END;FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/';AA=A;QQ=Q;RR=R;SSS=S;UU=U;VV=V;XX=X;YY=Y;ZZ=Z;OOO=O;P__=P_;MMM=M_;KKK=K;JJ=J;HH=H_;GG=G;EE=E_;DD=D;BB=B;CC=C
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k): m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
HK='C5 r C5 D#5 r C5 F5 r F#5 F5 D#5 C5 r A#4 C5 r'.split();BSS='C2 r r C2 D#2 r F2 F#2 G2 r G1 r A#1 r B1 r'.split()
def music():
    b=Band('lo1',N);n,seq,ch=b.n,b.seq,b.ch
    def funk(a,e,s=4.2,k=0,v=92,lead=('tp','sax'),dr=True,gt=True,off=0,bass='ub'):
        """two bars, over and over. the drummer is awake"""
        i=0
        while a+i*s<e-1:
            f=a+i*s;j=(i+off)%16;L_=1
            while HK[(j+L_)%16]=='r' and L_<2: L_+=1
            if HK[j]!='r' and lead: [n(l,f,min(s*L_*.8,e-f),up(HK[j],k-(0 if q==0 else 5 if l in('tb',) else 0)),v-6*q) for q,l in enumerate(lead)]
            if BSS[j]!='r': n(bass,f,s*1.4,up(BSS[j],k),96)
            if dr:
                j%8 in(0,3) and n('jk',f,2,0,98);j%8==4 and n('js',f,2,0,92);n('jh',f,1.4,0,58 if j%2 else 42);j%8==6 and n('jso' if 0 else 'jk',f+s*.5,2,0,70)
            if gt and j%4==2: ch('eg',f,s*.5,' '.join(up(x,k) for x in('G3','A#3','D#4')),66)
            i+=1
    def hit(f,ps='C2 G2 C3 D#3 G3 A#3',v=108,d=6): ch('bs',f,d,ps,v);n('jk',f,4,0,112);n('jc',f,22,0,80)
    def drip_(f,p='C3'): n('pzb',f,5,p,62)
    nose=lambda f:(n('wb',f,2,0,86),n('xy',f,2,'C6',76))
    # it leans
    [n('pzb',AA+4+i*7,5,p,60) for i,p in enumerate(('C3','D#3','F3','F#3','G3'))];n('bn',TOPC,8,'C3',58);n('flx',TOPC-6,10,0,52)
    # on the sofa
    [n('pzb',BB+i*6,4,('C3','G2')[i%2],58) for i in range(5)];[n('clv',BB+3+i*6,2,0,46) for i in range(4)];nose(TCH);seq('bn',LOOKM,3,'G3 F#3 F3',58,2.6);n('tbf',PNTM,12,'C3',74);n('tu',PNTM+1,8,'C2',62)
    # one after the other
    seq('bn',DD,4.2,'C3 r G2 r C3 r G2 r',64,3.);n('pz',HND-4,4,'F#4',58);ch('tr',HND,TWG-HND,'F#4 G4 C5',70);[n('tri' if i%3 else 'cel',TWG+i*.9,3,('C7','E6','G6')[i%3],64) for i in range(12)];n('gong',FALLM+7,20,0,62)
    n('whs',POP1,3,'C6',60);n('kal',GRABP,8,'G5',62);n('whs',POP2,3,'G6',60);n('whs',BACK,3,'C6',60);seq('kal',BACK+2,2.,'C5 E5 G5 C6',62,2.);n('pz',SEEP-1,4,'F#4',66);n('bn',SEEP+3,6,'C3',62)
    seq('fl',GG,3.,'G5 A5 A#5',56,2.8);seq('hp',RN,1.6,'C6 A#5 G5 F5 D#5 C5 A#4 G4',56,3.);[n('xy',SPR+i*1.4,2,p,70) for i,p in enumerate(('C5','D#5','F5','G5','A#5','C6'))];n('bn',SPR+9,6,'B2',62)
    [n('cng',HH+i*2.5,2,0,58+i*5) for i in range(6)];ch('tr',WND,PUN-WND,'G3 A#3 D4',74);hit(PUN,v=116);seq('sl' if 0 else 'hp',UPA,.9,'C4 F4 A#4 D#5 G#5 C#6 F#6',70,2.);n('fl',BLW-4,8,'C6',56);n('pz',DOWN-4,3,'F#4',70);ch('bs',DOWN,4,'C2 F#2 B2',104);n('jc',DOWN,14,0,76);n('tri',LASTC,8,0,72);n('tu',LASTC+2,8,'C2',66)
    # somebody needs us
    [n('tp',I_+i*6,5,('G5','C5')[i%2],70) for i in range(3)];[n('sax',I_+i*6,5,('D#5','G4')[i%2],62) for i in range(3)];n('jc',AL2,16,0,84);ch('bs',AL2,8,'C3 E3 G3 C4 E4',98);[n('js',AL2+i*1.6,1.4,0,50+i*8) for i in range(6)]
    for i,f in enumerate((J1,J2,J3,J4)): k=(0,3,5,7)[i];ch('bs',f,5,' '.join(up(x,k) for x in('C3','G3','C4')),104);ch('egd',f,7,' '.join(up(x,k) for x in('C3','G3','C4')),96);n('jk',f,3,0,112);n('js',f+4.5,2,0,92);n('jc',f,10,0,72)
    seq('tp',JMP,1.8,'C5 D#5 F5 G5 A#5 C6',92,1.7);[n('js',JMP+i*1.4,1.3,0,52+i*6) for i in range(9)]
    # the monster
    n('dig',KKK,KL-KKK,'C2',80);[ch('bs',KKK+2+i*8,6,p,96) for i,p in enumerate(('C2 G2 C3 F#3','C#2 G#2 C#3 G3','D2 A2 D3 G#3'))];[n('tim',KKK+2+i*8,6,('C2','C#2','D2')[i],96) for i in range(3)];ch('tr',KKK+26,KL-KKK-26,'F#4 C5 F5',84)
    for i,f in enumerate((L1,L2_,L3)): n('jk',f,3,0,108);n('tim',f,4,'C2',92);n('pzb',f,4,('C2','D#2','F2')[i],90)
    n('whs',L4-3,8,'G5',62);n('tu',L4+6,6,'C2',86)
    funk(MMM,SLM,3.6,0,100);hit(SLM);funk(NN_,BNK,3.6,3,98,off=0);hit(BNK,'D#2 A#2 D#3 G3 A#3 C#4');ch('tr',OOO,ZP1-OOO,'F4 A4 C5',80);[(ch('egd',f,4,'F2 C3 F3 B3',104),n('jc',f,10,0,84),n('jk',f,3,0,108)) for f in(ZP1,ZP2)]
    seq('pz',P__,3.,'G4 A4 A#4',58,2.4);seq('cel',WIP,3.,'C5 E5 G5',62,3.);n('whs',WIP+9,3,'C6',60);funk(QQ,TIE,3.,5,96);seq('hp',TIE-3,.8,'C4 E4 G4 C5 E5 G5 C6',72,3.);ch('bs',TIE+1,5,'C3 E3 G3 C4',102)
    for f,p,d in((POSE,'C4 E4 G4',3),(POSE+4,'C4 E4 G4',3),(POSE+8,'F4 A4 C5',4),(POSE+13,'G4 B4 D5 F5',4)): ch('bs',f,d,p,100);n('js',f,2,0,88)
    ch('bs',POSE+18,5,'C4 E4 G4 C5',104);n('jc',POSE+18,18,0,86)
    # nothing left
    [n('tu',RR+4+i*9,6,p,60) for i,p in enumerate(('C2','G1','C2','G1','C2','G1'))];seq('cl',RR+4,9,'G4 F4 D#4 D4 C4 B3',60,8.);seq('fl',SNL-8,3.4,'C6 r D6 C6 r A5 r G5',52,2.8)
    # who's there
    n('cb',DOOR,LITE-DOOR,'C2',62);ch('tr',DOOR,LITE-DOOR,'B2 C3',50);n('pz',EGG1,4,'F#4',72);n('pz',EGG2,4,'G4',74);ch('bs',LITE,4,'C2 F#2 B2 F3',100);ch('egd',ROAR,18,'C2 F#2 C3',108);ch('bs',ROAR,16,'C1 C2 F#2 C#3',108);n('gong',ROAR,40,0,90);n('tim',ROAR,18,'C2',104)
    nose(NOSE);nose(NOSE+1);n('fl' if 0 else 'clv',NOSE+8,2,0,52);n('clv',NOSE+12,2,0,52);n('wb',ZN+3,3,0,92);n('tu',ZN+3,6,'C2',84);n('pz',ZN+9,4,'F#3',56)
    funk(VV,V2,3.2,0,102,('tp','tb'));funk(V2,V3,3.2,1,102,('tp','tb'));funk(V3,V4,3.2,2,102,('tp','tb'));funk(V4,CRN,3.2,3,102,('tp','tb'));[ch('bs',f,4,'C2 F#2 B2 F3',102) for f in(V1+5,V2+4,V3+8)];n('tu',V3+13,4,'C2',90);ch('tr',CRN,W_-CRN,'D#3 A3 C4 F#4',82);[n('tim',CRN+i*3.6,3,'C2',80+i*4) for i in range(6)]
    # his cloud remembers
    n('cb',W_,IDEA-W_,'C2',46);seq('cel',TH1,3.,'G5 C6 E6',60,4.);seq('vib',TH1+8,4.,'E5 G5 B5 A5 G5',54,5.);n('tri',TH2+4,16,0,64);seq('tp',IDEA,1.6,'C5 E5 G5',92,2.);n('jc',IDEA,10,0,66)
    seq('bn',XX,3.6,'C3 r G2 C3',64,3.);ch('tr',HORR,STARS-HORR,'F#5 G5 C6',84);n('tim',HORR,12,'C2',70);ch('ch',STARS,SPG-STARS,'C4 E4 G4 C5',84);seq('hp',STARS,1.2,'C5 E5 G5 B5 C6 E6',72,3.);n('tri',STARS,14,0,70);seq('xy',SPG,.8,'C4 E4 G4 C5 E5 G5 C6 E6',84,1.4)
    # he was born for this
    ch('egd',YY,8,'C3 G3 C4 E4',104);n('jk',YY,3,0,110);n('jc',YY,16,0,88)
    for i in range(8): f=TOOL+i*2.2;n('xy',f,2,('C5','D5','E5','G5','A5','C6','D6','E6')[i],88);n('js',f,1.5,0,58+i*5)
    ch('bs',Z-6,5,'G3 B3 D4 F4',104)
    MJ='G5 r E5 G5 r A5 G5 E5 D5 r D5 E5 F5 E5 D5 r C5 r E5 G5 C6 r A5 G5 F5 r A5 G5 E5 D5 C5 r'.split();HR=[('C2','C4 E4 G4')]*2+[('G2','B3 D4 F4')]*2+[('C2','C4 E4 G4')]*2+[('F2','C4 F4 A4'),('G2','B3 D4 F4')]
    s=2.9;i=0
    while ZZ+i*s<TINY-1:
        f=ZZ+i*s;p=MJ[i%32];g,c=HR[(i%32)//4];p!='r' and [n(l,f,s*.9,q,v) for l,q,v in(('fl',up(p,12) if 0 else p,92),('xy',p,80),('tp',up(p,-12) if 0 else p,76))]
        i%4==0 and n('tu',f,s*1.6,g,96);i%4==2 and n('tu',f,s*1.4,up(g,7 if g!='G2' else -5),84);i%2==1 and ch('gt',f,s*.7,c,70);i%4==0 and n('jk',f,2,0,92);i%4==2 and n('js',f,2,0,84);n('jh',f,1.4,0,50);i%16==0 and n('jc',f,14,0,70);i+=1
    ch('bs',TINY-1,4,'C3 E3 G3 C4',100);n('kal',TINY+4,10,'C6',66);n('kal',BLK1,8,'E6',62);n('kal',BLK1+7,8,'G6',62);ch('sl',TINY+6,CLN-TINY-6,'C4 E4 G4',52)
    seq('hp',CLN,1.2,'C4 E4 G4 C5 E5 G5 C6 E6 G6 C7',76,4.);n('tri',CLN+14,16,0,74);ch('sl',CLN,SOF-CLN,'C3 G3 E4 C5',66);seq('cel',CLN+10,3.,'G6 E6 C6',60,3.)
    seq('rh',SOF,4.,'C4+E4 G4 A4 G4 E4',66,4.);n('ub',SOF,8,'C2',76);n('ub',SOF+8,8,'G1',74);n('pz',SNF,4,'F#4',62);n('pz',LKL,4,'G3',62);n('pz',LKL+7,4,'G#3',64);ch('tr',UPS,OUT-UPS,'F4 G#4 B4 D5',74);[n('tim',UPS+i*3,2.6,'G2',50+i*7) for i in range(9)];[n('xy',UPS+i*2.5,2,p,64) for i,p in enumerate(('C5','E5','G5','C6'))];ch('bs',OUT-3,3,'G2 B2 D3 F3 B3',102)
    # hung out to dry
    seq('acc' if 0 else 'cl',OUT+4,6.,'G4 E4 C4 D4 E4 D4 C4',62,5.4);[n('pz',OUT+4+i*6,4,p,54) for i,p in enumerate(('C3','G3','C3','G3','C3','G3','C3'))];n('whs',BPOP,3,'C6',58);n('whs',BRET,3,'C6',56);n('bn',BRET+3,5,'B2',56);nose(TNOS);seq('bn',OLK,3,'G3 F#3',56,2.6);ch('pz',IRIS+6,6,'C3 E3 G3 C4',74);n('tu',IRIS+6,6,'C2',74);nose(END-10)
    b.save()
def mix():
    k=Kit('lo1',N);P=k.P
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L_=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L_,fi=(fi if f==a else .3),fo=(fo if f+L_>=b else .5));f+=seg
    DS='dishes-';clat=lambda f,g=-14,n_=4,r=1.,pan=.2:[P(f+i*1.3,OG+DS+'%d'%(1+(f+i)%4),g-i*1.5,r*(1.+.12*(i%3)),pan,cut=7) for i in range(n_)]
    land=lambda f,g=-9,r=1.,pan=0.:(P(f,IM+'impactPunch_heavy_00%d'%(f%5),g,r,pan),P(f,IM+'impactSoft_heavy_00%d'%(f%5),g-2,r,pan))
    pop=lambda f,pan=0.:(P(f,'suck_pop_01',-10,1.5,pan,cut=5),P(f,OG+'magic-2',-22,1.8,pan,cut=5));st=lambda f,g=-17,r=1.4,pan=0.:P(f,IM+'footstep_carpet_00%d'%(f%5),g,r,pan,cut=4)
    # it leans
    bed(OG+'wind-1',AA,EE,-38,.6);[P(8+i*13,'mosquito_01' if 0 else OG+'electric-1',-34,2.2,.2-.1*i,cut=9) for i in range(3)];P(6,RP+'creak1',-20,.9,.1,cut=14);P(TOPC-4,RP+'creak2',-17,1.1,.1,cut=14);clat(TOPC,-20,3)
    P(BB+4,OG+'breath-2',-24,1.,-.1,cut=10);[P(TCH+i*.7,'pop_1',-14,1.2+.1*i,-.2+.1*i,cut=3) for i in range(2)];P(TCH+1,OG+'slap-1',-11,.9,-.1,cut=5);P(LOOKM+2,'squeak_1',-26,1.6,.2,cut=3);P(PNTM,OG+'breath-1',-16,.8,.2,cut=12)
    # one after the other
    [st(DD+2+i*4,-15,1.1,-.3+.04*i) for i in range(4)];P(TWG-4,OG+'electric-1',-20,.6,-.1,cut=6);[P(TWG+i*.9,IM+'impactMetal_light_00%d'%(i%5),-14,1.5+.1*(i%4),-.2+.03*i,cut=6) for i in range(13)];P(FALLM,RP+'creak1',-18,1.4,-.1,cut=6);P(FALLM+7,RP+'metalPot1',-6,1.,-.2);P(FALLM+8,RP+'metalPot3',-10,1.2,-.2);P(FALLM+7,'body_fall_01',-10,.9,-.2);clat(TWG+3,-18,3)
    pop(POP1,-.1);clat(GRABP,-18,1,1.4);pop(POP2,-.1);P(BACK,IM+'impactGlass_light_001',-11,1.1,.2,cut=8);pop(BACK,-.1);P(SEEP+3,OG+'breath-2',-18,1.3,-.1,cut=8)
    P(GG+3,OG+'whoosh-4',-20,1.3,.1);bed(OG+'rain-1',RN,SPR+8,-14,1.1,.1,.3);[P(SPR+i*1.4,'pop_%d'%(1+i%4),-12,1.+.12*i,.2,cut=4) for i in range(7)];P(SPR+10,OG+'breath-1',-18,.9,-.1,cut=10)
    [P(CRK+i*2,'crunch_0%d'%(1+i),-14,1.3,-.1,cut=4) for i in range(3)];P(WND,'rubber_stretch_01',-10,.9,-.1,cut=8);P(PUN,OG+'slap-1',-4,.7,.1);P(PUN,IM+'impactPunch_heavy_001',-3,.8,.1);P(PUN+1,OG+'ground_slam-2',-10,1.2);clat(PUN,-8,6);P(UPA,OG+'whoosh-2',-10,1.2,.2);P(BLW-2,OG+'breath-2',-16,1.6,-.1,cut=7);P(BLW,'whistle_fall_01',-14,1.2,.2,cut=9);clat(DOWN,-5,7,.9);P(DOWN,RP+'metalPot2',-8,.9,.2);P(DOWN,'body_fall_03',-9,.9,.2);P(LASTC,IM+'impactGlass_light_002',-10,1.3,.2,cut=8)
    # somebody needs us
    [P(I_+i*9,OG+'siren-1',-14,1.2,.0,cut=12) for i in range(3)];P(AL2,OG+'whoosh-3',-12,1.2);[P(AL2+i*4,FS+'gasp-1',-18,1.3+.1*i,-.4+.4*i,cut=5) for i in range(2)]
    for i,f in enumerate((J1,J2,J3,J4)): P(f,OG+'whoosh-%d'%(1+i),-8,1.2);P(f+2,IM+'impactPunch_medium_00%d'%i,-8,.9)
    P(J2+2,OG+'electric-1',-10,1.4,0,cut=6);clat(J3+2,-12,3,1.3,0.);pop(J4);[P(JMP+i*2,OG+'whoosh-3',-13,1.+.12*i,-.3+.15*i) for i in range(4)];clat(JMP+6,-15,5)
    # the monster
    bed(OG+'wind-1',KKK,RR,-34,1.);[P(KKK+2+i*8,OG+'ground_slam-%d'%(1+i),-8,.7) for i in range(3)];[P(KKK+i*5,'squeak_%d'%(1+i%4),-13,.7+.1*(i%3),.1,cut=6) for i in range(6)];[P(KKK+4+i*7,OG+'car_horn-1' if i%2 else OG+'bicycle_horn-1',-19,1.1+.1*i,(-1)**i*.6,cut=8) for i in range(4)]
    for f,g,r in((L1,-5,1.),(L2_,-6,.8),(L3,-9,1.4)): land(f,g,r);P(f-5,OG+'whoosh-3',-16,1.,0)
    P(L4-4,'whistle_fall_01',-14,1.3,-.4,cut=7);P(L4,OG+'splash-3',-12,1.2,-.4,cut=6);P(L4+2,'squeak_3',-13,1.1,-.3,cut=5);P(L4+7,'body_fall_02',-7,1.,-.3)
    P(MMM+3,OG+'whoosh-4',-13,1.1);P(SWG-2,'rubber_stretch_01',-10,.8,0,cut=8);[P(SWG+i*4,OG+'whoosh-2',-9,1.+.15*i) for i in range(3)];P(SLM,OG+'ground_slam-2',-3,.8,-.2);P(SLM,OG+'squish-1',-8,.7,-.2);land(SLM,-5,.8,-.2);P(SLM+4,'boing_ruler_01',-18,.8,-.2,cut=10)
    [P(PULL-3+i*3,OG+'electric-1',-17,.7+.1*i,-.2,cut=4) for i in range(3)];P(PULL,OG+'whoosh-1',-11,1.3,.4);P(BNK,OG+'bell-1',-7,.8,.1,cut=22);P(BNK,RP+'metalPot1',-7,.7,.1);P(BNK+2,'boing_2',-15,.8,.1,cut=9)
    [(P(f,OG+'electric-1',-5,1.2,.1,cut=6),P(f,OG+'thunder-1',-9,1.5,.1,cut=14),P(f,'spark_1',-8,1.,.1)) for f in(ZP1,ZP2)];P(ZP2+6,OG+'steam_whistle-1',-26,.5,.1,cut=10)
    pop(P__);[P(P__+1+i*3,'crunch_0%d'%(1+i),-15,1.5,0,cut=4) for i in range(3)];P(P__+5,OG+'whoosh-5',-18,1.4,.4);[P(WIP+i*2,OG+'cloth-1' if 0 else RP+'cloth2',-13,1.6+.1*(i%2),0,cut=3) for i in range(4)];P(WIP+3,'squeak_2',-16,1.5,0,cut=3);pop(WIP+9)
    [P(QQ+i*2,OG+'slap-1',-13,1.2+.1*i,(-1)**i*.3,cut=4) for i in range(4)];P(TIE-3,'rubber_stretch_01',-8,1.2,0,cut=5);P(TIE,OG+'whip-1',-9,1.1);P(TIE+2,'boing_1',-14,1.,0,cut=10);[P(POSE+i*1.5,OG+'whoosh-3',-18,1.5,-.6+.4*i) for i in range(4)];P(POSE+18,OG+'ding-2',-13,1.6,0,cut=12)
    # nothing left
    bed(OG+'wind-1',RR,SSS,-28,.7);[P(RR+5+i*9,IM+'footstep_concrete_00%d'%(i%5),-15,.7,-.2,cut=8) for i in range(6)];bed(OG+'rain-1',RR,SSS,-30,1.3);[P(SNL-8+i*6,OG+'squish-1',-25,1.6+.1*(i%2),-.3+.12*i,cut=4) for i in range(6)];P(SNL+8,'squeak_1',-26,1.2,0,cut=3)
    P(DOOR,RP+'doorOpen_1',-9,.8,-.3);P(DOOR+2,RP+'creak3',-13,.7,-.3,cut=16);bed('rumble_01',DOOR+8,LITE,-17,.6,.4,.1,40);P(EGG1,OG+'squish-1',-9,.9,.2,cut=6);P(EGG2,OG+'squish-1',-8,1.1,.3,cut=6);P(LITE,IF+'click_003',-6,.8);clat(LITE,-9,5);P(ROAR,OG+'roar-1',-3,.8,.2,cut=26);P(ROAR,'rumble_2',-7,.8,.2,cut=24);bed(OG+'wind-2',ROAR,UU,-12,1.4,.1,.3,30);clat(ROAR+4,-10,6)
    [P(NOSE+i,'pop_1',-13,1.1+.1*i,-.3+.1*i,cut=3) for i in range(4)];P(ZN-2,RP+'creak1',-15,.8,.3,cut=8);P(ZN+3,OG+DS+'2',-8,.9,.3,cut=8);P(ZN+3,IM+'impactMetal_light_001',-9,1.2,.3);bed(OG+'clock_tick-2',NOSE+8,ZN-2,-20,1.)
    # they try
    P(V1+3,OG+'whoosh-2',-9,1.2);P(V1+5,IM+'impactPunch_heavy_001',-4,.9);P(V1+6,RP+'metalPot1',-5,.8);clat(V1+6,-9,4);[P(V2+i*.9,IM+'impactMetal_light_00%d'%(i%5),-12,1.4+.1*(i%4),0,cut=5) for i in range(14)];clat(V2+5,-13,6);pop(V3);P(V3+3,'whistle_fall_01',-13,1.4,0,cut=5);P(V3+8,'gulp_2',-5,.7);P(V3+11,IM+'impactPlate_heavy_000' if 0 else RP+'metalPot2',-6,.8);[P(V3+12+i,'crunch_0%d'%(1+i%6),-14,.8,0,cut=4) for i in range(2)]
    bed(OG+'rain-1',V4,CRN,-13,1.1,.1,.1);[P(V4+3+i*1.5,'pop_%d'%(1+i%4),-12,1.+.1*i,.2,cut=4) for i in range(6)];P(V4+4,'rubber_stretch_02' if 0 else 'balloon_squeak',-14,.6,.2,cut=14);[P(CRN+4+i*7,OG+'ground_slam-%d'%(1+i),-9,.8,.3) for i in range(3)];clat(CRN+4,-13,5);[P(CRN+i*1.6,'teeth_%d'%(1+i%4),-17,1.3,-.4,cut=3) for i in range(13)]
    # wait
    [P(W_+i*1.6,'teeth_%d'%(1+i%4),-21,1.3,-.1,cut=3) for i in range(4)];P(TH1,OG+'magic-2',-16,1.2,.1,cut=18);[P(TH1+10+i*6,'squeak_%d'%(1+i%4),-22,1.4,.1,cut=5) for i in range(3)];P(TH2+5,OG+'ding-2',-16,1.7,.1,cut=12);P(IDEA,OG+'ding-1',-9,1.3,0,cut=12)
    P(XX,RP+'doorOpen_2',-11,1.,-.5);P(PULLO,'rubber_stretch_01',-13,.7,-.3,cut=8);P(PULLO+5,OG+'squish-1',-8,.6,-.1);P(PULLO+6,'body_fall_03',-9,.8,-.1);P(HORR,FS+'gasp-1',-7,.6,0,cut=12);[P(HORR+3+i*1.5,'squeak_1',-21,1.8,0,cut=2) for i in range(7)];P(STARS,OG+'magic-3',-9,1.,0,cut=16);P(SPG-2,'rubber_stretch_01',-8,1.4,0,cut=4);P(SPG,'boing_1',-6,.9,0,cut=12);P(SPG,OG+'whip-1',-10,.8);[P(SPG+1+i,OG+'whoosh-3',-15,1.2+.1*i,(-1)**i*.4) for i in range(4)]
    P(YY,OG+'whoosh-2',-8,.9);[(P(TOOL+i*2.2,OG+'slap-1',-13,1.4+.05*i,(-1)**i*.4,cut=4),P(TOOL-1+i*2.2,OG+'whoosh-3',-19,1.6,(-1)**i*.5,cut=4)) for i in range(8)];P(Z-7,OG+'ding-2',-11,2.,0,cut=8)
    # the great washing-up
    bed(OG+'bubbles-2',ZZ,TINY,-13,1.,.1,.2,50);bed(OG+'water_flow-1',ZZ,TINY,-20,1.3,.1,.2);[P(f,'squeak_%d'%(1+int(f)%4),-12-4*((int(f)//5)%2),1.2+.12*(int(f)%4),.2,cut=4) for f in range(ZZ+2,TINY-4,5) if not Z2<=f<Z3];[P(f,OG+'whoosh-3',-20,1.3+.1*(f%3),.3,cut=5) for f in range(ZZ+4,TINY-4,8)];[P(f,IM+'impactGlass_light_00%d'%(f%5),-14,1.1+.1*(f%3),.5,cut=5) for f in range(ZZ+8,TINY-2,4)]
    [P(f,OG+'spray-1' if 0 else RP+'cloth2',-9,2.1+.2*((f//3)%2),-.2+.4*((f//6)%2),cut=3) for f in range(Z2,Z3,3)];P(Z2,OG+'squish-1',-10,1.);P(Z2+16,OG+'breath-1',-10,.5,0,cut=14);P(TINY-1,'pop_1',-7,1.,.1);P(TINY,IM+'impactGlass_light_001',-11,1.4,.1,cut=8);[P(f,'squeak_toy_05',-24,1.8,0,cut=3) for f in(BLK1,BLK1+7)]
    P(CLN,OG+'whoosh-4',-14,1.,-.2);P(CLN+8,OG+'magic-3',-13,1.3,.1,cut=18);[P(CLN+6+i*5,OG+'ding-2',-20,1.8+.1*i,-.4+.3*i,cut=6) for i in range(3)];P(SOF,'body_fall_01',-17,1.2);P(SOF+4,OG+'breath-2',-17,.7,0,cut=12);[P(SNF+i*3,OG+'breath-1',-14,1.9,0,cut=3) for i in range(2)];P(LKL,RP+'cloth2',-20,1.1,-.1,cut=4);P(LKL+7,RP+'cloth2',-20,1.2,.1,cut=4);P(UPS,'rubber_stretch_01',-14,.8,0,cut=14);[P(UPS+2+i*2,'squeak_%d'%(1+i),-15,1.4,(-1)**i*.3,cut=4) for i in range(4)];P(DROPF,FS+'gasp-1',-10,1.2,0,cut=8);P(OUT-3,OG+'splash-1',-7,1.);bed(OG+'bubbles-1',OUT-6,OUT+1,-10,1.2,.05,.05)
    # hung out to dry
    bed(OG+'wind-1',OUT,END-8,-27,.9);[P(OUT+6+i*17,RP+'creak1',-24,1.3+.1*(i%2),-.2,cut=10) for i in range(5)];[P(DRIP+i*9,'pop_2',-22,2.+.1*(i%3),-.3+.1*i,cut=3) for i in range(8)];pop(BPOP,.3);P(BPOP+3,'boing_3',-20,1.2,.3,cut=6);pop(BRET,.3);P(TNOS,'pop_1',-13,1.2,.1,cut=3);P(OLK+2,OG+'breath-2',-17,1.1,0,cut=10);P(END-10,'pop_1',-14,1.4,0,cut=3)
    c=[0,BB,DD,EE,GG,HH,PUN,I_,JJ,KKK,KL,MMM,NN_,OOO,P__,QQ,RR,SSS,LITE,UU,VV,CRN,W_,XX,YY,ZZ,Z2,Z3,TINY,CLN,SOF,UPS,OUT,END]
    lv=[-28,-27,-25,-26,-25,-23,-21,-20,-18,-20,-23,-18,-18,-20,-25,-18,-26,-29,-20,-28,-18,-21,-26,-20,-18,-18,-19,-18,-26,-20,-25,-21,-25]
    assert len(lv)==len(c)-1,(len(lv),len(c));k.fx*=1.9;k.out([('p%02d'%i,c[i+1]-c[i],lv[i]) for i in range(len(lv))],.6)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
