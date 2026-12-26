"""seq.py film out.jpg start step count [cols] [w]: consecutive pictures, to see how it moves"""
import cv2,sys,numpy as np
f,o,a,s,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);k=int(sys.argv[6]) if len(sys.argv)>6 else 5;w=int(sys.argv[7]) if len(sys.argv)>7 else 480;c=cv2.VideoCapture(f);R=[];a and c.set(1,a)
for i in range(n):
    ok,q=c.read()
    if not ok: break
    q=cv2.resize(q,(w,w*9//16),interpolation=cv2.INTER_AREA);cv2.putText(q,str(a+i*s),(5,18),0,.55,(0,0,0),3);cv2.putText(q,str(a+i*s),(5,18),0,.55,(255,255,255),1);R.append(q);[c.grab() for _ in range(s-1)]
while len(R)%k: R.append(R[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(R[i:i+k]) for i in range(0,len(R),k)]),[1,88])
