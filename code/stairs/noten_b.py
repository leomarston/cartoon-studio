"""noten_b.py: the score for "Taken for a ride", 2432 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 noten_b.py -> ride_music.wav
Three things: his tiptoe tune (bassoon and plucked strings, always a bit too careful), the tune of those who live there (hers, eight notes, now theirs: a cuica, a tuba, a clarinet),
and the song in the van, which is both at once. At the sea it's played very slowly by one accordion. When the sun comes, one voice after the other stops. The last is the small one's: a kalimba"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
from band import Band
N=2432;S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14,S15=0,104,160,366,538,800,996,1068,1144,1320,1424,1660,1916,2092,2242
SCH='D3 r F3 r G#3 r A3 r D3 r F3 D3 G#3 G3 F3 E3'          # on tiptoe
LIED='D5 r F#5 A5 r B5 A5 F#5 G5 r E5 C#5 r D5 r r'            # the house's own tune
def noten():
    b=Band('ride',N);n,seq,ch=b.n,b.seq,b.ch
    def schleich(a,e,s,v=62,o=0,pz=True):
        for j in range(int((e-a)/s)+1):
            f=a+j*s;p=SCH.split()[j%16]
            if f>=e: break
            if p!='r': n('bn',f,s*.8,p,v+(8 if j%8==0 else 0))
            if pz and j%4==0: n('pzb',f,s,('D2','A2')[(j//4)%2],v-4)
            if pz and j%4==2: ch('pz',f,s*.7,('A3 D4','G#3 D4')[(j//4)%2],v-18)
            j%2 and n('shk',f,1.,0,22)
    def lied(i,f,s,v,e=99999,k=.9,o=0,von=0,bis=16):
        for j,p in enumerate(LIED.split()[von:bis]):
            if p!='r' and f+j*s<e: n(i,f+j*s,min(s*k*(1.7 if LIED.split()[(von+j+1)%16]=='r' else 1.),e-f-j*s),p[:-1]+str(int(p[-1])+o),v)
    # 1 he pushes. three goes. looks round. and light
    for a in(2,16,30): n('bn',S1+a,5,'D3',66);n('bn',S1+a+6,7,'A2',58);n('tu',S1+a,5,'D2',46);n('scr',S1+a+4,6,0,20)
    n('pzb',S1+46,6,'D2',66);ch('tr',S1+50,34,'D5 D#5',18);n('cl',S1+57,5,'A4',52);n('cl',S1+69,5,'D#4',52);n('cel',S1+88,12,'D6',60);n('pz',S1+88,5,'A4',50);seq('bn',S1+92,4.,'D3 F3 G#3',52)
    # 2 the door
    ch('tr',S2,52,'D3 A3 G#4',30);n('cb',S2+4,40,'D2',52);seq('bn',S2+24,6.,'D3 r F3 r G#3',56);n('sus',S2+36,20,0,36);n('gl',S2+54,12,'D6',34)
    # 3 tiptoe. stops when he stops
    schleich(S3+2,S3+43,5.,66);n('cui',S3+12,4,1,46);n('cui',S3+24,4,3,46)
    n('xy',S3+52,2,'D6',70);ch('st',S3+52,5,'D4 G#4 C#5',66)
    n('pz',S3+74,4,'F3',44);n('pz',S3+82,4,'E3',40);[n('vc',S3+88+i*4.5,5,p,40+3*i) for i,p in enumerate(('D3','D#3','E3','F3'))];n('cui',S3+98,5,3,60);n('xy',S3+107,2,'D6',74);ch('st',S3+107,5,'D4 G#4 C#5',70)
    n('pz',S3+118,4,'F3',42);n('wb',S3+132,2,1,64);n('wb',S3+140,2,3,64)
    seq('cl',S3+150,3.6,'D4 F4 A4 D5 C#5 A4 F4 D4 G#4 A4 D5',56,3.);[n('pzb',S3+150+i*7.2,6,p,56) for i,p in enumerate(('D2','A2','D2','A2','G#2','A2','D2'))];n('cui',S3+182,3,2,54);n('cui',S3+187,3,3,54)
    # 4 one, two, three. then the parade: his tune on top, theirs underneath
    for i,p in enumerate(('D4','F4','G#4')): n('xy',S4+13*i+5,2,p[:-1]+'5',66);ch('pz',S4+13*i,3,p+' '+'A3',60);n('tbf',S4+13*i+6,6,p[:-1]+'3',50)
    P=S4+39;M=['D2','A2','D2','A2','G2','D3','A2','E2']
    for a,e,o in((P,P+62,0),(P+96,P+133,8)):
        for j in range(int((e-a)//5.2)):
            f=a+j*5.2;q=j+o;n('tu',f,4,M[q%8],72) if q%2==0 else ch('ac',f,3,('F#3 A3 D4','F#3 A3 D4','G3 B3 E4','G3 A3 C#4')[(q//2)%4],44);n('sn',f+2.6,1,0,24);q%2==0 and n('bd',f,2,0,50);q%4==3 and n('cui',f,3,q%3,42)
        lied('cl',a,5.2,62,e,.8,0,0,16 if o==0 else 7)
    n('xy',P+64,2,'D6',72);ch('st',P+64,5,'D4 G#4 C#5',66);n('cui',P+78,4,1,40);n('pz',P+90,4,'D3',46)
    # 5 every time he opens it
    lied('cl',S5+2,2.4,52,S5+16,.8,0,0,5);n('tim',S5+22,8,'D2',66);n('pz',S5+27,5,'D4',44)
    def drinnen(a,e,v,st=5.):                                  # what one hears through the door
        for j in range(int((e-a)/st)): f=a+j*st;n('mar',f,st,('D4','F#4','A4','F#4','G4','B4','A4','C#4')[j%8],v);n('tu',f,3,('D2','A2')[j%2],v-8);j%2 and n('shk',f,1,0,v-26)
    n('cui',S5+34,3,2,36);n('cui',S5+38,3,3,38);drinnen(S5+44,S5+65,44,3.6);ch('st',S5+79,6,'D4 G#4 C#5',76);n('xy',S5+79,2,'D6',74);seq('cl',S5+92,4.,'A4 G#4 A4 F4',44);n('tim',S5+120,8,'D2',64)
    drinnen(S5+124,S5+139,56,3.);ch('st',S5+145,6,'D#4 A4 D5',82);n('xy',S5+145,2,'D#6',78);n('tri',S5+152,5,0,44);n('tim',S5+182,8,'D2',68)
    drinnen(S5+184,S5+194,66,2.4);ch('st',S5+197,7,'E4 A#4 D#5 F5',90);n('xy',S5+197,2,'E6',84);ch('tr',S5+200,26,'E4 A#4',30);[n('vc',S5+224+i*4,5,p,44) for i,p in enumerate(('A3','G#3','G3','F#3','F3','E3','D#3'))];n('pzb',S5+252,6,'D2',56);seq('pz',S5+254,3.4,'D3 r D3',44)
    # 6 he drives. he whistles, not for long
    for j in range(int(136/8)): f=S6+j*8;j<17 and (n('ub',f,7,('D2','A2','C2','G2')[(j//2)%4],56 if f<S6+64 or f>S6+88 else 40),n('jh',f+4,1,0,20))
    seq('whi',S6+4,5.,'D5 F5 A5 G5 F5 D5',62,4.);n('whi',S6+34,8,'C#5',46)
    for f,p in((18,'D3'),(26,'C#3'),(33,'C3'),(39,'B2'),(44,'A#2')): n('cb',S6+f,12,p[:-1]+'2',50);n('pz',S6+f,6,p,56)
    ch('tr',S6+46,18,'G#4 A4',36);ch('st',S6+66,5,'D4 G#4 C#5',72);n('xy',S6+66,2,'D6',72);seq('whi',S6+90,4.4,'D5 F5 A5',54,4.);n('cui',S6+96,6,2,48);n('cui',S6+104,4,3,50)
    ch('st',S6+118,6,'D#4 A4 D5',78);n('xy',S6+118,2,'D#6',76);ch('tr',S6+136,46,'D4 G#4',34);ch('tr',S6+142,40,'C#5 D5',30);[n('tim',S6+140+i*(7-.12*i),5,'D2',40+3*i) for i in range(6)];n('cb',S6+182,14,'D2',60)
    # 7 all of them
    for a,l,v in((S7,25,104),(S7+48,24,116)): ch('bs',a,l,'D3 G#3 C#4 F4 A4',v);ch('st',a,l,'F4 B4 E5 G#5',v-10);ch('tr',a,l,'D5 D#5 A5',v-16);n('gong',a,30,0,70);n('tim',a,20,'D2',98);[n('sn',a+i*1.5,1.4,0,46+i) for i in range(int(l/1.5))]
    n('cui',S7+29,3,1,46);n('cui',S7+40,3,3,46);n('wb',S7+34,2,0,40)
    # 8, 9 he runs: his own tiptoe tune, four times as fast. they only trot
    n('tbf',S8+20,16,'A2',66);n('scr',S8+20,16,0,46)
    n('bs',S8+44,3,'D5',80);n('xy',S8+44,2,'D6',80);z=[0]
    def rennt(a,e,v,s=2.7,o=0):
        for j in range(int((e-a)/s)):
            f=a+j*s;q=z[0];p=SCH.replace('r','D3').split()[q%16];n('bn',f,s*.8,p,72*v);n('sax',f,s*.8,p[:-1]+'4',(56+o)*v);n('pzb',f,s,('D2','D3')[q%2],72*v);n('sn',f,1,0,(30+16*(q%4==2))*v);q%4==0 and n('bd',f,2,0,66*v);q%8==4 and ch('mt',f,2,'D4 G#4 C5',70*v);z[0]+=1
    rennt(S8+58,S8+76,.95);rennt(S9,S9+40,1.05,2.7,8);n('tbf',S9+40,10,'D4',78);n('tim',S9+49,12,'D2',92);n('tu',S9+49,8,'D2',84)
    Q=S9+56;ch('tr',Q,46,'D3 G#3 D4',44);[n('pz',Q+i*3+2,5,p,56) for i,p in enumerate(('D3','F3','G#3','B3','D4','F4'))];n('cb',Q+46,28,'D2',56);ch('tr',Q+46,28,'G#4 A4 D#5',42)
    n('cel',Q+76,16,'A5',62);n('cel',Q+79,16,'D6',62);n('cel',Q+82,20,'F#6',64);ch('sl',Q+80,38,'D4 F#4 A4',44)
    # 10 oh. they ask
    n('pz',S10+14,5,'A3',42);lied('kal',S10+28,4.4,60,S10+75,1.2,0,0,10);ch('sl',S10+44,30,'G3 B3 E4',36);n('cui',S10+48,4,1,44);n('cel',S10+76,10,'A5',52);ch('ac',S10+88,16,'A3 C#4 E4 G4',62);n('tu',S10+88,14,'A2',66);n('sn',S10+96,8,0,30)
    # 11 the song
    B_=('D2','A2','D2','A2','G2','D2','A2','E2','B2','F#2','G2','D2','E2','A2','D2','A2');K=('F#3 A3 D4','F#3 A3 D4','G3 B3 D4','G3 A3 C#4','F#3 B3 D4','G3 B3 D4','G3 B3 E4','F#3 A3 D4')
    st=5.5
    for j in range(int(236/st)):
        f=S11+j*st;leise=.8 if 92<=f-S11<150 else 1.;n('tu',f,st*.8,B_[(j//2)%16],74*leise) if j%2==0 else ch('ac',f,st*.55,K[(j//4)%8],54);ch('gt2',f,st*.5,K[(j//4)%8],40) if j%2 else n('bd',f,2,0,70);n('jh',f,1,0,34);n('tam',f+st/2,1,0,26);j%2 and n('clp',f,1,0,46)
    lied('ac',S11,st,74);lied('vn',S11+16*st,st,74,S11+236,.9);lied('oca',S11+16*st,st,62,S11+236,.9,1) ;lied('mt',S11+32*st,st,66,S11+232,.8,0,0,10);lied('cl',S11+32*st,st,60,S11+232,.8,0,0,10);n('xy',S11+58,2,'A5',60);n('scr',S11+58,16,0,40);n('cym',S11+74,12,0,58);[n('cel',S11+182+3*i+9,8,p,56) for i,p in enumerate(('D6','F#6','A6','D7'))]
    ch('ac',S11+230,8,'F#3 A3 D4 F#4',56)
    # 12 the sea. one accordion, very slowly. everybody has a voice, and it stops when the light is there
    s=8.8;H=S12+6;lied('ac',H,s,54,S12+168,1.05);W=(('D2 A2','F#3 A3'),('B1 F#2','D3 F#3'),('G2 D3','B2 E3'),('A2 E3','C#3 G3'))
    for i in range(5):
        f=H+i*s*4
        if f<S12+172: ch('sl',f,s*4,W[i%4][0],40);ch('hp',f+s,s*2,W[i%4][1],36);n('hp',f+2*s,s,W[i%4][1].split()[1][:-1]+'4',34)
    T=S12+56;R_=((96+22,'pz'),(96+34,'bn'),(96+44,'cl'),(96+52,'cb'))
    ch('sl',T+64,60,'D3 A3 F#4',46);ch('st',T+92,50,'A3 D4 F#4 A4',44);n('sus',T+92,30,0,34)
    for i,p in enumerate(('B2','F#3','A3','D3')): n(R_[i][1],T+100,R_[i][0]-96,p,54)          # they go out from above, one after the other
    seq('kal',T+134,7.,'D5 F#5 A5 B5 A5 F#5',56,8.,-3.)                                    # hers was the last
    # 13 only furniture
    n('hp',S13+8,30,'D4',34);n('hp',S13+22,30,'A3',30);n('vc',S13+30,40,'D3',34)
    seq('kal',S13+62,8.,'D5 r F#5 A5',40);n('pz',S13+84,6,'G#3',40);seq('bn',S13+88,5.,'D3 r F3',44);n('bn',S13+106,14,'G#2',40)       # nobody would notice
    lied('cl',S13+118,7.2,50,S13+176,1.1,0,0,8);ch('sl',S13+124,52,'D3 F#3 A3',36);ch('sl',S13+150,26,'B3 D4',34)
    # 14 home
    for j in range(9): f=S14+j*6;ch('gt',f,5,K[(j//4)%8],40) if j%2 else n('pzb',f,5,B_[(j//2)%16],46)
    lied('oca',S14,6.,50,S14+54,.9,0,0,9)
    h=S14+54;n('pz',h+4,5,'A4',52);lied('cel',h+16,5.6,46,h+94,1.3,0,0,14);ch('sl',h+16,72,'D3 A3 F#4',34);n('pz',h+57,5,'D4',44)
    # 15 his room. and then
    n('vc',S15,30,'D3',34);n('hp',S15+8,20,'A3',28);seq('pz',S15+44,3.,'D3 E3 F#3 G3 A3',50,4.)
    V=S15+66;st=5.
    for j in range(int((186-66)/st)):
        f=V+j*st;t=f-S15
        if 124<=t<166: continue                                   # he thinks about the lamp
        n('tu',f,st*.8,B_[(j//2)%16],76) if j%2==0 else ch('ac',f,st*.55,K[(j//4)%8],54);n('bd',f,2,0,66) if j%2==0 else n('clp',f,1,0,44);n('tam',f+st/2,1,0,24)
    lied('ac',V,st,74,S15+124);n('kal',S15+128,8,'D5',44);n('pz',S15+143,5,'G#3',42);n('kal',S15+153,8,'F#5',46);n('kal',S15+161,8,'A5',50);lied('vn',S15+168,3.,78,S15+190,.9,0,8);lied('ac',S15+168,3.,74,S15+190,.9,0,8)
    ch('ac',S15+182,8,'D4 F#4 A4 D5',76);n('tu',S15+182,6,'D2',84);n('xy',S15+182,2,'D6',70);n('cym',S15+182,8,0,56);b.save()
if __name__=='__main__': noten()
