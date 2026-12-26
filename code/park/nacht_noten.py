"""nacht_noten.py: the score for "Lights out", 1840 pictures. SF2=... python3 nacht_noten.py
Twelve pictures a beat as soon as the band plays: fiddle, bass, drums, and whoever's got a wing free"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(git=(26,-.2,.85,.25),bs=(33,.05,1.15,.1),mute=(28,-.25,.9,.15),lead=(80,.1,.35,.25),dist=(29,.25,.6,.25),fid=(110,.1,.85,.3),bas=(32,.3,1.25,.2),akk=(21,-.3,.55,.25),pfeif=(78,.15,.5,.45),orgel=(16,.2,.45,.25))
N=1840
# sixteenths, three pictures each. A minor, sixteen beats, then again with something on top
M1='A4 C5 E5 A5 G5 E5 C5 E5 D5 F5 A5 F5 E5 D5 C5 B4 A4 C5 E5 A5 B5 A5 G5 E5 F5 D5 B4 G#4 A4 r A4 r'
M2='E5 r E5 F5 G5 E5 C5 E5 D5 r D5 E5 F5 D5 B4 D5 C5 E5 A5 E5 C5 E5 A5 C6 B5 G#5 E5 G#5 A5 r A5 r'
AK=['A','A','D','E','A','C','E','A'];BASS=dict(A=('A1','E2'),D=('D2','A2'),E=('E2','B1'),C=('C2','G2'));KL=dict(A='A3 C4 E4',D='A3 D4 F4',E='G#3 B3 E4',C='G3 C4 E4')
def noten():
    b=Band('nacht',N);n,seq,ch=b.n,b.seq,b.ch;mid=band.mid
    def geige(a,e,v=88,s=3.,i0=0,tr=0):
        T=(M1+' '+M2).split()
        for j in range(int((e-a)/s)):
            p=T[(j+i0)%len(T)];p!='r' and n('fid',a+j*s,s*1.05,mid(p)+tr,v+(8 if j%4==0 else 0))
    def kapelle(a,e,v=1.,g=1,i0=0,akk=1,dr=1):
        for j in range(int(round((e-a)/12.))):
            f=a+j*12;h=AK[((j+i0)//2)%8];n('bas',f,9,BASS[h][(j+i0)%2],96*v)
            if akk: [n('akk',f+6,4,p,58*v) for p in KL[h].split()]
            if dr: n('jk',f,2,0,(88 if j%2==0 else 56)*v);n('js',f+6,2,0,58*v);n('jh',f,1.5,0,34*v);n('jh',f+6,1.5,0,44*v);j%4==3 and [n('js',f+k*3,1.5,0,(44+8*k)*v) for k in range(4)]
        g and geige(a,e,88*v,3.,i0*4)
    def zirp(f,v=50,k=3,p='E6'): [n('fid',f+i*3,1.4,p,v) for i in range(k)]
    def wiege(a,e,v=1.):
        for j,p in enumerate('C5 G4 E4 G4 A4 F4 C4 F4 B4 G4 D4 G4 C5 G4 E4 C4'.split()): f=a+j*7.;f<e and n('cel',f,8,p,46*v);f<e and j%4==0 and ch('gt',f,24,('C3 G3 E4','F3 A3 C4','G3 B3 D4','C3 G3 E4')[(j//4)%4],42*v)
    wiege(4,96);wiege(100,128,.8)
    # it starts
    zirp(128);n('mute',138,2,'F#3',60);zirp(162);n('pz',168,3,'F#4',44);zirp(199);n('pz',200,3,'F4',46);zirp(222);zirp(248,50);n('pz',250,3,'E4',46);zirp(270)
    # what one can do about it
    for i,(f,p) in enumerate(((284,'A2'),(312,'C3'),(340,'D3'),(362,'E3'),(392,'F3'),(424,'E3'))): n('mute',f,3,p,64);n('clv',f+6,1,0,34);n('mute',f+14,3,mid(p)+1,50)
    [zirp(f,46+i*4) for i,f in enumerate((298,326,376,408))];[n('clv',340+i*3,1,0,30+i*2) for i in range(7)];[n('fid',424+i*2.6,1.4,'E6',46+i*2) for i in range(20)];[n('st',424+i*1.5,1.6,mid('F#4')+i%2,20+i*2) for i in range(34)]
    n('jc',490,14,0,60);ch('dist',490,6,'A2 E3 A3',90);n('jk',490,3,0,100);[n('lead',506+i*.8,1.2,mid('A4')+i*2,46) for i in range(8)]
    # nobody hears us: one note a step
    for i,s in enumerate((0,9,18,27,36,45,78,87,96)): n('pz',534+s,4,('A3','C4','B3','D4','C4','E4','D#4','F4','E4')[i],66);n('bas',534+s,5,('A1','E2')[i%2],70)
    [zirp(f,42) for f in(538,556,574,612,626)];n('tri',588,5,0,30);n('clv',600,1,0,24);n('pfeif',640,18,'E5',44)
    # there he is. slowly
    geige(666,753,66,6.);[ch('gt',666+i*24,22,k,38) for i,k in enumerate(('A2 E3 C4','A2 E3 C4','D3 A3 F4','E3 B3 G#4'))]
    [n('lead',754+i,1.3,mid('E5')-i*3,60) for i in range(6)];n('mute',760,3,'A2',96);n('jk',760,3,0,110);n('pz',794,3,'C4',44);n('pz',800,3,'E4',44);ch('gt',808,12,'A3 C4 E4 A4',54)
    wiege(824,878,.8)
    # and there are the others
    ch('dist',880,10,'A2 E3 A3 C4',110);n('jc',880,20,0,104);kapelle(880,916,1.,1,5);kapelle(916,976,1.,1,0);n('jc',976,18,0,80);kapelle(976,1072,1.,1,0)
    kapelle(1072,1156,.62,1,8);n('jc',1156,18,0,90);kapelle(1156,1324,1.08,1,0);[ch('orgel',1156+i*24,22,KL[AK[i%8]],44) for i in range(7)];n('jc',1252,16,0,70)
    # from upstairs one only hears the bass
    kapelle(1324,1384,.5,0,14,0,1);n('mute',1350,2,'C5',80);n('tb',1362,10,'A2',70);n('tb',1374,10,'G#2',74)
    kapelle(1384,1396,1.,1,3);n('jc',1398,3,0,60);[(n('tim',f,8,'A1',118),n('bd',f,4,0,120)) for f in(1398,1408,1418)];n('fid',1399,3,'G#5',60);n('mute',1426,2,'D3',40);zittern=[n('st',1440+i*1.5,1.6,mid('A4')+i%2,18+i*.8) for i in range(30)];n('tb',1450,14,'E2',64)
    [n('pz',1514+i*5,3,mid('A5')-i*2,48) for i in range(7)];[n('pz',1520+i*7,3,('A3','E3')[i%2],40) for i in range(5)]
    # it's very quiet
    n('pz',1579,3,'E4',34);n('pz',1618,3,'F4',34);n('pz',1662,3,'A4',40);[zirp(f,30,3,'E5') for f in(1684,1704,1724)];[n('cel',f,10,p,38) for f,p in((1690,'C5'),(1698,'G4'),(1706,'E4'),(1714,'C4'))];ch('gt',1698,26,'C3 G3 E4',34)
    # not for everybody
    [zirp(f,40,3,'E5') for f in(1730,1750,1770)];n('mute',1752,3,'F#2',60);n('mute',1764,3,'F2',52);n('mute',1782,3,'E2',50);ch('git',1792,16,'A2 E3 A3 C4 E4',76);n('jk',1792,3,0,84);n('tri',1812,5,0,34);b.save()
if __name__=='__main__': noten()
