"""neu_noten.py: the score for "Good as new", 1852 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 neu_noten.py -> neu_music.wav
The same tune as on the golf course, only it's hot here: a twangy guitar, castanets, a trumpet far away. When the machine runs backwards, the tune does too, note for note.
Ten thousand years ago it had two notes and they were played on something hollow. The boss has a bolero. Whenever the hand of the dial stops somewhere, there's the last note of the tune: too low, too high, right"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=1852
LIED='E4 r G4 B4 r G4 C5 B4 r G4 F#4 r E4 F#4 G4 r | F#4 r A4 C5 r A4 D#5 C5 r B4 A4 r F#4 G4 E4 r'.replace('| ','').split()
HARM=(('E2','G3 B3 E4'),('C3','G3 C4 E4'),('A2','A3 C4 E4'),('B2','F#3 A3 D#4'))
BOL='G4 r r A4 G4 F#4 E4 r r r r r G4 r r A4 B4 C5 B4 r r r r r'.split()
def noten():
    b=Band('neu',N);n,seq,ch=b.n,b.seq,b.ch
    def geh(a,e,s,v=1.,q0=0,tr=1,rueck=False):                    # it trots
        j=0
        while a+j*s<e-1:
            f=a+j*s;q=(q0-j)%64 if rueck else q0+j;B_,K=HARM[(q//8)%4]
            if q%4==0: n('ub',f,s*1.7,B_,80*v)
            elif q%4==2: n('ub',f,s*1.7,{'E2':'B1','C3':'G2','A2':'E2','B2':'F#2'}[B_],70*v)
            else: ch('gt2',f,s*.6,K,48*v)
            if tr: n('wb',f,1,0 if q%2 else 2,(34 if q%4==0 else 22)*v);tr>1 and q%4==0 and n('jk',f,2,0,74*v);tr>1 and q%4==2 and n('js',f,2,0,60*v);tr>1 and n('jh',f,1,0,26*v)
            j+=1
        return q0+j
    def lied(i,a,e,s,v=76,o=0,von=0,k=.85,rueck=False):
        L=(LIED*4)[von:];L=L[::-1] if rueck else L
        for j,p in enumerate(L):
            f=a+j*s
            if f>=e-1: break
            if p!='r':
                m=1
                while j+m<len(L) and L[j+m]=='r' and m<2: m+=1
                n(i,f,min(s*m*k,e-f),p[:-1]+str(int(p[-1])+o),v+(6 if j%4==0 else 0))
    def bolero(a,e,s,v=60,i='tp',o=0,tr=True):
        for j,p in enumerate(BOL*3):
            f=a+j*s
            if f>=e-1: break
            p!='r' and n(i,f,s*(3 if (BOL*3)[j+1:j+2]==['r'] else 1),p[:-1]+str(int(p[-1])+o),v)
            if tr: j%3==0 and ch('gt',f,s*2.4,HARM[(j//12)%4][1],40);j%12 in(0,3,4,5,6,9,10,11) and n('wb',f,1,1,24);j%6==0 and n('ub',f,s*4,HARM[(j//12)%4][0],60)
    def ur(a,e,s,v=1.):                                           # before there was music
        j=0
        while a+j*s<e-1:
            f=a+j*s;q=j%8;n('tim',f,s*.8,('E2','r','E2','G2','E2','r','B1','r')[q] if ('E2','r','E2','G2','E2','r','B1','r')[q]!='r' else 'E2',(96 if ('E2','r','E2','G2','E2','r','B1','r')[q]!='r' else 1)*v);q in(0,3) and n('bd',f,4,0,100*v);n('stk' if 0 else 'mar',f,s*.6,('E3','B2','E3','G3','E3','B2','D3','B2')[q],62*v);q%2 and n('shk',f,1,0,36*v);j+=1
    def tusch(f,ps='E3 G3 B3 E4',v=96,l=6): ch('bs',f,l,ps,v);n('jc',f,16,0,v*.7);n('jk',f,3,0,v)
    def neu_(f,s=1.2): seq('gl',f,s,'E5 G5 B5 E6 G6 B6',56,5.);n('tri',f+6*s,10,0,50)
    def maschine(a,e,s=1.3,v=1.,rueck=False):                     # it scrubs
        j=0
        while a+j*s<e: n('st',a+j*s,s,('E3','F3','F#3','G3','G#3','A3')[(5-j if rueck else j)%6],(44+j*.8)*v);j%2==0 and n('cab',a+j*s,1,0,34*v);j%4==0 and n('tim',a+j*s,3,'E2',46*v);j+=1
    # what it does
    n('eg',2,14,'E3',70);n('clp',5,2,0,54);q=geh(8,37,4.,.8);lied('gt2',8,37,4.,70);maschine(38,62);neu_(64);tusch(70,'E3 G#3 B3 E4',74,5);seq('xy',80,1.6,'B5 E6 G#6',54);geh(74,104,4.,.8);lied('whi',76,104,4.,56,1)
    # tonight
    bolero(110,148,3.2,64,'tp');seq('vn',126,6.,'E5 D5 B4',44,6.);n('pz',148,4,'B3',50);seq('bn',164,2.6,'E3 F#3 G3 E3 F#3 G3',44,2.);n('oca',170,3,'D#5',50);n('oca',174,4,'D5',46);seq('bn',181,4.,'E2 B1 E2 B1',46,3.)
    # does that work with everything
    n('pz',199,3,'E4',50);n('pz',202,3,'B3',54);maschine(206,217,1.3,.8);neu_(218,1.);seq('cl',231,1.8,'E4 G4 B4',56);n('clp',236,2,0,56);n('pz',242,3,'E4',52);maschine(247,256,1.3,.9);neu_(256,.9);seq('cl',264,1.6,'G4 B4 E5',58);n('pz',274,3,'E4',54);maschine(277,287,1.3,1.);neu_(286,.8);n('bn',291,6,'E2',56);seq('kal',294,3.6,'E4 G4 A4 B4 D5',48,3.);n('pz',306,4,'A#4',46)
    # him
    q=geh(314,340,4.,.75);lied('tu',314,340,4.,64,-2);n('hca',340,8,'B4',50);n('hca',350,8,'E5',50);bolero(357,384,3.8,40,'cel',0,False);n('cb',357,26,'E2',34)
    # one's too late, and one's too early
    n('pz',392,4,'A#3',50);[n('bn',398+i*10,8,p,44+4*i) for i,p in enumerate(('E3','F3','F#3'))];[n('xy',408+i*1.6,1.4,('E5','B5')[i%2],56) for i in range(9)];seq('st',424,1.2,'E3 F#3 G3 A3 B3 C4 D4 E4 F#4 G4',62,1.3,2);tusch(439,'E3 A#3 E4',96,5);n('bn',444,5,'G3',50);n('bn',451,8,'G#3',54);n('pz',455,4,'F4',54)
    # good as new
    geh(464,476,3.,1.);maschine(476,496,1.2,1.1);neu_(494,1.1);tusch(502,'E3 G#3 B3 E4',80,5);n('pz',512,4,'B4',44);n('pz',517,4,'A#4',46);n('cui',522,4,3,64);seq('cel',526,3.,'E5 G5 E5',54,4.);n('tb',529,8,'A#2',72);n('tb',533,14,'A2',70);seq('cel',540,4.,'E5 G5 B5 G5',40,4.)
    # and she's early
    bolero(560,618,3.4,56,'cl',0);n('tri',592,8,0,40);[n('wb',594+i*3.4,1,1+i%2,36) for i in range(5)]
    # what does one do with it
    [n('mt',630+i*4,3,('B4','A4')[i%2],60) for i in range(8)];n('cui',626,4,0,60);seq('xy',630,1.2,'E5 G5 B5 E6',54);seq('sax',638,1.4,'E4 D#4 D4 C#4',58);seq('oca',646,1.4,'B5 A5 G5 F#5',52);n('tb',656,8,'C3',56);seq('vib',673,2.2,'E5 G#5 B5 E6',58,8.)
    # so, back
    seq('st',686,1.4,'E3 G3 A3 B3 D4 E4 G4 A4 B4 D5 E5 G5 A5 B5 D6',54,1.4,2);tusch(710,'E3 A#3 D4',100,5);n('xy',711,2,'E6',64);n('bn',718,8,'E2',50)
    q=geh(722,762,2.6,1.05,63,2,True);lied('tp',722,762,2.6,80,0,0,.85,True);lied('xy',722,762,1.3,56,1,0,.85,True)
    # not that far
    q=geh(762,784,2.2,1.05,40,2,True);lied('tb',762,808,2.2,82,-1,8,.85,True);lied('st',762,808,1.1,66,0,0,.85,True);maschine(784,808,1.2,1.2,True);seq('tb',796,1.6,'E3 D#3 D3 C#3 C3 B2 A#2 A2',86,1.6);n('gong',800,40,0,90);n('tim',800,12,'E2',110)
    n('cb',812,40,'E1',56);n('tu',820,8,'E1',60);n('mar',826,3,'E2',66);n('mar',836,3,'G2',66);n('tim',843,6,'E2',72);n('mar',850,3,'E3',66);n('tim',856,6,'E2',76);n('pz',862,4,'A#3',46);ur(866,898,3.4,.8)
    # one could get used to it
    n('tb',898,3,'E3',84);n('jc',900,14,0,80);ur(904,916,3.,.9);seq('hn',904,3.,'E3 G3 A3 B3',72,3.);tusch(918,'E2 B2 E3 G#3 B3',122,10);n('gong',918,40,0,96);n('bd',918,5,0,120)
    # and he
    for i,f in enumerate((951,959,967)): n('tim',f,8,'E2',84+14*i);n('bd',f,5,0,90+12*i);n('tu',f,6,('E1','F1','F#1')[i],80+10*i)
    n('scr',962,12,0,64);tusch(974,'E2 B2 F3 A#3',124,12);n('gong',974,50,0,100);seq('tb',991,1.4,'E3 F3 F#3 G3 G#3 A3 A#3 B3',104,1.5);ch('bs',1002,18,'E2 B2 F3 A#3 E4',116);ch('st',991,30,'E4 F4 A#4 B4',86);[n('tim',991+i*2,2,'E2',70+2*i) for i in range(14)]
    # she hasn't noticed anything
    bolero(1033,1067,3.4,52,'cl',0);n('sl',1036,24,'E5',30);n('tu',1068,5,'E1',64);n('tu',1074,3,'B1',56);seq('hp',1077,1.2,'E4 G#4 B4 E5 G#5 B5 E6 G#6 B6',58,8.);bolero(1080,1101,3.,78,'tb',-1,False);[(n('tim',f,8,'E2',100),n('bd',f,5,0,100)) for f in(1101,1110)]
    # somebody has to hold him
    q=geh(1119,1195,2.6,1.05,0,2);lied('hn',1119,1195,2.6,88);lied('tb',1119,1195,5.2,84,-1);lied('eg',1131,1179,1.3,58);[(n('tim',f,8,'E2',96),n('bd',f,5,0,100)) for f in(1128,1145,1163,1180)];seq('st',1179,1.3,'E4 F4 F#4 G4 G#4 A4 A#4 B4 C5 C#5 D5 D#5',60,1.4,2)
    # ow
    n('pz',1196,3,'E5',44);n('scr',1197,10,0,56);tusch(1207,'E2 A#2 E3 A#3',122,8);n('mt',1212,10,'F5',84);seq('st',1213,1.,'E4 F#4 G#4 A#4 C5 D5 E5 F#5 G#5 A#5 C6 D6 E6',68,1.1,1);n('cui',1226,3,3,64)
    # round, and round, and off
    for i in range(4): n('tu',1236+i*4.5,3,('E2','B1')[i%2],78);n('mt',1238+i*4.5,2,'D#4',60)
    f=1254.;i=0;s=5.2
    while f<1300: B_,K=HARM[(i//6)%4];n('ub',f,s*.9,B_,86) if i%3==0 else ch('ac',f,s*.6,K,62);lied_=LIED[(i)%32];lied_!='r' and (n('ac',f,s*.9,lied_[:-1]+str(int(lied_[-1])+1),80),n('tp',f,s*.9,lied_,84));i%3==0 and n('jk',f,2,0,86);i%3 and n('js',f,1,0,50);i+=1;s=max(1.5,s*.955);f+=s
    seq('st',1302,1.1,'E6 D6 C6 B5 A5 G5 F#5 E5 D5 C5 B4 A4 G4 F#4',70,1.2);tusch(1318,'E2 B2 E3 G3 B3',126,10);n('gong',1318,40,0,100);seq('cel',1322,1.6,'E6 D#6 E6',50)
    # without a lever
    ur(1328,1354,3.,.85);seq('vib',1348,2.,'E5 G5 B5',52,5.);seq('xy',1356,1.1,'E5 F5 F#5 G5 G#5 A5 A#5 B5',58);tusch(1363,'E3 G3 B3',84,4);n('tb',1372,10,'E2',80);n('tb',1376,6,'F2',84);n('cui',1382,4,2,74);n('pz',1383,3,'E3',60)
    # now!
    [n('pz',1390+i*3.4,2,('E3','F#3','G3','A3')[i],50+3*i) for i in range(4)];tusch(1404,'D#3 F#3 B3',86,4);n('tb',1408,8,'C3',80);n('bn',1420,8,'A#2',54);seq('mar',1424,1.4,'E4 D4 C4 B3 A3 G3',50)
    [n('pz',1436+i*3.,2,('G3','A3','B3','C4')[i],52+3*i) for i in range(4)];tusch(1457-5,'F3 A3 C4',84,4);seq('sax',1455,1.6,'E4 G4 A4 A#4 B4',66,1.6);n('gl',1462,8,'B6',56);seq('mar',1471,1.4,'E5 D5 C5 B4 A4 G4',50)
    ch('tr',1481,40,'B3 E4 F#4',36);lied('cl',1482,1508,3.2,54,0,0);lied('bn',1482,1508,6.4,56,-1,0);[n('pz',1509+i*3.6,3,('B4','A4','G4','F#4')[i],50) for i in range(4)];n('tub',1525,24,'E5',80);n('tri',1525,16,0,70);ch('hp',1525,14,'E3 G#3 B3 E4',60)
    # there he is
    lied('ob',1536,1566,4.,46);ch('sl',1540,24,'E3 G#3 B3',40);q=geh(1568,1590,2.4,1.,0,2);lied('xy',1568,1590,1.2,60,1);n('pz',1592,4,'E4',40);n('bn',1598,6,'B2',48);ch('tr',1600,14,'F#4 A4 D#5',34);n('tu',1620,5,'E1',74);n('tu',1626,3,'E1',50);n('pz',1630,4,'D#4',44);seq('hca',1633,3.,'B4 E5',50,3.);n('clp',1642,2,0,72);n('tbf',1643,4,'E3',64);n('bn',1652,4,'E2',62);seq('hp',1654,1.4,'E4 G#4 B4 E5 G#5 B5',56,8.);bolero(1658,1676,3.,60,'tp',0)
    # into the sunset
    bolero(1676,1744,4.2,82,'tp');bolero(1676,1744,4.2,60,'hn',0,False);ch('sl',1676,30,'E3 G3 B3 E4',56);ch('sl',1708,34,'C3 G3 C4 E4',56);n('jr',1676,6,0,40)
    # the fly
    lied('whi',1744,1757,4.,44,1);n('slp',1758,2,0,70);n('tu',1760,8,'E1',72);n('oca',1780,3,'D#5',54);n('oca',1786,5,'D5',50);ch('tr',1788,12,'E4 A#4',30);maschine(1800,1812,1.2,1.1,True);tusch(1808,'E2 B2 F3 A#3',104,8);seq('st',1808,1.1,'E3 F3 F#3 G3 G#3 A3 A#3 B3 C4 C#4 D4 D#4 E4 F4 F#4 G4',74,1.2,1);seq('tb',1812,2.,'E3 F3 A#3 B3',92,2.);tusch(1830,'E3 A#3 D4',92,4);lied('tp',1831,1850,1.3,84);geh(1831,1848,2.6,1.,0,2);tusch(1847,'E2 E3 G#3 B3 E4',108,5);b.save()
if __name__=='__main__': noten()
