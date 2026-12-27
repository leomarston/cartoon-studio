"""OVERDUE 1. two tunes. hers is a swing for people who work at night: clarinet, vibraphone, a walking bass, E minor. his is a ride in the same key, on low brass and hooves. when he has lost his head it is a cello on its own; when he has a new one it turns out that the tune was in major all along"""
import sys
s0=open('/home/claude/show/act3/snd13.py').read(); i=s0.index('\ndef music():'); pre=s0[:i+1].replace("'cw2.py'","'od1.py'").replace("Band('cw2'","Band('od1'"); exec(pre.replace("replace(\"'cw1.py'\",\"'cw2.py'\")","replace(\"'cw1.py'\",\"'od1.py'\")"))
s2=open('/home/claude/show/act3/snd15.py').read(); exec(s2[s2.index('\ndef nerves('):s2.index('\ndef gallop(')+1])
GT=((0,.6,'B4'),(.66,.3,'D5'),(1,.9,'E5'),(2,.6,'G5'),(2.66,.3,'E5'),(3,.9,'D5'),(4,.6,'B4'),(4.66,.3,'A4'),(5,1.8,'B4'),(7,.6,'D5'),(7.66,.3,'B4'),(8,.6,'A4'),(8.66,.3,'B4'),(9,.9,'D5'),(10,.6,'E5'),(10.66,.3,'D5'),(11,.9,'B4'),(12,.6,'G4'),(12.66,.3,'A4'),(13,.9,'B4'),(14,1.8,'E4'))
GB='E2 G2 A2 B2 E2 D3 B2 A2 A2 C3 D3 E3 C3 B2 E2 B2'.split(); GC=('G3 B3 D4','G3 B3 D4','A3 C4 E4','G3 B3 E4')
def night(f0,f1,bt=11.,v=70,l=(('cl',0,4),),k0=0,full=0,bass=1,mel=1):
    """her tune"""
    k=0
    while f0+k*bt<f1-2:
        f=f0+k*bt; q=(k+k0)%16
        if bass: n('ub',f,bt*.9,GB[q],v+6)
        if q%2: ch('vib',f,bt*.4,GC[q//4],v-18); n('js',f,2,0,v-22 if not full else v-6)
        n('jh',f,2,0,v-22); n('jh',f+bt*.66,2,0,v-32)
        if full and q%2==0: n('jk',f,3,0,v-2)
        for t,d,p in GT if mel else ():
            if int(t)==q and f+(t-q)*bt<f1-1: [n(i,f+(t-q)*bt,d*bt,up(p,o),v+w) for i,o,w in l]
        k+=1
HT=((0,1,'E4'),(1,.33,'E4'),(1.33,.33,'F#4'),(1.66,.33,'G4'),(2,1,'B4'),(3,.66,'A#4'),(3.66,.33,'B4'),(4,1,'C5'),(5,.33,'B4'),(5.33,.33,'A4'),(5.66,.33,'G4'),(6,1.6,'F#4'),(7.66,.33,'B3'),(8,1,'E4'),(9,.33,'E4'),(9.33,.33,'F#4'),(9.66,.33,'G4'),(10,1,'B4'),(11,.66,'D5'),(11.66,.33,'B4'),(12,1,'A4'),(13,.33,'G4'),(13.33,.33,'F#4'),(13.66,.33,'D#4'),(14,1.6,'E4'),(15.66,.33,'B3'))
MJ={'G4':'G#4','A#4':'A4','C5':'C#5','D5':'D#5' if 0 else 'C#5','A4':'A4'}
HB='E2 E2 G2 E2 A2 A2 B2 B2 E2 E2 G2 G2 A2 A2 B2 E2'.split(); HBM='E2 B2 E2 B2 A2 E2 B2 F#2 E2 B2 E2 B2 A2 A2 B2 E2'.split(); HC=('E3 G3 B3','E3 G3 B3','A3 C4 E4','F#3 A3 D#4','E3 G3 B3','E3 G3 B3','A3 C4 E4','F#3 A3 D#4'); HCM=('E3 G#3 B3','E3 G#3 B3','A3 C#4 E4','F#3 A3 D#4','E3 G#3 B3','E3 G#3 B3','A3 C#4 E4','F#3 A3 D#4')
def ride(f0,f1,bt=12.,v=88,l=(('hn',0,0),('tb',-12,-4)),k0=0,mel=1,maj=0,dr=1,str_=1,st=.94):
    """his. three to a beat, like hooves"""
    k=0
    while f0+k*bt/3<f1-1:
        f=f0+k*bt/3; q=k%3; B_=(k//3+k0)%16; b0=(HBM if maj else HB)[B_]; c=(HCM if maj else HC)[B_//2]
        if q==0: n('cb' if not maj else 'tu',f,bt*.5,b0,v-4); n('tim' if dr else 'pzb',f,3,b0,v-18); 
        if dr: n('jk',f,2,0,v-8) if q==0 else None; n('sn',f,1.6,0,(v-30,v-26,v-16)[q])
        if str_: n('st',f,bt*.28,c.split()[(0,1,2)[q]] if 0 else up(c.split()[q],12),v-16)
        if q and maj: ch('pz',f,2,c,v-22)
        k+=1
    for t,d,p in HT if mel else ():
        f=f0+(t-k0)*bt
        if t>=k0 and f<f1-1: p=MJ.get(p,p) if maj else p; [n(i,f,min(d*bt*st,f1-f),up(p,o),v+w) for i,o,w in l]
def sting(f,ps='E2 B2 E3 G3 A#3 E4',v=112,d=10): hit(f,ps,v,d)
def music():
    a=A['v1']; T0=a; night(a+2,A['v3']+34,11.4,70,(('cl',0,4),('whi',12,-10)),0,1)
    a=A['v3']; [n('cl',a+f,d,p,64) for f,d,p in((40,5,'D#5'),(47,8,'D5'))]; n('gong' if 0 else 'tbf',a+36,8,'E2',74); [n('cel',a+f,10,p,46) for f,p in((58,'E5'),(66,'B5'),(74,'A#5'))]; [n('ub',a+f,9,p,58) for f,p in((86,'E2'),(98,'D#2'),(110,'D2'),(122,'C#2'))]
    a=A['v4']; [n('ub',a+f,9,p,56) for f,p in((2,'C2'),(14,'B2'))]; [n('fl',a+16+k*2,2,up('E5',k),50+3*k) for k in range(7)]; [n('fl',a+33+k*1.5,1.5,p,60) for k,p in enumerate('B5 A5 G5 F#5 E5 D5 B4'.split())]; [n('pz',a+f,3,p,56) for f,p in((58,'E4'),(65,'F4'),(72,'F#4'),(78,'G4'),(83,'G#4'),(87,'A4'),(90,'A#4'))]; ch('tr',a+80,14,'A#4 D#5',60); hit(a+94,'E2 B2 E3 G3',92,3); [n('cl',a+f,d,p,62) for f,d,p in((110,5,'B4'),(116,5,'A#4'),(122,9,'A4'))]; n('gl',a+128,5,'E6',56)
    a=A['v5']; ch('st',a+4,40,'E3 B3',40); [n('cel',a+f,12,p,56) for f,p in((12,'E5'),(20,'G5'),(28,'B5'),(36,'A#5'))]; ch('tr',a+44,40,'E4 A#4 D#5',62); [n('hn',a+48+k*12,10,p,58+6*k) for k,p in enumerate(('E3','G3','B3'))]; [n('tim',a+60+k*2,2,'E2',40+3*k) for k in range(12)]
    a=A['v6']; [n('gong',a+f,14,0,74) for f in(2,16)]; [n('bell' if 0 else 'cel',a+f,12,p,70) for f in(2,16) for p in('E3','E4','B3')]; ch('tr',a+4,30,'E4 A#4 D#5 G5',74); [n('st',a+6+k*1.4,1.4,up('E4',k),58+2*k) for k in range(20)]; hit(a+34,'E1 E2 B2 E3 G3 B3 E4',127,12); n('gong',a+34,40,0,96); ride(a+36,A['v7']+70,12.,96,(('hn',0,4),('tb',-12,0),('tp',0,-8)),0)
    a=A['v7']; hit(a+70,'E2 B2 E3 G3 B3',112,14)
    a=A['v8']; [n(i,a+t*9,d*9,up(p,o),v) for t,d,p in((0,1.4,'E4'),(1.5,.4,'F#4'),(2,1.6,'G4'),(4,1.8,'B4'),(6,1.,'A4')) for i,o,v in(('hn',0,70),('vc',-12,66))]; [n('hp',a+16+k*1.6,6,p,58) for k,p in enumerate('E4 G4 B4 E5 G5 B5'.split())]; hit(a+66,'E2 B2',70,2); n('tbf',a+68,8,'E3',72); n('wb',a+78,2,1,56); [n('pz',a+f,3,p,62) for f,p in((84,'E4'),(91,'F4'),(99,'E4'),(106,'D#4'),(114,'D4'),(121,'C#4'))]; [n('st',a+110+k*1.3,1.3,up('B4',k),60+2*k) for k in range(12)]; hit(a+126,'E2 A#2 E3 G3 C#4 E4',114,10); ch('tr',a+128,34,'G4 A#4 C#5 E5',72)
    a=A['v9']; V9=lambda f0,f1,l,ka=0: ride(a+f0,a+f1,12.,72,l,ka,1,0,0,0,.6)
    V9(0,28,(('bn',0,4),('tu',-12,0)),0); [n('tu',a+28+k*2.2,2.2,up('E3',-2*k),66+3*k) for k in range(8)]; n('js',a+45,3,0,70)
    V9(50,96,(('fl',12,2),('vib',12,0)),0); [n('hp',a+58+k*1.2,3,up('E4',(0,2,4,6,8,10,12,14,12,10,8,6,4,2)[k%14]),48+k*.7) for k in range(30)]
    V9(98,144,(('sax',0,2),),4); [n('gl',a+f,5,'B6',66) for f in(112,130)]
    V9(150,190,(('tbf',0,4),),8); [n('gl',a+f,4,p,54) for f,p in((160,'E6'),(166,'G6'),(172,'D6'),(178,'E6'))]; [n('ob',a+f,d,p,58) for f,d,p in((192,5,'E4'),(200,12,'D#4'))]; hit(a+48,'E2 B2',64,1.6); hit(a+96,'E2 B2',64,1.6); hit(a+148,'E2 B2',64,1.6)
    a=A['v10']; [n('pz',a+f,3,p,56) for f,p in((14,'E4'),(18,'D#4'),(24,'E4'),(28,'F4'))]; ch('tr',a+34,18,'E4 A#4',56); hit(a+49,'E2 A#2 E3 A#3',102,3); [n('st',a+52+k*1.2,1.2,up('E4',2*k),68) for k in range(12)]
    a=A['v11']; hit(a+1,'E2 B2 E3 G#3 B3 E4',96,3); ride(a+4,a+82,12.,76,(('tp',0,-2),('bn',-12,2)),0,1,1,1,0,.7)
    a=A['v12']; hit(a+0,'E2 A#2 D#3 A#3 D#4',114,8); [n('st',a+8+k*1.4,1.4,'E5' if k%2 else 'D#5',70) for k in range(15)]; hit(a+30,'E2 B2 E3',92,2); [n('tim',a+34+k*2,2,'E2',50+4*k) for k in range(8)]; night(a+50,a+104,9.6,86,(('tp',0,0),('cl',12,-4)),0,1)
    a=A['v13']; [ (n('scr',a-6,12,0,66),)]; ride(a,A['v16']+30,12.,96,(('hn',0,2),('tb',-12,-2)),0)
    night_l=(('tp',0,4),('cl',12,0)); [n(i,a+72+t*12,d*11,up(p,o),94) for t,d,p in GT if t<6 for i,o in(('tp',0),('cl',12))]
    a=A['v14']; [n('scr',a+14,16,0,84)]; [n('st',a+34+k*1.2,1.2,up('E4',k),80) for k in range(20)]; hit(a+58,'E2 B2 E3 G3 B3 E4',116,4); n('vsl' if 0 else 'cym',a+58,12,0,80)
    a=A['v15']; [n('tb' if k%2 else 'tbf',a+22+k*4.4,4.4,up('E3',k),70+3*k) for k in range(8)]; hit(a+58,'E2 B2 E3 G#3 B3 E4',114,3); [n('pz',a+f,2,p,70) for f,p in((74,'E5'),(81,'F5'),(89,'E5'),(96,'D#5'))]; ch('tr',a+94,18,'E5 A#5',74)
    a=A['v16']; [n('st',a+k*1.2,1.2,up('E4',k),76+k) for k in range(24)]; hit(a+30,'E2 A#2 E3 A#3 D#4',118,5); [n('tb',a+34+k*4,4,up('E4',-2*k),78-3*k) for k in range(7)]; n('gong',a+30,20,0,70); [n('vc',a+f,d,p,54) for f,d,p in((68,10,'G3'),(80,12,'F#3'))]
    a=A['v17']; [n('xy',a+k*2,2,up('E6',-k),58) for k in range(17)]; hit(a+34,'E2 B2 E3',94,2); hit(a+52,'B2',64,1.4); [n('cel',a+54+k*4,5,p,54) for k,p in enumerate('E5 A#5 D#5 A5 D5 G#5 C#5 G5'.split())]; n('wb',a+86,2,1,48); [n('ob',a+f,d,p,60) for f,d,p in((94,5,'E4'),(100,12,'B4'))]
    a=A['v18']; ch('sl',a+2,108,'E3 G3 B3',36); [n('cel',a+f,12,p,52) for f,p in((6,'E5'),(18,'G5'),(30,'B5'),(40,'A5'),(52,'G5'),(64,'F#5'),(78,'E4'),(92,'D#5'),(102,'E5'))]
    a=A['v19']; [n('vc',a+4+t*15,d*14.5,up(p,-12),66) for t,d,p in HT if t<8]; [n('hp',a+4+k*15,14,p,42) for k,p in enumerate('E3 G3 B3 G3 A3 C4 B3 F#3 E3'.split())]; ch('sl',a+4,142,'E3 G3 B3',36); [n('cl',a+f,d,p,56) for f,d,p in((92,8,'B4'),(101,14,'E5'))]; [n('gl',a+f,8,p,62) for f,p in((121,'B5'),(125,'E6'))]
    a=A['v20']; [n('pz',a+k*3.7,3,p,58) for k,p in enumerate(('E4 G4 B4 G4 A4 C5 B4 G4 A4 C5 D5 B4 G4 A4 B4 E4 '*2).split()[:23])]; [n('cl',a+t*7.4,d*7,p,66) for t,d,p in GT if t<11.6]; [n('ub',a+k*7.4,6,GB[k],62) for k in range(12)]; [n('gl',a+88+k*2,5,p,56) for k,p in enumerate('E5 G#5 B5 E6'.split())]
    a=A['v21']; ch('sl',a,24,'E3 B3',36); n('cel',a+8,10,'B4',46); hit(a+26,'E3 B3',62,1.5); n('gl',a+27,8,'E6',64); [n('pz',a+f,3,p,56) for f,p in((36,'E4'),(43,'F#4'),(50,'G#4'),(56,'A4'))]; ch('sl',a+60,26,'F#3 A3 D#4',46); [n('hp',a+66+k*1.7,8,p,60) for k,p in enumerate('B3 D#4 F#4 A4 B4 D#5 F#5 A5 B5 D#6 F#6'.split())]; hit(a+86,'E2 B2 E3 G#3 B3 E4 G#4',122,6); n('cym',a+86,20,0,92); ride(a+86,a+206,12.,92,(('tp',0,4),('hn',0,0),('fl',12,0),('vn',12,-4)),0,1,1)
    a=A['v22']; ride(a,a+18,12.,64,(('ob',0,2),),10,1,1,0,0); [n('sn',a+8+k*1.4,1.2,0,40+4*k) for k in range(11)]; hit(a+24,'E2 B2 E3 G#3 B3',118,5); [n('hn',a+f,d,p,66) for f,d,p in((36,8,'B3'),(45,12,'E4'))]; ch('sl',a+48,90,'E3 G#3 B3',48); [n('hp',a+66+j*10+k*1.4,8,p,60) for j,c in enumerate(('E4 G#4 B4 E5 G#5','F#4 A4 C#5 F#5 A5','G#4 B4 E5 G#5 B5','A4 C#5 E5 A5 C#6')) for k,p in enumerate(c.split())]; [n('fl',a+108+k*2.4,2.6,p,58) for k,p in enumerate('E6 C#6 B5 G#5 A5 F#5 E5 C#5'.split())]; n('gl',a+128,12,'E6',68); hit(a+136,'E2 B2',80,2)
    a=A['v23']; [n('hn',a+t*10,d*9.6,MJ.get(p,p),62) for t,d,p in HT if t<6]; ch('sl',a,62,'E3 G#3 B3',46); n('gl',a+35,6,'B6',66); [n('hp',a+k*5,8,p,54) for k,p in enumerate('E3 B3 E4 G#4 B4 E4 G#4 B4 A3 E4 A4 C#5'.split())]; hit(a+66,'E2 B2 E3',88,2)
    a=A['v24']; night(a+4,a+56,11.4,64,(('cl',0,4),),0,0); hit(a+58,'E2 B2',76,2); [n('pz',a+f,3,p,58) for f,p in((72,'E4'),(80,'D#4'),(88,'D4'))]; [n('st',a+90+k*1.6,1.6,up('E4',k//2),56+k) for k in range(36)]; [hit(a+f,p,84+2*i,1.6) for i,(f,p) in enumerate(((100,'E2 B2'),(108,'F2 C3'),(116,'F#2 C#3'),(123,'G2 D3'),(130,'G#2 D#3'),(136,'A2 E3'),(142,'A#2 F3')))]; [n('tu',a+f,d,p,62) for f,d,p in((158,6,'E2'),(166,6,'F2'),(174,6,'E2'))]; [n('pz',a+f,2,p,58) for f,p in((178,'E5'),(188,'E5'),(197,'E5'))]; night(a+200,a+252,9.4,90,(('tp',0,2),('cl',12,0),('sax',0,-4)),0,1); hit(a+254,'E2 B2 E3 G3 B3 D4 F#4',104,14)
    b.save()
import glob
def mix():
    from fcs import FC
    k=Kit('od1',N); F=FC(k); W=lambda a,f,db=-4,r=1.,p=0,c=None,**q:F(a+f,'whoosh',db,r,p,cut=c,**q)
    for nm,pt in dict(coco='bonk_coconut_*',skid='skid_tyre_*',page='paper_*',twang='twang_cable_*',click='switch_click_*',rattle='wheels_rattle_*',swish='swish_*',crashw='crash_wood_*',gong9='gong_*',ding9='ding_*',plop='plop_*',cork='cork_*',rub='rubber_stretch_*',spark='spark_*',thump='thud_*',screech='screech_*',rope='snap_rope_*',zipp='zip_*').items(): F.d[nm]=sorted(glob.glob('/home/claude/show/sfx/'+pt+'.wav'))
    def hoof(f,db=-6,p=0,r=1.): F(f,'coco',db,.82*r,p,room=.45); F(f,'step',db-4,.7*r,p)
    def hooves(f0,f1,db=-6,p=0,off=0.):
        """the three beats that one hears, once every twelve pictures"""
        c=0
        while f0+c*12<f1:
            for d in(0.,2.6,6.): f=f0+off+c*12+d; f<f1 and hoof(f,db+(2 if d==6. else 0),p,1.+.06*(d>0))
            c+=1
    def neigh(f,db=-3,r=1.,p=0,c=None): F(f,'neigh',db+1,.92+.10*(r-1),p,cut=c and max(c,30),room=.4)
    roll=lambda f0,f1,db=-10,r=1.,p=0:F(f0,'rattle',db,r,p,cut=f1-f0,loop=1,fi=.1,fo=.1)
    meo=lambda f,db=-2,r=1.,p=0,c=None:F(f,'meow',db,r,p,cut=c)
    book=lambda f,db=-2,r=1.,p=0:(F(f,'thump',db,r,p),F(f,'page',db-7,1.,p,cut=8))
    a=A['v1']; roll(a,a+112,-13,.9); [ (W(a,t0-3,-9,1.4,s*.3,9),F(a+t0+9,'thump',-9,1.5,s*.4)) for t0,s in((16,-1),(34,1),(52,-1),(68,1))]; W(a,94,-3,.9,0,16)
    a=A['v2']; roll(a,a+150,-12,1.); W(a,15,-8,1.4,.2,8); F(a+27,'thump',-7,1.4,.3); F(a+50,'swish',-10,1.2,-.1); [F(a+54+q*9.5,'swish',-15,1.3,-.1,cut=6) for q in range(6)]; W(a,108,-7,1.4,.2,8); F(a+118,'thump',-6,1.4,.4)
    a=A['v3']; F(a+12,'creak',-7,1.2,-.3,cut=9); F(a+20,'clang',-10,.8,-.3,cut=6); book(a+36,2,.75,-.1); F(a+37,'boom',-6,1.1,0,cut=16); meo(a+38,-3,1.25,.3,13); F(a+53,'step',-8,1.3,.3); roll(a+66,a+94,-12,1.1,.3); F(a+90,'rattle',-9,.7,0,cut=8)
    a=A['v4']; W(a,18,-10,1.6,-.2,13,fi=.4); F(a+32,'whoosh',-3,1.2,-.1,cut=22); F(a+33,'hiss',-9,.9,.1,cut=20,fo=.3); [F(a+f,'gasp',-7,1.5+.05*j,.3,cut=7) for j,f in enumerate((62,71,80,88))]; F(a+94,'sneeze',3,1.4,.2); W(a,95,-3,1.1,-.1,14); F(a+107,'step',-9,1.3,.3); [F(a+f,'squeak',-9,1.4,-.2,cut=5) for f in(116,121,126)]
    a=A['v5']; F(a+1,'page',-1,.8,0); F(a+10,'thump',-5,1.1,-.2); F(a+2,'creak',-6,.8,0,cut=12); F(a+44,'rumble',-7,.9,0,cut=40,fi=.6); F(a+50,'hiss',-13,1.3,.1,cut=34,fi=.6)
    a=A['v6']; [F(a+f,'gong9',-5,1.25,.1) for f in(2,16)]; F(a+2,'rumble',-4,1.,0,cut=34,fi=.2); [F(a+4+q*4,'thump',-12,1.4+.1*(q%2),-.1) for q in range(7)]; F(a+34,'thunder',2,1.,0,cut=60,room=.5); F(a+34,'boom',1,.8,0); F(a+34,'crashw',-6,.8,0); neigh(a+38,1,1.,.1,26); [F(a+f,'page',-6,1.+.1*j,(-1)**j*.3) for j,f in enumerate((35,39,44,50,56,64))]; W(a,42,1,.7,.2,20); F(a+36,'scream',-5,1.5,-.2,cut=12); meo(a+38,-6,1.2,.3,14); hoof(a+66,0,.4,.8); [hoof(a+68+q*4,-6-1.5*q,.4) for q in range(6)]; [F(a+f,'page',-13,1.2,.2*(-1)**f) for f in(86,95,104)]
    a=A['v7']; neigh(a+2,3,1.,0,24); F(a+4,'thunder',-1,.9,0,cut=70,room=.5); [W(a,8+q*11,-9,.8,.2,10) for q in range(5)]; F(a+16,'flap',-6,.9,-.2,cut=50,loop=1,fi=.1,fo=.2); hoof(a+70,3,0,.7); hoof(a+72,2,.1,.75); F(a+70,'boom',-3,1.,0,cut=24)
    a=A['v8']; F(a,'hiss',-15,1.1,0,cut=66,loop=1,fi=.1,fo=.2); W(a,16,-7,1.,-.1,14); W(a,44,-9,1.1,0,12); W(a,57,-8,1.2,0,8); F(a+70,'plop',-1,.8,0); F(a+71,'thump',-6,1.2,0); F(a+72,'hiss',-6,1.6,0,cut=8); [F(a+f,'slap',-13,1.5,0,cut=3) for f in(84,91.5,99,106.5,114,121)]; F(a+82,'creak',-9,1.2,.3,cut=10); F(a+126,'pop',1,.7,0); F(a+127,'hiss',-3,.9,0,cut=30,fo=.5); W(a,127,-4,1.3,.1,16); neigh(a+130,-2,1.3,.3,16)
    a=A['v9']; F(a+3,'knock',-3,.7,0); F(a+4,'thump',-3,.9,0); F(a+24,'creak',-4,.7,0,cut=20); F(a+41,'thump',1,.7,0); F(a+42,'crunch',-5,.7,0,cut=9); F(a+50,'cork',-4,1.,0); [F(a+56+q*5,'swish',-12+.6*q,1.+.06*q,0,cut=6) for q in range(8)]; F(a+99,'clang',-8,1.6,0,cut=6); [F(a+f,'click',-1,1.,.1) for f in(112,122,130)]; F(a+151,'cork',-3,.8,0); F(a+152,'bubble',-4,1.,0,cut=16); [F(a+f,'bubble',-9,1.4,0,cut=8) for f in(166,178,192)]; F(a+198,'ding9',-7,1.4,-.1,cut=12); F(a+198,'pop',-6,1.4,0)
    a=A['v10']; [F(a+f,'squeak',-13,1.7,0,cut=3) for f in(14,24)]; F(a+34,'cloth_mask_removed',-6,.9,0,cut=9); F(a+49,'squish',-4,1.2,0,cut=8); meo(a+49,2,1.25,0,20); W(a,53,-4,1.1,0,14)
    a=A['v11']; F(a+2,'cork',0,.7,0); F(a+3,'thump',-4,1.1,0); meo(a+10,0,.95,0,20); F(a+28,'ding9',-7,1.5,0,cut=12); [F(a+36+q*8.7,'step',-6,.9,0) for q in range(6)]; meo(a+44,-1,1.1,0,22); meo(a+70,-5,.85,0,14)
    a=A['v12']; F(a,'scream',1,1.45,0,cut=20); F(a+30,'slap',-8,1.1,0,cut=4); F(a+46,'zipp',-5,1.1,.1); F(a+54,'click',-6,.9,-.2); [F(a+60+q*6,'swish',-7+.4*q,.9+.03*q,.35*(-1)**q,cut=7) for q in range(8)]
    a=A['v13']; hooves(a,a+150,-4,.25); roll(a,a+150,-9,1.15,-.35); [meo(a+f,-3,r,.3,18) for f,r in((8,1.2),(46,1.05),(92,1.3),(128,1.1))]; W(a,0,-8,.7,0,150,loop=1,fi=.1,fo=.05); F(a+70,'step',-3,1.2,-.4); F(a+79,'thump',-5,1.3,-.4); [F(a+84+q*6,'swish',-10,1.,-.4,cut=6) for q in range(11)]; [F(a+f,'thump',-10,1.3,p) for f,p in((22,.1),(38,-.1),(57,.2),(76,0),(98,.1),(117,-.2),(134,.1))]; neigh(a+100,-6,1.2,.4,16)
    a=A['v14']; hooves(a,a+84,-4,.3); roll(a,a+84,-11,1.15,-.3); [F(a+q*6,'swish',-7,1.,-.3,cut=6) for q in range(3)]; F(a+16,'zipp',0,1.,0); W(a,16,-2,1.3,.1,14); F(a+31,'rope',0,1.1,0); F(a+32,'clang',-6,1.4,0,cut=7); F(a+33,'twang',-5,1.,0); W(a,34,-2,.8,0,24); F(a+58,'thump',0,.9,.2); F(a+58,'boing',-7,.9,.2,cut=9); F(a+60,'zipp',-7,1.3,.1); neigh(a+60,-5,1.3,.3,14)
    a=A['v15']; hooves(a,a+112,-5,.2); W(a,0,-10,.7,0,112,loop=1,fi=.05,fo=.05); F(a+14,'squish',-6,1.3,-.1,cut=6); [F(a+20+q*7,'rub',-3+.5*q,.9+.1*q,-.1,cut=9) for q in range(5)]; meo(a+26,1,.8,-.2,26); F(a+58,'pop',4,.6,0); F(a+58,'cork',2,.6,0); F(a+59,'boing',-2,1.1,-.1,cut=13); [F(a+f,'slap',-14,1.5,.1,cut=3) for f in(76,83.5,91,98.5)]; neigh(a+94,0,1.2,.3,18); meo(a+72,-9,1.3,-.2,9)
    a=A['v16']; hooves(a,a+30,-3,0); W(a,4,-4,.8,0,26,fi=.5); F(a+30,'skid',2,.85,.1,cut=26,fo=.3); F(a+30,'screech',-2,.8,-.1,cut=24,fo=.3); neigh(a+28,2,1.05,.1,24); F(a+40,'scream',0,1.45,-.1,cut=20); meo(a+41,-1,1.2,.2,18); W(a,44,-2,1.,-.2,16); F(a+52,'thump',-3,.8,0); [F(a+66+q*15,'snort',-6,1.,.1,cut=14) for q in range(2)]
    a=A['v17']; roll(a,a+52,-8,1.,-.2); F(a+20,'scream',-5,1.45,0,cut=12,fi=.1); F(a+34,'thump',1,.8,0); F(a+34,'crashw',-6,1.2,0,cut=12); F(a+42,'thump',-5,1.3,0); meo(a+43,-5,1.3,0,10); F(a+52,'knock',-1,.8,.1); [F(a+58+q*7,'bird',-13,1.2,.2*(-1)**q,cut=6) for q in range(5)]
    a=A['v18']; F(a+4,'page',-8,1.,0); F(a+36,'page',-7,1.1,0,cut=8); [F(a+f,'squeak',-13,1.6,0,cut=3) for f in(46,52,61)]; F(a+77,'page',-8,1.1,0,cut=8); [F(a+f,'squeak',-13,1.1,0,cut=3) for f in(88,100)]; meo(a+94,-10,1.2,0,12)
    a=A['v19']; F(a+22,'gasp',-6,.55,.05,cut=26); F(a+36,'wind',-12,.8,0,cut=30,fi=.4,fo=.5); roll(a+50,a+74,-13,1.1,-.4); F(a+73,'step',-11,1.2,-.3); hoof(a+44,-13,.4); F(a+60,'snort',-12,.9,.3,cut=14); F(a+121,'ding9',-6,1.6,-.3)
    a=A['v20']; [F(a+q*5.2,'pencil' if 0 else 'cloth_mask_removed',-11,1.7+.12*(q%3),-.1,cut=5) for q in range(16)]; [F(a+f,'knock',-14,1.8,0,cut=3) for f in(14,28,42,56,70)]; F(a+85,'page',-4,1.,0); meo(a+98,-9,1.,.3,10)
    a=A['v21']; W(a,15,-8,1.2,-.1,8); F(a+26,'cork',0,1.,0); F(a+26,'knock',-3,1.1,0); [F(a+f,'page',-11,1.3,0,cut=5) for f in(42,48,54)]; W(a,60,-10,1.1,-.3,8); F(a+66,'ding9',-10,1.7,-.3,cut=10); F(a+86,'click',2,.8,0); F(a+87,'ding9',-6,1.,0); neigh(a+88,-1,1.2,.4,20); F(a+88,'laugh',-6,1.5,-.4,cut=24); [hoof(a+88+q*4,-8,.4) for q in range(6)]; W(a,108,-9,1.,0,12); W(a,143,-9,1.2,0,8); F(a+152,'plop',-5,.8,0); [F(a+f,'slap',-12,1.2,0,cut=3) for f in(157,164.5)]; F(a+184,'ding9',-7,1.5,0,cut=12)
    a=A['v22']; F(a+4,'cloth_mask_removed',-9,.9,.1,cut=9); W(a,19,-3,1.3,-.1,6); F(a+24,'thump',4,.8,0); F(a+24,'boom',-1,1.2,0,cut=20); F(a+24,'click',2,.7,0); F(a+62,'page',-2,.9,.1); [(F(a+t,'page',0,.8+.08*q,.1),F(a+t+7,'slap',-8,1.1,.1,cut=4)) for q,t in enumerate((68,78,88,97))]; W(a,106,-7,1.4,.1,20); [F(a+108+q*5,'flap',-12,1.6,.2,cut=5) for q in range(4)]; F(a+128,'ding9',-6,1.2,.2); book(a+137,1,.9,.3); F(a+144,'step',-12,1.4,.3)
    a=A['v23']; F(a+34,'squeak',-9,1.8,0,cut=4); neigh(a+44,-14,1.6,.2,14); F(a+58,'page',-1,.8,0); F(a+66,'thump',3,.7,0); F(a+66,'boom',-6,1.2,0,cut=14)
    a=A['v24']; F(a+22,'page',-9,.8,-.3,cut=12); book(a+34,-9,1.1,-.4)
    for i,t in enumerate((58,100,108,116,123,130,136,142)): F(a+t-12,'clang',-11,.8+.05*i,-.3,cut=5); book(a+t,2-(i>0)*1.5,.8+.07*(i%4),-.2+.1*(i%3)); F(a+t,'boom',-9,1.2,0,cut=12)
    meo(a+101,-8,1.2,.3,10); F(a+158,'squish',-3,.8,-.2,cut=16); F(a+164,'creak',-7,.7,-.2,cut=12); F(a+168,'squish',-5,1.,0,cut=12); [F(a+f,'squish',-7,1.5,.3,cut=5) for f in(178,187.5,197)]; [F(a+208+q*6,'swish',-8,1.,-.2,cut=6) for q in range(5)]; F(a+236,'gasp',-7,.6,.2,cut=16)
    lv=dict(v1=-19.5,v2=-19.5,v3=-19.5,v4=-19.5,v5=-20,v6=-15.5,v7=-15.5,v8=-19,v9=-19,v10=-19,v11=-18,v12=-17,v13=-15.5,v14=-15.5,v15=-15.5,v16=-15.5,v17=-18.5,v18=-22,v19=-21.5,v20=-20.5,v21=-17.5,v22=-18,v23=-19.5,v24=-17.5); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.3)
if __name__=='__main__':
    if len(sys.argv)<2: music()
    mix()
