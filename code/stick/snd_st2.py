"""snd_st2.py: Stickup 2, Mind the Mole. Above, a wedding with a clarinet. Below, a bass that digs, and two notes that mean: please step in. python3 snd_st2.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/stick']
from snd_kit import *
import st2 as T2
for _n in dir(T2):
    if _n.isupper() or (_n[:1].isupper() and _n.endswith('_')): globals()['x'+_n]=getattr(T2,_n)
OG='opengameart/';IM='impact-sounds/';RP='rpg-audio/';FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/';N=xEND
from math import sin
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k):
    if p=='r': return p
    m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
sys.path.insert(0,'/home/claude/show/stick');import snd_st1 as S1S
TH,HR,CH=S1S.TH,S1S.HR,S1S.CH
WAL=['E5 r G#5 B5 r A5','G#5 r F5 E5 r r','F5 r A5 C6 r B5','B5 A5 G#5 F5 r r'];WH=['E','E','F','E']
DIGB='E1 E1 r E2 F1 r E1 r G1 G1 r G2 F1 r E1 r'.split()
def music():
    b=Band('st2',N);n,seq,ch=b.n,b.seq,b.ch
    def waltz(a,e,s=2.6,v=74,lead='cl',k=0,g=1,bar=0):
        i=0
        while a+i*6*s<e-1:
            f=a+i*6*s;B_=(i+bar)%4;r5,r2,c=CH[WH[B_]];[n(lead,f+j*s,s*1.1,up(p,k),v) for j,p in enumerate(WAL[B_].split()) if p!='r' and f+j*s<e-1];g and n('ub',f,s*3,up(r5 if i%2==0 else r2,k),80);[ch('acc',f+j*s,s*1.2,' '.join(up(x,k) for x in c.split()),46) for j in(2,4) if f+j*s<e-1 and g];i+=1
    def ska(*a,**k_): pass
    def dig(a,e,s=3.,k=0,v=96,lead=(),bar=0,dr=1):
        """the mole. always the same way: down"""
        i=0
        while a+i*s<e-1:
            f=a+i*s;p=DIGB[i%16];p!='r' and (n('tu',f,s*.9,up(p,k),v-8),n('eg',f,s*.8,up(p,k+12),v-14),n('ub',f,s,up(p,k+12),v-10))
            if dr: i%4==0 and n('bd',f,4,0,v);i%8==4 and n('sn',f,3,0,v-14);n('jc',f,1.4,0,36 if i%2 else 50);i%8 in(3,6) and n('cng',f,2,0,70)
            if lead:
                j=i+bar*8
                if j%1==0: q=TH[(j//8)%8].split()[j%8];q!='r' and [n(l,f,s*.95,up(q,k-(12 if l in('tb',) else 0)),v-12-(10 if z else 0)) for z,l in enumerate(lead)]
            i+=1
    def hit(f,k=0,v=100,g=1): ch('tp',f,5,' '.join(up(x,k) for x in 'E4 G#4 B4'.split()),v-8);ch('tb',f,5,' '.join(up(x,k) for x in 'E3 B3'.split()),v-6);n('tu',f,6,up('E1',k),v-6);n('bd',f,8,0,v+8);g and n('jc',f,24,0,v-30)
    def bing(f,v=88): n('cel',f,16,'B5',v);n('mar',f,10,'B4',v-6);n('cel',f+6,20,'G#5',v);n('mar',f+6,12,'G#4',v-6)
    # do you take this ring
    waltz(0,xTRE,2.6,74);ch('tr',xTRE,xFLA-xTRE,'E4 G#4',48);[n('xy',xTRE+i*1.6,1.4,('E5','F5')[i%2],46) for i in range(6)];hit(xFLA,1,88,0);seq('oca',xUPT,1.7,'E5 G#5 B5 D6 E6 D6 B5 G#5',58,1.8);[(n('cel',f,8,p,82),n('tri',f,6,0,60)) for f,p in((xT1_,'E6'),(xT2_,'F6'),(xT3_,'G#6'))];seq('cel',xGRT,1.2,'E6 F6 E6 F6 E6 F6',56,2.);[n('cel',xSPIN+i*(2.4-.12*i),3,('E6','D#6')[i%2],54) for i in range(9)];n('cb',xGRT,xDROP-xGRT,'E2',46);seq('kal',xDROP,1.6,'E6 B5 G#5 E5 B4',60,2.6)
    seq('cl',xD,4.6,'E5 F5 E5 D5 C5 B4',62,5.);ch('sl',xD,xKSEE-xD,'A2 E3 C4',50);seq('bn',xARM,4.,'E3 F3',54,3.6);n('cl',xKSEE,6,'C5',46);[n('eg',xKSM+i*1.5,3,p,80) for i,p in enumerate(('E3','G#3','B3'))]
    # not on me
    seq('pz',xE,4.,'E3 F3 G#3 F3 E3',54,3.);n('bn',xCLK,6,'D#3',52);hit(xPUT,0,84,0);n('gong',xHND,30,0,48);seq('tu',xHND,3.,'E2 F2',84,2.8);[n('bn',f,4,p,70) for f,p in((xLKL,'E3'),(xLKR,'F3'))];n('clv',xLKR+5,2,0,46)
    dig(xDIG,xOUTC,2.4,0,86,(),0,1);seq('xy',xBT+12,1.2,'E6 D6 B5',62,1.6);seq('xy',xBNE+9,1.2,'F6 E6 C6',62,1.6);seq('bn',xOUTC,4.,'E3 D#3',60,3.6);ch('tr',xSHK,xFLIT-xSHK,'F4 B4',56);seq('oca',xFLIT,1.5,'E5 G#5 B5 D6 E6 D6 C6 B5 A5 G#5',60,1.8);n('clv',xTHRG,2,0,60);n('cl',xOOPS,6,'G#4',62)
    # please step in
    ska();[n('jc',xG+i*2.4,1.4,0,34+i%2*14) for i in range(int((xHITG-xG)/2.4))];seq('ub',xG,4.8,'E2 B2 E2 F2 E2 B2',76,4.);seq('oca',xG+6,2.2,'E6 D6 C6 D6 C6 B5 C6 B5 A5',46,2.4);hit(xHITG,0,90,0);ch('tr',xH,xSNO-xH,'E3 F3 B3',66);seq('eg',xWAV,1.6,'E2 F2 G#2 A2 B2 C3 D3',76,1.8);n('gong',xWAV,50,0,60);seq('sax' if 0 else 'bn',xSNO,1.6,'E2 F2 G#2 A2 B2 D3 E3',84,2.);[n('mar',xEYS+i,6,p,82) for i,p in enumerate(('E4','B4'))];[(n('tu',f,6,p,100),n('bd',f,6,0,90)) for f,p in((xP1_,'E1'),(xP2_,'F1'))];seq('fl',xSNF+2,2.,'E5 F5 E5 F5 E5',50,1.6)
    bing(xOPI);seq('pz',xINI-6,3.6,'E3 G#3 B3 G#3 F3 A3 C4 A3',52,3.);dig(xJ+4,xK,3.,0,94,(),0)
    dig(xK,xL,3.,0,100,('cl','tp'),0)
    # visiting
    seq('acc',xL,3.6,'E5 F5 E5 D5 C5',52,3.6);n('vn',xL+2,16,'B5',44);ch('tr',xRUM,xBRK-xRUM,'E2 F2 B2',66);hit(xBRK,0,108);bing(xOPL);seq('pz',xWLK,3.6,'E3 r F3 r G#3 r',56,3.);n('clv',xINL,2,0,50);dig(xCLL,xM,3.,0,96)
    ch('sl',xM,xBRKM-xM,'E3 B3 G#4',56);n('sr' if 0 else 'vn',xM,60,'E6',60);ch('ch',xM,40,'E4 G#4 B4',50);hit(xBRKM,0,108);bing(xOPM);seq('vn',xOPM+6,4.,'E6 F6 E6 D6',64,4.4);ch('sl',xBRKM+6,30,'A3 C4 E4',50);dig(xOFM-2,xN,3.,2,98)
    n('kal',xN,10,'E5',44);hit(xBRKN,2,108);[n('xy',xBRKN+3+i*1.2,1.2,('B5','C6','A5','D6','G#5','E6')[i%6],62) for i in range(9)];bing(xOPN_-3);[n('xy',xOPN_+i*1.,1.,('E6','C6','D6','B5','C6','A5','B5','G#5')[i%8],68) for i in range(14)];dig(xOFN-1,xO,3.,2,98)
    # nobody looks at anybody
    [ (n('ub',xO+i*7,6,('E2','B2','A2','B2')[i%4],74),n('shk',xO+i*7+3.5,1.4,0,44),n('jc',xO+i*7,1.4,0,34)) for i in range(7)];seq('acc',xO+1,3.5,'E4 G#4 F4 E4 F4 G#4 A4 G#4 F4 E4 F4 E4',50,3.4);seq('vn',xO+4,7.,'E5 F5 E5 G#5',42,7.)
    # down
    dig(xP,xQ,2.7,3,104,('cl','tp'),4);seq('hp',xJMP,.8,'E6 C6 A5 F5 D5 B4 G#4 E4 C4 A3',74,2.);dig(xQ,xR-2,2.5,3,104,('eg','cl'),0);[n('vn',xQ+i*1.25,1.3,('E6','F6','G#6','F6')[i%4],50) for i in range(22)]
    # home
    seq('tu',xR,5.4,'E2 F2 G#2 F2 E2',76,5.);seq('bn',xCUR,6.,'E3 D3 C3',62,6.);ch('sl',xSLP-4,xT-xSLP+4,'E2 B2 G#3',44);seq('kal',xSLP,6.,'E5 r B4 r',46,8.);seq('xy',xLANDK,1.1,'B5 E6 C6 G#5 D6 A5 F5 E5',62,1.2);bing(xOPR,64);n('pz',xLKO,4,'F4',52);n('pz',xLKO+4,4,'E4',50)
    seq('cel',xS,2.,'E6 G#6 B6 G#6 E6',46,3.);[n('cel',xMANY+i*1.,2,('E6','F6','G#6','A6','B6')[i%5],44) for i in range(10)];n('cl',xMANY+8,7,'D#5',52);n('clv',xLCAT+4,2,0,44);n('cel',xSPK,20,'B6',68);n('cel',xSPK+3,20,'E7',62);ch('ch',xSPK,14,'E4 G#4 B4',46)
    seq('pz',xT,4.,'E4 F4 G#4 A4',46,3.);ch('tr',xTIP+4,xHUG-xTIP-4,'B4 D#5',42);n('bn',xHUG,8,'E2',66);n('pzb',xHUG,6,'E2',72);n('clv',xHUG+8,2,0,40);seq('cl',xHUG+12,5.,'E5 F5 G#5 A5 B5',50,5.);ch('sl',xHUG+10,xWAKE-xHUG-10,'A2 E3 C#4',46);n('cel',xTAKE+4,12,'E6',58);seq('cl',xSTK_,4.6,'A5 G#5 F5 E5',50,5.);ch('sl',xPAT,xWAKE-xPAT,'E3 B3 G#4',50);seq('kal',xPAT+2,5.,'E5 G#5 B5',54,7.)
    n('bn',xWAKE+4,8,'E3',58);[n('eg',xUPP+i*1.4,3,p,84) for i,p in enumerate(('E3','G#3','B3'))];ch('eg',xUPP+5,7,'E3 B3 E4',86)
    # up
    seq('cl',xU,4.4,'E5 D5',50,4.6);ch('tr',xRUMU,xBOOM-xRUMU,'E2 F2 B2 E3',76);n('tim',xRUMU,10,'E2',72);hit(xBOOM,0,120);n('gong',xBOOM,60,0,80);seq('hp',xBOOM,.8,'E3 G#3 B3 E4 G#4 B4 E5 G#5 B5 E6 G#6 B6',86,2.);hit(xLANDU+6,0,108,0);bing(xOPU,96)
    seq('pz',xWALK,3.2,'E3 G#3 B3 G#3 F3 A3 C4 A3',58,3.);seq('hp',xSLDK,.9,'B5 G#5 E5 B4 G#4 E4',62,2.);ch('sl',xGIVE,xV-xGIVE,'A2 E3 C#4 A4',58);seq('cl',xGIVE,3.6,'A4 C#5 E5 A5',66,4.);n('cel',xONF,20,'A6',72);n('cel',xONF+2,20,'E7',66);seq('hp',xONF,1.,'A4 C#5 E5 A5 C#6 E6 A6',68,5.);n('tri',xONF,16,0,66)
    waltz(xV,xCLIK,2.33,96,'cl',5);waltz(xV,xCLIK,2.33,80,'tp',5,0);[n('bd',xV+i*7,4,0,80) for i in range(4)];hit(xCLIK,5,104);[n('kal',xCLIK+6+i*4,10,p,50) for i,p in enumerate(('A5','E5','C#6','A5','E6'))]
    seq('acc',xW1,5.2,'E4 G#4 F4 E4 D4 E4',52,5.6);seq('tu',xW1,10.4,'E2 F2 E2',56,8.);[n('pz',xW2+4+i*4,3,p,56) for i,p in enumerate(('B4','G#4','F4'))];n('clv',xHOLE,2,0,50);n('cl',xHOLE+2,6,'F4',50);seq('kal',xWAVEK,4.,'E5 G#5 B5 E6',56,7.)
    [n('pz',xDRAW+i*2.2,2,p,60) for i,p in enumerate('E3 F3 G#3 F3 D3 E3 G#3 A3 B3 C4 D4'.split())];n('cel',xSTA,14,'B5',72);n('cel',xSTA+4,16,'E6',72)
    n('cb',xY,14,'E2',44);seq('tu',xY,5.,'E1 F1 E1',70,4.);bing(xNPOP+4,96);hit(xEND-6,0,84,0)
    b.save()
def mix():
    k=Kit('st2',N);P=k.P
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L_=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L_,fi=(fi if f==a else .3),fo=(fo if f+L_>=b else .5));f+=seg
    st=lambda f,g=-16,r=1.2,p=0.,m='concrete':P(f,IM+'footstep_%s_00%d'%(m,int(f*3)%5),g,r,p,cut=4)
    town=lambda a,b,g=-26:(bed(OG+'forest-2',a,b,g-3,1.),[P(f,OG+'bird-%d'%(1+(f//23)%5),g+4,1.+.05*(f%5),.6-.3*((f//23)%5),cut=9) for f in range(a+5,b-6,23)])
    town(0,xG);town(xP,xQ,-30);town(xU,xBOOM,-29);town(xOPU,xX,-27)
    dirtl=lambda a,b,g=-11:(bed('rumble_2',a,b,g,.8,.06,.06,40),[P(f,OG+'dig-1',g+1,.8+.1*(f%3),.2*sin(f),cut=5) for f in range(a,b,6)],[P(f+3,IM+'impactMining_00%d'%(f%5),g-5,.9+.1*(f%4),.2,cut=3) for f in range(a,b,6)])
    def bang_(f,p=0.): P(f,OG+'ground_slam-%d'%(1+f%4),1,.7,p);P(f,'crash_%d'%(1+f%4),-7,.8,p,cut=16);P(f,IM+'impactPlank_medium_00%d'%(f%5),-2,.7,p);[P(f+4+i*2,IM+'impactMining_00%d'%(i%5),-13-i,1.2,p+.3-.2*i,cut=3) for i in range(5)]
    def doors(f,g=-9): P(f,OG+'hiss-2',g,1.5,0,cut=7);P(f+4,IM+'impactMetal_medium_001',g-7,1.2,0,cut=4)
    P(xC2+2,OG+'camera-1',-14,1.2,-.4,cut=5);[P(xTRE+i*2.4,'teeth_%d'%(1+i%4),-22,1.4,0,cut=2) for i in range(4)];P(xFLA,OG+'camera-2',-3,1.,-.5,cut=8);P(xFLA+1,FS+'gasp-1',-10,1.,.0,cut=5);P(xUPT,OG+'whoosh-3',-14,1.6,.1);[P(f,IM+'impactMetal_light_00%d'%i,g,2.,0,cut=9) for i,(f,g) in enumerate(((xT1_,-6),(xT2_,-9),(xT3_,-12)))];bed(IF+'scratch_001',xT3_,xGRT,-24,1.5,.05,.05,20);[P(xSPIN+i*(2.2-.1*i),IM+'impactMetal_light_003',-17,2.2+.05*i,0,cut=2) for i in range(9)];P(xDROP+1,IM+'impactMetal_light_000',-10,1.8,0,cut=12);[P(xDROP+4+i*4,IM+'impactMetal_light_00%d'%(i%5),-17-i*2,1.6-.1*i,0,cut=10) for i in range(4)]
    P(xD,IM+'impactSoft_heavy_001',-13,1.,-.2,cut=5);[P(xCRY+i*7,FS+'gasp-2',-13,1.5+.1*(i%2),.2,cut=6) for i in range(3)];[P(xARM+i*5,IM+'impactMetal_light_004',-17,.9,-.3,cut=4) for i in range(3)];P(xKSM+3,'pop_1',-13,1.6,.3,cut=2)
    P(xE+1,RP+'cloth2',-14,1.2,-.2,cut=5);P(xE+3,'paper_1',-13,1.5,0,cut=5);P(xCLK,OG+'cat-1',-13,.8,.2,cut=8);P(xPUT,OG+'slap-1',-3,1.1,.1,cut=5);P(xPUT,OG+'magic-4',-11,1.1,.1,cut=14);P(xHND,'pop_2',-3,.8,.1,cut=3);P(xHND+2,'pop_2',-4,.7,.2,cut=3);[P(f,IM+'impactSoft_medium_002',-13,.9,.2,cut=4) for f in(xLKL,xLKL+7,xLKR,xLKR+7)];P(xLKR+8,OG+'cat-2',-14,1.,.2,cut=9)
    [P(f,OG+'dig-1',-6,1.1+.15*(f%3),.2,cut=4) for f in range(xDIG,xOUTC,4)];bed('rumble_2',xDIG,xOUTC,-15,1.2,.1,.1,40,.2);[(P(f,'pop_3',-9,1.1,.1,cut=3),P(f+1,OG+'whoosh-3',-15,1.4,0)) for f in(xBT,xBNE)];P(xBT+14,IM+'impactSoft_heavy_002',-5,1.,-.3,cut=5);P(xBNE+15,IM+'impactWood_light_002',-10,1.2,-.3,cut=5);P(xOUTC,'pop_3',-8,.9,.2,cut=3);P(xOUTC+4,OG+'cat-3',-12,.8,.2,cut=9);[P(xSHK+i*2,RP+'cloth%d'%(1+i%4),-12,1.6,.2,cut=2) for i in range(4)];P(xFLIT,OG+'whip-1',-11,1.2,.1,cut=4);[P(xFLIT+2+i*3,'paper_%d'%(1+i%3),-17,1.7,.1-.1*i,cut=2) for i in range(5)];P(xOOPS,'squeak_2',-16,1.5,-.2,cut=3)
    # under
    bed(OG+'wind-1',xG,xJ,-28,.6);bed('roll_2',xG,xSTOPG,-10,.7,.05,.1,40,-.3);[P(xG+i*4,IM+'impactMetal_medium_00%d'%(i%5),-16,.7,-.4+.1*i,cut=3) for i in range(5)];P(xSTOPG-8,'skid_1',-9,1.2,0,cut=9);P(xSTOPG,OG+'hiss-1',-9,1.,0,cut=9);P(xHITG,OG+'slap-1',-2,.9,.2,cut=5);P(xWAV,OG+'magic-4',-6,.8,0,cut=26);P(xWAV,SF+'forceField_000',-10,.7,0,cut=20);P(xSNO,OG+'squish-1',-3,.7,.2,cut=9);P(xSNO+3,'slide_up',-10,.8,.2,cut=8);[P(xEYS+i*2,'pop_2',-7,1.1+.2*i,.2,cut=2) for i in range(2)];[(P(f,IM+'impactSoft_heavy_00%d'%i,0,.6,.2),P(f,IM+'impactMetal_heavy_001',-6,.6,.2,cut=9)) for i,f in enumerate((xP1_,xP2_))];[P(xSNF+i*2.6,OG+'breath-1',-7,1.7+.1*(i%2),.3,cut=2) for i in range(5)]
    doors(xOPI);[st(xINI-1+i*4,-17,1.1,-.2+.05*i) for i in range(4)];[P(xINI+i*2.4,IM+'impactMetal_light_00%d'%(i%5),-25,1.9,-.1,cut=2) for i in range(5)];P(xINI-4,OG+'page_turn-1',-14,1.,-.1,cut=7);doors(xCLI)
    P(xJ+4,'engine_1',-10,.7,0,cut=16);dirtl(xDIP,xK,-7);P(xDIP,IM+'impactPlank_medium_002',-2,.7,.3);dirtl(xK,xL,-12);[P(xK+4+i*15,'crash_%d'%(1+i%4),-17,1.2,.3*sin(i),cut=9) for i in range(6)];bed('roll_1',xK,xL,-21,1.2,.05,.05,40);[P(xK+10+i*22,FS+'gasp-%d'%(1+i%2),-18,1.1+.1*i,.4,cut=5) for i in range(4)]
    # ding dong
    bed(OG+'bubbles-1',xL,xRUM,-19,1.2,.05,.05,40);[P(f,'drip_%d'%(1+f%3),-17,1.2,.2,cut=3) for f in range(xL+3,xRUM,7)];P(xRUM,OG+'toilet_flush-1',-9,1.4,0,cut=13);bed('rumble_2',xRUM-2,xBRK,-7,.8,.1,.03,40);bang_(xBRK);P(xBRK+2,OG+'splash-2',-7,1.,0);P(xBRK+10,IM+'impactPlate_heavy_001',-3,.6,.4);P(xBRK+3,'squeak_3',-9,1.6,.3,cut=5);P(xLEV,OG+'hiss-1',-10,1.,0,cut=8);doors(xOPL);[st(xWLK+2+i*4,-13,1.4,.2-.05*i,'snow' if 0 else 'carpet') for i in range(5)];[P(xWLK+3+i*4,OG+'splash-5',-21,2.,.2,cut=2) for i in range(5)];P(xINL-3,'squeak_1',-11,1.8,0,cut=3);doors(xCLL);dirtl(xOFL,xM,-8)
    bed('rumble_2',xBRKM-9,xBRKM,-9,.8,.1,.03,40);bang_(xBRKM,-.1);bed(OG+'applause-1',xBRKM+6,xN,-11,1.,.2,.3);doors(xOPM);doors(xINM+7);dirtl(xOFM,xN,-9)
    P(xN,FS+'snore-1',-14,1.1,.5,cut=9);bed('rumble_2',xBRKN-6,xBRKN,-9,.8,.1,.03,40);bang_(xBRKN);[P(xBRKN+2+i*1.4,IM+'impactWood_light_00%d'%(i%5),-10,1.3+.1*(i%4),.3*sin(i),cut=3) for i in range(9)];doors(xOPN_-3);[P(xOPN_+i*.9,IM+'impactWood_light_00%d'%(i%5),-8,1.5+.12*(i%5),.2,cut=2) for i in range(15)];P(xOPN_+20,FS+'snore-1',-15,1.1,.5,cut=10);doors(xOFN-5);dirtl(xOFN,xO,-9)
    bed('roll_2',xO,xP,-20,.6,.05,.05,40);[P(xO+i*8,IM+'impactMetal_medium_00%d'%(i%5),-22,.7,.3*(-1)**i,cut=3) for i in range(6)];P(xSW,OG+'page_turn-2',-9,1.,-.6,cut=8);P(xSW+10,'teeth_1',-15,.8,.6,cut=5);P(xSW+16,'squeak_1',-14,1.8,0,cut=3);[P(xO+6+i*18,'drip_1',-19,1.2,0,cut=3) for i in range(3)]
    bed('roll_1',xP,xJMP,-13,1.2,.05,.05);P(xJMP-1,IM+'impactWood_light_002',-9,1.,0,cut=4);P(xJMP,OG+'whoosh-4',-8,.8,0);P(xJMP+4,OG+'cat-2',-12,1.4,.2,cut=8);bed('roll_1',xQ,xR,-12,.9,.03,.05);bed(OG+'wind-2',xQ,xR,-13,1.1,.05,.1);[P(xQ+i*5,'skid_%d'%(1+i%2),-19,1.4+.1*(i%3),.2,cut=4) for i in range(6)]
    # who sleeps
    bed('roll_2',xR,xCUR,-14,.6,.1,.3,40,-.2);[P(xR+4+i*7,'plate_%d'%(1+i%4),-17,.9,-.2+.1*i,cut=6) for i in range(6)];P(xCUR+4,RP+'creak1',-9,.5,0,cut=12);P(xCUR+10,OG+'breath-2',-8,.5,.2,cut=14);[P(f,FS+'snore-1',-12,.55,.3,cut=24) for f in(xSLP+4,xSLP+34)];P(xLANDK-6,OG+'whoosh-3',-13,1.,-.4);P(xLANDK,'crash_3',-5,1.2,-.4,cut=16);[P(xLANDK+i*2,OG+'cash-1' if i==0 else IM+'impactMetal_light_00%d'%(i%5),-11-i,1.4+.1*i,-.4,cut=6) for i in range(7)];doors(xOPR,-13);P(xLKO,FS+'gasp-2',-17,1.1,.1,cut=5)
    [P(f,IM+'impactMetal_light_00%d'%(f%5),-15,1.9+.05*(f%6),-.2,cut=6) for f in range(xS+2,xMANY+8,2)];P(xLCAT+4,OG+'cat-1',-14,.9,.3,cut=8);[P(f,FS+'snore-1',-11,.55,-.2,cut=22) for f in(xNOS,xTIP-2)];P(xSPK,OG+'ding-2',-15,2.,.3,cut=12)
    [st(xT+2+i*5,-23,1.6,.4,'carpet') for i in range(3)];[P(xTIP+8+i*2,OG+'breath-1',-10,1.8,-.1,cut=2) for i in range(2)];P(xHUG,OG+'whoosh-3',-11,.7,0);P(xHUG+3,IM+'impactSoft_heavy_001',-6,.7,.1);P(xHUG+4,'wheeze_1',-13,1.2,.1,cut=7);P(xHUG+14,OG+'breath-2',-11,.5,-.3,cut=16);P(xTAKE+4,OG+'ding-2',-16,2.2,.1,cut=10);[P(xPAT+8+i*5.2,RP+'cloth2',-18,1.,0,cut=5) for i in range(3)];P(xWAKE-10,OG+'breath-2',-11,.5,-.3,cut=14);[P(xWAKE+i*2,'pop_2',-11,1.2,-.3,cut=2) for i in range(2)];P(xUPP+5,OG+'breath-1',-6,.6,-.3,cut=8)
    # there it is
    [P(xU+3+i*8,FS+'gasp-2',-15,1.5,.2,cut=6) for i in range(1)];bed('rumble_2',xRUMU,xBOOM,-5,.8,.2,.03,40);[P(xRUMU+i*2,IM+'impactGlass_light_00%d'%(i%5),-19,1.,.4*(-1)**i,cut=3) for i in range(5)];bang_(xBOOM,-.1);P(xBOOM,'boom_01',0,.9,0);P(xBOOM+2,OG+'whoosh-4',-5,.6,.1);P(xLANDU,IM+'impactSoft_heavy_001',-3,.6,.2);P(xLANDU+7,OG+'ground_slam-3',-1,.8,0);P(xLANDU+7,IM+'impactMetal_heavy_002',-4,.6,0,cut=14);[P(xLANDU+8+i*3,IM+'impactMining_00%d'%(i%5),-14-i,1.2,-.3+.1*i,cut=3) for i in range(5)];P(xLANDU+10,OG+'hiss-1',-10,.9,0,cut=9);doors(xOPU)
    [st(xWALK+3+i*3.4,-16,1.1+.1*(i%3),-.2*(i%3)) for i in range(13)];P(xSLDK,'slide_down',-9,1.1,.2,cut=8);P(xSLDK+8,'boing_1',-13,1.3,.2,cut=6);P(xGIVE,OG+'ding-2',-15,2.,.3,cut=9);P(xGIVE+3,FS+'gasp-1',-13,1.4,.3,cut=5);P(xONF,OG+'chime-1',-12,1.4,.3,cut=26);bed(OG+'applause-1',xONF+4,xCLIK,-14,1.,.3,.1)
    P(xV+4,OG+'bell-2',-19,1.,0,cut=20);P(xCLIK,OG+'camera-2',-1,1.,0,cut=9);P(xCLIK+2,OG+'magic-2',-18,1.2,0,cut=12);bed(OG+'crickets-1',xW1,xX,-28,1.1);dirtl(xW1+12,xW1+32,-16);P(xW1+30,'pop_3',-10,.8,-.3,cut=3);P(xW2,'paper_1',-13,1.3,.1,cut=6);P(xHOLE+1,FS+'gasp-1',-18,1.5,0,cut=5);P(xWAVEK,OG+'cat-1',-15,1.,.3,cut=8)
    bed(OG+'pencil-1',xDRAW,xSTA,-8,1.,.03,.05,40);P(xSTA,IM+'impactWood_light_000',-9,1.6,.2,cut=3);dirtl(xY,xNPOP,-15);P(xNPOP,'pop_3',-3,.8,0,cut=3);[P(xNPOP+8+i*2.6,OG+'breath-1',-9,1.7,.1,cut=2) for i in range(3)];P(xEND-7,'pop_3',-6,.7,0,cut=3)
    c=[0,xTRE,xFLA,xGRT,xD,xKSEE,xE,xPUT,xDIG,xOUTC,xFLIT,xG,xHITG,xWAV,xI_,xJ,xDIP,xK,xL,xRUM,xBRK,xOPL,xOFL,xM,xBRKM,xOPM,xOFM,xN,xBRKN,xOFN,xO,xP,xQ,xR,xSLP,xLANDK,xOPR,xS,xNOS,xT,xHUG,xPAT,xUPP,xU,xBOOM,xOPU,xGIVE,xV,xCLIK,xW1,xW2,xX,xY,xNPOP,xEND]
    lv=[-23,-26,-19,-25,-25,-23,-24,-19,-18,-22,-20,-22,-18,-17,-23,-20,-16,-15,-23,-19,-13,-20,-16,-21,-13,-18,-16,-26,-13,-16,-22,-16,-15,-23,-25,-20,-23,-24,-26,-26,-23,-23,-19,-20,-12,-18,-20,-17,-18,-24,-24,-22,-22,-18]
    assert len(lv)==len(c)-1,(len(lv),len(c));assert all(b_>a_ for a_,b_ in zip(c,c[1:])),c;k.fx*=2.;k.out([('p%02d'%i,c[i+1]-c[i],lv[i]) for i in range(len(lv))],1.)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
