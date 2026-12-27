"""The Long Way Home: his tune is a tuba walking home. at night the same bus has a different one. and somebody under a bridge turns out to know the bass part"""
import sys
src=open('/home/claude/show/worm/snd_wm.py').read(); pre=src[:src.index("T=((0,.5,'C5')")].replace('/show/worm/worm_.py','/show/bus/lwh_.py'); exec(pre)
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
WS=_s(0,'C5/.67 D5/.33 C5/.67 A4/.33  F4/.67 A4/.33 C5/1  A#4/.67 C5/.33 A#4/.67 G4/.33  E4/.67 G4/.33 A#4/1  A4/.67 A#4/.33 C5/.67 D5/.33  F5/.67 E5/.33 D5/1  C5/.67 A4/.33 G4/.67 A4/.33  F4/1 r/1'); WH=(('F2','A3 C4 F4'),('F2','A3 C4 F4'),('C2','A#3 C4 E4'),('C2','A#3 C4 E4'),('F2','A3 C4 F4'),('A#1','A#3 D4 F4'),('C2','A#3 C4 E4'),('F2','A3 C4 F4'))
HW=_s(0,'F5/2 C5/1  D5/2 A4/1  A#4/1 C5/1 D5/1  C5/3  F5/2 C5/1  D5/2 A4/1  G4/1 A4/1 A#4/1  A4/3  A5/2 F5/1  G5/2 D5/1  F5/1 E5/1 D5/1  C5/3  D5/1 C5/1 A#4/1  A4/1 G4/1 F4/1  G4/2 E4/1  F4/3')
_F,_D,_B,_C,_G=('F2','A3 C4 F4'),('D2','A3 D4 F4'),('A#1','A#3 D4 F4'),('C2','A#3 C4 E4'),('G2','A#3 D4 G4'); HH=(_F,_D,_B,_F,_F,_D,_C,_F,_F,_G,_B,_F,_B,_F,_C,_F)
CALL=(('F3',0,7),('C4',7,7),('F4',14,7),('A4',21,24))
def music():
    b=BND_=Band('lb',N); n,ch,seq=b.n,b.ch,b.seq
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
    def ws(F0,bt,l,v=58,q0=0,q1=16,k=0,low='pzb',ac='gt',vc=40,f1=9e9,leg=.8,dr=0):
        "his, for hanging things up"
        for p0,d,p in WS:
            if q0<=p0<q1:
                F=F0+(p0-q0)*bt
                if F<f1-1.2: [n(i,F,min(d*bt*leg,f1-F),up(p,k+o),v-3*z+(4 if p0%1==0 else 0)) for z,(i,o) in enumerate(l)]
        for q in range(int(q0),int(q1)):
            F=F0+(q-q0)*bt; c,h=WH[(q//2)%8]
            if F>=f1-1.5: break
            low and n(low,F,bt*.5,up(c,k),vc+10); ac and F+bt*.67<f1-1 and ch(ac,F+bt*.67,bt*.25,ups(h,k),vc)
            if dr: n('sn',F+bt*.67,1.6,0,dr); n('bd',F,3,0,dr)
    def hw(F0,bt,l,v=54,q0=0,q1=48,k=0,low='pzb',ac='hp',vc=36,f1=9e9,pad=None,leg=.94):
        "theirs"
        for p0,d,p in HW:
            if q0<=p0<q1:
                F=F0+(p0-q0)*bt
                if F<f1-1.2: [n(i,F,min(d*bt*leg,f1-F),up(p,k+o),v-3*z+(4 if p0%3==0 else 0)) for z,(i,o) in enumerate(l)]
        for q in range(int(q0),int(q1)):
            F=F0+(q-q0)*bt; c,h=HH[(q//3)%16]
            if F>=f1-1.5: break
            if q%3==0: low and n(low,F,bt*.95,up(c,k),vc+12); pad and ch(pad,F,min(3*bt*.97,f1-F),ups(h,k),vc-10)
            elif ac: ch(ac,F,bt*.7,ups(h,k),vc)
    def dg(f,p='F5',v=74,sour=0): # plucked, a very long string
        if not sour: n('cel',f,40,p,v); n('hp',f,40,p,v); n('gl',f,40,up(p,12),v-26); n('pz',f,6,up(p,-12),v-16)
        else: n('pzb',f,14,up(p,-29),v+4); slide(f,f+22,up(p,-17),-6,'vc',v-18); n('hp',f,20,up(p,-13),v-14); n('hp',f,20,up(p,-14),v-16)
    CL=(('cl',0),); FL=(('fl',12),); PO=(('cl',0),('pic',12)); BR_=(('tp',0),('cl',0));
    WV=(('fl',0),); 
    TH9=_s(0,'F4/1 A#4/1 D5/1.5 C5/.5  A#4/1 G4/1 F4/2  D#4/1 G4/1 A#4/1.5 A4/.5  G4/1 C5/1 F4/2  F4/1 A#4/1 D5/1 F5/1  D#5/1.5 D5/.5 C5/1 G4/1  A#4/1 A4/.5 G4/.5 F4/1 A4/1  A#4/3 r/1')
    TC=(('A#1','F2','A#3 D4 F4'),('G2','D2','A#3 D4 G4'),('D#2','A#1','A#3 D#4 G4'),('C2','F2','A3 C4 D#4'),('A#1','F2','A#3 D4 F4'),('D#2','C2','A#3 D#4 G4'),('F2','C2','A3 C4 D#4'),('A#1','F2','A#3 D4 F4'))
    NT9=_s(0,'G4/.5 A#4/.5 D5/1 C#5/.5 D5/.5 A#4/1  G4/.5 A#4/.5 C5/1 A4/.5 F#4/.5 D4/1  G4/.5 A#4/.5 D5/1 F5/.5 D#5/.5 D5/1  C5/.5 D5/.5 C5/.5 A#4/.5 A4/2  G4/.5 A#4/.5 D5/1 C#5/.5 D5/.5 G5/1  F5/.5 D#5/.5 D5/.5 C5/.5 A#4/1 G4/1  A4/.5 A#4/.5 C5/.5 D5/.5 F#4/1 A4/1  G4/2 r/2')
    NC=(('G2','D2','A#3 D4 G4'),('D2','A2','A3 C4 F#4'),('G2','D2','A#3 D4 G4'),('A2','D2','A3 C4 F#4'),('G2','D2','A#3 D4 G4'),('D#2','C2','G3 C4 D#4'),('D2','A2','A3 C4 F#4'),('G2','D2','A#3 D4 G4'))
    ST9=_s(0,'G3/.5 D3/.5 G3/.5 D3/.5 A#3/.5 A3/.5 G3/1  A3/.5 D3/.5 A3/.5 D3/.5 C4/.5 A#3/.5 A3/1  A#3/.5 G3/.5 A#3/.5 D4/.5 D#4/.5 D4/.5 C4/1  A3/.5 F#3/.5 D3/.5 F#3/.5 G3/1 r/1')
    def tn(TB,HR,F0,bt,l,v=54,q0=0,q1=32,k=0,low='pzb',ac='gt',vc=38,f1=9e9,leg=.86,dr=0,pad=None):
        """a tune, its bass, its chords. l: ((instrument, octave), ...)"""
        nb_=len(HR)*4
        for r_ in range(int(q1)//nb_+1):
            for p0,d,p in TB:
                p0=p0+r_*nb_
                if q0<=p0<q1:
                    F=F0+(p0-q0)*bt
                    if F<f1-1.2: [n(i,F,min(d*bt*leg,f1-F),up(p,k+o),v-3*z+(4 if p0%2==0 else 0)) for z,(i,o) in enumerate(l)]
        for q in range(int(q0),int(q1)):
            F=F0+(q-q0)*bt; c0,c1,h=HR[(q//4)%len(HR)]
            if F>=f1-1.5: break
            if q%2==0: low and n(low,F,bt*.8,up((c0,c1)[(q//2)%2],k),vc+12)
            elif ac: ch(ac,F,bt*.42,ups(h,k),vc)
            if pad and q%4==0: ch(pad,F,min(4*bt*.97,f1-F),ups(h,k),vc-12)
            if dr: q%2==0 and n('bd',F,3,0,dr); q%2 and n('sn',F,1.7,0,dr*.8); dr>40 and q%4==3 and n('sn',F+bt*.5,1.4,0,dr*.55)
    th=lambda *a_,**k_:tn(TH9,TC,*a_,**k_); nt=lambda *a_,**k_:tn(NT9,NC,*a_,**k_)
    def bwa(F,d,p='A#1',v=104): # him, when it matters
        [n('tu',F,d,p,v),n('tb',F,d,up(p,12),v-8),n('tb',F,d,p,v-6),n('bcl',F,d,up(p,12),v-12),n('hn',F,d,up(p,19),v-24)]; slide(F+d,F+d+7,p,-5,'tu',v-10); slide(F+d,F+d+7,up(p,12),-5,'tb',v-20)
    def bup(F,p='F2',v=78,d=5): n('tu',F,d,p,v); n('bcl',F,d,up(p,12),v-22)                 # and when it doesn't
    CP=(('cl',0),('pic',12)); BC=(('bcl',-12),('cl',0)); BIG_=(('tp',0),('hn',-12),('vn',12)); 
    # ------------------------------------------------------------ the sun comes up again
    a=A['a1']; UPS,CUT,BUS,OPEN=122,262,356,440; ch('sl',a+2,104,'A#2 F3 D4',40); ch('st',a+4,96,'F4 A#4 D5',30); n('cl',a+10,30,'F5',46); n('cl',a+40,18,'D5',44); n('cl',a+58,14,'C5',42); n('cl',a+72,34,'A#4',42); n('gl',a+100,20,'F6',34)
    th(a+UPS,7.5,CP,56,0,30,low='tu',ac='acc',vc=44,dr=30,f1=a+346); slide(a+362,a+394,'F5',-14,'cl',46); n('bn',a+394,8,'F3',42); [ch('acc',a+BUS+8+q*9,4,('A#3 D4 F4','A3 C4 D#4')[q%2],40) for q in range(5)]; ch('gt',a+OPEN-22,10,'A#3 D4 F4',48); n('cl',a+OPEN+12,6,'D5',46); n('cl',a+OPEN+19,9,'F5',48)
    # bigger than the door
    a=A['a2']; T1,FL1,T2,RN,HIT,SIP,PRS,CL9,POPI=20,56,112,212,262,292,334,352,384
    [n('pz',a+2+q*4,3,p,48) for q,p in enumerate(('A#3','C4','D4','F4'))]; bup(a+T1,'F2',88,7); n('xy',a+T1,3,'F5',60); n('cym',a+T1,8,0,40); [n('vib',a+T1+3+z*3,4,('F5','E5')[z%2],44-2*z) for z in range(8)]; slide(a+T1+22,a+FL1-2,'F4',-7,'cl',40); [n('bn',a+FL1+8+q*10,8,p,46) for q,p in enumerate(('A#2','D3','F3'))]; n('cl',a+FL1+42,10,'A#4',46)
    [n('pz',a+T2+q*4.3,3,p,50) for q,p in enumerate(('D4','E4','F4','G4','A4','A#4'))]; bup(a+T2+28,'D2',90,7); n('xy',a+T2+28,3,'D5',62); [n('st',a+T2+34+q*2,2,('A4','A#4')[q%2],44) for q in range(11)]; slide(a+T2+56,a+T2+72,'D5',-12,'cl',46); n('bn',a+T2+80,14,'F2',44)
    [n('st',a+RN+q*2,2,up('F4',-q//2),40+q) for q in range(12)]; roll(a+RN+24,a+HIT-2,'F2',34,80); slide(a+RN+34,a+HIT-1,'F4',17,'fl',56); bup(a+HIT,'A#1',104,12); ch('tb',a+HIT,8,'A#1 F2 D3',84); n('cym',a+HIT,16,0,70); n('bd',a+HIT,6,0,80)
    b=a+SIP; [n('vib',b+2+q*6,10,p,42) for q,p in enumerate('D5 C5 A#4 F4 G4 A4 A#4'.split())]; [ch('gt',b+2+q*12,5,('A#3 D4 F4','A3 C4 D#4')[q%2],34) for q in range(4)]; n('gl',a+PRS+2,8,'A#5',44); [n('st',a+CL9+q*2,2,up('F4',q),44+1.6*q) for q in range(16)]; slide(a+CL9+4,a+POPI-1,'A#2',19,'vc',58); roll(a+CL9+6,a+POPI-2,'F2',30,76)
    ch('tb',a+POPI,7,'A#1 F2 A#2 D3',100); bup(a+POPI,'A#1',112,8); ch('tp',a+POPI,6,'F4 A#4 D5',84); n('cym',a+POPI,26,0,80); [n('xy',a+POPI+6+q*3,3,p,52) for q,p in enumerate('F6 D6 A#5 F5 D5 A#4'.split())]; th(a+POPI+30,7.4,CP,56,20,30,low='tu',ac='acc',vc=44,dr=30,f1=a+469)
    # other people's hats
    a=A['a3']; SIT,TK,YA,SL,B1,B2,LAND=286,318,364,404,440,486,516; th(a+2,6.5,(('bn',-12),('cl',0)),52,0,4,low='pzb',ac='gt',vc=40); n('vib',a+26,16,'E5',56); n('gl',a+26,12,'E6',44); th(a+38,6.5,(('bn',-12),('cl',0)),52,4,36,low='pzb',ac='gt',vc=40,f1=a+SIT-10); slide(a+90,a+98,'F4',12,'fl',56); n('wb',a+99,3,1,60); [n('xy',a+150+q*2.4,2,up('F6',-(q%7)*2-(q//7)),42) for q in range(21)]; n('ob',a+208,12,'D5',44); n('pz',a+222,4,'A#5',72); n('wb',a+222,3,1,70); n('fl',a+226,16,'E5',40)
    n('bd',a+SIT,6,0,76); bup(a+SIT,'F1',86,8); [n('pz',a+SIT+4+q*4,3,p,50) for q,p in enumerate(('A#4','D5','F5','A#5'))]; [n('cel',a+TK+2+q*7,14,p,40) for q,p in enumerate(('F5','A#5','D6'))]; slide(a+YA+2,a+YA+26,'F4',7,'cl',44); slide(a+YA+26,a+YA+42,'C5',-12,'cl',42); ch('sl',a+SL-6,150,'A#2 F3 D4',30); [n('cel',a+SL+q*11,16,p,34) for q,p in enumerate(('F5','A#5','D6','C6'))]
    bup(a+B1,'F2',66,9); bup(a+B2,'A#1',74,10); [n('hp',a+B2+4+q*2.6,8,up('F4',(0,2,4,5,7,9,10,12,10,9)[q]),46) for q in range(10)]; ch('gt',a+LAND,10,'A#3 D4 F4',56); n('cl',a+LAND+2,10,'A#4',48); n('cl',a+LAND+14,16,'F4',44)
    # one breath, one stop. it's the same tune, asleep
    a=A['a4']; PER,B0,EXT,INS=44,18,240,332
    [(n('tu',a+B0+q*44,9,('A#1','G1','D#2','F2')[q%4],56),n('tu',a+B0+22+q*44,7,('F2','D2','A#1','C2')[q%4],44)) for q in range(5)]; tn(TH9,TC,a+B0,11,(('cel',12),),46,0,20,low=None,ac='hp',vc=32,pad='sl'); [n('gl',a+f+2,10,p,40) for f,p in((62,'A#5'),(106,'G5'),(150,'D#5'))]
    tn(TH9,TC,a+B0+220,11,(('fl',12),('vib',0)),46,20,28,low='pzb',ac='hp',vc=36,pad='sl'); tn(TH9,TC,a+B0+308,11,(('cel',12),('ob',0)),46,28,34,low='pzb',ac='hp',vc=34,pad='sl'); [n('st',a+INS+4+q*2,2,('F5','D#5')[q%2],30+.6*q) for q in range(27)]
    tn(TH9,TC,a+B0+374,11,(('vn',0),('ob',0),('vc',-12)),56,34,60,low='cb',ac='hp',vc=42,pad='sl',f1=a+688,leg=.96); [n('sn',a+412+q*4.6,1.6,0,26+.6*q) for q in range(20)]
    # midnight
    a=A['a5']; STP,OUTT,OFFL,LFT,HEAD,UPO,PAT,GO,BNK,HAT,DOOR,LGT=64,96,150,296,330,372,430,470,516,530,616,640
    ch('sl',a+4,90,'G2 D3 A#3',28); [ch('acc',a+STP+4+q*8,5,('A#3 D4','A3 C4')[q],36) for q in(0,1)]; [n('fl',a+164+p0*8.4,d*8.4*.9,up(p,12),max(14,42-1.6*p0)) for p0,d,p in TH9 if p0<12]; ch('sl',a+OFFL+6,150,'G2 D3',26); ch('tr',a+240,54,'D4 G4',16)
    [n('pzb',a+LFT-20+q*7,5,p,44+2*q) for q,p in enumerate(('G2','F#2','G2'))]; [n('bcl',a+LFT+2+q*6,6,p,50) for q,p in enumerate(('G2','A#2','D3'))]; n('bcl',a+HEAD,14,'C#3',52); [n('fl',a+HEAD+9+q*5.7,3,('D5','D#5')[q%2],38) for q in range(5)]
    slide(a+UPO-4,a+UPO+4,'G3',12,'cl',50); n('bd',a+UPO+16,4,0,56); [n('vib',a+UPO+22+q*2,3,('D5','C#5','A#4','C#5')[q%4],46) for q in range(11)]; [n('pz',a+UPO+46+q*3,3,p,46) for q,p in enumerate(('G4','D4','A#3'))]; [n('wb',a+PAT+4+q*10,3,0,46) for q in range(4)]
    nt(a+GO,9.4,BC,52,0,5,low='pzb',ac='gt',vc=40,f1=a+BNK); n('vib',a+BNK,18,'C#5',62); n('xy',a+BNK,3,'C#6',58); n('bn',a+HAT+4,8,'D3',48); n('bn',a+HAT+14,14,'G2',50); nt(a+566,9.4,BC,52,8,13,low='pzb',ac='gt',vc=40,f1=a+DOOR); [n('sn',a+LGT+4+q*2,1.6,0,28+1.6*q) for q in range(26)]; slide(a+LGT,a+LGT+22,'G1',12,'vc',52); nt(a+LGT+24,9.,(('bcl',-12),('bn',-12)),58,0,4,low='tu',ac='acc',vc=44,dr=34)
    # what's in the luggage net
    a=A['b1']; ON,EYE,L1,L2,ROT,CR1,CR2,CAPF,WAT,GLN,CUT,R0=14,62,84,106,128,164,184,200,226,300,352,372
    [n('gl',a+f,6,p,44) for f,p in((14,'D6'),(22,'G6'),(30,'D6'))]; n('bn',a+EYE,12,'G2',50); n('xy',a+EYE+2,3,'G5',44); [n('bn',a+EYE+10+q*6,4,p,40) for q,p in enumerate(('D3','C#3'))]; slide(a+L1,a+L1+8,'D5',-24,'bn',52); n('wb',a+L1+8,3,1,66); slide(a+L2,a+L2+8,'D#5',-24,'bn',52); n('wb',a+L2+8,3,1,66); slide(a+ROT,a+ROT+16,'G2',12,'bn',54); [n('bn',a+ROT+18+q*5,4,p,46) for q,p in enumerate(('A#2','G2'))]
    n('wb',a+CR1,2,1,76); n('wb',a+CR2,2,0,78); [n('bn',a+CAPF+q*6,4,p,48) for q,p in enumerate(('D3','G3','D3'))]; [n('wb',a+WAT+8+q*6,1.6,q%2,34) for q in range(10)]; [n('bcl',a+GLN+8+q*9,8,p,44) for q,p in enumerate(('G2','A#2','C#3'))]; n('ob',a+GLN+36,10,'E4',40)
    nt(a+CUT,5.,(('bcl',-12),),50,0,4,low='pzb',ac=None,vc=40); [n('xy',a+R0+4*(q+.5)*1.03,3,up('D6',-(q*2)%25),48) for q in range(20)]; [n('st',a+R0+q*2,2,up('G4',q//4),34+.5*q) for q in range(42)]; ch('vib',a+R0+84,40,'A#4 D5 G5',56); n('gl',a+R0+84,26,'D7',54); ch('gt',a+R0+84,20,'G3 A#3 D4',50); [n('bn',a+R0+100+q*8,6,p,48) for q,p in enumerate(('G2','A#2','D3','G3'))]
    # it doesn't end there. and who gets on
    a=A['b2']; HNK,OPN,GO=56,74,128; ch('tr',a+4,48,'G3 D4',28); [ch('tb',a+f,8,'D3 F#3',62) for f in(56,74)]; [n('hp',a+OPN+q*2.6,16,p,46) for q,p in enumerate('G3 A#3 D4 G4 A#4 D5 G5 A#5 D6 G6 A#6 D7'.split())]; n('cym',a+OPN+8,40,0,50); roll(a+100,a+GO,'D2',30,76)
    F0=a+GO; nt(F0,9.,(('tp',0),('vn',12),('hn',-12)),64,0,22,low='tu',ac='hn',vc=46,dr=44,pad='st'); n('cym',F0,30,0,64)
    c9=A['b3']; e0=F0+22*9; nt(e0,9.,(('bcl',-12),('vib',12)),54,22,35,low='pzb',ac='gt',vc=42,dr=28); nt(e0+13*9,9.,(('cel',12),('fl',12)),54,35,46,low='pzb',ac='tr',vc=36,dr=0); nt(e0+24*9,9.,(('bn',-12),('ob',0)),56,46,63,low='pzb',ac='gt',vc=42,dr=28); nt(e0+41*9,9.,(('tu',-24),('bn',-12)),62,63,78,low='tb',ac='acc',vc=42,dr=34,f1=c9+504)
    [(n('xy',c9+f,3,p,66),n('wb',c9+f,2,1,70)) for f,p in((62,'G5'),(170,'A#5'),(272,'D6'),(338,'F#5'),(438,'D5'))]; slide(c9+476,c9+490,'D3',-12,'tb',60); n('bd',c9+486,6,0,74)
    # good evening
    a=A['c1']; JLT,WK,LOOKR,B_,LOW,HI,C_,PAN,D_,BL,EE,SIL,SKC,TRN,BK9=34,44,104,150,166,204,262,300,430,470,536,548,592,612,668
    n('tu',a+12,9,'A#1',52); [n('cel',a+2+q*11,14,p,34) for q,p in enumerate(('F5','A#5','D6'))]; n('bd',a+JLT,4,0,50); n('cl',a+WK+2,6,'F4',44); n('cl',a+WK+16,8,'A#4',46); slide(a+WK+24,a+WK+44,'F4',9,'cl',42); [n('pz',a+LOOKR+q*7,4,p,44) for q,p in enumerate(('A#3','D4','F4','D4'))]
    [n('hp',a+B_+4+q*5,8,p,42) for q,p in enumerate(('D5','C5','A#4'))]; ch('tr',a+LOW+12,40,'G#3 D4 F4',40); n('bcl',a+LOW+14,20,'G#2',50); [(n('hp',a+HI+q*6,10,p,48),n('bn',a+HI+q*6,6,up(p,-24),44)) for q,p in enumerate('G4 A#4 D5 G5 D5 A#4 G4'.split())]; [n('pz',a+C_+10+q*8,3,'D4',46-4*q) for q in range(3)]
    nt(a+PAN,9.,(('vib',0),),48,0,14,low='pzb',ac='gt',vc=36); [n(i,a+PAN+f,6,p,44) for f,i,p in((8,'cel','D6'),(32,'bcl','G2'),(66,'bn','D2'),(90,'fl','G5'),(106,'pic','D6'))]
    [n('st',a+D_+q*1.5,1.6,up('D4',q//3),36+1.6*q) for q in range(26)]; roll(a+D_+4,a+BL-1,'D2',30,96); slide(a+D_+10,a+BL-2,'D3',14,'vn',56); bwa(a+BL,54,'A#1',116); n('cym',a+BL,60,0,90); n('tim',a+BL,10,'A#1',100); n('bd',a+BL,8,0,104); [n('xy',a+BL+4+q*2,2,('E6','A#5','F6','B5')[q%4],44) for q in range(22)]
    n('gl',a+SIL+10,16,'E6',34); [n('pz',a+SKC+q*6,4,p,42) for q,p in enumerate(('G2','D2'))]; slide(a+TRN,a+TRN+22,'D3',6,'bn',52); n('wb',a+TRN+23,2,1,64); n('bcl',a+TRN+26,20,'G#2',52); [n('pz',a+BK9+4+q*4,3,p,46) for q,p in enumerate(('F4','E4','D#4','D4','C#4'))]; ch('tr',a+BK9+22,24,'C#4 G4',34)
    # tickets, please
    a=A['c2']; ARR,BND,FRT,ASK,SR,HATU,SHOW,TKC,EAT,CNF,PNT=150,162,206,226,292,393,409,452,512,540,586
    [n('bn',a+(p0+q*16)*13,d*13*.55,p,54) for q in range(1) for p0,d,p in ST9 if p0<11.5]; [(n('wb',a+q*13,2,q%2,58),n('pzb',a+q*13,5,('G2','D2')[q%2],50)) for q in range(12)]; [ch('pz',a+6.5+q*13,3,'A#3 D4',36) for q in range(11)]; slide(a+BND,a+BND+16,'G3',-7,'bn',52); ch('tr',a+BND+10,34,'G3 C#4',34)
    ch('tb',a+FRT,16,'G1 D2 A#2',58); n('bcl',a+FRT,22,'G2',50); n('xy',a+ASK+2,3,'D5',50); n('bn',a+ASK+4,8,'D3',52); n('bn',a+ASK+15,18,'G3',54); [n('wb',a+ASK+22+q*6,1.6,0,44) for q in range(4)]
    [(n('xy',a+SR+q*13+7,3,up('A#4',(0,2,4,5,7,9,11)[q]),58),n('pz',a+SR+q*13,3,up('F3',(0,2,4,5,7,9,11)[q]),48),[n('st',a+SR+q*13+z*1.7,1.7,up('F4',z+(0,2,4,5,7,9,11)[q]),36) for z in range(4)]) for q in range(7)]; slide(a+HATU,a+HATU+10,'F4',12,'fl',54); [(n('tp',a+SHOW+f,d,p,58),n('gl',a+SHOW+f,8,up(p,12),46)) for f,d,p in((0,5,'F4'),(6,5,'A#4'),(12,18,'D5'))]; ch('hn',a+SHOW+12,18,'F3 A#3 D4',44)
    [n('cel',a+TKC+4+q*8,12,p,44) for q,p in enumerate(('F5','A#5','D6'))]; [n('bn',a+TKC+34+q*9,8,p,48) for q,p in enumerate(('D3','C#3','C3'))]; [(n('wb',a+f,2,q%2,84),n('sn',a+f,2,0,70),n('xy',a+f,3,('D6','A#5','G5','D5')[q],60)) for q,f in enumerate((512,519,526,532))]; [n('cel',a+CNF+4+q*4,12,p,40) for q,p in enumerate('A#6 G6 D6 A#5 G5 D5'.split())]; slide(a+CNF+14,a+CNF+38,'A#4',-8,'cl',50); ch('tb',a+PNT+2,16,'G1 D2 G2 A#2',74); n('tim',a+PNT+2,8,'G1',74); [n('bn',a+PNT+22+q*8,6,p,46) for q,p in enumerate(('D3','A#2','G2'))]
    # not through that door either
    a=A['c3']; OPN,VO,BK,T1,S1,T2,RB,RU,HIT,GIV=70,140,206,236,266,300,336,366,392,478; KS=(424,440,456)
    nt(a,9.,(('hn',-12),('vc',-12)),56,0,8,low='tu',ac='st',vc=42,dr=34,pad='sl',f1=a+OPN); n('cym',a+OPN,14,0,46); ch('tr',a+OPN+4,64,'G3 C#4 E4',46); [n('st',a+OPN+16+q*2,2,up('E5',(q%3)),40) for q in range(26)]; ch('tr',a+VO,60,'E5 F5 B5',34); slide(a+VO+10,a+VO+54,'A#6',-30,'fl',46); n('tri',a+VO+58,14,0,30)
    [n('pz',a+BK+10+q*6,3,p,48) for q,p in enumerate(('A#3','C4','D4','F4'))]; bup(a+T1,'F2',92,8); n('xy',a+T1,3,'F5',62); [n('vib',a+T1+3+z*3,4,('F5','E5')[z%2],44-2*z) for z in range(8)]; [n('pz',a+S1+2+q*5,3,p,50) for q,p in enumerate(('D4','E4','F4','G4','A4','A#4'))]; bup(a+T2,'D2',94,8); n('xy',a+T2,3,'D5',64); [n('st',a+T2+6+q*2,2,('A4','A#4')[q%2],46) for q in range(13)]
    [n('bn',a+RB+q*5,4,('G2','D2')[q%2],50) for q in range(6)]; [n('st',a+RU+q*1.6,1.6,up('F4',q//2),44+2*q) for q in range(16)]; roll(a+RU,a+HIT-1,'F2',40,92); slide(a+RU+6,a+HIT-1,'F4',17,'fl',58); bwa(a+HIT,14,'A#1',108); n('cym',a+HIT,24,0,76); n('bd',a+HIT,6,0,84); [(bup(a+f,p,90,7),n('wb',a+f,2,1,60)) for f,p in zip(KS,('D2','F2','A#2'))]
    slide(a+GIV,a+GIV+18,'D3',-10,'bn',48); n('bcl',a+GIV+26,20,'G2',42); th(a+GIV+46,12,(('cel',12),('fl',12)),44,0,14,low='pzb',ac='hp',vc=34,pad='sl',f1=a+689)
    # somebody's hand
    a=A['c4']; SEE,POV,PN,BL,CAB,SKD,STPD=30,52,100,136,172,206,286; n('cel',a+4,14,'F5',36); n('gl',a+SEE,12,'E6',46); ch('tr',a+SEE,24,'E4 A#4',44); [(n('tb',a+POV+q*8,8,('G1','G#1')[q%2],50+5*q),n('cb',a+POV+q*8,8,('G1','G#1')[q%2],52+5*q)) for q in range(6)]; roll(a+POV,a+PN,'G1',30,80); [n('st',a+PN+q*1.6,1.6,('D5','D#5','A#5','D#5')[q%4],50) for q in range(18)]; slide(a+PN+30,a+BL-2,'D4',10,'fl',50)
    bwa(a+BL,34,'A#1',116); n('cym',a+BL,34,0,76); n('pz',a+CAB+4,4,'C#5',50); n('bd',a+CAB+18,6,0,86); [n('vn',a+SKD+q*1.6,1.7,up('D6',-q//3),58) for q in range(48)]; [n('st',a+SKD+q*1.6,1.7,up('G#5',-q//3),54) for q in range(48)]; roll(a+SKD,a+STPD,'G1',84,50); ch('tb',a+STPD,8,'G1 D2 G#2',78); n('bd',a+STPD,6,0,80); [n('pz',a+STPD+22+q*9,3,'D4',44-3*q) for q in range(2)]; [(n('tu',a+STPD+44+q*15,6,'G1',56),n('xy',a+STPD+44+q*15,2,'D5',34)) for q in range(3)]; ch('tr',a+STPD+40,72,'G2 C#3',30)
    # toll. ticket
    a=A['d1']; RIS,UPP,OUT_,WLK,PAL,SAC,CLK,OU,SUC,GRB,HIT,LFT=20,92,128,160,214,372,404,430,470,524,560,584
    [(n('cb',a+RIS+q*12,12,p,56+5*q),n('tb',a+RIS+q*12,12,p,46+6*q),n('tu',a+RIS+q*12,12,p,46+6*q)) for q,p in enumerate(('G1','A#1','A1','C2','B1','D2'))]; roll(a+RIS,a+UPP-1,'G1',36,98); ch('tr',a+RIS+20,52,'G3 C#4 E4',46); ch('tb',a+UPP,22,'G1 D2 G2 C#3',104); ch('hn',a+UPP,22,'G3 C#4 E4',88); n('cym',a+UPP,40,0,86); n('tim',a+UPP,8,'G1',100); n('bd',a+UPP,8,0,96); [n('pz',a+UPP+6+q*8,3,'D3',40) for q in range(4)]; slide(a+OUT_,a+OUT_+20,'D4',-10,'cl',46)
    [n('bn',a+WLK+2+q*4.6,2.6,p,48) for q,p in enumerate('D3 G3 D3 G3'.split())]; [(n('bn',a+WLK+24+q*6,4,p,52),n('wb',a+WLK+24+q*6,2,q%2,50)) for q,p in enumerate(('G3','D3','G3'))]; n('bn',a+PAL-6,16,'A#3',50); n('xy',a+PAL-6,3,'A#5',48)
    for q,(t,w) in enumerate(((250,'t'),(276,'s'),(298,'t'),(316,'s'),(330,'t'),(342,'s'),(352,'t'))):
        if w=='t': n('tu',a+t,9,'G1',78+2*q); n('tb',a+t,9,'D2',70+2*q); n('tim',a+t,6,'G1',70+2*q); n('cb',a+t,9,'G1',70)
        else: n('bn',a+t,7,'G4',62+2*q); n('xy',a+t,3,'G5',58+2*q); n('ob',a+t,7,'D5',52+2*q); n('wb',a+t,2,1,60)
    [n('st',a+SAC+q*1.6,1.6,up('G4',q//3),40+2.*q) for q in range(18)]; slide(a+SAC,a+SAC+28,'G3',17,'bn',58); roll(a+SAC,a+CLK-2,'D2',34,84); n('wb',a+CLK,3,1,104); n('sn',a+CLK,3,0,90); n('xy',a+CLK,3,'G6',74); n('gl',a+CLK+14,10,'C#6',30)
    ch('tp',a+OU,34,'E5 A#5 D#6',92); ch('tb',a+OU,34,'G2 C#3 F3',92); [n('vn',a+OU+q*1.5,1.6,('E6','D#6')[q%2],70) for q in range(24)]; n('cym',a+OU,36,0,80); slide(a+SUC,a+SUC+20,'G2',-6,'tb',60); [n('tb',a+SUC+24+q*9,7,('C#2','D2')[q%2],48) for q in range(3)]; slide(a+GRB,a+HIT-2,'D5',-29,'vn',66); roll(a+GRB,a+HIT-1,'G1',40,96); ch('tb',a+HIT,10,'G1 D2 G#2 C#3',98); n('cym',a+HIT,24,0,80); n('bd',a+HIT,6,0,90); slide(a+LFT,a+LFT+52,'G2',17,'vc',60); [n('st',a+LFT+q*1.6,1.6,up('D4',q//3),42+.6*q) for q in range(34)]
    # a money box
    a=A['d2']; SH=(136,156,176,196); LO,HE,EA,GO_,EY=214,232,300,388,404; RAT=(326,340,352,364); nt(a,4.9,(('xy',12),('pic',12),('vn',0)),66,0,24,low='tu',ac='acc',vc=50,dr=48,f1=a+118); [slide(a+t,a+t+12,'G5',(-1)**q*17,'fl',50) for q,t in enumerate((10,34,58,82))]; slide(a+104,a+121,'G5',-24,'vn',62)
    [(n('tim',a+t,6,('G1','D2')[q%2],86),n('tb',a+t,7,('G1','D2')[q%2],78),n('bd',a+t,5,0,78),[n('gl',a+t+6+z*2,4,('D7','G6','A#6')[z],44) for z in range(3)]) for q,t in enumerate(SH)]; slide(a+199,a+210,'D5',-19,'cl',56); n('wb',a+211,2,1,60); [n('bn',a+HE+2+q*10,8,p,46) for q,p in enumerate(('G2','A#2','D3'))]; [n('hp',a+HE+34+q*4,10,p,46) for q,p in enumerate(('G4','A#4','D5','G5'))]; slide(a+EA,a+EA+16,'D3',12,'bcl',52)
    [(n('vib',a+t,8,p,56),n('gl',a+t+2,6,up(p,12),50),n('wb',a+t,2,0,50)) for t,p in zip(RAT,('D5','G5','D5','A#5'))]; [n('hp',a+GO_+q*1.5,10,up('A#3',z),50) for q,z in enumerate((0,4,7,12,16,19,24,28,31,36))]; ch('st',a+EY,64,'F4 A#4 D5 F5',52); ch('hn',a+EY,64,'A#2 F3 D4',52); [n('cel',a+EY+q*4,14,('F6','A#6','D7','A#6')[q%4],44) for q in range(14)]; n('cym',a+EY,50,0,50); n('gl',a+EY+10,30,'F7',52)
    # a ring
    a=A['d3']; POPF,SLD,PUT,SET,PSH,INS,WLK,HT,UPH,LKW,ALL,DNG=74,96,278,316,346,404,424,478,490,540,566,640
    [n('st',a+q*1.6,1.7,up('F4',q//5),46+.8*q) for q in range(45)]; slide(a+8,a+POPF-1,'A#2',17,'vc',64); roll(a+20,a+POPF-1,'F2',34,90); bup(a+POPF,'A#1',112,8); ch('tp',a+POPF,6,'F4 A#4 D5',80); n('cym',a+POPF,16,0,76); slide(a+POPF+2,a+POPF+12,'D5',14,'fl',56); [n('hp',a+88+q*2,12,p,50) for q,p in enumerate('A#3 D4 F4 A#4 D5 F5 A#5 D6'.split())]
    th(a+SLD+6,11.5,(('vn',12),('vc',0),('hn',0)),62,0,16,low='cb',ac='hp',vc=44,pad='st',leg=.98); [n('cel',a+SLD+10+q*23,12,p,40) for q,p in enumerate('F6 D6 A#6 G6 D#6 A#6 C7 F6'.split())]; slide(a+PUT+2,a+SET-6,'D4',-17,'fl',46); n('bd',a+SET-6,6,0,70); n('tu',a+SET-6,8,'A#1',66); [n('pz',a+SET+8+q*6,3,p,46) for q,p in enumerate(('F4','D4','F4'))]; n('wb',a+PSH,3,0,64); nt(a+PSH+6,8.,(('tp',0),('cl',0)),54,0,7,low='tu',ac='acc',vc=42,dr=32,f1=a+INS)
    [(n('vc',a+f,d,p,50),n('cel',a+f,20,up(p,24),34)) for f,d,p in((WLK,18,'F3'),(WLK+20,18,'A#3'),(WLK+40,30,'D4'),(HT+8,16,'C4'),(HT+26,36,'A#3'))]; ch('sl',a+INS+4,130,'G2 D3 A#3',28); ch('sl',a+LKW,60,'D#2 A#2 G3',30); n('ob',a+LKW+6,40,'G4',46); ch('sl',a+ALL,70,'F2 C3 A3',30); n('cl',a+ALL+10,24,'F4',44); n('cl',a+ALL+38,22,'D#4',42); [n('sn',a+DNG+8+q*2.,1.7,0,30+2*q) for q in range(25)]; slide(a+DNG+10,a+698,'F3',17,'hn',56)
    # does one bite gold
    a=A['d4']; HAH,RUB,TTH,BL,SIL,ANS,LUL,YWN,GON=20,52,96,150,176,206,392,560,616; slide(a+HAH,a+HAH+18,'A#2',-5,'tb',42); [n('xy',a+RUB+2+q*5,3,('D6','F6')[q%2],38) for q in range(8)]; [(n('cb',a+TTH+q*max(3.2,8-.6*q),4,('G1','G#1')[q%2],60+3*q),n('bn',a+TTH+q*max(3.2,8-.6*q),4,('G2','G#2')[q%2],52+3*q)) for q in range(9)]; [n('st',a+TTH+14+q*1.6,1.6,up('D5',q//4),44+q) for q in range(24)]
    bwa(a+BL,24,'A#1',114); n('cym',a+BL,24,0,70); n('gl',a+SIL+8,14,'F6',30); [(n('tu',a+ANS,30,'A#0',98),n('tb',a+ANS,30,'A#1',90),n('cb',a+ANS,30,'A#1',90),n('tim',a+ANS,14,'A#1',90)) ]; roll(a+ANS,a+ANS+30,'A#1',84,60)
    [bup(a+f,p,78,8) for f,p in((250,'F2'),(262,'A#2'),(318,'F2'),(326,'A#2'),(334,'D3'))]; [(n('tb',a+f,8,p,82),n('cb',a+f,8,up(p,-0),84),n('tim',a+f,5,p,70),n('tu',a+f,8,up(p,-12) if p!='F1' else p,80)) for f,p in((282,'F1'),(294,'A#1'),(350,'F1'),(358,'A#1'),(366,'D2'))]; ch('gt',a+376,12,'A#3 D4 F4',44)
    [(n('tu',a+LUL+p0*12,d*12*.9,up(p,-12),72),n('hn',a+LUL+p0*12,d*12*.95,up(p,-12),40)) for p0,d,p in TH9 if p0<12]; n('tu',a+LUL+12*12,20,'F3',62); [n('hp',a+LUL+q*6,12,up(TC[(q//8)%8][2].split()[(0,1,2,1)[q%4]],(0,12)[(q//4)%2]),40) for q in range(27)]; [ch('sl',a+LUL+q*48,46,TC[q][2],32) for q in range(4)]; [n('cel',a+LUL+q*24+12,16,('F6','D6','G6','D#6','C6','F6','A#5')[q],34) for q in range(7)]
    slide(a+YWN-28,a+YWN-4,'A#1',9,'tb',58); slide(a+YWN,a+YWN+26,'F2',-12,'tb',54); slide(a+YWN-28,a+YWN,'A#2',14,'vc',46); n('tb',a+YWN+34,20,'F1',44); [n('st',a+GON+2+q*2,2,up('F5',-q//2),36+.6*q) for q in range(35)]; slide(a+GON+6,a+GON+68,'F4',-24,'vc',56); roll(a+GON+20,a+689,'F1',26,80)
    # the shortest way
    a=A['d5']; SPN,RID,LCH,CAT,HRN,LND,STP,SNK,END,PU,HTT=24,74,276,352,384,432,486,520,660,720,780
    slide(a+2,a+SPN,'D5',-12,'vn',64); slide(a+SPN,a+SPN+12,'G4',12,'fl',62); n('cym',a+SPN+12,20,0,70); [n('sn',a+SPN+14+q*1.5,1.4,0,50+1.6*q) for q in range(8)]; nt(a+38,7.,(('tp',0),('vn',12),('hn',0),('pic',12)),74,0,32,low='tu',ac='hn',vc=54,dr=60,pad='st'); [n('tim',a+38+q*14,5,('G1','D2')[q%2],72) for q in range(16)]
    roll(a+262,a+LCH,'D2',60,104); n('cym',a+LCH,60,0,86); ch('st',a+LCH,74,'A#4 D5 F5 A#5',62); ch('hn',a+LCH,74,'A#2 F3 D4 F4',62); [n('hp',a+LCH+q*3,16,up('A#2',(0,7,12,16,19,24,28,31,36,40,43,48)[q%12]),50) for q in range(24)]; [(n('vn',a+LCH+4+q*18,17,p,66),n('fl',a+LCH+4+q*18,17,p,52)) for q,p in enumerate(('F5','A#5','D6','F6'))]
    n('gl',a+CAT,30,'A#6',72); n('vib',a+CAT,24,'A#5',70); ch('tb',a+CAT,8,'A#1 F2 D3',84); n('cym',a+CAT,20,0,70); slide(a+CAT+10,a+HRN-2,'F5',-12,'vn',56); bwa(a+HRN,44,'A#1',116); [n('st',a+HRN+q*1.6,1.6,up('F5',-q//4),54) for q in range(29)]; ch('tb',a+LND,10,'A#1 F2 A#2 D3',104); n('bd',a+LND,8,0,106); n('cym',a+LND,40,0,92); n('tim',a+LND,8,'A#1',100); [(n('bd',a+LND+f,4,0,v),n('tu',a+LND+f,5,'F1',v-10)) for f,v in((20,72),(31,56))]; n('tri',a+LND+66,10,0,30)
    [(n('hn',a+SNK+4+p0*13,d*13*.96,up(p,-12),50),n('vc',a+SNK+4+p0*13,d*13*.96,up(p,-24),50)) for p0,d,p in TH9 if p0<8]; [ch('sl',a+SNK+4+q*52,50,TC[q][2],32) for q in range(2)]; ch('sl',a+SNK+108,50,'D#3 A#3 G4',26); n('gl',a+END-20,16,'F6',34)
    th(a+PU-26,13,(('cl',0),('cel',12)),48,16,31,low='pzb',ac='hp',vc=36,pad='sl',f1=a+898); [n('pz',a+HTT+q*4,3,p,44) for q,p in enumerate(('F4','A#4'))]; [n('bn',a+HTT+36+q*9,6,('D3','G2','D3')[q],44) for q in range(3)]
    # rules are rules
    a=A['e1']; ASK,SHR,BKO,IDEA,MEA,TIE,CLK,LFT,UP9,HD,SAN=86,128,166,330,346,402,442,470,512,560,600; PG=(186,226,266,306)
    [(n('bn',a+4+p0*13,d*13*.5,p,44),) for p0,d,p in ST9 if p0<6]; [n('pzb',a+4+q*13,5,('G2','D2')[q%2],42) for q in range(6)]; n('bn',a+ASK,8,'D3',50); n('bn',a+ASK+11,16,'G3',50); slide(a+SHR-16,a+SHR+8,'A#4',-7,'cl',44); ch('sl',a+SHR,36,'G2 D3 A#3',30); n('ob',a+SHR+14,20,'D4',40)
    [(n('wb',a+f,2,0,50),[n('bn',a+f+8+z*6,5,p,46) for z,p in enumerate(P9)]) for f,P9 in zip(PG,(('G2','A#2','D3'),('G2','A#2','C#3'),('A2','C3','F3'),('A#2','D3','F3')))]; [n('pz',a+PG[1]+26+q*4,3,p,44) for q,p in enumerate(('C#4','C4'))]; n('gl',a+IDEA,26,'A#6',60); ch('hp',a+IDEA,20,'A#3 D4 F4 A#4',52); n('cel',a+IDEA+4,20,'F6',50)
    [(n('bn',a+MEA+2+p0*9,d*9*.55,up(p,3),52),n('cl',a+MEA+2+p0*9,d*9*.55,up(p,15),44)) for p0,d,p in ST9 if p0<10]; [(n('wb',a+MEA+2+q*9,2,q%2,44),n('pzb',a+MEA+2+q*9,5,('A#2','F2')[q%2],48)) for q in range(11)]; (n('wb',a+CLK,3,1,92),n('sn',a+CLK,2,0,70),n('xy',a+CLK,3,'A#5',66)); ch('gt',a+CLK+12,14,'A#3 D4 F4',50); [n('fl',a+LFT+4+q*4,4,p,46) for q,p in enumerate('A#4 C5 D5 D#5 F5 G5 A5 A#5 C6 D6'.split())]; slide(a+LFT,a+UP9,'F2',17,'bcl',48)
    th(a+UP9+4,11.5,(('cl',0),('vn',0)),54,0,16,low='pzb',ac='gt',vc=40,pad='sl',f1=a+698); n('gl',a+UP9+2,16,'F6',42); [n('pic',a+SAN+20+q*6,3,p,40) for q,p in enumerate(('D6','F6','D6'))]
    # twenty pictures
    a=A['e2']; PUL,RD,HO,CN,SG,CPE,SLP=30,150,170,236,330,380,430; n('bn',a+6,10,'F3',46); n('bn',a+18,10,'A#3',46); [(n('xy',a+PUL+6*(q+1)*.97,3,p,50),n('pz',a+PUL+6*(q+1)*.97,3,up(p,-12),44)) for q,p in enumerate('G4 A#4 D5 F#4 A4 C5 G4 A#4 D5 F5 D5 A#4 C5 D#5 G5 D5 C5 A4 A#4'.split())]; ch('gt',a+RD,14,'A#3 D4 F4',50); n('gl',a+RD,16,'A#6',50)
    [n('cel',a+HO+2+p0*13,d*13,up(p,12),50) for p0,d,p in TH9 if p0<5]; [n('hp',a+HO+2+q*13,16,p,36) for q,p in enumerate(('A#3','F4','A#3','F4'))]; ch('sl',a+HO,62,'A#2 F3 D4',30); [n('xy',a+CN+6+q*4,3,up('A#4',q),40+q) for q in range(20)]; n('wb',a+CN+88,2,1,50); slide(a+SG-2,a+SG+22,'F4',-7,'cl',46); n('bcl',a+SG+26,18,'A#2',40); [(n('vc',a+CPE+f,d,p,48)) for f,d,p in((4,14,'F3'),(18,14,'A#3'),(32,18,'D4'))]; ch('sl',a+CPE,50,'A#2 F3',28)
    F0=a+SLP+2; tn(TH9,TC,F0,11,(('cel',12),('cl',0)),46,0,16,low=None,ac='hp',vc=34,pad='sl'); tn(TH9,TC,F0+176,11,(('vn',0),('fl',12),('cel',12)),54,16,32,low='cb',ac='hp',vc=42,pad='st',leg=.96); [(n('tu',F0+q*44,9,('A#1','G1','D#2','F2','A#1','D#2','F2','A#1')[q],56),n('tu',F0+22+q*44,7,('F2','D2','A#1','C2','F2','C2','C2','F2')[q],44)) for q in range(8)]
    a=A['e3']; n('gl',a+264,24,'F6',36); ch('sl',a+264,44,'A#2 F3 D4',30); bup(a+306,'A#1',72,9); n('pzb',a+306,8,'A#1',56); ch('gt',a+306,14,'A#3 D4 F4',44)
    b=BND_; b.c.ev=[v for v in b.c.ev if v[1]<N/24.+1.5]
    from snd2d import Cue,save_music
    import soundfile as sf,numpy as np
    CUTS=[0,A['a3'],A['a5'],A['b2'],A['c1'],A['c3'],A['d1'],A['d3'],A['d5'],A['e1'],A['e2'],N]; PCS=[]
    for q,(f0,f1) in enumerate(zip(CUTS,CUTS[1:])):
        out=E+'lb_m%d.wav'%q; PCS.append((f0,f1,out)); pid=os.fork()
        if pid==0:
            c=Cue('lb%d'%q,(f1-f0)/24.); c.ev=[(i,t-f0/24.,d,p,v) for i,t,d,p,v in b.c.ev if f0/24.-.06<=t<f1/24.-.06 or (q==0 and t<0)]; save_music(c,out,tail=3.); os._exit(0)
        assert os.waitpid(pid,0)[1]==0,'piece %d'%q
    y=None
    for f0,f1,out in PCS:
        x,sr=sf.read(out,dtype='float32',always_2d=True)
        if y is None: y=np.zeros((int((N/24.+3.)*sr)+sr,2),np.float32)
        o_=int(f0/24.*sr); m=min(len(x),len(y)-o_); y[o_:o_+m]+=x[:m]; os.remove(out)
    sf.write(E+'lb_music.wav',y[:int((N/24.+1.)*sr)],sr)
from snd_sk import out32
i0=src.index("def mix():"); i1=src.index("    # ---- the van"); HEAD=src[i0:i1].replace("Kit('wm',N)","Kit('lb',N)")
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
    lp=lambda f0,f1,nm,db=-12,r=1.,pan=0.,**q:F(f0,nm,db,r,pan,cut=f1-f0,loop=1,**{**dict(fi=.2,fo=.3,room=0),**q})
    peg=lambda f,db=-8,pan=0.,r=1.:clack(f,db,pan,1.5*r); toot=lambda f,db=-9,r=1.,pan=0.,c=18:F(f,'whi2',db,r,pan,cut=c,fo=.2); gig=lambda f,db=-9,r=.8:F(f,'laugh_07',db,r,0,cut=20)
    # ---- washing day
    W9={}; [W9.setdefault('_'.join(z for z in os.path.basename(q)[:-4].split('_') if not z.isdigit()),[]).append(q) for q in sorted(_g.glob('/home/claude/show/sfx/*.wav'))]; [F.d.__setitem__(k9,v9) for k9,v9 in W9.items() if k9 not in F.d]; [F.d.__setitem__(os.path.basename(q)[:-4],[q]) for v9 in W9.values() for q in v9 if os.path.basename(q)[:-4] not in F.d]
    EB='/home/claude/show/sfx/esc/'; F.d['idle']=['/home/claude/show/sfx/ton/engine_02.flac','/home/claude/show/sfx/ton/engine_03.flac']; F.d['busgo']=[EB+'engine_1_18527_B.flac',EB+'engine_1_18527_A.flac']; F.d['church']=[EB+'church_bells_1_21421_A.flac']; F.d['tut']=['/home/claude/show/sfx/fc/horn_%02d.flac'%q for q in(2,3)]; F.d['tut']=[q for q in F.d['tut'] if os.path.exists(q)] or F.d['horn']; F.d['stopb']=['/home/claude/show/sfx/fc/ding_3.flac']; F.d['coin9']=['/home/claude/show/sfx/fc/metal_spinning_17.flac']; F.d['typ']=['/home/claude/show/sfx/fc/metal_latch_%d.flac'%q for q in(1,6,8)]
    eng=lambda f0,f1,db=-14,r=1.,pan=0.,**q:lp(f0,f1,'idle',db,r,pan,**q)
    go=lambda f,db=-7,r=1.,pan=0.,c=90,**q:F(f,'busgo',db,r,pan,cut=c,**{**dict(fi=.5,fo=1.),**q})
    pf=lambda f,db=-7,pan=0.,r=1.:F(f,'hiss',db,.9*r,pan,cut=14,fo=.3)                 # doors
    clk=lambda f,db=-1,pan=0.:(F(f,'typ',db+6,.8,pan,cut=6),P(f,RP+'metalClick',db-4,1.4,pan))   # clack
    ped=lambda f,db=-8,r=.5,c=30:F(f,'tut',db,r,0,cut=c,fo=.2,room=.8)
    sn=lambda f,db=-12,r=1.5,c=20,pan=-.3:F(f,'snore',db,r,pan,cut=c,fi=.15,fo=.2)
    brk=lambda f,db=-5,r=1.,c=30:F(f,'skid_tyre',db,r,0,cut=c,fo=.25)
    leaf=lambda f,db=-12,r=1.,pan=0.:F(f,'crumple',db,1.3*r,pan,cut=9)
    brd=lambda a,*fs:[F(a+f,'bird',-22,1.+.1*(q%3),(-1)**q*.5,cut=22) for q,f in enumerate(fs)]
    a=A['a1']; UPS,CUT,BUS,OPEN=122,262,356,440; brd(a,20,64,280,330); [step(a+UPS+58+q*7.5,-15,1.2,0) for q in range(11)]; [step(a+CUT+2+q*7,-13,1.2,-.4+.05*q) for q in range(12)]; F(a+CUT+102,'gasp_04',-13,1.5,.1,cut=26,fi=.2,fo=.2); go(a+BUS-6,-9,1.,-.4,70); brk(a+BUS+40,-14,1.2,20); eng(a+BUS+56,a+470,-17,1.); pf(a+BUS+62,-9); pf(a+OPEN,-9); F(a+OPEN+4,'door',-13,1.2,.2,cut=10)
    a=A['a2']; T1,FL1,T2,RN,HIT,SIP,PRS,CL9,POPI=20,56,112,212,262,292,334,352,384; eng(a,a+470,-20,1.); [step(a+2+q*5,-14,1.2) for q in range(4)]; F(a+T1,'clang',-4,1.2,0,cut=18); F(a+T1,'thud',-7,1.2,0); [step(a+T1+22+q*6,-13,1.1) for q in range(3)]; [step(a+T2+q*5,-14,1.2) for q in range(5)]; F(a+T2+28,'clang',-5,1.05,0,cut=18); F(a+T2+34,'creak',-9,1.3,0,cut=20); F(a+T2+56,'suck_pop',-6,1.1,0,cut=10); step(a+T2+70,-9,.9)
    [step(a+RN+q*4,-13+q,1.3) for q in range(6)]; [step(a+RN+34+q*2.6,-10+q,1.3) for q in range(6)]; F(a+HIT,'clang',1,.9,0,cut=30); F(a+HIT,'thud',0,.8,0); F(a+HIT+4,'creak',-9,.8,0,cut=16); F(a+SIP+8,'sip',-7,1.,-.1,cut=24); P(a+PRS+2,RP+'metalClick',-5,.9,.3); pf(a+CL9,-7); [F(a+CL9+6+q*8,'creak',-7+q,.9+.15*q,0,cut=9) for q in range(3)]; F(a+POPI,'cork',0,.8,0,cut=10); F(a+POPI,'boing_01',-3,.7,0,cut=26); F(a+POPI+4,'boing_02',-8,.8,.1,cut=26); pf(a+POPI+26,-14); go(a+POPI+34,-10,1.,.2,54)
    a=A['a3']; SIT,TK,YA,SL,B1,B2,LAND=286,318,364,404,440,486,516; eng(a,a+560,-25,.9); [step(a+3+q*6.5,-15,1.1,.4-.02*q) for q in range(42) if not 26<=3+q*6.5<36 and 3+q*6.5<276]; F(a+26,'clang',-7,1.5,.2,cut=22); F(a+94,'whoosh',-11,1.5,.1,cut=8); F(a+99,'pop',-13,.7,.1,cut=6); [F(a+150+q*8,'flap',-19,1.8,0,cut=5) for q in range(6)]; F(a+222,'pop',-3,1.,0,cut=8); F(a+226,'squish',-9,1.4,0,cut=8); F(a+SIT,'thud',-4,.7,-.3); F(a+SIT,'creak',-9,.8,-.3,cut=14); [F(a+SIT+9+q*2,'thud',-13,1.3,.1*q) for q in range(3)]; leaf(a+TK+4,-14); F(a+YA+4,'gasp_04',-11,1.5,-.2,cut=28,fi=.2,fo=.2); [sn(a+b_-10,-13) for b_ in(B1,B2)]; air(a+B2+6,-10,1.3,0,14); F(a+LAND,'pop',-13,.6,.3,cut=6); leaf(a+LAND+10,-17)
    a=A['a4']; PER,B0,EXT,INS=44,18,240,332; eng(a,a+EXT,-27,.9); [sn(a+B0+q*44-10,-15) for q in range(5)]; [pf(a+B0+44*(q+1)-3,-19) for q in range(3)]; lp(a+EXT,a+690,'wind',-28,1.); go(a+EXT+4,-8,1.,-.2,120); eng(a+INS,a+INS+56,-23,.95); sn(a+INS+20,-14); [F(a+f,'bark',db,1.25,.3,cut=10) for f,db in((INS+10,-15),(INS+24,-13),(INS+40,-16),(INS+60,-9),(INS+78,-8),(INS+94,-10),(INS+112,-13))]; go(a+INS+56,-12,.95,.6,60); [step(a+INS+76+q*4.5,-14,1.3,.1*q) for q in range(8)]; F(a+560,'whine' if 'whine' in F.d else 'gasp',-20,1.6,.4,cut=16)
    a=A['a5']; STP,OUTT,OFFL,LFT,HEAD,UPO,PAT,GO,BNK,HAT,DOOR,LGT=64,96,150,296,330,372,430,470,516,530,616,640; go(a,-10,.95,-.3,60); brk(a+44,-17,1.,16); eng(a+40,a+OFFL-6,-19,1.); pf(a+STP,-10); pf(a+OUTT-14,-10); [step(a+OUTT+q*9,-11,.9,.3) for q in range(3)]; F(a+OFFL-6,'switch_click',-9,1.,.1); F(a+OFFL-4,'engine',-13,.8,0,cut=8,fo=.3); pf(a+OFFL,-13); [step(a+OUTT+64+q*9,-11-.5*q,.9,.2-.1*q) for q in range(11)]; lp(a+OFFL,a+LGT,'wind',-27,.9)
    [F(a+196+q*8.4,'church',-13,1.,-.5,cut=30,fo=1.,room=1.2) for q in range(12)]; [F(a+LFT-20+q*7,'thud',-15,1.4,-.2) for q in range(3)]; F(a+LFT,'creak',-12,.6,-.2,cut=16); F(a+LFT+4,'crumple',-13,.7,-.2,cut=14); [F(a+HEAD+9+q*5.7,'snort',-17,1.9,-.2,cut=5) for q in range(5)]; air(a+UPO,-11,.9,-.1,10); F(a+UPO+16,'thud',-4,.7,-.1); [F(a+UPO+22+q*5,'flap',-10,1.2,-.1,cut=6) for q in range(5)]; F(a+UPO+54,'knock',-5,.5,-.2,cut=10); [F(a+PAT+3+q*10,'thud',-10,1.3,-.2) for q in range(4)]; [step(a+GO+3+q*7,-12,.8,-.1) for q in range(6)]; F(a+BNK,'clang',-3,1.35,0,cut=34); F(a+BNK,'thud',-8,1.2,0); [step(a+HAT+36+q*6,-12,.8,.1+.03*q) for q in range(8)]; pf(a+DOOR-30,-11); step(a+DOOR,-9,.8,.3); pf(a+LGT-6,-12); F(a+LGT,'switch_click',-8,1.,.1); F(a+LGT+4,'busgo',-9,.8,0,cut=30,fi=.1,fo=.4); eng(a+LGT+18,a+700,-14,1.)
    a=A['b1']; ON,EYE,L1,L2,ROT,CR1,CR2,CAPF,WAT,GLN,CUT,R0=14,62,84,106,128,164,184,200,226,300,352,372; eng(a,a+520,-25,.9); [F(a+f,'switch_click',-13,1.4,.2) for f in(ON,ON+8,ON+16)]; [sn(a+10+q*44,-17) for q in range(8)]; [F(a+L+8,'thud',-4,.9,0) or step(a+L+8,-6,.8) for L in(L1,L2)]; [air(a+L,-12,1.2,0,8) for L in(L1,L2)]; cloth(a+ROT,-8); [F(a+c_,'crunch_nut',-3,1.,0,cut=6) for c_ in(CR1,CR2)]; F(a+CAPF,'thud',-14,1.6,0); [P(a+WAT+8+q*6,RP+'metalClick',-19,2.2,.1) for q in range(10)]; [F(a+R0+q*6,'ratchet',-11,1.1,0,cut=6) for q in range(14)]; F(a+R0+84,'ding',-9,1.,0,cut=40)
    a=A['b2']; HNK,OPN,GO=56,74,128; eng(a,a+GO,-17,1.); ped(a+HNK,-5,.8,14); ped(a+HNK+18,-4,.8,14); F(a+OPN,'creak',-6,.6,0,cut=26); [F(a+OPN+q*5,'whoosh',-12,.8+.05*q,(-.4,.4)[q%2],cut=16) for q in range(6)]; [F(a+OPN+22+q*5,'thud',-9,.6,(-.5,.5)[q%2]) for q in range(5)]; F(a+OPN+20,'clang',-10,.8,0,cut=16); go(a+GO,-5,1.,0,110)
    a=A['b3']; go(a,-12,1.,-.3,24); [pf(a+q+12,-13) for q in(0,112,222,372)]; [go(a+q-6,-15,1.05,-.3,24) for q in(112,222,372)]; F(a+24,'splash',-5,.8,.3,cut=30); [F(a+30+q*20,'frog_4_99644_A' if 'frog_4_99644_A' in F.d else 'drip',-19,1.,(-.6,.6)[q%2],cut=16) for q in range(3)]; lp(a+30,a+110,'drip',-14,1.2,.3); [clk(a+f,1 if q<4 else 2,.2) for q,f in enumerate((62,170,272,338,438))]; F(a+170,'glass_07',-12,1.4,.2,cut=10); lp(a+112,a+222,'wind',-18,1.1); F(a+134,'thud',-13,1.4,.4); F(a+294,'cork',-8,.8,.3,cut=8); F(a+324,'squish',-8,1.,.3,cut=10); [step(a+372+76+q*4,-7,.6,.3) for q in range(3)]; F(a+372+88,'squeak_01',-7,.6,.2,cut=10); F(a+372+94,'cloth_rustle' if 'cloth_rustle' in F.d else 'flap',-6,.8,.2,cut=12); F(a+476,'thud',0,.6,.1); [F(a+478+q*6,'creak',-6,.6+.1*q,.1,cut=12) for q in range(3)]
    a=A['c1']; JLT,WK,LOOKR,B_,LOW,HI,C_,PAN,D_,BL,EE,SIL,SKC,TRN,BK9=34,44,104,150,166,204,262,300,430,470,536,548,592,612,668; eng(a,a+716,-26,.95); sn(a,-14); F(a+JLT,'thud',-6,.6,0); F(a+JLT,'creak',-10,.7,0,cut=12); leaf(a+JLT+6,-8,.8); leaf(a+JLT+22,-13); F(a+WK+22,'gasp_04',-13,1.5,-.2,cut=26,fi=.2,fo=.2); [leaf(a+LOW+q*7,-13) for q in range(2)]; [air(a+PAN+f,-20,1.6,p_,6) for f,p_ in((10,-.2),(20,0))]; F(a+PAN+40,'bubble',-17,1.4,0,cut=14); lp(a+PAN,a+PAN+44,'drip',-20,1.3,.1); F(a+D_+6,'gasp',-4,1.2,-.1,cut=40,fi=.1)
    ped(a+BL,1,.42,60); lp(a+BL,a+EE,'wind',-7,.8,0.,fi=.02,fo=.3); [F(a+BL+4+q*9,'flap',-6,1.+.1*q,(-.4,.4)[q%2],cut=9) for q in range(6)]; [F(a+BL+3+q*7,'ding',-19,1.5+.2*(q%3),(-.5,.5)[q%2],cut=10) for q in range(7)]; [F(a+EE+2+q*9,'thud',-13-2*q,1.3,(-.2,.3,.1)[q]) for q in range(3)]; [F(a+EE+8+q*7,'squeak_0%d'%(1+q),-19,1.6,(-.3,.2,.4)[q],cut=5) for q in range(3)]; [F(a+TRN+q*7,'creak',-6,.7+.1*q,.1,cut=8) for q in range(3)]; F(a+TRN+23,'crunch_nut',-8,.9,.1,cut=6); F(a+BK9+12,'gulp',-8,1.4,0,cut=14)
    a=A['c2']; ARR,BND,FRT,ASK,SR,HATU,SHOW,TKC,EAT,CNF,PNT=150,162,206,226,292,393,409,452,512,540,586; eng(a,a+640,-27,.95); [F(a+q*13,'footstep_heel',-3,.9,.5-.06*q) for q in range(12)]; F(a+BND,'creak',-11,.8,0,cut=16); cloth(a+BND+4,-13); cloth(a+ASK,-9); [F(a+ASK+22+q*6,'flap',-17,1.6,.1,cut=4) for q in range(4)]
    [(F(a+SR+q*13+4,'pop',-13,1.1+.08*q,(.2,-.2)[q%2],cut=6),cloth(a+SR+q*13,-13)) for q in range(7)]; F(a+SR+26,'squish',-14,1.3,.2,cut=6); [F(a+SR+13+20+q*3,'glass_07',-21,2.,-.3,cut=5) for q in range(3)]; F(a+SR+78+8,'frog_4_99644_A' if 'frog_4_99644_A' in F.d else 'squeak_01',-10,1.2,.2,cut=14); air(a+HATU,-13,1.4,0,8); leaf(a+TKC+2,-10); [clk(a+f,2,.0) for f in(512,519,526,532)]; [leaf(a+f+2,-12,1.2) for f in(512,519,526,532)]; lp(a+CNF,a+CNF+36,'flap',-24,2.2); air(a+PNT-2,-8,.9,.1,12); cloth(a+PNT,-7)
    a=A['c3']; OPN,VO,BK,T1,S1,T2,RB,RU,HIT,GIV=70,140,206,236,266,300,336,366,392,478; KS=(424,440,456); go(a,-9,.95,0,80); pf(a+OPN,-6); lp(a+OPN+4,a+VO,'wind',-8,1.,0.,fi=.1,fo=.05); lp(a+VO,a+BK,'wind',-13,.7); [air(a+VO+q*14,-16,.7,0,14) for q in range(4)]; P(a+VO+10,RP+'metalClick',-13,1.8,.2); [F(a+VO+16+q*7,'whistle_fall',-19-q,1.3,0,cut=12) for q in range(1)]; lp(a+BK,a+690,'wind',-17,1.); eng(a+BK,a+690,-22,1.)
    [step(a+BK+q*5,-12,1.2) for q in range(6)]; F(a+T1,'clang',-4,1.2,0,cut=18); F(a+T1,'thud',-7,1.2,0); [step(a+S1+q*5,-13,1.2) for q in range(3)]; F(a+T2,'clang',-5,1.05,0,cut=18); [F(a+T2+6+q*9,'creak',-9,1.2,0,cut=9) for q in range(3)]; [F(a+RB+q*5,'footstep_heel',-10,1.,-.1*q) for q in range(6)]; [F(a+RU+q*3.6,'footstep_heel',-9+q*.6,1.1,-.5+.08*q) for q in range(7)]; F(a+HIT,'clang',1,.85,0,cut=30); F(a+HIT,'boing_01',-2,.65,0,cut=26); F(a+HIT,'thud',0,.7,0); [(F(a+f,'thud',-3,1.,0),F(a+f+1,'boing_02',-13,1.3,.1,cut=14)) for f in KS]; F(a+GIV,'gasp_04',-7,1.,-.1,cut=30,fi=.1,fo=.3); F(a+GIV+8,'creak',-12,.7,-.1,cut=16); [F(a+GIV+44+q*30,'gasp',-20,1.1,-.1,cut=12) for q in range(3)]
    a=A['c4']; SEE,POV,PN,BL,CAB,SKD,STPD=30,52,100,136,172,206,286; lp(a,a+CAB,'wind',-15,1.); eng(a,a+SKD,-21,1.); F(a+SEE,'gasp',-7,1.4,.1,cut=10); [cloth(a+PN+q*6,-10) for q in range(4)]; F(a+BL-14,'gasp',-7,1.2,0,cut=14); ped(a+BL,0,.42,38); F(a+CAB+4,'squeak_02',-9,1.4,0,cut=6); F(a+CAB+16,'thud',-1,.7,0); brk(a+SKD,1,.85,44); brk(a+SKD+34,-1,.75,44); [F(a+SKD+6+q*8,'clang',-13,1.+.1*(q%3),(-.4,.4)[q%2],cut=9) for q in range(8)]; F(a+STPD,'thud',-1,.6,.2); F(a+STPD+2,'creak',-6,.6,.2,cut=20); pf(a+STPD+8,-8); [F(a+STPD+44+q*15,'thud',-7,.6,.5) for q in range(3)]
    a=A['d1']; RIS,UPP,OUT_,WLK,PAL,SAC,CLK,OU,SUC,GRB,HIT,LFT=20,92,128,160,214,372,404,430,470,524,560,584; lp(a,a+640,'wind',-26,.9); lp(a+RIS,a+UPP+10,'rumble',-1,.8,.3,fi=.8,fo=.5); [F(a+RIS+10+q*8,'thud',-9,.5+.05*(q%4),.3+.2*(q%2)) for q in range(9)]; F(a+UPP,'boom_02',0,.8,.3,cut=24); F(a+UPP+2,'thud',1,.5,.3); [F(a+UPP+5+q*7.9,'thud',-10,.7,.2) for q in range(4)]; [F(a+OUT_+q*6,'squeak_0%d'%(1+q),-13,.9,-.1,cut=6) for q in range(3)]; step(a+WLK-8,-6,.9); [cloth(a+WLK+2+q*5,-9) for q in range(4)]; [F(a+WLK+24+q*6,'footstep_heel',-7,.9,0) for q in range(3)]
    [(F(a+t,'thud',-1,.5,.3),F(a+t,'rumble',-9,.8,.3,cut=12,fo=.2)) if w=='t' else (cloth(a+t,-7),F(a+t,'footstep_heel',-10,1.1,-.1)) for t,w in((250,'t'),(276,'s'),(298,'t'),(316,'s'),(330,'t'),(342,'s'),(352,'t'))]; F(a+SAC,'balloon_let_out_air' if 0 else 'gasp',-5,.8,-.1,cut=26,fi=.2); clk(a+CLK,5,.1); F(a+CLK,'crunch_nut',1,.8,.1,cut=8); F(a+OU,'roar',3,.62,.2,cut=44,fo=.3,room=1.); lp(a+OU,a+OU+36,'wind',-5,.8,0.,fi=.05,fo=.3); F(a+SUC+4,'suck_pop',-4,.5,.3,cut=16); [F(a+SUC+12+q*12,'gasp',-9,.55,.3,cut=12) for q in range(3)]; F(a+GRB,'whoosh',-1,.6,-.1,cut=40,fi=.3); [F(a+GRB+q*4,'footstep_heel',-10,1.3,.1-.05*q) for q in range(8)]; F(a+HIT,'crash_metal',-3,.8,-.2,cut=26); F(a+HIT,'thud',1,.6,-.2); [F(a+LFT+q*13,'creak',-6,.5+.05*q,-.2,cut=14) for q in range(4)]
    a=A['d2']; SH=(136,156,176,196); LO,HE,EA,GO_,EY=214,232,300,388,404; RAT=(326,340,352,364); [F(a+4+q*9.5,('clang','thud','crash_plates','thud')[q%4],-7,1.+.12*(q%3),(-.5,.5)[q%2],cut=12) for q in range(12)]; [F(a+8+q*24,'coin9',-14,1.2,(-.4,.4)[q%2],cut=22) for q in range(5)]; [F(a+10+q*12,'whoosh',-8,.9,(-.6,.6)[q%2],cut=14) for q in range(9)]; [F(a+t,'creak',-13,.7,0,cut=14) for t in(20,66,104)]; F(a+30,'cow2',-17,1.4,.2,cut=12); F(a+76,'gasp',-9,1.1,-.2,cut=10)
    [(F(a+t-2,'whoosh',-3,.7,-.1,cut=16),F(a+t+4,'crash_metal',-6,1.1,-.1,cut=12),F(a+t+4,'thud',-3,.6,-.1)) for t in SH]; [F(a+t+12,'glass_07',-11,1.7,.1,cut=8) for t in(140,164,183)]; F(a+172,'thud',-13,1.6,.1); F(a+211,'thud',-3,1.1,.1); F(a+218,'gasp',-9,1.1,.1,cut=9); F(a+EA,'whoosh',-7,.7,.1,cut=22); [(F(a+t,'crash_metal',-10,1.3,.1,cut=9),F(a+t+1,'coin9',-17,1.4,.1,cut=9)) for t in RAT]; F(a+GO_,'gasp',-3,.5,.3,cut=16); F(a+EY,'whoosh',-13,.5,0,cut=30,fi=.4)
    a=A['d3']; POPF,SLD,PUT,SET,PSH,INS,WLK,HT,UPH,LKW,ALL,DNG=74,96,278,316,346,404,424,478,490,540,566,640; lp(a,a+INS,'wind',-22,.95); [F(a+6+q*11,'creak',-9+q,.8+.12*q,0,cut=12) for q in range(6)]; F(a+40,'tube_expanding_11' if 'tube_expanding_11' in F.d else 'creak',-9,1.,0,cut=24); F(a+POPF,'cork',2,.7,.1,cut=12); F(a+POPF,'boing_01',-2,.7,.1,cut=26); F(a+POPF+2,'whoosh',-4,.9,.4,cut=16); F(a+SLD+2,'squeak_03',-7,.6,0,cut=14); F(a+SLD+12,'thud',-11,1.2,0); [F(a+SLD+20+q*16,'ding',-23,1.6,.2,cut=16) for q in range(3)]; F(a+202,'gasp_04',-7,.5,.2,cut=40,fi=.3,fo=.3); F(a+PUT+6,'whoosh',-9,.6,0,cut=26,fi=.2); F(a+SET-6,'thud',0,.55,-.1); F(a+SET-5,'creak',-7,.6,-.1,cut=16); F(a+PSH,'hit',-2,.7,-.3,cut=8); pf(a+PSH-6,-9); go(a+PSH+4,-6,1.,0,60)
    eng(a+INS,a+700,-26,.9); [F(a+WLK+2+q*10,'footstep_heel',-9,.85,.3-.1*q) for q in range(5)]; cloth(a+HT,-13); F(a+LKW+6,'gasp_04',-15,.9,-.2,cut=30,fi=.3,fo=.3); F(a+ALL+30,'squeak_01',-22,1.8,.3,cut=5); clk(a+DNG-2,-6,-.1); F(a+DNG,'stopb',2,1.,-.1,cut=60,fo=.5); F(a+DNG,'glass_ding',-7,1.2,-.1,cut=24); brk(a+DNG+22,-9,1.,30)
    a=A['d4']; HAH,RUB,TTH,BL,SIL,ANS,LUL,YWN,GON=20,52,96,150,176,206,392,560,616; lp(a,a+690,'wind',-26,.9); F(a+HAH,'gasp_04',-2,.45,.2,cut=26,fi=.1,fo=.3); [F(a+RUB+2+q*5.2,'squeak_0%d'%(1+q%5),-8,.8+.1*(q%2),.1,cut=6) for q in range(8)]; F(a+TTH,'creak',-9,.45,.3,cut=30); F(a+TTH+20,'gasp',-7,.45,.3,cut=26,fi=.2); [F(a+TTH+12+q*9,'squeak_toy' if 0 else 'gasp',-14,1.7,-.2,cut=6) for q in range(4)]; ped(a+BL,1,.42,28); F(a+BL+2,'flap',-7,.7,.3,cut=20); lp(a+ANS,a+ANS+34,'rumble',2,.7,.3,fi=.1,fo=.4); F(a+ANS,'boom_02',-2,.7,.3,cut=30); [F(a+f,'rumble',-7,.9,.3,cut=9,fo=.15) for f in(282,294,350,358,366)]
    F(a+YWN-30,'gasp_04',3,.40,.3,cut=40,fi=.3,fo=.2); lp(a+YWN-26,a+YWN+6,'wind',-6,.7,.2,fi=.4,fo=.2); F(a+YWN+4,'gasp_04',1,.36,.3,cut=40,fi=.2,fo=.5); [F(a+YWN+30+q*46,'snore',-1,.55,.3,cut=40,fi=.2,fo=.4) for q in range(3)]; F(a+GON+4,'creak',-6,.4,.3,cut=40); lp(a+GON+10,a+689,'rumble',-7,.8,.3,fi=.8,fo=.3); F(a+GON+30,'gasp',-7,1.4,-.2,cut=10)
    a=A['d5']; SPN,RID,LCH,CAT,HRN,LND,STP,SNK,END,PU,HTT=24,74,276,352,384,432,486,520,660,720,780; brk(a,-3,.9,30); brk(a+SPN+8,-3,1.05,40); air(a+SPN,-6,.8,0,14); go(a+44,-4,1.05,0,110,fo=.4); go(a+150,-5,1.15,0,110,fo=.4); eng(a+230,a+LCH+10,-10,1.3); pf(a+52,-8); [F(a+128+q*13,'thud',-7,.6+.08*(q%3),(-.1,.1)[q%2]) for q in range(11)]; F(a+226,'snore',-3,.5,-.2,cut=36,fi=.2,fo=.3); F(a+LCH-8,'boing_01',-1,.55,0,cut=30); F(a+LCH,'whoosh_long' if 'whoosh_long' in F.d else 'whoosh',-1,.7,0,cut=60,fo=.6); lp(a+LCH,a+HRN,'wind',-9,1.,0.,fi=.4,fo=.3); [F(a+290+q*22,'gasp',-9,1.5,-.2,cut=9) for q in range(3)]; [air(a+296+q*8,-12,1.3,-.2,7) for q in range(7)]
    F(a+CAT,'clang',2,1.1,-.1,cut=40); clk(a+CAT,0,-.1); F(a+CAT+4,'boing_ruler',-9,.8,-.1,cut=30); ped(a+HRN,2,.42,50); lp(a+HRN,a+LND,'wind',-5,1.1,0.,fi=.3,fo=.05); F(a+LND,'crash_metal',0,.7,0,cut=30); F(a+LND,'thud',4,.55,0); F(a+LND,'boom_02',0,.8,0,cut=24); brk(a+LND+2,-6,.9,40); [F(a+LND+f,'thud',-3-q*4,.7,0) for q,f in enumerate((20,31,40))]; [F(a+LND+34+q*7,'coin9',-12-q,1.1,.3,cut=9) for q in range(5)]; F(a+LND+78,'clang',-12,1.6,.4,cut=12); pf(a+STP+10,-8); [F(a+SNK+q*48,'snore',-4-3*q,.5,.4,cut=44,fi=.2,fo=.5) for q in range(3)]; lp(a+SNK,a+END,'rumble',-13,.7,.4,fi=.6,fo=1.); F(a+END-24,'splash_big' if 0 else 'whoosh',-14,.4,.4,cut=30,fi=.3,fo=.5); lp(a+END-20,a+900,'wind',-27,.9)
    [step(a+PU-20+q*6,-14,1.1,-.3) for q in range(2)]; F(a+PU-24,'footstep_heel',-11,.9,0); cloth(a+PU+8,-14); F(a+HTT+10,'thud',-13,1.5,-.2); cloth(a+HTT+36,-13); F(a+HTT+38,'cough',-13,1.1,.1,cut=9); F(a+HTT+50,'cough',-14,1.05,.1,cut=9)
    a=A['e1']; ASK,SHR,BKO,IDEA,MEA,TIE,CLK,LFT,UP9,HD,SAN=86,128,166,330,346,402,442,470,512,560,600; PG=(186,226,266,306); eng(a,a+700,-27,.95); cloth(a+ASK,-11); [cloth(a+ASK+12+q*4,-15) for q in range(2)]; F(a+SHR+12,'gasp_04',-12,1.4,-.2,cut=26,fi=.2,fo=.3); F(a+BKO,'thud',-6,.9,0); leaf(a+BKO+4,-7,.6); [(F(a+f,'knock',-13,1.6,.0,cut=6),leaf(a+f-5,-17)) for f in PG]; [F(a+IDEA+q*3.5,'knock',-11,1.8,.1,cut=5) for q in range(4)]; [air(a+MEA+4+q*13,-19,1.4,0,7) for q in range(4)]; leaf(a+TIE+8,-14,1.4); clk(a+CLK,2,0); F(a+LFT+4,'creak',-10,.8,0,cut=16); F(a+LFT+22,'creak',-10,1.,0,cut=16); F(a+UP9,'thud',-8,.8,-.1); F(a+UP9+3,'creak',-12,1.3,-.1,cut=14); F(a+HD+12,'thud',-10,1.1,.1); F(a+HD+14,'creak',-14,1.4,.1,cut=10); leaf(a+SAN+4,-16); [F(a+SAN+22+q*7,'chew',-15,1.1,(-.1,.2)[q%2],cut=7) for q in range(8)]
    a=A['e2']; PUL,RD,HO,CN,SG,CPE,SLP=30,150,170,236,330,380,430; eng(a,a+520,-27,.95); lp(a+PUL,a+RD,'crumple',-21,1.3,0.); [F(a+PUL+4+q*8,'footstep_heel',-13,1.,-.3+.05*q) for q in range(14)]; F(a+RD,'thud',-14,1.4,.3); [F(a+HO+34+q*14,'bark',-24,1.35,.2,cut=8) for q in range(2)]; F(a+SG,'gasp_04',-12,1.4,-.2,cut=30,fi=.2,fo=.3); [F(a+CPE+q*9,'footstep_heel',-14,.9,.2) for q in range(2)]; cloth(a+CPE+22,-9); cloth(a+CPE+32,-13); [sn(a+SLP+2+q*44,-15,1.4) for q in range(3)]
    a=A['e3']; eng(a,a+240,-20,.95,0.,fo=2.); lp(a,a+300,'wind',-26,.9,0.,fo=1.); [sn(a+q*44,-23,1.) for q in range(1,5)]
    G=dict(a1=-19,a2=-17.5,a3=-18.5,a4=-19,a5=-19.5,b1=-19,b2=-17,b3=-17.5,c1=-17.5,c2=-18.5,c3=-17.5,c4=-16.5,d1=-16.5,d2=-16.5,d3=-18,d4=-17.5,d5=-16,e1=-19,e2=-19.5,e3=-19)
    k.fx*=1.45; k.room*=1.45; out32(k,[(x,D[x],G[x]) for x in ORD])
"""
exec(HEAD+BODY)
if __name__=='__main__':
    if 'mix' not in sys.argv: music()
    mix()
