"""nebel1.py: "Thick fog". python3 nebel1.py 640 s1:0 ... -> /tmp/fa.jpg; 'all' -> /home/claude/test/nebel1.mp4
Something comes up the river that can be anything one's afraid of. The smallest of them isn't"""
from nebel import *
import licht1 as L1
from licht1 import kr,flach,bald,strahl,lampe,lichtbogen,schweif,brocken,staub,LAMPEN,GP,KNIE,KAMPF,AUS,SCHLAG,RUTSCH,FLUG,HOCKE,KY,tm
TE=np.float32([66,128,146]);NF='#4F97A6'
CF=dict(cl=('#3B7F92','#326F84','#3B7F92'))
def kn(n,z,cx,cy,f,T=0,neb=0.,rot=0.,sh=(0,0),lz=.9,hell=1.,vor=None,hin=None,oben=.55):
    """like kr, with fog between here and there. oben: how much less of it there is at the top"""
    b=B('l_'+n);cx+=sh[0];cy+=sh[1];a=rad(rot);ca,sa=cos(a)*z,sin(a)*z;M=np.float32([[ca,-sa,960-ca*cx+sa*cy],[sa,ca,540-sa*cx-ca*cy]]);bg=cv2.warpAffine(b,M,(1920,1080),flags=cv2.INTER_CUBIC if z>=1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    if hell!=1.: bg=cv2.convertScaleAbs(bg,alpha=hell)
    if neb>.01: g_=np.clip(np.linspace(oben,1.25,1080,dtype=np.float32),0,1)[:,None,None]*neb;bg=np.clip(bg*(1-g_)+TE*(.62+.38*hell)*g_,0,255).astype(np.uint8)
    def g(c): hin and hin(c);c.save();c.translate(960,540);c.rotate(rot);c.scale(z,z);c.translate(-cx,-cy);f(c,3.4/z**lz);c.restore();vor and vor(c)
    return bild(g,bg)
def baenke(T,k=1.,tief=0,s=1.):
    """what lies along the ground in front of everybody"""
    def g(c):
        if k>.05: dunst(c,T,1010-40*k,150*k,2.2,'#5FA9B2',.42*min(1,k),3,s=1.3*s);dunst(c,T,1080-30*k,170*k,4.6,'#79BFC0',.50*min(1,k),8,s=1.7*s)
    return g
def hinten_(T,k=1.,y=760):
    def g(c): dunst(c,T,y,190*k,-1.1,'#4A93A2',.45*k,5,s=1.5);dunst(c,T,y+110,170*k,1.5,'#5CA5B0',.40*k,6,s=1.8)
    return g
def laecheln(c,G): pass
SI=dict(hu=(0,-60),br=(-6,-190),ko=(2,-280,2),bl=[(60,-50),(76,40)],br_=[(80,-40),(100,50)],al=[(-60,-130),(-20,-60)],hl='faust',hal=60,ar=[(70,-160),(120,-120)],har=20,saum=(-60,90,10))
REIT=dict(hu=(-20,-120),br=(24,-238),ko=(54,-322,8),bl=[(40,-90),(-60,-24)],br_=[(86,-110),(50,-16)],al=[(90,-170),(150,-110)],hal=20,ar=[(50,-160),(140,-90)],har=30,wind=1.,saum=(-90,90,-40))
def neb_w(x): return EA['soft'](min(1.,max(0.,x)))
def reiter(c,x,y,s,t,g,lw,u=.5,mila_=1,klein_=1,st=None,D=None,T=0,kg='rund',km='o',gz='schreck',px=0.,py=0.,i=None,fl=0,li=(-.5,-.86),**k):
    """the lot of them, on the run"""
    i=(t//3)%4 if i is None else i;dy=(-387,-508,-473,-442)[i];c.save();c.translate(x,y);c.scale((-1 if fl else 1)*s,s);BL[:]=[px,py];A=lauf_s(i);A['bau']=None;S_.schluck(c,0,0,1.,A,lw/s,t=t,an=0.,g=gz,li=li,schatten_=k.get('schatten',1))
    BL[:]=[0,0]
    if klein_: kl(c,136,dy-74+10*sin(t*1.1),.72,kg,km,t,rot=8*sin(t*.8),lw=lw/s,schatten_=0,ohr=.5,px=k.get('kpx',0.),arme=[[(-52,-46),(-60,-20),(-40,-4)],[(52,-46),(60,-20),(44,-4)]])
    if mila_: mila(c,-70,dy+96,.80,D or REIT,g,lw/s,st=st or ((40,-60),(330,-330)),t=t,schatten_=0,u=u,li=li,px=k.get('mpx',.4),py=k.get('mpy',0.),nick=k.get('nick',0.),zit=k.get('zit',0.))
    c.restore()
# ------------------------------------------------------------------ 1 to 5 it comes
LI=[(random.Random(i*3+1).uniform(40,2560),random.Random(i*3+2).uniform(560,1230)) for i in range(110)]
def s1(T):
    t=two(T);e=lerp(600,1010,EA['rein'](lin(4,92,T))**.75);cy=lerp(560,720,neb_w(T/92.))
    def f(c,lw):
        for x,y in LI:
            k=(y-560)/670.;an=lin(e+34,e+70,y);an=an if y>e else 0.
            if an>.02: r=6+16*k;schein(c,x,y,r*5,'#FF9A2E',.5*an);c.drawCircle(x,y,r*.7,skia.Paint(AntiAlias=True,Color=col('#FFF0C0',an)))
        y0=574;n=6
        for j in range(n):                                          # one row behind the other, the nearest is the lightest
            u_=(j+1.)/n;yy=y0+(e-y0)*u_;R=random.Random(j+4);k_=.45+.75*u_*min(1.,(e-560)/300.);p=skia.Path();cl=mix('#3F8296','#A6DCD0',u_);bg_=int(26/k_*.8)+2;v=(1. if j%2 else -1.)*T*(1.+j*.5)
            for i in range(-2,bg_): x=i*140*k_+R.uniform(-30,30)+v-60;w=R.uniform(100,170)*k_;h_=R.uniform(26,54)*k_;p.addOval(skia.Rect.MakeLTRB(x-w,yy-58*k_-h_+8*sin(i+T*.05),x+w,yy-58*k_+h_*1.2))
            p.addRect(skia.Rect.MakeLTRB(-300,yy-58*k_,2900,yy-10*k_))
            for i in range(-2,bg_): x=i*140*k_+R.uniform(-30,30)-v+20;w=R.uniform(90,170)*k_;h_=R.uniform(16,40)*k_;p.addOval(skia.Rect.MakeLTRB(x-w,yy-10*k_-h_,x+w,yy-10*k_+h_+5*sin(i*1.7+T*.06)))
            p.setFillType(skia.PathFillType.kWinding);c.saveLayerAlpha(None,int(255*.93));c.drawPath(schieb(p,0,16*k_),skia.Paint(AntiAlias=True,Color=col(mix(cl,'#1E3A66',.35))));c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl)));c.restore()
    return kr('dach',.95,1330,cy,f)
def G_(c,lw,**k): return Zt(c,lw,**k)
def trio(c,x,y,s,t,lw,i,arm=0.,gM='ruhig',gS='rund',gK='rund',kK='zu',u=.5,px=.5,an=1.,pyM=0.,st=None,**k):
    """a walk home. it carries the lot"""
    h=-22*abs(sin(2*pi*(i%8)/8));D=gang(i);c.save();c.translate(x,y);c.scale(s,s);gross(c,0,0,1.,D,gS,t,lw/s,px=px)
    kl(c,34+4*sin(t*.4),-690+h,.72,gK,kK,t,lw=lw/s,schatten_=0,px=k.get('kpx',.4),rot=k.get('krot',5*sin(t*.35)),arme=[[(-52,-46),(-62,-22),(-50,-2)],[(52,-46),(62,-22),(50,-2)]])
    q=EA['soft'](arm);mila(c,-196,-520+h,.80,{**SI,'ar':[(lerp(70,90,q),lerp(-160,-250,q)),(lerp(120,170,q),lerp(-120,-330,q))],'har':lerp(20,-50,q),'ko':(2,-280+3*sin(t*.4),2-6*q)},gM,lw/s,st=st or ((lerp(80,60,q),lerp(60,-60,q)),(lerp(210,330,q),lerp(-430,-560,q))),an=an,t=t,schatten_=0,u=u,py=pyM-.5*q,px=.4);c.restore()
def s2(T):
    t=two(T);i=(T//4);x=1150+T*7.2;X=[1980,2560,1400];AN=70;arm=lin(48,62,t)-lin(80,92,t);gM=verlauf(T,[(0,'ruhig'),(50,'grins'),(78,'froh')])
    def f(c,lw):
        for k,q in enumerate((900,1420,1940,2460)): lampe(c,lw,q,KY-30,1.05,(0. if T<AN else 1.) if q==1940 else 1.,t)
        trio(c,x,KY+30,.93,t,lw,i,arm,gM,'rund' if T<74 else 'froh','rund','zu' if T<AN else 'froh');AN<=T<AN+9 and strahl(G_(c,lw),1940,KY-690,T-AN,12,110)
    return kn('kai',1.0,lerp(1330,1760,T/104.),640,f,T,neb=.22*lin(50,104,T),vor=baenke(T,.55*lin(60,104,T)))
def s3(T):
    t=two(T);DR=14;g=bald(T,[(0,'rund'),(DR+2,'rund'),(26,'schreck')]);r=-14*EA['pop'](lin(DR,DR+10,t));zu=.85 if DR-2<=T<DR+2 else 0.;px=.8 if T<DR else -.9
    def v(c):
        lw=4.6;G=G_(c,lw,li=(-.5,-.86),rand=(12,RI));b=16*abs(sin(T*pi/8.));G.form([(glatt([(-300,1500),(-200,1010+b),(140,850+b),(400,760+b),(540,560+b,0),(660,800+b),(960,830+b),(1260,800+b),(1390,560+b,0),(1520,760+b),(1800,850+b),(2100,1010+b),(2300,1500)]),SK,SKD)],lw=lw*.6)
        kl(c,960,850+b,3.6,g,'zu' if T<26 else 'o',t,rot=r+3*sin(t*.35),px=px,zu=zu,lw=lw,schatten_=0,ohr=.25*lin(26,30,T),sq=1+.10*math.exp(-max(0,T-26)*.2)*(T>=26));k=lin(18,46,T);dunst(c,T*2,1500-900*k,320,5,'#79BFC0',.85*k,4,s=2.4);dunst(c,T*2,1560-760*k,300,8,'#A6DCD0',.6*k,9,s=2.8)
    return kn('kai',1.5,2300+T*2,420,lambda c,lw:None,T,neb=.3+.4*lin(16,46,T),vor=v)
def s4(T):
    t=two(T);u_=.115*math.exp(2.45*(T/60.)**1.25)
    def f(c,lw):
        Q=[.115*1.32**k*(1+.0*k) for k in range(14)];alle=sorted([(u,0,X) for X,u in LAMPEN]+[(u,1,k) for k,u in enumerate(Q)]);l_=lin(.03,.0,0)
        for u,a,v in alle:
            if a==0: x,y=GP(v,1190,u);an=lin(u_*1.0,u_*1.35,u);lampe(c,lw*max(.35,u),x,y,1.18*u,an,t)
            elif u<u_:
                R=random.Random(v);B_=[];k=lin(u,u*1.32,u_)
                for i in range(16): X=-700+i*215+R.uniform(-60,60)+40*sin(T*.08+i+v);r=R.uniform(260,420);B_.append(ell(*GP(X,1190-R.uniform(60,420)*(.5+.5*k)-90,u),r*u,r*u*.82))
                cl=mix('#3F8296','#A6DCD0',min(1.,v/9.));c.saveLayerAlpha(None,int(255*(.55+.35*k)));p=skia.Paint(AntiAlias=True,Color=col(cl));x0,y0=GP(-900,1000,u);x1,y1=GP(2800,1400,u);c.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),p);B_+=[ell(*GP(X_+30*sin(T*.07+X_),1400,u),190*u,70*u) for X_ in range(-900,2900,230)];[c.drawPath(b,p) for b in B_];p2=skia.Paint(AntiAlias=True,Color=col(mix(cl,'#ECFFF6',.35)));[c.drawPath(schieb(ell(b.getBounds().centerX(),b.getBounds().centerY(),b.getBounds().width()*.36,b.getBounds().height()*.32),-20*u,-40*u),p2) for b in B_];c.restore()
    return kr('gasse',.95,1120,650,f,rot=1.5*sin(T*.05))
def s5(T):
    t=two(T);DR=22;v=EA['soft'](lin(DR,DR+9,t));u=lerp(.55,-.62,v);g=verlauf(T,[(0,'ruhig'),(DR-6,'hmm'),(DR+2,'zu'),(DR+8,'staun'),(DR+26,'angst')],4);n=.55*sin(pi*lin(DR,DR+9,t));k=lin(4,58,T)
    def v_(c):
        mila(c,960+20*(1-v),1640,2.5,dict(ko=(6+14*(1-v),-484+18*n,6*(.5-v)),wind=.35+.2*sin(T*.2),ar=[(86,-330),(122,-262)],har=-10),g,4.4,t=t,u=u,nick=n+.1,px=.5 if T<DR else -.7,py=-.1,schatten_=0,st=((136,60),(136,-690)),li=(-.62,-.78),zit=1. if T>DR+26 else 0.)
        dunst(c,T*3,1500-520*k,300,7,'#79BFC0',.8*k,4,s=2.4)
    def h_(c): dunst(c,T*2,1300-900*k,420,-6,'#5CA5B0',.8*k,14,s=2.6)
    return kn('kai',1.6,2600-60*v,430,lambda c,lw:None,T,neb=.25+.6*k,hin=h_,vor=v_)
# ------------------------------------------------------------------ 6 to 9 it's something, or other
def s6(T):
    t=two(T);x=lerp(3700,900,T/84.);X=2300;px=lerp(.9,-.9,T/84.)
    def f(c,lw):
        nebel(c,dict(wolf(T//4),mund=None,zahn=None),t,x,KY-60,1.12,fl=1,a=.85,aug='hohl',**CF);dunst_(c,T)
        schein(c,X,KY-300,900,'#FFC24A',.30);kegel_licht(c,[(X+190,KY-620),(X+260,KY-620),(X+760,KY+60),(X-420,KY+60)],'#FFB23A',.10)
        gross(c,X-90,KY+30,.93,ANG,'schreck',t,lw,px=px,zit=1.);kl(c,X-90,KY-640,.72,'rund','o',t,lw=lw,schatten_=0,px=px,rot=6*px);mila(c,X+270,KY+40,.95,dict(ko=(16+8*px,-484,4*px),wind=.2),verlauf(T,[(0,'staun'),(40,'angst')]),lw,st=((92,-20),(92,-560)),t=t,u=.62*px,px=.5*px,zit=.6)
    return kn('kai',1.0,X+20,640,f,T,neb=.86,oben=.8,vor=baenke(T,1.))
def dunst_(c,T): c.save();c.translate(800,0);dunst(c,T,900,170,1.6,'#5CA5B0',.55,6,W=3000,s=1.8);c.restore()
def s7(T):
    t=two(T);px=bald(T,[(0,-.9),(16,0.),(20,.9),(38,.9)]);k=lin(6,30,T)
    def v(c):
        gross(c,960+6*sin(T*2.2),1960,2.05,ANG,'schreck',t,4.4,px=px,py=-.1,zit=1.6,schatten_=0,rand=(8,RI));G=G_(c,4.);kl(c,960,490,1.5,'schreck','wein',t,lw=4.4,px=px,zit=1.4,schatten_=0)
        for j,(x,y0) in enumerate(((690,560),(1250,610))): y=y0+((T*5+j*60)%130);G.form([(glatt([(x,y-34,0),(x+16,y+4),(x,y+20),(x-16,y+4)]),'#CFEFFF','#6FA8D8')],lw=2.)
    return kn('kai',1.7,2500,420,lambda c,lw:None,T,neb=.9,oben=.85,hin=hinten_(T,1.,600),vor=v)
def s8(T):
    t=two(T);AU,ZU=30,58;o=.25+.75*EA['hau'](lin(AU+6,AU+14,t));A=mal(puff(),4.4,60,-60);W_=wolfkopf(o);v=EA['rein'](lin(ZU,ZU+14,T))
    def f(c,lw): S=wandel(A,W_,lin(4,AU,t),t);nebel(c,S,t,960+lerp(-40,-260,v),900+lerp(90,560,v)+6*sin(T*.3),lerp(.92,3.3,v),aug='hohl',px=.6,pf=1.,rot=-6*v+2*sin(T*.4)*(T>AU))
    if T<AU+4: return kn('kai',1.2,2700,520,lambda c,lw:None,T,neb=.94,oben=.9,hin=hinten_(T,1.,640),vor=lambda c:f(c,4.))
    return flach('#123A52','#2C7688',960,520,f,T//3,30,'#4AA0A8')
def s9(T):
    t=two(T);DU,HO,LA_=16,22,34;X=2300;v=lin(HO,LA_,t);g=verlauf(T,[(0,'schrei'),(12,'angst'),(HO+2,'staun'),(HO+7,'schrei')],3)
    def f(c,lw):
        mx=X+190
        if T<LA_:
            mila(c,mx,KY+30,1.,D0 if T<HO+5 else {**HOCKE,'al':[(-90,-330),(-140,-430)],'hl':'offen','hal':-110,'ar':[(130,-330),(170,-440)],'hr':'offen','har':-70},g,lw,st=((92,-20),(92,-560)) if T<HO+5 else None,t=t,u=-.5,px=-.6,py=0. if T<HO else -.8,zit=1.);T>=HO+5 and stab(G_(c,lw),(mx+190,KY+30),(mx+290,KY-520),1.,t)
            D=zwi(ANG,HOCK_S,EA['soft'](lin(DU,HO,t))) if T<HO else zwi(HOCK_S,SPR,lin(HO,HO+5,t));sx=lerp(X-330,mx-10,v);sy=KY+30-430*4*v*(1-v)*.62-250*v;gross(c,sx,sy,.93,D,'schreck',t,lw,px=-.8 if T<HO else .3,zit=1.,schatten_=T<HO);kl(c,sx,sy-(640-230*lin(DU,HO,t)*(1-lin(HO,HO+5,t)))-120*v*(1-v)*4,.72,'schreck','o',t,lw=lw,schatten_=0,px=-.6)
        else:
            k=T-LA_;q=1+.22*math.exp(-k*.22)*cos(k*.75);G=G_(c,lw);k<12 and staub(c,mx,KY+30,k/12.+.05,1.5,4)
            for d,a in((350,-70),(420,-50)): a+=9*sin(k*.9)*math.exp(-k*.06);G.form([(schlauch([(mx+60,KY-40),(mx+d-70,KY-30),(mx+d-6,KY-44)],[30,28,25]),MAF,'#141836')]);stiefel(G,mx+d,KY-46,a,1.05)
            G.form([(schlauch([(mx-60,KY-36),(mx-300,KY-56),(mx-452,KY-120)],[27,25,21]),MA,MAD)]);stab(G,(mx-470,KY+34),(mx-440,KY-540),1.,t);handschuh(G,mx-458,KY-130,-80,'faust',1.12)
            c.save();c.translate(mx,KY-20);c.scale(1/math.sqrt(q)*1.,q);gross(c,0,0,.93,zwi(HOCK_S,KNAEUL,EA['soft'](lin(0,5,k))),'schreck',t,lw,px=-.8,zit=.8,schatten_=0);c.restore();ky=-470*q*.93-200*max(0,1-(k/8.))**1;kl(c,mx,KY-20+ky,.72,'rund',('o','zu')[k>12],t,lw=lw,schatten_=0,px=-.5,sq=1 if k<8 else 1-.2*math.exp(-(k-8)*.3)*cos((k-8)*.9))
            p=EA['pop'](lin(14,22,k));p>0 and kopf_d(G_(c,lw),mx-330-20*p,KY-10-70*p,-34+20*p,misch('presst','hmm',lin(18,24,k)),u=lerp(-.5,0.,lin(20,26,t-LA_)),t=t+9,px=0.,s=.98)
    return kn('kai',1.12,X+30,680,f,T,neb=.86,oben=.8,vor=baenke(T,.35),sh=ruck(T,LA_,20,.3) if T>=LA_ else (0,0))
HOCK_S=pose(rum=[(p[0]*1.10,p[1]*.70)+tuple(p[2:]) for p in ANG['rum']],aug=[(x*1.1,y*.70,46,50) for x,y,_,_ in ANG['aug']],ob=[(x,y*.7) for x,y in ANG['ob']],un=[(x,y*.7) for x,y in ANG['un']],al=[(-150,-300),(-230,-200),(-160,-120),(-60,-60)],ar=[(160,-300),(240,-200),(170,-120),(70,-60)],b1=ANG['b1'],b2=ANG['b2'],zahn=(7,24,7,24),vv=1)
KNAEUL=pose(rum=[(-170,-10),(-230,-100),(-246,-210),(-236,-330),(-180,-430),(-90,-484),(-72,-546,0),(-20,-494),(40,-494),(94,-552,0),(108,-484),(196,-430),(250,-330),(256,-210),(236,-100),(170,-10),(0,6)],aug=[(-64,-380,46,52),(74,-380,46,52)],ob=[(-90,-280),(-44,-296),(6,-300),(56,-296),(104,-280)],un=[(-90,-254),(-44,-244),(6,-242),(56,-244),(104,-254)],al=[(-210,-300),(-290,-200),(-190,-110),(-20,-110)],ar=[(220,-300),(300,-190),(190,-80),(10,-70)],hl='faust',hr='faust',al_=-4,ar_=184,b1=[(-120,-40),(-190,-10),(-200,-20)],b2=[(120,-40),(190,-10),(180,-20)],zahn=(7,24,7,24),vv=1)
# ------------------------------------------------------------------ 10 to 13 away from it
def s10(T):
    t=two(T);cx=900+T*26.;sx=cx+330+30*sin(T*.08);wx=cx-900+190*neb_w(T/70.)+60*sin(T*.21);u=lerp(lerp(.55,-.72,EA['soft'](lin(30,40,t))),.6,EA['soft'](lin(74,84,t)));g=verlauf(T,[(0,'schrei'),(14,'keuch'),(24,'angst'),(36,'schrei'),(52,'angst'),(60,'presst'),(66,'wut'),(96,'wut')],5)
    def f(c,lw):
        for i in range(8):
            X=900+i*560
            if abs(X-cx)<1500: lampe(c,lw,X,KY-46,1.05,lin(-60,260,X-wx-300),t)
        nebel(c,wolf(t//3),t,wx,KY+10,1.12,aug='hohl',px=.5);reiter(c,sx,KY+40,.98,t,g,lw,u,px=-.5 if T%40<20 else .5,kg='rund' if T<70 else 'froh',km='o' if T<70 else 'froh',mpx=.4 if u>0 else -.6,kpx=-.6,zit=1. if T<60 else 0.)
        G=G_(c,lw);[c.drawPath(pfad([(cx+900-((T*61+k*430)%2100),y),(cx+1240-((T*61+k*430)%2100),y+3),(cx+900-((T*61+k*430)%2100),y+7)]),skia.Paint(AntiAlias=True,Color=col('#C4F0E0',.7))) for k,y in enumerate((300,520,980,1180,760))]
    def vor(c):
        baenke(T*3,.6)(c)
        for k in range(3): x=2300-((T*74+k*1500)%4500);c.drawPath(pfad([(x,-20),(x+90,-20),(x+110,1100),(x-20,1100)]),skia.Paint(AntiAlias=True,Color=col('#0A1A2E')));c.drawPath(pfad([(x+90,-20),(x+97,-20),(x+117,1100),(x+110,1100)]),skia.Paint(AntiAlias=True,Color=col('#4F97A6')))
    return kn('kai',.86,cx,680,f,T,neb=.66,oben=.6,rot=-2.5,vor=vor)
def s11(T):
    t=two(T);SW=14;v=T-SW;b=14*sin(T*.9)
    def f(c,lw):
        G=G_(c,lw,li=(-.5,-.86),rand=(10,RI));G.form([(glatt([(300,1400),(420,1060+b),(760,960+b),(1100,930+b),(1240,760+b,0),(1330,920+b),(1470,930+b),(1580,740+b,0),(1660,960+b),(1900,1060+b),(2100,1400)]),SK,SKD)],lw=lw*.6);g=verlauf(T,[(0,'wut'),(8,'presst'),(SW,'schrei'),(SW+8,'wut')],3)
        if T<SW: k=EA['soft'](lin(0,8,t));mila(c,1010+40*k,1250+b,1.72,{**AUS,'al':[(-150,-430),(-150,-560)],'hal':-80,'ar':[(70,-450),(-10,-580)],'har':-120},g,lw,st=((90,-560),(-420-60*k,-640+30*k)),t=t,fl=1,u=.6,px=.7,schatten_=0)
        else:
            q_=math.exp(-v*.32)*cos(v*.75);mila(c,960-50*q_,1250+b,1.72,{**SCHLAG,'br':(80+26*q_,-300+14*q_),'ko':(120+34*q_,-376+20*q_,18+10*q_)},g,lw,st=((60,-290+16*q_),(430+20*q_,-270+40*q_)),t=t,fl=1,u=.6,px=.7,schatten_=0)
            if v<16: q=1-v/16.;c.save();c.translate(960-v*70,800);c.scale(-1,1);lichtbogen(c,0,0,560,-1.5+.3*(1-q),1.1,120*q+20,t);c.restore()
        R=random.Random(T//2);[c.drawPath(pfad([(x,y),(x-R.uniform(300,700),y+4),(x,y+R.uniform(3,8))]),skia.Paint(AntiAlias=True,Color=col('#C4F0E0',.7))) for x,y in((R.uniform(300,2200),R.uniform(0,900)) for _ in range(12))]
    return kn('kai',1.4,1800+T*40,520,lambda c,lw:None,T,neb=.8,oben=.75,hin=hinten_(T*5,1.,640),vor=lambda c:f(c,4.2),sh=(0,5*sin(T*2.1)))
def s12(T):
    t=two(T);TR,WA,EN=10,28,50;W_=wolfkopf(1.)
    def f(c,lw):
        v=T-TR
        if T<TR: nebel(c,wolfkopf(.5+.5*lin(0,6,t)),t,900,940,1.02,aug='hohl',px=.5);q=1-T/TR;c.save();c.translate(1900-T*110,540);c.scale(1,1);c.scale(-1,1);lichtbogen(c,0,0,420,-1.1,1.1,110,t);c.restore()
        elif T<WA:
            k=v+4;e=EA['raus'](lin(0,14,v))
            for sg in(1,-1):
                c.save();c.translate(-40*e*sg*.4,sg*-150*e);c.clipPath(pfad([(-600,1240-740*(sg<0) if 0 else (560 if sg>0 else 560)),(2600,430),(2600,-900 if sg>0 else 2300),(-600,-900 if sg>0 else 2300)]),skia.ClipOp.kIntersect,True);nebel(c,W_,t,900,940,1.02,aug='wach' if v>4 else 'hohl',px=-.3,rot=-5*e*sg);c.restore()
            G=G_(c,lw);v<9 and strahl(G,1000,520,v,16,240,cl='#FFE9A8')
            a_=max(0.,1-v/9.);a_>0 and c.drawPath(pfad([(-100,545),(960,488),(2050,430),(960,520-0)]),skia.Paint(AntiAlias=True,Color=col('#FFF6D8',a_)))
        else: u=lin(WA,EN,t);nebel(c,wandel(W_,mal(hand(1.),1.0,60,60),u,t),t,900,940-60*u,1.02,aug='hohl')
    return flach('#123A52','#2C7688',960,520,f,T//4 if T<TR or T>=WA else 5,28,'#4AA0A8')
def s13(T):
    t=two(T);IM=12;X=2300;v=T-IM
    def f(c,lw):
        hy=lerp(-520,KY+40,EA['rein'](lin(0,IM,T)));q=1 if T<IM else 1-.10*math.exp(-v*.25)*cos(v*.8);G=G_(c,lw)
        if T<IM: c.drawOval(skia.Rect.MakeLTRB(X-760+500*(1-T/IM),KY+10,X+300-460*(1-T/IM),KY+70),skia.Paint(AntiAlias=True,Color=col('#0A1A2E',.55*T/IM)))
        c.save();c.translate(X-240,hy);c.scale(1/q,q);nebel(c,hand(.55 if T<IM else 1.),t,0,0,1.0);c.restore()
        if T>=IM: brocken(c,X-240,KY+30,v,14,3,1.3,'#5CA5B0','#22506A');v<14 and staub(c,X-240,KY+50,v/14.+.05,2.1,4,'#A6DCD0','#5CA5B0')
        k=lin(IM-5,IM+16,T);sx=lerp(X-60,X+940,k);sy=KY+40-330*4*k*(1-k)
        if k<1: reiter(c,sx,sy,.98,t,'schrei',lw,.55,klein_=0,px=.4,schatten=0,i=0 if k>.0 else (t//2)%4)
        w=lin(IM-1,IM+26,T);kx=lerp(X+60,X-420,w);ky_=lerp(KY-560,KY-1200,1-(2*w-1)**2) if w<1 else 0;T>=IM-1 and w<1 and kl(c,kx,ky_+500*w*w,.95,'schreck','o',t,rot=-34*(T-IM),lw=lw,schatten_=0,arme=[[(-56,-60),(-90,-84),(-104,-110)],[(56,-60),(90,-84),(104,-110)]])
        T<IM-1 and kl(c,sx+130,sy-570,.72,'schreck','o',t,lw=lw,schatten_=0)
    return kn('kai',.86,X+120,600,f,T,neb=.78,oben=.7,rot=3,vor=baenke(T,.7),sh=ruck(T,IM,34,.26) if T>=IM else (0,0))
# ------------------------------------------------------------------ 14 to 17 somebody's missing
def s14(T):
    t=two(T);B1,B2,B3=8,18,25;X=2300
    def f(c,lw):
        y=0.;r=0.;q=1.
        if T<B1: v=T/B1;y=700*(1-v*v);r=-60*(B1-T);x=X-360*(1-v)
        elif T<B2: v=(T-B1)/(B2-B1);y=230*4*v*(1-v);r=36*(T-B1);x=X+120*v;q=1-.3*math.exp(-(T-B1)*.9)
        elif T<B3: v=(T-B2)/(B3-B2);y=70*4*v*(1-v);r=360/(B3-B2)*(T-B2);x=X+120+60*v;q=1-.25*math.exp(-(T-B2)*.9)
        else: x=X+180;v=T-B3;q=1-.18*math.exp(-v*.25)*cos(v*.8)
        g=bald(T,[(0,'schreck'),(B1,'kneif'),(B3+10,'rund')]);px=bald(T,[(0,0.),(B3+12,-.9),(B3+24,.9),(B3+36,0.)]);kl(c,x,KY+60-y,1.15,g,'o' if T<B3 else 'zu',t,rot=r if T<B3 else 0.,sq=q,lw=lw,px=px,schatten_=y<200,ohr=.3 if B3+36<T else 0.,py=-.9 if T>B3+38 else 0.)
        for b in(B1,B2): b<=T<b+9 and staub(c,x-20,KY+64,(T-b)/9.+.05,.6,b,'#A6DCD0','#5CA5B0')
        if B3<=T<B3+22:
            for j in range(3): a=t*.35+j*2.1;G_(c,lw).form([(ell(x+80*cos(a),KY-130+18*sin(a),9),'#F9F2B0')],lw=2,flach=1)
    return kn('kai',lerp(1.35,.92,EA['soft'](lin(B3+6,86,T))),X+160,lerp(900,690,EA['soft'](lin(B3+6,86,T))),f,T,neb=.93,oben=.88,vor=baenke(T,.6),hin=hinten_(T,1.,620))
def s15(T):
    t=two(T);ST=16;PA=26;DR=52;X=2500;u=EA['raus'](lin(0,ST+6,T));sx=lerp(X-1300,X-40,u)
    def f(c,lw):
        if T<ST: reiter(c,sx,KY+30,.98,t,'keuch',lw,.5,klein_=0,px=.4,i=(t//2)%4);staub(c,sx-330,KY+50,(T%8)/8.+.05,.9,T//8,'#A6DCD0','#5CA5B0')
        else:
            k=EA['pop'](lin(ST,ST+8,t));p=EA['soft'](lin(PA,PA+8,t));pat=26*abs(sin((T-PA-8)*.42)) if PA+8<T<DR-2 else 0.;D=zwi(HOCK_S,W0B,k) if T<ST+8 else zwi(W0B,KOPF,p);D=dict(D,al=[tuple(q) for q in D['al'][:3]]+[(D['al'][3][0],D['al'][3][1]-pat)]);ent=T>=DR+10
            gross(c,sx,KY+30,.93,zwi(D,SCHR,EA['pop'](lin(DR+10,DR+16,t))) if ent else D,'schreck' if ent else 'rund',t,lw,px=0. if T<DR else (-.9 if not ent else 0.),py=-.9 if PA<T<DR else 0.)
            uM=lerp(.5,-.62,EA['soft'](lin(PA+4,PA+13,t)));uM=lerp(uM,0.,EA['soft'](lin(DR+8,DR+13,t)));gM=verlauf(T,[(0,'keuch'),(PA+4,'zu'),(PA+10,'hmm'),(DR,'staun'),(DR+10,'schrei')],4);mila(c,sx+430,KY+40,.98,dict(ko=(16,-484+(8*sin(T*.5) if T<PA else 0),0)),gM,lw,st=((92,-20),(92,-560)),t=t,u=uM,px=.5*(1 if uM>0 else -1) if abs(uM)>.1 else 0.,py=-.5 if PA+8<T<DR+8 else 0.);ST<=T<ST+10 and staub(c,sx+60,KY+46,(T-ST)/10.+.05,1.6,3,'#A6DCD0','#5CA5B0')
            ent and T<DR+18 and strahl(G_(c,lw),sx+190,KY-430,T-DR-10,18,520,cl='#ECFFF6')
    return kn('kai',1.05,X+170,650,f,T,neb=.86,oben=.8,vor=baenke(T,.7))
W0B=pose(bau=None);SCHR=pose(rum=SPR['rum'],aug=SPR['aug'],ob=SPR['ob'],un=SPR['un'],al=[(-226,-460),(-370,-420),(-330,-560),(-190,-560)],ar=[(230,-460),(380,-420),(350,-560),(210,-560)],al_=-30,ar_=210,hl='offen',hr='offen',zahn=(8,30,7,26),vv=1)
def s16(T):
    t=two(T);WA,AU=8,52;u=lin(WA,AU,t);X=1230;g=lerp(.55,.98,EA['soft'](lin(WA,AU+14,T)))
    def f(c,lw): S=wandel(mal(hand(1.),1.0),buh(.15+.35*lin(AU,AU+12,t),lin(AU-6,AU+14,t),t),u,t);nebel(c,S,t,X,1080,g,aug='hohl',a=1.)
    def v(c): f(c,4.);dunst(c,T,900,130,2.,'#5FA9B2',.75,3,s=1.4);kl(c,700,1060,1.25,'weg','weg',t,lw=4.,rot=-3,ohr=.25*lin(AU,AU+10,T));dunst(c,T,1060,90,4,'#79BFC0',.6,8,s=1.7)
    return kn('kai',.95,2300,lerp(760,420,EA['soft'](lin(WA,AU+10,T))),lambda c,lw:None,T,neb=.95,oben=.92,hin=hinten_(T,1.,640),vor=v,hell=1-.25*lin(WA,AU,T))
def s17(T):
    t=two(T);k=EA['pop'](lin(14,24,t));return kn('kai',1.8,2500,520,lambda c,lw:None,T,neb=.95,oben=.92,hell=.72,hin=hinten_(T,1.,560),vor=lambda c:(kl(c,960,980,4.1,'rund','zu' if T>14 else 'o',t+9,rot=20*k,px=.35,py=-.9,lw=4.6),dunst(c,T,1010,140,3,'#5FA9B2',.8,3,s=1.9)))
# ------------------------------------------------------------------ 18 to 22 an argument
def s18(T):
    t=two(T);o=EA['hau'](lin(6,14,t))*(1+.05*(t//2%2));z=(t//2)%2
    def f(c,lw): c.save();c.translate(8*sin(T*2.4)*(T>8),6*cos(T*2.1)*(T>8));nebel(c,buh(max(.05,o),1.+.15*z,t),t,960,1650,1.42+.10*o,aug='hohl',pf=1.2);c.restore();[c.drawPath(pfad([pol((960,740),a,620+60*z),pol((960,740),a-.012,1500),pol((960,740),a+.012,1500)]),skia.Paint(AntiAlias=True,Color=col('#ECFFF6',.8))) for a in np.linspace(.1+.05*z,2*pi,17)] if T>8 else None
    return flach('#123A52','#2C7688',960,640,f,3+T//4,30,'#4AA0A8')
def s19(T):
    t=two(T);AU,EI,RA=20,32,44;w=lin(0,4,t)*(1-lin(AU-4,AU+4,t));k=T-RA;g=bald(T,[(0,'kneif'),(AU,'rund'),(EI,'zu'),(RA,'boes')]);m=bald(T,[(0,'wein'),(AU,'zu'),(RA,'rah'),(RA+26,'zu')]);q=1+.22*EA['soft'](lin(EI,RA-3,t)) if T<RA else 1+.12*math.exp(-k*.2)*cos(k*.8);h=60*max(0.,sin(pi*k/9.)) if 0<=k<9 else 0.
    arme=None if T<RA else [[(-56,-50),(-88,-78),(-84,-116)],[(56,-50),(88,-78),(84,-116)]]
    def v(c):
        if w>.1: R=random.Random(T//2);[c.drawPath(pfad([(x,y),(x+R.uniform(400,800),y+R.uniform(-20,20)),(x,y+R.uniform(4,9))]),skia.Paint(AntiAlias=True,Color=col('#ECFFF6',.8*w))) for x,y in((R.uniform(-300,1700),R.uniform(100,1080)) for _ in range(20))]
        kl(c,960-50*w+4*w*sin(T*2.5),990-h,3.5,g if g!='zu' or 1 else g,m,t,ohr=w,sq=q-.08*w,arme=arme,lw=4.6,rot=-7*w,px=.0,py=-.5 if AU<=T<EI else 0.,zit=.4*w);0<=k<8 and strahl(G_(c,4.),960,760,k,14,430,cl='#ECFFF6');dunst(c,T-60*w,1040,120,3,'#5FA9B2',.7,3,s=1.9)
    return kn('kai',1.8,2500,520,lambda c,lw:None,T,neb=.95,oben=.92,hell=.8,hin=hinten_(T,1.,560),vor=v)
def s20(T):
    t=two(T);k=EA['pop'](lin(18,28,t));zu=1. if T in range(8,12) or T in range(14,17) else 0.
    def v(c): nebel(c,buh(.10*(1-lin(2,8,t)),1.-.9*EA['soft'](lin(4,22,t)),t),t,960,1660,1.40,aug='wach',zu=zu,rot=7*k,px=0.,py=.6,pf=1.1);dunst(c,T,1010,140,3,'#5FA9B2',.6,3,s=1.9)
    return kn('kai',1.5,2500,420,lambda c,lw:None,T,neb=.95,oben=.92,hin=hinten_(T,1.,560),vor=v)
def s21(T):
    t=two(T);Z=[(0,mal(buh(0.,.2,t),.62)),(10,mal(spinne(t),1.0)),(42,mal(wolfkopf(.4+.6*(t//3%2)),.82)),(74,mal(hand(1.),.80)),(104,mal(buh(1.,1.,t),.74))];j=max(i for i,(a,_) in enumerate(Z) if T>=a);S=Z[j][1] if j==0 else wandel(Z[j-1][1],Z[j][1],lin(Z[j][0],Z[j][0]+11,t),t)
    def v(c):
        nebel(c,S,t,1290+10*sin(T*.9),1010,.96,fl=int(j in(1,2)),aug='hohl');x=520;L_=[24,56,88];lach=T>=24;roll=EA['soft'](lin(88,96,t));h=26*abs(sin(T*.42)) if lach and T<88 else 0.
        if roll<=0: kl(c,x,1010-h,1.75,'rund' if not lach else 'froh','zu' if not lach else 'lach',t,lw=4.2,px=.8,py=-.5,rot=(8*sin(T*.5) if lach else 0.),arme=None if not lach else [[(-56,-50),(-50,-20),(-14,-22)],[(56,-50),(50,-20),(16,-18)]])
        else: w=math.sin(T*.9);kl(c,x+20*w*roll,1010-12*roll,1.75,'froh','lach',t,lw=4.2,rot=-168*roll+10*w,arme=[[(-56,-60),(-70,-90+10*w),(-60,-120)],[(56,-60),(70,-90-10*w),(60,-120)]],fuss=((-26-4*w,-8+10*w),(28-4*w,-8-10*w)))
        dunst(c,T,1080,110,3,'#79BFC0',.6,8,s=1.7)
    return kn('kai',1.05,2300,640,lambda c,lw:None,T,neb=.9,oben=.86,hin=hinten_(T,1.,620),vor=v)
def s22(T):
    t=two(T);DE=12;u=lin(DE,DE+26,t);A=mal(buh(.05,.0,t),.74);P_=mal(puff(),1.75);y=1000
    def v(c):
        S=wandel(A,P_,u,t);x=lerp(1290,1080,EA['soft'](u));q=1. if T<DE+26 else 1-.14*math.exp(-(T-DE-26)*.16)*cos((T-DE-26)*.5);c.save();c.translate(x,y);c.scale(1/q,q*(1-.05*sin(T*.1)*(T>DE+30)));nebel(c,S,t,0,0,.96,aug='wach' if T<DE+10 else 'trau',px=-.2,py=.4);c.restore();DE<T<DE+30 and [c.drawPath(ell(1290+R_*cos(a)*(T-DE)*3,560-(T-DE)*6+R_*sin(a)*60,26*(1-(T-DE)/30.),18*(1-(T-DE)/30.)),skia.Paint(AntiAlias=True,Color=col('#86C8C2',.8))) for a,R_ in((k*.9,30+k*17) for k in range(9))]
        lach=T<DE+18;kl(c,620,1010,1.75,'froh' if lach else 'rund','lach' if lach else 'zu',t,lw=4.2,px=.8,py=-.1,rot=0 if T<DE+44 else 9*EA['pop'](lin(DE+44,DE+54,t)));dunst(c,T,1080,100,3,'#79BFC0',.5,8,s=1.7)
    return kn('kai',1.05,2300,640,lambda c,lw:None,T,neb=lerp(.9,.62,u),oben=.8,hin=hinten_(T,1.-.5*u,620),vor=v)
# ------------------------------------------------------------------ 23 to 28 and then it plays
def s23(T):
    t=two(T);BR_=30;X=2300;k=EA['raus'](lin(BR_,BR_+16,T));sx=X-1500+T*42 if T<BR_ else X-1500+BR_*42+330*k;g=verlauf(T,[(0,'schrei'),(6,'wut'),(BR_,'presst'),(BR_+14,'staun')],4)
    def f(c,lw):
        u_=lin(0,4,T);i=(t//2)%4 if T<BR_ else 0
        reiter(c,sx,KY+30,1.02,t,g,lw,.5,klein_=0,gz='boes' if T<BR_+12 else 'rund',i=i,px=.6 if T>BR_+12 else 0.,st=((-60,-200),(420,-300)) if T<BR_+12 else ((40,-60),(200,-480)),D={**REIT,'ar':[(70,-190),(150,-230)],'har':-10,'wind':1. if T<BR_+6 else .2})
        if BR_<=T<BR_+20: staub(c,sx+300,KY+50,(T-BR_)/20.+.05,1.6,5,'#A6DCD0','#5CA5B0');[c.drawPath(pfad([(sx-300,KY+36+d),(sx-900*(1-k)-300,KY+40+d),(sx-300,KY+46+d)]),skia.Paint(AntiAlias=True,Color=col('#ECFFF6',.8*(1-k)))) for d in(0,34)]
        if T<BR_: R=random.Random(T//2);[c.drawPath(pfad([(x,y),(x-R.uniform(300,700),y+4),(x,y+R.uniform(3,8))]),skia.Paint(AntiAlias=True,Color=col('#ECFFF6',.75))) for x,y in((R.uniform(X-1000,X+1000),R.uniform(100,1100)) for _ in range(12))]
    return kn('kai',1.0,X-60,640,f,T,neb=.80,oben=.7,vor=baenke(T,.7),rot=-3 if T<BR_ else -3*(1-k))
def s24(T):
    t=two(T);FR=40;p=.5+.5*sin(T*.45);px=0.
    def v(c):
        q=1-.10*p*(T>10)*(T<FR+4);c.save();c.translate(1290,990);c.scale(1/q,q);nebel(c,mal(puff(),2.7),t,0,0,1.,aug='trau' if T<FR else 'froh',px=-.3);c.restore();a=lin(4,12,t);y_=-96-26*(1-p);kl(c,620,990,2.7,'rund' if T<FR+6 else 'froh','zu' if T<FR+6 else 'froh',t,lw=4.4,px=.8,py=-.05,rot=5,arme=[[(-56,-50),(-74,-34),(-66,-16)],[(56,-50),(lerp(74,100,a),lerp(-34,-104,a)),(lerp(66,136,a),lerp(-16,y_,a))]]);dunst(c,T,1080,110,2,'#79BFC0',.5,8,s=1.9)
    return kn('kai',1.5,2300,640,lambda c,lw:None,T,neb=.66,oben=.6,hin=hinten_(T,.7,620),vor=v)
def s25(T):
    t=two(T);DR=26;ID=44;v=EA['soft'](lin(DR,DR+9,t));u=lerp(-.55,.6,v);g=verlauf(T,[(0,'staun'),(10,'weich'),(DR+2,'zu'),(DR+8,'hmm'),(ID,'grins')],5);n=.5*sin(pi*lin(DR,DR+9,t));z=1+.35*math.exp(-max(0,T-ID)*.15)*(T>=ID)
    def v_(c):
        G=G_(c,4.4);mila(c,800,1640,2.45,dict(ko=(6,-484+16*n-(10 if ID<=T<ID+4 else 0),4*v),ar=[(120,-350),(170,-420)],har=-50),g,4.4,t=t,u=u,nick=n+(.25 if T<DR else 0),px=-.6 if T<DR else .7,py=.5 if T<DR else -.2,schatten_=0);stab(G,(1190,1300),(1290,560),1.,t,1.9);schein(c,1310,470,520*z,'#FFC24A',.35*z);ID<=T<ID+9 and strahl(G,1310,460,T-ID,14,190)
        G.form([(schlauch([(1000,860),(1120,700),(1236,650)],[60,58,50]),MA,MAD)]) if 0 else None
    return kn('kai',1.6,2600,430,lambda c,lw:None,T,neb=.62,oben=.55,hin=hinten_(T,.7,640),vor=v_)
def wand(c,T,x,y,r,a=1.):
    """a wall of it, and the light on that"""
    R=random.Random(3);B_=[ell(1500+R.uniform(-520,520),620+R.uniform(-420,440),R.uniform(150,290),R.uniform(130,240)) for _ in range(26)];c.saveLayerAlpha(None,int(235*a));k=skia.Paint(AntiAlias=True,Color=col('#5CA5B0'));[c.drawPath(schieb(b,10*sin(T*.05+i),8*cos(T*.04+i*2)),k) for i,b in enumerate(B_)];c.drawRect(skia.Rect.MakeLTRB(1120,260,2000,1000),k);k=skia.Paint(AntiAlias=True,Color=col('#7FC0C0'));[c.drawPath(schieb(ell(b.getBounds().centerX(),b.getBounds().centerY(),b.getBounds().width()*.42,b.getBounds().height()*.40),10*sin(T*.05+i)-14,8*cos(T*.04+i*2)-22),k) for i,b in enumerate(B_)];c.restore()
    if r>5: c.drawPath(ell(x,y,r*1.12,r*1.0),skia.Paint(AntiAlias=True,Color=col('#D8D8A0',.55*a)));c.drawPath(ell(x,y,r,r*.9),skia.Paint(AntiAlias=True,Color=col('#FFF0C0',.9*a)))
def scheibe(c,x,y,r): c.drawPath(ell(x,y,r*1.12,r*1.0),skia.Paint(AntiAlias=True,Color=col('#D8D8A0',.55)));c.drawPath(ell(x,y,r,r*.9),skia.Paint(AntiAlias=True,Color=col('#FFF0C0')))
def spiel(c,T,t,an=1.,s=1.25,g='grins',f=0.,x=360,y=1010):
    """her on her knees, the lamp on the ground, two hands in front of it"""
    G=G_(c,4.);hx,hy=x+262*s/1.25,y-262*s/1.25;mila(c,x,y,s,{**KNIE,'al':[(80,-240),(170,-236)],'ar':[(110,-230),(190,-210)],'hl':'weg','hr':'weg','ko':(40,-340,8)},g,4.,t=t,u=.6,px=.8,py=-.3,li=(.6,-.6));laterne_(G,x+130,y+16,0,1.15,an,t)
    for sg in(-1,1): handschuh(G,hx+sg*10,hy,-60+sg*(34+26*f),'flach',1.25*s/1.25,-sg)
    return hx,hy
def s26(T):
    t=two(T);AN=14;f=.30+.62*sin(T*.42) if T>=AN else .2;auf=EA['pop'](lin(AN,AN+10,t));sx,sy=1330+40*sin(T*.05),450+20*sin(T*.21)
    def v(c):
        wand(c,T,1330,460,0);kegel_licht(c,[(500,940),(560,960),(1330+60*auf,460+356*auf),(1330-110*auf,460-346*auf)],'#FFC24A',.22*auf);auf>.02 and scheibe(c,1330,460,400*auf)
        if auf>.3: nebel_schatten(c,vogel(f),sx,sy,.74*auf)
        spiel(c,T,t,f=f,g=verlauf(T,[(0,'weich'),(AN+4,'grins')]));h=24*abs(sin(T*.3))*(T>AN+20);kl(c,980,1030-h,1.35,'rund' if T<AN+20 else 'froh','o' if T<AN+20 else 'froh',t,lw=4.,px=.5,py=-.9);q=1+.10*math.exp(-max(0,T-AN-4)*.15)*cos(max(0,T-AN-4)*.6)*(T>AN+4);c.save();c.translate(1290,1030);c.scale(1/q,q);nebel(c,mal(puff(),1.35),t,0,0,1.,aug='trau' if T<AN+2 else 'rund',px=.1,py=-.9);c.restore();dunst(c,T,1090,80,2,'#79BFC0',.5,8,s=1.9)
    return kn('kai',1.05,2300,640,lambda c,lw:None,T,neb=.66,oben=.6,hell=.85,vor=v)
def nebel_schatten(c,S,x,y,s,fl=0): c.save();c.translate(x,y);c.scale(-s if fl else s,s);c.drawPath(glatt([tuple(q) for q in S['P'][::3]]),skia.Paint(AntiAlias=True,Color=col('#23506A',.92)));c.restore()
def s27(T):
    t=two(T);WA,FL=4,24;u=lin(WA,FL,t);f=.25+.7*sin(T*.5);w=lin(FL-4,86,T);a=-pi*.5+2*pi*1.15*w;bx=lerp(1290,1180+560*cos(a+pi*.5),min(1.,w*5));by=lerp(960,560+300*sin(a)*-1*-1,min(1.,w*5))
    if w>0: a=pi*.5-2*pi*1.12*w;bx=lerp(1290,1060+640*cos(a),min(1.,w*4));by=lerp(960,540+330*sin(a),min(1.,w*4))
    da=(-sin(a)*640*-1,-cos(a)*330*1) if w>0 else (1,0);dx,dy=640*sin(a),-330*cos(a);flp=int(dx<0);rot=grad_(atan2(dy,abs(dx)))*(1 if not flp else -1)*.7 if w>0 else 0.
    def v(c):
        wand(c,T,1330,460,400*(1-lin(0,20,T)),1-lin(6,30,T));tief=w>.36 and w<.72;S=wandel(mal(puff(),1.35),mal(vogel(f),1.0),u,t);B_=lambda s:nebel(c,S,t,bx,by,s,fl=flp,rot=rot,aug='rund' if u<1 else 'froh',px=.3)
        s_=lerp(1.,.80+.34*sin(a),min(1.,w*4)) if w>0 else 1.
        if s_<.85: B_(s_)
        G=G_(c,4.);mila(c,360,1010,1.25,{**KNIE,'al':[(20,-330),(90,-400)],'hl':'offen','hal':-50,'ar':[(130,-300),(200,-360)],'hr':'offen','har':-40,'ko':(30,-346,-6)},'froh' if T>FL else 'staun',4.,t=t,u=lerp(.6,.1,lin(30,60,T)),px=.4,py=-.9,li=(.6,-.6));laterne_(G,490,1026,0,1.15,1.,t);h=70*abs(sin(T*.26));kl(c,900,1030-h,1.35,'froh','lach' if T>FL else 'o',t,lw=4.,rot=8*sin(T*.3),arme=[[(-56,-60),(-88,-90),(-92,-128+14*sin(T*.7))],[(56,-60),(88,-90),(92,-128-14*sin(T*.7))]])
        if s_>=.85: B_(s_)
        dunst(c,T,1090,80,2,'#79BFC0',.5,8,s=1.9)
    return kn('kai',1.05,2300,640,lambda c,lw:None,T,neb=.6,oben=.5,hell=.9,vor=v)
def s28(T):
    t=two(T);HA=22;X=2300
    def f(c,lw):
        G=G_(c,lw);z=.5+.5*sin(T*.5);D=dict(SITZ,al=[(-236,-370),(-330,-230),(-170,-120),(40,-150)],ar=[(240,-370),(350,-260),(310,-150),(170,-150)],al_=-66+14*z,ar_=-84-14*z,hl='offen',hr='offen');gross(c,X-520,KY-20,.95,D,'froh' if T>HA else 'rund',t,lw,px=.8,py=-.4);laterne_(G,X-560,KY+66,0,1.25,1.,t);schein(c,X-560,KY,460,'#FFB23A',.30)
        k=lin(0,HA-6,T)
        for j in range(4):
            a0=HA+j*17
            if a0<=T<a0+17: v=(T-a0)/17.;h=4*v*(1-v);nebel(c,mal(hase(min(1.,h*1.3),.9*(1-h)),.86),t,lerp(X-60,X+1250,(j+v)/4.),KY+30-230*h,1.,aug='froh',rot=lerp(-26,30,v)*(h>.05));v<.35 and staub(c,lerp(X-60,X+1250,j/4.),KY+40,v/.35*.9+.05,.7,j,'#A6DCD0','#5CA5B0')
        if T<HA: nebel(c,wandel(mal(vogel(0),1.0),mal(hase(0.,0.),.86),lin(2,HA-2,t),t),t,X-20,KY+30-200*(1-EA['soft'](lin(0,HA-4,t))),1.,aug='froh')
        mila(c,X-60,KY+70,.98,dict(ko=(16,-484,-6)),'froh',lw,st=None,t=t,u=lerp(-.55,.6,EA['soft'](lin(26,38,t))),px=.5) if 0 else None;h=60*abs(sin(T*.3));kl(c,X-90,KY+90-h,1.05,'froh','lach',t,lw=lw,rot=8*sin(T*.4),arme=[[(-56,-60),(-88,-90),(-92,-128)],[(56,-60),(88,-90),(92,-128)]])
    return kn('kai',1.0,X+60,650,f,T,neb=.55,oben=.45,vor=baenke(T,.5),hin=hinten_(T,.6,680))
# ------------------------------------------------------------------ 29, 30 the best seats there are
def first_(c,y,lw=0,cl='#070A1C',kante='#4F97A6'):
    P=[(-60,y+30),(420,y-6),(430,y-150),(560,y-156),(566,y-14),(1980,y+90),(1980,1400),(-60,1400)];c.drawPath(pfad(P),skia.Paint(AntiAlias=True,Color=col(cl)));k=skia.Paint(AntiAlias=True,Color=col(kante),Style=skia.Paint.kStroke_Style,StrokeWidth=5,StrokeJoin=skia.Paint.kMiter_Join);c.drawPath(pfad(P[:6],False),k)
def s29(T):
    t=two(T);f=sin(T*.10);x=lerp(-500,2100,T/132.);y=lerp(860,560,T/132.)+30*sin(T*.06)
    def f_(c,lw):
        L=sorted(LI,key=lambda p:p[1])
        for i,(xx,yy) in enumerate(L):
            k=(yy-560)/670.;an=lin(0,6,T-(xx-x+300)*-.03 if 0 else (x+500-xx)*.02+2)
            if an>.02: r=6+16*k;schein(c,xx,yy,r*5,'#FF9A2E',.5*an);c.drawCircle(xx,yy,r*.7,skia.Paint(AntiAlias=True,Color=col('#FFF0C0',an)))
        schein(c,x+300,y-60,1100,'#86E0D0',.22);nebel(c,wal(f),t,x,y,.92,aug='froh' if 60<T<90 else 'rund',px=.2,pf=1.2,seed=3)
        for j in range(3): xx=x-900-j*260;nebel(c,mal(puff(),1.2-.25*j),t,xx,y+60+40*sin(T*.1+j),1.,aug='weg',seed=j+5,a=.8) if 0 else None
    def v(c):
        dunst(c,T,860,110,1.2,'#4A93A2',.40,5,s=1.6);first_(c,900);G=G_(c,3.,li=(.4,-.9));z=5*sin(T*.12)
        gross(c,1220,952,.50,ANGH,'weg',t,3.,li=(.4,-.9),rand=(9,'#86E0D0'));kl(c,1220+z*.3,642,.44,'weg','weg',t,lw=3.,rot=z,schatten_=0,arme=[[(-56,-60),(-88,-90),(-92,-128+14*sin(T*.4))],[(56,-60),(88,-90),(92,-128-14*sin(T*.4))]] if 50<T<100 else None);mila(c,1010,960,.62,dict(hu=(0,-100),br=(4,-240),ko=(8,-330,z*.5),bl=[(-60,-40),(-70,-10)],br_=[(60,-40),(70,-10)],al=[(-80,-180),(-70,-90)],ar=[(80,-180),(70,-90)],saum=(-96,92,-10)),lw=3.,t=t,hinten=1,li=(.4,-.9),schatten_=0);laterne_(G,830,928,0,.62,1.,t)
    return kr('dach',.92,lerp(1250,1330,T/132.),690,f_,vor=v)
ANGH=pose(rum=SITZ['rum'],aug=[],ob=[(-90,-300)]*5,un=[(-90,-300)]*5,al=SITZ['al'],ar=SITZ['ar'],b1=[(0,-60),(0,-50),(0,-40)],b2=[(0,-60),(0,-50),(0,-40)])
def s30(T):
    t=two(T);RI_,BU,SP,LA_=30,50,56,66;v=lin(SP,LA_,t);X=2300;Y=880;an=EA['soft'](lin(RI_,BU,t));o=EA['hau'](lin(BU,BU+6,t));en=lin(112,124,T)
    def h(c):
        if T>=RI_: nebel(c,wolfkopf(o if T<100 else .25),t,1010,lerp(1500,800,an)+(-50*o*math.exp(-(T-BU)*.1) if T>=BU else 0),1.02,fl=1,aug='hohl' if T<100 else 'froh',px=.2)
    def vv(c):
        lw=4.;sx=lerp(1270,760,v)
        mx,my=700,Y+20;SIF=dict(hu=(0,-80),br=(0,-214),ko=(4,-304,0),bl=[(-34,-60),(-40,60)],br_=[(34,-60),(40,60)],al=[(-70,-140),(-60,-60)],ar=[(70,-140),(60,-60)],hal=90,har=90,saum=(-80,80,-20));gM=verlauf(T,[(0,'froh'),(20,'weich'),(BU,'staun'),(SP+3,'schrei')],3)
        first_(c,Y+20);laterne_(G_(c,lw),420,Y+12,0,.95,1.,t)
        if T<LA_:
            mila(c,mx,my,1.0,SIF,gM,lw,t=t,u=lerp(.25,.6,lin(SP,SP+4,t)),px=.3,py=-.7 if T<BU else 0.,schatten_=0);D=zwi(SITZ,SPR,EA['pop'](lin(BU+2,SP+3,t)));gross(c,sx,Y+10-260*4*v*(1-v),.80,D,'froh' if T<BU+1 else 'schreck',t,lw,schatten_=0,px=-.3,py=-.6);kl(c,sx if T<SP else 1270,(Y+10-505) if T<SP else lerp(Y-495,Y+30,min(1.,((T-SP)/8.)**2)),.66,'rund' if T<BU else 'froh','froh',t,lw=lw,px=0.,py=-.6,schatten_=0,rot=4*sin(T*.2))
        else:
            k=T-LA_;q=1+.2*math.exp(-k*.22)*cos(k*.75);G=G_(c,lw)
            for d in(170,236): G.form([(schlauch([(mx+110,Y-20),(mx+d,Y-10)],[28,25]),MAF,'#141836')]);stiefel(G,mx+d+10,Y+6,-46+(d>200)*10+10*sin(k*.7)*math.exp(-k*.05),1.)
            G.form([(schlauch([(mx-130,Y-20),(mx-200,Y-70),(mx-230,Y-150)],[27,25,21]),MA,MAD)]);handschuh(G,mx-230,Y-150,-80,'offen',1.1);c.save();c.translate(mx,Y+10);c.scale(1/math.sqrt(q),q);gross(c,0,0,.80,zwi(KNAEUL,AUGK,EA['soft'](lin(6,14,k))),'schreck' if k<8 else 'zu',t,lw,zit=.8,schatten_=0,px=.7);c.restore();h_=22*abs(sin(T*.42));kl(c,1270,Y+34-h_,1.0,'froh','lach',t,lw=lw,rot=8*sin(T*.5),schatten_=0,arme=[[(-56,-50),(-50,-20),(-14,-22)],[(56,-50),(50,-20),(16,-18)]])
    im=kn('dach',1.25,1640,420,lambda c,lw:None,T,neb=.18,oben=.2,hin=h,vor=vv,sh=ruck(T,LA_,12,.3) if T>=LA_ else (0,0));return im if en<=0 else cv2.convertScaleAbs(im,alpha=1-en)
AUGK=pose(**{**{k:KNAEUL[k] for k in('rum','ob','un','b1','b2')},'aug':[(-64,-380,46,46),(74,-380,46,46)],'al':[(-210,-300),(-320,-290),(-280,-400),(-116,-388)],'ar':[(220,-300),(330,-290),(290,-400),(130,-388)],'al_':8,'ar_':172,'rl':(56,58,52,44),'rr':(54,56,50,42),'zahn':(7,20,7,20),'vv':1})
SZ=[(s1,92),(s2,104),(s3,46),(s4,58),(s5,64),(s6,84),(s7,50),(s8,72),(s9,64),(s10,108),(s11,34),(s12,54),(s13,42),(s14,78),(s15,76),(s16,72),(s17,38),(s18,38),(s19,76),(s20,40),(s21,124),(s22,74),(s23,56),(s24,62),(s25,58),(s26,80),(s27,88),(s28,90),(s29,132),(s30,128)]
def setz(): H.SZ=SZ;H.AB=np.concatenate([[0],np.cumsum([n for _,n in SZ])]).astype(int);H.N=int(H.AB[-1])
import haare as H
setz()
if __name__=='__main__': H.main('nebel1',os.path.abspath(__file__))
