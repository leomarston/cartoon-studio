"""grund.py: the painted part. A glass front in the evening, hedges that are nearly black"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../blatt']
from stift import *
from mal import rausch
def cv(c): c=c.lstrip('#');return np.array([int(c[i:i+2],16) for i in(0,2,4)],np.float32)
def flaeche(im,P,c0,c1,w=90,n=0.,seed=1,s=60):
    """a flat piece with a slow gradient (w: direction in degrees) and paint clouds in it"""
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(np.array(P)*16).astype(np.int32)],255,cv2.LINE_AA,4)
    if not m.any(): return
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);a=math.radians(w);d=xx*math.cos(a)+yy*math.sin(a);q=d[m>0];t=np.clip((d-q.min())/(q.max()-q.min()+1),0,1)
    if n: t=np.clip(t+rausch(s,seed)*n+rausch(max(8,s//4),seed+7)*n*.35,0,1)
    k=(m/255.)[...,None];im[:]=im*(1-k)+(cv(c0)*(1-t[...,None])+cv(c1)*t[...,None])*k
RAMPE=('#020806','#07190f','#0f3a1b','#1f6526','#3f8f2c','#86c044')
def hecke(b,K,hell,seed,dichte=1.,L=(-.45,-.85)):
    """leaves in clumps: (x,y,r). hell: how much light gets to them"""
    r=random.Random(seed);D=[]
    for j,(x,y,R) in enumerate(K):
        b.fill([(x+math.cos(t)*R*q,y+math.sin(t)*R*q*.96,1) for t,q in ((t,r.choice((.96,1.0,1.03,1.06))*r.uniform(.985,1.015)) for t in np.linspace(0,6.283,int(40+R*.34)))][:-1],RAMPE[0],line=0)
        for _ in range(int(R*R*.055*dichte)):
            a=r.uniform(0,6.283);q=math.sqrt(r.random())*R*1.05;dx,dy=math.cos(a)*q,math.sin(a)*q*.94;t=(dx*L[0]+dy*L[1])/R*.62+.20+r.gauss(0,.13)+.34*math.sin(x*.03+dx*.055+j)*math.cos(dy*.06+j*2.1)+hell-(y+dy)/H*.12;D.append((t,x+dx,y+dy,j))
    D.sort(key=lambda d:d[0])
    for t,x,y,j in D:
        i=int(max(0,min(5,t*5.2)))
        if i==0: continue
        s=r.uniform(5,11)*(1.2 if i<3 else .9);a=r.uniform(0,3.14);c,q=math.cos(a),math.sin(a);b.fill([(x-c*s,y-q*s,1),(x+q*s*.42,y-c*s*.42),(x+c*s,y+q*s,1),(x-q*s*.42,y+c*s*.42)],RAMPE[i],line=0)
def grund():
    im=np.zeros((H,W,3),np.float32);im[:]=cv('#0b2a2c')
    # glass: panes that lean in, clouds in the reflection
    X=[-120,250,610,985,1370,1760,2160];Y=[-90,250,560,900];u=lambda x,y:(x+(x-960)*(-.00006)*(y+100)*.9+y*-.05,y+(x-960)*.035)
    r=random.Random(4)
    for i in range(6):
        for j in range(3):
            g=9;P=[u(X[i]+g,Y[j]+g),u(X[i+1]-g,Y[j]+g),u(X[i+1]-g,Y[j+1]-g),u(X[i]+g,Y[j+1]-g)];h=r.uniform(-.1,.1);flaeche(im,P,('#7fe0d6','#63cfcb','#8ae6da')[(i+j)%3],('#2b8f96','#1f7d88','#349aa0')[(i*2+j)%3],62,.17,10+i*3+j,230)
            if (i+j)%3==0: p0,p1,p2,p3=[np.array(q) for q in P];a_,b_=r.uniform(.1,.5),r.uniform(.12,.3);S=[p0+(p1-p0)*a_,p0+(p1-p0)*(a_+b_),p3+(p2-p3)*max(0,a_+b_-.22),p3+(p2-p3)*max(0,a_-.22)];m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.array(S).astype(np.int32)],255,cv2.LINE_AA);k=cv2.GaussianBlur(m,(0,0),3)[...,None]/255.*.20;im[:]=im*(1-k)+cv('#d8fff2')*k
    # a concrete pier on the left, one side in shadow
    flaeche(im,[(-10,-10),(212,-10),(170,1100),(-10,1100)],'#cfd9c6','#86a097',70,.10,31,120);flaeche(im,[(212,-10),(268,-10),(232,1100),(170,1100)],'#4f7470','#2e4f50',90,.08,33,120)
    for y in(300,620): cv2.line(im,(-10,y-4),(208-int(y*.04),y+8),tuple(float(v) for v in cv('#73897f')),4,cv2.LINE_AA)
    im=cv2.GaussianBlur(im,(0,0),1.6);b=Blatt(lw=0)
    hecke(b,[(300,940,200),(520,1030,210),(700,1050,190),(960,1070,200),(1240,1050,220)],-.30,5,.8);hecke(b,[(20,860,150),(190,800,130),(70,1010,190)],-.02,3);hecke(b,[(330,850,90)],.10,13)
    hecke(b,[(1920,330,250),(1720,560,240),(1880,760,260),(1560,800,210),(1700,1010,260),(1440,1010,190)],-.34,8,.8);hecke(b,[(1590,470,96),(1500,660,104),(1800,250,80)],.05,9);hecke(b,[(1760,760,90),(1850,470,70)],-.04,19);hecke(b,[(1590,960,100)],-.06,23)
    a=b.a;im=auf(np.clip(im,0,255).astype(np.uint8),cv2.GaussianBlur(a,(0,0),1.5)).astype(np.float32)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);k=np.clip((yy-560)/700,0,1)*.42+np.clip((xx-1300)/900,0,1)*.30;im*=(1-k[...,None]*np.array([1.,.86,.80],np.float32));im+=(rausch(3,1)*.8+rausch(18,2)*1.4)[...,None];return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__': cv2.imwrite('/tmp/grund.jpg',grund()[...,::-1],[1,93])
