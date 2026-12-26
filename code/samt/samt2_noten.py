"""samt2_noten.py: the score for "Cat burglar 2: Two sleeves", 1454 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 samt2_noten.py -> samt2_music.wav
He's still got his double bass and the trumpet with a hat on. She's got a clarinet and it's faster. In the duel they've got to share one tune, each of them half a bar, then a beat, then half a beat. The lullaby's been underneath all the time: it gets longer as the jumper gets shorter"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=1454;A1,A2,A3,B1,B2,C1,V1,K1,Z1,S1,E1=0,104,208,304,428,612,838,960,1022,1134,1302
SCHLAF='C5 r A4 F4 r r G4 A4 Bb4 A4 r r F4 r G4 A4 r C5 Bb4 r G4 F4 r r'.split()          # three in a bar, and it rocks
CO=dict(F=('F2','F3 A3 C4'),C=('C2','E3 G3 Bb3'),B=('Bb1','F3 Bb3 D4'))
HC=('F','F','C','F','F','B','C','F')
KATZ='G4 r C5 r Bb4 F#4 G4 r Eb4 r F4 F#4 G4 r C4 r r r G4 C5 Eb5 r D5 C5 Bb4 r Ab4 F#4 G4 r r r'.split()
WALK='C2 Eb2 G2 A2 Bb2 A2 G2 F#2 F2 Ab2 C3 B2 Bb2 G2 F2 D2'.split()
HK=('Eb3 G3 Bb3 D4','D3 F#3 A3 C4','Ab3 C4 Eb4','F3 B3 Eb4')
def noten():
    b=Band('samt2',N);n,seq,ch=b.n,b.seq,b.ch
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
    def satin(i,a,e,q=6.,v=70,o=0,von=0):
        """hers: the same notes as his, but twice as many"""
        L='G5 F#5 G5 Bb5 C6 Bb5 G5 Eb5 F5 E5 F5 Ab5 G5 F5 D5 B4 C5 Eb5 G5 C6 Eb6 D6 C6 Bb5 Ab5 G5 F#5 F5 D5 B4 C5 r'.split()
        for j in range(400):
            f=a+j*q
            if f>=e-1: break
            p=L[(j+von)%32]
            if p!='r': n(i,f,q*.86,p[:-1]+str(int(p[-1])+o),v+(8 if j%4==0 else 0))
    # somebody's better
    ch('tr',0,54,'C3 G3 Eb4',44);[n('pz',4+i*4,3,p,48) for i,p in enumerate('C3 Eb3 G3 F#3 C3 Eb3 G3 F#3 C3 Eb3 G3 Bb3'.split())];[n('jh',4+i*2,1,0,28) for i in range(24)];satin('cl',8,52,2.6,60);satin('pz',30,52,2.6,44,0,8);seq('st',44,1.,'C5 D5 Eb5 F5 G5 Ab5 Bb5 C6',50,1.3,3)
    stich(54,'C3 G3 Eb4 F#4 B4',66,5);seq('hp',55,1.4,'C6 G5 Eb5 C5 A4 F#4 Eb4 C4',52,8.);n('cb',62,40,'C2',50);ch('ch',60,34,'C4 Eb4 G4',34);seq('vib',68,2.6,'C5 Eb5 F#5 B5',50,3.);ch('gl',73,12,'G5 C6 D6 G6',50);n('xy',79,2,'C6',50);n('gl',81,6,'Eb6',48);seq('cel',86,2.,'G5 C6',50,3.);n('tri',90,12,0,52);seq('st',94,1.,'C4 Eb4 G4 Bb4 C5 Eb5 G5 Bb5 C6',70,1.3,4)
    # that's my trick
    schlaf('rh',104,146,6.,44,0,0,None);n('ub',108,14,'F2',54);n('ub',126,14,'Bb1',52);n('mt',120,4,'F#4',64);n('mt',124,10,'G4',60);ch('vib',122,14,'Db4 E4 G4 Bb4',38);n('pz',146,3,'F3',46);n('wb',150,1,0,40);[n('pz',154+i*3,2,p,46) for i,p in enumerate(('F#3','G3','Ab3'))];stich(163,'C3 F#3 A3 Eb4',74,5);seq('bn',168,2.6,'C3 B2',52,2.4)
    n('jo',176,3,0,40);satin('cl',181,202,2.2,70);ch('st',181,20,'C4 Eb4 G4 D5',40);n('gl',191,8,'G6',54);n('cui',197,2,3,42);seq('hp',200,.8,'C5 Eb5 G5 Bb5 D6 G6',50,4.)
    # he only wants to have a look
    q=geht(208,264,8.,.80);katz('pz',216,250,8.,64,-1);katz('bn',224,250,8.,52,-1);seq('st',250,1.,'C5 D5 Eb5 F5 G5 Ab5 Bb5',58,1.3,4);n('tr',264,14,'B3',40);n('tr',264,14,'F4',40);n('pz',275,4,'E6',78);n('gl',275,8,'E6',56);n('vib',276,14,'F4',34);schlaf('kal',288,304,3.6,56,0,0);[n('clv',288+i*3.6,1,0,34) for i in range(4)]
    # is that a jumper
    satin('cl',304,312,2.,58);n('bd',312,5,0,92);stich(312,'C3 Eb3 G3 Bb3 D4',80,4);katz('mt',320,340,8.,72);geht(320,340,8.,.9,1);n('slp',331,2,0,96);[n('ub',340+i*7,6,p,80) for i,p in enumerate(('C2','D2','Eb2','F#2'))];[n('slp',343.5+i*7,2,0,60) for i in range(4)];katz('sax',341,368,7.,62,-1,8);n('pz',370,2,'C4',50)
    [n('oca',380+i*2.4,2,p,58) for i,p in enumerate('G5 E5 C5 G5 E5 C5 G5 E5 C5 A5 F#5 D5 A5 F#5 D5'.split())];n('tu',382,5,'C2',60);n('tu',388,5,'G1',60);n('tu',394,5,'C2',60);n('bd',400,4,0,86);n('mt',392,8,'F#4',56);n('mt',402,8,'F4',58);stich(412,'C3 F#3 A3 Eb4 B4',96,6);seq('st',414,1.2,'C4 Db4 D4 Eb4 E4 F4 F#4 G4 Ab4 A4',64,1.3,3)
    # and now you
    geht(428,494,8.,1.05,0,2);satin('cl',428,462,2.67,78);ch('st',428,18,'C4 Eb4 G4',50);ch('st',446,16,'D4 F4 B4',52);stich(451,'C3 Eb3 G3 C4',70,3);katz('tp',462,494,8.,86);satin('sax',462,484,2.67,58,-1);stich(488,'C3 Eb3 G3 C4 Eb4',84,4);n('slp',491,2,0,90)
    f=494
    for i,d in enumerate((12,12,9,9,8,8,6,6,4,4)):
        sie=i%2==0;P=('C3 Eb3 G3 Bb3','F3 Ab3 C4 Eb4','D3 F3 Ab3 C4','G3 B3 D4 F4','Ab3 C4 Eb4 Gb4')[i//2];ch('bs',f,3,P,84+2*i);n('jk',f,3,0,96);n('js',f+d/2.,3,0,78);n('ub',f,d*.8,P.split()[0][:-1]+'2',92);satin('cl' if sie else 'mt',f,f+d+.5,d/4.,84,0 if sie else -1,i*2);[n('jh',f+k*d/4.,1,0,50) for k in range(4)];f+=d
    [n('tim',572+i*2,2,'C2',50+3*i) for i in range(20)];[n('st',572+i*1.3,1.3,('B4','C5')[i%2],52+1.2*i) for i in range(30)];ch('bs',576,34,'C3 F#3 B3 Eb4',66)
    # over everything
    stich(612,'C3 Eb3 G3 Bb3 D4',104,5);geht(612,696,6.4,1.12,0,2);katz('tp',616,696,6.4,92);satin('cl',616,696,3.2,72);ch('st',612,26,'C4 Eb4 G4',56);ch('st',638,26,'F4 Ab4 C5',58);ch('st',664,32,'G4 B4 D5 F5',60);[ch('bs',f,3,p,80) for f,p in((638,'F3 Ab3 C4'),(664,'G3 B3 D4'),(684,'G3 B3 F4'))]
    for i,f in enumerate((0,4,10,14,20,24,30,34)): p='C5 Eb5 D5 F5 Eb5 G5 F5 Ab5'.split()[i];n('xy',696+f,3,p,74);n('pz',696+f,3,p[:-1]+'3',70);n('cl' if i%2==0 else 'mt',696+f,4,p,70);n('jk',696+f,2,0,80)
    [n('st',696+i*1.6,1.6,('G4','Ab4')[i%2],44+i) for i in range(24)];n('gong',736,30,0,64);ch('ch',736,46,'Eb4 G4 C5',46);ch('sl',736,46,'Ab3 C4 Eb4 G4',50)
    for i,f in enumerate((0,9,18,25,31,36)): p=('Eb6','C6','G6','Eb6','Bb6','G5')[i];n('xy',736+f,3,p,76);n('gl',736+f,8,p,56);ch('pz',736+f,3,'C4 Eb4 G4',60+4*i)
    seq('mt',772,2.6,'G4 C5 Eb5 G5',84,2.4);geht(784,838,6.,1.1,4,2);katz('tp',784,836,6.,90,0,8);[n('st',784+i*1.5,1.5,p,54+i) for i,p in enumerate(('C4 D4 Eb4 F4 G4 Ab4 Bb4 C5 D5 Eb5 F5 G5 '*3).split())];n('tim',830,8,'G2',80)
    # all of it
    ch('bs',842,22,'C3 G3 C4 Eb4 G4 C5',100);n('jc',842,22,0,84);n('tp',842,14,'G5',92);n('tp',856,10,'C6',90);ch('gl',847,14,'C6 Eb6 G6',56);n('tim',842,12,'C2',96);seq('cl',868,3.,'G5 Eb5 C5',52,2.6);n('cl',875,8,'F#5',50);n('cui',877,2,3,30);seq('ub',886,4.,'C2 B1 Bb1',60,3.6);n('mt',898,3,'F#4',56);n('wb',904,1,0,40);ch('tr',904,6,'F4 B4 E5',60);n('xy',909,2,'B5',60);n('tu',910,8,'C2',62);schlaf('cel',922,960,4.,58,1,0,None);schlaf('kal',922,960,4.,46,0);ch('sl',918,40,'F3 C4 A4',40)
    # she's run out of wool
    schlaf('kal',960,978,2.6,70,0,4);schlaf('xy',960,978,2.6,50,0,4);[n('clv',960+i*2.6,1,0,40) for i in range(7)];n('vn',978,24,'C6',34);n('pz',978,4,'F5',84);n('pz',984,3,'F3',60);n('pz',992,3,'G3',64);seq('sl',1000,1.4,'A3 Bb3 B3 C4 Db4 D4',56,1.8,4);stich(1007,'F2 C3 F3 A3 Eb4',98,5)
    # and back again
    seq('sl',1026,.9,'C6 B5 Bb5 A5 Ab5 G5 F#5 F5 E5 Eb5 D5 C5',72,1.4);n('jc',1027,14,0,70);geht(1040,1094,5.2,1.1,0,2);katz('tp',1040,1094,5.2,86,0,0,.9,True);katz('cl',1040,1094,5.2,66,1,0,.9,True);[stich(f,p,84,3) for f,p in((1054,'F#3 A3 C4 Eb4'),(1069,'F3 Ab3 B3 D4'),(1083,'E3 G3 Bb3 Db4'))];[n('st',1040+i*1.4,1.4,p,56) for i,p in enumerate(('G5 F5 Eb5 D5 C5 Bb4 Ab4 G4 '*5).split())];seq('gl',1094,1.2,'G6 Eb6 C6 G5',50,3.);stich(1106,'F2 C3 F3 A3',84,3);schlaf('mar',1108,1134,1.6,84,1,0,None,1.);schlaf('pz',1108,1134,1.6,74,0,0,None,1.);[n('jk',1108+i*4,2,0,80) for i in range(6)]
    # two holes at the top
    n('gl',1134,16,'F6',44);n('xy',1149,2,'E6',52);n('gl',1150,10,'C7',46);n('pz',1158,3,'C4',48);n('pz',1160,3,'E4',48);ch('tr',1166,9,'E4 Bb4 Db5',52);seq('sl',1178,2.,'F4 F#4 G4 Ab4 A4 Bb4 B4 C5',50,2.6,3);n('oca',1196,4,'C5',60);n('bd',1196,4,0,84);n('wb',1197,1,1,60);n('cl',1204,8,'F#5',52);n('bn',1210,6,'C3',44)
    schlaf('kal',1220,1302,6.,54,0,0,'hp');schlaf('cl',1232,1302,6.,40,0,2);schlaf('sl',1262,1302,6.,46,0,7);n('tri',1264,14,0,36);n('mt',1274,16,'F4',38)
    # there's always somebody
    schlaf('cel',1302,1334,8.,36,0,0,None);seq('pic',1305,1.8,'C6 E6 C6 E6 G6',50,1.4);seq('pic',1314,2.4,'C6 G5 C6',54,2.);n('gl',1316,8,'E6',46);seq('pic',1326,1.4,'G6 F6 E6 D6 C6',48,1.2);n('pz',1343,2,'F3',48);n('pz',1345,2,'A3',48);n('wb',1350,1,0,40);ch('vib',1358,7,'Db4 F4 G4 B4',48);seq('st',1364,.9,'C5 D5 Eb5 F5 G5 Ab5 Bb5 C6',66,1.2,3)
    geht(1376,1418,5.6,1.12,0,2);katz('tp',1376,1418,5.6,90);katz('cl',1376,1418,5.6,80,1);satin('sax',1376,1418,2.8,52,-1);n('pz',1418,4,'E6',80);n('gl',1418,8,'E6',56);n('kal',1431,6,'F5',60);n('clv',1431,1,0,44);n('kal',1436,8,'A5',60);n('clv',1436,1,0,44);stich(1442,'F2 C3 F3 A3 C4 E4 G4',90,8);b.save()
if __name__=='__main__': noten()
