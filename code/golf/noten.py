"""noten.py: the score for "What's under hole nine", 2093 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 noten.py -> neun_music.wav
One tune for both of them. The small one plays it on a clarinet and a xylophone, twice as fast as it's meant. The tall one plays it on a bassoon, half as fast. When they work together, the two speeds fit on top of each other.
The boss has four bars of a lullaby. What's under hole nine has a tuba, a gong and all the time in the world"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=2093
LIED='G4 r B4 D5 r B4 E5 D5 r B4 A4 r G4 A4 B4 r | A4 r C5 E5 r C5 F#5 E5 r D5 C5 r A4 B4 G4 r'.replace('| ','').split()
HARM=(('G2','G3 B3 D4'),('E2','G3 B3 E4'),('A2','A3 C4 E4'),('D2','F#3 A3 C4'))
WIEGE='D5 r B4 r G4 r A4 B4 r r r r C5 r A4 r F#4 r G4 r r r r r'.split()
def noten():
    b=Band('neun',N);n,seq,ch=b.n,b.seq,b.ch
    def geh(a,e,s,v=1.,q0=0,tr=1,gt='gt'):                        # bass on one, guitar behind it. s: an eighth
        j=0
        while a+j*s<e-1:
            f=a+j*s;q=q0+j;B_,K=HARM[(q//8)%4]
            if q%4==0: n('ub',f,s*1.7,B_,78*v)
            elif q%4==2: n('ub',f,s*1.7,{'G2':'D2','E2':'B2','A2':'E2','D2':'A2'}[B_],70*v)
            else: ch(gt,f,s*.6,K,50*v)
            if tr: n('jh',f,1,0,(22 if q%2==0 else 36)*v);tr>1 and q%4==0 and n('jk',f,2,0,72*v);tr>1 and q%4==2 and n('js',f,2,0,58*v)
            j+=1
        return q0+j
    def lied(i,a,e,s,v=76,o=0,von=0,k=.85):
        L=(LIED*4)[von:]
        for j,p in enumerate(L):
            f=a+j*s
            if f>=e-1: break
            if p!='r':
                m=1
                while j+m<len(L) and L[j+m]=='r' and m<2: m+=1
                n(i,f,min(s*m*k,e-f),p[:-1]+str(int(p[-1])+o),v+(6 if j%4==0 else 0))
    def wiege(a,e,s,v=54,i='cel',o=0):
        for j,p in enumerate(WIEGE*3):
            if a+j*s>=e-1: break
            p!='r' and n(i,a+j*s,s*2,p[:-1]+str(int(p[-1])+o),v)
            j%6==0 and ch('gt',a+j*s,s*4,HARM[(j//12*2)%4][1],30)
    def riese(f,v=100,l=14,p='G1'): n('tu',f,l,p,v);n('tbf',f,l,p[:-1]+'2',v-14);n('tim',f,l,'G2',v);n('bd',f,4,0,v);n('gong',f,l*3,0,v*.55)
    def tusch(f,ps='G3 D4 G4 B4',v=96,l=6): ch('bs',f,l,ps,v);n('jc',f,16,0,v*.7);n('jk',f,3,0,v)
    # all of it
    q=geh(0,60,6.,1.,0,1);lied('ob',0,42,6.,58,0);[(ch('pz',f,4,'G4 B4',60),n('wb',f+1,1,2,44)) for f in(0,16,28)];seq('bn',42,3.,'D3 E3 F#3 G3',60,3.);n('clp',61,2,0,60);n('pz',63,4,'C#4',62);n('pz',66,4,'C#5',62)
    # the time it takes
    seq('gl',88,1.3,'G5 A5 B5 D6 E6 G6 B6',58,3.);n('tri',98,8,0,50);n('sl',102,6,'D4',50);n('tu',109,5,'G1',72);wiege(112,134,3.2,50,'cel')
    # not me
    n('cl',134,6,'D4',52);n('bn',140,6,'C#3',52);n('pz',147,3,'G4',50);n('pz',150,3,'C#5',50);lied('whi',160,186,3.2,60,1);lied('oca',161.6,186,3.2,42,0,2);seq('tr',172,1.,'G5 F5 E5 D5 C5 A4',44);n('slp',187,3,0,70);n('tb',190,10,'C#3',50);n('tb',194,10,'C3',46)
    # or
    n('gl',206,10,'G5',62);n('gl',208,10,'D6',58);seq('cl',213,2.2,'D5 E5 F#5 G5',60,3.);tusch(222,'G3 B3 D4',70,5);seq('xy',226,2.,'G5 B5 D6 G6',62,2.)
    # this is how it's done
    for a,e,s in((250,266,4.2),(270,286,2.9),(289,299,1.65)):
        j=0
        while a+j*s<e: n('sax',a+j*s,s*.7,('D3','G#2')[j%2],56+j);n('cui',a+j*s,1,(j%2)*2,40);n('cab',a+j*s,1,0,34);j+=1
    seq('bn',268,2.,'E3 D3',36,2.);n('bn',287,10,'A2',34)
    n('jr',300,6,0,40);seq('st',300,1.1,'G3 A3 B3 C4 D4 E4 F#4 G4',60,1.5);tusch(309,'G3 D4 G4 B4 D5',110,6)
    # where it goes
    q=geh(329,379,3.,1.,0,2);lied('xy',329,364,1.5,74,1);lied('cl',329,364,1.5,60,0);seq('mar',364,2.6,'G4 A4 B4 C5 D5',56,2.);n('sn',371,8,0,44);n('cui',381,4,3,64);n('pz',383,3,'D4',60);n('tub',384,16,'G4',40)
    # yes
    tusch(395,'G3 B3 D4 G4',100,6);q=geh(405,435,3.,1.1,0,2,'eg');lied('sax',405,431,3.,84);lied('tp',405,431,3.,70,0);tusch(431,'D3 F#3 C4',84,4);lied('bn',437,460,6.,56,-1);n('ub',437,10,'G2',56)
    # give it back
    [n('mar',451+i*3.6,2,('G3','G#3','A3','G#3')[i%4],46) for i in range(5)];n('cl',470,4,'E4',54);n('cl',474,8,'D#4',50);[n('pz',481+i*3,3,p,48) for i,p in enumerate(('B3','A#3','A3'))];seq('xy',491,2.,'G5 D6',62,2.);n('bn',496,3,'C#3',70);n('bn',504,10,'G2',52)
    # in
    for j in range(6): n('pz',513+j*7,4,('G2','D3','G#2','D3','A2','D#3')[j],52);n('wb',516.5+j*7,1,3,34)
    n('bn',530,18,'A#2',46)
    # what's down there
    n('cb',555,60,'G1',50);ch('tr',557,30,'C#4 G4',26);[n('vib',560+i*6,8,('G4','C#5','F#4','C5','G#4')[i],36) for i in range(5)];[n('gl',589+i*1.3,1,('F#6','G6')[i%2],34) for i in range(6)];n('tu',589,6,'C2',64);n('tu',599,8,'C#2',74);n('tu',608,8,'D2',86);seq('st',600,1.2,'C#4 D4 D#4 E4 F4 F#4 G4 G#4 A4 A#4 B4 C5',44,1.4)
    # it breathes in
    seq('bn',619,2.6,'G2 G#2',62,2.);n('pz',624,3,'C#4',56);seq('bn',629,2.6,'G2 G#2 A2',72,2.);n('xy',636,2,'C#6',60)
    for j in range(24): n('st',643+j,1.2,('G3','A#3','C#4','E4','G4','A#4','C#5','E5','G5','A#5','C#6','E6')[min(11,j//2)],44+2.4*j);j%2==0 and n('tim',643+j,2,'G2',36+3*j)
    n('scr',645,22,0,64);n('sus',645,22,0,60);n('cel',674,6,'D5',34)
    # bless you
    tusch(687-4,'G2 D3 G3 B3 D4',124,10);n('gong',683,60,0,96);ch('st',683,18,'G3 D4 G4 B4 D5 G5',110);seq('st',690,1.2,'G6 F#6 E6 D6 C6 B5 A5 G5 F#5 E5 D5 C5 B4 A4 G4 F#4 E4 D4 C4 B3',66,1.6,-1);n('jc',683,30,0,110)
    # look at that
    n('tu',727,5,'G1',96);n('bd',727,3,0,90);n('mar',733,3,'G4',70);n('mar',741,3,'D4',58);n('mar',747,3,'B3',50);seq('cl',752,1.8,'D4 G4 B4',56,2.);[n('gl',f,10,p,56) for f,p in((757,'G6'),(761,'B6'),(765,'D7'),(769,'E7'))];ch('hp',768,12,'G3 B3 D4 G4',54);seq('sax',772,3.,'D4 E4 G4',66,3.)
    # five. and up
    tusch(789,'G3 B3 D4 G4 B4',104,8);q=geh(797,821,6.,.8,0,1);lied('cl',797,821,3.,60);lied('bn',797,821,6.,60,-1)
    for j in range(20): n('sl',800+j*2,3,48+j+(0 if j<20 else 0),24+2*j)
    n('pz',822,3,'D4',54);n('pz',830,3,'C#5',60);ch('tr',830,16,'C#4 G4 D5',48)
    # it wasn't a hill
    riese(849,104,18,'G1');seq('tb',849,3.,'G2 A2 A#2 C3 D3',88,3.);riese(873,116,20,'A1');seq('tb',873,3.,'D3 E3 F3 G3 A3 A#3',94,3.);seq('hn',873,3.,'D4 E4 F4 G4 A4 A#4',90,3.);ch('bs',893,24,'G2 D3 G3 A#3 D4',104);n('gong',893,50,0,84);ch('st',893,22,'G4 A#4 D5 G5',80);seq('tu',899,3.4,'G2 F2 D2 C2 A#1',72,6.);n('pz',915,3,'G5',44);n('pz',918,3,'C#6',44)
    # and he
    wiege(939,980,3.4,60,'cel');wiege(939,980,3.4,36,'whi',0)
    # one, two, three
    lied('cl',979,990,3.,50);riese(991,104,10);seq('xy',993,1.4,'G5 F#5 F5 E5 D#5 D5 C#5 C5 B4 A#4 A4',68,1.3);tusch(1009,'G3 B3 D4',84,4);q=geh(1012,1028,4.,.8,0,1)
    riese(1029,114,10,'A1');seq('st',1031,1.4,'A4 C5 E5 A5 C6 E6 C6 A5 E5',62,1.3);seq('oca',1041,1.2,'E5 F#5 G5 A5',56);tusch(1045,'A3 C4 E4',90,4);q=geh(1050,1068,4.,.8,2,1);lied('bn',1050,1068,4.,54,-1,6)
    riese(1069,124,12,'A#1');seq('st',1071,1.,'A#3 C4 D4 E4 F#4 G#4 A#4 C5 D5 E5 F#5 G#5 A#5 C6 D6 E6 F#6',66,1.4,1);n('jr',1071,16,0,54);[n('pz',1071+i*2,2,('A#3','E4')[i%2],62) for i in range(8)];tusch(1088,'D3 A3 D4 F#4',104,5);wiege(1096,1130,3.4,54,'cel')
    # a hat
    wiege(1130,1140,3.4,50,'cel');seq('oca',1139,1.2,'D5 C5 A4',50);ch('tr',1145,16,'C#4 G4 C5',52);n('tim',1145,16,'D2',38);n('xy',1160,2,'G5',66);n('clp',1162,2,0,60);wiege(1167,1187,3.4,46,'cel');n('bn',1172,8,'G2',50);seq('vib',1186,2.4,'D5 F#5 A5 D6',60,8.);n('tri',1192,10,0,46)
    # the same, only bigger
    n('tu',1201,8,'G1',60);n('tu',1210,3,'D2',50);n('sl',1217,6,'C#4',44);n('slp',1220,2,0,40);n('tu',1226,7,'C#2',50);seq('cl',1232,2.2,'G4 A4',46,2.);seq('vib',1241,2.4,'D5 F#5 A5 D6',62,8.);[n('cui',1251+i*4,2,i%2,42) for i in range(3)]
    # who's the ball
    q=geh(1265,1330,5.,.7,0,1);seq('tb',1272,1.2,'G2 B2 D3 G3 B3',70,1.4);lied('bn',1280,1298,5.,54,-1);n('xy',1299,2,'C#6',64);n('pz',1299,3,'C#4',60);[n('cl',1307+i*2.1,1.8,('F#5','F5')[i%2],52) for i in range(7)];seq('cl',1323,3.4,'E4 D4 B3',50,3.);n('wb',1331,2,3,60);n('pz',1340,3,'G3',56)
    # this is how he does it
    for a,e,s in((1345,1365,7.4),(1367,1383,5.)):
        j=0
        while a+j*s<e: n('tu',a+j*s,s*.8,('D2','G#1')[j%2],64+3*j);n('bn',a+j*s,s*.8,('D3','G#2')[j%2],56+3*j);n('cui',a+j*s,2,(j%2)*2,40);j+=1
    seq('st',1383,1.1,'G2 A2 B2 C3 D3 E3 F#3 G3 A3',72,1.4,3);n('scr',1383,9,0,56);tusch(1393,'G2 D3 G3 B3 D4 G4',122,8);n('gong',1393,30,0,70)
    # through five, up nine
    q=geh(1400,1441,3.,1.15,0,2,'eg');lied('xy',1400,1441,1.5,72,1);lied('tp',1400,1441,3.,84);lied('tb',1400,1441,6.,80,-1);seq('gl',1420,1.2,'D6 C#6 C6 B5 A#5 A5',60,1.2);tusch(1441,'G3 B3 D4 G4',104,6);seq('st',1441,1.3,'G4 A4 B4 C5 D5 E5 F#5 G5 A5 B5 C6 D6 E6 F#6 G6',62,1.4,1)
    # good night
    ch('sl',1461,10,'D4 G4 B4',50);seq('st',1473,1.1,'G6 F#6 E6 D6 C6 B5 A5 G5 F#5 E5 D5 C5 B4',66,1.2);seq('hn',1473,3.6,'D4 G4 B4 D5',84,4.);ch('bs',1488,12,'G2 D3 G3 B3',88);wiege(1493,1535,3.6,56,'tu',-3);wiege(1493,1535,3.6,46,'cel');n('mar',1505,4,'G5',56)
    seq('tu',1523,4.,'G1 A1 C2',62,4.)
    # don't breathe in
    n('scr',1537,28,0,58)
    for j in range(26): n('st',1545+j,1.2,('G3','A3','C#4','D#4','F4','G4','A4','C#5','D#5','F5','G5','A5','B5')[j//2],46+2*j)
    seq('oca',1567,1.,'D5 E5 F#5 G5 A5 B5',66);n('cui',1572,3,3,70);seq('xy',1573,1.,'G5 A5 B5 C6 D6 E6 F#6 G6',64,1.);riese(1582,120,8,'G1');tusch(1582,'G2 C#3 G3',112,4);[n('tu',1590+i*6.4,3,'D2',44) for i in range(3)];n('bn',1600,10,'G2',46)
    # like a dog
    wiege(1615,1649,3.6,50,'cel');riese(1628,84,8);riese(1642,88,8,'A1');[(seq('cl',1649+i*8,1.3,'D5 E5 F#5 G5 A5 B5',50+4*i,1.2),n('tu',1649+i*8,4,('G1','C2','D2')[i],78)) for i in range(3)];seq('tb',1673,2.2,'G3 F3 D3 C3 A#2 G2 F2',76,2.);riese(1689,126,24,'G1');wiege(1699,1720,3.6,38,'cel')
    # time's up
    n('jh',1719,1,0,40);[n('wb',1719+i*1.6,1,2+i%2,40) for i in range(3)];[n('pz',1726+i*3.6,2,'D4' if i%2 else 'G4',44) for i in range(4)];n('tri',1741,14,0,66);n('tub',1741,20,'G4',50)
    # very nice
    q=geh(1749,1801,6.,.62,0,1);lied('ob',1749,1801,6.,46);n('sl',1777,20,'D4',34);n('pz',1801,3,'G4',56);n('pz',1804,3,'D5',56);ch('sl',1815,16,'G3 B3 D4 G4',58);seq('gl',1815,2.,'G5 B5 D6 G6',56,3.);n('sax',1822,10,'B3',56);n('bn',1839,4,'C#3',52);n('bn',1849,4,'C3',52);seq('bn',1857,2.8,'G2 D3 G2',56,2.)
    # oh yes. those
    lied('cl',1866,1884,6.,46);n('cel',1885,8,'D6',52);n('pz',1893,3,'C#4',56);ch('tr',1893,14,'C#4 G4',36);seq('sl',1894,1.,'G6 F6 D#6 C#6 B5 A5 G5 F5 D#5 C#5 B4 A4',40,1.,2);tusch(1907,'G2 D3 G3 A#3',112,5);n('bd',1907,4,0,110);n('tu',1912,14,'C#2',58)
    # or
    n('bn',1928,8,'G2',44);seq('gl',1934,1.4,'G5 A5 B5 D6',48);wiege(1949,1962,3.4,42,'cel');n('pz',1963,3,'G4',50);n('pz',1968,3,'C#4',46)
    for j in range(8): n('pz',1984+j*5.6,4,('G2','D3','G#2','D3','A2','D#3','A#2','E3')[j],46+3*j);n('wb',1986.8+j*5.6,1,3,30)
    seq('sax',1998,2.6,'D4 D#4 E4',56,2.4);seq('bn',2008,3.2,'G2 G#2 A2 A#2 B2 C3 C#3',52,3.2,3)
    # bless you
    n('cel',2036,6,'D5',30);tusch(2049,'G2 D3 G3 B3 D4',124,8);n('gong',2049,44,0,96);ch('st',2049,10,'G4 B4 D5 G5',104);q=geh(2055,2085,3.,1.1,0,2,'eg');lied('tp',2055,2080,3.,86);lied('xy',2055,2080,1.5,66,1);tusch(2085,'G2 G3 B3 D4 G4',110,5);b.save()
if __name__=='__main__': noten()
