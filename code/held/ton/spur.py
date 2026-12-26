"""spur.py stem.wav from-to ...: what a listener would say each stretch (in pictures) is"""
import sys;sys.path.insert(0,'/home/claude/ohr')
from ohr import *
x,sr=sf.read(sys.argv[1],dtype='float32');x=x.mean(1) if x.ndim>1 else x
for a in sys.argv[2:]:
    p,q=map(float,a.split('-'));s=x[int(p/24*sr):int(q/24*sr)];d=tag(np.pad(s,sr//5),sr,0);print('%s  %.1f dB  '%(a,20*np.log10(np.abs(s).max()+1e-6)),', '.join('%s %.2f'%k for k in sorted(d.items(),key=lambda a:-a[1])[:6]),flush=True)
