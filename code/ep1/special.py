"""SPECIAL DRAWINGS. Not the puppet with moved arms: every big moment gets its own drawing of him, points put down by hand, in the same look.
A drawing is a dict of points (see D). Two drawings with the same number of points can be blended: mix(a,b,k) gives a real in-between.
special(c,x,y,D,s,w,flip) puts it on the ground at x,y. Units as in fluff2: the ball is about 196 wide, 210 high, y upwards is negative."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from fluff2 import *
import fluff2 as F2
# ------------------------------------------------------------------ parts
def lint(S,n=17,seed=0,wisp=(),h=.27,sway=0.):
    """any soft shape S with an edge of lint: n lobes of different sizes; wisp = {lobe: length} loose points"""
    X=cr(S,True,12);Y=np.vstack([X,X[:1]]);d=np.hypot(*np.diff(Y,axis=0).T);s=np.r_[0,np.cumsum(d)];L=s[-1];at=lambda q:np.array([np.interp(q%L,s,Y[:,0]),np.interp(q%L,s,Y[:,1])])
    ar=np.sum(X[:,0]*np.roll(X[:,1],-1)-np.roll(X[:,0],-1)*X[:,1]);sg=1 if ar>0 else -1
    def q_(p,o):
        a,b=at(p-3),at(p+3);t=(b-a)/(np.hypot(*(b-a))+1e-9);m=at(p);return (m[0]+sg*t[1]*o,m[1]-sg*t[0]*o)
    W=np.array([1+.42*sin(seed*2.3+i*2.1)+.22*sin(i*5.3+seed) for i in range(n)]);E=np.r_[0,np.cumsum(W)/W.sum()]*L;O=[];wi=dict(wisp)
    for i in range(n):
        a,b=E[i],E[i+1];l=b-a;o=l*h*(1+.16*sin(seed+i*1.9));O+=[(*q_(a,-1.5),0),q_(a+l*.20,o*.66),q_(a+l*(.50+.05*sway),o),q_(a+l*.82,o*.66)]
        if i in wi: O[-1:]=[(*q_(b+l*.10,o*.5+wi[i]),0),(*q_(b-l*.04,o*.30),0)]
    return O
def R2(L,x,y,a,s=1.,mir=1): ca,sa=cos(a)*s,sin(a)*s;return [(x+q[0]*ca-q[1]*mir*sa,y+q[0]*sa+q[1]*mir*ca,*q[2:]) for q in L]
def ribbon(S,wt,wv,k=1.,step=2.5):
    """the two edges of a band along S; inside a tight bend it gets narrower, so nothing crosses itself"""
    X,L=even(cr(S,False,10),step,False);m=len(X);t=np.linspace(0,1,m);W=np.interp(t,wt,wv)*k;d=np.gradient(X,axis=0);l=np.hypot(d[:,0],d[:,1])+1e-9;nx,ny=d[:,1]/l,-d[:,0]/l;pw=lambda V,r:np.convolve(np.pad(V,r,'edge'),np.ones(2*r+1)/(2*r+1),'valid')
    ka=pw(np.gradient(np.unwrap(np.arctan2(d[:,1],d[:,0])))/step,6);WA=pw(np.minimum(W,.74/np.maximum(-ka,1e-4)),7);WB=pw(np.minimum(W,.74/np.maximum(ka,1e-4)),7);WA[-7:]=W[-7:];WB[-7:]=W[-7:];return X,d/l[:,None],nx,ny,W,WA,WB,m
def sear(P,S,k=1.,inner=True,fold=0):
    """an ear along its own middle line S (from the root to the tip)"""
    X,d,nx,ny,W,WA,WB,m=ribbon(S,[0,.10,.25,.40,.55,.70,.84,.95,1],[15,22,27.5,29.5,29,25,17,7,1.5],k);l=np.ones(m);pk=[int(v) for v in np.linspace(0,m-1,13)]
    A=[(X[i,0]+nx[i]*WA[i],X[i,1]+ny[i]*WA[i]) for i in pk];B=[(X[i,0]-nx[i]*WB[i],X[i,1]-ny[i]*WB[i]) for i in pk];tip=(X[-1,0]+d[-1,0]/l[-1]*4,X[-1,1]+d[-1,1]/l[-1]*4,0);O=A[:-1]+[tip]+B[:-1][::-1];P.fill(O,FU);P.stroke(P.pts(O,False),None,False)
    if inner:
        q=.56;pj=[int(v) for v in np.linspace(m*.10,m*.95,9)];A=[(X[i,0]+nx[i]*(WA[i]*q-1),X[i,1]+ny[i]*(WA[i]*q-1)) for i in pj];B=[(X[i,0]-nx[i]*(WB[i]*q+1),X[i,1]-ny[i]*(WB[i]*q+1)) for i in pj];P.fill(A+B[::-1],PK);P.line(A,P.w*.55,(.5,.5),INK)
def sarm(P,S,w=(23,18,16),col=FU):
    X,d,nx,ny,W,WA,WB,m=ribbon(S,np.linspace(0,1,len(w)),np.array(w)*.5);A=np.c_[X[:,0]+nx*WA,X[:,1]+ny*WA];B=np.c_[X[:,0]-nx*WB,X[:,1]-ny*WB];P.c.drawPath(topath(np.vstack([A,B[::-1]])),fillp(col));P.stroke(A,P.w*.9,False,(.05,0.));P.stroke(B,P.w*.9,False,(.05,0.));a,b=cr(S,False,8)[-6],S[-1];return atan2(b[1]-a[1],b[0]-a[0])
SH_=dict(                                                    # hands drawn for one job. wrist at 0,0, fingers towards +x, thumb up
 cover=([(0,-11),(12,-18),(24,-30),(36,-35),(41,-27),(34,-18,0),(54,-20),(68,-15),(69,-8),(60,-5,0),(74,-4),(80,2),(72,7,0),(76,11),(73,18),(56,20),(34,19),(14,17),(0,11)],[[(60,-5),(46,-5),(36,-4)],[(72,7),(52,7),(40,7)]]),
 pinch=([(0,-11),(14,-19),(32,-24),(50,-20),(63,-9),(66,-1),(60,3),(52,-4),(40,-9),(34,-4,0),(46,3),(59,6),(64,12),(56,17),(42,15),(38,22),(26,27),(12,22),(0,12)],[[(30,-8),(24,-2),(24,8)],[(40,15),(32,14),(28,10)]]),
 palm=([(0,-11),(12,-17),(22,-31),(32,-39),(39,-34),(37,-24),(34,-15,0),(56,-22),(72,-22),(76,-14),(64,-8),(52,-6,0),(74,-3),(84,4),(78,11),(56,8,0),(68,16),(72,25),(62,29),(42,22),(20,19),(0,12)],[[(18,-10),(26,-2),(24,10)]]),
 paw=([(0,-12),(14,-17),(30,-17),(41,-12),(45,-3,0),(47,3),(43,8,0),(43,14),(32,19),(14,17),(0,12)],[[(45,-3),(37,-3),(31,-2)],[(43,8),(36,8),(30,8)]]))
for k_,v_ in HANDS.items(): SH_.setdefault(k_,v_)
def shand(P,x,y,a,kind,mir=1,s=1.,col=FU):
    if kind=='grip': return grip(P,x,y,a,mir,s,1,col)
    O,Cs=SH_[kind];X=P.shape(R2(O,x,y,a,s,mir),col);[P.line(R2(q,x,y,a,s,mir),P.w*.75) for q in Cs];return X
def grip(P,x,y,a,mir=1,s=1.,part=0,col=FU):
    """a fist round something. part 0 = palm (draw the thing after it), part 1 = everything (fingers in front)"""
    P.shape(R2([(0,-12),(10,-19),(26,-22),(38,-16),(42,0),(38,16),(26,22),(10,18),(0,12)],x,y,a,s,mir),col)
    if part:
        for v in(13,1,-11): P.shape(R2([(12,v-6),(22,v-7),(33,v-6),(39,v),(33,v+6),(22,v+7),(12,v+6),(9,v)],x,y,a,s,mir),col,P.w*.85)
        P.shape(R2([(2,-13),(12,-21),(24,-24),(33,-20),(32,-13),(22,-13),(12,-9),(4,-6)],x,y,a,s,mir),col,P.w*.85)
def sfoot(P,x,y,a,m=1,s=1.,sole=False):
    if not sole: P.shape(R2([(-24*m,-4),(-25*m,-16),(-12*m,-26),(12*m,-27),(38*m,-25),(60*m,-18),(68*m,-7),(58*m,1),(20*m,2),(-12*m,2)],x,y,a,s),LI);P.line(R2([(60*m,-15),(52*m,-11),(48*m,-5)],x,y,a,s),P.w*.75);P.line(R2([(47*m,-20),(40*m,-14),(38*m,-7)],x,y,a,s),P.w*.75)
    else: P.shape(R2([(-19,2),(-23,-20),(-20,-44),(-14,-56),(-4,-61),(8,-60),(17,-53),(22,-38),(22,-16),(16,2)],x,y,a,s),LI);[P.fill(R2([(q+4.6*cos(v),r+5.4*sin(v)) for v in np.linspace(0,2*pi,9,endpoint=False)],x,y,a,s),'#C9A9BE') for q,r in((-11,-45),(0,-50),(11,-44))];P.fill(R2([(-9,-14),(-10,-26),(0,-32),(10,-26),(9,-14),(0,-9)],x,y,a,s),'#C9A9BE')
def seye(P,e,i,w=1.):
    """e = x,y,rx,ry,rot, open, look x,y, lid, slope of the lid, lower lid"""
    x,y,rx,ry,ro,o,lx,ly,lid,la,lo=(tuple(e)+(0,)*11)[:11];T=lambda L:R2(L,x,y,ro)
    if o<.14: P.line(T([(-rx*.95,8),(-rx*.3,-3),(rx*.35,-3),(rx*.95,7)]),P.w*1.25*w,(.25,.25));P.line(T([(-rx*.5,17),(0,14),(rx*.5,17)]),P.w*.6*w,(.5,.5));return
    h=ry*min(1.35,o);X=P.shape(T([(rx*cos(a)*(1+(.07 if i==0 else -.10)*sin(a)),h*sin(a)) for a in np.linspace(0,2*pi,18,endpoint=False)]),WH,P.w*.85*w);pr=rx*(.365 if i==0 else .44)*(.85 if o>1.12 else 1.);px,py=lx*(rx-pr*.75),ly*(h-pr*1.2)
    def ins():
        P.fill(T([(px+pr*cos(a)*.92,py+pr*1.42*sin(a)) for a in np.linspace(0,2*pi,16,endpoint=False)]),INK)
        if lid: yy=-h+2*h*lid;q=T([(-rx*1.6,-h*1.8,0),(rx*1.6,-h*1.8,0),(rx*1.6,yy+la*rx*1.5,0),(0,yy-5*(1-abs(la))),(-rx*1.6,yy-la*rx*1.5,0)]);P.fill(q,FU);P.line([q[4][:2],q[3],q[2][:2]],P.w*.95*w,(0,0))
        if lo: yy=h-2*h*lo;q=T([(-rx*1.6,h*1.8,0),(rx*1.6,h*1.8,0),(rx*1.6,yy+5,0),(0,yy-5),(-rx*1.6,yy+5,0)]);P.fill(q,FU);P.line([q[4][:2],q[3],q[2][:2]],P.w*.8*w,(0,0))
    P.clip(X,ins)
def smuz(P,mz,kind='flat',m=1.,w=1.):
    """nose, two cheeks of the muzzle, mouth. mz = x,y,rot,size, width of the near and of the far cheek"""
    x,y,ro,s,wn,wf=mz;M=lambda L:R2([((q[0]-60)*(wn if q[0]<60 else wf),q[1]+92,*q[2:]) for q in L],x,y,ro,s);MS=lambda L,col,lw=None:P.shape(M(L),col,(lw or P.w)*w);ML=lambda L,lw=None,tp=(.35,.45),col=INK:P.line(M(L),(lw or P.w*.85)*w,tp,col);MF=lambda L,col:P.fill(M(L),col)
    ny=-112+(-3 if kind in('scream','laugh') else 0)
    if kind in('scream','laugh'):
        h=(52 if kind=='scream' else 34)*m;Z=MS([(14,-92),(34,-98),(58,-99),(84,-95),(99,-88),(97,-70+h*.15),(90,-76+h*.8),(72,-72+h),(46,-72+h),(24,-78+h*.8),(12,-74+h*.15)],MO);P.clip(Z,lambda:MS([(26,-70+h*.78),(40,-78+h*.62),(56,-73+h*.66),(72,-79+h*.62),(88,-70+h*.8),(76,-60+h),(40,-60+h)],TO,P.w*.6))
    elif kind=='o': MS([(58+13*m*cos(a),-66+17*m*sin(a)) for a in np.linspace(0,2*pi,14,endpoint=False)],MO)
    if kind in('smile','laugh','scream','squash'): tx,ty=60,-80+(2 if kind!='smile' else 0);MS([(tx-15,ty-6),(tx-17,ty+15),(tx-10,ty+20),(tx-2,ty+18,0),(tx-1,ty-6)],WH,P.w*.75);MS([(tx-1,ty-6),(tx-1,ty+18,0),(tx+7,ty+19),(tx+12,ty+14),(tx+12,ty-6)],WH,P.w*.75)
    wd=8 if kind in('scream','laugh','smile') else 0;far=[(62,-106),(78,-109),(94,-102),(101,-90),(97,-78),(82,-74),(66,-80)];near=[(58,-104),(40,-109),(18-wd*.3,-104),(3-wd,-91),(6-wd,-77),(22,-70),(46,-74),(60,-82)]
    MS(far,LI,P.w*.85);MS(near,LI,P.w*.9);MF([(50,-101),(66,-101),(66,-83),(50,-83)],LI);ML([(59,-98),(60,-88),(61,-81)],P.w*.75,(.1,.2));[MF([(q+2*cos(a),r+2*sin(a)) for a in np.linspace(0,2*pi,8,endpoint=False)],FUD) for q,r in((26,-92),(35,-87),(27,-83),(84,-91),(79,-86))]
    if kind=='smile': ML([(6-wd,-86),(-1-wd,-92),(-7-wd,-91)],P.w*.9,(.2,.4));ML([(8,-74),(24,-62),(42,-62)],P.w*.8,(.5,.3))
    if kind=='flat': ML([(42,-64),(58,-61),(74,-64)],P.w*1.05,(.3,.3))
    if kind=='sad': ML([(36,-60),(48,-66),(60,-67),(72,-65),(82,-58)],P.w*1.1,(.3,.3))
    if kind=='wobble': P.stroke(P.pts(M([(34+i*6,-64+(4.5*m if i%2 else -4.5*m)) for i in range(9)]),False),P.w*w,False)
    if kind=='grit': Z=MS([(26,-72),(58,-76),(92,-72),(94,-54),(60,-50),(24,-54)],WH);P.clip(Z,lambda:([ML([(q,-80),(q-1,-46)],P.w*.6,(0,0)) for q in(36,47,58,69,80)],ML([(20,-62),(60,-64),(98,-62)],P.w*.6,(0,0))))
    MS([(46,ny-7),(60,ny-11),(74,ny-7),(69,ny+3),(60,ny+8),(51,ny+3)],PKD,P.w*.8)
# ------------------------------------------------------------------ putting a drawing together
def mix(a,b,k):
    def m(u,v):
        if isinstance(u,(int,float)) and isinstance(v,(int,float)): return u+(v-u)*k
        if isinstance(u,(list,tuple)) and isinstance(v,(list,tuple)) and len(u)==len(v): return type(u)(m(p,q) for p,q in zip(u,v))
        return u if k<.5 else v
    o={}
    for q in {**a,**b}:
        if q in a and q in b: o[q]=m(a[q],b[q]) if q not in('order','n','seed','wisp') else (a if k<.5 else b)[q]
        elif q in (a if k<.5 else b): o[q]=(a if k<.5 else b)[q]
    return o
ORDER=('hair','legF','earF','armF','body','spot','clip','face','cap','earN','legN','armN')
def special(c,x,y,D,s=1.,w=4.6,flip=1,extra=None,shade=1.):
    """extra = {name of a layer: function(P)} drawn just before that layer, e.g. the thing in his hand"""
    c.save();c.translate(x,y-D.get('up',0.)*s);c.rotate(math.degrees(D.get('rot',0.)));c.scale(s*flip*D.get('sx',1.),s*D.get('sy',1.));D.get('lean') and c.skew(-D['lean'],0);P=Pen(c,w/s,None,D.get('seed',0));ex=extra or {};out={}
    def ear_(k): q=D.get(k);q and sear(P,q,D.get('ek',1.))
    def arm_(k,hk):
        S=D.get(k)
        if S: a=sarm(P,S,D.get('aw',(23,18,16)));kd,ro,mi,hs_=D[hk];out[k]=(*S[-1],a+ro);shand(P,*S[-1],a+ro,kd,mi,hs_)
    def leg_(k):
        q=D.get(k)
        if q: h,kn,f=q;P.tube([h,kn,(f[0]-10*cos(f[2])*f[3]*f[4]+12*sin(f[2])*f[4],f[1]-10*sin(f[2])*f[4]-14*cos(f[2])*f[4])],(26,21,18),FU,ends=(False,False)) if len(f)<6 or f[5]!=2 else None;sfoot(P,f[0],f[1],f[2],f[3],f[4],len(f)>5 and f[5]==1)
    def body_():
        B=P.shape(lint(D['S'],D.get('n',17),D.get('seed',0),D.get('wisp',((3,12),(9,15))),D.get('h',.27),D.get('sway',0.)),FU);out['B']=B
        'belly' in D and P.fill(lint(D['belly'],9,3,(),.24),LI,1.,B);formshade(c,B,flip,shade);P.stroke(B,None,True);[P.line(q,P.w*.8,(.45,.55)) for q in D.get('fuzz',())]
        for q in D.get('folds',()): P.line(q,P.w*.95,(.25,.4))
    def spot_():
        q=D.get('spot')
        if not q: return
        x_,y_,k_,b_=q
        if b_>0: P.shape([(x_+b_*k_*cos(a),y_+b_*sin(a)) for a in np.linspace(0,2*pi,20,endpoint=False)],'#C9A24A',P.w*.7);P.stroke(cr([(x_+b_*.7*k_*cos(a),y_+b_*.7*sin(a)) for a in np.linspace(0,2*pi,18,endpoint=False)],True),P.w*.45,True,col='#8E6528');[P.fill([(x_+(dx*b_/11+2.1*b_/11*cos(a))*k_,y_+dy*b_/11+2.1*b_/11*sin(a)) for a in np.linspace(0,2*pi,8,endpoint=False)],INK) for dx,dy in((-3,-3),(3,3))]
        else: P.fill([(x_+13*k_*cos(a),y_+10*sin(a)) for a in np.linspace(0,2*pi,12,endpoint=False)],FUD);[P.line([(x_+v,y_),(x_+v*3-6,y_+12),(x_+v*2.2-10,y_+30),(x_+v*4-6,y_+42)],P.w*.7,(.0,.4),'#C9A24A') for v in(-3,4)]
    def face_():
        E=D.get('ey') or ();
        for i in((1,0) if D.get('near',0)==0 else (0,1)):
            if i<len(E) and E[i]: seye(P,E[i],i)
        D.get('mz') and smuz(P,D['mz'],D.get('mouth','flat'),D.get('m',1.))
        for i,b in enumerate(D.get('br') or ()):
            if b: x_,y_,l_,a_,k_=b;P.stroke(P.pts(R2([(-l_,4),(0,-6-6*k_),(l_,4)],x_,y_,a_),False),P.w*2.1,False,(.35,.45))
    def cap_():
        q=D.get('cap')
        if q:
            T=lambda L:R2(L,*q[:3]);n=9;z=[]
            for i in range(n+1):
                t=pi-pi*i/n;z.append((41*cos(t),4+12*sin(t),.0));i<n and z.append((43*cos(t-pi*.5/n),9+13*sin(t-pi*.5/n)))
            P.shape(T([(-31,-15),(-40,-2)]+z+[(40,-2),(31,-15),(16,-23),(-16,-23)]),CA);[P.line(T([(38*cos(pi-pi*i/n),6+11*sin(pi-pi*i/n)),(31*cos(pi-pi*i/n),-6+8*sin(pi-pi*i/n))]),P.w*.55,(0.,.5)) for i in range(1,n)];P.shape(T([(29*cos(a),-15+8.5*sin(a)) for a in np.linspace(0,2*pi,14,endpoint=False)]),CAL,P.w*.6)
    L=dict(hair=lambda:D.get('hair') and P.line(D['hair'],P.w*.62,(.0,.35)),legF=lambda:leg_('lF'),legN=lambda:leg_('lN'),earF=lambda:ear_('eF'),earN=lambda:ear_('eN'),armF=lambda:arm_('aF','hF'),armN=lambda:arm_('aN','hN'),body=body_,spot=spot_,clip=lambda:D.get('clip') and clip_(P,*D['clip']),face=face_,cap=cap_)
    for q in D.get('order',ORDER):
        if q in ex: ex[q](P)
        q in L and L[q]()
    'end' in ex and ex['end'](P);c.restore();return out
# ------------------------------------------------------------------ the drawings
D={}
# he has taken it, and it fell to bits. A tight ball; both ears pulled down over the eyes like a hood, held fast under the chin
D['grief']=dict(S=[(-98,-34),(-98,-84),(-74,-128),(-26,-150),(34,-148),(80,-122),(98,-76),(88,-30),(48,-6),(-14,-2),(-66,-6)],n=17,seed=2,wisp=((2,13),(14,16),(16,12)),h=.25,belly=[(-6,-30),(10,-50),(44,-52),(74,-40),(74,-14),(40,-4),(6,-10)],
 eF=[(56,-134),(64,-164),(94,-160),(108,-124),(104,-88),(94,-54)],eN=[(-4,-136),(-10,-170),(20,-180),(36,-144),(32,-98),(18,-58)],ey=None,mz=(62,-74,.04,.90,.82,.78),mouth='wobble',m=1.1,br=None,
 aF=[(96,-66),(124,-52),(124,-34),(102,-46)],hF=('grip',.5,-1,.90),aN=[(-54,-80),(-64,-46),(-34,-24),(4,-46)],hN=('grip',-.05,1,1.),lF=((66,-20),(84,-14),(80,2,-.06,1,.94)),lN=((-10,-18),(6,-12),(4,5,.04,1,1.)),
 spot=(-56,-94,.7,19.),clip=(-84,-52,-.5,1.),hair=[(-46,-136),(-74,-156),(-108,-140),(-118,-108)],fuzz=[[(-84,-92),(-74,-86),(-70,-76)],[(-40,-128),(-32,-120),(-32,-110)],[(-66,-26),(-54,-24),(-46,-16)]],
 order=('hair','legF','body','spot','clip','legN','earF','earN','face','armF','armN'))
D['peek']={**D['grief'],'eN':[(-10,-138),(-44,-170),(-30,-204),(4,-190),(8,-138),(-4,-78)],'ey':[(34,-116,25,31,.05,1.,.85,.50,.14,-.14,.10),None],'aN':[(-54,-80),(-80,-48),(-54,-34),(-18,-62)],'br':[(30,-162,22,-.30,0.),None],'order':('hair','legF','body','spot','clip','legN','earF','face','earN','armF','armN')}
# dusk. Nothing fits. Chin on one arm, everything hangs
D['slump']=dict(S=[(-118,-12),(-128,-52),(-98,-94),(-44,-110),(14,-112),(66,-106),(108,-80),(120,-42),(104,-12),(50,-2),(-30,0),(-90,-2)],n=18,seed=4,wisp=((10,14),(12,18),(14,12)),h=.24,belly=[(20,-20),(40,-34),(90,-30),(104,-14),(60,-4),(24,-6)],
 eN=[(4,-104),(-22,-136),(-72,-140),(-118,-106),(-142,-56),(-150,-12)],eF=[(64,-100),(84,-134),(126,-134),(154,-96),(164,-44),(160,-8)],ey=[(44,-68,28,30,.0,1.,.35,.85,.50,.10,0),(90,-66,19,24,.0,1.,.35,.85,.50,-.10,0)],mz=(82,-28,.10,.95,1.04,.92),mouth='sad',m=1.,br=[(40,-112,24,-.28,.1),(94,-104,16,.28,.1)],
 aN=[(-24,-44),(2,-14),(50,-6),(104,-8)],hN=('paw',.10,1,.95),aF=None,lN=((-84,-30),(-108,-16),(-120,4,3.10,-1,.92)),spot=(-34,-62,.85,-1.),clip=(-72,-40,-.4,1.),hair=[(-36,-106),(-62,-130),(-98,-124),(-112,-98)],fuzz=[[(-100,-66),(-90,-60),(-86,-50)],[(-52,-98),(-44,-90),(-46,-80)],[(-46,-20),(-34,-18),(-26,-10)]],cap=(32,-112,.06),
 order=('hair','lN','legN','earF','body','spot','clip','earN','face','cap','armN'))
D['listen']={**D['slump'],'S':[(-116,-12),(-126,-56),(-96,-104),(-42,-126),(18,-132),(72,-126),(110,-96),(120,-54),(104,-14),(50,-2),(-30,0),(-90,-2)],
 'eN':[(0,-122),(-22,-172),(-36,-222),(-38,-268),(-26,-312),(-6,-346)],'eF':[(60,-120),(84,-168),(108,-206),(140,-232),(180,-236),(214,-218)],'ey':[(46,-92,28,34,.0,1.04,.95,-.10,.0,.0,0),(92,-92,19,27,.0,1.04,.95,-.10,.0,.0,0)],'mz':(86,-48,.02,.98,1.02,.92),'mouth':'flat','br':[(42,-138,24,-.10,.2),(96,-132,16,.10,.2)],'cap':(26,-134,.02)}
# not one step further. His own ear for a sword
D['lunge']=dict(S=[(-72,-58),(-96,-108),(-78,-158),(-26,-188),(38,-190),(90,-166),(112,-124),(98,-84),(56,-62),(8,-60),(-34,-46)],n=17,seed=5,wisp=((1,16),(3,14),(16,18)),h=.25,belly=[(10,-66),(20,-88),(56,-92),(92,-84),(80,-66),(40,-58)],
 eF=[(16,-182),(-8,-222),(-52,-246),(-112,-250),(-160,-236)],ey=[(38,-138,28,36,.06,1.12,.90,-.45,.0,0,0),(86,-142,18.5,30,.06,1.12,.90,-.45,.0,0,0)],mz=(88,-98,-.02,.98,1.,.92),mouth='grit',m=1.,br=[(34,-190,28,.42,.0),(94,-184,18,-.30,.0)],
 aF=[(88,-122),(128,-120),(166,-150)],hF=('grip',.30,1,1.),aN=[(-54,-112),(-108,-104),(-150,-58)],hN=('open',.1,-1,1.),lF=((44,-72),(104,-68),(112,2,-.02,1,1.)),lN=((-46,-68),(-104,-42),(-156,2,-.05,1,1.)),
 spot=(-34,-106,.85,-1.),clip=(-72,-66,-.6,1.),hair=[(-40,-180),(-74,-212),(-112,-206),(-126,-178)],fuzz=[[(-78,-122),(-68,-114),(-66,-102)],[(-44,-160),(-36,-152),(-36,-140)],[(-14,-190),(-8,-182),(-10,-172)]],
 order=('hair','legF','earF','armF','body','spot','clip','face','legN','armN'))
# on tiptoe, long and low, the hook as far away from himself as it goes
_sn=dict(S=[(-92,-78),(-108,-116),(-90,-150),(-38,-166),(28,-172),(86,-160),(114,-124),(104,-84),(62,-64),(-4,-62),(-58,-60)],n=17,seed=6,wisp=((1,18),(3,13),(15,14)),h=.25,belly=[(8,-68),(22,-88),(60,-90),(96,-82),(82,-66),(40,-60)],
 eN=[(-8,-166),(-40,-200),(-98,-210),(-162,-192)],eF=[(36,-168),(18,-208),(-34,-236),(-98,-240)],ey=[(42,-122,28,36,.04,1.05,.85,.15,0,0,0),(88,-126,18.5,29,.04,1.05,.85,.15,0,0,0)],mz=(90,-84,.02,.98,1.,.92),mouth='flat',m=1.,br=[(38,-174,24,-.15,.2),(94,-168,15,.12,.2)],
 aF=[(92,-108),(136,-116),(182,-122)],hF=('pinch',.05,1,.95),aN=[(-44,-120),(-88,-134),(-120,-170)],hN=('rest',.2,-1,1.),spot=(-34,-104,.85,-1.),clip=None,hair=[(-44,-160),(-78,-184),(-116,-176),(-128,-148)],fuzz=[[(-80,-116),(-70,-108),(-68,-96)],[(-50,-146),(-42,-138),(-42,-126)]],
 order=('hair','legF','earF','armF','body','spot','face','earN','legN','armN'))
D['sneakA']={**_sn,'lF':((40,-74),(98,-70),(96,-46,.72,1,.95)),'lN':((-52,-74),(-84,-48),(-126,-42,.80,1,1.))}
D['sneakB']={**_sn,'S':[(q[0],q[1]-10) for q in _sn['S']],'lF':((30,-80),(6,-50),(-16,-40,.78,1,.95)),'lN':((-44,-80),(12,-84),(2,-46,.30,1,1.)),'up':0.}
# the light goes on: a piece of lint, nothing else. Only that it holds its breath
D['flat']=dict(S=[(-158,-4),(-150,-30),(-104,-46),(-40,-56),(30,-58),(94,-50),(146,-32),(160,-4),(80,3),(-80,3)],n=20,seed=7,wisp=((1,12),(4,10),(8,14),(12,16)),h=.24,belly=[(-24,-6),(-14,-22),(30,-24),(70,-18),(74,-4),(20,0)],
 eN=[(-96,-40),(-140,-62),(-196,-46),(-240,-6)],ey=[(-14,-38,27,30,.0,.0,0,0,0,0,0),(38,-40,20,26,.0,.0,0,0,0,0,0)],mz=(26,-18,.0,.86,1.05,1.0),mouth='',m=1.,br=None,aN=[(-70,-16),(-106,-4),(-146,0)],hN=('paw',.0,-1,.85),aF=[(96,-18),(124,-4),(156,0)],hF=('paw',.0,1,.85),lF=((130,-14),(150,-10),(190,2,-.10,1,.85)),
 spot=(-70,-32,.9,-1.),clip=(-118,-22,-1.2,.9),fuzz=[[(-126,-30),(-116,-26),(-112,-18)],[(84,-40),(92,-34),(92,-26)]],order=('legF','earN','armF','body','spot','clip','face','armN'))
D['flatpeek']={**D['flat'],'ey':[(-14,-54,27,33,.0,1.05,.55,-.7,0,0,0),(38,-40,20,26,.0,.0,0,0,0,0,0)]}
# bent down to somebody small: seen from there, from below
D['down']=dict(S=[(-104,-26),(-128,-88),(-112,-156),(-60,-196),(0,-204),(60,-196),(112,-156),(128,-88),(104,-26),(52,-4),(0,0),(-52,-4)],n=18,seed=8,wisp=((3,14),(9,16),(15,12)),h=.24,belly=[(-60,-30),(-40,-56),(0,-60),(40,-56),(60,-30),(30,-8),(-30,-8)],
 eN=[(-46,-190),(-74,-246),(-88,-306),(-78,-362)],eF=[(46,-190),(74,-246),(96,-300),(124,-344)],ey=[(-33,-134,31,43,-.05,1.1,.12,.62,0,0,0),(33,-134,31,43,.05,1.1,-.12,.62,0,0,0)],mz=(0,-74,.0,1.18,.95,1.0),mouth='o',m=.8,br=[(-36,-194,26,-.12,.2),(36,-194,26,.12,.2)],
 aN=[(-104,-70),(-140,-40),(-136,-6)],hN=('paw',.35,1,1.05),aF=[(104,-76),(156,-60),(150,-18)],hF=('point',.25,1,1.05),spot=(-104,-104,.5,-1.),clip=(112,-58,.5,1.),hair=[(-70,-186),(-108,-206),(-146,-188),(-154,-158)],fuzz=[[(-92,-140),(-84,-132),(-84,-122)],[(92,-120),(84,-112),(84,-102)]],
 order=('hair','earF','earN','body','spot','clip','face','armN','armF'))
# the cookie is as heavy as he is. Three different ways of nearly dropping it; it lies on both hands (the hands are at P1,P2 = where its lower edge must be)
_ca=dict(n=17,wisp=((2,14),(14,16),(16,12)),h=.25,mouth='grit',m=1.,spot=(-46,-96,.85,11.),clip=(-80,-56,-.6,1.),fuzz=[[(-80,-104),(-70,-96),(-68,-84)],[(-56,-46),(-44,-44),(-36,-34)]],cap=None,order=('hair','legF','armF','earF','body','spot','clip','face','legN','earN','armN'))
D['carryA']={**_ca,'seed':9,'S':[(-88,-40),(-100,-88),(-84,-136),(-36,-160),(24,-158),(74,-134),(96,-92),(88,-46),(48,-22),(-10,-18),(-58,-22)],'belly':[(-8,-36),(8,-56),(44,-58),(76,-46),(74,-28),(36,-18),(4,-20)],'eN':[(-40,-148),(-84,-166),(-126,-148),(-150,-108)],'eF':[(52,-148),(88,-172),(128,-160),(150,-122)],
 'ey':[(18,-116,28,30,.0,1.,.25,-.75,0,0,.18),(66,-118,18.5,26,.0,1.,.25,-.75,0,0,.18)],'mz':(62,-78,.02,1.,1.,1.),'br':[(14,-154,26,.32,.0),(70,-150,16,-.30,.0)],'aN':[(-60,-104),(-116,-130),(-92,-196)],'hN':('palm',1.35,-1,.95),'aF':[(76,-104),(136,-128),(112,-196)],'hF':('palm',-1.35,1,.95),'lF':((44,-34),(92,-32),(70,2,.05,1,1.)),'lN':((-44,-34),(-92,-30),(-58,3,-.05,-1,1.)),'hair':[(-52,-140),(-86,-190),(-120,-196),(-140,-170)]}
D['carryB']={**_ca,'seed':9,'rot':.0,'S':[(-70,-34),(-94,-80),(-92,-130),(-54,-164),(4,-172),(58,-154),(88,-114),(90,-64),(58,-28),(4,-16),(-40,-18)],'belly':[(6,-34),(18,-56),(52,-62),(80,-54),(78,-34),(44,-20),(16,-20)],'eN':[(-52,-150),(-98,-160),(-134,-134),(-148,-92)],'eF':[(40,-164),(72,-196),(114,-194),(144,-162)],
 'ey':[(18,-128,28,32,.10,1.,.45,.75,0,0,.0),(64,-122,18.5,27,.10,1.,.45,.75,0,0,.0)],'mz':(64,-86,.10,1.,1.,1.),'br':[(14,-170,26,.36,.0),(72,-156,16,-.24,.0)],'aN':[(-62,-112),(-122,-124),(-118,-190)],'hN':('palm',1.25,-1,.95),'aF':[(74,-110),(122,-140),(84,-210)],'hF':('palm',-1.2,1,.95),'lF':((50,-40),(112,-56),(110,-22,.10,1,1.)),'lN':((-30,-30),(-68,-22),(-34,3,.0,1,1.)),'hair':[(-60,-146),(-96,-186),(-130,-186),(-146,-160)]}
D['carryC']={**_ca,'seed':9,'S':[(-96,-46),(-110,-94),(-94,-138),(-48,-162),(10,-164),(66,-148),(98,-112),(98,-66),(62,-30),(4,-18),(-56,-24)],'belly':[(2,-34),(16,-56),(52,-60),(84,-50),(82,-32),(46,-20),(12,-20)],'eN':[(-46,-152),(-80,-186),(-124,-192),(-160,-168)],'eF':[(48,-158),(88,-174),(126,-156),(144,-116)],
 'ey':[(14,-120,28,33,-.06,1.1,-.1,-.6,0,0,.0),(62,-126,18.5,28,-.06,1.1,-.1,-.6,0,0,.0)],'mz':(58,-84,-.08,1.,1.,1.),'mouth':'wobble','br':[(8,-162,26,-.30,.1),(66,-160,16,.26,.1)],'aN':[(-66,-108),(-112,-146),(-74,-208)],'hN':('palm',1.35,-1,.95),'aF':[(80,-104),(146,-116),(142,-182)],'hF':('palm',-1.45,1,.95),'lF':((44,-34),(74,-24),(62,3,.03,1,1.)),'lN':((-52,-36),(-120,-60),(-120,-24,.55,1,1.)),'hair':[(-58,-144),(-92,-196),(-128,-206),(-150,-182)]}
if __name__=='__main__':
    names=sys.argv[1].split(',') if len(sys.argv)>1 else list(D);F=[]
    for n_ in names:
        a,*b=n_.split('>');q=D[a] if not b else mix(D[a],D[b[0].split(':')[0]],float(b[0].split(':')[1]));fr=Frame('#7A4038');fr.c.drawRect(skia.Rect(0,900,1920,1080),fillp('#A9857F'));shadow=__import__('fx2').shadow;shadow(fr.c,960,905,300,40);special(fr.c,960,900,q,3.2,8.);F.append(fr.arr())
    sheet(F,"special.png",3,640)
