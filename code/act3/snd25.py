"""OVERDUE 9. she has a waltz: celesta, glass, strings, E minor. he has six notes and a xylophone, and he is never quite in her key. at the end somebody moves over: it's the same waltz, and it is in major"""
import sys,math
s0=open('/home/claude/show/act3/snd17.py').read(); i=s0.index('\ndef music():'); pre=s0[:i+1].replace("'od1.py'","'od9.py'").replace("Band('od1'","Band('od9'"); exec(pre)
MJR={'G':'G#','C':'C#','D':'D#','F':'F#'}
mjr=lambda p:MJR.get(p[:-1],p[:-1])+p[-1]
QT=((0,2,'E6'),(2,1,'D#6'),(3,2,'B5'),(5,1,'G5'),(6,1.4,'F#5'),(7.5,.5,'G5'),(8,1,'A5'),(9,2.8,'B5'),(12,2,'C6'),(14,1,'B5'),(15,2,'A5'),(17,1,'E5'),(18,1,'F#5'),(19,1,'A5'),(20,1,'D#5'),(21,2.8,'E5')); QB=(('E2','G3 B3 E4'),('E2','G3 B3 E4'),('B2','F#3 A3 D#4'),('G2','G3 B3 E4'),('A2','A3 C4 E4'),('A2','A3 C4 E4'),('B2','F#3 A3 D#4'),('E2','G3 B3 E4'))
def qw(f0,bt,l,v=56,q0=0,q1=24,maj=0,bs='pzb',ac='hp',vc=40,f1=None,st=.95,pad=None,k=0):
    """hers"""
    f1=f1 or f0+(q1-q0)*bt+bt; m=(lambda p:mjr(p)) if maj else (lambda p:p)
    for t,d,p in QT:
        f=f0+(t-q0)*bt
        if q0<=t<q1 and f<f1-1: [n(i,f,min(d*bt*st,f1-f),up(m(p),o+k),v+w) for i,o,w in l]
    for j,(b0,c) in enumerate(QB):
        for z in range(3):
            q=j*3+z; f=f0+(q-q0)*bt
            if q0<=q<q1 and f<f1-1.5: (bs and n(bs,f,bt*.9,up(m(b0),k),vc+8)) if z==0 else (ac and ch(ac,f,bt*.8,' '.join(up(m(x),k) for x in c.split()),vc-4))
        if pad and q0<=j*3<q1 and f0+(j*3-q0)*bt<f1-3: ch(pad,f0+(j*3-q0)*bt,min(3*bt*.98,f1-f0-(j*3-q0)*bt),' '.join(up(m(x),k) for x in c.split()),vc-12)
ST9='B5 G#5 B5 G#5 C#6 B5 G#5 r A5 F#5 A5 F#5 B5 A5 F#5 r B5 G#5 B5 G#5 E6 D#6 C#6 B5 A5 C#6 B5 A5 G#5 F#5 E5 r'.split(); SC9=(('E2','G#3 B3 E4'),('E2','G#3 B3 E4'),('B2','F#3 A3 D#4'),('B2','F#3 A3 D#4'),('E2','G#3 B3 E4'),('E2','G#3 B3 E4'),('B2','F#3 A3 D#4'),('E2','G#3 B3 E4'))
SL=(('xy',0,0),('pic',0,-12))
def sun(f0,b8,l=SL,v=58,q0=0,q1=32,k=0,bs='pzb',ac='pz',vc=42,f1=None,w=0,leg=.8,dr=0):
    """his. six notes, and he likes all of them. w: he has learned to waltz"""
    f1=f1 or f0+(q1-q0)*b8+b8; T=lambda q:((q//2)*2+(q%2)*(1.34 if w else 1.)); q=q0
    while q<q1:
        f=f0+(T(q)-T(q0))*b8
        if f>=f1-1.2: break
        p=ST9[q%32]; c=SC9[(q%32)//4]; z=q%4; d=b8*((1.34 if q%2==0 else .66) if w else 1.)
        if p!='r': [n(i,f,d*leg,up(p,o+k),v+x+(4 if z==0 else 0)) for i,o,x in l]
        if bs and z==0: n(bs,f,b8*1.6,up(c[0],k),vc+8)
        if ac and z in((2,) if not w else (2,3)): ch(ac,f,b8*.8,' '.join(up(x,k) for x in c[1].split()),vc)
        if dr: n('sn',f,1.6,0,dr-(0 if z==0 else 12)); z==0 and n('bd',f,3,0,dr+6)
        q+=1
def slide(f0,f1,a,k,l=(('bcl',0,0),),v=56):
    """something that sticks. from a, k semitones, on the way from f0 to f1"""
    N_=max(2,int((f1-f0)/1.5)); [[n(i,f0+j*(f1-f0)/N_,(f1-f0)/N_*1.15,up(a,o+int(round(k*j/(N_-1.)))),v+w) for i,o,w in l] for j in range(N_)]
def ice(f0,v=60,k=0,i=('gl','cel'),st=1.2,ps='E6 A#6 D#6 G6 B5 F#6 C6 E6'): [n(x,f0+j*st,10,up(p,k),v-j*2-(8 if x=='cel' else 0)) for x in i for j,p in enumerate(ps.split())]
def music():
    # bless you
    a=A['s1']; SNZ,PL,OPN=56,92,132; night(a+2,a+SNZ-16,11.,54,(('cl',0,0),),0,0); [n('pz',a+SNZ-16+q*5,3,p,46+4*q) for q,p in enumerate(('E4','F4','F#4'))]; hit(a+SNZ,'E3 A#3 E4',74,2); [n('xy',a+SNZ+2+q*1.5,1.6,p,60-q) for q,p in enumerate('B5 G#5 C#6 E6 D#6 G#6 B6'.split())]; [n('pz',a+SNZ+18+q*6,3,p,44) for q,p in enumerate(('B4','A#4'))]; n('bn',a+PL,6,'E3',50); n('bn',a+PL+8,12,'D#3',50); ch('tr',a+PL+16,OPN-PL-18,'E4 F4',38)
    hit(a+OPN,'E3 B3 E4 A#4',70,3); [n('hp',a+OPN+k*1.4,14,p,60) for k,p in enumerate('E3 B3 E4 F#4 A#4 D#5 E5 F#5 B5 D#6 E6'.split())]; ice(a+OPN+4,58); qw(a+OPN+16,6.6,(('cel',0,0),('gl',0,-10)),52,0,12,0,None,'hp',34,a+231); ch('tr',a+OPN+20,70,'E4 G4 B4',30)
    # page nineteen
    a=A['s2']; WK,TN,GO=34,66,128; qw(a+2,7.6,(('cel',0,0),),46,12,18,0,None,'hp',32,a+WK-4); [n('xy',a+WK+q*3,3,p,56) for q,p in enumerate(('B5','E6'))]; sun(a+TN,4.6,SL,58,0,13,1,'pzb','pz',42,a+GO-2); [n('ww' if 0 else 'fl',a+GO+k*1.2,1.4,up('E5',k),54+k) for k in range(20)]; [n('st',a+GO+k*1.2,1.3,up('E4',k),50+k) for k in range(34)]; ch('tr',a+GO+4,42,'E4 A#4 D5',46); ice(a+GO+24,60)
    # enter a queen. from behind
    a=A['s3']; TRN,FACE,LGH,SEE=74,92,118,196; n('cym',a+1,30,0,56); qw(a+4,5.6,(('hn',-12,4),('tp',-12,0),('vn',0,-4)),70,0,12,0,'tu','sl',52,a+TRN-1,pad='sl'); [n('tim',a+4+q*16.8,4,p,64) for q,p in enumerate(('E2','E2','B2','E2'))]; [n('hp',a+TRN+k*1.2,8,p,56) for k,p in enumerate('B4 E5 G5 B5 E6 G6 B6'.split())]; hit(a+FACE-2,'E3 B3 E4',56,2)
    slide(a+FACE+4,a+FACE+16,'B4',-7,(('bcl',0,0),('bn',-12,0)),58); n('bn',a+FACE+18,8,'D#3',46); [(n('xy',a+LGH+4+q*7,3,p,44),n('bn',a+LGH+4+q*7,4,('E3','F3')[q%2],44)) for q,p in enumerate('B4 C5 B4 C5 B4 C5 B4 C5 B4 C5'.split())]; ch('tr',a+SEE,40,'E4 F4 A#4',38); [n('pz',a+SEE+4+q*10,3,p,46) for q,p in enumerate(('E4','D#4','D4','C#4','C4','B3'))]
    # the mirror
    a=A['s4']; GRW,LKN,TCH,SCR=22,54,86,150; ice(a+GRW,62,-5); [n('hp',a+GRW+k*2,12,up('B3',k*2),46) for k in range(9)]; qw(a+GRW+20,6.8,(('cel',0,0),('vn',0,-8)),48,0,6,0,None,'hp',32,a+TCH+4); [n('cel',a+TCH+6+q*9,8,p,48) for q,p in enumerate(('B5','A#5','A5','G#5'))]; ch('tr',a+TCH,SCR-TCH-2,'E4 F4 A#4 B4',42); [n('tim',a+TCH+14+k*2,2,'E2',26+1.4*k) for k in range(25)]; [n('st',a+SCR-16+k*1.2,1.2,up('E4',k),52+2*k) for k in range(13)]
    hit(a+SCR,'E1 E2 B2 F3 A#3 D#4 A4',122,10); n('cym',a+SCR,40,0,90); ch('tp',a+SCR,30,'A#4 D#5 A5',80); ch('hn',a+SCR,34,'E3 A#3 D4',84); [n('tim',a+SCR+k*2,2,'E2',88-k) for k in range(22)]; [n('gl',a+SCR+2+k*1.6,8,up('E7',-((k*5)%17)),64-k) for k in range(24)]; ch('tr',a+SCR+30,64,'E4 A#4 D5',38)
    # good morning
    a=A['s5']; UP,DR,TRN,SNG,NO=30,78,104,128,164; [n('bn',a+4+q*7,5,p,50) for q,p in enumerate(('E3','D#3','E3','D#3'))]; sun(a+UP,5.2,(('xy',0,0),('pic',0,-10),('acc',-12,-10)),56,0,9,1,'pzb','pz',42,a+DR-1); n('pz',a+DR+9,3,'A#4',58); n('wb',a+DR+18,2,1,50); [n('bn',a+DR+20+q*5,4,p,46) for q,p in enumerate(('E3','D#3'))]; slide(a+TRN,a+TRN+12,'E3',5,(('bcl',0,0),),46)
    sun(a+SNG-6,5.4,(('vn',0,-4),('cl',-12,-2),('gl',0,-6)),54,16,24,1,'pzb','hp',40,a+NO-1); hit(a+NO,'E3 A#3 D#4 A4',98,3); [n('xy',a+NO+4+q*1.6,1.6,up('E6',-q*2),56-q) for q in range(9)]; ch('tr',a+NO+10,30,'E4 F4',38)
    # one. two. three
    a=A['s6']; HIT,LND,GLW,OUT=18,40,62,86; [n('st',a+2+k,1.2,up('E4',k),60+2*k) for k in range(12)]; hit(a+12,'E4 A#4 D#5 E5',88,2); ice(a+HIT,70); hit(a+LND,'E2 B2',94,3); [n('hps' if 0 else 'cl',a+LND+6+q*4,3,p,56) for q,p in enumerate(('B4','C5','B4','G4'))]; sun(a+GLW,4.4,(('cel',0,0),),50,0,5,1,None,None,40,a+OUT-3); [n('fl',a+OUT-3+k*.9,1,up('E5',k),58) for k in range(9)]; sun(a+OUT+4,4.,SL,60,4,8,1,'pzb',None,42)
    a=A['s6']+104; INH,BLW,GONE,BCK=0,16,44,66; [n('st',a+k*1.3,1.3,up('E4',k),48+2*k) for k in range(11)]; [(n('st',a+BLW+k*1.2,1.2,('E5','A#5','D5','G#5')[k%4],70-k*.8),n('fl',a+BLW+k*1.2,1.2,('E6','A#5','D6','G#5')[k%4],62-k*.8)) for k in range(24)]; ch('tr',a+BLW,28,'E4 A#4 D5',62); [n('xy',a+BLW+8+k*1.7,1.8,up('E6',-k),52-k*1.6) for k in range(14)]; [n('cl',a+GONE+6+q*4.4,3.6,p,52) for q,p in enumerate(('E4','G4','B4','E5'))]; sun(a+BCK+6,4.6,SL,58,0,6,1,'pzb','pz',40)
    a=A['s6']+204; TK,SN,HOP,BST=10,26,34,78; [n('pz',a+2+q*5,3,up('E4',q),52) for q in range(4)]; hit(a+SN,'E2 B2 E3',100,2); n('slb',a+SN,5,0,80); sun(a+HOP,3.7,(('bn',-24,0),('bcl',-12,0)),58,0,12,1,None,None,40,a+BST-1); [n('sn',a+HOP+8+k*1.5,1.5,0,20+1.7*k) for k in range(24)]; ch('tr',a+HOP+10,BST-HOP-10,'E3 A#3 E4',44); hit(a+BST,'E3 B3 E4 G#4 C#5',104,4); n('cym',a+BST,20,0,66); sun(a+BST+5,3.6,(('xy',0,0),('pic',0,-4),('tp',-12,-6)),66,16,24,1,'tu','acc',50,a+113)
    # away
    def flee(a,f1,k=0,v=70,b=2.05):
        j=0
        while a+j*b<f1-1: n('st',a+j*b,b*1.02,up(('E5','B4','G4','B4','E5','C5','A4','C5','D#5','B4','F#4','B4','E5','B4','G4','B4')[j%16],k),v-10+7*(j%4==0)); j%4==0 and n('pzb',a+j*b,3,up(('E2','A2','B2','E2')[(j//4)%4],k),v-8); j%2==0 and n('hh' if 0 else 'sn',a+j*b,1.5,0,24); j+=1
    a=A['s7']; HIT=74; n('cym',a,16,0,60); flee(a+1,a+195,0); sun(a+8,4.1,(('tp',0,0),('xy',0,0),('pic',0,-6)),68,0,16,1,None,'acc',48,a+HIT-2); [n('fl',a+HIT-11+k*.9,1,up('E5',int(12*math.sin(math.pi*k/11.))),60) for k in range(12)]; hit(a+HIT,'E3 A#3',84,2); n('wb',a+HIT+3,3,0,60); sun(a+HIT+26,4.1,(('tp',0,0),('xy',0,2),('pic',0,-4)),70,16,40,1,None,'acc',50,a+195); [n('tim',a+126+k*2,2,'E2',20+1.6*k) for k in range(34)]
    a=A['s8']; LK9,SEE,CAT=74,92,168; flee(a+1,a+CAT,0,66); night(a+1,a+LK9-2,8.2,64,(('cl',0,4),('mar',12,-10)),0,0); [n('tim',a+20+k*2,2,'E2',24+.7*k) for k in range(74)]; slide(a+LK9,a+LK9+10,'E4',-4,(('cl',0,0),),54); hit(a+SEE,'E2 F3 B3 E4',98,3); [ (ch('tb',a+SEE+4+q*13,11,c,62+5*q),ch('hn',a+SEE+4+q*13,11,' '.join(up(x,12) for x in c.split()),58+5*q)) for q,c in enumerate(('E2 B2','F2 C3','F#2 C#3','G2 D3','G#2 D#3'))]; hit(a+CAT+4,'E1 E2 B2 F3 A#3',122,8); n('cym',a+CAT+4,34,0,88); ch('tr',a+CAT+6,28,'E3 A#3 E4',64)
    # there she is
    a=A['s9']; CAT,GRL,SEE,SOF,BAG,ERA=22,46,82,118,156,192; [n('cel',a+3+k*4,8,p,36) for k,p in enumerate(('E6','B5','F#5'))]; n('pz',a+CAT,3,'E5',58); n('pz',a+CAT+7,3,'B4',50); hit(a+GRL,'E3 B3',56,2); n('ob',a+GRL+13,3,'E5',50); qw(a+SEE-8,9.2,(('vc',-24,6),('ob',-12,-8)),54,0,9,0,None,'hp',32,a+BAG+4,pad='sl'); [n('cel',a+SEE+q*18,8,p,34) for q,p in enumerate(('B6','A6','F#6','E6'))]; [n('cl',a+BAG+6+q*7,6,p,48) for q,p in enumerate(('E4','F#4','G#4','B4'))]; n('gl',a+ERA+4,18,'E6',62); [n('pz',a+ERA+4+q*3,3,p,54) for q,p in enumerate(('E5','G#5','B5'))]
    # hold still
    a=A['s10']; ON,OFF,NX=18,82,132; [n('pz',a+4+q*4,3,p,44) for q,p in enumerate(('E4','F#4','G#4'))]; night(a+ON,a+OFF-4,8.,56,(('cl',0,0),),0,0); [n('js',a+ON+q*4.2,2,0,24) for q in range(15)]; [n('hp',a+OFF+k*2,14,p,52) for k,p in enumerate('E4 G#4 B4 E5 G#5 B5'.split())]; n('gl',a+OFF+2,20,'E6',58); [n('cel',a+OFF+16+q*6,10,p,44) for q,p in enumerate(('B5','E6','D#6','B5'))]; night(a+NX,a+164,8.,56,(('cl',0,0),),3,0)
    # the rest of her
    a=A['s11']; ST,OP=14,132; qw(a+ST-6,6.2,(('cel',0,0),('hp',0,-6),('fl',0,-12)),50,0,12,0,None,'hp',36,a+ST+68,pad='sl'); qw(a+ST+68.4,5.6,(('cel',0,2),('vn',0,2),('fl',0,-4)),62,12,21,0,'pzb','hp',44,a+OP-1,pad='sl'); [n('hp',a+ST+k*3.2,8,('E4','G4','B4','E5','F#5','B5','F#5','E5','B4','G4')[k%10],40+k*.5) for k in range(36)]; [n('tim',a+OP-24+k*2,2,'B2',30+4*k) for k in range(12)]; [n('sn',a+OP-14+k*1.4,1.4,0,24+3*k) for k in range(10)]
    hit(a+OP,'E1 E2 B2 E3 G3 B3 E4',122,8); n('cym',a+OP,50,0,92); qw(a+OP+2,7.6,(('hn',-12,8),('tp',-12,4),('vn',0,6),('gl',0,-6)),82,0,12,0,'tu','sl',60,a+222,pad='sl'); [n('tim',a+OP+2+q*22.8,5,p,76) for q,p in enumerate(('E2','E2','B2','E2'))]; ice(a+OP+6,56)
    # one thing left
    a=A['s12']; LK9,UP,RB,HB,ST=20,36,56,96,150; sun(a+3,5.6,(('xy',0,0),),46,0,5,0,None,'pz',36,a+LK9+12); [n('pz',a+UP-2+q*5,3,p,44) for q,p in enumerate(('E4','D#4','E4'))]; [n('cel',a+RB+q*9,8,p,48-4*q) for q,p in enumerate(('B5','G5','B5','G5'))]; ch('sl',a+RB+4,ST-RB-16,'E3 G3 B3',28); [ (n('bd',a+HB+t,4,0,58),n('pzb',a+HB+t,4,'E2',58),n('bd',a+HB+t+6,4,0,42)) for t in(0,22,44)]; [n('vc',a+HB+4+t,d,p,54) for t,d,p in((0,11,'E3'),(11,5,'F#3'),(16,14,'G3'),(32,12,'B3'))]
    ch('sl',a+ST,50,'E3 G#3 B3 E4',38); [n('hp',a+ST+k*2,16,p,50) for k,p in enumerate('E3 B3 E4 G#4 B4 E5 G#5'.split())]; sun(a+ST+18,7.4,(('cel',0,0),('vn',-12,-2),('xy',0,-10)),50,0,12,0,'pzb','hp',38,a+262)
    # a small one
    a=A['s13']; NR,NO,IN_,BL,DN,TCH=16,40,62,76,112,136; sun(a+2,5.6,(('cel',0,0),('cl',-12,-4)),46,12,18,0,None,'hp',34,a+NO-4); n('pz',a+NO-9,3,'B4',50); n('pz',a+NO,4,'E5',56); [n('st',a+IN_+k*1.4,1.4,up('E4',k),36+k) for k in range(9)]; [(n('gl',a+BL+2+k*4,10,p,48),n('cel',a+BL+2+k*4,10,up(p,12) if int(p[-1])<6 else p,40)) for k,p in enumerate('E5 G#5 B5 D#6 E6 G#6 F#6 E6'.split())]; ch('tr',a+BL,32,'E4 G#4 B4',30); n('tri',a+DN,12,0,48)
    sun(a+TCH-20,6.6,(('vn',0,0),('cel',0,0),('cl',-12,-4)),56,0,16,0,'pzb','hp',42,a+204,w=1); ch('sl',a+TCH,66,'E3 G#3 B3 E4',34)
    # both of them
    a=A['s14']; BOW,HIT,SC,HT2,FO=8,40,58,80,112; DG=FO+32; CL=DG+28; LT=CL+6; [n('hp',a+BOW+k*3,8,p,48) for k,p in enumerate('B5 G#5 E5 B4 G#4 E4'.split())]; ch('tr',a+HIT-14,12,'E4 F#4 B4',38); hit(a+HIT,'E2 B2 E3 G#3 B3 E4',112,4); sun(a+SC,3.4,SL,58,0,6,0,None,'pz',40); hit(a+HT2,'E4 G#4 B4 E5',76,2); n('xy',a+HT2+1,2,'E6',66); sun(a+HT2+6,3.4,SL,58,28,32,0,'pzb',None,40)
    [n('hp',a+t+k*1.4,8,p,58) for t,c in((FO+6,'E4 G#4 B4 E5'),(FO+15,'F#4 A4 C#5 F#5'),(FO+24,'G#4 B4 E5 G#5')) for k,p in enumerate(c.split())]; [(n('cel',a+DG+k*3.1,8,p,58),n('fl',a+DG+k*3.1,3.2,p,44)) for k,p in enumerate('B5 E6 G#6 F#6 E6 F#6 A6 G#6 E6'.split())]; hit(a+CL+3,'E2 B2',80,2); n('vib',a+LT+3,30,'E5',50); night(a+LT+8,a+235,9.6,56,(('cl',0,0),),0,0)
    # page nineteen
    a=A['s15']; qw(a+3,6.4,(('cel',0,4),('vn',0,-2),('cl',-12,-6)),58,0,24,1,'pzb','hp',42,a+160,pad='sl'); sun(a+3+12*6.4,6.4,(('xy',0,-4),),48,0,14,0,None,None,40,a+158,w=1); n('hp',a+165,10,'E4',44)
    # nothing at all
    a=A['s16']; DROP,HT,POK,TCH,DST,GONE,LFT,TIP,SWL,DWN,AH,IR=44,51,84,98,124,168,190,206,214,240,254,294; night(a+2,a+DROP-4,11.,52,(('cl',0,0),),0,0); n('pz',a+22,3,'E6',44); hit(a+HT,'E2 F3 B3',84,3); n('bn',a+HT+12,6,'E3',44); n('bn',a+HT+20,9,'D#3',44); [n('pz',a+POK-8+q*6,3,p,42) for q,p in enumerate(('E4','F4','F#4'))]; hit(a+TCH,'A#4 E5',58,2); ch('tr',a+TCH+3,DST-TCH-6,'E4 A#4',32); [n('cel',a+DST+4+k*2.4,10,p,46) for k,p in enumerate('B5 F6 C#6 G5 D#6 A5'.split())]; [n('cel',a+DST+30+k*5,8,p,42) for k,p in enumerate('A5 G5 F5 D#5 C#5'.split())]
    ch('tr',a+LFT,DWN-LFT,'E4 F4 A#4',36); [n('hp' if 0 else 'fl',a+LFT+q*4.5,4,p,44) for q,p in enumerate('E4 F4 G4 A#4 B4'.split())]; [(n('bcl',a+SWL+q*6,5,p,56),n('wb',a+SWL+q*6,2,1,46)) for q,p in enumerate(('E3','C3','A2','F2'))]; n('pz',a+DWN+2,3,'E5',56); slide(a+AH,a+AH+12,'B4',-7,(('cl',0,0),),46); [n('pz',a+AH+20+q*7,3,p,44) for q,p in enumerate(('B4','A#4'))]; night(a+IR-1,a+327,8.8,74,(('tp',0,0),('cl',12,0)),12,1); [n('gl',a+324+k*1.2,4,p,44) for k,p in enumerate(('E6','G6','B6'))]
    b.save()
import glob
import numpy as np
def mix():
    from fcs import FC
    k=Kit('od9',N); F=FC(k); W=lambda a,f,db=-4,r=1.,p=0,c=None,**q:F(a+f,'whoosh',db,r,p,cut=c,**q)
    for nm,pt in dict(page='paper_*',click='switch_click_*',rattle='wheels_rattle_*',plop='plop_*',corkw='cork_*',rub='rubber_stretch_*',thump='thud_*',crashw='crash_wood_*',cloth='cloth_rustle_*',body='body_fall_*',suck='suck_pop_*').items(): F.d[nm]=sorted(glob.glob('/home/claude/show/sfx/'+pt+'.wav'))
    [F.d.__setitem__(os.path.basename(q)[:-5],[q]) for q in glob.glob('/home/claude/show/sfx/ton/*.flac')]
    book=lambda f,db=-2,r=1.,p=0:(F(f,'thump',db,r,p),F(f,'page',db-7,1.,p,cut=8)); wnd=lambda f0,f1,db=-12,r=1.,**q:F(f0,'wind',db,r,0,cut=f1-f0,loop=1,room=0,**{**dict(fi=.3,fo=.5),**q}); gig=lambda f,j=6,db=-7,r=1.15,p=0,**q:F(f,'laugh_%02d'%j,db,r,p,**q); drip=lambda f,db=-8,r=1.,p=0:F(f,'drip',db,r,p)
    a=A['s1']; SNZ,PL,OPN=56,92,132; F(a+SNZ-12,'gasp',-9,1.6,.1,cut=9); F(a+SNZ-1,'sneeze_10',0,1.55,.1); F(a+SNZ-1,'whoosh',-12,1.7,.1,cut=7); F(a+PL+1,'cloth',-13,1.2,-.1,cut=6); book(a+PL+10,-12,1.4,-.1); F(a+OPN,'page',-3,.8,-.1,cut=12); wnd(a+OPN,a+236,-7,1.); [F(a+OPN+14+q*13,'glass',-16,1.7,-.2+.1*q,cut=8) for q in range(5)]; F(a+OPN+36,'gasp',-13,1.4,-.1,cut=8)
    a=A['s2']; wnd(a,a+128,-19,1.2); gig(a+68,3,-7,1.2,.4); gig(a+94,6,-7,1.2,.3); wnd(a+122,a+180,-4,1.15,fi=.5); W(a,126,-5,.9,0,20)
    a=A['s3']; wnd(a,a+262,-14,.95); F(a+76,'cloth',-6,.8,.1,cut=12); W(a,76,-9,.9,.1,12); F(a+120,'gasp',-11,1.5,-.2,cut=6); [F(a+132+q*13,'snort' if 'snort' in F.d else 'snort_01',-16,1.7,-.2,cut=5) for q in range(5)]; F(a+198,'gasp',-10,.95,.2,cut=9)
    a=A['s4']; GRW,LKN,TCH,SCR=22,54,86,150; wnd(a,a+SCR,-16,.95); [F(a+GRW+q*4,'glass',-9,1.1+.12*q,.2,cut=9) for q in range(5)]; F(a+GRW,'creak',-9,1.5,.2,cut=18); F(a+LKN+2,'gasp',-7,1.05,-.2,cut=10); F(a+SCR-7,'gasp',-7,.95,-.1,cut=7); F(a+SCR,'scream_01',1,1.05,-.1,cut=60,fo=.6,room=.8); F(a+SCR+1,'smash_01',0,1.05,.3); F(a+SCR+3,'glass',-3,1.2,.2); wnd(a+SCR,a+250,-5,1.1,fi=.03); [F(a+SCR+12+q*5,'glass',-12-q,1.4+.1*q,.4-.1*q,cut=8) for q in range(7)]
    a=A['s5']; UP,DR,TRN,SNG,NO=30,78,104,128,164; [F(a+4+q*15,'gasp',-10,.8,.05,cut=12,fi=.05,fo=.15) for q in range(2)]; gig(a+UP+26,3,-9,1.15,-.2); drip(a+DR+19,-3,1.,.05); drip(a+DR+54,-7,1.2,.1); gig(a+SNG+4,1,-7,1.15,-.1,cut=34); [F(a+NO-2+q,'gasp' if q==0 else 'scream_01',(-8,-6)[q],1.12,.1,cut=(5,20)[q],fo=.2) for q in(0,1)]; W(a,NO,-6,1.1,.1,8); [drip(a+NO-26+q*8,-9,1.1+.1*q,.1) for q in range(4)]
    a=A['s6']; HIT,LND,GLW,OUT=18,40,62,86; F(a+9,'scream_01',-9,1.25,.2,cut=9,fo=.1); W(a,10,-2,1.4,0,10); F(a+HIT,'glass',-2,.9,-.2); F(a+HIT+1,'creak',-7,1.6,-.2,cut=14); F(a+LND,'glass',-4,.6,-.2); F(a+LND,'thump',1,.8,-.2); F(a+LND+7,'laugh_09',-9,.95,.2,cut=16); [drip(a+GLW+q*5,-7,1.+.1*q,-.2) for q in range(6)]; F(a+OUT-4,'splash',-11,1.4,-.2,cut=10); gig(a+OUT+2,6,-6,1.2,-.2)
    a=A['s6']+104; F(a+1,'gasp',-3,.8,.2,cut=14); wnd(a+14,a+50,1,1.15,fi=.06,fo=.35); F(a+15,'whoosh',-3,.8,0,cut=26); gig(a+26,1,-12,1.25,-.1,cut=26,fo=.5); F(a+52,'cloth',-10,1.2,.2,cut=6); gig(a+86,3,-6,1.2,.4); F(a+90,'gasp',-9,1.05,.2,cut=6)
    a=A['s6']+204; F(a+5,'page',-6,.8,.2,cut=10); F(a+25,'page',-2,.7,.1,cut=8); F(a+25,'thump',3,.9,.1); F(a+25,'slap',-5,.8,.1,cut=5); [F(a+34+q*8.4,'thump',-8+q*.9,1.3,.1) for q in range(5)]; [gig(a+38+q*15,(3,6)[q%2],-14+2*q,1.1,.1) for q in range(3)]; F(a+40,'steam',-11,1.2,.1,cut=38,fi=.4,fo=.1); F(a+78,'boom',-1,1.3,.1,cut=20); F(a+78,'page',2,.8,.1,cut=12); gig(a+82,1,-4,1.15,-.2,cut=30); [F(a+84+q*4,'page',-12,1.2,.2-.1*q,cut=5) for q in range(4)]; [drip(a+90+q*5,-9,1.,.2) for q in range(4)]
    a=A['s7']; HIT=74; F(a,'sheet_01',-8,1.2,.1,cut=196,loop=1,fi=.1,fo=.1); wnd(a,a+196,-7,1.2,fi=.1); gig(a+12,1,-6,1.15,-.2,cut=34); W(a,HIT-14,-4,1.3,0,10); F(a+HIT,'thump',-1,1.3,-.2); F(a+HIT,'crunch',-5,1.,-.2,cut=6); gig(a+HIT+28,6,-5,1.2,-.2); gig(a+HIT+66,3,-6,1.15,-.2); gig(a+HIT+96,1,-8,1.2,-.2,cut=26); F(a+120,'rumble',-9,1.,0,cut=80,fi=1.2,fo=.1,loop=1); [F(a+q,'thump',-10+q*.03,.9,(-.5,.5)[(q//7)%2],room=.4) for q in(20,41,63,90,108,122,134,145,154,163,171,179,187)]; F(a+152,'scream_01',-10,1.2,.1,cut=26,fo=.3)
    a=A['s8']; LK9,SEE,CAT=74,92,168; F(a,'sheet_01',-10,.95,.1,cut=CAT+8,loop=1,fi=.1,fo=.1); F(a,'rattle',-9,1.,0,cut=CAT+4,loop=1,fi=.1,fo=.1); F(a+4,'rumble',-10,.95,0,cut=CAT-60,fi=1.5,fo=.3,loop=1); F(a+LK9,'rumble',-2,.9,0,cut=CAT-LK9+12,fi=.8,fo=.2,loop=1); wnd(a,a+CAT,-11,1.2); F(a+SEE+1,'scream_01',-6,1.35,0,cut=30,fo=.3); F(a+SEE+34,'meow_02',-7,1.1,.1,cut=20); [F(a+t,'cloth',-12,1.3,(-.3,.3)[q%2],cut=5) for q,t in enumerate(range(6,70,20))]; F(a+CAT+4,'boom',0,.9,0,cut=30); F(a+CAT+2,'body',2,.8,0); F(a+CAT,'waves',-3,.8,0,cut=36,fi=.1,fo=.4)
    a=A['s9']; CAT,GRL,SEE,SOF,BAG,ERA=22,46,82,118,156,192; wnd(a,a+236,-20,.9); F(a+4,'crumple',-14,1.5,-.3,cut=16,fo=.3); F(a+CAT,'suck',-4,1.2,-.4); F(a+CAT+16,'cloth',-9,1.6,-.4,cut=12); F(a+GRL,'suck',-2,.9,-.3); F(a+GRL,'crunch',-9,1.,-.3,cut=6); F(a+GRL+11,'corkw',-6,1.2,-.3); [F(a+SEE-6+q*23,'gasp',-7,1.25,.3,cut=9,fi=.03,fo=.1) for q in range(5)]; [F(a+SEE+6+q*46,'laugh_05',-15,.62,.3,cut=22,fo=.3) for q in range(0)]; [drip(a+SEE+q*14,-8,.9+.1*(q%4),.3) for q in range(9)]; F(a+BAG,'cloth',-9,1.,-.3,cut=9); F(a+ERA+4,'plop',-9,1.3,-.2)
    a=A['s10']; ON,OFF,NX=18,82,132; [F(a+ON+q*4.2,'squeak',-9-(q%2)*2,1.1+.08*(q%3),(-.1,.1)[q%2],cut=4) for q in range(15)]; F(a+OFF+7,'gasp',-8,1.2,0,cut=8); [F(a+NX+3+q*4.,'squeak',-10,1.+.08*(q%3),(-.1,.1)[q%2],cut=4) for q in range(8)]
    a=A['s11']; ST,OP=14,132; [F(a+ST+q*4.2,'squeak',-15,1.1+.08*(q%3),-.4,cut=4) for q in range(20)]; wnd(a+ST,a+OP,-13,1.15,fi=1.); wnd(a+OP,a+222,-1,.95,fi=.04,fo=.6); F(a+OP,'boom',-2,.9,0,cut=26); [F(a+OP+1+q*4,'glass',-6-q,1.+.15*q,(-1)**q*.4,cut=10) for q in range(7)]; F(a+OP+20,'gasp',-14,1.5,-.4,cut=6)
    a=A['s12']; LK9,UP,RB,HB,ST=20,36,56,96,150; wnd(a,a+262,-19,.9); [F(a+RB+q*4.4,'squeak',-11-(q%2)*2,1.+.07*(q%3),-.2,cut=4) for q in range(19)]; F(a+RB+22,'gasp',-12,1.8,0,cut=7); F(a+ST-8,'cloth',-8,.8,.1,cut=12); gig(a+ST+40,3,-9,1.15,0)
    a=A['s13']; NR,NO,IN_,BL,DN,TCH=16,40,62,76,112,136; drip(a+NO-3,-6,1.2,.1); F(a+IN_+2,'gasp',-8,1.1,.1,cut=10); wnd(a+BL,a+DN+4,-10,1.5,fi=.15,fo=.4); [F(a+BL+6+q*6,'glass',-17,1.9+.05*q,-.1,cut=7) for q in range(5)]; F(a+BL+34,'laugh_03',-12,1.2,-.2); gig(a+TCH+2,6,-9,1.15,-.2)
    a=A['s14']; BOW,HIT,SC,HT2,FO=8,40,58,80,112; DG=FO+32; CL=DG+28; F(a+BOW,'cloth',-8,.8,.1,cut=12); W(a,HIT-5,-6,1.3,0,6); F(a+HIT,'thump',3,1.,0); F(a+HIT,'click',0,.65,0); gig(a+SC+2,3,-9,1.2,.2); W(a,HT2-4,-9,1.6,0,5); F(a+HT2,'thump',-4,1.6,.05); F(a+HT2,'click',-4,1.,.05); gig(a+HT2+3,6,-6,1.2,.1); [(F(a+t,'page',0,.75+.08*q,0),F(a+t+6,'slap',-8,1.,0,cut=4)) for q,t in enumerate((FO+6,FO+15,FO+24))]; [W(a,DG+2+q*9,-9,1.3+.1*q,.3*(-1)**q,8) for q in range(3)]; book(a+CL+3,2,.9,0)
    a=A['s15']; F(a+2,'page',-9,.9,0,cut=8); F(a+14,'sheet_01',-17,1.6,0,cut=92,loop=1,fi=.4,fo=.4); F(a+60,'bark_03',-17,1.4,.1,cut=8); gig(a+84,3,-9,1.2,.3); F(a+164,'page',-3,.8,0,cut=12)
    a=A['s16']; DROP,HT,TCH,DST,GONE,LFT,TIP,SWL,DWN,AH=44,51,98,124,168,190,206,214,240,254; [F(a+2+q*4,'pencil',-13,1.4,-.2,cut=3) for q in range(9)]; drip(a+24,-12,1.5,.1); F(a+DROP-3,'metal_latch',-3,1.,-.3,cut=8); book(a+HT,1,.9,-.1); F(a+HT+2,'glass',-14,1.4,.1,cut=5); F(a+TCH,'knock',-6,1.2,-.1,cut=6); F(a+TCH+2,'gasp',-13,1.4,-.2,cut=5); F(a+DST-6,'gasp',-10,1.3,-.2,cut=5); W(a,DST,-10,1.5,-.1,12); F(a+LFT,'glass',-13,1.2,.1,cut=5); F(a+TIP+3,'sip_01',-2,1.,.1); [F(a+SWL+q*8,'gulp',-3,.9-.06*q,.05) for q in range(3)]; k.P(a+DWN+2,IM+'impactGlass_light_001',-6,1.,.1); F(a+AH,'gasp',-9,.75,0,cut=20,fi=.08,fo=.4)
    lv=dict(s1=-18.5,s2=-18.5,s3=-17.5,s4=-16.5,s5=-17.5,s6=-17,s7=-16,s8=-15.5,s9=-19,s10=-19.5,s11=-16.5,s12=-19,s13=-19,s14=-17.5,s15=-18,s16=-19); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.3)
if __name__=='__main__':
    if len(sys.argv)<2: music()
    mix()
