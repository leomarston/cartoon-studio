"""leben.py: what makes a drawing move. Heads that turn, backs that bend, arms with an elbow, hair that comes late.
Times are pictures (24 a second); acting is drawn on twos, fast things on ones."""
from lennon import *
import kid,json,soundfile as sf
from vorspann import spur,io,aus,ein,mix
lin=lambda u:u
def rueck(u,s=1.6): u=u-1;return u*u*((s+1)*u+s)+1            # shoots over and comes back
def feder_(u): return 1-math.exp(-5.2*u)*math.cos(9.5*u)     # rings
def kurve(N,K,vor=io):
    """[(picture, value, how)] -> one value for every picture. No third: eases"""
    return np.array([spur([k if len(k)>2 else (*k,vor) for k in K],f) for f in range(N)],float)
def spuren(N,**K): return {n:(kurve(N,k) if isinstance(k,list) else np.full(N,float(k))) for n,k in K.items()}
def nach(x,k=.16,d=.72,g=1.):
    """what hangs on something: a spring. Gives how far it's BEHIND"""
    p=x[0];v=0.;o=np.zeros(len(x))
    for i,t in enumerate(x): v=v*d+(t-p)*k;p+=v;o[i]=(p-t)*g
    return o
def spaeter(x,n): return np.concatenate([np.full(n,x[0]),x[:-n]]) if n else x
TD='/home/claude/test/demo/'
def stimme(z,N,ab,TD=TD):
    """how loud he is, 0..1, for every picture, and where the stresses are"""
    x,sr=sf.read(TD+z+'.wav');x=x if x.ndim==1 else x.mean(1);w=sr/24.;e=np.zeros(N);n=int(len(x)/w)
    for i in range(n):
        if 0<=ab+i<N: q=x[int(i*w):int((i+1)*w)];e[ab+i]=math.sqrt((q*q).mean()+1e-12)
    e/=np.percentile(e[e>0],92) if (e>0).any() else 1.;e=np.clip(e,0,1.3);l=np.convolve(e,[.25,.5,.25],'same');s=np.convolve(e,np.ones(9)/9,'same');return l,np.clip(l-s,0,1)*1.6
# ---- the head: a ball with a face on it
def dreh(yaw,pit,x0=950.,y0=290.,rx=182.,ry=262.):
    sy,cy=math.sin(math.radians(yaw)),math.cos(math.radians(yaw));sp,cp=math.sin(math.radians(pit)),math.cos(math.radians(pit))
    def f(P):
        u=(P[:,0]-x0)/rx;v=(P[:,1]-y0)/ry;z=np.sqrt(np.clip(1-u*u-v*v,0,1));X=u*cy+z*sy;Z=-u*sy+z*cy;Y=v*cp+z*sp*.8;P[:,0]=x0+X*rx;P[:,1]=y0+Y*ry;return P
    return f
def kopf3(b,art='l',x=606,y=524,k=.92,r=0.,yaw=0.,pit=0.,m=0,auf=1.,zug=(0.,0.),st=1.,**f):
    """yaw: + turns to the right of the picture. pit: + looks down. zug: how far the hair is behind. st: stretched (>1) or squashed"""
    kid.AUF[0]=auf;kid.HAARZUG[:]=zug;f={q:v for q,v in f.items() if q in kid.KOPF[art].__code__.co_varnames[1:kid.KOPF[art].__code__.co_argcount]}
    b.push(x-950,y-514,k,r,950,514,1/math.sqrt(st),st);b.biege(dreh(yaw,pit));kid.KOPF[art](b,m=int(m),**f);b.entbiege();b.pop();kid.AUF[0]=1.;kid.HAARZUG[:]=(0.,0.)
# ---- the back: bends from the belt up
def beuge(g,x0=612.,y0=1100.,h=620.,heb=0.,atem=0.):
    """g: degrees at the shoulders. heb: shoulders up (pixels)"""
    a=math.radians(g)
    def f(P):
        t=np.clip((y0-P[:,1])/h,0,1.15);w=a*t*.5;l=(y0-P[:,1]);X=P[:,0]-x0;c,s=np.cos(a*t),np.sin(a*t);nx=x0+np.sin(w)*l+X*c;ny=y0-np.cos(w)*l+X*s;ny-=heb*np.clip((t-.45)/.4,0,1);nx+=np.sign(X)*atem*np.clip(1-np.abs(t-.62)/.4,0,1);P[:,0]=nx;P[:,1]=ny;return P
    return f
def punkt(fn,x,y): q=fn(np.array([[x,y]],float));return float(q[0,0]),float(q[0,1])
# ---- arms
def ellbogen(S,H,l1,l2,seite=0,aussen=-1):
    """where the elbow goes. seite 0: down and away from the body"""
    S,H=np.array(S,float),np.array(H,float);d=H-S;L=np.hypot(*d);L2=min(max(L,60.),(l1+l2)*.995);a=(l1*l1-l2*l2+L2*L2)/(2*L2+1e-6);h=math.sqrt(max(0,l1*l1-a*a));u=d/(L+1e-6);n=np.array([-u[1],u[0]])
    if not seite: seite=max((1,-1),key=lambda q:(S+u*a+n*h*q)[1]+aussen*.8*(S+u*a+n*h*q)[0])
    return S+u*a+n*h*seite,S+u*L2
def _pf(P): return seg(P,True)
def aermel(b,S,E,H,w=(74,58,46),hinten=0,band=1):
    """a sleeve: upper arm and forearm, joined into one outline; a corner on the elbow, a fold inside"""
    c,cs=(JAS,'#8a3a10') if hinten else (JA,JAS);A,K,Z=[np.array(p,float) for p in(S,E,H)];nn=lambda v:np.array([-v[1],v[0]])/(np.linalg.norm(v)+1e-6);n1,n2=nn(K-A),nn(Z-K);cr=(K-A)[0]*(Z-K)[1]-(K-A)[1]*(Z-K)[0];s=-1 if cr>0 else 1;m=n1+n2;m=m/(np.linalg.norm(m)+1e-6) if np.linalg.norm(m)>.2 else (K-A)/np.linalg.norm(K-A)*s;u1,u2=(K-A)/(np.linalg.norm(K-A)+1e-6),(Z-K)/(np.linalg.norm(Z-K)+1e-6);v=u2;q=lambda p:(float(p[0]),float(p[1]))
    O=_pf([q(A-u1*w[0]*.95),q(A-u1*w[0]*.6+n1*w[0]*.8),q(A+n1*w[0]),q((A+K)/2+n1*(w[0]+w[1])*.52),(*q(K+n1*w[1]),1),(*q(K+u1*w[1]*.3),1),(*q(K-n1*w[1]),1),q((A+K)/2-n1*(w[0]+w[1])*.52),q(A-n1*w[0]),q(A-u1*w[0]*.6-n1*w[0]*.8)]);U=_pf([(*q(K+n2*w[1]),1),q((K+Z)/2+n2*(w[1]*.56+w[2]*.52)),(*q(Z+n2*w[2]*1.05),1),(*q(Z-n2*w[2]*1.05),1),q((K+Z)/2-n2*(w[1]*.56+w[2]*.52)),(*q(K-n2*w[1]),1),(*q(K-u2*w[1]*.3),1)])
    bend=abs(cr)/(np.linalg.norm(K-A)*np.linalg.norm(Z-K)+1e-6);T=_pf([(*q(K+s*n1*w[1]*.98),1),(*q(K+s*m*w[1]*(1.02+.42*bend)),1),(*q(K+s*n2*w[1]*.98),1),(*q(K),1)]);g=skia.Op(skia.Op(O,U,skia.PathOp.kUnion_PathOp),T,skia.PathOp.kUnion_PathOp)
    pa=lambda c_:skia.Paint(Color=col(c_),AntiAlias=True);st=lambda k_:skia.Paint(Color=col(b.ink),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=b.lw*k_/b.k,StrokeJoin=skia.Paint.kMiter_Join,StrokeMiter=3);b.c.drawPath(g,pa(c));b.c.save();b.c.clipPath(g,skia.ClipOp.kIntersect,True);l=lambda p,o:p+np.array([o*.62,o*.78])
    if band: L1=np.linalg.norm(K-A);q0,q1=A+u1*L1*.44,A+u1*L1*.70;b.c.save();b.c.clipPath(O,skia.ClipOp.kIntersect,True);B=_pf([(*q(p),1) for p in(q0+n1*120,q0-n1*120,q1-n1*120,q1+n1*120)]);b.c.drawPath(B,pa(WES if hinten else WE));b.c.restore()
    def dunkel(P,wa,c0,c1,b0=None):
        X,Y=P;d=(Y-X)/(np.linalg.norm(Y-X)+1e-6);k=wa*.30;sh=_pf([(*q(l(X-d*wa,k)),1),q(l((X+Y)/2,k*1.25)),(*q(l(Y+d*wa*.4,k)),1),(*q(l(Y+d*wa*.4,wa*5)),1),(*q(l(X-d*wa,wa*5)),1)]);b.c.drawPath(sh,pa(c0));
        if b0 is not None: b.c.save();b.c.clipPath(b0,skia.ClipOp.kIntersect,True);b.c.drawPath(sh,pa(c1));b.c.restore()
    b.c.save();b.c.clipPath(O,skia.ClipOp.kIntersect,True);dunkel((A,K),w[0]*.9,cs,'#77798c' if hinten else WES,B if band else None);b.c.restore();b.c.save();b.c.clipPath(U,skia.ClipOp.kIntersect,True);b.c.drawPath(U,pa(c));dunkel((K,Z),w[1]*.85,cs,cs);b.c.restore()
    if band:
        b.c.save();b.c.clipPath(O,skia.ClipOp.kIntersect,True);b.c.clipPath(U,skia.ClipOp.kDifference,True)
        for p in(q0,q1): b.line([q(p+n1*120),q(p-n1*120)],.95,ends=(1,1))
        b.c.restore()
    b.c.restore();b.c.drawPath(g,st(1.))
    i=K-s*m*w[1]*(.92-.1*bend);bend>.25 and b.line([q(i),q(i+s*m*w[1]*.55+u2*w[1]*.12),q(i+s*m*w[1]*1.05+u2*w[1]*.1)],1.,ends=(.9,.15));b.line([q(K+s*n2*w[1]*.55+u2*w[1]*.7),q(K+s*n2*w[1]*.2+u2*w[1]*.95)],.8)
    # the seam: no line where the sleeve grows out of the jacket
    b.oval(A[0]+(26 if not hinten else -26),A[1]+4,w[0]*.86,w[0]*.80,c,rot=math.degrees(math.atan2(u1[1],u1[0])));z_=nn(v);b.fill([(*q(Z-z_*w[2]*1.12-v*6),1),(*q(Z+z_*w[2]*1.12-v*6),1),(*q(Z+z_*w[2]*1.08+v*34),1),(*q(Z-z_*w[2]*1.08+v*34),1)],WE,sh=[([(*q(l(Z-v*50,6)),1),(*q(l(Z+v*80,6)),1),(*q(l(Z+v*80,200)),1),(*q(l(Z-v*50,200)),1)],WES)]);return Z+v*30,math.degrees(math.atan2(v[1],v[0]))+90
def hand_zeig(b,daumen=0):
    """fist, one finger out (up, away from the wrist). daumen: the thumb out instead"""
    for x,h in((37,2),(0,-4),(-37,-2))[: 3 if not daumen else 3]: b.fill([(x,-128,1),(x-3,-182+h),(x+6,-200+h,1),(x+34,-202+h,1),(x+41,-182+h),(x+38,-122,1)],SK,sh=[([(x-6,-158+h*.4,1),(x+46,-164+h*.4,1),(x+46,-110,1),(x-6,-110,1)],SKS)])
    if daumen: b.fill([(-74,-128,1),(-77,-186),(-68,-208,1),(-40,-210,1),(-33,-186),(-36,-122,1)],SK,sh=[([(-80,-160,1),(-28,-166,1),(-28,-110,1),(-80,-110,1)],SKS)])
    else: b.fill([(-76,-130,1),(-84,-210),(-80,-300),(-66,-336,1),(-44,-334,1),(-34,-300),(-36,-210),(-34,-126,1)],SK,sh=[([(-50,-340,1),(-52,-220,1),(-48,-120,1),(-20,-120,1),(-20,-340,1)],SKS)]);b.line([(-80,-222),(-60,-228),(-40,-222)],.7)
    b.fill([(-50,14,1),(-74,-60),(-76,-134,1),(-30,-142,1),(40,-138,1),(80,-130,1),(98,-90,1),(100,-50,1),(60,16,1)],GL,sh=[([(40,-190,1),(30,-100,1),(56,-60,1),(10,20,1),(110,20,1),(110,-190,1)],GLS)]);b.fill([(-54,-10,1),(64,-8,1),(62,22,1),(-50,20,1)],ME,.9,sh=[([(20,-20,1),(70,-20,1),(70,30,1),(14,30,1)],MES)])
    if daumen: b.fill([(60,-56,1),(104,-84),(150,-150,1),(172,-160,1),(188,-140,1),(170,-92),(128,-40),(80,0,1)],SK,sh=[([(182,-160,1),(150,-100,1),(90,-20,1),(90,10,1),(200,-90,1)],SKS)])
    else: b.fill([(98,-64,1),(94,-108),(60,-134),(4,-140,1),(-16,-126,1),(-12,-104,1),(30,-100),(56,-82),(70,-50,1)],SK,sh=[([(-26,-112,1),(30,-112,1),(70,-92,1),(84,-40,1),(40,-40,1),(-26,-98,1)],SKS)])
def hand_griff(b,x,y,r=0.):
    """on the knob, turned with it"""
    b.push(x,y,1.,r)
    b.fill([(-172,-24,1),(-136,-38,1),(-104,80,1),(-140,96,1)],WE,sh=[([(-160,30,1),(-110,24,1),(-90,100,1),(-150,110,1)],WES)])
    # thumb on top, fingers round the edge, back of the glove to us
    b.fill([(-88,-30,1),(-60,-74),(-14,-96,1),(28,-92,1),(38,-72,1),(18,-58,1),(-24,-54),(-54,-18,1)],SK,sh=[([(-90,-16,1),(-50,-52,1),(40,-72,1),(40,-40,1),(-60,0,1)],SKS)]);b.line([(16,-90),(26,-78),(20,-64)],.75)
    Fi=[([(-46,52,1),(-8,58),(18,68,1),(34,90,1),(20,108,1),(-10,104,1),(-56,86,1)],1),([(-44,20,1),(10,24),(44,36,1),(58,60,1),(44,80,1),(12,76),(-50,58,1)],0),([(-46,-12,1),(10,-8),(50,2,1),(66,28,1),(52,48,1),(14,42),(-48,28,1)],0),([(-54,-40,1),(-4,-40),(40,-32,1),(58,-8,1),(46,12,1),(8,8),(-52,-2,1)],0)]
    for Q,d in Fi: o=Q[2];b.fill(Q,SKS if d else SK,sh=() if d else [([(o[0]-6,o[1]-8,1),(o[0]+60,o[1]-8,1),(o[0]+60,o[1]+70,1),(o[0]-26,o[1]+44,1)],SKS)]);b.line([(o[0]-10,o[1]),(o[0]-18,o[1]+18),(o[0]-14,o[1]+34)],.7)
    b.fill([(-142,-34,1),(-100,-52),(-52,-44,1),(-34,-22),(-32,4),(-26,30),(-36,56),(-44,88,1),(-108,84,1)],GL,sh=[([(-140,50,1),(-80,36,1),(-20,30,1),(-20,100,1),(-120,100,1)],GLS)]);b.fill([(-116,-24,1),(-62,-26,1),(-52,34,1),(-102,40,1)],ME,.9,sh=[([(-110,12,1),(-50,6,1),(-46,50,1),(-110,50,1)],MES),([(-112,-20,1),(-98,-21,1),(-92,8,1),(-106,10,1)],MEH)]);b.pop()
HAND=dict(offen=lambda b:hand_offen(b),halb=lambda b:hand_faust(b,1),faust=lambda b:hand_faust(b,0),zeig=lambda b:hand_zeig(b),daumen=lambda b:hand_zeig(b,1))
def arm3(b,S,H,seite=0,l=(262,250),w=(74,60,46),hand='faust',hr=0.,k=.86,spiegel=1,hinten=0,vor=None):
    """shoulder to hand. hr: the hand's own turn. vor: something he holds (drawn before the fingers)"""
    E,Z=ellbogen(S,H,*l,seite,1 if hinten else -1);X,a=aermel(b,S,E,Z,w,hinten);b.push(X[0],X[1],k,a+hr,0,0,spiegel,1.);vor and vor(b);HAND[hand](b);b.pop()
def held3(b,K,g=0.,heb=0.,atem=0.,dx=0.,w=0.,glut=0.,links=None,rechts=None,vorher=None,nachher=None):
    """the big shot, alive. K: head (kopf3). g: how he bends. links/rechts: dict for arm3 (S is given), 'huefte', or None (hangs)"""
    B=beuge(g,heb=heb,atem=atem);b.biege(B)
    if links is None: arm_unten(b,dx)
    if rechts in(None,'huefte'): arm_huefte(b,dx)
    rumpf_o(b,dx,w,glut);b.entbiege()
    if vorher: vorher(b)
    nx,ny=punkt(B,612+dx,512);KK={**K};KK['x']=nx+K.get('x',0.);KK['y']=ny+12+K.get('y',0.);KK['r']=K.get('r',0.)+g*.8
    if isinstance(rechts,dict): S=punkt(B,846+dx,650);R_=dict(rechts);R_.setdefault('hinten',1);R_.setdefault('spiegel',-1)
    if isinstance(rechts,dict) and not rechts.get('vorn'): R_.pop('vorn',0);arm3(b,S,**R_)
    kopf3(b,**KK)
    if isinstance(rechts,dict) and rechts.get('vorn'): R_.pop('vorn',0);arm3(b,S,**R_)
    if isinstance(links,dict):
        S=punkt(B,352+dx,668)
        if 'griff' in links: rr=links['griff'];gx,gy=punkt(B,612+dx*.45,846);c_,s_=math.cos(math.radians(rr)),math.sin(math.radians(rr));W_=(gx-138*c_-30*s_,gy-138*s_+30*c_);E,Z=ellbogen(S,W_,262,250,0,-1);aermel(b,S,E,Z);hand_griff(b,gx,gy,rr)
        else: arm3(b,S,**links)
    if nachher: nachher(b,B)
if __name__=='__main__':
    L=[]
    def z(fn): b=Blatt(lw=3.3,ink=INK);b.push(420,0);fn(b);b.pop();bg=np.zeros((1080,1920,3),np.uint8);bg[:]=(64,150,150);L.append(cv2.resize(auf(bg,b.a),(640,360),interpolation=3))
    for y in(-24,-10,10,24): z(lambda b:held3(b,dict(art='l',yaw=y,pit=0,m=2 if y>0 else 0,auf=.7),g=y*.3,links=dict(H=(420+y*4,800-y*4),hand='daumen' if y>0 else 'faust'),rechts='huefte'))
    z(lambda b:held3(b,dict(art='l',pit=16,zug=(20,-10)),g=-8,heb=20,links=dict(H=(150,420),hand='offen'),rechts=dict(H=(1080,480),hand='zeig')))
    z(lambda b:held3(b,dict(art='r',pit=-14,zu=.5),g=10,links=dict(H=(560,860),hand='faust'),rechts=dict(H=(760,900),hand='offen',vorn=1)))
    z(lambda b:held3(b,dict(art='r',yaw=-18,m=1,auf=1.4),g=0,links=dict(H=(200,700),hand='zeig')))
    z(lambda b:held3(b,dict(art='r',yaw=14,m=4,boese=-.6,st=1.06),g=4,links=dict(H=(-60,560),hand='offen')))
    z(lambda b:held3(b,dict(art='v'),g=0,links=dict(H=(420,560),hand='halb')))
    cv2.imwrite('/tmp/le.jpg',np.vstack([np.hstack(L[i:i+3]) for i in range(0,9,3)])[...,::-1],[1,92])
