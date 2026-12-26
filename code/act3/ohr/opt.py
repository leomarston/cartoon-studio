import sys; sys.path.insert(0,'/home/claude/ohr')
from ohr import *
import re,itertools,random
from find import find,F as FN,P,lab,info,RT
B='/home/claude/show/sfx/'; SR=32000; C={}
def ld(f,r=1.):
    if (f,r) not in C:
        x,sr=sf.read(B+f,dtype='float32'); x=x.mean(1) if x.ndim>1 else x; x=np.interp(np.arange(0,len(x)-1,r*sr/SR),np.arange(len(x)),x)[:3*SR]; X=np.fft.rfft(x); fr=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(60/np.maximum(fr,1))**6); x=np.fft.irfft(X,len(x)); e=np.abs(x); x=x[max(0,np.argmax(e>.12*e.max())-60):]; h=lv(x); C[f,r]=(x/(h+1e-6)*.16).astype(np.float32)
    return C[f,r]
def lv(x):  # how loud on a small loudspeaker: strongest 80 ms above 180 Hz
    X=np.fft.rfft(x); fr=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(180/np.maximum(fr,1))**4); y=np.fft.irfft(X,len(x)); w=int(.08*SR); c=np.concatenate([[0],np.cumsum(y*y)]); return np.sqrt((c[w:]-c[:-w]).max()/w) if len(y)>w else np.sqrt((y*y).sum()/w)
def mix(*L):
    n=max(len(x) for x,_ in L); y=np.zeros(n,np.float32)
    for x,g in L: y[:len(x)]+=x*10**(g/20)
    return y
def judge(y,want,bad):
    y=np.concatenate([np.zeros(SR//5),y,np.zeros(SR//3)]).astype(np.float32); y=y/np.abs(y).max()*.6; d=tag(y,SR,0); return sum(w*d.get(k,0) for k,w in want.items())-sum(w*d.get(k,0) for k,w in bad.items()),d
BAD={'Music':.5,'Drum machine':.7,'Drum':.4,'Heart sounds, heartbeat':.6,'Heart murmur':.6,'Knock':.35,'Door':.2,'Speech':.4,'Gunshot, gunfire':.2,'Machine gun':.3,'Heartbeat':.5}
if __name__=='__main__':
    W={'thud':({'Thump, thud':1.5,'Thunk':1,'Slam':.4,'Bang':.4,'Whack, thwack':.4,'Sound effect':.1},'thud|body_fall|inflatable|punch|metal_case|crash_wood|bookPlace|rubber_wobble_13|door_close|impactSoft|impactPlank|impactGeneric|impactPunch|wood_hitting|explosionCrunch|boom')}
    for nm,(w,rx) in W.items():
        c=[f for f in FN if re.search(rx,f) and info[list(FN).index(f),0]<3]; S=[]
        for f in c:
            for r in (.85,.65,.5):
                s,d=judge(ld(f,r),w,BAD); S.append((s,f,r))
        S.sort(reverse=True); print(nm,len(S)); [print('  %.2f %s@%s'%q) for q in S[:14]]
        T=S[:26]; R=[]; rnd=random.Random(1)
        for a,b in itertools.combinations(T,2):
            for g in (0,): s,d=judge(mix((ld(a[1],a[2]),0),(ld(b[1],b[2]),g)),w,BAD); R.append((s,a[1:],b[1:],g))
        R.sort(key=lambda q:-q[0]); [print('  %.2f %s + %s'%(q[0],q[1],q[2])) for q in R[:16]]
