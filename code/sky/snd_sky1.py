"""snd_sky1.py: First Wind. Nine quick beats to the bar, 2+2+2+3, as they dance it round that sea. Two notes belong to him. python3 snd_sky1.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/sky']
from snd_kit import *
from sky1 import *
N=END;FS='freesound/';IF='interface-sounds/'
TH=('A4 r C#5 r E5 r F5 E5 D5 E5 r D5 r C#5 r D5 C#5 A#4 A4 r C#5 r E5 r G5 F5 E5 F5 E5 D5 C#5 A#4 C#5 A4 r r').split()
TD=('A4 r D5 r F#5 r G5 F#5 E5 F#5 r E5 r D5 r E5 D5 B4 A4 r D5 r F#5 r A5 G5 F#5 G5 F#5 E5 C#5 A4 C#5 D5 r r').split()
CM=(('A2','C#4 E4 A4'),('D3','D4 F4 A4'),('A2','C#4 E4 G4'),('A#2','D4 F4 A#4'));CD=(('D3','D4 F#4 A4'),('G2','D4 G4 B4'),('D3','D4 F#4 A4'),('A2','C#4 E4 G4'))
def _tr(p,k):
    NN='C C# D D# E F F# G G# A A# B'.split();m=NN.index(p[:-1])+12*int(p[-1])+int(k);return NN[m%12]+str(m//12)
def music():
    b=Band('sky1',N);n,seq,ch=b.n,b.seq,b.ch
    def tune(i,T,f,s,v,e,k=.9,st=0,up=0):
        j=0
        while f+j*s<e:
            p=T[(j+st)%36]
            if p!='r': n(i,f+j*s,min(s*k*(2 if T[(j+st+1)%36]=='r' else 1),e-f-j*s),_tr(p,up) if up else p,v+(8 if j%9==0 else 0))
            j+=1
        return (j+st)%36
    def dance(f,s,e,v=1.,C=CM,st=0,big=False):
        j=0
        while f+j*s<e:
            t=f+j*s;q=j+st;r=q%9;c=C[(q//9)%4]
            if r in(0,4): n('ub',t,s*1.8,c[0],82*v);n('jk',t,2.4,0,(70 if big else 46)*v)
            if r in(2,6,8): ch('gt',t,s*.9,c[1],54*v);n('clp' if big else 'clv',t,1.4,0,(36 if big else 30)*v)
            if r==6: n('ub',t,s*1.8,_tr(c[0],7),70*v);big and n('js',t,2,1,66*v)
            if r==2 and big: n('js',t,2,1,52*v)
            n('shk',t,1.2,j%2,(34 if r in(0,2,4,6) else 20)*v);big and n('jh',t,1.2,j%3,30*v);j+=1
        return (j+st)%36
    him=lambda f,v=60,i='kal',s=5: (n(i,f,14,'A4',v),n(i,f+s,20,'D5',v+4))
    # one bun
    ch('gt',1,10,'D3 A3 F#4',50);seq('pz',HOOKB,4,'D4 A4',56,4.);n('tri',HOOKB+1,10,0,44);n('cui',PULL,4,1,40);seq('hp',PULL+5,1.2,'D4 F#4 A4 D5 F#5 A5 D6',52,10.);ch('st',WID,TOPB-WID+10,'D3 A3 F#4',46);n('cel',TOPB,16,'D6',56);seq('gt',TOPB+6,6,'D3 A3 D4 F#4 A3',46,8.)
    for f,c in((PAN1,'A2 E3 A3 C#4 E4'),(PAN2,'D3 A3 D4 F4'),(PAN3,'A2 E3 A3 C#4 G4')): ch('gt',f,8,c,88);n('clp',f,2,0,60);n('jk',f,3,0,70)
    seq('cl',PAN1+6,2.5,'E5 F5 E5',60,2.2);seq('vc' if 0 else 'cb',PAN2+6,4,'D3 F3',54,4.);seq('bn',SOCKUP,3,'A3 C#4 E4',64,3.);seq('bn',SOCKD+3,5,'D#4 D4 C#4',60,5.)
    # still
    ch('sl',HANG,PEGD-HANG+6,'D3 A3',30);n('pz',PEGD,4,'A3',44);n('pz',PEGD+14,5,'F3',40);n('pz',TW1,2,'E5',46);n('pz',TW2,2,'F5',52);n('pz',TW2+4,2,'E5',52);n('scr',TW2+1,8,0,50)
    n('bd',WIND,8,0,96);ch('st',WIND,10,'A3 E4 A4 C#5',80);seq('hp',WIND,1.,'A3 C#4 E4 A4 C#5 E5 A5 C#6 E6',66,12.);seq('st',WIND+10,2.4,'E5 F5 E5 D5 C#5',62,2.4)
    # paper, line, wind
    S=2.8;q=dance(DUD,S,DTUG-1,.9);tune('cl',TH,DUD,S,72,DTUG-1);[n('wb',DTUG+i*2,1.4,i%3,70) for i in range(3)];ch('st',DTUG+5,14,'A3 E4 A4 C#5',74);n('jc',DTUG+5,16,0,52);q=dance(DTUG+6,S,TEJ-1,1.,st=0,big=True);tune('cl',TH,DTUG+6,S,86,TEJ-1);tune('fl',TH,DTUG+6,S,60,TEJ-1,up=12)
    ch('tr',TEJ,TTUG-TEJ,'D4 A4',34);n('pz',TTH,3,'D4',60);[n('wb',TTUG+i*2,1.4,i%3,74) for i in range(3)];ch('hn',TTUG+5,16,'D3 A3 D4 F4',78);n('tim',TTUG+5,14,'D3',84);seq('hn',TTUG+8,4,'A4 F4 D4',74,4.);ch('st',AWE,16,'D4 F#4 A4 D5',48);seq('hp',AWE,1.6,'D5 F#5 A5 D6',44,10.);seq('pz',POCK,3,'F4 E4 D4 C#4',54,2.4);n('bn',POCK+12,5,'A2',50)
    # a man and his tea
    T=5.;seq('tu',PAP,T,'D2 r A2 r D2 r A2 r',58,3.);seq('cl',PAP+2,T,'A4 G4 F#4 r A4 r',44,3.6);[n('shk',f+2,3,0,56) for f in(SH1,SH2,SH3)];seq('mar',DROPB+8,1.6,'A4 C#5 E5 A5 E5 C#5',54,1.6);n('bd',STAMP,5,0,80);n('pzb',STAMP,5,'A2',76);seq('pz',GRIN-2,2.6,'A4 C#5 E5 A5',62,2.4)
    for i,(f,p) in enumerate(((FOLD,'A3 E4 A4'),(FO2,'A#3 F4 A#4'),(FO3,'C#4 G4 C#5'),(FO4,'E4 A4 E5'))): ch('pz',f+1,4,p,66);seq('mar',f+3,1.4,p,52,1.4);n('clv',f+6,1.4,0,46)
    [n('sn',LCH+i*1.4,1.2,1,20+i*4) for i in range(8)];n('pz',LTOSS,4,'E5',64);seq('hp',LTOSS,1.,'E4 A4 C#5 E5 A5',50,8.);[n('wb',BORN+i*2,1.4,i%3,74) for i in range(3)];ch('st',BORN+4,12,'A3 E4 C#5 E5',70);n('pz',BORN+7,3,'E5',62);n('pz',BORN+11,3,'F5',62);n('cel',EYEO,8,'A5',50);him(FINDS,70);ch('tr',FINDS+2,GCU-FINDS,'F#4 A4',30)
    him(GCU+3,62,'cel',6);ch('st',GCU+4,BACK-GCU-6,'D3 A3 F#4',46);seq('gt',BACK,6,'D3 A3 F#4 A3 G2 B3 D4 B3 D3 A3 F#4 A3',40,6.)
    n('cl',TIL1,4,'E4',62);n('bn',TIL1+5,5,'E3',66);n('cl',TIL2,4,'B4',62);n('bn',TIL2+5,5,'B3',66);seq('cl',SCRA,2,'A4 B4 A4',58,2.);seq('bn',SCRA+6,2,'A3 B3 A3',64,2.);n('pz',TIL2+14,4,'D3',50)
    # backwards
    seq('tu',BUMP,4,'A2 E2 A2 E2',62,3.);tune('cl',TH,BUMP,2.,60,BONG-1);n('tub',BONG,20,'A3',96);n('bd',BONG,8,0,90);seq('st',BONG+5,1.6,'A5 G5 F5 E5 D5 C#5 A#4 A4 G4 F4 E4 D4 C#4',52,1.6);n('pzb',PLUG,6,'A2',84);n('bd',PLUG,6,0,70)
    ch('tr',SWELL,CORK-SWELL,'C#4 E4 A#4',46);[n('tim',SWELL+i*3.2-.03*i*i,2.6,'A2',30+i*6) for i in range(8)];seq('st',SWELL+4,2.4,'A3 A#3 B3 C4 C#4 D4 D#4 E4',44,2.4,3)
    n('bd',CORK,12,0,120);n('jc',CORK,26,0,84);ch('bs',CORK,8,'A3 C#4 E4 A4',96);seq('hp',CORK,1.,'A3 C#4 E4 A4 C#5 E5 A5 C#6 E6 A6',70,14.);tune('st',TD,CORK+4,2.4,76,SKYF);tune('fl',TD,CORK+4,2.4,64,SKYF,up=12)
    # the red one makes an end of the green one
    ch('eg',SKYF,CHRG-SKYF,'A2 E3',56);dance(CHRG-2,2.4,TK1,1.,big=True);seq('hn',CHRG,3.,'D4 F4 A4 D5',84,3.);n('sn',TK1-2,1.5,1,40);seq('fl',TK1+7,5,'E5 C#5 A4',34,5.);seq('cl',DUDA2,2,'F5 D#5',58,2.);seq('cl',DUDA2+9,2.6,'A4 C#5 E5 A5',58,2.4)
    seq('tu',GOAT,7,'A2 r E2 r',52,4.);seq('pz',GLAND+8,7,'A3 E3',44,3.);n('pzb',GEAT,4,'A2',70);seq('tu',GEAT+6,3.5,'E2 A2',56,3.)
    # behind you
    n('cb',TEJ2,10,'D2',62);n('pz',TEJ2+4,3,'A3',56);f=float(BEH);i=0
    while f<DUCK-2: n('tim',f,3,'D3' if i%2==0 else 'A2',34+i*2.6);n('cb',f,3,'D2' if i%2==0 else 'D#2',40+i*2);f+=max(2.2,8.5-i*.55);i+=1
    ch('tr',TURN,DUCK-TURN,'D4 D#4 A4',30);seq('oca',BEH+2,5,'A4 D5 A4 D5',46,4.);seq('oca',WAVE+4,3,'D5 A5 D5 A5 D5 A5 D5',52,2.6);ch('bs',DUCK,5,'D3 G#3 D4 G#4',96);n('jc',PASS-1,16,0,70);seq('st',PASS,1.2,'D6 C6 A5 G#5 F5 D5 C5 A4 G#4 F4',60,1.2)
    # oh
    n('pz',REAL+6,4,'E4',40);n('pz',REAL+14,4,'F4',42);n('cl',RL,6,'A4',56);n('bn',RL+5,6,'A3',62);n('cl',RR,6,'D5',58);n('bn',RR+5,6,'D4',64);him(GRN,72,'gt',4);ch('gt',GRN+8,5,'D3 A3 F#4 A4 D5',76);[n('sn',GRN+9+i,1.,1,30+i*8) for i in range(7)]
    # nine quick beats
    S=2.9;q=dance(SPL,S,HIT2-1,1.12,big=True);k=tune('cl',TH,SPL,S,96,HIT2-1);tune('acc',TH,SPL,S,70,HIT2-1,up=-12);tune('st',TH,SPL,S,58,HIT2-1);seq('hp',HIT1-6,1.,'A4 C#5 E5 A5 C#6 E6',60,8.)
    def hit(f,c): ch('bs',f,5,c,108);n('bd',f,8,0,116);n('jc',f,14,0,72);ch('gt',f,5,c,90)
    hit(HIT2,'A3 E4 A4 C#5');q=dance(HIT2+4,S,HIT3-1,1.12,big=True,st=18);tune('cl',TH,HIT2+4,S,96,HIT3-1,st=18);tune('acc',TH,HIT2+4,S,70,HIT3-1,st=18,up=-12);tune('fl',TH,HIT2+4,S,62,HIT3-1,st=18,up=12)
    hit(HIT3,'A#3 F4 A#4 D5');dance(HIT3+4,S,MV4-1,1.1,big=True,st=27);tune('cl',TH,HIT3+4,S,94,MV4-1,st=27);f=float(MV4);i=0;L='A4 A#4 C#5 D5 E5 F5 G5 A5'.split()
    while f<TIED-1: p=_tr(L[i%8],0 if i<8 else (2 if i<16 else 5));n('cl',f,1.4,p,86);n('st',f,1.4,p,64);n('acc',f,1.4,_tr(p,-12),60);i%2==0 and (n('jk',f,1.6,0,70),n('ub',f,1.6,'A2',76));n('jh',f,1.,i%3,36);n('shk',f,1.,0,34);f+=1.7-.018*i;i+=1
    hit(TIED,'A3 E4 A4 C#5');ch('bs',TADA+4,14,'D4 F#4 A4 D5',104);ch('st',TADA+4,18,'D4 A4 D5 F#5',88);n('bd',TADA+4,8,0,110);n('jc',TADA+4,24,0,76);n('ub',TADA+4,10,'D3',90);seq('hp',TADA+4,1.,'D4 F#4 A4 D5 F#5 A5 D6 F#6',62,12.)
    # a basket
    n('bn',WORRY+4,8,'D#4',50);n('pz',WORRY+10,3,'A3',50);n('pz',WORRY+13.5,3,'A3',52);seq('tu',PAPA2-2,8,'D2 A1 D2',56,5.);n('cl',SEEP,6,'E5',44);n('cl',SEEP+9,6,'D5',42);n('cl',SEEP+18,8,'C#5',40);ch('gt',TAKEB+2,14,'D3 A3 F4',44);n('vn',TAKEB+10,COPY-TAKEB-6,'A5',30);n('bn',COPY+5,8,'A3',44);[n('clv',FREE+i*1.3,1.,0,40+i*5) for i in range(5)]
    n('tr',CROSS,TK2-CROSS-1,'E5',22);n('tr',CROSS+12,TK2-CROSS-13,'F5',24);n('tr',CROSS+24,TK2-CROSS-25,'G#5',26)
    n('kal',GONE+8,20,'D5',42);n('kal',FALLS,20,'A4',38);n('kal',FALLS+12,24,'F4',34);seq('vn',LOOKUP+2,7,'A4 G4 F4',34,8.)
    # stairs. a goat
    s=2.4;j=0
    while STAIRS+j*s<GRAB: t=STAIRS+j*s;n('eg',t,2,('A2','E3','A3','E3','G3','E3')[j%6],66);j%2==0 and n('jk',t,2,0,60);n('jh',t,1,j%3,34);j+=1
    n('pzb',GRAB,5,'E2',80);seq('oca',STARE,4,'A4 D5 A4 D5 A4',54,3.4);n('gt',STARE+20,8,'E2',66);ch('tr',RIP-8,8,'E4 F4',40);n('bd',RIP,6,0,86);n('slp',RIP,3,0,60);seq('tu',GOES-4,5,'E2 A1 E2 A1',54,3.4);seq('bn',RIP+8,6,'C#4 A#3 A3',50,6.)
    # no wind, no beast
    seq('gt',EVE_,5,'D3 A3 D4 F4 A3 D4',44,9.);seq('fl',CALM,6,'A4 G4 F4',36,7.);n('pz',TCATCH+11,4,'D5',56);seq('gt',TCATCH+14,4,'D3 A3 D4',44,5.);seq('hp',BDOWN-3,2.,'A5 F#5 D5 A4 F#4 D4',44,8.);seq('cb',BDOWN+6,4,'D3 F#3',46,4.)
    n('pz',SIT,4,'D4',40);n('pz',TOSS2,4,'A4',48);seq('pz',TOSS2+5,3,'E4 C#4',44,2.4);n('wb',ONHEAD,3,1,64);n('bn',ONHEAD+6,6,'D3',46)
    him(BLOW1+2,74,'kal',5);ch('st',BLOW1+4,OFF1-BLOW1-5,'D4 F#4 A4 D5',58);seq('hp',BLOW1,1.2,'D4 F#4 A4 D5 F#5 A5',50,10.);n('pz',OFF1,3,'D3',50);him(BLOW2+1,62,'kal',4);n('pz',OFF2,3,'D3',44);n('cb',OFF2+4,10,'D2',36);n('tri',PUFF+1,8,0,46);seq('pz',PUFF+5,3,'A3 B3 C#4',50,2.4);him(IDEA,74,'gt',3);ch('gt',IDEA+7,5,'D3 A3 D4 F#4',72)
    [n('sn',HEAVE+i*1.4,1.2,1,18+i*4) for i in range(10)];n('pz',DUMP-6,4,'A3',62);n('jc',DUMP,14,0,46);seq('st',DUMP+4,2.4,'A4 B4 C#5 D5 E5',54,2.4);n('pz',PLUG2-7,4,'E5',60);n('wb',PLUG2,3,2,70);ch('tr',PLUG2+1,CORK2-PLUG2-1,'C#4 E4 A4',50);[n('tim',PLUG2+i*2.6,2.2,'A2',34+i*9) for i in range(7)]
    # up
    n('bd',CORK2,14,0,126);n('jc',CORK2,30,0,92);n('gong',CORK2,30,0,40);ch('bs',CORK2,12,'D3 A3 D4 F#4 A4',108);n('tim',CORK2,18,'D3',110);seq('hp',CORK2,1.,'D3 F#3 A3 D4 F#4 A4 D5 F#5 A5 D6 F#6 A6',70,14.)
    S=3.4;f=CORK2+7;e=GOAT2-1;dance(f,S,e,1.1,CD,big=True);tune('tp',TD,f,S,92,e);tune('st',TD,f,S,84,e,up=12);tune('hn',TD,f,S,70,e,up=-12);tune('cl',TD,f,S,60,e);j=0
    while f+j*S*9<e: c=CD[j%4];ch('sl',f+j*S*9,S*9,c[1],56);n('jc',f+j*S*9,12,0,40);j+=1
    seq('tu',GOAT2+1,3,'A1',56,3.);n('bn',GOAT2+6,7,'D4',46);seq('gt',BUNB,5,'D3 A3 F#4',46,5.);n('cui',BUNB+7,3,1,44);seq('hp',BUNB+11,1.2,'D4 F#4 A4 D5 F#5 A5 D6',54,8.);seq('bn',BUNB+15,4,'C#4 C4',52,4.);seq('tu',PAPA3,5,'D2 A1 D2 A1',54,3.);seq('cl',PAPA3+2,5,'A4 G4 F#4',42,3.6)
    # one breath
    seq('gt',FEED,5.5,'D3 A3 F#4 A3 D4 A3',44,8.);n('kal',OFFER+10,14,'A4',46);ch('st',BLOW3+1,OFF3-BLOW3-1,'D4 F#4 A4',50);him(BLOW3+1,66,'kal',4);n('pzb',BITE,4,'D3',70);seq('pz',OFF3+10,7,'A3 D4',36,3.);him(BLOW4+1,58,'kal',4);[n('wb',CHEW+i*4,1.4,i%2,44) for i in range(3)];seq('gt',OFF4-2,4,'D3 A3 D4 F#4 A4 D5',50,12.);ch('st',OFF4,IRIS+16-OFF4,'D3 A3 F#4',40)
    him(BLOW5+1,64,'cel',5);[n('wb',BLOW5+7+i*5,1.4,i%2,44) for i in range(3)];ch('pz',END-12,6,'D3 A3 F#4 D5',72);n('xy',END-12,3,'D6',70);b.save()
def mix():
    k=Kit('sky1',N);P,SR=k.P,k.SR
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L,fi=(fi if f==a else .3),fo=(fo if f+L>=b else .5));f+=seg
    def tok(f,g=-9,pan=0.):
        """how a beast is printed: black, one colour, the others"""
        for i in range(3): P(f+i*2,'bonk_wood_0%d'%(4+i),g+i*1.5,1.25+.14*i,pan);P(f+i*2,OG+'paper-%d'%(1+i),g-2,1.5,pan,cut=6)
        P(f+4,'cloth_rustle_01',g+2,1.2,pan,cut=12);P(f+3,OG+'wing_flap-1',g+1,.8,pan,cut=10)
    def back(f,g=-14,pan=0.): P(f,OG+'paper-4',g,1.3,pan,cut=8);P(f,OG+'pop-1',g-4,.9,pan,cut=3)
    gulls=lambda a,b,g=-27:[P(f,OG+'seagull-%d'%(1+(i%5)),g-(i%3)*2,1.,.6*(-1)**i,cut=30) for i,f in enumerate(range(a,b,64))]
    flap=lambda a,b,g,st=9:[P(f+((i*5)%4),('cloth_rustle_01',RP+'cloth1',RP+'cloth3',OG+'wing_flap-2')[i%4],g-(i%3)*2,.8+.1*(i%4),.5*math.sin(i*2.),cut=14) for i,f in enumerate(range(a,b,st))]
    fly=lambda a,b,g=-20:[P(f,OG+'wing_flap-%d'%(1+i%2),g-(i%2)*2,.7+.05*(i%3),.3*math.sin(i),cut=9) for i,f in enumerate(range(a,b,11))]
    hoof=lambda a,b,g=-14,st=2.6:[P(a+i*st,'bonk_coconut_0%d'%(1+i%4),g-(i%2)*2,1.3+.08*(i%3),0,cut=4) for i in range(int((b-a)/st))]
    # still air
    bed(OG+'ocean_wave-1',0,WIND,-34,1.,.5,.2);gulls(20,WIND,-28);P(1,OG+'whoosh-4',-20,1.1,-.2);P(HOOKB,IM+'impactMetal_light_002',-13,1.4,0);P(HOOKB+7,IM+'impactSoft_medium_000',-15,1.3,0);P(PULL,'creak_1' if 0 else RP+'creak1',-15,1.8,.1,cut=8);[P(PULL+4+i*4,'squeak_2',-19,1.3+.1*i,.1,cut=5) for i in range(5)];P(PULL+5,OG+'whoosh-3',-12,1.1,0,cut=12);[P(WID+i*4,'squeak_2',-24,1.5+.05*i,.1,cut=4) for i in range(3)];P(TOPB,IM+'impactMetal_light_000',-16,1.6,.1);P(TOPB+8,OG+'ding-2',-24,1.4,0)
    for f,pn in((PAN1,-.6),(PAN2,0),(PAN3,.6)): P(f,OG+'whoosh-3',-6,1.2,pn,cut=8);P(f+5,IM+'impactWood_heavy_00%d'%(f%5),-8,.9,pn)
    P(PAN1+6,OG+'paper-2',-9,1.3,-.6,cut=9);P(PAN2+6,OG+'paper-5',-9,1.4,0,cut=8);P(SOCKUP,OG+'squish-2',-9,1.3,.6,cut=8);P(SOCKUP+1,OG+'whoosh-4',-16,1.4,.6);[P(SOCKUP+8+i*7,FS+'drip-%d'%(1+i%4),-14,1.4,.6) for i in range(3)];P(SOCKD,OG+'whoosh-4',-24,2.,-.4)
    P(PEGD-1,IF+'switch_002',-9,1.2,.1);P(PEGD,'snap_01',-15,1.3,.1,cut=3);P(PEGD+12,OG+'breath-3',-17,1.3,0,cut=18);[P(f,RP+'cloth2',-17+i*3,1.6,.1,cut=6) for i,f in enumerate((TW1,TW2,TW2+5))]
    # wind
    P(WIND-3,OG+'wind-3',-4,1.,-.3,cut=60,fo=1.);P(WIND,OG+'whoosh-1',0,.8,-.3,cut=26);P(WIND+1,OG+'whip-1',-7,.9,.2,cut=10);P(WIND+2,'cloth_rustle_01',-1,.8,.3,cut=20);flap(WIND+3,DUD,-9,5);bed(OG+'wind-1',WIND,PAP,-20,1.,.4,.5);[P(WIND+6+i*7,OG+'leaves-%d'%(1+i%5),-19,1.2,.4*(-1)**i,cut=12) for i in range(3)]
    P(DUD+1,OG+'breath-1',-15,1.4,-.3,cut=6);P(DTH,OG+'whoosh-3',-7,1.3,-.1,cut=12);P(DTH,FS+'tambourine-1',-13,1.2,-.3);P(DTUG,'twang_string_01',-8,1.3,-.2);tok(DTUG,-6,.2);P(DTUG+5,FS+'tambourine-3',-9,1.,.2);P(DTUG+6,'ratchet_02',-13,1.6,.3,cut=12);P(DTUG+8,OG+'hiss-1',-10,1.3,.3,cut=14);fly(DTUG+8,TEJ,-15)
    P(TTH,OG+'whoosh-4',-9,1.5,.1);P(TTUG,'twang_string_02',-9,1.1,.2);tok(TTUG,-5,-.2);P(TTUG+6,OG+'horse-1',-9,.95,-.2,cut=26,fo=.4);hoof(TTUG+16,AWE,-13);P(TTUG+5,OG+'ground_slam-4',-12,1.4,-.2)
    P(AWE,FS+'gasp-2',-13,1.4,0,cut=10);P(POCK,RP+'cloth1',-13,1.5,0,cut=5);P(POCK+5,'scramble_bongo_01' if 0 else IM+'impactWood_light_001',-10,1.6,0);[P(POCK+5+i*1.4,IM+'impactWood_light_00%d'%(i%5),-14,1.7+.1*i,.2*(-1)**i,cut=3) for i in range(5)]
    # tea
    bed(OG+'campfire-1',PAP,FOLD,-26,1.,.2,.3);flap(PAP,FOLD,-22,11);[(P(f+1,OG+'paper-1',-11,1.4,-.1,cut=6),P(f+3,'shaker' if 0 else FS+'tambourine-4',-24,1.9,-.1,cut=4)) for f in(SH1,SH2,SH3)];P(DROPB+1,OG+'page_turn-2',-13,1.,0,cut=9);[P(DROPB+7+i*4,IM+'impactGlass_light_00%d'%(i%5),-21,1.7,-.3,cut=3) for i in range(5)];P(DROPB+9,OG+'paper-3',-12,1.1,0,cut=12);P(STAMP,OG+'slap-1',-4,.9,.1,cut=6);P(STAMP,OG+'paper-5',-8,1.,.1,cut=10);P(STAMP+7,OG+'paper-2',-11,1.2,.1,cut=9)
    for i,f in enumerate((FOLD,FO2,FO3,FO4)): P(f+1,OG+'paper-%d'%(1+i),-6,1.2,0,cut=9);P(f+2,'zip_0%d'%(1+i),-9,1.2+.1*i,0,cut=7)
    P(FO3+2,OG+'pop-2',-12,1.5,-.2,cut=3);P(FO3+4,OG+'pop-3',-12,1.6,.2,cut=3)
    # him
    bed(OG+'wind-1',LCH,SPL,-24,1.,.3,.4);flap(LCH,GCU,-20,12);gulls(LCH+30,SPL,-31);P(LCH+2,OG+'breath-1',-13,1.7,-.1,cut=7);P(LTOSS,OG+'whoosh-3',-8,1.4,.1,cut=11);P(LTUG,'twang_string_01',-9,1.2,0);tok(BORN,-5,.3);P(BORN+7,OG+'pop-3',-9,1.3,.3,cut=3);P(BORN+11,OG+'pop-3',-9,1.5,.3,cut=3);P(EYEO,OG+'pop-4',-11,.9,.3,cut=5);P(EYEO+1,'squeak_toy_03',-22,1.2,.3,cut=4);P(FINDS-5,OG+'whoosh-4',-22,2.,.3);P(FINDS,OG+'whoosh-4',-20,1.7,.2);P(GCU+4,'rubber_stretch_01',-19,1.6,0,cut=10);P(GCU+8,OG+'heartbeat-1',-15,1.3,0,cut=6);P(GCU+13,OG+'heartbeat-1',-16,1.3,0,cut=6);fly(GCU,BUMP,-23)
    for f in(TIL1,TIL2): P(f,RP+'cloth1',-19,1.4,-.4,cut=6);P(f+5,OG+'paper-3',-13,1.2,.2,cut=8)
    P(TIL2+8,OG+'paper-4',-11,1.5,.3,cut=5);P(TIL2+12,OG+'slap-1',-19,1.6,.3,cut=3);[P(SCRA+3+i*3,IF+'scratch_00%d'%(1+i%5),-19,1.7,-.4,cut=3) for i in range(5)];[P(SCRA+8+i*3,IF+'scratch_00%d'%(1+i%5),-15,1.2,.2,cut=3) for i in range(5)]
    # thud
    P(BUMP+2,OG+'whoosh-5',-14,.9,.2,cut=16);P(BONG,'clang_pipe_02',0,.7,.5,cut=40,fo=.8);P(BONG,IM+'impactMetal_heavy_003',-2,.7,.5);P(BONG,'gong_01',-8,1.4,.5,cut=36,fo=.6);P(BONG+4,'boing_03',-9,1.2,.4,cut=14);P(BONG+5,'slide_whistle_up_01',-13,1.1,.2,cut=16);P(BONG+17,'whistle_fall_01',-15,1.2,-.3,cut=12);P(PLUG,'plug_01',-3,.8,-.5);P(PLUG,'squeak_toy_03',-10,.8,-.5,cut=6);P(PLUG+1,IM+'impactMetal_medium_002',-7,.8,-.5)
    P(SWELL,'rumble_01',-9,1.,-.5,cut=26,fo=.1);[P(SWELL+i*3,'bonk_pan_0%d'%(1+i%6),-13+i,.7+.05*i,-.5,cut=5) for i in range(8)];P(SWELL+4,'rubber_stretch_03',-10,.8,-.5,cut=20);[P(SWELL+7+i*2.5,OG+'hiss-%d'%(1+i%4),-15,1.6,-.5+.2*(-1)**i,cut=4) for i in range(6)];P(CORK,'cork_02',2,.6,-.4);P(CORK,OG+'steam_whistle-1',-9,1.2,-.3,cut=22,fo=.4);P(CORK,'steam_puff_01',0,.7,-.4,cut=30);P(CORK,OG+'ground_slam-5',-3,1.1,-.3);P(CORK+1,'slide_whistle_up_02',-9,1.,-.2,cut=20);P(CORK+1,OG+'whoosh-1',-3,1.1,-.2)
    # tk
    fly(SKYF,TK1,-18);hoof(CHRG-3,TK1,-11);P(CHRG-3,OG+'whoosh-2',-7,1.,.3,cut=14);P(CHRG+4,OG+'hiss-2',-11,1.3,-.2,cut=8);P(TK1,OG+'scissors-1',-9,1.3,-.3,cut=5);back(TK1+3,-13,-.2);[P(TK1+6+i*7,OG+'page_turn-%d'%(1+i%5),-16,1.,.3*(-1)**i,cut=9) for i in range(3)];P(DUDA2,FS+'gasp-1',-13,1.3,0,cut=9);[P(DUDA2+9+i*2.62,OG+'clap-%d'%(1+i%3),-12,1.2,0,cut=5) for i in range(5)];P(DUDA2+9,FS+'tambourine-2',-13,1.,0)
    P(GOAT+3,OG+'page_turn-3',-13,1.,.2,cut=9);P(GLAND,OG+'paper-3',-12,1.1,.2,cut=7);P(GLAND+4,'bonk_cowbell_01',-11,.8,-.1);P(GEAT,'bite_apple_01',-7,1.,.1);P(GEAT,OG+'paper-5',-7,1.2,.1,cut=8);[P(GEAT+5+i*2.9,OG+'eat-%d'%(1+i%5),-10,1.2,0,cut=4) for i in range(4)];P(GEAT+7,'bonk_cowbell_01',-15,.8,-.1)
    # behind you
    P(TEJ2+3,OG+'whoosh-4',-17,1.6,0);P(TEJ2+5,'twang_string_03',-15,1.,0);P(TURN,'snap_rope_01',-13,1.,.3,cut=5);hoof(TURN+4,DUCK,-19,2.3);[P(TURN+20+i*2.3,'bonk_coconut_0%d'%(1+i%4),-15+i*.6,1.1,.1,cut=4) for i in range(15)];P(TURN+6,OG+'horse-1',-20,1.1,.3,cut=20);P(POINT,FS+'gasp-3',-11,1.4,-.4,cut=8);P(POINT+8,OG+'paper-2',-13,1.2,.1,cut=6);[P(WAVE+i*3.5,OG+'whoosh-4',-18,1.6+.1*(i%2),-.4+.2*(i%2),cut=5) for i in range(8)];[P(WAVE+4+i*3.5,OG+'paper-%d'%(1+i%5),-15,1.4,.1,cut=5) for i in range(7)];P(DUCK,RP+'cloth3',-8,1.2,-.3,cut=6);P(DUCK+1,OG+'whoosh-2',-1,.8,.1,cut=20);P(DUCK+1,OG+'ground_slam-3',-9,1.3,.1);hoof(DUCK,DUCK+8,-7,1.8)
    P(REAL+4,OG+'breath-2',-18,1.4,-.2,cut=10);P(RL,RP+'cloth1',-15,1.4,-.3,cut=6);P(RL+4,OG+'paper-3',-11,1.2,.3,cut=7);P(RR,RP+'cloth2',-15,1.4,-.2,cut=6);P(RR+4,OG+'paper-4',-11,1.2,.3,cut=7);P(GRN+1,OG+'ding-2',-16,1.7,-.2);P(GRN+4,OG+'ding-2',-15,1.3,.3)
    # the dance
    bed(OG+'wind-1',SPL,TK2,-26,1.,.2,.2);P(SPL,OG+'whoosh-3',-3,1.,-.5,cut=9);P(SPL+3,IM+'impactWood_heavy_002',-8,.9,-.5);hoof(SPL+6,HIT1+10,-10,2.2);P(MV1+4,'boing_02',-10,1.2,-.4,cut=12);P(MV1+5,OG+'whoosh-3',-5,1.2,.1,cut=11);P(HIT1,OG+'whoosh-2',-4,1.2,.1,cut=14);P(HIT1+9,IM+'footstep_concrete_001',-9,1.2,-.6);P(HIT1+9,OG+'paper-3',-13,1.,.2,cut=5);hoof(HIT1+12,HIT2,-10,2.)
    for f,pn,r in((HIT2,.0,1.),(HIT3,.4,.85)): P(f,IM+'impactPunch_heavy_00%d'%(f%5),4,r,pn);P(f,'bonk_wood_01',0,.7*r,pn);P(f,'punch_01',0,r,pn);P(f,OG+'paper-5',-5,.9,pn,cut=9);P(f+3,'boing_0%d'%(1+f%3),-7,1.1*r,pn,cut=16);P(f+3,OG+'whoosh-5',-5,1.1,pn+.2,cut=14);P(f+4,OG+'horse-1',-13,1.5,pn,cut=12)
    P(MV3-1,'twang_cable_01',-13,1.3,.4);hoof(MV3,HIT3,-9,2.);P(HIT3-3,OG+'whoosh-3',-5,1.4,-.3,cut=7);[P(MV4+i*7,OG+'whoosh-3',-8,1.1+.12*i,.5*(-1)**i,cut=8) for i in range(4)];hoof(MV4,TIED,-11,1.7);[P(MV4+6+i*5,'zip_0%d'%(1+i%8),-12,1.+.08*i,.2,cut=5) for i in range(5)];P(TIED,'snap_rope_01',-2,.8,.4);P(TIED,'twang_cable_03',-7,.9,.4);P(TIED+3,'creak_2' if 0 else RP+'creak2',-14,1.2,.5,cut=16);[P(TIED+8+i*5,'bonk_coconut_0%d'%(1+i%4),-17,1.6,.5,cut=3) for i in range(4)];P(TADA,FS+'tambourine-5',-5,1.,-.3);P(TADA+3,OG+'ding-1',-14,1.4,0)
    # stand still and you're cut
    P(WORRY+4,OG+'whoosh-4',-20,1.8,.2);[P(WORRY+10+i*3.5,'twang_string_01',-15,1.4,0,cut=5) for i in range(3)];[P(PAPA2-2+i*8,IM+'footstep_concrete_00%d'%i,-9,.75,-.4) for i in range(3)];P(PAPA2+15,RP+'creak1',-15,1.1,-.2,cut=8);P(SEEP+14,RP+'creak3',-13,1.2,-.2,cut=8);P(SEEP+10,OG+'breath-2',-19,1.4,0,cut=10);P(TAKEB+4,RP+'creak2',-12,1.1,-.1,cut=10);P(TAKEB+5,IM+'impactSoft_medium_001',-12,.9,-.1);[P(TAKEB+12+i*9,IM+'footstep_concrete_00%d'%i,-15,.75,-.5) for i in range(2)];P(COPY,OG+'paper-3',-13,1.1,0,cut=8);[P(COPY+4+i*2,'creak_1' if 0 else RP+'cloth2',-18,1.6,.4,cut=3) for i in range(4)];P(FREE,'snap_rope_01',-6,1.,.4);[P(FREE+i*1.2,'zip_0%d'%(1+i),-13,1.4,.4,cut=4) for i in range(4)];hoof(FREE+4,CROSS,-11,2.2)
    P(CROSS,'twang_cable_02',-10,.8,0,cut=14);bed('rubber_stretch_02',CROSS+2,TK2,-13,.9,.1,.05,18);[P(CROSS+i*1.4,IF+'scratch_00%d'%(1+i%5),-19+i*.25,1.8,0,cut=3) for i in range(24)];[P(CROSS+10+i*8,'twang_string_02',-12,1.5+.2*i,0,cut=6) for i in range(3)];P(TK2,OG+'scissors-1',-7,1.4,0,cut=4)
    back(GONE+3,-20);[P(GONE+4+i*4,'bonk_wood_0%d'%(6-i),-19,1.3-.12*i,0) for i in range(3)];P(FALLS-1,OG+'paper-4',-13,1.,0,cut=9);[P(FALLS+3+i*8,OG+'page_turn-%d'%(1+i%5),-15-i,.95,.3*(-1)**i,cut=10) for i in range(5)];P(LOOKUP+8,OG+'breath-3',-17,1.2,-.1,cut=16)
    [P(STAIRS+2+i*3.6,IM+'footstep_concrete_00%d'%(i%5),-7,1.3+.05*i,.5-.06*i) for i in range(6)];P(STAIRS+8,OG+'paper-5',-11,1.1,-.2,cut=8);P(STAIRS+4,'bonk_cowbell_01',-14,.8,-.2);P(GRAB,OG+'paper-2',-6,1.,.1,cut=9);P(GRAB,OG+'slap-1',-11,1.1,.2,cut=5);P(GRAB+4,'rubber_stretch_01',-14,1.,.1,cut=16);P(STARE+10,FS+'bee-1' if 0 else OG+'crickets-1',-27,1.,0,cut=18);P(RIP-7,'rubber_stretch_04',-9,1.1,.1,cut=8);P(RIP,'cloth_rip_01',0,1.1,.1,cut=14);P(RIP,OG+'paper-5',-5,1.3,.1,cut=8);P(RIP+3,IM+'impactSoft_heavy_001',-8,1.,.3);P(RIP+3,'thud_02',-9,1.1,.3);[P(RIP+4+i*2.9,OG+'eat-%d'%(1+i%5),-13,1.2,-.2,cut=4) for i in range(5)];[P(GOES+i*4,IM+'footstep_concrete_00%d'%(i%5),-13,1.8,-.2-.1*i) for i in range(5)];P(GOES+5,'bonk_cowbell_01',-13,.8,-.4);P(GOES+13,'bonk_cowbell_01',-17,.8,-.6)
    # the wind drops
    bed(OG+'wind-1',EVE_,CALM+2,-19,.9,.2,.5);flap(EVE_,CALM,-16,8);P(CALM+5,'cloth_rustle_01',-10,.7,0,cut=10);P(CALM+7,RP+'cloth3',-14,.7,.2,cut=9);bed(OG+'crickets-2',CALM+6,END-50,-37,1.,.6,.6);gulls(CALM+10,WIDE2,-33);back(TCATCH,-15,.2);P(TCATCH+5,OG+'page_turn-1',-14,1.1,.2,cut=8);P(TCATCH+11,OG+'slap-1',-13,1.7,.3,cut=3);[P(BDOWN-3+i*4,'squeak_2',-22,1.4,-.3,cut=4) for i in range(4)]
    P(TOSS2,OG+'whoosh-4',-14,1.4,0);P(ONHEAD,OG+'paper-3',-8,1.,0,cut=6);P(ONHEAD,IM+'impactSoft_medium_001',-10,1.6,0);P(ONHEAD+7,OG+'paper-1',-16,1.2,.1,cut=6);P(BLOW1-7,FS+'gasp-1',-13,1.6,0,cut=7);P(BLOW1,OG+'breath-1',-8,1.6,.1,cut=9);P(BLOW1,OG+'wind-4',-16,1.6,.1,cut=9);tok(BLOW1,-10,.15);back(OFF1-1,-10,.15);P(BLOW2-3,FS+'gasp-1',-13,1.7,0,cut=5);P(BLOW2,OG+'breath-1',-6,1.5,.1,cut=10);tok(BLOW2,-11,.15);back(OFF2-1,-10,.15);P(OFF2+3,OG+'breath-3',-11,1.1,0,cut=18);P(PUFF,'steam_puff_01',-14,1.5,-.6,cut=10);P(PUFF,OG+'pop-2',-14,.8,-.6,cut=4);P(IDEA,OG+'ding-1',-14,1.7,0)
    P(HEAVE,RP+'creak3',-11,1.,-.1,cut=9);P(DUMP-6,OG+'whoosh-3',-7,.9,-.1,cut=10);P(DUMP+1,'splat_01',-5,.9,-.3);P(DUMP+1,FS+'frying_sizzle-1',0,.9,-.4,cut=50,fo=.8);P(DUMP+1,OG+'hiss-3',-4,.8,-.4,cut=26);P(DUMP+13,IM+'impactWood_medium_002',-9,.8,.2);P(PLUG2-7,OG+'whoosh-4',-11,1.4,0);P(PLUG2,OG+'pop-3',-8,1.1,-.3,cut=4);P(PLUG2+1,'rumble_01',-7,1.1,-.4,cut=18,fo=.1);[P(PLUG2+2+i*2.5,'bonk_pan_0%d'%(1+i%6),-12+i,.8+.06*i,-.4,cut=4) for i in range(6)];[P(PLUG2+2+i*3,OG+'hiss-%d'%(1+i%4),-13,1.6,-.4+.2*(-1)**i,cut=4) for i in range(5)]
    P(CORK2,'cork_02',3,.55,-.3);P(CORK2,'steam_puff_01',1,.6,-.3,cut=36);P(CORK2,OG+'ground_slam-5',-1,1.,-.2);P(CORK2,OG+'steam_whistle-2',-12,1.3,-.2,cut=24,fo=.4);P(CORK2,OG+'whoosh-1',-2,1.,-.2);tok(CORK2,-4,-.2);bed(OG+'hiss-4' if 0 else FS+'frying_sizzle-2',CORK2+8,CHEER,-21,.7,.3,.5)
    [P(CHEER+i*5,OG+'clap-%d'%(1+i%3),-13,1.2,.1,cut=5) for i in range(3)];P(CHEER,FS+'tambourine-2',-8,1.,0);bed(OG+'applause-1',WIDE2+18,GOAT2,-24,1.2,.5,.2);[P(GOAT2+i*2.9,OG+'eat-%d'%(1+i%5),-12,1.2,0,cut=4) for i in range(2)];P(GOAT2+6,'bonk_cowbell_01',-10,.8,0);P(BUNB+7,'squeak_2',-16,1.2,-.1,cut=5);P(BUNB+11,OG+'whoosh-3',-8,1.3,-.1,cut=12);P(BUNB+20,OG+'breath-3',-17,.9,.1,cut=8);P(PAPA3+8,RP+'creak3',-13,1.2,.1,cut=7)
    # one breath
    P(OFFER,IM+'impactSoft_medium_003',-21,1.6,0);P(BLOW3-6,FS+'gasp-1',-14,1.6,-.2,cut=7);P(BLOW3,OG+'breath-1',-9,1.6,-.1,cut=9);tok(BLOW3,-13,.2);P(BITE,'bite_apple_01',-3,.9,.1);P(BITE,'teeth_clack_01',-8,1.2,.1);back(OFF3,-9,.2);P(OFF3+1,'plop_01',-15,1.2,.2);P(OFF3+20,OG+'pop-1',-24,1.6,-.1,cut=2);P(BLOW4-6,FS+'gasp-1',-14,1.7,-.2,cut=6);P(BLOW4,OG+'breath-1',-9,1.6,-.1,cut=9);tok(BLOW4,-14,.2);[P(CHEW+i*4,'munch_0%d'%(1+i%2),-7,1.,.2,cut=6) for i in range(3)];back(OFF4,-9,.2)
    P(BLOW5-7,FS+'gasp-1',-15,1.7,0,cut=6);P(BLOW5-1,OG+'breath-1',-9,1.6,0,cut=8);P(BLOW5+1,OG+'pop-4',-10,1.,0,cut=5);[P(BLOW5+7+i*5,'munch_0%d'%(1+i%2),-7,.9,0,cut=6) for i in range(3)];P(WINK-1,'gulp_03',-6,1.1,0);P(END-6,OG+'pop-1',-15,1.2,0,cut=3)
    c=[0,PAN1,HANG,WIND,DUD,AWE,PAP,FOLD,LCH,GCU,BUMP,SWELL,CORK,SKYF,DUDA2,GOAT,TEJ2,REAL,SPL,TADA+20,PAPA2,CROSS,GONE,STAIRS,RIP,EVE_,SIT,BLOW1,PUFF,HEAVE,CORK2,GOAT2,FEED,IRIS,END];lv=[-23,-20,-29,-20,-19,-23,-23,-22,-21,-24,-20,-20,-18,-20,-23,-24,-20,-22,-17,-24,-26,-29,-29,-21,-23,-26,-27,-23,-23,-21,-17,-23,-24,-24];nm='bun panels still wind beasts awe tea fold launch eye thud pipe cork cut clap goat behind oh dance worry basket cross gone stairs rip calm sit breath idea wash up bun2 feed end'.split()
    k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
