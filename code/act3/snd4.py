"""Soup: a bank job, a wrong shower and two boots with a mind of their own"""
import sys
src=open('/home/claude/show/act3/snd2.py').read(); src=src[:src.index('def part_one()')].replace('ep4.py','ep6.py').replace("Band('pl2'","Band('pl4'"); exec(src)
import random
R=random.Random(9); CH='E5 D#5 D5 C#5 D5 C#5 C5 B4 C5 C#5 D5 D#5 E5 F5 E5 D#5'.split()
def flies(f0,f1,v=80,o=0,st=1.25,i='st',z=None):
    """a great many small notes next door to each other"""
    k=0
    while f0+k*st<f1-.5: n(i,f0+k*st,st*.95,up(CH[k%16],o+(0,0,2,-2)[k//16%4]),v+((z or v)-v)*(k*st)/(f1-f0)+(6 if k%4==0 else 0)); k+=1
def swarm(f0,f1,v=70): ch('tr',f0,f1-f0,'E3 F3 A#3 B3',v); [n('tim',f0+k*2.5,2.5,'E2',v-16+k%4*3) for k in range(int((f1-f0)/2.5))]

def bossa(f0,f1,v=60):
    k=0; C_=('E3 G#3 B3 D#4','E3 G#3 B3 D#4','F#3 A3 C#4 E4','F#3 A3 C#4 E4'); M_='G#4 r B4 A4 G#4 r F#4 r A4 r C#5 B4 A4 r G#4 r'.split()
    while f0+k*7<f1-2:
        f=f0+k*7
        if k%8 in(0,3,6): n('ub',f,9,('E2','B2','F#2','B2')[k//4%4],v+12)
        if k%8 in(1,3,6): ch('gt',f,4,C_[k//8%4],v-6)
        if M_[k%16]!='r': n('vib',f,8,M_[k%16],v)
        k+=1
def funk(f0,f1,v=104,full=1):
    """sixteenths of four frames. the feet come down every eight"""
    R_=('E2','r','r','E2','r','G2','r','A2','r','A#2','r','B2','r','D3','r','E2'); k=0
    while f0+k*4<f1-1:
        f=f0+k*4; q=k%16
        if R_[q]!='r': n('ub',f,3.4,R_[q],v); n('eg',f,3.,up(R_[q],12),v-30)
        if q in(0,3,7,10): n('jk',f,3,0,v)
        if q in(4,12): n('js',f,3,0,v+6); n('clp',f,3,0,v-20)
        if q in(9,15): n('js',f,2,0,v-52)
        n('jh',f,2,0,v-24 if q%2==0 else v-42)
        if q in(2,6,10,11,14): ch('egd',f,1.3,'E4 G4 B4',v-40)
        if full:
            S_={0:'E4 G4 B4 D5',3:'E4 G4 B4 D5',11:'F4 G#4 C5 D#5',12:'E4 G4 B4 D5'}
            if (k//16)%2==1 and q in S_: ch('bs',f,3,S_[q],v)
            M_={0:('E4',3),2:('G4',2),3:('A4',4),6:('A#4',2),7:('A4',2),8:('G4',3),10:('E4',3),14:('D4',2),15:('E4',2)}
            if (k//16)%2==0 and q in M_: p,d=M_[q]; n('sax',f,d*3.6,p,v-4)
        k+=1
    n('jc',f0,20,0,v-6)
def oompah(f0,f1,v=96):
    k=0; M_='E4 G4 B4 G4 E4 G4 B4 r A4 C5 E5 C5 B4 A4 G4 F#4'.split(); B_=('E2','B2','E2','B2','A2','E2','B2','B2')
    while f0+k*8<f1-2:
        f=f0+k*8; n('tu',f,5,B_[k//2%8] if k%2==0 else up(B_[k//2%8],0),v) if k%2==0 else ch('hn',f,3,('G3 B3 E4','G3 B3 E4','G3 B3 E4','G3 B3 E4','A3 C4 E4','A3 C4 E4','F#3 A3 D#4','F#3 A3 D#4')[k//2%8],v-14); n('bd' if k%2==0 else 'sn',f,3,0,v-4 if k%2==0 else v-20)
        if M_[k%16]!='r': n('pic',f,6.6,up(M_[k%16],12),v-16); n('cl',f,6.6,M_[k%16],v-14)
        if k%4==0: n('cym',f,8,0,v-26)
        k+=1
def music():
    a=A['a1']; waltz(a,a+46,58); [n('hp',a+48+k*.9,2,up('E6',-k*2),70) for k in range(12)]; n('gong',a+58,20,0,50); ch('tr',a+56,16,'E3 G3 B3',46)
    a=A['a2']; waltz(a,a+44,58); hit(a+46,'E2 B2 E3 G3',96,4); [n('pz',a+f,3,p,68) for f,p in((62,'G3'),(66,'A3'),(70,'B3'))]; ch('gt',a+75,8,'G3 B3 E4',66)
    a=A['b1']; bossa(a,a+59,62); hit(a+61,'E2 F2 B2 E3',108,6); ch('tr',a+66,22,'E4 F4',62); n('cb',a+64,24,'E2',84)
    a=A['b2']; ch('tr',a,12,'E4 F4 A#4',62); hit(a+12,'E2 B2 E3',116,5); [n('tim',a+18+k*2,2,'E2',44+k*8) for k in range(5)]; hit(a+28,'E2 A#2 E3 F3',122,6); [n('bcl',a+f,4,p,82) for f,p in((38,'E3'),(43,'F3'),(48,'E3'),(53,'A#3'))]
    a=A['b3']; cool(a,a+60,98); [n('mt',a+f,d,p,90) for f,d,p in((4,3,'E4'),(8,3,'G4'),(12,8,'A#4'),(22,3,'A4'),(26,5,'G4'))]; ch('bs',a+33,5,'E3 A#3 D4',104); n('mt',a+50,8,'E5',76)
    a=A['b4']; ch('tr',a,16,'E4 F4',48); [n('pz',a+f,3,p,68) for f,p in((18,'E3'),(23,'G3'),(28,'A3'))]; n('gl',a+38,10,'E6',84); n('gl',a+40,10,'B6',76); [n('ub',a+f,5,p,82) for f,p in((40,'E2'),(47,'B2'),(53,'E2'))]
    a=A['b5']; [n('pz',a+f,3,p,66) for f,p in((2,'E3'),(7,'F#3'))]; [n('tu',a+18+k*5.5,3,up('E2',k),74+k*4) for k in range(4)]; [n('rec',a+f,3,p,74) for f,p in((46,'E5'),(50,'G5'))]; n('scr',a+56,14,0,100); [n('st',a+57+k,1,up('E4',k*3),70+k*6) for k in range(7)]
    change(A['b6'],('bs','tp'),110); a=A['b6']; [n('tbf',a+40+k*5,5,p,96-k*6) for k,p in enumerate(('E4','D#4','D4','C#4'))]; [n('st',a+42+k*1.8,1.8,up('E5',-k*2),70-k*2) for k in range(9)]; n('tu',a+60,8,'E1' if 0 else 'E2',110); n('bd',a+60,8,0,120); [n('cl',a+f,d,p,68) for f,d,p in((76,4,'E4'),(81,4,'D#4'),(86,12,'D4'))]
    a=A['b7']; n('tu',a+1,4,'E2',84); [n('tim',a+6+k*1.6,1.6,'E2',50+k*10) for k in range(5)]; hit(a+14,'E2 A#2 E3',116,5); n('jwb',a+26,2,0,56); [n('vn',a+34+k*1.3,1.3,up('E4',k),72) for k in range(9)]; n('pz',a+47,3,'E5',84); n('cui',a+53,4,0,78); n('cui',a+58,3,0,70); [n('tu',a+f,4,p,80) for f,p in((60,'F2'),(68,'E2'))]
    a=A['b8']; ch('tr',a,24,'E4 A#4',66); [n('st',a+8+k*1.8,1.8,up('E4',k),64+k*4) for k in range(10)]; hit(a+26,'E1 E2 B2 E3 F3',122,8); [n('st',a+30+k*1.4,1.4,up('E4',k*2),84+k*3) for k in range(10)]; n('jso',a+44,3,0,104); n('tu',a+44,6,'F2',96); [n('cl',a+54+k*3,3,up('B4',-k),72-k) for k in range(11)]
    a=A['b9']; [n('hp',a+k*1.7,3,up('E6',-(k%12)-k//6),64+k) for k in range(26)]; ch('tr',a,44,'E4 G4 A#4',50); n('ub',a+49,3,'E2',84); [n('st',a+51+k*1.1,1.1,up('E5',k*2),70+k*4) for k in range(4)]; n('pz',a+56,4,'E3',98); n('jwb',a+57,2,2,72)
    a=A['p1']; drums(a+6,a+58,10,104,False); bass(a+6,a+58,10,104); gtr(a+6,a+58,10,88); theme(a+6,a+58,10,(('sax',0),('tp',12)),102); hit(a+58,'E2 G2 B2 D3',92,3); [n('pz',a+f,3,p,66) for f,p in((62,'E4'),(66,'D#4'),(70,'E4'),(74,'G4'))]; drums(a+82,a+110,10,106); bass(a+82,a+110,10,104); gtr(a+82,a+110,10,90); [n('st',a+82+k*1.25,1.2,CH[k%16],84+k) for k in range(22)]
    a=A['p2']                                                # Verdi, from under the shower
    for f,d,p in((0,3.4,'G#4'),(4,3.4,'G#4'),(8,3.4,'G#4'),(12,6.6,'B4'),(19,1.8,'A4'),(21,4.4,'F#4'),(26,3.4,'F#4'),(30,3.4,'F#4'),(34,3.4,'F#4'),(38,5.4,'A4')): n('tb',a+f,d,p,92); n('oca',a+f,d,up(p,12),58)
    [n('ub',a+k*12,5,('E2','E2','B2','B2')[k%4],78) for k in range(4)]; [ch('gt',a+4+k*4,3,'G#3 B3 E4' if k<6 else 'A3 B3 D#4',56) for k in range(10) if k%3!=2]
    n('pz',a+58,3,'E5',80); ch('tr',a+62,22,'D#5 E5 A#5',58); hit(a+66,'E2 A#2 E3 G3 C#4',108,8); n('gl',a+78,8,'B6',70); [n('cl',a+88+k,1,up('E4',k*3),70) for k in range(6)]
    a=A['p3']; drums(a,a+36,10,108,True); bass(a,a+36,10,106); [n('st',a+k*1.2,1.2,CH[k%16],92) for k in range(30)]; [n('xy',a+k*1.2,1.2,up(CH[k%16],0),78) for k in range(30)]
    a=A['p4']; waltz(a,a+12,58,None); [(n('tu',a+f,3,'E2',88),n('bn',a+f,3,'E3',80)) for f in(14,24)]; hit(a+35,'E2 A#2 E3 G3',98,4); [n('bn',a+f,3,p,74) for f,p in((46,'E3'),(52,'D#3'),(58,'F3'))]; n('rec',a+64,3,'E5',72); n('rec',a+68,5,'G5',74); [n('cl',a+72+k,1,up('E5',-k*2),72) for k in range(7)]; ch('gt',a+85,6,'G3 B3 E4',64)
    a=A['v1']; cool(a,a+29,92); [n('xy',a+f,3,p,80) for f,p in((30,'E5'),(56,'F5'))]; [n('ub',a+f,5,p,76) for f,p in((38,'E2'),(46,'F2'))]; ch('tr',a+64,32,'E4 F4 B4',60); [n('cb',a+f,8,p,78) for f,p in((66,'E2'),(76,'F2'),(86,'F#2'))]
    a=A['v2']; [n('gl',a+f,4,p,72) for f,p in((12,'E6'),(15,'G6'),(18,'B6'))]; [n('rec',a+f,d,p,74) for f,d,p in((22,3,'E5'),(26,3,'G5'),(30,6,'B5'))]; n('eg',a+44,5,'E3',86); [n('st',a+50+k,1,up('E6',-k*3),84) for k in range(9)]
    a=A['v3']; hit(a+6,'E2 F2 A#2 E3',104,5); [n('cl',a+10+k*2,2,up('B4',-k),82) for k in range(20)]; [n('bn',a+10+k*2,2,up('B3',-k),78) for k in range(20)]; [n('jwb',a+12+k*4,2,k%4,58) for k in range(9)]; n('pz',a+51,3,'E4',96); [n('pz',a+f,3,p,74) for f,p in((62,'E4'),(66,'G4'),(74,'A4'))]; roll(a+74,a+84,40,100)
    funk(A['v4'],A['v5'],106); a=A['v5']; [hit(a+f,'E2 B2 E3',110+f//4,4) for f in(6,16)]; roll(a+18,a+28,50,116); hit(a+28,'E2 B2 E3 G3 B3 D4 E4',126,9); [n('st',a+34+k,1,up('E4',k*2),84) for k in range(11)]
    funk(A['w1'],A['w2'],110); a=A['w2']; n('jc',a,18,0,100); oompah(a,a+30,100); [n('st',a+30+k*2.,2,up('E4',k//2),66+k*3) for k in range(14)]; n('tim',a+58,4,'E2',90); oompah(a+60,A['c1'],106)
    a=A['c1']; oompah(a,a+26,94); hit(a+40,'E1 E2 B2 E3',118,5); n('anv',a+40,14,0,90); [n('sax',a+f,d,p,74) for f,d,p in((48,5,'E4'),(54,5,'D4'),(60,8,'B3'))]; [n('bn',a+68+k*2,2,up('E3',k),72) for k in range(9)]; [n(i,a+f,d,p,v) for i,v in(('bs',98),) for f,d,p in((90,3,'E4'),(93,3,'G4'),(96,10,'B4'))]; ch('bs',a+96,10,'E3 G#3 B3',88)
    a=A['h1']; waltz(a,a+34,56); [n('cel',a+56+k*1.4,2,R.choice(('E6','G6','A6','B6','D6')),52) for k in range(13)]; ch('tr',a+44,30,'D#4 E4',46); [n('st',a+66+k*1.2,1.2,up('E4',k*2),66+k*5) for k in range(8)]; hit(a+76,'E2 B2 E3 G#3 B3 E4',114,6); [n('bn',a+f,3,p,72) for f,p in((92,'E3'),(97,'D#3'))]; [n('cl',a+104+k*1.6,1.6,up('E4',k),62) for k in range(8)]; hit(a+118,'E2 B2 E3 G3',92,4); [n('ub',a+f,5,p,80) for f,p in((122,'B2'),(127,'E2'))]; n('tu',a+127,5,'E2',88)
    b.save()
def mix():
    from fcs import FC
    k=Kit('pl4',N); F=FC(k)
    a=A['a1']; F(a+50,'object_dropped_in_water',-3,.8); F(a+54,'bubbles',-6,.8,cut=20)
    a=A['a2']; F(a+13,'liquid_pouring',-5,1.1,.1,cut=22,fo=.2); F(a+46,'metal_case_closed',-1,.9,.1); [F(a+f,'knob_clicky_turn',-6,.9,.1) for f in(51,55)]
    a=A['b1']; F(a+61,'door_close',3,.62,.6,room=.7); F(a+61,'body_fall_with_lots_of_bass',2,.8,.6,room=.6)
    a=A['b2']; [(F(a+f,'body_fall_with_lots_of_bass',3,.8,p,room=.5),F(a+f,'wood_hit',0,.55,p,room=.5)) for f,p in((12,.4),(28,-.4))]; F(a+18,'scream',-9,1.1,-.3,cut=30,fo=.3,room=.6)
    a=A['b4']; F(a+38,'glass_ding',-6,1.3,.2)
    a=A['b5']; F(a+17,'drinking_and_swallowing',-2,1.,0,cut=26); F(a+44,'gulp',-1,.9); F(a+52,'air_duster',-7,1.2,cut=16,fo=.2)
    a=A['b6']; F(a+1,'woosh',-3,.6); F(a+5,'water_moving_through',-3,.8,cut=14); F(a+14,'splash_big',0,.8,room=.5); F(a+42,'squishy_and_wet',-4,.7,cut=20); F(a+60,'splash_big',3,.62,room=.5); F(a+60,'fudge_pop',2,.6); F(a+60,'body_fall',0,.8); F(a+88,'bubbles',-9,1.,cut=16)
    a=A['b7']; F(a+14,'splash_big',2,.75,room=.5); F(a+14,'body_fall_with_lots_of_bass',2,.9,room=.4); F(a+35,'toilet_plunger',0,.8,.1,cut=20); F(a+50,'squishy_and_wet',-3,1.,.3,cut=14); F(a+50,'body_fall',0,.9,.3); F(a+60,'body_fall',-2,.85,.5)
    a=A['b8']; F(a+18,'metal_sliding',-6,.6,-.3,cut=10); F(a+26,'metal_hit_floor_large',4,.45,room=.9); F(a+26,'body_fall_with_lots_of_bass',4,.6,room=.7); [F(a+f,'metal_latches',-1,.7,room=.6) for f in(32,37,42)]; F(a+44,'splash_big',2,.8,room=.4); F(a+44,'slap',2,.7,room=.4); F(a+58,'balloon',-8,.7,cut=26,fo=.2)
    a=A['b9']; F(a,'toilet_flushing_lid_up',-5,1.1,cut=48,fo=.3,ab=.6); F(a+30,'pipe_backup',-4,1.,cut=20,fo=.2); F(a+56,'toilet_plunger',1,1.1,cut=12)
    a=A['p1']; F(a,'water_moving_through',-5,.9,cut=58,loop=1,fo=.2); F(a+10,'woosh',-3,.6,-.4,cut=30); F(a+38,'woosh',-4,.7,.3); F(a+58,'splash',-3,.9); F(a+82,'splash',-3,1.1); F(a+82,'water_moving_through',-4,1.1,cut=28,loop=1); F(a+86,'woosh',-3,.6,.3)
    a=A['p2']; F(a,'shower',-6,1.,cut=45,fo=.08); F(a+43,'pipe_backup',-4,1.2,.2,cut=16); F(a+57,'toilet_plunger',0,1.,.2,cut=14); F(a+67,'scream',0,.85,-.2,cut=24,fo=.15,room=.7); F(a+87,'sipping_through_empty_straw',0,1.,.2,cut=10); F(a+96,'fudge_pop',-6,1.2,.2)
    a=A['p3']; F(a,'water_moving_through',-3,1.2,cut=36,loop=1); F(a,'woosh',-1,.55,-.3); F(a+18,'woosh',-1,.6,.3)
    a=A['p4']; [F(a+f,'fudge_pop',-3,.7,.1) for f in(14,24)]; F(a+34,'squishy_and_wet',0,.9,.1,cut=14); F(a+35,'splash_small',0,.8,.1); F(a+71,'sipping_through_empty_straw',-1,.9,.1,cut=12); F(a+84,'fudge_pop',-6,1.2,.1)
    a=A['v1']; F(a+10,'metal_hit',-7,1.1,-.2,room=.6); [F(a+f,'object_dropped_in_water',-3,1.9+.2*q,room=.8,cut=10) for q,f in enumerate((30,56))]
    a=A['v2']; F(a+10,'toilet_plunger',-3,1.2,cut=10,room=.6)
    a=A['v3']; F(a+6,'splash_big',2,.9,room=.5); F(a+8,'scream',-2,.8,cut=26,fo=.2,room=.7); [F(a+f,'squishy_and_wet',-4,.8+.1*q,cut=12) for q,f in enumerate((14,24,34,42))]; F(a+50,'fudge_pop',0,.9,-.2); F(a+52,'fudge_pop',0,1.1,.2)
    a=A['v4']; [F(a+q*8,'wood_hit',-3,.8,(-.2,.2)[q%2],room=.7) for q in range(12)]
    a=A['v5']; [(F(a+f,'metal_hit_floor_large',3,.55,p,room=.9),F(a+f,'body_fall_with_lots_of_bass',2,.7,p,room=.5)) for f,p in((6,-.2),(16,.2))]; F(a+28,'metal_hit_floor_large',5,.42,room=.9); F(a+28,'crashing_through_debris',2,.8,room=.6); F(a+34,'woosh',0,.6,.3)
    a=A['w1']; [F(a+q*8,'wood_hit',-3,.8,(-.2,.2)[q%2],room=.7) for q in range(13)]
    a=A['w2']; [F(a+q*8,'body_fall',-4,.9,-.5+q*.08) for q in(0,1,2,3,8,9,10)]; F(a+30,'metal_clang',-3,.8); F(a+44,'balloon',-5,.8,cut=18)
    a=A['c1']; [F(a+q*8,'body_fall',-4,.9,-.4+q*.1,room=.7) for q in range(4)]; F(a+40,'metal_hatch',4,.7,room=1.); F(a+40,'metal_hit_floor_large',1,.7,room=.9); F(a+66,'liquid_pouring',-3,.8,.1,cut=22,fo=.2,room=.6); F(a+86,'splash_small',-4,1.,-.1)
    a=A['h1']; F(a+23,'sipping',-2,1.,-.2,cut=14); F(a+55,'sugar',-6,1.3,cut=18,fo=.1); F(a+76,'splash_big',1,.95); F(a+76,'fudge_pop',2,.8); F(a+118,'metal_hit_floor_medium',-3,1.2,.1,cut=12)
    lv=dict(a1=-23,a2=-22,b1=-22,b2=-18,b3=-19,b4=-22,b5=-21,b6=-17,b7=-20,b8=-18,b9=-20,p1=-15.5,p2=-19,p3=-14.5,p4=-21,v1=-21,v2=-21,v3=-19,v4=-14.5,v5=-16,w1=-14,w2=-15.5,c1=-19,h1=-22); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.35)
music(); mix()
