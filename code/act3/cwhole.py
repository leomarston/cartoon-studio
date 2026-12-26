"""a very small black hole somebody couldn't keep"""
from cw1 import *
from cwghost import eyes2,EL,GF0,GHP
import anim
def layer(m,cam,lk):
    """figures only, on glass"""
    z=np.zeros((H,W,3),np.uint8); lk.ground=None; r=anim.comp(z,m,cam,lk); return r[1]
def glass(fn):
    """anything that paints on a picture, lifted off it: painted on black and on white"""
    a=fn(np.zeros((H,W,3),np.float32)); b=fn(np.full((H,W,3),255,np.float32)); a,b=[np.asarray(q,np.float32) for q in(a,b)]; al=np.clip(255-(b-a).mean(-1),0,255); return np.dstack([a,al]).clip(0,255).astype(np.uint8)
def suck(cel,c,t,sw=1.4,Rm=1500.,lag=2.2,r1=6.):
    """towards c it gets long and thin and turns. t: 0 nothing .. 1 all gone. what is nearest goes first"""
    if t<=0: return cel
    r0=np.linspace(0,Rm,420); s=np.clip(t*(1+lag)-lag*r0/Rm,0,1); s=s*s*(3-2*s); rho=r0*(1-s)+r1*s*r0/Rm; rho=np.maximum.accumulate(rho+np.arange(420)*1e-4); g=4; yy,xx=np.mgrid[0:H+g:g,0:W+g:g].astype(np.float32); dx,dy=xx-c[0],yy-c[1]; d=np.sqrt(dx*dx+dy*dy)+1e-3; q=np.interp(d.ravel(),rho,r0,right=0).reshape(d.shape); q=np.where(d>rho[-1],d+(Rm-rho[-1]),q); a=np.arctan2(dy,dx); S_=np.interp(q.ravel(),r0,s).reshape(q.shape); a2=a-sw*S_*(1-np.minimum(1,d/Rm)); mx,my=(c[0]+np.cos(a2)*q).astype(np.float32),(c[1]+np.sin(a2)*q).astype(np.float32); mx=cv2.resize(mx,(mx.shape[1]*g,mx.shape[0]*g),interpolation=cv2.INTER_LINEAR)[g//2:g//2+H,g//2:g//2+W]; my=cv2.resize(my,(my.shape[1]*g,my.shape[0]*g),interpolation=cv2.INTER_LINEAR)[g//2:g//2+H,g//2:g//2+W]
    # near the middle the angle jumps: leave the inside empty, the ball sits there
    return cv2.remap(cel,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,)*cel.shape[2] if cel.ndim==3 else 0)
def lens(im,c,r,k=.55,sw=.5,ext=3.4):
    """the picture bends round it"""
    x0,x1=int(max(0,c[0]-r*ext)),int(min(W,c[0]+r*ext)); y0,y1=int(max(0,c[1]-r*ext)),int(min(H,c[1]+r*ext))
    if x1-x0<8 or y1-y0<8: return im
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); dx,dy=xx-c[0],yy-c[1]; d=np.sqrt(dx*dx+dy*dy)+1e-3; u=np.clip(1-d/(r*ext),0,1); u=u*u*(3-2*u); f=1+k*u*1.6; a=np.arctan2(dy,dx)+sw*u*u; mx,my=c[0]+np.cos(a)*d*f,c[1]+np.sin(a)*d*f; o=im.copy(); o[y0:y1,x0:x1]=cv2.remap(im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return o
RINGC=('#ff8a3a','#ffc25a','#fff0b8')
PF=dict(open=1.,look=(0,0),es=1.,mouth='smile',froh=0,sad=0.,tongue=0,pup=1.,blush=1)
def pup(im,c,r,g=0,face={},tilt=.0,wag=0.,sq=1.,ln=1.,cols=RINGC,ringk=1.,shadow=None,lw=1.,ht=0.):
    """black all through, with a ring of light for a tail. c,r in the picture. tilt: how the ring lies, wag: how hard it wags"""
    fc={**PF,**face}; c=(float(c[0]),float(c[1])); fx=Fx()
    if shadow is not None: fx.poly(ell_(c[0]+r*.2,shadow,r*1.25,r*.24),'#1c1840',110); im=lay(im,fx)
    if ln>0: im=lens(im,c,r,.55*ln,.6*ln)
    im=glow(im,c[0],c[1],r*2.3,cols[0],.34); fx=Fx(); a=tilt+wag*.42*math.sin(g*1.15); w=1/math.sqrt(sq); rx,ry=r*1.72*ringk,r*.40*ringk*(1+.10*math.sin(g*.9)); lk_=6*lw*max(.55,min(1.4,r/110.))
    def ring_a(t0,t1,F):
        for k,(d,cw,cc) in enumerate(((1.,.40,INK9),(1.,.31,cols[0]),(1.02,.19,cols[1]),(1.03,.08,cols[2]))):
            T=np.linspace(t0,t1,46); q=np.stack([np.cos(T)*rx*d,np.sin(T)*ry*d],1); q=np.stack([c[0]+q[:,0]*math.cos(a)-q[:,1]*math.sin(a),c[1]+r*.40*sq+q[:,0]*math.sin(a)+q[:,1]*math.cos(a)],1); wd=r*cw*.62*(1+.12*np.sin(T*5+g*.7))*(.72+.28*np.sin(T)) ; F.ink(q,np.maximum(1.5,wd*.5 if k else wd*.5+lk_*.35),cc)
    ring_a(math.pi,2*math.pi,fx); R9=ell_(c[0],c[1],r*w,r*sq,64); fx.poly(ell_(c[0],c[1],r*w+lk_,r*sq+lk_,64),'#ffb060' if ht>.02 else '#7a5ad8'); fx.poly(R9,lerp9('#0d0a1c','#c8281e',ht)); fx.ink(np.array([(c[0]+math.cos(t)*r*w*.82,c[1]+math.sin(t)*r*sq*.82) for t in np.linspace(3.5,4.5,18)]),np.sin(np.linspace(.05,3.09,18))*r*.035+.4,lerp9('#4a3a86','#ffb080',ht)); im=lay(im,fx); fx=Fx()
    # everything you see of him is his eyes
    lx,ly=fc['look']; es=fc['es']; op=fc['open']; ex,ey=r*.37,r*.20; E=r*.34*es
    for s in(-1,1):
        x,y=c[0]+s*ex*w+lx*r*.10,c[1]-ey*sq-ly*r*.08
        if fc['froh'] or op<=.1:
            q=1 if fc['froh'] else -1; fx.ink(np.array([(x+t*E*.86,y+q*(t*t-.5)*E*.62) for t in np.linspace(-1,1,13)]),np.sin(np.linspace(.35,2.8,13))*r*.052,'#fffdf4'); continue
        top=y-E*1.12*(op*2-1); P_=[(x+math.cos(t)*E,max(y+math.sin(t)*E*1.16,top+s*fc['sad']*math.cos(t)*E*.55)) for t in np.linspace(0,6.283,41)[:-1]]; fx.poly(P_,'#fffdf4'); px,py=x+lx*E*.42,y-ly*E*.42; pr=E*.56*fc['pup']; f2=Fx(); f2.poly(ell_(px,py,pr,pr*1.12,24),'#1a1230'); f2.poly(ell_(px-pr*.32,py-pr*.40,pr*.36,pr*.40),'#ffffff'); f2.poly(ell_(px+pr*.36,py+pr*.42,pr*.17,pr*.17),'#ffd890'); mk=Fx(); mk.poly(P_,'#ffffff'); fx.a[:]=over4(fx.a,(f2.a.astype(np.uint16)*mk.a[...,3:4]//255).astype(np.uint8))
        if fc['blush']: fx.poly(ell_(c[0]+s*r*.66*w,c[1]+r*.16*sq,r*.12,r*.065),'#e8608a',170)
    mx,my=c[0]+lx*r*.10,c[1]+r*.17*sq-ly*r*.07; ms=fc['mouth']; lw9=r*.034
    if ms=='smile': [fx.ink(np.array([(mx+s*r*.085+t*r*.085,my+(1-t*t)*r*.075) for t in np.linspace(-1,1,11)]),np.full(11,lw9),'#fffdf4') for s in(-1,1)]
    elif ms=='open': fx.poly(ell_(mx,my+r*.09,r*.17,r*.17,24),'#fffdf4'); fx.poly(ell_(mx,my+r*.09,r*.135,r*.135,24),'#5a1c4a')
    elif ms=='o': fx.poly(ell_(mx,my+r*.05,r*.09,r*.11,20),'#fffdf4'); fx.poly(ell_(mx,my+r*.05,r*.055,r*.075,20),'#5a1c4a')
    elif ms=='wave': fx.ink(np.array([(mx+t*r*.2,my+r*.05+math.sin(t*7)*r*.03) for t in np.linspace(-1,1,19)]),np.full(19,lw9),'#fffdf4')
    elif ms=='sad': fx.ink(np.array([(mx+t*r*.15,my+r*.10-(1-t*t)*r*.085) for t in np.linspace(-1,1,13)]),np.full(13,lw9),'#fffdf4')
    if fc['tongue']: T=fc['tongue']; fx.blob([(mx-r*.07,my+r*.09),(mx+r*.07,my+r*.09),(mx+r*.085+r*.02*math.sin(g),my+r*(.12+.16*T)),(mx+r*.02*math.sin(g),my+r*(.18+.19*T)),(mx-r*.07+r*.02*math.sin(g),my+r*(.12+.16*T))],'#ff7a96')
    im=lay(im,fx); fx=Fx(); ring_a(0,math.pi,fx); return lay(im,fx)
def lerp9(a,b,t):
    if t<=0: return a
    a,b=[tuple(int(q[i:i+2],16) for i in(1,3,5)) for q in(a,b)]; return '#%02x%02x%02x'%tuple(int(p+(q-p)*t) for p,q in zip(a,b))
def over4(b,c): a=c[...,3:4].astype(np.uint16); return np.minimum(255,c.astype(np.uint16)+b.astype(np.uint16)*(255-a)//255).astype(np.uint8)
def pupw(im,cam,p,R=26,**k):
    """in the world: p where it touches the ground, R its size there"""
    p=V(p); q,_,z=cam.pr(p+V(0,R*1.25,0)); s=cam.pr(p)[0]; return pup(im,q,R*cam.F/float(z),shadow=cam.pr(V(p[0],0,p[2]))[0][1] if k.pop('sh',1) else None,**k)

BOXC,BOXD,SAUCB=252,253,254; BXP={BOXC:('#d8a468','#a87448',None),BOXD:('#a87448','#7c5238',None),SAUCB:('#e2403c','#a02c40',None)}
for P_ in(PALW,PALT): P_.update({**GHP,**BXP})
PALS.update(tint({**GHP,**BXP},(.90,.90,1.02),(.84,.84,1.02)))
from cwghost import ghost,WHT,ROS,DTY,SHT,scarf,SCW,SCWB
def boxk(m,o,R=None,k=1.,op=0.,tag='bx',lid=1):
    """air holes, a ribbon. somebody meant well"""
    R=np.eye(3) if R is None else R; o=V(o); f=lambda x,y,z:o+R@(V(x,y,z)*k); a,b,h=30,25,20
    [m.box(f(s*a,h,0),R,(2*k,h*k,b*k),1*k,BOXC,tag,('x',s),None,0) for s in(-1,1)]; [m.box(f(0,h,s*b),R,(a*k,h*k,2*k),1*k,BOXC,tag,('z',s),None,0) for s in(-1,1)]; m.box(f(0,2,0),R,(a*k,2*k,b*k),1*k,BOXD,tag,'b',None,0)
    [m.cone(f(x,h+4,b+1.4),f(x,h+4,b+2.6),3.6*k,3.6*k,PUPL,tag,('o',x),None,0) for x in(-15,15)]; m.box(f(0,h,b+1.5),R,(3.4*k,h*k,1.2*k),.8*k,BRSR,tag,'rb',None,0)
    if lid:
        for s in(-1,1): an=op*(118 if s<0 else 132); Q=R@rot(0,0,-s*an); m.box(f(s*a,2*h+1,0)+Q@V(-s*a*.5,0,0)*k,Q,(a*.5*k,1.3*k,b*k),.8*k,BOXC,tag,('l',s),None,0)
    return f
def bottle(m,o,R=None,k=1.,tag='hs'): R=np.eye(3) if R is None else R; o=V(o); f=lambda y:o+R@V(0,y,0)*k; m.cone(f(0),f(16),6*k,6*k,SAUCB,tag,'b',None,0,cap=1.4*k); m.cone(f(16),f(22),5*k,2.4*k,SAUCB,tag,'n',None,0); m.cone(f(22),f(29),2.8*k,1.6*k,BOOT,tag,'c',None,0,cap=.6*k); m.box(f(8)+R@V(0,0,5.4)*k,R,(3.6*k,4*k,1.2*k),.8*k,EYEW,tag,'l',None,0); m.cone(f(5)+R@V(-1.6,0,6.6)*k,f(11)+R@V(1.6,0,6.6)*k,1.7*k,.5*k,BRSR,tag,'p',None,0)
def bowl(m,o,k=1.,full=1,tag='bw'): o=V(o); m.cone(o,o+V(0,10,0)*k,17*k,13*k,BRSB,tag,'b',None,0,cap=1.4*k,mat2=BRSB); m.box(o+V(0,5,15.4)*k,rot(0,-12,0),(5*k,1.1*k,.8*k),.6*k,EYEW,tag,'k',None,0); [m.ell(o+V(s*5.4,5+t*1.6,15.4)*k,np.eye(3),(1.9*k,1.9*k,1.3*k),EYEW,tag,('k',s,t),None,0) for s in(-1,1) for t in(-1,1)]; [m.chain([o+V(math.cos(a+i*1.3)*r,10.5+i*.7,math.sin(a+i*1.3)*r*.9)*k for a in np.linspace(0,5.4,10)],[1.5*k]*10,STAR9,tag+'n',i,None,0) for i,r in enumerate((9,6.4,3.6))] if full else None
def gone(im,cam,build,c,t,sw=1.5,Rm=1300.,lk=None,lag=2.2):
    """whoever build(m) puts there, on its way in"""
    m=Mod(); build(m); return over(im,suck(layer(m,cam,lk or LO(lw=4.6)),c,t,sw,Rm,lag))
def moon9(im,x,y,r,fc={},rot_=0.):
    q={**dict(open=1.,look=(0,0),mouth='line'),**fc}; im=planet(im,x,y,r,('#efe6d2','#ddd0c4','#f8f0de','#b8a8bc'),seed=4) if r>12 else im; fx=Fx()
    for s in(-1,1):
        ex,ey=x+s*r*.27+q['look'][0]*r*.05,y-r*.10-q['look'][1]*r*.05
        if q['open']<.15: fx.ink(np.array([(ex-r*.12,ey),(ex,ey+r*.05),(ex+r*.12,ey)]),max(1.5,r*.045),INK9)
        else: fx.poly(ell_(ex,ey,r*.165,r*.19),INK9); fx.poly(ell_(ex,ey,r*.135,r*.16),'#fbf7ec'); fx.poly(ell_(ex+q['look'][0]*r*.06,ey-q['look'][1]*r*.06,r*.06,r*.07),'#241a2c')
    if q['mouth']=='o': fx.poly(ell_(x,y+r*.30,r*.09,r*.11),INK9)
    elif q['mouth']=='wave': fx.ink(np.array([(x+t*r*.22,y+r*.30+math.sin(t*7)*r*.035) for t in np.linspace(-1,1,17)]),max(1.5,r*.042),INK9)
    else: fx.ink(np.array([(x-r*.14,y+r*.27),(x,y+r*.31),(x+r*.14,y+r*.27)]),max(1.5,r*.045),INK9)
    return lay(im,fx)
