"""Empty: when the colour goes, the band goes with it, one instrument at a time. inside, somebody finds the first note again"""
import sys
src=open('/home/claude/show/act3/snd2.py').read(); src=src[:src.index('def part_one()')].replace('ep4.py','ep11.py').replace("Band('pl2'","Band('pl11'"); exec(src)
import random
R=random.Random(9)
WM='E4 r G4 B4 A4 G4 A4 r C5 B4 A4 F#4 G4 r B4 E5 D5 B4 C5 A4 F#4 G4 r r'.split()
def tune(f0,bt,i,v,k0=0,k1=14,oc=0,leg=.95):
    """his tune, as slow as one likes, without anybody else"""
    s0=TH[k0][0]; [n(i,f0+(s-s0)*bt,d*bt*leg,up(p,12*oc),v) for s,d,p in TH[k0:k1]]
def ask(f,i='oca',v=60,sp=7,oc=0,end=0):
    """the empty one asks: three notes that don't arrive. later, a fourth"""
    [n(i,f+t*sp,d*sp,up(p,12*oc),v) for t,d,p in ((0,.9,'E4'),(1,.9,'B4'),(2,2.4,'A4'))]; (n(i,f+4.4*sp,sp*4,up('G4',12*oc),v) if end else None)
def heart(f0,f1,bt,v=70): k=0; [ (n('tim',f0+k*bt,4,'E2',v if k%2==0 else v-10)) for k in range(int((f1-f0)/bt))]
def music():
    a=A['a1']; theme(a,a+104,7.4,(('cl',0),),64); [n('pzb' if 0 else 'cb',a+k*14.8,5,('E2','B2','E2','A2','E2','B2','E2')[k%7],60) for k in range(7)]; [(hit(a+f,ps,88,5),n('sn',a+f-4,3,0,60)) for f,ps in((13,'E3 B3 E4'),(43,'G3 D4 G4'),(75,'A3 E4 A4'))]
    a=A['a2']; n('vn',a+10,9,'B4',60); [n('ob',a+f,d,p,58) for f,d,p in((18,10,'E4'),(30,10,'G4'),(42,14,'F#4'))]; n('gl',a+66,9,'B6',58); ch('sl',a+62,20,'E3 G3 B3',50)
    a=A['a3']; [n('pz',a+f,3,p,64) for f,p in((6,'E4'),(12,'F#4'),(18,'G4'),(26,'F#4'),(30,'E4'),(34,'B3'))]; [n('wb',a+40+k*4,2,0,50) for k in range(4)]; hit(a+56,'E3 B3',80,2); n('cl',a+62,8,'E4',58)
    a=A['a4']; theme(a,a+64,8,(('tb',0),),92); drums(a,a+56,8,86,False); bass(a,a+48,8,90); [n('tb',a+64+k*5,5,p,86-14*k) for k,p in enumerate(('A3','G3','F#3'))]; ch('tr',a+70,42,'E5 F5',44); n('oca',a+84,22,'E4',52)
    a=A['a5']; [n(i,a+16+k*4.5,9,p,66-k*3) for k,(i,p) in enumerate((('tp','B4'),('fl','A4'),('cl','G4'),('vn','F#4'),('ob','E4'),('bn','D4'),('vc','B3')))]; [n('bn',a+f,4,p,60) for f,p in((52,'E3'),(57,'F3'),(62,'E3'))]; ch('tr',a+70,10,'E4 F4 B4',66); [n('hp',a+76+k*2.6,8,p,60-k*2) for k,p in enumerate('E6 B5 A5 G5 E5 B4 A4 G4 E4 B3'.split())]
    a=A['a6']; [n('cel',a+f,5,p,64) for f,p in((2,'G5'),(8,'E5'),(14,'G5'),(20,'A5'),(26,'G5'))]; [n('cel',a+f,5,p,40) for f,p in((44,'G5'),(56,'E5'))]; [n('fl',a+f,d,p,52) for f,d,p in((74,10,'E5'),(84,16,'D#5'))]; [n('hp',a+94+k*2.4,8,p,56-k*3) for k,p in enumerate('B5 G5 E5 B4 G4 E4 B3 G3'.split())]
    a=A['a7']; [n('cb',a+k*4,4.2,('E2','F2')[k%2],72+k) for k in range(12)]; ch('tr',a,46,'E3 F3 B3',66); n('tbf',a+4,40,'E3',80); n('gong',a+2,30,0,74); hit(a+50,'E2 B2',84,3); ask(a+66,'oca',62,8)
    a=A['b1']; [n('sn',a+k*3,2,0,54+(k%4==0)*18) for k in range(26)]; [n('hn',a+24+f,d,p,84) for f,d,p in((0,5,'E3'),(6,3,'G3'),(9,3,'A3'),(12,14,'B3'))]; [n('tim',a+f,3,'E2',88) for f in(24,40,50)]; ask(a+62,'oca',50,6)
    a=A['b2']; ch('tr',a,34,'E4 G4 B4',56); [n('gl',a+14+k*2,4,p,54) for k,p in enumerate('E5 G5 B5 E6'.split())]; [n('pz',a+f,3,p,64) for f,p in((44,'E4'),(54,'D#4'),(64,'D4'))]; n('bn',a+66,16,'C#3',68); [n('bn',a+72+k*3,2.4,('E3','F3')[k%2],56) for k in range(8)]
    a=A['b3']; [n('pz',a+f,3,p,66) for f,p in((2,'E4'),(6,'B3'),(14,'E4'),(17,'F4'),(20,'E4'),(23,'F4'),(26,'E4'))]; [n('bn',a+f,d,p,64) for f,d,p in((34,6,'E3'),(41,6,'G3'),(48,10,'B3'))]; ask(a+66,'oca',60,7); [n('pz',a+f,3,p,60) for f,p in((96,'G4'),(104,'F#4'))]; [n('bn',a+f,d,p,62) for f,d,p in((112,6,'E3'),(119,10,'B2'))]
    a=A['b4']; [n('tim',a+k*2.4,2,'E2',56+k*5) for k in range(9)]; change(a+22,('bs','tp'),112); [n('tbf',a+88+k*8,8,up('E4',-k),78-8*k) for k in range(4)]; n('tri',a+98,8,0,60); [n('bn',a+f,3,'E3',54) for f in(124,130)]
    a=A['b5']; ask(a+4,'oca',62,7); n('oca',a+30,8,'B4',56); ch('tr',a+40,32,'E3 F3 B3',72); [n('cb',a+40+k*3,3,up('E2',k),74+k*3) for k in range(11)]; [n('sn',a+56+k*2,1.6,0,50+k*7) for k in range(8)]
    a=A['b6']; e=a+92; [n('st',a+k*2.5,2.4,up('E4',(0,1,3,1,0,-1,0,3)[k%8]+(k//16)*2),86) for k in range(36)]; [n('cb',a+k*5,4.4,('E2','E2','F2','E2','G2','F#2')[k%6],96) for k in range(18)]; drums(a,e-6,5,100,False); [ch('bs',a+f,3,p,100) for f,p in((0,'E3 B3'),(20,'E3 B3'),(35,'F3 C4'),(50,'G3 D4'),(65,'A3 E4'),(75,'B3 F#4'))]; n('scr',a+66,26,0,92)
    # her waltz, and the note it stops on
    a=A['b7']; bt=6.; [(n('cl',a+4+k*bt,bt*.95,p,62) if p!='r' else None) for k,p in enumerate(WM[:14])]; [n('ub' if 0 else 'cb',a+4+k*18,7,('E2','A2','E2','B2')[k%4],54) for k in range(5)]; [ch('hp',a+4+k*18+q,5,('G3 B3 E4','A3 C4 E4','G3 B3 E4','F#3 A3 D#4')[k%4],46) for k in range(4) for q in(6,12)]; ch('tr',a+60,22,'E4 F4',50)
    # nothing at all for a while. then one violin
    a=A['b8']; tune(a+44,13,'vn',58,0,4,0)
    a=A['b9']; tune(a+18-0,11,'vn',62,4,8,0); n('vc',a+18,44,'E3',52); [n('sn',a+48+k*4,2,0,36+k*3) for k in range(12)]; [n('hn',a+f,d,p,72) for f,d,p in((62,8,'E3'),(71,4,'G3'),(75,6,'A3'),(82,14,'B3'))]
    a=A['c1']; [n('tim',a+k*8,5,('E2','E2','B2','E2')[k%4],78) for k in range(11)]; [n('sn',a+k*4,2,0,48+(k%4==0)*14) for k in range(22)]; tune(a+2,5.6,'hn',84,0,8,-0); strings(a,a+88,8,56); [n('cb',a+k*16,14,('E2','E2','A2','B2','E2','E2')[k%6],72) for k in range(6)]
    a=A['c2']; [n('sn',a+k*2,2,0,60+k*4) for k in range(8)]; hit(a+17,'E2 B2 E3 G3 B3',118,6); theme(a+19,A['c4']+12,7.,(('bs',0),('tp',12)),108); drums(a+19,A['c4']+12,7.,104,False); bass(a+19,A['c4']+12,7.,100); gtr(a+19,A['c4']+12,7.,90)
    a=A['c4']; hit(a+16,'E3 B3 E4 G4 B4',104,8); n('gl',a+28,8,'E6',62); ask(a+36,'oca',62,7); bt=5.3; [(n('xy',a+60+k*bt/2,bt*.45,p,70) if p!='r' else None) for k,p in enumerate('G5 B5 D6 B5 G5 B5 E6 B5 G5 r D6 r'.split())]; [n('tu',a+60+k*bt*1.5,4,('G2','D2','G2','D2')[k%4],74) for k in range(4)]; [ch('gt',a+60+k*bt*1.5+bt*q,3,'G3 B3 D4',62) for k in range(4) for q in(.5,1.)]; [n('fl',a+60+f,d,p,64) for f,d,p in((0,5,'D5'),(5,5,'G5'),(11,5,'B5'),(16,10,'A5'))]; n('tbf',a+94,18,'E3',74); n('tim',a+96,12,'E2',70)
    a=A['c5']; ch('tr',a,90,'E3 F3 B3',80); [n('cb',a+k*3,3,up('E2',(k//3)),78+k) for k in range(29)]; [n('st',a+20+k*1.4,1.4,up('E4',(k//2)),62+k) for k in range(48)]; n('gong',a+6,40,0,84); [hit(a+f,ps,96,2) for f,ps in((62,'E3 B3'),(74,'F3 C4'))]; hit(a+92,'E1 E2 B2',118,3); n('tu',a+112,14,'E2',56)
    # inside
    a=A['d1']; [n('gl',a+f,16,p,44) for f,p in((10,'E6'),(38,'B5'),(62,'E6'),(86,'A5'))]
    a=A['d2']; tune(a+6,8.6,'cel',56,0,5,0); [n('cl',a+f,d,p,62) for f,d,p in((56,8,'B4'),(64,8,'E5'),(72,10,'D5'))]; [n('tim',a+f,3,'E3',74) for f in(86,93)]; ch('sl',a+98,38,'G3 B3 D4',52); n('cl',a+104,10,'B4',60); n('cl',a+114,18,'E5',64)
    # and one after the other they come back
    a=A['d3']; n('hp',a+26,20,'E3',74); n('hp',a+27,18,'B3',66); n('gl',a+28,18,'E5',52)
    g0=a+58; bt=4.
    for i,(ins,t0,L) in enumerate((('fl',58,'E5 r G5 r B5 A5 G5 r'),('xy',66,'B5 r B5 E6 r B5 r E6'),('tp',74,'E4 r r G4 A4 r B4 r'),('sax',82,'E3 G3 r A3 r B3 A3 G3'),('bcl',90,'E2 r E3 r D3 r B2 r'),('tb',96,'E3 r r E3 G3 r A3 r'))):
        k=int((t0-58)/bt)
        while g0+k*bt<a+112: p=L.split()[k%8]; (n(ins,g0+k*bt,bt*.8,p,74) if p!='r' else None); k+=1
    [(n('jh',g0+k*bt,2,0,54),(n('jk',g0+k*bt,3,0,84) if k%4==0 else None),(n('js',g0+k*bt,3,0,80) if k%4==2 and k>5 else None)) for k in range(14)]; [n('st',a+100+k*1.2,1.2,up('E4',k),60+k*4) for k in range(12)]; hit(a+114,'E2 B2 E3 G3 B3 E4',122,8)
    e=A['e1']; f0=a+118; theme(f0,e-4,8,(('bs',0),('tp',12),('sax',0)),114); drums(f0,e-4,8,110,False); bass(f0,e-4,8,106); gtr(f0,e-4,8,100); strings(f0,e-4,8,80); ch('ch',a+150,70,'E4 G4 B4 E5',84)
    a=A['e1']; n('tu',a+4,8,'E2',60); [n('pz',a+f,3,p,60) for f,p in((12,'E4'),(18,'F4'),(24,'F#4'))]; [(hit(a+t,ps,92+4*i,2),n('xy',a+t+1,2,q,84)) for i,(t,ps,q) in enumerate(((34,'E3 B3','E5'),(54,'F3 C4','F5'),(70,'F#3 C#4','F#5'),(82,'G3 D4','G5'),(92,'G#3 D#4','G#5')))]; [n('tim',a+92+k*1.5,1.4,'E2',60+k*3) for k in range(16)]; [n('st',a+96+k*1.1,1.1,up('E4',k),64+k*2) for k in range(18)]
    a=A['e2']; hit(a+3,'E1 E2 B2 E3 G#3 B3 E4 G#4',126,14); n('gong',a+3,40,0,110); f0=a+6
    for t,d,p in((0,3,'E4'),(3,1,'G#4'),(4,2,'A4'),(6,2,'B4'),(8,3,'E5'),(11,1,'D#5'),(12,4,'B4')): [n(i,f0+t*6.4,d*6.2,up(p,o),v) for i,o,v in(('tp',12,108),('hn',0,104),('st',12,96),('vn',12,90))]
    [n('hp',f0+k*1.6,9,p,76) for r_ in range(3) for k,p in enumerate('E3 G#3 B3 E4 G#4 B4 E5 G#5 B5 E6'.split()) for k in(k+r_*17,)]; drums(f0,a+96,6.4,96,False); bass(f0,a+96,6.4,96); [n('jc',a+f,20,0,96) for f in(6,54)]; ch('ch',f0,50,'E4 G#4 B4 E5',98); ch('ch',f0+50,40,'A4 C#5 E5',92); ch('sl',a+96,34,'E3 G#3 B3 E4',66); ask(a+108,'oca',56,6)
    # she goes on with the very next note
    a=A['e3']; bt=6.; [(n('cl',a+26+k*bt,bt*.95,p,66) if p!='r' else None) for k,p in enumerate(WM[14:24])]; [n('cb',a+26+k*18,7,('A2','B2','E2')[k%3],56) for k in range(3)]; [ch('hp',a+26+k*18+q,5,('G3 B3 E4','A3 C4 E4','G3 B3 E4')[k],50) for k in range(3) for q in(6,12)]; n('gl',a+62,8,'B6',62); [n('hp',a+4+k*1.6,6,p,62) for k,p in enumerate('E4 G4 B4 E5 G5 B5 E6'.split())]
    a=A['e4']; [n('hp',a+2+k*1.8,6,p,60) for k,p in enumerate('G4 B4 D5 G5 B5 D6 G6'.split())]; [n('cel',a+f,5,p,70) for f,p in((28,'G5'),(34,'E5'),(40,'G5'),(46,'A5'),(52,'G5'),(58,'C6'),(64,'B5'))]; ch('sl',a+36,42,'C4 E4 G4',52); n('tri',a+30,8,0,60)
    # and somebody still has no fourth note
    a=A['f1']; ch('sl',a,64,'E3 B3 E4',48); ask(a+10,'oca',58,8); [n('vc',a+f,d,p,56) for f,d,p in((44,10,'E3'),(54,12,'D3'))]; [n('pz',a+f,3,p,58) for f,p in((68,'E4'),(72,'G4'),(76,'B4'))]; [n('bn',a+f,d,p,58) for f,d,p in((86,8,'E3'),(95,12,'B2'))]; ch('sl',a+84,36,'C3 G3 E4',46)
    a=A['f2']; bt=6.; [(n('cl',a+8+k*bt,bt*.95,p,60) if p!='r' else None) for k,p in enumerate(WM[:10])]; [ch('hp',a+8+k*18+q,5,('G3 B3 E4','A3 C4 E4','G3 B3 E4','F#3 A3 D#4')[k%4],46) for k in range(4) for q in(6,12)]; [n('cb',a+8+k*18,7,('E2','A2','E2','B2')[k%4],50) for k in range(4)]; [n('pz',a+f,3,p,60) for f,p in((84,'B4'),(88,'E5'),(94,'E4'))]; [n('bn',a+100+k*5.6,3,('E3','G3')[k%2],52) for k in range(5)]; ch('tr',a+128,24,'D4 G4 B4',50); [n('gl',a+136+k*2,5,p,56) for k,p in enumerate('D5 G5 B5 D6 G6'.split())]
    a=A['f3']; ch('st',a,58,'G3 D4 G4 B4',60); ask(a+8,'oca',74,8,0,1); ask(a+8,'fl',58,8,1,1); [n('hp',a+30+k*1.8,8,p,66) for k,p in enumerate('G3 B3 D4 G4 B4 D5 G5 B5 D6 G6'.split())]; hit(a+58,'G2 D3 G3 B3 D4 G4',106,10); n('jc',a+58,20,0,90); bt=5.3
    f0=a+66; [(n('oca',f0+k*bt,bt*.9,p,76),n('vn',f0+k*bt,bt*.9,up(p,12),62)) for k,p in enumerate('E4 B4 A4 G4 E4 B4 A4 G4 D5 B4 G4 A4 B4 G4 G4'.split())]; [n('tu',f0+k*bt*2,5,('G2','D2')[k%2],76) for k in range(8)]; [ch('gt',f0+bt+k*bt*2,3,'G3 B3 D4',70) for k in range(7)]; [(n('jh',f0+k*bt,2,0,50),n('js',f0+k*bt,2,0,58) if k%2 else n('jk',f0+k*bt,2,0,74)) for k in range(15)]
    a=A['f4']; bt=6.; [(n('cl',a+k*bt,bt*.95,p,62),n('oca',a+k*bt,bt*.95,p,54)) if p!='r' else None for k,p in enumerate(WM[:6])]; [ch('hp',a+k*18+q,5,'G3 B3 E4',48) for k in range(2) for q in(6,12)]; [n(i,a+38+k*5,7,p,64-5*k) for k,(i,p) in enumerate((('vn','C5'),('fl','B4'),('cl','A4'),('ob','F#4'),('bn','E4'),('vc','B3')))]; n('pz',a+76,3,'E3',66); [n('st',a+100+k*1.1,1.1,up('E4',k),66+k*3) for k in range(13)]; hit(a+115,'G2 D3 G3 B3 D4 G4',98,6)
    [(n('cl',a+118+k*4.6,4.4,p,70),n('oca',a+118+k*4.6,4.4,p,64),n('vn',a+118+k*4.6,4.4,up(p,12),60)) if p!='r' else None for k,p in enumerate('D5 B4 G4 A4 F#4 A4 G4'.split())]; [ch('hp',a+118+k*4.6,5,p,56) for k,p in((1,'G3 B3 D4'),(2,'G3 B3 D4'),(4,'F#3 A3 D4'),(5,'F#3 A3 D4'))]; ch('st',a+150,26,'G3 B3 D4 G4',62); ch('hn',a+150,26,'G3 D4',58); n('cel',a+154,14,'D6',60); n('gl',a+160,14,'G6',58); n('tri',a+160,12,0,54); n('tu',a+150,22,'G2',62)
    b.save()
def mix():
    from fcs import FC
    k=Kit('pl11',N); F=FC(k)
    def suck(f,cut,db=-6,r=1.,pan=0): F(f,'whoosh',db,.62*r,pan,cut=cut,loop=1,fi=.25,fo=.15); F(f,'sipping_through_empty_straw',db-5,.8*r,pan,cut=cut,loop=1,fi=.2,fo=.1)
    def step(f,db=-6,r=1.,p=0): F(f,'footstep_dirt',db,r,p)
    a=A['a1']; [(F(a+t-5,'whoosh',-6,1.3,.3,cut=10),F(a+t,'step',-3,.9,.3)) for t in(13,43,75)]
    a=A['a3']; F(a+36,'cloth_mask_removed',-8,1.1,.3,cut=10); F(a+56,'metal_case_closed',2,1.05,0); F(a+61,'metal_latch',0,1.2,0)
    a=A['a4']; [step(a+q*10+4,-7,1.,-.5+.04*q) for q in range(7)]; F(a+48,'whoosh',-14,.6,.0,cut=60,loop=1,fi=1.,fo=.3)
    a=A['a5']; suck(a+14,24,-5,1.,.3); F(a+34,'pop',-3,.7,-.2); [F(a+f,'knob_clicky_turn',-9,.8,-.1,cut=4) for f in(55,59,63)]; suck(a+74,32,-4,1.1,.3); F(a+72,'gasp',-2,1.1,.1); F(a+107,'metal_latch',-6,.7,0)
    a=A['a6']; [F(a+f,'squish',-7,1.35,-.2,cut=6) for f in(8,48,60)]; F(a+27,'sipping_through_empty_straw',-1,1.5,-.4,cut=12); suck(a+92,24,-3,1.15,-.3)
    a=A['a7']; suck(a,47,1,.8); F(a,'rumble',-6,.8,0,cut=46,fi=.1,fo=.1,loop=1); F(a+49,'gulp',4,.62,room=.6); F(a+58,'drinking_and_swallowing',-4,.6,cut=16); F(a+78,'burp',-3,.8,.1,room=.5)
    a=A['b1']; [step(a+q*6,-4,1.1,-.4+.05*q) for q in range(4)]; F(a+24,'step',0,.8,-.1); [k.P(a+f,'snap_03',-6,.8,-.1) for f in(40,50)]
    a=A['b2']; F(a+2,'metal_latch',-1,1.,0); F(a+5,'creak',-6,1.1,0,cut=10); F(a+13,'metal_case_closed',-3,.9,0); [F(a+f,'metal_hit_floor_medium' if 0 else 'metal_latches',-8,1.3+.1*(i%2),(-.4,.4)[i%2],cut=5) for i,f in enumerate((72,78,84,90))]
    a=A['b3']; [F(a+f,'metal_latches',-6,1.2,-.1,cut=4) for f in(14,18,22,26)]; F(a+60,'whoosh',-8,.9,0,cut=9); [F(a+f,'squeak',-10,.7,0,cut=6) for f in(50,81)]; F(a+93,'whoosh',-9,.9,0,cut=9); F(a+98,'metal_case_closed',-5,1.1,-.1)
    a=A['b4']; k.P(a+14,'bite_apple_01',-14,1.4,0,cut=4); F(a+14,'metal_latch',-4,1.5,0,cut=3); F(a+34,'boom',-3,.8,room=.5,cut=40); F(a+64,'glass_ding',-6,1.6,.1); F(a+104,'glass_ding',-10,2.1,.2)
    a=A['b5']; [F(a+f,'squeak',-9,.55,.1,cut=8) for f in(8,35)]; suck(a+42,30,-1,.9,.2); F(a+46,'flap',-3,1.1,-.1,cut=26,loop=1); [step(a+60+q*4,-2,1.2,-.3-.1*q) for q in range(3)]
    a=A['b6']; suck(a,84,-3,.8); F(a,'rumble',-5,.9,0,cut=84,fi=.3,fo=.3,loop=1); [step(a+q*5,-3+.2*q,1.1,-.1) for q in range(16)]; F(a+74,'whoosh',2,.6,0,room=.4)
    a=A['b7']; suck(a+60,26,-1,.95,-.3); F(a+84,'metal_latch',-10,.6,0)
    a=A['b8']; step(a+2,-9,.8,-.1); F(a+22,'cloth_mask_removed',-16,.8,0,cut=8)
    a=A['b9']; F(a+22,'gasp',-8,1.15,0,cut=16); [F(a+f,'cloth_mask_removed',-6,1.2,0,cut=8) for f in(50,66)]
    a=A['c1']; [step(a+q*10+4,-4,1.,-.6+.08*q) for q in range(6)]; F(a+44,'creak',-8,.5,.4,cut=18)
    a=A['c2']; F(a+9,'whoosh',2,.55,.2); F(a+10,'whoosh',-4,1.2,-.2,cut=10); F(a+17,'boom',4,.8,.1,room=.5); F(a+17,'smash',-6,.7,.1); F(a+36,'thud',-1,1.1,.1)
    a=A['c3']; F(a+2,'cloth_mask_removed',-5,1.3,-.5,cut=8); [F(a+f,'thud',-7,1.4,-.5+.04*(f-8),cut=5) for f in(8,14,20,26,32,38)]; F(a+8,'whoosh',-3,.9,0,cut=30); F(a+44,'step',0,.8,.5)
    a=A['c4']; F(a,'whoosh',0,.6,-.2,cut=16); F(a+2,'creak',-8,.8,0,cut=10); F(a+16,'squish',-1,.8,0,cut=8); [F(a+61+q*9.8,'slap',-5,.62,(-.1,.1)[q%2],room=.4) for q in range(4)]; [F(a+f,'laugh',-1,.66,0,cut=16,room=.4) for f in(61,76)]; F(a+93,'pipe_backup',2,.55,0,cut=22,fo=.2,room=.4)
    a=A['c5']; suck(a+4,86,1,.75); F(a+4,'rumble',-4,.8,0,cut=84,fi=.2,fo=.05,loop=1); F(a+6,'clang',-6,.8,-.4,cut=14); F(a+12,'flap',-3,1.2,-.4,cut=62,loop=1); F(a+16,'creak',-6,.6,-.4,cut=30); [F(a+f,'squeak',-6,.8,-.4,cut=6) for f in(48,61)]; F(a+72,'scream',-2,1.15,-.1,cut=17,fo=.1); F(a+88,'gulp',5,.55,.2,room=.6); F(a+92,'door',2,.6,.2,room=.6); F(a+110,'thud',-1,.7,.2)
    a=A['d1']; F(a,'whoosh',-26,.42,0,cut=100,loop=1,fi=1.,fo=1.,room=1.)
    a=A['d2']; F(a+2,'metal_latch',-4,1.,0,room=1.); [F(a+f,'glass_ding',-8,.7,.2,room=1.) for f in(86,93)]; [F(a+f,'door_knock' if 0 else 'wood_hit',-4,1.2,.2,room=.8,cut=5) for f in(86,93)]
    a=A['d3']; F(a+26,'drip',4,.8,0,room=1.); F(a+27,'splash',-8,1.5,0,cut=12,room=.8); [(F(a+t+4,'pop',0,.6+.08*i,p,room=.5),F(a+t,'squish',-4,.9+.05*i,p,cut=9)) for i,(t,p) in enumerate(((58,-.4),(66,.4),(74,-.25),(82,.25),(90,-.6),(96,.6)))]; F(a+104,'whoosh',-3,.7,0,cut=16); F(a+114,'boom',-5,.9,room=.4,cut=30)
    a=A['d4']; [F(a+q*4,'step',-7,1.+.1*(q%3),(-.4,.4,0)[q%3]) for q in range(16)]; [F(a+6+i*6,'splash',-6,.7+.05*i,(-.3,.3)[i%2],cut=18) for i in range(9)]
    a=A['e1']; F(a+8,'pipe_backup',-3,.6,0,cut=24,fo=.2); [(F(a+t,'gulp',3,.8+.08*i,0,room=.5),F(a+t+5,'balloon',-4,.8+.1*i,0,cut=8)) for i,t in enumerate((34,54,70,82,92))]; F(a+94,'balloon',1,.6,0,cut=22,loop=1,fi=.1,fo=.02); F(a+98,'rumble',-3,1.2,0,cut=18,fi=.2,fo=.02,loop=1)
    a=A['e2']; F(a+2,'boom',4,.7,room=.7); F(a+3,'splash',4,.55,0,room=.6); [F(a+8+i*5,'splash',-3-.2*i,.7+.06*(i%5),(-.6,.5,-.2,.6)[i%4],cut=24) for i in range(13)]; F(a+20,'scream',-7,1.2,-.1,cut=30,fo=.3,room=.8); F(a+62,'thud',2,.9,-.2); F(a+62,'splash',-2,.9,-.2,cut=16); [F(a+f,'drip',-6,1.,p) for f,p in((84,-.4),(92,.3),(99,-.1),(108,.4))]
    a=A['e3']; F(a+4,'splash',-3,.8,.3,cut=26); F(a+61,'glass_ding',-9,1.8,0)
    a=A['e4']; F(a+1,'splash',-5,1.,0,cut=18); F(a+29,'pop',0,1.1,-.2); [F(a+f,'squish',-6,1.35,-.2,cut=6) for f in(40,52,64)]
    a=A['f1']; F(a+10,'pipe_backup',-9,1.2,.2,cut=14,fo=.2); F(a+46,'pipe_backup',-8,1.3,.2,cut=12,fo=.2); F(a+68,'metal_latch',-3,1.1,-.1); F(a+72,'creak',-10,1.3,-.1,cut=7)
    a=A['f2']; F(a+36,'squish',-6,1.2,0,cut=6); F(a+68,'cloth_mask_removed',-9,1.2,0,cut=8); F(a+91,'gulp',0,1.2,.2); [F(a+100+q*5.6,'mouth_sounds' if 0 else 'wet_sounds',-6,1.3,.2,cut=5) for q in range(5)]; F(a+128,'gulp',-1,1.,.2); F(a+138,'pop',0,.8,.2)
    a=A['f3']; F(a+2,'squish',-5,1.1,0,cut=12); F(a+32,'gasp',-3,1.3,0,cut=12); F(a+46,'gasp',-4,1.45,0,cut=10); [F(a+f,'laugh',0,1.15,0,cut=22) for f in(84,112)]; [F(a+84+q*7.85,'thud',-7,1.5,0,cut=5) for q in range(8)]
    a=A['f4']; [F(a+f,'sipping',-8,1.1,-.4,cut=6) for f in(11,31)]; suck(a+36,38,0,1.15,.2); F(a+68,'creak',-9,1.2,0,cut=6); F(a+75,'metal_latch',-10,1.4,0,cut=4); F(a+100,'hiss',-2,1.,.2,cut=14); F(a+102,'splash',-4,1.2,.1,cut=14); F(a+142,'laugh',-3,1.2,.2,cut=26)
    lv=dict(a1=-21,a2=-24,a3=-24,a4=-20,a5=-24,a6=-25,a7=-19,b1=-20,b2=-22.5,b3=-23,b4=-18,b5=-21,b6=-15,b7=-22,b8=-26,b9=-22.5,c1=-18.5,c2=-16,c3=-15.5,c4=-19,c5=-16.5,d1=-29,d2=-23.5,d3=-17.5,d4=-14.5,e1=-18.5,e2=-14,e3=-21.5,e4=-22.5,f1=-25,f2=-23.5,f3=-18.5,f4=-21); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.3)
if __name__=='__main__':
    if len(sys.argv)<2: music()
    mix()
