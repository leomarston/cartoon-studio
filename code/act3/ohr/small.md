# Small files that belong here (one file, four listings)

## ohr/hear.py
```
"""python3 hear.py pl8: what does a listener hear in the noises of this film? one line per 2 s, plus a list of the spots where something is heard that is never in our films"""
import sys; sys.path.insert(0,'/home/claude/ohr')
from ohr import *
import json
from scipy.signal import resample_poly
n=sys.argv[1]; E='/home/claude/test/'; x,sr=sf.read(E+n+'_fx.wav',dtype='float32'); x=x.mean(1); ev=json.load(open(E+n+'_ev.json')); tot=20*np.log10(np.sqrt((x**2).mean())+1e-9)
BADS={'Heart sounds, heartbeat':.25,'Heart murmur':.3,'Drum machine':.3,'Fart':.3,'Machine gun':.3,'Gunshot, gunfire':.35,'Speech':.3,'Throbbing':.3,'Static':.35,'Zipper (clothing)':.4}
bad=[]
for t in np.arange(0,len(x)/sr,1.):
    y=x[int(t*sr):int((t+1.6)*sr)]
    if len(y)<sr*.5: continue
    p=np.abs(y).max()
    if p<.012: 
        print('%5.0f  -'%(t*24)); continue
    d=tag(np.concatenate([y/p*.6,np.zeros(sr//4,np.float32)]),sr,0); o=sorted(d.items(),key=lambda q:-q[1])[:4]; w=sorted({e[1] for e in ev if t*24-1<=e[0]<(t+1.3)*24}); print('%5.0f %5.1f  %-70s | %s'%(t*24,20*np.log10(np.sqrt((y**2).mean())+1e-9),', '.join('%s %.2f'%(a[:18],b) for a,b in o),' '.join(w)[:90]))
    bad+=[(round(t*24),k,round(d[k],2)) for k,v in BADS.items() if d.get(k,0)>v]
print('NOT OK:',bad)

```

## ohr/lib.py
```
import sys; sys.path.insert(0,'/home/claude/ohr')
from ohr import *
import os,csv
B='/home/claude/show/sfx/'; F=sorted(glob.glob(B+'*.wav'))+sorted(glob.glob(B+'first/*.wav'))+sorted(glob.glob(B+'fc/*.flac')); RT=(1.,.72,.52,1.35)
lab=[r['display_name'] for r in csv.DictReader(open(M+'class_labels_indices.csv'))]; ix={n:i for i,n in enumerate(lab)}; P=np.zeros((len(F),len(RT),527),np.float32); info=np.zeros((len(F),4),np.float32)
for a,f in enumerate(F):
    try: x,sr=sf.read(f,dtype='float32')
    except Exception: continue
    x=x.mean(1) if x.ndim>1 else x; 
    if len(x)<50 or np.abs(x).max()<1e-4: continue
    x=x[:int(4*sr)]; pk=np.abs(x).max(); x=x/pk*.6; e=np.abs(x); on=np.argmax(e>.15*e.max())/sr; att=(np.argmax(e>.7*e.max())/sr)-on; X=np.abs(np.fft.rfft(x)); fr=np.fft.rfftfreq(len(x),1/sr); info[a]=(len(x)/sr,on,att,(X*X*fr).sum()/((X*X).sum()+1e-9))
    for b,r in enumerate(RT):
        y=x if r==1 else np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x).astype(np.float32); y=np.concatenate([np.zeros(int(sr*.2),np.float32),y,np.zeros(int(sr*.3),np.float32)]); d=tag(y,sr,0)
        for n,p in d.items(): P[a,b,ix.get(n,0)]=p
np.savez_compressed('/home/claude/ohr/lib.npz',P=P,info=info,F=np.array([f[len(B):] for f in F]),lab=np.array(lab)); print(len(F))

```

## ohr/esc.py
```
import re,csv,subprocess,os
from concurrent.futures import ThreadPoolExecutor
T=open('/tmp/LICENSE',errors='ignore').read(); rows=list(csv.DictReader(open('/tmp/esc50.csv'))); O='/home/claude/show/sfx/esc/'; os.makedirs(O,exist_ok=True); os.makedirs('/tmp/escw',exist_ok=True)
L={}
for m in re.finditer(r'\[(\d-\d+-[A-Z])\.ogg\]: clip derived from (.*?) \((http\S+)\) by (.*?) \[(CC[^\]]*)\]',T): L[m.group(1)]=m.groups()[1:]
want='sneezing footsteps clapping breathing coughing laughing snoring door_wood_knock glass_breaking thunderstorm wind siren car_horn engine fireworks rain church_bells crow hen insects sea_waves water_drops drinking_sipping can_opening door_wood_creaks train helicopter airplane cat dog cow pig frog sheep rooster crickets chirping_birds hand_saw toilet_flush pouring_water crackling_fire mouse_click clock_alarm clock_tick'.split()
want=[w for w in want if w not in('mouse_click','clock_alarm','clock_tick','helicopter','rooster','crickets')]
J=[]
for r in rows:
    if r['category'] in want:
        k=r['filename'].rsplit('-',1)[0]; l=L.get(k)
        if l and l[3] in('CC0','CC-BY'): J.append((r['category'],r['filename'],l))
def go(j):
    c,f,l=j; o=O+'%s_%s.flac'%(c,f.rsplit('-',1)[0].replace('-','_'))
    if os.path.exists(o): return 1
    w='/tmp/escw/'+f; subprocess.run(['curl','-sS','-m','60','-o',w,'https://raw.githubusercontent.com/karolpiczak/ESC-50/master/audio/'+f])
    ok=subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-c:a','flac',o]).returncode==0; os.path.exists(w) and os.remove(w); return ok
with ThreadPoolExecutor(8) as p: R=list(p.map(go,J))
open(O+'CREDITS.md','w').write('# Recordings from ESC-50 (only the ones that are CC0 or CC BY 3.0)\n'+'\n'.join('- %s %s: %s (%s) by %s [%s]'%(c,f,*l) for c,f,l in J)); print(len(J),sum(map(bool,R)))

```

## t12.py
```
from ep8 import *; from cast7 import *; from sets6 import *
EV7=tint(PAL,(1.03,.97,.92),(.84,.74,.96)); T=[]
L7=lambda **k:look(**{**dict(l=(.1,.72,.62),g0=0,lw=4.8,rim=((-.2,.5,-.8),.64,'#ffd9a0',.8),pal=EV7),**k})
def giant(m,p,k=1.5,roof=1,rk=1.):
    q=dict(GD); q.update(p); i0=m.snap(); _,o=gran(q,m); 
    if roof: roofhat(m,o['head']+o['Rh']@V(0,12.4,-1),o['Rh']@rot(0,0,-7),.92*rk)
    r=q['root']; rescale(m,i0,k,(r[0],0,r[2])); return o
if __name__=='__main__':
    cam=Cam((-60,26,360),(0,118,0),46,roll=-3); im=cityfar(cam); m=Mod(); giant(m,dict(root=(0,48,0),che=(10,4,0),hea=(20,10,0),Rh=(-40,80,24),Lh=(34,60,30),Rk='open',Lk='open')); im=show(im,m,cam,L7(ground=0.,lw=4.6)); im=citynear(im,cam); T.append(grade(im))
    cam=Cam((0,190,300),(0,54,-10),46); im=cityfar(cam); m=Mod(); stadium(m,(70,0,34),1.,1); o=giant(m,dict(root=(-20,48,-40),che=(30,20,0),hea=(40,26,0),Lh=(26,84,10),Rh=(-46,60,-20),Lk='fist',Lf=(.4,-.8,.4)),roof=1); h=V(-20+(26+20)*1.5,84*1.5,-40+50*1.5); crane(m,h+V(0,2,0),(.05,-1,.0),1.1,58); im=show(im,m,cam,L7(ground=0.,lw=4.6)); im=citynear(im,cam,60); T.append(grade(im))
    cam=Cam((0,60,260),(0,50,0),40); m=Mod(); sodaboy(dict(root=(-90,60,0),Rh=(-130,90,14),Lh=(-52,70,14),Ra=(-100,9,0),La=(-80,9,0),face=dict(mouth='grins',brow=(-1,.6))),m); wtower(m,(-10,0,0),None,1.4); busb(m,(50,0,20),rot(60),2.4); treeb(m,(90,0,0),2.); roofhat(m,(110,60,0),rot(20),1.2); T.append(grade(show(np.full((H,W,3),(226,214,190),np.uint8),m,cam,L7())))
    cam=Cam((40,80,120),(0,30,0),46); m=Mod(); stadium(m,(0,0,0),1.2,1); T.append(grade(show(np.full((H,W,3),(226,214,190),np.uint8),m,cam,L7())))
    T=[cv2.resize(t,(960,540),interpolation=cv2.INTER_AREA) for t in T]; cv2.imwrite('/tmp/t12.jpg',cv2.cvtColor(np.vstack([np.hstack(T[:2]),np.hstack(T[2:])]),cv2.COLOR_RGB2BGR),[1,92])

```

## mst.sh
```
# mst.sh film.mp4 mix.wav out.mp4 [gain dB]
ffmpeg -v error -y -i "$1" -i "$2" -map 0:v -map 1:a -c:v copy -af "volume=${4:-0}dB,aresample=192000,alimiter=limit=${5:-0.70}:attack=3:release=80:level=false,aresample=48000" -c:a aac -b:a 256k -shortest -movflags +faststart "$3"
ffmpeg -hide_banner -i "$3" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2

```
