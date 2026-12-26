"""Garlic: a school disco, a cold, and somebody who comes in a minor key"""
import sys
src=open('/home/claude/show/act3/snd2.py').read(); src=src[:src.index('def part_one()')].replace('ep4.py','ep10.py').replace("Band('pl2'","Band('pl10'"); exec(src)
import random
R=random.Random(9)
def disco(f0,f1,v=96,k0=0,full=1,tr=0,mel=1,soft=0):
    """four on the floor: a beat is twelve pictures"""
    PR=(('A2','A3 C4 E4 G4'),('D3','A3 C4 D4 F#4'),('G2','G3 B3 D4 F#4'),('C3','G3 B3 C4 E4')); k=0; M_={0:('E5',2),3:('D5',1),4:('C5',2),6:('D5',2),8:('E5',3),12:('G5',2),14:('E5',2),16:('F#5',2),19:('E5',1),20:('D5',2),22:('E5',2),24:('F#5',5),32:('D5',2),35:('C5',1),36:('B4',2),38:('C5',2),40:('D5',3),44:('F#5',2),46:('D5',2),48:('E5',2),50:('C5',2),52:('G4',2),54:('A4',2),56:('B4',6)}
    while f0+k*3<f1-1:
        f=f0+k*3; q=(k+k0)%64; bar=q//16; s=q%16; B_,C_=PR[bar]
        if q%4==0: n('jk',f,3,0,v-2 if not soft else v-26)
        if q%8==4 and not soft: n('js',f,3,0,v-14); n('clp',f,3,0,v-22)
        n('jh',f,2,0,(v-14 if q%4==2 else v-38) if not soft else v-40)
        oc=up(B_,12 if s%4==2 else 0); 
        if s%2==0: n('ub',f,4.6,up(oc,tr),v-4)
        if s in(2,3,6,10,11,14): ch('egd' if not soft else 'rh',f,1.8,' '.join(up(p,tr) for p in C_.split()),v-36 if not soft else v-22)
        if full and s in(0,6,12): ch('bs',f,3 if s else 2,' '.join(up(p,tr) for p in C_.split()[1:]),v-20)
        if full and q%16==0: ch('st',f,44,' '.join(up(p,tr+12) for p in C_.split()[1:3]),v-34)
        if mel and q in M_: p,d=M_[q]; n('sax' if not soft else 'vib',f,d*2.8,up(p,tr-12 if not soft else tr),v-6 if not soft else v-14); (n('st',f,d*2.8,up(p,tr),v-20) if full else None)
        k+=1
def creep(f0,f1,v=64):
    """he arrives on the bass clarinet and an old harpsichord"""
    k=0; M_='E3 F3 G#3 B3 C4 B3 G#3 F3 E3 D#3 E3 r B2 r E3 r'.split()
    while f0+k*7<f1-2:
        f=f0+k*7
        if M_[k%16]!='r': n('bcl',f,6.4,M_[k%16],v+12); n('hps',f,5,up(M_[k%16],12),v)
        if k%4==0: n('cb',f,20,('E2','F2','E2','B2')[k//4%4],v+4); n('tim',f,8,'E2',v-6)
        if k%4==2: ch('pz',f,4,('G#3 B3 E4','A3 C4 F4','G#3 B3 E4','F3 A3 D#4')[k//4%4],v-2)
        k+=1
def music():
    a=A['a1']; disco(a,a+34,74,0,0,0,0,1); disco(a+34,a+88,74,12,0,0,0,1); ch('tr',a+56,30,'E4 F4',46); n('bcl',a+66,18,'E3',74)
    disco(A['a2'],A['a3'],100)
    a=A['a3']; disco(a,a+46,66,38,0,0,1,1); [n('st',a+34+k*1.4,1.4,up('E4',k),50+k*4) for k in range(9)]; hit(a+48,'E3 B3',90,2); [n('ob',a+f,d,p,60) for f,d,p in((62,9,'E5'),(72,9,'D5'),(82,12,'C5'))]
    a=A['a4']; disco(a,a+60,62,0,0,0,1,1); [n('pz',a+f,3,p,68) for f,p in((58,'E4'),(62,'D4'))]; n('gl',a+88,10,'E6',70); [n('hp',a+88+k,5,p,60) for k,p in enumerate('A4 C5 E5 A5'.split())]; [n('tim',a+112+k*2,2,'E2',56+k*7) for k in range(6)]
    change(A['a5']-6,('bs','tp'),112)
    a=A['b1']; disco(a+7,a+30,104,0); n('tbf',a+31,14,'E4',90); n('scr',a+30,30,0,70); [n('bn',a+f,4,p,72) for f,p in((58,'E3'),(70,'D#3'))]; ch('tr',a+44,40,'E3 F3',46)
    a=A['b2']; ch('tr',a,96,'E3 F3 A#3',50); [(n('tbf',a+20+k*9,9,up('E4',-k),76),n('bd',a+30+k*9,4,0,90)) for k in range(6)]; [n('cl',a+88+k*3,3,up('E4',-k),60) for k in range(4)]
    a=A['b3']; [n('pz',a+f,3,p,66) for f,p in((8,'B3'),(12,'C4'),(16,'C#4'))]; [n('fl',a+18+k*4,2,'E5',52) for k in range(3)]; hit(a+34,'E2 A#2 E3 F3',112,5); [n('ob',a+f,d,p,64) for f,d,p in((46,8,'E4'),(55,14,'D#4'))]
    a=A['b4']; [n('cel',a+f,5,p,66) for f,p in((4,'E5'),(9,'G5'),(14,'E5'),(20,'A5'),(26,'G5'))]; [n('xy',a+48+k*1.3,1.3,up('E5',(0,1)[k%2]+k//2),78) for k in range(8)]; n('pz',a+58,4,'E3',90); n('wb',a+66,2,1,70)
    a=A['c1']; ch('tr',a+4,24,'E3 F3 B3',60); n('scr',a+8,22,0,90); hit(a+31,'E2 F2 B2 E3',118,10); n('gong',a+31,30,0,96); creep(a+42,a+88,76)
    creep(A['c2'],A['c2']+60,72); a=A['c2']; [n('cel',a+f,5,p,62) for f,p in((60,'E5'),(66,'G#5'),(72,'B5'))]; hit(a+78,'E2 B2 E3 G#3',98,5); n('vn',a+86,20,'E6',70)
    a=A['c3']; [n('cb',a+k*4,4,('E2','F2')[k%2],70+k*2) for k in range(11)]; ch('tr',a,60,'E4 F4 B4',62); [n('st',a+44+k*1.6,1.6,up('E4',k),64+k*4) for k in range(11)]; hit(a+62,'E3 B3',100,2); [n('bn',a+f,4,p,72) for f,p in((80,'E3'),(88,'D#3'),(98,'E3'),(106,'B2'))]
    a=A['c4']; [n('ob',a+f,d,p,62) for f,d,p in((4,9,'E4'),(14,9,'G4'),(28,10,'F#4'))]; [n('js',a+44+k*2,2,0,44+k*5) for k in range(14)]; [n('hn',a+46+i*9,8,p,84) for i,p in enumerate(('E3','B3','E4'))]
    a=A['d1']; ch('tr',a,24,'E4 F4 B4',66); [n('cl',a+8+k*2.4,2.4,up('E4',(0,1,2,1)[k%4]+k//4),56) for k in range(16)]; [n('pz',a+f,2,'E5',72) for f in(28,32,40,46)]; [n('cb',a+52+k*6,6,up('E2',k),70+k*5) for k in range(5)]
    a=A['d2']; n('hn',a,8,'E3',90); n('hn',a+8,8,'B3',94); hit(a+18,'E2 F2 A#2 E3 F3',120,8); [n('st',a+20+k*1.1,1.1,('E5','F5')[k%2],84) for k in range(34)]; hit(a+58,'E2 B2',96,3); n('sus',a+58,14,0,80)
    disco(A['d3'],A['d4'],108,0,1,0,1); [n('st',A['d3']+k*1.5,1.5,up('E5',(0,1,3,1)[k%4]),70) for k in range(68)]
    a=A['d4']; [n('st',a+k*1.2,1.2,up('E5',k),80+k*2) for k in range(13)]; hit(a+16,'E2 B2 E3 G3',116,5); n('gl',a+22,18,'E6',64); [n('bcl',a+f,d,p,66) for f,d,p in((40,5,'E3'),(46,5,'D3'),(52,10,'B2'))]
    a=A['e1']; [n('cel',a+f,8,p,52) for f,p in((2,'E5'),(12,'G5'))]; [n('pz',a+f,3,p,66) for f,p in((24,'E4'),(44,'F4'),(64,'F#4'))]; [n('fl',a+f,d,p,58) for f,d,p in((34,6,'B4'),(54,6,'C5'),(76,10,'D5'))]; [n('st',a+86+k*1.4,1.4,up('E4',k),50+k*4) for k in range(9)]; hit(a+100,'E3 B3',84,2); [n('fl',a+f,d,p,62) for f,d,p in((116,5,'G5'),(122,8,'E5'))]; ch('sl',a+126,24,'A3 C4 E4 G4',66); [n('jk',a+132+k*6,3,0,60+k*8) for k in range(3)]
    disco(A['e2'],A['e2']+40,80,0,0,0,1,1); disco(A['e2']+40,A['e3']+64,102,0); disco(A['e3']+64,A['e4'],78,20,0,0,1,1)
    a=A['e4']; disco(a,a+34,86,0,0); [n('fl',a+f,d,p,60) for f,d,p in((40,5,'E5'),(48,5,'F#5'),(56,8,'G5'))]; n('gl',a+63,10,'E6',66); ch('sl',a+62,24,'G3 B3 D4',56); [n('cb',a+86+k*3,3,('E2','F2')[k%2],70+k*3) for k in range(6)]; [n('wb',a+92+k*4,2,1,60) for k in range(4)]; n('tbf',a+108,10,'E4',96); n('bd',a+118,6,0,110); n('pz',a+127,4,'E3',86)
    b.save()
def mix():
    from fcs import FC
    k=Kit('pl10',N); F=FC(k); fl=lambda f,cut,db=-6,r=1.6,pan=0: F(f,'flag',db,r,pan,cut=cut,fo=.1,loop=1)
    a=A['a1']; fl(a+34,24,-8,1.7,.4)
    for q,t in(('a3',48),('c3',62),('e1',100)): a=A[q]; F(a+t-17,'gasp',-2,1.1,-.1,cut=13,fo=.05); F(a+t-1,'sneeze',7,1.1,room=.6); F(a+t,'air_duster',-6,1.5,cut=5); F(a+t+1,'splash_small',-7,1.6,cut=7)
    F(A['a3']+60,'party_blower',-8,.7,cut=10,fo=.05)
    a=A['a4']; F(a+62,'pipe_backup',-3,.8,cut=14,fo=.2); F(a+79,'metal_latches',-2,1.); k.P(a+104,'bite_apple_01',2,.95); F(a+113,'gulp',2,.9)
    a=A['a5']; F(a,'woosh',-3,.6); F(a+8,'fudge_pop',2,.6)
    a=A['b1']; F(a+7,'body_fall_with_lots_of_bass',4,.8); F(a+30,'air_duster',-6,.5,cut=40,fi=.1,fo=.5)
    a=A['b2']; [F(a+30+k_*9,'body_fall',3,.8+.05*k_,(.5,-.1,.3,-.2,.1,-.5)[k_],room=.5) for k_ in range(6)]; F(a+86,'metal_hit_floor_medium',-4,.9,-.4,cut=12)
    a=A['b3']; [F(a+18+q*6,'air_duster',-14,1.8,cut=3) for q in range(2)]
    a=A['b4']; [F(a+41+q*4,'footstep_dirt',-3,1.3,-.4+.1*q) for q in range(4)]; F(a+56,'cloth_mask_removed',1,.7,cut=12)
    a=A['c1']; F(a+8,'knob_clicky_turn',2,.6,room=.8); F(a+27,'sliding_door_large_close',4,.8,.2,room=.9); F(a+31,'body_fall_with_lots_of_bass',5,.5,.2,room=.9); F(a+32,'air_duster',-9,.35,0,cut=54,fi=.3,fo=.6,loop=1)
    a=A['c2']; [F(a+4+q*8.7,'footstep_dirt',-2,.7,0,room=.8) for q in range(4)]; F(a+66,'cloth_mask_removed',-3,1.,cut=8); F(a+78,'metal_sliding',-1,1.4,cut=10,room=.6)
    a=A['c3']; F(a+100,'cloth_mask_removed',-6,1.2,cut=8)
    a=A['c4']; F(a+22,'gulp',0,1.); F(a+46,'cloth_mask_removed',-3,.8,cut=10); F(a+50,'footstep_dirt',1,.7,room=.7)
    a=A['d1']; [F(a+f,'air_duster',-14,1.7,cut=3) for f in(28,34,42,46)]
    a=A['d2']; F(a+18,'scream',1,.9,-.4,cut=36,fo=.2,room=.8); F(a+58,'fudge_pop',2,.6,-.4); fl(a+60,16,-4,1.6,-.4)
    a=A['d3']; fl(a,104,-3,1.5); F(a+12,'body_fall',2,1.,-.6); F(a+34,'glass_ding',2,.6,0,room=.8); F(a+34,'metal_hit',0,.8,0,room=.7); F(a+54,'body_fall',2,1.,.6); F(a+64,'wood_hit',2,.8,.4); [F(a+4+q*7,'footstep_dirt',-4,.75,0) for q in range(14)]
    a=A['d4']; fl(a,16,0,1.6); F(a+16,'crashing_through_debris',2,1.6,room=.5); F(a+16,'glass_ding',3,1.,room=.8); F(a+20,'silverware_chaos',-9,1.9,cut=22,fo=.2)
    a=A['e1']; [F(a+f,'footstep_dirt',-6,1.1,-.4+.1*i) for i,f in enumerate((4,12,36,56,80))]; [F(a+f,'footstep_dirt',-6,.8,.3) for f in(25,45,64)]
    a=A['e4']; F(a+40,'air_duster',-13,1.8,cut=3); F(a+48,'air_duster',-13,1.8,cut=3); F(a+91,'gulp',1,1.1); F(a+118,'body_fall',4,.9,-.2,room=.5)
    lv=dict(a1=-23,a2=-15,a3=-22,a4=-22,a5=-15.5,b1=-18,b2=-20.5,b3=-20,b4=-21,c1=-18,c2=-19,c3=-20,c4=-20,d1=-20,d2=-17,d3=-14.5,d4=-18,e1=-22,e2=-17.5,e3=-17,e4=-21); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.35)
music(); mix()
