"""the whole town, small enough to cook in"""
from sets5 import *
def tower(i):
    """one building, painted from the front: 5 px to the unit"""
    def fn():
        rng=np.random.default_rng(100+i); w,h=(300,640) if i%3==0 else (380,470) if i%3==1 else (260,820); P=Pt(w,h,i*13+5); c,c2,wl=[('#a85a4e','#6a3448','#ffd98a'),('#7a86a8','#454a74','#ffe2a0'),('#c89a78','#8a5a66','#ffd98a'),('#5f8a92','#38506e','#ffeab0'),('#8c6a98','#54407a','#ffd98a'),('#d8b89a','#9a7488','#ffcf7e'),('#6a5a88','#40346a','#ffe2a0'),('#b8706a','#74405a','#ffd98a')][i%8]
        top=40 if i%2 else 70; P.fill(R(14,top,w-28,h-top),c,c2,tex=.07,line=4)
        if i%4==0: P.fill([(60,top),(w-60,top),(w-84,top-44),(84,top-44)],c2,c2,line=4)
        elif i%4==1: P.fill(R(w*.30,top-34,w*.22,36),c2,line=4); P.line([(w*.7,top),(w*.7,4)],4,'#2a2040')
        elif i%4==2: P.fill([(14,top),(w/2,top-62),(w-14,top)],c2,line=4)
        else: P.fill(R(w*.55,top-30,w*.25,32),c2,line=4); [P.line([(w*.2+k*16,top),(w*.2+k*16,top-26)],3,'#2a2040') for k in range(3)]
        P.fill(R(8,top-6,w-16,16),'#d8c4b8' if i%2 else c2,line=3.4); cols=4 if w>280 else 3; ww=(w-70)/cols-16
        for r in range(int((h-top-60)/58)):
            for k in range(cols):
                if rng.random()<.92: lit=rng.random()<.45; P.fill(R(38+k*(ww+16),top+34+r*58,ww,34),wl if lit else '#2b2c4c','#e8a85a' if lit else '#454a6e',tex=.03,line=2.2)
        P.fill(R(14,top,34,h-top),'#ffe8c0',a=.14); P.fill(R(w-70,top,56,h-top),'#1c1040',a=.22); return P.out()
    return cached('tw%d'%i,fn)
def ground6():
    def fn():
        w=h=1400; P=Pt(w,h,61); P.fill(R(0,0,w,h),'#4c4a68','#4c4a68',tex=.08); rng=np.random.default_rng(4)
        for a in range(7):
            for b in range(7): x,y=a*200+22,b*200+22; k=rng.random(); P.fill(R(x,y,156,156),'#6f9a68' if k<.22 else '#8a8098','#4f7a62' if k<.22 else '#6c6482',tex=.08,line=3); [P.fill([(x+rng.uniform(16,140)+13*math.cos(t),y+rng.uniform(16,140)*0+rng.uniform(20,130)+13*math.sin(t)) for t in np.linspace(0,6,9)],'#3f6a54') for _ in range(5)] if k<.22 else None
        for a in range(8): [ (P.fill(R(a*200-2,j*50+8,4,26),'#e8c878'),P.fill(R(j*50+8,a*200-2,26,4),'#e8c878')) for j in range(28)]
        return P.out()
    return cached('gr6',fn)
def rows(seed,z,n=26,sp=30,x0=-390,gap=None,k=1.):
    """one street of houses across the picture: [(which, x, z, scale)]"""
    r=random.Random(seed); o=[]; x=x0
    while x<-x0:
        i=r.randrange(8); w={0:60,1:76,2:52}[i%3]*k*.62
        if not(gap and gap[0]<x+w/2<gap[1]): o.append((i,x,z+r.uniform(-6,6),k*.62*r.uniform(.85,1.2)))
        x+=w+r.uniform(2,10)
    return o
import random
CITY=[*rows(1,-330,k=1.9,x0=-900),*rows(2,-250,k=1.7,x0=-760),*rows(3,-180,k=1.35,x0=-620),*rows(4,-118,k=1.1,x0=-520,gap=(-60,60)),*rows(5,-66,k=.9,x0=-430,gap=(-96,96)),*rows(6,64,k=.72,x0=-300,gap=(-70,70)),*rows(7,112,k=.7,x0=-300),*rows(8,160,k=.62,x0=-260)]
FOG6=((206,120,126),2300.)
def put(d,cam,lst):
    rt=nz(np.cross(nz(V(cam.f[0],0,cam.f[2])),[0,1,0]))
    for i,x,z,s in sorted(lst,key=lambda t:(V(t[1],0,t[2])-cam.p)@cam.f,reverse=True):
        im=tower(i); h,w=im.shape[:2]; wu,hu=w/5*s,h/5*s*.82; hang(d,cam,'tw%d'%i,im,V(x,hu,z),(wu,0,0),(0,-hu,0),near=8,fog=FOG6)
def cityfar(cam,z=0.,lst=CITY,sk=1):
    d=np.zeros((H,W,3),np.float32); fw=nz(V(cam.f[0],0,cam.f[2])); rt=np.cross(fw,[0,1,0]); c=cam.p+fw*4000; hang(d,cam,'sky',sky(),c-rt*4300+V(0,3900,0),rt*8600,V(0,-4550,0)); G=ground6()
    for a in range(-3,3):
        for b in range(-4,2): hang(d,cam,'gr6',G,(a*560.,0,b*560.),(560,0,0),(0,0,560),near=8,fog=FOG6)
    put(d,cam,[t for t in lst if t[2]<z]); return np.clip(d,0,255).astype(np.uint8)
def citynear(im,cam,z=0.,lst=CITY): d=im.astype(np.float32); put(d,cam,[t for t in lst if t[2]>=z]); return np.clip(d,0,255).astype(np.uint8)
if __name__=='__main__':
    from ep8 import *
    T=[]
    for cam in(Cam((-40,34,330),(0,92,0),44,roll=-2),Cam((0,150,280),(0,60,-60),46)):
        im=cityfar(cam); m=Mod(); gran(dict(root=(0,48,0),che=(10,4,0),hea=(20,10,0),Rh=(-40,80,24),Lh=(34,60,30),Rk='open',Lk='open'),m); im=show(im,m,cam,LE(ground=0.,lw=4.6)); im=citynear(im,cam); T.append(cv2.resize(grade(im),(960,540),interpolation=cv2.INTER_AREA))
    cv2.imwrite('/tmp/s6.jpg',cv2.cvtColor(np.hstack(T),cv2.COLOR_RGB2BGR),[1,92])
