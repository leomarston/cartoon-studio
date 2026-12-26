"""lo1.py: Leftovers 1, "Eight Arms". Four heroes would rather save the world than wash up. python3 lo1.py 10 40 .. -> /tmp/lo1.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/left']
from lo_set import *
T_='/home/claude/test/'
A=0;TOPC=26;B=44;C=72;TCH=78;LOOKM=88;PNTM=100
D=118;ARR=134;HND=142;TWG=148;FALLM=162;E_=178;POP1=182;GRABP=188;POP2=194;BACK=199;SEEP=206
G=214;RN=222;SPR=234;H_=248;CRK=254;WND=262;PUN=270;UPA=273;BLW=284;DOWN=292;LASTC=304
I_=314;AL2=332;J=342;J1,J2,J3,J4=342,351,360,369;JMP=378;K=392;KL=424;L1,L2_,L3,L4=430,434,438,448
M_=462;SWG=470;SLM=480;N_=488;PULL=492;BNK=500;O=510;ZP1,ZP2=516,522;P_=532;WIP=542;Q=558;TIE=566;POSE=580
R=602;SNL=636;S=664;DOOR=670;EGG1,EGG2=682,688;LITE=700;ROAR=704
U=724;NOSE=728;ZN=740;V=758;V1,V2,V3,V4=758,774,790,806;CRN=824
W_=846;TH1=852;TH2=868;IDEA=884;X=892;PULLO=896;SEEK=910;HORR=916;STARS=930;SPG=942
Y=952;TOOL=958;Z=986;Z2=1012;Z3=1044;Z4=1066;TINY=1084;BLK1=1092;CLN=1110;SOF=1136;SNF=1156;LKL=1164;UPS=1178;DROPF=1190
OUT=1206;DRIP=1218;BPOP=1232;BRET=1240;TNOS=1256;OLK=1266;IRIS=1282;END=1306
def CUT(t,v): return (t-1,v,1,'hold')
def P(w,x,y=FY+40,**k): q=dict(K0,**rest(w));w=='paw' and q.update(kr='faust',ar=pi/2);q.update(at=(float(x),float(y)));q.update(k);return q
WI=dict(paw=0,gus=1,mag=2,blip=3)
BLINK=(60,112,208,300,336,418,528,592,650,720,840,886,1098,1150,1226,1262)
def act(w,q,t):
    q=dict(q);y=1.3*sin(t*.22+WI[w]*1.7);q['h']=(q['h'][0],q['h'][1]+y)
    for f in BLINK:
        f+=WI[w]*5
        if f<=t<f+4 and max(q['lid'])<.9 and not q['ex']: q['lid']=(1.,1.) if t in(f+1,f+2) else (max(.6,q['lid'][0]),max(.6,q['lid'][1]))
    return q
def go(c,w,K_,t,lw=7.,**k): return hero(c,w,act(w,K_(t) if callable(K_) else K_,t),lw,t,**k)
def run(w,t,x0,x1,a,b,y=FY+40,st=4.,**k):
    """small legs, quick"""
    u=clamp((t-a)/float(b-a));d=1 if x1>x0 else -1;x=lerp(x0,x1,u);ph=(t-a)/st*pi;bw=HE[w]['bw'];q=P(w,x,y,face=d,b=(6,-7*abs(sin(ph))),fl=(-bw*.4+22*cos(ph),-16*max(0,sin(ph)),.4*sin(ph)),fr=(bw*.4-22*cos(ph),-16*max(0,-sin(ph)),-.4*sin(ph)),hl=(-34-14*cos(ph),-62),hr=(34+14*cos(ph),-62) if w!='paw' else (70+10*cos(ph),-92),cape=.9);q.update(k);return q
def mtx(k,cx,cy,sk=(0,0),r=0.): m=skia.Matrix();m.setAll(k,0,960-cx*k+sk[0],0,k,540-cy*k+sk[1],0,0,1);r and m.postRotate(r,960,540);return m
def shk(t,L_):
    s=[0.,0.]
    for f,a in L_:
        if f<=t<f+12: e=a*math.exp(-(t-f)/3.4);s[0]+=e*(.45 if (t-f)%4<2 else -.45);s[1]+=e*(1 if (t-f)%2==0 else -1)
    return s
_BM={}
def bm(name,s,x0,y0,w,h,f):
    if name not in _BM:
        if len(_BM)>3: _BM.pop(next(iter(_BM)))
        S_=skia.Surface(int(w*s),int(h*s));c=S_.getCanvas();c.scale(s,s);c.translate(-x0,-y0);f(c);_BM[name]=(S_.makeImageSnapshot(),s,x0,y0)
    return _BM[name]
SM=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def bg(c,name,f,s=1.,x0=-400,y0=-400,w=4200,h=1700): im,s,x0,y0=bm(name,s,x0,y0,w,h,f);c.save();c.translate(x0,y0);c.scale(1/s,1/s);c.drawImage(im,0,0,SM);c.restore()
def flat(c,kind='dirt'): bg(c,'flat_'+kind,dict(dirt=lambda c_:room(c_),night=lambda c_:room(c_,False,True),clean=lambda c_:room(c_,True))[kind])
def town(c,hour='tag',half=.5): bg(c,'city_%s'%hour,lambda c_:city(c_,hour,half),.8,-600,-1000,5200,2300)
def pic(f,m=None,clear='#1D1233'):
    S_=skia.Surface(W,H);c=S_.getCanvas();c.clear(skia.Color(*[int(clear[i:i+2],16) for i in(1,3,5)]));m is not None and c.setMatrix(m);f(c);return S_.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
def sh(c,x,y,w): F(c,ell(x,y+4,w,w*.16),INK,.22)
def star(c,x,y,r,a=0.,cl='#FFFFFF',n=8): p=poly([polar((x,y),a+i*pi/n,r if i%2==0 else r*.45) for i in range(2*n)]);F(c,p,cl);rd(c,p,6)
def puffs(c,x,y,u,n=9,r=90.,cl='#FFFFFF',sq=.6): G_=Pic(c,6,(1,1.2),INK);0<=u<1 and G_.group([(ell(x+cos(i*2*pi/n+.3)*r*(.5+1.1*u),y+sin(i*2*pi/n+.3)*r*sq*(.5+1.1*u),r*.42*(1-u)+1,r*.38*(1-u)+1),cl) for i in range(n)])
def zoomlines(c,cl,t,n=34,r0=620,a_=.9): R_x=random.Random(t//2);[Pg(c,[polar((960,540),a,r0*R_x.uniform(.8,1.15)),polar((960,540),a-w,1300),polar((960,540),a+w,1300)],cl,a_) for a in[R_x.uniform(0,2*pi) for _ in range(n)] for w in[R_x.uniform(.01,.035)]]
def poof(c,x,y,u):
    """there he goes"""
    if 0<=u<1:
        for i in range(10): a=i*.63;r=(30+110*u)*(1 if i%2 else .7);s=22*(1-u)+2;c.save();c.translate(x+cos(a)*r,y-120+sin(a)*r);c.rotate(45*u*(i%3));p=rrect(-s,-s,2*s,2*s,3);F(c,p,('#8A3BE8','#4BE3FF')[i%2]);rd(c,p,5*(1-u)+.5);c.restore()
PX,PYY=SKX-0.,SKY_-6                        # where the pile stands
def swayf(t): return .4*sin(t*.09)+.25
FLAT_=dict(lid=(.42,.42),m=M(18,0,-.15),brow=-.1)
# ------------------------------------------------------------------ on the sofa, and a pile
def sA(t):
    y=Ch((0,470.,1,'hold'),(4,10.,TOPC-4,'soft'),(TOPC+4,60.,12,'soft'))(t);k=Ch((0,2.0,1,'hold'),(TOPC,1.7,14,'soft'))(t);m=mtx(k,PX,y);wb=.25+.75*sm(TOPC-4,TOPC+4,t)*sin(t*.5)*.8
    def f(c):
        flat(c);pile(c,PX,PYY,t,.9,wb)
        for i in range(2): a=t*(.33+.1*i)+i*3;x,y_=PX+120*cos(a)+30*sin(a*2.3),40+80*sin(a*1.4)+i*60;F(c,ell(x,y_,7,5),INK);[F(c,ell(x+s*6,y_-7,6,4),'#FFFFFF',.7) for s in(-1,1)]
    return pic(f,m)
SFX=dict(gus=250.,paw=450.,blip=665.,mag=868.);SFY=FY-92.
def sB(t):
    """eight eyes, one thought"""
    ey=.7*sin(t*.32)
    def f(c):
        flat(c);sofa(c)
        for w in('gus','blip','mag','paw'):
            KQ=Ch((B,P(w,SFX[w],SFY,**{**FLAT_,**E(.42,.8,-.25)},yaw=.6,h=(0,0)),1,'hold'),(B+10,lambda s,w=w:P(w,SFX[w],SFY,**{**FLAT_,**E(.36,.75,-.4+.3*sin(s*.5))},yaw=.6,tilt=.05*sin(s*.5)),6,'soft'))
            if t>=C:
                n=TCH if w!='mag' else 999;up_=dict(gus=(36.,-150.),blip=(30.,-158.),paw=(34.,-168.),mag=(30.,-160.))[w];a_=dict(gus=-2.1,blip=-2.0,paw=-2.6,mag=-2.)[w]
                NQ=dict(m=M(20,0,.9),lid=(.0,.0),px=.0,py=.35,brow=.7,yaw=.35,hr=up_,kr='zeig',ar=a_,br=1,b=(0,0))
                if w=='paw': NQ.update(sq=.86,m=M(20,0,.9,sh=0),hr=(80.,-176.),ar=pi+.12,kr='zeig')
                KQ=Ch((C-1,P(w,SFX[w],SFY,**{**FLAT_,**E(.42,.8,-.25)},yaw=.6),1,'hold'),(n-2,P(w,SFX[w],SFY,**NQ),4,'snap'),(LOOKM,P(w,SFX[w],SFY,**{**NQ,**dict(px=1. if w!='mag' else -1.,py=0.,yaw=.7 if w!='mag' else -.5)}),5,'pop'))
                if w=='mag': KQ=Ch((C-1,P(w,SFX[w],SFY,**{**FLAT_,**E(.42,.8,-.25)},yaw=.6),1,'hold'),(TCH+3,P(w,SFX[w],SFY,m=M(12,0,-.1),yaw=-.5,**{**E(.1,-.9,.0),**dict(brow=.6)}),5,'pop'),(LOOKM+3,P(w,SFX[w],SFY,m=M(14,.3,-.5),yaw=-.6,h=(0,-6),**{**E(-.1,-1.,.0,.6),**dict(brow=1.2,eye=1.15)}),4,'pop'),(PNTM-4,P(w,SFX[w],SFY,m=M(20,0,-.9),yaw=-.1,**{**E(.4,.0,.7),**dict(brow=.3,ang=-.6)},h=(0,12)),6,'soft'))
            go(c,w,KQ,t)
        sofa(c,False)
        if PNTM-6<=t: # it's him
            F(c,ell(0,0,1,1),INK)
    k=Ch((B,1.55,1,'hold'),(C,1.62,8,'soft'),(LOOKM,1.75,14,'soft'))(t);cx=Ch((B,560.,1,'hold'),(LOOKM,640.,14,'soft'),(PNTM-4,720.,8,'soft'))(t);return pic(f,mtx(k,cx,FY-245))
MX0,MX1=1500.,PX-430.
def sD(t):
    """every one tries it his own way"""
    x=lerp(1320,MX1,EASE['soft'](clamp((t-D)/float(ARR-D))));st=Ch((0,0.,1,'hold'),(TWG,13.,10,'lin'))(t)
    def f(c):
        flat(c);pile(c,PX,PYY,t,.9,swayf(t)-.5*math.exp(-abs(t-TWG-4)/6.),.3*math.exp(-max(0,t-TWG)/5.)*(t>=TWG),shake=1.2*(HND+2<=t<TWG+12))
        sh(c,x,FY+40,46)
        if t<ARR: go(c,'mag',run('mag',t,1320,MX1,D,ARR,m=M(18,0,-.7),brow=.2,ang=-.5,**E(.35,.8,-.3)),t)
        else:
            z=min(13,int(st));fl_=EASE['fall'](clamp((t-FALLM)/8.))
            KM=Ch((ARR-1,P('mag',MX1,m=M(16,0,-.5),yaw=.6,**E(.2,.8,-.6)),1,'hold'),(HND-4,P('mag',MX1,m=M(14,0,-.2),yaw=.6,b=(6,0),hr=(74,-120),kr='offen',br=1,**{**E(.1,.9,-.6),**dict(brow=.6)}),6,'soft'),(TWG-2,P('mag',MX1,m=M(20,1.,-.6),yaw=.5,sq=1.1,b=(-6,-4),hl=(-60,-140),hr=(70,-150),kl='offen',kr='offen',bl=-1,br=1,**{**E(-.2,.9,-.4,.5),**dict(brow=1.5,eye=1.2)}),3,'snap'),(TWG+8,P('mag',MX1,m=M(22,0,0,sh=1),yaw=.1,tilt=.12,hl=(-56,-100),hr=(56,-100),kl='offen',kr='offen',bl=-1,br=1,ex='swirl'),5,'pop'))
            q=act('mag',KM(t),t);q['stuff']=z;c.save();c.translate(MX1,FY+40);c.rotate(-96*fl_);c.translate(-MX1,-FY-40);hero(c,'mag',q,7.,t);c.restore()
            if TWG-3<=t<TWG+9:   # everything that's fork or spoon
                R_x=random.Random(5)
                for i in range(12): u=clamp((t-TWG+3-i*.6)/5.);p0=(PX+R_x.uniform(-260,200),PYY-R_x.uniform(40,420));p1=(MX1+R_x.uniform(-50,60),FY-150+R_x.uniform(-60,50));0<u<1 and (c.save(),c.translate(*lp(p0,p1,u*u)),c.rotate(t*50+i*40),spoonlike(c,i%4,1.),c.restore())
            if t>=FALLM+7: puffs(c,MX1-110,FY+30,(t-FALLM-7)/9.,9,110.,'#F3E3C4')
    return pic(f,mtx(.94,1900,405,shk(t,((TWG,14),(FALLM+7,22)))))
BX=PX-420.
def sE(t):
    def f(c):
        flat(c);n_=8 if not(GRABP+2<=t<BACK) else 7;pile(c,PX,PYY,t,.9,swayf(t)+.5*math.exp(-abs(t-BACK-2)/4.)*sin(t),upto=n_)
        top=(PX+6+(swayf(t))*150*.9,PYY-560*.9)
        if POP1<=t<POP2:
            KB=Ch((POP1-1,P('blip',BX,m=M(12,0,.6),yaw=.6,sq=1.2),1,'hold'),(POP1+1,P('blip',BX,m=M(14,0,.8),yaw=.6),4,'pop'),(GRABP-2,P('blip',BX,m=M(15,.4,.9),yaw=.6,hr=(56,-140),kr='griff',br=1),4,'pop'));sh(c,BX,FY+40,42);go(c,'blip',KB,t,hand=(lambda c_,o:(c_.save(),c_.translate(o[1][0][0]+6,o[1][0][1]-30),dish(c_,'tasse',.9,'#9BE0FF','#7C9A3E',6),c_.restore())) if t>=GRABP else None)
        if t>=BACK+1:
            KB=Ch((BACK,P('blip',BX,m=M(16,.5,1.),yaw=.1,hl=(-60,-150),hr=(60,-150),kl='offen',kr='offen',bl=-1,br=1,sq=1.15),1,'hold'),(BACK+2,P('blip',BX,m=M(18,.6,1.),yaw=.2,hl=(-42,-70),hr=(42,-70),kl='griff',kr='griff',al=.4,ar=pi-.4),4,'pop'),(SEEP-2,P('blip',BX,m=M(12,.3,-.6),yaw=.6,h=(0,-6),tilt=-.12,lid=(-.2,-.2),eye=1.15),4,'pop'),(SEEP+3,P('blip',BX,m=M(12,0,-.8),yaw=.5,lid=(.5,.5),h=(0,8)),4,'soft'));sh(c,BX,FY+40,42);go(c,'blip',KB,t)
        poof(c,BX,FY+40,(t-POP1)/7.);poof(c,BX,FY+40,(t-POP2)/7.);poof(c,BX,FY+40,(t-BACK)/7.)
        if BACK-1<=t<BACK+6: poof(c,top[0],top[1]+90,(t-BACK+1)/7.)
    return pic(f,mtx(.94,1900,405))
def shroom(c,x,y,s,cl): G_=Pic(c,5,(.8,1.2),INK);c.save();c.translate(x,y);c.scale(s,s);G_.group([(blob([(-9,0,0),(-7,-30),(7,-30),(9,0,0)]),'#FFF6E6')]);G_.group([(blob([(-32,-26,0),(-24,-54),(0,-64),(24,-54),(32,-26,0),(0,-22)]),cl)],[(ell(-10,-46,7,6),'#FFFFFF'),(ell(12,-38,5,4),'#FFFFFF')]);c.restore()
def sG(t):
    x=BX-20;rn=sm(RN,RN+4,t)*(1-sm(SPR+4,SPR+10,t))
    def f(c):
        flat(c);pile(c,PX,PYY,t,.9,swayf(t))
        cx_,cy_=lerp(x,PX,EASE['soft'](clamp((t-G-2)/9.))),lerp(FY-250,-130,EASE['soft'](clamp((t-G-2)/9.)))
        L_=[(PX-210,PYY-150,1.1),(PX+150,PYY-230,1.),(PX-60,PYY-330,.8),(PX+250,PYY-120,1.2),(PX-130,PYY-60,.9),(PX+60,PYY-420,.9),(PX+90,PYY-70,1.)]
        for i,(a,b,s) in enumerate(L_): u=EASE['pop'](clamp((t-SPR-i*1.2)/5.));u>0 and shroom(c,a,b,s*u*1.25,('#FF4F5E','#8FD36B','#FF8FB1')[i%3])
        sh(c,x,FY+40,42);KG=Ch((G-1,P('gus',x,m=M(16,0,.4),yaw=.6,wea=None,hl=(-40,-60),**E(.2,.8,-.4)),1,'hold'),(G+3,P('gus',x,m=M(14,0,.6),yaw=.6,wea=None,hr=(52,-150),kr='offen',br=1,brow=.6,**E(.1,.8,-.9)),5,'pop'),(SPR+2,P('gus',x,m=M(15,.6,-.6),yaw=.6,wea=None,hr=(44,-100),kr='offen',br=1,brow=1.3,**E(-.2,.8,-.6,.6)),4,'pop'),(SPR+8,P('gus',x,m=M(16,0,-.9),yaw=.4,wea=None,brow=.5,ang=-.7,h=(0,8),**E(.5,.4,.3)),5,'soft'));go(c,'gus',KG,t)
        cloud(c,cx_,cy_,lerp(.92,2.1,EASE['soft'](clamp((t-G-2)/9.))),'regen' if t>RN-2 else 'wolke',t,6.,rn*3.4 if rn>.02 else 0.)
    return pic(f,mtx(.94,1900,405))
def sH(t):
    x=PX-400
    def f(c):
        flat(c);up_=PUN<=t<DOWN;d=t-UPA
        if t<PUN: pile(c,PX,PYY,t,.9,swayf(t))
        elif up_: v=30+d*70 if t<BLW else 1400-190*(t-BLW)*1.0;Y=PYY-max(0,v);pile(c,PX,Y,t,.9,swayf(t),1.6)
        else: pile(c,PX,PYY,t,.9,swayf(t)+.6*math.exp(-(t-DOWN)/5.)*sin(t*1.2),1.2*math.exp(-(t-DOWN)/3.))
        if t>=LASTC-6: u=clamp((t-LASTC+6)/6.);c.save();c.translate(PX+4+swayf(t)*140,lerp(-300,PYY-572*.9,u*u));dish(c,'teller',.8,'#FFD66B','#8C5A3A',6);c.restore()
        sh(c,x,FY+40,46);wd=EASE['big'](clamp((t-WND)/float(PUN-WND-1)))
        KP=Ch((H_-1,P('paw',x-30,yaw=.6,m=M(18,0,.6),ang=.6,brow=-.2,**E(.15,.7,-.4)),1,'hold'),(CRK-2,P('paw',x-30,yaw=.6,m=M(20,0,.8),ang=.7,brow=-.2,hr=(58,-104),kr='faust',ar=-.6,hl=(36,-86),kl='griff',al=.1,bl=1,**E(.2,.8,-.4)),5,'pop'),(WND,P('paw',x-50,yaw=.5,m=M(22,.5,-.2),ang=.9,brow=-.3,b=(-20,6),tilt=-.16,hr=(-96,-120),kr='faust',ar=pi-.2,br=1,hl=(50,-110),kl='flach',al=-.2,cape=.6,fl=(-44,0,0),fr=(30,-14,-.3),**E(.1,.9,-.3)),7,'soft'),
         (PUN-2,P('paw',x+40,yaw=.7,m=M(24,1.,.2),ang=1.,brow=-.3,b=(30,4),tilt=.14,big=1.25,hr=(190,-168),kr='faust',ar=-.25,br=-1,hl=(-50,-90),kl='faust',cape=1.,fl=(-60,0,0),fr=(40,0,0),**E(.1,.9,-.3)),3,'snap'),(BLW-4,P('paw',x+10,yaw=.5,m=M(9,.35,.2),ang=.2,brow=.3,hr=(72,-150),kr='faust',ar=-1.5,br=-1,**E(.45,.6,.0)),6,'pop'),(BLW+3,P('paw',x+10,yaw=.5,m=M(20,0,.9),brow=.4,cheek=1.,hr=(80,-120),kr='faust',ar=-1.2,br=-1,**E(.45,.6,.2)),5,'soft'),
         (DOWN-3,P('paw',x+10,yaw=.6,m=M(12,.3,-.6),brow=1.2,h=(0,-4),**E(-.2,.8,-.9,.6)),4,'pop'),(LASTC,P('paw',x+10,yaw=.5,m=M(18,0,-.8),brow=.2,ang=.3,h=(0,8),**E(.5,.6,-.3)),5,'soft'))
        go(c,'paw',KP,t)
        if PUN<=t<PUN+5: star(c,PX-170,PYY-140,190*(1-(t-PUN)/6.)+40,.2,'#FFE95C')
        if DOWN<=t<DOWN+9: puffs(c,PX,PYY-20,(t-DOWN)/9.,12,240.,'#F3E3C4',.4)
    return pic(f,mtx(.94,1900,405,shk(t,((PUN,34),(DOWN,30),(LASTC,8)))))
# ------------------------------------------------------------------ somebody needs us!
def quad(c,L,t):
    """the picture in four strips"""
    for i,(cl,cd,f) in enumerate(L):
        c.save();x0=i*480;c.clipRect(skia.Rect.MakeXYWH(x0,0,480,1080));R_(c,x0,0,480,1080,cl);[Pg(c,[(x0+240,560),polar((x0+240,560),t*.05+k*pi/6,1200),polar((x0+240,560),t*.05+k*pi/6+pi/12,1200)],cd) for k in range(12)];c.save();c.translate(x0+240,900);c.scale(2.1,2.1);f(c);c.restore();c.restore();i and R_(c,x0-5,0,10,1080,INK)
def sI(t):
    if t<AL2:
        def f(c):
            flat(c);pile(c,PX,PYY,t,.9,swayf(t)+.1*sin(t*.9));alarm(c,1700,-60,True,t);PZ=dict(gus=(1250,'regen'),paw=(1470,None),blip=(1720,None),mag=(1950,None))
            for w,(x,_) in PZ.items(): sh(c,x,FY+40,44);j=EASE['pop'](clamp((t-I_-4-WI[w])/6.));go(c,w,P(w,x,m=M(16,0,-.7) if t<I_+5+WI[w] else M(26,.8,1.),yaw=.2 if t<I_+5+WI[w] else 0.,brow=.2 if t<I_+5+WI[w] else 1.2,b=(0,-10*j*(1-j)*4),wea='sonne' if j>.5 else 'regen',rain=0.,cheek=j,**(E(.45,.3,.3) if t<I_+5+WI[w] else E(-.2,.0,-1.,1.1))),t)
            R_(c,-400,-400,4200,1700,'#FF3B4E',0,.10+.08*sin(t*.8))
        return pic(f,mtx(.98,1660,432))
    def f(c):
        ST=lambda w,**k:(lambda c_:go(c_,w,P(w,0,0,**{**dict(ex='star',m=M(26,.9,1.),cheek=1.,brow=1.,hl=(-58,-118+6*sin(t*.9)),hr=(58,-118+6*sin(t*.9+1)),kl='faust',kr='faust',bl=-1,br=1,h=(0,-6*abs(sin(t*.7+WI[w])))),**k}),t))
        quad(c,[('#5CD6FF','#8FE6FF',ST('gus',wea='sonne')),('#FFD23C','#FFE27A',ST('paw',hr=(74,-140),ar=-1.2,kr='faust')),('#C6B5FF','#DDD2FF',ST('blip')),('#FF9AB5','#FFBACD',ST('mag'))],t)
    return pic(f)
def sJ(t):
    """four poses. it takes less than two seconds, they've practised"""
    if t<JMP:
        i=min(3,(t-J)//9);d=(t-J)%9 if t<J4+9 else 8;w=('paw','gus','mag','blip')[i];cl,cd=(('#FF4F7B','#FF7D9E'),('#1FB5AE','#4FD3CB'),('#E93B3B','#FF6B5E'),('#6322B4','#8A3BE8'))[i];u=EASE['pop'](clamp(d/4.))
        PO=dict(paw=dict(yaw=.6,ang=.9,brow=-.2,m=M(24,.5,.9),hr=(158,-132),kr='faust',ar=-.4,br=-1,big=1.35,hl=(-44,-86),kl='faust',al=.6,cape=1.,fl=(-48,0,0),fr=(44,0,0),tilt=-.08),gus=dict(yaw=.0,ang=.9,brow=-.2,m=M(20,0,-.4),hl=(-66,-190),hr=(66,-190),kl='offen',kr='offen',bl=-1,br=1,wea='blitz',zap=1. if d%4<2 else 0.,cape=.8,fl=(-40,0,0),fr=(40,0,0)),
         mag=dict(yaw=-.3,ang=.8,brow=-.2,m=M(24,0,.8),hl=(-52,-84),kl='faust',al=.5,hr=(104,-150),kr='zeig',ar=-1.1,br=1,fl=(-46,0,0),fr=(40,0,0),tilt=.08,stuff=5),blip=dict(yaw=.4,ang=.7,brow=.3,m=M(16,.4,.9),hl=(-70,-120),hr=(70,-120),kl='stop',kr='stop',bl=-1,br=1,b=(0,-40),fl=(-30,-44,.5),fr=(30,-36,.4)))[w]
        def f(c):
            burst(c,cl,cd,t,16);c.save();c.translate(960,940);k=3.3*lerp(.7,1.,u);c.scale(k,k);c.rotate((1-u)*-14);go(c,w,P(w,0,0,**PO),t,6.);c.restore()
            if d<3: zoomlines(c,'#FFFFFF',t,26,600,.9)
        return pic(f)
    # out of the window
    def f(c):
        flat(c);pile(c,PX,PYY,t,.9,swayf(t)+.4*sin(t*.8))
        for i,w in enumerate(('paw','gus','mag','blip')):
            u=clamp((t-JMP-i*2)/7.)
            if 0<u<1: x,y=lerp(1250,PX,u),lerp(FY-80,300,u)-260*sin(pi*u);c.save();c.translate(x,y);c.scale(lerp(1.1,.42,u),lerp(1.1,.42,u));c.rotate(34);go(c,w,P(w,0,60,yaw=.7,m=M(24,.9,1.),ang=.4,hr=(96,-150),kr='faust',ar=-.6,br=1,hl=(-40,-60),cape=1.2,fl=(-34,-10,.8),fr=(4,-6,.8)),t,8.);c.restore()
    return pic(f,mtx(1.1,1900,400,shk(t,((JMP+7,8),))))
# ------------------------------------------------------------------ the monster
OX,OY=TWX,-20.
def oarms(t,m='hug'):
    """where they are when he works"""
    s=lambda i,a=1.,f=.5:a*sin(t*f+i*1.9);A_=[]
    if m=='hug': # four hold on, four rub
        A_=[[(-70,110),(-190,190),(-300+s(0,26),110+s(1,40)),(-210+s(0,90),20+s(1,30))],[(70,110),(190,190),(310+s(2,26),130+s(3,40)),(200+s(2,90),50+s(3,30))],[(-100,80),(-280,60),(-330,-90),(-230+s(4,80),-170+s(5,30))],[(100,80),(280,60),(330,-90),(230+s(6,80),-190+s(7,30))],
             [(-50,120),(-160,300),(-280,330),(-262,430)],[(50,120),(160,300),(280,330),(262,430)],[(-90,30),(-250,-40),(-330,-260),(-260,-330)],[(90,30),(250,-40),(330,-260),(260,-330)]]
    if m=='steh': A_=[[(-70,110),(-190,210+s(0,8)),(-310,200),(-400,90+s(0,24))],[(70,110),(190,210+s(1,8)),(310,200),(400,90+s(1,24))],[(-100,80),(-270,60),(-360,-80),(-300,-200+s(2,24))],[(100,80),(270,60),(360,-80),(300,-200+s(3,24))],[(-40,120),(-90,250),(-200,300),(-320,296)],[(40,120),(90,250),(200,300),(320,296)],[(-60,115),(-160,240),(-280,300),(-430,300)],[(60,115),(160,240),(280,300),(430,300)]]
    if m=='tot': A_=[[(-70,110),(-190,220),(-330,250),(-470,250)],[(70,110),(190,220),(330,250),(470,250)],[(-100,80),(-260,140),(-400,210),(-520,190)],[(100,80),(260,140),(400,210),(520,190)],[(-40,120),(-90,250),(-200,280),(-340,280)],[(40,120),(90,250),(200,280),(340,280)],[(-60,115),(-160,240),(-250,280),(-420,284)],[(60,115),(160,240),(250,280),(420,284)]]
    return A_
def cars(c,t):
    for i,(x0,v,cl) in enumerate(((1500,-34,'#FF4F5E'),(2300,38,'#FFD23C'),(1100,-26,'#4BE3FF'),(2700,30,'#8FE3B0'))): x=x0+v*(t-K);y=FY+90+(i%2)*110;G_=Pic(c,7,(1,1.2),INK);G_.group([(rrect(x-90,y-50,180,46,14),cl),(blob([(x-56,y-46,0),(x-40,y-92),(x+40,y-92),(x+56,y-46,0)]),cl)],[(rrect(x-100,y-20,200,30,0),mixc(cl,INK,.25)),(rrect(x-34,y-82,30,30,4),'#DFF6FF'),(rrect(x+4,y-82,30,30,4),'#DFF6FF')]);[G_.group([(ell(x+s*52,y-4,20,20),'#3A3560')],[(ell(x+s*52,y-4,8,8),'#C9D6E8')]) for s in(-1,1)]
def sK(t):
    if t<KL:
        z=1.-.0*t
        def f(c): town(c);y=OY+10*sin(t*.3);octo(c,dict(at=(OX,y),A=oarms(t),front=4,px=.0,py=.5,ang=.8,m=M(44,.5,-.8),brow=-.2,yaw=.1*sin(t*.3)),10.,t);cars(c,t)
        return pic(f,mtx(Ch((K,.48,1,'hold'),(K+6,.72,22,'soft'))(t),TWX,Ch((K,150.,1,'hold'),(K+6,20.,22,'soft'))(t),shk(t,((K+6,8),(K+14,8),(K+22,8)))))
    X_=dict(paw=(1360,L1),mag=(1580,L2_),blip=(1140,L3),gus=(930,L4))
    def f(c):
        town(c);[sh(c,X_[w][0],FY+70,50) for w in X_ if t>=X_[w][1]-2]
        for w in('gus','blip','mag','paw'):
            x,f0=X_[w];d=t-f0
            if d<-6: continue
            if d<0: go(c,w,P(w,x,FY+70+d*150,yaw=.6,sq=1.2,m=M(20,.8,.9),ang=.6,hl=(-60,-170),hr=(60,-170),kl='faust',kr='faust',bl=-1,br=1,cape=1.2,fl=(-20,-30,.3),fr=(20,-20,.3)),t);continue
            HL=dict(b=(6,26),h=(8,4),sq=.92,fl=(-44,0,0),fr=(38,0,0),yaw=.6,ang=.8,brow=-.2,m=M(20,0,-.2),hr=(48,-6) if w!='paw' else (96,-40),kr='faust',ar=pi/2,hl=(-74,-104),kl='faust',bl=-1,cape=.8,**E(.15,.9,-.3))
            UPQ=dict(yaw=.6,ang=.7,brow=-.2,m=M(22,0,.7),cape=.4,**E(.1,.9,-.5))
            if w=='gus': # he slips on himself
                sl=EASE['out'](clamp((d-3)/7.));c.save();c.translate(x+230*sl,FY+70);c.rotate(-84*EASE['snap'](clamp((d-2)/5.)));go(c,w,P(w,0,0,yaw=.4,m=M(20,.9,-.6),wea='regen',rain=.7,hl=(-60,-170),hr=(60,-160),kl='offen',kr='offen',bl=-1,br=1,brow=1.3,fl=(-20,-20,.6),fr=(36,-34,-.7),**E(-.2,.2,-.9,.5)),t);c.restore();continue
            go(c,w,Ch((f0-1,P(w,x,FY+70,**{**HL,**dict(sq=.7,b=(4,34))}),1,'hold'),(f0,P(w,x,FY+70,**HL),5,'pop'),(L4+3,P(w,x,FY+70,**{**UPQ,**dict(px=-.9,yaw=-.5,py=.6,m=M(14,0,-.4),ang=0.)}),5,'pop')),t)
        for w,(x,f0) in X_.items(): t>=f0 and puffs(c,x+(200 if w=='gus' else 0),FY+66,(t-f0-(6 if w=='gus' else 0))/9.,9,90.,'#E8E0F4')
    return pic(f,mtx(1.22,1290,FY-190,shk(t,((L1,16),(L2_,14),(L3,10),(L4+6,20)))))
def sM(t):
    """it's over before it has begun"""
    gx,gy_=TWX,FY-190
    if t<N_: # Paw
        u=clamp((t-SWG)/float(SLM-SWG));a=-pi*.15-pi*1.0*u if t<SLM else -pi*1.15;px=1560.;H1=(px+30+150*cos(a),FY-90+150*sin(a)) if t<SLM else (px-70,FY-100)
        def f(c):
            town(c)
            if t<SWG: oc=(1960.,FY-330.);ti=0.
            elif t<SLM: r=520;oc=(px+r*cos(a),FY-120+r*sin(a)*1.1);ti=a+pi/2+.6
            else: oc=(px-520,FY-120);ti=-.1
            KP=dict(yaw=.6 if t<SWG+5 else -.5,ang=1.,brow=-.3,m=M(24,.9,-.2),cape=.8,kr='griff',hl=(20,-130),kl='griff',bl=-1,fl=(-46,0,0),fr=(46,0,0));q=P('paw',px,FY+70,**KP);hx=H1[0]-px;hy=H1[1]-FY-70;hx=clamp(hx,-120,130);q.update(hr=(hx,hy if hy>-230 else -230),ar=atan2(oc[1]-H1[1],oc[0]-H1[0]),br=-1 if hx>0 else 1)
            AR=oarms(t,'steh') if t<SLM else oarms(t,'tot')
            octo(c,dict(at=oc,s=.8,tilt=ti,A=AR,front=4,m=M(36,.9,-.4),ex='' if t<SLM else 'zu',brow=1.2,pr=.6,px=-.3,hat=t<SWG+3),10.,t);sh(c,px,FY+70,60)
            # one of them is in her hand
            ha=(px+q['hr'][0],FY+70+q['hr'][1]);Pq=[(oc[0]+.8*rot((-80,100),ti)[0],oc[1]+.8*rot((-80,100),ti)[1]),lp(oc,ha,.55),ha];G_=Pic(c,10,(1,1.3),INK);G_.group([(one(Pq,[34,26,16]),OC)],[(one([(p[0],p[1]+16) for p in Pq],[18,13,8]),OCD)]);go(c,'paw',q,t)
            if t>=SWG+3: v=t-SWG-3;c.save();c.translate(1960+30*v,FY-600-60*v+4.4*v*v);c.rotate(v*24);G_=Pic(c,9,(1,1.3),INK);G_.group([(rrect(-43,-78,86,78,12),'#3A3560'),(rrect(-74,-12,148,20,9),'#3A3560')],[(rrect(-50,-30,110,18,0),'#FFE05C')]);c.restore()
            if t>=SLM: puffs(c,px-520,FY+60,(t-SLM)/9.,14,330.,'#E8E0F4',.35);t<SLM+3 and star(c,px-520,FY-40,260,.1,'#FFE95C')
        return pic(f,mtx(.86,1560,FY-330,shk(t,((SLM,44),))))
    if t<O: # Mag
        def f(c):
            town(c);oc=(1980.,FY-150.);v=clamp((t-PULL-2)/float(BNK-PULL-2));mx=1330.
            bon=t>=BNK;octo(c,dict(at=oc,s=.8,sq=1.-.3*math.exp(-(t-BNK)/3.) if bon else 1.,A=oarms(t,'steh'),front=4,px=-.9,py=.0,ang=.5 if not bon else 0.,m=M(36,.0,-.7) if not bon else M(30,.7,-.5),ex='swirl' if False else '',brow=0. if not bon else 1.4,pr=1. if not bon else .5,hat=False),10.,t)
            # a lamp post comes when he calls
            if t<PULL+2: lx,ly,la=2740.,FY-60,0.
            else: lx,ly,la=lerp(2740,2060,v),lerp(FY-60,FY-460,v)-120*sin(pi*v),-90*min(1,v*1.6)
            c.save();c.translate(lx,ly);c.rotate(la);G_=Pic(c,8,(1,1.3),INK);G_.group([(rrect(-9,-290,18,290,5),'#6A6590'),(rrect(-9,-292,92,16,5),'#6A6590'),(rrect(-24,-22,48,24,6),'#6A6590')]);G_.group([(ell(84,-268,26,20),'#FFE9A0')]);c.restore()
            sh(c,mx,FY+70,50);go(c,'mag',Ch((N_-1,P('mag',mx,FY+70,yaw=.6,ang=.8,brow=-.2,m=M(20,0,.7),**E(.1,.9,-.2)),1,'hold'),(PULL-1,P('mag',mx,FY+70,yaw=.6,ang=.9,brow=-.2,m=M(22,.6,.3),b=(-10,4),tilt=-.14,hl=(-50,-130),hr=(80,-140),kl='offen',kr='offen',bl=-1,br=1,fl=(-44,0,0),fr=(36,0,0),**E(.1,.9,-.2)),4,'pop'),(BNK+1,P('mag',mx,FY+70,yaw=.4,m=M(22,0,1.),cheek=1.,hl=(-46,-80),kl='griff',al=.4,hr=(58,-128),kr='zeig',ar=-1.3,br=1,**E(.42,.5,.0)),5,'pop')),t)
            for i in range(3): r=60+((t-PULL)*26+i*80)%240;t<BNK and rd(c,(lambda p:(p.addArc(skia.Rect.MakeLTRB(mx+20-r,FY-240-r,mx+20+r,FY-240+r),-40,80),p)[1])(skia.Path()),7,'#FFFFFF',.8)
            BNK<=t<BNK+5 and star(c,2000,FY-430,150*(1-(t-BNK)/6.)+20,t,'#FFE95C')
        return pic(f,mtx(.98,1700,FY-290,shk(t,((BNK,30),))))
    if t<P_: # Gus
        z=any(f<=t<f+4 for f in(ZP1,ZP2))
        def f(c):
            if z: R_(c,0,-1000,4000,3000,'#3A2B78')
            else: town(c)
            oc=(2000.,FY-150.);G_=Pic(c,8,(1,1.3),INK);gx_=1500.
            octo(c,dict(at=(oc[0]+(8 if z and t%2 else 0),oc[1]),s=.8,A=oarms(t+(t%2)*3*z,'steh'),front=4,ex='' ,pr=.5,px=-.4,m=M(44,0,0,sh=1) if z else M(34,.6,-.5),brow=1.4,hat=False),10.,t)
            cloud(c,2000,110,2.4,'blitz',t,6.,0.,0.)
            if z:
                pts=[(1990,170),(1940,260),(2020,280),(1960,370),(2050,380),(2000,500)];[rd(c,poly(pts,False),w,cl) for w,cl in((58,INK),(38,'#FFE95C'),(14,'#FFFFFF'))]
            elif t>=ZP1: [puffs(c,2000+sg*110,FY-330-(t-ZP1)*8,((t-ZP1)%10)/10.,5,50.,'#6A6590') for sg in(-1,1)]
            sh(c,gx_,FY+70,46);go(c,'gus',Ch((O-1,P('gus',gx_,FY+70,wea=None,yaw=.6,ang=.8,brow=-.2,m=M(18,0,-.3),hr=(48,-70),**E(.1,.9,-.6)),1,'hold'),(ZP1-3,P('gus',gx_,FY+70,wea=None,yaw=.6,ang=.9,brow=-.2,m=M(20,.7,-.2),hr=(66,-190),kr='zeig',ar=-1.1,br=1,hl=(-50,-90),kl='faust',fl=(-40,0,0),fr=(36,0,0),b=(4,0),**E(.1,.9,-.6)),4,'pop')),t)
        return pic(f,mtx(1.0,1800,FY-370,shk(t,((ZP1,20),(ZP2,20)))))
    if t<Q: # Blip. he brought lunch
        u=EASE['soft'](clamp((t-WIP+4)/5.));gone=t>=WIP+9
        def f(c):
            R_(c,-200,-200,2320,1480,'#FFC36B');[Pg(c,[(960,600),polar((960,600),i*pi/8+t*.02,2000),polar((960,600),i*pi/8+pi/16+t*.02,2000)],'#FFB04F') for i in range(16)]
            c.save();c.translate(1000,840);c.scale(2.0,2.0);octo(c,dict(at=(0,0),A=(),px=0.,py=-.15 if not gone else .1,ang=0.,lid=.1 if t<WIP-4 else .3,m=M(24,0,-.2 if t<WIP else .5),brow=.8 if t<WIP-3 else .2,hat=False),7.,t)
            if not gone:
                q=P('blip',0,-116,s=.62,yaw=.0,m=M(17,.5+.4*abs(sin(t*1.1)),.7),hr=(26,-128),kr='griff',ar=-2.2,br=1,hl=(-40,-60));
                if t>=WIP-1: q.update(m=M(9,0,-.4),ex='>',tilt=.10*sin(t*1.7),hr=(44,-60),kr='ruhe',ar=None)
                go(c,'blip',q,t,8.,hand=(lambda c_,o:(c_.save(),c_.translate(o[1][0][0]-14,o[1][0][1]-14),c_.rotate(-20),(lambda G_:(G_.group([(rrect(-34,-14,68,13,5),'#E8B26A'),(rrect(-32,-3,64,8,3),'#8FD36B'),(rrect(-34,3,68,14,5),'#E8B26A')],[(rrect(-36,9,72,10,0),'#C98A44')])))(Pic(c_,8,(1,1.2),INK)),c_.restore())) if t<WIP-1 else None)
                if t<WIP: [F(c,ell(6+a,-196+b,5,4),'#FF4F5E') for a,b in((-14,4),(0,8),(15,3))]
                # a napkin, and somebody who knows how
                hx,hy=lerp(330,34,u),lerp(60,-190,u)+7*sin(t*1.7)*(t>=WIP);G_=Pic(c,9,(1,1.3),INK);Pq=[(430,190),(330,110),(lerp(400,190,u),lerp(20,-90,u)),(hx+34,hy+8)];G_.group([(one(Pq,[40,34,26,15]),OC)],[(one([(p[0],p[1]+16) for p in Pq],[22,18,14,8]),OCD)]);G_.group([(blob([(hx-26,hy-28,0),(hx+30,hy-20,0),(hx+26,hy+30,0),(hx-2,hy+18),(hx-30,hy+26,0)]),'#FFFFFF')],[(blob([(hx,hy-6),(hx+40,hy-10,0),(hx+34,hy+40,0),(hx-6,hy+30)]),'#DDE4F4')],lw=7.)
            else: poof(c,0,-60,(t-WIP-9)/7.)
            c.restore()
        return pic(f)
    # and a bow
    def f(c):
        burst(c,'#FF9AB5','#FFBACD',t,16,960,600);u=EASE['pop'](clamp((t-TIE)/7.));c.save();c.translate(960,820);c.scale(1.15,1.15)
        fl_=1 if t>=TIE else 0
        if not fl_: octo(c,dict(at=(0,0),A=oarms(t*3,'steh'),front=4,ex='',pr=.5,m=M(44,.9,-.6),brow=1.4,hat=False),8.,t);[puffs(c,x,y,((t*.9+i*3)%9)/9.,7,90.) for i,(x,y) in enumerate(((-260,60),(270,90),(0,220),(-130,-120)))]
        else:
            octo(c,dict(at=(0,0),A=(),lid=.35,low=.0,px=.0,py=.5,ang=-.6,m=M(34,0,-1.),brow=.6,hat=False,tilt=.03*sin(t*.3)),8.,t);G_=Pic(c,8,(1,1.4),INK)
            for sg in(-1,1):
                for j in(1,0): k=u*(1.12-.22*j);G_.group([(one([(sg*20,60),(sg*170*k,-60*k+60+j*40),(sg*330*k,-70*k+80+j*70),(sg*330*k,70*k+70+j*40),(sg*170*k,80*k+50+j*10),(sg*20,96)],[26,34,36,36,34,26]),OC if j==0 else OCD)],[(one([(sg*40,80),(sg*170*k,86),(sg*300*k,130)],[8,14,14]),OCD)] if j==0 else [])
                G_.group([(one([(sg*20,90),(sg*90,210),(sg*200,270),(sg*330,250)],[30,28,20,10]),OC)],[(ell(sg*(90+i*56),226+i*10,9-i,9-i),'#FFD3BC') for i in range(4)])
            G_.group([(ell(0,82,54,48),OC)],[(ell(14,96,48,40),OCD)])
        c.restore()
        if t>=POSE:
            for i,(w,x) in enumerate((('gus',300),('mag',560),('blip',1380),('paw',1640))): v=EASE['pop'](clamp((t-POSE-i*1.5)/5.));c.save();c.translate(x,1040+(1-v)*500);c.scale(1.7,1.7);go(c,w,P(w,0,0,yaw=.3 if x<960 else -.3,ex='zu',m=M(24,.6,1.),cheek=1.,hl=(-54,-120),hr=(54,-120) if w!='paw' else (90,-120),kl='faust',kr='faust',bl=-1,br=1,wea='bogen',cape=.6),t,6.5);c.restore()
    return pic(f,mtx(1,960,540,shk(t,((TIE,26),))))
# ------------------------------------------------------------------ nothing left to do
def sR(t):
    """nobody has ever walked home this slowly"""
    if t<SNL-10:
        def f(c):
            town(c,'abend')
            for i,(w,x) in enumerate((('mag',1640),('blip',1460),('paw',1250),('gus',1060))): ph=(t-R)*.13+i;d=(t-R)*.9;sh(c,x+d,FY+70,46);go(c,w,P(w,x+d,FY+70,yaw=.5,m=M(16,0,-.8),brow=.2,ang=-.5,b=(8,4*abs(sin(ph))),h=(14,16),tilt=.12,hl=(-22,-34),hr=(30,-34) if w!='paw' else (92,-50),fl=(-14+10*cos(ph),-3*max(0,sin(ph)),0),fr=(14-10*cos(ph),-3*max(0,-sin(ph)),0),wea='regen',rain=.8,cape=0.,**E(.5,.5,.6)),t)
        return pic(f,mtx(1.25,1370,FY-200))
    def f(c): # overtaken
        town(c,'abend');d=(t-R)*.9
        for i,(w,x) in enumerate((('paw',1250),('gus',1060))):
            ph=(t-R)*.13+i+2;k=t>=SNL+8;go(c,w,P(w,x+d,FY+70,yaw=.5,m=M(16,0,-.8),brow=.2,b=(8,4*abs(sin(ph))),h=(14,16),tilt=.12,hl=(-22,-34),hr=(30,-34) if w!='paw' else (92,-50),fl=(-14+10*cos(ph),-3*max(0,sin(ph)),0),fr=(14-10*cos(ph),-3*max(0,-sin(ph)),0),wea='regen',rain=.8,**(E(.5,.5,.6) if not k else E(.3,.7,.95))),t)
        x=lerp(1000,1640,(t-SNL+10)/float(S-SNL+10));y=FY+92;st_=10*sin(t*.5);G_=Pic(c,6,(1,1.3),INK);G_.group([(one([(x-70-st_,y-8),(x,y-14),(x+62+st_,y-14),(x+78+st_,y-44)],[9,16,15,15]),'#FFD66B')],[(one([(x-60-st_,y-2),(x,y-4),(x+70+st_,y-4)],[5,8,8]),'#E0A83C')]);[G_.group([(one([(x+74+st_+a,y-54),(x+80+st_+a*1.8,y-84)],[4,4]),'#FFD66B'),(ell(x+80+st_+a*1.9,y-88,9,9),'#FFFFFF')]) for a in(-6,8)];[F(c,ell(x+82+st_+a*1.9,y-88,4,4),INK) for a in(-6,8)];ln(c,[(x+80+st_,y-40),(x+88+st_,y-38)],4)
        G_.group([(ell(x-8,y-48,44,42),'#E24B8E')],[(ell(x+6,y-38,40,38),'#B82F6F')]);ln(c,[polar((x-8,y-48),i*.45,4+i*2.1) for i in range(16)],5,'#7A1C48')
    return pic(f,mtx(1.9,1270,FY-60))
def sS(t):
    """the light doesn't want to go on"""
    lit=t>=LITE
    def f(c):
        flat(c,'night');dr=EASE['soft'](clamp((t-DOOR)/8.))
        if lit: zilla(c,SKX-240,FY+70,dict(jaw=.15+.95*sm(ROAR-2,ROAR+4,t)*(1+.05*sin(t*2.7)),px=-.7,py=.1,ang=.8,L=(-470,-330+20*sin(t*.6)),R=(470,-330+20*cos(t*.6)),sway=.2*sin(t*.5),hop=.3*abs(sin(t*1.3)) if t>=ROAR else 0.),t)
        else:
            R_(c,-400,-400,4200,1700,'#120A2A',0,.86)
            if dr>0: Pg(c,[(900,FY+60),(900+560*dr,FY+60),(900+1040*dr,1300),(500,1300)],'#FFC36B',.75);R_(c,900,220,440*dr,FY-160,'#FFC36B',0,.95)
            for i,(w,x) in enumerate((('gus',960),('blip',1062),('mag',1162),('paw',1268))):
                if dr>.8: c.save();c.translate(x,FY+56);c.scale(.78,.78);S2=skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(26,14,52),skia.BlendMode.kSrcIn));c.saveLayer(None,S2);go(c,w,P(w,0,0,wea='wolke',yaw=.4),t);c.restore();u_=0. if t<EGG1+3 else EASE['pop'](clamp((t-EGG1-3)/5.));ey=dict(gus=-160.,blip=-162.,mag=-158.,paw=-158.)[w];[(F(c,ell(sg*20+14,ey,14+6*u_,11+12*u_),'#FFFDF6'),F(c,ell(sg*20+14+7,ey,5,6),INK)) for sg in(-1,1)];c.restore()
            for i,(f0,x,r) in enumerate(((EGG1,SKX-340,58),(EGG2,SKX-140,64))): u=EASE['pop'](clamp((t-f0)/4.));u>0 and egg(c,x,FY-360,r*u,-.8,.1,.35*(1-sm(EGG2+4,EGG2+8,t)),0.,7.,t*.5)
        if lit:
            for i,(w,x) in enumerate((('gus',860),('mag',1010),('blip',1150),('paw',1310))): sh(c,x,FY+70,46);wv=1. if t>=ROAR+2 else 0.;go(c,w,P(w,x-20*wv,FY+70,yaw=.6,m=M(20,1.,-.8),brow=1.4,tilt=-.2*wv,b=(-10*wv,0),hl=(-60,-140),hr=(60,-140) if w!='paw' else (100,-130),kl='offen',kr='offen',bl=-1,br=1,cape=1.3*wv,wea='blitz',**{**E(-.3,.8,-.4,.45),**dict(eye=1.15)}),t)
            if t>=ROAR: [ln(c,[(x_,y_),(x_-150,y_+10)],7,'#FFFFFF',.6) for x_,y_ in[((1700-(t*90+i*173)%900),260+i*74) for i in range(8)]]
    return pic(f,mtx(Ch((S,1.0,1,'hold'),(ROAR,1.08,4,'snap'))(t),1500,FY-330,shk(t,((LITE,10),(ROAR,26),(ROAR+6,20),(ROAR+12,14)))))
NQ_=lambda w:dict(m=M(18,0,.8),lid=(0.,0.),py=.3,brow=.6,hr=dict(gus=(36.,-150.),blip=(30.,-158.),paw=(80.,-176.),mag=(30.,-160.))[w],kr='zeig',ar=dict(gus=-2.1,blip=-2.,paw=pi+.12,mag=-2.)[w],br=1)
def sU(t):
    """who has to?"""
    def f(c):
        flat(c,'night')
        for i,(w,x) in enumerate((('gus',860),('mag',1030),('blip',1190),('paw',1360))): sh(c,x,FY+70,46);go(c,w,Ch((U-1,P(w,x,FY+70,yaw=.6,m=M(18,.6,-.6),brow=1.2,**E(-.2,.8,-.4,.6)),1,'hold'),(NOSE-2+i,P(w,x,FY+70,yaw=.3,sq=.92,**{**NQ_(w),**dict(px=0.)}),3,'snap'),(NOSE+7,P(w,x,FY+70,yaw=.7,**{**NQ_(w),**dict(px=1.,py=-.2)}),4,'pop'),(ZN+4,P(w,x,FY+70,yaw=.7,**{**NQ_(w),**dict(px=1.,py=-.3,m=M(14,0,-.6),brow=1.1)}),4,'pop')),t)
        z=EASE['pop'](clamp((t-ZN)/6.));zilla(c,SKX-240,FY+70,dict(jaw=.35*(1-z)+.05,px=lerp(-.8,.1,z),py=lerp(.1,.6,z),ang=lerp(.7,-.2,z),Lf=t>=ZN,L=(lerp(-470,-20,z),lerp(-330,-330,z)),R=(470,-250),tilt=.03*sin(t*.4)),t)
    return pic(f,mtx(1.0,1560,FY-330,shk(t,((NOSE,10),(ZN+4,8)))))
def sV(t):
    """every one tries it his own way, again"""
    if t<V2:
        def f(c):
            burst(c,'#FF4F7B','#FF7D9E',t,16);d=t-V1;hit=t>=V1+6;c.save();c.translate(1330,1030);c.scale(1.25,1.25);zilla(c,0,0,dict(jaw=.3 if hit else .8,px=-.8,py=.3,ang=.8 if not hit else -.2,L=(-430,-330),R=(400,-200),hop=1.2*math.exp(-max(0,d-6)/3.)*hit,sway=.3*hit),t);c.restore()
            c.save();c.translate(560,1020);c.scale(2.1,2.1);q=P('paw',0,0,yaw=.6,ang=.9,brow=-.2,m=M(22,.7,-.2),cape=.8)
            q.update(dict(hr=(-90,-120),ar=pi,br=1,b=(-14,4)) if d<4 else dict(hr=(150,-150),ar=-.1,br=-1,b=(20,2),big=1.2) if not hit else dict(hr=(108,-128),ar=-.4,br=-1,ang=0.,brow=1.2,m=M(14,.4,-.7),**E(-.2,.9,-.2,.6)));go(c,'paw',q,t,6.5,hand=(lambda c_,o:(c_.save(),c_.translate(o[1][0][0]+44,o[1][0][1]-14),c_.rotate(66),c_.translate(0,46),dish(c_,'topf',.95,'#C6B5FF','#7C9A3E',6),c_.restore())) if hit else None);c.restore()
            if V1+4<=t<V1+8: star(c,1010,720,220*(1-(d-4)/5.)+20,.2,'#FFE95C')
        return pic(f,mtx(1,960,540,shk(t,((V1+5,26),))))
    if t<V3:
        def f(c):
            burst(c,'#E93B3B','#FF6B5E',t,16);d=t-V2;c.save();c.translate(960+12*sin(t*2.6)*(d>4),900);c.scale(3.0,3.0);c.rotate(10*sin(t*2.6)*(d>4));go(c,'mag',P('mag',0,0,yaw=.0,stuff=int(min(15,d*3)),ex='swirl' if d>3 else '',brow=1.2,m=M(22,0,0,sh=1),hl=(-60,-130),hr=(60,-130),kl='offen',kr='offen',bl=-1,br=1,fl=(-24,-20,.4),fr=(24,-20,.4),**E(-.3,.0,-.8,.5)),t,6.);c.restore()
            for sg in(-1,1): # it holds him by the ears
                x=960+sg*250+12*sin(t*2.6);c.save();c.translate(x+sg*60,560);c.rotate(sg*-90);[(c.save(),c.rotate(a),c.translate(0,-90),spoonlike(c,1,2.6,8),c.restore()) for a in(-30,0,30)];dish(c,'schale',1.6,'#9BE0FF','#A8573A',8);c.restore();[(c.save(),c.translate(x+sg*(210+i*130),600+i*16),c.rotate(sg*70),dish(c,('tasse','topf','tasse')[i],1.4,CLS[i+1],'#7C9A3E',8),c.restore()) for i in range(3)]
        return pic(f)
    if t<V4:
        d=t-V3;inn=d>=8
        def f(c):
            burst(c,'#6322B4','#8A3BE8',t,16);c.save();c.translate(960,1330);c.scale(2.3,2.3);j=.9 if d<11 else .12+.1*sin(t*1.4);zilla(c,0,0,dict(jaw=j,px=.0,py=.7 if d<11 else -.1,ang=.4 if d<11 else -.1,L=(-470,-200),R=(470,-200)),t)
            c.restore();0<=d<8 and (lambda y:(c.save(),c.translate(960,y),c.scale(1.9,1.9),go(c,'blip',P('blip',0,0,yaw=0.,m=M(14,.8,-.6),lid=(-.2,-.2),eye=1.2,hl=(-50,-140),hr=(50,-140),kl='offen',kr='offen',bl=-1,br=1),t,6.),c.restore()))(560 if d<3 else 560+(d-3)*95);poof(c,960,560,(d)/7.)
            if inn and d<11: pass
            if d>=11: [ln(c,[(960+a,830+b),(960+a*1.25,830+b*1.4)],8,'#FFFFFF') for a,b in((-460,-60),(460,-60),(-480,40),(480,40))]
        return pic(f)
    if t<CRN:
        d=t-V4;u=EASE['soft'](clamp(d/14.))
        def f(c):
            R_(c,-200,-200,2320,1480,'#12857F');[Pg(c,[(960,560),polar((960,560),i*pi/8+t*.03,2000),polar((960,560),i*pi/8+pi/16+t*.03,2000)],'#1FB5AE') for i in range(16)];z=lerp(.8,1.65,u);c.save();c.translate(1180,1100);c.scale(z,z);zilla(c,0,0,dict(jaw=.3+.3*u,px=-.5,py=.8,ang=.3,L=(-450,-300-40*u),R=(420,-300-40*u),hop=.5*abs(sin(t*1.1))),t)
            for i,(a,b,s) in enumerate(((-250,-140,1.),(240,-170,1.1),(-120,-60,1.2),(150,-60,.9),(-300,-60,1.),(300,-80,1.))): v=EASE['pop'](clamp((d-3-i*1.5)/5.));v>0 and shroom(c,a,b,1.5*s*v,('#FF4F5E','#8FD36B','#FF8FB1')[i%3])
            c.restore();cloud(c,1180,120,4.2,'regen',t,6.,3.);c.save();c.translate(330,1010);c.scale(1.9,1.9);go(c,'gus',P('gus',0,0,wea=None,yaw=.6,m=M(16,.6,-.7) if d>5 else M(18,0,.5),brow=1.3 if d>5 else .3,hr=(50,-150) if d<=5 else (40,-110),kr='offen',br=1,**E(-.2 if d>5 else .1,.8,-.8,.6 if d>5 else 1.)),t,6.5);c.restore()
        return pic(f)
    # in the corner
    def f(c):
        flat(c,'night');sx=2.5*sin(t*2.9);F(c,ell(500,FY+76,420,40),INK,.25);z=EASE['soft'](clamp((t-CRN)/16.))
        for i,(w,x) in enumerate((('mag',310),('gus',470),('blip',620),('paw',760))): go(c,w,P(w,x+sx*(1 if i%2 else -1)-60*z,FY+70,yaw=.7,m=M(22,0,0,sh=1),brow=1.2,wea='regen',rain=.6,hl=(-20,-90),hr=(30,-90) if w!='paw' else (70,-120),kl='griff',kr='griff',tilt=-.06,h=(-6,8),**{**E(-.2,.9,-.7,.55),**dict(eye=1.1)}),t)
        # its shadow, then it
        c.save();c.translate(lerp(1900,1480,z),FY+90);zilla(c,0,0,dict(s=1.35,jaw=.55+.12*sin(t*.9),px=-.9,py=.5,ang=.9,L=(-430,-420+20*sin(t*.5)),R=(420,-440),sway=-.2),t);c.restore()
    return pic(f,mtx(.95,880,FY-360,shk(t,((CRN+4,14),(CRN+11,14)))))
# ------------------------------------------------------------------ wait
def sW(t):
    """his cloud has remembered something"""
    u=EASE['pop'](clamp((t-TH1)/8.));v=EASE['soft'](clamp((t-TH2)/8.));id_=t>=IDEA
    def f(c):
        flat(c,'night');R_(c,-400,-400,4200,1700,'#120A2A',0,.35);x=470.;go(c,'mag',P('mag',250,FY+70,yaw=.5,m=M(20,0,0,sh=1),brow=1.2,**E(-.2,.9,-.7,.55)),t);go(c,'gus',Ch((W_-1,P('gus',x,FY+70,wea=None,yaw=.6,m=M(18,0,0,sh=1),brow=1.2,**E(-.2,.9,-.7,.55)),1,'hold'),(TH1+2,P('gus',x,FY+70,wea=None,yaw=.3,m=M(10,.2,0),brow=(1.,.2),**E(.05,.3,-1.)),6,'pop'),(IDEA,P('gus',x,FY+70,wea=None,yaw=.3,sq=1.08,m=M(24,.9,1.),cheek=1.,brow=1.2,hr=(76,-190),kr='zeig',ar=-1.2,br=1,ex='star'),4,'pop')),t)
        G_=Pic(c,7,(1,1.3),INK);X0,Y0=520.,FY-470.;s=lerp(.35,1.,u);cl='#FFFFFF' if not id_ else '#FFF3C4';c.save();c.translate(X0,Y0);c.scale(s,s);[G_.group([(ell(-30+i*4,185+i*32 if i else 176,22-i*7,16-i*5),cl)]) for i in(0,1)]
        cp=[(ell(a,b,r,r*.86),cl) for a,b,r in((-190,20,110),(-80,-90,130),(90,-90,140),(210,10,110),(80,80,130),(-90,80,130))];G_.group(cp)
        if u>.6: # what was that, on the tower?
            un=cp[0][0]
            for p,_ in cp[1:]: un=skia.Op(un,p,skia.PathOp.kUnion_PathOp) or un
            c.save();c.clipPath(un,True);kk=.36+.10*v;c.scale(kk,kk);c.translate(-TWX,-lerp(200,60,v));c.saveLayer(None,skia.Paint(Alphaf=float(clamp((u-.6)*2.5))));town(c);octo(c,dict(at=(OX,30+90*0+20*sin(t*.5)),s=.8,A=oarms(t),front=4,py=.6,m=M(30,0,.4),ex='',px=.0),16.,t);c.restore();c.restore();rd(c,un,7)
            if v>.5: [Pg(c,[(a,b-q),(a+q*.25,b-q*.25),(a+q,b),(a+q*.25,b+q*.25),(a,b+q),(a-q*.25,b+q*.25),(a-q,b),(a-q*.25,b-q*.25)],'#FFE95C') for a,b,q in((-70,-100,30*abs(sin(t*.5))),(60,-130,24*abs(sin(t*.5+1))),(80,-30,28*abs(sin(t*.5+2))))]
        c.restore()
    return pic(f,mtx(1.25,520,FY-325,shk(t,((IDEA,8),))))
def bowtie_(c,t,sq=0.):
    G_=Pic(c,8,(1,1.4),INK)
    for sg in(-1,1): G_.group([(one([(sg*20,60),(sg*190,-10),(sg*350,10),(sg*350,140),(sg*190,130),(sg*20,96)],[26,34,36,36,34,26]),OC)],[(one([(sg*40,80),(sg*170,86),(sg*300,130)],[8,14,14]),OCD)]);G_.group([(one([(sg*20,90),(sg*90,210),(sg*200,270),(sg*330,250)],[30,28,20,10]),OC)],[(ell(sg*(90+i*56),226+i*10,9-i,9-i),'#FFD3BC') for i in range(4)])
    G_.group([(ell(0,82,54,48),OC)],[(ell(14,96,48,40),OCD)])
def sX(t):
    ox=Ch((X,60.,1,'hold'),(PULLO,820.,12,'pop'))(t);oy=FY-160;fr=t>=SPG
    def f(c):
        flat(c,'night');R_(c,-60,150,360,FY-90,'#FFC36B');R_(c,284,150,22,FY-90,'#5B2B46')
        c.save();c.translate(ox,oy);c.scale(.95,.95);KO=dict(px=.8,py=.1,m=M(24,0,-.6),lid=.35)
        if t>=SEEK: KO=dict(px=.9,py=-.1,lid=-.1,brow=.8,m=M(18,.2,-.3))
        if t>=HORR: KO=dict(px=.9,py=-.1,lid=-.2,brow=1.8,pr=.45,m=M(46,1.3,-.8))
        if t>=STARS: KO=dict(ex='star',m=M(46,.7,1.),cheek=1.,brow=1.2)
        j=7*sin(t*2.7)*(HORR<=t<STARS);w_=0. if t<STARS else .06*sin(t*1.6)
        if not fr: c.save();c.translate(j,0);octo(c,dict(at=(0,0),A=(),hat=False,tilt=w_,**KO),8.,t);bowtie_(c,t);c.restore()
        else: u=EASE['pop'](clamp((t-SPG)/6.));octo(c,dict(at=(0,-30*sin(pi*u)),A=[[(a,b) for a,b in P_x] for P_x in oarms(t,'steh')],front=4,hat=False,**KO),8.,t);puffs(c,0,80,(t-SPG)/8.,12,220.)
        c.restore();gx=ox-430 if t<PULLO+8 else 380
        if t>=SEEK-6: gx=360
        sh(c,gx,FY+70,46);go(c,'gus',Ch((X-1,P('gus',gx+(0),FY+70,wea='sonne',yaw=.6,b=(14,4),m=M(20,0,0,sh=1),hr=(64,-80),kr='griff',hl=(50,-96),kl='griff',fl=(-40,0,0),fr=(20,0,0),**E(.2,.8,.0)),1,'hold'),(SEEK-4,P('gus',gx,FY+70,wea='sonne',yaw=.6,m=M(22,.4,1.),cheek=1.,brow=.8,hr=(80,-110),kr='flach',ar=-.2,br=1,**E(.0,.9,.0)),6,'pop')),t)
        zx=2050.;zilla(c,zx,FY+80,dict(jaw=.5 if t<SEEK else .1,px=-.9,py=.0,ang=.6 if t<STARS else -.5,L=(-430,-330),R=(420,-300),sway=0. if t<STARS else .3),t)
    return pic(f,mtx(Ch((X,.92,1,'hold'),(HORR-2,1.25,5,'snap'),(SPG-2,.92,6,'soft'))(t),Ch((X,1060.,1,'hold'),(HORR-2,900.,5,'snap'),(SPG-2,1060.,6,'soft'))(t),FY-340,shk(t,((PULLO+6,14),(SPG,30)))))
TOOLS=('schwamm','buerste','tuch','flasche','wedel','besen','handschuh','stoepsel')
def tool(c,k,s=1.):
    c.save();c.scale(s,s);G_=Pic(c,7,(1,1.3),INK)
    if k=='schwamm': G_.group([(rrect(-46,-34,92,40,8),'#FFE05C'),(rrect(-46,4,92,20,6),'#4FD18B')],[(ell(-20,-18,6,5),'#E8B23C'),(ell(8,-10,7,6),'#E8B23C'),(ell(28,-22,5,4),'#E8B23C')])
    if k=='buerste': G_.group([(rrect(-10,-10,20,110,8),'#FF7E6B')]);G_.group([(rrect(-36,-44,72,30,10),'#FF7E6B')]);G_.group([(rrect(-32+i*13,-72,10,30,2),'#FFFDF6') for i in range(5)])
    if k=='tuch': G_.group([(blob([(-60,-50,0),(56,-56,0),(48,10),(60,60,0),(10,44),(-54,64,0),(-44,6)]),'#FFFFFF')],[(rrect(-70,-20,140,12,0),'#FF4F5E'),(rrect(-70,4,140,8,0),'#FF4F5E')])
    if k=='flasche': G_.group([(rrect(-12,-86,24,26,5),'#FF4F7B')]);G_.group([(blob([(-14,-62,0),(-34,-30),(-34,40,0),(34,40,0),(34,-30),(14,-62,0)]),'#4BE3FF')],[(rrect(4,-70,60,130,0),'#22A9D6'),(rrect(-24,-16,40,32,5),'#FFFFFF')])
    if k=='wedel': G_.group([(rrect(-7,0,14,110,6),'#5B2B46')]);G_.group([(ell(cos(a)*30,-34+sin(a)*40,24,24),'#FF8FB1') for a in np.arange(0,6.28,.8)]+[(ell(0,-34,34,44),'#FF8FB1')],[(ell(14,-20,34,40),'#E0658E')])
    if k=='besen': G_.group([(rrect(-7,-150,14,150,6),'#C98A44')]);G_.group([(blob([(-24,0,0),(24,0,0),(52,84,0),(-52,84,0)]),'#FFD66B')],[(rrect(-60,8,120,10,0),'#FF4F5E'),(blob([(8,20,0),(10,90,0),(60,90,0),(40,20,0)]),'#E0A83C')])
    if k=='handschuh': G_.group([(p,'#FF4F9A') for p in handp((0,10),-pi/2,'offen',1.9,1)]+[(rrect(-26,4,52,54,6),'#FF4F9A')],[(rrect(-40,40,80,30,0),'#D22F78')])
    if k=='stoepsel': G_.group([(rrect(-8,-110,16,110,6),'#C98A44')]);G_.group([(blob([(-16,0,0),(16,0,0),(50,54,0),(0,64),(-50,54,0)]),'#E93B3B')],[(rrect(8,-10,70,90,0),'#B01F2E')])
    c.restore()
def tips(A_): return [P_x[-1] for P_x in A_]
def sY(t):
    """he was born for this"""
    d=t-Y;u=EASE['pop'](clamp(d/6.))
    AP=[[(-70,110),(-220,220),(-420,240),(-600,150)],[(70,110),(220,220),(420,240),(600,150)],[(-100,70),(-300,70),(-480,-20),(-640,-120)],[(100,70),(300,70),(480,-20),(640,-120)],[(-40,120),(-120,300),(-300,360),(-470,350)],[(40,120),(120,300),(300,360),(470,350)],[(-90,20),(-240,-120),(-360,-260),(-430,-400)],[(90,20),(240,-120),(360,-260),(430,-400)]]
    def f(c):
        burst(c,'#4BE3FF','#8FF0FF',t,20,960,600);c.save();c.translate(960,610);c.scale(lerp(.8,1.03,u),lerp(.8,1.03,u));AQ=[[(x*lerp(.6,1.,u)+4*sin(t*.5+i),y*lerp(.6,1.,u)+5*sin(t*.4+i*2)) for x,y in P_x] for i,P_x in enumerate(AP)]
        octo(c,dict(at=(0,0),A=AQ,front=4,ang=.9,brow=-.3,m=M(44,0,.8),px=0.,py=0.,hat=True),8.,t)
        for i,(x,y) in enumerate(tips(AQ)):
            v=clamp((t-TOOL-i*2.2)/4.)
            if v>0: p0=(x*2.2,y*2.2-200);p=lp(p0,(x,y),EASE['snap'](v));c.save();c.translate(p[0],p[1]-20);c.rotate((1-v)*300+(12 if x<0 else -12)*(-1));tool(c,TOOLS[(0,1,2,3,4,5,6,7)[i]],1.15);c.restore()
        c.restore();d<3 and zoomlines(c,'#FFFFFF',t,30,620)
        t>=Z-7 and [Pg(c,[(a,b-q),(a+q*.22,b-q*.22),(a+q,b),(a+q*.22,b+q*.22),(a,b+q),(a-q*.22,b+q*.22),(a-q,b),(a-q*.22,b-q*.22)],'#FFFFFF') for a,b,q in((330,240,70),(1600,820,60))]
    return pic(f,mtx(1,960,540,shk(t,tuple((TOOL+4+i*2.2,5) for i in range(8)))))
def foam(c,x,y,r,t,n=9,seed=1): R_x=random.Random(seed);G_=Pic(c,6,(1,1.2),INK);G_.group([(ell(x+R_x.uniform(-r,r),y+R_x.uniform(-r*.6,r*.5)+3*sin(t*.4+i),r*R_x.uniform(.28,.46),r*R_x.uniform(.26,.42)),'#FFFFFF') for i in range(n)],[(ell(x+r*.3,y+r*.5,r*1.1,r*.42),'#CFE8FF')])
def stack(c,x,y,n,t):
    """clean, dry, in order of size"""
    for i in range(n): dish_=('teller','teller','teller','schale','tasse')[min(4,i//5)];c.save();c.translate(x+(0 if dish_=='teller' else (i%2*2-1)*0),y-(i*20 if i<15 else 300+(i-15)*46 if i<20 else 530+(i-20)*50));dish(c,dish_,1.1 if dish_=='teller' else .9,CLS[i%6],'#FFFFFF',6,1.);c.restore()
def sZ(t):
    """the great washing-up"""
    if Z2<=t<Z3: # open wide
        d=t-Z2
        def f(c):
            burst(c,'#FF9AB5','#FFBACD',t,18);c.save();c.translate(960,1400);c.scale(2.4,2.4);hp=d>14;zilla(c,0,0,dict(jaw=.75 if not hp else .5,px=.7*sin(t*1.1) if not hp else 0.,py=.5 if not hp else -.3,ang=.6 if not hp else -.5,lid=0. if not hp else .45,L=(-600,-100),R=(600,-100)),t);c.restore()
            x=960+230*sin(t*1.1);G_=Pic(c,11,(1,1.4),INK);foam(c,x-60,800,130,t,8,t//3);foam(c,960,850,240,t,10,5);G_.group([(rrect(x-150,700,300,60,20),'#FF7E6B')]);G_.group([(rrect(x-130+i*38,752,28,60,4),'#FFFDF6') for i in range(7)]);Pq=[(1960,300),(1600,360),(1300,520),(x+120,720)];G_.group([(one(Pq,[110,90,66,34]),OC)],[(one([(p[0],p[1]+40) for p in Pq],[60,50,36,18]),OCD)])
            R_x=random.Random(t//3);[(F(c,ell(a,b,r,r),'#FFFFFF',.55),rd(c,ell(a,b,r,r),5)) for a,b,r in[(R_x.uniform(300,1600),R_x.uniform(80,700),R_x.uniform(14,44)) for _ in range(8)]]
        return pic(f)
    d=t-Z;pr=clamp((t-Z)/float(TINY-Z));n=int(26*pr);ox,oy=1500.,FY-230.;zs=lerp(1.,.25,EASE['soft'](clamp((t-Z3)/float(TINY-Z3)))) if t>=Z3 else 1.
    def f(c):
        flat(c,'dirt' if t<Z4 else 'clean');stack(c,2830,SKY_-10,n,t)
        zx,zy=2140.,FY+80
        if t<TINY: zilla(c,zx+10*sin(t*2.3),zy,dict(s=zs,jaw=.6+.3*sin(t*1.7),px=-.8,py=-.2,ang=.2 if t<Z3 else -.5,L=(-330,-420+80*sin(t*.9)),R=(330,-420+80*cos(t*1.1)),hop=.8*abs(sin(t*1.5)),sway=.4*sin(t*1.2)),t)
        AQ=[]
        for i in range(8): a=t*(.55+.07*i)+i*.8;sg=1;tx=(zx-ox)+260*zs*cos(a);ty=(zy-240*zs-oy)+230*zs*sin(a*1.3);b0=(40+i*12,128-14*(i%3));AQ.append([b0,(b0[0]+160,170+90*sin(a*.7)),(tx-220-60*cos(a),ty+120*sin(a+1)),(tx,ty)])
        octo(c,dict(at=(ox,oy),A=AQ[4:],front=0,ang=.7,brow=-.2,m=M(42,.5,.9),px=.7,py=.1,yaw=.3),9.,t);
        G_=Pic(c,9,(1,1.4),INK)
        for i,P_x in enumerate(AQ[:4]): Q_x=[(ox+x,oy+y) for x,y in P_x];G_.group([(one(Q_x,[40,34,24,13]),OC)],[(one([(p[0],p[1]+15) for p in Q_x],[20,17,12,7]),OCD)])
        for i,P_x in enumerate(AQ): c.save();c.translate(ox+P_x[-1][0],oy+P_x[-1][1]);c.rotate(30*sin(t*1.2+i));tool(c,TOOLS[i],.95);c.restore()
        foam(c,zx,zy-60,260*zs+40,t,12,t//4);foam(c,zx+120*sin(t),zy-300*zs,150*zs+20,t,7,t//3)
        for i in range(7): # flying to their place
            u=((t*.075+i/7.)%1.);k_=('teller','schale','tasse')[i%3];x,y=lerp(zx,2830,u),lerp(zy-260*zs,SKY_-60,u)-520*sin(pi*u);(c.save(),c.translate(x,y),c.rotate(t*22+i*50),dish(c,k_,.9,CLS[i%6],'#FFFFFF',6,1.),c.restore()) if t<TINY-6 else None
        R_x=random.Random(t//3);[(F(c,ell(a,b,r,r),'#FFFFFF',.5),rd(c,ell(a,b,r,r),4)) for a,b,r in[(R_x.uniform(1000,2900),R_x.uniform(0,900),R_x.uniform(10,34)) for _ in range(9)]]
        for i,(w,x) in enumerate((('paw',720),('gus',870),('mag',1010),('blip',1140))): go(c,w,P(w,x,FY+70,yaw=.7,m=M(20,.7,.6),brow=1.2,wea='bogen',**E(-.2,.9,-.4)),t)
    return pic(f,mtx(.80,1900,FY-330,shk(t,((Z,20),(Z3,14)))))
def sT(t):
    """so that's what was in the middle of it"""
    x,y=PX,FY+60
    def f(c):
        flat(c,'clean');sh(c,x,y,60);sq=1.+.12*math.exp(-(t-TINY)/3.)*cos((t-TINY)*1.2);c.save();c.translate(x,y);c.scale(1.5/sq**.5,1.5*sq);dish(c,'kanne',1.2,'#FFF6E6','#FFFFFF',5,1.)
        bl=any(f<=t<f+3 for f in(BLK1,BLK1+7))
        for sg in(-1,1):
            ex,ey=sg*20+2,-54
            if bl: ln(c,[(ex-9,ey),(ex,ey+4),(ex+9,ey)],4)
            else: F(c,ell(ex,ey,12,14),'#FFB81F');rd(c,ell(ex,ey,12,14),3.4);F(c,ell(ex+(2 if t>BLK1+4 else 0),ey-2,5,7),INK);F(c,ell(ex+3,ey-5,2,2),'#FFFFFF')
        ln(c,[(-7,-32),(0,-28),(9,-32)],3.6);[F(c,ell(sg*36+2,-38,7,4),'#FF5C7A',.6) for sg in(-1,1)];c.restore()
        [Pg(c,[(x+a,y+b-q),(x+a+q*.22,y+b-q*.22),(x+a+q,y+b),(x+a+q*.22,y+b+q*.22),(x+a,y+b+q),(x+a-q*.22,y+b+q*.22),(x+a-q,y+b),(x+a-q*.22,y+b-q*.22)],'#FFFFFF') for a,b,q in((-150,-150,34*abs(sin(t*.4))),(160,-190,28*abs(sin(t*.4+1))))]
    return pic(f,mtx(2.3,x,y-110))
def sC(t):
    if t<SOF:
        def f(c): flat(c,'clean');stack(c,2830,SKY_-10,26,t);u=clamp((t-CLN)/16.);a=lerp(-600,4400,u);Pg(c,[(a,-400),(a+240,-400),(a-260,1300),(a-500,1300)],'#FFFFFF',.55);Pg(c,[(a+290,-400),(a+340,-400),(a-160,1300),(a-210,1300)],'#FFFFFF',.55)
        return pic(f,mtx(Ch((CLN,.665,1,'hold'),(CLN+2,.71,24,'soft'))(t),1700,440))
    L_=dict(gus=(165.,-1),paw=(305.,-1),blip=(828.,1),mag=(965.,1));up_=EASE['soft'](clamp((t-UPS)/10.))
    def f(c):
        flat(c,'clean');sofa(c)
        lk=t>=SNF;KO=dict(ex='zu',m=M(40,0,1.),cheek=1.) if t<SNF else dict(px=0.,py=0.,lid=.1,brow=.6,m=M(16,0,-.2),tilt=.02*sin(t*2)) if t<LKL else dict(px=-1. if t<LKL+7 else 1.,py=.1,lid=.3,ang=.0,brow=.3,m=M(20,0,-.4)) if t<UPS else dict(ex='star',m=M(44,.5,1.),cheek=1.)
        ox,oy=570.,FY-230.;AB=[[(-90,60),(-260,40),(-300,-140),(lerp(-200,-390,1),lerp(120,-300,up_)+6*sin(t*.8))],[(90,60),(260,40),(300,-140),(390,lerp(120,-300,up_)+6*sin(t*.8+1))],[(-90,40),(-220,-20),(-230,-200),(-240,lerp(120,-380,up_)+6*sin(t*.8+2))],[(90,40),(220,-20),(230,-200),(240,lerp(120,-380,up_)+6*sin(t*.8+3))]]
        if up_>.02:
            octo(c,dict(at=(ox,oy),s=.86,A=AB,front=0,**KO),9.,t)
            for i,P_x in enumerate(AB): c.save();c.translate(ox+.86*P_x[-1][0],oy+.86*P_x[-1][1]);c.rotate(20*sin(t*.9+i));tool(c,('schwamm','buerste','handschuh','flasche')[i],1.);c.restore()
        else: octo(c,dict(at=(ox,oy),s=.86,A=(),**KO),9.,t)
        for w in('gus','mag','paw','blip'):
            x,sg=L_[w];q=P(w,x,SFY+6,yaw=-.35*sg*-1 if t<UPS else 0.,ex='zu',m=M(20,.3,1.),cheek=1.,wea='sonne') if t<LKL+4 else P(w,x,SFY+6,yaw=.5*(-sg),m=M(16,.0,.3),wea='wolke',**E(.0,-.8*sg if 0 else (1. if sg<0 else -1.),-.4)) if t<DROPF else P(w,x,SFY+6,yaw=.0,m=M(22,0,0,sh=1),brow=1.5,wea='blitz',**{**E(-.3,.0,-1.,.4),**dict(eye=1.2)});go(c,w,q,t)
            # he's right, they could do with it
            c.save();c.translate(x,SFY-150);[F(c,blob([(a+cos(k)*14*(1.3 if k%2 else .8),b+sin(k)*11*(1.3 if k%2 else .8)) for k in range(7)]),cl,.8) for a,b,cl in((-26,20,'#7C9A3E'),(30,46,'#A8573A'))] if w!='blip' else [F(c,ell(a,b,8,6),'#7C9A3E',.9) for a,b in((-34,30),(30,-10))];c.restore()
        sofa(c,False);stack(c,1300,FY-90 if 0 else -900,1,t)
    return pic(f,mtx(Ch((SOF,1.2,1,'hold'),(UPS,1.05,12,'soft'))(t),570,Ch((SOF,FY-290,1,'hold'),(UPS,FY-350,12,'soft'))(t)))
def sO(t):
    """hung out to dry"""
    Yl=330.;sag=lambda x:Yl+60*(1-((x-1400)/900.)**2)
    def f(c):
        town(c,'abend');R_(c,-600,-1000,5200,2300,'#FFB36B',0,.12);[R_(c,x-10,-400,20,2000,'#5B2B46') for x in(480,2320)];ln(c,[(x,sag(x)) for x in np.linspace(490,2310,30)],7)
        def peg(x): G_=Pic(c,5,(1,1.2),INK);G_.group([(rrect(x-8,sag(x)-26,16,52,4),'#FFD66B')])
        for i,(w,x) in enumerate((('paw',850),('gus',1150),('mag',1450),('blip',1760))):
            a=.10*sin(t*.16+i*.9);gone=w=='blip' and BPOP<=t<BRET
            c.save();c.translate(x,sag(x));c.rotate(a*57.3)
            if not gone:
                q=P(w,0,360 if w!='gus' else 390,yaw=.0,m=M(16,0,-.6),lid=(.4,.4),brow=.2,px=0.,py=.2,wea=None,fl=(-16,8,.5),fr=(16,8,.5),hl=(-30,-36),hr=(30,-36) if w!='paw' else (60,-60))
                if w=='blip' and t>=BRET: q.update(m=M(13,0,-.9),lid=(.5,.5))
                if t>=TNOS and w=='mag': q.update(**{**NQ_('mag'),**dict(ex='zu',m=M(20,0,1.))})
                elif t>=OLK: q.update(px=.9 if x<1450 else -.9,py=.0,lid=(.1,.1),brow=.8,m=M(12,.2,-.3))
                hero(c,w,act(w,q,t),7.,t);[Pg(c,[(p,r-18*z),(p+4*z,r-4*z),(p+18*z,r),(p+4*z,r+4*z),(p,r+18*z),(p-4*z,r+4*z),(p-18*z,r),(p-4*z,r-4*z)],'#FFFFFF') for p,r,z in((-70,190,abs(sin(t*.2+i))),(66,130,abs(sin(t*.2+i+1.4))))]
                if w=='gus': # and his cloud, nicely blow-dried
                    cloud(c,0,60,1.05,'wolke',t,6.);[F(c,ell(sg*70,40,20,18),'#FFFFFF') or rd(c,ell(sg*70,40,20,18),6) for sg in(-1,1)];G_=Pic(c,5,(1,1.2),INK);G_.group([(blob([(-4,16),(-30,2,0),(-30,32,0)]),'#FF4F9A'),(blob([(4,16),(30,2,0),(30,32,0)]),'#FF4F9A'),(ell(0,16,8,8),'#FF4F9A')])
            c.restore();peg(x);w=='blip' and (poof(c,x,sag(x)+330,(t-BPOP)/7.),poof(c,x,sag(x)+330,(t-BRET)/7.))
        c.save();c.translate(2040,sag(2040)+4);c.rotate(6*sin(t*.2));dish(c,'kanne',.9,'#FFF6E6','#FFFFFF',5,1.) if 0 else (c.translate(0,110),dish(c,'kanne',.95,'#FFF6E6','#FFFFFF',5,1.),[(F(c,ell(sg*19+2,-52,11,13),'#FFB81F'),rd(c,ell(sg*19+2,-52,11,13),3),F(c,ell(sg*19+2,-52,4.6,6.4),INK)) for sg in(-1,1)],ln(c,[(-7,-32),(0,-29),(9,-32)],3.4));c.restore();peg(2040)
        for i,x in enumerate((870,1180,1460,1780)): u=((t-DRIP)*.06+i*.27)%1.;t>=DRIP and F(c,ell(x,lerp(760,1300,u*u),6,10),'#BFEFFF')
    o=pic(f,mtx(1.24,1430,600))
    return o
def iris(o,x,y,r): Mk=np.zeros((H,W),np.uint8);cv2.circle(Mk,(int(x*8),int(y*8)),int(max(0,r)*8),255,-1,cv2.LINE_AA,3);k=cv2.merge([Mk]*3);return cv2.add(cv2.multiply(o,k,scale=1/255.),cv2.multiply(np.full_like(o,(51,18,29)),255-k,scale=1/255.))
def frame(t):
    for f,n in((OUT,sO),(CLN,sC),(TINY,sT),(Z,sZ),(Y,sY),(X,sX),(W_,sW),(V,sV),(U,sU),(S,sS),(R,sR),(M_,sM),(K,sK),(J,sJ),(I_,sI),(H_,sH),(G,sG),(E_,sE),(D,sD),(B,sB),(A,sA)):
        if t>=f: o=n(t);break
    if t<10: o=iris(o,960,540,1300*sm(0,10,t)**1.3+2)
    if t>=IRIS: r=max(lerp(1300,120,sm(IRIS,IRIS+10,t)) if t<END-7 else 120*(1-sm(END-7,END-2,t)),0.);o=iris(o,970,545,r)
    return o
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'lo_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/lo1.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/lo1.jpg',frame,[int(x) for x in sys.argv[1:]],760,3)
