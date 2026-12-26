"""bild.py: the one picture. python3 bild.py <out.png>"""
from held import *
from grund import grund
b=Blatt(lw=3.1,ink=INK);b.push(-90,44,1.10,-5.,960,620);haengt(b);b.pop()
im=auf(grund(),b.a).astype(np.float32)
# the way it comes off a tape: a touch soft, colour softer than line
im=cv2.GaussianBlur(im,(0,0),.75);y=cv2.cvtColor(im/255.,cv2.COLOR_RGB2YCrCb);y[...,1:]=cv2.GaussianBlur(y[...,1:],(0,0),1.8);im=np.clip(cv2.cvtColor(y,cv2.COLOR_YCrCb2RGB)*255,0,255).astype(np.uint8)
cv2.imwrite(sys.argv[1],im[...,::-1])
