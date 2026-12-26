"""haare_noten.py: the score for "A bit off the top", 1942 pictures. SF2=... python3 haare_noten.py"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(git=(26,-.2,.85,.25),bs=(33,.05,1.15,.1),orgel=(16,.2,.5,.25),lead=(80,.1,.35,.25),dist=(29,.25,.6,.25),mute=(28,-.25,.9,.15),twang=(27,-.1,.95,.45),pfeif=(78,.15,.55,.45),rhod=(4,-.1,.8,.3),flor=(75,.2,.6,.35))
N=1942
def noten():
    b=Band('haare',N);n,seq,ch=b.n,b.seq,b.ch;mid=band.mid
    AK=(('C2','E3 G3 B3'),('A1','E3 G3 C4'),('F2','E3 A3 C4'),('G2','F3 A3 D4'))
    def matt(a,e,q=8.,v=1.,von=0):
        for j in range(300):
            f=a+j*q
            if f>=e-1: break
            k=(j+von)%8;B,K=AK[((j+von)//8)%4]
            if k in(0,3): n('bs',f,q*1.6,B,86*v)
            if k==6: n('bs',f,q*.8,mid(B)+7,74*v)
            if k in(2,5): ch('git',f,q*1.1,K,58*v)
            k in(0,5) and n('jk',f,2,0,74*v);k in(2,6) and n('js',f,2,0,46*v);n('jh',f,1.5,0,(34 if k%2==0 else 22)*v)
    def zittern(i,a,e,p='D4',v=30,v2=60,s=1.5): m=mid(p);L=int((e-a)/s);[n(i,a+j*s,s*1.1,m+(j%2),v+(v2-v)*j/max(1,L)) for j in range(L)]
    def fels(a,e,q=5.,v=1.,R=('C3 G3','C3 G3','Eb3 Bb3','F3 C4')):
        for j in range(int((e-a)/q)):
            f=a+j*q;K=R[(j//8)%4];n('jk' if j%4 in(0,3) else 'js' if j%4==2 else 'jh',f,2,0,(96 if j%4!=1 else 50)*v);n('jh',f,1.5,0,42*v)
            if j%8 in(0,1,3,4,6): ch('dist',f,q*.85,K,80*v)
            n('bs',f,q*.9,mid(K.split()[0])-12,92*v)
    def salon(a,e,q=6.,v=1.,m=1):
        """what's on at the barber's"""
        W=(('F2','A3 C4 E4'),('D2','A3 C4 F4'),('G2','Bb3 D4 F4'),('C2','Bb3 E4 G4'));M='C5 A4 r F4 A4 r G4 F4 D5 Bb4 r G4 Bb4 r A4 G4'.split()
        for j in range(int((e-a)/q)):
            f=a+j*q;k=j%4;B,K=W[(j//4)%4];k==0 and n('bs',f,q*2,B,66*v);k==2 and n('bs',f,q*1.5,mid(B)+7,58*v);k in(1,3) and ch('rhod',f,q*.9,K,46*v);n('jr' if 0 else 'jh',f,1.5,0,24*v);k==2 and n('js',f,1.5,0,26*v)
            if m and M[j%16]!='r': n('flor',f,q*.9,M[j%16],50*v)
    # 1 a normal afternoon
    matt(0,44,8.,.85);[n('orgel',f,l,p,58) for f,l,p in((8,14,'G4'),(24,6,'E4'),(32,12,'D4'))];n('mute',46,3,'G2',60);n('mute',58,3,'C3',64);[n('pz',62+i*4,3,p,60) for i,p in enumerate(('C4','D4','Eb4'))];n('mute',96,3,'F#2',56);n('mute',112,3,'F2',52);n('clv',122,1,0,40)
    [n('pz',142+i*3,3,p,54+3*i) for i,p in enumerate(('G4','A4','B4','C5'))];n('tri',154,6,0,54);n('mute',170,3,'C4',50);n('mute',182,3,'F#3',50);n('mute',194,3,'C3',80);n('mute',202,3,'B2',50);ch('git',210,14,'C4 E4 G4 C5',80);n('jc',210,14,0,50)
    # 3 round the corner
    matt(238,284,7.,1.);ch('dist',284,8,'C3 Gb3 C4',100);n('jk',284,3,0,110);n('jc',284,14,0,60);n('mute',300,3,'F#2',50);n('mute',306,3,'F2',50);matt(318,370,7.,1.,4)
    # 4 at the barber's
    salon(372,448,6.,1.);[n('js',448+i*1.6,1.4,0,48+i*2) for i in range(24)];[n('xy',448+i*1.6,1.4,mid('C5')+(i*7)%13,50) for i in range(24)];ch('git',488,16,'F4 A4 C5 F5',84);n('jc',488,18,0,60);salon(512,628,6.,.9);[n('tb' if 0 else 'lead',f,5,p,46) for f,p in((576,'C4'),(586,'F4'),(596,'Bb4'))];[n('lead',608+i,1.4,mid('Bb4')-i*2,44) for i in range(7)]
    zittern('st',630,649,'F#4',20,70,1.5);n('mute',650,3,'C3',96);n('jk',650,3,0,100);[n('xy',652+i*1.4,1.5,mid('C6')-i*3,46) for i in range(8)];n('clv',680,1,0,60)
    n('mute',700,3,'F#2',50);n('clv',734,1,0,40);n('mute',746,3,'F2',48);[n('flor',f,l,p,44) for f,l,p in((758,6,'E5'),(766,6,'Eb5'),(774,18,'D5'))];n('mute',782,3,'C3',74)
    # 9 one drop
    salon(804,832,6.,.7,0);n('tri',840,8,0,50);n('pz',848,3,'C5',60);[n('xy',856+i*1.4,2,p,70) for i,p in enumerate(('C5','E5','G5','C6'))];ch('rhod',864,16,'F3 A3 C4 E4',60);salon(882,926,6.,.8);[n('pz',f,3,p,58) for f,p in((926,'C4'),(936,'Eb4'),(946,'Gb4'))];n('mute',954,3,'C4',74);[n('pz',962+i*3,3,p,56+4*i) for i,p in enumerate(('G4','Ab4','A4','Bb4','B4'))];zittern('st',982,1022,'B4',24,84,1.8);[n('lead',985+i*2.2,2.2,mid('C4')+(i%3)*2,36) for i in range(16)];n('mute',1024,3,'C3',84);n('pz',1032,3,'G5',50)
    # 11 nothing. then something
    n('clv',1060,1,0,36);n('clv',1072,1,0,36);n('pz',1078,4,'C6',74);n('tim',1088,4,'C2',44);n('tim',1094,4,'C2',56);zittern('tim',1097,1112,'C2',50,120,1.3);[n('lead',1100+i*.8,1.2,mid('C3')+i*2,60) for i in range(15)]
    fels(1112,1186,4.8,1.);n('jc',1112,22,0,104);[n('lead',1116+i*2.4,2.3,mid('C5')+(0,3,5,7,10,7,5,3)[i%8]+(0,0,3,5)[(i//16)%4],52) for i in range(28)]
    zittern('tim',1194,1206,'C2',30,90,1.4);fels(1206,1270,4.8,1.);n('jc',1206,22,0,110);[n('tb',f,l,p,84) for f,l,p in((1206,8,'C4'),(1216,8,'Eb4'),(1226,16,'F4'),(1246,8,'G4'),(1256,12,'Bb4'))]
    fels(1284,1324,4.4,.9);ch('dist',1324,10,'C3 Gb3',100);n('jk',1324,3,0,108);n('mute',1340,3,'F#3',80);n('mute',1352,3,'F3',54);ch('orgel',1370,26,'F#2 C3',56);n('bs',1370,26,'F#1',84);zittern('git',1374,1396,'F#3',24,70,1.6);ch('dist',1396,14,'C3 Gb3',90)
    # 16 there's one who can
    ch('twang',1413,14,'C3 G3 C4',92);n('js',1423,2,0,90);n('js',1432,2,0,100);n('jk',1432,2,0,100);fels(1438,1520,4.2,1.1,('C3 G3','Eb3 Bb3','F3 C4','G3 D4'));n('jc',1438,20,0,96);[n('tp',f,l,p,84) for f,l,p in((1438,6,'C5'),(1445,4,'C5'),(1450,14,'G5'),(1468,6,'F5'),(1476,6,'Eb5'),(1484,18,'F5'))];zittern('st',1490,1520,'G5',60,110,1.4);zittern('st',1520,1534,'C6',70,118,1.3)
    ch('dist',1535,12,'C3 G3 C4 E4',116);n('jk',1535,4,0,124);n('gong',1535,40,0,80);fels(1542,1604,4.8,.9);n('jc',1542,20,0,90);[n('pz',f,3,p,54) for f,p in((1610,'C5'),(1614,'E5'),(1618,'G5'))];n('js',1622,2,0,80);n('jk',1622,2,0,80);ch('git',1626,12,'C4 E4 G4 C5',70)
    salon(1642,1716,6.,1.);n('mute',1686,3,'C5',70);n('pz',1692,3,'Gb5',54)
    # 19 the bit that ran down
    matt(1720,1762,8.,.8);[n('orgel',f,l,p,56) for f,l,p in((1728,10,'G4'),(1740,6,'E4'),(1748,12,'D4'))];n('mute',1765,3,'C3',60);n('mute',1782,3,'F#3',80);n('mute',1796,3,'F3',54);n('mute',1804,3,'E3',54);n('mute',1812,3,'Eb3',54);[n('lead',1836+i*.8,1.2,mid('C5')+i*2,46) for i in range(6)];ch('git',1841,16,'C4 E4 G4 C5',84);n('jk',1841,3,0,90);n('jc',1841,16,0,54);matt(1856,1912,8.,.85);[n('orgel',f,l,p,58) for f,l,p in((1864,10,'E5'),(1876,6,'D5'),(1884,14,'C5'))];n('pz',1892,3,'G5',56);ch('git',1916,8,'C3 G3 C4 E4',84);n('jk',1916,3,0,96);n('jc',1916,14,0,50);b.save()
if __name__=='__main__': noten()
