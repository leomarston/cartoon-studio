"""ohr.py: somebody who listens for me. tag(): what does it sound like (AudioSet, 527 kinds). wert(): how natural is a voice, 1 to 5 (NISQA-TTS)"""
import sherpa_onnx as so,numpy as np,soundfile as sf,os,sys
H='/home/claude/ohr/';M=H+'sherpa-onnx-ced-base-audio-tagging-2024-04-19/';_t=None
def tag(x,sr,k=6):
    global _t
    if _t is None: _t=so.AudioTagging(so.AudioTaggingConfig(model=so.AudioTaggingModelConfig(ced=M+'model.int8.onnx',num_threads=2),labels=M+'class_labels_indices.csv',top_k=527))
    x=np.asarray(x,np.float32);x=x if x.ndim==1 else x.mean(1);s=_t.create_stream();s.accept_waveform(sr,x);r=_t.compute(s);return [(e.name,round(e.prob,2)) for e in r][:k] if k else {e.name:e.prob for e in r}
