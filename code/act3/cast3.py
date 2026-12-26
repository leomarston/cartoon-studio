"""episode two: yesterday's dinner, a market, and a great many flies"""
from cast2 import *
JEL,LOB,LOBD,NOOD,MEAT,PEA,PARS,WOOD,WOODD,AWN1,AWN2,ORAN,APP,LEM,AUB,TOMA,FRID,FLYC,WING,FEYE,BAGC,COATB,COATG,DRESS,SKD,HAIRR,HAIRB=range(84,111)
PAL.update({JEL:('#a3d94c','#4f9a4a','#e4f7a4'),LOB:('#e2532f','#8c2338','#ff9a6c'),LOBD:('#b23a2e','#6a1c34',None),NOOD:('#f0cf72','#b98a4a',None),MEAT:('#8f5238','#54283a',None),PEA:('#8fc846','#4c8440','#d6f090'),PARS:('#4f9a3c','#24583c',None),WOOD:('#b67a4a','#6f4040',None),WOODD:('#8d5a3c','#523040',None),AWN1:('#e8b23c','#96603c',None),AWN2:('#f2e8d4','#a698a4',None),ORAN:('#f08a2c','#a84a38',None),APP:('#d43a36','#7e1c38',None),LEM:('#f2d23c','#b8883a',None),AUB:('#6a3a7c','#3a1e50',None),TOMA:('#e0452c','#8a2036',None),FRID:('#e9e2d2','#a094ac',None),FLYC:('#3c3a56','#1f1a34',None),WING:('#cfdde8','#9aa6c4',None),FEYE:('#c8362e','#7a1a34',None),BAGC:('#d9803a','#8a4238',None),COATB:('#3f6fae','#243a70',None),COATG:('#5c8a5a','#2e4a50',None),DRESS:('#d85a7c','#84305c',None),SKD:('#7a4a34','#46262e',None),HAIRR:('#b5502c','#6a2636',None),HAIRB:('#e2b85a','#9a6a40',None)})
# ------------------------------------------------ three dinners in one boy
def jelly(m,o,sq=1.,lean=(0,0),tag='j',R0=29.,H0=40.,k=1.,rimq=0.):
    """a jelly out of a mould: two rings of bumps and a flat top. sq = how tall, lean = where the top has got to"""
    o=V(o); h=H0*sq*k; w=k/math.sqrt(max(.35,sq)); at=lambda t,x=0,z=0: o+V(lean[0]*t**1.4+x,h*t+1.5*k,lean[1]*t**1.4+z); g=m.grp(); sl=math.degrees(math.atan2(lean[0],h))*.8; sz=math.degrees(math.atan2(lean[1],h))*.8; Rl=rot(0,sz,-sl) if (lean[0] or lean[1]) else np.eye(3); G=[]
    m.ell(at(.24),Rl,(R0*.86*w,h*.28,R0*.86*w),JEL,tag,'b',g,0); m.ell(at(.60),Rl,(R0*.62*w,h*.26,R0*.62*w),JEL,tag,'b2',g,0); m.cone(at(.74),at(.93),R0*.60*w,R0*.52*w,JEL,tag,'top',None,0,cap=2.2*k)
    if abs(lean[0])+abs(lean[1])>6: m.chain([at(t) for t in(.45,.58,.70,.82,.96)],[R0*q_*w for q_ in(.62,.60,.56,.52,.48)],JEL,tag,'top',None,0)
    for n,t,rr,a0,(ax,ay) in((9,.25,.76,.35,(10.6,.27)),(8,.60,.56,.0,(8.6,.21))):
        for i in range(n):
            a=i/n*6.283+a0; d=V(math.sin(a),0,math.cos(a)); c=at(t,d[0]*R0*rr*w,d[2]*R0*rr*w); m.ell(c,Rl,(ax*w,h*ay,ax*w),JEL,tag,(n,i),None,0)
            if d[2]>.25: G.append((c-o,ax*w,h*ay,d[0]))
    def gloss(K):
        for c,a,b,dx in G:
            x,y=c[0],c[1]; n_=math.cos(math.asin(max(-1,min(1,dx)))); K.fill([(x-a*.44*n_+math.cos(q)*a*.17*n_,y+b*.36+math.sin(q)*b*.24) for q in np.linspace(0,5.8,11)],'#fbffe2'); K.fill([(x-a*.18*n_+math.cos(q)*a*.08*n_,y+b*.60+math.sin(q)*b*.09) for q in np.linspace(0,5.6,8)],'#fbffe2'); K.fill([(x+a*.50*n_,y-b*.10),(x+a*.66*n_,y-b*.36),(x+a*.40*n_,y-b*.70),(x-a*.05*n_,y-b*.80),(x+a*.30*n_,y-b*.52)],'#d2f07a')
    m.decals.append(dict(o=o,R=np.eye(3),prims=[],draw=gloss,obj=tag,mats=[JEL],shade=(.80,.86,.78)))
    return at(.96)
def lobster_arm(m,sh,wr,F,op=.5,tag='lo',k=1.):
    el=ik(sh,wr,24*k,24*k,(-.5,-.4,-.7)); 
    for a,b,r1,r2,n in((sh,el,5.6,6.6,3),(el,wr,6.2,7.6,3)):
        for i in range(n): t0,t1=i/n,(i+1)/n+.05; p=V(a)+(V(b)-V(a))*t0; q=V(a)+(V(b)-V(a))*t1; m.cone(p,q,(r1+(r2-r1)*t0)*k,(r1+(r2-r1)*t0+1.6)*k,LOB,tag,('s',a is el,i),None,0,cap=1.4*k)
    X,Y,Z=F[:,0],F[:,1],F[:,2]; w=V(wr); f=lambda x,y,z:w+F@(V(x,y,z)*k); m.cone(f(0,2,0),f(-2,17,0),9.5*k,13.*k,LOB,tag,'palm',(g:=m.grp()),3,1.1,.62,Z); m.chain([f(-6,18,0),f(-11,30,0),f(-7,43,0),f(2,50,0)],[8.6*k,7.6*k,5.2*k,.8*k],LOB,tag,'big',None,0,1,.62,Z); a=op; q=lambda x,y: f(7+math.cos(a)*x+math.sin(a)*y,17-math.sin(a)*x*.4+math.cos(a)*y,1); m.chain([q(0,0),q(4,11),q(2,22),q(-6,29)],[6.4*k,5.6*k,4.0*k,.7*k],LOBD,tag,'thumb',None,0,1,.62,Z)
    for i,(x,y) in enumerate(((-3,24),(-3.6,31),(-1.6,38))): m.cone(f(x-1,y,0),f(x+3.4,y+1,0),2.2*k,.6*k,LOB,tag,('t',i),None,0)
    return el
def noodle_arm(m,sh,hd,f=0,tag='no',n=6,sag=14,r=1.75,ball=1.):
    sh,hd=V(sh),V(hd); L=np.linalg.norm(hd-sh); d=nz(hd-sh); u=nz(np.cross(d,(0,.3,1))); v=np.cross(d,u)
    for j in range(n):
        ph=j*1.7; pts=[]
        for i in range(13): t=i/12.; e=math.sin(t*math.pi); pts.append(sh+(hd-sh)*t+V(0,-sag*e,0)+(u*math.cos(ph)+v*math.sin(ph))*(2.6+1.6*e)+(u*math.sin(t*9+ph+f*.5)+v*math.cos(t*8-ph+f*.45))*1.9*e)
        m.chain(pts,[r]*13,NOOD,tag,j,None,0)
    if ball: m.ell(hd,np.eye(3),(8.6*ball,8.0*ball,8.4*ball),MEAT,tag,'ball',None,0); [m.chain([hd+rot(a*60,0,b_)@V(math.cos(t)*8.8,math.sin(t)*8.6,0)*ball for t in np.linspace(.2,2.9,8)],[1.5]*8,NOOD,tag,('w',a),None,0) for a,b_ in((0,20),(1,-25),(2,70))]; [m.cone(hd+V(3,6,5),hd+V(6,9,6),2.6,.4,PARS,tag,('p',i),None,0) for i in range(1)]
def parsley(m,h,Rh,lag,ob):
    """his hair has become the garnish"""
    g=m.grp(); m.ell(h(0,3.4,-2.2),Rh,(12.6,11.6,12.8),PARS,ob('hair'),'cap',g,0); m.box(h(0,-9.2,9.5),Rh,(13,14.6,11.5),5,-1,ob('hair'),'cap',g,2.0,op=1)
    B=[(-9,8.6,8,3.9),(-3.2,10.4,10.6,4.2),(3.4,10.2,10.8,4.0),(9,8.2,8,3.9),(-12.6,3,2,4.2),(12.6,3,2,4.2),(-12.4,-4,-3,3.6),(12.4,-4,-3,3.6),(-6,14.5,3,4.6),(6,14.5,3,4.6),(0,15.5,-3,5.0),(-9,12,-5,4.6),(9,12,-5,4.6),(-10,3,-10,4.8),(10,3,-10,4.8),(0,7,-13,5.4),(-6,-4,-12.5,4.6),(6,-4,-12.5,4.6)]
    for i,(x,y,z,r) in enumerate(B): d=lag@V(0,1,0)-V(0,1,0) if 0 else 0; m.ell(h(x,y,z),Rh,(r*1.16,r*.98,r*1.1),PARS,ob('hair'),i,None,0); q=1.0+.30; m.ell(h(x*1.22,y+r*.55,z*1.12),Rh,(r*.78,r*.70,r*.78),PARS,ob('hair'),(i,1),None,0)
    st=V(0,1,0); L=Rh@lag@Rh.T if 0 else np.eye(3)
    for i,(x,y) in enumerate(((-12,31),(1,38),(12,32))):
        a=h(x*.3,14,-1); b=h(x,y-3,-2)+(Rh@(lag@V(0,1,0)-V(0,1,0)))*8; m.cone(a,b,1.5,1.2,PARS,ob('hair'),('s',i),None,0); [m.ell(b+Rh@V(math.cos(q)*3.6,2.2+math.sin(q)*2.6,math.sin(q*2)*1.6),Rh,(4.0,3.3,3.6),PARS,ob('hair'),('s',i,n),None,0) for n,q in enumerate((.2,1.57,2.9))]
LFD=dict(D,root=(0,42,0),legs=0,noarm='RL',tin=0,claw=(-46,68,22),clawf=(-.2,.9,.4),clop=.5,noo=(48,56,22),jsq=1.,jl=(0,0),jy=0,nf=0,nball=1.)
def leftover(p={},m=None,tag='l'):
    q=dict(LFD); q.update(p); m=m or Mod(); root=V(q['root']); base=V(root[0]-q['jl'][0],q['jy'],root[2]-q['jl'][1]); top=jelly(m,base,q['jsq'],q['jl'],tag+'j'); q['root']=tuple(V(top[0],top[1]-7,top[2])); _,o=boy(q,m,tag,dict(hair=parsley)); cc,Rc=o['chest'],o['Rc']; f=lambda v: V(v)
    F=frame(q['clawf'],(0,.1,1)); lobster_arm(m,cc+Rc@V(-13,7,0),f(q['claw']),F,q['clop'],tag+'lo'); noodle_arm(m,cc+Rc@V(13,7,0),f(q['noo']),q['nf'],tag+'no',ball=q['nball'])
    return m,o
# ------------------------------------------------ market day
def fruit(m,o,R,kind,n=0,obj='fr'):
    o=V(o); m.box(o,R,(17,6,12),1.2,WOOD,obj,'c',(g:=m.grp()),0); m.box(o+R@V(0,3,0),R,(15.4,6,10.4),.8,WOODD,obj,'c',g,0,op=1); c_={'or':ORAN,'ap':APP,'le':LEM,'au':AUB,'to':TOMA}[kind]
    for i in range(12 if not n else 12-n):
        x,z=(-10+(i%4)*6.8,-6+(i//4)*6.2); m.ell(o+R@V(x,6.0+1.6*math.sin(i*2.3),z),np.eye(3),(4.0,3.9,4.0) if kind!='au' else (3,3,5.4),c_,obj,('f',i),None,0)
    if not n: [m.ell(o+R@V(-6.6+(i%3)*6.6,10.2+math.sin(i*1.7),(-3.2+(i//3)*6.0)),np.eye(3),(4.0,3.9,4.0) if kind!='au' else (3,3,5.4),c_,obj,('g',i),None,0) for i in range(6)]
def stall(m,o,yaw,kinds=('or','ap','le'),c=(AWN1,AWN2),obj='st',eaten=0):
    R=rot(yaw); f=lambda x,y,z:V(o)+R@V(x,y,z); m.box(f(0,44,0),R,(66,3,26),1.5,WOOD,obj,'t',None,0); m.box(f(0,22,-4),R,(62,20,18),2,WOODD,obj,'b',None,0)
    for x in(-62,62): m.cone(f(x,0,-22),f(x,150,-22),2.4,2.4,WOODD,obj,('p',x),None,0); m.cone(f(x,0,24),f(x,128,24),2.4,2.4,WOODD,obj,('q',x),None,0)
    for i in range(6): x=-57.5+i*23; A=R@rot(0,25,0); m.box(f(x,141,2),A,(11.6,1.6,34),1.0,c[i%2],obj+'a',i,None,0); m.cone(f(x-0,126.5,33),f(x,118,34),11.4,8.0,c[i%2],obj+'a',('v',i),None,0,1,.16,R[:,2],cap=.6)
    if not eaten: [fruit(m,f(-42+i*42,50,2),R@rot(0,14,0),k,0,obj+'f%d'%i) for i,k in enumerate(kinds)]
def longhair(col_,l=1.):
    def fn(m,h,Rh,lag,ob):
        g=m.grp(); m.ell(h(0,2.2,-1.8),Rh,(12.9,12.4,13.2),col_,ob('hair'),'cap',g,0); m.box(h(0,-9.8,9.5),Rh,(13,13.3,11.5),5,-1,ob('hair'),'cap',g,2,op=1)
        for i,x in enumerate((-11,-6,0,6,11)): m.chain([h(x,2,-7),h(x*1.25,-10*l,-11),h(x*1.3+2,-22*l,-9)],[6.2,5.6,1.2],col_,ob('hair'),i,None,0)
        for s in(-1,1): m.chain([h(s*3,11,7),h(s*9,7,10.4),h(s*12.4,-2,6)],[4.2,4.6,1.0],col_,ob('hair'),('f',s),None,0)
    return fn
def baldhat(col_):
    def fn(m,h,Rh,lag,ob): m.ell(h(0,5.4,-1),Rh,(12.6,8.6,13.2),col_,ob('hat'),0,None,0); m.cone(h(0,3.6,0),h(0,5.0,0),17,16,col_,ob('hat'),1,None,0,1,1,Rh[:,2],cap=.8); [m.ell(h(s*11.4,-1,-3),Rh,(2.6,4.6,5.6),GREY,ob('hair'),s,None,0) for s in(-1,1)]
    return fn
def plain(c1,c2):
    def fn(K): K.fill([(-14,14,1),(14,14,1),(14,-22,1),(-14,-22,1)],c1); K.line([(0,13),(0,-22)],.5,taper=False); [K.fill([(1.6+math.cos(a)*1.0,y+math.sin(a)*1.0) for a in np.linspace(0,6,9)],c2) for y in(7,0,-7,-14)]; K.fill([(-6,14,1),(6,14,1),(0,5,1)],c2)
    return fn
WOMAN=dict(facefn=None,hair=longhair(HAIRR),front=plain('#d85a7c','#f2e8d4'),noscarf=1,mats={SKIN:SKM,JACK:DRESS,TRIM:DRESS,GLOVE:SKM,PANT:COATB,SHOE:MOUS,EARIN:SAUS})
OLDM=dict(facefn=mface,hair=baldhat(COATG),front=plain('#5c8a5a','#e8dcc4'),noscarf=1,mats={SKIN:SKM,JACK:COATG,TRIM:COATG,GLOVE:SKM,PANT:WOODD,SHOE:MOUS,SOLE:MOUS,EARIN:SAUS})
GIRL=dict(facefn=None,hair=longhair(HAIRB,.7),front=plain('#e8b23c','#ffffff'),noscarf=1,mats={SKIN:SKD,JACK:AWN1,TRIM:AWN1,GLOVE:SKD,PANT:DRESS,EARIN:SKD})
def folk(m,sp,p,tag,k=1.):
    i0=m.snap(); q=dict(p,tin=0); s2={a:b for a,b in sp.items() if b is not None}; _,o=boy(q,m,tag,s2)
    if k!=1.: r=q.get('root',(0,72,0)); rescale(m,i0,k,(r[0],0,r[2]))
    return o
# ------------------------------------------------ one of them, close
def fly(m,o,R=None,k=1.,wing=0.,eye=0.,col_=FLYC,belly=0.,tag='fl'):
    R=np.eye(3) if R is None else R; o=V(o); i0=m.snap(); f=lambda x,y,z:o+R@V(x,y,z); m.ell(f(0,0,0),R,(9.5+belly*5,9+belly*5,10),col_,tag,'th',(g:=m.grp()),0); m.ell(f(0,-4-belly*2,-14),R,(8.5+belly*6,8+belly*6,12+belly*4),col_,tag,'ab',g,3); m.ell(f(0,3,11),R,(9.4,8.6,7.6),col_,tag,'hd',None,0)
    for s in(-1,1): m.ell(f(s*7.6,5.4,13.4),R@rot(s*30),(5.9,6.8,5.4),FEYE,tag+'e',s,None,0); m.chain([f(s*5,-6,3),f(s*13,-10,6),f(s*15,-17,7)],[1.2,1.0,.8],col_,tag,('l',s,0),None,0); m.chain([f(s*6,-6,-3),f(s*15,-10,-5),f(s*18,-18,-6)],[1.2,1.0,.8],col_,tag,('l',s,1),None,0); W_=R@rot(s*28,-20-wing*30,s*(8+wing*36)); m.ell(f(s*9,9,-9)+W_@V(s*9,2,-9),W_,(7.4,.8,15),WING,tag+'w',s,None,0)
    m.cone(f(0,-1,17),f(0,-6,20),1.8,2.6,col_,tag,'pr',None,0); rescale(m,i0,k,o)
def pea(m,o,r=6.,R=None,face=1,tag='pe',blink=0,wings=0):
    R=np.eye(3) if R is None else R; o=V(o); m.ell(o,R,(r,r*.97,r),PEA,tag,0,None,0); i=len(m.P)-1
    if face: m.decals.append(dict(o=o,R=R,prims=[i],draw=lambda K:[(K.fill([(s*.34*r+math.cos(a)*.17*r,.12*r+math.sin(a)*.24*r*(1-blink)) for a in np.linspace(0,6,12)],'#ffffff') if blink<.8 else K.line([(s*.34*r-.17*r,.1*r),(s*.34*r,.02*r),(s*.34*r+.17*r,.1*r)],.07*r),K.fill([(s*.30*r+math.cos(a)*.08*r,.12*r+math.sin(a)*.10*r) for a in np.linspace(0,6,9)],'#1c2418') if blink<.5 else None) for s in(-1,1)],obj=tag,mats=[PEA],far=r*3))
    if wings: [m.ell(o+R@V(s*r*.9,r*.8,-r*.4),R@rot(s*30,0,s*30),(r*.7,r*.1,r*.35),WING,tag+'w',s,None,0) for s in(-1,1)]
# ------------------------------------------------ the swarm: hundreds of dots that agree on a shape
SPAD=300                       # shapes may be off the picture
class Swarm:
    def __init__(s,n=1100,seed=3): r=np.random.default_rng(seed); s.n=n; s.u=r.random(n); s.v=r.random(n); s.ph=r.random(n)*6.283; s.sp=.7+r.random(n)*.9; s.sz=r.uniform(.75,1.35,n); s.r=r
    def pts(s,mask):
        """mask: uint8 picture (any size W/4 x H/4). the same fly always goes to about the same place in a shape"""
        k=mask.tobytes()[::997]; ys,xs=np.where(mask>127)
        if len(ys)==0: return np.zeros((s.n,2))
        e=cv2.morphologyEx(mask,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)); ye,xe=np.where(e>127); m_=int(s.n*.45); o=np.lexsort((ys//6,xs//6)); a=np.stack([xs[o],ys[o]],1); i=(s.u*(len(a)-1)).astype(int); p=a[i].astype(float); an=np.arctan2(ye-ys.mean(),xe-xs.mean()); oe=np.argsort(an); b=np.stack([xe[oe],ye[oe]],1); j=(s.u[:m_]*(len(b)-1)).astype(int); p[:m_]=b[j]; return p*4+2-SPAD*4
    def draw(s,img,p,f,size=5.,spread=7.,col_=(38,32,58),wing=(150,146,184),mass=.62,fill=None,fa=0.):
        """on the finished picture. new wobble on every drawing. where they are thick, they are one dark thing"""
        q=p+np.stack([np.sin(f*s.sp*1.9+s.ph)*spread+np.sin(f*.7+s.ph*3)*spread*.6,np.cos(f*s.sp*1.7+s.ph*2)*spread+np.cos(f*.9+s.ph*5)*spread*.6],1)
        if fill is not None and fa>0: a=cv2.resize(cv2.GaussianBlur(fill[SPAD:SPAD+H//4,SPAD:SPAD+W//4],(0,0),1.3),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)[...,None]*(fa/255.); img[:]=(img*(1-a)+np.array([52,43,76],np.float32)*a).astype(np.uint8)
        if mass:
            d=np.zeros((H//8+16,W//8+16),np.float32); x=(q[:,0]/8+8).astype(int); y=(q[:,1]/8+8).astype(int); ok=(x>=0)&(y>=0)&(x<d.shape[1])&(y<d.shape[0]); np.add.at(d,(y[ok],x[ok]),1.); d=cv2.GaussianBlur(d,(0,0),2.1); a=np.clip((d*(8./size)**-1.*14.-.35)*1.6,0,1)*mass; a=cv2.resize(a,((W//8+16)*8,(H//8+16)*8),interpolation=cv2.INTER_CUBIC)[64:64+H,64:64+W]; a=np.clip(a,0,1)[...,None]; img[:]=(img*(1-a)+np.array([64,52,88],np.float32)*a).astype(np.uint8)
        for (x,y),z,h in zip(q,s.sz,s.ph):
            r=size*z
            if -20<x<W+20 and -20<y<H+20:
                c=(int(x*8),int(y*8)); a=math.degrees(h)+f*17; cv2.ellipse(img,(int((x-r*.8)*8),int((y-r*.8)*8)),(int(r*8*.72),int(r*8*.34)),a%50+20,0,360,wing,-1,cv2.LINE_AA,3); cv2.ellipse(img,(int((x+r*.8)*8),int((y-r*.8)*8)),(int(r*8*.72),int(r*8*.34)),-(a%50)-20,0,360,wing,-1,cv2.LINE_AA,3); cv2.ellipse(img,c,(int(r*9),int(r*8)),math.degrees(h),0,360,col_,-1,cv2.LINE_AA,3)
        return img
def shape(*polys,holes=()):
    m=np.zeros((H//4+2*SPAD,W//4+2*SPAD),np.uint8)
    for P in polys: cv2.fillPoly(m,[np.round(np.asarray(P,float)/4+SPAD).astype(np.int32)],255)
    for P in holes: cv2.fillPoly(m,[np.round(np.asarray(P,float)/4+SPAD).astype(np.int32)],0)
    return m
