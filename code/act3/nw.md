# Night Wash (show bible + state)
A car wash in the desert, open all night. Heron = the manual. Capybara = everything else. Customers are never cars. No words.
Every episode: a quiet beginning (he sweeps/stands, the capybara dozes), one customer, the manual has no page for it, it goes wrong because of the rule, the capybara solves it by not being impressed, a tip goes into the jar, one last picture that turns the thing round.
Tips so far: a star (1), a small boo (2), a ring of light round the jar (3).
1 Something from far away (comet) cw1.py film12.py clip12 snd12.py cw1_mix
2 It rubs off (ghost, towel, haunted building, flamingo) cw2.py film13.py clip13 snd13.py cw2_mix
3 Good boy (small black hole) cw3.py cwhole.py film14.py clip14 snd14.py cw3_mix
Opening: op2.py filmv.py clipv sndv.py cwo_mix
Queue: chain7.sh (12,13) -> chain8.sh (14) -> chain9.sh (opening)
Finish: python3 filmNN.py join; bash mst.sh clipNN/film.mp4 /home/claude/test/<kit>_mix.wav "../out/<name>.mp4"; flash.py; ov.py; send
Ideas: 4 the tide (moon low, the sea comes to the desert for a night), 5 the invisible customer, 6 a volcano that wants to be cool, 7 lost property day (everything he ever swept), 8 the other wash across the road, 9 rain (no customers), 10 the cloud, 11 the giant's glasses, 12 the snowman in July, 13 the submarine, 14 the inspector, 15 the very old door

## film13.py
```
import sys,subprocess,os,time
import anim
from cw2 import *
MOVE=set('t10 t24'.split()); ORDER=ORD2; OUT='/home/claude/show/act3/clip13/'
# slow pushes are done on the finished picture, on ones: (from, to, where)
PUSH=dict(t1=(1.06,1.30,.30,.60),t2=(1.,1.05,.45,.45),t4=(1.,1.07,.45,.5),t5=(1.05,1.18,.42,.55),t6=(1.,1.05,.5,.5),t8=(1.,1.05,.4,.55),t9=(1.,1.06,.45,.5),t11=(1.05,1.14,.55,.5),t13=(1.05,1.14,.45,.6),t14=(1.,1.05,.7,.55),t15=(1.,1.10,.62,.45),t16=(1.,1.06,.5,.4),t18=(1.,1.06,.5,.5),t19=(1.,1.08,.55,.45),t20=(1.05,1.14,.45,.55),t22=(1.05,1.16,.45,.55),t25=(1.05,1.12,.5,.55),t26=(1.,1.05,.5,.45),t27=(1.,1.07,.5,.4),t29=(1.02,1.14,.58,.5),t31=(1.,1.06,.5,.5))
def one(n):
    N,fn=W2[n]; t=time.time(); tmp=OUT+n+'_t.mp4'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-color_range','tv',tmp],stdin=subprocess.PIPE); im=None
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
## film14.py
```
import sys,subprocess,os,time
import anim
from cw3 import *
MOVE=set('u13'.split()); ORDER=ORD3; OUT='/home/claude/show/act3/clip14/'
# slow pushes are done on the finished picture, on ones: (from, to, where)
PUSH=dict(u1=(1.04,1.24,.45,.62),u2=(1.,1.08,.5,.55),u3=(1.,1.07,.5,.5),u5=(1.05,1.14,.5,.6),u6=(1.05,1.12,.5,.6),u7=(1.02,1.10,.5,.62),u8=(1.,1.05,.5,.5),u9=(1.05,1.10,.5,.6),u10=(1.,1.07,.45,.55),u11=(1.,1.06,.5,.55),u12=(1.,1.05,.5,.5),u14=(1.,1.10,.42,.5),u15=(1.,1.05,.5,.5),u17=(1.,1.12,.36,.52),u18=(1.10,1.,.5,.6),u19=(1.05,1.10,.42,.62),u20=(1.,1.06,.5,.6),u21=(1.05,1.12,.42,.6),u22=(1.,1.10,.5,.52),u24=(1.12,1.02,.5,.6),u25=(1.,1.05,.5,.4),u26=(1.02,1.12,.32,.55),u27=(1.,1.04,.5,.4),u28=(1.,1.06,.45,.5),u29=(1.10,1.40,.40,.70),u30=(1.,1.05,.75,.35))
def one(n):
    N,fn=W3[n]; t=time.time(); tmp=OUT+n+'_t.mp4'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-color_range','tv',tmp],stdin=subprocess.PIPE); im=None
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
## filmv.py
```
import sys,subprocess,os,time
import anim
from op2 import *
MOVE=set('v2'.split()); ORDER=ORDV; OUT='/home/claude/show/act3/clipv/'
# slow pushes are done on the finished picture, on ones: (from, to, where)
PUSH=dict(v1=(1.,1.10,.42,.62),v3=(1.,1.06,.5,.5),v4=(1.06,1.,.5,.5))
def one(n):
    N,fn=OP[n]; t=time.time(); tmp=OUT+n+'_t.mp4'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-color_range','tv',tmp],stdin=subprocess.PIPE); im=None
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
## q2.sh
```
# q.sh film7.py clip7 a|b : each shot in its own process, so a fix made meanwhile is picked up
cd /home/claude/show/act3; export OMP_NUM_THREADS=1; L=$(python3 -c "
import re,sys; s=open('$1').read(); m=re.search(r'from (ep\d+|op|cw\d+) import',s).group(1); o=re.search(r'ORDER=(ORD\w+)',s).group(1); t=open(m+'.py').read(); l=re.search('^'+o+r\"='([^']+)'\",t,re.M).group(1).split(); print(' '.join(l if '$3'=='a' else l[::-1]))")
mkdir -p $2; for n in $L; do [ -e $2/$n.mp4 ] && continue; mkdir $2/$n.lk 2>/dev/null || continue; python3 $1 $n; rmdir $2/$n.lk; done
```
