"""perform.py: the two actors. Every line is directed: which sound is long, which goes up, where the breath is. Then the throat, the size of the body and the place are made in code.
python3 perform.py -> lines/<name>.wav + lines.json (times of every sound, for the lips)"""
from speak import *
import os,json
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve,lfilter
import librosa
os.makedirs(D+'lines',exist_ok=True)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x);hp=lambda x,f,o=2:sosfilt(butter(o,f,'high',fs=SR,output='sos'),x);lp=lambda x,f,o=2:sosfilt(butter(o,f,fs=SR,output='sos'),x)
FL=dict(voice={'am_michael':.40,'am_fenrir':.34,'am_onyx':.26},mood={'am_puck':.5,'am_michael':.5},base=121.,size=1.07,range_=1.12)
CT=dict(voice={'af_nicole':.42,'bf_emma':.30,'af_heart':.28},mood={'af_nicole':.6,'bf_emma':.4},base=128.,size=.84,range_=.9)
P=lambda t:('…',dict(t=t))
def fry(w,f0,amt):
    """gravel: every second beat of the vocal cords is weaker, more so where he runs out of breath. f0 is known exactly, so it sits where a throat would put it"""
    n=len(w);f=np.interp(np.arange(n),np.arange(len(f0))*HOP/2,f0);v=(f>40).astype(float);ph=np.cumsum(np.where(f>40,f,0)/SR);low=np.clip((115-f)/45,0,1)*v;a=amt*(.35+1.3*low)*v;a=np.convolve(a,np.ones(480)/480,'same');r=np.random.RandomState(3);jit=np.interp(np.arange(n),np.arange(n//240+2)*240,1+.35*r.randn(n//240+2));return w*(1-a*jit*(.5+.5*np.cos(np.pi*2*ph/2))*.9)
def lpc_noise(w,d,shape,seed=1,lo=350,hi=7000):
    """his own breath: noise through the shape of his own mouth"""
    r=np.random.RandomState(seed);n=int(d*SR);e=np.sqrt(np.convolve(w**2,np.ones(1200)/1200,'same'));k=int(np.argmax(e));s=w[max(0,k-900):k+900]*np.hanning(len(w[max(0,k-900):k+900]));a=librosa.lpc(s.astype(np.float64),order=22);a=a*.985**np.arange(len(a));x=lfilter([1],a,r.randn(n));x=bp(x,lo,hi);u=np.linspace(0,1,n);return x/np.abs(x).max()*shape(u)
def whisper(w,f0,mix=.12):
    import pyworld as pw;x=w.astype(np.float64);f,t=pw.harvest(x,SR,frame_period=5.);sp=pw.cheaptrick(x,f,t,SR);ap=pw.d4c(x,f,t,SR);y=pw.synthesize(np.zeros_like(f),sp,np.ones_like(ap),SR,5.)[:len(w)];y=np.pad(y,(0,len(w)-len(y)));y=hp(y,380);y*=np.sqrt((w**2).mean()/((y**2).mean()+1e-9))*.85;return y*(1-mix)+w*mix
def line(name,L,who,speed=1.,lift=0.,grav=.0,wh=0.,inh=None,out=None,seed=0,f0fn=None,size=None,gain=1.,range_=None):
    c=dict(who);s=size or c.pop('size');c.pop('size',None);c['range_']=range_ or c['range_'];w,T,f,_=read(L,speed=speed*(1/s),lift=-12*np.log2(s)+lift,seed=seed,**{**c})
    if f0fn: w,T,f=f0fn(w,T,f)
    if grav: w=fry(w,f,grav)
    if wh: w=whisper(w,f,1-wh)
    q=1/s;m=int(len(w)*q);w=np.interp(np.arange(m)/q,np.arange(len(w)),w) if abs(q-1)<.001 else librosa.resample(w.astype(np.float32),orig_sr=SR,target_sr=int(SR*q),res_type='soxr_vhq');T=[(p,float(a*q),float(b*q)) for p,a,b in T];f2=f
    w=w.astype(np.float64);r=np.abs(w)>.012;i=np.argmax(r);j=len(w)-np.argmax(r[::-1]);i=max(0,i-300);j=min(len(w),j+1400);w=w[i:j];w[-600:]*=np.linspace(1,0,600);T=[(p,a-i/SR,b-i/SR) for p,a,b in T];lead=0.
    if inh:
        d,g=inh;x=lpc_noise(w,d,lambda u:np.sin(np.pi*u**1.5)**1.3,seed+5,700,8000)*g;gap=int(.05*SR);w=np.r_[x,np.zeros(gap),w];lead=d+gap/SR;T=[(p,a+lead,b+lead) for p,a,b in T]
    if out: d,g=out;x=lpc_noise(w,d,lambda u:(1-u)**1.4*np.minimum(1,u*14),seed+9,300,5200)*g;w=np.r_[w[:-300],w[-300:]*np.linspace(1,0,300),x]
    e=np.sqrt((w[int(lead*SR):]**2).mean());w=w/e*.115*gain;return w,T
LN={}
def go():
    LN['one']=line('one',[('wˈʌn',dict(l=1.45,p=2.5,s=-2,v=1.15)),(' bˈɪskət',dict(p=-.5,l=1.05)),P(.28),(' wˈʌn!',dict(l=1.5,p=7,s=-7,v=1.35)),P(.30),(' fˈIn.',dict(p=-2.5,s=-5,l=1.6,v=.95)),P(.20),(' ˌIl ɡˈɛt mI',dict(p=1)),(' ˈOn.',dict(p=4.,s=-6,l=1.6,v=1.15))],FL,1.10,grav=.30,inh=(.28,.05))
    LN['hill']=line('hill',[('hˈʌ.',dict(p=-1,s=3,l=1.5,v=.85)),P(.26),(' sˈɪns wˈɛn',dict(p=2.5,l=1.12)),(' du wi hˈæv',dict(p=.5)),(' ɐ',dict()),(' hˈɪl?',dict(p=2.5,s=5,l=1.5))],FL,1.06,grav=.22)
    LN['not']=line('not',[('ðˈæts',dict(p=1.,l=1.2)),(' nˈɑt',dict(p=3.,l=1.3,s=-2)),(' ɐ',dict(l=1.2)),(' hˈɪl.',dict(p=-1.,s=-1,l=1.7,v=.8))],FL,1.,lift=5.5,range_=.75,inh=(.24,.11))
    LN['okay']=line('okay',[('OkˈA',dict(l=1.2,p=1)),(',',dict(t=.14)),(' OkˈA',dict(l=1.3,p=-1)),P(.24),(' nˈObˌɑdi',dict(p=2,l=1.1)),(' mˈuv.',dict(l=1.6,p=0)),P(.34),(' ɪspˈɛʃᵊli',dict(p=2,l=1.12)),(' mˈi.',dict(l=1.7,p=-1))],FL,1.10,wh=.72,inh=(.20,.07),lift=2)
    LN['who']=line('who',[('mˈm',dict(l=2.0,p=-2,s=4,v=.9)),(',',dict(t=.22)),(' ɪz',dict(l=1.15)),(' sˈʌmbˌɑdi',dict(p=2,l=1.15)),(' ðˈɛɹ?',dict(p=2,s=4,l=1.7))],CT,1.06,inh=(.30,.045),grav=.14)
    LN['dream']=line('dream',[('nˈO.',dict(l=1.9,p=4,s=-3)),P(.24),(' ðɪs ɪz ɐ',dict(p=1)),(' dɹˈim.',dict(l=1.8,p=2,b=2.,s=-2))],FL,1.0,lift=6,wh=.22,range_=.8)
    LN['kitty']=line('kitty',[('ɡˈʊd',dict(p=1,l=1.25)),(' kˈɪɾi.',dict(p=2.,s=-2,l=1.35)),P(.26),(' bˈɪɡ',dict(l=1.6,p=-1,s=-2)),(' kˈɪɾi.',dict(l=1.35,p=1,s=-3))],FL,1.0,lift=4,wh=.18,range_=.8)
    def shake(w,T,f): n=len(w);t=np.arange(n)/SR;q=.5+.5*np.sin(2*np.pi*13.*t);return w*(1-.55*q**1.5),T,f
    LN['shake']=line('shake',[('wˈI',dict(l=2.,p=1)),(' ɪz ʃi',dict(l=1.7,p=0)),(' vˈI',dict(l=2.6,p=4)),('bɹˌA',dict(l=2.2,p=2)),('ɾɪŋ?',dict(l=1.8,p=3,s=3))],FL,1.08,lift=5,f0fn=shake,grav=.12)
    LN['nono']=line('nono',[('nˈO nˈO nˈO nˈO',dict(l=.95,p=5,s=-7)),(' nˈO!',dict(l=1.6,p=-1,s=-4))],FL,1.12,lift=3)
    LN['teddy']=line('teddy',[('mˈm',dict(l=2.2,p=0,s=-4)),(',',dict(t=.16)),(' mI',dict(l=1.4,p=1)),(' tˈɛdi.',dict(l=1.7,p=1,s=-4))],CT,1.0,inh=(.25,.03),out=(.7,.05),grav=.18)
    LN['great']=line('great',[('ɡɹˈAt.',dict(l=1.7,p=-3,s=-4))],FL,.98,grav=.45,range_=.5)
    LN['legs']=line('legs',[('ˌI kˈænt',dict(p=.5,l=1.15)),(' fˈil',dict(p=1.5,l=1.2)),(' mI lˈɛɡz.',dict(p=-2,s=-2,l=1.2))],FL,1.0,grav=.42,range_=.6,out=(.4,.05))
    LN['shh']=line('shh',[('ʃʃʃʃ',dict(l=1.6,v=.8)),P(.24),(' tˈɛdiz',dict(p=2,l=1.25)),(' dˈOnt',dict(l=1.25,p=1)),(' tˈɔk.',dict(l=1.7,p=-1,s=-4))],CT,1.02,grav=.18)
    J={}
    for k,(w,T) in LN.items(): sf.write(D+'lines/'+k+'.wav',np.clip(w,-1,1),SR);J[k]=dict(d=len(w)/SR,T=[(p,round(a,3),round(b,3)) for p,a,b in T])
    json.dump(J,open(D+'lines.json','w'));return J
if __name__=='__main__':
    import hear
    J=go()
    for k,(w,T) in LN.items(): print('%-6s %.2f s  peak %.2f '%(k,len(w)/SR,np.abs(w).max()),hear.mos(w,SR),'|',hear.text(w,SR))
