"""licht1.py: "Last light". python3 licht1.py 480 s1:0 ... -> /tmp/fa.jpg; 'all' -> /home/claude/test/licht1.mp4
Somebody's eating the street lamps. She's got one left, on the end of a pole"""
import sys,os;sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),"../park")]
import haare as H
from haare import *
from schluck import *
from stadt import GP,LAMPEN
BR='#FFC24A'
def kr(n,z,cx,cy,f,rot=0.,sh=(0,0),lz=.9,hell=1.,vor=None):
    b=B('l_'+n);cx+=sh[0];cy+=sh[1];a=rad(rot);ca,sa=cos(a)*z,sin(a)*z;M=np.float32([[ca,-sa,960-ca*cx+sa*cy],[sa,ca,540-sa*cx-ca*cy]]);bg=cv2.warpAffine(b,M,(1920,1080),flags=cv2.INTER_CUBIC if z>=1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    if hell!=1.: bg=cv2.convertScaleAbs(bg,alpha=hell)
    def g(c): c.save();c.translate(960,540);c.rotate(rot);c.scale(z,z);c.translate(-cx,-cy);f(c,3.4/z**lz);c.restore();vor and vor(c)
    return bild(g,bg)
def flach(c1,c2,x,y,f,seed=1,n=26,c3=None):
    """when it's serious there's no street any more"""
    def g(c): c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(float(x),float(y)),radius=1300.,colors=[col(c3 or c2),col(c1)])));strahlkranz(c,x,y,c2,n,seed,200);f(c,3.4)
    return bild(g)
def bald(T,L):
    r=L[0][1]
    for a,b in L:
        if T>=a: r=b
    return r
def strahl(G,x,y,v,n=9,r=60,a0=0.,a1=2*pi,cl='#FFF3C4',w=1.6): [G.f(pfad([pol((x,y),a-.03,r+12*v),pol((x,y),a,r*1.5+30*v),pol((x,y),a+.03,r+12*v)]),cl) for a in np.linspace(a0,a1,n+1)[:-1]]
def lampe(c,lw,x,y,s,an,t=0,hut=1,li=(-.62,-.78)):
    """a street lamp. y: the ground"""
    G=Zt(c,lw,li)
    if an>.02: c.drawOval(skia.Rect.MakeLTRB(x-330*s,y-46*s,x+330*s,y+46*s),skia.Paint(AntiAlias=True,Color=col('#FF9A2E',.26*an),BlendMode=skia.BlendMode.kPlus));c.drawOval(skia.Rect.MakeLTRB(x-190*s,y-26*s,x+190*s,y+26*s),skia.Paint(AntiAlias=True,Color=col('#FFC95A',.26*an),BlendMode=skia.BlendMode.kPlus));kegel_licht(c,[(x-40*s,y-560*s),(x+40*s,y-560*s),(x+300*s,y),(x-300*s,y)],'#FF9A2E',.10*an)
    G.form([(glatt([(x-40*s,y,0),(x-30*s,y-26*s),(x-15*s,y-60*s),(x-10*s,y-130*s,0),(x-8*s,y-540*s,0),(x+8*s,y-540*s,0),(x+10*s,y-130*s,0),(x+15*s,y-60*s),(x+30*s,y-26*s),(x+40*s,y,0)]),'#3E4C78','#181C40')]);[G.form([(pfad([(x-w*s,y-v*s),(x+w*s,y-v*s),(x+w*s,y-(v+14)*s),(x-w*s,y-(v+14)*s)]),'#4E5E8C','#1E2450')]) for w,v in((22,128),(17,420))]
    if hut: laterne_(G,x,y-540*s,0,1.35*s,an,t)
    else: G.form([(glatt([(x-34*s,y-538*s,0),(x+34*s,y-538*s,0),(x+24*s,y-560*s,0),(x+10*s,y-552*s),(x-8*s,y-572*s,0),(x-20*s,y-552*s),(x-30*s,y-564*s,0)]),'#4E5E8C','#1E2450')])
def lichtbogen(c,x,y,r,a0,a1,w,t=0,seed=1,cl=('#E8651E','#FFB23A','#FFF6D8')):
    """where the lamp has just been. three colours, no line, an edge like fire"""
    for k,(q,cc) in enumerate(zip((1.,.66,.32),cl)):
        n=18;A_=np.linspace(a0,a1,n);aus=[pol((x,y),a,r+w*q*sin(pi*(i/(n-1.))**.8)) for i,a in enumerate(A_)];inn=[pol((x,y),a,r-w*q*.7*sin(pi*(i/(n-1.))**.8)) for i,a in enumerate(A_)];P=[(p[0]+0.,p[1]+0.) for p in zackig(aus,seed+k+t,(6*q,30*q),(30,70),False)]+inn[::-1];k==0 and schein(c,*pol((x,y),(a0+a1)/2,r),w*3.2,'#FF9A2E',.5);c.drawPath(pfad(P),skia.Paint(AntiAlias=True,Color=col(cc)))
def schweif(c,P,R,t=0,seed=1,cl=('#E8651E','#FFB23A','#FFF6D8')):
    """what the lamp leaves behind when she's riding on it"""
    Q=bogen(P,12);n=len(Q);d=np.gradient(Q,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6;N=np.stack([-d[:,1],d[:,0]],1);r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(R)),R)
    for k,(q,cc) in enumerate(zip((1.,.6,.26),cl)):
        A_=[tuple(p) for p in Q+N*(r*q)[:,None]];B_=[tuple(p) for p in Q-N*(r*q)[:,None]];a=[(p[0],p[1]) for p in zackig(A_,seed+k+t,(4,20*q+4),(36,90),False)];b=[(p[0],p[1]) for p in zackig(B_[::-1],seed+k+t+5,(4,20*q+4),(36,90),False)];c.drawPath(pfad(a+b),skia.Paint(AntiAlias=True,Color=col(cc)))
def brocken(c,x,y,v,n=9,seed=1,s=1.,cl='#4A6CC0',cd='#1A2458',g=1.6):
    """stones. v: how many pictures ago"""
    R=random.Random(seed);G=Zt(c,2.6)
    for i in range(n): a=R.uniform(-2.9,-.25);q=R.uniform(16,38)*s;X=x+q*cos(a)*v;Y=y+q*sin(a)*v+g*s*v*v;k=R.uniform(14,40)*s;w=R.uniform(0,6)+v*R.uniform(-.3,.3);Y<y+60*s and G.form([(pfad([pol((X,Y),w+j*2*pi/5+R.uniform(-.3,.3),k*R.uniform(.7,1.1)) for j in range(5)]),cl,cd)])
def staub(c,x,y,u,s=1.,seed=1,cl='#6A7EC8',cd='#33459A'):
    R=random.Random(seed);G=Zt(c,2.4)
    if u<.97: G.form([(ell(x+(R.uniform(-1,1)*220*u**.6+R.uniform(-30,30))*s,y-R.uniform(0,70)*u**.5*s,R.uniform(26,58)*s*(1-u)**.6),cl,cd) for _ in range(9)])
# ------------------------------------------------------------------ her drawings
HOCKE=dict(hu=(-10,-135),br=(44,-236),ko=(82,-308,16),bl=[(-84,-130),(-70,-40)],br_=[(96,-140),(66,-40)],al=[(-46,-170),(10,-56)],hl='flach',hal=70,ar=[(130,-240),(196,-300)],har=-30,wind=.5,saum=(-96,92,-70))
KAMPF=dict(hu=(-10,-200),br=(40,-326),ko=(70,-412,8),bl=[(-90,-130),(-150,-40)],br_=[(80,-150),(96,-40)],fl=-6,al=[(-20,-240),(60,-230)],hal=0,ar=[(130,-300),(200,-330)],har=-14,wind=.6)
AUS=dict(hu=(-20,-190),br=(-50,-318),ko=(-46,-408,-10),bl=[(-120,-140),(-160,-40)],br_=[(80,-140),(130,-40)],al=[(-150,-360),(-210,-420)],hal=-120,ar=[(-10,-400),(-130,-450)],har=-150,wind=-.2)
SCHLAG=dict(hu=(20,-190),br=(80,-300),ko=(120,-376,18),bl=[(-60,-120),(-140,-40)],br_=[(110,-150),(150,-40)],al=[(150,-240),(230,-250)],hal=0,ar=[(180,-320),(270,-300)],har=0,wind=1.)
HOCH_=dict(ko=(10,-486,-16),al=[(30,-420),(96,-500)],hal=-60,ar=[(110,-430),(130,-540)],har=-80,wind=.2)
RUTSCH=dict(hu=(-30,-150),br=(46,-246),ko=(88,-318,12),bl=[(-130,-130),(-210,-40)],br_=[(90,-140),(150,-40)],al=[(86,-160),(70,-50)],hl='flach',hal=60,ar=[(-60,-300),(-150,-320)],har=170,wind=-.6)
FLUG=dict(hu=(0,-300),br=(-70,-360),ko=(-116,-430,-30),bl=[(110,-300),(200,-250)],br_=[(116,-250),(216,-180)],fl=-50,fr=-40,al=[(20,-430),(110,-480)],hl='offen',hal=-30,ar=[(30,-390),(130,-400)],hr='offen',har=-10,wind=-.8,saum=(-60,130,-280))
SURF=dict(hu=(-6,-190),br=(26,-318),ko=(48,-406,6),bl=[(-96,-130),(-110,-42)],br_=[(86,-130),(92,-42)],al=[(-130,-350),(-216,-410)],hl='offen',hal=-150,ar=[(140,-330),(220,-370)],hr='offen',har=-20,wind=1.)
KNIE=dict(hu=(-30,-130),br=(14,-256),ko=(40,-340,12),bl=[(20,-44),(-100,-44)],fl=70,br_=[(84,-150),(70,-40)],al=[(30,-170),(120,-170)],hl='flach',hal=-6,ar=[(110,-210),(190,-196)],hr='flach',har=-6,saum=(-110,80,-60))
RM=[dict(hu=(0,-250),br=(56,-368),ko=(96,-448,12),bl=[(-76,-200),(-180,-180)],fl=70,br_=[(96,-226),(176,-130)],fr=-24,al=[(120,-320),(170,-390)],hal=-60,ar=[(-20,-290),(-90,-260)],har=160,wind=1.),
 dict(hu=(0,-200),br=(44,-312),ko=(78,-388,18),bl=[(-30,-140),(-120,-130)],fl=66,br_=[(66,-130),(56,-40)],fr=0,al=[(80,-240),(150,-260)],hal=-20,ar=[(30,-240),(20,-170)],har=90,wind=.8),
 dict(hu=(10,-262),br=(50,-390),ko=(76,-478,4),bl=[(90,-220),(90,-120)],fl=10,br_=[(-24,-150),(-90,-54)],fr=44,al=[(-30,-320),(-60,-240)],hal=100,ar=[(130,-340),(190,-380)],har=-40,wind=.9)]
def tm(D,**k): E=dict(D);E.update(bl=D['br_'],br_=D['bl'],fl=D['fr'],fr=D['fl'],al=D['ar'],ar=D['al'],hal=D['har'],har=D['hal']);E.update(k);return E
RM+=[tm(RM[0],ko=(100,-440,16)),tm(RM[1],ko=(74,-394,12)),tm(RM[2],ko=(80,-474,8))]
def renn(c,x,y,s,i,g='wut',lw=3.4,t=0,**k): D=RM[i%6];hx,hy=D['ar'][-1];mila(c,x,y-(40*s if i%3==0 else 0),s,D,g,lw,t=t,st=((hx-190,hy+70),(hx+300,hy-150)),**k)
def held(c,x,y,s,D,g,lw,st=None,**k): mila(c,x,y,s,D,g,lw,st=st,**k)
KY=1090
# ------------------------------------------------------------------ 1 they go out
def s1(T):
    t=two(T)
    def f(c,lw):
        for i,(X,u) in reversed(list(enumerate(LAMPEN))):
            j=len(LAMPEN)-1-i;a=26+j*8;an=1. if T<a else (.0 if T>=a+3 or (T-a)%2 else .5);x,y=GP(X,1190,u);lampe(c,lw*max(.35,u),x,y,1.18*u,an,t);x2,y2=GP(X-2*(X-1120)*.0+0,1190,u)
            if a<=T<a+4: strahl(Zt(c,lw),x,y-640*u,T-a,7,60*u)
        if T>=80: G=Zt(c,lw);k=lin(80,84,t);x,y=GP(300,820,.16);[auge_s(G,x+d,y,11,6*k,'boes',0,sg) for d,sg in((-15,1),(15,-1))]
    return kr('gasse',.90,1130,650,f)
# ------------------------------------------------------------------ 2 to 4 her
def s2(T):
    t=two(T);AU=8;h=0 if T>=AU else (AU-T)*150
    def f(c,lw):
        G=Zt(c,lw);mila(c,1700,1150-h,3.7,{**HOCKE,'hu':(-10,-135-20*math.exp(-(T-AU)*.3)*(T>=AU))},lw=lw,st=((230,20),(196,-900)),an=0.,t=t)
        if T>=AU: v=T-AU;v<12 and staub(c,1700,1150,v/12.+.05,2.1,2);[G.f(pfad([(1700+d*(1+v*.11),1140-abs(d)*.0),(1700+d*(1.5+v*.13),1100-60*v*.4),(1700+d*(1.2+v*.13),1146)]),'#8FA6FF') for d in(-420,-300,320,440)] if v<8 else None
    return kr('kai',1.25,1790,770,f,rot=-5,sh=ruck(T,AU,18,.35) if T>=AU else (0,0))
def s3(T):
    t=two(T);AN=8;an=0. if T<AN else min(1.,.5+(T-AN)*.12)
    def f(c,lw):
        G=Zt(c,lw);G.form([(schlauch([(960,1300),(960,760)],30),STAB,STABD)]);laterne_(G,960,760,0,4.2,an,t)
        if AN<=T<AN+8: strahl(G,960,540,T-AN,14,330)
        arm=[(300,1300),(560,1150),(900,1010)];G.form([(schlauch(arm,[110,100,86]),MA,MAD)]);handschuh(G,900,1010,-14,'faust',4.2)
    return kr('kai',1.5,2300,480,lambda c,lw:None,vor=lambda c:f(c,4.),hell=.75)
def s4(T):
    t=two(T);z=1.+.0*T;g=bald(T,[(0,'ruhig'),(30,'ruhig')]);w=.55+.25*sin(T*.18)
    def f(c,lw): mila(c,3420,1420,1.75,dict(ko=(16,-484,0 if T<26 else -12),wind=w,ar=[(80,-330),(110,-270)],har=-10),g,lw,st=((126,60),(126,-640)),an=1.,t=t,px=.2 if T<26 else .8,py=0. if T<26 else -.9)
    return kr('kai',1.0,3440,600,f,rot=4)
# ------------------------------------------------------------------ 5 she's got a job
def s5(T):
    t=two(T);HE,AN,AU,BI=16,34,62,86;an=0. if T<AN else (1. if (T-AN)>3 or T%2 else .5);auf=lin(AU,AU+6,t);X=1560
    def f(c,lw):
        G=Zt(c,lw)
        if T>=AN: schluck(c,X+330,KY+6,1.0,{**S0,'bau':None,'mund':S0['mund'] if T>=AU+10 else None},lw,t=t,an=0.,zu=1-auf,rand=(6,'#5A48A0'),li=(.5,-.86)) if T>=AN+14 else schluck(c,X+330,KY+6,1.0,{**S0,'bau':None,'mund':None,'aug':[]},lw,t=t,an=0.,rand=(5,'#3E3278'))
        lampe(c,lw,X,KY-30,1.05,an,t);k=EA['soft'](lin(HE,AN-4,t));D={**D0} if T<HE else ({**HOCH_} if T<AN+12 else D0);st=((92,-20),(92,-560)) if T<HE else (((96,-300),(150,-800)) if T<AN+12 else ((92,-20),(92,-560)));mila(c,X-300+40*k,KY,.95,D,bald(T,[(0,'ruhig'),(AN+6,'weich')]),lw,st=st,t=t,px=.8,py=-.9 if T<AN+30 else -.2)
        if AN<=T<AN+10: strahl(G,X,KY-690,T-AN,12,110)
    return kr('kai',1.02,X+30,650,f,hell=.72 if T<AN else 1.)
def s6(T):
    t=two(T);AU=14;auf=lin(6,14,t);g='weich' if T<AU+4 else 'staun'
    def f(c,lw): G=Zt(c,lw,(.7,-.7));[auge_s(G,1240+d,300,120,70*auf,'boes',0,sg) for d,sg in((-170,1),(210,-1))] if auf>0 else None;mila(c,840,1720,2.5,dict(ko=(16,-484,-3 if T<AU+4 else 6)),g,lw,li=(.7,-.7),t=t,px=.7 if T<AU+4 else .9,py=0. if T<AU+4 else -.95,schatten_=0)
    return kr('kai',1.6,1900,420,lambda c,lw:None,hell=.8,vor=lambda c:f(c,4.4))
def s7(T):
    t=two(T);ZU=26;o=EA['rein'](lin(8,20,t));v=T-ZU
    def f(c,lw):
        k=1. if T<ZU else 0.;D={**S1,'aug':[(-130,-660-40*o,84,40),(136,-660-40*o,84,40)]};q=lambda y,a:y+(a*(o if T<ZU else 0.));D['mund']=([(-270,-470-60*o),(-120,-450-110*o),(0,-440-130*o),(130,-450-110*o),(276,-470-60*o)],[(-270,-470-60*o),(-230,-400+130*o),(-120,-360+230*o),(0,-350+270*o),(130,-360+230*o),(236,-400+130*o),(276,-470-60*o)]) if T<ZU else S0_ZU;D['zahn']=((10,30+50*o),(9,28+44*o));D['hinten']=[];schluck(c,960,1230,1.5,D,lw,t=t,an=0. if T<ZU else 1.,schatten_=0)
        if T<ZU: c.save();c.translate(960,1240-90*o);c.scale(1.2,1.2);lampe(c,lw,0,300,.9,1.,t);c.restore()
        if ZU<=T<ZU+8: G=Zt(c,lw);strahl(G,960,640,v,16,420)
    return flach('#0A0C2A','#2E2A7C',960,560,f,T//4 if T<ZU else 9) if T<ZU else kr('kai',1.2,1900,480,lambda c,lw:None,hell=.45,vor=lambda c:f(c,3.6),sh=ruck(T,ZU,16,.4))
S0_ZU=([(-190,-470),(-80,-446),(0,-440),(90,-446),(196,-474)],[(-190,-470),(-90,-412),(0,-400),(96,-412),(196,-474)])
def s8(T):
    t=two(T);FU,ZR=8,26;an=lin(FU,FU+12,T);X=1560;h=EA['pop'](lin(4,18,t))
    def f(c,lw):
        lampe(c,lw,X,KY-30,1.05,0.,t,hut=0);schluck(c,X+330,KY+6,.92+.12*h,S0,lw,t=t,an=an);q_=math.exp(-max(0,T-ZR)*.3)*cos(max(0,T-ZR)*.8);D=D0 if T<ZR else {**KAMPF,'hu':(-10,-200+16*q_),'br':(40+14*q_,-326+20*q_),'ko':(70+20*q_,-412+28*q_,8+6*q_)};st=((92,-20),(92,-560)) if T<ZR else ((60,-250+12*q_),(440,-440+50*q_));mila(c,X-290-(0 if T<ZR else 110),KY,.95,D,'staun' if T<ZR else 'wut',lw,st=st,t=t,px=.9,py=-.8)
        if FU<=T<FU+8: strahl(Zt(c,lw),X+330,KY-230,T-FU,10,170)
    return kr('kai',1.0,X+40,640,f,hell=.72)
# ------------------------------------------------------------------ 9, 10 it says something
def s9(T):
    t=two(T);o=EA['hau'](lin(4,12,t));z=(t//2)%2
    def f(c,lw): c.save();c.translate(8*sin(T*2.4),6*cos(T*2.1));D={**S1,'mund':(S1['mund'][0],[(p[0],lerp(p[1]*.55-240,p[1]+10*z,o)) for p in S1['mund'][1]])};schluck(c,960,1330,1.62,D,lw,t=t,an=0.,schatten_=0);[c.drawPath(pfad([pol((960,860),a,560+60*z),pol((960,860),a-.012,1500),pol((960,860),a+.012,1500)]),skia.Paint(AntiAlias=True,Color=col('#C9D4FF',.8))) for a in np.linspace(.1+.05*z,2*pi,17)] if T>8 else None;c.restore()
    return flach('#0A0C2A','#4A2E9C',960,760,f,3+T//4,30,'#7A4AD0')
def s10(T):
    t=two(T);w=1.+.2*sin(T*1.1)
    def f(c,lw): mila(c,860,1500,1.95,{**KAMPF,'wind':w,'al':[(60,-300),(150,-380)],'hl':'offen','hal':-50},'zu' if T<16 else 'wut',lw,li=(.6,-.8),t=t+T%2,st=((60,-250),(-180,-560)),schatten_=0);R=random.Random(T//2);[c.drawPath(pfad([(x,y),(x-R.uniform(300,700),y+R.uniform(-20,20)),(x,y+R.uniform(3,8))]),skia.Paint(AntiAlias=True,Color=col('#C9D4FF',.85))) for x,y in((R.uniform(300,2200),R.uniform(0,1080)) for _ in range(16))]
    return kr('kai',1.3,1300,560,lambda c,lw:None,hell=.6,vor=lambda c:f(c,4.),sh=(4*sin(T*2.3),0))
# ------------------------------------------------------------------ 11 to 15 they don't agree
def s11(T):
    t=two(T);SW=12;TR=16;X=1500;v=T-SW;g='wut'
    def f(c,lw):
        k=0 if T<TR else 1;sx=X+430+(0 if T<TR else 70+46*math.exp(-(T-TR)*.25)*sin((T-TR)*.7)-70*math.exp(-(T-TR)*.6));D=dict(S0) if T<TR else {**S0,'vorn':[([(-226,-450),(-330,-560),(-250,-700)],[66,66,58],'offen',-60,1.2,1)],'mund':S1['mund'] and ([(-150,-430),(-70,-440),(10,-444),(100,-440),(170,-436)],[(-150,-430),(-120,-340),(10,-300),(130,-340),(170,-436)])};schluck(c,sx,KY+6,1.0,D,lw,t=t,g='boes' if T<TR else 'rund')
        if T<SW: mila(c,X-250,KY,.95,AUS,g,lw,st=((60,-430),(-420,-560)),t=t)
        else: q_=math.exp(-v*.32)*cos(v*.75);mila(c,X-190+34*q_,KY,.95,{**SCHLAG,'br':(80+26*q_,-300+14*q_),'ko':(120+34*q_,-376+20*q_,18+10*q_),'wind':1.-.35*(1-q_)},g,lw,st=((60,-290+16*q_),(560+30*q_,-270+40*q_)),t=t)
        if SW<=T<SW+12: q=1-v/12.;lichtbogen(c,X-120,KY-290,470,-2.75+1.0*(1-q),.02,86*q+8,t)
        if TR<=T<TR+9: strahl(Zt(c,lw),X+330,KY-330,T-TR,13,90)
    return kr('kai',1.02,X+90,640,f,hell=.75,sh=ruck(T,TR,18,.35) if T>=TR else (0,0),rot=0 if T<SW else -2.)
def s12(T):
    t=two(T);u=EA['rein'](lin(2,18,T));s=lerp(.7,5.4,u)
    def f(c,lw):
        schluck(c,1120,1180,1.05,{**S1,'hinten':[S1['hinten'][0]],'vorn':[]},lw,t=t,schatten_=0);G=Zt(c,lw*1.4,(-.5,-.86),.30,(9,RI));x,y=lerp(1390,960,u),lerp(520,560,u);G.form([(schlauch([(1430,560),((1430+x)/2+60,(560+y)/2-30),(x,y)],[80,80+40*u,46*s]),SK,SKD)]);c.save();c.translate(x,y);c.scale(s,s);g=Zt(c,lw*1.4/s,(-.5,-.86),.30,(6/s**.5,RI));g.form([(glatt([(-78,-50),(-30,-80),(40,-78),(84,-44),(88,24),(54,70),(-30,76),(-80,40)]),SK,SKD)]);[g.form([(glatt([(u_-24,-46,0),(u_-20,-66),(u_+16,-66),(u_+22,-44),(u_+22,18),(u_+10,36),(u_-14,36),(u_-24,18)]),'#33285E',SKD)]) for u_ in(-52,-4,44)];g.form([(glatt([(-70,34),(-20,22),(38,34),(44,58),(0,72),(-60,66)]),'#33285E',SKD)]);c.restore()
    return flach('#0A0C2A','#4A2E9C',1100,520,f,T//3,28,'#6A3EC0') if T<20 else np.full((1080,1920,3),hx('#130E2A'),np.uint8)
def s13(T):
    t=two(T);IM=6;X=1700;u=EA['raus'](lin(0,22,T));x=lerp(X-560,X+420,u)
    def f(c,lw):
        k=T-IM;D={**S0,'vorn':[([(-226,-450),(-330,-300),(-300,-60)],[66,72,66],'faust',90,1.5,1)],'rum':[(p[0]-60*((-p[1])/700.),p[1]*.94)+tuple(p[2:]) for p in S0['rum']]};schluck(c,X,KY-20,1.12,D,lw,t=t);T>=IM and brocken(c,X-340,KY+20,k,14,3,1.3)
        T>=IM and k<14 and staub(c,X-340,KY+30,k/14.+.05,1.5,4);mila(c,x,KY+70,.95,{**RUTSCH,'wind':1.,'ar':[(-60,-240),(-170,-230)],'har':180},'wut',lw,st=((60,-250),(-430,-190)),t=t);T<18 and [c.drawPath(pfad([(x-160,KY+40-d),(x-700,KY+44-d),(x-160,KY+48-d)]),skia.Paint(AntiAlias=True,Color=col('#FFE9A8',.9))) for d in(20,120,250,330)]
    return kr('kai',.98,X-40,650,f,hell=.75,rot=5,sh=ruck(T,IM,30,.28) if T>=IM else (0,0))
def s14(T):
    t=two(T);IM=8;X=2100
    def f(c,lw):
        if T<IM: v=T/8.;D={**S0,'vorn':[([(-226,-450),(-420+500*v,-560),(-520+900*v,-300-100*sin(pi*v))],[66,68,60],'offen',-30+120*v,1.35,1)]};schluck(c,X-240,KY,1.12,D,lw,t=t,fl=0);mila(c,X+240,KY,.95,AUS,'staun',lw,fl=1,st=((60,-430),(-420,-560)),t=t)
        else:
            v=T-IM;x=X+240+v*74;y=KY-120-60*sin(v*.3);schluck(c,X-240,KY,1.12,{**S0,'vorn':[([(-226,-450),(0,-560),(300,-420)],[66,68,60],'offen',10,1.35,1)]},lw,t=t);c.save();c.translate(x,y-240);c.rotate(26*v*.5);c.translate(0,260);mila(c,0,0,.95,FLUG,'angst',lw,fl=1,t=t,schatten_=0);c.restore();c.save();c.translate(x-60,y-420-v*14);c.rotate(-40*v);stab(Zt(c,lw),(-200,0),(220,0),1.,t);c.restore()
            [c.drawPath(pfad([(x-120,y-300+d),(x-160-v*90,y-296+d),(x-120,y-290+d)]),skia.Paint(AntiAlias=True,Color=col('#C9D4FF',.9))) for d in(0,90,190)];v<9 and strahl(Zt(c,lw),X+210,KY-330,v,12,100)
    return kr('kai',.92,X+150,640,f,hell=.75,rot=-4,sh=ruck(T,IM,22,.35) if T>=IM else (0,0))
def s15(T):
    t=two(T);LA_,HA=6,22;x=2900 if T>=LA_ else 2900;u=EA['raus'](lin(LA_,HA,T));x=lerp(2560,2960,u) if T>=LA_ else 2300+T*44;y=KY if T>=LA_ else KY-240+T*40
    def f(c,lw):
        if T<LA_: c.save();c.translate(x,y-240);c.rotate(40*T);c.translate(0,260);mila(c,0,0,.95,FLUG,'angst',lw,fl=1,t=t,schatten_=0);c.restore()
        else:
            mila(c,x,y,1.05,{**RUTSCH,'wind':-1.*(1-u)+.1,'ko':(88,-318,12 if T<30 else -4)},'zu' if T<HA else 'wut',lw,fl=1,t=t);T<HA+4 and staub(c,x-150,y+16,lin(LA_,HA+4,T)+.02,1.1,5);[c.drawPath(pfad([(x-90-d,y+4),(x-340*(1-u)-160-d,y+7),(x-90-d,y+11)]),skia.Paint(AntiAlias=True,Color=col('#FFE9A8',.9*(1-u)))) for d in(0,60)]
            fx=lerp(3300,3000,1.);v=lin(24,34,T);T>=24 and stab(Zt(c,lw),(x-250,y-900+900*v-330*(v>=1)*0),(x-250,y-1400+900*v),1.,t);T==34 or T==35
    return kr('kai',1.12,2900,700,f,hell=.75,sh=ruck(T,LA_,10,.3) if T>=LA_ else (0,0))
# ------------------------------------------------------------------ 16 to 18 after it
def s16(T):
    t=two(T);cx=700+T*27.;sx=cx+300+min(200,T*3);mx=cx-640+min(240,T*4)
    def f(c,lw):
        for i in range(8):
            X=900+i*560
            if abs(X-cx)>1400: continue
            weg=X<sx+260;lampe(c,lw,X,KY-46,1.05,0. if weg else 1.,t,hut=0 if weg else 1);d=sx+260-X
            if 0<=d<27*7: strahl(Zt(c,lw),X,KY-640,int(d/27),11,100)
        nah=min([abs(sx+300-(900+i*560)) for i in range(8)]);D=lauf_s((t//3));
        if nah<130: D={**D,'vorn':[([(90,-330),(240,-520),(330,-640)],[62,58,44],'offen',-50,1.15,1)]}
        schluck(c,sx,KY+30,1.0,D,lw,t=t,an=min(1.,.6+T*.004));renn(c,mx,KY+70,.95,t//2,bald(T,[(0,'wut'),(40,'wut'),(76,'wut')]),lw,t)
        G=Zt(c,lw);[c.drawPath(pfad([(cx+900-((T*61+k*430)%2100),y),(cx+1240-((T*61+k*430)%2100),y+3),(cx+900-((T*61+k*430)%2100),y+7)]),skia.Paint(AntiAlias=True,Color=col('#8FA6FF',.7))) for k,y in enumerate((300,520,980,1180,760))]
    def vor(c):                                                    # what's near goes past, and it's black
        for k in range(3): x=2300-((T*74+k*1500)%4500);c.drawPath(pfad([(x,-20),(x+90,-20),(x+110,1100),(x-20,1100)]),skia.Paint(AntiAlias=True,Color=col('#06071A')));c.drawPath(pfad([(x+90,-20),(x+97,-20),(x+117,1100),(x+110,1100)]),skia.Paint(AntiAlias=True,Color=col('#2C4390')))
    return kr('kai',.90,cx,690,f,hell=.85,rot=-2.5,vor=vor)
def s17(T):
    t=two(T);HO,AB=8,16
    def f(c,lw):
        G=Zt(c,lw)
        if T<HO: mila(c,900,1560,1.8,{**AUS},'wut',lw,st=((60,-460),(-240,-820)),t=t,schatten_=0)
        elif T<AB: v=T-HO;mila(c,900,1560-120*sin(pi*v/8.),1.8,{**SCHLAG,'ar':[(150,-280),(200,-180)],'har':60},'wut',lw,st=((-60,-120),(420,-60)),t=t,schatten_=0)
        else: v=T-AB;y=960-5*v;schweif(c,[(-400,y+110),(200,y+80),(700,y+30),(1150,y-10)],[130,96,60,26],t);G=Zt(c,lw);stab(G,(560,y),(1330,y-46),1.,t,1.7);mila(c,960,y,1.45,SURF,'wut',lw,t=t,schatten_=0);v<8 and strahl(G,1350,y-60,v,14,170)
    return kr('kai',1.3,2700,560,lambda c,lw:None,hell=.7,vor=lambda c:f(c,3.8),rot=-6 if T>=AB else 0,sh=(T*30 if T>=AB else 0,0))
def s18(T):
    t=two(T);u=T/84.;U=.17*math.exp(2.5*u**1.15);X=lerp(250,1010,u**1.3)+240*sin(T*.075)*(1-u);sx,sy=GP(X,1190,U);um=.12*math.exp(2.35*u**1.2);Xm=lerp(1250,2350,u)+200*sin(T*.075-.5)*(1-u);mx,my=GP(Xm,1190,um)
    def f(c,lw):
        for i,(X_,q) in reversed(list(enumerate(LAMPEN))):
            weg=q<U;x,y=GP(X_,1190,q);lampe(c,lw*max(.35,q),x,y,1.18*q,0. if weg else 1.,t,hut=int(not weg)) if q>=U else lampe(c,lw*max(.35,q),x,y,1.18*q,0.,t,hut=0)
        k=um*1.25;schweif(c,[GP(Xm-160,1150,um*.5),GP(Xm-90,1150,um*.72),(mx,my-40*k)],[10*k,46*k,70*k],t);c.save();c.translate(mx,my-30*k);c.scale(k,k);c.rotate(10*cos(T*.075));mila(c,0,0,1.,{**SURF,'wind':.0},'wut',lw/k,t=t,schatten_=0);laterne_(Zt(c,lw/k),30,-10,100,1.4,1.,t);c.restore()
        s=U*1.35;z=(t//3)%2;D={**S1,'rum':[(p[0]*(1.04 if z else .97),p[1]*(.94 if z else 1.03))+tuple(p[2:]) for p in S1['rum']],'bau':None,'hinten':[([(-280,-420),(-440,-300 if z else -420),(-420,-60 if z else -200)],[74,72,60],'stuetz' if z else 'offen',90 if z else 60,1.5,1),([(290,-420),(450,-420 if z else -300),(430,-200 if z else -60)],[74,72,60],'offen' if z else 'stuetz',120 if z else 90,1.5,-1)]};schluck(c,sx,sy-(40*s if z else 0),s,D,lw*max(.5,min(1.6,s)),t=t,an=0.)
    if T>=84: return np.full((1080,1920,3),hx('#3A0F2E'),np.uint8)
    return kr('gasse',.95,lerp(1130,1050,u),lerp(650,680,u),f,rot=6*sin(T*.075),hell=.85)
# ------------------------------------------------------------------ 19 to 22 down there
def s19(T):
    t=two(T);RE,AN=14,34;X,Y=1180,640
    def f(c,lw):
        G=Zt(c,lw)
        if T<RE:
            v=EA['rein'](lin(0,RE,T));x,y,s=lerp(1900,X,v),lerp(900,Y+260,v)-160*sin(pi*v),lerp(.95,.46,v);schluck(c,x,y,s,lauf_s(1),lw,fl=1,t=t,schatten_=0)
        elif T<RE+12: v=T-RE;c.save();q=skia.Path();q.addCircle(X,Y,388);c.clipPath(q,skia.ClipOp.kIntersect,True);schein(c,X,Y+40,330*(1-v/12.),'#FF8A2A',.6);c.restore();v<8 and strahl(G,X,Y,v,14,420,cl='#6C90E0');brocken(c,X,Y+300,v,8,5,1.,'#6CC4D0','#184A62')
        if T>=AN:
            fl_=.55+.45*(sin(T*.9)>-.2)*(T%7!=3);mila(c,1500,1250,1.25,dict(ko=(16,-484,-4),wind=.12*sin(T*.15)),lw=lw,fl=1,hinten=1,st=((92,-20),(92,-600)),an=fl_,t=t,li=(.5,-.86))
    return kr('rohr',1.0,1230,680,f,hell=.8,sh=ruck(T,RE,16,.35) if RE<=T else (0,0))
def s20(T):
    t=two(T);g=bald(T,[(0,'angst'),(20,'zu'),(26,'wut')]);fl_=.75+.25*(sin(T*1.3)>0)
    def f(c,lw): mila(c,820,1700,2.45,dict(ko=(16,-484+(8 if 20<=T<26 else 0),0)),g,lw,li=(.7,-.6),t=t,px=.9,py=.0,st=((190,100),(190,-640)),an=fl_,schatten_=0)
    return kr('rohr',1.7,420,560,lambda c,lw:None,hell=.65,vor=lambda c:f(c,4.4))
def s21(T):
    t=two(T);u=T/96.;s=lerp(1.75,.74,u**.8);y=lerp(1330,980,u**.8);q=(t//4)%2;au=[(300,420,30,60),(1880,360,26,70),(620,250,20,54),(1560,240,18,64),(1100,560,16,80)]
    def f(c,lw):
        G=Zt(c,lw)
        for x,yy,g,a in au:
            k=lin(a-44,a-40,t)*(1-lin(a,a+3,t))
            if k>0: [auge_s(G,x+d*g/24.,yy,g,g*.5*k,'boes',0,sg) for d,sg in((-34,1),(34,-1))]
        lx=1100+92*s;kegel_licht(c,[(lx-30*s,y-590*s),(lx+30*s,y-590*s),(1500+300*s,1300),(700-300*s,1300)],'#FF9A2E',.12);schein(c,1100,y-300*s,900*s,'#FF9A2E',.22);w=5 if q else -5;mila(c,1100+w*s,y-(8*s if q else 0),s,dict(bl=[(-34,-130),(-46,-40 if q else -70)],br_=[(34,-130),(40,-70 if q else -40)],ko=(16,-484,w*.4),wind=0.),lw=lw,hinten=1,st=((92,-20),(92,-600)),an=.86+.14*sin(T*.7),t=t,li=(.4,-.9))
    return kr('tunnel',.95,1100,640,f,hell=.62)
def s22(T):
    t=two(T);u=EA['raus'](lin(0,22,T));x=lerp(1500,1010,u)
    def f(c,lw):
        G=Zt(c,lw);stiefel(G,640,900,0,5.4);G.form([(schlauch([(640,200),(636,700)],[150,130]),MAF,'#141836')]);birne(G,x,1010,90-u*760,3.3,1.);T>=22 and T<30 and strahl(G,900,980,T-22,7,60,-2.4,-.6)
    return kr('tunnel',1.9,1400,980,lambda c,lw:None,hell=.7,vor=lambda c:f(c,4.6))
HAUFEN=[(random.Random(i*7+1).uniform(-1,1),random.Random(i*7+2).uniform(0,1),random.Random(i*7+3).uniform(-80,80),random.Random(i*7+4).uniform(.8,1.3)) for i in range(34)]
def haufen(c,lw,an=1.,t=0,x=1300,y=1050,aus=0):
    G=Zt(c,lw);L=sorted([(x+a*560,y-22+b*70-(1-abs(a))*30,w,s) for a,b,w,s in HAUFEN],key=lambda q:q[1])
    for i,(X,Y,w,s) in enumerate(L): birne(G,X,Y,w,s*1.35,an if (i*5)%34>=aus else 0.)
def s23(T):
    t=two(T);sch=lin(0,8,T);h=6*sin(T*.09)
    def f(c,lw): schein(c,1300,960,900,'#FF8A2A',.5);D={**S2,'rum':[(p[0],p[1]*(1+.012*sin(T*.09)))+tuple(p[2:]) for p in S2['rum']]};haufen(c,lw,1.,t,1300,1000);schluck(c,1240,1070,1.05,D,lw,t=t,g='muede',an=.5);klein(c,1560,1110,.95,t,'rund',0.,.6)
    def vor(c): G=Zt(c,5,(.9,-.3),.2,None,'#04040C');c.save();c.translate(330+T*.0,1330);c.scale(3.2,3.2);g=Zt(c,1.6,(.9,-.4),.92,(3,'#FF9A2E',(.8,-.5)));g.form([(glatt([(-120,60,0),(-104,-120),(-66,-196),(-10,-240,0),(50,-196),(78,-120),(84,-40),(110,40),(120,60,0)]),'#1C1438','#0A0818')]);c.restore()
    return kr('nest',.92,1240,690,f,vor=vor)
def s24(T):
    t=two(T);HA,LE,FR=22,40,52;v=EA['soft'](lin(HA,LE,t))-EA['soft'](lin(FR+6,FR+20,t));an=lin(LE,LE+6,T)
    def f(c,lw):
        G=Zt(c,lw,(-.5,-.86),.26,(9,RI));klein(c,900,960,3.7,t,'trau' if T<LE else 'rund',0.,1. if T<LE else 0.,lw,mund='wein' if T<LE else ('o' if T<FR else 'froh'),px=0) if 0 else klein(c,900,960,3.7,t,'trau' if T<LE else 'rund',0.,1. if T<LE else 0.,lw,mund='wein' if T<LE else ('o' if T<FR else 'froh'))
        bx,by=lerp(2100,1290,v),lerp(560,800,v)
        if v>0: G=Zt(c,lw,(-.5,-.86),.26,(12,RI));arm_s(G,[(2300,200),(1900,420),(bx+130,by-70)],[170,150,120],'offen',160,2.3,-1)
        if T>=HA: birne(Zt(c,lw),*( (bx,by+30) if T<LE else (1240,900)),14,3.6,.3+.7*an)
    return kr('nest',1.5,1300,860,lambda c,lw:None,hell=.7+.3*an if T>=LE else .7,vor=lambda c:f(c,4.4))
def s25(T):
    t=two(T);g=bald(T,[(0,'wut'),(16,'staun'),(32,'weich')]);v=EA['soft'](lin(28,46,t))
    def f(c,lw): mila(c,800,1700,2.35,{**KAMPF,'hu':(0,-250),'br':(6,-390),'ko':(16,-484,0 if T<32 else 7),'wind':0.,'ar':[(130,lerp(-360,-300,v)),(200,lerp(-440,-280,v))],'har':-40},g,lw,li=(.75,-.5),st=((lerp(150,196,v),lerp(-300,0,v)),(lerp(330,236,v),lerp(-760,-560,v))),t=t,px=.9,py=.5,schatten_=0)
    return kr('nest',1.6,560,640,lambda c,lw:None,hell=.75,vor=lambda c:f(c,4.4))
# ------------------------------------------------------------------ 26, 27 and then it's dark
def s26(T):
    t=two(T);RO=8;o=EA['hau'](lin(RO,RO+8,t));z=(t//2)%2
    def f(c,lw):
        haufen(c,lw,1.,t,1300,1000);klein(c,1720,1130,.95,t,'rund',0.,1.)
        if T<RO: schluck(c,1240,1070,1.05,S2,lw,t=t,g='rund',an=.5)
        else: D={**S1,'mund':(S1['mund'][0],[(p[0],lerp(p[1]*.55-240,p[1]+8*z,o)) for p in S1['mund'][1]]),'hinten':[S1['hinten'][0],([(290,-460),(470,-380),(560,-160)],[74,72,60],'stuetz',90,1.4,-1)]};schluck(c,1380,1110,.98,D,lw,t=t,an=0.)
        mila(c,560,1180,1.05,D0 if T<RO+3 else {**RUTSCH,'al':[(-80,-300),(-130,-380)],'hl':'offen','hal':-110,'wind':-.8},'staun' if T<RO+3 else 'angst',lw,st=((92,-20),(92,-560)) if T<RO+3 else ((60,-270),(-400,-370)),t=t,px=.9)
    return kr('nest',.90,1180,700,f,sh=(5*sin(T*2.4),4*cos(T*2.1)) if T>=RO+2 else (0,0))
def s27(T):
    t=two(T);aus=int(lin(6,44,T)*34);D_=lin(6,46,T);g='boes' if T<30 else 'trau'
    def f(c,lw):
        haufen(c,lw,1.,t,1300,1000,aus);mi_=S1['mund'] if T<14 else (S0['mund'] if T<30 else ([(-110,-430),(-40,-446),(10,-450),(70,-446),(130,-430)],[(-110,-430),(-40,-430),(10,-434),(70,-430),(130,-430)]));D={**(S1 if T<30 else S0),'mund':mi_,'bau':None,'hinten':[],'vorn':[] if T<30 else [([(-226,-450),(-330,-300),(-250,-120)],[66,68,60],'stuetz',90,1.15,1),([(230,-450),(350,-300),(300,-120)],[66,68,60],'stuetz',90,1.15,-1)]};schluck(c,1380,1110,.98,D,lw,t=t,an=0.,g=g);klein(c,1720,1130,.95,t,'rund' if T<30 else 'trau',0.,1.2,mund='wein')
    return kr('nest',1.05,1440,760,f,hell=1.-.68*D_)
# ------------------------------------------------------------------ 28 to 30 her last one
def s28(T):
    t=two(T);KN,AB,GE=10,30,50;v=EA['soft'](lin(GE,GE+14,t));an=1.
    def f(c,lw):
        haufen(c,lw,0.,t,1300,1000,34);schluck(c,1700,1110,.98,{**S0,'bau':None,'hinten':[],'mund':None,'vorn':[([(-226,-450),(-330,-300),(-300,-130)],[66,68,60],'stuetz',90,1.15,1)]},lw,t=t,an=0.,g='trau' if T<GE else 'rund');klein(c,1240+10*v,1170,1.05,t,'trau' if T<GE else 'rund',0.,1. if T<GE else 0.,mund='wein' if T<GE else 'o');x=820;G=Zt(c,lw)
        if T<AB: mila(c,x,1190,1.05,D0 if T<KN else {**KNIE,'ar':[(110,-260),(130,-330)],'har':-80},'weich',lw,st=((92,-20),(92,-560)) if T<KN else ((130,-20),(130,-440)),an=an,t=t,px=.9,py=.5,li=(.5,-.86))
        else:
            mila(c,x,1190,1.05,{**KNIE,'ar':[(110,-210+20*(1-v)),(150+50*v,-196)]},'weich',lw,t=t,px=.9,py=.5,li=(.5,-.86));laterne_(G,x+1.05*(196+50*v),1190-1.05*206,0,1.05,1.,t);c.save();c.translate(x-190,1200);c.rotate(-8);G.form([(schlauch([(0,0),(0,-470)],7),STAB,STABD)]);c.restore()
    return kr('nest',1.05,1180,790,f,hell=.45+.12*v)
def s29(T):
    t=two(T);NI,ZU=16,40;v=EA['pop'](lin(NI-8,NI,t));g=bald(T,[(0,'rund'),(ZU,'zu')])
    def f(c,lw):
        G=Zt(c,lw);klein(c,960,1000,3.9,t,g,0.,0.,lw,mund='o' if T<NI else 'froh',arme=[[(-56,-50),(-60,-30),(-14,-22)],[(56,-50),(60,-30),(14,-22)]] if T>=NI else [[(-56,-50),(-70,-60),(-40,-80)],[(56,-50),(70,-60),(40,-80)]]);laterne_(G,960,lerp(700,990,v) if T<NI else 990,0,2.6,1.,t);T>=NI and [G.form([(schlauch([(960+sg*200,870),(960+sg*176,930),(960+sg*84,926)],[44,40,36]),SK,SKD)],lw=2.4,rand=(6,'#FFB23A',(-sg*.8,-.3))) for sg in(-1,1)]
        T<NI-4 and [handschuh(G,960+sg*150,lerp(720,1010,v),0 if sg<0 else 180,'flach',3.4,sg) for sg in(-1,1)]
    return kr('nest',1.5,1300,860,lambda c,lw:None,hell=.55,vor=lambda c:f(c,4.4))
def s30(T):
    t=two(T);AUF,PU,SP=6,22,36;p=lin(PU,SP-2,T);z=(t//2)%2
    def f(c,lw):
        D={**S0,'hinten':[],'vorn':[],'aug':[(-90,-540,62,40),(100,-540,62,40)],'rum':[(q[0]*(1+.30*p*(1 if -480<q[1]<-250 else 0)),q[1]) +tuple(q[2:]) for q in S0['rum']],'mund':([(-90,-410),(-30,-396),(10,-392),(60,-396),(110,-412)],[(-90,-410),(-30,-388),(10,-384),(60,-388),(110,-412)]) if T<PU else (([(-30+6*z,-400),(0,-416),(10,-418),(24,-416),(54+6*z,-400)],[(-30+6*z,-400),(0,-384),(10,-382),(24,-384),(54+6*z,-400)])),'bau':S0['bau']};schluck(c,960+(4*sin(T*2.2)*p),1300,1.75,D,lw,t=t,an=.35+.65*p,g='rund' if T>=AUF else 'trau',schatten_=0)
    return kr('nest',1.5,1200,560,lambda c,lw:None,hell=.6,vor=lambda c:f(c,4.))
def s31(T):
    t=two(T);AN=4;n=T-AN
    def f(c,lw):
        G=Zt(c,lw);haufen(c,lw,0.,t,1300,1000,34);D={**S1,'hinten':[],'aug':[(-120,-650,64,20),(126,-650,64,20)]} if T<50 else {**S0,'hinten':[],'bau':None};schluck(c,1760,1110,.98,D,lw,t=t,an=lerp(1.,.1,lin(8,44,T)),g='muede');klein(c,2060,1160,.9,t,'zu',0.,0.,mund='froh');laterne_(G,2060,1158,0,.62,1.,t);x=760;k=lin(16,46,T);T<34 and mila(c,x,1190,1.05,{**KNIE,'al':[(60,-330),(120,-400)],'hl':'offen','hal':-60,'ar':[(90,-300),(150,-360)],'hr':'offen','har':-50},'staun',lw,t=t)
        R=random.Random(4)
        for i in range(60):
            a=AN+i*.62;v=(T-a);X0,Y0=1700,1110-330;L=R.uniform(20,34);zx=x+R.uniform(-330,380);zy=1180-R.uniform(0,1)*300*max(0,1-abs(zx-x)/420.)*1.0
            if v<0: continue
            u=min(1.,v/14.);bx=lerp(X0,zx,u);by=lerp(Y0,zy,u)-R.uniform(200,460)*sin(pi*u);birne(G,bx,by,(1-u)*v*50+R.uniform(-90,90),1.35,1.)
        if T>=48: h=EA['pop'](lin(48,54,t));c.save();c.translate(x+20,1190-250);kopf_m(Zt(c,lw,(.5,-.86)),0,-60*h+60,-6,'zu' if T<58 else 'froh',s=1.05,t=t);birne(Zt(c,lw),6,-60*h+60-140,14,1.35,1.);c.restore();[birne(G,x+q*52-60,1190-190+(q%2)*24,q*37,1.35,1.) for q in range(-3,6)]
    return kr('nest',.94,1330,760,f,hell=.8)
# ------------------------------------------------------------------ 32 to 34 lights
def s32(T):
    t=two(T);R=random.Random(9)
    def f(c,lw):
        for i in range(90):
            x,y=R.uniform(60,2540),R.uniform(560,1230);k=(y-560)/670.;a=6+i*.62
            if T>=a: r=(6+16*k)*(1.6 if T-a<4 else 1.);schein(c,x,y,r*5.5,'#FF9A2E',.55);c.drawCircle(x,y,r*.7,skia.Paint(AntiAlias=True,Color=col('#FFF0C0')))
    return kr('dach',.86,1300,680,f)
def s33(T):
    t=two(T);DR,AN,BL,WI=0,34,50,70;an=0. if T<AN else (1. if T>AN+4 or T%2 else .4);X=2500
    def f(c,lw):
        G=Zt(c,lw);lampe(c,lw,X,KY-30,1.05,an,t,hut=0 if T<AN-8 else 1);schluck(c,X+330,KY+6,1.0,{**S0,'bau':None,'mund':([(-120,-420),(-50,-400),(10,-396),(80,-400),(140,-424)],[(-120,-420),(-50,-380),(10,-372),(80,-380),(140,-424)]),'vorn':[([(-226,-450),(-340,-540),(-300,-640)],[66,62,52],'offen',-60,1.1,1)] if T<AN+6 else S0['vorn']},lw,t=t,an=0.,g='rund' if T<BL else 'muede')
        w=8*sin(T*.9) if T<AN else 0;SI=dict(hu=(0,-60),br=(-14,-190),ko=(-22,-280,-6),bl=[(60,-50),(76,40)],br_=[(80,-40),(100,50)],al=[(20,-240),(70,-300)],hl='faust',hal=-60,ar=[(80,-220),(140+w,-270)],har=-40,saum=(-60,90,10));mila(c,X+150,KY-560,.80,SI if T<AN+6 else {**SI,'ar':[(60,-130),(70,-60)],'har':80,'al':[(-60,-130),(-70,-60)],'hal':100},'ruhig' if T<AN+8 else 'froh',lw,fl=1,t=t,schatten_=0,px=.5,py=-.2)
        klein(c,X-280,KY+30,1.05,t,'rund' if T<BL else 'froh' if 0 else 'rund',0.,0.,mund='froh');laterne_(G,X-280,KY+26,0,.72,1.,t);AN<=T<AN+9 and strahl(G,X,KY-690,T-AN,12,110)
    return kr('kai',1.02,X+30,640,f,hell=.72 if T<AN else 1.)
def s34(T):
    t=two(T);IM=14;v=EA['rein'](lin(4,IM,t));k=T-IM
    def f(c,lw):
        G=Zt(c,lw,(-.5,-.86),.26,(12,RI));x1,x2=lerp(500,846,v),lerp(1720,1190,v);arm_s(G,[(2400,1000),(2000,760),(x2+150,580)],[180,170,150],'faust',180,3.2,-1);G2=Zt(c,lw);G2.form([(schlauch([(-300,900),(200,760),(x1-60,590)],[110,100,84]),MA,MAD)]);handschuh(G2,x1,590,-8,'faust',3.6);IM<=T<IM+10 and strahl(G2,1030,580,k,15,170)
    if T>=52: return np.zeros((1080,1920,3),np.uint8)
    return kr('kai',1.5,2500,420,lambda c,lw:None,vor=lambda c:f(c,4.4),sh=ruck(T,IM,12,.4) if T>=IM else (0,0))
SZ=[(s1,100),(s2,30),(s3,26),(s4,46),(s5,92),(s6,34),(s7,44),(s8,46),(s9,40),(s10,30),(s11,36),(s12,24),(s13,34),(s14,22),(s15,48),(s16,112),(s17,34),(s18,86),(s19,72),(s20,38),(s21,96),(s22,34),(s23,84),(s24,80),(s25,54),(s26,36),(s27,58),(s28,80),(s29,70),(s30,38),(s31,72),(s32,72),(s33,92),(s34,68)]
def setz(): H.SZ=SZ;H.AB=np.concatenate([[0],np.cumsum([n for _,n in SZ])]).astype(int);H.N=int(H.AB[-1])
setz()
if __name__=='__main__': H.main('licht1',os.path.abspath(__file__))
