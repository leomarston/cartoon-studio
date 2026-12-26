"""noten.py: the score for "Long shadows", 1904 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 noten.py -> long_music.wav
A signature tune in D minor (trumpet, strings that never stop). His shadow has two notes on a bass clarinet, a half step apart. The toad has a tuba and kettledrums.
Every time it has eaten a shadow the tune gets a new instrument. When the sun is gone there's one cello. When it stands on the wall, the tune comes back, for the first time in major"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=1904;S=2.6
LIED='D4 r r D4 F4 r G4 r A4 r r r C5 r A4 G4 | A4 r r G4 F4 r D4 r E4 r F4 r D4 r r r'.replace('| ','').split()
OST='D3 D3 A3 D3 F3 D3 A3 D3 C3 C3 G3 C3 E3 C3 G3 C3'.split();OST2='A#2 A#2 F3 A#2 D3 A#2 F3 A#2 A2 A2 E3 A2 C#3 A2 E3 A2'.split()
def noten():
    b=Band('long',N);n,seq,ch=b.n,b.seq,b.ch
    def treib(a,e,s=S,v=1.,q0=0,tr=True,o=0,schwer=False):          # what drives it
        j=0
        while a+j*s<e-.5:
            f=a+j*s;q=q0+j;L=(OST if (q//16)%2==0 else OST2);p=L[q%16];p=p[:-1]+str(int(p[-1])+o);n('st',f,s*.8,p,(70 if q%4==0 else 54)*v);q%2==0 and n('ub',f,s*1.6,p[:-1]+str(max(1,int(p[-1])-1)),84*v)
            if tr:
                n('jh',f,1,0,(38 if q%2==0 else 24)*v)
                if schwer: q%16 in(0,6,10) and n('bd',f,3,0,100*v);q%16==8 and (n('js',f,3,0,96*v),n('clp',f,2,0,70*v))
                else: q%8 in(0,3) and n('jk',f,2,0,88*v);q%8==4 and n('js',f,2,0,84*v);q%16==14 and n('js',f,1,0,44*v)
            j+=1
        return q0+j
    def lied(i,a,e,s=S,v=80,o=0,dur=False,von=0,k=.95):
        for j,p in enumerate((LIED*3)[von:]):
            f=a+j*s
            if f>=e-.5: break
            if p!='r':
                if dur: p=p.replace('F4','F#4').replace('C5','C#5')
                m=1
                while von+j+m<len(LIED)*3 and (LIED*3)[von+j+m]=='r' and m<4: m+=1
                n(i,f,min(s*m*k,e-f),p[:-1]+str(int(p[-1])+o),v+(8 if j%8==0 else 0))
    def er(f,s=5.,v=60,o=0): n('cl',f,s*1.4,'D3',v);n('bn',f,s*1.4,'D%d'%(2+o),v);n('cl',f+s*1.6,s*2,'D#3',v);n('bn',f+s*1.6,s*2,'D#%d'%(2+o),v)     # his shadow
    def kr(f,v=90,l=9): n('tu',f,l,'D2',v);n('tbf',f,l,'G#2',v-10);n('cb',f,l,'D2',v);n('tim',f,l,'D2',v+8);n('bd',f,4,0,v)                   # the toad
    def schlag(f,ps='D3 A3 D4 F4',v=100,l=6): ch('bs',f,l,ps,v);ch('st',f,l,ps,v-10);n('jc',f,20,0,v-16);n('jk',f,3,0,v+6);n('tim',f,8,'D2',v)
    def wandel(a,h,v=1.):                                         # it climbs up on him
        for j in range(int((h-a)/1.5)): n('st',a+j*1.5,1.5,('D3','F3','A3','C4','D4','F4','A4','C5','D5','F5','A5','C6','D6','F6','A6','C7')[min(15,j)],(44+3*j)*v)
        n('scr',h-14,14,0,58);n('sn',h-10,10,0,50);schlag(h,'D3 A3 D4 A4',112,10);n('gong',h,40,0,60)
    # rabbits on the wall
    for j in range(7): f=j*5.2;n('pz',f,3,('D4','F4','A4','F4','G4','E4','C#4')[j%7],50);j%2==0 and n('ub',f,5,('D2','A2')[(j//2)%2],52);n('shk',f+2.6,1,0,24)
    er(18,3.4,48);n('pz',36,4,'C#4',56);n('bn',42,3,'A2',60);n('bn',46,3,'A2',62);n('xy',53,2,'D6',70);n('mt',54,4,'G#4',66);seq('cl',59,2.4,'D4 E4 F4 A4 D5',58,3.);er(74,3.2,52)
    n('gt',90,8,'D3',46);kr(100,50,8);kr(112,72,10);ch('tr',114,10,'D4 G#4',36)
    # the lamps go on. for now
    for f,p in((125,'A5'),(130,'C6'),(135,'D6'),(140,'F6')): n('cel',f,12,p,58);n('vib',f,14,p[:-1]+'4',36)
    n('scr',142,6,0,50);schlag(148,'G#2 D3 G#3 B3',86,6);seq('st',149,1.2,'G#4 G4 F#4 F4 E4 D#4',50)
    n('tu',164,6,'D2',84);n('tbf',164,6,'D3',70);[n('bn',167+i*3.6,3,('D2','G#2')[i%2],64) for i in range(3)];n('tu',176,10,'G#1',84);ch('tr',181,30,'D3 G#3 B3',48);n('tim',181,28,'D2',44);n('hn',196,14,'G#3',66);n('pz',198,4,'D3',50)
    seq('cb',214,2.6,'D2 D2 D2',60,8.);n('scr',222,14,0,54);kr(236,118,12);schlag(236,'D2 A2 D3 G#3',104,8);n('gong',236,40,0,70);n('sl',250,8,'D3',44)
    # and he
    q=treib(261,271,S,.8);n('js',271,4,0,60);ch('mt',272,6,'D4 G#4 C5',64);ch('tr',276,10,'D4 G#4',36);er(287,3.6,70);er(299,3.,70)
    for j in range(4): n('pz',314+j*5.2,3,('D5','C5','A4','G4')[j],44);n('mar',316.6+j*5.2,2,('A4','G4','F4','E4')[j],36)
    n('cui',322,4,2,38);seq('gt2',338,2.6,'D3 F3 G3 A3',66,6.);n('jh',350,2,0,44)
    n('cb',360,12,'D2',50);seq('cl',360,2.6,'D3 D#3 E3 F3',50,6.);n('sn',369,4,0,40);n('tbf',374,6,'D3',70);n('bs',380,4,'D3',88);n('cui',381,5,0,70);n('pz',384,3,'A4',50);n('pz',388,3,'D5',54);n('vib',395,8,'G#4',36)
    wandel(403,427);n('eg',429,16,'D3',80);n('eg',429,16,'A3',74)
    # small and big
    q=treib(445,485,S,.7,0,False);n('jk',451,3,0,80);n('jh',451,6,0,60);n('tu',464,8,'D2',66);n('tu',472,8,'G#1',66);[n('clp',465+i*4,1,0,44) for i in range(3)];n('sn',478,7,0,50)
    # the first fight: strings, drums, a saxophone
    schlag(492,'D3 G#3 D4 F4',96,5);q=treib(495,571,S,1.,0);lied('sax',498,571,S,86);lied('mt',513,571,S,60,0,False,4)
    for h in(525,539,551,563): ch('bs',h,3,'D3 A3 D4',84);n('jc',h,10,0,60)
    q=treib(575,607,S,1.05,q);seq('sax',578,1.3,'D4 E4 F4 G4 A4 A#4 C5 D5 E5 F5 G5 A5',76,2.);n('scr',595,12,0,50)
    for i,h in enumerate((613,619,625)): ch('bs',h,3,('D4 F4 A4','E4 G4 A#4','F4 A4 D5')[i],92);n('jc',h,8,0,66);seq('xy',h-1.5,.7,'D6 A5 F5',60)
    n('pz',633,4,'D4',44);n('wb',641,2,3,44);n('tu',647,12,'D2',56);seq('bn',647,2.6,'D2 E2 F2 G2 G#2 A2',60,6.);n('sn',651,14,0,40)
    schlag(667,'G#2 D3 G#3 D4',104,6);[n('st',670+i*1.6,1.6,p,64) for i,p in enumerate('D6 C6 A5 G#5 F5 D5 C5 A4 G#4 F4 D4 C4 A3 G#3 F3 D3'.split())];n('tbf',684,16,'D3',66);kr(703,112,10);n('jc',703,24,0,90)
    # but look at that
    n('cl',731,8,'D3',40);n('cl',740,10,'C#3',40);n('vib',746,16,'A4',36);er(748,3.,44)
    seq('hn',752,4.2,'D3 A3 D4 F4',62,6.);ch('sl',752,20,'D3 A3',44);seq('hn',769,3.6,'E4 C4 A3',60);seq('gt2',778,2.6,'D3 F3 G3 A3',70,6.)
    for j in range(16): n('cui',795+j*1.6,1.6,j%2,46);n('bn',795+j*1.6,1.6,('D3','D#3')[j%2],46+j)
    n('tbf',820,6,'D3',76);n('bs',821,4,'D3',80);n('pz',824,4,'D5',56)
    wandel(831,855);[(n('sn',f,2,0,84),ch('bs',f,3,p,96),n('xy',f,1,'D5',70)) for f,p in((859,'D3 A3'),(863,'F3 C4'),(867,'A3 E4'))];ch('bs',871,11,'D3 A3 D4 A4',104)
    # the second one: half as fast, twice as heavy. now with brass
    n('scr',884,18,0,56);seq('st',884,1.3,'D3 D#3 E3 F3 F#3 G3 G#3 A3 A#3 B3 C4 C#4 D4 D#4',54,3.);schlag(903,'D3 A3 D4 F4',114,9);n('gong',903,30,0,60)
    q=treib(932,998,S,1.05,0,True,0,True);lied('tb',932,998,S*1,96,-1);lied('hn',932,998,S,84);ch('bs',984,14,'D3 A3 D4 F#4',104);n('jc',984,20,0,86)
    # just then
    ch('sl',998,16,'D4 A4 D5',50);n('cel',1000,10,'A5',46);n('cel',1006,10,'F5',42);n('tri',1011,10,0,48)
    n('tr',1020,40,'D5',30);n('tr',1020,40,'D#5',30);[n('vib',1028+i*4,4,p,40) for i,p in enumerate(('D5','C#5','C5'))];n('pz',1041,4,'D4',46);n('pz',1047,4,'C#4',44);seq('tbf',1050,3.,'A3 G#3 G3',66);kr(1060,122,14);schlag(1060,'C#2 G2 C#3 G3',112,8);n('gong',1060,60,0,84)
    # nobody there any more
    n('vc',1092,16,'D3',50)
    for f,p in((1108,'F6'),(1115,'D6'),(1122,'C6'),(1129,'A5'),(1136,'F5')): n('cel',f,8,p,44);n('sn',f,1,0,24)
    [n('vc',1134+i*7.,8,p,52-3*i) for i,p in enumerate(('A3','G3','F3','D3'))]
    n('cb',1160,60,'D2',50);ch('tr',1170,18,'D3 G#3',34);n('tu',1164,10,'D2',56);n('tu',1174,14,'G#1',66);n('scr',1174,14,0,40);ch('st',1188,6,'C#4 G4 C5',74);n('jc',1188,10,0,50);er(1200,4.,72)
    n('bn',1224,4,'G#2',54);n('pz',1226,4,'D3',50);ch('tr',1236,20,'D4 F4 A4',34);er(1245,3.,66);[n('pz',1259+i*4,3,p,46+5*i) for i,p in enumerate(('A3','C4','D4'))];seq('gt2',1271,2.2,'D3 F#3 A3 D4 F#4',66,5.)
    # a rabbit. in major
    n('mar',1284,3,'D5',60);n('mar',1288,3,'F#5',62);n('cui',1292,4,3,50);seq('st',1298,1.4,'D3 E3 F#3 G3 A3 B3 C#4 D4 E4 F#4',62,3.);ch('sl',1310,14,'D3 A3 F#4',60);kr(1324,92,6);kr(1331,100,6);n('tp',1333,4,'D4',70);n('tu',1348,6,'G#1',60);n('cui',1349,6,1,60);n('sn',1354,6,0,56)
    q=treib(1360,1407,S,1.05,0);lied('tp',1360,1405,S,96,0,True);schlag(1372,'D3 F#3 A3 D4',86,3);n('jc',1386,12,0,70);n('sn',1398,8,0,70);schlag(1407,'D3 A3 D4 F#4 A4',122,14);n('gong',1407,40,0,80);seq('oca',1412,1.4,'D5 E5 F#5 A5 B5 D6 E6 F#6 A6',60,2.)
    n('mar',1441,3,'D5',56);n('sn',1443,3,0,50);ch('bs',1446,5,'D3 A3 D4',92);n('eg',1446,14,'D3',84);n('eg',1446,14,'A3',80);seq('bn',1451,3.,'D3 F3 D3',66)
    # a wolf: everybody
    q=treib(1463,1487,S,1.1,0,True,0,True);seq('tb',1463,2.6,'D3 E3 F#3 A3 B3 D4 E4 F#4',80,5.);n('scr',1470,17,0,60);schlag(1487,'D3 A3 D4 F#4 A4',124,10);n('gong',1487,40,0,84)
    q=treib(1498,1578,S,1.05,0,True,0,True);lied('tp',1498,1576,S,104,0,True);lied('hn',1498,1576,S,90,0,True);lied('tb',1498,1576,S,84,-1,True);lied('st',1498,1576,S,70,1,True)
    n('scr',1512,14,0,60);schlag(1526,'D3 A3 D4 F#4 A4',120,8);n('gong',1526,24,0,70);seq('oca',1516,1.2,'A5 B5 D6 E6 F#6 A6',56,2.)
    for i in range(11): n('gl',1552+i*2.6,8,('D6','F#6','A6','B6','C#7')[i%5],54)
    ch('sl',1578,20,'D3 A3 F#4',50);n('tim',1578,20,'D2',44);er(1594,4.,54)
    # one here, one there
    for i in range(8): n('xy',1620+i*2.2,1.5,('D5','A4','F5','C5','G4','D5','A5','E5')[i],56);n('sn',1620+i*2.2,1,0,34)
    for f,p in((1628,'D5'),(1634,'F#5'),(1640,'A5'),(1645,'B5'),(1650,'D6'),(1656,'E6'),(1661,'F#6'),(1670,'A6')): n('cel',f,20,p,64);n('vib',f,24,p[:-1]+'4',44)
    ch('sl',1650,44,'D3 A3 F#4',40);ch('hp',1670,20,'D3 A3 D4 F#4',46)
    # that's all it is
    s=5.2
    for j in range(14): f=1696+j*s;n('pz',f,4,('D3','A3','D4','A3','G3','B3','D4','B3')[j%8],40)
    for h in(1712,1736): n('cui',h,4,3,66);n('gl',h+1,10,'D6',54);n('tu',h,3,'D3',54)
    seq('cl',1740,3.4,'D4 F#4 A4 B4 A4',50,2.);n('xy',1758,2,'A5',54)
    # home. the tune with its hands in its pockets
    s=3.0
    for j in range(int(96/(s*2))):
        f=1772+j*s*2;n('ub',f,s*1.8,('D2','F#2','A2','B2','G2','A2','D2','A2')[j%8],66);j%2 and (ch('gt',f,3,('F#3 A3 D4','G3 B3 D4')[(j//4)%2],48),n('clp',f,1,0,34));n('jh',f+s,1,0,26)
    lied('cl',1772,1866,s,62,0,True);lied('whi',1796,1866,s,40,1,True,8)
    n('xy',1870,2,'D6',66);n('cui',1872,3,1,60);n('pz',1880,4,'D3',48);n('pz',1884,4,'D#3',50);n('cel',1892,8,'A5',36);b.save()
if __name__=='__main__': noten()
