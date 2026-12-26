"""opens the voice model at two places: how long every sound is, and how high and how loud it is at every moment"""
import onnx
from onnx import helper as H,TensorProto as TP
from onnx.utils import Extractor
m=onnx.load('kokoro.onnx');g=m.graph;by={n.name:n for n in g.node}
for k in('/encoder/Div','/encoder/Round','/encoder/Clip','/encoder/Cast','/encoder/Squeeze','/encoder/Squeeze_1','/encoder/F0_proj/Conv','/encoder/N_proj/Conv','/encoder/Gather','/encoder/CumSum'): n=by[k];print(k,n.op_type,list(n.input),list(n.output))
use=lambda o:[n.name for n in g.node if o in n.input]
print('dur used',use(by['/encoder/Cast'].output[0]),'clip used',use(by['/encoder/Clip'].output[0]));print('f0 used',use(by['/encoder/Squeeze'].output[0]));print('n used',use(by['/encoder/Squeeze_1'].output[0]))
def cut(name,ins,outs):
    m2=onnx.ModelProto();m2.CopyFrom(m);g=m2.graph;by={n.name:n for n in g.node};f=TP.FLOAT
    if 'dur' in ins: by['/encoder/Cast'].input[0]='dur';g.input.append(H.make_tensor_value_info('dur',f,[1,'T']))
    if 'f0' in ins: by['/encoder/Reshape'].input[0]='f0';by['/encoder/Reshape_1'].input[0]='n_in';g.input.append(H.make_tensor_value_info('f0',f,[1,'F']));g.input.append(H.make_tensor_value_info('n_in',f,[1,'F']))
    del g.output[:]
    for o,s in outs: g.output.append(H.make_tensor_value_info(o,f,s))
    # keep only what the outputs need
    P={o:n for n in g.node for o in n.output};need=[];st=[o for o,_ in outs];seen=set();src=set()
    def subs(n):
        r=list(n.input)
        for a in n.attribute:
            if a.type==onnx.AttributeProto.GRAPH: r+=[x for k in a.g.node for x in subs(k)]
        return r
    while st:
        t=st.pop()
        if t in src: continue
        src.add(t)
        if t in P and id(P[t]) not in seen: seen.add(id(P[t]));st+=subs(P[t])
    K=[n for n in g.node if id(n) in seen];I=[i for i in g.initializer if i.name in src];A=[i for i in g.input if i.name in src];VI=0
    del g.node[:];g.node.extend(K);del g.initializer[:];g.initializer.extend(I);del g.input[:];g.input.extend(A);del g.value_info[:];onnx.save(m2,name);print(name,[i.name for i in A],[o for o,_ in outs],len(K))
cut('k_dur.onnx',(),[('/encoder/Div_output_0',[1,'T'])])
cut('k_mel.onnx',('dur',),[('/encoder/Squeeze_output_0',[1,'F']),('/encoder/Squeeze_1_output_0',[1,'F'])])
cut('k_voc.onnx',('dur','f0'),[('waveform',[1,'S'])])
