"""grund2.py: the same corner of town, painted for the square picture. Mostly black, light only on the crowns"""
from grund import *
def busch(b,K,seed,L=(-.5,-.8)):
    """(x,y,r,how much light it gets). First the mass with a ragged edge, then dabs, dark to light"""
    r=random.Random(seed);D=[]
    for x,y,R,h in K:
        b.fill([(x+math.cos(t)*R*q,y+math.sin(t)*R*q*.95,1) for t,q in((t,r.uniform(.95,1.03)) for t in np.linspace(0,6.283,60)[:-1])],RAMPE[0],line=0)
        for _ in range(int(R*1.3)): t=r.uniform(0,6.283);q=R*r.uniform(.96,1.07);D.append((-1,x+math.cos(t)*q,y+math.sin(t)*q*.95,r.uniform(7,14)))
        for _ in range(int(R*R*.075)):
            t=r.uniform(0,6.283);q=math.sqrt(r.random());dx,dy=math.cos(t)*q,math.sin(t)*q;kl=math.sin(x*.7+dx*R*.071+dy*R*.03)*math.cos(y*.3+dy*R*.083-dx*R*.02);D.append((h+(dx*L[0]+dy*L[1])*.42+kl*.26+r.gauss(0,.10),x+dx*R,y+dy*R*.95,r.uniform(4.5,9.5)))
    D.sort(key=lambda d:d[0])
    for t,x,y,s in D:
        i=0 if t<0 else int(max(0,min(5,t*5.6)))
        if i==0 and t>=0: continue
        a=r.uniform(0,3.14);c,q=math.cos(a),math.sin(a);b.fill([(x-c*s,y-q*s,1),(x+q*s*.55,y-c*s*.55),(x+c*s,y+q*s,1),(x-q*s*.55,y+c*s*.55)],RAMPE[i],line=0)
def grund2():
    im=np.zeros((H,W,3),np.float32);im[:]=cv('#0a2a2c');X=[620,800,970,1138,1310,1480,1660];Y=[-150,20,268,522,780];u=lambda x,y:(x-(y-260)*(x-1000)*.00010,y+(x-960)*.004);r=random.Random(4);g=6
    for i in range(6):
        for j in range(4): P=[u(X[i]+g,Y[j]+g),u(X[i+1]-g,Y[j]+g),u(X[i+1]-g,Y[j+1]-g),u(X[i]+g,Y[j+1]-g)];flaeche(im,P,('#8ff0e2','#74dcd3','#9af2e2')[(i+j)%3],('#3a9da2','#2b8b93','#45abac')[(i*2+j)%3],66,.20,10+i*3+j,90)
    m=np.zeros((H,W),np.float32)
    for x,w in((900,60),(1000,26),(1250,90)): cv2.fillPoly(m,[np.array([(x,-10),(x+w,-10),(x+w-240,800),(x-240,800)],np.int32)],1.,cv2.LINE_AA)
    k=cv2.GaussianBlur(m,(0,0),4)[...,None]*.17;im[:]=im*(1-k)+cv('#e4fff6')*k
    flaeche(im,[(400,-10),(462,-10),(548,300),(548,1100),(400,1100)],'#dfe6d8','#a9bcae',80,.12,31,120);flaeche(im,[(462,-10),(560,-10),(560,340),(548,300)],'#4c9fa8','#2f7d88',80,.1,37,120);flaeche(im,[(560,-10),(628,-10),(604,1100),(536,1100)],'#cfdccb','#86a397',90,.12,33,140);cv2.line(im,(440,0),(536,320),tuple(float(v) for v in cv('#40605c')),4,cv2.LINE_AA)
    im=cv2.GaussianBlur(im,(0,0),1.5);b=Blatt(lw=0)
    busch(b,[(1330,420,190,.0),(1470,250,190,-.08),(1240,560,150,.02),(1500,560,240,-.1)],8)
    busch(b,[(660,470,95,.20),(560,420,110,.26),(450,380,120,.20),(760,520,80,.14),(1190,420,70,.30),(1250,470,80,.22)],3)
    busch(b,[(480,620,170,.10),(640,660,150,.04),(520,860,220,-.06),(760,820,220,-.16),(980,860,240,-.2),(1240,860,240,-.16),(1460,860,230,-.12),(1000,640,160,-.1)],5);b.fill([(300,900,1),(1600,900,1),(1600,1200,1),(300,1200,1)],RAMPE[0],line=0);busch(b,[(560,1060,170,-.16),(860,1080,190,-.24),(1180,1080,190,-.24),(1420,1060,170,-.18)],15);busch(b,[(1390,730,96,.26),(1480,680,70,.16),(600,560,66,.24),(470,740,90,.16),(1440,1000,90,.12)],9)
    im=auf(np.clip(im,0,255).astype(np.uint8),cv2.GaussianBlur(b.a,(0,0),1.15)).astype(np.float32);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);k=np.clip((yy-520)/620,0,1)*.40;im*=(1-k[...,None]*np.array([1.,.88,.82],np.float32));im+=(rausch(3,1)*.8+rausch(18,2)*1.2)[...,None];return np.clip(im,0,255).astype(np.uint8)[:,420:1500]
if __name__=='__main__': cv2.imwrite('/tmp/grund2.png',grund2()[...,::-1])
