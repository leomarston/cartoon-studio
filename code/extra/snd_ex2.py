"""snd_ex2.py: Extra Time 2, Quiet, Please. The biggest match there ever was, played with the fingertips. python3 snd_ex2.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/extra']
from snd_kit import *
import snd_ex1 as S1M
from ex2 import *
CC=C;DD=D;N=END;FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/'
NN='C C# D D# E F F# G G# A A# B'.split()
MOL,CM=S1M.MOL,S1M.CM
def up(p,k):
    if p=='r': return p
    m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
def music():
    b=Band('ex2',N);n,seq,ch=b.n,b.seq,b.ch
    def tip(a,e,s=4.6,j0=0,v=58,lead=('pz',),k=0,bass=True,tick=True,str_=True):
        """the war march, on tiptoe"""
        j=0
        while a+j*s<e-.5:
            t=a+j*s;q=(j+j0)%32;p=MOL[q];c=CM[q//8];p!='r' and [n(i,t,s*1.4,up(p,k+(12 if i in('cel','kal') else 0)),v-(8 if m_ else 0)) for m_,i in enumerate(lead)]
            bass and q%4==0 and n('pzb',t,s*2,up(c[0],k),v-2);str_ and q%8==0 and ch('sl',t,s*7.8,' '.join(up(x,k) for x in c[2].split()),36);tick and n('clv',t,1.4,0,34 if q%2 else 44);j+=1
    beat=lambda f,v=70:(n('bd',f,4,0,v),n('bd',f+4,4,0,v-16))
    # after lunch
    seq('kal',4,8.,'E5 r C5 A4',36,8.);seq('pz',ROLL,3.,'A3 C4 E4',44,2.6);n('jc',CLAP,10,0,60);n('bn',SNRT+1,6,'E2',60);[n('pz',SNRT+3+i*2,2,p,46) for i,p in enumerate(('F#5','F#5'))];n('tri',SHH,10,0,46);ch('tr',EYE,CC-EYE,'A3 E4 A4',44);seq('hp',EYE+2,1.,'A3 C4 E4 A4 C5 E5 A5',50,5.)
    # what everybody is so quiet about
    ch('sl',CC,LUP-CC,'A2 E3 A3',50);beat(CC+2,74);[n('cb',LUP+i*36,30,p,56) for i,p in enumerate(('A1','F1','G1')) if LUP+i*36<E1-4];ch('ch',LUP+4,E1-LUP-6,'A3 C4 E4',46);seq('hn' if 0 else 'cl',LUP+8,9.,'A3 C4 E4 D4 C4 B3 A3',46,8.);n('gong',D,60,0,46);[n('cel',OUT0+i*3.4,8,p,48-i*2) for i,p in enumerate(('E7','C7','A6','E6','C6','A5','E5','C5'))]
    tip(E1,R1,5.2,0,60,('pz','cel'));beat(FT+1,60);n('tri',FT+12,14,0,56)
    # creak
    tip(R1,CRK-1,6.,8,46,('pz',),str_=False);n('cb',FRZ,F1-FRZ-2,'A1',36);[n('clv',STOPS+4+i*10,2,0,44) for i in range(2)]
    ch('tr',F1,LIDT-F1,'E4 F4 B4',56);[n('xy',CR1+i*1.4,1.4,p,54) for i,p in enumerate('E5 F5 D#5 G5 D5 G#5 C#5 A5'.split())];ch('ch',LIDT,LIDC-LIDT+6,'F3 B3 E4 A#4',62);beat(LIDT+2,80);n('gong',LIDT,40,0,52);n('fl',LIDC+6,8,'A4',40);tip(GOON,G1,5.,0,46,('pz',),str_=False)
    # tick. tock.
    for f in(BL1-9,BL1,BL2-9,BL2,BL3-9,BL3): n('wb',f,3,0,74);n('tim',f,8,'A2',58);n('cb',f,8,'A1',64)
    seq('st',G1,2.2,'A4 C5 E5 A5 E5 C5 A4 C5 E5 A5 E5 C5 A4 D5 F5 A5 F5 D5 A4 D5 F5 A5 F5 D5 G#4 B4 E5 G#5 E5 B4',46,2.);ch('tr',BL2-4,14,'G#4 B4 F5',54);n('tri',HAIRC,12,0,62);tip(R3,H1,5.,0,46,('pz','kal'),str_=False)
    # gently
    ch('tr',H1,KICK-H1,'A3 E4 A4',50);[n('vn',H1+i*3,3,up('A4',i),46+i*2) for i in range(7)];n('cel',KICK,16,'A6',66);n('cel',KICK+1,16,'E7',58);ch('ch',KICK,L1-KICK+16,'A4 C5 E5 A5',50);seq('hp',L1,1.2,'A3 C4 E4 A4 C5 E5 A5 C6 E6 A6',58,4.);n('tri',MITT,12,0,60);n('pz',MITT,4,'G#5',72)
    seq('xy',M1,1.6,'E6 D6 C6 B5 A5',48,1.4);n('pz',HITV,4,'F5',66);[n('xy',HITV+3+i*3,2,('B5','C6')[i%2],50) for i in range(7)];ch('tr',HITV+6,N1-HITV-6,'B4 C5 F5',52)
    ch('ch',N1,DIVE-N1,'B3 F4 A4 D5',64);n('gong',N1,60,0,56);beat(N1+2,84);beat(N1+10,86);seq('vn',DIVE,5.,'E5 F5 G#5 A5 B5 C6 D6',62,5.);ch('sl',DIVE,O1-DIVE,'E3 B3 G#4',58);seq('hp',CATCH,1.3,'E5 B4 G#4 E4 B3',52,4.)
    n('pz',O1,5,'A3',54);n('kal',FLOW,8,'E5',50);n('kal',FLOW+4,8,'B5',48);seq('cel',P1,5.,'E6 D#6 D6 C#6 C6 B5 A#5 A5',50,5.);n('pz',PLIP,4,'E6',72)
    # it stops
    n('clv',SIL+4,2,0,46);n('clv',SIL+14,2,0,46);n('cb',SLIDE+8,OEYE-SLIDE-8,'A1',42);ch('tr',OEYE,S1-OEYE,'A2 A#2',60);n('gong',S1+2,80,0,78);ch('bs',S1+2,14,'A1 D#2 A2',76);ch('tr',S1+4,ROAR-S1,'A2 D#3 G#3 D4',70);n('tim',UPR,ROAR-UPR,'A1',70);n('cb',ROAR,T1-ROAR,'A1',60)     # and when he opens his mouth nobody hears a thing
    n('bn',LOOKS,8,'A2',52);n('pz',LOOKF+2,4,'E4',48);ch('tr',U1,BURST-U1,'E4 G#4 D5',66);[n('sn',U1+i*1.6,1.5,0,34+i*4) for i in range(10)];ch('ch',BURST,V1-BURST,'A3 E4 A4 C#5',74);[n(i,BURST+1+f,d,p,v) for i,f,d,p,v in(('hn',0,8,'A3',74),('hn',8,8,'E4',76),('hn',16,18,'A4',78))];ch('sl',BURST,V1-BURST,'A2 E3 C#4',62);n('gong',BURST,60,0,66)
    # he hasn't forgotten
    seq('pz',V1,3.6,'A3 r E4 r A3 r',56,3.);[n('cel',f,10,p,62) for f,p in((FLIP,'A5'),(JUG1,'C6'),(JUG1+6,'D6'),(JUG2,'E6'),(JUG2+6,'G6'),(HEEL,'A6'))];n('tri',SHOT,14,0,62);seq('hp',SHOT,1.2,'A4 C5 E5 A5 C6 E6 A6 C7',62,4.)
    seq('st',W1,1.3,'A4 B4 C#5 D5 E5 F#5 G#5 A5 B5 C#6 D6 E6',60,1.2);ch('ch',NET,X1-NET,'A3 E4 A4 C#5 E5',72)
    # the loudest silence there has ever been
    for i,p in enumerate('A6 C#7 E7 A7 E7 C#7 A6 E7'.split()): n('cel',LITE+i*4,14,p,52);n('mus' if 0 else 'kal',LITE+2+i*4,10,up(p,-12),44)
    n('tri',FING,14,0,54);seq('kal',SITD,6.,'E5 C5 A4',42,6.);n('pz',PAPB+2,4,'A3',44)
    for i in range(int((DOORC-Y1)/2.4)): n('pz',Y1+i*2.4,2,('A4','C5','E5','C5')[i%4],44+i%2*6)
    # outside
    n('jc',YELL,30,0,40);S_t=2.9
    j=0
    while YELL+j*S_t<GRIN-1:
        t=YELL+j*S_t;q=j%32;p=MOL[q];c=CM[q//8];p!='r' and [n(i,t,S_t*1.2,up(p,-(12 if i=='hn' else 0)),70) for i in('tp','hn')];n('tu',t,S_t*.8,c[1] if q%8==6 else c[0],64);q%4==0 and n('bd',t,3,0,80);q%4==2 and n('sn',t,2,0,60);j+=1
    seq('oca',GRIN+3,4.,'A4 C5 E5',52,5.);n('pz',AA+2,4,'A3',44);[n('xy',TOE1+i*1.6,1.4,p,44) for i,p in enumerate(('E5','D5','C5','B4','A4'))];[n('xy',TOE2+i*1.6,1.4,p,44) for i,p in enumerate(('E5','D5','C5','B4','A4','E5','C5'))];seq('cl',CATL,5.,'E4 C4 A3',44,6.);n('kal',IRIS+2,10,'A5',46);n('pz',DARK-4,4,'A3',50)
    b.save()
def mix():
    k=Kit('ex2',N);P=k.P
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L_=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L_,fi=(fi if f==a else .3),fo=(fo if f+L_>=b else .5));f+=seg
    rooms=((0,CC),(R1,F1),(R2,G1),(R3,H1),(M1,N1),(O1,S1),(T1,U1),(V1,W1),(X1,END-4))
    for a,b in rooms: bed(OG+'rain-1',a,b,-31,.9,.05,.05);[P(f,OG+'clock_tick-2',-23,.8+.1*((f//12)%2),-.4,cut=4) for f in range((a//12+1)*12,b,12)]
    sno=lambda f,g=-17:(P(f,OG+'breath-1',g,.55,.1,cut=17),P(f+18,OG+'breath-2',g-2,.6,.1,cut=15))
    for f in range(0,END,36):
        if any(a<=f<b-8 for a,b in rooms) and not(SNRT-8<=f<SNRT+14) and not(STOPS-8<=f<F1) and not(PLIP-10<=f<PAPB+4) : sno(f)
    # after lunch
    [P(ROLL-10+i*4,RP+'cloth2',-20,1.4,-.4,cut=4) for i in range(5)];P(ROLL+18,IM+'impactSoft_medium_001',-22,1.6,-.3,cut=4);P(CLAP,OG+'clap-1',-7,1.2,.4);P(CLAP,OG+'slap-1',-9,1.,.4);P(SNRT,OG+'breath-1',-5,.8,0,cut=9);P(SNRT+2,OG+'paper-1',-11,1.1,0);P(SNRT+9,OG+'breath-2',-12,.6,0,cut=12);P(SHH,OG+'breath-2',-15,2.2,-.2,cut=6);P(SHH+4,OG+'breath-2',-17,2.4,.4,cut=6)
    # the dragon
    for f in range(CC+4,R1,34): P(f,OG+'wind-1',-14,.5,.3,cut=20,fi=.4,fo=.4);P(f+2,OG+'breath-1',-13,.33,.3,cut=30);f<E1 and P(f+4,'rumble_01',-22,.6,.3,cut=22)
    [P(OUT0+i*3,IF+'click_002',-22,.8+.05*i,-.6+.15*i) for i in range(9)];[P(E1+4+i*16,IM+'footstep_grass_00%d'%(i%5),-21,1.4,0,cut=5) for i in range(3)];P(FT+11,IM+'footstep_grass_001',-14,.7,0,cut=8);P(FT+3,OG+'whoosh-4',-26,.5,0,cut=12)
    [P(R1+3+i*7.4,IM+'footstep_carpet_00%d'%(i%5),-24,1.7,-.2,cut=3) for i in range(3)];P(CRK,RP+'creak1',-2,.8,-.1,cut=10);P(CRK,'creak_1',-6,.9,-.1,cut=10)
    P(CR1,IM+'impactMining_001',-6,.7,-.2);[P(CR1+i*1.6,'crunch_0%d'%(1+i%6),-10,.8+.06*i,-.3+.1*i,cut=5) for i in range(8)];P(LIDT,OG+'squish-1',-11,.4,0,cut=16);P(LIDT+1,'rumble_2',-9,.6,0,cut=18);P(LIDC,OG+'squish-1',-15,.5,0,cut=10)
    for f in(BL1-9,BL1,BL2-9,BL2,BL3-9,BL3): P(f-5,OG+'whoosh-2',-10,.45,0,cut=16);P(f,OG+'clock_tick-2',-7,.4,0,cut=8);P(f,IM+'impactMetal_heavy_001',-16,.6,0,cut=12)
    P(HAIRC,OG+'scissors-1',-12,1.2,0,cut=5);P(BL2-2,OG+'whoosh-3',-11,.7)
    P(H1+4,OG+'breath-1',-14,.9,0,cut=12);P(KICK,IM+'impactSoft_medium_001',-17,1.2,0,cut=4);P(KICK,SF+'lowFrequency_explosion_000',-20,.7,0,cut=20);P(KICK+1,OG+'wind-2',-15,1.8,.1,cut=20);bed(OG+'campfire-1',KICK+2,MITT+2,-20,1.3,.1,.2,30);P(MITT,IM+'impactSoft_heavy_001',-12,1.1,.2,cut=6);P(MITT+1,OG+'whoosh-3',-15,1.1)
    P(HITV,IM+'impactGlass_light_001',-9,.9,.1,cut=8);[P(HITV+4+i*3.4,IM+'impactGlass_light_00%d'%(2+i%2),-15+i*.6,.8,.1,cut=4) for i in range(6)];[P(M1+i*4,FS+'gasp-1',-20,1.3+.2*i,.2-.4*i,cut=5) for i in range(2)]
    P(N1,OG+'whoosh-4',-13,.4,0,cut=20);P(N1+6,'creak_1',-9,.5,0,cut=20);P(DIVE,OG+'whoosh-2',-13,.6,-.3);P(DIVE+4,OG+'whoosh-1',-13,.5,.3);P(CATCH,IM+'impactSoft_heavy_002',-14,1.,0,cut=6);P(CATCH+1,IM+'impactGlass_light_000',-19,1.4,0,cut=4);P(CATCH+4,RP+'cloth2',-16,.8,0,cut=8)
    P(FLOW,'pop_2',-14,1.8,.1,cut=3);P(PLIP,'pop_2',-7,2.2,0,cut=3);P(PLIP,OG+'splash-5',-16,2.2,0,cut=4);P(SIL-3,OG+'breath-1',-9,1.2,0,cut=5);P(SLIDE,OG+'paper-3',-12,.9,0);P(SLIDE+10,OG+'paper-1',-13,.8,0);P(OEYE+4,OG+'squish-1',-16,1.3,0,cut=4)
    P(S1+3,OG+'squish-1',-8,.35,0,cut=16);P(S1+3,'rumble_01',-6,.5,0,cut=30);bed('rumble_2',UPR,ROAR+3,-8,.6,.1,.05,40);P(UPR,OG+'whoosh-4',-9,.4,.2);P(ROAR+2,OG+'wind-2',-30,.4,0,cut=20)
    P(LOOKK,FS+'gasp-2',-22,1.4,.2,cut=5);P(LOOKK+8,'gulp_1',-12,1.4,.2);P(LOOKS+3,OG+'breath-1',-14,.6,0,cut=10);[P(U1+i*3.4,'crunch_0%d'%(1+i),-8,.6+.05*i,0,cut=8) for i in range(5)];P(BURST,IM+'impactGlass_heavy_001',-8,.6);P(BURST,OG+'ground_slam-2',-9,.8);bed(OG+'wind-2',BURST,V1,-17,1.2,.1,.1);P(TEARK,OG+'ding-2',-15,1.8,0,cut=10)
    P(V1,RP+'creak2',-18,1.1,0,cut=8);so=lambda f,g=-13:(P(f,IM+'footstep_carpet_00%d'%(f%5),g,1.4,.05,cut=4),P(f,RP+'cloth2',g-3,1.8,.05,cut=3));[so(f) for f in(FLIP,JUG1,JUG2,HEEL)];so(SHOT,-8);P(SHOT+1,OG+'whoosh-3',-15,1.2,.2)
    P(W1,OG+'whoosh-4',-14,.5);P(W1+2,'rumble_2',-14,.7,0,cut=16);P(NET,RP+'cloth2',-10,.5,0,cut=10);P(NET,IM+'impactSoft_heavy_001',-13,1.,.1,cut=6)
    # fireworks, with the sound off
    [P(LITE+f,'pop_1',-30,1.6,x,cut=2) for f,x in((0,-.5),(4,.5),(8,0),(12,-.7),(15,.7),(19,-.2),(22,.3))]
    P(FING,OG+'breath-2',-13,2.1,.05,cut=7);P(SITD+8,RP+'creak3',-18,.9,0,cut=9);P(PAPB+2,OG+'paper-2',-13,1.,0);[P(Y1+i*3.4,IM+'footstep_carpet_00%d'%(i%5),-23,1.7,.2+.06*i,cut=3) for i in range(9)];P(DOORO,RP+'doorOpen_1',-21,1.2,.7);P(DOORO+4,OG+'rain-2',-20,1.,.7,cut=20);P(DOORC,RP+'doorClose_1',-19,1.1,.7)
    [P(YELL+i*7,OG+'applause-1' if i%3==2 else OG+'crowd-1',-20,1.1+.1*i,-.4,cut=16) for i in range(5)];[P(YELL+i*5,OG+'splash-%d'%(1+i%4),-20,1.1,-.4,cut=6) for i in range(7)]
    P(GRIN+5,RP+'cloth2',-25,1.4,0,cut=4);[P(f+i*2,'squeak_%d'%(1+i%4),-29,1.8,0,cut=2) for f,m_ in((TOE1,4),(TOE2,6)) for i in range(m_)];[P(CATL-6+i*4,IM+'footstep_carpet_00%d'%i,-26,2.,-.1,cut=3) for i in range(3)];bed(FS+'cat_purr-1' if 0 else OG+'cat-1',CATL+8,CATL+9,-40,.6);[P(CATL+8+i*5,OG+'breath-1',-26,.9,0,cut=5) for i in range(5)]
    c=[0,CLAP,SHH,EYE,CC,LUP,OUT0,E1,R1,CRK,F1,LIDT,R2,G1,R3,H1,KICK,M1,N1,O1,P1,SIL,S1,ROAR,T1,U1,BURST,V1,W1,LITE,X1,Y1,YELL,GRIN,AA,END]
    lv=[-33,-28,-34,-26,-25,-24,-27,-26,-34,-40,-23,-23,-32,-21,-31,-24,-24,-26,-21,-31,-29,-38,-20,-34,-34,-24,-19,-27,-21,-29,-33,-31,-32,-30,-31]
    assert len(lv)==len(c)-1,(len(lv),len(c));k.fx*=1.9;k.out([('p%02d'%i,c[i+1]-c[i],lv[i]) for i in range(len(lv))],1.)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
