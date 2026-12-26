"""what drives in, and what it's washed with"""
from cwcast import *
def roller(m,x,z,g=0,h=190,r=34,c=(BRSR,BRST),tag='ro',sp=1.):
    """hanging strips round a pole"""
    m.cone((x,4,z),(x,h+20,z),5,5,CHR9,tag,'p',None,0); m.cone((x,h+4,z),(x,h+12,z),r*.8,r*.8,CHR9,tag,'t',None,0,cap=1.)
    for i in range(9): a=i/9*6.283+g*.5*sp; b=.18*sp; m.box((x+math.sin(a)*r*.62,h/2+4,z+math.cos(a)*r*.62),rot(math.degrees(a)),(9.5,h/2-6,r*.36),3.,c[i%2],tag,'s%d'%i,None,0)
def hrol(m,y,z,g=0,w=128,r=30,c=(BRSB,TOWW),tag='hr'):
    m.cone((-w-14,y,z),(w+14,y,z),5,5,CHR9,tag,'p',None,0)
    for i in range(9): a=i/9*6.283+g*.5; m.box((0,y+math.cos(a)*r*.62,z+math.sin(a)*r*.62),rot(0,math.degrees(a),0),(w,r*.36,9.5),3.,c[i%2],tag,'s%d'%i,None,0)
def tort(m,o,R=None,k=1.,poof=0.,face={},tag='to'):
    """the customer"""
    R=np.eye(3) if R is None else R; o=V(o); f=lambda x,y,z:o+R@(V(x,y,z)*k); m.cone(f(0,-22,-3),f(0,-2,0),5*k,5*k,SKNL,tag+'neck2','n',None,0); g=m.grp(); pr=[m.ell(f(0,6,0),R,(10*k,10*k,10*k),SKNL,tag+'h','h',g,0),m.ell(f(0,2,7),R,(7.4*k,5.6*k,6.4*k),SKNL,tag+'h','h',g,3*k)]; r=random.Random(2); p=1+poof*1.5
    gh=m.grp(); [m.ell(f(x*p,14+(y+2)*p*.8-2,z*p-2),R,(s*k*(1+.55*poof),)*3,HAIRL,tag+'hr','c',gh,1.6*k) for x,y,z,s in((-9,0,0,6),(9,0,0,6),(-5,6,2,6.4),(5,6,2,6.4),(0,8,-3,7),(-8,-3,-6,6.4),(8,-3,-6,6.4),(0,2,-9,8))]
    for s in(-1,1): c=f(s*5.2,7.4,10.4); ring(m,c,R[:,2],4.6*k,.8*k,PUPL,tag+'gl',('r',s),14); m.ell(f(s*5.2,7.4,9.),R,(4.2*k,4.2*k,1.6*k),EYEW,tag+'gl',('w',s),None,0); m.ell(f(s*5.2+face.get('look',(0,0))[0]*1.8,7.4+face.get('look',(0,0))[1]*1.8,10.6),R,(1.5*k,1.7*k,1.*k),PUPL,tag+'gl',('p',s),None,0)
    m.decals.append(dict(o=f(0,2,0),R=R,prims=pr,draw=lambda K:K.line([(-4,-1.4+face.get('smile',.6)),(0,-2.4),(4,-1.4+face.get('smile',.6))],.6),obj=tag+'h',mats=[SKNL],far=30*k,sc=k)); return m
def beetle(m,x,z,yaw=0,k=1.,g=0,bob=0.,sq=1.,driver=1,tag='bt',blink=0,face={},poof=0.,dirt=0.):
    """a very small, very old car"""
    R=rot(yaw); T=V(x,0,z); f=lambda a,b,c:T+R@(V(a,b*sq+bob,c)*k); g1_=m.grp(); m.ell(f(0,34,0),R,(40*k,23*k*sq,76*k),CARY,tag,'b',g1_,0); m.box(f(0,28,0),R,(39*k,12*k*sq,66*k),11*k,CARY,tag,'b',g1_,6*k); m.box(f(0,19,0),R,(43*k,3.4*k,80*k),3*k,CHR9,tag,'bm',None,0)
    m.box(f(0,47,-20),R,(29*k,14*k,34*k),6*k,PUPL,tag,'b',g1_,0,op=1); m.box(f(0,41,-44),R,(30*k,12*k*sq,8*k),6*k,BRSR,tag+'se','s',None,0); m.chain([f(math.cos(t)*33,51,-20-math.sin(t)*38) for t in np.linspace(0,3.1416,13)],[3.4*k]*13,CHR9,tag+'rim','r',None,0)
    Rw=R@rot(0,-24,0); wc=f(0,64,22); [m.cone(wc+Rw@V(s_*30,-15,0)*k,wc+Rw@V(s_*25,13,0)*k,2.*k,2.*k,CHR9,tag+'ws',('v',s_),None,0) for s_ in(-1,1)]; m.cone(wc+Rw@V(-25,13,0)*k,wc+Rw@V(25,13,0)*k,2.*k,2.*k,CHR9,tag+'ws','h',None,0)
    m.cone(f(-13,52,6),f(-13,50,8),9*k,9*k,PUPL,tag+'wh','w',None,0,cap=1.4*k)
    for s in(-1,1):
        for q in(-1,1):
            c=f(s*37,17-bob*.8/k if k else 17,q*46); ax=R[:,0]*s; m.cone(c-ax*7*k,c+ax*7*k,17.5*k,17.5*k,PUPL,tag+'w%d%d'%(s,q),'t',None,0,cap=3*k); m.cone(c+ax*6*k,c+ax*9*k,9.6*k,9.6*k,CHR9,tag+'w%d%d'%(s,q),'h',None,0,cap=1.4*k); g2=m.grp(); m.ell(f(s*35,30,q*46),R,(13*k,15*k*sq,26*k),CARYD,tag,('fd',s,q),None,0)
        m.ell(f(s*25,36,68),R,(9.6*k,9.6*k,8*k),EYEW,tag,('l',s),None,0); m.ell(f(s*34,26,72),R,(4*k,3*k,4*k),(BRSR if not blink else STAR9),tag,('i',s),None,0)
    if driver: tort(m,f(-13,76+bob,-14),R,1.12*k,poof,face,tag+'dr')
    if dirt>0: r=random.Random(4); [m.ell(f(r.uniform(-34,34),r.uniform(26,60)*1.,r.uniform(-60,66)),R,(r.uniform(5,11)*k*dirt,)*3,DIRT,tag+'di','d',None,0) for _ in range(12)]
    return f
CFACE=dict(open=1.,look=(0,0),brow=0.,blush=1,mouth='line')
def comet(m,o,k=1.,R=None,dirt=1.,face={},sq=1.,seed=3,tag='co',spk=0.,n=52):
    """as old as the sun, and shy"""
    R=np.eye(3) if R is None else R; o=V(o); w=1/math.sqrt(sq); fc={**CFACE,**face}; f=lambda x,y,z:o+R@(V(x*w,y*sq,z*w)*k); g=m.grp(); m.ell(f(0,0,0),R,(88*k*w,86*k*sq,86*k*w),ICE1,tag,'b',g,0); r=random.Random(seed)
    for i in range(16): v=nz(V(r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,.75))); m.ell(f(*(v*70)),R,(30*k,28*k,30*k),ICE1,tag,'b',g,9*k)
    [m.ell(f(*(nz(V(*q))*78)),R@rot(0,0,a),(s*k,s*.6*k,s*k),ICE2,tag,('s',i),None,0) for i,(q,s,a) in enumerate((((-.6,.75,.45),17,30),((-.3,.92,.3),9,20),((.7,-.5,.5),12,30)))] if dirt<.55 else None
    r=random.Random(seed+1); P_=[]
    for i in range(n):
        v=nz(V(r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))); s=r.uniform(26,42)
        if v[2]>.50 and abs(v[0])<.70 and -.46<v[1]<.52: s*=.26
        P_.append((v,s))
    gd=m.grp()
    for i,(v,s) in enumerate(P_):
        if i/n<dirt: q=min(1,(dirt-i/n)*n); m.ell(f(*(v*80)),R,(s*k*q,s*.9*k*q,s*k*q),DIRT if i%4 else DIRTD,tag+'d','d' if i%4 else ('e',i),gd if i%4 else None,7*k)
    op=fc['open']; lx,ly=fc['look']
    for s in(-1,1):
        e=f(s*27,8,80); r_=17*k*fc.get('es',1.)
        if fc.get('froh'): m.chain([e+R@V(x,8-x*x*.052,6-abs(x)*.1)*k for x in np.linspace(-14,14,11)],[2.3*k]*11,PUPL,tag+'e%d'%s,'f',None,0); (m.ell(f(s*52,-12,64),R,(10*k,6*k,6*k),PINK9,tag+'bl',s,None,0) if dirt<.6 else None); continue
        m.ell(e,R,(r_,r_*1.12,r_*.8),EYEW if op>.1 else ICE1,tag+'e%d'%s,'w',None,0); d=nz(R@V(lx*.7,ly*.7,1.))
        if op>.1: m.ell(e+d*(r_*.66),R,(7.2*k*fc.get('pup',1.),8.4*k*fc.get('pup',1.),4.4*k),PUPL,tag+'e%d'%s,'p',None,0); m.ell(e+d*(r_*.66)+R@V(-2.4,3.6,4.2)*k,R,(2.2*k,2.4*k,1.4*k),EYEW,tag+'e%d'%s,'g',None,0); (m.ell(e+R@V(0,r_*(.5+op*1.1),0),R,(r_*1.16,r_*1.1,r_*1.0),ICE1 if dirt<.5 else DIRT,tag+'l%d'%s,'l',None,0) if op<.95 else None)
        if fc['blush'] and dirt<.6: m.ell(f(s*52,-12,64),R,(10*k,6*k,6*k),PINK9,tag+'bl',s,None,0)
    mo=f(0,-16,86)
    if fc['mouth']=='o': m.ell(f(0,-18,88),R,(6*k,7.4*k,4*k),PUPL,tag+'mo','o',None,0)
    elif fc['mouth']=='lach': g5=m.grp(); m.ell(f(0,-16,86),R,(17*k,14*k,7*k),PUPL,tag+'mo','o',g5,0); m.box(f(0,-1,86),R,(30*k,13*k,20*k),1,-1,tag+'mo','o',g5,0,op=1)
    else: b=fc.get('smile',.4); m.chain([f(x,-18+b*x*x*.040,88-abs(x)*.12) for x in np.linspace(-12,12,13)],[1.7*k]*13,PUPL,tag+'mo','l',None,0)
    return dict(f=f,mouth=mo)
TAILC=('#bff2ff','#e8fdff','#8fd0f4','#ffffff','#c8b8ff')
def tail(fx,p0,ang,L,W0,g,n=11,seed=2,spread=.5,al=255,curl=.10):
    """the tail: long flat brush strokes that wave"""
    r=random.Random(seed); ca,sa=math.cos(ang),math.sin(ang)
    for i in range(n):
        u=(i+.5)/n*2-1; l=L*r.uniform(.6,1.05)*(1-.35*abs(u)); t=np.linspace(0,1,26); off=u*W0*(.62+spread*t*1.2)+np.sin(t*5.5-g*.32+i*1.3)*L*curl*t; x=p0[0]+ca*t*l-sa*off; y=p0[1]+sa*t*l+ca*off; w=W0*.40*r.uniform(.7,1.2)*(1-t)**.75*(.55+.45*np.sin(np.minimum(1,t*6)*math.pi/2))+.5; fx.ink(np.stack([x,y],1),w,TAILC[i%5],al)

def bucket(m,o,k=1.,up=0,c=BRSB,tag='bu'): o=V(o); (m.cone(o,o+V(0,26,0)*k,17*k,13*k,c,tag,'b',None,0,cap=1.2*k),m.cone(o+V(0,2,0)*k,o+V(0,5,0)*k,18*k,18*k,c,tag,'r',None,0,cap=1*k)) if not up else (m.cone(o,o+V(0,26,0)*k,13*k,17*k,c,tag,'b',None,0,cap=1.2*k,mat2=EYEW),m.cone(o+V(0,22,0)*k,o+V(0,25,0)*k,18*k,18*k,c,tag,'r',None,0,cap=1*k,mat2=EYEW))
def stick(m,a,b,r=1.6,c=CARYD,tag='sk',r2=None): m.cone(V(a),V(b),r,r2 or r,c,tag,'s',None,0)
def broom(m,top,foot,tag='brm'): top,foot=V(top),V(foot); u=nz(foot-top); stick(m,top,foot,1.7,CARYD,tag); m.cone(foot-u*2,foot+u*17,5,12,SPNG_,tag,'h',None,0,1.3,.6,(0,0,1)); m.cone(foot-u*3,foot+u*2,5.6,6.2,BRSR,tag,'r',None,0,1.3,.7,(0,0,1))
def sponge(m,o,R,k=1.,burnt=0,tag='sp'): m.box(V(o),R,(13*k,6*k,8*k),3*k,SPNG_ if not burnt else PUPL,tag,'s',None,0); m.box(V(o)+R@V(0,-4.6,0)*k,R,(13.2*k,2.4*k,8.2*k),1.6*k,SPNH if not burnt else FURN,tag,'h',None,0)
def jar(m,o,k=1.,n=0,star=0,tag='jr'):
    o=V(o); m.cone(o,o+V(0,30,0)*k,13*k,13*k,GLAS,tag,'g',None,0,cap=3*k,mat2=EYEW); m.cone(o+V(0,30,0)*k,o+V(0,33,0)*k,14*k,14*k,CHR9,tag,'r',None,0,cap=1*k,mat2=EYEW); [m.cone(o+V((i*7)%15-7,4+i*2.2,12.5-abs((i*7)%15-7)*.5)*k,o+V((i*7)%15-7,4+i*2.2,14.2-abs((i*7)%15-7)*.5)*k,3.4*k,3.4*k,STAR9,tag,('c',i),None,0,cap=.5*k) for i in range(n)]
def cupn(m,o,k=1.,tag='cu',c=BRSR): o=V(o); m.cone(o,o+V(0,15,0)*k,5.6*k,8*k,c,tag,'c',None,0,cap=1*k,mat2=TOWW); m.cone(o+V(0,6,0)*k,o+V(0,10,0)*k,6.9*k,7.4*k,TOWW,tag,'b',None,0,cap=.4*k)
def starp(m,o,R=None,k=1.,tag='st',c=STAR9):
    R=np.eye(3) if R is None else R; o=V(o); g=m.grp(); [m.cone(o,o+R@V(math.sin(i*1.2566)*17,math.cos(i*1.2566)*17,0)*k,8*k,2.2*k,c,tag,'s',g,3*k,1,.62,R[:,2]) for i in range(5)]; [m.ell(o+R@V(s*3.6,1.4,5.6)*k,R,(1.3*k,2*k,1*k),PUPL,tag,('e',s),None,0) for s in(-1,1)]
