"""The Other Grandmother. Each of them has a tune. They were written to be played at the same time, but nobody finds out until the end"""
import sys
src=open('/home/claude/show/act3/snd2.py').read(); src=src[:src.index('def part_one()')].replace('ep4.py','ep8.py').replace("Band('pl2'","Band('pl8'"); exec(src)
import random
R=random.Random(9)
MA='E4 r G4 B4 A4 G4 A4 r C5 B4 A4 F#4 G4 r B4 E5 D5 B4 C5 A4 F#4 G4 r r'.split()
MB='G5 B5 G5 E5 C6 E5 B5 G5 B5 A5 F#5 A5 G5 B5 D6 E6 C6 G5 F#5 A5 D6 G5 r r'.split()
BA=('E3','A2','E3','B2','E3','C3','D3','G2'); CA=('G3 B3 E4','A3 C4 E4','G3 B3 E4','F#3 A3 D#4','G3 B3 E4','G3 C4 E4','F#3 A3 D4','G3 B3 D4')
BB=('G2','C3','G2','D3','G2','C3','D3','G2'); CB=('G4 B4 D5','G4 C5 E5','G4 B4 D5','F#4 A4 D5','G4 B4 D5','G4 C5 E5','F#4 A4 C5','G4 B4 D5')
def three(f0,f1,who='a',bt=8.,v=62,k0=0,la='cl',lb='fl',tr=0,loud=0):
    k=0
    while f0+k*bt<f1-2:
        f=f0+k*bt; q=(k+k0)%24; bar=(k+k0)//3%8; one=(k+k0)%3==0
        if 'a' in who:
            if one: n('ub',f,bt*1.2,up(BA[bar],tr),v+14); (n('tu',f,bt*.8,up(BA[bar],tr),v+4),n('bd',f,4,0,v-8)) if loud else None
            else: ch('gt',f,bt*.5,' '.join(up(p,tr) for p in CA[bar].split()),v-6); (ch('hn',f,bt*.5,' '.join(up(p,tr) for p in CA[bar].split()),v-12),n('sn',f,3,0,v-22)) if loud else None
            if MA[q]!='r': n(la,f,bt*.92,up(MA[q],tr),v+8); (n('tb',f,bt*.8,up(MA[q],tr-12),v+2) if loud else None)
        if 'b' in who:
            if one and 'a' not in who: n('pzb',f,bt,up(BB[bar],tr),v+6)
            elif not one: ch('pz',f,bt*.5,' '.join(up(p,tr) for p in (CB[bar] if 'a' not in who else CA[bar].replace('3','5').replace('4','5')).split()),v-14)
            if MB[q]!='r': n(lb,f,bt*.86,up(MB[q],tr),v+4); n('cel',f,bt,up(MB[q],tr),v-6); (n('tp',f,bt*.7,up(MB[q],tr-12),v-4) if loud else None)
        k+=1
def music():
    a=A['a1']; n('tim',a+12,6,'E2',80); three(a+18,a+30,'a',6,62); n('gl',a+30,8,'G6',72); three(a+36,a+48,'b',6,58); [n('pz',a+f,3,p,70) for f,p in((50,'E4'),(54,'G4'))]; ch('tr',a+58,20,'E4 F4',50)
    a=A['a2']; three(a,a+38,'a',7.2,64); n('bcl',a+42,16,'E3',74); n('gt',a+64,6,'E3',60)
    a=A['a3']; three(a,a+42,'b',7.2,60,lb='fl'); [n('hps',a+42+k*2,2,up('G5',k),60) for k in range(6)]; n('pz',a+56,4,'G5',86); n('cel',a+62,8,'D6',66)
    a=A['a4']; ch('tr',a,14,'E3 F3 E4 F4',60); hit(a+16,'E2 B2 E3 G3',112,5); n('slp',a+16,4,0,100)
    a=A['b1']; three(a,a+56,'a',6.2,66,la='cl'); [n('cel',a+f,4,p,54) for f,p in((31,'B5'),(37,'G5'),(43,'A5'),(49,'F#5'))]; hit(a+58,'E3 F3 B3',96,3); n('cui',a+66,3,0,60)
    a=A['b2']; [n('pz',a+f,3,p,66) for f,p in((6,'E4'),(12,'D#4'),(20,'G5'),(26,'F#5'))]; [n('wb',a+f,2,i,74) for i,f in enumerate((39,53,66,75))]; [(n('pz',a+f,3,p,76),n('pz',a+f+1.5,3,up(p,7),70)) for f,p in((36,'E4'),(50,'F4'),(63,'F#4'))]; ch('tr',a+78,18,'E4 F4 A#4',72); [n('tim',a+80+k*2,2,'E2',54+k*6) for k in range(8)]
    a=A['b3']; [n('js',a+k*3.5,2,0,52+k*3) for k in range(8)]; hit(a+28,'E2 B2 E3 G3 B3',104,5); [n('mt',a+f,d,p,80) for f,d,p in((34,4,'E4'),(39,4,'G4'),(44,10,'B4'))]
    a=A['c1']; ch('tr',a,34,'E4 G4 B4',60); [n('st',a+12+k*2.6,2.4,up('E4',k),62+k*4) for k in range(9)]; hit(a+36,'E2 B2 E3',100,4); [n('tim',a+46+k*1.5,1.5,'E2',60+k*6) for k in range(8)]
    change(A['c2']-6,('bs','tp'),112); n('jc',A['c2']+32,20,0,100)
    a=A['c3']; n('tu',a+7,6,'E2',112); n('bd',a+7,6,0,120); n('tu',a+18,4,'E2',92); [n('fl',a+18+k*2.1,2,up(('D6','B5','A5','G5')[k%4],-(k//4)*2),66) for k in range(16)]; [n('gl',a+f,6,p,58) for f,p in((22,'G6'),(32,'D6'),(42,'B5'),(52,'G5'))]; [n('tu',a+f,4,p,92) for f,p in((58,'E2'),(66,'F2'),(74,'E2'))]; [n('bn',a+f,4,p,84) for f,p in((58,'E3'),(66,'F3'),(74,'E3'))]; n('fl',a+68,12,'F#5',60)
    a=A['c4']; [n('st',a+8+k*1.2,1.2,up('E4',k//2),70+k*2) for k in range(18)]; drums(a+8,a+36,7,100,False); hit(a+36,'E2 F2 B2',108,4); [n('sl',a+38+k*3,3,up('E5',-k),66) for k in range(5)]; [n('bn',a+f,3,p,74) for f,p in((56,'E3'),(60,'D#3'))]; [n('cel',a+f,3,p,70) for f,p in((66,'G5'),(69,'B5'),(72,'D6'),(75,'G6'))]
    a=A['c5']; [n('tim',a+k,1,'E2',60+k*8) for k in range(6)]; hit(a+6,'E2 B2 E3',108,3); n('tu',a+18,4,'E2',98); three(a+26,a+76,'b',4.2,72,lb='pic'); [n('st',a+38+k*.9,.9,('E5','F5')[k%2],72) for k in range(22)]
    a=A['c6']; three(a,a+48,'b',5.2,76,k0=12,lb='pic'); [n('bcl',a+f,4,p,80) for f,p in((4,'E3'),(16,'D#3'),(28,'E3'),(40,'B2'))]
    a=A['d1']; [n('st',a+k*2,1.9,up('G4',k),70+k*4) for k in range(10)]; hit(a+20,'E2 B2 E3',104,4); change(a+18,('bs','tp'),114)
    a=A['d2']; drums(a,a+84,8,108); bass(a,a+84,8,106); gtr(a,a+84,8,96); theme(a+16,a+84,8,(('tp',12),('sax',0)),104); [n('sus',a+16+k*17,20,0,80+k*6) for k in range(4)]; n('scr',a+44,38,0,112)
    a=A['d3']; ch('tr',a,48,'E5 F5',40); [(n('bn',a+4+k*8.7,3,('E3','F3','G3','F#3','E3')[k],72)) for k in range(5)]; [(n('pz',a+k*10,3,('E5','F5','F#5','F5','E5')[k],66)) for k in range(5)]; n('wb',a+50,3,1,76); [n('cb',a+f,6,p,60+i*6) for i,(f,p) in enumerate(((60,'E2'),(67,'F2'),(73,'F#2')))]; hit(a+76,'E3 F3 A#3 B3 E4 F4',118,6); [n('st',a+92+k,1,up('E4',k*2),80+k) for k in range(15)]; n('anv',a+108,16,0,96)
    a=A['d4']; [n('fl',a+f,d,p,56) for f,d,p in((4,8,'B4'),(14,8,'G4'))]; three(a+24,a+44,'a',6.8,58); hit(a+44,'E2 F2 E3',100,3); [n('pz',a+f,3,p,74) for f,p in((52,'E4'),(58,'B4'))]
    a=A['e1']; three(a,A['e2'],'ab',3.5,98,la='bs',lb='pic',loud=1); drums(a,A['e2'],7,96,False)
    a=A['e2']; three(a,a+12,'a',3.5,96,la='bs',loud=1); n('slp',a+12,4,0,104); n('tbf',a+14,12,'E3',88); [n('bn',a+f,3,p,76) for f,p in((29,'E3'),(33,'G3'))]; n('gl',a+45,10,'E6',80); [n('tim',a+48+k*2,2,'E2',50+k*8) for k in range(8)]
    a=A['e3']; three(a,a+12,'b',3.5,92,lb='pic',loud=1); n('slp',a+12,4,1,104); n('tbf',a+14,12,'G3',84); n('hps',a+30,5,'D#5',72); n('sl',a+37,7,'B5',66); n('cui',a+48,3,0,58); [n('tim',a+48+k*2,2,'E2',50+k*8) for k in range(8)]
    a=A['e4']; three(a,a+60,'ab',4.2,74,la='bn',lb='pic'); [n('cel',a+f,8,p,72) for f,p in((62,'G5'),(66,'B5'),(70,'D6'))]; ch('sl',a+62,28,'G4 B4 D5',58); [n('bn',a+92+f,3,p,78) for f,p in((10,'E3'),(14,'F3'),(19,'E3'),(24,'D#3'))]; hit(a+123,'G2 D3 G3',88,3); [n('cl',a+f,d,p,68) for f,d,p in((130,4,'B4'),(135,4,'D5'))]
    a=A['f1']; three(a,a+20,'b',5,62,lb='cl'); [n('xy',a+f+0,2,up('G5',i),84+i) for i,f in enumerate((22,30,36,41,45,48,51,53,55,57,59,60,61,62,63,64,65,66))]; [n('st',a+44+k*1.4,1.4,up('E4',k),62+k*3) for k in range(20)]; [n('tim',a+44+k*2,2,'D3',56+k*5) for k in range(14)]
    a=A['f2']; hit(a,'G1 G2 D3 G3 B3 D4 G4' if 0 else 'G2 D3 G3 B3 D4 G4',126,14); [n('hp',a+4+k*.8,6,up('G4',(0,4,7,11)[k%4]+12*(k//4)),84) for k in range(14)]; three(a+8,a+64,'ab',4.6,104,k0=12,la='bs',lb='pic',loud=1)
    a=A['f3']; [n('st',a+k*2.2,2.2,up('G4',(0,2,4,5,7,9,11)[k%7]+12*(k//7)-(12 if k>13 else 0)),70+k) for k in range(20)]; roll(a,a+44,30,96,'sn'); n('scr',a+16,30,0,96); ch('hn',a+46,24,'G3 B3 D4',78); n('sus',a+46,20,0,84)
    a=A['f4']; [n('cel',a+f,8,p,56) for f,p in((6,'D6'),(12,'B5'),(18,'G5'),(26,'A5'))]; [n('pz',a+f,3,p,58) for f,p in((40,'E4'),(44,'G5'))]; n('tri',a+82,14,0,56); ch('sl',a+82,66,'G3 D4 B4',56); [n('cl',a+88+i*7,6.4,p,68) for i,p in enumerate(('E4','G4','B4'))]; [n('fl',a+108+i*7,6.4,p,64) for i,p in enumerate(('E5','C6','G5'))]; [ (n('cl',a+129+i*7,6.6,p,72),n('fl',a+129+i*7,6.6,q,68),n('vc',a+129+i*7,6.6,z,66)) for i,(p,q,z) in enumerate((('A4','D6','D3'),('F#4','C6','D3'),('G4','B5','G2')))]
    a=A['f5']; n('pz',a+10,3,'G4',78); n('pz',a+18,3,'B4',78); [n('fl',a+f,4,p,62) for f,p in((32,'D5'),(37,'F#5'))]; three(a+50,a+92,'ab',5.2,76,la='cl',lb='fl')
    a=A['g1']; three(a,a+20,'a',6.8,68); [n('wb',a+f,2,1,76) for f in(24,32)]; three(a+40,a+50,'a',5,72,k0=6); three(a+50,a+62,'b',5,72,k0=9); three(a+62,a+92,'ab',3.6,86,k0=0,la='sax',lb='pic'); hit(a+92,'E2 B2 E3',92,3); [n('hp',a+100+k*1.2,6,p,66) for k,p in enumerate('G4 B4 D5 G5 B5 D6'.split())]; three(a+110,a+132,'ab',7.2,72,k0=15,la='cl',lb='fl')
    a=A['g2']; hit(a+9,'G2 D3',80,3); roll(a+14,a+26,30,96); hit(a+28,'G2 D3 G3 B3 D4',104,7); ch('bs',a+28,20,'G3 B3 D4 G4',92); three(a+36,a+58,'ab',5.5,70,k0=0); n('pz',a+58,3,'G4',84); three(a+62,a+88,'ab',4.4,66,k0=6,la='cl',lb='cel'); [n('xy',a+f,3,p,86) for f,p in((90,'E5'),(94,'F5'),(98,'F#5'))]; [n('tim',a+102+k*2,2,'E2',48+k*6) for k in range(13)]; [n('st',a+108+k*2,2,up('E4',k),62+k*4) for k in range(10)]
    change(A['g3']-6,('bs','tp','sax'),116); hit(A['g3']+36,'G2 D3 G3 B3 D4 G4',120,8)
    b.save()
def mix():
    from fcs import FC
    k=Kit('pl8',N); F=FC(k); fl=lambda f,cut,db=-6,r=1.6,pan=0: F(f,'flag',db,r,pan,cut=cut,fo=.1,loop=1)
    a=A['a1']; [F(a+f,'wood_hit',2,.7,p,room=.6) for f,p in((12,-.6),(30,.6))]; F(a+17,'metal_hit_floor_medium',-6,.8,-.6,cut=10); F(a+37,'plate_placed_on_shelf',-3,1.,.6)
    a=A['a2']; F(a,'liquid_sloshing_inside_canister',-8,.9,0,cut=34,loop=1,fo=.2); F(a+33,'wood_hit',-9,1.4,cut=6)
    a=A['a3']; [F(a+q*5+2,'squishy_and_wet',-13,1.6,cut=4) for q in range(8)]; F(a+48,'squishy_and_wet',-7,1.1,cut=8); F(a+56,'fudge_pop',-7,1.3)
    a=A['a4']; F(a+16,'wood_hitting_ground',5,.8,-.4,room=.8); F(a+16,'door_close',4,.9,.4,room=.8)
    a=A['b1']; [F(a+q*12+3,'footstep_dirt',-8,1.,-.6+q*.11) for q in range(5)]; [F(a+q*12+9,'footstep_dirt',-9,1.2,.6-q*.11) for q in range(5)]; F(a+58,'body_fall',-4,1.2)
    a=A['b2']; [F(a+f,'footstep_dirt',-3,.9,0) for f in(39,53,66,75)]
    a=A['b3']; F(a+10,'woosh',-6,1.,-.4); F(a+13,'woosh',-6,1.2,.4)
    a=A['c1']; F(a+8,'metal_latches',-3,.9,-.4); k.P(a+36,'bite_apple_01',1,.9,-.4); F(a+36,'crashing_through_debris',-13,1.8,.4,cut=8); F(a+46,'gulp',0,.8,-.3); F(a+47,'gulp',-1,1.1,.3)
    a=A['c2']; F(a,'woosh',-3,.6); F(a+8,'fudge_pop',2,.6,-.4); F(a+8,'balloon_bounce',-2,.7,.4)
    a=A['c3']; F(a+7,'body_fall_with_lots_of_bass',5,.7,-.4,room=.5); F(a+18,'body_fall',0,.8,-.4); F(a+56,'punch_soft_thud',-4,1.,-.4); F(a+63,'punch_soft_thud',-4,1.1,-.4)
    a=A['c4']; F(a+9,'rumbling',-6,1.5,-.4,cut=26,fi=.2,fo=.1); F(a+26,'woosh',0,.7,0); F(a+36,'fudge_pop',2,.55,.3); F(a+36,'punch_soft_thud',2,.6,.3,room=.3); F(a+39,'balloon',-8,.7,.3,cut=16); [F(a+f,'balloon_bounce',-8,1.3,.3,cut=6) for f in(63,69)]
    a=A['c5']; F(a+6,'fudge_pop',4,.8,.2); F(a+18,'body_fall_with_lots_of_bass',1,.9,.4); F(a+37,'cloth_mask_removed',-3,1.2,.4,cut=20,loop=1)
    a=A['c6']; [F(a+4+q*3.93,'slap',-11,1.7,.4,cut=4,room=.4) for q in range(11)]
    a=A['d1']; k.P(a+20,'bite_apple_01',0,1.1,-.4); F(a+20,'crashing_through_debris',-10,2.,.4,cut=7); F(a+26,'woosh',-3,.6); F(a+32,'fudge_pop',2,.6)
    a=A['d2']; F(a+3,'air_duster',-9,.6,0,cut=12,fi=.2); [F(a+16+q*20,'air_duster',-3,.45,(-.5,.5)[q%2],cut=24,fo=.2,fi=.05) for q in range(4)]; F(a+22,'shower',-7,.8,0,cut=62,fi=.4,fo=.1)
    a=A['d3']; F(a+50,'punch_soft_thud',-4,1.); [F(a+q*10+9,'wood_hit',-9,1.5,.5-q*.1,cut=5) for q in range(5)]; F(a+76,'scream',-6,1.25,-.2,cut=16,fo=.15,room=.6); F(a+92,'woosh',-3,.8,-.4); F(a+93,'woosh',-3,1.,.4); F(a+108,'metal_hit_floor_large',4,.6,-.6,room=.9); F(a+111,'metal_hit_floor_medium',2,.8,.6,room=.9)
    a=A['d4']; F(a+44,'squishy_and_wet',2,.8,cut=12); F(a+44,'body_fall',0,1.)
    a=A['e1']; 
    for t0,sd in((6,-1),(12,1),(18,-1),(23,1),(28,-1),(33,1),(38,-1),(43,1),(48,-1),(53,1),(58,-1),(63,1)): F(a+t0,'woosh',-9,1.3,sd*.6,cut=12); F(a+t0+14,'squishy_and_wet' if sd<0 else 'splash_small',-1,.9,-sd*.6,cut=10)
    a=A['e2']; F(a+7,'woosh',-2,1.); F(a+12,'squishy_and_wet',4,.8,cut=12); F(a+12,'slap',2,.7); F(a+29,'cloth_mask_removed',-4,1.,cut=7)
    a=A['e3']; F(a+7,'woosh',-2,.9); F(a+12,'splash',1,.9,cut=12); F(a+12,'slap',2,.8); F(a+37,'air_duster',-9,1.6,cut=7,fo=.1)
    a=A['e4']; [F(a+f,('squishy_and_wet','splash_small')[q%2],-3,.8+.05*q,(-.3,.2)[q%2],cut=9) for q,f in enumerate((6,16,26,36,46,58,70))]; F(a+40,'sugar',-4,1.2,-.1,cut=12); F(a+56,'squishy_and_wet',-4,1.3,.1,cut=6); F(a+122,'wood_break',2,1.2); [F(a+142,'crashing_through_debris',-7,1.7,p,cut=8) for p in(-.3,.3)]
    a=A['f1']; [F(a+f,'fudge_pop',-6+i*.3,1.5+.05*i,(-.3,.3)[i%2],cut=5) for i,f in enumerate((22,30,36,41,45,48,51,53,55,57,59,60,61,62))]
    a=A['f2']; F(a,'body_fall_with_lots_of_bass',6,.5,room=.8); F(a,'metal_hit_floor_large',0,.5,room=.8); r=random.Random(2); [F(a+r.uniform(0,40)**1.,'fudge_pop',-7,r.uniform(.9,1.9),r.uniform(-.7,.7),cut=5) for _ in range(46)]
    a=A['f3']; F(a,'rumbling',-3,1.1,cut=48,fi=.3,fo=.4,loop=1); [F(a+r.uniform(0,44),'fudge_pop',-10,r.uniform(1.,1.9),r.uniform(-.7,.7),cut=5) for _ in range(26)]
    a=A['f4']; [F(a+f,'crashing_through_debris',-15,2.2,p,cut=5) for f,p in((40,-.4),(44,.4),(52,-.4),(57,.4),(64,-.4),(69,.4))]
    a=A['f5']; [F(a+f,'crashing_through_debris',-6,1.3,p,cut=12) for f,p in((8,-.3),(16,.3))]
    a=A['g1']; F(a,'liquid_sloshing_inside_canister',-9,.8,cut=40,loop=1,fo=.2); [F(a+f,'wood_hit',-4,1.1,p) for f,p in((24,-.2),(32,.2))]; [F(a+f,'sugar',-7,1.4,p,cut=10) for f,p in((41,-.3),(51,.3),(62,-.3),(66,.3),(72,-.3),(77,.3),(83,-.3))]; F(a+101,'sipping',-3,1.,-.3,cut=8); F(a+102,'sipping',-4,1.25,.3,cut=8)
    a=A['g2']; F(a+9,'metal_hit_floor_medium',0,.9,cut=14); F(a+27,'metal_sliding',-8,1.3,cut=8); F(a+28,'glass_ding',-6,1.2); [k.P(a+58+i,'bite_apple_01',-5,1.+.1*i,p) for i,p in enumerate((-.4,0,.4))]; [F(a+f,'gulp',-1,.8+.15*i,p) for i,(f,p) in enumerate(((89,-.4),(93,0),(97,.4)))]
    a=A['g3']; F(a,'woosh',-2,.6); [F(a+10+i*1.5,'fudge_pop',3,.6+.15*i,p,room=.6) for i,p in enumerate((-.5,0,.5))]; F(a+36,'body_fall_with_lots_of_bass',4,.6,room=.7)
    lv=dict(a1=-21.5,a2=-21.5,a3=-21.5,a4=-19,b1=-21,b2=-20,b3=-19,c1=-19,c2=-15.5,c3=-19,c4=-18,c5=-18,c6=-19,d1=-16.5,d2=-14.5,d3=-22,d4=-21,e1=-15.5,e2=-19,e3=-19,e4=-20,f1=-18.5,f2=-14.5,f3=-17,f4=-23,f5=-19.5,g1=-20,g2=-19,g3=-15); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.35)
music(); mix()
