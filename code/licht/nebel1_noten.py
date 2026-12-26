"""nebel1_noten.py: the score for "Thick fog", 2182 pictures. SF2=... python3 nebel1_noten.py
A stroll with a bass clarinet, then nothing one could hum, then a run, and in the end the same stroll as a waltz for something that's just learnt to fly"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(sy=(38,.05,1.0,.12),sy2=(87,-.1,.5,.2),pad=(89,0,.6,.6),chor=(91,.1,.5,.6),box=(10,.1,.95,.5),tp=(61,-.2,.9,.4),tub=(58,.2,1.1,.3),tim=(47,.1,1.35,.4),taiko=(116,0,1.4,.4),st=(48,-.15,.85,.4),spc=(45,-.1,1.1,.35),vc=(42,.2,1.05,.4),hn=(60,-.3,1.,.45),pno=(0,0,.9,.45),harf=(46,-.3,.9,.5),kla=(71,-.2,.95,.3),fl=(73,.25,.8,.4),cel=(8,.15,.9,.5),vib=(11,.25,.8,.4),sage=(79,.0,.7,.6),org=(16,.1,.6,.4))
N=2182
C=dict(zip(['s%d'%i for i in range(1,31)],(0,92,196,242,300,364,448,498,570,634,742,776,830,872,950,1026,1098,1136,1174,1250,1290,1414,1488,1544,1606,1664,1744,1832,1922,2054)));t=lambda s,f=0:C['s%d'%s]+f
OST='D3 A3 D4 A3 F4 A3 D4 A3 D3 Bb3 D4 Bb3 F4 Bb3 D4 Bb3 E3 G3 C#4 G3 E4 G3 C#4 G3 A2 A3 C#4 A3 E4 G3 C#4 E3'.split();BASS='D2 D2 r D2 F2 F2 r D2 Bb1 Bb1 r Bb1 D2 D2 r Bb1 E2 E2 r E2 G2 G2 r E2 A1 A1 r A1 C#2 C#2 E2 A1'.split();JAGD=[(0,4,'D5'),(4,2,'F5'),(6,2,'E5'),(8,4,'D5'),(12,4,'Bb4'),(16,4,'E5'),(20,2,'G5'),(22,2,'F5'),(24,4,'E5'),(28,4,'C#5'),(32,4,'D5'),(36,2,'A5'),(38,2,'G5'),(40,4,'F5'),(44,4,'D5'),(48,6,'E5'),(54,2,'F5'),(56,8,'A5')]
WEG=[(0,2,'C5'),(2,1,'A4'),(3,2,'C5'),(5,1,'D5'),(6,3,'F5'),(9,3,'C5'),(12,2,'Bb4'),(14,1,'G4'),(15,2,'Bb4'),(17,1,'C5'),(18,6,'A4')]
def noten():
    b=Band('nebel1',N);mid=band.mid;n=lambda i,f,d,p,v=90:b.n(i,f,d,p if isinstance(p,str) else int(round(p)),v);ch=b.ch
    def treib(a,e,q=2.5,v=1.,tr=0,mel=1,i0=0):
        for j in range(int(round((e-a)/q))):
            f=a+j*q;k=j+i0;n('spc',f,q,mid(OST[k%32])+tr,(80 if j%4==0 else 58)*v);BASS[k%32]!='r' and n('sy',f,q*.9,mid(BASS[k%32])+tr,94*v);k%8==0 and n('jk',f,3,0,110*v);k%8==4 and n('js',f,3,0,102*v);k%16==11 and n('jk',f,3,0,94*v);n('jh',f,1.5,0,(48 if k%2==0 else 30)*v);k%32 in(0,6,12) and n('taiko',f,6,'C3',100*v);k%64==0 and n('jc',f,24,0,84*v);k%32>28 and n('js',f,2,0,80*v)
        if mel: [n(i_,a+s*q+64*q*r,d*q*1.02,mid(p)+tr-o,w*v) for r in range(int((e-a)/(64*q))+1) for s,d,p in JAGD for i_,o,w in(('tp',12,92),('st',0,62),('kla',0,50)) if a+s*q+64*q*r<e-2]
    def zit(i,a,e,p='D4',v=30,v2=60,s=1.5): m=mid(p);L=max(1,int((e-a)/s));[n(i,a+j*s,s*1.1,m+(j%2),v+(v2-v)*j/L) for j in range(L)]
    def roll(a,e,v=30,v2=110,s=1.2,i='tim',p='D2'): L=max(1,int((e-a)/s));[n(i,a+j*s,s*1.4,p,v+(v2-v)*j/L) for j in range(L)]
    def schlag(f,k='D2 A2 D3',v=116,l=10): ch('tp',f,l,k,v);ch('tub',f,l,k.split()[0],v);n('taiko',f,8,'C3',120);n('jk',f,4,0,118);n('tim',f,8,k.split()[0],110)
    lauf=lambda i,f,P,d=1.4,v=70: [n(i,f+j*d,d*1.5,p,v) for j,p in enumerate(P)]
    # over the roofs
    ch('pad',0,92,'D3 A3 E4',58);n('chor',0,92,'A4',38);[n('sage',10+s*7,d*7,p,56) for s,d,p in((0,2,'D5'),(2,1,'E5'),(3,2,'A5'),(6,2,'G#5'),(8,3,'D5'))];[n('cb',f,14,p,64) for f,p in((6,'D2'),(34,'C#2'),(62,'C2'))];[n('harf',74+i*2,6,p,46) for i,p in enumerate(('C4','F4','A4','C5','F5','A5','C6'))]
    # the way home: 8 pictures to the step, swinging
    def weg(a,r=1,ho='kla',v=1.):
        for w in range(r):
            f0=a+w*96
            for i,(p,q) in enumerate(zip(('F2','C2','F2','C2','G2','D2','C2','E2','F2','C2','F2','A2'),('A3 C4','A3 C4','A3 C4','A3 D4','Bb3 D4','Bb3 D4','Bb3 E4','Bb3 E4','A3 C4','A3 C4','A3 C4','A3 C4'))): n('cb',f0+i*8,7,p,84*v);ch('spc',f0+i*8+5.3,3,q,50*v);n('jh',f0+i*8,2,0,40*v);n('jh',f0+i*8+5.3,2,0,26*v);i%2 and n('js',f0+i*8,2,0,34*v)
            [n(ho,f0+(s//1)*2.667*1.5,d*3.8,mid(p)-12,84*v) for s,d,p in WEG]
    weg(92,1);[n('cel',162+i*2,6,p,70) for i,p in enumerate(('F5','A5','C6','F6'))];ch('st',164,24,'F4 A4 C5',44)
    n('kla',196,8,'A3',60);n('kla',204,6,'G3',50);n('spc',210,4,'F3',60);n('cb',210,30,'C#2',60);zit('st',212,242,'G#4',14,48,1.5);n('mt',222,8,'Ab4',70)
    ch('pad',242,58,'C3 Gb3 B3',60);[n('vc',242+i*9,10,mid('D2')+i,60+4*i) for i in range(6)];[n('vib',250+i*8,9,p,50) for i,p in enumerate(('E5','D5','Db5','B4','Bb4'))];roll(270,300,20,84,1.4)
    ch('st',300,20,'F3 A3 C4',36);n('kla',306,14,'C4',52);[n('spc',322+i*3,3,p,60) for i,p in enumerate(('E4','D#4','D4'))];zit('st',330,364,'D5',16,54,1.4);n('sage',334,28,'A5',46);n('tim',334,10,'D2',60)
    # something
    ch('pad',364,134,'D3 Ab3 C#4',58);[(n('cb',368+i*12,10,p,72),n('tim',368+i*12,5,p,54)) for i,p in enumerate(('D2','Eb2','D2','C#2','D2','Eb2','D2'))];[n('sage',372+i*22,22,p,50) for i,p in enumerate(('Ab5','G5','Eb5'))];[n('xy',450+i*3,2,mid('D5')+(i%2),54) for i in range(16)];[n('spc',452+i*8,4,p,50) for i,p in enumerate(('D3','F3','Ab3','B3','D4','F4'))]
    zit('st',498,526,'C4',20,70,1.4);[n('sy2',500+i*1.6,3,mid('D3')+i*1.4,56) for i in range(16)];roll(504,527,30,116);schlag(528,'D2 Ab2 D3',122,24);n('gong',528,40,0,80);zit('hn',528,556,'D3',60,90,2.);zit('st',556,570,'E5',60,96,1.1)
    [n('spc',f,3,p,66) for f,p in((572,'D3'),(578,'Eb3'),(584,'D3'))];n('bn',586,5,'D2',70);lauf('st',592,[mid('D4')+i for i in range(10)],1.1,70);schlag(604,'C2 F#2 C3',118,7);n('jc',604,22,0,90);n('tub',605,12,'C2',80);n('cel',613,8,'G6',70);[n('bn',618+i*5,4,p,66) for i,p in enumerate(('E2','Eb2'))];n('vib' if 0 else 'cel',630,5,'Db6',60)
    # away
    treib(634,742,2.4,1.1,0,1);treib(742,756,2.4,1.1,3,0);[n('st',750+i,1.6,mid('D4')+i*2,80) for i in range(14)];schlag(756,'F2 C3 F3',120,14);n('jc',756,24,0,100);zit('st',776,786,'A4',50,90,1.1);schlag(786,'D2 A2 D3',124,10);n('cel',794,10,'E6',64);n('cel',798,10,'D#6',58);zit('hn',804,826,'Eb3',40,100,1.8);roll(806,830,40,120)
    schlag(842,'C#2 G2 C#3',126,18);n('gong',842,36,0,90);[n('fl',846+i*1.4,2,mid('A6')-i,64) for i in range(18)]
    # somebody's missing
    [n('bn',f,4,p,72) for f,p in((880,'C3'),(890,'A2'),(897,'F2'))];n('cel',900,8,'C6',60);n('cel',904,8,'B5',56);ch('pad',910,40,'A3 E4',44);[n('cel',912+i*11,12,p,58) for i,p in enumerate(('A5','E5','F5'))]
    treib(950,966,2.4,.9,0,0);n('js',966,3,0,90);n('cb',967,8,'D2',84);[n('kla',f,5,p,64) for f,p in((978,'F3'),(985,'A3'))];[n('xy',984+i*7.5,3,'D5',60) for i in range(3)];n('mt',1002,10,'Gb4',60);schlag(1012,'E2 Bb2 E3',122,14);zit('st',1012,1026,'E5',90,70,1.1)
    ch('pad',1026,110,'Db3 G3 C4',62);[n('vc',1034+i*7,8,mid('C#2')+i,66+4*i) for i in range(9)];[n('tim',1034+i*7,5,mid('C#2')+i,50+6*i) for i in range(9)];ch('tub',1078,20,'Db2 G2',90);n('gong',1078,40,0,70);n('cel',1100,9,'G5',62);n('cel',1112,14,'C#6',60)
    roll(1136,1144,60,124,1.);schlag(1144,'C2 Gb2 C3 Eb3',126,28);n('gong',1144,40,0,96);zit('tp',1146,1174,'Gb3',90,70,1.8);zit('st',1144,1194,'D#5',80,20,1.3)
    # an argument
    n('spc',1200,4,'C4',50);n('spc',1206,4,'E4',50);[n('fl',1208+i*1.2,2,mid('C5')+i,60) for i in range(9)];[n(i_,1218,6,p,96) for i_,p in(('tp','C5'),('cel','C6'),('spc','G4'))];n('js',1218,3,0,80);n('cel',1226,6,'E6',60)
    n('bn',1256,8,'D3',64);n('bn',1268,14,'Ab2',64);n('kla',1270,12,'F#3',40)
    [(n('cb',1300+i*8,7,p,76),n('spc',1300+i*8+4,3,q,56)) for i,(p,q) in enumerate(zip(('C2','G1','C2','G1','F2','C2','F2','C2','G1','D2','G1','B1','C2'),('E4','E4','E4','G4','A4','A4','A4','C5','B4','B4','F4','D4','E4')))]
    schlag(1300,'D2 Ab2',84,8);lauf('xy',1314,('G5','E5','G5','E5','C6'),2.6,76);schlag(1332,'Eb2 A2',88,8);lauf('xy',1346,('A5','F5','A5','F5','D6'),2.6,78);schlag(1364,'E2 Bb2',90,8);lauf('xy',1378,('B5','G5','B5','G5','E6','C6','G6'),2.4,82);schlag(1394,'F2 B2',92,8)
    [n('bn',1426+i*3,3.4,mid('G3')-i*2,72-3*i) for i in range(10)];n('tub',1456,8,'C2',50);[n('cel',f,10,p,56) for f,p in((1458,'E5'),(1466,'D5'),(1474,'C5'))];ch('pad',1450,40,'A2 E3 C4',44)
    treib(1488,1518,2.4,1.06,0,0);[n('tp',1490+s*2.4,d*2.4,mid(p)-12,96) for s,d,p in JAGD[:5]];n('js',1518,4,0,90);[n('bn',1520+i*2.4,2.4,mid('A3')-i*3,60) for i in range(5)];n('mt',1534,8,'C4',50)
    # so that's what it is
    ch('st',1544,60,'F3 C4 A4',46);[n('cel',1546+i*8,12,p,70) for i,p in enumerate(('C5','F5','A5','G5','E5','C5','F5'))];[n('vc',1544+i*20,20,p,60) for i,p in enumerate(('F2','D2','Bb1'))];n('kla',1586,16,'A4',52)
    ch('st',1606,30,'Bb3 D4 F4',42);[n('kla',1608+i*8,8,p,62) for i,p in enumerate(('D4','F4','E4'))];[n('spc',1634+i*4,4,p,58) for i,p in enumerate(('C4','E4','G4','Bb4'))];ch('cel',1650,12,'C6 E6 G6',80);n('tri',1650,12,0,70)
    # it learns
    def walzer(a,e,q=6.,v=1.,tr=0,ho=('fl','st')):
        A=(('F2','A3 C4'),('D2','A3 D4'),('Bb1','Bb3 D4'),('C2','Bb3 E4'),('A1','A3 C4'),('D2','A3 F4'),('G2','Bb3 D4'),('C2','Bb3 E4'));M=[(0,2,'C5'),(2,1,'F5'),(3,3,'A5'),(6,2,'G5'),(8,1,'F5'),(9,3,'E5'),(12,2,'F5'),(14,1,'A5'),(15,3,'D6'),(18,2,'C6'),(20,1,'Bb5'),(21,3,'G5')]
        for j in range(int((e-a)/q)):
            p,k=A[(j//3)%8];f=a+j*q
            if j%3==0: n('cb',f,q*1.2,mid(p)+tr,78*v);n('tim' if v>1 else 'spc',f,q,mid(p)+tr,56*v)
            else: [n('spc',f,q*.8,mid(x)+tr,52*v) for x in k.split()]
        [n(i_,a+s*q+24*q*r,d*q*1.02,mid(p)+tr-o,w*v) for r in range(int((e-a)/(24*q))+1) for s,d,p in M for i_,o,w in((ho[0],0,78),(ho[1],12 if ho[1]!='st' else 0,52)) if a+s*q+24*q*r<e-3]
    ch('st',1664,14,'F4 A4',36);n('cel',1678,10,'F6',70);walzer(1680,1824,6.,.9);[n('harf',1748+i*1.4,6,p,60) for i,p in enumerate(('F4','A4','C5','D5','F5','A5','C6','D6','F6'))];walzer(1824,1922,5.4,1.02,0,('kla','vib'));[n('spc',1854+i*17+k*2,3,('F4','A4','C5')[k],72) for i in range(4) for k in range(3)];[n('js',1854+i*17,2,0,50) for i in range(4)]
    # the best seats there are
    roll(1904,1922,30,96);walzer(1922,2054,6.,1.12,0,('st','hn'));n('jc',1922,30,0,90);ch('pad',1922,132,'F3 C4 A4',50);[n('harf',1922+i*2,7,mid(('F3','C4','F4','A4','C5','F5','C5','A4','F4')[i%9])+(0,-3,-7,-5)[(i//9)%4],46) for i in range(64)];n('chor',1922,130,'C5',44)
    [n('cel',2056+i*7,12,p,62) for i,p in enumerate(('A5','F5','C5','D5','C5'))];ch('st',2054,46,'F3 A3 C4',40);zit('st',2088,2104,'G#4',16,60,1.4);schlag(2104,'C#2 G2 C#3',122,8);lauf('st',2110,[mid('D4')+i for i in range(8)],1.1,76);schlag(2120,'F2 C3 F3',120,8);n('jc',2120,24,0,90);lauf('xy',2132,('C6','A5','C6','A5','F6'),2.6,72);[n('bn',2150+i*4,4,p,68) for i,p in enumerate(('C3','A2'))];ch('spc',2160,6,'F3 A3 C4 F4',84);n('cel',2160,16,'F6',72);n('cb',2160,14,'F1',84);b.save()
if __name__=='__main__': noten()
