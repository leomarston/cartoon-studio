"""bo.py: the ape from "Extra large", all of him now, put down point by point like the girl. He can hug a lighthouse. python3 bo.py -> /tmp/bo.jpg"""
from affe import *
RI,RID,RIG,RIGD='#F6C27A','#B87A44','#F47FB4','#B84C86'                    # a doughnut, and what's on it
B0=dict(sp=((0.,-150.),(0.,-230.),(4.,-350.),(6.,-430.)),sr=(88.,112.,146.,92.),hd=(16.,-500.),ti=0.,ya=.3,hs=.62,
 al=((-170.,-260.),(-150.,-120.)),ar=((180.,-260.),(170.,-120.)),pl='ruhe',pr='ruhe',wl=1.6,wr=1.5,gl=1.,gr=1.,bl=1,br=-1,
 ll=((-84.,-80.),(-86.,-22.)),lr=((84.,-80.),(88.,-22.)),fl=0.,fr=0.,sw=((0.,0.),)*4,lid=(.15,.15),px=0.,py=0.,pu=1.,an=0.,br_=0.,mu='zu',J=1.,hut=1.,ht=-.16,traene=0.,wange=0.,nas=0.,ring=0.,boje=0,vl=0,vr=1,sq=1.,zit=0.,nass=0.,flip=1,kopfvor=1,plus=0.)
def pelz(P,n=30,z=12.,seed=1,offen=False,k0=0.,k1=1.):
    """an outline with n tufts, always n, so that it doesn't crawl when he moves. k0..k1: where there are any"""
    Q_=np.asarray(spline(list(P)+([] if offen else [P[0]]),8.),float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q_,axis=0).T))];L=d[-1];R=random.Random(seed);f=lambda u:np.array([np.interp(u*L,d,Q_[:,0]),np.interp(u*L,d,Q_[:,1])]);C=Q_.mean(0);o=[]
    for i in range(n):
        u=i/n;p=f(u);o.append((p[0],p[1],0));v=u+R.uniform(.5,.72)/n;m=f(v);w=f(min(1,v+.004))-f(max(0,v-.004));N_=np.array([w[1],-w[0]])/(hypot(*w)+1e-6);N_=N_ if np.dot(N_,m-C)>0 else -N_;h=z*R.uniform(.6,1.25)*(1 if k0<=u<=k1 else 0);o.append((m[0]+N_[0]*h,m[1]+N_[1]*h+h*.35,0))
    return poly(o)
def schlauch(P,R_,n=9,z=12.,seed=2,seite=1):
    """an arm with fur on its outer side"""
    Q_=np.asarray(spline(list(P),6.),float);m=len(Q_);r=np.interp(np.linspace(0,1,m),np.linspace(0,1,len(R_)),R_);T_=np.gradient(Q_,axis=0);T_/=np.hypot(*T_.T)[:,None]+1e-6;N_=np.stack([-T_[:,1],T_[:,0]],1)*seite;A=Q_+N_*r[:,None];B=Q_-N_*r[:,None];o=[];R=random.Random(seed)
    for i in range(n):
        u=i/n;j=int(u*(m-1));k=int(min(m-1,(u+.62/n)*(m-1)));o.append((*A[j],0));h=z*R.uniform(.6,1.2)*min(1.,.4+u*1.4);o.append((*(A[k]+N_[k]*h+T_[k]*h*.7),0))
    o.append((*A[-1],0));o+=[(*p,) for p in B[::-1][::max(1,m//7)]]+[(*B[0],0)];return blob(o)
def fuss(x,y,a,s=1.,fl=1):
    m=lambda P:move(blob([(p[0]*s*fl,p[1]*s)+tuple(p[2:]) for p in P]),x,y,a);return m([(-34,-26),(-44,6),(-34,24,0),(40,26,0),(74,22),(84,8),(66,-6),(30,-16),(20,-34)]),[m([(48+i*13,20-i*7),(58+i*13,8-i*7),(72+i*11,12-i*6),(72+i*11,24-i*6),(56+i*12,27-i*6)]) for i in(2,1,0)]
def ring_(c,x,y,s,vorn,rand=MO,biss=0,a=0.):
    """from the roof of the doughnut shop. in two halves: one's behind him"""
    G=Pn(c,5.,rand,(5.,4.));c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s)
    if not vorn: G.group([(ell(0,-26,212,62),RI)],[(ell(0,-10,190,52),RID)]);G.group([(ell(0,-34,196,52),RIG)],[(ell(0,-22,150,36),RIGD)])
    else:
        P=[(-214,-26,0),(-206,40),(-120,86),(0,98),(120,86),(206,40),(214,-26,0),(168,-34,0),(118,8),(0,24),(-118,8),(-168,-34,0)];G.group([(blob(P),RI)],[(blob([(-240,30,0),(-120,66),(0,76),(120,66),(240,30,0),(240,140,0),(-240,140,0)]),RID)]);I=[(-206,-26,0),(-198,20),(-166,44),(-140,34),(-110,62),(-74,50),(-40,72),(0,58),(40,74),(80,54),(112,64),(146,34),(172,40),(200,14),(206,-26,0),(168,-34,0),(118,8),(0,24),(-118,8),(-168,-34,0)];G.group([(blob(I),RIG)],[(blob([(-240,-40,0),(-140,-40,0),(-110,10),(-60,30),(-90,90,0),(-240,90,0)]),RIGD)])
        for i in range(17): R=random.Random(i);u=-172+i*21.5;v=26*(1-(u/190)**2)+R.uniform(4,26);b=R.uniform(0,3.1);G.line([polar((u,v),b,8),polar((u,v),b,-8)],6.4,('#FFF3DC','#39C2B4','#F8C43A','#E8453C')[i%4],(1,1),sm=False)
        if biss: G.fill(blob([(100,-40),(90,10),(120,40),(110,90),(180,120),(260,60),(240,-60)]),biss)
    c.restore()
def bo(c,q,t=0,rand=MO,r=(6.,5.),lw=5.2,vor=None,hinter=None):
    q={**B0,**q};G=Pn(c,lw,rand,r);c.save();z=q['zit'];c.translate(z*sin(t*2.9),z*.5*sin(t*3.7));c.scale(1/max(.3,q['sq'])**.5,q['sq']);H,B,C,N=q['sp'];R=q['sr'];fp=q['flip'];ac=atan2(C[1]-B[1],C[0]-B[0])+pi/2;ah=atan2(B[1]-H[1],B[0]-H[0])+pi/2;out=dict(q);nf=lambda p,a,x,y=0:add(p,rot((x*fp,y),a))
    def bein(k,near):
        K,F=q[k][:2];f=q['f'+k[1]];h=nf(H,ah,46 if near else -46,10);cl=FE_ if near else mixc(FE_,FED,.55);P=[h,K,F];G.group([(tube(P,[64,50,34]),cl)],[(tube([add(p,(-22,14)) for p in P],[46,32,22]),FED)],root=[(h[0],h[1],62)] if near else None);fx=1 if cos(f)>=0 else -1;b,z_=fuss(F[0]+4*fx,F[1],f if fx>0 else f+pi,.92,fx);sk=GE if near else mixc(GE,GED,.5);G.group([(b,sk)],[(move(R4(-90,6,240,40),F[0],F[1],f if fx>0 else f+pi),GED)]);[G.group([(p,sk)],lw=lw*.7) for p in z_]
    def arm(k,near):
        E,W_=q[k][:2];s=q['gl' if k=='al' else 'gr'];wi=q['wl' if k=='al' else 'wr'];kind=q['pl' if k=='al' else 'pr'];b=q['bl' if k=='al' else 'br'];o=nf(C,ac,108 if k=='ar' else -106,-10);cl=FE_ if near else mixc(FE_,FED,.55);sk=GE if near else mixc(GE,GED,.45);e=lin2(E,W_,.86);sd=1 if (E[0]-o[0])*(W_[1]-o[1])-(E[1]-o[1])*(W_[0]-o[0])<0 else -1
        G.group([(p,sk) for p in handp(W_,wi,kind,2.6*s,b)],[(ell(W_[0]-12*s,W_[1]+26*s,40*s,24*s),GED)]);G.group([(schlauch([o,E,e],[62,56,54*s**.5],9,13.,3 if near else 5,sd),cl),(ell(o[0],o[1],63,63),cl)],[(tube([add(o,(-34,26)),add(E,(-26,26)),add(e,(-18,22))],[38,32,28]),FED)]+([(tube([add(o,(26,-30)),add(E,(20,-26))],[8,4]),FEL)] if near else []),root=[(o[0]-10,o[1]+6,64)] if near else None)
        if q['boje']: m=lin2(o,E,.55);aa=atan2(E[1]-o[1],E[0]-o[0]);G.group([(tube([polar(m,aa+pi/2,34),polar(m,aa-pi/2,34)],[44,44]),'#E8453C')],[(blob([(m[0]-90,m[1]+12),(m[0]-20,m[1]+20),(m[0]-10,m[1]+80),(m[0]-90,m[1]+80)]),'#9C2A34'),(tube([polar(polar(m,aa,-10),aa+pi/2,90),polar(polar(m,aa,-10),aa-pi/2,90)],[8,8],False),'#FFF3DC')])
        out['w'+k[1]]=W_
    hinter and hinter(G,q,out);rx,ry=nf(lin2(H,B,.55),ah,0)
    if q['ring']: ring_(c,rx,ry,q['ring'],False,rand,0,ah)
    not q['vl'] and arm('al',False);not q['vr'] and arm('ar',False);bein('ll',False);q.get('zw') and q['zw'](c);bein('lr',True)
    # a barrel
    P=[nf(N,ac,-R[3],0),nf(C,ac,-R[2],-10),nf(B,ah,-R[1],0),nf(H,ah,-R[0],20),nf(H,ah,-R[0]*.5,58),nf(H,ah,R[0]*.5,58),nf(H,ah,R[0],20),nf(B,ah,R[1],0),nf(C,ac,R[2],-10),nf(N,ac,R[3],0),nf(N,ac,0,-34)];X=q['ya']*34*fp
    G.group([(pelz(P,34,12.,4,False,.0,.86),FE_)],[(blob([(*nf(N,ac,-300,-60),0),(*nf(N,ac,-30,-60),0),nf(C,ac,-60,0),nf(B,ah,-64,10),(*nf(H,ah,-20,90),0),(*nf(H,ah,-300,90),0)]),FED),(blob([nf(C,ac,-60+X,10),nf(C,ac,0+X,-22),nf(C,ac,64+X,10),nf(B,ah,60+X,10),nf(H,ah,34+X,6),nf(H,ah,-30+X,6),nf(B,ah,-60+X,10)]),mixc(GE,FE_,.25)),(blob([nf(C,ac,-70+X,0),nf(C,ac,-22+X,0),nf(B,ah,-24+X,10),nf(H,ah,-10+X,12),nf(H,ah,-40+X,12),nf(B,ah,-74+X,10)]),mixc(GED,FED,.2))]);Pic(c).line([nf(C,ac,-46+X,30),nf(C,ac,-4+X,44),nf(C,ac,4+X,44),nf(C,ac,48+X,30)],4.,GED)
    if q['ring']: ring_(c,rx,ry,q['ring'],True,rand,0,ah)
    kf=lambda:affe_kopf(c,q['hd'][0],q['hd'][1],q['hs'],dict(lid=q['lid'],px=q['px'],py=q['py'],pu=q['pu'],an=q['an'],br=q['br_'],mu=q['mu'],J=q['J'],ti=q['ti'],ya=q['ya'],hut=q['hut'],ht=q['ht'],traene=q['traene'],wange=q['wange'],nas=q['nas']),t,rand,(8.,7.))
    q['kopfvor'] and kf();q['vl'] and arm('al',True);q['vr'] and arm('ar',True);q['kopfvor'] or kf();vor and vor(G,q,out);c.restore();return out
def Bo(K,**k): return Fig(K,fn=bo,base=B0,**k)
PB=dict(steh={},
 hock=dict(sp=((-10.,-110.),(-20.,-190.),(20.,-300.),(50.,-370.)),hd=(96.,-420.),ya=.6,ti=.05,al=((-120.,-220.),(-60.,-60.)),pl='faust',wl=1.7,ar=((190.,-220.),(200.,-60.)),pr='faust',wr=1.5,ll=((-110.,-90.),(-100.,-22.)),lr=((70.,-100.),(50.,-22.))),
 schreck=dict(sp=((0.,-150.),(-10.,-240.),(-30.,-370.),(-40.,-450.)),hd=(-44.,-530.),ya=.5,lid=(-.2,-.2),pu=.55,br_=16.,an=-.3,mu='o',J=1.3,al=((-190.,-400.),(-210.,-540.)),pl='offen',wl=-1.8,ar=((150.,-420.),(180.,-560.)),pr='offen',wr=-1.3),
 ring=dict(ring=1.,boje=1,lid=(.5,.5),an=-.5,mu='traurig',br_=8.,ya=.2,py=.6,al=((-190.,-280.),(-180.,-160.)),ar=((200.,-280.),(190.,-160.))),
 klammer=dict(sp=((0.,-150.),(-6.,-230.),(0.,-350.),(6.,-420.)),hd=(6.,-500.),ya=.3,br_=14.,an=-.7,lid=(1.,1.),mu='zaehne',al=((140.,-430.),(262.,-430.)),pl='offen',wl=.3,vl=0,ar=((120.,-250.),(196.,-300.)),pr='offen',wr=-.3,ll=((100.,-190.),(170.,-120.)),fl=-1.1,lr=((120.,-120.),(190.,-60.)),fr=-1.2),
 paddel=dict(sp=((-140.,-190.),(-60.,-230.),(60.,-280.),(130.,-310.)),hd=(210.,-360.),ya=.8,al=((120.,-150.),(230.,-90.)),pl='flach',wl=.4,ar=((250.,-300.),(360.,-330.)),pr='flach',wr=-.3,ll=((-230.,-150.),(-320.,-120.)),fl=2.6,lr=((-220.,-190.),(-330.,-200.)),fr=2.8,ring=1.),
 leise=dict(sp=((0.,-190.),(-10.,-270.),(20.,-390.),(40.,-460.)),hd=(70.,-520.),ya=.7,lid=(.2,.2),mu='zaehne',br_=8.,al=((-150.,-400.),(-110.,-520.)),pl='ruhe',wl=2.6,ar=((180.,-410.),(210.,-520.)),pr='ruhe',wr=2.2,ll=((40.,-190.),(20.,-90.)),fl=.6,lr=((60.,-100.),(50.,-24.)),fr=0.))
if __name__=='__main__':
    R=[]
    for k,q in PB.items():
        def go(c): c.clear(col('#3E5C8E'));Pic(c).fill(R4(0,900,1920,300),'#2C4476');c.translate(960,900);c.scale(1.25,1.25);bo(c,q,10)
        a=board(go)[:,300:1620];a=cv2.resize(np.ascontiguousarray(a),(480,393),interpolation=3);cv2.putText(a,k,(8,24),0,.7,(255,255,255),2);R.append(a)
    while len(R)%4:R.append(R[0]*0)
    cv2.imwrite('/tmp/bo.jpg',np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]),[1,92])
