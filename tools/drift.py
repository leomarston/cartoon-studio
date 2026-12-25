"""Where does the picture creep although nothing is meant to move?
python3 drift.py film.mp4 [shots.json]: every stretch of six or more drawings in which a little is new nearly everywhere.
shots.json = [[module, shot, offset, length], ...] only for the names"""
import cv2,numpy as np,sys,json
v=cv2.VideoCapture(sys.argv[1]);S=json.load(open(sys.argv[2])) if len(sys.argv)>2 else [];p=None;i=0;R=[]
while True:
    ok,f=v.read()
    if not ok: break
    if i%2==0:
        g=cv2.cvtColor(cv2.resize(f,(480,270),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.int16)
        if p is not None: d=np.abs(g-p);R.append((i,(d>14).mean(),(cv2.resize((d>8).astype(np.float32),(16,9),interpolation=cv2.INTER_AREA)>.02).mean()))
        p=g
    i+=1
name=lambda q:next((f'{s} {q-o}' for m,s,o,l in S if o<=q<o+l),'')
run,tot=[],0
for r in R+[(10**9,1,1)]:
    if .008<r[1]<.17 and r[2]>.42: run.append(r);continue
    if len(run)>=6: a,b=run[0][0]-2,run[-1][0];tot+=b-a;print(f'{a}-{b} {b-a:3d} frames  {name(a)} .. {name(b)}  new {100*np.mean([q[1] for q in run]):.0f} %  in {100*np.mean([q[2] for q in run]):.0f} % of the picture')
    run=[]
print(tot,'of',i,'frames creep')
