"""snd_lo2.py: Leftovers 2, First to Move. They sit still, so the music has to do it. python3 snd_lo2.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/left']
from snd_kit import *
from math import sin
import lo2 as T2
for _n in dir(T2):
    if _n.isupper() or (_n[:-1].isupper() and _n.endswith('_')): globals()['x'+_n]=getattr(T2,_n)
N=xEND;OG='opengameart/';IM='impact-sounds/';RP='rpg-audio/';FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/'
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k):
    if p=='r': return p
    m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
HK='C5 r C5 D#5 r C5 F5 r F#5 F5 D#5 C5 r A#4 C5 r'.split();BSS='C2 r r C2 D#2 r F2 F#2 G2 r G1 r A#1 r B1 r'.split()
SN='C3 r D#3 r G3 F#3 r D#3 r C3 r r B2 r C3 r'.split()                # somebody on tiptoe
CH_='C5 E5 G5 E5 A5 G5 E5 C5 D5 F5 B5 A5 G5 E5 D5 r'.split()            # somebody small and very big
def music():
    b=Band('lo2',N);n,seq,ch=b.n,b.seq,b.ch
    def funk(a,e,s=4.2,k=0,v=92,lead=('tp','sax'),dr=True,off=0):
        i=0
        while a+i*s<e-1:
            f=a+i*s;j=(i+off)%16
            if HK[j]!='r' and lead: [n(l,f,min(s*.85,e-f),up(HK[j],k-(0 if q==0 else 5)),v-6*q) for q,l in enumerate(lead)]
            if BSS[j]!='r': n('ub',f,s*1.4,up(BSS[j],k),96)
            if dr: j%8 in(0,3) and n('jk',f,2,0,98);j%8==4 and n('js',f,2,0,92);n('jh',f,1.4,0,58 if j%2 else 42)
            if j%4==2: ch('eg',f,s*.5,' '.join(up(x,k) for x in('G3','A#3','D#4')),66)
            i+=1
    def hit(f,ps='C2 G2 C3 D#3 G3 A#3',v=108,d=6): ch('bs',f,d,ps,v);n('jk',f,4,0,112);n('jc',f,22,0,80)
    def tick(a,e,s=8.,v=54): 
        i=0
        while a+i*s<e: n('clv',a+i*s,2,0,v if i%2 else v+12);i+=1
    def tip(a,e,s=5.2,k=0,v=70,l='bn',j=0):
        f=float(a)
        while f<e-1:
            p=SN[j%16];p!='r' and (n(l,f,s*.6,up(p,k),v),n('pz',f,s*.7,up(p,k+12),v-14));j%4==0 and n('ub',f,s*1.6,up(('C2','G1')[(j//4)%2],k),70);j%4==2 and n('jh',f,1.4,0,40);f+=s;j+=1
    # it smells
    [n('bn',4+i*7,5,p,60) for i,p in enumerate(('C3','B2','A#2'))];n('tu',xBURP,10,'F1',90);n('tbf',xBURP+2,10,'C3',66);seq('cl',xFUM,3.,'C4 C#4 D4 D#4 E4 F4 F#4 G4',56,3.);[(n('xy',f,2,p,72),n('pz',f,4,up(p,-24),66),n('wb',f+5,2,0,66)) for f,p in zip(xN4,('G5','A5','B5','C6'))];ch('tr',xN4[3]+6,xC-xN4[3]-6,'F#3 C4',52)
    n('pz',xC+2,4,'F#4',60);n('pz',xC+8,4,'G4',62);hit(xPT,v=104);funk(xPT+6,xD-1,3.6,0,84,('sax',),True)
    # three, two, one
    [(ch('bs',f,4,p,92),n('tim',f,6,'C2',84),n('jh',f,2,0,60)) for f,p in((xD3,'C3 G3'),(xD2_,'C#3 G#3'),(xD1,'D3 A3'))];ch('tr',xD1+3,xFR1-xD1-3,'D4 A4 C5',70);n('tri',xFR1,14,0,86);n('cel',xFR1,14,'C7',70)
    tick(xE1+8,xE2-2);n('vn',xE2,xSWAT-xE2-1,'B5',50);[n('pz',xE2+2+i*(6-i*.6),3,('B3','C4')[i%2],56+4*i) for i in range(6)];hit(xSWAT,'C2 F#2 C3 F#3',104,5)
    funk(xGOT,xBEG-1,3.6,0,94);[n('tp',xGOT+i*1.4,1.2,p,86) for i,p in enumerate(('G4','C5','D#5','G5'))];n('tbf',xBEG,12,'C3',74);ch('rh',xBEG+3,14,'A#2 F3 G#3 C4',52)
    [(ch('bs',f,3.4,p,98),n('tim',f,4,'C2',90)) for f,p in((xG1+2,'C3 G3'),(xG2,'C#3 G#3'),(xG0,'D3 A3'))];n('tri',xFR2,20,0,90);n('cel',xFR2,18,'C7',76);n('cel',xFR2,18,'G6',66)
    # and nobody does
    tick(xH1+10,xDUSK);seq('hp',xI1,1.4,'C6 B5 G5 F#5 D#5 C5 B4 G4',50,4.);ch('sl',xDUSK,xNIGHT-xDUSK+4,'F3 C4 G#4',50);ch('sl',xNIGHT,xEYS-xNIGHT+4,'C#3 G#3 F4',50);seq('fl',xEYS,2.4,'G5 F#5 G5 A5 G5 F#5 E5 D#5 E5 D5',54,2.2)
    # somebody with a sack
    n('cb',xJ1,xSEEN-xJ1,'C2',54);tip(xRIN,xSEEN-2,5.2,0,72);n('vn',xSEEN,14,'F#6',52);ch('tr',xSEEN,14,'C5 F#5',56);n('pz',xWAVE,3,'C4',60);n('pz',xWAVE+5,3,'C4',56);seq('pz',xPOKE-8,2.2,'C4 D4 E4',56);n('wb',xPOKE,2,0,90);n('xy',xPOKE,3,'C6',84);seq('bn',xGRIN,3,'C3 D#3 F#3',78,3.);n('hh' if 0 else 'jh',xGRIN+9,2,0,66)
    funk(xK1,xKE,3.1,5,88,('cl','bn'));[n('jc',f,10,0,60) for f in(xKL,xKP,xKS,xKF,xKW)];seq('hp',xKT,.9,'G6 F6 D6 C6 A5 G5 F5 D5 C5 A4 G4 F4 D4',66,3.);seq('xy',xKB,.8,'C5 D5 E5 F5 G5 A5 B5 C6 D6 E6 F6 G6 A6',60,1.);hit(xKE-2,'F1 C2 F2 A2 C3',98,5)
    tip(xL1,xSNF,4.,0,66);n('cl',xSNF,8,'F4',56);n('cl',xSNF+4,6,'F#4',58);n('tu',xGRN,12,'C#2',88);n('tbf',xGRN,14,'G2',78);[n('wb',xPAT+i*5.7,2,0,56) for i in range(2)];tip(xTIP,xSIGH,2.6,0,62);ch('rh',xSIGH,14,'F3 G#3 C4 E4',58);n('bn',xSIGH+7,9,'F2',58)
    [n('tb',xPSH+i*5,4,p,72) for i,p in enumerate(('C2','D2','D#2','F2'))];n('cb',xGONEM-4,14,'C2',50);n('oca',xGONEM+1,10,'G5',50)
    # out there
    funk(xN1,xTH1,3.4,7,86,('whs','cl'));[(n('tim',f,14,'C2',a),n('dig',f,14,'C2',a-14),n('bd',f,8,0,a)) for f,a in((xTH1,88),(xTH2,100),(xTH3,114))];ch('tr',xLKU,xHAN-xLKU,'C4 F#4 B4',68);seq('xy',xRUNR,1.1,'C6 B5 A5 G5 F5 E5 D5 C5',66,1.1);ch('tb',xHAN,xLFT-xHAN,'C2 F#2',96);n('gong',xHAN+4,30,0,80);seq('hp',xLFT,1.,'C4 F#4 B4 D5 F5 A5 C6 E6 G6 B6',70,3.)
    # dolls
    def box(a,e,s=3.6,k=0,v=74,j=0):
        f=float(a)
        while f<e-1: p=CH_[j%16];p!='r' and (n('cel',f,s*1.4,up(p,k),v),n('mbx' if 0 else 'kal',f,s*1.2,up(p,k),v-18));j%4==0 and (n('tu',f,s*1.6,up(('C2','G1','D2','G1')[(j//4)%4],k),82),n('bd',f,4,0,62));j%4==2 and ch('pz',f,s,up('E3',k)+' '+up('G3',k),60);f+=s;j+=1
    ch('ch',xO1+4,26,'C4 E4 G4 C5',64);box(xO1+6,xP1,3.6);box(xP1,xKIS,3.2,2,78);seq('vn',xKIS,4,'E5 G5 B5 E6',72,4.);ch('sl',xKIS,xP2-xKIS,'C3 G3 E4 B4',66);n('tri',xKIS,10,0,70);box(xP2,xP3,3.3,5,76,4);seq('hp',xPOUR,1.2,'C6 A5 F5 D5 C5 A4 F4 D4',56,3.);[(n('bn',xP3+i*7,5,('C3','G2')[i%2],66),n('oca',xP3+3.5+i*7,3,('E5','D5')[i%2],54)) for i in range(4)];seq('fl',xP4,1.1,'C5 D5 E5 G5 A5 C6 D6 E6 G6 A6 C7 A6 G6 E6',66,1.4)
    # bedtime
    n('dig',xMOM,xCRY-xMOM,'C2',78);ch('hn',xMOM,8,'C3 F#3',84);ch('hn',xMOM+8,8,'B2 F3',84);[n('tb',xPUT+i*3,3,p,74) for i,p in enumerate(('C3','B2'))];[ch('bs',xCRY+i*5,4.4,p,96) for i,p in enumerate(('C3 F#3 C4','B2 F3 B3','C3 F#3 C4'))];[n('tp',xCRY+i*2.5,2.2,('G5','E5')[i%2],76) for i in range(5)];seq('sl' if 0 else 'hp',xTHR,.8,'C4 E4 G4 C5 E5 G5 C6 E6 G6 C7',76,2.);n('jc',xTHR,18,0,90)
    ch('sl',xR1,xS1-xR1,'F3 C4 A4 E5',64);seq('cel',xR1,2.6,'E6 C6 A5 E6 C6 A5 F5',60,6.);hit(xCRS,'C2 F#2 C3 F#3 A3',112,8);n('bd',xCRS,8,0,116);ch('bs',xLND,6,'C2 G2 C3',104);n('bd',xLND,6,0,108);n('tu',xLND+8,5,'C2',70);n('clv',xLND+15,2,0,60)
    # and so on
    [n('oca',xT1+f,d,p,62) for f,d,p in((0,5,'E5'),(5,5,'D5'),(10,7,'A4'))];ch('sl',xT1,xT2-xT1,'A2 E3 C4',48);[n('cel',xT2+i*3,4,p,60) for i,p in enumerate('E6 B5 G5 E6 B5 G5'.split())];ch('ch',xT2,xT3-xT2,'E4 B4',50);[n('fl',xT3+f,d,p,66) for f,d,p in((0,3,'C6'),(3,3,'D6'),(6,6,'E6'),(13,3,'G6'))];ch('hp',xT3,16,'C4 E4 G4 C5',60);tick(xT4,xU1,7.,50)
    # enough
    n('bn',xU1+4,6,'C2',60);n('tu',xUP_,8,'C2',78);seq('pz',xUP_+2,2,'C3 E3 G3',58);n('cel',xEYE,6,'G5',60);n('cl',xYWN,12,'C4',62);n('cl',xYWN+4,10,'G4',58);n('pz',xLKT,4,'F#3',60);n('pz',xSNF2,4,'G3',56);n('tbf',xPFU,14,'C3',84);n('wb',xPFU,2,0,70);n('pz',xCAS+3,4,'C3',58)
    for i in range(int((xWVE-2-xWLK)/5.06)): f=xWLK+i*5.06;n('tu',f,3.6,('C2','G1','D#2','D2','C2','A#1')[i%6],84);n('js' if i%2 else 'jk',f,2,0,60);n('jh',f+2.5,1.4,0,46);i%2==0 and n('sax',f,7,('G4','D#4','C4')[(i//2)%3],78)
    n('tp',xWVE,3,'G4',70);n('tp',xWVE+4,7,'C5',74);ch('bs',xCLS,4,'C2 G2',88)
    n('vn',xV1,xHUR-xV1,'C6',46);[n('pz',xV2+i*2.4,2,p,54+4*i) for i,p in enumerate(('C4','D4','E4','F4'))]
    funk(xHUR,xREA,3.3,0,104,('tp','sax'));[n('jc',xHUR+i*13,16,0,96) for i in range(2)];ch('ch',xHUR,xREA-xHUR,'C5 E5 G5',70);n('tri',xREA,10,0,70);n('bn',xREA+6,6,'B2',62);hit(xKNT,v=104);tick(xKNT+7,xW1_,6.,56)
    # he has it nice now
    [n('rh',xW1_+f,8,p,62) for f in(0,8) for p in(('F3','A3','C4','E4') if f==0 else ('A#2','F3','A3','D4'))];[n('sax',xW1_+f,d,p,70) for f,d,p in((0,5,'C5'),(5,3,'A4'),(8,8,'G4'))];n('tub',xBEL,12,'G5',76);n('tub',xBEL+4,12,'E5',74);[n('tu',xOPN+2+i*4,3,p,78) for i,p in enumerate(('C2','G1'))];n('sax',xOPN+3,6,'G4',72);n('tbf',xGR2,16,'C3',86);n('tu',xGR2,14,'C#2',80);n('wb',xSIT,2,0,66);seq('pz',xEND-14,3,'G3 B3 C4',70,3.);n('tu',xEND-7,6,'C2',84);n('jc',xEND-8,8,0,60);b.save()
def mix():
    k=Kit('lo2',N);P=k.P
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L_=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L_,fi=(fi if f==a else .3),fo=(fo if f+L_>=b else .5));f+=seg
    for a,b,d in((xA,xD,-23),(xE1,xF1,-22),(xH1,xEYS,-25),(xEYS,xJ1,-15),(xL1,xSIGH,-21),(xGONEM-6,xN1,-19)): bed(FS+'bee-1',a,b,d,1.7,.1,.1,60,.3)
    P(xBURP,FS+'burp-1',-9,.7,.3,cut=16);P(xBURP-6,'rubber_stretch_01',-17,.7,.3,cut=6);bed(OG+'wind-1',xFUM,xC,-24,1.4,.3,.3);[(P(f-4,OG+'breath-2',-18,1.5+.1*i,.3-.2*i,cut=5),P(f,'squeak_%d'%(1+i),-17,1.3,.3-.2*i,cut=4)) for i,f in enumerate(xN4)]
    P(xC+1,OG+'whoosh-5',-22,1.5,.2);P(xPT-2,OG+'whoosh-3',-12,1.2,0);[P(xPT+i,OG+'slap-1',-13,1.2+.1*i,-.3+.2*i,cut=4) for i in range(3)];[P(xPT+6+i*3,'teeth_%d'%(1+i%4),-22,1.1,0,cut=3) for i in range(5)]
    P(xD,OG+'whoosh-3',-12,.9,-.1);[P(f,'pop_%d'%(1+i),-12,1.+.15*i,-.1) for i,f in enumerate((xD3,xD2_,xD1))];P(xFR1,IF+'click_003',-7,.8,0);P(xFR1,OG+'camera-1' if 0 else IM+'impactGlass_light_001',-14,1.6,0)
    P(xFLYON,'pop_1',-24,2.,.4);[P(xE2+6+i*5,OG+'breath-2',-27,1.8,.3,cut=3) for i in range(3)];P(xE2+8,'rubber_stretch_01',-19,1.5,.3,cut=12);P(xSWAT-2,OG+'whoosh-3',-10,1.4,.3);P(xSWAT,OG+'slap-1',-9,1.,.3,cut=7);P(xSWAT,OG+'clap-1',-8,1.,.3)
    P(xGOT,OG+'laugh-1',-13,1.35,-.3,cut=18,fo=.3);P(xGOT+2,OG+'laugh-2',-15,1.5,-.1,cut=16,fo=.3);P(xGOT,OG+'whoosh-3',-14,1.3);P(xBEG+4,OG+'breath-1',-15,1.3,-.1,cut=10)
    [P(f,'pop_%d'%(1+i),-11,1.+.15*i,0) for i,f in enumerate((xG1+3,xG2,xG0))];P(xFR2,IF+'click_003',-6,.7,0);P(xFR2,IM+'impactGlass_light_001',-13,1.5,0)
    P(xI1,'squeak_1',-26,2.,-.3,cut=4);[P(xI1+i*3,IF+'tick_001' if 0 else OG+'clock_tick-2',-21,1.2+.05*i,0,cut=2) for i in range(10)];bed(OG+'crickets-1',xNIGHT,xM1+8,-31,1.,.4,.4)
    # somebody
    P(xDOPEN-2,RP+'metalLatch',-13,1.3,-.5);P(xDOPEN,RP+'creak1',-9,1.1,-.5,cut=12);[P(xRIN+i*6.5,'squeak_%d'%(1+i%4),-20,.9+.1*(i%2),-.4,cut=3) for i in range(4)];P(xSEEN,FS+'gasp-1',-13,1.4,-.3,cut=7);P(xWAVE+1,OG+'whoosh-5',-22,1.4,-.2);P(xWAVE+6,OG+'whoosh-5',-22,1.6,-.2);P(xPOKE-8,'boing_2',-17,1.4,-.2,cut=7);P(xPOKE-1,IM+'impactSoft_medium_001',-12,1.,-.2);P(xPOKE,'balloon_squeak',-8,1.1,-.1,cut=7);P(xPOKE,FS+'trumpet-1',-15,1.5,-.1,cut=5);P(xGRIN,OG+'laugh-2',-18,1.9,-.2,cut=11);[P(xGRIN+4+i*2,RP+'cloth2',-24,1.8,-.2,cut=2) for i in range(4)]
    for i,f in enumerate((xKL,xKP,xKS,xKF,xKW)): P(f-5,OG+'whoosh-%d'%(1+i%4),-11,1.3,(-.2,.3,.5,.6,-.1)[i]);P(f,'pop_%d'%(1+i%4),-8,.8+.08*i,0);P(f+1,(IM+'impactGlass_medium_001',IM+'impactWood_medium_001',OG+'dishes-2',IM+'impactMetal_heavy_001',IM+'impactGlass_heavy_001')[i],-10,1.,.2,cut=9)
    P(xKT,OG+'paper-3',-6,.8,0);[P(xKT+i*3,OG+'paper-%d'%(1+i%4),-8,.7+.05*i,.5-.25*i) for i in range(5)];[P(xKB+i*1.4,IM+'impactWood_light_00%d'%(i%5),-9,.9+.06*i,-.6+.13*i,cut=4) for i in range(9)];P(xKE-3,IM+'impactPlank_medium_002',-7,.8,.5)
    [P(xSNF+i*2,OG+'breath-2',-16,1.8,.2,cut=2.5) for i in range(3)];P(xGRN,'balloon_squeak',-11,.7,.2,cut=9);P(xGRN+3,FS+'gasp-2',-15,1.2,.2,cut=8);[P(xPAT+i*5.7,IM+'impactSoft_medium_00%d'%i,-13,1.2,.2,cut=4) for i in range(2)];[P(xTIP+i*4,'squeak_%d'%(1+i%4),-22,1.2,.1,cut=3) for i in range(3)];P(xSIGH+6,OG+'breath-1',-12,.9,0,cut=12)
    bed('skid_1',xPSH,xPSH+6,-15,.7,.1,.1,12);[P(xPSH+i*4,RP+'creak%d'%(1+i%3),-14,.8,-.2-.1*i,cut=6) for i in range(5)];P(xGONEM-2,IM+'impactWood_heavy_001',-15,.9,-.8)
    # out there
    bed(OG+'traffic-1' if 0 else OG+'wind-1',xN1,xO1,-27,1.,.1,.2);[P(xN1+i*4,'squeak_%d'%(1+i%4),-21,1.6+.1*(i%2),0,cut=3) for i in range(15)];P(xOCT,'squeak_4',-15,1.,.2,cut=5);P(xOCT+6,'squeak_4',-15,1.1,.2,cut=5);P(xPIG,OG+'wing_flap-1',-14,1.3,.3,cut=7);P(xPIG+8,'pop_1',-22,1.6,.2)
    [(P(f,OG+'ground_slam-%d'%(1+i),-10+3*i,.6,0),P(f,'rumble_1',-13+3*i,.7,0,cut=12),P(f+1,OG+'dishes-%d'%(1+i),-17+2*i,1.2,.3,cut=6)) for i,f in enumerate((xTH1,xTH2,xTH3))];P(xLKU,FS+'gasp-1',-13,1.4,.3,cut=8);P(xRUNR,'zip_1' if 0 else OG+'whoosh-2',-9,1.3,.5);[P(xRUNR+i*2.6,IM+'footstep_concrete_00%d'%(i%5),-14-i,1.4,.4+.06*i) for i in range(8)];P(xHAN,OG+'whoosh-1',-6,.5,0);P(xHAN+8,OG+'ground_slam-2',-9,.8,0);P(xHAN+8,'rubber_stretch_01',-12,.6,0,cut=9);P(xLFT,OG+'whoosh-1',-7,.7,0);P(xLFT+2,'slide_up',-15,.8,0,cut=12)
    # dolls
    P(xO1+4,OG+'laugh-1',-8,.55,.2,cut=30,fo=.4);P(xO1+4,'rumble_1',-15,.6,0,cut=20);P(xO1+26,'gulp_1',-13,.6,.2,cut=8);P(xKIS,IF+'confirmation_001' if 0 else 'suck_pop_01',-6,1.,0);[P(xKIS+2+i*5.7,'suck_pop_01',-12,1.2+.1*i,0,cut=4) for i in range(3)];P(xPOUR-6,OG+'whoosh-4',-15,.8,.2);bed(OG+'water_pour-1' if 0 else OG+'splash-1',xPOUR,xP3-2,-13,1.4,.05,.1,18,.3);[P(xP2+3+i*7,IM+'impactGlass_light_00%d'%i,-20,1.6,-.4+.25*i,cut=4) for i in range(4)]
    [P(xP3+2+i*7,'suck_plunger_01' if 0 else 'suck_pop_01',-9,.7,-.1,cut=6) for i in range(3)];[P(xP3+5+i*7,'gulp_%d'%(1+i),-13,.8,-.1,cut=5) for i in range(3)];P(xP4,OG+'airplane-1',-10,1.5,0,cut=16);P(xP4+4,OG+'laugh-2',-14,.7,0,cut=12)
    P(xMOM,'rumble_1',-9,.5,.4,cut=22);P(xMOM,OG+'whoosh-1',-9,.45,.5);P(xPUT,'gulp_2',-14,.6,.1,cut=6);[P(xCRY+i*5,FS+'trumpet-1',-9,.62-.04*i,.1,cut=6) for i in range(3)];bed(OG+'splash-1',xCRY,xR1,-15,.9,.05,.1,20);P(xTHR,OG+'whoosh-1',-5,.8,0);P(xTHR+1,'whistle_fall',-14,1.6,0,cut=9);bed(OG+'wind-2',xR1,xS1,-22,1.2,.05,.05);P(xR1,'slide_up_long',-17,1.2,0,cut=9);P(xR1+9,'slide_down',-15,1.2,0,cut=9)
    P(xCRS,OG+'ground_slam-3',-3,1.,.5);P(xCRS,IM+'impactPlank_medium_000',-5,.7,.5);P(xCRS,IM+'impactMining_000' if 0 else IM+'impactWood_heavy_003',-5,.7,.5);[P(xCRS+5+i*2,IM+'impactWood_light_00%d'%(i%5),-14,.6+.05*i,.5) for i in range(7)];P(xLND,OG+'ground_slam-2',-5,1.,-.1);P(xLND,'boing_1',-11,.8,-.1,cut=10);P(xLND+8,RP+'creak3',-13,1.,-.1,cut=8);[P(xT1+4+i*4,OG+'leaves-%d'%(1+i%5),-16,1.3,.3-.2*i,cut=5) for i in range(3)];bed(OG+'wind-3',xT1-4,xT3,-20,1.,.2,.2);P(xT3+5,FS+'owl-1' if 0 else 'squeak_1',-20,2.2,0,cut=3);[P(xT3+6+i*4,'squeak_1',-19,2.4+.1*(i%2),0,cut=2) for i in range(3)]
    P(xU1+3,OG+'plastic-1',-10,.8,.3);P(xU1+8,OG+'plastic-2',-9,.7,.3);P(xUP_,'rubber_stretch_01',-10,.7,.3,cut=8);P(xUP_,OG+'plastic-3',-9,.8,.3);[P(xEYE+i,'pop_%d'%(1+i),-15,1.5,.3) for i in range(2)];P(xYWN,OG+'breath-3',-8,.55,.3,cut=16);P(xLKT,OG+'plastic-4',-15,1.,.3);[P(xSNF2+i*3,OG+'breath-2',-15,1.2,.3,cut=3) for i in range(2)];P(xPFU,'balloon_squeak',-13,.8,.3,cut=6);P(xPFU+2,OG+'breath-1',-10,.7,.3,cut=10);P(xCAS+2,RP+'metalLatch',-14,1.2,.4)
    [P(xWLK+i*5.06,OG+'plastic-%d'%(1+i%4),-15,.9+.1*(i%2),.3-.14*i,cut=4) for i in range(6)];P(xWVE-16,RP+'creak1',-11,1.1,-.4,cut=9);P(xWVE+2,'squeak_2',-19,.8,-.4,cut=4);P(xCLS,IM+'impactWood_heavy_000',-6,.9,-.4);P(xCLS,RP+'metalLatch',-13,1.,-.4)
    P(xHUR,OG+'crowd-1',-14,1.3,0,cut=26,fo=.1);P(xHUR,'pop_3',-7,1.,0);[P(xHUR+i*4,'boing_%d'%(1+i%3),-15,1.1+.1*(i%3),-.3+.2*(i%4),cut=6) for i in range(6)];P(xREA,IF+'click_003',-6,.7,0);P(xREA+6,'gulp_1',-14,1.2,0,cut=5);P(xKNT-2,OG+'whoosh-3',-12,1.2);[P(xKNT+i,OG+'slap-1',-13,1.2+.1*i,-.3+.2*i,cut=4) for i in range(3)]
    # and he
    P(xW1_+3,OG+'breath-1',-17,.9,.2,cut=9);P(xW1_+9,'gulp_3',-19,1.4,.2,cut=4);P(xBEL,OG+'ding-1',-10,.9,-.4,cut=14);P(xBEL+4,OG+'ding-1',-11,.75,-.4,cut=14);P(xOPN,RP+'creak1',-11,1.,-.4,cut=8);[P(xOPN+4+i*5,OG+'plastic-%d'%(1+i%4),-14,.9,-.3+.05*i,cut=4) for i in range(4)];P(xGR2,'balloon_squeak',-9,.7,.2,cut=9);P(xGR2,IM+'impactGlass_light_002',-12,1.2,.2);P(xSIT,OG+'plastic-3',-12,1.,0);P(xSIT+4,FS+'burp-1',-8,.75,0,cut=14);P(xEND-9,'pop_2',-10,.7,0)
    c=[0,xB,xC,xPT,xD,xE1,xE2,xF1,xG1,xH1,xEYS,xJ1,xSEEN,xK1,xL1,xSIGH,xN1,xTH1,xHAN,xO1,xP1,xP3,xQ1,xCRY,xR1,xS1,xT1,xU1,xWLK,xV1,xHUR,xREA,xW1_,xGR2,N];nm='smell nose look point count still fly gotcha again nobody eyes tiptoe seen loot stink push street thump hand baby kiss suck bed cry moon crash years bag walk eyes2 yes oops den green'.split();lv=[-22,-20,-23,-17.5,-20,-27,-23,-18,-19.5,-24,-23,-21.5,-23,-17,-21,-22,-18.5,-19,-18,-18,-18,-20,-19.5,-17.5,-20,-19,-23,-22,-18.5,-25,-15.5,-22,-21,-20.5]
    assert len(nm)==len(lv)==len(c)-1,(len(nm),len(lv),len(c));k.fx*=2.;k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
