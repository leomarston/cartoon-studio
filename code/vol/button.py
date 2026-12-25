"""button.py: the third test. Not funny and not fast. The smallest one takes off its face, because it has nothing else to give. python3 button.py A:0,20 B:10 -> /tmp/bt.jpg, 'all A B C E' -> mp4"""
from chase import *
from move import *
GY=936
def wall():
    """a corner, and nothing in it. The emptier it is, the smaller they are"""
    HZ=690;P=halls.Paint(1920,9);b1,b2,b3=P.f(11,620,160),P.f(12,120,420),P.f(13,900,44,4);one=np.ones((H,1920),np.float32);P.lay(one,'#35596A',b2,.20)
    for i in range(12): P.lay(P.m(halls.R4(240+i*176,-20,86,HZ),soft=2.4)*.30,'#2C4C5C',b2)
    P.lay(P.m(halls.R4(-20,-20,1980,200),soft=70.,rough=0)*.75,'#16262F')
    P.lay(P.m(halls.R4(-20,HZ-60,1960,62),rough=.5),'#4F7580',b3);P.lay(P.m(halls.R4(-20,HZ-6,1960,14),soft=2.,rough=.4)*.85,'#16232C')
    fl=P.m(halls.R4(-20,HZ+4,1960,500),rough=.3);P.lay(fl,'#4B4058',b3,.30)
    for i in range(-9,14): x=960+i*170;x2=960+i*430;P.lay(P.m([(x,HZ+5),(x+3,HZ+5),(x2+9,1100),(x2-2,1100)],soft=1.2,rough=.5)*.7,'#2B2338')
    # the wall that ends their way: nearer, darker
    P.lay(P.m([(-20,-20),(196,-20),(196,HZ+2),(-20,HZ+190)],rough=.6),'#1F3642',b1,.2);P.lay(P.m([(-20,HZ+92),(196,HZ-58),(196,HZ+4),(-20,HZ+192)],rough=.5),'#385560',b3);P.lay(P.m([(188,-20),(202,-20),(202,HZ),(188,HZ)],soft=3.)*.7,'#132029')
    v=1-.46*np.clip(((P.X-900)/1180)**2+((P.Y-560)/760)**2-.22,0,1);P.I*=v[...,None];return P.out()
if not os.path.exists(T+'corner.png'): cv2.imwrite(T+'corner.png',wall())
BG=cv2.imread(T+'corner.png');mixs=lambda a,b,u:cv2.addWeighted(a,1-u,b,u,0)
COLD=np.array([[1.10,.20,0,20],[0,1.44,0,26],[0,.10,1.16,20]],np.float32)
BLIT={0:cv2.transform(BG,COLD),1:cv2.transform(BG,WARMM)};DIM=cv2.transform(BG,mat(.60,.54,.52))
def pool(x,r,k=1.):
    """the light he throws: a round place on the floor, and what of it goes up the wall"""
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);p=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF);c.save();c.clipRect(skia.Rect(0,694,W,H));c.drawOval(skia.Rect.MakeXYWH(x-r*1.25,900-r*.36,r*2.5,r*.72),p);c.restore();c.save();c.clipRect(skia.Rect(0,0,W,694));k>.02 and c.drawOval(skia.Rect.MakeXYWH(x-r*1.06,694-r*1.06*k,r*1.9,r*2.12*k),p);c.restore();return cv2.GaussianBlur(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,3].copy(),(0,0),3.)
SF=1.22;VF_=View(0,GY,SF,.10);VK_=View(1500,GY+16,1.92,.10)
def glowc(out,L,col,k=1.,s=18):
    g=np.zeros((H//4,W//4,3),np.uint8);[cv2.circle(g,(int(x/4),int(y/4)),int(r/4),col,-1) for x,y,r in L];return cv2.add(out,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(g,(0,0),s),(W,H),interpolation=cv2.INTER_LINEAR),alpha=k))
def wide(fl,fx,mo,mx,mh,cr_,warm=0.,px=560,pr_=600,pk=1.,btn=None,cast=1.,jit=0,fxs=None,cam=(1.,960,540),mfront=False):
    """the picture from the side: he on the right, too large for it; they on the left"""
    kz,cx_,cy_=cam;Z=np.float32([[kz,0,960-cx_*kz],[0,kz,540-cy_*kz],[0,0,1]]);zw=(lambda a:a) if kz==1. else (lambda a:cv2.warpAffine(a,Z[:2],(W,H),flags=cv2.INTER_CUBIC));zp=lambda x,y:(960+(x-cx_)*kz,540+(y-cy_)*kz)
    lit=zw(pool(px,pr_,pk));l3=cv2.merge([lit]*3);L_=zw(mixs(BLIT[0],BLIT[1],warm));VA=View(*zp(fx+jit,GY),SF*kz,.10);VM=View(*zp(mx,GY+6-mh),SF*kz,.10);VKz=View(*zp(1500,GY+16),1.92*kz,.10)
    def two(c):
        mote_=lambda c=c:(drawm(c,VM,mo,4.2),btn and loosebtn(c,VM,*btn,w=4.2));parts=[(0,lambda:draw(c,VA,fl,4.6)),(1,mote_ if not mfront else (lambda:None))]
        [f_() for _,f_ in (parts if mo.get('infront',1) else parts[::-1])]
    fc,fa=layer(two);kc,ka=layer(lambda c:drawc(c,VKz,cr_,4.8));nc,na=layer(lambda c:(drawm(c,VM,mo,4.2),btn and loosebtn(c,VM,*btn,w=4.2))) if mfront else (None,None);aa=fa if na is None else cv2.max(fa,na)
    sh=np.zeros((H,W),np.uint8)
    if cast>0: g=1.34;sx=1230;sy=GY;S3=np.float32([[g,-.10,sx*(1-g)+.10*sy+20],[0,g*1.02,sy*(1-g*1.02)-14],[0,0,1]]);sh=cv2.warpAffine(aa,(Z@S3@np.linalg.inv(Z))[:2],(W,H));sh[max(0,min(H,int(zp(0,694)[1]))):]=0;sh=cv2.GaussianBlur(sh,(0,0),3.4)
    fs=layer(lambda c:(c.drawOval(skia.Rect.MakeXYWH(fx-160,GY-20,270,46),fillp('#000000')) if fl['pos'][1]<30 else None,c.drawOval(skia.Rect.MakeXYWH(mx-92,GY-6+mh*.1,150,30),fillp('#000000')),c.drawOval(skia.Rect.MakeXYWH(1290,GY-10,520,60),fillp('#000000'))))[1];fs=zw(cv2.GaussianBlur(fs,(0,0),4.))
    sm=cv2.max(cv2.convertScaleAbs(sh,alpha=cast),fs);D_=cv2.transform(L_,mat(.44,.40,.38));out=mixm(zw(DIM),mixm(L_,D_,cv2.merge([sm]*3)),l3);out=cv2.multiply(out,cv2.merge([cv2.bitwise_not(cv2.convertScaleAbs(fs,alpha=.35))]*3),scale=1/255.)
    # figures: what stands in his light has it from the right
    fm=soft_mask([[zp(px+pr_*1.12*cos(a),700+640*sin(a)) for a in np.linspace(0,2*pi,30)]],70);f3=cv2.merge([fm]*3);tone=lambda q:mixm(cv2.transform(q,mat(.62,.52,.50)),mixs(cv2.transform(q,cw),cv2.transform(q,mat(.96,1.0,1.06)),warm),f3);cw=np.array([[1.02,.02,0,2],[0,1.03,0,2],[0,0,.92,0]],np.float32);out=ov(out,fa,tone(fc))
    HC=RY(cr_['yaw'])@V(*cr_['head']);lp=[VKz(HC+RY(cr_['yaw'])@rot((1,0,0),-cr_['hp'])@V(s*46,100,16))[:2] for s in(-1,1)]
    bm=soft_mask([[(x+10,y-46*kz),(x+10,y+46*kz),zp(px+pr_*.9,940),zp(px-pr_*1.1,940),zp(px-pr_*1.0,max(60,694-pr_*pk))] for x,y in lp],50);tint=(30,38,24) if warm<.5 else (8,22,32);out=cv2.add(out,cv2.multiply(np.full_like(out,tint),cv2.merge([bm]*3),scale=1/255.))
    out=ov(out,ka,mixs(cv2.transform(kc,mat(.66,.62,.60)),cv2.transform(kc,mat(.80,.82,.84)),warm))
    if na is not None: out=ov(out,na,cv2.add(tone(nc),cv2.multiply(np.full_like(out,tint),cv2.merge([na]*3),scale=.9/255.)))
    if fxs: ec,ea=layer(fxs);out=ov(out,ea,ec)
    return glowc(out,[(x-6,y,64) for x,y in lp],(176,214,190),.62,11) if warm<.3 else glow(out,[(x,y,58*kz) for x,y in lp],.55*warm)
CB=dict(yaw=-1.16,head=(0,336,150),hp=.34,jaw=.30,cold=1.,pup=0.,lu=(.16,.16),la=(.8,.8),bag=1.15,bsw=(.2,-.5),shadow=0,neck=0.)
sadE=E_(.55,.9,.6,.5)
sh0=dict(yaw=.86,hip=(0,88,-10),lf=-.20,bf=.12,st=1.0,hp=-.10,look=(.45,.45),pup=.46,eye=1.14,br=((.8,-.5),(.8,-.5)),mouth=('line',-.8,.8),earL=E_(.35,1.0,.5,.3),earR=E_(.45,1.1,.5,.4),handL=((124,120,-26),'open',(.9,.1,.2),0),handR=((-128,128,30),'open',(-.9,.1,.2),0),footL=((34,0,14),.3,0),footR=((-40,0,-6),-.3,0),elL=(0,-1,-.3),elR=(0,-1,-.3),shadow=0)
sh1=P(sh0,st=.84,hip=(0,74,-20),lf=-.30,hr=-.16,hwt=.7,hw=(.10,-.20,-.24),lu=(.55,.55),la=(-.8,-.8),ll=(.25,.25),look=(.5,.2),mouth=('grit',1.,1.),earL=E_(.7,1.3,.9,.5),earR=E_(.8,1.3,.9,.6))
sh2=P(sh0,st=1.06,hip=(0,90,-6),lf=-.02,hwt=.9,hw=(.80,-.62,.0),lu=(.0,.0),look=(.25,-.75),pup=.72,mouth=('line',-.3,.55),br=((1.,-.2),(1.,-.2)),earL=E_(.15,.1,.2,.1,1.05),earR=E_(.5,.9,.7,.4))
sh3=P(sh2,st=1.16,lf=.44,bf=.10,hip=(0,84,18),hwt=.6,hw=(1.05,-.2,.0),look=(.55,-.45),pup=.52,eye=1.2,mouth=('scream',.62,.72),br=((1.1,-.6),(1.1,-.6)),handR=((-34,96,196),'open',(-.05,-.1,1),0),handL=((78,96,60),'open',(.4,.3,.8),0),elR=(-1,-.4,0),elL=(1,-.4,0),earL=E_(.15,-.1,-.2,.1,1.06),earR=E_(.25,.0,-.1,.2,1.04))
sh4=P(sh3,st=1.04,lf=.24,hip=(0,86,6),mouth=('line',-.7,.6),handL=((40,142,104),'relax',(-.3,.6,.5),0),handR=((-34,100,150),'relax',(-.05,-.5,1),0),earL=E_(.4,.5,.4,.3),earR=E_(.5,.6,.5,.4),pup=.62)
FA=follow(play([(sh0,'cut',9),(sh1,'whip',12),(sh2,'soft',7),(sh3,'snap',15),(sh4,'slow',14)]))
# the small one walks. Three steps, a stop, four steps
STEP=[(24,362,460),(30,460,556),(36,556,640),(50,640,700),(56,700,756),(62,756,806),(68,806,846)]
def walk(d):
    x=362
    for a,x0,x1 in STEP:
        if d>=a: u=min(1.,(d-a)/5.);x=x0+(x1-x0)*u*u*(3-2*u);st=(d-a)
    on=[(d-a) for a,_,_ in STEP if 0<=d-a<6];h=0.;sq=1.
    if on: j=on[-1];h=(4,13,17,10,0,0)[j];sq=(1.04,1.10,1.06,1.,.90,.97)[j]
    return x,h,sq,bool(on)
AN3=2*78
def A3(f):
    d=f//2;t=sin(d*.55);J=kf(d,(0,.18),(7,.22),(10,.95),(24,1.0),(40,.86),(60,.70),(78,.66));cp=dict(CB,jaw=J,head=(0,kf(d,(0,300),(9,336),(40,330),(78,300))+5*t,kf(d,(0,120),(9,168),(40,160),(78,176))),hp=kf(d,(0,.30),(10,.42),(40,.46),(78,.62))+.012*t,bag=1.15+.08*t,hy=0.)
    x,h,sq,mv=walk(d);fl=copy.deepcopy(FA[min(d,len(FA)-1)]);jit=(2.5 if d%2 else -2.5) if d<27 else 0
    look=dict(yaw=.75,hole=(1.25,1.25),ear=EM(-.2,.5,.6,-.2),sq=sq*(.97+.03*(d%2)),handL=((36,40,30),'u'),handR=((-30,40,34),'u'))
    if d>=22: look=dict(yaw=1.05,hole=(1.,1.),lf=.10,ear=EM(.05,.25,.4,.1),sq=sq)
    if 42<=d<49: look.update(yaw=.15 if d<46 else .8,hole=(1.2,1.2),ear=EM(-.25,.0,.2,-.2))      # he stops. Shall I? Goes on
    if d>=74: look.update(lf=-.24,hole=(1.2,1.2),ear=EM(.0,.75,.5,.1))
    look['shadow']=0;look['infront']=d>=25
    return wide(fl,430,look,x,h,cp,0.,px=600,pr_=590,jit=jit)
# ------------------------------------------------------------------ near: the only thing it has
MB=[]
def key(p,sp,n,b=None): MB.append((p,sp,n,b))
m0=dict(M0,yaw=.42,lf=-.20,hole=(1.25,1.25),ear=EM(-.1,.6,.4,-.1),shadow=0,handL=((40,34,26),'u'),handR=((-40,34,26),'u'),btn=1.,sq=1.)
def Mx(b,**k): q=copy.deepcopy(b);q.update(k);return q
m1=Mx(m0,yaw=.30,lf=.14,hole=(.62,.62),ear=EM(-.55,.4,.6,-.6),sq=.95);m2=Mx(m1,handL=((30,54,50),'u'),handR=((-30,54,50),'u'),hole=(.1,.1),sq=.93);m3=Mx(m2,sq=.84,lf=.22,hr=.10);m4=Mx(m2,sq=1.16,lf=-.10,btn=0.,handL=((27,50,78),'u'),handR=((-27,50,78),'u'),ear=EM(.0,-.2,-.2,.0,1.1))
m5=Mx(m4,sq=1.,lf=.02,yaw=.20,handL=((27,34,70),'u'),handR=((-27,34,70),'u'),ear=EM(-.3,.3,.4,-.3));m6=Mx(m5,sq=1.13,lf=-.16,yaw=.36,hip=(0,60,0),handL=((25,122,46),'u'),handR=((-25,122,46),'u'),footL=((17,0,10),.3,.35),footR=((-17,0,4),-.3,.35),ear=EM(-.35,.9,.5,-.2))
MS=[]
def seq(K):
    cur=K[0][0];out=[cur]*K[0][2]
    for p,sp,h in K[1:]:
        for u in SP[sp]: out.append(mix_(cur,p,u) if (cur['btn']<.05)==(p['btn']<.05) else Mx(mix_(cur,p,u),btn=0. if u>.3 else 1.))
        out+= [p]*h;cur=p
    return out
MS=seq([(m0,'cut',10),(m1,'soft',6),(m2,'soft',5),(m3,'soft',3),(m4,'pop',4),(m5,'soft',11),(m6,'slow',13)])
OFF=next(i for i,m in enumerate(MS) if m['btn']<.05);BN3=2*len(MS)
BB=cv2.GaussianBlur(cv2.resize(cv2.transform(BG,COLD)[420:960,300:1260],(1920,1080),interpolation=cv2.INTER_CUBIC),(0,0),15);BB=cv2.transform(BB,mat(.80,.78,.76))
def hold_(m): h=(np.asarray(m['handL'][0],float)+np.asarray(m['handR'][0],float))/2;return h
def B3(f):
    d=f//2;m=dict(MS[d]);out=BB.copy()
    # far behind, soft: the big friend with his hand still in the air
    fc,fa=layer(lambda c:draw(c,View(300,1010,1.75,.12),P(sh4,yaw=.7) if d<OFF else P(sh3,yaw=.7,handL=((110,190,40),'open',(.5,.7,.2),0)),5.));fc=cv2.GaussianBlur(fc,(0,0),13);fa=cv2.GaussianBlur(fa,(0,0),13);out=ov(out,fa,cv2.transform(fc,mat(.70,.68,.66)))
    VM=View(1060,968,5.0,.12);sd=cv2.GaussianBlur(layer(lambda c:c.drawOval(skia.Rect.MakeXYWH(760,920,560,100),fillp('#000000')))[1],(0,0),12);out=cv2.multiply(out,cv2.merge([cv2.bitwise_not(cv2.convertScaleAbs(sd,alpha=.6))]*3),scale=1/255.)
    m['thr']=.25*sin(max(0,d-OFF)*1.1)*math.exp(-max(0,d-OFF)*.10)
    def g(c):
        drawm(c,VM,m,3.4)
        if m['btn']<.05: B=RY(m['yaw']);h=hold_(m);up=h[1]>90;loosebtn(c,VM,tuple(B@(h+V(0,14 if up else 4,6))),tuple(B@V(0,.30 if up else .55,1)),w=3.4)
    mc,ma=layer(g);tn=cv2.transform(mc,np.array([[1.0,.02,0,2],[0,1.02,0,2],[0,0,.93,0]],np.float32));out=ov(out,ma,tn)
    e=cv2.subtract(ma,cv2.warpAffine(ma,np.float32([[1,0,-12],[0,1,9]]),(W,H)));return ov(out,cv2.convertScaleAbs(e,alpha=.75),cv2.multiply(np.full_like(out,(226,246,226)),cv2.merge([cv2.convertScaleAbs(e,alpha=.75)]*3),scale=1/255.))
# ------------------------------------------------------------------ nobody in there. Then somebody
CN3=2*84
def C3(f):
    d=f//2;t=sin(d*.6)
    pu=kf(d,(33,0),(35,.13),(41,.16),(42,.0),(47,0),(49,.20),(53,.24),(60,.62),(68,1.05));cold=kf(d,(47,1.),(66,0.));J=kf(d,(0,.60),(30,.56),(36,.40),(42,.52),(47,.50),(58,.24),(62,.15),(63,0.));lid=kf(d,(0,.14),(33,.10),(38,.02),(50,.05),(64,.26),(84,.30));la=kf(d,(0,.8),(33,.8),(40,.0),(56,-.6),(84,-.75));q_=d%2*2-1
    sh=1.2 if d<33 else (3.2 if 33<=d<58 else 0);rf=kf(d,(10,-1.5),(18,-.46),(84,-.46))
    cp=dict(yaw=.0,head=(0,250+ (0 if d<58 else kf(d,(58,0),(74,-16))),130),hp=kf(d,(0,.10),(58,.12),(74,.26)),hr=kf(d,(50,0),(74,.10)),jaw=J,cold=cold,pup=pu,look=(kf(d,(33,0),(84,0))+(.08*q_ if 33<=d<53 else 0),kf(d,(33,-.83),(60,-.83),(70,-.42),(84,-.42))),lu=(lid,lid),la=(la,la),ll=(kf(d,(58,0),(74,.16)),)*2,refl=((0,rf,.25) if d<33 else (0,rf,.25,0)) if d>=10 and pu<.86 else None,ls=(1.,1.) if d<33 else (1.03,1.03) if d<58 else (1,1),bag=1.1,shadow=0)
    VC=View(985+sh*q_,1712,4.25,.0);bg=cv2.GaussianBlur(cv2.resize(cv2.transform(BG,mat(.42,.40,.40))[60:600,900:1860],(1920,1080),interpolation=cv2.INTER_CUBIC),(0,0),12)
    kc,ka=layer(lambda c:drawc(c,VC,cp,3.8));u=1-cold;out=ov(bg,ka,mixs(cv2.transform(kc,mat(.88,.84,.78)),cv2.transform(kc,mat(.86,.92,.98)),u))
    HC=np.asarray((0,0,0.))+V(*cp['head']);lp=[VC(HC+rot((1,0,0),-cp['hp'])@V(s*46,98,16))[:2] for s in(-1,1)]
    return out if u<.05 else glow(out,[(x,y,150) for x,y in lp],.38*u)
# ------------------------------------------------------------------ he puts it back
sh5=P(sh4,st=.92,lf=.12,hip=(0,78,0),hp=.12,lu=(.30,.30),la=(-.6,-.6),look=(.5,-.3),pup=.95,eye=1.,mouth=('line',.15,.7),br=((.5,-.5),(.5,-.5)),handL=((40,118,92),'relax',(-.4,.5,.4),0),handR=((-36,112,96),'relax',(.4,.5,.4),0),earL=E_(.75,.4,.6,.8),earR=E_(.85,.5,.6,.8))
sit=P(sh5,pos=(0,0,0),hip=(0,44,-16),lf=-.10,st=.98,hp=.05,lu=(.42,.42),mouth=('smile',.55,.8),footL=((40,6,92),.35,-1.1),footR=((-40,6,92),-.35,-1.1),handL=((74,20,30),'relax',(.3,-.6,.5),0),handR=((-74,20,30),'relax',(-.3,-.6,.5),0),earL=E_(1.0,.3,.5,1.1),earR=E_(1.1,.35,.5,1.1))
FE=follow(play([(sh4,'cut',22),(sh5,'slow',14),(sit,'drop',34)]));EN3=2*72
CAM=(1.42,745,672)
def E3(f):
    d=f//2;t=sin(d*.4);hy=kf(d,(0,300),(4,300),(20,96),(30,84),(72,80));hz=kf(d,(0,176),(4,176),(20,226),(26,226),(29,254),(33,240),(72,240))
    cp=dict(CB,cold=0.,jaw=0.,head=(0,hy+2*t,hz),hp=kf(d,(0,.62),(6,.55),(20,.10),(72,.06)),pup=1.1,look=(0,-.35),lu=(.30,.30) if d<40 else (.52,.52),la=(-.7,-.7),ll=(.14,.14) if d<40 else (.30,.30),bag=kf(d,(0,1.1),(30,.9),(40,1.0),(72,.85)),bsw=(.2,-.3))
    on=d>=29;mx=846 if d<28 else 836 if d<31 else 842
    if d<6: m=Mx(m6,yaw=1.12);h=(0,136,52);F=(1,.35,.3)
    elif d<29: u=min(1.,(d-6)/6.);m=mix_(Mx(m6,yaw=1.12),Mx(m5,yaw=1.12,ear=EM(-.2,.5,.5,-.1)),u);h=None
    elif d<40: m=Mx(m0,yaw=1.12,lf=-.10,sq=(.80,.90,1.10,1.04,1.,1.,1.,1.,1.,1.,1.)[d-29],hole=(.1,.1) if d<33 or d==36 else (1.1,1.1),ear=EM(0,.2,.1,0,1.05))
    else: u=min(1.,(d-40)/4.);m=mix_(Mx(m0,yaw=1.12,ear=EM(0,.2,.1,0,1.05)),Mx(m0,yaw=.42,ls=-.30,smile=1.,sq=1.02,handL=((66,64,14),'u'),handR=((40,24,52),'u'),ear=EM(-.5,.2,.3,-.7)),u);mx+=22*u
    m=dict(m,shadow=0,infront=1,smile=1. if d>=43 else 0.);b=None
    if not on: B=RY(1.12);hh=hold_(m);b=(tuple(B@(hh+V(0,10,8 if d<26 else 2))),tuple(B@V(0,.25,1)))
    def fx(c):
        if 29<=d<32: x,y=View(960+(836-CAM[1])*CAM[0],540+(GY+6-CAM[2])*CAM[0],SF*CAM[0],.10)(RY(1.12)@V(0,55,60))[:2];dashes(c,[(x+cos(a)*52,y+sin(a)*52,x+cos(a)*(78+14*(d-29)),y+sin(a)*(78+14*(d-29))) for a in np.linspace(-2.7,-.4,6)],8-2*(d-29))
    return wide(copy.deepcopy(FE[min(d,len(FE)-1)]),430,m,mx,0,cp,1.,px=kf(d,(0,600),(20,730)),pr_=kf(d,(0,590),(20,560)),pk=kf(d,(0,1.),(20,.72)),btn=b,cast=.9,cam=CAM,mfront=d>=29,fxs=fx if 29<=d<32 else None)
SH3=dict(A=(A3,AN3),B=(B3,BN3),C=(C3,CN3),E=(E3,EN3))
if __name__=='__main__':
    N_=sum(n for _,n in SH3.values());print('frames',N_,round(N_/24,1),'s',{k:v[1] for k,v in SH3.items()},'off',OFF)
    if sys.argv[1:2]==['all']:
        for k in(sys.argv[2:] or 'ABCE'):
            fn,n=SH3[k];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p',T+f'button_{k}.mp4'],stdin=subprocess.PIPE)
            for f in range(0,n,2): b_=np.ascontiguousarray(fn(f)).tobytes();p.stdin.write(b_);p.stdin.write(b_)
            p.stdin.close();p.wait();print(k,n,flush=True)
    else:
        R_=[]
        for a in sys.argv[1:]:
            k,l=a.split(':')
            for q in l.split(','): im=cv2.resize(np.ascontiguousarray(SH3[k][0](int(q)*2)),(960,540),interpolation=cv2.INTER_AREA);cv2.putText(im,k+q,(8,26),0,.8,(255,255,255),2,16);R_.append(im)
        while len(R_)%2: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/bt.jpg',np.vstack([np.hstack(R_[j:j+2]) for j in range(0,len(R_),2)]),[1,88])
