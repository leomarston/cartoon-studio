"""snd_smile.py: Don't Smile. The tune is only allowed when nobody looks. python3 snd_smile.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/club']
from snd_kit import *
from smile import *
import smileb as Z
N=END;FS='freesound/';IF='interface-sounds/'
CAKE='E5 G5 C6 G5 A5 G5 E5 r D5 F5 B5 F5 G5 r r r E5 G5 C6 E6 D6 C6 A5 r G5 B4 D5 B4 C5 r r r'.split()
CHC=(('C3','G2','E4 G4'),('G2','D3','F4 B4'),('F2','C3','A4 C5'),('G2','D3','F4 B4'))
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k):
    if p=='r': return p
    m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
def music():
    b=Band('smile',N);n,seq,ch=b.n,b.seq,b.ch
    def cake(f,e,s=3.3,i='cl',v=66,k=0,j0=0,two=None,bass=True,vb=70):
        """a bar of it, as long as it lasts"""
        j=0
        while f+j*s<e-1:
            t=f+j*s;p=CAKE[(j+j0)%32];c=CHC[((j+j0)//8)%4]
            if p!='r': n(i,t,min(s*(1.7 if CAKE[(j+j0+1)%32]=='r' else .9),e-t),up(p,k),v+(6 if (j+j0)%4==0 else 0));two and n(two,t,s*.9,up(p,k+(0 if two!='xy' else 0)),v-10)
            if bass and (j+j0)%4==0: n('tu',t,s*1.5,c[(j//4)%2],vb)
            if bass and (j+j0)%4==2: ch('pz',t,s,c[2],vb-10);n('sn',t,1.4,1,34)
            j+=1
    def stiff(a,e,s=6.6,v=56,cl=True):
        """nothing to smile about here"""
        j=0
        while a+j*s<e-1: t=a+j*s;n('pz',t,3,('C3','G2','C3','D#3')[j%4],v);cl and n('clv',t+s/2,1.4,0,34);j%4==3 and n('bn',t+s/2,2.4,'F#3',v-10);j+=1
    def look(f,g=0,l=10): seq('hp',f,.9,'A#5 G#5 F#5 E5 D5 C5 A#4 G#4',58+g,8.);ch('tr',f,l,'C5 C#5',40+g);n('cel',f+l-2,6,'F#6',52+g)
    def eye(f,v=54): seq('cl',f,2.6,'D3 D#3 F#3 G3',v,2.6)
    # somebody comes with something beautiful
    seq('kal',4,5.,'E5 G5 C6',44,5.);run=lambda f,s,v=60:seq('xy',f,s,'C5 D5 E5 F5 G5 A5 B5 C6',v,s*.9,3);run(DOOR-7,1.4,54);ch('gl' if 0 else 'st',DOOR,14,'C4 E4 G4 C5',58);n('jc',DOOR,12,0,40);cake(DOOR+4,SHB-2,3.3,'fl',60,0,16,None,True,58)
    seq('kal',SHB+1,4,'C6 r',46,6.);seq('cel',DROP,1.6,'C7 B6 A6 G6 F6 E6 D6',44,3.);n('cel',PLOP,12,'C5',62);n('kal',PLOP,12,'C5',60)
    f=WALK
    for i,(t,ft) in enumerate(TG.down): n('tu',t,4,('C3','G2')[i%2],60);n('fl',t,3,('E5','G5','C5','E5')[i%4],50) if ft else n('bn',t+1,2.6,'F#3',56)
    seq('pz',PUT-6,2.,'C4 D4 E4 F4 G4',54,2.);ch('st',PUT+4,18,'C4 E4 G4 C5',50);n('cel',PUT+6,16,'E6',58);n('tri',PUT+6,14,0,40)
    # tick
    n('gong',TICK+2,60,0,34);ch('tr',TICK+4,26,'D4 D#4',30);[seq('cl',f_-2,1.4,p,52,1.4) for f_,p in((ROL1,'D3 F3 G#3'),(ROL2,'E3 G3 A#3'),(ROL3,'F#3 A3 C4'))];n('cb',ROL3+6,12,'D2',44);n('pz',LKL,4,'D#4',52);n('pz',LKR,4,'A3',52)
    # bread and jam
    cake(SHF+2,SEEK,3.3,'fl',58,0,0,'kal',True,56);eye(SEEK,58);ch('tr',SEEB,RNG1-SEEB+12,'F#4 G4',36);look(RNG1,2);n('pz',FURT+3,4,'C#4',62);n('bn',FURT+5,6,'C#3',52)
    seq('fl',BITE+3,3.3,'G5 E5 C5',48,2.6);n('clv',STOPC,2,0,52);seq('bn',LOOKB,5,'E3 D#3 D3',56,4.4);seq('tu',BLEH,4,'C3 B2',60,5.);n('cb',DUST,16,'C2',36)
    seq('cl',SHG+1,5,'D#4 r D4',44,4.);seq('pz',GLB,4,'F#3 G3',58,3.)
    # a cake, in one piece
    s=(ARRB-BIN)/16.;seq('tu',BIN,s*2,'C3 G2 C3 G2 F2 C3 G2 D3',58,s*1.2);seq('bn',BIN,s,'C4 E4 G4 E4 F4 E4 D4 r C4 E4 G4 A4 G4 F4 E4 r',60,s*.8);ch('tr',WOB1-1,30,'B4 C5',42);seq('sn',WOB1,2,'0 0 0 0 0 0 0 0 0 0 0 0 0',24,2.) if 0 else None;n('tim',WOB1,28,'G2',34);n('pz',WOB1+30,4,'G4',44);n('tim',SETD,8,'C2',86);ch('bs',SETD,6,'C3 G3 E4',76)
    seq('pz',WHOLE-4,7,'E4 F4 G4',46,3.);ch('st',BEAM,18,'C4 E4 G4 C5 E5',70);cake(BEAM+1,CRK1,2.8,'acc',62,0,16,'cl',False);look(RNG2,2,8);n('wb',CRK1,2,0,60);n('xy',CRK1,3,'F#5',74);look(CRK2-8,4,8);n('xy',CRK2,3,'F5',78);n('wb',CRK2,2,1,62);ch('tr',CRK1+2,COV-CRK1-2,'F#4 G4',40)
    n('tim',COV,6,'C2',70);n('clv',COV+8,2,0,46);[(n('acc',f_+1,5,'E5',62),n('xy',f_+6,3,p,76),n('tim',g_,5,'C2',64)) for f_,g_,p in((UNC,COV2,'E5'),(UNC2,COV3,'D#5'))];seq('bn',ALLK+2,7,'E3 D#3 D3',52,6.);n('gong',SHJ,40,0,26)
    eye(WATCH-6,58);n('pz',WATCH,5,'G4',74);n('pz',WATCH2,5,'C#4',78);n('cb',WATCH2,16,'C#2',50)
    n('tim',GRIM,6,'C2',72);n('pz',GRIM+4,3,'C3',60);n('kal',KLATE-12,10,'G5',40);n('pz',KLATE,3,'C3',66)
    # four who eat it as if it were cabbage
    [n('mar',PLT+i*4,4,p,60) for i,p in enumerate('C4 D#4 F#4 G4'.split())];n('wb',FRK,2,0,56);stiff(EAT-6,SHL,6.,62);n('jc',EAT+10,3,0,0) if 0 else None
    stiff(SHL,MELT,6.);ch('gl' if 0 else 'cel',MELT+2,20,'E6 G6',50);seq('hp',MELT,1.3,'C4 E4 G4 B4 C5 E5 G5 B5 C6 E6',52,16.);cake(MELT+6,EYEB-3,4.2,'vn',84,0,16,'cel',False);ch('sl',MELT+4,EYEB-MELT-5,'C3 G3 E4',44);n('clv',EYEB-1,2,0,54);ch('tr',EYEB,PULL+8-EYEB,'B3 C4',40);seq('cl',PULL,1.6,'C5 A4 F4 D4 B3',56,1.5);n('pz',PULL+9,4,'C3',58)
    stiff(SHM,PANU-2,6.);n('tim',PANU+1,3,'G2',50);cake(PANU+3,PAND_-1,3.,'kal',62,12,0,'cel',False);n('tim',PAND_+1,3,'C2',56);n('pz',PAND_+4,3,'C3',56)
    # red light, green light
    cake(SHN+4,WH1-3,3.3,'cl',70,0,0,'xy',True,72);cake(WH1+5,WH2-4,3.3,'acc',72,-12,8,'bn',True,74);cake(WH2+5,WH3-4,3.3,'cl',70,0,16,'xy',True,72);cake(WH3+4,WH4-4,3.3,'acc',72,-12,24,'bn',True,74);cake(WH4+5,SHO-9,3.3,'cl',70,0,0,'xy',True,72)
    for f_ in(WH1,WH2,WH3,WH4): n('clv',f_-1,2,0,60);n('tim',f_,4,'C2',64);seq('hp',f_-3,1.,'C5 F#5 C6',50,3.)
    seq('pz',WIPE,2.,'G4 E4 C4 A3',58,2.);n('tb' if 0 else 'bn',WIPE+7,4,'C3',56);n('tu',HOLDK+3,6,'C2',64)
    stiff(SHO,UND+2,6.,52)
    # the feet
    s=4.
    def tap(a,e,j0=0):
        cake(a,e,s,'cl',74,0,j0,'xy',True,80);j=0
        while a+j*s<e-1: t=a+j*s;n('wb',t,1.6,j%2,(46 if j%2 else 58));j%4==2 and n('sn',t,1.6,0,50);j%8==6 and (n('wb',t+s/2,1.4,1,44));j+=1
    tap(DANCE,FRZ,0);n('tim',FRZ,3,'C2',70);eye(DIP+4,50);n('pz',DIP+18,4,'F#3',46);tap(DAN2,SQK,16)
    # oh
    n('cb',SHP,26,'C2',30);seq('pz',SHP+8,5,'E4 r F4',40,3.);ch('tr',SQK2+4,PAN-SQK2-4,'E4 F4',34)
    for i,(p,q) in enumerate((('C3','C4 D#4'),('D3','D4 F4'),('E3','E4 G4'),('F3','F4 G#4'))): f_=PAN+i*8;ch('bs',f_,4,p+' '+q,84);n('tim',f_,4,'C2',70)
    for i,p in enumerate('C4 C#4 D4 D#4 E4 F4 F#4 G4 G#4 A4 A#4 B4'.split()): f_=PAN+30+i*2.5;ch('tr',f_,3.4,p+' '+up(p,1),38+i*3);n('vn',f_,3.,up(p,12),50+i*3)
    n('tim',PAN+30,EYEX-PAN-30,'G2',56);n('cym',EYEX-8,10,0,34);ch('tr',EYEX,BURST-EYEX-3,'B5 C6',44)
    # it gets out
    ch('bs',BURST,7,'C3 G3 C4 E4 G4',112);n('jc',BURST,20,0,84);n('tim',BURST,10,'C2',100)
    for i in range(0,24):
        f_=BURST+3+i*4.2
        if f_<HUSH+6: k=(i%6);fd=max(0.,1-(f_-HUSH+6)/12.) if f_>HUSH-6 else 1.;fd>.1 and (n('acc',f_,2.4,up('G5',-k*2),84*fd**.3),n('cl',f_+1.,2.,up('E5',-k*2),76*fd**.3),n('bn',f_,2.6,up('C4',-k*2),82*fd**.3),n('tu',f_+2,2.6,('C3','G2')[i%2],80*fd**.3),i%2==0 and n('xy',f_+2,2,up('C6',-k*2),66*fd**.3))
    look(RAY,8);look(RAY+6,8);ch('bs',CRK,10,'F2 B2 F3 B3',104);n('tim',CRK,14,'F2',104);n('cym',CRK,20,0,64);n('tim',DROPB,6,'C2',84)
    n('kal',HUSH+14,3,'G5',52);n('kal',HUSH+18,3,'E5',44);seq('tu',HUSH+8,5,'E3 D#3 D3',56,5.)
    ch('sl',SAD+2,26,'A3 C4 E4',46);seq('cl',SAD+3,6.5,'E5 D5 C5 B4',56,6.4);n('cb',SAD+2,24,'A2',42)
    # whose fault is that
    seq('bn',TOE,5,'C3 r D#3 r',52,3.6);seq('pz',TOE+12,2.,'C4 D#4 F#4',52,2.);[n('mar',SHAKB+i*3.6,3,('C4','F#4')[i%2],46) for i in range(2)];n('cel',BEADF,8,'C6',56);n('kal',TOK1,12,'E6',58);n('kal',TOK2,12,'C6',54);seq('cel',TOK2+4,2.4,'C6 B5 A5 G5',36,3.);n('kal',STOPB,22,'C5',60);n('tri',STOPB,16,0,34)
    n('cb',LKB,28,'C2',34);eye(LKB+4,48);look(RNGN,-6,10);n('kal',RNGN+10,14,'C5',58);seq('cl',SHRUG,4,'D#4 D4',48,3.6)
    seq('pz',IDEA+1,5,'E4 A4',50,3.);n('cel',IDEA+12,18,'A6',74);n('tri',IDEA+12,14,1,48)
    # the most beautiful thing in the world
    s=4.6;ch('gt',ADO,8,'C4 E4 G4',60)
    MEL='G5 r E5 F5 G5 r C6 r B5 r A5 G5 A5 r r r'.split()
    for j in range(int((JEAL-ADO)/s)): t=ADO+j*s;p=MEL[j%16];p!='r' and (n('vn',t,s*1.6,p,88),n('fl',t,s*1.4,p,54));j%4==0 and n('ub',t,s*2,('C3','A2','F2','G2')[(j//4)%4],66);j%4==2 and ch('gt',t,s,('E4 G4','E4 A4','F4 A4','F4 B4')[(j//4)%4],54)
    seq('hp',ADO-5,.9,'C4 E4 G4 C5 E5',50,8.);n('kal',ADK+1,14,'E6',56)
    # and I?
    n('vn',JEAL,8,'A#4',50);eye(JEAL+3,60);n('pz',MEE,5,'G4',66);seq('cl',MEE+2,3,'G4 A4 G#4',52,2.6);ch('bs',ANG_,6,'C3 F#3 C4',88);n('tim',ANG_,8,'C2',80);ch('tr',ANG_+3,STARE-ANG_-3,'F#4 G4',44)
    n('gong',STARE,70,0,40);n('kal',STARE+2,16,'C5',50);[n('clv',STARE+4+i*8,2,0,44) for i in range(6)]
    for i,(f_,a) in enumerate(((W1_,'C4 C#4'),(W2_,'D4 D#4'),(W3_,'F4 F#4'))): ch('tr',f_,12,a,46+i*8);look(f_,i*5,10);n('kal',f_+10,8,'C5',62);n('tim',f_,8,'C2',58+i*10)
    seq('cl',TEAR,2.4,'A4 G#4 G4',46,2.4)
    # oh. who's that?
    n('kal',MIRR,20,'C5',56);seq('pz',SEEI,7,'E4 G4',50,3.);seq('hp',PRIM-4,1.1,'C4 E4 G4 B4 C5 E5 G5 B5 C6',56,16.)
    s=3.6;[ (n('vn',PRIM+j*s,s*1.7,p,92),n('acc',PRIM+j*s,s*.9,up(p,-12),62)) for j,p in enumerate('G5 E5 A5 G5 C6 r'.split()) if p!='r'];ch('st',PRIM,BACK_-PRIM-1,'C4 E4 G4',54);n('cel',LOVE,14,'E6',66)
    seq('hp',BACK_,1.,'G#4 A#4 C5 D5 E5 F#5 G#5 A#5 C6 D6 E6',64,5.);ch('tr',BACK_,POP-BACK_,'F#5 G5',62);n('tim',BACK_,POP-BACK_,'G2',70)
    ch('bs',POP,8,'C3 F#3 C4 F#4',110);n('jc',POP,24,0,80);n('tim',POP,14,'C2',104);seq('xy',POP+3,1.6,'C6 A#5 G#5 F#5 E5 D5 C5 A#4',58,1.6)
    seq('fl',POP+14,6.,'E6 D6 C6 B5 A5 G5',30,6.);n('clv',DAZE+7,2,0,50);n('pz',SEEB_,4,'G4',58);n('pz',SEEB_+6,4,'C#4',58);n('acc',COVR,4,'C#5',66);seq('cl',COVR+2,3,'C5 B4',52,3.);seq('bn',SINK-4,3.6,'C4 B3 A#3 A3 G#3 G3',54,3.4);n('tu',SHUT,8,'C2',60)
    # may we?
    n('cb',CLR,10,'C2',30);n('kal',TRY1,8,'E5',44);n('clv',TRY1+7,2,0,40);seq('kal',TRY2,4,'E5 G5',52,6.);n('clv',TRY2+7,2,0,40)
    run(ALLS-8,1.,64);ch('bs',ALLS,8,'C3 G3 C4 E4',84);n('jc',ALLS,16,0,54);cake(ALLS+1,LASTB,3.3,'cl',78,0,0,'xy',True,82)
    a=ALLS+1;j=0
    while a+j*3.3<LASTB: t=a+j*3.3;n('acc',t,2.6,up(CAKE[j%32],-12),70) if CAKE[j%32]!='r' else None;n('sn',t,1.4,1,30+12*(j%4==2));j%8==0 and n('jk',t,2,0,40);j+=1
    n('kal',KLT,8,'C6',60);ch('bs',LASTB-5,3,'G3 B3 D4 F4',76)
    # and I? says the other one
    n('kal',LASTB+2,14,'C5',60);n('clv',BLNK,2,0,52);n('pz',BLNK+7,4,'E4',44);n('pz',ASK+2,4,'F4',44);n('pz',ASK+11,4,'G4',50);n('cb',FOUR,16,'C2',32);seq('bn',FOUR+8,6,'E3 r',46,4.)
    ch('gt',SIGH,10,'C4 E4 G4',58);seq('vn',SIGH,4.6,'G5 E5 F5 G5 r C6',84,5.);ch('sl',SIGH,LAST-SIGH+4,'C3 G3 E4',46);n('fl',KSG,10,'E6',46);n('ub',SIGH,12,'C3',60)
    seq('hp',LAST+4,1.4,'C4 E4 G4 C5 E5 G5 C6',52,20.);ch('st',LAST+8,DARK-LAST-8,'C4 E4 G4 C5',50);n('kal',LAST+8,20,'C6',58);n('cel',IRIS+6,16,'E6',52);n('tu',DARK-1,6,'C2',64);n('pz',DARK-1,6,'C4',60);b.save()
def mix():
    k=Kit('smile',N);P=k.P;pn=lambda x:max(-.8,min(.8,(x-1500.)/900.))
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L,fi=(fi if f==a else .3),fo=(fo if f+L>=b else .5));f+=seg
    sq=lambda f,g=-8,r=1.,p=.3:(P(f,'squeak_toy_03',g,r,p,cut=5),P(f,'squeak_2',g-4,1.2*r,p,cut=6))
    blink=lambda f,g=-20,p=0.:P(f,OG+'pop-1',g,1.8,p,cut=2)
    def rng(f,x0,x1,g=-14):
        for i in range(5): P(f+i*1.5,OG+'magic-2',g+i,1.1+.16*i,lerp(pn(x0),pn(x1),i/4.),cut=5)
        P(f,OG+'whoosh-4',g+1,.8,pn(x0),cut=12)
    crack=lambda f,g=-4,p=0.:(P(f,'crunch_0%d'%(1+int(f)%6),g,1.1,p,cut=6),P(f,OG+'twig_snap-1',g-1,1.,p,cut=5),P(f+1,IM+'impactGlass_light_00%d'%(int(f)%5),g-9,1.4,p))
    whp=lambda f,p=0.,g=-9,r=1.2:(P(f-2,OG+'whoosh-3',g,r,p,cut=9),P(f+2,RP+'cloth2',g-5,1.5,p,cut=5))
    rol=lambda f:(P(f-4,'rubber_stretch_0%d'%(1+f%4),-13,1.3,.3,cut=7),P(f,'zip_0%d'%(1+f%4),-11,1.1,.3,cut=7),P(f+1,RP+'cloth3',-9,1.4,.3,cut=6),P(f+4,IF+'click_002',-18,1.,.3))
    # the door, a thing falls
    bed(OG+'clock_tick-3',0,DOOR,-34,.8);[P(f,RP+'cloth4',-22,1.8,-.4,cut=4) for f in(2,7)];P(DOOR-3,RP+'doorOpen_1',-9,1.1,.6);P(DOOR+3,OG+'whoosh-4',-18,1.,.6);P(DOOR+5,FS+'gasp-2',-21,1.5,-.2,cut=8);P(HOOK,RP+'cloth1',-18,1.4,.6,cut=7);P(SHB+1,IM+'impactMetal_light_001',-15,1.5,.2);P(SHB+4,IM+'impactMetal_light_003',-18,1.8,.2);P(DROP-1,'clonk_1',-14,1.7,.2,cut=4);P(DROP+1,'whistle_fall_02',-21,1.7,.2,cut=11);P(PLOP,OG+'pop-3',-6,1.1,.1,cut=5);P(PLOP,FS+'drip-2',-7,1.,.1);P(PLOP+2,IM+'impactGlass_light_002',-18,1.7,.1)
    sq(SQ1+3,-6,1.,.5);[ (sq(t,-8,.95+.05*i,.5-.03*i) if ft==0 and i<4 else None,P(t,IM+'footstep_concrete_00%d'%(i%5),-13,1.1,.5-.03*i)) for i,(t,ft) in enumerate(TG.down)];[P(t+3,'squeak_1',-23,1.4,.4,cut=3) for t,ft in TG.down if ft==0]
    P(PUT-8,OG+'whoosh-4',-20,1.2,.4);P(PUT+4,IM+'impactGlass_light_001',-11,1.,.4);P(PUT+6,FS+'drip-3',-12,1.,.4);P(PUT+8,FS+'gasp-1',-18,1.5,0,cut=8);P(LETGO+3,OG+'slap-1',-20,1.4,.4,cut=4)
    # it wakes
    P(TICK,IF+'switch_002',-1,.7,.1);P(TICK,OG+'clock_tick-1',-3,.8,.1,cut=6);P(TICK+4,OG+'squish-4',-16,1.4,.1,cut=5);P(TICK+5,RP+'creak2',-20,1.6,.1,cut=8);[rol(f) for f in(ROL1,ROL2,ROL3)];blink(ROL3+6,-16,.2);P(LKL,OG+'whoosh-4',-19,1.8,0);blink(LKL+2);P(LKR,OG+'whoosh-4',-19,1.9,.3);blink(LKR+2)
    # bread
    P(SMILE+2,'squeak_toy_03',-24,1.9,-.2,cut=3);bed(OG+'wing_flap-2',SMILE+2,SEEB,-26,.6,.3,.3,14);P(SEEK,OG+'whoosh-4',-14,.9,.2);P(SEEB,'rubber_stretch_02',-17,1.3,.1,cut=8);rng(RNG1,1350,1140,-11);P(FURT,OG+'pop-2',-10,1.,-.2,cut=4);[P(FURT+i*2,RP+'cloth%d'%(1+i%4),-13,1.8,-.2,cut=3) for i in range(7)]
    P(BITE,FS+'crunch-1' if 0 else 'crunch_02',-8,1.,-.2,cut=5);[P(BITE+5+i*5.7,OG+'squish-%d'%(1+i%5),-15,1.4,-.2,cut=5) for i in range(3)];P(LOOKB+2,OG+'pop-1',-19,1.2,-.2,cut=2);P(BLEH,OG+'squish-3',-10,1.,-.2,cut=8);P(BLEH+2,RP+'cloth1',-12,1.9,-.2,cut=4);[P(DUST+i*5,OG+'slap-1',-20,1.8,.2,cut=3) for i in range(3)];blink(SHG+7);P(GLB,OG+'whoosh-4',-20,1.9,.1)
    # the cake comes in
    [P(BG_.t0+i*BG_.T,IM+'footstep_wood_00%d'%(i%5),-13,.7,-.7+.09*i) for i in range(1,BG_.n+1)];P(WOB1-1,RP+'creak1',-14,1.2,-.2,cut=9);P(WOB1,'boing_ruler_02',-15,1.,0,cut=16);[P(WOB1+i*4,'casino-audio/chips-stack-%d'%(1+i%3),-20,1.4,.1*(-1)**i,cut=5) for i in range(6)];[P(WOB1+3+i*10,FS+'gasp-%d'%(1+i),-16,1.4,(.3,-.4)[i],cut=9) for i in range(2)];P(WOB1+26,OG+'breath-3',-15,1.1,0,cut=12)
    P(SETD-8,OG+'whoosh-4',-15,.9,0);P(SETD,IM+'impactWood_heavy_001',-3,.8,0);P(SETD,OG+'squish-5',-8,.8,0,cut=9);P(SETD+1,IM+'impactGlass_light_000',-9,.9,0);P(SETD+3,'boing_04',-19,1.2,0,cut=10);P(WHOLE,OG+'whoosh-4',-23,1.6,-.1);P(WHOLE+7,OG+'whoosh-4',-23,1.7,.1);P(BEAM,OG+'ding-2',-15,1.6,0,cut=16);P(BEAM+1,RP+'cloth3',-16,1.2,0,cut=6)
    rng(RNG2,1870,1460,-12);crack(CRK1,-3,-.05);P(ESEE,FS+'gasp-3',-15,1.6,.2,cut=8);rng(CRK2-8,1870,1460,-12);crack(CRK2,-3,-.05);P(COV-4,'rubber_stretch_01',-18,1.5,.2,cut=5);P(COV-1,OG+'whoosh-3',-9,1.5,.1,cut=6);P(COV+1,OG+'slap-1',-4,1.1,0,cut=5);P(COV+1,'bonk_pan_01',-14,1.6,.1,cut=5)
    for f_,g_ in((UNC,COV2),(UNC2,COV3)): P(f_,OG+'pop-1',-16,1.1,0,cut=2);crack(f_+7,-4,-.05);P(g_+1,OG+'slap-1',-5,1.15,0,cut=5)
    P(ALLK+4,RP+'creak3',-18,1.4,0,cut=9);P(ALLK+16,'gulp_03',-14,1.2,-.3)
    P(WATCH-2,OG+'whoosh-4',-15,1.7,0);P(WATCH+4,OG+'pop-1',-12,1.3,0,cut=2);P(WATCH2-2,OG+'whoosh-3',-11,1.5,-.1,cut=7);P(WATCH2+4,OG+'arrow-1',-15,1.3,-.2,cut=5)
    P(GRIM,IM+'impactWood_medium_001',-9,1.1,.1);P(GRIM+4,IM+'impactWood_medium_002',-11,1.4,.3);P(KLATE,IM+'impactWood_medium_003',-10,1.3,-.5);[(P(PLT+i*4-4,OG+'whoosh-4',-20,1.8,p,cut=5),P(PLT+i*4,IM+'impactGlass_light_00%d'%i,-11,1.1+.1*i,p)) for i,p in enumerate((-.5,-.2,.2,.4))];P(FRK,'clang_pipe_02',-21,2.,0,cut=5);[P(FRK+i*.7,IM+'impactMetal_light_00%d'%i,-15,1.7+.1*i,(-.5,-.2,.2,.4)[i]) for i in range(4)]
    for i in range(4): P(EAT-4+i*.6,IM+'impactGlass_light_00%d'%i,-14,1.5+.1*i,(-.5,-.2,.2,.4)[i],cut=4);P(EAT+9+i*.5,IF+'click_003',-14,1.+.1*i,(-.5,-.2,.2,.4)[i])
    [P(EAT+14+i*6,OG+'squish-%d'%(1+i%5),-15,1.5,(-.3,.3)[i%2],cut=4) for i in range(4)]
    [P(SHL+i*6,OG+'squish-%d'%(1+i%5),-14,1.1,0,cut=5) for i in range(2)];P(MELT+1,OG+'sparkle-1' if 0 else 'ding_03',-15,1.5,0,cut=20);[P(MELT+6+i*4,'ding_0%d'%(1+i%5),-23,1.9,.4*(-1)**i,cut=8) for i in range(4)];P(EYEB-4,OG+'whoosh-3',-10,1.1,.3,cut=9);P(EYEB,FS+'gasp-2',-17,.8,0,cut=6);P(PULL,OG+'slap-1',-14,1.1,0,cut=4);P(PULL+3,'rubber_stretch_03',-9,.9,0,cut=9);P(PULL+9,'plug_01',-12,1.1,0)
    P(PANU+1,'bonk_pan_03',-4,1.1,0,cut=9);P(PANU+1,OG+'pop-4',-13,1.,0,cut=4);bed(IM+'impactMetal_light_002',PANU+5,PAND_-1,-22,1.8,.05,.1,4);P(PANU+7,OG+'whoosh-4',-14,.9,.4);P(PAND_+1,OG+'pop-3',-8,1.2,0,cut=4);P(PAND_+2,IM+'impactMetal_light_004',-12,1.3,0)
    # the game
    for i,f in enumerate((WH1,WH2,WH3,WH4)): p=.3*(-1)**i;whp(f,p,-6,1.1+.05*i);P(f+4,'rubber_stretch_0%d'%(1+i),-18,1.4,p,cut=5);P(f-5,IM+'impactWood_medium_00%d'%i,-10,1.3,p);P(f+5,OG+'pop-1',-15,1.,-p,cut=2)
    P(WIPE,OG+'whoosh-4',-13,1.2,-.5);P(WIPE+3,OG+'slap-1',-9,1.3,-.5,cut=4);P(WIPE+5,'rubber_stretch_02',-8,.85,-.5,cut=9);P(WIPE+15,'cork_01',-12,1.3,-.5);P(HOLDK+3,OG+'slap-1',-5,1.,-.5,cut=5);P(HOLDK+3,OG+'squish-2',-13,.9,-.5,cut=6)
    # feet
    P(UND-5,OG+'whoosh-4',-15,.8,0)
    for a,e in((DANCE,FRZ),(DAN2,SQK)):
        for j in range(int((e-a)/4.)): f=a+j*4;P(f,IM+'footstep_wood_00%d'%(j%5),-8 if j%2 else -5,1.1+.2*(j%3),(-.5,.0,.3,-.1)[j%4]);P(f+2,IM+'footstep_concrete_00%d'%(j%5),-16,1.7,(.4,-.2)[j%2]);j%4==3 and P(f+2,OG+'slap-1',-17,1.6,.2,cut=3)
    P(FRZ,OG+'slap-1',-12,1.1,0,cut=4);P(DIP,OG+'whoosh-3',-9,.8,.5,cut=10);P(DIP+10,'rubber_stretch_04',-18,1.2,.4,cut=8);blink(DIP+18,-17,.4);P(UPP,OG+'whoosh-4',-13,1.,.5);sq(SQK,0,.8,.4);P(SQK,'squeak_3',-3,.9,.4,cut=12)
    # who was that
    P(SHP+2,OG+'clock_tick-3',-22,.7,0,cut=30,fo=.4);[blink(SHP+8+i*3,-18,(-.4,0,.3)[i]) for i in range(3)];P(SHP+10,OG+'whoosh-3',-12,1.,.3,cut=8);P(SHP+28,OG+'whoosh-4',-18,1.3,0);sq(SQK2,-6,1.35,.4);[P(SQK2+4+i*3,OG+'pop-1',-17,.8+.1*i,(-.4,0,.3)[i],cut=2) for i in range(3)]
    for i in range(4): f=PAN+i*8;P(f-3,OG+'whoosh-3',-8,1.2+.1*i,(-.6,-.2,.2,.6)[i],cut=6);P(f,IM+'impactWood_heavy_00%d'%i,-4,1.1,(-.6,-.2,.2,.6)[i])
    for i in range(7): f=PAN+28+i*4;P(f,'rubber_stretch_0%d'%(1+i%4),-11+i*.6,1.+.07*i,(-.5,.5,-.1,.2)[i%4],cut=9)
    bed('steam_puff_02',PAN+38,EYEX,-18,1.4,.5,.1,20,.2);bed(IM+'impactMetal_light_003',PAN+36,EYEX,-20,1.7,.2,.1,5,.2);bed('boil_01' if 0 else OG+'bubbles-1',PAN+34,EYEX,-20,1.1,.5,.1,30);sq(SQK3,-7,1.6,.6);P(EYEX,OG+'whoosh-1',-10,1.3,0,cut=8);P(EYEX+3,'ratchet_01',-15,1.2,0,cut=6)
    # everything
    P(BURST,'pop_balloon_01',-1,.8,0);P(BURST,OG+'ground_slam-2',-5,1.1,0);P(BURST,OG+'spray-1',-6,1.,0,cut=12)
    for i,f in enumerate(range(BURST+4,HUSH+4,5)): P(f,'squeak_toy_0%d'%(1+i%3),-15,(.7,1.5,1.1,1.9)[i%4],(-.1,.3,-.4,.5)[i%4],cut=4);P(f+1,'bonk_wood_0%d'%(1+i%6),-12,1.2,.2,cut=3)
    for i in range(5): P(RAY+i*3,OG+'magic-2',-8,.8+.12*i,(-.1,-.4,0,-.5,.2)[i],cut=9);P(RAY+i*3,OG+'whoosh-4',-10,.9+.1*i,(-.1,-.4,0,-.5,.2)[i],cut=9)
    crack(CRK,1,-.05);P(CRK,OG+'ground_slam-3',-3,.9,0);P(CRK,IM+'impactPlate_heavy_001' if 0 else IM+'impactGlass_heavy_001',-5,1.,0);P(CRK+4,OG+'squish-1',-7,.8,0,cut=10);P(BRDF-1,'twang_cable_01',-7,1.3,-.4,cut=8);P(BRDF+4,IM+'impactWood_heavy_003',-3,.9,-.4);P(BRDF+6,RP+'creak1',-10,1.,-.4,cut=16)
    [P(BRDF+3+i*2.6,IM+'impactMetal_light_00%d'%(i%5),-9-(i%3)*2,1.1+.12*(i%5),-.5+.06*i) for i in range(11)];P(DROPB-2,OG+'twig_snap-1',-3,.8,-.1,cut=6);P(DROPB+3,IM+'impactSoft_heavy_001',-2,.8,-.1);P(HUSH+7,OG+'squish-5',-6,.8,0,cut=10);P(HUSH+9,IM+'impactSoft_medium_003',-7,.9,0);P(HUSH+18,'squeak_toy_01',-20,1.7,-.4,cut=3);P(HUSH+23,FS+'gasp-1',-14,1.3,-.4,cut=9)
    # and it dusts its hands
    [P(SAD+5+i*5,OG+'slap-1',-17,1.8,.4,cut=3) for i in range(4)];P(SAD+3,OG+'breath-3',-14,.8,-.1,cut=22);P(SAD+16,'casino-audio/chips-stack-1',-20,1.2,0,cut=6);P(SAD+20,FS+'drip-4',-18,.9,0)
    P(TOE+6,RP+'cloth2',-14,1.1,.3,cut=8);P(TOE+10,'rubber_stretch_03',-10,1.2,.3,cut=7);P(TOE+14,'cork_02',-7,.8,.3);P(TOE+15,OG+'whoosh-4',-15,1.3,.3);[P(SHAKB+i*3.6,RP+'cloth4',-13,1.3,.3,cut=4) for i in range(2)];sq(SHAKB+2,-14,1.2,.3);P(BEADF,OG+'pop-3',-9,1.3,.3,cut=3);P(TOK1,IM+'impactGlass_medium_001',-6,1.3,.3);P(TOK1,'bonk_wood_02',-11,1.6,.3,cut=3);P(TOK2,IM+'impactGlass_light_001',-10,1.4,.3);bed('wheels_spokes_02' if 0 else 'marble_roll_01' if 0 else IF+'scroll_001',TOK2+3,STOPB,-24,.6,.1,.3,8,.2);P(STOPB,IM+'impactGlass_light_004',-15,1.1,.2)
    P(LKB+4,OG+'whoosh-4',-15,1.,.3);rng(RNGN,1730,1770,-14);P(RNGN+10,IM+'impactGlass_light_002',-13,.9,.2);P(SHRUG,RP+'cloth1',-16,1.3,.3,cut=6);blink(IDEA+1,-19);blink(IDEA+5,-19);P(IDEA+12,OG+'ding-2',-12,1.8,0)
    P(ADO,FS+'gasp-2',-13,1.5,.2,cut=10);P(ADB-5,IM+'impactSoft_medium_002',-12,1.3,0);P(ADB,FS+'gasp-1',-14,.9,-.1,cut=10);P(ADT,FS+'gasp-3',-15,1.3,.3,cut=9);P(ADK,FS+'gasp-2',-15,1.2,-.4,cut=10);[P(ADO+10+i*7,'ding_0%d'%(1+i%5),-23,2.,.3*(-1)**i,cut=8) for i in range(6)]
    P(JEAL+2,RP+'creak2',-17,1.4,.1,cut=8);P(MEE,OG+'slap-1',-13,1.4,.1,cut=3);P(ANG_,OG+'wing_flap-1',-7,1.1,.1,cut=8);P(ANG_,'steam_puff_01',-13,1.2,.1,cut=9);P(STARE-3,OG+'whoosh-2',-8,1.,.2,cut=12)
    for i,f in enumerate((W1_,W2_,W3_)): rng(f,1900,1200,-9+i);P(f+10,IM+'impactGlass_medium_00%d'%i,-9,1.,-.3);crack(f+10,-9+i,-.3);P(f+3,'rubber_stretch_0%d'%(1+i),-15,1.+.1*i,.3,cut=9)
    P(TEAR,FS+'drip-1',-9,1.2,.4);P(TEAR+1,'squeak_1',-20,1.6,.3,cut=5);P(SEEI,OG+'whoosh-4',-20,1.6,-.1);P(SEEI+7,OG+'whoosh-4',-20,1.7,.1);P(PRIM,RP+'cloth1',-14,1.7,0,cut=6);[P(PRIM+4+i*6,OG+'wing_flap-2',-20,1.5,0,cut=5) for i in range(3)];P(LOVE,'ding_02',-12,1.6,0,cut=20)
    for i in range(6): P(BACK_+i*1.8,OG+'magic-2',-5,.7+.14*i,0,cut=7)
    P(BACK_,OG+'whoosh-1',-7,.8,0,cut=13);P(TICK if 0 else POP,IF+'switch_002',-1,.7,.1);P(POP,'pop_balloon_02',0,.7,.1);P(POP,OG+'wing_flap-1',-1,.8,.1,cut=12);P(POP,OG+'ground_slam-2',-7,1.3,.1);[P(POP+4+i*6,OG+'wing_flap-2',-18-i,1.4+.1*(i%3),.5*(-1)**i,cut=6) for i in range(9)]
    blink(DAZE+3,-12,.1);blink(DAZE+7,-12,.1);P(SEEB_-4,OG+'whoosh-4',-18,1.7,.1);P(SEEB_+4,OG+'whoosh-4',-18,1.8,.1);P(COVR,OG+'slap-1',-9,1.5,.1,cut=4);P(COVR+1,FS+'gasp-3',-13,1.8,.1,cut=8);P(COVR+7,'squeak_1',-17,1.8,.1,cut=5);P(SINK,'slide_whistle_down_01',-15,1.2,.1,cut=14);P(SHUT,IF+'switch_002',-6,.8,.1);P(SHUT,FS+'drip-2',-12,.9,.1);P(SHUT+1,'zip_02',-14,.9,.1,cut=6)
    # careful
    blink(TRY1+7,-18);blink(TRY2+7,-18);P(TRY1,'squeak_toy_01',-26,1.5,-.1,cut=2);P(ALLS,OG+'whoosh-3',-9,1.2,0);[P(ALLS+i*3,OG+'slap-1',-13,1.2+.1*i,(-.3,.3)[i%2],cut=3) for i in range(5)];P(KLT,OG+'pop-3',-13,1.4,-.4,cut=3)
    for i,f in enumerate(range(DIG+2,LASTB-2,4)): P(f,OG+'squish-%d'%(1+i%5),-10-(i%2)*2,.9+.15*(i%4),(-.4,.0,.3,.4)[i%4],cut=6);i%2 and P(f+1,'crunch_0%d'%(1+i%6),-15,1.3,(.2,-.3)[(i//2)%2],cut=4)
    [P(LASTB+4+i*6,OG+'squish-%d'%(1+i%5),-18,1.2,.3*(-1)**i,cut=5) for i in range(5)];blink(BLNK,-10);blink(BLNK+3,-13);[P(f,IM+'impactGlass_light_00%d'%i,-19,1.6,0,cut=4) for i,f in enumerate((BLNK+7,ASK+2,ASK+11))];P(FOUR,'gulp_02',-11,1.,-.1);P(FOUR+8,OG+'whoosh-4',-21,1.6,0);P(SIGH,OG+'breath-3',-9,1.05,0,cut=22);P(SIGH+3,OG+'breath-2',-13,1.4,.3,cut=16);P(KSG,OG+'breath-3',-13,1.3,-.4,cut=14)
    [P(LAST+8+i*3,'ding_0%d'%(1+i%5),-20,1.9,.2*(-1)**i,cut=9) for i in range(3)];sq(SQK4,-3,1.05,.0)
    c=[0,SHB,SHC,TICK,SHF,SEEK,STOPC,SHH,WOB1,SHI,BEAM,CRK1,SHJ,SHK_,PLT,MELT,EYEB,SHN,SHO,DANCE,FRZ,DAN2,SHP,PAN,EYEX,BURST,HUSH,SAD,TOE,LKB,ADO,JEAL,STARE,MIRR,PRIM,BACK_,DAZE,CLR,ALLS,LASTB,SIGH,DARK,END];lv=[-22,-23,-21,-23,-22,-21,-25,-23,-21,-26,-21,-20,-23,-24,-22,-21,-22,-18.5,-25,-18,-24,-18,-27,-19,-20,-16.5,-23,-25,-23,-24,-21,-21,-20,-24,-21,-17.5,-22,-28,-17.5,-25,-21,-24]
    nm='room string walk wake bread look bleh carry wobble whole beam crack watch grim plates melt pull game stiff feet frozen feet2 who windows eye laugh hush sad boot bead adore jealous duel mirror love back bald may joy ask sigh squeak'.split()
    k.fx*=1.42;k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
