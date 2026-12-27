"""NEXT DOOR: places. once round, and all of it has to be painted"""
import sys; sys.path[:0]=['/home/claude/show/next','/home/claude/show/plug','/home/claude/show/hour','/home/claude/show/worm','/home/claude/show/map','/home/claude/show/shell','/home/claude/show/tide']
from sh_bg import *
from td_bg import grad_,lay,Cut,house
from pl_bg import lay9,BR
OUT='/home/claude/show/next/'
def sv(n,P):
    im=P if isinstance(P,np.ndarray) else P.out(); cv2.imwrite(OUT+f'bg_{n}.png',cv2.cvtColor(im,cv2.COLOR_RGBA2BGRA if im.shape[2]==4 else cv2.COLOR_RGB2BGR)); print(n,flush=True)
LN9=BR
import wash as _w
class Fast_:
    """the same paint, but only where the brush is"""
    def mk(s,pts,wob=4,raw=False):
        s.n+=1; q=(np.array([p[:2] for p in pts],float) if raw else _w.curve(pts,True,8)[0]); pad=int(wob*3+14); x0=max(0,int(q[:,0].min())-pad); y0=max(0,int(q[:,1].min())-pad); x1=min(s.w,int(q[:,0].max())+pad); y1=min(s.h,int(q[:,1].max())+pad)
        if x1-x0<2 or y1-y0<2: return None,None
        h,w=y1-y0,x1-x0; m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.round((q-(x0,y0))*16).astype(np.int32)],255,cv2.LINE_AA,4)
        if wob: H9,W9=max(h,64),max(w,64); dx=(_w.noise(H9,W9,60,s.n*3+1,3)[:h,:w]-.5)*wob*4; dy=(_w.noise(H9,W9,60,s.n*3+2,3)[:h,:w]-.5)*wob*4; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); m=cv2.remap(m,xx+dx,yy+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
        return (slice(y0,y1),slice(x0,x1)),m.astype(np.float32)/255
    def wash(s,pts,c,dens=1,var=.35,rim=.22,wob=4,cell=260,grad=None,raw=False,mask=None,gran=.05):
        sl,mm=s.mk(pts,wob,raw) if mask is None else mask
        if sl is None or mm.max()<=0: return
        s.n+=1; h,w=mm.shape; H9,W9=max(h,64),max(w,64); D=1+var*(_w.noise(H9,W9,cell,s.n*7,5)[:h,:w]-.5)*2+gran*s.grain[sl]
        if rim: pad=np.pad(mm,14); d=cv2.distanceTransform((pad>.5).astype(np.uint8),cv2.DIST_L2,3)[14:-14,14:-14]; D+=rim*np.exp(-d/5.)
        if grad: D*=np.linspace(grad[0],grad[1],h)[:,None]
        D=np.clip(D*dens,0,1.7)*mm; s.im[sl]*=np.clip(np.power(np.clip(_w.rgb(c),.02,1)[None,None,:],D[...,None]),0,1)
    def cover(s,pts,c,**k):
        sl,m=s.mk(pts,k.get('wob',4),k.get('raw',False))
        if sl is None: return
        s.im[sl]=s.im[sl]*(1-m[...,None])+_w.rgb('#fdf8ea')*(1+.010*s.grain[sl][...,None])*m[...,None]
        if hasattr(s,'al'): s.al[sl]=np.maximum(s.al[sl],m)
        s.wash(pts,c,mask=(sl,m),**{a:b for a,b in k.items() if a not in('wob','raw')})
    def lines(s,fn):
        sh=Sheet(s.w,s.h,(255,255,255,255)); fn(sh); a=sh.a; g_=cv2.cvtColor(np.ascontiguousarray(a),cv2.COLOR_RGBA2GRAY); r=cv2.reduce(g_,1,cv2.REDUCE_MIN)[:,0]<255; c=cv2.reduce(g_,0,cv2.REDUCE_MIN)[0]<255
        if not r.any(): return
        y=np.where(r)[0]; x=np.where(c)[0]; sl=(slice(y[0],y[-1]+1),slice(x[0],x[-1]+1)); q=a[sl][:,:,:3].astype(np.float32)/255; s.im[sl]*=q
        if hasattr(s,'al'): s.al[sl]=np.maximum(s.al[sl],np.clip((1-q.min(2))*1.5,0,1))
    def top(s,fn):
        """drawn on top of everything, opaque"""
        A_=[]
        for c in(255,0): sh=Sheet(s.w,s.h,(c,c,c,255)); fn(sh); A_.append(sh.a[:,:,:3].copy())
        d=cv2.subtract(A_[0],A_[1]); g_=d.min(2) if 0 else cv2.min(cv2.min(d[:,:,0],d[:,:,1]),d[:,:,2]); r=cv2.reduce(g_,1,cv2.REDUCE_MIN)[:,0]<250; c=cv2.reduce(g_,0,cv2.REDUCE_MIN)[0]<250
        if not r.any(): return
        y=np.where(r)[0]; x=np.where(c)[0]; sl=(slice(y[0],y[-1]+1),slice(x[0],x[-1]+1)); al=1-g_[sl].astype(np.float32)/255; s.im[sl]=s.im[sl]*(1-al[...,None])+A_[1][sl].astype(np.float32)/255*(1+.03*s.grain[sl][...,None]*al[...,None])
        if hasattr(s,'al'): s.al[sl]=np.maximum(s.al[sl],al)
class Cut(Fast_,Cut): pass
class Paper(Fast_,Paper): pass
def cot(P,ox,oy,roof,wall,door,k=1.,sill='#b9a99a',tree=1,wc='#bfe0e4',shape=0,fl=1,chim=1):
    """a house with a coloured door. ox: the middle of the step, oy: the ground. in the size of ours"""
    T=lambda L:[(ox+(p[0]-700)*k*fl,oy+(p[1]-1010)*k,*p[2:]) for p in L]; w=lambda v:v*k**.5
    if tree==1:
        lay(P,T([(1070,1024,1),(1090,860),(1070,720),(1120,730),(1140,860),(1150,1030,1)]),'#9c7355',w=w(5)); lay(P,T([(960,760),(930,660),(990,570),(1090,530),(1200,570),(1260,670),(1220,770),(1100,810)]),'#7fa06a',w=w(6),var=.5); P.lines(lambda s:[s.line(T([(x-24,y),(x,y-14),(x+24,y+2)]),w(4),1,1,c=LN9) for x,y in((1040,650),(1130,610),(1170,700),(1060,740))]); [lay(P,T(disc(x,y,15)),'#e0563f',w=w(4)) for x,y in((1010,700),(1110,680),(1200,660),(1140,760))]
    elif tree==2:                                              # a very well cut hedge
        [lay(P,T([(x-44,1012,1),(x-50,930),(x-30,880),(x,866),(x+30,880),(x+50,930),(x+44,1012,1)]),'#6f9a72',w=w(5),var=.4) for x in(1060,1160)]; lay(P,T(disc(1060,826,34)),'#6f9a72',w=w(5)); lay(P,T(disc(1160,826,34)),'#6f9a72',w=w(5))
    elif tree==3:
        for x,h,c in((1050,150,'#e8a04a'),(1096,190,'#e0689a'),(1140,140,'#e8d04a'),(1190,176,'#e8a04a')): P.lines(lambda s:s.line(T([(x,1014),(x+6,1014-h*.5),(x,1014-h)]),w(6),0,0,c=(0x5f,0x8a,0x56))); lay(P,T([(x+math.cos(a)*(30 if q%2==0 else 16),1014-h+math.sin(a)*(30 if q%2==0 else 16)) for q,a in enumerate(np.linspace(0,6.283,13)[:-1])]),c,w=w(4)); lay(P,T(disc(x,1014-h,9)),'#8a5a3a',w=w(3.4))
    lay(P,T([(420,1010,1),(402,560,1),(980,540,1),(962,1010,1)]),wall,w=w(7),var=.35,dens=.9); lay(P,T([(400,1012,1),(410,930,1),(972,926,1),(980,1012,1)]),sill,w=w(5))
    if chim: lay(P,T([(840,360,1),(836,220,1),(920,216,1),(926,420,1)]),'#c98a6a',w=w(6)); lay(P,T(rect(824,196,934,226,2,2)),'#a96f55',w=w(5))
    if shape==0: lay(P,T([(340,580,1),(520,300),(700,196,1),(880,290),(1050,560,1),(700,590)]),roof,w=w(7),var=.45); P.lines(lambda s:[s.line(T([(700-q*52,250+q*44+6*math.sin(q)),(700,266+q*50),(700+q*52,244+q*42)]),w(4),1,1,c=LN9) for q in range(1,7)])
    elif shape==1: lay(P,T([(350,586,1),(470,330,1),(910,316,1),(1040,566,1),(700,592)]),roof,w=w(7),var=.45); P.lines(lambda s:[s.line(T([(480-q*24,372+q*46),(700,378+q*48),(912+q*26,360+q*44)]),w(4),1,1,c=LN9) for q in range(4)])
    else: lay(P,T([(350,586,1),(400,420),(560,290),(700,262),(850,288),(990,410),(1040,566,1),(700,592)]),roof,w=w(7),var=.45); P.lines(lambda s:[s.line(T([(700+math.cos(a)*(290-q*62),560+math.sin(a)*(260-q*58)) for a in np.linspace(3.3,6.1,11)]),w(4),1,1,c=LN9) for q in range(1,4)])
    lay(P,T([(620,1010,1),(622,790),(654,752),(700,742),(746,752),(778,790),(780,1010,1)]),door,w=w(7)); lay(P,T(disc(756,892,10)),'#f4e2b0',w=w(4)); lay(P,T(rect(596,1006,804,1032,2,4)),'#c9bba8',w=w(5))
    for x,y,w_,h_ in((470,700,110,130),(830,690,110,130))+(((630,410,140,130),) if shape!=1 else ((560,430,110,110),(740,424,110,110))):
        lay(P,T(rect(x-12,y-12,x+w_+12,y+h_+12,2,3)),'#fbf2dc',w=w(4),dens=.6); lay(P,T(rect(x,y,x+w_,y+h_,2,5)),wc,w=w(4)); P.lines(lambda s:(s.line(T([(x+w_/2,y),(x+w_/2,y+h_)]),w(4),0,0,c=LN9),s.line(T([(x,y+h_/2),(x+w_,y+h_/2)]),w(4),0,0,c=LN9)))
def fence(P,x0,x1,fy,gap=None,h=104,c='#fbf2dc',st=54):
    P.top(lambda s:([s.shape([(x-10,fy(x)-h+16,1),(x,fy(x)-h,1),(x+10,fy(x)-h+16,1),(x+10,fy(x)+6,1),(x-10,fy(x)+6,1)],c,5,c=LN9) for x in np.arange(x0,x1,st) if not(gap and gap[0]<x<gap[1])],[s.line([(x,fy(x)-h*.52),(x+st,fy(x+st)-h*.52)],5,0,0,c=LN9) for x in np.arange(x0,x1-st,st) if not(gap and gap[0]-st<x<gap[1])]))
SY=lambda x:1050-34*math.sin((x-300)/5200.*math.pi*1.02)+7*math.sin(x*.006)
def street():
    """three houses on one hill. 5600 x 1560. doors at 1000, 2700, 4400"""
    P=Cut(5600,1560); xs=np.arange(-60,5701,130); L=[(xs[0],1700,1),(xs[0],SY(xs[0]),1)]+[(x,SY(x)) for x in xs[1:-1]]+[(xs[-1],SY(xs[-1]),1),(xs[-1],1700,1)]; g=random.Random(4)
    # what is behind the gardens
    for x,k in((60,.9),(1860,.8),(3560,.86),(5360,1.)): lay(P,[(x-150*k,1060),(x-170*k,900),(x-90*k,800),(x+20*k,770),(x+120*k,810),(x+180*k,910),(x+150*k,1060)],'#93b487',w=5,var=.5)
    cot(P,1000,SY(1000),'#5f7f9c','#eef0e4','#3f78cc',1.,'#a9b4bc',2,shape=1); cot(P,2700,SY(2700),'#c96a50','#f7ead0','#5f8f8a',1.,'#b9a99a',1); cot(P,4400,SY(4400),'#b08a4e','#f6e3e0','#f2bc34',1.,'#c9a8a0',3,shape=2)
    P.cover(L,'#8fb07c',dens=1.,var=.45,cell=420,rim=.05,wob=2); P.lines(lambda s:s.line([q[:2] for q in L[1:-1]],8,0,0,c=LN9))
    for x in(1000,2700,4400): P.cover([(x-70,SY(x)+4),(x+70,SY(x)+4),(x+110,SY(x)+70),(x+150,SY(x)+150),(x-150,SY(x)+150),(x-110,SY(x)+70)],'#e8cfa0',dens=1.,var=.35,cell=160,rim=0,wob=2)
    road=lambda x:SY(x)+190+10*math.sin(x*.003); R_=[(x,road(x)-46) for x in xs]+[(x,road(x)+70) for x in xs[::-1]]; P.cover(R_,'#e8cfa0',dens=1.,var=.35,cell=300,rim=0,wob=2); P.lines(lambda s:[s.line([(x,road(x)+q),(x+g.uniform(40,130),road(x)+q+2)],4,1,1,c=(0xc0,0x9a,0x68)) for x,q in[(g.uniform(0,5500),g.uniform(-30,56)) for _ in range(60)]])
    fence(P,1560,2260,lambda x:SY(x)+22,(1826,1994)); fence(P,3230,3960,lambda x:SY(x)+22,(3530,3680)); fence(P,-40,560,lambda x:SY(x)+22); fence(P,4960,5640,lambda x:SY(x)+22)
    # the gate between the first and the second. nobody has ever used it, it seems
    x,y=1910,SY(1910)+22; P.top(lambda s:([s.shape([(q-11,y-126,1),(q,y-146,1),(q+11,y-126,1),(q+11,y+8,1),(q-11,y+8,1)],'#e8d8b8',5.5,c=LN9) for q in(1832,1988)],[s.shape([(q-9,y-84,1),(q,y-96,1),(q+9,y-84,1),(q+9,y-4,1),(q-9,y-4,1)],'#fbf2dc',4.6,c=LN9) for q in(1862,1892,1922,1952)],s.line([(1844,y-62),(1976,y-62)],7,0,0,c=LN9),s.line([(1844,y-22),(1976,y-22)],7,0,0,c=LN9)))
    P.lines(lambda s:[s.line([(x_,y_),(x_+7,y_-17),(x_+13,y_)],4,1,1,c=(0x5f,0x86,0x58)) for x_,y_ in[(g.uniform(0,5580),g.uniform(1120,1200)) for _ in range(90)]+[(g.uniform(0,5580),g.uniform(1340,1540)) for _ in range(120)]])
    for _ in range(56): x_,y_=g.uniform(0,5580),g.choice((g.uniform(1100,1190),g.uniform(1340,1530))); c=g.choice(('#fdf6e4','#e8c23c','#e8889a')); [P.cover(disc(x_+math.cos(a)*8,y_+math.sin(a)*8,6),c,dens=1.,var=.1,rim=0,wob=.3) for a in np.linspace(0,6.283,6)[:-1]]
    # letter boxes
    for x_,c in((1230,'#3f78cc'),(2480,'#5f8f8a'),(4640,'#f2bc34')): y_=SY(x_)+60; lay9(P,[(x_-6,y_,1),(x_-6,y_-110,1),(x_+6,y_-110,1),(x_+6,y_,1)],'#a87a54',5); lay9(P,[(x_-44,y_-104,1),(x_-44,y_-150),(x_-20,y_-168),(x_+44,y_-168),(x_+46,y_-104,1)],c,6)
    return P
GR,GC=820,1300
def globe():
    """all of it. radius 820, middle 1300,1300. home is at the top"""
    P=Cut(2600,2600); at=lambda a,r:(GC+math.sin(math.radians(a))*(GR+r),GC-math.cos(math.radians(a))*(GR+r))
    import sys as _s; from mp_bg import palm,cactus,peak,fir,tree
    # things that stand on it: painted flat, then turned into place
    def stand(a,fn,k=1.,dr=-6):
        def f(s):
            x,y=at(a,dr)
            with s.at(x,y,a,k): fn(s)
        P.top(f)
    H_=lambda roof,wall,door,sh=0:(lambda s:(s.shape([(-46,0,1),(-48,-74,1),(48,-76,1),(46,0,1)],wall,5.5,c=LN9),s.shape([(-64,-68,1),(-34,-112),(0,-132,1),(34,-112),(64,-70,1)] if sh==0 else [(-62,-70,1),(-40,-116,1),(40,-118,1),(62,-72,1)] if sh==1 else [(-62,-70,1),(-44,-110),(0,-128),(44,-110),(62,-72,1)],roof,5.5,c=LN9),s.shape([(-15,0,1),(-15,-38),(0,-48),(15,-38),(15,0,1)],door,5,c=LN9),s.shape([(-38,-56,1),(-22,-56,1),(-22,-34,1),(-38,-34,1)],'#bfe0e4',3.6,c=LN9),s.shape([(22,-56,1),(38,-56,1),(38,-34,1),(22,-34,1)],'#bfe0e4',3.6,c=LN9)))
    # the ground, in its colours
    seg=[(-46,34,'#93b884'),(34,58,'#b9c47e'),(56,112,'#5fa6b4'),(110,156,'#eec884'),(154,200,'#5f9a6c'),(198,252,'#e6eef2'),(250,298,'#b8a8b4'),(296,316,'#a9bf86')]
    B_=disc(GC,GC,GR,GR,120); P.cover(B_,'#a98a68',dens=1.,var=.4,cell=420,rim=.05,wob=1.)
    for a0,a1,c in seg: A_=np.arange(a0,a1+.1,3); g=random.Random(int(a0)); L=[at(a,0) for a in A_]+[at(a,-150-60*math.sin((a-a0)/(a1-a0)*3.14)-24*math.sin(a*.3)) for a in A_[::-1]]; P.cover(L,c,dens=1.,var=.4,cell=240,rim=0,wob=1.5)
    P.cover(disc(GC,GC,430,430,60),'#c8683e',dens=.8,var=.4,cell=300,rim=0,wob=3); P.cover(disc(GC,GC,230,230,50),'#f0b040',dens=.9,var=.3,cell=200,rim=0,wob=2); P.lines(lambda s:[s.shape(disc(GC,GC,r,r,60),None,5,c=LN9) for r in(430,230)])
    g=random.Random(7)
    for _ in range(60):
        a=g.uniform(0,360); r=g.uniform(470,640); x,y=GC+math.cos(a)*r,GC+math.sin(a)*r; q=g.uniform(8,26); lay9(P,[(x+math.cos(b)*q*g.uniform(.8,1.1),y+math.sin(b)*q*.7) for b in np.linspace(0,6.283,8)[:-1]],'#c9a884',4)
    P.lines(lambda s:s.shape(B_,None,11,c=LN9))
    stand(-14,H_('#5f7f9c','#eef0e4','#3f78cc',1)); stand(0,H_('#c96a50','#f7ead0','#5f8f8a')); stand(14,H_('#b08a4e','#f6e3e0','#f2bc34',2)); [stand(a,lambda s:tree(s,0,0,1.2)) for a in(-24,-31,-38,7,21,27)]
    stand(44,lambda s:(s.shape([(-34,0,1),(-34,-50,1),(-6,-50,1),(-6,0,1)],'#e8dcc8',5,c=LN9),s.shape([(-40,-48,1),(-20,-72,1),(0,-48,1)],'#c9584a',5,c=LN9),s.line([(4,-34),(66,-34)],9,0,0,c=LN9),s.line([(4,-34),(66,-34)],4.5,0,0,c='#f4ece0')))
    [stand(a,lambda s:s.shape([(-40,4),(-20,-16),(0,2),(20,-16),(40,4)],'#7fbcc4',5,c=LN9)) for a in(62,70,78,94,102)]; stand(86,lambda s:(s.shape([(-60,0),(-56,-34),(-20,-52),(26,-44),(52,-14),(76,-34),(70,0)],'#5f86b4',5.5,c=LN9),s.line([(-30,-58),(-40,-86),(-56,-90)],5,0,0,c=LN9),s.line([(-30,-58),(-22,-86),(-6,-90)],5,0,0,c=LN9)))
    [stand(a,lambda s:cactus(s,0,0,1.1)) for a in(118,141)]; stand(150,lambda s:palm(s,0,0,1.5)); stand(130,lambda s:(s.shape([(-20,0,1),(-20,-56),(0,-68),(20,-56),(20,0,1)],'#3f78cc',5,c=LN9)))
    [stand(a,lambda s:palm(s,0,0,1.9)) for a in(160,167,181,193)]; [stand(a,lambda s:s.shape([(-46,0),(-52,-50),(-20,-86),(24,-84),(52,-46),(44,0)],'#4f8a62',5.5,c=LN9)) for a in(163,174,187,196)]
    [stand(a,lambda s:peak(s,0,4,k)) for a,k in((205,1.1),(213,1.7),(224,2.5),(236,1.9),(246,1.2))]
    for a,h,c in((254,120,'#8f7fa8'),(259,170,'#a8708a'),(264,140,'#7f8fb0'),(270,210,'#9a7fa8'),(276,150,'#b88a7a'),(281,190,'#7f8fb0'),(287,130,'#a8708a'),(292,100,'#8f7fa8')): stand(a,lambda s:(s.shape([(-32,0,1),(-34,-h,1),(34,-h,1),(32,0,1)],c,5.5,c=LN9),[s.shape([(x,-y,1),(x+13,-y,1),(x+13,-y+16,1),(x,-y+16,1)],'#ffd97a',3,c=LN9) for x in(-22,-6,10) for y in range(40,h-6,34)],s.shape([(-9,0,1),(-9,-24,1),(9,-24,1),(9,0,1)],'#3f78cc',4,c=LN9)))
    [stand(a,lambda s:fir(s,0,0,1.4)) for a in(302,308,315)]; return P
# ------------------------------------------------------------------ hot
def dune(w,h,c,seed,amp,base,st,lw=7):
    P=Cut(w,h); g=random.Random(seed); xs=list(range(-60,w+61,st)); T_=[(x,base+amp*math.sin(x*.0021+seed)+amp*.5*math.sin(x*.0053+seed*2)) for x in xs]; L=[(xs[0],h+60,1),(*T_[0],1)]+T_[1:-1]+[(*T_[-1],1),(xs[-1],h+60,1)]; P.cover(L,c,dens=1.,var=.42,cell=460,rim=.05,wob=2); P.lines(lambda s:s.line([q[:2] for q in L[1:-1]],lw,0,0,c=LN9))
    P.lines(lambda s:[s.line([(x,y),(x+l*.3,y-10),(x+l*.7,y-8),(x+l,y+4)],4,1,1,c=(0xc0,0x8c,0x52)) for x,y,l in[(g.uniform(0,w-200),g.uniform(base+amp+40,h-40),g.uniform(70,240)) for _ in range(int(w/70))]]); return P,(lambda x:base+amp*math.sin(x*.0021+seed)+amp*.5*math.sin(x*.0053+seed*2))
def dunef():
    P,_=dune(2880,620,'#f0cf96',3,60,220,120,5); return P
def dunem():
    P,y=dune(3300,900,'#eabf7a',5,80,330,130,6.5); from mp_bg import pyra,cactus,palm; P.top(lambda s:(pyra(s,700,y(700)+16,2.6),pyra(s,1010,y(1010)+20,1.7))); return P
def dunen():
    P,y=dune(4200,900,'#e2ae66',8,46,170,130,8); from mp_bg import cactus; g=random.Random(3); [lay9(P,[(x+math.cos(a)*q,y_+math.sin(a)*q*.6) for a in np.linspace(0,6.283,9)[:-1]],'#c99a6a',5) for x,y_,q in[(g.uniform(0,4200),g.uniform(330,840),g.uniform(14,40)) for _ in range(22)]]; return P
def skyh():
    """noon. too much of it"""
    P=Paper(1920,1080,'#fdf8ea'); grad_(P,((0,'#f0b460'),(300,'#f6cf88'),(700,'#fbe8bc'),(1080,'#fdf2d4')),.10); P.cover(disc(1430,230,120),'#fff4cc',dens=1.,var=.1,rim=0,wob=1); P.lines(lambda s:s.shape(disc(1430,230,120),None,6,c=(0xc8,0x84,0x3c))); P.lines(lambda s:[s.line([(1430+math.cos(a)*(150+10*(q%2)),230+math.sin(a)*(150+10*(q%2))),(1430+math.cos(a)*(200+30*(q%2)),230+math.sin(a)*(200+30*(q%2)))],7,1,1,c=(0xc8,0x84,0x3c)) for q,a in enumerate(np.linspace(0,6.283,17)[:-1])]); return P
# ------------------------------------------------------------------ green
def leafb(P,x,y,k,r,c,n=1,w=5):
    a=math.radians(r); R_=lambda p,q:(x+(p*math.cos(a)-q*math.sin(a))*k,y+(p*math.sin(a)+q*math.cos(a))*k); lay9(P,[R_(0,0),R_(60,-52),R_(160,-60),R_(270,0),R_(160,56),R_(60,46)],c,w); P.lines(lambda s:(s.line([R_(0,0),R_(140,-4),R_(256,0)],4*k**.5,0,1,c=BR),[s.line([R_(60+q*50,-2),R_(90+q*50,sg*(34-q*5))],3*k**.5,1,1,c=BR) for q in range(4) for sg in(-1,1)]))
def jungb():
    """behind"""
    P=Paper(2880,1300,'#a9cfa0'); grad_(P,((0,'#3f7a68'),(500,'#6fa87e'),(900,'#a8cf94'),(1300,'#8fb87c')),.16); g=random.Random(5)
    for x in range(40,2880,190): w=g.uniform(34,70); xx=x+g.uniform(-40,40); P.cover([(xx-w,1300,1),(xx-w*.8,600),(xx-w,-60,1),(xx+w,-60,1),(xx+w*.8,600),(xx+w*1.2,1300,1)],g.choice(('#5f9478','#6fa07c','#558a70')),dens=1.,var=.35,cell=300,rim=0,wob=2)
    for _ in range(46): leafb(P,g.uniform(-60,2900),g.uniform(-40,420),g.uniform(.8,1.7),g.uniform(20,160),g.choice(('#5f9a6c','#4f8a62','#6fae78','#7fb87c')),w=3.6)
    return P
JT=(260,980,1700,2420,3140,3860)
def jungm():
    """trunks one can climb. 4200 wide, ground at 1010"""
    P=Cut(4200,1500); g=random.Random(6)
    for q,x in enumerate(JT):
        w=62+10*(q%2); lay(P,[(x-w*1.9,1040,1),(x-w*.95,880),(x-w*.7,420),(x-w*.9,-60,1),(x+w*.9,-60,1),(x+w*.7,420),(x+w*.95,880),(x+w*2.,1040,1)],'#8a6a50',w=8,var=.45); P.lines(lambda s:[s.line([(x+w*g.uniform(-.5,.5),y),(x+w*g.uniform(-.5,.5),y+g.uniform(40,130))],4,1,1,c=BR) for y in range(40,960,70)])
        if q<5: x1=JT[q+1]; P.top(lambda s:[(s.line([(x+w*.6,y0),((x+x1)/2,y0+dp),(x1-w*.6,y0+20)],13,0,0,c=BR),s.line([(x+w*.6,y0),((x+x1)/2,y0+dp),(x1-w*.6,y0+20)],6,0,0,c=(0x7f,0xa8,0x5e))) for y0,dp in((90,190),)])
    xs=list(range(-60,4261,120)); L=[(xs[0],1600,1),(xs[0],1016,1)]+[(x,1014+14*math.sin(x*.01)) for x in xs[1:-1]]+[(xs[-1],1016,1),(xs[-1],1600,1)]; lay(P,L,'#6f9a64',w=8,var=.45,cell=420)
    for _ in range(60): x,y=g.uniform(0,4180),g.uniform(1030,1180); leafb(P,x,y,g.uniform(.4,.8),g.uniform(-160,-20),g.choice(('#7fb06c','#5f9a5c','#8fc078')),w=4.5)
    for x,c in((620,'#e8604a'),(1330,'#f0c040'),(2060,'#e0689a'),(2800,'#e8604a'),(3500,'#f0c040')): lay9(P,[(x-50,1030),(x-30,960),(x,940),(x+30,960),(x+50,1030)],'#7fb06c',5.5); [lay9(P,[(x+math.cos(a)*14,930+math.sin(a)*14),(x+math.cos(a-.4)*52,930+math.sin(a-.4)*52),(x+math.cos(a+.4)*52,930+math.sin(a+.4)*52)],c,5) for a in np.linspace(-2.8,-.3,5)]
    return P
def jungf():
    """close to the lens. 4800 x 1080, mostly hole"""
    P=Cut(4800,1080); g=random.Random(9)
    for x in range(0,4800,190): leafb(P,x+g.uniform(-50,50),-30,g.uniform(.55,.95),g.uniform(45,135),g.choice(('#2f6a54','#3f7a5c','#356f52')),w=7)
    for x in range(60,4800,760): [leafb(P,x+q*g.uniform(60,110),1120,g.uniform(.55,.85),-90+q*g.uniform(24,44),g.choice(('#2f6a54','#3f7a5c','#356f52')),w=7) for q in(-1,1,0)]
    return P
# ------------------------------------------------------------------ up, and then down
def alps():
    P=Cut(2880,900); g=random.Random(3)
    for x,h,w in((-20,460,480),(360,620,520),(860,480,460),(1300,760,620),(1880,560,520),(2360,680,560),(2860,460,480)): L=[(x-w*.62,960,1),(x-w*.2,900-h*.62),(x,900-h,1),(x+w*.24,900-h*.58),(x+w*.66,960,1)]; lay(P,L,'#9fb0c8',w=6,var=.4); lay(P,[(x-w*.16,900-h*.70,1),(x,900-h,1),(x+w*.19,900-h*.67,1),(x+w*.10,900-h*.60),(x+w*.03,900-h*.69),(x-w*.05,900-h*.58)],'#fbfdfe',w=5)
    return P
SLP=lambda x:250+.42*x+26*math.sin(x*.0042)-(max(0,x-5000)/420.)**2*190     # the way down, with a lip at 5420
def snow():
    """a long white way down that stops being there. 6200 x 3100"""
    P=Cut(6200,3200); LP=5420; xs=list(range(-60,5000,140))+list(range(5000,LP+1,60)); L=[(xs[0],3300,1),(xs[0],SLP(xs[0]),1)]+[(x,SLP(x)) for x in xs[1:-1]]+[(LP,SLP(LP),1),(LP-46,SLP(LP)+130),(LP-20,SLP(LP)+330),(LP-130,SLP(LP)+620),(LP-90,3300,1)]; P.cover(L,'#eef4f8',dens=1.,var=.3,cell=520,rim=.04,wob=2); P.lines(lambda s:s.line([q[:2] for q in L[1:]],8,0,0,c=LN9)); g=random.Random(4)
    P.wash([(x,SLP(x)+150+40*math.sin(x*.01)) for x in xs[:-1]]+[(LP-70,SLP(LP)+190),(LP-50,SLP(LP)+330),(LP-160,SLP(LP)+620),(LP-120,3300,1),(xs[0],3300,1)],'#b9cce0',.7,.5,0,wob=8,cell=460); P.lines(lambda s:[s.line([(x,SLP(x)+d),(x+l*.5,SLP(x+l*.5)+d-6),(x+l,SLP(x+l)+d)],4,1,1,c=(0x9c,0xb0,0xc8)) for x,d,l in[(g.uniform(0,4900),g.uniform(30,700),g.uniform(80,260)) for _ in range(80)]])
    from mp_bg import fir
    for x in list(range(260,5100,430)): xx=x+g.uniform(-90,90); k=g.uniform(1.6,3.); d=g.uniform(-6,10); P.top(lambda s:(fir(s,xx,SLP(xx)+d,k,'#5f8f88'),s.shape([(xx-9*k,SLP(xx)+d-46*k),(xx,SLP(xx)+d-61*k,1),(xx+9*k,SLP(xx)+d-46*k),(xx,SLP(xx)+d-42*k)],'#fbfdfe',4,c=LN9)))
    return P
def summit():
    """there is just enough room. 2200 x 1400, top at (1100,420)"""
    P=Cut(2200,1500); L=[(-60,1600,1),(-60,1330),(260,1080),(520,860),(760,650),(900,470),(980,424),(1230,420),(1330,470),(1500,640),(1760,850),(2020,1090),(2260,1330),(2260,1600,1)]; lay(P,L,'#eef4f8',w=8,var=.3,cell=420); P.wash([(200,1240),(620,880),(900,640),(1010,560),(1080,700),(1200,560),(1360,760),(1800,1010),(2260,1420),(2260,1600,1),(-60,1600,1)],'#b4c8de',.8,.5,0,wob=8,cell=420)
    for F in([(540,1120),(600,990),(660,960),(700,1010),(760,1060),(720,1150),(610,1170)],[(1480,930),(1540,860),(1610,850),(1660,940),(1690,1010),(1580,1040)],[(960,1040),(1010,900),(1070,860),(1110,930),(1170,980),(1140,1100),(1020,1120)],[(1230,740),(1270,670),(1310,660),(1350,740),(1300,790)]): lay9(P,[(*q,1) for q in F],'#8f9cb4',6)
    return P
# ------------------------------------------------------------------ everybody has one
DX=(300,900,1500,2100,2700,3300,3900,4500)
def facade(night=False):
    """a street of nothing but blue doors. 4800 x 1400, pavement at 1000"""
    P=Cut(4800,1500); q=lambda h:h if not night else '#%02x%02x%02x'%tuple(int(v*f) for v,f in zip([int(h[i:i+2],16) for i in(1,3,5)],(.42,.46,.66))); g=random.Random(3); cs=('#d98a6a','#c9b27a','#a9788a','#8fa8b8','#d9b08a','#9a8fb0','#c97a6a','#a8b48a'); 
    for i,x in enumerate(DX):
        h=(700,860,640,920,760,880,680,820)[i]; x0,x1=x-296,x+296; lay(P,[(x0,1004,1),(x0+4,1000-h,1),(x1-4,1000-h-6,1),(x1,1004,1)],q(cs[i]),w=7,var=.4,cell=380); 
        if i%4==0: lay(P,[(x0-10,1000-h+6,1),(x0+90,1000-h-110,1),(x1-90,1000-h-116,1),(x1+10,1000-h,1)],q('#6f5a6a'),w=7)
        elif i%4==1: lay(P,[(x0-10,1000-h+8,1),(x,1000-h-190,1),(x1+10,1000-h+2,1)],q('#7a5a50'),w=7)
        elif i%4==2: lay(P,[(x0-12,1000-h+22,1),(x0-12,1000-h-34,1),(x1+12,1000-h-40,1),(x1+12,1000-h+16,1)],q('#e8d8bc'),w=7)
        else: lay(P,[(x0-6,1000-h+6,1)]+[(x0+592*t,1000-h-60*abs(math.sin(t*9.42))) for t in np.linspace(.04,.96,16)]+[(x1+6,1000-h,1)],q('#5f7a86'),w=7)
        for r in range(int((h-330)//190)):
            for sx in(-1,0,1): wx,wy=x+sx*176,1000-h+50+r*190; lit=night and g.random()<.4; lay(P,rect(wx-50,wy,wx+50,wy+120,2,int(wx)%7),q('#fbf2dc'),w=5); lay(P,rect(wx-38,wy+12,wx+38,wy+108,2,int(wx)%5),'#ffd97a' if lit else q('#a9cdd6'),w=4); P.lines(lambda s:(s.line([(wx,wy+12),(wx,wy+108)],4,0,0,c=LN9),s.line([(wx-38,wy+58),(wx+38,wy+58)],4,0,0,c=LN9)))
        lay(P,[(x-108,1004,1),(x-108,706),(x-70,668),(x,656),(x+70,668),(x+108,706),(x+108,1004,1)],q('#f4e8d0'),w=6); lay(P,[(x-80,1004,1),(x-80,730),(x-50,698),(x,688),(x+50,698),(x+80,730),(x+80,1004,1)],q('#3f78cc') if not night else '#2c4f98',w=7); P.lines(lambda s:([s.shape(rect(x+a,b,x+a+50,b+90,2,3),None,4.5,c=LN9) for a in(-62,12) for b in(760,880)])); lay(P,disc(x+60,868,9),q('#f4d88a'),w=4); lay(P,rect(x-120,994,x+120,1016,2,3),q('#d8ccc0'),w=5); lay(P,disc(x+134,840,13),q('#e8c25a'),w=4)
        [lay(P,rect(x+sx*200-58,800,x+sx*200+58,940,2,3),'#ffd97a' if night and g.random()<.5 else q('#a9cdd6'),w=5) for sx in(-1,1)]
    lay(P,[(-60,1004,1),(4860,1004,1),(4860,1120,1),(-60,1120,1)],q('#cfc4bc'),w=6,var=.3); P.lines(lambda s:[s.line([(x,1006),(x-14,1118)],4,0,0,c=LN9) for x in range(40,4860,150)]); lay(P,[(-60,1118,1),(4860,1118,1),(4860,1560,1),(-60,1560,1)],q('#8f8a98'),w=7,var=.35,cell=420); P.lines(lambda s:[s.line([(x,1300),(x+150,1300)],14,0,0,c=(0xe8,0xe0,0xd0) if not night else (0x8a,0x90,0xb0)) for x in range(0,4800,330)]); return P
def facaden(): return facade(True)
# ------------------------------------------------------------------ the way home
def fhill():
    """a hill one comes over. behind it: morning. 3600 x 1500"""
    P=Cut(3600,1500); xs=list(range(-60,3661,120)); y=lambda x:760-300*math.sin(min(1.,max(0,x/3600.))*math.pi*.92)**1.4+8*math.sin(x*.01); L=[(xs[0],1600,1),(xs[0],y(xs[0]),1)]+[(x,y(x)) for x in xs[1:-1]]+[(xs[-1],y(xs[-1]),1),(xs[-1],1600,1)]; lay(P,L,'#9ab884',w=8,var=.45,cell=460); g=random.Random(2)
    P.lines(lambda s:[s.line([(x_,y(x_)+d),(x_+7,y(x_)+d-17),(x_+13,y(x_)+d)],4,1,1,c=(0x5f,0x86,0x58)) for x_,d in[(g.uniform(0,3560),g.uniform(30,600)) for _ in range(150)]]); fence(P,1900,3560,lambda x:y(x)+4,None,96); return P
ALL=dict(street=street,globe=globe,skyh=skyh,dunef=dunef,dunem=dunem,dunen=dunen,jungb=jungb,jungm=jungm,jungf=jungf,alps=alps,snow=snow,summit=summit,facade=facade,facaden=facaden,fhill=fhill)
if __name__=='__main__':
    for n in sys.argv[1:] or ALL: sv(n,ALL[n]())
