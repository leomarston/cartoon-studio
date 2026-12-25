"""Flicker check after the WCAG / Harding idea: more than three general flashes in one second over a quarter of a 10-degree field is a fail.
A flash = a pair of opposing changes of relative luminance of 10 % or more, where the darker one is below 0.80. python3 flash.py film.mp4 ..."""
import sys,cv2,numpy as np
def lum(f): x=f[:,:,::-1].astype(np.float32)/255;x=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4);return x@np.array([.2126,.7152,.0722],np.float32)
for p in sys.argv[1:]:
    v=cv2.VideoCapture(p);L=[]
    while 1:
        ok,f=v.read()
        if not ok: break
        L.append(lum(cv2.resize(f,(96,54),interpolation=cv2.INTER_AREA)))
    L=np.array(L);n=len(L);ext=L[0].copy();d=np.zeros(L[0].shape,int);ev=[]
    up=np.zeros(n);dn=np.zeros(n)                                   # area that turns brighter / darker at each frame, measured from its last extreme
    hi=L[0].copy();lo=L[0].copy();E=np.zeros((n,)+L[0].shape,np.int8)
    for t in range(1,n):
        x=L[t];hi=np.maximum(hi,x);lo=np.minimum(lo,x);r=(x-lo>=.10)&(lo<.80)&(d<=0);f=(hi-x>=.10)&(x<.80)&(d>=0);E[t]=r.astype(np.int8)-f.astype(np.int8);d=np.where(r,1,np.where(f,-1,d));hi=np.where(r|f,x,hi);lo=np.where(r|f,x,lo)
    worst=(0,0,0,0)
    for y in range(0,54-26,9):
        for x in range(0,96-31,8):
            q=E[:,y:y+27,x:x+32].reshape(n,-1);U=(q>0).mean(1);D=(q<0).mean(1);U2=U+np.r_[0,U[:-1]];D2=D+np.r_[0,D[:-1]]  # the same place must change together, within two frames
            S=[];last=0
            for t in range(n):
                k=1 if U2[t]-D2[t]>=.25 else -1 if D2[t]-U2[t]>=.25 else 0      # a moving pattern brightens as much as it darkens, a flash does not
                if k and k!=last: S.append(t);last=k
            for a in range(len(S)):
                m=sum(1 for z in S[a:] if z<S[a]+24)/2.
                if m>worst[0]: worst=(m,S[a],x,y)
    print(p.split('/')[-1],'frames',n,'most flashes in one second:',worst[0],'from frame',worst[1],'at',worst[2:],'OK' if worst[0]<=3 else 'TOO MANY')
