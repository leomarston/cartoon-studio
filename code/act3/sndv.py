"""the signature tune: one bar of dusk, sixteen beats with a whistle, and a lamp that comes in late"""
import sys
s0=open('/home/claude/show/act3/snd12.py').read(); i=s0.index('def music():'); pre=s0[:i].replace("'cw1.py'","'op2.py'").replace("Band('cw1'","Band('cwo'"); exec(pre)
def music():
    a=A['v1']; ch('sl',a,70,'A3 C4 E4',50); [n('hca',a+f,d,p,62) for f,d,p in((4,14,'E4'),(20,8,'G4'),(30,28,'A4'))]; [n('ub',a+f,10,p,62) for f,p in((0,'A2'),(28,'E2'),(56,'A2'))]; [n('wb',a+q*10+12,2,0,40) for q in range(5)]; hit(a+74,'A2 E3 A3 C4 E4',92,3); [n('gl',a+f,8,p,56) for f,p in((74,'E6'),(79,'A5'),(86,'C6'),(88,'E6'))]; [n('jht' if q<3 else 'jlt',a+97+q*2.5,3,0,74+5*q) for q in range(6)]; [n('js',a+97+q*2.5,2,0,50+6*q) for q in range(6)]
    a=A['v2']; e=A['v4']; bt=15.; shuffle(a,e+24,bt,86,(('whi',12),('tp',0)),0,1,1,1,0,1)
    k=0
    while a+k*bt/2<e+24: f=a+k*bt/2; n('jh',f,2,0,58 if k%2 else 74); (n('jr',f,4,0,60) if k%4==0 else None); k+=1
    [(ch('bs',a+q*bt*4,5,c,92),n('jc',a+q*bt*4,14,0,86)) for q,c in((0,'A2 E3 A3 C4'),(1,'F2 C3 F3 A3'),(2,'A2 E3 A3 C4'),(3,'E2 B2 E3 G#3'))]; [ch('eg',a+(q+.66)*bt,4,c,66) for q,c in enumerate(('A3 C4 E4',)*4+('F3 A3 C4',)*4+('A3 C4 E4',)*4+('E3 G#3 D4',)*4)]
    [n('gl',a+30*q+3,6,p,60) for q,p in enumerate('A5 C6 E6 D6 E6'.split())]
    # the letters
    [n('vib',e+8+q*5,9,p,78) for q,p in enumerate('A4 C5 E5 G5 A5'.split())]; [n('vib',e+36+q*5,9,p,78) for q,p in enumerate('C5 E5 G5 A5'.split())]; [n('ub',e+f,8,p,74) for f,p in((24,'A2'),(36,'C3'),(48,'D3'))]; [n('jh',e+56+q*7.5,2,0,44) for q in range(5)]; [n('ub',e+f,5,p,66) for f,p in((58,'E3'),(66,'E3'),(74,'E3'),(82,'E3'))]; hit(e+92,'A2 A3 C#4 E4 A4',112,3); [n('whi',e+f,d,p,80) for f,d,p in((97,3,'E6'),(101,3,'G6'),(105,14,'A6'))]; [n('tp',e+f,d,p,84) for f,d,p in((97,3,'E4'),(101,3,'G4'),(105,14,'A4'))]; [(n('ub',e+f,5,p,84)) for f,p in((112,'E2'),(116,'G2'),(120,'A2'))]; ch('bs',e+120,8,'A2 E3 A3 C#4 E4',104); n('jk',e+120,4,0,96); n('js',e+120,4,0,88); n('jc',e+120,18,0,86); n('gl',e+122,12,'A6',60)
    b.save()
def mix():
    from fcs import FC
    k=Kit('cwo',N); F=FC(k)
    a=A['v1']; [F(a+10+q*7.8,'footstep_dirt',-8,1.1,-.6+.07*q) for q in range(6)]; F(a+74,'metal_latch',3,.7,-.1); [F(a+f,'velcro',-8,1.8,-.4,cut=4) for f in(74,79,86)]; F(a+20,'snore',-14,.9,.1,cut=20)
    a=A['v2']; [(F(a+30*q+3,'squeak',-3,.75+.05*(q%2),(-.3,.3)[q%2],cut=12,fo=.05),F(a+30*q-3,'splash',-5,1.2,0,cut=9) if q else None) for q in range(5)]
    a=A['v3']; F(a,'whoosh',-4,1.1,0,cut=8); F(a+2,'thud',-3,1.,-.2); F(a+32,'gasp',-9,.7,.2,cut=16)
    a=A['v4']; [F(a+f,'metal_latch',-9,1.3+.05*i,-.3+.08*i,cut=4) for i,f in enumerate((8,13,18,23,28,36,41,46,51))]; [F(a+f,'velcro',-5,1.8,.1,cut=3) for f in(56,70,84)]; [F(a+63+q*3.4,'footstep_dirt',-5,1.2,-.2+.06*q) for q in range(7)]; F(a+92,'clang',0,.8,.1,cut=20); F(a+94,'velcro',-6,1.5,.1,cut=4)
    k.out([('v1',LEN['v1'],-20),('v2',LEN['v2'],-15.5),('v3',LEN['v3'],-15.5),('v4',LEN['v4'],-16)],air=.3)
if __name__=='__main__':
    if len(sys.argv)<2: music()
    mix()
