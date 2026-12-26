"""figur.py: Lennon small and quick, from joints. Everything's told for somebody who looks to the left; d=-1 turns him round.
Origin: his hip. python3 figur.py -> /tmp/fig.jpg"""
from lennon import *
def glied(b,A,K,E,w,c,cs,seite=1):
    """upper and lower part of a limb as one shape: a corner outside, soft inside"""
    A,K,E=[np.array(p,float) for p in(A,K,E)];n=lambda v:np.array([-v[1],v[0]])/(np.linalg.norm(v)+1e-6);n1,n2=n(K-A),n(E-K);m=n1+n2;m/=np.linalg.norm(m)+1e-6;cr=(K-A)[0]*(E-K)[1]-(K-A)[1]*(E-K)[0];s=-1 if cr>0 else 1
    P=[(*(A+s*n1*w[0]),1),(*(K+s*m*w[1]*1.22),1),(*(E+s*n2*w[2]),1),(*(E-s*n2*w[2]),1),(*(K-s*m*w[1]*.78),),(*(A-s*n1*w[0]),1)];L=lambda q,o:q+np.array([o*.9,o*.5]);t=[(*L(A,w[0]*.15),1),(*L(K,w[1]*.15),1),(*L(E,w[2]*.15),1),(*L(E,w[2]*4),1),(*L(K,w[1]*4),1),(*L(A,w[0]*4),1)];b.fill(P,c,sh=[(t,cs)])
def schuh(b,x,y,r): b.push(x,y,1.,r);b.fill([(30,-46,1),(40,-6),(38,26,1),(-92,26,1),(-98,4,1),(-62,-16),(-34,-50,1)],SCH,sh=[([(4,-60,1),(-6,0,1),(-20,40,1),(60,40,1),(60,-60,1)],WES)]);b.fill([(-100,20,1),(42,20,1),(42,40,1),(-98,40,1)],'#232838');b.fill([(-58,-18,1),(-30,-40,1),(-10,22,1),(-44,22,1)],JA,.8);b.pop()
def hand_(b,x,y,r,zu=1):
    b.push(x,y,1.,r);b.fill([(-26,-20,1),(16,-24,1),(24,18,1),(-20,26,1)],GL,sh=[([(-26,6,1),(26,0,1),(26,30,1),(-26,30,1)],GLS)])
    if zu: [b.fill([(-20+i*13,16,1),(-8+i*13,14,1),(-7+i*13,36,1),(-19+i*13,38,1)],SK if i<2 else SKS,.8) for i in range(3)]
    else: [b.fill([(-20+i*12,14,1),(-10+i*12,14,1),(-14+i*17,56-abs(i-1)*8,1),(-24+i*17,52-abs(i-1)*8,1)],SK if i<2 else SKS,.8) for i in range(4)]
    b.pop()
def lennon2(b,p,x=0,y=0,k=1.,d=1,r=0.,w=-130.,lw=.8,kopf_={}):
    """p: brust, kopf (turn), na/fa = near and far arm (elbow, hand, hand's turn, open), nb/fb = legs (knee, foot, turn)"""
    b0=b.lw;b.lw=b0*lw;b.c.save();b.c.translate(x,y);b.c.scale(k*d,k);b.c.rotate(r);kk=b.k;b.k*=k
    bx,by=p['brust'];q=lambda u,v:(bx*u+v*(-by/230.),by*u+v*(bx/230.));sh=lambda s:(bx*.86+(46 if s else -34),by*.86+(4 if s else 0))
    e,h,hr,*o=p['fa'];glied(b,sh(0),e,h,(36,29,23),JAS,'#8a3a10');hand_(b,*h,hr,0 if o else 1)
    kn,f,fr=p['fb'];glied(b,(-26,6),kn,f,(46,36,30),HOS,'#1c2438');schuh(b,f[0],f[1]+34,fr)
    kn,f,fr=p['nb'];glied(b,(20,8),kn,f,(50,40,32),HO,HOS);schuh(b,f[0],f[1]+34,fr)
    U=np.array([bx,by])/np.hypot(bx,by);S=np.array([-U[1],U[0]]);T=lambda a,c:tuple(U*a+S*c)
    b.fill([(*T(-14,-74),1),(*T(120,-84),),(*T(226,-88),1),(*T(250,-30),1),(*T(250,40),1),(*T(222,92),1),(*T(110,86),),(*T(-20,80),1)],JA,sh=[([(*T(-30,30),1),(*T(120,36),1),(*T(260,30),1),(*T(260,120),1),(*T(-30,120),1)],JAS)])
    b.fill([(*T(-10,-74),1),(*T(120,-84),),(*T(230,-80),1),(*T(240,-30),1),(*T(150,-24),1),(*T(-10,-14),1)],TE,.9);cx,cy=T(112,-50);b.push(cx,cy,.30,math.degrees(math.atan2(U[0],-U[1])),0,0,.62,1.);regler(b,0,0,100,w,1.);b.pop()
    b.fill([(*T(214,-66),1),(*T(254,-44),1),(*T(256,30),1),(*T(220,62),1),(*T(206,0),1)],WE,sh=[([(*T(200,10),1),(*T(270,10),1),(*T(270,80),1),(*T(200,80),1)],WES)])
    nx,ny=T(268,-10);kopf(b,**{**dict(art='l',x=nx,y=ny+4,k=.37,r=p.get('kopf',0.),m=3),**kopf_})
    e,h,hr,*o=p['na'];glied(b,sh(1),e,h,(39,31,24),JA,JAS);b.lw=b0*lw
    v=(np.array(h)-np.array(e)).astype(float);v/=np.linalg.norm(v)+1e-6;a=np.array(h)-v*10;m=np.array([-v[1],v[0]]);b.fill([(*(a-m*27),1),(*(a+m*27),1),(*(a+m*27+v*18),1),(*(a-m*27+v*18),1)],WE,.8);hand_(b,h[0]+v[0]*18,h[1]+v[1]*18,hr,0 if o else 1)
    b.c.restore();b.k=kk;b.lw=b0
R1=dict(brust=(-70,-218),kopf=-4.,na=((96,-120),(10,-20),60.),fa=((-190,-170),(-230,-270),190.),nb=((-120,90),(-230,170),-20.),fb=((90,150),(230,90),70.))
R2=dict(brust=(-62,-222),kopf=-2.,na=((40,-90),(-60,-20),40.),fa=((-120,-90),(-190,-130),120.),nb=((-60,150),(-30,300),-4.),fb=((-90,100),(60,170),50.))
R3=dict(brust=(-70,-218),kopf=-4.,na=((-150,-150),(-230,-250),180.),fa=((90,-120),(20,-20),50.),nb=((90,150),(230,100),66.),fb=((-120,90),(-230,170),-20.))
R4=dict(brust=(-62,-222),kopf=-2.,na=((-90,-80),(-180,-110),110.),fa=((40,-90),(-50,-20),40.),nb=((-90,100),(70,170),50.),fb=((-50,150),(-20,300),-4.))
SPRUNG=dict(brust=(-80,-214),kopf=-8.,na=((-150,-300),(-210,-420),190.,1),fa=((-190,-260),(-290,-350),170.,1),nb=((60,170),(190,250),40.),fb=((-110,120),(-20,220),20.))
HAENG=dict(brust=(-10,-230),kopf=8.,na=((40,-350),(-20,-460),185.),fa=((-90,-340),(-80,-460),180.),nb=((-60,160),(10,300),10.),fb=((-90,110),(-120,240),-10.))
DRUECK=dict(brust=(-150,-176),kopf=-2.,na=((-190,-90),(-300,-150),100.,1),fa=((-230,-190),(-320,-240),100.,1),nb=((40,170),(210,290),-6.),fb=((-130,120),(-90,290),0.))
FLIEG=dict(brust=(-120,-196),kopf=4.,na=((60,-230),(170,-300),220.,1),fa=((-250,-240),(-330,-330),160.,1),nb=((130,60),(270,40),70.),fb=((60,130),(200,200),60.))
KNIE=dict(brust=(-60,-222),kopf=-6.,na=((60,-120),(-40,-40),40.),fa=((-130,-110),(-160,10),10.),nb=((-120,60),(-110,230),0.),fb=((30,150),(170,230),40.))
STEH=dict(brust=(-6,-232),kopf=4.,na=((110,-130),(30,-40),50.),fa=((-80,-100),(-92,20),6.),nb=((30,160),(60,310),0.),fb=((-50,160),(-60,310),0.))
if __name__=='__main__':
    L=[]
    for n,P in dict(R1=R1,R2=R2,R3=R3,R4=R4,SPRUNG=SPRUNG,HAENG=HAENG,DRUECK=DRUECK,FLIEG=FLIEG,KNIE=KNIE,STEH=STEH).items():
        b=Blatt(lw=3.3,ink=INK);b.push(420,0);lennon2(b,P,560,620,1.);b.pop();bg=np.zeros((1080,1080,3),np.uint8);bg[:]=(90,150,150);x=np.ascontiguousarray(cv2.resize(auf(bg,b.a[:,420:1500]),(384,384),interpolation=3));cv2.putText(x,n,(8,24),0,.7,(20,20,20),2,16);L.append(x)
    cv2.imwrite('/tmp/fig.jpg',np.vstack([np.hstack(L[:5]),np.hstack(L[5:])])[...,::-1],[1,93])
