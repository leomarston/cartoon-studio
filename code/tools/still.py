"""where does nothing move? still.py file.mp4 ... : runs of >= 20 pictures in which hardly anything changes (zoom taken out)"""
import sys,cv2,numpy as np
for fn in sys.argv[1:]:
    c=cv2.VideoCapture(fn); prev=None; run=0; f=0; out=[]
    while 1:
        ok,im=c.read()
        if not ok: break
        if f%4==0:
            s=cv2.cvtColor(cv2.resize(im,(480,270),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
            if prev is not None:
                d=(cv2.absdiff(s,prev)>14).mean()*100
                if d<.12: run+=4
                else:
                    if run>=20: out.append((f-run-4,run))
                    run=0
            prev=s
        f+=1
    if run>=20: out.append((f-run,run))
    print(fn.split('/')[-1],f,out)
