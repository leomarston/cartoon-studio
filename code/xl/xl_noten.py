"""xl_noten.py: the score for "Extra large", 1824 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 xl_noten.py -> xl_music.wav
What one hears is what she's got on her ears. That's why nobody else's trouble is in it. When she takes one side off there's only the thin part left, and the world. He's got a waltz, for twelve guests, and nobody's come"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=1824
BASS='E2 r r E2 r G2 r E2 r r A2 r A#2 B2 r r'.split();BASS2='A2 r r A2 r C3 r A2 r r G2 r F#2 B1 r r'.split()
LEAD='B4 r D5 E5 r r D5 B4 r A4 r B4 G4 r E4 r B4 r D5 E5 r G5 r E5 D5 r B4 r A4 r r r'.split()
WALZ='D4 G4 B4 A4 r G4 E4 A4 C5 B4 r r D4 G4 D5 C5 r B4 A4 F#4 A4 G4 r r'.split()
HW=(('G2','B3 D4'),('D2','A3 C4 F#4'),('A2','C4 E4'),('G2','B3 D4'),('G2','B3 D4'),('C3','C4 E4 G4'),('D2','A3 C4 F#4'),('G2','B3 D4'))
def noten():
    b=Band('xl',N);n,seq,ch=b.n,b.seq,b.ch
    def funk(a,e,s=3.,v=1.,q0=0,lead=None,o=0,voll=1,lv=78):
        """sixteen steps. voll: 0 only what leaks out of a headphone, 1 bass and drums, 2 with the brass"""
        j=0
        while a+j*s<e-.5:
            f=a+j*s;q=q0+j;k=q%16;B_=(BASS if (q//16)%4!=3 else BASS2)[k];T=2 if s>1.6 else 1
            n('jh',f,1,0,(46 if k%4==0 else 30)*v*(.7 if not voll else 1)) if k%2==0 or voll>1 else None
            if voll:
                B_!='r' and n('ub',f,s*1.5,B_,96*v);k in(0,7,10) and n('jk',f,3,0,96*v);k in(4,12) and (n('js',f,3,0,84*v),n('slp',f,2,0,60*v));k==14 and n('jo',f,3,0,40*v)
                k in(2,6,11) and ch('eg',f,s*.9,'E3 G3 B3 D4' if (q//16)%4!=3 else 'A3 C4 E4 G4',56*v);k in(3,9,15) and n('gt2',f,s*.6,'E4' if k!=9 else 'D4',50*v);k==0 and (q//16)%2==0 and n('cab',f,1,0,40*v)
            else: k in(2,6,11) and n('gt2',f,s*.5,'E5',26*v);k in(4,12) and n('clv',f,1,0,18*v)
            if voll>1 and k in(0,3,6) and (q//16)%2==1: ch('bs',f,s*1.2,'E3 G3 B3 E4',76*v);n('tb',f,s*1.2,'E2',70*v)
            if lead:
                p=LEAD[q%32]
                if p!='r':
                    m=1
                    while (q+m)%32 and LEAD[(q+m)%32]=='r' and m<3: m+=1
                    n(lead,f,min(s*m*.9,e-f+3),p[:-1]+str(int(p[-1])+o),lv*v+(6 if k%4==0 else 0))
            j+=1
        return q0+j
    def walz(i,a,e,s=7.,v=56,o=0,von=0,beg=None,k=1.5,bv=34):
        for j in range(400):
            f=a+j*s;q=von+j
            if f>=e-1: break
            p=WALZ[q%24]
            if p!='r': n(i,f,min(s*(k if WALZ[(q+1)%24]!='r' else k*1.7),e-f+8),p[:-1]+str(int(p[-1])+o),v+(5 if q%3==0 else 0))
            if beg:
                B_,K=HW[(q//3)%8]
                if q%3==0: n('ub' if beg!='hp' else 'vc',f,s*2.6,B_,bv+16)
                else: ch(beg,f,s*1.1,K,bv)
    # on her way
    n('jo',0,3,0,50);q=funk(2,124,3.,.92,0,'sax');seq('pz',118,2.,'E5 G5',44,2.)
    # up there
    ch('sl',126,48,'E3 B3 F#4',44);funk(126,182,3.,.74,q);n('hn',150,22,'E3',44);n('hn',160,16,'B3',42);seq('cel',182,2.4,'B5 E6 G6',54,2.6);funk(194,208,3.,.6,0);n('xy',199,3,'E6',50);seq('cl',210,3.4,'B4 D5 E5',52,3.);funk(218,236,3.,.8,8)
    # the lift
    q=funk(236,262,3.,.72,0);n('tri',259,14,0,76);n('gl',259,10,'E6',62);n('pz',271,3,'A#4',50);ch('tr',270,10,'E4 G4 A#4',50);ch('bs',280,4,'E3 A#3 D4 G4',92);n('jc',280,18,0,70);funk(281,306,2.25,1.05,0,'xy',0,2,64);q=funk(309,324,3.,.84,4);seq('st',324,.9,'B5 A5 G5 F#5 E5 D5 C5 B4 A4 G4',76,1.);n('oca',329,5,'E5',46);n('bn',333,6,'E2',50);ch('tr',340,14,'C4 F#4 B4',36);n('gong',352,16,0,60);n('tu',352,8,'E1',84);seq('cl',360,3.2,'G4 F#4 E4',52,3.);n('ub',371,3,'B1',80)
    # against the stream
    n('jc',374,16,0,70);q=funk(374,408,3.,.9,0,'mt',0,1,66);q=funk(408,458,3.,1.05,q,'sax',0,2,84);n('jc',458,16,0,72);q=funk(458,528,3.,1.05,0,'tp',0,2,80);[seq('gl',f,1.1,'E5 G5 B5 D6 E6 G6',48,1.4) for f in(474,496)];seq('xy',514,1.,'E5 F#5 G5 A5 B5 C6 D6 E6 F#6 G6',56,1.)
    q=funk(528,588,3.,1.05,0,None,0,2);[n('st',528+i*1.5,1.5,('E4','G4','B4','E5','B4','G4')[i%6],54+.5*i) for i in range(39)];[(ch('bs',528+i*10,4,p,84),n('tp',528+i*10,6,h_,84)) for i,(p,h_) in enumerate((('E3 G3 B3','E5'),('F#3 A3 C4','F#5'),('G3 B3 D4','G5'),('A3 C4 E4','A5'),('B3 D4 F#4','B5'),('B3 D#4 A4','D#6')))]
    # a mirror
    q=funk(588,634,3.75,.74,0,'vib',0,1,56);ch('sl',590,46,'E3 G3 D4',30);n('cb',592,44,'E1',44);n('pz',644,3,'E4',40);ch('tr',644,10,'E4 A#4 D5',34);seq('vib',656,3.75,'B4 r D5 E5 r r D5 B4',50,4.);[n('ub',650+i*7.5,6,p,60) for i,p in enumerate(('E2','G2','A2','B2','E2','D2'))];[n('jh',650+i*3.75,1,0,26) for i in range(12)];n('oca',676,3,'E5',44);n('vn',674,20,'B4',34);n('vn',690,18,'A4',34);n('cui',686,2,3,40);funk(700,736,3.75,.74,0,'vib',0,1,54)
    # a piece is missing
    funk(736,748,3.,.95,0,None);seq('st',748,.8,'E5 D#5 D5 C#5 C5 B4 A#4 A4',74,1.);n('jc',748,8,0,40);ch('tr',760,28,'E4 F4 A#4 B4',46);n('vn',760,26,'E6',34);n('cb',760,28,'E1',50);[n('wb',f,1,1,26) for f in(764,768,771,773,775)];[n('jh',790+i*3,1,0,36) for i in range(4)];n('ub',790,4,'E2',70);n('ub',796,4,'B1',70);n('clv',800,1,0,60)
    [(n('jk',802+i*2,2,0,60+4*i),n('sn',803+i*2,1,0,50+4*i)) for i in range(4)];seq('st',802,1.,'E4 F#4 G4 A4 B4 C5 D5 E5',62,1.1,2);n('jc',812,20,0,66);ch('sl',812,34,'C4 E4 G4 B4',56);n('tp',812,26,'B5',70);seq('gl',814,2.6,'E5 G5 B5 D6 E6 G6 B6 G6 E6 D6',44,4.);[n('tri',f,6,0,34) for f in(820,830,840)];ch('bs',848,5,'E3 G3 B3 E4 G4',98);n('jc',848,18,0,80);n('jk',848,3,0,100);seq('xy',851,1.6,'E6 G6',60,2.);q=funk(856,870,3.,.9,4,'sax')
    # it's getting cold
    [n('st',870+i*1.5,1.5,('E4','F4')[i%2],46+1.4*i) for i in range(20)];n('cb',870,30,'E2',56);[n('tim',870+i*3,3,'E2',40+4*i) for i in range(10)];ch('bs',904,8,'E3 B3 E4 G4 B4',112);n('jc',904,20,0,92);n('tim',904,8,'E2',110);seq('hp',906,1.,'E4 G4 B4 D5 E5 G5 B5 D6 E6',56,6.)
    # the roof. she doesn't notice anything
    funk(922,1013,3.,.98,0,'sax',0,1,76);n('tu',936,16,'E1',56);n('tu',958,16,'E1',56);[n('tu',f,4,'E2',56) for f in(990,995,1000)]
    funk(1013,1052,3.,.55,0,None,0,0);n('cb',1014,40,'E1',72);ch('bs',1026,18,'E2 B2 F3',56);n('tb',1036,14,'E2',70);ch('st',1042,11,'E4 F4 A#4 B4',74);[n('tim',1040+i*1.6,1.6,'E2',50+7*i) for i in range(8)]
    ch('bs',1052,30,'E2 A#2 E3 F3 B3',120);n('tb',1052,30,'E2',122);n('gong',1052,40,0,110);n('jc',1052,20,0,96);[n('tim',1052+i*1.8,1.8,('E2','F2')[i%2],100-2*i) for i in range(17)];ch('st',1056,28,'E5 F5 A#5 B5',84)
    # is that all
    n('wb',1096,1,0,50);n('pz',1102,3,'E4',44);seq('cl',1110,4.,'E4 G4',42,3.4);n('tu',1126,10,'E1',58);n('tu',1136,6,'G1',50);seq('bn',1134,3.2,'E2 G2 A2 B2',44,3.);n('cel',1142,4,'D6',50);ch('hp',1142,14,'G3 D4 B4',50);n('cel',1146,4,'G6',46);ch('sl',1142,34,'G3 B3 D4',34);n('tu',1172,5,'D2',50);n('oca',1176,5,'B4',46)
    [n('pz',1182+i*4,3,p,40+2*i) for i,p in enumerate('G3 B3 D4 B3 A3 C4 D4 F#4'.split())];n('tri',1200,8,0,44);seq('hp',1206,1.4,'G4 B4 D5 G5 B5',44,6.);walz('kal',1212,1240,4.6,46,1)
    # he's waited for that
    ch('ch',1250,24,'G4 B4 D5',56);seq('gl',1250,1.6,'G5 B5 D6 G6 B6',50,8.);ch('sl',1240,34,'G3 D4 B4',40);walz('vc',1274,1308,6.,64,0,0,'hp',1.6,30);n('vn',1290,16,'D5',44);n('tu',1311,6,'G1',80);n('bd',1311,4,0,60);[n('wb',1316+i*4,1,i%2,44) for i in range(4)];ch('sl',1332,24,'G3 D4 B4 G5',70);seq('hp',1332,1.2,'G3 B3 D4 G4 B4 D5 G5 B5 D6',62,8.);walz('vn',1333,1356,3.9,70,1);walz('oca',1333,1356,3.9,54,1)
    # that's why
    walz('cel',1360,1412,8.4,50,1,0,None,1.8);n('vc',1386,26,'G2',36);n('ob',1402,10,'E4',40);seq('pz',1414,3.,'G3 B3 D4',46,3.);n('hp',1422,4,'G5',46);n('xy',1430,2,'D6',46);n('pz',1435,3,'D4',48);n('gl',1434,6,'G6',50);n('tri',1438,10,0,50);walz('kal',1441,1456,3.8,56,1);ch('hp',1450,8,'G3 D4 B4',46)
    ch('sl',1456,18,'C4 E4 G4 A4',40);n('oca',1460,6,'E5',40);[n('st',1472+i*1.2,1.2,p,40+3*i) for i,p in enumerate('D3 E3 F#3 G3 A3 B3 C4 D4 E4 F#4 G4 A4 B4 C5 D5 E5'.split())];n('sus',1474,18,0,62);n('jc',1492,22,0,90);n('bd',1492,5,0,110);ch('bs',1492,6,'D3 F#3 C4',84);seq('st',1493,.9,'D6 C6 B5 A5 G5 F#5 E5 D5 C5 B4 A4',68,1.)
    seq('hp',1506,2.2,'D6 B5 A5 G5 E5 D5 B4 A4 G4 E4 D4 B3 A3 G3 E3 D3',52,8.);seq('vib',1507,4.4,'G5 D5 B4 G4 D4 B3 G3 D3',46,6.);n('cb',1536,16,'G1',44);[n('cel',1552+i*2.6,6,p,44) for i,p in enumerate('D6 G6 B5 D6 A6 G6 B6'.split())];[n('gl',1555+i*4,6,p,34) for i,p in enumerate('G6 D7 B6 E7'.split())];ch('sl',1550,24,'G3 D4 A4 B4',40)
    # one can see something now
    walz('vn',1576,1684,6.4,60,1,0,None);walz('kal',1576,1684,6.4,50,1);walz('hn',1576,1684,6.4,44,0,0,'hp',1.6,34);ch('sl',1576,54,'G3 B3 D4',34);ch('sl',1630,52,'C4 E4 G4',36);[seq('pz',1572+f,1.8,p,46,2.) for f,p in((40,'D5 G5'),(51,'E5 A5'),(62,'D5 B5'),(73,'G5 C6'),(84,'F#5 D6'),(95,'B5 G6'))]
    # the next one, please
    seq('cel',1684,2.4,'B5 E6 G6',58,2.6);seq('cel',1694,2.4,'B5 E6 G6',58,2.6);[n('jh',1700+i*3,1,0,34) for i in range(6)];funk(1708,1742,3.,.7,0);n('tu',1726,8,'E2',66);ch('bs',1736,5,'B3 D#4 A4',76);seq('st',1736,.8,'B4 C#5 D#5 E5 F#5 G5 A5 B5',66,1.);n('jc',1742,18,0,90)
    funk(1742,1812,3.,1.1,0,'sax',0,2,84);funk(1742,1812,3.,.0+.02,0,'tp',0,0,3600);walz('st',1742,1812,4.5,62,1);ch('bs',1812,8,'E3 G3 B3 E4 G4',112);n('jc',1812,20,0,90);n('jk',1812,3,0,110);n('tb',1812,8,'E2',104);b.save()
if __name__=='__main__': noten()
