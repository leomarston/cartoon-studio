"""The Plug: a hornpipe for this side. For the other side the same tune stood on its head: every step up is a step down (mirrored about D). so it comes out in the minor, all by itself"""
import sys
src=open('/home/claude/show/worm/snd_wm.py').read(); pre=src[:src.index("T=((0,.5,'C5')")].replace('/show/worm/worm_.py','/show/plug/plug9.py'); exec(pre)
def _ei(b,s): return [(b+q*.5,.5,p) for q,p in enumerate(s.split()) if p!='-']
T=_ei(0,'C5 G4 C5 E5 G5 E5 C5 E5')+_ei(4,'F5 E5 D5 C5 B4 D5')+[(7,1,'G4')]+_ei(8,'C5 G4 C5 E5 G5 E5 C5 E5')+_ei(12,'F5 D5 B4 G4')+[(14,1,'C5'),(15,1,'C5')]
T+=[(16,1,'A5')]+_ei(17,'F5 A5')+[(18,1,'G5')]+_ei(19,'E5 G5')+_ei(20,'F5 E5 D5 E5')+[(22,1,'F5'),(23,1,'D5'),(24,1,'A5')]+_ei(25,'F5 A5')+[(26,1,'G5')]+_ei(27,'E5 C5')+_ei(28,'D5 E5 D5 B4')+[(30,1,'C5'),(31,1,'C5')]
# two beats each
C_=[('C3','G3 C4 E4')]*2+[('G2','G3 B3 D4')]*2+[('C3','G3 C4 E4')]*2+[('G2','G3 B3 F4'),('C3','G3 C4 E4')]+[('F2','F3 A3 C4'),('C3','G3 C4 E4'),('G2','G3 B3 D4'),('G2','G3 B3 F4'),('F2','F3 A3 C4'),('C3','G3 C4 E4'),('G2','G3 B3 F4'),('C3','G3 C4 E4')]
MC={'C3':('A2','E3 A3 C4'),'G2':('D3','F3 A3 D4'),'F2':('E3','G3 B3 E4')}
def mirr(p): m=NN.index(p[:-1])+12*int(p[-1]); m=2*(NN.index('D')+60)-m; return NN[m%12]+str(m//12)
def music():
    b=Band('pl',N);n,ch,seq=b.n,b.ch,b.seq
    run=lambda f,notes,st,i='xy',v=60,dv=0,d=None: seq(i,f,st,notes,v,d,dv)
    snare=lambda f0,f1,v0=30,v1=84:[n('sn',f0+q*1.5,1.4,0,v0+(v1-v0)*q/max(1,int((f1-f0)/1.5))) for q in range(int((f1-f0)/1.5))]
    roll=lambda f0,f1,p='D2',v0=30,v1=70:[n('tim',f0+q*2,2.4,p,v0+(v1-v0)*q/max(1,int((f1-f0)/2))) for q in range(int((f1-f0)/2))]
    def jig(f0,bt,l,v=56,q0=0,q1=16,mi=0,k=0,low='pzb',ac='acc',vc=40,leg=.9,dr=0,f1=None,pad=None):
        """the tune, beats q0 to q1. mi=1: the other way up"""
        f1=f1 or f0+(q1-q0)*bt+2*bt
        for p0,d,p in T:
            if q0<=p0<q1:
                F=f0+(p0-q0)*bt; P_=mirr(p) if mi else p
                if F<f1-1.2: [n(i,F,min(d*bt*leg,f1-F),up(P_,k+o_),v-4*z+(4 if (p0*2)%4==0 else 0)) for z,(i,o_) in enumerate(l)]
        for j,(c,p) in enumerate(C_):
            if mi: c,p=MC[c]
            if pad and q0<=j*2<q1 and f0+(j*2-q0)*bt<f1-3: ch(pad,f0+(j*2-q0)*bt,min(2*bt*.98,f1-f0-(j*2-q0)*bt),ups(p,k),vc-8)
            for q in range(2):
                F=f0+(j*2+q-q0)*bt
                if q0<=j*2+q<q1 and F<f1-1.5:
                    low and n(low,F,bt*.42,up(c,k+(7 if q else 0) if q==0 else k),vc+8) if q==0 or bt>5 else None
                    ac and ch(ac,F+bt*.5,bt*.36,ups(p,k),vc)
                    if dr: n('bd',F,3,0,dr); n('sn',F+bt*.5,2,0,dr*.7)
    U1=(('acc',0),('st',0)); U2=(('acc',0),('fl',12),('st',0)); O1=(('cel',0),('cl',0)); O2=(('kal',0),('cel',12),('cl',0))
    ding=lambda f,v=70,p='G5':(n('gl',f,24,p,v),n('cel',f,24,up(p,-12),v-16))
    # ------------------------------------------------------------ the end of the pier
    a=A['a1']; N1,BI,HP,PL,TH=52,82,128,204,232; jig(a+2,6.1,(('acc',0),),46,0,8,low='pzb',ac='gt',vc=36); [n('pz',a+N1+q*6,3,p,48) for q,p in enumerate(('B4','C5','B4','C5','C#5'))]; run(a+BI-2,'G4 A4 B4 C5 D5 E5 F5 G5',1.6,'xy',60,2)
    [n('st',a+BI+14+q*2,2,('G4','G#4','A4','A#4','B4','C5','C#5','D5')[min(7,q//7)],50+q*.5) for q in range(54)]; [n('cb',a+BI+14+q*8,7,up('G2',q//2),52+q) for q in range(13)]; [n('bn',a+BI+18+q*16,12,up('G3',q),50) for q in range(6)]; snare(a+HP,a+PL,22,74); run(a+PL-16,'G4 B4 D5 F5 G5 B5 D6 F6',2,'fl',58,2)
    run(a+PL+2,'C5 E5 G5 C6 E6 G6 C7',2.2,'xy',56); n('tu',a+TH,8,'C2',78); n('bd',a+TH,8,0,86); n('bn',a+TH+16,8,'G2',44); n('bn',a+TH+28,8,'C3',44); [ch('tp',a+TH+44+f,d,p,56) for f,d,p in((0,5,'G4 C5'),(8,5,'G4 C5'),(14,5,'G4 C5'),(20,26,'C5 E5 G5'))]; ch('tb',a+TH+64,24,'C3 G3 E4',48); n('cym',a+TH+64,16,0,44)
    a=A['a2']; jig(a+4,5.6,U2,54,0,16,low='pzb',ac='acc',vc=42,dr=0); n('tu',a+98,14,'C2',46); n('bn',a+112,14,'B2',40); jig(a+124,5.8,(('cl',0),),40,0,2,low=None,ac=None); n('tu',a+142,14,'B1',48); n('bn',a+156,16,'A#2',42); jig(a+180,7.4,(('cl',0),),38,0,4,low='pzb',ac=None,vc=34); ch('tr',a+192,44,'C4 F#4',28); ch('tr',a+214,40,'D#4 A4 C5',34); n('ub',a+240,24,'F#2',50); ch('sl',a+240,58,'C3 F#3 C4',34)
    a=A['a3']; ch('sl',a,226,'A2 E3 A3',30); n('gong',a+34,60,0,40); [n('hn',a+f,d,mirr(p),46) for f,d,p in((52,14,'C5'),(68,14,'G4'),(84,34,'E5'),(124,44,'G5'))]; [n('hp',a+44+q*9,14,p,34) for q,p in enumerate('A2 E3 A3 C4 E4 A4 E4 C4 A3 E3 A2 E3 B3'.split())]; n('pz',a+170,4,'E4',44); n('pz',a+178,4,'D#4',44); n('bn',a+200,16,'A2',44)
    # ------------------------------------------------------------ down
    a=A['b1']; sc='C6 B5 A5 G5 F5 E5 D5 C5 B4 A4 G4 F4 E4 D4 C4 B3 A3 G3 F3 E3 D3 C3'.split(); [(n('xy' if q%2 else 'pz',a+6+q*5,4,sc[min(21,q*21//30)],54),n('bn' if q%2==0 else 'pzb',a+6+q*5,4,up(sc[min(21,q*21//30)],-24) if q<18 else 'C2',42)) for q in range(30)]; n('tu',a+160,8,'C2',50)
    a=A['b2']; HD,OC,CR=74,112,40; [n('pz',a+2+q*8.5,4,p,46) for q,p in enumerate(('A3','E3','C4','B3'))]; ch('tr',a+38,30,'A3 D#4 A4',34); n('bcl',a+40,28,'D#3',40); run(a+HD-8,'E5 D5 C5 B4 A4 G4 F4 E4',1.6,'fl',50); [n('oca',a+f,d,p,46) for f,d,p in((86,5,'C5'),(92,5,'G4'),(98,5,'C5'),(104,8,'E5'))]
    [n('bcl',a+OC+4+q*9,7,p,44) for q,p in enumerate(('A2','C3','B2','G#2'))]; [n('pz',a+OC+28+q*8,3,p,40) for q,p in enumerate(('E5','D#5'))]; n('ob',a+OC+46,16,'C5',42); n('ob',a+OC+64,16,'B4',40); n('ob',a+OC+82,34,'G#4',42); ch('sl',a+OC+46,76,'A3 E4',28); n('bn',a+OC+100,16,'E3',40)
    a=A['b3']; 
    for q,t in enumerate((0,44,88)): run(a+t+2,ups('G4 C5 E5 G5',q*2),2.4,'xy',58); ch('pz',a+t+13,5,ups('C4 E4 G4',q*2),58); n('tu',a+t+13,5,up('C3',q*2-12),58); jig(a+t+20,5.4,(('pic',0),),46,(0,4,12)[q],(4,8,16)[q],k=q*2,low='pzb',ac='pz',vc=36)
    a+=132; jig(a+6,8.2,(('cel',0),('kal',0)),46,16,32,low='hp',ac='hp',vc=34,pad='sl')
    a=A['b4']; TW,LP,HM=70,140,196; [n('vc',a+f,d,p,50) for f,d,p in((4,26,'A3'),(32,12,'C4'),(46,28,'E4'),(78,12,'F4'),(92,12,'E4'),(106,30,'D4'),(140,40,'B3'))]; [n('hp',a+4+q*12,18,p,34) for q,p in enumerate('A2 E3 C4 E3 A2 E3 D3 A3 F4 A3 E3 B3 G#3'.split())]; [n('pz',a+f,4,p,40) for f,p in((LP+8,'E4'),(LP+18,'D#4'))]; run(a+LP+34,'A4 G4 F4 E4 D4 C4',1.6,'cl',42); n('ob',a+LP+46,8,'C5',38); n('vc',a+HM,50,'G#3',52); n('vc',a+HM+52,50,'A3',48); n('cb',a+HM,100,'E2',38); ch('sl',a+HM,102,'E3 B3',30); [n('hp',a+HM+8+q*14,18,p,30) for q,p in enumerate('E3 G#3 B3 E4 C4 A3 E3'.split())]
    # the last of it
    a=A['b5']; IN=104; t=0; q=0
    while t<IN-6: n('hp',a+t,7,'C6 B5 A5 G5 F5 E5 D5 C5'.split()[q%8] if q<16 else up('C5 B4 A4 G4 F4 E4 D4 C4'.split()[q%8],-12*((q-16)//8)),42+q*.4); q%2==0 and n('pzb',a+t,5,('C3','B2','A2','G2')[(q//2)%4],40); t+=max(2.1,6.6-.13*q); q+=1
    jig(a+4,7.6,(('pic',0),),40,0,8,low=None,ac=None); run(a+IN-4,'G4 F4 E4 D4 C4 B3 A3 G3 F3 E3 D3 C3',1.6,'bcl',52); n('tu',a+IN+18,8,'C2',54); n('bn',a+IN+44,8,'E3',42); n('bn',a+IN+56,22,'D#3',42)
    a=A['b6']; PI,PO,DR,LS,PLP,GO=36,96,150,176,280,330; [n('pz',a+f,4,p,46) for f,p in((4,'G3'),(12,'A3'),(20,'B3'))]; ch('tp',a+PI+8,18,'C4 E4 G4 C5',54); n('tu',a+PI+8,10,'C2',62); n('bd',a+PI+7,8,0,72); n('pz',a+PI+40,4,'G4',36); n('pz',a+PI+50,4,'G4',32); n('bn',a+PO-10,6,'C3',42); n('tbf',a+PO+2,12,'G3' if 0 else 'C4',50); n('tbf',a+PO+16,20,'B3',44); [n('pz',a+DR-24+q*7,4,p,40) for q,p in enumerate(('C5','D5','E5'))]; run(a+DR+2,'C6 G5 E5 C5 G4 E4 C4 G3 E3 C3 G2',3.2,'cel',44,-2)
    [n('pz',a+f,3,p,30) for f,p in((LS+34,'C4'),(LS+58,'C4'))]; ch('tr',a+LS+20,PLP-LS-22,'C4 D4',16); n('gl',a+PLP,18,'C6',56); n('pz',a+PLP,4,'C5',56); n('pz',a+PLP+22,4,'E5',46); n('pz',a+PLP+30,4,'F#5',44); run(a+GO,'G5 F5 E5 D5 C5 B4 A4 G4 F4 E4 D4 C4 B3 A3 G3',1.4,'fl',54); [n('xy',a+GO+30+q*2,2,('E4','F4')[q%2],38) for q in range(6)]; snare(a+GO+44,a+400,20,66); run(a+GO+52,'G3 A3 B3 C4 D4 E4 F4 G4',2.2,'cl',50,2)
    # ------------------------------------------------------------ all the way through
    a=A['c1']; ME,BO,CO,ST,HG=62,118,196,262,300; bt=5.1
    for r in range(7): 
        q0=(0,8,16,24,0,8,16)[r]; F=a+r*8*bt; 
        if F<a+ST-4: jig(F,bt,(('acc',0),('st',0),('pic',12)) if r%2==0 else (('acc',0),('xy',12)),60-r,q0,q0+8,k=-r,low='tu',ac='acc',vc=48,dr=46,f1=min(F+8*bt,a+ST))
    [n('st',a+ST+q*2,2,('C5','B4','A#4','A4','G#4','G4')[min(5,q//3)],48-q) for q in range(18)]; ch('sl',a+ST+20,HG-ST+34,'D4 A4 E5',34); [n('cel',a+ST+24+q*11,14,p,40) for q,p in enumerate(('D6','A5','E6','D6','G5','D6'))]; n('gl',a+HG+16,30,'D7' if 0 else 'D6',34)
    run(a+HG+14,'C5 E5 G5 C6 E6 G6',4,'hp',42); run(a+HG+40,'E5 C5 A4 E4 C4 A3',3,'hp',46); jig(a+HG+58,4.7,(('cl',0),('st',0),('cel',12)),58,0,16,mi=1,k=0,low='tu',ac='gt',vc=46,dr=46,f1=a+430)
    # ------------------------------------------------------------ the other side
    a=A['d1']; HB,PO,TU=26,58,84; n('tu',a+HB,6,'A1',70); n('bd',a+HB,6,0,80); [n('bn',a+HB+10+q*5,4,p,48) for q,p in enumerate(('A2','A#2','B2','C3'))]; run(a+PO-4,'A3 C4 E4 A4 C5 E5 A5 C6 E6 A6',2,'hp',56); n('bd',a+PO,6,0,70); ch('sl',a+PO+8,160,'A3 E4 B4',30); run(a+TU,'E6 D6 C6 B5 A5 G5 F5 E5 D5 C5 B4 A4',3.6,'cel',42); run(a+TU+2,'A3 B3 C4 D4 E4 F4 G4 A4 B4 C5 D5 E5',3.6,'vib',38); jig(a+138,9.5,(('vib',0),('cel',0)),44,0,8,mi=1,low='hp',ac='hp',vc=34,leg=1.2,f1=a+230)
    a=A['d2']; UPP,HI,BO,SEE,AN=34,92,132,196,240; ch('sl',a,90,'A2 E3 C4',32); [n('ob',a+f,d,mirr(p),44) for f,d,p in((2,8,'C5'),(11,8,'G4'),(20,12,'C5'))]; run(a+UPP-3,'A4 C5 E5 A5 C6',2.4,'hp',52); n('tim',a+UPP,8,'A2',50); ch('tr',a+UPP+18,34,'E4 A4 C5',28)
    n('acc',a+HI,7,'C5',56); n('acc',a+HI+8,14,'G5',56); n('cl',a+HI+18,7,'E5',50); n('cel',a+HI+18,7,'E5',50); n('cl',a+HI+26,14,'A4',50); n('cel',a+HI+26,14,'A4',50); run(a+BO,'G5 E5 C5 G4',4.5,'acc',48); run(a+BO+14,'A4 C5 E5 A5',4.5,'cl',48); ch('sl',a+HI,84,'A2 E3 C4 G4',30); [n('pz',a+f,4,p,44) for f,p in((BO+42,'E4'),(BO+50,'E4'))]; ch('tr',a+SEE,42,'D#4 A4 C5',38); n('bn',a+SEE+14,10,'F#3',46); n('bn',a+SEE+26,12,'D#3',46); jig(a+AN,3.5,(('pic',0),('xy',0)),62,0,8,mi=1,k=0,low='bn',ac='pz',vc=50,f1=a+268)
    a=A['d2b']; SO,WR=46,100; jig(a,3.5,(('pic',0),('xy',0)),62,8,20,mi=1,low='bn',ac='pz',vc=50,f1=a+SO-3); n('tu',a+SO+2,10,'A1',54); [n('bn',a+SO+16+q*8,5,p,46) for q,p in enumerate(('E3','F3','E3','D#3'))]; n('pz',a+SO+42,4,'A4',40); jig(a+WR-6,3.5,(('pic',0),('xy',0)),62,16,23,mi=1,low='bn',ac='pz',vc=50,f1=a+WR+17); run(a+WR+20,'C5 B4 A4 G#4 G4 F#4 F4 E4 D#4 D4',3.2,'cl',44,-2)
    a=A['d3']; GU,DN,JO,WA=22,60,150,206; ch('tr',a,20,'A3 D#4',30); n('tu',a+GU+2,14,'A1',48); n('bn',a+GU+18,14,'G#2',42); ch('tr',a+44,20,'C4 F#4 A4',34); t=0; q=0
    while t<78: n('hp',a+DN+4+t,8,up('A4 B4 C5 D5 E5 F5 G5 A5 B5 C6 D6 E6 F6 G6 A6'.split()[min(14,q//2)],-12*(q%2)),44+q*.5); t+=max(2.2,5.-.08*q); q+=1
    jig(a+DN+30,7.4,(('cl',0),('cel',12)),46,0,8,mi=1,low='pzb',ac='hp',vc=38,pad='sl',f1=a+JO-2); jig(a+JO,5.2,(('pic',12),('st',0),('cl',0)),62,0,24,mi=1,low='tu',ac='gt',vc=50,dr=46,f1=a+276); n('cym',a+JO,16,0,50)
    a=A['d4']; BO,SL,IN=34,92,132; n('acc',a+2,9,'C5',44); n('acc',a+12,18,'G5',44); n('cl',a+16,9,'E5',44); n('cl',a+26,16,'A4',44); run(a+BO,'G5 E5 C5 G4',4.5,'acc',48); run(a+BO+6,'A4 C5 E5 A5',4.5,'cl',48); ch('sl',a,96,'A2 E3 C4 G4',32); [n('hp',a+60+q*8,14,p,38) for q,p in enumerate('C4 E4 G4 A4'.split())]; q=0; t=0
    while t<44: n('hp',a+SL+t,6,'E6 D6 C6 B5 A5 G5 F5 E5 D5 C5 B4 A4 G4 F4 E4 D4 C4 B3 A3 G3'.split()[min(19,q)],50); n('st',a+SL+t,2.2,'E5 D5 C5 B4 A4 G4 F4 E4 D4 C4 B3 A3 G3 F3 E3 D3 C3 B2 A2 G2'.split()[min(16,q)],44); t+=2.3; q+=1
    n('tu',a+IN+8,8,'C2',56); [n('cel',a+IN+18+q*7,8,p,34) for q,p in enumerate(('E5','A4'))]
    # ------------------------------------------------------------ home
    a=A['e1']; UPS,LD,TO,TH,PU=22,46,72,104,214; roll(a,a+UPS,'G2',34,80); run(a+UPS-4,'C4 E4 G4 C5 E5 G5 C6 E6 G6 C7',2,'xy',62); n('cym',a+UPS,20,0,60); n('tu',a+LD,8,'C2',72); n('bd',a+LD,8,0,82); jig(a+LD+6,5.4,U2,60,0,12,low='tu',ac='acc',vc=48,dr=44,f1=a+136); n('tri',a+TH,8,0,46)
    [n('st',a+134+q*2,2,('G4','G#4','A4','A#4','B4','C5','C#5','D5','D#5')[min(8,q//4)],44+q*.8) for q in range(36)]; [n('cb',a+136+q*8,7,up('G2',q//2),48+q) for q in range(9)]; run(a+166,'G4 C5 D5 F5 G5',2.2,'xy',46); ch('tp',a+PU,8,'G4 B4 F5',62); n('tim',a+PU,8,'G2',72); snare(a+PU+10,a+250,30,80)
    # we pull. you pull
    a=A['e2']; SW=((26,112,0),(124,196,1),(206,264,0),(272,320,1),(326,364,0),(369,400,1),(404,430,0),(433,454,1)); ch('sl',a,24,'G3 C4',30); n('pz',a+8,4,'G4',44); n('pz',a+16,4,'G4',44)
    for z,(f0,f1,w) in enumerate(SW):
        bt=(f1-f0)/8.; q0=(0,0,8,8,16,16,0,0)[z]
        jig(a+f0,bt,((('acc',0),('st',0),('pic',12)) if z>1 else U1) if not w else (('cl',0),('xy',0),('cel',12)),54+z*2,q0,q0+8,mi=w,low='tu' if z>2 else 'pzb',ac='acc' if not w else 'gt',vc=42+z*2,dr=(30+z*4) if z>1 else 0,f1=a+f1+2); n('cym',a+f0,6,0,28+z*4) if z>2 else None; n('bn' if w else 'pz',a+f1+3,5,('G3','A2')[w],46) if z<3 else None
    snare(a+400,a+462,20,76)
    a=A['e3']; WH,LO,CH,HK,TH,NO=20,64,104,150,196,226; jig(a,2.5,(('acc',0),('st',0),('pic',12)),66,0,8,low='tu',ac='acc',vc=54,dr=54,f1=a+WH-1); n('pic',a+WH,3,'G6',62) if 0 else None; ch('sl',a+WH+26,34,'G3 D4',20); [n('pz',a+LO+q*10,4,p,40) for q,p in enumerate(('G3','A3','B3','C4'))]; n('cl',a+CH,10,'C4',42); n('cl',a+CH+14,10,'E4',42); n('cl',a+CH+28,14,'D4',42); [n('bn',a+HK+q*9,5,p,42) for q,p in enumerate(('G3','B3','D4','F4'))]; ch('tr',a+HK+20,24,'B3 F4',26); run(a+TH-6,'G4 C5 E5 G5 C6 E6',1.8,'cel',50); n('gl',a+TH+4,16,'G6',54); n('tri',a+TH+4,8,0,40); n('cl',a+NO,9,'G4',42); n('cl',a+NO+10,20,'C5',44)
    a=A['e4']; DN,TK,LV,W2,PL=0,92,136,206,232; [(n('pz',a+4+q*7,4,p,46),n('pzb',a+4+q*7,5,up(p,-12) if q<8 else 'C2',36)) for q,p in enumerate('C5 B4 A4 G4 F4 E4 D4 C4 B3 A3 G3 A3'.split())]; n('cel',a+TK,8,'E5',50); n('cl',a+TK,8,'E5',46); n('cel',a+TK+9,16,'A4',50); n('cl',a+TK+9,16,'A4',46); n('acc',a+TK+24,7,'C5',44); n('acc',a+TK+32,8,'G5',44)
    jig(a+LV,8.4,(('acc',0),),46,0,8,low='cb',ac='hp',vc=34,pad='sl',f1=a+W2-2); jig(a+LV,8.4,(('cel',0),),36,0,8,mi=1,low=None,ac=None,f1=a+W2-2); roll(a+PL,a+PL+13,'G2',50,90); run(a+PL+1,'G4 A4 B4 C5 D5 E5 F5 G5',1.4,'st',60,2); ch('tp',a+PL+13,30,'E4 G4 C5',66); ch('tb',a+PL+13,30,'C3 G3 E4',62); ch('st',a+PL+13,30,'G4 C5 E5 A5',58); n('tim',a+PL+13,20,'C2' if 0 else 'D2',30); n('tu',a+PL+13,24,'C2',70); n('bd',a+PL+13,10,0,84); n('cym',a+PL+13,40,0,64); n('tu',a+PL+48,8,'G2',50); n('tu',a+PL+58,12,'C2',50); ch('sl',a+PL+46,74,'C3 G3 E4 A4',34); [n('hp',a+PL+70+q*7,12,p,36) for q,p in enumerate('C4 E4 G4 A4 C5 E5 G5'.split())]
    # ------------------------------------------------------------ and now it's evening. here
    a=A['f1']; D1,PU,D2=58,118,166; jig(a+2,8.6,(('acc',0),),42,0,6.5,low='pzb',ac='gt',vc=34,f1=a+D1-1); ding(a+D1,58,'G5'); n('cl',a+D1+20,10,'C4',38); n('cl',a+D1+32,18,'E4',38); n('pz',a+PU-8,4,'G4',42); n('pz',a+PU,4,'C5',46); ding(a+PU+16,26,'E5'); ding(a+D2,58,'G5'); ch('sl',a+D2+8,58,'C3 G3 E4',30)
    a=A['f2']; jig(a+2,8.4,(('acc',0),('st',0)),50,0,16,low='pzb',ac='gt',vc=40,pad='sl',f1=a+142); jig(a+2+16*8.4,8.4,(('cel',0),('cl',0)),48,0,16,mi=1,low='pzb',ac='hp',vc=40,pad='sl',f1=a+292); n('gl',a+148,24,'D6',30); ding(a+24,44,'G5'); ding(a+40,40,'E5')
    a=A['f3']; PU,CUT,LK,DG,EN=52,96,150,206,250; jig(a+2,6.2,(('cel',0),('kal',0)),42,0,8,mi=1,low='pzb',ac=None,vc=34,f1=a+PU-2); n('pz',a+PU,4,'E5',50); run(a+PU+6,'A5 G5 F5 E5 D5 C5 B4 A4 G4 F4 E4 D4',3.2,'cel',40,-1); jig(a+CUT+1,8.,(('acc',0),),42,0,1,low=None,ac='gt',vc=32); [n('bn',a+CUT+14+q*6,5,p,38) for q,p in enumerate(('C3','B2','A#2','A2','G#2','G2'))]; n('pz',a+LK+2,4,'G4',42); n('pz',a+LK+24,4,'F#4',42); ding(a+DG,60,'G5'); jig(a+EN-30,6.,(('acc',0),('st',0),('fl',12)),54,12,14,low='pzb',ac='acc',vc=42); ch('pz',a+EN+26,5,'E4 G4 C5',60); n('tu',a+EN+26,5,'C2',60); ch('pz',a+EN+33,5,'G4 C5 E5',64); n('tu',a+EN+33,5,'C2',64); n('bd',a+EN+33,5,0,56)
    from snd2d import Cue,save_music
    import soundfile as sf,numpy as np
    CUTS=[0,A['b1'],A['b5'],A['c1'],A['d2'],A['d4'],A['e2'],A['e3'],A['f1'],N]; PCS=[]
    for q,(f0,f1) in enumerate(zip(CUTS,CUTS[1:])):
        out=E+'pl_m%d.wav'%q; PCS.append((f0,f1,out)); pid=os.fork()
        if pid==0:
            c=Cue('pl%d'%q,(f1-f0)/24.); c.ev=[(i,t-f0/24.,d,p,v) for i,t,d,p,v in b.c.ev if f0/24.-.06<=t<f1/24.-.06 or (q==0 and t<0)]; save_music(c,out,tail=3.); os._exit(0)
        assert os.waitpid(pid,0)[1]==0,'piece %d'%q
    y=None
    for f0,f1,out in PCS:
        x,sr=sf.read(out,dtype='float32',always_2d=True)
        if y is None: y=np.zeros((int((N/24.+3.)*sr)+sr,2),np.float32)
        o_=int(f0/24.*sr); m=min(len(x),len(y)-o_); y[o_:o_+m]+=x[:m]; os.remove(out)
    sf.write(E+'pl_music.wav',y[:int((N/24.+1.)*sr)],sr)
from snd_sk import out32
i0=src.index("def mix():"); i1=src.index("    # ---- the van"); HEAD=src[i0:i1].replace("Kit('wm',N)","Kit('pl',N)")
BODY='''
    import re
    WHI='/home/claude/show/sfx/first/slide_down_real.wav'
    def dng(f,db=0,pan=0.,st=0): F(f,'ding_3',2+db,.80*2**(st/12.),pan,cut=44,fo=.6); tn(f,GL,st-5,-9+db,1046.5,pan)
    def chn(f,k_=5,db=-13,pan=0.,st=2.6): F(f,'chain',db+6,1.05,pan,cut=max(7,k_*st+3),fo=.12); [P(f+q*st*g5.uniform(.8,1.2),RP+'metalClick',db-3-g5.uniform(0,4),g5.uniform(1.05,1.55),pan) for q in range(0,k_,2)]
    def gurg(f,L_=34,db=0,pan=0.,r=.7): F(f,'gulp',-5+db,r*.8,pan,cut=9); F(f+1,'water_sinking',0+db,r*1.15,pan,cut=L_,fi=.05,fo=.15); F(f+L_-5,'gulp',-7+db,r,pan,cut=9)
    def spl(f,db=0,r=1.,pan=0.): F(f,'splash',db,r,pan)
    def drain(f,L_,db=0,r=.8,pan=0.): F(f,'pouring_water_down_sink',-3+db,r,pan,cut=L_,loop=1,fi=.3,fo=.2); F(f,'water_sinking',1+db,r,pan,cut=L_,loop=1,fi=.1,fo=.15)
    def pop_(f,db=0,r=.8,pan=0.): F(f,'cork',5+db,r*.72,pan); F(f,'pop',-2+db,r*.7,pan)
    def pea(f,db=0,pan=-.2): F(f,'pea',-5+db,1.05,pan,cut=5,fo=.03); F(f+7,'pea',-3+db,1.0,pan,cut=16,fo=.08)
    peep=lambda f,db=-13,p=0.,r=1.9:F(f,'bird',db,r,p,cut=5)
    g5=random.Random(9)
    # ---- the end of the pier
    a=A['a1']; N1,BI,HP,PL,TH=52,82,128,204,232; F(a,'waves',-15,1.,0,cut=PL,loop=1,fi=.4,fo=.05,room=0); F(a+10,'caw',-18,1.,.5,cut=10); F(a+20,'sip',-9,1.,-.4,cut=9); [(F(a+N1+q*14,'drip',-6,1.2,.6),P(a+N1+q*14,RP+'metalClick',-13,1.9,.2)) for q in range(2)]; spl(a+BI,-4,1.2,.6); F(a+BI+4,'creak',-6,1.3,.1,cut=20); P(a+HP-12,RP+'cloth2',-8,1.); [F(a+BI+22+q*17,'creak',-9+q*.6,1.+.08*q,.1,cut=15) for q in range(6)]; [F(a+BI+16+q*14,'splash',-12,1.3,.6,cut=9) for q in range(8)]; [F(a+HP+q*20,'step',-9,1.2,-.1) for q in range(4)]; F(a+HP+30,'squeak',-12,.8,.1,cut=16)
    pop_(a+PL,4,.75,.5); spl(a+PL+1,3,.75,.5); F(a+PL+3,'whoosh',-6,1.1,.3,cut=20); chn(a+PL+6,8,-14,.3); F(a+PL+8,'thud',-3,1.1,-.1); F(a+TH,'thud',4,.65,.1,room=.4); F(a+TH+1,'creak',-8,.8,.1,cut=12); chn(a+TH+2,7,-10,.2); F(a+TH+10,'thud',-12,.9,.1); F(a+TH+20,'waves',-19,.9,0,cut=78,loop=1,fi=.4,fo=.2,room=0)
    a=A['a2']; F(a,'waves',-19,.95,0,cut=120,loop=1,fi=.2,fo=2.,room=0); [F(a+20+q*8.4,'squeak',-14,1.3+.2*(q%2),.2,cut=5) for q in range(8)]; gurg(a+96,34,-1,.3,.55); gurg(a+140,34,1,.3,.48); drain(a+60,236,-13,.6,.3); F(a+158,'creak',-14,.8,.5,cut=26); F(a+176,'clang',-19,.8,.5,cut=14); F(a+214,'caw',-15,1.1,-.5,cut=9); chn(a+230,3,-15,.2)
    a=A['a3']; F(a+4,'wind',-14,.8,0,cut=222,loop=1,fi=.4,fo=.6); gurg(a+18,22,-10,0,.6); [F(a+60+q*9,'slap',-15-(q%3),1.6,g5.uniform(-.5,.5),cut=3) for q in range(16)]; F(a+90,'slap',-9,.7,0,cut=8); F(a+100,'slap',-11,.7,0,cut=8); F(a+168,'squeak',-19,.7,.2,cut=5); F(a+206,'gulp',-10,.9,.2)
    # ---- down there
    a=A['b1']; F(a,'wind',-20,.9,0,cut=170,loop=1,fi=.3,fo=.3); [(F(a+6+q*5,'step',-8-(q%2)*2,1.35-.012*q,.05*(-1)**q),(q%3==0) and P(a+7+q*5,RP+'metalClick',-13,1.2,.1)) for q in range(30)]; [F(a+f,'creak',-15,1.2,0,cut=8) for f in(24,62,108,146)]; [F(a+f,'drip',-13,1.,p,room=1.) for f,p in((40,-.5),(80,.5),(118,-.3))]
    a=A['b2']; HD,OC,CR=74,112,40; [F(a+2+q*8.5,'squish',-10,1.1,0,cut=5) for q in range(4)]; [F(a+q*8.7+3,'slap',-13-(q%3)*2,1.5+.1*(q%4),g5.uniform(-.6,.6),cut=3) for q in range(26)]; [F(a+CR+q*5,'step',-15,2.,.6-.05*q,cut=3) for q in range(8)]; [P(a+f,RP+'metalLatch',-9,1.9,.3) for f in(90,114,150,186)]; F(a+HD,'whoosh',-9,1.5,.1,cut=7); chn(a+HD+3,5,-9,-.1); F(a+OC-14,'squish',-8,.7,.5,cut=12); F(a+OC-2,'squish',-10,.8,.4,cut=10); P(a+OC+12,RP+'handleSmallLeather',-9,1.2,.3); F(a+OC+27,'drip',-3,1.1,.3,room=.8); F(a+OC+74,'gasp',-15,.7,.4,cut=16)
    a=A['b3']; 
    for q,t in enumerate((0,44,88)): F(a+t,'whoosh',-9,1.4,-.2,cut=8); spl(a+t+12,-1+.0*q,1.35-.1*q,0); F(a+t+12,('clang','squish','pop')[q],(-11,-6,-10)[q],(1.3,.9,1.2)[q],0,cut=8); [F(a+t+24+z*8,'bubble',-14,1.5,0,cut=5) for z in range(2)]
    [ (P(a+132+q*7+8,IM+'impactGlass_light_00%d'%(q%5),-9,1.2+.1*q,(-.3,-.1,.1,.3)[q]),F(a+132+q*7+9,'splash',-15,1.7,(-.3,-.1,.1,.3)[q],cut=6)) for q in range(4)]; [P(a+176+q*20,IM+'impactGlass_light_00%d'%(q%5),-21,1.4+.1*(q%3),(-.3,.3)[q%2]) for q in range(5)]
    a=A['b4']; TW,LP,HM=70,140,196; F(a+8,'rumble',-13,1.1,.2,cut=26,fi=.3,fo=.5); F(a+10,'gasp',-13,.45,.2,cut=34,fi=.1,fo=.5); F(a+TW-6,'whoosh',-12,1.1,.1,cut=8); F(a+TW+7,'squish',-3,.75,.1,cut=9); [F(a+TW+10+q*26,'drip',-10,1.,.0) for q in range(8)]; F(a+TW+22,'gasp',-13,.5,.2,cut=30,fi=.1,fo=.5); F(a+LP+37,'whoosh',-13,1.5,-.2,cut=6); chn(a+LP+38,5,-10,-.2); F(a+HM+8,'gulp',-8,.8,-.2); F(a+HM+48,'gasp',-12,.42,.2,cut=44,fi=.2,fo=.6)
    a=A['b5']; IN=104; drain(a,IN,-3,.75); [F(a+q*20,'squeak',-13,1.9,.3*(-1)**q,cut=5) for q in range(5)]; F(a+IN-4,'squeak',-5,2.2,0,cut=9); gurg(a+IN-4,30,3,0,.6); F(a+IN+20,'burp',-2,.7,0,cut=14,room=.8); [F(a+IN+34+q*6,'bubble',-11,.9+.1*q,0,cut=7,room=.8) for q in range(4)]; [F(a+q*10,'step',-14,.9,-.4+.03*q) for q in range(8)]; F(a+IN+52,'drip',-9,.8,0,room=1.); F(a+IN+74,'drip',-12,.9,.1,room=1.)
    a=A['b6']; PI,PO,DR,LS,PLP,GO=36,96,150,176,280,330; F(a+PI-2,'whoosh',-10,1.,0,cut=8); F(a+PI+7,'pop',-2,.55,0); F(a+PI+7,'thud',-1,.8,0,room=.5); chn(a+PI+9,4,-12,0); F(a+PI+46,'slap',-16,1.7,.3,cut=3); F(a+PO-8,'squeak',-9,.7,0,cut=7); pop_(a+PO,0,.75); chn(a+PO+4,5,-11,-.2); P(a+DR-20,IM+'impactGeneric_light_000' if os.path.exists(IM+'impactGeneric_light_000') else IM+'impactWood_light_000',-11,1.4,-.1); [clack(a+DR+7+q*(5+q),-7-q*3.5,.0,1.3-.03*q) for q in range(5)]; F(a+LS+26,'drip',-14,.8,.2,room=1.); F(a+LS+76,'drip',-15,.9,-.2,room=1.); F(a+PLP,'drip',1,.6,0,room=1.); F(a+PLP+1,'splash',-13,1.3,0,cut=12,room=1.); F(a+GO-8,'squish',-9,1.1,.3,cut=6); F(a+GO,'boing',-9,1.2,.2,cut=10); F(a+GO+14,'whoosh',-4,.8,0,cut=22,room=.8); F(a+GO+46,'gulp',-7,.9,-.2)
    # ---- through
    a=A['c1']; ME,BO,CO,ST,HG=62,118,196,262,300; F(a,'wind',-7,1.1,0,cut=ST,loop=1,fi=.1,fo=.9); F(a+4,'scream',-7,1.,.0,cut=30); F(a+ME-10,'whoosh',-9,1.2,-.4,cut=10); F(a+ME+2,'sip',-9,1.1,-.5,cut=8); F(a+BO,'rumble',-14,1.1,.4,cut=20,fi=.1,fo=.3); clack(a+BO+6,-11,.3); F(a+CO-14,'whoosh',-8,.8,0,cut=12); F(a+CO-6,'hiss',-9,.8,0,cut=58,loop=1,fi=.2,fo=.4); F(a+CO-4,'bubble',-6,.5,-.3,cut=16); F(a+CO+22,'bubble',-7,.45,.4,cut=16); F(a+CO+34,'crunch',-14,1.6,.1,cut=4); F(a+ST+6,'whoosh',-9,.5,0,cut=30,fi=.3,fo=.7); F(a+HG+14,'whoosh',-12,.6,0,cut=30,fi=.4,fo=.6); F(a+HG+52,'gasp',-9,1.4,.1,cut=8); F(a+HG+58,'wind',-10,1.2,0,cut=72,loop=1,fi=.8,fo=.05); F(a+HG+62,'scream',-11,1.3,0,cut=22); F(a+410,'sip',-13,1.2,.5,cut=8)
    a=A['d1']; HB,PO,TU=26,58,84; F(a+6,'bubble',-9,.7,0,cut=12); clack(a+HB,0,0,.8); F(a+HB,'clang',-7,.7,0,cut=12); F(a+HB,'thud',0,.9); [F(a+HB+9+q*7,'squeak',-10,.7+.05*q,0,cut=6) for q in range(3)]; pop_(a+PO,4,.6); F(a+PO+1,'splash',-3,.6,0); [F(a+PO+4+q*6,'bubble',-7-q*.3,.7+.07*(q%4),.1*(-1)**q,cut=9) for q in range(20)]; F(a+PO,'waves',-21,.5,0,cut=170,loop=1,fi=.5,fo=.4,room=0); F(a+TU,'whoosh',-6,.45,0,cut=46,fi=.5,fo=.6)
    a=A['d2']; UPP,HI,BO,SEE,AN=34,92,132,196,240; F(a,'waves',-21,.8,0,cut=268,loop=1,fi=.3,fo=.1,room=0); [F(a+4+q*5,'bubble',-9,.9+.06*q,-.4,cut=6) for q in range(6)]; pop_(a+UPP,-6,1.1,-.4); spl(a+UPP,0,.85,-.4); spl(a+UPP+6,-4,1.1,-.6); F(a+UPP+16,'gasp',-5,1.,-.4,cut=10); F(a+UPP+22,'gasp',-9,1.6,.3,cut=7); peep(a+HI+20,-9,.4,1.5); F(a+SEE+12,'whoosh',-14,1.8,.3,cut=4); [peep(a+AN+q*5,-8,.3,1.35+.12*(q%3)) for q in range(5)]; F(a+SEE+22,'gulp',-8,.9,-.3)
    a=A['d2b']; SO,WR=46,100; [peep(a+q*5.5,-7,.1,1.35+.14*((q*2)%5)) for q in range(7)]; clack(a+SO+4,-12,0,1.6); F(a+SO+12,'splash',-13,1.8,0,cut=6); F(a+SO+34,'bubble',-9,1.6,0,cut=6); F(a+SO+44,'splash',-15,1.9,0,cut=5); [peep(a+WR-6+q*5.5,-7,.1,1.4+.14*((q*3)%5)) for q in range(4)]; F(a+WR+24,'squish',-5,1.2,0,cut=8); F(a+WR+26,'pour',-9,1.7,0,cut=26,fo=.3); [F(a+WR+42+q*5,'drip',-9,1.4,0) for q in range(3)]
    a=A['d3']; GU,DN,JO,WA=22,60,150,206; F(a,'waves',-22,.8,0,cut=90,loop=1,fi=.05,fo=1.,room=0); gurg(a+GU,30,-1,.1,.85); gurg(a+DN-2,40,2,0,.5); drain(a+DN+20,170,-8,.6); F(a+DN+60,'creak',-15,.7,.3,cut=20); [F(a+JO+q*10.5,'thud',-13,1.6,.2,cut=5) for q in range(10)]; [peep(a+JO+4+q*12,-9,.2,1.5+.2*(q%2)) for q in range(6)]; F(a+WA,'squish',-14,.6,.4,cut=10)
    a=A['d4']; BO,SL,IN=34,92,132; drain(a,IN,-7,.8); F(a+SL,'splash',-5,1.,-.3); F(a+SL+4,'whoosh',-5,.8,-.1,cut=36,fi=.3,fo=.4); F(a+SL+10,'splash',-8,1.3,-.3); gurg(a+IN-6,26,3,0,.55); F(a+IN+22,'burp',-6,.65,0,cut=12,room=.7)
    # ---- home
    a=A['e1']; UPS,LD,TO,TH,PU=22,46,72,104,214; F(a,'rumble',-2,.9,.4,cut=UPS+2,fi=.3,fo=.05); pop_(a+UPS,5,.6,.4); spl(a+UPS,5,.65,.4); F(a+UPS+2,'splash',1,.9,.3); F(a+UPS+4,'whoosh',-5,1.,.2,cut=20); F(a+LD,'thud',2,.8,.1); F(a+LD+5,'squish',-3,.9,-.3,cut=8); drain(a+UPS+10,64,-5,.9,.4); F(a+TO-4,'whoosh',-7,1.2,.2,cut=14); [spl(a+92+q*4+22,-9,1.4,(-.2,.1,.2,-.3,.3)[q]) for q in range(5)]; spl(a+TO+20,-2,1.,.4); F(a+TO+24,'pop',-7,.6,.4); F(a+128,'pour',-7,.7,0,cut=80,loop=1,fi=1.,fo=.4); F(a+128,'waves',-13,1.1,0,cut=122,loop=1,fi=1.5,fo=.1,room=0); F(a+142,'gasp',-7,1.,.1,cut=9); F(a+170,'squish',-9,1.1,-.1,cut=8); F(a+PU-2,'creak',-9,1.,.2,cut=6); pop_(a+PU,3,.7,.4); spl(a+PU,0,.8,.4); gurg(a+PU+6,30,0,.3,.6)
    a=A['e2']; SW=((26,112,0),(124,196,1),(206,264,0),(272,320,1),(326,364,0),(369,400,1),(404,430,0),(433,454,1))
    for z,(f0,f1,w) in enumerate(SW):
        r_=(.8,1.05)[w]; pop_(a+f0,-1,r_*.9); drain(a+f0+2,f1-f0-2,-4,r_*(.9+.05*z)); F(a+f1,'pop',-5,.55*(1+.3*w),0); [F(a+f0+10+q*14,'splash',-14,1.6,(-.2,.2)[w],cut=5) for q in range(max(1,int((f1-f0)/16)))]; F(a+f0+(f1-f0)*.7,'slap',-13,.8,.3,cut=6) if z<4 else None
    a=A['e3']; WH,LO,CH,HK,TH,NO=20,64,104,150,196,226; drain(a,WH,-3,1.1); 
    pea(a+WH)
    F(a+WH+30,'drip',-11,1.,.4); F(a+WH+44,'drip',-13,1.2,-.4); chn(a+LO+4,6,-9,0); F(a+CH-6,'squish',-14,1.2,-.2,cut=5); chn(a+CH,8,-9,0); chn(a+CH+26,4,-12,0); [P(a+HK+4+q*8,RP+'metalClick',-6,1.5+.1*(q%2),-.1) for q in range(5)]; P(a+TH-8,RP+'metalLatch',-4,1.2,-.1); F(a+TH+2,'pop',-9,1.7,-.2)
    a=A['e4']; DN,TK,LV,W2,PL=0,92,136,206,232; drain(a,TK+10,-9,.8); [P(a+4+q*3.4,RP+'metalClick',-12,1.5-.012*q,0) for q in range(26)]; F(a+TK-2,'clang',-8,1.4,.1,cut=9); P(a+TK+2,RP+'metalLatch',-5,1.3,.1); drain(a+LV,W2-LV,-9,.8); pea(a+W2,-1); [F(a+PL+q*4,'creak',-9,1.1+.1*q,0,cut=6) for q in range(3)]; chn(a+PL,6,-9,0,2); F(a+PL+13,'thud',5,.6,0,room=.5); F(a+PL+13,'pop',2,.5,-.1); F(a+PL+14,'pop',1,.62,.1); F(a+PL+16,'waves',-20,.8,0,cut=100,loop=1,fi=.3,fo=.4,room=0); F(a+PL+46,'whoosh',-16,1.6,.2,cut=5)
    # ---- evening
    a=A['f1']; D1,PU,D2=58,118,166; F(a,'waves',-19,.85,0,cut=232,loop=1,fi=.5,fo=.2,room=0); F(a+26,'sip',-10,1.,-.2,cut=10); dng(a+D1,-1,.3); F(a+82,'sip',-12,1.2,-.4,cut=8); chn(a+PU,4,-10,.3); dng(a+PU+16,-17,.0,-3); dng(a+D2,-1,.3)
    a=A['f2']; F(a,'waves',-20,.85,0,cut=300,loop=1,fi=.2,fo=.6,room=0); dng(a+24,-8,-.3); dng(a+40,-9,.3,-3); F(a+76,'whoosh',-15,.4,0,cut=140,fi=2.,fo=2.); F(a+40,'caw',-21,1.,.5,cut=10)
    a=A['f3']; PU,CUT,LK,DG,EN=52,96,150,206,250; F(a+8,'splash',-13,1.4,-.2,cut=8); F(a+26,'squeak',-12,2.,-.3,cut=6); pop_(a+PU,-1,.9,-.1); drain(a+PU+6,CUT-PU-6,-4,.95,-.1); F(a+CUT,'waves',-20,.85,0,cut=170,loop=1,fi=.1,fo=.3,room=0); gurg(a+CUT+7,42,3,.1,1.05); F(a+CUT+36,'sipping_through_empty_straw',-2,1.1,.1,cut=24); F(a+LK+16,'drip',-3,1.2,.2); F(a+LK+27,'drip',-6,1.3,.2); dng(a+DG,0,.4)
    G=dict(a1=-19,a2=-21,a3=-22,b1=-20.5,b2=-20.5,b3=-20,b4=-22,b5=-20,b6=-20.5,c1=-17.5,d1=-19,d2=-20.5,d2b=-19.5,d3=-19,d4=-19.5,e1=-17,e2=-18,e3=-20,e4=-19.5,f1=-22,f2=-20.5,f3=-20.5)
    k.fx*=1.2; k.room*=1.2; out32(k,[(x,D[x],G[x]) for x in ORD])
'''
exec(HEAD+BODY)
if __name__=='__main__':
    if 'mix' not in sys.argv: music()
    mix()
