"""hear.py: I can't hear, so this listens for me: which words arrive (whisper), and how much like a clean recording of a person it is (DNSMOS: sig, bak, ovrl)"""
import json,numpy as np,onnxruntime as ort,librosa,soundfile as sf,sys
W='/tmp/vs/dl/wh/package/model/';_={}
def lib():
    if not _:
        o=ort.SessionOptions();o.intra_op_num_threads=2;o.log_severity_level=3;_['e']=ort.InferenceSession(W+'onnx/encoder_model_int8.onnx',o);_['d']=ort.InferenceSession(W+'onnx/decoder_model_merged_int8.onnx',o);t=json.load(open(W+'tokenizer.json'));v={i:k for k,i in t['model']['vocab'].items()};v.update({a['id']:a['content'] for a in t['added_tokens']});_['v']=v;bs=list(range(33,127))+list(range(161,173))+list(range(174,256));cs=bs[:];n=0
        for b in range(256):
            if b not in bs: bs.append(b);cs.append(256+n);n+=1
        _['b']={chr(c):b for b,c in zip(bs,cs)}
    return _
def text(w,sr):
    L=lib();x=librosa.resample(np.asarray(w,np.float32),orig_sr=sr,target_sr=16000);x=np.pad(x,(4000,4000))[:480000];x=np.pad(x,(0,480000-len(x)));m=librosa.feature.melspectrogram(y=x,sr=16000,n_fft=400,hop_length=160,n_mels=80)[:,:3000];m=np.log10(np.maximum(m,1e-10));m=(np.maximum(m,m.max()-8)+4)/4;h=L['e'].run(None,{L['e'].get_inputs()[0].name:m[None].astype(np.float32)})[0];d=L['d'];T=[50258,50259,50359,50363];N=[]
    pk={i.name:np.zeros([1 if not isinstance(q,int) and k==0 else (q if isinstance(q,int) else 0) for k,q in enumerate(i.shape)],np.float32) for i in d.get_inputs() if i.name.startswith('past')}
    for _k in range(80):
        r=d.run(['logits'],{'input_ids':np.array([T+N],np.int64),'encoder_hidden_states':h,'use_cache_branch':np.array([False]),**pk})[0][0,-1];r[50257+1:]=-1e9
        if _k==0: r[220]=r[50257]=-1e9
        i=int(r.argmax())
        if i==50257: break
        N.append(i)
        if len(N)>12 and len(set(N[-8:]))==1: break
    return bytes(L['b'].get(c,32) for i in N for c in L['v'][i]).decode('utf8','replace').strip()
def mos(w,sr):
    from speechmos import dnsmos;x=librosa.resample(np.asarray(w,np.float32),orig_sr=sr,target_sr=16000);x=x/max(1e-6,np.abs(x).max())*.6;x=np.tile(x,int(np.ceil(16000*9.1/len(x))));r=dnsmos.run(x,16000);return {k.replace('_mos',''):round(float(v),2) for k,v in r.items()}
if __name__=='__main__':
    for f in sys.argv[1:]: w,sr=sf.read(f);w=w if w.ndim==1 else w.mean(1);print(f.split('/')[-1],mos(w,sr),'|',text(w,sr))
