"""OVERDUE: she works nights in the library. he is the library's cat"""
from cw1 import *
import boy as BOY
from boy import boy,lock,face,ik,HANDS,D as BD
HRG,HRGD,CDG,CDGD,BLS,SKT,SKTD,TG1,TG2,BTS,BTSD,WHL,BRSS,INKR,CATB,CATW,CATN=15,16,17,18,19,40,41,42,43,44,45,46,47,48,49,50,51
ODP={HRG:('#d2602c','#8c2f33','#f0925a'),HRGD:('#a8432c','#6e2434',None),CDG:('#e6b04a','#a8703c',None),CDGD:('#c98a34','#8a5236',None),BLS:('#f6efe2','#b9a9c0',None),SKT:('#3c5488','#26305e',None),SKTD:('#2c3f6c','#1c244a',None),TG1:('#f3e6cc','#b39ab0',None),TG2:('#3f9a94','#28607a',None),BTS:('#8a4a34','#54283a',None),BTSD:('#5a3034','#361a2c',None),WHL:('#e2504e','#96284a',None),BRSS:('#e8b84a','#a8703a','#fff0b0'),INKR:('#c8343c','#82203c',None),CATB:('#3a3448','#231e34',None),CATW:('#f2ece4','#b3a5bc',None),CATN:('#e08a92','#a85068',None)}
PALO={**PAL,**CWP,**ODP}; PALN=tint(PALO,(.94,.90,1.0),(.84,.80,1.0)); PALG=tint(PALO,(1.04,.98,.86),(.92,.80,.86))
def LL(**k): return Look(**{**dict(pal=PALN,lw=4.6,light=(-.45,.8,.45),thr=.02,rim=None,ground=0.,ink=INK9),**k})
def ghair(m,h,Rh,lag,ob):
    g=m.grp(); m.ell(h(0,2.4,-1.6),Rh,(12.9,12.4,12.8),HRG,ob('hair'),'cap',g,0); m.box(h(0,-10.2,9.8),Rh,(13,13.2,11.5),5,-1,ob('hair'),'cap',g,2.0,op=1)
    L=[((-3,11,6),(-12,9.5,13),(-11.6,-3.5,10.6),3.9),((-1,12,6),(-5,10,17),(-7.4,.6,13.6),3.7),((1.5,12,6),(5.5,10.5,16.5),(8.4,1.4,13.0),3.9),((3,11,5),(13,9,12),(13.0,-4,8.8),3.9),((-10.5,6,0),(-15.5,2,4),(-12.6,-12,5.4),3.1),((10.5,6,0),(15.5,2,4),(12.8,-12,5.4),3.1)]
    for i,(a,b,t,r0) in enumerate(L): lock(m,m.grp(),[h(*a),h(*b),h(*t)],r0,ob('hair'),i,Rh@lag*.4,mat=HRG)
    lock(m,m.grp(),[h(0,13,-2),h(3,19,0),h(9,18.4,3)],1.5,ob('hair'),'x',Rh@lag*.6,mat=HRG)
def gface(K,f):
    face(K,{'iris':('#7fbf62','#3f7a44','#1f4a34'),**f})
    for s in(-1,1): [K.fill([(s*x+math.cos(a)*.42,y+math.sin(a)*.42) for a in np.linspace(0,6.283,8)[:-1]],'#b8603c') for x,y in((3.2,-8.2),(4.9,-9.2),(6.4,-8.1))]
    if f.get('dust'):
        for s in(-1,1): K.fill([(s*5.1+math.cos(a)*5.2,-3.6+math.sin(a)*4.8) for a in np.linspace(0,6.283,21)[:-1]],'#cfc6c4'); (K.fill([(s*5.1+math.cos(a)*3.0,-3.6+math.sin(a)*2.9) for a in np.linspace(0,6.283,17)[:-1]],'#f6f1ea'),K.fill([(s*5.1+math.cos(a)*1.6,-3.4+math.sin(a)*1.7) for a in np.linspace(0,6.283,13)[:-1]],'#2f6a44')) if f['dust']==2 else None
    if f.get('mark'): K.fill([(-5.6,8.2,1),(5.6,8.2,1),(5.6,3.0,1),(-5.6,3.0,1)],'#d8343c'); K.fill([(-4.8,7.4,1),(4.8,7.4,1),(4.8,3.8,1),(-4.8,3.8,1)],'#c4845a'); [K.fill([(x-.8,6.8,1),(x+.8,6.8,1),(x+.8,4.4,1),(x-.8,4.4,1)],'#d8343c') for x in(-3.2,-1.1,1.1,3.2)]
    for s in(-1,1): K.line([(s*5.1+math.cos(a)*5.3,-3.6+math.sin(a)*4.9) for a in np.linspace(0,6.283,33)],.72,taper=False,c='#5a2a22')
    K.line([(-.6,-3.0),(0,-2.6),(.6,-3.0)],.7,taper=False,c='#5a2a22')
def gfront(K):
    K.fill([(-5.2,14,1),(5.2,14,1),(5.6,4),(4.2,-6),(3.4,-20,1),(-3.4,-20,1),(-4.2,-6),(-5.6,4)],'#f4ece0')
    for s in(-1,1): K.fill([(s*.4,12.4,1),(s*4.8,14.6),(s*8.8,12.2),(s*8.2,8.2),(s*4.2,7.4),(s*.6,10)],'#fbf6ec'); K.line([(s*.4,12.4),(s*.6,10),(s*4.2,7.4),(s*8.2,8.2),(s*8.8,12.2)],.42); K.line([(s*5.4,13),(s*5.7,4),(s*4.3,-6),(s*3.5,-20)],.55,taper=False)
    for s in(-1,1): K.fill([(0,9.8,1),(s*4.4,11.6),(s*5.4,8.8),(s*4.2,6.6),(0,8.8,1)],'#c8343c'); K.line([(0,9.8),(s*4.4,11.6),(s*5.4,8.8),(s*4.2,6.6),(0,8.8)],.42)
    K.fill([(-1.1,10.2),(1.1,10.2),(1.1,8.2),(-1.1,8.2)],'#a82834'); [K.fill([(6.6+math.cos(a)*.9,y+math.sin(a)*.9) for a in np.linspace(0,6.283,9)[:-1]],'#8a5236') for y in(1,-6,-13)]
def braid(m,P_,k=1.,tag='brd'):
    """P_: a line, thick at the start"""
    P_=np.array(P_,float); t=np.linspace(0,len(P_)-1,12); Q=np.stack([g1(np.interp(t,range(len(P_)),P_[:,q]),1.,False) for q in range(3)],1); n=len(Q); m.ell(Q[0],np.eye(3),(4.6*k,)*3,HRG,tag,'st',None,0)
    for i in range(n-2):
        u=nz(Q[i+1]-Q[i]); sd=nz(np.cross(u,(0,.2,1))); r=(5.4-2.0*i/(n-1))*k; s=1 if i%2 else -1; F=frame(nz(u+sd*s*.55),np.cross(u,sd)); m.ell(Q[i]+sd*s*r*.42,F,(r*.86,r*1.18,r*.82),HRG,tag,i,None,0)
    u=nz(Q[-2]-Q[-3]); m.cone(Q[-3]-u*.6,Q[-3]+u*2.2,3.4*k,3.4*k,INKR,tag+'r','b',None,0,cap=.8); g=m.grp(); m.chain([Q[-3]+u*1.6,Q[-2]+u*1.5,Q[-1]+u*2],[2.4*k,4.2*k,.5*k],HRG,tag,'e',g,0)
def gextra(m,d):
    c,r,h,Rc,Rp,q,ob=d['c'],d['r'],d['h'],d['Rc'],d['Rp'],d['q'],d['ob']
    g=m.grp(); lagk=V(q.get('sk',(0,0,0))); a=r(0,6,0); b=r(0,-17,0)+lagk; m.ell(r(0,0,0),Rp,(10.2,8,8.4),SKT,ob('sk'),'p',g,0); i=m.cone(a,b,10.4,18.5+q.get('skw',0),SKT,ob('sk'),'s',g,2,1,.84,Rp[:,2],cap=1.4,mat2=SKTD)
    n=8; [m.mark(i,[(.42,an),(.72,an+3),(.98,an+2)],.9) for an in np.linspace(-150,150,n)]
    for s,S in((-1,'R'),(1,'L')):
        hp_=r(s*5.4,-4,0); an=V(q[S+'a']); kn=ik(hp_,an,34,33,Rp@V(q[S+'kn'])); g=m.grp(); N_=5
        for j in range(N_): p0,p1=hp_+(kn-hp_)*j/N_,hp_+(kn-hp_)*(j+1)/N_; m.cone(p0,p1,6.4-1.5*j/N_,6.4-1.5*(j+1)/N_,(TG1,TG2)[j%2],ob('lg'+S),('t',j),g,.3)
        e=kn+(an-kn)*.80; g=m.grp()
        for j in range(N_): p0,p1=kn+(e-kn)*j/N_,kn+(e-kn)*(j+1)/N_; bl=math.sin((j+.5)/N_*3.0)*1.1; m.cone(p0,p1,4.9-1.0*j/N_+bl*.6,4.9-1.0*(j+1)/N_+math.sin((j+1.5)/N_*3.0)*.6,(TG2,TG1)[j%2],ob('lg'+S),('s',j),g,.3)
        F=rot(*q[S+'ft']); f=lambda x,y,z:an+F@V(x,y,z); o=ob('sh'+S); g=m.grp(); m.cone(f(0,-1.5,-2),f(0,11.5,-2.4),5.2,5.8,BTS,o,'u',g,0,cap=1.6,mat2=BTSD); m.cone(f(0,-2.2,-2.5),f(0,-2.8,9.5),5.3,4.9,BTS,o,'u',g,1.6); m.ell(f(0,-2.6,11),F,(5.2,4.2,5.0),BTSD,o,'t',None,0); m.box(f(0,-7.6,4),F,(4.6,1.3,13),1.,BRSS,o,'p',None,0)
        [m.world([f(x,3.0+j*3.0-abs(x)*.1,3.2-j*1.7+.3) for x in np.linspace(-2.6,2.6,8)],1.1,2) for j in range(3)]
        for z in(-5,13):
            for x in(-3.9,3.9): m.cone(f(x-1.5*np.sign(x),-11.6,z),f(x+1.5*np.sign(x),-11.6,z),4.6,4.6,WHL,o,('w',z,x),None,0,cap=1.)
    B=([h(0,-7,-12.5)]+[h(0,-7,-12.5)+V(v) for v in q['brv']]) if q.get('brv') else q.get('brd') or [h(0,-7,-12.5),c(-2,9,-14),c(-5,-2,-17),c(-8,-13,-17.5),c(-10,-23,-15)]; braid(m,B)
    if q.get('bag',1):                                       # the satchel, and what is on its cord
        T_=Rp@rot(74,0,-6); o_=r(17.5,-3,1)+V(q.get('bagl',(0,0,0))); m.box(o_,T_,(11,9.4,4.2),1.6,BTS,ob('bag'),'b',None,0); m.box(o_+T_@V(0,2.8,3.0),T_,(11.4,6.6,2.0),1.2,BTSD,ob('bag'),'f',None,0); m.box(o_+T_@V(0,-3.8,5.2),T_,(1.6,2.2,.8),.5,BRSS,ob('bag'),'c',None,0)
        P0=[c(-9.4,12.6,3),c(-3,5,10.4),c(5,-5,11.6),c(11,-13,9),o_+T_@V(-8,8,0)]; t=np.linspace(0,4,17); PP=np.stack([g1(np.interp(t,range(5),[v[k] for v in P0]),1.,False) for k in range(3)],1); gg=m.grp(); [m.cone(PP[i],PP[i+1],1.6,1.6,BTSD,ob('strp'),0,gg,0,1,.5,PP[i]-c(0,0,0)) for i in range(16)]
def stampv(m,o,R,k=1.,tag='stm'):
    """the date stamp. rubber down (-y), brass numbers, a wooden knob"""
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k; m.box(f(0,1.2,0),R,(6.4*k,1.2*k,4.4*k),.5*k,INKR,tag,'r',None,0); m.box(f(0,4.4,0),R,(6.8*k,2.2*k,4.8*k),1*k,BRSS,tag,'b',None,0); [m.cone(f(-3+i*2,7.2,-4.2),f(-3+i*2,7.2,4.2),2.0*k,2.0*k,BLS if i%2 else BRSS,tag,('w',i),None,0,cap=.4*k) for i in range(4)]; m.cone(f(0,8.6,0),f(0,14,0),2.2*k,1.7*k,BTS,tag,'h',None,0); m.ell(f(0,17,0),R,(4.4*k,4.*k,4.4*k),BTS,tag,'k',None,0)
SPG=dict(hair=ghair,facefn=gface,front=gfront,extra=gextra,noscarf=1,hs=1.24,mats={3:CDG})
GMAP=None
def girl(p={},m=None,tag=''):
    q={**dict(legs=0,tin=0,Ra=(-7,16,0),La=(7,16,0),root=(0,83,0),Rh=(-24,79,4),Lh=(24,79,4),Rft=(-10,0,0),Lft=(10,0,0)),**p}; m=m or Mod(); i0=m.snap(); q['neck']=tuple(V(q.get('neck',(0,0,0)))+V(0,-1.5,0)); r=boy(q,m,tag,SPG); mp={BOY.JACK:CDG,BOY.TRIM:CDGD,BOY.DARK:BTSD,BOY.GLOVE:SKIN}
    for c in m.P[i0[0]:]: c.mat=mp.get(c.mat,c.mat); c.mat2=mp.get(c.mat2,c.mat2)
    for d in m.decals[i0[1]:]: d['mats']=[mp.get(x,x) for x in d['mats']]
    return m
def gplace(p,x=0,z=0,yaw=0):
    q={**dict(root=(0,83,0),Ra=(-7,16,0),La=(7,16,0),Rh=(-24,79,4),Lh=(24,79,4),Rft=(-10,0,0),Lft=(10,0,0),pel=(0,0,0),che=(0,0,0),hea=(0,0,0)),**p}; R=rot(yaw); T=V(x,0,z)
    for k in('root','Rh','Lh','Ra','La'): q[k]=tuple(R@V(q[k])+T)
    for k in('Rf','Rp','Lf','Lp','Rel','Lel','Rkn','Lkn','sk','bagl'):
        if k in q: q[k]=tuple(R@V(q[k]))
    if q.get('brd'): q['brd']=[R@V(v)+T for v in q['brd']]
    if q.get('brv'): q['brv']=[tuple(R@V(v)) for v in q['brv']]
    for k in('pel','che','hea','Rft','Lft'): a=q[k]; q[k]=(a[0]+yaw,*a[1:])
    return q
if __name__=='__main__':
    import cv2; cam=Cam((0,84,300),(0,78,0),42); im=np.full((H,W,3),(92,84,128),np.uint8); m=Mod()
    girl(gplace(dict(face=dict(look=(.3,0),mouth='smirk'),Rh=(-26,92,20),Rk='fist',Rf=(0,1,.2)),-120,0,10),m); girl(gplace(dict(face=dict(mouth='flat'),hea=(-10,0,0)),0,0,52),m,'b'); girl(gplace(dict(root=(0,78,0),che=(-10,16,0),pel=(0,10,0),Rh=(-30,96,24),Lh=(26,84,-24),Ra=(-8,16,26),La=(8,30,-30),Lft=(6,40,0),face=dict(mouth='grit',brow=(-1,1)),brd=None),120,0,70),m,'c'); stampv(m,(60,20,90),rot(20,10,10),2.4)
    im=show(im,m,cam,LL()); cv2.imwrite('/tmp/od.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
