"""OVERDUE 7. his tune is a clockwork gavotte, five and a half seconds of it, and every time he arrives it is exactly the same five and a half seconds. somebody who is nine has a waltz"""
import sys,math
s0=open('/home/claude/show/act3/snd17.py').read(); i=s0.index('\ndef music():'); pre=s0[:i+1].replace("'od1.py'","'od7.py'").replace("Band('od1'","Band('od7'"); exec(pre)
LRC=((0,None),)
KT=((0,1,'B4'),(1,1,'E5'),(2,1,'F#5'),(3,2,'G#5'),(5,1,'F#5'),(6,1,'E5'),(7,1,'C#5'),(8,1,'E5'),(9,2.8,'B4'),(12,1,'A4'),(13,1,'C#5'),(14,1,'E5'),(15,2,'D#5'),(17,1,'C#5'),(18,1,'B4'),(19,1,'D#5'),(20,1,'F#5'),(21,2.8,'E5'))
KB=(('E2','G#3 B3 E4'),('E2','G#3 B3 E4'),('A2','A3 C#4 E4'),('E2','G#3 B3 E4'),('F#2','A3 C#4 E4'),('B2','A3 B3 D#4'),('B2','A3 B3 D#4'),('E2','G#3 B3 E4'))
MN={'G#':'G','C#':'C','D#':'D#'}
mnr=lambda p:MN.get(p[:-1],p[:-1])+p[-1]
def waltz(f0,bt,l,v=56,q0=0,q1=24,mi=0,bs='pzb',ac='hp',vc=40,f1=None,st=.95,pad=None):
    """hers, when she was nine"""
    f1=f1 or f0+(q1-q0)*bt+bt; m_=mnr if mi else (lambda p:p)
    for t,d,p in KT:
        f=f0+(t-q0)*bt
        if q0<=t<q1 and f<f1-1: [n(i,f,min(d*bt*st,f1-f),up(m_(p),o),v+w) for i,o,w in l]
    for k,(b0,c) in enumerate(KB):
        for z in range(3):
            q=k*3+z; f=f0+(q-q0)*bt
            if q0<=q<q1 and f<f1-1.5: (bs and n(bs,f,bt*.9,m_(b0),vc+6)) if z==0 else (ac and ch(ac,f,bt*.55,' '.join(m_(x) for x in c.split()),vc-4))
        if pad and q0<=k*3<q1 and f0+(k*3-q0)*bt<f1-3: ch(pad,f0+(k*3-q0)*bt,min(3*bt*.98,f1-f0-(k*3-q0)*bt),' '.join(m_(x) for x in c.split()),vc-12)
def arrive(a,u0,u1,w=1.,gag=1,ta='tp',maj=0):
    """u: where in his five and a half seconds. it doesn't change. it can't"""
    f=lambda u:a+u-u0; v=lambda x:x*w; on=lambda u:u0<=u<u1
    if on(3): n('scr',f(0),8,0,v(60)); n('cym',f(5),18,0,v(74)); [n('gl',f(5)+k*1.2,6,up('E7',-k*2),v(52)) for k in range(10)]
    [on(8+k*1.5) and n('st',f(8+k*1.5),1.6,up('E5',-k*2),v(74)) for k in range(14)]; [on(8+k*3) and n('tb',f(8+k*3),2.8,up('E3',-k),v(62)) for k in range(7)]
    if on(30): hit(f(30),'E2 B2 A#3',v(100),3); n('wb',f(33),2,1,v(56)); n('wb',f(36),2,1,v(46))
    # the bow
    for t,d,p in ((40,3,'B4'),(44,3,'E5'),(48,5,'G5'),(54,2.4,'F#5'),(57,2.4,'E5'),(60,6,'F#5'),(66,2.4,'A5'),(69,2.4,'G5'),(72,3,'F#5'),(76,5,'B4')): on(t) and (n('hps',f(t),d,p,v(84)),n('ob',f(t),d,p,v(48)))
    [on(t) and n('hps',f(t),4,p,v(66)) for t,p in((40,'E3'),(48,'B2'),(54,'C3'),(60,'D#3'),(66,'B2'),(72,'E3'))]; on(66) and [n('fl',f(66)+k*1.6,1.6,p,v(58)) for k,p in enumerate('B5 C6 C#6 D6 D#6 E6 D#6 D6 C#6 C6'.split())]
    [on(t) and n('pz',f(t),3,p,v(72)) for t,p in((80,'E4'),(84,'G4'))]
    if gag:
        [on(88+k*1.1) and n('st',f(88+k*1.1),1.2,up('E4',k*2),v(74)) for k in range(12)]; on(88) and n('sl',f(88),14,'A#4',v(40))
        if on(102): hit(f(102),'E1 E2 B2 E3 A#3',v(112),4); n('cym',f(102),12,0,v(50))
        [on(108+k*1.4) and n('xy',f(108+k*1.4),2,up('G5',-(k*5)%13-k//3),v(66)) for k in range(12)]; [on(t) and n('bcl',f(t),5,p,v(60)) for t,p in((118,'E3'),(124,'D#3'))]
def again_(f,v=56): [n('hp',f+k*.9,8,p,v) for k,p in enumerate('E6 D6 C6 A#5 G#5 F#5 E5 D5 C5'.split())]; n('scr',f-4,8,0,v-10)
def music():
    # gravity
    a=A['r1']; night(a+2,a+292,11.,56,(('cl',0,0),),0,0,1,1) if 0 else None; night(a+2,a+34,11.,58,(('cl',0,0),),0,0)
    for r in range(4):
        t=a+34+66*r; PU=(26,24,8,14)[r]; HIT=PU+20; r and again_(t-2,54)
        [n('pz',t+PU-9+k*3,3,p,56) for k,p in enumerate(('E4','F4','F#4'))]; [n('fl',t+PU+8+k*1.05,1.2,up('E6',-k*2),62) for k in range(11 if r<3 else 6)]
        if r<3: hit(t+HIT,'E2 B2 G3 A#3',96,3)
        if r==0: [n('bn',t+f,6,p,54) for f,p in((58,'A#2'),)]; night(t+2,t+PU-9,11.,50,(('cl',0,0),),3,0)
        if r==1: [n('bcl',t+f,6,p,56) for f,p in((6,'E3'),(14,'G3'),(52,'A#3'),(58,'A3'))]
        if r==2: [n('fl',t+24+6+k*1.05,1.2,up('C6',-k*2),58) for k in range(11)]; hit(t+42,'C2 G2 D#3',88,2); [n('fl',t+42+k*1.05,1.2,up('A5',-k*2),54) for k in range(11)]; hit(t+54,'A1 E2 C3',84,2); [n('xy',t+10+k*5.5,3,p,54) for k,p in enumerate('E5 G5 B5 G5 E5 G5 B5 E6'.split())]
        if r==3: n('gl',t+30,16,'E6',62); n('pz',t+30,4,'E4',62); [n('vib',t+38+k*3,8,p,50) for k,p in enumerate(('B4','E5','G5'))]
    # what it's called
    a=A['r2']; ch('tr',a+6,34,'E4 A#4',36); [n('bcl',a+f,9,p,54) for f,p in((6,'E3'),(16,'F3'),(26,'F#3'))]; [n('hp',a+34+k*1.7,10,p,60) for k,p in enumerate('E3 B3 E4 F#4 A#4 C5 E5 F#5 A#5 C6 E6 F#6 A#6'.split())]; ch('st',a+38,54,'E3 A#3 E4 F#4 C5',50); [n('tim',a+60+k*2,2,'E2',44+3*k) for k in range(17)]; n('scr',a+70,26,0,74)
    arrive(A['r3'],0,138,1.,1); again_(A['r3']+126,60)
    a=A['r4']; arrive(a,64,131,1.,1); [n('xy',a+28+k*1.6,1.6,('E5','A#5','G5','C#6')[k%4],70) for k in range(16)]; [n('tb',a+30+k*1.5,1.6,up('E4',-k),60) for k in range(12)]; hit(a+54,'E2 B2 F3',104,3); again_(a+61,60)
    a=A['r5']
    for t,d,p in ((40,3,'B4'),(44,3,'E5'),(48,5,'G5'),(54,2.4,'F#5'),(57,2.4,'E5'),(60,6,'F#5'),(66,2.4,'A5'),(69,2.4,'G5'),(72,3,'F#5'),(76,5,'B4')): t>=46 and (n('bn',a+t-46,d,up(p,-24),66),n('mt',a+t-46,d,up(p,-12),50))
    [n('pzb',a+t-46,3,p,48) for t,p in((48,'B2'),(54,'C3'),(60,'D#3'),(66,'B2'),(72,'E3'))]
    a=A['r5b']; again_(a-2,40); [n('mt',a+t-80,3,p,44) for t,p in((80,'E4'),(84,'G4'))]; n('ub',a+22,10,'E2',72); n('jr',a+24,14,0,44); ch('vib',a+28,12,'G3 B3 D4 F#4',44)
    # thirty-one things
    a=A['r6']; again_(a-2,44); arrive(a,24,88,1.,0); n('gl',a+22,14,'B6',66); n('pz',a+22,3,'B5',72); n('gl',a+56,14,'E7',66); n('pz',a+56,3,'E6',70); [n('st',a+t,2,p,48) for t,p in((28,'E4'),(33,'F#4'),(38,'G4'),(43,'A4'),(48,'B4'))]
    [n('sn',a+64+k*1.5,1.5,0,20+2*k) for k in range(6)]; 
    n('hp',a+94,14,'E4',48); n('hp',a+99,14,'G#4',48); n('hp',a+104,16,'B4',50); waltz(a+108,5.6,(('vn',0,0),('vc',-12,2)),62,3,11,0,'pzb','hp',44,a+154,pad='sl'); n('bn',a+150,8,'A#2',56); ch('tr',a+152,14,'E4 A#4',44); again_(a+154,60)
    a=A['r7']; [n('wb',a+4+k*6,2,k%2,(64,48)[k%2]) for k in range(13)]; [n('pz',a+4+k*12,3,'E4',42) for k in range(6)]; [n('ob',a+f,d,p,46) for f,d,p in((8,10,'E4'),(20,12,'D#4'))]; [n('bcl',a+f,7,p,50) for f,p in((40,'E3'),(48,'G3'),(58,'A#3'),(66,'B3'),(74,'C4'))]; n('gl',a+82,16,'E6',64); ch('vib',a+82,12,'E4 G#4 B4',54); [n('cl',a+88+k*3,3,p,56) for k,p in enumerate('B4 E5 B4 E5'.split())]; [n('st',a+102+k*2,2.1,up('E4',k),46+3*k) for k in range(10)]
    a=A['r8']; [n('st',a+6+k*2,2.1,up('E4',int(k*.45)),52+1.6*k) for k in range(19)]; [n('cb',a+8+k*6,5,up('E2',k),58+2*k) for k in range(6)]; hit(a+46,'E2 B2 E3 G#3 B3',108,3); [n('fl',a+47+k*.8,1,up('E5',k*2),72) for k in range(9)]; [n('xy',a+54+k*1.4,1.5,('E5','F#5','G#5','A#5','C6','D6')[k%6],62) for k in range(16)]; [n('st',a+54+k*1.,1.1,up('E3',(k*2)%26),60) for k in range(22)]
    n('tu',a+78,5,'E2',84); n('jk',a+78,3,0,84); [n('tim',a+80+k*2,2,'E2',50+k) for k in range(8)]; n('wb',a+96,3,1,92); n('pz',a+96,3,'A#5',84); n('bn',a+104,7,'E3',58); n('bn',a+112,8,'D#3',58); [n('st',a+116+k*1.4,1.5,up('E4',k),62+2.4*k) for k in range(18)]; n('scr',a+118,24,0,84)
    # backwards
    a=A['r9']; L_='E5 B4 G4 E4 D#5 B4 G4 D#4 D5 A4 F#4 D4 C#5 A4 E4 C#4'.split()
    for k in range(100): f=a+2+k*1.5; f<a+148 and (n('st',f,1.5,up(L_[k%16],-(k//32)*2+12*(k>=80)),60+8*(k%4==0)),k%2==0 and n('xy',f,1.6,up(L_[(k*3)%16],12),46))
    [n('cb',a+2+k*12,10,p,72) for k,p in enumerate('E2 D#2 D2 C#2 C2 B1 C2 C#2 D2 D#2 E2 F2'.split())]; [n('wb',a+4+k*4,1.5,k%2,48) for k in range(34)]; [n('hn',a+f,d,p,66) for f,d,p in((14,20,'E4'),(36,20,'A#3'),(66,8,'E4'),(75,8,'F#4'),(84,20,'G#4'))]; n('pz',a+46,3,'E4',66); [n('fl',a+46+k*1.4,1.4,up('E6',-k),52) for k in range(12)]; [n('tim',a+108+k*2,2,'E2',44+2.4*k) for k in range(18)]; [n('tb',a+108+k*3,3,up('E3',k),60+2*k) for k in range(11)]; n('scr',a+126,28,0,78)
    # a quarter past nine
    a=A['r10']; n('gl',a+2,20,'E6',44); waltz(a+8,7.4,(('cel',12,4),('fl',0,-4)),54,0,11,0,'pzb','gt',38,a+90); [n('pz',a+f,3,p,62) for f,p in((94,'E5'),(97,'F5'))]; ch('tr',a+98,14,'E4 F4',36); [n('bn',a+f,5,p,48) for f,p in((104,'E3'),(110,'F3'))]; n('pz',a+122,3,'B5',50); [(n('bn',a+f,d,p,56),n('bcl',a+f,d,up(p,4),52)) for f,d,p in((138,5,'E3'),(145,5,'G#3'),(152,12,'B3'))]
    a=A['r11']; waltz(a+2,7.4,(('cel',12,0),),44,0,3,0,'pzb','gt',32,a+20)
    for q,t in enumerate((22,42,62,82)): hit(a+t,('E3 A#3','F3 B3 E4','F#3 C4 F4 A4','G3 C#4 F#4 A#4 D5')[q],72+10*q,3); [n('pz',a+t+5+k*3.4,3,up(p,q),50) for k,p in enumerate(('E4','D#4','E4','D#4'))]; ch('tr',a+t+3,14,up('E4',q)+' '+up('A#4',q),30+4*q)
    hit(a+104,'E1 E2 B2 E3 A#3 D4 G#4',118,8); n('cym',a+104,18,0,72); [n('tb',a+106+k*1.6,1.7,up('E4',-k),72) for k in range(9)]; n('pz',a+122,3,'B4',48); [n('cel',a+131+k*3,10,p,58) for k,p in enumerate(('E5','G#5','B5'))]; n('gl',a+140,16,'E7',46); [n('cl',a+148+k*4,4,p,50) for k,p in enumerate(('B4','C#5','D#5'))]; waltz(a+160,7.4,(('cl',0,0),('cel',12,-4)),54,0,5,0,'pzb','hp',38,a+196)
    # not the corner
    a=A['r12']; [n('hp',a+10+k*3,14,p,50) for k,p in enumerate('B3 E4 G#4 B4'.split())]; n('fl',a+32,5,'E5',52); n('fl',a+38,8,'B5',54); waltz(a+46,6.6,(('vn',0,0),('cel',12,-6)),56,3,9,0,'pzb','hp',42,a+86,pad='sl'); n('gl',a+86,20,'E6',62); [n('hp',a+86+k*1.6,12,p,56) for k,p in enumerate('E4 G#4 B4 E5 G#5 B5'.split())]; n('fl',a+96,7,'E5',46)
    [n('cl',a+108+k*2.6,2.8,p,52-k) for k,p in enumerate('B5 A5 G#5 F#5 E5 D#5 C#5 B4'.split())]; [n('pz',a+f,3,p,46) for f,p in((130,'E4'),(135,'F4'),(140,'F#4'))]; ch('tr',a+134,12,'A#3 E4',38); hit(a+146,'E2 A#2 E3 D4 F4',110,4); n('cym',a+146,10,0,48); n('bn',a+156,7,'E3',50); waltz(a+170,7.4,(('cl',0,0),('cel',12,0)),52,15,24,0,'pzb','hp',40,a+236,pad='sl'); n('gl',a+206,24,'B6',44)
    # one pair of scissors
    a=A['r13']; [n('bcl',a+f,d,p,52) for f,d,p in((10,10,'E3'),(22,8,'F3'),(30,14,'F#3'))]; ch('tr',a+44,18,'E3 A#3 D4',42); waltz(a+64,8.,(('vc',-12,0),),58,0,8,1,'pzb','hp',32,a+130,pad='sl'); n('ob',a+116,12,'B4',44); [n('hp',a+132+k*3,16,p,52) for k,p in enumerate('B3 E4 G#4 B4 E5'.split())]; n('fl',a+148,10,'E5',44); waltz(a+160,8.,(('vn',0,2),('st',12,-4),('hn',-12,-6)),66,3,12,0,'cb','hp',50,a+236,pad='sl'); ch('st',a+160,8,'E4 G#4 B4 E5',58)
    a=A['r14']; waltz(a+1,5.2,(('cl',0,0),('xy',12,-8)),58,18,22,0,'tu','acc',46,a+20); [n('xy',a+18+k*1.4,1.5,up('E5',(k*3)%7),60) for k in range(10)]; [n('fl',a+32+k*.9,1,up('E5',k*2),70) for k in range(7)]; hit(a+38,'E2 B2 E3 G#3 B3 E4',112,4); n('cym',a+38,24,0,76); [ (ch('cel',a+48+k*10,16,p,52),n('gl',a+48+k*10,14,p.split()[-1],36)) for k,p in enumerate(('E4 G#4 B4','A4 C#5 E5','B4 E5 G#5','G#4 B4 E5'))]
    # page forty-one
    a=A['r15']; n('cym',a+2,16,0,44); n('hps',a+12,4,'E3',62); [n('pz',a+f,3,'E4',56) for f in(29,40,52)]; [n('sl',a+20,40,'A#4',30)]; [(n('tp',a+f,d,p,74),n('hps',a+f,d,p,70)) for f,d,p in((64,3,'B4'),(68,3,'E5'),(72,10,'G#5'))]
    for t,d,p in ((40,3,'B4'),(44,3,'E5'),(48,5,'G#5'),(54,2.4,'F#5'),(57,2.4,'E5'),(60,6,'F#5')): n('hps',a+t+42,d,p,78); n('ob',a+t+42,d,p,50); n('pzb',a+t+42,3,('E2','B2')[int(t/6)%2],50)
    hit(a+104,'E2 B2 E3 G#3 B3 E4',112,4); n('hps',a+116,4,'A5',70); n('hps',a+120,4,'G#5',70); n('hps',a+124,8,'E5',74); ch('hps',a+124,8,'E3 G#3 B3',62); [n('hp',a+t+k*1.4,8,p,58) for t,c in((138,'E4 G#4 B4 E5'),(147,'F#4 A4 C#5 F#5'),(156,'G#4 B4 E5 G#5')) for k,p in enumerate(c.split())]
    [ (n('cel',a+164+k*3.4,8,p,58),n('fl',a+164+k*3.4,3.4,p,44)) for k,p in enumerate('B5 E6 G#6 F#6 E6 F#6 A6 G#6 E6'.split())]; hit(a+194,'E2 B2',78,2); ch('st',a+202,30,'E3 G#3 B3 E4 G#4',56); [n('gl',a+202+k*4,14,p,44) for k,p in enumerate(('E6','G#6','B6'))]
    a=A['r16']; night(a+2,a+62,11.,56,(('cl',0,0),),0,0); [n('pz',a+f,3,'E5',44) for f in(68,75)]; hit(a+84,'E3 A#3 D5 F5',100,2); n('xy',a+84,3,'E7',84); [n('bn',a+f,6,p,50) for f,p in((94,'E3'),(101,'D#3'))]; waltz(a+110,7.4,(('cel',12,2),),54,0,6,0,None,'hp',36,a+150)
    a=A['r17']; night(a+2,a+18,11.,54,(('cl',0,0),),3,0); [n('pz',a+17+k*3,3,p,56) for k,p in enumerate(('E4','F4','F#4'))]; [n('fl',a+34+k*1.05,1.2,up('E6',-k*2),62) for k in range(11)]; hit(a+46,'E2 B2 G3 A#3',96,3); [n('wb',a+58+k*12,2,k%2,(60,46)[k%2]) for k in range(9)]; [n('hp',a+74+k*2.2,8,p,42) for k,p in enumerate('E5 F#5 G#5 A#5'.split())]; n('bn',a+114,7,'E3',52); n('bn',a+123,14,'A#2',52); [n('pz',a+f,3,p,50) for f,p in((138,'B4'),(143,'E4'),(148,'E4'))]
    [ (n('pic',a+166+k*2.6,2.4,('E6','E6','G6','E6','F#6','D#6','E6','B5')[k%8],50),k%2==0 and n('pz',a+166+k*2.6,2,('E3','B3')[(k//2)%2],44)) for k in range(23)]; [n('xy',a+196+k*.9,1,up('B5',-k*2),60) for k in range(7)]; hit(a+203,'E2 F3 B3',92,3); n('tbf',a+204,14,'E3',62); ch('tr',a+210,28,'E4 A#4',36); night(a+226,a+260,8.8,80,(('tp',0,0),('cl',12,0)),12,1); [n('gl',a+259+k*1.4,5,p,44) for k,p in enumerate(('E6','D#6'))]
    b.save()
import glob
def mix():
    from fcs import FC
    k=Kit('od7',N); F=FC(k); W=lambda a,f,db=-4,r=1.,p=0,c=None,**q:F(a+f,'whoosh',db,r,p,cut=c,**q); g9=random.Random(4)
    for nm,pt in dict(page='paper_*',click='switch_click_*',rattle='wheels_rattle_*',ding9='ding_*',plop='plop_*',corkw='cork_*',rub='rubber_stretch_*',thump='thud_*',crashw='crash_wood_*',zipp='zip_*',cloth='cloth_rustle_*',twang='twang_cable_*',pops='pop_0*',body='body_fall_*',suck='suck_pop_*').items(): F.d[nm]=sorted(glob.glob('/home/claude/show/sfx/'+pt+'.wav'))
    [F.d.__setitem__(os.path.basename(q)[:-5],[q]) for q in glob.glob('/home/claude/show/sfx/ton/*.flac')]; CH=['glass_07','glass_09','glass_01','glass_03']; cc=[0]
    book=lambda f,db=-2,r=1.,p=0:(F(f,'thump',db,r,p),F(f,'page',db-7,1.,p,cut=8)); roll=lambda f0,f1,db=-10,r=1.,p=0:F(f0,'rattle',db,r,p,cut=f1-f0,loop=1,fi=.1,fo=.1); stp=lambda f,db=-8,r=1.,p=0:F(f,'step',db,r,p,cut=6)
    def china(f,db=0,p=0.,r=1.): F(f,CH[cc[0]%4],3+db,.92*r,p,cut=30); F(f,'thump',-8+db,1.6,p); cc[0]+=1
    def back(f,db=0): F(f-7,'whoosh',-6+db,.7,0,cut=14,fi=.45,fo=.04); k.P(f,IM+'impactGlass_light_002',-14+db,.7,0)
    def arrive(a,u0,u1,db=0.,gag=1,books=1):
        on=lambda u:u0<=u<u1; f=lambda u:a+u-u0
        on(4) and (F(f(3),'boom',-6+db,1.4,0,cut=20),W(f(2),0,-2+db,.8,0,14)); on(8) and (F(f(8),'metal_sliding',-4+db,.9,-.1,cut=24,fo=.2),F(f(9),'rattle',-8+db,1.2,-.1,cut=22,fo=.1)); on(30) and (F(f(30),'clang',-3+db,.8,-.3,cut=12),F(f(30),'thump',-1+db,.9,-.3))
        on(38) and [k.P(f(33)+q*4,IM+'impactWood_light_00%d'%q,-13+db,.8,-.4) for q in range(2)]; on(52) and gag and (F(f(52),'thump',0+db,.7,-.3),k.P(f(52),IM+'impactMining_002',-7+db,.9,-.3)); on(58) and F(f(58),'cloth',-12+db,1.2,-.1,cut=6); on(66) and W(f(66),0,-9+db,1.5,-.2,12); on(82) and F(f(82),'thump',-12+db,1.7,-.5)
        on(78) and [stp(f(q),-8+db,.9,-.1) for q in(78,85)]
        if gag: on(88) and (F(f(88),'squeak',-4+db,.9,-.1,cut=9),W(f(90),0,-5+db,1.1,-.1,12),F(f(92),'gasp',-9+db,.75,-.1,cut=7)); on(102) and (F(f(102),'body',3+db,.75,-.1),F(f(102),'thump',2+db,.8,-.1),F(f(103),'gasp',-10+db,.6,-.1,cut=8)); books and [on(116+t_) and book(f(116)+t_,-3+db-q*.8,(1.,.8,1.25,.9,1.15)[q],.35) for q,t_ in enumerate((0,2.6,5.,8.4,12.5))]
    a=A['r1']; [F(a+f,'thump',-7,1.5,-.3) for f in(11,26)]; [F(a+f,'click',-9,.7,-.3,cut=4) for f in(11,26)]
    for r in range(4):
        t=a+34+66*r; PU=(26,24,8,14)[r]; H=PU+20; r and back(t,-1); F(t+PU+1,'slap',-14,1.3,0,cut=3); [k.P(t+PU+2+q*3,IM+'impactGlass_light_00%d'%q,-20,1.5,0) for q in range(2)]; r<3 and china(t+H)
        r==0 and F(t+H+3,'gasp',-9,1.4,-.2,cut=6); r==1 and F(t+H+3,'gasp',-9,1.5,-.2,cut=6)
        if r==2: F(t+25,'slap',-13,1.2,.1,cut=3); F(t+42,'smash',-7,1.2,.1,cut=12); [F(t+43+q*2,'pencil' if 0 else 'click',-11,1.3,.1,cut=3) for q in range(3)]; F(t+37,'slap',-13,1.2,.3,cut=3); [F(t+54+q*7,'thump',-6-3*q,1.5+.1*q,.3) for q in range(3)]; F(t+4,'purr',-12,1.2,.1,cut=30)
        if r==3: W(t,21,-5,1.3,-.2,8); F(t+24,'cloth',-8,1.1,-.2,cut=6); F(t+29,'slap',-6,1.3,0,cut=4); k.P(t+29,IM+'impactGlass_light_001',-10,1.2,0)
    a=A['r2']; [k.P(a+4+q*4,RP+'metalClick',-22,.8,-.2) for q in range(0)]; [F(a+6+q*5,'page',-15+q,1.5,-.2,cut=4) for q in range(6)]; F(a+34,'page',-3,.8,-.2,cut=12); [F(a+40+q*5,'page',-8,1.1+.05*q,-.2,cut=6) for q in range(9)]; F(a+34,'wind',-12,1.2,-.1,cut=62,fi=.3,fo=.1,room=0); F(a+36,'gasp',-9,1.4,.2,cut=6)
    arrive(A['r3'],0,138); F(A['r3']+7,'gasp',-9,1.4,.3,cut=6); back(A['r3']+136,-2)
    a=A['r4']; arrive(a,64,131); W(a,12,-9,1.4,.1,8); F(a+28,'scream_02',-6,1.15,.3,cut=18); F(a+29,'rumble',-9,1.4,.3,cut=22,fo=.2); F(a+53,'crashw',0,.9,.8,cut=20); F(a+54,'body',-1,1.,.8); back(a+70,-2)
    a=A['r5']; arrive(a,46,88,-3); [F(a+f,'cloth',-14,1.3,.3,cut=5) for f in(13,28)]; back(a,-7)
    a=A['r5b']; arrive(a,80,118,-3,1,0); F(a+8,'sip',-5,1.2,.4,cut=12); k.P(a+32,IM+'impactGlass_light_002',-10,1.1,.4); back(a,-7)
    a=A['r6']; arrive(a,24,88,0,0); roll(a+1,a+20,-9,1.2,-.2); F(a+22,'slap',-3,.9,-.3,cut=5); F(a+22,'thump',-6,1.3,-.3); roll(a+34,a+54,-9,1.2,.1); F(a+56,'slap',-8,1.4,.2,cut=4); [F(a+68+q*7,'creak',-14,1.3,-.1,cut=6) for q in range(3)]; F(a+92,'step',-9,.9,-.1,cut=5); F(a+100,'slap',-9,1.1,0,cut=5); [F(a+112+q*6,'cloth',-13,1.3,0,cut=4) for q in range(6)]; F(a+116,'gasp',-12,.7,-.1,cut=12); back(a+158,0)
    a=A['r7']; [k.P(a+4+q*6,RP+'metalClick',(-7,-11)[q%2],(1.5,1.25)[q%2],-.1) for q in range(13)]; F(a+20,'gasp',-13,.55,-.3,cut=14); F(a+36,'cloth',-11,1.2,.2,cut=6); F(a+44,'page',-6,1.,.2,cut=8); F(a+84,'gasp',-8,1.5,.2,cut=5); [F(a+88+q*6,'cloth',-14,1.4,-.3,cut=4) for q in range(3)]
    a=A['r8']; F(a+10,'rub',-5,.8,0,cut=16); F(a+28,'rub',-3,1.,0,cut=16); [F(a+f,'squeak',-13,1.1,.3,cut=5) for f in(18,30,40)]; F(a+46,'corkw',3,.7,0); F(a+46,'twang',-1,1.1,0,cut=10); F(a+47,'gasp',-8,1.4,.2,cut=6); F(a+48,'wind',-10,1.05,0,cut=94,loop=1,fi=.5,fo=.05,room=0); [F(a+50+q*6,'page',-9,1.+.06*(q%4),.5*(-1)**q,cut=6) for q in range(14)]; F(a+50,'metal_spinning',-7,.9,0,cut=90,loop=1,fi=.8,fo=.1); F(a+56,'scream_08',-8,.82,-.2,cut=18); F(a+60,'scream_02',-7,1.2,.2,cut=14); F(a+64,'meow',-5,1.1,-.3,cut=12); F(a+77,'thump',1,.8,0); F(a+79,'thump',-3,1.2,.1)
    [F(a+86+q*4,'creak',-9,.9+.1*q,-.1,cut=5) for q in range(2)]; F(a+96,'wood_break',0,1.2,-.1,cut=10); F(a+97,'twang',-7,1.6,-.1,cut=8); F(a+111,'scream_09',-5,1.1,.1,cut=20); F(a+126,'boom',-5,1.3,0,cut=16); W(a,128,0,.7,0,16)
    a=A['r9']; F(a,'wind',-13,1.,0,cut=152,loop=1,fi=.1,fo=.2,room=0); F(a,'metal_spinning',-8,1.1,0,cut=150,loop=1,fi=.1,fo=.2); [W(a,8+q*13,-8,.9+.07*(q%5),.6*(-1)**q,12) for q in range(10)]; F(a+4,'scream_01',-8,1.15,.2,cut=30); [k.P(a+24+q*3.4,RP+'metalClick',-9,1.3+.1*(q%2),-.1) for q in range(5)]; W(a,46,-8,1.4,-.4,10); F(a+58,'cloth',-9,1.2,.1,cut=5); F(a+66,'metal_latch',1,1.,0); F(a+66,'thump',-4,1.3,0); [F(a+108+q*6,'creak',-5+q*.6,.7+.06*q,0,cut=9) for q in range(6)]; F(a+112,'metal_sliding',-4,.7,0,cut=38,fo=.2); F(a+146,'boom',-6,1.3,0,cut=10)
    a=A['r10']; F(a+24,'whoosh',-11,.8,-.1,cut=12); F(a+26,'boom',-15,1.6,-.1,cut=12); [stp(a+46+q*7,-17,1.2,.1*(-1)**q) for q in range(5)]; [F(a+f,'page',-13,1.2,0,cut=5) for f in(66,)]; F(a+78,'cloth',-13,1.5,-.3,cut=4); F(a+90,'thump',-11,1.7,-.3); F(a+94,'meow',-9,1.15,-.3,cut=6); F(a+97,'meow',-9,1.2,.3,cut=6); F(a+116,'sip',-15,2.,0,cut=4); [F(a+f,'gasp',-14,.8,0,cut=5) for f in(8,)]
    a=A['r11']; [F(a+t+2,'slap',-12,1.3,.1,cut=3) for t in(22,42,62,82)]; F(a+84,'gasp',-7,1.4,.2,cut=6); F(a+104,'scream_11',-5,1.15,.2,cut=20); W(a,102,-6,1.2,.2,8); F(a+140,'page',-13,1.7,.1,cut=4); F(a+158,'gasp',-13,.8,.2,cut=10); F(a+176,'slap',-13,1.5,.1,cut=3)
    a=A['r12']; F(a+10,'cloth',-11,1.5,.1,cut=6); F(a+32,'gasp',-9,1.7,0,cut=5); [F(a+56+q*7,'cloth',-13,1.5+.1*q,-.1,cut=5) for q in range(4)]; F(a+80,'cloth',-9,1.6,-.1,cut=5); F(a+110,'gasp',-9,1.3,0,cut=18,fi=.05,fo=.2); F(a+134,'page',-12,1.4,.1,cut=8); F(a+146,'slap',-1,1.,.1,cut=6); F(a+146,'thump',-6,1.4,.1); F(a+147,'gasp',-7,1.5,.2,cut=5); F(a+176,'cloth',-12,1.6,.1,cut=5); F(a+186,'page',-7,1.4,0,cut=6); book(a+206,-6,1.2,0)
    a=A['r13']; F(a+30,'metal_hit',-15,1.9,-.1,cut=5); [k.P(a+48+q*6.3,RP+'knifeSlice',-7,1.3,.1) for q in range(3)]; F(a+86,'gasp',-13,.8,.2,cut=14,fo=.2); F(a+142,'slap',-13,1.4,0,cut=3); F(a+146,'gasp',-11,1.6,0,cut=5); F(a+160,'cloth',-7,1.1,.1,cut=8); F(a+162,'thump',-9,1.6,.1); F(a+184,'cloth',-10,1.,.1,cut=8); F(a+196,'gasp',-13,.65,-.3,cut=14)
    a=A['r14']; [stp(a+18+q*3.4,-5,.9,-.5+.08*q) for q in range(5)]; F(a+32,'squeak',-4,1.,-.3,cut=8); F(a+34,'gasp',-8,.75,-.3,cut=5); F(a+38,'boom',-2,1.6,0,cut=18); F(a+38,'hiss',-9,1.2,0,cut=18,fo=.4); F(a+43,'body',1,.75,-.3); F(a+52,'crashw',-7,.8,-.4,cut=18); F(a+44,'page',-9,.9,0,cut=8)
    a=A['r15']; F(a+1,'boom',-8,1.4,0,cut=14); [stp(a+f,-9,.9,-.1) for f in(29,40,52,64)]; F(a+82,'cloth',-9,1.,-.1,cut=8); W(a,100,-6,1.3,0,6); F(a+104,'thump',3,1.,0); F(a+104,'click',0,.65,0); [(F(a+t,'page',0,.75+.08*q,0),F(a+t+6,'slap',-8,1.,0,cut=4)) for q,t in enumerate((138,147,156))]; [W(a,166+q*9,-9,1.3+.1*q,.3*(-1)**q,8) for q in range(3)]; book(a+195,2,.9,.1); F(a+202,'click',-5,.7,0)
    a=A['r16']; F(a+36,'page',-12,1.8,0,cut=5); [F(a+68+q*7,'chew',-8,1.2,0,cut=6) for q in range(3)]; F(a+84,'crunch',1,1.2,0,cut=7); k.P(a+84,IM+'impactGlass_light_004',-8,.8,0); F(a+86,'gasp',-8,1.4,0,cut=6)
    a=A['r17']; F(a+27,'slap',-14,1.3,0,cut=3); china(a+46); [k.P(a+58+q*12,RP+'metalClick',(-10,-14)[q%2],(1.1,.95)[q%2],0) for q in range(9)]; F(a+116,'meow',-11,1.3,0,cut=8); F(a+138,'metal_sliding',-15,1.5,-.1,cut=9); k.P(a+148,IM+'impactTin_medium_001',-13,1.2,-.1) if os.path.exists(GS_+IM+'impactTin_medium_001.mp3') else None; [F(a+166+q*2.6,'click',-19,2.,.3-.03*q,cut=2) for q in range(22)]; F(a+194,'metal_latch',-5,.9,-.4); W(a,196,-8,1.2,-.4,7); F(a+203,'thump',0,1.,-.4); F(a+203,'squish',-1,.8,-.4,cut=12); F(a+210,'gasp',-11,1.4,-.2,cut=5); F(a+257,'plop',-6,.9,-.3)
    lv=dict(r1=-18.5,r2=-18.5,r3=-16,r4=-16,r5=-18.5,r5b=-19.5,r6=-17,r7=-19,r8=-16.5,r9=-15.5,r10=-18.5,r11=-17,r12=-18,r13=-18,r14=-17,r15=-17.5,r16=-19,r17=-19); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.3)
if __name__=='__main__':
    if len(sys.argv)<2: music()
    mix()
