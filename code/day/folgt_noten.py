"""folgt_noten.py: the score for "It followed me home", 1718 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 folgt_noten.py -> folgt_music.wav
The sea has a shanty, on an accordion, and it's always a bit too loud for indoors. She has her skipping tune from the first episode. The moon has his lullaby.
At the very beginning and at the very end the shanty is asleep: the same notes, very slowly, under the lullaby"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=1718
SHANTY='C4 F4 F4 F4 A4 G4 F4 C5 r A4 G4 F4 | D4 G4 G4 G4 A#4 A4 G4 D5 r C5 A#4 G4 | C5 A4 F4 A4 G4 E4 G4 F4 r C4 F4 r'.replace('| ','').split()     # six to the bar
SH=(('F2','A3 C4 F4'),('F2','A3 C4 F4'),('G2','A#3 D4 G4'),('C2','A#3 E4 G4'),('F2','A3 C4 F4'),('C2','A#3 C4 E4'))
IHR='C5 A4 F4 A4 C5 r D5 C5 A#4 G4 E4 G4 A#4 r C5 A#4 A4 F4 A4 C5 F5 r E5 D5 C5 A#4 G4 E4 F4 r r r'.split()
HARM=(('F2','A3 C4 F4'),('C3','A3 C4 F4'),('C3','A#3 E4 G4'),('G2','A#3 E4 G4'),('F2','A3 C4 F4'),('D2','A3 D4 F4'),('C2','A#3 E4 G4'),('F2','A3 C4 F4'))
WIEGE='C5 r A4 G4 r F4 A4 r G4 C4 r r D4 r F4 A4 r G4 F4 r r F4 r r'.split()
def noten():
    b=Band('folgt',N);n,seq,ch=b.n,b.seq,b.ch
    def begl(a,e,s,v=1.,q0=0,dick=True):
        j=0
        while a+j*s*2<e-1:
            f=a+j*s*2;q=q0+j;B_,K=HARM[(q//2)%8];n('ub',f,s*1.5,B_ if q%2==0 else ('C2' if B_!='C2' else 'G2'),66*v);f+s<e-1 and ch('gt',f+s,s*.7,K,46*v);dick and (n('shk',f,1,0,26*v),n('jh',f+s,1,0,30*v));j+=1
        return q0+j
    def lied(i,a,e,s,v,o=0,k=.85,von=0):
        for j,p in enumerate((IHR*3)[von:]):
            f=a+j*s
            if f>=e-1: break
            if p!='r': n(i,f,min(s*k,e-f),p[:-1]+str(int(p[-1])+o),v+(6 if j%4==0 else 0))
    def shanty(i,a,e,s,v,o=0,von=0,k=.85):
        for j,p in enumerate((SHANTY*4)[von:]):
            f=a+j*s
            if f>=e-1: break
            if p!='r': n(i,f,min(s*k,e-f),p[:-1]+str(int(p[-1])+o),v+(8 if j%6==0 else 0))
    def hopp(a,e,s,v=1.,q0=0,dick=1):                             # bass, and two on the squeezebox. it rolls
        j=0
        while a+j*s<e-1:
            f=a+j*s;q=q0+j;B_,K=SH[(q//6)%6];t=q%6
            if t==0: n('ub',f,s*2.4,B_,82*v);dick and n('bd',f,3,0,66*v)
            elif t==3: n('ub',f,s*2.4,{'F2':'C2','G2':'D2','C2':'G1'}[B_],74*v);dick and n('tam',f,2,0,44*v)
            else: ch('ac',f,s*.7,K,44*v)
            j+=1
        return q0+j
    def wiege(a,e,s,v=54,i='cel',o=0,akk=True):
        for j,p in enumerate(WIEGE*3):
            if a+j*s>=e-1: break
            p!='r' and n(i,a+j*s,s*2.2,p[:-1]+str(int(p[-1])+o),v);akk and j%6==0 and ch('hp',a+j*s,s*5,HARM[(j//6)%8][1],34)
    def tusch(f,ps='F3 A3 C4 F4',v=92,l=6): ch('bs',f,l,ps,v);n('jc',f,18,0,v*.7);n('jk',f,3,0,v)
    def platsch(f,v=90): n('jc',f,30,0,v);n('sus',f,24,0,v*.7);n('tim',f,10,'F2',v)
    # walkies
    wiege(4,70,5.2,56);shanty('ac',4,70,10.4,34,0);n('cb',0,70,'F2',38);n('tb',40,16,'D3',0+34) if 0 else n('bn',38,18,'C3',38)
    # sit. stay
    wiege(72,96,4.,46,'cel');[n('pz',76+i*3.3,2,('F4','A4','G4','C5','A4','F4')[i],44) for i in range(6)];n('tri',96,10,0,54);shanty('ac',100,122,3.6,52);seq('sl',118,5.,'F4 A4 C5 F5',46,12.);seq('hn',122,5.,'C4 F4 A4 C5',54,7.)
    # what's that
    q=begl(144,174,5.,.8);lied('cl',144,172,5.,60);seq('xy',174,1.5,'F5 G5 A5 C6',60);seq('mar',178,2.6,'C6 A5 G5 F5 D5',50);n('bn',168,14,'F2',46);seq('hca',189,2.,'C4 F4',62,2.);n('pz',200,3,'A4',46)
    # it brings it back
    seq('hca',217,2.2,'F4 A4',60,2.);seq('mar',221,2.4,'C5 D5 F5 G5 A5',48);n('pz',238,4,'B4',54);seq('ac',244,1.6,'C4 F4 A4 C5',64,1.6);q=hopp(251,279,2.4,.9);shanty('ac',251,279,2.4,74)
    # fetch
    seq('st',283,1.2,'F3 G3 A3 A#3 C4 D4 E4 F4 G4 A4',54,1.4,2);tusch(296,'F3 A3 C4 F4',84,4);seq('oca',297,1.4,'F5 G5 A5 A#5 C6 D6 E6 F6',56,1.6);shanty('ac',304,319,1.5,80,0);n('jr',304,14,0,54)
    n('pz',324,3,'C4',44);n('wb',331,2,1,40);n('pz',336,4,'F#3',46);[n('tim',340+i,2,'F2',36+5*i) for i in range(11)];n('scr',340,12,0,60);platsch(352,112);ch('bs',352,8,'F2 C3 F3 A3',100);n('cui',362,2,2,60);n('cui',364,2,0,54);q=hopp(368,380,2.4,1.);shanty('ac',368,380,2.4,82)
    # bigger
    for i in range(3): a=380+28*i;seq('st',a,1.,('F4 G4 A4 A#4 C5','G4 A4 A#4 C5 D5','A4 A#4 C5 D5 E5')[i],56);tusch(a+14,('F3 A3 C4 F4','G3 A#3 D4 G4','A3 C#4 E4 A4')[i],88+8*i,5);shanty(('ac','ac','ac')[i],a+17,a+28,2.,78,0,(0,12,24)[i]);shanty(('cl','tb','tu')[i],a+17,a+28,2.,64+8*i,(0,-1,-2)[i],(0,12,24)[i]);n('bd',a+14,4,0,90+8*i)
    # but it's lunch
    [n('tub',464+f,16,'F4',70) for f in(0,6,12)];n('bn',488,10,'E3',46);seq('ac',490,4.,'C4 A3 F3',46,4.);begl(508,524,5.,.7);lied('cl',508,524,5.,52)
    # not a very good knot
    [n('pz',526+i*3,2,('C#4','D4','D#4','E4')[i],44+3*i) for i in range(4)];n('xy',540,2,'C6',66);n('pz',550,4,'F3',44);seq('hca',562,1.6,'C4 F4 A4',60);shanty('ac',568,577,1.8,76)
    # is there somebody
    q=begl(576,604,5.,.75);lied('cl',576,604,5.,56);[n('pzb' if 0 else 'pz',578.5+i*5,3,('F2','G#2','A2','C3','A2','G#2')[i%6],56) for i in range(5)]
    n('tri',606,16,0,40);[n('hp',608+i*2,8,p,40) for i,p in enumerate('F5 A5 C6 F6 C6 A5 F5 C5'.split())];begl(626,648,5.,.75,3);lied('cl',626,648,5.,56,0,.85,6);[n('pz',628.5+i*5,3,('F2','G#2','A2','C3')[i%4],58) for i in range(4)]
    n('pz',648,3,'C#4',56);seq('bn',651,3.4,'F2 r F2 G2 A2',52);begl(668,680,5.,.6,5);n('pz',680,4,'F4',46);n('pz',687,4,'E4',42);ch('tr',690,12,'B3 F4',32);tusch(703,'F3 A3 C4 F4',74,4);shanty('ac',704,713,2.,76)
    # no
    seq('sax',717,2.2,'C4 C4 A3 r C4 C4 A3',62,1.8);seq('hca',731,3.,'F4 A4 G4 F4',56,3.);seq('vn',742,6.,'A4 G4 F4',54,7.);n('bd',776,3,0,96);n('tbf',777,5,'C3',70);seq('ac',779,4.,'C4 A3',42,4.)
    # there's a hole in it
    [n('pz',790+i*3.3,2,'C4',44) for i in range(4)];n('pz',808,4,'F#4',50);seq('cl',812,2.4,'C4 D4 E4',50);seq('fl',822,1.,'F4 G4 A4 A#4 C5 D5 E5 F5 G5 A5 A#5 C6 D6 E6 F6 G6 A6 A#6 C7',50,1.1,1)
    # lunch
    lied('ob',848,860,5.,44,0);ch('gt',848,8,'A3 C4 F4',40);seq('kal',860,1.4,'C6 F6',66);n('pz',863,3,'B4',50);n('clp',871,2,0,64);seq('kal',878,1.4,'C6 F6 A6',66);n('pz',880,3,'C5',52);seq('kal',894,1.4,'C6 F6 A6 C7',68);n('pz',896,3,'C#5',54);n('bn',901,6,'E2',56);[n('tim',904+i*4,4,'E2',72+8*i) for i in range(2)];n('scr',905,9,0,56)
    platsch(914,116);ch('bs',914,8,'C3 G3 A#3 E4',104);q=hopp(918,966,2.2,1.05);shanty('ac',918,966,2.2,86);shanty('tb',918,966,2.2,70,-1);seq('st',940,1.6,'C4 D4 E4 F4 G4 A4 A#4 C5 D5 E5 F5 G5 A5 A#5 C6',50,1.6,2)
    # and the others. it's a waltz now, they're floating
    q=hopp(968,1050,3.,.95);shanty('ac',968,1050,3.,80);shanty('st',968,1050,3.,54,1);shanty('tu',968,1050,6.,62,-2);[n('gl',972+i*9,8,('F6','A6','C6','G6')[i%4],38) for i in range(9)]
    # there was something here
    ch('tr',1052,40,'C4 F4',26);[n('mar',1056+i*3.2,2,('F4','E4','F4','D4')[i%4],40) for i in range(9)];n('pz',1068,4,'C4',40);n('pz',1082,4,'B3',40);n('bn',1088,12,'F2',44)
    # both of them are round
    seq('st',1107,1.1,'C5 D5 E5 F5 G5 A5',56);n('cui',1110,3,3,60);seq('oca',1126,1.3,'F5 A5 C6 D6 F6',54);shanty('ac',1131,1140,1.5,70);n('tr',1140,12,'C5',26);n('pz',1144,4,'F4',42);platsch(1153,92);seq('cel',1162,4.,'C5 D5 F5',50,6.);wiege(1172,1192,4.,54,'cel');seq('vib',1192,3.,'C5 F5 A5 C6',56,8.);seq('sax',1206,2.4,'C4 F4 A4',62,3.)
    # fetch!
    seq('st',1221,1.2,'C3 D3 E3 F3 G3 A3 A#3 C4 D4 E4 F4 G4 A4',54,1.4,2);tusch(1238,'F3 A3 C4 F4 A4',92,5);seq('oca',1239,1.,'C5 D5 E5 F5 G5 A5 C6',58);n('tub',1251,20,'C5',74);n('cui',1251,4,3,60);n('mt',1253,8,'F#4',58)
    for i in range(9): n('tu',1256+i*2.5,2,('F1','F#1')[i%2],56+4*i);n('cab',1256+i*2.5,1,0,36+3*i)
    n('scr',1268,10,0,56);tusch(1278,'F2 C3 F3 A3 C4',116,8);n('gong',1278,40,0,80);shanty('tb',1280,1300,2.,96);shanty('ac',1280,1300,2.,84);shanty('hn',1280,1300,2.,84);seq('st',1278,1.2,'F3 G3 A3 A#3 C4 D4 E4 F4 G4 A4 A#4 C5 D5 E5 F5 G5 A5 A#5',62,1.4,1)
    # up there
    wiege(1300,1314,4.,46,'cel',0,False);n('pz',1312,3,'C5',44);seq('ac',1316,1.6,'F4 A4 C5 F5',70);n('mt',1322,6,'B4',60);seq('st',1330,1.,'F4 G4 A4 A#4 C5 D5 E5 F5 G5 A5 A#5 C6 D6',70,1.2,2);n('xy',1334,2,'F6',66);n('cui',1342,4,3,66);n('bn',1346,8,'F2',56);[n('pz',1352+i*5,3,p,40) for i,p in enumerate(('F4','D4','A#3'))]
    # what does it look like here
    ch('sl',1370,26,'A#3 D4 F4 A4',44);[n('pz',1372+i*3.4,2,('C6','A5','F5','D5','C5','A4','F4')[i],38) for i in range(7)];n('tb',1398,8,'D3',60);n('tbf',1404,10,'C#3',66);seq('ac',1410,5.,'C4 A3 F3',44,5.);n('hn',1424,12,'C4',50);wiege(1430,1448,4.4,56,'cel');n('cb',1430,20,'F2',46);ch('sl',1432,18,'F3 A3 C4',46)
    # home
    wiege(1448,1504,4.4,64,'cel');shanty('ac',1448,1504,4.4,56);q=hopp(1448,1504,4.4,.55,0,0);wiege(1448,1504,4.4,40,'whi',0,False);seq('ac',1511,1.7,'C4 F4 A4 C5',66);n('pz',1520,3,'F4',50);seq('st',1528,1.1,'C5 D5 E5 F5 G5 A5',48);seq('hca',1532,3.,'F4 A4 C5',54,4.);n('xy',1550,2,'C#6',62);seq('tb',1551,1.2,'F3 E3 D3 C3 A#2',66);wiege(1556,1570,4.,44,'cel')
    # the next day
    n('gl',1570,8,'F6',50);q=begl(1575,1608,5.,.8);lied('cl',1575,1607,5.,60);seq('pic',1608,1.4,'F5 A5 C6',60);n('pz',1612,3,'B4',56)
    for i in range(6): n('tu',1617+i*2.5,2,('F1','F#1')[i%2],60+5*i);n('cab',1617+i*2.5,1,0,40+3*i)
    seq('vn',1620,1.6,'F5 E5 F5 E5 F5 E5 F5',56,1.5);tusch(1632,'F3 A3 C4 F4',96,5);seq('st',1633,1.,'F4 G4 A4 A#4 C5 D5 E5 F5 G5',66,1.,2);n('jc',1642,40,0,112);n('sus',1642,40,0,96);n('gong',1642,40,0,60);n('tu',1643,14,'C2',76)
    [n('pz',f,2,p,46) for f,p in((1653,'F4'),(1656,'F4'),(1661,'E4'),(1664,'E4'))];ch('tr',1668,14,'C4 F4',28);shanty('kal',1683,1718,3.,72,1);shanty('pic',1692,1718,3.,40,1,3) if 0 else None;[n('hp',1690+i*6,10,HARM[0][1].split()[i%3],40) for i in range(4)];ch('vib',1712,14,'F4 A4 C5',50);b.save()
if __name__=='__main__': noten()
