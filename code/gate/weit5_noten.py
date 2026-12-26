"""weit5_noten.py: the score for "Wide open", 1500 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 weit5_noten.py -> weit5_music.wav
A tune for people who've got to stay awake a bit longer. And whoever has to yawn does it on his own instrument: he's a tuba, he's a saxophone, the owl's an ocarina, the moon's a choir, the mountain's an organ with everything on it"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(mb=(10,-.1,1.1,.4),orgel=(19,0,1.,.5),org2=(16,.1,.6,.25),br=(61,.1,.8,.3),hrm=(22,-.1,.9,.25),fr=(35,.05,1.15,.12),ten=(66,.12,.95,.25))
N=1500;S1,S2,S3,S4,S5,S6,S7,S8=0,136,326,464,640,850,1044,1294
TH='C5 r A4 F4 r G4 A4 r Bb4 r G4 E4 r F4 G4 r A4 r F4 D4 r E4 F4 r G4 r r Bb4 A4 G4 E4 r'.split()
AK=(('F2','A3 C4 D4'),('C2','Bb3 D4 E4'),('D2','F3 A3 C4'),('G2','F3 Bb3 E4'))
def o_(p,o): return p[:-1]+str(int(p[-1])+o)
def noten():
    b=Band('weit5',N);n,seq,ch=b.n,b.seq,b.ch;mid=band.mid
    def th(i,a,e,q=7.,v=60,o=0,von=0,k=.95,rueck=False):
        L=(TH*3)[von:];L=L[::-1] if rueck else L
        for j,p in enumerate(L):
            f=a+j*q+(q*.18 if j%2 else 0)
            if f>=e-1: break
            if p!='r': m=2 if j+1<len(L) and L[j+1]=='r' else 1;n(i,f,min(q*m*k,e-f+3),o_(p,o),v+(5 if j%4==0 else 0))
    def leise(a,e,q=7.,v=1.,von=0,ak='vib'):                      # brushes, a bass that's nearly asleep
        for j in range(400):
            f=a+j*q
            if f>=e-1: break
            k=(j+von)%8;B_,K=AK[((j+von)//8)%4]
            if k in(0,3,4): n('fr',f,q*1.6,B_ if k!=3 else o_(B_,1),74*v)
            k%2==0 and n('shk',f,2,0,30*v);k in(2,6) and n('jr',f,3,0,34*v);k in(2,6) and n('slp',f,1,0,20*v)
            k in(2,5) and ch(ak,f,q*1.5,K,34*v)
    def gaehn(i,f,auf,halt,ab,von,h=9,v=80,h2=12,tr=0):
        """up, there it stays and shakes a bit, and down it goes"""
        m=mid(von)
        for k in range(h): n(i,f+auf*(k/h)**.8,auf/h*1.8,m+k,v*.7+v*.3*k/h)
        k=0
        while k*2.2<halt: n(i,f+auf+k*2.2,2.8,m+h+(k%2 if tr else 0),v);k+=1
        for k in range(h2): n(i,f+auf+halt+ab*(k/h2),ab/h2*1.7,m+h-k,v*(1-.55*k/h2))
    def stich(f,ps='F2 C3 F3 A3 C4',v=96,l=5): ch('br',f,l,ps,v);n('tb',f,l,ps.split()[0],v*.8);n('jc',f,14,0,v*.55);n('jk',f,3,0,v)
    def zittern(i,a,e,p='E4',v=30,v2=60,st=1.4): m=mid(p);L=int((e-a)/st);[n(i,a+j*st,st*1.1,m+(j%2),v+(v2-v)*j/max(1,L)) for j in range(L)]
    def zug(a,e,q=3.,v=1.):
        for j in range(400):
            f=a+j*q
            if f>=e-1: break
            n('sn',f,1.5,0,(72 if j%4==0 else 40 if j%2 else 52)*v);j%4==0 and n('fr',f,q*2,('F2','C2','D2','C2')[(j//8)%4],88*v);j%4==2 and (n('jk',f,2,0,80*v),ch('gt2',f,q,('A3 C4 F4','G3 Bb3 E4','F3 A3 D4','G3 Bb3 E4')[(j//8)%4],66*v))
    # five to six
    leise(0,106,7.,1.);th('vib',0,54,7.,58);th('cl',54,104,7.,54,0,8);n('pz',62,3,'D4',40);[n('wb',78+i*3,1,0,30) for i in range(2)];n('xy',84,2,'C6',40);n('tu',98,6,'C2',52);[n('clv',106+i*6,1,0,42) for i in range(5)];n('gl',118,8,'C6',50);n('pz',118,3,'C4',56);ch('vib',124,12,'E4 Bb4 D5',40)
    # there's one coming
    f=S2;[n('fr',f+i*7,6,p,60) for i,p in enumerate(('F2','E2'))];zittern('tr',f+9,f+17,'E4',26,44);n('xy',f+17,2,'B5',74);stich(f+24,'E3 Bb3 D4 G#4',76,3);zittern('st',f+30,f+58,'E4',30,84,1.3);zittern('tr',f+30,f+58,'Bb3',30,76,1.3);[n('tu',f+30+i*3.5,3,mid('C2')+(i%2),50+4*i) for i in range(8)];n('pz',f+50,3,'E5',70)
    gaehn('tu',f+62,12,14,12,'F2',12,100,14);gaehn('tb',f+62,12,14,12,'C3',9,76,12);ch('sl',f+72,20,'F3 A3 C4 E4',44);n('wb',f+92,1,0,50);n('wb',f+96,1,1,50);n('bn',f+99,4,'F3',50)
    f=S2+104;n('pz',f,3,'C4',44);n('pz',f+5,3,'F#4',58);seq('xy',f+12,1.,'C6 A5 F5',60,1.2);stich(f+18,'D3 G#3 B3',56,2);n('pic',f+31,3,'E6',50);n('xy',f+37,2,'Bb5',64);zittern('st',f+40,f+59,'G4',30,76,1.2);gaehn('ten',f+59,8,11,13,'A3',12,98,14);gaehn('vc',f+59,8,11,13,'F3',9,70,12);n('wb',f+82,1,0,46);n('bn',f+84,3,'A3',46)
    # him, him, him, him
    f=S3
    for i,(x,l) in enumerate(((0,13),(13,13),(26,12),(38,12),(50,8),(58,8),(66,6),(72,6))):
        g=f+x;h=7 if i<4 else 2 if i<6 else 1;kr=i%2==0;m=('F2','A3','G2','B3','A2','C#4','B2','D#4')[i];i<4 and (zittern('st',g,g+h,('E4','F4','F#4','G4')[i],36,60,1.2),n('js',g,2,0,50));L=l-h;gaehn('tu' if kr else 'ten',g+h,L*.45,L*.35,L*.3,m,10,104,5);n('jk',g+h,3,0,96);n('jc',g+h,8,0,56+4*i);ch('br',g+h,L,('F3 A3 C4','A3 C4 E4','G3 B3 D4','B3 D4 F#4','A3 C#4 E4','C#4 E4 G4','B3 D#4 F#4','D#4 F#4 A4')[i],62+4*i)
    stich(f+82,'F2 C3 F3 A3 C4',86,3);[n('pz',f+84+i*3,2,p,56) for i,p in enumerate(('C4','B3','Bb3'))];leise(f+96,f+138,7.,.8);th('mt',f+96,f+138,7.,50,0,16);n('cui',f+116,2,2,30)
    # who else was looking
    f=S4;n('cb',f,14,'C2',40);n('pic',f+5,3,'G6',44);zittern('oca',f+14,f+28,'C5',30,64,1.5);gaehn('oca',f+28,5,8,8,'E5',10,84,9);gaehn('whi',f+28,5,8,8,'C5',8,46,8);n('wb',f+47,1,0,40);seq('hp',f+49,.9,'C3 F3 A3 C4 E4 F4 A4 C5 E5 F5 A5 C6 E6',58,6.)
    g=S4+56;ch('ch',g+6,20,'F4 A4 C5',36);n('cel',g+10,6,'E6',48);n('cel',g+14,6,'C6',48);n('vib',g+18,8,'A4',44);zittern('sl',g+22,g+36,'E4',28,60,1.6);gaehn('ch',g+35,8,16,14,'F4',12,92,14);gaehn('ch',g+35,8,16,14,'C4',12,84,14);gaehn('sl',g+35,8,16,14,'F3',12,80,14);n('gong',g+42,24,0,46);[n('cel',g+42+i*1.1,1.4,mid('C7')-i,44) for i in range(16)];n('xy',g+66,3,'F6',66);n('gl',g+67,8,'C6',50);ch('vib',g+70,10,'F4 A4 D5',40)
    g=S4+132;ch('ch',g,16,'E4 G4 Bb4',50);zittern('st',g,g+20,'Bb4',56,30,1.3);n('pz',g+27,3,'F4',50);n('pz',g+30,3,'C4',50);ch('hn',g+33,11,'D4 F#4 A4 C5',88);ch('tp',g+33,11,'F#4 A4 C5',60)
    # six o'clock
    f=S5;zug(f,f+30,2.4,.9);seq('xy',f,2.4,'F5 A5 C6 A5 F5 A5 C6 E6 D6 C6 A5 F5',74,2.);fanf=[('C5',6,3),('F5',9,3),('A5',12,8)];[n('tp',f+x,l,p,86) for p,x,l in fanf];zug(f+30,f+78,2.4,1.12);th('tp',f+30,f+78,4.8,84);th('st',f+30,f+78,4.8,66,1);n('jc',f+34,16,0,80);ch('hn',f+34,5,'F3 A3 C4 F4',70)
    g=S5+78;zug(g,g+26,3.2,.7);n('tu',g+7,8,'C2',56);n('gong',g+8,20,0,40);[n('cb',g+x,8,p,56) for x,p in((14,'B1'),(24,'Bb1'))];zittern('st',g+22,g+34,'E4',34,70,1.2)
    for i,m,v in(('orgel','F2',110),('orgel','C3',96),('tb','F2',90),('ch','F3',84),('cb','F1',100)): gaehn(i,g+33,9,7,4,m,14,v,6)
    n('tim',g+42,14,'F1',110);n('gong',g+42,14,0,90);stich(g+54,'F1 C2 F2',124,5);n('bd',g+54,5,0,124);n('tim',g+55,8,'F1',110);n('tu',g+58,5,'C2',84);n('tu',g+62,3,'F2',64);[n('fl',g+58+i*4,3,p,40) for i,p in enumerate(('C5','E5','G5'))];n('cl',g+67,6,'A3',50)
    g=S5+154;n('vn',g,9,'E6',24);stich(g+9,'E3 Bb3 E4 G#4 D5',100,7);n('pic',g+9,7,'B6',70);n('vn',g+20,8,'F6',24);stich(g+28,'E2 Bb2 E3 G#3',104,7);gaehn('tu',g+28,2,6,2,'E3',2,80,2,1);n('pz',g+41,2,'D4',56);n('pz',g+47,2,'C#4',56);n('clv',g+49,1,0,40)
    # nobody can do it when he has to
    f=S6;seq('xy',f,1.8,'C5 E5 G5 E5 F5 A5 C6 A5 D5',64,1.5);[n('jh',f+i*1.8,1,0,44) for i in range(9)];n('pz',f+16,3,'F4',56);n('cb',f+18,26,'C2',44);[(n('wb',f+x,1,1,86),n('pz',f+x,2,'C3',60)) for x in(34,38,42)];n('tu',f+46,9,'B1',84);n('gong',f+46,12,0,46);n('vn',f+47,9,'Ab5',30)
    f=S6+56;th('pz',f,f+14,3.5,56,0,8);n('gl',f+14,8,'F6',66);n('tri',f+14,10,0,50);seq('ten',f+20,2.4,'F4 A4 C5 A4',74,2.)
    g=S6+86;[n('ten',g+i*1.6,1.7,mid('A3')+int(6+6*__import__('math').sin(i*.8)),76) for i in range(16)];ch('org2',g,14,'F3 A3 C4',40);n('tu',g+14,6,'C2',76);n('tu',g+20,6,'B1',76);[n('tu',g+27+i*1.6,1.7,mid('F2')+int(6+6*__import__('math').sin(i*.8)),84) for i in range(16)];ch('org2',g+27,14,'E3 G3 Bb3',40);n('bn',g+41,5,'C3',66);n('bn',g+47,5,'B2',66)
    g=S6+140;W='C5 A4 F4 Bb4 G4 E4 A4 F4 D4 G4 E4 C4'.split();[(n('hrm',g+i*3.,3.2,p,66),n('mb',g+i*3.,5,o_(p,1),40),i%3==0 and n('ub',g+i*3.,6,('F2','C2','D2','C2')[i//3],50),i%3 and ch('pz',g+i*3.,2,('A3 C4','Bb3 D4','F3 A3','Bb3 C4')[i//3],30)) for i,p in enumerate(W) if i<11];ch('sl',g+6,26,'A3 C4 F4',30);stich(g+34,'E3 Bb3 D4 G#4 B4',92,3);n('xy',g+34,2,'B5',90);zittern('st',g+36,g+44,'B4',70,40,1.3);n('tb',g+44,5,'Bb2',60);n('tb',g+49,5,'A2',56)
    # and then it comes by itself
    f=S7;ch('sl',f,44,'F3 C4 A4',36);[n('ob',f+x,l,p,50) for x,l,p in((4,10,'C5'),(14,5,'A4'),(19,9,'F4'),(28,5,'G4'),(33,11,'A4'))];n('hn',f+10,24,'F3',36)
    g=S7+46;n('vn',g+2,18,'C6',24);[n('pz',g+x,2,p,34) for x,p in((12,'E4'),(16,'F4'))];zittern('tr',g+13,g+28,'E4',18,40,1.6);n('pz',g+28,3,'B4',60);n('cel',g+28,6,'E6',44);[n('vc',g+38+k*1.1,1.6,mid('F3')+k,46+3*k) for k in range(6)];n('wb',g+46,1,0,46);n('pz',g+47,3,'C#4',50);zittern('st',g+52,g+68,'G4',24,64,1.3);[n('vc',g+60+k*1.1,1.6,mid('F3')+k,46+3*k) for k in range(5)]
    gaehn('ten',g+69,8,10,6,'A3',12,100,6);gaehn('vc',g+69,8,10,6,'F3',12,84,6);ch('sl',g+70,20,'F3 A3 C4 F4',60);ch('hp',g+70,8,'F3 A3 C4 F4 A4',54)
    g=S7+128;n('pz',g+4,2,'C4',60);gaehn('tu',g+8,6,8,6,'F2',12,104,8);gaehn('tb',g+8,6,8,6,'C3',9,80,8);ch('sl',g+6,18,'G3 Bb3 E4',62)
    g=S7+150;n('cb',g,18,'F1',60);n('tim',g+2,14,'F1',50);zittern('st',g+4,g+28,'E4',30,90,1.2);n('gong',g+16,20,0,60)
    for i,m,v in(('orgel','F2',116),('orgel','C3',104),('orgel','F1',110),('tb','F2',98),('ch','F3',96),('ch','C4',88),('cb','F1',104),('hn','F3',90)): gaehn(i,g+22,9,34,5,m,12,v,3)
    n('tim',g+31,30,'F1',116);stich(g+31,'F2 C3 F3 A3 C4 F4',116,20);zug(g+34,g+68,3.,.9);[n('js',g+44+i,1,0,40+3*i) for i in range(22)];ch('tp',g+48,18,'A4 C5 F5',92)
    g=S7+218;zug(g,g+32,2.4,1.15);n('jc',g,16,0,90);th('tp',g,g+32,3.2,92);th('st',g,g+32,3.2,72,1);[gaehn(('oca','cl','bn','ob')[i%4],g+3+i*3.4,2.2,1.4,2.2,('F5','A4','C3','D5')[i%4],7,58,6) for i in range(8)]
    # good morning
    f=S8;[(n('mb',f+i*7.,9,p,52-.4*i),i%3==0 and n('ub',f+i*7.,16,('F2','C2','D2','C2')[(i//3)%4],50-.6*i)) for i,p in enumerate(W) if i*7<90];ch('sl',f,56,'A3 C4 F4',34);seq('fl',f+42,4.,'C5 F5 A5 C6',44,5.,3);ch('hn',f+54,18,'F3 A3 C4 F4',46);n('gl',f+58,8,'F6',46);gaehn('tu',f+70,6,4,6,'F2',5,36,5);gaehn('vc',f+76,6,4,6,'C3',5,34,5);[n('pz',f+x,3,p,46) for x,p in((86,'F4'),(90,'A4'))]
    zittern('st',f+97,f+106,'E5',34,60,1.3);gaehn('tp',f+105,6,12,20,'F4',12,92,16);gaehn('st',f+105,6,12,20,'C5',12,78,16);gaehn('hn',f+105,6,12,20,'F3',12,80,16);n('jc',f+110,18,0,54);ch('sl',f+128,20,'F3 C4 E4',36);n('vib',f+142,9,'C5',44)
    [n('xy',f+152+i*1.4,1.3,p,56) for i,p in enumerate([q for q in TH[::-1] if q!='r'][:9])];[n('clv',f+152+i*2,1,0,36) for i in range(6)];n('gl',f+165,6,'C6',44);n('pz',f+173,2,'E4',64);n('pz',f+174,2,'B4',64);zittern('tr',f+181,f+189,'E4',30,60,1.3);gaehn('tu',f+186,6,4,2,'F2',12,112,2);gaehn('tb',f+186,6,4,2,'C3',12,90,2);n('clv',f+199,1,0,60);b.save()
if __name__=='__main__': noten()
