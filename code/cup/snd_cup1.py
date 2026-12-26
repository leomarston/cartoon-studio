"""snd_cup1.py: Give It Back. A marimba above, bones below: the dead have no breath, so there's no trumpet down there until the goal. python3 snd_cup1.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/cup']
from snd_kit import *
from cup1 import *
N=END;FS='freesound/';IF='interface-sounds/'
TB_='G4 C5 E5 D5 C5 E5 G5 r F5 E5 D5 C5 D5 r G4 r A4 D5 F5 E5 D5 F5 A5 r G5 F5 E5 D5 C5 r r r'.split()
MIN='E4 A4 C5 B4 A4 C5 E5 r D5 C5 B4 A4 B4 r E4 r F4 A4 D5 C5 B4 D5 F5 r E5 D5 C5 B4 A4 r r r'.split()
CHA=(('C3','G2','E4 G4 C5'),('F2','C3','F4 A4 C5'),('D3','A2','F4 A4 D5'),('G2','D3','F4 G4 B4'))
CHM=(('A2','E2','C4 E4 A4'),('E2','B2','B3 D4 G#4'),('D2','A2','D4 F4 A4'),('E2','B2','B3 D4 G#4'))
def music():
    b=Band('cup1',N);n,seq,ch=b.n,b.seq,b.ch
    def tune(i,T,f,s,v,e,k=.9,st=0):
        j=0
        while f+j*s<e:
            p=T[(j+st)%32]
            if p!='r': n(i,f+j*s,min(s*k,e-f-j*s),p,v+(7 if j%4==0 else 0))
            j+=1
        return (j+st)%32
    def street_(f,s,e,v=1.):
        j=0
        while f+j*s<e: t=f+j*s;c=CHA[(j//8)%4];j%4==0 and n('ub',t,s*2,c[(j//4)%2],66*v);j%4==2 and ch('gt',t,s,c[2],46*v);j%4==3 and ch('gt',t,s*.7,c[2],34*v);n('shk',t,1.2,j%2,(30 if j%2 else 20)*v);j+=1
    def bones(f,s,e,v=1.,dr=True,st=0):
        """the band down there"""
        j=0
        while f+j*s<e:
            t=f+j*s;q=j+st;c=CHM[(q//8)%4];q%2==0 and n('ub',t,s*1.7,c[(q//2)%2],78*v);q%2==1 and ch('gt',t,s*.8,c[2],52*v);n('rat' if q%4==3 else 'shk',t,1.2,q%2,(34 if q%2 else 24)*v);q%8 in(3,6) and n('clv',t,1.5,0,44*v)
            if dr: q%4==0 and n('jk',t,3,0,66*v);q%4==2 and n('js',t,2,1,48*v);n('jh',t,1.2,q%3,26*v)
            j+=1
    # above
    S=5.;tune('mar',TB_,6,S,58,PTN-4);street_(6,S,PTN-4,.8);n('pz',POPB,4,'G5',60);seq('cui',PTN,3,'1',40);n('pz',PTN,5,'F#4',66);n('pz',SEE,5,'D#4',60);n('wb',SEE+10,2,1,44)
    seq('mar',OFFS,3.5,'C5 E5 C5 E5 C5 E5',50,3.);seq('pz',GIV-2,5,'G4 B4 D5',54,4.);n('cel',TAKE+3,12,'C6',52);seq('hp',ROLL,1.4,'C4 E4 G4 C5 E5 G5',50,10.)
    st=tune('mar',TB_,PLAY,4.4,72,KICK);tune('fl',TB_,PLAY,4.4,52,KICK);street_(PLAY,4.4,KICK,1.);n('jc',KICK,16,0,54);ch('st',KICK,6,'C4 G4 C5',80)
    seq('st',KICK+4,1.5,'C6 B5 A5 G5 F5 E5 D5 C5',56,1.5);k=0;f=float(ROLLD)
    while f<STOP: n('mar',f,3,('G5','E5','C5','A4','G4','E4','D4','C4')[k%8],60-k*2);f+=2.6+k*.45;k+=1
    n('tri',STOP,10,0,34);seq('pz',DOGS+2,5,'C4 D4',48,3.);ch('tr',SNIF,LICK-SNIF,'G4 A4',26);n('cui',LICK,5,0,50);n('pz',DROP+1,6,'C3',66)
    n('pzb',HANDM,6,'C3',62);n('pzb',HANDM+7,6,'G2',58);seq('bn',GULP-3,8,'E3 D#3',46,7.)
    n('tim',ROAR,26,'C2',70);n('tbf',ROAR,14,'C3',50) if 0 else None;n('scr',ROAR-2,26,0,60);ch('tr',ROAR,26,'C3 F#3 B3',48);n('jc',FALL,16,0,40)
    # falling: the marimba turns into bones
    G='C6 B5 A5 G5 F5 E5 D5 C5 B4 A4 G4 F4 E4 D4 C4 B3 A3 G3 F3 E3 D3 C3'.split()
    for i in range(30): f=FALL+2+i*1.35;p=G[int(i*len(G)/30.)];n('mar',f,2,p,62*(1-i/36.));i>8 and n('xy',f+.6,2,p if int(p[-1])>3 else p[0]+'4',30+i*2)
    n('tim',LAND,14,'A2',96);n('bd',LAND,10,0,90);ch('cb',LAND,18,'A1',60)
    # a full house
    ch('sl',STAD,46,'A2 E3 C4 E4',44);n('gong',STAD+4,40,0,46);seq('xy',TURNH,1.4,'A4 C5 E5 A5',70,1.4);n('wb',TURNH+8,2,2,60);n('wb',TURNH+11,2,1,50)
    for i,f in enumerate((B1-18 if B1-18>BNC else BNC,B1,B2,B3)):
        up='A4 B4 C5 D5 E5 F5 G5 A5 G5 F5 E5 D5 C5 B4'.split();f0=(B1,B2,B3,B4)[i];f0<ASK and [n('xy',f0+j*1.3,1.4,p,44+3*min(j,13-j)) for j,p in enumerate(up) if f0+j*1.3<ASK-1];f0<ASK and (n('mar',f0,6,'A2',78),n('bd',f0,5,0,64))
    n('pz',ASK+3,5,'E4',50);seq('pz',PUTS,4,'A3 G#3',56,3.);n('cb',SIGH,14,'E2',44);n('wb',TOK,3,0,92);n('pz',PNT+1,4,'E4',62);n('pz',PNT+5,4,'A4',62);seq('wb',PNT+8,3,'1 0 1 0' if 0 else '1',40)
    seq('gt',DEAL,3,'E3 F3 G#3 A3 B3 C4',62,3.);n('clp',ONEF,2,0,50);n('xy',ONEF+1,8,'E5',74)
    ch('gt',KPR,10,'E3 B3 E4 G#4',84);seq('gt',KPR+12,3,'F4 E4 D4 C4 B3 A3 G#3',60,3.);ch('gt',CRACK+14,8,'E3 B3 E4 G#4',90);n('clp',CRACK+14,2,0,56);n('rat',CRACK,10,0,46)
    # one: she's quick, he's longer
    S=4.;bones(RUN1,S,HOOK-1);tune('xy',MIN,RUN1,S,68,HOOK-1);ch('st',HOOK-1,5,'A3 E4 G#4',84);n('slp',HOOK,3,0,70);seq('xy',STOLE-3,1.4,'A4 C5 E5 G#5 A5 C6',72,1.4);bones(STOLE+4,S,GOY-1,.8,True,4)
    # two: eyes shut
    [n('sn',GOY+2+i*2,1.6,1,24+i*5) for i in range(10)];ch('tr',GOY,KICK2-GOY,'E3 B3',44);n('bd',KICK2,6,0,90);seq('st',FLY2,1.5,'E4 F4 G#4 A4 B4 C5 D5 E5',70,1.5);ch('gt',CATCH2,8,'A2 E3 A3 C4 E4',92);n('slp',CATCH2,3,0,66);seq('xy',CATCH2+7,2.,'E5 D5 C5 B4 A4',60,1.6)
    # three: the fence
    [n('sn',SHOT3+2+i*2,1.6,1,24+i*5) for i in range(8)];ch('tr',SHOT3,KICK3-SHOT3,'F3 C4',46);n('bd',KICK3,6,0,90);seq('xy',FENCE,.8,'A5 G5 F5 E5 D5 C5 B4 A4 A5 G5 F5 E5',66,.8);n('mar',BOUNCE,6,'E3',90);n('xy',BOUNCE,4,'E5',90);seq('st',BOUNCE+2,1.6,'E5 D5 C5 B4 A4 G#4 F4 E4',60,1.6);seq('xy',BACKT,.9,'A4 B4 C5 D5 E5 F5 G5 A5',62,.9);ch('gt',BACKT+11,8,'A2 E3 A3 C4 E4',84);n('clp',BACKT+11,2,0,50)
    # sleep, love
    T=9.;seq('gt',SLUMP+2,T,'A2 E3',44,T);n('kal',SLUMP+6,10,'C5',40);seq('pz',NOSE,3,'E4 F4',40,2.);n('pz',EYE1,4,'A4',52)
    seq('hp',LOVE-3,1.,'F3 A3 C4 F4 A4 C5 F5 A5',56,14.);seq('vn',LOVE,3.6,'C6 A5 F5 A5',70,4.);ch('st',LOVE,15,'F4 A4 C5',54);n('pz',SNAP_,4,'A3',70)
    k=0;f=SNAP_+3.
    while f<MISS-3: n('xy',f,1.8,('A4','E4','C5','E4','B4','E4','A4','C5')[k%8],56);k%2==0 and n('pz',f,2.4,('A2','E3')[(k//2)%2],52);f+=2.6;k+=1
    n('pz',MISS+2,5,'E4',56);n('pz',MISS+8,5,'D#4',56);n('wb',TRIP-3,2,0,50);seq('xy',TRIP+7,1.,'A5 E5 F5 C5 D5 A4 B4 F4 G4 E4 F4 C4',78,1.);n('bd',TRIP+7,8,0,80)
    n('pz',GETIT+2,3,'A4',50);n('pz',GETIT+8,3,'B4',54);n('pz',GETIT+14,8,'C5',66);n('xy',GETIT+14,4,'C6',66);seq('pz',PLAN,3,'A3 C4 A3 C4 E4 G#4',46,2.4);n('cym',RUN-2,12,0,40)
    # the run
    s=2.5;j=0;f=float(RUN);A='A3 A3 C4 A3 E4 A3 D4 C4 A3 A3 F4 A3 E4 D4 C4 B3'.split();e=KP2+2
    while f+j*s<e:
        t=f+j*s;h=(j//32)%4;sh=(0,0,3,5)[h];nt=A[j%16];n('eg',t,s*.8,_tr(nt,sh),74);j%2==0 and n('ub',t,s*1.6,_tr(('A2','A2','E3','A2')[(j//2)%4],sh-12 if sh>2 else sh),86);n('jh',t,1.2,j%3,38);j%8==0 and n('jk',t,3,0,84);j%8==4 and n('js',t,2.4,1,78);j%16==14 and n('jk',t,2,0,60);j%4==2 and n('shk',t,1.2,0,36);j+=1
    tune('xy',MIN,RUN,5.,84,e);tune('st',MIN,RUN+40,5.,60,e,.6,8)
    for a in(R1-4,R2-4): ch('gt',a,5,'A3 E4 A4 C5',84);n('jc',a,10,0,50)
    n('jc',R3-6,16,0,66);seq('xy',R3-6,.9,'C6 A5 E5 F5 D5 B4 G4 A4 E4 C4',76,.9);[n('jht' if i%2 else 'jlt',R3-3+i*2,2.,0,70) for i in range(6)]
    seq('st',KA1-5,1.2,'E5 F5 G5 A5 B5 C6 D6',72,1.2);n('pz',KA1,4,'E3',80);seq('st',KA2-5,1.2,'D6 C6 B5 A5 G5 F5 E5',72,1.2);n('pz',KA2,4,'E3',80);n('xy',KA2+5,4,'E4',80);n('tim',KA2+5,8,'E2',76)
    # eye to eye
    n('tub',KEYES,26,'E3',84);n('eg',KEYES+4,14,'E3',84);seq('eg',KEYES+10,4,'B3 C4 B3',70,5.);n('clp',KEYES+14,2,0,44);ch('tr',KEYES,SWING-KEYES,'E3 F3',36)
    ch('tr',SWING,HIT-SWING-3,'E4 B4 F5',50);[n('sn',SWING+2+i*1.3,1.2,1,16+i*4) for i in range(17)];n('scr',FOOT-6,18,0,70)
    n('bd',HIT,14,0,126);n('tim',HIT,20,'E2',116);n('gong',HIT,40,0,60);ch('st',COMET,JAW-COMET+6,'E5 G#5 B5 E6',66);ch('tr',COMET,JAW-COMET+6,'E4 G#4 B4 D5',66);seq('hp',COMET,1.,'E4 G#4 B4 E5 G#5 B5 E6 B5 G#5 E5 B4 G#4 E4 G#4 B4 E5 G#5 B5',58,8.)
    n('tim',NET,14,'A2',110);n('jc',NET,26,0,80);n('bd',NET,8,0,100)
    # and now somebody down there has a trumpet
    f=GOAL-3;s=4.;j=0
    while f+j*s<SADC-3:
        t=f+j*s;c=CHA[(j//8)%4];j%2==0 and (n('ub',t,s*1.6,c[(j//2)%2],84),n('tu',t,s*1.4,c[(j//2)%2],60));j%2==1 and ch('gt',t,s*.8,c[2],64);j%4==0 and n('jk',t,3,0,74);j%4==2 and n('js',t,2,1,64);n('jh',t,1.2,j%3,34);j+=1
    tune('tp',TB_,f,s,96,SADC-3);tune('tb',[_tr(p,-12) if p!='r' else p for p in TB_],f,s,74,SADC-3);tune('st',TB_,f,s,66,SADC-3);tune('xy',[_tr(p,12) if p!='r' else p for p in TB_],f,s,66,SADC-3);ch('bs',f,8,'C4 E4 G4 C5',100);n('jc',f,20,0,70)
    # it was theirs for a day
    T=9.;seq('gt',SADC+2,T/1.5,'A2 E3 A3 C4 E3 A3',46,T);n('kal',GIVEB+1,14,'E5',48);n('kal',GIVEB+8,14,'C5',46);ch('sl',DROOP,20,'A2 E3 C4',40);seq('vn',DROOP+1,5,'E5 D5 C5',44,6.);ch('tr',OLDB,TLOOK-OLDB-1,'B4 C5',30);[n('teeth' if 0 else 'cas' if 0 else 'clv',OLDB+9+i*2,1.2,0,22) for i in range(4)];n('cb',OLDB+4,12,'E2',46)
    seq('pz',TLOOK+3,6,'E4 D4',44,4.);n('cui',CHEW+2,3,1,40);n('cui',CHEW+7,3,0,40);n('pz',CHEW+12,4,'E4',44);seq('st',BIG,2.2,'E4 F4 F#4 G4 G#4 A4 A#4 B4 C5 C#5 D5 D#5 E5',40,2.2,2);n('pz',LOOSE,4,'C5',66)
    for i,f0 in enumerate((BO1,BO2,BO3)): [n('mar',f0+j*1.3,1.6,p,46+3*min(j,13-j)) for j,p in enumerate('C4 E4 G4 C5 E5 G5 C6 E6 C6 G5 E5 C5 G4 E4'.split()) if f0+j*1.3<TEAR];n('mar',f0,6,'C3',80);n('bd',f0,5,0,60);ch('gt',f0+9,4,'E4 G4 C5',50)
    ch('st',TEAR+6,16,'F4 A4 C5',50);n('cel',TEAR+9,14,'C6',56);n('cel',TEAR+13,12,'F6',52);seq('hp',TEAR+4,1.4,'F4 A4 C5 F5 A5',46,10.)
    f=UP;j=0
    while f<BACK-3: p='C4 E4 G4 C5 D4 F4 A4 D5 E4 G4 C5 E5 F4 A4 D5 F5 G4 B4 D5 G5'.split();n('xy' if f<TOP-22 else 'mar',f,2,p[j%20],54+j*.6);j%4==0 and n('hp',f,6,p[j%20],48);f+=2.;j+=1
    ch('st',UP,TOP-UP,'C4 G4',44);ch('st',TOP-22,28,'G3 D4 B4 D5',62);n('scr',TOP-22,22,0,60);ch('hn',TOP-14,18,'G3 B3 D4',56)
    # nobody has been waiting for long
    S=6.;tune('mar',TB_,BACK+1,S,54,SHOEB-2);street_(BACK+1,S,SHOEB-2,.66);seq('pz',SHOEB,5,'G4 B4 D5',54,4.);seq('mar',ON-4,3,'E5 F5 G5',56,3.);ch('mar',ON+5,10,'C4 E4 G4 C5',62);ch('gt',ON+5,12,'C3 G3 E4 C5',62);n('tri',ON+5,10,0,40)
    seq('tu',DOGIN+1,5,'C2 G2 C2 G2 C2',58,4.);seq('xy',DOGIN+1,5,'C5 G4 C5 G4 E5',56,3.);T=5.;tune('cl',TB_,SITD+4,T,50,LOOKA-2);ch('gt',SITD+4,5,'E4 G4 C5',40);ch('gt',SITD+14,5,'E4 G4 C5',40);ch('gt',SITD+24,5,'F4 A4 C5',40)
    n('pzb',HOUT+1,6,'C3',72);n('pzb',HOUT+8,6,'G2',66);[n('wb',TAPS+i*1.6,1.4,i%3,44) for i in range(4)];[n('wb',TAPS+14+i*1.6,1.4,i%3,40) for i in range(4) if TAPS+14<LOOKB+4];n('pz',LOOKB+1,5,'F#4',50)
    seq('oca',AWAY+3,5,'G5 E5 r C5 D5 E5 r',44,4.4);ch('pz',END-14,5,'C3 E4 G4 C5',74);n('xy',END-14,3,'C6',84);b.save()
def _tr(p,k):
    NN='C C# D D# E F F# G G# A A# B'.split();m=NN.index(p[:-1])+12*int(p[-1])+int(k);return NN[m%12]+str(m//12)
def mix():
    k=Kit('cup1',N);P,SR=k.P,k.SR
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L,fi=(fi if f==a else .3),fo=(fo if f+L>=b else .5));f+=seg
    def boing_(f,g,r=1.,pan=0.): P(f,'bounce_ball_0%d'%(1+int(f)%3),g,r,pan);P(f,IM+'impactSoft_medium_00%d'%(int(f)%5),g-3,1.1*r,pan)
    def kick(f,g=0.): P(f,IM+'impactPunch_heavy_00%d'%(int(f)%5),g,1.,0);P(f,'bounce_ball_01',g-4,.8,0);P(f-3,OG+'whoosh-3',g-7,1.4,0,cut=8);P(f+1,OG+'whoosh-5',g-8,1.5,.3,cut=14)
    def clack(f,g,r=1.,pan=0.): P(f,'bonk_coconut_0%d'%(1+int(f)%4),g,r,pan)
    run_=lambda G,g,w='concrete',r=1.4:[P(G.t0+i*G.T,IM+'footstep_%s_00%d'%(w,i%5),g,r,0) for i in range(1,G.n+1)]
    # the street
    bed(OG+'bird-1',0,PLAY,-30,1.,.3,.4,60);[P(20+i*47,OG+'bird-%d'%(2+i%4),-27,1.,.5*(-1)**i,cut=24) for i in range(5)];P(10,'rubber_stretch_01',-16,1.2,-.3,cut=26);P(POPB,'pop_balloon_01',-10,1.8,-.3,cut=5);P(POPB,OG+'pop-3',-7,1.3,-.3,cut=4);P(PTN-19,'slurp_straw_01',-19,1.4,.3,cut=9);P(PTN,OG+'whoosh-4',-18,1.6,.3)
    P(SEE,OG+'whoosh-4',-24,2.,0);P(OFFS+3,RP+'cloth1',-13,1.3,0);P(OFFS+8,'cork_01',-9,1.3,0);[P(OFFS+4+i*7,IM+'footstep_concrete_00%d'%i,-15,1.5,0) for i in range(3)];P(TAKE,RP+'handleSmallLeather',-11,1.2,.2);P(TAKE+3,OG+'slap-1',-20,1.5,.2,cut=4);P(ROLL-1,IM+'impactSoft_medium_001',-12,1.5,.2);P(ROLL+1,'roll_settle_01',-19,1.4,.1,cut=14)
    for f,g in((FL1,-9),(FL2,-8),(FL3,-9),(PASS,-7),(ARR,-8)): boing_(f,g,1.2);P(f+1,OG+'whoosh-4',g-13,1.8,0)
    P(WIND,OG+'breath-1',-14,1.2,-.2,cut=9);P(WIND+4,'rubber_stretch_03',-17,.9,-.2,cut=8);kick(KICK,3);P(KICK+2,'whistle_fall_02',-17,1.5,.4,cut=14);[P(ROLLD+f_,'bounce_ball_0%d'%(1+i%3),-9-i*2,1.1,.0) for i,f_ in enumerate((3,11,18,24,28))];P(ROLLD+4,'roll_settle_02',-15,1.2,0,cut=30);run_(GD1,-14);run_(GD2,-13,r=1.1)
    P(STOP,'clonk_4',-9,1.3,.1);P(STOP+4,'clonk_2',-17,1.6,.1,cut=5);[P(DOGS+i*3,IM+'footstep_concrete_00%d'%i,-16,2.,0) for i in range(4)];[P(SNIF+1+i*3,OG+'breath-1',-19,2.2,.1,cut=2) for i in range(3)];P(LICK,OG+'squish-3',-8,1.5,.1,cut=8);P(DROP,OG+'pop-2',-7,.9,.1,cut=5);P(DROP+2,'whistle_fall_01',-17,1.3,0,cut=22,fo=.4);P(LOOKD+8,'bounce_ball_02',-26,.8,0);P(LOOKD+3,FS+'gasp-1',-17,1.4,-.2,cut=8)
    P(HANDM,OG+'slap-1',-15,1.7,-.3,cut=4);P(GULP,'gulp_02',-10,1.2,0)
    bed(OG+'wind-2',POV,FALL,-24,.7,.2,.2);[P(HEADS+i*3,OG+'whoosh-4',-20,1.4+.2*i,(-.4,.4,0)[i]) for i in range(3)];bed(OG+'applause-1',ROAR,CRK+4,-6,.62,.15,.25);P(ROAR,OG+'roar-2',-11,.6,0,cut=26,fo=.4);P(CRK,'clang_pipe_01',-4,.9,0,cut=20);P(CRK+2,'creak_1',-6,.8,0,cut=12);P(CRK+4,'clang_pipe_03',-8,1.1,.2,cut=20)
    P(FALL,'slide_whistle_down_01',-9,.9,0,cut=44);P(FALL,OG+'whoosh-1',-8,.6,0,cut=30);bed(OG+'wind-1',FALL,LAND,-14,1.4,.1,.1);[P(FALL+3+i*8,FS+'gasp-%d'%(1+i%3),-18,1.2+.2*i,(-.4,.4,0,.2)[i%4],cut=10) for i in range(4)]
    P(LAND,OG+'ground_slam-2',1,1.,0);P(LAND,IM+'impactSoft_heavy_001',0,.8,-.1);P(LAND+3,IM+'impactSoft_heavy_003',-5,1.1,.1);P(LAND+5,'squeak_toy_03',-13,1.,-.2,cut=6);P(LAND+7,OG+'dust-1' if 0 else RP+'cloth3',-16,.8,0)
    # a hundred thousand heads
    bed(OG+'cave' if 0 else OG+'wind-3',STAD,BNC,-33,.6,.3,.3);[P(TURNH+i*.9,'bonk_coconut_0%d'%(1+i%4),-9-i*.7,1.3+.06*(i%5),.7*math.sin(i*2.1)) for i in range(16)];P(TURNH,'teeth_clack_01',-7,.9,0)
    for f in(B1,B2,B3,B4): boing_(f,1,.85);[clack(f+3+i*.8,-17-(i%3)*2,1.5+.08*(i%5),.8*math.sin(i*1.7)) for i in range(7)];[clack(f+11+i*.8,-18-(i%3)*2,1.2+.08*(i%5),.8*math.sin(i*2.3)) for i in range(6) if f+11<ASK]
    P(ASK+2,OG+'slap-1',-17,1.7,-.1,cut=4);clack(PUTS,-6,1.1,.1);P(PUTS+1,'teeth_clack_02',-13,1.1,0);P(SIGH+1,OG+'breath-3',-12,.7,0,cut=16);P(LETGO+3,OG+'whoosh-4',-22,1.3,0);clack(TOK,3,.7);P(TOK,'bonk_wood_02',-2,.8,0);P(TOK+4,'clonk_3',-17,1.4,0,cut=4)
    for i in range(8): P(TOK+4+i*2.4,'teeth_clack_0%d'%(1+i%2),-15-(i%3)*2,1.1+.1*(i%4),.4);P(PNT+7+i*2,'ratchet_01',-27,1.6,.2,cut=2)
    P(DEAL,OG+'whoosh-4',-15,1.2,.2);clack(DEAL+4,-12,1.5,.2);clack(ONEF+4,-9,1.7,.1)
    P(KPR,OG+'ground_slam-1',-10,1.,0);[P(CRACK+i*1.1,OG+'twig_snap-%d'%(1+i%2),-9+(i%3),1.1+.1*i,0,cut=3) for i in range(10)];P(CRACK,'ratchet_02',-14,1.1,0,cut=11);P(CRACK+15,OG+'whoosh-3',-13,.9,0,cut=9);clack(CRACK+17,-6,.8)
    # the match
    bed(OG+'crowd-1',RUN1,SLUMP,-29,.8,.4,.4);run_(GR1,-13,'wood',1.6);[P(RUN1+i*7,'bounce_ball_02',-15,1.3,0,cut=5) for i in range(4)];clack(HOOK-6,-4,1.,.2);P(HOOK-6,'cork_02',-9,.9,.2);P(HOOK-3,OG+'whoosh-3',-6,1.3,.2,cut=8);clack(HOOK+1,-3,1.1,.1);P(HOOK+1,'bounce_ball_01',-8,1.,.1);P(STOLE-3,OG+'whoosh-4',-13,1.2,.3)
    for i in range(3): P(STOLE+2+i*8,'bonk_wood_01',-11,1.1,.3)
    [P(STOLE+4+i*1.5,'teeth_clack_0%d'%(1+i%2),-14-(i%3)*2,1.+.1*(i%5),.6*math.sin(i)) for i in range(10)]
    P(GOY+5,OG+'breath-1',-14,1.1,0,cut=9);kick(KICK2,3);P(LONG-4,'cork_01',-5,.9,-.1);clack(LONG-3,-5,1.,-.1);[clack(LONG+i*1.2,-8,1.+.12*i,-.2-.1*i) for i in range(5)];P(CATCH2,OG+'slap-1',-2,.9,-.5,cut=8);P(CATCH2,IM+'impactSoft_heavy_002',-3,1.2,-.5);[P(CATCH2+3+i*1.3,'teeth_clack_0%d'%(1+i%2),-13-(i%3)*2,1.+.1*(i%5),.6*math.sin(i)) for i in range(12)]
    P(SHOT3+5,OG+'breath-1',-14,1.3,0,cut=9);kick(KICK3,3);[P(FENCE+i*.5,'bonk_wood_0%d'%(1+i%7),-9-(i%3)*2,.9+.08*i,-.6+.08*i) for i in range(15)];P(BOUNCE,'boing_03',-7,1.1,.1,cut=18);P(BOUNCE,'bonk_wood_03',-1,.8,.1);boing_(BOUNCE,0,.9,.1);P(BOUNCE+3,OG+'whoosh-5',-8,1.2,-.2,cut=14);[P(BACKT+i*.6,'bonk_coconut_0%d'%(1+i%4),-11-(i%3)*2,1.+.08*i,.6-.09*i) for i in range(13)];clack(BACKT+11,-4,.8)
    # he sleeps
    P(SLUMP+2,FS+'snore-1',-13,1.5,.3,cut=30,fo=.3);P(SLUMP+3,OG+'breath-3',-15,1.,-.3,cut=20);P(SLIDE+2,'roll_settle_03',-15,1.5,.6,cut=12);P(SLIDE+14,'bonk_wood_04',-11,1.5,.3);[P(NOSE+1+i*2.5,OG+'breath-1',-17,2.3,.2,cut=2) for i in range(3)];P(EYE1,OG+'pop-1',-13,1.8,.2,cut=2);P(LOVE,OG+'pop-4',-9,1.4,.2,cut=5);[P(LOVE+2+i*3,OG+'heartbeat-1',-9,1.6,.2,cut=3) for i in range(4)];P(SNAP_-1,'teeth_clack_01',-5,1.4,.2);clack(SNAP_,-8,1.4,.2);P(SNAP_+2,OG+'dog-3',-14,1.3,.2,cut=8)
    [P(SNAP_+4+i*2.4,IM+'footstep_wood_00%d'%(i%5),-16,2.,.3) for i in range(5)];[P(DIG+i*2,OG+'dig-1',-12,1.6+.1*(i%3),.3,cut=3) for i in range(8)];P(DIG+17,IM+'impactSoft_medium_002',-10,1.2,.3)
    P(MISS+3,'bonk_wood_05',-12,1.,0);P(MISS+9,OG+'pop-1',-17,1.2,0,cut=2);P(TRIP-2,RP+'creak3',-9,1.2,0,cut=9);P(TRIP+2,OG+'whoosh-3',-10,.9,-.2,cut=8);P(TRIP+7,'scramble_coconut_01',-3,1.,-.2,cut=22);P(TRIP+7,OG+'ground_slam-4',-6,1.1,-.2);[P(TRIP+8+i*1.5,'bonk_wood_0%d'%(1+i%7),-9-i,1.+.07*i,-.4+.08*i) for i in range(9)]
    P(GETIT+14,OG+'ding-2',-17,1.8,0);[P(PLAN+5+i*2,OG+'breath-1',-20,1.8+.2*(i%2),0,cut=2) for i in range(5)];P(PLAN+12,OG+'dog-3',-10,1.2,.1,cut=8)
    # the run
    bed(OG+'crowd-1',RUN,KEYES,-19,.8,.3,.2);bed(OG+'wind-1',RUN,KP2,-22,1.5,.2,.2);[P(RUN+i/.30,IM+'footstep_wood_00%d'%(i%5),-13,1.5,-.2) for i in range(1,43)];[P(RUN+4+i*9,'bounce_ball_02',-17,1.2,-.1,cut=5) for i in range(15)]
    for t0 in(R1,R2): clack(t0-13,-5,1.1,.5);P(t0-13,OG+'whoosh-5',-8,1.4,.4,cut=9);P(t0-8,OG+'whoosh-3',-10,1.5,.2,cut=7);P(t0-4,'teeth_clack_01',-1,1.3,.2);clack(t0-4,-3,1.5,.2);P(t0-3,OG+'dog-3',-12,1.4,.2,cut=7);[P(t0+5+i*2,'bonk_wood_0%d'%(1+i%7),-9-i,1.+.1*i,-.1-.1*i) for i in range(6)]
    P(R3-9,OG+'dog-1',-9,1.2,.3,cut=9);P(R3-6,'crash_wood_02',-2,1.4,.3,cut=20);[P(R3-6+i*1.1,'bonk_wood_0%d'%(1+i%7),-2-i*.5,.9+.1*(i%6),.3-.08*i) for i in range(14)];P(R3-6,OG+'ground_slam-2',-5,1.2,.2);[clack(R3+2+i*2,-9-i*.6,1.1+.1*(i%4),-.1*i) for i in range(7)]
    for t0,pn in((KA1,.3),(KA2,-.3)): P(t0-6,OG+'whoosh-2',-4,1.3,-pn,cut=12);P(t0,'teeth_clack_02',0,1.2,0);[clack(t0+i,-6,1.2+.15*i,pn) for i in range(4)];P(t0+2,OG+'dog-3',-11,1.3,pn,cut=7)
    P(KA2+5,OG+'ground_slam-1',-5,1.2,0);clack(KA2+5,-2,.7);P(KA2+11,'clonk_5',-12,1.,0,cut=5)
    # eye to eye
    P(KEYES,OG+'whoosh-1',-5,1.2,0,cut=9);P(KEYES+1,IM+'impactMetal_heavy_001',-9,.6,0);[P(KEYES+4+i*8,OG+'heartbeat-1',-2,1.,0,cut=7) for i in range(4)];P(KEYES+13,FS+'drip-2',-9,1.2,.4);P(SWING,OG+'wind-3',-15,1.2,0,cut=12);P(SWING+1,OG+'breath-1',-10,1.1,0,cut=11);P(FOOT,OG+'whoosh-2',-12,.8,0,cut=9);[P(FOOT+4+i*1.1,OG+'twig_snap-1',-15,1.8+.12*i,-.2,cut=2) for i in range(5)];P(HIT-4,OG+'whoosh-3',-2,1.1,0,cut=6)
    P(HIT,OG+'ground_slam-5',4,.8,0);P(HIT,IM+'impactPunch_heavy_002',4,.7,0);P(HIT,'bounce_ball_01',0,.6,0);P(HIT,OG+'thunder-1',-6,1.4,0,cut=30,fo=.6);bed(OG+'campfire-1',COMET,NET,-8,1.6,.1,.1);P(COMET,OG+'whoosh-1',-2,.8,0,cut=24);bed('whoosh_long_01',COMET,JAW+4,-7,1.2,.1,.2);P(JAW+1,'rubber_stretch_02',-10,1.3,0,cut=6);P(JAW+4,FS+'gasp-2',-10,.7,0,cut=6)
    P(NET,'teeth_clack_01',3,.7,0);P(NET,OG+'ground_slam-3',0,1.,0);P(NET,'cork_02',-2,.7,0);P(NET+2,OG+'spring-3',-7,.8,0,cut=16);P(NET+5,'boing_02',-10,.8,0,cut=14);bed(OG+'applause-1',NET+5,SADC-2,-4,.8,.3,.7);bed(OG+'crowd-1',GOAL,SADC,-10,.9,.3,.5);[P(HATS+i*1.2,OG+'pop-%d'%(1+i%5),-11,.9+.08*(i%6),.8*math.sin(i*1.9),cut=4) for i in range(16)];[P(HATS+3+i*2,OG+'whoosh-4',-15,1.2+.1*(i%4),.7*math.sin(i*2.7)) for i in range(8)]
    [P(PILE+i*8,IM+'footstep_wood_00%d'%(i%5),-9,1.2,-.3) for i in range(4)];P(PILE+4,OG+'dog-1',-9,1.2,.3,cut=9);P(PILE+15,OG+'dog-3',-10,1.3,.3,cut=9);[P(PILE+2+i*4,'bonk_wood_0%d'%(1+i%7),-19,1.2,.3) for i in range(5)]
    # nobody says anything
    P(GIVEB,IM+'impactSoft_medium_003',-15,1.4,0);P(GIVEB+5,OG+'breath-3',-16,.7,.2,cut=18);[clack(DROOP+2+i*1.6,-20-i*.4,.8+.05*(i%4),.7*math.sin(i*2.2)) for i in range(9)];P(DROOP+3,OG+'breath-2',-13,.6,0,cut=22,fo=.4);P(OLDB+1,'clonk_2',-11,.9,0);P(OLDB+3,'bonk_wood_01',-7,.8,.3);[P(OLDB+9+i*1.4,'teeth_clack_0%d'%(1+i%2),-17,1.6,0,cut=2) for i in range(7)];P(OLDB+12,FS+'drip-1',-16,1.4,0)
    [P(CHEW-6+i*5,OG+'eat-%d'%(1+i%5),-15,1.3,.1,cut=4) for i in range(5)];P(CHEW+15,'rubber_stretch_01',-14,1.1,.1,cut=12);P(BIG+1,'rubber_stretch_02',-11,1.,.1,cut=12);P(BIG+18,'rubber_stretch_04',-8,.8,.1,cut=14);P(LOOSE,OG+'pop-4',-6,1.,.1,cut=6);P(LOOSE+1,OG+'whoosh-4',-17,.9,.1)
    for f in(BO1,BO2,BO3): boing_(f,-1,.7);P(f,'boing_01',-12,.8,0,cut=12);[clack(f+3+i*.8,-17-(i%3)*2,1.5+.08*(i%5),.8*math.sin(i*1.7)) for i in range(7) if f+3<TEAR]
    bed(OG+'applause-1',BO3+4,UP+20,-13,.8,.4,.8);P(TEAR+4,FS+'drip-3',-13,1.3,0);P(TEAR+9,OG+'breath-3',-15,.9,0,cut=16)
    [P(UP+i*2.2,'bonk_wood_0%d'%(1+i%7),-9,.9+.05*i,.2*(-1)**i) for i in range(14)];P(UP+2,OG+'whoosh-1',-9,.8,0,cut=26);bed(OG+'wind-1',UP+8,TOP+4,-19,1.,.4,.3);P(TOP-16,OG+'whoosh-3',-7,.9,0);[P(TOP-8+i*20,OG+'bird-%d'%(1+i),-22,1.,.4*(-1)**i,cut=20) for i in range(3)]
    # and here she still is
    [P(BACK+6+i*41,OG+'bird-%d'%(1+i%5),-26,1.,.5*(-1)**i,cut=24) for i in range(5)];P(INHAND,IM+'impactSoft_medium_002',-10,1.4,-.2);P(INHAND+1,'bounce_ball_03',-14,1.3,-.2,cut=6);[P(SNIFM+2+i*3,'squeak_toy_03',-22,1.5,-.2,cut=3) for i in range(3)];P(SHOEB,RP+'cloth2',-15,1.3,-.1,cut=6);P(SHOEB+4,OG+'slap-1',-18,1.5,0,cut=4);P(ON,'cork_02',-9,1.,0);P(ON+3,IM+'footstep_concrete_002',-9,1.2,0);P(BACK+30,FS+'drip-2',-17,1.3,-.3)
    P(DOGIN,OG+'whoosh-4',-12,1.2,.1);P(DOGIN+9,IM+'footstep_concrete_001',-10,1.7,.3);[P(DOGIN+11+i*3,IM+'footstep_concrete_00%d'%(i%5),-16,2.,.3) for i in range(4)];clack(DOGIN+10,-9,1.4,.3);[P(SCR+i*2,IF+'scratch_00%d'%(1+i%5),-15,1.6,.3,cut=3) for i in range(10)];[P(SCR+2+i*4,IM+'footstep_concrete_00%d'%(i%5),-13,1.3,.4) for i in range(5)];P(SCR+6,OG+'dog-5',-19,1.2,.3,cut=12)
    P(HOUT-1,OG+'whoosh-4',-13,.9,.1);clack(HOUT+2,-4,.9,.1);P(HOUT+4,FS+'gasp-1',-15,1.2,-.3,cut=8);P(HOUT+5,FS+'gasp-3',-17,1.4,-.2,cut=8);[clack(TAPS+i*1.6,-7-i*.6,1.5+.1*i,.1) for i in range(4)];[clack(TAPS+14+i*1.6,-8-i*.6,1.5+.1*i,.1) for i in range(4)];P(LOOKB,OG+'whoosh-4',-22,1.8,-.1);P(AWAY+1,OG+'pop-1',-19,1.4,.3,cut=2);[clack(AWAY+22+i*1.6,-10-i*.6,1.5+.1*i,.1) for i in range(4)]
    c=[0,PTN-4,PLAY,ROLLD,DROP,POV,FALL,LAND,STAD,BNC,ASK,KPR,RUN1,GOY,SLUMP,LOVE-3,SNAP_,MISS,RUN,KP2,KEYES,SWING,HIT,GOAL-3,SADC,BIG,BO1,UP,BACK,DOGIN,HOUT,END];lv=[-21,-22,-19,-22,-25,-21,-20,-24,-23,-21,-23,-21,-19,-20,-25,-20,-22,-23,-17,-20,-22,-20,-18,-17,-24,-22,-20,-20,-22,-22,-23];nm='street shoe play roll drain roar fall land house bounce ask keeper one two sleep love dig miss run dog eyes swing shot goal sad gum pink up back arm hand'.split()
    k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
