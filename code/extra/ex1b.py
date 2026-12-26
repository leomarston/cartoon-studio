"""ex1b.py: what they see. Widescreen, hot, and nobody touches the ground for long."""
from ex1 import *
from epic import P_,F,eg,ln,inside,sh,shoe,fist,limb,spikes
def V(a): return (sin(a),cos(a))
def runner(ph,x,y,s=1.,lean=.30,hd=None,arm=1.,far=.0):
    """a stride. ph: where in it. (x,y): the pelvis. 0 = near leg passes under"""
    L1,L2=150.*s,150.*s;J={};up=-abs(sin(ph))*26*s;px,py=x,y+up
    for k,p in(('r',ph),('l',ph+pi)):
        th=1.12*sin(p)+.10;fx=.35+1.55*max(0,sin(p-1.9))**1.2+.25*max(0,-sin(p));a=V(th);kn=(px+a[0]*L1+(10*s if k=='r' else -10*s),py+a[1]*L1);b=V(th-fx);ft=(kn[0]+b[0]*L2,kn[1]+b[1]*L2);J['p'+k]=(px+(10*s if k=='r' else -10*s),py,(36 if k=='r' else 31)*s);J['k'+k]=(*kn,(28 if k=='r' else 24)*s);J['f'+k]=(*ft,(19 if k=='r' else 16)*s);J['t'+k]=-(th-fx)*.9;J['sf'+k]=(1.12 if k=='r' else .98)*s
    sx,sy=px+sin(lean)*205*s,py-cos(lean)*205*s
    for k,p in(('r',ph+pi),('l',ph)):
        ua=.95*sin(p)*arm-.1;o=(26*s if k=='r' else -34*s);S=(sx+o,sy+(14*s if k=='r' else 0));a=V(ua);e=(S[0]+a[0]*92*s,S[1]+a[1]*92*s);b=V(ua+1.55);h=(e[0]+b[0]*86*s,e[1]+b[1]*86*s);J['s'+k]=(*S,(25 if k=='r' else 21)*s);J['e'+k]=(*e,(19 if k=='r' else 16)*s);J['h'+k]=(*h,(16 if k=='r' else 13)*s)
    J['neck']=20*s;J['head']={**dict(at=(sx+sin(lean)*96*s+14*s,sy-cos(lean)*96*s),s=.96*s,yaw=.7,m='grit',ang=.95,wind=(-1.2,.0)),**(hd or {})};return J
def bars(c,u=1.): h=92*u;F(c,rrect(-10,-10,W+20,10+h,0),'#000000');F(c,rrect(-10,H-h,W+20,h+20,0),'#000000')
def shk(t,L):
    s=[0.,0.]
    for f,a in L:
        if f<=t<f+12: e=a*math.exp(-(t-f)/3.);s[0]+=e*(.5 if (t-f)%4<2 else -.5);s[1]+=e*(1 if (t-f)%2==0 else -1)
    return s
def surf(f,k=1.,cx=960.,cy=540.,sk=(0,0),r=0.):
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(col('#1B0F26'));c.save();c.translate(960+sk[0],540+sk[1]);c.rotate(math.degrees(r));c.scale(k,k);c.translate(-cx,-cy);f(c);c.restore();return S,c
def done(S): return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
def dust(c,x,y,u,n=9,r=60.,cl='#FFE3B0',seed=1):
    R_=random.Random(seed)
    for i in range(n): a=R_.uniform(-pi,0);d=r*(1+2.6*u)*R_.uniform(.5,1.2);q=r*R_.uniform(.35,.7)*(1-u);q>1 and F(c,ell(x+cos(a)*d*1.5,y+sin(a)*d*.55,q,q*.8),cl)
# ------------------------------------------------------------------ those who stand in the way
BC=(('#5E7F96','#2B3A5A','#A9D3E0'),('#4F8A6C','#1E4545','#A6E0B0'),('#B07A3E','#5A2F33','#FFD08A'))
def bingiant(c,k,x,y,s,t,rise=1.,smash=0.,look=0.,lw=6.):
    """a bin, if you're nine and it's in the way"""
    a,b,hi=BC[k];c.save();c.translate(x,y+(1-rise)*620*s);c.scale(s,s);c.rotate(2.5*sin(t*.12+k));G=P_(c,lw/s**.5);br=5*sin(t*.14+k)
    for sg in(-1,1):
        h=(sg*(270+20*sin(t*.1+k)),-250-smash*260*(1 if sg*(1 if k%2 else -1)>0 else -.4));S=(sg*150,-420);e,w,_=ik(S,h,170,170,-sg,1.4);G.group([(tube([S,e,w],[50,44,40]),b)],[(tube([add(S,(-16,-16)),add(e,(-14,-14)),add(w,(-12,-12))],[20,16,14]),a)]);G.group([(ell(w[0],w[1],96,96),a)],[(ell(w[0]+18,w[1]+18,88,88),b),(ell(w[0],w[1],56,56),hi,.5),(ell(w[0]+4,w[1]+4,46,46),a)]);eg(c,ell(w[0],w[1],56,56),5)
    B=blob([(-170,0,0),(-206,-470,0),(206,-470,0),(170,0,0)]);G.group([(B,a)],[(blob([(20,-520,0),(50,-240),(30,40,0),(260,40,0),(260,-520,0)]),b),(blob([(-230,-520,0),(-186,-520,0),(-150,30,0),(-230,30,0)]),hi,.8)]);[ln(c,[(-198+i*12,-370+i*120),(198-i*12,-370+i*120)],9) for i in range(3)]
    F(c,blob([(-190,-470,0),(190,-470,0),(184,-400),(0,-384),(-184,-400)]),IK)
    for sg in(-1,1): F(c,blob([(sg*24+look*26,-424,0),(sg*70+look*26,-446-br),(sg*136+look*26,-462-br,0),(sg*90+look*26,-412)]),'#FFF1C4')
    lid=blob([(-236,-458-br,0),(-214,-520-br),(-60,-590-br),(60,-590-br),(214,-520-br),(236,-458-br,0),(0,-440-br)]);G.group([(rrect(-46,-640-br,92,64,20),a),(lid,a)],[(blob([(10,-680,0),(40,-520),(20,-400,0),(300,-400,0),(300,-680,0)]),b),(blob([(-250,-500,0),(-200,-540),(-60,-600,0),(-70,-560),(-200,-500),(-230,-450,0)]),hi,.8)]);c.restore()
def tiger(c,x,y,s,t,a=0.,lw=6.):
    """it was asleep. (x,y): its shoulders. It comes from the right"""
    O,OD,CR,ST='#F28A2E','#B4452A','#FFE9C4',IK;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=P_(c,lw/s**.5);w=8*sin(t*.6)
    G.group([(tube([(560,-40),(700,-120+w),(820,-60+2*w),(900,-170+3*w)],[26,24,22,16]),O)],[(tube([(700+i*48,-170+w),(690+i*48,-30+w)],[9,9]),ST) for i in range(5)])
    for (hx,hy),k,f,far in(((500,20),(640,150),(790,120),1),((90,60),(-80,190),(-250,150),1)): G.group([(tube([(hx,hy),k,f],[66,46,30]),OD),(ell(f[0]-14,f[1]+4,48,34),OD)],lw=lw/s**.5)
    B=blob([(-60,-120),(120,-170),(340,-130),(540,-120),(620,-20),(560,90),(380,60),(180,110),(20,130),(-90,40)]);G.group([(B,O)],[(blob([(-100,60,0),(100,70),(300,20),(560,60,0),(560,200,0),(-100,240,0)]),CR),(blob([(-100,110,0),(160,110),(380,60),(640,80,0),(640,240,0),(-100,240,0)]),OD,.6)]+[(blob([(100+i*92,-190,0),(140+i*92,-190,0),(118+i*92+10*(i%2),-30-20*(i%2),0)]),ST) for i in range(5)])
    for (hx,hy),k,f in(((530,40),(560,230),(730,290)),((40,60),(-150,110),(-330,40))):
        G.group([(tube([(hx,hy),k,f],[74,52,36]),O),(ell(f[0]-16,f[1]+4,58,42),O)],[(tube([(lerp(hx,k[0],.6)-50,lerp(hy,k[1],.6)-30),(lerp(hx,k[0],.6)+40,lerp(hy,k[1],.6)+50)],[8,8]),ST),(tube([(lerp(k[0],f[0],.4)-20,lerp(k[1],f[1],.4)-50),(lerp(k[0],f[0],.4)+20,lerp(k[1],f[1],.4)+50)],[8,8]),ST)],root=[(hx,hy,70)]);[(F(c,poly([(f[0]-50+j*22,f[1]+20),(f[0]-34+j*22,f[1]+24),(f[0]-66+j*22,f[1]+66)]),'#FFFDF4'),eg(c,poly([(f[0]-50+j*22,f[1]+20),(f[0]-34+j*22,f[1]+24),(f[0]-66+j*22,f[1]+66)]),4)) for j in range(3)]
    c.translate(-150,-80);c.rotate(6*sin(t*.5));G.group([(ell(-60,-120,34,40),O),(ell(96,-126,34,40),O)],[(ell(-56,-112,18,24),OD),(ell(92,-118,18,24),OD)]);h_=blob([(-150,-10),(-120,-100),(0,-140),(120,-100),(140,10),(100,70),(-20,60),(-120,50)]);jw=blob([(-120,60,0),(60,70,0),(50,150),(-20,176),(-100,140)]);G.group([(jw,CR)],[(ell(-10,170,100,40),OD,.6)]);G.group([(blob([(-122,20,0),(80,20,0),(70,110),(-24,132),(-108,96)]),'#6B1030')],[(ell(-20,116,60,34),'#E4606A')]);[(F(c,p,'#FFFDF4'),eg(c,p,4)) for p in(poly([(-100,24),(-66,24),(-86,84)]),poly([(28,24),(62,24),(48,84)]),poly([(-86,118),(-60,126),(-70,76)]),poly([(20,126),(46,116),(32,76)]))]
    G.group([(h_,O)],[(blob([(-140,20),(-60,-20),(40,-20),(110,20),(90,80,0),(-130,70,0)]),CR)]+[(blob([(u,-160,0),(u+26,-160,0),(u*.6+8,-74,0)]),ST) for u in(-60,-14,34)]+[(blob([(150,-60+v,0),(150,-40+v,0),(84,-36+v,0)]),ST) for v in(0,34)]+[(blob([(-160,-50+v,0),(-160,-30+v,0),(-104,-30+v,0)]),ST) for v in(0,34)]);F(c,blob([(-50,-6,0),(-20,-16),(12,-6,0),(-18,18)]),'#C2394A')
    for sg in(-1,1): X=-18+sg*62;F(c,blob([(X-sg*30,-34,0),(X,-58),(X+sg*36,-66,0),(X+sg*14,-32)]),'#FFF1A0');F(c,ell(X-2,-46,6,11),IK);F(c,blob([(X-sg*38,-34,0),(X,-70),(X+sg*44,-86,0),(X+sg*6,-58)]),IK)
    c.restore()
# ------------------------------------------------------------------ comets and storms
def flame(c,x,y,a,r,t,L=6.,cs=('#C23A2E','#F2762E','#FFC24A','#FFF1C4')):
    c.save();c.translate(x,y);c.rotate(math.degrees(a))
    for i,cl in enumerate(cs):
        k=1-i*.2;l=r*L*(1-i*.2);P=[(r*1.0*k,0)];n=5
        for j in range(n): u=(j+1)/(n+1.);P.append((-l*u,-r*(1.25-.95*u)*k+r*.24*sin(t*1.3+j*2+i)))
        P.append((-l*(1+.08*sin(t*1.1+i)),r*.1*sin(t*.9),0))
        for j in range(n)[::-1]: u=(j+1)/(n+1.);P.append((-l*u,r*(1.25-.95*u)*k+r*.24*sin(t*1.5+j*1.7+i)))
        F(c,blob(P),cl)
    c.restore()
def moon(c,x,y,r): F(c,ell(x,y,r,r),'#FFF1D0');inside(c,ell(x,y,r,r),lambda:([F(c,ell(x+u*r,y+v*r,q*r,q*r),'#E2C9A8') for u,v,q in((-.4,-.3,.2),(.2,.1,.28),(-.1,.55,.16),(.5,-.45,.13))],F(c,blob([(x+r*.3,y-r*1.2,0),(x+r*.75,y),(x+r*.2,y+r*1.2,0),(x+r*2,y+r*1.2,0),(x+r*2,y-r*1.2,0)]),'#B79A92',.55)))
def stars(c,n,seed=3,t=0,y1=1080):
    R_=random.Random(seed);[F(c,ell(R_.uniform(0,W),R_.uniform(0,y1),q,q),'#FFF1D0',.5+.5*abs(sin(t*.2+i))) for i,q in enumerate([R_.uniform(1.6,4.6) for _ in range(n)])]
def gust(c,x0,x1,y,h,t,cl,cl2,sg=1):
    """breath, as a sea"""
    N=14;up=[(lerp(x0,x1,i/N),y-h*(.18+.82*(i/N)**.8)*(1+.10*sin(t*.9+i*1.1))) for i in range(N+1)];lo=[(lerp(x0,x1,i/N),y+h*(.18+.82*(i/N)**.8)*(1+.10*sin(t*1.0+i*1.3+2))) for i in range(N+1)];p=blob(up+lo[::-1]);F(c,p,cl);eg(c,p,7)
    def in_():
        for j in range(7):
            u=((t*.09+j/7.)%1.);x=lerp(x0,x1,u);q=h*(.2+.8*u)*.8;yy=y+q*.7*sin(j*2.4);c.drawPath(blob([(x-sg*180,yy+6),(x,yy-q*.16),(x+sg*90,yy+q*.10),(x+sg*40,yy+q*.26),(x-sg*10,yy+q*.12)],False),skia.Paint(AntiAlias=True,Color=col(cl2),Style=skia.Paint.kStroke_Style,StrokeWidth=10+14*u,StrokeCap=skia.Paint.kRound_Cap))
    inside(c,p,in_)
def confetti(c,t,n,seed=4):
    R_=random.Random(seed)
    for i in range(n): x=R_.uniform(-100,2020)+40*sin(t*.1+i);y=((R_.uniform(0,1300)+t*R_.uniform(7,15))%1300)-110;c.save();c.translate(x,y);c.rotate(t*R_.uniform(-14,14)+i*40);c.scale(1,cos(t*.3+i));F(c,rrect(-11,-7,22,14,2),R_.choice(('#F7C93E','#E0423C','#FFFDF4','#4FB9DB','#2FA36B')));c.restore()
def horizon(c,t,k=0.,sky='day',stand=True,**kw): pitch(c,sky=sky,t=t,stand=stand,**kw)
CU_=lambda c,cl,cl2,x,y,t,n=60: (F(c,rrect(-200,-200,W+400,H+400,0),cl),rays(c,x,y,n,260,t,cl2,1.,3))
def epicf(t):
    b=min(1.,EASE['out'](clamp((t-[a for a in(C1,F1,H1,J1,Q1,U1,X1) if a<=t][-1]+1)/4.)))
    fl=0.
    if t<C2:      # the final
        u=sm(C1,C2,t);boom=max(0.,sin((t-BOOM+4)*pi/8.)) if BOOM-4<=t<BOOM+4 else 0.
        def f(c):
            pitch(c,960,500,t=t,curve=70);goal(c,960,556,470,230);h=lerp(300.,92.,boom);giant(c,960,690,.62,t,al=(-h,-300-60*boom),ar=(h,-300-60*boom),eyes=1. if t>=C1+10 else 0.)
            if t>=BOOM: dust(c,960,560,clamp((t-BOOM)/14.),14,46);v=(t-BOOM)/12.;v<1 and [c.drawPath(ell(960,500,(90+900*v)*(1-.12*i),(50+420*v)*(1-.12*i)),skia.Paint(AntiAlias=True,Color=col('#FFF1C4',1-v),Style=skia.Paint.kStroke_Style,StrokeWidth=16*(1-v)+2)) for i in range(2)]
        S,c=surf(f,lerp(1.02,1.34,u),960,lerp(560,500,u),shk(t,((C1,16),(BOOM,30))))
        # her heels, close to us
        q=lerp(60,0,sm(C1,C1+9,t));G=P_(c,9.);[(limb(c,G,[(x-14,380+q,74),(x-2,600+q,62),(x+6,850+q,46)],[(0,1,WHO['nino']['sk'],WHO['nino']['sd'],1.),(.34,1.,WHO['nino']['sk2'],WHO['nino']['sk2s'],1.08),(.30,.42,WHO['nino']['st'],WHO['nino']['sts'],1.14)],None,(26,18)),c.save(),c.translate(x+6,876+q),G.group([(blob([(-78,-40),(-92,30),(-80,84,0),(84,84,0),(96,30),(80,-40),(0,-60)]),'#E0423C')],[(blob([(10,-90,0),(30,0),(20,100,0),(140,100,0),(140,-90,0)]),'#8E2036')]),G.group([(rrect(-90,70,180,24,6),'#F6EFDF')]),c.restore()) for x in(240,520)];ball(c,800,900,80,.3+.0*t,lw=8.)
    elif t<D:
        S,c=surf(lambda c:F(c,rrect(0,0,W,H,0),IK));a=EASE['snap'](clamp((t-C2+2)/6.));e=EASE['snap'](clamp((t-C2-9)/6.))
        p=poly([(-20,-20),(W+20,-20),(W+20,430),(-20,590)]);inside(c,p,lambda:(CU_(c,'#F7A23A','#FFC968',960,300,t),head(c,'nino',dict(at=(960+lerp(-1500,0,a)+1.5*(t-C2),330),s=6.4,yaw=.12,ang=1.,m='shut',eye=1.04,wind=(-1,-.1),fire=2.2*max(0,1-abs(t-C2-18)/3.)),t,5.)))
        q=poly([(-20,612),(W+20,452),(W+20,H+20),(-20,H+20)])
        def g2(): c.save();c.translate(960+lerp(1700,0,e)-1.5*(t-C2),3260);c.scale(4.3,4.3);giant(c,0,0,1.,t,al=(-420,-100),ar=(420,-100),lw=8.,look=(.0,.0),eyes=1.15);c.restore()
        inside(c,q,lambda:(CU_(c,'#3A2468','#55348E',960,840,t+7),g2()));ln(c,[(-20,601),(W+20,441)],20)
    elif t<R1:    # she runs. the pitch is a planet
        d=t-D;ph=d*.42;kz=lerp(1.5,.86,sm(D+4,R1-6,t));gy=880.
        def f(c):
            pitch(c,960,470,t=t*6,curve=46,vx=960-0*d,seed=5);F(c,blob([(-700,800,0),(400,786),(1500,800),(2700,790,0),(2700,1800,0),(-700,1800,0)]),'#27905F');[F(c,poly([(x,800),(x+90,800),(x+30,1500),(x-120,1500)]),'#1F7A52') for x in[((i*260-d*62)%3400)-700 for i in range(14)]]
            dash(c,16,t,520,1050,'#FFF1C4',.8,2,150.);J=runner(ph,860,gy-262,1.12,.34);F(c,ell(880,gy+36,210-60*abs(sin(ph)),18),'#0F3B3C',.55)
            fd=(ph/pi)%1.
            if fd<.4: dust(c,860-60-fd*300,gy+30,fd/.4,6,26,'#BFE3B8',int(ph/pi))
            body(c,'nino',J,t,6.5);bx_=1200+70*sin(ph*2.);ball(c,bx_,gy-30-10*abs(sin(ph*2)),50,d*.35,1.12,0.,6.)
        S,c=surf(f,kz,lerp(900,960,sm(D,R1,t)),lerp(520,560,sm(D,R1,t)),(4*sin(d*1.9),5*abs(sin(ph*1.))),.03*sin(d*.1));dash(c,8,t,120,960,'#FFFFFF',.55,9,260.,0.,(3,7))
    elif t<R2:    # three of them
        ri=lambda k:EASE['pop'](clamp((t-F1-k*3)/9.));run=t>=F2
        def f(c):
            pitch(c,960,430,t=t,curve=60,seed=8,sky='blue');u=clamp((t-F2)/float(R2-F2-2))
            for k,(x,y,s) in enumerate(((560,800,.80),(1390,790,.82))): bingiant(c,(0,2)[k],x,y,s,t,ri(k),1. if ROAR<=t<F2+4 else .2,(.6 if x<900 else -.6))
            # she goes through them like a needle
            P=[(120,980),(420,820),(700,960),(1000,800),(1290,965),(1700,860),(2300,900)]
            Q=spline(P,10.);n=len(Q);i=int(u*(n-1))
            if run:
                j=max(0,i-60);tr=[tuple(q) for q in Q[j:i+1]];len(tr)>3 and F(c,tube(tr[::6]+[tr[-1]],[1,26]),'#FFF1C4',.9)
            mid=lambda:bingiant(c,1,980,935,.96,t,ri(2),1. if ROAR<=t<F2+8 else .3,-.5)
            x,y=Q[i] if run else (150,985);front=not run or not(700<x<1230)
            front and mid()
            if run:
                nx,ny=Q[min(n-1,i+8)];J=runner((t-F2)*.62,x,y-170,.62,.45 if ny<=y else .3);body(c,'nino',J,t,5.);ball(c,x+110+20*sin(t*1.2),y-20,30,t*.5,1.15,0.,5.)
            else: J=runner(-.35,250,790,1.05,-.12,dict(m='shut',yaw=.6,nod=-.25,eye=1.1),.5);body(c,'nino',J,t,6.5);ball(c,470,1010,52,1.,lw=6.);dust(c,420,1030,clamp((t-F1)/12.),7,40,'#BFE3B8')
            front or mid()
        S,c=surf(f,lerp(1.08,1.,sm(F1,F2,t)) if t<F2 else 1.05,960,560,shk(t,((F1+7,16),(F1+10,16),(F1+13,22),(F2+4,14))));run and dash(c,10,t,140,940,'#FFFFFF',.7,4,300.,-.02)
    elif t<R3:    # and a tiger
        u=(min(t,FRZ-6)-H1)/float(FRZ-6-H1);hold=t>=FRZ-6
        def f(c):
            pitch(c,960,330,t=t,curve=50,seed=11,sky='day');x=lerp(1900,620,u**.9);y=lerp(400,450,u)-90*sin(pi*u);dash(c,14,t if not hold else FRZ-6,150,900,'#FFF1C4',.75,6,220.)
            # she slides under
            sx=lerp(300,900,u);G_=904;J=dict(sl=(sx-150,G_-150,24),el=(sx-250,G_-90,19),hl=(sx-330,G_-30,15),sr=(sx-120,G_-132,28),er=(sx-90,G_-40,22),hr=(sx-190,G_-6,18),pl=(sx+10,G_-54,34),kl=(sx+130,G_-120,28),fl=(sx+230,G_-30,19),pr=(sx+20,G_-44,40),kr=(sx+190,G_-60,32),fr=(sx+350,G_-34,23),tl=.1,tr=-.12,sfl=1.1,sfr=1.4,neck=22,head=dict(at=(sx-150,G_-250),s=1.12,yaw=.6,tilt=-.22,nod=-.2,m='grit',ang=.95,wind=(-1.4,.1)))
            F(c,ell(sx,G_+24,420,24),'#0F3B3C',.5);[F(c,poly([(sx-300-i*90,G_+14),(sx-140-i*60,G_-10-26*(i%3)),(sx-120-i*60,G_+20)]),'#BFE3B8') for i in range(6)];body(c,'nino',J,t if not hold else FRZ,7.);ball(c,sx+450,G_-26,54,u*9,1.1,0.,6.);tiger(c,x,y,.98,t if not hold else FRZ-6,-.10+.2*u)
        S,c=surf(f,lerp(1.02,1.16,u)+(.05*sm(FRZ-6,R3,t)),lerp(960,900,u),lerp(540,560,u),shk(t,((H1+3,18),(FRZ-6,14))))
        if FRZ-6<=t<FRZ-4: F(c,rrect(0,0,W,H,0),'#FFF1C4',.5)
    elif t<L1:
        if t<KICK:    # the leg goes back as far as the evening
            u=sm(J1,J1+12,t);ch=sm(J1+14,KICK-4,t);go=EASE['fall'](clamp((t-KICK+5)/5.));ft=2.2*max(0,1-abs(t-FL)/4.)
            def f(c):
                pitch(c,820,640,t=t,curve=80,seed=14,sky='day',stand=True);rays(c,1180,880,int(70*ch),300,t,'#FFF1C4',.75,5);X,Y=760,560;an=lerp(lerp(-.3,-1.10,u)-.20*ch,.5,go);kn_=(X+sin(an)*160,Y+cos(an)*160);a2=an-lerp(.4,1.35,u)*(1-go);fr=(kn_[0]+sin(a2)*170,kn_[1]+cos(a2)*170);vb=ch*3*sin(t*2.7)
                J=dict(pl=(X-14,Y,34),kl=(X+70,Y+150,28),fl=(X+30,Y+318,20),tl=.05,sfl=1.15,pr=(X+14,Y+6,42),kr=(*kn_,34),fr=(*fr,25),tr=-a2*.9 if go>.5 else -a2-.2,sfr=1.5,sl=(X+30+vb,Y-210,24),el=(X+170,Y-230,19),hl=(X+280,Y-300,15),opl=True,sr=(X+76+vb,Y-196,29),er=(X-60,Y-160,22),hr=(X-150,Y-260,18),opr=True,neck=23,head=dict(at=(X+96+vb,Y-318),s=1.16,yaw=.55,tilt=.10,nod=.2,m='shout' if t>=KICK-6 else 'grit',mo=1.,ang=1.,wind=(-1.3-.4*ch,-.3),fire=ft))
                F(c,ell(X+90,Y+366,260,24),'#0F3B3C',.55);body(c,'nino',J,t,7.5);ch>.1 and [c.drawPath(ell(1180,868,70+26*i+18*sin(t*.8+i),70+26*i+18*sin(t*.8+i)),skia.Paint(AntiAlias=True,Color=col('#FFF1C4',ch*(.9-.25*i)),Style=skia.Paint.kStroke_Style,StrokeWidth=7)) for i in range(3)];ball(c,1180+1.6*vb,868,72,.4,lw=8.)
            S,c=surf(f,lerp(1.0,1.26,sm(J1,KICK,t)),lerp(960,1000,u),lerp(560,510,u),(3*ch*sin(t*2.9),3*ch*cos(t*3.3)),-.07*u)
        else:         # and there
            u=(t-KICK)/float(L1-KICK);q=EASE['out'](clamp((t-KICK)/3.));bk=t in(KICK,KICK+1)
            S,c=surf(lambda c:F(c,rrect(0,0,W,H,0),'#FFFDF4' if bk else '#E2483D'));bk or rays(c,1050,560,70,240,t,'#FFC24A',1.,2);c.save();c.translate(*shk(t,((KICK,46),)))
            for i in range(3): v=clamp((t-KICK-i*2)/9.);0<v<1 and c.drawPath(ell(1080,560,200+1000*v,200+1000*v),skia.Paint(AntiAlias=True,Color=col('#FFFDF4' if not bk else IK),Style=skia.Paint.kStroke_Style,StrokeWidth=70*(1-v)+4))
            G=P_(c,16.);x0=lerp(585,650,q);limb(c,G,[(x0-900,760,190),(x0-420,690,170),(x0-60,560,130)],[(0,1,'#F6EFDF','#B9A6B5',1.),(0,.34,'#E8A06A','#A9553F',1.02),(.30,.44,'#F7C93E','#C9812A',1.1)],None,(50,70));c.save();c.translate(x0,520);c.rotate(-8);shoe(c,P_(c,16.),0,0,0,5.4,'#E0423C','#8E2036');c.restore();sq=lerp(1.5,1.05,EASE['pop'](clamp((t-KICK-5)/6.)));bx_=1100+lerp(0,380,clamp((t-KICK-6)/6.)**2);ball(c,bx_,540,250,.5,1/sq,0.,16.);c.restore()
    elif t<M1:    # it leaves
        d=t-L1
        if t<SPACE:
            u=d/float(SPACE-L1)
            def f(c):
                pitch(c,960,lerp(1250,1900,u),t=t,curve=160,seed=17,sky='day',sun=False);[F(c,blob([(x-300,y,0),(x-120,y-60),(x+40,y-84),(x+190,y-40),(x+330,y+6,0),(x+60,y+36),(x-160,y+28)]),'#FFD9A0') for x,y in[((i*517)%2200-100,((i*331+t*64)%1700)-300) for i in range(8)]]
            S,c=surf(f);dash(c,0,t,0,1);[F(c,poly([(x,y),(x+7,y+260),(x-7,y+260)]),'#FFFFFF',.6) for x,y in[((i*263)%1920,((i*431+t*150)%1500)-300) for i in range(16)]];x,y=lerp(560,1040,u),lerp(900,470,EASE['out'](u))+10*sin(t*.9);a=-1.15+.3*u;flame(c,x,y,a,104,t,6.4);ball(c,x,y,100,t*.5,1.1,a,9.,1.)
        elif t<DOWN:
            u=(t-SPACE)/float(DOWN-SPACE);S,c=surf(lambda c:(F(c,rrect(0,0,W,H,0),'#17104A'),F(c,ell(960,1900,1700,1250),'#2A1C70'),stars(c,90,3,t)));moon(c,1240-90*u,400+20*u,250);F(c,ell(420,1660,1500,760),'#2C82C4');inside(c,ell(420,1660,1500,760),lambda:([F(c,ell(420+x_,960+y_,w_,h_),'#2FA36B') for x_,y_,w_,h_ in((-300,60,260,70),(180,10,220,46),(560,110,190,70))],F(c,ell(420,1700,1500,760),'#1C2F6E',.35)));x,y=lerp(-100,2050,u),540-330*sin(pi*(.12+.76*u))+60;a=atan2(-330*pi*.76*cos(pi*(.12+.76*u)),2150);flame(c,x,y,a,56,t,8.);ball(c,x,y,54,t*.5,1.1,a,6.,1.)
        else:
            u=(t-DOWN)/float(M1-DOWN)
            S,c=surf(lambda c:(pitch(c,960,lerp(560,470,u),t=t,curve=70,sky='day'),goal(c,960,620,560,270),giant(c,960,760,.74,t,al=lerpv((-330,-240),(-190,-760),EASE['pop'](u)),ar=lerpv((330,-240),(190,-760),EASE['pop'](u)))),lerp(1.,1.18,u),960,540,(3*sin(t*2.),0))
            r=lerp(330,60,u**.7);x,y=lerp(300,960,u),lerp(-160,300,u);flame(c,x,y,.62,r,t,5.);ball(c,x,y,r*.96,t*.5,1.05,.6,10.,1.)
    elif t<N1:    # he holds it. he doesn't hold it
        if t<CATCH:
            u=(t-M1)/float(CATCH-M1);S,c=surf(lambda c:CU_(c,'#3A2468','#6A44B0',960,520,t));q=EASE['snap'](u);giant(c,960,1700,1.65,t,al=lerpv((-300,-500),(-96,-640),q),ar=lerpv((300,-500),(96,-640),q),ga=0.,eyes=1.2,lw=9.);r=lerp(520,150,u**.6);flame(c,960,lerp(900,610,u),-pi/2,r,t,3.);ball(c,960,lerp(900,610,u),r,t*.6,1.,0.,12.,1.)
        else:
            d=t-CATCH;ps=t>=PUSH;v=sm(PUSH,STOP,t);kz=lerp(1.25,1.0,v)
            def f(c):
                pitch(c,960,430,t=t,curve=54,seed=21,sky='day',vx=960);gx=lerp(1000,1360,v);goal(c,1660,860,300,560)
                for sg in(0,1): y=890+sg*44;F(c,blob([(gx-900*v-90,y-8,0),(gx-30,y-20),(gx+10,y+16),(gx-900*v-60,y+16,0)]),'#5A3328');[F(c,ell(gx-60-i*70*v*1.6,y-14-8*(i%2),30,17),'#7A4A34') for i in range(int(8*v))]
                c.save();c.translate(gx,930);c.rotate(-9);giant(c,0,0,1.02,t,al=(-240,-330),ar=(-190,-420),ga=.4,eyes=1.,look=(-1.,.2),lean=0.,lw=7.);c.restore()
                bx_=gx-330+6*sin(t*3.1);by=560+5*cos(t*2.7);flame(c,bx_,by,0.,92*(1-.55*v),t,5.*(1-.5*v));ball(c,bx_,by,90,t*1.1,1.12,0.,8.,1.);rays(c,bx_+80,by,int(26*(1-v)),110,t,'#FFF1C4',.9,4,1.,420.)
                c.save();c.translate(gx,930);c.rotate(-9);mitt(c,-262,-322,-1.35,.95,1,7.,.5);mitt(c,-226,-440,-1.75,.95,-1,7.,.5);c.restore();ps and dust(c,gx+40,900,(d%9)/9.,8,40,'#C99A6A',d//9)
            S,c=surf(f,kz,lerp(1000,1100,v),lerp(560,580,v),(shk(t,((CATCH,40),))[0]+(1-v)*6*sin(t*2.8),shk(t,((CATCH,40),))[1]+(1-v)*6*cos(t*3.2)));ps and v<.95 and dash(c,int(14*(1-v))+1,t,160,930,'#FFFFFF',.7,8,300.)
            if t<CATCH+2: F(c,rrect(0,0,W,H,0),'#FFFDF4',.75)
    elif t<R4:    # a war of the winds
        u=clamp((t-Q1)/10.);z=t>=Q2
        S,c=surf(lambda c:(pitch(c,960,560,t=t*14,curve=70,sky='night' if not z else 'day',seed=25,sun=z)),1.,960,540,(5*sin(t*2.7),5*cos(t*3.1)))
        R_=random.Random(5)
        for i in range(9):   # things that weren't screwed down
            a=t*.09+i*.7;x=960+cos(a)*(560+i*40);y=300+sin(a*1.3)*230;c.save();c.translate(x,y);c.rotate(t*9+i*50);G=P_(c,5.);k=i%4
            if k==0: G.group([(poly([(-60,30),(0,-30),(60,30)]),'#C25A3E')],[(poly([(0,-30),(60,30),(0,30)]),'#7F2F33')])
            elif k==1: G.group([(rrect(-34,-44,68,88,5),'#8FB3A0')],[(rrect(4,-50,40,100,0),'#4F7A6E')]);[ln(c,[(-24,-30+j*16),(24,-30+j*16)],4) for j in range(5)]
            elif k==2: G.group([(tube([(0,60),(0,-10)],[10,8]),'#7A4A34'),(ell(0,-50,48,44),'#2FA36B')],[(ell(14,-36,44,40),'#0F6B4A')])
            else: G.group([(blob([(-40,-30,0),(40,-30,0),(48,40,0),(0,50),(-48,40,0)]),'#FFFDF4')],[(rrect(6,-40,60,100,0),'#B9A6B5')])
            c.restore()
        cx_=960+34*sin(t*.55)+(8*sin(t*2.3));w0=lerp(240,1.,1-u)
        gust(c,500,lerp(500,cx_-50,u),606,250,t,'#F7A23A','#FFF1C4',1);gust(c,1440,lerp(1440,cx_+50,u),606,250,t+5,'#4FB9DB','#E9FBFF',-1)
        for i in range(12): a=i*pi/6+t*.13;ln(c,[polar((cx_,606),a,120+20*sin(t+i)),polar((cx_,606),a,230+50*sin(t*1.3+i))],10,'#FFFDF4',.9)
        ball(c,cx_,606,92,t*.6,1+.10*sin(t*2.),pi/2,8.,1.)
        head(c,'nino',dict(at=(270+5*sin(t*2.),424),s=3.1,yaw=.95,tilt=.05,ang=1.,m='blow',lid=.15 if (t//4)%5 else .5,wind=(-1.6,-.2),sweat=((t%16)/16.)),t,5.4);c.save();c.translate(1640,1560);giant(c,0,0,1.72,t,al=(-420,-60),ar=(420,-60),eyes=1.1,look=(-1.1,.3),lw=9.);c.restore()
        G=P_(c,12.);G.group([(ell(452,606,52,40),'#D9775A'),(ell(480,606,20,21),IK)],[(ell(446,630,60,24),'#A9553F')]);G.group([(ell(1492,622,54,44),'#1B0F26'),(ell(1464,618,22,23),'#E9FBFF')],ink='#FF7E3D')
        if z: pass
    elif t<W1:
        if t<V1:      # gooooal
            d=t-U1;u=EASE['pop'](clamp(d/8.));S,c=surf(lambda c:(pitch(c,960,640,t=t*3,curve=60,sky='day',seed=30),),1.05,960,540,shk(t,((U1,34),(U2,14))));x,y=1000,520
            bul=lambda X,Y:(X+(120*u*math.exp(-(((X-x)/260.)**2+((Y-y)/200.)**2))*1.0),Y-20*u*math.exp(-(((X-x)/260.)**2+((Y-y)/200.)**2)));N1_=[[bul(300+i*70,140+j*62) for i in range(20)] for j in range(13)]
            for r_ in N1_: c.drawPath(blob(r_,False),skia.Paint(AntiAlias=True,Color=col('#FFFDF4',.85),Style=skia.Paint.kStroke_Style,StrokeWidth=5))
            for i in range(20): c.drawPath(blob([N1_[j][i] for j in range(13)],False),skia.Paint(AntiAlias=True,Color=col('#FFFDF4',.85),Style=skia.Paint.kStroke_Style,StrokeWidth=5))
            ln(c,[(290,1100),(290,130),(1640,130),(1640,1100)],44);ln(c,[(290,1100),(290,130),(1640,130),(1640,1100)],26,'#FFFDF4');ball(c,x+100*u,y-10*u,130,t*.2,1.+.2*(1-u),0.,10.);rays(c,960,520,30,560,t,'#FFF1C4',.8,6);confetti(c,t,70)
            if d<2: F(c,rrect(0,0,W,H,0),'#FFFDF4',.8)
        else:         # who was that?
            d=t-V1;u=sm(V1,BURSTH,t);b_=EASE['pop'](clamp((t-BURSTH)/8.));wd=(-.5-1.1*b_,-.15)
            def f(c):
                pitch(c,960,880,t=t,curve=120,sky='day',seed=33);rays(c,960,420,46,360,t//2,'#FFC968',.7,7);X=960;Y0=1330-0*u;fy=lerp(150,0,sm(V1,V1+24,t))
                J=dict(pl=(X-46,760+fy,46),kl=(X-150,960+fy,46),fl=(X-250,1190+fy,40),tl=pi-.5,fll=-1,sfl=2.3,pr=(X+46,764+fy,50),kr=(X+160,970+fy,52),fr=(X+270,1200+fy,46),tr=.5,sfr=2.7,sl=(X-132,430+fy,34),el=(X-250,560+fy,28),hl=(X-120,640+fy,23),sr=(X+132,432+fy,38),er=(X+258,566+fy,31),hr=(X+124,652+fy,26),al=.2,ar=pi-.2,neck=30,head=dict(at=(X,296+fy),s=1.22,yaw=-.14,nod=-.15,tilt=.0,m='smirk' if t>=TEARK else 'shut',ang=.55,lid=1. if t<BURSTH-3 else .12,wind=wd,eye=1.05,fire=2.4*max(0,1-abs(t-GLEAM)/4.)))
                def cape(c,G): q=[blob([(X-150,420+fy,0),(X+150,420+fy,0),(X+360+60*sin(t*.4),760+fy),(X+560+90*sin(t*.33),1010+fy+40*sin(t*.4),0),(X+240,1040+fy),(X+0,1000+fy),(X-260,1030+fy),(X-520+70*sin(t*.3),960+fy,0),(X-330+40*sin(t*.36),720+fy)])];G.group([(p,'#D9A44E') for p in q],[(blob([(X+80,400+fy,0),(X+300,800+fy),(X+260,1100+fy,0),(X+700,1100+fy,0),(X+700,400+fy,0)]),'#8A5A2E'),(blob([(X-190,420+fy,0),(X-330,760+fy),(X-300,1100+fy,0),(X-230,1100+fy,0),(X-220,760+fy)]),'#8A5A2E')])
                body(c,'opa',J,t,8.5,cape)
                if t<BURSTH+30:   # the cap has seen enough
                    v=clamp((t-BURSTH)/16.);c.save();c.translate(X+30*v+500*v*v,214+fy-900*v+260*v*v);c.rotate(300*v);c.scale(2.4,2.4);G=P_(c,3.6);G.group([(blob([(-40,14,0),(-40,-14),(0,-30),(38,-14),(58,10,0),(20,8),(-10,10)]),'#8C8A72')],[(blob([(6,-40,0),(10,20,0),(70,20,0),(70,-40,0)]),'#56543F')]);c.restore() if v<1 else c.restore()
            S,c=surf(f,lerp(1.22,1.0,u) if t<TEARK else lerp(1.,2.5,EASE['soft'](clamp((t-TEARK)/14.))),960,lerp(700,560,u) if t<TEARK else lerp(560,330,EASE['soft'](clamp((t-TEARK)/14.))),shk(t,((BURSTH,26),)));confetti(c,t,40,7)
            if BURSTH<=t<BURSTH+2: F(c,rrect(0,0,W,H,0),'#FFFDF4',.6)
    else:             # all three
        d=t-X1;ph=d*.40;gy=900
        def f(c):
            pitch(c,1240,500,t=t*5,curve=56,sky='day',seed=40);F(c,blob([(-700,800,0),(400,786),(1500,800),(2700,790,0),(2700,1800,0),(-700,1800,0)]),'#27905F');[F(c,poly([(x,800),(x+90,800),(x+30,1500),(x-120,1500)]),'#1F7A52') for x in[((i*260-d*62)%3400)-700 for i in range(14)]];dash(c,14,t,540,1050,'#FFF1C4',.75,2,150.)
            c.save();c.translate(330,850-26*abs(sin(ph*.8+1)));giant(c,0,0,.98,t,al=(-300+120*sin(ph*.8),-240),ar=(300+120*sin(ph*.8),-240),eyes=1.15,look=(1.,0),lean=.10,lw=7.);c.restore();F(c,ell(330,884,230,20),'#0F3B3C',.5)
            F(c,ell(840,924,200,18),'#0F3B3C',.55);body(c,'opa',runner(ph+1.2,820,gy-290,1.18,.26,dict(m='smirk',ang=.6,yaw=.6,wind=(-1.7,-.1))),t,7.);F(c,ell(1320,950,190,17),'#0F3B3C',.55);body(c,'nino',runner(ph,1300,gy-232,1.0,.34,dict(m='shout',mo=.8,ang=.6)),t,6.5);ball(c,1590+60*sin(ph*2),gy+4-14*abs(sin(ph*2)),46,d*.35,1.12,0.,6.)
        S,c=surf(f,lerp(1.24,.98,sm(X1,X1+30,t)),lerp(1100,980,sm(X1,X1+30,t)),560,(4*sin(d*1.9),4*abs(sin(ph))),-.02);confetti(c,t,36,9)
    bars(c,b);return done(S)
lerpv=lambda a,b,u:(lerp(a[0],b[0],u),lerp(a[1],b[1],u))
