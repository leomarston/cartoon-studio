"""Swap. The chase is Offenbach's galop from 'Orphee aux Enfers' (1858, free to use): he is a croissant, after all"""
import sys
src=open('/home/claude/show/act3/snd2.py').read(); src=src[:src.index('def part_one()')].replace('ep4.py','ep7.py').replace("Band('pl2'","Band('pl7'"); exec(src)
import random
R=random.Random(9)
GAL='C5 - - - D5 F5 E5 D5 G5 - G5 - G5 A5 E5 F5 D5 - D5 - D5 F5 E5 D5 C5 C6 B5 A5 G5 F5 E5 D5 C5 - - - D5 F5 E5 D5 G5 - G5 - G5 A5 E5 F5 D5 - D5 - D5 F5 E5 D5 C5 G5 D5 E5 C5 - C5 -'.split(); HAR='C G C G G G C G C G C G G G G C'.split()
def cancan(f0,f1,e=4.125,lead=(('st',7),('pic',19)),v=100,k0=0,tr=0,full=1):
    """e: frames to an eighth"""
    k=0
    while f0+k*e<f1-1:
        q=(k+k0)%64; p=GAL[q]; f=f0+k*e; C_=HAR[q//4]
        if p!='-':
            L=1
            while q+L<64 and GAL[q+L]=='-': L+=1
            [n(i,f,min(L*e*.86,f1-f),up(p,o+tr),v+(8 if q%4==0 else 0)-(14 if i=='pic' else 0)) for i,o in lead]
        if full:
            if q%2==0: n('tu',f,e*.9,up({'C':'G2','G':'D2' if q%4 else 'A2'}[C_] if q%4==0 else 'D2',tr),v-2); n('bd',f,4,0,v-6); (n('cym',f,8,0,v-26) if q%4==0 else None)
            else: ch('hn',f,e*.7,' '.join(up(x,tr) for x in {'C':'B3 D4 G4','G':'C4 D4 F#4'}[C_].split()),v-16); n('sn',f,3,0,v-20); n('tam',f,3,0,v-34)
        else:
            if q%4==0: n('pzb',f,e,up({'C':'G2','G':'D2'}[C_],tr),v-10)
        k+=1
def lounge(f0,f1,v=58):
    """a canteen at noon"""
    k=0; C_=('B3 D4 F#4','A3 C#4 E4','B3 D4 F#4','C4 E4 F#4'); M_='D5 r B4 r A4 r F#4 r E4 F#4 A4 r B4 r r r'.split(); B_=('G2','D2','E2','A2','G2','D2','A2','D2')
    while f0+k*5.5<f1-2:
        f=f0+k*5.5
        if k%4==0: n('ub',f,9,B_[k//4%8],v+16)
        if k%4 in(2,3): ch('rh',f,4,C_[k//8%4],v-6)
        n('jh',f,2,0,v-16 if k%2 else v-6)
        if k%4==2: n('jwb',f,2,0,v-18)
        if M_[k%16]!='r': n('cl',f,5,M_[k%16],v+6)
        k+=1
def musette(f0,f1,bt=7.,v=64,m='B4 D5 G5 F#5 E5 D5 E5 C5 A4 B4 r r A4 C5 F#5 E5 D5 C5 B4 D5 A4 G4 r r',i='hca'):
    m=m.split(); k=0; B_=('G2','E2','A2','G2','D2','A2','D2','G2'); cr=('B3 D4 G4','B3 D4 G4','C4 E4 A4','B3 D4 G4','C4 D4 F#4','C4 D4 F#4','C4 D4 F#4','B3 D4 G4')
    while f0+k*bt<f1-2:
        f=f0+k*bt
        if k%3==0: n('ub',f,bt*1.2,B_[k//3%8],v+12)
        else: ch('gt',f,bt*.5,cr[k//3%8],v-6)
        if m[k%len(m)]!='r': n(i,f,bt*.94,m[k%len(m)],v+8)
        k+=1
def music():
    a=A['a1']; lounge(a,a+88,60)
    a=A['a2']; lounge(a,a+27,60); [n('bn',a+f,4,p,72) for f,p in((31,'E3'),(37,'D#3'))]; ch('tr',a+30,20,'E3 A#3',62); hit(a+53,'E2 A#2 E3 G3',96,4); [n('st',a+56+k,1,up('E4',k*3),76) for k in range(8)]; n('tu',a+68,5,'E2',94); n('bd',a+68,4,0,90); [n('bcl',a+f,d,p,74) for f,d,p in((78,4,'B3'),(83,7,'A#3'))]
    a=A['a3']; [n('vn',a+k*2.2,1.8,('E5','F5')[k%2],80+k//2) for k in range(14)]; [n('pz',a+k*4.4,2,'B3',64) for k in range(7)]; [n('sax',a+f,d,p,78) for f,d,p in((34,4,'E3'),(39,4,'G3'),(44,10,'F#3'))]; n('ub',a+34,8,'E2',84); n('cui',a+58,4,0,60)
    a=A['a4']; n('ub',a+2,5,'E2',74); [n('hp',a+10+k*1.3,6,p,74) for k,p in enumerate('G4 B4 D5 G5 B5 D6 G6 B6 D7'.split())]; ch('sl',a+10,34,'G3 B3 D4 G4',70); [n('cel',a+24+k*2.6,3,p,58) for k,p in enumerate('B5 D6 G6 F#6 D6 B5 G5 B5'.split())]; [n('hca',a+f,d,p,70) for f,d,p in((62,6,'B4'),(69,6,'D5'))]; [n('tim',a+80+k*2,2,'E2',52+k*7) for k in range(8)]; [n('st',a+80+k*2,2,('E4','F4')[k%2],70+k*3) for k in range(8)]
    change(A['a5'],('bs','tp'),108); a=A['a5']; [n('tbf',a+56+k*0,8,'E3',70) for k in range(1)]; musette(a+60,a+100,6.6,62)
    a=A['a6']; [n('pz',a+f,3,p,66) for f,p in((9,'E4'),(20,'F4'))]; ch('tr',a+24,40,'E3 F3',54); [n('pz',a+34+k*3.,2,up('E4',k%4),60+k*3) for k in range(10)]; [n('cb',a+f,6,p,74) for f,p in((36,'E2'),(46,'F2'),(56,'F#2'))]; hit(a+66,'E2 A#2 E3 F3',104,5); roll(a+72,a+84,40,112)
    cancan(A['a7'],A['a8'],4.125,(('st',7),('pic',7),('tp',-5)),104); a=A['b1']; n('jc',A['a7'],20,0,100); n('jc',a+5,20,0,96)
    a=A['a8']; lounge(a,a+10,50); cancan(a+11,a+54,4.125,(('pic',7),),70,0,0,0); lounge(a+54,a+58,50); cancan(a+58,a+92,4.125,(('pic',7),),72,32,0,0); n('bcl',a+92,7,'E3',70)
    a=A['b2']; ch('tr',a,48,'E3 F3 A#3',62); [(n('tu',a+f,5,p,84),n('bd',a+f,4,0,70)) for f,p in((2,'E2'),(15,'F2'),(28,'E2'),(40,'F2'))]; [n('cl',a+f,3,p,66) for f,p in((9,'B3'),(22,'C4'),(35,'B3'))]; hit(a+52,'E2 A#2 E3 F3',108,4); [n('pz',a+f,3,p,74) for f,p in((66,'E4'),(80,'D#4'))]; [n('bn',a+f,4,p,80) for f,p in((92,'B2'),(97,'E3'))]
    a=A['b3']; [n('tp',a+f,d,p,96) for f,d,p in((0,3,'G4'),(4,3,'B4'),(8,10,'D5'))]; ch('hn',a+8,10,'G3 B3 D4',84); [n('jwb',a+f,2,0,70) for f in(20,49)]; n('wb',a+34,3,1,54); [n('pz',a+f,3,p,68) for f,p in((58,'D4'),(63,'A#3'))]; [n('tb',a+f,d,p,74) for f,d,p in((78,5,'E3'),(84,10,'D#3'))]
    a=A['b4']; [n('bn',a+k*4.5,3,('E3','B2')[k%2],70) for k in range(4)]; n('ub',a+24,4,'E2',80); [n('st',a+36+k*1.5,1.4,up('E4',k),66+k*4) for k in range(12)]; [n('tim',a+42+k*1.5,1.5,'E2',56+k*6) for k in range(8)]; hit(a+54,'E2 B2 E3 G#3 B3 E4',116,6); [n('pz',a+f,3,p,76) for f,p in((66,'B3'),(79,'F4'),(90,'C5'))]; [n('ub',a+88+k*4,3,up('E2',k),78+k*4) for k in range(5)]
    cancan(A['b5'],A['b6'],4.0,(('st',7),('pic',7),('tp',-5)),106,0); [n('xy',A['b5']+14+i*7,3,up('G5',i*1),100) for i in range(1,10)]
    a=A['b6']; [n('sl',a+k*2,2,up('G5',-k*2),70) for k in range(4)]; n('tu',a+8,5,'G2',90); n('pz',a+18,3,'D4',72); n('pz',a+34,3,'D#4',72); [(n('cb',a+58+k*5,4,('E2','F2')[k%2],90+k*4),n('vc',a+58+k*5,4,('E3','F3')[k%2],80+k*4)) for k in range(5)]
    cancan(A['b7'],A['c1']-6,3.7,(('st',7),('pic',7),('tp',-5),('xy',7)),108,24); a=A['b7']; hit(a,'G2 D3 G3 B3',110,5)
    a=A['c1']; [n('hca',a+f,d,p,66) for f,d,p in((4,9,'B4'),(14,9,'A4'),(24,14,'G4'))]; [ch('gt',a+f,8,c,54) for f,c in((4,'G3 B3 D4'),(14,'F#3 A3 D4'),(24,'E3 G3 B3'),(48,'C4 E4 G4'),(58,'B3 D4 G4'),(68,'A3 C4 E4'))]; [n('hca',a+f,d,p,68) for f,d,p in((48,8,'C5'),(58,8,'D5'),(68,12,'E5'))]; [n('ub',a+f,8,p,72) for f,p in((4,'G2'),(14,'D2'),(24,'E2'),(48,'C3'),(58,'B2'),(68,'A2'))]; [n('bcl',a+f,d,p,74) for f,d,p in((94,4,'D#3'),(99,4,'D3'),(104,8,'C#3'))]; musette(a+122,a+150,4.7,70)
    a=A['h1']; waltz(a,a+13,58,None); n('tri',a+14,8,0,50); waltz(a+16,a+84,60,'cl',7.4)
    a=A['c2']; [n('jwb',a+f,2,0,66) for f in(20,34,48)]; lounge(a,a+18,60); [n('ub',a+f,5,p,84) for f,p in((20,'G2'),(34,'A2'),(48,'B2'))]; [ch('rh',a+f,5,c,64) for f,c in((20,'B3 D4 G4'),(34,'C4 E4 A4'),(48,'D4 F#4 B4'))]; roll(a+58,a+68,36,96); hit(a+69,'G2 D3 G3 B3 D4 G4',116,8); ch('bs',a+69,26,'G3 B3 D4 G4',104); [n('hp',a+69+k*1.1,8,p,84) for k,p in enumerate('G4 B4 D5 G5 B5 D6 G6 B6 D7 G7'.split())]; [n('cel',a+76+k*2,3,R.choice(('G6','B6','D6','F#6')),60) for k in range(12)]
    b.save()
def mix():
    from fcs import FC
    k=Kit('pl7',N); F=FC(k); flap=lambda f,cut,db=-6,r=1.6,pan=0: F(f,'flag',db,r,pan,cut=cut,fo=.1,loop=1)
    a=A['a1']; [F(a+f,'silverware_chaos',-15,.9,p,cut=30,fo=.4,room=.8) for f,p in((2,-.5),(34,.1),(60,.5))]
    a=A['a2']; F(a+19,'metal_latch',-3,1.); F(a+53,'metal_sliding',-2,.8,.2,cut=12); F(a+58,'woosh',-6,.8,.5); F(a+67,'body_fall',-1,1.1); F(a+67,'squishy_and_wet',-7,1.1,cut=9)
    a=A['a4']; F(a+7,'metal_latches',-1,.9); k.P(a+48,'bite_apple_01',2,.9); F(a+49,'crashing_through_debris',-12,1.7,cut=10); F(a+79,'gulp',2,.8)
    a=A['a5']; F(a+1,'woosh',-3,.6); F(a+14,'woosh',-1,.5); F(a+14,'fudge_pop',2,.6,room=.5); F(a+14,'body_fall_with_lots_of_bass',1,.9,room=.5); F(a+20,'liquid_pouring',-18,2.,cut=20,fo=.4)
    a=A['a6']; [(flap(a+t0,9,-8 if t0 else -5,1.7,p),F(a+t0+8,'wood_hit',-11,1.7,p,cut=5)) for t0,p in((0,-.3),(26,.3),(34,-.1),(38,.5))]; flap(a+42,24,-6,1.5); F(a+66,'inflatable_hammer_hit',-12,1.2)
    a=A['a7']; flap(a,72,-5,1.4); [F(a+f,'wood_hit',-9,.9,p) for f,p in((20,-.4),(44,.5))]
    a=A['b1']; F(a+4,'door_open',3,.8,room=.8); F(a+6,'wood_hitting_ground',3,.7,room=.8); flap(a+12,48,-6,1.4)
    a=A['a8']; flap(a+14,34,-17,1.4,0); flap(a+62,32,-17,1.4,0)
    a=A['b2']; F(a+52,'crashing_through_debris',-9,1.8,cut=8); k.P(a+52,'bite_apple_01',-1,1.25)
    a=A['b3']; F(a+3,'woosh',-5,.9); F(a+78,'squishy_and_wet',-5,1.1,cut=9)
    a=A['b4']; F(a+1,'mouth_sounds' if 'mouth_sounds' in F.d else 'squishy_and_wet',-7,1.1,cut=16); F(a+23,'gulp',0,1.1); F(a+34,'balloon',-3,.8,cut=20,fo=.03); F(a+54,'fudge_pop',4,.7,room=.5); F(a+54,'body_fall',0,1.,room=.4); F(a+68,'body_fall',-6,1.2)
    a=A['b5']; [(F(a+14+i*7,'fudge_pop',0,.8+.05*i,(-.5,.4)[i%2],room=.4)) for i in range(1,10)]; flap(a,60,-8,1.4)
    a=A['b6']; [F(a+8+i,'body_fall',-8,1.2,-.4+.25*i,cut=8) for i in range(4)]; [F(a+56+i*2,'silverware_dropped',-8,1.1,-.4+.3*i,cut=9) for i in range(3)]
    a=A['b7']; flap(a,34,-7,1.4); [F(a+q*6,'footstep_dirt',-4,1.,-.5+q*.09) for q in range(12)]
    a=A['c1']; [F(a+q*12+4,'footstep_dirt',-9,.9,-.5+.2*q) for q in range(2)]; F(a+26,'wood_hit',-9,.7,cut=8); F(a+33,'pipe_backup',-2,.8,.3,cut=16,fo=.2); F(a+53,'cloth_mask_removed',-3,.8,-.2,cut=8); F(a+91,'squishy_and_wet',-7,1.1,cut=9)
    a=A['h1']; F(a+11,'metal_case_closed',-1,.9,-.1); F(a+18,'metal_sliding',-7,.8,-.4,cut=12,fo=.15); F(a+42,'metal_sliding',-6,.9,.1,cut=11,fo=.15)
    a=A['c2']; F(a+66,'metal_latches',0,.9,-.2); F(a+67,'metal_latches',0,1.,.2)
    lv=dict(a1=-22,a2=-21,a3=-20,a4=-20.5,a5=-17,a6=-20,a7=-14.5,b1=-14.5,a8=-23,b2=-19,b3=-19.5,b4=-19,b5=-14.5,b6=-20,b7=-14.5,c1=-21.5,h1=-21.5,c2=-18.5); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.35)
music(); mix()
