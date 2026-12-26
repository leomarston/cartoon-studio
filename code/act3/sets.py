"""the street: paintings hung in space. Every wall, the road and the sky is painted flat once, then seen through the shot's own lens."""
import numpy as np,cv2,math,os
from ink import Sheet,curve,path,col
import skia
from model import W,H,V,nz
def hx(c): return np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)
def noise(sig,seed,w,h):
    r=np.random.default_rng(seed); k=max(1,int(sig/3)); a=r.normal(0,1,(h//k+4,w//k+4)).astype(np.float32); a=cv2.GaussianBlur(a,(0,0),sig/k); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC); return a/a.std()
class Pt:
    def __init__(s,w,h,seed=1,lw=1.0): s.w,s.h=w,h; s.a=np.zeros((h,w,3),np.float32); s.al=np.zeros((h,w),np.float32); s.L=Sheet(w,h); s.n=seed; s.lw=lw; s.big=noise(90,seed,w,h); s.mid=noise(22,seed+1,w,h); s.fin=noise(4,seed+2,w,h)
    def mask(s,P,soft=0):
        q=curve(P,True)[0] if any(len(p)>2 for p in P) or len(P)>4 else np.array([p[:2] for p in P],np.float32); m=np.zeros((s.h,s.w),np.uint8); cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4); m=m.astype(np.float32)/255; return cv2.GaussianBlur(m,(0,0),soft) if soft else m
    def fill(s,P,c,c2=None,g=90,tex=.06,soft=0,line=0,lc='#1c1424',a=1.0,span=None):
        s.n+=1; m=s.mask(P,soft)*a; ys=np.where(m.max(1)>.02)[0]; xs=np.where(m.max(0)>.02)[0]
        if len(ys)==0: return
        y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=xx*math.cos(math.radians(g))+yy*math.sin(math.radians(g)); lo,hi=span or (d.min(),d.max()); t=np.clip((d-lo)/(hi-lo+1e-6)+s.big[y0:y1,x0:x1]*.05,0,1)[...,None]
        c1=hx(c)*(1-t)+hx(c2 or c)*t; k=(s.n*37)%200; tx=s.mid[y0:y1,x0:x1]*.6+np.roll(s.fin[y0:y1,x0:x1],(k%7,k%5),(0,1))*.4; c1=c1*(1+tex*tx[...,None]); mm=m[y0:y1,x0:x1,None]; s.a[y0:y1,x0:x1]=s.a[y0:y1,x0:x1]*(1-mm)+c1*mm; s.al[y0:y1,x0:x1]=np.maximum(s.al[y0:y1,x0:x1],mm[...,0])
        if a>=.99 and not soft: s.L.a[y0:y1,x0:x1]=(s.L.a[y0:y1,x0:x1]*(1-mm)).astype(np.uint8)
        if line: s.L.shape([(p[0],p[1],1) if len(p)<3 and len(P)<=4 else p for p in P],None,line*s.lw,c=tuple(int(v) for v in hx(lc)))
    def line(s,p,w=2.6,c='#1c1424',t=0): s.L.line(p,w*s.lw,t,t,c=tuple(int(v) for v in hx(c)))
    def air(s,x,y,rx,ry,c,a=.5,add=False):
        yy,xx=np.mgrid[0:s.h,0:s.w].astype(np.float32); m=(np.exp(-(((xx-x)/rx)**2+((yy-y)/ry)**2)*1.6)*a)[...,None]; s.a=s.a+hx(c)*m if add else s.a*(1-m)+hx(c)*m
    def out(s,grain=2.6):
        L=s.L.a.astype(np.float32); m=L[:,:,3:4]/255; a=s.a*(1-m)+L[:,:,:3]; r=np.random.default_rng(3); a=a+cv2.GaussianBlur(r.normal(0,grain*2.4,(s.h,s.w)).astype(np.float32),(0,0),1.2)[...,None]; o=np.empty((s.h,s.w,4),np.uint8); o[:,:,:3]=np.clip(a,0,255); o[:,:,3]=np.clip(np.maximum(s.al,m[...,0])*255,0,255); return o
def R(x,y,w,h): return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
S=2.4                                                   # painted pixels per centimetre
def window(P,x,y,w,h,lit,fr='#b79a92',frd='#7a6474',rng=None,sill=True):
    P.fill(R(x-9,y-9,w+18,h+18),fr,frd,tex=.05,line=2.6); g=('#ffd98a','#f0a052') if lit else ('#2b2c48','#4d5876'); P.fill(R(x,y,w,h),*g,g=70,tex=.05,line=2.4)
    if lit: P.fill([(x,y),(x+w*.34,y),(x+w*.26,y+h*.55),(x+w*.05,y+h),(x,y+h)],'#c98a5a',a=.75); P.fill([(x+w,y),(x+w*.7,y),(x+w*.78,y+h*.55),(x+w*.95,y+h),(x+w,y+h)],'#c98a5a',a=.75)
    else: P.fill([(x+w*.12,y),(x+w*.55,y),(x+w*.10,y+h*.8),(x,y+h*.8),(x,y+h*.3)],'#7f8fae',a=.35); 
    P.line([(x+w/2,y),(x+w/2,y+h)],6,frd); P.line([(x,y+h*.45),(x+w,y+h*.45)],6,frd); P.line([(x+w/2+4,y),(x+w/2+4,y+h)],1.6)
    P.fill(R(x,y,w,16),'#1c1430',a=.45)
    if sill: P.fill(R(x-20,y+h+8,w+40,16),'#c9b0a0','#8a7280',tex=.05,line=2.6); P.fill(R(x-14,y+h+24,w+28,18),'#1c1430',a=.38)
def bricks(P,x,y,w,h,c,rng,n=260,bh=17):
    for r in range(int(h/bh)): P.line([(x,y+r*bh),(x+w,y+r*bh)],1.0,c[3])
    for _ in range(n):
        yy=y+bh*int(rng.integers(0,int(h/bh)-1)); xx=x+rng.uniform(0,w-60); k=int(rng.integers(1,4))
        for j in range(k): P.fill(R(xx+j*38,yy+1,35,bh-2),c[int(rng.integers(0,3))],tex=.05,a=.55)
def stains(P,rng,n=9):
    for _ in range(n): x=rng.uniform(0,P.w); y=rng.uniform(0,P.h*.8); P.fill([(x-20,y),(x+20,y),(x+rng.uniform(5,30),y+rng.uniform(120,360)),(x-8,y+rng.uniform(100,300))],'#241834',a=.16,soft=7)
def facade(kind,seed):
    f='/tmp/act3_f%s%d.npy'%(kind,seed)
    if os.path.exists(f): return np.load(f)
    rng=np.random.default_rng(seed); w,h=int(600*S),int((900 if kind!='shop' else 760)*S); P=Pt(w,h,seed*11+3); C={'brick':('#8d4a4e','#6a3448'),'plaster':('#8b7f98','#6a5a7c'),'shop':('#4f7a80','#3a4a68'),'tall':('#9a7a78','#6d5270'),'grey':('#6f7490','#4e4c70')}[kind]
    P.fill(R(0,0,w,h),*C,tex=.07)
    if kind in('brick','tall'): bricks(P,0,0,w,h,('#a05a56','#5c2c42','#7d4048','#54283c') if kind=='brick' else ('#ac8a80','#5e4460','#85666c','#5a4258'),rng,n=230)
    stains(P,rng)
    P.fill(R(0,0,w,46),'#b39a9a','#6f5a72',tex=.05,line=3); P.fill(R(0,46,w,14),'#1c1430',a=.45)
    for x in range(20,w,64): P.fill(R(x,20,34,26),'#8c7484','#5a4862',tex=.03,line=1.6)
    P.fill(R(0,h*.36,w,20),'#a58c90','#7a6478',tex=.04,line=2.2)
    if kind!='shop':
        rows=3 if kind=='tall' else 2; cols=3; ww,hh=150,250
        for r in range(rows):
            for c in range(cols): x=140+c*(w-280-ww)/(cols-1); y=120+r*(h*.62-60)/rows; window(P,x,y,ww,hh*(.9 if kind=='tall' else 1),rng.random()<.42,rng=rng)
        gy=h-560; x=150; P.fill(R(x-24,gy-30,250,600),'#b59c96','#7b6476',tex=.05,line=3); P.fill(R(x,gy,202,560),('#2f6a6c','#7c3340','#c08a3c')[seed%3],'#2c2742',tex=.06,line=3); P.fill(R(x,gy,202,80),'#ffce7c' if seed%2 else '#33365a','#e09048' if seed%2 else '#4c5674',tex=.04,line=2.4)
        for yy in(gy+120,gy+320): P.fill(R(x+24,yy,66,150),'#1c1430',a=.25,line=2); P.fill(R(x+112,yy,66,150),'#1c1430',a=.25,line=2)
        P.fill([(x+172+10*math.cos(a),gy+300+10*math.sin(a)) for a in np.linspace(0,6,9)],'#e8c45a',line=1.6)
        for i in range(3): P.fill(R(x-40-i*14,h-26-(-i)*0-(2-i)*26,282+i*28,28),'#a792a0','#6b5872',tex=.05,line=2.6)
        window(P,560,gy+20,330,300,seed%2==0,rng=rng); window(P,1050,gy+20,230,300,False,rng=rng)
        for _ in range(3): bx=rng.uniform(480,w-220); P.fill(R(bx,h-150,86,150),'#3d4a5c','#2a2a44',tex=.05,line=2.8); P.fill(R(bx-6,h-166,98,20),'#56667a','#34344e',tex=.05,line=2.6)
        dp=rng.uniform(440,500); P.fill(R(dp,60,20,h-60),'#5d5268','#3b3450',tex=.04,line=2)
    else:
        for c in range(3): window(P,150+c*450,110,190,230,c==1,rng=rng)
        gy=int(h*.44); P.fill(R(40,gy,w-80,96),'#b2453f','#7a2c44',tex=.06,line=3.4)
        for i in range(5): xx=190+i*265; P.fill([(xx+30*math.cos(a),gy+48+24*math.sin(a)) for a in np.linspace(0,5.7,10)],'#f2c063',line=2)
        for i in range(18): x0=40+i*(w-80)/18; P.fill([(x0,gy+96),(x0+(w-80)/18,gy+96),(x0+(w-80)/18,gy+230),(x0,gy+230)],'#d9cdb8' if i%2 else '#b2453f','#8c7e8c' if i%2 else '#6e2a42',tex=.05,line=1.8)
        P.fill(R(40,gy+230,w-80,34),'#1c1430',a=.5); P.fill(R(70,gy+250,820,h-gy-430),'#ffcf7e','#d98744',tex=.06,line=3.2); P.fill(R(960,gy+250,300,h-gy-250),'#ffc46c','#a8623e',tex=.05,line=3.2); P.fill(R(1010,gy+300,200,h-gy-420),'#3a3454','#544a6a',tex=.04,line=2.6)
        for i in range(9): xx=110+i*88; hh=rng.uniform(70,190); P.fill(R(xx,h-190-hh,66,hh),('#7a3f4a','#3c5a66','#94693c')[i%3],'#43324c',tex=.04,line=2)
        P.fill([(120,gy+260),(420,gy+260),(200,h-190),(80,h-190)],'#fff2c8',a=.22); P.fill(R(40,h-180,860,180),'#5a4058','#3a2a48',tex=.06,line=3)
    P.air(w/2,h,w*.8,240,'#1a1230',.42); o=P.out(); np.save(f,o); return o
def road(seed=4):
    f='/tmp/act3_road%d.npy'%seed
    if os.path.exists(f): return np.load(f)
    s_=1.4; w,h=int(1040*s_),int(1200*s_); rng=np.random.default_rng(seed); P=Pt(w,h,seed); P.fill(R(0,0,w,h),'#5c5a78','#565472',tex=.10); a=int(170*s_)
    for _ in range(26): x,y=rng.uniform(a,w-a),rng.uniform(0,h); r=rng.uniform(20,110); P.fill([(x+math.cos(t)*r*rng.uniform(.7,1.2),y+math.sin(t)*r*rng.uniform(.8,1.8)) for t in np.linspace(0,5.6,8)],('#4a4864','#6b6886','#504e6c')[int(rng.integers(0,3))],a=.38,soft=3)
    for _ in range(7):
        x,y=rng.uniform(a+40,w-a-40),rng.uniform(60,h-200); q=[(x,y)]
        for k in range(6): x+=rng.uniform(-50,50); y+=rng.uniform(20,50); q.append((x,y))
        P.line(q,2.6,'#2a2440',1)
    for x0 in(0,w-a):
        P.fill(R(x0,0,a,h),'#9a8a98','#94849a',tex=.08); 
        for y in range(0,h,int(100*s_)): P.line([(x0,y),(x0+a,y)],2.2,'#4a3c54')
        P.line([(x0+a/2,0),(x0+a/2,h)],1.8,'#5a4a62')
        for _ in range(5): yy=int(rng.integers(0,11))*int(100*s_); P.fill(R(x0+(a/2 if rng.random()<.5 else 0)+2,yy+2,a/2-4,100*s_-4),('#857488','#a898a2')[int(rng.integers(0,2))],a=.6,tex=.06)
    for x0,c in((a-14,'#c0aeb2'),(w-a,'#c0aeb2')): P.fill(R(x0,0,14,h),c,tex=.07,line=2.4)
    P.fill(R(a,0,26,h),'#38344e',a=.6,soft=4); P.fill(R(w-a-26,0,26,h),'#38344e',a=.6,soft=4)
    for y in range(40,h,int(300*s_)): P.fill(R(w/2-8,y,16,170*s_),'#d8c69a','#b8a690',tex=.12,a=.85)
    y=300; P.fill([(w*.68+44*math.cos(t),y+44*math.sin(t)) for t in np.linspace(0,5.9,14)],'#3e3a54','#4a4662',line=2.6)
    o=P.out(); np.save(f,o); return o
def sky(kind='dusk'):
    f='/tmp/act3_sky_%s.npy'%kind
    if os.path.exists(f): return np.load(f)
    w,h=3000,1700; P=Pt(w,h,9); g={'dusk':('#26244e','#4a3f78','#b8607c','#f49a62','#ffd08a')}[kind]; ys=(0,560,980,1240,1420,1700); 
    for i in range(4): P.fill(R(0,ys[i],w,ys[i+1]-ys[i]+3),g[i],g[i+1],tex=.02)
    P.fill(R(0,1420,w,280),g[4],tex=.02); rng=np.random.default_rng(3)
    for c,y0,y1,n,sc in(('#5f4a86',260,760,12,1.4),('#8a5488',680,1000,12,1.1),('#d97a74',940,1200,13,.9),('#ffc08a',1130,1330,10,.7)):
        for _ in range(n):
            x,y=rng.uniform(0,w),rng.uniform(y0,y1); l=rng.uniform(180,520)*sc; t=rng.uniform(16,42)*sc; P.fill([(x-l,y+4),(x-l*.5,y-t*.5),(x-l*.1,y-t),(x+l*.35,y-t*.55),(x+l,y),(x+l*.4,y+t*.3),(x-l*.4,y+t*.35)],c,a=.55,soft=5); P.fill([(x-l*.6,y),(x-l*.1,y-t*.9),(x+l*.3,y-t*.5),(x+l*.7,y+1),(x,y-t*.1)],'#ffd9a8' if y>900 else '#a07aa6',a=.30,soft=4)
    P.air(1500,1420,900,240,'#fff0b8',.55)
    for i,(c,c2,b) in enumerate((('#a8627e','#d98a76',1330),('#7c4c74','#a4647a',1400),('#543a66','#7a4c70',1470))):
        # chimneys and masts
        x=-20
        while x<w:
            ww=rng.uniform(60,190); hh=rng.uniform(30,210); P.fill(R(x,b-hh,ww+2,h-b+hh),c,c2,tex=.04)
            if rng.random()<.35: P.line([(x+ww*.5,b-hh),(x+ww*.5,b-hh-rng.uniform(30,90))],2.4,c)
            if i==2:
                for _ in range(3):
                    if rng.random()<.6: P.fill(R(x+rng.uniform(8,ww-24),b-hh+rng.uniform(14,90),12,18),'#ffd183',a=.9)
            x+=ww
    P.al[:]=1; o=P.out(1.6); np.save(f,o); return o
def tree(seed=2):
    f='/tmp/act3_tree%d.npy'%seed
    if os.path.exists(f): return np.load(f)
    w,h=900,1300; P=Pt(w,h,seed+40); rng=np.random.default_rng(seed); P.fill([(410,1300,1),(430,800),(400,560),(470,560),(490,800),(510,1300,1)],'#5a3f50','#3a2a42',line=3)
    for c,c2,n,sp,off in(('#2f3f56','#26304c',26,1.0,0),('#44606a','#34485c',22,.86,-26),('#6d8a74','#4a6a6c',15,.66,-60)):
        for _ in range(n): a=rng.uniform(0,6.28); d=rng.uniform(0,1)**.6*sp; x=450+math.cos(a)*330*d+off*.6; y=400+math.sin(a)*300*d+off; r=rng.uniform(46,104)*(.7+.3*sp); P.fill([(x+math.cos(t)*r*rng.uniform(.78,1.15),y+math.sin(t)*r*rng.uniform(.7,1.0)) for t in np.linspace(0,5.7,10)],c,c2,tex=.08)
    o=P.out(); np.save(f,o); return o
def lamp():
    f='/tmp/act3_lamp.npy'
    if os.path.exists(f): return np.load(f)
    w,h=500,1300; P=Pt(w,h,77); P.fill([(236,1300),(264,1300),(258,120),(242,120)],'#4a4560','#2c2844',line=3); P.fill([(244,140),(250,60),(330,34),(400,52),(400,66),(330,54),(268,76),(260,140)],'#4a4560','#2c2844',line=3); P.fill([(360,52,1),(456,60,1),(440,92),(376,88)],'#5a5470','#38324e',line=3); P.fill([(376,88),(440,92),(428,108),(386,106)],'#fff3c4','#ffd78a',line=2); P.fill(R(224,1180,52,120),'#4a4560','#2c2844',line=3); o=P.out(); np.save(f,o); return o
PYR={}
def pyr(name,im):
    if name not in PYR:
        p=[np.dstack([(im[...,:3].astype(np.uint16)*im[...,3:4]//255).astype(np.uint8),im[...,3]])]
        while min(p[-1].shape[:2])>24 and len(p)<7: p.append(cv2.pyrDown(p[-1]))
        PYR[name]=p
    return PYR[name]
BLANK=[0]; UNC={}
def uncolour(name,im):
    """the painting before anybody painted it: paper and a pencil line"""
    if name in UNC: return UNC[name]
    a=im[...,3] if im.shape[2]==4 else np.full(im.shape[:2],255,np.uint8); c=im[...,:3]; L=cv2.cvtColor(c,cv2.COLOR_RGB2GRAY); q=cv2.bilateralFilter(cv2.medianBlur(c,5),7,38,5); e=np.zeros(L.shape,np.uint8)
    for i in range(3): e|=cv2.Canny(cv2.GaussianBlur(q[...,i],(0,0),1.6),26,66)
    n,lab,st,_=cv2.connectedComponentsWithStats(e,connectivity=8); keep=np.maximum(st[:,2],st[:,3])>26; keep[0]=False; e=(keep[lab]*255).astype(np.uint8)
    if a.min()<255: e|=cv2.morphologyEx((a>128).astype(np.uint8)*255,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))
    k=np.clip(cv2.GaussianBlur(cv2.dilate(e,np.ones((2,2),np.uint8)).astype(np.float32)/255,(0,0),.9)*1.35,0,1); Lf=L.astype(np.float32); d=np.clip((cv2.GaussianBlur(Lf,(0,0),5)-Lf-9)/26,0,1)*np.clip((120-Lf)/50,0,1); k=np.maximum(k*.74,d)[...,None]
    o=np.array((246,241,230),np.float32)*(1-k)+np.array((74,60,82),np.float32)*k; UNC[name]=np.dstack([o.astype(np.uint8),a]) if im.shape[2]==4 else o.astype(np.uint8); return UNC[name]
def hang(dst,cam,name,im,P0,U,Vv,near=12,fog=None,dark=1.0):
    """picture `im` with its top-left at P0, U along its width and Vv down its height (world vectors of the full sides)"""
    if BLANK[0]: im=uncolour(name,im); name=name+'_u'; fog=None; dark=1.
    P0,U,Vv=V(P0),V(U),V(Vv); h,w=im.shape[:2]; C=[P0,P0+U,P0+U+Vv,P0+Vv]; z=[(c-cam.p)@cam.f for c in C]; Q=[]
    for i in range(4):
        a,b=C[i],C[(i+1)%4]; za,zb=z[i],z[(i+1)%4]
        if za>=near: Q.append(a)
        if (za>=near)!=(zb>=near): t=(near-za)/(zb-za); Q.append(a+(b-a)*t)
    if len(Q)<3: return
    s,_,_=cam.pr(np.array(Q)); x0,y0=np.floor(s.min(0)-1).astype(int); x1,y1=np.ceil(s.max(0)+2).astype(int); x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0: return
    ct=s.mean(0); s=s+(s-ct)/(np.linalg.norm(s-ct,axis=1)[:,None]+1e-6)*.8; ar=0.5*abs(np.dot(s[:,0],np.roll(s[:,1],1))-np.dot(s[:,1],np.roll(s[:,0],1))); 
    if ar<2: return
    py=pyr(name,im); zc=np.array([max(near,q) for q in z]); lv=0; sc=max(np.linalg.norm(U)/w,np.linalg.norm(Vv)/h); ppx=cam.F*sc/np.median(zc)                 # screen px per texel
    n_=np.cross(U,Vv); n_/=np.linalg.norm(n_)+1e-9; cz=max(.15,abs(n_@nz(sum(C)/4-cam.p))); lv=int(np.clip(round(math.log2(1/max(ppx*math.sqrt(cz),1e-3))),0,len(py)-1)); T=py[lv]; th,tw=T.shape[:2]
    K=np.array([cam.F*cam.r+cam.cx*cam.f,-cam.F*cam.u+cam.cy*cam.f,cam.f]); M=K@np.stack([U/tw,Vv/th,P0-cam.p],1); M=np.array([[1,0,-x0],[0,1,-y0],[0,0,1]])@M; T2=cv2.warpPerspective(T,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillPoly(m,[np.round((s-[x0,y0])*16).astype(np.int32)],255,cv2.LINE_AA,4); 
    t=T2.astype(np.float32)*(m[...,None]/255.); 
    if fog is not None:
        fc,fk=fog; iM=np.linalg.inv(M@np.eye(3)); yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); q=iM[2]; zz=1/np.maximum(q[0]*(xx-x0)+q[1]*(yy-y0)+q[2],1e-6); k=np.clip(1-np.exp(-np.maximum(zz,0)/fk),0,.92)[...,None]
        t[...,:3]=t[...,:3]*(1-k)+np.array(fc,np.float32)*k*(t[...,3:4]/255)
    if dark!=1: t[...,:3]*=dark
    d=dst[y0:y1,x0:x1]; d[:]=np.clip(d*(1-t[...,3:4]/255)+t[...,:3],0,255)
FOG=((214,122,120),6800.)
ROW_L=[('brick',1),('shop',2),('plaster',3),('tall',4),('grey',5),('brick',6),('plaster',7),('tall',8)]; ROW_R=[('tall',9),('grey',10),('brick',11),('shop',12),('plaster',13),('brick',14),('grey',15),('tall',16)]
def street(cam,z0=3700,trees=True,seg=13):
    """road along z, camera anywhere in it"""
    d=np.zeros((H,W,3),np.float32); d[:]=(39,37,79); S_=sky(); fw=nz(V(cam.f[0],0,cam.f[2])); 
    rt=np.cross(fw,[0,1,0]); D_=16000; c=cam.p+fw*D_; hang(d,cam,'sky',S_,c-rt*17000+V(0,16000,0),rt*34000,V(0,-18600,0))
    G=np.zeros((8,8,4),np.uint8); G[:]=(88,84,116,255); hang(d,cam,'ground',G,(-9000,-1,z0-14400),(18000,0,0),(0,0,14400),fog=FOG)
    # beyond the last house
    Rd=road(); items=[]
    q4=Rd.shape[0]//4
    for i in range(48):
        a=i%4; near_=abs(z0-i*300-150-cam.p[2]); items.append((near_+9e5,lambda i=i,a=a: hang(d,cam,'road%d'%a,Rd[(3-a)*q4:(4-a)*q4],(-520,0,z0-i*300-300),(1040,0,0),(0,0,300),fog=FOG)))
    for i in range(seg):
        for sd,row in((-1,ROW_L),(1,ROW_R)):
            k,s_=row[(i+4)%len(row)]; im=facade(k,s_); hh=im.shape[0]/S; za=z0-600*i
            P0=(sd*520,hh,za if sd<0 else za-600); U=(0,0,-600) if sd<0 else (0,0,600); dist=abs(za-300-cam.p[2]); items.append((dist+3e5,lambda P0=P0,U=U,k=k,s_=s_,im=im,hh=hh: hang(d,cam,'f%s%d'%(k,s_),im,P0,U,(0,-hh,0),fog=FOG)))
    if trees:
        for (x,z,s_,k) in((-430,-500,2,.62),(440,-1300,3,.66),(-430,-1900,3,.62),(430,-2700,2,.6),(420,250,2,.6)):
            im=tree(s_); w_,h_=900*k,1300*k; items.append((np.linalg.norm(V(x,0,z)-cam.p)+2e5*0+2.0e5 if False else np.linalg.norm(V(x,0,z)-cam.p),lambda x=x,z=z,w_=w_,h_=h_,s_=s_,im=im: hang(d,cam,'tree%d'%s_,im,V(x,h_-10,z)-rt*w_/2,rt*w_,(0,-h_,0),near=60,fog=FOG)))
        for (x,z,sd) in((-345,-150,1),(345,-900,-1),(-345,-1650,1),(345,-2400,-1),(345,500,-1)):
            im=lamp(); items.append((np.linalg.norm(V(x,0,z)-cam.p),lambda x=x,z=z,sd=sd,im=im: hang(d,cam,'lamp',im,V(x-sd*96,500,z),V(sd*192,0,0),(0,-500,0),near=60,fog=FOG)))
    for _,f in sorted(items,key=lambda q:-q[0]): f()
    # evening haze low down the street
    return np.clip(d,0,255).astype(np.uint8)
if __name__=='__main__':
    import time
    from model import Cam
    t=time.time(); a=street(Cam((60,40,560),(-20,150,-400),62,roll=4)); print(time.time()-t); t=time.time(); b=street(Cam((-240,150,500),(300,260,-300),50)); print(time.time()-t); cv2.imwrite('/tmp/st1.png',cv2.cvtColor(a,cv2.COLOR_RGB2BGR)); cv2.imwrite('/tmp/st2.png',cv2.cvtColor(b,cv2.COLOR_RGB2BGR))
