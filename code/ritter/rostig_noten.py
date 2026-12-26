"""rostig_noten.py: the score for "Knight shift 2: Rust", 1359 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 rostig_noten.py -> rostig_music.wav
He's still got his fanfare. What comes in through the window has got two low reeds that grate against each other. But the first four notes of the fanfare are also in a musical box, and one hears that when the family's looked at. It comes back when the orange thing gets a drop of oil on it. Nobody listens"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(mb=(10,-.1,1.1,.4),bsn=(70,.1,1.15,.2),bcl=(71,-.2,1.05,.25),har=(21,.2,.7,.2))
N=1359;A1,A2,B1,B2,C1,C2,D1=0,200,332,587,745,935,1163
FAN='D4 r r A4 r D5 r r E5 F#5 G5 F#5 E5 r A4 r B4 r r D5 r B4 A4 r F#4 G4 A4 E4 D4 r r r'.split()
HF=(('D2','D3 F#3 A3'),('A2','C#3 E3 A3'),('G2','D3 G3 B3'),('D2','D3 F#3 A3'))
RUND='D5 F#5 A5 B5 A5 F#5 E5 G5 B5 D6 B5 G5 F#5 A5 E5 C#5'.split()
ROST='D2 r Eb2 D2 r Ab2 r G2 D2 r Eb2 F2 r Eb2 C2 r'.split()
KL='D5 A5 D6 E6 F#6 G6 F#6 E6 A5'.split()
def o_(p,o): return p[:-1]+str(int(p[-1])+o)
def noten():
    b=Band('rostig',N);n,seq,ch=b.n,b.seq,b.ch
    def fan(i,a,e,s=5.,v=84,o=0,von=0,k=.9):
        L=(FAN*4)[von:]
        for j,p in enumerate(L):
            f=a+j*s
            if f>=e-1: break
            if p!='r':
                m=1
                while j+m<len(L) and L[j+m]=='r' and m<3: m+=1
                n(i,f,min(s*m*k,e-f+4),o_(p,o),v+(7 if j%8==0 else 0))
    def unter(a,e,s=5.,v=1.,von=0,trom=1):
        for j in range(500):
            f=a+j*s;q=von+j
            if f>=e-1: break
            B_,K=HF[(q//8)%4]
            if q%4==0: n('tim' if q%8==0 else 'tu',f,s*2,B_,80*v)
            if q%8 in(0,3,4,6): ch('hn',f,s*.8,K,50*v)
            if trom: q%2==0 and n('sn',f,2,0,(64 if q%4==2 else 44)*v);q%8 in(6,7) and n('sn',f,1,0,44*v);q%4==0 and n('jk',f,3,0,84*v)
            if trom>1: q%4==2 and n('js',f,3,0,80*v);n('jh',f,1,0,40*v)
    def rund(i,a,e,s=3.,v=56,o=0,von=0):
        for j in range(400):
            f=a+j*s
            if f>=e-1: break
            n(i,f,s*.8,o_(RUND[(von+j)%16],o),v+(6 if j%4==0 else 0))
    def rost(a,e,s=5.,v=84,von=0,h=0):
        for j in range(400):
            f=a+j*s
            if f>=e-1: break
            p=ROST[(von+j)%16]
            if p!='r': m=band.mid(p)+h;n('tu',f,s*1.5,m,v);n('bsn',f,s*1.5,m+12,v-8);n('bcl',f+.5,s*1.4,m+13,v-22)
            (von+j)%4==0 and n('jk',f,3,0,v);(von+j)%8==4 and n('gong',f,10,0,v*.4)
    def tusch(f,ps='D3 F#3 A3 D4',v=100,l=7): ch('bs',f,l,ps,v);n('tim',f,8,ps.split()[0][:-1]+'2',v);n('jc',f,18,0,v*.68);n('jk',f,3,0,v)
    def dose(a,s=5.,v=60,m=9,i='mb'): [n(i,a+j*s,s*1.8,KL[j],v+(4 if j%4==0 else 0)) for j in range(m)]
    # one drop
    ch('tr',0,16,'D3 Ab3',34);n('cb',0,34,'D2',44);n('cel',12,3,'A6',44);seq('gl',16,1.4,'A6 G#6 F#6 E6 D6 C6 Bb5 Ab5 F#5 E5 D5',40,1.2,2);n('xy',34,3,'D6',72);n('pz',34,3,'D4',60);n('bn',38,4,'C#3',44);n('pz',43,3,'A4',48);n('xy',51,2,'Bb5',56);[n('har',53+i*2.6,2.6,p,44+3*i) for i,p in enumerate(('Eb4','E4','F4','F#4'))];n('bcl',60,5,'Eb3',50)
    for i,f in enumerate((64,72)): seq('sl',f-3,1.,('A3 Bb3 B3','B3 C4 C#4')[i],58,1.4);ch('pz',f,3,('D3 Eb3 Ab3','E3 F3 Bb3')[i],82);n('wb',f+1,1,0,56)
    seq('xy',80,1.,'D5 F5 Ab5 B5 D6',70,1.);n('slp',80,2,0,80);n('bn',88,3,'F2',56);n('bn',92,3,'E2',56);ch('pz',96,3,'D3 D4',80);n('jc',96,8,0,50)
    rund('vib',100,116,2.8,54);rund('gt2',100,116,2.8,44,-1);n('gl',116,4,'D6',54);n('gl',119,8,'A6',50);[n('mar',120+i*1.75,1.6,p,58) for i,p in enumerate('A4 D5 A4 E5 A4 F#5 A4 G5'.split())];seq('hp',133,.8,'D4 F#4 A4 D5 F#5 A5 D6',64,5.);ch('gl',134,14,'D6 F#6 A6',62);fan('tp',140,150,2.4,76);unter(140,150,2.4,.6,0,0)
    ch('hp',150,14,'G3 B3 D4 F#4 A4',56);seq('gl',151,2.2,'B5 D6 F#6 A6',48,5.);n('cui',160,3,3,30);n('hn',168,9,'D4',54);n('hn',177,9,'A3',50);dose(180,5.,60,4);ch('sl',178,24,'D4 F#4 A4',34)
    # it's come for the iron
    [n('st',200+i,1.,('Eb5','E5')[i%2],40+4*i) for i in range(6)];tusch(206,'D2 Ab2 D3 Eb3',104,6);seq('fl',207,1.1,'A6 F6 D6 B5 Ab5 F5 D5 B4 Ab4',64,1.4);[n('tim',210+i*1.4,1.4,'D2',40+3*i) for i in range(12)];n('cb',226,28,'D2',60);ch('tr',228,24,'D3 Ab3 Eb4',50);n('bcl',230,8,'Eb3',50);tusch(238,'D2 Ab2 Eb3 A3',100,7);n('gong',238,30,0,80)
    [tusch(f,p,88-4*i,4) for i,(f,p) in enumerate(((257,'D2 Eb3 A3'),(266,'Eb2 E3 Bb3'),(276,'E2 F3 B3')))];rost(258,296,4.4,86);[n('har',279+i*1.5,1.5,band.mid('A4')-i,60) for i in range(12)];[n('mar',288+i,1.,band.mid('D5')-2*i,60-2*i) for i in range(8)];n('bn',294,3,'D2',60)
    n('hn',297,4,'D4',56);seq('hn',302,1.6,'A3 D4 E4',70,1.8,5);n('js',312,3,0,80);n('tim',312,6,'A2',96);[n('sn',306+i,1,0,34+7*i) for i in range(6)];fan('tp',316,332,2.6,96);unter(316,332,2.6,.9);n('jc',319,14,0,70);ch('pz',328,3,'D3 A3 D4',80)
    # every blow costs him something
    f=B1;rost(f,f+22,3.6,90);tusch(f+7,'D2 Ab2 Eb3 A3',96,5);[n('sn',f+14+i,1,0,40+6*i) for i in range(8)];fan('tp',f+22,f+36,2.3,102);fan('st',f+22,f+36,2.3,70,1);unter(f+22,f+36,2.3,1.,0,2);tusch(f+36,'D3 G#3 D4 G4 C#5',116,6);n('pz',f+42,3,'F4',60)
    L=int(29);[n('st',f+42+i,1.1,band.mid('D4')+i//2+(i%2),44+1.8*i) for i in range(L)];[n('tim',f+44+i*2,2,'D2',44+3*i) for i in range(13)];[n('har',f+48+i*3,3,band.mid('Eb4')+i,48+3*i) for i in range(8)];tusch(f+71,'A2 E3 A3 C#4',96,4);seq('sl',f+72,.8,'E5 D5 C5 A4 F4 D4',62,1.3)
    ch('tb',f+81,14,'D3 Eb3 Ab3',104);n('tu',f+81,15,'D1',104);n('gong',f+81,20,0,90);[n('js',f+82+i,1,0,60) for i in range(14)];n('pz',f+98,3,'D4',60);n('wb',f+98,1,0,50)
    f=B1+102;unter(f,f+54,2.4,1.,0,2);rost(f,f+54,4.8,74);fan('tp',f,f+40,2.4,88,0,8);[tusch(f+x,p,112,5) for x,p in((7,'D2 A2 Eb3'),(18,'D3 F3 B3 E4'),(28,'Eb3 G3 C4 F#4'),(39,'E3 G#3 D4 G4'))];[seq('har',f+x+1,1.,q,64,1.) for x,q in((18,'A4 Ab4 G4 F#4 F4 E4'),(28,'Bb4 A4 Ab4 G4 F#4 F4'),(39,'B4 Bb4 A4 Ab4 G4 F#4'))];[n('oca',f+46+i*2.6,2.,p,64) for i,p in enumerate(('D5','A4','D5','A4','E5'))];ch('tr',f+54,10,'D3 Ab3 Eb4',70)
    f=B1+164;[n('tim',f+i,1,'D2',60+5*i) for i in range(8)];tusch(f+9,'G2 D3 G3 B3',108,4);seq('sl',f+10,.9,'D4 E4 F4 G4 A4 Bb4 B4 C5 D5 E5 F5 G5 A5 B5 C6 D6',62,1.4,2);rund('xy',f+10,f+27,1.7,74);rund('gt2',f+10,f+27,1.7,60,-1);n('tub',f+28,24,'D4',110);tusch(f+28,'D2 A2 D3',110,5);seq('cel',f+32,1.6,'A6 E6 B5 F5',42,2.)
    f=B1+192;rund('vib',f+1,f+11,2.4,54);n('gl',f+12,14,'D6',70);seq('hp',f+12,.7,'D4 F#4 A4 D5 F#5 A5',66,4.);dose(f+15,3.2,66,5);n('oca',f+20,6,'F#5',40);ch('st',f+27,3,'Ab4 D5',60);tusch(f+30,'D2 Ab2 Eb3 A3',112,5);ch('sus' if 0 else 'tr',f+32,8,'D4 Ab4',50)
    for i,(p,k) in enumerate((('D6','D4 F#4 A#4'),('E6','E4 G#4 C5'),('F#6','F#4 A#4 D5'))): x=B1+232+(0,9,16)[i];n('gl',x,8,p,60);ch('hp',x,8,k,60);ch('sl',x,8,k,46);n('clv',x+3,1,0,40);n('clv',x+6,1,0,40)
    # after it
    f=B2;[(n('tu',f+i*4,3,('D2','A1','G2','A1')[(i//1)%4],92),ch('gt2',f+i*4+2,2,('F#3 A3 D4','E3 A3 C#4','G3 B3 D4','E3 A3 C#4')[i%4],74),n('jk',f+i*4,2,0,92),n('js',f+i*4+2,2,0,70),n('jh',f+i*4+1,1,0,46),n('jh',f+i*4+3,1,0,46)) for i in range(10)];rund('xy',f,f+40,2.,86);rund('cl',f,f+40,2.,80);fan('tp',f+16,f+40,2.,72)
    f=B2+40;n('js',f+1,2,0,60);[n('ub',f+3+i*5,4.4,p,70) for i,p in enumerate('D2 F2 G2 G#2 A2'.split())];[n('jr',f+3+i*2.5,2,0,30) for i in range(12)];n('sax',f+6,5,'A3',58);n('sax',f+12,4,'C4',58);n('slp',f+17,2,0,96);n('pz',f+17,3,'D5',86);seq('sl',f+18,.8,'D5 E5 F5 G5 A5 B5 C6 D6',56,1.2);n('sax',f+24,7,'G#3',54);ch('pz',f+28,3,'D3 Ab3 D4',84);n('pz',f+31,3,'D3',70)
    f=B2+74;rund('pz',f,f+30,1.5,88);rund('mar',f,f+30,1.5,78,0,4);[n('sb' if 0 else 'ub',f+i*3,2.6,('D2','A2','E2','A2')[i%4],86) for i in range(10)];[n('jh',f+i*1.5,1,0,50) for i in range(20)];[n('jk',f+i*3,2,0,80) for i in range(10)];tusch(f+30,'D3 F3 Ab3 B3',108,5);[(n('jc',f+31+i*2,6,0,50),n('xy',f+31+i*2,2,('D6','Ab5','F6','B5')[i%4],70)) for i in range(4)]
    f=B2+112;fan('hn',f,f+16,2.6,84,0,8);ch('st',f+8,30,'D4 F4 Ab4',50);[n('har',f+12+i*2.4,2.4,band.mid('A4')-i,60-1.5*i) for i in range(12)];[n('tim',f+14+i*2.,2,'D2',70-2.6*i) for i in range(14)];n('bcl',f+40,8,'D3',44);n('cb',f+34,30,'D2',50)
    # and then nothing happens
    f=C1;[n('tim',f+a,5,'D2',v) for a,v in((3,40),(6,30),(12,70),(26,84))];n('tu',f+12,6,'D2',70);n('tu',f+26,7,'Eb2',76);[n('st',f+28+i*1.3,1.3,('Ab4','A4')[i%2],44+1.6*i) for i in range(15)];ch('tr',f+30,18,'D3 Ab3',54);n('vn',f+48,22,'A5',26);n('mb',f+72,6,'D5',50);n('pz',f+77,3,'A4',46);ch('sl',f+80,18,'D4 A4',34)
    f=C1+96;dose(f+4,4.6,68,9);ch('sl',f+4,38,'D4 F#4 A4',46);n('vc',f+4,18,'D3',56);n('vc',f+22,18,'G2',56);n('gl',f+24,10,'A6',44);seq('bsn',f+40,3.,'D3 A3 D4 E4',58,3.);n('bcl',f+40,12,'F#3',40);n('vc',f+53,15,'B2',62);ch('sl',f+53,16,'B3 D4 F#4',52);seq('vn',f+58,4.,'F#5 E5 D5',48,4.);n('oca',f+70,4,'D5',54);n('oca',f+76,4,'A4',54);n('oca',f+83,4,'B4',54);n('pz',f+87,2,'E4',50)
    # one for the small one
    f=C2;n('pz',f+6,3,'D4',54);n('hn',f+9,5,'A3',50);n('pz',f+14,3,'D4',54);n('hn',f+17,6,'B3',54);seq('hp',f+20,1.2,'D4 E4 F#4 A4 B4 D5',52,5.);ch('sl',f+20,34,'G3 D4 F#4 B4',38);n('vn',f+32,24,'D6',28);n('cel',f+43,3,'A6',50);seq('cel',f+47,1.2,'A6 G6 F#6 E6 D6 C#6 B5',46,1.4)
    f=C2+56;[(ch('gl',f+x,10,p,64+4*i),ch('hn',f+x,7,q,70+6*i),n('tim',f+x,6,r_,86+6*i),n('jc',f+x,18,0,60+8*i),seq('hp',f+x,.7,s,66,5.)) for i,(x,p,q,r_,s) in enumerate(((0,'D6 F#6','D3 F#3 A3','D2','D4 F#4 A4 D5 F#5'),(8,'E6 G6','E3 G3 B3','E2','E4 G4 B4 E5 G5'),(15,'F#6 A6','F#3 A3 D4','A2','F#4 A4 D5 F#5 A5'),(22,'A6 D6','A3 D4 F#4 A4','D2','A4 D5 F#5 A5 D6 F#6')))];dose(f+27,2.6,70,8);ch('sl',f+24,24,'D4 F#4 A4',44)
    f=C2+104;seq('oca',f,2.,'D5 F#5 A5 F#5 B5',68,1.7);[n('wb',f+a,1,0,80) for a in(15,19)];n('kal',f+22,3,'D5',50);n('ob',f+25,8,'A4',50);ch('sl',f+24,14,'B3 D4 F#4',40);fan('vc',f+34,f+64,4.6,60,-1);fan('sl',f+34,f+64,4.6,58,0);ch('hp',f+34,12,'D3 A3 D4 F#4',50);ch('gl',f+50,12,'D6 F#6 A6',60);seq('hp',f+49,.8,'D4 F#4 A4 D5 F#5 A5 D6',60,5.);seq('cel',f+56,2.,'A5 D6 E6 F#6',58,3.)
    f=C2+168
    for i,(p,q) in enumerate((('D3 F#3 A3 D4','D6 A5 F#5'),('E3 G3 B3 E4','E6 B5 G5'),('F#3 A3 D4 F#4','F#6 D6 A5'),('A3 C#4 E4 A4','A6 E6 C#6'))): x=f+i*7;ch('pz',x,3,p,84+4*i);n('jk',x,2,0,84);n('js',x+3.5,2,0,70);seq('xy',x,1.1,q,80,1.1);ch('gl',x+3,6,q,64);ch('bs',x+3,3,p,76+6*i);[n('sn',x+k*1.75,1,0,40+5*i) for k in range(4)]
    f=C2+196;tusch(f+3,'D3 F#3 A3 D4 A4',116,8);fan('tp',f+8,f+34,2.6,98);fan('oca',f+8,f+34,2.6,76,1);fan('st',f+8,f+34,2.6,70,0);unter(f+8,f+34,2.6,1.05,0,2);ch('gl',f+18,10,'D6 F#6 A6',60)
    # that's that, nearly
    f=D1;[(n('pz',f+i*9,3,('D3','A2','G2','D3','G2','A2','D3','A2','D3')[i%9],64),ch('gt',f+i*9+3,2.4,'F#3 A3 D4',46),ch('gt',f+i*9+6,2.4,'F#3 A3 D4',42)) for i in range(8)];fan('cl',f+4,f+44,3.,62);seq('hp',f+24,1.4,'D5 E5 F#5 A5 B5 D6',44,5.);seq('hn',f+38,3.,'D4 A4 D5',56,2.6);n('pic',f+52,2,'A6',76);n('js',f+52,2,0,50);n('cui',f+58,2,2,50);n('pz',f+62,3,'F#4',50)
    f=D1+78;seq('hn',f+3,2.6,'D4 A4 D5 r D4 A4 D5',74,2.4);[n('wb',f+3+i*2.6,1,0,50) for i in range(6)];n('gl',f+7,8,'D6',44);n('pz',f+18,3,'A4',56);n('pz',f+25,3,'Eb5',60);n('pz',f+28,3,'Eb4',56);[n('st',f+26+i,1.,('Eb5','E5')[i%2],36+4*i) for i in range(12)]
    f=D1+112;tusch(f+5,'D2 Ab2 D3 Eb3',108,6);seq('fl',f+6,1.1,'A6 F6 D6 B5 Ab5 F5 D5',60,1.4);[n('tim',f+8+i*1.3,1.3,'D2',50+4*i) for i in range(7)];tusch(f+17,'D2 Eb3 A3 Bb3',112,8);n('gong',f+17,24,0,90);rost(f+20,f+34,3.4,88);seq('hn',f+34,2.4,'D3 Ab3 D4',84,2.2);ch('tr',f+36,14,'D3 Ab3 Eb4',60);n('bn',f+48,3,'F3',56);n('bn',f+52,5,'E3',56);n('wb',f+49,1,0,50);n('mb',f+50,3,'D5',60);n('mb',f+55,4,'A5',60);ch('gl',f+61,10,'D6 F#6 A6',66);seq('hp',f+61,.8,'D4 F#4 A4 D5 F#5 A5',62,5.);n('mb',f+66,6,'D6',60);tusch(f+75,'D2 A2 D3 F#3 A3 D4',104,8);b.save()
if __name__=='__main__': noten()
