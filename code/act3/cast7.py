"""episode six: a town that looks like a kitchen if you are tall enough"""
from cast6 import *
CONC,CONCD,GRAS,STEW,WTOW,CRAN,BUSG,BUSW,ROOF,ROOFD,COLA,COLAL,GLASB,CAPR,TREG,CLOU=range(184,200)
PAL.update({CONC:('#b8acc0','#74688c',None),CONCD:('#8a7c9a','#54486e',None),GRAS:('#6fae5c','#3f7a56',None),STEW:('#e0702c','#9a3a2c','#ffb870'),WTOW:('#e8e2ee','#9c92b4',None),CRAN:('#f2c03c','#b0783a',None),BUSG:('#5fae4a','#2f6a44','#a8dc7a'),BUSW:('#d8f0f4','#8ab0c8',None),ROOF:('#c8553c','#7c2c40','#f08a5a'),ROOFD:('#8a5a48','#54344a',None),COLA:('#8a3f22','#4e2028','#d88a4c'),COLAL:('#fff4dc','#d8bfa8',None),GLASB:('#a8dcd0','#5a9aa8','#e8fff8'),CAPR:('#d8404a','#86203c',None),TREG:('#4f9a50','#2a6248','#9ad068'),CLOU:('#f4c8c0','#b8809c',None)})
def stadium(m,o,k=1.,soup=0.,tag='std',f=0,R=None):
    R=np.eye(3) if R is None else R; o=V(o); q=lambda x,y,z:o+R@(V(x,y,z)*k); m.cone(q(0,0,0),q(0,17,0),23*k,30*k,CONC,tag,'b',None,0,cap=1.6*k,mat2=CONCD)
    for i in range(16): a=i/16*6.283; m.cone(q(math.sin(a)*23.6,1,math.cos(a)*23.6),q(math.sin(a)*30.4,15.6,math.cos(a)*30.4),1.3*k,1.3*k,WTOW,tag+'r',i,None,0)
    m.cone(q(0,16.6,0),q(0,17.4,0),26.4*k,26.4*k,STEW if soup else GRAS,tag+'t','t',None,0,cap=.3*k); m.chain([q(math.sin(a)*29,17.4,math.cos(a)*29) for a in np.linspace(0,6.283,25)],[1.9*k]*25,CONC,tag+'k','r',None,0)
    for i in range(4): a=math.radians(45+i*90); p0=q(math.sin(a)*30,16,math.cos(a)*30); m.cone(p0,p0+R@V(0,15,0)*k,.7*k,.6*k,CONCD,tag+'l%d'%i,'m',None,0); m.box(p0+R@V(-math.sin(a)*1.4,16.5,-math.cos(a)*1.4)*k,R@rot(math.degrees(a)+180,18),(3.6*k,2.0*k,.7*k),.4*k,LENS,tag+'l%d'%i,'h',None,0)
    if soup:
        for i,(x,z,r_,mt) in enumerate(((-10,6,4.4,MEA),(9,-4,3.8,HERB),(2,12,3.4,SPNG),(-4,-10,4.,BERR),(14,8,3.2,MEA))): m.ell(q(x,17.6+.7*math.sin(f*.3+i),z),R,(r_*k,r_*.6*k,r_*k),mt,tag+'x%d'%i,'x',None,0)
def crane(m,o,d,k=1.,L=58,tag='crn',bowl=1):
    """held by the foot, it makes a good spoon"""
    o=V(o); d=nz(d); F=frame(d,(0,0,1)); w=3.0*k; f=lambda x,t,z:o+F@V(x,0,z)+d*t*k
    for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1)): m.cone(f(sx*w,-8,sz*w),f(sx*w*.7,L,sz*w*.7),.62*k,.55*k,CRAN,tag,('l',sx,sz),None,0)
    n=9
    for i in range(n): t0=-6+i*(L+4)/n; t1=t0+(L+4)/n; s=1 if i%2 else -1; [m.cone(f(-s*w,t0,z*w),f(s*w,t1,z*w),.42*k,.42*k,CRAN,tag,('x',i,z),None,0) for z in(-1,1)]; [m.cone(f(x*w,t0,-s*w),f(x*w,t1,s*w),.42*k,.42*k,CRAN,tag,('y',i,x),None,0) for x in(-1,1)]
    if bowl: e=f(0,L+7,0); g=m.grp(); m.ell(e,F,(9.5*k,11.5*k,5.6*k),CRAN,tag+'b','b',g,0); m.ell(e+F[:,2]*4.6*k,F,(8.2*k,10.2*k,5.6*k),-1,tag+'b','b',g,0,op=1)
    return f(0,L+7,0),F
def wtower(m,o,R=None,k=1.,legs=1,tag='wt'):
    R=np.eye(3) if R is None else R; o=V(o); q=lambda x,y,z:o+R@(V(x,y,z)*k); m.cone(q(0,26,0),q(0,46,0),11*k,11*k,WTOW,tag,'t',None,0,cap=1*k); m.cone(q(0,45,0),q(0,55,0),12.4*k,2*k,ROOF,tag,'c',None,0,cap=.6*k); [m.chain([q(math.sin(a)*11.3,y,math.cos(a)*11.3) for a in np.linspace(0,6.283,21)],[.6*k]*21,CONCD,tag,('h',y),None,0) for y in(31,41)]
    if legs: [m.cone(q(sx*8,27,sz*8),q(sx*11,0,sz*11),1.0*k,1.0*k,CONCD,tag+'l',(sx,sz),None,0) for sx in(-1,1) for sz in(-1,1)]; [m.cone(q(-10,13,sz*9.6),q(10,13,sz*9.6),.6*k,.6*k,CONCD,tag+'l',('b',sz),None,0) for sz in(-1,1)]
def busb(m,o,R=None,k=1.,tag='bus'):
    R=np.eye(3) if R is None else R; o=V(o); q=lambda x,y,z:o+R@(V(x,y,z)*k); m.box(q(0,3.4,0),R,(3.0*k,2.9*k,8.6*k),1.6*k,BUSG,tag,'b',None,0); [m.box(q(s*3.0,4.4,0),R,(.25*k,1.0*k,7.0*k),.2*k,BUSW,tag,('w',s),None,0) for s in(-1,1)]; m.box(q(0,4.3,8.5),R,(2.2*k,1.2*k,.3*k),.2*k,BUSW,tag,'f',None,0)
def treeb(m,o,k=1.,tag='tr'): o=V(o); m.cone(o,o+V(0,6,0)*k,1.2*k,.9*k,WOODD,tag,'s',None,0); g=m.grp(); [m.ell(o+V(x,y,z)*k,np.eye(3),(r_*k,)*3,TREG,tag,'c',g,1.5*k) for x,y,z,r_ in((0,10,0,5),(-3.6,8,1,3.6),(3.6,8.4,-1,3.6),(0,13.6,0,3.4))]
def roofhat(m,o,R=None,k=1.,tag='rf'):
    """her own roof, with the chimney"""
    R=np.eye(3) if R is None else R; o=V(o); q=lambda x,y,z:o+R@(V(x,y,z)*k)
    for s in(-1,1): m.box(q(s*8.6,6.6,0),R@rot(0,0,-s*38+0*s) if 0 else R@rot(0,0,s*-38*-1),(12.6*k,1.5*k,15*k),.8*k,ROOF,tag,('s',s),None,0)
    m.box(q(0,1.6,0),R,(15.6*k,1.8*k,13*k),.6*k,ROOFD,tag,'b',None,0); m.box(q(8,17,-4),R,(2.8*k,6*k,2.8*k),.5*k,ROOFD,tag,'c',None,0); m.box(q(8,23,-4),R,(3.6*k,1*k,3.6*k),.4*k,CONC,tag,'ct',None,0)
SB9=dict(LD9,root=(0,60,0),fz=0.,cap=1)
def sodaboy(p={},m=None,tag='sb',f=0):
    """a bottle with a boy's temper"""
    q=dict(SB9); q.update(p); m=m or Mod(); o=V(q['root']); R=rot(*q['R']); k=q['k']; sq=q['sq']; w=1/math.sqrt(max(sq,.3)); g_=lambda x,y,z:o+R@V(x*k*w,y*k*sq,z*k*w); g=m.grp()
    m.cone(g_(0,-30,0),g_(0,18,0),20*k*w,20*k*w,COLA,tag,'b',g,0,cap=4*k); m.cone(g_(0,14,0),g_(0,44,0),19*k*w,8*k*w,COLA,tag,'b',g,5*k); m.cone(g_(0,42,0),g_(0,56,0),7.6*k,7.2*k,GLASB,tag+'n','n',None,0,cap=.8*k)
    if q['cap']: m.cone(g_(0,55,0),g_(0,60,0),9.4*k,8.6*k,CAPR,tag+'c','c',None,0,cap=1*k); [m.cone(g_(math.sin(a)*9,55,math.cos(a)*9),g_(math.sin(a)*9.8,59,math.cos(a)*9.8),1.2*k,1.*k,CAPR,tag+'c',i,None,0) for i,a in enumerate(np.linspace(0,6.283,11)[:-1])]
    m.cone(g_(0,-16,0),g_(0,14,0),20.6*k*w,20.6*k*w,COLAL,tag+'l','l',None,0,cap=.3); [m.cone(g_(0,y,0),g_(0,y+2.2,0),20.9*k*w,20.9*k*w,SCARF,tag+'l',y,None,0,cap=.2) for y in(-16,11.8)]
    m.decals.append(dict(o=g_(0,5,0),R=R,prims=[],draw=lambda K,fc=q['face']:face(K,fc),obj=tag+'l',mats=[COLAL],shade=(.78,.66,.7),far=40*k,sc=1.18*k))
    if q['limb']: limbs(m,q,g_,o,k,tag,COLA,SHOE,PANT,ax=19,ay=10,lx=9,ly=-28,ar=4.4,lr=5.0,al=20)
    m.chain([g_(math.sin(a)*13.6,33+1.2*math.sin(a*2),math.cos(a)*13.2) for a in np.linspace(0,6.283,19)],[4.2*k]*19,SCARF,tag+'k','r',None,0); e=g_(10,31,9); lg=V(q.get('lag',(0,0,0))); m.chain([e,e+R@V(4,-8,5)*k+lg*.4,e+R@V(5,-19,4)*k+lg],[4*k,4.4*k,4.8*k],SCARF,tag+'k','t',None,0); return m,dict(f=g_,R=R)
