"""snd_gu1.py: GULL!, The Egg. One old shanty in three; whenever she looks at him it stops. python3 snd_gu1.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/gull2']
from snd_kit import *
from gu1 import *
GN,GNN=G,N;CKF=C;N=END;FS='freesound/';IF='interface-sounds/'
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k): m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
# the shanty: (beat, length, note), three to the bar, sixteen bars
TUNE=[(0,2,'D5'),(2,1,'B4'),(3,2,'G4'),(5,1,'A4'),(6,1,'B4'),(7,1,'D5'),(8,1,'B4'),(9,3,'A4'),(12,2,'E5'),(14,1,'C5'),(15,2,'A4'),(17,1,'B4'),(18,1,'C5'),(19,1,'B4'),(20,1,'A4'),(21,3,'D4'),
 (24,2,'D5'),(26,1,'B4'),(27,2,'G4'),(29,1,'A4'),(30,1,'B4'),(31,1,'D5'),(32,1,'G5'),(33,3,'E5'),(36,1,'D5'),(37,1,'C5'),(38,1,'B4'),(39,2,'A4'),(41,1,'F#4'),(42,5,'G4')]
HAR=['G','G','G','D','C','D','D','D','G','G','G','C','G','D','G','G'];CHD=dict(G=('G2','D3 G3 B3'),D=('D2','D3 F#3 C4'),C=('C2','E3 G3 C4'),A=('A2','E3 A3 C4'),Em=('E2','E3 G3 B3'))
def music():
    b=Band('gu1',N);n,seq,ch=b.n,b.seq,b.ch
    def shanty(a,e,s=5.6,lead=('acc',),v=80,k=0,bar0=0,back=True,bk='pz',oct=0,vb=60):
        for bt,l,p in TUNE:
            f=a+(bt-bar0*3)*s
            if a<=f<e-1: [n(i,f,min(l*s*.92,e-f),up(p,k+oct),v-(8 if j else 0)) for j,i in enumerate(lead)]
        if back:
            for i in range(16):
                f=a+(i-bar0)*3*s;r,c=CHD[HAR[i]]
                if a<=f<e-1:
                    n('tu',f,s*1.2,up(r,k),vb+14);[f+u*s<e-1 and ch(bk,f+u*s,s*.7,' '.join(up(x,k) for x in c.split()),vb) for u in(1,2)]
    def hit(f,ps='G1 D2 G2 B2 F3',v=104,d=8): ch('bs',f,d,ps,v);n('bd',f,6,0,106);n('jc',f,18,0,66)
    # noon. everything is as it should be
    shanty(2,B-2,4.2,('acc','pic' if 0 else 'fl'),82);n('tri',DOWN,14,0,70);n('cel',DOWN,10,'G6',62)
    shanty(B+2,SHD,4.2,('cl',),70,0,8,vb=52);n('kal',NAP,8,'D6',52);n('kal',SPN,8,'G6',60)
    ch('tr',SHD,LAND-SHD,'F#3 G3 C4',62);hit(LAND,'G1 D2 G#2 D3',92,5);n('bn',TURN+3,5,'C#3',58)
    # who looks away first
    [n('clv',f,2,0,46) for f in range(D+6,E_,14)];n('cb',D,E_-D,'D2',44);n('pz',D3,4,'G#3',52);n('pz',D4,4,'A3',56)
    # one moment
    [n('bn',f,3,p,64) for f,p in((ST1,'D3'),(ST1+4,'D#3'),(ST2,'E3'),(ST2+4,'F3'))];seq('xy',FALL-3,1.1,'D6 B5 G5 E5 C5 A4 F4',58,1.1);n('pz',PUSH,4,'F#3',60);ch('tr',BEND,SITS-BEND,'C4 D#4 F#4',52);seq('cl',BEND+2,1.6,'D4 F4 G#4 B4 D5',56,1.6)
    n('tu',SITS+3,8,'G2',84);n('tu',SITS+3,8,'D2',70);n('oca',SITS+4,6,'G5',52);n('pz',UPP+5,5,'C#4',62);seq('oca',WIG,3,'D5 E5 D5',50,2.4)
    # off. on. off. on
    seq('tp',LFT,2.6,'D4 G4 B4 D5',70,2.4);[n('sn',LFT+i*2.6,2,0,50) for i in range(8)];n('tub',SET+2,10,'G4',54);seq('pz',WLK,2.,'G4 F#4 E4 D4 C4 B3',66,2.);n('tu',SAT+1,6,'G2',86);seq('tp',LF2,1.4,'E4 A4 C#5 E5',74,1.4);seq('pz',ST_2,1.4,'A4 G4 F#4 E4 D4',68,1.4);n('tu',SA2+1,6,'G2',90)
    n('clv',STAR+4,2,0,48);n('clv',STAR+10,2,0,46);n('pz',PLK,3,'D5',88);n('pzb',PLK,4,'D3',84);hit(OUCH,'A1 E2 A#2 E3',100,6);seq('xy',OUCH+4,1.2,'E6 C6 A5 F5 D5',52,1.2);seq('cl',LINE,2.2,'G4 A4 B4 D5',56,2.);n('oca',LINE+9,4,'G5',48)
    # as good as the real one
    RIFF=((0,'G3'),(2,'A#3'),(3,'B3'),(5,'D4'),(6,'F4'),(7,'E4'));s=2.7
    def sneak(a,e,k):
        i=0
        while a+i*8*s<e: [a+(i*8+u)*s<e-1 and n('pz',a+(i*8+u)*s,3,up(p,k),72) for u,p in RIFF];[a+(i*8+u)*s<e-1 and n('ub',a+(i*8+u)*s,4,up(p,k),82) for u,p in((0,'G1'),(4,'D2'))];[a+(i*8+u)*s<e-1 and n('jh',a+(i*8+u)*s,1.5,0,38) for u in(2,3,6,7)];i%2==1 and a+i*8*s+2<e and n('vib',a+i*8*s,12,up('D4',k),44);i+=1
    sneak(G,SW1,0);n('whs',SW1,4,'G5',58);n('whs',SW1+5,4,'D6',62);sneak(SIP,TK1-2,0);[n('xy',f,2,'C6',80) for f in(TK1,TK2)];n('xy',TK2+5,2,'F#5',56)
    sneak(G2,BNK2-1,2);sneak(G3,BNK3-1,4)
    for i,f in enumerate((BNK1,BNK2,BNK3)): n('tim',f,8,('G2','A2','B2')[i],94);n('wb',f,3,0,88);n('tu',f,5,('G2','A2','B2')[i],88);seq('xy',f+3,1.2,' '.join(up(x,2*i) for x in 'G5 D5 B4 G4'.split()),50,1.2)
    [n('sax',DAZE+i*4.5,4,p,56-i*4) for i,p in enumerate(('A#4','A4','G#4'))]
    # a colleague. (a tango, because of the cloth)
    TB=(('G2','G3 A#3 D4'),('G2','G3 A#3 D4'),('D2','F#3 A3 C4'),('G2','G3 A#3 D4'));u=2.75
    for i in range(12):
        f=H_+i*4*u
        if f>=HOP-2: break
        r,c=TB[(i//2)%4];n('ub',f,u*.9,r,88);[f+q*u<HOP-1 and ch('acc',f+q*u,u*.6,c,62) for q in(0,1.5,2,3)];n('clp' if 0 else 'jk',f,2,0,70);[n('cng' if 0 else 'caj',f+q*u,2,0,60) for q in(1.5,2,3)]
    [n('vn',H_+f*u,d*u*.9,p,78) for f,d,p in((0,3,'D5'),(3,1,'C#5'),(4,2,'D5'),(6,1,'A#4'),(7,1,'G4'),(8,3,'A4'),(11,1,'A#4'),(12,2,'C5'),(14,2,'F#4'),(16,4,'G4')) if H_+f*u<PTME-1]
    n('oca',PTME+2,4,'D5',50);n('oca',PTEG+2,4,'F#5',50);seq('oca',GUP,2.4,'G5 A5 A#5',52,2.2);seq('whs',HOP,1.1,'G4 B4 D5 F5 G5 B5',56,1.1);n('tu',HOP+9,6,'G2',90);n('jc',HOP+9,14,0,60);seq('sax',TRI,2.6,'D4 G4 A#4',66,2.4);ch('tr',SNK,I_-SNK,'F#4 G4',44)
    # whoever sits must eat
    ch('tr',FISH,STUF-FISH,'C4 D#4 F#4 A4',58);n('cb',FISH,STUF-FISH,'D2',60);hit(STUF,'G#1 D2 G#2 D3',98,6);n('tu',SWA+1,4,'E2',80);n('tu',SWA+6,8,'D#2',74);n('pz',DRP+6,4,'A5',60);ch('sl',RAIN,J-RAIN,'E3 G3 B3',42);seq('cl',RAIN+3,4.5,'B4 G4 E4',58,4.4)
    # the rain stops, the day too
    shanty(J+2,K-2,8.4,('hca' if 0 else 'acc',),62,0,0,True,'hp',0,48);ch('sl',J,K-J,'G3 D4 B4',46);n('cel',LEAN+14,16,'G6',52)
    # nobody would know
    n('cb',K,TAKE-K,'E2',46);n('pzb',RMB,5,'E2',66);ch('sl',TAKE,LKG-TAKE,'E3 B3 G4',44);seq('hp',TAKE,4.,'E4 G4 B4 E5 G5 B5',52,6.);ch('tr',SPU+2,LKG-SPU,'D#5 E5',46);n('pz',LKG,4,'B3',50)
    ch('ch',MOON,TEAR-MOON,'G4 B4 D5 A5',58);shanty(MOON+2,TEAR,4.6,('cel','kal'),66,0,0,False,oct=12);seq('hp',MOON,1.4,'G4 B4 D5 G5 B5 D6',50,4.)
    [n('vn',TEAR+f,d,p,70) for f,d,p in((0,9,'D5'),(9,5,'B4'),(14,12,'G4'),(28,5,'A4'),(33,5,'B4'),(38,14,'D5'))];ch('sl',TEAR,L-TEAR,'C3 G3 E4',46);n('oca',CAPF+8,6,'G5',54);ch('sl',TUCK,L-TUCK,'G2 D3 B3',48);n('cel',TUCK+8,14,'G6',56)
    # tick
    seq('fl',L+1,2.,'G5 B5 D6 B5',50,2.);n('xy',TIC1,2,'E6',60);n('xy',TIC2,2,'E6',68);n('xy',TIC2+2.5,2,'G6',68);n('pz',WAKE,4,'D5',58);seq('pz',WAKE+4,2.6,'G4 A4 B4',58,2.4)
    [n('tim',a,b_-a,'G2',v) for a,b_,v in((M,CR2,46),(CR2,CR3,58),(CR3,BRK,72))];ch('tr',M,CR2-M,'B3 D4',50);ch('tr',CR2,CR3-CR2,'C4 E4 G4',62);ch('tr',CR3,BRK-CR3,'D4 F#4 C5',76)
    hit(BRK,'G2 D3 G3 B3 D4',104,9);seq('hp',BRK,.8,'G4 A4 B4 C5 D5 E5 F#5 G5 A5 B5 D6 G6',70,5.);ch('ch',BRK,HMM-BRK-2,'G4 B4 D5 G5',74);ch('sl',BRK,HMM-BRK-2,'G3 D4 B4 G5',74);[n('tp',BRK+f,d,p,72) for f,d,p in((0,4,'D5'),(4,4,'G5'),(8,14,'B5'))]
    seq('bn',HMM,4,'B2 A2',60,3.6)
    # well
    n('cb',GNN,OPN-GNN,'G#1',50);n('tim',OPN,4,'D2',60);n('tu',LMP+3,12,'D2',70);n('tu',LMP+8,8,'C#2',66);n('xy',GLP+9,2,'D5',54)
    # every egg needs somebody
    [n('xy',TWI+i*2,1.5,('C6','C#6')[i%2],42) for i in range(5)];n('cb',O,STEP-O,'D2',40);seq('oca',STEP,2.4,'D5 G5 B5',54,2.2);n('tu',NEST+3,6,'G2',80);n('oca',NEST+5,5,'G5',50)
    n('pz',PL2,3,'D5',88);n('pzb',PL2,4,'D3',84);hit(OW2,'A1 E2 A#2 E3',100,5)
    # and so on
    s_=3.4;[n('acc',OW2+11+f*s_,d*s_*.9,p,84) for f,d,p in((0,1,'D5'),(1,1,'C5'),(2,1,'B4'),(3,2,'A4'),(5,1,'F#4'),(6,3,'G4'))];[n('tu',OW2+11+f*s_,s_,p,80) for f,p in((0,'G2'),(3,'D2'),(6,'G2'))];[ch('pz',OW2+11+f*s_,s_*.7,c,62) for f,c in((1,'G3 B3 D4'),(2,'G3 B3 D4'),(4,'F#3 A3 C4'),(5,'F#3 A3 C4'))]
    ch('pz',DK-3,6,'G2 D3 G3 B3 G4',84);n('tu',DK-3,6,'G1',84);n('oca',DK+4,4,'G5',46)
    b.save()
def mix():
    k=Kit('gu1',N);P=k.P
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L_=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L_,fi=(fi if f==a else .3),fo=(fo if f+L_>=b else .5));f+=seg
    gul=lambda f,g=-20,r=1.,pan=.4,i=1,cut=20:P(f,OG+'seagull-%d'%i,g,r,pan,cut=cut)
    # the sea is always there; louder when nobody has anything to say
    for a,b,g in((A,D,-27),(D,E_,-22),(E_,I_,-29),(I_,RAIN,-29),(RAIN,J,-24),(J,K,-26),(K,L,-27),(L,GNN,-29),(GNN,O,-22),(O,DK,-24)): bed(OG+'ocean_wave-1',a,b,g,1.,.15,.15,64)
    bed(OG+'wind-1',D,E_,-27,.9,.1,.1);bed(OG+'wind-1',GNN,STEP,-27,.9,.2,.2);bed(OG+'wind-1',K,L,-32,.7,.2,.2)
    gul(4,-24,1.,-.5,2);gul(44,-26,1.05,.6,3);gul(104,-28,.95,.7,4);gul(J+16,-28,.8,.6,2,30);gul(L+2,-25,1.,.5,1,20)
    # noon
    P(6,'creak_1',-26,1.2,-.6,cut=8);[k.foot(f,-3,-.4+.02*i) for i,f in enumerate(range(OUTD+3,DOWN-6,6))];P(DOWN-6,RP+'cloth2',-22,1.1,-.1,cut=5);P(DOWN-1,IM+'impactGlass_light_001',-15,1.1,0,cut=8);P(DOWN-1,IM+'impactWood_light_001',-14,1.,0);P(DOWN-3,RP+'creak1',-22,1.2,-.1,cut=8)
    P(NAP-4,RP+'cloth2',-17,1.4,-.1,cut=6);[P(f,OG+'shaker-1' if 0 else 'crunch_0%d'%(1+i%6),-25,2.2,0,cut=2) for i,f in enumerate(range(SALT,SPN-2,3))];P(SPN,OG+'whoosh-3',-18,1.7,0);P(SPN+3,OG+'ding-2',-24,1.9,.1,cut=8)
    [P(f,OG+'wing_flap-1',g,.9,.3,cut=6) for f,g in((SHD-2,-20),(SHD+2,-16),(SHD+6,-13))];P(LAND,IM+'impactWood_medium_001',-9,.9,.2);P(LAND,OG+'wing_flap-2',-12,.8,.2,cut=8);P(LAND+1,IM+'impactGlass_light_000',-18,1.3,.1,cut=5);P(TURN,'squeak_2',-24,1.3,-.1,cut=3)
    # who looks away first
    P(D+4,RP+'creak2',-26,.9,-.3,cut=12);[P(f+1,'pop_1',-26,1.7,.0,cut=2) for f in(D2+6,D4+8)];P(D3+3,'pop_2',-25,2.2,0,cut=3);P(D4+2,RP+'creak1',-27,.7,.2,cut=10)
    P(HUG,RP+'cloth2',-16,1.2,0,cut=5);P(HUG+1,IM+'impactGlass_light_002',-20,1.2,0,cut=4);tip=lambda f,g=-20:P(f,IM+'impactWood_light_00%d'%(f%5),g,2.1,.15,cut=3)
    [tip(f) for f in(ST1,ST1+3,ST2,ST2+3)];P(PUSH,OG+'plastic-1',-14,1.4,.1,cut=5);P(FALL+4,IM+'impactGlass_light_003',-10,1.1,-.1);P(FALL+5,'crunch_02',-18,1.8,-.1,cut=6);P(BEND,RP+'cloth2',-19,.9,-.2,cut=7);P(BEND+3,'creak_1',-24,.8,-.2,cut=8)
    [tip(f,-22) for f in(BEND+2,BEND+5)];P(SITS+1,'squeak_toy_01',-20,.6,.05,cut=6);P(SITS+2,RP+'cloth2',-14,.7,.05,cut=7);P(UPP,RP+'cloth2',-18,1.2,-.1,cut=5);P(UPP+1,'crunch_01',-24,2.2,-.2,cut=3);[P(WIG+i*3,OG+'leaves-%d'%(1+i),-20,1.5,.1,cut=4) for i in range(4)]
    # off. on
    P(LFT-1,'squeak_toy_02',-17,.7,.05,cut=7);P(LFT,OG+'wing_flap-1',-17,1.2,.1,cut=5);P(SET+2,IM+'impactWood_light_002',-14,1.2,.2);[tip(f,-19) for f in range(WLK,SAT-3,3)];P(SAT,RP+'cloth2',-13,.7,.05,cut=7);P(SAT,'squeak_toy_01',-19,.6,.05,cut=6)
    P(LF2-1,'squeak_toy_02',-16,.8,.05,cut=5);P(LF2,OG+'whoosh-3',-19,1.5,.1);P(ST_2+1,IM+'impactWood_light_003',-13,1.2,.2);[tip(f,-18) for f in(ST_2+3,ST_2+5,ST_2+7)];P(SA2,RP+'cloth2',-12,.75,.05,cut=7);P(SA2,'squeak_toy_01',-18,.65,.05,cut=6)
    P(PLK-3,OG+'whoosh-3',-16,1.8,0);P(PLK,'suck_pop_01',-6,1.4,-.05);P(PLK,OG+'cloth_rip-1' if 0 else 'pop_1',-9,.8,-.05,cut=4);P(OUCH,IM+'impactPunch_medium_001',-10,1.1,0);P(OUCH+1,FS+'gasp-1',-13,1.,-.05,cut=8);[P(LINE+i*3,OG+'leaves-%d'%(1+i%5),-16,1.3,.05,cut=4) for i in range(5)]
    # as good as the real one
    [P(G+i*4,RP+'cloth2',-25,1.8,-.3,cut=3) for i in range(4)];P(SW1,'squeak_toy_02',-19,.8,.05,cut=5);P(SW1+6,OG+'whoosh-5',-15,1.4,0);P(SIP,RP+'cloth2',-15,.8,.05,cut=6);[(P(f,IM+'impactMining_00%d'%(i),-13,1.7,.05,cut=5),P(f,IM+'impactGlass_light_004',-20,1.6,.05,cut=3)) for i,f in enumerate((TK1,TK2))]
    P(BNK1-4,OG+'whoosh-3',-14,1.2,0);P(BNK1,IM+'impactMining_002',-8,.9,-.1);P(BNK1,IM+'impactPunch_medium_002',-11,1.1,-.1);P(BNK1,'boing_ruler_01',-20,1.2,-.1,cut=10)
    for i,(a,f) in enumerate(((G2,BNK2),(G3,BNK3))): P(a+4,IM+('impactSoft_medium_001','impactMetal_light_001')[i],-14,1.5,.05,cut=5);P(a+10,IM+('impactSoft_medium_002','impactMetal_light_002')[i],-14,1.5,.05,cut=5);P(f-4,OG+'whoosh-3',-14,1.3,0);P(f,IM+('impactPunch_medium_003','impactMetal_medium_001')[i],-8,1.,-.1);P(f,'boing_ruler_02',-20,1.3+.1*i,-.1,cut=10)
    P(DAZE,'creak_1',-20,1.,-.1,cut=12)
    # a colleague
    [k.foot(f,-3,-.3) for f in range(H_+2,H_+18,5)];P(H_,RP+'cloth2',-16,.8,-.3,cut=8);[P(FLAP+i*4,RP+'cloth2',-12,.8,-.2,cut=5) for i in range(3)];P(FLAP+2,'horn_toy_01',-20,1.6,-.2,cut=6);P(PTME,RP+'cloth2',-19,1.5,-.2,cut=4);P(PTEG,OG+'whoosh-3',-20,1.8,0,cut=5)
    [tip(f,-19) for f in range(GUP+2,ASIDE+12,3)];P(GUP,'squeak_toy_03',-22,.7,.05,cut=5);P(HOP,'boing_2',-14,1.,-.1,cut=9);P(HOP+1,RP+'cloth2',-13,.6,-.1,cut=7);P(HOP+9,IM+'impactWood_heavy_001',-7,.9,0);P(HOP+9,RP+'creak3',-13,.9,0,cut=12);P(HOP+10,IM+'impactGlass_light_001',-19,1.2,0,cut=4);P(SNK,RP+'cloth2',-21,1.3,.1,cut=5);P(SNK+3,OG+'ding-2',-24,1.9,.1,cut=8)
    # whoever sits must eat
    [tip(f,-19) for f in range(FISH-6,FISH+8,3)];P(FISH+1,OG+'splash-4',-20,1.6,.3,cut=6);P(STUF,'suck_pop_01',-7,.8,0);P(STUF,OG+'slap-1',-10,1.3,0,cut=5);[P(STUF+4+i*3,'squeak_toy_0%d'%(4+i),-26,.8,0,cut=3) for i in range(3)];P(SWA,'gulp_2',-6,.8,0);P(SWA+9,OG+'breath-1',-20,.8,0,cut=8);P(DRP+5,'pop_2',-14,1.7,0,cut=4);P(DRP+5,OG+'splash-5',-24,2.,0,cut=4)
    bed(OG+'rain-1',RAIN,J,-10,1.,.3,.4);P(RAIN+3,OG+'thunder-1',-19,.8,.3,cut=26);P(RAIN+5,RP+'cloth2',-19,.8,.1,cut=6)
    P(J,OG+'rain-2',-30,1.,0,cut=16);P(LEAN+3,'creak_1',-25,.8,.1,cut=10);P(LEAN+12,OG+'breath-2',-23,1.4,.1,cut=8)
    # night
    snore=lambda f,g=-25:(P(f,OG+'breath-1',g,1.5,.2,cut=8),P(f+10,OG+'breath-2',g-2,1.7,.2,cut=7));[snore(f) for f in(K+2,K+34,TEAR+16,TUCK+4)];P(RMB,'rumble_2',-15,1.2,0,cut=12);P(TAKE+1,RP+'cloth2',-20,1.2,-.1,cut=6);P(SPU+2,OG+'ding-2',-25,1.9,.1,cut=7);P(LKG,'squeak_1',-27,1.4,0,cut=3)
    P(MOON,OG+'magic-2',-20,1.2,.1,cut=22);P(MOON+12,OG+'bird-2',-22,1.6,.1,cut=8);P(MOON+20,OG+'bird-3',-22,1.7,.1,cut=8);P(TEAR+4,FS+'gasp-2',-24,.9,0,cut=7);P(TEAR+10,IM+'impactGlass_light_001',-26,1.5,.1,cut=5);P(CAPF,OG+'whoosh-3',-20,1.6,0);P(CAPF+8,'pop_1',-14,1.2,-.05,cut=4);P(TUCK,RP+'cloth2',-19,.9,-.1,cut=9)
    # tick
    P(TIC1,IM+'impactMining_000',-13,2.,0,cut=4);P(TIC2,IM+'impactMining_001',-11,2.,0,cut=4);P(TIC2+2,IM+'impactMining_002',-12,2.2,0,cut=4);P(WAKE,RP+'cloth2',-17,1.2,0,cut=5)
    [(P(f,IM+'impactMining_00%d'%i,g,1.6,0,cut=7),P(f,'crunch_0%d'%(i+1),g-3,1.4,0,cut=6)) for i,(f,g) in enumerate(((CR1,-11),(CR2,-9),(CR3,-6)))];P(BRK,IM+'impactGlass_medium_001',-9,1.3,0);P(BRK,'pop_balloon_01',-13,1.2,0);[P(BRK+9+i*2,IM+'impactGlass_light_00%d'%(i%5),-20,1.7,-.2+.1*i,cut=4) for i in range(5)];P(LOVE,OG+'breath-1',-19,1.2,-.2,cut=10);P(BRK+2,OG+'magic-3',-17,1.2,0,cut=22)
    # well
    P(OPN-4,'creak_1',-22,1.4,.1,cut=5);P(GLP,'suck_pop_01',-4,.9,.05);P(GLP+2,'gulp_2',-3,.7,.05);P(LMP+6,'gulp_4',-6,.6,.1);P(GLP+9,IM+'impactGlass_light_002',-13,1.2,0,cut=6);P(GLP+11,IM+'impactGlass_light_003',-18,1.3,0,cut=4);P(STR-3,'burp_01' if 0 else FS+'duck-1',-30,.7,.1,cut=5)
    [P(TWI+i*2,'squeak_1',-28,2.,0,cut=2) for i in range(5)];P(LKC,OG+'breath-1',-14,.7,0,cut=12);P(STEP,OG+'wing_flap-1',-13,1.,.2,cut=6);P(STEP+4,OG+'wing_flap-2',-14,1.,.1,cut=6);P(STEP+10,IM+'footstep_carpet_001',-10,1.4,0);P(NEST+2,RP+'cloth2',-13,.8,0,cut=7);P(NEST+1,'squeak_toy_01',-18,.6,0,cut=6);[P(NEST+5+i*3,OG+'leaves-%d'%(1+i),-21,1.5,0,cut=4) for i in range(3)]
    P(PL2-3,OG+'whoosh-3',-16,1.8,0);P(PL2,'suck_pop_01',-6,1.4,0);P(PL2,'pop_1',-9,.8,0,cut=4);P(OW2,IM+'impactPunch_medium_001',-10,1.1,0);P(OW2+1,FS+'gasp-1',-13,1.,0,cut=8);P(OW2+10,OG+'leaves-2',-19,1.3,0,cut=5);gul(DK-7,-9,1.,0.,1,16)
    c=[A,B,SHD,D,E_,F_,STAR,PLK,GN,G2,H_,GUP,I_,RAIN,J,K,MOON,TEAR,L,M,BRK,HMM,GNN,O,STEP,PL2,END]
    nm='noon spoon shad stare moment off star pluck decoy decoy2 tango hop fish rain eve night moon tear tick crack love hmm well twitch nest end'.split();lv=[-20,-22,-22,-34,-24,-21,-34,-21,-22,-21,-20,-23,-22,-25,-22,-26,-22,-22,-26,-21,-18,-26,-29,-32,-24,-20]
    assert len(nm)==len(lv)==len(c)-1,(len(nm),len(lv),len(c));k.fx*=1.9;k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.6)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
