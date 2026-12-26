"""licht.py: "The light on the stairs". python3 licht.py 480 1:0 1:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/licht.mp4
She has to go up. But the light goes out by itself. So they wake up, so she presses the button, so they're things again. But one of them was already at the box.
So she runs from button to button. So they get nearer every time. But things roll down stairs. So she's rid of them, but the last button is broken.
So they catch up with her, at the door of whoever ordered it"""
from haus import *
from wagen import tempo
def U(f,a,b,t): return EASE[f](lin(a,b,t))
SM=.80                                                           # how big she is on the landings
FRM=dict(lid=2.5,px=3,py=3,ang=2,brow=2,pr=2,eye=2,head=.8,tilt=.8,yaw=1.2,nod=1.,hl=-1.3,hr=-1.3)
class Spiel:
    """eyes first, then the head, the hands last. The scarf and the hair come after everybody else"""
    def __init__(s,K,x=0.,y=FY,sc=SM,face=1,**base):
        B={**M0,**base};fz=lambda d:{k:(float(v) if isinstance(v,int) and not isinstance(v,bool) and k not in('dl','dr','bl','br') else tuple(float(z) for z in v) if isinstance(v,(tuple,list)) and v and not isinstance(v[0],(tuple,list)) else v) for k,v in {**B,**d}.items()}
        w=lambda p:(lambda t:fz(p(t))) if callable(p) else fz(p);s.T=Ch(*[(k[0],w(k[1]))+tuple(k[2:]) for k in K]);cl=lambda v:v if callable(v) else (lambda t:v);s.x,s.y,s.f=cl(x),cl(y),cl(face);s.sc=sc;s.C={}
    def at(s,t):
        if t in s.C: return s.C[t]
        q=dict(s.T(t));S_={}
        for k,d in FRM.items():
            if k in q and q[k] is not None: S_.setdefault(d,s.T(t+d));q[k]=S_[d].get(k,q[k])
        b=sin(2*pi*t/46.);q['chest']=(q['chest'][0],q['chest'][1]-2.*b);q['head']=(q['head'][0],q['head'][1]-2.6*b);p=s.C.get(t-1);hx,hy=s.x(t)+q['chest'][0]*s.f(t)*s.sc,s.y(t)+q['chest'][1]*s.sc
        if p is None: q['_p'],q['_s'],q['_v']=(hx,hy),(-46.,96.),(0.,0.)
        else:
            vx,vy=(hx-p['_p'][0])*s.f(t),hy-p['_p'][1];tx,ty=max(-190.,min(120.,-46-vx*7)),max(-150.,min(130.,96-abs(vx)*6-vy*5));ax,ay=p['_s'];ux,uy=p['_v'];ux=ux*.68+(tx-ax)*.20;uy=uy*.68+(ty-ay)*.20;q['_p'],q['_s'],q['_v']=(hx,hy),(ax+ux,ay+uy),(ux,uy);q['haar']=q.get('haar',0.)+max(-.6,min(1.2,abs(vx)*.03+vy*.05))
        w=6*sin(t*.7)*min(1.,abs(q['_v'][0])*.2+.25);q['schal']=(q['_s'][0],q['_s'][1]+w);s.C[t]=q;return q
    def draw(s,c,t,L=1.,rand=None,r=(-6.,4.),over=None,**k):
        for j in range(max(0,t-12),t): s.at(j)
        q={**s.at(t),**k};q={a:b for a,b in q.items() if a[0]!='_'};c.save();c.translate(float(s.x(t)),float(s.y(t)));c.scale(float(s.sc*s.f(t)),float(s.sc));o=maed(c,q,4.6,t,L,rand if rand or L>.5 else WARM,r,over);c.restore();return o
def geh(t,v,per=22.,lift=46.,hoch=11.,D0=None,vor=0.,**k):
    """her walk: long steps, she's late. v: how far per picture"""
    ph=t/per;D=v*per*.5/SM if D0 is None else D0
    def f(p):
        p%=1.
        if p<.5: u=p*2;return (D*(.5-u),0.,-.42*max(0.,1-u*6)+.34*max(0.,(u-.8)/.2))
        u=(p-.5)*2;return (-D*.5+D*(u*u*(3-2*u)),-lift*sin(pi*u**.8),.6*sin(pi*min(1,u*1.5))*(u<.66)-.46*sm(.6,1.,u))
    a,b=f(ph),f(ph+.5);y=hoch*cos(4*pi*(ph-.02));s=sin(2*pi*ph);return {**dict(pel=(vor*.3,-198.+y),chest=(vor*.8+2*s,-314.+y*1.2),head=(vor+6+5*sin(4*pi*(ph-.1)),-396.+y*.7),tilt=vor*.002+.05*sin(4*pi*(ph-.1)),fl=(a[0]-6,a[1],a[2]),fr=(b[0]+6,b[1],b[2]),hl=(-20.+64*s,-214.-18*abs(s)),hr=(20.-64*s,-214.-18*abs(s)),bl=1,br=1),**k}
KELLNER=dict(hr=(128.,-376.),kr='flach',ar=-1.45,br=1,box=(142.,-404.,-.04))      # like a waiter, on one hand
UMARM=dict(hl=(58.,-236.),hr=(84.,-262.),kl='flach',kr='flach',al=.3,ar=-1.9,bl=1,br=-1,box=(50.,-282.,-1.25))
def steig(u,**k):
    """up the stairs. u: how many steps she has done. a foot that stands on a step stays there"""
    X=lambda i:TR+(i+.5)*ST[0];Y=lambda i:FY-(i+1)*ST[1] if i>=0 else FY;x,y=TR+u*ST[0],FY-(u+.2)*ST[1]
    def f(j):
        v=(u-j)/2;n=math.floor(v)*2+j;p=v-math.floor(v)
        if p<.5: X_,Y_,a=X(n),Y(n),0.
        else: w=(p-.5)*2;e=w*w*(3-2*w);X_,Y_,a=lerp(X(n),X(n+2),e),lerp(Y(n),Y(n+2),e)-46*sin(pi*w**.8),.35*sin(pi*w)
        return ((X_-x)/SM,(Y_-y)/SM,a)
    a,b=f(0),f(1);w=sin(u*pi);return (x,y),{**dict(pel=(-6.,-186.-8*abs(w)),chest=(26.,-298.-10*abs(w)),head=(44.,-378.-8*abs(w)),tilt=.12,fl=a,fr=b,hl=(30.+60*w,-240.),bl=1),**k}
def duft(c,P,t,n=3,a=.5,cl='#FFD9A0'):
    """the smell. it goes where it's wanted"""
    G=Pic(c);Q=spline(P,14.)
    for j in range(n): R_=[(x+0*j,y+(10+5*j)*sin(i*.35-t*.24+j*2.1)*min(1,i*.12)) for i,(x,y) in enumerate(Q)];G.line(R_,9.-2*j,cl,(.1,.1),a=a*(1-.25*j))
def zeig(c,k,x,y,s,t,L,f=1,rot_=0.,**q):
    c.save();c.translate(x,y);rot_ and c.rotate(rot_);c.scale(s*f,s);WE[k](c,q,4.6,t,L,KALT if L<.5 else None,(6.*f,4.));c.restore()
def schatt(c,x,y,w,a=.35,cl='#3A1A2E'): Pic(c).fill(poly([(x-w,y-5),(x+w*.8,y-7),(x+w*1.3,y+6),(x-w*.7,y+9)]),cl,a)
HK=(690,800,910)                                                 # the hooks
def dinge(c,t,ohne=(),L=1.):
    """how it all stands about when the light is on. nothing here moves"""
    for k,f in (('schirm',lambda:(schatt(c,556,FY,44),zeig(c,'schirm',556,FY,.84,0,L))),('mantel',lambda:zeig(c,'mantel',HK[0]+14,892,.94,0,L)),('regen',lambda:zeig(c,'regen',HK[2]+10,FY,1.,0,L,dy=-116.)),('wagen',lambda:(schatt(c,1100,FY,120),zeig(c,'wagen',1100,FY+4,.78,0,L))),('pflanze',lambda:(schatt(c,1440,FY,60),zeig(c,'pflanze',1440,FY,.86,0,L)))):
        k in ohne or f()
# ================================================================== 1  it rains (0-118)
def s1(t):
    hoch=U('soft',62,92,t);an=U('out',0,34,t);x=lerp(-420,470,an);nk=5*math.exp(-(t-30)*.16)*cos((t-30)*.6) if t>=30 else 0.
    def go(c):
        c.clear(col('#151B45'));G=Pik(c,4.6);G.ink=TI;c.save();c.translate(0,820*hoch);wolken(G,t);G.fill(ell(300,150-820*.62,96,96),'#E8EEFF',1.,True);G.fill(ell(340,130-820*.62,88,88),'#151B45',1.,True);k=1.+.42*hoch;hausfront(c,t,k,1. if t%97>2 else .6,1200-60*hoch,1010+260*hoch);c.restore()
        if hoch<1:
            c.save();c.translate(0,1300*hoch);G.fill(R4(-100,1006,2200,300),'#241C48',1.,True);G.fill(R4(-100,1006,2200,12),'#4A4080',1.,True);[G.fill(poly([(x0,1030),(x0+w,1030),(x0+w-30,1046),(x0-20,1046)]),'#5E6CB8',.5,True) for x0,w in((120,260),(700,180),(1500,300))]
            c.save();c.translate(x,1044);c.rotate(nk);q=dict(px=.6) if t<40 else dict(yaw=.7,px=.5,py=-.9,tilt=-.30*U('soft',42,54,t),nod=-.6*U('soft',42,54,t),lid=(-.1,-.1),brow=5.) if t>=42 else {};roller(c,0,0,1.02,x/52.,1.,1.,True,t,**q);c.restore()
            t<32 and [G.line([(x-260-70*j,1040),(x-330-90*j,1010-20*(t%3)-12*j)],7.,'#8FB8E8',(.1,.6),hell=True) for j in range(4)];[staub(c,x-150,1050,((t+j*5)%10)/10.,26,j,'#6A78B8','#3A3F80') for j in range(2) if t<30];c.restore()
        regnen(c,t,100,.5)
        if 96<t: G.fill(poly([(0,0),(1920,0),(1920,1080),(0,1080)]),TI,lin(110,118,t),True)
    return board(go,'#151B45')
# ================================================================== 2  the door, the button (0-76)
def s2(t):
    if t<42:
        o=U('pop',4,15,t);gx=lerp(0,1,lin(16,42,t))
        def go(c):
            c.clear(col(TI));G=Pik(c,5.,0.);G.ink=TI;w=440*o;cx=1080;G.fill(poly([(0,0),(1920,0),(1400,150),(760,150)]),'#0E1238',1.,True);G.fill(poly([(0,0),(760,150),(760,800),(0,1080)]),'#0B0E2E',1.,True);G.fill(poly([(1920,0),(1400,150),(1400,800),(1920,1080)]),'#0B0E2E',1.,True);G.fill(R4(760,150,640,650),'#141A4C',1.,True);G.fill(poly([(760,800),(1400,800),(1920,1080),(0,1080)]),'#090B26',1.,True)
            if o>.02:
                p=[(cx-185,230),(cx-185+w*.84,230),(cx-185+w*.84,800),(cx-185,800)];G.fill(poly(p),'#5E8ED8',1.,True);G.clip(poly(p),lambda:(wolken(G,t,('#4A74C0','#7AA4E8','#5E8ED8')),c.save(),c.clipRect(skia.Rect.MakeLTRB(880,230,1300,800)),regnen(c,t,140,.6,.2,'#DCEBFF',900),c.restore()));G.fill(poly([p[3],p[2],(p[2][0]+w*.9+60,1080),(p[3][0]-w*1.1-60,1080)]),'#5E8ED8',.55,True)
                dx=p[1][0];G.group([(poly([(dx,230),(dx+74*o,190),(dx+74*o,860),(dx,800)]),'#6E4056')],rand=False)
                # she, against the light, and her shadow all the way to us
                if o<.75: return
                a=1.;x=cx-40;s=1.02;c.save();c.translate(x,806);m=skia.Matrix();m.setAll(1.35,.42,0,0,-.78,0,0,0,1);c.concat(m);c.scale(s,s);k=skia.Paint();k.setColorFilter(skia.ColorFilters.Blend(col('#0A0D2A'),skia.BlendMode.kSrcIn));c.saveLayer(None,k);maed(c,{**M0,**KELLNER},4.4,t);c.restore();c.restore()
                c.save();c.translate(x,806+6*gx);c.scale(s*(1+.10*gx),s*(1+.10*gx));k=skia.Paint();k.setColorFilter(skia.ColorFilters.Matrix([.16,0,0,0,.02, 0,.16,0,0,.03, 0,0,.22,0,.10, 0,0,0,1,0]));c.saveLayer(None,k);q={**M0,**KELLNER,'yaw':0.,'schal':(-60.+8*sin(t*.5),60.)};maed(c,q,4.4,t);c.restore()
                hd=(4,-404);[Pic(c).fill(ell(4+sg*25,-408,16,(19 if (t%50) not in(30,31) else 2)),'#FFFDF6') for sg in(-1,1)];[Pic(c).fill(ell(4+sg*25+6,-406,5,6),TI) for sg in(-1,1) if t%50 not in(30,31)];c.restore()
        return board(go,TI)
    T=t-42;dr=U('out',2,13,T)*1.;d=1. if T>=15 else 0.;L=1. if T>=17 else 0.                    # a finger as big as she is
    def go(c):
        w=WAND[0];G=Pik(c,8.,L);G.fill(R4(0,0,1920,1080),w[0]);[G.fill(poly([(x,y-90),(x+52,y),(x,y+90),(x-52,y)]),w[1],.55) for i in range(8) for j in range(6) for x,y in((i*270+(135 if j%2 else 0),j*240-40),)]
        L>.5 and G.fill(poly([(600,-60),(1920,-60),(1500,1140),(-100,1140)]),'#FFF0B8',.28);z=1.+.04*sm(0,24,T);c.translate(1240,520);c.scale(z,z);c.translate(-1240,-520);knopf(c,1240,520,L,0.,7.2,d*1.2)
        hx=lerp(-300,1130,dr)-(16 if T>18 else 0)*1.;G=Pik(c,8.,L,WARM if L<.5 else None,(-10.,-6.),tief=.62);y=600
        G.group([(blob([(hx-760,y-60),(hx-420,y-120),(hx-300,y-96),(hx-20,y-70),(hx+34,y-44),(hx+40,y+4),(hx-6,y+34),(hx-300,y+44),(hx-330,y+130),(hx-520,y+220),(hx-900,y+210)]),SK)],[(poly([(hx-1000,y+60),(hx-300,y+26),(hx+60,y+6),(hx+60,y+300),(hx-1000,y+300)]),SD)]);[G.group([(blob([(hx-330+dx,y+20+j*62),(hx-250+dx,y+34+j*62),(hx-236+dx,y+74+j*62),(hx-300+dx,y+96+j*62),(hx-450,y+94+j*62),(hx-470,y+30+j*62)]),SK)],[(poly([(hx-600,y+66+j*62),(hx-200,y+72+j*62),(hx-200,y+130+j*62),(hx-600,y+130+j*62)]),SD)]) for j,dx in((0,0),(1,-22),(2,-60))];G.group([(blob([(hx-34,y-62),(hx+16,y-50),(hx+30,y-26),(hx-14,y-28),(hx-44,y-42)]),'#E8B08A')],lw=5.);G.group([(poly([(hx-1200,y-190),(hx-690,y-160),(hx-660,y+260),(hx-1200,y+320)]),JA)],[(poly([(hx-1300,y+90),(hx-600,y+60),(hx-600,y+400),(hx-1300,y+400)]),JD),(poly([(hx-760,y-200),(hx-600,y-200),(hx-600,y+400),(hx-740,y+400)]),'#F6EBD8')])
        if 15<=T<19: knall(c,1240,520,190,330,12,18.,'#FFF8DC')
    return board(go)
# ================================================================== 3  nothing but things (0-146)
def s3(t):
    v=11.2;x=lambda t:300+v*min(t,112);u0=(x(112)-TR)/ST[0]
    def pose(t): return geh(t,v,24.,**{**KELLNER,'hl':(-18.+52*sin(2*pi*t/24.),-214.),'mouth':'pfeif' if (t//14)%3 else 'smile','px':.5 if t<56 else -.6 if t<72 else .4,'yaw':.6 if not 56<=t<72 else -.3,'lid':(.16,.16) if t%58 not in(40,41,42) else (1.,1.),'box':(142.,-404.+3*sin(4*pi*t/24.),-.04+.03*sin(2*pi*t/24.))})
    A=Spiel([(0,pose)],x=x)
    def go(c):
        X=x(t) if t<112 else TR+(t-112)*8.;cam=(1.34,min(1960,max(716,X+130)),668-90*sm(112,146,t))
        def sie(c):
            if t<112: schatt(c,X,FY,60);A.draw(c,t)
            else: (xx,yy),p=steig((t-112)/7.+u0,**{**KELLNER,'mouth':'pfeif','px':.4,'py':-.3});c.save();c.translate(xx,yy);c.scale(SM,SM);maed(c,{**M0,**p,'schal':(-90.,60.+8*sin(t*.5))},4.6,t);c.restore()
        ort(c,cam,0,1.,[lambda c:dinge(c,t),sie] if not 30<=t<66 else [lambda c:dinge(c,t),sie])
    return board(go)
# ================================================================== 4  from above. she's small (0-64)
def oben_m(c,x,y,s,a,L,t=0):
    """she, seen from above"""
    c.save();c.translate(x,y);c.scale(s*1.6,s*1.6);c.rotate(math.degrees(a));G=Pik(c,3./max(.2,s*1.6),L,None,tief=.45);L<.5 and [G.fill(ell(30,0,r,r),WARM,.16,True) for r in(150,96)];w=10*sin(t*.6);G.group([(ell(-6+w,-34,22,12),'#2B2636'),(ell(-6-w,34,22,12),'#2B2636')]);G.group([(ell(0,0,34,58),JA)],[(ell(-20,0,24,60),JD)]);G.group([(poly([(26,-44),(112,-44),(112,42),(26,42)]),'#F1E4C6')],[(ell(69,0,26,26),'#D9402E')]);G.group([(ell(0,0,40,38),HE)],[(poly([(-60,-8),(60,-8),(60,8),(-60,8)]),'#F6EBD8')]);c.restore()
def s4(t):
    L=1. if t<44 else 0.;u=.42+.0125*min(t,46)
    def go(c):
        S_=Schacht(3.3*640-2.*t,-1,980,.35+.004*t);P=S_.weg(u,.14);Q=S_.weg(u+.02,.14);a=atan2(-(Q[2]-P[2]),Q[0]-P[0])+S_.a;S_.malen(c,L,leute=[(u,lambda c,x,y,s:oben_m(c,x,y,s,a,L,t))])
        if L<.5: x,y=S_.pr(P[0],P[1]+30,P[2]);k=lin(44,52,t);Pic(c).fill(R4(0,0,1920,1080),TI,.30*(1-k))
    return board(go,TI)
# ================================================================== 5  in the dark (0-176)
def augenpaar(c,x,y,s,t,t0,cl=AU,n=2,px=.6,sl=.5,py=0.):
    """somebody opens his eyes"""
    if t<t0: return
    l=1-U('pop',t0,t0+5,t)*.94;l=1. if (t-t0) in(12,13,14) else l;G=Pik(c,4.,0.);[aug(G,x+sg*20*s,y,16*s,12*s,sg*sl if n==2 else 0.,px,py,max(0.,l)) for sg in((-1,1) if n==2 else (0,))]
def s5(t):
    if t<56:                                                     # she stands still
        A=Spiel([(0,lambda t:geh(t,11.,24.,**KELLNER)),(5,dict(KELLNER,pel=(-4.,-200.),chest=(-10.,-314.),head=(-6.,-396.),fl=(-46.,0.,0.),fr=(44.,0.,0.),lid=(-.5,-.5),pr=.7,mouth='o',px=0.,py=-.6,brow=6.),4,'snap'),(20,dict(KELLNER,fl=(-30.,0.,0.),fr=(32.,0.,0.),lid=(.1,.1),px=.2,py=-.9,nod=-.6,mouth='schief',tilt=-.10),7,'soft'),(40,dict(KELLNER,fl=(-30.,0.,0.),fr=(32.,0.,0.),lid=(.3,.3),px=.6,py=0.,mouth='zu'),6,'soft')],x=lambda t:1040+11*min(t,6))
        def go(c):
            ort(c,(1.34+.05*sm(0,56,t),lerp(1010,900,sm(16,56,t)),668),1,0.,[lambda c:dinge(c,t,('mantel',),0.),lambda c:zeig(c,'mantel',HK[0]+14,892,.94,0,0.),lambda c:t>22 and duft(c,[(A.x(t)+70,FY-430*SM),(A.x(t)-20,FY-500*SM),(lerp(A.x(t),860,sm(22,44,t)),FY-420),(lerp(A.x(t),720,sm(26,54,t)),FY-440)],t,2,.35),
                lambda c:(augenpaar(c,HK[0]+14,FY-396,1.,t,24),augenpaar(c,HK[2]+10,FY-300,.8,t,34),augenpaar(c,1110,FY-226,.9,t,40,sl=.8),augenpaar(c,556,FY-60,1.4,t,46,n=1)),lambda c:A.draw(c,t,0.)])
        return board(go)
    if t<98:                                                     # what one hears
        T=t-56
        def go(c):
            G=Pik(c,7.,0.,KALT,(8.,6.));G.fill(R4(0,0,1920,1080),WAND[1][0]);G.fill(R4(0,0,1920,1080),NA,.4,True);G.fill(poly([(520,-20),(1500,-20),(1180,1100),(200,1100)]),'#2E5FA8',.62,True)
            if T<14:                                             # it lets go of the hook
                u=U('soft',3,12,T);G.group([(R4(-20,330,2000,120),'#8A5638')],[(R4(-20,400,2000,60),'#5E3632')]);G.group([(tube([(960,450),(960,560),(1010,620),(1080,590)],[24,24,22,16]),'#F2C23A')]);y=lerp(0,330,EASE['fall'](lin(8,14,T)));w=(1020+34*u,612-30*u+y);G.group([(tube([(w[0]-40,1200+y),(w[0]-30,900+y),(w[0]-10,700+y)],[150,120,96]),'#4E7A5A')],[(poly([(w[0]-300,600+y),(w[0]-60,640+y),(w[0]-90,1300+y),(w[0]-300,1300+y)]),'#2A4A40')]);krallen(G,(w[0],w[1]+44),-pi/2+.25,'#1E2A2A',4.2,3,.36,50.)
            elif T<28:                                           # a wheel that turns by itself
                r=(T-14)*.10;x=960+(T-14)*7;G.fill(R4(0,860,1920,300),'#3A2A44');k=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style);p=ell(x,560,300,300)
                for w,cl in((74,TI),(44,G.f('#C9CFE0'))): k.setStrokeWidth(w);k.setColor(col(cl));c.drawPath(p,k)
                [G.line([(x,560),polar((x,560),r+j*pi/3,290)],15.,'#C9CFE0',(1,1),sm=False) for j in range(6)];G.group([(ell(x,560,62,62),'#C9CFE0')]);k.setStrokeWidth(12);k.setColor(col(KALT));c.drawArc(skia.Rect.MakeXYWH(x-318,242,636,636),180,80,False,k);G.group([(poly([(x-900,-60),(x+800,-60),(x+500,120),(x-600,120)]),'#3F54B0')])
            else:                                                # and somebody breathes in
                u=sm(28,40,T);c.save();c.translate(1180,1500);c.scale(3.5,3.5);mantel(c,dict(m=1.,auf=.25+.75*u,sl=.6,px=-.7,py=.2),4.6,t,0.,KALT);c.restore();duft(c,[(-60,300),(400,420),(800,560),(1150,640)],t*2,3,.75)
        return board(go,NA)
    T=t-98;hd=U('soft',34,46,T);su=T<62                          # it's behind her
    gr=EASE['soft'](lin(0,34,T));n1=dict(pel=(0.,-204.),chest=(-4.,-320.),head=(0.,-402.),fl=(-30.,0.,0.),fr=(32.,0.,0.))
    A=Spiel([(0,dict(n1,**KELLNER,yaw=.3,px=.3,lid=(.2,.2),mouth='zu')),(16,dict(n1,**KELLNER,yaw=.3,px=-.95,lid=(-.2,-.2),pr=.8,mouth='zu',brow=6.),4,'snap'),(34,dict(n1,**KELLNER,yaw=-.75,px=-.9,lid=(-.6,-.6),pr=.6,mouth='wob' if 0 else 'zu',brow=10.,ang=-.3,tilt=-.04),12,'soft'),(50,dict(n1,**{**KELLNER,'hr':(104.,-300.),'box':(112.,-326.,-.02)},yaw=-.75,px=-.9,py=-.4,lid=(-1.,-1.),pr=.42,eye=1.12,mouth='zaehne',brow=14.,ang=-.5,head=(10.,-392.),chest=(8.,-314.)),4,'snap'),(58,dict(n1,**{**KELLNER,'hr':(104.,-300.),'box':(112.,-326.,-.02)},yaw=-.75,px=-.9,py=-.5,lid=(-1.,-1.),pr=.42,eye=1.12,mouth='zaehne',brow=14.,ang=-.5,head=(26.,-390.),chest=(18.,-314.),hl=(150.,-372.),kl='zeig',al=-.2,bl=1),6,'soft')],x=1160)
    def go(c):
        z=1.9+.18*sm(0,60,T);cam=(z,1150+30*sm(50,70,T),FY-300)
        def dahinter(c):
            zeig(c,'mantel',1010-10*gr,FY+44,.94+.36*gr,t,0.,m=1.,auf=.2+.8*sm(44,66,T),hl=(lerp(-150,-190,gr),lerp(-140,-400,gr)),hr=(lerp(150,236,gr),lerp(-140,-392-14*sin(t*.3),gr)),px=.6,py=.5,lean=.10*gr,sl=.7)
        def davor(c): zeig(c,'wagen',870+90*sm(20,60,T),FY+70,.92,t,0.,m=1.,maul=.9*sm(30,58,T),zunge=.8*sm(44,60,T),px=.5,rad=T*.1);zeig(c,'regen',1330-60*sm(24,60,T),FY+60,.9,t,0.,-1,m=1.,mund='o',py=-.5,px=.3,hr=(66.,-170.-30*sm(40,60,T)))
        ort(c,cam,1,0.,[lambda c:dinge(c,t,('mantel','wagen','regen'),0.),dahinter,lambda c:A.draw(c,T,0.),davor],gel=False,druck=1. if T>=74 else 0.)
    return board(go)
# ================================================================== 6  the light is on, and one has a coat round one's neck (0-124)
def fall(t,t0,a0,a1,h=1.3): 
    """falls over, bounces once"""
    if t<t0: return a0
    u=(t-t0)/7.;return lerp(a0,a1,min(1.,u*u)) if u<1 else a1-(a1-a0)*.07*abs(sin((t-t0-7)*.5))*math.exp(-(t-t0-7)*.25)
def s6(t):
    st=dict(pel=(0.,-204.),chest=(0.,-320.),head=(4.,-402.),fl=(-30.,0.,0.),fr=(32.,0.,0.));K_={**KELLNER,'hr':(104.,-300.),'box':(112.,-326.,-.02)};auf=dict(hl=(150.,-372.),kl='zeig',al=-.2,bl=1)
    A=Spiel([(0,dict(st,**K_,**auf,yaw=-.75,px=-.9,py=-.5,lid=(-1.,-1.),pr=.42,eye=1.12,mouth='zaehne',brow=14.,ang=-.5,head=(26.,-390.))),(8,dict(st,**K_,**auf,yaw=-.5,px=-.6,py=0.,lid=(1.,1.),mouth='zaehne',brow=0.,ang=.2,head=(18.,-384.),pel=(0.,-196.)),2,'snap'),(17,dict(st,**K_,**auf,yaw=-.4,px=-.9,lid=(1.,.3),mouth='zu',head=(14.,-392.))),(27,dict(st,**K_,yaw=0.,px=.0,lid=(-.2,-.2),mouth='o',brow=8.,hl=(-60.,-206.)),4,'snap'),(37,dict(st,**K_,yaw=-.6,px=-.7,py=.5,lid=(.1,.1),mouth='schief',brow=4.,nod=.4),6,'soft'),(50,dict(st,**K_,yaw=-.1,px=0.,py=-.8,hl=(-34.,-500.),kl='griff',al=-1.2,bl=-1,lid=(.1,.1),mouth='schief',nod=-.3),7,'soft'),
        (62,dict(st,**K_,yaw=-.7,px=-.8,py=.3,hl=(-130.,-330.),kl='griff',al=-2.8,bl=-1,lid=(.3,.3),mouth='zu',nod=.2),7,'soft'),(76,dict(st,**KELLNER,yaw=-.7,px=-.6,hl=(-60.,-216.),lid=(.4,.4),mouth='smile',head=(-4.,-398.)),7,'soft'),(88,dict(st,**KELLNER,yaw=.5,px=.8,py=-.5,lid=(-.1,-.1),mouth='zu',hl=(-60.,-216.),brow=6.),4,'snap'),(98,dict(st,**KELLNER,yaw=.2,px=.2,py=-.9,lid=(-.6,-.6),pr=.6,mouth='zaehne',hl=(-60.,-216.),brow=12.,ang=-.4,nod=-.5),4,'snap'),(108,dict(st,**KELLNER,pel=(-20.,-186.),chest=(-16.,-300.),head=(-20.,-380.),yaw=.7,px=.9,lid=(-.2,-.2),mouth='zaehne',brow=6.,hl=(-90.,-270.),fl=(-50.,0.,0.),fr=(30.,0.,0.)),5,'pop'),(114,lambda t:geh(t,26.,11.,lift=80.,hoch=20.,D0=150.,vor=40.,**{**UMARM,'yaw':.8,'px':.8,'mouth':'zaehne','lid':(0.,0.),'ang':.5}),2)],x=lambda t:1160.+(27.*(t-114) if t>114 else 0.))
    hut=t<56;abl=U('soft',62,70,t)
    def go(c):
        z=lerp(2.08,1.62,sm(8,40,t));cam=(z,1180+20*sm(80,108,t),lerp(FY-300,668,sm(8,40,t)));sh=(0,14*math.exp(-t*.3)*cos(t*2.))
        def liegt(c):
            schatt(c,556,FY,44);zeig(c,'schirm',556,FY,.84,0,1.);kx=lerp(870,872,0);a=fall(t,0,-12,0);zeig(c,'wagen',930-6*math.exp(-t*.2)*sin(t),FY+4,.78,0,1.,rot_=a);pa=fall(t,2,0,0);zeig(c,'pflanze',1440,FY,.86,0,1.)
            zeig(c,'mantel',1010,FY+4,1.,0,1.,rot_=0) if 0 else None
        def mantel_(c):                                          # it has fallen round her
            if t<66 or 1:
                u=U('fall',62,70,t);y=lerp(FY-6,FY-2,1);sg=1;G=Pik(c,4.6,1.);B,BD='#4E7A5A','#2A4A40'
                if t<62: x,y0=1150,FY-250;q=min(1.,t/6.);yy=lerp(-160,0,q*q);G.group([(blob([(x-74,y0+yy-6),(x-40,y0+yy-34),(x+36,y0+yy-34),(x+72,y0+yy),(x+88,y0+yy+90),(x+96,y0+yy+206,0),(x+30,y0+yy+196,0),(x+20,y0+yy+110),(x-24,y0+yy+110),(x-40,y0+yy+214,0),(x-112,y0+yy+220,0),(x-98,y0+yy+90)]),B)],[(poly([(x-160,y0+yy-60),(x-46,y0+yy-60),(x-60,y0+yy+60),(x-50,y0+yy+260),(x-160,y0+yy+260)]),BD),(poly([(x+20,y0+yy+96),(x+100,y0+yy+130),(x+100,y0+yy+230),(x+26,y0+yy+230)]),BD)]);G.group([(tube([(x+66,y0+yy+2),(x+98,y0+yy-14),(x+120,y0+yy+6+50*(1-q)),(x+130,y0+yy+58)],[18,18,18,20]),B)],[(tube([(x+60,y0+yy+14),(x+96,y0+yy+2),(x+112,y0+yy+22),(x+120,y0+yy+62)],[9,9,9,10]),BD)])   # one sleeve on the box
                else: zeig(c,'mantel',lerp(1110,HK[0]+230,U('soft',62,72,t)),lerp(FY-20,892,U('soft',62,72,t)),.94,0,1.,rot_=-10*(1-U('soft',62,72,t)),ohnehut=1)
        def hut_(c):
            G=Pik(c,4.6,1.);u=U('soft',50,57,t);
            if t<8: x,y,a=1150+10*t,lerp(FY-760,FY-416,min(1.,(t/7.)**2)),20*(1-t/8.)
            elif t<56: x,y,a=1160+(q_['head'][0])*SM,FY+(q_['head'][1]-92)*SM,-9+2*sin(t*.3)*math.exp(-(t-8)*.1)
            elif t<72: h=q_['hl'];x,y,a=1160+(h[0]-30)*SM,FY+(h[1]+8)*SM,-20
            else: x,y,a=HK[0]+230,FY-396,0
            c.save();c.translate(x,y);c.rotate(a);c.scale(.94,.94);G.group([(blob([(-40,-6,0),(-38,-50),(-16,-62),(0,-52),(16,-62),(38,-50),(40,-6,0)]),'#3A3444'),(blob([(-76,-2,0),(-40,-14),(40,-14),(76,-2,0),(30,8),(-30,8)]),'#3A3444')],[(poly([(-60,-24),(60,-24),(60,-12),(-60,-12)]),'#8A2A3E'),(poly([(-90,20),(-90,-80),(-14,-80),(-20,20)]),'#241F2E')]);c.restore()
        for j in range(max(0,t-12),t): A.at(j)
        q_=A.at(t)
        def kl(c):                                               # the small one lies there like something one has dropped
            f=min(1.,t/6.);zeig(c,'regen',1330,FY+lerp(-60,0,f*f),.9,0,1.,-1,dy=6.) if 0 else None;G=Pik(c,4.4,1.);x=1322;y=FY+2;G.group([(blob([(x-86,y,0),(x-70,y-30),(x-20,y-52),(x+30,y-46),(x+70,y-26),(x+92,y,0)]),'#F2C230')],[(poly([(x-100,y+10),(x-90,y-40),(x-20,y-24),(x+10,y+10)]),'#B97A1E')]);G.group([(blob([(x+26,y-2),(x+30,y-36),(x+60,y-44),(x+84,y-22),(x+78,y,0)]),'#1A1530')],rand=False);[G.group([(p,'#D9402E')],[(s_,'#7A1E2E')]) for p,s_ in(stiefel(x-120,y,0.,1,.56),stiefel(x+120,y-12,1.3,1,.56))]
        ort(c,cam,1,1.,[liegt,(lambda c:mantel_(c)) if t>=62 else (lambda c:None),lambda c:A.draw(c,t),(lambda c:mantel_(c)) if t<62 else (lambda c:None),hut_,kl],druck=1. if t<17 else 0.,sh=sh,gel=t>40)
        if t<4: Pic(c).fill(R4(-4000,-4000,9000,9000),'#FFF6D0',.4*(1-t/4.))
    return board(go)
# ================================================================== 7  they get nearer, but things roll down stairs (0-196)
def meute(c,t,x,L=0.,nah=1.,y=FY,ohne=()):
    """all of them, running. x: where the coat is"""
    h=lambda i,per:abs(sin((t+i*3)*pi/per))
    if 'schirm' not in ohne: zeig(c,'schirm',x-330,y,.92*nah,t,L,m=1.,geh=t/11.,hoch=190.,px=.8)
    if 'pflanze' not in ohne: H_=h(1,11.);zeig(c,'pflanze',x-140,y-70*H_,.96*nah,t,L,m=1.,maul=.4+.5*h(2,9.),kopf=(110.+20*sin(t*.4),-250.-30*H_),px=.8,fl=(-30.+30*sin(t*.57),0.,0.),fr=(30.+30*sin(t*.57+2),0.,0.))
    if 'mantel' not in ohne: H_=h(0,14.);zeig(c,'mantel',x,y-54*H_,1.24*nah,t,L,m=1.,auf=.55+.4*sin(t*.5),hl=(-60.+40*sin(t*.45),-440.),hr=(230.,-330.+50*sin(t*.45)),lean=.30,px=.8,sl=.8,hut=(-6.,-10*H_,-.12))
    if 'wagen' not in ohne: H_=h(4,8.);zeig(c,'wagen',x+130,y-34*H_+6,.90*nah,t,L,m=1.,maul=.25+.65*h(3,8.),zunge=.5+.3*sin(t*.5),rad=t*.45,kipp=-9*H_,px=.8)
    if 'regen' not in ohne: p=geh(t,20.,9.,lift=60.,D0=70.);zeig(c,'regen',x+30,y+34,.92*nah,t,L,m=1.,fl=p['fl'],fr=p['fr'],hl=(20.,-150.-20*sin(t*.7)),hr=(90.,-150.+20*sin(t*.7)),dy=-10*h(5,9.),mund='o',px=.6)
def lauf_m(t,**k): return geh(t,30.,10.,lift=84.,hoch=20.,D0=160.,vor=46.,**{**UMARM,'yaw':.8,'px':.8,'mouth':'zaehne','lid':(0.,0.),'ang':.5,**k})
def s7(t):
    if t<56:                                                     # one floor up
        L=1. if t<18 else 0.;x=lambda t:240.+30*t if t<18 else 780.+4.*(t-18) if t<24 else 804.+27.*(t-24)
        A=Spiel([(0,lambda t:lauf_m(t)),(18,dict(UMARM,pel=(-10.,-190.),chest=(-26.,-300.),head=(-30.,-384.),fl=(60.,0.,-.2),fr=(110.,0.,-.2),yaw=.3,px=0.,py=-.8,lid=(-1.,-1.),pr=.5,mouth='o',brow=12.),3,'snap'),(24,lambda t:lauf_m(t,mouth='schrei',lid=(-.6,-.6),pr=.6,brow=8.,yaw=.8,ang=-.4,px=-.9 if t%16<7 else .8),3),(46,dict(pel=(10.,-190.),chest=(40.,-300.),head=(58.,-380.),hr=(150.,-376.),kr='zeig',ar=-.2,br=1,hl=(30.,-250.),kl='flach',box=(10.,-262.,-1.2),fl=(-110.,-40.,.7),fr=(30.,-30.,.2),yaw=.9,px=.9,mouth='schrei',lid=(-.5,-.5),ang=.4),4,'pop')],x=lambda t:min(x(t),1168.),y=lambda t:FY-(70*sin(pi*lin(44,56,t)) if t>=44 else 0))
        def go(c):
            X=min(x(t),1168);cam=(1.36,lerp(X+190,1090,sm(24,50,t)),668)
            def hinter(c):
                if L>.5: dinge(c,t,('mantel','regen','wagen','pflanze','schirm'))
                else: u=lin(18,52,t);X_=lerp(-420,820,u**1.15);meute(c,t,X_,0.)
            ort(c,cam,2,L,[hinter,lambda c:(schatt(c,X,FY,60,.3),A.draw(c,t,L))]);c.resetMatrix();L<.5 and tempo5(c,t)
        return board(go)
    if t<84:                                                     # and down they come
        T=t-56;f=lambda t0,h:min(1.,max(0.,(T-t0)/6.))**2
        A=Spiel([(0,dict(pel=(10.,-196.),chest=(24.,-310.),head=(30.,-392.),hr=(150.,-376.),kr='zeig',ar=-.2,br=1,hl=(30.,-250.),kl='flach',box=(10.,-262.,-1.2),fl=(-30.,0.,0.),fr=(40.,0.,0.),yaw=.7,px=.8,mouth='zaehne',lid=(1.,1.))),(9,dict(UMARM,yaw=-.7,px=-.8,lid=(.1,.1),mouth='o',brow=6.),5,'snap'),(18,dict(UMARM,pel=(0.,-196.),chest=(-4.,-308.),head=(-8.,-386.),yaw=-.6,px=-.6,py=.5,lid=(.35,.35),mouth='schief',brow=2.),6,'soft')],x=1168)
        def go(c):
            cam=(1.36+.05*sm(0,28,T),1090-30*sm(0,28,T),668);sh=(0,18*math.exp(-T*.25)*cos(T*2.2))
            def L_(c):
                zeig(c,'schirm',430,FY,.92,0,1.,rot_=fall(T,1,-30,-86));w=lerp(840,1010,U('out',0,16,T));b=lerp(-60,0,f(0,0));zeig(c,'pflanze',650,FY-6,.96,0,1.,rot_=fall(T,2,8,78))
                G=Pik(c,4.6,1.);x,y=820+90*EASE['out'](lin(0,14,T)),FY+4-150*(1-f(0,0));B,BD='#4E7A5A','#2A4A40';G.group([(blob([(x-190,y,0),(x-150,y-34),(x-60,y-50),(x+40,y-44),(x+120,y-60),(x+176,y-30),(x+210,y,0)]),B),(tube([(x+110,y-40),(x+200,y-26),(x+262,y-12)],[20,18,17]),B)],[(poly([(x-220,y+6),(x-150,y-20),(x+20,y-16),(x+60,y+6)]),BD)])      # it slides right up to her boots
                hx=x+lerp(60,330,U('out',0,20,T));G.group([(blob([(hx-40,FY-8,0),(hx-38,FY-50),(hx-16,FY-60),(hx,FY-52),(hx+16,FY-60),(hx+38,FY-50),(hx+40,FY-8,0)]),'#3A3444'),(blob([(hx-76,FY-4,0),(hx-40,FY-16),(hx+40,FY-16),(hx+76,FY-4,0),(hx+30,FY+6),(hx-30,FY+6)]),'#3A3444')],[(poly([(hx-60,FY-26),(hx+60,FY-26),(hx+60,FY-14),(hx-60,FY-14)]),'#8A2A3E')])
                zeig(c,'wagen',w,FY+4,.90,0,1.,rad=w*.02,rot_=-6*math.exp(-T*.2)*cos(T*.8))
            def kl(c): G=Pik(c,4.4,1.);x,y=760,FY+40;G.group([(blob([(x-86,y,0),(x-70,y-30),(x-20,y-52),(x+30,y-46),(x+70,y-26),(x+92,y,0)]),'#F2C230')],[(poly([(x-100,y+10),(x-90,y-40),(x-20,y-24),(x+10,y+10)]),'#B97A1E')]);[G.group([(p,'#D9402E')],[(s_,'#7A1E2E')]) for p,s_ in(stiefel(x-130,y,0.,1,.56),stiefel(x+130,y-12,1.3,1,.56))]
            ort(c,cam,2,1.,[L_,lambda c:A.draw(c,T),kl],druck=1. if T<9 else 0.,sh=sh)
        return board(go)
    if t<118:                                                    # on the stairs, in the dark
        T=t-84;u=1.+T/3.1;(xx,yy),p=steig(u,**{**UMARM,'bl':1,'yaw':.8,'px':-.9 if T%18<8 else .8,'mouth':'schrei','lid':(-.6,-.6),'pr':.6,'brow':8.,'ang':-.4});p['hl']=UMARM['hl']
        def go(c):
            cam=(1.42,xx-40,yy-220,-.10)
            def alle(c):
                for k,dx,s,f in(('schirm',-7.6,.92,0),('pflanze',-6.,.96,1),('mantel',-4.0+1.1*sm(0,34,T),1.24,2),('regen',-3.1,.9,4),('wagen',-2.6+.8*sm(0,34,T),.86,3)):
                    v=u+dx;x_,y_=TR+v*ST[0],min(FY,FY-(v+.3)*ST[1]);H_=abs(sin((t+f*3)*pi/9.));q=dict(m=1.,px=.7,py=-.4);k=='mantel' and q.update(auf=.6+.4*sin(t*.5),hl=(-40.+40*sin(t*.5),-450.),hr=(240.,-430.+40*sin(t*.5)),lean=.35,sl=.8);k=='wagen' and q.update(maul=.3+.6*H_,zunge=.6,rad=t*.4,kipp=-32.);k=='pflanze' and q.update(maul=.4+.5*H_,kopf=(120.,-300.));k=='schirm' and q.update(geh=t/11.,hoch=190.);k=='regen' and q.update(mund='o',hl=(30.,-190.),hr=(96.,-190.),dy=-16*H_);zeig(c,k,x_,y_-34*H_+(40 if k=='regen' else 0),s,t,0.,**q)
            def sie(c): c.save();c.translate(xx,yy);c.scale(SM,SM);maed(c,{**M0,**p,'schal':(-170.,10.+22*sin(t*.8)),'haar':1.},4.6,t,0.,WARM,(-6.,4.));c.restore()
            ort(c,cam,3,0.,[alle,sie]);c.resetMatrix();tempo5(c,t)
        return board(go)
    T=t-118                                                      # but things roll down stairs
    A=Spiel([(0,dict(pel=(6.,-196.),chest=(16.,-310.),head=(20.,-392.),hr=(150.,-376.),kr='zeig',ar=-.2,br=1,hl=(30.,-250.),kl='flach',box=(10.,-262.,-1.2),yaw=.7,px=.8,mouth='zaehne',lid=(1.,1.))),(8,dict(UMARM,yaw=-.7,px=-.8,lid=(-.3,-.3),mouth='zaehne',brow=8.,ang=-.3),4,'snap'),(26,dict(UMARM,yaw=-.7,px=-.7,py=.6,lid=(-.3,-.3),mouth='o',brow=10.,chest=(-10.,-316.),head=(-16.,-396.)),6,'soft'),(44,dict(UMARM,yaw=-.7,px=-.7,py=.5,lid=(.3,.3),mouth='smile',brow=4.),7,'soft'),(58,dict(KELLNER,yaw=.2,px=.2,lid=(.4,.4),mouth='smile',hl=(30.,-396.),kl='zeig',al=-.2,bl=1,brow=6.),7,'pop')],x=1190,sc=1.)
    def go(c):                                                   # seen from the landing above: the flight comes up from below on the left
        c.clear(col(WAND[4][0]));G=Pik(c,4.6,1.);z=1.06;cam=(z,960,540);dn=lambda i:(1000.-i*88.,700.+i*60.)
        G.fill(R4(0,0,1920,1080),WAND[4][0]);[G.fill(poly([(x,y-30),(x+17,y),(x,y+30),(x-17,y)]),WAND[4][1],.55) for i in range(24) for j in range(8) for x,y in((i*88+(44 if j%2 else 0),j*92-20),)];G.fill(poly([(1100,-40),(1920,-40),(1920,900),(560,900)]),'#FFF0B8',.24)
        P=[(1000,700)];[P.extend([(1000-i*88,760+i*60),(1000-(i+1)*88,760+i*60)]) for i in range(8)];G.group([(poly([(2000,700)]+P+[(-200,1300),(2000,1300)]),'#A8653E')],[(poly([(2000,770),(1040,770),(300,1300),(2000,1300)]),'#6E3A2E')]+[(poly([(1000-(i+1)*88,760+i*60),(1000-i*88,760+i*60),(1000-i*88,772+i*60),(1000-(i+1)*88,772+i*60)]),'#E8B070') for i in range(8)]);G.group([(poly([(1000,700),(2000,700),(2000,730),(1000,730)]),'#E8D4A8')]);G.fill(R4(0,470,1000,10),'#A8865A',.0)
        knopf(c,1400,330,1.,0.,1.35,1. if T<8 else 0.)
        # what rolls: first the pram, then everybody it takes along
        s=max(0.,T-10);g=.0098*s**2.05;rolls=lambda o,v0:(lambda d:(dn(d)[0]-20,dn(d)[1]+(0 if 1 else 0),d))(o+v0*g)
        for k,o,sc,sp,h0 in(('schirm',3.2,.95,46.,0),('pflanze',2.3,1.,38.,8),('mantel',1.2,1.1,0.,0),('wagen',.35,1.0,0.,0)):
            x_,y_,d=rolls(o,1. if k!='wagen' else 1.25)
            if y_>1500: continue
            hp=60*abs(sin(d*pi)) if s>4 else 0.;a=-(d-o)*sp*2.2
            if k=='mantel': G2=Pik(c,4.6,1.);B,BD='#4E7A5A','#2A4A40';c.save();c.translate(x_,y_-20-hp*.6);c.rotate(-34-(d-o)*70);G2.group([(blob([(-110,20,0),(-80,-40),(0,-56),(80,-36),(120,20,0),(0,40)]),B),(tube([(70,-10),(130,-30),(170,10)],[18,17,16]),B)],[(poly([(-130,40),(-90,-10),(10,-4),(30,50)]),BD)]);c.restore();continue
            q=dict(rad=d*3.);c.save();c.translate(x_,y_-hp);c.rotate(-34+a if k!='wagen' else -34+9*sin(d*pi));c.translate(0,60 if a else 0);zeig(c,k,0,0 if not a else 20,sc,0,1.,**(q if k=='wagen' else {}));c.restore()
            if s>4 and hp<14: staub(c,x_,y_,.35,40,int(d),'#F6E3C4','#CDA98C')
        x_,y_,d=rolls(-.4,1.4);y_<1500 and s>0 and (lambda G2:(c.save(),c.translate(x_,y_-30-50*abs(sin(d*pi))),c.rotate(-(d)*150),G2.group([(blob([(-60,20,0),(-50,-36),(0,-52),(50,-36),(60,20,0),(0,30)]),'#F2C230')],[(poly([(-80,40),(-60,-10),(0,0),(10,40)]),'#B97A1E')]),c.restore()))(Pik(c,4.6,1.))
        c.save();c.translate(0,-230);schatt(c,1190,FY,70);A.draw(c,T,1.);c.restore()
        if T>70: pass
        # the post in front
        G=Pik(c,5.,1.);G.group([(poly([(984,470),(1022,470),(1026,740),(980,740)]),'#D98A3E'),(ell(1003,448,28,28),'#D98A3E')],[(poly([(950,420),(996,420),(996,760),(950,760)]),'#8A4A2E')]) if 0 else None
    return board(go,WAND[4][0])
def tempo5(c,t,n=16,a=.4,cl='#8FD8F0'):
    G=Pic(c)
    for i in range(n): R=random.Random(i*31+(t//2)*7);y=R.uniform(0,1080);x=R.uniform(-200,1900);l=R.uniform(160,460);(abs(y-540)>260) and G.line([(x,y),(x+l,y)],R.uniform(4,9),cl,(.05,1.),a=a,sm=False)
# ================================================================== 8  but the last button is broken (0-84)
def faust(G,hx,y,z=0.):
    """her hand, as big as the picture"""
    G.group([(blob([(hx-760,y-60),(hx-420,y-120),(hx-300,y-96),(hx-20,y-70),(hx+34,y-44),(hx+40,y+4),(hx-6,y+34),(hx-300,y+44),(hx-330,y+130),(hx-520,y+220),(hx-900,y+210)]),SK)],[(poly([(hx-1000,y+60),(hx-300,y+26),(hx+60,y+6),(hx+60,y+300),(hx-1000,y+300)]),SD)]);[G.group([(blob([(hx-330+dx,y+20+j*62),(hx-250+dx,y+34+j*62),(hx-236+dx,y+74+j*62),(hx-300+dx,y+96+j*62),(hx-450,y+94+j*62),(hx-470,y+30+j*62)]),SK)],[(poly([(hx-600,y+66+j*62),(hx-200,y+72+j*62),(hx-200,y+130+j*62),(hx-600,y+130+j*62)]),SD)]) for j,dx in((0,0),(1,-22),(2,-60))];G.group([(blob([(hx-34,y-62),(hx+16,y-50),(hx+30,y-26),(hx-14,y-28),(hx-44,y-42)]),'#E8B08A')],lw=5.);G.group([(poly([(hx-1200,y-190),(hx-690,y-160),(hx-660,y+260),(hx-1200,y+320)]),JA)],[(poly([(hx-1300,y+90),(hx-600,y+60),(hx-600,y+400),(hx-1300,y+400)]),JD),(poly([(hx-760,y-200),(hx-600,y-200),(hx-600,y+400),(hx-740,y+400)]),'#F6EBD8')])
def s8(t):
    if t<44:
        dr=U('out',0,8,t);pr=max([0.]+[1-abs(t-a)/2. for a in(10,17,21,25) if abs(t-a)<2]);zu=U('soft',31,40,t)
        def go(c):
            w=WAND[3];G=Pik(c,8.,0.);G.fill(R4(0,0,1920,1080),w[0]);G.fill(R4(0,0,1920,1080),NA,.45,True);G.fill(poly([(300,-20),(1300,-20),(900,1100),(-100,1100)]),'#2E5FA8',.6,True);z=1.+.05*sm(0,24,t);c.translate(1240,520);c.scale(z,z);c.translate(-1240,-520);knopf(c,1240,520,0.,0.,7.2,0.,1);sw=8*sin(t*.4)*(t>10)
            faust(Pik(c,8.,0.,WARM,(-10.,-6.),tief=.62),lerp(-300,1090,dr)+70*pr-900*zu,600)
            if pr>.5: knall(c,1240,520,190,250,5,8.,'#8FD8F0',a0=t)
        return board(go,NA)
    T=t-44
    A=Spiel([(0,dict(UMARM,yaw=.7,px=.8,lid=(-.4,-.4),mouth='o',brow=8.)),(8,dict(UMARM,yaw=0.,px=0.,py=0.,lid=(.1,.1),mouth='zu',pel=(0.,-206.)),5,'soft'),(16,dict(UMARM,yaw=-.75,px=-.9,py=.3,lid=(-.8,-.8),pr=.55,mouth='zaehne',brow=12.,ang=-.5,head=(-2.,-400.)),4,'snap'),(31,dict(UMARM,pel=(24.,-184.),chest=(30.,-296.),head=(20.,-376.),yaw=-.6,px=-.9,lid=(-.8,-.8),pr=.5,mouth='schrei',brow=12.,ang=-.5,fl=(-50.,0.,0.),fr=(50.,0.,0.)),4,'pop')],x=1180)
    def go(c):
        ort(c,(1.36-.05*sm(0,30,T),1010-40*sm(8,24,T),668),3,0.,[lambda c:G_dunkel(c),lambda c:[augenpaar(c,x,y,s,T,a,n=n,px=.8,sl=sl) for x,y,s,a,n,sl in((610,FY-372,1.5,10,2,.8),(800,FY-150,1.0,14,2,.7),(500,FY-190,1.6,17,1,0.),(720,FY-262,1.1,20,2,.6),(880,FY-66,.8,24,2,-.3))],lambda c:A.draw(c,T,0.)],kaputt=1)
    return board(go)
def G_dunkel(c): Pic(c).fill(poly([(-400,0),(760,0),(960,FY+100),(-400,FY+100)]),TI,.62)
# ================================================================== 9  up, round and round (0-92)
def oben_x(c,x,y,s,a,t,k,n=2):
    """somebody seen from above, at night: a dark something with eyes"""
    c.save();c.translate(x,y);c.scale(s*1.6*k,s*1.6*k);c.rotate(math.degrees(a));G=Pik(c,3./max(.2,s*1.6*k),0.,KALT,(5.,5.));w=8*sin(t*.7+k*9);G.group([(blob([(-60,-40+w),(10,-56),(56,-20,0),(50,20,0),(10,56),(-60,40-w),(-90,0)]),'#2A4A40')]);[aug(G,30,sg*18,13,11,0.,.6,0.) for sg in((-1,1) if n==2 else (0,))];c.restore()
def s9(t):
    u=3.05+.0245*t;ue=lambda d:u-d*(1-.35*sm(0,80,t))
    def go(c):
        S_=Schacht(5*640+260-1.6*t,-1,960,.2+.012*t);c.save();c.translate(960,540);c.rotate(2*sin(t*.2));c.translate(-960,-540);an=lambda v:(lambda P,Q:atan2(-(Q[2]-P[2]),Q[0]-P[0])+S_.a)(S_.weg(v,.14),S_.weg(v+.02,.14))
        S_.malen(c,0.,leute=[(u,lambda c,x,y,s:oben_m(c,x,y,s,an(u),0.,t*1.6))]+[(ue(d),(lambda d,k,n:lambda c,x,y,s:oben_x(c,x,y,s,an(ue(d)),t+d*50,k,n))(d,k,n),r_) for d,k,n,r_ in((.16,.9,2,.2),(.24,.7,2,.10),(.31,1.1,2,.3),(.40,1.0,1,.12))]);c.restore()
        if t>18:                                                 # one of them takes the short way
            v=lin(18,84,t);e=v**2.6;s=lerp(.10,5.4,e);x=960+(1-e)*150*cos(t*.13);y=560+(1-e)*120*sin(t*.13);c.save();c.translate(x,y);c.rotate(-20*cos(t*.13)*(1-e)+10*sin(t*.3)*(1-e));c.scale(s,s);c.translate(0,250);fl=60*sin(t*.55);mantel(c,dict(m=1.,auf=lerp(.4,1.,sm(50,76,t)),hl=(-250.,-330.-fl),hr=(250.,-330.-fl),sl=.8),4.6/max(.25,min(1.,s)),t,0.,KALT);c.restore()
        if t>84: Pic(c).fill(R4(-100,-100,2200,1300),TI,lin(84,89,t))
        else: tempo(c,14,.25,960,540,560,t//2,'#8FD8F0')
    return board(go,TI)
# ================================================================== 10  no further (0-132)
GT=(420.,470.,590.)                                              # the door up there: x, half as wide as it is, high
def gross_tuer(c,u,L=0.):
    """whoever lives here needs a big one. u: how far it's open"""
    x,w,h=GT[0],230.,GT[2];G=Pik(c,4.6,L);G.group([(R4(x-w-34,FY-h-34,2*w+68,h+34),'#E8D2A0')],[(R4(x-w-60,FY-h-60,54,h+80),'#A8865A')])
    if u>.01:
        G.fill(R4(x-w,FY-h,2*w,h),'#5A2A2E',1.,True);G.fill(poly([(x-w,FY),(x-w*.3,FY-h*.9),(x+w*.7,FY-h*.9),(x+w,FY)]),'#8A4A2E',1.,True);G.fill(ell(x+20,FY-h*.42,150,150),'#C9702E',.55,True);G.fill(ell(x+20,FY-h*.42,86,86),'#F2A33A',.55,True)
        G.fill(poly([(x-w,FY),(x+w,FY),(x+w+190*u,FY+170),(x-w+60*u,FY+170)]),'#F2A33A',.22*u,True)
    k=1-.82*u
    for sg in(-1,1):
        x0=x+sg*w;x1=x+sg*w*(1-k);dy=22*u;P=[(x0,FY-h),(x1,FY-h-dy*0+dy*1.2),(x1,FY+dy),(x0,FY)];G.group([(poly(P),'#7A3A5E')],[(poly([lin2(P[0],P[1],0 if sg<0 else .7),lin2(P[0],P[1],.3 if sg<0 else 1.),lin2(P[3],P[2],.3 if sg<0 else 1.),lin2(P[3],P[2],0 if sg<0 else .7)]),'#4A2240')]);[G.group([(poly([lin2(lin2(P[0],P[1],.18),lin2(P[3],P[2],.18),a),lin2(lin2(P[0],P[1],.82),lin2(P[3],P[2],.82),a),lin2(lin2(P[0],P[1],.82),lin2(P[3],P[2],.82),b),lin2(lin2(P[0],P[1],.18),lin2(P[3],P[2],.18),b)]),'#8E4A6E')],lw=3.2) for a,b in((.08,.42),(.52,.90)) if k>.3];G.group([(ell(*lin2(lin2(P[0],P[1],.88),lin2(P[3],P[2],.88),.50),12*max(.3,k),12),'#F2C23A')],lw=3.2)
def s10(t):
    if t<58:
        x=lambda t:1180.-29.*min(t,20)-(4*(t-20) if 20<t<24 else 16 if t>=24 else 0);kl=(t>=26 and t<46) and (t-26)%7<3
        A=Spiel([(0,lambda t:lauf_m(t)),(21,dict(UMARM,pel=(0.,-200.),chest=(24.,-312.),head=(40.,-392.),yaw=.8,px=.8,hr=(120.,-400.),kr='faust',ar=0.,br=1,hl=(20.,-250.),kl='flach',box=(0.,-262.,-1.2),mouth='schrei',lid=(-.3,-.3),ang=.4,fl=(-40.,0.,0.),fr=(40.,0.,0.)),4,'pop'),(47,dict(UMARM,yaw=-.8,px=-.9,lid=(-.9,-.9),pr=.5,mouth='zaehne',brow=12.,ang=-.5,pel=(20.,-200.),chest=(26.,-316.),head=(20.,-396.)),4,'snap')],x=x,face=-1)
        def go(c):
            ort(c,(1.36,lerp(900,640,U('soft',4,24,t)),640),4,0.,[lambda c:gross_tuer(c,0.),lambda c:A.draw(c,t,0.,r=(6.,4.),**({'hr':(150.,-404.),'chest':(34.,-312.)} if kl else {}))],sh=(5*(1 if kl else 0),0));c.resetMatrix();t<20 and tempo5(c,t)
            if kl and (t-26)%7==0: pass
        return board(go)
    if t<98:                                                     # what she sees
        T=t-58;g=lerp(1.,1.42,sm(0,40,T));b=lambda i:8*sin(T*.24+i)
        def go(c):
            G=Pik(c,5.,0.);G.fill(R4(0,0,1920,1080),'#101848',1.,True);G.fill(poly([(700,0),(1200,0),(1500,1080),(400,1080)]),'#24489A',1.,True);G.fill(poly([(0,900),(1920,900),(1920,1080),(0,1080)]),'#0A0E2C',1.,True)
            c.translate(960,760);c.scale(g,g);c.translate(-960,-760)
            zeig(c,'schirm',520,1000+b(1),1.75,T,0.,m=1.,geh=T/16.,hoch=430.,px=.2,py=.6);zeig(c,'pflanze',1480,1110+b(2),1.7,T,0.,-1,m=1.,maul=.5+.4*sin(T*.3),kopf=(90.+10*sin(T*.2),-430.),px=.3,py=.7)
            zeig(c,'mantel',980,1160+b(3),1.95,T,0.,m=1.,auf=.55+.35*sin(T*.22),hl=(-250.,-430.+10*sin(T*.2)),hr=(250.,-440.+10*sin(T*.2+1)),py=.6,sl=.9)
            zeig(c,'wagen',560,1130+b(4),1.62,T,0.,m=1.,maul=.35+.55*abs(sin(T*.2)),zunge=.7,px=.5,py=.5);zeig(c,'regen',1330,1120+b(5),1.7,T,0.,-1,m=1.,mund='o',hr=(70.,-190.),hl=(-60.,-180.),py=.3)
            # claws, right in front
            G=Pik(c,6.,0.,KALT,(8.,6.));[krallen(G,(x,y+20*sin(T*.2+x)),a,'#1E2A2A',4.6,3,.36,48.) for x,y,a in((120,760-120*sm(0,40,T),-.5),(1810,800-120*sm(0,40,T),pi+.5))]
        return board(go,NA)
    T=t-98;w=4*sin(T*2.6)
    A=Spiel([(0,dict(UMARM,pel=(0.,-200.),chest=(0.,-314.),head=(0.,-394.),yaw=0.,px=0.,lid=(-.9,-.9),pr=.45,mouth='zaehne',brow=12.,ang=-.5)),(8,dict(pel=(-10.,-196.),chest=(-14.,-308.),head=(-24.,-384.),yaw=-.3,lid=(1.,1.),mouth='zaehne',brow=2.,ang=.3,hr=(118.,-330.),hl=(96.,-316.),kl='flach',kr='flach',al=-.1,ar=-.1,bl=1,br=1,box=(158.,-346.,0.),tilt=-.10,near='r'),6,'pop')],x=455)
    def go(c): ort(c,(1.95+.12*sm(0,34,T),500,FY-330),4,0.,[lambda c:gross_tuer(c,0.),lambda c:(c.save(),c.translate(w*.5,0),A.draw(c,T,0.),c.restore())])
    return board(go)
# ================================================================== 11  he ordered it (0-206)
def muenze(c,x,y,a,s=1.): G=Pik(c,3.4,.45);c.save();c.translate(x,y);k=abs(cos(a))*.85+.15;c.scale(k*s,s);G.group([(ell(0,0,13,13),'#FFD23F')],[(ell(-4,4,10,10),'#C98A1E')],rand=False);c.restore()
def s11(t):
    of=U('soft',4,22,t);vor=EASE['soft'](lin(20,38,t));nimm=EASE['soft'](lin(40,50,t));weg=EASE['soft'](lin(56,70,t));SX=lerp(430,418,vor)
    halt=dict(pel=(-10.,-196.),chest=(-14.,-308.),head=(-24.,-384.),yaw=-.3,lid=(1.,1.),mouth='zaehne',brow=2.,ang=.3,hr=(118.,-330.),hl=(96.,-316.),kl='flach',kr='flach',al=-.1,ar=-.1,bl=1,br=1,box=(158.,-346.,0.),tilt=-.10)
    ohne={**halt,'box':None}
    A=Spiel([(0,halt),(52,ohne,1,'hold'),(72,dict(ohne,lid=(1.,-.1),mouth='zu',px=.6,py=.1,brow=6.),4,'snap'),(82,dict(ohne,lid=(.1,.1),px=.8,py=.3,mouth='o',yaw=.3,pel=(0.,-204.),chest=(0.,-320.),head=(2.,-400.),tilt=0.),5,'soft'),(92,dict(pel=(0.,-204.),chest=(-6.,-318.),head=(-14.,-398.),yaw=-.5,px=-.4,py=-.95,nod=-.9,tilt=-.16,lid=(-.5,-.5),pr=.7,mouth='o',brow=12.,hr=(74.,-250.),kr='flach',ar=-.2,br=1,hl=(-60.,-210.)),7,'soft'),(112,dict(pel=(0.,-204.),chest=(-2.,-318.),head=(-8.,-398.),yaw=-.2,px=.5,py=.6,lid=(.1,.1),mouth='o',brow=6.,hr=(96.,-262.),kr='flach',ar=-.1,br=1,hl=(-60.,-210.)),7,'soft'),
        (142,dict(pel=(0.,-204.),chest=(0.,-320.),head=(4.,-402.),yaw=.7,px=.8,py=-.2,lid=(-.3,-.3),mouth='schief',brow=8.,hr=(70.,-236.),kr='faust',hl=(-60.,-206.)),7,'soft'),(172,dict(pel=(0.,-204.),chest=(2.,-318.),head=(8.,-398.),yaw=.6,px=.6,py=.9,nod=.7,lid=(.2,.2),mouth='schief',brow=6.,hr=(84.,-190.),kr='flach',ar=.6,br=1,hl=(-60.,-206.)),6,'soft'),(190,dict(pel=(-16.,-200.),chest=(-26.,-312.),head=(-24.,-392.),yaw=-.3,px=-.4,py=.4,lid=(.2,.2),mouth='smile',brow=8.,hr=(60.,-200.),kr='flach',ar=.8,br=1,hl=(-70.,-216.)),7,'soft')],x=lambda t:540.-(0 if t<192 else 8.5*(t-192)))
    MZ=[(118,0),(124,1),(130,2),(139,3)]
    def go(c):
        cam=(lerp(1.62,1.42,sm(70,110,t)),lerp(530,600+60*sm(140,170,t),sm(20,100,t)),lerp(FY-330,FY-315,sm(10,40,t)))
        if 54<=t<72: cam=(2.75+.12*sm(54,72,t),462,FY-452+10*sm(54,72,t))      # he smells it
        if 72<=t<102: cam=(3.3+.25*sm(72,102,t),528-16*sm(88,98,t),FY-338-34*sm(88,98,t))   # one eye
        if 113<=t<143: cam=(3.7+.2*sm(113,143,t),648,FY-232)
        def drin5(c):                                            # who comes out of there
            o_=230*.82*of;c.save();c.clipRect(skia.Rect.MakeLTRB(GT[0]-o_ if t<24 else -300,FY-GT[2]-(0 if t<24 else 90),GT[0]+o_ if t<24 else 1400,FY+200));s=.93;yy=lerp(8,16,vor)
            bx=lerp(158,0,0);hx,hy=(540+158*SM-SX)/s,(FY-346*SM+18-FY-yy)/s     # where the box is, for him
            pd=dict(hl=(-150.,-330.),hr=(150.,-330.)) if t<24 else dict(hl=(lerp(-150,hx-96,vor),lerp(-330,hy+14,vor)),hr=(lerp(150,hx+70,vor),lerp(-330,hy+22,vor)),kl='flach',kr='flach')
            K_=None
            if t>=52: P0,P1=(hx,hy-10),(-20.,-330.);u=weg;K_=(lerp(P0[0],P1[0],u),lerp(P0[1],P1[1],u)-90*sin(pi*u));pd=dict(hl=(K_[0]-74,K_[1]+18),hr=(K_[0]+74,K_[1]+20),kl='flach',kr='flach',al=.2,ar=pi-.2)
            if t>=100: v=U('soft',100,112,t)*(1-U('soft',144,152,t));a_=(540+104*SM-SX)/s,(FY-262*SM-62-FY-yy)/s;pd.update(hr=(lerp(54,a_[0],v),lerp(-310,a_[1]-10*max(0,sum(1-abs(t-m-0)/3. for m,_ in MZ if abs(t-m)<3)),v)),ar=lerp(pi-.2,.9,v),kr='griff' if v>.5 else 'flach')
            w=t>=156;zeig(c,'sessel',SX,FY+yy,s,t,.25,m=1.,steh=1.,px=.55 if t<60 else .5 if t<150 else .7,py=.75 if t<150 else .1,lid=(.25 if t<34 else .0) if (t%61) not in(8,9,10) else 1.,maul=0. if t<62 else .30+.12*sin(t*.25) if t<150 else .2,dy=4*sin(t*.12)-6*sum(1 for a in(28,34) if 0<=t-a<4),tuch=1. if t>=0 else 0.,**pd)
            if K_: k_=Pik(c,4.6,0.,None,tief=.4);c.save();c.translate(SX,FY+yy);c.scale(s,s);karton(k_,K_[0],K_[1],0.,1.0);c.restore()
            c.restore()
        def hoeflich(c):                                         # the others. they have manners
            for k,x0,t0,s in(('schirm',1330,182,.86),('pflanze',1150,176,.92),('wagen',1000,168,.86),('mantel',880,152,1.12),('regen',760,196,.86)):
                h=abs(sin(t*pi/9.+x0));go_=max(0,t-t0);x=x0-9.*go_*(k!='regen');q=dict(m=1.,px=-.6 if k!='mantel' else -.7)
                if k=='mantel': g=U('soft',146,154,t)*(1-U('soft',166,172,t)) ;q.update(auf=.16,hl=(-140.,-150.),hr=(lerp(140,60,g),lerp(-150,-470,g)),lid=.2,sl=.1,hut=(30*g,-44*g,.5*g),lean=-.12*g-.10*(go_>14))
                if k=='wagen': q.update(maul=.10,rad=-go_*.1,lid=.2)
                if k=='pflanze': q.update(maul=.1,kopf=(-30.,-310.),lid=.2,dy=-20*h*(go_>0))
                if k=='schirm': q.update(geh=-go_/14.,hoch=160.,lid=.15)
                if k=='regen': u=U('soft',160,176,t);x=lerp(800,640,u)-(8.5*(t-192) if t>192 else 0);q.update(mund='o',px=-.8,py=-.6,hl=(-70.,-130.),fl=(-22.+26*sin(t*.8)*(160<t<176 or t>192),0.,0.),fr=(24.-26*sin(t*.8)*(160<t<176 or t>192),0.,0.))
                if k!='regen' and x<GT[0]+120: continue
                zeig(c,k,x,FY+(16 if k in('wagen','regen') else 0)-(16*h if go_>0 and k in('mantel','pflanze') else 0),s,t,0.,1,**q)
        ort(c,cam,4,0.,[lambda c:gross_tuer(c,of),drin5,(lambda c:hoeflich(c)),lambda c:A.draw(c,t,0.,None,(6.,4.))],gel=False)
        for a,i in MZ:                                           # and he pays
            k=t-a
            if k<0: continue
            q=A.at(t);h=(540+q['hr'][0]*SM+14,FY+q['hr'][1]*SM-10);y0=h[1]-66
            if k<6: muenze(c,h[0],lerp(y0,h[1]-4*min(i,2),(k/6.)**2),k*.9)
            elif t<150: muenze(c,h[0]-8+6*(i%3),h[1]-3-6*min(i,3),.9,.9)
            if 6<=k<9: knall(c,h[0],h[1]-8,16,34,6,4.,'#FFF3C2')
        t>=56 and duft(c,[(SX+30,FY-330),(SX+10,FY-420),(SX+40,FY-500)],t,2,.3)
    return board(go)
# ================================================================== 12  dinner (0-126)
def stueck(G,x,y,a=0.,s=1.):
    m=lambda p:move(p,x,y,a,s);G.group([(m(poly([(-34,-22),(34,-22),(4,46),(-4,46)])),'#FFC93A')],[(m(poly([(-50,-30),(50,-30),(40,-10),(-40,-10)])),'#C9702E'),(m(ell(-8,2,8,8)),'#D9402E'),(m(ell(10,8,7,7)),'#D9402E'),(m(ell(2,26,5,5)),'#D9402E')],lw=3.4,rand=False)
def zimmer(c,L):
    """where they live"""
    G=Pik(c,4.6,L,tief=.84);w=('#5E8A7A','#3E6A60');G.fill(R4(0,0,1920,1080),w[0]);[G.fill(poly([(x,y-26),(x+15,y),(x,y+26),(x-15,y)]),w[1],.6) for i in range(26) for j in range(10) for x,y in((i*80+(40 if j%2 else 0),j*78),)];G.fill(R4(0,800,1920,300),'#5E3646')
    if L>.5: G.fill(poly([(960,-300),(1900,1080),(20,1080)]),'#FFF0B8',.22)
    G.group([(R4(140,120,250,330),'#E8D2A0')],[(R4(120,100,50,370),'#A8865A')]);G.group([(R4(168,148,194,274),'#1E2E6E')],[(ell(300,220,34,34),'#E8EEFF'),(ell(314,212,30,30),'#1E2E6E')]);G.line([(265,148),(265,422)],8.,'#E8D2A0',(1,1),sm=False);G.line([(168,290),(362,290)],8.,'#E8D2A0',(1,1),sm=False);G.group([(poly([(110,100),(210,100),(176,300),(196,480),(100,480)]),'#B8324A'),(poly([(420,100),(330,100),(360,300),(340,480),(430,480)]),'#B8324A')],[(poly([(90,90),(140,90),(130,490),(90,490)]),'#7A1E3E')])
    # the family
    c.save();c.translate(1560,250);c.rotate(-3);G.group([(R4(-130,-100,260,200),'#C9963A')],[(R4(-150,-120,50,240),'#8A5A2A')]);G.group([(R4(-106,-78,212,156),'#E8D8B0')],lw=3.4);c.save();c.clipRect(skia.Rect.MakeLTRB(-104,-76,104,76));[(c.save(),c.translate(x,74),c.scale(s,s),WE[k](c,{},4./s*.7,0,L),c.restore()) for k,x,s in(('sessel',-6,.27),('mantel',-72,.28),('pflanze',66,.27),('wagen',50,.22),('regen',-30,.26))];c.restore();c.restore()
    G.line([(960,-20),(960,120)],6.,G.ink,(1,1),sm=False);G.group([(poly([(860,180),(914,104),(1006,104),(1060,180)]),'#D9713E')],[(poly([(830,200),(830,90),(940,90),(920,200)]),'#98402E')]);G.group([(ell(960,184,44,20),'#FFF6D0' if L>.5 else '#4A5A8E')],lw=3.4)
def tisch5(c,L,off=1.,rest=6,t=0):
    G=Pik(c,5.,L,WARM if L<.5 else None,(0.,8.));G.group([(ell(960,900,560,110),'#F6EBD8')],[(ell(900,950,560,100),'#C9B8C8')]);G.group([(blob([(404,900,0),(420,1100,0),(1500,1100,0),(1516,900,0),(1360,980),(960,1010),(560,980)]),'#F6EBD8')],[(R4(380+k*80,880,38,240),'#D9402E') for k in range(15)]+[(R4(380,960,1200,20),'#D9402E')])
    if L<.5: [G.fill(ell(960,850,r,r*.62),WARM,.17,True) for r in(560,390,240)]
    G=Pik(c,5.,max(L,.62))
    G.group([(poly([(800,858),(1120,858),(1160,930),(760,930)]),'#E9D9B8')],[(poly([(836,866),(1084,866),(1112,918),(808,918)]),'#D9C49A')],rand=False);G.group([(poly([(800,858),(1120,858),(1096,740),(824,740)]),'#F1E4C6')],[(poly([(780,850),(860,850),(870,730),(800,730)]),'#CDB284'),(ell(960,800,42,38),'#D9402E')],rand=False)
    if rest>0: G.fill(ell(960,892,118,24),'#C9702E' if L>.5 else '#E88A2E',1.,True);G.fill(ell(960,890,104,19),'#FFC93A',1.,True);[G.fill(ell(960+x,890+y,11,5),'#D9402E',1.,True) for x,y in((-60,-3),(-20,7),(24,-5),(62,4))]
def essen(c,t,L,q=None):
    """all of them round the table. L 0: they eat. L 1: they're things"""
    dk=L<.5;R_=WARM if dk else None;r=(0.,-7.);ka=lambda i,p=9.:abs(sin((t+i*4)*pi/p));m=1. if dk else 0.;Z=lambda k,x,y,s,f=1,rot_=0.,**k_:(c.save(),c.translate(x,y),c.rotate(rot_),c.scale(s*f,s),WE[k](c,k_,4.8,t,L,R_,r),c.restore())
    if dk:
        Z('schirm',600,470,1.15,m=1.,hoch=190.,geh=.1,px=.3,py=.7,lid=0. if (t%53)>3 else 1.);Z('sessel',960,1010,1.30,m=1.,maul=.15+.55*ka(0,12.),px=.1*sin(t*.1),py=.8,lid=.15,tuch=1.,hl=(-120.,-330.+60*ka(0,12.)),hr=(150.,-250.));Z('mantel',1420,1060,1.55,m=1.,auf=.2+.7*ka(1,14.),hl=(-150.,-250.-90*ka(1,14.)),hr=(130.,-180.),py=.6,sl=-.1,px=-.5,hut=(0.,-8*ka(1,14.),.05));Z('pflanze',1730,1060,1.45,-1,m=1.,maul=.2+.7*ka(2,10.),kopf=(110.,-390.+20*ka(2,10.)),px=.6,py=.4);Z('wagen',330,1080,1.45,m=1.,maul=.12+.75*ka(3,11.),px=.7,py=.4,zunge=.3)
    else:
        Z('schirm',1190,790,1.05);Z('sessel',960,1010,1.30,tuch=1.);Z('mantel',1420,1100,1.50,sauce=1.);Z('pflanze',1730,1060,1.45);Z('wagen',330,1080,1.45)
def faeden(c,a,b,n=4):
    """cheese"""
    G=Pic(c)
    for i in range(n): x0,x1=a[0]-16+i*11,b[0]-26+i*17;m=((x0+x1)/2,max(a[1],b[1])+20+10*(i%2) if abs(a[1]-b[1])<80 else (a[1]+b[1])/2+18);G.line([(x0,a[1]),m,(x1,b[1])],5.,'#FFC93A',(1,1))
IS=dict(pel=(0.,-150.),chest=(0.,-262.),head=(0.,-344.),fl=(-40.,40.,0.),fr=(40.,40.,0.))
def s12(t):
    A=Spiel([(0,dict(IS,yaw=.3,px=.3,lid=(.1,.1),mouth='o',brow=8.,hr=(90.,-240.),kr='griff',hl=(-60.,-190.))),(14,dict(IS,yaw=.1,px=0.,py=.6,lid=(.4,.4),mouth='zu',hr=(60.,-300.),kr='griff',ar=-2.2,br=1),7,'soft'),(28,lambda t:dict(IS,yaw=.1,px=.25*(t>36),py=-.3*(t>36),lid=(-.4+.6*(t>36),)*2,mouth='voll',head=(5*sin(t*.8),-344.+7*abs(sin(t*.8))),hr=(90.,-240.+8*sin(t*.4)),kr='griff',ar=-1.6,br=1,brow=10.),5,'snap'),(44,dict(IS,yaw=-.5,px=-.7,lid=(.35,.35),mouth='voll',hr=(90.,-240.),kr='griff',ar=-1.6,br=1),7,'soft'),(62,lambda t:dict(IS,yaw=.5,px=.6,lid=(1.,1.),mouth='schrei',J=.7+.3*sin(t*.9),head=(-14.,-348.+5*abs(sin(t*.45))),chest=(-8.,-264.),tilt=-.16,hr=(70.,-200.),kr='flach',ar=.2,br=1,brow=6.),7,'soft'),(100,dict(IS,yaw=0.,px=.3,lid=(.3,.3),mouth='smile',hr=(80.,-250.),kr='griff',ar=-1.6,br=1),8,'soft')],x=690,y=1050,sc=1.55)
    def go(c):
        z=1.04+.06*sm(0,126,t);x_,y_=960,640-100/z
        if 28<=t<46: z,x_,y_=2.15+.08*sm(28,46,t),815,520                  # cheeks full
        if 46<=t<62: z,x_,y_=1.76+.06*sm(46,62,t),1370,600                 # the others have manners, up to a point
        c.translate(960,540);c.scale(z,z);c.translate(-x_,-y_);zimmer(c,0.);essen(c,t,0.)
        ka=abs(sin(t*pi/8.));c.save();c.translate(1190,1040);c.scale(1.35,1.35);regen(c,dict(m=1.,mund='o',px=-.4,py=.4*ka,hl=(-34.,-170.-12*ka),hr=(34.,-170.-12*ka),lid=0. if t%47>3 else 1.),4.8,t,0.,WARM,(0.,-7.));c.restore();G=Pik(c,4.6,.35);stueck(G,1190,832-16*ka,0.,1.1)
        A.draw(c,t,0.,WARM,(-3.,-6.))
        q=A.at(t);h=(690+q['hr'][0]*1.55,1050+q['hr'][1]*1.55);sy=h[1]-34;t<60 and (faeden(c,(960,888),(h[0]+4,sy+44)) if t<22 else None,stueck(G,h[0]+6,sy,-.2,1.15))
        tisch5(c,0.,1.,6,t)
        # what's in the others' hands
        k1=abs(sin((t)*pi/12.));stueck(G,960-120*1.30+14,1010+(-330+60*k1)*1.30-20,.3,1.1);k2=abs(sin((t+4)*pi/14.));stueck(G,1420-150*1.55,1060+(-250-90*k2)*1.55-26,-.4,1.1)
    return board(go,NA)
# ================================================================== 13  and once more, light (0-212)
def s13(t):
    if t<142:
        L=1. if 14<=t<118 else 0.;ls=U('soft',2,12,t);pl=lambda t0:min(1.,max(0.,(t-14-t0)/8.))**2
        A=Spiel([(0,lambda t:dict(IS,yaw=.5,px=.6,lid=(1.,1.),mouth='schrei',J=.7+.3*sin(t*.9),head=(-14.,-348.),chest=(-8.,-264.),tilt=-.16,hr=(70.,-200.),kr='flach',ar=.2,br=1)),(15,dict(IS,yaw=.4,px=.5,lid=(-.5,-.5),pr=.7,mouth='o',brow=10.,hr=(70.,-200.),kr='flach',ar=.2,br=1),3,'snap'),(38,dict(IS,yaw=-.7,px=-.8,lid=(.1,.1),mouth='zu',hr=(70.,-190.),kr='flach',ar=.2,br=1),7,'soft'),(56,dict(IS,yaw=.7,px=.8,lid=(.1,.1),mouth='zu',hr=(70.,-190.),kr='flach',ar=.2,br=1),7,'soft'),(72,dict(IS,yaw=.7,px=.9,py=-.2,lid=(-.2,-.2),mouth='schief',brow=8.,hr=(70.,-190.),kr='flach',ar=.2,br=1),5,'soft'),(84,dict(IS,yaw=.1,px=0.,py=0.,lid=(.45,.45),mouth='smile',brow=6.,hr=(70.,-190.),kr='flach',ar=.2,br=1),7,'soft'),(100,dict(IS,yaw=-.5,px=-.9,lid=(.4,.4),mouth='smile',brow=6.,hl=(-150.,-330.),kl='zeig',al=pi+.1,bl=1,chest=(-14.,-262.),head=(-18.,-344.),hr=(70.,-190.),kr='flach',ar=.2,br=1),9,'soft'),(128,dict(IS,yaw=.1,px=.2,lid=(.4,.4),mouth='voll',hr=(84.,-250.),kr='griff',ar=-1.6,br=1),7,'soft')],x=690,y=1050,sc=1.55)
        def go(c):
            z=1.10;x_,y_=960,640-100/z
            if 58<=t<73: z,x_,y_=2.3+.1*sm(58,73,t),1430,690                   # sauce on the collar
            if 73<=t<100: z,x_,y_=2.5+.12*sm(73,100,t),690,505                 # she likes that
            c.translate(960,540);c.scale(z,z);c.translate(-x_,-y_);zimmer(c,L);knopf(c,430,560,L,0.,1.5,1. if 12<=t<18 or 116<=t<121 else 0.)
            if t<14:                                             # somebody reaches for the salt
                G=Pik(c,4.6,0.,WARM,(0.,-6.));tip=(lerp(700,452,ls),lerp(300,566,ls)-60*sin(pi*ls));G.group([(tube([(620,430),(560,400),tip],[7,6,5]),'#8A5638')])
            essen(c,t if L<.5 else 0,L);x_,y_=1190,1040;c.save();c.translate(x_,y_);c.scale(1.35,1.35);regen(c,dict(m=1. if L<.5 else 0.,mund='o',px=-.4,lid=0. if t%47>3 else 1.) if L<.5 else dict(m=0.),4.8,t,L,WARM if L<.5 else None,(0.,-7.));c.restore()
            A.draw(c,t,L,WARM if L<.5 else None,(-3.,-6.));tisch5(c,L,1.,6 if t<14 else 0,t);G=Pik(c,4.6,max(L,.35))
            if L>.5: [(stueck(G,x,lerp(y0,y1,pl(d)),a,1.1),(lambda k:0<k<9 and staub(c,x,y1+20,k/9.,20,int(x),'#F6E3C4','#CDA98C'))(t-22-d)) for x,y0,y1,a,d in((818,560,872,1.4,0),(1188,650,884,-1.2,2),(1290,560,936,.4,1))]
            elif t>=122: q=A.at(t);h=(690+q['hr'][0]*1.55,1050+q['hr'][1]*1.55);stueck(G,h[0]+6,h[1]-34,-.2,1.15)
        return board(go,NA)
    T=t-142;an=0. if T<20 else 1. if T<34 else 0. if T<44 else 1. if T<50 else 0.
    def go(c):                                                   # from outside
        c.clear(col('#151B45'));G=Pik(c,4.6);G.ink=TI;k=1.42-.42*sm(20,66,T);h_=1-sm(20,66,T);c.save();c.translate(0,820*h_);wolken(G,T+300);G.fill(ell(300,150-820*.62*h_*0-508,96,96),'#E8EEFF',1.,True);G.fill(ell(340,130-508,88,88),'#151B45',1.,True);hausfront(c,T,k,an,1200-60*h_,1010+260*h_);c.restore();c.save();c.translate(0,1300*h_);G.fill(R4(-100,1006,2200,300),'#241C48',1.,True);G.fill(R4(-100,1006,2200,12),'#4A4080',1.,True);roller(c,470,1044,1.02,0,1.,0.,False);c.restore()
        if T>62: Pic(c).fill(R4(0,0,1920,1080),TI,lin(62,69,T))
    return board(go,'#151B45')
SZ=[(s1,118),(s2,68),(s3,146),(s4,64),(s5,176),(s6,126),(s7,192),(s8,82),(s9,92),(s10,132),(s11,206),(s12,126),(s13,212)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}licht_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'licht.txt','w').write(''.join(f"file 'licht_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'licht.txt','-c','copy',OUT+'licht.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);h=w*9//16;R_=[]
        for d in sys.argv[2:]:
            f=int(AB[int(d.split(':')[0])-1])+int(d.split(':')[1]) if ':' in d else int(d);a=cv2.resize(np.ascontiguousarray(frame(f)),(w,h),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
