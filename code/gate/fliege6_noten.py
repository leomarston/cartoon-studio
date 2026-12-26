"""fliege6_noten.py: the score for "One fly", 1547 pictures at 24. SF2=/path/GeneralUser-GS.sf2 python3 fliege6_noten.py -> fliege6_music.wav
The same tune as at night, but at noon it's lazy, on the train it's a polka, and round the mountain it goes in circles. She's a violin that can't keep still. The tongue's a trombone"""
import sys,os,math;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(mb=(10,-.1,1.1,.4),org2=(16,.1,.6,.25),br=(61,.1,.8,.3),fr=(35,.05,1.15,.12),ten=(66,.12,.95,.25),akk=(21,-.15,.75,.25),bj=(105,.2,.7,.2),stg=(25,.25,.8,.3),leier=(20,0.,.8,.3))
N=1547;S1,S2,S3,S4,S5,S6,S7,S8=0,156,353,513,651,961,1157,1329
TH='C5 r A4 F4 r G4 A4 r Bb4 r G4 E4 r F4 G4 r A4 r F4 D4 r E4 F4 r G4 r r Bb4 A4 G4 E4 r'.split()
AK=(('F2','A3 C4 D4'),('C2','Bb3 D4 E4'),('D2','F3 A3 C4'),('G2','F3 Bb3 E4'))
def o_(p,o): return p[:-1]+str(int(p[-1])+o)
def noten():
    b=Band('fliege6',N);n,seq,ch=b.n,b.seq,b.ch;mid=band.mid
    def th(i,a,e,q=7.,v=60,o=0,von=0,k=.95,tr=0,sw=.18,rueck=False):
        L=(TH*4)[von:];L=L[::-1] if rueck else L
        for j,p in enumerate(L):
            f=a+j*q+(q*sw if j%2 else 0)
            if f>=e-1: break
            if p!='r': m=2 if j+1<len(L) and L[j+1]=='r' else 1;n(i,f,min(q*m*k,e-f+3),mid(p)+12*o+tr,v+(5 if j%4==0 else 0))
    def faul(a,e,q=7.,v=1.,von=0):                                # too hot for anything
        for j in range(400):
            f=a+j*q
            if f>=e-1: break
            k=(j+von)%8;B_,K=AK[((j+von)//8)%4]
            if k in(0,3,6): n('ub',f,q*1.8,B_ if k!=3 else o_(B_,1),84*v)
            k in(2,5) and ch('gt',f,q*1.4,K,56*v);k in(2,5) and n('clv' if k==5 else 'shk',f,2,0,34*v);k%2==1 and n('shk',f+q*.1,1,0,24*v)
    def polka(a,e,q=3.2,v=1.,von=0,tr=0):
        for j in range(600):
            f=a+j*q
            if f>=e-1: break
            k=(j+von)%8;B_,K=AK[((j+von)//8)%4];k%4==0 and n('tu',f,q*1.6,mid(B_)+tr+(0 if k==0 else 7 if B_!='C2' else 7),92*v);k%4==0 and n('fr',f,q*1.6,mid(B_)+tr+(0 if k==0 else 7),80*v)
            if k%4==2: [n('akk',f,q*.9,mid(p)+tr,72*v) for p in K.split()];[n('bj',f,q*.9,mid(p)+tr+12,50*v) for p in K.split()];n('js',f,2,0,54*v)
            n('sn',f,1.5,0,(50 if k%4==0 else 24 if k%2 else 38)*v)
    def sie(a,e,b_='E5',v=54,w=5,st=1.,i='vn',v2=None):           # the fly
        m=mid(b_);L=int((e-a)/st);v2=v if v2 is None else v2;[n(i,a+j*st,st*1.15,m+int(round(w*math.sin(j*.23)*.6+w*.4*math.sin(j*.61)))+(j%2),v+(v2-v)*j/max(1,L)) for j in range(L)]
    def zug(i,f,l,von,bis,v=90):                                  # the tongue. all the way along
        a,z=mid(von),mid(bis);k=max(2,int(abs(z-a)));[n(i,f+l*j/k,l/k*1.7,a+round((z-a)*j/k),v) for j in range(k+1)]
    def stich(f,ps='F2 C3 F3 A3 C4',v=96,l=5): ch('br',f,l,ps,v);n('tb',f,l,ps.split()[0],v*.8);n('jc',f,14,0,v*.55);n('jk',f,3,0,v)
    def zittern(i,a,e,p='E4',v=30,v2=60,st=1.4): m=mid(p);L=int((e-a)/st);[n(i,a+j*st,st*1.1,m+(j%2),v+(v2-v)*j/max(1,L)) for j in range(L)]
    def kreis(i,a,e,st,ps,v=60,v2=None,tr=0):
        L=[mid(p)+tr for p in ps.split()];f=a;j=0;v2=v if v2 is None else v2
        while f<e-1: s=st((f-a)/(e-a)) if callable(st) else st;n(i,f,s*1.1,L[j%len(L)],v+(v2-v)*(f-a)/(e-a));f+=s;j+=1
    # noon. she's got time
    faul(0,70,7.,.9);th('mt',21,70,7.,54,0,3);sie(0,29,'E5',30,5,1.,'vn',62);n('pz',30,3,'C5',60);zittern('tr',36,45,'E4',20,50);n('bn',46,6,'F2',90);n('tu',46,5,'F1',84);n('whi',46,5,'C5',50);sie(52,70,'G5',56,5,1.,'vn',36)
    faul(70,96,7.,.8,10);[n('pz',70+i*4.3,3,p,54) for i,p in enumerate(('F4','G4','A4','Bb4','C5','D5'))];zug('sl',94,4,'F4','F5',60);n('xy',97,2,'C6',70);n('tri',103,14,0,50)
    [n('vib',103+i*1.6,3,p,40-.4*i) for i,p in enumerate(('F5','C5','A5','C5')*8)];faul(105,156,7.,.8,3);th('cl',119,156,7.,56,0,16);sie(114,156,'E5',26,5,1.,'vn',58);n('pz',126,3,'B4',70)
    # he can't not
    f=S2;sie(f,f+11,'F5',58,5);n('pz',f+12,3,'E5',66);n('pz',f+16,3,'Bb3',60);zittern('tr',f+17,f+49,'E4',16,86,1.4);zittern('vc',f+28,f+49,'Bb2',30,84,1.4);[n('clv',f+20+i*6,1,0,40+5*i) for i in range(5)];n('pz',f+30,3,'F#4',50)
    zug('tb',f+49,3,'F2','F4',110);stich(f+51,'E3 Bb3 D4 G#4',84,3);zug('tb',f+53,4,'F4','F2',100);stich(f+57,'F2 C3 F3',110,4);n('bn',f+64,4,'C3',56);n('bn',f+70,8,'F2',60);n('pz',f+71,3,'A4',46);zug('cl',f+77,4,'C4','A4',56);n('xy',f+81,2,'E6',80);n('jk',f+84,3,0,80);n('pz',f+86,3,'C4',70);n('pz',f+90,3,'F3',64);sie(f+88,f+106,'F5',30,5,1.,'vn',50)
    for i,(x,h,l) in enumerate(((106,9,21),(127,9,18),(145,9,18))):
        g=f+x;o=i*2;zug('tb',g-1,3,('F2','G2','A2')[i],('F4','G4','A4')[i],112);n('pz',g+3,3,('C5','D5','E5')[i],70);zug('tb',g+5,3.5,('F4','G4','A4')[i],('F2','G2','A2')[i],104);stich(g+h,('F2 C3 F3 A3 C4','G2 D3 G3 B3 D4','A2 E3 A3 C#4 E4')[i],112,5);n(('tub','gong','tim')[i],g+h,12,'F4' if i!=1 else 0,80);i<2 and zittern('st',g+h+2,g+l,('E4','F#4')[i],60,40,1.2)
    f=S2+163;[n('clv',f+i*6,1,0,46) for i in range(6)];n('bn',f+3,5,'F3',56);n('bn',f+10,9,'E3',56);ch('vib',f+22,12,'E4 Bb4 D5',40);n('ob',f+22,9,'A4',40)
    # the string
    f=S3;polka(f+3,f+33,3.2,.8);kreis('cl',f+4,f+33,1.6,'F4 A4 C5 F5 C5 A4 G4 Bb4 E5 G5 E5 Bb4',70,86);zug('st',f+30,4,'C4','C6',70);stich(f+34,'G2 D3 F3 B3',100,4);zug('tu',f+35,7,'G2','G1',84);n('pz',f+43,3,'E5',70);n('gl',f+45,10,'C6',60);[n('cel',f+44+i*2.2,3,p,56) for i,p in enumerate(('G5','C6','E6'))];n('mt',f+50,6,'F4',50)
    f=S3+56;ch('br',f,4,'F3 A3 C4',60);[n('tp',f+x,l,p,82) for p,x,l in(('C5',0,3),('F5',3,3),('A5',6,8))];polka(f+8,f+56,2.8,1.,0);th('tp',f+8,f+56,2.8,78,0,0,.9);th('fl',f+8,f+56,2.8,60,1);sie(f+40,f+56,'F5',44,5,1.,'vn',80);zittern('tr',f+36,f+56,'B3',40,90,1.3)
    f=S3+112;zittern('st',f,f+14,'G4',50,104,1.2);zittern('tr',f,f+14,'C#4',50,104,1.2);[n('tim',f+i*2,2,'F#2',50+7*i) for i in range(7)];n('pz',f+15,2,'E6',110);n('stk',f+15,3,'E5',100);zug('tb',f+16,5,'F2','B4',116);zug('sl',f+16,6,'F4','B5',70)
    f=S3+134;stich(f+3,'F2 B2 F3 A3 C#4 E4',120,7);sie(f+4,f+9,'A5',70,4);n('pz',f+13,3,'C5',50);n('pz',f+18,3,'B4',50);n('bn',f+20,5,'Bb2',56)
    # how long
    f=S4;[n('tbf',f+i*2.7,3.6,mid('F2')+i,46+i) for i in range(17)];[n('pz',f+2+i*2.7,2,mid('F3')+i,42) for i in range(16)];[n('tu',f+14+i*5,4,('C2','C#2')[i%2],70) for i in range(4)]
    n('pz',f+44,4,'A5',100);n('hp',f+44,20,'A3',90);zittern('vn',f+46,f+74,'A5',16,50,1.3);[n('wb',f+x,1,1,60) for x in(52,60)];n('pz',f+60,4,'D#4',56);zug('st',f+66,8,'A3','A5',80)
    g=S4+74;stich(g,'F2 B2 F3 G#3 D4',108,4);zittern('st',g+2,g+33,'F4',50,112,1.2);zittern('tr',g+2,g+33,'B3',50,112,1.2);[n('tim',g+4+i*3.6*(1-.03*i),3,mid('F2')+(i%2)*1,56+6*i) for i in range(10)];[n('vc',g+4+i*2.4,2.6,mid('F2')+i,60+4*i) for i in range(12)];n('jc',g+34,10,0,110);stich(g+34,'C3 F3 B3 E4',116,3);zug('pic',g+34,5,'C5','C7',90)
    g=S4+111;n('vn',g+4,20,'C6',20);n('pz',g+14,3,'E4',50);n('pz',g+17,3,'C4',50);n('clv',g+22,1,0,40)
    # off we go
    f=S5;polka(f,f+50,3.2,.62,0,-3);th('pz',f,f+50,3.2,70,-1,0,.9,-3);th('bn',f,f+50,3.2,66,-1,0,.9,-3);n('gong',f,20,0,50);sie(f+24,f+34,'C5',30,3)
    g=S5+50;stich(g,'F2 C3 F3 A3 C4 F4',100,4);polka(g,g+72,3.2,1.);th('tp',g,g+72,3.2,92);th('st',g,g+72,3.2,70,1);th('ten',g,g+72,3.2,64,0);n('xy',g+27,3,'C6',90);n('jk',g+27,3,0,110);zug('fl',g+27,8,'C5','C6',66);zug('fl',g+36,6,'C6','F5',56);n('jc',g+28,10,0,60);n('tu',g+44,4,'C2',90);n('cui',g+44,3,3,60)
    g=S5+122;n('jc',g,20,0,90);ch('hn',g,30,'D3 F3 A3 D4',86);[(n('vc',g+i*10.6,10,p,84),n('tu',g+i*10.6,9,q_,76)) for i,(p,q_) in enumerate((('D3','D2'),('C3','C2'),('Bb2','Bb1'),('A2','A1'),('G2','G1'),('C3','C2')))];kreis('sl',g,g+64,1.77,'D5 A4 F4 A4 D5 F5',52);kreis('hp',g,g+64,1.77,'D4 F4 A4 D5 A4 F4',62);[n('hn',g+x,l,p,88) for p,x,l in(('A4',2,14),('D5',16,10),('C5',26,7),('A4',38,10),('Bb4',48,7),('C5',55,9))];[n('tp',g+x,l,p,60) for p,x,l in(('A4',2,14),('D5',16,10),('C5',26,7),('A4',38,10),('Bb4',48,7),('C5',55,9))];stich(g+34,'F#2 C3 F#3 A3',112,4);[n('tim',g+35+i*1.6,2,mid('A2')-i,90-6*i) for i in range(8)]
    g=S5+186                                                      # a waltz, for people who can afford one
    for j in range(5): f=g+j*9.;B_,K=AK[(0,1,0,3,1)[j]];n('ub',f,8,B_,86);[ch('stg',f+3*k,2.6,K,56) for k in(1,2)];n('tri',f,6,0,26)
    [n('vib',g+x,l,p,72) for p,x,l in(('C5',0,8),('A4',9,5),('F4',15,3),('G4',18,8),('E4',27,3),('F4',30,3),('G4',33,3),('A4',36,4))];[n('stg',g+x+k*1.1,1.2,mid(p)+12,46) for p,x,l in(('C5',0,8),('A4',9,5),('F4',15,3),('G4',18,8),('E4',27,3),('F4',30,3),('G4',33,3),('A4',36,4)) for k in range(int(l/1.1))];n('xy',g+20,3,'F5',70)
    g=S5+226;sie(g,g+12,'E5',36,4,1.2,'vn',66);[n('pz',g+x,2,p,50) for x,p in((0,'E4'),(4,'F4'),(8,'E4'),(12,'F4'))];zittern('tr',g+8,g+22,'D#4',30,84,1.3);[n('tu',g+9+i*3,2.5,('E2','F2')[i%2],64) for i in range(4)];zug('cl',g+18,4,'C4','C5',60);stich(g+24,'F2 B2 E3 G#3 D4',124,4);n('stk',g+24,3,'E4',90);sie(g+25,g+38,'A5',84,5,1.,'vn',44);zug('tu',g+26,8,'E3','E2',84)
    g=S5+264;[n('xy',g+i*1.2,1.4,mid('C4')+(0,4,7,12,16,19,24,19,16,12,7,4)[i%12]+i//12*2,58) for i in range(26)];[n('st',g+i*1.2,1.4,mid('C4')+(0,4,7,12,16,19,24,19,16,12,7,4)[i%12]+i//12*2,56) for i in range(26)]
    for i,x in enumerate((31,35,39)): zug('sl',g+x,4,('C5','D5','E5')[i],('G5','A5','B5')[i],70);n('jk',g+x+9 if 0 else g+x+7,3,0,100);n('tim',g+x+7,4,('F2','G2','A2')[i],100)
    # in circles
    f=S6
    for i,(a,l,tr) in enumerate(((0,34,0),(34,34,2),(68,34,4),(102,10,6))):
        g=f+a;kreis('st',g,g+l,34/18.,'F4 A4 C5 F5 C5 A4',60+10*i,None,tr);kreis('cl',g,g+l,34/18.,'A4 C5 F5 A5 F5 C5',50+10*i,None,tr);[n('tu',g+k*34/6.,4,mid('F2')+tr+(0 if k%2==0 else 7),84+4*i) for k in range(6 if l>30 else 2)];[n('sn',g+k*34/12.,1.5,0,34+8*i+(14 if k%4==0 else 0)) for k in range(12 if l>30 else 3)];th('hn',g,g+l,34/9.,72+8*i,0,(0,8,16,24)[i],.95,tr);n('jc',g,16,0,50+14*i)
        i>0 and n('gong',g+2,12,0,40)
    n('orgel' if 0 else 'bn',f+37,6,'F2',84);n('tu',f+66,6,'B1',90);sie(f,f+110,'E6',16,5,1.5,'vn',30)
    g=f+112;zug('tb',g,10,'F4','F2',96);kreis('st',g,g+10,1.,'C6 A5 F5 E5 D5 C5 Bb4 A4 G4 F4',80);stich(g+12,'F2 C3 F3 A3 C4',118,5);n('tu',g+14,6,'F1',90);n('clv',g+20,1,0,40);[n('pz',g+x,2,p,50) for x,p in((28,'F4'),(36,'E4'))];zittern('tr',g+36,g+44,'E4',16,36,1.5)
    g=f+156;[n('cel',g+i*3,5,p,64) for i,p in enumerate(('F5','C6','A5'))];ch('vib',g,10,'F4 C5',40);g=f+167;[n('tu',g+i*3.4,5,p,80) for i,p in enumerate(('F2','C3','A2'))];ch('org2',g,12,'F2 C3 F3',50);ch('hn',g,12,'F3 C4',56);g=f+180;zittern('st',g,g+6,'B4',40,70,1.2);stich(g+6,'E3 Bb3 D4 G#4 C#5',104,8);n('xy',g+6,2,'B5',90)
    # pull
    f=S7;zittern('tr',f,f+18,'E4',30,96,1.3);[n('vc',f+i*1.8,2.2,mid('C3')+i,50+4*i) for i in range(10)];n('pz',f+18,3,'C6',110);zug('tb',f+18,6,'C4','C2',100)
    g=f+26;ST=lambda u:4.6-3.6*min(1.,u*1.25);kreis('leier',g,g+72,ST,'F4 A4 C5 F5 C5 A4',50,96);kreis('akk',g+4,g+72,ST,'A4 C5 F5 A5 F5 C5',50,90);kreis('st',g+20,g+72,lambda u:2.6-1.6*u,'F5 A5 C6 A5',40,92,2);[n('tim',g+x,3,('F2','C2')[i%2],70+3*i) for i,x in enumerate([sum(9.-.55*k for k in range(j)) for j in range(13)]) if x<72];[n('tu',g+x,4,('F2','C2')[i%2],80) for i,x in enumerate([sum(9.-.55*k for k in range(j)) for j in range(13)]) if x<72];zittern('sn' if 0 else 'tr',g+40,g+72,'E5',40,90,1.);n('gong',g+22,30,0,60);n('jc',g+50,20,0,90);zug('whi',g+66,9,'C5','C7',84);stich(g+66,'F2 C3 F3 A3 C4 F4',116,6)
    g=f+102;polka(g,g+44,2.7,1.05);th('tp',g,g+44,2.7,88);th('fl',g,g+44,2.7,66,1);[(n('jk',g+h,3,0,116),n('xy',g+h,2,p,96),zug('fl',g+h,8,'C5','C6',60)) for h,p in((7,'C6'),(17,'D6'),(29,'E6'))];zug('tb',g+38,6,'C2','C4',100);stich(g+44,'G2 D3 F3 B3',120,4);zug('st',g+45,10,'G5','G4',74);n('stk',g+52,3,'C5',90);n('tim',g+56,8,'F1',120);n('bd',g+56,5,0,120);stich(g+56,'F1 C2 F2 A2',110,4)
    zug('whi',g+61,7,'C6','E5',60);n('bd',g+68,6,0,110);n('gong',g+68,20,0,50);n('tim',g+68,8,'F1',90)
    # the wrong way round
    f=S8;kreis('leier',f+2,f+40,lambda u:1.6+5.2*u*u,'F5 C5 A4 F4 A4 C5',70,46);kreis('akk',f+2,f+40,lambda u:1.6+5.2*u*u,'A5 F5 C5 A4 C5 F5',50,30);n('tu',f+42,8,'F2',70);n('tu',f+50,10,'E2',60);[n('mt',f+x,l,p,56) for x,l,p in((44,4,'A4'),(48,4,'Ab4'),(52,12,'G4'))]
    g=f+66;n('vn',g,16,'C6',18);sie(g,g+15,'E5',30,5,1.,'vn',60);n('pz',g+16,3,'E5',64);n('pz',g+19,3,'B3',70);zittern('tr',g+20,g+46,'E4',16,100,1.35);zittern('vc',g+28,g+46,'Bb2',30,100,1.35);[n('clv',g+22+i*4.4,1,0,40+7*i) for i in range(6)];n('pz',g+46,3,'F4',60);n('bn',g+54,7,'F2',56)
    ch('sl',g+54,26,'A3 C4 F4',44);[(n('ob',g+x,l,p,60),n('hp',g+x,8,o_(p,-1),46)) for p,x,l in(('C5',55,6),('A4',61,4),('F4',65,8))];sie(g+66,g+76,'F5',50,5,1.,'vn',34)
    g=f+142;faul(g,g+20,7.,.6);[n('ob',g+x,l,p,54) for p,x,l in(('G4',0,6),('A4',6,8))];sie(g,g+12,'D5',44,6,1.,'vn',100);n('pz',g+12,3,'C5',90);n('pz',g+14,3,'E4',56);n('pz',g+22,3,'B3',70);zittern('st',g+22,g+43,'E4',24,112,1.2);zittern('tr',g+28,g+43,'Bb3',30,112,1.2);stich(g+28,'E3 Bb3 D4 G#4',70,2);[n('tim',g+30+i*2,2,'E2',60+7*i) for i in range(7)];zug('sl',g+34,9,'E4','E6',80)
    zug('tb',g+42,3,'F2','F4',118);stich(g+44,'F2 B2 E3 G#3 D4',124,4);n('tu',g+45,5,'F1',104);zug('tb',g+50,9,'F4','F1',112);zug('sl',g+50,9,'F5','F3',80);n('tu',g+59,4,'F1',100)
    sie(g+64,g+69,'E5',34,2,1.2);sie(g+70,g+73,'E5',40,2,1.2);ch('pz',g+75.4,3,'F3 A3 C4 F4',70);b.save()
if __name__=='__main__': noten()
