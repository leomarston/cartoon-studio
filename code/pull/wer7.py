"""wer7.py: she's red, he's blue. Same pushes, different pulls, and iron comes along anyway. python3 wer7.py -> /tmp/wer7.jpg
Nothing else in this town is red or blue. So one always knows who's pulling. Poses are written as angles here, that's quicker when somebody's in the air"""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(H_,'../gate')]
from ort5 import *
R7,R7D='#D8392F','#9A2430';B7,B7D='#2F63C4','#1F3F86';CR7,CR7D='#EFE6CC','#C9BC9A';HA7,HA7D='#BE8260','#91583F';SW7,SW7D='#332B38','#211B26';MA7,MA7D='#4C4856','#34313E';SL7,SL7D='#93A06C','#69754B';SD7,SD7D='#D3BE8A','#A89163';HO7,HO7D='#57525E','#3D3944';EI,EID,EIL='#6B7075','#494D54','#8E9391'
W7=({'th':92.,'sh':94.,'ua':60.,'fa':58.,'s':(32.,44.,24.),'hh':54.,'sb':24.,'hb':13.,'r':(25.,21.,29.,12.),'li':(15.,12.,11.),'ar':(12.,10.,9.)},{'th':44.,'sh':46.,'ua':44.,'fa':42.,'s':(30.,40.,16.),'hh':52.,'sb':44.,'hb':24.,'r':(56.,62.,54.,30.),'li':(21.,18.,15.),'ar':(17.,14.,12.)})
def dg(a): return math.radians(a)
def po(w,le=0.,kr=0.,al=(118.,96.),ar=(62.,84.),ll=(98.,90.),lr=(82.,92.),hy=None,ko=0.,kx=0.,ky=0.,**k):
    """a pose out of angles. 90 is down, 0 is right, -90 is up"""
    D=W7[w];H=(0.,hy if hy is not None else -(D['th']+D['sh'])*.985-20.);a=-90+le;s=D['s'];B=polar(H,dg(a),s[0]);C=polar(B,dg(a+kr*.5),s[1]);N=polar(C,dg(a+kr),s[2]);hd=add(polar(N,dg(a+kr*1.3+ko),D['hh']),(kx,ky));o={};la=dg(le+kr*.6)
    for n,sg,A in(('al',-1,al),('ar',1,ar)): S=add(C,rot((sg*D['sb'],-4),la));E=polar(S,dg(A[0]),D['ua']);o[n]=(E,polar(E,dg(A[1]),D['fa']));o['w'+n[1]]=dg(A[1])
    for n,sg,A in(('ll',-1,ll),('lr',1,lr)): S=add(H,rot((sg*D['hb'],4),dg(le)));K=polar(S,dg(A[0]),D['th']);o[n]=(K,polar(K,dg(A[1]),D['sh']));o['f'+n[1]]=dg(A[2]) if len(A)>2 else 0.
    return {**o,'sp':(H,B,C,N),'hd':hd,'ti':dg((le+kr)*.35),**k}
def pranke(G,W,a,kd,s,cl,cd,sg=1,lw=3.4):
    """the hand. mostly it's a fist, and there's a plate on it"""
    T=lambda P:[(*add(W,rot((p[0]*s,p[1]*s*sg),a)),*p[2:]) for p in P]
    if kd=='offen':
        for i,g in enumerate((-.62,-.2,.2,.58)): b=add(W,rot((26*s,g*40*s*sg),a));e=polar(b,a+g*.9*sg,34*s);G.group([(tube([b,e],[11*s,10*s]),cl)],lw=lw)
        G.group([(blob(T([(-22,-26,0),(8,-32),(34,-26),(38,0),(32,26),(6,30),(-22,24,0)])),cl)],[(blob(T([(-40,4,0),(0,12),(50,6,0),(50,50,0),(-40,50,0)])),cd)],lw=lw);G.group([(tube([add(W,rot((-4*s,24*s*sg),a)),add(W,rot((14*s,48*s*sg),a))],[11*s,10*s]),cl)],lw=lw);G.group([(ell(*add(W,rot((14*s,0),a)),15*s,17*s,a),CR7)],lw=lw*.8);return
    G.group([(blob(T([(-24,-28,0),(6,-36),(38,-33),(52,-16),(54,8),(44,28),(8,34),(-24,28,0)])),cl)],[(blob(T([(-40,6,0),(10,14),(70,6,0),(70,60,0),(-40,60,0)])),cd)],lw=lw);G.group([(blob(T([(43,-26,0),(58,-20),(61,2),(56,20),(44,24,0),(48,0)])),CR7)],[(blob(T([(40,6,0),(70,4,0),(70,40,0),(40,40,0)])),CR7D)],lw=lw*.8);[G.line([add(W,rot((22*s,u*s*sg),a)),add(W,rot((42*s,u*s*sg),a))],lw*.8,TI,(.7,.3),sm=False) for u in(-14,2,16)];G.group([(blob(T([(-4,14),(16,6),(32,14),(28,30),(6,36),(-6,28)])),cl)],lw=lw*.9)
def stiefel(G,F,a,s,cl,cd,lw=3.4):
    fx=1 if cos(a)>=0 else -1;T=lambda P:[(*add(F,rot((p[0]*s,p[1]*s*fx),a)),*p[2:]) for p in P];G.group([(blob(T([(-22,-40,0),(-28,-4),(-27,12,0),(56,12,0),(58,-4),(36,-18),(22,-40,0)])),cl)],[(blob(T([(-40,-50,0),(-10,-50,0),(-12,-8),(60,0,0),(60,30,0),(-40,30,0)])),cd)],lw=lw);G.group([(poly([p[:2] for p in T([(-30,10),(60,10),(60,22),(-30,22)])]),CR7)],lw=lw*.8);G.group([(poly([p[:2] for p in T([(-26,-44),(26,-44),(25,-32),(-27,-32)])]),CR7)],lw=lw*.8)
def mund7(G,x,y,q,s=1.,lw=3.4):
    M,cu,b=max(0.,q['M']),q['cu'],q['mb'];x+=q['ms']*14*s;w=(15+13*b)*s
    if q['za']>.05:
        h=(7+8*q['za'])*s;P=[(x-w,y-h*.6-cu*8*s,0),(x,y-h*.7),(x+w,y-h*.6-cu*8*s,0),(x+w*.9,y+h*.6-cu*4*s),(x,y+h),(x-w*.9,y+h*.6-cu*4*s)];K=blob(P);G.group([(K,ZA)],lw=lw);G.clip(K,lambda:([G.line([(x+u*w,y-30*s),(x+u*w,y+30*s)],lw*.6,sm=False) for u in(-.5,0,.5)],G.line([(x-w,y-cu*5*s),(x,y+1),(x+w,y-cu*5*s)],lw*.6)));return
    if M>.04:
        h=(6+44*M)*s;P=[(x-w,y-cu*10*s,0),(x-w*.4,y-5*s-max(0,-cu)*6*s),(x+w*.4,y-5*s-max(0,-cu)*6*s),(x+w,y-cu*10*s,0),(x+w*.82,y+h*.62),(x,y+h),(x-w*.82,y+h*.62)];K=blob(P);G.group([(K,MA)],[(ell(x,y+h*1.02,w*.72,h*.46),ZU)],lw=lw);M>.2 and G.clip(K,lambda:G.group([(blob([(x-w,y-30*s,0),(x+w,y-30*s,0),(x+w*.8,y+(2+5*M)*s,0),(x,y+(5+6*M)*s),(x-w*.8,y+(2+5*M)*s,0)]),ZA)],lw=lw*.7));return
    G.line([(x-w,y-cu*8*s),(x,y+cu*6*s),(x+w,y-cu*8*s)],lw*1.25,TI,(.6,.6));abs(cu)>.5 and [G.line([(x+sg*(w+1*s),y-cu*8*s-5*s),(x+sg*(w+5*s),y-cu*8*s),(x+sg*(w+1*s),y-cu*8*s+5*s)],lw*.8) for sg in(-1,1)]
G0=dict(lo=(.12,.12),lu=(0.,0.),px=.2,py=0.,pu=1.,an=0.,br_=0.,ri=0.,na=0.,ae='',M=0.,mb=.5,cu=0.,ms=.2,za=0.,ya=.6,hs=1.,gl=1.,gr=1.,sl=1.,sr_=1.,pl='faust',pr='faust',vl=0,vr=1,ro=0.,sq=1.,flip=1,sw=((-30.,0.),(-62.,8.),(-92.,20.),(-120.,34.)),zor=0.,sr=(30.,30.,30.,15.))
def kind(c,q,t=0,rand=None,r=(0,0),lw=3.4,vor=None,hinter=None):
    q={**G0,**q,'t_':t};w=int(round(q['wer']));D=W7[w];lw=q.get('lw',lw);G=P5(c,lw);c.save();S_=q['sp'];H,B,C,N=S_;c.translate(0,H[1]);c.rotate(math.degrees(q['ro']));c.scale(1/max(.3,q['sq'])**.5,q['sq']);c.translate(0,-H[1]);out=dict(q);hinter and hinter(G,q,out);ac=atan2(C[1]-B[1],C[0]-B[0])+pi/2;ah=atan2(B[1]-H[1],B[0]-H[0])+pi/2;cl,cd=(R7,R7D) if w==0 else (B7,B7D);T=(MA7,MA7D) if w==0 else (SD7,SD7D);nf=lambda p,a,x,y=0:add(p,rot((x,y),a));lR=D['li'];aR=D['ar']
    def bein(k,near):
        K,F=q[k][:2];h=nf(H,ah,(1 if near else -1)*D['hb'],4);a,b=(HO7,HO7D) if near else (HO7D,'#2E2B34');s=q['sl' if k=='ll' else 'sr_'];G.group([(tube([h,K,F],[lR[0],lR[1]*s,lR[2]*s]),a)],[(tube([add(h,(-6,3)),add(K,(-6,3)),add(F,(-5,2))],[lR[0]*.6,lR[1]*.6*s,lR[2]*.6*s]),b)],lw=lw);stiefel(G,F,q['f'+k[1]],(.86 if w==0 else .92)*s,cl if near else mixc(cl,cd,.6),cd,lw)
    def arm(k,near):
        E,W=q[k][:2];o=nf(C,ac,(1 if k=='ar' else -1)*D['sb'],-4);s=q['gl' if k=='al' else 'gr'];wi=q['wl' if k=='al' else 'wr'];kd=q['pl' if k=='al' else 'pr'];a,b=((CR7,CR7D) if w==0 else T) if near else ((CR7D,'#A89A78') if w==0 else (SD7D,'#8A744C'));m=lin2(E,W,.86);G.group([(tube([o,E,m],[aR[0],aR[1]*(.6+.4*s),aR[2]*s]),a)],[(tube([add(o,(-3,6)),add(E,(-3,6)),add(m,(-2,5))],[aR[0]*.6,aR[1]*.55,aR[2]*.6*s]),b)],lw=lw,root=[(o[0],o[1],aR[0])] if near else None);pranke(G,W,wi,kd,(.86 if w==0 else .92)*s,cl if near else mixc(cl,cd,.45),cd,1 if k=='ar' else -1,lw);g=wi+pi/2;p=polar(W,wi,-22*s);G.group([(tube([polar(p,g,25*s),polar(p,g,-25*s)],[8*s,8*s],False),CR7)],lw=lw*.8);out['w'+k[1]]=W
    # what trails: her scarf, the end of his hood
    if w==0: L=[nf(N,ac,-6,2)]+[add(N,p) for p in q['sw']];Q_=spline(L,8.);n=len(Q_);v=np.linspace(0,1,n)**1.3*7*np.sin(t*.45-np.linspace(0,4,n));Q_=Q_+np.stack([v*0,v],1);G.group([(tube(Q_,list(np.linspace(11,17,n)),False),SL7)],[(tube(Q_+np.array([0,8.]),list(np.linspace(6,9,n)),False),SL7D)],lw=lw);[G.line([tuple(Q_[n-1]+np.array([0,u])),tuple(Q_[n-1]+np.array([-14.,u*1.2+3*sin(t*.5+u)]))],lw*.9,sm=False) for u in(-10,0,10)]
    not q['vl'] and arm('al',False);not q['vr'] and arm('ar',False);bein('ll',False);bein('lr',True);r_=D['r']
    if w==0:
        J=blob([(*nf(N,ac,-13,2),0),nf(C,ac,-31,-10),nf(B,ah,-24,0),nf(H,ah,-30,8),(*nf(H,ah,-52,64),0),(*nf(H,ah,6,48),0),(*nf(H,ah,46,62),0),nf(H,ah,30,8),nf(B,ah,24,0),nf(C,ac,31,-10),(*nf(N,ac,14,2),0)]);G.group([(tube([H,B,C,N],r_),CR7)],lw=lw);G.group([(J,T[0])],[(blob([(*nf(N,ac,-40,-10),0),(*nf(N,ac,-6,-4),0),nf(B,ah,-6,0),(*nf(H,ah,-20,70),0),(*nf(H,ah,-80,80),0)]),T[1])],lw=lw);G.group([(blob([(*nf(N,ac,2,2),0),(*nf(N,ac,16,4),0),nf(B,ah,17,0),(*nf(H,ah,22,24),0),(*nf(H,ah,8,22),0),nf(B,ah,7,0)]),CR7)],lw=lw*.8);G.group([(tube([nf(N,ac,-17,2),nf(N,ac,0,8),nf(N,ac,18,1)],[11,12,11]),SL7)],[(tube([nf(N,ac,-17,8),nf(N,ac,0,15),nf(N,ac,18,8)],[5,6,5]),SL7D)],lw=lw)
    else:
        J=blob([nf(N,ac,-34,2),nf(C,ac,-56,-8),nf(B,ah,-64,0),nf(H,ah,-56,14),(*nf(H,ah,-38,30),0),(*nf(H,ah,38,30),0),nf(H,ah,56,14),nf(B,ah,64,0),nf(C,ac,56,-8),nf(N,ac,34,2)]);G.group([(J,T[0])],[(blob([(*nf(N,ac,-90,-20),0),(*nf(N,ac,-26,-10),0),nf(B,ah,-34,0),(*nf(H,ah,-20,40),0),(*nf(H,ah,-90,40),0)]),T[1]),(tube([nf(H,ah,-70,22),nf(H,ah,0,28),nf(H,ah,70,22)],[9,9,9]),T[1])],lw=lw);G.group([(blob([(*nf(B,ah,-26,4),0),(*nf(B,ah,34,4),0),(*nf(H,ah,40,8),0),(*nf(H,ah,-32,8),0)]),T[1])],lw=lw*.8)
    if q.get('kopf',1)==1: (q['vr'] and q.get('ah',0)) and arm('ar',True);kopf7(G,q,t,lw)
    q['vl'] and arm('al',True);q['vr'] and not q.get('ah',0) and arm('ar',True);vor and vor(G,q,out);c.restore();return out
def kopf7(G,q,t,lw):
    c=G.c;w=int(round(q['wer']));X=q['ya'];c.save();c.translate(*map(float,q['hd'][:2]));c.rotate(math.degrees(q['ti']));c.scale(q['hs'],q['hs']);z=q['zor'];wi=4*sin(t*.21)
    if w==0:
        # hair like a helmet with a tail. it's got its own opinion
        G.group([(blob([(-38,40,0),(-58,0),(-52,-48),(-10,-70),(36,-60),(54,-26),(50,16,0),(20,0),(-10,30)]),SW7)],lw=lw);G.group([(blob([(-40,-44,0),(-74-20*z,-70-26*z),(-120-20*z,-60-40*z+wi,0),(-92,-40-10*z),(-104,-12-10*z+wi,0),(-62,-10),(-46,-8,0)]),SW7)],lw=lw)
        G.group([(tube([(-6,36),(-2,60)],[13,13]),HA7D)],lw=lw);F=blob([(-34,-34,0),(40,-38,0),(47,-8),(43,20),(24,46),(6,50),(-18,36),(-34,8)]);G.group([(F,HA7)],[(blob([(-60,-60,0),(-14,-60,0),(-16,0),(-2,34),(10,70,0),(-60,70,0)]),HA7D)],lw=lw);ex,ey,er=X*13,-6,(14,16)
        G.group([(ell(-34,8,9,13),HA7)],[(ell(-32,10,5,8),HA7D)],lw=lw)
    else:
        S=[add((-30,-44),p) for p in((0,0),)]+[add((-46,-50),(p[0]*.8,p[1]-20)) for p in q['sw']];Q_=spline(S,8.);n=len(Q_);v=np.linspace(0,1,n)**1.3*7*np.sin(t*.4-np.linspace(0,4,n));Q_=Q_+np.stack([v*0,v],1);G.group([(tube(Q_,list(np.linspace(34,7,n)),False),SD7)],[(tube(Q_+np.array([-2,12.]),list(np.linspace(20,4,n)),False),SD7D)],lw=lw)
        G.group([(blob([(-62,34),(-72,-8),(-56,-54),(-8,-76),(42,-64),(66,-24),(66,18),(44,48),(0,58),(-42,54)]),SD7)],[(blob([(-100,-90,0),(-40,-90,0),(-44,-20),(-30,40),(0,80,0),(-100,80,0)]),SD7D)],lw=lw);F=blob([(-40,-20),(-20,-48),(24,-50),(52,-28),(58,6),(44,34),(8,44),(-30,34),(-44,8)]);G.group([(F,HA7)],[(blob([(-70,-60,0),(-24,-60,0),(-28,-10),(-14,30),(10,60,0),(-70,60,0)]),HA7D)],lw=lw);G.group([(blob([(-30,-40,0),(-10,-56),(26,-56),(48,-36,0),(34,-32),(28,-22,0),(14,-34),(2,-24,0),(-10,-36)]),'#6B4530')],lw=lw*.9);ex,ey,er=X*13+4,-8,(16,18)
    for i,sg in enumerate((-1,1)): k=1-.2*max(0,-sg*X) if 0 else 1-.22*max(0,sg*X);x=ex+sg*17*(1 if w==0 else 1.12)*(1-.08*abs(X));auge5(G,x,ey,er[0]*k,er[1],q,i,HA7D if i==0 else HA7,lw,1);braue(G,x,ey-er[1]-7-q['br_'],er[0]*.92*k,q['an']*1.2,i,4.2 if w==0 else 5.4,SW7 if w==0 else '#4E3022')
    nx=ex+3*X;G.line([(nx,ey+12),(nx+9*(1 if X>=0 else -1),ey+20),(nx-1,ey+22)],lw*.95);[G.fill(ell(ex+sg*20+u,ey+22+v,1.8,1.8),HA7D) for sg in(-1,1) for u,v in((0,0),(6,3),(-5,4))] if w==1 else None
    mund7(G,ex+2,ey+(34 if w==0 else 33),q,.92 if w==0 else 1.,lw)
    if w==0: G.group([(blob([(-40,-30,0),(-36,-62),(4,-72),(44,-58),(54,-22,0),(38,-30),(26,-20,0),(4,-34),(-12,-18,0),(-24,-24)]),SW7)],[(blob([(-10,-62),(24,-60),(32,-52),(0,-54)]),'#5B5068')],lw=lw)
    c.restore()
def Ma(K,**k): return Fig(K,fn=kind,base={**G0,**po(0),'wer':0},schlepp=k.pop('schlepp',1.),**k)
def Bo(K,**k): return Fig(K,fn=kind,base={**G0,**po(1),'wer':1},schlepp=k.pop('schlepp',1.),**k)
# ------------------------------------------------------------------ what one can see of it
def schweif(c,S,t,k,cl,n=7,w=20.,a=.9):
    """where the glove's just been"""
    P=[S.welt(max(0,t-i*.8),tuple(S.at(max(0,t-i*.8))[k][1])) for i in range(n)];l=sum(hypot(*np.subtract(P[i],P[i+1])) for i in range(n-1))
    if l<70: return
    Q_=spline(P,14.);Pic(c).fill(tube(Q_,list(np.linspace(w,1.,len(Q_))),False),cl,a*min(1.,(l-70)/160.))
def feld(c,a,b,t,zieh=1,n=4,cl='#FFF8E2',w=5.,k=1.,al=.95):
    """the lines one learns about at school. zieh>0: it wants together"""
    G=Pic(c);d=np.subtract(b,a);l=hypot(*d)+1e-6;e=d/l;q=np.array([-e[1],e[0]])
    for i in range(n):
        h=(i-(n-1)/2.)*min(150.,l*.24)*k
        if zieh>0: P=spline([tuple(a),tuple(np.array(a)+d*.5+q*h*1.6),tuple(b)],10.)
        else: m=(np.array(a)+np.array(b))/2.;P=None
        if P is not None:
            m=len(P)
            for j in range(0,m-6,12): u=int(j+(t*2.2)%12);v=min(m-1,u+6);v-u>2 and G.line([tuple(P[x]) for x in range(u,v,2)],w,cl,(.4,.8),al)
        else:
            for sg,o in((-1,a),(1,b)): g=atan2(*(e*sg)[::-1]);z=((t*.09+i*.25)%1.);r=60+z*200;G.line([polar(o,g+pi+u*.5,r) for u in(-1.,-.5,0,.5,1.)] if 0 else [polar(tuple(m),g+u*.42,40+r*.8) for u in(-1.,-.5,0,.5,1.)],w*(1-z)+1,cl,(.2,.2),al*(1-z))
def knall7(c,x,y,d,r=150.,cl='#FFF8E2',n=11,seed=1):
    """when something's hit something. flat, for four pictures"""
    if not 0<=d<6: return
    R=random.Random(seed);k=(.7,1.,1.08,1.02,.9,.6)[int(d)];P=[]
    for i in range(n*2): g=i*pi/n+seed;P.append((x+cos(g)*r*k*(R.uniform(.9,1.35) if i%2==0 else .52),y+sin(g)*r*k*(R.uniform(.8,1.2) if i%2==0 else .48)))
    G=P5(c,3.2);G.group([(poly(P),cl)]);d>=2 and G.fill(ell(x,y,r*.2*(d-1),r*.17*(d-1)),'#E9D9A8',.9)
def huf(c,x,y,s=1.,a=0.,t=0,lo=(1.,1.),px=0.,py=0.,ae='',M=0.,an=0.,za=0.,lw=3.4,ges=1,klein=0):
    """the head. two ends, and it knows which is which"""
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);G=P5(c,lw/s**.8);U=blob([(-160,-190,0),(-162,-40),(-140,70),(-70,140),(0,154),(70,140),(140,70),(162,-40),(160,-190,0),(78,-190,0),(76,-60),(60,2),(28,34),(0,40),(-28,34),(-60,2),(-76,-60),(-78,-190,0)]);G.group([(U,EI)],[(blob([(-200,-200,0),(-126,-200,0),(-124,-30),(-90,60),(-20,110),(60,170,0),(-200,170,0)]),EID),(tube([(62,-190),(60,-60),(40,20)],[9,9,5]),EIL)])
    for sg,cl,cd in((-1,R7,R7D),(1,B7,B7D)): u=sg*119;G.group([(poly([(u-42,-196),(u+42,-196),(u+42,-112),(u-42,-112)]),cl)],[(poly([(u-44,-200),(u-16,-200),(u-16,-108),(u-44,-108)]),cd)]);G.group([(poly([(u-44,-114),(u+44,-114),(u+44,-98),(u-44,-98)]),CR7)])
    if ges:
        q=dict(L0,lo=lo,lu=(0.,0.),px=px,py=py,ae=ae,ri=0.,na=0.,pu=1.,an=an,t_=t);[(G.group([(ell(sg*58,52,41 if sg<0 else 34,39 if sg<0 else 33),EID)]),auge5(G,sg*58,52,32 if sg<0 else 26,31 if sg<0 else 26,q,i,'#7E8486',lw/s**.8*1.1)) for i,sg in enumerate((-1,1))]
        h=6+70*M;w=46+10*M
        if za>.05 or M>.04: K=blob([(-w,100,0),(0,94),(w,100,0),(w*.9,104+h*.7),(0,106+h),(-w*.9,104+h*.7)]);G.group([(K,'#2A2228')]);G.clip(K,lambda:G.group([(poly([(-w+i*w/2.5,92),(-w+(i+1)*w/2.5,92),(-w+(i+.5)*w/2.5,112+20*min(1,M+za))]),'#CFC7AE') for i in range(5)]+[(poly([(-w+i*w/2.5,112+h),(-w+(i+1)*w/2.5,112+h),(-w+(i+.5)*w/2.5,98+h-14*min(1,M+za))]),'#CFC7AE') for i in range(5)],lw=lw/s**.8*.7))
        else: G.line([(-34,112),(0,117),(36,110)],lw/s**.8*1.5)
    c.restore()
# ------------------------------------------------------------------ what lies about
RO,ROD='#A8794F','#7C563A';OL,OLD='#848A66','#5F654A';GR7,GR7D='#9A978A','#706E66';MV,MVD='#83748A','#5E5268';BG,BGD='#CFC3A4','#A39777'
def teil(c,n,x,y,a=0.,s=1.,lw=3.4):
    """a piece of something. x,y: the middle"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=P5(c,lw/max(.2,s)**.7)
    if n=='fass': G.group([(blob([(-42,-58,0),(42,-58,0),(48,0),(42,58,0),(-42,58,0),(-48,0)]),OL)],[(R4(-60,-60,40,120),OLD)]+[(R4(-60,v,120,8),OLD) for v in(-26,18)])
    elif n=='reifen': G.group([(ell(0,0,58,58),'#3B383F')],[(ell(-8,10,50,48),'#2B2930')]);G.group([(ell(0,0,28,28),GR7)],[(ell(-6,8,24,22),GR7D)]);G.fill(ell(0,0,8,8),TI)
    elif n=='kiste': G.group([(R4(-52,-46,104,92),BG)],[(R4(-60,-50,34,100),BGD)]);G.line([(-52,-46),(52,46)],7.,BGD,(1,1),sm=False);[G.line([(-52,v),(52,v)],3.,TI,(1,1),.7,sm=False) for v in(-16,16)]
    elif n=='wasch': G.group([(rrect(-54,-62,108,124,8),'#D5D2C4')],[(R4(-60,-70,34,140),'#A8A598'),(R4(-60,-62,120,20),'#A8A598')]);G.group([(ell(2,12,34,34),GR7D)]);G.group([(ell(2,12,24,24),'#4B4F55')],[(ell(-4,18,20,18),'#383B41')])
    elif n=='rohr': G.group([(R4(-22,-90,44,180),RO)],[(R4(-30,-90,24,180),ROD)]);[G.group([(R4(-30,v,60,18),RO)],[(R4(-30,v,24,18),ROD)]) for v in(-94,76)]
    elif n=='motor': G.group([(blob([(-58,-20,0),(-40,-50,0),(36,-50,0),(56,-14,0),(48,44,0),(-46,44,0)]),GR7)],[(blob([(-70,-60,0),(-20,-60,0),(-24,60,0),(-70,60,0)]),GR7D)]);[G.group([(R4(-34+k*24,-66,16,22),EID)]) for k in range(3)];G.group([(ell(20,10,18,18),RO)])
    elif n=='eimer': G.group([(poly([(-36,-40),(36,-40),(26,42),(-26,42)]),MV)],[(poly([(-46,-46),(-14,-46),(-10,50),(-46,50)]),MVD)]);G.line([(-34,-38),(0,-78),(34,-38)],5.)
    elif n=='kuehl': G.group([(rrect(-52,-96,104,192,10),BG)],[(R4(-60,-100,34,200),BGD)]);G.line([(-52,-30),(52,-30)],4.,sm=False);[G.group([(R4(28,v,9,34),EID)]) for v in(-72,-10)]
    elif n=='auto': G.group([(blob([(-210,40,0),(-214,-10),(-180,-34,0),(-104,-42,0),(-60,-104,0),(70,-106,0),(124,-44,0),(196,-28),(214,10),(208,44,0)]),MV)],[(R4(-230,14,460,60),MVD),(blob([(-230,-40,0),(-120,-40,0),(-84,-120,0),(-40,-120,0),(-70,-20,0),(-230,-10,0)]),MVD)]);G.group([(poly([(-84,-46),(-50,-92),(-6,-93),(-6,-46)]),'#C9D3C2'),(poly([(8,-46),(8,-93),(62,-94),(98,-46)]),'#C9D3C2')]);[(G.group([(ell(u,46,40,40),'#3B383F')]),G.group([(ell(u,46,19,19),GR7)])) for u in(-126,126)];G.group([(ell(196,-4,11,14),'#F2E3A6')])
    elif n=='wanne': G.group([(blob([(-130,-46,0),(130,-46,0),(120,20),(84,50,0),(-84,50,0),(-120,20)]),'#E2DDCB')],[(blob([(-150,-10,0),(-100,0),(-60,30),(150,30,0),(150,70,0),(-150,70,0)]),'#B3AE9C')]);G.group([(rrect(-142,-58,284,18,8),'#EFEBDC')]);[G.group([(ell(u,58,12,12),RO)]) for u in(-70,70)]
    elif n=='anker': G.group([(tube([(0,-110),(0,96)],[13,15],False),EID),(tube([(-54,-66),(54,-66)],[10,10],False),EID)]);G.group([(tube([(-96,30),(-74,78),(0,108),(74,78),(96,30)],[9,15,19,15,9]),EID)],[(tube([(-90,48),(-60,92),(0,118)],[4,8,8]),'#33363C')]);[G.group([(poly([(sg*120,40),(sg*92,-6),(sg*70,44)]),EID)]) for sg in(-1,1)];G.group([(tube([polar((0,-132),k*pi/8,24) for k in range(17)],[7]*17,False),EID)])
    elif n=='topf': G.group([(rrect(-40,-28,80,60,8),GR7)],[(R4(-50,-30,26,70),GR7D)]);G.group([(R4(38,-18,60,12),EID)])
    elif n=='rad': G.group([(tube([polar((0,0),k*pi/12,56) for k in range(25)],[6]*25,False),'#3B383F')]);[G.line([(0,0),polar((0,0),k*pi/4,54)],2.6,sm=False,taper=(1,1)) for k in range(8)];G.group([(ell(0,0,10,10),GR7)])
    c.restore()
# ------------------------------------------------------------------ and when it all comes together
SL=[('rohr',.9),('fass',1.),('anker',1.25),('reifen',1.1), ('fass',1.),('wasch',1.), ('kuehl',1.05),('motor',1.3),('auto',1.0),('kiste',1.),('reifen',1.05),('topf',1.), ('fass',1.),('wasch',1.1), ('reifen',1.15),('rohr',.9),('fass',.95),('wanne',.95),('eimer',.9),('rad',1.1),('kiste',.8),('motor',.8),('topf',.9), ('kiste',1.15),('reifen',1.15),('reifen',1.05),('motor',1.05),('kuehl',.95),('fass',1.2)]
Z0=dict(hu=(0.,-330.),br=(10.,-590.),ko=(20.,-850.),ka=0.,hl=(-420.,-330.),el=(-330.,-560.),hr=(430.,-330.),er=(350.,-570.),fl_=(-170.,0.),fr_=(190.,0.))
def plaetze(q):
    """where everything goes if it wants to be somebody"""
    h,b,k,HL,EL,HR,ER,FL,FR=[np.array(q[n][:2],float) for n in('hu','br','ko','hl','el','hr','er','fl_','fr_')];an=lambda a,b_:atan2(b_[1]-a[1],b_[0]-a[0])+pi/2;SL_=b+np.array([-190.,-40.]);SR_=b+np.array([190.,-40.]);HF,HG=h+np.array([-100.,40.]),h+np.array([100.,40.]);m=lambda a,b_,u:a+(b_-a)*u
    P=[(m(SL_,EL,.6),an(SL_,EL)),(m(EL,HL,.36),an(EL,HL)),(HL,an(EL,HL)+pi),(SL_,0.), (m(HF,FL,.36),an(HF,FL)*.5),(FL+np.array([0.,-62.]),0.), (m(h,b,.36)+np.array([-96.,0.]),.12),(m(h,b,.30)+np.array([60.,10.]),-.1),(b+np.array([0.,4.]),q.get('ba',-.05)),(h+np.array([-10.,30.]),.1),(b+np.array([110.,96.]),0.),(b+np.array([-60.,100.]),.6), (m(HG,FR,.36),an(HG,FR)*.5),(FR+np.array([0.,-66.]),0.), (SR_,0.),(m(SR_,ER,.6),an(SR_,ER)),(m(ER,HR,.36),an(ER,HR)),(HR,an(ER,HR)+pi+.1),(b+np.array([-100.,-86.]),-.4),(h+np.array([84.,-40.]),0.),(b+np.array([96.,-92.]),.3),(h+np.array([-90.,-30.]),.2),(b+np.array([20.,-110.]),.1), (m(HF,FL,.62),an(HF,FL)*.5+.2),(m(HG,FR,.60),0.),(m(EL,HL,.02),0.),(m(ER,HR,.04),.4),(h+np.array([74.,70.]),.12),(m(h,b,.62),-.08)]
    return [(float(p[0]),float(p[1]),a) for p,a in P]
ORD=(0,25,1,2,3, 23,4,5, 21,20,18,28,27,6,7,9,19,8,10,11,22, 24,12,13, 14,15,26,16,17);DICK={0:1.3,1:1.35,4:1.4,5:1.35,6:1.25,7:1.25,8:1.12,9:1.2,12:1.4,13:1.3,15:1.3,16:1.35,3:1.25,14:1.25}
def riese(c,x,y,s,t,q=None,face=1,roll=0.,ra=0.,bau=1.,weg=0.,kopf=1,lw=3.4,vorkopf=None,wz=0.,fehlt=(),**hk):
    """roll: 0 it's walking, 1 it's a wheel. bau: how much of it is there already. weg: how much isn't any more"""
    q={**Z0,**(q or {})};P=plaetze(q);n=len(SL);K=[]
    for i,(nm,sc) in enumerate(SL):
        a=P[i]
        if roll>0: g=ra+i*2*pi/n;rr=300 if i%2 else 226;b=(rr*cos(g),-360+rr*sin(g),g+pi/2);u=min(1.,max(0.,roll*1.5-.5*(i%7)/7.));u=u*u*(3-2*u);a=(lerp(a[0],b[0],u),lerp(a[1],b[1],u),lerp(a[2],b[2],u))
        if bau<1: R=random.Random(i*5+2);u=min(1.,max(0.,bau*1.9-.9*(i*7%n)/n));e=u*u*(3-2*u);x0,y0=R.uniform(-1300,1300),R.uniform(-60,-20);a=(lerp(x0,a[0],e)+0,lerp(y0,a[1],e)-420*sin(pi*e)*(1-e*.4),lerp(R.uniform(-1,1),a[2],e)+(1-e)*e*14)
        if weg>0: R=random.Random(i*9+1);vx,vy=R.uniform(-34,34),R.uniform(-46,-10);T=max(0.,weg-R.uniform(0,5));yy=a[1]+vy*T+1.6*T*T;a=(a[0]+vx*T,yy,a[2]+R.uniform(-.25,.25)*T)
        K.append(a)
    c.save();c.translate(x,y);c.scale(s*face,s)
    def ko(): k=q['ko'];kx,ky=(lerp(k[0],0,roll),lerp(k[1],-360,roll));huf(c,kx,ky,lerp(1.,.92,roll),math.degrees(q['ka'])+(ra*0),t,lw=lw/s**.3,**hk);vorkopf and vorkopf(c)
    kopf and roll<.5 and bau>=1 and 0 and ko()
    for i in ORD: nm,sc=SL[i];a=K[i];i not in fehlt and teil(c,nm,a[0]+wz*sin(t*2.3+i),a[1]+wz*cos(t*2.7+i*2),a[2],sc*lerp(DICK.get(i,1.12),1.,roll),lw=lw/s**.3)
    kopf and ko();c.restore();return K
def moewe(c,x,y,s=1.,t=0,a=0.,fl=0.,lo=(.3,.3),px=.3,py=0.,sch=0.,fisch=0,face=1,ko=0.,ae='',lw=3.4,br=0.,verb=0.):
    """she'd like a bit of applause. verb: how low she's bowing"""
    c.save();c.translate(x,y);c.scale(s*face,s);c.rotate(a);G=P5(c,lw/s**.8);[G.group([(tube([(u,-30),(u+2,0)],[4,3.4]),'#D9A24A')],lw=2.4) or G.line([(u-6,1),(u+14,1)],4.,'#D9A24A',(1,.6),sm=False) for u in(-8,10)] if fl<.5 else None
    c.save();c.translate(0,-30);c.rotate(verb*52);c.translate(0,30);f=.5+.5*sin(t*.9) if fl>.5 else 0;G.group([(blob([(-92,-56,0),(-50,-84),(0,-104),(36,-96),(48,-66),(26,-34),(-20,-28),(-60,-40)]),'#F6F1E2')],[(blob([(-120,-52,0),(-40,-58),(30,-56),(70,-50,0),(60,0,0),(-120,0,0)]),'#CFC9B8')]);H=(38+6*ko,-128-16*ko);G.group([(tube([(20,-84),(30,-108),H],[26,20,20]),'#F6F1E2')],[(tube([(8,-84),(18,-104),add(H,(-10,8))],[14,10,9]),'#CFC9B8')],lw=lw);G.group([(ell(H[0],H[1],27,25),'#F6F1E2')]);J=sch*16;G.group([(blob([(H[0]+20,H[1]+2,0),(H[0]+50,H[1]+8+J,0),(H[0]+20,H[1]+14,0)]),'#C98B34')]);G.group([(blob([(H[0]+20,H[1]-8,0),(H[0]+50,H[1]-6),(H[0]+68,H[1]+6,0),(H[0]+20,H[1]+6,0)]),'#E6B04E')])
    q=dict(L0,lo=lo,lu=(0.,0.),px=px,py=py,ae=ae,ri=0.,na=0.,pu=1.,an=0.,t_=t);auge5(G,H[0]+12,H[1]-10,9,10,q,1,'#CFC9B8',lw/s**.8);auge5(G,H[0]-6,H[1]-10,10,11,q,0,'#CFC9B8',lw/s**.8)
    if fl>.5: k=lerp(-1.,.7,f);G.group([(blob([(18,-86,0),(-10,-100-90*k),(-60,-104-150*k,0),(-64,-80-90*k),(-44,-62,0)]),'#A9A79E')],[(blob([(-10,-100-90*k),(-60,-104-150*k,0),(-64,-80-90*k),(-40,-84-60*k)]),'#55525A')])
    else: G.group([(blob([(24,-84,0),(-10,-94),(-60,-72),(-118,-50,0),(-60,-48),(0,-52)]),'#A9A79E')],[(blob([(-60,-72),(-118,-50,0),(-60,-48),(-56,-60)]),'#55525A')]) if br<.3 else G.group([(blob([(18,-86,0),(40,-60+20*br),(90*br,-40,0),(40,-40),(-20,-50,0)]),'#A9A79E')])
    c.restore();c.restore()
def fisch7(c,x,y,s=1.,a=0.,lw=3.4): c.save();c.translate(x,y);c.scale(s,s);c.rotate(math.degrees(a));G=P5(c,lw/s**.8);G.group([(blob([(46,0,0),(16,-18),(-20,-12),(-36,0,0),(-20,12),(16,17)]),'#B9C2AE'),(poly([(-30,0),(-58,-18),(-52,0),(-58,18)]),'#B9C2AE')],[(blob([(60,4,0),(0,6),(-60,2,0),(-60,30,0),(60,30,0)]),'#8C9783')]);G.fill(ell(28,-4,3.4,3.4),TI);c.restore()
if __name__=='__main__':
    R=[]
    def b(go): R.append(cv2.resize(np.ascontiguousarray(board(lambda c:(c.clear(col('#C9B79A')),go(c),papier(c,.42)))),(960,540),interpolation=3))
    def z(c,f,x,y,s,q): c.save();c.translate(x,y);c.scale(s,s);kind(c,{**q,'lw':3.6/s**.8},12);c.restore()
    def go(c):
        for i,(w,k) in enumerate(((0,dict(le=4)),(1,dict(le=4)),(0,dict(le=24,kr=10,al=(200,240),ar=(10,-10),ll=(140,150),lr=(40,100),M=.6,an=.7,zor=1.,gr=1.5)),(1,dict(le=30,kr=10,al=(190,220),ar=(0,-20),ll=(150,170),lr=(30,90),za=1.,an=.8,gr=1.6)),(0,dict(le=-14,kr=-20,al=(230,300),ar=(-40,-70),ll=(110,120),lr=(70,40),cu=1.,ae='froh',pl='offen',pr='offen')),(1,dict(le=-10,al=(200,260),ar=(-20,-80),cu=1.,M=.5,pl='offen',pr='offen',lo=(-.1,-.1))))): z(c,kind,190+i*310,960,1.35,{**po(w,**k),'wer':w})
    b(go)
    def go(c): riese(c,700,1040,.98,5,lo=(.3,.3),M=.5,an=.6);riese(c,1560,1040,.7,5,roll=1.,ra=.4,lo=(.2,.2),za=1.,an=.6);z(c,kind,1180,1040,.5,{**po(0),'wer':0})
    b(go)
    def go(c): [teil(c,n,150+(i%6)*300,180+(i//6)*300,0,1.) for i,n in enumerate(('fass','reifen','kiste','wasch','rohr','motor','eimer','kuehl','auto','wanne','anker','topf','rad'))];moewe(c,700,950,1.6);moewe(c,1000,950,1.6,3,fl=1.);moewe(c,1300,950,1.6,3,verb=1.,br=1.);fisch7(c,1500,900,1.5)
    b(go)
    def go(c):
        fs=[dict(),dict(cu=1.,ae='froh'),dict(cu=-1.,an=.7,lo=(.3,.3)),dict(M=.8,lo=(-.1,-.1),br_=8.,ae='leer'),dict(za=1.,an=.8,ae='press'),dict(cu=-.8,an=-.7,lo=(.35,.35),na=1.)]
        for i,f in enumerate(fs):
            for w in(0,1): z(c,kind,200+i*310,(1300 if w==0 else 1420),2.2 if w==0 else 2.0,{**po(w,**f),'wer':w}) if (w==0 and i%2==0) or (w==1 and i%2==1) else None
    b(go)
    cv2.imwrite('/tmp/wer7.jpg',np.vstack([np.hstack(R[i:i+2]) for i in range(0,4,2)]),[1,92])
