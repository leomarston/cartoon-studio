"""snd2.py: score and sounds for the first act of "One Biscuit". Frames, 24 a second. python3 snd2.py mx
The race's own sounds are the ones in chase_sound.py, moved to where the race is now."""
import sys,os,subprocess,glob,re;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/flat','/home/claude/show/audio']
E='/home/claude/test/'
SH=[('a',92),('b',126),('s1',150),('d',46),('g',284),('s3',96),('s4',46),('s5',238)]
O={};o=0
for k_,q_ in SH: O[k_]=o;o+=q_
N=o
def music():
    from snd2d import Cue,save_music
    c=Cue('act1',N/24.);n=lambda i,f,d,p,v=90:c.n(i,f/24.,d/24.,p,int(max(1,min(126,v))))
    def seq(i,f0,st,notes,v=90,d=None,dv=0):
        for k,p in enumerate(notes.split()):
            if p!='r': [n(i,f0+k*st,(d or st*.9),q,v+dv*k) for q in p.split('+')]
    ch=lambda i,f,d,ps,v:[n(i,f,d,p,v) for p in ps.split()]
    b=O['a'];n('ub',b+4,18,'A1',62);n('ub',b+26,4,'E2',48);n('ub',b+31,14,'D2',56);ch('rh',b+4,34,'G3 C4 E4',28);n('jh',b+52,2,1,28);n('ub',b+62,5,'A2',56);n('ub',b+69,5,'C3',60);n('ub',b+76,12,'Eb3',66)
    b=O['b']
    for f,p in((0,'A1'),(10,'C2'),(16,'D2'),(27,'E2'),(33,'G2'),(43,'A2'),(50,'C3'),(62,'B2'),(68,'G2'),(74,'E2'),(84,'F2'),(89,'F#2')): n('ub',b+f,6,p,76);n('jr',b+f,3,0,32);n('pzb',b+f,4,p,50)
    ch('rh',b+95,16,'F#3 C4 E4',44);[n('js',b+106+q*.8,1,2,34+4*q) for q in range(12)]
    b=O['s1'];n('jc',b+13,14,0,62);n('jk',b+13,3,0,80);n('ub',b+13,8,'E2',84);n('ub',b+28,6,'B1',74);[n('jh',b+30+q*2.2,1.5,q%3,30+1.3*q) for q in range(15)];n('ub',b+68,14,'A1',58)
    seq('sg',b+84,5.5,'E3 r G3 E3 r r',74,16);n('oca',b+100,16,'B4',40);seq('sg',b+116,5.5,'E3 r A3 E3 r G3',80,16);n('oca',b+128,18,'D5',44)
    b=O['d'];ch('pno',b+5,10,'E1 E2',84);ch('pno',b+13,12,'G1 G2',88);ch('pno',b+22,20,'Bb1 Bb2 E2',94);n('tim',b+22,20,'E2',56);n('sg',b+36,10,'E3',70)
    b=O['g'];n('ub',b+12,8,'E2',66);[n('jlt',b+14+q*1.,1,q%2,40+6*q) for q in range(12)];n('jc',b+33,20,0,112);n('jk',b+33,4,0,120);ch('bs',b+33,6,'E2 B2 E3 G3',108)
    # she has it: a very small victory march, one hop is nine pictures
    for k,(p,q) in enumerate((('B5 E6 G6','E2'),('F#6 E6 D6','B1'),('E6 G6 B6','E2'),)): f=b+51+k*9;seq('pic',f,3,p,66,2.6);n('tu',f,4,q,76);n('sn',f,1.5,0,46);n('sn',f+4.5,1.5,1,38)
    ch('tr',b+66,13,'E3 F3',46);n('bn',b+64,6,'Bb1',80);n('bn',b+70,8,'A1',84)
    n('jc',b+82,8,0,100);n('jk',b+82,3,0,118);ch('egd',b+82,6,'E2 B2 E3',102);n('ub',b+90,8,'Eb2',62)
    T=8.;R0=b+104
    for k in range(9):
        f=R0+k*T;n('jk',f,2,k%2,112);n('jh',f,2,0,70);n('jh',f+4,2,1,60);k%2 and n('js',f,3,0,108);n('jk',f+6,2,0,84)
        for u,p in zip((0,2.7,4,6.7),(('E2','E2','G2','A2') if k%2==0 else ('E2','E2','Bb2','A2'))): n('ub',f+u,2.4,p,98);n('egd',f+u,2.0,p,80)
    ch('bs',b+104,9,'E3 G3 B3',90);ch('bs',b+123,9,'F3 Ab3 C4',90);ch('bs',b+145,9,'E3 G3 B3',94);seq('sax',b+130,2,'B3 C4 D4 F4 E4 r',84,2);ch('st',b+152,24,'E5 F5',58);[n('js',b+154+q*1.,1,1,28+4*q) for q in range(22)]
    n('jc',b+178,30,1,122);n('gong',b+178,20,0,70);n('jk',b+178,3,0,124)
    for k in range(8):
        f=b+182+k*T;n('jk',f,2,0,108);n('js',f+4,2,0,110);[n('jh',f+u,1.4,0,76) for u in(0,2,4,6)];n('jk',f+6,2,0,88);q=k%5
        seq('ub',f,2,('E2 G2 A2 Bb2','B2 A2 G2 E2','E2 G2 A2 Bb2','B2 D3 B2 A2','G2 F2 F#2 G2')[q],98,1.8);seq('egd',f,2,('E3 r G3 A3','Bb3 A3 r G3','E3 r G3 A3','Bb3 r B3 r','C4 B3 Bb3 A3')[q],84,1.7);seq('sax',f,2,('E4 G4 Bb4 A4','B4 r Bb4 A4','G4 E4 G4 Bb4','B4 D5 r E5','Eb5 D5 Db5 C5')[q],86-3*k,1.8)
    n('jc',b+247,3,0,60)
    # she goes on tiptoe, and so does the band
    for k,p in enumerate('E3 G3 F#3 A3 G3 Bb3 A3 C4 B3'.split()): n('pz',b+250+k*2.9 if 0 else b+206+k*6.5,3,p,70);n('xy',b+206+k*6.5,2,p.replace('3','5').replace('C4','C6'),40)
    n('ub',b+252,8,'A1',56);n('cl',b+262,5,'B4',60);n('cl',b+264,9,'E5',70);[n('js',b+270+q*1.,1,1,40+5*q) for q in range(14)]
    # the race: one step is five and a half pictures, one beat eleven
    B=11.;b=O['s3']
    for k in range(17):
        f=b+k*B
        if f>O['s5']+29: break
        n('jk',f,2,0,112);n('js',f+B/2,2,0,108);[n('jr' if k%8<4 else 'jh',f+u*B/4,2,0,66 if u%2==0 else 52) for u in range(4)];k%2 and n('jk',f+B*.75,2,0,86)
        r=('E2','E2','G2','G2','A2','A2','B2','Bb2')[k%8];o5={'E2':'B2','G2':'D3','A2':'E3','B2':'F#3','Bb2':'F3'}[r];n('ub',f,B*.45,r,100);n('ub',f+B/2,B*.45,o5,92);seq('eg',f,B/4,f'r {r.replace("2","3")}+{o5.replace("3","4") if "3" in o5 else o5.replace("2","3")} r {r.replace("2","3")}+{o5.replace("3","4") if "3" in o5 else o5.replace("2","3")}',78,B*.2)
    M=('E5 r G5 E5','B4 r D5 E5','G5 A5 r G5','B5 A5 G5 r','A5 r B5 C6','B5 A5 G5 E5','D5 E5 G5 B5','Bb5 B5 r r')
    for k in range(8): seq('sax',b+k*B,B/4,M[k].replace('5','4').replace('6','5'),90,B*.23);k%2==0 and seq('tp',b+k*B,B/4,M[k],60,B*.2)
    b4=O['s4'];[ch('st',b4+q*B,B*.95,a,70+9*q) for q,a in enumerate(('E4 G4 B4','F4 Ab4 C5','G4 Bb4 D5','Ab4 B4 Eb5'))];seq('tb',b4,B/2,'E3 F3 G3 Ab3 Bb3 B3 C4 D4',84,B*.4,4)
    b=O['s5'];n('jc',b+31,10,1,118);n('jk',b+31,3,0,124);ch('bs',b+31,3,'E2 Bb2 E3',110)
    n('ub',b+60,10,'A1',46);n('ub',b+72,8,'C2',50);n('jk',b+86,3,0,110);ch('bs',b+86,5,'B2 F3 A3',100);seq('fl',b+92,2,'E6 D6 C6 B5 A5 G5 F5',62,1.8);n('jk',b+99,3,0,110);n('tu',b+107,5,'E2',90);n('tri',b+127,12,0,60);n('cel',b+127,10,'E6',50)
    n('cel',b+137,3,'B5',44);n('cel',b+149,8,'E6',56);seq('sg',b+158,5.5,'E3 r G3 E3 r A3 E3',84,14);[n('jlt',b+176+q*1.,1,q%2,34+5*q) for q in range(19)];n('jc',b+195,16,1,116);n('jk',b+195,3,0,120)
    for k in range(3): seq('ub',b+197+k*5,1.25,'E2 G2 A2 Bb2',96,1.1);n('js',b+199.5+k*5,2,0,104)
    n('ub',b+224,8,'E2',60)
    save_music(c,E+'act1_music.wav',tail=1.)
def mix():
    import numpy as np0
    src=open('/home/claude/show/ep1/mix_i.py').read();h=src[:src.index('P=put')+5].replace('N=1558','N=%d'%N);G=dict(__name__='h');exec(compile(h,'h','exec'),G);put,np,sf,SR,L,fx,room,bq=[G[k] for k in('put','np','sf','SR','L','fx','room','bq')]
    F1='/home/claude/show/sfx/first/';F2='/home/claude/show/sfx/';GS_='/home/claude/show/sfx/gse/package/public/sounds/';AL={}
    def P(f,nm,*a,**k):
        if nm not in AL:
            if '/' in nm:
                w='gse_'+nm.replace('../','').replace('/','_')
                if not os.path.exists(F1+w+'.wav'): subprocess.run(['ffmpeg','-v','error','-y','-i',GS_+nm.replace('../','').replace('freesound/opengameart','opengameart')+'.mp3','-ar','48000','-ac','1','-af','highpass=f=45',F1+w+'.wav'],check=True)
                AL[nm]=w
            else: AL[nm]=next((q for q in [nm]+sorted(x.split('/')[-1][:-4] for x in glob.glob(F1+'*.wav')+glob.glob(F2+'*.wav') if x.split('/')[-1].startswith(re.sub(r'_?\d+$','',nm))) if os.path.exists(F1+q+'.wav') or os.path.exists(F2+q+'.wav')),None)
            if AL[nm]!=nm and '/' not in nm: print('   ',nm,'->',AL[nm])
        if AL[nm]: put(f,AL[nm],*a,**k)
    # ---- the race, from chase_sound.py
    src=open('/home/claude/show/pen/chase_sound.py').read();x=src[src.index('R=random.Random(3)'):src.index('# ----------------------------------------------------- one small room')];bed=object();mp=[(0,150,O['s1']),(254,350,O['s3']),(350,396,O['s4']),(396,700,O['s5'])]
    def p(n,f,db=0.,rate=1.,pan=0.,cut=None,frm=0.,fade=.02,env=None,to=None):
        if to is not None or 'burp-1' in n: return
        for a,b,o_ in mp:
            if a-6<=f<b:
                e=None
                if env and cut: e=[(q*cut/8.,20*np.log10(max(.02,env[0]+(env[1]-env[0])*q/8.))*2) for q in range(9)]
                try: P(o_+f-a,n,db-1.5,rate,pan,cut=cut,at=frm,fo=max(.03,fade),env=e)
                except Exception as er: print('!',n,er)
                return
    import random;exec(compile(x,'race','exec'),dict(random=random,np=np,p=p,bed=bed,SR=SR,FPS=24.))
    R_='cloth_rustle_01';OG='opengameart/';IM='impact-sounds/';RP='rpg-audio/'
    crumb_=lambda f,g=0.,pan=0.,p=1.:(P(f,'switch_click_03',-9+g,1.5*p,pan,cut=1.5),P(f,'bonk_wood_06',-17+g,2.1*p,pan,cut=2))
    r_=random.Random(8)
    def foot_(f,g=0.,pan=0.,hi=False): P(f,IM+'footstep_carpet_00%d'%r_.randrange(5),-8+g,(1.5 if hi else .95)*r_.uniform(.94,1.06),pan);P(f,IM+'impactWood_light_00%d'%r_.randrange(5),-14+g,(1.7 if hi else 1.)*r_.uniform(.94,1.06),pan)
    # a: a clock, somebody's breath, a drop
    b=O['a'];[P(b+f,OG+('clock_tick-3','clock_tick-4')[i%2],-17,1.,-.5) for i,f in enumerate(range(3,64,12))];P(b+8,OG+'breath-2',-17,.7,-.3,cut=26,fi=.2,fo=.4,lp=1800);[P(b+f,'squeak_2',-30,1.5,.1,cut=3) for f in(6,17,28)]
    crumb_(b+31,3,.1);P(b+31,IM+'impactSoft_medium_001',-13,1.5,.1,cut=5);P(b+37,OG+'spring-3',-19,1.6,.1,cut=8);crumb_(b+47,4,-.3);P(b+47,IM+'impactTin_medium_002',-9,1.5,-.3,cut=6);P(b+52,R_,-15,1.2,-.3,cut=6);crumb_(b+62,3,.6);P(b+62,IM+'impactTin_medium_003',-15,1.1,.6,cut=5);P(b+64,RP+'cloth3',-14,.9,-.3);P(b+67,RP+'creak3',-12,1.3,.6,cut=8)
    # b
    b=O['b']
    for k,f in enumerate((0,10,16,27,33,43,50,62,68,74,84,89)): pn=(-.5,-.4,-.3,-.15,0,.25,.4,.2,0,-.2,-.1,0)[k];P(b+f,RP+('cloth1','cloth2','cloth3','cloth4')[k%4],-6,.75+.03*k,pn,cut=9);P(b+f,IM+'impactSoft_heavy_00%d'%(k%5),-9,.8+.03*k,pn,cut=6);P(b+f+1,OG+'spring-%d'%(1+k%5),-20,.7+.04*k,pn,cut=9,lp=2600)
    P(b+95,RP+'creak1',-6,.9,0,cut=11);P(b+106,RP+'creak2',-4,1.05,0,cut=11);[crumb_(b+f,-5,0,1.+.1*k) for k,f in enumerate((106,111,117))];P(b+111,OG+'pop-2',-14,1.2,-.3);P(b+114,'cloth_rip_01',1,1.05,0,cut=9);P(b+117,OG+'whoosh-4',-6,.9,0)
    # d
    b=O['d'];[(P(b+f,OG+'whoosh-4',-17,p,pn),P(b+f+3,IM+'footstep_carpet_00%d'%k,-6,.7,pn)) for k,(f,p,pn) in enumerate(((2,.8,-.6),(10,1.1,0.),(19,.6,.6)))];P(b+20,RP+'creak3',-12,.8,.6,cut=10);crumb_(b+34,1,.3);crumb_(b+39,-5,.35);P(b+26,OG+'heartbeat-1',-8,1.,0)
    # g
    b=O['g'];[P(b+f,'casino-audio/chips-handle-3',-15,.9,-.4,cut=4) for f in(1,6)];P(b+12,RP+'cloth3',-7,.9,-.4);P(b+13,RP+'creak1',-9,1.,-.4,cut=12);P(b+24,OG+'whoosh-4',-6,1.6,.4);P(b+26,OG+'whoosh-4',-3,1.,-.2);P(b+28,OG+'pop-2',-6,1.2,.2);P(b+29,OG+'spring-5',-9,1.2,.1)
    P(b+33,OG+'ground_slam-1',3,1.,0);P(b+33,IM+'impactSoft_heavy_000',1,1.,0);P(b+33,IM+'impactPlank_medium_001',-1,1.,0);P(b+34,'boing_ruler_01',-18,1.2,-.4,cut=10);P(b+38,OG+'whoosh-4',-14,1.9,0)
    P(b+48,IM+'impactSoft_medium_002',1,1.1,0);P(b+48,'squeak_toy_03',-10,.8,0,cut=6);P(b+48,OG+'breath-3',-8,.9,0,cut=8)
    for k,f in enumerate((55.5,65,74)): foot_(b+f,1,.0,True);P(b+f+2,'squeak_toy_05',-17,1.4+.1*k,0,cut=2.5)
    P(b+56,'wheels_rattle_02',-19,.9,.5,cut=8);P(b+62,RP+'creak1',-8,.7,.5,cut=12);P(b+66,'vacuum_on_02',-17,.8,.5,cut=12);P(b+75,OG+'pop-4',-14,1.4,0)
    P(b+81,RP+'doorClose_2',3,.8,.2);P(b+81.5,IM+'impactWood_heavy_002',3,.8,.2);P(b+82,OG+'twig_snap-1',-4,1.,.1);[P(b+f,OG+'wing_flap-2',-14,1.8,.1) for f in(85,89,93,97)];P(b+86,OG+'pop-1',-15,1.1,-.2)
    P(b+98,OG+'whoosh-4',-5,1.3,-.1);P(b+103,'rubber_stretch_01',-3,.9,0,cut=16,p2=1.3);P(b+104,'freesound/tire_skid-2',-14,1.5,-.4,cut=10);P(b+121,OG+'whoosh-4',-3,1.1,.2);P(b+123,'rubber_stretch_02',-4,1.1,.1,cut=15,p2=1.5);P(b+127,OG+'spring-2',-13,1.,-.2)
    P(b+143,OG+'whoosh-4',-3,1.,-.2);P(b+145,'rubber_stretch_03',-2,.9,-.1,cut=24,p2=1.9);P(b+146,'freesound/tire_skid-1',-14,1.3,-.4,cut=10);[P(b+150+q*2,'rubber_stretch_04',-12+.45*q,1.4+.06*q,0,cut=2.6) for q in range(13)];P(b+152,RP+'creak2',-12,1.3,0,cut=20)
    P(b+176,'twang_cable_03',0,1.2,0,cut=8);P(b+176,OG+'whoosh-4',-3,1.4,0);P(b+178,OG+'ground_slam-1',4,1.,0);P(b+178,'crash_metal_03',-7,1.2,0,cut=18);P(b+178,'boom_01',-2,1.,0,cut=14)
    L_=(IM+'impactPunch_medium_001','bonk_pan_03',OG+'slap-1',IM+'impactTin_medium_001','squeak_toy_02','crash_wood_02','bonk_coconut_02',IM+'impactPunch_heavy_002',OG+'spring-4','pots_03',OG+'slap-1',IM+'impactPlank_medium_002','bonk_wood_03','crash_plates_02','squeak_toy_07','bonk_pan_02',IM+'impactSoft_heavy_003',IM+'impactPunch_medium_003')
    for q in range(30): f=b+181+q*2.1;P(f,L_[(q*7)%18],(-7 if q%3 else -3)-.12*q,.9+.07*((q*5)%7),-.5+((q*7)%11)/14.,cut=6)
    P(b+184,'whistle_fall_01',-22,1.3,.3,cut=20)
    for k in range(9): foot_(b+206+k*6.5,-3,.1+.09*k,True)
    P(b+246,OG+'breath-2',-9,1.,-.1,cut=12);P(b+247,RP+'cloth1',-10,1.,-.2);P(b+249,'opengameart/clock_tick-3',-15,1.,-.5);P(b+260,'opengameart/clock_tick-4',-14,1.,-.5);P(b+262,RP+'creak3',-10,1.2,0,cut=8);P(b+263,OG+'pop-4',-11,1.,-.1);[foot_(b+266+q*2,-2,.6+.03*q,True) for q in range(6)];P(b+276,RP+'cloth3',-6,1.1,-.1)
    # the room
    from synth import IR;from scipy.signal import fftconvolve
    t=np.arange(L)/SR;R=np.random.RandomState(3);w=np.convolve(R.randn(L),np.ones(90)/90,'same');air=w*.009+.002*np.sin(2*np.pi*50*t)+.001*np.sin(2*np.pi*100*t);ir=IR[:int(.7*SR)]*np.linspace(1,0,int(.7*SR))[:,None];S=fx+np.stack([fftconvolve(room[:,k],ir[:,k])[:len(fx)] for k in(0,1)],1)*.5;S=S[:L] if len(S)>=L else np.vstack([S,np.zeros((L-len(S),2))]);S=S+air[:,None]
    m,mr=sf.read(E+'act1_music.wav',always_2d=True)
    if mr!=SR: import librosa;m=librosa.resample(m.T,orig_sr=mr,target_sr=SR,res_type='soxr_hq').T
    m=m[:L] if len(m)>=L else np.vstack([m,np.zeros((L-len(m),m.shape[1]))])
    rm=lambda v:20*np.log10(np.sqrt((v**2).mean())+1e-9);TG=dict(a=-32,b=-27,s1=-29,d=-25,g=-20,s3=-20,s4=-20,s5=-27);K=[]
    for nm,q_ in SH: q=slice(int(O[nm]/24*SR),int((O[nm]+q_)/24*SR));v=min(26.,TG[nm]-rm(m[q]));K+=[(O[nm]+.5,v),(O[nm]+q_-.5,v)]
    X=t*24;pk=np.convolve(np.abs(S).max(1),np.ones(240)/240,'same');S=S/np.maximum(1,pk/.42)[:,None];e=np.sqrt(np.convolve((S**2).mean(1),np.ones(2400)/2400,'same'));duck=1-.36*np.clip(e/.22,0,1);duck=np.convolve(duck,np.ones(1600)/1600,'same');M=m*(10**(np.interp(X,[k for k,_ in K],[v for _,v in K])/20)*duck)[:,None];x=S+M
    k=int((O['s5']+238)/24*SR);x[max(0,k-int(.25*SR)):k]*=np.linspace(1,0,k-max(0,k-int(.25*SR)))[:len(x[max(0,k-int(.25*SR)):k]),None]
    sf.write(E+'raw.wav',x,SR,subtype='FLOAT');o_=subprocess.run(['ffmpeg','-hide_banner','-i',E+'raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;lu=float(o_.split('I:')[-1].split('LUFS')[0])
    for nm,q_ in SH: q=slice(int(O[nm]/24*SR),int((O[nm]+q_)/24*SR));print(f'{nm:4s} fx {rm(S[q]):6.1f} music {rm(M[q]):6.1f} peak {np.abs(x[q]).max():.2f}')
    subprocess.run(['ffmpeg','-y','-v','error','-i',E+'raw.wav','-af','volume=%.2fdB,alimiter=limit=0.84:attack=3:release=80:level=false,aresample=48000'%(-16.-lu),E+'act1_mix.wav'],check=True);print('loudness raw',lu)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
