"""schlag.py: talks, turns, winds up, hammers his gloves together. 3 seconds that go round.
python3 schlag.py 0 8 30 ... -> /tmp/sl.jpg ; python3 schlag.py all -> /home/claude/test/schlag.mp4 / .gif"""
from kid import *
from grund2 import grund2
from grund import cv
import subprocess
S=1080;BG=None;N=78
def d_(P,**k): return ({**P[0],**k},*P[1:])
GRIN=A_;HALB=d_(A_,m=1);OFFEN=d_(A_,m=2,hoch=5)
def mix(p,q,u):
    if isinstance(p,dict): return {k:mix(p.get(k,q.get(k)),q.get(k,p.get(k)),u) for k in {**p,**q}}
    if isinstance(p,(tuple,list)): return tuple(mix(a,c,u) for a,c in zip(p,q))
    if isinstance(p,(int,float)) and isinstance(q,(int,float)): return p+(q-p)*u
    return p if u<.5 else q
HOCH0=(dict(art='l',x=618,y=540,r=1.,m=3,boese=.6),('hoch',50,96,13.),(-12,18,-1.5),14)
HOCH1=(dict(art='l',x=646,y=582,r=7.,m=3,boese=1.2,blick=(-1,-5)),('hoch',46,6,-4.),(-16,-14,-2.6),48)
HOCH3=(dict(art='l',x=650,y=588,r=7.5,m=3,boese=1.4,blick=(-1,-5)),('hoch',36,-16,-7.),(-14,2,-1.8),46)
# (from this frame on, drawing). Everything on twos unless it says otherwise
PLAN=[(0,GRIN),(6,HALB),(8,OFFEN),(14,HALB),(16,GRIN),(20,HALB),(22,OFFEN),(27,HALB),(29,GRIN),
 (34,({**V_[0]},('steigt',),(0,48,0.),-4)),(36,(dict(art='l',x=602,y=524,r=-1.,m=0),('mitte',2,60,-5.),(-7,38,-.6),-20)),(38,B_),(41,(d_(B_,y=516,m=1)[0],('mitte',-10,-10,1.,1),(-10,29,-1.),-31)),(43,(d_(B_,y=516,m=0)[0],('mitte',-6,-4,0.,2),(-9,30,-1.),-28)),
 (47,HOCH0),(49,HOCH1),(51,mix(HOCH1,C_,.6)),(53,C_),(56,mix(C_,HOCH3,.25)),(59,mix(C_,HOCH3,.5)),(62,HOCH3),
 (65,(dict(art='l',x=640,y=580,r=7.,m=0,boese=1.4),('wisch',0),(-16,4,-2.),40)),(66,D_)]
_c={}
def zeichnung(P):
    k=repr(P)
    if k not in _c: _c[k]=roh(P)
    return _c[k]
def stern(im,cx,cy,R,seed,tint,x=1.):
    """the burst: everything turns the colour of the light, a ragged white star in the middle. R: how far it's got (1 = the edges)"""
    g=np.dot(im.astype(np.float32),[.30,.55,.15])/255.;t=np.linspace(0,1,256);ra=np.stack([np.interp(t,[0,.35,.75,1],[cv(c)[k] for c in('#7a1e00','#ff6a00','#ffb01e','#fff0a0')]) for k in range(3)],1);a=ra[np.clip((g*.9+.22)*255,0,255).astype(np.uint8)];o=im*(1-tint)+a*tint
    if R>0:
        r=np.random.default_rng(seed);n=720;th=np.zeros(n)
        for m,h,w in((26,.55,5.),(46,.30,3.),(70,.16,2.)):
            for _ in range(m): c=r.integers(0,n);q=np.abs((np.arange(n)-c+n//2)%n-n//2);th=np.maximum(th,h*r.uniform(.4,1.)*np.clip(1-q/(w*r.uniform(.7,1.5)),0,1)**1.2)
        yy,xx=np.mgrid[0:S//2,0:S//2].astype(np.float32);xx=xx*2-cx;yy=yy*2-cy;d=np.hypot(xx/1.12,yy)/620.;an=((np.arctan2(yy,xx)/6.2832)%1.)*n;i=an.astype(int)%n;ed=R*(.62+th[i]*1.05);w_=np.clip((ed-d)/(.10+.07*R),0,1);w_=cv2.resize(cv2.GaussianBlur(w_.astype(np.float32),(0,0),1.1),(S,S),interpolation=cv2.INTER_LINEAR)[...,None]
        y_=np.clip(w_*2.2,0,1);o=o*(1-y_)+cv('#ffd23c')*y_*(1-np.clip(w_*2.2-.7,0,1))+cv('#fffdf2')*y_*np.clip(w_*2.2-.7,0,1)
    return np.clip(o*x+0,0,255).astype(np.uint8)
def funkeln(b,x,y,r,a=0):
    P=[]
    for i in range(8): q=r*(1. if i%2==0 else .16)*(1. if i%4==0 or i%2 else .62);t=math.radians(i*45+a);P.append((x+math.cos(t)*q,y+math.sin(t)*q,1))
    b.fill(P,'#fffbe0',line=0)
def fertig(im):
    im=cv2.GaussianBlur(im,(0,0),.7);y=cv2.cvtColor(im.astype(np.float32)/255.,cv2.COLOR_RGB2YCrCb);y[...,1:]=cv2.GaussianBlur(y[...,1:],(0,0),1.5);return np.clip(cv2.cvtColor(y,cv2.COLOR_YCrCb2RGB)*255,0,255).astype(np.uint8)
def frame(f):
    global BG
    if BG is None: BG=grund2()
    P=[p for t,p in PLAN if t<=f][-1];sh=(0,0)
    if f>=74: P=GRIN
    im=auf(BG,zeichnung(P))
    if 56<=f<62:
        b=Blatt(lw=3.3,ink=INK);b.push(420,0);u=(f-56)//2;funkeln(b,356,640,(40,92,54)[u],(0,8,16)[u]);b.pop();im=auf(im,b.a[:,420:1500])
    if f==65: 
        b=Blatt(lw=3.3,ink=INK);b.push(420,0);[b.line([(x,y),(x+34,y+190),(x+90,y+350)],5.,'#ffffff',ends=(0,.1)) for x,y in((60,-60),(330,-40),(400,80))];b.pop();im=auf(im,b.a[:,420:1500])
    if f==66: im=stern(im,352,600,.30,1,.35)
    if f>=67:
        k=f-67;R,t=[(.62,1.),(1.05,1.),(1.05,1.),(1.32,1.),(1.32,1.),(1.18,1.),(1.18,1.),(.0,.62),(.0,.42),(0,.24),(0,.10)][k];im=stern(im,400+min(k,3)*46,590-min(k,3)*16,R,2+k//2 if k else 1,t)
    im=fertig(im)
    if f in(66,67,68,69,70): a=(16,14,10,7,4)[f-66];M=np.float32([[1.03,0,-16+(a if f%2 else -a)*.6],[0,1.03,-16+(a if f%2==0 else -a)]]);im=cv2.warpAffine(im,M,(S,S),borderMode=cv2.BORDER_REPLICATE)
    return im
if __name__=='__main__':
    O='/home/claude/test/'
    if sys.argv[1]=='all':
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',O+'schlag_t.mp4'],stdin=subprocess.PIPE);[p.stdin.write(np.ascontiguousarray(frame(f)).tobytes()) for f in range(N)];p.stdin.close();p.wait()==0 and os.replace(O+'schlag_t.mp4',O+'schlag.mp4')
    else:
        L=[]
        for q in sys.argv[1:]: x=np.ascontiguousarray(cv2.resize(frame(int(q)),(480,480),interpolation=cv2.INTER_AREA));cv2.putText(x,q,(8,24),0,.7,(255,255,255),2,16);L.append(x)
        while len(L)%4: L.append(L[0]*0)
        cv2.imwrite('/tmp/sl.jpg',np.vstack([np.hstack(L[i:i+4]) for i in range(0,len(L),4)])[...,::-1],[1,92])
