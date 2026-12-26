"""snd_st1.py: Stickup 1, The 8.10. A clarinet from the harbour, a surf guitar, a brass band that's late. python3 snd_st1.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/stick']
from snd_kit import *
import st1 as T1
from st1 import *
Z0=dict((k,getattr(T1,k)) for k in dir(T1) if k.isupper() or k.endswith('_'));CS,DS,ES,GS,JS,KS_,LS,MS,NS,OS,PS_,QS,RS,SS,TS,US,VS,XS,YS,ZS=(getattr(T1,k) for k in('C','D','E','G','J','K','L','M','N','O','P','Q','R','S','T','U','V','X','Y','Z'))
OG='opengameart/';IM='impact-sounds/';RP='rpg-audio/';N=END;FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/'
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k):
    if p=='r': return p
    m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
TH=['E5 F5 G#5 A5 B5 r A5 G#5','A5 G#5 F5 E5 F5 r r r','E5 F5 G#5 A5 B5 r C6 B5','A5 B5 A5 G#5 E5 r r r','B5 C6 D6 E6 F6 r E6 D6','C6 D6 C6 B5 A5 r r r','B5 A5 G#5 A5 B5 A5 G#5 F5','E5 r E5 r E5 r r r'];HR=['E','F','E','E','Am','Dm','F','E']
CH=dict(E=('E2','B2','G#3 B3 E4'),F=('F2','C3','A3 C4 F4'),Am=('A2','E2','A3 C4 E4'),Dm=('D2','A2','A3 D4 F4'))
def music():
    b=Band('st1',N);n,seq,ch=b.n,b.seq,b.ch
    def ska(a,e,s=4.2,k=0,v=92,lead=('cl',),bar=0,drums=1,guit=1,oct=0,run=None,bass='eb' if 0 else 'ub'):
        i=0
        while a+i*8*s<e-1:
            f=a+i*8*s;B_=(i+bar)%8;r5,r2,c=CH[HR[B_]]
            for j,p in enumerate(TH[B_].split()):
                t=f+j*s
                if p!='r' and t<e-1: [n(l,t,s*(.95 if l not in('eg',) else .8),up(p,k+oct-(12 if l in('tb','eg') else 0)),v-(12 if q else 0)) for q,l in enumerate(lead)]
            for j in range(8):
                t=f+j*s
                if t>=e-1: break
                j%2==0 and n(bass,t,s*1.7,up((r5,r5,r2,r5)[j//2],k),92);j%2==1 and guit and ch('gt2',t,s*.45,' '.join(up(x,k) for x in c.split()),66);j%2==1 and guit>1 and ch('hn',t,s*.45,' '.join(up(x,k) for x in c.split()),58)
                if drums: j in(0,4,5) and n('bd',t,3,0,92 if j!=5 else 70);j in(2,6) and n('sn',t,3,0,84);n('jc',t,1.5,0,34 if j%2 else 46)
                if run: [n(run,t+h*s/3.,s/3.,up(('E6','F6','E6','D#6','E6','F6','G#6','F6','E6','D6','C6','B5')[(j*3+h)%12],k),54) for h in range(3)]
            i+=1
    def hit(f,k=0,v=100,g=1): ch('tp',f,5,' '.join(up(x,k) for x in 'E4 G#4 B4'.split()),v-8);ch('tb',f,5,' '.join(up(x,k) for x in 'E3 B3'.split()),v-6);n('tu',f,6,up('E1',k),v-6);n('bd',f,8,0,v+8);g and n('jc',f,24,0,v-30)
    # ten to, or so
    seq('acc',0,6.4,'E4 F4 G#4 A4 B4 r A4',56,7.);ch('acc',0,40,'E3 B3',42);n('tu',HORN,20,'E1',88);n('tb',HORN,20,'B1',72);n('hn',HORN,20,'E2',60);seq('pz',BST,5.2,'E3 r B2 r E3 r B2 r',56,3.);seq('cl',BST+2,5.2,'r G#4 r A4',50,3.);n('pz',GRAB+4,4,'F4',60);n('pz',BITE,4,'G#4',66);n('xy',BITE+2,4,'D#5',62);ch('tr',CATL-4,8,'F4 B4',54);seq('mar',CATL+6,2.,'E5 D#5 E5',58,2.)
    # she's late
    ska(CS,ARR,2.5,v=78,lead=('cl','xy'),drums=0);[n('sn',CS+i*2.5,1.4,0,44) for i in range(8)];n('tu',LIFT,16,'E1',84);n('tb',LIFT,16,'B1',70);seq('pz',LIFT+2,2.4,'B4 A4 G#4 F4',58,2.6);seq('cl',OFFG,4.,'E5 D5 C5 B4 A4 G#4',62,5.);ch('sl',SAD-6,DS-SAD+6,'A2 E3 C4',50)
    ch('acc',DS,ES-DS,'A3 C4 E4',44);seq('mar' if 0 else 'hp',DS+1,3.4,'A4 C5 E5 A5 G#5 E5 C5 B4',52,5.);n('kal',WAVE,8,'E6',50);n('kal',WAVE+7,8,'E6',50)
    n('cl',ES,8,'C5',50);[n('eg',NAR+i*1.6,3,p,80) for i,p in enumerate(('E3','G#3','B3'))];ch('eg',NAR+5,8,'E3 B3 E4',82);n('clv',NAR+5,2,0,60)
    # which one
    n('cb',F_,GS-F_,'E2',50);[n('shk',F_+i*2.6,1.4,0,40+i%2*14) for i in range(16)];[(n('cel',f,8,p,72),n('eg',f,4,up(p,-24),70)) for f,p in((SL1,'E5'),(SL2,'G#5'),(SL3,'B5'))];n('kal',PICK,4,'E6',60);seq('hp',PEELS,1.,'E5 G#5 B5 E6 G#6',70,4.);n('tri',PEELS,12,0,60)
    seq('pz',GS,4.2,'E3 r F3 r G#3 r F3 r E3 r',54,3.);n('cl',AIM,8,'B4',46);ch('tr',TICK,SNZ-TICK,'D#5 F5',56);seq('vn',TICK,1.7,'E5 F5 F#5 G5 G#5 A5 A#5 B5',50,1.9);hit(SNZ,1,96);n('slp' if 0 else 'clp',SNZ,3,0,80)
    seq('oca',I_,2.1,'E6 D#6 D6 F6 E6 D6 C6 E6 D6 C6 B5 D6 C6 B5 A5',58,2.4);ch('ch',I_,SLAPF-I_,'E4 G#4 B4',36);hit(SLAPF,0,86,0)
    # it takes effect
    ch('tr',WAVEG,EYE1-WAVEG,'E3 F3 B3',66);seq('sg' if 0 else 'eg',WAVEG,1.6,'E2 F2 G#2 A2 B2 C3 D3 E3 F3 G#3',74,1.8);n('gong',WAVEG,50,0,60);[n('mar',f,6,p,84) for f,p in((EYE1,'E4'),(EYE1+1,'B4'),(EYE2,'F4'),(EYE2+1,'C5'))];[n('tim',LEGS+i*2.6,4,('E2','F2')[i%2],70+i*6) for i in range(7)];seq('tb',LEGS,2.6,'E2 F2 G#2 A2 B2 C3 D3',84,2.8);ch('tb',CROAK,14,'E2 F2 B2',110);n('tu',CROAK,14,'E1',112);ch('tp',CROAK,14,'E4 F4 B4',92);n('bd',CROAK,10,0,112);n('gong',CROAK,50,0,76)
    seq('pz',KS_+2,3.4,'E3 F3 E3 F3',52,2.4);[n('xy',FLIES+i*1.1,1.,('B5','C6','A#5')[i%3],36) for i in range(22)];seq('tu',TURN,4.4,'E2 F2 E2',76,3.6);n('clv',SITF,2,0,56);seq('hp',TNG,.7,'E4 G#4 B4 E5 G#5 B5',74,2.);hit(TNG+2,0,92,0);seq('xy',TNG+4,1.,'B5 A5 G#5 F5 E5 D5',66,1.2);n('tu',GULP,6,'E1',98);n('bn',GULP+3,6,'E2',72);seq('mar',GULP+4,1.6,'E5 G#5 B5',60,2.);n('tim',CROU,10,'E2',80);ch('tr',CROU,10,'E3 G#3 D4',66);seq('hp',LEAP,.8,'E3 G#3 B3 D4 E4 G#4 B4 D5 E5 G#5 B5 D6 E6',84,3.);hit(LEAP,0,104)
    n('cb',KS_ and T1.K2,8,'E2',46);n('cl',OOPS,6,'G#4',62);n('cl',OOPS+7,8,'F4',58);n('bn',OOPS+12,4,'E2',56);[n('sn',GO+i*1.5,1.4,0,50+i*4) for i in range(8)];n('tp',GO+4,3,'B4',76);n('tp',GO+8,3,'D5',80)
    # over the roofs
    ska(LS,MS,4.2,0,96,('cl','tp'),0,1,2);[hit(f,0,104) for f in(LA1,LA2,LA3)]
    # on board
    for i in range(4): f=MS+i*7;n('ub',f,5,('E2','B2','A2','B2')[i],78);ch('acc',f+2.3,2.2,'G#3 B3 E4' if i!=2 else 'A3 C4 E4',58);ch('acc',f+4.6,2.2,'G#3 B3 E4' if i!=2 else 'A3 C4 E4',58)
    seq('cl',MS,2.33,'E5 G#5 B5 A5 G#5 F5 E5 F5 G#5 B5 A5 G#5',70,2.4);seq('acc',NS+2,6.,'E4 G#4 F4 E4',50,7.);n('cb',NS,28,'E2',48);n('kal',N1+2,8,'B5',44);n('tri',N2+4,8,0,48)
    # wheels, then feet
    ska(OS,UPW,4.2,0,94,('eg','cl'),0,1,1,0);hit(SLAPG,0,96);n('tri',SLAPG,10,0,60);ska(UPW,QS,4.2,2,98,('cl','eg','tp'),4,1,2);[n('xy',f,2,'E6',60) for f in(PS_+4,PS_+20)]
    ch('tr',QS,THR1-QS,'E4 G#4 B4',56);n('tim',QS,8,'E2',72);hit(THR1,0,88,0);seq('oca',THR1+2,1.7,'B5 C6 D6 C6 B5 A5',56,2.);seq('hp',HOPA,.8,'E3 G#3 B3 D4 E4 G#4 B4 D5 E5',74,2.);n('cl',HOPA+6,8,'G#4',56);seq('xy',TRS,1.2,'B5 A5 G#5 F5 E5 D5 C5',50,1.4)
    # half as fast, and a bit
    hit(SN0,-2,90,0);seq('tu',SN0+4,7.,'E2 F2 G#2 A2',84,6.6);seq('bn',SN0+4,7.,'E3 F3 G#3 A3',64,6.8);[n('clv',SN0+10+i*3.4,1.6,0,54) for i in range(6)]
    # a pigeon was passing
    ska(SS,THR2-2,4.2,0,82,('cl',),2,1,1);hit(THR2,0,84,0);seq('oca',THR2+2,1.6,'E6 D6 E6 D6',52,1.8);hit(HITP,1,96);ch('tb',HITP+3,6,'E2 A#2',88);seq('fl',DROPP,1.15,'E6 D#6 D6 C#6 C6 B5 A#5 A5 G#5 G5 F#5 F5 E5',66,1.4);hit(PLK,0,112);seq('hp',CATA,.62,'E3 G#3 B3 E4 G#4 B4 E5 G#5 B5 E6 G#6 B6',86,2.);n('gong',PLK,40,0,64)
    # where nobody meets
    ch('ch',TS,ZIP-TS,'A3 E4 A4 C5',52);ch('sl',TS+4,ZIP-TS-4,'A2 E3 C4',52);seq('hp',TS+6,2.4,'A4 C5 E5 A5 C6 E6 C6 A5 E5 C5',50,5.);n('clv',APX,2,0,44);n('clv',APX+6,2,0,44);n('mar',ZIP,4,'E5',86);n('clp',ZIP+1,3,0,84);n('bn',ZIP+7,5,'E2',70);[n('eg',IDEAF+i*1.5,3,p,82) for i,p in enumerate(('E3','G#3','B3'))];n('tri',IDEAF+4,10,0,60)
    ch('tr',US,STKF-US,'E4 G#4 D5',62);hit(STKF,3,108);seq('hp',STKF,.8,'G3 B3 D4 G4 B4 D5 G5 B5 D6 G6',74,3.);[n('vn',BZZ+i*1.0,1.1,('G5','G#5','A5','G#5')[i%4],60) for i in range(14)];n('tu',VS,6,'E1',90);ch('tb',WIDE,10,'E2 B2 F3',92);n('tim',WIDE,8,'E2',90)
    # everybody after her
    ska(W1,WRAP,4.05,3,104,('cl','tp','tb'),0,1,2,0,'vn');[hit(f+1,3,100,0) for f in(TG1,TG2,TG3)];ch('tr',WRAP,SPR-WRAP,'E3 A#3 D4 G4',78);seq('vn',WRAP,1.4,'G4 G#4 A4 A#4 B4 C5 C#5 D5 D#5 E5',72,1.6);hit(SPR,3,108);n('eg',SPR,14,'G2',90);ska(W3,EAT-1,4.05,3,106,('cl','tp','tb'),4,1,2,0,'vn');n('clp',EAT,3,0,96);hit(EAT,3,96,0);n('tu',CLO,5,'E1',96);n('bn',CLO+4,8,'E2',68)
    n('cl',YS+1,8,'E5',44);n('cb',SHD,ZS-SHD,'E1',58);ch('tr',SHD,ZS-SHD,'E2 F2',56);[n('pz',HANDO+i*3,3,p,60) for i,p in enumerate(('E3','F3','G#3','A3','B3'))];ch('tr',RIP-7,7,'D#5 F5',62);seq('vn',RIP-1,.7,'E5 G#5 B5 D6 F6 G#6',66,1.);hit(RIP,0,94)
    hit(AA,0,70,0);n('clv',HANG+4,2,0,44);n('clv',HANG+9,2,0,44);seq('fl',FALL,.75,'B6 A6 G#6 F6 E6 D6 C6 B5 A5 G#5 F5',70,1.);hit(SPL,0,114);n('gong',SPL,60,0,76);seq('hp',SPL+4,1.4,'E6 D6 B5 G#5 F5 E5 D5 B4',56,4.)
    seq('acc',ROPE,3.4,'E4 G#4 B4 E5',58,3.8);n('caj',RAMP,4,0,80)
    # there you are
    ch('sl',BB,KISS-BB,'A2 E3 C4',48);seq('cl',BB+2,5.4,'A4 B4 C5 E5 D5 C5 B4 C5',66,5.6);ch('acc',BB+2,20,'A3 C4 E4',40);ch('acc',POTL,16,'G#3 B3 E4',40);ch('sl',KISS,CC-KISS,'A2 E3 C#4 A4',58);seq('hp',KISS,1.,'A4 C#5 E5 A5 C#6 E6 A6',66,5.);n('tri',KISS,14,0,60);[n('kal',KISS+3+i*3,8,p,54) for i,p in enumerate(('E6','A6'))]
    seq('acc',CC+2,5.,'E4 G#4 F4 E4',50,6.);n('cb',CC,DD-CC,'E2',44);n('tri',SIPC+13,10,0,44)
    [(n('cel',f,8,p,74),n('eg',f,4,up(p,-24),68)) for f,p in((ST1_,'B5'),(ST2_,'G#5'),(ST3_,'E5'))];n('pz',HOLE,4,'F4',60);n('pz',HOLE+4,4,'F4',54);n('cl',LOOKC,10,'G#4',60);n('bn',LOOKC+6,6,'E2',56)
    seq('tu',EE,8.,'E2 F2 G#2 A2 G#2 F2',72,7.4);seq('acc',EE,8.,'E4 F4 G#4 A4',46,7.8);seq('fl',PIGL-14,1.1,'E6 D#6 D6 C#6 C6 B5 A#5 A5 G#5 G5 F#5 F5',54,1.4);n('tu',PIGL,10,'E1',104);n('tim',PIGL,10,'E2',92);n('bn',PIGL+8,8,'E2',56)
    seq('kal',FF,4.6,'E5 r G#5 r B5 r',50,6.);ch('sl',FF,RIB-FF-4,'E3 B3 G#4',40);n('clv',SCR+6,2,0,40);n('kal',SCR+6,8,'E6',44);[n('eg',RIB+3+i*1.4,2.6,p,72) for i,p in enumerate(('E3','G#3','B3'))];seq('hp',BOING,.7,'E4 G#4 B4 E5 G#5 B5 E6',70,2.);hit(DARK-2,0,90)
    b.save()
def mix():
    k=Kit('st1',N);P=k.P
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L_=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L_,fi=(fi if f==a else .3),fo=(fo if f+L_>=b else .5));f+=seg
    sea=lambda a,b,g=-27:(bed(OG+'ocean_wave-1',a,b,g,.9),[P(f,OG+'bird-%d'%(1+(f//29)%3),g+6,.55+.06*(f%3),.5-.3*((f//29)%4),cut=12) for f in range(a+7,b-8,29)])
    sea(0,F_);sea(GS,I_,-30);sea(I_,LS,-28);sea(XS,ZS,-29);sea(AA,CC,-27);sea(DD,EE,-28);bed(OG+'ocean_wave-2',FF,DARK,-27,.7);bed(OG+'crickets-1',FF,DARK,-31,1.)
    st=lambda f,g=-16,r=1.2,p=0.,m='concrete':P(f,IM+'footstep_%s_00%d'%(m,int(f*3)%5),g,r,p,cut=4)
    P(HORN,FS+'trumpet-1' if 0 else OG+'steam_whistle-1',-13,.5,.2,cut=24);P(HORN,OG+'car_horn-1',-17,.33,.2,cut=22);bed('engine_1',0,CS+30,-29,.6)
    P(BST+1,OG+'eat-1',-13,1.2,0,cut=6);P(GRAB+3,RP+'cloth2',-13,1.4,.1,cut=5);P(GRAB+5,OG+'cat-2',-15,1.2,.1,cut=9);P(BITE,OG+'eat-2',-12,1.4,.1,cut=3);P(CATL,'pop_1',-12,1.8,0,cut=2);P(CATL+10,IM+'impactSoft_medium_001',-16,1.4,.2,cut=4)
    [st(CS+i*2.4,-14,1.7,-.6+.12*i) for i in range(8)];bed('roll_2' if 0 else RP+'metalLatch' if 0 else OG+'bicycle_bell-1',CS,CS+1,-60);[P(CS+i*2.1,IM+'impactMetal_light_00%d'%(i%5),-24,1.9,-.6+.12*i,cut=2) for i in range(9)];P(ARR,'skid_1',-17,1.5,.2,cut=6);P(LIFT,OG+'car_horn-1',-16,.33,.4,cut=18);P(LIFT,RP+'creak1',-11,.8,.3,cut=10);P(OFFG,'engine_2',-19,.6,.4,cut=40);bed(OG+'water_flow-1',OFFG,DS,-25,.8)
    bed(OG+'wind-1',DS,ES,-30,1.);P(ES,OG+'breath-2',-20,1.5,0,cut=8);P(NAR+3,'pop_1',-13,1.6,0,cut=2)
    P(F_-1,OG+'zipper-1',-7,1.2,0,cut=9);P(F_+1,RP+'cloth3',-11,1.,0,cut=6);[(P(f,IF+'click_003',-9,1.2+.15*i,-.2+.2*i,cut=3),P(f,OG+'magic-%d'%(1+i),-21,1.4,0,cut=9)) for i,f in enumerate((SL1,SL2,SL3))];P(PICK,IF+'click_003',-9,.9,-.3);P(PEELS-1,'paper_1',-9,1.5,-.2,cut=6);P(PEELS,OG+'squish-1',-16,1.8,-.2,cut=4);P(PEELS+1,OG+'magic-2',-16,1.2,0,cut=12)
    P(GS,RP+'cloth2',-15,1.2,0,cut=5);P(AIM,OG+'breath-1',-19,1.6,0,cut=6);[P(TICK+i*3,OG+'cat-%d'%(1+i%3),-19+i*2,1.5+.1*i,-.4,cut=3) for i in range(4)];P(SNZ-3,FS+'gasp-1',-12,1.7,-.4,cut=4);P(SNZ,OG+'spray-1' if 0 else OG+'hiss-1',-6,1.4,-.4,cut=6);P(SNZ,OG+'cat-3',-6,1.7,-.4,cut=5);P(SNZ+1,OG+'whoosh-3',-9,1.4,0,cut=6)
    [P(I_+i*3,OG+'paper-%d'%(1+i%3),-17,1.7+.05*i,-.3+.06*i,cut=3) for i in range(11)];P(I_+2,OG+'whoosh-1',-15,1.4,0);P(SLAPF,OG+'slap-1',-1,.9,.2,cut=6);P(SLAPF,OG+'clap-1',-6,.7,.2,cut=5)
    P(WAVEG,OG+'magic-4',-6,.8,0,cut=30);P(WAVEG,SF+'forceField_000',-10,.7,0,cut=24);[P(f,'pop_2',-4,.8+.2*i,.2,cut=3) for i,f in enumerate((EYE1,EYE2))];[P(f+1,OG+'squish-1',-10,.9,.2,cut=5) for f in(EYE1,EYE2)];[P(EYE2+5+i*5,OG+'squish-1',-16,1.6,.2,cut=3) for i in range(2)];P(LEGS-4,OG+'bubbles-1',-10,.7,0,cut=12);P(LEGS-5,OG+'splash-1',-4,.7,-.3);P(LEGS-3,OG+'splash-2',-5,.7,.3);P(LEGS,RP+'creak1',-7,.5,0,cut=14);bed('rumble_2',LEGS,LEGS+12,-9,.7,.1,.1,40);[P(CROAK+a,OG+'frog-%d'%i_,g,r,.1,cut=c_) for a,i_,g,r,c_ in((0,2,2,.42,18),(1,1,0,.5,16),(0,2,-3,.6,14))];P(CROAK,OG+'car_horn-1',-9,.3,.1,cut=15);P(CROAK,OG+'roar-1',-9,.6,.1,cut=16)
    P(KS_+1,FS+'gasp-2',-13,1.3,-.4,cut=6);bed(FS+'bee-1',FLIES,TNG,-20,1.4,.1,.05,30,-.2);bed(FS+'bee-1',TNG,LEAP,-26,1.6,.05,.2,30,-.3);P(TURN,OG+'whoosh-4',-7,.6,.2);P(TURN+3,OG+'splash-3',-9,.8,.2);P(SITF,IF+'click_002',-14,1.6,0);P(TNG,'whoosh_1',-5,1.2,0,cut=5);P(TNG+2,OG+'squish-1',-1,1.,0,cut=5);P(TNG+2,OG+'slap-1',-5,.8,0,cut=4);P(TNG+4,OG+'scream-1' if 0 else 'slide_up',-9,1.4,.1,cut=8);P(TNG+4,IM+'impactMetal_light_002',-12,1.3,0,cut=6);P(GULP,'gulp_1',0,.6,.3);P(GULP,IM+'impactSoft_heavy_001',-6,.6,.3);P(GULP+4,OG+'frog-1',-8,.7,.3,cut=8);P(CROU,RP+'creak2',-8,.5,.2,cut=9);P(LEAP,OG+'splash-4',1,.6,.2);P(LEAP,OG+'splash-1',-1,.7,.1);P(LEAP,OG+'whoosh-4',-2,.5,0,cut=20);P(LEAP+2,OG+'wind-2',-6,.9,-.2,cut=18);P(LEAP,'twang_1',-9,.6,0,cut=8)
    P(OOPS,'squeak_2',-16,1.5,0,cut=3);P(OOPS+8,OG+'cat-1',-14,1.1,-.3,cut=9);[st(GO+i*2.6,-13,1.3,-.1-.12*i) for i in range(5)]
    for f in(LA1,LA2,LA3): P(f,OG+'ground_slam-%d'%(1+f%4),1,.8,0);P(f,'crash_%d'%(1+f%4),-7,.8,.1,cut=16);P(f,'rumble_2',-5,.7,0,cut=16);[P(f+3+i*2,IM+'impactMining_00%d'%(i%5),-13-i,1.2,.3-.2*i,cut=3) for i in range(4)];P(f+7,OG+'whoosh-4',-5,.6,.1,cut=18);P(f+6,'boing_1',-9,.7,.1,cut=9);P(f+4,OG+'frog-1',-9,.6,.1,cut=8)
    P(LS,OG+'whoosh-4',-7,.6,-.3);bed(OG+'wind-1',LS,MS,-22,1.1)
    for f in(MS+2,MS+16): P(f,OG+'whoosh-4',-10,.8,0,cut=12);[P(f+1+i,FS+'gasp-%d'%(1+i%2),-15,1.1+.2*i,-.5+.3*i,cut=5) for i in range(4)];P(f+12,IM+'impactSoft_heavy_001',-7,.8,0,cut=6);P(f+12,IM+'impactWood_heavy_001',-9,.7,.2,cut=6);P(f+3,OG+'laugh-1',-13,1.4,0,cut=9);P(f+4,IM+'impactMetal_light_001',-14,1.3,-.2,cut=5)
    bed(OG+'clock_tick-1',NS,OS,-22,1.);P(N1-2,OG+'whoosh-4',-13,.7,0,cut=14);P(NS+26,IM+'impactPlate_light_000',-13,1.2,.2,cut=4);P(NS+25,OG+'splash-5',-16,2.,.2,cut=3);P(N2+6,OG+'drink-1',-11,1.1,.1,cut=8)
    bed('roll_1',OS,UPW,-16,1.2,.05,.05);P(SLAPG,OG+'slap-1',-2,1.1,0,cut=5);P(SLAPG,OG+'magic-4',-12,1.1,0,cut=14);P(SLAPG+2,OG+'squish-1',-9,1.3,0,cut=5);[P(UPW+i*2.1,OG+'squish-1',-13,1.5+.1*(i%3),0,cut=2) for i in range(27)];P(UPW,OG+'whoosh-3',-9,1.1,0);[(P(f,FS+'gasp-1',-13,1.2+.3*i,.3,cut=5),P(f+5,OG+'splash-5',-14,1.6,.2,cut=5)) for i,f in enumerate((PS_+5,PS_+21))];bed(OG+'wind-2',UPW,QS,-20,1.2)
    P(QS,OG+'frog-1',-9,.6,.4,cut=8);P(THR1-1,OG+'whoosh-3',-8,1.4,-.3);[P(THR1+2+i*2,'whoosh_2',-18,1.8,-.2+.1*i,cut=2) for i in range(7)];P(HOPA,'boing_1',-7,.7,.4,cut=9);P(HOPA,OG+'ground_slam-2',-5,.9,.4);P(HOPA,OG+'whoosh-4',-6,.6,.4);P(HOPA+7,FS+'gasp-1',-16,1.4,-.4,cut=5);P(TRS,'whistle_fall',-19,1.4,.2,cut=11)
    bed(OG+'bell-2',RS,RS+1,-60);P(RS,OG+'bicycle_bell-1',-14,.8,-.2,cut=6);P(SN0-1,OG+'slap-1',-3,.9,-.1,cut=5);P(SN0,OG+'magic-4',-9,.9,0,cut=18);P(SN0+1,OG+'squish-1',-4,.6,0,cut=12);P(SN0+4,RP+'creak1',-11,.6,0,cut=12);[P(SN0+12+i*4,OG+'squish-1',-17,.8,0,cut=6) for i in range(5)];[(st(SN0+11+i*7.2,-16,.9,-.3+.2*i),P(SN0+13+i*7.2,IM+'impactWood_light_000',-17,1.5,-.3+.2*i,cut=3)) for i in range(4)]
    P(THR2-1,OG+'whoosh-3',-8,1.4,.3);[P(SS+i*3,OG+'wing_flap-1',-14,1.3,-.4+.1*i,cut=3) for i in range(8)];P(HITP,OG+'slap-1',-3,1.1,-.1,cut=4);P(HITP,OG+'magic-4',-11,1.2,0,cut=12);P(HITP+4,FS+'trumpet-1',-6,.7,-.1,cut=9);P(DROPP,'whistle_fall',-8,1.,-.1,cut=16);P(PLK,OG+'ground_slam-1',2,.7,-.2);P(PLK,'crash_2',-6,.9,-.2,cut=14);P(PLK,IM+'impactPlank_medium_001',0,.8,0);P(CATA,'twang_1',-4,.9,.2,cut=9);P(CATA,'slide_up',-9,1.,.2,cut=11);P(CATA,OG+'whoosh-4',-6,.9,.2);P(CATA+1,OG+'cat-2',-10,1.3,.3,cut=8)
    bed(OG+'wind-1',TS,VS,-19,.9);P(APX+3,OG+'frog-1',-12,.7,.4,cut=8);bed(FS+'bee-1',TS+4,ZIP+1,-21,1.5,.1,.03,30);P(ZIP,'whoosh_1',-6,1.2,.1,cut=4);P(ZIP+1,OG+'slap-1',-4,1.,0,cut=4);P(ZIP+7,'gulp_1',-3,.7,.4);P(ZIP+3,FS+'gasp-2',-13,1.4,-.4,cut=5);P(IDEAF,'pop_1',-12,1.7,-.2,cut=2)
    P(US+2,'paper_1',-13,1.5,.1,cut=5);P(STKF-1,OG+'slap-1',-1,1.2,.1,cut=5);P(STKF,OG+'magic-4',-6,1.3,0,cut=20);P(STKF+1,OG+'spring-1',-15,1.4,0,cut=8);bed(FS+'bee-1',BZZ-4,VS,-9,.9,.08,.05,30);P(BZZ+3,OG+'cat-1',-12,1.2,0,cut=9);P(WIDE,'pop_2',-4,.6,0,cut=4);P(WIDE+1,OG+'frog-2',-3,.5,0,cut=10);P(WIDE+5,OG+'squish-1',-6,.7,0,cut=9)
    bed(FS+'bee-1',W1,EAT-1,-13,1.05,.03,.02,30);bed(OG+'wind-2',W1,EAT,-17,1.2)
    for i,f in enumerate((TG1,TG2,TG3)): P(f-1,'whoosh_1',-6,1.,(-.4,.4,-.4)[i],cut=5);P(f+1,OG+'ground_slam-%d'%(2+i),-1,1.,(-.4,.4,-.4)[i]);P(f+1,OG+'squish-1',-3,.7,(-.4,.4,-.4)[i],cut=6);P(f+2,'crash_%d'%(1+i),-11,1.,(-.4,.4,-.4)[i],cut=9)
    [P(W1+i*7.5+3,IM+'impactSoft_heavy_00%d'%(i%5),-7,.6,0) for i in range(6)];P(W2+3,'whoosh_1',-8,.9,.1,cut=5);[P(W2+8+i*3,OG+'whip-1',-9,1.+.1*i,.3,cut=4) for i in range(3)];P(WRAP,RP+'creak1',-3,.4,.2,cut=15);bed('rumble_1',WRAP,SPR,-10,.8,.2,.02,40);P(SPR,'twang_1',2,.5,.1,cut=20);P(SPR,'boing_5_ruler',-3,.5,.2,cut=22);P(SPR,OG+'whoosh-4',-5,.7,.3);P(SPR+1,OG+'frog-1',-5,1.1,.3,cut=8)
    P(W3+7,OG+'ground_slam-3',-4,.8,-.3);P(W3+8,'boing_1',-8,.7,0,cut=9);P(W3+22,OG+'ground_slam-4',-3,.8,.3);P(W3+12,OG+'bicycle_bell-1',-15,.8,0,cut=6)
    P(XS+2,OG+'splash-1',-6,.7,-.3);P(XS+10,OG+'whoosh-4',-7,.6,0);P(EAT-2,'whoosh_1',-4,1.1,.2,cut=4);P(EAT,OG+'slap-1',-1,.8,.2,cut=5);P(CLO,'gulp_1',2,.5,.1);P(CLO,IM+'impactSoft_heavy_001',-4,.5,.1);P(CLO+5,OG+'frog-1',-9,.6,.1,cut=8);P(SHD,OG+'whoosh-4',-13,.4,0,cut=16);P(SHD+4,FS+'gasp-1',-15,1.,0,cut=6)
    P(ZS+2,OG+'squish-1',-10,.5,0,cut=8);P(HANDO,'pop_2',-4,.9,0,cut=3);P(HANDO+1,OG+'squish-1',-4,1.,0,cut=6);[P(HANDO+8+i*1.6,OG+'squish-1',-14,1.7,-.2,cut=2) for i in range(4)];P(RIP-6,'paper_1',-5,.8,-.2,cut=7);P(RIP,'paper_2',-2,1.,-.1,cut=7);P(RIP,OG+'whip-1',-6,1.,0,cut=5);P(AA,'pop_3',-2,.5,0);P(AA,OG+'magic-2',-9,.8,0,cut=12);P(HANG+3,OG+'wind-1',-22,1.2,0,cut=12);P(FALL,'whistle_fall',-6,.8,0,cut=8);P(SPL,OG+'splash-4',4,.5,0);P(SPL,OG+'splash-1',2,.6,-.2);P(SPL+1,OG+'ground_slam-1',-3,.6,0);P(SPL+5,OG+'splash-2',-3,.7,.4);P(SPL+12,OG+'splash-3',-10,1.,.4);bed(OG+'water_flow-1',SPL+8,BB,-22,.8);P(ROPE,OG+'whoosh-3',-15,1.2,.2);P(ROPE+6,IM+'impactSoft_medium_001',-11,.9,.3,cut=4);P(RAMP,IM+'impactPlank_medium_000',-4,.8,.2);[P(SPL+18+i*5,'drip_%d'%(1+i%3),-15,1.1+.1*i,.4,cut=3) for i in range(6)]
    [st(BB+2+i*4,-17,1.6,-.2+.05*i) for i in range(4)];[P(BB+4+i*2.4,IM+'impactMetal_light_00%d'%(i%5),-26,1.9,-.1,cut=2) for i in range(6)];[P(BB+18+i*9,FS+'burp-1' if i==1 else FS+'gasp-2',-20,.9,-.5,cut=7) for i in range(3)];P(POTL-4,RP+'cloth2',-20,1.4,.2,cut=5);P(KISS,OG+'pop-1',-8,1.6,.1,cut=3);P(KISS+1,'squeak_1',-19,1.8,.1,cut=3)
    bed(OG+'clock_tick-1',CC,DD,-18,1.);P(SIPC+5,OG+'drink-1',-9,1.1,.1,cut=8);P(SIPC+16,OG+'ding-2',-17,1.6,.1,cut=8);[(P(f,IF+'click_003',-9,1.2,.1,cut=3),P(f,OG+'slap-1',-13,1.6,.1,cut=3)) for f in(ST1_,ST2_,ST3_)];[P(DD+3+i*7,'drip_%d'%(1+i%3),-17,1.2,-.1,cut=3) for i in range(7)];P(HOLE+1,FS+'gasp-1',-14,1.5,0,cut=5);P(LOOKC+5,OG+'cat-1',-13,1.,-.3,cut=9)
    bed(OG+'crickets-1',EE,FF,-29,1.1);[P(EE+3+i*8,OG+'squish-1',-18,.7,0,cut=7) for i in range(4)];P(PIGL-14,'whistle_fall',-13,1.1,0,cut=14);P(PIGL,OG+'ground_slam-1',-1,.7,0);P(PIGL,OG+'squish-1',-3,.5,0,cut=10);P(PIGL+9,FS+'trumpet-1',-14,.8,0,cut=7)
    [P(FF+4+i*16,OG+'breath-%d'%(1+i%2),-20,.8,-.2,cut=12) for i in range(3)];[P(SCR+i*1.5,RP+'cloth2',-17,2.,.2,cut=2) for i in range(7)];P(RIB,OG+'frog-1',-3,1.,.2,cut=9);P(RIB+2,OG+'cat-2',-19,1.4,.2,cut=5);P(BOING,'boing_1',-3,1.1,.2,cut=10);P(BOING,OG+'whoosh-3',-9,1.3,.3);P(DARK+1,OG+'splash-5',-11,.9,.4,cut=8)
    c=[0,CS,DS,ES,F_,GS,SNZ,I_,JS,LEGS,CROAK,KS_,TNG,LEAP,T1.K2,LS,MS,NS,OS,UPW,QS,RS,SS,HITP,PLK,TS,ZIP,STKF,VS,W1,W2,SPR,W3,XS,CLO,ZS,RIP,HANG,SPL,ROPE,BB,CC,DD,EE,PIGL,FF,RIB,END]
    lv=[-23,-20,-26,-22,-20,-26,-17,-21,-18,-17,-13,-23,-16,-14,-23,-15,-20,-27,-16,-15,-19,-20,-18,-17,-14,-23,-17,-16,-16,-14,-15,-14,-14,-16,-24,-20,-16,-30,-13,-21,-22,-26,-22,-22,-18,-29,-20]
    assert len(lv)==len(c)-1,(len(lv),len(c));assert all(b>a for a,b in zip(c,c[1:])),c;k.fx*=2.;k.out([('p%02d'%i,c[i+1]-c[i],lv[i]) for i in range(len(lv))],1.)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
