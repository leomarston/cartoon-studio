"""a school: the canteen at twelve, the yard, the roof"""
from sets3 import *
import random
def cant_back():
    w,h=int(900*Q),int(300*Q); P=Pt(w,h,130); rng=np.random.default_rng(14); P.fill(R(0,0,w,h),'#f2dc9a','#d9b06a',tex=.06); P.fill(R(0,h-430,w,430),'#5fa8a0','#3a7480',tex=.06,line=3); P.fill(R(0,h-444,w,20),'#e8604a','#a83a44',line=2.6); P.fill(R(0,h-44,w,44),'#2c4a5c',line=2.6)
    # the hatch where the food comes from
    x,y,ww,hh=w/2-560,240,1120,380; P.fill(R(x-36,y-36,ww+72,hh+60),'#c8d2d2','#8294a0',tex=.05,line=4); P.fill(R(x,y,ww,hh),'#3c3550','#59415a',tex=.05,line=4)
    for i in range(3): P.fill(R(x+50+i*350,y+60,300,18),'#8a93a4',line=2.4); [P.fill(R(x+66+i*350+j*66,y+60-t,52,t),('#d85a4a','#e8c45a','#7fb0a4','#c8d2d2')[int(rng.integers(0,4))],'#5a4660',tex=.05,line=2.2) for j,t in enumerate(rng.uniform(26,56,4))]
    for i in range(5): xx=x+120+i*220; P.line([(xx,y),(xx,y+70)],5,'#22202e'); P.fill([(xx-50,y+118,1),(xx-26,y+66,1),(xx+26,y+66,1),(xx+50,y+118,1)],'#e8604a','#8e3242',line=3); P.fill(ring_(xx,y+122,20,12,.5),'#fff0b0',line=1.8)
    P.fill(R(x-60,y+hh+4,ww+120,34),'#dfe6e2','#93a4a8',line=3.4); 
    for i in range(6): P.fill(R(x+20+i*184,y+hh-46,150,48),'#aab6bc','#6c7c8a',line=2.6); P.fill([(x+30+i*184,y+hh-44),(x+60+i*184,y+hh-72),(x+100+i*184,y+hh-78),(x+140+i*184,y+hh-66),(x+160+i*184,y+hh-44)],('#d9d2b0','#b8a27c','#9fae8a')[i%3],'#7a6a5a',line=2.4)
    for s,x0 in((0,150),(1,w-790)):                          # tall windows with the yard behind
        for k in range(2):
            x=x0+k*330; P.fill(R(x-16,130-16,272,512),'#fbf3dc','#c9b89a',line=3.4); P.fill(R(x,130,240,480),'#a9dcee','#e8f4e0',tex=.04,line=3); P.fill([(x,610,1),(x,470),(x+60,430),(x+130,452),(x+190,416),(x+240,440),(x+240,610,1)],'#6fae5c','#3f7a50',tex=.07); P.fill(R(x-16,610,272,24),'#fbf3dc','#c9b89a',line=3.); P.fill([(x+20,260),(x+60,236),(x+110,244),(x+150,262),(x+120,282),(x+50,284)],'#ffffff',a=.8); P.line([(x+120,130),(x+120,610)],10,'#fbf3dc'); P.line([(x,330),(x+240,330)],10,'#fbf3dc')
    for i in range(9): xx=60+i*320; P.fill([(xx,0,1),(xx+110,0,1),(xx+55,86,1)],('#e8604a','#f2c23c','#5fa8a0')[i%3],line=2.6); P.fill([(xx+150,0,1),(xx+260,0,1),(xx+205,86,1)],('#f2c23c','#5fa8a0','#e8604a')[i%3],line=2.6)
    P.air(w*.5,h*.4,1000,520,'#fff4cc',.30); P.air(0,h,900,700,'#2a3a5c',.32); P.air(w,h,900,700,'#2a3a5c',.32); return P.out()
def cant_side(s):
    def fn():
        w,h=int(600*Q),int(300*Q); P=Pt(w,h,134+s); rng=np.random.default_rng(20+s); P.fill(R(0,0,w,h),'#ecd08c','#c89c60',tex=.06); P.fill(R(0,h-430,w,430),'#5fa8a0','#3a7480',tex=.06,line=3); P.fill(R(0,h-444,w,20),'#e8604a','#a83a44',line=2.6); P.fill(R(0,h-44,w,44),'#2c4a5c',line=2.6)
        for i in range(8): x=80+i*220+rng.uniform(-20,20); y=130+rng.uniform(-20,150); c=('#fbf3dc','#f6e2e0','#e2eef2')[i%3]; P.fill([(x,y,1),(x+170,y+rng.uniform(-10,10),1),(x+168,y+130,1),(x+3,y+126,1)],c,line=2.2); q=i%4; P.fill([(x+30,y+100),(x+60,y+40),(x+100,y+30),(x+140,y+100)] if q<2 else ring_(x+85,y+66,38,12),('#e8604a','#5fa8a0','#f2c23c','#7a5aa0')[q],line=2.4)
        if s: P.fill(R(w-560,230,360,h-274),'#a8573f','#6d3444',tex=.05,line=4); P.line([(w-380,230),(w-380,h-44)],5); [P.fill(ring_(w-380+d,430,44,18),'#a9dcee','#7fb0c8',line=3.4) for d in(-90,90)]
        P.air(w*.5,h*.3,900,420,'#fff0c0',.22); P.air(w if not s else 0,h,900,700,'#2a3a5c',.4); return P.out()
    return cached('cside%d'%s,fn)
def cant_floor():
    s_=2.; w,h=int(900*s_),int(600*s_); P=Pt(w,h,138); q=96
    for i in range(int(w/q)+1):
        for j in range(int(h/q)+1): P.fill(R(i*q,j*q,q,q),('#e4d8b8','#c98a6a')[(i+j)%2],('#c0ae96','#9a5f56')[(i+j)%2],tex=.07,line=1.4,lc='#7a5048')
    P.air(w/2,h*.2,700,420,'#fff4cc',.35); P.air(w/2,h,1100,420,'#2a2a4c',.36); return P.out()
def cant_ceil(): w,h=1200,800; P=Pt(w,h,139); P.fill(R(0,0,w,h),'#f0e4bc','#c8b48c',tex=.05); [P.fill(R(120+i*400,60+j*260,240,44),'#fffbe0','#fff0b0',line=3) for i in range(3) for j in range(3)]; [P.line([(0,y),(w,y)],2,'#b09a78') for y in range(0,800,100)]; return P.out()
def canteen(cam):
    """900 wide, 300 high, back wall at z=-300 with the hatch"""
    d=np.zeros((H,W,3),np.float32); d[:]=(60,70,96); F=cached('cfloor',cant_floor); q=F.shape[0]//4; hang(d,cam,'cceil',cached('cceil',cant_ceil),(-450,300,-300),(900,0,0),(0,0,600))
    for i in range(4): hang(d,cam,'cfl_%d'%i,F[i*q:(i+1)*q],(-450,0,-300+i*150),(900,0,0),(0,0,150))
    B=cached('cback',cant_back); k=B.shape[1]//3
    if cam.p[2]<290 and cam.f[2]>-.3: S_=cant_side(1); k2=S_.shape[1]//3; [hang(d,cam,'cfr%d'%i,S_[:,i*k2:(i+1)*k2],(450-i*300,300,300),(-300,0,0),(0,-300,0)) for i in range(3)]
    for i in range(3): hang(d,cam,'cb%d'%i,B[:,i*k:(i+1)*k],(-450+i*300,300,-300),(300,0,0),(0,-300,0))
    for s in(0,1):
        S_=cant_side(s); k2=S_.shape[1]//3
        for i in range(3): hang(d,cam,'cs%d%d'%(s,i),S_[:,i*k2:(i+1)*k2],(-450,300,300-i*200) if not s else (450,300,-300+i*200),(0,0,-200 if not s else 200),(0,-300,0))
    return np.clip(d,0,255).astype(np.uint8)
# ------------------------------------------------ outside
def daysky(cam):
    """blue by height, clouds that stand still in the world"""
    w,h=240,135; xx,yy=np.meshgrid((np.arange(w)+.5)*W/w,(np.arange(h)+.5)*H/h); D=cam.r[None,None]*(xx-cam.cx)[...,None]-cam.u[None,None]*(yy-cam.cy)[...,None]+cam.f[None,None]*cam.F; e=D[...,1]/np.linalg.norm(D,axis=-1); az=np.degrees(np.arctan2(D[...,0],-D[...,2])); t=np.clip(e/.62,0,1)[...,None]**.8; c=np.array(hx('#e4f4e6'))*(1-t)+np.array(hx('#4ea6d6'))*t; c=cv2.resize(c.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); a=np.dstack([np.clip(c,0,255).astype(np.uint8),np.full((H,W),255,np.uint8)]); 
    im=np.ascontiguousarray(a[:,:,:3]); r=random.Random(4)
    for k in range(22):
        A=math.radians(r.uniform(-180,180)); E=r.uniform(.12,.50); q0=cam.p+V(math.sin(A),E,-math.cos(A))*3000
        if (q0-cam.p)@cam.f<200: continue
        q=cam.pr(q0)[0]; s_=r.uniform(50,120)*cam.F/1200; B=[(q[0]+dx*s_,q[1]+dy*s_,rr*s_) for dx,dy,rr in((-1.5,.1,.42),(-.8,-.12,.62),(0,-.3,.84),(.8,-.1,.66),(1.5,.12,.40))]
        for dx,cl in((.12,(206,226,232)),(0,(255,255,255))): [cv2.ellipse(im,(int(x*8),int((y+dx*s_*1.4)*8)),(int(rr*1.25*8),int(rr*.62*8)),0,0,360,cl,-1,cv2.LINE_AA,3) for x,y,rr in B]
    return im.astype(np.float32)
def yard_wall():
    w,h=int(1100*2.4),int(430*2.4); P=Pt(w,h,142); rng=np.random.default_rng(9); bricks_c=('#c8644a','#b85644','#d6745a','#7a3438'); P.fill(R(0,150,w,h-150),'#c8644a','#9a4444',tex=.07,line=4); bricks(P,0,160,w,h-170,bricks_c,rng,n=420,bh=20); P.fill(R(-10,118,w+20,40),'#f0e4c8','#b8a48c',line=3.6)
    for i in range(7):
        for j in range(2): x=110+i*360; y=230+j*330; P.fill(R(x-14,y-14,218,248),'#f8efd6','#c8b698',line=3.4); P.fill(R(x,y,190,220),('#8fc8de','#f8e2a0')[(i*3+j)%4==1],'#cfe8e8',tex=.04,line=3); P.line([(x+95,y),(x+95,y+220)],9,'#f8efd6'); P.line([(x,y+100),(x+190,y+100)],9,'#f8efd6'); P.fill(R(x-24,y+234,238,18),'#f0e4c8','#b8a48c',line=2.8)
    P.fill(R(w/2-150,h-330,300,330),'#3f7a8a','#28506a',tex=.05,line=4.4); P.line([(w/2,h-330),(w/2,h)],5); [P.fill(R(w/2-120+k*140,h-290,100,120),'#a9dcee',line=3) for k in(0,1)]; P.fill(R(w/2-190,h-372,380,44),'#f0e4c8','#b8a48c',line=3.6); P.air(w/2,h,1500,240,'#3a2a5c',.3); return P.out()
def yard_ground():
    w,h=1800,1400; P=Pt(w,h,144); P.fill(R(0,0,w,h),'#b8b4a8','#8f8a92',tex=.10); r=np.random.default_rng(3)
    for c,x0,y0,x1,y1 in(('#f6efdc',200,300,1600,1100),): P.line([(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)],12,c); P.line([(900,y0),(900,y1)],12,c); P.line([(900+math.cos(a)*170,700+math.sin(a)*170) for a in np.linspace(0,6.283,40)],12,c)
    for i in range(6): P.fill(R(1240,360+i*96,96 if i%2==0 else 192,92),('#e8604a','#f2c23c','#5fa8a0')[i%3],tex=.10,line=3,lc='#f6efdc',a=.8)
    for _ in range(16): x,y=r.uniform(0,w),r.uniform(0,h); P.line([(x,y),(x+r.uniform(-60,60),y+r.uniform(20,60)),(x+r.uniform(-90,90),y+r.uniform(60,130))],2,'#6d6878',1)
    P.air(w/2,h*.1,1200,400,'#fff6d8',.3); return P.out()
def yard(cam):
    """the school wall at z=-300, 1100 wide, 430 high; the yard in front of it, open to all sides"""
    d=daysky(cam)
    G=cached('yground',yard_ground); q=G.shape[0]//4; 
    for i in range(4): hang(d,cam,'ygr%d'%i,G[i*q:(i+1)*q],(-900,0,-300+i*300),(1800,0,0),(0,0,300))
    B=cached('ywall',yard_wall); k=B.shape[1]//4
    if cam.p[2]>-300: [hang(d,cam,'yw%d'%i,B[:,i*k:(i+1)*k],(-550+i*275,430,-300),(275,0,0),(0,-430,0)) for i in range(4)]
    return np.clip(d,0,255).astype(np.uint8)
if __name__=='__main__':
    from model import Cam
    L=[canteen(Cam((0,120,330),(0,120,-100),50)),canteen(Cam((-250,60,120),(140,120,-220),56,roll=4)),canteen(Cam((100,150,-150),(-60,110,250),56)),yard(Cam((0,110,420),(0,150,-100),50)),yard(Cam((-300,60,200),(150,150,-250),54,roll=-4)),yard(Cam((0,300,350),(0,0,0),50))]
    L=[cv2.resize(i,(960,540),interpolation=cv2.INTER_AREA) for i in L]; cv2.imwrite('/tmp/act3_sets4.jpg',cv2.cvtColor(np.vstack([np.hstack(L[i:i+2]) for i in range(0,6,2)]),cv2.COLOR_RGB2BGR),[1,90])
