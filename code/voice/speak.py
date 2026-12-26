"""speak.py: an actor, in code. The model gives a reading; the length, the melody and the force of every sound are ours.
A line is a list of (phonemes, how). how: l=length x, p=semitones, s=slope in semitones over the piece, v=loudness x, r=melody range x. Pauses: ('~',dict(t=.3))"""
import json,numpy as np,onnxruntime as ort,soundfile as sf,sys
D='/home/claude/show/voice/';V=json.load(open(D+'vocab.json'));SR=24000;HOP=600
o=ort.SessionOptions();o.intra_op_num_threads=2;o.log_severity_level=3;_s={}
def S(n):
    if n not in _s: _s[n]=ort.InferenceSession(D+n+'.onnx',o,providers=['CPUExecutionProvider'])
    return _s[n]
def vec(mix,n):
    """mix: dict(voice=weight)"""
    w=sum(mix.values());return sum(np.fromfile(D+'v/'+k+'.bin',np.float32).reshape(-1,1,256)[min(n,509)]*q/w for k,q in mix.items())
def read(L,voice,mood=None,speed=1.,range_=1.,base=None,lift=0.,seed=0,n_=None):
    """voice: what the throat is like, mood: who decides the melody. returns wave, [(phoneme, start, end)], f0"""
    ph='';own=[]
    for k,(p,h) in enumerate(L):
        for ch in p:
            if ch in V: ph+=ch;own.append(k)
    n=len(ph);ids=np.array([[0]+[V[c] for c in ph]+[0]],np.int64);A=vec(voice,n_ or n).astype(np.float32);M=vec(mood or voice,n_ or n).astype(np.float32);st=np.concatenate([A[:,:128],M[:,128:]],1).astype(np.float32)
    d=S('k_dur').run(None,{'input_ids':ids,'style':st,'speed':np.array([speed],np.float32)})[0].reshape(-1).copy();H=[{}]+[L[k][1] for k in own]+[{}]
    for i,h in enumerate(H):
        d[i]*=h.get('l',1.)
        if 't' in h and i and i<=n and ph[i-1] in '.,!?…—;:' : d[i]=h['t']*SR/HOP
    d=np.maximum(1,np.round(d)).astype(np.float32);d[0]=min(max(d[0],10),30);d[-1]=min(max(d[-1],6),14)
    f0,en=[x.reshape(-1).copy() for x in S('k_mel').run(None,{'input_ids':ids,'style':st,'dur':d[None]})];F=len(f0);e=np.r_[0,np.cumsum(d)]*2;vo=f0>40;m=np.exp(np.mean(np.log(f0[vo]))) if vo.any() else 120.;b=base or m;raw=f0.copy()
    st_=12*np.log2(np.maximum(f0,1)/m)*range_;add=np.zeros(F);ga=np.ones(F);rg=np.ones(F);i=1
    while i<=n:
        k=own[i-1];j=i
        while j<=n and own[j-1]==k: j+=1
        h=L[k][1];a,z=int(e[i]),int(e[j]);u=np.linspace(0,1,max(2,z-a))[:z-a];add[a:z]=h.get('p',0.)+h.get('s',0.)*(u-.5)+h.get('b',0.)*4*u*(1-u);ga[a:z]=h.get('v',1.);rg[a:z]=h.get('r',1.);i=j
    k=np.hanning(9);k/=k.sum();sm=lambda x:np.convolve(np.pad(x,4,'edge'),k,'valid');f1=np.where(vo,b*2**((st_*sm(rg)+sm(add)+lift)/12),f0);en=en+np.log(np.maximum(sm(ga),1e-3))*1.6
    r=np.random.RandomState(seed);wob=np.convolve(r.randn(F+16),np.hanning(17)/9.,'valid')[:F]*.16;f1=np.where(vo,f1*2**(wob/12),f1)       # a person is never exactly on a line
    w=S('k_voc').run(None,{'input_ids':ids,'style':st,'dur':d[None],'f0':f1[None].astype(np.float32),'n_in':en[None].astype(np.float32)})[0].reshape(-1)
    T=[(ph[i-1],e[i]*HOP/2/SR,e[i+1]*HOP/2/SR) for i in range(1,n+1)];return w,T,f1,raw
if __name__=='__main__':
    import time;t=time.time();L=[('wˈʌn bˈɪskət. wˈʌn! fɔɹ θɹˈi ʌv ˌʌs. ju nˈO wˈʌt? fˈIn.',{})]
    for v in('am_michael','am_fenrir','am_onyx','am_puck','am_eric','am_santa','bm_fable','bm_george','bm_lewis','am_adam','am_echo','am_liam','af_nicole','af_heart','af_bella'):
        w,T,f,raw=read(L,{v:1});q=raw[raw>40];print(v,len(w)/SR,'peak %.2f'%np.abs(w).max(),'f0 %.0f  spread %.1f st'%(np.exp(np.mean(np.log(q))),np.std(12*np.log2(q))));sf.write('/tmp/vs/t_%s.wav'%v,w,SR)
    print(time.time()-t);print([(p,round(a,2)) for p,a,b in T][:20])
