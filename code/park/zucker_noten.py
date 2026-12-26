"""zucker_noten.py: the score for "One sugar", 2094 pictures. SF2=... python3 zucker_noten.py"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(git=(26,-.2,.85,.25),bs=(33,.05,1.15,.1),orgel=(16,.2,.5,.25),lead=(80,.1,.35,.25),dist=(29,.25,.6,.25),mute=(28,-.25,.9,.15),twang=(27,-.1,.95,.45),pfeif=(78,.15,.55,.45),kirche=(19,0,.5,.45))
N=2094
def noten():
    b=Band('zucker',N);n,seq,ch=b.n,b.seq,b.ch;mid=band.mid
    AK=(('C2','E3 G3 B3'),('A1','E3 G3 C4'),('F2','E3 A3 C4'),('G2','F3 A3 D4'))
    def matt(a,e,q=8.,v=1.,von=0,tr=0,dr=1):
        for j in range(300):
            f=a+j*q
            if f>=e-1: break
            k=(j+von)%8;B,K=AK[((j+von)//8)%4]
            if k in(0,3): n('bs',f,q*1.6,mid(B)+tr,86*v)
            if k==6: n('bs',f,q*.8,mid(B)+7+tr,74*v)
            if k in(2,5): [n('git',f,q*1.1,mid(p)+tr,58*v) for p in K.split()]
            if dr: k in(0,5) and n('jk',f,2,0,74*v);k in(2,6) and n('js',f,2,0,46*v);n('jh',f,1.5,0,(34 if k%2==0 else 22)*v)
    def zittern(i,a,e,p='D4',v=30,v2=60,s=1.5): m=mid(p);L=int((e-a)/s);[n(i,a+j*s,s*1.1,m+(j%2),v+(v2-v)*j/max(1,L)) for j in range(L)]
    def fels(a,e,q=5.,v=1.,R=('C3 G3','C3 G3','Eb3 Bb3','F3 C4'),tr=0):
        """the loud one"""
        for j in range(int((e-a)/q)):
            f=a+j*q;K=R[(j//8)%4];n('jk' if j%4 in(0,3) else 'js' if j%4==2 else 'jh',f,2,0,(96 if j%4!=1 else 50)*v);n('jh',f,1.5,0,42*v)
            if j%8 in(0,1,3,4,6): [n('dist',f,q*.85,mid(p)+tr,80*v) for p in K.split()]
            n('bs',f,q*.9,mid(K.split()[0])-12+tr,92*v)
    # 1 there's none left
    matt(0,86,8.,.85);[n('orgel',f,l,p,58) for f,l,p in((16,14,'G4'),(32,6,'E4'),(40,16,'D4'),(64,16,'C4'))];n('mute',92,3,'G2',60);n('mute',96,3,'F#2',56);n('mute',112,3,'F2',50)
    # 2 somebody's in there
    ch('orgel',134,40,'C3 Gb3',36);[n('pz',f,3,p,60) for f,p in((148,'C4'),(158,'Eb4'),(162,'Gb4'))];n('tri',160,6,0,50);[n('pz',206+i*5,3,p,58+2*i) for i,p in enumerate(('C4','Eb4','D4','F4','E4','G4','Gb4','A4'))]
    # 3 off it goes, over a nose
    for i in range(20): f=250+i*5.;n('pz',f,3,('C5','G4','Eb5','G4','D5','G4','F5','G4')[i%8] if i<10 else ('Bb4','F4','C5','F4','A4','E4','G4','D4')[i%8],58);i%2==0 and n('pzb',f,3,('C2','G2')[i//2%2],62)
    n('mute',360,3,'C3',54);n('mute',368,3,'F#2',54);zittern('git',372,381,'C3',30,60,1.5);ch('dist',382,6,'C3 G3 C4',90);n('jk',382,3,0,96);n('jc',382,12,0,56);n('mute',396,3,'G3',46);n('mute',400,3,'C4',46)
    # 4 after it
    def schleich(a,e,q=6.):
        for j in range(int((e-a)/q)): f=a+j*q;k=j%8;n('bs',f,q*.7,('C2','r','Eb2','r','F2','F#2','G2','r')[k],76) if k in(0,2,4,5,6) else None;k%2==1 and ch('mute',f,2.4,'G3 Bb3',52);n('jh',f,1.5,0,26);k==4 and n('clv',f,1,0,34)
    schleich(408,466);[n('pz',f,3,p,62) for f,p in((432,'G4'),(438,'Bb4'),(444,'C5'),(456,'Gb4'),(462,'F4'))];ch('mute',468,3,'F#3 C4',84);[n('lead',470+i*.6,1.2,mid('C5')+i*2,52) for i in range(5)]
    [n('pfeif',f,l,p,64) for f,l,p in((482,9,'G5'),(492,4,'E5'),(497,14,'C5'),(516,5,'D5'),(522,12,'B4'))];n('tri',480,5,0,34)
    schleich(546,652);[n('pz',f,3,p,62) for f,p in((570,'G4'),(576,'Bb4'),(582,'C5'),(594,'Gb4'),(600,'F4'),(618,'Eb4'),(630,'D4'))];n('mute',656,3,'C3',56);n('mute',662,3,'F#2',56)
    # 6 and they look at us
    ch('kirche',684,58,'C2 G2',44);n('pz',696,3,'C4',56);n('pz',701,3,'Eb4',56);zittern('st',728,764,'C4',20,52,2.);n('mute',766,2,'F#3',84);[n('lead',771+i*.9,1.4,mid('C6')-i*3,60) for i in range(9)];n('clv',782,1,0,46);n('clv',790,1,0,46);n('mute',794,3,'C4',70);[n('lead',799+i*.9,1.4,mid('G5')-i*3,60) for i in range(10)]
    # 7 a long way
    fels(810,956,4.8,.94);[n('lead',814+i*2.4,2.3,mid('C5')+(0,3,5,7,10,7,5,3)[i%8]+(0,0,3,5)[(i//16)%4],50) for i in range(58)]
    # 8 so that's where
    n('gong',965,40,0,96);ch('dist',965,8,'C3 Gb3 C4',100);n('jk',965,3,0,108);[n('xy',968+i*1.6,2,mid('C6')-(i*5)%17-i//2,46) for i in range(16)];ch('kirche',1000,44,'C2 G2 C3 Eb3',54);[n('pz',f,3,p,60) for f,p in((1030,'E4'),(1034,'G4'),(1042,'C5'))];ch('git',1051,12,'C4 E4 G4 C5',66);n('mute',1073,2,'F#3',84)
    [ch('kirche',f,l,p,58) for f,l,p in((1094,26,'C2 G2 Eb3'),(1122,14,'Ab1 Eb2 C3'),(1138,14,'F2 C3 Ab3'),(1153,26,'G1 D2 B2'))];n('tim',1136,6,'C2',80);n('tim',1152,6,'G2',90);n('tim',1166,8,'C2',100);zittern('tim',1168,1186,'G2',40,96,1.6)
    # 9 the one they send
    ch('dist',1188,14,'C2 G2 C3',112);n('jk',1188,4,0,120);n('jc',1188,20,0,80);n('bs',1188,14,'C1',110);n('mute',1208,3,'Bb2',56);n('mute',1216,3,'F#2',56);[n('twang',f,l,p,84) for f,l,p in((1222,5,'C4'),(1228,5,'Eb4'),(1234,5,'G4'))];ch('twang',1240,14,'C3 G3',90);zittern('st',1256,1271,'F#4',30,80,1.5);n('mute',1272,3,'C3',90);[n('tb',f,l,p,76) for f,l,p in((1280,5,'E3'),(1286,5,'Eb3'),(1292,12,'D3'))];n('pz',1303,2,'G4',60);n('mute',1307,3,'C3',70)
    # 10 who blinks
    herz=lambda a,e,s,v:[(n('tim',f,3,'C2',v),n('tim',f+3.4,3,'C2',v*.7)) for f in np_(a,e,s)]
    [n('twang',f,l,p,86) for f,l,p in((1322,6,'C4'),(1328,6,'Eb4'),(1334,14,'D4'))];ch('twang',1350,20,'C3 G3 C4',86);n('pfeif',1354,18,'G5',64);ch('twang',1374,20,'Ab2 Eb3 Ab3',88);n('pfeif',1378,16,'Eb5',60);herz(1396,1490,17,62);n('clv',1396,1,0,50);n('clv',1418,1,0,50);[n('pfeif',f,l,p,54) for f,l,p in((1398,8,'D5'),(1420,10,'C5'),(1432,12,'G4'))]
    zittern('st',1450,1490,'C5',16,30,2.);zittern('st',1492,1537,'F#4',36,100,1.5);zittern('st',1492,1537,'C5',26,90,1.7);herz(1492,1538,9,84);[n('twang',1492+i*11.5,9,p,90) for i,p in enumerate(('C3','Db3','D3','Eb3'))];ch('twang',1538,12,'C3 G3',80);n('pfeif',1540,9,'G5',56);zittern('st',1552,1556,'G4',90,110,1.3)
    ch('dist',1556,10,'C3 Gb3',106);n('jk',1556,3,0,110);[n('lead',1569+i*.9,1.5,mid('C5')+i*2,58) for i in range(14)]
    # he's won
    fels(1566,1652,5.,1.,('C3 G3','F3 C4','G3 D4','C3 G3'));n('jc',1566,24,0,96);[n('tb',f,l,p,88) for f,l,p in((1570,5,'G4'),(1576,5,'G4'),(1582,14,'C5'),(1602,5,'E5'),(1608,5,'D5'),(1614,16,'C5'),(1634,5,'D5'),(1640,10,'E5'))]
    n('pz',1660,3,'C4',44);n('pz',1676,3,'Eb4',44);n('mute',1700,2,'C4',86);n('tri',1700,5,0,50);n('mute',1710,3,'F#3',54);n('mute',1716,3,'F3',54);n('mute',1722,3,'C3',54)
    ch('kirche',1734,20,'C2 G2 Eb3',50);n('tb',1738,12,'Bb2',60);n('mute',1765,3,'C2',90)
    fels(1778,1832,3.6,1.,('C3 G3','D3 A3','E3 B3','F3 C4'));[n('lead',1778+i*1.1,1.4,mid('C4')+i,58) for i in range(27)];n('jc',1808,20,0,100);[n('lead',1811+i,1.4,mid('C6')-i,50) for i in range(18)]
    # 13 one sugar
    ch('dist',1846,9,'C3 G3 C4',108);n('jk',1846,4,0,114);n('jc',1846,18,0,70);[n('xy',1850+i*2.1,2,mid('G5')+(0,4,7,12,7,4)[i%6],34) for i in range(10)];matt(1870,1904,8.,.75);[n('orgel',f,l,p,54) for f,l,p in((1878,8,'E4'),(1887,6,'G4'),(1894,6,'C5'))];n('clv',1913,1,0,70);n('mute',1924,3,'F#2',56)
    n('mute',1944,3,'G2',50);n('mute',1953,3,'F2',56);n('clv',1970,1,0,50);n('mute',1984,3,'E2',50);n('pz',2004,3,'C5',74);n('tri',2004,4,0,50);[n('orgel',f,l,p,46) for f,l,p in((2014,5,'E4'),(2020,8,'C4'))]
    ch('dist',2036,8,'C3 G3 C4',104);n('jk',2036,3,0,106);n('jc',2036,16,0,64);n('bs',2036,7,'C2',104);n('pz',2044,3,'G5',50);n('mute',2060,3,'F3',54);n('mute',2064,3,'C3',54);ch('git',2078,5,'C3 G3 C4 E4',70);n('jk',2078,3,0,90);b.save()
def np_(a,e,s):
    import numpy as np;return np.arange(a,e,s)
if __name__=='__main__': noten()
