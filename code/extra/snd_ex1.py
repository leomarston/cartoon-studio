"""snd_ex1.py: Extra Time, The Can. In their heads an orchestra. In the street a can. python3 snd_ex1.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/extra']
from snd_kit import *
from ex1 import *
N=END;FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/'
MOL='A4 r A4 C5 E5 r r D5 C5 r B4 C5 D5 r r r E5 r E5 G5 A5 r r G5 F5 E5 D5 E5 C5 r r r'.split()
DUR='C5 r C5 E5 G5 r r F5 E5 r D5 E5 F5 r r r G5 r G5 B5 C6 r r B5 A5 G5 F5 G5 E5 r r r'.split()
CM=(('A2','E2','A3 C4 E4'),('G2','D3','G3 B3 D4'),('C3','G2','C4 E4 G4'),('F2','C3','F3 A3 C4'));CD=(('C3','G2','C4 E4 G4'),('D3','A2','D4 F4 A4'),('E3','C3','C4 E4 G4'),('F2','G2','F3 A3 C4'))
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k):
    if p=='r': return p
    m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
def music():
    b=Band('ex1',N);n,seq,ch=b.n,b.seq,b.ch
    def war(a,e,s=4.,T=MOL,C=CM,j0=0,lead=('tp','hn'),v=96,drums=True,k=0,ost=True):
        j=0
        while a+j*s<e-.5:
            t=a+j*s;q=(j+j0)%32;p=T[q];c=C[q//8];L=1
            while T[(q+L)%32]=='r' and L<4: L+=1
            p!='r' and [n(i,t,min(s*L*.92,e-t),up(p,k-(12 if i=='hn' else 0)),v-(8 if i=='hn' else 0)+(8 if q%4==0 else 0)) for i in lead];n('tu',t,s*.8,up(c[1] if q%8==6 else c[0],k),86 if q%2==0 else 70)
            if ost: n('st',t,s*.8,up(c[2].split()[(0,1,2,1)[q%4]],k+12),70)
            if q%4==0: ch('tb',t,s*1.6,' '.join(up(x,k) for x in c[2].split()),78)
            if drums:
                q%4==0 and n('bd',t,4,0,104);q%4==2 and n('sn',t,3,0,88);n('jk',t,1.6,0,40+(14 if q%2 else 0));q%16==15 and [n('sn',t+u*s/3,1.5,0,70) for u in(1,2)];q%32==0 and n('cym',t,20,0,60)
            j+=1
    def hit(f,ps='A2 E3 A3 C4 E4',v=112,d=9): ch('bs',f,d,ps,v);n('tim',f,d,ps.split()[0],v-6);n('bd',f,6,0,112);n('cym',f,24,0,72)
    def rise(a,e,lo='A3',v=40): L=max(2,int((e-a)/2.4));[(n('tr',a+i*2.4,3.4,up(lo,i),v+i*3),n('vn',a+i*2.4,3.,up(lo,i+12),v+6+i*3)) for i in range(L)];n('tim',a,e-a,'A2',60)
    # four o'clock
    seq('kal',18,9,'E5 r C5',34,9.);seq('oca',B+2,6,'A4 r r C5',34,6.);rise(EYE-2,C1-1,'E4',44);seq('hp',EYE,1.,'A3 C4 E4 A4 C5 E5 A5 C6',56,8.)
    # the final
    hit(C1);[n('st',C1+j*4,3,('A4','C5','E5','C5')[j%4],62) for j in range(10)];[n(i,C1+3,13,p,v) for i,p,v in(('hn','A3',92),('hn','E4',90),('tb','A2',84))];[n(i,C1+16,16,p,v) for i,p,v in(('hn','C4',94),('hn','G4',92),('tb','C3',84))];hit(BOOM,'A1 A2 E3 A3',118,12);n('gong',BOOM,50,0,74)
    hit(C2,'D3 A3 D4 F4 A4',104,6);seq('tp',C2+3,2.6,'A4 D5 F5 A5',88,2.4);hit(C2+11,'G#2 D3 G#3 B3 D4',108,8);ch('tr',C2+13,D-C2-14,'G#3 B3 D4',56);n('tim',C2+14,D-C2-14,'E2',62)
    war(D,R1,4.,j0=0)
    # and in the street
    seq('pz',R1+4,6,'A3 r r',40,3.)
    # the three
    [(hit(F1+5+i*3.4,p,100+4*i,5)) for i,p in enumerate(('E2 B2 E3','F2 C3 F3','G2 D3 G3 B3'))];ch('tb',ROAR,F2-ROAR,'E2 B2 F3',96);n('tu',ROAR,F2-ROAR,'E2',96);ch('tr',ROAR,F2-ROAR-1,'E4 F4',52);n('gong',ROAR,30,0,56);war(F2,R2,3.3,j0=16,v=94);seq('st',F2,1.65,'A4 B4 C5 D5 E5 F5 G5 A5 B5 C6 B5 A5 G5 F5 E5 D5',62,1.6)
    seq('pz',R2+3,6,'A3 r C4',40,3.);n('cl',LIDF+8,8,'D4',36)
    # the beast
    hit(H1,'D2 A2 D3 G#3',112,10);seq('tb',H1+4,2.6,'D3 D#3 E3 F3 F#3 G3 G#3 A3',94,2.6);seq('xy',H1+4,1.3,'D5 F5 G#5 B5 D6 B5 G#5 F5 D5 F5 G#5 B5 D6 F6',62,1.3);[n('sn',H1+4+i*1.6,1.4,0,44+i*4) for i in range(12)];n('jc',FRZ-6,16,0,80);ch('tr',FRZ-5,R3-FRZ+4,'D5 D#5',58)
    # the cat
    seq('bn',R3+3,6,'A2 r C3 r',46,4.);seq('cui',LIFT+3,4,'A3',52,8.);seq('pz',LIFT+10,3.4,'E3 F3 E3 F3',44,2.6);n('bn',PUTD,5,'A2',46);n('kal',PUTD+8,8,'E5',36)
    # now
    hit(J1,'A2 E3 A3 C4',96,6);seq('st',J1+2,2.,'A3 C4 E4 A4 C5 E5 A5 C6 E6 C6 A5 C6 E6 A6 E6 C6 E6 A6 C7',66,2.);n('cel',FL,20,'A6',84);rise(J1+12,KICK-1,'A3',46);n('gong',KICK,80,0,96);hit(KICK,'A1 A2 E3 A3 C4 E4',122,12)
    war(L1,SPACE,4.,j0=16,v=104);ch('sl',L1,SPACE-L1,'A3 C4 E4 A4',70);n('cym',SPACE-10,12,0,54)
    seq('cel',SPACE,3.,'A5 E6 C6 A6 E6 C7 A6 E7',58,8.);seq('hp',SPACE+1,1.5,'A3 E4 A4 C5 E5 A5 C6 E6 A6 C7',48,20.);ch('sl',SPACE,DOWN-SPACE,'A3 E4 C5',48);n('oca',SPACE+4,18,'E5',40)
    war(DOWN,M1,3.6,j0=24,v=106);rise(M1-2,CATCH-1,'E4',60);hit(CATCH,'F1 F2 C3 F3 A3 C4',122,12);n('gong',CATCH,60,0,80)
    for i in range(int((STOP-PUSH)/4)): t=PUSH+i*4;u=i/14.;n('sn',t,2,0,60+i*2);n('sn',t+2,2,0,50+i*2);n('bd',t,3,0,96);ch('tb',t,3.4,up('F2',i//2)+' '+up('C3',i//2),84);n('tp',t,3.4,up('C5',i//2),86+i);n('hn',t,3.4,up('F4',i//2),84+i);n('st',t,1.9,up('F5',i//2),62);n('st',t+2,1.9,up('C5',i//2),60)
    ch('tr',STOP-2,N1-STOP+1,'B4 C5 D#5 F#5',72);n('tim',STOP-6,N1-STOP+4,'E2',84)
    # the can runs out of breath, and the tune with it
    f=N1+4;g=4.4
    for i,p in enumerate('A4 A4 C5 E5 D5 C5 B4 C5 D5'.split()): 
        if f<STILL+6: n('kal',f,10,p,52-i*3);f+=g;g*=1.27
    n('pz',O1+4,4,'E4',36);n('pz',FACES+4,5,'A3',48);n('pz',FACES+9,5,'E3',48);seq('bn',P1+6,7,'A2 r E3',44,4.);seq('fl',BLOW-8,1.5,'A4 B4 C5 D5 E5',42,1.5)
    # two storms
    hit(Q1,'A1 A2 E3 A3 D#4',118,10);n('gong',Q1,60,0,80);war(Q1+4,Q2,4.,lead=('tp',),j0=0,v=100);[n('tb',Q1+4+i*8,7,p,100) for i,p in enumerate('A2 G#2 G2 F#2'.split())];hit(Q2,'B1 B2 F#3 B3 F4',118,10);war(Q2+2,R4-8,3.5,k=2,j0=16,lead=('tp','hn'),v=106);rise(R4-12,R4-1,'E4',62)
    n('fl',R4+3,22,'E5',34);seq('kal',POOF,3,'E5 C5 A4',40,4.);n('tu',DROP1,4,'A2',58);n('tu',DROP2,4,'E2',62)
    # somebody goes for a walk
    for i in range(6): f=S1+i*8;f<HALT-4 and (n('ub',f,5,('A2','E2')[i%2],58),i<5 and n('cl',f+4,3,('C4','E4','D4','B3','C4')[i],44))
    n('xy',TOK+1,3,'A5',62);n('kal',TOK+12,8,'C6',40);n('kal',PAST+12,14,'E6',52);seq('bn',NOT,6,'E3 r D#3',48,4.);n('cb',T1,16,'A2',34);n('pz',LOOKD+9,4,'E4',44);seq('cl',LOOKD+15,2.,'D4 r',40,2.);seq('pz',LOOKK+6,3.,'A4 r',38,3.)
    # goal
    hit(U1,'C2 C3 G3 C4 E4 G4',124,14);[n('tub',U1+i*9,30,p,90) for i,p in enumerate('C5 G4 E5'.split())];war(U1+2,V1,3.4,DUR,CD,0,('tp','hn'),106);n('jc',U1,24,0,84)
    ch('sl',V1,GLEAM-V1+16,'C3 G3 E4 C5',70);[(n('hn',V1+f_,d,p,92),n('hn',V1+f_,d,up(p,-5),84),n('vn',V1+f_,d,up(p,12),70)) for f_,d,p in((0,7,'C4'),(8,4,'E4'),(12,6,'G4'))];rise(V1+8,BURSTH-1,'G4',46);hit(BURSTH,'C2 C3 G3 C4 E4 G4',120,14);seq('hp',BURSTH,1.,'C4 E4 G4 C5 E5 G5 C6 E6 G6',72,16.);[(n('tp',BURSTH+2+f_,d,p,98),n('hn',BURSTH+2+f_,d,up(p,-12),92)) for f_,d,p in((0,7,'G5'),(8,4,'F5'),(12,4,'E5'),(16,8,'G5'),(26,16,'C6'))];n('cel',GLEAM,18,'C7',92);n('tri',GLEAM,16,0,60);n('tim',BURSTH+4,W1-BURSTH-6,'C2',60)
    # well then
    seq('oca',W1+4,7,'C5 r E5 G5',50,7.);ch('gt',W1+4,8,'C4 E4',40);seq('bn',ROLL,5,'C3 r G2',50,4.);n('pz',ROLL+10,4,'G3',46);seq('sn',READY,3.,'0 0 0 0',0,1.) if 0 else None;seq('kal',GRIN-16,4,'G5 r C6',48,5.);run_='C4 D4 E4 F4 G4 A4 B4'.split();[n('pz',GRIN+6+i*2,2,p,50+i*4) for i,p in enumerate(run_)]
    war(X1,Y1,4.,DUR,CD,0,('tp','hn'),108);n('cym',X1,24,0,80);n('jc',X1,20,0,70);[n('cl',X1+j*4,3.4,up(p,12),70) for j,p in enumerate(DUR[:13]) if p!='r'];[n('xy',X1+j*4,3.,up(p,12),64) for j,p in enumerate(DUR[:13]) if p!='r']
    # nobody has gone in
    s=6.
    for j,p in enumerate(DUR[:8]): t=Y1+3+j*s;t<KIK-2 and (p!='r' and n('oca',t,s*1.4,p,54),j%2==0 and ch('gt',t,s*1.6,CD[j//8][2],46),j%4==0 and n('ub',t,s*2,CD[j//8][0],50))
    n('sn',KIK-4,4,0,30);seq('hp',KIK,1.2,'C5 E5 G5 C6 E6',46,8.)
    [n('xy',f,3,p,60-i*4) for i,(f,p) in enumerate(zip(TOKS,'C6 A5 G5 E5 D5 C5'.split()))]
    seq('pz',ALLRUN,2.6,'C4 D4 E4 F4 G4 A4 G4 F4 E4 D4 C4 D4 E4 F4 G4',58,2.2);seq('bn',ALLRUN,5.2,'C3 G2 C3 G2 C3 G2 C3',58,3.);seq('fl',ALLRUN+2,2.6,'G5 A5 B5 C6 B5 A5 G5 A5 B5 C6',40,2.2)
    seq('kal',CATW+8,7,'C5 E5 G5 C6',42,10.);ch('gt',IRIS,14,'C4 E4 G4',46);n('ub',IRIS,14,'C3',46);ch('pz',DARK-2,5,'C3 G3 E4',54);b.save()
def mix():
    k=Kit('ex1',N);P=k.P;pn=lambda x:max(-.8,min(.8,(x-900.)/900.))
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L,fi=(fi if f==a else .3),fo=(fo if f+L>=b else .5));f+=seg
    real=((0,C1),(R1,F1),(R2,H1),(R3,J1),(N1,Q1),(R4,U1),(W1,X1),(Y1,DARK));REP=lambda f,g,p=0.,r=1.:(P(f,IM+'impactTin_medium_00%d'%(int(f)%5),g,r,p) if 0 else P(f,IM+'impactMetal_light_00%d'%(int(f)%5),g,r,p),P(f,'clonk_%d'%(1+int(f)%4),g-6,1.5*r,p,cut=4))
    for i,(a,b) in enumerate(real): bed(OG+'crickets-1',a,b,-41,1.1 if a<Y1 else .8,.05,.05);bed(OG+'ocean_wave-1',a,b,-36,.5,.1,.1,60,.5);P(a+12,OG+'seagull-%d'%(1+i%5),-31,1.,.7*(-1)**i,cut=20)
    step=lambda f,g=-20,p=0.,r=1.7:P(f,IM+'footstep_concrete_00%d'%(int(f)%5),g,r,p)
    # four o'clock
    P(16,OG+'paper-1',-24,1.5,-.5,cut=6);P(BITE1+2,'bite_apple_01',-20,1.3,-.5,cut=6);[P(BITE1+9+i*7,'crunch_0%d'%(1+i%6),-26,1.5,-.5,cut=3) for i in range(5)];[P(f,OG+'slap-1',-20,.8,.6,cut=4) for f in(CLAP+4,CLAP+13)];P(B+12,RP+'cloth1',-24,1.8,0,cut=4);P(B+22,OG+'whoosh-4',-26,1.8,0);P(EYE-1,OG+'whoosh-1',-8,1.2,0,cut=10)
    # epic: air, crowd, weight
    for a,b,g in((C1,R1,-16),(F1,R2,-19),(H1,R3,-19),(J1,N1,-17),(Q1,R4,-20),(U1,W1,-10),(X1,Y1,-13)): bed(OG+'crowd-1',a,b,g,1.,.05,.03);P(a,OG+'whoosh-2',-7,1.1,0,cut=12)
    boom=lambda f,g=-3,r=.8:(P(f,OG+'ground_slam-2',g,r,0),P(f,SF+'lowFrequency_explosion_000',g-3,1.,0,cut=30),P(f,IM+'impactPunch_heavy_00%d'%(int(f)%5),g-2,.8,0))
    P(C1,IM+'impactPunch_heavy_000',-6,.8,0);boom(BOOM,-2);P(BOOM,OG+'clap-1',-6,.6,0);P(BOOM+2,OG+'wind-1',-12,.8,0,cut=26);P(C2,OG+'whoosh-3',-6,1.1,-.4,cut=8);P(C2+3,OG+'sword-1' if 0 else 'ding_01',-14,1.6,-.4,cut=14);P(C2+9,OG+'whoosh-3',-6,.8,.4,cut=9);P(C2+12,IM+'impactPunch_heavy_002',-5,.7,.4);P(C2+18,OG+'magic-2',-12,1.8,-.3,cut=8)
    for j in range(13): f=D+3+j*pi/.42;f<R1-2 and (P(f,IM+'footstep_grass_00%d'%(j%5),-4,.8,-.1),P(f,IM+'impactSoft_heavy_00%d'%(j%5),-10,1.,-.1));f+3<R1 and P(f+3,IM+'impactPunch_medium_00%d'%(j%5),-14,1.4,.2)
    bed(OG+'wind-3',D,R1,-15,1.3,.1,.03)
    # tip tip tip
    for j in range(10): f=R1+4+j*2.5;step(f,-21,-.4);j%2==0 and REP(f+1,-25,-.35,1.2+.1*(j%3))
    [P(f,'crunch_0%d'%(1+int(f)%6),-26,1.5,-.4,cut=3) for f in(R1+2,R1+9,R1+17,R1+24)]
    for i in range(3): boom(F1+5+i*3.4,-6+i,.7+.1*i);P(F1+3+i*3.4,OG+'rockslide-1' if 0 else 'body_fall_0%d'%(1+i),-10,.6,(-.5,.5,0)[i])
    P(ROAR,OG+'roar-1',-8,.7,0,cut=30);[P(ROAR+3+i*5,IM+'impactMetal_heavy_00%d'%i,-7,.7+.1*i,(-.5,.5,.1)[i]) for i in range(3)];P(F2,OG+'whoosh-1',-4,1.2,-.5,cut=10);[P(F2+4+i*6,OG+'whoosh-3',-7,1.2+.1*i,(-.4,.1,.5)[i],cut=8) for i in range(3)];[P(F2+7+i*6,IM+'impactMetal_heavy_00%d'%(i+1),-9,.8,(-.3,.2,.5)[i]) for i in range(3)]
    for j in range(11): f=R2+3+j*2.5;step(f,-21,0.);j%2==0 and REP(f+1,-25,.05,1.2+.1*(j%3))
    P(LIDF-6,'squeak_2',-23,1.2,.1,cut=5);P(LIDF,'pot_lid_01' if 0 else IM+'impactPlate_medium_001',-9,.9,.15);P(LIDF,'bonk_pan_02',-9,1.1,.15,cut=9);[P(LIDF+4+i*2.4,IM+'impactPlate_light_00%d'%i,-15-i*2,1.2+.1*i,.15,cut=4) for i in range(4)]
    P(H1,OG+'roar-3',-2,.9,.4,cut=30);P(H1+4,OG+'whoosh-1',-5,.8,.3,cut=20);P(H1+3,OG+'dirt-1' if 0 else IM+'footstep_grass_002',-3,.5,-.3);bed(OG+'wind-4',H1,FRZ-6,-14,1.4,.1,.1);P(FRZ-6,IM+'impactPunch_heavy_003',-5,.7,0);P(FRZ-6,OG+'whoosh-4',-10,.6,0)
    P(R3+3,RP+'cloth2',-22,1.5,.1,cut=5);step(R3+5,-22,.1);P(LIFT+2,'rubber_stretch_01',-17,1.,.2,cut=11);P(LIFT+1,RP+'cloth3',-20,1.4,.2,cut=6);[step(LIFT+10+i*3,-21,.25) for i in range(3)];P(PUTD,IM+'impactSoft_medium_001',-20,1.5,.3);P(PUTD+8,'squeak_1',-30,1.6,.3,cut=3);[step(PUTD+6+i*3,-22,.2) for i in range(3)]
    # the shot
    P(J1+2,OG+'whoosh-2',-8,.7,-.3,cut=14);P(J1+10,'rubber_stretch_03',-10,.6,0,cut=18);bed(OG+'electric-1',J1+16,KICK-3,-19,.9,.4,.1,20);P(FL,OG+'magic-2',-9,1.6,0,cut=10);bed(OG+'wind-2',J1+10,KICK-2,-12,1.4,.5,.05);P(KICK-5,OG+'whoosh-3',-4,.9,-.2,cut=6)
    boom(KICK,2,.7);P(KICK,SF+'explosionCrunch_001',-3,.7,0);P(KICK,'pop_balloon_01',-5,.5,0);P(KICK+6,OG+'whoosh-1',-3,.8,.4,cut=16);bed(SF+'thrusterFire_000',L1-3,SPACE+2,-13,.9,.1,.2,30);bed(OG+'campfire-1',L1,SPACE,-10,.8,.1,.2,30);P(SPACE,SF+'thrusterFire_002',-24,.6,-.4,cut=26);P(SPACE+8,OG+'magic-2',-18,.8,.3,cut=16)
    P(DOWN-2,'whistle_fall_01',-9,.9,0,cut=26);bed(SF+'thrusterFire_000',DOWN,CATCH,-12,1.1,.2,.05,30);P(M1,OG+'whoosh-1',-5,.7,0,cut=16);boom(CATCH,1,.8);P(CATCH,OG+'clap-1',-3,.5,0);P(CATCH,SF+'explosionCrunch_002',-6,.8,0)
    bed(SF+'thrusterFire_003',PUSH,STOP,-15,.8,.1,.3,30);bed('scrape_01' if 0 else OG+'rockslide-1' if 0 else IM+'footstep_gravel_001' if 0 else 'ratchet_01',PUSH,STOP,-22,.5,.1,.2,12);[P(PUSH+i*3.2,IM+'footstep_snow_00%d'%(i%5),-6-i*.3,.6,.1*(-1)**i) for i in range(18)];bed(OG+'electric-1',CATCH+2,STOP,-22,1.2,.1,.4,20);P(STOP,IM+'impactPunch_heavy_004',-6,.6,0);P(STOP+1,OG+'breath-3',-14,.6,.3,cut=8)
    # tok
    x0=1262.;last=None
    for f in range(N1,STILL+1):
        q=int((N1_x(f)-1262)/17.)
        if q!=last: last=q;REP(f,-16-(f-N1)*.10,pn(N1_x(f)),1.3)
    bed(IF+'scroll_001' if 0 else OG+'clock_tick-3',STILL-8,O1,-36,.7);P(STILL+3,FS+'gasp-1',-28,1.6,.4,cut=6);P(FACES,OG+'whoosh-4',-26,1.6,-.3);P(FACES+4,IM+'impactSoft_medium_002',-20,1.4,-.3);P(FACES+9,IM+'impactSoft_medium_003',-20,1.5,.3);P(P1,RP+'cloth2',-19,1.2,-.3,cut=8);P(P1+3,RP+'cloth3',-19,1.4,.3,cut=8);P(P1+8,OG+'breath-1',-16,1.4,-.3,cut=9);P(P1+10,OG+'breath-1',-17,1.6,.3,cut=8)
    [P(f,OG+'breath-2',-20,1.7,(-.4,.4)[i%2],cut=9) for i,f in enumerate((BLOW,BLOW+2,BLOW+9,BLOW+11))]
    boom(Q1,-1,.7);bed(OG+'wind-3',Q1,R4,-5,.9,.05,.02,40,-.5);bed(OG+'wind-4',Q1,R4,-5,.8,.05,.02,40,.5);bed(OG+'thunder-1',Q1+8,R4,-13,.8,.1,.05,40);[P(Q1+8+i*7,(IM+'impactPlate_heavy_001',IM+'impactWood_heavy_002','body_fall_01')[i%3],-12,.8,.7*(-1)**i) for i in range(8)];P(Q2,SF+'explosionCrunch_003',-5,.7,0)
    [P(f,OG+'breath-2',-19-i*.8,1.8-.05*i,(-.4,.4)[i%2],cut=7) for i,f in enumerate(range(R4+1,POOF,5))];[REP(R4+3+i*5,-27,0,1.6) for i in range(6)];P(POOF,OG+'breath-3',-17,1.5,0,cut=14);P(DROP1,IM+'impactSoft_heavy_001',-13,1.3,-.3);P(DROP2,IM+'impactSoft_heavy_002',-13,1.4,.3)
    # cane, shoe, shoe
    for i in range(7): f=S1+1+i*8;f<HALT and (step(f,-16,-.2+.08*i,.8),step(f+4,-16,-.2+.08*i,.9),i!=2 and P(f+2,IM+'impactWood_light_00%d'%(i%5),-14,1.3,-.2+.08*i))
    REP(TOK,-6,0.,1.1);P(TOK,IM+'impactWood_light_002',-9,1.5,0);[REP(TOK+4+i*(3.4+i*.7),-18-i*1.5,.1,1.3) for i in range(6)];P(HALT,IM+'impactWood_light_001',-14,1.2,.3);P(NOT+4,RP+'cloth1',-24,1.,.3,cut=6);[P(f,OG+'pop-1',-30,1.7,0,cut=2) for f in(LOOKD+15,LOOKK+7)]
    # goal
    P(U1,OG+'whoosh-1',-3,.9,0,cut=8);P(U1+1,OG+'arrow-1',-8,.6,0,cut=8);boom(U1,0,.9);P(U1+2,OG+'applause-1',-8,1.,0,cut=100,fo=1.);[P(U1+4+i*8,FS+'firework-%d'%(1+i%4),-10,1.,.6*(-1)**i,cut=30) for i in range(6)];P(V1,OG+'whoosh-2',-8,.6,0,cut=16);bed(OG+'wind-1',V1,W1,-15,1.,.3,.05);boom(BURSTH,-2,.9);P(BURSTH,'cork_01',-6,.7,0);P(BURSTH,OG+'wing_flap-1',-5,.7,0,cut=12);P(BURSTH+3,'whistle_fall_02',-17,1.6,.4,cut=12);P(TEARK-1,OG+'whoosh-1',-6,.8,0,cut=14);P(GLEAM,'ding_01',-6,1.7,0,cut=24);[P(V1+6+i*7,OG+'wing_flap-2',-16,.7,.3*(-1)**i,cut=7) for i in range(8)]
    P(CAPD,RP+'cloth1',-18,1.3,.4,cut=5);P(CAPD+4,OG+'whoosh-4',-24,1.5,.4);P(CAPD+13,RP+'cloth3',-16,1.1,.3,cut=5);P(ROLL-1,IM+'impactWood_light_003',-14,1.1,.5);[P(ROLL+3+i*3,RP+'cloth%d'%(1+i),-17,1.5,.4,cut=4) for i in range(3)];P(ROLL+10,RP+'creak2',-15,1.5,.4,cut=8);P(READY,'snap_02',-21,1.1,.4,cut=3);step(READY+3,-15,.4,.9);step(READY+7,-15,.4,1.);[(step(GRIN+i*7,-18,-.2),step(GRIN+3+i*7,-18,.1)) for i in range(3)]
    for j in range(8): f=X1+2+j*6.6;f<Y1-2 and (P(f,IM+'footstep_grass_00%d'%(j%5),-5,.8,.2),P(f+3,IM+'footstep_grass_00%d'%((j+2)%5),-6,.7,-.2),j%2==0 and P(f+1,IM+'impactSoft_heavy_00%d'%(j%5),-5,.6,-.6))
    # evening
    for j in range(3): f=Y1+j*14;f<KIK and (REP(f,-13,-.4 if j%2 else -.2,1.2),step(f,-19,-.3))
    REP(KIK,-5,-.1,1.);step(KIK,-14,-.1,.8);P(KIK+3,OG+'whoosh-4',-20,1.7,.3);step(KIK+10,-16,.6);[REP(f,-10-i*2.2,.6+.03*i,1.1+.05*i) for i,f in enumerate(TOKS)]
    for j in range(13): f=ALLRUN+j*3;step(f,-17-max(0,j-8)*1.5,min(.8,-.4+.1*j),1.6);step(f+1.4,-16-max(0,j-8)*1.5,min(.8,-.2+.1*j),1.);j<8 and step(f+.7,-18,.8,1.7)
    P(SPLASH,OG+'splash-4',-17,1.2,.8,cut=14);[P(SITC+4+i*6,'squeak_1',-34,1.8,.2,cut=2) for i in range(2)];P(DARK+4,OG+'seagull-2',-22,1.,.5,cut=20)
    c=[0,EYE,C1,C2,D,R1,F1,F2,R2,H1,FRZ-6,R3,J1,KICK,L1,SPACE,DOWN,CATCH,STOP,N1,STILL,P1,Q1,Q2,R4,S1,TOK,U1,V1,BURSTH,W1,GRIN,X1,Y1,KIK,ALLRUN,CATW,DARK,END];lv=[-28,-20,-17.5,-17,-16.5,-28,-17,-17,-28,-17,-19,-27,-18.5,-15,-16,-21,-17,-15.5,-17,-25,-30,-27,-16,-15.5,-28,-24.5,-25,-14.5,-17,-15,-24,-22,-15,-22,-24,-21,-24,-27]
    nm='street eye final eyes run tip three needle lid tiger freeze cat windup kick fly space down push hold can still belly storm storm2 puff walk tok goal who hero well ready all evening kick2 run2 cat2 dark'.split()
    k.fx*=1.42
    for a,b in real: k.fx[int(a/24*k.SR):int(b/24*k.SR)]*=1.7
    k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
