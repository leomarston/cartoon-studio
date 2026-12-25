"""Score and sounds from beat 9 on. music(G): the instruments; fx(G): the recorded sounds. b=O[shot], frames are frames of the shot"""
def music(G):
    O,n,seq,ch,mel,um,C_=[G[k] for k in('O','n','seq','ch','mel','um','C_')]
    def B(k): return O.get(k)
    # the title: the cord
    b=B('tt');n('bcl',b+102,3,'C3',66);n('bcl',b+105,3,'Eb3',66);n('pz',b+108,2,'F#4',60);n('bn',b+130,3,'Eb3',70);n('bn',b+134,3,'D3',70);n('bn',b+138,8,'C3',74);n('tri',b+146,6,0,44)
    # ---- E nobody at home
    b=B('e0');[n('pzb',b+f,4,p,72+8*k) for k,(f,p) in enumerate(((4,'C2'),(14,'Db2'),(24,'D2')))];[n('tim',b+f,4,'C2',56+10*k) for k,f in enumerate((4,14,24))];n('cb',b+26,26,'C2',52);n('bcl',b+36,8,'Eb3',46);n('ob',b+44,7,'G5',46)
    b=B('e1');n('cb',b,36,'C2',44);n('vib',b+25,10,'B4',40)
    b=B('e2');mel('oca',((b+4,5,'G5'),(b+10,4,'E5'),(b+15,4,'G5')),66);n('pz',b+4,2,'C4',46);n('pz',b+10,2,'G4',46);n('vn',b+20,20,'F#6',30);n('va',b+24,16,'C5',34);n('bcl',b+31,8,'Eb3',50)
    b=B('e3');seq('pz',b+4,2,'C4 Eb4 F#4 A4 C5 Eb5 F#5 A5 C6 Eb6 F#6',56,1.8,3);ch('tr',b+10,16,'C5 F#5',50);n('cb',b,26,'Db2',50)
    b=B('e4');ch('tr',b,30,'Eb5 A5',56);seq('pzb',b+8,3,'C2 C2 Db2 C2 D2 C2 Eb2',74,2,3);seq('pzb',b+27,1.5,'E2 F2',90,1.4)
    b=B('e5');[(ch('bs',b+f,3.4,c,96+9*k),n('tim',b+f,5,'C2',90+10*k),n('bd',b+f,5,0,86+10*k)) for k,(f,c) in enumerate(((4,'C3 F#3'),(11,'Db3 G3 C4'),(18,'D3 G#3 C4 F#4')))];ch('tr',b+20,14,'D5 G#5 C6',84);n('cym',b+18,16,0,80)
    b=B('e6');um(b,30,['C2','G2','C2','Eb2','C2'],['C4+Eb4','B3+D4','C4+Eb4','C4+Gb4','C4+Eb4'],86);seq('st',b,1.,'C5 Eb5 G5 C6 B5 G5 D5 B4 C5 Eb5 G5 C6 Eb6 C6 G5 Eb5 D5 F5 Ab5 B5 D6 B5 Ab5 F5 Eb5 G5 C6 Eb6 D6 B5',92,.9)
    b=B('e7');seq('st',b,1.,'C6 G5 Eb5 C5 D5 G5 B5 D6 Eb6 C6 G5 Eb5 F5 Ab5 C6 F6',92,.9);um(b,42,['C2','G2','Ab2','F2','C2','G2','B2'],['C4+Eb4','B3+D4','C4+Eb4','Ab3+C4','C4+Eb4','B3+D4','B3+F4'],84);seq('st',b+16,1.,'Eb6 C6 G5 C6 D6 B5 G5 B5 C6 Ab5 F5 Ab5 B5 G5 F5 D5 C5 Eb5 G5 C6 Eb6 G6 F6 D6 B5 G5 B5 D6 F6 Ab6',90,.9);n('xy',b+18,1.4,'E6',84);n('xy',b+24,1.4,'C6',84);n('xy',b+34,1.4,'G6',84)
    # ---- F for one blink
    b=B('f0');ch('tr',b,9,'C5 F#5 B5',90);n('bd',b+8,6,0,96);ch('bs',b+8,3,'C3 F#3 B3',92);mel('oca',((b+30,6,'G5'),(b+38,10,'E5')),54)
    b=B('f1');n('gl',b+14,3,'C6',66);n('gl',b+16,3,'C6',60);n('gl',b+17,3,'A5',62);n('gl',b+19,3,'A5',56);n('gl',b+24,6,'E6',56);ch('sl',b+24,10,'Ab2 Eb3 C4',46)
    b=B('f2');mel('vc',((b+2,10,'G3'),(b+13,8,'Eb3'),(b+22,8,'F3'),(b+31,12,'D3')),84);ch('tr',b+12,8,'Ab4 D5',60);ch('tr',b+30,12,'Ab4 D5 G5',72);[n('tim',b+f,4,p,84) for f,p in((22,'G2'),(44,'G2'),(46,'C2'))];ch('bs',b+44,3,'C3 Eb3 G3',84)
    b=B('f3');n('bd',b+5,5,0,70);n('pz',b+14,2,'E4',62);n('pz',b+18,2,'E4',58);seq('cl',b+26,1.2,'C5 B4 Bb4 A4 Ab4 G4 F#4',62,1.2);n('bcl',b+35,6,'C3',56)
    b=B('f4');[ch('sl',b+f,12,c,46+4*k) for k,(f,c) in enumerate(((0,'C3 Eb3 Ab3'),(12,'Db3 E3 A3'),(24,'D3 F3 Bb3'),(36,'Eb3 F#3 B3'),(48,'E3 G3 C4')))];[n('tu',b+f,10,p,58+3*k) for k,(f,p) in enumerate(((0,'C2'),(12,'Db2'),(24,'D2'),(36,'Eb2'),(48,'E2')))];[n('xy',b+f,1,'C7',44) for f in(6,12,18,30,42,52)]
    b=B('f5');seq('fl',b+3,1.1,'C6 D6 Eb6 F6 G6 Ab6 B6 C7 D7',66,1.);n('pz',b+16,2,'C4',84);n('tu',b+16,3,'C2',72)
    b=B('f6');mel('va',((b+3,12,'G4'),(b+15,12,'E4'),(b+27,9,'F4'),(b+36,8,'D4')),62);ch('sl',b+3,20,'C3 G3',34);ch('sl',b+24,20,'Bb2 F3',32)
    # ---- G room by room: a machine waltz, a semitone up with every door
    b=B('g1');um(b,60,['C2','G2','C2','Eb2','C2'],['Eb4+G4','D4+F4','Eb4+G4','Eb4+A4','Eb4+G4'],70);[n('xy',b+f,1.4,p,60) for f,p in((8,'C5'),(16,'D5'),(23,'Eb5'),(29,'F5'),(34,'G5'),(38,'Ab5'),(42,'B5'))];n('xy',b+52,1.6,'C6',74)
    b=B('g2');um(b,44,['Db2','Ab2','Db2','E2'],['E4+Ab4','Eb4+Gb4','E4+Ab4','E4+Bb4'],72);seq('xy',b+12,4,'Db5 Eb5 F5 G5 A5 B5 Db6',68,1.6)
    b=B('g3');um(b,32,['D2','A2','D2'],['F4+A4','E4+G4','F4+A4'],74);seq('pz',b+6,1.1,'D5 E5 F5 G5 A5 Bb5 C6 C#6 D6 E6 F6 G6',62,1.)
    b=B('g4');um(b,24,['Eb2','Bb2'],['Gb4+Bb4','F4+Ab4'],76);seq('cl',b+8,1.2,'Bb5 A5 Ab5 G5 Gb5 F5 E5 Eb5',58,1.1)
    b=B('g5');um(b,16,['E2','B2'],['G4+B4','F#4+A4'],78);n('gl',b+8,8,'E6',60)
    b=B('g6');n('pzb',b,4,'F2',80);n('pz',b+4,3,'C6',72);n('bn',b+10,5,'F2',66)
    b=B('g7');n('tri',b+10,10,0,58);n('cel',b+10,8,'C7',50);n('cel',b+16,8,'G6',46);n('cel',b+22,16,'C7',46)
    # ---- H the map
    b=B('h1');n('cb',b,20,'C2',30);seq('cl',b+24,5,'G4 E4 C4',46,4);n('pz',b+38,2,'E5',72);seq('bn',b+47,2.6,'C3 E3 G3 E3 C3',80,2.2)
    b=B('h2');[n('tim',b+6+q*1.5,1.4,'C2',26+1.4*q) for q in range(24)];n('cel',b+14,6,'E7',52);n('cel',b+24,6,'D7',52);n('bn',b+34,5,'C2',62);ch('tr',b+26,18,'C5 Db5',38)
    b=B('h3');seq('hp',b+10,2.1,'C4 D4 Eb4 G4 Ab4 C5 D5 Eb5 G5 Ab5 C6 D6 Eb6 G6 Ab6 C7',64,8);n('cel',b+46,12,'G7',56);n('cb',b,60,'C2',36)
    b=B('h4');n('cb',b,24,'C2',46);n('bcl',b+12,10,'Db3',42)
    b=B('h5');n('va',b+6,14,'Eb4',40);n('vc',b+6,14,'C3',42);ch('tr',b+20,14,'F#5 C6',62);n('pz',b+20,2,'C6',80)
    b=B('h6');ch('tr',b,10,'G5 Db6',50);seq('xy',b+10,.8,'C5 E5 G5 C6 E6',82,.8);seq('xy',b+14,.8,'G4 B4 D5 G5 B5',88,.8);seq('st',b+14,.7,'C4 E4 G4 C5 E5 G5',92,.7);n('pz',b+20,2,'E5',58);seq('fl',b+33,.8,'G5 B5 D6 G6',78,.8)
    # ---- I something else to eat
    b=B('w1')
    if b is not None:
        [n('pzb',b+f,4,p,80+6*k) for k,(f,p) in enumerate(((10,'C2'),(14,'Db2'),(18,'D2')))];ch('tr',b+6,16,'C5 F#5',52);ch('bs',b+22,3,'C3 G3 Eb4',94);n('tim',b+22,5,'C2',100);n('cb',b+26,12,'C2',60);n('bcl',b+30,8,'Db3',54)
        b=B('w2');n('pz',b+1,2,'E5',62);n('pz',b+7,2,'C5',62);ch('tr',b+12,14,'Eb5 A5',52);seq('cl',b+16,1.1,'G4 B4 D5 F5 G5',62,1.);n('pz',b+22,2,'C5',80);mel('vc',((b+26,7,'G3'),(b+33,8,'Eb3')),80);ch('sl',b+26,14,'C3 Ab3',40);seq('st',b+40,.7,'C5 Eb5 F#5 A5 C6',86,.7)
        b=B('w3');seq('fl',b,1.1,'C7 B6 A6 G6 F6 Eb6 D6 C6',74,1.);ch('bs',b+10,3,'C3 F#3 C4',108);n('bd',b+10,5,0,100);seq('xy',b+16,1.,'C4 Db4 C4 Db4 C4 Db4 C4 Db4',78,.9);n('slp',b+24,2.4,0,70);n('tim',b+28,5,'C2',90);ch('tr',b+28,6,'D5 G#5',64)
        b=B('w5');C_(b+4,'C2','Eb3 G3 C4');C_(b+14,'Db2','E3 Ab3 Db4');seq('pz',b+20,2,'D4 F4 A4 D5',74,1.6);n('pz',b+34,2,'A5',84);n('oca',b+36,5,'D6',58);[seq('cl',b+f,1.,q,80,.9) for f,q in((42,'E5 D#5'),(44,'E5 D#5'),(46,'E5 D#5'),(50,'F5 E5'),(52,'F5 E5'),(54,'F5 E5'))];n('pz',b+56,2,'C5',86);n('bn',b+58,3.4,'C3',80);seq('fl',b+62,.8,'C6 D6 E6 F6 G6 A6 B6',76,.8)
        b=B('w4');seq('tu',b+1,2.1,'C3 Bb2 Ab2 Gb2 F2 Eb2 Db2 C2',92,2.);seq('bn',b+7,2.1,'Eb3 Db3 C3 Bb2 Ab2 Gb2 F2 Eb2',84,2.);seq('xy',b+2,1.4,'C5 C5 C5 C5 C5 C5',60,1.);n('bd',b+30,6,0,70)
        b=B('w6');[(n('tu',b+f,5,p,94),n('tim',b+f,5,p,80),ch('bs',b+f,3,c,72)) for f,p,c in((4,'C2','C3 Eb3'),(14,'Db2','Db3 E3'),(22,'D2','D3 F3'),(28,'Eb2','Eb3 Gb3'))];[n('pzb',b+f,4,p,86) for f,p in((34,'E2'),(40,'F2'))];ch('tr',b+34,12,'E5 Bb5',50)
        # ---- J the wall, empty
        b=B('w7');[n('pz',b+f,2,p,66) for f,p in((4,'C5'),(8,'C5'),(14,'B4'),(22,'Bb4'))];n('cb',b,40,'C2',44);n('pz',b+34,2,'E5',44);n('va',b+36,8,'Eb4',40);seq('st',b+42,1.,'C5 D5 Eb5 F5 G5 Ab5 B5 C6',90,.95,3)
        b=B('w7b');n('vn',b+9,26,'E6',26);n('cel',b+20,8,'B6',34)
        b=B('w7c');n('cl',b+8,6,'E4',50);n('cl',b+15,8,'D4',46)
        b=B('w8');[(n('vib',b+f,8,p,48),n('pzb',b+f,4,'C2',44)) for f,p in((0,'C4'),(8,'C4'),(16,'Eb4'),(24,'F#4'))];mel('oca',((b+31,6,'G5'),(b+38,8,'E5')),60);n('cb',b,46,'C2',38)
        # ---- K the front door
        b=B('w9');[n('pz',b+f,1.6,p,68+2*k) for k,(f,p) in enumerate(zip((6,10,13,16,18,20,21,22,23,24,25,26),('C4','D4','Eb4','F4','F#4','G#4','A4','B4','C5','D5','Eb5','F#5')))];ch('tr',b+18,30,'F#4 C5',66);[(ch('bs',b+f,5,'C3 F#3 B3',98),n('tim',b+f,6,'C2',100),n('bd',b+f,6,0,90)) for f in(30,38)];n('cb',b+26,22,'C2',72)
        b=B('w10');seq('cel',b+8,1.,'C6 Db6 C6 Db6 C6 Db6',46,1.);seq('gl',b+15,1.1,'E6 D6 C6 B5 A5 G5 F5 E5',60,1.);n('tu',b+24,5,'F2',90);n('bd',b+24,5,0,72)
        b=B('w11');[ch('tr',b+f,10,c,70+9*k) for k,(f,c) in enumerate(((0,'C5 F#5'),(8,'Db5 G5'),(18,'D5 G#5 C6'),(28,'Eb5 A5 D6'),(38,'E5 A#5 E6')))];[(n('tim',b+f,5,'C2',88+6*k),ch('bs',b+f,3.4,'C3 F#3',80+8*k)) for k,f in enumerate((8,18,28,38))];seq('st',b+8,1.,'C4 Db4 D4 Eb4 E4 F4 F#4 G4 G#4 A4 A#4 B4 C5 Db5 D5 Eb5 E5 F5 F#5 G5 G#5 A5 A#5 B5 C6 Db6 D6 Eb6 E6 F6 F#6 G6 G#6 A6 A#6 B6 C7 C7 C7',84,.95,.6)
        # ---- L what else hangs on the wall. Nobody plays but the small one
        b=B('w12');mel('oca',((b+10,8,'G5'),(b+20,7,'E5'),(b+28,7,'F5'),(b+38,8,'D5')),62);n('pz',b+47,2,'C6',62);n('vn',b+52,18,'G5',30)
        b=B('w13');n('vn',b,30,'G5',34);n('hp',b+4,10,'C4',44);n('hp',b+16,10,'B3',42)
        b=B('w14');ch('sl',b,20,'Ab2 Eb3 C4',50);ch('sl',b+20,24,'F2 C3 Ab3',56);mel('vc',((b+2,16,'C4'),(b+20,22,'Ab3')),60)
        b=B('w15');ch('sl',b,16,'F2 C3 A3',52);ch('sl',b+18,18,'G2 D3 B3',56);n('cel',b+28,6,'G6',56);n('cel',b+36,5,'E6',58);n('cel',b+40,6,'G6',58);[n('pz',b+f,2,p,78) for f,p in((44,'C5'),(47,'B4'),(50,'C5'))];ch('sl',b+54,34,'C3 G3 E4 C5',58);mel('oca',((b+62,4,'G5'),(b+67,6,'C6'),(b+75,12,'E6')),74);mel('vn',((b+62,12,'C5'),(b+75,13,'G5')),60)
        b=B('w16');mel('hn',((b,9,'G4'),(b+10,10,'C5'),(b+22,24,'E5')),92);ch('sl',b,20,'C3 G3 E4',70);ch('sl',b+22,24,'F2 C3 A3 C5',74);[(n('tim',b+f,6,'C2',96),n('bd',b+f,6,0,86),ch('bs',b+f,3,'C#3 G3',70)) for f in(14,28)];n('cb',b,46,'C#2',54)
    # ---- R the lamp, S the knot, T two knocks, U slack
    if B('r1') is not None:
        b=B('r1');n('cel',b+14,5,'E6',40);n('cel',b+36,8,'G6',46);n('va',b+36,14,'C4',34)
        b=B('r2');[n('gl',b+f,4,p,58-2*k) for k,(f,p) in enumerate(((2,'C6'),(5,'D6'),(8.5,'C6'),(12.5,'D6'),(17,'C6'),(22,'D6')))];n('pz',b+26,2,'C4',70);n('vc',b+30,14,'Ab2',50);n('gl',b+58,4,'A5',60);n('gl',b+64,6,'E6',58)
        b=B('r3');[n('pz',b+f,2,p,68) for f,p in((8,'G4'),(16,'F4'),(28,'Eb4'))];mel('vc',((b+34,10,'C4'),(b+45,17,'Ab3')),62);ch('sl',b+34,28,'Ab2 Eb3',36)
        b=B('s1');seq('xy',b+6,1.4,'C4 C#4 D4 Eb4 E4 F4 F#4 G4 Ab4 A4 Bb4 B4 C5',78,1.2,1);[(n('tu',b+f,6,p,96),n('tim',b+f,6,'C2',88)) for f,p in((4,'C2'),(14,'Db2'),(24,'D2'))];ch('tr',b+4,34,'F#4 C5',60)
        b=B('s2');ch('tr',b,10,'C5 F#5',66);n('pz',b+10,2,'C5',86);n('pz',b+24,2,'Eb5',86);seq('st',b+30,1.,'G4 A4 B4 C#5 D#5 F5 G5 A5',84,.9,2);ch('bs',b+42,4,'C3 F#3 B3',104);n('tim',b+42,6,'C2',110);n('bd',b+42,6,0,100)
        b=B('s3');n('vib',b+18,8,'B4',44);n('bcl',b+26,14,'Db3',52)
        b=B('s4');seq('st',b+2,.8,'C4 D4 E4 F#4 G#4 A#4 C5 D5 E5 F#5 G#5 A#5 C6 D6 E6 F#6 G#6 A#6 C7 D7',88,.8,1);n('cym',b+18,8,0,64);ch('bs',b+22,3,'C3 E3 G#3 C4',108);n('bd',b+22,5,0,98)
        b=B('s5');[(n('bn',b+f,8,p,80),n('tu',b+f,8,p.replace('3','2'),76),n('tim',b+f,4,'C2',70)) for f,p in((2,'C3'),(12,'Db3'),(22,'D3'),(32,'Eb3'))];ch('tr',b+12,34,'C5 F#5',52)
        b=B('s6');[ch('tr',b+f,12,c,56+9*k) for k,(f,c) in enumerate(((6,'E4 A#4'),(18,'F4 B4 D5'),(30,'F#4 C5 Eb5')))];seq('cl',b+42,.9,'C4 E4 G4 C5 E5 G5 C6',84,.8,2);seq('fl',b+42,.9,'G4 C5 E5 G5 C6 E6 G6',80,.8,2);ch('tr',b+54,14,'G4 C#5 E5',78);[n('gl',b+f,3,p,74) for f,p in((66,'E6'),(70,'C6'),(74,'G6'))];n('tri',b+80,6,0,50)
        b=B('s7');ch('bs',b+10,4,'C3 G3 C4 E4',98);n('tu',b+10,6,'C2',100);n('cl',b+22,4,'C5',78);n('hn',b+22,4,'E4',78);n('pz',b+22,2,'G4',80);n('pic',b+30,3,'C7',66);n('pz',b+30,2,'C6',84);n('tri',b+34,8,0,48)
        b=B('s8');[n('pz',b+f,2,p,70) for f,p in((4,'C5'),(8,'B4'),(12,'Bb4'))];n('cl',b+18,3,'E5',56);n('cl',b+22,3,'Eb5',56);n('pz',b+26,2,'A4',74)
        b=B('t1');n('pzb',b+12,4,'C2',72)
        b=B('t3');n('tim',b+8,6,'C2',84);n('tim',b+16,6,'C2',84);ch('tr',b+20,24,'C6 Db6',24)
        b=B('t3b');n('xy',b+4,1.4,'C6',62);n('xy',b+18,1.4,'G5',62);n('pz',b+18,2,'G5',50)
        b=B('t5');[n('pzb',b+f,4,p,64-6*k) for k,(f,p) in enumerate(((11,'C2'),(18,'C2'),(26,'G2'),(36,'C2'),(46,'G2')))]
        b=B('u1');[n('hp',b+f,10,p,44-4*k) for k,(f,p) in enumerate(((24,'G4'),(32,'E4'),(40,'C4')))];n('pz',b+60,2,'C4',48)
        b=B('u2');n('pz',b+10,2,'C5',72);seq('bcl',b+12,3.2,'E3 D3 C3 B2 A2 G2',50,3.);n('cel',b+22,5,'E6',50);seq('bn',b+34,1.4,'C3 E3 G3',72,1.3);n('cel',b+50,5,'G6',50)
        b=B('u5');n('vc',b+26,30,'C3',34);n('va',b+40,30,'Eb4',26)
    # ---- presents
    b=B('p1');n('tu',b+14,5,'G2',62);n('tim',b+14,5,'C2',50);n('pz',b+16,2,'E5',58);n('pz',b+18,2,'D5',58);n('va',b+26,18,'Eb4',44);n('vc',b+26,18,'C3',46)
    b=B('p2');mel('vc',((b+2,10,'Eb3'),(b+13,10,'D3'),(b+25,10,'C3')),72);ch('sl',b+2,30,'C3 G3',34)
    b=B('p3');n('bn',b+2,6,'G2',60);[n('xy',b+10+3*k,1.2,p,66+k) for k,p in enumerate('C5 D5 Eb5 F5 G5 Ab5 Bb5 C6 D6 Eb6 F6 G6'.split())];n('pz',b+48,2,'C5',86);n('bn',b+50,6,'C3',66)
    b=B('p4');[(n('pz',b+f,2,p,72),n('cl',b+f,5,q,56),n('pzb',b+f,3,r,60)) for f,p,q,r in((8,'C5','E4','C2'),(24,'E5','G4','G2'),(38,'F5','A4','F2'),(50,'G5','B4','G2'),(60,'A5','C5','A2'),(69,'B5','D5','B2'))];n('cl',b+78,5,'C5',52);n('cl',b+84,6,'Bb4',52);n('wb',b+92,1,1,60);n('wb',b+94,1,0,56);n('pz',b+97,2,'C6',76);ch('sl',b+97,14,'C3 G3 E4',44)
    b=B('p5');n('va',b,26,'E4',44);n('va',b,26,'B3',40);mel('oca',((b+30,6,'G5'),(b+38,10,'E5')),58);ch('sl',b+28,24,'C3 G3 C4',42)
    b=B('p6');seq('gl',b+1,1.5,'E6 D6 C6 B5 A5 G5 F5 E5 D5 C5',52,1.4);n('pz',b+17,2,'G4',52);n('bn',b+26,12,'C3',44);n('vc',b+40,10,'Eb3',44);n('bn',b+50,12,'B2',44)
    b=B('p7');n('vn',b+10,24,'G5',22)
    b=B('p8');n('vn',b,38,'E6',32);seq('hp',b+10,10,'C5 E5 G5',54,10);ch('sl',b+16,24,'C3 G3 E4',46)
    b=B('p9');seq('bn',b+8,2.1,'C3 D3 E3 F3 G3 A3 B3 C4 D4',74,2.,2);seq('cl',b+16,2.1,'E4 F4 G4 A4 B4 C5 D5',66,2.,2);[n('tim',b+34+q*1.2,1.2,'G2',34+2.4*q) for q in range(24)];ch('tr',b+40,24,'G4 B4 D5',50)
    # ---- the laugh
    b=B('q0');C_(b+8,'C2','C3 E3 G3');C_(b+22,'G2','D3 F3 B3');C_(b+28,'G2','D3 F3 B3 D4');seq('st',b+34,.8,'G4 A4 B4 C5 D5 E5 F5 G5 A5 B5 C6 D6',78,.8,3);ch('tr',b+34,10,'F5 B5',70)
    b=B('q1');ch('tr',b,8,'F5 B5 D6',88);[n('tim',b+q,1.,'G2',70+5*q) for q in range(8)];C_(b+8,'C2','C3 E3 G3 C4');n('cym',b+8,30,0,112);ch('sl',b+8,26,'C3 G3 E4 C5 G5',96);seq('st',b+10,.5,'C4 E4 G4 C5 E5 G5 C6 E6 G6 C7',112,.6);n('gl',b+10,16,'G7',66);mel('hn',((b+12,8,'G4'),(b+20,8,'C5'),(b+28,10,'E5')),96);seq('hp',b+30,.8,'C7 B6 A6 G6 F6 E6 D6 C6 B5 A5 G5 F5',66,8);n('vn',b+34,16,'G6',36)
    b=B('q2');[n('cel',b+f,9,p,50) for f,p in((0,'G6'),(6,'E6'),(12,'C6'),(18,'D6'),(24,'G5'),(30,'E6'),(36,'C6'))];ch('sl',b,30,'C3 G3 E4',34);n('pz',b+16,2,'C5',60);n('pz',b+22,2,'E5',60);n('pz',b+28,2,'C6',62);n('bn',b+36,8,'C3',54);n('oca',b+40,5,'C6',62);n('cl',b+40,8,'E5',56)
    b=B('q3');n('pz',b+4,2,'C5',60);[n('pzb',b+f,3,'C2',54+8*k) for k,f in enumerate((10,18,26))]
    b=B('q3b');n('pzb',b+1,4,'C2',84);[(n('wb',b+f,1,k%2,60),n('bn',b+f,1.6,('E3','D3')[k%2],64)) for k,f in enumerate((20,22,24,26,28,30,32,34))];n('cel',b+38,3,'G6',42);n('cel',b+41,3,'E6',42);n('cel',b+44,3,'C6',44);n('pz',b+46,2,'C6',74);n('pzb',b+44,3,'C2',66)
    b=B('q4');[um(b+f,20,['C3','G2'],['E4+G4','D4+F4'],52) for f in(16,36,56,76)];seq('cl',b+16,2,'C5 E5 G5 B5 C6 B5 G5 E5',68,1.9);seq('cl',b+36,2,'E5 G5 B5 C6 B5 G5',68,1.9);seq('vn',b+52,2,'G4 B4 D5 G5 B5',62,2.);seq('vn',b+64,2,'A5 F5 D5 B4 G4',62,2.);seq('vn',b+76,2,'C5 E5 G5',62,2.);[n('pz',b+84+3*k,2,p,78) for k,p in enumerate('C5 D5 E5 F5 G5'.split())];n('pz',b+100,2,'C6',70);ch('sl',b+100,12,'C3 G3 E4',46)
    b=B('q5');[n('pz',b+f,2,p,56) for f,p in((6,'G4'),(10,'B4'),(14,'C5'),(18,'G5'),(22,'B5'),(26,'C6'),(40,'D5'))];n('bd',b+50,5,0,60);ch('sl',b+50,24,'C3 G3 E4 C5',60);n('gl',b+50,8,'C6',50);[n('pz',b+f,2,p,56) for f,p in((58,'G5'),(62,'A5'),(66,'B5'),(70,'D6'))];n('pz',b+74,2,'E6',74);ch('sl',b+76,38,'F2 C3 A3 F4',50);[(n('cl',b+f,6,p,66),n('cel',b+f,6,q,54)) for f,p,q in((88,'E5','E6'),(102,'G5','G6'))]
    b=B('q5b');mel('oca',((b+8,9,'G5'),(b+19,8,'E5'),(b+28,8,'F5'),(b+38,14,'D5'),(b+55,16,'C5')),66);[ch('sl',b+f,d,c,48) for f,d,c in((0,18,'C3 G3 E4'),(18,18,'F2 C3 A3'),(36,18,'G2 D3 B3'),(54,18,'C3 G3 E4'))];[n('hp',b+f,9,p,40) for f,p in((2,'C4'),(11,'G4'),(20,'F4'),(29,'A4'),(38,'G4'),(47,'B4'),(56,'C4'),(64,'E4'))]
    b=B('q6');[n('cel',b+f,12,p,46) for f,p in((4,'G6'),(14,'E6'),(24,'F6'),(40,'D6'),(72,'C6'))];ch('sl',b,40,'C3 G3',36);ch('sl',b+40,44,'F2 C3 A3',34);n('va',b+56,14,'E4',38)
    b=B('q7');[n('pz',b+f,2,p,66) for f,p in((4,'E5'),(6,'F5'),(18,'G5'))];um(b,40,['C3','G2'],['E4+G4','D4+F4'],54);mel('cl',((b+8,5,'G4'),(b+14,5,'C5'),(b+20,9,'E5'),(b+32,8,'D5')),64)
    b=B('q7b');n('pz',b+4,2,'F5',66);n('pz',b+8,2,'G5',70);mel('cl',((b+14,5,'E5'),(b+20,10,'C5')),56);ch('sl',b+66,16,'F2 C3 A3',56);ch('sl',b+82,14,'G2 D3 B3 F4',62);mel('hn',((b+66,14,'C4'),(b+82,13,'D4')),70)
    b=B('q8');mel('oca',((b+2,7,'G5'),(b+11,8,'C6'),(b+22,30,'E6')),74);mel('vn',((b+2,8,'E5'),(b+11,9,'G5'),(b+22,32,'C6')),60);ch('sl',b,54,'C3 G3 E4 C5',62);seq('hp',b+22,1.2,'C5 E5 G5 C6 E6 G6 C7',56,10);n('cel',b+56,8,'C7',50);n('pz',b+66,3,'C4',72);n('pzb',b+66,4,'C2',72)
HUM_=dict(d9=-14,d10=-6,e0=-3,e1=-7,e2=-9,e3=-3,e4=-3,e5=0,e6=-2,e7=-2,f0=2,f1=-10,f2=-4,f3=-2,f4=-6,f5=-6,f6=-10,g1=-4,g2=-6,g3=-5,g4=-11,g5=-6,g6=-7,g7=-13,h1=-16,h2=-13,h3=-9,h4=-6,h5=-12,h6=-8,w1=-10,w2=-10,w3=1,w5=-9,w4=-4,w6=-3,w7=-9,w7b=-13,w7c=-10,w8=-8,w9=0,w10=-5,w11=3,w12=-10,w13=-11,w14=-14,w15=-8,w16=-1)
def fx(G):
    O,P,foot_,tock,shff,knock,N,SH=[G[k] for k in('O','P','foot_','tock','shff','knock','N','SH')];LEN=dict(SH);R_='cloth_rustle_01';B=O.get
    b=B('tt');P(b+101,'swish_02',-9,.9,-.4,cut=6);P(b+108,'cloth_rustle_01',-9,1.1,-.1,cut=4);P(b+112,'snap_rope_01',1,1.1,-.1,cut=5);P(b+112,'twang_cable_01',-5,1.1,-.1,cut=9);P(b+116,'rubber_stretch_03',-5,.8,-.1,cut=5,p2=1.2);P(b+120,'pop_01',0,.8,-.2,cut=4);P(b+121,'whoosh_short_02',-3,1.2,-.5,cut=5);P(b+122,'boing_05',-12,1.2,-.4,cut=7);[P(b+f,'thud_05',-5-k,1.+.12*k,.1+.25*k,cut=5) for k,f in enumerate((130,134,138))]
    # it's on. it doesn't stop before the plug comes out. one sound, louder where it's near
    a=O['e0'];end=O['u1']+18 if 'u1' in O else O['p1'];cut=O['s4']+22 if 's4' in O else end;env=[];env2=[]
    for k,q in SH:
        if O[k]<a or O[k]>=cut: continue
        lv=HUM_.get(k,-6);hold=k in('f2','f3','f4','f5','f6');st=-60. if hold else lv;s2=lv+3 if hold else -60.
        for E_,v in((env,st),(env2,s2)): E_+=[(O[k]-a+.5,v),(O[k]-a+q-.5,v)]
    P(a,'vacuum_run_02',-7,.72,0,cut=cut-a,loop=True,lp=1500,fi=.2,fo=.05,env=env);P(a,'vacuum_loop_01',-11,.62,.1,cut=cut-a,loop=True,lp=700,fi=.2,fo=.05,env=env);P(a,'vacuum_run_02',-7,.56,0,cut=cut-a,loop=True,lp=1100,fi=.2,fo=.05,env=env2)
    if 's4' in O:
        S_=[(O['s4']+22,.76,-5),(O['s5'],.78,-4),(O['s5']+12,.83,-4),(O['s5']+22,.88,-4),(O['s5']+32,.93,-3),(O['s6'],.96,-3),(O['s6']+20,1.0,-2),(O['s6']+42,.70,1),(O['s6']+54,1.02,-2),(O['s7'],1.05,-4),(O['s7']+10,1.18,-6),(O['s7']+22,1.36,-8),(O['s7']+30,1.6,-10),(O['s8'],1.62,-10),(O['s9'],0,0)]
        for (f,p,g),(f2,*_) in zip(S_,S_[1:]): P(f,'vacuum_run_02',-7+g,p,0,cut=f2-f+1.,loop=True,lp=1500+1400*(p-.76),fi=.03,fo=.04)
        for k,g in(('s9',-9),('t1',-10),('t2',-11),('t3',None),('t3b',None),('t4',-12),('t5',-13),('t6',-17),('u1',-10)):
            q=LEN[k] if k!='u1' else 18
            if g is None: P(O[k],'vacuum_run_02',-13,.9,0,cut=q+.5,loop=True,lp=420,fi=.03,fo=.03)
            else: P(O[k],'vacuum_loop_01',g,2.3,0,cut=q+(.5 if k!='u1' else 0),loop=True,lp=5200,hp=900,fi=.03,fo=.03 if k!='u1' else .004)
    b=B('e0');[(P(b+f,'wheels_rattle_02',-9+2*k,.7,0,cut=5),P(b+f,'thud_05',-10+2*k,.8,0,cut=5,lp=700)) for k,f in enumerate((4,14,24))];P(b+36,R_,-15,1.5,.3,cut=3);P(b+48,'switch_click_03',-16,1.8,.3,cut=2)
    b=B('e1');[knock(b+f,g) for f,g in((8,0),(13,0),(18,2))]
    b=B('e2');[P(b+f,R_,-13,1.7,-.2,cut=3) for f in(6,10,14,18)];[P(b+f,'paper_02',-11,1.9+.1*k,-.1,cut=2,hp=1200) for k,f in enumerate((20,23,30))]
    b=B('e3');P(b+4,'paper_01',-10,1.3,0,cut=20,loop=True,fi=.2,hp=1500);[P(b+4+k*1.3,'crunch_nut_01',-19,2.2+.05*k,.2-.03*k,cut=1.5) for k in range(14)]
    b=B('e4');P(b+8,'wheels_rattle_01',-10,.6,0,cut=22,p2=1.4,fi=.2,lp=2400);[P(b+8+q,'bonk_wood_06',-14,.8+.02*k,0,cut=2) for k,q in enumerate((0,5,9,12,14.5,16.5,18,19.4,20.6,21.6))];P(b+14,'pop_02',-15,1.9,.6,cut=2)
    b=B('e5');[(P(b+f,'bonk_wood_03',-2+k,.75,0,cut=6),P(b+f,'teeth_clack_01',-3+k,.7,0,cut=5),P(b+f+1,'whoosh_short_02',-7+3*k,.8,0,cut=7)) for k,f in enumerate((4,11,18))];P(b+18,'whoosh_long_03',-2,.9,0,cut=17,fi=.2,fo=.04)
    b=B('e6');P(b,'whoosh_long_03',-3,1.,0,cut=30,fi=.02,fo=.05);[P(b+k*1.25,'slap_02',-9+(k%3),1.4+.12*(k%4),.2,cut=2) for k in range(24)];P(b+4,'scramble_bongo_01',-9,1.3,0,cut=24)
    b=B('e7');P(b,'whoosh_long_03',0,1.1,0,cut=46,loop=True,fi=.02,fo=.02);P(b+4,'clang_pipe_02',-6,1.3,.5,cut=10,rv=.3);P(b+4,'slap_01',-7,1.2,.5,cut=3);P(b+6,'rubber_stretch_03',-8,.9,.2,cut=9,p2=1.3);P(b+14,'slap_02',-8,1.5,-.4,cut=3);P(b+14,'squeak_toy_05',-12,1.6,-.4,cut=3);[P(b+f,'ding_01',-10,1.7+.2*k,-.3,cut=6) for k,f in enumerate((18,34))];P(b+24,'bonk_coconut_01',-11,1.7,-.3,cut=3);P(b+30,'pop_01',-7,1.1,.3,cut=3);P(b+64,'swish_03',-6,1.2,0,cut=6)
    b=B('f0');P(b,'whistle_fall_02',-13,1.2,0,cut=8,fi=.02,fo=.02);P(b,'whoosh_long_03',-2,1.1,0,cut=12,fo=.2);P(b+8,'splat_02',-3,1.1,.2,cut=6);P(b+8,'bonk_wood_02',-3,.9,.2,cut=5);P(b+8,'rubber_stretch_04',-8,1.,.2,cut=8);P(b+26,'squeak_toy_05',-15,1.7,-.2,cut=2.5)
    b=B('f1');[(P(b+f,'ding_01',-8,p,x,cut=7),P(b+f+2,'ding_01',-14,p,x,cut=4)) for f,p,x in((14,1.8,-.2),(16,2.1,.2))];P(b+18,'plate_1',-13,1.7,0,cut=6)
    b=B('f2');[P(b+f,'rubber_stretch_04',-5,p,0,cut=c,p2=q) for f,c,p,q in((12,8,.8,.6),(30,10,.8,.5))];P(b+22,'bonk_wood_03',-6,.8,0,cut=5);P(b+44,'teeth_clack_01',-1,.7,0,cut=4);P(b+46,'thud_01',0,.8,0,cut=8,lp=900);P(b+46,'squeak_2',-12,.6,0,cut=6)
    b=B('f3');P(b+4,'whoosh_short_02',-9,.8,0,cut=3);P(b+6,'teeth_clack_01',-7,.8,0,cut=3);[P(b+f,'slap_02',-10,1.8,0,cut=2.5) for f in(14,18)];P(b+26,'squeak_1',-10,.8,0,cut=8,p2=1.1);P(b+34,'plop_01',-8,1.3,0,cut=3);P(b+36,'thud_05',-3,.7,0,cut=6,lp=900)
    b=B('f4');[P(b+f,'switch_click_03',-10,1.5+.05*k,(-.4,.4)[k%2],cut=2) for k,f in enumerate((6,12,18,30,42,52))];P(b,'rubber_stretch_04',-9,.45,0,cut=56,p2=.8,fi=.2,fo=.2);[P(b+f,'squeak_2',-14,.8,0,cut=4) for f in(22,40)]
    b=B('f5');P(b+4,'cloth_rustle_01',-3,.8,.4,cut=16);P(b+4,'whoosh_long_02',-6,1.,.3,cut=18);P(b+6,'swish_02',-8,1.3,.2,cut=8);P(b+16,'slap_01',-4,1.1,0,cut=3)
    b=B('f6');P(b+44,'vacuum_on_02',-14,.6,0,cut=8,lp=900,fi=.1,fo=.2)
    b=B('g1');[P(b+f,'plop_01',-13+1.4*k,1.7-.09*k,-.2+.05*k,cut=3) for k,f in enumerate((8,16,23,29,34,38,42))];P(b+52,'plop_01',-2,1.,.1,cut=4)
    b=B('g2');[P(b+12+4*k,'pop_02',-8,1.2+.13*k,-.5+.16*k,cut=2.5) for k in range(7)];P(b+12,'swish_02',-14,1.4,0,cut=26,loop=True)
    b=B('g3');[P(b+6+k*1.1,'pop_02',-11,1.6+.05*k,-.4+.07*k,cut=1.5) for k in range(12)];P(b+6,'zip_03',-13,1.,0,cut=14);P(b+22,'twang_string_03',-8,1.4,.3,cut=5);P(b+26,'pop_01',-7,1.5,.3,cut=3)
    b=B('g4');P(b+8,'squeak_1',-10,1.3,0,cut=12,p2=1.6);P(b+12,'whistle_fall_02',-18,1.8,0,cut=10)
    b=B('g5');P(b+8,'triangle_01',-6,1.2,0,cut=8);P(b+7,'switch_click_03',-9,1.5,0,cut=2)
    b=B('g6');P(b+4,'twang_string_01',-4,1.4,0,cut=8);P(b+16,'whistle_fall_01',-13,1.5,0,cut=3)
    b=B('g7');[P(b+f,'ding_03',-9,1.5,p,cut=14,rv=.5) for f,p in((10,-.5),(16,.5),(22,0))]
    b=B('h1');[P(b+f,'steam_puff_01',-15,1.4,-.1,cut=7,fi=.08,fo=.2,lp=2600) for f in(0,10,20)];[P(b+f,R_,-14,1.7,.2,cut=3) for f in(24,28,32)];P(b+38,'pop_02',-9,1.3,-.3,cut=2.5);P(b+47,'slap_02',-10,1.7,0,cut=2.5)
    b=B('h2');[P(b+f,'ding_03',-11,1.8,p,cut=7) for f,p in((14,-.6),(24,.6))];P(b+34,'gulp_02',-6,1.1,0)
    b=B('h3');[P(b+10+2.1*k,'pop_02',-17,1.5+.05*k,-.6+.075*k,cut=1.5) for k in range(16)];P(b+46,'ding_01',-10,1.8,.6,cut=8)
    b=B('h5');P(b+20,'wheeze_1' if 0 else 'swish_03',-9,1.6,0,cut=4);P(b+21,'paper_02',-12,1.6,0,cut=3)
    b=B('h6');[(P(b+f,'whoosh_short_05',-6,1.5,.4,cut=4),P(b+f,'scramble_bongo_02',-10,1.5,.5,cut=6)) for f in(10,14)];P(b+24,'swish_02',-8,1.3,.5,cut=4);P(b+24,'slide_whistle_up_01',-15,1.5,.4,cut=4);P(b+28,'slap_02',-8,1.3,.2,cut=3);P(b+34,'whoosh_short_05',-5,1.8,.5,cut=3);P(b+16,'teeth_clack_01',-10,.7,-.5,cut=4);P(b+36,'munch_01',-12,1.1,-.5,cut=8)
    if B('w1') is not None:
        b=B('w1');P(b+6,'rubber_stretch_03',-9,1.2,.3,cut=6);[(P(b+f,'squeak_2',-8+k,.8+.1*k,-.1,cut=4),P(b+f,'slurp_straw_02',-13,1.2,.6,cut=4)) for k,f in enumerate((10,14,18))];P(b+22,'thud_01',2,.9,.2,cut=8,lp=1400);P(b+22,'cloth_rip_01',-7,1.4,.3,cut=5);P(b+24,'slurp_straw_01',-5,1.3,.7,cut=8);P(b+30,'switch_click_04',-13,.8,.6)
        b=B('w2');[P(b+f,R_,-15,1.6,0,cut=3) for f in(0,6)];P(b+14,'whoosh_short_05',-10,1.3,.2,cut=4);P(b+20,'slap_02',-10,1.3,.3,cut=2.5);P(b+22,'pop_02',-8,1.2,.3,cut=2.5);P(b+23,'pots_05',-14,1.7,.3,cut=5);P(b+32,R_,-12,1.4,.1,cut=5);P(b+40,'whoosh_short_05',-5,1.5,.4,cut=4)
        b=B('w3');P(b,'whoosh_short_01',-3,1.2,.3,cut=10);P(b+10,'bonk_wood_01',2,1.1,0,cut=5);P(b+10,'teeth_clack_02',-1,.8,0,cut=5);[P(b+18+2*k,'teeth_clack_01',-6,1.2+.1*k,0,cut=2) for k in range(3)];P(b+24,'slurp_straw_03',0,.8,0,cut=5);P(b+26,'gulp_01',-1,.8,0);P(b+28,'bonk_wood_03',-6,.7,0,cut=5)
        b=B('w5');P(b+4,'pots_02',-4,1.2,.2,cut=5);P(b+6,'whoosh_short_05',-5,1.4,.4,cut=3);P(b+14,'bonk_pan_01',-8,1.8,.3,cut=4);P(b+14,'bonk_coconut_02',-7,1.5,-.3,cut=4);P(b+16,'whoosh_short_05',-5,1.3,0,cut=3);[P(b+20+2*k,'pop_02',-10,1.7+.1*(k%2),-.1,cut=2) for k in range(4)];P(b+32,'slap_02',-8,1.3,.1,cut=2.5);P(b+34,'bonk_wood_06',-7,1.3,.1,cut=3);P(b+36,'boing_05',-13,1.9,.1,cut=6);[P(b+f,'paper_02',-6,1.4+.2*(k%2),(.3 if f<48 else -.3),cut=2) for k,f in enumerate((42,44,46,50,52,54))];P(b+56,'slap_01',-7,1.2,0,cut=3);P(b+62,'steam_puff_01',-3,1.1,.2,cut=6,fi=.02,fo=.1);P(b+62,'paper_01',-8,1.6,.3,cut=6)
        b=B('w4');P(b+1,'rubber_stretch_01',-5,.8,.5,cut=30,p2=.55);[P(b+4+k*1.7,'ratchet_01',-9,1.1,.5-.07*k,cut=1.7) for k in range(12)];P(b+13,'gulp_03',-1,.7,.1);P(b+20,'gulp_02',-3,.9,0);P(b+25,'gulp_01',0,.6,-.1);P(b+24,'squeak_2',-8,.6,-.1,cut=6)
        b=B('w6');[(P(b+f,'thud_05',-1,.8,-.3,cut=6),P(b+f,n_,-6,p,-.3,cut=5)) for f,n_,p in((4,'pots_01',1.),(14,'clang_pipe_03',1.3),(22,'bonk_coconut_01',1.3),(28,'bonk_wood_01',1.1))];[P(b+f,'wheels_rattle_02',-7,.6,-.2,cut=6) for f in(34,40)]
        b=B('w7');[P(b+f,'slap_02',-9,1.3+.06*k,.1-.05*k,cut=2.5) for k,f in enumerate((4,8,14,22))];P(b+34,R_,-6,1.7,-.1,cut=4);P(b+36,'squeak_toy_05',-14,1.8,-.1,cut=2.5);P(b+40,R_,-9,1.4,-.1,cut=3);P(b+44,'whoosh_short_02',-3,1.2,0,cut=5);P(b+44,'squeak_toy_03',-10,1.5,-.1,cut=3)
        b=B('w7b');P(b+8,'switch_click_03',-17,1.4,0,cut=2);P(b+20,'switch_click_03',-16,1.8,.3,cut=2)
        b=B('w7c');P(b+6,R_,-12,1.5,-.1,cut=4);P(b+8,'pop_02',-14,1.5,-.1,cut=2);P(b+10,'whoosh_short_05',-14,1.7,.1,cut=3)
        b=B('w8');[P(b+f,'switch_click_04',-8,.9,.3) for f in(0,8,16,20,24,30)];P(b+30,R_,-13,1.3,-.2,cut=4)
        b=B('w9');[(P(b+f,'cloth_rip_01',-7,1.3+.05*k,.6*(-1)**k,cut=3),P(b+f+2,'slurp_straw_02',-8,1.4,0,cut=3)) for k,f in enumerate((6,10,13,16,18,20,22,24,26))];[(P(b+f,'crash_wood_02',-3,.7,0,cut=9),P(b+f,'thud_01',0,.7,0,cut=9,lp=900)) for f in(30,38)];P(b+20,'whoosh_long_03',-2,1.,0,cut=28,fi=.3,fo=.05)
        b=B('w10');[P(b+f,'roll_settle_01',-13,1.6,-.1,cut=2) for f in(8,10,12)];P(b+14,'roll_3',-6,1.1,.1,cut=10,p2=1.6);P(b+24,'gulp_02',-2,1.,.6)
        b=B('w11');P(b,'whoosh_long_03',1,1.1,0,cut=48,loop=True,fi=.05,fo=.02);[(P(b+f,'skid_tyre_02',-6+k,1.3,0,cut=8),P(b+f,'squeak_1',-10,.8,0,cut=6)) for k,f in enumerate((8,18,28,38))];P(b+38,'teeth_clack_02',-6,.6,0,cut=4)
        b=B('w12');P(b+20,R_,-15,1.7,-.2,cut=3);P(b+34,'rubber_stretch_03',-14,1.7,-.2,cut=3);P(b+36,'pop_02',-12,1.9,-.2,cut=2);P(b+46,'squeak_1',-12,1.4,-.2,cut=3);P(b+48,'suck_pop_01',-4,1.3,-.2,cut=4);P(b+52,R_,-14,1.6,0,cut=3)
        b=B('w13');P(b,'cloth_rustle_01',-17,2.,.3,cut=28,loop=True);P(b+14,'ding_01',-18,1.3,0,cut=4)
        b=B('w14');P(b+18,'switch_click_03',-18,1.2,0,cut=2)
        b=B('w15');P(b+4,'whoosh_short_05',-14,1.3,.1,cut=4);P(b+10,R_,-9,1.5,.3,cut=4);P(b+18,'slap_02',-8,1.4,.1,cut=3);P(b+18,'cork_01' if 0 else 'pop_02',-9,1.,.1,cut=3);P(b+26,'ratchet_02',-12,1.4,.1,cut=2.5);P(b+28,'switch_click_01',-7,1.4,.1);P(b+38,'switch_click_03',-15,1.8,.1,cut=2);[P(b+f,R_,-12,1.6,-.2,cut=3) for f in(44,47,50)];P(b+74,R_,-11,1.5,.1,cut=5)
        b=B('w16');P(b,'whoosh_long_03',-4,.9,0,cut=48,loop=True,fi=.2,fo=.1);[(P(b+f,'wheels_rattle_02',-4,.6,0,cut=7),P(b+f,'thud_01',1,.75,0,cut=9,lp=900)) for f in(14,28)]
    if B('r1') is not None:
        b=B('r1');[P(b+f,'rubber_stretch_03',-14,1.6,0,cut=3) for f in(2,34)];P(b+14,'slap_02',-13,1.8,0,cut=2);P(b+20,'pop_02',-11,1.4,0,cut=2);P(b+24,'ding_01',-13,1.3,0,cut=3);P(b+28,'roll_settle_03',-15,1.6,0,cut=5)
        b=B('r2');P(b+2,'roll_settle_01',-7,1.1,0,cut=24,p2=.7);P(b+26,'bonk_wood_06',-8,1.4,0,cut=3);[P(b+f,'switch_click_04',-13,.9,0) for f in(46,52)];P(b+58,'ding_01',-9,1.8,.2,cut=6);P(b+64,'bonk_wood_06',-13,1.6,.2,cut=2)
        b=B('r3');[P(b+f,'switch_click_03',-9,1.2-.1*k,-.2+.2*k,cut=2.5) for k,f in enumerate((8,16,28))]
        b=B('s1');[P(b+6+k*1.4,'bonk_wood_06',-9+.3*k,.9+.05*k,-.4+.06*k,cut=2) for k in range(13)];P(b+4,'skid_tyre_01',-9,.8,0,cut=26);[P(b+f,'squeak_1',-12,.7,0,cut=5) for f in(8,18,28)]
        b=B('s2');P(b+4,'whoosh_long_02',-7,.9,0,cut=30,fi=.1,fo=.1);[P(b+f,'whoosh_short_02',-6,.9,p,cut=5) for f,p in((10,-.5),(24,.5))];P(b+34,'rubber_stretch_04',-9,.6,0,cut=8);P(b+42,'body_fall_01',5,.8,0);P(b+42,'crash_wood_02',-2,.8,0,cut=8);P(b+44,'twang_string_01',-12,.7,0,cut=8)
        b=B('s3');P(b+18,'switch_click_03',-15,1.4,0,cut=2)
        b=B('s4');P(b+2,'whoosh_long_02',-1,1.1,0,cut=18,p2=1.5,fi=.05,fo=.03);P(b+2,'wheels_rattle_01',-13,.8,0,cut=16);P(b+22,'suck_plunger_01',2,.9,0,cut=6);P(b+22,'slurp_straw_01',-5,.8,0,cut=8)
        b=B('s5');[(P(b+f,'rubber_stretch_04',-4,.7+.08*k,0,cut=7),P(b+f+1,'gulp_01',-9,.8+.08*k,0)) for k,f in enumerate((12,22,32))]
        b=B('s6');P(b+6,'rubber_stretch_01',-7,.5,0,cut=34,p2=.9);[P(b+f,'squeak_2',-12,.7+.05*k,0,cut=4) for k,f in enumerate((12,20,28,34))];P(b+42,'slurp_2',1,.6,0,cut=10,p2=.9);P(b+42,'whoosh_long_02',0,.8,0,cut=10,fi=.1,fo=.03);P(b+54,'suck_plunger_01',-2,1.,0,cut=4);[P(b+f,'ding_02',-6,p,x,cut=6) for f,p,x in((66,1.5,.1),(70,1.8,.4),(74,1.3,-.1))];P(b+76,'roll_settle_02',-9,1.4,0,cut=8)
        b=B('s7');[(P(b+f,'steam_puff_01',g,p,0,cut=8,fo=.2,p2=p*1.2),P(b+f,'pop_01',g-2,p,0,cut=3)) for f,g,p in((10,-1,.7),(22,-4,1.),(30,-7,1.5))];[P(b+2+5*k,'skid_2',-16,1.1,-.4,cut=4) for k in range(8)]
        b=B('s8');[P(b+f,'switch_click_01',-6,1.2+.06*k,-.3+.2*k,cut=3) for k,f in enumerate((4,8,12,26))];P(b+20,'squeak_2',-14,1.4,.3,cut=3)
        b=B('t1');P(b+4,'whoosh_short_05',-16,.8,0,cut=4);P(b+12,'pots_06',-3,.8,0,cut=5,rv=.3)
        b=B('t2');[knock(b+f,-1,.8,.3) for f in(12,20)]
        b=B('t3');[(P(b+f,'thud_01',4,.8,0,cut=7,lp=700,rv=.4),P(b+f,'bonk_wood_05',-2,.7,0,cut=5,lp=1400,rv=.4)) for f in(8,16)];[P(b+f,'squeak_2',-12,1.2,.1,cut=3) for f in(38,44)]
        b=B('t3b');P(b+4,'bonk_wood_06',-7,1.5,0,cut=3);P(b+18,'bonk_wood_06',-8,1.7,.2,cut=3);P(b+18,'pop_02',-14,2.1,.2,cut=1.5)
        b=B('t4');P(b+8,'cloth_rustle_01',-10,1.,0,cut=5);P(b+14,'steam_puff_01',-12,.5,0,cut=12,fi=.1,fo=.4,lp=1100)
        b=B('t5');shff(b+4,-3,0);shff(b+11,-2,.1);[(P(b+f,'thud_05',-7-2*k,.8,.2+.2*k,cut=5,lp=900),P(b+f-3,R_,-9-2*k,.7,.2+.2*k,cut=6)) for k,f in enumerate((26,36,46))]
        b=B('u1');shff(b+4,-9,-.6);P(b+18,'snap_rope_01',2,1.1,-.3,cut=5);P(b+18,'plug_01',1,1.,-.3);[P(b+f,'cloth_rustle_01',-12-k,.7,-.2+.2*k,cut=6) for k,f in enumerate((24,32,40))];P(b+60,'thud_05',-13,1.3,.1,cut=4)
        b=B('u2');P(b+10,'plop_01',2,.8,0);P(b+10,'suck_pop_01',-4,.8,0,cut=4);P(b+11,'steam_puff_01',-5,.6,0,cut=22,fi=.02,fo=.5,lp=2200);[P(b+f,'pop_01',-7,p,x,cut=3) for f,p,x in((22,1.4,-.2),(34,.8,0),(50,1.6,.2))];P(b+34,'cloth_rustle_01',-6,.7,-.2,cut=8)
        b=B('u3');P(b,'wheels_spokes_01',-16,1.4,0,cut=18,p2=.6,fo=.2);P(b+18,'bonk_wood_06',-14,1.7,0,cut=2);P(b+62,'switch_click_04',-13,.8,0)
        b=B('u4');P(b+30,'squeak_2',-17,.45,.3,cut=8,rv=.5)
        b=B('u5');[P(b+f,'pop_02',-14,1.7,.1,cut=2) for f in(8,20)];P(b+22,R_,-11,1.5,0,cut=3);P(b+84,R_,-17,1.6,0,cut=3)
    # ---- presents
    b=B('p1');P(b+12,'wheels_rattle_02',-9,.8,.1,cut=5);P(b+14,'thud_05',-6,.9,.1,cut=5);[foot_(b+f,1.5,-.2,2) for f in(16,18)];P(b+17,'squeak_toy_05',-14,1.7,-.4,cut=2.5)
    b=B('p2');[P(b+f,'switch_click_04',-13,.9,p) for f,p in((8,-.2),(12,.1),(24,0))]
    b=B('p3');P(b+6,'squeak_2',-9,.6,-.1,cut=5);[(P(b+10+3*k,'teeth_clack_01',-5,1.+.05*k,.1,cut=2),P(b+11+3*k,'ratchet_01',-10,1.3+.05*k,.2,cut=1.5)) for k in range(12)];P(b+46,'pop_01',-6,1.,.2,cut=3);P(b+48,'bonk_wood_04',-3,1.2,.3,cut=5);P(b+51,'bonk_wood_06',-13,1.3,.3,cut=3)
    b=B('p4');[(P(b+f,n_,-6,p,x,cut=5),P(b+f-4,'squeak_2',-18,.8,x,cut=3)) for f,n_,p,x in((8,'bonk_wood_06',1.1,-.6),(24,'clang_pipe_02',1.6,-.3),(38,'paper_02',1.2,0),(50,'bonk_wood_05',1.6,.15),(60,'bonk_coconut_03',1.7,.3),(69,'ding_01',1.4,.45))];P(b+72,'roll_settle_02',-15,1.6,.45,cut=6);P(b+92,'clang_pipe_02',-11,1.8,-.3,cut=3);P(b+94,'switch_click_01',-8,1.2,-.3)
    b=B('p5');[P(b+f,'pop_02',-17,1.6,0,cut=1.5) for f in(14,18,24)];foot_(b+32,1.8,-.2);foot_(b+40,1.8,-.3)
    b=B('p6');P(b,'roll_3',-6,1.2,-.3,cut=16,p2=.8,fo=.3);P(b+16,'thud_06',-13,1.8,.2,cut=3);P(b+42,'switch_click_03',-17,1.5,0,cut=2);P(b+50,'switch_click_03',-17,1.5,0,cut=2)
    b=B('p7');P(b+10,'whoosh_short_05',-16,1.2,.2,cut=4);knock(b+34,-6,1.1,.4);knock(b+56,-10,1.7,.4);knock(b+88,3,.8,.5);P(b+88,'rubber_stretch_04',-10,.8,0,cut=5)
    b=B('p8');P(b+10,'switch_click_03',-17,1.7,0,cut=2)
    b=B('p9');[P(b+8+2.1*k,'teeth_clack_01',-7,1.1+.06*k,.2-.05*k,cut=2) for k in range(9)];P(b+34,'rubber_stretch_04',-9,.6,-.2,cut=28,p2=1.);[P(b+f,'cloth_rustle_01',-9,.8,-.4,cut=5) for f in(36,42,48,54)];P(b+50,'steam_puff_01',-8,1.5,.2,cut=12,p2=2.)
    b=B('q0');[(P(b+f,'roar_1',g,p,.1,cut=c,fo=.05),P(b+f,'whoosh_short_01',g-2,.9,0,cut=8)) for f,g,p,c in((8,1,1.25,7),(22,2,1.2,5),(28,4,1.1,8))];P(b+34,'whoosh_long_02',-3,1.2,0,cut=10,fi=.2,fo=.02,p2=1.6);P(b+36,'rubber_stretch_04',-7,.6,0,cut=8)
    b=B('q1');P(b+4,'rubber_stretch_04',-5,.6,-.3,cut=4);P(b+8,'roar_1',6,1.,-.2,cut=30,fo=.4,rv=.3);P(b+8,'crash_1',0,.8,0,cut=16);P(b+8,'whoosh_1',4,.8,0,cut=14);P(b+10,'steam_puff_01',2,.5,0,cut=34,fi=.05,fo=.6,lp=2600);P(b+22,'whoosh_short_01',2,.9,-.2,cut=6);P(b+12,'slide_whistle_up_02',-13,1.4,.2,cut=12)
    b=B('q2');P(b,'steam_puff_01',-16,.35,0,cut=26,fi=.3,fo=.5,lp=900);[P(b+f,'pop_02',-9,p,.2,cut=2.5) for f,p in((16,1.3),(22,1.5),(28,1.9))];P(b+36,'switch_click_04',-9,.9,-.2);P(b+38,'swish_03',-9,1.3,.2,cut=5);P(b+38,'plop_01',-9,1.4,.2,cut=3)
    b=B('q3');shff(b+2,-6,.6);P(b+8,'splat_01',-10,1.6,-.1,cut=4);P(b+10,'vacuum_off_02',-22,.8,-.3,cut=6);shff(b+12,-1,.5);shff(b+22,2,.4)
    b=B('q3b');P(b+1,'thud_01',-2,.8,0,cut=8,lp=900);P(b,R_,-3,.7,0,cut=6);[P(b+f,'paper_02',-6,1.1+.15*(k%2),-.1,cut=3) for k,f in enumerate((20,22,24,26,28,30,34,36))];P(b+44,'thud_05',-5,.8,.1,cut=6,lp=1000);P(b+46,R_,-15,2.,.2,cut=2);P(b+52,'switch_click_03',-17,1.8,.2,cut=2)
    b=B('q4');P(b+4,R_,-9,.8,.4,cut=8);[P(b+f,'paper_02',-8,.75+.07*(k%4),.0,cut=d,lp=3800,fi=.03,fo=.08) for k,(f,d) in enumerate(((16,8),(24,8),(36,6),(42,6),(52,5),(57,5),(64,5),(69,5),(76,6),(84,2.5),(87,2.5),(90,2.5),(93,2.5),(96,2.5)))];P(b+102,R_,-9,.8,.5,cut=8)
    b=B('q5');shff(b,-14,.8);[P(b+f,R_,-14,1.6,-.5,cut=2.5) for f in(6,10,14)];[P(b+f,'pop_02',-17,1.9,-.5,cut=1.5) for f in(18,22,26)];P(b+43,'whoosh_short_05',-9,1.2,-.2,cut=6);P(b+43,'slide_whistle_up_02',-17,1.6,-.2,cut=6);P(b+50,'steam_puff_01',-6,.7,-.1,cut=9,fo=.3,lp=2200);P(b+50,'thud_05',-7,.9,-.1,cut=5,lp=900);[P(b+f,'pop_02',-16,1.9,-.2,cut=1.5) for f in(58,62,66,70)];P(b+74,'steam_puff_01',-11,1.2,.1,cut=6,fo=.2,lp=3000);[P(b+f,R_,-10,1.1,0,cut=5) for f in(88,102)]
    b=B('q5b');P(b+10,R_,-8,.9,-.2,cut=7);P(b+24,R_,-13,1.4,.3,cut=5);[P(b+f,'steam_puff_01',-22,.6,-.1,cut=12,fi=.2,fo=.3,lp=900) for f in(44,60)]
    b=B('q6');[P(b+f,'steam_puff_01',-19,.45,.2,cut=14,fi=.2,fo=.3,lp=800) for f in(4,28,52,74)];P(b+40,'switch_click_04',-10,.8,-.2);P(b+72,'switch_click_04',-10,.9,0)
    b=B('q7');[P(b+f,'paper_02',-8,1.7,.0,cut=2,lp=5000,hp=900) for f in(4,6)];foot_(b+14,1.5,.2);foot_(b+18,1.5,.3)
    b=B('q7b');[P(b+f,'paper_02',-6,1.5+.1*k,-.2,cut=2.5,lp=5000,hp=900) for k,f in enumerate((0,2,4,6,8))];[knock(b+f,g,1.,.4) for f,g in((34,0),(42,0),(56,2))];P(b+66,R_,-8,.9,-.4,cut=7);P(b+70,'switch_click_04',-9,.9,-.4);P(b+78,R_,-10,1.4,.3,cut=4)
    b=B('q8');P(b+10,'switch_click_04',-14,.9,0);P(b+32,'rubber_stretch_04',-20,.8,0,cut=5);P(b+56,'switch_click_04',-9,.8,0);P(b+66,'switch_click_01',-6,.9,0)
TG=dict(e0=-26,e1=-34,e2=-29,e3=-24,e4=-22,e5=-19,e6=-18,e7=-18,f0=-24,f1=-30,f2=-24,f3=-29,f4=-25,f5=-23,f6=-29,g1=-24,g2=-24,g3=-23,g4=-23,g5=-23,g6=-26,g7=-32,h1=-27,h2=-28,h3=-26,h4=-32,h5=-27,h6=-22,
    w1=-24,w2=-25,w3=-20,w5=-21,w4=-22,w6=-21,w7=-24,w7b=-35,w7c=-33,w8=-29,w9=-20,w10=-27,w11=-17,w12=-29,w13=-31,w14=-26,w15=-25,w16=-20,p1=-29,p2=-29,p3=-26,p4=-27,p5=-29,p6=-31,p7=-40,p8=-30,p9=-23,q0=-18,q1=-16,q2=-28,q3=-30,q3b=-27,q4=-25,q5=-25,q5b=-25,q6=-30,q7=-27,q7b=-28,q8=-22)
TG.update(dict(r1=-33,r2=-29,r3=-28,s1=-21,s2=-20,s3=-34,s4=-19,s5=-23,s6=-21,s7=-22,s8=-27,t1=-33,t3=-31,t3b=-33,t5=-31,u1=-36,u2=-29,u5=-35));HUM_.update(dict(r1=-7,r2=-9,r3=-9,s1=0,s2=1,s3=-8,s4=-1))
TG.update(dict(tt=-27))
