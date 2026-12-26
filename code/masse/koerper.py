"""koerper.py: bodies with bulk. python3 koerper.py -> /tmp/keiler.jpg
Joints and volumes underneath, and what one sees of it is a drawing: two flat tones, mostly the dark one, a thin line where one thing's in front of another.
So it can turn, reach into the lens and lean, which nothing cut out of paper can"""
import os,ctypes,math,numpy as np,cv2
D_=os.path.dirname(os.path.abspath(__file__));so=ctypes.CDLL(D_+'/strahl.so')
class P(ctypes.Structure): _fields_=[('M',ctypes.c_float*12),('s',ctypes.c_float*3),('r',ctypes.c_float),('r1',ctypes.c_float),('r2',ctypes.c_float),('h',ctypes.c_float),('k',ctypes.c_float),('sc',ctypes.c_float*3),('band',ctypes.c_float),('zig',ctypes.c_float),('ab0',ctypes.c_float),('ab1',ctypes.c_float),('typ',ctypes.c_int),('grp',ctypes.c_int),('mat',ctypes.c_int),('mat2',ctypes.c_int),('cut',ctypes.c_float*4)]
rad=math.radians
def T(x=0,y=0,z=0): m=np.eye(4);m[:3,3]=(x,y,z);return m
def R(x=0,y=0,z=0):
    """turn: first about z, then x, then y. degrees"""
    a,b,c=rad(x),rad(y),rad(z);X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]);m=np.eye(4);m[:3,:3]=Y@X@Z;return m
class Koerper:
    def __init__(s): s.G=[];s.g={}
    def _p(self,g,M,**q):
        p=P();I=np.linalg.inv(M);p.M=(ctypes.c_float*12)(*I[:3].ravel());p.sc=(ctypes.c_float*3)(*q.pop('sc',(1,1,1)));p.s=(ctypes.c_float*3)(*q.pop('s',(1,1,1)));p.mat2=-1;p.cut=(ctypes.c_float*4)(*q.pop('cut',(0,0,0,9)));p.ab0,p.ab1=q.pop('ab',(-1,1));c=q.pop('c');ra=q.pop('ra')
        for a,b in q.items(): setattr(p,a,b)
        s=self
        if g not in s.g: s.g[g]=len(s.G);s.G.append([])
        p.grp=s.g[g];s.G[s.g[g]].append((p,c,ra))
    def kegel(s,g,M,a,b,r1,r2,mat=0,sc=(1,1,1),k=0.,x=(1,0,0),**q):
        """from a to b"""
        a,b=np.array(a,float),np.array(b,float);d=b-a;h=np.linalg.norm(d);y=d/h;x=np.array(x,float);x=x-y*(x@y);x=x if np.linalg.norm(x)>1e-3 else np.array([0,0,1.])-y*y[2];x/=np.linalg.norm(x);z=np.cross(x,y);m=np.eye(4);m[:3,0],m[:3,1],m[:3,2],m[:3,3]=x,y,z,a;W=M@m;c=(W@[0,h/2,0,1])[:3];s._p(g,W,typ=0,mat=mat,r1=r1,r2=r2,h=h/sc[1],k=k,sc=sc,c=c,ra=h/2+max(r1,r2)*max(sc)+.02,**q)
    def ei(s,g,M,p,gr,rot=(0,0,0),mat=0,k=0.,**q): W=M@T(*p)@R(*rot);s._p(g,W,typ=1,mat=mat,s=gr,k=k,c=W[:3,3].copy(),ra=max(gr)+.02,**q)
    def kasten(s,g,M,p,gr,r=.04,rot=(0,0,0),mat=0,k=0.,spitz=(0,0,0),**q): W=M@T(*p)@R(*rot);s._p(g,W,typ=2,mat=mat,s=gr,r=r,r1=spitz[0],r2=spitz[1],h=spitz[2],k=k,c=W[:3,3].copy(),ra=float(np.linalg.norm(gr))+.02,**q)
def kamera(auge,ziel,f=1.6,roll=0.):
    e,z=np.array(auge,float),np.array(ziel,float);v=z-e;v/=np.linalg.norm(v);r=np.cross(v,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,v);c,s=math.cos(rad(roll)),math.sin(rad(roll));r,u=r*c+u*s,u*c-r*s;return np.float32([*e,*r,*u,*v,f])
def norm(v): v=np.array(v,float);return v/np.linalg.norm(v)
def hx(h): return tuple(int(h[i:i+2],16) for i in(1,3,5))
#        light side, dark side, the line inside it
FARB=[('#8A6A62','#46323A','#1C1018'),('#BFA27A','#7A6350','#2E1E1C'),('#6A5560','#2C2029','#120A12'),('#E2D8BC','#988A78','#2A1E1C'),('#F4B52E','#F4B52E','#1A0C08'),('#33101A','#220A12','#0C0408'),('#7A5258','#3E2830','#180C12'),('#B4545C','#7C3440','#2A0E16'),('#0A0608','#0A0608','#000000')]
def zeichne(K,cam,bg,li=(-.55,.62,-.56),grenze=.22,farb=FARB,W=1920,H=1080,ss=1.5,dick=(4.2,2.0),schatten=1,tint=None,falte=.55):
    """K: the body. bg: what's behind (H,W,3). gives back the picture"""
    w,h=int(W*ss),int(H*ss);ps=[p for g in K.G for p,_,_ in g];A=(P*len(ps))(*ps);n=len(K.G);g0=np.zeros(n,np.int32);g1=np.zeros(n,np.int32);gb=np.zeros((n,4),np.float32);i=0
    for j,g in enumerate(K.G): g0[j]=i;i+=len(g);g1[j]=i;c=np.mean([q[1] for q in g],0);gb[j]=(*c,max(np.linalg.norm(q[1]-c)+q[2] for q in g)+.03)
    id=np.zeros((h,w),np.int32);mat=np.zeros((h,w),np.uint8);tz=np.zeros((h,w),np.float32);no=np.zeros((h,w,3),np.float32);he=np.zeros((h,w),np.uint8);l=np.float32([*norm(li),grenze]);c_=lambda a:a.ctypes.data_as(ctypes.c_void_p);so.rendern(A,len(ps),c_(g0),c_(g1),c_(gb),n,c_(cam),c_(l),w,h,c_(id),c_(mat),c_(tz),c_(no),c_(he),schatten)
    he=cv2.medianBlur(he,int(3*ss)|1);tab=np.zeros((len(farb)+1,2,3),np.uint8);lin=np.zeros((len(farb)+1,3),np.uint8)
    for j,(a,b,c) in enumerate(farb): tab[j+1,1],tab[j+1,0],lin[j+1]=hx(a),hx(b),hx(c)
    im=tab[mat,he];da=mat>0;b2=cv2.resize(bg,(w,h),interpolation=cv2.INTER_LINEAR);im=np.where(da[...,None],im,b2)
    # lines: outline, one thing before another, an edge in the form
    def kante(f): e=np.zeros((h,w),np.uint8);e[:,1:]|=f(np.s_[:,1:],np.s_[:,:-1]);e[1:]|=f(np.s_[1:],np.s_[:-1]);return e
    aus=kante(lambda a,b:(da[a]!=da[b]).astype(np.uint8));inn=kante(lambda a,b:((id[a]!=id[b])&da[a]&da[b]).astype(np.uint8))
    tf=np.minimum(tz,99.);sprung=kante(lambda a,b:((np.abs(tf[a]-tf[b])>.055*np.minimum(tf[a],tf[b]))&da[a]&da[b]).astype(np.uint8));fal=kante(lambda a,b:(((no[a]*no[b]).sum(-1)<falte)&da[a]&da[b]).astype(np.uint8))
    k=lambda d:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(1,int(round(d*ss)))|1,)*2);mk=lambda e,d:cv2.GaussianBlur(cv2.dilate(e,k(d)).astype(np.float32),(0,0),.7*ss)
    A1=np.maximum(mk(aus,dick[0]),mk(sprung,dick[0]*.8));A2=mk(cv2.max(inn,fal),dick[1]);A2=np.clip(A2,0,1)*.92
    mm=cv2.dilate(mat,k(dick[0]));lc=lin[mm].astype(np.float32);f=im.astype(np.float32)
    for q in(A2,A1): q=np.clip(q,0,1)[...,None];f=f*(1-q)+lc*q
    o=cv2.resize(np.clip(f,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_AREA);return o
# ------------------------------------------------------------------ the boar
HAUT,BAUCH,MAEHNE,ZAHN,AUGE,RACHEN,NASE,ZUNGE,LOCH=range(9)
def achse(o,ziel,pol):
    """a frame at o whose -y goes to ziel; its z leans to pol"""
    y=-norm(np.array(ziel,float)-o);z=np.array(pol,float);z=z-y*(z@y);z=norm(z) if np.linalg.norm(z)>1e-4 else norm(np.cross([1,0,0],y));m=np.eye(4);m[:3,0]=np.cross(y,z);m[:3,1]=y;m[:3,2]=z;m[:3,3]=o;return m
def gelenk(o,ziel,pol,a,b):
    """two bones from o to ziel. pol: where the joint points. gives both frames"""
    o=np.array(o,float);z=np.array(ziel,float);d=z-o;l=np.linalg.norm(d);L=min(l,(a+b)*.995);u=d/l;q=(a*a-b*b+L*L)/(2*L);h=math.sqrt(max(0,a*a-q*q));p=np.array(pol,float);p=p-u*(p@u);p=norm(p) if np.linalg.norm(p)>1e-4 else np.array([0,1.,0]);k=o+u*q+p*h;e=o+u*L;return achse(o,k,-p),achse(k,e,-p)
def keiler(D):
    """D: root, spine, chest, head, jaw, arm l/r (shoulder, elbow, wrist, how closed the hand is), leg l/r"""
    K=Koerper();g=lambda n,d:D.get(n,d);W=T(*g('wo',(0,1.22,0)))@R(*g('dreh',(0,0,0)));M=W@R(*g('taille',(8,0,0)))@T(0,.30,0);C=M@R(*g('brust',(14,0,0)))@T(0,.48,0)
    vorn=dict(mat2=BAUCH,cut=(0,-.12,1.,.16))
    K.ei('huefte',W,(0,.02,0),(.46,.34,.36),mat2=BAUCH,cut=(0,0,1.,.20));K.ei('rumpf',M,(0,-.02,.03),(.54,.46,.44),k=.2,**vorn);K.ei('rumpf',C,(0,0,0),(.80,.62,.56),k=.22,**vorn);K.ei('rumpf',C,(0,.36,-.22),(.72,.44,.46),k=.2)
    for s in(-1,1): K.ei('pec%d'%s,C,(s*.33,.12,.36),(.38,.29,.26),rot=(-10,s*22,s*-8),mat=BAUCH);K.ei('lat%d'%s,C,(s*.60,-.16,-.10),(.26,.52,.40),rot=(0,0,s*-14));K.kegel('trapez%d'%s,C,(s*.60,.40,-.06),(s*.10,.52,.34),.24,.19)
    for q in(-1,1): K.ei('blatt%d'%q,C,(q*.34,.22,-.50),(.27,.34,.17),rot=(12,q*-20,q*10));K.ei('ruecken%d'%q,M,(q*.17,.12,-.34),(.15,.46,.15),rot=(4,0,q*-3));K.ei('gesaess%d'%q,W,(q*.22,-.05,-.20),(.26,.27,.24))
    K.kegel('schwanz',W,(0,.14,-.34),(.05,-.16,-.62),.075,.05,k=0);K.kegel('schwanz',W,(.05,-.16,-.62),(.12,-.30,-.58),.05,.085,mat=MAEHNE,k=.02)
    # belly: folds
    for i in range(2): K.ei('falte%d'%i,M,(0,.10-.26*i,.25-.02*i),(.36-.03*i,.17,.23),mat=BAUCH)
    for i in range(8):
        m=C if i<6 else M;p=[(0,.56,.22),(0,.70,.00),(0,.70,-.24),(0,.56,-.46),(0,.34,-.60),(0,.08,-.62),(0,.22,-.42),(0,-.06,-.40)][i];sp=[(0,.86,.26),(0,1.12,-.06),(0,1.16,-.50),(0,.92,-.86),(0,.54,-1.06),(0,.12,-1.00),(0,.16,-.74),(0,-.18,-.66)][i];K.kegel('kamm%d'%i,m,p,sp,.21-.010*i,.015,mat=MAEHNE,sc=(.46,1,1),band=2.,zig=.5)
    # the head sits low, in front
    kp=g('kopf',(0,0,0));kv=g('kv',(0,0,0));H=C@T(kv[0],.36+kv[1],.50+kv[2])@R(kp[0]-(g('dreh',(0,0,0))[0]+g('taille',(8,0,0))[0]+g('brust',(14,0,0))[0]),kp[1],kp[2]);K.kegel('hals',C,(0,.26,.12),(kv[0],.34+kv[1],.50+kv[2]),.36,.27);K.kasten('schaedel',H,(0,.05,.16),(.25,.22,.25),r=.10,spitz=(.12,.0,0));K.kasten('schaedel',H,(0,-.075,.46),(.175,.125,.24),r=.07,k=.06,spitz=(.10,.18,.12))
    K.kasten('ruessel',H,(0,-.055,.715),(.140,.112,.045),r=.04,mat=NASE,rot=(-8,0,0))
    for s in(-1,1): K.ei('nl%d'%s,H,(s*.058,-.05,.765),(.027,.038,.02),mat=LOCH)
    b=g('braue',18)
    for s in(-1,1):
        K.kasten('braue%d'%s,H,(s*.155,.205,.35),(.135,.055,.105),r=.03,rot=(18,s*16,s*b));K.ei('auge%d'%s,H,(s*.185,.115,.375),(.082,.058*g('auf',1.),.050),rot=(0,s*24,s*b*.6),mat=AUGE);K.ei('pup%d'%s,H,(s*.172,.112,.428),(.017,.040*g('auf',1.),.010),mat=LOCH)
        K.kegel('ohr%d'%s,H,(s*.23,.20,.02),(s*.50,.40+g('ohr',0.)*.1,-.16),.12,.015,sc=(1,1,.38),x=(0,1,0));K.ei('backe%d'%s,H,(s*.22,-.10,.18),(.13,.17,.19))
    J=H@T(0,-.13,.04)@R(g('maul',4));K.kasten('kiefer',J,(0,-.085,.33),(.185,.075,.30),r=.05,spitz=(0,.22,0));K.kasten('kiefer',J,(0,-.11,.10),(.20,.09,.16),r=.05,k=.05);K.kasten('rachen',H,(0,-.16,.32),(.165,.055,.28),r=.03,mat=RACHEN);K.kasten('rachen',J,(0,-.02,.28),(.15,.03,.27),r=.02,mat=RACHEN,k=.02);K.ei('zunge',J,(0,.02,.34),(.10,.045,.22),mat=ZUNGE)
    for s in(-1,1):
        K.kegel('hauer%d'%s,J,(s*.165,-.03,.50),(s*.25,.12,.58),.052,.040,mat=ZAHN);K.kegel('hauer%d'%s,J,(s*.25,.12,.58),(s*.235,.30,.55),.040,.006,mat=ZAHN,k=.02)
        for i in range(3): K.kasten('zo%d%d'%(s,i),H,(s*(.135-.012*i),-.205,.36+.10*i),(.020,.040,.040),r=.012,mat=ZAHN)
        for i in range(2): K.kasten('zu%d%d'%(s,i),J,(s*(.045+.075*i),.015,.585-.03*i),(.034,.045,.016),r=.010,mat=ZAHN)
        for i in range(2): K.kasten('zf%d%d'%(s,i),H,(s*(.04+.072*i),-.205,.665-.03*i),(.032,.042,.016),r=.010,mat=ZAHN)
    for s,n in((1,'l'),(-1,'r')):
        A=g('arm_'+n,((s*1.05,.95,.30),(s*.5,0,-1),(0,0,0),.4));so_=C@T(s*(.76+g('schulter_'+n,0.)*.05),.30+g('schulter_'+n,0.)*.14,-.02);GF=T(g('wo',(0,1.22,0))[0],0,g('wo',(0,1.22,0))[2])@R(0,g('dreh',(0,0,0))[1],0);sch,E=gelenk(so_[:3,3],(GF@[*A[0],1])[:3],GF[:3,:3]@np.array(A[1],float),.66,.70);K.ei('deltoid'+n,sch,(s*.05,-.04,0),(.35,.36,.35));K.kegel('oberarm'+n,sch,(0,-.10,0),(0,-.64,0),.235,.20);K.ei('bizeps'+n,sch,(0,-.36,.10),(.19,.25,.20),mat2=BAUCH,cut=(-s*1.,0,.4,.10))
        K.kegel('unterarm'+n,E,(0,-.02,0),(0,-.62,0),.215,.285,band=4.2,zig=.16,ab=(-.5,.5) if 0 else ((.02,.48) if s>0 else (-.48,-.02)),mat2=BAUCH,cut=(-s*1.,0,.15,.13));K.ei('ellbogen'+n,E,(0,.02,-.10),(.15,.16,.14))
        h=E@T(0,-.70,0)@R(*A[2]);f=A[3];K.kasten('hand'+n,h,(0,-.13,0),(.235,.175,.135),r=.06,spitz=(-.0,0,0))
        for i in range(3):
            q=h@T((i-1)*.158,-.29,.02)@R(-8-f*88,0,(i-1)*7*(1-f));K.kasten('f%s%d'%(n,i),q,(0,-.085,0),(.072,.115,.082),r=.035);q=q@T(0,-.185,0)@R(-10-f*92,0,0);K.kasten('f%s%d'%(n,i),q,(0,-.065,0),(.064,.095,.072),r=.034,k=.02);f<.6 and K.kegel('kr%s%d'%(n,i),q,(0,-.13,0),(0,-.25,-.02),.045,.008,mat=ZAHN)
        q=h@T(-s*.22,-.10,.07)@R(-20-f*30,s*(20+30*f),-s*(46-30*f));K.kasten('d'+n,q,(0,-.10,0),(.068,.125,.075),r=.034);q=q@T(0,-.20,0)@R(-10-50*f,0,s*20*f);K.kasten('d'+n,q,(0,-.06,0),(.060,.085,.064),r=.032,k=.02)
        B=g('bein_'+n,((s*.36,.18,.05),(0,s*14)));hf_=(W@[s*.27,-.10,0,1])[:3];hf,u=gelenk(hf_,B[0],GF[:3,:3]@np.array([s*.35,0,1.]),.54,.52);hf[:3,0:3]=hf[:3,0:3]@np.diag([-1,1,-1]);u[:3,0:3]=u[:3,0:3]@np.diag([-1,1,-1]);K.kegel('schenkel'+n,hf,(0,0,0),(0,-.50,.02),.32,.235);K.kegel('wade'+n,u,(0,0,0),(0,-.44,0),.215,.165);K.ei('wadm'+n,u,(0,-.17,-.09),(.15,.21,.14));K.ei('knie'+n,u,(0,.02,.12),(.15,.17,.13));fu=T(*(u@[0,-.52,0,1])[:3])@R(B[1][0],B[1][1],0);K.kasten('fuss'+n,fu,(0,-.08,.12),(.20,.10,.28),r=.06,spitz=(.1,0,.2))
        for i in range(2): K.kasten('huf%s%d'%(n,i),fu,((i-.5)*.20,-.11,.42),(.095,.075,.12),r=.035,mat=MAEHNE,spitz=(0,.2,.3))
    return K
if __name__=='__main__':
    bg=np.zeros((1080,1920,3),np.uint8);bg[:]=hx('#10142A');bs=[]
    for D,c in((dict(),kamera((0,1.9,5.2),(0,1.45,0),2.0)),(dict(dreh=(0,40,0),maul=26,arm_l=((.9,1.7,1.0),(1,-.4,-.4),(0,0,0),1.),arm_r=((-1.5,1.5,.3),(-.5,-1,-.4),(0,0,0),0.)),kamera((.6,1.0,4.0),(0,1.6,0),1.6)),(dict(dreh=(0,200,0),bein_l=((-.36,.18,0),(0,200)),bein_r=((.36,.18,0),(0,200))),kamera((0,2.2,5.0),(0,1.5,0),2.0)),(dict(dreh=(0,90,0),brust=(34,0,0),bein_l=((.2,.18,-.36),(0,90)),bein_r=((-.3,.18,.36),(0,90))),kamera((0,1.5,5.2),(0,1.4,0),2.0))): bs.append(zeichne(keiler(D),c,bg))
    a=np.vstack([np.hstack(bs[:2]),np.hstack(bs[2:])]);cv2.imwrite('/tmp/keiler.jpg',cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)[...,::-1])
