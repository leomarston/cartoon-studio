"""Walking, drawn. One step is: push off, reach (highest, the ears hang behind), put it down (lowest, the ears come after). The foot that stands stands still in the world.
gait(v,T,X0,X1,n,per,s,flip): v frames, from T on, n steps of per frames each. Returns (x, what to change in the pose) or None"""
import math
A=dict(b=(.22,.58,.88,1.),lift=(9.,26.,12.,0.),f=(.12,.62,.98,1.),ft=(-.30,-.10,.34,0.),up=(4.,10.,5.,0.),sy=(1.02,1.05,1.0,.90),rot=(.045,.07,.03,-.02),de=(-.14,-.26,-.10,.20),be=(.10,.28,.10,-.34),lean=(.09,.06,.02,.05))
PICK={2:(1,3),3:(0,1,3),4:(0,1,2,3)}
def gait(v,T,X0,X1,n,per,s=1.,flip=1,home=(-24.,36.),big=1.,first=0):
    t=v-T
    if t<0 or t>=n*per: return None
    m=max(2,min(4,per//2));k=t//per;j=PICK[m][min(m-1,int((t%per)*m//per))];D=(X1-X0)/n;x=X0+D*(k+A['b'][j]);near=(k+first)%2==0;g=lambda q:A[q][j]*big
    # where the feet have been put, in the world: the one that has just walked is half a step ahead
    def put(k_,foot):
        """after k_ steps"""
        last=[i for i in range(k_) if ((i+first)%2==0)==(foot==0)]
        if not last: return X0+flip*s*home[foot]
        i=last[-1];ah=0. if i==n-1 else .5;return X0+D*(i+1+ah)+flip*s*home[foot]
    F=[]
    for foot in(0,1):
        if (foot==0)==near: a,b=put(k,foot),put(k+1,foot);w=a+(b-a)*A['f'][j];F.append(((w-x)*flip/s,-3-g('lift'),A['ft'][j]))
        else:
            w=put(k,foot)
            if k==n-1 and j==3: w=X1+flip*s*home[foot]                # and at the end the other one closes up
            F.append(((w-x)*flip/s,0.,.22 if j==1 and k<n-1 else 0.))
    sg=1 if near else -1;sy=1+(A['sy'][j]-1)*big
    return x,dict(fN=F[0],fF=F[1],up=g('up'),rot=sg*g('rot')*.6),dict(sy=sy,sx=2-sy,lean=A['lean'][j]*big,de=g('de'),be=g('be'))
def on(b,G):
    """puts it on a pose"""
    x,p,q=G;b.update(p);b['sy']=b.get('sy',1.)*q['sy'];b['sx']=b.get('sx',1.)*q['sx'];b['lean']=b.get('lean',0.)+q['lean'];b['earN']=(b['earN'][0]+q['de'],b['earN'][1]+q['be'],b['earN'][2]);b['earF']=(b['earF'][0]+q['de'],b['earF'][1]+q['be'],b['earF'][2]);b['hN']=(b['hN'][0]-14*p['rot']/.04*1.,b['hN'][1],*b['hN'][2:]) if len(b.get('hN',()))>2 else b.get('hN');return x
