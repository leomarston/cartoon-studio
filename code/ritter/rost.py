"""rost.py: "Knight shift 2". What's orange, what it touches, a bottle, a family. python3 rost.py -> /tmp/rost.jpg
rr(...) is the knight, with rust on whatever it has got to. ding(...) is what comes in out of the rain. klein(...) is what's in it"""
from saal import *
import eisen
RO,ROD,ROL,RON='#D4652C','#8E3A24','#F7A24E','#3A1518'
OEL,OELD='#FFD24A','#E08A2A'
_FK=None
def rostfilter():
    """whatever goes through this has been outside too long"""
    global _FK
    if _FK is None:
        # by brightness: from nearly black to orange
        w=(.30,.59,.11);a=((58,232),(21,128),(24,58));m=[]
        for lo,hi in a: m+=[k*(hi-lo)/255.*1.12 for k in w]+[0.,lo/255.*.55]
        m+=[0.,0.,0.,1.,0.];_FK=skia.ColorFilters.Matrix(m)
    return _FK
def _weg(P,u,r0,r1):
    """dabs along a limb, from its end inwards"""
    if u<=0: return None
    L=[hypot(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]) for i in range(len(P)-1)];S=sum(L)*u;p=skia.Path();s=0.;k=0
    while s<=S:
        d=s;i=0
        while i<len(L)-1 and d>L[i]: d-=L[i];i+=1
        q=lin2(P[i],P[i+1],min(1.,d/max(1e-6,L[i])));r=lerp(r0,r1,s/max(1.,sum(L)))*(1+.16*sin(k*2.7))
        if s+13>S: r*=max(.35,(S-s)/13.*.6+.4)
        p.addOval(skia.Rect.MakeLTRB(q[0]-r+5*sin(k*5.1),q[1]-r,q[0]+r+5*sin(k*5.1),q[1]+r));s+=13.;k+=1
    return p
def rostflecken(q,extra=()):
    S=q['sp'];C,N,H,B=S[2],S[3],S[0],S[1];p=skia.Path();O=[]
    for k,s in(('ar',46),('al',-42)):
        u=q.get('ro_'+k,0.);x=_weg([q[k][1],q[k][0],add(C,(s,-10))],u,33.,52.);x and O.append(x)
    for k,s in(('lr',18),('ll',-18)): x=_weg([add(q[k][2],(22,2)),q[k][1],q[k][0],add(H,(s,0))],q.get('ro_'+k,0.),52.,38.);x and O.append(x)
    x=_weg([add(H,(0,60)),H,B,C,N],q.get('ro_t',0.),78.,84.);x and O.append(x)
    u=q.get('ro_k',0.)
    if u>0: hd=q['hd'];x=_weg([add(hd,(0,56)),add(hd,(0,-20)),add(hd,(-60,-90)),add(hd,(-150,-60))],u,78.,56.);x and O.append(x)
    for (x_,y_,r) in extra: O.append(ell(x_,y_,r,r))
    for x in O: p.addPath(x)
    if not O: return None
    # his eyes stay as they are
    s=q['hs']
    if q.get('ro_k',0.)>0 or q.get('ro_t',0.)>.9: p=skia.Op(p,ell(q['hd'][0]+q['ya']*21*s,q['hd'][1]+6*s,37*s,30*s),skia.PathOp.kDifference_PathOp)
    for z in q.get('frei',()): p=skia.Op(p,zacken(z[0],z[1],z[2],z[3] if len(z)>3 else z[2],14,z[0]*.1,int(abs(z[0]))+3,.12),skia.PathOp.kDifference_PathOp)
    return p
def rr(c,q,t=0,rand=MO,r=(5.,4.),lw=4.6,vor=None,hinter=None):
    q={**R0,**q};F=rostflecken(q,q.get('tupf',()));o=ritter(c,q,t,rand,r,lw,vor,hinter)
    if F is not None:
        c.save()
        if q['rot']: c.rotate(math.degrees(q['rot']))
        c.scale(1/max(.3,q['sq'])**.5,q['sq']);c.clipPath(F,True);k=skia.Paint();k.setColorFilter(rostfilter());c.saveLayer(None,k)
        if q['rot']: c.scale(max(.3,q['sq'])**.5,1/q['sq']);c.rotate(-math.degrees(q['rot']));c.scale(1.,1.)
        else: c.scale(max(.3,q['sq'])**.5,1/q['sq'])
        ritter(c,q,t,rand,r,lw,vor,hinter);c.restore()
        # and it's got pimples
        R=random.Random(5);b=F.computeTightBounds() if hasattr(F,'computeTightBounds') else F.getBounds();n=int(b.width()*b.height()/2600);k=skia.Paint();G=Pic(c)
        for i in range(min(90,n)):
            x,y=R.uniform(b.left(),b.right()),R.uniform(b.top(),b.bottom())
            if F.contains(x,y) and _nah(q,x,y): G.fill(ell(x,y,R.uniform(2.,5.5),R.uniform(2.,5.)),(ROD,ROL)[i%2],.75)
        c.restore()
    return o
def _nah(q,x,y):
    """on him, not beside him"""
    S=q['sp'];C=S[2]
    for P,r in(([S[0],S[1],C],40),([q['ar'][1],q['ar'][0],add(C,(46,-10))],14),([q['al'][1],q['al'][0],add(C,(-42,-10))],14),([q['lr'][2],q['lr'][1],q['lr'][0]],13),([q['ll'][2],q['ll'][1],q['ll'][0]],13)):
        for a,b in zip(P,P[1:]):
            dx,dy=b[0]-a[0],b[1]-a[1];l=dx*dx+dy*dy+1e-6;u=max(0,min(1,((x-a[0])*dx+(y-a[1])*dy)/l))
            if hypot(x-a[0]-dx*u,y-a[1]-dy*u)<r: return True
    return abs(x-q['hd'][0])<46 and -56<y-q['hd'][1]<-30
RB=dict(ro_ar=0.,ro_al=0.,ro_lr=0.,ro_ll=0.,ro_t=0.,ro_k=0.,ae='',nass=0.)
def Rr(K,**k): return Fig(K,fn=rr,base={**R0,**RB},**k)
# ------------------------------------------------------------------ the small one
GEL,GELD='#FFC93A','#D98A24';ROS,ROSD='#F0709A','#B23A6E'
class farben:
    """the same suit, other colours"""
    def __init__(s,**k): s.k=k
    def __enter__(s): s.a={n:getattr(eisen,n) for n in s.k};[setattr(eisen,n,v) for n,v in s.k.items()]
    def __exit__(s,*a): [setattr(eisen,n,v) for n,v in s.a.items()]
KL=dict(sp=((0.,-112.),(1.,-134.),(3.,-168.),(4.,-196.)),sr=(30.,34.,56.,18.),hd=(8.,-262.),hs=1.62,al=((-70.,-138.),(-66.,-92.)),ar=((76.,-138.),(74.,-92.)),pl='offen',pr='offen',wl=1.7,wr=1.4,gl=1.05,gr=1.05,ll=((-24.,-66.),(-30.,-40.),(-30.,-14.)),lr=((30.,-66.),(32.,-40.),(34.,-14.)),sl=1.1,sr_=1.1,pu=1.,lid=(0.,0.),an=-.25,mu=.6,sw=((-30.,-96.),(-66.,-112.),(-90.,-84.),(-88.,-50.)),br_=3.)
def klein(c,q,t=0,rand=MO,r=(5.,4.),lw=5.6,vor=None,hinter=None):
    with farben(FEU=GEL,FEUD=GELD,BL=ROS,BLD=ROSD): return rr(c,{**KL,**q},t,rand,r,lw,vor,hinter)
def Kl_(K,**k): return Fig(K,fn=klein,base={**R0,**RB,**KL},**k)
def putzhand(G,w,a,kind,s=1.,b=1,lw=4.6):
    """rubber. it can't rust"""
    with farben(ST='#FFD93B',STD='#D9962A',GO='#FFF3C4'): handschuh(G,w,a,kind,s,b,True,lw)
# ------------------------------------------------------------------ what came in
D0=dict(sp=((0.,-104.),(14.,-164.),(44.,-226.),(78.,-262.)),sr=(60.,70.,80.,40.),hd=(116.,-262.),ti=0.,ya=.7,hs=1.,al=((-96.,-150.),(-104.,-28.)),ar=((174.,-138.),(192.,-28.)),wl=1.6,wr=1.5,gl=1.,gr=1.,pl='',pr='',ll=((-46.,-60.),(-40.,-14.)),lr=((40.,-60.),(44.,-14.)),fl=0.,fr=0.,sl=1.,sr_=1.,sw=((0.,0.),)*4,lid=(.15,.15),px=.2,py=.1,pu=1.,an=.6,J=.15,sq=1.,vl=0,vr=1,flip=1,st=0.,blank=0.,eck=0.)
def zacken(cx,cy,rx,ry,n,a0=0.,seed=1,k=.26,ti=0.):
    R=random.Random(seed);P=[]
    for i in range(n): a=a0+i*2*pi/n;f=1+(k if i%2==0 else -.04)*R.uniform(.6,1.3);P.append((*add((cx,cy),rot((rx*f*cos(a),ry*f*sin(a)),ti)),0))
    return blob(P)
def dschulter(q): B,C=q['sp'][1],q['sp'][2];ac=atan2(C[1]-B[1],C[0]-B[0])+pi/2;o=add(tuple(C),rot((62,-6),ac));return lin2(o,tuple(q['ar'][0]),.16)
def ding(c,q,t=0,rand=None,r=(5.,4.),lw=5.2,vor=None,hinter=None):
    """a heap that's hungry. it eats iron. st: how much of it is sticking in its back already. blank: how much of it one has polished"""
    q={**D0,**q};G=Pic(c,lw);c.save();c.scale(1/max(.3,q['sq'])**.5,q['sq']);H,B,C,N=q['sp'];R=q['sr'];ac=atan2(C[1]-B[1],C[0]-B[0])+pi/2;ah=atan2(B[1]-H[1],B[0]-H[0])+pi/2;out=dict(q);z=.5*sin(t*.35)
    def bein(k,near): K,Z=q[k][:2];h=add(H,(26 if near else -26,20));cl,cd=(RO,ROD) if near else (ROD,'#5E2620');f=q['f'+k[1]];G.group([(tube([h,K,lin2(K,Z,.8)],[34,30,24]),cl)],[(tube([add(h,(-14,6)),add(K,(-12,6)),add(Z,(-10,0))],[22,20,16]),cd)]);G.group([(move(blob([(-34,-26,0),(-40,14,0),(10,14,0),(18,4,0),(28,14,0),(60,14,0),(48,-10),(20,-32,0)]),Z[0],Z[1],f),cl)],[(move(R4(-60,-2,140,30),Z[0],Z[1],f),cd)])
    def arm(k,near):
        E,W=q[k][:2];s=q['gl' if k=='al' else 'gr'];w=q['wl' if k=='al' else 'wr'];o=add(C,rot((62 if near else -52,-6),ac));cl,cd=(RO,ROD) if near else (mixc(RO,ROD,.65),'#5E2620');m=lin2(E,W,.8)
        G.group([(tube([o,E,m],[38,33,36*s**.5]),cl)],[(tube([add(o,(-14,14)),add(E,(-12,13)),add(m,(-12,12))],[25,22,23]),cd)]);n=(-sin(w),cos(w))
        # a fist made of whatever was lying about
        for i in(-1,0,1): b=w+i*.42;p=polar(W,b,26*s);e=polar(W,b+.05*i,(88-10*abs(i))*s);u=(-sin(b)*15*s,cos(b)*15*s);G.group([(poly([add(p,u),e,add(p,(-u[0],-u[1]))]),mixc(ROL,cl,.25))],[(poly([add(p,(u[0]*1.3,u[1]*1.3)),e,lin2(p,e,.0)]),cd)],lw=lw*.85)
        G.group([(zacken(W[0],W[1],44*s,40*s,12,w,3 if near else 8,.2),cl)],[(ell(W[0]-14*s,W[1]+14*s,38*s,32*s),cd)]);[G.fill(ell(*add(W,rot((u*s,v*s),w)),5*s,5*s),ROL) for u,v in((6,-18),(20,4))];out['w'+k[1]]=W;out['s'+k[1]]=o
        # a ring round the elbow. it used to be a joint
        aa=atan2(m[1]-E[1],m[0]-E[0]);G.group([(tube([polar(E,aa+pi/2,38),polar(E,aa-pi/2,38)],[11,11],False),mixc(ROL,cl,.4))],[(tube([polar(E,aa+pi/2,50),polar(E,aa+pi/2,4)],[13,13],False),cd)],lw=lw*.8)
    hinter and hinter(G,q,out);not q['vl'] and arm('al',False);bein('ll',False)
    # what's sticking in it
    n=int(round(q['st']));hb=lin2(B,C,.55);hb=add(hb,(-26,-18))
    if n>0: k_=skia.Paint();k_.setColorFilter(rostfilter());c.saveLayer(None,k_);schwert_(c,add(hb,(-150,-150)),.8,1.,None,250.)
    if n>1: G.group([(tube([add(hb,(-10,-80)),add(hb,(-30,-210))],[9,7],False),STD)]);G.group([(blob([(*add(hb,(-60,-196)),0),add(hb,(-34,-236)),(*add(hb,(0,-206)),0),add(hb,(-30,-190))]),ST)])
    if n>2: G.group([(ell(hb[0]-104,hb[1]+4,46,50),ST)],[(ell(hb[0]-116,hb[1]+18,42,46),STD)]);G.group([(ell(hb[0]-104,hb[1]+4,14,15),GO)],lw=3.8)
    if n>0: c.restore()
    # a back like a scrap heap
    G.group([(zacken(hb[0],hb[1]+6,128,116+3*z,20,.2,11,.24,ac*.5),RO)],[(zacken(hb[0]-34,hb[1]+44,128,110,20,.2,11,.24,ac*.5),ROD)])
    for i,(u,v,a,s) in enumerate(((-64,-42,-.5,1.),(6,-72,.15,1.05),(-40,24,-.2,1.1),(44,-8,.4,.9))): p=add(hb,rot((u,v),ac*.5));cl=(mixc(ROL,RO,.35),RO,ROL,mixc(ROD,RO,.4))[i];G.group([(poly([add(p,rot((x*s,y*s),a+ac*.5)) for x,y in((-44,-30),(10,-38),(46,-16),(38,28),(-20,34),(-50,8))]),cl)],[(poly([add(p,rot((x*s,y*s),a+ac*.5)) for x,y in((-60,10),(50,6),(44,60),(-60,60))]),mixc(cl,ROD,.7))],lw=lw*.8);[G.fill(ell(*add(p,rot((x*s,y*s),a+ac*.5)),4.6,4.6),RON) for x,y in((-34,-18),(30,-14),(26,18),(-28,18))]
    G.group([(tube([add(H,(0,14)),lin2(H,B,.6)],[52,58]),RO)],[(tube([add(H,(-26,26)),add(lin2(H,B,.6),(-26,10))],[42,44]),ROD)]);bein('lr',True)
    kopf_d(G,q,t,lw);arm('ar',True);q['vl'] and arm('al',True)
    # where something's been rubbed off
    if q['blank']>0: p=dschulter(q);k=q['blank'];G.group([(zacken(p[0],p[1],50*k,46*k,12,.1,6,.16),ST)],[(ell(p[0]-14*k,p[1]+14*k,44*k,38*k),STD),(tube([(p[0]-30*k,p[1]-4*k),(p[0]+4*k,p[1]+16*k),(p[0]+34*k,p[1]-2*k)],[4*k]*3),GO),(tube([(p[0]+10*k,p[1]-32*k),(p[0]+30*k,p[1]-12*k)],[5*k,3*k]),STL)],lw=lw*.8)
    # and it's always losing some
    for i in range(7): R_=random.Random(i);u=((t*.9+i*5.3)%22)/22.;x=lerp(H[0]-110,C[0]+120,R_.random());G.fill(ell(x,-150+150*u*u+R_.uniform(-40,40)*(1-u),R_.uniform(2.5,5.5),R_.uniform(2.5,5)),(RO,ROL,ROD)[i%3],1-u*.5)
    vor and vor(G,q,out);c.restore();return out
def kopf_d(G,q,t,lw=5.2):
    c=G.c;c.save();c.translate(*map(float,q['hd'][:2]));c.rotate(math.degrees(q['ti']));c.scale(q['hs'],q['hs']);X=q['ya']*20;J=q['J']
    # a stump on the top. it's bent, and it's always been
    w=5*sin(t*.3);G.group([(tube([(-14,-60),(-34,-96),(-66+w,-104),(-84+w,-78)],[9,14,15,8]),'#B24A24')],[(tube([(-16,-54),(-38,-86),(-66+w,-92),(-88+w,-70)],[6,9,9,6]),ROD)],lw=lw*.85)
    # below: a jaw with saw teeth
    y0=24;h=74*J;G.group([(blob([(-58,y0-20,0),(-62,y0+30+h*.6),(-30,y0+48+h),(30,y0+48+h),(70,y0+26+h*.7),(76,y0-10,0)]),ROD)],[(blob([(-80,y0+30+h*.5,0),(80,y0+34+h*.6,0),(80,y0+90+h,0),(-80,y0+90+h,0)]),'#5E2620')])
    if J>.08: G.group([(blob([(-44,y0-6,0),(-48,y0+14+h*.55),(-22,y0+24+h*.9),(34,y0+24+h*.9),(60,y0+10+h*.6),(64,y0-6,0)]),RON)],[(ell(8,y0+34+h*.9,32,18),'#C8402E')],lw=3.6);[G.group([(poly([(-40+i*17,y0-10),(-24+i*17,y0-10),(-32+i*17,y0+14)]),ROL)],lw=3.) for i in range(6)];J>.35 and [G.group([(poly([(-30+i*18,y0+22+h*.86),(-14+i*18,y0+24+h*.88),(-22+i*18,y0+2+h*.8)]),ROL)],lw=3.) for i in range(4)]
    G.group([(zacken(4,-22,70,56,16,.1,21,.16),RO)],[(zacken(-20,4,72,56,16,.1,21,.16),ROD)]);G.group([(poly([(-60,-6),(76,-14),(80,10),(-58,16)]),mixc(ROL,RO,.4))],[(poly([(-70,8),(90,0),(90,30),(-70,30)]),ROD)],lw=lw*.8)
    for sg in(-1,1):
        x,y=X+sg*27,-30;k=1-.16*max(0,sg*q['ya']);l=q['lid'][0 if sg<0 else 1];E=ell(x,y,21*k,23);G.group([(E,RON)],lw=lw*.8)
        def au():
            u=x+q['px']*7;v=y+q['py']*7;p=q['pu'];G.fill(ell(u,v,15*p,16*p),'#FF7A2A',.35);G.fill(ell(u,v,10*p,11*p),'#FFC24A');G.fill(ell(u,v,4*p,5*p),RON);G.fill(ell(u-3.5*p,v-4*p,2.6*p,2.6*p),'#FFFFFF');yy=y-25+l*50;l>-.3 and G.fill(poly([(x-40,y-70),(x+40,y-70),(x+40,yy-sg*q['an']*15),(x-40,yy+sg*q['an']*15)]),mixc(RO,ROD,.4));l>-.3 and G.line([(x-40,yy+sg*q['an']*15),(x+40,yy-sg*q['an']*15)],4.6,TK,(1,1),sm=False)
        G.clip(E,au)
    c.restore()
def Di(K,**k): return Fig(K,fn=ding,base=D0,schlepp=0.,**k)
# ------------------------------------------------------------------ things
def flasche(c,x,y,s=1.,a=0.,v=.6,t=0,zu=1):
    """(x,y): the middle. v: how much is left. it's the only thing here that helps, and one can see how much there is"""
    G=Pic(c,4.6/s**.4);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);F=blob([(-34,50,0),(-36,-14),(-18,-36),(-13,-56,0),(13,-56,0),(18,-36),(36,-14),(34,50,0)]);G.group([(F,'#D8F2EE')])
    def in_():
        w=3*sin(t*.5);k=(cos(-a),sin(-a));y0=lerp(50,-34,v);m=(0,(y0+50)/2.);P=[(-90,-160*0),(90,0)];up=(sin(-a),-cos(-a));t_=(cos(-a),sin(-a));h=lerp(54,-40,v)*max(.62,abs(cos(a)));b=(up[0]*-h,up[1]*-h);G.fill(poly([add(b,(t_[0]*200,t_[1]*200+w)),add(b,(-t_[0]*200,-t_[1]*200-w)),add(b,(-t_[0]*200-up[0]*300,-t_[1]*200-up[1]*300)),add(b,(t_[0]*200-up[0]*300,t_[1]*200-up[1]*300))]),OEL);G.fill(poly([add(b,(t_[0]*200,t_[1]*200+w)),add(b,(-t_[0]*200,-t_[1]*200-w)),add(b,(-t_[0]*200-up[0]*9,-t_[1]*200-up[1]*9)),add(b,(t_[0]*200-up[0]*9,t_[1]*200-up[1]*9))]),'#FFF2B0');G.fill(R4(-40,-60,18,130),OELD,.35);G.fill(R4(18,-30,7,60),'#FFFFFF',.8)
    G.clip(F,in_);zu and G.group([(rrect(-16,-76,32,24,5),'#C98A56')],[(R4(-18,-64,40,20),'#8E5636')],lw=3.8);G.group([(blob([(*polar((0,16),i*pi/4,(17 if i%2==0 else 7)),0) for i in range(8)]),'#FFFFFF')],lw=2.6);c.restore()
def lappen(c,x,y,s=1.,t=0,a=0.): w=5*sin(t*1.1);G=Pic(c,4.4);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(blob([(-40,-24,0),(0,-18+w),(40,-26,0),(48,20+w),(34,40-w,0),(0,32+w),(-36,42,0),(-46,8)]),'#8FE0D2')],[(blob([(-60,14,0),(0,8+w),(60,16,0),(60,60,0),(-60,60,0)]),'#4FA8A8')]+[(tube([(-60,-8),(60,-10)],[3,3],False),'#FFFFFF')],lw=4.2);c.restore()
def arm_sauger(c,x,y,hand,t=0,s=1.,li=LI1,px=0.,py=0.,froh=0,lid=0.,halt=None,a=0.,ya=0.,h=0.,sq=1.):
    """it, with a hose and a rubber glove. hand: (x,y,angle,kind). halt(c,w): what it's holding"""
    c.save();c.translate(x,y);c.scale(s,s);w=((hand[0]-x)/s,(hand[1]-y)/s);o=(6.,-h-46.);d=hypot(w[0]-o[0],w[1]-o[1]);wi=hand[2];m1=(o[0]+(w[0]-o[0])*.10,o[1]-max(40,d*.42));m2=polar(w,wi+pi,max(34,d*.28));sauger(c,0,-h,t,1.,a,li,px,py,1.,froh,lid,None,ya=ya,sqx=sq);schlauch(c,[o,m1,m2,polar(w,wi+pi,14)],10.5,None);halt and halt(c,w);putzhand(Pic(c,4.6),w,wi,hand[3],1.12,-1);c.restore()
def familie(c,x,y,s=1.,weg=0.,t=0,px=0.,wisch=None):
    """three of them. the dust's been on it so long that one only sees him. weg: 0 him, 1 the small one too, 2 and who's behind"""
    G=Pic(c,5.);w,h=170*s,205*s;c.save();G.group([(R4(x-w,y-h,2*w,2*h),GO)],[(R4(x-w,y-h,30*s,2*h),GOD),(R4(x-w,y+h-22*s,2*w,22*s),GOD)],lw=5.);I=R4(x-w+26*s,y-h+26*s,2*w-52*s,2*h-52*s);G.group([(I,'#5F8FA8')],lw=3.8)
    def in_():
        c.save();c.translate(x,y);c.scale(s,s);G.fill(ell(60,-60,120,110),'#FFE7A8',.5);G.fill(blob([(-200,220,0),(-200,70),(-60,40),(60,60),(200,30),(200,220,0)]),'#6FA06A')
        pferd(Pic(c,4.2),46,-52,.62,t,1)
        c.save();c.translate(-52,196);c.scale(.80,.80);ritter(c,dict(ar=((70.,-250.),(104.,-190.)),wr=1.2,pr='offen',mu=1.,lid=(.1,.1),px=px),t*0+3,None);c.restore()
        c.save();c.translate(80,204);c.scale(.56,.56);klein(c,dict(ae='froh',mu=1.,al=((-84.,-150.),(-104.,-196.)),wl=-2.,pl='offen',ar=((90.,-170.),(120.,-220.)),wr=-1.1),3,None);c.restore();c.restore()
        # the dust. it comes off from the left to the right, and from the bottom to the top
        a1_,a2_=min(1.,weg),max(0.,weg-1.);S='#4E4676';k=skia.Paint();k.setAlphaf(.97);c.saveLayer(None,k)
        if a1_<1: G.fill(blob([(lerp(x+4*s,x+240*s,a1_),y+260*s,0),(lerp(x+22*s,x+260*s,a1_),y+40*s),(lerp(x+10*s,x+270*s,a1_),y-34*s),(x+280*s,y-34*s,0),(x+280*s,y+260*s,0)]),S)
        if a2_<1: G.fill(blob([(lerp(x+6*s,x+230*s,a2_),y-20*s,0),(lerp(x+26*s,x+240*s,a2_),y-80*s),(lerp(x-6*s,x+260*s,a2_),y-260*s,0),(x+280*s,y-260*s,0),(x+280*s,y-20*s,0)]),S)
        c.restore();G.fill(R4(x-w,y-h,2*w,2*h),'#8C82B8',.22*(1-.45*weg))
        if weg<1.9: q=(x+w-26*s,y-h+26*s);[G.line([q,add(q,(-120*s*cos(k*.5),120*s*sin(k*.5)))],2.4,'#E6E2F6',(1,.4),.8) for k in range(4)];[G.line([add(q,(-u*cos(k*.5)*s,u*sin(k*.5)*s)) for k in range(4)],2.,'#E6E2F6',(1,1),.8) for u in(40,72,104)]
    G.clip(I,in_);c.restore()
def pferd(G,x,y,s=1.,t=0,fl=1,rostig=0.,auge_=0.,mu=0.):
    """he's got one of those as well"""
    c=G.c;c.save();c.translate(x,y);c.scale(s*fl,s);cl,cd,cm=(RO,ROD,ROL) if rostig else ('#B8794E','#7E4A34','#FFF1DC');w=6*sin(t*.2)
    G.group([(blob([(-60,240,0),(-74,60),(-60,-40),(-16,-110),(40,-96),(60,0),(70,120),(120,240,0)]),cl)],[(blob([(-120,240,0),(-100,-140,0),(-44,-140,0),(-30,-20),(-40,100),(-10,240,0)]),cd)]);not rostig and G.group([(blob([(20,-110),(4,-160),(-30,-120),(-70,-60),(-90,40),(-84,140),(-60,60),(-40,-20),(-4,-70)]),cm)],lw=G.lw*.9)
    if rostig:                                                   # a mane like a saw, and plates
        G.group([(poly([(30,-150),(-10,-190),(-14,-140),(-62,-156),(-44,-104),(-100,-96),(-66,-52),(-122,-24),(-78,8),(-132,48),(-82,74),(-134,124),(-80,136),(-120,190),(-60,200),(-50,100),(-40,0),(-10,-80)]),mixc(ROL,RO,.45))],[(poly([(-140,-200),(-60,-160),(-70,-40),(-90,60),(-90,220),(-160,220)]),ROD)],lw=G.lw*.9)
        for p,a,k in(((2,70),.1,1.),((38,140),-.2,1.1),((-8,-20),.3,.9)): G.group([(poly([add(p,rot((x_*k,y_*k),a)) for x_,y_ in((-34,-26),(20,-32),(36,4),(12,30),(-30,22))]),mixc(ROL,RO,.35))],[(poly([add(p,rot((x_*k,y_*k),a)) for x_,y_ in((-50,6),(50,4),(50,60),(-50,60))]),RO)],lw=G.lw*.8);[G.fill(ell(*add(p,rot((x_*k,y_*k),a)),4,4),RON) for x_,y_ in((-24,-18),(16,-22),(22,8),(-20,14))]
    G.group([(blob([(-16,-146,0),(-22,-196,0),(8,-160,0)]),cl)]);G.group([(blob([(-24,-130),(16,-168),(66,-150),(120,-92),(158,-50),(160,-14),(130,4),(92,-10),(40,-40),(-4,-60)]),cl)],[(blob([(-60,-60,0),(20,-72),(90,-30),(180,-10,0),(150,60,0),(-60,30,0)]),cd),(blob([(110,-110,0),(200,-110,0),(200,40,0),(118,40,0),(128,-30)]),cm)]);rostig and (G.group([(poly([(70,-150),(118,-108),(108,-84),(56,-122)]),mixc(ROL,RO,.35))],lw=G.lw*.8),[G.fill(ell(u,v,4,4),RON) for u,v in((78,-134),(104,-108))],G.group([(tube([(96,-104),(84,-46),(70,-20)],[7,7,7],False),ROD)],lw=G.lw*.8),G.group([(ell(80,-36,15,15),ROL),(ell(80,-36,7,7),ROD)],lw=G.lw*.7));G.fill(ell(142,-40,6,8),TK);G.line([(110,-6),(134,-10+4*mu),(152,-12-6*mu)],4.6,TK)
    E=ell(56,-104,17,19);G.group([(E,'#FFFFFF' if not rostig else RON)],lw=G.lw*.8);G.clip(E,lambda:(G.fill(ell(60,-100,10,12),TK if not rostig else '#FFC24A'),G.fill(ell(57,-105,3.6,4),'#FFFFFF')));c.restore()
def regen(c,t,n=60,x0=-40,y0=-40,x1=1960,y1=1120,a=.5,sch=-.16):
    G=Pic(c)
    for i in range(n): R=random.Random(i);v=R.uniform(34,52);l=R.uniform(40,90);y=y0+(R.uniform(0,2000)+t*v)%(y1-y0+200)-100;x=x0+(R.uniform(0,x1-x0)+(y-y0)*sch)%(x1-x0);G.line([(x,y),(x+l*sch,y+l)],2.6,'#BFD6FF',(1,.4),a,sm=False)
def schwert_rost(c,w,a,s=1.,u=0.,l=300.):
    """u: how far it's come from the point to the hand"""
    schwert_(c,w,a,s,None,l)
    if u>0: c.save();c.translate(*w);c.rotate(math.degrees(a));x=lerp(l,-46,u)*s;c.clipPath(poly([(x+8*s,-60*s),(x-6*s,-20*s),(x+10*s,0),(x-8*s,24*s),(x+6*s,60*s),(500*s,60*s),(500*s,-60*s)]),True);c.rotate(-math.degrees(a));c.translate(-w[0],-w[1]);k=skia.Paint();k.setColorFilter(rostfilter());c.saveLayer(None,k);schwert_(c,w,a,s,None,l);c.restore();c.restore()
def ding_oben(c,x,y,t,a=0.,s=1.):
    """from above it's a cogwheel with arms"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Pic(c,5.);w=20*sin(t*.9)
    for sg in(-1,1): z=(sg*140,-90+w*sg);G.group([(tube([(sg*90,10),(sg*150,-20),z],[34,30,30]),RO)],[(tube([(sg*90-10,20),(sg*150-10,-8),(z[0]-8,z[1]+12)],[20,18,18]),ROD)]);[G.group([(poly([add(z,(i*18-9,-20)),add(z,(i*24,-72)),add(z,(i*18+9,-20))]),ROL)],lw=4.) for i in(-1,0,1)];G.group([(zacken(z[0],z[1],36,34,12,.2,4,.2),RO)])
    G.group([(zacken(0,20,120,104,20,.2+0*t,11,.24),RO)],[(zacken(-26,56,120,100,20,.2,11,.24),ROD)]);[G.group([(poly([add(p,rot(q,b)) for q in((-40,-26),(10,-34),(42,-12),(34,28),(-22,32))]),cl)],lw=4.) for p,b,cl in(((-44,10),.3,ROL),((34,46),1.2,mixc(ROL,RO,.4)),((30,-20),-.4,RO))];G.group([(zacken(0,-66,54,46,14,.1,21,.16),RO)],[(zacken(-16,-46,54,44,14,.1,21,.16),ROD)]);G.group([(tube([(0,-60),(-26,-50),(-40+w*.3,-24)],[10,14,8]),'#B24A24')],lw=4.);c.restore()
def sauger_oben(c,x,y,t,a=0.,s=1.,arm=0.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Pic(c,5.);arm and schlauch(c,[(0,0),(20*sin(t*.8),-90),(0,-150*arm)],11.,None);arm and putzhand(Pic(c,4.6),(0,-160*arm),-pi/2,'offen',1.1);G.group([(ell(0,0,92,92),WE)],[(ell(-16,20,92,88),WED)]);G.group([(ell(0,0,70,70),AN)]);G.c.drawPath(ell(0,0,44,44),skia.Paint(AntiAlias=True,Color=col(LI1),Style=skia.Paint.kStroke_Style,StrokeWidth=7.));c.restore()
if __name__=='__main__':
    R=[]
    def bg(c,cl='#6A5A9A'): c.clear(col(cl));Pic(c).fill(R4(0,900,1920,300),'#4A3C74')
    def z(f):
        def go(c): bg(c);f(c)
        R.append(cv2.resize(np.ascontiguousarray(board(go)),(640,360),interpolation=3))
    def at(c,x,s,f): c.save();c.translate(x,930);c.scale(s,s);f();c.restore()
    z(lambda c:(at(c,420,1.7,lambda:rr(c,dict(ro_ar=.55,ae='zu',mu=-.8),10)),at(c,980,1.7,lambda:rr(c,dict(ro_ar=1.,ro_al=.7,ro_lr=1.,ro_ll=.5,ro_t=.6),10)),at(c,1540,1.7,lambda:rr(c,dict(ro_ar=1.,ro_al=1.,ro_lr=1.,ro_ll=1.,ro_t=1.,ro_k=1.,pu=1.,lid=(-.1,-.1),nass=1.),10))))
    z(lambda c:(at(c,460,2.1,lambda:ding(c,{},10)),at(c,1300,2.1,lambda:ding(c,dict(J=1.,st=3.,blank=1.,al=((-60.,-300.),(-120.,-400.)),wl=-2.,ar=((180.,-280.),(260.,-370.)),wr=-1.,an=.9),10))))
    z(lambda c:(at(c,380,2.2,lambda:klein(c,{},10)),at(c,860,2.2,lambda:klein(c,dict(ae='froh',mu=1.),10)),at(c,1300,2.2,lambda:klein(c,dict(ro_ar=1.,ro_al=.4,ro_t=.4,nass=1.,mu=-1.,an=-.7),10)),flasche(c,1620,500,2.2,0.,.6,3),flasche(c,1800,800,1.8,1.4,.4,3)))
    z(lambda c:(familie(c,360,520,1.7,0.,3),familie(c,980,520,1.7,1.,3),familie(c,1600,520,1.7,2.,3)))
    z(lambda c:(arm_sauger(c,500,940,(860,520,-.4,'griff'),5,1.8,halt=lambda c,w:flasche(c,w[0]+30,w[1]-10,1.,.5,.5,3)),lappen(c,1200,600,2.,3),pferd(Pic(c,5.),1500,700,1.8,3,1,1.)))
    z(lambda c:[at(c,260+i*340,1.5,lambda:rr(c,q,10)) for i,q in enumerate((dict(ae='froh',mu=1.),dict(ae='drehen',mu=-.5),dict(ae='stern',mu=1.),dict(nass=1.,mu=-1.,an=-.7,pu=.9),dict(ae='zu',mu=-1.)))])
    cv2.imwrite('/tmp/rost.jpg',np.vstack([np.hstack(R[i:i+3]) for i in range(0,len(R),3)]),[1,92])
