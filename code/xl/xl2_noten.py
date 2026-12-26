"""xl2_noten.py: the score for "Deep dish", 1682 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 xl2_noten.py -> xl2_music.wav
A sea song in six for the two of them, and a lullaby that isn't one at first: it's what's humming under the water. At the end the music's on tiptoe too"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=1682;A1,A2,B1,B2,B3,C1,C2,C3,D1=0,172,296,468,674,806,974,1224,1438
LIED='D5 r E5 F5 r A5 G5 r F5 E5 r C5 D5 r F5 A5 r D6 C6 r A5 G5 r r F5 r G5 A5 r F5 G5 E5 C5 E5 r r D5 r F5 E5 r C#5 D5 r r r r r'.split()
HL=(('D2','A3 D4 F4'),('C2','G3 C4 E4'),('D2','A3 D4 F4'),('C2','G3 C4 E4'),('F2','A3 C4 F4'),('C2','G3 C4 E4'),('A1','A3 C#4 E4'),('D2','A3 D4 F4'))
WIEG='B4 r D5 G4 r r A4 r C5 F#4 r r G4 A4 B4 D5 r C5 B4 r A4 G4 r r'.split()
HW=(('G2','B3 D4'),('E2','B3 E4'),('A2','C4 E4'),('D2','A3 C4 F#4'),('G2','B3 D4'),('C3','C4 E4 G4'),('D2','A3 C4 F#4'),('G2','B3 D4'))
def noten():
    b=Band('xl2',N);n,seq,ch=b.n,b.seq,b.ch
    def sechs(a,e,s=2.5,v=1.,q0=0,lead='ac',o=0,lv=74,voll=1,trans=0):
        """six to the bar. voll: 0 only the squeeze box, 1 with drums and bass, 2 with everybody"""
        j=0
        while a+j*s<e-.5:
            f=a+j*s;q=q0+j;k=q%6;B_,K=HL[(q//6)%8]
            if k==0: n('ub',f,s*2.6,B_,96*v);voll and n('jk',f,3,0,92*v)
            if k==3: n('ub',f,s*2.6,B_[0]+('#' if '#' in B_ else '')+str(int(B_[-1])+1),78*v);voll and (n('js',f,3,0,74*v),n('clp',f,2,0,40*v))
            if k in(1,2,4,5): ch('stk' if voll<2 else 'eg',f,s*.8,K,40*v)
            voll and n('jh',f,1,0,(44 if k%3==0 else 28)*v)
            if voll>1 and k in(0,3): ch('bs',f,s*1.2,K,64*v)
            p=LIED[q%48]
            if lead and p!='r':
                m=1
                while (q+m)%48 and LIED[(q+m)%48]=='r' and m<4: m+=1
                n(lead,f,min(s*m*.94,e-f+2),p[:-1]+str(int(p[-1])+o),lv*v+(7 if k%3==0 else 0))
            j+=1
        return q0+j
    def wiege(i,a,e,s=7.,v=54,o=0,beg='hp',bv=32,q0=0,k=1.4):
        j=0
        while a+j*s<e-1:
            f=a+j*s;q=q0+j;p=WIEG[q%24]
            if p!='r': n(i,f,min(s*(k if WIEG[(q+1)%24]!='r' else k*1.8),e-f+6),p[:-1]+str(int(p[-1])+o),v+(5 if q%3==0 else 0))
            if beg:
                B_,K=HW[(q//3)%8]
                if q%3==0: n('vc',f,s*2.6,B_,bv+14)
                else: ch(beg,f,s*1.1,K,bv)
            j+=1
        return q0+j
    # the harbour
    n('sus',0,14,0,50);seq('st',2,1.2,'A3 C4 D4 E4 F4 G4 A4 C5 D5 E5',56,1.3,3);ch('bs',14,7,'D3 F3 A3 D4 F4',108);n('jc',14,16,0,86);n('tb',14,8,'D2',100);sechs(22,56,2.5,.92,0,'ac')
    n('pz',58,3,'D3',50);n('pz',62,3,'F3',48);n('pz',66,3,'A3',48);ch('tr',74,8,'E4 G4 A#4',40);n('vn',78,8,'D6',36);n('gl',84,14,'A6',62);n('tri',84,16,0,60);n('cel',84,10,'D7',44);seq('xy',93,.7,'D5 E5 F5 G5 A5 B5 C6 D6 E6 F6',62,1.)
    n('jc',97,14,0,64);n('wb',112,1,1,50);n('oca',114,6,'A5',40);seq('st',115,.9,'A5 F5 D5 A4',50,1.);n('pz',120,3,'D3',62);seq('cl',124,3.4,'D4 E4',46,3.);seq('gl',132,.8,'D5 F5 A5 C6 D6 F6 A6',44,2.);ch('bs',142,4,'D3 G#3 C4 F4',66);[n('xy',146+i*2.,1.6,('C#6','D6')[i%2],40) for i in range(12)];seq('bn',150,3.2,'D2 F2 A2 G#2',56,3.)
    # she knows
    seq('cl',A2+2,3.2,'D4 E4',46,3.);n('vib',A2+8,6,'A4',44);n('vib',A2+17,6,'C5',46);ch('gl',A2+24,8,'F5 A5 D6',52);seq('hp',A2+30,1.,'D4 F4 A4 C5 D5 F5 A5 C6',56,6.);ch('st',A2+34,16,'F4 A4 C5 F5',52);n('tri',A2+38,12,0,52);n('cel',A2+38,10,'F6',56)
    ch('bs',A2+52,5,'F3 A3 C4 F4',88);n('jc',A2+52,10,0,60);seq('tu',A2+58,5.,'F2 C2 F2 C2 F2 C2',62,4.);seq('hca',A2+60,5.,'A4 G4 F4 E4 F4',46,4.4);n('cui',A2+72,2,3,30)
    [n('st',A2+92+i*1.6,1.6,('A3','A#3')[i%2],40+2*i) for i in range(5)];ch('bs',A2+100,4,'D3 A3 D4',92);n('js',A2+100,3,0,90);seq('sl',A2+104,1.3,'D5 C#5 C5 B4 A#4 A4 G#4 G4 F#4 F4',56,2.);n('tim',A2+110,12,'A2',50);n('jc',A2+117,26,0,96);ch('bs',A2+117,8,'D3 F3 A3 D4',104);n('bd',A2+117,5,0,110)
    # at sea
    n('oca',B1+13,5,'D5',42);n('oca',B1+21,6,'A5',46);q=sechs(B1+28,B1+50,2.5,.9,0,'ac',0,72);q=sechs(B1+50,B1+62,2.5,.66,q,'ac',0,56,0);n('bn',B1+66,3,'D3',44);n('wb',B1+66,1,0,40);seq('pz',B1+72,4.,'F3 D3',44,3.);[n('vn',B1+82,14,'A5',30)];seq('cl',B1+82,1.6,'D4 E4 F4 G4 A4 B4 C5',36,1.8,2);n('xy',B1+96,2,'D7',60);seq('st',B1+98,.9,'D5 F5 A5 D6',56,1.)
    [ch('bs',B1+f,3,p,58+6*i) for i,(f,p) in enumerate(((108,'D3 A3'),(112,'D3 G#3'),(116,'D3 G3 C#4')))];n('cui',B1+122,2,2,40);n('pz',B1+128,3,'D2',52);[n('st',B1+136+i*2.,2.,('D4','D#4','E4','D#4')[i%4],34+2.4*i) for i in range(18)];ch('tr',B1+136,34,'D3 G#3 C4',40);[n('tim',B1+148+i*3,3,'D2',34+5*i) for i in range(8)]
    # they're hungry too
    n('jc',B2,16,0,90);q=sechs(B2,B2+62,2.,1.08,0,'ac',0,86,2);sechs(B2,B2+62,2.,.72,0,'tp',-1,78,0);n('jc',B2+62,16,0,86);[(ch('bs',B2+62+i*6,4,p,86),n('jk',B2+62+i*6,3,0,96),n('js',B2+65+i*6,3,0,84),n('tb',B2+62+i*6,5,p.split()[0][:-1]+'2',90)) for i,p in enumerate(('D3 F3 A3','D3 G3 A#3','E3 G3 A#3','F3 A3 C4','G3 A#3 D4','A3 C#4 E4','A3 C#4 G4'))];[n('st',B2+62+i*1.,1.,('D5','E5','F5','E5','G5','F5')[i%6],54+.6*i) for i in range(42)]
    n('gong',B2+104,30,0,70);ch('sl',B2+104,50,'A#3 D4 F4 A4',52);ch('ch',B2+104,50,'D4 F4 A#4',40);seq('hp',B2+105,2.,'A#4 D5 F5 A5 A#5 D6',56,9.);[(n('xy',B2+104+f,2,p,70),n('pz',B2+104+f,3,p[:-1]+'4',66)) for f,p in zip((12,18,23,28,32,36,39),'D6 C6 A5 G5 F5 E5 D5'.split())];[n('sus',B2+142,10,0,50)];seq('st',B2+144,1.2,'A4 B4 C#5 D5 E5 F5 G5',60,1.3,3);ch('bs',B2+156,9,'F3 A3 D4 F4 A4',112);n('jc',B2+156,16,0,88);n('jk',B2+156,3,0,108)
    seq('tu',B2+174,5.5,'D2 r A1 r D2',44,4.);n('hca',B2+176,12,'F4',34);n('bn',B2+200,5,'D2',50)
    # what's left
    seq('hca',B3+2,7.2,'D4 r F4 E4 r C4 D4',44,7.);ch('sl',B3,52,'D3 A3 F4',30);n('pz',B3+20,3,'A3',42);n('pz',B3+26,3,'A#3',44);n('pz',B3+31,3,'B3',46);n('slp',B3+37,2,0,64);n('xy',B3+37,2,'A5',56);seq('cl',B3+44,3.6,'F4 D4',42,3.4)
    ch('sl',B3+62,40,'D3 A3 E4',34);seq('cel',B3+64,4.5,'A5 E5 D5 A4',36,8.);wiege('tu',B3+88,C1-2,5.4,56,-3,None,0,0,1.6);n('cb',B3+84,46,'G1',58);n('gong',B3+90,40,0,50);ch('ch',B3+100,32,'G3 A#3 D4',40);n('hn',B3+114,18,'G2',66);n('tub',B3+114,20,'G3',56)
    # she's rather big
    for i in range(6): f=C1+8+i*8;ch('bs',f,4,('G2 D3 G3','G2 C#3 G3','A2 E3 A3','A2 D#3 A3','B2 F#3 B3','C3 F#3 C4')[i],70+7*i);n('tim',f,6,('G2','G2','A2','A2','B2','C3')[i],74+6*i);n('st',f,7,('G5','G#5','A5','A#5','B5','C6')[i],50+4*i)
    [n('st',C1+56+i*1.6,1.6,('C5','C#5')[i%2],44+i) for i in range(5)];n('bn',C1+66,4,'G2',48);[n('xy',C1+66+i*2,1.4,('G5','G#5')[i%2],34) for i in range(10)];n('cui',C1+81,2,3,36);wiege('hn',C1+92,C1+130,6.4,70,-2,None,0,0,1.5);n('cb',C1+92,40,'G1',70);n('tb',C1+92,36,'G1',62);ch('ch',C1+96,34,'G3 B3 D4',44);[n('tim',C1+94+i*2,2,'G2',40+2*i) for i in range(16)];ch('bs',C1+128,5,'G2 D3 B3',74);seq('bn',C1+136,3.6,'G2 F#2',46,3.4);[n('clv',C1+146+i*7,1,0,66) for i in range(3)];[n('pz',C1+146+i*7,3,'D2',58) for i in range(3)]
    # that's all there is
    n('pz',C2+6,3,'D4',48);n('gl',C2+10,8,'G6',40);seq('cl',C2+20,4.,'D4 C#4',42,3.6);n('cb',C2+34,26,'E1',46);n('bn',C2+44,10,'E2',46);n('vn',C2+40,20,'B5',26);ch('tr',C2+48,12,'E3 A#3',34);seq('cl',C2+63,1.8,'G4 A4 A#4 B4',50,1.6);n('pz',C2+67,3,'E3',56);n('bn',C2+75,7,'C2',56);n('cui',C2+84,2,2,34)
    [n('tim',C2+96+i*2,2,'D2',26+3.0*i) for i in range(17)];[n('cb',C2+94+i*2,2,('D1','D#1')[i%2],30+2.2*i) for i in range(18)];ch('bs',C2+108,4,'G#3 D4 F4',62);ch('tr',C2+108,20,'G#3 D4 F4 B4',50);n('cel',C2+134,8,'B5',50);n('cel',C2+139,6,'D6',46)
    ch('bs',C2+146,20,'D3 G#3 B3 F4 A#4',116);n('jc',C2+146,20,0,96);n('gong',C2+146,30,0,80);ch('ch',C2+146,48,'G#3 B3 D4 F4',70);[n('st',C2+148+i*1.5,1.5,('A#5','A5','B5','A#5')[i%4],60) for i in range(32)];[n('tb',C2+146+i*8,6,('D2','G#1')[i%2],84) for i in range(6)];n('wb',C2+165,1,0,50);q=sechs(C2+166,C2+186,2.5,.62,0,'ac',0,64,1);seq('xy',C2+186,.9,'D5 E5 F#5 G5 A5 B5 C6',60,1.)
    n('pz',C2+199,3,'G3',64);n('gl',C2+199,18,'G6',50);[n('wb',C2+206+i*4.5,1,i%2,34) for i in range(5)];wiege('kal',C2+210,C2+250,5.2,46,1,None,0,0,1.3)
    # he's soft
    seq('gl',C3+7,1.4,'B5 D6 G6 B6 D7',50,7.);ch('hp',C3+7,14,'G3 B3 D4 G4',52);seq('st',C3+26,1.1,'D4 E4 F#4 G4 A4 B4 C5 D5',56,1.2,2);ch('bs',C3+35,6,'G3 B3 D4 G4',88);n('jc',C3+35,12,0,60);n('oca',C3+37,8,'G5',44);wiege('cel',C3+50,C3+92,5.6,48,1,'hp',28);n('fl',C3+60,10,'D5',36)
    wiege('sl',C3+92,C3+128,5.6,66,0,'hp',36,0);wiege('vn',C3+92,C3+128,5.6,60,1,None,0,0);wiege('oca',C3+92,C3+128,5.6,42,1,None,0,0);ch('sl',C3+92,18,'G3 D4 B4',44);n('gl',C3+101,10,'D7',40)
    n('vn',C3+134,60,'D6',24);[(n('pz',C3+134+f,3,p,46+3*i),n('wb',C3+134+f,1,0,30)) for i,(f,p) in enumerate(((10,'D4'),(19,'E4'),(28,'F#4'),(37,'G4'),(46,'A4')))];[n('st',C3+134+48+i*1.6,1.6,('B4','C5')[i%2],26+3*i) for i in range(9)];n('pz',C3+196,3,'D5',72);n('gl',C3+196,8,'D7',48);n('cel',C3+205,8,'G5',42);n('cel',C3+209,8,'B5',40)
    # nobody makes a sound
    wiege('kal',D1,D1+58,6.4,46,1,'hp',28);wiege('sl',D1,D1+58,6.4,40,0,None,0,0);ch('sl',D1,52,'G3 D4 B4',28);[n('pz',D1+56+i*6.4,2,p,28) for i,p in enumerate('G3 D3 G3'.split())];n('vn',D1+76,16,'F#6',26);[n('st',D1+76+i*1.6,1.6,('F#5','G5')[i%2],24+3*i) for i in range(9)];n('pz',D1+92,3,'D3',60)
    [n('wb',D1+99+i*5,1,0,24) for i in range(3)];n('oca',D1+120,9,'G4',34);n('kal',D1+126,6,'B4',38);n('kal',D1+131,6,'G4',38)
    [(ch('bs',D1+158+i*8,5,p,70+12*i),n('tim',D1+158+i*8,5,'D2',80+10*i)) for i,p in enumerate(('D3 G#3 D4','D#3 A3 D#4','E3 A#3 E4'))];n('vn',D1+182,14,'G6',26);n('gl',D1+190,4,'G6',46);n('cel',D1+196,8,'B4',36);n('cel',D1+204,8,'G4',34);[n('st',D1+206+i*1.4,1.4,('D4','D#4')[i%2],28+7*i) for i in range(7)];b.save()
if __name__=='__main__': noten()
