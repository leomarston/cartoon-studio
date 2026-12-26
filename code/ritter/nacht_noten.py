"""nacht_noten.py: the score for "Knight shift", 1664 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 nacht_noten.py -> nacht_music.wav
He's got a fanfare. It's got a tune that goes straight on until it hits something, then it goes back. With every piece it swallows it gets one of his instruments, till the trumpets are playing its tune and he's got an ocarina"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=1664
FAN='D4 r r A4 r D5 r r E5 F#5 G5 F#5 E5 r A4 r B4 r r D5 r B4 A4 r F#4 G4 A4 E4 D4 r r r'.split()
HF=(('D2','D3 F#3 A3'),('A2','C#3 E3 A3'),('G2','D3 G3 B3'),('D2','D3 F#3 A3'))
RUND='D5 F#5 A5 B5 A5 F#5 E5 G5 B5 D6 B5 G5 F#5 A5 E5 C#5'.split()          # round, and round
HR=('D3','D3','E3','G3','D3','A2')
def noten():
    b=Band('nacht',N);n,seq,ch=b.n,b.seq,b.ch
    def fan(i,a,e,s=5.,v=84,o=0,von=0,k=.9):
        L=(FAN*3)[von:]
        for j,p in enumerate(L):
            f=a+j*s
            if f>=e-1: break
            if p!='r':
                m=1
                while j+m<len(L) and L[j+m]=='r' and m<3: m+=1
                n(i,f,min(s*m*k,e-f+4),p[:-1]+str(int(p[-1])+o),v+(7 if j%8==0 else 0))
    def unter(a,e,s=5.,v=1.,von=0,trom=1):
        j=0
        while a+j*s<e-1:
            f=a+j*s;q=von+j;B_,K=HF[(q//8)%4]
            if q%4==0: n('tim' if q%8==0 else 'tu',f,s*2,B_,78*v)
            if q%8 in(0,3,4,6): ch('hn',f,s*.8,K,48*v)
            if trom: q%4==0 and n('sn',f,2,0,58*v);q%8 in(6,7) and n('sn',f,1,0,40*v);q%8==0 and n('jk',f,3,0,70*v)
            j+=1
    def rund(i,a,e,s=3.,v=56,o=0,von=0,r=1,k=.8,bass=None):
        """r: which way it's going"""
        j=0
        while a+j*s<e-1:
            f=a+j*s;q=(von+r*j)%16;p=RUND[q];n(i,f,s*k,p[:-1]+str(int(p[-1])+o),v+(6 if j%4==0 else 0))
            if bass and j%4==0: n(bass,f,s*3,HR[((von+r*j)//4)%4 if q<16 else 0],v*.9)
            j+=1
        return (von+r*j)%16
    def tusch(f,ps='D3 F#3 A3 D4',v=96,l=7): ch('bs',f,l,ps,v);n('tim',f,8,'D2',v);n('jc',f,18,0,v*.65)
    # midnight
    ch('tr',2,26,'D3 A3 Eb4',34);[(n('tub',f,24,'D4',92),n('gong',f,30,0,40)) for f in(16,28)];n('tub',40,24,'D4',56);n('cb',30,50,'D2',40);n('pz',44,3,'F#4',44);n('pz',50,3,'A4',46);n('pz',55,3,'E4',36);n('pz',60,3,'G4',36);n('bn',66,3,'C#3',44);n('oca',69,5,'D4',50);n('wb',77,1,0,60);n('wb',83,1,1,60);seq('bn',76,6.,'F2 E2',52,4.);seq('hn',86,2.4,'A3 D4',62,3.)
    # his rounds
    seq('st',94,1.6,'A3 B3 C#4 D4 E4 F#4',56,1.7);tusch(104,v=88);fan('tp',109,146,4.2,84);unter(109,146,4.2,.9);ch('hp',142,14,'D3 A3 D4 F#4 A4',52);n('hn',148,8,'D4',52)
    # he's really good
    ch('tr',160,20,'C#4 E4 G4',52);[n('tim',164+i*1.3,1.3,'A2',34+4*i) for i in range(12)];[(stab,n('tp',f,3,p,96),ch('bs',f,3,k,92),n('jk',f,3,0,90),seq('st',f-3,.8,r_,60,.8)) for stab,f,p,k,r_ in((0,180,'A4','A3 C#4 E4','D4 E4 F#4 G4'),(0,189,'D5','B3 D4 F#4','E4 F#4 G4 A4'),(0,196,'F#5','D4 F#4 A4 D5','F#4 G4 A4 B4'))];n('tri',206,14,0,40);seq('xy',214,1.8,'A5 F#5 D5 A4',50,1.6);seq('xy',219,1.8,'B5 G5 E5 B4',52,1.6);seq('xy',224,1.8,'D6 A5 F#5 D5',54,1.6);[n('gl',f,5,p,60) for f,p in((226,'D6'),(231,'F#6'),(236,'A6'))];fan('tp',235,252,3.6,74);unter(235,250,3.6,.7,0,0);n('hn',253,6,'A3',46);[n('pz',f,3,p,58) for f,p in((260,'A4'),(262,'F#4'),(264,'D4'))]
    # something hums
    n('cb',271,80,'D2',34);n('cel',273,3,'D6',40);n('cel',277,3,'A6',46);rund('vib',286,328,3.,48);rund('cel',298,328,3.,40,0,4);n('wb',328,1,0,70);n('cui',329,3,3,50);n('oca',332,5,'C#5',44);rund('vib',337,356,3.,50,0,13,-1);rund('cel',337,356,3.,40,0,13,-1)
    # how it looks to him
    n('tr',354,12,'D4',36);n('pz',360,4,'Eb4',54);ch('tr',367,8,'D4 Eb4 A4',62);n('xy',374,2,'C6',70);n('bn',376,6,'Eb3',50);tusch(385,'D2 Ab2 D3 Eb3 A3',118,12);n('gong',385,40,0,100);seq('tb',385,5.,'D3 Eb3 D3 Ab2',108,6.);[n('tim',385+i*2.2,2.2,'D2',74+3*i) for i in range(10)];ch('st',386,20,'D4 Eb4 A4 Bb4',84);n('ch',387,18,'D4',70);n('oca',408,3,'A4',40);n('hn',413,4,'D3',50);seq('hn',419,2.8,'A3 D4 E4',66,3.,4)
    # he throws it down
    unter(436,456,4.,.8);fan('hn',436,458,4.,64,0);tusch(459,'A2 E3 A3 C#4',84,5);n('sn',468,2,0,76);n('jk',468,3,0,76);n('sn',470,1,0,40);rund('vib',470,481,2.8,48);seq('tbf',482,1.1,'A3 G3 F3 Eb3 D3 C3 B2',66,1.2);n('oca',490,2,'D5',40);seq('cel',493,2.,'D6 r D6 r A6',44,2.);n('pz',498,3,'A4',46);seq('xy',499,1.,'D5 F#5 A5 D6 F#6',66,1.);n('jc',500,10,0,56);rund('vib',505,550,2.8,54,0,0,1,.8,'pz');rund('gt2',505,550,2.8,54,-1);n('bn',521,6,'C#3',54);seq('hn',535,3.,'F3 E3',50,3.)
    # first try
    fan('tp',550,571,3.4,88,0,8);unter(550,571,3.4,1.,8);seq('st',565,1.1,'D5 C5 B4 A4 G4 F4 Eb4 D4',68,1.2);tusch(573,'D2 A2 D3 Ab3',104,7);[n('stk',574+i*1.2,1.2,'D4' if i%2 else 'Eb4',84-6*i) for i in range(10)]
    k=rund('vib',564,590,2.6,50,0,0,1,.8);rund('gt2',564,590,2.6,46,-1);n('wb',590,1,0,72);k2=rund('vib',596,612,2.6,54,0,10,-1);rund('gt2',596,612,2.6,50,-1,10,-1);[(n('bn',f,4,p,60),n('cb',f,4,'A1',60)) for f,p in((582,'A2'),(592,'Bb2'),(600,'B2'))];seq('tbf',611,1.1,'A3 G3 F3 Eb3 D3 C3 B2 A2',74,1.2);n('oca',614,4,'G5',56);seq('bn',624,3.2,'D3 G#2 D3 G#2',52,3.);seq('cel',632,1.6,'D6 A6',44,1.6);n('tu',636,4,'D2',72);rund('vib',640,654,2.4,58);[n('tu',640+i*4.8,3,'D2' if i%2==0 else 'A2',66) for i in range(3)];n('jc',636,10,0,50)
    # so that's what it's for
    rund('vib',654,674,2.6,58,0,6,1);[n('tu',654+i*4.5,3,('D2','A2')[i%2],62) for i in range(5)];seq('bn',658,3.4,'D3 G#2 D3 G#2 D3',44,3.);n('pz',676,3,'D4',50);n('stk',682,8,'D5',90);n('gl',683,8,'D6',62);seq('whi',684,1.2,'D5 F#5 A5',50,1.3);ch('vib',690,10,'D5 F#5 A5',46);n('tp',694,6,'D5',58);[(n('tu',698+i*4.5,3,('D2','A2')[i%2],66)) for i in range(9)];rund('tp',698,740,2.6,66,0,0,1,.7);rund('vib',698,740,2.6,54,0,0,1);[n('shk',712+i*2.6,1,0,40) for i in range(10)];n('tri',728,12,0,60);n('bn',700,4,'G#2',46);n('bn',709,4,'F2',46)
    # on one leg
    unter(740,754,3.4,.9);seq('tp',742,2.2,'A4 B4 C#5 D5 E5',74,2.2,4)
    HK=('D5','F#5','A5','B5','G5','E5','C#6','D6')
    for i,p in enumerate(HK): f=754+i*8;ch('bs',f,3,('D3 F#3 A3','B2 D3 F#3','G2 B2 D3','A2 C#3 E3')[(i//2)%4],96);n('tp',f,3,p,96);n('xy',f,3,p,84);n('tim',f,4,('D2','A2')[i%2],96);n('jk',f,3,0,96);n('js',f+4,2,0,66);[n('st',f+4+j,1.,q,56) for j,q in enumerate(('D4 F#4 A4 D5' if i%2==0 else 'E4 G4 B4 E5').split())];i%2 and n('jc',f,8,0,44);rund('vib',f+2,f+8,2.,42,0,i*2)
    [n('st',818+i*1.1,1.1,('D5','Eb5')[i%2],54+2*i) for i in range(13)];ch('tr',818,14,'D4 Ab4 C5',62);seq('tbf',832,1.,'A3 G3 F3 Eb3 D3 C3 B2 A2',84,1.1);n('oca',834,4,'A5',60);n('tu',841,8,'D2',92);n('bd',841,5,0,100);seq('mar',843,1.4,'A4 F4 D4 A3',60,1.4);seq('hn',844,2.,'D3 F#3 A3 D4',70,2.4);rund('hn',850,860,2.4,56,-1)
    # and the rest
    n('oca',860,5,'D4',50);n('bn',864,4,'G#2',50);[(n('wb',f,1,0,88),n('oca',f,2,'D4' if i%2 else 'E4',58)) for i,f in enumerate((870,876,882))];rund('hn',868,884,2.7,52,-1);seq('cb',884,3.,'A2 G2 F2',56,3.);[(seq('tbf',f,.95,'A3 G3 F3 Eb3 D3 C3 B2 A2',84,1.),n('oca',f+1,3,p,62)) for f,p in((892,'A5'),(901,'B5'),(908,'D6'))];seq('whi',911,.8,'D6 B5 G5 E5 C5 A4',52,.9);n('wb',916,1,0,80);n('mar',916,2,'D3',70);seq('mar',919,2.,'A3 F3 D3',50,2.);n('oca',926,6,'D5',44);n('oca',934,7,'C#5',44)
    # tadaa
    for i,(f,p) in enumerate(((951,'D3 A3'),(960,'E3 B3'),(968,'F#3 C#4'),(974,'G3 D4'),(982,'A3 E4 C#5'))): ch('bs',f,4,p,84+4*i);n('tim',f,5,('D2','E2','F#2','G2','A2')[i],84+4*i);n('jk',f,3,0,90)
    [n('sn',976+i*1.,1,0,40+5*i) for i in range(9)];tusch(985,'D3 F#3 A3 D4 F#4',118,12);rund('tp',987,1004,2.2,92,0,0,1,.8);rund('hn',987,1004,2.2,74,-1);[n('tim',985+i*2.2,2.2,('D2','A2')[i%2],70) for i in range(8)]
    # he hasn't given up
    n('oca',1006,3,'D4',58);n('wb',1008,1,0,66);n('wb',1012,1,0,66);seq('oca',1014,3.,'D4 r A4',62,3.);[n('pz',f,3,p,58) for f,p in((1022,'D3'),(1031,'E3'),(1040,'F#3'))];n('xy',1041,3,'D6',88);n('stk',1041,8,'D3',80);n('bn',1047,6,'A2',46);[(n('cl',1056+i*5.5,3,'A4',52),n('cl',1058.7+i*5.5,3,'F4',48)) for i in range(3)];seq('whi',1075,1.2,'A5 F5 D5 B4 G4',50,1.3);n('mar',1085,3,'D3',76);n('oca',1089,5,'C#5',42);ch('hp',1090,16,'D3 A3 D4',44);rund('cel',1096,1116,3.2,46,0,0,1);n('pz',1096,8,'D3',40);n('gl',1117,10,'F#6',56);n('oca',1120,6,'F#5',46)
    # how the night goes: it's the same fanfare, only it's cleaning
    unter(1126,1238,4.,.8);k=rund('tp',1126,1238,2.67,70,0,0,1,.7);rund('xy',1126,1238,2.67,46,1);[n('shk',1126+i*2.67,1,0,30) for i in range(42)];ch('st',1126,54,'D4 F#4 A4',44);ch('st',1182,28,'G3 B3 D4',50);ch('st',1210,28,'A3 C#4 E4 G4',54);[n('gl',f,10,p,54) for f,p in((1143,'D6'),(1171,'F#6'),(1231,'A6'))];seq('st',1184,1.3,'D4 E4 F#4 G4 A4 B4 C#5 D5 E5 F#5 G5 A5 B5 C#6 D6',58,1.4,1);[n('tri',f,8,0,52) for f in(1224,1227,1230)];tusch(1233,'D3 F#3 A3 D4',84,5)
    # a crumb
    n('bn',1240,8,'F2',44);n('oca',1251,7,'D4',46);n('pz',1256,2,'A5',44);n('pz',1259,2,'E5',40);n('ob',1262,6,'C#4',40);[n('cab',1268+i*2.,1,0,34) for i in range(4)];n('wb',1278,1,0,76);n('jk',1278,2,0,50);seq('cel',1283,1.4,'A5 C#6 E6',50,1.5);ch('hp',1288,8,'D4 F#4 A4 D5',56);rund('oca',1292,1334,2.8,60,0,0,1,.8);rund('pz',1292,1334,5.6,54,-1);[(n('wb',1238+f,1,0,72),n('gl',1238+f,4,p,48)) for f,p in((64,'D6'),(76,'F#6'),(86,'A6'),(94,'D7'))];n('wb',1334,1,1,76);n('cui',1335,3,3,46);rund('oca',1344,1378,2.8,62,0,13,-1);rund('vib',1344,1378,2.8,44,0,13,-1);rund('pz',1344,1378,5.6,52,-1,13,-1);n('whi',1351,6,'A5',40);n('wb',1358,1,0,50)
    # six
    n('tub',1387,26,'D4',96);n('gong',1387,20,0,40);rund('tp',1398,1403,2.4,60);ch('tr',1403,6,'D4 Ab4 C5',72);n('xy',1403,2,'C6',74);rund('xy',1409,1424,1.6,72);[n('sn',1409+i*2.,1,0,54) for i in range(8)];seq('st',1409,1.1,'D4 E4 F#4 G4 A4 B4 C#5 D5 E5 F#5 G5 A5 B5',62,1.2);tusch(1429,'D3 A3 D4',86,4);n('cel',1436,8,'D6',52);n('cel',1439,8,'A5',40);rund('oca',1440,1454,1.7,66);rund('pz',1440,1454,3.4,56,-1);n('wb',1456,1,0,60);seq('cel',1460,2.,'A5 D6',52,2.4);ch('tr',1464,20,'E4 A4 C#5',34)
    # somebody comes in in the morning
    [n('pz',1484+i*7,3,('D3','A2')[i%2],56) for i in range(5)];seq('cl',1486,7.,'F#4 E4 F#4 A4',50,5.);ch('tr',1518,16,'C#4 G4 Bb4',40);n('vib',1528,16,'A4',40);n('pz',1531,3,'C#5',48);n('oca',1536,2,'E5',40);n('oca',1539,2,'E5',44);ch('hp',1540,10,'D3 F#3 A3 D4',46);seq('cel',1545,2.2,'F#5 A5 D6',48,3.);n('pz',1552,3,'D3',46)
    [n('shk',1561+i*2.4,1,0,36) for i in range(6)];seq('fl',1560,3.4,'D5 E5 F#5 A5',50,3.);ch('tr',1577,8,'E4 G4 Bb4',34);n('pz',1579,3,'E4',44);n('bn',1584,6,'A2',42);n('gl',1590,10,'D6',54);ch('hp',1590,8,'D3 A3 F#4',44)
    ch('sl',1596,18,'D3 A3 F#4',34);n('cel',1614,4,'D6',50);n('cel',1617,4,'A6',46);rund('vib',1618,1658,2.8,56,0,0,1);fan('hn',1618,1658,2.8,66);fan('tp',1629,1658,2.8,60,0,4);rund('oca',1618,1658,2.8,54);unter(1618,1658,2.8,.8);n('jc',1627,16,0,70);n('clp',1627,2,0,90);tusch(1656,'D3 F#3 A3 D4',90,6);b.save()
if __name__=='__main__': noten()
