"""Soup"""
from ep5 import *
from cast4 import *
from sets3 import *
MINT=tint(PAL,(1.0,1.0,.96),(.70,.80,1.0)); STEEL=tint(PAL,(.92,.98,1.04),(.62,.72,1.02)); NIGHT=tint(PAL,(.86,.84,1.0),(.60,.58,.92)); PINKB=tint(PAL,(1.,1.,1.02),(.80,.86,1.0))
DUSK.update(tint(PAL)); KP.update(tint(PAL,(1.04,.96,.86),(.92,.74,.86)))
E3={}
def shot3(name,n):
    def d(fn): E3[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
_bg={}
def bgk(k,fn,cam,blur=0):
    if k not in _bg: im=fn(cam); _bg[k]=cv2.GaussianBlur(im,(0,0),blur) if blur else im
    return _bg[k]
BRIM=((-.2,.45,-.85),.62,'#ffe8b0',.75)
LB=lambda **k:look(**{**dict(g0=7,lw=4.6,rim=BRIM,pal=MINT),**k})
LV=lambda **k:look(**{**dict(g0=7,lw=4.8,rim=((.2,.6,-.8),.66,'#d6f0ff',.8),pal=STEEL,l=(-.3,.9,.4)),**k})
def bankd(cam):
    """the hall with the round door shut"""
    m=Mod(); vdoor(m,4,spin=.4); return show(bank(cam),m,cam,LB(lw=3.4,ground=None))
def splash(fx,x,y,t,R0,n=16,seed=1,c='#e8602c',up=1.,flat=.45):
    """a crown of soup: t from 0 to 1"""
    if not 0<=t<1: return
    r=random.Random(seed)
    for lay_c,o in((INK,3.4),(c,0)):
        r=random.Random(seed)
        for i in range(n):
            a=i/n*6.283+r.uniform(-.1,.1); v=r.uniform(.6,1.1); d=R0*(.35+.8*t**.6)*v; h=R0*up*(3.4*t-3.2*t*t)*v; X=x+math.cos(a)*d; Y=y+math.sin(a)*d*flat-h; s=R0*.10*r.uniform(.6,1.4)*(1-t*.55); ang=math.atan2(-(3.4-6.4*t)*up+math.sin(a)*flat,math.cos(a)); L_=1.9
            fx.blob([(X+math.cos(q)*(s*L_+o)*math.cos(ang)-math.sin(q)*(s+o)*math.sin(ang),Y+math.cos(q)*(s*L_+o)*math.sin(ang)+math.sin(q)*(s+o)*math.cos(ang)) for q in np.linspace(0,5.3,8)],lay_c)
def ploing(fx,x,y,r,n=9,w=7,c='#fff6de',f=0): [fx.line([(x+math.cos(a)*r,y+math.sin(a)*r),(x+math.cos(a)*r*1.5,y+math.sin(a)*r*1.5)],w,c) if hasattr(fx,'line') else fx.ink(np.array([[x+math.cos(a)*r*(1+.5*t),y+math.sin(a)*r*(1+.5*t)] for t in np.linspace(0,1,8)]),np.sin(np.linspace(0,math.pi,8))*w+.3,c,255) for a in [i/n*6.283+f*.2 for i in range(n)]]
# ================================================================= her kitchen
@shot3('a1',72)
def a1(f):
    """what the soup sees"""
    g=two(f); cam=Cam((0,96,64),(0,176,-6),62,roll=3*math.sin(f*.03)); im=kitchen(cam); m=Mod(); d=keys(g,[(0,40),(12,12,'out'),(24,12),(30,4,'io')]); ho=keys(g,[(20,V(34,190,6)),(34,V(12,150,26),'io'),(42,V(12,152,26)),(52,V(0,112,52),'in')])
    p=GR(root=(-4,118+d*.2,-26),che=(0,34,0),hea=(keys(g,[(0,-14),(10,-14),(16,10,'snap'),(28,0,'io')]),30,0),Rh=tuple(ho+V(-2,26,-14)),Rf=(.1,-.7,.6),Rk='fist',Lh=(34,146,10),Lf=(0,-.3,1),Lk='claw',face=dict(smile=keys(g,[(0,.4),(30,.4),(36,1.2,'io')]),lens=1)); gran(p,m); ladle(m,ho,(.0,.86,-.5),1.5,full=0); im=show(im,m,cam,klook(lw=5.2,ground=None)); fx=Fx(); a=np.linspace(0,6.283,60); E_o=lambda k:np.stack([W/2+np.cos(a)*(980*k)+0,H*.47+np.sin(a)*(610*k)],1)
    msk=np.full((H,W),255,np.uint8); cv2.fillPoly(msk,[E_o(1.).astype(np.int32)],0,cv2.LINE_AA); m2=np.full((H,W),255,np.uint8); cv2.fillPoly(m2,[E_o(1.13).astype(np.int32)],0,cv2.LINE_AA)
    im=im.astype(np.float32); q=msk[...,None]/255.; im=im*(1-q)+np.array(hx('#5f8fc4'))*q; q=m2[...,None]/255.; im=np.ascontiguousarray((im*(1-q)+np.array(hx('#2b4a7c'))*q).astype(np.uint8)); fx.ink(E_o(1.),np.full(60,7.),INK); fx.ink(E_o(1.13),np.full(60,5.),INK)
    lv=H*(.93+.012*math.sin(g*.4)); S_=[(x,lv+10*math.sin(x*.012+g*.5)+6*math.sin(x*.03-g*.4)) for x in range(-20,W+60,60)]; fx.poly(S_+[(W+40,H+40),(-40,H+40)],'#c23f2c'); fx.ink(np.array(S_),np.full(len(S_),6.),INK)
    for i in range(7): x=(i*331+140)%W; fx.blob([(x+math.cos(b)*(26+i%3*8),lv+34+i%2*16+math.sin(b)*(9+i%3*3)) for b in np.linspace(0,5.4,8)],('#f6a12e','#8fc846','#f6e0a0')[i%3])
    im=lay(im,fx)
    if g>=48:                                                # in we go
        k=(g-48)/10.; fx=Fx(); y=H*(1-1.25*min(1,k)); S_=[(x,y+40*math.sin(x*.006+g)*(1-min(1,k))) for x in range(-20,W+60,60)]; fx.poly(S_+[(W+40,H+40),(-40,H+40)],'#e8602c'); fx.ink(np.array(S_),np.full(len(S_),9.),INK); r=random.Random(5)
        for i in range(26): t=(g-48)/24.; x=r.uniform(0,W); yy=H*1.1-(t*r.uniform(500,1300)+r.uniform(-300,300))%(H*1.2); s_=r.uniform(12,46); (yy>y+s_) and [fx.blob([(x+math.cos(b)*(s_+o),yy+math.sin(b)*(s_+o)) for b in np.linspace(0,5.5,10)],c_) for o,c_ in((3,INK),(0,'#f58a4e'))]
        im=lay(im,fx)
    return grade(im,vig=.30)
@shot3('a2',84)
def a2(f):
    """that has to stay hot"""
    g=two(f); cam=Cam((-16,128,190),(4,114,20),36,roll=-1); im=bgk('a2',kitchen,cam); m=Mod(); counter(m,34,0,150,86); fo=V(keys(g,[(0,10),(60,10),(66,24,'io')]),86.5,keys(g,[(0,40),(58,40),(68,74,'in')])); hop_=6*math.sin((g-46)*1.2)*max(0,1-(g-46)/8.) if g>=46 else 0; lid=g>=44; flask(m,fo+V(0,max(0,hop_),0),rot(0),1.15,lid=lid); lp=keys(g,[(0,V(-34,122,46)),(10,V(8,126,44),'io'),(28,V(6,130,44)),(34,V(-40,118,40),'io'),(40,V(-46,92.5,44),'in')])
    p=GR(root=(-10,96,-10),che=(6,6,0),hea=(keys(g,[(0,-10),(8,10,'io'),(34,10),(40,8)]),keys(g,[(0,8),(8,16,'io'),(40,16),(46,8,'snap'),(60,4),(66,10,'io')]),0),Rh=tuple(lp+V(-24,16,-10)) if g<44 else (-34,98,24),Rf=(.8,-.3,.3),Rk='fist' if g<44 else 'relax',face=dict(smile=1.1 if g>46 else .5,lens=1))
    if g<30: p.update(Lh=tuple(fo+V(13,14,0)),Lf=(-.8,.2,.2),Lk='claw')
    elif g<56: tp=keys(g,[(30,fo+V(18,70,-6)),(40,fo+V(2,58,-2),'io'),(45,fo+V(0,40,0),'in'),(56,fo+V(0,40,0))]); p.update(Lh=tuple(tp+V(10,8,-10)),Lf=(-.4,-.6,.3),Lp=(0,-1,.2),Lk='open')
    else: p.update(Lh=tuple(fo+V(14,16,-12)),Lf=(-.4,.2,.8),Lk='claw')
    if g<44 and g>=30: tq=V(p['Lh'])+V(-8,-10,6); m.cone(tq,tq+V(0,10,0),7.4,6.8,THERL,'ld',0,None,0,cap=1.2)
    gran(p,m); full=g<16; ladle(m,lp,(-.86,.5 if g<40 else .08,-.1),1.0,full=full)
    if 12<=g<30: b=fo+V(0,30,0); a_=lp+V(5,2,0); n=9; tt=min(1,(g-12)/4.); m.chain([a_+(b-a_)*t*V(1,1,1)+V(0,6*math.sin(t*2.2)*(1-t),0) for t in np.linspace(max(0,(g-24)/6.),tt,n)],[2.6-.6*t for t in np.linspace(0,1,n)],SOUP,'st','s',None,0)
    im=show(im,m,cam,klook(g0=6)); fx=Fx(); q=cam.pr(fo+V(0,34,0))[0]
    if g<44: steam(fx,jet(q[0]+60,q[1]-20,.10,-1,190,g,n=5,r0=6,r1=24))
    if 45<=g<51: ploing(fx,q[0],q[1]+8,70,10,9,f=0)
    return grade(lay(im,fx),shake(f,46,6,5,2),vig=.24)
# ================================================================= the bank
def hall(m,g,scare=0,yaw=0,t0=0,who='wog'):
    """people waiting"""
    b=math.sin(g*.2)
    for sp,tg,k,x,z,y0 in((WOMAN,'wo',1.12,-150,-120,150),(OLDM,'ol',1.05,-92,-150,170),(GIRL,'gi',.8,-210,-90,130),(MAN,'mn',1.05,160,-140,-160)):
        if tg[0] not in who: continue
        s=scare and g>=t0; k2=(hash(tg)%5)
        p=dict(hea=((yaw-y0*0 if s else 10*b),(-4 if s else 2),0),face=dict(mouth='schrei' if tg!='mn' else 'o',open=1.,wide=.8,brow=(1.4,1.6)) if s else dict(open=.6 if tg!='gi' else .9))
        if s: p.update(Rh=(-24,124+3*math.sin(g*1.3+x),6),Lh=(24,124+3*math.cos(g*1.3+x),6),Rf=(0,1,.1),Lf=(0,1,.1),Rk='open',Lk='open',Rp=(0,0,1),Lp=(0,0,1))
        folk(m,sp,place(p,x,z,y0 if not s else yaw),tg,k)
def bench(m,x,z,yaw=0,tag='be'): R_=rot(yaw); m.box(V(x,33,z),R_,(48,3,14),1.5,WOOD,tag,'s',None,0); [m.box(V(x,16,z)+R_@V(s*38,0,0),R_,(4,16,12),1.,WOODD,tag,s,None,0) for s in(-1,1)]
SIT=dict(root=(0,42,0),pel=(0,-4,0),Ra=(-9,9,28),La=(9,9,28),Rkn=(-.2,.3,1),Lkn=(.2,.3,1),Rft=(-8,0,0),Lft=(8,0,0))
@shot3('b1',88)
def b1_(f):
    """thursday, twenty to seven"""
    g=two(f); cam=Cam((176,150-10*E_('io',f/88.),190),(-30,70,-90),50,roll=3); im=bank(cam); m=Mod(); vdoor(m,4,spin=.4); s=g>=62; bench(m,60,-60,0); hall(m,g,1,40,66); p=dict(SIT,che=(0,6,0),Rh=(-6,58,32),Lh=(8,60,32),Rf=(.6,.1,.6),Lf=(-.6,.1,.6),Rk='claw',Lk='claw',tin=0,hea=keys(g,[(0,(-10,16,0)),(20,(-10,16,0)),(26,(-30,-12,8),'io'),(44,(-30,-12,8)),(50,(-10,18,0),'io'),(62,(-10,18,0)),(66,(40,-4,0),'snap')]),face=keys(g,[(0,dict(open=.5,mouth='flat',mw=.7)),(26,dict(open=.4,mouth='o',mw=.8,brow=(.4,.6)),'io'),(50,dict(open=.3,mouth='flat',mw=.7,look=(0,-1.)),'io'),(64,dict(open=1.,wide=.8,mouth='o',brow=(1.4,1.6)),'snap')])); boy(place(p,60,-56,0),m); flask(m,(61,44+0,-22),rot(0,0,0),1.05); im=show(im,m,cam,LB(lw=4.2)); fx=Fx()
    if g>=60:                                                # the light, and who stands in it
        k=E_('out',(g-60)/6.); L_=cv2.GaussianBlur(cv2.fillPoly(np.zeros((H,W),np.uint8),[np.array([(W+40,H*.72),(W+40,H+60),(W*.10,H+60),(W*(1-.75*k),H*.62)],np.int32)],255),(0,0),5)[...,None]/255.; im=np.clip(im*(1-.0*L_)+np.array((70,52,16))*L_*k,0,255).astype(np.uint8)
        q=[cam.pr(V(260-k*220*t+u*(26-10*t),1,-10+30*0+v))[0] for t,u,v in((0,0,40),(.5,0,30),(.72,0,16),(.74,0,34),(.96,0,30),(.96,0,6),(.72,0,4),(.5,0,-4),(0,0,-30))]; sh=cv2.GaussianBlur(cv2.fillPoly(np.zeros((H,W),np.uint8),[np.array(q).astype(np.int32)],255),(0,0),2)[...,None]/255.; im=(im*(1-sh*.55)+np.array((20,24,52))*sh*.55).astype(np.uint8)
    return grade(im,shake(f,61,8,8,1))
@shot3('b2',60)
def b2_(f):
    """boots"""
    g=two(f); cam=Cam((10,17,232),(-16,54,-60),58,roll=-3); im=bgk('b2',bank,cam); m=Mod(); vdoor(m,4); bench(m,40,-90); hall(m,g,1,0,10,'wog'); boy(place(dict(SIT,Rh=(-22,100,10),Lh=(22,100,10) if g>=26 else (8,60,32),Rf=(0,1,.1),Lf=(0,1,.1),Rk='open',Lk='claw',tin=0,hea=(0,-6,0),face=dict(open=1.,wide=.7,mouth='schrei' if g>=18 else 'o',brow=(1.4,1.6))),40,-86,0),m)
    ry=keys(g,[(0,120),(6,96),(12,9.5,'in')]); ly=keys(g,[(0,220),(20,110,'io'),(28,9.5,'in')]); rob(m,dict(root=(6,78,140),pel=(180,0,0),che=(180,0,0),hea=(180,0,0),Ra=(34,ry,164),La=(-26,ly,keys(g,[(0,190),(28,158)])),Rft=(164,0 if g>=12 else -26,0),Lft=(196,0 if g>=28 else -26,0),Rkn=(0,.4,-1),Lkn=(0,.4,-1),Rh=(40,86,130),Lh=(-34,86,130)),k=1.16); im=show(im,m,cam,LB(lw=5.2)); fx=Fx()
    for x,b in((40,12),(-30,28)): Puff(x,2,168,8,13,150,.35,9,seed=300+b,born=b,c=('#d6e2d6','#8fb0b0')).draw(fx,cam,g)
    return grade(lay(im,fx),shake(f,12,16,7,1) if f<27 else shake(f,28,18,8,2))
@shot3('b3',60)
def b3_(f):
    """he has practised this"""
    g=two(f); cam=Cam((-26,44,150),(4,104,0),46,roll=6); im=bgk('b3',bank,Cam((-60,50,-60),(40,150,260),60,roll=6),3.2); m=Mod(); X=keys(g,[(0,-14),(10,0,'back'),(60,0)]); p=dict(root=(X,70,0),pel=(-14,0,0),che=(keys(g,[(0,-30),(8,-6,'snap'),(28,-6),(33,22,'snap'),(46,22),(50,-6,'snap')]),0,0),hea=keys(g,[(0,(-30,10,0)),(8,(0,-4,0),'snap'),(18,(0,-4,0)),(22,(-34,-2,0),'snap'),(30,(-34,-2,0)),(33,(34,-2,0),'snap'),(44,(34,-2,0)),(49,(0,6,-6),'snap')]),Rh=(X-24,112,-8),Rf=(.3,.2,-.9),Rk='fist',Lh=keys(g,[(0,(26,76,16)),(30,(26,76,16)),(34,(44,112,30),'snap'),(46,(44,112,30)),(50,(12,122,32),'snap')]),Lf=keys(g,[(0,(0,-1,.2)),(33,(.6,.3,.8)),(48,(-.1,1,.1),'snap')]),Lp=(0,-.3,-1),Lk='fist' if g<33 else 'point',Ra=(-22,9,6),La=(20,9,-4),Rft=(-24,0,0),Lft=(18,0,0),face=keys(g,[(0,dict(mouth='flat',open=.6,brow=(-1.,.2))),(8,dict(mouth='grins',open=.8,brow=(-1.6,.8)),'snap'),(22,dict(mouth='grins',open=.8,brow=(-1.6,.8),look=(-1.,0))),(33,dict(mouth='grins',open=.8,brow=(-1.6,.8),look=(1.,0)),'snap'),(50,dict(mouth='o',mw=.8,open=.6,brow=(-1.2,1.2)),'snap')])); o=rob(m,p); sack(m,V(X-34,74,-30),rot(0,14,20),1.1,full=.35); return grade(show(im,m,cam,LB(lw=5.2,ground=None,l=(-.3,.4,.9))),vig=.34)
def pb4(f): return dict(SIT,root=(0,42,0),che=(0,2,0),hea=keys(f,[(0,(-30,-4,0)),(14,(-30,-4,0)),(20,(22,-10,-6),'io'),(34,(22,-10,-6)),(38,(0,-2,8),'snap'),(60,(0,-4,8))]),Rh=(-24,102,8),Lh=(36,104,10),Rf=(0,1,.1),Lf=(-.8,.4,.2),Rp=(0,0,1),Lp=(0,0,1),Rk='open',Lk='claw',tin=0,face=keys(f,[(0,dict(open=1.,wide=.5,mouth='welle',brow=(1.4,.8),look=(-1.,0),schweiss=1)),(18,dict(open=1.,mouth='flat',mw=.7,brow=(.6,1.),look=(1.,.6)),'snap'),(38,dict(open=.8,mouth='smirk',brow=(-1.5,1.),look=(0,0)),'snap')]))
@shot3('b4',58)
def b4_(f):
    """an idea"""
    g=two(f); cam=Cam((-34,78,142),(6,84,0),40,roll=-3); im=bgk('b4',bankd,Cam((-60,110,240),(90,130,-160),52,roll=-3),3.); m=Mod(); bench(m,0,-8); p=pb4(g); boy(p,m); flask(m,V(p['Lh'])+V(-13,-10,4),rot(0,0,-8),.95); im=show(im,m,cam,LB(lw=5.2,ground=None)); fx=Fx(); q=cam.pr(V(24,122,10))[0]
    if 38<=g<46: ploing(fx,q[0]-20,q[1]+10,70,9,8)
    return grade(lay(im,fx))
@shot3('b5',64)
def b5_(f):
    """drinks up"""
    g=two(f); cam=Cam((-88,96,96),(-2,104,10),36,roll=4); im=bgk('b5',bankd,Cam((-160,120,150),(140,150,-160),54,roll=4),4.); t=keys(g,[(0,0),(8,0),(16,1,'io'),(40,1),(46,0,'io')]); hd=keys(g,[(0,(-10,10,0)),(8,(-10,10,0)),(16,(-12,-30,0),'io'),(40,(-12,-30,0)),(46,(-20,0,0),'io')]); gl=math.sin(g*1.2)*2 if 18<=g<40 else 0
    p=dict(root=(0,72,0),che=(-12,-4*t,0),hea=(hd[0],hd[1]+gl,0),tin=0,face=keys(g,[(0,dict(open=.6,mouth='o',mw=.8,brow=(.4,.8),look=(0,-1))),(14,dict(eyes='zu',mouth='o',mw=1.2,brow=(0,.4)),'snap'),(40,dict(eyes='zu',mouth='voll',brow=(0,.4)),'snap'),(50,dict(eyes='froh',mouth='voll',rot=1),'snap'),(58,dict(open=1.,wide=1.,pin=1,mouth='voll',brow=(1.6,1.6),rot=1),'snap')])); _,o=boy(dict(p,Rh=(-20,90,30),Lh=(20,90,30))); mo=o['head']+o['Rh']@V(0,-11.4,12); ax=nz(mix(V(0,1,.25),o['Rh']@V(0,.42,-1.),t)) ; bot=mix(V(4,84,32),mo-ax*(-27.) if 0 else mo+o['Rh']@V(0,11,26),t); ax=nz(mo-bot) if t>.5 else V(0,1,.1); Rf_=frame(ax,(0,0,1)) if 0 else np.stack([nz(np.cross(ax,(0,0,1))) if abs(ax[2])<.95 else V(1,0,0),ax,nz(np.cross(np.cross(ax,(0,0,1)) if abs(ax[2])<.95 else V(1,0,0),ax))],1)
    sd=nz(np.cross(ax,V(-.7,0,.7))); m,_=boy(dict(p,Lh=tuple(bot+ax*10+V(9,0,4)),Lf=(-.7,.3,.4),Lp=(-.6,0,-.7),Lk='claw',Lel=(1,-.6,.2),Rh=(-27,78,6),Rf=(.5,-.5,.6),Rp=(.8,.3,.2),Rk='relax',Rel=(-1,.1,-.7))); flask(m,bot,Rf_,1.05,lid=0); im=show(im,m,cam,LB(lw=5.4,ground=None)); fx=Fx()
    if g>=52:
        for s in(-1,1): q=cam.pr(o['head']+o['Rh']@V(s*14,-2,0))[0]; steam(fx,jet(q[0],q[1],s*1.,-.3,230,g,n=6,r0=8,r1=34,seed=s+2))
    if 18<=g<40 and g%8<3: q=cam.pr(o['chest']+V(0,12,10))[0]; 
    return grade(lay(im,fx),shake(f,58,6,6,2))
def pb6(k): return dict(hd=keys(k,[(0,V(0,80,0)),(6,V(0,72,2),'io'),(26,V(0,72,2)),(34,V(3,58,8),'io'),(42,V(-4,48,14),'io')]),R=keys(k,[(0,(0,-14,0)),(6,(-6,-4,4),'io'),(26,(-6,-4,4)),(34,(8,14,-14),'io'),(42,(-6,26,22),'io')]),pud=keys(k,[(0,26),(6,34,'out'),(26,34),(42,50,'io')]),ra=keys(k,[(0,V(-46,120,10)),(6,V(-44,96,16),'io'),(26,V(-44,96,16)),(34,V(-46,40,24),'io'),(42,V(-48,14,26),'io')]),la=keys(k,[(0,V(46,120,10)),(6,V(44,58,24),'io'),(26,V(44,58,24)),(34,V(44,30,26),'io'),(42,V(48,12,24),'io')]),r0=keys(k,[(26,15),(42,24,'io')]),r1=keys(k,[(26,8.5),(42,13,'io')]),f=k,face=keys(k,[(0,dict(mouth='schrei',open=1.,brow=(1.,1.))),(8,dict(mouth='grins',open=.8,brow=(-1.6,.9)),'snap'),(26,dict(mouth='grins',open=.8,brow=(-1.6,.9))),(30,dict(mouth='welle',open=1.,brow=(.8,1.2)),'snap'),(42,dict(mouth='schrei',open=1.,wide=.8,brow=(1.6,1.8)),'snap')]))
def flatboy(m,o,R0,f=0,look_=(0,0),mouth='flat',eyes=2,seed=4,op=1.,brow=(0,0),blink=0.):
    """what is left: a puddle with a scarf on it and two eyes that go where they like"""
    o=V(o); g=puddle_(m,o,R0,f,seed=seed); Rf=np.stack([V(1,0,0),V(0,0,-1),V(0,1,0)],1); i=[k for k,p in enumerate(m.P) if p.grp==m.P[-1].grp][:1]; w=.72
    def draw(K):
        y=-12
        if mouth=='flat': K.line([(-5,y),(0,y-.8),(5,y+.4)],1.)
        if mouth=='welle': K.line([(x,y+math.sin(x*1.3+f*.4)*.9) for x in np.linspace(-6,6,22)],1.)
        if mouth=='o': K.fill([(math.cos(a)*4,y+math.sin(a)*4.6) for a in np.linspace(0,6,12)],'#5a1626'); K.line([(math.cos(a)*4,y+math.sin(a)*4.6) for a in np.linspace(0,6.283,18)],1.,taper=False)
        if mouth=='grins': K.fill([(-7,y+2,1),(0,y+.6),(7,y+2,1),(4.6,y-2.4),(-4.6,y-2.4)],'#f2ebe0'); K.line([(-7,y+2),(0,y+.6),(7,y+2),(4.6,y-2.4),(-4.6,y-2.4),(-7,y+2)],.8)
    m.decals.append(dict(o=o+V(0,1,0),R=Rf,prims=[],draw=draw,obj='sp',mats=[SOUP],shade=(.8,.7,.7)))
    for s in(-1,1)[:eyes]: eyeball(m,o+V(s*(8.6+1.8*math.sin(f*.21+s)),4.0+.8*math.sin(f*.33+s),1+1.4*math.sin(f*.27+s*2)),1.,look_,blink if s<0 or 1 else 0,s,'eb%d'%s,brow[0],-brow[1])
    r=random.Random(seed); bits(m,[(o+V(math.cos(a)*R0*.74,1.7,math.sin(a)*R0*.74*w),(0,1,0)) for a in(.5,1.5,2.7,3.9,5.3)],'spi'); m.chain([o+V(-R0*.7+i*R0*.17,2.6+.6*math.sin(i*1.3+f*.3),-R0*.46+5*math.sin(i*.9)) for i in range(9)],[2.9]*9,SCARF,'skf','t',None,0,1.3,.4,(0,1,0))
@shot3('b6',108)
def b6_(f):
    """soup"""
    g=two(f); cam=Cam((-30,52,240),(0,62,0),44,roll=-5) if f<14 else Cam((24,66,214),(0,52,0),42,roll=3)
    if g<14:
        im=hot(g,('#fff0b8','#f58a3a','#a8283a'),spin=2.4); fx=Fx(); c0=cam.pr(V(0,50,0))[0]; mm=boy(dict(CROUCH,tin=0))[0] if g<4 else soupboy(dict(hd=(0,(96,40,84,70,88)[(g-4)//2],0),ra=V(-50,120,10) if g<9 else V(-60,40,10),la=V(50,30,10) if g<9 else V(52,120,10),bits=0,pud=(20,48,24,40,28)[(g-4)//2],f=g))[0]; cel,T,O=draw(mm,cam,look(ground=None),lines=False); rays(fx,c0[0],c0[1],g,34,360,1700,'#fffbe0',(4,18),a=190); im=lay(im,fx); return grade(over(im,sil(cel,'#fffdf0',('#ef6a3a',5))),((g//2%2*2-1)*7,(g//4%2*2-1)*5))
    k=g-14; im=bgk('b6',bankd,cam); m=Mod(); bench(m,0,-60); 
    if k<46: soupboy(dict(pb6(k),tail=[V(-8,pb6(k)['hd'][1]-19-i*5.5,-8-i*1.5+2*math.sin(i+k*.4)) for i in range(10)]),m)
    else: r_=keys(k,[(46,30),(50,64,'out'),(58,54,'io')]); flatboy(m,(0,0,16),r_,k,look_=keys(k,[(46,(0,.6)),(60,(0,0)),(64,(-1.,0),'snap'),(74,(-1.,0)),(78,(1.,0),'snap'),(84,(1.,0)),(88,(0,.9),'snap')]),mouth='o' if k<58 else 'flat' if k<76 else 'welle',brow=(1.2,1) if k<60 else (0,1.2),blink=1. if k//2*2 in(60,62,76) else 0.)
    im=show(im,m,cam,LB(lw=4.8)); fx=Fx(); c0=cam.pr(V(0,60,0))[0]
    if k<4: star(fx,c0[0],c0[1],(720,560)[k//2],seed=k,n=15,cols=(('#e8602c',1.),('#ffc04a',.74),('#fffdf0',.44)))
    if k<12: rays(fx,c0[0],c0[1],g,26,420,1700,'#fffbe0',(3,12),a=170)
    if k>=46: c1=cam.pr(V(0,2,20))[0]; splash(fx,c1[0],c1[1],(k-46)/13.,330,18,3,up=.7)
    fin=lay(im,fx,.12)
    if k==0: fin=cv2.addWeighted(fin,.35,np.full_like(fin,255),.65,0)
    return grade(fin,shake(f,14,14,12,4) if f<56 else shake(f,60,12,8,5))
@shot3('b7',72)
def b7_(f):
    """he has an eye on him"""
    g=two(f); px=keys(f,[(0,0),(34,0),(50,46,'io')]); cam=Cam((6+px,15,150),(-4+px,26,0),46,roll=-2); im=cv2.GaussianBlur(bank(Cam((6+px*.6,40,300),(px*.6,84,-160),46,roll=-2)),(0,0),2.2); m=Mod(); st=V(0,0,10); hit_=g>=14; fx=Fx()
    ax=keys(g,[(0,-120),(14,0,'in'),(34,0),(46,54,'io'),(62,54),(72,140,'in')]); ay=keys(g,[(0,86),(8,70),(14,9.5,'in'),(34,9.5),(42,44,'out'),(50,9.5,'in'),(62,9.5),(68,30,'out'),(72,24)]); F_=keys(g,[(0,-24),(14,0,'in'),(34,0),(42,26,'io'),(50,0,'io'),(62,0),(68,16,'io')]); an=V(ax,ay,12); p=dict(root=(ax-6,86,0),pel=(90,0,0),che=(90,0,0),hea=(90,0,0),Ra=tuple(an),La=(keys(g,[(0,-78),(44,-78),(60,120,'io')]),9.5+38*max(0,math.sin((g-44)/16.*math.pi)) if 44<=g<60 else 9.5,-6),Rft=(90,F_,0),Lft=(90,0,0),Rh=(ax,86,20),Lh=(ax,86,-20),Rkn=(1,.4,0),Lkn=(1,.4,0)); rob(m,p,k=1.16)
    flatboy(m,(0,0,8),keys(g,[(0,44),(13,44),(14,60,'snap'),(22,46,'io'),(40,34,'io')]),g,look_=(-1.,.6) if g<14 else (0,1.) if g<40 else (1.,.5),mouth='welle' if g<14 else 'o',eyes=2 if g<36 else 1,brow=(1,1.2)); an2=V(ax+0,ay*1.16,12*1.16)
    if g>=34:
        for i,(dx,dz) in enumerate(((-8,4),(4,10),(14,0))):
            if g<48+i*3: m.chain([V(4+dx,2,12+dz),V(4+dx+(an2[0]-4)*.4,an2[1]*.4,12+dz),an2+V(dx+8,-9,dz)],[3.4,1.6*max(.3,1-(g-34)/22.),3.2],SOUP,'sp',('st',i),None,0)
        F__=rot(90,F_,0); o=an2+F__@V(-10.5,1,10)+V(0,0,2); m.ell(o-V(0,2,1),np.eye(3),(9.6,8.0,3.4),SOUP,'ey','b',None,0); i0=len(m.P)-1; lk_=keys(g,[(36,(0,0)),(48,(0,0)),(52,(-1.4,-.4),'snap'),(60,(-1.4,-.4)),(64,(.2,1.6),'snap')]); bl=1. if g//2*2 in(44,46,58) else 0
        eyeball(m,o+V(0,0,1.6),1.15,lk_,bl,1,'eb9',1. if g>=48 else 0,0)
    im=show(im,m,cam,LB(lw=5.2)); c1=cam.pr(V(0,3,24))[0]; splash(fx,c1[0],c1[1],(g-14)/12.,520,20,7,up=.8,flat=.3); return grade(lay(im,fx),shake(f,14,12,8,3))
@shot3('b8',88)
def b8_(f):
    """closed"""
    g=two(f); cam=Cam((-60,92,150),(6,96,-230),50,roll=-2); im=bgk('b8',bank,cam); m=Mod(); a=keys(g,[(0,96),(26,0,'in')]); sp=keys(g,[(26,0),(30,0),(44,7.,'io')]); vdoor(m,a,spin=sp)
    if g<14: rob(m,place(dict(walk(g*1.6,24),pel=(0,0,0)),0,-250-g*3,180),k=1.1)
    # he pulls himself together and goes for it
    k=g-30
    if g<30: soupboy(dict(o=(40,0,-60),hd=tuple(V(40,keys(g,[(0,24),(12,60,'back')]),-56)),R=(170 if g>16 else 0,0,0),pud=30,f=g,ra=V(6,70,-50) if g>12 else None,la=V(76,70,-50) if g>12 else None),m)
    elif g<44: u=(g-30)/14.; e_=E_('in',u); pos=V(40-34*e_,30+70*math.sin(u*2.2),-60-160*e_); slug(m,[pos+V(3*(9-i)*.6,-(9-i)*3.4,(9-i)*6.5) for i in range(10)],10,rot(180,0,0),dict(),k=1.,f=g,bits_=0)
    else:
        q=g-44; y=keys(q,[(0,112),(10,112),(40,26,'io')]); g_=m.grp(); R1=keys(q,[(0,20),(3,54,'out'),(12,46,'io')]); m.cone(V(6,y,-232),V(6,y,-227),R1,R1*.92,SOUP,'sp','b',g_,3,cap=1.2); r=random.Random(3)
        for i in range(7): b=i/7*6.283; m.ell(V(6+math.cos(b)*R1*.95,y+math.sin(b)*R1*.9-(8 if math.sin(b)<0 else 0),-230),np.eye(3),(R1*.28,R1*(.28+(.5*min(1,q/20.) if math.sin(b)<0 else 0)),4),SOUP,'sp','b',g_,4)
        fc=dict(look=(0,0)); Rf=np.eye(3); 
        def dr(K):
            for s in(-1,1): cx,cy=s*13,4; K.fill([(cx+math.cos(a)*8.4,cy+math.sin(a)*(7.4 if q>10 else 8.8)) for a in np.linspace(0,6,14)],'#f6f1ea'); K.line([(cx+math.cos(a)*8.4,cy+math.sin(a)*(7.4 if q>10 else 8.8)) for a in np.linspace(0,6.283,18)],1.,taper=False); lx,ly=(s*2.4,0) if q<12 else keys(q,[(12,(0,0)),(22,(0,-3.4),'io')]); K.fill([(cx+lx+math.cos(a)*3.2,cy+ly+math.sin(a)*3.4) for a in np.linspace(0,6,12)],'#a3520e'); K.fill([(cx+lx+math.cos(a)*1.6,cy+ly+math.sin(a)*1.8) for a in np.linspace(0,6,10)],'#140a10'); K.fill([(cx-9*s,cy+13,1),(cx,cy+15),(cx+9*s,cy+10,1),(cx+9*s,cy+13,1),(cx,cy+18.4),(cx-9*s,cy+16.4,1)],'#160d14')
            K.line([(x,-17+math.sin(x*.8)*1.4) for x in np.linspace(-11,11,24)],1.5)
        m.decals.append(dict(o=V(6,y,-227),R=Rf,prims=[],draw=dr,obj='sp',mats=[SOUP])); neck=V(6,y-R1*.72,-226); m.chain([neck+V(-24+i*6,3*math.sin(i*1.2),2) for i in range(9)],[3.6]*9,SCARF,'skf','t',None,0,1.2,.5,(0,0,1))
    im=show(im,m,cam,LB(lw=4.6)); fx=Fx(); 
    if g>=44: c1=cam.pr(V(6,112,-226))[0]; splash(fx,c1[0],c1[1],(g-44)/10.,260,16,9,up=.25,flat=1.)
    return grade(lay(im,fx),shake(f,26,14,9,1) if f<42 else shake(f,44,9,7,2))
@shot3('b9',60)
def b9_(f):
    """there is always another way"""
    g=two(f); cam=Cam((8,132,44),(0,0,0),44,roll=8+f*.12); im=bgk('b9f',bank,Cam((8,300,8),(0,0,0),30,roll=8)) if 0 else cv2.GaussianBlur(bgk('b9',bank,Cam((20,240,-40),(12,0,-60),40,roll=8)),(0,0),1.0); m=Mod(); m.cone((0,0,0),(0,1.4,0),19,18.4,BARS,'gr','r',None,0,cap=.5); m.cone((0,1.0,0),(0,1.8,0),15.5,15.5,HOLE,'gr','h',None,0,cap=.2); [m.box((x,2.0,0),np.eye(3),(1.3,.8,math.sqrt(max(1,15.5**2-x*x))),.4,KNOB,'gr',('b',x),None,0) for x in(-10,-5,0,5,10)]
    k=E_('io',g/42.); n=26; R_=46*(1-k)+3; g_=m.grp()
    if g<46:
        for i in range(n): u=i/n; a=u*8.4-g*.42; r_=3+R_*u; m.ell(V(math.cos(a)*r_,1.6,math.sin(a)*r_),np.eye(3),((11-5*u)*(1-.5*k)+1,2.4,(11-5*u)*(1-.5*k)+1),SOUP,'sp','b',g_,3)
        Rf=np.stack([V(1,0,0),V(0,0,-1),V(0,1,0)],1)
        for s in(-1,1): a=g*-.42+s*1.5; r_=(7+R_*.45)*(1-k*.6); o=V(math.cos(a)*r_,4.6,math.sin(a)*r_); q_=5.2*(1-k*.4); m.cone(o,o+V(0,1.2,0),q_,q_*.95,LENS if 0 else FOAM,'ey',s,None,0,cap=.5); m.cone(o+V(0,1.2,0),o+V(0,1.6,0),q_*.45,q_*.42,CAP2,'ey',('p',s),None,0,cap=.2)
    # the scarf doesn't fit
    st=keys(g,[(0,0),(40,0),(44,1,'io')]); L=34; sc=[]; pull=keys(g,[(44,0),(48,.3,'snap'),(52,.3),(56,1.1,'in')])
    for i in range(12):
        u=i/11.; far=V(math.cos(u*4.2-g*.42*(1-st))*(10+34*(1-k*.4)*u),3.6,math.sin(u*4.2-g*.42*(1-st))*(10+34*(1-k*.4)*u)); lin=V(8*math.sin(u*5+g*.5)*(1-pull*.6),3.6,2+u*L-pull*L*1.12); sc.append(mix(far,lin,st))
    sc=[V(v[0]*(.2 if v[2]<2 and st>.5 else 1),v[1] if not(st>.5 and v[2]<0) else -8,max(-1,v[2]) if st>.5 else v[2]) for v in sc]
    if pull<1.05: m.chain(sc,[3.6]*12,SCARF,'skf','t',None,0,1.3,.5,(0,1,0))
    im=show(im,m,cam,LB(lw=5.,l=(-.4,.8,-.3))); fx=Fx(); c=cam.pr(V(0,2,0))[0]
    if 56<=g<60: ploing(fx,c[0],c[1],130,10,9)
    return grade(lay(im,fx),shake(f,56,6,5,1))
# ================================================================= under everything
def pface(g): return dict(open=.9,mouth='grins',brow=(-1.2,.8))
def uslug(m,s,g,n=16,rad=13.,k=.98,face=None,step=8.,back=1,yaw=None):
    P_=[along(max(0,s-(n-1-i)*step))[0]+V(0,0,4) for i in range(n)]; d=nz(P_[-1]-P_[-3]); y=yaw if yaw is not None else 40*d[0]; slug(m,P_,rad,rot(y,-12*d[1] if abs(d[1])>.5 else 0,-14*d[0]),face or pface(g),k=k,f=g); hd=P_[-1]; m.chain([hd-d*(13+i*5.2)+V(3*math.sin(i*1.1-g*.9),3.4*math.sin(i*1.3-g*.8)+(3 if abs(d[0])>.5 else 0),13+.3*i) for i in range(11)],[3.4]*11,SCARF,'skf','t',None,0,1.3,.45,(0,0,1)); return hd,d
LU=lambda **k:look(**{**dict(l=(-.3,.45,.85),lw=4.8,rim=((-.2,.7,-.7),.66,'#ffc08a',.7),ground=None,pal=NIGHT),**k})
@shot3('p1',110)
def p1_(f):
    """downtown"""
    g=two(f); sf=lambda x:keys(x,[(0,30),(10,60,'io'),(46,420,'lin'),(60,560,'out'),(70,566),(76,560,'io'),(80,548,'io'),(110,1040,'in')]); s=sf(g); hd=along(sf(f))[0]; cx=np.clip(hd[0]+26,188,1310); cam=Cam((cx,np.clip(hd[1]-10,120,322),256),(cx,np.clip(hd[1]-10,120,322),0),44,roll=1.5*math.sin(f*.05)); im=under(cam); m=Mod(); fc=keys(g,[(0,dict(open=1.,mouth='schrei',brow=(1.2,1.4))),(18,dict(open=.9,mouth='grins',brow=(-1.2,.8)),'snap'),(58,dict(open=1.,mouth='o',brow=(1.,1.2),look=(-1,0)),'snap'),(68,dict(open=1.,mouth='flat',brow=(.6,1.2),look=(1.,0)),'snap'),(80,dict(open=.8,mouth='grins',brow=(-1.6,.6)),'snap')]); uslug(m,s,g,face=fc,yaw=None if not 58<=g<80 else (-40 if g<66 else 40)); im=show(im,m,cam,LU()); fx=Fx(); r=random.Random(g//2)
    v=abs(sf(f+1)-sf(f-1))/2
    if v>6:
        d=along(s)[1]
        for i in range(6): t=r.uniform(20,170); q=along(max(0,s-t))[0]; q2=along(max(0,s-t-60))[0]; a_,b_=cam.pr(q+V(0,r.uniform(-11,11),14))[0],cam.pr(q2+V(0,r.uniform(-11,11),14))[0]; fx.ink(np.linspace(a_,b_,8),np.sin(np.linspace(0,math.pi,8))*4+.3,'#ffe0c0',150)
    return grade(lay(im,fx))
def foamman(m,g,scream=0,turn=0):
    b=math.sin(g*.5); p=dict(root=(0,72,0),pel=(turn,0,0),che=(turn+6*b,0,4*b),hea=(turn+10*b if not scream else 22,-8 if not scream else -24,6*b if not scream else 0),Rh=(-14,128+6*b,14) if not scream else (-26,122,10),Lh=(16,96-8*b,-12) if not scream else (26,122,10),Rf=(.3,.9,-.2),Lf=(-.3,.2,-.9) if not scream else (0,1,.1),Rk='relax' if not scream else 'open',Lk='relax' if not scream else 'open',Rp=(0,0,-1),face=dict(eyes='zu',mouth='o',mw=1.4+.4*b) if not scream else dict(open=1.,wide=1.2,pin=1,mouth='schrei',brow=(1.8,1.8)))
    folk(m,SHOW_OLD,p,'ol',1.05); r=random.Random(5)
    for i in range(34): a=r.uniform(0,6.283); y=r.uniform(30,112); R_=15+3*math.sin(y*.1); m.ell(V(math.cos(a)*R_*1.2,y+1.5*math.sin(g*.4+i),abs(math.sin(a))*R_*.9+2),np.eye(3),(8.4,7.6,7.0),FOAM,'fo',i,None,0)
@shot3('p2',104)
def p2_(f):
    """wrong"""
    g=two(f); cam=Cam((-34,128,190),(8,136,0),46,roll=-2); im=bgk('p2',bath,cam); m=Mod(); sc=g>=66; foamman(m,g if g<44 else 44,1 if sc else 0,0); hh=V(34,206,6); m.chain([V(110,214,-40),V(76,226,-20),hh+V(4,10,0)],[3.6]*3,KNOB,'sh','p',None,0); m.cone(hh+V(3,8,0),hh,6,13,KNOB,'sh','h',None,0,cap=1.,mat2=DARK)
    jit=(1.2*math.sin(g*3.),0,0) if 44<=g<58 else (0,0,0)
    if g>=50:
        y=keys(g,[(50,196),(58,178,'out'),(62,168,'io'),(84,168),(88,172),(94,214,'in')]); k_=keys(g,[(50,.35),(58,1.,'back')]) if g<84 else keys(g,[(84,1.),(94,.3,'in')])
        if y<206: hd=V(34,y,14); m.chain([hh-V(0,2,0),(hh+hd)/2+V(1.5*math.sin(g*.6),0,2),hd+V(0,8*k_,-2)],[4.2,4.6,8*k_],SOUP,'sp','b',(gg:=m.grp()),3); souphead(m,hd,rot(keys(g,[(58,-8),(64,-34,'snap'),(84,-34)]),6,keys(g,[(58,0),(64,8)])),k_,keys(g,[(50,dict(eyes='zu',mouth='welle')),(60,dict(open=1.,mouth='o',mw=.8,brow=(.8,1.)),'snap'),(68,dict(open=1.,mouth='welle',brow=(1.4,.8),look=(-.6,-.4),schweiss=1),'snap'),(78,dict(eyes='froh',mouth='grins',rot=1),'snap')]),'sp',1,g=gg,lag=V(0,7,0))
    im=show(im,m,cam,look(lw=5.,pal=PINKB,rim=None,ground=None,l=(-.25,.25,.95))); fx=Fx(); r=random.Random(g)
    if g<44:
        for i in range(26): x=r.uniform(-12,12); q0=cam.pr(hh+V(x*.9,-2,r.uniform(-8,8)))[0]; q1=cam.pr(V(34-34*.75+x*1.8,138,10))[0]; t=r.uniform(0,.8); a_=q0+(q1-q0)*t; b_=q0+(q1-q0)*(t+.3); fx.ink(np.linspace(a_,b_,6),np.full(6,3.4),'#eafaff',220)
    elif g<50: q=cam.pr(hh)[0]; fx.blob([(q[0]+math.cos(a)*9,q[1]+30+(g-44)*14+math.sin(a)*13) for a in np.linspace(0,5.4,8)],'#eafaff')
    return grade(lay(im,fx),shake(f,66,8,8,2) if f>=66 else (0,0),vig=.2)
@shot3('p3',36)
def p3_(f):
    """back, back, back"""
    g=two(f); sf=lambda x:keys(x,[(0,1080),(36,1660,'lin')]); s=sf(g); hd=along(sf(f))[0]; cam=Cam((hd[0]-30,hd[1]*.6+80,250),(hd[0]-10,hd[1]*.6+80,0),46,roll=-5); im=under(cam); m=Mod(); uslug(m,s,g,face=dict(eyes='zu',mouth='schrei')); im=show(im,m,cam,LU(lw=5.2)); fx=Fx(); r=random.Random(g)
    for i in range(12): t=r.uniform(20,190); q=along(max(0,s-t))[0]; q2=along(max(0,s-t-90))[0]; a_,b_=cam.pr(q+V(r.uniform(-11,11),r.uniform(-11,11),14))[0],cam.pr(q2+V(r.uniform(-11,11),r.uniform(-11,11),14))[0]; fx.ink(np.linspace(a_,b_,8),np.sin(np.linspace(0,math.pi,8))*5+.3,'#ffe0c0',170)
    return grade(lay(im,fx),((f%4-1.5)*2,0))
def ketchup(m,o,R,sq=0,tag='kt'):
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z); m.cone(f(0,0,0),f(0,19,0),7.4*(1-.25*sq),7.0*(1-.25*sq),FEYE,tag,'b',None,0,cap=1.4); m.cone(f(0,19,0),f(0,23,0),5.6,3.2,FEYE,tag,'n',None,0); m.cone(f(0,22,0),f(0,30,0),2.6,.9,AWN2,tag,'s',None,0); m.cone(f(0,6,0),f(0,13,0),7.7*(1-.25*sq),7.7*(1-.25*sq),AWN2,tag,'l',None,0,cap=.4)
@shot3('p4',92)
def p4_(f):
    """with everything"""
    g=two(f); cam=Cam((-20,112,142),(6,102,0),40,roll=1.5); im=cv2.GaussianBlur(bgof('p4',Cam((-40,110,330),(40,140,-300),46,roll=1.5)),(0,0),3.4); m=Mod(); sq=keys(g,[(0,0),(10,0),(14,1,'snap'),(18,0),(24,1,'snap'),(28,0),(34,1,'snap'),(60,1)]); o_=g>=36; hdp=V(4,86,46); u=hdp+V(0,2,0)
    folk(m,GIRL,place(dict(Rh=(-20,72,26),Lh=(20,90,24),Rf=(.4,.2,.8),Lf=(-.4,.2,.8),hea=(30,keys(g,[(0,14),(36,14),(40,6,'snap')]),0),face=dict(open=1.,mouth='grins',brow=(.6,.8)) if g<38 else dict(open=1.,wide=1.,pin=1,mouth='o',brow=(1.6,1.6)) if g<62 else dict(open=1.,mouth='zunge',brow=(.4,1.))),-62,-10,20),'gi',.88)
    p=mpose(g,face=keys(g,[(0,dict(open=.8,brow=(0,.4),look=(-.4,-1.))),(12,dict(open=.3,brow=(-.6,-.2),look=(-.4,-1.))),(36,dict(open=1.,brow=(1.6,1.6),look=(-.6,-1.2)),'snap')])); p.update(Rh=(-16,90,44),Rf=(.8,.1,.5),Rk='claw',Rp=(0,1,0),Lh=(26,122,38),Lf=(-.8,-.2,.3),Lp=(0,-1,0),Lk='claw',hea=(-14,18 if g<36 else 8,0)); boy(place(p,24,-6,-6),m,'m',MAN); R=rot(0,0,152); kt=V(16,126,46)+V(0,-3*sq,0); ketchup(m,kt,R,sq)
    m.cone(hdp+V(-22,0,0),hdp+V(22,0,0),7.2,7.2,BREAD,'hd','b',None,0,1,.8,(0,1,0)); m.cone(hdp+V(-27,4.6,0),hdp+V(27,4.6,0),4.4,4.4,SAUS,'hd','s',None,0)
    tip=kt+R@V(0,30,0)
    if g>=34:
        k=keys(g,[(34,.2),(40,.92,'back'),(70,.92),(78,.1,'in')]); hd=u+V(-2,19*k+2,0)
        if g<78: gg=m.grp(); m.chain([hdp+V(-20,8.4,0),hdp+V(-12,10,0),hdp+V(-2,10,0),hdp+V(10,9.6,0),hdp+V(20,8.4,0)],[3.2,4.6,6.0*k+2,4.6,3.2],SOUP,'sp','b',gg,2); souphead(m,hd,rot(keys(g,[(40,0),(46,-40,'snap'),(54,-40),(58,26,'snap'),(72,26)]),0,0),k*.92,keys(g,[(34,dict(eyes='zu',mouth='welle')),(42,dict(open=1.,mouth='flat',mw=.6,brow=(.8,1.)),'snap'),(46,dict(open=1.,mouth='flat',mw=.6,brow=(.8,1.),look=(-1,.4))),(58,dict(open=1.,mouth='flat',mw=.6,brow=(.8,1.2),look=(1.,.8)),'snap'),(64,dict(eyes='froh',mouth='grins',rot=1),'snap')]),'sp',1,g=gg)
        if 34<=g<40 or 70<=g<84: m.chain([tip,(tip+hdp+V(0,12,0))/2+V(3,0,0),hdp+V(0,12,0)],[1.4,2.6,3.4],SOUP,'sp','j',None,0)
        if g>=84: m.chain([hdp+V(-22+i*4,9.2+1.2*math.sin(i*1.6),2) for i in range(12)],[1.7]*12,SOUP,'sp','z',None,0)
    im=show(im,m,cam,LK(lw=5.,ground=None)); fx=Fx(); q=cam.pr(tip)[0]
    for t0 in(14,24):
        if t0<=g<t0+6: steam(fx,[(q[0]-20-(g-t0)*8,q[1]+16+(g-t0)*4,10+(g-t0)*3)])
    return grade(lay(im,fx),shake(f,35,5,5,1))
# ================================================================= behind the round door
def vgold(m): goldpile(m,(-120,0,-130),6,'g1',yaw=8); goldpile(m,(118,0,-140),5,'g2',yaw=-10); goldpile(m,(140,0,-40),3,'g3',yaw=-40)
@shot3('v1',96)
def v1_(f):
    """drip"""
    g=two(f); cam=Cam((10,246,58),(-2,96,-6),52,roll=4); im=bgk('v1',vault,cam); m=Mod(); goldpile(m,(74,0,6),4,'g2',yaw=-24); sack(m,(-40,0,34),k=1.25,full=.9); b=(g%24)/24.; dr1,dr2=30,56; up_=g>=66; hx_=keys(g,[(0,V(40,60,20)),(10,V(-30,92,40),'io'),(18,V(-34,70,40),'io'),(28,V(-34,70,40))]); p=dict(root=(2,72,-6),che=(keys(g,[(0,24),(12,-22,'io'),(28,-22),(34,0,'io')]),keys(g,[(0,20),(12,6,'io'),(18,14,'io'),(34,2,'io')]),0),hea=keys(g,[(0,(20,16,0)),(12,(-20,16,0),'io'),(28,(-20,16,0)),(32,(0,2,0),'snap'),(56,(0,2,0)),(58,(0,-6,8),'snap'),(64,(0,-6,8)),(70,(0,-58,0),'io')]),Rh=tuple(hx_) if g<30 else keys(g,[(30,(-30,88,20)),(38,(-6,150,-2),'io'),(46,(-6,146,-2)),(52,(-24,90,20),'io')]),Lh=(28,80,20),Rk='claw',Lk='relax',Rf=(0,-.4,.9) if g<30 else (.2,.9,-.2),Rp=(0,-1,0),face=keys(g,[(0,dict(open=.8,mouth='grins',brow=(-1.,.6))),(30,dict(open=1.,mouth='flat',mw=.7,brow=(.6,1.)),'snap'),(56,dict(eyes='zu',mouth='welle'),'snap'),(64,dict(open=1.,mouth='flat',mw=.7,brow=(1.,1.2)),'snap'),(72,dict(open=1.,wide=1.,mouth='o',brow=(1.6,1.8)),'io')])); rob(m,p); 
    if 2<g<18: bar(m,V(hx_)+V(2,-4,6),rot(20,0,0),1.1,'bb')
    noz=V(2,226,8); m.cone(noz+V(0,14,0),noz,3,7,KNOB,'nz',0,None,0,cap=.8,mat2=DARK); [m.cone(noz+V(math.cos(a)*6,-1,math.sin(a)*6),noz+V(math.cos(a)*11,-3,math.sin(a)*11),1.2,1.2,THERL,'nz',i,None,0) for i,a in enumerate(np.linspace(0,6.283,7)[:-1])]
    for t0 in(dr1-12,dr2-12):
        t=g-t0
        if 0<=t<6: m.ell(noz-V(0,4+t*.6,0),np.eye(3),(2.+t*.35,2.4+t*.6,2.+t*.35),SOUP,'dp',0,None,0)
        elif 6<=t<12: u=(t-6)/6.; m.ell(noz-V(0,8+72*u*u,0),np.eye(3),(3.6,4.6,3.6),SOUP,'dp',0,None,0)
    if g>=74: k=keys(g,[(74,.1),(84,.62,'back')]); m.ell(noz-V(0,6*k,0),np.eye(3),(9*k,8*k,9*k),SOUP,'dp',0,None,0)
    im=show(im,m,cam,LV(lw=4.8)); fx=Fx(); q=cam.pr(V(2,150,-6))[0]
    for t0 in(dr1,dr2): splash(fx,q[0],q[1],(g-t0)/7.,90,9,t0,up=.6)
    return grade(lay(im,fx),vig=.36)
@shot3('v2',60)
def v2_(f):
    """evening"""
    g=two(f); cam=Cam((-14,124,100),(4,196,4),46,roll=-6); im=bgk('v2',vault,cam); m=Mod(); noz=V(0,250,-4); m.cone(noz+V(0,14,0),noz,4,9,KNOB,'nz',0,None,0,cap=.8,mat2=DARK); y=keys(g,[(0,246),(12,214,'back'),(44,214),(50,220,'io'),(58,128,'in')]); hd=V(0,y,6); gg=m.grp(); m.chain([noz,(noz+hd)/2,hd+V(0,8,-2)],[5,6,9],SOUP,'sp','b',gg,3); souphead(m,hd,rot(0,34,keys(g,[(12,0),(20,-12,'io'),(40,12,'io')])),1.12,keys(g,[(0,dict(eyes='zu',mouth='voll')),(12,dict(open=1.,mouth='grins',brow=(.6,.8)),'snap'),(24,dict(eyes='froh',mouth='grins',rot=1),'snap'),(44,dict(open=.8,mouth='grins',brow=(-1.6,.8)),'snap')]),'sp',2,g=gg,lag=V(0,11,0))
    if 14<=g<46: tentacle(m,hd+V(-8,14,0),hd+V(-34,6+7*math.sin(g*.9),12),gg,4.4,3.6,-4,f=g)
    o=V(32,157,18); m.ell(o,np.eye(3),(15,12,15),CAP2,'hat',0,None,0); m.chain([o+V(math.sin(a)*15.4,-4,math.cos(a)*15.4) for a in np.linspace(0,6.283,19)],[3]*19,CAP2,'hat',1,None,0); m.ell(o+V(0,13,0),np.eye(3),(4,3.8,4),CAP2,'hat',2,None,0); neckscarf(m,hd+V(0,13,-3),np.eye(3),9,'sk',[hd+V(8+i*2.4,12+i*4+2*math.sin(i+g*.5),-6) for i in range(9)],n=1)
    return grade(show(im,m,cam,LV(lw=5.4,ground=None,l=(-.3,.3,.9))),vig=.36)
def bpose(k,g): return dict()
@shot3('v3',84)
def v3_(f):
    """down, all the way"""
    g=two(f); cy=keys(f,[(0,118),(22,118),(52,34,'io'),(84,34)]); cam=Cam((-18,cy+6,keys(f,[(0,120),(22,120),(52,96,'io')])),(0,cy,0),40,roll=2); im=vault(cam); im=cv2.GaussianBlur(im,(0,0),2.6); m=Mod(); w=math.sin(g*1.7); lump=keys(g,[(8,108),(26,84,'io'),(40,50,'io'),(50,24,'in')]); p=dict(root=(3*w if g<50 else 0,72,0),pel=(6*w,0,0),che=(-8*w,0,6*w),hea=(10*w,keys(g,[(0,-20),(10,-4,'snap')]),0),Rh=(-30,100+8*w,14),Lh=(30,100-8*w,14),Rk='open',Lk='open',Rf=(-.5,.8,.2),Lf=(.5,.8,.2),Ra=(-13,9,4),La=(13,9,4),Rft=(-14,0,0),Lft=(14,0,0),face=dict(eyes='zu',mouth='welle') if g>=6 and g%16<10 else dict(open=1.,wide=1.,pin=1,mouth='schrei',brow=(1.8,1.8)))
    o=rob(m,p,k=1.16); a1_=V(-13,(9+2.2)*1.16,4)*(1.16,1,1.16); 
    if g<22: gg=m.grp(); yb=keys(g,[(0,230),(6,131,'in')]); top=keys(g,[(0,300),(12,300),(22,133,'in')]); m.chain([V(4*math.sin(t*5+g),yb+(top-yb)*t,8-4*t) for t in np.linspace(0,1,6)],[9,7,8,7,8,7],SOUP,'sp','b',gg,2); (g>=6) and m.chain([V(math.sin(a)*13,127+1.4*math.sin(a*4+g),2+math.cos(a)*12) for a in np.linspace(0,6.283,15)],[4.4]*15,SOUP,'sp','ri',gg,2)
    if 8<=g<50:
        for s in((0,) if lump>70 else (-1,1)): x=s*13; mt=JUMP if lump>84 else CAP2; m.ell(V(x*1.16+3*w,lump*1.08,6),np.eye(3),(20 if not s else 13,14,14 if not s else 12),mt,'rbjack' if lump>84 else 'rbpant',('lu',s),None,0)
    if g>=50:
        up_=keys(g,[(50,0),(56,1,'back')]); bl=1. if g//2*2 in(62,64,78) else 0
        for s,S in((-1,'R'),(1,'L')): F=rot(s*14,0,0); an=V(s*13,11.2,4)*1.16; booteye(m,an+F@V(0,2,5)-V(0,14*(1-up_),0),F,keys(g,[(56,(0,0)),(66,(s*-1.,0),'snap'),(74,(0,.9),'snap')]),bl,s,'be%d'%s,1.1)
    im=show(im,m,cam,LV(lw=5.2)); fx=Fx()
    if 50<=g<62: [splash(fx,*cam.pr(V(s*15,38,8))[0],(g-50)/11.,130,12,s+4,up=1.) for s in(-1,1)]
    return grade(lay(im,fx),shake(f,50,6,6,1))
# --- the boots have other plans
def step(k,B=8,seed=0):
    """what the feet do. one drawing holds until the next beat"""
    i=(k//B)%8; t=(k%B)/B; P_=[dict(Ra=(-14,9,0),La=(14,34,18),Lft=(14,-20,0),Rft=(-14,0,0),r=(0,70,0),c=(-14,0,6)),dict(Ra=(-14,9,0),La=(24,9,10),Lft=(40,0,0),Rft=(-14,0,0),r=(4,66,0),c=(10,6,-6)),dict(Ra=(-24,40,14),La=(16,9,0),Rft=(-30,-26,0),Lft=(14,0,0),r=(2,70,0),c=(16,0,-6)),dict(Ra=(-26,9,10),La=(14,9,0),Rft=(-40,0,0),Lft=(14,0,0),r=(-4,66,0),c=(-10,6,6)),dict(Ra=(-12,46,20),La=(12,48,22),Rft=(-20,-30,0),Lft=(20,-30,0),r=(0,98,0),c=(0,-8,0)),dict(Ra=(-46,10,0),La=(46,10,0),Rft=(-80,0,0),Lft=(80,0,0),r=(0,46,0),c=(0,12,0)),dict(Ra=(-10,9,6),La=(10,9,-6),Rft=(24,0,0),Lft=(-24,0,0),r=(0,70,0),c=(20,0,8)),dict(Ra=(-10,9,-6),La=(10,9,6),Rft=(-60,0,0),Lft=(60,0,0),r=(0,68,0),c=(-20,0,-8))]; a,b=P_[(i-1)%8],P_[i]; e=E_('out',min(1,t*2.6)); return {q:tuple(np.array(a[q])+(np.array(b[q])-np.array(a[q]))*e) for q in a}
def bootman(m,g,x=0,z=0,yaw=0,B=8,sackin=1,fc=None,st=None,arm=None):
    s=st or step(g,B); w=math.sin(g*.8); p=dict(root=s['r'],pel=(s['c'][0]*-.5,0,0),che=s['c'],hea=(s['c'][0]*-1.2,-6+4*w,-s['c'][2]*1.4),Ra=s['Ra'],La=s['La'],Rft=s['Rft'],Lft=s['Lft'],Rh=(s['r'][0]-34,s['r'][1]+34+16*w,8),Lh=(s['r'][0]+34,s['r'][1]+34-16*w,8),Rf=(-.7,.6,.2),Lf=(.7,.6,.2),Rk='open',Lk='open',face=fc or (dict(open=1.,wide=1.,pin=1,mouth='schrei',brow=(1.8,1.8)) if (g//(2*B))%2==0 else dict(eyes='zu',mouth='schrei')))
    if arm: p.update(arm)
    q=place(p,x,z,yaw); 
    if 'Rkn' not in p: q['Rkn']=(-.5,.2,1); q['Lkn']=(.5,.2,1)
    rob(m,q); r=V(q['root'])
    for s_,S in((-1,'R'),(1,'L')): a=V(q[S+'a'])+V(0,2.2,0); an=V(r[0]+(a[0]-r[0])*1.16,a[1]*1.16,r[2]+(a[2]-r[2])*1.16); booteye(m,an,rot(*q[S+'ft']),(0,.2),1. if (g//4)%9==0 else 0,s_,'be%d'%s_,1.05)
    return q
@shot3('v4',100)
def v4_(f):
    """they've always wanted to"""
    g=two(f); cam=Cam((30-20*E_('io',f/100.),62,232),(0,72,-10),46,roll=-2); im=vault(cam); m=Mod(); goldpile(m,(-128,0,-130),6,'g1',yaw=8); goldpile(m,(130,0,-130),5,'g2',yaw=-10); q=bootman(m,g,0,0,0,8); r=random.Random(4)
    for i in range(9):                                       # bars jump to the beat
        t=((g+3)%16)/16.; x=(-150+i*36); y=24*math.sin(min(1,t*1.4)*math.pi)*(.5+.5*r.random()); bar(m,(x,y,-96+(i%2)*14),rot(r.uniform(-40,40),0,20*math.sin(t*6+i)),1.,('jb',i))
    im=show(im,m,cam,LV()); fx=Fx()
    if g%8<4: s=step(g); a=s['Ra'] if s['Ra'][1]<12 else s['La']; c=cam.pr(V(a[0]*1.16,2,a[2]+12))[0]; ploing(fx,c[0],c[1],84,8,7,f=g//8)
    return grade(lay(im,fx),shake(f-f%16,f-f%16,3,4,1))
@shot3('v5',46)
def v5_(f):
    """knock knock"""
    g=two(f); cam=Cam((-120,70,60),(10,110,-240),52,roll=-6); im=bgk('v5',bank,cam); m=Mod(); hits=(6,16); a=keys(g,[(0,0),(26,0),(30,104,'snap'),(34,92,'io')]); 
    vdoor(m,a,spin=.4)
    for i,h_ in enumerate(hits):                             # the shape of a boot, from the other side
        if g>=h_ and g<26: k=min(1,(g-h_)/2.); x,y=(-34,96) if i==0 else (32,120); F=rot(0,-90,0); o=V(x,y,-236+7*k); m.ell(o,np.eye(3),(13,20,7*k+.5),KNOB,'vd',('k',i),None,0); m.ell(o+V(0,-24,0),np.eye(3),(10,9,6*k+.5),KNOB,'vd',('h',i),None,0)
    if g>=28: x=keys(g,[(28,-250),(36,-120,'out'),(46,-60,'lin')]); st=dict(Ra=(-14,78,60),La=(14,92,58),Rft=(-6,-84,0),Lft=(6,-84,0),r=(0,86,0),c=(0,-46,0)); bootman(m,g,20,x,0,st=st,fc=dict(open=1.,wide=1.,pin=1,mouth='schrei',brow=(1.8,1.8)),arm=dict(Rh=(-34,120,-30),Lh=(34,120,-30),Rkn=(-.2,1,.2),Lkn=(.2,1,.2),hea=(0,-20,0)))
    im=show(im,m,cam,LB(lw=5.)); fx=Fx(); c=cam.pr(V(0,120,-230))[0]
    for h_ in hits:
        if h_<=g<h_+4: ploing(fx,c[0]+(-80 if h_==6 else 80),c[1],150,11,11)
    if 28<=g<32: star(fx,c[0],c[1],(620,460)[(g-28)//2],seed=2,n=14,cols=(('#ffc04a',1.),('#fffdf0',.6)))
    Puff(0,20,-220,14,24,260,.5,14,seed=330,born=28,c=('#dfe8dc','#8fb0b0')).draw(fx,cam,g); return grade(lay(im,fx),shake(f,6,9,6,1) if f<14 else shake(f,16,11,7,2) if f<27 else shake(f,28,18,10,3))
@shot3('w1',104)
def w1_(f):
    """the boots are very good"""
    g=two(f); cam=Cam((0,64,250),(0,84,-60),52,roll=1.5*math.sin(f*.13)); im=bank(cam) if 0 else bgk('w1',bank,Cam((0,64,250),(0,84,-60),52)); cam=Cam((0,64,250),(0,84,-60),52); m=Mod(); vdoor(m,100); b=abs(math.sin(g*math.pi/16)); 
    for sp,tg,k,x,z,ya in((WOMAN,'wo',1.12,-176,-70,50),(OLDM,'ol',1.05,-128,-120,30),(GIRL,'gi',.8,168,-60,-50),(MAN,'mn',1.05,122,-120,-30)):
        cl=(g%8)<4; w_=6 if cl else 20; folk(m,sp,place(dict(root=(0,72-4*b,0),che=(8*math.sin(g*math.pi/16),2,0),hea=(0,-2,8*math.sin(g*math.pi/16)),Rh=(-w_,100,30),Lh=(w_,100,30),Rf=(.3,.8,.4),Lf=(-.3,.8,.4),Rp=(1,0,0),Lp=(-1,0,0),Rk='open',Lk='open',face=dict(eyes='froh',mouth='grins') if tg in('wo','gi') else dict(open=.6,mouth='smirk')),x,z,ya),tg,k)
    x=keys(g,[(0,-40),(24,-40),(56,70,'io'),(64,70),(96,-10,'io')]); bootman(m,g,x,10,0 if not 28<=g<56 else -80,8); im=show(im,m,cam,LB()); fx=Fx()
    if g%8<4: ploing(fx,*cam.pr(V(x,2,22))[0],90,8,7,f=g//8)
    return grade(lay(im,fx),shake(f-f%16,f-f%16,3,4,1))
def march(k,per=16):
    u=(k%per)/per*4; i=int(u); A=[dict(Ra=(-10,9,20),La=(10,52,26),Rft=(-6,0,0),Lft=(6,-10,0)),dict(Ra=(-10,9,2),La=(10,30,34),Rft=(-6,0,0),Lft=(6,-34,0)),dict(Ra=(-10,52,26),La=(10,9,20),Rft=(-6,-10,0),Lft=(6,0,0)),dict(Ra=(-10,30,34),La=(10,9,2),Rft=(-6,-34,0),Lft=(6,0,0))]; a,b=A[i],A[(i+1)%4]; e=E_('io',u-i); return {q:tuple(np.array(a[q])+(np.array(b[q])-np.array(a[q]))*e) for q in a}
@shot3('w2',84)
def w2_(f):
    """he'd rather not"""
    g=two(f); v=7.2; X=lambda t:-190+t*v if t<26 else -190+26*v+keys(t,[(26,0),(40,10,'io'),(56,16,'io'),(62,40,'in'),(84,190,'lin')]); cam=Cam((40,88,262),(28,92,-200),50,roll=0); im=bgk('w2',lambda c:street(c),Cam((262,88,40),(-300,96,28),50)); m=Mod(); x=X(g); lampx=62; m.cone((lampx,0,-12),(lampx,240,-12),4.4,3.6,BARS,'lp',0,None,0); m.cone((lampx,0,-12),(lampx,26,-12),9,7,BARS,'lp',1,None,0,cap=1.); held=30<=g<60; s=march(g if g<30 or g>=60 else g*2,16); lean=0 if not held else keys(g,[(30,0),(40,-26,'io'),(58,-40,'io')])
    st=dict(s,r=(0,72 if not held else 66,0),c=(0,-14 if not held else lean,0)); 
    if held: hnd=V(-6,104,lampx-x); arm=dict(Rh=(-12,100,lampx-x-2),Lh=(12,108,lampx-x-2),Rf=(.8,.1,.3),Lf=(-.8,.1,.3),Rk='claw',Lk='claw',hea=(0,-10,0)); fc=dict(eyes='zu',mouth='grit',mw=1.2)
    else: arm=dict(Rh=(-20,96,-26),Lh=(20,96,-26),hea=(0,-16,0)); fc=dict(open=1.,wide=1.,mouth='schrei',brow=(1.8,1.6))
    bootman(m,g,x,0,90,st=st,fc=fc,arm=arm)
    for i,(sp,tg,k) in enumerate(((GIRL,'gi',.8),(OLDM,'ol',1.05),(WOMAN,'wo',1.12))):
        xx=-190+g*v*.62-110-i*72; s2=march(g+i*0,16); folk(m,sp,place(dict(root=(0,72,0),che=(8*math.sin(g*.39),-4,0),Ra=s2['Ra'],La=s2['La'],Rh=(-28,104+8*math.sin(g*.8),18),Lh=(28,104-8*math.sin(g*.8),18),Rf=(-.2,1,.2),Lf=(.2,1,.2),Rk='open',Lk='open',face=dict(eyes='froh',mouth='grins')),xx,-34,90),tg,k)
    return grade(show(im,m,cam,LK(lw=4.8)),shake(f,60,6,6,1))
@shot3('c1',108)
def c1_(f):
    """home"""
    g=two(f); cam=Cam((-30,84,250),(0,78,0),46,roll=0); im=bgk('c1',cell,cam); m=Mod(); m.box((60,30,-90),np.eye(3),(60,5,26),2,WOODD,'bk',0,None,0); gate=keys(g,[(0,-230),(34,-230),(40,0,'snap'),(43,-8,'io'),(46,0,'io')])
    sit=E_('io',(g-46)/8.); z=keys(g,[(0,60),(26,-40,'lin')]); 
    if g<46: st=dict(march(g,12),r=(0,72,0),c=(0,-10,0)) if g<28 else dict(Ra=(-14,9,0),La=(14,9,0) if not 32<=g<40 else (30,70,40),Rft=(-14,0,0),Lft=(14,0,0) if not 32<=g<40 else (20,-60,0),r=(0,72,0),c=(0,0,0)); bootman(m,g,keys(g,[(0,-150),(26,50,'lin')]),z,80 if g<26 else 0,st=st,arm=dict(Rh=(-26,84,6),Lh=(26,84,6),Rk='relax',Lk='relax',Rf=(0,-1,.2),Lf=(0,-1,.2)),fc=dict(open=.7,mouth='welle',brow=(1.6,.4)))
    else:
        out=g>=66; p=dict(root=(0,42,-8),pel=(0,-4,0),che=(0,12,0),hea=(0,keys(g,[(46,10),(66,18,'io'),(90,18),(98,2,'io')]),0),Ra=(-16,9,24),La=(16,9,24),Rft=(-10,0,0),Lft=(10,0,0),Rh=(-18,56,18),Lh=(18,56,18),Rf=(.3,-.3,.9),Lf=(-.3,-.3,.9),Rk='relax',Lk='relax',face=keys(g,[(46,dict(open=.3,mouth='welle',brow=(1.4,-.2))),(66,dict(open=1.,mouth='flat',brow=(1.,1.),look=(0,-1.2)),'snap')])); rob(m,place(p,50,-80,0)); 
        for s_ in(-1,1):
            an=V(50+s_*16*1.16,(9+2.2)*1.16,-80+24*1.16)
            if g<66: booteye(m,an,rot(s_*10,0,0),(0,.6),0,s_,'be%d'%s_,1.05)
            elif g<92: u=(g-66)/26.; m.chain([an+V(0,24-8*u,8),an+V(-3*s_,26-10*u,18),an+V(-4*s_,8,24),V(20,2,20+0*s_)*(1-0)],[5*(1-u*.6),4.6*(1-u*.6),5*(1-u*.5),7],SOUP,'sp','o%d'%s_,None,0)
        if g>=68: k=E_('io',(g-68)/22.); soupboy(dict(o=(-34,0,66),hd=tuple(V(-34,16+44*k,70)),pud=18+16*k,R=(keys(g,[(68,20),(92,0,'io')]),0,0),f=g,ra=V(-68,70+6*math.sin(g*.9),78) if g<96 and g>86 else V(-44,64+k*18,88) if g>=96 else None,la=V(2,34,80) if g>86 else None,face=keys(g,[(68,dict(eyes='zu',mouth='voll')),(86,dict(open=.8,mouth='grins',brow=(-1.6,.9)),'snap'),(98,dict(eyes='froh',mouth='grins',rot=1),'snap')])),m)
    for i in range(9): x=-200+i*50+gate; m.cone((x,0,40),(x,190,40),3.4,3.4,BARS,'ga',i,None,0)
    for y in(8,176): m.box((gate,y,40),np.eye(3),(206,4.4,4.4),1,BARS,'ga',('h',y),None,0)
    return grade(show(im,m,cam,look(lw=4.8,pal=NIGHT,rim=((.1,.5,-.85),.64,'#ffb884',.8),g0=7)),shake(f,40,12,8,1) if f<54 else (0,0),vig=.36)
# ================================================================= she tastes
@shot3('h1',132)
def h1_(f):
    """it wants salt"""
    g=two(f); cam=Cam((14,140,212),(4,122,20),39,roll=1); im=bgk('h1',kitchen,cam); m=Mod(); counter(m,34,0,150,86); PO=V(26,86,36); pop=g>=76; kp=1.25; m.cone(PO,PO+V(0,26,0)*kp,21*kp,22*kp,COATB,'pot','b',None,0,cap=2*kp,mat2=SOUP); [m.chain([PO+V(s*21,18,-4)*kp,PO+V(s*27,19,0)*kp,PO+V(s*21,18,4)*kp],[1.8*kp]*3,MOUS,'pot',s,None,0) for s in(-1,1)]
    if not pop:
        hy=keys(g,[(0,0),(60,0),(66,-3,'io'),(74,2,'io')]); fc=keys(g,[(0,dict(open=.7,mouth='flat',brow=(.2,.6),look=(-1.,.4))),(28,dict(open=1.,mouth='o',mw=.7,brow=(.8,1.),look=(-1.,.6)),'snap'),(50,dict(open=.6,mouth='flat',brow=(-.4,.8),look=(-.4,1.)),'io'),(60,dict(eyes='zu',mouth='welle'),'snap'),(70,dict(eyes='zu',mouth='schrei'),'snap')]); gg=m.grp(); m.cone(PO+V(0,30,0),PO+V(0,34+hy,0),22,14,SOUP,'sp','b',gg,4); souphead(m,PO+V(0,48+hy,2),rot(-14,-4 if g<66 else -20,0),.98,fc,'sp',1,g=gg); neckscarf(m,PO+V(0,33,1),np.eye(3),12,'sk',[PO+V(18+i*1.4,31-i*5.4,17+1.2*i) for i in range(8)],n=1)
    else: boy(place(dict(root=(0,66 if g>=82 else 74,0),che=(0,6,0),hea=keys(g,[(76,(0,-14,0)),(82,(0,4,0),'io'),(96,(0,4,0)),(100,(-34,-6,0),'snap'),(118,(-34,-6,0)),(122,(0,12,0),'snap')]),Rh=(-22,92,18),Lh=(22,92,18),Rf=(-.4,-.5,.8),Lf=(.4,-.5,.8),Rk='claw',Lk='claw',legs=0,tin=0,face=keys(g,[(76,dict(eyes='zu',mouth='schrei')),(84,dict(open=.8,mouth='flat',brow=(.4,.8)),'snap'),(100,dict(open=.8,mouth='flat',brow=(.6,1.2),look=(-1.,.4)),'snap'),(118,dict(eyes='zu',mouth='welle'),'snap')])),PO[0],PO[2],0,dy=22),m)
    lp=keys(g,[(0,V(-6,132,52)),(10,V(-8,130,52)),(22,V(-38,137,28),'io'),(34,V(-38,137,28)),(44,V(-60,106,40),'io')]); salt=keys(g,[(44,V(-40,110,34)),(54,V(6,158,40),'io'),(72,V(6,158,40)),(80,V(-34,112,34),'io')]); lidp=keys(g,[(96,V(-60,120,30)),(110,V(18,186,30),'io'),(118,V(27,169,33),'in')]); sm=keys(g,[(0,.5),(30,.5),(36,0),(44,0),(50,.6),(112,.6),(120,1.2,'io')])
    p=GR(root=(-46,98,-6),che=(14,4,0),hea=keys(g,[(0,(24,8,0)),(20,(10,-4,0),'io'),(34,(10,-4,0)),(38,(-10,-8,-6),'snap'),(46,(24,2,0),'snap'),(80,(24,2,0)),(130,(24,4,0))]),face=dict(smile=sm,lens=1)); 
    if g<48: p.update(Rh=tuple(lp+V(-20,2,-10)),Rf=(.8,.1,.3),Rk='fist',Lh=(-24,100,26))
    elif g<96: p.update(Rh=(-66,96,26),Lh=tuple(salt+V(-6,8,-10)),Lf=(.5,-.5,.4),Lk='fist')
    else: p.update(Rh=(-66,96,26),Lh=tuple(lidp+V(-10,12,-6)),Lf=(.5,-.5,.4),Lk='fist')
    gran(p,m); 
    if g<48: ladle(m,lp,(-.9,.3,-.2),.72,full=g<30)
    if 48<=g<84: sh_=rot(0,0,150) if 54<=g<74 else rot(0,0,0); q=salt+V(0,3*math.sin(g*1.6) if 54<=g<74 else 0,0); m.cone(q,q+sh_@V(0,14,0),5,4.2,AWN2,'sl',0,None,0,cap=1.); m.cone(q+sh_@V(0,14,0),q+sh_@V(0,18,0),4.4,3.6,KNOB,'sl',1,None,0,cap=1.2)
    if g>=96: m.cone(lidp,lidp+V(0,5,0),25*1.05,17,COATB,'li',0,None,0,cap=1.6); m.ell(lidp+V(0,9,0),np.eye(3),(5,4,5),MOUS,'li',1,None,0)
    im=show(im,m,cam,klook(g0=6)); fx=Fx(); c=cam.pr(PO+V(0,46,10))[0]; r=random.Random(g)
    if 56<=g<74: [fx.blob([(x+math.cos(a)*3.4,y+math.sin(a)*3.4) for a in np.linspace(0,5,5)],'#ffffff') for x,y in [(c[0]-50+r.uniform(-46,46),c[1]-150+r.uniform(-20,150)) for _ in range(16)]]
    if 76<=g<88: splash(fx,c[0],c[1]+90,(g-76)/12.,330,20,6,up=1.1)
    if 76<=g<80: star(fx,c[0],c[1],(300,200)[(g-76)//2],seed=3,cols=(('#ffc04a',1.),('#fffdf0',.6)))
    if 118<=g<124: ploing(fx,*cam.pr(PO+V(0,74,0))[0],80,9,8)
    fin=grade(lay(im,fx),shake(f,76,9,8,1) if f<92 else shake(f,118,4,5,2),vig=.26)
    if f>=122: fin=(fin*max(0,1-(f-121)/10.)).astype(np.uint8)
    return fin
ORDER3='a1 a2 b1 b2 b3 b4 b5 b6 b7 b8 b9 p1 p2 p3 p4 v1 v2 v3 v4 v5 w1 w2 c1 h1'.split()
for n,fn in list(E3.items()): SH[n]=fn
if __name__=='__main__':
    t=0
    for n in ORDER3: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
