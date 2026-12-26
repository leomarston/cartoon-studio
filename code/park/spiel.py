"""spiel.py: "Your turn". python3 spiel.py 480 s1:0 ... -> /tmp/fa.jpg; 'all' -> /home/claude/test/spiel.mp4
It's raining, so they play something. One of them can't lose, and then the game wants a turn"""
import haare as H
from haare import *
from wer7 import *
from nacht import fenster
def kr(n,z,cx,cy,f,rot=0.,sh=(0,0),lz=.9,W=1920,HH=1080):
    """like kam, and the ground can lean"""
    b=B(n);cx+=sh[0];cy+=sh[1];a=rad(rot);ca,sa=cos(a)*z,sin(a)*z;M=np.float32([[ca,-sa,960-ca*cx+sa*cy],[sa,ca,540-sa*cx-ca*cy]]);bg=cv2.warpAffine(b,M,(1920,1080),flags=cv2.INTER_CUBIC if z>=1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    def g(c): c.translate(960,540);c.rotate(rot);c.scale(z,z);c.translate(-cx,-cy);f(c,4.6/z**lz)
    return bild(g,bg)
def bald(T,L):
    """what's on when. L: [(from,what)]"""
    r=L[0][1]
    for a,b in L:
        if T>=a: r=b
    return r
def strahl(G,x,y,v,n=9,r=60,a0=0.,a1=2*pi,cl=None): [G.strich([pol((x,y),a,r+12*v),pol((x,y),a,r*1.4+26*v)],G.lw*1.2,cl) for a in np.linspace(a0,a1,n+1)[:-1]]
# ------------------------------------------------------------------ the room. he's on the right, the other one sits on what they've played already
TXM,TY=1180.,1030.;BE=[(980,970),(1380,970),(1450,1020),(910,1020)];LXS,LYS,SL_=1660.,1190.,.80;KXS,KYS,SK=690.,1000.,.88
STEHT={**geh_l(0),'bn':[(18,-110),(10,-32)],'bv':[(56,-110),(60,-32)],'fn':0,'fv':0,'an':[(-70,-300),(-80,-230),(-70,-170)],'av':[(66,-290),(70,-220),(50,-160)]}
LSI=dict(sp=[(34,-130),(48,-220),(40,-310),(12,-400),(-4,-480),(-10,-550)],R=[92,108,90,60,46,45],ko=(-34,-584,0),bn=[(-150,-116),(-60,-34)],bv=[(-140,-96),(-16,-34)],an=[(-60,-330),(-110,-250),(-60,-190)],hn='haengt',av=[(110,-300),(120,-220),(40,-170)],hv='haengt')
KREUZ=dict(an=[(-70,-310),(-96,-262),(20,-268)],hn='haengt',av=[(112,-300),(70,-236),(-70,-286)],hv='haengt')
lw_=lambda X,Y:((X-LXS)/SL_,(Y-LYS)/SL_);kw_=lambda X,Y:((X-KXS)/SK,(Y-KYS)/SK+108)
def LT(c,lw,g,D={},dx=0,dy=0,**k): return lama_frei(c,LXS+dx,LYS+dy,SL_,{**LSI,**D},g,lw,boden=0,**k)
def stapel(c,lw,j=0): [karton(c,KXS+dx,y,.80,FF[i],'#C9A27A',lw) for y,dx,i in((1186,-6,2),(1090+j,8,3))]
KSI=dict(be=[[(-62,-20),(-130,-20),(-140,40),(-128,92)],[(66,-20),(130,-20),(140,40),(128,92)]])
def KT(c,lw,g,dx=0,dy=0,st=1,**k): st and stapel(c,lw);kroete_g(c,KXS+dx,KYS+dy,SK,g,lw=lw,dy=88,**{**KSI,**k})
def moebel(c,lw,rot_=22,blau=3,pegs=1,E=None,glut=0.): tisch(c,TXM,TY,lw,b=420,t=64,h=156);return brett(c,E or BE,lw,rot_,blau,pegs,.36,glut) if E!=0 else None
def T_(n):
    X,Y=feld_pos(n);tl,tr,br,bl=[np.array(p,float) for p in BE];u,v=(X-108)/2064,(Y-54)/1076;return tuple((tl*(1-u)+tr*u)*(1-v)+(bl*(1-u)+br*u)*v)
def regen(c,T,n=70,x0=0,y0=0,x1=1920,y1=1080,l=60,lw=3.,a=.5):
    R=random.Random(T//2)
    for _ in range(n): x,y=R.uniform(x0,x1),R.uniform(y0,y1);k=R.uniform(.6,1.3)*l;c.drawLine(x,y,x-k*.28,y+k,skia.Paint(AntiAlias=True,Color=col('#E8EDF6',a),Style=skia.Paint.kStroke_Style,StrokeWidth=lw,StrokeCap=skia.Paint.kRound_Cap))
def scheiben(c,T,lw): c.save();q=skia.Path();q.addRect(skia.Rect.MakeLTRB(776,216,882,534));q.addRect(skia.Rect.MakeLTRB(900,216,1020,534));c.clipPath(q,skia.ClipOp.kIntersect,True);regen(c,T,12,770,190,1040,520,46,2.6,.6);c.restore()
def zim(z,cx,cy,f,T=0,rot=0.,sh=(0,0)): return kr('stube',z,cx,cy,lambda c,lw:(scheiben(c,T,lw),f(c,lw)),rot,sh)
# ------------------------------------------------------------------ 1 outside
def s1(T):
    def f(c,lw): fenster(c,lw,1)
    im=kam('nachtwiese',.86,1190,640,f);return bild(lambda c:regen(c,T,110,-20,-60,1960,1080,90,3.2,.42),im)
# ------------------------------------------------------------------ 2 it's his throw
def s2(T):
    t=two(T);WU,ST,LI=48,60,74;z=(t//2)%2;s_=T<WU
    g=bald(T,[(0,'froh'),(LI+12,'ruhig'),(LI+26,'skep')]);gl=bald(T,[(0,'stolz'),(ST+2,'ruhig'),(LI+18,'lach')])
    P=kw_(1090,800);A=dict(ar=[(120,-112),(190,-150),(180,-220),(70+10*z,-196-26*z)],al=[(-120,-112),(-190,-150),(-150,-220),(-30+10*z,-190-26*z)],hl='faust',hr='faust',vorn=3) if s_ else (dict(ar=[(120,-112),(200,-190),(170,-330),(60,-380)],al=[(-120,-112),(-182,-112),(-198,-60),(-160,-6)],hr='faust',vorn=0) if T<ST-4 else (dict(ar=[(120,-112),(230,-160),(330,-190),(420,-170)],al=[(-120,-112),(-210,-150),(-260,-210),(-250,-280)],hr='offen',hl='offen') if T<ST+16 else dict()))
    def f(c,lw):
        G=Tu(c,lw);moebel(c,lw);LT(c,lw,gl,{**(KREUZ if gl!='lach' else dict(an=[(-60,-330),(-160,-300),(-250,-320)],hn='zeig',av=[(60,-290),(0,-230),(-40,-250)],hv='flach')),'ko':(-34,-584+(4 if (t//10)%2 and gl=='stolz' else 0)-(10*z if gl=='lach' else 0),(14 if gl=='lach' else 0)),'ohr':(4*((t//6)%2),0)},t=t,py=.9 if ST<=T<LI+18 else None)
        KT(c,lw,g,**A,t=t,px=.7 if T>=LI+12 else None,py=.8 if LI+12<=T<LI+26 else None,ro=(-4+8*z if s_ else (-8 if T<ST-4 else (9 if T<ST+16 else 0))),sx=1.03 if z and s_ else 1.,sy=.97 if z and s_ else 1.)
        if ST<=T: u=min(1.,(T-ST)/14.);x,y=lerp(1060,1330,u),lerp(850,990,u)-170*sin(pi*u)*(1-u*.4);wuerfel_a(c,x,y,40,u*460 if u<1 else 0,1 if u>=1 else 1+(t//2)%6,4,2,lw)
        if ST-3<=T<ST+3: streif(G,[(790,700),(960,720),(1080,820)],[30,40,24],KRO,None,3)
        if LI<=T<LI+5: strahl(G,1330,1000,T-LI,6,34,-2.8,-.3)
        if gl=='lach': [G.strich([(1420+i*26,560-i*34+8*z),(1400+i*30,530-i*36+8*z)],lw) for i in range(3)]
    return zim(1.28,1190,770,f,T)
# ------------------------------------------------------------------ 3 and 5: what that means
def hand_k(c,lw,X,Y,an=0): G=Tu(c,lw);arm(G,[(X-560,Y+620),(X-420,Y+330),(X-170,Y+130),(X-46,Y-16)],38,KRO,'faust' if an else 'offen',ha=-.5,offen=0,hs=2.3,sg=-1)
def hand_l(c,lw,X,Y,an=0): G=Tu(c,lw);arm(G,[(X+1300,Y+760),(X+860,Y+420),(X+330,Y+90),(X+52,Y-20)],42,LA,'faust' if an else 'offen',ha=pi+.2,offen=0,hs=2.4)
def s3(T):
    t=two(T);a,b=feld_pos(3),feld_pos(4);u=EA['soft'](lin(26,36,t));X,Y=lerp(a[0],b[0],u),lerp(a[1],b[1],u)-90*sin(pi*u);w=EA['raus'](lin(8,20,t))-EA['rein'](lin(40,52,t))
    def f(c,lw): plan_bild(c,lw,22,3,0.,bp=(X,Y));wuerfel_a(c,1240,760,120,-8,1,4,2,lw);hand_k(c,lw,X-420*(1-w),Y+60+520*(1-w),int(22<=T<42))
    return kr('plan',1.12,980,800,f)
def s4(T):
    t=two(T);z=(t//2)%2
    if T<34: return zim(2.1,1560,640,lambda c,lw:LT(c,lw,'lach',dict(an=[(-60,-330),(-170,-330),(-270,-350)],hn='zeig',av=[(60,-290),(0,-230),(-40,-250)],hv='flach',ko=(-34,-584-12*z,12-8*z),ohr=(10*z,8*z)),t=t),T)
    g=bald(T,[(34,'skep'),(56,'wut')]);return zim(2.5,760,810,lambda c,lw:KT(c,lw,g,t=t,al=KB_['al'] if 0 else None,sx=1+.03*z*(g=='wut'),sy=1-.02*z*(g=='wut')),T)
def rutsch(u): W_=Weg([(p[0],p[1]) for p in SPF]);return W_.at(u*W_.L)
def s5(T):
    t=two(T);HI,DA,RU=22,48,62;w=EA['raus'](lin(14,HI,t))-EA['rein'](lin(DA+2,DA+12,t));u=(t-HI-4)/11.;n=22+max(0,min(2,int(u)+ (1 if u>0 else 0)));P=[feld_pos(22),feld_pos(23),feld_pos(24)]
    if u<=0: X,Y=P[0]
    elif u<2: i=int(u);v=EA['soft'](min(1,(u-i)*1.3));X,Y=lerp(P[i][0],P[i+1][0],v),P[0][1]-120*sin(pi*v)
    else: X,Y=P[2]
    g='gemalt';sch=0.
    if T>=DA+4: sch=min(1.,(T-DA-4)/6.)
    hx,hy=X,Y
    if T>=RU: v=EA['rein'](lin(RU,RU+18,t));X,Y=rutsch(v);Y-=20
    def f(c,lw):
        G=Tu(c,lw);plan_bild(c,lw,22,4,sch,rp=(X,Y));k=lin(0,12,t);wuerfel_a(c,lerp(2300,1780,k),lerp(500,640,k)-120*sin(pi*k),120,(1-k)*500+7,2 if k>=1 else 1+(t//2)%6,6,4,lw);w>0.02 and hand_l(c,lw,hx+560*(1-w),hy+60-200*(1-w),int(HI<=T<DA))
        if RU+2<=T<RU+18: Q=[rutsch(max(0,EA['rein'](lin(RU,RU+18,t-k_)))) for k_ in(0,3,6)];hypot(Q[0][0]-Q[2][0],Q[0][1]-Q[2][1])>140 and [G.strich([(Q[0][0]+d,Q[0][1]-60),(Q[1][0]+d,Q[1][1]-60),(Q[2][0]+d,Q[2][1]-60)],lw*1.1,'#FFFFFF') for d in(-26,0,26)]
        if RU+18<=T<RU+24: strahl(G,X,Y,T-RU-18,8,70)
    cx=lerp(1360,900,EA['soft'](lin(RU-2,RU+18,T)));cy=lerp(480,760,EA['soft'](lin(RU-2,RU+18,T)));return kr('plan',1.12,cx,cy,f)
# ------------------------------------------------------------------ 6 one face after the other
def s6(T):
    t=two(T);z=(t//2)%2;FA,SCH=66,96;g=bald(T,[(0,'stolz'),(10,'ruhig'),(26,'angst'),(50,'wehe'),(74,'wut')])
    D=bald(T,[(0,KREUZ),(26,dict(an=[(-90,-380),(-160,-430),(-190,-520)],hn='offen',av=[(110,-380),(170,-440),(190,-540)],hv='offen',sp=[(34,-130),(48,-230),(40,-330),(16,-430),(2,-520),(-4,-600)],ko=(-28,-640,6))),(50,dict(an=[(-60,-330),(-110,-390),(-70,-470)],hn='flach',av=[(90,-320),(40,-400),(20,-470)],hv='flach',sp=[(34,-120),(52,-200),(46,-280),(20,-360),(-14,-430),(-40,-490)],ko=(-76,-516,-10))),(74,dict(an=[(-90,-360),(-190,-420),(-210,-560)],hn='faust',av=[(110,-360),(200,-420),(190,-570)],hv='faust',sp=[(34,-130),(52,-226),(44,-320),(8,-410),(-30,-490),(-56,-560)],ko=(-88,-590,-14))),(SCH,dict(an=[(-90,-330),(-190,-280),(-250,-214)],hn='faust',av=[(60,-300),(-60,-240),(-190,-200)],hv='faust',sp=[(34,-130),(56,-216),(40,-300),(-14,-370),(-70,-420),(-110,-460)],ko=(-144,-480,-22)))])
    j=(12*math.exp(-(T-SCH)*.3)*abs(cos((T-SCH)*1.1)) if T>=SCH else 0);E=[(x,y-j*2.2) for x,y in BE]
    def f(c,lw):
        G=Tu(c,lw);moebel(c,lw,1,4,1,E);stapel(c,lw)
        if T<FA: KT(c,lw,'lach' if T>=14 else 'ruhig',st=0,t=t,ro=(-6-lin(40,FA,T)*22+5*z) if T>=14 else 0,sx=1+.05*z*(T>=14),sy=1-.05*z*(T>=14),dx=-lin(40,FA,T)*60,al=[(-120,-112),(-200,-150),(-190,-70),(-60,-60-50*z)],hl='flach',ar=[(120,-112),(200,-170),(280,-190-30*z),(340,-190-30*z)],hr='zeig',vorn=1)
        elif T<FA+8: v=(T-FA)/8.;c.save();c.translate(KXS-70-110*v,KYS-60+240*v);c.rotate(-40-110*v);kroete_g(c,0,150,SK,'lach',lw=lw,steh=0,t=t,**KSI);c.restore()
        else: beine_hoch(c,lw,t);stapel(c,lw)
        LT(c,lw,g,{**D,'ohr':(0,0)},t=t,py=.9 if g=='ruhig' else None,dx=(4*z-2 if g=='wut' else 0))
        if 26<=T<34: strahl(G,LXS-20,560,T-26,9,190,-2.9,-.2)
        if SCH<=T<SCH+6: strahl(G,1470,1010,T-SCH,7,50,-3.,-.1)
    return zim(1.42,1180,790,f,T,sh=ruck(T,SCH,14,.35) if T>=SCH else (0,0))
def beine_hoch(c,lw,t,x=560,y=1070):
    """he's still laughing, down there"""
    G=Tu(c,lw);c.save();c.translate(x,y);c.scale(SK,SK);z=12*sin(t*.7);[kroete_fuss(G,[(u,60),(u-30,-40),(u-20+k*z,-120),(u-10+k*z*1.6,-190)],180+k*z) for u,k in((-60,1),(70,-1))];c.restore()
# ------------------------------------------------------------------ 7 nobody's looking
def s7(T):
    t=two(T);z=(t//2)%2;HIN,NIMM,AB,WEG_,AUF=36,58,80,96,108
    a,b=T_(1),T_(25);u=EA['soft'](lin(NIMM+2,AB,t));gx,gy=lerp(a[0],b[0],u),lerp(a[1],b[1],u)-60*sin(pi*u);v=EA['soft'](lin(HIN,NIMM,t))-EA['raus'](lin(AB+2,WEG_,t));R0=(1610,1010);X,Y=lerp(R0[0],gx+26,v),lerp(R0[1],gy-52,v)
    g=bald(T,[(0,'wut'),(10,'skep'),(28,'schuld')]);px=bald(T,[(0,None),(10,-1.),(20,.9),(28,-.9 if T<WEG_ else .9)]);py=bald(T,[(0,None),(10,.1),(28,.6 if HIN<=T<WEG_ else -.7)])
    D=dict(av=[lw_(lerp(1700,1500,v),lerp(960,900,v)-40*v),lw_(lerp(1660,(X+1500)/2,v),lerp(1020,(Y+860)/2-30,v)),lw_(X,Y)],hv='faust' if NIMM<=T<AB+2 else 'haengt',an=[(-60,-330),(-20,-260),(60,-220)],hn='haengt',sp=[(34,-130),(48,-220),(36,-310),(4-30*v,-398),(-14-60*v,-474),(-24-84*v,-540)],ko=(-50-92*v,-570+14*v,-4*v)) if T<WEG_ else dict(an=[(60,-330),(100,-260),(90,-200)],av=[(130,-300),(150,-220),(100,-180)],ko=(-34,-592,6))
    gk=bald(T,[(AUF,'ruhig'),(AUF+40,'skep')]);h=lerp(330,0,EA['pop'](lin(AUF,AUF+14,t))) if T>=AUF else 400;kp=bald(T,[(AUF,(0.,0.)),(AUF+20,(.7,.9)),(AUF+36,(1.,-.1))])
    def f(c,lw):
        moebel(c,lw,22,4,0);bx,by=T_(4);rx,ry=(gx,gy) if T>=NIMM else a
        for (x_,y_,cl) in sorted(((bx,by,KB_B),(rx,ry,KR_)),key=lambda q:q[1]): kegel(c,x_,y_+4,.36,cl,lw=lw*.7)
        if T<AUF: beine_hoch(c,lw,t if T<20 else (t//3));stapel(c,lw)
        elif h>20: c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,2500,1180));KT(c,lw,gk,st=0,dy=h,px=kp[0],py=kp[1],t=t,al=[(-120,-112),(-176,-90),(-170,-20),(-130,20)],ar=[(120,-112),(176,-90),(170,-20),(130,20)],vorn=0);c.restore();stapel(c,lw)
        else: KT(c,lw,gk,dy=h,px=kp[0],py=kp[1],t=t)
        LT(c,lw,g,D,px=px,py=py,t=t)
        if T>=WEG_+8 and (t//18)%2: note(Tu(c,lw),1470,560-(t%18)*2,lw)
    return zim(1.28,1180,790,f,T)
def note(G,x,y,lw): G.form([(ell(x,y,11,8,-.3),SW)],lw=lw*.3);G.strich([(x+10,y-2),(x+12,y-44),(x+28,y-34)],lw)
def s8(T):
    t=two(T);z=(t//2)%2;g=bald(T,[(0,'ruhig'),(34,'skep'),(52,'wut')]);px,py=bald(T,[(0,(.6,.95)),(12,(.1,.95)),(24,(1.,-.1)),(34,(1.,-.1)),(52,(None,None))]);k=lin(52,72,T)
    return zim(2.5,740,790,lambda c,lw:KT(c,lw,g,t=t,px=px,py=py,sx=1+.10*k+.03*z*k,sy=1-.03*k+.03*z*k,vorn=0),T,sh=(5*k*sin(T*2.6),3*k*cos(T*2.1)))
# ------------------------------------------------------------------ 9 nose to nose
def zerr(c,lw,o,g,gk,t,glut=0.,j=0.,hoch=0.):
    """both of them have got hold of it. o: who's winning"""
    G=Tu(c,lw);X,Y=1180+o,700+j;s=.92;stapel(c,lw);tisch(c,TXM,TY+40,lw,b=420,t=64,h=156)
    lama_frei(c,X+182*s+150*s,Y+560*s,s,dict(sp=[(230,-150),(210,-250),(150,-340),(80,-420),(10,-476),(-66,-500)],R=[92,108,90,62,48,46],ko=(-150+18,-560,-8 if g=='wut' else 6),an=[(20,-330),(-60,-300),(-110,-262)],hn=None,av=None,bn=[(120,-80),(150,-34)],bv=[(160,-70),(200,-34)],ohr=(0,0)),g,lw,boden=0,t=t,px=-1. if g=='wut' else -.3,py=.3 if g=='wut' else .9)
    kroete_seite(c,X-164*s-6,Y+(314-38)*s,s,dict(a=8,sx=1.02+.03*(t//2%2),sy=.98,J=0. if gk=='wut' else .8,an=[(-130,-30),(-70,80),(40,110)],hn='faust',av=None,bn=[(110,20),(120,76)],bv=[(150,0),(150,76)],fn=0,fv=0),gk,lw,fl=1,t=t,boden=0,px=-1.,py=.0 if gk=='wut' else .9)
    y=Y+270-hoch;w=8*sin(t*1.1);E=[(X-210,y-10+w),(X+210,y-14-w),(X+260,y+56-w),(X-260,y+60+w)]
    if glut>0: [c.drawPath(pfad([(X+u*.5,y+20),(X+u*3.2-60,y-900),(X+u*3.2+60,y-900)]),skia.Paint(AntiAlias=True,Color=col('#FFE98A',.34*glut))) for u in(-190,-90,10,110,200)]
    brett(c,E,lw,25,4,1,.36,glut);arm(G,[(X+430,Y+230),(X+390,Y+330),(X+320,y+80),(X+252,y+28)],19*s*1.0,LA,'faust',offen=24,hs=1.05);arm(G,[(X-250,Y+215),(X-330,Y+290),(X-330,y+70),(X-252,y+34)],16*s,KRO,'faust',offen=22,hs=1.,sg=-1)
def s9(T):
    t=two(T);o=bald(T,[(0,0.),(20,60.),(26,86.),(40,-50.),(46,-90.),(60,40.),(64,70.),(72,0.)])+4*sin(T*2.9);GL=76
    def f(c,lw): zerr(c,lw,o,'wut' if T<GL+4 else 'angst','wut' if T<GL+4 else 'angst',t,lin(GL,GL+8,T),0 if T<GL else -10*lin(GL,GL+4,T));G=Tu(c,lw);T<GL and [G.strich([pol((1180+o,640),a,46+(t%8)*3),pol((1180+o,640),a,80+(t%8)*5)],lw*1.2) for a in(-2.3,-1.9,-1.57,-1.2,-.8)]
    return zim(1.5,1190,770,f,T,rot=-1.5+3*(o>0))
def s10(T):
    t=two(T);SO=16;WE=34
    def f(c,lw):
        G=Tu(c,lw);X,Y=1180,1000
        if T<SO: zerr(c,lw,3*sin(T*2.9),'angst','angst',t,1.,-12)
        else:
            u=lin(SO,WE,T);stapel(c,lw);tisch(c,TXM,TY+40,lw,b=420,t=64,h=156);[c.drawPath(pfad([(X+q_*.5,Y),(X+q_*3.2-60,Y-1000),(X+q_*3.2+60,Y-1000)]),skia.Paint(AntiAlias=True,Color=col('#FFE98A',.34))) for q_ in(-190,-90,10,110,200)];E=[(X-210,Y-50),(X+210,Y-50),(X+260,Y+10),(X-260,Y+10)];brett(c,E,lw,25,4,1,.36,1.)
            if T<WE:
                k=1-u;a=u*4.2                                       # like water down a drain
                for sg,cl,c2,R in((1,LA,LAB,[74,60,34,10]),(-1,KRO,KROB,[96,76,40,10])): P=[(X+sg*r*cos(a+b_),Y-20-h*k-r*.42*sin(a+b_)*sg) for r,b_,h in((520*k+60,0,560),(380*k+44,.8,380),(220*k+26,1.7,200),(6,2.4,0))];streif(G,P,[q_*(.35+.65*k) for q_ in R],cl,c2,3,int(T//2)+sg);p=P[0];[aug2(G,p[0]+d*44*(.4+.6*k),p[1]-10,26*(.4+.6*k),30*(.4+.6*k),0,0,cl=cl,pu=.12) for d in(-.5,.5)]
            elif T<WE+14: staubring(G,X,Y-40,(T-WE)/14.,1.1,4,'#FFF0B0')
    return zim(1.5,1190,770,f,T,sh=(5*sin(T*2.7),4*cos(T*2.2)) if T<WE else (0,0))
# ------------------------------------------------------------------ 11 and now they've got hands
def riese(c,x,y,s,cl,g,lw,**k): kegel(c,x,y,max(s,.2),cl,g,lw=lw,**k)
def s11(T):
    t=two(T);z=(t//2)%2;AU,HO,GR=22,34,40;SW_=62
    def f(c,lw):
        G=Tu(c,lw);moebel(c,lw,25,4,0);a,b=T_(4),T_(25)
        if T<GR:
            stapel(c,lw);h=70*abs(sin(pi*lin(HO,GR,T))) if T>=HO else 0;g='gemalt' if T<AU else 'wach';[kegel(c,x,y+4-h,.36*(1+.5*lin(HO,GR,T)),cl,g,px=(.9 if cl==KB_B else -.9)*(1 if T>=AU+6 else 0),lw=lw*.7) for (x,y),cl in sorted(((b,KR_),(a,KB_B)),key=lambda q:q[0][1])]
        else:
            k=EA['pop'](lin(GR,GR+9,t));g='frech' if T>=GR+12 else 'wach'
            riese(c,LXS-20,1190,2.55*k,KR_,g,lw,px=-1.,py=.5,al=[(-26,-110),(-70,-90),(-60,-50)],ar=[(26,-110),(60,-90),(20,-66)],a=-3*z*(T>=SW_));stapel(c,lw);sh_=T>=SW_;riese(c,KXS+20,1010,2.0*k,KB_B,g,lw,px=1.,py=.5,ar=[(26,-110),(80,-120),(96,-140-14*z*sh_)] if sh_ else [(26,-110),(60,-90),(30,-60)],al=[(-26,-110),(-40,-60),(30,-70)] if not sh_ else [(-20,-110),(20,-100),(80,-130-14*z)],a=4*z*sh_)
            if sh_: wuerfel_a(c,KXS+20+2.*100,1010-2.*(158+14*z),56,14*z-7,1+(t//2)%6,3,5,lw)
            if T<GR+8: staubring(G,LXS-20,900,(T-GR)/12.+.12,1.,6);staubring(G,KXS+20,830,(T-GR)/12.+.12,.8,7)
    return zim(1.28,1180,780,f,T)
# ------------------------------------------------------------------ 12 where they are
HOR=698
def riesen(c,lw,t,gr='frech',gb='frech',px=0.,py=.8,wurf=0,dx=0,arm_=0):
    """the two pieces, on the other side of the edge"""
    c.save();c.clipRect(skia.Rect.MakeLTRB(-200,-400,6000,HOR));z=(t//4)%2
    riese(c,3040+dx,1010,3.5,KR_,gr,lw,px=px-.4,py=py,al=[(-26,-120),(-74,-100),(-60,-60)]);riese(c,2230+dx,1010,3.3,KB_B,gb,lw,px=px+.4,py=py,ar=[(26,-120),(84,-150-6*z),(110,-206-8*z)] if arm_ else [(26,-120),(74,-100),(60,-60)]);arm_ and wuerfel_a(c,2230+dx+3.3*112,1010-3.3*(232+8*z),130,10*z,4,1,5,lw);c.restore()
def s12(T):
    t=two(T);FA,LA1,KO,HI=2,9,24,66
    if T<HI:
        def f(c,lw):
            G=Tu(c,lw);g='angst'
            if FA<=T<LA1: v=(T-FA)/7.;streif(G,[(2560,-300+1000*v),(2570,100+1000*v),(2560,400+800*v)][::-1],[70,90,60],LA,LAB,4,T//2)
            elif T>=LA1:
                sq=1-.4*math.exp(-(T-LA1)*.5)*cos((T-LA1)*.8);q2=T>=KO;gl=bald(T,[(LA1,'angst'),(30,'wehe'),(44,'ruhig'),(54,'angst')])
                D=dict(bauch=1,sp=[(250,-84),(170,-94),(80,-96),(0,-90),(-76,-88),(-140,-100)],R=[80,96,88,64,48,46],ko=(-180,-124,-14),bn=[(330,-60),(410,-34)],fn=-60,bv=[(340,-50),(400,-20)],fv=-70,an=[(-80,-50),(-190,-30)],hn='flach',han=pi,av=[(20,-20),(-90,-16),(-160,-14)],hv='flach',hav=pi)
                c.save();c.translate(2560,1130);c.scale(1/sq**.4,sq);c.translate(-2560,-1130);lama_frei(c,2560,1130,1.0,D,gl,lw,t=t,px=-.2 if T>=54 else None,py=-.9 if T>=54 else None);c.restore()
                if KO-6<=T<KO: v=(T-KO+6)/6.;streif(G,[(2650,700*v+240),(2650,700*v-60),(2660,700*v-300)],[96,90,50],KRO,KROB,4,T//2)
                if q2: s2_=1-.45*math.exp(-(T-KO)*.45)*cos((T-KO)*.9);kroete_g(c,2660,1130-172,.92,bald(T,[(KO,'angst'),(36,'schuld'),(54,'angst')]),lw=lw,sx=1/s2_**.5,sy=s2_,t=t,dy=70,px=0. if T>=54 else None,py=-1. if T>=54 else None,be=KSI['be'])
            if LA1<=T<LA1+10: staubring(G,2560,1140,(T-LA1)/12.+.14,1.3,3)
            if KO<=T<KO+6: strahl(G,2660,900,T-KO,8,150,-3.1,0.)
        return kr('feld',1.0,2560,760,f,sh=ruck(T,LA1 if T<KO else KO,14,.4) if T>=LA1 else (0,0))
    v=T-HI
    def f(c,lw):
        riesen(c,lw,t,arm_=1,px=0.,py=.9);lama_f(c,2790,1330,1.0,dict(muetz=0),steh=1,hinten=1,lw=lw,al=[(-64,-236),(-130,-200),(-150,-120),(-110,-60)]);kroete_h(c,2450,1330,1.05,lw=lw,muetz=0,al=[(-110,-120),(-170,-150),(-180,-230),(-130,-290)],ar=[(110,-120),(170,-150),(180,-230),(130,-290)]);G=Tu(c,lw);[tropfen(G,x,y+8*((t//3)%2),1.5,a) for x,y,a in((2300,900,-30),(2610,900,30),(2660,560,-30),(2930,560,30))]
    return kr('feld',.86,2640,662,f)
# ------------------------------------------------------------------ 13 three
def s13(T):
    t=two(T);IM=20;x=2620
    def f(c,lw):
        G=Tu(c,lw);riesen(c,lw,t,px=0.,py=.9)
        if T<IM:
            u=T/IM;c.drawOval(skia.Rect.MakeLTRB(x-300*u,1120-60*u,x+360*u,1120+60*u),skia.Paint(AntiAlias=True,Color=col('#2A2418',.16+.2*u)));lama_vorn(c,2950,1180,.80,1 if 0 else 0,t=t,px=-.4,py=-1.);kroete_g(c,2290,1180,.90,'angst',lw=lw,t=t,px=.3,py=-1.,al=[(-120,-112),(-200,-190),(-150,-300),(-60,-350)],ar=[(120,-112),(200,-190),(170,-300),(80,-350)],hl='flach',hr='flach')
            if T>=IM-7: v=(T-IM+7)/7.;[G.strich([(x+d,-900+1300*v),(x+d,-300+1300*v)],lw*1.3) for d in(-170,-60,60,190)];wuerfel_a(c,x,-500+1400*v,430,-30*(1-v),3,1,5,lw)
        else:
            k=T-IM;h=lambda A_,d:max(0.,A_*sin(pi*min(1.,k/d)));wuerfel_a(c,x,960-10*math.exp(-k*.3)*abs(cos(k)),430,-3,3,1,5,lw);y1=h(420,16);y2=h(520,18)
            c.save();c.translate(3010,1180-y1-(300 if k<16 else 0));c.rotate(22.5*k if k<16 else 0);c.translate(0,300 if k<16 else 0);(lama_vorn(c,0,0,.80,1,t=t,boden=0) if k<16 else lama_frei(c,40,0,.84,dict(STEHT,an=[(-90,-380),(-160,-430),(-190,-520)],hn='offen',av=[(110,-380),(170,-440),(190,-540)],hv='offen'),'angst',lw,t=t,sq=1-.25*math.exp(-(k-16)*.4)*cos((k-16)*.8)));c.restore()
            c.save();c.translate(2230,1180-y2-(200 if k<18 else 0));c.rotate(-20*k if k<18 else 0);c.translate(0,200 if k<18 else 0);kroete_g(c,0,0,.90,'angst',lw=lw,t=t,al=[(-120,-112),(-210,-150),(-260,-230),(-270,-300)],ar=[(120,-112),(210,-150),(260,-230),(270,-300)],hl='offen',hr='offen',**({} if k<18 else dict(sy=1-.3*math.exp(-(k-18)*.4))));c.restore()
            if k<12: staubring(G,x,1130,k/14.+.12,1.9,9)
    return kr('feld',.90,2620,680,f,sh=ruck(T,IM,34,.26) if T>=IM else (0,0),rot=0 if T<IM else 2.2*math.exp(-(T-IM)*.2)*cos((T-IM)*1.3))
# ------------------------------------------------------------------ 14 something's getting up
def s14(T):
    t=two(T);HE,ME,DR,FO=8,48,60,84;u=EA['soft'](lin(HE,40,t));hx,hy=2180-60*u,lerp(1260,420,u);m=T>=ME
    def f(c,lw):
        G=Tu(c,lw);riesen(c,lw,t,px=-.5,py=.8);wuerfel_a(c,3180,900,430,-3,3,1,5,lw)
        if u>0: w=26*sin(t*.16);schlange_leib(c,[(1500,1170),(1700,1120),(1860,1190),(2040,1150),(2200-20*u,1060),(2290-60*u+w*.4,lerp(1200,820,u)),(hx+110+w,hy+90)],[20,60,84,92,92,84,74],lw,t*0);schlange_kopf(c,hx+60+w,hy,1.25,-6+6*sin(t*.16),.0 if T<30 else (.25+.10*sin(t*.5) if not m else .9),px=-1.,py=.9,lw=lw,fl=1,t=t,lid=.3)
        gl='ruhig' if not m else 'angst';kx,lx=2560,2800
        if T<DR:
            kroete_g(c,kx,1190,.92,'ruhig' if T<ME-6 else ('schuld' if not m else 'angst'),lw=lw,t=t,px=(.9 if T<ME-6 else -1.),py=(-.1 if T<ME-6 else -.8),sy=1.1 if m else 1.);lama_frei(c,lx,1190,.86,STEHT,gl,lw,fl=0 if m else 1,t=t,px=None,py=-.5 if m else .1)
            if m and T<ME+8: strahl(G,lx-30,480,T-ME,9,200,-2.9,-.2);strahl(G,kx,760,T-ME,7,190,-2.9,-.2)
        elif T<FO:
            zi=(t//2)%2;D=dict(LR[1],bn=None,bv=None,sp=[(60,-250),(56,-320),(20,-400),(-44,-460),(-120,-490),(-178,-520)],ko=(-216,-536,-14));drehbeine(G,lx,1130,t,LA,74);lama_frei(c,lx-40,1190+6*zi,.86,D,'angst',lw,fl=1,t=t,boden=0);drehbeine(G,kx,1140,t+2,KRO,58,KRO);kroete_seite(c,kx,1170+6*zi,.92,dict(sx=1.04,a=-6,J=.9,an=[(-200,-150),(-270,-190+20*zi)],av=[(0,-60),(-120,-60),(-220,-40-20*zi)]),'angst',lw,fl=1,t=t,boden=0)
        else:
            v=T-FO
            if v<5: streif(G,[(lx-100,900),(lx+500,860),(lx+1200,900)],[80,110,70],LA,LAB,4,T//2);streif(G,[(kx-60,1040),(kx+500,1020),(kx+1300,1040)],[100,110,60],KRO,KROB,4,T//2)
            staubring(G,lx-20,980,v/14.+.1,1.3,3);staubring(G,kx,1060,v/14.+.1,1.,5)
    return kr('feld',.90,2560,680,f,rot=1.5 if T<ME else -2.)
# ------------------------------------------------------------------ 15 run
def s15(T):
    t=two(T);i=(t//2)%6;cx=1200+T*19.;WU,FA=74,84;nah=lin(30,WU,T)*150-lin(FA,130,T)*60;lx=cx+260
    def f(c,lw):
        G=Tu(c,lw);riesen(c,lw,t,'lach' if 0 else 'frech','frech',px=.3*(1 if cx<2600 else -1),py=.9,dx=cx*.55-1250);sx=cx-720+nah;P=[(sx-900+k*180,1040+70*sin(t*.42-k*1.05)) for k in range(6)]+[(sx+130,930+30*sin(t*.42-5.6)),(sx+250,840+16*sin(t*.42))];schlange_leib(c,P,[70,86,92,96,96,92,88,80],lw,(t*0)%60);J=.35+.65*abs(sin(t*.21));schlange_kopf(c,sx+330,770+14*sin(t*.42),1.35,-4,J,px=-1.,py=.3,lw=lw,fl=1,t=t)
        if T<WU: traegt(c,lx,1190,.90,i,'angst','angst',lw,1,t,'arm')
        elif T<FA:
            v=(T-WU)/float(FA-WU);lama_renn(c,lx,1190,.90,i,'angst',lw,1,t,D=dict(an=[(-60,-520),(-90,-600),(-60,-690)],hn='offen',av=[(40,-520),(20,-610),(30,-690)],hv='offen'));x0,y0=lx+150,860;x1,y1=lx-40,640;x,y=lerp(x0,x1,v),lerp(y0,y1,v)-260*sin(pi*v);c.save();c.translate(x,y);c.rotate(-360*v);kroete_sitz_k(G,'angst',t,al=[(-120,-120),(-200,-180),(-240,-260)],ar=[(120,-120),(200,-180),(240,-260)],be=[[(-62,-20),(-130,20),(-170,70)],[(66,-20),(130,20),(170,70)]],s=.62);c.restore()
        else: traegt(c,lx+lin(FA,130,T)*40,1190,.90,i,'angst','wut' if (T//12)%2 else 'angst',lw,1,t,'nacken')
        for k in range(3): v=((t+k*6)%18)/18.;q=lx-60-T%1-v*330-40*k*0;r=30*(1-v)*(.6+.4*k/2);r>4 and G.form([(ell(q,1176-40*v,r*1.2,r),'#F6EBCF'),(ell(q+r*1.1,1186-30*v,r*.8,r*.7),'#F6EBCF')],lw=lw*.8)
    return kr('feld',.92,cx,700,f,rot=-4.5+1.2*sin(T*.05),sh=(0,5*abs(sin(T*.52))))
# ------------------------------------------------------------------ 16 at us
def s16(T):
    t=two(T);EN=80;u=T/EN;s=.30*math.exp(3.5*u**1.35);i=(t//3)%4 if T<48 else (2 if T<60 else 1);y=lerp(440,388,lin(1.,5.,s))*s+lerp(500,600,min(1.,u*2));x=1050+30*sin(T*.3)*s
    def f(c,lw):
        G=Tu(c,lw);sn=.36*math.exp(2.2*u**1.3);yy=lerp(520,560,u);w=60*sin(T*.22);schlange_leib(c,[(1050,452),(1050+w*.5,470),(1050-w*.6,520),(1050+w*.3,yy)],[8,20,60*sn+10,120*sn],lw);schlange_vorn(c,1050+w*.3,yy-120*sn,1.15*sn,.6+.4*abs(sin(t*.2)),lw,t)
        hx,hy=x,y-(0,46)[i%2]*s-540*s;c.save();c.translate(hx,hy-150*s);c.scale(s,s);kroete_sitz_k(Tu(c,lw/s),'angst',t,al=[(-120,-120),(-190,-60),(-150,0),(-90,20)],ar=[(120,-120),(190,-60),(150,0),(90,20)],be=[[(-62,-20),(-110,30),(-130,90)],[(66,-20),(110,30),(130,90)]],s=.80);c.restore();lama_vorn(c,x,y,s,i,t=t)
    if T>=EN: return np.full((1080,1920,3),(0x2E,0x17,0x20),np.uint8)
    return kr('feldv',1.0,1050,600,f,rot=3*sin(T*.16))
# ------------------------------------------------------------------ 17 up
KLET=[dict(sp=[(110,-240),(120,-320),(110,-410),(84,-500),(56,-570),(36,-630)],ko=(2,-660,8),an=[(-20,-560),(-60,-640)],hn='faust',av=[(60,-440),(-20,-430),(-56,-500)],hv='faust',bn=[(-20,-250),(-50,-170)],fn=0,bv=[(60,-130),(-50,-34)],fv=0),dict(sp=[(116,-270),(104,-350),(100,-440),(86,-530),(66,-600),(50,-664)],ko=(18,-694,2),an=[(0,-500),(-56,-520)],hn='faust',av=[(40,-560),(-30,-620),(-56,-680)],hv='faust',bn=[(40,-170),(-50,-90)],fn=0,bv=[(-10,-280),(-50,-200)],fv=0)]
def s17(T):
    t=two(T);BI,KI,SP=44,60,82;i=(t//8)%2;st=min(T,SP)//8;y=2100-st*88;cy=lerp(1650,980,lin(0,SP,T))
    a=0. if T<KI else 14*lin(KI,SP+12,T)**2;yb=2300
    def f(c,lw):
        G=Tu(c,lw);u=lin(0,BI,T);hy=lerp(2600,2010,EA['soft'](u))-lin(BI+8,SP,T)*330;J=.4+.6*abs(sin(T*.13)) if T<BI else (.05 if T<BI+8 else .8);schlange_leib(c,[(2300,2900),(2140,2700),(1990,hy+260),(1960,hy+60)],[110,104,96,86],lw);leiter(c,1760,930,yb if T<BI else 1960,lw,72,ohne=(0,) if T<BI else (),a=a)
        if T<SP: traegt(c,1812+sin(rad(a))*max(0,1960-(y-320)),y,.80,i,'angst','angst',lw,0,t,'nacken',renn=1,D=KLET[i],boden=0)
        elif T<SP+6: v=(T-SP)/6.;streif(G,[(2000,1060),(1840,800),(1560-200*v,760)],[70,90,50],LA,LAB,4,T//2);streif(G,[(2040,980),(1900,740),(1680,700)],[60,70,40],KRO,KROB,3,T//2)
        schlange_kopf(c,1900,hy,1.35,-24 if T<BI else -10,J,px=-.9,py=-1.,lw=lw,t=t)
        if BI<=T<BI+7: strahl(G,1780,hy-10,T-BI,8,150);[wuerf(G,1740+30*k*(T-BI),1980-(60-14*(T-BI))*(T-BI)+30*k,lw) for k in(-1,0,2)]
    return kr('haus',.90,1760,cy,f,sh=ruck(T,BI,16,.4) if T>=BI else (0,0),rot=-2+4*lin(KI,SP,T))
def wuerf(G,x,y,lw): G.form([(glatt(drehen([(x-40,y-8,0),(x+30,y-10,0),(x+44,y,0),(x+30,y+10,0),(x-36,y+8,0)],x*.7,(x,y))),'#C98F5A')],lw=lw*.8)
# ------------------------------------------------------------------ 18 one hand
LIEG=dict(bauch=1,sp=[(250,-74),(170,-90),(80,-92),(0,-88),(-80,-98),(-146,-128)],R=[78,94,86,62,48,46],ko=(-186,-158,-16),bn=[(330,-60),(420,-40)],fn=-70,bv=[(340,-40),(410,-24)],fv=-76,an=[(-90,-20),(-150,-10)],hn='flach',han=pi*.8)
def haengt(c,lw,t,g,gk,w,hy=1190,mund_=.5,sn=0.,px=None,py=None):
    G=Tu(c,lw);hx=1742+w*.6;schlange_leib(c,[(2500,2300),(2420,1960),(2250,1790-sn),(2140,1730-sn)],[110,104,96,86],lw);schlange_kopf(c,2060,1660-sn,1.35,-24,mund_,px=-.6,py=-1.,lw=lw,t=t)
    c.save();c.translate(hx,hy);c.rotate(w*.4);c.scale(.86,.86);c.translate(60,392);kroete_sitz_k(Tu(c,lw/.86),gk,t,al=[(-120,-130),(-150,-230),(-90,-330),(-60,-386)],ar=[(120,-120),(190,-90),(200,-20),(170,40)],be=[[(-62,-20),(-90,40),(-70,90),(-84+20*sin(t*.4),140)],[(66,-20),(80,50),(60,100),(84-20*sin(t*.4),144)]],fa=(24,-10),s=1.,px=px,py=py);c.restore()
    s=.92;x,y=1420,964;lama_frei(c,x,y,s,{**LIEG,'av':[(-110,-40),((x-hx)/s+30,(hy-y)/s-130),((x-hx)/s,(hy-y)/s)],'hv':'faust'},g,lw,fl=1,t=t)
def s18(T):
    t=two(T);w=26*sin(T*.16);dr=EA['hau'](lin(0,8,T))
    return kr('haus',.86,1700,1130,lambda c,lw:haengt(c,lw,t,'angst','angst',w,lerp(1080,1190,dr),.4+.5*abs(sin(T*.14)),lin(0,56,T)*70,px=0.,py=1. if (T//20)%2 else -.8),sh=ruck(T,2,12,.4) if T>=2 else (0,0),rot=2)
def tuer_auf(c,lw,u,t=0):
    """there's a light on inside"""
    G=Tu(c,lw)
    if u<=0: return
    for k in range(5): a=-.5+k*.25+.03*sin(t*.2+k);c.drawPath(pfad([(400,780),pol((400,780),a-.05,1300),pol((400,780),a+.05,1300)]),skia.Paint(AntiAlias=True,Color=col('#FFE98A',.24*u)))
    G.form([(pfad([(310,600),(500,599),(501,962),(309,962)]),'#FFE9A0')]);w=190*(1-u)+44*u;G.form([(pfad([(310,600),(310-w*u+(190*(1-u)),600+40*u),(310-w*u+(190*(1-u)),962+34*u),(309,962)]),'#5D7FA8')])
def s19(T):
    t=two(T);u=EA['pop'](lin(6,18,t))
    def f(c,lw):
        tuer_auf(c,lw,u,t);G=Tu(c,lw);[(lambda a,r:G.form([(ell(400+r*cos(a),720+r*.7*sin(a)+ (T-14)**2*.06,9,9),FF[k%4])],lw=lw*.6))(-2.9+k*.27,60+(T-12)*(14+k%3*5)) for k in range(11)] if T>=13 else 0
    return kr('haus',1.35,726,660,f)
def s20(T):                                                         # somebody looks up
    t=two(T);w=10*sin(T*.16)
    def f(c,lw): schlange_leib(c,[(2900,2100),(2800,1800-T*2),(2680,1660-T*2.4)],[130,130,120],lw);schlange_kopf(c,2590,1610-T*2.4,1.5,-22,.5+.3*abs(sin(T*.2)),px=-.8,py=-.8,lw=lw,t=t);c.save();c.translate(2060+w,1500);c.scale(1.5,1.5);c.rotate(w*.3);kroete_sitz_k(Tu(c,lw/1.5),'bitte',t,al=[(-120,-130),(-160,-240),(-120,-400),(-100,-560)],ar=[(120,-120),(180,-90),(180,-20),(120,20)],be=[[(-62,-20),(-90,40)],[(66,-20),(80,50)]],s=1.);c.restore()
    return kr('haus',1.45,2080,1210,f)
def s21(T):
    t=two(T);g=bald(T,[(0,'wehe'),(28,'wut')]);z=(t//2)%2
    def f(c,lw): lama_frei(c,1560,1010,1.0,{**LIEG,'av':[(-110,-10),(-190,80),(-230,240)],'hv':'faust','ko':(-186+(4*z if g=='wut' else 0),-168,-6)},g,lw,fl=1,t=t,px=bald(T,[(0,.9),(12,-.8),(28,-.6)]),py=bald(T,[(0,-.1),(12,.8),(28,.8)]))
    return kr('haus',1.9,1690,800,f,sh=(4*z*(g=='wut'),0))
def s22(T):
    t=two(T);ZI,LA2,BI=8,16,24
    def f(c,lw):
        G=Tu(c,lw);k=lin(BI-6,BI,T)
        if T<ZI: haengt(c,lw,t,'wut','angst',0,1190+20*lin(0,ZI,T),1.,80+60*lin(0,ZI,T))
        else:
            hy=lerp(1560,1016,k);schlange_leib(c,[(2350,2300),(2240,1800),(2080,1400),(1960,hy+80)],[110,104,96,86],lw)
            if T<LA2: v=(T-ZI)/8.;lama_frei(c,1330,964,.92,dict(LR[4],an=[(-70,-500),(-150,-560)],av=[(-20,-480),(-120,-540),(-190,-600)],hn='flach',hv='flach'),'wut',lw,fl=1,t=t);streif(G,[(1740,1300-500*v),(1690,1000-420*v),(1500,760-200*v)],[80,100,60],KRO,KROB,4,T//2)
            else: umarmung(c,1240,964,.80,'froh','froh',lw,fl=0,t=t)
            schlange_kopf(c,1800,hy,1.35,6,1. if T<BI else 0.,px=-.9,py=.6 if T<BI else -.6,lw=lw,t=t,lid=.2 if T<BI else 0.)
            if BI<=T<BI+8: strahl(G,1600,1010,T-BI,9,120)
            if T>=BI: [G.form([(glatt([(u_-13,996,0),(u_+13,996,0),(u_-4,1050,0)]),ZAH)],lw=lw*.85) for u_ in(1570,1680)]
    return kr('haus',.84,1560,850,f,sh=ruck(T,BI,22,.35) if T>=BI else (0,0),rot=2-2*lin(ZI,BI,T))
# ------------------------------------------------------------------ 23 after you
def s23(T):
    t=two(T);AN,L1,K1,L2,ZU,ST,BU,PO=26,30,46,62,74,82,100,106;z=(t//2)%2;lx,kx=lerp(1180,720,lin(0,AN,T)),lerp(1420,1000,lin(0,AN,T))
    def f(c,lw):
        G=Tu(c,lw);tuer_auf(c,lw,1.,t)
        if T<ZU:
            q=int(T*8/16)%8;gl='froh' if T<AN else ('stolz' if L1<=T<K1 or T>=L2 else 'ruhig');D=geh_l(q) if T<AN else {**STEHT,**(dict(an=[(-60,-330),(-150,-320),(-240,-330)],hn='flach',han=pi+.1,ko=(-40,-630,10)) if L1<=T<K1 or T>=L2 else {})}
            lama_frei(c,lx,962,.66,D,gl,lw,t=t)
            if T<AN: kroete_seite(c,kx,966,.72,dict(KR[(t//2)%6],J=0.),'ruhig',lw,t=t)
            else: kroete_g(c,kx,966,.72,'stolz' if K1<=T<L2 else 'ruhig',lw=lw,t=t,px=-1.,py=-.3,al=[(-120,-112),(-210,-120),(-290,-100),(-350,-110)] if K1<=T<L2 else None,hl='flach' if K1<=T<L2 else 'haengt',hal=pi if K1<=T<L2 else None)
        elif T<ST: v=(T-ZU)/8.;streif(G,[(1000-400*v,800),(760-300*v,780),(430,800)],[60,70,44],LA,LAB,3,T//2);streif(G,[(1100-460*v,900),(800-300*v,890),(430,890)],[60,70,40],KRO,KROB,3,T//2)
        elif T<PO:                                                  # that's as far as it goes
            j=6*z;c.save();q=skia.Path();q.addRect(skia.Rect.MakeLTRB(300,300,1500,1000));c.clipPath(q,skia.ClipOp.kIntersect,True);k=1.+.05*z
            G.form([(glatt([(330,640),(400,612),(470,640),(520,740),(540,850),(500,930),(400,944),(316,930),(300,840),(312,740)]),LA)]);G.form([(glatt([(318,820),(400,780),(490,800),(556,870),(540,944),(470,966),(350,966),(306,900)]),KRO)]);G.form([(glatt([(440,700),(480,680),(500,700),(486,716),(506,730),(480,744),(446,730)]),LA)]);lama_bein(G,[(470,720),(560,700+j),(640,740-j)],-90,0);lama_bein(G,[(460,770),(560,790-j),(650,800+j)],-90,0);kroete_fuss(G,[(500,880),(580,870-j),(640,890+j)],-90);kroete_fuss(G,[(480,920),(570,940+j),(630,950-j)],-90);[G.f(ell(u,v,r,r*.8),KROF) for u,v,r in((360,860,8),(440,830,6),(500,900,7))];c.restore()
            [G.strich([(620+k_*30,620-k_*24),(650+k_*30,600-k_*24)],lw) for k_ in range(3)]
            if T>=BU-10: v=EA['rein'](lin(BU-10,BU,T));hx=lerp(1700,900,v);schlange_leib(c,[(2300,700),(1900,780),(hx+400,860),(hx+110,860)],[80,86,86,80],lw);schlange_kopf(c,hx,850,1.1,0,0.,px=-1.,py=.1,lw=lw,t=t);G.form([(glatt([(hx-220,820,0),(hx-120,800),(hx-96,900,0),(hx-190,930,0)]),'#D9C29A')])
            if BU<=T<BU+6: strahl(G,660,830,T-BU,9,90,-1.6,1.6)
        else: v=T-PO;staubring(G,420,790,v/16.+.1,1.2,3,'#FFF0B0');schlange_leib(c,[(2300,700),(1900,780),(1300,860),(1010,860)],[80,86,86,80],lw);schlange_kopf(c,900,850,1.1,0,0.,px=-1.,py=.1,lw=lw,t=t,lid=0.)
    return kr('haus',1.22,802,690,f,sh=ruck(T,BU,14,.4) if T>=BU else (0,0))
# ------------------------------------------------------------------ 24 out
def s24(T):
    t=two(T);z=(t//2)%2;GL,SO,RA_=16,28,40
    def f(c,lw):
        G=Tu(c,lw);gl=lin(GL,GL+8,T);X,Y=1180,1000;moebel(c,lw,25,4,0,None,gl)
        if T<SO:
            g='frech' if T<GL else 'oh';riese(c,LXS-20,1190,2.55,KR_,g,lw,px=-1.,py=.6,al=[(-26,-110),(-70,-90),(-60,-50)] if g=='frech' else [(-26,-110),(-70,-140),(-90,-190)],ar=[(26,-110),(60,-90),(20,-66)] if g=='frech' else [(26,-110),(70,-140),(90,-190)],a=-3*z);stapel(c,lw);riese(c,KXS+20,1010,2.,KB_B,g,lw,px=1.,py=.6,ar=[(26,-110),(80,-120),(96,-140-14*z)],al=[(-20,-110),(20,-100),(80,-130-14*z)] if g=='frech' else [(-26,-110),(-70,-140),(-90,-190)],a=4*z);T<GL and wuerfel_a(c,KXS+220,1010-2.*(158+14*z),56,14*z-7,1+(t//2)%6,3,5,lw)
        else:
            stapel(c,lw);u=lin(SO,RA_,T);k=1-u
            if T<RA_: [streif(G,[(X+sg*(480*k+40),Y-420*k-20),(X+sg*(300*k+30),Y-260*k),(X+sg*10,Y-10)],[90*k+10,70*k+10,10],cl,None,3,T//2) for sg,cl in((1,KR_),(-1,KB_B))]
            else:
                v=(T-RA_)/14.;staubring(G,X,Y-60,min(.98,v+.1),1.5,8,'#FFF0B0');h=-900*sin(min(1.,v)*pi*.62);c.save();c.translate(X+200*v,Y+h+120*v);c.rotate(220*v);streif(G,[(0,200),(0,60),(20,-80)],[60,90,60],LA,LAB,3,T//2);streif(G,[(60,220),(80,90),(60,-20)],[50,80,60],KRO,KROB,3,T//2);c.restore()
        if gl>0 and T<RA_+6: [c.drawPath(pfad([(X+q_*.5,Y-20),(X+q_*3.2-60,Y-1000),(X+q_*3.2+60,Y-1000)]),skia.Paint(AntiAlias=True,Color=col('#FFE98A',.34*gl))) for q_ in(-190,-90,10,110,200)]
    return zim(1.28,1180,780,f,T,sh=(4*sin(T*2.7)*lin(GL,GL+6,T)*(T<RA_+6),0))
# ------------------------------------------------------------------ 25 nobody's seen that
def s25(T):
    t=two(T);LA3,AUG,LOS,SE,DE=6,52,66,88,112;x,y=1330,1190
    def f(c,lw):
        G=Tu(c,lw);q=T>=SE;moebel(c,lw,25,4,0);[kegel(c,*(lambda p:(p[0],p[1]+4))(T_(n)),.36,cl,'gemalt' if T<SE-12 else 'sauer',px=(1. if n==4 else 1.),py=-.4,lw=lw*.7) for n,cl in((25,KR_),(4,KB_B))];stapel(c,lw)
        if T<LOS:
            g='froh' if T<AUG else 'ruhig';sq=1-.25*math.exp(-(T-LA3)*.4) if T>=LA3 else 1.;h=max(0,(LA3-T)*110);c.save();c.translate(1760,y-h);c.scale(1/sq**.4,sq);umarmung(c,0,0,.84,g,g,lw,t=t);c.restore()
            if AUG<=T: [G.strich([(1700+k*24,470-k*4),(1700+k*24,440-k*4)],lw*1.4) for k in(-1,0,1)]
        else:
            lama_frei(c,1840,y,.84,{**STEHT,**KREUZ,'ko':(-26,-650,4)},'stolz' if T<SE else 'skep',lw,fl=1 if T<SE else 0,t=t,py=.9 if T>=SE else None);kroete_g(c,1520,y,.84,'schuld' if T<SE else 'skep',lw=lw,t=t,px=-1. if T<SE else -1.,py=None if T<SE else .3,sy=1-.3*math.exp(-(T-LOS)*.5),ar=[(120,-112),(170,-120),(150,-60),(60,-60)],al=[(-120,-112),(-170,-120),(-150,-60),(-50,-70)],vorn=3)
        if LA3<=T<LA3+10: staubring(G,1760,y,(T-LA3)/12.+.14,1.1,3)
        if T>=DE:
            v=EA['rein'](lin(DE,DE+6,t));yy=lerp(400,TY+6,v);karton(c,1180,yy,1.62,FF[0],'#C9A27A',lw);DE+6<=T<DE+12 and strahl(G,1180,1000,T-DE-6,9,330,-3.1,0.)
    return zim(1.28,1330,780,f,T,sh=ruck(T,DE+6 if T>=DE+6 else LA3,12,.4) if T>=LA3 else (0,0))
# ------------------------------------------------------------------ 26 never again
def s26(T):
    t=two(T);z=(t//2)%2;EX,RU1,HOL,AN2,DECK,WA,WEG2,EN=10,40,62,84,104,114,126,150
    def f(c,lw):
        G=Tu(c,lw);tisch(c,TXM,TY,lw,b=420,t=64,h=156)
        r=5*z if (RU1<=T<RU1+8) else 0;karton(c,2150+r,498,.52,FF[0],'#C9A27A',lw*.9,a=r*.6)
        lx,kx,y=1950,1560,1190
        if T<WA+4:
            gl=bald(T,[(0,'ruhig'),(EX,'froh'),(RU1,'angst'),(RU1+14,'ruhig'),(AN2,'skep'),(AN2+8,'froh'),(WA,'angst')]);gk=bald(T,[(0,'ruhig'),(EX,'froh'),(RU1,'angst'),(RU1+14,'skep'),(HOL,'stolz'),(AN2,'skep'),(AN2+8,'lach'),(WA,'angst')])
            lama_frei(c,lx,y,.84,{**STEHT,'ko':(-26,-650+(8*z if gl=='angst' else 0),0),**(dict(av=[(50,-340),(-40,-300),(-150,-250)],hv='flach') if T>=HOL+10 else {})},gl,lw,t=t,px=bald(T,[(0,-.9),(RU1,.9),(HOL,-1.)]),py=bald(T,[(0,.3),(RU1,-.9),(HOL,.7),(AN2,.6)]));kroete_g(c,kx,y,.84,gk,lw=lw,t=t,px=bald(T,[(0,.9),(RU1,1.),(HOL,.9)]),py=bald(T,[(0,-.2),(RU1,-1.),(HOL,.2)]),ar=[(120,-112),(180,-90),(200,-120),(210,-150)] if T>=HOL else None,hr='flach' if T>=HOL else 'haengt',har=-.2,al=[(-120,-112),(-150,-50),(0,-20),(110,-110)] if 0 else None)
            if T>=HOL:
                u=EA['pop'](lin(HOL,HOL+10,t));x,yk=1755,lerp(1300,1040,u);d=T>=DECK
                if not d: karton(c,x,yk,.80,FF[1],'#C9A27A',lw,art='hai')
                else:
                    [c.drawPath(pfad([(x+q*.5,yk-60),(x+q*2.6-50,yk-900),(x+q*2.6+50,yk-900)]),skia.Paint(AntiAlias=True,Color=col('#9AD8F0',.36*lin(DECK,DECK+6,T)))) for q in(-120,-50,20,90)];karton(c,x,yk,.80,FF[1],'#C9A27A',lw,deckel=0);c.save();c.translate(x+120,yk-90);c.rotate(38+50*lin(DECK,DECK+5,T));c.scale(.8,.8);G2=Tu(c,lw/.8);G2.form([(glatt([(-184,-38,0),(184,-38,0),(184,38,0),(-184,38,0)]),FF[1])]);c.restore()
                    if T>=WA-4: h=min(1.,(T-WA+4)/5.);G.form([(glatt([(x-90,yk-60,0),(x-100-60*h,yk-60-300*h),(x-160*h,yk-60-420*h),(x,yk-60-360*h),(x+170*h,yk-60-430*h),(x+100+60*h,yk-60-280*h),(x+90,yk-60,0)]),'#7DBFDD')],[(glatt([(x-40,yk),(x-30,yk-60-200*h),(x,yk-60-260*h),(x+30,yk-60-200*h),(x+40,yk)]),'#BFE4F2')])
        elif T<WEG2:
            x,yk=1755,1040;u=lin(WA+4,WEG2,T);k=1-u;karton(c,x,yk+0,.80,FF[1],'#C9A27A',lw,deckel=0);[streif(G,[(x+sg*(300*k+20),yk-500*k-60),(x+sg*(200*k+16),yk-300*k-60),(x+sg*6,yk-60)],[90*k+8,76*k+8,10],cl,c2,3,T//2) for sg,cl,c2 in((1,LA,LAB),(-1,KRO,KROB))]
        else:
            j=T-WEG2;x,yk=1755,1186-0;h=max(0.,(6-j)*24.);karton(c,x,yk-max(0,146-j*j*5.),.80,FF[1],'#C9A27A',lw,art='hai');tr=6<=j<12;tr and strahl(G,x,yk-60,j-6,8,170,-3.1,0.);G.f(glatt([(x-150,yk+16),(x-20,yk+8),(x+160,yk+14),(x+210,yk+30),(x+20,yk+40),(x-190,yk+32)]),'#7DBFDD',.7)
    if T>=EN: return np.zeros((1080,1920,3),np.uint8)
    return zim(1.28,1740,780,f,T)
SZ=[(s1,48),(s2,132),(s3,52),(s4,72),(s5,92),(s6,112),(s7,172),(s8,74),(s9,92),(s10,52),(s11,86),(s12,124),(s13,64),(s14,96),(s15,134),(s16,84),(s17,92),(s18,58),(s19,38),(s20,40),(s21,46),(s22,56),(s23,122),(s24,56),(s25,132),(s26,166)]
def setz(): H.SZ=SZ;H.AB=np.concatenate([[0],np.cumsum([n for _,n in SZ])]).astype(int);H.N=int(H.AB[-1])
setz()
if __name__=='__main__': H.main('spiel',os.path.abspath(__file__))
