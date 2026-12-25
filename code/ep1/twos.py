"""Twelve drawings a second for the figures, twenty-four for the camera, as in television. Every drawing stands for two frames; in the second one only the camera has moved on.
Where the camera runs with somebody, or everything flies, it stays at twenty-four. frame(m,name,t) decides for every picture by itself."""
import sys,inspect
import fluff2 as _f
from ink import *
class Stop(Exception): pass
# where running or flying asks for all twenty-four: (shot, from, to)
ONES={'title':[(0,999)],'l15s':[(100,128)],'d1':[(29,50)],'i1':[(0,999)],'e4':[(0,999)],'cA':[(0,999)],'r1':[(0,999)],'cB':[(0,999)],'c2b':[(0,999)],'d5':[(0,999)],'e7b':[(0,34)],'e9s':[(6,999)],'e10':[(0,64)],'d7':[(0,34)],'d6':[(0,24)],'m6':[(180,999)],'l7':[(0,22)],'c1':[(74,999)],'c4':[(78,999)],'c5':[(0,16)],'e3':[(0,999)],'f8':[(76,999)],'d4':[(44,999)]}
_S=dict(dry=False,cam=None,ahead=0,used=False);_done=set()
def _hook():
    W=Frame.world
    if getattr(W,'_hooked',0): return
    def world(s,cam,*a,**k):
        _S['cam'] is None and _S.__setitem__('cam',tuple(cam))
        if _S['dry']: raise Stop
        return W(s,cam,*a,**k)
    world._hooked=1;Frame.world=world
def _wrap():
    """every module has its own names for KF and cuts: the first thing they give back that looks like a camera is a camera"""
    for n,m in list(sys.modules.items()):
        if n in _done or not getattr(m,'__file__',None) or not any(q in (m.__file__ or '') for q in('/show/','/ep1/','/chase2/')): continue
        _done.add(n)
        for k in('KF','cuts'):
            g=getattr(m,k,None)
            if callable(g) and not getattr(g,'_twos',0):
                def w(t,L,g=g,k=k):
                    r=g(t,L)
                    if _S['ahead'] and not _S['used'] and isinstance(r,tuple) and len(r)==3 and abs(r[0])+abs(r[1])>150 and .3<r[2]<6.5:
                        _S['used']=True
                        try: return g(t+_S['ahead'],L)
                        except Exception: return r
                    return r
                w._twos=1;setattr(m,k,w)
def cam_of(m,name,t,ahead=0):
    _hook();_wrap();_S.update(dry=True,cam=None,ahead=ahead,used=False);s=dict(_f._ST);_f.CLK[:]=[None,t,0]
    try: getattr(m,name)(t)
    except Stop: pass
    finally: _S.update(dry=False,ahead=0);_f._ST.clear();_f._ST.update(s)
    return _S['cam']
def frame(m,name,t,log=None):
    f=getattr(m,name);_hook();_wrap();ones=any(a<=t<b for a,b in ONES.get(name,()))
    if t%2==0 or ones: _f.CLK[:]=[name,t,0];_S.update(cam=None,ahead=0);log is not None and log.append('1' if ones else 'D');return f(t)
    A,B=cam_of(m,name,t-1),cam_of(m,name,t)
    if A is None and B is None: _f.CLK[:]=[name,t-1,0];log is not None and log.append('h');return None                     # no camera: the same picture once more
    if A is None or B is None: _f.CLK[:]=[name,t,0];log is not None and log.append('x');return f(t)
    d=(abs(A[0]-B[0])+abs(A[1]-B[1]))*B[2];z=abs(A[2]/B[2]-1)
    if d<.02 and z<2e-5: _f.CLK[:]=[name,t-1,0];log is not None and log.append('h');return None
    if d>90: _f.CLK[:]=[name,t,0];log is not None and log.append('x');return f(t)                                         # a cut
    for ah in(1.,1.25,1.5,2.,.8):
        C=cam_of(m,name,t-1,ah)
        if (abs(C[0]-B[0])+abs(C[1]-B[1]))*B[2]<.35+.10*d and abs(C[2]/B[2]-1)<.0007: _f.CLK[:]=[name,t-1,0];_S.update(cam=None,ahead=ah,used=False);r=f(t-1);_S['ahead']=0;log is not None and log.append('d');return r
    if d<.6 and z<.0008: _f.CLK[:]=[name,t-1,0];log is not None and log.append('s');return None                              # it creeps: nobody sees one step in two
    _f.CLK[:]=[name,t,0];log is not None and log.append('1');return f(t)
