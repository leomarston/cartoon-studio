"""spiel_noten.py: the score for "Your turn", 2292 pictures. SF2=... python3 spiel_noten.py
Indoors it's a band in the corner of a bar. On the board the same tune's got a drum kit and no manners"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(git=(26,-.2,.85,.25),bs=(33,.05,1.15,.1),mute=(28,-.25,.9,.15),lead=(80,.1,.40,.25),dist=(29,.25,.62,.25),dis2=(30,-.3,.5,.25),bas=(32,.2,1.2,.2),tuba=(58,.2,1.,.25),akk=(21,-.3,.5,.25),orgel=(16,.2,.45,.25),harf=(46,-.3,.9,.5),cemb=(6,-.1,.7,.3),fag=(70,.2,1.1,.28),kir=(19,0,.5,.6),wt=(59,.3,.8,.28))
N=2292
T1='F4 A4 C5 D5 C5 A4 G4 r A4 C5 F5 E5 D5 C5 A4 r Bb4 D5 F5 G5 F5 D5 Bb4 r A4 C5 A4 G4 F4 G4 A4 r F4 A4 C5 D5 C5 A4 C5 r D5 F5 A5 G5 F5 D5 C5 r Bb4 D5 G5 F5 D5 Bb4 G4 r C5 Bb4 A4 G4 F4 r F4 r'.split()
AK=['F','D','B','F','F','D','G','C'];TO=dict(F=('F2','C3','A3 C4 E4'),D=('D2','A2','F3 C4 E4'),B=('Bb1','F2','A3 D4 F4'),G=('G2','D2','Bb3 D4 F4'),C=('C2','G2','Bb3 E4 G4'))
RIFF='D2 D2 D3 D2 F2 D2 G2 Ab2 D2 D2 D3 D2 C3 A2 F2 E2'.split();JAGD='D5 r A4 D5 F5 E5 D5 A4 Bb4 D5 F5 Bb5 A5 G5 F5 E5 D5 r A4 D5 F5 G5 A5 F5 G5 E5 C5 E5 D5 C#5 E5 A5'.split()
def noten():
    b=Band('spiel',N);seq,ch=b.seq,b.ch;mid=band.mid;n=lambda i,f,d,p,v=90:b.n(i,f,d,p if isinstance(p,str) else int(round(p)),v)
    def bar(a,e,q=5.,v=1.,ins='vib',i0=0,tr=0,bass='bas',besen=1,ak='gt'):
        """q: pictures per eighth. the second one of two comes a bit late"""
        for j in range(int(round((e-a)/q))):
            f=a+j*q+(q*.28 if j%2 else 0);p=T1[(j+i0)%64];h=TO[AK[((j+i0)//8)%8]]
            if p!='r': n(ins,f,q*1.3,mid(p)+tr,(84 if j%2==0 else 66)*v)
            if j%2==0 and bass: n(bass,f,q*1.8,mid(h[(j//2)%2])+tr+(0,0,3,5)[(j//2)%4]*(j%8>=4)*0,86*v)
            if j%4==2 and ak: [n(ak,f,q*1.1,mid(k)+tr,40*v) for k in h[2].split()]
            if besen: n('jr',f,2,0,(34 if j%2==0 else 22)*v);j%4==2 and n('js',f,2,0,26*v)
    def jagd(a,e,q=3.,v=1.,i0=0,tr=0,mel='lead',hart=1):
        for j in range(int(round((e-a)/q))):
            f=a+j*q;n('bs',f,q*.9,mid(RIFF[(j+i0)%16])+tr,100*v)
            if hart and j%8 in(0,3,6): r=mid(RIFF[(j+i0)%16])+tr+12;[n(g,f,q*1.7,k,92*v) for g,k in(('dist',r),('dist',r+7),('dis2',r))]
            if mel and JAGD[(j+i0)%32]!='r': n(mel,f,q*.95,mid(JAGD[(j+i0)%32])+tr,72*v);j%4==0 and n('orgel',f,q*3.6,mid(JAGD[(j+i0)%32])+tr-12,44*v)
            j%8 in(0,5) and n('jk',f,2,0,104*v);j%8==4 and n('js',f,2,0,104*v);n('jh',f,1.5,0,(50 if j%2==0 else 32)*v)
            if j%64==0: n('jc',f,20,0,86*v)
            if j%32 in(29,30,31): n('js',f,2,0,(60+14*(j%32-29))*v)
    def zittern(i,a,e,p='D4',v=30,v2=60,s=1.5): m=mid(p);L=int((e-a)/s);[n(i,a+j*s,s*1.1,m+(j%2),v+(v2-v)*j/max(1,L)) for j in range(L)]
    def roll(a,e,v=30,v2=100,s=1.2,i='tim',p='D2'): L=int((e-a)/s);[n(i,a+j*s,s*1.4,p,v+(v2-v)*j/max(1,L)) for j in range(L)]
    # a quiet evening
    bar(0,106,5.,.72,i0=0);bar(48,106,5.,.10,ins='cl',i0=9);roll(110,121,30,80,1.1,'js',0);n('tri',122,6,0,50);[n('wt',134+i*7,9 if i<2 else 16,p,74) for i,p in enumerate(('Bb4','A4','Ab4'))];n('bas',148,10,'F2',70)
    [n('pz',f,4,p,64) for f,p in((190,'C4'),(198,'D4'),(206,'E4'),(218,'F4'))];n('wb',218,2,0,60)
    [n('xy',234+i*2.2,2,mid('A5')-(i%7)*2+(i//7),44) for i in range(14)];[n('cl',234+i*8,6,p,54) for i,p in enumerate(('C5','A4','F4','D4'))];[n('fag',f,6,p,80) for f,p in((268,'E2'),(276,'Eb2'))];ch('dist',288,6,'D3 Ab3',88);roll(288,303,50,96)
    roll(306,325,20,60,1.4,'js',0);n('tri',326,6,0,40);[n('pz',f,4,p,72) for f,p in((333,'F4'),(344,'A4'))];[n('vib',f,6,p,60) for f,p in((333,'C5'),(344,'F5'))];ch('fag',356,8,'D2 Ab2',84);n('gl',356,8,'Ab5',50);zittern('st',356,366,'Ab4',24,60)
    [n('lead',366+i,1.4,mid('F5')-i*1.7,60) for i in range(18)];[n('harf',366+i*1.5,3,mid('A5')-i*3,56) for i in range(12)];n('tuba',385,10,'F1',84);n('jc',385,14,0,60)
    # one face after the other
    ch('vib',396,8,'F4 A4 C5 E5',54);n('bas',396,8,'F2',60);n('clv',410,1,0,40);n('clv',416,1,0,40);ch('dist',422,8,'C3 Gb3 C4',112);ch('tp',422,7,'Eb4 A4 D5',84);n('jc',422,20,0,100);n('jk',422,3,0,110)
    [n('xy',424+i*2.5,2,mid('C6')-(i*5)%12,34) for i in range(16)];[n('vn',446+i*6,8,p,64) for i,p in enumerate(('A5','G5','F5','E5'))];ch('st',446,24,'D4 F4',40);[n('tuba',464+i*3,3,mid('D2')+i,60+4*i) for i in range(4)];roll(470,491,40,110);zittern('tb',470,490,'D3',40,90,2.);ch('dist',492,9,'D2 A2 D3',118);n('jk',492,3,0,122);n('js',492,3,0,110)
    # nobody's looking
    n('mute',518,3,'F#3',60);n('mute',528,3,'B2',56);[(n('pz',546+i*7,3,p,60),n('fag',546+i*7,4,q,52)) for i,(p,q) in enumerate((('D4','D2'),('F4','A1'),('E4','D2'),('Ab4','A1'),('G4','D2'),('Bb4','A1'),('A4','E2')))];n('tri',588,8,0,50);ch('cel',588,8,'A5 E6',44);[n('pz',592+i*2,2,mid('A4')-i*2,50) for i in range(6)]
    [n('whi',616+f,d,p,60) for f,d,p in((0,4,'F5'),(5,4,'A5'),(10,4,'C6'),(15,4,'D6'),(20,4,'C6'),(25,9,'A5'),(36,4,'G5'),(41,9,'A5'))];[n('bas',616+i*10,8,p,50) for i,p in enumerate(('F2','C2','F2','D2','A1'))];n('mute',664,4,'F#3',74);n('whi',666,3,'C6',30)
    n('fag',682,14,'D2',50);n('clv',692,1,0,34);ch('mute',704,4,'C3 F#3',70);n('mute',714,4,'B2',60);zittern('st',714,731,'C#4',18,50,1.8);roll(730,752,30,118);ch('dist',732,8,'D3 Ab3 D4',84);zittern('tb',732,752,'D3',50,100,2.)
    # pull
    n('jc',754,16,0,96)
    for f0,tr in((754,0),(774,2),(794,-1),(814,3)):
        for k in range(6): ch('dist',f0+k*3.2,2.6,('D3 A3' if k%2==0 else 'D3 Ab3') if tr==0 else {2:'E3 B3',-1:'C#3 G#3',3:'F3 C4'}[tr],96+2*k);n('jk' if k%2==0 else 'js',f0+k*3.2,2,0,96)
    zittern('st',830,862,'A5',30,86,1.4);[n('cel',830+i*2,3,mid('D5')+(0,4,7,11,14,18,21)[i%7],50+i) for i in range(16)];ch('kir',830,32,'D3 A3 F#4 C5',50);[n('harf',862+i,3,mid('A6')-i*2.4,70) for i in range(19)];[n('lead',862+i,1.4,mid('A5')-i*2,54) for i in range(18)];n('jc',881,24,0,90);n('tuba',881,12,'D1',92);n('gong',881,30,0,50)
    # there they are
    [n('cel',f,6,p,48) for f,p in((920,'D5'),(926,'Ab5'))];[n('pz',f,3,p,58) for f,p in((932,'D4'),(935,'A4'))];ch('tuba',939,8,'D2 A2',90);[(n('fag',952+i*5,4,p,72),n('cel',952+i*5,4,q,44)) for i,(p,q) in enumerate((('D3','D5'),('F3','F5'),('A3','A5'),('Bb3','Bb5'),('A3','A5'),('F3','F5')))]
    [n('lead',986+i,1.4,mid('A5')-i*3,50) for i in range(7)];n('tuba',993,8,'D1',96);n('jk',993,3,0,110);[n('lead',1001+i,1.4,mid('F5')-i*3,50) for i in range(7)];n('tuba',1008,8,'F1',90);n('jk',1008,3,0,100);[n('wt',1014+i*8,9,p,62) for i,p in enumerate(('D4','C#4','C4'))];ch('mute',1038,5,'F#3 C4 Eb4',90)
    ch('kir',1050,56,'D2 A2 D3',66);[n('tb',1052+i*7,6,p,84) for i,p in enumerate(('D3','F3','A3','Bb3','A3','F3','D3'))];[n('tim',1052+i*14,6,'D2',74) for i in range(4)];zittern('st',1060,1106,'D5',20,60,1.6)
    roll(1108,1127,30,122);zittern('st',1108,1127,'A5',30,100,1.2);ch('dist',1128,14,'D2 A2 D3',122);n('jk',1128,4,0,126);n('jc',1128,30,0,112);n('gong',1128,40,0,80);[n('xy',1150+i*3,2,mid('D6')-i*2,34) for i in range(6)]
    [n('fag',1180+i*4,5,mid('D2')+i,56+3*i) for i in range(12)];zittern('sl',1180,1218,'D4',16,56,2.);n('clv',1214,1,0,40);ch('dist',1220,9,'C3 Gb3 C4',118);ch('tp',1220,8,'Eb4 A4 D5',90);n('jc',1220,20,0,104);[n('js',1232+i*1.5,1.6,0,40+4.6*i) for i in range(16)];[n('xy',1232+i*1.5,1.4,mid('D5')+i,54) for i in range(16)];ch('dist',1256,8,'A2 E3 A3',116);n('jc',1256,12,0,110)
    # run
    jagd(1268,1340,3.,1.,0);[n('lead',1342+i,1.4,mid('D5')+abs(5-i)*-2+12,60) for i in range(10)];roll(1341,1351,60,110,1.1,'js',0);jagd(1352,1480,3.,1.05,0,2);[n('lead',1452+i*1.5,1.6,mid('E5')+i,60) for i in range(18)];n('jk',1481,3,0,120)
    # up
    jagd(1486,1530,3.,.9,0,4,'lead');ch('dist',1530,8,'E3 Bb3 E4',116);n('jc',1530,16,0,104);[(n('mute',1540+i*4,3,mid('E3')+i,80),n('js',1540+i*4,2,0,50+7*i)) for i in range(7)];ch('dist',1568,9,'B2 F#3 B3',116);n('jc',1568,20,0,104)
    zittern('st',1580,1636,'E4',30,64,1.5);[n('tim',1582+i*12,5,'E2',70) for i in range(5)];zittern('sl',1580,1636,'B3',26,50,2.)
    ch('kir',1642,32,'C3 G3 E4 G4 C5',64);[n('harf',1648+i*1.6,8,p,64) for i,p in enumerate(('C4','E4','G4','C5','E5','G5','C6','E6'))];[n('gl',1650+i*4,6,p,50) for i,p in enumerate(('C6','G6','E6','C7'))]
    [n('vn',1676+f,d,p,70) for f,d,p in((0,12,'A4'),(12,6,'C5'),(18,14,'F5'),(32,9,'E5'))];ch('st',1676,36,'F3 A3 C4',44);[n('vn',1716+f,d,p,66) for f,d,p in((0,10,'D5'),(10,14,'C5'))];ch('st',1716,24,'Bb3 D4',44);roll(1742,1767,30,116);zittern('tb',1742,1766,'F3',40,100,2.);[n('tp',1742+i*4,4,p,80) for i,p in enumerate(('F4','A4','C5'))]
    ch('tp',1768,8,'F4 A4 C5 F5',104);n('jc',1768,16,0,104);n('jk',1768,3,0,110);ch('dist',1784,5,'C3 F#3',108);n('mute',1790,4,'F#3',60);[n('st',1792+f,d,p,64) for f,d,p in((0,6,'F5'),(6,6,'A5'),(12,12,'C6'))];ch('st',1792,24,'F3 A3 C4',50);ch('harf',1792,12,'F4 A4 C5',50)
    # after you
    bar(1816,1842,4.,.7,'cemb',0,0,'bas',0,None);[n('cemb',f,4,p,74) for f,p in((1846,'C5'),(1849,'D5'),(1852,'E5'),(1862,'G4'),(1865,'A4'),(1868,'Bb4'),(1878,'C5'),(1881,'D5'),(1884,'E5'))];[ch('cemb',f,5,p,60) for f,p in((1853,'C4 G4'),(1869,'F3 C4'),(1885,'C4 G4'))]
    [n('js',1890+i*1.4,1.5,0,60+8*i) for i in range(6)];n('wt',1898,8,'F#4',84);n('wt',1907,12,'F4',80);[n('fag',1904+i*3,3,p,66) for i,p in enumerate(('D2','Eb2','E2','F2'))];ch('dist',1916,6,'C3 F#3 C4',112);n('jk',1916,3,0,116);n('pic',1922,3,'C7',60);n('jc',1922,14,0,80)
    [(n('fag',1938+i*4,4,p,72),n('cel',1938+i*4,4,q,42)) for i,(p,q) in enumerate((('D3','D5'),('F3','F5'),('A3','A5'),('Bb3','Bb5')))];ch('mute',1954,4,'F#3 C4 Eb4',92);zittern('st',1954,1978,'A5',30,86,1.4);[n('cel',1954+i*1.5,3,mid('D5')+(0,4,7,11,14,18,21)[i%7],52) for i in range(16)];[n('harf',1978+i,3,mid('F4')+i*2,66) for i in range(14)];n('jc',1978,20,0,88)
    # nobody's seen that
    n('tuba',2000,8,'F1',84);n('jk',2000,3,0,100);bar(2006,2046,5.,.78,'vib',8);n('st',2006,40,'A4',34);n('st',2006,40,'C5',34);n('mute',2046,3,'F#3',70);n('clv',2054,1,0,34);n('mute',2060,3,'B2',60);[n('whi',2064+f,d,p,46) for f,d,p in((0,4,'F5'),(5,4,'A5'),(10,8,'C6'))];[n('pz',2084+i*6,3,p,50) for i,p in enumerate(('D4','Eb4','D4'))];roll(2100,2111,30,80);ch('dist',2112,8,'F2 C3 F3',110);n('jk',2112,3,0,116);n('jc',2112,14,0,80)
    bar(2128,2164,5.,.6,'vib',24);n('mute',2166,3,'F#3',80);n('mute',2172,3,'F#3',60);[n('pz',2182+i*5,3,p,54) for i,p in enumerate(('F4','G4','A4','C5','D5'))];n('tri',2198,6,0,44);bar(2208,2230,4.,.8,'vib',0);[n('harf',2230+i,5,mid('C5')+i*2,60) for i in range(12)];ch('dist',2240,6,'C3 Gb3 C4',108);n('jc',2240,14,0,90);[n('harf',2244+i,3,mid('C6')-i*3,62) for i in range(9)]
    n('wb',2258,2,0,70);n('pic',2264,4,'F6',44);[ch(i,2276,14,k,v) for i,k,v in(('vib','F4 A4 C5 E5 G5',74),('gt','F3 C4 E4',60))];n('bas',2276,14,'F2',90);n('jr',2276,10,0,50);b.save()
if __name__=='__main__': noten()
