"""snd_sky2.py: Slow Fan. One tune for two: where the fan looks, there it plays. Right: the bassoon, that's him. Left: the clarinet, that's the other one. python3 snd_sky2.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/sky']
from snd_kit import *
from sky2 import *
N=END;FS='freesound/';IF='interface-sounds/'
TF='A4 r C5 B4 A4 r E4 r F4 r A4 G4 F4 r D4 r E4 r G#4 F#4 E4 r B4 r A4 C5 B4 G#4 A4 r r r'.split()
CF=(('A2','E2','C4 E4 A4'),('D3','A2','D4 F4 A4'),('E2','B2','D4 G#4 B4'),('A2','E2','C4 E4 A4'))
WA='D5 r A4 F#4 r A4 B4 r G4 E4 r G4 A4 r F#4 D4 r F#4 E4 G4 C#5 A4 r r'.split()
def _tr(p,k):
    NN='C C# D D# E F F# G G# A A# B'.split();m=NN.index(p[:-1])+12*int(p[-1])+int(k);return NN[m%12]+str(m//12)
def music():
    b=Band('sky2',N);n,seq,ch=b.n,b.seq,b.ch
    def swing(f,s,e,v=1.,st=0,lead=True,bass=True,both=None,low=-12):
        """the tune goes to and fro with the wind"""
        j=0
        while f+j*s<e:
            t=f+j*s;q=j+st;c=CF[(q//8)%4];p=TF[q%32];w=fanp(t) if both is None else 0.
            if lead and p!='r':
                d=s*(1.8 if TF[(q+1)%32]=='r' else .85)
                if w>-.35: n('bn',t,d,_tr(p,low),(86+8*(q%8==0))*v)
                if w<.35: n('cl',t,d,p,(76+8*(q%8==0))*v)
            if bass: q%4==0 and n('ub',t,s*1.6,c[(q//4)%2],74*v);q%8 in(3,6) and ch('gt',t,s*.8,c[2],50*v);n('shk',t,1.2,q%2,(30 if q%2 else 18)*v);q%8==2 and n('clv',t,1.4,0,34*v);q%16==14 and n('wb',t,1.4,1,30*v)
            j+=1
        return (j+st)%32
    tok=lambda f,v=66:[n('wb',f+i*2,1.4,i%3,v) for i in range(3)]
    die=lambda f,i='bn',v=54:seq(i,f,2.2,'E3 D#3 D3' if i=='bn' else 'E5 D#5 D5',v,2.)
    # he hasn't got any himself
    T=5.;seq('acc',2,T,'E4 r G4 E4 C5 r B4 r',52,8.);seq('ub',2,T*2,'C3 G2 C3 G2',52,7.);ch('gt',2+T,5,'E4 G4 C5',36);ch('gt',2+3*T,5,'E4 G4 C5',36);n('cui',BOI,4,1,56);n('xy',BOI+1,3,'C6',60);seq('acc',SN2-4,T,'A4 r G4',48,8.)
    seq('vn',UPC+2,7,'E5 G5 C6 B5',44,7.);n('vn',ONH+8,12,'G5',46);seq('vn',SADB,6,'F5 D#5 D5',44,7.);ch('sl',UPC,SADB-UPC,'C3 G3 E4',34);ch('sl',SADB,16,'B2 G3 F4',34)
    seq('tu',ENT-4,5,'C2 G2 C2 G2 C2 G2',56,4.);seq('cl',ENT-2,5,'E4 G4 E4 G4 F4 D4',44,3.);n('tub',PUTT,8,'C3',50);seq('hp',SEEJ1-4,1.4,'C4 E4 G4 C5 E5 G5 C6 E6',58,12.);ch('st',SEEJ1,REACH-SEEJ1+8,'E4 G4 B4 E5',44);ch('tr',REACH,TAPC-REACH-1,'G4 B4',34);n('wb',TAPC,2,2,86);n('pz',TAPC+2,4,'F#3',58);seq('pz',TAPC+7,4,'E3 D#3',46,3.)
    seq('bn',HOT,9,'E3 D3 C3',48,9.);n('pz',SEEF,3,'G4',56);n('pz',SEEF+3,3,'C5',58);n('clv',CHAIN,2,0,70);seq('hp',SPIN,1.4,'C4 D4 E4 G4 A4 C5 D5 E5',44,8.);[n('shk',SPIN+i*3.2,1.2,i%2,14+i*2) for i in range(6)]
    # wherever it looks
    S=3.1;q=swing(CUT_R,S,GB,.8);tok(GB);n('cel',GB+6,8,'A5',46);n('gt',SEEO,14,'A4',66);n('gt',SEEO+5,16,'D5',70);q=swing(SEEO+12,S,DIE1,1.,q);die(DIE1);swing(DIE1+8,S,CUT_L-1,.6,q,lead=False)
    q=swing(CUT_L,S,LB,.7,lead=False);tok(LB);q=swing(LB+8,S,DIE2,1.,0);die(DIE2,'cl');ch('tr',GLO-8,RA1-GLO+6,'A3 E4',34);n('tim',GLO,8,'A2',52);n('gt',GLO+6,8,'A3',64);n('tim',GLD,8,'A2',58);n('gt',GLD+6,8,'E4',66)
    S=2.7;tok(RA1+2,50);swing(RA1,S,NOSE_-1,1.08);[die(f,i,46) for f,i in((RA1+13,'bn'),(RA2+14,'cl'),(RA3+13,'bn'),(RA4+14,'cl'))]
    # noon
    n('tub',STR,24,'A3',60);seq('oca',NOSE_+2,4,'A4 D5 A4 D5 A4',62,3.4);seq('gt',STR+8,8,'A2 E3 A2 E3',58,8.);ch('tr',STR,GOL-STR,'E4 F4',24);n('clp',STR+16,2,0,34)
    die(GOL,'bn',60);S=3.;n('cl',GOL+7,6,'A4',62);n('cl',GOL+13,4,'C5',62);seq('xy',DRAG-4,1.5,'E5 C5 A4 E4 A4 C5 E5',60,1.4);[n('jh',FO1+i*2,1.4,i%3,44) for i in range(12)];seq('cl',FO1,1.5,'A4 C5 E5 A5 G5 E5 C5 A4 B4 D5 F5 B5 A5 F5 D5 B4',74,1.3);n('cui',FO1E,3,1,60);seq('st',TOSS,1.4,'A4 C5 E5 A5 E5 C5 A4',56,1.3);n('tub',TOSS+11,6,'A3',56);seq('cl',LIDU-4,3,'E5 F5 G5 A5',72,2.7);ch('st',LIDU+6,GOR-LIDU-6,'A4 C5 E5',50);die(GOR,'cl',60);n('bonk' if 0 else 'cym',GOR+9,8,0,36)
    # he's folded, and he doesn't like it
    seq('mar',ZB,1.6,'A3 E4 A4 E5 A5 E5 A4 E4 A3 C4 E4 C4',66,1.5);n('pz',ZB+14,4,'C4',50);seq('bn',ZLOOK,5,'E3 D#3 E3',74,4.);seq('mar',ZST-4,1.6,'A3 C4 E4 A4 C5 E5 A5',60,1.5,2);seq('bn',ZPUL,3,'A3 C4 A3 E3',72,2.6);[n('jh',FO2+i*2,1.4,i%3,44) for i in range(11)];seq('bn',FO2,1.6,'A2 C3 E3 A3 G3 E3 C3 A2 B2 D3 F3 B3 A3 F3',84,1.4);n('cui',FO2E,3,1,60)
    n('pz',THR-8,5,'E3',60);seq('fl',THR,1.4,'E5 F5 G5 A5 B5 C6 D6 E6 D6 C6 B5 A5 G5 F5 E5 D5',64,1.3);n('wb',INH-1,2,1,60);seq('bn',INH,2.5,'A3 C4 E4 A4',78,2.2);n('cel',INJ+8,10,'C6',54);seq('bn',INJ+12,3.,'E4 C4 D4 A3',66,2.6);die(GD2,'bn',56)
    tok(PW,60);seq('cl',PW+8,3,'E5 F5 E5 D#5',66,2.6);seq('fl',PGO,1.5,'E5 G5 B5 E6 D6 B5 G5 E5 G5 B5',66,1.4);n('cl',GRB,6,'A5',72);seq('fl',OUT,2,'E5 D#5 D5 C#5',50,2.);n('tub',PLOP+5,8,'E3',50)
    tok(FR-4,60);seq('bn',FR+2,4,'A3 E3',70,3.4);tok(UNF,60);seq('cl',UNF+6,3,'A4 E5',70,2.6);S=2.6;swing(UNF+10,S,THF-1,1.1,0,both=1);seq('st',THF,1.4,'A4 B4 C5 D5 E5 F5 G5 A5',64,1.3);n('tim',SPL,12,'E2',70);n('cb',STOPS,14,'E2',52);n('pz',STOPS+6,4,'F4',40)
    # nobody move
    ch('tr',TRN,PICK-TRN,'D4 D#4',26);n('pz',TRN+2,3,'A4',44);seq('tu',LOOKB-10,6,'E2 F2 E2',52,4.);n('vn',SWT-6,PICK-SWT+4,'D6',26);n('clv',SWT,1.4,0,40);n('clv',SWT+4,1.4,0,34);n('pz',PICK+2,4,'G#4',56);seq('xy',SHK,1.6,'E5 C5 E5 C5 E5 C5 E5 C5',56,1.4);seq('gt',TIDY,4,'A3 C4 E4',46,4.);[n('wb',TIDY+i*3.9,1.4,0,40) for i in range(4)];seq('cl',TIDY2,4,'E5 D5 C5 B4',46,3.4);n('wb',LIDD+3,2,2,56);S=3.1;swing(LIDD+6,S,GRL-1,.7,lead=False)
    # so it's us
    n('tim',GRL,6,'A2',62);n('tim',GRL+8,6,'A2',66);seq('hn',LAS1,3,'A3 C4 E4',72,2.8);n('jc',LAS1+6,12,0,46);S=2.5;swing(LAS1+7,S,LAS2-1,1.12);seq('hn',LAS2,3,'E4 G#4 B4',74,2.8);n('jc',LAS2+6,12,0,46);q=swing(LAS2+7,S,ALT[0],1.12);f=float(ALT[0]);j=0
    while f<BRK-1:
        w=fanp(f);p=TF[(j*1)%32];p=p if p!='r' else 'E4';up=min(12,j//7);n('bn' if w>0 else 'cl',f,1.7,_tr(p,up-(12 if w>0 else 0)),92);j%2==0 and (n('jk',f,1.6,0,74),n('ub',f,1.5,_tr('A2',up),78));n('jh',f,1.,j%3,38);n('shk',f,1.,0,34);j%4==2 and n('js',f,1.6,1,62);f+=max(1.35,2.2-.011*(f-ALT[0]));j+=1
    ch('bs',BRK,6,'A3 D#4 A4',100);n('jc',BRK,20,0,80);n('bd',BRK,8,0,100)
    f=float(BRK+5);j=0;L='A4 B4 C5 D5 E5 F5 G#5 A5 G#5 F5 E5 D5 C5 B4 A4 G#4'.split()
    while f<KITE-1: p=L[j%16];n('st',f,1.3,p,78);n('cl',f,1.3,p,74);n('bn',f,1.3,_tr(p,-24),74);j%2==0 and n('jh',f,1.,j%3,40);j%4==0 and (n('jk',f,1.6,0,80),n('ub',f,3,('A2','E2')[(j//4)%2],82));f+=1.3;j+=1
    # up there it's a waltz
    s=2.6;j=0;f=float(KITE)
    while f+j*s<COUGH:
        t=f+j*s;p=WA[j%24];p!='r' and (n('fl',t,s*1.8,_tr(p,0),76),n('st',t,s*1.8,p,70));c=(('D3','D4 F#4 A4'),('G2','D4 G4 B4'),('D3','D4 F#4 A4'),('A2','C#4 E4 G4'))[(j//6)%4];j%6==0 and n('ub',t,s*2,c[0],78);j%6 in(2,4) and ch('gt',t,s,c[1],56);n('hp',t,3,c[1].split()[j%3],48);j%6==0 and n('tri',t,8,0,30);j+=1
    for t in(TUG1,TUG2): n('cui',t,3,1,62);n('pz',t+1,4,'D4',70);n('pz',t+3,4,'A4',70)
    [n('pz',SWEETS+i*1.5,2,('D4','F#4','A4','D5')[i%4],52+i) for i in range(16)];seq('st',COUGH,1.5,'D5 C#5 C5 B4 A#4 A4 G#4 G4 F#4 F4',58,1.5,-3)
    n('bd',LANDT,8,0,96);n('tub',LANDT,10,'A2',70);n('wb',LANDT+3,2,0,56);n('wb',LANDT+5,2,1,50);n('wb',LANDT+7,2,2,46);n('cel',LCURL-8,6,'E6',34);n('pz',LCURL,3,'A3',46)
    n('pz',UNC-1,3,'E4',60);seq('bn',SEEE,5,'E3 F3 G#3',60,4.4);seq('oca',INNO-3,3.4,'E5 C5 D5 B4 C5 A4',52,3.);n('cb',MIRR-6,16,'E2',40);n('cym',SEEH,8,0,40);ch('st',SEEH,TOUCH-SEEH,'D4 F4 B4',50);seq('vn',TOUCH,3.5,'E5 G#5 B5 E6',76,3.6);ch('sl',TOUCH,JOY-TOUCH,'E3 B3 G#4',50);seq('hp',JOY-6,1.,'E4 G#4 B4 D5 E5 G#5 B5',60,6.)
    # the most beautiful man in town
    s=2.9;TJ='A4 A4 B4 C5 r A4 E5 r D5 D5 E5 F5 r D5 A5 r'.split()
    f=float(JOY);j=0
    while f+j*s<LASTF-8:
        t=f+j*s;p=TJ[j%16];p!='r' and (n('vn',t,s*(1.8 if TJ[(j+1)%16]=='r' else .85),_tr(p,12 if j>=0 else 0) if False else p,96),n('acc',t,s*.9,p,82),n('cl',t,s*.9,_tr(p,-12),64));c=CF[(j//8)%4];j%2==0 and ch('gt',t,s*.7,c[2],70);j%2==0 and n('ub',t,s*1.5,c[(j//2)%2],82);j%8 in(6,7) and n('sn',t,1.4,1,44);j%4==0 and n('jk',t,2,0,66);j+=1
    ch('bs',LASTF-7,5,'A3 C4 E4 A4',94);ch('st',LASTF-7,5,'A4 C5 E5 A5',84);n('jc',LASTF-7,12,0,56)
    n('ub',LASTF+4,8,'A2',48);n('ub',LASTF+12,8,'E2',46);tok(PUFF2,46);n('tu',BURP,6,'D2',74);n('cl',BURP+1,3,'A3',50);n('tu',BURP+8,7,'A1',80);n('bn',BURP+9,4,'E2',62);n('kal',BURP+15,12,'A4',50);n('kal',BURP+19,14,'D5',52);die(FLOP,'bn',34);ch('pz',END-14,6,'A2 E4 A4 C5',70);n('xy',END-14,3,'A5',74);b.save()
def mix():
    k=Kit('sky2',N);P,SR=k.P,k.SR
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L,fi=(fi if f==a else .3),fo=(fo if f+L>=b else .5));f+=seg
    pn=lambda x:max(-.8,min(.8,(x-1290.)/900.))
    def tok(f,g=-12,pan=0.):
        for i in range(3): P(f+i*2,'bonk_wood_0%d'%(4+i),g+i*1.5,1.5+.14*i,pan);P(f+i*2,OG+'paper-%d'%(1+i),g,1.7,pan,cut=5)
    def back(f,g=-14,pan=0.): P(f,OG+'paper-4',g,1.4,pan,cut=7);P(f+9,OG+'paper-3',g-1,1.5,pan,cut=5)
    snip=lambda a,b,g=-17,st=7:[P(f,OG+'scissors-%d'%(1+(i%4)),g-(i%2)*2,1.3,-.35,cut=5) for i,f in enumerate(range(a,b,st))]
    steps=lambda a,b,g=-19,st=3.4,pan=.2:[P(a+i*st,'bonk_wood_0%d'%(4+i%4),g-(i%2)*2,1.9+.1*(i%3),pan,cut=3) for i in range(max(0,int((b-a)/st)))]
    fold_=lambda a,b,pan:[(P(f,'zip_0%d'%(1+i%8),-10,1.2+.1*(i%3),pan,cut=4),P(f+1,OG+'paper-%d'%(1+i%5),-7,1.4,pan,cut=5)) for i,f in enumerate(range(a,b,4))]
    # noon
    bed(OG+'crickets-1',0,SPIN,-36,1.2,.3,.4);[P(f,OG+'clock_tick-%d'%(1+i%2),-27,1.,-.6,cut=4) for i,f in enumerate(range(0,GB,24))]
    snip(2,SN1-2);P(SN1,OG+'scissors-1',-7,1.,-.3,cut=7);P(SN1+8,OG+'whoosh-4',-24,1.6,-.3);P(BOI,'boing_ruler_01',-8,1.2,-.3,cut=16);P(BOI,OG+'spring-2',-13,1.4,-.3,cut=12);P(BOI+4,'squeak_toy_03',-20,1.3,-.2,cut=4);P(SN2,OG+'scissors-2',-9,1.,-.3,cut=7);P(ONH+6,IM+'impactSoft_medium_001',-18,1.8,-.2);P(SADB,OG+'breath-3',-12,.8,-.2,cut=20)
    P(ENT-3,'scramble_coconut_01',-17,1.8,.7,cut=14);[P(ENT+2+i*4,IM+'footstep_wood_00%d'%(i%5),-13,1.3,.6-.03*i) for i in range(7)];P(PUTT-1,RP+'cloth3',-7,.8,.3,cut=9);P(PUTT-1,IM+'impactSoft_heavy_002',-9,1.,.3);P(PUTT+6,OG+'breath-2',-13,1.3,.3,cut=12);snip(ENT,SEEJ1,-23)
    P(SEEJ1-5,IM+'impactSoft_medium_002',-14,1.4,.1);P(SEEJ1+2,FS+'gasp-2',-14,1.5,.1,cut=9);P(REACH+4,RP+'cloth1',-20,1.6,.1,cut=5);P(TAPC-3,OG+'whoosh-4',-12,1.7,-.1);P(TAPC,'bonk_wood_03',-3,1.7,.0);P(TAPC,OG+'slap-1',-10,1.6,0,cut=4);P(TAPC+2,FS+'gasp-1',-14,1.6,.1,cut=6);snip(TAPC+8,HOT,-19)
    P(HOT,RP+'creak3',-15,1.3,.5,cut=8);P(HOT+4,OG+'breath-3',-12,1.1,.5,cut=20);P(CHAIN,IF+'switch_002',-5,.9,0);P(CHAIN,'switch_click_02',-7,1.,0);P(SPIN,OG+'whoosh-1',-14,.6,0,cut=30);P(SPIN+6,OG+'breath-2',-17,1.1,.1,cut=16)
    # the fan
    bed('wheels_spokes_01',SPIN+4,BRK,-27,1.3,.6,.1,40);bed(OG+'wind-1',SPIN+4,BRK,-27,1.6,.6,.2)
    for f,p_ in((SPIN+22,.5),(DIE1+12,-.5),(RA1-2,.5),(RA1+21,-.5),(RA2+21,.5),(RA3+19,-.5),(GOL+8,-.5),(GOR+6,.5),(GOL2+6,-.5),(PLOP+10,.5),(TIDY2+28,-.5)): P(f,'switch_click_0%d'%(1+int(f)%4),-13,.9,p_);P(f-6,'squeak_2',-25,.8,p_,cut=6)
    P(GB-7,OG+'paper-2',-15,1.6,.5,cut=6);tok(GB,-11,.5);P(GB+7,OG+'pop-4',-13,1.,.5,cut=4);P(SEEO,OG+'whoosh-4',-20,1.8,.5);[P(SEEO+5+i*3,OG+'paper-%d'%(1+i%5),-19,1.7,.5,cut=3) for i in range(4)];P(SEEJ,OG+'whoosh-4',-19,2.,.4);P(SEEJ+5,'rubber_stretch_01',-20,1.7,.4,cut=8);P(HOPD,OG+'whoosh-4',-15,1.5,.4);P(WLK,IM+'impactWood_light_001',-12,1.3,.35);steps(WLK+3,DIE1,-16,3.6,.3);back(DIE1,-11,.3)
    P(LB-7,OG+'paper-2',-15,1.6,-.6,cut=6);tok(LB,-11,-.6);P(LB+6,'ratchet_02',-17,1.8,-.6,cut=9);P(LSEE+1,OG+'hiss-1',-14,1.5,-.6,cut=9);steps(LGO+2,DIE2,-17,2.2,-.4);back(DIE2,-11,-.3)
    P(GLO,OG+'whoosh-4',-16,1.3,.5);P(GLD,OG+'whoosh-4',-16,1.2,-.5);P(GLO+8,'rubber_stretch_02',-18,1.3,.5,cut=8);P(GLD+8,'rubber_stretch_02',-18,1.1,-.5,cut=8)
    for a,p_ in((RA1,.35),(RA2,-.3),(RA3,.2),(RA4,-.2)): P(a+2,OG+'whoosh-3',-11,1.5,p_,cut=7);steps(a+3,a+13,-12,2.3,p_);back(a+14,-10,p_)
    P(NOSE_+1,IM+'impactGlass_light_001',-10,1.1,.1);P(NOSE_+3,IM+'impactGlass_light_003',-10,1.3,-.1);P(STR,OG+'whoosh-4',-15,.9,0);P(STR+5,OG+'hiss-2',-19,1.2,-.1,cut=12);[P(STR+6+i*12,OG+'clock_tick-%d'%(1+i%2),-13,1.,0,cut=4) for i in range(3)]
    back(GOL,-9,.1);P(DRAG-4,OG+'whoosh-3',-10,1.5,.1,cut=6);P(DRAG+3,OG+'paper-5',-10,1.1,0,cut=8);P(DRAG+4,OG+'whoosh-3',-12,1.7,-.1,cut=6);fold_(FO1,FO1E,-.1);P(FO1E,OG+'spring-1',-14,1.6,-.1,cut=8);P(TOSS+1,OG+'whoosh-4',-9,1.4,0);P(TOSS+11,OG+'paper-3',-8,1.,.1,cut=6);P(TOSS+11,OG+'spring-3',-13,1.5,.1,cut=10)
    P(LIDU+2,IM+'impactGlass_light_002',-9,1.4,0);P(LIDU+3,OG+'whoosh-4',-15,1.4,0);P(LIDU+7,OG+'hiss-1',-13,1.4,-.1,cut=10);back(GOR,-9,-.1);P(GOR+9,'bonk_pan_02',-6,1.5,-.1,cut=9);P(GOR+9,IM+'impactMetal_light_002',-8,1.2,-.1)
    P(ZB,OG+'spring-2',-5,1.,.15,cut=20);P(ZB,'boing_02',-8,1.1,.15,cut=16);P(ZB+6,'boing_04',-15,1.3,.15,cut=12);P(ZLOOK,'boing_ruler_02',-19,1.6,.15,cut=8);P(ZST-4,'rubber_stretch_03',-14,1.3,.1,cut=8);P(ZST+1,'boing_05',-8,1.1,0,cut=14);P(ZPUL,OG+'paper-2',-9,1.2,-.1,cut=6);P(ZPUL+1,'clonk_2',-12,1.5,-.2,cut=5);P(ZPUL+7,'clonk_4',-12,1.4,-.25,cut=5);P(ZPUL+4,'boing_03',-13,1.4,.1,cut=10);fold_(FO2,FO2E,.15)
    P(THR-8,'rubber_stretch_01',-13,1.3,.2,cut=8);P(THR-1,OG+'whoosh-3',-5,1.5,.1,cut=9);P(THR,'boing_01',-14,1.5,.2,cut=10);P(FLY,OG+'airplane-2' if 0 else 'whistle_fall_02',-17,1.8,-.2,cut=14);P(FLY+4,OG+'whoosh-5',-10,1.4,-.4,cut=12);P(INH-1,OG+'arrow-1',-12,1.4,-.5,cut=6);P(INH-1,IM+'impactSoft_medium_004',-13,1.6,-.5)
    P(INH,'boing_01',-8,1.2,.1,cut=12);P(INJ+1,'plug_01',-9,1.4,0);P(INJ+2,OG+'casino' if 0 else 'casino-audio/chips-stack-3',-10,1.2,0);P(INJ+9,OG+'pop-1',-14,1.2,0,cut=2);[P(INJ+11+i*3,'crunch_0%d'%(1+i%6),-13,1.6,0,cut=3) for i in range(5)];back(GD2,-10,0)
    tok(PW,-9,-.4);P(PW+7,OG+'hiss-2',-13,1.5,-.4,cut=8);[P(PW+10+i*3,OG+'paper-%d'%(1+i),-14,1.6,-.4,cut=3) for i in range(4)];P(PGO,OG+'arrow-2',-8,1.2,-.4,cut=8);P(PGO+1,OG+'whoosh-5',-7,1.5,-.1,cut=16);P(GRB,OG+'slap-1',-11,1.5,0,cut=4);P(GRB,OG+'paper-5',-10,1.3,0,cut=6);back(OUT,-10,.2);P(PLOP+4,OG+'splash-3',-9,1.4,.2,cut=10);P(PLOP+4,OG+'squish-2',-6,1.,.2,cut=9);P(PLOP+8,OG+'paper-3',-9,1.2,.3,cut=6)
    P(FR-4,OG+'squish-4',-8,1.2,.2,cut=8);P(FR,OG+'pop-3',-9,1.1,.2,cut=4);tok(UNF,-9,.3);P(UNF+3,OG+'hiss-1',-12,1.4,.3,cut=8);P(THF-8,OG+'squish-1',-9,1.3,.25,cut=7);P(THF,OG+'whoosh-3',-5,1.3,.1,cut=10);P(THF+3,OG+'squish-3',-13,1.3,.2,cut=5);P(SPL,'splat_01',0,.9,-.3);P(SPL,'splat_02',-4,1.2,-.3);P(SPL+9,FS+'drip-1',-16,1.2,-.3);P(SPL-4,'whoosh_short_02',-9,1.2,-.2);snip(TIDY,SPL,-20) if 0 else snip(RA1,SPL-3,-27,11);P(STOPS,OG+'scissors-3',-14,.9,-.3,cut=5)
    # we're paper
    P(TRN,OG+'whoosh-4',-13,1.,-.2);P(TRN+2,'snap_02',-13,1.2,.2,cut=3);P(TRN+3,'snap_03',-14,1.2,.3,cut=3);[P(LOOKB-10+i*6,IM+'footstep_wood_00%d'%i,-12,.9,-.1+.05*i) for i in range(3)];P(LOOKB+2,RP+'creak2',-17,1.2,0,cut=10);P(SWT,OG+'pop-1',-19,1.7,.2,cut=2);P(SWT+4,OG+'pop-1',-19,1.5,.3,cut=2);P(PICK+2,OG+'paper-1',-10,1.2,.1,cut=6);P(PICK+3,OG+'squish-2',-13,1.4,.2,cut=5);[P(SHK+i*2.1,OG+'paper-%d'%(1+i%5),-10,1.4,.1,cut=4) for i in range(8)];[P(SHK+2+i*3,OG+'squish-%d'%(1+i%5),-19,1.8,.2,cut=3) for i in range(4)]
    [(P(TIDY+i*3.9,OG+'slap-1',-13,1.2,.3,cut=4),P(TIDY+i*3.9,RP+'cloth2',-15,1.,.3,cut=5)) for i in range(4)];P(TIDY2+3,IM+'impactWood_light_002',-12,1.3,-.5);P(TIDY2+3,OG+'paper-2',-13,1.3,-.5,cut=5);P(LIDD+3,IM+'impactGlass_medium_001',-8,1.3,0);P(LIDD+3,'clonk_4',-12,1.4,0,cut=5);snip(BACKB,GRL,-18)
    # two threads
    P(GRL,OG+'whoosh-4',-12,1.1,.5);P(GRL+7,OG+'whoosh-4',-12,1.,-.5);[P(LAS1-4+i*3,OG+'whoosh-4',-13,1.5,.5,cut=5) for i in range(3)];P(LAS1+3,OG+'whip-1',-9,1.3,.3,cut=7);P(LAS1+7,'twang_string_01',-7,.9,.2);P(LAS1+8,'squeak_1',-12,.8,.1,cut=5);tok(LAS1+8,-11,.4);P(LAS2-1,OG+'whip-1',-9,1.2,-.3,cut=7);P(LAS2+3,'twang_string_02',-7,1.,-.2);P(LAS2+6,'squeak_1',-10,.9,-.1,cut=5);tok(LAS2+7,-11,-.4)
    for i,f in enumerate(ALT): p_=.4 if i%2==0 else -.4;P(f,'squeak_%d'%(1+i%4),-9,.9+.06*i,p_*.4,cut=4);P(f,'switch_click_0%d'%(1+i%4),-8,1.,p_*.4);P(f+1,OG+'whoosh-3',-10,1.3+.05*i,p_,cut=6);P(f+1,OG+'paper-%d'%(1+i%5),-10,1.5,p_,cut=4);P(f+1,OG+'paper-4',-13,1.4,-p_,cut=5)
    P(BRK,'snap_rope_01',-1,.9,0);P(BRK,'twang_cable_03',-4,.8,0);P(BRK,IM+'impactMetal_heavy_002',-5,.9,0);P(BRK+2,'slide_whistle_up_01',-12,1.2,0,cut=16);bed('wheels_rattle_01',BRK+2,COUGH,-13,1.2,.1,.3,30);bed(OG+'wind-3',BRK,COUGH+4,-7,1.3,.1,.4,40);bed('whoosh_long_01',TOR,COUGH,-9,1.,.2,.4,36)
    [P(TOR+i*4.3,('casino-audio/chips-stack-2',IM+'impactGlass_light_000',IM+'impactWood_light_003',RP+'cloth3',OG+'pop-3')[i%5],-12-(i%3),1.+.1*(i%4),.8*math.sin(i*1.9),cut=8) for i in range(24)];[P(TOR+3+i*11,FS+'gasp-%d'%(1+i%3),-15,1.4+.1*(i%3),.6*(-1)**i,cut=8) for i in range(3)];P(KITE-2,OG+'whoosh-2',-4,.9,0,cut=18)
    for f in(TUG1,TUG2): P(f,'twang_string_01',-7,1.3,-.2);P(f,'twang_string_01',-7,1.6,.2);P(f+2,OG+'pop-2',-14,1.3,0,cut=3)
    [P(SWEETS+3+i*1.6,OG+'pop-%d'%(1+i%5),-9,1.1+.05*i,(-.5,.5,-.1,.1)[i%4],cut=3) for i in range(14)];snip(TOR,SWEETS,-15,6);P(COUGH,'steam_puff_01',-11,.8,0,cut=10);P(COUGH,'vacuum_off_01',-11,1.2,0,cut=26);P(COUGH+6,'slide_whistle_down_01',-13,1.2,0,cut=14)
    P(LANDT,IM+'impactSoft_heavy_003',0,.9,-.4);P(LANDT,RP+'creak2',-9,1.2,-.4,cut=9);P(LANDT+2,IM+'impactSoft_heavy_001',-1,1.1,.5);P(LANDT,IM+'impactGlass_medium_002',-7,1.2,0);[P(LANDT+i*2,RP+'cloth%d'%(1+i%4),-8,.9+.1*i,.3,cut=5) for i in range(4)];P(LANDT+7,OG+'paper-3',-11,1.3,.4,cut=5);P(LCURL,IM+'impactSoft_medium_001',-17,1.9,-.1);[P(LANDT+14+i*24,OG+'clock_tick-%d'%(1+i%2),-21,1.,-.5,cut=4) for i in range(9)]
    # what's that on my head
    P(UNC-2,RP+'cloth3',-7,1.1,-.2,cut=8);P(UNC,'cork_02',-8,.9,-.2);P(UNC+1,'boing_ruler_01',-12,1.4,-.2,cut=12);P(SEEE,OG+'whoosh-4',-15,1.1,0);P(SEEE+3,FS+'gasp-2',-13,.8,-.1,cut=9);P(INNO-3,'gulp_02',-13,1.4,.5) if 0 else None;P(INNO+8,'gulp_03',-12,1.4,-.4);P(SEEH,FS+'gasp-2',-9,.75,-.2,cut=10);P(TOUCH+4,RP+'cloth1',-16,1.5,-.2,cut=6);[P(TOUCH+4+i*4,OG+'squish-%d'%(1+i),-21,1.8,-.2,cut=3) for i in range(3)];P(JOY,OG+'clap-1',-9,1.,-.2,cut=5);P(JOY+1,FS+'tambourine-3',-8,1.,-.2);P(PROF1,OG+'whoosh-3',-10,1.2,-.3,cut=7);P(PROF1+4,OG+'ding-2',-16,1.6,-.3);P(PROF2,OG+'whoosh-3',-10,1.3,-.1,cut=7);P(PROF2+4,OG+'ding-2',-16,1.9,-.1);P(WHIP,OG+'whoosh-3',-8,1.,-.2,cut=8);P(WHIP+3,FS+'tambourine-5',-7,1.,-.2)
    P(LASTF+4,'squeak_2',-24,.8,0,cut=6);P(PUFF2-8,OG+'whoosh-1',-14,.7,0,cut=22);P(PUFF2-8,OG+'paper-1',-17,1.6,0,cut=6);tok(PUFF2,-12,.2);tok(PUFF2+3,-13,-.2);P(BURP,FS+'burp-2',-7,1.25,-.2);P(BURP+7,FS+'burp-3',-4,.95,.2);P(BURP+7,IM+'impactGlass_light_001',-15,1.6,0);back(FLOP,-10,.2);back(FLOP+3,-11,-.2);P(END-14,OG+'pop-1',-16,1.1,0,cut=3)
    c=[0,UPC,ENT,SEEJ1,HOT,CUT_R,CUT_L,GLO-8,RA1,NOSE_,GOL,GOR,ZST,FLY,PW,FR-4,TRN,TIDY,GRL,ALT[0],BRK,KITE,COUGH,LANDT,UNC,MIRR,JOY,LASTF,END];lv=[-23,-25,-23,-22,-26,-21,-21,-24,-19,-22,-21,-21,-21,-21,-21,-20,-27,-25,-20,-18,-18,-18,-24,-30,-25,-24,-17,-24];nm='cut curl towels jar hot right left eyes race noon fold wake reach plane hair foam freeze tidy ropes tug whirl waltz cough land wig mirror proud burp'.split()
    k.fx*=1.42;k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
