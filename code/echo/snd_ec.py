"""The Echo: he asks four notes, on a horn, and the mountain answers four. as long as nobody's up there the answers are missing. everything else is a laendler, or, if there's tennis, a polka"""
import sys
src=open('/home/claude/show/worm/snd_wm.py').read(); pre=src[:src.index("T=((0,.5,'C5')")].replace('/show/worm/worm_.py','/show/echo/echo_.py'); exec(pre)
def _s(b,s):
    o=[]
    for q in s.split(): p,d=q.split('/'); d=float(d); p!='r' and o.append((b,d,p)); b+=d
    return o
# eight bars of three
LT=_s(0,'C5/1.5 A4/.5 F4/1  A4/1 C5/1 F5/1  E5/1.5 D5/.5 A#4/1  G4/3  A#4/1.5 G4/.5 E4/1  G4/1 A#4/1 D5/1  C5/1 E4/1 G4/1  F4/3')
LH=(('F2','A3 C4 F4'),('F2','A3 C4 F4'),('G2','A#3 D4 G4'),('C2','A#3 C4 E4'),('C2','A#3 C4 E4'),('G2','A#3 D4 G4'),('C2','A#3 C4 E4'),('F2','A3 C4 F4'))
# eight bars of two
PT=_s(0,'C5/.5 C5/.25 A#4/.25 A4/.5 F4/.5  A4/.5 C5/.5 F5/1  E5/.5 E5/.25 D5/.25 C5/.5 A#4/.5  G4/.5 A#4/.5 E5/1  D5/.5 D5/.25 C5/.25 A#4/.5 G4/.5  C5/.5 C5/.25 A#4/.25 A4/.5 F4/.5  G4/.5 E4/.5 G4/.5 A#4/.5  F4/1 r/1')
PH=(('F2','C2','A3 C4 F4'),('F2','C2','A3 C4 F4'),('C2','G2','A#3 C4 E4'),('C2','G2','A#3 C4 E4'),('G2','D2','A#3 D4 G4'),('F2','C2','A3 C4 F4'),('C2','G2','A#3 C4 E4'),('F2','C2','A3 C4 F4'))
CALL=(('F3',0,7),('C4',7,7),('F4',14,7),('A4',21,24))
def music():
    b=Band('ec',N); n,ch,seq=b.n,b.ch,b.seq
    run=lambda f,notes,st,i='xy',v=60,dv=0,d=None: seq(i,f,st,notes,v,d,dv)
    snare=lambda f0,f1,v0=30,v1=84,st=1.5:[n('sn',f0+q*st,1.4,0,v0+(v1-v0)*q/max(1,int((f1-f0)/st))) for q in range(int((f1-f0)/st))]
    roll=lambda f0,f1,p='F2',v0=30,v1=70:[n('tim',f0+q*2,2.4,p,v0+(v1-v0)*q/max(1,int((f1-f0)/2))) for q in range(int((f1-f0)/2))]
    ding=lambda f,v=70,p='F5':(n('gl',f,24,p,v),n('cel',f,24,up(p,-12),v-16))
    def slide(f0,f1,p,k,i='bcl',v=54): N_=max(2,int((f1-f0)/1.5)); [n(i,f0+j*(f1-f0)/N_,(f1-f0)/N_*1.1,up(p,int(round(k*j/(N_-1.)))),v) for j in range(N_)]
    def ask(f,v=70,s=1.,k=0,nn_=4,i=(('hn',0),('tb',-12))): [[n(q,f+a*s,d*s,up(p,o+k),v-4*z) for z,(q,o) in enumerate(i)] for p,a,d in CALL[:nn_]]
    def ans(f,v=40,s=1.,k=0,nn_=4): [[n(q,f+a*s,d*s*1.2,up(p,o+k),v-10*z) for z,(q,o) in enumerate((('hn',0),('fl',12)))] for p,a,d in CALL[:nn_]]; ch('sl',f,50*s,ups('F4 A4 C5',k),max(10,v-20))
    def ld(F0,bt,l,v=52,q0=0,q1=24,k=0,low='pzb',ac='gt',vc=36,f1=9e9,pad=None,leg=.92):
        """l: ((instrument, octave), ...)"""
        for p0,d,p in LT:
            if q0<=p0<q1:
                F=F0+(p0-q0)*bt
                if F<f1-1.2: [n(i,F,min(d*bt*leg,f1-F),up(p,k+o),v-3*z+(4 if p0%3==0 else 0)) for z,(i,o) in enumerate(l)]
        for q in range(int(q0),int(q1)):
            F=F0+(q-q0)*bt; c,h=LH[(q//3)%8]
            if F>=f1-1.5: break
            if q%3==0: low and n(low,F,bt*.9,up(c,k),vc+12); pad and ch(pad,F,min(3*bt*.96,f1-F),ups(h,k),vc-10)
            elif ac: ch(ac,F,bt*.4,ups(h,k),vc)
    def pk(F0,bt,l,v=62,q0=0,q1=16,k=0,low='tu',ac='acc',vc=44,dr=0,f1=9e9,leg=.8):
        """in two. bt: a beat"""
        for p0,d,p in PT:
            if q0<=p0<q1:
                F=F0+(p0-q0)*bt
                if F<f1-1.2: [n(i,F,min(d*bt*leg,f1-F),up(p,k+o),v-3*z+(4 if p0%1==0 else 0)) for z,(i,o) in enumerate(l)]
        for q in range(int(q0),int(q1)):
            F=F0+(q-q0)*bt; c0,c1,h=PH[(q//2)%8]
            if F>=f1-1.5: break
            low and n(low,F,bt*.45,up((c0,c1)[q%2],k),vc+10); ac and F+bt*.5<f1-1 and ch(ac,F+bt*.5,bt*.3,ups(h,k),vc)
            if dr: n('bd',F,3,0,dr); n('sn',F+bt*.5,1.8,0,dr*.75); q%2 and n('sn',F+bt*.75,1.4,0,dr*.45)
    CL=(('cl',0),); FL=(('fl',12),); PO=(('cl',0),('pic',12)); BR_=(('tp',0),('cl',0));
    # ------------------------------------------------------------ every morning
    a=A['a1']; BB=176; ld(a+4,9.,(('bcl',-12),),42,0,6,low='pzb',ac=None,vc=30,f1=a+54); slide(a+56,a+72,'F3',7,'bcl',46); slide(a+90,a+102,'C4',-7,'bcl',42); [n('st',a+114+q*3,3,up('C3',q),26+1.6*q) for q in range(19)]; [n('ob',a+f,3,p,40) for f,p in((126,'C5'),(131,'C5'))]; ask(a+BB,84); n('cym',a+BB,24,0,30); ch('st',a+BB+21,30,'F3 A3 C4 F4',50); n('gl',a+BB+17,14,'C6',46)
    [n('hp',a+BB+42+q*5,16,p,44) for q,p in enumerate('F4 A4 C5 F5 A5 C6 F6'.split())]; ch('sl',a+BB+40,90,'F4 A4 C5',30)
    a=A['a1b']; ch('sl',a,92,'F4 A4 C5',32); [n('hp',a+6+q*7,20,p,44-q) for q,p in enumerate('F4 C5 F5 A5 C5 F5 A5 C6 F5 A5 C6 F6'.split())]; n('tri',a+92,16,0,56); n('pz',a+92,4,'F5',58); ans(a+98,56); [n('hp',a+146+q*7,20,p,42) for q,p in enumerate('F6 C6 A5 F5 C5 A4 F4 C4 A3 F3 C3'.split())]
    a=A['a1c']; HT=74; [n('pz',a+2+q*9,4,('F4','C4')[q%2],40) for q in range(8)]; [n('wb',a+2+q*9,2,q%2,34) for q in range(8)]; n('hn',a+HT,10,'A3',50); n('bd',a+HT,5,0,50); run(a+HT+8,'C5 F5 A5 C6',2.2,'cel',46); ding(a+HT+18,56,'C6'); slide(a+HT+28,a+HT+40,'A3',-9,'bn',50); ld(a+HT+44,9.,(('cl',0),('vn',12)),56,0,15,low='pzb',ac='gt',vc=38,pad='sl',f1=A['a2']-1)
    a=A['a2']
    for q,(s0,bb,ht,en,k) in enumerate(((0,14,58,88,0),(88,10,48,74,2),(162,8,38,60,4))): s=(.8,.66,.5)[q]; ask(a+s0+bb,78+4*q,s*.8,k); ans(a+s0+ht-6,52,s*.62,k); n('gl',a+s0+ht+13,10,up('C6',k),54); pk(a+s0+ht+13,(8.6,7.,5.4)[q],PO,54,0,4,k,low='pzb',ac='gt',vc=38,f1=a+s0+en-1); [n('pz',a+s0+bb+22*s+z*(5.4-q),3,up(('F4','A4')[z%2],k),40) for z in range(4)]
    a=A['a3']; B_,HT=22,70; ask(a+B_,82,.9); [n('hp',a+B_+38+q*4,14,p,38) for q,p in enumerate('F5 A5 C6'.split())]                      # and now it would answer
    [n('wb',a+HT+24+q*12,2,q%2,30) for q in range(17)]; n('pz',a+HT+22,4,'E4',40); n('pz',a+HT+48,4,'D#4',38); n('bcl',a+HT+60,20,'C3',34); ch('sl',a+HT+70,170,'F3 C4 F4',18); [n('cel',a+HT+80+q*22,18,p,24+q) for q,p in enumerate(('C5','A4','F4','C5','A#4','F4'))]; slide(a+HT+110,a+HT+190,'F2',4,'bn',34)
    TH=326; slide(a+TH-44,a+TH-34,'C4',7,'bcl',44); n('wb',a+TH-14,3,1,40); [n('st',a+TH+1+q*1.8,1.8,up('F5',-q*2),48) for q in range(8)]; n('tu',a+TH+20,8,'F1',84); n('bd',a+TH+20,8,0,80); n('bcl',a+TH+36,14,'E3',34)
    a=A['a3b']; [n('st',a+22+q*3,3,up('C3',q),26+1.5*q) for q in range(12)]; n('bn',a+92,7,'E3',36); [n('st',a+96+q*2,2,up('C3',q),30+3*q) for q in range(7)]; n('bn',a+134,6,'E3',38); n('bn',a+142,10,'D#3',36); [n('pz',a+156+q*4,3,p,44) for q,p in enumerate(('C4','F4','A4'))]; ch('tr',a+188,52,'E3 A#3 D#4',26); [n('cel',a+192+q*9,14,p,30) for q,p in enumerate(('A#5','G5','E5','C#5','A#4'))]; n('cl',a+246,6,'E4',34); n('cl',a+254,6,'D#4',34); n('cl',a+262,18,'C4',34)
    # ------------------------------------------------------------ nobody
    a=A['a4']; ld(a+2,9.,(('cl',0),('fl',12)),46,0,5,low='pzb',ac='gt',vc=34,f1=a+44); a1_=a+86; ld(a1_+2,9.,(('cl',0),),44,6,11,low='pzb',ac=None,vc=32,f1=a1_+46); a2_=a+174; pk(a2_+2,8.,(('bn',-12),),44,0,5,low='pzb',ac=None,vc=30,f1=a2_+45); a3_=a+260; n('pzb',a3_+2,5,'F2',38); n('pzb',a3_+28,5,'C2',34)
    a4_=a+336; [n('vn',a4_+6+q*11,11,p,34) for q,p in enumerate(('C5','D5','E5'))]; [(n('ob',a4_+44+f,d,p,54),n('vn',a4_+44+f,d,p,38)) for f,d,p in((0,10,'F5'),(10,5,'E5'),(15,5,'F5'),(20,22,'A5'))]; [n('hp',a4_+44+q*3,16,p,46) for q,p in enumerate('F3 C4 F4 A4 C5 F5 A5 C6'.split())]; ch('sl',a4_+44,48,'F3 A3 C4 F4',28)
    n('pz',a4_+146,4,'E4',34); n('pz',a4_+160,4,'C4',30)
    a=A['a5']; n('cb',a+4,70,'F2',22); n('pz',a+16,4,'C4',28); n('pz',a+44,4,'C4',26); [n('sn',a+150+q*4,1.4,0,20+q) for q in range(11)]; [n('hn',a+152+f,d,p,32) for f,d,p in((0,6,'C4'),(8,4,'C4'),(12,22,'F4'))]
    # ------------------------------------------------------------ up there (b1: nothing. really nothing)
    a=A['b1']; [n('pz',a+4+q*11,4,p,38-q*.8) for q,p in enumerate('F3 A3 C4 F4 G3 A#3 C4 E4 A3 C4'.split())]
    a=A['b2']; [n('pz',a+18+q*7,4,p,40) for q,p in enumerate(('C4','D4','E4','F4'))]; ch('tr',a+58,24,'C4 E4 A#4',30); [n('hp',a+70+q*4.6,22,p,46-.3*q) for q,p in enumerate('F3 C4 F4 G4 A4 C5 D5 F5 G5 A5 C6 D6 F6 G6 A6 C7 A6 G6 F6 D6 C6 A5 G5 F5 D5 C5 A4'.split())]; ch('sl',a+70,150,'F3 C4 A4 D5 G5',34); g9=random.Random(6); [n(('cel','xy','gl')[q%3],a+80+q*4.2,8,g9.choice('F5 A5 C6 D6 G5 F6'.split()),28+g9.randrange(10)) for q in range(32)]; n('tu',a+226,20,'F2',34); [n('bn',a+226+q*48,16,('F2','C3')[q%2],36) for q in range(2)]
    a=A['b3']; FND,EAT,GLP,BC,SEC=62,112,136,186,262; [n('xy',a+4+q*4,3,up('C5',(q*5)%12),44) for q in range(14)]; pk(a+2,7.6,(('bn',-12),),44,8,16,low='pzb',ac=None,vc=34,f1=a+60); [(n('cl',a+FND+f,d,p,54),n('hn',a+FND+f,d,up(p,-12),44)) for f,d,p in((2,6,'F4'),(8,6,'C5'),(14,20,'F5'))]; [n('hp',a+FND+10+q*2.4,14,p,44) for q,p in enumerate('F4 A4 C5 F5 A5 C6'.split())]; ld(a+FND+26,8.,(('vn',0),),44,0,3,low='pzb',ac='hp',vc=32,f1=a+EAT+4); slide(a+EAT+10,a+EAT+24,'C4',-9,'bn',50); [n('st',a+GLP+26+q*2.4,2.4,up('C3',q),32+2*q) for q in range(10)]
    ask(a+BC,86); ch('st',a+BC+21,24,'F3 A3 C4 F4',50); [n('hp',a+BC+26+q*4,14,p,36) for q,p in enumerate('F6 C6 A5 F5 C5'.split())]; n('pz',a+BC+48,4,'E4',44); n('bn',a+BC+54,8,'E3',46); n('bn',a+BC+64,12,'D#3',44); [n('pz',a+SEC+q*5,4,p,44) for q,p in enumerate(('C4','F4','A4'))]; slide(a+SEC+16,a+SEC+27,'C4',-9,'bn',50); ch('pz',a+SEC+34,3,'F3 C4 F4',56); n('wb',a+SEC+34,3,1,50); [n('cl',a+SEC+50+q*8,6,p,40) for q,p in enumerate(('A4','G4','F4'))]
    a=A['b4']; ARM,BK,LOOK,BND,RCK,SIT=44,84,136,186,246,300; n('bn',a+12,12,'F2',40); n('bn',a+26,12,'A2',40); [n('bn',a+ARM+6+q*9,7,p,46) for q,p in enumerate(('A#2','A2','G2','F2'))]; n('vc',a+ARM+6,34,'C4',28); [n('st',a+BK+4+q*1.6,1.6,up('C5',q),36) for q in range(9)]; n('xy',a+BK+18,4,'E5',54); [n('xy',a+BK+20+q*2.4,2,up('C5',-q*2),44) for q in range(6)]; n('bn',a+BK+38,10,'E2',44); slide(a+LOOK+6,a+LOOK+42,'F2',24,'bcl',42); n('gl',a+LOOK+44,14,'C6',46); slide(a+BND+2,a+BND+17,'C4',10,'vc',46); ch('pz',a+BND+18,4,'F3 C4 A4 C5',70); n('xy',a+BND+18,4,'C6',64); [n('cel',a+BND+22+q*3,8,up('C6',-q),40-q) for q in range(9)]
    [(n('tp',a+RCK+8+f,d,p,56),n('hn',a+RCK+8+f,d,up(p,-12),48)) for f,d,p in((0,3,'C4'),(4,3,'F4'),(8,14,'A4'))]; ch('gt',a+RCK+24,14,'F3 A3 C4 F4',54); pk(a+SIT+18,8.4,PO,54,0,5,low='pzb',ac='gt',vc=38,f1=a+SIT+58); snare(a+SIT+60,a+SIT+92,16,46); ch('tr',a+SIT+60,64,'C4 E4 A#4',30); n('pz',a+SIT+100,4,'C5',48); n('wb',a+SIT+100,3,1,44)
    # ------------------------------------------------------------ work
    a=A['c1']; H1,H2,H3=50,104,160
    for h,k in((H1,0),(H2,1),(H3,2)): [n('st',a+h-24+q*1.7,1.7,up('C4',q+k),30+2.4*q) for q in range(14)]
    ch('pz',a+H1,4,'C4 F#4 B4',60); [n('bn',a+H1+6+q*6,5,p,44) for q,p in enumerate(('E3','D#3'))]; ch('pz',a+H2,4,'C#4 G4 C5',60); [n('cel',a+H2+4+q*2.6,8,up('E6',-(q%3)*2),40-q) for q in range(8)]; [n('bn',a+H2+18+q*6,5,p,44) for q,p in enumerate(('F3','E3'))]; roll(a+H3-22,a+H3-1,'C2',26,60)
    ch('st',a+H3,8,'F3 A3 C4 F4 A4',90); ch('hn',a+H3,16,'F3 A3 C4',74); n('cym',a+H3,30,0,66); n('tp',a+H3,14,'F5',66); [n('hp',a+H3+4+q*1.7,12,p,54) for q,p in enumerate('F4 A4 C5 F5 A5 C6 F6'.split())]; pk(a+H3+24,8.,BR_,60,0,8,low='tu',ac='acc',vc=44,dr=40,f1=A['c1b']-1)
    a=A['c1b']; HT=44; n('cl',a+10,8,'E4',36); n('cl',a+20,10,'D#4',34); [n('st',a+HT-20+q*1.6,1.6,up('C5',q),34+q) for q in range(12)]; ding(a+HT,60,'F5'); pk(a+HT+16,8.,(('cl',0),('ob',12)),58,0,8,low='pzb',ac='acc',vc=42,dr=36,f1=A['c2']-1)
    a=A['c2']; pk(a,7.6,(('ob',0),),48,0,4,low='pzb',ac='acc',vc=38,f1=a+30); n('tub',a+30,40,'F4',66); [ (n('tu',a+32+q*10.13,6,('F2','C2')[q%2],50),ch('acc',a+37+q*10.13,4,'A3 C4 F4',40)) for q in range(6)]; [n('ob',a+32+q*10.13,8,p,46) for q,p in enumerate('A4 C5 A4 C5 D5 E5'.split())]; n('cym',a+96,14,0,40); [n('st',a+96+q*1.4,1.4,up('F4',q),56) for q in range(7)]; n('tub',a+128,20,'F5',34)
    a9=a+132; slide(a9+2,a9+22,'C5',12,'fl',46); [n('cl',a9+24+q*4.,4,up('F4',(0,2,4,5,7,5,4,2)[q%8]+q//8),46) for q in range(15)]; [n('pzb',a9+24+q*8,5,('F2','C2')[q%2],46) for q in range(8)]; [n('st',a9+86+q*1.3,1.3,up('F6',-(q%14)*2+(q//14)*1),58) for q in range(20)]; snare(a9+86,a9+112,24,64,1.5); [n('bcl',a9+114+q*9,8,('F3','E3','F3')[q],46) for q in range(3)]
    a9=a+276; Hs=[26+q*18 for q in range(3)]+[78+q*11 for q in range(6)]; [(n('pzb',a9+h,6,('F2','C2')[q%2],52),ch('acc',a9+h+(9 if q<3 else 5.5),4,'A3 C4 F4',42)) for q,h in enumerate(Hs)]; [n('pzb',a9+q*9,6,('F2','C2')[q%2],44) for q in range(3)]; snare(a9+78,a9+132,18,50,2.75); pk(a9+78,11.,(('cl',0),),48,0,5,low=None,ac=None,f1=a9+134); ch('st',a9+147-3,12,'F3 A3 C4 F4 A4',84); n('cym',a9+144,20,0,60); n('tp',a9+144,10,'F5',64)
    a=A['c3']; pk(a+1,6.55,(('tp',0),('cl',12),('st',0)),68,0,16,low='tu',ac='acc',vc=50,dr=54,f1=a+110); pk(a+106,6.55,(('tp',0),('pic',12),('st',0)),70,0,16,k=2,low='tu',ac='acc',vc=50,dr=56,f1=a+211); [n('xy',a+211+q*1.6,1.6,up('C5',(q*7)%17),56) for q in range(16)]; [n('st',a+236+q*1.35,1.35,up(('A4','D5','F#5','D5')[q%4],q//12),66) for q in range(48)]; snare(a+236,a+301,40,80,1.35); [n('tu',a+236+q*6.5,4,('D2','A1')[q%2],60) for q in range(10)]
    ch('st',a+302,20,'G3 B3 D4 G4 B4',94); ch('tp',a+302,20,'G4 B4 D5',74); ch('hn',a+302,20,'G3 B3 D4',74); n('cym',a+302,30,0,80); n('tim',a+302,6,'G2',80)
    a=A['c4']; Q=((0,'tub','F4'),(66,None,0),(128,None,0),(196,'tb','F2'),(268,None,0));
    for q,(s0,_,_) in enumerate(Q): ld(a+s0+1,8.,(('cl',0),),44,6*(q%3),6*(q%3)+2,low='pzb',ac='gt',vc=34,f1=a+s0+16); n('pz',a+s0+16,4,'C5',42); [n('bn',a+s0+f,6,p,46) for f,p in((50,'E3'),(57,'D#3'))]
    a5_=a+334; [n('vn',a5_+2+q*11,11,p,38) for q,p in enumerate(('C5','D5'))]; ding(a5_+26,50,'F5'); [n('hp',a5_+32+q*2.6,14,p,46) for q,p in enumerate('F3 C4 F4 A4 C5 F5 A5 C6'.split())]; ch('sl',a5_+30,25,'F3 A3 C4 F4',30); hit_=a5_+56; ch('st',hit_+1,8,'E3 A#3 C#4 F#4 A4',74); n('xy',hit_+1,4,'F#6',60); [n('xy',hit_+4+q*1.6,1.6,up('E6',-q*2),50) for q in range(9)]; [n('bn',hit_+34+q*9,7,p,46) for q,p in enumerate(('E3','D#3','D3'))]
    a=A['c5']; SEE,DN,UP9,ST,DK=34,66,96,126,316; pk(a+1,7.3,PO,54,0,8,low='pzb',ac='acc',vc=40,dr=30,f1=a+SEE+20); n('bn',a+SEE+22,10,'E3',44); [n('fl',a+DN+q*1.7,1.7,up('C6',-q),52) for q in range(14)]; n('pz',a+DN+25,4,'C4',50); n('cl',a+UP9,5,'C5',46); n('cl',a+UP9+7,9,'C5',46); ch('tr',a+UP9+16,14,'C4 E4',26)
    LN='C5 A4 F4 A4 C5 F5 E5 C5 G4 F4'.split(); BS='F2 F2 F2 F2 F2 A#2 C2 C2 C2 F2'.split(); HR='A3+C4 A3+C4 A3+C4 A3+C4 A3+C4 A#3+D4 A#3+E4 A#3+E4 A#3+C4 A3+C4'.split()
    for q in range(10): f=a+ST+17*q; n('gl',f,16,up(LN[q],12),56); n('cel',f,16,LN[q],50); n('pzb',f,8,BS[q],44); [n('hp',f+z*5.7,6,p,34) for z in(1,2) for p in HR[q].split('+')]; q%3==0 and ch('sl',f,48,ups('A3 C4 F4',0 if q!=6 else 0),22)
    [n('cl',a+ST+170+q*7,6,p,42) for q,p in enumerate(('A4','G4','F4'))]; roll(a+DK-8,a+356,'F1',22,56); ch('tr',a+DK,40,'E3 A#3',34)
    # ------------------------------------------------------------ thunder
    a=A['d1']; FL_,BM,HT,CR=84,176,220,236; ch('tr',a,FL_-2,'F3 B3',32); [n('tb',a+6+q*18,16,p,50+3*q) for q,p in enumerate(('F2','E2','D#2','D2'))]; [n('cb',a+6+q*18,16,p,50) for q,p in enumerate(('F2','E2','D#2','D2'))]; roll(a+4,a+FL_-4,'F1',20,44); n('cym',a+FL_,20,0,64); ch('st',a+FL_,5,'F4 B4 E5 A#5',72)
    [(ch('pz',a+FL_+f,4,p,52),n('wb',a+FL_+f,3,q%2,46)) for q,(f,p) in enumerate(((16,'C4 F#4'),(40,'C#4 G4'),(64,'D4 G#4')))]; ch('tr',a+FL_+18,BM-FL_-22,'F4 B4',26)
    ch('tb',a+BM,12,'F2 B2 E3',92); ch('hn',a+BM,12,'F3 B3 E4',84); n('tim',a+BM,8,'F1',100); [n('st',a+BM+6+q*1.5,1.5,up('F3',(q*3)%7+q//3),56+1.4*q) for q in range(25)]; [n('tim',a+BM+8+q*2,2,'F1',50+2*q) for q in range(18)]; ch('tb',a+HT,8,'F2 B2 D#3 A3',104); ch('tp',a+HT,8,'F4 B4 E5',90); n('cym',a+HT,20,0,90); n('tim',a+CR,8,'F1',112); n('bd',a+CR,8,0,110); ch('tb',a+CR,24,'E2 A#2 E3',100); n('cym',a+CR,30,0,90)
    [n('xy',a+CR+8+q*3.4,3,up('E6',-(q*5)%22-q//2),50-q*1.6) for q in range(14)]; [n('bn',a+306+q*10,7,p,44) for q,p in enumerate(('E3','D#3','E3'))]; [n('cel',a+342+q*6,10,('E6','D#6','C6')[q%3],36) for q in range(9)]; n('bcl',a+400,14,'C3',42)
    a=A['d2']; FL_,BM,LK,PUL=22,84,118,184; ch('tr',a,FL_,'F3 B3',34); n('cym',a+FL_,16,0,56); ch('st',a+FL_,5,'F4 B4 E5 A#5',66); [(ch('pz',a+FL_+f,4,p,54),n('wb',a+FL_+f,3,q%2,48)) for q,(f,p) in enumerate(((14,'C#4 G4'),(38,'D4 G#4')))]; ch('tb',a+BM,10,'F2 B2 E3',90); n('tim',a+BM,8,'F1',94); [n('st',a+BM+3+q*1.4,1.4,up('B5',-q),60-q) for q in range(20)]
    [n('cl',a+LK-6+q*4,4,p,50) for q,p in enumerate('C4 F4 A4 C5'.split())]; n('gl',a+LK+10,16,'F6',56); pk(a+LK+34,6.4,(('bn',-12),('cl',0)),56,0,5,low='pzb',ac='st',vc=40,dr=40,f1=a+PUL); slide(a+PUL+6,a+PUL+28,'F3',12,'vc',52); snare(a+PUL+30,a+298,20,56); ch('hn',a+PUL+40,60,'C3 G3 C4',40); ch('tr',a+PUL+40,72,'C4 E4 A#4',34)
    a=A['d3']; FL_,BM,IN_,G0,BB,CC,WH=8,28,44,96,206,300,334; n('cym',a+FL_,14,0,56); ch('pz',a+FL_+10,4,'D4 G#4',56); ch('tb',a+BM,12,'F2 B2 E3',96); n('tim',a+BM,8,'F1',100); [n('st',a+BM+2+q*1.5,1.5,up('F3',q+q//4),60+2*q) for q in range(10)]; ch('hn',a+IN_,10,'F3 B3 E4',90); n('bd',a+IN_,8,0,90); slide(a+IN_+4,a+G0-2,'F3',24,'vc',70); slide(a+IN_+4,a+G0-2,'F3',24,'vn',62); roll(a+IN_+4,a+G0-2,'F1',40,80)
    g0=a+G0; [n('fl',g0+4+f,d,p,40) for f,d,p in((0,6,'C6'),(7,4,'A5'),(12,8,'F5'))]; ch('acc',g0+4,18,'F4 A4 C5',22); ch('st',g0+26,6,'E3 A#3 C#4 F#4',66); n('bd',g0+26,8,0,76); slide(g0+42,a+BB-4,'F3',11,'vc',42); ch('tr',a+BB+2,CC-BB-4,'E5 F5',30); [n('fl',a+BB+20+f,d,p,34) for f,d,p in((0,6,'C6'),(7,4,'A5'),(12,8,'F5'))]; n('tri',a+BB+56,18,0,50); n('gl',a+BB+56,18,'C7',44); [n('tim',a+CC-26+q*2,2,'F1',20+3*q) for q in range(13)]
    ch('st',a+CC,4,'F4 A4 C5 F5',90); n('cym',a+CC,16,0,70); [n('st',a+CC+1+q*.9,1,up('F6',-q*2),66) for q in range(12)]; [n('fl',a+CC+16+f,d,p,34) for f,d,p in((0,5,'C6'),(6,4,'A5'))]
    [n('st',a+WH+q*.9,1,up('C4',q*2),78) for q in range(10)]; ch('tp',a+WH+9,14,'F4 A4 C5 F5',92); ch('hn',a+WH+9,20,'F3 A3 C4',84); ch('tb',a+WH+9,20,'F2 C3',84); n('cym',a+WH+9,30,0,86); n('tim',a+WH+9,6,'F2',90); [n('vib',a+WH+14+q*4.2,4,('F5','E5')[q%2],54-q*2.4) for q in range(13)]; [n('st',a+WH+22+q*1.5,1.5,up('F4',q),46+1.6*q) for q in range(30)]
    a=A['d4']; HT,RUN=52,150; [n('st',a+q*1.5,1.5,up('F3',q//2),60+1.4*q) for q in range(34)]; [n('tb',a+4+q*12,10,p,60+5*q) for q,p in enumerate(('E3','F3','F#3','G3'))]; ch('tb',a+HT,20,'F1 F2 C3 F3',112); ch('tp',a+HT,16,'F4 A4 C5 F5',100); ch('hn',a+HT,20,'F3 A3 C4',96); n('cym',a+HT,30,0,96); n('tim',a+HT,8,'F1',112); n('bd',a+HT,8,0,110)
    [n(('xy','pz','mar','xy')[q%4],a+HT+10+q*6,4,up('F6',-(q*3)%19-q),58) for q in range(14)]; [n('bn',a+HT+40+q*12,8,p,42) for q,p in enumerate(('C3','A#2','A2','G2'))]; [n('bn',a+RUN+q*6,4,p,48) for q,p in enumerate('C3 F3 E3 F3 C3 F3 E3 F3 A3 G3'.split())]; [n('hp',a+RUN+26+q*4,18,p,46) for q,p in enumerate('F3 C4 F4 A4 C5 F5 A5 C6 F6'.split())]; ch('sl',a+RUN+22,88,'F3 A3 C4 F4 A4',36); ask(a+RUN+56,58,.9)
    # ------------------------------------------------------------ doubles
    a=A['d5']; ld(a+12-13,13.,(('cl',0),('vn',12)),58,0,11,low='pzb',ac='acc',vc=42,pad='sl',f1=a+148); [n('gl',a+12+13*q,8,('C6','A5','F5')[q%3],36) for q in range(10)]
    for s0,q0 in((150,12),(196,15),(242,18),(298,21)): ld(a+s0,13.,(('cl',0),('vn',12),('ob',0)),58,q0,q0+3.4,low='pzb',ac='acc',vc=42,pad='sl',f1=a+s0+45)
    a6=a+344; [n('vn',a6+4+q*12,12,p,42) for q,p in enumerate(('C5','D5'))]; ding(a6+30,56,'F5'); ch('sl',a6+30,34,'F3 A3 C4',30)
    [(n('vn',a6+62+f,d,p,66),n('ob',a6+62+f,d,p,52),n('vc',a6+62+f,d,up(p,-12),52)) for f,d,p in((0,14,'F5'),(14,6,'E5'),(20,6,'F5'),(26,26,'A5'),(52,8,'G5'),(60,8,'F5'),(68,10,'C6'),(78,30,'A5'))]; [n('hp',a6+62+q*3.3,16,('F3 C4 F4 A4 C5 F5 A5 C6 A5 F5 C5 A4'.split())[q%12],46) for q in range(33)]; ch('sl',a6+62,36,'F3 A3 C4 F4',44); ch('sl',a6+98,20,'A#3 D4 F4',44); ch('sl',a6+118,54,'F3 A3 C4 F4 A4',44); n('gl',a6+98,20,'C6',50); n('cym',a6+98,24,0,34)
    # ------------------------------------------------------------ goodbye
    a=A['e1']; EG,BD,GO,TU,MO_,WV,DN,AL,OP,OUT_,FLY=26,62,104,156,178,208,250,300,372,398,432; ld(a+2,12.,(('cl',0),),44,0,8,low='pzb',ac='hp',vc=32,pad='sl',f1=a+GO-2); n('gl',a+EG+2,14,'C6',44); [n('pz',a+GO+4+q*9,4,('F3','C3')[q%2],40) for q in range(6)]; n('hn',a+MO_+6,5,'F3',50); n('hn',a+MO_+12,5,'C4',52)                      # four notes. he stops at two
    ch('sl',a+WV,80,'F3 A3 C4 F4',30); [n('hp',a+WV+4+q*5,18,p,40) for q,p in enumerate('F4 A4 C5 F5 A5'.split())]; [(n('vc',a+DN+4+f*13.,d*12.4,up(p,-12),46)) for f,d,p in LT if f<9]; ch('sl',a+DN+30,90,'F3 A3 C4',24); n('cl',a+OP-10,10,'E4',30)
    n('cel',a+OUT_,40,'C6',52); n('gl',a+OUT_,40,'C7',30); [n('hp',a+FLY+4+q*6,20,p,30-q*1.4) for q,p in enumerate('C6 A5 F5 C6 A5 F5 C6 A5'.split())]; n('vc',a+FLY+98,20,'A3',34); n('vc',a+FLY+118,20,'G3',30)
    a=A['e2']; TK,LK,PN,TS,HT=112,150,196,246,268; n('bcl',a+16,24,'F3',34); [n('hp',a+60+q*7,20,p,28+q) for q,p in enumerate('A5 F5 C6 A5 F5 C6'.split())]; n('cel',a+TK,40,'C6',56); n('gl',a+TK,40,'C7',34); ch('sl',a+TK+10,80,'F4 A4 C5',26); [n('cl',a+LK+4+q*9,8,p,40) for q,p in enumerate(('A4','C5'))]; n('cl',a+LK+24,18,'F5',40); [n('pz',a+PN+q*6,4,p,42) for q,p in enumerate(('C4','F4'))]; n('pz',a+PN+30,4,'A4',44); ch('tr',a+TS-14,34,'C4 E4 A#4',30); [n('st',a+HT-9+q*1.5,1.5,up('C5',q),36+2*q) for q in range(6)]
    ch('pz',a+HT,5,'F3 A3 C4 F4',58); n('cel',a+HT,40,'F5',60); n('gl',a+HT,40,'F6',40); [n('hp',a+HT+6+q*6,20,p,42) for q,p in enumerate('F5 A5 C6 F6 A6 C7'.split())]; ch('sl',a+HT+4,56,'F3 A3 C4 F4',30)
    a=A['e3']; TK,UPP,RUN,HT,A_,B_=34,60,112,158,188,330; [n('hp',a+4+q*6,18,p,32) for q,p in enumerate('F6 C6 A5 F5'.split())]; n('cel',a+TK,40,'F5',58); n('gl',a+TK,40,'F6',42); n('bn',a+TK+8,12,'F2',30); ch('sl',a+UPP,60,'F3 A3 C4 F4',32); [(n('ob',a+UPP+6+f,d,p,44),n('vn',a+UPP+6+f,d,p,38)) for f,d,p in((0,10,'C5'),(10,10,'F5'),(20,22,'A5'))]; [n('pz',a+RUN+q*5,4,p,46) for q,p in enumerate('C4 D4 E4 F4 G4 A4 A#4'.split())]; n('cel',a+HT,40,'C6',62); n('gl',a+HT,40,'C7',44); ch('pz',a+HT,5,'C4 E4 G4 A#4',50)
    ld(a+A_,12.,(('cl',0),('vn',12)),54,0,24,low='pzb',ac='hp',vc=36,pad='sl'); [(n('cel',a+A_+36*q,30,('F5','C6')[(q+0)%2],44),n('gl',a+A_+36*q,30,('F6','C7')[q%2],28)) for q in range(10)]; ld(a+A_+288,12.,(('hn',0),('cl',12)),46,18,24,low='pzb',ac='hp',vc=34,pad='sl',f1=a+560); n('cel',a+542,30,'F6',44); n('gl',a+546,30,'F7',30)
    b.c.ev=[v for v in b.c.ev if v[1]<N/24.+1.5]
    from snd2d import Cue,save_music
    import soundfile as sf,numpy as np
    CUTS=[0,A['a3'],A['b1'],A['b4'],A['c2'],A['c4'],A['d1'],A['d3'],A['d5'],A['e2'],N]; PCS=[]
    for q,(f0,f1) in enumerate(zip(CUTS,CUTS[1:])):
        out=E+'ec_m%d.wav'%q; PCS.append((f0,f1,out)); pid=os.fork()
        if pid==0:
            c=Cue('ec%d'%q,(f1-f0)/24.); c.ev=[(i,t-f0/24.,d,p,v) for i,t,d,p,v in b.c.ev if f0/24.-.06<=t<f1/24.-.06 or (q==0 and t<0)]; save_music(c,out,tail=3.); os._exit(0)
        assert os.waitpid(pid,0)[1]==0,'piece %d'%q
    y=None
    for f0,f1,out in PCS:
        x,sr=sf.read(out,dtype='float32',always_2d=True)
        if y is None: y=np.zeros((int((N/24.+3.)*sr)+sr,2),np.float32)
        o_=int(f0/24.*sr); m=min(len(x),len(y)-o_); y[o_:o_+m]+=x[:m]; os.remove(out)
    sf.write(E+'ec_music.wav',y[:int((N/24.+1.)*sr)],sr)
from snd_sk import out32
i0=src.index("def mix():"); i1=src.index("    # ---- the van"); HEAD=src[i0:i1].replace("Kit('wm',N)","Kit('ec',N)")
BODY="""
    import glob as _g; [F.d.__setitem__(os.path.basename(q)[:-5],[q]) for q in _g.glob('/home/claude/show/sfx/ton/*.flac')+_g.glob('/home/claude/show/sfx/ec/*.flac')]
    def walk(f0,f1,st=9.,db=-15,r=1.,pan=0.): [step(f0+q*st,db-(q%2)*1.5,r*(1.,.93)[q%2],pan) for q in range(int((f1-f0)/st))]
    def cp(f,db=-12,pan=0.,r=1.): P(f,IM+'impactGlass_light_00%d'%g.randrange(1,4),db,1.25*r,pan)
    F.d['cloth']=F.d['clothing_movement']; F.d['bonk_coconut_01']=['/home/claude/show/sfx/bonk_coconut_01.wav']; F.d['night']=['/home/claude/show/sfx/esc/'+q for q in ()] or F.d['bird']
    pc=[0]
    def pok(f,db=-3,pan=0.,r=1.): F(f,'pok%d'%(pc[0]%4),db,r*g.uniform(.97,1.03),pan); P(f,IM+'impactWood_medium_00%d'%g.randrange(5),db-9,1.5*r,pan); pc[0]+=1
    air=lambda f,db=-10,r=1.4,pan=0.,c=9:F(f,'whoosh',db,r,pan,cut=c)
    him=lambda f,db=-4,pan=-.1,cut=30,r=.80:F(f,'cow2',db-3.,r*1.12,pan,cut=max(cut,26),fo=.2)
    far=lambda f,nm,db=-20,r=1.,pan=.5,cut=30:F(f,nm,db,r,pan,cut=cut,room=1.4)
    def bk(f,db=-6,pan=0.,q=1,r=1.): F(f,'bark_0%d'%q,db,r,pan,cut=10)
    crk=lambda f0,f1,db=-26:F(f0,'night' if 'night' in F.d else 'bird',db,1.,0,cut=f1-f0,loop=1,fi=.3,fo=.4,room=0)
    # ---- every morning
    a=A['a1']; walk(a,a+54,9,-13,1.); F(a+2,'door_close',-13,1.,-.4,cut=14); F(a+34,'gasp_04',-13,.7,-.1,cut=16,fi=.05,fo=.3); F(a+60,'gasp_04',-9,.62,-.1,cut=30,fi=.1,fo=.3); [F(a+f,'bird',-19,r_,p_,cut=24) for f,r_,p_ in((10,1.,.5),(80,1.2,-.5),(262,1.1,.5))]; F(a+116,'gasp',-7,.6,-.1,cut=40,fi=.2,fo=.05); F(a+134,'bubble',-17,1.,.3,cut=60,loop=1,fi=.3,fo=.3); him(a+176,1,-.1,44); F(a+193,'plop' if 'plop' in F.d else 'drip_01',-9,1.,.3); air(a+210,-7,.9,.2,24)
    a=A['a1b']; F(a,'wind',-25,1.1,0,cut=226,loop=1,fi=.4,fo=.5,room=0); pok(a+92,-12,.3,1.); far(a+98,'cow5',-15,1.,.3,34); air(a+196,-9,1.,-.4,16)
    a=A['a1c']; HT=74; [step(a+4+q*9,-15,1.2,-.2) for q in range(8)]; F(a,'bubble',-17,1.,.2,cut=80,loop=1,fi=.1,fo=.3); F(a+20,'bird',-20,1.1,.5,cut=24); air(a+HT-9,-9,1.1,0,9); F(a+HT,'squish',-4,.7,-.1,cut=10); F(a+HT,'thud',-9,1.2,-.1); him(a+HT+2,-9,-.1,20,.95); cp(a+HT+18,-8,.2); F(a+HT+34,'gulp',-6,.8,-.1,cut=10); [cp(a+HT+60+q*9,-13,.2,1.2) for q in range(4)]; F(a+HT+78,'crunch_05',-12,1.4,.2,cut=5); [F(a+HT+92+q*22,'chew',-17,1.3,.3,cut=6) for q in range(3)]
    a=A['a2']
    for q,(s0,bb,ht) in enumerate(((0,14,58),(88,10,48),(162,8,38))): him(a+s0+bb,-2,-.1,24,.82+.05*q); air(a+s0+bb+10,-11,1.1,.2,12); pok(a+s0+(bb+ht)//2,-17,.3); far(a+s0+(bb+ht)//2+2,'cow5',-20,1.05,.3,16); F(a+s0+ht,'squish',-6,.8+.1*q,-.1,cut=8); F(a+s0+ht,'thud',-11,1.3,-.1); cp(a+s0+ht+13,-9,.2)
    F(a+88,'rain',-15,1.,0,cut=74,loop=1,fi=.02,fo=.03,room=0)
    a=A['a3']; B_,HT,TH=22,70,326; him(a+B_,-1,-.1,40); F(a+B_+4,'drip_01',-10,1.,.3); air(a+B_+16,-9,.9,.2,24); F(a+B_+8,'bubble',-18,1.,.2,cut=TH-60-B_,loop=1,fi=.3,fo=.3); [F(a+f,'bird',-23,r_,p_,cut=24) for f,r_,p_ in((96,1.,.5),(170,1.2,-.5))]; F(a+HT+60,'wind',-21,1.,0,cut=200,loop=1,fi=.5,fo=.5,room=0); [F(a+HT+100+q*50,'creak',-15,.9-.08*q,-.2,cut=14) for q in range(3)]; clack(a+TH-34,-12,.2,1.2); air(a+TH,-8,1.6,.2,10); F(a+TH+13,'wood_break',0,1.1,.2,cut=12); F(a+TH+20,'thud',4,.7,.2,room=.5); F(a+TH+20,'boom_03',-6,1.2,.2,cut=20); F(a+TH+22,'land_in_dirt',-3,1.,.2)
    a=A['a3b']; F(a+22,'gasp',-7,.6,-.1,cut=40,fi=.2,fo=.05); F(a+96,'gasp',-7,.7,-.1,cut=14,fi=.1,fo=.05); [F(a+116+q*4,'flap',-21,1.6,-.1,cut=3) for q in range(6)]; glide(a+158,-9,.2); F(a+168,'squish',-9,1.2,.1,cut=8); P(a+186,RP+'metalLatch',-7,1.3,.1); [step(a+252+q*9,-24,1.6,.1) for q in range(0)]
    # ---- nobody
    a=A['a4']; F(a+1,'ket1',-6,1.,-.1,cut=43); air(a+34,-12,1.3,.3,14); a1_=a+86; F(a1_+9,'crow1',-3,1.,.1,cut=34); a2_=a+174; [bk(a2_+h,-3,.1,1+q) for q,h in enumerate((8,18,28))]; a3_=a+260; F(a3_+9,'bel1',-3,.92,0,cut=40,fo=.8); a4_=a+336; [F(a4_+f,'bird',-22,r_,p_,cut=20) for f,r_,p_ in((6,1.2,.4),)]; F(a4_+34,'gasp',-15,1.1,-.1,cut=6); F(a4_+44,'gasp_03',-14,1.1,-.1,cut=16); P(a4_+144,RP+'metalLatch',-14,1.4,0)
    a=A['a5']; F(a,'wind',-22,.9,0,cut=196,loop=1,fi=.4,fo=.5,room=0); cloth(a+150,-12)
    a=A['b1']; F(a,'wind',-19,1.,0,cut=132,loop=1,fi=.3,fo=.3,room=0); F(a+300,'wind',-20,1.,0,cut=92,loop=1,fi=1.,fo=.3,room=0)
    # ---- up there
    a=A['b2']; F(a,'wind',-19,1.1,0,cut=310,loop=1,fi=.1,fo=.3,room=0); [step(a+18+q*7,-14,.9,-.3) for q in range(6)]; [F(a+80+q*6,('pop_03','drip_02','squish','glass_05')[q%4],-20,1.2+.1*(q%5),(q%5-2)*.2,cut=6) for q in range(20)]; [F(a+f,'snore_0%d'%q,db,1.05,.35,cut=40,fi=.1,fo=.2) for f,q,db in((96,2,-17),(144,3,-12),(192,2,-7),(240,3,-6),(288,2,-7))]
    a=A['b3']; FND,EAT,GLP,BC,SEC=62,112,136,186,262; [F(a+4+q*5,('pop_03','squish','drip_02','pop_05','slap')[q%5],-11,1.1+.1*(q%4),(-.2,.2)[q%2],cut=6) for q in range(11)]; F(a+FND+22,'squish',-9,.7,0,cut=12); F(a+FND+30,'laugh_03',-15,.8,0,cut=16); F(a+EAT+18,'gulp',-2,.75,0,cut=12); F(a+EAT+30,'burp_02',-11,1.,0,cut=10); F(a+GLP+28,'gasp',-7,.6,0,cut=22,fi=.2,fo=.05); him(a+BC,2,0,46); air(a+BC+18,-6,.9,-.4,24); F(a+BC+46,'slap',-9,1.,0,cut=5); glide(a+SEC+2,-12,-.1); air(a+SEC+18,-12,1.4,0,8); F(a+SEC+28,'gulp',-3,.85,0,cut=12); F(a+SEC+33,'slap',-5,.9,0,cut=6); F(a,'wind',-24,1.1,0,cut=348,loop=1,fi=.1,fo=.3,room=0)
    a=A['b4']; ARM,BK,LOOK,BND,RCK,SIT=44,84,136,186,246,300; F(a+4,'snort_01',-13,1.1,.2,cut=10); F(a+ARM+4,'cough_04',-13,1.3,.2,cut=10); [clack(a+ARM+10+q*9,-17,.2,1.3) for q in range(2)]; far(a+BK+2,'bark_04',-15,1.,-.4,8); air(a+BK+10,-9,1.4,-.2,8); F(a+BK+18,'thud',-6,1.4,.2); bk(a+BK+18,-6,.2,4,1.1); F(a+BK+32,'squish',-13,1.3,.2,cut=6); F(a+BND+3,'rubber_wobble' if 0 else 'creak',-10,1.6,0,cut=14); F(a+BND+18,'slap',1,.9,0,cut=8); F(a+BND+18,'boing_04',-5,1.1,0,cut=26); air(a+RCK+2,-12,1.3,.1,8); pok(a+RCK+24,-9,0,.8); walk(a+SIT+20,a+SIT+52,9,-12,1.,-.1); F(a+SIT+16,'chair_squeak',-8,.9,.4,cut=12); far(a+SIT+60,'bird',-20,.8,-.5,24); F(a+396,'gasp',-13,1.3,.4,cut=6)
    # ---- work
    a=A['c1']; H1,H2,H3=50,104,160
    for q,h in enumerate((H1,H2,H3)): far(a+h-26,'bark_0%d'%(1+q),-15,1.,-.6,8); air(a+h-8,-6,1.3,-.2,9)
    F(a+H1,'slap',0,.95,0,cut=8); bk(a+H1,-6,0,1); F(a+H1+28,'pop_05',-12,.8,0); clack(a+H2,-2,0,.9); bk(a+H2,-7,.1,2); F(a+H2+3,'boing_02',-10,1.3,.1,cut=16); pok(a+H3,5,-.1,.9); F(a+H3,'slap',-7,1.2,-.1,cut=5); air(a+H3+2,-3,1.,-.4,20); far(a+H3+6,'bark_03',-9,1.,-.5,8); far(a+H3+52,'bark_03',-20,1.,-.7,8)
    a=A['c1b']; HT=44; air(a+HT-9,-8,1.4,.4,9); F(a+HT,'pop',-4,.9,0); F(a+HT+1,'gulp',-7,1.2,0,cut=8); [bk(a+HT+f,-2,.1,q+1) for q,f in enumerate((24,40,56))]; [F(a+HT+30+q*5,'step',-19,1.5,0,cut=3) for q in range(8)]; F(a,'bird',-21,1.1,-.5,cut=24)
    a=A['c2']; far(a+4,'bel1',-15,1.,-.5,24); air(a+24,-8,.8,-.2,10); F(a+30,'bel1',-1,.8,0,cut=66,fo=.7); [F(a+34+q*10.13,'whoosh',-12,.9,(-.3,.3)[q%2],cut=10) for q in range(6)]; F(a+96,'gasp',-9,.8,0,cut=6); air(a+96,-2,.8,-.3,18); far(a+130,'bel1',-15,1.1,-.6,20)
    a9=a+132; F(a9+1,'ket1',-8,1.05,-.2,cut=70,fo=.3); [F(a9+22+q*5,'whoosh',-14,1.6+.05*q,(-.3,.3)[q%2],cut=6) for q in range(12)]; clack(a9+27,-9,.2,.8); F(a9+84,'metal_spinning',-7,1.2,0,cut=28,fi=.1,fo=.2); [F(a9+86+q*3,'whoosh',-9,1.5,(-.4,.4)[q%2],cut=5) for q in range(9)]; [step(a9+114+q*9,-13,.9,(-.2,.2)[q%2]) for q in range(3)]
    a9=a+276; Hs=[26+q*18 for q in range(3)]+[78+q*11 for q in range(6)]; [(pok(a9+h,1,-.1),F(a9+h+1,'cuc%d'%(1+q%2),-5,1.,-.2)) for q,h in enumerate(Hs)]; air(a9+142,-9,1.1,0,8)
    a=A['c3']; [ (air(a+h-8,-8,1.2,-.2,8),pok(a+h,r_,0,s_)) for h,r_,s_ in((30,5,.8),(84,3,1.),(192,1,1.1),(216,1,1.1))]; F(a+13,'whoosh',-9,.8,0,cut=12); F(a+31,'cow2',-6,1.05,-.2,cut=22); F(a+85,'crow2',-7,1.15,-.2,cut=22); clack(a+140,2,0,.8); F(a+140,'bonk_coconut_01' if 'bonk_coconut_01' in F.d else 'thud',-1,1.,0); F(a+141,'whi2',-6,1.,-.2); F(a+192,'sneeze_03',-6,1.1,-.1,cut=14); bk(a+216,-7,-.1,3); F(a+176,'chair_squeak',-10,1.,.1,cut=8); [pok(a+238+q*3.3,-4,(q%5-2)*.2,(1.,1.12,1.26,.94,1.05)[q%5]) for q in range(19)]; F(a+236,'whoosh',-6,1.,0,cut=64,loop=1,fi=.1,fo=.1); [F(a+306+q*5.24,'slap',-9,1.1,.4,cut=4) for q in range(5)]
    a=A['c4']; T=((0,'bel1',30,-3,1.,34),(66,None,0,0,0,0),(128,None,0,0,0,0),(196,'cow2',26,-1,.95,40),(268,'whi1',30,-4,1.,30)); [ (air(a+s0+8,-10,1.4,.4,8),F(a+s0+16,'gulp',-9,1.2,0,cut=8)) for s0,*_ in T]; [F(a+s0+h,nm,db,r_,0,cut=c9,fo=.2) for s0,nm,h,db,r_,c9 in T if nm]; [bk(a+66+h,-2,p_,q+1,.9) for q,(h,p_) in enumerate(((24,.1),(32,-.1),(42,.1)))]; F(a+128+30,'cuc1',-1,1.,0); F(a+128+40,'cuc2',-1,1.,0); [F(a+196+q*9,'hiss_02',-17,1.3,0,cut=5) for q in range(8)]; [F(a+268+38+q*7,'hiss_02',-13,1.2+.05*q,0,cut=5) for q in range(3)]
    a5_=a+334; air(a5_+17,-10,1.4,.4,9); F(a5_+26,'gulp',-9,1.1,-.1,cut=8); F(a5_+50,'gasp',-13,1.1,-.1,cut=6); F(a5_+56,'crow1',3,.92,-.1,cut=34); F(a5_+58,'hen_02',-4,1.2,.2,cut=20); F(a5_+60,'flap',-6,1.1,.2,cut=16); F(a5_+76,'slap',-9,1.2,-.1,cut=5)
    a=A['c5']; [pok(a+h,-2,.1) for h in(12,34,56,78)]; P(a+14,RP+'metalClick',-13,1.4,-.3); F(a+66,'slide',-12,1.,-.2,cut=22) if 'slide' in F.d else F(a+66,'squish',-9,1.6,-.2,cut=20); F(a+90,'squish',-6,1.1,-.1,cut=8); F(a+92,'chair_squeak',-14,1.1,.4,cut=8); Kd=('bark_01','bel1','crow2','cow2','cuc1',None,'whi2','sneeze_03','ket1','bark_03')
    for q,nm in enumerate(Kd): f=a+126+17*q; cp(f,-6,-.1,1.35); air(f+1,-15,1.8,-.3,8); nm and far(f+5,nm,-17,1.,-.6,11)
    F(a+322,'thunder_03',-13,.8,-.5,cut=34,fi=.3,fo=.2); F(a+316,'wind',-15,.9,0,cut=40,loop=1,fi=.3,fo=.05,room=0)
    # ---- thunder
    a=A['d1']; FL_,BM,HT,CR=84,176,220,236; F(a,'wind',-17,.9,0,cut=420,loop=1,fi=.05,fo=.3,room=0); F(a+30,'thunder_03',-13,.8,-.4,cut=50,fi=.2,fo=.3); F(a+FL_,'hiss_04',-5,1.6,-.3,cut=6); clack(a+FL_,-9,-.3,2.); F(a+FL_+6,'whoosh',-12,1.2,.3,cut=8); F(a+FL_+16,'metal_hit',-15,1.4,.3,cut=6); [P(a+FL_+26+q*3.4,RP+'metalClick',-22,1.8,.3) for q in range(18)]; F(a+BM,'thunder_01',2,1.,-.4,cut=60,fo=.5); F(a+BM+4,'rumble',-2,1.,-.2,cut=44,fi=.3,fo=.05,loop=1); pok(a+HT-1,-2,0,.7); F(a+HT,'thunder_02',5,.9,0,cut=60,fo=.6); F(a+HT,'boom_02',2,.8,0,cut=24); F(a+HT+1,'wood_break',-1,.9,0,cut=10); F(a+CR,'boom_05',5,.8,.3,cut=40); F(a+CR,'crashing_through_debris',3,.9,.3,cut=46,fo=.3); [clack(a+CR+18+q*6,-9-q,.3,.7) for q in range(8)]; [step(a+306+q*10,-9,.8,.2) for q in range(4)]; F(a+340,'gasp',-13,.7,.1,cut=12)
    a=A['d2']; FL_,BM,LK,PUL=22,84,118,184; F(a,'wind',-17,.95,0,cut=300,loop=1,fi=.05,fo=.05,room=0); F(a+FL_,'hiss_04',-5,1.6,-.3,cut=6); F(a+BM,'thunder_02',2,1.05,-.1,cut=64,fo=.5); F(a+BM+2,'whoosh',-2,.6,0,cut=30); [P(a+LK+q*3.4,RP+'metalClick',-22,1.8,.3) for q in range(9)]; F(a+LK+36,'metal_hit',-13,1.2,.3,cut=8); walk(a+LK+32,a+PUL,7,-9,1.); walk(a+LK+36,a+PUL,6.3,-13,1.4,.1); F(a+PUL-2,'metal_hit',-9,.9,-.2,cut=8); [F(a+PUL+6+q*8,'creak',-7,1.+.15*q,-.2,cut=9) for q in range(3)]; F(a+PUL+30,'metal_latch',-3,1.,-.2); F(a+PUL+32,'pok1',-9,.7,-.2)
    a=A['d3']; FL_,BM,IN_,G0,BB,CC,WH=8,28,44,96,206,300,334; F(a,'wind',-17,.95,0,cut=96,loop=1,fi=.05,fo=.02,room=0); F(a+FL_,'hiss_04',-5,1.6,-.3,cut=6); F(a+BM,'thunder_01',3,1.,-.4,cut=50,fo=.4); F(a+IN_,'boom_04',1,1.,-.1,cut=20); F(a+IN_,'pok0',0,.5,0); F(a+IN_+4,'creak',-3,.6,0,cut=16); F(a+IN_+18,'creak',-2,.75,.1,cut=16); F(a+IN_+32,'creak',-1,.95,.3,cut=18); F(a+IN_+4,'metal_sliding',-7,.7,0,cut=46,fi=.2,fo=.1); F(a+IN_+6,'rumble',-6,1.,0,cut=44,loop=1,fi=.2,fo=.05)
    g0=a+G0; [F(g0+f,'bird',-15,r_,p_,cut=22) for f,r_,p_ in((2,1.,.4),(132,1.1,-.4),(168,1.2,.4))]; [F(g0+4+q*10,'chew',-15,1.2,.2,cut=5) for q in range(3)]; [clack(g0+12+q*4,-13+2*q,-.3,.8) for q in range(4)]; F(g0+26,'crashing_through_debris',0,1.,-.3,cut=24,fo=.3); F(g0+26,'boom_03',-3,1.,-.3,cut=16); [F(g0+46+q*16,'creak',-9,.8+.12*q,-.1,cut=14) for q in range(4)]; [F(a+BB+4+q*18,'creak',-15,1.7+.1*(q%2),-.1,cut=9) for q in range(5)]; [F(a+BB+12+q*10,'chew',-15,1.2,.2,cut=5) for q in range(4)]; cp(a+BB+56,-9,.1,1.3); F(a+BB+64,'goa2',-15,1.25,.3,cut=16)
    F(a+CC,'pok0',3,.6,-.2); F(a+CC,'whoosh',2,1.,-.3,cut=12); F(a+CC+1,'thunder_04',-9,1.2,-.4,cut=16); F(a+CC+18,'goa1',-7,1.15,.2,cut=15); F(a+WH,'whoosh',2,.8,.3,cut=12); F(a+WH+9,'pok1',5,.45,0); F(a+WH+9,'boing_04',-2,.7,0,cut=40); F(a+WH+9,'boom_02',1,1.,0,cut=20); F(a+WH+10,'thunder_02',-1,1.1,-.4,cut=50,fo=.5); [F(a+WH+20+q*8,'creak',-11-q,1.4,-.1,cut=6) for q in range(5)]; F(a+WH,'wind',-13,.95,0,cut=70,loop=1,fi=.05,fo=.05,room=0)
    a=A['d4']; HT,RUN=52,150; F(a,'rumble',-6,1.,-.4,cut=52,loop=1,fi=.1,fo=.05); F(a+4,'wind',-10,.9,-.2,cut=48,fi=.2,fo=.05,room=0); F(a+16,'gasp',-11,.5,.2,cut=10); F(a+HT,'thunder_01',5,.95,.1,cut=80,fo=.6); F(a+HT,'thunder_05',3,.9,0,cut=60,fo=.5); F(a+HT,'boom_05',3,.9,.1,cut=26); F(a+HT+6,'rain',-9,1.05,0,cut=130,loop=1,fi=.1,fo=.6,room=0); [F(a+HT+30+q*6,('clang_03','drip_02','glass_05','cloth','drip_04','clang_05','clang_03','glass_07','drip_01','squish','glass_03','clang_08','drip_03','glass_02')[q],-13,1.1+.05*(q%4),(-.3,.3,0)[q%3],cut=10) for q in range(14)]; [F(a+RUN+q*12,'whoosh',-15,1.2,.4,cut=8) for q in range(5)]; [F(a+f,'bird',-16,r_,p_,cut=24) for f,r_,p_ in((RUN+50,1.,-.4),(RUN+80,1.2,.4))]
    # ---- doubles
    a=A['d5']; Kd=('cuc1','crow2','bark_01','cow2','bel1',None,'whi2','sneeze_03','bark_03','ket1')
    for q,nm in enumerate(Kd): f=a+12+13*q; pok(f,-1,(.2,-.2)[q%2],(.9,1.1)[q%2]); nm and far(f+5,nm,-19,1.,-.6,10)
    for s0,nm,h,db,c9 in((150,'bark_01',22,-2,10),(196,'bel1',22,-4,24),(242,'whi1',18,-6,28),(298,'crow1',22,-4,26)): F(a+s0+14,'gulp',-12,1.2,0,cut=7); F(a+s0+h,nm,db,1.,0,cut=c9,fo=.2)
    bk(a+150+34,-3,.1,2); [F(a+242+q*9,'hiss_02',-17,1.3,0,cut=5) for q in range(6)]; a6=a+344; F(a6+30,'gulp',-12,1.1,-.1,cut=7); F(a6+60,'gasp_03',-13,1.1,-.1,cut=14); F(a6+100,'cloth',-9,1.,0,cut=8); F(a6+104,'hen_03',-15,1.3,.1,cut=12)
    # ---- goodbye
    a=A['e1']; EG,BD,GO,TU,MO_,WV,DN,AL,OP,OUT_,FLY=26,62,104,156,178,208,250,300,372,398,432; F(a,'wind',-22,1.,0,cut=560,loop=1,fi=.1,fo=.4,room=0); cp(a+EG+2,-9,.1); F(a+BD-4,'slap',-13,1.3,-.1,cut=4); cloth(a+BD+8,-13); walk(a+GO,a+TU,9,-11,1.,-.2); [step(a+TU+2+q*6,-13,.9,-.4) for q in range(3)]; F(a+MO_+5,'gasp',-13,.7,-.4,cut=6); him(a+MO_+7,-13,-.4,8); F(a+MO_+16,'slap',-9,1.,-.4,cut=5); [step(a+DN+q*9,-15-q,.9,-.5) for q in range(6)]; walk(a+AL,a+AL+34,9,-15,1.4,.0); F(a+OP-8,'gasp',-13,1.4,0,cut=10,fi=.05,fo=.1); F(a+OUT_,'snort_02' if 0 else 'cuc1',-17,1.9,0); F(a+FLY+2,'whoosh',-18,1.7,-.3,cut=16); F(a+FLY+104,'gasp_04',-15,1.3,0,cut=20,fi=.1,fo=.3)
    a=A['e2']; TK,LK,PN,TS,HT=112,150,196,246,268; F(a+14,'gasp_04',-8,.55,-.1,cut=34,fi=.1,fo=.3); F(a,'wind',-25,.9,0,cut=330,loop=1,fi=.2,fo=.3,room=0); F(a+TK-12,'whoosh',-18,1.8,.2,cut=10); F(a+TK,'cuc1',-15,1.9,0); cp(a+TK,-15,0,1.5); F(a+TK+4,'gasp',-13,.8,-.1,cut=8); P(a+PN+28,IM+'impactPlate_light_001' if os.path.exists(GS_+IM+'impactPlate_light_001.mp3') else IM+'impactMetal_light_001',-11,.8,.1); air(a+TS-6,-14,1.3,0,8); air(a+HT-6,-8,1.1,0,8); P(a+HT,IM+'impactMetal_medium_001',-5,.9,.1); pok(a+HT,-7,.1,1.2); F(a+HT+2,'cuc1',-13,1.9,.2); F(a+HT+3,'whoosh',-13,1.5,.3,cut=18)
    a=A['e3']; TK,UPP,RUN,HT,A_,B_=34,60,112,158,188,330; F(a,'wind',-24,1.,0,cut=188,loop=1,fi=.1,fo=.1,room=0); F(a+2,'snore_02',-14,1.1,.3,cut=28,fi=.1,fo=.1); cp(a+TK,-5,.2,1.2); F(a+TK+1,'cuc1',-15,1.9,.1); F(a+UPP,'cloth',-11,1.,.2,cut=8); F(a+UPP+4,'gasp',-9,1.4,.1,cut=8); [step(a+RUN+q*6.3,-12,1.4,.1) for q in range(6)]; pok(a+HT,2,-.1); F(a+HT+2,'cuc1',-14,1.9,-.2)
    for q in range(10):
        f=a+A_+36*q
        if q%2==0: pok(f,-17,.5,1.2); f and F(f,'cuc1',-23,1.9,.5)
        else: P(f,IM+'impactMetal_medium_001',-9 if q>3 else -13,.9,-.1); pok(f,-11,-.1,1.2); F(f+1,'cuc1',-19,1.9,0)
    cp(a+B_+110+16,-9,.2); F(a+B_+110+54,'crunch_05',-13,1.4,.2,cut=5); [F(a+B_+110+66+q*14,'chew',-19,1.3,.3,cut=6) for q in range(2)]
    G=dict(a1=-20,a1b=-20.5,a1c=-19.5,a2=-18.5,a3=-21,a3b=-22,a4=-20.5,a5=-25,b1=-29,b2=-20,b3=-19.5,b4=-20,c1=-18.5,c1b=-18.5,c2=-18.5,c3=-16.5,c4=-20,c5=-19.5,d1=-18,d2=-18.5,d3=-18,d4=-17,d5=-18,e1=-21,e2=-21.5,e3=-19.5)
    k.fx*=1.45; k.room*=1.45; out32(k,[(x,D[x],G[x]) for x in ORD])
"""
exec(HEAD+BODY)
if __name__=='__main__':
    if 'mix' not in sys.argv: music()
    mix()
