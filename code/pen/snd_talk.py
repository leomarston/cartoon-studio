"""snd_talk.py: the talking version: voices in the room, a band that keeps out of their way. python3 snd_talk.py mx"""
from snd_kit import *
import json,numpy as np,soundfile as sf
from hill_talk import A as AT,L_,J,WHO,tn,nt,n150,n180,n187,n216,n303,n318,n327,n424,n441,n470,n476,n500,n522,n536,n550,n566,n612,nEYE,nEND
from snd_hill import purr,breath
N=nEND;VO='/home/claude/show/voice/lines/'
def music():
    b=Band('talk',N);n,seq,ch=b.n,b.seq,b.ch;S=10.5
    for k in range(12):
        f=2+k*S-28+27.5 if 0 else 5.5+k*S
        if f>n150-4: break
        n('tu',f,5,('E2','B1','E2','B1','A1','E2','A1','B1','C2','G1','B1','B1')[k],70);n('sn',f+S/2,1.5,0,34);k%2 and ch('bn',f+S/2,3,('B2 E3','B2 E3','C3 E3','C3 E3','E3 G3','D#3 A3')[k//2],44)
    n('tu',n150+3,8,'A#1',56);n('pz',AT['hill']+L_('hill')+1,4,'E3',50)
    ch('tr',n180+2,24,'E3 A#3 D4 F4',78);ch('bs',n180+3,5,'E2 A#2 E3',74);n('gong',n180+2,20,0,50);n('cel',AT['not']+L_('not')+1,8,'F6',42)
    for k in range(3):
        f=nt(222+27*k);g=(n303-n216)/3.;ch('st',f+2,g*.5,('E5','F5','F#5')[k],28);seq('pz',f+g*.55,1.7,('E3 G3','F3 G#3','F#3 A3')[k],66,2.);n('cb',f+g*.55,7,('E2','F2','F#2')[k],44)
    seq('cl',n303-2,1.4,'C5 B4 A#4 A4 G#4 G4 F#4 F4 E4 D#4',60,1.5);n('tmb',n318,3,0,54)
    ch('tr',n327+5,34,'E4 F4 B4',46);n('gong',n327+6,16,0,36);n('ub',AT['who']+L_('who')-2,10,'F1',54)
    q=(AT['kitty']+L_('kitty')-n441)/8.;seq('cel',n441,q,'E5 G5 B5 A5 G5 E5 D5 E5',40,q);ch('hp',n441,q*3,'C4 G4',44);ch('hp',n441+q*3,q*3,'A3 E4',40);n('cl',AT['dream'],16,'E4',34)
    [n('mar',n476+i*1.5,1.4,('C3','G3')[i%2],36+.8*i) for i in range(int((n500-n476)/1.5))];n('tu',n476,22,'C2',48)
    seq('fl',n500+1,1.25,'G6 F6 E6 D6 C6 B5 A5 G5 F5 E5 D5 C5 B4 A4 G4 E4',60,1.4);n('tb',n522,5,'C3',66);n('jk',n522,3,0,80)
    seq('gt',AT['teddy']+16,6,'C3 G3 C4 E4 G4 E4',50,22.);n('tu',AT['great']+L_('great')+1,4,'E2',62);n('tu',AT['great']+L_('great')+7,8,'C2',66)
    seq('gt',n566+8,4.2,'A2 E3 A3 C4 E4 C4 A3 E3',52,18.);seq('oca',n566+8,8.4,'E5 D5 C5 A4',44,8.)
    ch('tr',nEYE+1,22,'E3 B3',38);n('pzb',nEYE+1,8,'E2',62);f=AT['shh']+L_('shh');seq('cel',f+2,5.5,'G5 E5 C5',46,9.);n('pz',nEND-4,4,'C4',74);n('pzb',nEND-4,4,'C2',74);n('wb',nEND-4,2,0,60);b.save()
def voices(k):
    """the microphone, the room, how far away they are"""
    import pedalboard as pb;from scipy.signal import fftconvolve;import librosa
    SR=48000;D=np.zeros((int(N/24*SR)+SR,2));key=np.zeros(len(D));r=np.random.RandomState(9);n_=int(.26*SR);t=np.arange(n_)/SR;IRs=[]
    for c in(0,1):
        h=r.randn(n_)*np.exp(-t/.055)*(t>.006);h=np.convolve(h,np.ones(4)/4,'same')
        for d,g in((.0071+.0013*c,.8),(.0113-.0011*c,-.6),(.0174+.002*c,.5),(.0231,.35)): h[int(d*SR)]+=g*6
        IRs.append(h/np.sqrt((h**2).sum()))
    PL_=dict(one=(-.12,.10,1.),hill=(-.12,.10,1.),not_=(0,.34,.72),okay=(-.12,.12,.80),who=(0,.16,1.05),dream=(.05,.10,.90),kitty=(.05,.10,.86),shake=(.05,.11,1.),nono=(.1,.16,1.),teddy=(-.08,.13,1.),great=(.10,.09,.95),legs=(.12,.07,1.),shh=(-.10,.09,1.02))
    for name,a in AT.items():
        w,sr=sf.read(VO+name+'.wav');w=librosa.resample(w,orig_sr=sr,target_sr=SR,res_type='soxr_vhq').astype(np.float32);cat=WHO[name]=='cat';pan,wet,g=PL_.get(name) or PL_['not_']
        if cat:
            x=librosa.effects.pitch_shift(w,sr=SR,n_steps=-12,n_fft=4096);w=w+.20*pb.Pedalboard([pb.LowpassFilter(420.)])(x.astype(np.float32),SR)
            B=pb.Pedalboard([pb.HighpassFilter(55.),pb.LowShelfFilter(170.,4.5,.7),pb.PeakFilter(420.,-2.5,.9),pb.HighShelfFilter(4200.,2.5,.7),pb.Compressor(-24.,3.,8.,140.),pb.Gain(3.)])
        else: B=pb.Pedalboard([pb.HighpassFilter(95. if name!='not' else 220.),pb.PeakFilter(330.,-3.,.8),pb.PeakFilter(1100.,1.5,.8),pb.PeakFilter(3100.,3.,.8),pb.HighShelfFilter(8000.,2.,.7),pb.Compressor(-23.,3.4,3.,90.),pb.Gain(3.)])
        w=B(w,SR).astype(np.float64);w=np.tanh(w*1.7)/1.7*(1+.0);w*=.125/np.sqrt((w[np.abs(w)>.01]**2).mean())*g;o=int(a/24*SR);w=np.pad(w,(0,n_))
        for c in(0,1): y=w*np.sqrt((1+(2*c-1)*pan)/2)*1.41+wet*fftconvolve(w,IRs[c])[:len(w)];e=min(len(y),len(D)-o);D[o:o+e,c]+=y[:e]
        key[o:o+len(w)]=np.maximum(key[o:o+len(w)],1.)
    return D,key
def mix():
    k=Kit('talk',N);P,foot,SR=k.P,k.foot,k.SR
    for q in range(3,15):
        t=q*10.5+2;f=nt(t)
        if f is None or f<0 or t>150: continue
        P(f,IM+'impactSoft_medium_00%d'%(q%5),-9,1.15,0,cut=6);P(f,RP+'cloth%d'%(1+q%4),-19,1.3,0,cut=6)
    P(n150+1,IM+'impactSoft_medium_002',-10,1.,0,cut=6)
    for q in range(12):
        f=10+q*64.
        if f>n550+40: break
        if n327-10<f<n470-30: continue
        g=-17 if f<n180 else -11;k.raw(f+16,breath(np,SR,.95,False,q),g);k.raw(f+40,breath(np,SR,1.35,True,q),g+2)
    P(n180-14,'rubber_stretch_01',-17,1.3,0,cut=8);P(n180-1,OG+'whoosh-4',-5,.8,0);P(n187+4,OG+'heartbeat-1',-9,1.,0)
    for q in range(3): f=nt(222+27*q);g=(n303-n216)/3.;P(f+g*.52,IM+'impactSoft_medium_00%d'%q,-12,1.3,.1*q,cut=6);P(f+2,'rubber_stretch_0%d'%(1+q),-22,1.5+.1*q,.1*q,cut=12)
    P(n303,RP+'cloth3',-7,1.2,0);P(n318,IM+'impactSoft_medium_001',-4,1.,.1);P(n318+1,OG+'spring-3',-15,1.2,.1,cut=9);P(n327+5,'rubber_stretch_04',-14,.8,0,cut=7);P(n327+6,OG+'pop-1',-12,.7,0)
    for q in range(int((n470-n441)/11.6)): P(n441+4+q*11.6,RP+'cloth%d'%(1+q%4),-13,1.5,(-.1,.1)[q%2],cut=6)
    d=nEND-n441;pr=purr(np,SR,d/24.+.5);e=np.interp(np.arange(len(pr))/SR*24+n441,[n441,n441+20,n470,n476,n500,n522,n566,nEYE,nEYE+8,AT['shh']+L_('shh'),nEND],[0,.25,.5,1.,1.,.40,.36,.32,.20,.24,.42]);k.raw(n441,pr*e,-1.);P(n476,'wheels_rattle_02',-19,1.2,0,cut=26)
    P(n500+4,RP+'cloth3',-7,1.4,.1);P(n522,IM+'impactSoft_heavy_002',0,1.1,.15);P(n522,'squeak_toy_04',-15,.9,.15,cut=6);P(n536,OG+'whoosh-4',-10,.8,.1);P(n536+5,IM+'impactSoft_heavy_003',-2,.9,.1);P(n536+7,'squeak_toy_03',-10,1.,.1,cut=8)
    [P(f,OG+('clock_tick-3','clock_tick-4')[q%2],-13,1.,-.5) for q,f in enumerate(np.arange(n566-10,n612+2,6))];P(AT['great']-8,RP+'cloth2',-11,1.4,.1);P(AT['great']-6,'squeak_toy_05',-22,1.2,.1,cut=3)
    P(nEYE,'rubber_stretch_04',-17,.6,-.2,cut=7);P(AT['shh']-2,IM+'impactSoft_medium_003',-5,1.,.1);P(AT['shh']-2,'squeak_toy_05',-17,1.,.1,cut=3)
    # their voices go in front, everything else steps back while they speak
    V_,key=voices(k);from synth import IR;from scipy.signal import fftconvolve,sosfiltfilt,butter
    L=k.L;ir=IR[:int(.7*SR)]*np.linspace(1,0,int(.7*SR))[:,None];S=k.fx+np.stack([fftconvolve(k.room[:,c],ir[:,c])[:len(k.fx)] for c in(0,1)],1)*.5;S=S[:L];m,_=sf.read(E+'talk_music.wav',always_2d=True);m=np.vstack([m,np.zeros((max(0,L-len(m)),2))])[:L]
    z=int(.12*SR);h=np.hanning(2*z+1);h/=h.sum();key=fftconvolve(np.pad(key,(0,max(0,L-len(key)))),h,'same')[:L].clip(0,1);t=np.arange(L)/SR;R=np.random.RandomState(3);air=np.convolve(R.randn(L),np.ones(90)/90,'same')*.008
    pk=np.convolve(np.abs(S).max(1),np.ones(240)/240,'same');S=S/np.maximum(1,pk/.42)[:,None];rm=lambda v:20*np.log10(np.sqrt((v**2).mean())+1e-9);m=m*10**((-25.5-rm(m))/20);V_=np.vstack([V_,np.zeros((max(0,L-len(V_)),2))])[:L]
    x=V_*1.0+S*(1-.50*key)[:,None]+m*(1-.62*key)[:,None]+air[:,None];print('voice %.1f  sounds %.1f  music %.1f'%(rm(V_[key>.9]),rm(S),rm(m)),' under the voice: sounds %.1f music %.1f'%(rm((S*(1-.5*key)[:,None])[key>.9]),rm((m*(1-.62*key)[:,None])[key>.9])))
    f=int(6/24*SR);x[int(nEND/24*SR)-f//3:int(nEND/24*SR)]*=np.linspace(1,0,f//3)[:,None];x=x[:int(nEND*SR/24)]
    sf.write(E+'talk_raw.wav',x,SR,subtype='FLOAT');o_=subprocess.run(['ffmpeg','-hide_banner','-i',E+'talk_raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;lu=float(o_.split('I:')[-1].split('LUFS')[0]);subprocess.run(['ffmpeg','-y','-v','error','-i',E+'talk_raw.wav','-af','volume=%.2fdB,alimiter=limit=0.86:attack=2:release=70:level=false,aresample=48000'%(-16.-lu),E+'talk_mix.wav'],check=True);print('loudness raw',lu)
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
