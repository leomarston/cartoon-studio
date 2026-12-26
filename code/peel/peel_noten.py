"""peel_noten.py: the score for "Peel", 1456 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 peel_noten.py -> peel_music.wav
A garage band: surf guitar, slapped bass, an organ that's a bit too fast, drums. He's got one tune, in minor. It gets thinner every time something's taken from him, till there's only a kalimba left. When it's all stuck back it comes in major.
The other one's got two notes, and they don't like each other"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(sb=(36,.05,1.15,.1),dg=(29,-.3,.62,.2),org=(18,.35,.6,.25),syl=(81,.15,.42,.25),mg=(28,-.3,.95,.15),tw=(26,.3,.9,.3))
N=1456;A1,A2,B1,B2,C1,C2,D1,D2=0,158,342,666,868,998,1124,1308
# eighths, two bars at a time
HELD='A4 r A4 C5 r A4 D5 r Eb5 D5 C5 A4 r G4 A4 r A4 r A4 C5 r D5 E5 r G5 E5 D5 C5 r A4 G4 r'.split()
SIEG='A4 r A4 C#5 r A4 D5 r E5 D5 C#5 A4 r B4 A4 r A4 r A4 C#5 r E5 F#5 r A5 F#5 E5 C#5 r B4 A4 r'.split()
GR=dict(m=('A1','A1','F1','G1'),d=('A1','D2','A1','E2'));AK=dict(m=('A3 C4 E4','A3 C4 E4','F3 A3 C4','G3 B3 D4'),d=('A3 C#4 E4','A3 D4 F#4','A3 C#4 E4','G#3 B3 E4'))
BOES='E2 r r Bb2 r r A2 r E2 r r Bb2 B2 r F2 r'.split()
def auf(p,o): return p[:-1]+str(int(p[-1])+o)
def noten():
    b=Band('peel',N);n,seq,ch=b.n,b.seq,b.ch
    def held(i,a,e,q=4.5,v=84,o=0,von=0,dur=False,k=.85):
        L=SIEG if dur else HELD
        for j in range(500):
            f=a+j*q
            if f>=e-1: break
            p=L[(j+von)%32]
            if p!='r': m=2 if L[(j+von+1)%32]=='r' else 1;n(i,f,min(q*m*k,e-f),auf(p,o),v+(6 if j%4==0 else 0))
    def rock(a,e,q=4.5,v=1.,von=0,dur=False,gt=1,voll=1,becken=0):
        """a bar is eight q"""
        t='d' if dur else 'm'
        for j in range(500):
            f=a+j*q
            if f>=e-1: break
            k=(j+von)%8;t_=((j+von)//8)%4;g=GR[t][t_];n('sb',f,q*.8,g if k%2==0 or k==7 else auf(g,1),(96 if k in(0,3,6) else 78)*v)
            k in(0,3,6) and n('jk',f,3,0,100*v);k in(2,6) and n('js',f,3,0,98*v);voll and n('jh' if k%4!=3 else 'jo',f,2,0,(58 if k%2==0 else 40)*v)
            if gt and k in(0,3,6): ch('mg' if gt==1 else 'dg',f,q*1.1,AK[t][t_],70*v)
            if gt and k in(1,4,7): ch('org',f,q*.6,AK[t][t_],50*v)
            becken and (j+von)%16==0 and n('jc',f,20,0,76*v)
    def boes(a,e,q=5.,v=80,o=0,ins=('tu','bn'),von=0,tr=0):
        for j in range(400):
            f=a+j*q
            if f>=e-1: break
            p=BOES[(j+von)%16]
            if p!='r': [n(i,f,q*1.6,p if tr==0 else tr_(p,tr),v-(0 if i==ins[0] else 10)) for i in ins];(j+von)%16 in(3,11) and ch('sl',f,q*2.4,'E4 Bb4 F5',v*.5)
    def tr_(p,h): return band.mid(p)+h
    def stich(f,ps='A2 E3 A3 C4 E4',v=100,l=6): ch('bs',f,l,ps,v);n('tb',f,l,ps.split()[0],v*.85);ch('dg',f,l*1.4,' '.join(ps.split()[:3]),v*.7);n('jc',f,18,0,v*.72);n('jk',f,3,0,v);n('js',f,3,0,v*.8)
    def ritsch(a,e,von='A3',bis=22,v=60,i='st'): L=max(4,int((e-a)/1.1));m=band.mid(von);[n(i,a+k*(e-a)/L,1.4,m+round(bis*(k/L)**1.3),v+30*k/L) for k in range(L)]      # it comes off
    # somebody collects
    ch('rh',0,9,'A3 C4 E4 G4',46);n('vib',2,8,'E5',44);n('vib',6,4,'G5',44);n('tb',9,8,'E3',78);n('sb',9,8,'E1',90);[n('jr',12+i*2,1,0,34+4*i) for i in range(4)];ritsch(18,34,'E3',26);seq('gl',34,1.2,'A6 E6 C6 A5 E5',46,3.)
    boes(52,88,5.,84);n('cb',52,34,'E2',54);n('tim',65,6,'E2',96);n('bd',65,4,0,100);ch('ch',66,24,'E4 Bb4',40);seq('cel',76,3.,'E6 Bb5 F6',50,4.);n('tri',76,12,0,44);n('tb',90,8,'Bb2',74);[n('jr',92+i,1,0,40+5*i) for i in range(8)]
    for i,(f,e) in enumerate(((100,110),(110,119),(119,127),(127,138))): m='A2 Bb2 B2 C3'.split()[i];stich(f,f'{m} {auf(m,1)}',84,3);ritsch(f+2,e,m[:-1]+'4',17,50+4*i);ch('st',f,e-f,('E4 C5 E5','F4 Db5 F5','F#4 D5 F#5','G4 Eb5 G5')[i],50+4*i)
    boes(138,158,2.5,94,0,('tu','tb'));boes(138,158,2.5,70,2,('bn',));[n('jk',138+i*5,3,0,96) for i in range(4)];[n('js',140.5+i*5,3,0,80) for i in range(4)];[n('jh',138+i*2.5,1,0,50) for i in range(8)]
    # five that work
    held('mt',A2+2,A2+46,5.6,62);[n('pz',A2+i*11.2,8,p,60) for i,p in enumerate('A2 E3 F2 G2'.split())];boes(A2+4,A2+44,5.6,42,0,('bn',));ch('sl',A2+22,22,'E4 A4 B4 E5',36);n('mg',A2+30,10,'E4',50)
    held('pz',A2+46,A2+68,3.,74);[n('clv',A2+46+i*6,1,0,40) for i in range(4)];n('xy',A2+62,2,'E5',60);n('xy',A2+66,2,'A5',66);ritsch(A2+70,A2+80,'A4',14,56,'pz');seq('gl',A2+80,1.2,'E6 A6 C7',50,3.);[n('js',A2+81+i,1,0,36+6*i) for i in range(11)]
    n('tim',A2+92,8,'A2',80);ritsch(A2+94,A2+100,'A3',12,70);stich(A2+100,'A2 E3 A3 C4 E4 A4',110,8);seq('mg',A2+103,1.4,'A3 C4 D4 E4 G4 A4',84,2.,3)
    f=A2+114;rock(f,f+46,4.6,.96,0,False,1);held('syl',f,f+46,4.6,86);held('mg',f,f+46,4.6,92);held('tp',f+18,f+46,4.6,66,0,4)
    n('pz',f+46,3,'A4',80);n('wb',f+47,1,0,50);n('pz',f+54,3,'E4',60);n('wb',f+55,1,0,40);seq('sl',f+60,.8,'A5 G5 F5 E5 D5 C5 B4 A4 G4 F4 E4',72,1.4);n('jc',f+60,14,0,70)
    # a fight. he's rather tall
    n('js',B1+5,3,0,90);n('sb',B1+5,6,'A1',90);n('tim',B1+14,8,'E2',116);n('bd',B1+14,4,0,116);stich(B1+14,'E2 Bb2 E3 A3',92,5);boes(B1+17,B1+34,4.2,88);n('jr',B1+20,6,0,40)
    ch('st',B1+34,10,'A4 B4 E5',40);held('pz',B1+34,B1+44,2.5,72);[n('js',B1+44+i,1,0,50+8*i) for i in range(5)];stich(B1+49,'A2 E3 A3 C4 E4',112,7);seq('mg',B1+53,1.8,'A3 C4 D4 Eb4 E4 A4',90,2.4,3)
    f=B1+64;rock(f,f+58,4.,1.06,0,False,2);held('mg',f,f+58,4.,98);held('syl',f+16,f+58,4.,80,0,4);held('tp',f+16,f+58,4.,82,0,4)
    for x,ps in((14,'A2 E3 A3 C4 E4'),(39,'C3 G3 C4 Eb4 G4'),(49,'D3 A3 D4 F4 A4')): stich(f+x,ps,116,5)
    seq('sl',f+50,.9,'E5 F5 G5 A5 B5 C6 B5 A5 G5 F5 E5 D5',56,1.4);n('tim',f+60,8,'A1',112);n('bd',f+60,4,0,110);held('mg',f+62,f+70,2.,84);n('pz',f+70,3,'Eb5',84);n('cui',f+71,2,0,60)
    # that sticks
    f=B1+140;n('gong',f,16,0,60);ch('bs',f,8,'E2 B2 F3 Bb3',86);n('tu',f,9,'E1',98);n('tb',f+9,9,'E3',86);[n('jr',f+9+i*1.2,1,0,40+5*i) for i in range(7)];ritsch(f+10,f+17,'A3',17,60);stich(f+17,'Bb2 F3 Bb3 E4',92,4);stich(f+24,'E2 Bb2 E3 Bb3',110,6);ch('tr',f+26,14,'E3 Bb3 F4',70);boes(f+30,f+40,2.5,94,0,('tu','tb'));[n('st',f+30+i,1.2,('B4','C5')[i%2],60+3*i) for i in range(10)];stich(f+40,'E2 B2 F3 Bb3 E4',122,5)
    f=B1+184;n('bd',f+4,5,0,122);n('jc',f+4,24,0,96);n('tim',f+4,10,'E1',116);seq('oca',f+8,1.6,'A5 F5 D5 B4 G4',52,1.6);n('tu',f+13,7,'E2',62);n('tu',f+17,5,'Bb1',62);ch('pz',f+18,3,'E4 Bb4 F5',72);n('gl',f+18,8,'E6',50);[n('js',f+24+i,1,0,40+9*i) for i in range(6)]
    # up. every bounce a step higher
    f=B1+214;rock(f+4,f+34,3.,1.04,0,False,1,1)
    for i,x in enumerate((4,10,16,22,28,33)): p='A4 C5 D5 Eb5 E5 A5'.split()[i];stich(f+x,f'{auf(p,-2)} {auf(p,-1)}',84,2);n('xy',f+x,3,auf(p,0),84);seq('mg',f+x,1.,f'{p} {auf(p,1)}',88,1.6);seq('syl',f+x+1,1.2,f'{p} {auf(p,1)}',66,1.6)
    seq('st',B1+241,.9,'A6 G6 E6 D6 C6 A5 G5 E5 D5 C5 A4 G4 E4',66,1.4,3);stich(B1+255,'A1 E3 A3 C4 E4 A4',122,6);seq('xy',B1+259,1.8,'E6 A6 D6 G6',46,2.)
    # him, him, him
    f=B1+264
    for i,(d,ps) in enumerate(((10,'A2 E3 A3 C4'),(10,'E2 Bb2 E3 Bb3'),(7,'C3 G3 C4 Eb4'),(6,'F2 B2 F3 B3'),(5,'D3 A3 D4 F4'),(6,'E2 B2 F3 Bb3'))):
        sie=i in(0,2,4);stich(f,ps,88+5*i,3);[n('jh',f+k*d/4.,1,0,60) for k in range(4)];n('js',f+d/2.,2,0,84);(seq('mg',f,d/4.,('A4 C5 D5 E5','','C5 Eb5 G5 C6','','D5 F5 A5 D6','')[i],96,d/5.) if sie else seq('tb',f,d/3.,('','E3 Bb3 A3','','F3 B3 Bb3','','Bb3 E3 E2')[i],96,d/4.));f+=d
    n('sb',B1+308,12,'E1',84);seq('pz',B1+312,3.,'E4 C4 A3',62,2.4)
    # where he's ticklish
    f=B2;boes(f,f+11,3.6,84);held('xy',f+3,f+15,1.8,70);n('js',f+15,3,0,96);seq('mg',f+15,2.6,'A3 Bb3 B3 C4 Db4',80,2.2,4);ritsch(f+16,f+28,'E4',19,56);ch('st',f+28,8,'E5 F5 B5 C6',96);n('pic',f+28,7,'B6',70);n('jc',f+28,10,0,90);ch('bs',f+28,6,'E3 B3 F4',90);stich(f+42,'E2 Bb2 E3 A3',104,4);n('slp',f+42,2,0,96);n('tu',f+46,6,'E2',60)
    n('vc',f+52,5,'A3',56);n('ob',f+52,5,'E4',56);[n('js',f+57+i,1,0,44+8*i) for i in range(7)];stich(f+64,'D3 A3 D4 F4 A4',110,3);stich(f+67,'E3 B3 E4 G4 B4',118,6);seq('hp',f+67,.6,'E4 G4 B4 E5 G5 B5 E6',64,3.)
    f=B2+74;rock(f,f+68,3.8,1.1,0,False,2,1,1);held('mg',f,f+68,3.8,100);held('syl',f,f+68,3.8,84);held('tp',f+30,f+68,3.8,88,0,8);ch('st',f,30,'A4 C5 E5',52);ch('st',f+30,16,'F4 A4 C5 F5',60);ch('st',f+46,20,'G4 B4 D5 G5',64)
    stich(B2+151,'A1 E3 A3 C4 E4 A4',124,6);[n('js',B2+154+i,1,0,50+7*i) for i in range(6)]
    f=B2+160;stich(f+4,'Bb2 F3 Bb3 E4',100,3);ritsch(f+4,f+10,'E4',12,64);stich(f+10,'A2 E3 A3 Eb4',100,3);ritsch(f+10,f+16,'Eb4',14,64);n('pz',f+16,3,'A3',70);n('wb',f+17,1,0,44);seq('sl',f+20,.7,'A5 G5 F5 E5 D5 C5 B4 A4 G4',74,1.4);n('tim',B2+189,8,'A1',90);n('kal',B2+193,5,'A4',56);n('kal',B2+198,8,'E4',50)
    # there was one thing left
    n('tim',C1+5,8,'E1',114);stich(C1+5,'E2 Bb2 E3 Bb3',96,6);boes(C1+9,C1+20,3.4,92,0,('tu','tb'));ch('ch',C1+10,28,'E4 Bb4 F5',56);ch('sl',C1+13,26,'E3 Bb3 E4',56);ritsch(C1+19,C1+34,'C4',30,60);ritsch(C1+19,C1+34,'E3',30,50,'sl');n('cb',C1+34,34,'E1',70);n('gl',C1+36,20,'E6',30)
    n('hb' if 0 else 'cb',C1+50,16,'E2',44);n('pz',C1+52,3,'Bb3',50);n('pz',C1+58,3,'E3',50);n('clv',C1+54,1,0,30);n('clv',C1+55,1,0,26)
    stich(C1+70,'E2 B2 F3',92,4);[n('tr',C1+71+i*5,6,p,60+4*i) for i,p in enumerate(('E3','F3','F#3','G3'))];ritsch(C1+71,C1+90,'E3',15,46);ch('st',C1+92,10,'B4 C5 F5',50);n('kal',C1+97,4,'A4',54);n('kal',C1+100,5,'C5',56);[seq('cel',C1+f_,1.8,'E6 Bb5 F6',52,4.) for f_ in(106,113)];n('tri',C1+106,14,0,50);held('kal',C1+118,C1+130,2.,66);stich(C1+121,'A2 E3 A3 C4',96,5)
    # got it
    f=C2;[n('tim',f+i*2.2,2,'A1' if i%4 else 'E2',74+2*i) for i in range(12)];held('mg',f,f+16,2.2,84);n('sb',f,16,'A1',84);seq('syl',f+9,.7,'E4 F4 G4 A4 B4 C5 D5 E5 F5 G5',52,1.1,2);[n('jh',f+16+i*1.5,1,0,40+4*i) for i in range(8)];ch('tr',f+16,12,'E4 A4 B4',54);stich(f+27,'A2 E3 A3 C4 E4',104,5)
    f=C2+32;[n('tr',f+i*3.5,3.6,band.mid('A3')+i,56+4*i) for i in range(4)];n('tu',f+5,8,'E2',56);n('oca',f+6,5,'E5',46);stich(f+14,'A2 E3 A3 C4 E4 A4',104,3);n('pic',f+17,3,'B6',72);ch('st',f+17,3,'E5 F5 B5',76);[n('js',f+20+i,1,0,60+9*i) for i in range(6)];ritsch(f+20,f+26,'A3',12,66)
    rock(f+26,f+57,3.2,1.12,0,False,2,1,1);held('mg',f+26,f+57,3.2,104);held('tp',f+26,f+57,3.2,92);ritsch(f+26,f+46,'E3',36,70);ritsch(f+46,f+57,'A4',24,74);n('gl',f+59,8,'A6',50)
    f=C2+92;seq('sl',f,1.1,'A5 G5 E5 D5 C5 A4 G4 E4',52,1.6);n('js',f+9,2,0,50);n('sb',f+9,4,'A1',80);n('bd',f+12,4,0,120);n('tim',f+12,10,'E1',110);n('tu',f+13,6,'E1',80);held('kal',f+20,f+34,3.,70,0,0,True);[n('js',f+26+i,1,0,36+8*i) for i in range(8)]
    # everything back, and in major
    f=D1;stich(f,'A2 E3 A3 C#4 E4 A4',116,8);rock(f,f+74,4.2,1.08,0,True,1,1,1);held('tp',f,f+74,4.2,98,0,0,True);held('mg',f,f+74,4.2,96,0,0,True);held('syl',f+33,f+74,4.2,78,0,8,True);held('xy',f+33,f+74,4.2,66,1,8,True);ch('st',f,33,'A4 C#5 E5',56);ch('st',f+33,18,'A4 D5 F#5',60);ch('st',f+51,23,'A4 C#5 E5 A5',64)
    seq('oca',D1+74,1.1,'A6 G#6 F#6 E6 D6 C#6 B5',56,1.4);n('tu',D1+82,6,'A1',98);n('bd',D1+82,4,0,100);n('xy',D1+90,3,'E5',84);n('pz',D1+90,3,'A3',84);n('xy',D1+94,2,'C#5',56)
    f=D1+100;held('pz',f,f+6,2.4,70,0,0,True);seq('hp',f+5,.7,'A3 C#4 E4 A4 C#5 E5 A5 C#6 E6',66,3.);stich(f+12,'A2 E3 A3 C#4 E4 A4',120,12);ch('st',f+12,22,'C#5 E5 A5 C#6',66);ch('ch',f+12,24,'A4 C#5 E5',60);seq('gl',f+12,1.4,'A6 E6 C#6 A5 E6 A6',60,4.);n('mt',f+27,5,'E5',60);n('mt',f+32,4,'F5',58)
    f=D1+138;held('cl',f,f+6,2.,66,0,0,True);ritsch(f+6,f+12,'A3',17,60);n('js',f+12,2,0,70);n('tu',f+17,4,'A1',84);seq('cl',f+20,2.4,'E5 C#5 A4 B4 A4',64,1.8);n('xy',f+34,3,'A5',74);seq('gl',f+34,1.2,'E6 A6',50,3.);held('mg',f+37,f+46,2.2,60,0,8,True)
    # six
    f=D2;[n('pz',f+i*2.8,2,p,60+3*i) for i,p in enumerate('A3 C#4 E4 F#4 G#4'.split())];stich(f+14,'A2 E3 A3 C#4 E4',112,6);n('bn',f+20,4,'E2',62);n('bn',f+25,6,'Bb2',62);seq('kal',f+33,2.6,'A4 C#5 E5 A5',56,2.2)
    f=D2+46;held('kal',f,f+40,5.2,64,0,0,True,1.6);held('cl',f+5.2*8,f+44,5.2,44,0,8,True);[ch('gt2',f+i*10.4,9,('A2 E3 A3 C#4','A2 F#3 A3 D4','A2 E3 A3 C#4','E2 E3 G#3 B3')[i%4],56) for i in range(4)];ch('sl',f,42,'A3 E4 C#5',36);n('tri',f+34,10,0,34)
    f=D2+88;n('cb',f+10,34,'E1',48);n('pz',f+12,3,'E3',58);n('pz',f+14,3,'Bb3',62);n('clv',f+20,1,0,30);n('clv',f+25,1,0,30);n('pz',f+27,3,'F4',50);seq('cel',f+36,2.6,'E6 Bb5 F6',52,4.);ch('tr',f+34,14,'E4 Bb4 F5',50);stich(f+50,'E2 Bb2 E3 Bb3',104,7);b.save()
if __name__=='__main__': noten()
