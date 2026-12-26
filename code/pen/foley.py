"""foley.py: recorded sounds, each on its picture. The sounds: npm pack game-sound-effects (CC0: Kenney, OpenGameArt, Freesound)"""
import subprocess,numpy as np,random
SR=48000;FPS=24.
G='opengameart/';F='freesound/';I='impact-sounds/';Q='rpg-audio/';K='casino-audio/'
class Mix:
    def __init__(s,folder,n,seed=3): s.D=folder.rstrip('/')+'/';s.n=n;s.L=int((n/FPS+.1)*SR);s.dry=np.zeros((s.L,2));s.bed=np.zeros((s.L,2));s.c={};s.R=random.Random(seed)
    def rd(s,n):
        if n not in s.c:
            r=subprocess.run(['ffmpeg','-v','error','-i',s.D+n+'.mp3','-ac','1','-ar',str(SR),'-af','highpass=f=45','-f','f32le','-'],capture_output=True,check=True).stdout;x=np.frombuffer(r,np.float32).astype(np.float64);e=np.sqrt(np.convolve(x*x,np.ones(2400)/2400,'same'));s.c[n]=x/(e.max()+1e-9)*.2
        return s.c[n]
    def small(s,x):
        """through a very small loudspeaker"""
        X=np.fft.rfft(x);h=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/((1+(420./np.maximum(h,1.))**4)*(1+(h/3400.)**6)),len(x))*1.5
    def p(s,n,f,db=0.,rate=1.,pan=0.,cut=None,frm=0.,fade=.02,env=None,bed=False,fin=0.,tv=False):
        """n starts at picture f. rate: faster and higher. cut: how long, in pictures. env: (gain at its start, at its end)"""
        x=s.rd(n)[int(frm*SR):]
        if rate!=1.: x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
        if tv: x=s.small(x)
        if cut: x=x[:int(cut/FPS*SR)]
        x=x.copy();k=min(len(x)//2,int(fade*SR));x[-k:]*=np.linspace(1,0,k)
        if fin: k=min(len(x)//2,int(fin*SR));x[:k]*=np.linspace(0,1,k)
        if env: x*=np.linspace(env[0],env[1],len(x))**2
        a=int(f/FPS*SR);b=min(s.L,a+len(x))
        if a<0 or b<=a: return
        x=x[:b-a]*10**(db/20);t=s.bed if bed else s.dry;t[a:b,0]+=x*np.cos((pan+1)*np.pi/4)*1.2;t[a:b,1]+=x*np.sin((pan+1)*np.pi/4)*1.2
    def step(s,f,db=-9.,pan=0.,hi=False): R=s.R;s.p(I+'footstep_carpet_00%d'%R.randrange(5),f,db,(1.5 if hi else .95)*R.uniform(.94,1.06),pan);s.p(I+'impactWood_light_00%d'%R.randrange(5),f,db-(8 if hi else 5),(1.7 if hi else 1.)*R.uniform(.94,1.06),pan)
    def roll(s,a,b,x0,x1,db=-12.,every=52.,rate=1.1,ease=1.6,p0=0.,p1=0.):
        """a marble over boards: one small tick for every bit of way, so it slows down by itself"""
        t=np.linspace(0,1,400);d=abs(x1-x0)*(1-(1-t)**ease);k=0.
        for i in range(400):
            if d[i]>=k: u=t[i];s.p(I+'impactGlass_light_00%d'%s.R.randrange(5),a+(b-a)*u,db-5*u+s.R.uniform(-2,1),rate*s.R.uniform(.92,1.08),p0+(p1-p0)*u);k+=every
    def slam(s,f,db=0.,pan=0.): s.p(G+'whoosh-4',f-4,db-5,.8,pan);s.p(G+'ground_slam-1',f-.6,db+4,.86,pan);s.p(I+'impactSoft_heavy_000',f,db+2,.85,pan);s.p(I+'impactPlank_medium_001',f,db,.9,pan);s.p(G+'drum-5',f,db,1.,pan,cut=14);s.p(I+'impactPlank_medium_003',f+4,db-12,1.,pan)
    def musik(s,wav,db=-5.,kurve=((0,0.),),weg=5.,ab=0.):
        """a finished piece of music under the noises. db: how far its loud places lie under theirs. weg: how far it steps back when there's a noise. kurve: [(picture, dB)]"""
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',wav,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(np.float64)[int(ab*SR):][:s.L];x=np.pad(x,((0,s.L-len(x)),(0,0)))
        w=int(.05*SR);bl=lambda y:np.sqrt((y[:len(y)//w*w]**2).mean(1).reshape(-1,w).mean(1)+1e-12);laut=lambda e:np.sqrt((np.sort(e)[int(len(e)*.75):]**2).mean());ed=bl(s.dry);x*=laut(ed)/laut(bl(x))*10**(db/20)
        k=np.exp(-np.arange(12)/4.);e=np.array([max(ed[max(0,i-j)]*k[j] for j in range(12)) for i in range(len(ed))]);g=-weg*np.clip((20*np.log10(e/laut(ed)+1e-6)+14)/14,0,1);g=np.convolve(np.pad(g,(1,1),'edge'),np.ones(3)/3,'valid')
        t=(np.arange(s.L));g=np.interp(t,(np.arange(len(g))+.5)*w,g)+np.interp(t/SR*FPS,[a for a,_ in kurve],[b for _,b in kurve]);s.bed+=x*(10**(g/20))[:,None]
    def out(s,film,to,lufs=-16.,room=.075,wet=.16,ride=0.):
        w_=np.zeros_like(s.dry);rr=np.random.RandomState(1);n=int(4*room*SR);t=np.arange(n)/SR
        def conv(x,h): m=len(x)+len(h);m2=1<<(m-1).bit_length();return np.fft.irfft(np.fft.rfft(x,m2)*np.fft.rfft(h,m2),m2)[:len(x)]
        for ch in(0,1): h=rr.randn(n)*np.exp(-t/room)*(t>.006);h=np.convolve(h,np.ones(9)/9,'same');h/=np.sqrt((h*h).sum());w_[:,ch]=conv(s.dry[:,ch]+.35*s.bed[:,ch],h)
        o=s.dry+s.bed+w_*wet
        if ride:                                               # a phone is a small thing: what is soft comes up, slowly
            w=int(.05*SR);e=np.convolve((o**2).mean(1),np.ones(w*24)/(w*24),'same');db=10*np.log10(e+1e-9);g_=np.clip((-21-db)*ride,0,13);k=int(.5*SR);g_=np.interp(np.arange(len(g_)),np.arange(0,len(g_),480),np.convolve(np.pad(g_[::480],(60,60),'edge'),np.ones(121)/121,'valid')[:len(g_[::480])]);o=o*(10**(g_/20))[:,None]
        o=np.tanh(o*1.25)/1.25;k=int(.25*SR);o[-k:]*=np.linspace(1,0,k)[:,None];raw='/tmp/foley.f32';o.astype(np.float32).tofile(raw)
        m=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i',raw,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;lu=float([l for l in m.splitlines() if l.strip().startswith('I:')][-1].split()[1]);g=lufs-lu
        subprocess.run(['ffmpeg','-v','error','-y','-i',film,'-f','f32le','-ar',str(SR),'-ac','2','-i',raw,'-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={g:.2f}dB,alimiter=limit=0.70:level=false','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',to],check=True)
        e=(o**2).mean(1);w=int(SR/FPS*12);return lu,[round(10*np.log10(e[i*w:(i+1)*w].mean()+1e-9)+g) for i in range(len(e)//w)]
