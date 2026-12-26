"""snd_hb1.py: Hold My Bag, One Minute. Outside a waltz that waits for the bus, inside everything that ever fell in. python3 snd_hb1.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/bag']
from snd_kit import *
from math import sin
import hb1 as T2
for _n in dir(T2):
    if _n.isupper() or (_n[:-1].isupper() and _n[-1:]=='_') : globals()['x'+_n]=getattr(T2,_n)
xOPN=T2.OPN;N=xEND;OG='opengameart/';IM='impact-sounds/';RP='rpg-audio/';FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/'
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k):
    if p=='r': return p
    m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
OUTM='E5 r G5 A5 r G5 E5 r C5 D5 E5 r D5 r r'.split()       # five beats, one of them missing
INM='C5 D#5 F#5 A5 G#5 F#5 D#5 C5 B4 D5 F5 G#5 G5 F5 D5 B4'.split()
def music():
    b=Band('hb1',N);n,seq,ch=b.n,b.seq,b.ch
    def warte(a,e,s=5.,k=0,v=70,l='cl',j=0):
        """somebody is waiting"""
        f=float(a)
        while f<e-1:
            q=j%5;p=OUTM[j%15];p!='r' and n(l,f,s*1.3,up(p,k),v);c=(('C3','E4 G4'),('A2','C4 E4'),('G2','B3 F4'))[(j//5)%3]
            if q==0: n('ub',f,s*1.6,up(c[0],k),76)
            if q in(1,3): ch('uk' if 0 else 'pz',f,s*.6,' '.join(up(x,k) for x in c[1].split()),54)
            q==4 and n('jh',f,1.4,0,38);f+=s;j+=1
    def drin_(a,e,s=3.2,k=0,v=74,l=('xy','bn'),j=0,dr=True):
        """down here it goes round and round"""
        f=float(a)
        while f<e-1:
            p=INM[j%16];n(l[0],f,s*.8,up(p,k+12),v);j%2==0 and n(l[1],f,s*1.5,up(p,k-24 if l[1] in('bn','tu','ub') else k),v-4);j%4==0 and n('ub',f,s*2,up(('C2','F#2','B1','F2')[(j//4)%4],k),82);dr and j%4==2 and n('js',f,1.6,0,60);dr and j%4==0 and n('jk',f,2,0,72);dr and n('jh',f,1.2,0,42);f+=s;j+=1
    # the bus isn't coming
    n('gong',3,12,0,40);warte(10,xB,5.,0,66)
    for i in range(int((xSTP-xB)/3.)): f=xB+i*3.;n('bn',f,2,('C3','G2','C#3','G#2')[i%4],78);n('wb',f+1.5,1.4,0,58);i%2==0 and n('sax',f,2.4,('G4','A#4','A4','C5')[(i//2)%4],72)
    [n('ob' if 0 else 'cl',xSTP+i*1.5,1.3,p,72) for i,p in enumerate('C5 C#5 D5 D#5 E5'.split())];n('tu',xPLP,8,'C2',86);n('tim',xPLP,8,'C2',80);n('pz',xONE,4,'G4',74);n('xy',xONE,2,'G5',76);[n('pz',xEYS+i*4,3,p,70) for i,p in enumerate(('E4','D#4'))];n('tbf',xEYS+9,8,'E3',58);[n('wb',xWAG+4+i*3.3,1.4,0,66) for i in range(4)];[n('pz',xWAG+4+i*3.3,2,('G4','F#4')[i%2],62) for i in range(4)]
    seq('fl',xC1,1.1,'C5 D5 E5 F5 G5 A5 B5 C6 D6 E6 F6 G6 A6',72,1.2);n('jc',xSLAM-2,14,0,72);ch('bs',xSLAM-2,5,'C2 G2',92)
    # it makes noises
    warte(xD1,xPUR,5.,0,60);[n('cb',xPUR+i*5,4,('E2','F2')[i%2],64) for i in range(3)];[n('whs',xAWY+f,d,p,62) for f,d,p in((0,5,'E6'),(6,3,'G6'),(10,6,'D6'))];n('tu',xBUB,5,'G1',84);n('xy',xBUB+2,2,'C6',66);ch('tr',xHND,xGRB-xHND,'E4 A#4',54);seq('pz',xHND,2.,'C4 C#4 D4 D#4 E4 F4',60);n('wb',xGRB+1,2,0,82);n('js',xSNP,2,0,80);n('jk',xSNP,3,0,96);n('tbf',xEMP,12,'C3',70)
    [n('pz',xE1+f,3,p,58) for f,p in((0,'C4'),(8,'C#4'))];n('cl',xE1+16,8,'D#4',58)
    ch('ch',xSLT,xF1-xSLT,'C4 F#4 A#4 D5',62);n('cb',xINS,xF1-xINS,'C2',66);seq('hp',xSLT,1.4,'C4 F#4 A#4 D5 F#5 A#5 D6',60,8.);n('cel',xSLT+10,8,'D6',60);n('cel',xSLT+18,8,'F#6',60)
    [n('bn',xFEEL+i*4,3,('C3','D#3','D3','F3')[i%4],64) for i in range(6)];[n('cl',xFEEL+2+i*4,2,('G4','G#4')[i%2],54) for i in range(5)]
    # a hand
    ch('tb',xG1,xTOPL-xG1,'C2 F#2',84);n('dig',xG1,xH1-xG1,'C2',72);[(n('tim',xG1+2+i*7,6,('C2','F#2')[i%2],88),n('hn',xG1+2+i*7,6,('F#3','C3')[i%2],78)) for i in range(5)];ch('tr',xG1+4,xH1-xG1-6,'C5 F#5',64);seq('hp',xTOPL-6,1.,'C6 A5 F#5 D#5 C5 A4 F#4 D#4',62,3.);n('jc',xTOPL+5,20,0,84);n('bd',xTOPL+5,8,0,108)
    ch('tr',xH1,xTIP-xH1,'D4 G#4',58);seq('sax' if 0 else 'fl',xTIP,1.2,'C6 B5 A#5 A5',66,1.2);[n('xy',xLEG+i*1.6,1.4,('C6','A5')[i%2],66) for i in range(11)];n('tu',xGON,5,'C2',88);n('jk',xGON,3,0,96);n('sax',xHIC,3,'G5',74);n('wb',xHIC,2,0,70)
    # down
    drin_(xI1,xJ1+4,2.7,0,80,('mar','bn'));ch('ch',xI1,xJ1-xI1,'C5 F#5',56);[n('fl',xI1+i*7,6,up('C6',-i),62) for i in range(8)]
    ch('bs',xJ1+5,5,'C2 F#2 C3',100);n('bd',xJ1+5,6,0,104);n('jc',xJ1+5,12,0,60);[n('xy',xJ1+7+i*1.3,1.2,p,60) for i,p in enumerate('A5 F5 C5 G4 D4'.split())]
    ch('ch',xWID,xK1-xWID,'C4 G4 D5 F#5',74);ch('sl',xWID,xK1-xWID,'C3 G3 E4 B4',72);n('gong',xWID,40,0,66);seq('hp',xWID,1.5,'C4 G4 B4 D5 F#5 G5 B5 D6 F#6 G6',64,12.);seq('cel',xWID+14,3,'B6 G6 F#6 D6',60,10.);[n('mar',xPAS+i*2,1.6,('C5','D#5','F#5')[i%3],62) for i in range(6)];n('sax',xGSP,4,'F#5',80)
    # after it!
    drin_(xK1,xK2,2.9,0,88,('xy','sax'));drin_(xK2,xK3,2.9,3,84,('cel','bn'),0);n('tri',xK2,10,0,70);seq('mar',xK3,1.5,' '.join(up('C4',i) for i in range(22)),76,1.6);[n('js',xK3+i*3,1.4,0,60) for i in range(11)];n('ub',xK3,8,'G1',84)
    [n('pz',xK4+i*2.4,2,('C4','D#4','F#4')[i%3],56) for i in range(5)];n('vn',xLOOK4,xTAIL-xLOOK4,'B5',48);[n('clv',xLOOK4+i*4,2,0,50) for i in range(4)];n('tp',xTAIL,4,'C5',84);n('xy',xTAIL,3,'C6',80);drin_(xRUN4,xARR-2,2.7,5,90,('xy','sax'))
    n('bn',xARR+2,8,'C3',60);[n('oca',xSEEB-4+f,d,p,64) for f,d,p in((0,5,'E5'),(5,6,'G5'))];n('cl',xSEEB+6,8,'E5',62)
    # the same bench
    warte(xM1,xOPB-2,5.,-1,62,'oca');seq('cel',xOPB,2,'D5 F#5 A#5 D6',62,8.)
    ch('ch',xN1,xN2-xN1+2,'C4 F#4 A#4 D5',66);[n('cel',xN1+i*(3.4-i*.16),6,up('C5',i*2),60+i*2) for i in range(12)];n('dig',xN1,xN2-xN1,'C2',62);n('gong',xN2,30,0,60)
    [(n('bn',f,6,p,66),n('fl',f,6,up(p,31),54)) for f,p in((xN2+2,'G3'),(xUP1,'A#3'),(xDN1,'G3'),(xUP2,'A#3'),(xDN2,'G3'))];[n('clv',f+4,2,0,48) for f in(xUP1,xDN1,xUP2,xDN2)]
    seq('pz',xO1,2.,'C4 C#4 D4 D#4',60);seq('fl',xPO,1.,'C6 A5 F5 D5 B4 G4',62,1.);ch('bs',xHIT,6,'C2 F#2 C3 F#3',104);n('bd',xHIT,6,0,108);[n('cel',xHIT+3+i*2,3,('G6','C7','E6')[i%3],62) for i in range(5)];n('tbf',xRUB,12,'E3',62);n('cb',xRUB,xP1-xRUB,'E2',52);n('vn',xREAL,xP1-xREAL,'B5',50);n('tri',xREAL,10,0,60)
    # if that's how it is
    seq('cel',xP1,1.5,'C5 E5 G5 C6 E6',72,8.);n('tub',xP1+6,14,'G5',66);[n('ub',xP1+10+i*4,3,('C2','G1')[i%2],78) for i in range(4)];ch('tb',xREACH,xGRAB-xREACH,'C2 G2',72);n('wb',xGRAB,2,0,80);ch('bs',xGRAB,4,'C3 G3',88)
    ch('ch',xLIFT,xQ1-xLIFT,'C4 E4 G4 C5',84);ch('tr',xLIFT,xQ1-xLIFT,'C4 E4 G4',66);[n('hn',xLIFT+i*4.6,4.4,p,86) for i,p in enumerate(('C3','E3','G3','C4','E4','G4'))];seq('hp',xLIFT,1.1,' '.join(('C4','E4','G4','B4','C5','E5','G5','B5')[i%8] if i<8 else up(('C4','E4','G4','B4','C5','E5','G5','B5')[i%8],12) for i in range(16)),66,6.);[n('tim',xLIFT+i*2,1.8,'G2',50+i*3) for i in range(13)]
    n('cb',xQ1,xOUT-xQ1,'G1',60);seq('sax',xOUT-2,1.6,'G4 A4 B4 C5 D5 E5 F5',72,1.6);n('wb',xOUT+8,2,0,84);ch('bs',xLAND,5,'C2 G2 C3 E3',96);n('jc',xLAND,12,0,70);n('pz',xPULL,3,'F#4',72);n('js',xPULL+3,2,0,76);[n('whs',xSIT+f,d,p,56) for f,d,p in((0,3,'E6'),(4,4,'G6'))]
    # much better
    def fein(a,e,s=5.6,k=0,v=80,j=0):
        f=float(a)
        while f<e-1: p='G4 B4 D5 G5 r F#5 E5 D5 B4 C5 E5 A4'.split()[j%12];p!='r' and n('sax',f,s*1.2,up(p,k),v);j%3==0 and n('tu',f,s,up(('G2','D2','C2','D2')[(j//3)%4],k),82);j%3 and ch('pz',f,s*.6,' '.join(up(x,k) for x in(('B3','D4'),('A3','C4'),('C4','E4'),('C4','F#4'))[(j//3)%4]),58);j%3==0 and n('jh',f,1.4,0,46);f+=s;j+=1
    fein(xDOO+3,xTAKE-2);n('pz',xTAKE,4,'G3',66);n('vn',xSUS,xGLV-xSUS,'C#6',50);n('cl',xSUS+3,8,'C#4',56);[n('mar',xGLV+i*3,2,('C5','D#5')[i%2],58) for i in range(3)];seq('xy',xGLV+11,1.,'C5 E5 G5 C6 E6 G6 C7',62,1.)
    [n('ub',xS1+i*4.2,3,('C2','G1','D#2','G1')[i%4],80) for i in range(12)];[n('jh',xS1+i*2.1,1.2,0,42) for i in range(24)];seq('hp',xPIA,.9,'C4 E4 G4 C5 E5 G5 C6',58,3.);ch('rh',xPIA+11,9,'C2 C#2 F#2 G2 C3 F#3',104);seq('fl',xUMB,1.2,'E5 G5 A5 C6 D6 E6 G6',60,1.4);seq('sax',xCOWT,1.6,'C4 E4 G4 A#4 C5',66,1.5);n('tu',xCOWT+11,6,'F1',90);n('tub',xLOL,14,'G5',76);n('cel',xLOL,12,'E6',74);n('cel',xLOL+3,12,'G6',72);ch('sl',xGIV-4,xT1-xGIV+4,'C3 G3 E4',58)
    fein(xT1,xINN+6,5.,-2,76);seq('bn',xINN+6,3.,'G3 F#3 F3 E3 D#3 D3 C#3 C3',72,3.);seq('fl',xINN+30,.8,'C6 B5 A5 G5 F5 E5 D5 C5',64,.9);n('wb',xPLOP,2,0,90);n('xy',xPLOP,3,'C6',84);n('tu',xPLOP,6,'C2',90)
    warte(xU1,xLKU-6,5.,0,66);n('vn',xLKU,xWAV-xLKU+6,'E6',46);n('pz',xLKU,4,'E4',56);[n('pz',xWAV+4+i*5,3,p,60) for i,p in enumerate(('G4','A4'))];ch('ch',xWAV2-6,xV1-xWAV2+8,'C4 G4 E5',74);ch('tb',xWAV2-6,12,'C2 G2',74);seq('cel',xWAV2,2.6,'G5 E6 C6 G6 E6 C7',68,8.);ch('sl',xWAV2,xV1-xWAV2,'C3 E3 G3 C4',64)
    ch('bs',xSHUT,5,'C2 G2 C3',100);n('jk',xSHUT,3,0,108);n('jc',xSHUT,14,0,70);n('tu',xBRP,5,'G1',84);b.save()
def mix():
    k=Kit('hb1',N);P=k.P
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L_=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L_,fi=(fi if f==a else .3),fo=(fo if f+L_>=b else .5));f+=seg
    for a,b in((xA,xINS),(xF1,xG1),(xH1,xI1),(xQ1,xSHUT)): [P(a+6+i*31,OG+'bird-%d'%(1+i%5),-27,1.+.1*(i%3),-.5+.25*(i%5),cut=14) for i in range(int((b-a-10)/31.))];bed(OG+'wind-1',a,b,-36,1.,.1,.1)
    for a,b in((xINS,xF1),(xG1,xH1),(xI1,xQ1)): bed(OG+'cave-1' if 0 else OG+'wind-3',a,b,-31,.5,.1,.1)
    def snap(f,db=-6,r=1.): P(f,IM+'impactMetal_light_002',db,.9*r,0,cut=6);P(f,RP+'metalLatch',db-3,.9*r,0);P(f,IM+'impactSoft_heavy_001',db-3,1.1*r)
    lick=lambda f:P(f,'gulp_3',-23,1.8,-.1,cut=3)
    P(2,RP+'creak1',-15,1.2,0,cut=9);[lick(f) for f in(20,44)];P(xB,RP+'cloth2',-16,1.,-.6);[P(xB+i*3,IM+'footstep_wood_00%d'%(i%5),-11,1.4,-.6+.05*i) for i in range(12)];[P(xB+2+i*6,OG+'breath-2',-17,1.3,-.5+.08*i,cut=4) for i in range(6)];P(xPLP,IM+'impactSoft_heavy_002',-4,.8,0);P(xPLP+1,OG+'dishes-2',-15,1.2,0,cut=8);P(xPLP+3,'boing_2',-20,1.2,0,cut=6)
    P(xONE,OG+'whoosh-3',-16,1.5,-.2);P(xEYS,OG+'whoosh-3',-17,1.4,-.2);P(xEYS+9,OG+'whoosh-3',-14,1.7,-.1);[P(xWAG+4+i*3.3,OG+'whoosh-5',-20,1.6+.1*(i%2),-.2,cut=3) for i in range(4)];[P(xC1+i*2,IM+'footstep_wood_00%d'%(i%5),-9,1.5,-.2+.1*i) for i in range(6)];P(xC1,OG+'whoosh-2',-12,1.2,.1);P(xSLAM-13,RP+'creak2',-14,1.5,.4,cut=5);P(xSLAM-1,IM+'impactWood_heavy_000',-3,.9,.4);P(xSLAM+3,RP+'metalLatch',-13,1.3,.4)
    # it makes noises
    [P(xPUR+i*5,'balloon_squeak',-17,.45,.1,cut=5) for i in range(3)];P(xPUR+1,OG+'cow-1',-25,1.3,.1,cut=9);P(xAWY-3,FS+'trumpet-1',-28,.9,.1,cut=6);P(xBUB,FS+'burp-1',-8,.95,.1,cut=11);P(xBUB+3,'pop_1',-15,1.4,.1);P(xBUB+21,'pop_2',-20,1.9,.2);P(xHND+1,RP+'creak3',-19,1.6,.1,cut=5);P(xHND+4,'squeak_2',-19,1.5,.1,cut=4);P(xGRB,'suck_pop_01',-9,1.3,.1);P(xGRB,OG+'whoosh-3',-13,1.7,.1);snap(xSNP,-7,1.1);P(xEMP,FS+'gasp-1',-16,1.6,0,cut=6)
    P(xE1,OG+'whoosh-5',-26,1.4,-.1);P(xE1+8,OG+'whoosh-5',-26,1.6,.1);P(xE1+17,RP+'creak1',-15,1.4,.1,cut=8);P(xINS,RP+'creak3',-9,.55,0,cut=16);P(xSLT+2,OG+'breath-1',-13,.55,0,cut=16);[P(xFEEL+i*4,OG+'plastic-%d'%(1+i%4),-17,1.1,.1,cut=4) for i in range(5)];P(xFEEL+6,OG+'dishes-1',-19,1.3,.1,cut=6)
    # a hand
    P(xG1,OG+'whoosh-1',-6,.45,0);bed('rumble_1',xG1,xH1,-14,.6,.1,.2,40);[P(xG1+8+i*2.4,'squeak_%d'%(1+i%4),-14,1.8+.1*(i%3),-.4+.2*(i%5),cut=3) for i in range(9)];[P(xG1+10+i*8,OG+'whoosh-1',-14,.6,.2-.2*(i%2)) for i in range(3)];P(xTOPL-6,RP+'creak2',-9,.6,.3,cut=10);P(xTOPL+5,OG+'ground_slam-3',-4,.7,.4);P(xTOPL+5,IM+'impactPlank_medium_001',-6,.6,.4)
    P(xTIP,OG+'whoosh-3',-12,1.1,0);[P(xLEG+i*2,OG+'plastic-%d'%(1+i%4),-14,1.2,0,cut=3) for i in range(9)];P(xLEG+4,FS+'gasp-2',-17,1.5,0,cut=8);P(xGON-1,'suck_plunger_01',-7,1.1,0);snap(xGON,-6);P(xHIC,FS+'burp-1',-9,1.7,0,cut=4);P(xHIC,'boing_1',-19,1.7,0,cut=6)
    # down
    P(xI1,'whistle_fall',-13,.75,0,cut=30);bed(OG+'wind-4',xI1,xJ1+5,-17,1.2,.1,.1);P(xI1+8,OG+'cow-1',-11,1.1,-.4,cut=18);[P(xI1+i*6,OG+'whoosh-%d'%(1+i%4),-15,1.2+.1*i,(-1)**i*.5) for i in range(9)];P(xI1+14,OG+'dishes-3',-17,1.4,.5,cut=8);P(xI1+3,IM+'impactWood_medium_002',-18,.6,.5);P(xJ1+5,'body_fall_02',-5,1.2,0);P(xJ1+5,IM+'impactSoft_heavy_003',-4,1.,0);[P(xJ1+7+i*1.5,'pop_%d'%(1+i%4),-18,1.4+.1*i,-.4+.12*i,cut=3) for i in range(7)]
    bed(OG+'magic-2',xWID,xWID+20,-15,.6,.1,.4,30);P(xWID,OG+'breath-1',-14,1.1,0,cut=14);[P(xPAS+i*2.9,'squeak_%d'%(1+i%4),-17,2.+.1*(i%2),.7-.12*i,cut=2.5) for i in range(9)];P(xGSP,FS+'gasp-1',-12,1.6,0,cut=6)
    # after it
    def lauf(a,b,s=3.3,db=-15,nm=IM+'footstep_concrete_00%d',r=1.4):
        [P(a+i*s,nm%(i%5),db,r+.05*(i%2),-.15) for i in range(int((b-a)/s))];[P(a+1+i*s,'squeak_%d'%(1+i%4),db-6,2.1+.1*(i%2),.3,cut=2) for i in range(int((b-a)/s))]
    lauf(xK1,xK2);[P(xK1+4+i*15,OG+'whoosh-2',-13,.7,.5-.4*i) for i in range(3)];lauf(xK2,xK3,3.3,-13,IM+'impactGlass_light_00%d',1.6);P(xK2,OG+'ding-2',-20,1.2,0,cut=12);[P(xK3+i*3,IM+'impactPlate_light_00%d'%(i%5) if 0 else IM+'impactWood_light_00%d'%(i%5),-11,1.+.09*i,-.5+.1*i) for i in range(11)];[P(xK3+1+i*3,'boing_%d'%(1+i%3),-23,1.4+.05*i,-.4+.1*i,cut=4) for i in range(10)]
    P(xK4+2,'skid_1',-15,1.3,-.5,cut=6);[P(xLOOK4-6+i*3,'squeak_1',-25,2.2+.1*(i%3),-.2+.15*i,cut=2) for i in range(5)];P(xLOOK4+8,'gulp_2',-18,1.7,.3,cut=4);P(xTAIL-4,'pop_3',-15,1.6,.3);P(xTAIL,FS+'gasp-1',-14,1.7,-.4,cut=5);lauf(xRUN4,xARR);P(xARR,'skid_1',-14,1.3,0,cut=6);[P(xARR+3+i*4,OG+'breath-2',-15,1.4,0,cut=4) for i in range(3)]
    P(xM1,IM+'impactWood_medium_001',-16,1.,0);[P(xM1+2+i*6,'balloon_squeak',-19,.45,.1,cut=5) for i in range(2)];P(xOPB,RP+'creak1',-13,1.3,.1,cut=9);P(xN1,RP+'creak3',-11,.6,0,cut=10);bed(OG+'portal-1',xN1+4,xN2,-15,.7,.2,.1,40);P(xN2,RP+'creak3',-10,.45,0,cut=14)
    [P(f,OG+'whoosh-1',-20,.55,0,cut=8) for f in(xUP1,xDN1,xUP2,xDN2)];[P(f,OG+'whoosh-5',-23,1.4,0,cut=3) for f in(xUP1,xDN1,xUP2,xDN2)];P(xPO,OG+'whoosh-1',-7,.6,0);P(xHIT,'boing_1',-7,.7,0,cut=12);P(xHIT,IM+'impactPunch_medium_000',-5,.9,0);P(xHIT+2,FS+'gasp-2',-14,1.6,0,cut=6);[P(xRUB+i*4,RP+'cloth2',-22,1.6,0,cut=3) for i in range(4)];[P(xRUB+1+i*4,RP+'cloth2',-22,.6,0,cut=5) for i in range(4)]
    P(xP1+3,OG+'ding-1',-14,1.3,0,cut=12);P(xREACH,OG+'whoosh-1',-9,.6,0);P(xGRAB,'squeak_4',-11,.8,0,cut=6);P(xLIFT,OG+'whoosh-1',-6,.7,0);P(xLIFT,'slide_up_long',-13,.8,0,cut=26);P(xLIFT+4,FS+'gasp-2',-15,1.5,0,cut=8);bed(OG+'wind-4',xLIFT,xQ1,-18,1.3,.2,.1)
    snap(xQ1+2,-12,1.2);[P(xQ1+3+i*4,OG+'plastic-%d'%(1+i%4),-15,1.1,0,cut=4) for i in range(3)];P(xOUT+4,'suck_pop_01',-3,.7,0);P(xLAND,IM+'impactWood_heavy_001',-6,1.,0);P(xLAND+1,'boing_2',-15,1.1,0,cut=8);P(xPULL,'suck_pop_01',-9,1.4,.1);snap(xPULL+3,-7);P(xLAND+4,'squeak_1',-20,2.1,0,cut=3)
    # much better
    bed(OG+'splash-1',xR1-14,xR1+4,-13,1.1,.1,.2,30,.4);P(xDOO,RP+'creak2',-10,1.2,.4,cut=7);[P(xDOO+4+i*8.7,IM+'footstep_wood_00%d'%(i%5),-12,1.2,.4-.08*i) for i in range(4)];P(xTAKE,OG+'plastic-2',-13,1.1,0);[P(xGLV+3+i*4,'squeak_1',-20,2.2+.1*i,0,cut=2) for i in range(2)];P(xGLV+11,'boing_3',-14,1.5,.2,cut=8);P(xS1+5,'suck_pop_01',-12,1.6,.1)
    [P(xS1+i*4.5,OG+'plastic-%d'%(1+i%4),-14,.9+.1*(i%3),.1,cut=4) for i in range(11)];[P(xS1+2+i*9,OG+'dishes-%d'%(1+i%4),-17,1.2,.1,cut=5) for i in range(5)];P(xPIA,OG+'whoosh-1',-9,.9,.3);P(xPIA+11,IM+'impactWood_heavy_003',-3,.7,.5);P(xPIA+11,OG+'ground_slam-1',-8,.9,.5);P(xUMB,OG+'whoosh-2',-10,1.3,.3);P(xUMB+4,OG+'wing_flap-1',-13,.8,.3,cut=7);P(xCOWT,OG+'whoosh-1',-10,.8,.4);P(xCOWT+2,OG+'cow-1',-8,1.05,.5,cut=20);P(xCOWT+11,IM+'impactSoft_heavy_000',-5,.7,.6);P(xLOL,'suck_pop_01',-9,1.5,.1);P(xLOL,OG+'ding-1',-14,1.5,.1,cut=14);P(xGIV,'pop_1',-18,1.5,0)
    P(xT1,OG+'whoosh-5',-16,.8,.1);[P(xINN+4+i*4,OG+'plastic-%d'%(1+i%4),-13,.8,.1,cut=4) for i in range(6)];P(xINN+6,'rubber_stretch_01',-14,.7,.1,cut=14);P(xINN+30,'slide_down',-12,1.4,.1,cut=8);P(xPLOP,'suck_pop_01',-2,.6,.1);P(xPLOP,'pop_4',-6,.7,.1);[P(xPLOP+3+i*2,'pop_1',-19,1.7+.1*i,.1,cut=2) for i in range(4)]
    [lick(f) for f in(xLIK+4,xLIK+11)];P(xU1+5,OG+'cow-1',-22,1.,.6,cut=14);P(xLKU,OG+'whoosh-5',-25,1.,0);P(xWAV2-7,OG+'whoosh-1',-8,.5,-.2);[P(xWAV2+3+i*6,OG+'whoosh-1',-16,.7,-.2,cut=6) for i in range(3)];P(xWAV2+8,OG+'laugh-2',-19,1.8,0,cut=12)
    P(xV1,RP+'creak3',-10,.6,0,cut=9);snap(xSHUT,-6,.7);P(xSHUT,OG+'ground_slam-2',-10,.8,0);P(xBRP,FS+'burp-1',-8,.8,0,cut=11)
    c=[0,xB,xPLP,xC1,xD1,xHND,xE1,xINS,xF1,xG1,xH1,xGON,xI1,xJ1,xWID,xK1,xK2,xK3,xK4,xRUN4,xARR,xN1,xN2,xO1,xRUB,xP1,xLIFT,xQ1,xLAND,xR1,xSUS,xS1,xT1,xU1,xWAV2,xSHUT,N];nm='wait aunt bag dash noise steal look eye feel hand lean alone fall land world run mirror comb hide run2 bench droste two poke rub idea lift out sit better sus rummage gone alone2 wave snap'.split();lv=[-21,-19,-21,-19.5,-23,-21,-24,-20,-22,-17.5,-21,-24,-18,-22,-17.5,-17.5,-18,-18.5,-23,-17.5,-23,-20,-21.5,-20,-24,-20.5,-16.5,-20,-24,-19,-24,-19,-19.5,-22.5,-18,-24]
    assert len(nm)==len(lv)==len(c)-1,(len(nm),len(lv),len(c));k.fx*=2.;k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
