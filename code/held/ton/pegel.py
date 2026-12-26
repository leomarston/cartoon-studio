"""pegel.py <stems prefix>: loudness of voice, effects, air and music, per half second, against the voice"""
import sys,numpy as np,soundfile as sf
from scipy.signal import lfilter
def K(x,sr=48000):
    x=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],x,axis=0);return lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],x,axis=0)
S={k:sf.read(f'{sys.argv[1]}_{k}.wav')[0] for k in('wort','ton','luft','musik')};D={}
for k,x in S.items(): p=(K(x)**2).sum(1);h=12000;D[k]=[-.691+10*np.log10(p[i:i+19200].mean()+1e-9) for i in range(0,len(p)-19200,h)]
v=np.array(D['wort']);r=np.median(v[v>v.max()-9]);print('voice level %.1f'%r,'peak effects %.2f'%np.abs(S['ton']).max())
print('pic   voice effect air music (LU against the voice level)')
for i in range(0,len(v),2): print('%5d '%(i*6),' '.join('%5s'%('.' if max(D[k][i:i+2])-r<-35 else '%.0f'%(max(D[k][i:i+2])-r)) for k in('wort','ton','luft','musik')))
