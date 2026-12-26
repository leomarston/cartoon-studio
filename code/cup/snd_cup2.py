"""snd_cup2.py: Undercup 2, Applause. Marimba and bones in six-eight. After every clap there's a hole in the music. python3 snd_cup2.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/cup']
from snd_kit import *
from cup2 import *
CS,NS,PS,LS,SS,QS,XS=C,N,P,L,S,Q,X;N=END;FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/'
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k): m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
TU=['E5 r E5 D5 C5 B4','C5 r A4 A4 r r','D5 r D5 C5 B4 A4','B4 r G#4 E4 r r','A4 C5 E5 A5 r G5','F5 r D5 D5 r r','E5 D5 C5 B4 r G#4','A4 r r r r r'];HA_=['Am','Am','Dm','E','Am','Dm','E','Am']
CH=dict(Am=('A2','E2','A3 C4 E4'),Dm=('D2','A2','A3 D4 F4'),E=('E2','B2','G#3 B3 D4'),C=('C2','G2','G3 C4 E4'),F=('F2','C3','A3 C4 F4'),G=('G2','D3','G3 B3 F4'))
TC=['G5 r E5 G5 r E5','A5 r F5 D5 r r','F5 r D5 F5 r D5','G5 r E5 C5 r r'];HC=['C','F','G','C']
def music():
    b=Band('cu2',N);n,seq,ch=b.n,b.seq,b.ch
    def son(a,e,s=3.1,tune=TU,har=HA_,k=0,v=88,bar=0,drums=True,lead=('mar',),oct=0,back=True):
        """the son: six quick ones to a bar"""
        i=0
        while a+i*6*s<e-1:
            f=a+i*6*s;B_=(i+bar)%len(tune);r5,r2,c=CH[har[B_]]
            for j,p in enumerate(tune[B_].split()):
                t=f+j*s
                if p!='r' and t<e-1: [n(l,t,s*.95,up(p,k+oct),v-(10 if q else 0)) for q,l in enumerate(lead)];len(lead)==1 and n(lead[0],t,s*.95,up(p,k+oct-12),v-24)
            if back:
                for t,g in((0,r5),(3,r2)): f+t*s<e-1 and n('ub',f+t*s,s*2.4,up(g,k),90)
                for t in(1,2,4,5): f+t*s<e-1 and ch('gt2',f+t*s,s*.7,' '.join(up(x,k) for x in c.split()),58)
            if drums:
                for t,i_,v_ in((0,'caj',86),(2,'cng',64),(3,'caj',74),(4,'cng',70),(5,'cng',58)): f+t*s<e-1 and n(i_,f+t*s,2,0,v_)
                for t in range(6): f+t*s<e-1 and n('rat' if 0 else 'shk',f+t*s,1.2,0,40 if t%3 else 56)
            i+=1
    def boom(f,v=112): n('tim',f,20,'E2',v);n('tim',f,20,'A1',v-6);n('gong',f+1,50,0,v-24);n('bd',f,10,0,v);ch('bs',f,6,'E1 A1',v-10)
    def tock(f): n('clv',f,3,0,84);ch('mar',f,8,'E4 A4',86);n('cel',f+2,10,'E6',60)
    # above
    son(0,KNO+1,3.,TC,HC,v=74,drums=False);[n('xy',KNO+1+i*1.4,1.3,p,54) for i,p in enumerate(('A4','C5','D#5','F#5'))];[n('xy',FEEL+4+i*3.4,1.4,('E5','D#5')[i%2],58) for i in range(4)];n('pzb',GRB,5,'E2',84);seq('mar',SNK-2,1.3,'E5 C5 A4 F4 D4',66,1.3);n('kal',MLK+2,8,'E5',54);n('kal',MH,8,'B4',56)
    son(KIN,JMP,2.7,TC,HC,v=84);seq('hp',JMP,1.2,'C6 A5 F5 D5 B4 G4 E4 C4 A3 F3 D3 B2 G2',72,2.2)
    # there it is
    n('caj',LND,4,0,100);n('caj',LND+4,4,0,80);n('cb',LND+6,EYO-LND,'A1',58);[n('pz',LND+8+i*9,4,p,48) for i,p in enumerate(('E4','F4'))];ch('tr',CRN,EYO-CRN,'A2 E3',50);ch('sl',CRN+8,EYO-CRN-6,'A2 E3 C4',56);n('gong',EYO,60,0,74);ch('ch' if 0 else 'sl',EYO,SEEB-EYO,'F2 C3 A3',62);seq('cel',SEEB,2.2,'A5 C6 E6 A6',66,6.)
    n('tim',HUP+1,8,'A2',96);n('tim',HUP+3,8,'E2',100);ch('mar',HUP+3,10,'A3 E4 A4 C5',90);[n('caj',HUP+8+i*3,2,0,60+i*6) for i in range(4)]
    # she's good
    son(CS,D_,2.8,k=0,v=94,lead=('mar','xy'));n('tri',N2+3,8,0,60);son(D_,LOV,2.8,v=70,bar=3);seq('hp',LOV,1.,'A4 C5 E5 A5 C6 E6 A6',66,5.);n('tri',LOV+4,16,0,70);ch('tr',E_,CL1-E_,'E4 A4 C5',70);[n('sn',E_+i*1.5,1.4,0,46+i*3) for i in range(11)];n('caj',SHT,4,0,96);boom(CL1);n('xy',HEAD,3,'E5',84);n('xy',HEAD+5,2,'C5',60);seq('mar',MORE,2.6,'E5 r E5 D5 C5 B4',72,2.6)
    # like always?
    seq('pz',F_,3.6,'A3 C4 E4 D#4',56,3.);n('clv',NOD_,2,0,58);n('clv',NOD_+4,2,0,58)
    son(G,TR1,2.5,v=80,bar=4)
    for i,f in enumerate((TR1,TR2,TR3)): seq('xy',f,1.,' '.join(up(x,-i*2) for x in 'E6 C6 A5 F5 D5 B4'.split()),70,1.);n('tim',f+6,6,('A2','G2','E2')[i],92);n('caj',f+6,3,0,92)
    n('pzb',LEG,4,'E2',62);[n('pzb',H_+2+i*6,5,p,60-i*3) for i,p in enumerate(('A2','G#2','G2','F#2','F2'))];ch('sl',H_,IN1-H_,'A2 E3',34);tock(IN1);seq('mar',POSE,1.5,'A4 C5 E5 A5',84,2.);ch('mar',POSE+6,8,'A4 C5 E5 A5',88);n('caj',POSE+6,3,0,84)
    seq('pz',I_+1,3.2,'E4 D#4 D4',58,3.);n('pzb',HDF,5,'A1',84);[n('xy',HDF+9+i*2.6,1.4,('A4','E4')[i%2],58-i*2) for i in range(6)];tock(IN2);n('pzb',J+3,8,'D#2',72)
    # she can't do it badly
    seq('mar',K,4.4,'A4 r G#4',54,3.);n('cel',IDEA,12,'E6',74);n('cel',IDEA+2,12,'A6',70);[n('pzb',LS+i*4,3,p,78) for i,p in enumerate(('A2','D#2','G2'))];[n('mar',LS+2+i*4,2.4,p,70) for i,p in enumerate(('F4','B3','D#4'))]
    seq('hp',TRP,1.2,'A3 C4 E4 A4 C5 E5 A5 C6 E6 A6 C7 E7',82,2.);ch('mar',LNDK,10,'A4 C#5 E5 A5',96);n('jc',LNDK,18,0,70);n('caj',LNDK,3,0,90);boom(CL2)
    son(M+2,HEEL,2.6,v=66,drums=False,bar=2);seq('hp',HEEL,.9,'E4 G#4 B4 E5 G#5 B5 E6',78,2.);boom(CL3,114)
    [(n('cng',NS+i*1.6,1.6,0,70+i*8),n('caj',NS+i*1.6,1.6,0,70+i*8)) for i in range(4)];n('tim',BOOT,6,'E2',100);[(n('xy',f,3,p,96),n('mar',f,3,up(p,-12),80)) for f,p in((PI1,'A5'),(PI2,'D5'),(PI3,'E6'))];ch('tr',PI3,CL4-PI3,'E4 G#4 D5',80);boom(CL4,118)
    seq('gt',O+3,5.,'E4 C4 A3 r F3 E3',62,8.);seq('kal',TURN,3.,'A4 B4',52,3.);n('xy',POPB+3,3,'E6',58);seq('mar',PS,2.4,'A4 C5 E5 A5',72,2.4);n('pz',ME_,4,'E4',58);n('pz',ME_+9,4,'F4',60);[n('mar',NODS+i*2,1.8,'A5',56+i*2) for i in range(6)]
    # his turn
    [n('cng',QS+i*3,2,0,50+i*2) for i in range(12)];ch('sl',QS,R_-QS,'E2 B2',46);n('xy',SPIT+6,3,'F#4',60);[n('gt2',RUBH+i*2,1.5,p,54) for i,p in enumerate(('E4','G#4','B4','D5','E5'))];[n('sn',R_-6+i*1.5,1.4,0,56+i*4) for i in range(12)];ch('tr',R_,GUM-R_,'E4 G#4 B4',74);[n('vn',GUM+i*1.1,1.1,p,72) for i,p in enumerate(('E4','F#4','A4','C5','D#5','F#5','A5'))];seq('xy',SNP+1,1.2,'A5 F5 D5 B4 G#4 E4 C4',62,1.2);n('tim',CHIN,8,'A1',104);n('xy',CHIN,3,'E5',86)
    [n('mar',SS+4+i*7,6,p,58-i*4) for i,p in enumerate(('A4','G#4','G4','F#4','F4','E4'))];n('cb',YWN,18,'E2',52);n('cb',YWN+10,16,'B1',48);ch('tr',INH,INK-INH,'E3 G#3 D4',44);[n('sn',INH+i*2,1.6,0,30+i*2) for i in range(int((INK-INH)/2))];tock(INK)
    son(INK+3,U,2.4,v=88,bar=6,lead=('mar','xy'));son(U,SQ-1,2.6,v=62,drums=False);n('tim',SQ,6,'E2',88);seq('mar',SQ+2,2.,'E5 D5 C5 B4 A4 G#4 E4',74,2.);tock(IN2K);son(V,BUTT-1,2.4,v=60,drums=False,bar=2);n('tim',BUTT,6,'D#2',90);seq('mar',BUTT+3,2.2,'F5 E5 D5 C5 B4 A4 G#4',76,2.2);tock(IN3K);seq('hp',IN3K+1,.8,'E4 A4 C5 E5 A5 C6 E6 A6',78,3.)
    # and nobody claps up there
    son(XS,LUP-2,2.5,v=94,lead=('mar','xy'),bar=4);[n('clv',TIK+i*2,1.4,0,62 if i%2 else 48) for i in range(11)]
    seq('gt',LUP+2,5.,'E4 D4 C4',58,6.);[n('gt',WLK+i*8,8,p,56) for i,p in enumerate(('A3','G3','F3'))];n('kal',LIP,10,'E5',50);n('kal',LIP+8,10,'D5',48);[n('cel',BOW+i*5,9,p,62) for i,p in enumerate(('E5','D5','C5','A4'))]
    n('cb',EY1,TEARF-EY1,'A1',52);ch('sl',TEARF-4,A2-TEARF+4,'F2 C3 A3 E4',66);n('cel',TEARF+2,14,'E6',58);[n('vn',TEARF+4+f,d,p,72) for f,d,p in((0,6,'C5'),(6,6,'E5'))];ch('tr',A2,CL5-A2,'E3 B3 G#4',64);ch('tr',TSEE,CL5-TSEE,'D4 F4 B4',74);n('xy',TSEE,3,'E6',84);[n('cng',B2+i*1.5,1.4,0,54+i*3) for i in range(15)];[n('tim',B2+i*2.,2,'E2',56+i*4) for i in range(11)]
    boom(CL5,124);n('xy',THIN,6,'E6',62);n('xy',THIN+4,4,'E6',44)
    # there's a leaf coming down
    for i,p in enumerate('E6 C6 A5 C6 E6 C6 A5 E5 A5 C5 E5 A4'.split()): n('cel',FLAT+2+i*3.3,6,p,62-i);i%3==0 and n('hp',FLAT+2+i*3.3,9,('A3','F3','D3','E3')[i//3],58)
    n('pzb',CATCH,5,'A2',70)
    for i,f in enumerate((BL1,BL2,BL3)): seq('mar',f,1.2,' '.join(up(x,i*4) for x in 'A4 C5 E5 A5'.split()),66+i*8,1.6);n('caj',f,2,0,60+i*8)
    ch('mar',FULL,10,'A4 C#5 E5 A5',92);n('jc',FULL,20,0,62);n('kal',FULL+8,8,'E6',58);ch('tr',E2,NO-E2,'A4 C5 E5',74);seq('hp',E2,1.,'A4 C5 E5 A5 C6 E6 A6',64,3.);ch('bs',NO,4,'E2 A#2 E3',104);n('caj',NO,3,0,104);n('xy',NO+1,3,'E6',84)
    for f,p in((TP1,'E6'),(TP2,'G6'),(TP3,'C7')): n('tri',f,10,0,66);n('cel',f,10,p,60)
    [n('mar',BW2+i*3.2,3,p,64) for i,p in enumerate(('E5','D5','G5'))]
    # above
    n('mar',POPO,4,'C6',74);son(F2,HNDB-1,3.,TC,HC,v=66,drums=False);[n('xy',HNDB+i*2.8,1.4,p,56) for i,p in enumerate(('E5','D#5','D5'))];son(FAN,END-14,3.,TC,HC,v=88);ch('mar',END-11,8,'C4 E4 G4 C5',90);n('ub',END-11,8,'C2',90);n('clv',END-4,2,0,60)
    b.save()
def mix():
    k=Kit('cu2',N);P=k.P;pn=lambda x:max(-.7,min(.7,(x-2000.)/900.))
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L_=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L_,fi=(fi if f==a else .3),fo=(fo if f+L_>=b else .5));f+=seg
    kick=lambda f,g=0,pan=0.,r=1.:(P(f,IM+'impactPunch_medium_00%d'%(f%5),-9+g,1.3*r,pan,cut=6),P(f,'pop_2',-15+g,.7*r,pan,cut=5));bnc=lambda f,g=0,pan=0.,r=1.:P(f,IM+'impactSoft_medium_00%d'%(f%5),-15+g,1.4*r,pan,cut=5)
    bon=lambda f,g=0,pan=0.:(P(f,IM+'impactWood_light_00%d'%(f%5),-12+g,1.5,pan,cut=5),P(f,'teeth_%d'%(1+f%4),-15+g,1.1,pan,cut=5))
    def boom(f,g=0.): g-=3.;P(f,OG+'ground_slam-2',-3+g,.7);P(f,OG+'slap-1',-5+g,.45,cut=20);P(f,OG+'clap-1',-5+g,.4,cut=20);P(f,SF+'lowFrequency_explosion_000',-8+g,.8,cut=40);P(f+4,OG+'ground_slam-4',-14+g,.6,cut=40);P(f-9,OG+'whoosh-4',-12+g,.5);bed(OG+'wind-2',f,f+26,-14+g,1.1,.02,.7,40);[P(f+12+i*2,IM+'impactMining_00%d'%(i%4),-26+g,.8,(-1)**i*.4,cut=5) for i in range(6)]
    # above
    bed(OG+'bird-1',0,B-4,-34,1.);bed(OG+'wind-1',0,B-4,-38,.9);P(2,'bite_apple_01',-24,1.6,-.2,cut=4);P(KNO,IM+'impactWood_light_001',-15,1.2,.3);P(KNO+1,OG+'whoosh-3',-20,1.4,.3);[bon(KNO+4+i*3,-8,.3) for i in range(3)]
    [P(f,IM+'footstep_concrete_00%d'%(i%5),-16,1.5,.1,cut=3) for i,f in enumerate(range(FEEL+4,GRB-4,4))];bnc(GRB,2,.1);P(GRB,'rubber_stretch_01',-22,1.6,.1,cut=5);P(SNK,OG+'whoosh-1',-16,.9,.3);P(SNK+8,IM+'impactSoft_heavy_001',-22,.8,.3);P(MH,RP+'cloth2',-22,1.6,-.2,cut=4)
    for i in range(6): P(KIN+i*2.3,IM+'footstep_concrete_00%d'%(i%5),-13,1.1,-.6+.15*i,cut=4)
    for i in range(6): P(KIN+3+i*2.4,IM+'footstep_carpet_00%d'%(i%5),-14,1.4,-.6+.15*i,cut=4)
    for f,r in((JMP,1.2),(JM2+2,1.),(JM3,1.5)): P(f,OG+'whoosh-3',-15,r,.1)
    P(JM3+3,FS+'dog_bark-1' if 0 else OG+'dog-1',-22,1.2,.2,cut=8);P(JMP+4,'whistle_fall_01',-17,1.,.1,cut=20)
    # there it is
    P(LND,'body_fall_01',-8,1.,-.3);P(LND+2,'body_fall_02',-10,1.2,-.2);P(LND+4,RP+'cloth2',-16,.8,-.2,cut=6);[bnc(f,g,.2) for f,g in((LND+7,0),(LND+17,-3),(LND+25,-6),(LND+36,-10))];bed(OG+'wind-1',B,CS,-30,.5,.2,.4);bed(OG+'breath-1',B+4,EYO,-20,.35,.2,.3,48);P(EYO,'rumble_01',-10,.7,0,cut=26);P(EYO,IM+'impactMining_001',-15,.5,0,cut=20);P(SEEB,'rumble_2',-13,.8,0,cut=16);P(SEEB+1,FS+'gasp-1',-13,.42,0,cut=22)
    P(HUP-4,OG+'whoosh-4',-10,.5);P(HUP+3,OG+'ground_slam-4',-5,.75);P(HUP+1,OG+'ground_slam-3',-8,.8,-.3)
    crowd=lambda a,b,g:bed(OG+'crowd-1',a,b,g,1.,.2,.4,60);tee=lambda f,b,g=-22:[P(q,'teeth_%d'%(1+int(q)%4),g,1.+.1*(int(q)%3),(-1)**int(q)*.6,cut=3) for q in np.arange(f,b,2.5)]
    tee(HUP+8,CS,-24)
    # she's good
    [P(CS+1+i*4.6,IM+'footstep_carpet_00%d'%(i%5),-14,1.3,-.2,cut=4) for i in range(10)];kick(N1-3,-4,-.2);bon(N1,0,-.1);P(N1+2,OG+'whoosh-3',-18,1.6);P(N1+6,OG+'whoosh-5',-16,1.3,.1);[bon(N1+8+i*3,-7,.1) for i in range(4)];kick(N2-4,-3,.1);P(N2-3,OG+'whoosh-3',-17,1.3,.2);bnc(N2+7,0,.2);kick(N3-2,-2,.2);bon(N3+3,-2,.3)
    P(LOV,OG+'magic-2',-15,.8,0,cut=22);P(E_+1,OG+'whoosh-1',-18,1.2);kick(SHT,4,0);P(SHT+1,OG+'whoosh-2',-11,1.1);boom(CL1);bon(HEAD,2,-.3);P(HEAD,IM+'impactPunch_medium_001',-9,1.2,-.3);bnc(HEAD+9,-2,-.4);bnc(HEAD+16,-6,-.4);bed(OG+'laugh-1' if 0 else OG+'breath-2',MORE,F_,-20,.4,.1,.2,18);tee(MORE,F_)
    [P(F_+2+i*2,'teeth_%d'%(1+i%4),-20,1.4,.1,cut=3) for i in range(6)];[bon(NOD_+i*3,-7,.1) for i in range(3)]
    for i in range(5): P(G+i*2.4,IM+'footstep_carpet_00%d'%i,-15,1.4,.4,cut=3)
    for i,f in enumerate((TR1,TR2,TR3)): P(f,OG+'whoosh-3',-17,1.2,.3);P(f+6,'body_fall_0%d'%(1+i),-8,1.2,.3);[bon(f+6+j*1.5,-j*2,.3) for j in range(4)]
    kick(LEG,-6,.2);P(LEG+2,IM+'impactSoft_light_001' if 0 else IM+'impactSoft_medium_002',-20,1.4,.2,cut=5);bed(OG+'breath-1',H_+6,IN1,-22,.4,.2,.3,24);P(IN1,IF+'confirmation_001' if 0 else OG+'ding-1',-13,.8,0,cut=14);[bon(POSE+i,-2,.2) for i in range(0,8,2)];P(POSE+6,OG+'clap-1',-12,1.,.2)
    bon(I_+4,-6,.2);P(HDF,'suck_pop_01',-10,1.,.2);P(HDF+8,IM+'impactPlank_medium_001' if 0 else IM+'impactWood_medium_002',-11,1.4,.2);[bon(HDF+10+i*3,-8-i,.1-.02*i) for i in range(5)];P(IN2,OG+'ding-1',-13,.8,0,cut=14)
    # she can't do it badly
    [P(LS+i*4,IM+'footstep_carpet_00%d'%i,-13,1.,-.1,cut=4) for i in range(3)];P(TRP,'squeak_2',-16,1.2,0,cut=4);P(TRP+1,OG+'whoosh-5',-12,1.,0);P(TRP+8,OG+'whoosh-3',-15,1.3,.1);P(LNDK,IM+'footstep_carpet_002',-8,1.);kick(LNDK+3,2);P(LNDK+4,OG+'whoosh-2',-12,1.1);P(LNDK+2,OG+'magic-2',-18,.8,0,cut=12);boom(CL2,1)
    P(HEEL-4,OG+'whoosh-3',-18,1.2,-.1);kick(HEEL,2,-.1);P(HEEL+1,OG+'whoosh-1',-13,1.);boom(CL3,1);kick(BOOT,6,-.2);P(BOOT+1,OG+'whoosh-2',-12,1.3);[(bon(f,4,p),P(f,IM+'impactWood_heavy_00%d'%i,-9,1.2+.2*i,p)) for i,(f,p) in enumerate(((PI1,.2),(PI2,.3),(PI3,.5)))];P(PI3+1,OG+'whoosh-1',-14,1.2,.3);boom(CL4,2)
    bed(OG+'wind-1',O,PS,-30,.7);P(SIT_+5,'body_fall_02',-15,1.3,-.1);P(SIT_+6,OG+'breath-2',-16,1.1,-.1,cut=12);P(O+6,'balloon_squeak',-26,.8,-.3,cut=20);P(POPB,'pop_balloon_01',-9,1.1,-.3);P(PS+3,'rubber_stretch_01',-24,1.3,-.1,cut=4);bnc(PS+2,-6);P(ME_,RP+'cloth2',-22,1.4,-.3,cut=4)
    # his turn
    bed('heartbeat_01' if 0 else OG+'heartbeat-1',QS,R_,-20,1.,.1,.1,40);P(SPIT,'suck_pop_01',-10,1.6,-.2);P(SPIT+6,OG+'splash-5',-17,1.6,-.05,cut=4);[P(RUBH+i*2,RP+'cloth2',-19,1.6,-.2,cut=3) for i in range(5)];[P(R_+i*3.6,IM+'footstep_carpet_00%d'%i,-9,.9,-.15+.05*i,cut=5) for i in range(4)];P(GUM,OG+'squish-1',-10,1.1,0,cut=6);P(GUM+1,'rubber_stretch_01',-6,.9,0,cut=9);P(SNP,'boing_1',-8,1.1,0,cut=10);P(SNP+1,OG+'whoosh-3',-15,1.);P(CHIN,'body_fall_03',-6,1.,0);P(CHIN,IM+'impactSoft_heavy_001',-7,.9);bnc(CHIN+1,2);P(CHIN+4,'squeak_3',-18,1.1,.05,cut=4)
    [P(SS+i*5,IM+'impactSoft_medium_00%d'%(i%5),-25-i*.4,1.7,0,cut=3) for i in range(9)];P(YWN,OG+'breath-1',-7,.38,0,cut=34);P(STOP,'squeak_1',-27,1.6,0,cut=3);bed(OG+'breath-2',T0,INH,-20,.45,.1,.1,20);P(INH-2,OG+'breath-1',-5,.5,0,cut=20);P(INH,OG+'wind-2',-12,1.6,0,cut=18);[P(INH+i*2,IM+'impactSoft_medium_001',-24,2.,0,cut=2) for i in range(4)];P(INK,OG+'ding-1',-11,1.,0,cut=14);tee(INK+2,U,-17);crowd(INK+2,U,-26)
    P(SITB,OG+'whoosh-3',-16,1.);P(SQ,'horn_toy_01',-17,.7,0,cut=7);P(SQ,'boing_2',-13,.9,0,cut=8);P(SQ,'body_fall_01',-13,1.1);[bnc(SQ+4+i*4,-3-i) for i in range(4)];P(IN2K,OG+'ding-1',-11,1.12,0,cut=14);tee(IN2K,V,-17)
    kick(V,-1,-.4);P(V+2,OG+'whoosh-3',-17,1.4,-.1);kick(BUTT,3);P(BUTT,'horn_toy_02',-17,1.,0,cut=7);[bnc(BUTT+5+i*5,-3-i) for i in range(4)];P(IN3K,OG+'ding-1',-10,1.26,0,cut=16);tee(IN3K,XS,-15);crowd(IN3K,LUP,-22)
    # nobody claps up there
    [bon(TIK+i*2,-4 if i%2 else -7,.2) for i in range(11)];bed(OG+'breath-2',LUP,Z,-25,.42,.3,.3,44);[P(WLK+2+i*8,IM+'footstep_carpet_00%d'%i,-18,1.1,0,cut=5) for i in range(4)];P(BOW,RP+'cloth2',-19,.9,0,cut=7);P(BOW+2,'creak_1',-28,1.3,0,cut=6);P(EY1,'rumble_01',-13,.7,0,cut=16);P(EY1+12,FS+'gasp-2',-16,.45,0,cut=18);P(TEARF+12,'pop_2',-17,.7,0,cut=5);P(TEARF+15,OG+'splash-3',-16,.9,0,cut=8)
    bed('rumble_01',A2,CL5-8,-13,.8,.4,.1,40);P(TSEE,FS+'gasp-1',-11,1.05,-.1,cut=8);[P(B2+i*4,IM+'footstep_carpet_00%d'%(i%5),-12,1.3,-.5+.07*i,cut=4) for i in range(6)];boom(CL5,4);bed(OG+'wind-1',CL5+20,OPN,-24,.7,.4,.3)
    P(OPN,RP+'creak3',-15,.6,0,cut=12);P(THIN,OG+'paper-1',-12,1.4,0);P(FLAT,OG+'paper-3',-14,1.,0);[P(FLAT+6+i*8,OG+'paper-%d'%(1+i%5),-18,.8,(-1)**i*.2,cut=8) for i in range(5)];P(CATCH,OG+'paper-2',-10,1.1,0);[P(CATCH-16+i*4.4,IM+'footstep_carpet_00%d'%i,-15,1.3,0,cut=4) for i in range(3)]
    for i,f in enumerate((BL1,BL2,BL3)): P(f-7,OG+'breath-1',-14,1.5,-.05,cut=6);P(f,OG+'breath-2',-11,1.2,0,cut=8);P(f+1,'balloon_squeak',-19,.8+.2*i,.05,cut=7)
    P(FULL,'pop_1',-8,.7,.05);P(FULL+1,'boing_3',-17,1.2,.05,cut=8);P(FULL+9,'burp_01' if 0 else FS+'duck-2',-34,.5,.05,cut=3)
    P(E2+2,OG+'whoosh-4',-12,.5);P(NO-2,OG+'whoosh-2',-10,.6);P(NO+2,'creak_1',-14,.6,0,cut=9);[bon(NO+i,-3,.2) for i in range(0,6,2)];P(NO,FS+'gasp-1',-14,1.1,-.1,cut=7);[P(f,IM+'impactMining_000',-20,1.6,0,cut=5) for f in(TP1,TP2,TP3)];P(BW2+4,OG+'breath-2',-15,.45,0,cut=16);tee(BW2,F2,-24)
    # above
    bed(OG+'bird-1',F2,END-6,-34,1.);P(POPO,'suck_pop_01',-10,1.1,.3);P(POPO+9,OG+'slap-1',-19,1.6,.0,cut=4);[P(HNDB+i*4,OG+'paper-%d'%(1+i),-13,1.4,-.1,cut=5) for i in range(3)];[P(FAN+3+i*4.5,OG+'whoosh-3',-24,1.5+.1*(i%2),-.05,cut=4) for i in range(11)];[P(FAN+3+i*4.5,OG+'paper-%d'%(1+i%5),-22,1.8,-.05,cut=4) for i in range(11)]
    c=[0,KIN,B,CRN,HUP,CS,E_,CL1,MORE,G,H_,POSE,HDF,K,LS,TRP,CL2,M,CL3,NS,CL4,O,PS,QS,R_,CHIN,SS,T0,INK,U,XS,LUP,Y,EY1,A2,B2,CL5,OPN,FLAT,D2,FULL,NO,TP1,F2,FAN,END];nm=['p%02d'%i for i in range(len(c)-1)]
    lv=dict(zip(nm,[-23,-21,-29,-25,-21,-19,-20,-24,-25,-22,-29,-22,-27,-25,-22,-20,-22,-23,-22,-19,-22,-26,-23,-25,-21,-22,-28,-29,-19,-22,-19,-26,-27,-23,-21,-19,-24,-30,-24,-23,-21,-23,-27,-22,-20]))
    assert len(lv)==len(nm),(len(lv),len(nm));k.fx*=2.0;k.out([(nm[i],c[i+1]-c[i],lv[nm[i]]) for i in range(len(nm))],.6)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
