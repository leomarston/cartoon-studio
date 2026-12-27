"""OVERDUE 8. he has a waltz for harpsichord, because it's her nightgown. they have a march. there are a great many of them and it is always the same march"""
import sys,math
s0=open('/home/claude/show/act3/snd17.py').read(); i=s0.index('\ndef music():'); pre=s0[:i+1].replace("'od1.py'","'od8.py'").replace("Band('od1'","Band('od8'"); exec(pre)
MJR={'G':'G#','C':'C#','D':'D#','F':'F#'}
mjr=lambda p:MJR.get(p[:-1],p[:-1])+p[-1]
AT='E5 E5 F#5 G5 F#5 E5 D#5 B4 E5 E5 G5 B5 A5 G5 F#5 r B5 B5 A5 G5 F#5 G5 A5 F#5 E5 G5 F#5 D#5 E5 r E5 r'.split(); AC=('E','B','E','B','E','B','X','E'); ACC=dict(E=('E2','B2','G3 B3 E4'),B=('B2','F#2','F#3 A3 D#4'),X=('E2','B2','G3 B3 E4'))
def march(f0,b8,l,v=56,q0=0,q1=32,maj=0,low='pzb',ac='pz',vc=40,dr=0,f1=None,k=0,leg=.8):
    """theirs. b8: pictures per small step"""
    f1=f1 or f0+(q1-q0)*b8+b8; m=(lambda p:mjr(p)) if maj else (lambda p:p); q=q0
    while f0+(q-q0)*b8<f1-1.2 and q<q1:
        f=f0+(q-q0)*b8; p=AT[q%32]; c=ACC[AC[(q%32)//4]]; z=q%4
        if p!='r': [n(i,f,b8*leg,up(m(p),o+k),v+w+(5 if z==0 else 0)) for i,o,w in l]
        if low and z in(0,2): n(low,f,b8*1.2,up(m(c[z//2]),k),vc+10)
        if ac and z in(1,3): ch(ac,f,b8*.7,' '.join(up(m(x),k) for x in c[2].split()),vc)
        if dr: n('sn',f,1.6,0,dr-(0 if z==0 else 12)); z==0 and n('bd',f,3,0,dr+6)
        q+=1
WT=((0,2,'B4'),(2,1,'E5'),(3,2,'G5'),(5,1,'F#5'),(6,1,'E5'),(7,1,'D#5'),(8,1,'E5'),(9,2.8,'B4'),(12,2,'C5'),(14,1,'E5'),(15,2,'A5'),(17,1,'G5'),(18,1,'F#5'),(19,1,'E5'),(20,1,'D#5'),(21,2.8,'E5')); WB=(('E2','G3 B3 E4'),('E2','G3 B3 E4'),('B2','F#3 A3 D#4'),('E2','G3 B3 E4'),('A2','A3 C4 E4'),('A2','A3 C4 E4'),('B2','F#3 A3 D#4'),('E2','G3 B3 E4'))
def wwz(f0,bt,l,v=56,q0=0,q1=24,maj=0,bs='pzb',ac='hps',vc=40,f1=None,st=.9,pad=None,k=0):
    """his. well, hers"""
    f1=f1 or f0+(q1-q0)*bt+bt; m=(lambda p:mjr(p)) if maj else (lambda p:p)
    for t,d,p in WT:
        f=f0+(t-q0)*bt
        if q0<=t<q1 and f<f1-1: [n(i,f,min(d*bt*st,f1-f),up(m(p),o+k),v+w) for i,o,w in l]
    for j,(b0,c) in enumerate(WB):
        for z in range(3):
            q=j*3+z; f=f0+(q-q0)*bt
            if q0<=q<q1 and f<f1-1.5: (bs and n(bs,f,bt*.9,up(m(b0),k),vc+8)) if z==0 else (ac and ch(ac,f,bt*.5,' '.join(up(m(x),k) for x in c.split()),vc-4))
        if pad and q0<=j*3<q1 and f0+(j*3-q0)*bt<f1-3: ch(pad,f0+(j*3-q0)*bt,min(3*bt*.98,f1-f0-(j*3-q0)*bt),' '.join(up(m(x),k) for x in c.split()),vc-12)
def slide(f0,f1,a,k,l=(('bcl',0,0),),v=56):
    """something that sticks. from a, k semitones, on the way from f0 to f1"""
    N_=max(2,int((f1-f0)/1.5)); [[n(i,f0+j*(f1-f0)/N_,(f1-f0)/N_*1.15,up(a,o+int(round(k*j/(N_-1.)))),v+w) for i,o,w in l] for j in range(N_)]
def buzz(f0,f1,p='E5',v=44): [n('vn',f0+j*1.5,1.6,up(p,(j%2)+(1 if (j//7)%2 else 0)),v+4*math.sin(j*.4)) for j in range(int((f1-f0)/1.5))]
def music():
    # breakfast
    a=A['j1']; SH1,SW,SH2,BO,PU2,SN,LG,OPN,FLY=36,70,82,112,122,150,176,190,206; night(a+2,a+30,11.,54,(('cl',0,0),),0,0); march(a+4,5.5,(('pic',12,-8),),40,0,32,low=None,ac=None,f1=a+LG-2); slide(a+24,a+32,'E3',4)
    [slide(a+t+q*5,a+t+q*5+4.4,('B2','C3')[q%2],(5,-5)[q%2],(('tb',0,0),('bcl',0,-4)),52) for t in(SH1+4,SH2+6) for q in range(5)]; n('pz',a+SW+4,3,'E4',58); n('pz',a+SW+9,3,'D#4',50); n('bn',a+BO-8,6,'A#2',56); hit(a+BO,'E3 A#3',60,2); ch('tr',a+PU2,LG-PU2-4,'E3 A#3',40); slide(a+PU2,a+LG-6,'E3',7,(('bcl',0,0),('bn',-12,0)),46)
    [n('pz',a+SN+k*5,3,p,44) for k,p in enumerate(('B4','A#4','B4'))]; n('tub',a+LG,40,'E4',56); hit(a+LG,'E2 B2 F3 A#3',92,4); ch('tr',a+LG+2,30,'E4 A#4 D5',44); [n('hp',a+OPN+k*1.4,9,p,60) for k,p in enumerate('E3 B3 E4 F#4 A#4 C5 E5 F#5 A#5 C6'.split())]; [n('fl',a+FLY+k*1.1,1.2,up('E5',k),66) for k in range(16)]; [n('st',a+FLY+k*1.1,1.2,up('E4',k),62+k) for k in range(20)]; n('scr',a+FLY,24,0,72)
    # what big claws
    a=A['j2']; IN_,STOP,JC,LK1=74,112,136,156; hit(a,'E1 E2 B2 E3 G3',108,8); n('tub',a+2,50,'E3',56)
    for t,d,p in WT[:7]: f=a+4+t*7.4; f<a+IN_-4 and (n('tb',f,d*7,up(p,-24),84),n('hn',f,d*7,up(p,-12),80),n('tu',f,d*7,up(p,-36) if up(p,-36)[-1]!='0' else up(p,-24),70)) 
    [n('tim',a+4+k*2,2,'E2',54+20*abs(math.sin(k*.2))) for k in range(33)]; ch('tr',a+4,66,'E4 G4 B4',56); hit(a+IN_-3,'B1 B2 F#3 D#4',96,3)
    wwz(a+IN_+4,5.1,(('hps',0,0),('fl',12,-14)),66,0,9,0,'pzb','hps',44,a+STOP+6); n('hps',a+STOP+10,3,'B5',56); n('hps',a+STOP+14,8,'E6',56); [n('bn',a+JC+k*6,5,p,50) for k,p in enumerate(('E3','D#3'))]
    for q,(t,kd) in enumerate(((0,1),(16,1),(32,1),(50,-1))): slide(a+LK1+t,a+LK1+t+7,('E3','G3','A3','E3')[q],7*kd,(('bcl',0,0),('ob',12,-10)),54); n('wb',a+LK1+t+11,2,q%2,56)
    # what a long tongue
    a=A['j3']; E1,E2,PL,SNP,WS,LD=14,40,66,108,132,164
    for t,p,k_ in((E1,'E3',12),(E2,'G3',12)): slide(a+t,a+t+8,p,k_,(('bcl',0,0),('ob',12,-8)),56); [n('xy',a+t+9+q*2.2,2,up(p,24+(q%2)*3),48) for q in range(5)]; slide(a+t+20,a+t+25,up(p,k_),-k_,(('bcl',0,0),),50)
    slide(a+PL,a+SNP-2,'E2',22,(('bcl',12,0),('tb',0,0),('bn',0,0)),52); ch('tr',a+PL,SNP-PL,'E3 A#3 D4',46); [n('sn',a+PL+k*1.5,1.5,0,24+2*k) for k in range(27)]; hit(a+SNP,'E2 B2 E3 A#3',104,3); [n('xy',a+SNP+1+k*1.2,1.3,('E5','A#5','E6','G5')[k%4],66-k) for k in range(18)]; [n('bn',a+SNP+18+q*5,4,p,46) for q,p in enumerate(('E3','D#3'))]
    buzz(a+WS,a+LD,'B4',46); n('pz',a+LD+1,3,'E5',62); ch('tr',a+LD+4,34,'E4 F4',34); [n('pz',a+LD+14+q*9,3,'E4',44) for q in range(2)]
    # hold still
    a=A['j4']; W1,W2,W3,HOP_,GV,SM,BO,FLYA=42,78,102,136,166,206,236,262
    for q,(t0,t) in enumerate(((8,W1),(58,W2),(90,W3))): [n('pz',t_+0,3,up('E4',int((t_-a-t0)/5)),50) for t_ in np.arange(a+t0,a+t-9,5.)]; [n('pzb',t_,3,'E2',50) for t_ in np.arange(a+t0,a+t-9,10.)]; hit(a+t,('E2 B2 G3 A#3','F2 C3 G#3 B3','G2 D3 A#3 C#4 E4')[q],96+6*q,3); n('slb',a+t,5,0,84); buzz(a+t+3,a+(W2,W3,HOP_)[q]-16,('E5','F5','G5')[q],40); [n('bn',a+t+8+j*5,4,p,46) for j,p in enumerate(('E3','A#2'))]
    n('pz',a+HOP_+2,3,'A5',62); ch('tr',a+HOP_+4,GV-HOP_,'E4 A4 A#4',34); wwz(a+GV+4,6.4,(('hps',0,0),),60,0,9,1,'pzb','hps',40,a+BO-12); [n('pz',a+SM+q*4,2,('G#5','E5')[q%2],42) for q in range(4)]; [n('sn',a+BO-12+k*1.5,1.5,0,24+5*k) for k in range(7)]; hit(a+BO,'E3 B3 E4 G#4',72,2); n('slb',a+BO,4,0,60); buzz(a+BO+3,a+BO+40,'E5',36); [n('bcl',a+BO+18+j*8,7,p,48) for j,p in enumerate(('E3','D3','C#3'))]; n('hps',a+FLYA+12,4,'B4',56); n('hps',a+FLYA+17,8,'E5',56)
    # don't touch anything
    a=A['j5']; WP,STK,PU,TG,RP=20,44,62,112,132; wwz(a+2,5.6,(('hps',0,0),('cl',0,-10)),52,12,17,0,'pzb',None,36,a+WP+4); [slide(a+WP-2+q*3.5,a+WP+1+q*3.5,('E3','F#3')[q%2],(3,-3)[q%2],(('bcl',0,0),),50) for q in range(7)]; n('bn',a+STK+4,8,'A#2',54)
    [ (n('pz',a+PU+4+q*4.6,3,up('E3',q),56+q),n('bn',a+PU+4+q*4.6,4.4,up('E2',q),50+q),n('xy',a+PU+4+q*4.6,2,up('E5',q),44)) for q in range(12)]; ch('tr',a+TG,RP-TG,'E3 A#3 E4 G4',52); slide(a+TG,a+RP-1,'E3',12,(('tb',0,0),),56); hit(a+RP,'E2 A#2 E3 A3 D#4',112,4); n('cym',a+RP,16,0,66); [n('xy',a+RP+2+k*1.3,1.4,up('E6',-k*2),64) for k in range(12)]; hit(a+RP+14,'E1 E2 B2',84,3); n('bn',a+RP+34,6,'E3',50); n('bn',a+RP+42,14,'D#3',50)
    # excuse us
    a=A['j6']; march(a+2,5.2,(('pic',12,0),('tbf',12,-14)),58,0,33,0,'tu','pz',44,34,a+174); march(a+2+83,5.2,(('ob',0,-6),),48,16,32,0,None,None,40,0,a+174); [n('tri',a+2+q*20.8,8,0,36) for q in range(8)]
    # all of them
    a=A['j7']; RS,UP,LK9,RO=36,96,110,134; march(a+1,5.2,(('pic',12,-6),('ob',0,-2)),54,0,8,0,'pzb','pz',42,30,a+RS+2); march(a+RS+4,7.4,(('hn',-12,0),('tb',-24,4),('bcl',-12,0)),66,0,14,0,'tu',None,60,44,a+RO-2); [n('tim',a+RS+k*2,2,'E2',30+1.0*k) for k in range(49)]; ch('tr',a+RS,RO-RS-2,'E3 B3 E4 G4',46); [n('st',a+LK9+k*1.5,1.5,up('E4',k),50+2*k) for k in range(16)]
    hit(a+RO,'E1 E2 B2 E3 G3 A#3 D#4',120,10); n('cym',a+RO,30,0,82); ch('tb',a+RO,34,'E2 B2 F3',84); ch('hn',a+RO,34,'E3 A#3 D4',82); [n('tim',a+RO+k*2,2,'E2',84-k) for k in range(18)]; n('scr',a+RO+26,16,0,70)
    # run
    def chase(a,f1,q0=0,k=0,v=78):
        march(a,3.3,(('tp',0,0),('hn',-12,-4),('xy',12,-14)),v,q0,q0+64,0,'tu','acc',56,56,f1,k); j=0
        while a+j*1.65<f1-1: n('st',a+j*1.65,1.65,up(('E5','B4','G4','B4')[j%4] if (j//16)%2==0 else ('D#5','B4','F#4','B4')[j%4],k),58+6*(j%4==0)); j+=1
    a=A['j8']; n('cym',a,18,0,70); chase(a+1,A['j9']+1); wwz(a+30,6.6,(('cl',12,0),('hps',12,2)),66,0,17,0,None,None,40,a+148); [hit(a+t,'E2 B2 F3',84,2) for t in(60,120)]
    a=A['j9']; WI,TH,CA,EAT,UP=54,84,98,104,158; chase(a+1,a+TH-2,13,1); [slide(a+WI+q*4,a+WI+q*4+3.6,('F3','G3')[q%2],(4,-4)[q%2],(('bcl',0,0),),54) for q in range(5)]; [n('fl',a+TH+k*.9,1,up('E5',int(18*math.sin(math.pi*k/16.))),66) for k in range(16)]; hit(a+CA,'E2 B2 E3 G#3 B3',84,3)
    march(a+EAT,5.2,(('bn',-24,4),('tbf',12,-10),('mar',12,-6)),54,0,10,1,'pzb','pz',42,26,a+UP-1); [n('wb',a+EAT+3+q*4.3,2,q%2,44) for q in range(11)]; [n('tim',a+UP+k*2,2,'E2',44+3*k) for k in range(13)]; [n('st',a+UP+k*1.6,1.6,up('E3',k),56+2*k) for k in range(16)]; hit(a+UP+26,'E2 B2 F3 A#3',96,4); chase(a+UP+28,a+213,0,2,80)
    # the end of the hall
    a=A['j10']; BN,BK,SE,LK_,BK2,IDE=10,54,84,112,132,158; hit(a+BN,'E1 E2 A#2 E3 F3 B3',122,8); n('cym',a+BN,24,0,84); [n('xy',a+BN+4+k*1.6,1.6,up('E6',-k*2),62-k) for k in range(15)]; ch('tr',a+BN+22,SE-BN-26,'E3 F3 B3',40); [n('bn',a+BN+28+q*9,6,p,46) for q,p in enumerate(('E3','D#3'))]; n('wb',a+BK,4,1,84); hit(a+BK,'A#2 E3',62,2); [n('cel',a+BK+3+k*3,8,p,40) for k,p in enumerate(('E6','D#6','E6'))]
    [n('hp',a+SE+6+k*4,16,p,50) for k,p in enumerate('E4 A#4 C#5 F#5'.split())]; n('pz',a+LK_+2,3,'B4',50); n('pz',a+BK2+2,3,'C5',50); [n('cl',a+BK2+10+k*4,4,p,50) for k,p in enumerate('E4 F#4 G#4 A#4'.split())]; n('gl',a+IDE,20,'E6',66); [n('cl',a+IDE+2+k*3,3,p,56) for k,p in enumerate('B4 E5 G#5 B5'.split())]; [n('hp',a+IDE+k*1.6,12,p,52) for k,p in enumerate('E4 G#4 B4 E5 G#5 B5'.split())]; night(a+IDE+18,a+212,9.4,54,(('cl',0,0),),0,0)
    # page twelve
    a=A['j11']; wwz(a+4,7.6,(('cel',12,0),),50,0,5,0,None,'hp',34,a+38); slide(a+40,a+56,'E3',9,(('bcl',0,0),('vc',0,-4)),54); n('pz',a+57,3,'E5',56); [n('hp',a+62+k*3,12,p,44) for k,p in enumerate('A#3 E4 G4 C#5'.split())]
    # say aah
    a=A['j12']; SHO,MIM,GOT,LIC,CLN,POPN,SHD,MAW,SNF,END=8,26,62,84,128,140,160,196,206,250; run_=lambda f,ps,st,i,v:[n(i,f+k*st,st*1.1,p,v) for k,p in enumerate(ps.split())]; run_(a+SHO-3,'E4 G#4 B4 E5',1.6,'cl',56); [slide(a+MIM+4+q*11,a+MIM+9+q*11,'E4',5,(('ob',0,0),),48) for q in range(3)]; n('bn',a+GOT+2,6,'E3',50); n('bn',a+GOT+9,10,'G#3',50)
    slide(a+LIC,a+CLN,'E2',24,(('bcl',12,2),('tb',0,2),('vc',0,0)),62); ch('sl',a+LIC,CLN-LIC,'E3 G#3 B3',34); n('gl',a+POPN,24,'E7',72); n('pz',a+POPN,3,'E6',72); [n('hp',a+POPN+k*1.3,12,p,58) for k,p in enumerate('E4 G#4 B4 E5 G#5 B5 E6 G#6'.split())]; [n('hps',a+POPN+10+k*3,3,p,56) for k,p in enumerate(('B4','E5'))]
    [n('tim',a+SHD+k*2,2,'E2',26+2.2*k) for k in range(19)]; [(n('tb',a+SHD+4+k*9,9,p,58+5*k),n('tu',a+SHD+4+k*9,9,up(p,-12),58+5*k)) for k,p in enumerate(('E3','F3','G3','A#3'))]; ch('tr',a+SHD,MAW-SHD+6,'E4 A#4 D5',44); [n('wb',a+SNF+2+q*6.3,2,q%2,50) for q in range(5)]; [n('pz',a+SNF+2+q*6.3,2,('E3','F3')[q%2],44) for q in range(5)]; [n('bn',a+SNF+34+q*5,5,p,48) for q,p in enumerate(('E3','D3','C3'))]; [n('cel',a+END+k*1.8,8,p,44) for k,p in enumerate('A#6 G#6 F#6 E6 D6 C6 A#5 G#5 F#5 E5 D5 C5'.split())]
    # disappointed
    a=A['j13']; FL,SAD,HAND,PUT,JOY,LFT,OFF=34,58,96,122,130,166,182; [ (n('xy',a+1+k*.95,1.2,up('E6',-((k*7)%19)-k//5),58-k*.7),k%2==0 and n('mar',a+1+k*.95,1.2,up('E5',-((k*5)%17)),54-k*.6)) for k in range(36)]; 
    [n('vc',a+t+SAD-8,d,p,54) for t,d,p in((0,6,'E3'),(6,6,'E3'),(12,6,'F#3'),(18,14,'G3'),(33,5,'F#3'))]; [n('ob',a+SAD+14+k*7,7,p,40) for k,p in enumerate(('B4','A#4','B4'))]; ch('sl',a+SAD-6,40,'E3 G3 B3',26); [n('hp',a+HAND+2+k*4,12,p,46) for k,p in enumerate('E4 G#4 B4 E5'.split())]; n('gl',a+PUT,16,'E6',62); march(a+PUT+5,4.6,(('pic',12,2),('xy',12,-6)),62,0,28,1,'tu','acc',50,42,a+250); march(a+PUT+5+36.8,4.6,(('tp',0,0),('cl',0,-4)),56,8,28,1,None,None,40,0,a+250); n('cym',a+PUT+5,10,0,42)
    # thank you
    a=A['j14']; LK9,LKE,RE,CP,BOW,HI_,FO=14,48,54,80,96,118,146; DG=FO+32; CL=DG+30; AN=CL+10; UP_=CL+30; slide(a+LK9-2,a+LKE,'B2',24,(('bcl',12,0),('vc',0,0)),58); n('pz',a+LKE+2,3,'E5',60); n('bn',a+RE,5,'E3',52); n('bn',a+RE+8,9,'D#3',52); wwz(a+CP-4,6.4,(('hps',0,2),('fl',12,-10)),62,0,5,1,'pzb','hps',44,a+HI_-10); hit(a+HI_,'E2 B2 E3 G#3 B3 E4',112,4); wwz(a+HI_+6,6.,(('hps',0,0),),54,18,22,1,None,None,40,a+FO)
    [n('hp',a+t+k*1.4,8,p,58) for t,c in((FO+6,'E4 G#4 B4 E5'),(FO+15,'F#4 A4 C#5 F#5'),(FO+24,'G#4 B4 E5 G#5')) for k,p in enumerate(c.split())]; [(n('cel',a+DG+k*3.3,8,p,58),n('fl',a+DG+k*3.3,3.4,p,44)) for k,p in enumerate('B5 E6 G#6 F#6 E6 F#6 A6 G#6 E6'.split())]; hit(a+CL+3,'E2 B2',80,2); march(a+AN+2,5.2,(('pic',12,-4),('mar',12,-8)),52,0,14,1,'pzb','pz',40,26,a+281)
    # breakfast in bed
    a=A['j15']; IN,ARR,SEE,HID,PEEK=14,70,84,112,164; wwz(a+3,7.6,(('cel',12,0),('vn',0,-10)),50,0,10,1,None,'hp',36,a+ARR+6,pad='sl'); [n('pz',a+IN+2+q*4.2,2,('E4','B3')[q%2],44) for q in range(13)]; n('pz',a+ARR+4,3,'E5',54); hit(a+SEE,'E3 A#3 E4 G4',84,3); ch('tr',a+SEE+3,HID-SEE-4,'E4 A#4 D5',44); slide(a+HID,a+HID+9,'E5',-19,(('cl',0,0),('bcl',0,0)),58); n('bd',a+HID+8,5,0,60); [n('bn',a+HID+18+q*9,6,p,46) for q,p in enumerate(('E3','D#3'))]; [n('pz',a+PEEK+q*8,3,p,42) for q,p in enumerate(('B4','C5','B4'))]; n('hp',a+190,10,'E4',44)
    # a very good jar
    a=A['j16']; ARR,SET,SAL,LV,DROP,FLK,LAND=46,54,70,92,146,164,226; night(a+2,a+SET+2,11.,52,(('cl',0,0),),0,0); march(a+3,4.6,(('pic',12,-6),),44,0,10,1,None,None,40,0,a+SET-1); n('pz',a+SET+4,3,'E4',54); [n('tp',a+SAL+f,d,p,46) for f,d,p in((0,2.6,'B4'),(3.4,2.6,'B4'),(6.8,2.6,'B4'),(10.2,9,'E5'))]; march(a+LV+1,4.6,(('pic',12,-6),('mar',12,-12)),46,0,10,1,'pzb','pz',36,0,a+DROP-4); hit(a+DROP+7,'E2 F3 B3',92,3); n('tbf',a+DROP+8,14,'E3',62)
    [ (n('cel',a+FLK+2+k*5.2,14,p,50),n('vib',a+FLK+2+k*5.2,14,up(p,-12),40)) for k,p in enumerate('B6 F#6 D#6 A#5 G5 D#6 B5 F#5 D5 A#5 F#5'.split())]; ch('tr',a+FLK+4,LAND-FLK-6,'B4 D5 F#5 A#5',34); n('gl',a+LAND,16,'E6',62); n('pz',a+LAND,3,'E5',56); night(a+LAND+14,a+274,8.8,78,(('tp',0,0),('cl',12,0)),12,1); [n('gl',a+272+k*1.2,4,p,44) for k,p in enumerate(('E6','G6','B6'))]
    b.save()
import glob
import numpy as np
def mix():
    from fcs import FC
    k=Kit('od8',N); F=FC(k); W=lambda a,f,db=-4,r=1.,p=0,c=None,**q:F(a+f,'whoosh',db,r,p,cut=c,**q)
    for nm,pt in dict(page='paper_*',click='switch_click_*',rattle='wheels_rattle_*',plop='plop_*',corkw='cork_*',rub='rubber_stretch_*',thump='thud_*',crashw='crash_wood_*',cloth='cloth_rustle_*',body='body_fall_*',suck='suck_pop_*').items(): F.d[nm]=sorted(glob.glob('/home/claude/show/sfx/'+pt+'.wav'))
    [F.d.__setitem__(os.path.basename(q)[:-5],[q]) for q in glob.glob('/home/claude/show/sfx/ton/*.flac')]
    book=lambda f,db=-2,r=1.,p=0:(F(f,'thump',db,r,p),F(f,'page',db-7,1.,p,cut=8)); roll=lambda f0,f1,db=-10,r=1.,p=0:F(f0,'rattle',db,r,p,cut=f1-f0,loop=1,fi=.1,fo=.1); stp=lambda f,db=-8,r=1.,p=0:F(f,'step',db,r,p,cut=6); sticky=lambda f,db=-6,r=1.,p=0:F(f,'squish',db,r,p,cut=8)
    legs=lambda f0,f1,db=-22,st=2.6,p=.2:[F(f0+q*st,'click',db,2.1+.1*(q%3),p,cut=2) for q in range(int((f1-f0)/st))]; bz=lambda f0,f1,db=-9,p=0.,r=1.:F(f0,'buzzw',db,r,p,cut=f1-f0,loop=1,fi=.05,fo=.08)
    F.d['buzzw']=F.d.get('blowing_bubbles',[]) if 0 else sorted(glob.glob('/home/claude/show/sfx/esc/insects_*.flac'))[:0] or [BZ]
    swm=lambda f0,f1,db=-10,r=1.,**q:F(f0,'crumple',db,r,0,cut=f1-f0,loop=1,**{**dict(fi=.3,fo=.4),**q})
    a=A['j1']; SH1,SW,SH2,BO,PU2,SN,LG,OPN,FLY=36,70,82,112,122,150,176,190,206; F(a+18,'page',-11,.9,-.1,cut=6); sticky(a+26,-7,.9,-.1); [(W(a,SH1+3+q*5,-10,1.4,-.2,6)) for q in range(5)]; F(a+SW+2,'suck',-6,1.,-.1); F(a+SW+5,'slap',-10,1.,.1,cut=4); [(W(a,SH2+5+q*5,-10,1.4,.2,6)) for q in range(5)]; sticky(a+BO,-6,1.,0); F(a+PU2+4,'rub',-10,.9,0,cut=16); F(a+PU2+28,'rub',-9,1.05,0,cut=16); F(a+LG,'boom',-9,1.4,0,cut=16); F(a+LG,'click',-2,.6,0); F(a+OPN,'page',-2,.8,0,cut=12); F(a+OPN,'wind',-12,1.2,0,cut=60,fi=.2,fo=.2,room=0); F(a+FLY+1,'gasp',-7,1.4,0,cut=7); W(a,FLY+2,-2,.8,.1,20)
    legs(a+4,a+LG-4,-25)
    a=A['j2']; IN_,STOP,JC,LK1=74,112,136,156; F(a+6,'wind',-12,.8,0,cut=68,loop=1,fi=.3,fo=.4,room=0); F(a+16,'howl',-4,.95,.1,cut=52,fo=.6,room=1.); [stp(a+IN_+t,-13,1.3,.4-.04*t/4.) for t in(5,10,15,20,25,30,35)]; F(a+STOP+14,'click',-13,1.5,.05); F(a+JC+2,'gasp',-11,.8,.05,cut=8); [(sticky(a+LK1+t+5,-8,1.1,.05),F(a+LK1+t+2,'chew',-11,.9,.05,cut=6)) for t in(0,16,32,50)]
    a=A['j3']; E1,E2,PL,SNP,WS,LD=14,40,66,108,132,164; [(sticky(a+t+8,-6,1.,p),F(a+t+3,'chew',-9,.9,p,cut=7)) for t,p in((E1,.2),(E2,-.2))]; F(a+PL+8,'rub',-6,.8,0,cut=16); F(a+PL+26,'rub',-4,1.,0,cut=16); F(a+SNP,'slap',2,.8,0,cut=8); F(a+SNP,'suck',-3,.8,0); F(a+SNP+3,'gasp',-9,.7,0,cut=7); bz(a+WS,a+LD+3,-10,.2)
    a=A['j4']; W1,W2,W3,HOP_,GV,SM,BO,FLYA=42,78,102,136,166,206,236,262
    for q,t in enumerate((W1,W2,W3)): W(a,t-6,-4,1.3,-.1,7); F(a+t,'slap',3,.95-.05*q,.1,cut=8); F(a+t,'thump',-5,1.4,.1); F(a+t+2,'gasp',-9,.62,.2,cut=7); bz(a+t+2,a+(W2,W3,HOP_)[q]-10-(8 if q==0 else 0),-13,.1,1.05)
    bz(a+HOP_-12,a+HOP_+1,-12,-.1); F(a+HOP_+4,'gasp',-13,1.7,-.2,cut=5); F(a+GV+4,'page',-10,1.,.1,cut=6); [F(a+GV+20+q*11,'laugh',-19,.7,.2,cut=9) for q in range(0)]; W(a,BO-5,-8,1.5,0,6); F(a+BO,'slap',-6,1.4,-.2,cut=5); F(a+BO+2,'gasp',-11,1.5,-.2,cut=5); bz(a+BO+1,a+BO+60,-13,-.1,1.1)
    a=A['j5']; WP,STK,PU,TG,RP=20,44,62,112,132; [(F(a+WP-2+q*3.5,'page',-12,1.1+.1*(q%2),-.1,cut=4),q%2==0 and sticky(a+WP-2+q*3.5,-13,1.2,-.1)) for q in range(7)]; F(a+4,'gasp',-13,.7,0,cut=9); sticky(a+PU,-5,.8,0); [(F(a+PU+4+q*4.6,'page',-10,.9+.04*q,-.1+.02*q,cut=4),sticky(a+PU+4+q*4.6,-11,1.1+.03*q,0)) for q in range(11)]; F(a+TG+2,'rub',-5,.9,.1,cut=16); F(a+RP,'suck',2,.7,.1); W(a,RP+1,-3,1.,0,10); [book(a+RP+13+q*2.7,-2-q*.6,(1.,.8,1.2,.9,1.1,.85,1.25)[q],(-.2,.1,0,.2,-.1,.1,0)[q]) for q in range(7)]; F(a+RP+4,'gasp',-9,.7,.2,cut=7)
    a=A['j6']; legs(a,a+176,-15,2.1,0); legs(a+1,a+176,-18,2.7,.3); F(a+44,'bubble',-13,1.3,.1,cut=8); F(a+118,'meow',-16,1.1,0,cut=6)
    a=A['j7']; RS,UP,LK9,RO=36,96,110,134; swm(a,a+RO,-13,1.3); swm(a+RS,a+175,-7,.8,fi=1.2); F(a+RS+20,'rumble',-6,.9,0,cut=78,fi=1.,fo=.2,loop=1); F(a+UP-10,'creak',-9,.6,0,cut=20); bz(a+UP-4,a+RO,-14,0,.8); F(a+RO,'roar_01',5,.8,0,cut=40,fo=.4); F(a+RO+1,'roar_03',2,.7,0,cut=40,fo=.4); F(a+RO,'wind',-6,1.1,0,cut=42,fi=.05,fo=.4,room=0)
    a=A['j8']; roll(a,a+150,-3,1.1); swm(a,a+150,-8,.9); [F(a+8+q*15,'thump',-3,.62,.2,room=.4) for q in range(10)]; F(a+10,'scream_02',-8,.85,.1,cut=22); F(a+96,'scream_01',-8,1.2,-.2,cut=24); F(a+62,'cloth',-9,1.,.1,cut=6); F(a+40,'roar_02',-3,.9,-.3,cut=26); F(a+118,'roar_04',-3,.9,-.3,cut=26)
    a=A['j9']; WI,TH,CA,EAT,UP=54,84,98,104,158; F(a,'rattle',-4,1.1,.2,cut=CA+20,loop=1,fi=.05,fo=.6); swm(a,a+CA,-9,.9); [F(a+4+q*15,'thump',-4,.62,-.3,room=.4) for q in range(6)]; F(a+18,'roar_02',-3,1.,-.4,cut=24); [sticky(a+WI+q*5,-7,1.,.2) for q in range(4)]; W(a,TH-2,-3,1.2,.1,14); F(a+CA,'thump',-3,1.,0); F(a+CA+1,'page',-6,.8,0,cut=8); swm(a+CA,a+UP+6,-9,1.4,fi=.1); [F(a+EAT+q*7.5,'chew',-3-(q%2)*2,1.+.1*(q%3),.1*(-1)**q,cut=7) for q in range(7)]; F(a+UP-4,'thump',-9,1.5,.1); F(a+UP+4,'rumble',-6,1.,0,cut=30,fi=.4,fo=.3); F(a+UP+22,'roar_01',2,.9,.1,cut=28,fo=.4); [F(a+UP+30+q*12,'thump',-4-q,.62,.3+.1*q,room=.4) for q in range(3)]
    a=A['j10']; BN,BK,SE,LK_,BK2,IDE=10,54,84,112,132,158; roll(a,a+BN,-2,1.2); F(a+BN,'crashw',5,.8,.1,cut=30); F(a+BN,'body',2,.8,0); F(a+BN+1,'boom',-4,1.2,0,cut=16); [book(a+BN+4+q*3.3,-4-q,(1.,.85,1.2,.9,1.1)[q],(-.3,.3,-.1,.2,0)[q]) for q in range(5)]; F(a+BN+26,'rattle',-14,1.4,.4,cut=16,fo=.4); F(a+30,'roar_02',-13,.75,0,cut=26,room=1.); [F(a+30+q*14,'thump',-9+q*.7,.6,0,room=.8) for q in range(9)]; F(a+BK,'thump',1,1.4,-.2); F(a+BK+2,'gasp',-9,1.4,-.2,cut=5); book(a+BK+13,-7,1.1,-.1); F(a+SE,'page',-10,1.,-.1,cut=6); F(a+IDE,'gasp',-11,1.5,-.2,cut=6)
    a=A['j11']; legs(a,a+96,-19,2.4,.1); sticky(a+40,-3,.8,.1); F(a+48,'rub',-12,1.3,.1,cut=14); F(a+57,'suck',-5,1.2,.1)
    a=A['j12']; SHO,MIM,GOT,LIC,CLN,POPN,SHD,MAW,SNF,END=8,26,62,84,128,140,160,196,206,250; F(a+SHO,'cloth',-9,1.2,-.1,cut=6); F(a+SHO+4,'page',-10,1.,0,cut=6); [F(a+MIM+4+q*11,'chew',-14,1.6,-.2,cut=5) for q in range(3)]; F(a+LIC,'chew',-2,.7,.1,cut=20); [sticky(a+LIC+4+q*8,-4,.75+.05*q,.1) for q in range(5)]; F(a+CLN+2,'gulp',-6,.75,.1,cut=8); F(a+POPN,'corkw',1,1.1,.1); F(a+POPN+4,'gasp',-9,.8,.1,cut=8); swm(a+SHD,a+END+22,-8,.85,fi=1.); [F(a+SHD+4+q*13,'thump',-4,.6,-.3,room=.5) for q in range(3)]; F(a+MAW-8,'roar_04',-1,.8,-.2,cut=20); [F(a+SNF+q*6.3,'gasp',-4,.55,-.2,cut=5,fi=.05,fo=.08) for q in range(5)]; F(a+SNF+36,'gasp',-7,.45,-.2,cut=20,fi=.1,fo=.4)
    a=A['j13']; FL,SAD,HAND,PUT,JOY,LFT,OFF=34,58,96,122,130,166,182; F(a,'rain',-6,1.25,0,cut=40,loop=1,fi=.03,fo=.5,room=0); F(a,'crumple',-6,1.5,0,cut=38,loop=1,fi=.03,fo=.5); legs(a+30,a+56,-19,2.4,0); F(a+SAD+12,'gasp',-19,2.,0,cut=8); F(a+HAND+2,'cloth',-10,1.,-.2,cut=8); F(a+HAND+20,'cloth',-12,1.2,-.1,cut=6); F(a+PUT,'thump',-10,1.6,0); legs(a+PUT+6,a+250,-15,2.1,.1); F(a+LFT,'whoosh',-13,1.6,0,cut=6)
    a=A['j14']; LK9,LKE,RE,CP,BOW,HI_,FO=14,48,54,80,96,118,146; DG=FO+32; CL=DG+30; AN=CL+10; UP_=CL+30; F(a+LK9,'chew',-2,.7,-.1,cut=16); [sticky(a+LK9+3+q*7,-3,.8+.05*q,-.1) for q in range(5)]; F(a+LKE+1,'suck',-4,1.,-.1); [F(a+LKE+8+q*9,'drip',-13,1.1,-.2) for q in range(3)]; F(a+RE+4,'cloth',-9,1.3,-.2,cut=8); F(a+CP+7,'cloth',-9,1.,.1,cut=8); W(a,HI_-5,-6,1.3,0,6); F(a+HI_,'thump',3,1.,0); F(a+HI_,'click',0,.65,0); [(F(a+t,'page',0,.75+.08*q,0),F(a+t+6,'slap',-8,1.,0,cut=4)) for q,t in enumerate((FO+6,FO+15,FO+24))]; [W(a,DG+2+q*9,-9,1.3+.1*q,.3*(-1)**q,8) for q in range(3)]; book(a+CL+3,2,.9,0); legs(a+AN,a+281,-15,2.1,.2)
    a=A['j15']; F(a+2,'page',-9,.9,0,cut=8); F(a+20,'gasp',-13,.6,0,cut=18,fi=.05,fo=.3); [F(a+IN_9+q*4.2,'pencil',-15,1.4,-.3,cut=3) for IN_9 in(16,) for q in range(13)]; F(a+SEE_,'gasp',-7,.75,0,cut=7) if 0 else F(a+86,'gasp',-7,.75,0,cut=7); F(a+112,'cloth',-3,.8,0,cut=12); W(a,112,-8,1.,0,10); F(a+188,'page',-3,.8,0,cut=12)
    a=A['j16']; ARR,SET,SAL,LV,DROP,FLK,LAND=46,54,70,92,146,164,226; [F(a+2+q*4,'pencil',-13,1.4,-.2,cut=3) for q in range(7)]; legs(a,a+SET-2,-16,2.1,.1); k.P(a+SET,IM+'impactGlass_light_001',-8,1.,0); F(a+SET,'thump',-13,1.7,0); legs(a+LV,a+DROP-6,-17,2.1,.3); F(a+SAL+6,'cloth',-14,1.3,-.2,cut=5); F(a+DROP-3,'metal_latch',-3,1.,-.6,cut=8); book(a+DROP+7,1,.9,-.5); F(a+FLK,'wind',-17,1.4,0,cut=66,fi=.3,fo=.4,loop=1,room=0); F(a+LAND+3,'gasp',-13,1.9,.1,cut=5)
    lv=dict(j1=-18.5,j2=-17.5,j3=-18,j4=-17.5,j5=-17.5,j6=-18.5,j7=-15.5,j8=-15.5,j9=-16,j10=-17.5,j11=-20,j12=-17,j13=-17.5,j14=-17.5,j15=-19,j16=-19); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.3)
def mkbuzz():
    """a wasp: a saw with a wobble, two of them not quite in tune"""
    import soundfile as sf
    sr=48000; t=np.arange(int(sr*2.4))/sr; o=0
    for f0,d in((182,0.),(187.5,1.3)):
        f=f0*(1+.05*np.sin(2*np.pi*2.1*t+d)+.03*np.sin(2*np.pi*5.7*t+d)+.012*np.random.default_rng(3).normal(size=len(t)).cumsum()/np.sqrt(len(t))); ph=np.cumsum(f)/sr; x=sum(np.sin(2*np.pi*h*ph)/h**.75 for h in range(1,22)); o=o+x*(1+.45*np.sin(2*np.pi*23*t+d))
    X=np.fft.rfft(o); fr=np.fft.rfftfreq(len(o),1/sr); X*=1/(1+(320/np.maximum(fr,1))**2)*1/(1+(fr/3600)**4); o=np.fft.irfft(X,len(o)); o=o/np.abs(o).max()*.5; p='/home/claude/show/sfx/own_wasp.wav'; sf.write(p,o.astype(np.float32),sr); return p
BZ='/home/claude/show/sfx/own_wasp.wav'
if __name__=='__main__':
    if not os.path.exists(BZ): mkbuzz()
    if len(sys.argv)<2: music()
    mix()
