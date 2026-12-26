"""noten.py: the score for "Just one lick", 1978 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 noten.py -> lick_music.wav
Her tune is a skipping one (clarinet, plucked guitar). His is three notes on a tuba that wants something and gets stuck on the last. The moon has a lullaby.
In the dark the lullaby is played over her tune, very slowly, and they fit. In the snow it's all on small bells"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=1978;A=dict(a1=0,a2=36,a3=62,a4=120,a5=154,a6=214,a7=306,a8=364,b1=404,b2=500,b3=604,b4=692,c1=804,c2=846,c3=886,c4=942,d1=1026,d2=1114,d3=1214,d4=1280,d5=1356,e1=1428,e2=1532,e3=1624,e4=1678,e5=1782)
IHR='C5 A4 F4 A4 C5 r D5 C5 A#4 G4 E4 G4 A#4 r C5 A#4 A4 F4 A4 C5 F5 r E5 D5 C5 A#4 G4 E4 F4 r r r'
HARM=(('F2','A3 C4 F4'),('C3','A3 C4 F4'),('C3','A#3 E4 G4'),('G2','A#3 E4 G4'),('F2','A3 C4 F4'),('D2','A3 D4 F4'),('C2','A#3 E4 G4'),('F2','A3 C4 F4'))
WIEGE='C5 r A4 G4 r F4 A4 r G4 C4 r r D4 r F4 A4 r G4 F4 r r F4 r r'   # three-four
def noten():
    b=Band('lick',N);n,seq,ch=b.n,b.seq,b.ch
    def begl(a,e,s,v=1.,q0=0,dick=True):                          # her walk: bass, chord, bass, chord
        j=0
        while a+j*s*2<e-1:
            f=a+j*s*2;q=q0+j;B_,K=HARM[(q//2)%8] if q%2==0 else HARM[(q//2)%8];n('ub',f,s*1.5,B_ if q%2==0 else ('C2' if B_!='C2' else 'G2'),66*v);f+s<e-1 and ch('gt',f+s,s*.7,K,46*v);dick and (n('shk',f,1,0,26*v),n('jh',f+s,1,0,30*v));j+=1
        return q0+j
    def lied(i,a,e,s,v,o=0,k=.85,von=0):
        for j,p in enumerate((IHR.split()*3)[von:]):
            f=a+j*s
            if f>=e-1: break
            if p!='r': n(i,f,min(s*k,e-f),p[:-1]+str(int(p[-1])+o),v+(6 if j%4==0 else 0))
    def er(f,v=70,s=5.,hoch=0,ende=2.2):                          # he wants some
        for k,p in enumerate(('C2','D2','D#2')): n('tu',f+k*s,s*(ende if k==2 else .85),p[:-1]+str(int(p[-1])+hoch),v+5*k);n('bn',f+k*s,s*(ende if k==2 else .85),p[:-1]+str(int(p[-1])+1+hoch),v-14+5*k)
    # noon. nobody
    ch('gt2',0,20,'F3 C4 A4',40);n('vib',4,30,'C6',34);n('vib',18,30,'A5',30);seq('cl',8,6.,'C5 A4 F4 r',40,9.);n('shk',36,2,0,24);n('shk',48,2,0,24);n('bn',38,16,'F2',40);n('bn',54,8,'E2',36)
    # three scoops
    for f,p in((10,'F4 A4'),(20,'A4 C5'),(30,'C5 F5')): ch('pz',62+f,4,p,64);n('gl',62+f,8,p.split()[1][:-1]+'6',50)
    begl(62,108,5.,.7,0,False);seq('gl',106,2.,'F5 A5 C6 F6',56,4.);ch('gt',108,10,'F3 A3 C4 F4',56)
    # now. but
    seq('cl',122,3.2,'C5 D5 E5 F5 G5',56,3.);n('xy',134,2,'E5',60);n('pz',135,4,'D#4',52)
    # that's how it is
    for a,d in((167,1),(178,0),(195,1),(206,0)): ch('pz',a,4,'F3 B3' if d else 'F3 A3 C4',56);n('cl' if not d else 'bn',a,6,'B3' if d else 'F4',50)
    for i in range(5): n('wb',168+i*2.6,1,2,30);n('wb',196+i*2.4,1,2,32)
    n('pz',221,4,'F4',46);seq('cl',226,3.,'C5 D5 E5',50,3.)
    # the shade goes. she goes too
    ch('tr',238,28,'B3 C4',26)
    for f in(247,253,259): n('pz',f,3,'F4',58);n('mar',f+1.5,3,'C5',54)
    ch('tr',266,34,'B3 C4 F#4',30);[n('pz',266+f,3,p,58) for f,p in((5,'F4'),(11,'F#4'),(17,'G4'),(22,'G#4'))];n('xy',286,2,'D6',64)
    # who's doing that
    er(320,60,6.);n('cui',336,6,1,50);ch('tb',341,10,'D#3 A3',72);n('cym',341,8,0,46);er(343,78,5.);[n('mt',348+i*4,3,('A4','G#4')[i%2],56) for i in range(4)]
    n('pz',367,4,'G4',52);ch('st',373,8,'D#4 A4 C5',74);n('xy',373,2,'D#6',72);n('pz',384,4,'F#4',54);n('sn',392,6,0,44);seq('xy',394,1.2,'F5 G5 A5 A#5 B5 C6',60,3.)
    # a big one
    q=begl(404,416,3.,.9);n('tim',416,6,'F2',50);q=begl(421,456,4.35,1.,0);lied('cl',421,456,4.35,68)
    seq('bn',457,2.4,'F3 E3 D#3 D3',60,-3.);n('tu',467,14,'C2',64);n('pz',484,4,'B3',46);n('pz',490,4,'C4',46)
    # the wrong way: the tune goes backwards
    R=IHR.split()[:16][::-1]
    for j in range(8): f=500+j*4.6;R[j]!='r' and n('cl',f,4,R[j],62)
    begl(500,532,4.6,.9,4);n('pz',530,4,'F#4',54);n('xy',536,2,'D6',60);seq('pz',543,3.,'G4 A4 A#4 B4',56,4.);n('sn',552,5,0,46)
    q=begl(558,602,2.6,1.05,0);lied('cl',558,602,2.6,74);lied('oca',558,602,2.6,58,1);[n('sn',558+i*2.6,1,0,34 if i%4!=2 else 56) for i in range(17)]
    # from above: plucked, very quick, and never where one expects it
    for j in range(int(88/2.8)): f=604+j*2.8;p=('F4','A4','C5','D#5','D5','B4','G#4','A4','C5','F5','D#5','C5','A4','F#4','G4','E4')[j%16];n('pz',f,2.4,p,58+8*(j%4==0));j%2==0 and n('ub',f,4,('F2','C2','B1','E2')[(j//4)%4],60);j%4==2 and n('js',f,2,1,46);n('jh',f,1,j%3,30)
    lied('oca',604,690,5.6,60,1);n('tri',648,8,0,46)
    # the smallest
    n('tim',704,6,'C2',50);[n('wb',712+i*9,1.5,i%2,30) for i in range(6)];n('pz',718,4,'F4',44);n('pz',728,4,'E4',44);n('pz',738,4,'D#4',40);ch('tr',724,60,'B3 F4',24)
    er(740,58,7.);er(758,72,6.,0,3.);ch('tb',776,26,'D#3 A3 C4',62);n('gong',776,30,0,50);seq('tbf',776,8.,'D#3 D3 C#3',60);n('scr',752,30,0,34)
    # he can't help it. what has he done
    ch('tr',804,24,'B4 C5 F5',46);[n('xy',812+i*2.2,2,p,50) for i,p in enumerate('F6 E6 D#6 D6 C#6 C6 B5'.split())];n('pz',830,4,'C3',54);n('mt',847,6,'A4',60);ch('st',847,6,'D4 G#4 C5',50);seq('bn',862,6.,'D#3 D3 C3',50,-2.);n('vc',862,24,'C3',46)
    # oh
    n('vn',888,14,'C5',42);n('vn',900,12,'A4',42);n('vn',912,12,'F4',44);n('vn',924,16,'G4',46);ch('sl',900,42,'F3 A3 C4',34);n('hp',924,14,'E4',40)
    lied('cl',946,966,5.,50);ch('sl',954,34,'A#3 D4 F4',40);[n('hp',956+i*3.4,6,p,44) for i,p in enumerate('F4 A4 C5 F5 A5 C6'.split())];er(964,44,6.);n('pz',988,5,'B3',42);seq('vc',998,8.,'A3 G3 F3',46,-3.);n('tu',1010,12,'F1',44)
    # who works nights
    for j,p in enumerate(WIEGE.split()[:6]): p!='r' and n('cel',1027+j*4.6,8,p,46)
    n('bn',1034,12,'C3',34);n('tub',1057,20,'F4',58);n('pz',1077,4,'C5',44);n('xy',1090,2,'F6',62);seq('gl',1092,2.,'C6 F6 A6',54);n('sn',1106,8,0,44)
    # up: every storey a tone higher
    for i in range(5):
        for j in range(8): f=1114+i*20+j*2.5;T_=('F4','A4','C5','A4','F4','A4','C5','D5');p=T_[j];K='C C# D D# E F F# G G# A A# B'.split();x=K.index(p[:-1])+12*int(p[-1])+2*i;n('cl',f,2.2,K[x%12]+str(x//12),62+3*i);n('pz',f,2,K[(x-12)%12]+str((x-12)//12),50+3*i);j%2==0 and n('ub',f,4,('F2','G2','A2','B2','C#3')[i],64);n('jh',f,1,0,30);j%4==2 and n('js',f,1,1,44)
    ch('st',1200,14,'C4 E4 G4 A#4',56)
    # ding
    n('sn',1222,6,0,44);n('pz',1228,4,'C5',56)
    for f in(1241,1256,1271): n('tub',f,30,'F4',96);n('tub',f,30,'C4',80);n('gong',f,24,0,44);n('cel',f,20,'F6',44)
    seq('cl',1246,2.4,'C5 D5 E5 F5',56);seq('cl',1262,2.4,'E5 F5 G5 A5',58)
    # what, already?
    for j,p in enumerate('C5 r A4'.split()): p!='r' and n('cel',1281+j*3,5,p,44)
    n('tub',1284,20,'F4',60);n('bn',1290,8,'C3',44);n('tub',1300,20,'F4',56);n('xy',1300,2,'B5',56);seq('bn',1311,2.4,'C3 D3 D#3 E3 F3 F#3',56,3.);ch('mt',1317,8,'D#4 A4 C5',64);n('scr',1324,8,0,40)
    for j in range(10): f=1331+j*2.5;n('bn',f,2.2,('F3','C3')[j%2],68);n('sn',f,1,0,40);n('cel',f,2.,('C6','A5','F5','A5')[j%4],50)
    # and it gets dark
    seq('hn',1356,6.,'F3 A3 C4 D#4',60,4.);ch('st',1380,14,'D#4 G4 A#4 D5',64);n('cym',1380,24,0,56);n('gong',1382,40,0,44);ch('sl',1386,46,'F3 C4 A4',44)
    s=6.
    for j,p in enumerate(WIEGE.split()):                          # the lullaby. and underneath, very slowly, her tune
        f=1388+j*s;p!='r' and n('cel',f,s*2,p,52);j%3==0 and n('hp',f,s*2.6,('F3','C3','D3','A#2','F3','C3','F3','F3')[j//3],42)
    ch('sl',1430,60,'A#3 D4 F4',42);ch('sl',1488,44,'C4 E4 G4',46)
    n('cui',1444,5,1,40);n('cui',1454,5,2,40)
    for i,p in enumerate('C3 C#3 D3 D#3 E3 F3 F#3 G3 G#3 A3 A#3 B3'.split()): n('sax',1466+i*2.4,2.6,p[:-1]+'4',38+2*i);n('vc',1466+i*2.4,2.6,p,40+2*i)
    n('pz',1503,5,'C5',56);n('gl',1503,10,'C6',52);n('sax',1512,8,'C4',40)
    # that goes to one's head
    ch('st',1534,28,'F4 A4 C5 F5',58);seq('hp',1534,1.6,'F3 A3 C4 F4 A4 C5 F5 A5 C6 F6',52);lied('oca',1540,1566,3.4,60,1);ch('gt',1546,8,'F3 A3 C4',44);n('pz',1566,4,'C4',50);ch('tr',1568,24,'B4 C5 F#5 G5',48);n('gl',1570,20,'B6',56);n('gl',1573,20,'F#6',52);seq('xy',1576,1.4,'B5 C6 '*7,50);ch('bs',1588,10,'F3 B3 D4 G#4',84);n('cym',1588,20,0,70);seq('gl',1592,1.6,'C7 B6 A6 G6 F6 E6 D6 C6 B5 A5 G5 F5 E5 D5 C5',50)
    # in July. on small bells
    for i in('gl','cel'): lied(i,1626,1678,4.4,46 if i=='gl' else 50,1 if i=='gl' else 0,1.4)
    ch('sl',1626,50,'F3 C4 A4',36);n('hp',1626,20,'F2',44)
    st=3.6;begl(1678,1780,st,1.,0);lied('cl',1678,1780,st,72);lied('gl',1678,1780,st,44,1,1.3);lied('mt',1707,1780,st,58,0,.8,8);[n('tam',1678+i*st*2+st,1,0,34) for i in range(14)];[n('clp',1678+i*st*4+st*2,1,0,46) for i in range(7)]
    # and she
    lied('cel',1784,1830,5.,46,0,1.2);ch('sl',1784,46,'F3 A3 C4',34);n('gl',1832,10,'C7',48);seq('cl',1838,3.,'C5 D5 E5 F5',52,3.);n('pz',1856,4,'B3',50);er(1862,58,4.);n('cui',1872,4,2,46);n('bn',1880,10,'F3',42);n('pz',1896,4,'E4',44);n('pz',1902,4,'F4',44);seq('cl',1906,3.2,'C5 D5 E5 F5 G5',54,3.);ch('tr',1924,14,'B4 C5 F#5',46);n('gl',1924,14,'B6',54)
    q=begl(1942,1976,3.4,1.1,0);lied('cl',1942,1972,3.4,78);lied('gl',1942,1972,3.4,50,1,1.3);ch('st',1972,5,'F4 A4 C5 F5',72);n('tu',1972,5,'F2',80);n('xy',1972,2,'F6',66);b.save()
if __name__=='__main__': noten()
