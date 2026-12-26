"""zug7_noten.py: the score for "Opposites", 1610 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 zug7_noten.py -> zug7_music.wav
Two tunes. Whenever hers goes up, his goes down, by just as much. They only ever meet when it goes clank. At the very end they go the same way"""
import sys,os,math;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(mb=(10,-.1,1.1,.4),br=(61,.1,.85,.3),ten=(66,.12,.95,.25),surf=(26,-.25,.9,.35),dist=(29,.3,.55,.25),pick=(34,.05,1.15,.12),org2=(16,.1,.55,.25),bar=(67,.3,1.,.25),timp=(47,.1,1.3,.36))
N=1610;S1,S2,S3,S4,S5,S6=0,240,426,762,1102,1360
SIE='G4 r Bb4 C5 r D5 Eb5 r D5 r C5 Bb4 r G4 r r Bb4 r D5 Eb5 r F5 G5 r F#5 r Eb5 D5 r D5 r r'.split()
ER='G3 r Eb3 D3 r C3 Bb2 r C3 r D3 Eb3 r G3 r r Bb3 r G3 F3 r Eb3 D3 r D3 r F#3 G3 r D3 r r'.split()
AK=(('G2','G3 Bb3 D4'),('C3','G3 C4 Eb4'),('Eb2','G3 Bb3 Eb4'),('D2','F#3 A3 C4'))
def noten():
    b=Band('zug7',N);n,seq,ch=b.n,b.seq,b.ch;mid=band.mid
    def st(i,L,a,e,q=7.,v=60,o=0,von=0,k=.95,tr=0,sw=.0):
        for j,p in enumerate((L*4)[von:]):
            f=a+j*q+(q*sw if j%2 else 0)
            if f>=e-1: break
            if p!='r': LL=(L*4)[von:];m=2 if LL[j+1]=='r' else 1;n(i,f,min(q*m*k,e-f+3),mid(p)+12*o+tr,v+(6 if j%8==0 else 0))
    def abend(a,e,q=7.,v=1.,von=0):                               # by the sea. nobody's saying anything
        for j in range(300):
            f=a+j*q
            if f>=e-1: break
            k=(j+von)%8;B_,K=AK[((j+von)//8)%4];k in(0,5) and n('mb' if 0 else 'ub',f,q*2.4,B_,76*v);k in(2,6) and ch('vib',f,q*1.6,K,38*v);k in(3,7) and n('shk',f,2,0,26*v);k==4 and n('slp',f,1,0,20*v)
    def jagd(a,e,q=3.,v=1.,von=0,tr=0,hart=1):
        """surf. there's a sea, after all"""
        for j in range(600):
            f=a+j*q
            if f>=e-1: break
            k=(j+von)%8;B_,K=AK[((j+von)//8)%4];n('pick',f,q*.9,mid(B_)+tr+(12 if k in(3,6) else 7 if k==5 else 0),(92 if k%4==0 else 74)*v)
            k in(0,3) and n('jk',f,2,0,100*v);k in(2,6) and (n('js',f,2,0,88*v),[n('surf',f,q*1.2,mid(p)+tr+12,62*v) for p in K.split()]);k==7 and n('js',f,2,0,52*v);n('jh' if k!=6 else 'jo',f,1.5,0,(48 if k%2==0 else 34)*v)
            hart and k in(0,3,6) and [n('dist',f,q*1.4,mid(p)+tr,44*v) for p in K.split()[:2]]
    def zug(i,f,l,von,bis,v=90): a,z=mid(von),mid(bis);k=max(2,int(abs(z-a)));[n(i,f+l*j/k,l/k*1.7,a+round((z-a)*j/k),v) for j in range(k+1)]
    def klang(f,v=108,p='G'):                                     # clank: hers and his on the same note
        n('tub',f,14,p+'4',v*.8);n('tub',f,14,p+'3',v*.8);n('tp',f,5,p+'4',v*.9);n('tb',f,5,p+'3',v*.9);n('jc',f,10,0,v*.5);n('jk',f,3,0,v);n('gl',f,8,p+'5',v*.6)
    def stich(f,ps='G2 D3 G3 Bb3 D4',v=100,l=5): ch('br',f,l,ps,v);n('tb',f,l,ps.split()[0],v*.8);n('jc',f,14,0,v*.55);n('jk',f,3,0,v)
    def zittern(i,a,e,p='D4',v=30,v2=60,s=1.4): m=mid(p);L=int((e-a)/s);[n(i,a+j*s,s*1.1,m+(j%2),v+(v2-v)*j/max(1,L)) for j in range(L)]
    def weg(f,v=90): zug('sl',f,6,'D4','D6',v*.8);zug('vc',f,6,'D4','D2',v*.9);n('jc',f,8,0,v*.6);n('whi',f,5,'A5',v*.4)     # pushed: hers goes up, his goes down
    def kreis(i,a,e,s,ps,v=60,v2=None,tr=0):
        L=[mid(p)+tr for p in ps.split()];f=a;j=0;v2=v if v2 is None else v2
        while f<e-1: x=s((f-a)/(e-a)) if callable(s) else s;n(i,f,x*1.1,L[j%len(L)],v+(v2-v)*(f-a)/(e-a));f+=x;j+=1
    # a bench
    abend(0,100,7.,.9);st('gt2',SIE,14,60,7.,56);st('bn',ER,14,60,7.,54);zug('fl',17,8,'D5','G5',44);zug('fl',27,9,'G5','A4',40);n('pz',38,3,'D3',60);n('bn',42,8,'G2',56);n('pz',44,3,'Bb4',44)
    f=58;[n('jr',f+8+i*2,2,0,30+3*i) for i in range(8)];zug('pic',f+8,8,'D5','D6',50);zug('pic',f+16,7,'D6','D5',46);n('xy',f+25,2,'G5',72);n('tri',f+26,10,0,50);[n('hp',f+28+i*1.4,6,p,56) for i,p in enumerate(('G4','Bb4','D5','G5'))];[n('pz',f+x,2,p,50) for x,p in((36,'G3'),(39,'Bb3'),(42,'C4'))];weg(f+46,84);[n('pz',f+x,2,p,50) for x,p in((49,'G4'),(52,'Bb4'))];weg(f+55,92);n('bn',f+62,6,'F#2',50)
    f=124;[n('clv',f+4+i*8,1,0,30) for i in range(3)];n('ob',f+4,12,'D5',40);n('bn',f+8,12,'Bb2',46);zittern('tr',f+20,f+44,'D4',14,86,1.4);zug('vn',f+30,14,'D6','G4',56);zug('vc',f+30,14,'G2','G3',70);klang(f+44,104);n('pz',f+53,3,'F#4',44);n('pz',f+56,3,'F#3',44);zittern('st',f+62,f+82,'C5',30,86,1.2);zittern('vc',f+62,f+82,'F#2',30,86,1.2);[n('tim',f+64+i*3,2,'D2',40+6*i) for i in range(6)];stich(f+82,'C3 F#3 A3 D4',92,3);zug('vn',f+89,5,'D6','G4',80);zug('vc',f+89,5,'G2','G3',84);klang(f+94,120);n('tu',f+101,9,'G1',70);n('ob',f+103,8,'C#5',44);n('gong',f+96,30,0,50)
    # somebody's woken up
    f=S2;n('cb',f,30,'G1',70);zittern('st',f+4,f+33,'Ab4',16,70,1.5);n('pz',f+16,3,'D5',70);n('xy',f+17,2,'D6',60);ch('tb' if 0 else 'hn',f+22,10,'G3 Db4',70);n('tu',f+22,10,'G1',84);stich(f+33,'Ab2 D3 Ab3 C4',100,3);zug('sl',f+34,11,'D6','G3',70)
    g=S2+46;n('timp',g+6,10,'G1',120);n('gong',g+6,30,0,90);stich(g+6,'G1 G2 D3 Ab3',114,6);[(n('tu',g+10+i*4.4,4,('G1','Ab1','Bb1','B1','C2','C#2','D2','Eb2','E2')[i],80+3*i),ch('hn',g+10+i*4.4,3,('G3 D4','Ab3 Eb4','Bb3 F4','B3 F#4','C4 G4','C#4 G#4','D4 A4','Eb4 Bb4','E4 B4')[i],64+4*i),n('timp',g+12.2+i*4.4,2,'G1',70+5*i),n('wb',g+11+i*4.4,1,0,60),n('clv',g+13+i*4.4,1,1 if 0 else 0,56)) for i in range(9)];zug('st',g+36,14,'G3','G5',80);ch('br',g+52,18,'G2 D3 Ab3 Db4 G4',122);ch('tb',g+52,18,'G2 Db3',110);ch('org2',g+52,18,'G2 D3 Ab3',96);n('tu',g+52,18,'G1',118);n('gong',g+52,30,0,100);zittern('timp',g+52,g+70,'G1',110,80,2.)
    g=S2+120;jagd(g,g+66,2.8,.85,0,0,0);zittern('st',g,g+40,'D5',50,86,1.3);zug('vc',g,38,'G3','G2',76);st('surf',SIE,g+8,g+40,2.8,80);klang(g+40,118);jagd(g+42,g+66,2.8,1.,16);zug('br' if 0 else 'tb',g+51,7,'D4','G2',100);stich(g+58,'Ab1 Ab2 D3',116,5);st('tp',SIE,g+42,g+66,2.8,88,0,16)
    # along the wharf
    f=S3;jagd(f,f+176,2.8,1.);st('surf',SIE,f,f+84,2.8,96);st('tp',SIE,f+44.8,f+84,2.8,84);st('bar',ER,f,f+84,2.8,92);[(n('xy',f+x,2,('D5','Eb5','F#5')[i],100),n('tu',f+x,4,'D2',100),n('js',f+x,3,0,110)) for i,x in enumerate((18,27,36))];[ch('hn',f+x,9,p,86) for x,p in((44.8,'G3 Bb3 D4'),(56,'Ab3 C4 Eb4'),(67.2,'Bb3 D4 F4'),(76,'A3 C4 F#4'))]
    g=f+84;st('dist',SIE,g,g+42,2.8,66,-1);st('tp',SIE,g+10,g+42,2.8,92,0,0);st('tb',ER,g+10,g+42,2.8,84);n('jc',g+10,8,0,80);stich(g+27,'D3 A3 C4',96,2);stich(g+34,'G2 Db3 G3',100,2);stich(g+42,'Ab2 D3 Ab3 C4',118,4);zug('sl',g+43,11,'D6','D4',84);klang(g+54,90,'D');kreis('org2',g+55,g+92,2.6,'G4 Bb4 D5 F#5 G5 F#5 D5 Bb4',76);kreis('pic',g+55,g+92,2.6,'G5 Bb5 D6 F#6 G6 F#6 D6 Bb5',50)
    g=f+176;zittern('st',g,g+16,'F#4',60,110,1.1);zug('tp',g+3,13,'D4','F#5',88);zug('tb',g+3,13,'D4','F#2',88);klang(g+16,126);n('gong',g+16,40,0,70)
    # together it's a different matter: major, and time stands still
    h=g+16;kreis('hp',h+2,h+16,1.4,'G3 B3 D4 G4 B4 D5 G5 D5 B4 G4 D4 B3',64);ch('sl',h+12,28,'G3 D4 B4 F#5',74);ch('ch',h+14,24,'G4 B4 D5 F#5',60);[(n('vib',h+x,8,p,64),n('cel',h+x,6,p[:-1]+str(int(p[-1])+1),56)) for x,p in((14,'D5'),(20,'F#5'),(26,'A5'),(31,'B5'))];n('ten',h+15,9,'G4',72);n('ten',h+24,14,'B4',76);n('bar',h+15,9,'G3',72);n('bar',h+24,14,'D3',76);kreis('st',h+36,h+58,1.1,'G4 B4 D5 G5 B5 G5 D5 B4',70,104);zittern('timp',h+36,h+58,'D2',50,100,1.8);zug('sl',h+46,12,'G6','G3',80)
    g=f+250;stich(g+4,'G2 D3 G3 B3',100,3);stich(g+6,'G2 D3 G3 B3 D4',100,3);[n('pz',g+x,2,p,56) for x,p in((12,'D4'),(15,'Bb3'))];zug('tb',g+20,22,'G1','D3',96);[n('timp',g+20+i*2.4*(1+.03*i),2,'G1',60+6*i) for i in range(8)];stich(g+42,'G1 Db3 G3',112,4);[(n('tu',g+46+i*3,3,mid('G1')+i,90),ch('hn',g+46+i*3,2.4,'%s3 %s4'%(('G','D') if i%2==0 else ('Ab','D')),80)) for i in range(7)];ch('br',g+72,14,'G2 D3 G3 Bb3 D4 G4',118);n('tu',g+72,14,'G1',110);n('gong',g+72,24,0,80);n('jc',g+72,14,0,90)
    # that ought to do it
    f=S4;kreis('st',f,f+36,lambda u:3.4-2.4*u,'G4 Bb4 D5 G5 D5 Bb4',60,110);kreis('bar',f,f+36,lambda u:6.8-4.8*u,'G3 D3 Bb2 D3',80,110);[n('jk',f+x,2,0,80+3*i) for i,x in enumerate((0,7,13,18.5,23.5,27.5,31,34))];zug('tp',f+36,5,'G4','D6',104);stich(f+41,'G2 D3 G3 B3 D4 G4',126,5);n('gong',f+41,24,0,70);[n('xy',f+47+i*3,2,p,60-6*i) for i,p in enumerate(('D5','B4','G4'))];zittern('tr',f+51,f+63,'D5',30,76,1.3);zug('sl',f+55,8,'G3','G5',70);n('timp',f+64,5,'D2',110);n('xy',f+64,3,'G5',104);klang(f+66,116);[n('tp',f+x,l,p,92) for x,l,p in((70,2,'D5'),(72,2,'G5'),(74,5,'B5'))];n('bar',f+74,5,'G2',90);zug('vc',f+72,8,'G2','G3',70);stich(f+80,'Ab2 D3 Ab3 B3',112,4);n('tu',f+85,6,'G1',80)
    g=f+92;zug('sl',g+2,6,'D4','C6',80);n('timp',g+9,8,'G1',124);stich(g+9,'G1 G2 Db3',122,5);n('bd',g+9,5,0,124);jagd(g+14,g+42,2.6,1.05,0);st('tp',SIE,g+16,g+42,2.6,96);st('tb',ER,g+16,g+42,2.6,92)
    stich(g+45,'D3 A3 D4 F#4',120,4);n('tub',g+45,10,'D5',90);stich(g+54,'C3 G3 C4 Eb4',120,4);n('tub',g+54,10,'C5',90);n('jk',g+42,2,0,90);n('jk',g+51,2,0,90);zug('st',g+60,5,'G3','G5',90);stich(g+65,'G2 D3 G3 B3 D4 G4',126,6);[n('tub',g+65,24,p,100) for p in('G4','D5','G5')];n('gl',g+65,20,'G6',90);[n('vib',g+66+i*1.,1.6,mid('G5')+(i%2),70-2.6*i) for i in range(22)]
    g=f+178;[n('xy',g+i*2,2,p,50) for i,p in enumerate(('G5','E5','Bb4','C#5'))];n('ten',g+2,8,'B4',66);n('bar',g+2,8,'G3',66);zittern('st',g+12,g+24,'Ab4',50,116,1.1);zug('vc',g+15,9,'G2','C#4',90);stich(g+24,'G2 Db3 G3 Bb3',122,3);stich(g+25.5,'Ab2 D3 Ab3 C4',122,5);[(ch('br',g+33+i*4,2.4,'G2 Db3 G3',96-3*i),n('tu',g+33+i*4,2.4,'G1',100)) for i in range(6)]
    # home, then
    g=f+236;[(n('timp',g+i*14.2,6,'G1',70),n('cb',g+i*14.2,12,('G1','F1','Eb1','D1')[i%4],70),n('gong',g+i*14.2,10,0,24)) for i in range(4)];ch('sl',g,44,'G3 Bb3 D4',44);[n('ob',g+x,l,p,64) for x,l,p in((2,10,'D5'),(13,6,'C5'),(20,6,'Bb4'),(27,14,'A4'))];[n('bn',g+x,l,p,60) for x,l,p in((2,10,'G2'),(13,6,'A2'),(20,6,'Bb2'),(27,14,'C3'))]
    g=f+280;zittern('vc',g,g+14,'D3',30,66,1.4);n('bn',g+16,9,'G2',50);n('vn',g+18,18,'D6',22);n('pz',g+24,3,'Bb4',50);n('pz',g+31,3,'D5',54);n('cel',g+36,8,'G5',70);n('tri',g+36,12,0,60);[n('pz',g+43+i*2,2,p,60) for i,p in enumerate(('G4','B4','D5','G5'))];[n('pzb',g+43+i*2,2,p,66) for i,p in enumerate(('G3','D3','B2','G2'))];n('pz',g+54,2,'B3',60);n('xy',g+57,3,'G5',76)
    # the other way round
    f=S5;zittern('st',f,f+44,'D4',30,104,1.3);zittern('tr',f,f+44,'A3',30,104,1.3);[(n('timp',f+x,4,p,90+6*i),ch('hn',f+x,8,c_,70+8*i),n('js',f+x,2,0,80)) for i,(x,p,c_) in enumerate(((8,'D2','D3 A3'),(20,'Eb2','Eb3 Bb3'),(32,'E2','E3 B3')))];[n('vc',f+i*2.2,2.6,mid('D2')+i,60+2*i) for i in range(20)];zug('sl',f+44,6,'D5','G6',90);klang(f+50,122)
    g=f+50;kreis('st',g,g+52,lambda u:2.6-1.8*u,'G4 B4 D5 G5 B5 G5 D5 B4',70,112);kreis('bar',g,g+52,lambda u:5.2-3.6*u,'G3 D3 B2 D3',80,112);kreis('org2',g+10,g+52,lambda u:2.6-1.8*u,'B4 D5 G5 B5 G5 D5',50,90);[n('jk',g+x,2,0,86+2*i) for i,x in enumerate([sum(6.4-.42*k for k in range(j)) for j in range(13)]) if x<52];st('tp',SIE,g+6,g+34,2.6,86,0,0,.95,0);st('tb',ER,g+6,g+34,2.6,86);zittern('timp',g+34,g+52,'D2',70,118,1.6);zug('tp',g+40,12,'D4','D6',96)
    g=f+102;stich(g+4,'G2 D3 G3 B3 D4',118,3);n('clv',g+9,1,0,30);n('timp',g+13,14,'G1',126);n('bd',g+13,8,0,126);n('gong',g+13,60,0,112);ch('br',g+13,14,'G2 D3 G3 B3 D4 G4 B4',126);ch('tb',g+13,14,'G2 D3',118);n('jc',g+13,30,0,120);zug('sl',g+14,16,'G4','G7',86);zug('vc',g+14,16,'G3','G1',96);zug('pic',g+16,18,'B7','B5',60)
    g=f+136;[n('pz',g+x,2,p,56) for x,p in((2,'D3'),(6,'F#3'),(10,'G3'),(13,'Ab3'),(16,'D3'))];n('bn',g+8,8,'G2',56);n('tu',g+20,6,'G1',90);[n(i_,g+20+j*1.1,2,0 if i_ in('js','wb','clv') else 'D2',90-3*j) for j in range(18) for i_ in(('js','wb','clv','timp')[j%4],)]
    g=f+174;n('whi',g,26,'G5',20);zug('pic',g,14,'G5','D7',60);zug('pic',g+14,15,'D7','G5',66);kreis('hp',g,g+29,1.5,'G4 B4 D5 G5 B5 D6 G6 D6 B5 G5 D5 B4',60);zittern('st',g+12,g+30,'D5',40,90,1.2);[n('tub',g+30,30,p,112) for p in('G4','B4','D5')];n('gl',g+30,20,'G6',90);stich(g+30,'G2 D3 G3 B3 D4 G4',120,8);[n('vib',g+36+i*2.7,3,p,64-2*i) for i,p in enumerate(('D6','B5','G5','D5','B4','G4','D4','B3'))];n('tu',g+60,5,'G2',80);ch('sl',g+62,22,'G3 B3 D4',40);n('bn',g+70,8,'G2',46)
    # applause
    f=S6;[n('wb',f+x,1,0,76) for x in(2,5,11,16,19,24,30,39)];n('tu',f+8,4,'G2',84);n('xy',f+14,2,'D5',70);n('pz',f+20,3,'G4',80);n('pz',f+27,3,'G3',80);n('timp',f+33,5,'G1',90);abend(f+36,f+118,7.,.85,4);[n('cl',f+x,l,p,50) for x,l,p in((40,5,'D5'),(46,6,'Bb4'))]
    g=f+54;zug('pic',g+2,7,'D5','D6',50);zug('pic',g+9,6,'D6','D5',46);n('xy',g+17,2,'G5',72);[n('hp',g+19+i*1.2,6,p,56) for i,p in enumerate(('G4','Bb4','D5','G5'))];n('pz',g+25,2,'G3',46);n('pz',g+28,2,'G4',46);n('bn',g+34,6,'F#2',46);n('pz',g+44,3,'Bb4',50);n('pz',g+47,3,'D4',50);zug('vn',g+50,16,'D6','G4',50);zug('vc',g+50,16,'G2','G3',62);klang(g+66,124);ch('br',g+66,10,'G3 B3 D4 G4',90);[n('hp',g+68+i*1.2,8,p,60) for i,p in enumerate(('G4','B4','D5','G5','B5'))];ch('sl',g+70,26,'G3 B3 D4',50);n('ten',g+72,9,'D5',66);n('bar',g+72,9,'B3',66);n('ten',g+82,10,'B4',60);n('bar',g+82,10,'G3',60)
    # and now they go the same way
    g=f+150;zittern('tr',g+6,g+14,'F#4',40,70,1.3);n('bn',g+18,7,'G2',56);q=5.2;W='D5 B4 r G4 A4 B4 r D5 C5 A4 r F#4 G4'.split();[(n('gt2',g+28+j*q,q*1.6,p,72),n('mt',g+28+j*q,q*.9,p,58),n('bar',g+28+j*q,q*.9,mid(p)-9 if p not in('G4','C5') else mid(p)-8,58)) for j,p in enumerate(W) if p!='r' and 28+j*q<98]
    for j in range(13):
        a=g+28+j*q;B_,K=(('G2','B3 D4 G4'),('G2','B3 D4 G4'),('D2','A3 C4 F#4'),('G2','B3 D4 G4'))[(j//4)%4];j%4 in(0,2) and n('ub',a,q*1.6,mid(B_)+(7 if j%4==2 else 0),80);j%4 in(1,3) and ch('gt',a,q*.9,K,46);n('shk',a,1.5,0,30);j%4==2 and n('slp',a,1,0,30)
    n('xy',g+43,2,'D4',70);n('xy',g+50,2,'G3',70);zug('fl',g+56,10,'D5','D6',50);zug('fl',g+66,10,'D6','G5',46);n('tub',g+76,20,'G5',96);n('tri',g+76,20,0,80);n('gl',g+76,14,'G6',80);ch('pz',g+92,5,'G3 B3 D4 G4',76);n('ub',g+92,6,'G2',90);b.save()
if __name__=='__main__': noten()
