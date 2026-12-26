"""casting.py: every line, many voices; then somebody listens who isn't me (a recogniser) and measures the melody"""
import sherpa_onnx as so,numpy as np,soundfile as sf,sys,re,json,time
K='kokoro-multi-lang-v1_0/';P='sherpa-onnx-pocket-tts-2026-01-26/';S='sherpa-onnx-supertonic-3-tts-int8-2026-05-11/';W='sherpa-onnx-whisper-small.en/'
def kokoro():
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=K+'model.onnx',voices=K+'voices.bin',tokens=K+'tokens.txt',lexicon=K+'lexicon-us-en.txt',data_dir=K+'espeak-ng-data',dict_dir=K+'dict'),num_threads=2)))
def pocket():
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(pocket=so.OfflineTtsPocketModelConfig(lm_flow=P+'lm_flow.onnx',lm_main=P+'lm_main.onnx',encoder=P+'encoder.onnx',decoder=P+'decoder.onnx',text_conditioner=P+'text_conditioner.onnx',vocab_json=P+'vocab.json',token_scores_json=P+'token_scores.json'),num_threads=2)))
def supertonic():
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=S+'duration_predictor.int8.onnx',text_encoder=S+'text_encoder.int8.onnx',vector_estimator=S+'vector_estimator.int8.onnx',vocoder=S+'vocoder.int8.onnx',tts_json=S+'tts.json',unicode_indexer=S+'unicode_indexer.bin',voice_style=S+'voice.bin'),num_threads=2)))
_a=None
def hoer(x,sr):
    global _a
    if _a is None: _a=so.OfflineRecognizer.from_whisper(encoder=W+'small.en-encoder.int8.onnx',decoder=W+'small.en-decoder.int8.onnx',tokens=W+'small.en-tokens.txt',num_threads=2)
    s=_a.create_stream();s.accept_waveform(sr,np.asarray(x,np.float32));_a.decode_stream(s);return s.result.text.strip()
def melodie(x,sr):
    import pyworld as pw
    f,t=pw.harvest(np.asarray(x,np.float64),sr,f0_floor=60,f0_ceil=700);v=f[f>0]
    if len(v)<8: return 0,0,0
    c=12*np.log2(v);return float(np.median(v)),float(np.std(c)),float(np.percentile(c,95)-np.percentile(c,5))
def worte(s): return re.sub(r"[^a-z ]",'',s.lower().replace('-',' ')).split()
def fehler(a,b):
    a,b=worte(a),worte(b);d=np.arange(len(b)+1)
    for i,x in enumerate(a):
        e=d.copy();d[0]=i+1
        for j,y in enumerate(b): d[j+1]=min(e[j]+(x!=y),d[j]+1,e[j+1]+1)
    return d[-1]/max(1,len(a))
