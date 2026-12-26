"""ex1.py: Extra Time, "The Can". In their heads it's the final. In the street it's a can.
python3 ex1.py 10 40 .. -> /tmp/ex1.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/extra']
import epic as E, real as R
from toon import *
from epic import body,head,pitch,goal,giant,mitt,ball,rays,dash,IK,WHO,SK
T_='/home/claude/test/'
# --- when.   R: the street, E: their heads
A=0;BITE1=30;CLAP=46;B=66;EYE=94
C1=102;BOOM=120;C2=142;D=168
R1=222;F1=250;ROAR=262;F2=282
R2=308;LIDF=322;H1=342;FRZ=368;R3=378;LIFT=390;PUTD=414
J1=430;FL=462;KICK=474;L1=486;SPACE=512;DOWN=536;M1=556;CATCH=572;PUSH=580;STOP=640
N1=648;STILL=716;O1=742;FACES=762;P1=782;BLOW=800
Q1=818;Q2=850;R4=884;POOF=914;DROP1,DROP2=920,927
S1=940;TOK=956;PAST=966;HALT=986;NOT=996;T1=1008;LOOKD=1022;LOOKK=1040
U1=1056;U2=1084;V1=1092;BURSTH=1110;TEARK=1122;GLEAM=1140
W1=1158;CAPD=1176;ROLL=1192;READY=1212;GRIN=1218
X1=1238
Y1=1290;KIK=1318;GONE=1330;TOKS=(1334,1342,1349,1355,1360,1364);ALLRUN=1368;SPLASH=1398;CATW=1410;SITC=1428;IRIS=1440;DARK=1456;END=1470
def layer(f,m=None):
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);m is not None and c.setMatrix(m);f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over_(o,a): al=a[...,3];ia=255-al;return cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),a[...,:3])
def mtx(k,cx,cy,sk=(0,0),r=0.): m=skia.Matrix();m.setTranslate(-cx,-cy);m.postScale(k,k);m.postRotate(math.degrees(r));m.postTranslate(960+sk[0],540+sk[1]);return m
CUT=lambda t,v:(t-1,v,1,'hold')
# ================================================================== the street
CANX=Ch((0,262.,1,'hold'),(R1+2,300.,24,'lin'),CUT(R2,840.),(R2+2,1010.,28,'lin'),CUT(R3,1150.),(PUTD,1150.,1,'hold'),CUT(N1,1200.))
_BM={}
def street_(s,ev):
    if (s,ev) not in _BM:
        S=skia.Surface(int(2700*s),int(1500*s));c=S.getCanvas();c.scale(s,s);c.translate(300,200);R.street(c,ev);R.bench(c);R.chalk(c);_BM[(s,ev)]=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
        while len(_BM)>4: _BM.pop(next(iter(_BM)))
    return _BM[(s,ev)]
def bg(k,cx,cy,sk=(0,0),ev=0.):
    s=1.2 if k<1.4 else 2.4;M=np.float32([[k/s,0,960-(cx+300)*k+sk[0]],[0,k/s,540-(cy+200)*k+sk[1]]]);return cv2.warpAffine(street_(s,ev),M,(W,H),flags=cv2.INTER_AREA if k/s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
OP=(440.,R.GY0+50.);SITP=dict(at=OP,sit=1.,fl=(14.,0.,0.),fr=(38.,0.,0.),hl=(-4.,-116.),hr=(26.,-118.),yaw=.1,py=.0)
chewf=lambda t,a:1. if (t-a)%22<14 else 0.
def opa_sit(c,t,b=0.,look=(.2,.0),bite=None,**k):
    q=dict(SITP,px=look[0],py=look[1],chew=0.,yaw=.1+.3*look[0]);q.update(k)
    if bite is not None:
        u=t-bite
        if 0<=u<8: q.update(hl=(6.,-138.),hr=(30.,-140.),mo=1. if u<5 else 0.,nod=.6)
        elif u>=8: q['chew']=chewf(t,bite)
    out=R.opa(c,q,t);R.sandwich(c,OP[0]+(q['hl'][0]+q['hr'][0])/2+16,OP[1]+(q['hl'][1]+q['hr'][1])/2+38,b)
def rest(c,t,skip=(),bos=None,ns=None,cn=None,cats=None,opas=True,lids=(0,0,0),jolts=(0,0,0),bt=0.):
    """everybody in their place, from the back to the front"""
    opas and opas is not True and opas(c)
    R.pots(c,0);R.bins(c,0,860,850,jolts[0],lids[0]);R.bins(c,2,1080,850,jolts[2],lids[2]);R.bins(c,1,970,905,jolts[1],lids[1])
    L=[]
    cats and L.append((cats[1],lambda:R.cat(c,*cats[:2],t,**cats[2])))
    bos and L.append((bos['at'][1]+2,lambda:(R.shd(c,bos['at'][0],bos['at'][1]+1,34) if not bos.get('hop') else R.shd(c,bos['at'][0],bos['at'][1]+1,26),R.bo(c,bos,t))))
    ns and L.append((ns['at'][1],lambda:(R.shd(c,ns['at'][0],ns['at'][1]+1,34),R.nino(c,ns,t))))
    cn and L.append((cn[1]+1,lambda:R.can(c,*cn)))
    for _,f in sorted(L,key=lambda l:l[0]): f()
    R.pots(c,1)
BOX=1545.;BO0=dict(at=(BOX,905.),face=-1,hl=(-44.,-58.),hr=(44.,-58.),bl=-1,br=1)
def boq(t,**k): q=dict(BO0);q['nod']=.15*sin(t*.13);q.update(k);return q
def ninoq(x,t,**k): q=dict(at=(x,900.),yaw=.45,nod=.12*sin(t*.12));q.update(k);return q
def rcam(t): return Ch((0,(1.0,890.,540.),1,'hold'),CUT(B,(2.2,190.,800.)),(EYE,(9.,176.,756.),9,'fall'),
    CUT(R1,(1.7,400.,760.)),CUT(R2,(1.7,960.,790.)),CUT(R3,(2.1,1180.,810.)),CUT(N1,(1.1,1080.,620.)),(N1+4,(1.35,1250.,700.),64,'soft'),CUT(O1,(5.4,1462.,880.)),(FACES+2,(3.5,1466.,850.),14,'soft'),CUT(P1,(2.6,1470.,850.)),
    CUT(R4,(3.4,1470.,860.)),CUT(S1,(3.0,1490.,850.)),(PAST+2,(1.5,1440.,720.),14,'soft'),CUT(T1,(2.0,1530.,760.)),CUT(LOOKD,(2.4,1600.,650.)),CUT(LOOKK,(2.7,1470.,800.)),CUT(W1,(1.75,1500.,740.)),CUT(Y1,(1.0,890.,540.)),(CATW-6,(1.4,1230.,700.),30,'soft'))(t)
def feet_run(ph,st=16.,lf=9.):
    a,b=sin(ph),cos(ph);return (-13.+st*a,-lf*max(0,b),-.3*max(0,b)),(13.-st*a,-lf*max(0,-b),-.3*max(0,-b))
def realf(t):
    k,cx,cy=rcam(t);sk=[0.,0.]
    for f,a in((LIDF,5),(DROP1,4),(DROP2,4)):
        if f<=t<f+7: e=a*math.exp(-(t-f)/2.);sk[1]+=e*(1 if (t-f)%2==0 else -1)*k*.6
    ev=1. if t>=Y1 else 0.;o=bg(k,cx,cy,sk,ev);m=mtx(k,cx,cy,sk)
    def g(c):
        if t<R1:
            en=t>=B;nk=dict(ang=Ch((0,0.,1,'hold'),(B+12,.9,5,'snap'))(t),brow=Ch((0,.3,1,'hold'),(B+12,-.2,5,'snap'))(t),px=.8,py=.55,hl=(-30.,-52.),hr=(30.,-52.))
            if en: nk.update(px=Ch((0,.8,1,'hold'),(B+22,.9,4,'snap'))(t),py=Ch((0,.6,1,'hold'),(B+22,-.05,4,'snap'))(t),m=-.2)
            cl=max(0,sin((t-CLAP)*pi/9.)) if CLAP<=t<CLAP+18 else 0.;h=lerp(44.,15.,cl);bq=boq(t,hl=(-h,-58.-10*cl),hr=(h,-58.-10*cl),hop=0.)
            rest(c,t,opas=lambda c:opa_sit(c,t,b=0. if t<BITE1+5 else .35,bite=BITE1),ns=ninoq(170.,t,**nk),bos=bq,cn=(262.,902.),cats=(1240,890,dict(wash=1. if t<70 else 0.)))
        elif t<F1:
            x=CANX(t);ph=(t-R1)*1.25;fl,fr=feet_run(ph,9.,5.);mv=t>=R1+3;rest(c,t,opas=lambda c:opa_sit(c,t,b=.35,bite=R1-30,look=(-.5,.6)),ns=ninoq(x-62.,t,fl=fl if mv else (-13.,0.,0.),fr=fr if mv else (13.,0.,0.),lean=.25,ang=1.,py=.7,px=.8,hop=1.5*abs(sin(ph)),hl=(-34.,-70.),hr=(34.,-70.),m=-.3),bos=boq(t),cn=(x+3*sin(ph),902.,(x-262.)/13.),cats=(1240,890,dict()))
        elif t<H1:
            x=CANX(t);ph=(t-R2)*1.25;fl,fr=feet_run(ph,11.,6.);ld=clamp((t-LIDF+8)/8.);j=sin((t-LIDF)*1.4)*math.exp(-(t-LIDF)/6.) if t>=LIDF else 0.;sq_=lambda c:opa_sit(c,t,b=.5,look=(.9,.2) if t>=LIDF+4 else (.3,.3),brow=1. if t>=LIDF+4 else 0.,yaw=.6 if t>=LIDF+4 else .2)
            yy=lerp(960.,952.,0);rest(c,t,opas=sq_,ns=dict(ninoq(x-60.,t,fl=fl,fr=fr,lean=.25,ang=1.,py=.7,px=.8,hop=1.5*abs(sin(ph)),hl=(-34.,-70.),hr=(34.,-70.),m=-.3),at=(x-60.,968.)),cn=(x+3*sin(ph),970.,x/13.),jolts=(0,.6*j,0),lids=(0,0,0),cats=(1240,890,dict()))
            if t>=LIDF-6:   # a lid comes down behind her
                u=clamp((t-LIDF+6)/6.);w=t-LIDF;x_,y_=lerp(1080,1128,u),lerp(742,860,u*u);c.save();c.translate(x_,y_);c.rotate(lerp(0,24,u) if w<0 else 10*sin(w*1.9)*math.exp(-w/6.));G=R.R_(c);G.group([(blob([(-50,0,0),(-44,-12),(0,-22),(44,-12),(50,0,0)]),'#C99A6A'),(rrect(-10,-32,20,12,4),'#C99A6A')],[(blob([(14,-40,0),(18,10,0),(60,10,0),(60,-40,0)]),'#A87A50')]);c.restore()
        elif t<J1:
            up=Ch((0,0.,1,'hold'),(LIFT,118.,12,'pop'),(PUTD-7,0.,8,'soft'))(t);sx=sm(LIFT+9,LIFT+19,t);x_=lerp(1262.,1322.,sx);y_=lerp(890.,858.,sx);nx=x_-62.;dk=Ch((0,0.,1,'hold'),(R3+3,1.3,6,'soft'),(LIFT,0.,10,'pop'),(PUTD-7,1.1,7,'soft'),(PUTD+4,0.,6,'soft'))(t);hand=R3+7<=t<PUTD+3;w_=sin((t-LIFT-9)*1.2) if LIFT+9<=t<LIFT+19 else 0.
            nq=dict(at=(nx if t<PUTD+4 else lerp(nx,1216.,sm(PUTD+4,PUTD+13,t)),902.),face=1 if t<PUTD+4 or t>PUTD+12 else -1,yaw=.5,duck=dk*.8,lean=.18*dk-(.12 if up>40 else 0),ang=0. if t<PUTD+6 else 1.,brow=.7 if t<PUTD+6 else -.2,px=.8,py=.5 if up<30 else -.5,m=-.2,fl=(-13.-8*w_,-6*max(0,w_),0.),fr=(13.+8*w_,-6*max(0,-w_),0.))
            rest(c,t,opas=lambda c:opa_sit(c,t,b=.5,look=(.9,.3)),cn=(1150.,934.),cats=None,bos=boq(t))
            if hand: ty=y_-34-up;nq.update(hl=(x_-nq['at'][0]-20,ty+16-902),hr=(x_-nq['at'][0]-8,ty+20-902),bl=1,br=1)
            R.shd(c,nq['at'][0],903,34)
            if t<R3+7: R.cat(c,1262,890,t,look=-.8);R.nino(c,nq,t)
            elif t>=PUTD+1: R.cat(c,x_,y_,t,look=-.8 if t<PUTD+10 else 0.);R.nino(c,nq,t)
            else:
                R.nino(c,nq,t);R.longcat(c,x_,y_,up,t,sw=7*sin(t*.5) if up>60 else 0.,look=-1. if t<LIFT+16 else 1.)
                # her hands, over the fur
                G=R.R_(c,3.);[G.group([(ell(x_+u,y_-34-up+18+v,8.5,7.6),'#F0B488')]) for u,v in((-19,0),(-8,8))]
        elif t<Q1:
            x=N1_x(t);ns=ninoq(1236.,t,ang=.8,px=.9,py=.3,lean=.15,hl=(-34.,-66.),hr=(36.,-66.)) if t<O1 else None
            if t<O1:
                rd=t>=STILL-30;bq=boq(t,ang=.6,px=.9,py=.6,hl=(-46.,-74.),hr=(46.,-74.),duck=.3,lean=.12)
                if t>=STILL+8: bq.update(ang=0.,brow=.8,duck=.2)
                if t>=STILL+4: ns.update(ang=0.,brow=.9,py=.5)
                rest(c,t,opas=lambda c:opa_sit(c,t,b=.65,look=(.95,.4),chew=chewf(t,N1) if t<STILL-10 else 0.,yaw=.5),ns=ns,bos=bq,cn=(x,902.,x/13.),cats=(1330,848,dict(look=.9)))
            elif t<P1:
                R.pots(c,0);R.can(c,STX,902.,STX/13.);u=EASE['pop'](clamp((t-FACES)/9.));v=EASE['pop'](clamp((t-FACES-5)/9.))
                t>=FACES and R.nino(c,dict(at=(lerp(1230,1338,u),900.),lean=1.35,duck=1.7,tilt=.5,yaw=.8,px=.9,py=.7,brow=.9,hl=(20.,-10.),hr=(52.,-8.)),t);t>=FACES+5 and R.bo(c,dict(at=(lerp(1700,1570,v),902.),face=-1,lean=1.35,duck=1.3,tilt=.45,yaw=.8,px=.9,py=.7,brow=.9,hl=(-20.,-24.),hr=(40.,-24.)),t);R.pots(c,1)
            else: blowers(c,t)
        elif t<S1: blowers(c,t)
        elif t<U1: after(c,t)
        elif t<X1: ready(c,t)
        else: evening(c,t)
    o=over_(o,layer(g,m))
    if t<10: o=iris(o,960,560,1300*sm(0,10,t)**1.3+2)
    if t>=IRIS: X=(CTX-cx)*k+960;Y=(880-cy)*k+540;r=Ch((IRIS,1300.,1,'hold'),(IRIS+7,130.,8,'soft'),(DARK-4,0.,4,'fall'))(t);o=iris(o,X,Y,r)
    return o
STX=1446.
def N1_x(t):
    if t<N1: return 1200.
    if t>=STILL: return STX
    u=(t-N1)/float(STILL-N1);return lerp(1262.,STX,1-(1-u)**2.6)
def blowers(c,t):
    R.pots(c,0);b=Q1<=t<POOF or BLOW<=t<Q1;tired=t>=POOF
    wob=0. if not(t>=R4 and t<DROP2+4) else 3.4*sin((t-R4)*1.1);u=sm(P1,P1+6,t)
    pf=Ch((0,0.,1,'hold'),(P1+7,1.,8,'soft'),(BLOW,.8,3,'soft'),CUT(R4,.7),(POOF-8,.25,20,'soft'),(POOF,0.,3,'soft'))(t);rd=Ch((0,0.,1,'hold'),(BLOW,.45,14,'soft'),CUT(R4,.85),(POOF-6,1.,12,'soft'),(DROP2+4,.35,16,'soft'))(t);ou=1. if BLOW<=t<POOF else 0.
    for w,x,f,d in(('nino',STX-92,1,DROP1),('bo',STX+88,-1,DROP2)):
        dr=EASE['fall'](clamp((t-d+4)/4.)) if t>=d-4 else 0.;c.save();c.translate(0,0)
        if dr>0: c.translate(x+f*8,900-10);c.rotate(f*20*dr);c.translate(-x-f*8,-900+10+16*dr)
        lyh=lambda:R.lying(c,w,x+f*wobd(t,d),904.,f,t,pf,rd,ou);lyh();c.restore()
    R.can(c,STX+wob,902.,(STX+wob)/13.)
    if BLOW<=t<POOF:
        for sg in(-1,1):
            for i in range(3): v=((t*.11+i/3.)%1.);x0=STX+sg*(62-34*v);y0=872+14*v+5*sin(i*2+t*.4);R.ln(c,[(x0,y0),(x0-sg*14,y0+3)],2.6,'#FFFDF4',.9*(1-v*.6))
    R.pots(c,1)
wobd=lambda t,d:1.2*sin(t*1.7) if BLOW<=t<POOF else 0.
OW=Ch((0,1300.,1,'hold'),(S1,1380.,TOK-S1,'lin'),(TOK,1570.,PAST+18-TOK,'lin'),(PAST+18,1640.,HALT-PAST-18,'out'));OY=Ch((0,856.,1,'hold'),(PAST+6,884.,HALT-PAST-8,'soft'))
def opw(t,x,mv=True,**k):
    ph=(x-1330)/15.;fl,fr=feet_run(ph,20.,8.) if mv else ((-16.,0.,0.),(18.,0.,0.));q=dict(at=(x,OY(t)),face=1,yaw=.5,hop=2.*abs(sin(ph)) if mv else 0.,fl=fl,fr=fr,hl=(-26.+8*sin(ph),-112.),hr=(52.,-102.),py=-.1,px=.5,nod=.1);q.update(k);return q
def cane(c,q,out,ty=2.): x=q['at'][0]+out[1][0]*q['face'];y=q['at'][1]+out[1][1]-q.get('hop',0.);R.ln(c,[(x,y-6),(x+8,q['at'][1]+ty)],9);R.ln(c,[(x,y-6),(x+8,q['at'][1]+ty)],4.6,'#A9693E');G=R.R_(c,2.6);G.group([(tube([(x-13,y-8),(x-7,y-16),(x+1,y-10)],[3.6,3.6,3.6]),'#A9693E')]);G.group([(ell(x,y,9,8.5),'#F2BE9A')],lw=2.6)
CAN2=Ch((0,(STX,902.),1,'hold'),(TOK,(1520.,962.),26,'out'))
def down(c,t,w,x,f,upk):
    """still on their bellies; upk: how far they've got their heads up"""
    c.save()
    if upk<1: a=f*20*(1-upk);c.translate(x+f*8,890);c.rotate(a);c.translate(-x-f*8,-890+16*(1-upk))
    R.lying(c,w,x,904.,f,t,0.,.35*(1-upk),0.);c.restore()
def after(c,t):
    R.pots(c,0);x=OW(t);cn,cy2=CAN2(t);mv=t<HALT;uk=Ch((0,0.,1,'hold'),(HALT-2,1.,7,'pop'))(t)
    if t<LOOKD:
        if t<T1: q=opw(t,x,mv)
        else: q=opw(t,1640.,False)
        if t>=NOT: q.update(face=-1 if t>=NOT+5 else 1,tilt=.1,hr=(44.,-104.))
        w0=lambda:(down(c,t,'nino',STX-92,1,uk),down(c,t,'bo',STX+88,-1,uk)) if t<T1 else None
        if t<T1:
            R.shd(c,q['at'][0],q['at'][1]+1,34);out=R.opa(c,q,t);cane(c,q,out,46. if t<PAST+10 else lerp(46.,4.,sm(PAST+10,HALT,t)));down(c,t,'nino',STX-92,1,uk);down(c,t,'bo',STX+88,-1,uk);R.can(c,cn,cy2,cn/13.)
        else:
            R.shd(c,1640,897,34);q=dict(at=(1640.,896.),face=-1,yaw=.5,nod=.6,px=.8,py=.8,hl=(-26.,-112.),hr=(46.,-104.));out=R.opa(c,q,t);cane(c,q,out);down(c,t,'nino',STX-92,1,1.);down(c,t,'bo',STX+88,-1,1.);R.can(c,1520.,962.,1520/13.)
    elif t<LOOKK:
        py=Ch((0,1.,1,'hold'),(LOOKD+9,.5,4,'snap'))(t);px=Ch((0,.6,1,'hold'),(LOOKD+9,1.,4,'snap'))(t);bl=1. if LOOKD+15<=t<LOOKD+18 else 0.;q=dict(at=(1640.,896.),face=-1,yaw=.5,nod=.7,px=px,py=py,lid=bl,brow=.8 if t>=LOOKD+9 else .2,hl=(-26.,-112.),hr=(46.,-104.));out=R.opa(c,q,t);cane(c,q,out)
    else:
        for w,x,f in(('nino',STX-60,1),('bo',STX+60,1)):
            c.save();c.translate(x,900);bl=1. if LOOKK+7<=t<LOOKK+10 else 0.
            (R.nino if w=='nino' else R.bo)(c,dict(at=(0.,0.),face=1,duck=1.6 if w=='nino' else 1.1,yaw=.6,nod=-.9,px=.7,py=-1.,brow=1.1,lid=bl,mo=.5,m=0.,hl=(-24.,-14.),hr=(30.,-12.)),t);c.restore()
    R.pots(c,1)
def ready(c,t):
    R.pots(c,0);cp=t>=CAPD+3;rl=1. if t>=ROLL+5 else 0.;dk=Ch((0,0.,1,'hold'),(ROLL,1.,7,'soft'),(ROLL+10,0.,7,'pop'),(READY,.35,6,'pop'))(t);hp=Ch((0,.0,1,'hold'),(W1+4,.0,6,'soft'))(t)
    q=dict(at=(1640.,896.),face=-1,yaw=.5,nod=.4,px=.7,py=.6,brow=.5,cap=0. if cp else 1.,roll=rl,duck=dk*.9,lean=.5*dk*(1 if t<READY else .4),hl=(-26.,-112.),hr=(46.,-104.))
    if t<CAPD+3 and t>=CAPD-5: u=sm(CAPD-5,CAPD,t);q.update(hl=(lerp(-26,-34,u),lerp(-112,-236,u)),bl=-1)
    if cp and t<ROLL: q.update(hl=(-56.,-120.))
    if ROLL-1<=t<READY-2: q.update(hl=(-20.,-50.),hr=(34.,-48.),py=1.)
    if t>=READY: q.update(hl=(-52.,-140.),hr=(52.,-136.),ang=.8,px=.9,py=.2,fl=(-30.,0.,0.),fr=(32.,0.,0.),hop=3*abs(sin((t-READY)*.5)),happy=0.,brow=.2)
    R.shd(c,1640,897,36);out=R.opa(c,q,t)
    if t<CAPD+3 and t<ROLL: cane(c,q,out)
    if t>=ROLL-1 or cp: R.ln(c,[(1712,900),(1742,770)],9) if t>=ROLL-1 else cane(c,q,out);t>=ROLL-1 and (R.ln(c,[(1712,900),(1742,770)],4.6,'#A9693E'))
    # the cap goes where the ground is marked
    if cp:
        u=clamp((t-CAPD-3)/10.);x=lerp(1694,1588,u);y=lerp(776,960,u*u)-60*sin(pi*u);c.save();c.translate(x,y);c.rotate(-200*(1-u));G=R.R_(c);G.group([(blob([(-36,10,0),(-36,-12),(0,-24),(34,-12),(52,8,0),(20,6),(-10,8)]),'#8C8A72')]);c.restore()
    g=t>=GRIN-22;jn=lambda a:3*abs(sin((t-a)*.45)) if t>=GRIN else 0.;st=Ch((0,1.,1,'hold'),(ROLL+4,0.,10,'pop'))(t)
    ks=dict(px=.9,py=-.5,brow=1.,mo=.0 if t<GRIN-20 else .8,m=.4 if t<GRIN-20 else 1.,happy=1. if t>=GRIN else 0.)
    R.shd(c,1326,901,34);R.nino(c,dict(at=(1326.,900.),yaw=.6,nod=-.5,duck=1.4*st,hop=jn(GRIN),hl=(-30.,-52.) if t<GRIN else (-40.,-120.),hr=(30.,-52.) if t<GRIN else (40.,-120.),bl=1 if t<GRIN else -1,br=-1 if t<GRIN else 1,**ks),t)
    R.shd(c,1446,905,34);R.bo(c,dict(at=(1446.,904.),yaw=.6,nod=-.5,duck=1.*st,hop=jn(GRIN+3),hl=(-44.,-58.) if t<GRIN else (-40.,-104.),hr=(44.,-58.) if t<GRIN else (40.,-104.),bl=1 if t<GRIN else -1,br=-1 if t<GRIN else 1,**ks),t);R.can(c,1548.,930.,9.);R.pots(c,1)
CTX=1240.
def evening(c,t):
    """nobody has gone in"""
    R.pots(c,0);R.bins(c,0,860,850);R.bins(c,2,1080,850);R.bins(c,1,970,905);G=R.R_(c)
    gone=t>=ALLRUN;ux=lambda x0,d,v=31.:x0 if t<ALLRUN+d else x0+v*(t-ALLRUN-d)
    ph=(t-Y1)*.55;lk=t>=GONE and not gone
    # passing it to and fro
    if t<KIK: a=((t-Y1)/14.)%2;cx_=lerp(556,706,a if a<1 else 2-a);cy_=938
    elif t<TOKS[0]: u=(t-KIK)/float(TOKS[0]-KIK);cx_=lerp(800,1722,u);cy_=938-230*4*u*(1-u)*.8-68*u
    else:
        i=max(j for j,f in enumerate(TOKS) if f<=t);f0=TOKS[i];f1=TOKS[i+1] if i+1<len(TOKS) else TOKS[-1]+5;u=clamp((t-f0)/float(f1-f0));cx_=lerp(1722+i*62,1722+(i+1)*62,u);cy_=lerp(870+i*46,870+(i+1)*46,u)-46*4*u*(1-u)
    kn=0. if t<KIK else clamp((t-KIK)/5.)
    xs=dict(nino=ux(500.,2),opa=ux(752.+40*kn,6,27.),bo=ux(BOX,0));run=lambda w,d:t>=ALLRUN+d
    B_=dict(face=1,yaw=.5) if lk or gone else dict(face=-1,yaw=.5)
    if xs['bo']<2300:
        p2=(t-ALLRUN)*1.1;fl,fr=feet_run(p2,16.,10.) if gone else ((-13.,0.,0.),(13.,0.,0.));dv=Ch((0,0.,1,'hold'),(KIK+4,1.,5,'pop'),(GONE+4,0.,6,'soft'))(t);c.save()
        yb=905+max(0,xs['bo']-1650)*.55;R.shd(c,xs['bo'],yb+1,32);R.bo(c,dict(at=(xs['bo'],yb),hl=(-44.,-58.-46*dv),hr=(44.,-58.-46*dv),hop=26*dv+(4*abs(sin(p2)) if gone else 0),fl=fl,fr=fr,px=.8,py=.5 if lk else 0.,brow=.9 if lk else 0.,**B_),t);c.restore()
    if not gone or xs['opa']<2300:
        p2=(t-ALLRUN)*.9;g_=run('opa',6);fl,fr=feet_run(p2,24.,12.) if g_ else ((-16.,0.,0.),(18.+30*kn*(1-clamp((t-KIK-6)/6.)),-26.*kn*(1-clamp((t-KIK-6)/6.)),-.5*kn*(1-clamp((t-KIK-6)/6.))));yb=932+max(0,xs['opa']-1650)*.55;R.shd(c,xs['opa'],yb+1,34);jg=3*abs(sin(ph)) if t<KIK else 0.
        R.opa(c,dict(at=(xs['opa'],yb),face=1 if t>=KIK-6 else -1,yaw=.5,cap=0.,roll=1.,fl=fl,fr=fr,hop=jg+(5*abs(sin(p2)) if g_ else 0.),hl=(-46.,-128.),hr=(46.,-126.),px=.8,py=.4 if lk else .1,brow=.9 if lk else .3,happy=1. if t<KIK or g_ else 0.),t)
    if xs['nino']<2300:
        p2=(t-ALLRUN)*1.1;g_=run('nino',2);fl,fr=feet_run(p2,18.,11.) if g_ else ((-13.,0.,0.),(13.,0.,0.));yb=948+max(0,xs['nino']-1650)*.55;R.shd(c,xs['nino'],yb+1,32);jg=3*abs(sin(ph+1.)) if t<KIK else 0.
        R.nino(c,dict(at=(xs['nino'],yb),yaw=.5,fl=fl,fr=fr,lean=.3 if g_ else .05,hop=jg+(5*abs(sin(p2)) if g_ else 0.),hl=(-34.,-66.),hr=(34.,-66.),px=.8,py=.5 if lk else .2,brow=1. if lk else .3,mo=.5 if lk else (.8 if g_ else 0.),m=0. if lk else 1.,happy=1. if t<KIK or g_ else 0.),t)
    if t<TOKS[-1]+4: R.can(c,cx_,cy_,cx_/13.)
    # and then it's quiet, and it's somebody's street again
    if t<CATW: R.cat(c,1240,840,t,look=.8 if t>=KIK else 0.)
    else:
        u=sm(CATW,SITC,t);x=1240.;y=lerp(840,892,u);R.cat(c,x,y,t,wash=1. if t>=SITC+4 else 0.,look=.8 if t<SITC else 0.)
    R.ln(c,[(338,838),(352,712)],9);R.ln(c,[(338,838),(352,712)],4.6,'#A9693E');c.save();c.translate(480,GYB);Gb=R.R_(c);Gb.group([(blob([(-36,10,0),(-36,-12),(0,-24),(34,-12),(52,8,0),(20,6),(-10,8)]),'#8C8A72')]);c.restore()
    R.pots(c,1)
GYB=R.GY0-36
def iris(o,x,y,r): Mk=np.zeros((H,W),np.uint8);cv2.circle(Mk,(int(x*8),int(y*8)),int(max(0,r)*8),255,-1,cv2.LINE_AA,3);return cv2.multiply(o,cv2.merge([Mk]*3),scale=1/255.)
def frame(t,quick=False):
    if t>=DARK: return np.zeros((H,W,3),np.uint8)
    for a,b in((C1,R1),(F1,R2),(H1,R3),(J1,N1),(Q1,R4),(U1,W1),(X1,Y1)):
        if a<=t<b: import ex1b;return ex1b.epicf(t)
    return realf(t)
if __name__=='__main__':
    import ex1 as _s;frame=_s.frame
    if sys.argv[1]=='render': write(T_+f'ex_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/ex1.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/ex1.jpg',frame,[int(x) for x in sys.argv[1:]],860,3)
