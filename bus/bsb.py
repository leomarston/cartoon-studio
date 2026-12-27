"""what every part of THE LONG WAY HOME needs"""
from bv import *
from td_cast import tin_
from bus_bg import WX,WW,WY0,WY1,SEATX,SY,FL,PV,prj
from t0 import act_
DU=tin_((1.,.90,.86)); NT=tin_((.66,.76,.98)); AM=tin_((1.,.95,.84)); MO=tin_((.80,.88,1.))
def strip(c,G,k,p,x,y,sc=1.,tint=None,al=1.):
    """a painting whose two ends fit, over and over. x: how far it has gone to the left"""
    w=im(k).shape[1]*sc; M_=c.m(p); z=math.hypot(M_[0,0],M_[0,1]); vx0=(0-M_[0,2])/z-400; n0=math.floor((vx0+x)/w); j=n0
    while j*w-x<vx0+1920/z+800: c.cut(G,k,p,j*w-x,y,sc,tint=tint,al=al); j+=1
    return G
def beam(pts,c=(255,236,170),a=.5,b=22):
    """light, cut out of the dark"""
    def f(G):
        m=np.zeros((H//4,W//4),np.uint8); cv2.fillPoly(m,[np.round(np.array([p[:2] for p in pts],float)/4*8).astype(np.int32)],255,cv2.LINE_AA,3); m=cv2.GaussianBlur(m,(0,0),b/4.); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)[...,None]/255*a; P0,P1=np.array(pts[0][:2],np.float32),np.array(pts[1][:2],np.float32); D_=P1-P0; LL=float(D_@D_)+1e-3; fall=1-np.clip(((np.arange(W,dtype=np.float32)[None]-P0[0])*D_[0]+(np.arange(H,dtype=np.float32)[:,None]-P0[1])*D_[1])/LL,0,1); m=m*(fall**1.3)[...,None]; return np.clip(G.astype(np.float32)+m*np.array(c,np.float32)*(.35+.65*(1-G.astype(np.float32)/255)),0,255).astype(np.uint8)
    return g(f)
def glo(x,y,r,c=(255,214,130),a=.5): return g(lambda G:glow(G,x,y,r,c,a))
def spri(c,k,x,y,z=1.,r=0,ax=None,ay=None,p=1.,tint=None,al=1.,sx=1): 
    def f(G): X,Y=c.p(x,y,p); M_=c.m(p); zz=math.hypot(M_[0,0],M_[0,1]); return spr(G,kb(k),X,Y,z*zz,r+c.rot,ax,ay,tint=tint,al=al,sx=sx)
    return g(f)
def wkb(i,per=16.,A=40,l=30):
    """walking feet for people with short legs, and how far they dip"""
    o=[]
    for j in(0,1):
        u=((i/per)+j*.5)%1
        if u<.5: a=A*(1-4*u); h=0
        else: a=A*(-1+4*(u-.5)); h=l*math.sin((u-.5)*2*math.pi)
        o.append((a+(-10,10)[j],-h))
    return tuple(o),4-9*abs(math.sin(i/per*2*math.pi))
def wkf(i,per=16.,l=34):
    """the same, coming towards us"""
    s_=math.sin(i/per*6.283); return ((-38,-l*max(0,s_)),(38,-l*max(0,-s_))),5-9*abs(s_)
def blk(i,*fr,up=0.): return 1. if any(f<=i<f+4 for f in fr) else up
def seat(s,x,y,k=1.,part='back',n=1):
    c,cd,w_=(('#3f8a80','#2c6464','#a8743e'),('#2f7f78','#1c5258','#8a5432'))[n]
    with lwk(s,k),s.at(x,y,0,k):
        if part=='back':
            s.shape([(-104,40),(-140,-214),(-126,-240),(-92,-236),(-72,-20)],w_,8); s.shape([(-96,20),(-124,-196),(-110,-218),(-88,-212),(-56,-10)],c,7)
            for X in(-80,96): s.line([(X,40),(X-6,118)],12,0,0,c='#1c142a'); s.line([(X,42),(X-6,116)],5,0,0,c='#8a94ac')
            s.shape([(-104,-6),(-60,-14),(100,-14),(124,0),(124,26),(100,38),(-90,38)],c,8); s.shape([(-100,14),(120,12),(124,26),(100,38),(-90,38)],cd,0); s.shape([(-104,-6),(-60,-14),(100,-14),(124,0),(124,26),(100,38),(-90,38)],None,8)
def poles(s,xs,y0=112,y1=962): [(s.line([(x,y0),(x,y1)],17,0,0),s.line([(x,y0),(x,y1)],9,0,0,c='#f0b43a'),s.line([(x-2,y0),(x-2,y1)],2.5,0,0,c='#fff0b4')) for x in xs]
def straps(s,xs,sw=0.,y0=112): 
    """they always know first when something's going on"""
    s.line([(-400,y0+52),(4000,y0+52)],13,0,0); s.line([(-400,y0+52),(4000,y0+52)],6.5,0,0,c='#f0b43a')
    for j,x in enumerate(xs): 
        with s.at(x,y0+52,sw*(1+.12*math.sin(j*2.))+1.5*math.sin(j)): s.line([(0,0),(0,74)],10,0,0); s.line([(0,0),(0,74)],4.5,0,0,c='#a8623a'); s.shape(rr(-23,72,23,112,14),None,12); s.shape(rr(-23,72,23,112,14),None,5.5,c=(0xfb,0xf0,0xd8))
def stopp(s,x,y,k=1.):
    """where one waits"""
    with lwk(s,k),s.at(x,y,0,k): s.line([(0,0),(0,-420)],20,0,0); s.line([(0,0),(0,-420)],11,0,0,c='#8a94ac'); s.shape(rr(-34,-8,34,10,6),'#5a6484',7); s.ell(0,-460,66,66,'#d8392f',8.5); s.ell(0,-460,50,50,WHT,5); s.shape(rr(-30,-482,30,-438,9),'#2f7f78',0); [s.shape(rr(-25+q*18,-476,-12+q*18,-460,3),WHT,0) for q in range(3)]; [s.ell(q*17,-436,7.5,7.5,INK,0) for q in(-1,1)]
def zz(s,x,y,t,k=1.,c='#fff6dc'): 
    """boop. a note that comes out of the horn. t 0..1"""
    if 0<t<1: X=x+70*k*t+16*math.sin(t*9)*k; Y=y-170*k*t; q=k*(.6+.7*t); a=int(255*min(1,(1-t)*3)); s.line([(X,Y),(X,Y-46*q)],6*k,0,0,c=c,a=a); s.flat(el9(X-10*q,Y,13*q,10*q,17,-.4),c,a); s.line([(X,Y-46*q),(X+20*q,Y-34*q),(X+17*q,Y-20*q)],6*k,0,1,c=c,a=a)
def puffs(s,x,y,t,k=1.,n=7,c='#e8dcd0',a=200,seed=1,up=1.):
    """dust"""
    if 0<=t<1: r=random.Random(seed); [s.flat(el9(x+math.cos(b)*k*(30+110*t**.6)*r.uniform(.6,1.2),y-abs(math.sin(b))*k*70*t**.6*up*r.uniform(.6,1.3),k*30*(1-t)**.7*r.uniform(.7,1.3),k*26*(1-t)**.7,15),c,a) for b in np.linspace(.0,3.14,n)]
def sweat(s,x,y,t,k=1.,sg=1): 0<=t<1 and s.shape([(x+sg*60*k*t,y-50*k*t+90*k*t*t),(x+sg*60*k*t-9*k,y-50*k*t+90*k*t*t+20*k),(x+sg*60*k*t,y-50*k*t+90*k*t*t+30*k),(x+sg*60*k*t+9*k,y-50*k*t+90*k*t*t+20*k)],'#bfe4f4',4.5)
def E(t): t=max(0.,min(1.,t)); return t*t*(3-2*t)
def pop9(t,o=.25): 
    """0..1 with a little too much in between"""
    t=max(0.,min(1.,t)); return 1-(1-t)**2*math.cos(t*7.5)*(1 if t<1 else 0) if t<1 else 1.
def hop(t,h): return h*4*t*(1-t) if 0<=t<=1 else 0.
def curves_(*k):
    return lambda i:gl(i,*k)
