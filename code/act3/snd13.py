"""Night Wash 2. the haunting has a tune of its own: six notes. whoever has the haunting has the tune (first the ghost, then the towel, then the building, then the ghost again). the pink has a tune too, and it ends up with the heron"""
import sys
s0=open('/home/claude/show/act3/snd12.py').read(); i=s0.index('def music():'); pre=s0[:i].replace("'cw1.py'","'cw2.py'").replace("Band('cw1'","Band('cw2'"); exec(pre)
HM=((0,2,'A4'),(2,1,'C5'),(3,2,'E5'),(5,1,'D#5'),(6,3,'D5'),(9,1,'C5'),(10,1,'B4'),(11,1,'G#4'),(12,5,'A4'))
def haunt(f0,f1,bt=6.,l=(('cl',-12,70),),k0=0,gl_=0,wz=0,v=60):
    for t,d,p in HM:
        f=f0+(t-k0)*bt
        if t>=k0 and f<f1-1: [n(i,f,min(d*bt*.95,f1-f),up(p,o),w) for i,o,w in l]
    if wz:
        k=0; B_=('A2','A2','D3','E3','A2','E3'); C_=('C4 E4','C4 E4','D4 F4','D4 G#4','C4 E4','D4 G#4')
        while f0+k*bt<f1-2: f=f0+k*bt; q=(k//3)%6; (n('pzb',f,4,B_[q],v) if k%3==0 else ch('pz',f,3,C_[q],v-14)); k+=1
def cha(f0,f1,bt=11.,v=74,lead=(('sax',0),),k0=0,mel=1):
    """for a certain type"""
    MEL=((0,.9,'E4'),(1,.4,'G4'),(1.5,.4,'A4'),(2,1.4,'C5'),(3.5,.4,'B4'),(4,.9,'A4'),(5,.4,'G4'),(5.5,.4,'F#4'),(6,1.8,'E4'),(8,.9,'D4'),(9,.4,'F#4'),(9.5,.4,'A4'),(10,1.4,'C5'),(11.5,.4,'D5'),(12,.9,'B4'),(13,.4,'A4'),(13.5,.4,'G#4'),(14,1.8,'E4')); BB=('A2','E3','D3','A2','G2','D3','E3','B2'); CC=('C4 E4 A4','C4 F#4 A4','B3 D4 G4','B3 D4 G#4'); k=0
    while f0+k*bt/2<f1-2:
        f=f0+k*bt/2; q=(k+k0*2)%32; c=CC[q//8]
        if q%8 in(0,3,4,6): n('ub',f,bt*.45,BB[(q//4)%8] if q%8 in(0,4) else up(BB[(q//4)%8],7),v+4)
        if q%4 in(1,2): ch('vib',f,bt*.4,c,v-22)
        n('jsh',f,2,0,v-26 if q%2 else v-18); n('cng',f,3,(0,1,0,1,0,1,2,3)[q%8],v-22) if q%8 in(3,6,7) else None; n('clv',f,2,0,v-26) if q%16 in(0,3,6,10,12) else None; k+=1
    for t,d,p in MEL if mel else ():
        f=f0+(t-k0)*bt
        if t>=k0 and f<f1-2: [n(i,f,min(d*bt,f1-f),up(p,o),v+w) for i,o,w in [(*x,0)[:3] for x in lead]]
def creep(f0,f1,v=50,p='A3 D#4',st=2.4,p2='A3',div=2):
    ch('tr',f0,f1-f0,p,v); k=0
    while f0+k*st<f1: n('st',f0+k*st,st,up(p2,k//div),v+k*24/((f1-f0)/st)); k+=1
def gall(f0,f1,bt=4.6,v=92,tr=0):
    """the building is coming"""
    k=0; L='A2 r A2 A2 r A2 C3 r A2 A2 r A2 D#3 r D3 C3'.split()
    while f0+k*bt/1.<f1-1:
        f=f0+k*bt; q=k%16; p=L[q]
        if p!='r': n('cb',f,bt*.8,up(p,tr),v); n('tu',f,bt*.7,up(p,tr),v-14); n('bn',f,bt*.7,up(p,tr),v-20)
        if q%4==0: n('jk',f,3,0,v); n('tim',f,4,'A2',v-20)
        if q%8==4: n('js',f,3,0,v-6)
        n('jh',f,2,0,v-34); k+=1
def music():
    a=A['t1']; shuffle(a,a+72,12,62); haunt(a+66,a+128,6.8,(('cl',-12,64),('vib',12,46)),0,0,1,50); ch('tr',a+84,44,'A3 E4',40); n('ob',a+108,10,'D#5',46)
    a=A['t2']; ch('tr',a,44,'A3 D#4 A4',52); [n('pz',a+f,3,p,56) for f,p in((8,'E4'),(16,'D#4'),(24,'E4'))]; [n('st',a+26+k*2,2,up('A4',k),54+k*4) for k in range(9)]; hit(a+44,'A2 A3 D#4 F4 A4',118,16); n('gong',a+44,30,0,86); ch('tr',a+46,38,'A4 D#5 A5',74); [n('fl',a+48+k*1.6,1.6,up('A5',(k%2)),64) for k in range(16)]
    a=A['t3']; ch('tr',a,14,'A4 D#5',64); [n('tbf',a+14+i*3,6,up('D4',-i*2),70-6*i) for i in range(2)]; [(n('bn',a+h,4,p,66)) for h,p in((18,'E3'),(30,'D#3'),(40,'D3'))]; low(a+54,'A2',72,6); [n('pz',a+f,3,p,58) for f,p in((62,'A3'),(67,'G3'),(72,'E3'))]; hit(a+82,'E3 G#3 D4',80,2)
    a=A['t4']; ch('sl',a+2,50,'A3 E4',44); [n('vn',a+12+k*1.6,1.6,up('E5',k),60) for k in range(10)]; n('gl',a+30,10,'E6',62); n('gl',a+33,10,'B6',52); haunt(a+46,a+84,5.6,(('ob',0,58),),6)
    a=A['t5']; b_=10.; [n('ub',a+f*b_,b_*.8,p,70) for f,p in enumerate('A2 E3 A2 C3 D3 A2 E3 E2 A2 E3 C3 G2'.split())]; [n('wb',a+f,2,1,52) for f in(24,40,54)]; [ch('gt',a+(f+.5)*b_,3,('A3 C4 E4','G3 C4 E4','A3 D4 F4','G#3 B3 E4')[(f//2)%4],52) for f in range(12)]; [n('whi',a+t*b_,d*b_,p,54) for t,d,p in((2,.9,'E4'),(3,.4,'G4'),(3.5,.4,'A4'),(4,1.8,'C5'),(6,.9,'B4'),(7,.9,'G#4'))]; n('ob',a+86,8,'D#4',52)
    a=A['t6']; ch('tr',a,60,'E4 F4 B4',56); hit(a+1,'E3 A#3 F4',86,3); n('gong',a+1,20,0,60); [n('tub',a+f,14,'E4',66) for f in(16,36)]
    a=A['t7']; hit(a+8,'E3 F4 B4 E5',96,3); ch('tr',a+8,46,'E5 F5 B5',62); [n('st',a+18+k*1.5,1.5,up('E4',k),64+k) for k in range(24)]; hit(a+17,'A2 E3 A#3',90,3)
    a=A['t8']; [n('ub',a+f,8,p,66) for f,p in((0,'A2'),(12,'E3'),(24,'A2'))]; haunt(a+4,a+34,5.,(('cl',0,60),),0); hit(a+40,'A3 C#4 E4',70,2); [n('xy',a+46+k*3,2.8,p,60) for k,p in enumerate('A4 C#5 E5 A5 E5 C#5 B4 D5 G5 D5 B4 G4 A4 C#5 E5'.split())]; [n('ub',a+46+k*6,5,('A2','E3','G2','D3')[(k//2)%4],72) for k in range(7)]; [n('st',a+66+k*1.4,1.4,up('E5',k%3),66) for k in range(10)]; hit(a+80,'E3 A#3 E4',88,2)
    a=A['t9']; sq=lambda f0,m,v=74:[n('cl',f0+k*3.,2.8,p,v) for k,p in enumerate(m.split()) if p!='r']; sq(a,'A4 C#5 E5 C#5 D5 F#5 A5 F#5 E5 C#5 A4 C#5 B4 D5 G#4 B4'); [(n('ub',a+k*6,5,('A2','E3','D3','A2','E3','B2','A2','E3')[k%8],78),n('jh',a+k*6+3,2,0,56),n('js',a+k*12+6,2,0,54)) for k in range(8)]; creep(a+50,a+68,66,'E4 A#4',1.3,'E4'); hit(a+68,'A3 C#4 E4 A4',96,2); n('slp',a+68,4,0,80); [n('pz',a+f,3,p,60) for f,p in((78,'A3'),(84,'E3'),(94,'A2'))]
    a=A['t10']; [n('st',a+k*1.5,1.5,p,86) for k,p in enumerate(('A4 C5 E5 A5 E5 C5 B4 D5 F5 B5 F5 D5 '*4).split()[:44])]; [n('cb',a+k*6,5,up('A2',k),88) for k in range(11)]; [n('hn',a+12+k*9,8,up('A3',k*2),76+k*3) for k in range(5)]; ch('ch',a+12,50,'A4 E5',58); [n('hp',a+40+k*1.2,8,p,72) for k,p in enumerate('A3 C#4 E4 A4 C#5 E5 A5 C#6 E6 A6 E6 A6'.split())]; n('scr',a+44,20,0,80)
    a=A['t11']; ch('sl',a+4,42,'A3 E4 A4 C#5',60); [n('hp',a+34+k*1.6,8,p,64) for k,p in enumerate('A4 C#5 E5 A5'.split())]; [n('gl',a+f,8,p,62) for f,p in((44,'A5'),(50,'E6'),(56,'A6'))]; cha(a+46,a+78,11,50,(('oca',12),),0); hit(a+80,'E3 A3 D#4',66,2); low(a+92,'E2',56)
    a=A['t12']; [n('pz',a+f,3,p,58) for f,p in((2,'A4'),(6,'C5'),(10,'E5'))]; hit(a+22,'A2 A3 C5 D#5 A5',120,10); ch('tr',a+24,48,'A5 C6 D#6',76); [n('st',a+26+k*1.5,1.5,up('A5',-k),84) for k in range(30)]
    a=A['t13']; haunt(a+0,a+26,3.4,(('hn',-12,76),('cl',0,70)),0); [n('st',a+18+k,1,up('A4',k),60+4*k) for k in range(8)]; hit(a+27,'A2 E3 A3 C4 E4',108,5); [n('tbf',a+34+k*2.6,2.6,up('A4',-3*k),84-6*k) for k in range(3)]; low(a+42,'A1' if 0 else 'A2',90,5); n('bd',a+42,5,0,90); [n('bn',a+f,4,p,62) for f,p in((56,'E3'),(60,'D#3'))]; [(n('sxo',a+f,5,p,60),n('pz',a+f,3,q,60)) for f,p,q in((70,'E4','A3'),(86,'E4','A3'))]; [low(a+f,'E2',70,4) for f in(82,96)]; [n('bn',a+102+k*4,4,up('C3',-k),56) for k in range(3)]
    a=A['t14']; [n('sn',a+10+k*2,1.6,0,40+k*5) for k in range(10)]; [n('hn',a+10+k*5,5,up('A3',k*2),70+k*5) for k in range(4)]; hit(a+30,'A2 E3 A3 C4 E4',118,3); n('gong',a+30,20,0,80); [n('tb',a+46+k*4,4.4,up('E4',-k),66-3*k) for k in range(7)]; [n('vc',a+46+k*4,4.4,up('E3',-k),60) for k in range(7)]; low(a+76,'A2',74,5)
    a=A['t15']; ch('tr',a,46,'E5 F5',34); [n('cel',a+f,6,p,48) for f,p in((14,'E6'),(30,'D#6'),(46,'E6'))]; n('dig',a+40,60,'A1' if 0 else 'A2',64); haunt(a+50,a+116,5.4,(('vib',0,64),('cl',-12,66),('cel',12,50)),0); creep(a+66,a+116,48,'A3 D#4 E4',2.4,'A3',3)
    a=A['t16']; shuffle(a,a+44,12,60,(('hca',0),),8,1,1,0); [n('flx',a+42,10,0,50)]; haunt(a+52,a+84,3.2,(('cl',-12,66),('cel',12,54)),0); hit(a+84,'A2 A3 D#4 A4',104,6); ch('tr',a+86,16,'A5 D#6',70); shuffle(a+104,a+126,12,60,(('hca',0),),12,1,1,0); [n('bn',a+104+k*3,3,up('D#4',-k),56) for k in range(4)]; [n('pz',a+f,3,p,60) for f,p in((126,'A3'),(130,'C4'),(134,'D#4'),(138,'E4'))]
    a=A['t17']; [n('st',a+6+k*1.3,1.3,up('A3',k),60+k*3) for k in range(14)]; hit(a+24,'A2 E3 A3 D#4 A4',112,4); gall(a+26,a+64,4.6,88); haunt(a+28,a+64,2.6,(('xy',0,84),('pic',12,70)),0); [n('st',a+64+k*1.2,1.2,('A5','E5','C5','E5','A5','F5','D5','F5')[k%8],84) for k in range(38)]; [n('hn',a+64+k*8,8,up('A3',k),84+k*3) for k in range(6)]; n('scr',a+90,22,0,96)
    a=A['t18']; [n('tbf',a+k*2.3,2.3,up('E5',-3*k),92) for k in range(6)]; hit(a+14,'A1 A2 E3 A3 C4 E4',122,3); n('gong',a+14,24,0,94); [n('cel',a+f,8,p,62) for f,p in((18,'A5'),(22,'D#6'),(26,'A6'))]; [n('tb',a+36+k*4,4.4,up('D4',-k),64-3*k) for k in range(7)]; low(a+66,'E2',72,5)
    a=A['t19']; [n('xy',a+k*1.5,1.5,('A5','A#5','B5','C6')[k%4],70) for k in range(28)]; ch('tr',a+4,40,'A3 D#4 F4',58); [hit(a+f,'E3 A#3',66,1.5) for f in(12,20,36)]; [n('tim',a+40+k*2,2,'A2',58+k*2.4) for k in range(12)]; hit(a+58,'A2 D#3 A3',96,3); haunt(a+60,a+98,4.2,(('tb',-24,94),('hn',-12,92),('bcl',-24,90)),0); [n('cb',a+64+k*3,3,up('A2',k//2),84) for k in range(11)]; hit(a+98,'A1 A2 D#3 A3 C4 F#4',124,24); n('gong',a+98,30,0,104); ch('tr',a+98,30,'A4 D#5 F#5',84)
    a=A['t20']; [n('pz',a+f,3,p,62) for f,p in((2,'A3'),(5,'E3'))]; [n('xy',a+8+k*1.8,1.8,up('A5',-k%5),64) for k in range(8)]; [n('pz',a+f,3,p,62) for f,p in((24,'A3'),(27,'E3'))]; [n('st',a+30+k*1.4,1.4,up('E5',-(k%5)),72) for k in range(9)]; [low(a+f,'E2',88,6) for f in(60,74)]; [n('bd',a+f,6,0,98) for f in(60,74)]; ch('tr',a+44,40,'A4 A#4 E5',66)
    a=A['t21']; gall(a,a+98,4.67,96); [(hit(a+f,'A1 A2 E3 A3',v,4),n('gong',a+f,14,0,70)) for f,v in((28,100),(56,112),(84,124))]; haunt(a+4,a+84,5.6,(('tb',-24,96),('hn',-12,92),('tu',-24,90)),0)
    a=A['t22']; ch('tr',a,72,'A3 D#4',48); low(a+10,'A2',58,3); shuffle(a+28,a+72,12,66,(('hca',0),),0,1,0,0); [n('sn',a+28+k*6,2,0,44) for k in range(8)]; n('ob',a+74,8,'D#4',50); [n('pz',a+76+k*4,3,('A4','E4','C5','E4','A4')[k%5],54) for k in range(5)]; hit(a+97,'E3 A#3 E4',90,2); [n('st',a+99+k*1.2,1.2,up('A3',k),80+k*2) for k in range(11)]; hit(a+112,'A1 A2 D#3 A3',122,4); n('tbf',a+118,10,'E3',60)
    a=A['t23']; ch('tr',a,60,'A2 D#3 A3',60); haunt(a+4,a+58,3.6,(('vib',0,66),('bcl',-24,84),('cb',-24,78)),0); hit(a+60,'A1 A2 D#3 F#3 C4',120,14); ch('tr',a+60,18,'A4 D#5 A5',82); [n('ob',a+f,d,p,64) for f,d,p in((80,4,'E4'),(84,4,'G#4'),(88,6,'B4'))]; [n('st',a+90+k*1.2,1.2,up('E4',k),70+k*2) for k in range(12)]; hit(a+104,'E3 B3 E4 G#4 B4',110,6); ch('sl',a+106,30,'E4 G#4 B4 E5',72); [n('hp',a+106+k*1.5,8,p,74) for k,p in enumerate('E4 G#4 B4 E5 G#5 B5 E6 B5 E6 G#6'.split())]
    a=A['t24']; [n('st',a+k*1.5,1.5,p,88) for k,p in enumerate(('A4 C#5 E5 A5 E5 C#5 B4 D5 G#5 B5 G#5 D5 '*4).split()[:49])]; [n('cb',a+k*6,5,('A2','E3','B2','E3')[k%4],84) for k in range(12)]; haunt(a+14,a+74,3.8,(('hn',-12,88),('fl',12,74),('ch',0,70)),0); [n('hp',a+48+k*1.3,8,p,76) for k,p in enumerate('A3 C#4 E4 A4 C#5 E5 A5 C#6 E6 A6'.split())]; n('scr',a+52,22,0,84)
    a=A['t25']; [(n('sxo',a+h,5,'E4',74),n('tu',a+h,4,'E2',80)) for h in(16,34,50)]; ch('tr',a+2,56,'A3 C4 D#4',48); [n('tbf',a+60+k*2.6,2.6,up('A3',-2*k),84) for k in range(3)]; hit(a+67,'A1 A2 E3 A3',120,4); hit(a+74,'A2 E3 A3 C#4 E4 A4',104,6); shuffle(a+84,a+138,12,76,(('tp',0),('whi',12)),0,1,1,1); [n('hp',a+84+k*1.4,8,p,70) for k,p in enumerate('A4 C#5 E5 A5 C#6 E6 A6'.split())]
    a=A['t26']; haunt(a+2,a+48,3.6,(('cl',0,64),('cel',12,54)),0,0,1,54); [n('bn',a+h,3,'E3',58) for h in(48,56)]; [n('pz',a+f,3,p,56) for f,p in((62,'E4'),(66,'G#4'))]; [n('st',a+68+k,1,up('A3',k),54+k*3) for k in range(15)]; hit(a+84,'A1 A2 D#3 A3 C4 F#4 A4',126,34); n('gong',a+84,34,0,110); ch('tr',a+84,34,'A4 C5 D#5 F#5 A5',100); haunt(a+86,a+118,2.2,(('tb',-12,104),('hn',0,100),('tp',0,96)),0)
    a=A['t27']; ch('tr',a,28,'A4 D#5 A5',74); [n('st',a+k*1.2,1.2,('A5','D#5')[k%2],78) for k in range(24)]; n('wb',a+37,2,1,54); n('wb',a+45,2,2,54); [n('hca',a+62+f,d,p,56) for f,d,p in((0,5,'E4'),(6,3,'G4'),(9,14,'A4'))]; low(a+76,'A2',58)
    a=A['t28']; [n('gl',a+f,8,p,60) for f,p in((8,'E6'),(14,'A5'),(26,'A6'))]; haunt(a+42,a+56,1.8,(('cel',12,62),),0); hit(a+56,'A3 D#4 A4',58,2); [n('pz',a+58+k*2,2,up('A5',-k),58) for k in range(4)]; ch('sl',a+66,30,'A3 E4 A4 C#5',52); [n('cel',a+f,10,p,56) for f,p in((68,'A5'),(74,'C#6'),(80,'E6'))]
    a=A['t29']; shuffle(a,a+26,12,56,(('hca',0),),8,1,1,0); cha(a+26,a+92,11,66,(('sax',0),),0); hit(a+97,'E3 A3 C4',60,2); [n('ub',a+104+f,7,p,62) for f,p in((0,'E2'),(8,'E2'),(16,'E2'))]; n('gl',a+119,10,'E6',56); hit(a+130,'A2 A3 C5 D#5 A5',116,3); ch('tr',a+132,36,'A5 A#5',60); [n('fl',a+140+k*3,3,up('A5',-k),56) for k in range(8)]
    a=A['t30']; ch('sl',a,22,'E4 A4 C5',44); cha(a+22,a+184,11,84,(('sax',0),('vib',12,-10)),0); [n('hp',a+98+k*1.8,8,p,76) for k,p in enumerate('A4 C5 E5 A5 C6 E6 A6'.split())]; n('ch',a+98,28,'E5',58); [n('tp',a+f,d,p,72) for f,d,p in((132,4,'E5'),(137,4,'G5'),(142,16,'A5'))]
    a=A['t31']; [n('pz',a+f,3,p,58) for f,p in((12,'A3'),(20,'C4'),(26,'E4'))]; [n('st',a+20+k*2.4,2.4,up('E4',k),48+k*2) for k in range(13)]; n('gl',a+51,10,'A6',60); cha(a+52,a+86,11,70,(('sax',0),),0); hit(a+92,'A2 G3 C4 E4 A4',70,2) if 0 else None; [n('ub',a+86+f,5,p,78) for f,p in((0,'E2'),(5,'E2'),(10,'A2'))]; ch('vib',a+96,12,'A3 C#4 E4 F#4 A4',74); n('jk',a+96,3,0,84); n('js',a+96,3,0,80)
    b.save()
def mix():
    from fcs import FC
    k=Kit('cw2',N); F=FC(k); W=lambda a,f,db=-4,r=1.,p=0,c=None,**q:F(a+f,'whoosh',db,r,p,cut=c,**q)
    def step(a,f,db=-6,r=1.,p=0): F(a+f,'footstep_dirt',db,r,p)
    a=A['t1']; [F(a+q*15+2,'cloth_mask_removed',-13,1.1,-.4,cut=9) for q in range(6)]; F(a+24,'wind',-9,1.,-.4,cut=108,loop=1,fi=1.4,fo=.5)
    a=A['t2']; W(a,43,2,.7,-.2,14); F(a+44,'scream',2,.72,-.2,cut=36,room=.7,fo=.4); F(a+46,'gasp',-2,1.3,.3,cut=12); F(a+47,'boing',-8,1.2,.3,cut=14)
    a=A['t3']; F(a,'scream',-5,.72,-.2,cut=14,fo=.3); [F(a+h,'cough',0,1.1,-.2,cut=14) for h in(18,30,40)]; F(a+54,'splat' if 'splat' in F.d else 'squish',2,.9,.2,room=.3); F(a+54,'thud',-6,1.2,.2); F(a+82,'creak',-12,1.4,.3,cut=6)
    a=A['t4']; F(a+12,'squeak',0,.85,0,cut=16,fo=.05); F(a+30,'glass_ding',-6,1.6,.1,room=.5); F(a+52,'cloth_mask_removed',-8,.9,0,cut=14)
    a=A['t5']; [F(a+h,'pages' if 'pages' in F.d else 'cloth_mask_removed',-6,1.2,-.4,cut=7) for h in(24,40,54)]; [step(a,30+q*6,-8,1.,-.1+.05*q) for q in range(13)]; F(a+42,'velcro',-6,1.3,-.2,cut=6); F(a+66,'creak',-12,1.5,-.4,cut=6)
    a=A['t6']; F(a+1,'cloth_mask_removed',-3,1.3,0,cut=8)
    a=A['t7']; F(a+8,'boing',-6,1.3,0,cut=10); F(a+17,'gasp',0,1.2,0,cut=10); W(a,40,0,1.3,.5,14); [step(a,40+q*3,-5,1.3,.3+.05*q) for q in range(5)]
    a=A['t8']; F(a+40,'metal_latch',2,.8,-.4); F(a+46,'metal_sliding' if 'metal_sliding' in F.d else 'clang',-6,.8,.1,cut=44,loop=1,fi=.2); [F(a+f,'squeak',-9,1.2+.1*(i%2),.1,cut=5) for i,f in enumerate((50,60,70,80))]; [step(a,68+q*3,-4,1.2,-.4+.1*q) for q in range(5)]; F(a+80,'squeak',-3,.8,0,cut=8)
    a=A['t9']; F(a,'flap',-3,1.2,-.3,cut=100,loop=1,fi=.2); F(a,'water_moving_through',-7,1.2,.2,cut=100,loop=1,fi=.2); [F(a+f,'laugh',-4,1.35,.2,cut=18,room=.4) for f in(8,34)]; [F(a+q*8,'cloth_mask_removed',-8,1.4,0,cut=5) for q in range(6)]; F(a+50,'creak',0,.7,-.2,cut=18,loop=1); F(a+68,'slap',3,1.1,-.3); W(a,68,0,1.2,-.3,14)
    a=A['t10']; F(a,'water_moving_through',0,1.,0,cut=66,loop=1,fi=.1); [W(a,q*8,-5,1.1+.1*(q%2),(-.4,.4)[q%2],8) for q in range(8)]; [F(a+f,'squish',-5,1.1,p) for f,p in((14,-.2),(28,.2),(42,0))]
    a=A['t11']; F(a,'hiss',-4,.7,.1,cut=44,loop=1,fi=.1,fo=.6); F(a+4,'metal_sliding' if 'metal_sliding' in F.d else 'clang',-12,.8,.1,cut=34,loop=1); F(a+39,'squeak',-6,.9,.1,cut=6); F(a+48,'glass_ding',-5,1.6,.1); F(a+55,'glass_ding',-8,1.9,0); F(a+50,'gasp',-6,.9,-.4,cut=9)
    a=A['t12']; W(a,2,-8,1.3,0,8); F(a+22,'scream',3,1.15,0,cut=40,room=.6,fo=.3); F(a+22,'glass_ding',-3,.7,0)
    a=A['t13']; W(a,26,-2,.9,0,8); F(a+27,'scream',-3,.95,.1,cut=8); F(a+34,'pop',-3,.8,0); F(a+42,'thud',0,.9,0); F(a+42,'flap',0,.9,0,cut=14); [(F(a+f,'cloth_mask_removed',-3,1.,0,cut=8),F(a+g_,'squish',-2,.9,0),F(a+g_,'thud',-5,1.2,0)) for f,g_ in((70,82),(86,96))]
    a=A['t14']; [step(a,10+q*3.4,-3,1.1+.05*q,.1) for q in range(6)]; F(a+30,'body_fall',4,.9,.2,room=.6); F(a+30,'slap',1,.8,.2); F(a+31,'squish',-3,.7,.2); F(a+44,'squeak',-1,.5,.2,cut=30,loop=1,fo=.2); F(a+76,'squish',0,.9,.2)
    a=A['t15']; [F(a+f,'drip',2,1.,.1,room=1.) for f in(12,28,44)]; F(a+47,'cloth_mask_removed',-9,.9,.1,cut=6); F(a+60,'cloth_mask_removed',-8,.9,.1,cut=8); F(a+72,'creak',-4,.55,.1,cut=34,loop=1,fi=.3); F(a+78,'pop',-9,1.5,.1); F(a+92,'hiss',-3,1.,.2,cut=20,fo=.3)
    a=A['t16']; [F(a+f,'sipping',-5,.9,0,cut=9) for f in(6,16)]; F(a+42,'cloth_mask_removed',-4,.9,.3,cut=14); F(a+54,'hiss',-6,1.2,.2,cut=10); F(a+84,'scream',2,1.45,.2,cut=18,room=.5); F(a+106,'hiss',-6,1.7,.2,cut=12,fo=.3); F(a+116,'sipping',-3,.8,0,cut=12)
    a=A['t17']; W(a,6,0,.8,.5,20); F(a+24,'slap',3,.9,-.1); F(a+25,'velcro',-2,.8,-.1,cut=8); F(a+26,'gasp',0,.8,-.1,cut=10); F(a+36,'slap',-6,1.4,0); F(a+40,'hen',-3,1.1,-.1,cut=16); [W(a,64+q*7,-2+q*.5,1.+.08*q,(-.4,.4)[q%2],8) for q in range(7)]; F(a+66,'hen',-1,1.2,0,cut=26,loop=1)
    a=A['t18']; W(a,0,3,.8,0,14); F(a+14,'boom',4,.8,0,room=.7); F(a+14,'smash',-3,.8,0); F(a+15,'glass_ding',-10,.6,0); F(a+34,'squeak',0,.55,0,cut=32,loop=1,fo=.2); F(a+66,'thud',0,1.,0)
    a=A['t19']; [F(a+f,'velcro',-3,1.7,p,cut=5) for f,p in((2,-.4),(12,-.4),(20,-.3),(28,.2),(36,.3),(42,.1))]; F(a+12,'metal_latch',-3,.9,-.3); F(a+36,'metal_latch',0,.6,-.3); F(a+42,'rumble',2,1.,0,cut=56,loop=1,fi=.5,fo=.2); F(a+58,'clang',-2,.7,.2); F(a+66,'creak',1,.45,.1,cut=26,loop=1); F(a+98,'scream',4,.42,.1,cut=30,room=.8,fo=.4); F(a+98,'rumble',4,.9,0,cut=30,loop=1)
    a=A['t20']; [step(a,8+q*3,-4,1.4,.4-.05*q) for q in range(5)]; [step(a,30+q*2.6,-3,1.2,.6-.08*q) for q in range(5)]; F(a+24,'squeak',-6,1.2,0,cut=5); [(F(a+f,'boom',v,.7,0,room=.6),F(a+f,'glass_ding',-10,1.2,-.3)) for f,v in((60,-4),(74,0))]
    a=A['t21']; [(W(a,f0,-2,.6,0,20),F(a+f1,'boom',v,.6,0,room=.7),F(a+f1,'smash',v-6,.7,0),F(a+f1+1,'clang',v-10,.7,.2)) for f0,f1,v in((8,28,-1),(36,56,2),(64,84,5))]; F(a+4,'scream',-7,.42,.1,cut=22,fo=.4)
    a=A['t22']; F(a+12,'glass_ding',-12,.7,-.4,cut=4); [step(a,28+q*5.5,-4,.95,-.3+.07*q) for q in range(8)]; F(a+40,'creak',-6,.5,.2,cut=16); F(a+76,'pop',-12,1.4,.2); [step(a,78+q*5,-9,1.4,-.4) for q in range(4)]; F(a+97,'gasp',1,1.1,-.5,cut=10); W(a,100,1,.6,-.2,14); F(a+112,'boom',5,.6,-.2,room=.7); F(a+112,'crunch',1,.5,-.2,cut=16); F(a+120,'gulp',2,.6,-.2)
    a=A['t23']; F(a,'flap',-7,.7,0,cut=100,loop=1,fi=.4); F(a+24,'hiss',-2,.7,0,cut=24,fi=.1,fo=.3); F(a+60,'scream',4,.6,0,cut=18,room=.8,fo=.2); F(a+72,'metal_latch',-6,1.,-.2); [step(a,90+q*2.8,-3,1.3,.1) for q in range(5)]; F(a+104,'splash',2,.9,0); F(a+106,'water_moving_through',1,1.,0,cut=30,loop=1,fo=.2)
    a=A['t24']; F(a,'water_moving_through',0,1.,0,cut=74,loop=1,fi=.1); [W(a,q*8,-5,1.1+.1*(q%2),(-.4,.4)[q%2],8) for q in range(9)]; F(a+4,'scream',-6,1.3,.1,cut=24,fo=.6); F(a+52,'glass_ding',-3,1.5,0,room=.6)
    a=A['t25']; [(F(a+h,'burp',2,.7,.2,cut=9),F(a+h+7,'thud',-3,.8,0),F(a+h+7,'clang',-10,.7,-.2)) for h in(16,34)]; F(a+50,'burp',4,.5,.2,cut=16); F(a+68,'boom',3,.65,0,room=.7); F(a+69,'smash',-3,.7,0); F(a+73,'splash',2,.7,.1); F(a+74,'water_moving_through',-1,.8,.1,cut=40,loop=1,fo=.7); F(a+76,'metal_latch',-6,.9,-.3); [F(a+f,'pop',-10,1.3+.1*(i%4),(-.5,.5,.1)[i%3]) for i,f in enumerate(range(96,136,5))]; F(a+114,'glass_ding',-5,1.5,.3)
    a=A['t26']; F(a+12,'cloth_mask_removed',-6,.9,0,cut=12); [F(a+h,'cough',-3,1.25,0,cut=9) for h in(48,56)]; F(a+66,'gasp',2,.8,0,cut=18); F(a+84,'scream',7,.62,0,cut=34,room=1.,fo=.15); F(a+84,'boom',5,.5,0,room=.8); F(a+84,'whoosh',3,.5,0,cut=34,loop=1,fo=.1)
    a=A['t27']; F(a,'scream',2,.62,0,cut=22,fo=.7); F(a,'whoosh',4,.6,0,cut=30,loop=1,fo=.5); [F(a+f,'pop',-14,1.8,0,cut=3) for f in(36,44)]; F(a+58,'sipping',3,1.1,0,cut=14); F(a+72,'gulp',-2,.8,0)
    a=A['t28']; F(a+24,'pop',-3,1.2,0); F(a+38,'glass_ding',-3,1.3,0); F(a+56,'gasp',-3,2.,.1,cut=7); F(a+57,'glass_ding',-6,1.7,-.1)
    a=A['t29']; [F(a+f,'drip',-2,1.,0,room=1.) for f in(6,18)]; [F(a+32+q*8.9,'squish',-8,1.2+.1*(q%2),0,cut=6) for q in range(6)]; [F(a+f,'cloth_mask_removed',-15,1.8,0,cut=3) for f in range(30,92,5)]; F(a+118,'glass_ding',-6,1.4,.2); F(a+130,'gasp',2,1.25,0,cut=12); F(a+131,'boing',-7,1.2,0,cut=12); F(a+140,'slap',-14,1.6,0) if 0 else None
    a=A['t30']; F(a+18,'engine',-5,1.5,-.4,cut=46,loop=1,fi=.8,fo=.3); F(a+64,'engine',-12,1.1,-.1,cut=64,loop=1,fi=.2,fo=.2); F(a+58,'squeak',-1,.8,-.1,cut=9); F(a+66,'horn',0,1.15,-.1,cut=8); F(a+72,'horn',0,1.15,-.1,cut=12); F(a+96,'pop',-1,1.6,0,cut=5); W(a,98,-10,1.4,0,20); F(a+122,'pop',-4,1.1,.1); F(a+128,'engine',-2,1.6,.1,cut=54,loop=1,fi=.2,fo=1.); F(a+136,'horn',-5,1.15,.4,cut=14)
    a=A['t31']; F(a+24,'creak',-4,1.2,-.1,cut=14); F(a+50,'squeak',-4,1.,-.1,cut=5); F(a+66,'creak',-10,1.6,-.1,cut=5)
    lv=dict(t1=-21.5,t2=-19.5,t3=-21,t4=-22,t5=-20.5,t6=-21,t7=-18.5,t8=-19.5,t9=-19,t10=-17,t11=-20.5,t12=-17.5,t13=-19.5,t14=-19,t15=-21.5,t16=-20.5,t17=-17,t18=-18.5,t19=-17,t20=-19.5,t21=-16,t22=-19.5,t23=-18.5,t24=-16.5,t25=-18,t26=-18,t27=-20.5,t28=-22,t29=-19,t30=-16.5,t31=-18.5); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.3)
if __name__=='__main__':
    if len(sys.argv)<2: music()
    mix()
