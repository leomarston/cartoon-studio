"""Five O'Clock Shadow: a round for two. he is a clarinet, his shadow a bass clarinet, one bar behind. on the way home it is the other way about"""
import sys
src=open('/home/claude/show/worm/snd_wm.py').read(); pre=src[:src.index("T=((0,.5,'C5')")].replace('/show/worm/worm_.py','/show/five/five_.py'); exec(pre)
def _s(b,s):
    o=[]
    for q in s.split(): p,d=q.split('/'); d=float(d); p!='r' and o.append((b,d,p)); b+=d
    return o
# every bar goes home, away, home, so every bar goes with every other
T=_s(0,'A4/.5 B4/.5 C5/1 B4/.5 G#4/.5 A4/1  C5/.5 D5/.5 E5/1 D5/.5 B4/.5 C5/1  E5/.5 F5/.5 E5/.5 C5/.5 B4/.5 D5/.5 C5/1  A4/.5 E4/.5 A4/.5 C5/.5 G#4/.5 B4/.5 A4/1')
T+=_s(16,'A5/1 E5/.5 C5/.5 E5/.5 D5/.5 C5/.5 A4/.5  C5/1.5 A4/.5 G#4/1 A4/1  E5/.5 E5/.5 A5/1 G#5/.5 E5/.5 E5/1  A4/.5 C5/.5 E5/.5 C5/.5 B4/.5 G#4/.5 A4/1')
MAJ={'C':'C#','F':'F#','G':'G#'}
def mj(p): return MAJ.get(p[:-1],p[:-1])+p[-1]
SW=_s(0,'E4/3 C#5/2 B4/1 A4/3 F#4/2 G#4/1  A4/2 B4/1 C#5/2 E5/1 D5/3 B4/3  C#5/2 A4/1 F#5/2 E5/1 E5/3 C#5/2 B4/1 A4/3 G#4/3 A4/6')   # for a swan
SWC=['A2 E3 A3 C#4','A2 E3 A3 C#4','F#2 C#3 F#3 A3','F#2 C#3 F#3 A3','D3 A3 D4 F#4','A2 E3 C#4 E4','B2 F#3 B3 D4','E2 B2 E3 G#3','A2 E3 A3 C#4','D3 A3 D4 F#4','A2 E3 A3 C#4','E2 B2 E3 G#3','D3 A3 D4 F#4','E2 B2 E3 G#3','A2 E3 A3 C#4','A2 E3 A3 C#4']
def music():
    b=Band('fs',N);n,ch,seq=b.n,b.ch,b.seq
    run=lambda f,notes,st,i='xy',v=60,dv=0,d=None: seq(i,f,st,notes,v,d,dv)
    snare=lambda f0,f1,v0=30,v1=84,st=1.5:[n('sn',f0+q*st,1.4,0,v0+(v1-v0)*q/max(1,int((f1-f0)/st))) for q in range(int((f1-f0)/st))]
    roll=lambda f0,f1,p='A2',v0=30,v1=70:[n('tim',f0+q*2,2.4,p,v0+(v1-v0)*q/max(1,int((f1-f0)/2))) for q in range(int((f1-f0)/2))]
    ding=lambda f,v=70,p='E5':(n('gl',f,24,p,v),n('cel',f,24,up(p,-12),v-16))
    def tune(F0,bt,l,v,q0,q1,k=0,maj=0,f1=9e9,f0=-1,leg=.9,sw=0.):
        for p0,d,p in T:
            if q0<=p0<q1:
                F=F0+(p0-q0+(sw if abs(p0%1-.5)<.01 else 0))*bt; p=mj(p) if maj else p
                if f0<=F<f1-1.2: [n(i,F,min(d*bt*leg,f1-F),up(p,k+o_),v-3*z+(4 if (p0*2)%4==0 else 0)) for z,(i,o_) in enumerate(l)]
    def can(F0,bt,a,b_,q0=0,q1=16,v=54,lag=4,k=0,maj=0,low='pzb',ac='gt',vc=36,dr=0,f1=9e9,pad=None,leg=.9,sw=0.,va=None,b1=None):
        """a goes first, b_ comes a bar later. F0: where beat q0 falls"""
        a and tune(F0,bt,a,v,q0,q1,k,maj,f1,leg=leg,sw=sw); b_ and tune(F0+lag*bt,bt,b_,(va or v),q0,q1,k,maj,min(f1,b1 or 9e9),leg=leg,sw=sw)
        nb=int(min((f1-F0)/bt,q1-q0+(lag if b_ else 0))); m_=mj if maj else (lambda p:p); H=(('A2','A3 C4 E4'),('E2','A3 C4 E4'),('E2','G#3 B3 D4'),('A2','A3 C4 E4'))
        for q in range(nb):
            F=F0+q*bt; c,p=H[q%4]; c=up(m_(c),k); p=ups(' '.join(m_(x) for x in p.split()),k)
            if low: n(low,F,bt*.45,c,vc+10)
            if ac and F+bt*.5<f1-1: ch(ac,F+bt*.5,bt*.36,p,vc)
            if dr: n('bd',F,3,0,dr) if q%2==0 else n('sn',F,2,0,dr*.8); n('sn',F+bt*.5,2,0,dr*.45)
            if pad and q%4==0: ch(pad,F,min(1.95*bt,f1-F),ups(' '.join(m_(x) for x in 'A3 C4 E4'.split()),k),vc-6); F+2*bt<f1-3 and ch(pad,F+2*bt,min(.95*bt,f1-F-2*bt),ups('G#3 B3 E4' if not maj else 'G#3 B3 E4',k),vc-6); F+3*bt<f1-3 and ch(pad,F+3*bt,min(.95*bt,f1-F-3*bt),ups(' '.join(m_(x) for x in 'A3 C4 E4'.split()),k),vc-6)
    CL=(('cl',0),); BC=(('bcl',-12),); BC2=(('bcl',-12),('bn',-12)); PZ=(('pz',0),)
    # ------------------------------------------------------------ work
    a=A['a1']; n('pz',a+7,4,'E4',44); n('pz',a+13,4,'G#4',44); can(a+19,6,CL,BC,0,20,56,f1=A['a1b']-1,vc=36); [n('bd',a+19+24*q,4,0,40) for q in range(5)]
    a=A['a1b']; can(a+2,6.5,(('cl',0),('tu',-24)),None,0,16,54,low='pzb',ac='gt',vc=34,f1=A['a1c']-1); tune(a+2+26,6.5,BC,56,0,16,f1=a+62); [n('bcl',a+66+q*10,6,p,40) for q,p in enumerate(('C3','B2'))]; tune(a+98,4.,BC,58,4,12,f1=a+128); tune(a+128+3,6.5,BC,56,16,24,f1=A['a1c']-1)
    a=A['a1c']; can(a-4.8,5.5,CL,BC,0,12,54,f1=a+60,vc=34); [n('wb',a+17.2+22*q,3,0,60) for q in range(2)]; ch('st',a+61,4,'A3 C4 D#4 F#4 A5',66); n('xy',a+61,4,'A6',60); n('bd',a+61,8,0,60); [n('pic',a+66+q*3.6,3,('A5','G#5')[q%2],52-q*1.2) for q in range(14)]; [n('bcl',a+72+q*7.2,5,('A2','G#2')[q%2],52-q) for q in range(7)]
    tune(a+128,6.5,CL,52,12,16,f1=a+156); [n('bcl',a+134+q*3,2.6,('E3','F3')[q%2],36) for q in range(8)]; n('pz',a+160,4,'A3',44)
    # ------------------------------------------------------------ five
    a=A['a2']; SIT,LK,UP_,OUT,FT_,BK,SIT2,SEE,SN1,LK2,SN2=22,60,112,160,176,268,318,372,392,424,436; [n('tub',a+2+q*17,34,'A4',40) for q in range(5)]; n('bcl',a+SIT+6,16,'A2',46); n('cl',a+SIT-8,14,'E4',44); ch('acc',a+SIT+4,22,'A3 C4 E4',30)
    n('cl',a+LK+4,8,'D5',44); n('cl',a+LK+14,8,'C5',44); n('cl',a+LK+24,22,'G#4',44); n('hn',a+LK+34,12,'D4',30); [n('pz',a+UP_+8+q*7.5,4,p,46) for q,p in enumerate(('A3','C4','E4','A4','G#4','E4','C4','A3'))]
    n('bcl',a+UP_+4,8,'E3',50); n('bcl',a+UP_+16,12,'A2',52)                    # up. no: down
    can(a+FT_+4,7,BC,None,0,13,56,low='pzb',ac='gt',vc=34,sw=.16,f1=a+BK-2); [n('wb',a+FT_+7.5+q*7,2,1,28) for q in range(12)]; n('vib',a+FT_+4,40,'A4',30); 
    [n('pz',a+BK+4+q*7.5,4,p,44) for q,p in enumerate(('A3','C4','E4','C4','A3'))]; tune(a+SIT2+8,8,CL,46,0,8,f1=a+SEE-2); n('bcl',a+SIT2+30,20,'E3',30); ch('tr',a+SEE-2,SN1-SEE,'G#3 B3 F4',30); n('cl',a+SEE+4,10,'B4',36)
    for f in(SN1,SN2): ch('pz',a+f,3,'A3 E4 A4',60); n('xy',a+f,3,'A5',54); n('bcl',a+f,3,'A2',60)
    n('bcl',a+LK2-28,18,'C3',40); n('bcl',a+LK2-8,8,'E3',40); [n('cl',a+SN2+34+q*7,6,p,42) for q,p in enumerate(('C5','B4','A4'))]; n('pz',a+SN2+58,4,'A3',42)
    a=A['a2b']; UPR,CS,CUP_,HT_,LG1,LG2,GO=8,40,86,112,146,176,196; [(n('bcl',a+UPR+q*8,4,p,48),n('pz',a+UPR+q*8+4,3,up(p,12),36)) for q,p in enumerate('A2 C3 E3 D#3 E3 C3 A2 G#2 A2 B2 C3 D3 D#3 E3 F3 E3'.split())]; run(a+CS-4,'E4 A4 C5 E5',2,'hp',42); run(a+CUP_-4,'C5 E5 A5',2,'cel',42); run(a+HT_-2,'A4 C5 E5 A5',2,'hp',42)
    for q,f in enumerate((LG1,LG2)): [n('tb',a+f-22+z*3.4,3.6,up('A2',z+3*q),40+z*3) for z in range(6)]; n('xy',a+f,3,('E6','A6')[q],56); n('pz',a+f,3,('E4','A4')[q],58); n('bd',a+f,5,0,46+20*q)
    can(a+GO,8,BC,None,0,8,60,low='pzb',ac='gt',vc=38,f1=a+257,sw=.1)
    a=A['a3']; UP_,RUN,AIR,TURN,ST,TIE,GO=26,40,60,110,150,206,238; tune(a-2,8,BC,46,8,14,f1=a+40); n('cl',a+12,6,'E5',48); n('cl',a+19,6,'G#5',48); run(a+RUN-6,'A3 B3 C4 D4 E4 F4 G#4 A4',2.4,'st',50); [n('cl',a+RUN+14+q*2.2,2.2,up('A4',q*2),50-q) for q in range(9)]
    W='A4 B4 C#5 D#5 F5 G5 A5 B5 C#6 D#6 F6 G6'.split(); [n('hp',a+AIR+q*4.4,14,p,42) for q,p in enumerate(W)]; ch('sl',a+AIR+6,86,'A4 C#5 F5',30); [n('cel',a+TURN+q*6.5,14,W[(q*5+3)%12],34) for q in range(7)]; n('ob',a+ST-26,6,'E4',40); n('ob',a+ST-18,12,'D4',40)
    [n('pz',a+ST+4+q*6,4,p,46) for q,p in enumerate('A3 C4 E4 A4 E4 C4 E4 A4'.split())]; ding(a+TIE-14,44,'A5'); run(a+TIE,'E4 A4 C5 E5 A5',2.2,'xy',50); snare(a+GO+12,a+300,16,60,2.); n('hn',a+GO+6,24,'E4',44); n('hn',a+GO+32,26,'G#4',48)
    # ------------------------------------------------------------ after it
    a=A['b1']; E9=A['b1b']+4; can(a,6.5,BC2,(('cl',0),('ob',0)),0,32,60,low='tu',ac='acc',vc=42,dr=40,f1=a+6.5*32); can(a+6.5*32,6.5,(('bcl',-12),('tb',-12)),(('cl',12),('st',0),('ob',0)),0,28,62,k=2,low='tu',ac='acc',vc=46,dr=48,pad='sl',f1=E9); n('cym',a,20,0,44); n('cym',a+208,20,0,48); [run(a+f,'E5 F#5 G#5 A5 B5 C#6 D6 E6',1.5,'xy',50) for f in(134,150)]
    a=A['b1b']; HID,STP,LK,US,ON,SC,FZ,ON2,TP1,ST2,PT,RN=40,96,122,146,176,196,214,236,244,316,342,372; run(a+20,'E4 D4 C4 B3 A3 G#3',2.6,'bcl',56); n('xy',a+HID-2,3,'A5',50); ch('pz',a+HID-2,3,'A3 E4 A4',54); ch('tr',a+HID+4,46,'E4 G#4 B4',24)
    tune(a+58,9.4,CL,44,0,7,f1=a+LK-2); n('pz',a+LK,4,'D#4',48); ch('tr',a+LK,40,'A3 C4 D#4',30); [n('bn',a+US-14+q*10,6,p,40) for q,p in enumerate(('C3','B2','A#2'))]; [n('cl',a+LK+32+q*3,2.6,('E4','F4')[q%2],38) for q in range(7)]; [n('pz',a+ON+q*8,4,p,42) for q,p in enumerate(('A3','C4','E4'))]
    run(a+SC,'E5 F5 E5 F5 E5 F5 E5',2.6,'xy',42); ch('pz',a+FZ-1,3,'A3 D#4 A4',60); n('xy',a+FZ-1,3,'A6',54); ch('tr',a+FZ+2,20,'D#4 A4',28); [(n('pz',a+TP1+q*6,3,p,50),n('bcl',a+TP1+q*6+3,2.6,up(p,-12),44)) for q,p in enumerate('A4 G#4 A4 C5 B4 A4 G#4 E4 F4 G#4'.split())]; n('xy',a+ST2-14,3,'A5',52); ch('pz',a+ST2-14,3,'A3 E4 A4',52)
    tune(a+ST2-4,9,CL,40,4,7,f1=a+PT-2); ding(a+PT,54,'A5'); ch('st',a+PT+3,8,'A3 D#4 F#4 C5',56); [n('bcl',a+PT+13+q*5,4,p,54) for q,p in enumerate(('E3','A3','C4'))]; can(a+RN,6.5,BC2,None,0,8,60,low='tu',ac='acc',vc=42,dr=40,f1=A['b2']-2)
    # ------------------------------------------------------------ lost property
    a=A['b2']; BEL,INN,TRN,ARR,FEEL,HK,PTD,LOOK,AHA=12,20,40,92,100,128,172,200,232
    S9=_s(0,'E5/2 D5/1 C5/2 B4/1 A4/1 B4/1 C5/1 B4/3 D5/2 C5/1 B4/2 A4/1 G#4/1 A4/1 B4/1 A4/3'); S9C=['A2|C4 E4','A2|C4 E4','D3|A3 D4','E2|G#3 D4','E2|G#3 D4','E2|G#3 D4','E2|G#3 B3','A2|C4 E4']
    def walz(F0,bt,l,v,f1,k=0,vc=30,ac='vib',low='pzb',nr=1):
        for r in range(nr):
            for p0,d,p in S9:
                F=F0+(p0+24*r)*bt; F<f1-2 and [n(i,F,min(d*bt*.92,f1-F),up(p,o_+k),v-3*z) for z,(i,o_) in enumerate(l)]
            for j,c in enumerate(S9C): F=F0+(24*r+3*j)*bt; c0,p=c.split('|'); F<f1-2 and n(low,F,bt*.8,up(c0,k),vc+8); [F+z*bt<f1-2 and ch(ac,F+z*bt,bt*.5,ups(p,k),vc) for z in(1,2)]
    walz(a+16,6.4,(('cel',0),('fl',0)),44,a+HK-3,vc=28); n('bs',a+HK,7,'A#3',58); n('pz',a+HK,3,'E5',46); [n('bn',a+HK+16+q*9,6,p,42) for q,p in enumerate(('E3','F3','E3'))]; n('cl',a+PTD,12,'E4',42); n('cl',a+PTD+13,20,'D#4',42); n('hp',a+LOOK+4,16,'B3',36); n('hp',a+LOOK+12,16,'F4',36); ding(a+AHA,52,'E6'); walz(a+AHA+10,6.4,(('cel',0),('fl',0)),44,A['b2b']+2,vc=30)
    a=A['b2b']; STP=246; [(n('mar',a+2+q*7.15,4,('A3','E3','G#3','E3')[q%4],42),n('clv',a+2+q*7.15+3.6,2,0,26)) for q in range(int(STP/7.15))]
    MO=dict(child=('gl',12,'E5 C5 E5 C5 A4'),umbrella=('bn',-12,'A4 B4 C5 A4'),ballerina=('cel',0,'E5 G#5 A5 E6'),giraffe=('ob',0,'A4 E5 A5 G#5'),gorilla=('tu',-24,'A4 A4 C5 A4'),conductor=('st',0,'A5 A5 A5 F5'),lady=('acc',0,'E5 D5 C5 B4 A4'),lion=('tb',-12,'E4 F4 A4 A4'),flag=('pic',0,'A5 A5 C#6 E6'))
    for q,k_ in enumerate(('child','umbrella','ballerina','giraffe','gorilla','conductor','lady','lion','flag')):
        i_,o_,p=MO[k_]; F=a+max(2,6+(2640-300*(9-q))/10.5-10); [n(i_,F+z*3.6,(3.3 if z<len(p.split())-1 else 9),up(x,o_),54) for z,x in enumerate(p.split())]
    run(a+STP-28,'A4 B4 C5 D5 E5 F5 G#5',3.6,'cl',50); n('bd',a+STP,5,0,50); ch('tr',a+STP-26,24,'E4 A4 C5',36); ch('st',a+STP+1,18,'A3 C#4 E4 A4 C#5',56); [n('tp',a+STP+1+f,d_,p,56) for f,d_,p in((0,4,'A4'),(5,4,'A4'),(10,12,'C#5'))]; [n('bn',a+STP+26+q*7,6,p,46) for q,p in enumerate(('E3','D#3','D3','C#3'))]
    # ------------------------------------------------------------ trying on
    a=A['b3']; ON=16; 
    def on(j): return a+88*j+ON
    [(j and run(a+88*j+1,'E6 C6 A5 E5 C5',1.4,'hp',44),n('bd',on(j),6,0,64),n('pz',on(j),3,'A3',54)) for j in range(5)]
    f=on(0); walz(f,5.7,(('cel',0),('st',0)),50,f+70,k=5,vc=36,ac='hp',low='pzb')
    f=on(1); [(n('tim',f+q*5,4,('A2','E2')[q%2],66),n('bng',f+q*5+2.5,2.4,q%4,50)) for q in range(14)]; [n('tu',f+q*10,8,('A2','A2','C3','D3')[q%4],62) for q in range(7)]; [n('tb',f+40+q*5,4.5,p,58) for q,p in enumerate(('A3','C4','D#4','A3','C4','E4'))]
    f=on(2); snare(f,f+70,40,52,3.5); [n('bd',f+q*14,5,0,56) for q in range(5)]; tune(f,7,(('pic',12),('tp',0)),56,0,10,maj=1,f1=f+71,k=0); [n('tu',f+q*7,4,('A2','E2')[q%2],52) for q in range(10)]
    f=on(3); [ (ch('st',f+t_,d_,p,72),n('tim',f+t_,5,q_,70),ch('hn',f+t_,d_,'A3 E4',52)) for t_,d_,p,q_ in((0,5,'A3 E4 A4 C5','A2'),(6,5,'A3 E4 A4 C5','A2'),(12,14,'F3 C4 F4 A4 C5','F2'),(30,5,'E3 B3 E4 G#4','E2'),(36,5,'E3 B3 E4 G#4','E2'),(42,12,'A3 E4 A4 C5 E5','A2'))]; [n('st',f+56+q*1.7,1.7,up('A4',(0,2,3,5,7,8,11,12)[q]),66) for q in range(8)]; n('cym',f+12,18,0,56)
    f=on(4); walz(f,4.6,(('acc',0),),52,f+62,vc=38,ac='acc',low='pzb',k=0); [n('xy',f+15+q*30+z*2.2,2,('A5','C6','E6','C6')[z%4],48) for q in range(2) for z in range(6)]; run(f+62,'E5 D5 C5 B4 A4 G#4 F4 E4 D4 C4',1.6,'cl',46)
    a=A['b3b']; ON,LK,UP_,RO,EN,US,SP=30,48,74,86,122,150,176; [n('ob',a+4+q*9,7,p,40) for q,p in enumerate(('E4','F4','E4'))]; run(a+18,'E6 C6 A5 E5 C5 A4',1.8,'hp',46); n('bd',a+ON,8,0,72); n('tu',a+ON,14,'A1' if 0 else 'A2',62); n('ob',a+LK+18,6,'A4',40); n('ob',a+LK+25,8,'G#4',40); ch('tr',a+UP_-6,16,'A3 D#4 F4',40); roll(a+UP_-2,a+RO,'E2',24,70)
    ch('hn',a+RO,34,'A2 E3 A3 D#4',70); ch('tb',a+RO,34,'A2 D#3 F3',70); n('cym',a+RO,30,0,62); roll(a+RO,a+EN,'A2',66,40); ch('tr',a+RO,34,'A3 D#4 F#4 A4',60); n('pz',a+US,4,'E4',46); n('pz',a+US+9,4,'A3',44); n('tri',a+SP+24,14,0,34)
    # ------------------------------------------------------------ on loan
    a=A['b4']; PER=16; K9='E5 C5 E5 C5 F5 D5 E5 C5 D5 B4 D5 B4 C5 A4 A4 A4'.split(); 
    for q in range(18):
        F=a+1+q*PER
        if F>A['c1']-12: break
        v=48 if q<10 else 36; p=K9[q%8*2]; p2=K9[q%8*2+1]; n('gl',F,8,up(p,12),v); n('gl',F+10.6,6,up(p2,12),v-6); n('pz',F,5,'A3' if q%2==0 else 'E3',44); n('gt',F+5.3,4,'E4',30); n('gt',F+10.6,4,'C4' if q%2==0 else 'D4',30)
        if q<9: n('cl',F,9,p,42); n('cl',F+10.6,5,p2,40)
    ch('tr',a+166,22,'A4 C5 D#5',34); n('cl',a+166,10,'A4',46); n('cl',a+176,22,'D#5',46); [n('bcl',a+190+f,d_,p,50) for f,d_,p in((0,5,'A3'),(6,5,'B3'),(12,14,'C4'))]; run(a+224,'E4 G#4 B4 E5',2.4,'pz',50); ch('st',a+262,10,'E4 G#4 B4 D5 E5',54); snare(a+264,a+299,20,64,2.)
    # ------------------------------------------------------------ tonight
    a=A['c1']; LA,IN_,CEN,HT_,MR,HOP,SW9,FLP=18,24,66,74,104,120,176,238; n('cym',a+LA,14,0,36); can(a+IN_+2,7,BC,None,0,7,60,low='pzb',ac='gt',vc=38,f1=a+HT_); n('tri',a+HT_+4,12,0,44); run(a+HT_+18,'E4 G#4 B4 D5 E5 G#5',2,'st',54); ch('st',a+HT_+31,6,'A3 C#4 E4 A4',58); run(a+MR,'A3 C#4 E4 A4 C#5 E5 A5',1.8,'hp',52)
    for q in range(3): F=a+HOP+q*18; n('pz',F,3,('A3','B3','C#4')[q],58); run(F,('E4 A4 C#5 E5','F#4 B4 D5 F#5','G#4 C#5 E5 G#5')[q],2.2,'xy',50); n('bn',F+14,4,('E3','F#3','G#3')[q],52); n('bcl',F+16,3,('A2','B2','C#3')[q],46)
    [n('xy',a+HOP+52+q*1.6,1.5,('A5','G#5')[q%2],36) for q in range(3)]; run(a+SW9-2,'E3 A3 C#4 E4 A4 C#5 E5 A5',2,'hp',50)
    def swan(F0,bt,b0,b1,v=54,f1=9e9,l=(('vc',-12),),pad='sl'):
        for p0,d,p in SW:
            if b0<=p0/3.<b1: F=F0+(p0-b0*3)*bt; F<f1-2 and [n(i,F,min(d*bt,f1-F),up(p,o_),v-4*z) for z,(i,o_) in enumerate(l)]
        for j,c in enumerate(SWC):
            if b0<=j<b1: F=F0+(j-b0)*3*bt; [F+z*bt*.5<f1-2 and n('hp',F+z*bt*.5,bt*2,c.split()[(0,1,2,3,2,1)[z]],32) for z in range(6)]; F<f1-6 and ch(pad,F,min(3*bt,f1-F),' '.join(c.split()[1:]),26)
    swan(a+SW9+10,6.2,0,20,60,f1=A['c1c']+4,l=(('vc',-12),('bcl',-12)))
    a=A['c1b']; A1,A2,A3,CL9,CT=44,72,104,146,166; n('cl',a+A1+4,10,'E5',34); n('cl',a+A3,26,'A5',38); n('cl',a+A3+27,14,'C#6',36); n('pz',a+CT,4,'E4',50); n('pz',a+CT+8,4,'E4',44)
    a=A['c1c']; ST,BIG,DN,UPP,CALM=30,96,118,142,176; run(a,'D3 F3 A3 D4 F4 A4 D5',1.8,'hp',50); [n('cb',a+10+q*12,11,('D2','D2','F2','E2')[q%4],52+q) for q in range(15)]; [n('hn',a+14+f,d_,p,56) for f,d_,p in((0,22,'D3'),(24,11,'F3'),(36,22,'A3'),(60,12,'G#3'),(72,24,'A3'),(98,10,'D4'),(108,8,'C#4'),(118,20,'D4'))]; [n('tb',a+38+f,d_,p,54) for f,d_,p in((0,22,'D3'),(36,24,'D3'),(74,30,'D3'))]
    [n('st',a+ST+q*2,2,ups('D4 E4 F4 G4 A4 G4 F4 E4','0' and (0,1,3,5,6)[min(4,q//16)]).split()[q%8],40+q*.3) for q in range(70)]; [roll(a+f,a+f+14,'D2',70,30) for f in(70,128)]; [n('cym',a+f,20,0,58) for f in(70,DN+8,UPP)]; [n('vc',a+DN+q*3,3,up('D4',-q),56) for q in range(9)]; run(a+UPP-6,'A2 D3 F3 A3 D4 F4 A4 D5 F5 A5',2,'st',62); ch('hn',a+UPP+14,46,'D3 A3 D4 F#4',56); ch('sl',a+UPP+14,60,'D4 F#4 A4 D5',44); [n('tp',a+UPP+14+f,d_,p,52) for f,d_,p in((0,12,'A4'),(12,6,'A4'),(18,34,'D5'))]
    a=A['c1d']; BU,SU,AU,WI,TU,ON_=18,70,130,196,250,286; run(a,'D4 F#4 A4 D5 F#5 A5',2,'hp',44); [n('fl',a+BU+f,d_,p,46) for f,d_,p in((0,6,'D5'),(6,6,'E5'),(12,10,'F#5'),(23,4,'E5'),(27,4,'F#5'),(31,16,'A5'))]; [n('gl',a+BU+q*5.5,10,('D6','F#6','A6','E6')[q%4],30) for q in range(9)]; ch('sl',a+BU,50,'D4 F#4 A4',30)
    ch('st',a+SU,58,'D3 A3 D4 F#4 A4',44); [n('vc',a+SU+f,d_,p,52) for f,d_,p in((0,18,'F#4'),(18,9,'E4'),(27,9,'D4'),(36,22,'A4'))]; [n('fl',a+SU+4+q*3,2.6,('A5','B5','A5','F#5')[q%4],34) for q in range(16)]
    ch('sl',a+AU,60,'B3 D4 F#4',34); [n('cl',a+AU+4+q*5.2,6,p,46) for q,p in enumerate('F#5 E5 D5 C#5 B4 A4 G4 F#4 E4 D4 C#4 B3'.split())]; [n('hp',a+AU+6+q*5.2,8,p,32) for q,p in enumerate('D6 B5 F#5 D5 B4 F#4 D4 B3 F#3 D3 B2'.split())]
    ch('tr',a+WI,52,'B4 E5 B5',22); [n('cel',a+WI+4+q*7,14,p,38) for q,p in enumerate('B5 E6 B5 G5 E5 B4 E5'.split())]; n('bcl',a+WI+34,16,'E3',36); run(a+TU,'E3 G#3 B3 E4 G#4 B4 E5 G#5 B5 E6',2.2,'hp',52); roll(a+TU+6,a+ON_,'E2',14,40)
    [(n('gl',a+ON_+4*q,24,p,50),n('cel',a+ON_+4*q,24,p,44)) for q,p in enumerate('A5 C#6 E6 A6 C#6 E6 A6'.split())]; ch('sl',a+ON_,86,'A3 E4 A4 C#5 E5',44); ch('hn',a+ON_+22,60,'A2 E3 A3 C#4',44); n('cym',a+ON_+22,40,0,36); [n('vc',a+ON_+24+f,d_,p,52) for f,d_,p in((0,20,'E4'),(20,12,'F#4'),(32,28,'A4'))]
    a=A['c1e']; BW,BMP=16,96; can(a+2,5.6,(('tp',0),('st',12)),(('bcl',-12),('tb',-12),('hn',-12)),0,32,60,maj=1,low='tu',ac='acc',vc=46,dr=46,pad='sl',f1=a+184); n('cym',a+2,24,0,56); n('cym',a+BMP+2,10,0,40); n('wb',a+BMP+2,4,0,70)
    # ------------------------------------------------------------ behind the sheet
    a=A['c2']; IN_,ARR,SEE,CP,RM,BK,HTT,BWW=24,84,96,112,140,158,196,214; tune(a+4,10,BC,42,0,8,maj=1,f1=a+SEE-2,sw=.12); [n('gt',a+4+q*10,6,('A2','E3')[q%2],32) for q in range(8)]; n('cl',a+ARR-8,8,'E5',40); ch('pz',a+SEE,3,'A3 D#4 A4',54); n('xy',a+SEE,3,'A6',44)
    tune(a+CP,6,CL,50,0,4); tune(a+CP+1.5,6,BC,50,0,4,f1=a+RM); n('bcl',a+RM+3,12,'A2',56); n('bcl',a+BK,9,'G#2',52); [n('pz',a+BK+16+q*7.85,3,'A2',34) for q in range(4)]; n('cl',a+HTT,10,'E4',42); n('cl',a+HTT+11,8,'F4',42); n('cl',a+BWW,34,'D4',44); ch('sl',a+BWW,60,'A3 D4 F4',26); n('cl',a+BWW+54,12,'C4',38); n('cl',a+BWW+68,18,'B3',36)
    a=A['c2b']; H1,H2,PI_,WP,PT,HE,WT,SCR,SC2,KN,KN2,GR=12,60,72,118,144,176,206,262,284,318,336,352; [(n('wb',a+H1+11+q*16,3,0,40),n('pz',a+H1+q*8,3,('A3','C4','E4','C4','A3','E4')[q],42)) for q in range(3)]; [n('pz',a+H1+24+q*8,3,('C4','A3','E4')[q],42) for q in range(3)]; [n('tu',a+PI_+q*10,7,('A2','G#2','A2','B2')[q%4],44) for q in range(5)]; [n('cl',a+PI_+q*10,8,('A4','B4','C5','D5')[q%4],40) for q in range(4)]
    n('cl',a+WP,22,'E5',42); n('bcl',a+PT+12,10,'E3',40); n('cl',a+PT,14,'A4',42); n('cl',a+PT+15,14,'C5',44); n('cl',a+HE,16,'E5',48); n('cl',a+HE+16,10,'D5',46); n('cl',a+HE+27,40,'A4',46); ch('sl',a+HE-4,90,'F3 A3 C4 E4',30); [n('hp',a+HE+q*8,16,p,34) for q,p in enumerate('F3 A3 C4 E4 A4 C5'.split())]; ch('tr',a+WT+16,40,'E4 A4',18)
    [n('bcl',a+SCR+q*3.6,3,('E3','F3')[q%2],54) for q in range(5)]; [n('cl',a+SC2+q*3.6,3,('E4','F4')[q%2],48) for q in range(6)]; n('bcl',a+KN,3,'A2',52); n('bcl',a+KN+5,8,'E3',54); n('cl',a+KN2,3,'A3',50); n('cl',a+KN2+5,8,'E4',50); [ (n('bcl',a+GR+q*8,5,p,50),n('cl',a+GR+q*8+4,4,up(p,12),46)) for q,p in enumerate(('A2','C#3','E3','A3','G#3','E3'))]
    a=A['c2c']; RH,RE,WLK,ARR,F1,F2,LFT,J1,J2=156,176,204,240,252,268,302,328,342; GND=F2+4; can(a,6,BC,CL,0,24,60,maj=1,low='pzb',ac='gt',vc=42,dr=30,f1=a+RH-6,lag=4); tune(a+90,3.,(('xy',12),),46,16,25,maj=1); n('cym',a+118,14,0,40); run(a+86,'A4 B4 C#5 D5 E5 F#5 G#5 A5',2,'st',46)
    n('bcl',a+RE,24,'E3',44); n('cl',a+RE+12,20,'C#5',42); ch('sl',a+RH,GND-RH,'A3 C#4 E4',28); tune(a+WLK,9,BC,46,0,4,maj=1); [n('hp',a+F1-10+q*2,8,p,40) for q,p in enumerate('A3 C#4 E4 A4 C#5'.split())]; [n('hp',a+F2-10+q*2,8,p,44) for q,p in enumerate('E4 A4 C#5 E5 A5'.split())]; 
    ch('st',a+GND,14,'A2 E3 A3 C#4 E4 A4',74); n('bd',a+GND,12,0,96); n('tim',a+GND,14,'A2',80); n('tu',a+GND,14,'A2',72); n('cym',a+GND,30,0,62); ding(a+GND,60,'A5'); n('cl',a+LFT,4,'E4',44); n('bcl',a+LFT,4,'E3',44); n('cl',a+LFT+16,4,'A4',44); n('bcl',a+LFT+16,4,'A3',44)
    for f,p in((J1+12,'A2'),(J2+12,'E2')): n('bd',a+f,10,0,84); n('tim',a+f,10,p,72); n('tu',a+f,8,'A2',62); run(a+f-8,'A4 C#5 E5 A5',1.6,'xy',50)
    [(n('cl',a+J2+18+z,d_,p,50),n('bcl',a+J2+18+z,d_,up(p,-12),48)) for z,d_,p in((0,6,'C#5'),(7,6,'D5'),(14,6,'E5'),(21,20,'A5'))]; ch('acc',a+J2+39,18,'A3 C#4 E4',36)
    # ------------------------------------------------------------ home
    a=A['c3']; can(a+2,10,BC,CL,0,28,56,maj=1,low='pzb',ac='gt',vc=38,pad='sl',f1=a+200,sw=.1); can(a+202,10,(('cel',12),),None,4,14,40,maj=1,low='hp',ac=None,vc=32,f1=a+300); n('ob',a+206,8,'E4',34); n('ob',a+216,22,'C#4',34); ch('sl',a+202,112,'A3 C#4 E4',24)
    a=A['d1']; SIT,TK,PO,PU,HD,RE,DR,DN,TO,TE=20,44,66,96,116,134,150,190,214,262; can(a+4,11,(('cl',0),),(('bcl',-12),),0,14,48,maj=1,low='hp',ac='gt',vc=30,f1=a+HD+10); n('hp',a+HD+4,20,'E4',36); n('bcl',a+RE,10,'E3',46); n('bcl',a+RE+11,8,'F#3',46); run(a+DR-14,'E4 A4 C#5 E5 A5',2.4,'cel',44); n('bcl',a+DR,30,'A3',50); n('cl',a+DR+6,22,'C#5',36); n('bcl',a+DN,9,'G#3',46); n('bcl',a+DN+10,12,'A3',46); [(n('cl',a+TO+f,d_,p,48),n('bcl',a+TO+f,d_,up(p,-15) if 0 else up(p,-12),46)) for f,d_,p in((0,8,'E5'),(9,8,'F#5'),(18,26,'A5'))]; ding(a+TO+10,46,'A6' if 0 else 'E6'); ch('sl',a+TO,110,'A3 C#4 E4 A4',30); [n('hp',a+TE+q*7,16,p,36) for q,p in enumerate('A3 E4 A4 C#5 E5 A5'.split())]
    a=A['d2']; YW,UP_,GO,OUT,SP,LS,LK,US,IR=6,34,50,92,136,158,184,212,246; n('bcl',a+YW,18,'E3',44); n('cl',a+YW+10,22,'E4',42); can(a+GO,12,(('bcl',-12),('cl',0)),None,0,7,42,maj=1,low='hp',ac=None,vc=30,f1=a+SP+2); ch('sl',a+GO,86,'A3 C#4 E4',24); n('ob',a+SP+4,7,'E4',38); n('ob',a+SP+12,14,'A4',38); n('tb',a+LS+4,9,'E3',50); n('tb',a+LS+14,18,'A2',52); ch('tr',a+LK+4,20,'C#5 E5',20); n('pz',a+US,4,'E4',44); n('pz',a+US+8,4,'A3',44); n('ob',a+US+14,10,'A4',36); n('tb',a+US+22,14,'A2',46); [n('cel',a+IR+q*4,14,p,42) for q,p in enumerate('E5 A5 C#6 E6 A6'.split())]; n('pz',a+IR+46,5,'A3',50); n('pz',a+IR+46,5,'A2',46)
    b.c.ev=[v for v in b.c.ev if v[1]<N/24.+1.5]
    from snd2d import Cue,save_music
    import soundfile as sf,numpy as np
    CUTS=[0,A['a2'],A['b1'],A['b2'],A['b3'],A['c1'],A['c1c'],A['c2'],A['c3'],N]; PCS=[]
    for q,(f0,f1) in enumerate(zip(CUTS,CUTS[1:])):
        out=E+'fs_m%d.wav'%q; PCS.append((f0,f1,out)); pid=os.fork()
        if pid==0:
            c=Cue('fs%d'%q,(f1-f0)/24.); c.ev=[(i,t-f0/24.,d,p,v) for i,t,d,p,v in b.c.ev if f0/24.-.06<=t<f1/24.-.06 or (q==0 and t<0)]; save_music(c,out,tail=3.); os._exit(0)
        assert os.waitpid(pid,0)[1]==0,'piece %d'%q
    y=None
    for f0,f1,out in PCS:
        x,sr=sf.read(out,dtype='float32',always_2d=True)
        if y is None: y=np.zeros((int((N/24.+3.)*sr)+sr,2),np.float32)
        o_=int(f0/24.*sr); m=min(len(x),len(y)-o_); y[o_:o_+m]+=x[:m]; os.remove(out)
    sf.write(E+'fs_music.wav',y[:int((N/24.+1.)*sr)],sr)
from snd_sk import out32
i0=src.index("def mix():"); i1=src.index("    # ---- the van"); HEAD=src[i0:i1].replace("Kit('wm',N)","Kit('fs',N)")
BODY="""
    import glob as _g; [F.d.__setitem__(os.path.basename(q)[:-5],[q]) for q in _g.glob('/home/claude/show/sfx/ton/*.flac')]
    EC='/home/claude/show/sfx/esc/clapping_'; F.d['clap']=[EC+q for q in('4_189838_A.flac','4_189833_A.flac','4_205738_A.flac')]; F.d['clap0']=[EC+'1_104089_B.flac']; F.d['clap1']=[EC+'2_76408_B.flac']
    def dng(f,db=0,pan=0.,st=0): F(f,'ding_3',2+db,.80*2**(st/12.),pan,cut=44,fo=.6)
    def walk(f0,f1,st=9.,db=-15,r=1.,pan=0.): [step(f0+q*st,db-(q%2)*1.5,r*(1.,.93)[q%2],pan) for q in range(int((f1-f0)/st))]
    def box(f,db=-2,r=.9,pan=0.): F(f,'thud',db,1.1*r,pan,room=.35); P(f,RP+'cloth2',db-8,.8,pan)
    def cp(f,db=-12,pan=0.,r=1.): P(f,IM+'impactGlass_light_00%d'%g.randrange(1,4),db,1.25*r,pan)
    sip_=lambda f,pan=.3,db=-14:F(f,'sip',db,1.75,pan,cut=6)
    air=lambda f0,f1,db=-23:F(f0,'bird',db,1.,.4,cut=24)
    # ---- work
    a=A['a1']; [(F(a+19.2+24*q-7,'whoosh',-15,1.4,.1,cut=7),F(a+19.2+24*q,'thud_0%d'%(3+q%3),-3,1.15,.1,cut=10),F(a+19.2+24*q,'slap',-13,.7,.1,cut=6)) for q in range(5)]; F(a+40,'cough',-13,1.1,0,cut=10); sip_(a+74); F(a+4,'bird',-20,1.,-.5,cut=24); F(a+100,'bird',-21,1.2,.5,cut=20)
    a=A['a1b']; walk(a,a+170,13,-9,.8); [F(a+8+q*26,'creak',-13,.8,0,cut=12) for q in range(6)]; F(a+60,'gasp',-13,.8,0,cut=12); n_=[F(a+q,'hit_with_melodic_resonance',-22,1.,0,cut=20) for q in ()]; F(a+62,'thud',-14,1.1,.3); sip_(a+24)
    a=A['a1c']; [clack(a+17.2+22*q,2,.2,1.25) for q in range(2)]; F(a+61,'thud',-3,1.3,.1,cut=7); F(a+62,'scream_09',-9,1.1,.1,cut=26); [box(a+68+q*7.5,-13,1.4) for q in range(6)]; P(a+128,RP+'metalClick',-9,1.,.2); clack(a+129,-9,.2,1.5); sip_(a+138)
    # ---- five
    a=A['a2']; SIT,LK,UP_,OUT,FT_,BK,SIT2,SEE,SN1,LK2,SN2=22,60,112,160,176,268,318,372,392,424,436; F(a+SIT-3,'chair_squeak',-8,1.,-.2,cut=10); F(a+SIT+2,'gasp',-13,.7,-.2,cut=20,fi=.05,fo=.3); cloth(a+SIT,-11); sip_(a+68); F(a+LK,'sip',-15,1.,-.2,cut=5); F(a+LK+10,'cough',-19,1.2,-.2,cut=6); F(a+UP_-2,'chair_squeak',-9,1.1,-.2,cut=8); walk(a+UP_+12,a+OUT,7.5,-12,1.,-.3); F(a+OUT+2,'door_open',-15,1.,-.6,cut=14)
    F(a+UP_+17,'chair_squeak',-15,.8,.4,cut=8); F(a+FT_+8,'thud',-13,1.2,.4); F(a+FT_+9,'chair_squeak',-15,.75,.4,cut=10); F(a+FT_+50,'sip',-13,.8,.4,cut=10); F(a+BK-6,'door_close',-15,1.,-.6,cut=12); walk(a+BK+2,a+SIT2-8,7.5,-12,1.,-.2); cp(a+SIT2-2,-13,0); F(a+SIT2+4,'chair_squeak',-9,1.,-.2,cut=8); [cp(a+SIT2+22+q*4,-17,-.1,1.4) for q in range(4)]
    for f in(SN1,SN2): F(a+f-2,'whoosh',-11,1.7,.4,cut=6); F(a+f,'chair_squeak',-11,1.3,.4,cut=6)
    sip_(a+SN2+44)
    a=A['a2b']; UPR,CS,CUP_,HT_,LG1,LG2,GO,PLP=8,40,86,112,146,176,196,180; F(a+UPR,'chair_squeak',-15,.8,.3,cut=9); F(a+UPR+14,'creak',-14,1.5,.3,cut=12); F(a+26,'sip',-11,1.,-.2,cut=10); P(a+CS+8,RP+'metalLatch',-8,1.1,.3); F(a+CS+12,'creak',-12,1.3,.3,cut=10); cp(a+CUP_+2,-12,.3); P(a+CUP_+10,RP+'metalLatch',-7,1.,.3); cloth(a+HT_+2,-12,1.2,.3); F(a+98,'sip',-11,1.,-.2,cut=10)
    for q,f in enumerate((LG1,LG2)): F(a+f-13,'creak',-9,1.5+.1*q,.2,cut=12); F(a+f-2,'velcro',-1,1.1-.1*q,.2,cut=10); F(a+f+1,'pop',-4,.8-.1*q,.2)
    walk(a+GO,a+258,8,-15,.75,.4); F(a+GO+4,'gasp',-13,.9,-.2,cut=8)
    a=A['a3']; UP_,RUN,AIR,TURN,ST,TIE,GO=26,40,60,110,150,206,238; walk(a,a+36,8,-18,.75,.6); F(a+UP_,'chair_squeak',-5,1.,-.2,cut=9); F(a+UP_+4,'silverware_dropped',-14,1.,0,cut=12); [step(a+RUN+q*4,-9-q*3,1.1) for q in range(5)]; F(a+AIR,'whoosh',-13,.6,0,cut=46,fi=.6,fo=.6); [F(a+RUN+20+q*8,'whoosh',-17,1.7,(-.2,.2)[q%2],cut=6) for q in range(6)]; F(a+TURN-8,'gasp',-9,1.05,0,cut=16); [cloth(a+f,-14) for f in(TURN+10,TURN+60)]
    F(a+ST+10,'whoosh',-11,1.5,.1,cut=7); F(a+ST+26,'slap',-13,1.3,.1,cut=5); [F(a+ST+30+q*4,'creak',-17,2.,.1,cut=4) for q in range(3)]; F(a+TIE,'creak',-9,1.4,.1,cut=8); F(a+TIE+6,'whoosh',-10,1.,.1,cut=10); [glide(a+GO+q*12,-15,.1) for q in range(5)]
    # ---- after it
    a=A['b1']; [F(a+q*6.5,'footstep_dirt',-13,1.05,.35,cut=5) for q in range(60)]; [F(a+8+q*26,'whoosh',-12,.85,0,cut=14,fi=.1,fo=.15) for q in range(15)]; [glide(a+q*17,-19,-.4) for q in range(8)]; [glide(a+260+q*17,-19,-.4) for q in range(8)]; [clack(a+f,-9,.2,1.+.06*z) for z,f in enumerate((166,172,178,184,190,196))]; [clack(a+f,-10,-.4,1.2+.05*z) for z,f in enumerate((228,236,244,252,260))]; [F(a+f,'flag',-12,1.1,.2,cut=10) for f in(206,222,238,250)]; F(a+300,'crumple',-13,1.,.3,cut=30)
    a=A['b1b']; HID,STP,LK,US,ON,SC,FZ,ON2,TP1,ST2,PT,RN=40,96,122,146,176,196,214,236,244,316,342,372; [F(a+q*6.5,'footstep_dirt',-13,1.05,.1,cut=5) for q in range(5)]; F(a+HID-6,'creak',-9,.9,.2,cut=12); [F(a+44+q*26,'whoosh',-13,.85,-.2,cut=14,fi=.1,fo=.15) for q in range(2)]; [glide(a+50+q*13,-18,-.3) for q in range(4)]; F(a+LK+2,'gasp',-15,1.2,0,cut=6); [F(a+SC+q*4,'pencil',-17,1.6,.2,cut=4) for q in range(4)]; F(a+FZ,'creak',-9,1.1,.2,cut=6); F(a+HID+20,'bird',-20,.9,.5,cut=20); F(a+US,'bird',-20,1.1,-.5,cut=20)
    [F(a+TP1+q*6,'footstep_dirt',-17,1.2,.2,cut=4) for q in range(10)]; F(a+ST2-14,'thud',-15,1.3,.4); [F(a+f,'whoosh',-14,.9,0,cut=14,fi=.1,fo=.15) for f in(ON+6,ON2+10,ON2+36)]; F(a+PT+2,'gasp',-9,1.1,0,cut=10); [F(a+RN+q*6.5,'footstep_dirt',-12-q*.6,1.05,.5,cut=5) for q in range(8)]; F(a+RN+2,'gasp',-12,.9,0,cut=9)
    # ---- lost property
    a=A['b2']; BEL,INN,TRN,ARR,FEEL,HK,PTD,LOOK,AHA=12,20,40,92,100,128,172,200,232; dng(a+BEL,0,-.6,5); F(a+BEL+4,'door_close',-13,1.1,-.6,cut=10); [P(a+BEL+2+q*7,RP+'metalClick',-21,2.1,.3) for q in range(5)]; F(a+30,'thud',-9,1.3,-.4); walk(a+TRN+8,a+ARR,8,-14,1.3,.3); [F(a+FEEL+q*9,'clothing_movement',-9,1.,.05,cut=8) for q in range(3)]; F(a+HK,'chew_toy_1',-5,1.05,.05,cut=12); F(a+HK+14,'gasp',-14,1.4,.2,cut=5); F(a+HK+26,'clothing_movement',-10,1.2,.05,cut=8);  F(a+AHA,'laugh',-15,1.1,.2,cut=16)
    a=A['b2b']; STP=246; F(a+4,'lever_big',-9,1.2,.5,cut=12); [P(a+6+q*9,RP+'metalClick',-13,1.1,.5) for q in range(26)]; [F(a+12+q*18,'squeak_0%d'%(1+q%3),-21,1.2,.5,cut=6) for q in range(13)]; [F(a+max(4,(2640-300*(9-q))/10.5),'metal_sliding',-19,1.2,0,cut=10) for q in range(1,9)]; F(a+STP,'lever_big',-6,.9,.5,cut=10); [P(a+STP+2+q*7,RP+'metalClick',-15-q*2,1.7,0) for q in range(5)]; cloth(a+STP+2,-7); F(a+STP+27,'thud',-13,1.4,0,cut=6)
    # ---- trying on
    a=A['b3']; ON=16; 
    for j in range(6): F(a+88*j+1,'cloth_mask_removed',-7,1.1,-.2,cut=10); j<5 and (F(a+88*j+9,'whoosh',-9,1.2,.2,cut=7),box(a+88*j+ON-2,(1,4,1,1,1)[j],1.))
    f=a+88+ON; [F(f+q*5,'thud',-10+ (q%2)*-2,1.3,-.1,cut=4) for q in range(8)]; F(f+42,'roar_02',-12,1.5,-.1,cut=20); f=a+176+ON; F(f,'flag',-5,1.,0,cut=70,loop=1,fi=.05,fo=.1); F(f,'wind',-14,1.1,0,cut=70,fi=.1,fo=.2,loop=1,room=0); f=a+264+ON; [F(f+q*12,'whoosh',-12,1.5,(-.2,.2)[q%2],cut=6) for q in range(6)]; f=a+352+ON; [F(f+t_,'bark_0%d'%(1+z),-9,1.3,.1,cut=7) for z,t_ in enumerate((17,46))]; box(f+62,0,1.1); F(f+64,'gasp',-12,.9,0,cut=16); F(a+20,'whoosh',-14,1.4,0,cut=30)
    a=A['b3b']; ON,LK,UP_,RO,EN,US,SP=30,48,74,86,122,150,176; F(a+18,'whoosh',-8,.8,.2,cut=12); box(a+ON,0,.8,.3); F(a+UP_-2,'gasp',-9,1.7,0,cut=12); F(a+RO,'roar_01',5,.92,.3,cut=EN-RO+6,fo=.3); F(a+RO+2,'roar_03',2,.8,.2,cut=EN-RO+6,fo=.3); F(a+RO,'rumble',-4,1.,0,cut=40,fo=.4); F(a+RO+2,'wind',-7,1.2,-.4,cut=40,fi=.1,fo=.4,room=0); [cp(a+RO+4+q*4,-15,-.5) for q in range(7)]; F(a+US-10,'gasp',-13,1.9,0,cut=5); sip_(a+SP+8,0,-11)
    # ---- on loan
    a=A['b4']; [(F(a+q*16+10,'step',-10,1.1,0,cut=5),F(a+q*16+3,'whoosh',-15,1.8,0,cut=6),F(a+q*16+9.4,'slap',-19,1.8,0,cut=3)) for q in range(18)]; [glide(a+q*15,-20,-.4) for q in range(10)]; sip_(a+112,-.4); F(a+168,'gasp',-10,1.1,0,cut=9)
    # ---- tonight
    a=A['c1']; LA,IN_,CEN,HT_,MR,HOP,SW9,FLP=18,24,66,74,104,120,176,238; [F(a+f,'cough_0%d'%z,-16,1.,p_,cut=10,room=1.) for f,z,p_ in((3,2,-.5),(11,4,.4))]; P(a+LA,RP+'metalLatch',-4,1.,0); F(a+LA+1,'pop',-14,.6,0); walk(a+IN_,a+CEN,7,-15,.9); F(a+HT_+20,'whoosh',-10,1.4,.3,cut=12); [F(a+HOP+q*18+16,'thud',-13,1.5,.05*q,cut=5) for q in range(3)]; F(a+HOP+8,'gasp_03',-13,1.1,.3,cut=14,room=1.); F(a+SW9+10,'splash',-14,1.4,0,cut=16); [F(a+SW9+20+q*24,'water_moving_through',-19,1.1,-.1,cut=22) for q in range(4)]; [F(a+FLP+q*6,'flap',-9,.8,0,cut=8) for q in range(6)]; [F(a+252+q*7,'clap1',-20,1.,.4,cut=7,room=1.) for q in ()]
    a=A['c1b']; A1,A2,A3,CL9,CT=44,72,104,146,166; F(a+A2,'gasp',-12,1.,0,cut=10); F(a+A3+4,'gasp',-13,.6,0,cut=24,fi=.05,fo=.3); [F(a+CL9+q*3.93,'clap1',-1,1.,0,cut=4,ab=.0) for q in range(4)]; F(a+CT+4,'cough_03',-12,1.,0,cut=9)
    a=A['c1c']; ST,BIG,DN,UPP,CALM=30,96,118,142,176; F(a+10,'waves',-13,1.,0,cut=205,loop=1,fi=.6,fo=.6,room=0); F(a+ST,'wind',-11,1.05,0,cut=150,loop=1,fi=.6,fo=.6,room=0); F(a+ST,'rain',-15,1.,0,cut=140,loop=1,fi=.5,fo=.6,room=0); [F(a+f,'thunder',r_,1.,p_,cut=60,fo=.6) for f,r_,p_ in((72,3,.3),(130,5,-.2))]; [F(a+q,'creak',-9,.6,0,cut=20) for q in(44,84,108,152,190)]; F(a+DN+2,'splash_big',0,.8,0,cut=40); F(a+UPP-2,'splash_big',-4,.9,.1,cut=30); F(a+DN,'gasp_03',-10,1.,.3,cut=14,room=1.); F(a+UPP+16,'clap0',-9,1.,.1,cut=56,fi=.1,fo=.5,room=1.)
    a=A['c1d']; BU,SU,AU,WI,TU,ON_=18,70,130,196,250,286; [F(a+BU+14+q*17,'bird',-15,(1.1,1.3,1.)[q%3],(.3,-.3)[q%2],cut=16) for q in range(5)]; F(a+AU,'wind',-12,.95,0,cut=70,fi=.4,fo=.6,loop=1,room=0); F(a+AU+6,'crumple',-15,1.3,.3,cut=54,loop=1,fi=.2,fo=.3); F(a+WI+4,'wind',-18,.7,0,cut=54,fi=.3,fo=.4,loop=1,room=0); F(a+TU+14,'chain',-9,1.1,0,cut=24); [F(a+ON_-1+q*4,'pop',-17,1.9+.05*q,(q-3)*.12) for q in range(7)]; F(a+ON_+26,'gasp_03',-9,.9,.2,cut=20,room=1.); F(a+ON_+28,'gasp',-12,.8,-.4,cut=20,room=1.)
    a=A['c1e']; F(a+2,'clap',-1,1.,-.4,cut=184,loop=1,fi=.15,fo=.3,room=1.); F(a+6,'clap',-2,1.06,.4,cut=180,loop=1,fi=.2,fo=.3,room=1.); [F(a+18+q*19,'thud',-19,1.6,(-.5,.5,.2)[q%3],cut=4) for q in range(5)]; F(a+99,'bonk' if 'bonk' in F.d else 'thud',-1,1.2,.3); clack(a+99,1,.3,.7); [F(a+103+q*5,'crumple',-19,1.8,.3,cut=4) for q in range(3)]
    # ---- behind the sheet
    a=A['c2']; IN_,ARR,SEE,CP,RM,BK,HTT,BWW=24,84,96,112,140,158,196,214; F(a,'clap0',-24,.8,.6,cut=70,fo=1.5,room=1.); F(a+6,'gasp',-13,.65,.4,cut=20,fi=.05,fo=.3); [F(a+14+q*13,'clothing_movement',-15,1.3,.4,cut=8) for q in range(5)]; F(a+IN_+2,'door_open',-11,1.,-.6,cut=16); [F(a+34+q*26,'whoosh',-15,.85,-.3,cut=14,fi=.1,fo=.15) for q in range(2)]; [glide(a+40+q*13,-18,-.4) for q in range(4)]; F(a+SEE+1,'chair_squeak',-6,1.1,.4,cut=9); [step(a+BK+14+q*7.85,-13,1.2,.4) for q in range(5)]; F(a+BK+2,'clothing_movement',-10,.9,.4,cut=8); F(a+BWW+30,'gasp',-13,.6,-.1,cut=24,fi=.1,fo=.4)
    a=A['c2b']; H1,H2,PI_,WP,PT,HE,WT,SCR,SC2,KN,KN2,GR=12,60,72,118,144,176,206,262,284,318,336,352; F(a+WP+2,'gasp',-11,.8,-.1,cut=16); F(a+HE+8,'gasp',-13,.7,-.1,cut=20,fi=.05,fo=.3); [step(a+q*9,-14,1.2,.4) for q in range(14)]; [F(a+SCR+q*3.7,'pencil',-14,1.3,.4,cut=3) for q in range(5)]; [F(a+SC2+q*3.7,'pencil',-13,1.6,-.1,cut=3) for q in range(6)]; cloth(a+KN,-12,.9,.4); cloth(a+KN2,-11,1.1,-.1)
    a=A['c2c']; RH,RE,WLK,ARR,F1,F2,LFT,J1,J2=156,176,204,240,252,268,302,328,342; GND=F2+4; [cloth(a+t_,-13,1.,.2) for t_ in(12,24,36,48,60,74)]; [F(a+90+q*6.5,'whoosh',-12,1.5,(-.2,.3)[q%2],cut=6) for q in range(4)]; walk(a+WLK,a+ARR,7,-16,.8,.3); F(a+F1-8,'whoosh',-14,1.5,.2,cut=8); F(a+F1,'velcro',-7,1.4,0,cut=6); F(a+F1+1,'pop',-6,1.,0); F(a+F2-8,'whoosh',-14,1.6,.2,cut=8); F(a+F2,'velcro',-6,1.3,0,cut=6); F(a+F2+1,'pop',-5,1.1,0)
    F(a+GND,'thud',5,.7,0,room=.5); F(a+GND,'boom',-4,1.,0,cut=30); [cp(a+GND+2+q*3,-14,-.5) for q in range(3)]; F(a+GND+1,'crate_moved_around',-9,1.,0,cut=14); step(a+LFT+16,-6,.8); [(F(a+f,'thud',2,.8,0,room=.45),cp(a+f+2,-14,-.5)) for f in(J1+12,J2+12)]; F(a+J2+22,'laugh',-15,.9,0,cut=16)
    # ---- home
    a=A['c3']; walk(a,a+150,10,-13); [walk(a+150,a+230,10,-19)]; [F(a+8+q*50,'bird',-19,.9,(.4,-.4)[q%2],cut=22) for q in range(3)]; F(a+176,'caw',-12,1.1,.2,cut=9); F(a+208,'hen_02',-15,1.2,.2,cut=9); [F(a+250+q*32,'gasp_04',-13,.75,.15,cut=24,fi=.2,fo=.3) for q in range(2)]
    a=A['d1']; SIT,TK,PO,PU,HD,RE,DR,DN,TO,TE=20,44,66,96,116,134,150,190,214,262; cp(a+TK+4,-15,.1); F(a+PO,'pour',-6,1.4,.1,cut=24,fo=.2); cp(a+PU-8,-12,.1); cp(a+PU+4,-13,.2); F(a+HD+4,'gasp',-18,.9,-.1,cut=8); cp(a+RE+4,-12,.3); F(a+DR+4,'sip',-9,.8,.3,cut=16); F(a+DR+2,'gasp',-13,1.1,-.1,cut=7); cp(a+DN+8,-12,.3); cp(a+TO+8,-7,0,.9); cp(a+TO+9,-8,.2,1.1); F(a+TE+4,'sip',-10,1.,-.1,cut=12); F(a+TE+10,'sip',-11,.8,.3,cut=14); sip_(a+TE+8,.3)
    a=A['d2']; YW,UP_,GO,OUT,SP,LS,LK,US,IR=6,34,50,92,136,158,184,212,246; F(a+YW,'gasp_04',-13,.5,.3,cut=26,fi=.1,fo=.3); F(a+YW+10,'gasp_04',-9,.62,-.1,cut=26,fi=.1,fo=.3); F(a+UP_,'chair_squeak',-10,1.,-.2,cut=9); walk(a+GO,a+OUT+16,8.5,-13,1.,-.4); F(a+OUT+22,'door_close',-13,1.,-.7,cut=14); sip_(a+SP+8,-.1,-10); cp(a+LS+4,-13,.4,.8); F(a+LS+8,'sip',-8,.62,.4,cut=20); F(a+LS+30,'purr',-9,.8,.4,cut=30,fi=.1,fo=.3); sip_(a+US+12,-.1,-11); F(a+US+16,'sip',-10,.62,.4,cut=18)
    G=dict(a1=-20,a1b=-20,a1c=-19.5,a2=-21,a2b=-20,a3=-20,b1=-18,b1b=-20,b2=-20.5,b2b=-19.5,b3=-18.5,b3b=-18.5,b4=-20,c1=-20,c1b=-21,c1c=-18,c1d=-19.5,c1e=-17,c2=-20.5,c2b=-20.5,c2c=-18.5,c3=-20,d1=-21,d2=-21.5)
    k.fx*=1.45; k.room*=1.45; out32(k,[(x,D[x],G[x]) for x in ORD])
"""
exec(HEAD+BODY)
if __name__=='__main__':
    if 'mix' not in sys.argv: music()
    mix()
