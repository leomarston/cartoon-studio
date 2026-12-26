"""wer.py: who works on the mini golf course. python3 wer.py -> /tmp/golf.jpg
Thin brown line, flat colours, arms like hoses: the way the office comedies with animals are drawn. Our own two:
sag, an anteater. Tall, tired, everything about him arrives late. dime, an armadillo. Small, loud, always there too early. And the boss, a tortoise who sleeps"""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H_,'../bus'))
from show import *
LI='#3A2A2E'                                                     # the line
EASE.setdefault('in',lambda u:u*u*u)
def U(f,a,b,t): return EASE[f](lin(a,b,t))
class Pi(Pic):
    """n: how much of the light is gone, ton: into what"""
    def __init__(s,c,lw=3.2,n=0.,ton='#2A2A5E'): super().__init__(c,lw,(.6,.9),LI);s.n,s.ton=n,ton
    def f(s,cl): return mixc(cl,s.ton,s.n) if s.n>0 and isinstance(cl,str) else cl
    def group(s,parts,shade=(),lw=None,root=None,ink=None): super().group([(p,s.f(q)) for p,q in parts],[(q[0],s.f(q[1]))+tuple(q[2:]) for q in shade],lw,root,ink)
    def fill(s,p,cl,a=1.): super().fill(p,s.f(cl),a)
    def line(s,P,w=None,c_=None,taper=(.5,.5),a=1.,sm=True): super().line(P,w,c_ and s.f(c_),taper,a,sm)
def schlauch(a,b,k,l=0.):
    """an arm like a hose from a to b. k: how far it hangs to one side, l: how long it really is (what's too much hangs down)"""
    dx,dy=b[0]-a[0],b[1]-a[1];d=hypot(dx,dy)+1e-6;n=(-dy/d,dx/d);s=max(0.,l*l-d*d)**.5*.5 if l else 0.;h=k*max(s,.10*d) if l else k*d;return [a,(a[0]+dx*.28+n[0]*h*.8,a[1]+dy*.28+n[1]*h*.8),(a[0]+dx*.62+n[0]*h,a[1]+dy*.62+n[1]*h),b]
def hand(G,w,a,cl,art='ruhe',s=1.,fl=1,root=None):
    """a: where it points. fl: on which side the thumb is"""
    F=lambda b,l,r=6.5:tube([polar(w,a,5*s),polar(polar(w,a,8*s),a+b*fl,l*s)],[r*s,r*.92*s]);P=[ell(w[0]+6*s*cos(a),w[1]+6*s*sin(a),15*s,12.5*s,a)]
    if art=='offen': P+=[F(-.62,24),F(-.15,28),F(.32,25),F(1.35,18)]
    elif art=='ruhe': P+=[F(.05,17),F(.45,15),F(1.0,12)]
    elif art=='zeig': P+=[F(.0,31,6),F(1.1,13)]
    elif art=='daumen': P+=[F(1.57,24,7)]
    elif art=='flach': P+=[F(-.12,25),F(.12,25),F(.9,15)]
    elif art=='faust': P=[ell(w[0]+6*s*cos(a),w[1]+6*s*sin(a),16*s,15*s,a)]
    G.group([(p,cl) for p in P],root=root);art in('faust','griff') and G.line([polar(polar(w,a,12*s),a+1.2,8*s),polar(polar(w,a,16*s),a,3*s)],2.2)
def auge(G,x,y,a,b,px=0.,py=0.,lid=0.,pr=1.,haut='#888888',unten=0.,w=0.,wh='#FBF6E8'):
    """a white one with a dot. lid: 0 open..1 shut, unten: the lower lid, w: slant"""
    e=ell(x,y,a,b)
    if lid>=.96: G.line([(x-a,y+b*.1),(x,y+b*.42),(x+a,y+b*.1)],3.2);return
    G.group([(e,wh)],lw=2.6);G.clip(e,lambda:(G.fill(ell(x+px*a*.58,y+py*b*.58,5.4*pr,6.4*pr),LI),(lid>.02 or w) and (G.fill(poly([(x-a*1.4,y-b*1.6),(x+a*1.4,y-b*1.6),(x+a*1.4,y-b+2*b*lid+w*b*.6),(x-a*1.4,y-b+2*b*lid-w*b*.6)]),haut),G.line([(x-a*1.2,y-b+2*b*lid-w*b*.55),(x+a*1.2,y-b+2*b*lid+w*b*.55)],3.,sm=False)),unten>.02 and (G.fill(poly([(x-a*1.4,y+b*1.6),(x+a*1.4,y+b*1.6),(x+a*1.4,y+b-2*b*unten),(x-a*1.4,y+b-2*b*unten)]),haut),G.line([(x-a*1.2,y+b-2*b*unten),(x+a*1.2,y+b-2*b*unten)],2.6,sm=False))))
def schuh(G,x,y,a,s=1.,c1='#D8523E',c2='#F6EDD6'):
    p=move(blob([(-20,-30,0),(-24,-10),(-22,0,0),(46,0,0),(50,-12),(36,-22),(14,-28),(8,-34,0)]),x,y,a,s);G.group([(p,c1)],[(move(R4(-40,-8,120,20),x,y,a,s),c2),(move(poly([(20,-40),(60,-40),(60,-4),(30,-6)]),x,y,a,s),mixc(c1,'#FFFFFF',.55))]);G.line([rot((x+p_[0]*s,y+p_[1]*s),a,(x,y)) for p_ in((6,-26),(18,-20))],2.4,'#F6EDD6')
# ------------------------------------------------------------------ the anteater
AF,AFD,AFB,AFC=FA0='#93A5B4','#6F8396','#46505E','#E9E2CF';FA1='#B9805A','#8E5C42','#563A34','#EBD3A6'
S0=dict(pel=(0.,-128.),chest=(-6.,-268.),head=(26.,-352.),nei=.35,rus=.35,rl=1.,zu=None,fl=(-34.,0.,0.),fr=(30.,0.,0.),hl=(-62.,-128.),hr=(56.,-124.),al=1.7,ar=1.4,bl=1.,br=-1.,kl='ruhe',kr='ruhe',lid=(.42,.42),px=.3,py=.1,pr=1.,unten=0.,brow=0.,w=0.,mund='zu',muetze=1.,schw=(-150.,-50.),bauch=1.,rot=0.,dy=0.,sq=1.,ohr=0.,halt=None,hin=0)
def sag(c,q,lw=3.2,t=0,n=0.,vor=None,**k):
    """fl,fr: feet, hl,hr: hands, al,ar: where they point, bl,br: which way the arm hangs. nei: how far the snout points down. rus: how much it bends. zu: where the tip of the tongue is"""
    q={**S0,**q};AF,AFD,AFB,AFC=q.get('fa') or FA0;ur=q.get('ur',0.);G=Pi(c,lw,n);c.save();c.translate(0,q['dy']);c.rotate(math.degrees(q['rot']));c.scale(1/max(.3,q['sq'])**.6,q['sq']);P,C,K=q['pel'],q['chest'],q['head'];ba=q['bauch'];M=((P[0]+C[0])/2+16*ba,(P[1]+C[1])/2+10)
    # the tail is a broom, and he uses it as one
    T=q['schw'];r=(P[0]-34,P[1]+6);e=(P[0]+T[0],P[1]+T[1]);m=((r[0]+e[0])/2-10,(r[1]+e[1])/2-26);a=atan2(e[1]-m[1],e[0]-m[0]);B=[polar(e,a+b,l) for b,l in((-1.5,44),(-.75,78),(-.3,60),(.05,92),(.4,62),(.85,76),(1.5,40))];G.group([(tube([r,m,e],[24,44,42]),AFD),(poly([polar(e,a+pi-.6,40)]+B+[polar(e,a+pi+.6,40)]),AFD)],[(poly([polar(e,a+b,l*.55) for b,l in((-1.6,60),(-.6,60),(0,40),(.6,60),(1.6,60))]+[polar(e,a,200)]),AFB)])
    def bein(F,d,near):
        h=(P[0]+(16 if d>0 else -16),P[1]+34);an=add(F[:2],rot((-4,-16),F[2]));k_,e_,_=ik(h,an,56,52,-1,1.35);cl=AF if near else AFD;G.group([(tube([h,k_,e_],[34,21,18]),cl)],root=[(h[0],h[1]-6,36)] if near else None);G.group([(move(blob([(-22,-22,0),(-26,-4),(-20,0,0),(44,0,0),(50,-10),(34,-20),(10,-26)]),F[0],F[1],F[2]),AFB if near else mixc(AFB,LI,.3))]);[G.fill(move(poly([(38+i*0,-10+i*4),(56-i*3,-3+i*2),(40,-4+i*4)]),F[0],F[1],F[2]),AFC) for i in(0,)]
    sl=(C[0]-20,C[1]-6);sr=(C[0]+22,C[1]-4)
    def arm(s_,h,a_,b_,art,near,fl):
        cl=AF if near else AFD;Q=schlauch(s_,h,b_,172.);G.group([(tube(Q,[17,14.5,13,13]),cl)],[(tube([lerp2(Q[2],Q[3],.35),Q[3]],[22,22]),AFB)],root=[(s_[0],s_[1],19)] if near else None);ah=a_ if a_ is not None else atan2(h[1]-Q[2][1],h[0]-Q[2][0]);ur and zotteln(G,Q,17.,AF if near else AFD,1 if b_>0 else -1);ur and [G.group([(poly([polar(h,ah+b-.22,14),polar(polar(h,ah+b,46),ah+b+.5,16),polar(h,ah+b+.22,14)]),'#F1E6CC')],lw=2.6) for b in(-.55,0,.55)];hand(G,h,ah,AFB if near else mixc(AFB,LI,.25),art,1.06+.2*ur,fl)
    vz=q['hin'];                                                # hin: seen from behind the far arm is in front
    arm(sr if not vz else sl,q['hl'],q['al'],q['bl'],q['kl'],False,1);bein(q['fl'],1,False)
    vor and vor(G,q,'hinten')
    body=tube([P,M,C,(lerp(C[0],K[0],.6),lerp(C[1],K[1],.6))],[62,64+4*ba,45,33]);sp=[(C[0]-60,C[1]-34),(C[0]+30,C[1]+10),(M[0]+100,M[1]+34),(M[0]+100,M[1]+70),(C[0]+2,C[1]+58),(C[0]-70,C[1]+12)]
    ur and zotteln(G,[(P[0]-20,P[1]+44),(M[0]-30,M[1]+10),(C[0]-24,C[1]),(C[0]-4,C[1]-50)],36.,AFD,-1,30.)
    G.group([(body,AF)],[(poly([(p[0]-4,p[1]-12+(0 if i<3 else 26)) for i,p in enumerate(sp)]),AFC),(poly(sp),AFB)]);bein(q['fr'],1,True)
    # the head: a skull no bigger than a fist, and then a lot of nose
    c.save();c.translate(*K);N_=q['nei'];L=150*q['rl'];ru=q['rus'];p1=polar((0,0),N_,L*.40);p2=polar(p1,N_+ru*.7,L*.36);p3=polar(p2,N_+ru*1.6,L*.36);o_=q['ohr'];G.group([(ell(-26,-26+3*o_,17,22,-.5-.6*o_),AFD)],[(ell(-24,-24+3*o_,8,12,-.5),'#C99A94')])
    if q['zu']:
        z=q['zu'];Z=[p3]+[tuple(map(float,v)) for v in z];G.group([(tube(Z,[6.5]*(len(Z)-1)+[8.5]),'#E87A86')],lw=2.4)
    G.group([(tube([(0,0),p1,p2,p3],[44,31,20,14.5]),AF)],[(tube([lerp2(p2,p3,.35),p3,polar(p3,N_+ru*1.6,20)],[26,26,26]),AFB)]);x=polar(p3,N_+ru*1.6-.9,10);G.fill(ell(x[0],x[1],4,3),LI)
    mu=q['mund'];w0=lambda u,v:add(polar((0,0),N_,u),polar((0,0),N_+pi/2,v))
    if mu=='offen': G.group([(blob([w0(30,14),w0(62,12),w0(60,34),w0(40,42),w0(26,30)]),'#5A2430')],[(ell(*w0(44,40),14,10),'#E87A86')],lw=2.6)
    elif mu=='o': G.group([(ell(*w0(48,20),8,11,N_),'#5A2430')],lw=2.6)
    elif mu=='schrei': G.group([(blob([w0(16,20),w0(60,10),w0(70,26),w0(48,66),w0(18,56)]),'#5A2430')],[(ell(*w0(40,62),20,14),'#E87A86')],lw=2.8)
    elif mu=='grins': G.line([w0(66,14),w0(46,27),w0(20,25),w0(8,12)],3.6);G.line([w0(4,17),w0(12,8)],2.8)
    elif mu=='traurig': G.line([w0(62,24),w0(44,16),w0(26,24)],3.2)
    elif mu=='schief': G.line([w0(62,18),w0(44,24),w0(26,17)],3.2)
    else: G.line([w0(60,19),w0(42,22),w0(28,20)],3.)
    ld=q['lid'];auge(G,24,-31,16,20,q['px'],q['py'],ld[1],q['pr'],AFD,q['unten'],q['w']);auge(G,-4,-29,18,22,q['px'],q['py'],ld[0],q['pr'],AF,q['unten'],-q['w']);b_=q['brow']
    b_ and (G.line([(-20,-60-b_),(-4,-66-b_),(10,-62-b_)],4.5),G.line([(18,-61-b_),(30,-64-b_),(40,-57-b_)],4.5))
    if q['muetze']>0: kappe(G,-6,-46-60*(1-q['muetze']) ,-.12+.8*(1-q['muetze']),.92)
    c.restore();vor and vor(G,q,'mitte');arm(sl if not vz else sr,q['hr'],q['ar'],q['br'],q['kr'],True,-1);vor and vor(G,q,'vorn');c.restore();return q
def zotteln(G,Q,r,cl,sg=1,l=20.):
    """fur that hangs off a limb on one side"""
    S=spline(Q,14.);T=np.gradient(S,axis=0);T/=np.hypot(*T.T)[:,None]+1e-9;o=[]
    for i in range(1,len(S)-2,2): n=np.array([-T[i][1],T[i][0]])*sg;a=S[i]+n*r*.5;b=S[i+2 if i+2<len(S) else i+1]+n*r*.5;e=(a+b)/2+n*(r*.5+l)+T[i]*l*.7;o.append((poly([tuple(a-T[i]*8),tuple(b+T[i]*8),tuple(e)]),cl))
    o and G.group(o)
def lerp2(a,b,u): return (lerp(a[0],b[0],u),lerp(a[1],b[1],u))
def kappe(G,x,y,a,s=1.,c1='#F2B93B',c2='#D8523E'):
    """what everybody has to wear who's paid here"""
    M=lambda p:move(p,x,y,a,s);G.group([(M(blob([(-30,0,0),(-28,-20),(-4,-32),(22,-22),(28,0,0)])),c1),(M(blob([(10,-6,0),(40,-10),(62,-2),(58,4),(20,4,0)])),c2)],[(M(R4(-50,-60,28,80)),mixc(c1,LI,.25))]);G.group([(M(ell(-4,-32,5,4)),c2)],lw=2.4)
# ------------------------------------------------------------------ the armadillo
GF,GFD,GFB,GH=FD0='#D9976A','#B36F4E','#8A4E40','#F0C9A0';FD1='#C9A25A','#9A7440','#6B4A3A','#E3B98C'
D0=dict(pel=(0.,-62.),nei=0.,head=(52.,-150.),kn=0.,fl=(-26.,0.,0.),fr=(22.,0.,0.),hl=(-54.,-70.),hr=(62.,-66.),al=1.6,ar=1.5,bl=1.,br=-1.,kl='ruhe',kr='ruhe',lid=(.12,.12),px=.4,py=0.,pr=1.,unten=0.,brow=0.,w=0.,mund='zu',J=1.,muetze=1.,ohr=0.,kugel=0.,rot=0.,dy=0.,sq=1.,halt=None)
def kugel(c,r,a,G):
    """him, when it's getting too much"""
    c.save();c.rotate(math.degrees(a));G.group([(ell(0,0,r,r),GF)],[(ell(r*.35,r*.35,r,r),GFD),(ell(-r*.10,-r*.10,r*.86,r*.86),GF)]);[G.line([polar((0,0),-2.7+.18*abs(i),r*.98) if 0 else (r*.94*sin(i*.36)-6*0,-r*.96*cos(i*.36)),(r*.62*sin(i*.36)+r*.10,-r*.1),(r*.94*sin(i*.36),r*.96*cos(i*.36))],3.) for i in(-3,-2,-1,0,1,2,3)];G.line([(-r*.55,r*.80),(-r*.1,r*.5),(r*.5,r*.84)],3.6);c.restore()
def dime(c,q,lw=3.2,t=0,n=0.,vor=None,**k):
    q={**D0,**q};GF,GFD,GFB,GH=q.get('fa') or FD0;ur=q.get('ur',0.);G=Pi(c,lw,n);c.save();c.translate(0,q['dy']);c.scale(1/max(.3,q['sq'])**.6,q['sq'])
    if q['kugel']>.5: c.translate(q['pel'][0],-74);ur and [G.group([(poly([polar((0,0),q['rot']+i*pi/5-.16,66),polar((0,0),q['rot']+i*pi/5,106),polar((0,0),q['rot']+i*pi/5+.16,66)]),'#EFE3C6')]) for i in range(10)];kugel(c,74,q['rot'],G);c.restore();return q
    P=q['pel'];c.rotate(math.degrees(q['rot']),P[0],P[1]-40);N_=q['nei'];R=lambda x,y:add(P,rot((x,y),N_));K=add(q['head'],(P[0],P[1]+62))
    def bein(F,d,near):
        h=R(12*d+4,26);an=add(F[:2],rot((-2,-26),F[2]));k_,e_,_=ik(h,an,26,24,-1,1.6);cl=GH if near else mixc(GH,LI,.22);G.group([(tube([h,k_,e_],[13,9,9]),cl)]);schuh(G,F[0],F[1],F[2],.86,'#3F8F8A' if near else '#2C6664')
    def arm(s_,h,a_,b_,art,near,fl): Q=schlauch(s_,h,b_,104.);cl=GH if near else mixc(GH,LI,.22);G.group([(tube(Q,[10,8.5,8,8]),cl)],root=[(s_[0],s_[1],11)] if near else None);hand(G,h,a_ if a_ is not None else atan2(h[1]-Q[2][1],h[0]-Q[2][0]),cl,art,.92,fl)
    if ur: e=R(-150,-20+40*q['ohr']);[G.group([(poly([polar(e,a-.3,22),polar(e,a,54),polar(e,a+.3,22)]),'#EFE3C6')]) for a in np.arange(.4,6.4,1.05)];G.group([(tube([R(-52,8),R(-100,6+20*q['ohr']),e],[24,18,20]),GFD),(ell(*e,30,26),GFD)])
    else: G.group([(tube([R(-52,12),R(-86,20+10*q['ohr']),R(-112,6+24*q['ohr'])],[15,9,3]),GFD)])
    arm(R(40,-40),q['hl'],q['al'],q['bl'],q['kl'],False,1);bein(q['fl'],-1,False);vor and vor(G,q,'hinten')
    G.group([(blob([R(20,-86),R(58,-50),R(60,0),R(30,34),R(-10,30)]),GH)]);bein(q['fr'],1,True)
    S=blob([R(26,-98,),R(-24,-96),R(-66,-56),R(-74,-4),R(-46,34),R(-4,36),R(6,0),R(24,-40)]);G.group([(S,GF)],[(blob([R(-40,-120),R(-90,-60),R(-90,40),R(0,50),R(-40,20),R(-62,-20),R(-50,-66)]),GFD)])
    if ur:                                                       # a dome of plates
        G.clip(S,lambda:[G.group([(poly([polar(R(x,y),k*pi/3+N_,17) for k in range(6)]),mixc(GF,'#FFF0C0',.25))],lw=2.4) for x,y in((-20,-74),(-52,-50),(-14,-36),(-46,-10),(-10,2),(-74,-26),(16,-66),(-34,28),(-70,14))]);[G.group([(poly([R(x-9,y+6),R(x*1.32-3,y*1.32-4),R(x+9,y-5)]),'#EFE3C6')],lw=2.8) for x,y in((6,-98),(-28,-94),(-54,-72),(-72,-40),(-74,-4))]
    for i in range(0 if ur else 5): u=i/4.;a0=R(lerp(-6,-66,u),lerp(-97,-44,u) if 0 else -98+62*u*u);b0=R(lerp(20,-34,u),lerp(-44,36,u));m0=lerp2(a0,b0,.5);G.line([a0,(m0[0]+lerp(12,2,u),m0[1]-6),b0],2.8)
    # his head
    c.save();c.translate(*K);c.rotate(math.degrees(q['kn']));o_=q['ohr']
    for x,s_,cl in((-20,-1,mixc(GH,LI,.18)),(-2,1,GH)): e=(x-14-26*o_,-84+34*o_);G.group([(tube([(x,-24),(x-6-10*o_,-54+8*o_),e],[10,15,7]),cl)],[(tube([(x+2,-34),(x-5-10*o_,-56+8*o_),(e[0]+2,e[1]+12)],[3,7,2]),'#D98A86')])
    mu,J=q['mund'],q['J'];mv={'offen':1.,'schrei':1.6,'lach':1.2}.get(mu,0.)*J;KI=blob([(-20,16),(10,14),(50,16),(44,24+22*mv),(12,36+26*mv),(-18,30+8*mv)])
    if mv>.05: G.group([(KI,GH)],[(blob([(-2,12),(52,12),(40,20+17*mv),(14,26+20*mv),(0,22+8*mv)]),'#5A2430'),(ell(18,30+20*mv,17,9+3*mv),'#E87A86')])
    G.group([(blob([(-40,-10),(-30,-36),(0,-44),(26,-32),(48,-10),(76,2),(78,14),(48,20),(8,20),(-28,20)]),GH)],[(blob([(-60,-60),(10,-60),(4,-30),(-22,-8),(-30,30),(-60,30)]),GF)]);G.group([(ell(76,3,7.5,6.5),GFB)],lw=2.6)
    if mv>.05: [G.group([(R4(40,16,11,10),'#FBF6E8')],lw=2.) for i in(0,)]
    elif mu=='grins': G.line([(62,16),(34,25),(6,20),(-6,6)],3.8);G.line([(-13,9),(-1,3)],2.8)
    elif mu=='zaehne': p=blob([(62,14,0),(30,18),(-4,8,0),(4,28),(30,34),(56,26)]);G.group([(p,'#FBF6E8')],lw=2.6);[G.line([(x,12),(x-1,34)],2.) for x in(14,28,42)];G.line([(2,20),(56,22)],2.)
    elif mu=='traurig': G.line([(56,24),(34,17),(14,25)],3.2)
    elif mu=='o': G.group([(ell(38,22,8,10),'#5A2430')],lw=2.6)
    elif mu=='schmoll': G.line([(56,19),(42,15),(28,19)],3.4);G.line([(48,25),(38,24)],2.4)
    else: G.line([(58,18),(34,22),(12,19)],3.)
    ld=q['lid'];auge(G,33,-30,15,20,q['px'],q['py'],ld[1],q['pr'],GH,q['unten'],q['w']);auge(G,5,-30,18,23,q['px'],q['py'],ld[0],q['pr'],GH,q['unten'],-q['w']);b_=q['brow'];w_=q['w']
    (b_ or w_) and (G.line([(-12,-62-b_-6*w_*0-4*w_),(4,-66-b_),(18,-61-b_+7*w_)],4.4),G.line([(26,-60-b_+7*w_),(38,-64-b_),(50,-56-b_-4*w_)],4.4))
    if q['muetze']>0: kappe(G,4,-49-70*(1-q['muetze']),.06-.6*(1-q['muetze']),.80)
    c.restore();vor and vor(G,q,'mitte');arm(R(24,-36),q['hr'],q['ar'],q['br'],q['kr'],True,-1);vor and vor(G,q,'vorn');c.restore();return q
# ------------------------------------------------------------------ the boss
TF,TFD,TP,TPD,TB='#A9B66A','#7F8E4E','#7A5A48','#553C38','#F3EFE2'
B0=dict(pel=(0.,-92.),head=(58.,-196.),kn=0.,fl=(-24.,0.,0.),fr=(26.,0.,0.),hl=(60.,-96.),hr=(70.,-100.),al=.6,ar=.4,bl=1.,br=-1.,kl='ruhe',kr='ruhe',lid=(.45,.45),px=.5,py=0.,pr=.9,unten=.12,brow=0.,w=0.,mund='zu',rot=0.,dy=0.,sq=1.,bart=0.)
TA0=(TF,TFD,TP,TPD);TA1=('#6F9A58','#4C6E42','#5A4038','#3A2A2C');TA2=('#BFC57E','#97A05E','#B5668A','#8A4468');TA3=('#B9CC72','#8FA455','#93694E','#6A4838')
def chef(c,q,lw=3.2,t=0,n=0.,vor=None,**k):
    """very old. a neck like a sock, a moustache, plus fours. ur: he hasn't been invented yet. dame: it's her. tolle: when he still had hair. ks: how big the head is (a baby is all head)"""
    q={**B0,**q};ur,dame,tolle,ks,nack=q.get('ur',0.),q.get('dame',0),q.get('tolle',0),q.get('ks',1.),q.get('nackt',0);TF,TFD,TP,TPD=TA1 if ur else TA2 if dame else TA3 if tolle or ks>1.2 else TA0
    G=Pi(c,lw,n);c.save();c.translate(0,q['dy']);c.rotate(math.degrees(q['rot']));c.scale(1/max(.3,q['sq'])**.6,q['sq']);P=q['pel'];K=add(q['head'],(P[0],P[1]+92))
    if ur and q.get('schwanz',1): e=(P[0]-210+30*sin(t*.2),P[1]+70+14*sin(t*.2+1));G.group([(tube([(P[0]-30,P[1]+20),(P[0]-120,P[1]+56),e,(e[0]-60,e[1]-30)],[40,30,16,4]),TF)],[(tube([(P[0]-30,P[1]+50),(P[0]-120,P[1]+80),(e[0],e[1]+16)],[30,20,8]),TFD)])
    def bein(F,d,near):
        h=(P[0]+14*d,P[1]+38);an=add(F[:2],rot((-2,-26),F[2]));k_,e_,_=ik(h,an,34,32,-1,1.5)
        if ur or nack: cl=TF if near else TFD;G.group([(tube([h,k_,(e_[0],e_[1]+4)],[30 if ur else 18,24 if ur else 15,20 if ur else 13]),cl),(move(blob([(-26,-20),(-28,0,0),(44,0,0),(46,-14),(20,-28)]),F[0],F[1],F[2],1. if ur else .7),cl)]);ur and [G.group([(move(poly([(36+u,-14),(58+u,0),(32+u,0)]),F[0],F[1],F[2]),'#F1E6CC')],lw=2.) for u in(-26,-12,2)]
        else: cl=('#C9A24E' if near else '#96783A') if not dame else ('#8A6FB0' if near else '#66508A');G.group([(tube([e_,(e_[0],e_[1]+8)],[8,8]),TF)]);G.group([(tube([h,k_,lerp2(k_,e_,.6)],[22,19,15]),cl)]);schuh(G,F[0],F[1],F[2],.80,'#5A3E3A' if not dame else '#D8527A','#E9DCC0')
    def arm(s_,h,a_,b_,art,near,fl): Q=schlauch(s_,h,b_,96.);cl=TF if near else TFD;G.group([(tube(Q,[13,11,10,10]),cl)],root=[(s_[0],s_[1],13)] if near else None);hand(G,h,a_ if a_ is not None else 0.,cl,art,.95,fl)
    arm((P[0]+34,P[1]-34),q['hl'],q['al'],q['bl'],q['kl'],False,1);bein(q['fl'],-1,False);vor and vor(G,q,'hinten');G.group([(blob([(P[0]+30,P[1]-62),(P[0]+56,P[1]-20),(P[0]+50,P[1]+28),(P[0]+10,P[1]+46),(P[0]-20,P[1]+40)]),'#E4D6A8')]);bein(q['fr'],1,True)
    m=lerp2((P[0]+28,P[1]-50),K,.5);w_=1.+.55*ur;G.group([(tube([(P[0]+22,P[1]-44),(m[0]+10,m[1]+8),(K[0]-6,K[1]+6)],[24*w_,17*w_,17*w_]),TF)],[(tube([(P[0]+10,P[1]-40),(m[0]-4,m[1]+8),(K[0]-20,K[1]+6)],[16,9,9]),TFD)]);[G.line([(lerp(P[0]+30,K[0],u)+12,lerp(P[1]-44,K[1],u)+6),(lerp(P[0]+30,K[0],u)+24,lerp(P[1]-44,K[1],u)+2)],2.) for u in(.3,.5,.7)] if not(tolle or ks>1.2) else None
    if dame: [G.group([(ell(lerp(P[0]+14,P[0]+52,u),lerp(P[1]-54,P[1]-46,u)+8*sin(pi*u),6,6),'#FBF6E8')],lw=2.) for u in np.linspace(0,1,6)]
    if ur: [G.group([(poly([(P[0]+x-16,P[1]+y+14),(P[0]+x*1.42-10,P[1]+y*1.42-14),(P[0]+x+18,P[1]+y-10)]),'#E3D3AE')]) for x,y in((14,-76),(-24,-76),(-52,-54),(-68,-20),(-66,18))]
    S=blob([(P[0]+34,P[1]-66),(P[0]-14,P[1]-82),(P[0]-62,P[1]-44),(P[0]-70,P[1]+16),(P[0]-36,P[1]+50),(P[0]+8,P[1]+46),(P[0]+22,P[1]-8)]);G.group([(S,TP)],[(blob([(P[0]-40,P[1]-90),(P[0]-90,P[1]),(P[0]-40,P[1]+70),(P[0]-20,P[1]+40),(P[0]-48,P[1]+6),(P[0]-34,P[1]-50)]),TPD)]+[(ell(P[0]+x,P[1]+y,15,17),mixc(TP,'#FFE8C0',.25)) for x,y in((-8,-44),(-34,-8),(-2,2))])
    c.save();c.translate(*K);c.rotate(math.degrees(q['kn']));c.scale(ks,ks);mo=q['mund'];mv={'offen':1.,'gaehn':2.,'bruell':3.2}.get(mo,0.)*q.get('J',1.);G.group([(blob([(-26,-6),(-12,-32),(16,-34),(44,-14),(52,4),(40+2*mv,18+14*mv),(8,22+16*mv),(-20,16+4*mv)]),TF)],([(blob([(16,12),(50,8),(42+2*mv,16+13*mv),(20,20+13*mv)]),'#5A2430'),(ell(30,22+15*mv,13,5+2*mv),'#E87A86')] if mv else [])+[(blob([(-40,-40),(-10,-40),(-14,0),(-6,40),(-40,40)]),TFD)])
    if ur and mv: [G.group([(poly([(18+u*9,10),(26+u*9,10),(22+u*9,10+9*min(1.6,mv))]),'#FBF6E8')],lw=1.8) for u in range(4)];[G.group([(poly([(22+u*9,18+12*mv),(30+u*9,17+12*mv),(26+u*9,18+12*mv-8*min(1.6,mv))]),'#FBF6E8')],lw=1.8) for u in range(2)]
    ld=q['lid'];auge(G,30,-24,11,13,q['px'],q['py'],ld[1],q['pr'],TF,q['unten'],q['w']);auge(G,8,-25,13,15,q['px'],q['py'],ld[0],q['pr'],TF,q['unten'],-q['w'])
    if dame: [G.line([(x+dx*.5,y0),(x+dx,y0-9)],2.8,sm=False) for x,y0 in((8,-37),(30,-35)) for dx in(-9,0,9)];G.group([(blob([(30,8),(42,4),(52,8),(42,14)]),'#C93A5A')],lw=2.) if not mv else None
    elif not(tolle or ks>1.2 or ur): G.line([(-4,-24),(-24,-18)],2.4);[G.c.drawPath(ell(x,-24.5,r,r+1),skia.Paint(AntiAlias=True,Color=col(LI),Style=skia.Paint.kStroke_Style,StrokeWidth=2.6)) for x,r in((9,17),(33,14))]
    b=q['bart']
    if not dame: bs=.55 if tolle else 1.+.25*ur;c.save();c.translate(30,6);c.scale(bs,bs*(.8 if tolle else 1.));c.translate(-30,-6);G.group([(blob([(48,2),(26,-2+b),(4,8+b),(-8,28+b*2),(16,26+b),(34,20),(50,24+b),(66,22+b*2),(60,8+b)]),TB if not tolle else '#6A4A3A')],lw=2.8);c.restore();b_=q['brow'];bc='#F3EFE2' if not tolle else '#6A4A3A';w=q['w'];G.line([(-6,-46-b_-4*w),(8,-52-b_),(20,-46-b_+5*w)],6.,bc);G.line([(26,-44-b_+5*w),(36,-48-b_),(46,-40-b_-4*w)],6.,bc)
    if tolle: G.group([(blob([(-28,-20,0),(-32,-50),(-8,-66),(30,-72),(58,-56),(52,-38),(30,-40),(6,-34),(-16,-26)]),'#6A4A3A')],[(blob([(-40,-20),(-36,-60),(-10,-60),(-16,-20)]),'#46302A')]);G.line([(0,-56),(28,-62),(46,-54)],2.6,'#9A7258')
    elif dame: G.group([(blob([(-58,-28),(-20,-42),(30,-42),(64,-30),(30,-24),(-20,-24)]),'#A98AD0')]);G.group([(blob([(-24,-34,0),(-20,-62),(8,-72),(34,-60),(36,-36,0)]),'#A98AD0')],[(R4(-60,-46,120,12),'#6E4F9A'),(poly([(-60,-90),(-8,-90),(-14,0),(-60,0)]),'#7E60A8')]);[G.group([(ell(-6+9*cos(a),-48+9*sin(a),6,6),'#F7B7C8')],lw=2.) for a in np.arange(0,6.2,1.26)];G.group([(ell(-6,-48,5,5),'#F2B93B')],lw=2.)
    elif q.get('hut',1.)>0: hs=q.get('hs',1.);c.save();c.translate(4,-30+q.get('hy',0.));c.scale(hs,hs);c.translate(-4,30);G.group([(blob([(-28,-26,0),(-24,-52),(6,-62),(30,-50),(36,-34,0)]),'#8C3F4A')],[(poly([(-60,-80),(-8,-80),(-14,0),(-60,0)]),'#5E2A3A')]);G.group([(ell(2,-64,9,8),'#F2B93B')],lw=2.8);c.restore()
    c.restore();vor and vor(G,q,'mitte');arm((P[0]+18,P[1]-30),q['hr'],q['ar'],q['br'],q['kr'],True,-1);vor and vor(G,q,'vorn');c.restore();return q
# ------------------------------------------------------------------ how they move
FR_=dict(lid=2.,px=2.5,py=2.5,pr=1.5,w=1.5,brow=1.5,nei=.4,head=.6,kn=.4,hl=-1.2,hr=-1.2,mund=1.)
class Fig:
    """keys: (picture, pose or f(t), how long, how). eyes first, hands last, tail and ears when it's all over. traeg: how lazy he is"""
    def __init__(s,fn,base,K,x=0.,y=0.,sc=1.,face=1,traeg=1.,atem=1.):
        IN=('hin',);fz=lambda d:{k:(float(v) if isinstance(v,int) and not isinstance(v,bool) and k not in IN else tuple(float(z) for z in v) if isinstance(v,(tuple,list)) and v and not isinstance(v[0],(tuple,list,str)) else v) for k,v in {**base,**d}.items()}
        w=lambda p:(lambda t:fz(p(t))) if callable(p) else fz(p);s.T=Ch(*[(k[0],w(k[1]))+tuple(k[2:]) for k in K]);cl=lambda v:v if callable(v) else (lambda t:v);s.x,s.y,s.f,s.sc=cl(x),cl(y),cl(face),cl(sc);s.C={};s.fn=fn;s.tr=traeg;s.a=atem;s.b=base
    def at(s,t):
        if t in s.C: return s.C[t]
        q=dict(s.T(t));S_={}
        for k,d in FR_.items():
            if k in q and q[k] is not None: d=d*(s.tr if d<0 else 1.);S_.setdefault(d,s.T(t+d));q[k]=S_[d].get(k,q[k])
        b=sin(2*pi*t/(52. if s.fn is sag else 30.))*s.a
        for k,g in(('chest',1.6),('head',2.4)):
            if k in q: q[k]=(q[k][0],q[k][1]-g*b)
        sc,f=s.sc(t),s.f(t);hx,hy=s.x(t)+q['pel'][0]*f*sc,s.y(t)+(q['pel'][1]+q['dy'])*sc;p=s.C.get(t-1);R0=q.get('schw',(-150.,-50.))
        if p is None: q['_p'],q['_s'],q['_v'],q['_o'],q['_w']=(hx,hy),R0,(0.,0.),0.,0.
        else:
            vx,vy=(max(-34.,min(34.,v)) for v in((hx-p['_p'][0])*f/sc,(hy-p['_p'][1])/sc));ax,ay=p['_s'];ux,uy=p['_v'];ux=ux*.74+(R0[0]-vx*4-ax)*.16;uy=uy*.74+(R0[1]-vy*6-ay)*.16;o,w_=p['_o'],p['_w'];w_=w_*.62+(max(-.8,min(1.3,vx*.05-vy*.05))-o)*.34;q['_p'],q['_s'],q['_v'],q['_o'],q['_w']=(hx,hy),(ax+ux,ay+uy),(ux,uy),o+w_,w_
        if 'schw' in q: q['schw']=q['_s']
        q['ohr']=q.get('ohr',0.)+q['_o'];s.C[t]=q;return q
    def pre(s,t):
        for j in range(max(0,int(t)-14),int(t)): s.at(j)
        return s.at(t)
    def draw(s,c,t,n=0.,vor=None,**k):
        q={**s.pre(t),**k};q={a:b for a,b in q.items() if a[0]!='_'};c.save();c.translate(float(s.x(t)),float(s.y(t)));c.scale(float(s.sc(t)*s.f(t)),float(s.sc(t)));o=s.fn(c,q,3.2,t,n,vor);c.restore();return o
    def welt(s,t,p): q=s.at(t);return s.x(t)+p[0]*s.sc(t)*s.f(t),s.y(t)+(p[1]+q['dy'])*s.sc(t)
def Sag(K,x=0.,y=0.,sc=1.,face=1,**k): return Fig(sag,S0,K,x,y,sc,face,1.8,**k)
def Dime(K,x=0.,y=0.,sc=1.,face=1,**k): return Fig(dime,D0,K,x,y,sc,face,.6,**k)
def Chef(K,x=0.,y=0.,sc=1.,face=1,**k): return Fig(chef,B0,K,x,y,sc,face,1.4,**k)
def schlurf(t,per=34.,st=46.,**k):
    """how the anteater walks: the hips go first, the shoulders come along because they have to. the arms just hang"""
    p=2*pi*t/per;p=p+.30*sin(p);f=lambda a:(6+st*cos(a),-max(0.,16*sin(a)),-.35*max(0,sin(a))+.22*max(0,cos(a))*(sin(a)<0));y=8*cos(2*p);return {**dict(pel=(8.,-126.+y*.6),chest=(-22.+6*sin(p),-262.+y),head=(6.+8*sin(p-.8),-344.+y*1.4),nei=.5+.10*sin(2*p-1.),rus=.5,fl=f(p),fr=f(p+pi),hl=(-40.+26*sin(p-.9),-112.+4*cos(p)),hr=(18.-26*sin(p-.9),-108.-4*cos(p)),al=1.6,ar=1.5),**k}
def tripp(t,per=10.,st=34.,**k):
    """how the armadillo walks: twice as many steps as he'd need, and the arms help"""
    p=2*pi*t/per;p=p+.22*sin(p);f=lambda a:(st*cos(a),-max(0.,26*sin(a)),-.8*max(0,sin(a))+.4*max(0,cos(a)));y=9*abs(sin(p));s=sin(p);return {**dict(pel=(0.,-60.-y),nei=.10+.05*s,head=(56.,-150.-3*cos(2*p)),fl=f(p),fr=f(p+pi),hl=(20.+44*s,-84.-14*abs(s)-y),hr=(34.-44*s,-84.-14*abs(s)-y),al=None,ar=None,kl='faust',kr='faust',bl=1.,br=-1.),**k}
if __name__=='__main__':
    def a(c):
        G=Pic(c);G.fill(R4(0,0,1920,560),'#EFD9B0');G.fill(R4(0,480,1920,80),'#8FB46A');G.fill(R4(0,560,1920,520),'#CFE0D0')
        Y=520
        for x,q in((130,{}),(420,schlurf(4)),(700,schlurf(14))): c.save();c.translate(x,Y);sag(c,q);c.restore()
        for x,q in((960,{}),(1160,tripp(2)),(1360,dict(tripp(6),mund='schrei',w=.0,brow=8.,lid=(0.,0.)))): c.save();c.translate(x,Y);dime(c,q);c.restore()
        c.save();c.translate(1620,Y);chef(c,{});c.restore();c.save();c.translate(1810,Y);dime(c,dict(kugel=1.,rot=.5));c.restore()
        Y=1050
        S=[dict(mund='grins',lid=(.3,.3),hr=(90.,-330.),ar=-1.3,kr='daumen',br=1.),dict(mund='offen',lid=(0.,0.),pr=.7,brow=10.,hl=(-120.,-300.),hr=(110.,-300.),al=-2.,ar=-1.,kl='offen',kr='offen',nei=.0,rus=-.2),dict(nei=.9,rus=.6,zu=[(150,190),(170,240)],lid=(.6,.6),hl=(40.,-150.),hr=(70.,-170.),chest=(20.,-250.),head=(80.,-300.))]
        for i,q in enumerate(S): c.save();c.translate(160+i*330,Y);sag(c,q);c.restore()
        D=[dict(mund='lach',lid=(1.,1.),hl=(-20.,-250.),hr=(110.,-240.),al=-1.8,ar=-1.2,kl='faust',kr='faust',ohr=-.2),dict(mund='zaehne',w=.9,hr=(120.,-150.),ar=0.,kr='zeig'),dict(mund='schmoll',w=.5,hl=(30.,-90.),hr=(20.,-96.),px=-.6,lid=(.3,.3))]
        for i,q in enumerate(D): c.save();c.translate(1110+i*230,Y);dime(c,q);c.restore()
        c.save();c.translate(1780,Y);chef(c,dict(mund='offen',brow=8.,w=.6,hr=(130.,-170.),ar=-.3,kr='zeig',lid=(.2,.2)));c.restore()
    cv2.imwrite('/tmp/golf.jpg',board(a),[1,92])
