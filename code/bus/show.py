"""show.py: how the last bus moves. One picture is one drawing board: places are pictures on it, whoever acts is drawn fresh.
Act: eyes first, then the head, the body, the arms, the cap last"""
from bg import *
def img(n): a=cv2.imread(OUT+n,-1);a=cv2.cvtColor(a,cv2.COLOR_BGR2BGRA) if a.shape[2]==3 else a;return skia.Image.fromarray(a,skia.kBGRA_8888_ColorType)
IM={};SMP=skia.SamplingOptions(skia.FilterMode.kLinear)
def pic_(n):
    if n not in IM: IM[n]=img('bus_%s.png'%n)
    return IM[n]
def kv(K,t): return Ch(*[(k[0],float(k[1]),K[i+1][0]-k[0] if i+1<len(K) else 1,'soft') for i,k in enumerate(K)])(t) if 0 else (lambda i:K[-1][1] if t>=K[-1][0] else K[0][1] if t<=K[0][0] else (lambda a,b,u:a[1]+(b[1]-a[1])*u*u*(3-2*u))(K[i-1],K[i],(t-K[i-1][0])/(K[i][0]-K[i-1][0])))(next((j for j,k in enumerate(K) if k[0]>t),0))
FR=dict(lid=2.5,low=2.5,px=3,py=3,ang=2,brow=2,pr=2,eye=2,head=.8,tilt=.8,yaw=1.2,nod=1.,hl=-1.4,hr=-1.4,al=-2.4,ar=-2.4,cap=-2.5)
class Act:
    """keys: (picture, pose or function of t, how long, how). what a pose doesn't say is as in the base"""
    def __init__(s,base,K,x=0.,y=0.,sc=1.,face=1,fn=None,breath=1.,seed=0):
        s.b=base;s.T=Ch(*[(k[0],s.w(k[1]))+tuple(k[2:]) for k in K]);s.x=x if callable(x) else lambda t:x;s.y=y if callable(y) else lambda t:y;s.sc=sc;s.f=face if callable(face) else lambda t:face;s.fn=fn;s.br=breath;s.sd=seed;s.C={};s.st=(None,0.,0.,0.,0.,0.)
    def w(s,p): fz=lambda d:{k:(float(v) if isinstance(v,int) and not isinstance(v,bool) and k not in('punch','kn','dl','dr','bl','br') else tuple(float(z) for z in v) if isinstance(v,(tuple,list)) and v and not isinstance(v[0],(tuple,list)) else v) for k,v in {**s.b,**d}.items()};return (lambda t:fz(p(t))) if callable(p) else fz(p)
    def at(s,t):
        if t in s.C: return s.C[t]
        q=dict(s.T(t));S_={}
        for k,d in FR.items():
            if k in q: S_.setdefault(d,s.T(t+d));q[k]=S_[d].get(k,q[k])
        b=sin(2*pi*(t+s.sd)/52.)*s.br
        if 'chest' in q:
            q['chest']=(q['chest'][0],q['chest'][1]-2.2*b);q['head']=(q['head'][0]+.8*sin(t*.06+s.sd),q['head'][1]-3.*b);q['stache']=q.get('stache',0.)+.12*b
            # cap and coat come after everybody else
            hx,hy=s.x(t)+q['head'][0]*s.f(t),s.y(t)+q['head'][1];p=s.C.get(t-1)
            if p: vx,vy=hx-p['_h'][0],hy-p['_h'][1];cy,cv=p['_c'];ax=vx*s.f(t)-p['_v'][0];cv=cv*.55-cy*.42+(p['_v'][1]-vy)*.38;cy=cy+cv;cw,cd=p['_w'];cd=cd*.6+(-vx*s.f(t)*.045-cw)*.35;cw+=cd;q['cap']=(q['cap'][0],q['cap'][1]+min(0.,cy*1.),q['cap'][2]+max(-.1,min(.1,cy*.004)));q['coat']=q['coat']+max(-1.2,min(1.2,cw));q['_h'],q['_v'],q['_c'],q['_w']=(hx,hy),(vx*s.f(t),vy),(cy,cv),(cw,cd)
            else: q['_h'],q['_v'],q['_c'],q['_w']=(hx,hy),(0.,0.),(0.,0.),(0.,0.)
        elif 'ears' in q: q['ears']=q['ears']+.10*b
        q['at']=(0.,0.);q['face']=1
        if s.fn: q.update(s.fn(t,q))
        s.C[t]=q;return q
    def pre(s,t):
        for k in range(max(0,t-14),t): s.at(k)
        return s.at(t)
    def draw(s,c,t,who=None,**k):
        q={**s.pre(t),**k};q={a:b for a,b in q.items() if a[0]!='_'};c.save();c.translate(float(s.x(t)),float(s.y(t)));c.scale(float(s.sc*s.f(t)),float(s.sc));o=(who or schaffner)(c,q,t=t);c.restore();return o
    def world(s,p,t): return s.x(t)+p[0]*s.sc*s.f(t),s.y(t)+p[1]*s.sc
def board(f,back='#2A2160'): S=skia.Surface(W,H);c=S.getCanvas();c.clear(col(back));f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3]
def kam(c,cam,sh=(0,0)): k,x,y=cam[:3];c.translate(960+sh[0],540+sh[1]);c.rotate(math.degrees(cam[3]) if len(cam)>3 else 0);c.scale(k,k);c.translate(-x,-y)
def fit(cam,w=WL): k,x,y=cam[:3];return (k,min(w-960/k,max(960/k,x)),min(1080-540/k,max(540/k,y)))+tuple(cam[3:])
def ruck(t): return 1.6*sin(t*1.9)+(5.*math.exp(-((t%57)*.5))*cos((t%57)*1.9))                      # the road isn't smooth
def drin(c,t,cam,L,v=1.,tag=False,sway=None,front=None):
    """inside. L: what is drawn there, back to front. v: how fast the bus goes"""
    kam(c,cam);p=skia.Paint(AntiAlias=True);cx=cam[1];a=.35*cx
    c.save();c.clipRect(skia.Rect.MakeLTRB(0,180,WL,600));c.clear(col('#2A2160' if not tag else '#F9C08F'))
    if tag: Pic(c).fill(R4(0,380,WL,300),'#FBDDA8')
    for n,sp,dy,pr in(('fern',5.,40,.55),('nah',21.,20,.25),('lat',46.,0,0.)):
        o=(t*sp*v-cx*pr+9000)%SW
        q=skia.Paint(AntiAlias=True)
        if tag: q.setColorFilter(skia.ColorFilters.Matrix([.55,0,0,0,.42, 0,.55,0,0,.22, 0,0,.45,0,.26, 0,0,0,1,0]))
        [c.drawImage(pic_(n),float(-o+d+0),float(dy),SMP,q) for d in(0,SW)]
    c.restore();q=skia.Paint(AntiAlias=True);tag and q.setColorFilter(skia.ColorFilters.Matrix([1.04,0,0,0,.03, 0,1.,0,0,.01, 0,0,.92,0,0, 0,0,0,1,0]));c.drawImage(pic_('innen'),0.,0.,SMP,q);c.drawImage(pic_('sitze'),0.,float(ruck(t+3)*.4),SMP,q)
    w=(lambda x:.10*sin(t*.11+x*.02)+.05*sin(t*.23+x)) if sway is None else sway;[griff(c,x,w(x)) for x in range(200,2900,140) if abs(x-cx)<1100/cam[0]]
    for f in L: f(c)
    if v>.3:                                                     # a street lamp goes by: its light walks through the bus
        x=2600-((t*46*v)%1200)*2.6
        for d in(0,3120): Pic(c).fill(poly([(x+d,200),(x+d+190,200),(x+d-60,900),(x+d-250,900)]),'#FFF3C2',.10)
def boden(c,x,y,w,a=.35): Pic(c).fill(ell(x,y,w,w*.13),'#2B1428',a)
def knall(c,x,y,r0,r1,n=9,w=9.,cl='#FFF8DC',a0=0.): G=Pic(c);[G.line([polar((x,y),a0+i*2*pi/n,r0),polar((x,y),a0+i*2*pi/n,r1*(1 if i%2 else .72))],w,cl,(.9,.15)) for i in range(n)]
def staub(c,x,y,u,r=26.,seed=1,cl='#F6E3C4',cd='#CDA98C'):
    """a puff on the floor. u: 0..1"""
    if not 0<u<1: return
    R=random.Random(seed);G=Pic(c,5.);P=[(ell(x+R.uniform(-1,1)*r*(1+2*u),y-R.uniform(0,1)*r*(.4+u),r*k*(1-u**2),r*k*(1-u**2)),cl) for k in(.8,1.,.6)];G.group(P,[(ell(x-r*.8,y+r*.4,r*2.4,r*.7),cd)])
def loecher(c,x,y,t,seed=1,n=6,cl=('#FBE6A8','#F4C04A')):
    """what the punch leaves behind"""
    R=random.Random(seed);G=Pic(c)
    for i in range(n): vx,vy=R.uniform(-4,4),R.uniform(-9,-3);px,py=x+vx*t,min(y+vy*t+.62*t*t,FLO+10+R.uniform(-12,16));G.fill(ell(px,py,5,5*abs(cos(t*.5+i)) if py<FLO-20 else 2.),cl[i%2])
def gang(t,v,per=26.,D0=None,lift=44.,hoch=12.,**k):
    """he walks as if he owned the bus. a foot that's down stays where it is. v: how far per picture"""
    ph=t/per;D=v*per*.5 if D0 is None else D0
    def f(p):
        p%=1.
        if p<.5: u=p/.5;return (D*(.5-u),0.,-.38*max(0.,1-u*7)+.30*max(0.,(u-.82)/.18))
        u=(p-.5)/.5;return (-D*.5+D*(u*u*(3-2*u)),-lift*sin(pi*u**.8),.55*sin(pi*min(1,u*1.5))*(u<.66)-.42*sm(.6,1.,u))
    a,b=f(ph),f(ph+.5);y=hoch*cos(4*pi*(ph-.02));s=sin(2*pi*ph)
    return {**dict(pel=(0.,-232.+y),chest=(-10.+3*s,-390.+y*1.15),head=(2.+5*sin(4*pi*(ph-.1)),-476.+y*.8),tilt=-.10+.05*sin(4*pi*(ph-.1)),fl=(a[0]-6,a[1],a[2]),fr=(b[0]+6,b[1],b[2]),dl=1,dr=1,hl=(-84.+66*sin(2*pi*(ph+.05))*1.,-238.-16*abs(s)),hr=(76.-66*sin(2*pi*(ph+.05)),-238.-16*abs(s)),bl=1,br=1,lid=(.42,.42),ang=.1,brow=(6.,6.),mouth='zu'),**k}
