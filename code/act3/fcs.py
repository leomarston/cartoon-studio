"""recorded with a microphone, one by one (FilmCow library, free to use in films). F(frame,'splash_big',dB,speed,pan): takes a different one of each kind every time.
The recordings: mono flac files in the folder O, named kind_01.flac, kind_02.flac and so on."""
import glob,re,numpy as np,soundfile as sf,random
O='/home/claude/show/sfx/fc/'
T='/home/claude/show/sfx/ton/'
# what the file names promise is often not what one hears (a "body fall with bass" is a heartbeat): these kinds are swapped for recordings that a listener really calls by that name (build.py). name: (new name, speed from speed, loudness, share of the dB)
RE={'body_fall_with_lots_of_bass':(lambda r:'boom' if r<.56 else 'thud',lambda r:(r/.6)**.35,0.,.5),'body_fall':('thud',lambda r:1.12*r**.5,-3.,.8),'punch_soft_thud':('hit',lambda r:1.1*r**.5,-4.,.8),'punch':('hit',lambda r:r**.6,0.,.8),'slap':('slap',lambda r:r**.6,-2.,.9),
 'woosh':('whoosh',lambda r:1.1*r**.6,-3.,.9),'flag':('flap',lambda r:r/1.25,-3.,1.),'balloon_bounce':('thud',lambda r:1.2*r**.5,-5.,1.),'footstep_dirt':('step',lambda r:r**.7,-1.,1.),'scream':('scream',lambda r:r**.7,-1.,1.),'splash':('splash',lambda r:r**.8,0.,1.),'splash_big':('splash',lambda r:.8*r**.8,2.,1.),'splash_small':('splash',lambda r:1.25*r**.8,-3.,1.),
 'gulp':('gulp',lambda r:r**.8,0.,1.),'squishy_and_wet':('squish',lambda r:r**.8,0.,1.),'rumbling':('rumble',lambda r:r**.6,0.,1.),'air_duster':('hiss',lambda r:r**.6,-1.,1.),'metal_hit':('clang',lambda r:r**.6,0.,1.),'chair_squeak':('creak',lambda r:r,0.,1.),'crashing_through_debris':('smash',lambda r:r**.7,0.,1.),'sliding_door_large_close':('door',lambda r:r,0.,1.)}
class FC:
    def __init__(s,k,seed=3):
        s.k=k; s.r=random.Random(seed); s.d={}; s.c={}
        for f in sorted(glob.glob(O+'*.flac')): b=f.split('/')[-1][:-5]; s.d.setdefault(re.sub(r'_\d+$','',b),[]).append(f); s.d[b]=[f]
        new={}
        for f in sorted(glob.glob(T+'*.flac')): new.setdefault(re.sub(r'_\d+$','',f.split('/')[-1][:-5]),[]).append(f)
        s.d.update(new)
        s.last={}
    def get(s,f):
        if f not in s.c:
            x,sr=sf.read(f,dtype='float32'); SR=s.k.SR; x=np.interp(np.arange(int(len(x)*SR/sr))*sr/SR,np.arange(len(x)),x); X=np.fft.rfft(x); fr=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(55/np.maximum(fr,1))**6); s.c[f]=np.fft.irfft(X,len(x))
        return s.c[f]
    def __call__(s,f,n,db=0.,r=1.,pan=0.,cut=None,fo=.06,fi=0.,room=.30,ab=0.,loop=0):
        """cut in pictures. room: how much of the place you hear"""
        if n in RE: q=RE[n]; n=q[0](r) if callable(q[0]) else q[0]; r=q[1](r); db=q[2]+db*q[3]
        s.k.ev=getattr(s.k,'ev',[]); s.k.ev.append((float(f),n,float(db)))
        L=[f_ for f_ in s.d[n] if f_ not in s.last.get(n,())] or s.d[n]; f_=s.r.choice(L); s.last[n]=(s.last.get(n,())+(f_,))[-max(1,len(s.d[n])//2):]   # never the same one twice in a row
        x=s.get(f_)[int(ab*s.k.SR):]; SR=s.k.SR
        if r!=1.: x=np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x)
        if loop and cut:
            m=int(cut/24*SR); y=np.zeros(m+SR); i=0; e=int(.12*SR)
            while i<m: z=s.get(s.r.choice(s.d[n])); z=np.interp(np.arange(0,len(z)-1,r),np.arange(len(z)),z) if r!=1. else z.copy(); q=min(e,len(z)//3); z[:q]*=np.linspace(0,1,q); z[-q:]*=np.linspace(1,0,q); j=min(len(z),len(y)-i); y[i:i+j]+=z[:j]; i+=max(int(.2*SR),len(z)-q)
            x=y
        if cut: x=x[:int(cut/24*SR)]
        x=np.array(x,float); q=min(len(x)//2,int(fo*SR)); x[-q:]*=np.linspace(1,0,q) if q else 1
        if fi: q=min(len(x)//2,int(fi*SR)); x[:q]*=np.linspace(0,1,q)
        o=max(0,int(f/24*SR)); g=10**(db/20); L=min(len(x),len(s.k.fx)-o)
        if L<=0: return
        P=np.array([np.sqrt((1-pan)/2),np.sqrt((1+pan)/2)])*1.3; s.k.fx[o:o+L]+=x[:L,None]*P*g; 
        if room: L=min(L,len(s.k.room)-o); s.k.room[o:o+L]+=x[:L,None]*P*g*room
