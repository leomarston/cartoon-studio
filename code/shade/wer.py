"""wer.py: who's in "Long shadows". He has a shadow that lives. When it eats another shadow, he can do what that one can. python3 wer.py -> /tmp/shade.jpg
Corners, thin lines, one hard shadow in the face: the way the action shows of the 2000s were drawn, but our own people"""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H_,'../bus'));sys.path.insert(0,os.path.join(H_,'../stairs'))
import importlib.util as _u
_s=_u.spec_from_file_location('pik',os.path.join(H_,'../stairs/pik.py'));_m=_u.module_from_spec(_s);_s.loader.exec_module(_m)
for _k,_v in vars(_m).items():
    if not _k.startswith('__'): globals()[_k]=_v
EASE.setdefault('in',lambda u:u*u*u)
def U(f,a,b,t): return EASE[f](lin(a,b,t))
lin2=lambda a,b,u:(lerp(a[0],b[0],u),lerp(a[1],b[1],u))
TU='#150E36';TR='#7B4DFF';TW='#F4F0FF'                           # what his shadow is made of, its edge, its eyes
GOLD='#FFC27A'
class Ab(Pik):
    """evening. n: 0 the sun is still there .. 1 it's gone. warm: how much of the last light lies on everything"""
    def __init__(s,c,lw=4.,n=0.,rand=None,r=(-6.,2.),warm=.16,hell=0.): s.n,s.w,s.h=n,warm,hell;s.mm={};super().__init__(c,lw,1.,rand,r);s.ink='#140C26'
    def f(s,cl):
        if not isinstance(cl,str): return cl
        if cl[0]=='!': return cl[1:]                             # a colour that shines by itself
        if cl not in s.mm:
            A=[int(cl[i:i+2],16) for i in(1,3,5)];W_=(255,170,120);q='#%02x%02x%02x'%tuple(int(a*(1-s.w*(1-s.n))+a*w/255*s.w*(1-s.n)) for a,w in zip(A,W_));q=mixc(q,'#0C1238',.66*s.n*(1-s.h));s.mm[cl]=q
        return s.mm[cl]
    def group(s,parts,shade=(),lw=None,root=None,ink=None,rand=True):
        P=[(p,s.f(q)) for p,q in parts];Q=[(q[0],s.f(q[1]))+tuple(q[2:]) for q in shade];Pic.group(s,P,Q,lw,root,ink)
        if s.rand is None or not rand: return
        c=s.c;B=skia.Rect.MakeEmpty();[B.join(p.getBounds()) for p,_ in parts];B=B.makeOutset(3,3);c.saveLayer(B,None);k=skia.Paint(AntiAlias=True,Color=col(s.rand));[c.drawPath(p,k) for p,_ in parts];c.translate(*s.r);k=skia.Paint(AntiAlias=True,Color=col('#000000'),BlendMode=skia.BlendMode.kDstOut);[c.drawPath(p,k) for p,_ in parts];c.restore()
# ------------------------------------------------------------------ he
Q0=dict(pel=(0.,-214.),chest=(4.,-324.),head=(12.,-404.),tilt=0.,yaw=.5,nod=0.,hl=(-62.,-214.),hr=(66.,-214.),kl='faust',kr='faust',al=None,ar=None,bl=1,br=-1,fl=(-34.,0.,0.),fr=(36.,0.,0.),dl=1,dr=1,lid=(.10,.10),px=.3,py=0.,pr=1.,eye=1.,ang=.2,brow=0.,mouth='zu',J=1.,near='r',sq=1.,gl=1.,gr=1.,sl=1.,sr=1.,schal=(-60.,60.),haar=0.,form=None,fo=1.,glut=0.,rot=0.,dy=0.)
JK,JKD='#E3A23A','#9A5A2E';HM,HMD='#2E2B44','#1C1930';HB,HBD='#4E6690','#2C3A5E';BO,BOD='#D2402F','#7E1E2E';SK,SKD='#C98A60','#84503E';HR,HRD='#2B2550','#17122E'
def boot(x,y,a,d=1,s=1.):
    P=[(-28,-64,0),(-32,-20),(-34,0,0),(74,0,0),(84,-14),(70,-36),(34,-46),(22,-66,0)];return move(blob([(p[0]*d*s,p[1]*s)+tuple(p[2:]) for p in P]),x,y,a),move(poly([(-38*d*s,-10*s),(88*d*s,-10*s),(86*d*s,8*s),(-36*d*s,8*s)]),x,y,a),move(poly([(-34*d*s,-70*s),(26*d*s,-72*s),(26*d*s,-54*s),(-34*d*s,-52*s)]),x,y,a)
def kerl(c,q,lw=4.2,t=0,n=0.,rand=GOLD,r=(-6.,2.),over=None,hell=0.,vorn=None):
    """twelve, thin, a jacket that isn't his size. gl/gr, sl/sr: how big a hand or a foot is, for when it comes at us"""
    q={**Q0,**q};G=Ab(c,lw,n,rand,r,hell=hell);c.save();c.translate(0,q['dy']);c.rotate(math.degrees(q['rot']));c.scale(1/max(.3,q['sq'])**.5,q['sq']);P,C,Hd=q['pel'],q['chest'],q['head'];ax=atan2(C[1]-P[1],C[0]-P[0])+pi/2;R=lambda o,p:add(o,rot(p,ax));out={}
    def bein(h,F,d,near,s):
        an=add(F[:2],rot((-4*d,-58*s),F[2]));k,e,_=ik(h,an,88,84,-d,1.3);cl=HB if near else HBD;b,so,ra=boot(F[0],F[1],F[2],d,s);G.group([(tube([h,k,e],[25,17,15*s**.5]),cl)],[(poly([add(h,(-44,-20)),add(h,(-2,-20)),add(k,(-3,0)),add(e,(-1,20)),add(e,(-44,20)),add(k,(-44,0))]),HBD),(poly([add(k,(-3,-16)),add(k,(18,-6)),add(k,(18,8)),add(k,(-2,10))]),mixc(HB,'#FFFFFF',.16))],root=[(h[0],h[1],26)]);G.group([(b,BO if near else BOD)],[(so,'#F1E4C6' if near else '#A8927E'),(ra,mixc(BO,'#1A1530',.35)),(move(poly([(-60*s*d,-80*s),(-6*s*d,-80*s),(0,-20*s),(-60*s*d,0)]),*F),BOD)]);out['f'+('r' if near else 'l')]=F
    def arm(s,h,kind,a,bend,near,who,gs):
        e,w,_=ik(s,h,82,78,bend,1.28);aa=atan2(w[1]-e[1],w[0]-e[0]) if a is None else a;d=atan2(e[1]-w[1],e[0]-w[0]);n_=(-sin(d),cos(d));G.group([(tube([lin2(e,w,.45),w],[13*gs**.4,11*gs**.6]),SK if near else SKD)]+[(z,SK if near else mixc(SK,SKD,.75)) for z in handp(w,aa,kind,.95*gs,-1 if who=='hl' else 1)],[(ell(w[0]-14*gs,w[1]+16*gs,17*gs,12*gs),SKD,.8)] if near else (),lw=lw*.95)
        J_=JK if near else mixc(JK,JKD,.72);m=lin2(e,w,.52);G.group([(tube([s,e,m],[23,22,20+2*gs],cap=(1,0)),J_)],[(poly([add(s,(-34,10)),add(s,(16,18)),add(e,(8,8)),add(m,(6,10)),add(m,(-34,44)),add(e,(-26,54))]),JKD),(poly([add(m,(n_[0]*40,n_[1]*40)),add(m,(-n_[0]*40,-n_[1]*40)),add(polar(m,d,12),(-n_[0]*40,-n_[1]*40)),add(polar(m,d,12),(n_[0]*40,n_[1]*40))]),HM)],root=[(s[0]+(8 if s[0]<C[0] else -8),s[1]+8,26)] if near else None);out[who]=(w,aa)
    S1,S2=R(C,(-46,8)),R(C,(46,8));P1,P2=R(P,(-17,0)),R(P,(17,0));nl=q['near']=='l'
    a1,a2=((S1,'hl','kl','al','bl','gl'),(S2,'hr','kr','ar','br','gr')) if not nl else ((S2,'hr','kr','ar','br','gr'),(S1,'hl','kl','al','bl','gl'))
    # the jacket flies behind him
    sx,sy=q['schal'];h1,h2=R(P,(-44,6)),R(P,(26,8));T1=(h1[0]+sx*.9,h1[1]+6+sy*.7-.12*abs(sx));T2=(h2[0]+sx*.55,h2[1]+40+sy*.6+.14*abs(sx));m1=(T1[0]*.45+T2[0]*.55,T1[1]*.4+T2[1]*.6-14);G.group([(poly([R(C,(-44,30)),h1,T1,m1,T2,h2,R(C,(20,40))]),mixc(JK,JKD,.80))],[(poly([lin2(h1,T1,.7),(T1[0]-40,T1[1]+30),(T2[0]+30,T2[1]+30),lin2(h2,T2,.72)]),JKD)])
    q.get('hinter') and q['hinter'](G,q,out)
    arm(a1[0],q[a1[1]],q[a1[2]],q[a1[3]],q[a1[4]],False,a1[1],q[a1[5]])
    bein(P1 if not nl else P2,q['fl' if not nl else 'fr'],q['dl' if not nl else 'dr'],False,q['sl' if not nl else 'sr']);bein(P2 if not nl else P1,q['fr' if not nl else 'fl'],q['dr' if not nl else 'dl'],True,q['sr' if not nl else 'sl'])
    ln=hypot(C[0]-P[0],C[1]-P[1]);K=lambda x,u:add(lin2(C,P,u),rot((x,0),ax))
    G.group([(tube([R(C,(2,-4)),add(Hd,(0,30))],[17,15]),SK)],[(poly([add(Hd,(-60,10)),add(Hd,(60,10)),add(R(C,(40,0)),(0,-8)),add(R(C,(-40,0)),(0,-8))]),SKD)])
    G.group([(poly([K(-24,-.2),K(-54,-.04),K(-50,.5),K(-36,1.12),K(36,1.12),K(50,.5),K(54,-.04),K(24,-.2)]),HM)],[(poly([K(-90,-.4),K(-10,-.4),K(0,.4),K(-14,1.3),K(-90,1.3)]),HMD),(poly([K(-80,.38),K(80,.30),K(80,.46),K(-80,.54)]),'#E8DCC8')])
    G.group([(poly([K(-22,-.24),K(-58,-.06),K(-64,.4),K(-52,1.2),K(-14,1.22),K(-20,.5)]),JK),(poly([K(22,-.24),K(58,-.06),K(62,.4),K(48,1.2),K(28,1.2),K(22,.5)]),JK)],[(poly([K(-110,-.3),K(-40,-.3),K(-36,.5),K(-34,1.4),K(-110,1.4)]),JKD),(poly([K(22,.3),K(34,.3),K(34,1.3),K(20,1.3)]),JKD)])
    G.group([(poly([R(C,(-40,-40)),R(C,(-52,-6)),R(C,(-14,14)),R(C,(-8,-18))]),JK),(poly([R(C,(40,-40)),R(C,(50,-6)),R(C,(16,14)),R(C,(10,-18))]),JK)],[(poly([R(C,(-90,-60)),R(C,(-32,-60)),R(C,(-24,20)),R(C,(-90,20))]),JKD)])
    over and over(G,q,out);kopf(G,q,lw,t);arm(a2[0],q[a2[1]],q[a2[2]],q[a2[3]],q[a2[4]],True,a2[1],q[a2[5]]);q.get('davor') and q['davor'](G,q,out);vorn and vorn(G,q,out);c.restore();return out
def kopf(G,q,lw,t=0):
    c=G.c;c.save();c.translate(*map(float,q['head']));c.rotate(math.degrees(q['tilt']));yw,nd=q['yaw'],q['nod'];X,Y=yw*20,nd*13;d=1 if yw>=0 else -1;h=q['haar'];z_=q['glut']
    # hair behind, corners
    G.group([(poly([(-46*d,-60),(-66*d,-34),(-92*d-14*h,-14-14*h),(-62*d,-8),(-84*d-12*h,16-12*h),(-50*d,14),(-52*d,34),(-28*d,20),(20*d,-50)]),HRD)])
    G.group([(blob([(-42,-52,0),(-46,-4),(-34,30,0),(X*.8-8,56,0),(X*.8+14,54,0),(38,24,0),(47,-6),(44,-52,0)]),SK)],[(poly([(-90*d,-80),(-10*d+X*.3,-80),(-22*d+X*.4,-14),(4*d+X*.5,14),(-10*d+X*.6,34),(X*.8,80),(-90*d,80)]),SKD)])
    sg=-d;G.group([(blob([(sg*40,-14),(sg*56,-22),(sg*58,2),(sg*44,14)]),SK)],[(ell(sg*50,-3,5,8),SKD)])
    for i,sg in enumerate((-1,1)):
        k=1-.26*max(0,sg*yw);x,y=X*1.3+sg*21*(1-.12*abs(yw)),-6+Y;a,b=16*k*q['eye'],15*q['eye'];an=q['ang']*sg;E=poly([(x-a,y-b*.5+an*10),(x-a*.2,y-b*(.95)+an*3),(x+a,y-b*.6-an*10),(x+a*.86,y+b*.5),(x+a*.1,y+b*.9),(x-a*.86,y+b*.55)]);G.fill(E,TW if z_>0 else '#FFFDF6',1.,True)
        def in_():
            r_=7.6*q['pr'];u,v=x+q['px']*(a-6),y+q['py']*(b-6);z_<.5 and (G.fill(ell(u,v,r_,r_*1.25),'#3E8E9E',1.,True),G.fill(ell(u,v,r_*.55,r_*.72),TI,1.,True),G.fill(ell(u+2.6,v-3,2.4,2.4),'#FFFFFF',1.,True));l=q['lid'][i]
            if l>-.8: yy=y-b+l*2*b;G.fill(poly([(x-60,y-80),(x+60,y-80),(x+60,yy-an*18),(x-60,yy+an*18)]),mixc(SK,SKD,.6))
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(G.ink),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.55));G.line([(x-a-3,y-b*.5+an*10),(x-a*.2,y-b-1+an*3),(x+a+3,y-b*.6-an*10)],lw*1.4,taper=(.9,.9),sm=False);br=q['brow'];G.line([(x-17,y-b-7-br+an*15),(x+2,y-b-12-br),(x+17,y-b-8-br-an*15)],8.,HRD,(.9,.35),sm=False)
    G.line([(X*1.5+3*d,4+Y),(X*1.75+10*d,16+Y),(X*1.55-1*d,19+Y)],lw*.9,'#4E2620',(.3,.8),sm=False)
    mx,my=X*1.25,34+Y*.8;m=q['mouth'];J=q['J']
    if m=='zu': G.line([(mx-10,my+1),(mx+12,my)],lw*.9,sm=False)
    elif m=='schief': G.line([(mx-11,my+3),(mx+2,my+1),(mx+15,my-7)],lw*.95,sm=False)
    elif m=='smile': G.line([(mx-15,my-4),(mx-3,my+3),(mx+17,my-7)],lw,sm=False)
    elif m=='traurig': G.line([(mx-13,my+4),(mx,my-3),(mx+14,my+4)],lw,sm=False)
    elif m=='o': G.group([(ell(mx+2,my+2,7*J,9*J),'#5A1A2E')],lw=lw*.7,rand=False)
    elif m=='zaehne': G.group([(poly([(mx-19,my-7),(mx+21,my-10),(mx+17,my+8),(mx-14,my+9)]),'#FFFDF6')],[(poly([(mx-30,my),(mx+30,my-2),(mx+30,my),(mx-30,my+2)]),'#1A1524')],lw=lw*.7,rand=False)
    elif m=='grins': G.group([(poly([(mx-17,my-6),(mx+22,my-12),(mx+14,my+7),(mx-8,my+9)]),'#FFFDF6')],lw=lw*.7,rand=False)
    else: G.group([(poly([(mx-19,my-10),(mx+21,my-13),(mx+18,my+10*J),(mx+3,my+20*J),(mx-13,my+12*J)]),'#5A1A2E')],[(ell(mx+2,my+21*J,13,9*J),'#D9506A'),(poly([(mx-20,my-18),(mx+24,my-20),(mx+20,my-6),(mx-15,my-4)]),'#FFFDF6')],lw=lw*.7,rand=False)
    # the hair: a wave that breaks over his forehead
    G.group([(poly([(-50*d,-26),(-60*d,-66),(-40*d-10*h,-104),(-10*d-14*h,-92),(6*d-16*h,-126),(34*d-10*h,-100),(72*d-6*h,-104-6*h),(62*d,-74),(86*d+X*.2,-58+8*h),(56*d+X*.3,-46),(50*d+X*.2,-26),(34*d+X*.4,-42),(18*d+X*.5,-28),(4*d+X*.5,-46),(-16*d+X*.4,-30),(-32*d+X*.2,-44)]),HR)],[(poly([(-90*d,-20),(-90*d,-120),(-30*d,-110),(-34*d,-70),(-14*d,-56),(-30*d,-20)]),HRD),(poly([(10*d-10*h,-104),(34*d-8*h,-88),(58*d,-92),(40*d,-74),(16*d,-84)]),'#5A62C8')])
    c.restore()
FRQ=dict(lid=2.,px=2.5,py=2.5,ang=1.5,brow=1.5,pr=1.5,eye=1.5,head=.6,tilt=.6,yaw=1.,nod=1.,hl=-1.,hr=-1.)
class Kerl:
    """keys: (picture, pose or f(t), how long, how). eyes first, hands last, the jacket and the hair when everything is over"""
    def __init__(s,K,x=0.,y=0.,sc=1.,face=1,fn=None,**base):
        B={**Q0,**base};IN=('dl','dr','bl','br');fz=lambda d:{k:(float(v) if isinstance(v,int) and not isinstance(v,bool) and k not in IN else tuple(float(z) for z in v) if isinstance(v,(tuple,list)) and v and not isinstance(v[0],(tuple,list)) else v) for k,v in {**B,**d}.items()}
        w=lambda p:(lambda t:fz(p(t))) if callable(p) else fz(p);s.T=Ch(*[(k[0],w(k[1]))+tuple(k[2:]) for k in K]);cl=lambda v:v if callable(v) else (lambda t:v);s.x,s.y,s.f,s.sc=cl(x),cl(y),cl(face),cl(sc);s.C={};s.fn=fn or kerl
    def at(s,t):
        if t in s.C: return s.C[t]
        q=dict(s.T(t));S_={}
        for k,d in FRQ.items():
            if k in q and q[k] is not None: S_.setdefault(d,s.T(t+d));q[k]=S_[d].get(k,q[k])
        b=sin(2*pi*t/40.);q['chest']=(q['chest'][0],q['chest'][1]-1.6*b);q['head']=(q['head'][0],q['head'][1]-2.2*b);sc,f=s.sc(t),s.f(t);hx,hy=s.x(t)+q['pel'][0]*f*sc,s.y(t)+(q['pel'][1]+q['dy'])*sc;p=s.C.get(t-1)
        if p is None: q['_p'],q['_s'],q['_v']=(hx,hy),(-54.,70.),(0.,0.)
        else:
            vx,vy=(hx-p['_p'][0])*f/sc,(hy-p['_p'][1])/sc;tx,ty=max(-190.,min(110.,-54-vx*5.5)),max(-190.,min(110.,70-abs(vx)*4.5-vy*5));ax,ay=p['_s'];ux,uy=p['_v'];ux=ux*.62+(tx-ax)*.24;uy=uy*.62+(ty-ay)*.24;q['_p'],q['_s'],q['_v']=(hx,hy),(ax+ux,ay+uy),(ux,uy);q['haar']=q['haar']+max(-1.,min(1.5,abs(vx)*.03-vy*.03+.3*sin(t*.8)*min(1.,abs(vx)*.05)))
        w=8*sin(t*.8)*min(1.,abs(q['_v'][0])*.15+.2);q['schal']=(q['_s'][0],q['_s'][1]+w);s.C[t]=q;return q
    def pre(s,t):
        for j in range(max(0,t-12),t): s.at(j)
        return s.at(t)
    def draw(s,c,t,n=0.,rand=GOLD,r=(-6.,2.),over=None,hell=0.,vorn=None,**k):
        q={**s.pre(t),**k};q={a:b for a,b in q.items() if a[0]!='_'};c.save();c.translate(float(s.x(t)),float(s.y(t)));c.scale(float(s.sc(t)*s.f(t)),float(s.sc(t)));o=s.fn(c,q,4.2,t,n,rand,(r[0]*s.f(t),r[1]),over,hell,vorn);c.restore();return o
    def welt(s,t,p): return s.x(t)+p[0]*s.sc(t)*s.f(t),s.y(t)+(p[1]+s.at(t)['dy'])*s.sc(t)
# ------------------------------------------------------------------ his shadow
def silh(c,f,cl=TU,a=1.,R_=(-1200,-1400,1200,300)):
    """what f draws, but only its outline filled in"""
    k=skia.Paint(Color=col(cl,a));k.setColorFilter(skia.ColorFilters.Blend(col(cl),skia.BlendMode.kSrcIn));k.setAlphaf(a);c.saveLayer(skia.Rect.MakeLTRB(*R_),k);f(c);c.restore()
def augen(c,x,y,s=1.,sl=.35,lid=0.,px=0.,py=0.,cl=TW,a=1.,froh=0):
    """two slits. that's all the face it has"""
    G=Pic(c)
    for sg in(-1,1):
        u=x+sg*24*s
        if froh: G.line([(u-15*s,y+6*s),(u,y-9*s),(u+15*s,y+6*s)],8*s,cl,(.6,.6),a,sm=False);continue
        h=16*s*(1-lid);p=poly([(u-17*s,y+sg*sl*10*s-h*.5),(u+17*s,y-sg*sl*10*s-h*.5),(u+13*s,y+h*.7),(u-13*s,y+h*.7)]);h>1 and G.fill(p,cl,a)
def boden(c,x,y,f,schr=.9,lang=.42,cl='#2A1448',a=.72,aug=None):
    """the shadow on the ground: f draws him with his feet at (0,0). schr: how far it leans, lang: how long it is. aug: (x,y,{..}) eyes in his numbers"""
    c.save();c.translate(x,y);m=skia.Matrix();m.setAll(1.,schr,0,0,lang,0,0,0,1);c.concat(m);silh(c,f,cl,a);aug and augen(c,aug[0],aug[1],**aug[2]);c.restore()
if __name__=='__main__':
    def go(c):
        G=Pic(c);G.fill(R4(0,0,1920,620),'#FF9A5A');G.fill(R4(0,0,1920,300),'#C9508A');G.fill(R4(0,620,1920,460),'#A85A6E')
        P=[dict(),dict(pel=(-10.,-190.),chest=(20.,-296.),head=(50.,-368.),fl=(-90.,0.,0.),fr=(80.,0.,0.),hl=(-80.,-330.),hr=(150.,-330.),kr='faust',gr=1.5,mouth='schrei',ang=.6,yaw=.8),dict(pel=(0.,-300.),chest=(30.,-400.),head=(60.,-470.),fl=(-120.,-190.,.8),fr=(150.,-250.,-.7),sr=1.7,hl=(-120.,-430.),hr=(-30.,-300.),bl=-1,mouth='zaehne',ang=.5,rot=.0),dict(yaw=0.,mouth='schief',hl=(-20.,-300.),hr=(30.,-296.),kl='flach',kr='flach',al=-.6,ar=-2.4,bl=1,br=-1,lid=(.4,.4)),dict(yaw=.2,mouth='o',lid=(-.6,-.6),pr=.6,brow=12.,ang=-.4,hl=(-90.,-300.),hr=(90.,-310.),kl='offen',kr='offen',al=-2.4,ar=-.8)]
        for i,q in enumerate(P):
            x=230+i*370;boden(c,x,1000,lambda c:kerl(c,q),-1.1,.36,aug=(q.get('head',(12,-404))[0]+8,q.get('head',(12,-404))[1]-4,dict(s=1.1)));c.save();c.translate(x,1000);c.scale(1.2,1.2);kerl(c,q,4.2,i);c.restore()
    cv2.imwrite('/tmp/shade.jpg',cv2.resize(np.ascontiguousarray(board(go)),(1600,900),interpolation=cv2.INTER_AREA))
