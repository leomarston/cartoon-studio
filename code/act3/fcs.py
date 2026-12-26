"""recorded with a microphone, one by one (FilmCow library, free to use in films). F(frame,'splash_big',dB,speed,pan): takes a different one of each kind every time.
The recordings: mono flac files in the folder O, named kind_01.flac, kind_02.flac and so on."""
import glob,re,numpy as np,soundfile as sf,random
O='/home/claude/show/sfx/fc/'
class FC:
    def __init__(s,k,seed=3):
        s.k=k; s.r=random.Random(seed); s.d={}; s.c={}
        for f in sorted(glob.glob(O+'*.flac')): b=f.split('/')[-1][:-5]; s.d.setdefault(re.sub(r'_\d+$','',b),[]).append(f); s.d[b]=[f]
    def get(s,f):
        if f not in s.c:
            x,sr=sf.read(f,dtype='float32'); SR=s.k.SR; x=np.interp(np.arange(int(len(x)*SR/sr))*sr/SR,np.arange(len(x)),x); X=np.fft.rfft(x); fr=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(55/np.maximum(fr,1))**6); s.c[f]=np.fft.irfft(X,len(x))
        return s.c[f]
    def __call__(s,f,n,db=0.,r=1.,pan=0.,cut=None,fo=.06,fi=0.,room=.30,ab=0.,loop=0):
        """cut in pictures. room: how much of the place you hear"""
        x=s.get(s.r.choice(s.d[n]))[int(ab*s.k.SR):]; SR=s.k.SR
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
