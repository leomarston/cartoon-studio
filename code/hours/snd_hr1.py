"""snd_hr1.py: Small Hours, The Walking Armour. One tune, tiptoe. In the pictures it is played the way each picture is painted. python3 snd_hr1.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/hours']
from snd_kit import *
from hr1 import *
PSC=P;NSC=N;N=END;FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/'
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k):
    if p=='r': return p
    if '+' in p: return '+'.join(up(q,k) for q in p.split('+'))
    m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
TH='D4 r F4 G4 r r G#4 r G4 F4 r D4 r r C4 D4 r r r r r A3 C4 r'.split()
T2='D4 r F4 G4 r r G#4 r A4 C5 r A4 r r G4 F4 r D4 r r r A3 C4 r'.split()
BS='D2 F2 G2 G#2 A2 G2 F2 C2'.split()
def music():
    b=Band('hr1',N);n,seq,ch=b.n,b.seq,b.ch
    def tune(a,e,u=4.,lead=('cl',),v=78,k=0,bass='ub',bv=84,kit=True,j0=0,T=None,comp=None):
        """u: a third of a beat"""
        j=0
        while a+j*u<e-.5:
            t=a+j*u;q=(j+j0)%48;S_=TH+T2 if T is None else T;p=S_[q%len(S_)];L=1
            while L<4 and S_[(q+L)%len(S_)]=='r': L+=1
            p!='r' and [n(i,t,min(u*L*.9,e-t),up(p,k+(12 if i in('fl','pic','xy','cel','vib') else 0)),v+(8 if q%3==0 else 0)) for i in lead]
            if q%3==0 and bass: n(bass,t,u*2.8,up(BS[(q//3)%8],k if bass!='ub' else k),bv)
            if kit: q%3 in(0,2) and n('jh',t,2,0,34+(16 if q%6==3 else 0));q%6==3 and n('js',t,2,0,30)
            if comp and q%6==3: ch(comp,t,u*1.2,' '.join(up(x,k) for x in 'F3 C4 D4'.split()),v-26)
            j+=1
    def hit(f,ps='D2 A2 D3 F3 G#3',v=112,d=9): ch('bs',f,d,ps,v);n('tim',f,d,ps.split()[0],v-6);n('bd',f,6,0,112);n('cym',f,24,0,70)
    # it's late
    seq('cel',4,8,'D5 r F5 G5 r G#5 r A5',50,12.);ch('sl',0,B,'D3 A3',34);[n('bn',WI1+i*6,4,('D2','A2')[i%2],50) for i in range(3)];[n('bn',WI2+4+i*6,4,('G#2','D2')[i%2],52) for i in range(3)];n('tub',B-14,30,'D4',40)
    tune(B,ARR-4,3.,('cl','xy'),80,comp='eg');n('flx',SLID,10,0,70);seq('xy',SLID,1.,'D6 C6 A#5 G#5 F#5 E5 D5',56,1.);n('xy',CLK+1,4,'D6',84);n('xy',CLK+1,4,'G#6',72);[n('pz',SEEC+3+i*4,3,p,56) for i,p in enumerate(('A3','G#3','A3','G#3'))]
    # the door
    [n('bn',PULL+i*4.5,3,'A2',50) for i in range(3)];[n('pz',LOOKG+i*3,3,p,54) for i,p in enumerate(('D4','F4','G#4'))];seq('ob',MEQ+4,6,'F4 D4',50,4.);seq('xy',PUSH,1.2,'D5 E5 F5 G5 A5',56,1.);n('wb',BONK,4,1,70);seq('cel',BONK+3,3,'A5 G#5 A5 G#5',40,3.);seq('bn',SIGH,6,'F3 C#3',50,6.);seq('hp',THRU,1.3,'C4 D4 E4 F#4 G#4 A#4 C5 D5 E5 F#5',58,12.);n('flx',THRU+2,12,0,54);n('pz',DROP,3,'D3',60);seq('cl',OPEN+4,5,'A3 D4 r F4 r D4',52,4.)
    # tiptoe
    tune(D,E_,4.,('cl',),70,kit=True);tune(E_,E2,4.,('vib',),50,bass=None,kit=False,j0=16);seq('hp',PICK-6,1.5,'A4 G4 F4 D4',44,3.);[n('bn',BITE+4+i*3.5,2.4,('D2','G#2')[i%2],54) for i in range(3)];n('tp',SPIT-3,3,'G#4',50);seq('pz',POINT,2,'D4 E4 F4 G4 A4 D5',62,2.)
    tune(F_,TIP,4.,('cl',),72);[n('tu',PASS+2+i*4,3,'D2',44) for i in range(0)];n('kal',WAKE,8,'G#5',50);n('kal',WAKE+5,8,'A5',46);n('tr',TURNH,12,'D3',46);n('tu',DOWNK+7,5,'D1',78);tune(TIP,H1_,4.,('cl','bn'),76,j0=int((TIP-F_)/4)%48);[n('tu',t,3.4,('D2','A1')[i%2],70) for i,t in enumerate(np.arange(TIP,H1_-2,6.))];[n('anv',t,2,0,26) for t in np.arange(TIP,H1_-2,12.)];n('vn',SMIL,10,'A4',54)
    # whose hand is that
    n('vn',H1_,COLD-H1_,'A4',50);n('ub',H1_+4,8,'D2',60);seq('cel',COLD,2,'D6 D#6 D6 D#6',38,2.);[n('pz',f,5,p,66+i*4) for i,(f,p) in enumerate(zip(CNT,('D4','F4','G#4')))];n('pz',HMM,8,'B4',74);ch('tr',HMM+4,TURNG-HMM,'D4 G#4',36);ch('tr',TURNG,PALE-TURNG,'D3 G#3 D4 G#4',50);n('scr',TURNG+6,PALE-TURNG,0,34);n('cb',TURNG,PALE-TURNG,'D2',62);[n('wb',f,2,0,40) for f in(BLK1,BLK1+3,BLK1+6,BLK2+4,BLK2+8)];hit(PALE,'D2 G#2 D3 G#3 D4',92,5);ch('tr',PALE+3,I_-PALE-3,'D5 D#5',56)
    hit(I_,'D1 D2 A2 D3 G#3 C#4 F4',124,12);n('vn',I_,10,'C#6',88);seq('xy',FALLL,1.,'G#5 F5 D5 B4 G#4 F4 D4',60,1.)
    [n('wb',f,2,i%3,48) for i,f in enumerate((DARK_+2,EY1,EY1+4,EY1+9,BUMP-6))];n('cui',BUMP,5,0,84);n('xy',BUMP,3,'D6',74);seq('xy',SCUR,1.,'D5 F5 G#5 B5 D6 B5 G#5 F5 D5 F5 G#5 B5 D6 F6 G#6',70,1.);seq('pz',SCUR,2.,'D3 D#3 E3 F3 F#3 G3 G#3',70,1.6);ch('tr',CLICK,LOOM-CLICK,'A4 D5',44);hit(LOOM,'D2 A2 D3 G#3 C#4 F4',118,10)
    # run
    def chase(a,e,u=2.6,k=0,v=98,j0=0): 
        tune(a,e,u,('tp','cl'),v,k,'tu',84,True,j0,comp='bs');[n('st',t,u*.9,up(('D4','F4','A4','F4')[i%4],k),58) for i,t in enumerate(np.arange(a,e-1,u))];[n('jk',t,2,0,76) for t in np.arange(a,e-1,u*3)];[n('js',t,2,0,62) for t in np.arange(a+u*1.5,e-1,u*3)]
    chase(K,P1);n('jc',K,20,0,64);seq('hp',P1-8,1.,'D4 E4 F4 G4 A4 B4 C5 D5',64,6.)
    # one: gold, and the towers lean
    gate=[P1,P2-6,P3-6,P4-6,P5-6,P6-6,P7-6,TR]
    [ (n('rec',P1+i*4,3.6*L,p,86),n('alr',P1+i*4,3.6*L,up(p,-7),74)) for i,(p,L) in enumerate(zip('D5 r F5 G5 A5 r G5 F5 D5'.split(),(2,1,1,1,2,1,1,1,2))) if p!='r'];[n('frm',P1+i*4,3,i%3,90 if i%4==0 else 58) for i in range(9)];[ch('gt',P1+i*8,6,'D3 A3 D4',66) for i in range(4)];ch('hn',P1,34,'D3 A3',46)
    # two: from every side at once
    r=random.Random(4);t=gate[1]+4
    for i,p in enumerate('D3 F5 G4 G#5 A2 C#5 F#4 D6 G3 D#5 A4'.split()): n(('pno','cl','xy','pno','tb')[i%5],t,3,p,88);i%2==0 and ch('pno',t,2.4,'C#4 D4 G#4',60);n('wb',t+1.4,2,i%3,60);t+=r.choice((2,3,4,5))
    # three: nothing but points
    a=gate[2]+4;[n('cel',a+i*1.5,3,p,62) for i,p in enumerate('D6 E6 F#6 G#6 A#6 G#6 F#6 E6 D6 E6 G#6 C7 A#6 F#6 E6 D6 C6 E6 F#6 G#6 A#6 C7'.split())];[n('hp',a+i*3,8,p,66) for i,p in enumerate('D3 A3 F#4 C5 E3 B3 G#4 D5 C3 A3'.split())];seq('fl',a,8,'A5 F#5 G#5 D5',66,8.);ch('sl',a,32,'D4 F#4 C5',50)
    # four: under the big wave
    a=gate[3]+4;[n('dan',a+t_,8,p,96) for t_,p in((0,'D5'),(4,'D#5'),(7,'G5'),(12,'A5'),(15,'G5'),(18,'D#5'),(22,'D5'),(27,'A4'),(32,'A#4'),(36,'D5'))];[n('tom',a+t_,6,0,v) for t_,v in((0,110),(9,70),(12,100),(15,116),(24,84),(27,112))];n('bd',a+13,8,0,120);n('oca',a+16,18,'A5',62);n('gong',a+13,40,0,60)
    # five: buy one, get four
    a=gate[4]+5;[(n('sax',a+i*3,2.6*L,p,96),n('tp',a+i*3,2.4*L,up(p,7),80)) for i,(p,L) in enumerate(zip('D4 r F4 G4 r G#4 A4 r D5 C5 A4'.split(),(2,1,1,2,1,1,2,1,1,1,1))) if p!='r'];[ch('eg',a+i*6+3,2,'D3 A3 C4 F4',80) for i in range(6)];[n('jk',a+i*6,2,0,100) for i in range(6)];[n('clp',a+i*6+3,2,i%3,104) for i in range(6)];[n('jh',a+i*3,1.5,0,60) for i in range(11)];[n('cow',a+i*6+3,2,0,60) for i in range(5)]
    # six: up and down the lines
    a=gate[5]+4;[n('pno',a+i*2.6,2.2,p,100) for i,p in enumerate('D2 D3 F#2 F#3 A2 A3 B2 B3 C3 C4 B2 B3 A2'.split())];[ch('pno',a+t_*2.6,2.4,c,98) for t_,c in((0,'F#4 C5 D5'),(1,'F4 C5 D5'),(2,'F#4 C5 D5'),(4,'A4 D5 F#5'),(5,'G#4 C#5 F5'),(6,'A4 D5 F#5'),(8,'C5 F#5 A5'),(10,'A4 D5 F#5'),(11,'F4 A4 D5'))];[n('jr',a+i*5.2,3,0,54) for i in range(6)]
    # seven: by somebody aged five
    a=gate[6]+4;[(n('kal',a+i*4,6,p,86),n('rec',a+i*4+.8,3.4,up(p,0),62)) for i,p in enumerate('D5 F5 G5 r A5 G5 F5'.split()) if p!='r'];[n('tri',a+i*8,6,0,60) for i in range(4)];[n('tam',a+4+i*8,3,0,62) for i in range(3)]
    hit(TR,'D2 A2 D3 F#3 C4',110,6);seq('st',TR,1.,'D6 C6 A5 G5 F5 D5 C5 A4',74,1.)
    # bits of it stick
    [n('pz',M+9+i*2,4,p,76) for i,p in enumerate('A4 F4 D4 A3'.split())];seq('cl',LOOKM,4,'G#4 A4 G#4',48,3.);[n('cab',SHAKE+i*1.6,1.5,0,70) for i in range(8)];[n('shk',SHAKE+i*1.6+.8,1.5,0,60) for i in range(7)];ch('pz',CLEAN,5,'D4 F#4 A4 D5',62);n('tri',CLEAN,12,0,60)
    [n('tu',MK+i*7,4,('D2','G#1')[i%2],62+i*6) for i in range(3)];n('cb',ROPE,12,'D2',56)
    chase(NSC,TRIP,2.6,0,96,24);n('sn',TRIP-4,8,0,40);n('flx',TRIP,8,0,60);hit(CRASH,'D1 D2 A2 D#3 G#3',120,8);n('jc',CRASH,30,0,100);[n('jso',CRASH+6+i*1.7,1.4,0,46-i*2) for i in range(10)];n('wb',STOPR,3,1,60)
    # ten
    seq('pz',O+3,3,'D3 r F3 r G#3',52,2.);n('cl',VISO,5,'D4',50);[n('xy',TEN+7+i*1.8,2.4,p,76) for i,p in enumerate('D5 E5 F#5 G5 A5 B5 C#6 D6 E6 F#6'.split())];ch('pz',SAL+3,6,'D4 F#4 A4 D5',60)
    seq('oca',P,6,'A5 F5 D5',50,6.);ch('gt',P,10,'D3 A3 F4',46);n('oca',PNT,12,'A5',54);[n('mar',TOWER+3+i*2,3,p,72) for i,p in enumerate('D4 E4 F#4 G4 A4 B4 C#5 D5 E5 F#5'.split())];n('tr',TOWER+20,8,'A4',40)
    [n('vn',NOSE+f_,d,p,70) for f_,d,p in((0,5,'A5'),(5,3,'F#5'),(8,5,'D6'))];ch('hp',NOSE,8,'D3 A3 F#4 A4 D5',52);n('wb',NOSE+15,2,2,64);n('wb',NOSE+21,2,2,64);n('cl',NOSE+24,8,'C#4',56);seq('xy',SLIP,1.,'F#5 E5 D5 C#5 B4 A4 G4 F#4 E4 D4',62,1.);n('bd',SLIP+9,5,0,70);seq('bn',RUMB,3,'D2 D#2 D2 D#2',56,3.);n('cb',RUMB+2,12,'D2',50)
    # him again
    [n('pz',Q+2+i*3,3,p,54) for i,p in enumerate(('D4','F4','G#4'))];seq('ob',MEQ2+3,5,'F4 D4',52,4.);seq('pz',NOD+1,4,'A4 D5',60,3.);seq('hp',ARM,1.6,'D4 E4 F#4 G#4 A#4 C5 D5 E5 F#5',56,12.);ch('tr',ARM+9,PLOP-ARM-9,'A4 C#5',48);ch('tp',PLOP,3,'A4 D5',84);[(n('tp',PLOP+4+f_,d,p,92),n('hn',PLOP+4+f_,d,up(p,-5),84)) for f_,d,p in((0,2,'A4'),(2.5,8,'F#5'))];n('tub',PLOP+4,20,'D5',74);ch('st',PLOP+4,10,'D3 A3 F#4 A4 D5',70)
    # dinner
    W_='F#5 E5 D5 A4 D5 E5 F#5 r A5 G5 E5 G5 F#5 D5 E5 F#5'.split()
    for i,p in enumerate(W_):
        t=R_+i*3.2;t<FULL and (p!='r' and (n('acc',t,3.,p,82),n('cl',t,2.6,up(p,-12),60)),n('gt' if i%3 else 'ub',t,3,('A3' if i%3 else ('D2','A2')[i//3%2]),78),i%3 and n('tam',t,2,0,34))
    ch('acc',FULL,10,'D4 F#4 A4 D5',74);n('ub',FULL,10,'D2',80);seq('bn',FULL+9,3,'A2 D2',52,3.);n('cl',HOLE+3,5,'G#4',52);n('cl',HOLE+9,4,'G4',50);seq('xy',IDEA,1.2,'D5 F#5 A5 D6',66,1.2);n('tri',IDEA+4,14,0,84)
    # good morning
    ch('sl',T_G,GOFF-T_G,'D3 A3 F#4',46);seq('fl',T_G,5,'A5 r F#5 A5 D6',58,6.);[n('tu',T_G+i*5,3.4,('D2','A1','F#2','A1')[i%4],66) for i in range(5)];[n('bn',T_G+2.5+i*5,2,'D3',46) for i in range(4)];seq('cl',GSEE+2,6,'A3 A#3',52,5.);n('kal',WINK,14,'D6',84);n('kal',WINK+1.5,14,'A6',76);[n('tu',GOFF+4+i*5,3.4,('D2','A1')[i%2],60) for i in range(3)]
    # home
    maj='D4 r F#4 G4 r r G#4 r A4 F#4 r D4 r r E4 D4 r r r r r A3 B3 r'.split();tune(U,V,3.4,('cl','vib'),72,bass='ub',T=maj,comp='gt');[(n('vn',V+f_,d,p,62)) for f_,d,p in((0,8,'F#5'),(8,8,'A5'),(16,6,'D6'))];ch('sl',V,VISU-V,'D3 A3 F#4 A4',52);n('kal',WAVE2,10,'D6',60)
    n('cb',VISU+4,STOPW-VISU,'D2',44);n('pz',STOPW+2,4,'D4',54);n('pz',STOPW+6,4,'G#4',58);hit(THIN,'D2 G#2 D3 G#3 C#4',98,5);ch('tr',THIN+3,SHOOT-THIN-3,'D5 D#5',56);seq('xy',SHOOT,1.,'D5 F5 G#5 B5 D6 F6 G#6',74,1.);n('jc',SHOOT,16,0,60);seq('pic',SCF,1.,'D6 E6 F6 G6 A6',60,1.)
    seq('vib',IRIS,4.,'D4 r F4 G4 r r G#4',64,6.);[n('ub',IRIS+i*12,8,p,74) for i,p in enumerate(('D2','A2'))];ch('pz',DK-2,6,'D3 A3 F4 D5',70);n('cel',DK-2,16,'D6',60);b.save()
def mix():
    k=Kit('hr1',N);P=k.P;pn=lambda x:max(-.8,min(.8,(x-960.)/960.))
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L,fi=(fi if f==a else .3),fo=(fo if f+L>=b else .5));f+=seg
    st=lambda f,g=-20,p=0.,r=1.1:P(f,IM+'footstep_wood_00%d'%(int(f)%5),g,r*(1+.05*((int(f)*7)%3-1)),p);iron=lambda f,g=-12,p=0.,r=1.:(P(f,IM+'impactMetal_medium_00%d'%(int(f)%5),g,.8*r,p,cut=8),P(f+.8,'chain_drop_01',g-9,1.3*r,p,cut=5),P(f,IM+'impactSoft_heavy_00%d'%(int(f)%5),g-4,.9,p))
    bed(OG+'crickets-2',0,C_+140,-40,.9);bed(OG+'wind-1',0,C_+130,-38,.7);P(6,FS+'owl-1',-22,1.,-.5,cut=40);P(B-20,FS+'owl-2',-26,1.1,.6,cut=30)
    for a in(WI1,WI2+4): [iron(a+i*5,-23,-.4 if a==WI1 else .4) for i in range(3)]
    # they come
    P(B+4,OG+'bicycle_bell-1',-17,1.,-.5,cut=16);bed('ratchet_01',B,ARR,-26,1.6,.2,.1,12,-.1);bed(OG+'wind-4',B,ARR,-26,1.6,.2,.1);P(ARR-6,'skid_1',-13,1.3,-.1,cut=12);P(SLID,'slide_up',-17,1.2,.3,cut=9);P(CLK,'clonk_7_pot',-10,1.2,-.3);P(CLK+11,IM+'impactMetal_light_002',-14,1.1,-.4);P(CLK+16,IM+'impactMetal_light_001',-22,1.3,-.4);[P(SEEC+3+i*4,RP+'cloth%d'%(1+i%4),-24,1.4,.4,cut=4) for i in range(3)]
    # locked
    [P(PULL+i*4.5,RP+'doorClose_%d'%(1+i),-13,1.1,.1,cut=5) for i in range(3)];P(PULL+13,OG+'lever-1',-17,1.,.1);[st(PUSH+i*1.4,-19,-.2,1.6) for i in range(5)];P(BONK,'boing_2',-13,1.4,-.1,cut=12);P(BONK,IM+'impactSoft_heavy_001',-12,1.2,-.1);P(SIGH,OG+'breath-1',-17,.8,-.2,cut=12);P(THRU,OG+'magic-1',-17,.8,0,cut=20);P(THRU+2,OG+'whoosh-4',-18,.7,0);P(THRU+11,RP+'cloth1',-20,1.,-.1);P(DROP,IM+'impactMetal_medium_001',-10,1.2,-.1);P(DROP+4,IM+'impactMetal_light_003',-19,1.4,-.1)
    P(OPEN-4,RP+'metalLatch',-13,1.,0);P(OPEN,RP+'creak2',-11,.8,0,cut=20);P(GRAB,RP+'cloth3',-17,1.3,-.1,cut=5);P(GRAB2,IM+'impactMetal_light_004',-17,1.3,-.1,cut=5)
    # inside
    real=((D,E_),(F_,TIP),(TIP,H1_));bed(OG+'clock_tick-2',D,H1_,-30,.8,.5,.5,60,.4)
    for a,b in real:
        for i,f in enumerate(np.arange(a+3,b-1,5.)): st(f,-25,pn(560+(i%3)*180),(1.,1.2,1.6)[i%3])
    P(E_+2,RP+'cloth2',-22,1.4,-.1);P(PICK,RP+'cloth4',-20,1.2,.3,cut=5);P(BITE,'crunch_nut_01',-13,1.,0);P(BITE+5,'crunch_shell_01',-15,.9,0);P(BITE+9,'crunch_shell_02',-17,.9,0);P(SPIT,'pop_1',-14,.9,0);P(SPIT+1,OG+'breath-2',-18,1.2,.1,cut=6);P(SPIT+9,IF+'drop_001',-22,1.4,.3)
    P(WAKE,IF+'click_001',-24,1.4,-.2);P(TURNH,RP+'creak3',-15,1.2,-.3,cut=9);P(DOWNK+8,IM+'impactMetal_heavy_001',-9,.8,-.4);P(DOWNK+8,IM+'impactSoft_heavy_000',-8,.7,-.4);[iron(f,-19+.0*i,-.5,.95+.1*(i%2)) for i,f in enumerate(np.arange(TIP+5,H1_,10.))];P(TAKE,IM+'impactMetal_light_000',-18,.8,-.3,cut=6);P(TAKE+1,RP+'cloth1',-22,1.2,-.3,cut=5)
    P(H1_,RP+'metalPot1',-22,1.1,-.3,cut=6);P(COLD,OG+'breath-3',-19,1.3,0,cut=8);[P(COLD+i*2,'teeth_%d'%(1+i%4),-25,1.3,0,cut=2) for i in range(5)];P(CNT[0]-5,IM+'impactMetal_light_001',-20,1.,.2);bed(OG+'heartbeat-1',TURNG,I_,-14,1.,.2,.1,40);P(FACE,RP+'creak1',-19,1.4,-.3,cut=9);P(PALE,OG+'whoosh-4',-16,.6,0);P(PALE+2,FS+'gasp-2',-14,.9,.1,cut=8)
    P(I_,OG+'whoosh-1',-6,1.1,0,cut=12);P(I_,IM+'impactMetal_heavy_003',-9,.8,-.3);P(FALLL-2,IM+'impactMetal_medium_003',-11,1.1,.2);P(FALLL+4,'plate_2',-11,1.3,.3);P(DARK_-1,OG+'breath-2',-13,1.6,.3,cut=5);[P(BUMP-11+i*4,IM+'impactMetal_light_00%d'%i,-26,1.2,-.4,cut=3) for i in range(3)];P(BUMP,'clonk_6_lid',-9,1.2,-.2);P(BUMP,IM+'impactSoft_medium_001',-10,1.2,-.2)
    for i,f in enumerate(np.arange(SCUR,CLICK-1,1.2)): st(f,-14,.7*sin(f*.8),1.+.2*(i%4))
    P(SCUR+5,'clonk_3',-14,1.1,.4);P(SCUR+9,IM+'impactMetal_medium_002',-13,1.2,-.4);P(CLICK-1,IF+'click_003',-9,1.,0);P(LOOM,OG+'roar-4' if 0 else IM+'impactMetal_heavy_000',-6,.7,-.3);P(LOOM,OG+'whoosh-2',-8,.8,-.2);P(LOOM+2,FS+'gasp-3',-14,1.1,.2,cut=7)
    # the pictures
    for i,f in enumerate(np.arange(K,TR-8,6.04)): iron(f,-14,-.45,1.+.08*(i%2))
    bed(OG+'wind-4',K,TR,-20,1.4,.1,.1);P(K,OG+'whoosh-1',-8,1.,0,cut=12)
    for i,p in enumerate((P1,P2,P3,P4,P5,P6,P7)):
        P(p+1,OG+'splash-%d'%(1+i%5) if i==3 else OG+'magic-%d'%(1+i%5),-15 if i!=3 else -11,1.5,.1,cut=9);P(p-2,OG+'whoosh-3',-12,1.3,.1,cut=7);i and P(p-8,OG+'whoosh-4',-15,1.5,.1);P(p,IM+'impactMetal_medium_00%d'%(i%5),-14,1.1,-.2,cut=6)
    [P(P2+4+i*7,IM+'impactGlass_light_00%d'%i,-18,.8+.1*i,.1,cut=7) for i in range(4)];bed(OG+'ocean_wave-2',P4,P5-4,-15,1.1,.1,.2);P(P4+13,OG+'ocean_wave-1',-6,1.3,-.3,cut=30);P(P4+15,OG+'splash-3',-5,.7,-.4);P(P4+22,OG+'splash-5',-9,.8,-.3);[P(P5+i*9,FS+'drip-%d'%(1+i%4),-20,1.3,-.4) for i in range(6)];[P(P5+i*9,OG+'pop-%d'%(1+i%5),-14,1.,.1) for i in range(4)];[P(P6+2+i*4,IF+'bong_001',-20,.9+.12*i,.1,cut=4) for i in range(7)];bed(OG+'pencil-1',P7,TR-2,-13,1.2,.05,.05,24)
    P(TR-4,'cloth_rip_01',-5,1.1,0);P(TR-3,OG+'paper-3',-6,.9,0);P(TR+2,OG+'paper-5',-10,1.2,.1);P(TR,OG+'whoosh-2',-6,1.,0)
    [P(M+9+i*2,IM+'impactSoft_heavy_00%d'%i,-9,(.7,1.,.85,1.5)[i],(-.4,0,.2,.4)[i]) for i in range(4)];[P(M+3+i*5,OG+'page_turn-%d'%(1+i%5),-23,1.3,.1) for i in range(3)];[P(SHAKE+i*2,RP+'cloth%d'%(1+i%4),-13,1.5,(-.4,0.,.2,.4)[i%4],cut=4) for i in range(6)];P(SHAKE+2,OG+'sprinkle-1',-15,1.2,0,cut=16);[P(SHAKE+9+i*2,IF+'drop_00%d'%(1+i%4),-22,1.3,.1*i-.3) for i in range(6)]
    [iron(MK+i*7,-17+i*3,-.8) for i in range(3)];P(ROPE,OG+'zipper-1',-15,1.1,.2,cut=8);P(ROPE+4,RP+'handleSmallLeather',-16,1.,.2)
    for i,f in enumerate(np.arange(NSC,TRIP-1,3.2)): iron(f,-15+i*.9,-.7+.08*i)
    P(TRIP-5,'twang_1',-9,.8,-.1,cut=8);P(TRIP,OG+'whoosh-4',-9,.9,.1);P(TRIP+1,'whistle_fall',-16,2.,.2,cut=6);[P(CRASH+f_,n_,g,r,p) for f_,n_,g,r,p in((0,'crash_1',-2,.9,.1),(0,IM+'impactMetal_heavy_002',-3,.7,0),(2,'crash_3',-6,1.,.3),(5,IM+'impactMetal_heavy_004',-7,.9,-.2),(8,'clonk_7_pot',-9,1.,.4),(11,IM+'impactMetal_medium_004',-12,1.1,-.3),(15,IM+'impactMetal_light_002',-15,1.1,-.2))]
    [P(CRASH+f_,'clonk_%d'%(1+i%5),-12-i*.8,1.+.05*i,.2) for i,f_ in enumerate((7,13,17,19.5,21.5,23.2,24.6))];bed('roll_2',CRASH+13,STOPR,-15,1.1,.1,.2,20,.1);P(STOPR+1,'clonk_5',-15,1.2,.05)
    # ten of them
    [st(O-2+i*2,-20,.4,1.+.2*(i%3)) for i in range(5)];[P(O+5+i*2,IF+'click_00%d'%(1+i%4),-20,.8,0,cut=2) for i in range(3)];P(VISO,RP+'creak1',-13,1.3,0,cut=7);P(VISO+3,IM+'impactMetal_light_001',-14,1.,0)
    for i in range(10): P(TEN+i*1.8,'squeak_toy_0%d'%(1+i%9),-19,1.7+.07*i,-.1-.05*i,cut=3);P(TEN+8+i*1.8,IM+'impactSoft_medium_00%d'%(i%5),-22,1.8,-.2-.05*i,cut=3)
    P(SAL+2,'squeak_2',-18,1.7,-.4,cut=4);P(LINE,'squeak_1',-19,1.8,-.2,cut=3);P(PNT,'squeak_toy_03',-15,1.9,-.1,cut=5);P(PNT+5,'squeak_toy_04',-17,2.,-.1,cut=4)
    for i in range(10): P(TOWER+4+i*2,'squeak_toy_0%d'%(1+(i*3)%9),-21,1.5+.09*i,0,cut=2);P(TOWER+6+i*2,IM+'impactSoft_medium_00%d'%(i%5),-20,1.5+.05*i,0,cut=3)
    P(NOSE+2,'squeak_3',-15,1.3,0,cut=8);[P(f,IM+'impactWood_light_00%d'%i,-10,1.1,0) for i,f in enumerate((NOSE+15,NOSE+21))];P(NOSE+25,'squeak_toy_02',-16,1.1,0,cut=10);P(SLIP,'slide_down',-14,1.5,0,cut=12);[P(SLIP+8+i,IM+'impactSoft_medium_00%d'%(i%5),-14,1.5,-.1+.05*i) for i in range(5)];P(RUMB,'rumble_01',-10,1.3,0,cut=18);P(RUMB+7,'rumble_2',-12,1.6,.3,cut=14)
    P(Q+3,IF+'click_002',-24,1.,.1);P(NOD+2,OG+'whoosh-4',-23,.7,.1);P(ARM+4,OG+'magic-3',-16,.9,0,cut=22);bed(OG+'bubbles-2',ARM+8,PLOP,-20,.9,.2,.1,22);[P(ARM+11+i*4,RP+'cloth2',-19,1.2,0,cut=4) for i in range(2)];P(PLOP-1,'suck_pop_01',-5,.8,0);P(PLOP,'pop_can_01' if 0 else OG+'pop-3',-6,.6,0);[P(PLOP+4+i*2.5,'squeak_toy_0%d'%(1+i),-18,1.7,-.3+.07*i,cut=3) for i in range(6)]
    for i,f in enumerate(np.arange(R_+2,FULL-2,2.7)): P(f,('munch_01','crunch_0%d'%(1+i%6),OG+'eat-%d'%(1+i%5))[i%3],-15,1.+.3*(i%4),(-.4,.3,-.1,.5)[i%4],cut=6)
    P(R_,IM+'impactSoft_heavy_002',-10,.7,0);P(FULL+3,FS+'burp-2',-14,1.1,.3);P(FULL+8,FS+'burp-4',-21,2.2,-.1,cut=5);P(HOLE+3,FS+'gasp-1',-24,1.2,-.3,cut=5);P(IDEA,OG+'ding-1',-14,1.3,-.2)
    # morning
    bed(OG+'forest-1',T_G,U,-29,1.1);P(T_G+4,OG+'bird-2',-22,1.,.5,cut=24);[P(T_G+i*5,IM+'footstep_concrete_00%d'%(i%5),-15,.9,-.4+.06*i) for i in range(5)];P(T_G+3,RP+'beltHandle1',-22,1.2,-.3);P(GLEAN,RP+'cloth1',-19,.8,-.4);P(GLEAN+4,OG+'breath-1',-21,.7,-.4,cut=9);P(WINK,IF+'glass_001' if 0 else OG+'ding-3',-18,1.6,.05,cut=12);P(WINK+7,'squeak_2',-22,.8,-.3,cut=4);[P(GOFF+3+i*5,IM+'footstep_concrete_00%d'%(i%5),-16,.9,.1*i) for i in range(3)];P(GOFF+10,'slurp',-14,.9,.1,cut=9)
    bed(OG+'forest-2',U,DK,-31,1.);bed('ratchet_01',U,STOPW,-31,1.5,.2,.2,12);P(U+2,OG+'bicycle_bell-1',-20,1.,.2,cut=14);P(U+6,OG+'bird-1',-22,1.1,-.5,cut=20);[P(WAVE2+i*6,RP+'metalPot2',-26,1.4,.1,cut=4) for i in range(2)];P(VISU,RP+'creak3',-13,1.2,0,cut=8);P(VISU+4,IM+'impactMetal_light_002',-13,1.,0);P(THIN,FS+'gasp-2',-13,.9,-.2,cut=8);P(THIN+1,OG+'whoosh-4',-16,.6,-.2);P(SHOOT,OG+'whoosh-1',-6,1.2,.4,cut=14);P(SHOOT,'skid_2',-12,1.4,.1,cut=8);P(SHOOT+3,OG+'bicycle_bell-1',-17,1.3,.7,cut=10);P(SCF,RP+'cloth3',-14,1.6,.2,cut=6);P(SCF+2,OG+'whoosh-3',-14,1.6,.6,cut=8);P(DK,RP+'metalLatch',-15,.9,0)
    c=[0,B,ARR,C_,THRU,D,E_,F_,H1_,TURNG,I_,DARK_,LOOM,K,P1,P2-3,P3-3,P4-3,P5-3,P6-3,P7-3,TR,M,NSC,CRASH,O,PSC,NOSE,SLIP,Q,PLOP,R_,FULL,T_G,U,V,STOPW,SHOOT,IRIS,END];lv=[-25,-20,-25,-26,-23,-22,-24,-20.5,-26,-21,-16.5,-22,-17,-17,-18,-18,-18.5,-17,-16,-16.5,-18.5,-17,-24,-17,-19,-24,-24.5,-21,-23,-24,-17.5,-19,-23,-21.5,-21,-22,-22,-18,-21]
    nm='night bike slide door through hall lens row hand turn scare dark loom run gold cube dots wave pop grid crayon rip shake trap crash ten point hug slip him plop feast full morning home window empty off end'.split();assert len(nm)==len(lv)==len(c)-1,(len(nm),len(lv),len(c));k.fx*=2.3;k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
