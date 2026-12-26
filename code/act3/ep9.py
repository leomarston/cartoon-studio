"""Grandmother Eats"""
from t12 import *
E6={}
def shot6(name,n):
    def d(fn): E6[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
KP.update(tint(PAL,(1.04,.96,.86),(.92,.74,.86))); DUSK.update(tint(PAL))
def spoonk(m,h,d,full=1,k=1.25): h=V(h); d=nz(d); swood(m,h,d,k); m.ell(h+d*22*k+V(0,1.6,0),frame(d,(1,0,0)),(3.6*k,5.4*k,1.8*k),SAUC,'spf','f',None,0) if full else None
def gpot(m,x=8,z=30): P0=V(x,87,z); m.cone(P0,P0+V(0,26,0),21,22,COATB,'pt','b',None,0,cap=2,mat2=SAUC); [m.chain([P0+V(s*21,18,-4),P0+V(s*27,19,0),P0+V(s*21,18,4)],[1.8]*3,MOUS,'pt',s,None,0) for s in(-1,1)]; return P0+V(0,26,0)
@shot6('a1',112)
def a1_9(f):
    """she never tastes"""
    g=two(f); cam=Cam((-6,132,204),(8,116,6),40,roll=-1); im=bgk('k1',kitchen,cam); m=Mod(); counter(m,34,0,150,86); T=gpot(m,-20,34); st=g*.34 if g<52 else 52*.34; mill=16<=g<44; tw=(g*.9 if mill else 0); up_=keys(g,[(54,0),(66,1,'io')]) if g>=54 else 0
    h=(T+V(8*math.cos(st),20,6*math.sin(st)))*(1-up_)+V(-52+40,113,24)*up_; d=nz(V(.12,-1,.1)*(1-up_)+V(-.75,.05,-.6)*up_) if g>=54 else V(.12,-1,.1); lk=keys(g,[(74,0),(80,1.,'snap'),(94,1.),(100,0,'io')]) if g>=74 else 0
    gran(GR(root=(-40,96,-14),che=(10,6,0),hea=keys(g,[(0,(14,16,0)),(16,(4,8,0),'io'),(44,(4,8,0)),(50,(14,14,0),'io'),(66,(12,6,0),'io'),(112,(12,6,0))]),Lh=tuple(h),Lf=(-.2,-.2,.8) if up_<.5 else (-.4,.6,.4),Lk='fist',Rh=(-34,130,34) if mill else (-70,104,18),Rf=(.2,-.8,.4) if mill else (0,-.4,.8),Rk='fist' if mill else 'open',face=dict(smile=.8,lens=1)),m); spoonk(m,h,d,1 if g>=54 else 0)
    if mill: q=V(-34,130,34); m.cone(q-V(0,14,0),q+V(0,6,0),3.6,2.6,WOOD,'ml','b',None,0,cap=.6); m.ell(q+V(0,11,0),rot(tw*40),(4,4.4,4),WOODD,'ml','k',None,0); m.cone(q+V(0,15,0),q+V(math.cos(tw)*7,16,math.sin(tw)*7),.8,.8,CHROME,'ml','c',None,0)
    bf=keys(g,[(0,dict(open=.8,mouth='smirk',brow=(0,.8),look=(-.6,.2))),(60,dict(open=.8,mouth='smirk',brow=(0,.8),look=(-.6,.2))),(68,dict(open=1.,mouth='o',brow=(1.2,1.2),look=(-.8,.3)),'snap'),(80,dict(open=1.,wide=.8,mouth='schrei',brow=(1.4,1.4),look=(-.8,.3)),'snap')]); sh_=14*math.sin(g*1.1) if g>=84 else 0
    boy(place(dict(root=(0,70,0),che=(-10,6 if g<66 else 0,0),hea=(-26+sh_,2,0),Rh=(-26,104,38) if g<80 else (-34,112,40),Lh=(24,104,38) if g<80 else (30,112,40),Rf=(.1,.9,.3),Lf=(-.1,.9,.3),Rk='fist' if g<80 else 'open',Lk='fist' if g<80 else 'open',tin=0,face=bf),76,-4,0),m)
    if g<80: [ (m.cone(V(76+x,104,34)-V(0,6,0),V(76+x,104,34)+V(0,10,0),.9,.8,CHROME,'fk%d'%i,'h',None,0),m.ell(V(76+x,118,34),np.eye(3),(2.6,3.6,1),CHROME,'fk%d'%i,'b',None,0) if i else [m.cone(V(76+x+e,114,34),V(76+x+e,121,34),.6,.4,CHROME,'fk%d'%i,e,None,0) for e in(-2,0,2)]) for i,x in enumerate((-26,24))]
    im=show(im,m,cam,klook(g0=6)); fx=Fx(); q=cam.pr(T)[0]; steam(fx,[(x,y,s*.8) for x,y,s in jet(q[0]-20,q[1],-.05,-1,300,g,n=6,r0=10,r1=40)])
    if mill: r=random.Random(g); [fx.poly(ell_(q[0]-70+r.uniform(-26,26),q[1]-60*r.random()+10,3,3,6),INK) for _ in range(12)]
    return grade(lay(im,fx),vig=.24)
@shot6('a2',84)
def a2_9(f):
    """just this once"""
    g=two(f); cam=Cam((-14,128,96),(-34,130,0),34,roll=-2); im=bgk('k2',kitchen,Cam((-6,132,150),(-20,134,-60),40),1.6); m=Mod(); up_=keys(g,[(0,0),(48,0),(56,1.,'io'),(84,1.)]); fog=keys(g,[(10,0),(20,1,'io'),(30,1),(36,0,'io')]) if g>=10 else 0; sl=E_('snap',(g-32)/5.) if 32<=g<52 else 0; shr=6*math.sin(max(0,min(1,(g-42)/6.))*math.pi)
    h=V(-8,108,30)*(1-up_)+V(-17,118,24)*up_; d=nz(V(-.8,.15,-.55)); gran(GR(root=(-40,96+shr*.4,-14),che=(10,4,0),hea=keys(g,[(0,(14,12,0)),(10,(14,16,0)),(16,(14,8,0),'io'),(32,(14,8,0)),(38,(18,4,-6),'io'),(48,(14,4,0),'io'),(56,(14,0,0),'io'),(62,(14,-8,0),'io'),(74,(14,-6,0))]),Lh=tuple(h),Lf=(-.4,.6,.4),Lk='fist',Rh=(-66,100+shr,18),Rk='relax',slide=sl,face=dict(smile=keys(g,[(0,0),(40,.6),(62,.2),(66,2.2,'snap')]),brow=keys(g,[(0,0),(32,1.6,'snap'),(52,0),(64,2.,'snap')]),over=1 if sl>.4 else 0,lens=1,look=(.4,-.6))),m); spoonk(m,h,d,1 if g<60 else 0,1.1); im=show(im,m,cam,klook(g0=6,lw=5.4)); fx=Fx(); q=cam.pr(h+d*24)[0]
    if g<58: steam(fx,[(x,y,s*.5) for x,y,s in jet(q[0],q[1]-20,-.1,-1,260,g,n=5,r0=8,r1=34)])
    if fog>.02:
        for s in(-1,1): c=cam.pr(V(-40+s*5.8+4,132.6,2.5))[0]; fx.poly(ell_(c[0],c[1],66,64),'#ffffff',int(220*fog))
    if 60<=g<64: star(fx,q[0],q[1],110,seed=2,cols=(('#fff6c8',1.),))
    return grade(lay(im,fx),shake(f,66,6,16,2),vig=.24)
@shot6('a3',48)
def a3_9(f):
    """no no no"""
    g=two(f); cam=Cam((70-10*E_('io',f/40.),118,108-22*E_('io',f/40.)),(78,116,-4),36,roll=3); im=bgk('k3',kitchen,Cam((60,118,170),(90,126,-60),42,roll=3),1.6); m=Mod(); k=E_('io',g/36.); boy(place(dict(root=(0,70,0),che=(-10,-6*k,0),hea=(-20,-4,0),Rh=(-20-12*k,104+16*k,40),Lh=(20+12*k,104+16*k,40),Rf=(0,1,.1),Lf=(0,1,.1),Rp=(0,0,1),Lp=(0,0,1),Rk='open',Lk='open',tin=0,face=dict(open=1.,wide=1.,pin=1 if g>14 else 0,mouth='schrei',mw=1.+.25*k,brow=(1.4+.6*k,1.6))),76,-4,0),m); im=show(im,m,cam,klook(g0=6,lw=5.4)); fx=Fx(); y=keys(g,[(0,0),(18,900,'in')]); [fx.poly([(x+a*math.cos(q)-b*math.sin(q),500+y+a*math.sin(q)+b*math.cos(q)) for a,b in((-9,-80),(9,-80),(7,80),(-7,80))],c) for x,q,c in((300,g*.3,INK),(1560,-g*.34,INK),)] if g<18 else None; return grade(lay(im,fx),vig=.3)
@shot6('a4',40)
def a4_9(f):
    """and up"""
    g=two(f); c=('#ffe8a0','#c85a4a','#5a2a6a'); im=hot(g,c,spin=2.6); cam=Cam((0,50,250),(0,70,0),44,roll=-3); k=keys(g,[(0,1.),(8,.78,'io'),(12,1.5,'out'),(16,1.2,'in'),(22,2.3,'out'),(26,1.9,'in'),(36,7.,'in')]); sq=1.; m=Mod(); i0=m.snap(); gran(dict(root=(0,48,0),che=(0,8 if g<8 else 0,0),Rh=(-40,60 if g<10 else 96,10),Lh=(40,60 if g<10 else 96,10),Rk='open',Lk='open'),m); rescale(m,i0,k,(0,10,0)); cel,T,O=draw(m,cam,look(ground=None),lines=False); fx=Fx(); rays(fx,W/2,H*.52,g,34,380,1700,'#fffbe0',(4,18),a=180)
    if g in(8,10,18,20): star(fx,W/2,H*.52,640,seed=g,n=15,cols=((c[1],1.),(c[0],.7),('#ffffff',.4)))
    im=over(lay(im,fx),sil(cel,'#fffdf4',(c[1],6))); im=cv2.addWeighted(im,1-(f-35)/5.,np.full_like(im,255),(f-35)/5.,0) if f>=36 else im; return grade(im,((g//2%2*2-1)*7,(g//4%2*2-1)*5))
def front6(cam,part=0,shy=0.):
    """her house and the neighbours, seen from across the road. part 1 = only the houses, to lay in front of whoever is behind them"""
    if isinstance(part,int):
        d=np.zeros((H,W,3),np.float32); hang(d,cam,'sky',sky(),(-13000,14200,-5000),(26000,0,0),(0,-15000,0))
        for i,(k,s_) in enumerate((('tall',4),('grey',5),('plaster',7),('tall',16),('grey',15),('brick',11),('tall',9))): im=facade(k,s_); hang(d,cam,'f%s%d'%(k,s_),im,(-2150+i*610,1000+60*math.sin(i*2),-900),(600,0,0),(0,-1000,0),fog=FOG)
    else: d=part.astype(np.float32)
    for k,s_,x in(('grey',10,-960),('plaster',13,362)): im=facade(k,s_); hang(d,cam,'f%s%d'%(k,s_),im,(x,840,0),(600,0,0),(0,-840,0))
    hang(d,cam,'hs5a',cached('hs5a',lambda:house('a')),(-360,760+shy,2),(720,0,0),(0,-760,0)); rm=np.zeros((8,8,4),np.uint8); return np.clip(d,0,255).astype(np.uint8)
def road6(im,cam):
    d=im.astype(np.float32); G=road(); q4=G.shape[0]//4; [hang(d,cam,'rd6%d'%i,G[i*q4:(i+1)*q4],(-1800+j*1040,0,20),(1040,0,0),(0,0,600)) for j in range(4) for i in(0,)]; return np.clip(d,0,255).astype(np.uint8)
@shot6('a5',104)
def a5_9(f):
    """through the roof"""
    g=two(f); cam=Cam((-60,90,1060),(10,640-40*E_('io',(g-30)/30.),0),58,roll=3); im=bgk('k5',front6,cam); sh_=(((g//2)%2*2-1)*(2+g*.12),((g//4)%2*2-1)*(2+g*.1)) if g<28 else shake(f,28,24,26,2); jig=(6*math.sin(f*2.3) if 8<=g<28 else 0); m=Mod(); K=10.5; y=keys(g,[(28,-900),(42,130,'out'),(50,10,'io'),(62,50,'io')]) if g>=28 else None
    if y is not None:
        dy=y/K; X,Z=0,-330; hh=48+keys(g,[(28,50),(48,0,'io')])+dy; i0=m.snap(); o=giant(m,dict(root=(X,48+24+dy,Z),che=(0,6,0),hea=keys(g,[(28,(0,-10,0)),(50,(0,10,0),'io'),(62,(0,8,0)),(70,(-34,4,0),'io'),(80,(-34,4,0)),(90,(34,6,0),'io')]),Rh=(X-46,hh+30,Z+30),Lh=(X+46,hh+30,Z+30),Rk='open',Lk='open',Rf=(0,-.4,1),Lf=(0,-.4,1),slide=1. if 60<=g<100 else 0,face=dict(over=1 if g>=60 else 0,brow=1.4 if g>=60 else 0,smile=.4)),1.,1); rescale(m,i0,K,(X,0,Z)); im=show(im,m,cam,L7(ground=None,lw=5.4))
    if g>=34: d9=im.astype(np.float32); B9=np.zeros((8,8,4),np.uint8); B9[:]=(96,54,66,255); hang(d9,cam,'rm9',B9,(-110,420,-4),(220,0,0),(0,-230,0)); im=d9.astype(np.uint8)
    im=front6(cam,im,jig*.5); im=road6(im,cam)
    if y is None: m=Mod(); roofhat(m,(0,752+abs(jig)*1.4,-150),rot(0,0,jig*.35),23.5); im2=show(im,m,cam,L7(ground=None,lw=5.4)); im=im2
    fx=Fx(); r=random.Random(5)
    if g>=28:
        for i in range(44):
            t=(g-28-r.uniform(0,4))/24.
            if t<0: continue
            P0=V(r.uniform(-330,330)*(1+t*1.5),760+r.uniform(200,760)*t-760*t*t,60+r.uniform(-60,300)*t); q=cam.pr(P0)[0]; s_=cam.F*r.uniform(8,26)/max(80,(P0-cam.p)@cam.f); a=t*9+i; pts=[(q[0]+math.cos(a+k*1.57)*s_*(1. if k%2 else .55),q[1]+math.sin(a+k*1.57)*s_*(1. if k%2 else .55)) for k in range(4)]; fx.poly([(x+(x-q[0])/s_*3.4,y_+(y_-q[1])/s_*3.4) for x,y_ in pts],INK); fx.poly(pts,('#c8553c','#c9824e','#8a5a48')[i%3])
        t=(g-28)/26.
        if t<1: q=cam.pr(V(0,760,0))[0]; steam(fx,[(q[0]+(i-6)*100*(.5+t),q[1]+10-60*math.sin(i*1.7)*t,(70+40*math.sin(i*2.3))*(1-t)*1.3) for i in range(13)],('#d8c0c0','#9a7c94'))
    elif g>=8: r=random.Random(g); [steam(fx,[(cam.pr(V(x,756,10))[0][0],cam.pr(V(x,756,10))[0][1]-r.uniform(0,30),r.uniform(8,20))],('#e8d4d0','#a88ca0')) for x in range(-330,340,70)]
    return grade(lay(im,fx),sh_)
# ---------------------------------------------------------------- the town
def gtown(im,cam,p,lk=None,roof=1,near=0.,extra=None,k=1.5):
    m=Mod(); o=giant(m,p,k,roof); 
    if extra: extra(m,o)
    im=show(im,m,cam,lk or L7(ground=0.,lw=5.)); return citynear(im,cam,near),o
def gtown9(im,cam,p,near,extra):
    m=Mod(); o=giant(m,p,1.5,1); extra(m,o); im=show(im,m,cam,L7(ground=0.,lw=4.8)); return citynear(im,cam,near,[t for t in CITY if t[2]<-20 or not(-110<t[1]+20<170)]),o
def cloudlet(fx,x,y,s,g=0,n=6): steam(fx,[(x+(i-n/2+.5)*46*s,y+14*s*math.sin(i*2.1+g*.02),(44+18*math.sin(i*1.7))*s) for i in range(n)],('#fbe0d4','#d098a8'))
@shot6('b1',100)
def b1_9(f):
    """she is taller than the town hall"""
    g=two(f); cam=Cam((-50+30*E_('io',f/100.),22,300),(0,112+16*E_('io',f/60.),0),46,roll=-3); im=cityfar(cam); st=max(0,1-g/16.); y=0; w=math.sin(g*.25); im,_=gtown(im,cam,dict(root=(0,48-6*st,0),che=(10,6*st,0),hea=keys(g,[(0,(10,16,0)),(14,(10,2,0),'io'),(26,(10,2,0)),(34,(-46,4,0),'io'),(48,(-46,4,0)),(58,(52,4,0),'io'),(74,(52,4,0)),(82,(0,8,0),'io'),(100,(0,8,0))]),Rh=(-38,58+2*w,14),Lh=(38,58-2*w,14),face=dict(smile=keys(g,[(0,.2),(80,.2),(88,1.8,'io')]),lens=1))); fx=Fx(); hc=cam.pr(V(0,150,20))[0]
    [cloudlet(fx,(x0+g*2.2+350)%(W+700)-350,y0,s,g) for x0,y0,s in((160,300,1.),(1500,250,.8),(820,640,1.5))]
    if 84<=g<94: glint(fx,cam.pr(V(-8,142,18))[0],120*(1-abs(g-88)/6.))
    r=random.Random(3)
    for i in range(5): a=g*.09+i*1.25; x=hc[0]+math.cos(a)*300; y_=hc[1]-40+math.sin(a)*70+math.sin(g*.5+i)*6; fl=math.sin(g*.9+i)*13; fx.ink(np.array([(x-24,y_-fl),(x-9,y_-7),(x,y_),(x+9,y_-7),(x+24,y_-fl)]),4.6,INK) if math.sin(a)>-.2 or abs(math.cos(a))>.55 else None
    return grade(lay(im,fx),shake(f,2,12,14,1) if f<20 else (0,0))
def lens9(im,L,Rr,g,k=1.):
    """through her glasses: the left one sees the town, the right one sees what it is for"""
    o=np.zeros((H,W,3),np.uint8); o[:]=(150,100,72); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); o=(o*(1.05-.35*np.clip(yy/H,0,1)[...,None])).clip(0,255).astype(np.uint8); fx=Fx(); fx.blob([(W/2-70,560),(W/2,500),(W/2+70,560),(W/2+96,800),(W/2,880),(W/2-96,800)],'#a86a48'); fx.ink(np.array([(W/2-96,800),(W/2-40,858),(W/2+40,858),(W/2+96,800)]),7,INK); [fx.poly([(W/2+s*190,120),(W/2+s*430,30),(W/2+s*760,80),(W/2+s*440,86)],'#a59cb8') for s in(-1,1)]; o=lay(o,fx)
    for s,im_ in((-1,L),(1,Rr)):
        cx,cy,r_=int(W/2+s*470),int(H*.50),410; t=cv2.resize(im_,(1520,855),interpolation=cv2.INTER_AREA); x0=(1520-2*r_)//2; y0=(855-2*r_)//2; pt=t[y0:y0+2*r_,x0:x0+2*r_]; M_=np.zeros((2*r_,2*r_),np.uint8); cv2.circle(M_,(r_,r_),r_-4,255,-1,cv2.LINE_AA); M_=M_[...,None]/255.; Y,X=np.mgrid[0:2*r_,0:2*r_].astype(np.float32); sh=np.clip(1-((X-r_*.6)**2+(Y-r_*.5)**2)/(r_*r_*1.9)*.35,.6,1)[...,None]; pt=np.clip(pt*sh+20,0,255); d=o[cy-r_:cy+r_,cx-r_:cx+r_]; d[:]=(d*(1-M_)+pt*M_).astype(np.uint8); cv2.circle(o,(cx,cy),r_+14,(24,16,32),52,cv2.LINE_AA); cv2.circle(o,(cx,cy),r_+14,(66,42,54),38,cv2.LINE_AA); cv2.ellipse(o,(cx-150,cy-190),(120,46),-38,0,360,(255,255,255),-1,cv2.LINE_AA)
    cv2.line(o,(W//2-60,H//2-40),(W//2+60,H//2-40),(24,16,32),44,cv2.LINE_AA); cv2.line(o,(W//2-60,H//2-40),(W//2+60,H//2-40),(66,42,54),30,cv2.LINE_AA); return o
def plate_(m): m.box((0,-3,0),np.eye(3),(160,3,90),1,WOOD,'brd','b',None,0)
@shot6('b2',112)
def b2_9(f):
    """oh, how convenient"""
    g=two(f); i=min(3,g//28); k=g-i*28; e=E_('back',(k-8)/6.) if k>=8 else 0; bg=lambda:bgk('k9',lambda c:kitchen(c),Cam((0,130,170),(0,118,0),44),3.)
    if i==0:
        cam=Cam((0,80,120),(0,16,0),44); a=cityfar(cam,-300); m=Mod(); stadium(m,(0,0,0),1.5,0); a=show(a,m,cam,L7(ground=0.)); m=Mod(); c2=Cam((0,132,150),(0,110,0),44); b=bg(); counter(m,34,0,150,86); P0=V(0,87,24); m.cone(P0,P0+V(0,30,0),30,31,COATB,'pt','b',None,0,cap=2,mat2=SAUC); [m.chain([P0+V(s*30,22,-4),P0+V(s*38,23,0),P0+V(s*30,22,4)],[2.2]*3,MOUS,'pt',s,None,0) for s in(-1,1)]; b=show(b,m,c2,klook())
    elif i==1:
        cam=Cam((-20,34,110),(0,44,0),46); a=cityfar(cam,-100); m=Mod(); wtower(m,(0,0,0),None,1.3); a=show(a,m,cam,L7(ground=0.)); m=Mod(); c2=Cam((0,132,150),(0,112,0),44); b=bg(); counter(m,34,0,150,86); q=V(0,88,24); m.cone(q,q+V(0,34,0),13,11,LENS,'sk','b',None,0,cap=1.5); m.cone(q+V(0,33,0),q+V(0,42,0),12,8,CHROME,'sk','t',None,0,cap=2); m.cone(q+V(0,2,0),q+V(0,20,0),12.2,11.6,CRM,'sk2','s',None,0,cap=1) ; b=show(b,m,c2,klook())
    elif i==2:
        cam=Cam((-30,24,130),(0,52,0),46); a=cityfar(cam,-100); m=Mod(); crane(m,(0,8,0),(.06,1,0),1.15,62,bowl=0); m.box((14,75,0),np.eye(3),(34,1.6,1.8),.4,CRAN,'jib','j',None,0); m.cone((40,74,0),(40,52,0),.3,.3,CAP2,'jib','r',None,0); a=show(a,m,cam,L7(ground=0.)); m=Mod(); c2=Cam((0,132,150),(0,116,0),44); b=bg(); counter(m,34,0,150,86); swood(m,V(0,104,24),V(.25,1,0),1.7); b=show(b,m,c2,klook())
    else:
        cam=Cam((0,64,70),(0,0,0),44); a=cityfar(cam,-300); m=Mod(); [busb(m,(-33+j*13.4,0,4*(j%2)-2),rot(6*math.sin(j)),1.7,'b%d'%j) for j in range(6)]; a=show(a,m,cam,L7(ground=0.)); m=Mod(); c2=Cam((0,170,110),(0,90,24),40); b=bg(); counter(m,34,0,150,86); m.cone((0,87,24),(0,90,24),30,38,CRM,'pl','p',None,0,cap=1); [m.chain([V(-24+j*9,92+(j%2)*3,6+4*(j%3)),V(-22+j*9,93+(j%2)*3,24),V(-26+j*9,92+(j%2)*3,42-3*(j%3))],[3.4,4.2,3.2],BUSG,'bn%d'%j,'b',None,0) for j in range(6)]; b=show(b,m,c2,klook())
    if e<1: b=(b.astype(np.float32)*min(1,max(0,e))+np.array((210,226,238),np.float32)*(1-min(1,max(0,e)))).astype(np.uint8)
    im=lens9(None,a,b,g); fx=Fx()
    if 8<=k<14: ploing(fx,W/2+470,H*.5,470,14,12)
    return grade(lay(im,fx),shake(f,i*28,5,4,i))
@shot6('b3',56)
def b3_9(f):
    """sleeves"""
    g=two(f); cam=Cam((0,96,230),(0,112,0),44,roll=2); im=cityfar(cam); cl=[8,16]; hx9=keys(g,[(0,30),(6,34),(8,3,'in'),(12,22,'out'),(16,3,'in'),(22,3)]); s1=keys(g,[(24,0),(30,1,'snap')]) if g>=24 else 0; s2=keys(g,[(36,0),(42,1,'snap')]) if g>=36 else 0; Rh=V(-hx9,84,40); Lh=V(hx9,84,40)
    if g>=24: Rh=V(-34,86-6*s1,34); Lh=V(-22+40*(1-(1-s1)) if g<36 else 34,86+6*s1 if g<36 else 84,40)
    if g>=36: Lh=V(34,86-6*s2,34); Rh=V(22-40*s2*0,86+6*s2,40)
    if g>=46: Rh=V(-30,58,22); Lh=V(30,58,22)
    im,o=gtown(im,cam,dict(root=(0,48,0),che=(0,4,0),hea=(0,10 if g<44 else 2,0),Rh=tuple(Rh),Lh=tuple(Lh),Rf=(.1,.9,.2) if g<24 else (.2,-.3,.8),Lf=(-.1,.9,.2) if g<24 else (-.2,-.3,.8),Rp=(1,0,0),Lp=(-1,0,0),Rk='open' if g<24 else 'fist',Lk='open' if g<24 else 'fist',face=dict(smile=1.8,lens=1))); fx=Fx()
    [ (ploing(fx,*cam.pr(V(0,126,66))[0],90+(g-t)*10,12,10)) for t in cl if t<=g<t+5]; r=random.Random(2)
    for t in cl: [steam(fx,[(W/2+math.cos(a)*(120+(g-t)*50),H*.52+math.sin(a)*(80+(g-t)*30),22*(1-(g-t)/8.))],('#fff0e0','#d8b8b0')) for a in np.linspace(0,6,9)] if t<=g<t+8 else None
    return grade(lay(im,fx),shake(f,8,10,7,1) if f<16 else shake(f,16,12,8,2) if f<30 else (0,0))
POT9=V(64,0,30)
def cook(cam,p,g,ex=None,soup=1,near=70.,**k):
    im=cityfar(cam,lst=[t for t in CITY if t[2]<-20 or not(-110<t[1]+20<170)]); return gtown9(im,cam,p,near,lambda m,o:(stadium(m,POT9,1.5,soup,f=g),ex(m,o) if ex else None),**k)
@shot6('c1',44)
def c1_9(f):
    """salt"""
    g=two(f); cam=Cam((30,120,300),(24,92,0),46,roll=-3); sk=math.sin(g*1.15)*9; h=V(30,98+abs(sk)*.5,16+sk*.3); im,o=cook(cam,dict(root=(-26,48,-50),che=(34,14,0),hea=(36,20,0),Lh=(30,98+abs(sk)*.5,20),Lf=(.2,-.5,.5),Lk='claw',Rh=(-52,56,-30),face=dict(smile=1.4)),g,lambda m,o:wtower(m,V(o['arm']['L'][2])*1.0+V(0,0,0) if 0 else HAND(o,'L')+V(6,-6,8)+rot(0,0,155)@V(0,-40,0)*1.0,rot(0,0,155),1.0,1,'wt')); fx=Fx(); r=random.Random(f//2); a=cam.pr(HAND(o,'L')+V(24,-34,8))[0]; b=cam.pr(POT9+V(0,24,0))[0]
    for i in range(90): t=r.random(); x=a[0]+(b[0]-a[0])*t+r.uniform(-60,60)*(.3+t); y=a[1]+(b[1]-a[1])*t; fx.poly(ell_(x,y,4.2,4.2,7),'#ffffff')
    return grade(lay(im,fx),shake(f%6,3,2,3,f//6))
def HAND(o,S,k=1.5,root=(-26,-50)): w=V(o['arm'][S][2]); return V(root[0],0,root[1])+(w-V(root[0],0,root[1]))*k
@shot6('c2',48)
def c2_9(f):
    """parsley from the park"""
    g=two(f); cam=Cam((-30,150,250),(0,64,4),48,roll=2); k=g%16; n=g//16; tx=-70+n*22; a=E_('io',min(1,k/5.)) if k<8 else 1-E_('io',(k-8)/6.); h=V(-30,74,20)*(1-a)+V(tx/1.5-(-26)*(1-1/1.5)*-1*0,26,44)*a
    def ex(m,o):
        [treeb(m,(-92+j*22,0,46+(j%2)*12),1.25,'t%d'%j) for j in range(5) if not(j<n+1 and j>=1 and (j<n+1) and (j<=n-0 and (j<n or k>=6)))]
        if k>=6 or 0: hh=HAND(o,'R'); treeb(m,hh+V(0,-12,6),1.25,'th')
    im,o=cook(cam,dict(root=(-26,48,-50),che=(-6,26,0),hea=(-10,26,0),Rh=tuple(h),Rf=(0,-1,.2),Rk='pinch',Lh=(14,70,10),face=dict(smile=1.4)),g,ex); return grade(im,shake(f,16*(f//16)+6,3,4,n))
@shot6('c3',44)
def c3_9(f):
    """beans"""
    g=two(f); cam=Cam((60,80,230),(30,72,10),48,roll=-2); lift=keys(g,[(0,0),(8,1.,'io'),(14,1.),(20,1.6,'io')])
    def ex(m,o):
        hh=HAND(o,'L')
        for j in range(9):
            t=(g-14-j*2)/8.
            if t<0: busb(m,hh+V(-12+(j%3)*10,2+(j//3)*4.4,4+(j%2)*5),rot(j*50,10*(j%3-1)),1.15,'b%d'%j)
            elif t<1: busb(m,hh*(1-t)+(POT9+V(0,24,0))*t+V(6*math.sin(j),46*t*(1-t),4*math.cos(j)),rot(j*50+t*300,t*200),1.15,'b%d'%j)
    im,o=cook(cam,dict(root=(-26,48,-50),che=(40,12,0),hea=(40,18,0),Lh=(24,78,8),Lf=(.6,0,.6),Lp=(0,1,0) if g<14 else (.6,.4,.2),Lk='open',Rh=(-52,56,-30),face=dict(smile=1.6)),g,ex); fx=Fx(); c=cam.pr(POT9+V(0,28,0))[0]
    for j in range(9):
        t0=14+j*2+8
        if t0<=g<t0+5: splash9(fx,c[0]+30*math.sin(j*2),c[1],(g-t0)/5.,60,seed=j)
    return grade(lay(im,fx))
def splash9(fx,x,y,t,R0,seed=1,n=9,c='#e0702c'):
    r=random.Random(seed)
    for i in range(n): a=math.pi*(.12+.76*(i+r.uniform(-.3,.3))/n); d=R0*(.6+r.random())*t*1.6; q=(x+math.cos(a)*d,y-math.sin(a)*d*1.3+R0*2*t*t); s=R0*.17*(1.15-t); fx.poly(ell_(q[0],q[1],s+3,s+3,9),INK); fx.poly(ell_(q[0],q[1],s,s,9),c)
@shot6('c4',72)
def c4_9(f):
    """stir well"""
    g=two(f); cam=Cam((0,110,290),(14,80,0),46,roll=0); st=g*.42; h=V(26+5*math.cos(st),84,18+4*math.sin(st))
    def ex(m,o): hh=HAND(o,'L'); tip=POT9+V(12*math.cos(st),16,10*math.sin(st)); crane(m,hh+nz(hh-tip)*4,nz(tip-hh),1.0,56)
    im,o=cook(cam,dict(root=(-26,48,-50),che=(30+4*math.cos(st),16,0),hea=(30,14+3*math.sin(st),4*math.sin(st*.5)),Lh=tuple(h),Lf=(.2,-.6,.6),Lk='fist',Rh=(-52,58,-20),Rk='fist',face=dict(smile=1.8)),g,ex); fx=Fx(); c=cam.pr(POT9+V(0,30,0))[0]; steam(fx,[(x,y,s*1.) for x,y,s in jet(c[0]+150,c[1]+10,.16,-1,460,g,n=6,r0=10,r1=54)])
    for i in range(3): t=((g*.05+i/3.)%1); q=(c[0]-300-t*500,c[1]-260-t*120+30*math.sin(t*9)); 
    return grade(lay(im,fx))

# ---------------------------------------------------------------- the ones who live in it
def run_(m,i,x,z,g,yaw,face=None): 
    p=place(dict(runc(g+i*5,12),hea=(0,-14,0),Rh=(-20,140,6),Lh=(20,140,6),Rk='open',Lk='open',face=face or dict(open=1.,mouth='schrei',brow=(1.4,1.4))),x,z,yaw); (kid(m,i%4,p,'r%d'%i,.95) if i%5!=4 else boy(dict(p,tin=0),m,'m',MAN))
@shot6('d1',84)
def d1_9(f):
    """starters"""
    g=f; cam=Cam((0,34,300),(0,130,-60),60,roll=3); im=bgk('d1x',pair,cam); m=Mod(); [run_(m,i,x0+(g*7.4)*(1 if x0<0 else -1)*.0+(g*6.5-240 if i%2==0 else 240-g*6.5)+x0,z,g,88 if i%2==0 else -88) for i,(x0,z) in enumerate(((-60,40),(80,10),(-150,-50),(160,-90)))]
    cy=keys(g,[(20,900),(38,232,'out'),(44,226),(48,226),(66,900,'in')]) if g>=20 else 900; pick=g>=46; cart=(0,0 if not pick else cy-226,-90); hotcart(m,cart,0,'cart',0 if not pick else 5*math.sin(g*.5)); 
    if g<46 or 1: boy(dict(place(dict(root=(0,72+(cart[1]*0),0),Rh=(-22,96,30),Lh=(22,96,30),Rk='claw',Lk='claw',Rf=(.4,.3,.8),Lf=(-.4,.3,.8),hea=(0,-26 if 16<g else 4,0),face=dict(open=1.,mouth='o' if g>16 else 'flat',brow=(1.4,1.4))),30,-150,0),tin=0),m,'m2',MAN)
    im=show(im,m,cam,LE(ground=0.,lw=4.8))
    if g>=20:                                                # two fingers, big as a bus
        m=Mod(); h=V(-30,cy+110,-80); hand(m,h,V(0,-1,.05),V(0,0,-1),-1,'pinch','gh',g_mat=SKG,skin=SKG,sc=9.5); m.cone(h+V(0,30,0),h+V(60,420,-60),34,60,SKG,'ga','a',None,0); m.cone(h+V(30,230,-30),h+V(60,460,-60),84,96,PLUM,'gs','s',None,0,cap=6,mat2=DARK); im=show(im,m,cam,LE(ground=None,lw=5.6))
    k=E_('io',(g-10)/14.)*(1 if g<60 else max(0,1-(g-60)/14.)); im=(im.astype(np.float32)*(1-.36*k)+np.array((40,26,70),np.float32)*.36*k*.6).astype(np.uint8) if k>0 else im
    return grade(im,shake(f%14,0,7,6,f//14) if f<56 else (0,0))
RT=(-40,0,40)
def roofset(cam,g=0,with_g=1,p=None):
    """on top of a roof, the giant behind"""
    im=cityfar(cam); 
    if with_g: m=Mod(); giant(m,p or dict(root=(0,48,-150),che=(24,10,0),hea=(26,14,0),Rh=(-46,70,-130),Lh=(46,76,-110),Lk='fist')); im=show(im,m,cam,L7(ground=0.,lw=4.)); im=citynear(im,cam,-100,[t for t in CITY if t[2]<40])
    return im
def deck(m,y=0): m.box((0,y-4,0),np.eye(3),(150,4,60),1,CONC,'dk','d',None,0); m.box((0,y+7,-58),np.eye(3),(150,8,3),1,CONCD,'dk','p',None,0); m.box((96,y+16,-30),np.eye(3),(16,16,14),1.4,ROOFD,'chm','c',None,0); m.box((96,y+34,-30),np.eye(3),(19,3,17),1,CONC,'chm','t',None,0)
def tbottle(m,o,R=None,k=1.,tag='bt'): R=np.eye(3) if R is None else R; o=V(o); q=lambda x,y,z:o+R@(V(x,y,z)*k); g=m.grp(); m.cone(q(0,0,0),q(0,14,0),5.4*k,5.4*k,COLA,tag,'b',g,0,cap=1*k); m.cone(q(0,13,0),q(0,22,0),5.2*k,2.2*k,COLA,tag,'b',g,2*k); m.cone(q(0,21,0),q(0,26,0),2.1*k,2.0*k,GLASB,tag,'n',None,0); m.cone(q(0,25.4,0),q(0,27.4,0),2.8*k,2.6*k,CAPR,tag,'c',None,0,cap=.3); m.cone(q(0,4,0),q(0,11,0),5.7*k,5.7*k,COLAL,tag,'l',None,0,cap=.2)
@shot6('d2',116)
def d2_9(f):
    """what did she pack?"""
    g=two(f); cam=Cam((-10,84,196),(4,86,-30),44,roll=-1); st=g*.3; im=bgk('d2x',cityfar,Cam((-10,92,250),(0,112,-60),44)); m=Mod(); c2=Cam((-10,92,250),(0,112,-60),44); giant(m,dict(root=(76,48,-190),che=(-10+4*math.cos(st),14,0),hea=(-14,14+3*math.sin(st),0),Rh=(40+5*math.cos(st),84,-160),Lh=(116,60,-180),Rk='fist',Rf=(0,-1,.2),face=dict(smile=1.6))); im=show(im,m,c2,L7(ground=None,lw=3.6)); im=citynear(im,c2,-150,[(i,x,z,s) for i,x,z,s in CITY if -150<=z<-60]); im=cv2.GaussianBlur(im,(0,0),1.6); m=Mod(); deck(m,0)
    lid=keys(g,[(30,2),(34,2),(40,96,'out')]) if g>=30 else 2; bx=keys(g,[(0,-190),(24,-14,'lin')]); up_=keys(g,[(50,0),(58,1.,'io')]) if g>=50 else 0; bang=g>=84; ps=lambda:0
    if g<24: boy(place(dict(runc(g*2,12),tin=1,face=dict(open=1.,mouth='schrei',brow=(-.4,1.))),bx,-4,80),m)
    else:
        tp=V(0,66,34); lk=keys(g,[(24,(20,-10,0)),(28,(30,-14,0)),(34,(0,20,0),'io'),(48,(0,20,0)),(58,(-14,4,0),'io'),(66,(-14,4,0)),(74,(34,-10,0),'io'),(80,(34,-10,0)),(86,(-10,0,0),'snap')]); ph=V(-20,84,32)*(1-up_)+V(-26,104,30)*up_; 
        if bang: ph=V(-29,110,28)
        boy(place(dict(root=(0,72,0),tin=0,che=(0,4,0),hea=lk,Rh=tuple(ph) if g>=44 else (-16,72,34),Lh=(16,68,34),Rk='claw',Lk='claw',Rf=(.7,.4,.3),Lf=(-.6,.1,.7),face=keys(g,[(24,dict(open=1.,mouth='grit',brow=(-1.2,.8))),(40,dict(open=1.,mouth='flat',brow=(.8,1.),look=(0,-1.)),'snap'),(58,dict(open=.9,mouth='welle',brow=(1.,.2),look=(-1.,.2)),'io'),(76,dict(open=1.,mouth='flat',brow=(.6,1.),look=(1.,.4)),'io'),(86,dict(open=1.,wide=.6,mouth='grins',brow=(.2,1.2),look=(-.8,.2)),'snap'),(98,dict(open=.6,mouth='grins',brow=(-1.4,.6)),'snap')])),-14,-4,0),m); lunchtin(m,(-10,60,34),rot(0),lid,(0,0,0,0),.92)
        if g>=44: tbottle(m,V(-14,0,-4)+ph+V(6,-10,4),rot(0,0,8*math.sin(g*.5)*up_ if g<76 else 0),1.05)
    im=show(im,m,cam,L7(ground=0.,lw=5.2)); fx=Fx()
    if 40<=g<56: c=cam.pr(V(-10,72,34))[0]; im=glow(im,c[0],c[1],420,'#ffe08a',.4*(1 if g<50 else (56-g)/6.)); rays(fx,c[0],c[1],g,12,120,900,'#fff2b8',(3,10),a=110)
    if 86<=g<94: c=cam.pr(V(-14,136,0))[0]; ploing(fx,c[0],c[1]-40,60+(g-86)*8,9,9,'#ffe07a')
    return grade(lay(im,fx),shake(f%22,0,4,5,f//22) if f<88 else (0,0))
def bottleh(k): return dict(root=(0,76,0))
@shot6('d3',52)
def d3_9(f):
    """down in one"""
    g=two(f); c=('#fff0d0','#d88a3c','#5a2430')
    if g<20:
        cam=Cam((8,108,120),(0,110,-10),38,roll=-2); im=hot(g,c,spin=1.6); m=Mod(); t=E_('io',g/6.); fill=min(1,g/16.); boy(dict(root=(0,74,0),tin=0,che=(0,-10*t,0),hea=(0,-34*t,0),Rh=(-8,124+4*math.sin(g*1.4),24),Rf=(.6,.6,.2),Rk='claw',Lh=(30,86,10),Lk='fist',Lf=(-.4,-.4,.6),face=dict(eyes='zu',mouth='voll')),m); tbottle(m,V(-2,130+3*math.sin(g*1.4),32),rot(0,-138,0),1.3); im=show(im,m,cam,L7(ground=None,lw=5.4)); fx=Fx(); r=random.Random(4)
        for i in range(16): t=((g*.07+r.random())%1); x=W/2+r.uniform(-700,700); q=r.uniform(8,22); fx.poly(ell_(x,H*(1-t),q+3,q+3),INK); fx.poly(ell_(x,H*(1-t),q,q),'#fff0c8'); fx.poly(ell_(x-q*.3,H*(1-t)-q*.3,q*.3,q*.2),'#ffffff')
        return grade(lay(im,fx))
    k=g-20; im=hot(g,c,spin=2.6); cam=Cam((0,50,250),(0,72,0),44,roll=-3); m=Mod(); y,sq=[(60,.5),(112,1.5),(62,.66),(88,1.2),(72,1.)][min(4,max(0,(k-8)//4))]
    if k<8: boy(dict(CROUCH,tin=0),m)
    else: sodaboy(dict(root=(0,y,0),sq=sq,k=1.1,Rh=(-64,130,0) if sq>1.1 else (-58,66,10),Lh=(64,130,0) if sq>1.1 else (58,66,10),Ra=(-16,9,0),La=(16,9,0)),m)
    cel,T,O=draw(m,cam,look(ground=None),lines=False); fx=Fx(); rays(fx,W/2,H*.52,g,34,380,1700,'#fffbe0',(4,18),a=180); star(fx,W/2,H*.52,640,seed=g,n=15,cols=((c[1],1.),(c[0],.7),('#ffffff',.4))) if 8<=k<12 else None; im=over(lay(im,fx),sil(cel,'#fffdf4',(c[1],6))); im=cv2.addWeighted(im,1-(f-48)/4.*.9,np.full_like(im,255),(f-48)/4.*.9,0) if f>=49 else im; return grade(im,((k//2%2*2-1)*6,(k//4%2*2-1)*4))
@shot6('d4',92)
def d4_9(f):
    """shake well before use"""
    g=f; g2=two(f); cam=Cam((0,70,220),(10,82,-30),46,roll=0); im=bgk('d4x',cityfar,Cam((-10,92,250),(0,112,-60),44)); st=g2*.3; m=Mod(); c2=Cam((-10,92,250),(0,112,-60),44); lift=E_('io',(g2-40)/20.); giant(m,dict(root=(76,48,-190),che=(-10,10,0),hea=(-14,10-8*lift,0),Rh=tuple(V(40+5*math.cos(st)*(1-lift),84,-160)*(1-lift)+V(50,86,-150)*lift),Lh=(116,60,-180),Rk='fist',Rf=(0,-1+1.4*lift,.4),face=dict(smile=1.6))); im=show(im,m,c2,L7(ground=None,lw=3.6)); im=citynear(im,c2,-150,[(i,x,z,s) for i,x,z,s in CITY if -150<=z<-60]); im=cv2.GaussianBlur(im,(0,0),1.6); m=Mod(); deck(m,0); fly=g>=66; w=math.sin(f*2.5) if 14<=g<54 else 0; X=-30; aim=keys(g,[(54,0),(62,-28,'io'),(66,-28)]) if g>=54 else 0
    if not fly:
        y=60+abs(w)*14; pr=keys(g,[(14,0),(54,1)]) if g>=14 else 0; sodaboy(tr(dict(root=(0,y,0),R=(0,-6*(g>=54),aim if g>=54 else w*7),sq=(1+.10*w) if g<54 else 1-.10*E_('io',(g-56)/8.),Rh=(-40,72+18*w,16) if 14<=g<54 else (-44,60,12),Lh=(40,72-18*w,16) if 14<=g<54 else (44,60,12),Rk='fist',Lk='fist',Ra=(-12,9,0),La=(12,9,0),face=dict(open=.8,mouth='grins',brow=(-1.2,.6)) if g<14 else dict(eyes='zu',mouth='voll') if g<54 else dict(open=1.,wide=1.,pin=1,mouth='voll',brow=(-1.6,1.))),X,-6,keys(g,[(0,-20),(10,10,'io'),(54,10),(62,40,'io')])),m)
    else:
        t=(g-66)/26.; P0=V(X+10+150*t,70+230*t-60*t*t,-10-230*t); sodaboy(tr(dict(root=(0,0,0),R=(0,-40-20*t,-38),limb=0,k=1.05,sq=1.14,cap=1,face=dict(open=1.,mouth='schrei',brow=(1.2,1.4))),P0[0],P0[2],30) | dict(root=tuple(P0)),m)
    im=show(im,m,cam,L7(ground=0. if not fly else None,lw=5.2)); fx=Fx()
    if 20<=g<66: r=random.Random(g2); c=cam.pr(V(X,120,-6))[0]; n=int((g-18)/5); [ (fx.poly(ell_(x,y,q+3,q+3),INK),fx.poly(ell_(x,y,q,q),'#fff0c8')) for _ in range(n) for x,y,q in [(c[0]+r.uniform(-90,90),c[1]+r.uniform(-90,10),r.uniform(5,14))]]
    if fly:
        L_=[]
        for i in range(26):
            u=t*(i/26.); Q=V(X+10+150*u,70+230*u-60*u*u,-10-230*u)+V(0,-34*(1-u*.4),6); q=cam.pr(Q)[0]; age=(t-u)*26; L_.append((q[0]+6*math.sin(i*2.),q[1]+age*1.6+5*math.cos(i*1.7),(cam.F/max(60,(Q-cam.p)@cam.f))*(7+age*.55)*max(0,1-age/30.)))
        steam(fx,L_,('#fff6e0','#e0b88c'))
        if g<72: c=cam.pr(V(X,20,-6))[0]; steam(fx,[(c[0]+math.cos(a)*(60+(g-66)*36),c[1]+math.sin(a)*14,40-(g-66)*4) for a in np.linspace(0,6,11)],('#fff6e0','#e0b88c'))
    return grade(lay(im,fx),shake(f,66,14,10,2) if f>=66 else ((w*3,w*4) if w else (0,0)))
def bigface9(k,dx=0,dy=0,z=0): return Cam((-40+dx,176+dy,150+z),(-34,172+dy,0),40)
@shot6('e1',148)
def e1_9(f):
    """a sip"""
    g=two(f); cam=Cam((-10,146,128),(-24,143,-50),44,roll=0); im=bgk('e1x',cityfar,Cam((-10,120,190),(-26,150,-150),44)); hcx=-26; up_=keys(g,[(0,0),(26,1.,'io'),(46,1.),(54,0.,'io')]); hic=[84,98]; hp=sum(max(0,1-abs(g-t-1)/3.) for t in hic); sh_=.955**sum(1 for t in hic if g>=t); puff=E_('io',(g-108)/28.) if g>=108 else 0; tr_=math.sin(f*2.4)*puff*2.2
    fc=keys(g,[(0,dict(smile=1.4,lens=1)),(40,dict(smile=.2,lens=1)),(56,dict(smile=1.6,lens=1)),(72,dict(smile=1.6,lens=1)),(76,dict(smile=0,lens=1,brow=1.4,over=1),'snap'),(108,dict(smile=-.6,lens=1,brow=2.2,over=1),'io')]); H1=V(-26+22,117,-8)*0+V(-6,113,-14); h=V(12,68,-26)*(1-up_)+V(-2,85,-37)*up_
    m=Mod(); p=dict(root=(-26,48+hp*3,-50),che=(0,4-6*hp,0),hea=keys(g,[(0,(6,10,0)),(26,(4,2,0),'io'),(40,(4,-10,0),'io'),(52,(0,2,0),'io'),(74,(0,2,0)),(80,(0,4,0)),(108,(0,2,0)),(130,(0,-10,0),'io')]),Lh=tuple(h) if g<56 else keys(g,[(56,(12,66,-22)),(76,(12,66,-22)),(82,(-19,84,-31),'snap'),(108,(-19,84,-31)),(114,(8,64,-20),'io')]),Lf=(-.5,.5,.3) if g<78 else (-.8,.5,0),Lp=(0,-1,0) if g<78 else (0,0,-1),Lk='fist' if g<78 else 'open',Rh=(-52,60,-34) if g<108 else (-44,72,-12),Rk='relax' if g<108 else 'open',slide=1. if g>=76 else 0,face=fc); q=dict(p); o=None; i0=m.snap(); o=giant(m,q,1.5*sh_,1)
    if puff>0:                                               # something is on its way
        hc=o['head']; HD=V(-26,0,-50)+(V(hc)-V(-26,0,-50))*1.5*sh_; [m.ell(HD+V(s*(9+7*puff)*1.5,-8,9+3*puff),np.eye(3),(10+15*puff,9+13*puff,8+11*puff),SKG,'ghead','ck%d'%s,None,0) for s in(-1,1)]
    if g<56: hh=V(-26,0,-50)+(h-V(-26,0,-50))*1.5; d=nz(V(-.86,.08,.36)); E,F=crane(m,hh+d*8,d,.62,40); m.ell(E+V(0,3.,0),np.eye(3),(6.4,2.6,6.4),STEW,'stw','s',None,0) if g<38 else None
    if 6<=g<36: m2=m; q0=E+V(0,7+1.4*math.sin(g*.6),0); i1=m.snap(); sodaboy(dict(root=(0,60,0),limb=0,R=(10,-6,8*math.sin(g*.5)),face=dict(open=1.,mouth='o' if g<22 else 'schrei',brow=(1.4,1.2))),m); rescale(m,i1,.15,(0,0,0)); T_=q0-V(0,9,0); shift(m,i1,T_)
    im=show(im,m,cam,L7(ground=None,lw=5.6)); fx=Fx(); hc=V(-26,0,-50)+(V(o['head'])-V(-26,0,-50))*1.5*sh_
    if g<8: t=g/8.; q=cam.pr(E+V(0,10,0))[0]; steam(fx,[(q[0]-700*(1-u)*1.,q[1]-420*(1-u)**1.4+300*(1-u)*0,16+20*(1-u)) for u in np.linspace(max(0,t-.5),t,9)],('#fff6e0','#e0b88c'))
    if 8<=g<13: q=cam.pr(E+V(0,6,0))[0]; splash9(fx,q[0],q[1],(g-8)/5.,130,3,11)
    for t in hic:
        if t<=g<t+10: q=cam.pr(hc+V(10,-12,18))[0]; k=(g-t)/10.; bx,by,bq=q[0]+60+200*k,q[1]-190*k,16+26*k; fx.poly(ell_(bx,by,bq+3,bq+3),INK); fx.poly(ell_(bx,by,bq,bq),'#fff0c8'); fx.poly(ell_(bx-bq*.3,by-bq*.3,bq*.3,bq*.2),'#ffffff')
    return grade(lay(im,fx),shake(f,84,9,8,1) if 84<=f<96 else shake(f,98,10,8,2) if 98<=f<108 else (int(tr_*3),int(tr_*2)))
def shift(m,i0,T_):
    """move everything added since i0"""
    n0=i0[0] if isinstance(i0,(tuple,list)) else i0; T_=V(T_)
    for c in m.P[n0:]:
        for at in('a','bc'): v=getattr(c,at); v[0]+=float(T_[0]); v[1]+=float(T_[1]); v[2]+=float(T_[2])
    d0=i0[1] if isinstance(i0,(tuple,list)) and len(i0)>1 else 0; k0=i0[2] if isinstance(i0,(tuple,list)) and len(i0)>2 else 0
    for d in m.decals[d0:]: d['o']=V(d['o'])+T_
    m.marks[k0:]=[(p+T_,w) for p,w in m.marks[k0:]]
@shot6('e2',76)
def e2_9(f):
    """excuse her"""
    g=f; g2=two(f); cam=Cam((-40,40,330),(0,96,0),48,roll=-2+2.*math.sin(f*1.9)*max(0,1-f/70.)); lean=14*max(0,1-g/76.)*(.6+.4*math.sin(g*.9)); im=cityfar(cam); k=min(1,g/8.); 
    im,o=gtown(im,cam,dict(root=(0,48,-10),che=(0,14*k-4,0),hea=(0,-8+10*k,3*math.sin(f*2.2)),Rh=(-50,64,-14),Lh=(50,64,-14),Rk='open',Lk='open',Rf=(-.4,0,.8),Lf=(.4,0,.8),slide=1.,face=dict(over=1,brow=2.4,smile=0,lens=1,burp=1)),L7(ground=0.,lw=5.)); fx=Fx(); hc=V(0,0,-10)+(V(o['head'])-V(0,0,-10))*1.5; q=cam.pr(hc+V(0,-11,20))[0]; mo=(1+.12*math.sin(f*2.6)); fx.poly(ell_(q[0],q[1],46*mo,58*mo),INK); fx.poly(ell_(q[0],q[1],40*mo,52*mo),'#5a1626'); fx.poly(ell_(q[0],q[1]+26*mo,24*mo,18*mo),'#d9686a')
    im=lay(im,fx); d=np.zeros((H,W),np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); rr=np.hypot(xx-q[0],(yy-q[1])*1.1); dx=np.zeros_like(rr); 
    for t0 in range(0,60,10):
        t=(g-t0)/22.
        if 0<=t<1: R0=80+1500*t; w=70+80*t; a=np.exp(-((rr-R0)/w)**2)*34*(1-t); dx+=a
    ux=(xx-q[0])/(rr+1); uy=(yy-q[1])/(rr+1); im=cv2.remap(im,(xx-ux*dx).astype(np.float32),(yy-uy*dx).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101); fx=Fx()
    for t0 in range(0,60,10):
        t=(g-t0)/22.
        if 0<=t<1: R0=80+1500*t; A_=np.linspace(0,6.283,90); fx.ink(np.stack([q[0]+np.cos(A_)*R0*(1+.012*np.sin(A_*9+t0)),q[1]+np.sin(A_)*R0*.9*(1+.012*np.sin(A_*7+t0))],1),(1-t)*15+1,'#fff2d8',int(210*(1-t)))
    r=random.Random(3)
    for i in range(34): t=((g*.03+r.random())%1); a=r.uniform(0,6.28); R0=90+1300*t; s=r.uniform(6,18)*(1-t*.3); x,y=q[0]+math.cos(a)*R0,q[1]+math.sin(a)*R0*.8; fx.poly(ell_(x,y,s+3,s+3,11),INK); fx.poly(ell_(x,y,s,s,11),'#fff0c8')
    sk=max(0,1-g/70.); return grade(lay(im,fx),((g%2*2-1)*16*sk,((g//2)%2*2-1)*12*sk))
@shot6('e3',84)
def e3_9(f):
    """and down"""
    g=f; cam=Cam((-20,60,330),(0,120,0),50,roll=0); im=bgk('e3x',lambda c:citynear(cityfar(c),c),cam); t=g/84.; a=t*15.5; R0=170*(1-t*.55); P0=V(math.cos(a)*R0-20*(1-t),70+150*(1-t)+44*math.sin(a*1.7),-40+math.sin(a)*90); s=1.5*(1-t)**1.3*.62+.10; m=Mod(); i0=m.snap(); gran(dict(root=(0,48,0),che=(0,6,0),hea=(0,-6,0),Rh=(-46,96+10*math.sin(g*1.3),0),Lh=(46,96-10*math.sin(g*1.3),0),Rk='open',Lk='open',slide=1.,face=dict(over=1,brow=2.2,smile=-.6)),m); rescale(m,i0,s,(0,0,0)); turn9(m,i0,rot(0,0,math.degrees(a)*1.1),V(0,60*s,0)); shift(m,i0,P0-V(0,60*s,0)); 
    rf=V(20,150-140*min(1,t*2.2)**1.6,20); roofhat(m,rf,rot(0,g*6,g*4),1.1) if t<.45 else None; im=show(im,m,cam,L7(ground=None,lw=4.8)); fx=Fx(); L_=[]
    for i in range(30):
        u=t-i*.011
        if u<0: break
        a2=u*15.5; R2=170*(1-u*.55); Q=V(math.cos(a2)*R2-20*(1-u),70+150*(1-u)+44*math.sin(a2*1.7),-40+math.sin(a2)*90); q=cam.pr(Q)[0]; L_.append((q[0],q[1],(6+i*1.0)*(1-i/31.)*cam.F/max(60,(Q-cam.p)@cam.f)*.42))
    fb=Fx(); steam(fb,L_[3:],('#fff6e0','#e0b88c')); base=bgk('e3x',lambda c:citynear(cityfar(c),c),cam); return grade(over_under(lay(base,fb),im,base))
def over_under(a,b,base): d=(np.abs(b.astype(np.int16)-base.astype(np.int16)).max(-1)>6)[...,None]; return np.where(d,b,a).astype(np.uint8)
def turn9(m,i0,R,o):
    """turn everything added since i0 about o"""
    n0=i0[0] if isinstance(i0,(tuple,list)) else i0; o=V(o)
    for c in m.P[n0:]:
        for at in('a','bc'): v=getattr(c,at); w=R@(np.array(v[:],float)-o)+o; v[0],v[1],v[2]=map(float,w)
        M_=np.array(c.R[:],float).reshape(3,3); M_=(R@M_.T).T; 
        for i in range(9): c.R[i]=float(M_.flat[i])
    d0=i0[1] if isinstance(i0,(tuple,list)) and len(i0)>1 else 0; k0=i0[2] if isinstance(i0,(tuple,list)) and len(i0)>2 else 0
    for d in m.decals[d0:]: d['o']=R@(V(d['o'])-o)+o; d['R']=R@d['R']
    m.marks[k0:]=[((R@(np.asarray(p,float)-o).T).T+o,w) for p,w in m.marks[k0:]]
@shot6('f1',120)
def f1_9(f):
    """home again"""
    g=two(f); cam=Cam((-6,132,204),(8,120,6),40,roll=-1); im=bgk('k1',kitchen,Cam((-6,132,204),(8,116,6),40,roll=-1)); m=Mod(); counter(m,34,0,150,86); T=gpot(m,30,34); y=keys(g,[(6,240),(14,0,'in'),(17,12,'out'),(20,0,'in')]) if g>=6 else 240; b=g>=34; by=keys(g,[(28,220),(35,0,'in'),(39,16,'out'),(43,0,'in')]) if g>=28 else 220; hic=[60]; hp=max(0,1-abs(g-61)/3.); sq=keys(g,[(14,.8),(18,1.06,'out'),(22,1.,'io')]) if g>=14 else 1.
    if g>=6: gran(GR(root=(-46,96+y+hp*3,-14),che=(6,6-5*hp,0),hea=keys(g,[(0,(0,-10,0)),(20,(0,4,-10)),(40,(0,4,-10)),(46,(34,2,0),'io'),(84,(34,2,0)),(92,(10,-2,0),'io')]) ,Rh=(-74,104+y,20) if not 60<=g<76 else (-40,132,10),Lh=(-14,104+y,30),Rk='open',Lk='open',slide=1. if g<76 else 0.,face=dict(over=1 if g<76 else 0,lens=1,smile=keys(g,[(0,-.4),(76,-.4),(82,1.4,'io')]),brow=keys(g,[(0,1.6),(76,1.6),(82,0,'io')]))),m)
    if g>=28: boy(dict(place(dict(root=(0,70,0),che=(0,4,0),hea=keys(g,[(28,(0,-10,0)),(44,(0,4,0)),(50,(-34,0,0),'io'),(84,(-34,0,0)),(92,(0,-14,0),'io'),(120,(0,-16,0))]),Rh=(-24,96,24),Lh=(24,96,24),Rf=(.2,-.6,.8),Lf=(-.2,-.6,.8),Rk='claw',Lk='claw',face=keys(g,[(28,dict(eyes='zu',mouth='schrei')),(40,dict(open=.5,mouth='welle',brow=(1.,.2))),(52,dict(open=.9,mouth='flat',brow=(.8,1.),look=(-1.,0)),'io'),(66,dict(open=.8,mouth='grins',brow=(.4,.8),look=(-1.,0)),'snap'),(92,dict(open=1.,mouth='o',brow=(1.2,1.2),look=(0,1.)),'snap'),(104,dict(eyes='zu',mouth='welle'),'snap')]))|{},30,4,0),tin=0,root=(30,74+by,8)),m) if 0 else boy(place(dict(root=(0,76+by,0),che=(0,4,0),hea=keys(g,[(28,(0,-10,0)),(44,(0,4,0)),(50,(-34,0,0),'io'),(84,(-34,0,0)),(92,(0,-14,0),'io'),(120,(0,-16,0))]),Rh=(-25,113+by,26),Lh=(25,113+by,26),Rf=(.2,-.6,.8),Lf=(-.2,-.6,.8),Rk='claw',Lk='claw',tin=0,Ra=(-8,60+by,0),La=(8,60+by,0),face=keys(g,[(28,dict(eyes='zu',mouth='schrei')),(40,dict(open=.5,mouth='welle',brow=(1.,.2))),(52,dict(open=.9,mouth='flat',brow=(.8,1.),look=(-1.,0)),'io'),(66,dict(open=.8,mouth='grins',brow=(.4,.8),look=(-1.,0)),'snap'),(92,dict(open=1.,mouth='o',brow=(1.2,1.2),look=(0,1.)),'snap'),(104,dict(eyes='zu',mouth='welle'),'snap')])),30,12,0),m)
    im=show(im,m,cam,klook(g0=6)); fx=Fx(); c=cam.pr(T)[0]
    if 35<=g<43: splash9(fx,c[0],c[1],(g-35)/8.,190,5,17,'#d8402c')
    if 60<=g<72: k=(g-60)/12.; q=cam.pr(V(-40,122,6))[0]; bq=12+18*k; fx.poly(ell_(q[0]+40+90*k,q[1]-150*k,bq+3,bq+3),INK); fx.poly(ell_(q[0]+40+90*k,q[1]-150*k,bq,bq),'#fff0c8')
    if g>=98:
        t=(g-98)/22.; r=random.Random(4); [fx.poly([(x+dx,y_+dy) for dx,dy in((-9,0),(0,-6),(9,0),(0,6))],('#d8b89a','#b8866a')[i%2]) for i in range(40) for x,y_ in [(r.uniform(300,1700),-60+r.uniform(0,300)+t*r.uniform(500,1100))]]
        sh2=1-.55*math.exp(-t*6.); im=(im*sh2).astype(np.uint8)
    return grade(lay(im,fx),shake(f,14,12,10,1) if f<28 else shake(f,35,10,8,2) if f<60 else shake(f,98,18,16,3),vig=.24)
@shot6('f2',128)
def f2_9(f):
    """needs salt"""
    g=two(f); cam=Cam((0,136,214),(0,116,-10),42,roll=0); im=bgk('f2x',pair,Cam((0,132,250),(0,160,-200),46),1.4); m=Mod(); rimm(m); E1=[(-104,-46,26,0),(-62,-70,16,1),(62,-70,-16,2),(104,-46,-26,3)]
    for x,z,yw,i in E1: t=math.sin((g+i*9)*.34); p=dict(SITT,root=(0,72,0),Ra=(-9,20,10),La=(9,20,10),che=(0,12,0),hea=(8*math.sin(g*.13+i),6-8*max(0,t),0),Rh=(-12,96+14*max(0,t),32-8*max(0,t)),Lh=(20,88,28),Rk='fist',Rf=(.3,.2,.6),Lk='relax',face=dict(eyes='froh',mouth='grins' if t<.6 else 'voll')); P1=place(p,x,z,yw); kid(m,i,P1,'e%d'%i,.95); w=V(x,0,z)+(V(P1['Rh'])-V(x,0,z))*.95; swood(m,w,rot(yw)@nz(V(.55,.10,.35)),.72)
    up_=keys(g,[(18,0),(34,1.,'io'),(48,1.)]) if g>=18 else 0; sw=keys(g,[(44,0),(48,1,'snap')]) if g>=44 else 0; h=V(-2,108,8)*(1-up_)+V(-4,128,-2)*up_
    if g>=48: h=V(0,104,12)
    lk=keys(g,[(0,(6,10,0)),(18,(6,10,0)),(34,(2,2,0),'io'),(48,(2,2,0)),(54,(34,4,0),'io'),(128,(34,4,0))]); i0=m.snap(); gran(dict(root=(-28,76,-34),che=(8,4,0),hea=lk,Lh=tuple(h),Lf=(-.3,.3,.7),Lk='fist' if g<48 else 'relax',Rh=(-54,96,-6),slide=1. if g>=54 else 0,face=dict(over=1 if g>=54 else 0,smile=keys(g,[(0,1.2),(48,1.2),(54,-.4,'io')]),brow=-.8 if g>=54 else .4)),m); 
    bt=keys(g,[(64,0),(72,1.,'io')]) if g>=64 else 0; bh=V(18,104,8) if g<40 else keys(g,[(40,(18,104,8)),(46,(2,130,4),'snap'),(52,(20,108,8),'io')]) if g<64 else V(20,108,8)*(1-bt)+V(28,117,0)*bt; wide=g>=82; boy(place(dict(root=(0,84,0),Ra=(-9,30,0),La=(9,30,0),tin=0,che=(-6,4,0),hea=keys(g,[(0,(-10,4,0)),(30,(-20,0,0),'io'),(40,(-30,-4,0)),(54,(-34,0,0)),(64,(0,4,0),'io'),(74,(0,2,0))]),Rh=tuple(V(bh)-V(40,0,-34)+0*V(0,0,0)),Lh=(24,90,20),Rk='fist' if g>=44 else 'claw',Rf=(-.6,.3,.5),face=keys(g,[(0,dict(open=.8,mouth='grins',brow=(0,.8),look=(-.6,0))),(24,dict(open=1.,mouth='o',brow=(1.2,1.2),look=(-1.,0)),'io'),(44,dict(open=.8,mouth='grit',brow=(1.2,.4),look=(-1.,0)),'snap'),(56,dict(open=.8,mouth='grins',brow=(1.2,.4),look=(-1.,0),schweiss=1),'snap'),(66,dict(open=.8,mouth='schrei',brow=(.4,.8)),'io'),(73,dict(eyes='froh',mouth='voll'),'snap'),(82,dict(open=1.,wide=1.2,pin=1,mouth='voll',brow=(1.8,1.8)),'snap')])),40,-34,0),m)
    if g<44: spoonk(m,h,nz(V(-.2,-.1+.3*up_,.9)*(1-up_)+V(-.72,.10,-.35)*up_),1,1.05)
    elif g<84: spoonk(m,V(bh),nz(V(-.55,.5,.3)) if g<64 else nz(V(.55,.32,-.35)*bt+V(-.55,.5,.3)*(1-bt)),1 if g<73 else 0,1.05)
    im=show(im,m,cam,L7(ground=None,lw=5.)); fx=Fx(); c=cam.pr(V(0,84,40))[0]; steam(fx,[(x,y,s) for x0 in(-420,430) for x,y,s in jet(c[0]+x0,c[1]-40,.04,-1,300,g+x0,n=5,r0=10,r1=36)]) 
    if g>=98: im=lay(im,fx); fx=Fx(); k=E_('io',(g-98)/24.); im=(im*(1-.35*k)).astype(np.uint8)
    return grade(lay(im,fx),shake(f,45,4,5,1) if f<60 else ((((g//2)%2*2-1)*(g-96)*.16,((g//4)%2*2-1)*(g-96)*.1) if g>=98 else (0,0)))
def rimm(m):
    """the stadium, from the best seats"""
    for i in range(24): a0=math.pi+math.pi*i/23.; p=V(math.cos(a0)*190,78,20+math.sin(a0)*96); a1=math.pi+math.pi*(i+1)/23.; q=V(math.cos(a1)*190,78,20+math.sin(a1)*96); m.cone(p,q,9,9,CONC,'rim','r',None,0) if i<23 else None
    m.cone((0,40,40),(0,74,40),190,196,STEW,'stw','s',None,0,1,.62,(0,0,1),cap=1.); [m.ell((x,75,z),np.eye(3),(r_,r_*.55,r_),mt,'x%d'%i,'x',None,0) for i,(x,z,r_,mt) in enumerate(((-90,70,16,MEA),(60,84,13,HERB),(-20,96,12,SPNG),(120,60,13,BERR),(20,50,10,MEA)))]
@shot6('f3',64)
def f3_9(f):
    """oh dear"""
    g=two(f); cam=Cam((-20,26,330),(0,118,0),46,roll=-3); im=cityfar(cam); y=keys(g,[(8,-150),(22,16,'out'),(28,-4,'io'),(34,0,'io')]) if g>=8 else -150; m=Mod()
    if g>=8:
        i0=m.snap(); boy(dict(root=(0,76+y/1.55,0),tin=0,che=(0,2,0),hea=(0,6 if g>=36 else -4,0),Rh=(-34,96+y/1.55,20),Lh=(34,96+y/1.55,20),Rk='open',Lk='open',Rf=(0,.3,1),Lf=(0,.3,1),Ra=(-10,9+y/1.55,0),La=(10,9+y/1.55,0),face=dict(open=1.,wide=1.2,pin=1,mouth='voll',brow=(1.8,1.8)) if g<36 else dict(open=1.,mouth='welle',brow=(1.6,1.),look=(0,-1.))),m); rescale(m,i0,1.55,(0,0,0)); im=show(im,m,cam,L7(ground=0.,lw=5.2))
    im=citynear(im,cam); fx=Fx(); cloudlet(fx,360+g*2,300,1.,g); cloudlet(fx,1500+g*1.4,420,1.2,g); im=lay(im,fx); sh_=((g//2)%2*2-1)*5 if g<10 else 0; fin=grade(im,(sh_,sh_*.6) if g<10 else shake(f,22,14,14,1))
    if f>=50:
        q=(W*.5,H*.36); R0=max(0,1250*(1-E_('in',(f-50)/11.))); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); M_=np.clip(R0-np.hypot(xx-q[0],yy-q[1])+1,0,1)[...,None]; fin=(fin*M_).astype(np.uint8)
    return fin
ORDER6='a1 a2 a3 a4 a5 b1 b2 b3 c1 c2 c3 c4 d1 d2 d3 d4 e1 e2 e3 f1 f2 f3'.split()
if __name__=='__main__':
    t=0
    for n in ORDER6: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
