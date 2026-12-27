"""Next Door: a walking tune that goes right. When they go left, at the end, the band plays it backwards (it works both ways: the planet is round)"""
import sys
src=open('/home/claude/show/worm/snd_wm.py').read(); pre=src[:src.index("T=((0,.5,'C5')")].replace('/show/worm/worm_.py','/show/next/next_.py'); exec(pre)
def _s(b,s):
    o=[]; 
    for q in s.split(): p,d=q.split('/'); d=float(d); p!='r' and o.append((b,d,p)); b+=d
    return o
T=_s(0,'G4/.5 C5/.5 E5/1 D5/.5 C5/.5 G4/1  A4/.5 C5/.5 F5/1 E5/.5 D5/.5 C5/1  E5/.5 F5/.5 G5/1 E5/.5 C5/.5 D5/1  D5/.5 E5/.5 D5/.5 B4/.5 C5/2')
T+=_s(16,'A4/1 C5/.5 E5/.5 A5/1 G5/1  F5/1 A4/.5 C5/.5 F5/1 E5/1  D5/.5 F5/.5 A5/1 G5/.5 F5/.5 D5/1  G5/.5 F5/.5 D5/.5 B4/.5 C5/2')
C_=[('C3','G3 C4 E4')]*2+[('F2','A3 C4 F4')]*2+[('C3','G3 C4 E4'),('G2','G3 B3 D4'),('G2','G3 B3 F4'),('C3','G3 C4 E4')]+[('A2','A3 C4 E4')]*2+[('F2','A3 C4 F4')]*2+[('D3','A3 D4 F4'),('G2','G3 B3 F4'),('G2','G3 B3 F4'),('C3','G3 C4 E4')]
RT=sorted((32-p-d,d,q) for p,d,q in T); RC=C_[::-1]
MIN={'E':'D#','A':'G#','B':'B'}
def mn(p): return MIN.get(p[:-1],p[:-1])+p[-1]
def music():
    b=Band('nx',N);n,ch,seq=b.n,b.ch,b.seq
    run=lambda f,notes,st,i='xy',v=60,dv=0,d=None: seq(i,f,st,notes,v,d,dv)
    snare=lambda f0,f1,v0=30,v1=84,st=1.5:[n('sn',f0+q*st,1.4,0,v0+(v1-v0)*q/max(1,int((f1-f0)/st))) for q in range(int((f1-f0)/st))]
    roll=lambda f0,f1,p='D2',v0=30,v1=70:[n('tim',f0+q*2,2.4,p,v0+(v1-v0)*q/max(1,int((f1-f0)/2))) for q in range(int((f1-f0)/2))]
    def go(f0,bt,l,v=56,q0=0,q1=16,mi=0,k=0,low='pzb',ac='gt',vc=40,leg=.9,dr=0,f1=None,pad=None,back=0,three=0,sw=0.):
        """the tune, beats q0 to q1, bt pictures a beat. mi: in the rain. back: they are coming the other way. three: at sea"""
        f1=f1 or f0+(q1-q0)*bt*(1.5 if three else 1)+2*bt; m_=mn if mi else (lambda p:p); w3=lambda p:3*(p//2)+((p%2)*2 if p%2<1 else 1+p%2) if three else p+(sw if abs(p%1-.5)<.01 else 0)
        for p0,d,p in (RT if back else T):
            if q0<=p0<q1:
                F=f0+(w3(p0)-w3(q0))*bt; D_=(w3(p0+d)-w3(p0))*bt
                if F<f1-1.2: [n(i,F,min(D_*leg,f1-F),up(m_(p),k+o_),v-4*z+(4 if (p0*2)%4==0 else 0)) for z,(i,o_) in enumerate(l)]
        for j,(c,p) in enumerate(RC if back else C_):
            c=m_(c); p=' '.join(m_(x) for x in p.split()); F0=f0+(w3(j*2.)-w3(q0))*bt
            if not q0<=j*2<q1: continue
            if pad and F0<f1-3: ch(pad,F0,min((3 if three else 2)*bt*.98,f1-F0),ups(p,k),vc-8)
            if three:
                if F0<f1-1.5: low and n(low,F0,bt*.9,up(c,k),vc+10); [ac and F0+z*bt<f1-1.5 and ch(ac,F0+z*bt,bt*.5,ups(p,k),vc-2) for z in(1,2)]
                continue
            for q in range(2):
                F=F0+q*bt
                if F<f1-1.5:
                    low and n(low,F,bt*.45,up(c,k+(7 if q and c not in('G2','A2') else -5 if q else 0)),vc+8)
                    ac and F+bt*.5<f1-1 and ch(ac,F+bt*.5,bt*.36,ups(p,k),vc)
                    if dr: n('bd',F,3,0,dr) if q==0 else n('sn',F,2,0,dr*.8); n('sn',F+bt*.5,2,0,dr*.45); n('sn',F+bt*.75,1.5,0,dr*.3)
    ding=lambda f,v=70,p='G5':(n('gl',f,24,p,v),n('cel',f,24,up(p,-12),v-16))
    M1=(('pic',12),('cl',0)); M2=(('pic',12),('st',0),('cl',0)); FULL=(('tp',0),('st',12),('pic',12))
    # ------------------------------------------------------------ in a minute
    a=A['a1']; IN,DR,LA,SG,LV,LO=44,92,108,150,196,232; go(a+2,10,(('gt',12),('kal',0)),46,0,4,low='pzb',ac='gt',vc=32,f1=a+IN); run(a+IN+2,'E5 F5 F#5 G5 G#5 A5 A#5 B5 C6 C#6 D6',4,'pz',40,1); ch('tr',a+IN+4,40,'B3 F4',30); n('tu',a+DR,8,'C2',66); n('bd',a+DR,8,0,72)
    [n('bn',a+LA+14+q*7,5,p,42) for q,p in enumerate(('G2','A2','B2','C3'))]; n('pz',a+SG,3,'E5',46); n('pz',a+SG+8,3,'G5',46); n('pz',a+SG+22,4,'C6',50); run(a+LV,'C5 E5 G5 C6 E6',3,'hp',44); go(a+LO+4,11,(('cl',0),),42,0,4,low=None,ac='pz',vc=30,f1=a+LO+50); n('cl',a+LO+58,9,'E4',40); n('cl',a+LO+68,18,'D#4',40); n('pz',a+LO+90,4,'G3',42); n('pz',a+LO+100,4,'C3',44)
    a=A['a2']; UP,DN,UG,PK,WV,SN=26,140,196,216,246,262; n('pz',a+6,4,'G4',40); run(a+UP-4,'C4 E4 G4 C5 E5 G5 C6',2.6,'hp',48); ch('sl',a+UP+14,DN-UP-18,'C4 G4 E5',28); [n('fl',a+f,d,p,42) for f,d,p in((UP+24,8,'G4'),(UP+32,8,'C5'),(UP+40,22,'E5'),(UP+66,8,'D5'),(UP+74,8,'C5'),(UP+82,20,'G4'))]; run(a+DN,'C6 G5 E5 C5 G4 E4',2.4,'hp',46); [n('bn',a+DN+16+q*9,6,p,42) for q,p in enumerate(('C3','B2','A2','G2'))]
    n('pz',a+UG,4,'D5',44); n('pz',a+PK,4,'G4',44); ding(a+WV,46,'E5'); ding(a+WV+9,46,'G5'); n('ob',a+SN+6,8,'E4',42); n('ob',a+SN+15,18,'G4',42); n('pz',a+SN+48,4,'C4',44)
    a=A['a3']; FG,LF,RTT,GO=52,92,128,156; go(a+2,9,(('gt',0),),44,16,21,low='pzb',ac=None,vc=34,f1=a+FG-4); [n('fl',a+FG+q*2,2,('G5','A5')[q%2],34+q*.4) for q in range(17)]; ding(a+LF+4,46,'G5'); ding(a+LF+13,46,'E5'); n('cel',a+LF+22,14,'C5',38); snare(a+RTT-8,a+RTT,30,60); [n('tp',a+RTT+f,d,p,62) for f,d,p in((0,3.5,'G4'),(4,3.5,'G4'),(8,14,'C5'))]; n('tim',a+RTT+8,8,'C3' if 0 else 'G2',56)
    F=a+GO; go(F,9,M1,60,0,32,low='pzb',ac='gt',vc=42,dr=36); 
    F+=288; a4=A['a4']; go(F-4.5,9,M2,58,0,21,low='tu',ac='acc',vc=44,dr=44,pad='sl',f1=A['b1']+4); n('cym',F,24,0,40)
    # ------------------------------------------------------------ official
    a=A['b1']; ST,S1,S2,PG,UPB,GOO,SEE,RT_,S3,BK=46,96,140,128,186,214,262,300,346,380; n('bs',a+ST,8,'G3',58); n('tim',a+ST,8,'G2',56); [ (n('tp',a+ST+10+f,d,p,44),n('tb',a+ST+10+f,d,up(p,-12),42)) for f,d,p in((0,5,'C5'),(7,5,'C5'),(11,5,'C5'),(15,10,'E5'))]; 
    for s_ in(S1,S2,S3): n('bd',a+s_,8,0,92); n('tim',a+s_,8,'G2',72); n('tu',a+s_,6,'C2',72)
    [n('tb',a+S1+12+q*7,4,p,44) for q,p in enumerate(('E3','F3','G3'))]; [n('tp',a+S2+14+f,d,p,46) for f,d,p in((0,5,'E5'),(7,5,'D5'),(14,16,'C5'))]; snare(a+UPB-6,a+UPB+16,24,60); [n('hn',a+UPB+q*4,3.5,p,48) for q,p in enumerate(('G3','C4','E4','G4'))]
    go(a+GOO,9,M1,56,0,5,low='pzb',ac='gt',vc=40,dr=30,f1=a+SEE-2); n('bs',a+SEE,5,'F#4',62); ch('tr',a+SEE+8,24,'C4 F#4',32); [n('bn',a+RT_-6+q*11,7,p,44) for q,p in enumerate(('C3','B2','A#2','A2'))]; go(a+BK-4,9,M1,54,8,13,low='pzb',ac='gt',vc=38,dr=28,f1=A['b2']-1)
    a=A['b2']; TK,PN,SK,SP=96,150,200,366; go(a+2,7.2,(('acc',0),),52,0,32,three=1,low='cb',ac='acc',vc=36,pad='sl',f1=a+SK+4); n('pz',a+TK+14,3,'C6',50); n('pz',a+PN,3,'F#5',54); n('bn',a+PN+10,8,'D#3',42)
    go(a+SK+4,9.4,(('acc',0),('bn',-12)),42,0,14,three=1,mi=1,low='cb',ac='acc',vc=32,f1=a+SP-4); [n('sl',a+SK+20+q*24,24,('G3','G#3','G3','A3','G#3','A3')[q],28+q*2) for q in range(6)]; roll(a+SP-14,a+SP,'G2',24,70); run(a+SP,'C4 E4 G4 C5 E5 G5 C6 E6 G6 C7 E7',2.4,'xy',58,1); n('cym',a+SP,20,0,48); [n('st',a+SP+q*2,2,up('C4',q),44+q) for q in range(24)]
    # ------------------------------------------------------------ a good deal of sand
    a=A['b3']; SEE,RB,RUN,ARR,KN,OP,CL_,BH,ND=96,120,150,206,226,252,346,384,452; go(a+4,12,(('oca',0),),48,16,24,low='gt',ac=None,vc=44,f1=a+SEE-4,leg=1.); [ch('sg',a+4+q*24,20,p,34) for q,p in enumerate(('A2 E3 A3 C4','A2 E3 A3 C4','F2 C3 F3 A3','F2 C3 F3 A3'))]; [n('slb',a+4+q*12,4,0,24) for q in range(8)]
    ch('tr',a+SEE,22,'E4 A4 C5',36); n('vib',a+SEE+4,20,'E5',40); n('vib',a+SEE+12,20,'G5',40); ding(a+RB+18,54,'C6'); go(a+RUN,4.6,(('pic',12),('sg',0)),60,0,12,low='pzb',ac='sg',vc=44,dr=34,f1=a+ARR); [n('clv',a+RUN+q*4.6,2,0,38) for q in range(12)]
    n('pz',a+ARR+4,4,'G4',44); n('pz',a+ARR+12,4,'C5',46); ding(a+KN+10,40,'E5'); ch('acc',a+OP+4,10,'F4 B4 D#5',50); go(a+OP+16,6.6,(('vib',0),),44,0,16,three=1,low='ub',ac='vib',vc=30,f1=a+CL_); n('bd',a+CL_+5,6,0,60); n('bn',a+CL_+20,10,'C3',42); n('bn',a+CL_+32,18,'G2',42)
    [n('pz',a+BH+4+q*9,3,p,44) for q,p in enumerate(('E5','D#5','E5','D#5'))]; ch('tr',a+BH+8,34,'D4 G#4',26); go(a+BH+42,12,(('oca',0),),46,24,29,low='gt',ac=None,vc=40,f1=A['b4']-2)
    # ------------------------------------------------------------ rugby
    a=A['b4']; NO,HG,CA=96,318,330; [ (n('cng',a+q*9,4,(q*3)%5,46-6*(q%2)),n('bng',a+q*9+4.5,3,q%4,34)) for q in range(int(CA/9))]; go(a+4,9,(('mar',0),),50,0,6,low='pzb',ac=None,vc=40,f1=a+56); n('cui',a+58,8,0,60); n('cui',a+72,8,2,56); n('bs',a+NO,6,'F#4',56); 
    for q,t in enumerate((118,142,166,196,220,286)): run(a+t,ups('C5 E5 G5 C6 E6 G6',(0,2,4,5,7,9)[q]),2.4,('mar','xy')[q%2],62); n('cui',a+t+15,6,q%4,52)
    go(a+118,9*24/27.,(('mar',0),('fl',0)),46,0,21,low='pzb',ac='kal',vc=36,f1=a+286,k=2); run(a+288,'C6 B5 A5 G5 F5 E5 D5 C5 B4 A4 G4 F4 E4 D4 C4 B3 A3',2.4,'mar',56); ch('st',a+CA,5,'C4 E4 G4 C5',58); n('bd',a+CA,5,0,60); n('bn',a+HG+30,14,'E3',42); [n('pz',a+f,4,p,42) for f,p in((388,'G4'),(400,'E4'),(420,'C4'))]; n('cui',a+430,8,1,44)
    # ------------------------------------------------------------ up
    a=A['b5']; go(a+2,13,(('hn',-12),('vc',-12)),52,0,15,low='cb',ac=None,vc=46,leg=1.,pad='sl'); [n('tim',a+2+q*26,8,'C3' if 0 else 'D2',34) for q in range(7)]; [n('tub',a+15+q*52,40,p,26) for q,p in enumerate(('G4','C5','E5','D5'))]
    a=A['b5b']; ARR,PUT,ARMS,SL,GOO,SEE,TIGHT=34,66,92,150,186,196,240; snare(a+4,a+ARR,16,50); ch('bs',a+ARR,30,'C3 G3 C4 E4 G4',58); n('cym',a+ARR,20,0,48); [n('tp',a+ARMS+f,d,p,56) for f,d,p in((-16,6,'G4'),(-8,6,'C5'),(0,26,'E5'),(28,7,'D5'),(36,7,'C5'),(44,48,'G5'))]; ch('sl',a+ARMS-16,SL+42-ARMS+16,'C3 G3 E4 C5 G5',44); [n('hp',a+ARMS+q*5,14,('C4 E4 G4 C5 E5 G5 C6 E6 G6 E6 C6 G5'.split())[q%12],36) for q in range(12)]
    n('pz',a+SL,3,'F#5',46); [n('pz',a+SL+10+q*(9-q),3,up('F#5',-q),44) for q in range(5)]; run(a+GOO,'B5 A#5 A5 G#5 G5 F#5 F5 E5 D#5 D5 C#5 C5 B4 A#4 A4',2.6,'fl',46); n('bn',a+SEE+18,10,'E3',46); n('bn',a+SEE+30,12,'D#3',46); n('tu',a+TIGHT,6,'C2',62); run(a+TIGHT+3,'C6 A5 F5 D5 B4 G4 E4 C4 A3 F3 D3 B2 G2',2.6,'xy',58); n('bd',a+TIGHT+48,8,0,70)
    a=A['b5c']; BU=(70,128); BALL,CAT,FLY=96,196,236; go(a+2,4.7,(('pic',12),('st',0),('xy',12)),64,0,32,low='tu',ac='acc',vc=50,dr=46,f1=a+BALL+52); go(a+2+150.4,4.7,(('pic',12),('st',0),('xy',12)),66,16,26,low='tu',ac='acc',vc=52,dr=50,f1=a+CAT); [n('slb',a+2+q*4.7,4,0,40) for q in range(40)]; [n('tb',a+BALL+4+q*6,6,up('C2',q),44+q*1.6) for q in range(16)]; roll(a+BALL+40,a+CAT,'G2',24,76); n('cym',a+CAT,10,0,64); n('tu',a+CAT,8,'C2',74)
    [ch('st',a+CAT+2+q*5,3,ups('C4 D#4 F#4 A4',q),54+q*2) for q in range(8)]; run(a+FLY,'C5 D5 E5 F5 G5 A5 B5 C6 D6 E6 F6 G6 A6 B6',2.6,'xy',56,-1); [n('st',a+FLY+q*2,2,up('G4',q),50-q) for q in range(20)]; n('tri',a+FLY+46,16,0,50); n('gl',a+FLY+46,20,'C7',44)
    # ------------------------------------------------------------ everybody has one
    a=A['b6']; HIT,BOX,UPP,SEE,TK,PULL=20,36,58,76,84,122; run(a+1,'G6 F#6 F6 E6 D#6 D6 C#6 C6 B5 A#5 A5 G#5',1.6,'xy',50); n('bd',a+HIT,10,0,96); n('tu',a+HIT,10,'C2',78); n('cym',a+HIT,20,0,62); n('wb',a+BOX,4,1,60); n('pz',a+UPP+6,4,'C5',44); n('pz',a+UPP+14,4,'E5',44); run(a+SEE-2,'G4 C5 E5 G5 C6',2,'hp',56); go(a+TK,8.4,(('cel',12),('st',0),('cl',0)),56,0,4.6,low='pzb',ac='gt',vc=40,f1=a+PULL-2)
    for q,p in enumerate(('E5','D#5','D5','C#5','C5','B4')): n('cl',a+PULL+8+q*11,9,p,46-q); n('pz',a+PULL+8+q*11,4,up(p,-12),48); n('bn',a+PULL+8+q*11,8,up(p,-24),40)
    n('tu',a+PULL+78,10,'C2',50)
    a=A['b6b']; T0=(0,62,134,182,238,300,366)
    for q in range(6):
        t,e=a+T0[q],a+T0[q+1]; k_=(0,2,4,5,3,0)[q]; go(t-1,(5.2,5.2,5.2,5.6,6.4,8.)[q],(M1,M1,(('cl',0),),(('cl',0),),(('bcl',0),),(('bcl',0),))[q],54-q*3,0,2.4,k=k_,low='pzb',ac='gt',vc=40-q*2,f1=t+15); n('pz',t+15,3,up('G5',k_),50); n('gl',t+17,10,up('G5',k_),40)
        if q<5: run(e-8,ups('G4 A4 B4 C5 D5 E5 F5 G5',k_),1.1,'fl',46-q*3)
    t=a+T0[0]+21; go(t,5.4,(('vib',0),),44,0,6,three=1,low='ub',ac='vib',vc=30,f1=a+T0[1]-14); t=a+T0[1]+21; [n('bn',t+q*2.6,2.4,up('C2',q*2),46) for q in range(14)]; n('ob',t+12,14,'E4',44); n('ob',t+28,10,'C4',42); t=a+T0[2]+19; n('tu',t,18,'C2',62); n('bcl',t+4,12,'C#3',44); t=a+T0[3]+21; [n('wb',t+q*2.4,2,q%2,46) for q in range(8)]; n('ob',t+20,5,'C5',42); n('ob',t+26,8,'B4',40)
    t=a+T0[4]+21; [(n('cl',t+f,d,p,44),n('fl',t+f+4,d,p,34)) for f,d,p in((0,5,'G4'),(6,5,'C5'),(12,16,'E5'))]; t=a+T0[5]+21; ch('tr',t,14,'C4 F4',20); n('pic',t+13,3,'C7',36); n('pic',t+18,3,'A6',36); n('bn',t+26,10,'C3',40)
    # ------------------------------------------------------------ rain
    a=A['b7']; RN,CUPD,STR,HND=74,132,164,206; go(a+4,17,(('cl',0),),44,0,15,mi=1,low='pzb',ac=None,vc=34,leg=1.,pad='sl',f1=a+STR+4); [n('cel',a+8+q*11+(q*7)%5,10,('G5','C6','D#5','G5','C5','F5')[q%6],24) for q in range(16)]; n('vc',a+STR,20,'G#2',44); n('vc',a+STR+20,22,'G2',46); n('hp',a+HND,20,'C4',46); n('hp',a+HND+6,20,'D#4',44); n('hp',a+HND+12,20,'G4',44); ch('sl',a+HND+4,54,'C3 G3 D#4',34)
    a=A['b7b']; ch('sl',a+8,160,'F3 C4 E4' if 0 else 'C3 G3 E4',28); [n('cel',a+26+q*5.4,14,p,44) for q,p in enumerate('G4 C5 E5 D5 C5 G4 A4 C5 F5 E5 D5 C5 E5 F5 G5 E5 C5 D5 G5'.split())]; [n('hp',a+26+q*21.6,24,p,34) for q,p in enumerate(('C3','F3','C3','G3','G2'))]; ding(a+134,44,'C6'); n('vc',a+136,36,'C3',38); n('vc',a+136,36,'E3',36)
    a=A['b7c']; TEAR,CL9,DRY=70,116,120; go(a+4,13.5,(('vc',-12),),50,0,8,low='hp',ac=None,vc=34,leg=1.,pad='sl',f1=a+CL9-2); n('pz',a+TEAR,3,'G5',46); ding(a+CL9,60,'E6'); go(a+CL9+8,13.,(('cl',0),('cel',12)),44,8,16,low='hp',ac=None,vc=34,leg=1.,pad='sl')
    a=A['p2']; go(a+2,12,(('vib',12),('cel',0)),44,16,32,low='hp',ac=None,vc=36,leg=1.,pad='sl'); [n('st',a+90+q*13,14,p,30+q*4) for q,p in enumerate('C5 E5 G5 C6 E6 G6 G6 G6'.split())]; [n('hn',a+118+f,d,p,40) for f,d,p in((0,12,'G3'),(13,12,'C4'),(26,44,'E4'))]; n('scr',a+110,40,0,40)
    # ------------------------------------------------------------ another one
    a=A['c1']; ARR,KN,OP,EY,SM=88,112,136,166,196; go(a+2,12,(('bcl',0),),46,0,7,low='pzb',ac='pz',vc=32,f1=a+ARR); n('bn',a+ARR+4,14,'G2',42); [n('pz',a+KN+14+q*9,3,'G4',38) for q in range(1)]; n('gl',a+OP,14,'G5',44); ch('tr',a+OP+4,EY-OP,'G4 B4 D5',28); n('ob',a+EY+4,8,'E5',42); n('pz',a+EY+16,4,'E5',44); n('pz',a+EY+22,4,'E5',44); run(a+SM-6,'G4 C5 E5 G5 C6 E6',2,'hp',56); ch('st',a+SM+4,34,'C4 G4 E5 C6',50); [n('tp',a+SM+4+f,d,p,54) for f,d,p in((0,5,'G4'),(6,5,'C5'),(12,20,'E5'))]
    a=A['c1b']; GV,FC,LG,DW,HB,UPP,OUT,ME,TKK=8,48,84,112,130,150,166,190,236; go(a+GV,9,(('cl',0),),48,0,4,low='pzb',ac='gt',vc=36,f1=a+FC-2); ch('sl',a+FC,34,'C4 F4 A4',30); n('vib',a+FC+4,18,'A5',38); n('cel',a+LG,14,'C6',46); n('cel',a+LG+8,18,'E6',46); go(a+DW-4,6.,(('bn',-12),('pz',0)),46,8,13,low=None,ac=None,f1=a+UPP-4); run(a+UPP-2,'C5 E5 G5 C6',2.4,'hp',50); n('gl',a+OUT+8,18,'G5',44)
    n('cl',a+ME,7,'E4',42); n('cl',a+ME+10,16,'G4',42); n('ob',a+ME+30,7,'G4',42); n('ob',a+ME+38,10,'E4',42); ch('tr',a+TKK,46,'G3 D4 F4 B4',32); [n('st',a+TKK+6+q*5,5,up('G4',q),34+q*2) for q in range(8)]
    a=A['c1c']; ch('sl',a,60,'C3 G3 E4 C5',42); [n('cel',a+2+q*6,14,p,50) for q,p in enumerate('G4 C5 E5 D5 C5 G4 C5 E5 G5'.split())]
    a=A['c2']; OPN,SP,SHW,TAP,TRN,PAN,END=20,38,92,136,168,176,236; run(a+OPN-2,'C5 E5 G5 C6 E6 G6 C7',2.4,'hp',54); [n('gl',a+SP+q*3.4,8,('C6','E6','G6','C7')[(q*3)%4],36) for q in range(14)]; ch('st',a+SP,46,'C4 E4 G4 C5 E5',50); go(a+SHW-2,8.4,M2,60,0,5,low='tu',ac='acc',vc=44,dr=36,f1=a+TAP+2); n('pz',a+TAP+8,3,'G5',46); n('pz',a+TAP+14,3,'G5',46); n('pz',a+TRN,4,'D5',48)
    [n('sl',a+PAN+q*7,8,up('G4',-q),46-q*2) for q in range(9)]; [n('tb',a+PAN+q*7,8,up('G3',-q),44-q*2) for q in range(9)]; n('tu',a+END+6,12,'C2',54); n('pz',a+END+42,4,'G3',42); n('pz',a+END+64,4,'C3',46); 
    a=A['c2b']; [(n('pz',a+20+q*12,4,p,54),n('bn',a+20+q*12,6,up(p,-12),44)) for q,p in enumerate('C4 D4 E4 F4 G4 A4 B4 C5 D5 E5'.split())]; n('tu',a+140,8,'C2',58); n('pz',a+140,4,'C4',50); n('bn',a+162,18,'C2' if 0 else 'C3',42)
    # ------------------------------------------------------------ tea
    a=A['c3']; SIT,WH,PO,IN,DR,LV,CP,GR=16,46,92,130,166,196,232,276; n('tu',a+SIT+2,10,'C2',56); ch('acc',a+SIT+4,24,'C4 E4 G4',38); [n('pic',a+WH+q*2,2.2,('B6','C7')[q%2],34+q*.5) for q in range(20)]; go(a+PO-2,9.4,(('gt',12),('kal',0)),46,0,4,low='pzb',ac='gt',vc=32,f1=a+IN); run(a+IN+2,'E5 F5 F#5 G5 G#5 A5 A#5 B5',4,'pz',40,1); n('tu',a+DR,8,'C2',66); n('bd',a+DR,8,0,72); [n('bn',a+LV-6+q*7,5,p,42) for q,p in enumerate(('G2','A2','B2','C3'))]
    ding(a+CP,40,'G5'); run(a+CP+6,'C5 E5 G5 C6 E6 G6',2.8,'hp',48); ch('st',a+GR,30,'C4 E4 G4 C5 E5',52); [n('tp',a+GR+2+f,d,p,56) for f,d,p in((0,5,'G4'),(6,5,'C5'),(12,18,'E5'))]; n('bn',a+GR+40,10,'E3',44); n('bn',a+GR+52,20,'C3',44)
    a=A['c4']; LK,TN,GOO=34,66,92; go(a+4,9.,(('gt',0),),46,16,20,low='pzb',ac=None,vc=34,f1=a+LK+6); ding(a+LK+2,46,'G5'); ding(a+LK+11,46,'E5'); snare(a+TN-6,a+TN,30,60); [n('tp',a+TN+f,d,p,62) for f,d,p in((0,3.5,'C5'),(4,3.5,'C5'),(8,14,'G4'))]; n('tim',a+TN+8,8,'G2',56)
    F=a+GOO; E9=A['c5']+206; K9=int((E9-F)/9.); go(F,9,M1,60,0,13,back=1,low='pzb',ac='gt',vc=42,dr=36,f1=A['c5']); go(F+13*9,9,(('tp',0),('st',12),('pic',12),('cl',0)),58,13,32,back=1,low='tu',ac='acc',vc=46,dr=46,pad='sl',f1=E9); n('cym',A['c5'],24,0,44)
    e=F+32*9; n('pz',e+4,4,'G4',50); n('pz',e+12,4,'C5',52) if e+12<N-4 else None; ch('st',e-2,5,'C4 E4 G4',54)
    b.c.ev=[v for v in b.c.ev if v[1]<N/24.+1.5]; 
    from snd2d import Cue,save_music
    import soundfile as sf,numpy as np
    CUTS=[0,A['b1'],A['b3'],A['b5'],A['b6'],A['b7'],A['c1'],A['c3'],N]; PCS=[]
    for q,(f0,f1) in enumerate(zip(CUTS,CUTS[1:])):
        out=E+'nx_m%d.wav'%q; PCS.append((f0,f1,out)); pid=os.fork()
        if pid==0:
            c=Cue('nx%d'%q,(f1-f0)/24.); c.ev=[(i,t-f0/24.,d,p,v) for i,t,d,p,v in b.c.ev if f0/24.-.06<=t<f1/24.-.06 or (q==0 and t<0)]; save_music(c,out,tail=3.); os._exit(0)
        assert os.waitpid(pid,0)[1]==0,'piece %d'%q
    y=None
    for f0,f1,out in PCS:
        x,sr=sf.read(out,dtype='float32',always_2d=True)
        if y is None: y=np.zeros((int((N/24.+3.)*sr)+sr,2),np.float32)
        o_=int(f0/24.*sr); m=min(len(x),len(y)-o_); y[o_:o_+m]+=x[:m]; os.remove(out)
    sf.write(E+'nx_music.wav',y[:int((N/24.+1.)*sr)],sr)
from snd_sk import out32
i0=src.index("def mix():"); i1=src.index("    # ---- the van"); HEAD=src[i0:i1].replace("Kit('wm',N)","Kit('nx',N)")
BODY='''
    WHI='/home/claude/show/sfx/first/slide_down_real.wav'
    def dng(f,db=0,pan=0.,st=0): F(f,'ding_3',2+db,.80*2**(st/12.),pan,cut=44,fo=.6)
    def walk(f0,f1,st=9.,db=-15,r=1.,pan=0.): [step(f0+q*st,db-(q%2)*1.5,r*(1.,.93)[q%2],pan) for q in range(int((f1-f0)/st))]
    def stampf(f,db=2): P(f,IM+'impactWood_heavy_00%d'%g.randrange(5),db,.8); F(f,'thud',db-4,1.1,0,room=.3); P(f-9,RP+'metalClick',-13,1.)
    def box(f,db=-2,r=.9,pan=0.): F(f,'thud',db,1.1*r,pan,room=.35); P(f,RP+'cloth2',db-8,.8,pan)
    def knock(f,n_=3,db=-4,st=4.5,pan=.1): [F(f+q*st,'door_knock' if 0 else 'knock',db,1.05,pan,cut=5,room=.4) for q in range(1)]
    def dopen(f,db=-6,pan=.1): F(f,'door_open',db,1.05,pan,cut=16)
    def dclose(f,db=-3,pan=.1): F(f,'door_close',db,1.05,pan,cut=16)
    peep=lambda f,db=-13,p=0.,r=1.9:F(f,'bird',db,r,p,cut=8)
    cluck=lambda f,db=-9,p=.6:F(f,'hen',db,1.05,p,cut=12)
    import glob as _g; [F.d.__setitem__(os.path.basename(q)[:-5],[q]) for q in _g.glob('/home/claude/show/sfx/ton/*.flac')]
    # ---- the post
    a=A['a1']; IN,DR,LA,SG,LV,LO=44,92,108,150,196,232; [F(a+q*10,'knock',-19,2.0,-.4,cut=3) for q in range(4)]; F(a+IN+4,'caw',-9,1.05,.5,cut=12); [F(a+IN+4+q*8.4,'flap',-12,1.,.5-.08*q,cut=7) for q in range(6)]; F(a+DR-6,'whoosh',-9,1.,0,cut=7); box(a+DR,4); P(a+DR+1,IM+'impactGlass_light_001',-11,1.2,-.3); P(a+DR+2,IM+'impactGlass_light_003',-11,1.3,.3); [F(a+DR-2+q*8.4,'flap',-13,1.1,0,cut=6) for q in range(2)]; F(a+LA+16,'caw',-8,1.15,0,cut=9)
    [P(a+SG+q*5,RP+'bookFlip2',-14,1.5,-.1,cut=5) for q in range(3)]; [F(a+LV+q*8.4,'flap',-11-q,1.,.1+.15*q,cut=7) for q in range(4)]; F(a+LV+14,'caw',-14,.92,.6,cut=10)
    a=A['a2']; UP,DN,UG,PK,WV,SN=26,140,196,216,246,262; cloth(a+UP,-9); box(a+UP-2,-13,1.4); F(a+UP+12,'pour',-21,1.6,.4,cut=DN-UP-16,loop=1,fi=.5,fo=.3); cloth(a+DN+4,-9); box(a+PK+6,-8,1.2); F(a+UG+6,'bird',-19,1.,.5,cut=20)
    a=A['a3']; FG,LF,RTT,GO=52,92,128,156; F(a,'bird',-20,1.,-.5,cut=24); F(a+110,'bird',-21,1.1,.5,cut=24); F(a+FG-3,'sip',-10,1.7,0,cut=6); F(a+FG+2,'wind',-12,1.25,.2,cut=36,fi=.4,fo=.6,room=0); walk(a+GO,a+390,9,-14); [cluck(a+f,-11,.5) for f in(282,318)]; cloth(a+RTT-2,-9)
    a=A['a4']; walk(a,a+90,9,-17); F(a+150,'bird',-22,1.2,.3,cut=20)
    # ---- stamps
    a=A['b1']; ST,S1,S2,PG,UPB,GOO,SEE,RT_,S3,BK=46,96,140,128,186,214,262,300,346,380; walk(a,a+ST,9,-14); F(a+20,'bird',-20,1.,.5,cut=20); F(a+ST+4,'caw',-10,.55,.1,cut=14); [F(a+s_-10,'whoosh',-10,1.3,0,cut=8) for s_ in(S1,S2,S3)]; stampf(a+S1); stampf(a+S2,0); F(a+S2,'slap',-3,.9,0,cut=8); stampf(a+S3,0); F(a+S3,'squish',-4,1.2,.1,cut=9); [glide(a+PG+q*13,-17,.2) for q in range(7)]; [F(a+UPB+q*4,'creak',-11,1.4+.06*q,.3,cut=5) for q in range(3)]; F(a+GOO+44,'creak',-11,1.2,.3,cut=8); clack(a+GOO+50,-8,.3); walk(a+GOO,a+GOO+90,9,-14)
    F(a+SEE,'pea',-9,1.0,0,cut=14,fo=.06); F(a+SEE+16,'caw',-11,.5,0,cut=10); [glide(a+RT_+q*12,-16,.2) for q in range(4)]; F(a+S3+12,'gasp',-19,1.7,.1,cut=8); [glide(a+BK+q*13,-17,.2) for q in range(3)]
    a=A['b2']; TK,PN,SK,SP=96,150,200,366; F(a,'waves',-15,1.,0,cut=430,loop=1,fi=.5,fo=.3,room=0); F(a+20,'horn',-11,.62,-.1,cut=26,fo=.4); F(a+70,'caw',-20,1.,.5,cut=10); [P(a+40+q*6,RP+'metalClick',-19,2.,-.2) for q in range(8)]; P(a+TK+14,RP+'metalLatch',-3,1.7,-.2); F(a+TK+14,'pop',-10,2.,-.2); P(a+PN,RP+'metalLatch',-1,1.1,-.1); F(a+PN,'crunch',-6,1.1,-.1,cut=8); [F(a+f,'creak',-15,.7,0,cut=24) for f in(40,124,208,292)]; [F(a+f,'sip',-10,.88,-.3,cut=12) for f in(204,288)]
    F(a+SK+10,'gulp',-8,.7,.1); F(a+SK+60,'stomach' if 0 else 'gulp',-8,.6,.1); F(a+SK+110,'gulp',-7,.65,.1); F(a+SP-12,'rumble',-7,1.2,0,cut=16,fi=.2); F(a+SP,'splash',2,.7,0); F(a+SP+2,'splash',-1,1.,0); F(a+SP+2,'whoosh',-4,.8,0,cut=30); F(a+SP+4,'waves',-6,1.3,0,cut=60,fi=.1,fo=.4); F(a+SP+10,'scream_11',-11,1.,.1,cut=22)
    # ---- sand
    a=A['b3']; SEE,RB,RUN,ARR,KN,OP,CL_,BH,ND=96,120,150,206,226,252,346,384,452; F(a,'wind',-17,.75,0,cut=520,loop=1,fi=.4,fo=.4,room=0); [P(a+q*12,IM+'footstep_carpet_00%d'%(q%5),-9,.8,-.1) for q in range(8)]; F(a+40,'gasp',-13,.7,-.1,cut=16); F(a+RB,'squeak',-9,1.2,0,cut=7); F(a+RB+8,'squeak',-10,1.35,0,cut=7); [P(a+RUN+q*4.5,IM+'footstep_carpet_00%d'%(q%5),-7,1.1,0) for q in range(12)]; F(a+ARR-2,'step',-9,.8,0,cut=8); knock(a+KN-4,pan=.15); dopen(a+OP,-5,.2)
    [F(a+OP+8+q*12,'bubble',-9,1.3,.3,cut=9,room=.8) for q in range(7)]; F(a+OP+6,'gasp',-12,.8,-.1,cut=8); F(a+OP+40,'snort',-10,.9,.3,cut=12,room=.7); dclose(a+CL_+2,0,.2); [P(a+CL_+20+q*9,IM+'footstep_carpet_00%d'%(q%5),-10,.9,.1) for q in range(4)]; F(a+BH+10,'gasp',-14,.9,.2,cut=7); [P(a+BH+42+q*9,IM+'footstep_carpet_00%d'%(q%5),-10,.9,.1) for q in range(8)]
    # ---- leaves
    a=A['b4']; NO,HG,CA=96,318,330; [F(a+q*46,'bird',-15,(.8,1.2,.6,1.)[q%4],(-.6,.5,.1,-.3)[q%4],cut=24,room=1.) for q in range(9)]; walk(a,a+NO,9,-15); F(a+58,'whoosh',-7,1.5,0,cut=8); F(a+64,'squeak',-6,1.7,.1,cut=8)
    for q,t in enumerate((118,142,166,196,220,286)): F(a+t,'whoosh',-7,1.4,(-.3,.3)[q%2],cut=9); F(a+t+15,'slap',-9,1.1,(.3,-.3)[q%2],cut=5); F(a+t+6,'squeak',-7,(1.7,1.9,1.55)[q%3],(-.3,.3)[q%2],cut=9); F(a+t+19,'squeak',-9,(2.,1.6,1.8)[q%3],(.3,-.3)[q%2],cut=7)
    F(a+192,'crunch',-4,1.,.2,cut=8); [F(a+116+q*9,'step',-13,1.2,.0,cut=4) for q in range(18)]; F(a+HG-4,'creak',-5,1.,.3,cut=20); F(a+HG-2,'whoosh',-4,.8,.3,cut=22); F(a+HG,'boing',-9,.8,.3,cut=20); box(a+CA,-2,1.1,-.1); [F(a+HG+20+q*20,'creak',-13-q,.8,.3,cut=16) for q in range(5)]; F(a+CA+20,'squeak',-14,1.3,0,cut=8)
    # ---- stones
    a=A['b5']; F(a,'wind',-11,1.,0,cut=196,loop=1,fi=.2,fo=.2,room=0); [F(a+q*13,'crunch',-14,1.4,.1,cut=5) for q in range(15)]; [F(a+10+q*56,('snore_03','snore_01')[q%2],-9,1.1,-.3,cut=44,fi=.1,fo=.2) for q in range(4)]
    a=A['b5b']; ARR,PUT,ARMS,SL,GOO,SEE,TIGHT=34,66,92,150,186,196,240; F(a,'wind',-13,.85,0,cut=300,loop=1,fi=.1,fo=.4,room=0); [F(a+q*13,'crunch',-13,1.4,-.1,cut=5) for q in range(3)]; box(a+PUT,-7,1.1,.1); F(a+PUT+1,'crunch',-9,.9,.1,cut=7); F(a+ARMS-14,'gasp',-13,.8,0,cut=12); [F(a+SL+q*7,'creak',-13+q,1.4,.2,cut=5) for q in range(5)]; F(a+GOO,'hiss_03',-10,1.1,.3,cut=46,fi=.1,fo=.4); F(a+GOO+2,'whoosh',-8,.8,.3,cut=20)
    F(a+TIGHT-2,'creak',-3,1.3,.1,cut=8); F(a+TIGHT,'boing',-8,1.1,.1,cut=10); F(a+TIGHT+2,'whoosh',-4,1.,.2,cut=18); F(a+TIGHT+3,'scream_01',-8,.9,.2,cut=36,room=.9); F(a+TIGHT+8,'whoosh',-7,1.4,.2,cut=14)
    a=A['b5c']; BALL,CAT,FLY=96,196,236; F(a,'hiss_03',-12,1.15,0,cut=CAT,loop=1,fi=.05,fo=.1); F(a,'wind',-9,1.2,0,cut=FLY,loop=1,fi=.1,fo=.3,room=0); [(F(a+f,'whoosh',-6,1.2,0,cut=14),F(a+f+26,'thud',-1,1.,0,room=.3),F(a+f+27,'crunch',-5,.9,0,cut=8)) for f in(70,128)]; F(a+6,'scream_02',-11,.95,0,cut=22); F(a+BALL+10,'rumble',-12,1.3,-.5,cut=60,fi=.8,fo=.1); F(a+BALL+60,'rumble',-4,1.,-.3,cut=FLY-BALL-60,loop=1,fi=.4,fo=.2); [F(a+f,'crunch',-5,1.,-.4,cut=7) for f in(120,140,158,172)]
    F(a+CAT,'thud',4,.7,0,room=.4); F(a+CAT+1,'squish',-2,.7,0,cut=9); [F(a+CAT+8+q*9,'thud',-6,.9,0,cut=6) for q in range(4)]; F(a+FLY,'whoosh',1,.7,0,cut=34); F(a+FLY+4,'scream_08',-10,1.05,.3,cut=30,room=1.); F(a+FLY+6,'wind',-10,1.,0,cut=44,fi=.2,fo=.5,room=0)
    # ---- doors
    a=A['b6']; HIT,BOX,UPP,SEE,TK,PULL=20,36,58,76,84,122; F(a,'whoosh',-3,.7,0,cut=HIT); F(a+HIT,'thud',6,.6,0,room=.6); F(a+HIT,'splash',-5,.8,0); F(a+HIT+1,'crunch',1,.7,0,cut=12); [F(a+HIT+10+q*4,'crunch',-13,1.5,(-.4,.4)[q%2],cut=4) for q in range(5)]; F(a+BOX-8,'whoosh',-10,1.4,0,cut=8); clack(a+BOX,3,0,.9); F(a+BOX+2,'gasp',-15,1.4,-.2,cut=6); F(a+UPP,'pop',-3,.8,0); F(a+UPP+1,'crunch',-7,1.2,0,cut=7); F(a+UPP+12,'pop',-8,1.3,-.3); cloth(a+TK,-9)
    a=A['b6b']; T0=(0,62,134,182,238,300,366)
    for q in range(6): t,e=a+T0[q],a+T0[q+1]; knock(t+5,db=-4,pan=.05); dopen(t+15,-7,.15); dclose(e-14,-2,.15); q<5 and F(e-8,'whoosh',-8,1.2,.1,cut=10); q and walk(t-7,t+2,4.5,-13)
    t=a+T0[0]+21; [F(t+q*8,'bubble',-9,1.3,.2,cut=7,room=.8) for q in range(4)]; F(t+4,'snort',-12,.9,.2,cut=10); t=a+T0[1]+21; [clack(t+2+q*7,-15,.2,.8) for q in range(3)]; F(t+9,'creak',-9,1.1,.1,cut=14); F(t+26,'snort',-9,.8,.1,cut=10); t=a+T0[2]+19; F(t,'splash',-7,1.1,.2); F(t+2,'water_sinking',-6,1.2,.2,cut=20); F(t+8,'gulp',-8,.55,.2); t=a+T0[3]+21; F(t+16,'snort',-8,1.1,.2,cut=10); [F(t+20+q*4,'flap',-15,1.8,.2,cut=3) for q in range(3)]
    t=a+T0[4]+21; F(t+2,'glass',-22,1.8,.2,cut=8); t=a+T0[5]+21; F(t+10,'squeak',-9,2.4,.15,cut=6); F(t+16,'squeak',-10,2.1,.15,cut=6)
    # ---- rain
    a=A['b7']; RN,CUPD,STR,HND=74,132,164,206; L7=262+176+150; F(a,'rain',-9,1.,0,cut=L7,loop=1,fi=.4,fo=2.4,room=0); [F(a+q*19+(q*7)%5,'drip',-13,1.2,(-.4,.3,.1)[q%3]) for q in range(12)]; F(a+CUPD,'gasp',-13,.5,-.1,cut=22,fi=.05,fo=.3); clack(a+CUPD+4,-15,-.2,1.5); cloth(a+STR-10,-11); F(a+STR+6,'creak',-19,2.,0,cut=6); F(a+HND+2,'slap',-14,1.4,0,cut=4)
    a=A['b7b']; [P(a+26+q*8.4,RP+'cloth%d'%(1+q%4),-9,1.7+.1*(q%3),.1,cut=6) for q in range(12)]; F(a+12,'sip',-16,1.8,.2,cut=5); P(a+144,RP+'cloth2',-12,1.,.3)
    a=A['b7c']; TEAR,CL9,DRY=70,116,120; F(a+30,'gasp',-16,.8,-.1,cut=8); P(a+TEAR-2,RP+'bookFlip3',-3,1.5,0,cut=8); F(a+TEAR+32,'drip',-9,1.,-.2); F(a+TEAR+36,'drip',-9,1.15,.2); P(a+CL9,IM+'impactGlass_light_002',-4,1.1,0); F(a+CL9+36,'sip',-8,1.,-.2,cut=12); F(a+CL9+52,'sip',-10,1.25,.2,cut=9); [F(a+150+q*21,'drip',-13,1.,(-.4,.4)[q%2],room=1.) for q in range(4)]
    a=A['p2']; walk(a+4,a+196,9,-19); [F(a+118+q*18,'bird',-19+q,1.+.1*q,(-.3,.3)[q%2],cut=20) for q in range(4)]
    # ---- good morning
    a=A['c1']; ARR,KN,OP,EY,SM=88,112,136,166,196; [F(a+q*44,'bird',-17,(1.,1.2,.9)[q%3],(.5,-.4,.2)[q%3],cut=26) for q in range(6)]; walk(a,a+ARR,12,-13,.9); F(a+50,'gasp',-15,.6,-.2,cut=16); knock(a+KN-4,pan=.15); dopen(a+OP,-6,.15); F(a+OP+8,'gasp',-7,.5,.2,cut=24,fi=.05,fo=.2); F(a+EY+2,'gasp',-13,1.2,.2,cut=6)
    a=A['c1b']; GV,FCE,LG,DW,HB,UPP,OUT,ME,TKK=8,48,84,112,130,150,166,190,236; F(a+20,'bird',-20,1.,.5,cut=24); F(a+200,'bird',-20,1.2,-.4,cut=24); cloth(a+GV+2,-9); [cloth(a+f,-14) for f in(34,FCE+4)]; F(a+LG,'laugh',-13,1.25,.15,cut=20); box(a+DW+8,-5,1.,.1); cloth(a+DW+16,-7); [F(a+HB+q*5,'crumple',-9,1.1,.1,cut=6) for q in range(4)]; F(a+UPP,'pop',-9,1.1,.1); cloth(a+TKK,-10); F(a+TKK+18,'gasp',-12,.8,-.1,cut=8)
    a=A['c2']; OPN,SP,SHW,TAP,TRN,PAN,END=20,38,92,136,168,176,236; F(a+4,'crumple',-10,1.2,0,cut=10); P(a+OPN,RP+'metalLatch',-7,1.6,0); [P(a+SP+q*3,RP+'metalClick',-17-q*.4,2.1,0) for q in range(12)]; [F(a+TAP+8+q*6,'slap',-14,1.5,0,cut=4) for q in range(2)]; F(a+PAN,'whoosh',-8,.8,.3,cut=30,fi=.1,fo=.4); F(a+END+30,'bird',-15,1.,.4,cut=26); F(a+END+80,'bird',-16,1.2,.2,cut=20)
    a=A['c2b']; walk(a+20,a+142,12,-9,.95); F(a+60,'bird',-20,1.,.4,cut=20); F(a+156,'bird',-17,1.1,.3,cut=20)
    a=A['c3']; SIT,WH,PO,IN,DR,LV,CP,GR=16,46,92,130,166,196,232,276; F(a+SIT,'creak',-6,.9,-.3,cut=14); F(a+SIT,'thud',-3,1.,-.3); F(a+SIT+2,'thud',-10,1.4,.3); F(a+SIT+5,'gasp',-9,.5,-.2,cut=24,fi=.05,fo=.3); F(a+WH-10,'bubble',-14,1.,.7,cut=12); F(a+WH,'steam',-9,1.2,.7,cut=PO-WH,loop=1,fi=.1,fo=.2); P(a+WH,OG+'steam_whistle-1',-9,1.35,.6,cut=PO-WH-4,fo=.3); F(a+PO+4,'pour',-9,1.4,0,cut=22,fo=.2); F(a+IN+4,'caw',-9,1.05,.5,cut=12); [F(a+IN+4+q*8.4,'flap',-12,1.,.5-.12*q,cut=7) for q in range(4)]; F(a+DR-6,'whoosh',-9,1.,0,cut=7); box(a+DR,4)
    P(a+DR+1,IM+'impactGlass_light_001',-11,1.2,-.3); P(a+DR+2,IM+'impactGlass_light_003',-11,1.3,.3); [F(a+DR+q*8.4,'flap',-12-q,1.,.1+.2*q,cut=7) for q in range(3)]; F(a+DR+14,'caw',-13,1.15,.6,cut=9); P(a+CP+4,RP+'metalLatch',-7,1.6,-.1); [P(a+CP+8+q*3,RP+'metalClick',-18,2.1,-.1) for q in range(8)]
    a=A['c4']; LK,TN,GOO=34,66,92; cluck(a+LK,-9,.6); cluck(a+LK+22,-9,.6); F(a+10,'bird',-20,1.,-.4,cut=20); walk(a+GOO,a+206,9,-14); cluck(a+160,-8,.6); cloth(a+TN,-9)
    a=A['c5']; walk(a,a+150,9,-18); F(a+100,'bird',-22,1.1,.3,cut=20); F(a+212,'pop',-6,1.,0)
    G=dict(a1=-20,a2=-21.5,a3=-19.5,a4=-17.5,b1=-19,b2=-19,b3=-20,b4=-19,b5=-20,b5b=-18.5,b5c=-17,b6=-19,b6b=-19.5,b7=-22,b7b=-21.5,b7c=-21,p2=-20,c1=-21,c1b=-21,c1c=-19.5,c2=-19.5,c2b=-21,c3=-20.5,c4=-19,c5=-17.5)
    k.fx*=1.45; k.room*=1.45; out32(k,[(x,D[x],G[x]) for x in ORD])
'''
exec(HEAD+BODY)
if __name__=='__main__':
    if 'mix' not in sys.argv: music()
    mix()
