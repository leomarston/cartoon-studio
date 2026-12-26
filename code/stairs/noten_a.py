"""noten_a.py: the score for "The light on the stairs", 1740 pictures at 24. A -> B.
Needs code/pen/band.py (it says there where the instruments come from). SF2=/path/GeneralUser-GS.sf2 python3 noten_a.py -> stairs_music.wav
Her tune is eight notes. Everything else is made of it: the clock is its first two, the chase is it twice as fast and upside down, the waltz is it in three."""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=1740
HER='D5 r F#5 A5 r B5 A5 F#5 G5 r E5 C#5 r D5 r r'          # jaunty, whistled
def noten(name='stairs'):
    b=Band(name,N);n,seq,ch=b.n,b.seq,b.ch
    def her(i,f,s,v,e=9999,k=1.):
        for j,p in enumerate(HER.split()*4):
            if p!='r' and f+j*s<e: n(i,f+j*s,min(s*k,e-f-j*s),p,v+(6 if j%8==0 else 0))
    def clock(a,e,s,v=34):
        for j in range(int((e-a)//s)): n('wb',a+j*s,1.5,j%2,v)
    def bass(a,e,s,v,P):
        for j in range(int((e-a)//s)+1):
            if a+j*s<e: n('ub',a+j*s,s*.85,P[j%len(P)],v)
    # rain, the house leans over
    ch('sl',0,64,'D2 A2 F3',40);seq('vib',12,16,'D4 F4 C#4 A3',34,30.);n('tim',6,20,'D2',40);seq('bcl' if 0 else 'bn',60,14,'D3 C#3 C3 B2',46,13.);n('vib',122,30,'A5',30);ch('tr',124,48,'D5 D#5',16)
    # light on: she whistles
    S=7.;n('pz',177,4,'D4',64);n('tri',177,10,0,40);clock(180,374,S*2);bass(178,374,S*2,60,['D2','A2','B2','A2','G2','E2','A2','D2'])
    her('oca',178,S,60,375,.92);[ch('gt',178+S*(2+4*i),5,'F#3 A3 D4' if i%4<2 else 'G3 B3 E4' if i%4==2 else 'G3 A3 C#4',40) for i in range(7)]
    # off, in the middle of a note. one low note for every eye
    for f,p in((420,'D3'),(430,'C#3'),(436,'C3'),(442,'B2')): n('pz',f,8,p,66);n('cb',f,20,p.replace('3','2').replace('B2','B1'),50)
    ch('tr',500,68,'B2 C3',30);ch('tr',536,34,'F#3 G3',36);n('scr',548,22,0,40)
    # on. one bright chord. a silence that's too long
    ch('st',571,7,'D4 F#4 A4 D5',86);n('gl',571,14,'D6',50);n('pz',616,4,'F#4',30)
    # she understands
    clock(672,698,4.,46);seq('cb',674,6,'D2 D2 D2 D2',44,4.);seq('xy',693,1.,'A5 F#5 D5 A4 F#4',58,1.)
    # the chase: only in the dark. it stops dead when there is light and goes on where it was
    L='D3 D3 F3 D3 G#3 D3 A3 G3 D3 D3 F3 D3 C4 B3 A#3 A3'.split();T='D5 F5 A5 G#5 D5 F5 D6 C6 B5 A#5 A5 F5 E5 D#5 D5 C#5'.split();pos=[0]
    def chase(a,e,v,up=0,s=3.):
        j=0
        while a+j*s<e-1:
            f=a+j*s;q=pos[0];n('st',f,s*.7,L[q%16],72*v);q%2==0 and n('ub',f,s*1.5,L[(q//2)%16][:-1]+'2',84*v);n('jh',f,1.2,q%3,34*v);q%4==2 and n('js',f,2,1,58*v);q%8==0 and n('jk',f,3,0,72*v)
            q%2==0 and n('sax' if up==0 else 'tp',f,s*1.6,T[(q//2)%16],(66+up)*v);j+=1;pos[0]+=1
    chase(698,715,.85);n('bs' if 0 else 'tim',716,10,'D2',80);chase(717,754,1.);chase(782,816,1.06,6)
    for f in(754,816): ch('pz',f,4,'D4 F#4 A4',70);n('gl',f,8,'D6',36)                   # light: nothing but this. then things fall
    seq('xy',826,2.,'B5 A5 G5 F#5 E5 D5 C#5 B4 A4 G4 F#4 E4 D4',62,2.);seq('bn',828,4.,'A3 F#3 D3 B2 G2 E2 D2',62,3.6);seq('tu',830,8.,'D3 A2 F#2 D2',60,5.);n('tbf',852,14,'D3',70);n('tu',862,8,'D2',76)
    # pleased with herself
    her('cl',866,3.,58,889,.9);ch('gt',874,5,'D3 F#3 A3',44);ch('gt',880,5,'E3 G3 B3',44)
    # dark. dry clicks are yours. under them one note that rises
    n('cb',890,40,'D2',54);ch('tr',898,32,'G#3 A3',28);n('wb',920,1.5,2,40)
    # round the well, up to 1056. every 24 pictures a step higher
    H=['D','D#','E','F'];pos[0]=0
    for i in range(4): chase(972+i*21,972+(i+1)*21,1.+.05*i,10);ch('hn',972+i*21,20,H[i]+'3 '+('G#3','A3','A#3','B3')[i],58+6*i);n('tim',972+i*21,8,H[i]+'2',76+5*i)
    seq('st',1040,1.,'D4 D#4 E4 F4 F#4 G4 G#4 A4 A#4 B4 C5 C#5 D5 D#5 E5 F5',72,1.);n('scr',1036,20,0,60);ch('bs',1056,7,'D3 G#3 D4 F4',104);n('tim',1056,14,'D2',100)
    # what she sees
    ch('tr',1106,16,'D4 D#4',30);ch('bs',1122,26,'D3 G#3 C#4 F4 A4',98);ch('st',1122,34,'D2 A2 F4 C#5',92);n('gong',1122,40,0,60);n('tim',1122,24,'D2',96);ch('tr',1150,48,'G#4 A4 D5',52);n('scr',1180,20,0,54)
    # 1200: nothing at all. he pays
    n('cb',1214,10,'D2',34);n('pz',1262,4,'A3',34)
    for f,p in((1314,'D6'),(1320,'F#6'),(1326,'A6'),(1335,'D7')): n('cel',f,12,p,58)
    # the coat takes off its hat. her tune, but it's theirs: bassoon, tuba, somebody on a cuica
    s=6.;her('bn',1348,s,60,1400,.8);bass(1348,1398,s*2,50,['D2','A2']);[n('cui',1351+i*s*4,2,i%3,36) for i in range(2)];ch('gt',1348+s*2,4,'F#3 A3',36);ch('gt',1348+s*6,4,'G3 B3',36)
    # dinner in the dark: a waltz
    W='D5 F#5 A5 B5 A5 F#5 G5 E5 C#5 D5 r A4 D5 F#5 A5 D6 C#6 B5 A5 F#5 E5 D5 r r'.split();CH=(('D2','F#3 A3 D4'),('D2','F#3 A3 B3'),('E2','G3 B3 E4'),('A2','G3 C#4 E4'))
    def waltz(a,e,q0=0,v=1.):
        q=7.;i=q0
        while a+(i-q0)*q<e-2:
            f=a+(i-q0)*q;c=CH[(i//3)%4];i%3==0 and (n('ub',f,q*1.6,c[0],62*v),n('tu',f,q,c[0],36*v));i%3 and ch('ac',f,q*.6,c[1],38*v)
            p=W[i%24];p!='r' and (n('vn',f,min(q*.95,e-f),p,60*v),n('oca',f,min(q*.9,e-f),p,34*v));i%6==3 and n('tri',f,5,0,26*v);i+=1
        return i
    q=waltz(1402,1542)                                                                  # cut off by the light
    clock(1560,1644,8.,30)
    q=waltz(1646,1722,q);ch('sl',1722,18,'D3 A3 F#4 D5',46);n('cel',1724,14,'D6',50);n('pz',1732,6,'D3',52);b.save()
if __name__=='__main__': noten()
