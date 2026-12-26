"""snd_p9.py: Pump 9, The Bulb. A lazy tune that stops whenever the lamp does. python3 snd_p9.py mx"""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon','/home/claude/show/pump']
from snd_kit import *
from p9_1 import *
LSC=L;SSC=S;N0=NN0=N;N=END;FS='freesound/';IF='interface-sounds/';SF='sci-fi-sounds/'
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k):
    if p=='r': return p
    m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
LZ='E4 r G4 A4 r B4 A4 G4 E4 r r D4 E4 r r r E4 r G4 A4 r D5 B4 A4 G4 r E4 r D4 r E4 r'.split()
LB=('E2','B2','A2','B2','E2','D2','A2','B2');LC=('E3 G3 B3 D4','A3 C#4 E4 G4','E3 G3 B3 D4','D3 F#3 A3 B3')
def music():
    b=Band('p9',N);n,seq,ch=b.n,b.seq,b.ch
    def lazy(a,e,on,s=5.,k=0,lead='whs',v=74,full=False,j=0):
        """it only goes on while the light does"""
        t=float(a)
        while t<e-1:
            if on(int(t)):
                q=j%32;p=LZ[q];L_=1
                while LZ[(q+L_)%32]=='r' and L_<4: L_+=1
                if p!='r': n(lead,t,s*L_*.85,up(p,k+(12 if lead in('whs','oca') else 0)),v);full and n('eg',t,s*L_*.8,up(p,k),v-14)
                q%4==0 and n('ub',t,s*3.4,up(LB[(q//4)%8],k),84);q%4==2 and n('ub',t+s*.6,s,up(LB[(q//4)%8],k),62);q%8==4 and ch('sg',t,s*3.,' '.join(up(x,k) for x in LC[(q//8)%4].split()),56);n('jh',t,2,0,(46,26,38,30)[q%4]);q%8==0 and n('jk',t,2,0,66);q%8==4 and n('js',t,2,0,48);j+=1
            t+=s
        return j
    def hit(f,ps='E2 B2 E3 G#3 B3',v=108,d=8): ch('bs',f,d,ps,v);n('bd',f,6,0,108);n('jc',f,20,0,72)
    def boss_(f,v=62,i='bn',u=5.): [n(i,f+k*u,u*.8,p,v+k*3) for k,p in enumerate(('B2','B2','F3'))];n('clv',f+u*4,2,0,54);n('clv',f+u*5.4,2,0,44)
    j=lazy(2,SEE,lampon);n('cui',SEE,5,0,70);boss_(C+7,72);seq('oca',PNT,1.5,'E4 G4 B4 E5',58,2.);ch('rh',UP+2,12,'E3 G3 C#4 F#4',58);n('pz',LKM,4,'B3',56);n('pz',LKM+4,4,'A#3',56);n('tbf',SIGHC,10,'E3',62)
    # the last one
    seq('rh',D,4,'C3+G3 E4 G4 C5 D5 G4 E4',62,8.);n('tri',GLINT,12,0,70);n('cel',GLINT,12,'G6',66);n('cel',GLINT+3,10,'C7',60)
    ch('tr',E_,SLP-E_,'E4 A4',40);[n('pz',E_+i*6,4,p,54) for i,p in enumerate(('E3','F3','F#3','G3'))];[n('xy',SLP+i*1.2,1.2,('C5','C#5')[i%2],64) for i in range(5)];n('vn',DROP,CATCH-DROP-1,'E6',52);seq('hp',DROP,2.,'B5 G5 E5 C5 A4 F4 D4 B3 G3 E3',62,8.);ch('ch',DROP,CATCH-DROP,'E4 G4 C5',60);n('bd',CATCH,6,0,100);ch('sl',HUGC,F_-HUGC+6,'C3 G3 E4 C5',62);n('vn',HUGC+1,12,'G5',60)
    # yes!
    ch('egd',HI5+2,8,'C3 G3 C4 E4',88);ch('tp',HI5+2,5,'E4 G4 C5',86);hit(HI5+2,'C2 G2 C3 E3 G3',100,6);n('pz',LOOKD+2,4,'E3',50);n('pz',LOOKD+7,4,'D#3',50);boss_(SNL,74)
    [n('clv',G+i*6,2,0,50 if i%2 else 62) for i in range(9)];n('cb',G,EYU-G,'E2',50);[n('pz',f,4,p,60) for f,p in((EYL,'G3'),(EYR,'G#3'),(EYU,'A3'))];ch('ch',EYU+2,H_-EYU,'E4 B4 E5',58)
    # the same thing
    ch('sl',H_,GR1-H_,'E3 B3 F#4 B4',56);n('tub',MATCH,18,'E5',70);n('cel',MATCH,16,'E6',76);n('cel',MATCH+3,14,'B6',70);seq('sax',GR1+3,3,'E3 G3 A3',74,3.);seq('tb',GR2+2,3,'E2 G2 A2',70,3.);ch('egd',BUMPF,9,'E2 B2 E3 G#3',92);hit(BUMPF,'E2 B2 E3',92,5)
    # up
    s=2.6;t=I_;i=0
    while t<J-2:
        k=((t-I_)//23)*2;c='E2 B2 E3 G#3 B3 E4 G#4 B4'.split();n('rh',t,s*1.6,up(c[(0,2,4,6,7,6,4,2)[i%8]],int(k)+12),70);i%2==0 and n('ub',t,s*1.8,up('E2',int(k)),84);i%4==0 and n('jk',t,2,0,84);i%8==4 and n('js',t,2,0,74);n('jh',t,1.5,0,40);i%8==0 and ch('egd',t,s*7,up('E2',int(k))+' '+up('B2',int(k)),66);t+=s;i+=1
    [n('whs',I_+f,8,p,72) for f,p in((2,'E5'),(12,'G#5'),(24,'F#5'),(34,'A#5'),(48,'G#5'),(58,'C6'),(70,'A#5'),(80,'D6'))]
    # quiet up there
    ch('ch',J,TW1-J,'C4 G4 D5',52);n('cb',J,POP-J,'C2',48);[ch('sl',f,14,p,56+i*5) for i,(f,p) in enumerate(((TW1,'C#3 G#3 E4 B4'),(TW2,'D3 A3 F4 C5'),(TW3,'D#3 A#3 F#4 C#5')))];n('kal',POP+2,20,'G6',56);[n('xy',WOB+i*2.2,2,p,56) for i,p in enumerate(('E5','D#5','E5','D#5','E5','D#5','E5'))]
    # meanwhile
    n('hn',K1,WOFF-K1,'E3',58);n('hn',K1+6,WOFF-K1-6,'B3',54);n('pz',WOFF+12,4,'A#2',52)
    for i in range(int((SOFF-K2)/2.)): t=K2+i*2.;n('eg',t,1.8,('E4','E4','F4','E4','G#4','E4','F4','E4')[i%8],84);i%2==0 and n('jk',t,1.5,0,80);i%4==2 and n('js',t,1.5,0,76);i%4==0 and n('ub',t,3,'E2',80)
    seq('xy',SOFF+11,1.2,'E6 D6 C6 B5 A5 G5 F5',58,1.2);n('tu',SOFF+18,4,'E2',70)
    [(n('tp',K3+f,d,p,88),n('hn',K3+f,d,up(p,-5),78)) for f,d,p in((0,3,'G4'),(4,3,'C5'),(8,7,'E5'))];n('tim',K3,14,'C3',70);n('tbf',AOFF+8,8,'E3',60);ch('sl',AOFF+14,LSC-AOFF-14,'E3 C4 A4',46)
    # as it should be
    PC=('G2 D3 G3 B3','D2 A2 D3 F#3','E2 B2 E3 G3','C2 G2 C3 E3')
    for i in range(int((TREM-LSC)/10)):
        t=LSC+i*10.;c=PC[i%4];ch('egd',t,9.5,c,86 if t<SITL else 60);n('ub',t,9,c.split()[0],90);n('jk',t,2,0,96);n('js',t+5,2,0,90);[n('jh',t+u*2.5,1.5,0,54) for u in range(4)];i==0 and n('jc',t,24,0,100);ch('ch',t,9.8,' '.join(up(x,12) for x in c.split()[1:]),54)
    [n('sax',LSC+f,d,p,94) for f,d,p in((0,6,'B4'),(7,3,'D5'),(10,8,'A4'),(20,6,'G4'),(27,3,'B4'),(30,9,'E5'),(40,6,'D5'),(47,3,'B4'),(50,14,'G4'))]
    # somebody misses it
    n('dig',TREM,RISE-TREM+30,'E2',70);n('cb',TREM,N0-TREM,'E2',72);n('tim',RISE,30,'E2',66);n('scr',RISE+6,24,0,70);ch('ch',RISE,EYES-RISE,'E3 B3 F4',70);n('gong',EYES,60,0,96);ch('bs',EYES,16,'E1 E2 B2 F3 A#3',92);[n('tub',EYES+i*4,20,p,70) for i,p in enumerate(('E4','A#4'))]
    ch('ch',N0,LOOKK-N0,'E4 B4 F5',64);ch('tr',N0,O-N0,'E3 F3',52);ch('bs',LOOKK,10,'E1 E2 F2 B2',90);n('cb',LOOKK,O-LOOKK,'E2',70)
    [n('pz',PT1+i*3,3,p,68) for i,p in enumerate(('E4','D#4','E4','D#4'))];[n('pz',PT2+i*3,3,p,70) for i,p in enumerate(('B3','A#3'))];n('flx',GONE,8,0,70);n('cui',GONE+1,4,0,74);n('bn',GONE+5,5,'B2',52)
    ch('tr',GLOW,PUSH-GLOW,'E4 F4 B4',66);ch('ch',GLOW,PUSH-GLOW+6,'E3 B3 E4 G#4',72);n('scr',GLOW,PUSH-GLOW,0,70);n('gong',GLOW+4,40,0,70);ch('tr',PUSH,Q-PUSH,'E3 F3',38);seq('cel',LAMPUP,4,'E5 G5 A5 B5',60,10.)
    # oh
    ch('rh',Q,14,'C3 G3 E4 B4',62);ch('rh',TAKE,14,'A2 E3 C4 G4',62);n('kal',TAKE+4,10,'E5',56);n('cl',EAR,6,'G#3',50);[n('mar',RATT+i*2,2,('E5','G5')[i%2],52) for i in range(5)];n('bn',SHRUG,4,'E3',62);n('bn',SHRUG+5,6,'A2',60);seq('hp',SCREW-6,1.6,'C4 E4 G4 B4 D5 G5 B5',58,10.);n('tub',LIT,24,'G5',66);n('cel',LIT,20,'B6',80);ch('sl',LIT,R_-LIT,'C3 G3 E4 B4',60)
    ch('sl',R_,SSC-R_,'A2 E3',36);ch('rh',SSC,14,'G3 B3 D4 F#4',64);seq('whs',SSC+2,3,'B5 D6',64,3.);[n('cel',STAR+6+k*5,5,p,76) for k,p in enumerate(('B4','B4','F5'))];[n('bn',STAR+6+k*5,4,p,56) for k,p in enumerate(('B2','B2','F3'))];n('clv',STAR+26,2,0,50);n('tbf',DROOP,14,'E3',72);n('tu',DROOP+6,8,'E2',56)
    # an evening like any other
    lazy(T0,GRAB-1,lambda t:flick(t)>.5,5.,0,'whs',74,True);ch('tr',MOTH,GRAB-MOTH,'E3 F3',40);n('dig',MOTH,GRAB-MOTH,'E2',56);hit(GRAB,'E1 E2 B2 F3',104,8);seq('xy',GRAB+3,1.2,'E5 G5 B5 D6 E6 G6',56,1.2);boss_(BOSS+2,76);ch('pz',DK-3,6,'E3 G#3 B3 E4',74);n('ub',DK-3,8,'E2',84);b.save()
def mix():
    k=Kit('p9',N);P=k.P;pn=lambda x:max(-.8,min(.8,(x-960.)/960.))
    def bed(nm,a,b,db,r=1.,fi=.3,fo=.4,seg=70,pan=0.):
        f=a
        while f<b: L_=min(seg+14,b-f+6);P(f,nm,db,r,pan,cut=L_,fi=(fi if f==a else .3),fo=(fo if f+L_>=b else .5));f+=seg
    out=((A,D),(E_,H_),(GR1,I_),(LSC,TREM),(T0,DK))
    for a,b in out: bed(OG+'crickets-3',a,b,-34,1.,.1,.1);bed(OG+'wind-1',a,b,-36,.8,.1,.1)
    zz=lambda f,g=-14:(P(f,OG+'electric-1',g,1.7,-.1,cut=3),P(f,'spark_1',g-3,1.5,-.1,cut=3))
    for f,x in FL[1:-1]: zz(f,-13);x and P(f+2,IF+'click_002',-20,1.,-.1)
    bed(OG+'electric-1',A,E_-22,-37,.6,.1,.1);P(20,OG+'whoosh-4',-23,.7,-.7);[P(20+i*7.2,OG+'leaves-%d'%(1+i%5),-20,1.4,-.7+.13*i,cut=5) for i in range(11)]
    for f in range(B,SEE):
        lampon(f) and (chewp(f)%10==3) and P(f,'crunch_0%d'%(1+(f//10)%6),-17,1.3 if (f//10)%2 else 1.,.1,cut=5);lampon(f) and chewp(f)%20==1 and P(f,OG+'plastic-%d'%(1+(f//20)%4),-22,1.4,.1,cut=4)
    P(SEE,RP+'cloth2',-20,1.3,.1,cut=4);P(C+6,'squeak_2',-24,.8,-.3,cut=4);[P(C+12+i*12,OG+'clock_tick-2',-20,1.1,-.3,cut=3) for i in range(5)];P(PNT,'rubber_stretch_01',-18,1.6,-.3,cut=6);zz(UP+2,-15);zz(UP+9,-17);P(SIGHC,OG+'breath-1',-17,.8,-.1,cut=10);P(SIGHC+2,OG+'breath-1',-19,1.,.2,cut=10)
    P(D,IM+'impactSoft_medium_001',-12,.8);P(D+2,RP+'bookOpen',-14,.7,0);[P(LIFT+i*3,OG+'paper-%d'%(1+i),-20,1.2) for i in range(3)];P(LIFT+4,IM+'impactGlass_light_001',-22,1.,0);P(GLINT,OG+'ding-2',-20,1.6,0,cut=12)
    [P(E_+i*6,IM+'impactWood_light_00%d'%i,-19,1.,-.2) for i in range(4)];[P(E_+i*20,OG+'electric-1',-25,1.7,-.6,cut=3) for i in range(3)];P(SLP,'squeak_3',-15,1.5,0,cut=5);P(DROP,'whistle_fall_01',-13,1.1,.1,cut=22);P(DROP+4,FS+'gasp-2',-18,.8,.2,cut=9);P(CATCH-9,OG+'whoosh-3',-12,1.,.2);P(CATCH,'body_fall_02',-6,1.,.2);P(CATCH+1,'skid_1',-17,.8,.3,cut=7);P(CATCH,IM+'impactGlass_light_002',-20,.8,.2);P(HUGC+3,OG+'breath-1',-17,1.,.1,cut=10)
    P(HI5-2,OG+'whoosh-3',-15,1.3);P(HI5+3,OG+'slap-1',-6,1.,0,cut=6);P(HI5+3,OG+'clap-1',-8,1.1);P(SMASH,OG+'dishes-2',-5,1.,.1,cut=20);P(SMASH,IM+'impactGlass_heavy_001',-4,1.,.1);P(SMASH+1,IM+'impactGlass_medium_002',-8,1.2,.15);[P(SMASH+6+i*3,IM+'impactGlass_light_00%d'%(i%5),-18-i*2,1.3,.2) for i in range(5)];[P(SNL+4+i*6,OG+'clock_tick-2',-15,1.1,.4,cut=3) for i in range(int((H_-SNL)/6))];[P(f,OG+'whoosh-5',-26,2.,0,cut=3) for f in(EYL,EYR,EYU)];[P(G+4+i*9,'gulp_%d'%(1+i),-19,1.2,(-.2,.1)[i%2],cut=5) for i in range(2)]
    P(MATCH,IF+'confirmation_001' if 0 else OG+'chime-2',-18,1.2,0,cut=16);P(BUMPF+3,IM+'impactPunch_medium_001',-9,1.,0);P(BUMPF+3,'spark_1',-16,1.2,0,cut=4)
    # up
    for i in range(int((J-I_)/8)): f=I_+i*8;P(f,IM+'impactWood_light_00%d'%(i%5),-16,1.+.1*(i%2),-.1+.2*(i%2));i%2 and P(f+2,OG+'breath-2',-24,1.4,0,cut=5)
    bed(OG+'wind-2',I_,I_+60,-20,1.,.2,.5);P(PL-8,OG+'airplane-1',-9,1.3,0,cut=40);P(I_+28,FS+'owl-1',-18,1.4,.4,cut=14);P(I_+36,OG+'wing_flap-1',-18,1.3,.4,cut=8);[P(SAT-6+i*5,IF+'glitch_001' if 0 else 'spark_2',-22,2.+.2*(i%2),.5-.2*i,cut=2) for i in range(5)];[P(I_+20+i*30,'munch_01',-23,1.3,0,cut=5) for i in range(3)]
    for f,r in((TW1,.7),(TW2,.8),(TW3,.92)): P(f,'squeak_4',-8,r,0,cut=9);P(f,'balloon_squeak',-13,r*1.1,0,cut=9);P(f+7,IM+'impactMetal_light_001',-16,.7,0,cut=4)
    P(POP,'pop_balloon_01',-10,.55,0);P(POP,'suck_pop_01',-4,.5,0);P(POP+1,SF+'lowFrequency_explosion_000',-11,.8,0,cut=22);P(WOB,RP+'creak2',-14,1.1,0,cut=18);P(WOB+12,OG+'whoosh-1',-10,.8,.2,cut=10)
    # meanwhile
    bed(OG+'crickets-1',K1,K2,-33,.9);P(K1+3,OG+'../freesound/wolf_howl-1' if 0 else FS+'wolf_howl-1',-7,1.,-.2,cut=WOFF-K1-3,fo=.03);P(WOFF,IF+'switch_002' if 0 else IF+'click_003',-9,.7);P(WOFF+13,OG+'breath-2',-17,1.,-.2,cut=5);bed(OG+'ocean_wave-1',K2,SOFF+4,-10,1.2,.05,.05,30);P(SOFF,IF+'click_003',-9,.7);P(SOFF+3,OG+'splash-1',-6,.6,0);P(SOFF+3,'slide_down_real',-14,.8,0,cut=9);P(SOFF+18,'body_fall_03',-7,1.,.1);P(SOFF+18,IM+'impactPlank_medium_001',-9,.9,.1);P(SOFF+24,'squeak_2',-22,1.2,.1,cut=4)
    [P(K3+2+i*5,IM+'footstep_snow_00%d'%i,-15,.7,-.1) for i in range(3)];bed(OG+'breath-1',K3,LSC,-24,.6,.1,.1,24);P(AOFF,IF+'click_003',-8,.7);P(AOFF,'pop_2',-9,.6);P(AOFF+7,FS+'gasp-1',-15,.8,0,cut=8);P(AOFF+14,OG+'whoosh-4',-20,.6,.1)
    # good
    bed(OG+'electric-1',LSC,TREM,-32,.5,.2,.1);P(LSC,OG+'magic-2',-12,.7,-.1,cut=20);P(SHD-6,OG+'whoosh-3',-17,1.5,-.3);P(SHD,IF+'click_001',-14,1.,-.3);P(NODB+2,OG+'ding-1',-17,1.2,-.3,cut=8);[P(SITL+4+i*10,'crunch_0%d'%(1+i%6),-18,1.3 if i%2 else 1.,.1,cut=5) for i in range(4)]
    bed('rumble_01',TREM,NN0,-6,.6,.4,.5,40);bed('rumble_2',TREM+4,EYES,-9,.5,.4,.3,40);[P(TREM+i*3,OG+'dishes-%d'%(1+i%4),-22,1.4,.2,cut=4) for i in range(6)];P(EYES,OG+'ground_slam-2',-6,.6);P(EYES+15,OG+'ground_slam-4',-5,.7,-.2);P(EYES+15,IM+'impactWood_heavy_001',-6,.6,-.2);bed(OG+'wind-3',NN0,O,-19,.6,.2,.2);P(LOOKK,OG+'breath-3',-9,.45,0,cut=16)
    bed('rumble_01',O,Q,-17,.7,.1,.3,40);[P(O+2+i*3,'teeth_%d'%(1+i%4),-15,1.2,.1,cut=3) for i in range(int((Q-O)/3))];P(PT1,OG+'whoosh-3',-16,1.6);P(PT2,OG+'whoosh-3',-15,1.4,-.2);P(PT2+4,'pop_1',-15,1.4,-.4);P(GONE,OG+'wind-1',-18,1.6,-.3,cut=10)
    bed(OG+'wind-4',GLOW,Q,-10,1.1,.4,.3);bed(SF+'forceField_001' if 0 else OG+'electric-1',GLOW+4,Q,-20,.5,.3,.3,30);P(GLOW,OG+'portal-1',-10,.7,-.3,cut=30);P(PUSH,'squeak_1',-22,.9,.2,cut=4);P(LAMPUP,OG+'whoosh-4',-16,1.2,.2)
    for f in range(PUSH,EAR): (f//11)%2==1 and f%11==0 and zz(f,-15)
    P(TAKE,IM+'impactGlass_light_000',-14,.9,.4);P(TAKE+4,OG+'whoosh-5',-14,.6,.2);[P(RATT+i*2,IM+'impactGlass_light_00%d'%(i%5),-13,1.5+.1*(i%2),.2,cut=3) for i in range(5)];P(RATT,RP+'metalPot3',-22,2.,.2,cut=9);P(SHRUG,OG+'breath-2',-12,.5,0,cut=10);P(SCREW-8,OG+'whoosh-4',-13,.6,.4);[P(f,'squeak_4',-12,1.3+.15*i,.6,cut=5) for i,f in enumerate((SCREW+2,SCREW+9))];P(LIT,IF+'click_003',-10,1.1,.6);zz(LIT,-13)
    bed(OG+'crickets-1',R_,SSC,-31,.9)
    for i,(f,x) in enumerate(FLK):
        if R_<=f<SSC: P(f,OG+'electric-1',-18,1.7,.4,cut=3);x>.5 and P(f,FS+'wolf_howl-1',-7,1.+.02*(i%3),-.2,cut=11,fo=.03)
        elif SSC<=f<DK: P(f,OG+'electric-1',-21,1.7,.6,cut=3)
    [P(DUST+i*5,IM+'impactSoft_heavy_00%d'%i,-7,.6,-.1) for i in range(3)];[P(STAR+i*9,OG+'clock_tick-2',-15,.7,.3,cut=4) for i in range(4)];P(STAR+2,OG+'magic-3',-15,1.3,.3,cut=14);P(DROOP,OG+'breath-1',-7,.45,-.2,cut=20)
    for f in range(T0,GRAB): flick(f)>.5 and (f-T0)%13==3 and P(f,'crunch_0%d'%(1+(f//13)%6),(-19,-19,-9)[(f//13)%3],(1.3,1.,.5)[(f//13)%3],(.3,.4,-.3)[(f//13)%3],cut=7)
    [P(MOTH+4+i*3.5,OG+'wing_flap-%d'%(1+i%2),-14+min(8,i*.9),.55,.6-.06*i,cut=6) for i in range(13)];P(GRAB,'pop_3',-8,.7,0);P(GRAB,OG+'whoosh-2',-6,.8,0);[P(GRAB+3+i*3.5,OG+'wing_flap-%d'%(1+i%2),-9-i*2,.6,-.1*i,cut=6) for i in range(6)];P(DARK,IF+'click_003',-10,.6,0);P(BOSS,'squeak_2',-22,.8,-.2,cut=4);[P(BOSS+6+i*8,OG+'clock_tick-2',-14,1.1,-.2,cut=3) for i in range(2)];P(BOSS+6,'rubber_stretch_01',-19,1.6,-.2,cut=6)
    c=[0,SEE,D,E_,DROP,HUGC,HI5,LOOKD,H_,I_,J,POP,K1,K2,K3,AOFF+4,LSC,SITL,TREM,RISE,EYES,NN0,O,GLOW,PUSH,Q,SCREW,R_,SSC,STAR,T0,MOTH,GRAB+10,END];nm='lazy boss box ladder fall hug yes oops same up moon pop wolf surf flag float light sit shake rise eyes look point glow idea she screw howl dust star again moth empty'.split();lv=[-21,-24,-23,-25,-21,-22,-18,-26,-22,-18,-22,-27,-22,-18.5,-18,-26,-16.5,-20,-24,-19,-16.5,-20,-22,-17,-24,-22.5,-22,-30,-22,-22,-20.5,-20,-23]
    assert len(nm)==len(lv)==len(c)-1,(len(nm),len(lv),len(c));k.fx*=2.1;k.out([(nm[i],c[i+1]-c[i],lv[i]) for i in range(len(lv))],.8)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
