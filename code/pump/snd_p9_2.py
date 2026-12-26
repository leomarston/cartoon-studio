"""snd_p9_2.py: Pump 9, Last Coin. A waltz for everything that isn't nailed down. python3 snd_p9_2.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/pump']
from snd_kit import *
from math import sin
import p9_2 as T2
for _n in dir(T2):
    if _n.isupper() or (_n[:-1].isupper() and _n.endswith('_')) or _n in('K1_','K2_'): globals()['x'+_n]=getattr(T2,_n)
N=xEND;OG='opengameart/';IM='impact-sounds/';RP='rpg-audio/';FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/'
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k):
    if p=='r': return p
    m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
LZ='E4 r G4 A4 r B4 A4 G4 E4 r r D4 E4 r r r'.split();LB=('E2','B2','A2','B2');LC=('E3 G3 B3 D4','A3 C#4 E4 G4')
WB=('G2','B3 D4 G4'),('D2','C4 D4 F#4'),('E2','B3 E4 G4'),('B2','B3 D4 F#4'),('C2','C4 E4 G4'),('G2','B3 D4 G4'),('A2','C4 E4 A4'),('D2','C4 D4 F#4')
WM='D5 G5 B5 | A5 r F#5 | G5 E5 B4 | D5 r r | E5 G5 C6 | B5 r G5 | A5 B5 C6 | D6 r r'.replace('| ','').split()
def music():
    b=Band('p92',N);n,seq,ch=b.n,b.seq,b.ch
    def lazy(a,e,s=5.,k=0,v=70,j=0):
        t=float(a)
        while t<e-1:
            q=j%16;p=LZ[q];L_=1
            while LZ[(q+L_)%16]=='r' and L_<4: L_+=1
            p!='r' and n('whs',t,s*L_*.85,up(p,k+12),v);q%4==0 and n('ub',t,s*3.4,up(LB[(q//4)%4],k),82);q%8==4 and ch('sg',t,s*3.,' '.join(up(x,k) for x in LC[(q//8)%2].split()),54);n('jh',t,2,0,(44,24,36,28)[q%4]);q%8==0 and n('jk',t,2,0,62);j+=1;t+=s
    def boss_(f,v=62,i='bn',u=5.): [n(i,f+k*u,u*.8,p,v+k*3) for k,p in enumerate(('B2','B2','F3'))];n('clv',f+u*4,2,0,54)
    def waltz(a,e,u=5.,full=0,k=0,j=0):
        t=float(a)
        while t<e-1:
            br=(j//3)%8;q=j%3;B_,C_=WB[br];q==0 and (n('cb',t,u*2,up(B_,k),84),n('pz',t,u,up(B_,k),66));q and ch('sl' if full<2 else 'hn',t,u*.7,' '.join(up(x,k) for x in C_.split()),56+6*full);m=WM[(br*3+q)%24]
            if m!='r': L_=1+(WM[(br*3+q+1)%24]=='r')+(WM[(br*3+q+1)%24]=='r' and WM[(br*3+q+2)%24]=='r');n('vn',t,u*L_*.95,up(m,k),72+6*full);full and n('whs',t,u*L_*.9,up(m,k),58);full>1 and n('tp',t,u*L_*.85,up(m,k-12),70)
            q==0 and n('tri',t,6,0,46);full and q==0 and n('jc' if br%4==0 else 'tim',t,8,0 if br%4==0 else 'G2',56);t+=u;j+=1
    HNG=lambda f,d,v=58:(n('vn',f,d,'E6',v),ch('tr',f,d,'A#5',v-14),n('tub',f,8,'A#4',58))
    # an empty evening
    lazy(4,xPKT);n('bn',xGRM,10,'A#2',46);n('pz',xLKM+2,4,'E4',54);n('pz',xLKM+6,4,'F4',54);n('cl',xMTH,8,'B3',44);n('cel',xCOINU,14,'E6',78);n('cel',xCOINU+3,12,'B6',72);ch('rh',xCOINU,xB-xCOINU+2,'E3 B3 G#4 D#5',66)
    lazy(xB,xTURN-4,4.,2,66);[n('xy',f,2,p,66) for f,p in((xK1_,'C5'),(xK2_,'E5'))]
    for i in range(xHANG-xTURN): n('mar',xTURN+i,1.2,up('E3',i),50+i);i%4==0 and n('tim',xTURN+i,3,'E2',50+i)
    HNG(xHANG,xC-xHANG+4);n('bn',xC+6,8,'E3',50);n('bn',xC+16,12,'D#3',50);[n('clv',f,2,0,50) for f in(xBL1,xBL2)];n('cb',xC,xD-xC,'E2',48)
    # firmly
    [n('pz',xTAP+i*4,3,'E4',62) for i in range(2)];ch('bs',xBONK,5,'E2 B2 E3',90);n('bd',xBONK,5,0,96);seq('sax',xKIK-9,3,'E3 F3 F#3',70,3.);ch('bs',xKIK,6,'E2 G#2 B2 E3',104);n('bd',xKIK,6,0,108);n('jc',xKIK,14,0,60);[n('xy',xHOP+i*3.7,2.4,p,64) for i,p in enumerate('B5 F5 B5 F5 A5 E5 A5'.split())]
    # with a shoulder
    for i in range(int((xOVR-xE_)/4)): t=xE_+i*4.;n('tb',t,3.2,up('E2',i),78);n('cb',t,3.2,up('E2',i),76);n('tim',t,3,'E2',58)
    seq('hp',xOVR+1,.8,'E6 D6 B5 G5 E5 D5 B4 G4',66,6.);ch('bs',xOVR+8,10,'E1 E2 B2 F3',112);n('bd',xOVR+8,8,0,118);n('jc',xOVR+8,22,0,88);n('tu',xFLAT+8,14,'E2',62);n('clv',xLKD+4,2,0,50);[n('tb',xUPA+i*2,2,up('B2',i),64) for i in range(4)];ch('egd',xST_,6,'E3 G#3 B3',74);[n('bn',xST_+4+i*3,3,p,56) for i,p in enumerate(('E3','D#3','D3','C#3'))]
    # the whole place
    ch('tr',xF_,xCR1-xF_,'E3 B3',50);[(ch('bs',f,8,p,96),n('tim',f,8,'E2',90),n('jc',f,16,0,58)) for f,p in((xCR1,'E2 B2 E3'),(xCR2,'F2 C3 F3'),(xCR3,'G2 D3 G3 B3'))];waltz(xCR3+8,xCHK-2,3.4,0,0);HNG(xCHK,xG-xCHK+4,52);n('tbf',xCHK+8,10,'E3',62)
    # lower they could not sit
    ch('rh',xG,14,'E3 G3 B3 D4',56);n('whs',xG+4,8,'E5',60);n('whs',xG+13,9,'D5',58);n('tub',xLKUP+4,18,'E5',68);n('cel',xLKUP+4,16,'E6',74);n('cel',xLKUP+7,14,'B6',68);n('cel',xPNT+4,12,'G#6',64);ch('sl',xLKUP+4,xNO-xLKUP-4,'E3 B3 F#4 G#4',52);n('bn',xNO+1,6,'B2',60);n('bn',xNO+8,7,'F2',60);seq('eg',xYES,5,'E4 G#4 B4 E5',72,5.);ch('ch',xYES+4,xH_-xYES,'E3 B3 E4',56)
    # give me a place to stand
    ch('bs',xH_,xJ1-xH_,'D1 D2 A2',74);n('dig',xH_,xGIV-xH_,'D2',56);[n('hn',xH_+f,d,p,84) for f,d,p in((4,6,'D3'),(10,6,'A3'),(16,8,'D4'))];[(n('tim',f,8,'D2',96),n('jc',f,14,0,52),ch('hn',f,7,p,82)) for f,p in((xJ1,'D3 A3'),(xJ2,'D3 A3 D4'),(xJ3,'E3 B3 E4'))];[n('tim',xJ3+4+i*2,2,'A2',60+i*5) for i in range(12)]
    ch('tp',xGIV,xI_-xGIV,'D4 A4 F#5',98);ch('hn',xGIV,xI_-xGIV,'D3 A3 D4',94);ch('tb',xGIV,xI_-xGIV,'D2 A2 F#3',94);ch('ch',xGIV,xI_-xGIV+2,'D4 F#4 A4 D5',80);n('jc',xGIV,30,0,104);n('gong',xGIV,50,0,72);n('bd',xGIV,8,0,112);seq('hp',xGIV+10,1.4,'D4 F#4 A4 D5 F#5 A5 D6 F#6 A6',70,10.)
    # everywhere
    waltz(xI_,xI4,4.6,1);waltz(xI4,xJ,4.6,0,-5,12);boss_(xI4+10,60);waltz(xJ,xSTILL-5,4.4,2,2);HNG(xSTILL,xK-xSTILL,56);n('tbf',xSTILL+8,12,'E3',60)
    # and back
    seq('hp',xJOFF,1.,'D4 E4 G4 A4 C5 D5 E5 G5',60,5.);n('tu',xBACK+4,6,'D2',80);ch('bs',xBACK+8,8,'D1 D2 A2 D3',104);n('bd',xBACK+8,8,0,112);n('jc',xBACK+8,20,0,76);[n('tu' if i%2 else 'tb',xWOB+i*5,3,p,68-i*6) for i,p in enumerate(('A2','D2','A2','D2'))]
    # company
    [n('clv',xL+4+i*8,2,0,58 if i%2 else 46) for i in range(6)];[n('pz',xWLK+i*6.3,3,p,56) for i,p in enumerate(('E3','B2','E3','B2','G3'))];n('oca',xL+6,8,'B4',50);n('oca',xL+15,10,'F5',50)
    n('vn',xM,xMO1-xM,'B5',38);ch('tr',xMO1,xLANDM-xMO1,'E5 F5',40);seq('whs',xMO1,3.2,'E6 G6 F6 A6 G6 B6',46,3.);n('tri',xLANDM,10,0,64);n('cel',xLANDM,10,'E7',58);n('tim',xLANDM+2,xFALLB-xLANDM-2,'B1',44);n('xy',xCRK,2,'A#5',70);n('xy',xCRK+4,2,'A5',70);seq('hp',xFALLB,1.,'E6 C6 A5 F5 D5 B4',70,4.);n('tub',xTHK,20,'E5',70);n('bd',xTHK,6,0,104)
    # it fell!
    for i in range(9):
        t=xN+i*4.;c=('G2 D3 G3 B3','C2 G2 C3 E3','D2 A2 D3 F#3','G2 D3 G3 B3')[(i//2)%4];i%2==0 and ch('egd',t,7,c,88);n('ub',t,3.4,c.split()[0],92);i%2==0 and n('jk',t,2,0,98);i%2 and n('js',t,2,0,94);n('jh',t,1.5,0,54);n('jh',t+2,1.5,0,44)
    n('jc',xN,20,0,100);[n('tp',xN+f,d,p,92) for f,d,p in((0,4,'D5'),(4,4,'G5'),(8,7,'B5'),(16,4,'A5'),(20,4,'F#5'),(24,8,'G5'))];ch('ch',xHOLD,xO-xHOLD,'G3 D4 G4 B4 D5',84);ch('hn',xHOLD,xO-xHOLD-2,'G3 D4 B4',78);n('jc',xHOLD,24,0,84);seq('cel',xHOLD+2,2,'G5 B5 D6 G6 B6',70,9.);n('gong',xHOLD,30,0,54)
    # caramel
    ch('rh',xO,12,'G3 D4 F#4 B4',58);seq('pz',xTEAR,3,'D5 E5 F#5',58,3.);n('cel',xSHOWC,16,'E6',78);n('cel',xSHOWC+3,14,'B6',70);ch('rh',xSHOWC+6,14,'E3 A#3 D4',58);n('bn',xLK2,6,'E3',58);n('bn',xLK2+7,7,'D#3',58)
    lazy(xP,xTRN2-3,4.,2,68);[n('xy',f,2,p,66) for f,p in((xKA,'C5'),(xKB,'E5'))]
    for i in range(xHNG2-xTRN2): n('mar',xTRN2+i,1.2,up('E3',i),52+i);i%4==0 and n('tim',xTRN2+i,3,'E2',52+i)
    HNG(xHNG2,xQ-xHNG2+6);n('cb',xQ,xHEADS-xQ,'E2',52);n('tub',xHEADS+8,18,'E5',70);n('cel',xHEADS+8,14,'E6',76);n('cel',xHEADS+11,12,'B6',72)
    n('clv',xQ2+1,2,0,60);seq('sl' if 0 else 'xy',xGRABA,1.,'E5 F5 F#5 G5 G#5 A5 A#5 B5',64,1.);n('tim',xGRABA+4,xR_-xGRABA-4,'E2',70);ch('tr',xGRABA+4,xR_-xGRABA-4,'E3 F3 B3',58);n('scr',xGRABA+8,xR_-xGRABA-8,0,56)
    boss_(xR_+2,74);[n('bn',xEATB-6+k*5,4,p,72) for k,p in enumerate(('B2','B2','F3','E3'))];lazy(xEATB+14,xSHUT+2,4.,0,58);ch('pz',xDARK-2,6,'E3 G#3 B3 E4',76);n('ub',xDARK-2,7,'E2',84);b.save()
def mix():
    k=Kit('p92',N);P=k.P
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L_=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L_,fi=(fi if f==a else .3),fo=(fo if f+L_>=b else .5));f+=seg
    for a,b in((xA,xH_),(xL,xO),(xO,xDARK)): bed(OG+'crickets-3',a,b,-33,1.,.1,.1);bed(OG+'wind-1',a,b,-36,.8,.1,.1);bed(OG+'electric-1',a,b,-38,.5,.1,.1)
    def buy(sl,ka,kb,tr,hg):
        P(sl,IM+'impactMetal_light_002',-9,1.7,.3,cut=5);[P(sl+3+i*2,IM+'impactMetal_light_00%d'%(i%5),-16-i*2,1.6-.15*i,.2,cut=4) for i in range(4)];[P(f,IF+'click_002',-9,1.,.3) for f in(ka,kb)];P(ka+1,IF+'confirmation_001' if 0 else OG+'ding-2',-24,2.,.3,cut=5);bed(OG+'electric-1',tr,hg,-17,.45,.05,.05);[P(tr+i*3,'squeak_%d'%(1+i%4),-20,.7+.05*i,.1,cut=4) for i in range(int((hg-tr)/3))];P(hg,'boing_1',-9,1.,.1,cut=14);P(hg,OG+'plastic-1',-12,1.3,.1);[P(hg+4+i*5,'squeak_3',-24-i,1.4,.1,cut=3) for i in range(4)]
    # hungry
    P(xGRM,RP+'creak1',-13,.45,.4,cut=16);P(xGRM+1,FS+'burp-1',-19,.45,.4,cut=16);P(xPKT+2,RP+'cloth2',-17,1.3,.2,cut=5);[P(xMTH+i*3.5,OG+'wing_flap-%d'%(1+i%2),-22,2.,-.1-.05*i,cut=4) for i in range(8)];P(xCOINU,OG+'ding-1',-14,1.5,.1,cut=14)
    buy(xSLOT,xK1_,xK2_,xTURN,xHANG);[P(f,OG+'whoosh-5',-27,2.2,0,cut=2) for f in(xBL1,xBL2)]
    # firmly
    [P(xTAP+i*4,IM+'impactGlass_light_00%d'%i,-15,1.4,.1,cut=5) for i in range(2)];P(xBONK,IM+'impactGlass_heavy_000',-11,.8,-.1,cut=10);P(xBONK,IM+'impactPunch_medium_001',-8,.9,-.1);P(xKIK-3,OG+'whoosh-3',-13,1.2,.2);P(xKIK,IM+'impactMetal_heavy_001',-4,.8,.1);P(xKIK,IM+'impactPunch_medium_002',-6,1.,.1);P(xHOP,FS+'gasp-1',-14,1.3,.2,cut=8);[P(xHOP+7.5*i+3,IM+'footstep_concrete_00%d'%(i%5),-13,1.3,.2) for i in range(4)]
    # with a shoulder
    P(xE_+2,RP+'cloth2',-16,.8,-.1);[P(f,RP+'creak%d'%(1+i),-9+i*2,.7,0,cut=12) for i,f in enumerate((xLN1,xLN2,xLN3))];[P(f,OG+'breath-2',-17,1.1,-.2,cut=6) for f in(xLN1-3,xLN2-3,xLN3-2)];P(xOVR,'whistle_fall',-15,1.4,.2,cut=9);P(xOVR+8,OG+'ground_slam-2',-3,.8,.2);P(xOVR+8,IM+'impactMetal_heavy_003',-3,.6,.2);P(xOVR+9,OG+'dishes-3',-9,.9,.2,cut=18);P(xOVR+9,'rubber_stretch_01',-14,.7,.2,cut=8);[P(xFLAT+6+i*4,IM+'impactGlass_light_00%d'%(i%5),-22-i,1.4,.2,cut=4) for i in range(4)];P(xUPA,RP+'creak2',-10,.8,0,cut=12);P(xUPA+9,IM+'impactMetal_heavy_000',-7,.7,0);P(xST_,'pop_2',-7,.7,.2);P(xST_,'boing_2',-13,1.2,.2,cut=9)
    # the place
    for i,f in enumerate((xCR1,xCR2,xCR3)): P(f-3,RP+'metalClick',-10,.8,-.5);P(f,'rumble_1',-5+i,.7,0,cut=16);P(f,OG+'ground_slam-4',-9+i,.7,0);P(f+1,RP+'creak3',-10,.6+.05*i,0,cut=14)
    P(xCR2+2,'slide_down_real',-16,.9,.4,cut=20);[P(xCR1+4+i*4,OG+'plastic-%d'%(1+i%4),-19,1.2,0,cut=4) for i in range(8)];P(xGLB,'suck_pop_01',-9,.7,.4);P(xGLB+14,OG+'dishes-1',-13,1.2,.5,cut=6);P(xGLB+14,IM+'impactGlass_medium_001',-12,.8,.5);bed('rumble_2',xGLB+14,xGLB+30,-19,1.4,.1,.4)
    P(xSGH,OG+'breath-1',-10,.7,.1,cut=14);P(xPNT+2,OG+'whoosh-5',-18,1.3,.1);[P(xNO+1+i*3,OG+'whoosh-5',-23,1.,.3,cut=3) for i in range(4)];[P(xYES+1+i*4,RP+'cloth2',-23,1.6,.1,cut=3) for i in range(3)]
    # up there
    bed(OG+'wind-2',xH_,xI_,-24,.5,.2,.2);bed('rumble_1',xH_,xI_,-22,.5,.2,.2)
    for i,f in enumerate((xJ1,xJ2,xJ3)): P(f-11,'boing_1',-19,1.5,.4,cut=8);P(f,IM+'impactWood_heavy_00%d'%i,-4,.6,.4);P(f+1,RP+'creak1',-7+i,.45,0,cut=14);P(f+1,OG+'ground_slam-1',-12,.5,-.3)
    P(xGIV,RP+'creak3',-5,.4,0,cut=24);P(xGIV,OG+'ground_slam-3',-6,.45,-.3);bed('rumble_1',xGIV,xI_,-7,.6,.1,.2);[P(xGIV+4+i*4,'squeak_4',-14,.5+.05*i,-.3,cut=5) for i in range(4)]
    # everywhere
    bed(OG+'wind-3',xI_,xI2,-21,1.,.05,.05);[P(xI_+12+i,'pop_%d'%(1+i%3),-16,1.2+.07*i,-.3+.1*i,cut=3) for i in range(7)];bed(OG+'wind-4',xI_+12,xI2,-17,1.6,.2,.05);[P(xI_+16+i*4,'squeak_%d'%(1+i%4),-15,1.6+.1*(i%3),.1*i,cut=4) for i in range(5)]
    bed(OG+'wind-1',xI2,xI3,-28,1.,.05,.05);P(xI2+3,RP+'bookOpen',-19,1.8,-.5,cut=3);P(xI2+8,RP+'creak2',-7,.4,.2,cut=20);P(xI2+22,FS+'gasp-2',-13,1.,-.1,cut=6);P(xI2+24,OG+'whoosh-3',-16,.9,0);P(xI2+29,'body_fall_2',-8,1.,.1)
    bed(OG+'ocean_wave-1',xI3,xI4,-9,1.,.05,.05,30);P(xI3+8,FS+'trumpet-1',-13,.42,0,cut=15);bed('rumble_2',xI4,xJ,-16,1.1,.05,.05);[P(xI4+7+i*3,(OG+'plastic-2',IM+'impactWood_light_001',OG+'paper-2',IM+'impactGlass_light_001')[i%4],-14,1.,.1*i,cut=4) for i in range(6)];P(xI4+6,'rubber_stretch_01',-11,.9,0,cut=14)
    # past
    bed('rumble_1',xJ,xSTILL,-13,.9,.05,.4);bed(OG+'wind-4',xJ,xSTILL,-20,1.2,.1,.3);[P(xJ+4+i*4,IM+'impactMetal_light_00%d'%(i%5),-15,1.2,-.4+.2*i,cut=4) for i in range(5)];[P(xPN+i*4,'squeak_%d'%(1+i%4),-12,1.7+.1*(i%3),-.4+.15*i,cut=4) for i in range(5)];[P(xPN+2+i*4,OG+'whoosh-5',-17,1.2,-.3+.15*i) for i in range(5)];P(xCM+8,FS+'burp-1',-8,.6,-.1,cut=14);P(xCM,OG+'whoosh-2',-13,.8,-.2);P(xCM+16,OG+'cow-1',-9,1.,0,cut=18);P(xCM+22,'whistle_fall',-17,1.3,0,cut=14);P(xWH,FS+'trumpet-1',-10,.38,-.1,cut=22);P(xWH+4,OG+'whoosh-1',-8,.6,0);P(xWH+14,'rubber_stretch_01',-12,.5,.1,cut=12);P(xSWG+30,'squeak_3',-18,1.3,.1,cut=5);[P(xSTILL+i*6,'squeak_3',-22,1.4,.1,cut=3) for i in range(4)]
    # back
    P(xJOFF,'boing_2',-10,1.,.3,cut=10);P(xJOFF+3,OG+'whoosh-1',-15,1.2,.1);P(xBACK,RP+'creak2',-7,.4,0,cut=12);P(xBACK+2,OG+'whoosh-1',-8,.5,0);P(xBACK+8,OG+'ground_slam-2',-3,.5,-.2);P(xBACK+8,'rumble_1',-6,.6,0,cut=30);[P(xWOB+i*5,'rubber_stretch_01',-14-i*2,.6,-.2,cut=6) for i in range(4)];P(xBACK+12,IM+'impactWood_heavy_002',-9,.6,.4)
    # company
    [P(xWLK+i*6.3,IM+'footstep_concrete_00%d'%(i%5),-17,1.2,.4-.08*i) for i in range(5)];[P(xWLK+3+i*6.3,IM+'footstep_concrete_00%d'%((i+2)%5),-17,.8,-.4+.08*i) for i in range(5)];P(xL+9,OG+'cow-1',-20,1.1,-.6,cut=14);[P(f,'squeak_1',-23,1.8,.4,cut=3) for f in(xL+20,xL+23,xALL+6)];P(xM+8,'gulp_1',-14,1.,-.2,cut=5);P(xM+14,'gulp_2',-17,1.4,.2,cut=5)
    [P(xMO1+i*3,OG+'wing_flap-%d'%(1+i%2),-17,1.9,.2-.02*i,cut=4) for i in range(7)];P(xLANDM,OG+'plastic-1',-20,1.8,0,cut=3);P(xCRK,'squeak_3',-11,1.2,0,cut=4);P(xCRK+4,'squeak_4',-10,1.3,0,cut=4);P(xFALLB,OG+'whoosh-5',-12,1.2,0);P(xTHK,IM+'impactMetal_medium_001',-6,.8,0);P(xTHK,OG+'plastic-3',-8,.9,0)
    # hooray
    P(xN,OG+'crowd-1',-15,1.2,0,cut=60,fo=.6);[P(xN+7.8*i+7,IM+'footstep_concrete_00%d'%(i%5),-9,.8,-.2) for i in range(3)];[P(xN+2+i*3,'squeak_%d'%(1+i%4),-15,1.8,.4-.2*(i%4),cut=4) for i in range(6)];P(xN+4,FS+'trumpet-1',-15,.45,-.2,cut=14);P(xREAC-2,RP+'metalLatch',-11,.8,0);P(xREAC+3,OG+'plastic-2',-12,1.,0);P(xREAC+11,IM+'impactMetal_light_003',-11,.8,0);P(xHOLD-3,OG+'whoosh-4',-12,1.,-.1);P(xHOLD,OG+'magic-2',-13,1.,-.1,cut=20)
    P(xTEAR-4,OG+'plastic-1',-10,1.2,0);P(xTEAR,OG+'paper-3',-14,1.2,0);P(xTEAR+2,OG+'plastic-4',-12,1.1,0);P(xSHOWC,OG+'ding-1',-9,1.4,0,cut=16);P(xSHOWC,IM+'impactMetal_light_001',-15,1.8,0);P(xLK2+2,OG+'whoosh-5',-25,1.5,0)
    buy(xSL2,xKA,xKB,xTRN2,xHNG2)
    P(xQ+3,OG+'breath-1',-17,.8,0,cut=10);[P(f,'squeak_1',-24,.8,0,cut=3) for f in(xHEADS+3,xHEADS+8)];P(xGRABA,OG+'whoosh-2',-9,1.1,0);[P(xGRABA+4+i*1.5,(IM+'impactMetal_light_001','squeak_2',IM+'impactGlass_light_002',OG+'slap-1','squeak_4')[i%5],-13,1.+.1*i,.3-.15*(i%5),cut=4) for i in range(7)];P(xGRABA+5,OG+'cow-1',-13,1.2,-.6,cut=10);[P(xGRABA+8+i*2.5,'teeth_%d'%(1+i%4),-16,1.1,0,cut=2.5) for i in range(12)]
    # the key
    P(xR_+4,'rubber_stretch_01',-22,1.5,.1,cut=5);P(xKEY-4,RP+'metalLatch',-10,1.2,.1);P(xKEY,RP+'creak1',-11,1.2,.1,cut=9);P(xEATB-7,'suck_pop_01',-11,1.4,.1);P(xEATB,OG+'plastic-1',-14,1.5,.1,cut=5);[P(xEATB+3+i*4,'crunch_%d'%(1+i%6),-13,1.2,.1,cut=5) for i in range(3)];P(xSHUT,RP+'creak2',-13,1.3,.1,cut=5);P(xSHUT+5,IM+'impactMetal_medium_002',-8,1.,.1);P(xDARK,IF+'click_003',-10,.6,0)
    c=[0,xCOINU,xB,xTURN,xHANG,xD,xE_,xOVR,xUPA,xF_,xCHK,xG,xLKUP,xH_,xGIV,xI_,xI2,xI3,xI4,xJ,xSTILL,xK,xL,xM,xMO1,xFALLB,xN,xO,xP,xTRN2,xHNG2,xQ2,xR_,END_:=N];nm='hungry coin buy turn hang hit push fall lift jack still sit idea space lever ice tower sea office past hang2 back crowd hush moth drop joy cara again turn2 hang3 grab key'.split();lv=[-21,-21,-22,-21,-24,-21,-19,-18,-22,-18.5,-25,-23,-21,-19,-15.5,-18.5,-18.5,-18,-21,-17,-25,-18.5,-25,-29,-24,-20,-16,-22,-21.5,-21,-23,-20,-21]
    assert len(nm)==len(lv)==len(c)-1,(len(nm),len(lv),len(c));k.fx*=2.;k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
