"""somebody who listens for me: what would a person say this sound is? (AudioSet, 527 kinds)"""
import sherpa_onnx as so,numpy as np,soundfile as sf,glob
M=glob.glob('/home/claude/ohr/dl/m/*/')[0]; _t=None
def tag(x,sr,k=6):
    global _t
    if _t is None: _t=so.AudioTagging(so.AudioTaggingConfig(model=so.AudioTaggingModelConfig(ced=M+'model.int8.onnx',num_threads=1),labels=M+'class_labels_indices.csv',top_k=527))
    x=np.asarray(x,np.float32); x=x if x.ndim==1 else x.mean(1); s=_t.create_stream(); s.accept_waveform(sr,x); r=_t.compute(s); return [(e.name,round(e.prob,2)) for e in r][:k] if k else {e.name:e.prob for e in r}
