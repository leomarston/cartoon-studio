"""THE PLUG: who, on both sides, and what the sea is stopped up with"""
import sys; sys.path[:0]=['/home/claude/show/plug','/home/claude/show/hour','/home/claude/show/worm','/home/claude/show/map','/home/claude/show/shell','/home/claude/show/sock','/home/claude/show/tide']
from hr_cast import *
import hr_cast,wm_cast,mp_cast,s0,h0,td_cast,act,pa_cast as _pc,cast as _cast
from contextlib import contextmanager
PLP='/home/claude/show/plug/'; _kb4=hr_cast.kb
def kb(k):
    n='pl:'+k
    if n in td_cast._b: return n
    if k.endswith('~m'): td_cast._b[n]=np.ascontiguousarray(tb(kb(k[:-2]))[:,::-1]); return n
    if os.path.exists(PLP+f'bg_{k}.png'): a=cv2.imread(PLP+f'bg_{k}.png',-1); td_cast._b[n]=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA if a.shape[2]==4 else cv2.COLOR_BGR2RGB); return n
    return _kb4(k)
s0.kb=kb; im=lambda k:tb(kb(k)); im3=lambda k:tb(kb(k))[:,:,:3]; s0.im3=im3; h0.im=im; h0.kb=kb; mp_cast.kb=kb; mp_cast.im=im; hr_cast.kb=kb
from h2 import nn
from k1 import pose
M,N=_cast.M,_cast.N
OM=dict(fur='#7d86a8',dk='#5f6688',muz='#c3c9dc',ant='#f0d0dc',lid='#666e92',hood='#2fa39a',hdk='#22807a',str='#f8efd6',hoof='#3c3a58',mouth='#4a2a55',ton='#c58ad0',ear='#c39ab8'); ON=dict(skin='#a78be0',dk='#8468c4',lid='#8f74cc',belly='#ddd0f8',shell='#e8983c',shl='#f4be78',shd='#c0702a',band='#fbf6ea',bs='#2fa39a',mouth='#4a2a6a',ton='#e8a0c8',mus='#4a3a6a')
@contextmanager
def over_there():
    """on the other side everything has the colour from across"""
    a,b=dict(M),dict(N); M.update({k:v for k,v in OM.items() if k in M}); N.update({k:v for k,v in ON.items() if k in N})
    try: yield
    finally: M.update(a); N.update(b)
RUB,RUBD,MTL,MTD='#4a4a58','#33323f','#d8dde2','#9aa4b0'
def plug(s,x,y,k=1.,r=0,ring=0.,flat_=1.,c=None):
    """the thing itself. x,y: the middle of its top. r turns it, ring: how the ring lies"""
    lw=s.lw; s.lw=lw/k**.62; c=c or RUB
    with s.at(x,y,r,k):
        s.shape([(-96,-4),(-78,70),(-40,92),(0,96),(40,92),(78,70),(96,-4)],c,9); s.shape([(-90,20),(-78,70),(-40,92),(0,96),(-20,60),(-40,20)],RUBD,0); s.line([(-88,30),(0,48),(88,30)],5,1,1,c='#6d6d80')
        s.ell(0,-6,116,34*flat_,c,9); s.ell(0,-12,78,20*flat_,MTL,7); s.ell(-24,-16,20,6*flat_,'#ffffff',0)
        with s.at(0,-16,ring): s.ell(0,-24,20,24,None,13); s.ell(0,-24,20,24,None,6,c=MTL)
    s.lw=lw
def ringp(x,y,k=1.,r=0,ring=0.):
    """where the chain goes on"""
    a=math.radians(r); b=math.radians(ring+r); px,py=16*math.sin(a),-16*math.cos(a); return x+(px+44*math.sin(b))*k,y+(py-44*math.cos(b))*k
def chainl(s,P_,k=1.,c=MTL):
    """links along a line"""
    q=curve([tuple(p) for p in P_],False,4)[0] if len(P_)>2 else np.array([np.linspace(P_[0][j],P_[-1][j],60) for j in(0,1)]).T; d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; L=d[-1]; st=22*k; n=max(1,int(L/st)); lw=s.lw; s.lw=lw/k**.4
    for i in range(n):
        u=(i+.5)*L/n; x,y=np.interp(u,d,q[:,0]),np.interp(u,d,q[:,1]); x1,y1=np.interp(min(L,u+3),d,q[:,0]),np.interp(min(L,u+3),d,q[:,1]); x0,y0=np.interp(max(0,u-3),d,q[:,0]),np.interp(max(0,u-3),d,q[:,1]); a=math.degrees(math.atan2(y1-y0,x1-x0))
        with s.at(x,y,a,k):
            if i%2: s.line([(-14,0),(14,0)],13,0,0); s.line([(-13,0),(13,0)],6.5,0,0,c=c)
            else: s.ell(0,0,16,9.5,None,11.5); s.ell(0,0,16,9.5,None,5.5,c=c)
    s.lw=lw
def rod(s,x,y,a,bend=0.,k=1.,L=520):
    """fishing rod. grip at x,y. gives its tip"""
    r=math.radians(a); P_=[]
    for q in np.linspace(0,1,9): e=r+bend*q*q; P_.append((x+math.cos(r+bend*q*.55)*L*k*q,y+math.sin(r+bend*q*.55)*L*k*q+bend*26*q*q*k))
    s.line([(x-math.cos(r)*70*k,y-math.sin(r)*70*k),(x+math.cos(r)*30*k,y+math.sin(r)*30*k)],20*k,0,0); s.line([(x-math.cos(r)*68*k,y-math.sin(r)*68*k),(x+math.cos(r)*28*k,y+math.sin(r)*28*k)],10*k,0,0,c='#b9855a'); s.line(P_,9*k,0,1); s.line(P_,4*k,0,1,c='#d9a870'); s.ell(x+math.cos(r)*52*k,y+math.sin(r)*52*k+16*k,17*k,17*k,'#c9584a',6); return P_[-1]
def jamjar(s,x,y,k=1.,i=0,c='#e8925a',up=.3,look=(-.2,0),r=0,flip=1,hang=None):
    """water, and somebody who isn't amused. x,y: under the bottom. hang: a string up to there"""
    lw=s.lw; s.lw=lw/k**.62
    if hang: s.line([(x,y-116*k),((x+hang[0])/2,(y-116*k+hang[1])/2),hang],4,0,0)
    with s.at(x,y,r,k):
        G_=[(-52,-4),(-58,-20),(-58,-86),(-40,-104),(40,-104),(58,-86),(58,-20),(52,-4)]; s.shape(G_,'#e4f2f4',0)
        with s.inside(G_): s.shape([(-80,-76+2*math.sin(i*.2)),(0,-80-2*math.sin(i*.2)),(80,-76+2*math.sin(i*.2)),(80,20),(-80,20)],'#8fc8d8',0); td_cast.fishy(s,0+3*math.sin(i*.11),-42+3*math.sin(i*.17),.44,flip,0,i,dict(px=look[0],py=look[1],up=up),c=c)
        s.shape(G_,None,8); s.shape([(-46,-122),(46,-122),(48,-102),(-48,-102)],'#d9604c',7); s.line([(-42,-84),(-42,-34)],6,1,1,c='#ffffff')
    s.lw=lw
def crab(s,x,y,k=1.,i=0,walk=0,up=.3,look=(0,0),snap_=0.,flip=1,c='#e0664a'):
    lw=s.lw; s.lw=lw/k**.62; b=4*abs(math.sin(i*.6))*walk
    with s.at(x,y-b*k,0,k*flip,k):
        for sg in(-1,1):
            for q in range(3): w=10*math.sin(i*.6+q*2+(0 if sg>0 else 1.5))*walk; s.line([(sg*48,-34),(sg*(82+q*10),-48+q*10),(sg*(92+q*12)+w,0+b)],8,0,1)
            a=sg*(-30-40*snap_); s.line([(sg*56,-48),(sg*92,-78-20*snap_)],13,0,0); 
            with s.at(sg*98,-92-24*snap_,sg*20): s.shape([(-26,14),(-32,-20),(-8,-46),(-2,-18),(8,-46),(30,-18),(24,14),(0,24)],c,7.5)
        s.shape([(-72,-34),(-60,-66),(0,-80),(60,-66),(72,-34),(44,-12),(0,-6),(-44,-12)],c,8.5); s.line([(-26,-24),(0,-18),(26,-24)],6,1,1)
        for sg in(-1,1): s.line([(sg*20,-74),(sg*22,-98)],9,0,0); eye(s,sg*22,-112,15,17,look[0]*flip,look[1],up,0,c,0,6,w=6.5)
    s.lw=lw
def octo(s,x,y,k=1.,i=0,up=.25,look=(0,0),arms=None,mouth='flat',c='#c98aa6',cd='#a86a8c',r=0):
    """eight things to say. arms: {0..7: (x,y)} where some of them point"""
    lw=s.lw; s.lw=lw/k**.62; arms=arms or {}
    with s.at(x,y,r,k):
        for q in range(8):
            sg=-1 if q<4 else 1; j=q if q<4 else 7-q; x0=sg*(14+j*17); P_=[(x0,-44),(sg*(40+j*34),-20+6*math.sin(i*.12+q)),(sg*(60+j*40),-2),(sg*(84+j*40),-18-10*math.sin(i*.15+q*1.3))]
            if q in arms: P_=[(x0,-50),(x0*1.4+(arms[q][0]-x0)*.3,-60+(arms[q][1]+60)*.2),(arms[q][0]*.8+x0*.2,arms[q][1]*.7-30),arms[q]]
            s.limb(P_,[26,24,18,11],cd if j%2 else c,7.5,join=1,end=1)
        B=[(-62,-40),(-74,-104),(-52,-166),(0,-190),(52,-166),(74,-104),(62,-40),(0,-28)]; s.shape(B,c,9); [s.ell(a,b,q9,q9*.9,'#e0aabf',0) for a,b,q9 in((-34,-150,9),(-10,-166,6),(30,-148,8))]
        for sg in(-1,1): eye(s,sg*24,-96,20,23,look[0],look[1],up,0,cd,sg*-4,7,w=7)
        if mouth=='flat': s.line([(-12,-58),(12,-58)],7,1,1)
        elif mouth=='o': s.ell(0,-56,9,11,'#5a2f45',6)
        else: s.line([(-16,-60),(0,-52),(16,-60)],7,1,1)
    s.lw=lw
def boatv(s,x,y,k=1.,r=0,c='#d9604c'):
    lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,r,k): s.line([(4,-30),(4,-190)],9,0,0); s.shape([(16,-40,1),(16,-182,1),(100,-52,1)],'#fbf2dc',7.5); s.shape([(-8,-44,1),(-8,-160,1),(-62,-48,1)],'#f0d8b0',7.5); s.shape([(-110,-34,1),(-78,12),(-20,26),(70,20),(118,-36,1)],c,9); s.line([(-104,-24),(0,-12),(110,-26)],6,0,0,c='#fbf2dc')
    s.lw=lw
def buoy(s,x,y,k=1.,r=0):
    lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,r,k): s.shape([(-40,20),(-34,-30),(-10,-110,1),(10,-110,1),(34,-30),(40,20)],'#e8b04a',8.5); s.shape([(-37,-8),(-31,-44),(31,-44),(37,-8)],'#d9503f',0); s.ell(0,-122,14,14,'#fbf6ea',7)
    s.lw=lw
def suitcase(s,x,y,k=1.,c='#a8704a',r=0):
    lw=s.lw; s.lw=lw/k**.62
    with s.at(x,y,r,k): s.line([(-14,-46),(-12,-62),(12,-62),(14,-46)],7,0,0); s.shape([(-40,-46,2),(40,-46,2),(40,4,2),(-40,4,2)],c,7.5); s.line([(-20,-46),(-20,4)],5,0,0); s.line([(20,-46),(20,4)],5,0,0)
    s.lw=lw
def commuter(s,x,y,k=1.,flip=1,i=0,c='#e8925a',r=0,hat_=1,case_=1,paper=0,up=.55,look=(-.2,0)):
    """every fish has somewhere to be"""
    lw=s.lw
    with s.at(x,y,r,k):
        with s.at(0,0,0,flip,1):
            td_cast.fishy(s,0,0,1.,1,0,i,dict(px=look[0],py=look[1],up=up),c=c)
            if hat_: s.shape([(-86,-40),(-10,-66),(-14,-76),(-24,-72),(-34,-108),(-66,-98),(-60,-60),(-88,-50)],'#3f3a52',6.5)
            if paper: s.shape([(-150,-30,1),(-104,-40,1),(-100,34,1),(-150,40,1)],'#fbf6ea',6); [s.line([(-142,-18+q*14),(-110,-22+q*14)],3.5,1,1) for q in range(4)]
            elif case_: s.line([(-14,44),(-16,62)],6,0,0); suitcase(s,-16,118,.72)
    s.lw=lw
def dingb(s,x,y,k=1.,r=0,c='#e8b84a'):
    """hangs from x,y"""
    lw=s.lw; s.lw=lw/k**.62
    with s.at(x,y,r,k): s.ell(0,64,9,11,'#7a5a3a',6); s.shape([(-34,56),(-26,38),(-20,8),(0,-6),(20,8),(26,38),(34,56),(0,62)],c,8); s.line([(-12,14),(-16,38)],5,1,1,c='#fdf0c0')
    s.lw=lw
def seamen(): pass
def waterline(s,x0,x1,y,i,amp=5,per=90,w=6,c='#fefdf8'): s.line([(x,y+amp*math.sin(x/per*6.283+i*.12)) for x in np.arange(x0,x1+1,per/4.)],w,0,0,c=c)
if __name__=='__main__':
    c=C(960,540,1.); G=c.bg('dryn',1.,0,300,1.) if 0 else np.full((H,W,3),(236,214,176),np.uint8)
    def d(s):
        plug(s,300,300,1.6,-14,20); X,Y=ringp(300,300,1.6,-14,20); chainl(s,[(X,Y),(480,120),(700,200),(900,140)],1.1); jamjar(s,620,480,1.3,3); crab(s,860,470,1.2,3,1); octo(s,1130,480,1.1,3,arms={6:(190,-150),7:(150,-60)}); boatv(s,1420,320,1.); buoy(s,1600,320,1.); commuter(s,1750,300,.9,1,3); commuter(s,1750,480,.9,-1,3,'#8fc0d8',paper=1,case_=0); dingb(s,1450,400,1.4,10); rod(s,1300,960,-40,.7)
        M_=Mo(330,1000,.42); M_.d(s,pose(MH,eyes=ey(.9,0,.2),x=dict(m='smile'))); sn(s,nn(eyes=dict(px=-.6,py=0,up=.2),mouth='shut'),640,1000,.36,1,cosy_=False,sh=False)
        with over_there(): Mo(860,1000,.20,0,-1).d(s,pose(MH,eyes=ey(.9,0,.2),x=dict(m='tight'))); sn(s,nn(eyes=dict(px=-.6,py=0,up=.2),mouth='shut'),1080,1000,.95,-1,cosy_=False,sh=False)
    pic(G,d).png('/tmp/pc.png')
