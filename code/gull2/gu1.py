"""gu1.py: Gull!, "The Egg". She doesn't steal it. She sits on it.
python3 gu1.py 10 40 .. -> /tmp/gu1.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/gull2']
from gu_set import *
T_='/home/claude/test/'
A=0;OUTD=16;DOWN=70
B=84;NAP=94;SALT=108;SPN=126
C=140;SHD=146;LAND=154;TURN=162
D=172;D2=186;D3=200;D4=214
E_=228;HUG=234;ST1=246;ST2=254;PUSH=262;FALL=267;BEND=274;SITS=284;UPP=292;WIG=300
F_=312;LFT=318;SET=328;WLK=336;SAT=348;LF2=354;ST_2=360;SA2=368;STAR=376;PLK=388;OUCH=391;LINE=402
G=416;WH=422;SW1=432;SIP=446;TK1=456;TK2=462;BNK1=474
G2=482;BNK2=500
G3=508;BNK3=526;DAZE=534
H_=548;FLAP=566;PTME=578;PTEG=588;GUP=600;ASIDE=608;HOP=622;TRI=636;SNK=644
I_=656;FISH=664;STUF=676;SWA=686;DRP=700;RAIN=708
J=726;EV=726;LEAN=744
K=796;RMB=804;TAKE=816;SPU=834;LKG=848;MOON=862;TEAR=890;CAPF=904;TUCK=922
L=944;TIC1=952;TIC2=962;WAKE=968;M=984;CR1=990;CR2=1002;CR3=1014;BRK=1024;LOVE=1036;HMM=1052
N=1064;OPN=1078;GLP=1084;LMP=1088;STR=1104
O=1118;TWI=1130;LKC=1142;STEP=1154;NEST=1168;PL2=1186;OW2=1189;IRIS=1204;DK=1226;END=1244
def CUT(t,v): return (t-1,v,1,'hold')
KX=TX-262.;CX=TX-78.;GX=TX+96.;TP=TT-8
def mtx(k,cx,cy,sk=(0,0)): m=skia.Matrix();m.setAll(k,0,960-cx*k+sk[0],0,k,540-cy*k+sk[1],0,0,1);return m
def shk(t,L_):
    s=[0.,0.]
    for f,a in L_:
        if f<=t<f+11: e=a*math.exp(-(t-f)/3.2);s[0]+=e*(.4 if (t-f)%4<2 else -.4);s[1]+=e*(1 if (t-f)%2==0 else -1)
    return s
CL=((760,160,1.),(1840,330,1.3),(1250,60,.7),(-200,240,1.2),(2500,120,1.))
def shot(t,pal,cam,f,mix=None,sk=(0,0),sunp=(1560,200),wk=1.,over=None,rain=0.,back=None):
    """back to front: sky, sea, tower and rock; then who's there, in the light of the hour; then the foam"""
    boil(t);P=PAL[pal];k,cx,cy=cam;m=mtx(k,cx,cy,sk);S=skia.Surface(W,H);c=S.getCanvas();c.setMatrix(m);sky(c,P);P['sun'] and disc(c,sunp[0],sunp[1],86,P['sun'])
    if pal=='night': R=random.Random(4);[F(c,ell(R.uniform(-300,2400),R.uniform(-400,560),q,q),CRM,.8) for q in[R.uniform(1.4,3.6) for _ in range(90)]]
    back and back(c);[cloud(c,x+t*.35*s,y,s,P['cl']) for x,y,s in CL];sea(c,P,t,640.,wk);tower(c,P,1. if pal in('night','eve') else 0.);lamproom(c,1. if pal in('night','eve') else 0.)
    if pal=='night': a=t*.055;w=.12;[F(c,poly([(330,-616),polar((330,-616),b+s,3200) if 0 else (330+3200*cos(b-w*1),-616+900*sin(b-w)+760),(330+3200*cos(b+w),-616+900*sin(b+w)+760)]),'#FFF3B8',.16*max(0.,abs(cos(b)))) for b,s in((a,0),(a+pi,0))]
    rock(c,P);o=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy();S2=skia.Surface(W,H);c=S2.getCanvas();c.clear(0);c.setMatrix(m);f(c);b=S2.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);b=tint(b,P['mul']);ia=255-b[...,3];o=cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),b[...,:3])
    S3=skia.Surface(W,H);c=S3.getCanvas();c.clear(0);c.setMatrix(m);foamy(c,P,t,wk);over and over(c)
    if rain>0: c.resetMatrix();R=random.Random(t//2);[c.drawPath(poly([(x,y),(x-16,y+62)],False),skia.Paint(AntiAlias=True,Color=col(P['foam'],.6),Style=skia.Paint.kStroke_Style,StrokeWidth=4,StrokeCap=skia.Paint.kRound_Cap)) for x,y in[(R.uniform(0,2000),R.uniform(-60,1080)) for _ in range(int(110*rain))]]
    b=S3.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);ia=255-b[...,3];o=cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),b[...,:3]);return grain(o)
def spot(c,x,y,w,a=.28): F(c,ell(x,y,w,w*.13),INKG,a)
BLK=(30,120,240,310,410,540,640,756,812,846,940,1040)
def man(c,q,t,lw=5.5,**k):
    for f in BLK:
        if f<=t<f+3 and q.get('eye',1.)<1.1: q=dict(q,lid=1.)
    h=q.get('h',(0.,0.));return keeper(c,dict(q,h=(h[0],h[1]+1.6*sin(t*.12))),t,lw,**k)
def sitting(**k): q=dict(at=(KX,TY),p=(0,38),c=(4,38),h=(2,4),fl=(34,0,0),fr=(86,0,0));q.update(k);return q
def napkin(c,o): x,y=o['h'][0]+4,o['h'][1]+108;pr(c,[(blob([(x-34,y-14,0),(x+38,y-14,0),(x+44,y+44),(x+4,y+96,0),(x-38,y+44)]),CRM)],[(poly([(x+10,y-20),(x+14,y+110),(x+70,y+110),(x+70,y-20)]),CRD)],5.)
def stride(s,L_=130.,lift=26.):
    o=[]
    for k in(0,1):
        u=(s/L_+k*.5)%1.
        if u<.5: o.append((L_*(.25-u),0.,.10*(1 if u<.08 else 0)))
        else: v=(u-.5)*2;e=v*v*(3-2*v);o.append((L_*(-.25+.5*e),-lift*sin(pi*v),.5*sin(pi*min(1,v*1.4))*(v<.7)-.3*(v>.75)))
    return o[0],o[1],abs(sin(2*pi*s/L_))
def gstep(c,x0,x1,t,f,n,y,face=-1,**k):
    """tip. tip. never hurried"""
    u=clamp((t-f)/float(n));x=lerp(x0,x1,EASE['soft'](u));s=abs(x-x0);a,b,_=stride(s,46.,14.) if 0<u<1 else ((-16.,0.,0.),(22.,0.,0.),0.);q=dict(at=(x,y),face=face,fl=(a[0]-6,a[1],a[2]),fr=(b[0]+10,b[1],b[2]),h=(8*sin(s*.27) if 0<u<1 else 0.,0.));q.update(k);return q
def full(c,cloth=True): stool(c,KX+10)
# ------------------------------------------------------------------
def sA(t):
    """noon"""
    x=Ch((0,330.,1,'hold'),(OUTD,KX,DOWN-OUTD-4,'soft'))(t);s=x-330;w=OUTD<=t<DOWN-4;fl,fr,b=stride(s,150.) if w else ((-30.,0.,0.),(30.,0.,0.),0.);dn=EASE['soft'](clamp((t-DOWN+8)/8.));hx,hy=lerp(96,CX-KX-4,dn),lerp(-330,TP-TY-34,dn);cam=(Ch((0,.92,1,'hold'),(DOWN-24,1.15,26,'soft'))(t),Ch((0,1010.,1,'hold'),(DOWN-24,960.,26,'soft'))(t),Ch((0,480.,1,'hold'),(DOWN-24,600.,26,'soft'))(t))
    def f(c):
        spot(c,x,TY+2,90);spot(c,TX,TY+4,230);full(c);table(c);salt(c,TX+10,TP);spoon(c,CX+36,TP-6,0.,.9)
        def hold(c_,o): w_=o[1][0];cup(c_,w_[0]+8,w_[1]-2 if dn<1 else TP-TY);egg(c_,w_[0]+8,(w_[1]-2 if dn<1 else TP-TY)-26)
        man(c,dict(at=(x,TY-5*b),fl=fl,fr=fr,yaw=.5,nod=-.3 if t<DOWN-10 else .2,py=-.2 if t<DOWN-10 else .8,px=.7,mo=.5,brow=.4,lid=.25,hl=(-70+30*sin(s*.042),-176),hr=(hx,hy),kr='flach',ar=-.2 if dn<.5 else .1,br=1),t,hand=hold)
    o=shot(t,'noon',cam,f)
    if t<14: o=iris(o,960,640,1300*sm(0,14,t)**1.4+1)
    return o
def iris(o,x,y,r): M_=np.zeros((H,W),np.uint8);cv2.circle(M_,(int(x*8),int(y*8)),int(max(0,r)*8),255,-1,cv2.LINE_AA,3);k=cv2.merge([M_]*3);return cv2.add(cv2.multiply(o,k,scale=1/255.),cv2.multiply(np.full_like(o,(58,33,20)),255-k,scale=1/255.))
def sB(t):
    cam=(1.5,930.,640.);np_=t>=NAP;sl=SALT<=t<SPN-2;sp=t>=SPN;u=EASE['pop'](clamp((t-SPN)/7.))
    def f(c):
        spot(c,TX,TY+4,230);full(c);q=sitting(yaw=.4,py=.5,px=.7,mo=.6+.1*sin(t*.4),brow=.4,lid=.2)
        if not np_: v=EASE['soft'](clamp((t-B)/9.));q.update(hl=(-10,-250),hr=(40,-250),kl='griff',kr='griff',py=.8)
        elif sl: q.update(hr=(CX-KX+10,-300+16*abs(sin(t*.9))),kr='griff',ar=.4,br=-1,hl=(60,-170))
        elif sp: q.update(hr=(lerp(120,130,u),lerp(-190,-330,u)),kr='griff',ar=-1.1,br=1,hl=(70,-168),mo=.9,brow=.7,lid=0.,py=.7)
        else: q.update(hr=(120,-200),kr='ruhe',hl=(60,-170))
        def hand(c_,o):
            w,a=o[1]
            if sl: c_.save();c_.translate(w[0]+18,w[1]+8);c_.rotate(150);c_.translate(0,20);salt(c_,0,0);c_.restore();[F(c_,ell(w[0]+20+((i*13)%17)-8,w[1]+30+((t*9+i*23)%70),2.4,2.4),CRM) for i in range(6)]
            if sp: spoon(c_,w[0]+4,w[1]-4,-.5+.0*t,1.)
        table(c);cup(c,CX,TP);egg(c,CX,TP-26);sl or salt(c,TX+10,TP);sp or spoon(c,CX+36,TP-6,0.,.9)
        man(c,q,t,hand=hand,front=napkin if t>=NAP+2 else None);t<NAP+2 and None
    return shot(t,'noon',cam,f)
def sC(t):
    """somebody's shadow"""
    cam=(1.5,Ch((0,930.,1,'hold'),(LAND,980.,10,'soft'))(t),640.);ld=EASE['fall'](clamp((t-LAND+8)/8.));gy=lerp(-200,TP,ld);tn=t>=TURN
    def f(c):
        spot(c,TX,TY+4,230);full(c);table(c);cup(c,CX,TP);egg(c,CX,TP-26);salt(c,TX+10,TP);u=clamp((t-SHD)/8.);SHD<=t<LAND and F(c,ell(lerp(CX-40,GX,u),TP+2,70,10),INKG,.35)
        q=sitting(yaw=.4 if not tn else .6,py=.7 if not tn else 0.,px=.7 if not tn else 1.,mo=.9 if not tn else -.3,brow=.7 if not tn else 1.2,hr=(130,-330 if t<LAND else -322),kr='griff',ar=-1.1,br=1,hl=(70,-168),eye=1. if not tn else 1.15,pr=1. if not tn else .7)
        man(c,q,t,hand=lambda c_,o:spoon(c_,o[1][0][0]+4,o[1][0][1]-4,-.5,1.),front=napkin)
        if t>=LAND-8: sq=1.-.22*(EASE['pop'](clamp((t-LAND)/2.))-EASE['pop'](clamp((t-LAND-2)/6.)));c.save();c.translate(GX,gy);c.scale(1/sq**.5,sq);gull(c,dict(at=(0,0),face=-1,wing=.9*(1-clamp((t-LAND)/5.)),yaw=.8),t);c.restore()
    return shot(t,'noon',cam,f,sk=shk(t,((LAND,4),)))
def big(c,cx,cy,k): pass
def sD(t):
    """who looks away first"""
    a=(t<D2) or (D3<=t<D4);n=(0 if t<D2 else 1 if t<D3 else 2 if t<D4 else 3);z=(2.6,2.9,3.6,4.6)[n]+.004*(t-(D,D2,D3,D4)[n]);lw=5.5*1.9/z
    def f(c):
        if a: man(c,sitting(yaw=.5,px=1.,py=0.,brow=-.2,ang=.9,mo=-.5,lid=.28 if n==0 else .42,hr=(130,-200),mw=.8*sin(t*.9) if n==2 else 0.),t,lw,front=napkin)
        else: gull(c,dict(at=(GX,TP),face=-1,yaw=.25),t,lw)
        if n==2: u=((t-D3)%14)/14.;p=ell(KX+44,TY-452+60*u,7,10);F(c,p,'#BFE8F2');rd(c,p,2.6)
    cam=(z,KX+22,TY-388) if a else (z,GX-34,TP-196);return shot(t,'noon',cam,f)
def sE(t):
    """one moment"""
    cam=(1.4,985.,640.);bend=BEND<=t<UPP;hug=t>=HUG;gx=GX
    gq=gstep(None,GX,GX-34,t,ST1,6,TP) if t<ST2 else gstep(None,GX-34,GX-62,t,ST2,6,TP) if t<PUSH else None;sx=TX+10 if t<PUSH+3 else None;ex=lerp(CX,CX-30,EASE['pop'](clamp((t-HUG)/6.)))
    if t>=PUSH: gq=dict(at=(GX-62,TP),face=-1,fr=(lerp(22,58,EASE['snap'](clamp((t-PUSH)/4.)))-34*sm(PUSH+6,PUSH+10,t),-6*(PUSH<=t<PUSH+7),0),yaw=.6)
    if t>=BEND: u=EASE['soft'](clamp((t-BEND)/9.));gq=dict(at=(lerp(GX-62,ex+4,u),TP-30*sin(pi*u)),face=-1,sit=sm(BEND+7,BEND+11,t),yaw=.6 if t<UPP+4 else .1,bob=-26*sm(BEND+7,BEND+11,t),lean=.05*sin(t*1.6)*(WIG<=t<WIG+9),puff=sm(WIG,WIG+8,t))
    def f(c):
        spot(c,TX,TY+4,230);full(c)
        if bend: d=EASE['soft'](clamp((t-BEND)/6.))*(1-EASE['soft'](clamp((t-UPP+7)/7.)));q=sitting(yaw=.6,px=.6,py=1.,c=(4+66*d,38+30*d),h=(2+120*d,4+204*d),tilt=.9*d,mo=-.2,hr=(150,-60 if d>.4 else -170),kr='griff',hl=(40,-160),br=-1)
        elif t>=UPP: q=sitting(yaw=.55,px=.8,py=.2,hl=(-96,-236),kl='griff',al=-2.2,bl=1,hr=(76,-166),mo=.4 if t<UPP+5 else -.4,brow=.4 if t<UPP+5 else 1.2,eye=1. if t<UPP+5 else 1.15,pr=1. if t<UPP+5 else .7)
        else: q=sitting(yaw=.6,px=1.,py=.2,ang=.8,brow=-.2,mo=-.5,c=(20 if hug else 4,40),h=(14 if hug else 2,6),hl=(ex-KX-34,-190) if hug else (70,-168),hr=(ex-KX+34,-178) if hug else (130,-300),kl='flach',kr='flach' if hug else 'griff',bl=-1,br=1)
        gb=gq and t>=BEND
        table(c);cup(c,ex,TP);egg(c,ex,TP-26)
        if gb and t<UPP: man(c,q,t,front=None)
        gq and gull(c,gq,t)
        if not(gb and t<UPP): man(c,q,t,front=napkin,hand=(lambda c_,o:salt(c_,o[-1][0][0]-14,o[-1][0][1]+10)) if t>=UPP else None)
        if t<BEND: 
            if t<PUSH+3: salt(c,TX+10,TP)
            else: u=(t-PUSH-3)/7.;X=lerp(TX+10,TX-140,min(1,u)) if 0 else lerp(TX+10,TX-30,min(1,u));Y=TP-20*sin(pi*min(1,u*.6))+(TY+20-TP)*min(1,u)**2;salt(c,X,Y,-300*min(1,u) if u<1 else -90)
    return shot(t,'noon',cam,f,sk=shk(t,((FALL+3,3),)))
def nestm(c,x,y,n=1):
    """what she makes herself comfortable with"""
    for i in range(7*n): a=-2.9+i*.42/n*1.;crv(c,[(x+44*cos(a)*1.3-10,y-8+6*sin(i*2.)),(x+60*cos(a)*1.3,y-16+8*sin(i*3.)),(x+76*cos(a)*1.3,y-4)],6.,'#5A3420')
def sF(t):
    """off. on. off. on"""
    cam=(1.4,960.,620.);ex=CX-30
    up=Ch((0,0.,1,'hold'),(LFT,1.,6,'pop'),(SET,0.,6,'soft'),(LF2,1.,4,'pop'),(ST_2,0.,4,'soft'))(t);sd=Ch((0,0.,1,'hold'),(LFT+5,1.,6,'soft'),(WLK,0.,SAT-WLK-3,'soft'),(LF2+3,1.,4,'soft'),(ST_2+2,0.,5,'soft'))(t);held=LFT<=t<SET+5 or LF2<=t<ST_2+3;gx=lerp(ex+4,GX+30,sd);sat=not held and sd<.05;st=EASE['pop'](clamp((t-(SAT if t<LF2 else SA2))/5.)) if sat else 0.
    if t<LFT: st=1.;sat=True
    pk=PLK<=t<LINE+8;px=EASE['snap'](clamp((t-PLK)/3.))*(1-EASE['soft'](clamp((t-OUCH-1)/6.)))
    def f(c):
        spot(c,TX,TY+4,230);full(c);table(c);cup(c,ex,TP);egg(c,ex,TP-26);t>=LINE+4 and nestm(c,ex+4,TP)
        gy=TP-26*st-150*up;w=abs(sd-(0 if 0 else 0));fl,fr,_=stride(gx,46.,14.) if not held and .04<sd<.96 else ((-16.,0. if not held else 26,.5 if held else 0),(22.,0. if not held else 30,.5 if held else 0),0.)
        gq=dict(at=(gx,gy),face=-1,sit=st,yaw=.5 if t<STAR else .75,fl=(fl[0]-6,fl[1],fl[2]),fr=(fr[0]+10,fr[1],fr[2]),lean=.05*sin(t*1.7)*(st>.5 and (t<SAT+9 if t<LF2 else SA2<=t<SA2+7)))
        if t>=PLK-4: gq.update(h=(26*sm(PLK-4,PLK,t)+44*px,-26*px) if t<LINE else (44*sm(LINE,LINE+4,t),66*sm(LINE,LINE+4,t)-0),open_=.6*(PLK-2<=t<PLK+1),tilt=.0 if t<LINE else .7*sm(LINE,LINE+4,t))
        q=sitting(yaw=.6,px=.9,py=.0,brow=-.1,ang=.8,mo=-.4,hl=(60,-170),hr=(130,-190))
        if held: q.update(hl=(gx-KX-54,gy-TY-70),hr=(gx-KX+30,gy-TY-50),kl='griff',kr='griff',bl=1,br=-1,c=(30*sd+4,30),h=(10*sd+2,2),py=.2)
        if t>=STAR: q.update(ang=.4,brow=.2,mo=-.2,lid=.2)
        if t>=PLK: q.update(half=t>=OUCH,**(dict(eye=1.35,pr=.45,brow=1.7,ang=0.,lid=0.,o=.9,h=(-14 if t<OUCH+6 else -2,-4),hl=(-96,-430),hr=(104,-430),kl='offen',kr='offen',bl=-1,br=1) if OUCH<=t<LINE else dict(eye=1.1,ang=0.,brow=.9,lid=0.,mo=-.6,px=.7,py=.5,hl=(-26,-346),kl='flach',al=-1.2,bl=1) if t>=LINE else {}))
        def mf(c_,b): t>=OUCH and t<LINE+4 and pr(c_,[(blob([(b[0]-20,b[1]-10,0),(b[0]+16,b[1]-16),(b[0]+52,b[1]+2),(b[0]+44,b[1]+22),(b[0]+4,b[1]+14)]),'#5A3420')],(),4.5)
        if held: man(c,dict(q,arms='no'),t,front=napkin);gull(c,gq,t);man(c,dict(q,arms='only'),t)
        else: man(c,q,t,front=napkin);gull(c,gq,t,mouthful=mf)
        OUCH<=t<OUCH+5 and [ln(c,[polar((KX+10,TY-330),a,50+10*(t-OUCH)),polar((KX+10,TY-330),a,84+16*(t-OUCH))],6.,CRM) for a in np.arange(.2,6.4,.8)]
    return shot(t,'noon',cam,f,sk=shk(t,((OUCH,6),)))
def stone(c,x,y,s=1.,a=0.): c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);pr(c,[(blob([(-34,-4),(-38,-30),(-10,-52),(24,-46),(38,-22),(30,-2),(0,2)]),'#E8EEEA')],[(blob([(6,-60,0),(12,10,0),(60,10,0),(60,-60,0)]),GRY)],5.);c.restore()
def onion(c,x,y,s=1.,a=0.): c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);pr(c,[(blob([(-34,-26),(-20,-50),(-4,-58),(0,-78,0),(4,-58),(20,-50),(34,-26),(16,0),(-16,0)]),'#F1D9B8')],[(blob([(4,-80,0),(16,-26),(4,6,0),(60,6,0),(60,-80,0)]),'#D8A878')],5.);[crv(c,[(u*.3,-56),(u,-28),(u*.4,-3)],2.6,'#B07A4A') for u in(-18,-4,12)];c.restore()
def knob(c,x,y,s=1.,a=0.): c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);pr(c,[(rrect(-14,-20,28,20,3),YEL)],[(rrect(2,-24,30,30,0),YED)],5.);pr(c,[(ell(0,-46,32,30),'#FFFFFF')],[(ell(12,-38,28,28),'#D6E4E0')],5.);F(c,ell(-10,-56,7,5),'#FFFFFF');c.restore()
DEC=[stone,onion,knob]
def sG(t):
    """as good as the real one"""
    n=0 if t<G2 else 1 if t<G3 else 2;f0=(G,G2,G3)[n];bk=(BNK1,BNK2,BNK3)[n];ex=CX-30;b=t>=bk;cam=(1.45,950.,610.) if n==0 else ((1.45,1.45,1.45)[n],950.,590.-18*n)
    def f(c):
        spot(c,TX,TY+4,230);full(c);table(c);cup(c,ex,TP)
        q=sitting(yaw=.5,px=.9,py=.1,half=True,mo=.4,hl=(-60,-190),hr=(40,-180));gq=dict(at=(ex+4,TP-26),face=-1,sit=1.,yaw=.6);inh=None;eg_=True
        if n==0:
            if t<SW1: w=.6*sin(t*.5);q.update(hl=(-104,-220),kl='griff',al=2.4,bl=1,yaw=.2,px=.2 if (t//7)%2 else -.6,py=-.7,mo=.2,o=.25,tilt=.05*sin(t*.5));inh=('L',stone)
            elif t<SIP: # one hand lifts her, the other is quick
                u=clamp((t-SW1)/float(SIP-SW1));up=sin(pi*u);gq.update(at=(ex+4,TP-26-120*up),sit=1-up,fl=(-16,26*up,.4),fr=(22,30*up,.4));q.update(hl=(ex-KX-56,TP-TY-90-120*up),kl='griff',hr=(ex-KX+10,TP-TY-30),kr='griff',ang=.5,brow=0.,bl=1,br=-1);eg_=u<.4;u>=.4 and stone(c,ex,TP-26,.8)
            elif not b:
                eg_=False;k=TK1<=t<TK1+4 or TK2<=t<TK2+4;st=EASE['pop'](clamp((t-SIP-2)/5.));stone(c,ex,TP-26,.8);gq=dict(at=(ex+64,TP),face=-1,yaw=.6,h=(26+20*k,46+26*k) if t>=TK1-4 and t<TK2+6 else (0,0),tilt=.9 if t>=TK1-4 and t<TK2+6 else 0.);q.update(hl=(-104,-262),kl='flach',al=-2.6,bl=1,hr=(64,-316),kr='griff',ar=-1.2,br=1,mo=.9,brow=.7,py=.5,px=-.9,yaw=-.35);inh=('E',None);k and [ln(c,[polar((ex,TP-60),a,52),polar((ex,TP-60),a,74)],5.,CRM) for a in(-2.6,-2.1,-1.,-.5)]
        else:
            if not b: q.update(yaw=-.35,px=-.9,py=.5,hl=(-104,-262),kl='flach',al=-2.6,bl=1,hr=(64,-316),kr='griff',ar=-1.2,br=1,mo=.9,brow=.7);inh=('E',None);eg_=False;DEC[n](c,ex,TP-26,.8);wq=(t-f0);gq=dict(at=(ex+64,TP),face=-1,yaw=.6,h=(46,72) if wq in(4,5,6,10,11,12) else (24,44),tilt=.9)
        if b:
            u=clamp((t-bk)/3.);q.update(yaw=.45,px=.6,py=-.6 if t<bk+6 else .1,lid=0. if t<bk+5 else .4,mo=-.7,brow=.8 if t<bk+5 else -.1,sq=1.-.2*(1-EASE['pop'](clamp((t-bk)/6.))),hl=(56,-168),hr=(100,-190))
        eg_ and egg(c,ex,TP-26);nestm(c,ex+4,TP)
        def hh(c_,o):
            if inh and inh[0]=='L': w=o[-1][0];stone(c_,w[0]-14,w[1]+26,.8)
            if inh and inh[0]=='E': w=o[-1][0];egg(c_,w[0]-22,w[1]-4);spoon(c_,o[1][0][0]+4,o[1][0][1]-4,-1.8,1.)
        if n==0 and SW1<=t<SIP: gull(c,gq,t);man(c,q,t,hand=hh,front=napkin)
        else: man(c,q,t,hand=hh,front=napkin);gull(c,gq,t)
        m=n+(1 if b else 0);HH=TY-428+38-98
        for i in range(m): last=b and i==n;v=clamp((t-bk+4)/4.) if last else 1.;Y=HH-6-i*44;DEC[i](c,KX+14+(5 if i%2 else -4)+ (3*sin(t*.5+i) if t<bk+14 and b else 0),Y,.86,(4,-6,3)[i])
        b and t<bk+5 and [ln(c,[polar((KX+14,HH-m*44),a,40+9*(t-bk)),polar((KX+14,HH-m*44),a,62+15*(t-bk))],6.,CRM) for a in np.arange(-3.,.1,.6)]
    return shot(t,'noon',cam,f,sk=shk(t,((BNK1,6),(BNK2,7),(BNK3,8))))
def bird(c,x,y,q,t,lw=5.5,fl_=0.,sit=False,beak=True):
    """the finest gull on this rock"""
    q=dict(q,at=(x,y));k=keeper(c,dict(q,arms='no',cap=1.),t,lw);hx,hy=x+k['h'][0]*q.get('face',1),y+k['h'][1];w=fl_
    b=blob([(hx-60,hy+20),(hx-66,hy-60),(hx-20,hy-122),(hx+30,hy-120),(hx+66,hy-54),(hx+60,hy+24),(hx+96+60*w,hy+150-120*w),(hx+128+70*w,hy+250-150*w,0),(hx+84,hy+(300 if not sit else 296)),(hx+30,hy+(326 if not sit else 318),0),(hx-14,hy+(306 if not sit else 300)),(hx-70,hy+(330 if not sit else 318),0),(hx-110-60*w,hy+250-150*w,0),(hx-90-60*w,hy+150-120*w)]);hole=ell(hx+6,hy+6,52,78);p=skia.Op(b,hole,skia.PathOp.kDifference_PathOp);pr(c,[(p,CRM)],[(rrect(hx-300+i*52,hy-200,26,700,0),RED,.8) for i in range(12)]+[(rrect(hx-300,hy-140+j*56,640,18,0),REDD,.4) for j in range(9)],lw)
    if beak: bx=hx+q.get('yaw',.4)*48;by=hy+22;pr(c,[(blob([(bx-26,by-22),(bx+66,by+2,0),(bx-24,by+24)]),YEL)],[(blob([(bx-30,by+4),(bx+70,by+4,0),(bx-20,by+30)]),YED)],lw);crv(c,[(bx-24,by-4),(hx-50,hy-6)],3.4)
    return hx,hy
def sH(t):
    """a colleague"""
    cam=(1.25,Ch((0,960.,1,'hold'),(HOP,1000.,14,'soft'))(t),Ch((0,560.,1,'hold'),(HOP,540.,14,'soft'))(t));x=Ch((0,560.,1,'hold'),(H_,KX-60,18,'soft'))(t);ex=CX-30;s=(x-560);w=t<H_+18;fl,fr,b=stride(s,90.,16.) if w else ((-30.,0.,0.),(30.,0.,0.),0.);fp=abs(sin((t-FLAP)*.8)) if FLAP<=t<FLAP+11 else 0.;hp=clamp((t-HOP)/9.);on=t>=HOP+9
    gq=dict(at=(ex+4,TP-26),face=-1,sit=1.,yaw=.6)
    if t>=GUP: st=EASE['soft'](clamp((t-GUP)/6.));gq=gstep(None,ex+4,GX+34,t,ASIDE,12,TP,face=-1 if t<ASIDE or t>=ASIDE+12 else 1,sit=1-st,yaw=.6)
    if t>=GUP and t<ASIDE: gq['at']=(ex+4,TP-26*(1-st))
    def f(c):
        spot(c,TX,TY+4,230);spot(c,x,TY+2,90) if not on else None;full(c);table(c,False);cup(c,ex,TP);egg(c,ex,TP-26);nestm(c,ex+4,TP)
        lk=dict(yaw=.5,px=.9,py=.3,half=True,mo=.3,brow=.5)
        if PTME<=t<GUP: lk.update(py=.1,brow=.9)
        if t>=GUP: lk.update(brow=1.1,eye=1.1)
        if on: gull(c,gq,t);lk.update(px=.4 if t<TRI else -.3,py=0.,lid=.35 if t>=TRI else 0.,brow=.4,mo=.9);bird(c,ex-4,TP+92-6*(EASE['pop'](clamp((t-HOP-9)/6.))-1)*-3,dict(p=(0,60),c=(0,66),h=(0,4),fl=(-60,-40,0),fr=(70,-40,0),**lk),t,sit=True)
        elif t>=HOP: gull(c,gq,t);bird(c,lerp(x,ex-4,hp),lerp(TY,TP+70,hp)-130*sin(pi*hp),dict(fl=(-20,-30,.3),fr=(40,-40,.4),**lk),t,fl_=.7)
        else:
            gull(c,gq,t);hx,hy=bird(c,x,TY-6*b,dict(fl=fl,fr=fr,**lk),t,fl_=fp)
            if PTME<=t<GUP:   # my turn, isn't it?
                v=t<PTEG;P0=(hx+20,hy+150);P1=(hx+46,hy+112) if v else (ex-44,TP-92);T=one([P0,lp(P0,P1,.5) if not v else (hx+80,hy+170),P1],[20,18,16]);pr(c,[(p,SKN) for p in handp(P1,-2.2 if v else .35,'zeig',1.15,1)],(),5.5);pr(c,[(T,'#24385E')],(),5.5)
        on and t>=SNK and [pr(c,[(p,SKN) for p in handp((ex+72,TP-46+4*sin(t*.6)),-.7,'griff',1.05,1)],(),5.5),spoon(c,ex+88,TP-58+4*sin(t*.6),-1.3,.9)]
    return shot(t,'noon',cam,f,sk=shk(t,((HOP+9,6),)))
def fishy(c,x,y,a=0.,s=1.): c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);pr(c,[(blob([(-58,0),(-20,-24),(34,-14),(60,0),(34,14),(-20,24)]),GRY),(poly([(48,0),(88,-24),(80,0),(88,24)]),GRY)],[(blob([(-60,4),(0,10),(60,4),(60,40,0),(-60,40,0)]),CRM)],5.);F(c,ell(-36,-6,5,5),INKG);c.restore()
def sI(t):
    """whoever sits must eat"""
    cam=(1.7,1000.,560.);ex=CX-30;rn=clamp((t-RAIN)/8.);pal='noon' if t<DRP else 'rain';u=EASE['soft'](clamp((t-FISH)/8.));gx=lerp(TX+430,ex+200,u);st=EASE['snap'](clamp((t-STUF)/4.));sw=clamp((t-SWA)/12.)
    def f(c):
        full(c);table(c,False);cup(c,ex,TP);nestm(c,ex+4,TP);lk=dict(yaw=.5,px=1.,py=.1,half=True,mo=.6,brow=.3,lid=.2)
        if t>=FISH+4: lk.update(brow=1.3,eye=1.2,pr=.6,lid=0.,mo=-.4)
        if t>=STUF+2: lk.update(o=1. if t<SWA else 0.,ang=0.,lid=0. if t<SWA else .5,brow=1.5 if t<SWA else -.2,mo=-.7,h=(0,4+(6 if SWA<=t<SWA+4 else 0)))
        if t>=DRP: lk.update(py=-.8 if t<RAIN else .1,lid=0. if t<RAIN else .55,px=.3)
        hx,hy=bird(c,ex-4,TP+92,dict(p=(0,60),c=(0,66),fl=(-60,-40,0),fr=(70,-40,0),**{'h':(0,4),**lk}),t,sit=True,beak=t<STUF)
        fsh=t<SWA;gq=dict(at=(gx,TP),face=-1,yaw=.85,h=(20+40*st*(t<SWA+4),-12*sm(STUF-6,STUF,t)*(1-sm(SWA+4,SWA+12,t))),open_=.5 if fsh else 0.,wing=.5*(1-u))
        if t>=RAIN+4: gq=dict(at=(lerp(ex+200,ex+150,sm(RAIN+2,RAIN+8,t)),TP),face=-1,sit=sm(RAIN+4,RAIN+9,t),yaw=.7)
        def mf(c_,b): fsh and t<STUF+2 and fishy(c_,b[0]+26,b[1],180)
        gull(c,gq,t,mouthful=mf)
        if STUF+2<=t<SWA: fishy(c,hx+78,hy+66,0,.8)
        if SWA<=t<SWA+14: F(c,ell(hx+4,hy+80+70*sw,30,20),SKN) if 0 else None
        if DRP<=t<RAIN+2: v=(t-DRP)/6.;v<1.3 and (F(c,ell(hx+4,lerp(hy-420,hy-116,min(1,v)),7,11),'#BFE8F2'),v>=1 and [ln(c,[(hx+4+s*10,hy-120),(hx+4+s*26,hy-140)],5.,'#BFE8F2') for s in(-1,1)])
    return shot(t,pal,cam,f,rain=rn,wk=1.+rn)
def pair_(c,t,lk,gq,ex=CX-30,beak=False,fl_=0.): cup(c,ex,TP);nestm(c,ex+4,TP);r=bird(c,ex-4,TP+92,dict(p=(0,60),c=(0,66),h=(0,4),fl=(-60,-40,0),fr=(70,-40,0),half=True,**lk),t,sit=True,beak=beak,fl_=fl_);gull(c,gq,t);return r
def sJ(t):
    """the rain stops, the day too"""
    cam=(lerp(1.1,1.3,sm(J,K,t)),1000.,lerp(520,560,sm(J,K,t)));sl=sm(LEAN,LEAN+14,t);ex=CX-30
    def f(c): spot(c,TX,TY+4,230);full(c);table(c,False);pair_(c,t,dict(yaw=.1 if t<LEAN+10 else .5,px=0. if t<LEAN+10 else .9,py=0. if t<LEAN+10 else .5,lid=.5 if t<LEAN+10 else .2,mo=-.3 if t<LEAN+22 else .4,brow=0. if t<LEAN+10 else .9),dict(at=(ex+150-34*sl,TP),face=-1,sit=1.,yaw=.4,sleep=1. if sl>.7 else 0.,h=(10*sl,24*sl),tilt=.25*sl,lean=-.10*sl))
    return shot(t,'eve',cam,f,sunp=(1560,lerp(470,640,sm(J,K+10,t))))
def chick(c,x,y,s,t):
    """how it might be"""
    c.save();c.translate(x,y);c.scale(s,s);b=3*sin(t*.4);pr(c,[(ell(0,-34+b,40,38),'#FFE9A0')],[(ell(14,-22+b,34,34),'#F2CE6A')],5.);pr(c,[(blob([(38,-34+b),(62+8*sin(t*.8),-60+b),(48,-22+b)]),'#FFE9A0')],(),4.5);pr(c,[(blob([(-24,-56+b,0),(-18,-82+b),(0,-92+b),(18,-82+b),(24,-56+b,0),(0,-50+b)]),RED)],(),4.5);[(F(c,ell(u,-42+b,8,9),'#FFFFFF'),rd(c,ell(u,-42+b,8,9),3.4),F(c,ell(u,-42+b,2.6,2.8),INKG)) for u in(-11,11)];pr(c,[(poly([(-8,-34+b),(8,-34+b),(0,-24+b)]),YEL)],(),4.);pr(c,[(blob([(0,-24+b),(-18,-28+b),(-34,-20+b),(-28,-10+b),(-8,-14+b)]),'#5A3420'),(blob([(0,-24+b),(18,-28+b),(34,-20+b),(28,-10+b),(8,-14+b)]),'#5A3420')],(),4.);[ln(c,[(u,2),(u,14),(u+8,14)],4.5,YED) for u in(-12,10)];c.restore()
def sK(t):
    """nobody would know"""
    ex=CX-30;mn=MOON<=t<TEAR;hx0=ex-4
    if mn:      # the moon has an idea too
        cam=(2.2,1560.,230.)
        def bk(c): v=EASE['soft'](clamp((t-MOON)/10.));c.saveLayer(None,skia.Paint(Alphaf=float(v)));chick(c,1558,262,1.15,t);c.restore()
        return shot(t,'night',cam,lambda c:None,sunp=(1560,230),back=bk)
    cam=(Ch((0,1.35,1,'hold'),(TAKE-4,1.75,12,'soft'))(t),Ch((0,990.,1,'hold'),(TAKE-4,960.,12,'soft'))(t),Ch((0,560.,1,'hold'),(TAKE-4,540.,12,'soft'))(t));tk=EASE['soft'](clamp((t-TAKE)/8.));sp=EASE['soft'](clamp((t-SPU)/8.));cp=t>=CAPF;tc=EASE['soft'](clamp((t-TUCK)/10.))
    def f(c):
        full(c);table(c,False);lk=dict(yaw=.2,px=.2,py=.6,lid=.3,mo=-.4,brow=.6)
        if RMB<=t<TAKE: lk.update(py=.9,brow=1.2)
        if t>=TAKE: lk.update(yaw=.1,px=0.,py=.7,mo=.3,lid=.1)
        if SPU<=t<LKG: lk.update(o=.5,brow=.7,mo=.6)
        if LKG<=t<MOON: lk.update(yaw=.6,px=1.,py=.3 if t<LKG+7 else -.7,o=0.,brow=.9,mo=-.1)
        if t>=TEAR: lk.update(yaw=.1,px=0.,py=.6,o=0.,mo=-.3+.1*sin(t*1.3),brow=1.3,eye=1.12,pr=1.15,blush=.6,lid=0.,tear=clamp((t-TEAR)/10.) if t<TEAR+12 else 0.)
        cup(c,ex,TP);nestm(c,ex+4,TP);x,y=ex-4,TP+92;q=dict(p=(0,60),c=(0,66),h=(0,4),fl=(-60,-40,0),fr=(70,-40,0),half=True,cap=0. if cp else 1.,**lk);hx,hy=bird2(c,x,y,q,t,bare=cp);r=RMB<=t<RMB+10
        r and [crv(c,[(hx-26+j*30,hy+190),(hx-14+j*30,hy+180+3*sin(t*2)),(hx-2+j*30,hy+190),(hx+10+j*30,hy+200)],5.,CRM) for j in range(2)]
        gull(c,dict(at=(ex+116,TP),face=-1,sit=1.,yaw=.4,sleep=1.,h=(10,24+2*sin(t*.12)),tilt=.25,lean=-.10),t)
        if t>=TAKE:
            E=(lerp(hx-20,hx-26,tk),lerp(hy+250,hy+196,tk)+60*tc);sx,sy=lerp(hx+70,hx+92,sp),lerp(hy+230,hy+66,sp)+130*sm(TEAR+4,TEAR+12,t);SL=lambda P0,P1:pr(c,[(one([P0,lp(P0,P1,.5),P1],[20,18,17]),'#24385E')],(),5.5)
            if t<TUCK+8: SL((hx-60,hy+240),(E[0]-24,E[1]+8));egg(c,E[0]+6,E[1],1.,-6,cap=cp and t>=CAPF+8);pr(c,[(p,SKN) for p in handp((E[0]-26,E[1]+6),.1,'griff',1.1,1)],(),5.5)
            if SPU-4<=t<TEAR+12: SL((hx+80,hy+240),(sx+10,sy+26));pr(c,[(p,SKN) for p in handp((sx+8,sy+20),-1.9,'griff',1.1,1)],(),5.5);spoon(c,sx-4,sy-8,-1.9,.95)
            if CAPF<=t<CAPF+8: v=(t-CAPF)/8.;c.save();c.translate(lerp(hx,E[0]+6,v),lerp(hy-70,E[1]-40,v)-40*sin(pi*v));k=lerp(1.,.56,v);c.scale(k,k);pr(c,[(blob([(-50,24,0),(-46,-34),(-20,-62),(20,-62),(46,-34),(50,24,0),(0,32)]),RED)],[(blob([(18,-90,0),(24,40,0),(90,40,0),(90,-90,0)]),REDD)],5.5/k);c.restore()
    return shot(t,'night',cam,f,sunp=(1560,230))
def bird2(c,x,y,q,t,lw=5.5,bare=False):
    """the hood is down"""
    k=keeper(c,dict(q,at=(x,y),arms='no'),t,lw);hx,hy=x+k['h'][0],y+k['h'][1]
    b=blob([(hx-46,hy+84,0),(hx-14,hy+104),(hx+20,hy+104),(hx+52,hy+84,0),(hx+96,hy+150),(hx+132,hy+290,0),(hx+84,hy+276),(hx+30,hy+304,0),(hx-14,hy+284),(hx-70,hy+304,0),(hx-116,hy+286,0),(hx-90,hy+150)]);pr(c,[(b,CRM)],[(rrect(hx-300+i*52,hy-200,26,700,0),RED,.8) for i in range(12)]+[(rrect(hx-300,hy-140+j*56,640,18,0),REDD,.4) for j in range(9)],lw);return hx,hy
def sL(t):
    """tick"""
    if t<M:
        cam=(1.5,980.,570.);ex=CX-30;tk=t>=TIC1;w=t>=WAKE;j=(TIC1<=t<TIC1+4) or (TIC2<=t<TIC2+5)
        def f(c):
            full(c);table(c,False);cup(c,ex,TP);nestm(c,ex+4,TP);q=dict(p=(0,60),c=(0,66),h=(0,4+(-8 if j else 0)),fl=(-60,-40,0),fr=(70,-40,0),half=True,cap=0.,yaw=.1,lid=1. if t<TIC1+2 else 0.,eye=1.2 if tk else 1.,pr=.6 if tk else 1.,brow=1.5 if tk else .2,px=0.,py=.8 if t>=TIC1+4 else 0.,mo=-.3 if t<TIC2 else .5);bird2(c,ex-4,TP+92,q,t);gull(c,dict(at=(ex+116,TP),face=-1,sit=1.,yaw=.4,sleep=0. if t>=TIC2 else 1.,h=(10,24) if not w else (0,0),tilt=.25 if not w else 0.,lean=-.10 if not w else 0.),t);j and [ln(c,[polar((ex,TP-30),a,96),polar((ex,TP-30),a,122)],6.,CRM) for a in(-2.9,-.25,.4,2.7)]
        return shot(t,'morn',cam,f)
    # two heads over an egg
    cam=(2.3,TX,TP-150.);cr=0. if t<CR1 else .3 if t<CR2 else .62 if t<CR3 else 1.;j=3*sin(t*2.4)*any(f<=t<f+5 for f in(CR1,CR2,CR3));op=t>=BRK
    def f(c):
        table(c,False);cup(c,TX,TP,1.35);nestm(c,TX+4,TP,1);y=TP-34
        if not op: egg(c,TX+j,y,1.35,j*.03,cr,cap=True)
        else:
            egg(c,TX,y,1.35,0,peeled=True,cap=True);u=t-BRK
            for i,(vx,vy,a) in enumerate(((-6,-9,0),(7,-10,1),(-9,-4,2),(10,-5,3),(-3,-12,4))): X,Y=TX+vx*min(u,12),min(TP+4+(i%3)*6,y-40+vy*u+1.1*u*u);pr(c,[(poly([polar((X,Y),a+k*2.1+min(u,12)*.3,17) for k in range(3)]),'#F6D9B0')],(),4.)
        lv=t>=LOVE;hm=t>=HMM;lw=4.4
        q=dict(at=(TX-196,TP+330),half=True,cap=0.,yaw=.75,px=1.,py=.55,brow=1.3 if not hm else (.2,.2)[0],eye=1.15,pr=1.1 if not hm else .8,mo=.3+.12*sin(t*1.1) if not lv else .95 if not hm else -.1,blush=1. if op else .4,arms='no',h=(34,10),tilt=.12,c=(10,0),tear=0.);man(c,q,t,lw)
        H1,H2=(TX-92,TP-34+3*sin(t*.9)),(TX+84,TP-20+3*sin(t*.9+1));[pr(c,[(p,SKN) for p in handp(H,a,'sanft',1.35,s)],(),lw) for H,a,s in((H1,-.3,1),)]
        gull(c,dict(at=(TX+190,TP+40),face=-1,yaw=.7,h=(40,10),tilt=.12),t,lw)
    return shot(t,'morn',cam,f,sk=shk(t,((CR1,2),(CR2,3),(CR3,4),(BRK,5))))
def sN(t):
    """well"""
    cam=(2.3,TX+20,TP-170.);gl=t>=GLP;dn=sm(OPN-6,OPN+2,t)*(1-sm(GLP,GLP+4,t));lm=(t-LMP)/14. if LMP<=t<LMP+14 else None
    def f(c):
        lw=4.4;table(c,False);cup(c,TX,TP,1.35);nestm(c,TX+4,TP,1);gl or egg(c,TX,TP-34,1.35,0,peeled=True,cap=True)
        q=dict(at=(TX-196,TP+330),half=True,cap=0.,yaw=.75,px=1.,py=.55 if t<GLP else (.5 if t<STR else .2),brow=.2 if t<GLP else 1.8,eye=1.15 if t<GLP else 1.35,pr=.8 if t<GLP else .5,mo=-.1 if t<GLP else -.2,h=(34,10),tilt=.12,c=(10,0),arms='no',blush=1.*(t<GLP));man(c,q,t,lw)
        gull(c,dict(at=(TX+190,TP+40),face=-1,yaw=.7,h=(40+50*dn,10+40*dn),tilt=.12+.4*dn,open_=1.*(OPN-2<=t<GLP+3),lump=lm),t,lw,mouthful=lambda c_,b: GLP<=t<GLP+3 and egg(c_,b[0]+14,b[1]+44,1.2,.5,peeled=True))
        if gl: u=min(1.,(t-GLP)/9.);c.save();c.translate(TX+6,lerp(TP-120,TP-40,u*u));c.rotate(24*(1-u)*sin(t));c.scale(.75,.75);pr(c,[(blob([(-34,0,0),(-28,-34),(0,-54),(28,-34),(34,0,0),(0,8)]),RED)],[(blob([(10,-60,0),(14,20,0),(60,20,0),(60,-60,0)]),REDD)],5.5);c.restore()
    return shot(t,'morn',cam,f)
def sO(t):
    """every egg needs somebody"""
    cam=(Ch((0,1.6,1,'hold'),(STEP-2,1.35,12,'soft'))(t),Ch((0,960.,1,'hold'),(STEP-2,950.,12,'soft'))(t),Ch((0,500.,1,'hold'),(STEP-2,430.,12,'soft'))(t));ex=CX-30;x0,y0=ex-4,TP+92;hy=y0-428+70;u1=clamp((t-STEP)/10.);on=t>=STEP+10;st=sm(NEST,NEST+6,t);pk=PL2-5<=t<PL2+3;ow=t>=OW2
    def f(c):
        full(c);table(c,False);cup(c,ex,TP);nestm(c,ex+4,TP)
        tw=TWI<=t<LKC and (t//2)%2;q=dict(p=(0,60),c=(0,66),h=(0,4+(6 if on else 0)),fl=(-60,-40,0),fr=(70,-40,0),half=(2 if ow else True),cap=0.,yaw=.35 if t<LKC else 0.,px=.8 if t<LKC else 0.,py=.2 if t<LKC else 0.,eye=1.2 if t<LKC else 1.,pr=.5 if t<LKC else .8,lid=.18 if tw else (0. if t<LKC else .5),brow=1.4 if t<LKC else -.1,mo=-.3+.2*tw)
        if on: q.update(sq=.97)
        if OW2<=t<OW2+8: q.update(eye=1.3,pr=.45,brow=1.7,lid=0.,o=.7)
        bird2(c,x0,y0,q,t)
        gx,gy=(ex+130,TP) if t<STEP else (lerp(ex+130,x0+8,u1),lerp(TP,hy-88,u1)-90*sin(pi*u1));gq=dict(at=(gx,gy+(30*st)),face=-1,sit=st,yaw=.6 if t<NEST+8 or pk else .12,wing=.8*sin(pi*u1) if not on else 0.,lean=.06*sin(t*1.7)*(NEST+4<=t<NEST+13))
        if PL2-6<=t<OW2+9: v=sm(PL2-6,PL2,t)*(1-sm(OW2+1,OW2+7,t));gq.update(h=(40*v,176*v),tilt=.8*v,yaw=.8,open_=.6*(PL2-3<=t<PL2+1))
        def mf(c_,b): OW2<=t<OW2+9 and pr(c_,[(blob([(b[0]-20,b[1]-10,0),(b[0]+16,b[1]-16),(b[0]+52,b[1]+2),(b[0]+44,b[1]+22),(b[0]+4,b[1]+14)]),'#5A3420')],(),4.5)
        if t>=OW2+9: nestm(c,x0+8,hy-84)
        gull(c,gq,t,mouthful=mf)
    o=shot(t,'morn',cam,f,sk=shk(t,((OW2,5),)))
    if t>=IRIS: k,cx,cy=cam;r=lerp(1200,0,sm(IRIS,DK-2,t)**.75);r=r if r>74 or t>DK-9 else 74;o=iris(o,(x0-34-cx)*k+960,(hy-196-cy)*k+540,r)
    return o
def frame(t):
    if t>=DK: return np.full((H,W,3),(58,33,20),np.uint8)
    for f,n in((O,sO),(N,sN),(L,sL),(K,sK),(J,sJ),(I_,sI),(H_,sH),(G,sG),(F_,sF),(E_,sE),(D,sD),(C,sC),(B,sB),(A,sA)):
        if t>=f: return n(t)
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'gu_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/gu1.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/gu1.jpg',frame,[int(x) for x in sys.argv[1:]],860,3)
