"""Night Wash 1. a whistle, a guitar and a double bass that has all night. the heron marches, the capybara is one low note, and in space there is only one possible waltz (Strauss, 1866)"""
import sys
src=open('/home/claude/show/act3/snd2.py').read(); src=src[:src.index('def part_one()')].replace('ep4.py','cw1.py').replace("Band('pl2'","Band('cw1'"); exec(src)
import random
R=random.Random(9)
WH=((0,.62,'E4'),(.66,.3,'G4'),(1,1.7,'A4'),(3,.62,'G4'),(3.66,.3,'E4'),(4,.62,'D4'),(4.66,.3,'E4'),(5,.9,'C4'),(6,1.8,'A3'),(8,.62,'C4'),(8.66,.3,'D4'),(9,.9,'E4'),(10,.62,'G4'),(10.66,.3,'E4'),(11,.9,'D4'),(12,.62,'C4'),(12.66,.3,'D4'),(13,.9,'C4'),(14,1.8,'A3'))
BL=('A2','E3','A2','C3','C3','G2','C3','E3','F2','C3','F2','A2','E2','B2','A2','E2'); CL=('A3 C4 E4','G3 C4 E4','A3 C4 F4','G#3 B3 D4')
def shuffle(f0,f1,bt=12.,v=70,lead=(('whi',12),),k0=0,bass=1,gt_=1,br=1,tr=0,full=0):
    k=0
    while f0+k*bt<f1-2:
        f=f0+k*bt; q=(k+k0)%16
        if bass: n('ub',f,bt*.9,up(BL[q],tr),v+4)
        if gt_: c=CL[q//4]; (ch('gt',f+bt*.66,bt*.3,' '.join(up(p,tr) for p in c.split()),v-12) if q%2 else ch('gt',f,bt*.5,' '.join(up(p,tr) for p in c.split()),v-20))
        if br: n('jr' if 0 else 'jh',f,2,0,v-22); n('jh',f+bt*.66,2,0,v-32); (n('js',f,3,0,v-24 if not full else v-6) if q%2 else None); (n('jk',f,3,0,v-4) if full and q%2==0 else None)
        if full: ch('st',f,bt*.9,' '.join(up(p,tr+12) for p in CL[q//4].split()[1:]),v-26) if q%4==0 else None
        for t,d,p in WH:
            if int(t)==q and f+(t-q)*bt<f1: [n(i,f+(t-q)*bt,d*bt,up(p,o+tr),v+2) for i,o in lead]
        k+=1
def danube(f0,f1,bt=8.,v=78):
    """it is in the public domain, and it knows its way around up there"""
    M_=[(0,1,'D4'),(1,1,'D4'),(2,1,'F#4'),(3,1,'A4'),(4,2.4,'A4'),(13,1,'D4'),(14,1,'D4') if 0 else (13,1,'D4')]
    def ph(b0,a,c,ans1,ans2): return [(b0,.95,a[0]),(b0+1,.95,a[1]),(b0+2,.95,a[2]),(b0+3,2.6,c)],[(b0+4,ans1),(b0+5,ans1),(b0+7,ans2),(b0+8,ans2)]
    P_=[(('D4','F#4','A4'),'A4','F#5 A5','D5 F#5'),(('D4','F#4','A4'),'A4','F#5 A5','E5 G5'),(('C#4','E4','B4'),'B4','G5 B5','E5 G5'),(('C#4','E4','B4'),'B4','G5 B5','D5 F#5'),(('D4','F#4','A4'),'D5','A5 D6','F#5 A5'),(('D4','F#4','A4'),'D5','A5 D6','G5 B5')]; H=(('D3','F#3 A3 D4'),)*4+(('A2','G3 C#4 E4'),)*4+(('D3','F#3 A3 D4'),)*2+(('G2','G3 B3 D4'),)*2
    for i,(a,c,x,y) in enumerate(P_):
        b0=i*12; L1,L2=ph(b0+0,a,c,x,y)
        for t,d,p in [(b0-1 if i==0 and 0 else b0,.95,a[0]),(b0+1,.95,a[1]),(b0+2,.95,a[2]),(b0+3,3.2,c)]:
            f=f0+t*bt
            if f<f1-2: [n(z,f,d*bt*.96,p if z!='st' else up(p,0),v+w) for z,w in(('st',4),('vc',0),('hn',-10))]
        for t,p in L2:
            f=f0+t*bt
            if f<f1-2: ch('fl',f,bt*.5,p,v-6); ch('pz',f,3,p,v-8); n('tri',f,4,0,v-34)
    k=0
    while f0+k*3*bt<f1-4: f=f0+k*3*bt; b_,c_=H[min(len(H)-1,(k//2)%12)] if 0 else H[(k//4)*2%12 if 0 else min(11,(k*12)//24)]; n('pzb',f,4,b_,v); ch('pz',f+bt,3,c_,v-14); ch('pz',f+2*bt,3,c_,v-16); k+=1
def low(f,p='A2',v=76,d=9): n('tu',f,d,p,v); n('bcl',f,d,p,v-14)
def music():
    a=A['s1']; shuffle(a,a+120,12,66)
    a=A['s2']; [n('ub',a+f,9,p,68) for f,p in((0,'A2'),(12,'E3'),(24,'A2'),(36,'C3'))]; [n('fl',a+k*2.3,2,p,46) for k,p in enumerate('E6 F6 E6 D#6 E6 G6 F#6 F6 E6 D#6 D6 D#6 E6 F6 E6 D#6 E6 r'.split()) if p!='r']; low(a+62,'E2',66)
    a=A['s3']; K=(8,20,30,38,46,56,66,76); [n('sn',a+k*4,2,0,54+18*(k%2==0)) for k in range(21)]; [(ch('hn',a+f,4,p,86),n('sn',a+f,4,0,90),n('tim',a+f,4,'A2',70)) for f,p in zip(K,('A3 E4','C4 G4','D4 A4','C4 G4','D4 A4','E4 B4','C4 G4','A3 E4'))]; [n('bn',a+k*8,5,('A2','E2','A2','B2','C3','G2','C3','D3','E3','B2')[k],70) for k in range(10)]; [n('pic' if 0 else 'fl',a+4+k*8,3,p,64) for k,p in enumerate('A5 C6 B5 A5 G5 A5 B5 C6 D6'.split())]; n('ob',a+94,12,'E4',58)
    a=A['s4']; low(a+12,'A1' if 0 else 'A2',84,6); n('js',a+12,3,0,80); [n('hp',a+30+k*.8,5,p,64) for k,p in enumerate('A3 C4 E4 G4 A4 C5 E5 G5 A5 C6'.split())]; low(a+44,'E2',66); n('wb',a+50,2,1,58)
    a=A['s5']; [n('xy',a+k*2,1.9,p,72) for k,p in enumerate('A4 C5 E5 C5 A5 E5 C5 E5 G4 C5 E5 C5 G5 E5 C5 E5 F4 A4 C5 A4 F5 C5 A4 C5 E4'.split())]; [n('ub',a+k*8,6,p,76) for k,p in enumerate(('A2','C3','G2','C3','F2','A2','E2'))]; [n('jh',a+k*4,2,0,54) for k in range(12)]
    a=A['s6']; ch('tr',a+8,34,'E4 G#4 B4',56); [n('st',a+12+k*2,2,up('E4',k),50+k*2) for k in range(15)]; hit(a+44,'A3 C#4 E4 A4',84,5); n('gl',a+46,8,'A5',60)
    a=A['s7']; [n('pz',a+f,3,p,60) for f,p in((2,'E4'),(6,'G4'),(10,'A4'))]; n('cel',a+17,12,'A5',66); n('cel',a+20,12,'E6',60); low(a+30,'A2',60)
    a=A['s8']; shuffle(a,a+72,12,60,(('hca',0),),0,1,1,0); ch('sl',a+72,78,'A3 E4 A4',46); ch('tr',a+84,66,'E5 A5',44); [n('st',a+110+k*2,2,up('A4',k),46+k*3) for k in range(20)]; n('ch',a+100,50,'E5',52); n('ob',a+60,8,'E5',54)
    a=A['s9']; [n('st',a+k*1.4,1.4,up('E5',-k),84) for k in range(14)]; n('cym',a+12,12,0,90); hit(a+20,'A1 A2 E3 A3 C4 E4',122,10); n('gong',a+20,40,0,100); ch('tr',a+24,30,'A3 D#4',60); [n('gl',a+f,10,p,54) for f,p in((58,'E6'),(66,'B5'),(92,'E6'))]; low(a+74,'A2',64); n('fl',a+80,10,'E5',46)
    a=A['s10']; ch('tr',a,50,'E5 F5 B5',60); hit(a+8,'E3 A#3 E4',84,3); [n('xy',a+12+k*2,1.8,('E5','F5')[k%2],56) for k in range(18)]; low(a+30,'A2',62); hit(a+51,'A3 E4',80,2); [n('pz',a+f,3,p,64) for f,p in((58,'A4'),(62,'C5'),(66,'E5'),(74,'A4'))]
    a=A['s11']; [n('sn',a+k*4,2,0,46+12*(k%2==0)) for k in range(15)]; [n('bn',a+k*8,5,('A2','E2','A2','B2','C3','G2','C3','E3')[k],62) for k in range(8)]; [n('gl',a+k*20+6,6,('E6','B5','C6')[k],50) for k in range(3)]; ch('tr',a+62,32,'E3 A#3 D4',66); [n('cb',a+64+k*3,3,up('E2',k),70+k*3) for k in range(10)]; hit(a+94,'A2 E3 A3 C#4 E4',104,5); n('sg' if 0 else 'fl',a+100,12,'E5',52); low(a+106,'A2',60)
    a=A['s12']; [n('pz',a+f,3,p,64) for f,p in((2,'A3'),(6,'C4'),(10,'E4'))]; ch('tr',a+14,26,'E4 A4 B4',60); [n('hp',a+12+k*2,5,p,56) for k,p in enumerate('A5 E5 C5 A4 A5 E5 C5 A4 A5 E5 C5 A4'.split())]; [n('bn',a+44+k*5,5,up('E3',-k),66-4*k) for k in range(4)]; [n('pz',a+f,3,p,64) for f,p in((66,'A3'),(70,'C4'),(74,'E4'),(78,'G4'),(82,'A4'))]; hit(a+88,'E3 A#3 E4',88,3); [n('tbf',a+94+k*7,7,up('D4',-k),74-5*k) for k in range(4)]; low(a+126,'E2',62); n('wb',a+140,2,1,50)
    a=A['s13']; n('tub' if 1 else 'cel',a+2,24,'A3',70); [ch('eg',a+f,10,p,72) for f,p in((6,'A2 E3 A3'),(18,'G2 D3 G3'))]; [n('whi',a+f,d,up(p,12),62) for f,d,p in((8,6,'A4'),(15,2,'E4'),(17,2,'A4'),(19,9,'E4'))]; hit(a+30,'A2 E3 A3',96,3); [n('sn',a+36+k*2,1.6,0,40+k*4) for k in range(10)]; [n('hn',a+44+k*4,4,p,76) for k,p in enumerate(('A3','C4','D4'))]; hit(a+58,'A2 E3 A3 E4 A4',112,10); ch('eg',a+58,16,'A2 E3 A3 C#4 E4',88)
    # he hits on the beat, so the band plays at the speed of a pickaxe
    a=A['s14']; hs=(12,26,40,54,68,82,96); bt=14.; [ (n('ub',a+h-14,6,p,82),n('ub',a+h-7,5,q,74),n('clp',a+h-7,3,0,70),n('jk',a+h,3,0,92),n('jh',a+h-3.5,2,0,54),n('jh',a+h-10.5,2,0,50),ch('gt',a+h-7,3,c,70),n('tim',a+h,5,'A2',72)) for h,p,q,c in zip(hs,('A2','A2','C3','C3','D3','E3','A2'),('E3','G3','G2','E3','A2','B2','E3'),('A3 C4 E4','A3 C4 E4','G3 C4 E4','G3 C4 E4','A3 D4 F#4','G#3 B3 E4','A3 C4 E4'))]; [n('sax',a+t,d,p,78) for t,d,p in((14,4,'A3'),(18,3,'C4'),(21,5,'D4'),(28,8,'E4'),(42,4,'G4'),(46,3,'E4'),(49,4,'D4'),(56,8,'C4'),(70,4,'A3'),(74,3,'C4'),(77,4,'D4'),(84,4,'E4'),(89,5,'D4'))]; hit(a+96,'A2 E3 A3 C4 E4',92,4); [n('gl',a+88+k*3,4,p,52) for k,p in enumerate('E6 G6 B6 A6'.split())]; [n('cel',a+f,6,p,56) for f,p in((106,'A5'),(114,'C6'),(122,'E6'))]; [n('pz',a+118+k*6,3,('A4','B4','C5','D5','C5','B4','A4','E4')[k],54) for k in range(8)]
    a=A['s15']; [n('gl',a+f,8,p,62) for f,p in((6,'A5'),(11,'E6'),(15,'A6'))]; ch('sl',a+4,30,'D4 F#4 A4',50); bt=5.6; [(n('whi',a+36+k*bt,bt*.8,up(p,12),64),n('cel',a+36+k*bt,bt,up(p,12),60)) for k,p in enumerate('D4 F#4 A4 F#4 D5 A4 B4 G4 D4 A4'.split())]; [(n('tu',a+36+k*bt*2,4,('D3','A2')[k%2],66),ch('gt',a+36+bt+k*bt*2,3,'F#3 A3 D4',58)) for k in range(5)]
    a=A['s16']; [n('sn',a+k*2,1.6,0,38+k*3) for k in range(12)]; hit(a+24,'D3 A3 D4',84,2); ch('tr',a+30,100,'A3 D4 G#4',58); [n('st',a+34+k*2.4,2.4,up('A3',k//2),54+k) for k in range(40)]; [n('cb',a+60+k*4,4,up('A1' if 0 else 'A2',(0,1)[k%2]),64+k*2) for k in range(18)]; [n('hn',a+f,d,p,80) for f,d,p in((84,14,'A3'),(98,14,'D4'),(112,18,'G#4'))]
    a=A['s17']; [n('tim',a+k*2,2,'A2',70+k*2) for k in range(15)]; ch('tr',a,40,'A3 D#4 A4',70); [n('st',a+20+k*1.5,1.5,up('A3',k),72+k) for k in range(26)]; n('gong',a+30,40,0,90); [(n('tp',a+f,d,p,100),n('hn',a+f,d,up(p,-12),96)) for f,d,p in((58,5,'A4'),(63,5,'D5'),(68,5,'E5'),(73,18,'A5'))]; hit(a+73,'D2 A2 D3 F#3 A3 D4',112,14)
    a=A['s18']; danube(a+4,A['s20']+26,8.,80); ch('sl',a+4,60,'D4 F#4 A4',42)
    a=A['s20']; ch('tr',a+26,26,'E5 F5',46); [n('gl',a+f,7,p,54) for f,p in((36,'E6'),(46,'D#6'))]; hit(a+58,'E3 A#3',74,2); [n('ob',a+f,d,p,56) for f,d,p in((66,8,'E4'),(76,8,'D#4'),(86,14,'D4'))]; n('bn',a+98,12,'A2',56)
    a=A['s21']; [n('st',a+k*1.7,1.7,up('A5',-k),76) for k in range(30)]; [n('cb',a+20+k*4,4,up('A3',-k),70) for k in range(8)]; hit(a+52,'A1 A2 E3',118,4); [n('bn',a+f,d,p,64) for f,d,p in((66,7,'E3'),(74,7,'C3'),(82,12,'A2'))]; low(a+92,'A2',58)
    # the same tune, but as a comet would hum it
    a=A['s22']; [n('cel',a+4+t*13,d*13,up(p,12),54) for t,d,p in((0,1,'E4'),(1,1,'F#4'),(2,2,'A4'))]; [n('pz',a+f,3,p,62) for f,p in((44,'A4'),(52,'C#5'),(62,'E5'),(66,'A4'),(70,'C#5'))]; [n('xy',a+72+k*1.6,1.6,up('A4',(0,4,7,12,16,19,12)[k]),62) for k in range(7)]; [n('hp',a+84+k*1.8,9,p,68) for k,p in enumerate('A3 C#4 E4 A4 C#5 E5 A5 C#6 E6'.split())]; ch('sl',a+86,52,'A3 E4 A4 C#5',60); ch('ch',a+86,50,'E4 A4 C#5',58); [n('gl',a+f,10,p,56) for f,p in((104,'E6'),(114,'C#6'),(124,'A5'))]
    a=A['s23']; shuffle(a,a+48,12,64,(('whi',12),('vn',0)),0,1,1,1); [n('hp',a+47+k*1.5,8,p,70) for k,p in enumerate('A3 E4 A4 C5 E5 A5 C6 E6 A6'.split())]; ch('st',a+48,48,'A3 E4 A4 C5',66); n('whi',a+60,26,'A5',58); n('cym',a+46,12,0,76)
    a=A['s24']; shuffle(a,a+108,12,58,(('hca',0),),4,1,1,0); n('gl',a+34,8,'E6',58); n('tri',a+68,8,0,56); [n('ob',a+f,4,p,54) for f,p in((118,'E4'),(126,'F4'))]; low(a+132,'A2',58)
    a=A['s25']; [n('sn',a+k*2,1.6,0,36+k*3) for k in range(12)]; shuffle(a+24,a+102,9.6,84,(('tp',0),('whi',12)),0,1,1,1,0,1); ch('tr',a+78,26,'E5 A5 C6',58); [n('tbf',a+104+k*2.6,2.6,up('A4',-2*k),84-4*k) for k in range(6)]; n('bd',a+120,6,0,104); low(a+132,'A2',62); low(a+140,'E2',60); hit(a+147,'A3 E4',84,2)
    [n('ub',a+156+f,5,p,78) for f,p in((0,'A2'),(5,'E2'),(8,'E2'),(11,'F2'),(16,'E2'))]; [(n('js',a+156+f,2,0,70)) for f in(0,5,8,11,16)]; hit(a+180,'G#2 E3',88,2); hit(a+186,'A2 A3 C#4 E4 A4',104,8)
    b.save()
def mix():
    from fcs import FC
    k=Kit('cw1',N); F=FC(k); OG='opengameart/'
    def blink(a,f0,f1,db=-6,pan=.3): [F(a+f,'knob_clicky_turn',db,(1.15,.95)[i%2],pan,cut=3,room=.3) for i,f in enumerate(range(f0,f1,5))]
    def step(f,db=-5,r=1.,p=0): F(f,'footstep_dirt',db,r,p)
    def put(a,f0,f1,db=-8,pan=0.): [F(a+f,'fudge_pop' if 0 else 'pop',db,.55+.05*(i%2),pan,cut=3) for i,f in enumerate(range(f0,f1,3))]
    a=A['s1']; k.P(a,OG+'crickets-1',-22,1.,0,cut=192,loop=True,fi=.5,fo=1.) if 0 else None; [F(a+q*15+2,'cloth_mask_removed',-13,1.1,-.4,cut=9) for q in range(8)]; F(a+32,'flap',-12,1.3,.2,cut=30,loop=1); F(a+64,'whoosh',-8,1.1,-.3,cut=10)
    a=A['s2']; F(a+2,'fly' if 'fly' in F.d else 'flap',-16,1.9,0,cut=40,loop=1); F(a+47,'glass_ding',0,1.,.2,room=.6); 
    a=A['s3']; put(a,0,84,-9,.3); F(a+84,'squeak',-4,.7,.1,cut=8); [F(a+f,'whoosh',-9,1.5,(-.2,.2)[i%2],cut=5) for i,f in enumerate((8,20,30,38,46,56,66,76))]
    a=A['s4']; F(a+12,'squish',3,.7,0,room=.4); F(a+12,'slap',-2,.8,0); F(a+30,'squeak',0,.8,-.1,cut=10); F(a+13,'drip',-8,1.,.3)
    a=A['s5']; F(a,'flap',-1,1.2,-.2,cut=50,loop=1,fi=.2); F(a,'water_moving_through',-6,1.2,0,cut=50,loop=1,fi=.2); [F(a+f,'pop',-10,1.3+.1*i,(-.4,.4)[i%2]) for i,f in enumerate((8,17,24,33,41))]
    a=A['s6']; F(a+8,'hiss',-3,.7,0,cut=34,loop=1,fi=.3,fo=.1); F(a+44,'pop',2,.7,0)
    a=A['s7']; F(a+16,'glass_ding',2,1.4,0,room=.5); F(a+19,'silverware_dropped',-7,1.4,0,cut=10)
    a=A['s8']; [F(a+f,'sipping',-7,1.2,-.2,cut=8) for f in(24,46)]; F(a+36,'sipping',-4,.8,.2,cut=12); [F(a+f,'cloth_mask_removed',-14,1.4,0,cut=5) for f in(80,87,94)]; F(a+104,'rumble',-10,.8,0,cut=46,fi=1.4,fo=.05,loop=1)
    a=A['s9']; F(a,'whoosh',4,.45,.3,cut=22,room=.6); F(a+20,'boom',5,.6,.2,room=.8); F(a+21,'whoosh',2,.5,0,cut=30); F(a+24,'flap',-3,1.1,-.5,cut=26,loop=1,fo=.3); F(a+22,'clang',-9,.7,-.5,cut=20); F(a+54,'thud',-3,1.2,-.5); blink(a,42,112,-3,.4)
    a=A['s10']; F(a+8,'boing',-8,.8,-.2,cut=14); F(a+50,'metal_latch',0,.9,.3); blink(a,0,84,-14,.6)
    a=A['s11']; blink(a,2,60,-7,.1); F(a+4,'rumble',-7,1.,.3,cut=56,fi=.3,fo=.2,loop=1); F(a+62,'creak',-1,.5,.1,cut=30,loop=1); F(a+66,'balloon',-1,.55,.1,cut=26,loop=1); F(a+94,'pop',4,.45,.1,room=.5); F(a+95,'whoosh',0,.7,.1,cut=16); F(a+94,'thud',1,.8,-.3)
    a=A['s12']; F(a+12,'water_moving_through',1,1.2,0,cut=28,loop=1); F(a+16,'hiss',4,.6,.1,cut=42,loop=1,fi=.1,fo=.6); F(a+42,'creak',-7,.8,-.2,cut=10); F(a+74,'squish',-3,1.,0,cut=8); F(a+87,'hiss',2,1.,.1,cut=20,fo=.3); F(a+88,'burst' if 'burst' in F.d else 'pop',1,.6,.1); F(a+127,'crunch',-6,1.2,-.1,cut=10)
    a=A['s13']; F(a+12,'cloth_mask_removed',-6,1.,0,cut=12); F(a+24,'balloon',-4,1.,0,cut=7); F(a+30,'slap',3,.9,0,room=.4); F(a+48,'metal_sliding',-4,.9,-.2,cut=10); F(a+58,'clang',-3,.8,.2,cut=20,room=.6)
    a=A['s14']; hs=(12,26,40,54,68,82,96); [(F(a+h,'clang',0,.85+.03*i,.1,cut=12,room=.5),F(a+h,'smash',-3,.9+.06*i,.1,cut=16),F(a+h-4,'whoosh',-6,1.1,-.1,cut=6)) for i,h in enumerate(hs)]; [F(a+h+13,kd,db,r,p) for h,kd,db,r,p in((12,'metal_hit_floor_medium',-6,1.1,0),(26,'thud',-4,1.2,.1),(40,'metal_hit_floor_medium',-9,1.6,0),(54,'pop',-5,.7,.2),(68,'silverware_dropped',-5,1.,-.1))]; [F(a+84+q*4,'glass_ding',-13,1.7,-.1,cut=4) for q in range(11)]; F(a+96,'whoosh',-7,1.4,-.3,cut=24); [F(a+118+q*6,'cloth_mask_removed',-17,1.8,-.5,cut=3) for q in range(7)]
    a=A['s15']; [F(a+f,'glass_ding',-9,1.6+.2*i,0) for i,f in enumerate((6,11,15))]; F(a+30,'flap',-3,1.1,0,cut=60,loop=1,fi=.2); [F(a+f,'laugh',-1,1.35,0,cut=22,room=.4) for f in(38,64)]; [F(a+q*7+36,'squeak',-10,1.+.1*(q%3),(-.3,.3)[q%2],cut=4) for q in range(8)]
    a=A['s16']; F(a+24,'metal_latch',2,.8,-.4); F(a+28,'hiss',-1,.6,0,cut=104,loop=1,fi=.5,fo=.1); F(a+50,'rumble',-3,1.,.2,cut=82,loop=1,fi=1.,fo=.05); [F(a+f,'velcro',-4,1.6,p,cut=4) for f,p in((74,-.3),(84,.4),(93,-.1),(101,.3),(108,-.4),(115,.2),(121,0),(127,-.3))]
    a=A['s17']; F(a,'rumble',2,.8,0,cut=92,loop=1,fi=.05,fo=.5); F(a+30,'smash',2,.55,0,room=.7); F(a+32,'boom',3,.6,0,room=.7); F(a+44,'whoosh',2,.45,.1,cut=48,loop=1,fi=.4,fo=.3); F(a+30,'scream',-6,1.1,-.2,cut=30,fo=.2)
    # in space there is no sound, except of work
    a=A['s18']; F(a,'whoosh',-14,.42,0,cut=150,loop=1,fi=1.,fo=1.)
    a=A['s19']; F(a+50,'squeak',-1,.62,0,cut=26,loop=1,fo=.05); F(a+77,'glass_ding',-4,1.6,0); 
    a=A['s20']; F(a+25,'gasp',0,1.2,.2,cut=12); blink(a,80,116,-5,.4)
    a=A['s21']; F(a,'whoosh',3,.5,0,cut=36,fo=.3); F(a+36,'rumble',-3,.9,0,cut=16,loop=1); F(a+52,'boom',5,.55,0,room=.8); F(a+53,'smash',0,.6,0,room=.6); F(a+55,'thud',0,.9,0); F(a+62,'thud',-3,1.2,-.4); F(a+84,'creak',-8,.7,.1,cut=14)
    a=A['s22']; F(a+42,'pop',-4,1.1,.3); [F(a+f,'pop',-8,1.4,.2-.1*i,cut=4) for i,f in enumerate((57,62,67,72))]; F(a+72,'whoosh',-9,1.5,0,cut=10); F(a+84,'glass_ding',2,1.2,-.3,room=.7)
    a=A['s23']; blink(a,25,46,-6,.5); F(a+46,'whoosh',4,.5,.4,cut=34,room=.6,fo=.4); F(a+46,'boom',-4,.9,.4,cut=24)
    a=A['s24']; [F(a+3+q*4,'cloth_mask_removed',-17,1.8,-.2,cut=3) for q in range(6)]; F(a+66,'glass_ding',-6,.9,0,cut=10); F(a+111,'glass_ding',1,1.,.4,room=.6); F(a+88,'sipping',-7,.9,.2,cut=10)
    a=A['s25']; blink(a,40,178,-8,.3); F(a+78,'gasp',-1,1.2,-.3,cut=12); F(a+104,'whoosh',-3,.8,-.3,cut=14); F(a+120,'thud',3,.8,-.4,room=.4); F(a+130,'cloth_mask_removed',-7,1.,0,cut=10); F(a+143,'balloon',-5,1.,0,cut=5); F(a+147,'slap',4,.95,0,room=.3)
    lv=dict(s1=-21,s2=-24,s3=-18.5,s4=-22,s5=-18,s6=-20.5,s7=-24,s8=-22,s9=-18.5,s10=-20.5,s11=-20,s12=-21.5,s13=-18.5,s14=-17,s15=-20,s16=-18,s17=-15.5,s18=-16.5,s19=-17,s20=-20,s21=-18,s22=-22,s23=-19,s24=-22.5,s25=-17); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.3)
if __name__=='__main__':
    if len(sys.argv)<2: music()
    mix()
