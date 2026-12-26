"""fahrkarte_noten.py: the score for "Tickets, please", 1780 pictures. SF2=... python3 fahrkarte_noten.py
One tune: sitting down it's a stroll, in the corridor it's far too fast, under water it's half as fast"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(git=(26,-.2,.85,.25),bs=(33,.05,1.15,.1),mute=(28,-.25,.9,.15),lead=(80,.1,.35,.25),dist=(29,.25,.6,.25),rag=(3,-.1,.95,.25),bas=(32,.2,1.2,.2),tuba=(58,.2,1.,.25),akk=(21,-.3,.5,.25),orgel=(16,.2,.45,.25),harf=(46,-.3,.9,.5))
N=1780
T1='G4 C5 E5 G5 E5 C5 D5 F5 A5 F5 D5 B4 C5 E5 C5 r G5 F#5 G5 A5 G5 E5 C5 E5 D5 C#5 D5 E5 D5 B4 G4 r A4 D5 F5 A5 F5 D5 E5 G5 C6 G5 E5 C5 D5 B4 G4 r E5 D#5 E5 F5 E5 C5 A4 C5 B4 D5 G5 B5 C6 r C6 r'.split()
AK=['C','F','C','G','D','C','A','C'];TO=dict(C=('C2','G2','E3 G3 C4'),F=('F2','C2','F3 A3 C4'),G=('G2','D2','F3 G3 B3'),D=('D2','A2','F3 A3 D4'),A=('A1','E2','E3 A3 C4'))
def noten():
    b=Band('fahrkarte',N);n,seq,ch=b.n,b.seq,b.ch;mid=band.mid
    def lied(a,e,q=4.,v=1.,ins='rag',i0=0,tr=0,dr=1,bass='bas',oben=0):
        """q: pictures per eighth"""
        for j in range(int(round((e-a)/q))):
            f=a+j*q;p=T1[(j+i0)%64];h=TO[AK[((j+i0)//8)%8]]
            if p!='r': n(ins,f,q*.9,mid(p)+tr,(86 if j%2==0 else 72)*v);oben and n(ins,f,q*.9,mid(p)+tr+12,50*v)
            if j%4==0: n(bass,f,q*1.4,mid(h[0])+tr,92*v)
            if j%4==2: n(bass,f,q*1.4,mid(h[1])+tr,80*v)
            if j%2==1: [n('akk' if bass!='bs' else 'git',f,q*.7,mid(k)+tr,54*v) for k in h[2].split()]
            if dr: j%4==0 and n('jk',f,2,0,84*v);j%4==2 and n('js',f,2,0,(74 if dr>1 else 44)*v);n('jh',f,1.5,0,(40 if j%2 else 28)*v)
    def zittern(i,a,e,p='D4',v=30,v2=60,s=1.5): m=mid(p);L=int((e-a)/s);[n(i,a+j*s,s*1.1,m+(j%2),v+(v2-v)*j/max(1,L)) for j in range(L)]
    n('jc',0,14,0,70);lied(0,58,5.,1.,oben=1);lied(58,122,8.,.62,'rag',0,0,1);n('mute',124,3,'C3',60);[n('tuba',f,6,p,78) for f,p in((130,'C2'),(138,'F#2'),(146,'C2'))];n('mute',152,3,'F#3',50)
    for i,f in enumerate((184,204,224)): ch('dist',f,4,('C3 G3','D3 A3','E3 B3')[i],92);n('jk',f,2,0,100);n('js',f,2,0,80);n('clv',f+5,1,0,40)
    for f,p in((242,'C2'),(276,'D2'),(310,'E2')): n('tuba',f,4,p,60)
    [n('pz',f,3,p,60) for f,p in((250,'G4'),(256,'C5'),(266,'E5'),(270,'D4'),(276,'E4'),(282,'F4'))];ch('mute',288,3,'F#3 C4',80);zittern('st',296,334,'F#4',18,50,2.);n('mute',308,3,'B2',50)
    # nobody here but the furniture
    [n('tuba',f,6,p,72) for f,p in((336,'C2'),(343,'F#2'),(350,'C2'))];ch('dist',364,4,'C3 G3',90);n('jk',364,2,0,100);n('pz',376,3,'C5',50);[n('pz',f,3,p,56) for f,p in((386,'E4'),(391,'F4'),(396,'F#4'))];n('tri',404,6,0,54);[n('tuba',f,5,p,60) for f,p in((420,'C2'),(428,'F2'),(436,'F#2'))];n('cel',428,8,'C6',40);ch('mute',447,3,'F#3 C4 Eb4',92);zittern('st',450,466,'F#4',40,80,1.5)
    zittern('st',466,506,'C5',20,60,1.5);[n('tim',466+i*8,3,'C2',50+7*i) for i in range(5)];n('clv',508,1,0,80)
    ch('dist',523,8,'C3 Gb3 C4',112);n('jc',523,18,0,90);lied(526,562,3.,1.,'rag',0,0,2,'bs',1);[n('pz',564+i*8,2,p,44) for i,p in enumerate(('C5','G4','E5','G4'))];n('clv',604,1,0,60);n('pic',604,3,'C6',50)
    lied(622,674,3.,1.,'rag',16,0,2,'bs',1);[n('xy',638+i*2.5,2,mid('C6')+(i*5)%11-i//4,40) for i in range(15)];n('tri',680,6,0,44);ch('akk',692,10,'C4 E4 G4',50);[n('pz',702+i*8,2,p,44) for i,p in enumerate(('C5','G4','E5','G4'))];n('mute',731,3,'F#3',60);[n('xy',736+i*.8,1.4,mid('C6')-i*3,60) for i in range(6)];n('jc',740,16,0,90);n('tuba',752,5,'C2',60);n('tuba',759,8,'G1',60)
    # five doors. three pictures an eighth
    n('jc',768,14,0,90);lied(768,892,3.,1.08,'rag',0,0,2,'bs',1);ch('dist',894,5,'F#3 C4',100);n('jk',894,3,0,110);[n('clv',f,1,0,56) for f in(902,910,918)];ch('dist',924,4,'C3 G3 C4',104);n('jk',924,3,0,110)
    [(n('pz',936+i*8,3,p,62),n('bas',936+i*8,4,q,64)) for i,(p,q) in enumerate((('C4','C2'),('Eb4','G2'),('D4','C2'),('F4','G2'),('E4','C2')))];n('mute',971,3,'F#3',84);ch('dist',975,5,'C3 G3',100);lied(976,1000,3.,1.1,'rag',32,0,2,'bs',1)
    # under water
    lied(1000,1136,8.,.70,'vib',0,-5,0,'tuba');[n('harf',1000+i*17,10,p,44) for i,p in enumerate(('G5','E5','C6','A5','F5','D6','B5','G5'))];[n('cel',1004+i*13,6,mid('C6')+(i*7)%12,26) for i in range(10)]
    lied(1138,1150,3.,1.1,'rag',0,0,2,'bs',1);ch('dist',1148,6,'C3 G3 C4',110);n('jk',1148,3,0,116);n('orgel',1172,14,'C4',44)
    for i in range(12): f=1190+i*5;ch('dist',f,2.4,('C3 G3','C#3 G#3','D3 A3','D#3 A#3')[i//3],84+2*i);n('jk',f,2,0,92+2*i);n('js',f+2.5,1.5,0,34+3*i)
    [n('lead',1258+i,1.5,mid('G5')-i*3,48) for i in range(10)];n('tim',1272,8,'C2',90);ch('dist',1271,5,'F#2 C3',96);zittern('st',1274,1294,'F#4',40,74,1.5)
    [n('tuba',f,6,p,80) for f,p in((1296,'C2'),(1304,'F#2'),(1312,'C2'))];n('pz',1314,3,'C5',56);[n('tuba',f,3,p,66) for f,p in((1330,'E2'),(1334,'Eb2'),(1338,'D2'))];ch('mute',1342,3,'F#3 C4',84);zittern('st',1348,1361,'F#4',40,100,1.4);n('mute',1362,2,'C3',96);n('jk',1362,2,0,100);zittern('st',1364,1373,'G4',60,110,1.3)
    n('pic',1374,4,'C6',64);n('clv',1374,1,0,60);[n('clv',1398+i*8,1,0,44) for i in range(5)];[n('pic',f,3,p,46) for f,p in((1404,'G5'),(1412,'E5'),(1420,'C5'))];zittern('st',1436,1480,'D5',18,60,1.6);[n('tuba',f,4,p,60) for f,p in((1452,'C2'),(1462,'B1'),(1472,'Bb1'))]
    [n('pz',f,3,p,58) for f,p in((1488,'E4'),(1493,'F4'),(1497,'E4'))];ch('mute',1501,3,'F#3 C4',84);n('mute',1510,3,'B2',50);[n('pz',f,3,p,50) for f,p in((1516,'C4'),(1522,'C5'))]
    # and again
    [n('pz',1540+i*8,2,p,48) for i,p in enumerate(('C5','G4','E5','G4'))];[n('lead',1582+i,1.4,mid('C5')+i*2,46) for i in range(8)];n('tri',1591,8,0,60);[n('xy',1604+i*2.4,2,mid('G5')-i,36) for i in range(9)];[n('pz',1604+i*8,2,p,48) for i,p in enumerate(('C5','G4','E5','G4'))];n('mute',1634,3,'F#3',84);n('clv',1640,1,0,40);ch('dist',1650,7,'C3 Gb3 C4',112);n('jc',1650,16,0,90)
    n('jc',1664,14,0,80);lied(1664,1760,3.,1.05,'rag',0,0,2,'bs',1);ch('rag',1760,8,'C4 E4 G4 C5 E5',92);n('bas',1760,8,'C2',100);n('jk',1760,3,0,100);n('jc',1760,14,0,70);b.save()
if __name__=='__main__': noten()
