"""fluff.py: Fluff, redesigned and constructed. Few large clean shapes: a bean that can bend, two long ears, a cap, big feet. draw(c,view,pose)"""
from fig import *
FU,FUD,FUL='#A592D8','#7763B4','#C2B4EA';IN='#6E4F9C';LI,LID='#EFE6F6','#C3B1DC';NO='#43305E';CAP,CAPD,CAPL='#2F8FCB','#1E629A','#6CC0EC';MO_,TO='#5B1F3C','#E8707E'
D0=dict(pos=(0,0,0),yaw=0.,hip=(0,92,0),lf=0.,ls=0.,bf=0.,bs=0.,tw=0.,st=1.,hy=0.,hp=0.,hr=0.,hw=(0.,0.,0.),hwt=0.,
 look=(0,0),pup=1.,lu=(0.,0.),la=(0,0),ll=(0.,0.),br=((0.,0.),(0.,0.)),eye=1.,
 mouth=('line',.25,1.),puff=0.,muz=(0,0),
 earL=dict(sp=.24,bk=.10,bb=.35,bo=.25,l=1.),earR=dict(sp=.24,bk=.10,bb=.35,bo=.25,l=1.),
 handL=((104,74,14),'relax',(.0,-1.,.15),0.),handR=((-104,74,14),'relax',(.0,-1.,.15),0.),elL=(1,-.2,-.5),elR=(-1,-.2,-.5),
 footL=((38,0,8),.22,0.),footR=((-38,0,8),-.22,0.),tail=1.,shadow=1.,ordL=None,ordR=None)
PROF=[(0,64),(.18,68),(.42,60),(.60,54),(.80,54),(1.,48)]
def solve(p):
    """where everything is, in space"""
    q={**D0,**p};G={};B=RY(q['yaw']);root=np.asarray(q['pos'],float);G['B']=B;G['root']=root;W=lambda v:root+B@np.asarray(v,float);G['W']=W
    P=W(q['hip']);L=136*q['st'];n=12;pts=[P];fr=[]
    for i in range(n+1):
        t=i/n;f=B@RY(q['tw']*t)@rot((1,0,0),q['lf']+q['bf']*t)@rot((0,0,1),-(q['ls']+q['bs']*t));fr.append(f)
        if i<n: pts.append(pts[-1]+f@V(0,1,0)*L/n)
    G['sp']=np.array(pts);G['fr']=fr;rk=q['st']**-.45;G['r']=np.interp(np.linspace(0,1,n+1),*zip(*PROF))*rk;G['rk']=rk
    G['at']=lambda t:(np.array([np.interp(t,np.linspace(0,1,n+1),G['sp'][:,k]) for k in range(3)]),fr[int(round(t*n))])
    hc,hf=G['at'](.86);H=hf@RY(q['hy'])@rot((1,0,0),-q['hp'])@rot((0,0,1),-q['hr'])
    if q['hwt']>.001:                                            # a head that has its own mind: where it looks in the world
        a,b_,d=q['hw'];Hw=RY(a)@rot((1,0,0),-b_)@rot((0,0,1),-d);v=cv2.Rodrigues(H.T@Hw)[0];H=H@cv2.Rodrigues(v*q['hwt'])[0]
    G['H']=H;G['hc']=hc+H@V(0,2,6);G['hr']=77*rk
    G['on']=lambda az,el,o=1.:G['hc']+H@V(sin(az)*cos(el),sin(el),cos(az)*cos(el))*G['hr']*o
    return q,G
def ear(c,I,vw,q,G,sg):
    e={**D0['earL'],**q['earL' if sg>0 else 'earR']};H=G['H'];b=G['on'](sg*.62,1.02,.90) if False else G['hc']+H@(V(sg*.44,.80,-.10)*G['hr']);N=14;Lg=196*e['l'];P=b;A=[];M=[];C=[];Z=[]
    for i in range(N+1):
        t=i/N;f=H@rot((0,0,1),-sg*(e['sp']+e['bo']*t*t))@rot((1,0,0),-(e['bk']+e['bb']*t*t));up=f@V(0,1,0);nn=f@RY(sg*.35)@V(0,0,1);sd=np.cross(up,nn);w=33*max(0.,(1-abs(2*(.13+.87*t)-1)**2.3))**.62*(.80+.30*t);C.append((P,sd*w,nn,w));P=P+up*Lg/N
    Q=np.array([vw(p) for p,_,_,_ in C]);d=np.gradient(Q[:,:2],axis=0);d/=np.hypot(*d.T)[:,None]+1e-6;NN=np.c_[-d[:,1],d[:,0]];hw=[]
    for (p,s,nn,w),n2,z in zip(C,NN,Q): k=vw.k(p);v=vw.n(s)[:2]*V(1,-1)*k;hw.append(max(abs(v@n2),.42*w*k))
    hw=np.array(hw);tt=np.linspace(0,1,34);tn=np.linspace(0,1,N+1);qx,qy,hh=[np.interp(tt,tn,v) for v in(Q[:,0],Q[:,1],hw)];X=smooth(blob(np.c_[qx,qy,np.maximum(hh,5*vw.s)],2*vw.s,step=2.*max(.6,vw.s)),1.6)
    front=np.mean([vw.n(nn)[2] for _,_,nn,_ in C[2:10]]);I.flat(X,FU)
    c.save();c.clipPath(topath(X),doAntiAlias=True)
    if front>.05:
        kk=np.clip(front*1.5,.35,1.)*.60;Y=smooth(blob(np.c_[qx[:-3],qy[:-3],np.maximum(hh[:-3]*kk,2*vw.s)],2*vw.s,step=2.*max(.6,vw.s)),1.6);I.flat(Y,IN)
    I.shade(X,FUD,(-7*vw.s,-9*vw.s),.85);c.restore();I.go(X);return Q
def hand3(c,I,vw,p,kind,X,roll,sg,arm_,Fw=V(0,0,1)):
    """a hand with a direction (X) and a roll. Three fingers and a thumb"""
    X=unit(X);r=Fw if abs(X@Fw)<.85 else V(0,1,0);Y=unit(np.cross(r,X));Z=np.cross(X,Y);R=np.array([X,Y,Z]).T@rot((1,0,0),roll);T=lambda a,b,d:p+R@V(a,b,d);k=vw.k(p)
    F=dict(open=(1.15,.12,1.05,.9),relax=(.42,.75,.92,.5),flat=(.18,.05,1.,.3),fist=(.1,2.5,.8,.2),point=(.1,2.5,.8,.2),grab=(.55,1.35,1.,.75),up=(.1,2.5,.8,1.5))[kind];sp,cu,ln,th=F;items=[]
    def finger(a,b,ang,cur,L,w):
        P=[T(a,b,0)];d=0
        for i in range(4): d+=cur/4;P.append(P[-1]+R@V(cos(ang)*cos(d),sin(ang)*cos(d),-sin(d))*L/4)
        return P,w
    for i in(-1,0,1):
        c_=cu;L=34*ln*(1.08 if i==0 else .95)
        if kind=='point' and i==(-1): c_,L=.05,44
        items.append(finger(10,i*13,i*sp*.55,c_,L,(20,19,17)))
    tb=finger(-2,sg*14,sg*(1.0+.35*th),.35 if kind!='fist' else 1.4,29,(20,19,16));pz=vw(p)[2]
    def ff(P,w): z=vw(P[-1])[2];return z
    back=[f for f in items+[tb] if ff(*f)<pz-1];fr_=[f for f in items+[tb] if ff(*f)>=pz-1]
    for P,w in sorted(back,key=lambda f:ff(*f)): tube2(c,I,vw,P,w,FU,FUD,lw=I.w*.85)
    arm_()
    for P,w in sorted(fr_,key=lambda f:ff(*f)): tube2(c,I,vw,P,w,FU,FUD if kind not in('fist',) else None,lw=I.w*.85)
def ell(x,y,a,b,n=20,r=0.): return [(x+a*cos(t)*cos(r)-b*sin(t)*sin(r),y+a*cos(t)*sin(r)+b*sin(t)*cos(r)) for t in np.linspace(0,2*pi,n,endpoint=False)]
def arm(c,I,vw,q,G,sg):
    p,kind,X,roll=q['handL' if sg>0 else 'handR'];sp,f=G['at'](.36);sh=sp+f@V(sg*54*G['rk'],0,6);h=G['W'](p) if len(p)==3 else np.asarray(p[:3],float);X=G['B']@np.asarray(X,float);wr=h-unit(X)*16;d=wr-sh;L=112;D=np.linalg.norm(d);e=np.asarray(q['elL' if sg>0 else 'elR'],float);e=G['B']@e;e=e-unit(d)*(e@unit(d));e=unit(e);o=max(min(40.,math.sqrt(max(0,(L/2)**2-(D/2)**2))),min(26.,.12*D) if D>L*.8 else 0.);tk=min(1.06,max(.78,(L*1.05/max(D,1.))**.40));el=(sh+wr)/2+e*o*1.05
    Qh=vw(h);kh=vw.k(h);hand3(c,I,vw,h,kind,X,roll,sg,lambda:tube2(c,I,vw,[sh,sh*.45+el*.55+e*o*.10,el,el*.45+wr*.55+e*o*.05,wr],tuple(a_*tk for a_ in (30,24,19.5,22,18.5)),FU,FUD,extra=[(Qh[0],Qh[1],(25 if kind in('fist','point','up') else 23)*kh)],kk=7.),G['B']@V(0,0,1))
def leg(c,I,vw,q,G,sg):
    p,yw,pt=q['footL' if sg>0 else 'footR'];sp,f=G['at'](0.);hp=sp+f@V(sg*27,-30,0);R=G['B']@RY(yw)@rot((1,0,0),pt);a=G['W'](p);An=a+R@V(0,30,-14)
    kn=(hp+An)/2+G['B']@V(0,0,14 if np.linalg.norm(hp-An)<70 else 4);tube2(c,I,vw,[hp,kn,An],(34,32,29),FU,FUD)
    S=[(V(0,17,-20),17),(V(0,19,2),19),(V(0,21,28),22),(V(0,20,50),20),(V(13,18,44),16),(V(-13,18,44),16)];C=[]
    for v,r in S: Q=vw(a+R@v);C.append((Q[0],Q[1],r*vw.k(a)))
    X=smooth(blob(C,12*vw.s),2.);I.flat(X,LI);c.save();c.clipPath(topath(X),doAntiAlias=True);I.shade(X,LID,(-7*vw.s,-11*vw.s));c.restore();I.go(X,I.w)
    F=vw.n(R@V(0,0,1))
    if F[2]>-.55:
        for u in(-9,9): A_=[a+R@V(u*(.8+.25*k_),y_,z_) for k_,(y_,z_) in enumerate(((39,46),(30,64),(16,69)))];L2=[vw(x) for x in A_];I.line([(l[0],l[1]) for l in L2],I.w*.75,(.35,.2))
def body(c,I,vw,q,G):
    C=[(*vw(p)[:2],r*vw.k(p)) for p,r in zip(G['sp'],G['r'])];h=vw(G['hc']);C.append((h[0],h[1],G['hr']*1.0*vw.k(G['hc'])));bp,bf_=G['at'](.12);b=vw(bp+bf_@V(0,0,16));C.append((b[0],b[1],60*G['rk']*vw.k(bp)))
    X=smooth(blob(C,26*vw.s),2.6);p=topath(X)
    # a few tufts, where the outline is. They point where the hair falls
    def tuft(at,n,dr,sz,m=3):
        nonlocal p
        z=vw.n(n)[2]
        if abs(z)>.62: return
        a=vw(at).copy();v=vw.n(n);v=np.array([v[0],-v[1]])/(np.hypot(v[0],v[1])+1e-6);
        for _ in range(60):
            if not p.contains(float(a[0]),float(a[1])): break
            a[:2]+=v*1.5*vw.s
        g=vw.n(dr);g=np.array([g[0],-g[1]]);tn=np.array([-v[1],v[0]]);tn=tn if tn@g>0 else -tn;S_=sz*vw.k(at)*(1-abs(z)*.8);P_=[tuple(a[:2]-tn*S_*.95-v*S_*.5)+(0,)]
        for i in range(m): u=(i/(m-1)-.5)*1.25 if m>1 else 0;b_=a[:2]+tn*S_*u;P_+=[tuple(b_-tn*S_*.10+v*S_*(.02 if i else -.1)),tuple(b_+tn*S_*(.62)+v*S_*(.44-.10*i))+(0,)]
        P_+=[tuple(a[:2]+tn*S_*.95-v*S_*.5)+(0,)];u_=skia.Op(p,topath(cr(P_,True,5)),skia.kUnion_PathOp);p=u_ or p
    H=G['H'];f0=G['fr'][3];dn=V(0,-1,0)
    for sg in(-1,1):
        n=H@unit(V(sg*1.,-.30,-.12));tuft(G['hc']+n*G['hr']*.97,n,H@V(sg*.3,-1,-.2),34)
    n=f0@V(0,0,-1);tuft(G['sp'][4]+n*G['r'][4]*.98,n,f0@V(0,-1,-.3),26,2)
    it=skia.Path.Iter(p,False);pts=[];best=[]
    verb,P=it.next()
    while verb!=skia.Path.kDone_Verb:
        if verb==skia.Path.kMove_Verb: pts=[P[0]]
        elif verb==skia.Path.kLine_Verb: pts.append(P[1])
        elif verb==skia.Path.kClose_Verb: best=pts if len(pts)>len(best) else best
        verb,P=it.next()
    best=pts if len(pts)>len(best) else best;Y=np.array([(a.x(),a.y()) for a in best]);I.flat(Y,FU);c.save();c.clipPath(p,doAntiAlias=True);I.shade(X,FUD,(-24*vw.s,-26*vw.s));c.restore();G['bx']=p;return Y
def capd(c,I,vw,q,G):
    H=G['H']@rot((0,0,1),.10);b=G['hc']+G['H']@(V(.03,.99,-.16)*G['hr']);R=[];T=[]
    for i in range(28): a=i*2*pi/28;R.append(vw(b+H@V(cos(a)*(37+(2.2 if i%2 else -2.2)),-9-(4 if i%2 else 0),sin(a)*(37+(2.2 if i%2 else -2.2)))));T.append(vw(b+H@V(cos(a)*31,13,sin(a)*31)))
    R=np.array(R)[:,:2];T=np.array(T)[:,:2];hull=cv2.convexHull(np.vstack([R,T]).astype(np.float32))[:,0];up=vw.n(H@V(0,1,0))[2];h=skia.Op(topath(R),topath(hull),skia.kUnion_PathOp);I.flat(hull,CAP);c.save();c.clipPath(topath(hull),doAntiAlias=True);I.shade(hull,CAPD,(-9*vw.s,-5*vw.s))
    for i in range(0,28,2):
        if vw.n(H@V(cos(i*2*pi/28),0,sin(i*2*pi/28)))[2]>-.05: I.stroke(np.array([T[i]+(R[i]-T[i])*.25,R[i]]),I.w*.62,False,(.2,.0),CAPD)
    c.restore();up>.02 and I.flat(cr(T,True,2),CAPL);I.go(hull,I.w);up>.02 and I.go(cr(T,True,2),I.w*.6)
def facial(c,I,vw,q,G):
    H=G['H'];r=G['hr'];on=G['on'];fz=vw.n(H@V(0,0,1))[2]
    if fz<-.42: return
    def pl(az,el,o=1.02):                                        # a point on the face from angles
        return vw(on(az,el,o))[:2]
    # ---- eyes: two ovals on the ball, close together. The far one comes round the corner
    E=[]
    for sg,i in((1,0),(-1,1)):
        az,el=sg*.40,.26;n=H@V(sin(az)*cos(el),sin(el),cos(az)*cos(el));z=vw.n(n)[2]
        if z<-.12: continue
        E.append((z,sg,i,az,el))
    for z,sg,i,az,el in sorted(E):
        ex=q['eye'] if np.isscalar(q['eye']) else q['eye'][i];wa,he=.385,.53*ex
        F=lambda u,v:pl(az+u*wa/ max(.55,cos(el+v*he*.5)),el+v*he,1.03)
        O=np.array([F(cos(t),sin(t)) for t in np.linspace(0,2*pi,36,endpoint=False)]);op=topath(O)
        c.drawPath(op,fillp('#FFFDF6'));c.save();c.clipPath(op,doAntiAlias=True)
        lx,ly=q['look'];lx=lx-.10*sg;pu=q['pup']
        Pp=[F(np.clip(lx,-1,1)*.56+cos(t)*.36*pu,np.clip(ly,-1,1)*.52+sin(t)*.37*pu) for t in np.linspace(0,2*pi,22,endpoint=False)];I.flat(Pp,'#1D1426');I.flat([F(np.clip(lx,-1,1)*.56-.10*pu+cos(t)*.10*pu,np.clip(ly,-1,1)*.52+.13*pu+sin(t)*.10*pu) for t in np.linspace(0,2*pi,12,endpoint=False)],'#FFFFFF')
        # lids are what a feeling is made of
        lu=q['lu'][i];la=q['la'][i];ll=q['ll'][i]
        if lu>.02:
            Y=lambda u:1.08-2.16*lu+la*(-u*sg)*-.55-.16*(1-u*u)*(1 if lu<.5 else -1);T_=[F(u,1.3) for u in np.linspace(-1.2,1.2,7)]+[F(u,Y(u)) for u in np.linspace(1.2,-1.2,13)];I.flat(T_,FU);I.flat([F(u,Y(u)) for u in np.linspace(-1.2,1.2,13)]+[F(u,Y(u)+.16) for u in np.linspace(1.2,-1.2,13)],FUD,.8);I.go(np.array([F(u,Y(u)) for u in np.linspace(-1.2,1.2,17)]),I.w*.95,False)
        if ll>.02:
            Y2=lambda u:-1.08+2.*ll+.30*(1-u*u);I.flat([F(u,-1.4) for u in np.linspace(-1.2,1.2,7)]+[F(u,Y2(u)) for u in np.linspace(1.2,-1.2,13)],FU);I.go(np.array([F(u,Y2(u)) for u in np.linspace(-1.2,1.2,17)]),I.w*.8,False)
        c.restore();I.go(cr(O,True,2),I.w*.9)
        bh,ba=q['br'][i]                                         # brows: one short thick stroke each
        if bh is not None: B_=[F(-sg*.80,1.40+bh*.6-ba*.34),F(-sg*.1,1.60+bh*.6-ba*.04),F(sg*.72,1.46+bh*.6+ba*.26)];I.stroke(cr([tuple(b) for b in B_],False),I.w*2.3,False,(.30,.45),NO)
    # ---- muzzle: two balls in front of the ball
    pf=1+.32*q['puff'];mz=q['muz'];sc_=q['mouth'][0]=='scream';mz=(mz[0],mz[1]+.9) if sc_ else mz;M=[on(sg*.27+mz[0]*.1,-.33+mz[1]*.1,1.00)+H@V(sg*4*q['puff'],0,4) for sg in(-1,1)]+[on(mz[0]*.1,-.58+mz[1]*.1,.97)];Cb=[(*vw(m)[:2],rr*pf*vw.k(m)) for m,rr in zip(M,(31,31,30))]
    if sc_: nq=on(mz[0]*.1,-.17+mz[1]*.1,1.30);L_=[(nq+H@V(sg*17*q['mouth'][2],-v*q['mouth'][1],-24-.10*v),r_) for sg in(-1,1) for v,r_ in((34,26),(60,24))];Cb+=[(*vw(m)[:2],r_*vw.k(m)) for m,r_ in L_]
    X=smooth(blob(Cb,9*vw.s),1.6);kind=q['mouth'][0];K=lambda u,v:vw(on(u/r+mz[0]*.1,-.40+v/r+mz[1]*.1,1.28-.10*(abs(u)/34)**2))[:2]
    op=kind in('open','laugh','o');mw=q['mouth'][2];ma=q['mouth'][1]
    if op:                                                       # the jaw comes down below the muzzle
        W_=dict(open=27,laugh=34,o=15,scream=36)[kind]*mw;dp=dict(open=30,laugh=36,o=20,scream=50)[kind]*ma;top=-9
        J=[K(-W_,top+(7 if kind!='scream' else -4)),K(-W_*.45,top-3),K(0,top-5),K(W_*.45,top-3),K(W_,top+(7 if kind!='scream' else -4)),K(W_*(.92 if kind!='scream' else 1.12),top-dp*.62),K(W_*(.45 if kind!='scream' else .72),top-dp),K(0,top-dp*1.06),K(-W_*(.45 if kind!='scream' else .72),top-dp),K(-W_*(.92 if kind!='scream' else 1.12),top-dp*.62)]
        Jx=cr([(*J[0],0)]+[tuple(j) for j in J[1:4]]+[(*J[4],0)]+[tuple(j) for j in J[5:]],True,6);cx=np.mean(Jx,0);lip=(Jx-cx)*(1+7*vw.s/ max(20,np.ptp(Jx[:,1])*.5+8))+cx
        if z_ok(vw,H): I.flat(lip,FU);I.go(lip,I.w*.9)
        c.save();c.clipPath(topath(Jx),doAntiAlias=True);I.flat(Jx,MO_);I.flat([K(W_*.75*cos(t),top-dp*.98+dp*.42*sin(t)) for t in np.linspace(0,2*pi,20,endpoint=False)],TO);c.restore();I.go(Jx,I.w*.8)
    I.flat(X,LI);c.save();c.clipPath(topath(X),doAntiAlias=True);I.shade(X,LID,(-7*vw.s,-8*vw.s),.8);c.restore();I.go(X,I.w*.8)
    if sc_:
        W_=33*mw;dp=56*ma;t0=-15;K=lambda u,v:vw(nq+H@V(u,v,-2+.10*v-.006*u*u))[:2];J=[K(-W_*.46,t0-2),K(0,t0+1),K(W_*.46,t0-2),K(W_*.86,t0-dp*.52),K(W_*1.0,t0-dp*.98),K(W_*.62,t0-dp*1.02),K(0,t0-dp*.84),K(-W_*.62,t0-dp*1.02),K(-W_*1.0,t0-dp*.98),K(-W_*.86,t0-dp*.52)];Jx=cr([tuple(j) for j in J],True,6)
        c.save();c.clipPath(topath(X),doAntiAlias=True);I.flat(Jx,MO_);c.save();c.clipPath(topath(Jx),doAntiAlias=True);I.flat([K(W_*.62*cos(t),t0-dp*.92+dp*.40*sin(t)) for t in np.linspace(0,2*pi,20,endpoint=False)],TO);I.go(np.array([K(0,t0-dp*.62),K(0,t0-dp*.84)]),I.w*.5,False,(.1,.3));c.restore()
        for s_ in(-1,1): I.shape([(*K(s_*.6,t0+1),0),(*K(s_*9,t0),0),(*K(s_*8.6,t0-13),),(*K(s_*1.2,t0-14),)],'#FFFDF6',I.w*.6)
        I.go(Jx,I.w*.85);c.restore();I.go(X,I.w*.8)
    if kind in('open','laugh','smile'):                          # the two front teeth, only when he's glad
        t0=-19;tw,tl=9.5,15
        for s_ in(-1,1): I.shape([(*K(s_*.6,t0),0),(*K(s_*tw,t0),0),(*K(s_*(tw-1),t0-tl),),(*K(s_*1.2,t0-tl),)],'#FFFDF6',I.w*.6)
    if kind in('line','smile','smirk'):
        sm=ma;WW=26*mw;sk=8 if kind=='smirk' else 0;L=[K(u*WW,-12+sm*13*(u*u)-sm*5+sk*u) for u in np.linspace(-1,1,13)];I.go(np.array(L),I.w*.9,False,(.12,.12));e_=1 if sm>=0 else -1
        for s_ in(-1,1):
            if abs(sm)>.3 and not(kind=='smirk' and s_<0): I.go(np.array([K(s_*WW-4*s_,-12+sm*8+sk*s_+7),K(s_*WW+3*s_,-12+sm*8+sk*s_+1),K(s_*WW,-12+sm*8+sk*s_-6)]),I.w*.7,False,(.4,.4))
    if kind=='grit':
        WW,h_=30*mw,11*ma;Bx=[K(-WW,-15),K(0,-11),K(WW,-15),K(WW*.96,-15-h_*1.5),K(0,-15-h_*1.9),K(-WW*.96,-15-h_*1.5)];Y=cr([tuple(b) for b in Bx],True,6);I.flat(Y,'#FFFDF6');I.go(Y,I.w*.8);I.go(np.array([K(u*WW*.97,-15-h_*.75) for u in np.linspace(-1,1,9)]),I.w*.55,False);[I.go(np.array([K(u*WW,-12-abs(u)*2),K(u*WW,-15-h_*1.7)]),I.w*.5,False) for u in(-.62,-.22,.22,.62)]
    if kind=='whistle':
        Y=[K(5+7*cos(t),-24+7*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)];I.flat(Y,MO_);I.go(cr([tuple(y) for y in Y],True,3),I.w*.8);[I.go(np.array([K(a_,b_),K(a_*1.25,b_-3)]),I.w*.6,False,(.3,.4)) for a_,b_ in((-9,-20),(-8,-28),(18,-19),(18,-28))]
    nb=on(mz[0]*.1,-.17+mz[1]*.1,1.30);R_=lambda u,v:vw(nb+H@V(u,v,0))[:2];Nn=cr([tuple(R_(u,v)) for u,v in((-14,6),(0,9),(14,6),(9,-5),(0,-11),(-9,-5))],True,5);I.flat(Nn,NO);I.flat([R_(-5+4*cos(t),4+1.8*sin(t)) for t in np.linspace(0,2*pi,10,endpoint=False)],'#9B86B8');I.go(Nn,I.w*.6);kind not in('whistle','scream') and I.go(np.array([K(0,-1),K(0,-9)]) ,I.w*.7,False,(.0,.3))
def z_ok(vw,H): return vw.n(H@V(0,0,1))[2]>-.1
def tailb(c,I,vw,q,G):
    sp,f=G['at'](.02);a=sp+f@V(0,6,-84*G['rk']);k=vw.k(a);C=[(*vw(a+f@V(*v))[:2],r*k) for v,r in(((0,0,0),21),((9,8,-8),15),((-9,8,-8),15),((0,-9,-9),15))];X=smooth(blob(C,5*vw.s),1.2);I.flat(X,LI);c.save();c.clipPath(topath(X),doAntiAlias=True);I.shade(X,LID,(-6*vw.s,-7*vw.s));c.restore();I.go(X,I.w*.9)
def draw(c,vw,p,w=4.2,shcol='#2B1B3A',sha=.35):
    q,G=solve(p);I=Ink(c,w*max(.7,vw.s**.5)*1.0,None,1);bz=vw(G['at'](.3)[0])[2]
    if q['shadow']:
        fl=vw(G['root']+V(12,0,0));d=G['at'](.3)[0]-G['root'];o=vw(V(G['root'][0]+d[0]*.8+14,0,G['root'][2]+d[2]*.8));c.drawPath(topath(np.array(ell(o[0],o[1],118*vw.s*q['shadow'],118*vw.s*q['shadow']*max(.12,abs(vw.M[2][1])),40))),fillp(shcol,sha))
    J=[]
    for sg in(1,-1):
        h=np.asarray(q['handL' if sg>0 else 'handR'][0],float);o_=q['ordL' if sg>0 else 'ordR'];J.append((bz-40 if o_=='back' else bz+400 if o_=='front' else vw(G['W'](h[:3]))[2]+ (12 if vw(G['W'](h[:3]))[2]>bz+30 else 0),lambda sg=sg:arm(c,I,vw,q,G,sg)));sp,f=G['at'](0.);J.append((vw(sp+f@V(sg*34,-10,0))[2]-22 ,lambda sg=sg:leg(c,I,vw,q,G,sg)));eb=vw(G['hc']+G['H']@(V(sg*.44,.80,-.10)*G['hr']))[2];J.append((bz-60+eb*.01,lambda sg=sg:ear(c,I,vw,q,G,sg)))
    tz=vw(G['at'](.02)[0]+G['at'](.02)[1]@V(0,6,-84))[2]
    if q['tail']: J.append((tz-(30 if tz<bz+40 else 0),lambda:tailb(c,I,vw,q,G)))
    J.sort(key=lambda j:j[0]);done=False
    def B_(): Y=body(c,I,vw,q,G);I.go(Y,I.w*1.08);facial(c,I,vw,q,G);capd(c,I,vw,q,G)
    for z,f in J:
        if z>bz and not done: B_();done=True
        f()
    if not done: B_()
    return G
def sheet(P,out='/tmp/fl.jpg',cols=4,W=480,H=520,s=1.05,bg='#DED6C8',pitch=.12,sil=False,oy=470):
    n=len(P);rows=(n+cols-1)//cols;S=skia.Surface(W*cols,H*rows);c=S.getCanvas();c.clear(C(bg))
    for i,(nm,p) in enumerate(P):
        c.save();c.clipRect(skia.Rect.MakeXYWH(W*(i%cols),H*(i//cols),W,H))
        vw=View(W*(i%cols)+W/2,H*(i//cols)+oy,s,p.get('pitch',pitch));draw(c,vw,p);c.restore();c.drawString(nm,W*(i%cols)+10,H*(i//cols)+22,skia.Font(None,18),fillp('#333333'))
    a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];cv2.imwrite(out,a,[1,92])
