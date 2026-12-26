"""the gym, on the night of the dance"""
from sets6 import *
from sets3 import ring_,cached
GX,GH,GZ=520.,380.,-380.
def gym_back():
    w,h=int(1040*2.6),int(380*2.6); P=Pt(w,h,170); rng=np.random.default_rng(31); P.fill(R(0,0,w,h),'#4c4a86','#33306a',tex=.06); P.fill(R(0,h-300,w,300),'#6a3f74','#43285c',tex=.06,line=3); P.fill(R(0,h-312,w,16),'#e8b04a','#a8683a',line=2.6)
    # the stage
    x,y,ww,hh=w/2-520,170,1040,h-170-150; P.fill(R(x-40,y-46,ww+80,hh+60),'#d89a4a','#8a5240',tex=.06,line=4); P.fill(R(x,y,ww,hh),'#2a1840','#1a1030',line=4)
    for s in(0,1):
        for i in range(9): x0=x+(i*46 if s==0 else ww-(i+1)*46); P.fill([(x0,y,1),(x0+46,y,1),(x0+44+6*math.sin(i),y+hh,1),(x0-2+6*math.sin(i),y+hh,1)],('#c8344a','#a82848')[i%2],('#7c1c40','#64183a')[i%2],tex=.05,line=2.4)
    for i in range(10): x0=x+i*104; P.fill([(x0,y-4,1),(x0+104,y-4,1),(x0+92,y+66),(x0+52,y+92),(x0+12,y+66)],'#d83c50','#8a2044',line=2.8)
    P.fill(R(x-60,h-166,ww+120,166),'#b8783c','#6a3e3a',tex=.09,line=4); [P.line([(x-60+i*146,h-150),(x-60+i*146,h)],2.4,'#4a2a34') for i in range(1,8)]; P.fill(R(x-70,h-178,ww+140,26),'#f0c070','#b07a4a',line=3.4)
    for s,x0 in((0,70),(1,w-590)):                         # moon in the high windows, bars under them
        for k in range(2):
            a=x0+k*270; P.fill([(a,300,1),(a,130)]+[(a+110-110*math.cos(t),130-86*math.sin(t)) for t in np.linspace(.25,2.9,7)]+[(a+220,130),(a+220,300,1)],'#1c2454','#3a4a8e',tex=.05,line=4)
            if (s,k)==(1,0): P.fill(ring_(a+120,170,54,24),'#fff4cc','#f2dc9a',tex=.04); P.fill(ring_(a+100,158,9,10),'#e8cf90'); P.fill(ring_(a+138,186,12,10),'#e8cf90')
            [P.fill(ring_(a+rng.uniform(14,200),rng.uniform(90,280),2.6,7),'#fff8d8') for _ in range(9)]; P.line([(a+110,46),(a+110,300)],7,'#5a5490'); P.line([(a,200),(a+220,200)],7,'#5a5490'); P.fill(R(a-14,300,248,18),'#8a80b8','#5a5490',line=2.6)
        P.fill(R(x0+20,h-560,18,500),'#d8a05a','#8a5a48',line=2.4); P.fill(R(x0+470,h-560,18,500),'#d8a05a','#8a5a48',line=2.4); [P.fill(R(x0+20,h-540+i*52,468,15),'#f0c07a','#b07a50',tex=.04,line=2.2) for i in range(9)]
    P.air(w/2,h*.5,900,500,'#a86ad0',.18); P.air(0,h,900,700,'#140c30',.4); P.air(w,h,900,700,'#140c30',.4); return P.out()
def gym_side(s):
    def fn():
        w,h=int(760*2.4),int(380*2.4); P=Pt(w,h,174+s); rng=np.random.default_rng(40+s); P.fill(R(0,0,w,h),'#46447e','#2c2a5e',tex=.06); P.fill(R(0,h-277,w,277),'#643a6e','#3c2454',tex=.06,line=3); P.fill(R(0,h-288,w,14),'#e8b04a','#a8683a',line=2.6)
        for k in range(4):
            a=120+k*420; P.fill(R(a,60,250,230),'#1c2454','#3a4a8e',line=4); P.line([(a+125,60),(a+125,290)],7,'#5a5490'); P.line([(a,175),(a+250,175)],7,'#5a5490'); [P.fill(ring_(a+rng.uniform(14,236),rng.uniform(74,270),2.6,7),'#fff8d8') for _ in range(8)]
        P.fill(R(w/2-190,h-430,380,430),'#2f6a7c','#1c3c58',tex=.05,line=4.4) if s else (P.fill(R(w/2-240,h-660,480,300),'#f4ecdc','#b8a8b8',line=4),P.fill(R(w/2-80,h-520,160,110),'#f4ecdc','#b8a8b8',line=4),P.line([(w/2-80,h-360),(w/2+80,h-360)],8,'#e8604a'))
        if s: P.line([(w/2,h-430),(w/2,h)],5); [P.fill(ring_(w/2+d*70,h-280,38,14),'#9ac8d8',line=3) for d in(-1,1)]
        P.air(w/2,h,1500,300,'#140c30',.4); return P.out()
    return cached('gside%d'%s,fn)
def gym_floor():
    w,h=2080,1520; P=Pt(w,h,178); rng=np.random.default_rng(6); P.fill(R(0,0,w,h),'#a86a48','#7a4448',tex=.06)
    for i in range(0,w,52): P.fill(R(i,0,52,h),('#b87850','#a0624a','#ae6e4a','#96584a')[int(rng.integers(0,4))],tex=.06,a=.7); P.line([(i,0),(i,h)],1.6,'#5a3038')
    for _ in range(120): x,y=int(rng.integers(0,w//52))*52,rng.uniform(0,h); P.line([(x,y),(x+52,y)],1.6,'#5a3038')
    P.line([(w/2+math.cos(a)*260,h/2+math.sin(a)*260) for a in np.linspace(0,6.283,50)],14,'#f0e4d0'); P.line([(w/2,0),(w/2,h)],14,'#f0e4d0'); P.line([(90,90),(w-90,90),(w-90,h-90),(90,h-90),(90,90)],14,'#5ab0c8'); P.line([(90,h/2-300),(560,h/2-300),(560,h/2+300),(90,h/2+300)],12,'#e8604a'); P.line([(w-90,h/2-300),(w-560,h/2-300),(w-560,h/2+300),(w-90,h/2+300)],12,'#e8604a'); return P.out()
def gym(cam):
    d=np.zeros((H,W,3),np.float32); d[:]=(30,24,56); C_=np.zeros((8,8,4),np.uint8); C_[:]=(38,32,72,255); hang(d,cam,'gce',C_,(-GX,GH,GZ),(2*GX,0,0),(0,0,-GZ*2)); F=cached('gfloor',gym_floor); q=F.shape[0]//4
    for i in range(4): hang(d,cam,'gfl%d'%i,F[i*q:(i+1)*q],(-GX,0,GZ+i*190),(2*GX,0,0),(0,0,190))
    B=cached('gback',gym_back); k=B.shape[1]//3; [hang(d,cam,'gb%d'%i,B[:,i*k:(i+1)*k],(-GX+i*2*GX/3,GH,GZ),(2*GX/3,0,0),(0,-GH,0)) for i in range(3)]
    for s in(0,1): S_=gym_side(s); k2=S_.shape[1]//3; [hang(d,cam,'gs%d%d'%(s,i),S_[:,i*k2:(i+1)*k2],(-GX,GH,-GZ-i*760/3) if not s else (GX,GH,GZ+i*760/3),(0,0,-760/3 if not s else 760/3),(0,-GH,0)) for i in range(3)]
    return np.clip(d,0,255).astype(np.uint8)
BALL=V(0,300,-60)
_RD=[(a+ (i%2)*.12,e,random.Random(i*31+int(a*10)).uniform(.8,1.3)) for i,e in enumerate((-1.2,-.95,-.72,-.5,-.3,-.12,.05)) for a in np.arange(0,6.283,(.95,.62,.48,.42,.40,.40,.44)[i])]
def dots(im,cam,g,col_='#ffe9c0',a=.62,spin=.011):
    """what the mirror ball throws round the room"""
    b=np.zeros((H//3,W//3),np.uint8)
    for az,e,s in _RD:
        A=az+g*spin; d=V(math.cos(e)*math.sin(A),math.sin(e),math.cos(e)*math.cos(A)); ts=[]; 
        if d[1]<0: ts.append((-BALL[1]/d[1],0))
        if d[2]<0: ts.append(((GZ+2-BALL[2])/d[2],1))
        if abs(d[0])>1e-3: ts.append(((GX-2)*math.copysign(1,d[0])/d[0],2))
        if d[2]>0: ts.append(((-GZ-BALL[2])/d[2],3))
        t,w_=min(ts); 
        if w_==3: continue
        p=BALL+d*t; z=(p-cam.p)@cam.f
        if z<20: continue
        q=cam.pr(p)[0]; r_=9*s*cam.F/z; n_=(V(0,1,0),V(0,0,1),V(-math.copysign(1,d[0]),0,0))[w_]; vz=abs(n_@nz(p-cam.p)); rx,ry=(r_,r_*max(.16,vz)) if w_!=2 else (r_*max(.16,vz),r_)
        if -60<q[0]<W+60 and -60<q[1]<H+60: cv2.ellipse(b,(int(q[0]/3*8),int(q[1]/3*8)),(max(4,int(rx/3*8)),max(4,int(ry/3*8))),0,0,360,int(150+80*math.sin(az*7+e*9)),-1,cv2.LINE_AA,3)
    b=cv2.GaussianBlur(b,(0,0),1.1); m=cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)[...,None]/255*a; return np.clip(255-(255-im.astype(np.float32))*(1-m*hx(col_)/255),0,255).astype(np.uint8)
def wash(im,c,a=.35):
    """coloured light over everything"""
    k=(hx(c)/255.)[None,None]; return np.clip(im.astype(np.float32)*((1-a)+a*k*1.5),0,255).astype(np.uint8)
def school_night(cam):
    d=np.zeros((H,W,3),np.float32); d[:]=(26,30,76); S9=cached('nsky',nsky); fw=nz(V(cam.f[0],0,cam.f[2])); rt=np.cross(fw,[0,1,0]); c=cam.p+fw*4000; hang(d,cam,'nsky',S9,c-rt*4600+V(0,4000,0),rt*9200,V(0,-4700,0)); G=cached('ngr',ngr); hang(d,cam,'ngr',G,(-1400,0,-700),(2800,0,0),(0,0,1500)); im=cached('gymout',gymout); hang(d,cam,'gymout',im,(-560,520,-300),(1120,0,0),(0,-520,0)); return np.clip(d,0,255).astype(np.uint8)
def nsky():
    w,h=2400,1300; P=Pt(w,h,181); g=('#141a48','#2a2f6e','#4a4590','#7a5a9c'); [P.fill(R(0,i*433,w,436),g[i],g[i+1],tex=.02) for i in range(3)]; rng=np.random.default_rng(8); [P.fill(ring_(rng.uniform(0,w),rng.uniform(0,900),rng.uniform(1.4,3.6),7),'#fff8dc') for _ in range(190)]; P.fill(ring_(1560,430,120,36),'#fff6d4','#f4dfa0',tex=.03); [P.fill(ring_(x,y,r,14),'#ead29a') for x,y,r in((1520,400,20),(1600,470,28),(1590,380,12),(1500,480,14))]; P.air(1560,430,520,420,'#fff0c0',.24)
    for _ in range(9): x,y,l=rng.uniform(0,w),rng.uniform(260,900),rng.uniform(200,420); P.fill([(x-l,y),(x-l*.4,y-24),(x+l*.2,y-34),(x+l,y),(x+l*.3,y+16),(x-l*.5,y+14)],'#5a549c',a=.5,soft=4)
    P.al[:]=1; return P.out(1.4)
def ngr(): w,h=1800,1000; P=Pt(w,h,183); P.fill(R(0,0,w,h),'#3a4470','#2a2c58',tex=.08); P.fill([(760,0),(1040,0),(1180,h),(620,h)],'#6a6a94','#4a4a78',tex=.08,line=3); return P.out()
def gymout():
    w,h=2240,1040; P=Pt(w,h,184); rng=np.random.default_rng(12); P.fill([(60,250,1),(w/2,60,1),(w-60,250,1),(w-60,h,1),(60,h,1)],'#6a4a7c','#40305e',tex=.07,line=5); bricks(P,64,270,w-128,h-280,('#7a5688','#543c6c','#6e4c7e','#38284e'),rng,n=300,bh=22); P.fill([(20,262,1),(w/2,40,1),(w-20,262,1),(w-20,300,1),(w/2,84,1),(20,300,1)],'#3a3462','#282448',tex=.05,line=5)
    for i in range(6): x=200+i*330; P.fill([(x,560,1),(x,380)]+[(x+90-90*math.cos(t),380-66*math.sin(t)) for t in np.linspace(.3,2.85,6)]+[(x+180,380),(x+180,560,1)],'#ffd070','#f08a5a',tex=.05,line=5) if i not in() else None; P.line([(x+90,316),(x+90,560)],8,'#40305e'); P.line([(x,450),(x+180,450)],8,'#40305e')
    P.fill(R(w/2-230,h-380,460,380),'#ffb860','#d86a5a',tex=.05,line=6); P.fill(R(w/2-206,h-356,196,356),'#8a3a5c','#5c2848',line=4); P.fill(R(w/2+10,h-356,196,356),'#8a3a5c','#5c2848',line=4); [P.fill(ring_(w/2+s*108,h-230,56,18),'#ffd88a',line=4) for s in(-1,1)]
    for i in range(15): t=i/14.; x=w/2-620+t*1240; y=h-470+120*(1-(2*t-1)**2)*-1+90; P.fill(ring_(x,y,20,12),('#ffe07a','#ff8a8a','#8ae0d0')[i%3],line=2.6)
    P.air(w/2,h,1500,260,'#141038',.4); return P.out()
if __name__=='__main__':
    from model import Cam
    T=[]; 
    for c in(Cam((0,110,330),(0,130,-200),58),Cam((-240,60,240),(200,120,-220),56,roll=4)): T.append(dots(gym(c),c,10))
    T.append(school_night(Cam((0,70,620),(0,240,-300),52,roll=-2))); T.append(wash(T[0],'#40d0c0',.4)); T=[cv2.resize(t,(960,540),interpolation=cv2.INTER_AREA) for t in T]; cv2.imwrite('/tmp/s7.jpg',cv2.cvtColor(np.vstack([np.hstack(T[:2]),np.hstack(T[2:])]),cv2.COLOR_RGB2BGR),[1,92])
