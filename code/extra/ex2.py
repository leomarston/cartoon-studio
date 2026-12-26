"""ex2.py: Extra Time 2, "Quiet, Please". The biggest match there ever was, and nobody may make a sound.
python3 ex2.py 10 40 .. -> /tmp/ex2.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/extra']
from ex2_set import *
T_='/home/claude/test/'
# --- R: the room, E: what it is really
A=0;ROLL=18;CLAP=44;SNRT=48;SHH=60;EYE=84
C=96;LUP=112;D=138;OUT0=168;OUT1=196
E1=206;FT=250;R1=272;CRK=292;FRZ=296;STOPS=300
F1=324;CR1=330;LIDT=344;LIDC=360;R2=368;GOON=376
G1=396;BL1,BL2,BL3=412,430,448;HAIRC=434;R3=462
H1=486;KICK=506;L1=516;MITT=534;TIP=544
M1=552;HITV=562;WOB=564;N1=586;DIVE=602;CATCH=636
O1=644;FLOW=656;DROPF=668;P1=680;P2=704;PLIP=722
Q1=728;SIL=732;SLIDE=744;OEYE=764;S1=780;UPR=796;ROAR=822
T1=846;LOOKK=856;LOOKS=884;LOOKF=900
U1=918;BURST=934;TEARK=952;V1=970;FLIP=978;JUG1=990;JUG2=1002;HEEL=1014;SHOT=1028
W1=1040;NET=1058;LITE=1072;X1=1106;FING=1114;SITD=1134;PAPB=1150
Y1=1166;DOORO=1184;DOORC=1206;Z1=1214;YELL=1226;GRIN=1262
AA=1284;TOE1=1296;TOE2=1308;CATL=1322;IRIS=1350;DARK=1364;END=1376
def CUT(t,v): return (t-1,v,1,'hold')
_BM={}
def room_(s):
    if s not in _BM:
        S=skia.Surface(int(2700*s),int(1500*s));c=S.getCanvas();c.scale(s,s);c.translate(300,200);room(c);_BM[s]=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
    return _BM[s]
def layer(f,m): S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.setMatrix(m);f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over_(o,a): al=a[...,3];ia=255-al;return cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),a[...,:3])
def iris(o,x,y,r): Mk=np.zeros((H,W),np.uint8);cv2.circle(Mk,(int(x*8),int(y*8)),int(max(0,r)*8),255,-1,cv2.LINE_AA,3);return cv2.multiply(o,cv2.merge([Mk]*3),scale=1/255.)
def bg(k,cx,cy,sk=(0,0)): s=1.2 if k<1.5 else 2.2;M=np.float32([[k/s,0,960-(cx+300)*k+sk[0]],[0,k/s,540-(cy+200)*k+sk[1]]]);return cv2.warpAffine(room_(s),M,(W,H),flags=cv2.INTER_AREA if k/s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
# ================================================================== the room
RCAM=Ch((0,(1.0,960.,560.),1,'hold'),(ROLL-6,(1.5,640.,700.),20,'soft'),CUT(CLAP-6,(1.7,1420.,760.)),(SNRT,(1.7,1160.,730.),5,'snap'),(SHH,(1.35,1000.,720.),10,'soft'),CUT(EYE,(2.6,300.,800.)),(EYE+2,(9.,322.,764.),10,'fall'),
    CUT(R1,(1.7,560.,800.)),(FRZ+2,(1.55,780.,740.),16,'soft'),CUT(STOPS,(3.0,1015.,650.)),CUT(R2,(1.5,800.,740.)),CUT(R3,(1.6,700.,640.)),CUT(M1,(1.7,1480.,760.)),(HITV-2,(2.0,1300.,680.),6,'snap'),
    CUT(O1,(1.9,1290.,790.)),(FLOW,(2.0,1200.,700.),14,'soft'),CUT(P1,(1.9,1130.,640.)),CUT(Q1,(3.0,1015.,650.)),(SLIDE,(2.7,1015.,690.),12,'soft'),CUT(OEYE,(6.5,1012.,650.)),
    CUT(T1,(1.7,1110.,750.)),CUT(LOOKK,(1.9,1230.,790.)),CUT(LOOKS,(2.3,1040.,690.)),(LOOKF,(2.0,1080.,790.),8,'soft'),CUT(V1,(1.55,1080.,740.)),(SHOT-4,(1.4,1200.,720.),8,'soft'),CUT(X1,(2.2,1030.,680.)),(SITD-4,(1.6,1050.,720.),12,'soft'),CUT(Y1,(1.35,1560.,680.)),CUT(Z1,(1.9,420.,440.)),CUT(GRIN,(3.2,1012.,690.)),CUT(AA,(4.2,1046.,852.)))
SOCK0=(306.,889.)
def snore(t): return .5-.5*cos((t%36)*2*pi/36.)
def opa_(c,t,**k):
    """asleep, mostly"""
    q=dict(at=(CHX,846.),sit=1.,yaw=.1,fl=(14.,0.,0.),fr=(38.,0.,0.),hl=(-4.,-108.),hr=(26.,-108.),cap=0,lid=1.,duck=-.03*snore(t));q.update(k);return R.opa(c,q,t)
def scene(c,t,op=None,pap=None,vs=None,cat_=(1400,868,{}),folk=(),sk_=None,front=None):
    rain(c,t);pend(c,t);R.shd(c,0,0,1);chair(c);op!='no' and opa_(c,t,**(op or {}));chair(c,True)
    pap!='no' and paper(c,*(pap if pap else (CHX+2,622-6*snore(t),1.5*sin(t*.17),1.,1.+.12*snore(t))))
    vs!='no' and vase(c,*(vs if vs else (VX,688.)));basket(c,BKX,908,0.)
    L=[]
    cat_ and L.append((cat_[1],lambda:R.cat(c,cat_[0],cat_[1],t,**cat_[2])))
    for w,q in folk: L.append((q['at'][1]+(1 if w=='bo' else 0),lambda w=w,q=q:(R.shd(c,q['at'][0],q['at'][1]+1,34),getattr(R,w)(c,q,t))))
    sk_ and L.append((sk_[1]+18,lambda:((sk_[1]>=885 or 1) and R.shd(c,sk_[0],907,20,5,.2 if sk_[1]<870 else .28),sock(c,*sk_))))
    for _,f in sorted(L,key=lambda v:v[0]): f()
    front and front(c)
BO0=dict(at=(1590.,905.),face=-1,hl=(-44.,-58.),hr=(44.,-58.),bl=-1,br=1)
def boq(**k): q=dict(BO0);q.update(k);return q
def tipt(ph,st=22.,lf=16.):
    a,b=sin(ph),cos(ph);return (-13.+st*a,-4-lf*max(0,b),.55),(13.-st*a,-4-lf*max(0,-b),.55)
def roomf(t):
    k,cx,cy=RCAM(t);s=[0.,0.]
    for f,a in((SNRT,6),(CRK,5),(HITV,4),(DOORC,3)):
        if f<=t<f+7: e=a*math.exp(-(t-f)/2.);s[1]+=e*(1 if (t-f)%2==0 else -1)*k*.6
    o=bg(k,cx,cy,s);m=skia.Matrix();m.setAll(k,0,960-cx*k+s[0],0,k,540-cy*k+s[1],0,0,1)
    def g(c):
        sn=dict();N0=dict(at=(240.,905.),yaw=.45,px=.6,nod=.12*sin(t*.12))
        if t<C:
            if t<ROLL+10: nq=dict(N0,hl=(16+3*sin(t*1.2),-62.),hr=(34-3*sin(t*1.2),-60.),bl=1,br=-1,py=.6,m=.6);sk_=(268+2*sin(t*1.2),846.,t*.3,.9)
            else: u=clamp((t-ROLL-10)/8.);nq=dict(N0,py=.4,m=.8,ang=.0 if t<EYE else .8);sk_=(lerp(268,306,u),lerp(846,889,u*u)-10*abs(sin(u*pi*2))*(u>.6),t*.3 if u<1 else 8.)
            h=44.;q=boq(m=.8,happy=1.)
            if CLAP-4<=t<CLAP+4: v=abs(t-CLAP)/4.;q=boq(hl=(-14-30*v,-76.),hr=(14+30*v,-76.),m=1.,happy=1.)
            elif t>=CLAP+4: q=boq(brow=1.2,mo=.4,px=.8,py=-.2,hl=(-40.,-84.),hr=(40.,-84.))
            if t>=SHH: q=boq(hl=(-14.,-92.),hr=(14.,-92.),brow=1.,px=.6,m=-.3)
            ex_={};pp=None
            if SNRT<=t<SNRT+14: d=t-SNRT;ex_=dict(nod=-.8*math.exp(-d/5.),mo=.8*math.exp(-d/4.));pp=(CHX+2,622-34*math.exp(-d/4.),5*sin(d*1.3)*math.exp(-d/6.),1.,1.)
            if t>=SNRT+2: nq.update(brow=1.,px=.9,py=-.2,m=-.2,ang=0.)
            if t>=SHH: nq.update(hl=(-30.,-52.),hr=(24.,-122.),br=1,brow=.4,ang=.4)
            if t>=EYE: nq.update(hl=(-30.,-52.),hr=(30.,-52.),br=-1,ang=1.,brow=-.2,px=.9,py=0.)
            scene(c,t,op=ex_,pap=pp,folk=(('nino',nq),('bo',q)),sk_=sk_)
        elif t<F1: # on her toes
            ph=(t-R1)*.42;mv=t<FRZ;x=lerp(420,612,clamp((t-R1)/float(CRK-R1)));fl,fr=tipt(ph) if mv else ((-24.,-34.,.7),(14.,-2.,.5))
            nq=dict(at=(x,905.),yaw=.5,fl=fl,fr=fr,hop=4.,lean=.12 if mv else -.12,ang=.5 if mv else 0.,brow=0. if mv else 1.4,px=.8 if mv else .9,py=.5 if mv else -.2,m=-.1,hl=(-44.,-92.) if mv else (-54.,-112.),hr=(44.,-92.) if mv else (56.,-108.),bl=-1,br=1,mo=0. if mv else .5)
            st=t>=STOPS;scene(c,t,op=dict(duck=0.,nod=.0) if st else None,pap=(CHX+2,619.,0.,1.,1.06) if st else None,folk=(('nino',nq),('bo',boq(hl=(-14.,-92.),hr=(14.,-92.),brow=1.3,px=.8,mo=.3))),sk_=(x+46+(0 if mv else 4),889.,x/19.))
            if CRK<=t<CRK+9: [R.ln(c,[(x+30+a*(1+.1*(t-CRK)),908-b*.4),(x+30+a*1.7*(1+.1*(t-CRK)),908-b)],4,'#FFF6E4') for a,b in((-34,18),(-14,30),(12,30),(34,18))]
        elif t<G1:
            ph=(t-R2)*.42;go_=t>=GOON;x=612+(max(0,t-GOON)*5.);fl,fr=tipt(ph) if go_ else ((-24.,-34.,.7),(14.,-2.,.5));nq=dict(at=(x,905.),yaw=.5,fl=fl,fr=fr,hop=4.,lean=.1,ang=.5*go_,brow=0. if go_ else .9,px=.8,py=.4,m=.3 if go_ else -.2,hl=(-46.,-96.),hr=(46.,-96.),bl=-1,br=1);scene(c,t,folk=(('nino',nq),('bo',boq(hl=(-26.,-74.),hr=(26.,-74.),brow=.6,m=.3))),sk_=(x+46,889.,x/19.))
        elif t<H1:
            ph=(t-R3)*.42;x=700+(t-R3)*5.6;fl,fr=tipt(ph);nq=dict(at=(x,905.),yaw=.5,fl=fl,fr=fr,hop=4.,lean=.1,ang=.5,px=.4,py=-.9,brow=.5,m=-.1,hl=(-46.,-96.),hr=(46.,-96.),bl=-1,br=1);scene(c,t,folk=(('nino',nq),('bo',boq())),sk_=(x+46,889.,x/19.))
        elif t<N1:
            d=t-M1;u=clamp(d/float(HITV-M1));p=(lerp(1560,VX+24,u),lerp(842,668,u)-70*sin(pi*u));
            if t>=HITV: v=clamp((t-HITV)/9.);p=(lerp(VX+24,VX+84,v),lerp(668,889,v*v))
            w=t-HITV;a=0. if w<0 else -(9*sin(w*.8)*(1+.07*w)+.55*w)
            nq=dict(at=(1290.,922.),yaw=.3,brow=1.4,mo=.8,m=-.6,px=.3,py=-1.,hl=(-50.,-150.),hr=(50.,-150.),bl=-1,br=1,nod=-.8);bq=boq(at=(1560.,905.),brow=1.4,mo=.8,m=-.6,px=.9,py=-.7,hl=(-44.,-120.),hr=(44.,-120.),nod=-.5)
            scene(c,t,vs=(VX-(.5*max(0,w)),688.,a),folk=(('nino',nq),('bo',bq)),sk_=(p[0],p[1],-t*.4))
            HITV<=t<HITV+4 and [R.ln(c,[polar((VX+20,650),a_,30+6*w),polar((VX+20,650),a_,48+9*w)],4,'#FFF6E4') for a_ in(-1.2,-.5,.2)]
        elif t<P1: # got it
            d=t-O1;fx,fy=VX+30,862;u=clamp((t-FLOW)/12.);
            def fr_(c):
                R.lying(c,'nino',1150.,906.,1,t);R.lying(c,'bo',1390.,906.,-1,t)
                vase(c,1272.,872.+1.2*sin(t*.9),3*sin(t*.4),t<FLOW);G=R.R_(c,3.)
                for sg in(-1,1): G.group([(blob([(1272+sg*(34 if sg>0 else 30),(852 if sg>0 else 862)),(1272+sg*16,868),(1272+sg*14,886),(1272+sg*(44 if sg>0 else 30),(900 if sg>0 else 894)),(1272+sg*(56 if sg>0 else 38),(872 if sg>0 else 877))]),'#E0584F' if sg>0 else '#F0B488')],[(ell(1272+sg*(34+(i%2)*10),866+i*9,3,3),'#FFF0DC') for i in range(3)] if sg>0 else [])
                if t>=FLOW: # one of the flowers has had a shock; and a drop goes with it
                    x,y=lerp(1276,1150,u),lerp(780,560,u)-40*sin(pi*u);c.save();c.translate(x,y);c.rotate(-t*14);[F(c,ell(cos(k_*1.257)*8,sin(k_*1.257)*8,7,7),'#F6CC5C') for k_ in range(5)];F(c,ell(0,0,5,5),'#FFF6E4');c.restore();x,y=lerp(1268,1080,u),lerp(790,540,u)-60*sin(pi*u);p=blob([(x,y-10,0),(x+6,y+1),(x,y+7),(x-6,y+1)]);F(c,p,'#9CCBE0');R.eg(c,p,2.4)
            scene(c,t,vs='no',cat_=None,sk_=(1330.,889.,2.),front=fr_)
        elif t<Q1: # a drop, on its way
            u=clamp((t-P1)/float(PLIP-P1));x,y=lerp(1230,CHX+2,u),lerp(500,602,u*u)-70*sin(pi*u*.9)
            def fr_(c):
                if t<PLIP: p=blob([(x,y-10,0),(x+6,y+1),(x,y+7),(x-6,y+1)]);F(c,p,'#9CCBE0');R.eg(c,p,2.4)
                else: v=t-PLIP;[F(c,ell(CHX+2+sg*(4+3*v),598-7*v+1.3*v*v,3.4,3.4),'#9CCBE0') for sg in(-1,1)]
            scene(c,t,vs='no',cat_=None,sk_=None,front=fr_)
        elif t<S1:
            sl=EASE['fall'](clamp((t-SLIDE)/11.));oy=EASE['snap'](clamp((t-OEYE-4)/4.));pq=(CHX+2+26*sl,619+190*sl,lerp(0,24,sl),1.,1.06) if t<SLIDE+11 else 'no'
            R_q=dict(duck=0.,lid=lerp(1.,.35,oy),px=.5,py=.3,brow=.3*oy);scene(c,t,op=R_q,pap=pq,vs='no',cat_=None)
        elif t<V1:
            L_=t<LOOKS
            def fr_(c):
                R.lying(c,'nino',1150.,906.,1,t);R.lying(c,'bo',1390.,906.,-1,t);vase(c,1272.,872.+1.2*sin(t*1.6),3*sin(t*1.3),False);G=R.R_(c,3.)
                for sg in(-1,1): G.group([(blob([(1272+sg*(34 if sg>0 else 30),(852 if sg>0 else 862)),(1272+sg*16,868),(1272+sg*14,886),(1272+sg*(44 if sg>0 else 30),(900 if sg>0 else 894)),(1272+sg*(56 if sg>0 else 38),(872 if sg>0 else 877))]),'#E0584F' if sg>0 else '#F0B488')],[(ell(1272+sg*(34+(i%2)*10),866+i*9,3,3),'#FFF0DC') for i in range(3)] if sg>0 else [])
                sock(c,1096.,889.,2.);R.shd(c,1096.,907,20,5,.28)
            lk=(.9,.8) if t<LOOKF else (.5,1.2);scene(c,t,op=dict(duck=0.,lid=.28 if t<LOOKF else .1,px=lk[0],py=lk[1],yaw=.6 if t<LOOKF else .3,brow=-.1 if t<LOOKF else .6,nod=.5 if t<LOOKF else 1.,ang=.4 if t<LOOKF else 0.),pap='no',vs='no',cat_=None,front=fr_)
        elif t<W1: # he hasn't forgotten anything
            x0=1040.;P_1=[(FLIP,1096.,889.),(JUG1,1110.,770.),(JUG1+6,1112.,650.),(JUG2,1104.,756.),(JUG2+6,1070.,560.),(HEEL,1040.,640.),(SHOT-5,1130.,680.),(SHOT,1124.,850.)]
            if t<FLIP: sp_=(1096.,889.,2.)
            elif t<SHOT:
                for (a,x1,y1),(b,x2,y2) in zip(P_1,P_1[1:]):
                    if t<b: u=(t-a)/float(b-a);up_=y2<y1;sp_=(lerp(x1,x2,u),lerp(y1,y2,(1-(1-u)**2) if up_ else u*u),t*.4);break
            else: u=(t-SHOT)/12.;sp_=(lerp(1124,1700,u),lerp(850,860,u)-90*sin(pi*min(1,u)),t*.9,1.,1.25)
            st=EASE['pop'](clamp((t-V1)/7.));kr=max([0.]+[1-abs(t-f)/5. for f in(FLIP+1,JUG1,JUG2) if abs(t-f)<5]);hl_=max([0.]+[1-abs(t-f)/5. for f in(HEEL,) if abs(t-f)<5]);sh_=clamp((t-SHOT+5)/5.) if t>=SHOT-5 else 0.
            fr=(26+34*kr,-50*kr,-.5*kr) if t<HEEL-5 else (18-50*hl_,-60*hl_,.9*hl_) if t<SHOT-5 else (lerp(-30,70,sh_),lerp(-30,-34,sh_),lerp(.6,-.5,sh_))
            oq=dict(at=(x0,880.),sit=1.-st,yaw=.6,cap=0,lid=.15,px=.9,py=.5 if sp_[1]>700 else -.4,brow=.3,m=.6,fl=(-16.,0.,0.),fr=fr,hl=(-52.-10*kr,-130.),hr=(62.+10*kr,-134.),bl=-1,br=1,lean=.06)
            def fr_(c):
                R.shd(c,x0,884,46);R.opa(c,oq,t);R.lying(c,'nino',1210.,930.,-1,t) if 0 else None
                for w,x in(('nino',1330.),('bo',1440.)): R.shd(c,x,935,34);getattr(R,w)(c,dict(at=(x,934.),face=-1,yaw=.5,brow=1.4,mo=.7,px=.8,py=-.2,hl=(-22.,-74.),hr=(22.,-74.),**(dict() if w=='nino' else dict())),t)
                R.shd(c,sp_[0],908,20,5,.2);sock(c,*sp_)
            scene(c,t,op='no',pap='no',cat_=None,front=fr_)
        elif t<Y1:
            st=EASE['soft'](clamp((t-SITD)/10.));pp=EASE['pop'](clamp((t-PAPB)/8.));f_=FING<=t<SITD;x_=lerp(1040.,CHX,st)
            if st<.98:
                def fr_(c): R.shd(c,x_,884,46);R.opa(c,dict(at=(x_,lerp(880.,850.,st)),sit=st,yaw=.45,cap=0,lid=.1,px=.8,py=.2,brow=.6,m=.8,hl=(-34.,-120.),hr=(24.,-198.) if f_ else (30.,-120.),br=1 if f_ else -1,fr=(24.,0.,0.),fl=(-14.,0.,0.)),t);[getattr(R,w)(c,dict(at=(x,934.),face=-1,yaw=.5,brow=1.4,mo=.0,m=1.,px=.8,py=-.2,happy=1. if t>FING+8 else 0.,hl=(-24.,-92.),hr=(24.,-92.)),t) for w,x in(('nino',1330.),('bo',1440.))]
                scene(c,t,op='no',pap='no',cat_=None,front=fr_)
            else: scene(c,t,op=dict(lid=1. if t>=PAPB else .4,duck=0.),pap=(CHX+2,lerp(780,622,pp),lerp(-20,0,pp),lerp(.6,1.,pp),1.) if t>=PAPB else 'no',cat_=None,folk=tuple((w,dict(at=(x,934.),face=-1,yaw=.5,brow=1.,m=1.,px=.8,hl=(-24.,-92.),hr=(24.,-92.))) for w,x in(('nino',1330.),('bo',1440.))))
        elif t<Z1: # out. quick. on tiptoe
            op_=EASE['soft'](clamp((t-DOORO)/6.))*(1-EASE['soft'](clamp((t-DOORC+5)/5.)))
            if op_>.02: F(c,rrect(1906,196,218,544,0),'#7D98A0');[R.ln(c,[(1912+a,200+((b+t*26)%540)),(1906+a,234+((b+t*26)%540))],2.6,'#DCEBEC',.8) for a,b in((20,40),(60,300),(110,130),(150,420),(190,220),(90,480))];q=poly([(1906,192),(1906+224*(1-op_*.8),192-26*op_),(1906+224*(1-op_*.8),746+40*op_),(1906,740)]);F(c,q,'#8FB3A0');R.eg(c,q,3.4)
            fo=[]
            for i,(w,xa) in enumerate((('nino',1500.),('bo',1390.))):
                u=clamp((t-Y1-i*3)/float(DOORC-6-Y1-i*2));x=lerp(xa,2030.,u);ph=(t-Y1)*.9+i;fl,fr=tipt(ph,18.,12.)
                if u<1: fo.append((w,dict(at=(x,lerp(934.,790.,u)),yaw=.6,fl=fl,fr=fr,hop=3.,lean=.15,m=1.,brow=.8,px=.8,hl=(-14.,-96.) if w=='bo' else (-10.,-122.),hr=(14.,-96.) if w=='bo' else (12.,-122.),bl=-1,br=1,fat=1.,red=.35)))
            scene(c,t,cat_=None,folk=fo)
        elif t<GRIN: # out there
            c.save();c.clipRect(skia.Rect.MakeXYWH(170,170,290,340))
            for i,(w,x) in enumerate((('nino',270.),('bo',370.))):
                u=EASE['pop'](clamp((t-Z1-i*2)/7.));y_=t>=YELL;h=70*abs(sin((t-YELL)*.33+i*1.1)) if y_ else 0.;c.save();c.translate(x,560+90*(1-u)-h*.8);c.scale(1.45,1.45);getattr(R,w)(c,dict(at=(0.,0.),yaw=.1,mo=1.2 if y_ else 0.,m=1. if y_ else .4,happy=1. if y_ else 0.,brow=.8,fat=0. if y_ else 1.,red=0. if y_ else .5,hl=(-50.,-150.) if y_ else (-30.,-60.),hr=(50.,-150.) if y_ else (30.,-60.),bl=-1,br=1,snot=0.),t);c.restore()
            c.restore();scene(c,t,cat_=None)
        elif t<AA: # does he know?
            w=clamp((t-GRIN-4)/8.);scene(c,t,op=dict(duck=0.,m=1.,yaw=.1,lid=1.,happy=0.),pap=(CHX+2,622-10*EASE['pop'](w),-3*w,1.,1.),cat_=None)
            wv=EASE['pop'](w);[R.crv(c,[(1010+sg*18,660),(1010+sg*30,654-6*wv),(1010+sg*37,644-12*wv)],4,'#FFFDF4') for sg in(-1,1)]
        else: feet(c,t)
    o=over_(o,layer(g,m))
    if t<10: o=iris(o,960,560,1300*sm(0,10,t)**1.3+2)
    if t>=IRIS: X=(1010-cx)*k+960;Y=(846-cy)*k+540;r=Ch((IRIS,1300.,1,'hold'),(IRIS+6,170.,7,'soft'),(DARK-4,0.,4,'fall'))(t);o=iris(o,X,Y,r)
    return o
def feet(c,t):
    """whose were they, by the way?"""
    chair(c);chair(c,True);y=896.;G=R.R_(c,2.6);wg=TOE1<=t<TOE1+9 or TOE2<=t<CATL
    for i,x in enumerate((966.,1066.)):
        G.group([(blob([(x-17,740,0),(x+17,740,0),(x+15,y-46,0),(x-15,y-46,0)]),'#8C6A5E')],[(blob([(x+6,730,0),(x+6,y-40,0),(x+30,y-40,0),(x+30,730,0)]),'#6F5148')])
        if i==0: # nothing on
            G.group([(blob([(x-11,y-50,0),(x+11,y-50,0),(x+13,y-22),(x+24,y-10),(x+58,y-8),(x+60,y+2),(x+50,y+6,0),(x-10,y+6,0),(x-17,y-6)]),'#F2BE9A')]+[(ell(x+62+(0 if j else 2)-j*1.,y-9+j*0-(10*abs(sin(t*.9+j*.9)) if wg else 0)-(4 if j==0 else 0),8.5-j*1.2,8.5-j*1.2),'#F2BE9A') for j in range(1)],[(ell(x+20,y+8,50,7),'#DB9A7C')])
            for j in range(4): a=7*abs(sin(t*.8+j*.8)) if wg else 0.;G.group([(ell(x+47-j*10,y-13-j*1.6-a,7.2-j*.5,7.6-j*.5),'#F2BE9A')],lw=2.2)
        else:
            G.group([(blob([(x-12,y-50,0),(x+12,y-50,0),(x+14,y-22),(x+22,y-14),(x-8,y-6,0),(x-15,y-16)]),SOCK)],[(tube([(x-30,y-42+j*13),(x,y-40+j*13),(x+30,y-42+j*13)],[3,3,3]),SOCKD) for j in range(3)]);G.group([(blob([(x-18,y-20,0),(x-18,y+6,0),(x+62,y+6,0),(x+64,y-4),(x+42,y-20),(x+14,y-24),(x+2,y-14)]),'#7A5A86')],[(rrect(x-30,y,110,12,0),'#54395F')])
    if t>=CATL-8:
        u=EASE['soft'](clamp((t-CATL+8)/16.));R.cat(c,lerp(900,1016,u),lerp(908,904,u),t,look=.4 if u<1 else 0.,s=.8)
# ================================================================== and what it is really
def np_(c,t,lit=.5,**k): return npitch(c,t=t,lit=lit,**k)
def tip_body(ph,x,y,s=1.):
    """a giant on his toes. like a ballet, but with studs"""
    a=sin(ph);up=-abs(cos(ph))*18*s;py=y+up;J={}
    for k,sg in(('r',1),('l',-1)):
        v=a*sg;lift=max(0,cos(ph)*sg);fx=x+v*135*s;fy=y+300*s-lift*110*s;kx=(x+fx)/2+(70+60*lift)*s;ky=(py+fy)/2-(10+70*lift)*s;J['p'+k]=(x+10*sg*s,py,(36 if k=='r' else 31)*s);J['k'+k]=(kx,ky,(28 if k=='r' else 24)*s);J['f'+k]=(fx,fy,(18 if k=='r' else 15)*s);J['t'+k]=.95+.25*lift;J['sf'+k]=(1.1 if k=='r' else .96)*s
    sx,sy=x+36*s,py-196*s
    for k,sg in(('r',1),('l',-1)): S=(sx+(28 if k=='r' else -34)*s,sy+(12*s if k=='r' else 0));e=(S[0]+(70 if k=='r' else 34)*s,S[1]+70*s);h=(e[0]+(34+6*sin(ph*2))*s,e[1]-78*s);J['s'+k]=(*S,(25 if k=='r' else 21)*s);J['e'+k]=(*e,(19 if k=='r' else 16)*s);J['h'+k]=(*h,(16 if k=='r' else 13)*s);J['a'+k]=1.2;J['op'+k]=True
    J['neck']=20*s;J['head']=dict(at=(sx+34*s,sy-90*s),s=.96*s,yaw=.6,m='shut',ang=.35,brow=.6,sweat=.5+.5*sin(ph*.5),wind=(-.5,.0));return J
def pendul(c,x,y0,a,s,t):
    """tick"""
    c.save();c.translate(x,y0);c.rotate(a);c.scale(s,s);G=P_(c,9.);G.group([(rrect(-16,-400,32,1300,0),'#C98A2E')],[(rrect(2,-400,20,1300,0),'#7A4A1E')]);G.group([(blob([(-230,980),(-170,880),(0,846),(170,880),(230,980),(150,1080),(0,1150),(-150,1080)]),'#F0C24A')],[(blob([(20,800,0),(60,960),(20,1200,0),(300,1200,0),(300,800,0)]),'#A86A24'),(ell(-90,940,60,34,.5),'#FFF1C4')]);c.restore()
def tower(c,x,y,a,s=1.,t=0):
    """crystal. since for ever"""
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=P_(c,8.);A_,B_,C_='#6FC3F0','#2F6FB8','#D6F4FF'
    for dx,h,cl in((-90,-820,'#FF7E8A'),(10,-900,'#FFC24A'),(110,-800,'#E0423C')): G.group([(blob([(dx*.3-12,-520,0),(dx*.8-10,-700),(dx-8,h,0),(dx+8,h,0),(dx*.8+10,-700),(dx*.3+12,-520,0)]),'#3E9A6A')]);G.group([(blob([(dx+cos(k*1.257)*52,h+sin(k*1.257)*52),(dx+cos(k*1.257+.5)*84,h+sin(k*1.257+.5)*84),(dx+cos(k*1.257+1.)*52,h+sin(k*1.257+1.)*52),(dx,h)]),cl) for k in range(5)]+[(ell(dx,h,34,34),'#FFF1C4')])
    G.group([(poly([(-70,-540),(-44,-420),(-190,-250),(-150,-40),(-90,0),(90,0),(150,-40),(190,-250),(44,-420),(70,-540)]),A_)],[(poly([(20,-560),(0,-420),(60,-250),(30,20),(260,20),(260,-560)]),B_),(poly([(-190,-250),(-90,-300),(-60,-60),(-150,-40)]),C_),(poly([(-300,-230),(300,-230),(300,-190),(-300,-190)]),'#FFFDF4')]);[ln(c,[(a_,b_),(a2,b2)],4,'#FFFDF4',.7) for a_,b_,a2,b2 in((-44,-420,-90,-300),(44,-420,60,-250),(-90,-300,60,-250),(60,-250,90,0),(-60,-60,60,-250))];c.restore()
def epicf(t):
    if t<E1:
        if t<LUP+0:   # the wind smells of soup
            d=t-C
            def f(c): F(c,rrect(-300,-300,2600,1700,0),'#33257A');[F(c,ell(960,540,r*1.5,r),cl) for r,cl in((760,'#3F2F8E'),(520,'#4E3A9A'),(300,'#6A52B4'))];stars(c,40,3,t);head(c,'nino',dict(at=(960,560),s=3.2,yaw=.2,m='shut',ang=.6,wind=(-1.5+.6*sin(t*.35),-.1),eye=1.05),t,9.)
            S,c=surf(f,1.+.004*d,960,540)
        else:         # what everybody is so quiet about
            lit=.62 if t<OUT0 else .62*(1-clamp((t-OUT0)/float(OUT1-OUT0)))+.03;x=Ch((LUP,420.,1,'hold'),(LUP+4,1240.,44,'soft'))(t);k=Ch((LUP,1.25,1,'hold'),(LUP+4,1.0,44,'soft'),(OUT0,.86,24,'soft'))(t);br=sin(t*.17)
            def f(c):
                np_(c,t,lit,cx=1100.,W0=-700,W1=3300);coil(c,[(120,560),(380,330-8*br),(760,300-10*br),(1050,450-6*br),(1420,400-10*br),(1850,270-12*br),(2400,430)],[60,115,135,145,160+3*br,165+3*br,150],t)
                c.save();c.translate(330,640);body(c,'nino',dict(runner(0.25,0,0,.46,.02,dict(m='shut',ang=.5,yaw=.5,wind=(-1.2+.5*br,0)),.1)),t,5.);c.restore();ball(c,440,770,20,.3,lw=4.);dhead(c,1500,730,1.25,t,eye=0.,br=.5+.5*br);u=(t*.055)%1.;[ln(c,[(1000-420*v,730+20*sin(v*5+i)+i*26),(1000-420*v-120,734+20*sin(v*5+i+.6)+i*26)],7*(1-v)+2,'#FFFFFF',.35*(1-v)) for i in range(4) for v in[((t*.05+i*.27)%1.)]]
            S,c=surf(f,k,x,540)
    elif t<R1:
        if t<FT:      # eighty thousand people hear nothing at all
            d=t-E1;ph=d*.19
            def f(c): np_(c,t,.04,cx=960+d*2.,hy=600);coil(c,[(-500,560),(-100,300),(500,240),(1100,330),(1700,260),(2500,420)],[150]*6,t);F(c,ell(860,972,190,18),'#0A2A33',.55);body(c,'nino',tip_body(ph,820,650,1.02),t,6.5);ball(c,1130+30*sin(ph),930,46,d*.06,lw=6.)
            S,c=surf(f,1.04,960,540)
        else:         # like snow
            d=t-FT;y=lerp(330,700,EASE['soft'](clamp(d/12.)));sq=EASE['soft'](clamp((d-11)/5.))
            def f(c):
                F(c,rrect(-200,-200,2400,1500,0),'#23696B');[F(c,poly([(x,1400),(x-30+6*sin(t*.2+x),900-h),(x+30,1400)]),cl) for x,h,cl in[(i*62-60,(i*67)%130,('#2B7F78','#1B5660','#38958A')[i%3]) for i in range(36)]];G=P_(c,11.);G.group([(tube([(700,-300),(780,y-330),(880,y-120)],[120,104,84]),'#F6EFDF')],[(tube([(780,-300),(860,y-330),(940,y-110)],[70,60,50]),'#B9A6B5')]);shoe(c,G,900,y-70,.55*(1-sq*.4),3.3,'#E0423C','#8E2036');[F(c,poly([(x,1400),(x-34+(40 if 800<x<1200 else 0)*sq,960-h+(60 if 800<x<1200 else 0)*sq),(x+34,1400)]),cl) for x,h,cl in[(i*74-60,(i*53)%110,('#38958A','#2B7F78')[i%2]) for i in range(30)]];ball(c,1560,880,150,.4+.02*d,lw=12.)
            S,c=surf(f,1.,960,540)
    elif t<R2:
        if t<LIDT:    # a crack, and it knows where it's going
            u=clamp((t-CR1)/12.);P=[(420,930),(560,880),(640,910),(780,830),(900,850),(1020,760),(1150,770),(1260,690),(1360,700)];n=max(2,int(1+u*(len(P)-1)))
            def f(c):
                np_(c,t,.04,hy=560);dhead(c,1580,690,1.35,t,eye=0.);F(c,ell(380,955,150,18),'#0A2A33',.5);J=tip_body(1.2,360,650,.92);J['head'].update(m='grit',brow=1.2,ang=0.,eye=1.15,pr=.6,sweat=1.);body(c,'nino',J,t,6.5);q=P[:n]
                if t>=CR1: [ln(c,q,w,cl) for w,cl in((30,'#0A2A33'),(12,'#FFC24A'))];[ln(c,[q[i],add(q[i],(60*(1 if i%2 else -1),50))],8,'#0A2A33') for i in range(1,n-1)]
            S,c=surf(f,1.05,900,560,shk(t,((CR1,14),)))
        else:         # don't
            o_=.30*EASE['pop'](clamp((t-LIDT)/5.))*(1-EASE['soft'](clamp((t-LIDC)/6.)))
            S,c=surf(lambda c:(F(c,rrect(-300,-300,2600,1700,0),'#1B0F36'),dhead(c,900,700,2.9,t,eye=o_,look=-.8,fire=o_*2)),1.,960,540)
    elif t<R3:        # tick. tock.
        d=t-G1
        def f(c):
            F(c,rrect(-400,-400,2800,2000,0),'#211858');[F(c,ell(960,560,r*1.7,r),cl) for r,cl in((700,'#2B2068'),(480,'#3A2C80'),(280,'#4E3A9A'))];F(c,blob([(-400,850,0),(960,800),(2400,850,0),(2400,1700,0),(-400,1700,0)]),'#2B7F78');F(c,blob([(-400,980,0),(960,940),(2400,980,0),(2400,1700,0),(-400,1700,0)]),'#23696B')
            for i,(x,f0) in enumerate(((560,BL1),(1060,BL2),(1560,BL3))): i!=1 and pendul(c,x,-360,52*cos((t-f0)*pi/18.+pi/2),.92,t)
            X=Ch((G1,150.,1,'hold'),(BL1-4,560.,9,'soft'),(BL2-6,980.,10,'soft'),(BL3-4,1700.,14,'soft'))(t);lo=EASE['pop'](clamp((t-BL2+5)/6.))*(1-EASE['soft'](clamp((t-BL3+6)/8.)))
            if lo<.5: J=runner(d*.34,X,690,.8,.16,dict(m='grit',ang=.6,wind=(-1.4,0)));body(c,'nino',J,t,6.)
            else: # under it, backwards
                y=860;J=dict(pl=(X,y,28),kl=(X+110,y-60,23),fl=(X+190,y+80,16),tl=.0,pr=(X+10,y+6,32),kr=(X+130,y-40,26),fr=(X+230,y+84,18),tr=.05,sfr=1.,sl=(X-150,y-60,20),el=(X-220,y+30,16),hl=(X-190,y+90,13),sr=(X-140,y-40,24),er=(X-60,y-120,18),hr=(X+10,y-180,15),opr=True,neck=18.,head=dict(at=(X-236,y-74),s=.86,yaw=.4,tilt=-1.05,m='shout',mo=.4,eye=1.15,ang=0.,brow=1.,px=0.,py=-.9,wind=(-.9,.2)));body(c,'nino',J,t,6.)
            ball(c,X+150+20*sin(d*.34),930,38,d*.3,lw=5.);pendul(c,1060,-360,52*cos((t-BL2)*pi/18.+pi/2),1.0,t)
            if t>=HAIRC: v=t-HAIRC;[F(c,blob([(X-300+20*i+v*3,740-30*i+v*(4+i)+0*v,0),(X-280+20*i+v*3,722-30*i+v*(4+i)),(X-256+20*i+v*3,726-30*i+v*(4+i),0)]),'#2C2140') for i in range(3)]
        k=Ch((G1,1.0,1,'hold'),(BL2-3,1.35,6,'snap'),(BL2+8,1.0,10,'soft'))(t);S,c=surf(f,k,lerp(960,1000,(k-1)/.35),lerp(540,720,(k-1)/.35))
    elif t<M1:
        if t<L1:      # with the inside of the foot. very gently. at three hundred an hour
            d=t-H1;w=EASE['soft'](clamp(d/14.));kq=EASE['snap'](clamp((t-KICK+5)/5.))
            def f(c):
                np_(c,t,.04);F(c,ell(900,965,220,20),'#0A2A33',.55);X=900.;fr=(lerp(X+40,X-230,w),lerp(930,800,w)) if t<KICK-5 else (lerp(X-230,X+300,kq),lerp(800,820,kq));J=dict(pl=(X-10,640,32),kl=(X-30,790,25),fl=(X-60,935,18),tl=.1,pr=(X+12,644,38),kr=((X+fr[0])/2+(60 if t<KICK-5 else 0),lerp(770,740,kq),30),fr=(*fr,21),tr=1.1 if t<KICK-5 else lerp(1.1,-.3,kq),sfr=1.25,sl=(X-30,440,22),el=(X-130,420,18),hl=(X-220,360,14),sr=(X+50,450,26),er=(X+160,470,20),hr=(X+260,430,16),opl=True,opr=True,head=dict(at=(X+40,345),s=1.,yaw=.6,m='shut' if t<KICK-5 else 'grit',ang=.8,wind=(-1.4,-.2)),neck=21.);body(c,'nino',J,t,6.8);t<KICK and ball(c,1190,935,50,.4,lw=6.)
                if t>=KICK: v=t-KICK;ball(c,1240+v*150,860-v*36,50,v,1.5,-.24,6.,hot=1);flame(c,1240+v*150,860-v*36,-.24,52,t,5.,('#23549E','#2C82C4','#8FE3E8','#FFFDF4'));v<4 and [eg(c,ell(1200,900,60+60*v+30*i,60+60*v+30*i),14-3*v,'#8FE3E8') for i in range(2)]
            S,c=surf(f,lerp(1.,1.08,w),960,560)
        else:         # the mountain has fingers
            d=t-L1;u=clamp(d/float(MITT-L1));tp=EASE['out'](clamp((t-MITT)/14.))
            def f(c):
                np_(c,t*2,.04,hy=640,cx=1200);E.goal(c,1420,700,560,330);jy=-150*sin(pi*clamp((d-6)/34.));ax,ay=lerp(-330,-470,clamp((d-4)/10.)),lerp(-300,-760,clamp((d-4)/10.));c.save();c.translate(1400,1010+jy);E.giant(c,0,0,.95,t,al=(ax,ay),ar=(260,-560),look=(-1,-.4),eyes=1.2,lean=-.14,lw=7.,rim='#8FE3E8');c.restore()
                if t<MITT: x,y=lerp(-120,945,u),lerp(760,250,u**.8);flame(c,x,y,-.42,50,t,6.,('#23549E','#2C82C4','#8FE3E8','#FFFDF4'));ball(c,x,y,50,d,1.25,-.42,6.,hot=1)
                else: x,y=lerp(945,150,tp),lerp(250,-90,tp);ball(c,x,y,50,-d*.4,1.1,.4,6.);d-(MITT-L1)<6 and rays(c,945,250,26,120,t,'#FFFDF4',.9,2,1.,520)
            S,c=surf(f,1.,960,540,shk(t,((MITT,16),)))
    elif t<O1:        # not that. anything but that
        if t<DIVE:
            d=t-N1
            def f(c):
                F(c,rrect(-300,-300,2600,1700,0),'#1C1040');F(c,ell(960,420,900,620),'#2B1F66');F(c,ell(960,420,560,400),'#3E2F8E');stars(c,40,3,t);tower(c,960,1020,lerp(4,16,(d/16.)**1.5),.98,t)
                for sg,x in((-1,-60),(1,1980)): c.save();c.clipPath(poly([(x,-50),(x-sg*430,-50),(x-sg*330,1200),(x,1200)]),True);F(c,rrect(-300,-300,2600,1700,0),'#5B1F55' if sg<0 else '#123F3C');sg<0 and head(c,'nino',dict(at=(170,540),s=1.9,yaw=.7,m='shout',mo=1.2,ang=0.,brow=1.6,eye=1.2,pr=.55,sweat=1.,wind=(-.8,0)),t,8.);sg>0 and E.giant(c,1800,1660,1.75,t,eyes=1.6,look=(-1.2,-.4),rim='#8FE3E8');c.restore();ln(c,[(x-sg*430,-50),(x-sg*330,1200)],16);ln(c,[(x-sg*430,-50),(x-sg*330,1200)],6,'#FFFDF4')
            S,c=surf(f,1.+.006*d,960,540)
        else:         # both of them
            d=t-DIVE;u=clamp(d/float(CATCH-DIVE));a=lerp(16,84,u**1.6);sl=lerp(1.,0.,u)
            def f(c):
                np_(c,t,.04,hy=700,curve=40);tower(c,960+40*u,1010,a,.62,t);x=lerp(-260,420,EASE['out'](u));y=lerp(560,850,u)
                J=dict(pl=(x-130,y,30),kl=(x-280,y+20,24),fl=(x-420,y-20,17),tl=2.9,pr=(x-126,y+20,34),kr=(x-260,y+70,27),fr=(x-400,y+60,19),tr=2.8,sl=(x+60,y-40,22),el=(x+180,y-50,18),hl=(x+300,y-30,15),sr=(x+66,y-10,25),er=(x+190,y+10,20),hr=(x+320,y+10,17),opl=True,opr=True,head=dict(at=(x+140,y-120),s=.98,yaw=.8,m='shout',mo=1.,ang=.2,brow=1.2,tilt=.2,eye=1.15,wind=(-1.6,-.1)),neck=21.);c.save();c.translate(lerp(2350,1660,EASE['out'](u)),lerp(620,900,u));c.rotate(-84);E.giant(c,0,330,.72,t,al=(-120,-820),ar=(130,-820),eyes=1.4,look=(0,-1),rim='#8FE3E8');c.restore();body(c,'nino',J,t,6.5);dash(c,9,t,420,1000,'#FFFFFF',.4,3,120.)
            S,c=surf(f,lerp(1.,1.12,u),960,lerp(540,620,u))
    elif t<T1:        # now you've done it
        if t<UPR:
            d=t-S1;o_=EASE['snap'](clamp((d-2)/5.));S,c=surf(lambda c:(F(c,rrect(-300,-300,2600,1700,0),'#1B0F36'),dhead(c,900,700,2.9,t,eye=lerp(.3,1.,o_),look=-.6,fire=o_,br=1.)),1.+.01*d,960,540,shk(t,((S1+3,16),)))
        else:
            d=t-UPR;u=EASE['big'](clamp(d/20.));rj=EASE['snap'](clamp((t-ROAR)/6.))
            def f(c):
                np_(c,t,.04,hy=760,cx=1100);hx,hy=lerp(1200,1030,u),lerp(820,330,u);coil(c,[(2500,760),(2050,700),(1820,880),(lerp(1720,1500,u),lerp(900,850,u)),(hx+lerp(420,360,u),hy+lerp(60,320,u)),(hx+230,hy+40)],[150,150,150,148,140,130],t);dhead(c,lerp(1200,1030,u),lerp(820,330,u),1.35,t,eye=1.,look=-.9,jaw=1.05*rj,a=lerp(0,-14,u)-6*rj,br=1.,fire=1.)
                for i,(x,w) in enumerate(((330,'nino'),(560,'giant'))): F(c,ell(x,1018,60,8),'#0A2A33',.5);w=='nino' and body(c,'nino',dict(runner(.2,x,880,.40,-.25,dict(m='shout',mo=1.,ang=0.,brow=1.4,yaw=.4,wind=(-1.6,-.3)),.2)),t,4.4);w=='giant' and E.giant(c,x,1016,.30,t,eyes=1.4,look=(1,-1),lean=-.10,rim='#8FE3E8',al=(-300,-620),ar=(300,-620))
                if t>=ROAR: [eg(c,blob([polar((760,520),pi*.62+j*.18,170+90*i+((t-ROAR)*34)%90) for j in range(8)],False),12-2*i,'#FFFFFF') for i in range(5)]
            S,c=surf(f,1.,960,540,shk(t,((ROAR,30),(ROAR+6,26),(ROAR+12,22))))
    elif t<V1:        # who was that? again?
        d=t-U1;b_=EASE['pop'](clamp((t-BURST)/8.));wd=(-.5-1.1*b_,-.15)
        if t<BURST:
            def f(c): F(c,rrect(-300,-300,2600,1700,0),'#1B0F36');v=clamp(d/14.);dhead(c,980,600,1.7,t,eye=1.,look=-.4,jaw=.25,br=1.);[(ln(c,q,34*v,IK),ln(c,q,20*v,'#FFF6D8')) for q in([(700,330),(780,460),(740,560),(860,700)],[(1180,300),(1100,420),(1200,560),(1120,760)],[(500,560),(640,620),(620,760)],[(1000,420),(960,560),(1040,640)])];rays(c,960,520,int(26*v),240,t,'#FFF6D8',.7,3)
            S,c=surf(f,1.+.012*d,960,540,shk(t,((U1+4,14),(U1+10,22))))
        else:
            def f(c):
                np_(c,t,.04,hy=880,curve=120);rays(c,960,420,46,360,t//2,'#8F7BE0',.7,7);X=960;fy=lerp(110,0,sm(BURST,BURST+12,t))
                J=dict(pl=(X-46,760+fy,46),kl=(X-150,960+fy,46),fl=(X-250,1190+fy,40),tl=pi-.5,fll=-1,sfl=2.3,pr=(X+46,764+fy,50),kr=(X+160,970+fy,52),fr=(X+270,1200+fy,46),tr=.5,sfr=2.7,sl=(X-132,430+fy,34),el=(X-250,560+fy,28),hl=(X-120,640+fy,23),sr=(X+132,432+fy,38),er=(X+258,566+fy,31),hr=(X+124,652+fy,26),al=.2,ar=pi-.2,neck=30,head=dict(at=(X,296+fy),s=1.22,yaw=-.14,nod=-.15,m='smirk',ang=.55,lid=.12,wind=wd,eye=1.05))
                def cape(c,G): q=[blob([(X-150,420+fy,0),(X+150,420+fy,0),(X+360+60*sin(t*.4),760+fy),(X+560+90*sin(t*.33),1010+fy+40*sin(t*.4),0),(X+240,1040+fy),(X,1000+fy),(X-260,1030+fy),(X-520+70*sin(t*.3),960+fy,0),(X-330+40*sin(t*.36),720+fy)])];G.group([(p,DG[0]) for p in q],[(blob([(X+80,400+fy,0),(X+300,800+fy),(X+260,1100+fy,0),(X+700,1100+fy,0),(X+700,400+fy,0)]),DG[1]),(blob([(X-190,420+fy,0),(X-330,760+fy),(X-300,1100+fy,0),(X-230,1100+fy,0),(X-220,760+fy)]),DG[1])])
                body(c,'opa',J,t,8.5,cape)
                Q=random.Random(6)
                for i in range(26): a_=Q.uniform(0,6.28);v=(t-BURST)*Q.uniform(26,60);x,y=960+cos(a_)*v*1.4,480+sin(a_)*v+.6*(t-BURST)**2;c.save();c.translate(x,y);c.rotate(t*20+i*40);q=blob([(-26,-10,0),(0,-30),(26,-10,0),(16,20),(0,30,0),(-16,20)]);F(c,q,DG[i%2]);eg(c,q,5);c.restore()
            S,c=surf(f,1.02 if t<TEARK else lerp(1.02,2.4,EASE['soft'](clamp((t-TEARK)/12.))),960,560 if t<TEARK else lerp(560,330,EASE['soft'](clamp((t-TEARK)/12.))),shk(t,((BURST,22),)))
            t<BURST+2 and F(c,rrect(0,0,W,H,0),'#FFFDF4',.5)
    else:             # the loudest silence there has ever been
        if t<NET:
            d=t-W1;u=d/float(NET-W1);x,y=lerp(200,1250,u),lerp(760,430,u)
            def f(c):
                np_(c,t*3,.04,hy=640,cx=1300);E.goal(c,1500,760,760,460);c.save();P=[(x-1500,y+420+60*sin(t*.4)),(x-1100,y+180-80*sin(t*.4)),(x-700,y+260+70*sin(t*.4)),(x-330,y+60),(x-150,y+20)];coil(c,P,[20,60,80,90,80],t,6.);dhead(c,x-10,y+10,.62,t,eye=1.,look=.4,jaw=.35,br=1.,fl=-1,lw=8.);c.restore();ball(c,x+345,y-14,54,t*.5,1.2,-.3,6.);dash(c,10,t,200,980,'#FFFFFF',.35,4,200.,-.12)
            S,c=surf(f,1.,960,540)
        else:
            d=t-NET;lt=clamp((t-LITE)/8.);u=EASE['pop'](clamp(d/8.))
            def f(c):
                np_(c,t,.04+.94*lt,hy=640,seed=30);bul=lambda X,Y:(X+110*u*math.exp(-(((X-1000)/260.)**2+((Y-430)/200.)**2)),Y-20*u*math.exp(-(((X-1000)/260.)**2+((Y-430)/200.)**2)));N_=[[bul(300+i*70,60+j*62) for i in range(20)] for j in range(13)]
                if t>=LITE: # fireworks, with the sound off
                    for i,(x,y,cl,f0) in enumerate(((420,240,'#FFC24A',0),(1500,180,'#FF7E8A',4),(960,120,'#8FE3E8',8),(240,420,'#A6E0B0',12),(1700,380,'#FFC24A',15),(700,330,'#FF7E8A',19),(1280,320,'#8FE3E8',22))):
                        v=(t-LITE-f0)/14.
                        if 0<v<1: [(ln(c,[polar((x,y),a,230*v**.5*.5),polar((x,y),a,230*v**.5)],9*(1-v)+1,cl),F(c,ell(*polar((x,y),a,230*v**.5),9*(1-v)+2,9*(1-v)+2),'#FFFDF4')) for a in np.arange(0,6.28,.39)]
                for r_ in N_: c.drawPath(blob(r_,False),skia.Paint(AntiAlias=True,Color=col('#FFFDF4',.8),Style=skia.Paint.kStroke_Style,StrokeWidth=4.5))
                for i in range(20): c.drawPath(blob([N_[j][i] for j in range(13)],False),skia.Paint(AntiAlias=True,Color=col('#FFFDF4',.8),Style=skia.Paint.kStroke_Style,StrokeWidth=4.5))
                ln(c,[(290,1100),(290,50),(1640,50),(1640,1100)],40);ln(c,[(290,1100),(290,50),(1640,50),(1640,1100)],23,'#FFFDF4');ball(c,1000+90*u,430-10*u,110,t*.1,lw=9.)
            S,c=surf(f,1.04,960,540,shk(t,((NET,26),)));t>=LITE and confetti(c,t,int(60*lt))
    b=min(1.,EASE['out'](clamp((t-[a for a in(C,E1,F1,G1,H1,N1,S1,U1,W1) if a<=t][-1]+1)/4.)));bars(c,b);return done(S)
def frame(t):
    if t>=DARK: return np.zeros((H,W,3),np.uint8)
    for a,b in((C,R1),(F1,R2),(G1,R3),(H1,M1),(N1,O1),(S1,T1),(U1,V1),(W1,X1)):
        if a<=t<b: return epicf(t)
    return roomf(t)
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'ey_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/ex2.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/ex2.jpg',frame,[int(x) for x in sys.argv[1:]],760,3)
