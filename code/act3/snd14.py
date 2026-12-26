"""Night Wash 3. he has a tune of seven bars and it fits on top of itself, however late you come in: inside him it's sung by all the herons one after another. his mother has the same tune, four times as slow and three octaves down"""
import sys
s0=open('/home/claude/show/act3/snd12.py').read(); i=s0.index('def music():'); pre=s0[:i].replace("'cw1.py'","'cw3.py'").replace("Band('cw1'","Band('cw3'"); exec(pre)
PT=((0,.5,'G4'),(.5,.5,'A4'),(1,1,'C5'),(2,.5,'A4'),(2.5,.5,'C5'),(3,1,'D5'),(4,.5,'E5'),(4.5,.5,'D5'),(5,1,'C5'),(6,.5,'A4'),(6.5,.5,'G4'),(7,1,'A4'),(8,.5,'G4'),(8.5,.5,'A4'),(9,1,'C5'),(10,.5,'E5'),(10.5,.5,'D5'),(11,1,'E5'),(12,.5,'G5'),(12.5,.5,'E5'),(13,1,'D5'),(14,2,'C5'))
PB=('C3','G2','F2','G2','A2','E3','F2','G2','C3','E3','A2','E3','F2','G2','C3','G2'); PC=('E4 G4','E4 G4','F4 A4','D4 G4','E4 A4','E4 G4','F4 A4','D4 G4','E4 G4','E4 G4','E4 A4','E4 A4','F4 A4','D4 G4','E4 G4','E4 G4')
def puppy(f0,f1,bt=10.,l=(('kal',12,74),),k0=0,bass=None,ch_=None,hat=0,tr=0,stac=.92,v=64):
    """l: who sings it. bass, ch_: who goes along"""
    for t,d,p in PT*3 if 0 else [(t+16*r,d,p) for r in range(4) for t,d,p in PT]:
        f=f0+(t-k0)*bt
        if t>=k0 and f<f1-1: [n(i,f,min(d*bt*stac,f1-f),up(p,o+tr),w) for i,o,w in l]
    k=0
    while f0+k*bt/2<f1-2:
        f=f0+k*bt/2; q=int(k0+k/2)%16
        if k%2==0:
            if bass: n(bass,f,bt*.6,up(PB[q],tr),v)
            if hat: n('jk',f,3,0,v-4) if hat>1 else None
        else:
            if ch_: ch(ch_,f,bt*.35,' '.join(up(p,tr) for p in PC[q].split()),v-12)
            if hat: n('js' if hat>1 else 'jsh',f,2,0,v-14)
        k+=1
def pull(f0,f1,p='C4',v0=50,v1=96,st=1.3):
    """the string section goes round the drain"""
    k=0; sc=(0,2,4,7,9,12,9,7,4,2)
    while f0+k*st<f1: u=k*st/(f1-f0); n('st',f0+k*st,st,up(p,sc[k%10]+int(u*12)),v0+(v1-v0)*u); k+=1
def music():
    a=A['u1']; [n('ub',a+f*12,9,p,58) for f,p in enumerate('A2 E3 A2 C3'.split())]; [n('jh',a+k*12+8,2,0,38) for k in range(4)]; [n('hca',a+f,d,p,50) for f,d,p in((12,10,'E4'),(26,16,'A4'))]; [n('fl',a+24+k*4,4,up('A5',-k),50) for k in range(9)]; low(a+58,'E2',84,5); [n('pz',a+f,3,p,56) for f,p in((74,'E4'),(80,'G#4'),(86,'B4'),(98,'E5'))]
    a=A['u2']; [(n('wb',a+h,2,i%3,56),n('pz',a+h,3,p,62)) for i,(h,p) in enumerate(((16,'G3'),(22,'A3'),(46,'C4'),(51,'A3'),(56,'C4')))]; ch('tr',a+24,24,'E4 G4',40); [n('kal',a+f,5,p,66) for f,p in((32,'G5'),(37,'A5'),(62,'C6'),(70,'A5'))]; [n('cel',a+80+k*2,4,p,54) for k,p in enumerate('G5 C6 E6'.split())]
    a=A['u3']; [n('pz',a+f,3,p,58) for f,p in((6,'G3'),(12,'A3'),(18,'B3'))]; n('sl',a+20,14,'G4',50); n('kal',a+48,5,'G5',62); n('kal',a+53,5,'A5',62); [n('hp',a+76+k*1.4,8,p,66) for k,p in enumerate('C4 E4 G4 A4 C5 E5 G5 C6'.split())]; ch('sl',a+82,28,'C4 E4 G4 C5',66); [n('kal',a+84+t*7,d*7,up(p,12),74) for t,d,p in PT[:6]]
    a=A['u4']; [n('pz',a+f,3,p,58) for f,p in((10,'E4'),(14,'E4'),(18,'G4'),(22,'G4'))]; pull(a+30,a+64,'C4',46,92); hit(a+64,'C3 G3 C4 E4',92,3); [n('bn',a+f,5,p,64) for f,p in((74,'G2'),(80,'C3'))]; [n('kal',a+f,5,p,68) for f,p in((86,'C6'),(90,'G5'))]; n('tri',a+92,6,0,50)
    a=A['u5']; [n('ub',a+k*12,8,('A2','E3','D3','E3')[k%4],62) for k in range(5)]; hit(a+26,'E3 G#3 D4',84,3); [n('ob',a+30+k*8,6,p,58) for k,p in enumerate('B4 A4 G#4'.split())]; [hit(a+f,'E3 B3 E4',78,2) for f in(66,78,90)]; [n('kal',a+f,5,p,62) for f,p in((70,'G5'),(82,'A5'),(94,'G5'))]; puppy(a+100,a+132,8.,(('kal',12,72),),0,'pzb',None,0,v=54)
    a=A['u6']; [(n('gui',a+f,3,0,58),n('bn',a+f,4,'G2',66)) for f in(6,18)]; pull(a+30,a+50,'C4',56,94,1.2); hit(a+50,'C3 G3 C4',90,2); [n('pz',a+f,3,p,58) for f,p in((54,'E4'),(58,'C4'))]; [n('sn',a+62+k*2,1.6,0,46+k*4) for k in range(5)]; pull(a+82,a+96,'D4',62,96,1.1); hit(a+96,'D3 A3 D4',92,2); [n('tbf',a+116+k*5,5,up('E3',-2*k),60) for k in range(3)]; puppy(a+104,a+140,8.,(('kal',12,70),('pic',12,40)),0,None,None,0)
    a=A['u7']; puppy(a,a+20,7.,(('kal',12,72),),0,'pzb','pz',0,v=56); n('fl',a+22,12,'C6',62); [n('fl',a+24+k*2.4,2.4,up('C6',-(k)),58) for k in range(12)]; [n('sn',a+26+k*2.4,2,0,max(20,56-3*k)) for k in range(16)]; [n('ub',a+60+k*12,8,p,46) for k,p in enumerate('A2 E3'.split())]; low(a+76,'E2',66,8); ch('tr',a+80,38,'C4 F#4',44); n('tub',a+84,20,'C4',50); [(n('tu',a+112+k*9,6,('C3','G2')[k%2],78),n('bd',a+112+k*9,4,0,60)) for k in range(5)]; [n('kal',a+114+t*9,d*9,up(p,12),76) for t,d,p in PT[:8]]; hit(a+154,'C2 G2 C3 E3 G3 C4',112,9); [n('hp',a+166+k*1.8,8,p,64) for k,p in enumerate('C4 E4 G4 C5 E5 G5'.split())]; [n('kal',a+f,5,p,72) for f,p in((178,'G5'),(182,'C6'),(188,'E6'))]
    a=A['u8']; hit(a+5,'A2 E3 A#3 E4',92,3); ch('tr',a+8,26,'A4 A#4',56); [n('bn',a+f,5,p,64) for f,p in((30,'C3'),(40,'G2'))]; n('hca',a+48,16,'C4',52)
    a=A['u9']; puppy(a,a+84,8.4,(('kal',12,76),('cl',0,56)),0,'ub','gt',1,v=66); [n('gl',a+k*7,4,up('C6',(k*7)%12),44) for k in range(12)]; [n('st',a+84+k*1.2,1.2,('G5','A5','G5','E5')[k%4],78) for k in range(22)]; hit(a+111,'G2 D3 G3 B3',84,2); [n('pz',a+f,3,p,54) for f,p in((116,'E4'),(121,'C4'),(126,'G3'))]
    a=A['u10']; puppy(a,a+30,8.,(('kal',12,70),('bn',-12,66)),0,'tu','pz',0,v=64); hit(a+40,'E3 B3 E4',74,2); [n('cel',a+42+k*3,5,p,58) for k,p in enumerate('E6 B5 G#6 E6 B6 G#6 E6'.split())]; creep(a+60,a+96) if 0 else ch('tr',a+60,36,'E3 B3 F4',56); [n('cb',a+60+k*4,4,up('E2',k//3),66+k) for k in range(9)]
    a=A['u11']; ch('tr',a+4,80,'E4 F4',48); [n('cb',a+8+k*3,3,up('E2',k//2),60+k*2) for k in range(9)]; hit(a+41,'E3 A#3 E4 F4',92,3); [n('xy',a+46+k*1.6,1.6,('E5','F5')[k%2],64) for k in range(22)]
    a=A['u12']; hit(a+8,'A2 E3 A3',88,2); [(n('ob',a+f,4,'E5',66),n('pz',a+f,3,'E3',60)) for f in(24,32,40)]; puppy(a+44,a+66,5.5,(('kal',12,78),('bn',-12,72)),0,'tu',None,0,v=70); [n('st',a+66+k*1.2,1.2,up('E4',k),70+k*2) for k in range(18)]
    # the same tune at a gallop
    a=A['u13']; puppy(a,a+150,6.,(('fl',12,84),('xy',0,82),('tb',-12,66)),0,'tu','st',2,0,.8,86); [n('sn',a+k*3,2,0,44+16*(k%2==0)) for k in range(50)]; n('cym',a,10,0,80); n('scr',a+66,14,0,76); n('cym',a+75,10,0,84)
    a=A['u14']; [n('cb',a+k*3.2,3.,up('E2',(0,0,1,0,3,1)[k%6]),80+k*.5) for k in range(42)]; ch('tr',a,134,'E4 A#4 E5',72); [hit(a+f,'E2 B2 E3 A#3 D4',104,4) for f in(30,56,82,104)]; [n('hn',a+8+k*13,11,up('E3',k),80+k*2) for k in range(10)]; [n('kal',a+f+k*3,4,up(p,12),70) for f in(40,66,92) for k,p in enumerate(('G4','A4','C5'))]
    a=A['u15']; [n('ub',a+k*10,7,p,68) for k,p in enumerate('A2 E3 A2 C3 D3 A2 E3 G#2'.split())]; [n('jh',a+k*10+6.6,2,0,46) for k in range(8)]; [n('hca',a+f,d,p,62) for f,d,p in((4,6,'E4'),(12,4,'G4'),(18,8,'A4'))]; [n('tbf',a+f,8,p,72) for f,p in((28,'E3'),(44,'F3'),(60,'G3'))]; [n('st',a+66+k,1,up('A3',k),60+k*3) for k in range(14)]; hit(a+80,'A2 E3 A3 C#4 E4',98,4); [n('pz',a+f,3,p,56) for f,p in((94,'A3'),(100,'C4'),(106,'E4'),(112,'A4'))]
    a=A['u16']; pull(a,a+30,'E4',70,104,1.1); hit(a+30,'C2 G2 C3 E3',112,4); [n('hn',a+34+k*8,8,up('C3',k*2),84+k*3) for k in range(7)]; pull(a+44,a+96,'C4',66,112,1.2); [n('tim',a+44+k*2.2,2,'C3' if k%2 else 'G2',60+k*2) for k in range(23)]; hit(a+96,'C2 G2 C3 E3 G3 C4',122,10); n('gong',a+96,40,0,96); [n('hca',a+118,24,'E4',42)]
    # inside: each heron starts two beats after the one in front
    a=A['u17']; [[n(ins,a+6+(t+2*j)*10.5,min(d*10.5,172-6-(t+2*j)*10.5),up(p,o),v) for t,d,p in PT if 6+(t+2*j)*10.5<168] for j,(ins,o,v) in enumerate((('cl',0,72),('fl',12,62),('cel',12,58),('gl',24,48),('tri',0,0)[:3] if 0 else ('gl',24,44)))]; ch('sl',a,84,'C3 G3 E4',52); ch('sl',a+84,86,'F3 C4 A4',52); ch('ch',a,170,'C4 G4',46); [n('hp',a+k*5.25,8,('C4','G4','C5','E5','G5','E5','C5','G4')[k%8],46) for k in range(32)]; hit(a+96,'A2 E3 A#3',66,2)
    a=A['u18']; [(n('tu',a+k*16,14,p,72),n('bcl',a+k*16,14,p,66)) for k,p in enumerate('C3 A#2 A2 G#2 G2 F#2 F2'.split())]; [n('vc',a+4+t*12,d*12,up(p,-13),56) for t,d,p in PT[:8]]; [n('cui',a+h,8,1,56) for h in(24,60)]
    a=A['u19']; n('whs',a+16,16,0,0) if 0 else None; [n('ub',a+f,6,p,60) for f,p in((2,'A2'),(8,'E2'))]; hit(a+44,'E3 B3 E4',70,2); [n('sn',a+48+k*1.6,1.4,0,40+k*5) for k in range(6)]; [n('st',a+56+k,1,up('C5',-k),70) for k in range(11)]; hit(a+68,'C1 C2 G2 C3',126,8); n('gong',a+68,30,0,104); [n('kal',a+f,5,p,64) for f,p in((92,'G5'),(98,'C6'))]
    a=A['u20']; [n('ub',a+k*10,7,p,64) for k,p in enumerate('A2 E3 A2 E3 A2 E3 A2'.split())]; [(n('vsl',a+f,8,0,48),n('sxo',a+f+2,5,p,60)) for f,p in((24,'A4'),(34,'C5'),(44,'D5'),(54,'D#5'))]; ch('tr',a+64,36,'A3 D#4',50); [n('bn',a+68+k*6,5,up('A2',k),58) for k in range(5)]
    a=A['u21']; [n('st',a+20+k*1.4,1.4,up('C5',(k%6)*2),62) for k in range(24)]; n('tu',a+56,5,'C3',74); ch('sl',a+62,14,'C4 E4 G4',50); ch('tr',a+74,14,'C4 F#4',58); [n('wb',a+74+k*4,2,1,46+k*4) for k in range(4)]
    a=A['u22']; [n('st',a+20+k*2,2,up('C3',k//2),50+k*1.2) for k in range(42)]; ch('tr',a+24,80,'C4 F#4 C5',72); [n('hn',a+40+k*8,8,up('C4',k),76+k*4) for k in range(8)]; [n('tim',a+48+k*2,2,'G2',56+k*2) for k in range(28)]; n('scr',a+64,40,0,104); [n('fl',a+66+k*1.6,1.6,up('C6',k%3),74) for k in range(22)]
    a=A['u23']; ch('tr',a,12,'C4 F#4 C5 F#5',92); hit(a+12,'C1 C2 G2 C3 E3 G3 C4 E4',127,26); n('gong',a+12,50,0,114); [n('tp',a+f,d,p,104) for f,d,p in((14,5,'G4'),(20,5,'C5'),(26,16,'E5'))]; [n('hp',a+16+k*1.1,8,p,84) for k,p in enumerate(('C6 G5 E5 C5 G4 E4 C4 G3 '*3).split())]; [n('st',a+18+k*1.2,1.2,up('G5',-(k%20)),84) for k in range(36)]; [n('kal',a+f,5,p,72) for f,p in((70,'G5'),(76,'A5'),(82,'C6'))]
    a=A['u24']; [n('tbf',a+2+k*4,4,up('G3',-2*k),66) for k in range(3)]; [n('ub',a+k*12+16,8,p,64) for k,p in enumerate('A2 E3 C3 E3 A2 E3 F2 E2 A2 E3'.split())]; [ch('gt',a+k*12+22,3,p,50) for k,p in enumerate(('A3 C4 E4','A3 C4 E4','G3 C4 E4','G#3 B3 E4','A3 C4 E4','A3 C4 E4','A3 C4 F4','G#3 B3 E4','A3 C4 E4'))]; puppy(a+44,a+96,8.,(('kal',12,70),),0); [n('ob',a+f,d,p,62) for f,d,p in((60,8,'E4'),(70,6,'G4'),(78,14,'D#4'))]; hit(a+98,'A2 E3 A#3 E4',82,3)
    a=A['u25']; [[n(ins,a+6+t*30,d*30,up(p,o),v) for t,d,p in PT[:6]] for ins,o,v in(('tb',-24,84),('cb',-24,96),('tu',-24,84),('hn',-12,76))]; ch('ch',a+10,110,'C4 G4 C5',66); n('gong',a+10,60,0,84); ch('tr',a+6,60,'C3 G3',70); ch('sl',a+66,56,'F3 C4 F4 A4',66); [n('kal',a+66+t*7,d*7,up(p,12),64) for t,d,p in PT[:10]]
    a=A['u26']; [n('gt',a+k*8,14,p,56) for k,p in enumerate(('C3 G3 E4 G3 A2 E3 C4 E3 F2 C3 A3 C3 G2 D3 B3 D3 C3 G3 E4 G3 F2 C3 A3').split())]; [n('vc',a+t*11.6,d*11.6,up(p,-12),70) for t,d,p in PT if t<15.6]; [n('hp',a+t*11.6,8,up(p,0),56) for t,d,p in PT if t<15.6]; ch('sl',a+92,94,'F3 A3 C4 E4',50); [n('gl',a+162+k*3,8,p,52) for k,p in enumerate('G5 C6 E6'.split())]
    a=A['u27']; ch('sl',a,50,'C3 G3 C4 E4 G4',76); ch('sl',a+50,46,'F3 A3 C4 F4 A4',78); ch('sl',a+96,50,'C3 G3 C4 E4',64); [n(i,a+4+t*9.4,d*9.4,up(p,o),v) for t,d,p in PT if t<14 for i,o,v in(('vn',12,74),('hn',-12,66),('fl',12,60))]; [n('hp',a+k*3,8,('C4','E4','G4','C5','E5','G5','E5','C5')[k%8],56) for k in range(32)]; ch('ch',a+14,80,'C4 G4 C5 E5',60); [n('gl',a+112+k*4,8,p,50) for k,p in enumerate('C7 G6 E6 C6 G5'.split()) if 0 or p!='C7']
    a=A['u28']; [n('cel',a+4+k*2.4,6,up('C6',-k),52) for k in range(9)]; [n('gl',a+f,10,p,64) for f,p in((26,'C6'),(30,'G6'),(35,'E6'))]; puppy(a+42,a+84,8.,(('kal',12,66),),0,'pzb',None,0,v=50)
    a=A['u29']; [n('pz',a+k*7,3,p,56) for k,p in enumerate('A2 r E3 r C3 r E3 r A2'.split()) if p!='r']; [n('bn',a+k*7+3.5,3,p,50) for k,p in enumerate('r A3 r G#3 r A3 r E3'.split()) if p!='r']; [n('hp',a+64+k*3,8,p,56) for k,p in enumerate('C4 E4 G4 C5'.split())]; [n('kal',a+80+t*8,d*8,up(p,12),64) for t,d,p in PT[:4]]; [n('pz',a+104+k*6,3,p,54) for k,p in enumerate('C4 A3 G3 E3 C3'.split())]; hit(a+150,'E3 A#3 E4',72,2); shuffle(a+162,a+204,12,64,(('whi',12),),0,1,1,1)
    a=A['u30']; ch('sl',a+4,60,'C3 G3 E4',46); [n('whi',a+10+t*9.5,d*9.5,up(p,12),58) for t,d,p in PT if t<15.4]; [n('gt',a+10+k*9.5,12,p,54) for k,p in enumerate('C3 E4 G3 E4 F2 A3 C3 A3 A2 C4 E3 C4 F2 A3 G2 B3'.split())]; ch('sl',a+64,60,'F3 C4 A4',46); [n('cel',a+f,8,p,58) for f,p in((52,'G5'),(56,'C6'))]; [n('kal',a+f,6,p,72) for f,p in((143,'G5'),(147,'A5'),(151,'C6'))]; ch('gt',a+162,10,'C3 G3 E4 G4 C5',72); n('ub',a+162,10,'C3',74); n('gl',a+165,10,'C7' if 0 else 'E6',56)
    b.save()
def mix():
    from fcs import FC
    k=Kit('cw3',N); F=FC(k); W=lambda a,f,db=-4,r=1.,p=0,c=None,**q:F(a+f,'whoosh',db,r,p,cut=c,**q)
    def step(a,f,db=-6,r=1.,p=0): F(a+f,'footstep_dirt',db,r,p)
    def yip(a,f,db=-6,r=1.7,p=0): F(a+f,'bark',db,r,p,cut=7,room=.4)
    def hops(a,f0,f1,per,db=-9,r=1.2,p=0): [F(a+f,'thud',db,r,p) for f in range(f0+per,f1,per)]
    def eat(a,f0,f1,db=0,p=0): F(a+f0,'whoosh',db,.6,p,cut=f1-f0,loop=1,fi=(f1-f0)/24.*.8,fo=.04); F(a+f1,'gulp',db+4,.9,p,room=.4)
    a=A['u1']; [F(a+f,'snore',-9,.9,-.1,cut=20) for f in(4,)]; W(a,24,-6,.7,.2,34,fi=.8); F(a+58,'thud',4,.8,.2,room=.5); F(a+58,'crunch',-6,.7,.2,cut=6); F(a+58,'pop',-9,1.7,-.1,cut=3); F(a+94,'snore',-10,.9,-.1,cut=20)
    a=A['u2']; [(F(a+h,'thud',-3,1.2,0),F(a+h,'cloth_mask_removed',-7,.9,0,cut=6)) for h in(16,22,46,51,56)]; F(a+82,'squeak',-9,1.5,0,cut=5)
    a=A['u3']; F(a+20,'creak',-6,1.1,0,cut=12); yip(a,82,-4,1.9); F(a+44,'cloth_mask_removed',-10,1.,0,cut=8)
    a=A['u4']; [F(a+f,'sneeze',-14,1.9,0,cut=4) for f in(10,14,18,22)]; eat(a,30,64,2); F(a+34,'crunch',-3,.8,0,cut=26,loop=1); F(a+86,'burp',-1,1.6,0,cut=9)
    a=A['u5']; [F(a+h,'cloth_mask_removed',-6,1.2,-.3,cut=7) for h in(6,14)]; hops(a,0,27,9,-12,1.4,.2); F(a+26,'slap',-6,1.1,-.2); [W(a,f,-9,1.5,-.1,5) for f in(66,78,90)]; yip(a,106,-7,1.8,.2)
    a=A['u6']; [F(a+f,'cloth_mask_removed',0,.8,.1,cut=9) for f in(6,18)]; yip(a,10,-8,1.8,.2); eat(a,30,50,2,.2); F(a+34,'creak',-4,1.2,.1,cut=14); eat(a,82,96,2,.2); F(a+84,'creak',-4,1.2,.1,cut=11); yip(a,56,-7,1.7,.2); yip(a,106,-6,1.6,.2); F(a+104,'burp',-5,1.4,.2,cut=8)
    a=A['u7']; yip(a,2,-7,1.8,-.1); yip(a,12,-6,1.8,-.1); W(a,20,-1,1.1,-.2,12); hops(a,26,56,6,-14,1.5,.1); [step(a,28+q*3,-10-q,1.6,.1+.02*q) for q in range(9)]; F(a+76,'pop',-8,.6,.3); hops(a,110,148,9,-8,1.1,.2); F(a+112,'cloth_mask_removed',-3,.6,.2,cut=36,loop=1); F(a+154,'boom',4,.7,.3,room=.6); F(a+154,'thud',2,.7,.3); yip(a,170,-3,1.6,.1); yip(a,178,-5,1.7,.1)
    a=A['u8']; F(a+5,'gasp',0,1.2,-.2,cut=12); F(a+40,'slap',-14,1.6,-.2)
    a=A['u9']; F(a,'water_moving_through',-5,1.1,.1,cut=84,loop=1,fi=.2); [F(a+q*8,'cloth_mask_removed',-3,1.3,0,cut=6) for q in range(10)]; yip(a,14,-9,1.8,.1); yip(a,62,-9,1.8,.1); F(a+84,'flap',2,1.4,.1,cut=26,loop=1); F(a+84,'splash',0,1.1,.1); F(a+110,'splat' if 'splat' in F.d else 'squish',-1,1.1,.4); F(a+122,'pop',-9,1.7,.4,cut=3)
    a=A['u10']; hops(a,0,30,14,-5,.9,.1); F(a+41,'gasp',-6,1.6,.1,cut=9); [F(a+f,'drip',-3,1.,.1,room=.6) for f in(74,92)]
    a=A['u11']; F(a+8,'cloth_mask_removed',-8,.6,.3,cut=16); yip(a,28,-1,1.2,.3); [F(a+f,'glass_ding',-9,1.7+.1*(i%2),-.1,cut=3) for i,f in enumerate(range(42,82,4))]
    a=A['u12']; W(a,2,-3,1.2,-.3,8); F(a+9,'glass_ding',-3,1.1,-.2); [W(a,f,-9,1.6,-.2,5) for f in(24,32,40)]; hops(a,20,86,10,-6,.95,.2); yip(a,48,-3,1.3,.2); [step(a,68+q*3,-4,1.3,-.1) for q in range(6)]
    a=A['u13']; [step(a,q*3.4,-3,1.25,max(-.6,min(.6,(-.7+q*.07) if q<21 else (.7-(q-22)*.07)))) for q in range(43)]; [F(a+f,'thud',1,.75,p) for f,p in((16,-.5),(32,-.1),(48,.3),(64,.6),(96,.5),(112,.1),(128,-.3),(144,-.6))]; [yip(a,f,-1,1.1,p) for f,p in((26,-.3),(54,.4),(104,.3),(136,-.4))]; [F(a+q*9,'glass_ding',-12,1.5,0,cut=3) for q in range(16)]; eat(a,38,48,0,.3); eat(a,112,120,0,0)
    a=A['u14']; F(a,'whoosh',-1,.5,0,cut=134,loop=1,fi=.4,fo=.2); [F(a+f,'creak',2,.5,-.4,cut=16) for f in(20,50,78,100)]; F(a+4,'hen',-3,1.1,-.4,cut=16); F(a+58,'hen',-3,1.15,-.4,cut=16); [yip(a,f,1,1.,.3) for f in(30,56,82,104)]; F(a+10,'flap',-4,1.2,-.3,cut=110,loop=1)
    a=A['u15']; F(a,'whoosh',-7,.6,.2,cut=84,loop=1,fi=.2,fo=.2); F(a,'flap',-7,1.2,.1,cut=84,loop=1); [F(a+f,'sipping',1,.8,0,cut=10) for f in(28,44,60)]; F(a+82,'sipping',4,1.2,0,cut=16); F(a+98,'gulp',0,.8,0)
    a=A['u16']; F(a+4,'scream',0,1.1,-.3,cut=20,fo=.4); eat(a,6,30,3,.1); F(a+34,'creak',3,.45,0,cut=40,loop=1); eat(a,44,96,5,.1); F(a+50,'smash',0,.8,0); F(a+62,'crunch',2,.6,0,cut=30,loop=1); F(a+74,'clang',-2,.7,.1); F(a+118,'burp',-2,.7,.2,cut=14)
    a=A['u17']; W(a,0,-16,.5,0,160,loop=1,fi=1.,fo=1.); [F(a+f,'slap',-8,1.3,p) for f,p in((80,.1),(88,.1),(81.5,-.2),(89.5,-.2))]; F(a+96,'gasp',-2,1.2,-.1,cut=10); F(a+98,'gasp',-9,1.4,.2,cut=8); F(a+100,'gasp',-14,1.6,.3,cut=8)
    a=A['u18']; [F(a+f,'gulp',3,.45,.1) for f in(10,44,84)]; [F(a+h,'burp',-1,.55,.1,cut=9) for h in(24,60)]; F(a+4,'creak',-6,.5,.1,cut=40)
    a=A['u19']; F(a+17,'bird',2,1.4,-.3,cut=16); F(a+56,'whoosh',-2,.5,.1,cut=12); F(a+68,'boom',5,.55,.1,room=.7); F(a+69,'smash',-8,.7,0); F(a+79,'thud',-4,1.2,-.3); yip(a,94,0,1.,.2)
    a=A['u20']; [(W(a,f,-10,1.5,.1,6),F(a+f+5,'drip',2,1.1,-.1),F(a+f+7,'squish',-10,1.6,-.1)) for f in(24,34,44,54)]; F(a+64,'hiss',-5,1.1,-.1,cut=36,fi=.5,fo=.4)
    a=A['u21']; F(a+20,'sipping',4,.8,0,cut=16); F(a+34,'sipping',4,.7,.1,cut=20); F(a+55,'gulp',4,.55,.1,room=.5)
    a=A['u22']; F(a+48,'hiss',2,.8,0,cut=56,loop=1,fi=.4); [F(a+h,'burp',1,.7,0,cut=8) for h in(66,82)]; F(a+40,'rumble',-2,1.,0,cut=64,loop=1,fi=1.6); F(a+52,'creak',-3,.6,0,cut=44,loop=1)
    a=A['u23']; F(a+12,'burp',9,.42,.1,cut=40,room=1.); F(a+12,'boom',4,.5,0,room=.9); W(a,12,4,.5,0,46,loop=1,fo=.6); F(a+44,'smash',1,.7,.1); F(a+50,'thud',2,.7,0); [W(a,f,-5,1.2,p,10) for f,p in((18,-.5),(24,.5),(30,-.3))]; F(a+34,'boing',-2,.8,-.2,cut=20); yip(a,72,-5,1.8,.2)
    a=A['u24']; F(a+2,'boom',0,.7,0,room=.5); F(a+4,'clang',-6,.8,.3); F(a+30,'glass_ding',0,1.,.4); F(a+30,'slap',-6,1.2,.4); hops(a,44,110,12,-11,1.4,0); yip(a,52,-8,1.8,0); F(a+98,'gasp',-2,1.,.2,cut=10); F(a+60,'creak',-8,1.2,0,cut=20)
    a=A['u25']; F(a+8,'rumble',4,.8,0,cut=80,loop=1,fi=1.5,fo=.8); [F(a+f,'glass_ding',-12,1.6,-.3,cut=3) for f in range(16,64,6)]; [yip(a,f,-5,1.8,.1) for f in(68,80,92,104)]
    a=A['u26']; hops(a,0,15,7,-12,1.4,.1); [F(a+q*7+30,'cloth_mask_removed',-7,1.1,.2,cut=5) for q in range(3)]; yip(a,40,-9,1.8,.1); F(a+82,'squeak',-9,.7,0,cut=10); [F(a+f,'squish',-1,1.4,-.1) for f in(103,115)]; F(a+128,'sniff' if 'sniff' in F.d else 'gasp',-10,1.4,-.3,cut=8)
    a=A['u27']; W(a,12,-8,.5,0,60,loop=1,fi=.8,fo=.8); yip(a,46,-9,1.9,0); F(a+82,'pop',-9,1.2,0)
    a=A['u28']; W(a,8,-12,1.2,0,18,fi=.4); F(a+26,'clang',-8,1.7,0,cut=22,room=.5); [F(a+f,'glass_ding',-7,1.5+.1*i,0,cut=5) for i,f in enumerate((30,34,38,42))]
    a=A['u29']; F(a+4,'snore',-8,.9,-.3,cut=22); F(a+52,'snore',-9,.9,-.3,cut=22); F(a+104,'snore',-9,.9,-.3,cut=22); [step(a,q*6.3,-11,1.5,-.4+.07*q) for q in range(9)]; F(a+78,'glass_ding',-10,.7,.2,cut=4); [step(a,106+q*6.3,-11,1.5,.2-.05*q) for q in range(4)]; F(a+138,'pop',-7,1.7,-.3,cut=3); F(a+150,'gasp',-7,1.2,0,cut=8); [F(a+166+q*7.5,'cloth_mask_removed',-4,.9,.2,cut=8) for q in range(5)]
    a=A['u30']; F(a+88,'sipping',-4,1.1,.3,cut=20,room=.8); F(a+108,'sipping',-4,1.2,.4,cut=30,room=.8,loop=1); yip(a,146,-12,1.9,.5)
    lv=dict(u1=-23,u2=-23,u3=-20.5,u4=-20,u5=-21,u6=-19.5,u7=-19.5,u8=-20,u9=-17.5,u10=-20.5,u11=-20,u12=-18.5,u13=-15.5,u14=-17,u15=-19,u16=-16.5,u17=-18.5,u18=-20,u19=-18.5,u20=-20.5,u21=-20,u22=-17.5,u23=-16.5,u24=-19,u25=-17,u26=-18.5,u27=-16.5,u28=-20,u29=-20.5,u30=-19); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.3)
if __name__=='__main__':
    if len(sys.argv)<2: music()
    mix()
