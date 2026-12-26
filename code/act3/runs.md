## film11.py
```python
import sys,subprocess,os,time
import anim
from ep11 import *
MOVE=set('a4 c2 c3 d4'.split()); ORDER=ORDER8; OUT='/home/claude/show/act3/clip11/'
# slow pushes are done on the finished picture, on ones: (from, to, where)
PUSH=dict(a1=(1.,1.06,.62,.5),a2=(1.,1.05,.5,.45),a7=(1.,1.05,.5,.4),b2=(1.,1.05,.5,.5),b8=(1.10,1.,.3,.6),b9=(1.,1.08,.5,.45),b7=(1.,1.05,.5,.4),c1=(1.07,1.,.5,.6),d1=(1.,1.16,.5,.5),d3=(1.12,1.,.5,.6),e3=(1.,1.06,.5,.45),e4=(1.,1.05,.5,.5),f1=(1.,1.06,.5,.55),f2=(1.,1.05,.55,.6),f3=(1.,1.05,.5,.5),f4=(1.,1.07,.6,.45))
def one(n):
    N,fn=E8[n]; t=time.time(); tmp=OUT+n+'_t.mp4'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-color_range','tv',tmp],stdin=subprocess.PIPE); im=None
    for f in range(N):
        if im is None or f%2==0 or n in MOVE or (n=='b6' and f>66): im=fn(f)
        o=im
        if n in PUSH: a,b,cx,cy=PUSH[n]; k=a+(b-a)*E_('io',f/max(1,N-1.)); o=cv2.warpAffine(im,np.float32([[k,0,cx*W*(1-k)],[0,k,cy*H*(1-k)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        p.stdin.write(np.ascontiguousarray(o).tobytes())
    p.stdin.close(); p.wait(); assert p.returncode==0; os.rename(tmp,OUT+n+'.mp4'); print(n,N,'%.0f s'%(time.time()-t),flush=True)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    if sys.argv[1]=='join': open(OUT+'l.txt','w').write(''.join("file '%s.mp4'\n"%n for n in ORDER)); subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',OUT+'l.txt','-c','copy',OUT+'film.mp4'])
    elif sys.argv[1]=='all':
        for n in ORDER if sys.argv[2]=='a' else ORDER[::-1]:
            if os.path.exists(OUT+n+'.mp4'): continue
            lk_=OUT+n+'.lk'
            try: os.close(os.open(lk_,os.O_CREAT|os.O_EXCL))
            except FileExistsError: continue
            one(n); os.remove(lk_)
    else:
        for n in sys.argv[1:]: one(n)
```
## film12.py
```python
import sys,subprocess,os,time
import anim
from cw1 import *
MOVE=set('s5 s9 s25'.split()); ORDER=ORDW; OUT='/home/claude/show/act3/clip12/'
# slow pushes are done on the finished picture, on ones: (from, to, where)
PUSH=dict(s1=(1.,1.14,.42,.72),s2=(1.,1.07,.55,.4),s6=(1.,1.05,.5,.5),s8=(1.,1.08,.5,.45),s10=(1.,1.05,.45,.4),s12=(1.,1.05,.45,.55),s13=(1.,1.06,.5,.4),s14=(1.,1.06,.45,.5),s15=(1.05,1.,.5,.5),s16=(1.,1.05,.5,.5),s18=(1.,1.06,.5,.5),s22=(1.,1.07,.45,.5),s24=(1.10,1.,.5,.5))
def one(n):
    N,fn=W1[n]; t=time.time(); tmp=OUT+n+'_t.mp4'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-color_range','tv',tmp],stdin=subprocess.PIPE); im=None
    for f in range(N):
        if im is None or f%2==0 or n in MOVE : im=fn(f)
        o=im
        if n in PUSH: a,b,cx,cy=PUSH[n]; k=a+(b-a)*E_('io',f/max(1,N-1.)); o=cv2.warpAffine(im,np.float32([[k,0,cx*W*(1-k)],[0,k,cy*H*(1-k)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        p.stdin.write(np.ascontiguousarray(o).tobytes())
    p.stdin.close(); p.wait(); assert p.returncode==0; os.rename(tmp,OUT+n+'.mp4'); print(n,N,'%.0f s'%(time.time()-t),flush=True)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    if sys.argv[1]=='join': open(OUT+'l.txt','w').write(''.join("file '%s.mp4'\n"%n for n in ORDER)); subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',OUT+'l.txt','-c','copy',OUT+'film.mp4'])
    elif sys.argv[1]=='all':
        for n in ORDER if sys.argv[2]=='a' else ORDER[::-1]:
            if os.path.exists(OUT+n+'.mp4'): continue
            lk_=OUT+n+'.lk'
            try: os.close(os.open(lk_,os.O_CREAT|os.O_EXCL))
            except FileExistsError: continue
            one(n); os.remove(lk_)
    else:
        for n in sys.argv[1:]: one(n)
```
## shw.py
```python
import sys,cv2,numpy as np
from cw1 import *
out=sys.argv[1]; st=int(sys.argv[2]); L=[]
for n in sys.argv[3:]:
    k,fn=W1[n.split(':')[0]]; F_=range(0,k,st) if ':' not in n else [int(v) for v in n.split(':')[1].split(',')]
    for f in F_: im=cv2.resize(fn(f),(480,270),interpolation=cv2.INTER_AREA)[...,::-1].copy(); cv2.putText(im,'%s %d'%(n.split(':')[0],f),(6,18),0,.5,(60,60,255),1); L.append(im)
while len(L)%4: L.append(np.zeros_like(L[0]))
cv2.imwrite(out,np.vstack([np.hstack(L[i:i+4]) for i in range(0,len(L),4)]),[1,88])
```
