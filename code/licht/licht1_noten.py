"""licht1_noten.py: the score for "Last light", 1928 pictures. SF2=... python3 licht1_noten.py
Strings that can't sit still, brass that says what's coming, and a music box for whoever's afraid of the dark"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(dist=(30,.25,.5,.25),sy=(38,.05,1.0,.12),sy2=(87,-.1,.5,.2),pad=(89,0,.6,.6),chor=(91,.1,.5,.6),box=(10,.1,.95,.5),tp=(61,-.2,.9,.4),tub=(58,.2,1.1,.3),tim=(47,.1,1.35,.4),taiko=(116,0,1.4,.4),st=(48,-.15,.85,.4),spc=(45,-.1,1.1,.35),vc=(42,.2,1.05,.4),hn=(60,-.3,1.,.45),pno=(0,0,.9,.45),harf=(46,-.3,.9,.5),brs=(62,.1,.8,.3))
N=1928
C=dict(zip(['s%d'%i for i in range(1,35)],(0,100,130,156,202,294,328,372,418,458,488,524,548,582,604,652,764,798,884,956,994,1090,1124,1208,1288,1342,1378,1436,1516,1586,1624,1696,1768,1860)));t=lambda s,f=0:C['s%d'%s]+f
OST='D3 A3 D4 A3 F4 A3 D4 A3 D3 A3 D4 A3 E4 A3 D4 A3 Bb2 F3 Bb3 F3 D4 F3 Bb3 F3 C3 G3 C4 G3 E4 G3 C4 G3'.split();BASS='D2 D2 r D2 D2 r D2 F2 D2 D2 r D2 D2 r C2 E2 Bb1 Bb1 r Bb1 Bb1 r Bb1 D2 C2 C2 r C2 C2 r E2 C2'.split();THEMA=[(0,6,'D5'),(6,2,'F5'),(8,6,'A5'),(14,2,'G5'),(16,4,'F5'),(20,4,'D5'),(24,4,'E5'),(28,4,'C5'),(32,6,'D5'),(38,2,'F5'),(40,6,'A5'),(46,2,'C6'),(48,8,'Bb5'),(56,4,'A5'),(60,4,'G5')]
def noten():
    b=Band('licht1',N);mid=band.mid;n=lambda i,f,d,p,v=90:b.n(i,f,d,p if isinstance(p,str) else int(round(p)),v);ch=b.ch
    def treib(a,e,q=2.5,v=1.,tr=0,trom=1,mel=1,i0=0):
        for j in range(int(round((e-a)/q))):
            f=a+j*q;k=j+i0;n('spc',f,q,mid(OST[k%32])+tr,(78 if j%4==0 else 58)*v);BASS[k%32]!='r' and n('sy',f,q*.9,mid(BASS[k%32])+tr,96*v)
            if trom: k%8==0 and n('jk',f,3,0,110*v);k%8==4 and n('js',f,3,0,104*v);k%16==10 and n('jk',f,3,0,96*v);n('jh',f,1.5,0,(48 if k%2==0 else 30)*v);k%32 in(0,6,12) and n('taiko',f,6,'C3',104*v);k%64==0 and n('jc',f,24,0,86*v);k%32>28 and n('js',f,2,0,80*v)
        if mel: [n(i_,a+s*q+64*q*r,d*q*1.02,mid(p)+tr-o,w*v) for r in range(int((e-a)/(64*q))+1) for s,d,p in THEMA for i_,o,w in(('tp',12,92),('st',0,64)) if a+s*q+64*q*r<e-2]
    def zit(i,a,e,p='D4',v=30,v2=60,s=1.5): m=mid(p);L=int((e-a)/s);[n(i,a+j*s,s*1.1,m+(j%2),v+(v2-v)*j/max(1,L)) for j in range(L)]
    def roll(a,e,v=30,v2=110,s=1.2,i='tim',p='D2'): L=int((e-a)/s);[n(i,a+j*s,s*1.4,p,v+(v2-v)*j/max(1,L)) for j in range(L)]
    def schlag(f,k='D2 A2 D3',v=116,l=10): ch('tp',f,l,k,v);ch('tub',f,l,k.split()[0],v);n('taiko',f,8,'C3',120);n('jk',f,4,0,118);n('tim',f,8,k.split()[0],110)
    # they go out, one by one
    ch('pad',0,100,'D3 A3 D4',60);n('chor',0,100,'F4',40);[(n('box',26+i*8,8,p,70),n('cb',26+i*8,8,q,60)) for i,(p,q) in enumerate(zip(('A5','G5','F5','E5','D5','C5','Bb4'),('D2','D2','C2','C2','Bb1','Bb1','A1')))];zit('st',76,99,'A4',20,60,1.5);n('mt',88,5,'Ab4',60)
    schlag(108,'D2 A2 D3',118,12);n('jc',108,30,0,90);n('spc',122,3,'D3',70);n('tri',138,10,0,60);[n('harf',138+i,5,mid('D5')+(0,3,7,12,15,19)[i],60) for i in range(6)];ch('st',138,18,'D4 F4 A4',50)
    [n('hn',158+s*2.6,d*2.6,mid(p)-12,88) for s,d,p in THEMA[:6]];ch('st',156,46,'D3 A3 D4 F4',46);[n('spc',158+i*5,5,('D3','A3','F3','A3')[i%4],50) for i in range(9)]
    [n('spc',204+i*6,5,('D3','F3','A3','F3','C3','E3')[i%6],54) for i in range(5)];n('box',236,10,'D6',66);n('box',240,10,'A6',60);ch('st',236,26,'F4 A4 D5',50);[n('tub',264+i*9,8,p,70+8*i) for i,p in enumerate(('D2','Eb2','D2'))];zit('st',264,294,'Ab4',16,64,1.5);n('chor',264,30,'D3',60)
    ch('st',294,8,'F4 A4',44);n('mute' if 0 else 'mt',306,8,'Ab4',80);zit('st',308,328,'D5',30,84,1.3);roll(330,353,40,120);zit('tp',334,353,'D3',50,104,2.);schlag(354,'D2 Ab2 D3',122,14);n('jc',354,30,0,104);n('gong',354,40,0,70)
    n('box',380,10,'A5',50);[n('sy2',380+i*1.6,3,mid('D3')+i*2,60) for i in range(9)];[n('tub',392+i*5,5,p,90) for i,p in enumerate(('D2','F2','Ab2'))];n('js',408,3,0,90);n('js',412,3,0,100)
    schlag(424,'C#2 G2 C#3',124,26);zit('st',424,458,'E5',90,60,1.2);n('gong',424,40,0,90);roll(440,486,50,116,1.4);zit('hn',460,486,'D3',50,96,2.)
    # they don't agree
    treib(488,600,2.5,1.06,0,1,1);schlag(504,'D2 A2 D3',118);schlag(542,'F2 C3 F3',118);schlag(554,'D2 Ab2 D3',122);schlag(590,'C2 G2 C3',124);n('jc',590,24,0,104);zit('st',606,632,'D4',40,24,1.6);n('tub',610,14,'D2',90);[n('hn',628+s*2.4,d*2.4,mid(p)-12,90) for s,d,p in THEMA[:3]];roll(636,652,60,122)
    treib(652,764,2.5,1.1,0,1,1);roll(764,779,60,124,1.);ch('sy',764,14,'D2',100);schlag(780,'F2 C3 F3',122,10);[n('st',780+i,1.6,mid('D4')+i*2,80) for i in range(16)];treib(798,882,2.5,1.16,3,1,1);schlag(882,'D2 Ab2 D3',124,8)
    # down there
    [n('sy2',888+i*1.5,3,mid('A4')-i*2,60) for i in range(8)];schlag(898,'C2 Gb2 C3',110,10);ch('pad',918,172,'D3 Eb3 A3',56);[n('box',922+i*17,10,p,46) for i,p in enumerate(('D5','A5','Eb5','D5'))];[n('tim',f,6,'D2',60) for f in(962,970,980,988)];[(n('cb',996+i*16,12,p,66),n('spc',1004+i*16,4,'D3',40)) for i,p in enumerate(('D2','Eb2','D2','C#2','D2','Eb2'))];[n('st',f,12,p,36) for f,p in((1014,'Ab5'),(1036,'G5'),(1056,'Ab5'))];n('box',1112,10,'A5',70);n('box',1115,10,'D6',60)
    # who it was for
    ch('pad',1124,84,'F3 C4 F4',56);[n('box',1132+i*8,12,p,72) for i,p in enumerate(('A5','C6','F5','G5','A5','F5','D5','C5'))];[n('vc',1132+i*19,20,p,62) for i,p in enumerate(('F2','D2','Bb1','C2'))]
    [n('box',1210+i*7,9,p,60) for i,p in enumerate(('D5','E5','C5'))];zit('st',1210,1248,'A4',18,40,2.);ch('st',1248,36,'F4 A4 C5',56);[n('box',1250+i*6,10,p,78) for i,p in enumerate(('F5','A5','C6','F6','E6','C6'))]
    zit('st',1288,1304,'D4',40,50,1.6);n('mt',1304,8,'Ab4',40);[n('vc',1318+i*8,10,p,70) for i,p in enumerate(('A2','C3','F3'))];ch('st',1320,22,'F3 A3 C4',50);schlag(1350,'C#2 G2 C#3',122,20);zit('st',1350,1378,'E5',90,60,1.2);n('gong',1350,30,0,80)
    [n('box',1384+i*5.6,7,mid('A5')-(0,2,4,5,7,9,11,12)[i],66-4*i) for i in range(8)];ch('pad',1380,56,'D3 F3 Ab3',56);n('vc',1408,26,'D2',70);n('st',1414,20,'F4',36)
    # her last one
    [n('pno',f,14,p,62) for f,p in((1440,'D4'),(1448,'F4'),(1456,'A4'),(1466,'C5'),(1476,'Bb4'),(1486,'A4'),(1494,'F4'),(1502,'G4'))];[ch('pno',f,24,k,44) for f,k in((1440,'D3 A3'),(1466,'Bb2 F3'),(1490,'C3 G3'))];ch('st',1466,50,'D4 F4 A4',44);[n('vn' if 0 else 'st',1486+i*8,10,p,60) for i,p in enumerate(('A5','G5','F5'))]
    ch('st',1518,68,'F3 C4 F4 A4',58);[n('box',1532+i*6,14,p,80) for i,p in enumerate(('F5','A5','C6','F6','E6','C6','D6','A5'))];[n('vc',1518+i*17,18,p,66) for i,p in enumerate(('F2','A2','Bb2','C3'))];[n('pno',1556+i*8,16,p,56) for i,p in enumerate(('C5','A4','F4'))]
    n('fag' if 0 else 'bn',1592,10,'F2',70);[n('bn',1608+i*2,2.4,mid('C2')+i,70+4*i) for i in range(8)];roll(1608,1627,30,104,1.2,'js',0);schlag(1628,'F2 C3 F3',108,8);[n('xy' if 0 else 'gl',1630+i*1.25,3,mid('F5')+(i*7)%19,52) for i in range(34)];n('bn',1676,5,'C3',70);n('box',1680,8,'C6',76)
    # and on again
    [n(i_,1696+s*2.5,d*2.55,mid(p)+3-o,w) for s,d,p in THEMA for i_,o,w in(('st',0,70),('hn',12,92)) if 1696+s*2.5<1850];[n('harf',1696+i*2.5,6,mid(('F3','C4','F4','A4','C5','A4','F4','C4')[i%8])+(0,-2,-4,-5)[(i//8)%4],54) for i in range(56)];[(n('tim',1696+i*20,8,'F2',80),n('cb',1696+i*20,18,p,70)) for i,p in enumerate(('F2','Eb2','Db2','C2','F2','Bb1','C2'))];roll(1786,1801,40,100);ch('tp',1802,20,'F3 C4 F4 A4',100);n('jc',1802,30,0,90);[n('box',1804+i*4,10,p,80) for i,p in enumerate(('F5','A5','C6','F6'))];ch('st',1802,52,'F4 A4 C5',56);[n('pno',1826+i*8,14,p,56) for i,p in enumerate(('C5','A4','G4','F4'))]
    roll(1862,1873,40,110);schlag(1874,'F2 C3 F3',120,16);ch('st',1874,34,'F4 A4 C5 F5',80);n('jc',1874,40,0,100);[n('box',1884+i*5,14,p,70) for i,p in enumerate(('C6','A5','F5'))];n('box',1914,14,'F6',60);b.save()
if __name__=='__main__': noten()
