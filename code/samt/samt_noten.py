"""samt_noten.py: the score for "Cat burglar", 1928 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 samt_noten.py -> samt_music.wav
He's got a double bass, brushes and a trumpet with a hat on. She's got a lullaby. The thread plays it, too: whoever plucks it finds that out. When she fights, every hit is the next note of it. In the end his bass plays along"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=1928
SCHLAF='C5 r A4 F4 r r G4 A4 Bb4 A4 r r F4 r G4 A4 r C5 Bb4 r G4 F4 r r'.split()          # three in a bar, and it rocks
CO=dict(F=('F2','F3 A3 C4'),C=('C2','E3 G3 Bb3'),B=('Bb1','F3 Bb3 D4'))
HC=('F','F','C','F','F','B','C','F')
KATZ='G4 r C5 r Bb4 F#4 G4 r Eb4 r F4 F#4 G4 r C4 r r r G4 C5 Eb5 r D5 C5 Bb4 r Ab4 F#4 G4 r r r'.split()
WALK='C2 Eb2 G2 A2 Bb2 A2 G2 F#2 F2 Ab2 C3 B2 Bb2 G2 F2 D2'.split()
HK=('Eb3 G3 Bb3 D4','D3 F#3 A3 C4','Ab3 C4 Eb4','F3 B3 Eb4')
def noten():
    b=Band('samt',N);n,seq,ch=b.n,b.seq,b.ch
    def geht(a,e,q=10.,v=1.,q0=0,trom=1,bass='ub'):              # it walks. somebody snaps his fingers
        j=0
        while a+j*q<e-1:
            f=a+j*q;k=q0+j;n(bass,f,q*.9,WALK[k%16],84*v)
            if trom: n('jr',f,3,0,(44 if k%2 else 34)*v);k%2 and n('jr',f+q*.64,2,0,28*v);k%2 and n('slp',f,2,0,62*v);k%4==3 and n('wb',f+q*.64,1,0,26*v)
            if trom>1: k%2==0 and n('jk',f,3,0,74*v);k%2 and n('js',f,3,0,56*v)
            k%4==1 and ch('vib',f+q*.64,q*1.2,HK[(k//4)%4],34*v);j+=1
        return q0+j
    def katz(i,a,e,q=10.,v=70,o=0,von=0,k=.9,rueck=False):
        L=(KATZ*3)[von:];L=L[::-1] if rueck else L
        for j,p in enumerate(L):
            f=a+(j//2)*q+(q*.64 if j%2 else 0)
            if f>=e-1: break
            if p!='r':
                m=1
                while j+m<len(L) and L[j+m]=='r' and m<3: m+=1
                n(i,f,min(q*.5*m*k,e-f),p[:-1]+str(int(p[-1])+o),v+(6 if j%4==0 else 0))
    def schlaf(i,a,e,s=7.,v=60,o=0,von=0,beg=None,k=1.6):
        for j in range(400):
            f=a+j*s;q=von+j
            if f>=e-1: break
            p=SCHLAF[q%24]
            if p!='r': n(i,f,min(s*k,e-f+6),p[:-1]+str(int(p[-1])+o),v+(5 if q%3==0 else 0))
            if beg:
                B_,K=CO[HC[(q//3)%8]]
                if q%3==0: n('ub' if beg!='hp' else 'hp',f,s*2.6,B_ if beg!='hp' else B_[:-1]+str(int(B_[-1])+1),52)
                else: ch(beg if beg!='hp' else 'hp',f,s*1.2,K,30)
        return
    def stich(f,ps='C3 Eb3 G3 Bb3 D4',v=96,l=6): ch('bs',f,l,ps,v);n('tb',f,l,'C3',v*.8);n('jc',f,16,0,v*.62);n('jk',f,3,0,v)
    def liebe(f,l=20,v=44): ch('sl',f,l,'Bb3 D4 F4 A4 C5',v);seq('gl',f,1.6,'F5 A5 C6 E6 G6',46,6.);n('tri',f+8,12,0,40)
    # what he's after
    ch('tr',2,70,'C3 G3',40)
    for i,(f,p) in enumerate(((8,'C6'),(12,'Gb5'),(15,'B5'),(18,'F5'),(20,'E6'),(22,'Bb5'))): n('vib',f,14,p,50+3*i);n('pz',f,3,p[:-1]+'3',40)
    seq('ub',36,3.,'G2 F#2 F2 E2',70,3.2,4);n('cb',47,24,'Eb2',60);ch('vib',52,14,'C4 Eb4 G4 D5',52);n('pz',58,3,'G3',44);seq('mt',64,3.2,'G4 Bb4',64,3.);n('slp',71,2,0,70)
    # how he gets there
    q=geht(74,186,10.,.95);katz('mt',74,98,10.,74);stich(98,'C3 Eb3 G3 A3',72,4);katz('mt',104,122,10.,74,0,8);stich(122,'D3 F#3 C4 Eb4',76,4);seq('cl',128,3.3,'C5 D5 Eb5 F#5 G5',58,3.);seq('st',137,2.,'G4 Ab4 Bb4 B4 C5 D5 Eb5 F5 F#5',60,2.,3);stich(158,'Ab2 Eb3 Gb3 C4 F4',88,8);seq('mt',168,3.4,'G4 r C5 Bb4',70,3.);seq('sax',180,2.4,'C4 Eb4 F#4',64,2.4);stich(187,'C3 G3 Bb3 Eb4 A4',92,7);n('slp',190,2,0,110)
    # a fair exchange
    q=geht(206,290,12.,.72,4);seq('hp',217,1.3,'C4 Eb4 F#4 A4 C5 Eb5 F#5',44,8.);seq('bn',228,3.2,'G3 F#3 F3',50,3.);ch('gl',243,14,'G5 C6 D6 G6',50);katz('mt',242,254,12.,60);seq('bn',248,3.,'C3 r Eb3 r D3 C3',56,2.6);n('tri',272,16,0,60);n('xy',272,3,'C6',56);n('shk',279,6,0,60);seq('pz',280,3.,'G3 C4',44);seq('st',292,1.,'C4 D4 Eb4 F4 G4 A4 B4 C5',66,1.2,4)
    # the way home
    q=geht(300,356,7.33,1.12,0,2);katz('tp',300,356,7.33,92);katz('sax',300,356,7.33,76,-1);ch('st',300,26,'C4 Eb4 G4',52);ch('st',326,28,'C4 F4 Ab4',56);[stich(f,p,86,4) for f,p in((311,'F3 Ab3 C4 Eb4'),(338,'G3 B3 D4 F4'))]
    # only because he can
    seq('gl',362,1.5,'C5 Eb5 G5 A5 C6 Eb6 G5 Bb5 D6 F6',50,2.);geht(356,378,7.33,1.,8,2);ch('tr',378,22,'F#3 A3 C4 Eb4',62);seq('st',378,2.,'Eb5 D5 C5 B4 Bb4 A4 Ab4 G4 F#4 F4',64,2.);seq('whi',380,3.,'Eb6 D6 C6 Bb5 A5 G5',44,3.);stich(400,'C3 G3 Bb3 D4 G4',90,5);n('cui',403,3,3,44);n('cui',408,3,0,40);seq('mt',413,3.2,'G4 Bb4 C5',70,3.2);ch('gl',416,14,'C6 G6',52)
    # down
    seq('st',422,1.2,'G5 F5 Eb5 D5 C5 Bb4',60,1.3);n('bd',430,5,0,90);n('ub',430,10,'C2',90);geht(436,470,10.,.7,1);katz('mt',440,452,10.,58,0,18);seq('vib',448,1.6,'C5 Eb5 G5 C6 G5 Eb5 C5',46,2.);n('slp',460,2,0,96);ch('vib',462,8,'C4 Eb4 G4 D5',44)
    # somebody's still up
    schlaf('kal',476,516,5.,58,0);schlaf('cel',476,516,5.,44,0,0,'hp')
    # don't look
    schlaf('kal',516,530,4.6,62,0,9);n('ub',531,8,'C2',70);n('pz',536,3,'F#3',52);n('oca',543,4,'Eb5',46);schlaf('kal',548,557,4.5,66,0,12);seq('bn',558,2.6,'G3 F#3',56,2.4);seq('whi',560,3.2,'G5 C6 Bb5',44,3.);n('pz',568,3,'B3',54);schlaf('kal',572,579,3.5,72,0,15);n('pz',581,3,'D4',58);n('clp',584,2,0,84);n('tb',584,5,'Bb2',74);schlaf('kal',591,597,2.5,80,0,18);ch('tr',596,8,'E4 G4 Bb4',50);liebe(602,16,50)
    # and there he goes
    [n('shk',622+i*2.4,1,0,34+3*i) for i in range(9)];[n('wb',622+i*4.8,1,i%2,34+4*i) for i in range(5)];ch('tr',620,24,'C4 E4 Bb4',40);seq('whi',645,1.2,'C5 E5 G5 Bb5 C6',58,1.4);seq('st',649,1.,'C6 Bb5 G5 E5 C5',66,1.2);n('jc',654,16,0,90);n('bd',654,5,0,100);schlaf('xy',654,684,2.4,76,1);schlaf('ac',654,684,2.4,70,0,0,'gt2');schlaf('pic',654,684,2.4,46,1)
    # nothing happened
    schlaf('ob',684,704,6.,52,0,0,'hp');n('pz',704,4,'C5',66);n('pz',707,4,'C4',60);n('oca',711,6,'F#5',50);n('bn',716,5,'B2',56);stich(721,'B2 F3 A3 D4',78,4);seq('whi',730,3.4,'G5 C6 Bb5 F#5 G5',50,3.);geht(738,762,10.,.7,0)
    # over all of it
    q=geht(762,846,7.33,1.1,0,2);katz('tp',762,846,7.33,86);katz('sax',762,846,7.33,72,-1);schlaf('kal',766,846,7.33,62,1);seq('gl',797,1.5,'C5 Eb5 G5 A5 C6 Eb6 G5 Bb5',48,2.);seq('gl',826,1.5,'C6 A5 F#5 Eb5 C6 A5 F#5',48,2.);stich(779,'F3 Ab3 C4 Eb4',80,4);stich(818+7,'G3 B3 D4 F4',84,4)
    # click
    n('ub',847,10,'C2',76);seq('mt',850,3.2,'G4 C5',56,3.);n('pz',861,5,'C5',84);n('bn',864,5,'Eb3',50);n('pz',872,3,'A3',46);seq('whi',875,3.,'G5 F5',40,3.);n('pz',879,5,'C5',92);seq('tb',880,1.3,'Bb3 A3 Ab3 G3',84,1.4);n('tu',883,8,'C2',90);n('jc',883,12,0,72);n('tu',892,5,'G1',48)
    # it makes a sound
    n('tr',898,10,'G4',28);[(n('stk',898+f,12,p,84),n('hp',898+f,16,p,66),n('pz',898+f,8,p,80)) for f,p in((12,'C5'),(21,'A4'),(29,'F4'),(33,'G4'))];ch('hp',935,8,'F3 A3 C4',40);n('bn',939,4,'B2',56);seq('st',943,1.6,'Bb3 B3 C4',52,1.7);[n('stk',953+i*1.15,1.2,'C5' if i%2 else 'B4',100-4.6*i) for i in range(15)];n('eg',953,18,'C3',100);[n('mar',954+i*2.3,2,'C3' if i%2 else 'Db3',70-5*i) for i in range(7)];n('cui',953,5,0,70)
    # running
    [n('xy',970+i*2.,1.4,('C5','G5')[i%2],62) for i in range(14)];ch('tr',970,28,'C4 Eb4 F#4',58);geht(970,998,6.,1.,0,2);seq('st',984,1.75,'C5 D5 Eb5 E5 F5 F#5 G5 Ab5',62,1.8,3);schlaf('kal',998,1014,4.,66,0);schlaf('cel',998,1014,4.,46);[n('xy',1014+i*1.7,1.3,('G5','C6')[i%2],64) for i in range(14)];ch('tr',1014,24,'F#4 A4 C5 Eb5',66);geht(1014,1038,5.,1.,5,2);seq('tb',1014,6.,'C3 D3 Eb3 F#3',80,6.)
    # he only has to let go
    n('vc',1040,10,'C3',52);n('pz',1044,4,'F#3',46);ch('vib',1050,10,'C5 E5 G5',52);seq('mt',1058,3.3,'G4 C5',58,3.);n('ub',1064,5,'C2',60);n('wb',1070,1,0,50);n('pz',1074,3,'B3',46);seq('vn',1079,3.,'Eb5 D5 C5',56,3.2);liebe(1086,8,60);seq('st',1091,.9,'C6 Bb5 A5 G5 F5 Eb5 D5 C5',72,1.);n('tub',1098,8,'C4',36)
    # all the way back
    for j in range(14): n('kal',1102+j*(1.7-.045*j),1.4,'C5 A4 F4 G4 A4 Bb4 A4 F4 G4 A4 C5 Bb4 G4 F4'.split()[j],70+3*j)
    katz('tp',1120,1155,4.4,92,0,0,.8,True);katz('xy',1120,1155,2.2,70,1,0,.8,True);geht(1120,1155,4.4,1.1,3,2);seq('st',1120,1.1,'G5 F5 Eb5 D5 C5 B4 Bb4 A4 Ab4 G4 F#4 F4 E4 Eb4 D4 Db4 C4 B3 Bb3 A3 Ab3 G3 F#3 F3 E3 Eb3 D3',62,1.2);stich(1124,'C3 F#3 A3 Eb4',92,4);stich(1147,'B2 F3 A3 D4',108,6);stich(1160,'C2 G2 C3 Eb3 G3',118,9);n('gong',1160,40,0,84);seq('cel',1163,1.6,'C6 B5 C6',44)
    # now he's angry
    seq('tb',1174,2.6,'C3 Db3',74,2.6);n('tim',1179,8,'C2',86);n('tim',1185,8,'C2',94);n('xy',1187,2,'C6',80);n('xy',1191,2,'Eb6',84);ch('tr',1196,10,'C4 F#4 B4',72);stich(1206,'C3 F#3 B3 Eb4',108,8);[n('tim',1206+i*2.,2,'C2',84-4*i) for i in range(6)]
    # she still doesn't look
    def kampf(a,e,s=4.,v=1.):
        j=0
        while a+j*s<e-1: f=a+j*s;n('tim',f,s,('C2','C2','Eb2','C2','F#2','C2','G2','C2')[j%8],(94 if j%2==0 else 62)*v);j%2==0 and n('jk',f,3,0,92*v);j%4==2 and n('js',f,3,0,80*v);n('shk',f,1,0,40*v);j%4==0 and ch('bs',f,3,('C3 Eb3 G3','C3 F#3 A3')[(j//4)%2],80*v);j+=1
    kampf(1218,1235);seq('st',1221,1.2,'C5 D5 Eb5 F#5 G5 A5 B5 C6',70,1.3,2);seq('kal',1226,2.6,'C5 A4 F4',56,2.6);n('tu',1235,6,'C2',86);n('bn',1239,5,'Eb3',50);kampf(1244,1264);seq('tp',1248,2.4,'C5 Eb5 F#5 A5 C6',84,2.2);seq('kal',1252,2.6,'G4 A4 Bb4',56,2.6);n('tu',1264,6,'F#1',86);seq('bn',1267,2.6,'C3 Eb3 F#3',58,2.4)
    for i,p in enumerate('C5 A4 F4 G4 A4 Bb4 A4 F4 G4'.split()): f=1276+i*4;n('xy',f,3,p[:-1]+'6' if p[-1]=='5' else p[:-1]+'5',100);n('tp',f,3,p,84);ch('bs',f,2.4,('F3 A3 C4','C3 E3 Bb3','F3 A3 C4')[(i//3)%3],84);n('jk',f,3,0,90);n('js',f+2,2,0,54);n('tim',f,3,('F2','C2')[i%2],84)
    n('wb',1313,1,0,96);n('kal',1313,8,'A5',86);n('cui',1318,4,3,56);seq('tb',1329,2.2,'C3 Db3 D3',76,2.);[n('tim',1334+i*1.4,1.4,'C2',56+8*i) for i in range(6)];seq('st',1342,1.2,'C4 Eb4 F#4 A4 C5 Eb5 F#5 A5 C6 Eb6 F#6 A6',68,1.4,3);ch('bs',1342,15,'C3 F#3 A3 Eb4',92);n('sus',1342,16,0,76);[n('tim',1343+i*1.3,1.3,'F#2',66+3*i) for i in range(11)]
    # one moment
    n('tri',1363,12,0,70);n('kal',1363,6,'C5',60)
    for j,p in enumerate('F2 r C3 F2 r C3 G2 r D3 G2 r D3 F2'.split()): p!='r' and n('ub',1373+j*3.4,3.2,p,56);j%3==1 and ch('vib',1373+j*3.4,4,'A3 C4 E4 G4' if j<6 else 'Bb3 D4 F4 A4',38);n('shk',1373+j*3.4,1,0,24 if j%3 else 32)
    [n('kal',1372+k,5,p,76) for k,p in((8,'A4'),(17,'Bb4'),(26,'C5'))];n('clv',1414,2,0,60);seq('st',1420,1.,'C6 A5 F#5 Eb5 C5 A4 F#4 Eb4',74,1.1);n('tim',1427,8,'C2',90)
    # she looks up
    n('cb',1436,24,'C2',46);n('gong',1443,24,0,104);n('tri',1444,12,0,60);ch('tr',1446,14,'C3 G3 Db4',66);n('tb',1447,10,'C2',90)
    for i,p in enumerate('C5 A4 F4 G4 A4 C5'.split()): f=1460+i*4;ch('bs',f,3.4,('F2 F3 A3 C4','D3 F3 A3','C3 E3 G3','Bb2 D3 F3','A2 C3 F3','C3 E3 Bb3')[i],112);n('tp',f,3.4,p,104);n('xy',f,3,p[:-1]+str(int(p[-1])+1),96);n('tim',f,4,'F2',104);n('jk',f,3,0,110);n('js',f+2,2,0,72)
    n('jc',1484,20,0,96);seq('hp',1484,.8,'C6 A5 F5 E5 C5 Bb4 A4 F4 E4 C4 Bb3 A3 F3',70,6.);[n('mar',1485+i*1.1,1.2,('F4','C4','A4','C4')[i%4],62) for i in range(14)]
    # it fits
    schlaf('bn',1504,1530,5.,62,-2,0);n('pz',1514,3,'F3',46);n('pz',1524,3,'A3',50);n('pz',1531,3,'C4',50);seq('tb',1538,2.4,'C3 F#3',78,2.4);seq('tbf',1545,2.2,'F3 E3 Eb3 D3',70,2.2);n('oca',1549,5,'D5',46);n('bn',1560,6,'C3',48);n('tr',1568,20,'B4',34);n('cui',1570,2,3,40);n('cui',1576,2,3,40);seq('whi',1574,2.,'B5 Bb5 A5 Ab5 G5 F#5',46,2.2);n('tu',1586,8,'F1',104);n('bd',1586,5,0,116);n('jc',1586,12,0,60);n('kal',1596,6,'C5',56);n('kal',1601,6,'F5',52)
    # that's that
    schlaf('ob',1610,1692,4.6,58,0,0,'hp');schlaf('kal',1610,1692,4.6,36,1);n('tu',1634,5,'F1',54);seq('xy',1642,3.,'C6 G5',56,2.);n('pz',1647,2,'E5',56);n('wb',1651,1,1,60);seq('gl',1655,1.5,'F5 A5 C6 F6 A6',50,6.);seq('whi',1674,4.6,'C6 A5 F5',36,4.);n('pz',1692,3,'F3',50)
    # a warm room. his bass plays along
    def warm(a,e,s,von=0,v=1.):
        j=0
        while a+j*s<e-1:
            f=a+j*s;q=von+j;B_,K=CO[HC[(q//3)%8]];n('ub',f,s*.9,(B_,{'F2':'A2','C2':'E2','Bb1':'D2'}[B_],{'F2':'C3','C2':'G2','Bb1':'F2'}[B_])[q%3],70*v);n('jr',f,2,0,30*v);q%3==2 and n('slp',f,2,0,54*v);q%3 and ch('vib',f,s,K,24*v);j+=1
    warm(1704,1764,5.);schlaf('ac',1704,1764,5.,58,0);schlaf('cl',1704,1764,5.,46,0);n('bd',1728,5,0,60);n('tu',1728,5,'F2',60);n('tri',1752,14,0,66);n('gl',1752,10,'C7',52)
    n('pz',1766,3,'F3',50);n('pz',1769,3,'E3',44);n('pz',1774,3,'A3',50);n('pz',1777,3,'G3',44);stich(1787,'F3 A3 Eb4',62,3);n('tu',1795,5,'F2',66);n('tu',1799,4,'C2',56)
    warm(1806,1850,4.,0,1.05);schlaf('kal',1806,1850,4.,74,0);schlaf('ac',1806,1850,4.,50);schlaf('pic',1822,1850,4.,36,0,4);seq('mt',1814,3.6,'G4 C5 Bb4 F#4',46,3.);liebe(1828,12,40);ch('ac',1850,10,'F3 A3 C4 F4',54);n('ub',1850,10,'F2',66);n('cel',1852,8,'C6',40);n('cel',1855,8,'F6',36)
    # click, click
    seq('st',1861,1.1,'G5 F5 Eb5 D5 C5 Bb4',54,1.2);n('ub',1868,8,'C2',86);n('bd',1868,4,0,80);geht(1874,1888,7.,.8,2);seq('cl',1872,3.2,'G4 r C5 Bb4',66,3.);schlaf('kal',1890,1916,4.4,60,0);ch('tr',1896,20,'E4 G4 Bb4 D5',40);liebe(1908,11,56);n('slp',1920,2,0,110);n('ub',1920,6,'C2',84);b.save()
if __name__=='__main__': noten()
