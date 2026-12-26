"""demo_ton3.py: the sound, third try, with a jury instead of guesses. Real pieces of music, about thirty recorded noises at their own speed, voices left alone.
python3 demo_ton3.py <silent film> <finished film> [stems]   FC= FilmCow Recorded SFX, CC= SoundSafari/CC0-1.0-Music (both not in this repository)"""
import sys,os,glob,subprocess,random,json,numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from orch import begrenz
from pedalboard import Pedalboard,HighpassFilter,LowpassFilter,PeakFilter,LowShelfFilter,HighShelfFilter,Compressor,Reverb,Gain,Delay,Convolution
SR=48000;FPS=24.;N=1392;TD='/home/claude/test/demo/';L=int((N/FPS+2)*SR);R=random.Random(6);FC=os.environ.get('FC','/home/claude/samp/filmcow')+'/';CC=os.environ.get('CC','/home/claude/samp/cc0')+'/'
bus={k:np.zeros((L,2),np.float32) for k in('wort','ton','luft','musik')};fx=lambda x,*pb:Pedalboard(list(pb))(np.atleast_2d(x.astype(np.float32)),SR)
def leg(b,x,f,db=0.,pan=0.):
    x=np.atleast_2d(x);x=x if x.shape[0]<3 else x.T;a=int(round(f/FPS*SR));o=max(0,-a);a=max(0,a);e=min(L,a+x.shape[1]-o);g=10**(db/20.)
    if e>a: bus[b][a:e,0]+=x[0][o:o+e-a]*g*min(1.,1-pan);bus[b][a:e,1]+=x[-1][o:o+e-a]*g*min(1.,1+pan)
def ende(x,s): k=min(x.shape[-1]//2,int(s*SR));x[...,-k:]*=np.linspace(1,0,k)**1.5;return x
# ---- noises
_q={};WELLE=0.
def hol(n):
    if n not in _q:
        F=glob.glob(FC+'*/'+glob.escape(n)+'.wav') or glob.glob('/home/claude/snd/x_game-sound-effects-0.2.6/package/public/sounds/'+n+'.mp3')
        if not F: raise SystemExit('no such sound: '+n)
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F[0],'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).T;x=Pedalboard([HighpassFilter(45),HighpassFilter(45)])(x,SR);m=np.abs(x).max(0);e=np.sqrt(np.convolve(m*m,np.ones(960)/960,'same'));on=int(np.argmax(e>.10*e.max()));x=x[:,max(0,on-int(.005*SR)):];e=np.sqrt(np.convolve(x.mean(0)**2,np.ones(4800)/4800,'same'));_q[n]=x*min(.12/(e.max()+1e-9),.50/(np.abs(x).max()+1e-9))
    return _q[n]
def t(n,f,db=0.,pan=0.,l=None,fo=.12,r=1.,raum=.06,ab=0.,fi=0.,b='ton',ferne=0.):
    """one noise, at its own speed (r only for small changes). l: pictures. raum: the street it happens in"""
    x=hol(n)[:,int(ab*SR):]
    if r!=1.: x=np.stack([np.interp(np.arange(0,x.shape[1]-1,r),np.arange(x.shape[1]),c) for c in x])
    if l:
        m=int(l/FPS*SR);x=np.tile(x,(1,int(np.ceil(m/x.shape[1]))))[:,:m] if b=='luft' else x[:,:m]
    x=ende(x.copy(),fo)
    if fi: k=min(x.shape[1]-1,int(fi*SR));x[:,:k]*=np.linspace(0,1,k)
    if ferne: x=fx(x,LowpassFilter(1400/ferne))
    if raum: x=fx(np.pad(x,((0,0),(0,int(.8*SR)))),Reverb(room_size=.32,damping=.6,wet_level=raum,dry_level=1.))
    leg(b,x,f,db,pan)
def gleit(n,f,l,r0,r1,db=0.,pan=0.,ab=0.,fi=.05,fo=.15,raum=.12):
    """a recording whose tape runs faster or slower: he gets smaller, he gets bigger"""
    x=np.tile(hol(n)[:,int(ab*SR):],(1,6));m=int(l/FPS*SR);p=np.cumsum(np.exp(np.linspace(np.log(r0),np.log(r1),m)));x=np.stack([np.interp(p,np.arange(x.shape[1]),c) for c in x]);x=ende(x,fo);k=int(fi*SR);x[:,:k]*=np.linspace(0,1,k);leg('ton',fx(np.pad(x,((0,0),(0,int(.8*SR)))),Reverb(room_size=.4,damping=.5,wet_level=raum,dry_level=1.)),f,db,pan)
def toene():
    A=lambda n,f,db,**k:t(n,f,db+11,**{**dict(b='luft',raum=0.,fi=.25,fo=.25),**k})
    A('ambience - woods near suburbs',0,-14,l=56,fo=.9);A('freesound/traffic-2',0,-13,l=60,fo=1.);A('opengameart/wind-4',46,-13,l=476,fi=1.);A('opengameart/wind-4',522,-15,l=146,ab=3.);A('cold storage fan',668,-6,l=124);A('opengameart/wind-4',792,-15,l=94,ab=6.);A('opengameart/wind-4',950,-9,l=202,ab=1.);A('ambience - woods near suburbs',1152,-12,l=146,ab=8.);A('freesound/traffic-2',1152,-12,l=146,ab=5.)
    # every noise below was picked by what a listener says it is, not by its file name
    for f,d,n in((6,-4,3),(20,-1,4),(33,2,2)): t('metal hatch %d'%n,f,d,.35-f*.008,l=13,fo=.25)
    t('rusty oven 2',42,-2,.25,l=9);t('opengameart/spray-2',50,2,-.1,fo=.2);t('opengameart/whoosh-1',50,0,-.2,l=24,fi=.03,fo=.4);t('opengameart/ice-2',60,1,-.4);t('metal hatch 5',74,1,.25,l=16,fo=.3)
    t('opengameart/eat-4',127,-4,l=14);t('swoosh 4',236,-8);t('punch 10',260,-7,.3);t('punch 9',277,-5);t('knob clicky turn 1',310,3,l=5,fo=.05,raum=.03);t('knob clicky turn 11',318,4,l=5,fo=.05,raum=.03)
    t('oof 4',519,-8,-.4,r=1.05);t('opengameart/spray-2',320,1,l=14);t('opengameart/ice-3',322,5);t('ceramic statue breaking 3',323,1,l=18,fo=.3);t('knob clicky turn 10',335,2,l=11,fo=.06,raum=.03);t('lever big 1',346,2)
    gleit('opengameart/drill-1',357,16,1.5,.35,-6);t('body get up 3',357,-5,l=12);t('metal hatch 3',367,-12,.4,l=12,fo=.2);t('metal hatch 4',408,-9,l=12,fo=.3,ferne=1.3)
    t('footsteps dirt running',498,-6,l=16,fo=.1);t('body get up 3',508,0,l=9);t('sci-fi-sounds/explosionCrunch_000',516,5,fo=.4,raum=.1);t('metal hatch 5',516,4,l=18,fo=.4);t('ceramic statue breaking 4',517,1,l=26,fo=.4)
    t('body get up 4',537,-6);t('punch 10',585,-2);t('footsteps dirt running',603,-6,l=14,fo=.1);t('body get up 3',621,-6);t('metal hit 1',638,-10,l=14,fo=.3)
    [t('metal cup set down %d'%(1+i),669+i*3.4,-13,-.3+i*.1,l=8,raum=.3) for i in range(4)];[t('metal cup set down %d'%(5-i),728+i*2.6,-12,i*.15,l=7,raum=.3) for i in range(3)]
    t('knob clicky turn 13',741,-6,l=11);t('oof 3',748,-15,l=14,r=1.06);t('knob clicky turn 32',756,-3,l=11);t('knob clicky turn 7',768,4,l=8,fo=.05);t('metal hatch 4',776,3,l=14,fo=.3);t('opengameart/whoosh-4',784,-3,l=9,fo=.15)
    t('freesound/frying_sizzle-2',802,-12,l=60,fi=1.2);t('opengameart/steam_whistle-2',832,-4,l=33,fi=.8,fo=.03,r=1.1);[t('shelves rattling %d'%(1+i),849+i*5,-7+i*2,l=6) for i in range(3)]
    t('metal hatch 2',865,6,.3,l=16,fo=.3);t('splash big 3',866,5,l=20,fo=.3);t('ocean waves 5',866,3,-.3,l=30,fi=.04,fo=.6,ab=WELLE);t('water splashing 5',876,-2,-.5,l=16,fo=.4)
    t('punch 9',890.5,-3);t('opengameart/ice-3',895,2);t('knob clicky turn 12',910,4,l=6,fo=.05,raum=.03);t('sci-fi-sounds/explosionCrunch_004',916,0);t('opengameart/whoosh-4',916,2,fo=.4);gleit('opengameart/drill-1',918,19,.45,1.7,-7);t('sci-fi-sounds/explosionCrunch_001',936,5,raum=.12,fo=.5);t('metal hatch 5',936,-2,l=16,fo=.3)
    t('swoosh 4',1115,-2);t('punch 8',1118,5);t('metal hatch 3',1118.5,2,.2,l=18,fo=.4);t('sci-fi-sounds/thrusterFire_002',1120,-10,.4,l=22,fi=.05,fo=.7,ferne=.5);gleit('scream 2',1121,30,1.,.62,3,.35,fo=1.,raum=.2);t('glass ding 4',1144,-6,.5,raum=.3)
    t('body get up 3',1219,-1,l=8);t('metal hit floor large 1',1226,4,l=34,fo=.7,raum=.1);t('sci-fi-sounds/explosionCrunch_000',1226,4,fo=.3);t('ceramic statue breaking 3',1227,1,l=24,fo=.4);t('metal spinning 17',1231,-6,l=16,fo=.3);t('punch 9',1236,-7,.5)
    t('oven ding 1',1363,0,raum=.1)
# ---- music: pieces somebody played. (from picture, to picture, file, where in the piece, dB, fade)
MU=[(0,123,'freepd.com/The Ice Giants.mp3',7.81,0,.10),(228,322,'freemusicarchive.org/HoliznaCC0 - Punk.mp3',2.02,1,.02),(326,386,'freepd.com/The Ice Giants.mp3',20.,-3,.3),(388,482,'freepd.com/Managing Mischief.mp3',.55,-1,.4),(586,664,'freepd.com/Managing Mischief.mp3',33.04,0,.06),
    (735.4,792,'freepd.com/Quick Metal Riff 1.mp3',.06,-1,.06),(794,850,'freepd.com/Dance of the Tuba Plum Fairy.mp3',2.04,0,.06),(910,1000,'freemusicarchive.org/HoliznaCC0 - Punk.mp3',52.04,3,.25),(1156,1213,'freesound.org/511436__theojt__comedy-music-theme.mp3',1.76,-1,.08),(1298,1392,'freemusicarchive.org/HoliznaCC0 - Punk.mp3',128.48,3,.4)]
def musik():
    for a,e,f,s0,db,fo in MU:
        d=(e-a)/FPS;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s0),'-t',str(d+.02),'-i',CC+f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).T.copy();m=np.sqrt(np.convolve((x**2).mean(0),np.ones(4800)/4800,'same'));x*=.125/np.percentile(m,80);x=ende(x,fo);k=int(.004*SR);x[:,:k]*=np.linspace(0,1,k)
        leg('musik',fx(np.pad(x,((0,0),(0,int(1.2*SR)))),Reverb(room_size=.5,damping=.5,wet_level=.05,dry_level=1.)),a,db)
# ---- voices: cut, set to one loudness, put in the place where he stands. That's all
RAUM=lambda w,g:Reverb(room_size=g,damping=.6,wet_level=w,dry_level=1.)
def sag(n,f,db=0.,P=(),pan=0.,bis=None,band=None):
    x,sr=sf.read(TD+n+'.wav',dtype='float32')
    if band: p=np.cumsum(np.linspace(*band,int(len(x)*2/(band[0]+band[1]))));x=np.interp(p,np.arange(len(x)),x).astype(np.float32)*np.linspace(1,.12,len(p),dtype=np.float32)
    if bis: x=ende(x[:int((bis-f)/FPS*SR)].copy(),.06)
    e=np.sqrt(np.convolve(x*x,np.ones(960)/960,'same'));x=x*(.125/np.sqrt((x[e>e.max()*.12]**2).mean()));x=np.pad(x,(0,int(1.2*SR)));leg('wort',fx(np.stack([x,x]),HighpassFilter(75),*P),f,db,pan)
AB=dict(I1=60,L1=142,I2=200,L2=234,L3=356,I3=430,L4=542,L5=684,L6=738,I4=802,L7=894,I5=1004,L8=1070,V1=1156,L9=1250)
def blechkasten():
    """what a steel box does to a voice: a few short echoes of its walls"""
    ir=np.zeros((2,int(.06*SR)),np.float32);ir[:,0]=1.
    for a,b_ in((.0034,.20),(.0057,-.13),(.0091,.10),(.0148,-.06)): ir[:,int(a*SR)]+=b_
    return ir
def worte():
    d=np.exp(-np.arange(1)) if 0 else None;ir=blechkasten()
    def ice(n,f,db=0.,P=(),pan=0.):
        x,sr=sf.read(TD+n+'.wav',dtype='float32');e=np.sqrt(np.convolve(x*x,np.ones(960)/960,'same'));x=x*(.125/np.sqrt((x[e>e.max()*.12]**2).mean()));y=np.convolve(x,ir[0])[:len(x)];y=y*(np.sqrt((x**2).mean())/np.sqrt((y**2).mean()));y=np.pad(y,(0,int(1.4*SR)));leg('wort',fx(np.stack([y,y]),HighpassFilter(55),LowShelfFilter(140,3.),*P),f,db,pan)
    st_=RAUM(.03,.2);ice('I1',60,0,[st_],.1);sag('L1',142,0,[st_]);ice('I2',200,0,[st_]);sag('L2',234,1,[st_]);sag('L3',356,.5,[st_]);ice('I3',430,1,[RAUM(.06,.5)]);sag('L4',542,0,[st_]);sag('L5',684,.5,[RAUM(.06,.4)]);sag('L6',738,.5,[RAUM(.06,.4)]);ice('I4',802,0,[st_]);sag('L7',894,1,[st_]);ice('I5',1004,-2,[HighpassFilter(150),RAUM(.05,.4)]);r=[LowShelfFilter(220,3.),RAUM(.045,.6)];sag('L8',1070,1,r);sag('V1',1156,0,[st_]);sag('L9',1250,1,r);sag('E1',493,-1,[st_],bis=517);sag('E2',868,-4,[RAUM(.12,.6)],-.3);sag('E3',1106,-3,[RAUM(.1,.5)],bis=1119)
def misch(film,ziel,stems=None):
    w,to,lu,mu=[bus[k] for k in('wort','ton','luft','musik')];to=begrenz(to,.62);e=np.sqrt(np.convolve((w**2).mean(1),np.ones(4800)/4800,'same')[::240]);g=np.clip((20*np.log10(e+1e-6)+44)/14,0,1);
    # the music steps back once per line and stays back until he's done: no pumping between words
    from scipy.ndimage import maximum_filter1d,uniform_filter1d
    h=uniform_filter1d(maximum_filter1d(g,230,origin=-0+80),50)
    G=np.interp(np.arange(L),np.arange(len(h))*240,h)[:,None];m2=mu*10**(-G*9.5/20);t2=to*10**(-G*4./20);o=w*1.12+t2*1.45+lu*.32*10**(-G*3/20)+m2*1.05;n=int(N/FPS*SR);o=o[:n];o[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))[:,None]
    sf.write('/tmp/o3.wav',o,SR,subtype='FLOAT');lufs=lambda f:float([l for l in subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.splitlines() if l.strip().startswith('I:')][-1].split()[1])
    for _ in range(2): o=begrenz(o*10**((-16.-lufs('/tmp/o3.wav'))/20),.75);sf.write('/tmp/o3.wav',o,SR,subtype='FLOAT')
    subprocess.run(['ffmpeg','-v','error','-y','-i',film,'-i','/tmp/o3.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',ziel],check=True)
    if stems: [sf.write(f'{stems}_{k}.wav',x[:n],SR,subtype='FLOAT') for k,x in dict(wort=w*1.12,ton=t2*1.45,luft=lu*.32*10**(-G*3/20),musik=m2*1.05).items()]
if __name__=='__main__': toene();musik();worte();misch(*sys.argv[1:4])
