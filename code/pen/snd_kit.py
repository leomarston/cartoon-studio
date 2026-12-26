"""snd_kit.py: one scene, its sounds and its band. Frames, 24 a second.
k=Kit('hill',800); k.P(f,name,db,rate,pan,cut=..) (recorded sounds: names as in snd2.py, or 'folder/name' from the CC0 package); k.raw(f,array,db,pan); k.out(sections)"""
import sys,os,subprocess,glob,re,random;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/flat','/home/claude/show/audio']
E='/home/claude/test/';F1='/home/claude/show/sfx/first/';F2='/home/claude/show/sfx/';GS_='/home/claude/show/sfx/gse/package/public/sounds/'
OG='opengameart/';IM='impact-sounds/';RP='rpg-audio/'
class Band:
    def __init__(s,name,N):
        from snd2d import Cue;s.c=Cue(name,N/24.);s.name=name
    def n(s,i,f,d,p,v=90): s.c.n(i,f/24.,d/24.,p,int(max(1,min(126,v))))
    def seq(s,i,f0,st,notes,v=90,d=None,dv=0):
        for k,p in enumerate(notes.split()):
            if p!='r': [s.n(i,f0+k*st,(d or st*.9),q,v+dv*k) for q in p.split('+')]
    def ch(s,i,f,d,ps,v): [s.n(i,f,d,p,v) for p in ps.split()]
    def save(s):
        from snd2d import save_music;save_music(s.c,E+s.name+'_music.wav',tail=1.)
class Kit:
    def __init__(s,name,N):
        src=open('/home/claude/show/ep1/mix_i.py').read();h=src[:src.index('P=put')+5].replace('N=1558','N=%d'%N);G=dict(__name__='h');exec(compile(h,'h','exec'),G);s.G=G;s.put,s.np,s.sf,s.SR,s.L,s.fx,s.room=[G[k] for k in('put','np','sf','SR','L','fx','room')];s.AL={};s.N=N;s.name=name;s.r=random.Random(8)
    def P(s,f,nm,*a,**k):
        AL=s.AL
        if nm not in AL:
            if '/' in nm:
                w='gse_'+nm.replace('../','').replace('/','_')
                if not os.path.exists(F1+w+'.wav'): subprocess.run(['ffmpeg','-v','error','-y','-i',GS_+nm.replace('../','')+'.mp3','-ar','48000','-ac','1','-af','highpass=f=45',F1+w+'.wav'],check=True)
                AL[nm]=w
            else: AL[nm]=next((q for q in [nm]+sorted(x.split('/')[-1][:-4] for x in glob.glob(F1+'*.wav')+glob.glob(F2+'*.wav') if x.split('/')[-1].startswith(re.sub(r'_?\d+$','',nm))) if os.path.exists(F1+q+'.wav') or os.path.exists(F2+q+'.wav')),None)
            if AL[nm]!=nm and '/' not in nm: print('   ',nm,'->',AL[nm])
        if AL[nm]: s.put(f,AL[nm],*a,**k)
    def raw(s,f,x,db=0.,pan=0.):
        o=int(f/24*s.SR);x=x[:s.L-o]*10**(db/20);s.fx[o:o+len(x),0]+=x*s.np.sqrt((1-pan)/2);s.fx[o:o+len(x),1]+=x*s.np.sqrt((1+pan)/2)
    def foot(s,f,g=0.,pan=0.,hi=False): r_=s.r;s.P(f,IM+'footstep_carpet_00%d'%r_.randrange(5),-8+g,(1.5 if hi else .95)*r_.uniform(.94,1.06),pan);s.P(f,IM+'impactWood_light_00%d'%r_.randrange(5),-14+g,(1.7 if hi else 1.)*r_.uniform(.94,1.06),pan)
    def out(s,SH,air=1.):
        """SH: [(name, frames, music level in dB)]"""
        np,sf,SR,L=s.np,s.sf,s.SR,s.L
        from synth import IR;from scipy.signal import fftconvolve
        t=np.arange(L)/SR;R=np.random.RandomState(3);w=np.convolve(R.randn(L),np.ones(90)/90,'same');a=(w*.009+.002*np.sin(2*np.pi*50*t)+.001*np.sin(2*np.pi*100*t))*air;ir=IR[:int(.7*SR)]*np.linspace(1,0,int(.7*SR))[:,None];S=s.fx+np.stack([fftconvolve(s.room[:,k],ir[:,k])[:len(s.fx)] for k in(0,1)],1)*.5;S=S[:L] if len(S)>=L else np.vstack([S,np.zeros((L-len(S),2))]);S=S+a[:,None]
        m,mr=sf.read(E+s.name+'_music.wav',always_2d=True)
        if mr!=SR: import librosa;m=librosa.resample(m.T,orig_sr=mr,target_sr=SR,res_type='soxr_hq').T   # the band is written at 44100, the film runs at 48000
        m=m[:L] if len(m)>=L else np.vstack([m,np.zeros((L-len(m),m.shape[1]))]);rm=lambda v:20*np.log10(np.sqrt((v**2).mean())+1e-9);K=[];o=0
        for nm,q_,tg in SH: q=slice(int(o/24*SR),int((o+q_)/24*SR));v=min(26.,tg-rm(m[q]));K+=[(o+.5,v),(o+q_-.5,v)];o+=q_
        X=t*24;pk=np.convolve(np.abs(S).max(1),np.ones(240)/240,'same');S=S/np.maximum(1,pk/.42)[:,None];e=np.sqrt(np.convolve((S**2).mean(1),np.ones(2400)/2400,'same'));duck=1-.36*np.clip(e/.22,0,1);duck=np.convolve(duck,np.ones(1600)/1600,'same');M=m*(10**(np.interp(X,[k for k,_ in K],[v for _,v in K])/20)*duck)[:,None];x=S+M
        sf.write(E+s.name+'_raw.wav',x,SR,subtype='FLOAT');o_=subprocess.run(['ffmpeg','-hide_banner','-i',E+s.name+'_raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;lu=float(o_.split('I:')[-1].split('LUFS')[0]);o=0
        for nm,q_,tg in SH: q=slice(int(o/24*SR),int((o+q_)/24*SR));print(f'{nm:8s} fx {rm(S[q]):6.1f} music {rm(M[q]):6.1f} peak {np.abs(x[q]).max():.2f}');o+=q_
        subprocess.run(['ffmpeg','-y','-v','error','-i',E+s.name+'_raw.wav','-af','volume=%.2fdB,alimiter=limit=0.84:attack=3:release=80:level=false,aresample=48000'%(-16.5-lu),E+s.name+'_mix.wav'],check=True);print('loudness raw',lu)
