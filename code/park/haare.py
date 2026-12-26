"""haare.py: "A bit off the top". python3 haare.py 480 s1:0 s1:40 ... -> /tmp/fa.jpg; 'all' -> /home/claude/test/haare.mp4
He can't see a thing. There's somebody for that. The picture stands still here: only what has to move moves"""
from zucker import *
from wer3 import *
import zucker as Z,subprocess
def TO(c,lw,**q): q={**KB,**q};kroete_sitz(c,KX+q.pop('dx',0),KY+q.pop('dy',0),KS*q.pop('gr',1.),0,lw=lw,**q)
def LF(c,lw,k={},**q): lama_f(c,LX+q.pop('dx',0),LY+q.pop('dy',0),LS,k,lw=lw,**q)
def ks(q): return {n[2:]:v for n,v in q.items() if n[:2]=='h_'},{n:v for n,v in q.items() if n[:2]!='h_'}
def strom(G,P,R,L,locken=1,seed=1,t=0,tief=.6,n=5,dazu=()):
    """hair that's going somewhere. P: the way, R: how thick, L: how far it's got (0..1)"""
    Q=bogen(P,12);d=np.hypot(*np.diff(Q,axis=0).T);s=np.concatenate([[0],np.cumsum(d)]);g=s[-1]*L
    if g<30: return
    u=np.linspace(0,g,max(8,int(g/26)));Q=np.stack([np.interp(u,s,Q[:,0]),np.interp(u,s,Q[:,1])],1);r=np.interp(u/s[-1],np.linspace(0,1,len(R)),R);D=np.gradient(Q,axis=0);D/=np.hypot(D[:,0],D[:,1])[:,None]+1e-6;N=np.stack([-D[:,1],D[:,0]],1);e=np.clip((g-u)/(r*1.5+40),0,1)**.6;w=1+.10*np.sin(u*.021+seed+t*.25)+.05*np.sin(u*.047+seed*2);rr=np.maximum(3,r*e*w);A_,B_=Q+N*rr[:,None],Q-N*rr[:,None];F=[(pfad(list(A_)+list(B_[::-1])),HA)]+[(p,HA) for p in dazu]
    if locken:
        k=max(1,len(Q)-max(3,int(r[-1]*1.1/26)));b=Q[k];o=D[-1];m=N[-1];q=r[min(k,len(r)-1)]
        for v,l in((-.75,1.0),(.0,1.5),(.72,1.15)): a=b+m*q*v*.8;F.append((schlauch([tuple(a),tuple(a+o*q*l*.7+m*q*v*.25),tuple(a+o*q*l*1.3+m*q*(v*.2+.35*sin(t*.3+v*5)))],[q*.42,q*.30,3]),HA))
    G.form(F);[G.strich([tuple(p) for p in (Q+N*(rr*v)[:,None])[::2]],G.lw*.62,HAS,(.3,.3)) for v in np.linspace(-tief,tief,n) if len(Q)>6]
def pol_(x,y): return (x,y)
def saeule(c,x,y,t,lw,s=1.):
    """the pole outside. it turns"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);K_=pfad([(-22,-150),(22,-150),(22,60),(-22,60)]);G.form([(K_,'#F7F2E6')],[(pfad([(-40,k*54-240+(t*2.2)%108),(40,k*54-290+(t*2.2)%108),(40,k*54-264+(t*2.2)%108),(-40,k*54-214+(t*2.2)%108)]),('#CF6F62','#5E8FA0')[k%2]) for k in range(8)]);[G.form([(glatt([(-30,y0,0),(30,y0,0),(30,y0+20,0),(-30,y0+20,0)]),'#A7B0B2')]) for y0 in(-170,58)];G.form([(ell(0,-186,19),'#C6CDCE')]);c.restore()
def laterne(c,x,y,lw,zit=0.):
    c.save();c.translate(x,y);c.skew(zit,0);G=Tu(c,lw);G.form([(glatt([(-24,0,0),(-16,-30),(-9,-60,0),(-8,-520,0),(8,-520,0),(9,-60,0),(16,-30),(24,0,0)]),'#5F7F78')]);G.form([(glatt([(-30,-520,0),(30,-520,0),(42,-600,0),(-42,-600,0)]),'#F7E7A6')]);G.form([(glatt([(-52,-600,0),(52,-600,0),(18,-636,0),(-18,-636,0)]),'#5F7F78')]);c.restore()
# ------------------------------------------------------------------ 1 he can't see
def s1(T):
    t=two(T);GR,HA_,MU_=20,44,58
    B=[(50,-244),(130,-250),(196,-300),(182,-262)];q=Sp(dict(ar=[(50,-244),(140,-214),(158,-120),(104,-58)],hr='haengt',h_a=0.,ny=0.,h_mund=0.),[(GR,dict(ar=[(50,-244),(170,-230),(240,-240),(306,-226)],hr='offen'),4,'hau'),(GR+8,dict(ar=[(50,-244),(170,-230),(250,-260),(330,-176)]),3,'hau'),(GR+14,dict(ar=[(50,-244),(170,-250),(260,-300),(270,-236)]),4,'hau'),(HA_-6,dict(ar=B,hr='faust'),4,'hau'),(MU_,dict(ar=[(50,-244),(176,-260),(190,-420),(84,-478)],h_a=-7.),5,'pop'),(MU_+8,dict(h_a=-12.,ny=-8.),3)]).at(t);k,q=ks(q);hat=T>=HA_
    K=Sp(dict(px=.2,py=.2,lid=.46,dr=0.,br=0.,sq=1.),[(MU_+6,dict(px=1.,py=-.3,lid=.05,br=8.,dr=.7,sq=1.04),3,'pop'),(MU_+34,dict(lid=.5,br=0.,sq=1.),3)]).at(t);hx,hy=q['ar'][-1][:2]
    def f(c,lw):
        sofa(c,1250,1120,1.,lw);becher(c,1662,828,.8,lw);T<HA_ and vogel(c,1560,722,.95,0.,px=.9 if T<30 else -.6,py=0. if T<30 else -.7,lid=.3 if T<30 else 0.,lw=lw);TO(c,lw,**K);LF(c,lw,dict(pony_=104,cu=.2,**k),**q)
        if hat: X,Y=LL(hx-8,hy-12);vogel(c,X-6,Y+18,.95,0.,a=-64 if T>=MU_+4 else -20,px=.9,py=-.2 if (T//24)%2 else .5,lid=0. if T<MU_+30 else (.55 if T<128 else 1.),schn=.5 if MU_+4<=T<MU_+12 else 0,lw=lw,fl=1);G=Tu(c,lw);c.save();c.translate(LX,LY);c.scale(LS,LS);G=Tu(c,lw/LS);H,L_=haende((hx,hy),-2.2 if T>=MU_ else -1.4,'faust',1.12);G.form([(h,LA) for h in H],offen=[(q['ar'][-2][0]*.18+hx*.82,q['ar'][-2][1]*.18+hy*.82,15)]);[G.strich(l,G.lw*.62) for l in L_];c.restore()
    return kam('halt',1.36,1290,690,f)
# ------------------------------------------------------------------ 2 there are eyes under there
def s2(T):
    t=two(T);AU,ZU,ID=22,62,78
    k=Sp(dict(heb=0.,px=0.,py=0.,lid=1.,wind=0.,dr=0.,cu=.2),[(AU,dict(heb=1.),3,'hau'),(AU+8,dict(lid=.6),2),(AU+12,dict(lid=1.),2),(AU+16,dict(lid=.12,px=-.9,py=.6),2),(AU+28,dict(px=.8,py=0.),2),(ZU,dict(heb=0.,wind=.8),2,'hau'),(ZU+5,dict(wind=-.5),3),(ZU+9,dict(wind=0.),3)]).at(t)
    K=Sp(dict(px=1.,py=-.8,lid=.3,dr=.7,al=KB['al'],ar=[(120,-112),(190,-118),(210,-66),(150,-20)],hr='haengt',mund=0.,br=0.,cu=0.,har=None),[(AU-10,dict(ar=[(134,-132),(236,-130),(286,-280),(306,-440)],hr='zeig',har=-1.2),5,'pop'),(AU,dict(ar=[(134,-132),(236,-140),(276,-330),(306,-566)],har=-1.25),3,'hau'),(ZU,dict(ar=[(134,-122),(214,-130),(250,-190),(236,-250)]),3,'hau'),(ZU+8,dict(lid=.5,py=-.4),2),(ID,dict(lid=.05,br=12.,mund=.35,cu=.8,px=1.,py=0.,ar=[(134,-122),(204,-130),(262,-190),(330,-236)],har=-.4),4,'pop')]).at(t)
    def f(c,lw): sofa(c,1250,1120,1.,lw);LF(c,lw,dict(pony_=104,**k));TO(c,lw,vorn=2,**K)
    return kam('halt',2.0,1236,585,f)
# ------------------------------------------------------------------ 3 round the corner
def s3(T):
    t=two(T);ST=46;v=13.4;frei=T>=ST+34;d=v*min(T,ST)+(v*(T-ST-34) if frei else 0);lx=300+d+(60 if frei else 0);kx=570+v*min(T,ST+4)+(v*(T-ST-34) if frei else 0);steht=ST<=T<ST+34;sk=.60;sl=.54;yl,yk=1046,1066
    wank=math.exp(-(T-ST)*.16)*sin((T-ST)*2.4) if T>=ST else 0
    def f(c,lw):
        saeule(c,1132,700,t,lw,1.);w=T/13.5;B_,F_,h=gang(w,92,46,((-34,-24),(34,-24)),150,40,1)
        kq=dict(geht=T*v/(4*58*sk)) if not(ST+4<=T<ST+34) else dict(dr=-.8,px=-1.,py=-.6 if T<ST+18 else .2,lid=0. if T<ST+16 else .5,br=8. if T<ST+16 else 0)
        kx_=kx;hand=(lx+sl*70,yl-sl*250)
        kroete(c,kx_,yk,sk,lw=lw,**{**kq,'al':[(-104,-118),(-170,-130),(-(kx_-hand[0]-30)/sk*.6,-170),(-(kx_-hand[0]-30)/sk,-(yk-108*sk-hand[1])/sk)],'hl':'faust','hal':pi,'vorn':1})
        q=dict(be=B_,fa=F_,ar=[(50,-244),(100,-240),(110,-262),(132,-256)],hr='faust',har=0.,al=[(-50,-244),(-110,-206),(-120+30*sin(w*2*pi),-130),(-100+50*sin(w*2*pi),-70)]) if not steht else dict(ar=[(50,-244),(100,-240),(110,-262),(132,-256)],hr='faust',har=0.,ro=-7*math.exp(-(T-ST)*.10))
        lama_f(c,lx,yl,sl,dict(pony_=104,dr=.75 if not steht else .2,a=0. if not steht else -10*math.exp(-(T-ST)*.12),wind=-.4 if not steht else wank,cu=.2 if not steht else -.8),steh=1,lw=lw,**q);laterne(c,1010,1064,lw,wank*.10)
        if ST<=T<ST+6: G=Tu(c,lw);[G.strich([pol((960,690),g,60+8*(T-ST)),pol((960,690),g,100+16*(T-ST))],lw*1.1) for g in(-2.6,-2.,-1.4,-.8,2.6,3.3)]
    return kam('aussen',1.16,1280,690,f)
# ------------------------------------------------------------------ 4 the people one meets there
SI=((640,'w'),(872,'i'),(1090,'s'),(1290,'m'))
def reihe(c,lw,px=0.,py=0.,lid=None,sy=0,t=0,ohne=(),leer=1,**k):
    for x,w in SI: stuhl(c,x,880,.9,lw)
    leer and stuhl(c,1490,880,.9,lw,'#D9A98C')
    for x,w in SI:
        if w in ohne: continue
        q=dict(px=px,py=py,lw=lw);lid is not None and q.update(lid=lid)
        dict(w=lambda:walross(c,x,866,.68,**q),i=lambda:igel(c,x,862,.80,**q),s=lambda:strauss(c,x,866,.68,**{**q,'heft':k.get('heft',1)}),m=lambda:maus(c,x,862,.92,**q))[w]()
CX,CY=1990.,1030.
def wirbel(c,lw,t,x,y):
    """too fast to see"""
    R=random.Random(t);G=Tu(c,lw)
    for i in range(5): X,Y=x+R.uniform(-150,150),y+R.uniform(-130,110);zange(G,X,Y,R.uniform(0,6.28),R.choice((0,.9)),.62)
    [G.strich([(x+R.uniform(-190,190),y+R.uniform(-170,150)) for _ in range(3)],lw*.8,'#FFFFFF',(.1,.1)) for i in range(7)];[G.strich([p:=(x+R.uniform(-210,210),y+R.uniform(-190,190)),(p[0]+R.uniform(-20,20),p[1]+R.uniform(-20,20))],lw*1.4,'#CFA75E',(.4,.4)) for i in range(12)]
def tuer(c,lw,u=1.):
    """the door's open"""
    G=Tu(c,lw);w=lerp(252,70,u);G.form([(glatt([(136,276,0),(388,272,0),(388,926,0),(134,928,0)]),'#DCE9C8')],[(pfad([(100,200),(420,200),(420,560),(100,560)]),'#D3E6EE')]);G.form([(glatt([(134,276,0),(134+w,276+44*u,0),(134+w,928+60*u,0),(134,928,0)]),'#6D8B85')])
def s4(T):
    t=two(T);AN=16;px,py=(-1.,.0) if T>=AN else (.9,-.1);k=Sp(dict(px=.3,py=.1,lid=.4),[(26,dict(px=1.,lid=.1),2),(60,dict(px=1.,py=-.3,lid=.3),2)]).at(t)
    def f(c,lw):
        tuer(c,lw,1.);reihe(c,lw,px,py,lid=.05 if AN<=T<AN+30 else .4);sessel(c,CX,CY,.9,lw=lw);haarball(c,CX,CY-140,.78,0,lw,wack=3*sin(t*2.));sessel(c,CX,CY,.9,lw=lw,vorn=1);krebs(c,CX+30 if 0 else CX,CY+76,.0001,lw=lw);wirbel(c,lw,t,CX,CY-260)
        lama_f(c,236,1000,.50,dict(pony_=104,cu=.2,dr=.3),steh=1,lw=lw);kroete(c,440,1040,.56,lw=lw,dr=.8,**k)
    return kam('innen',.90,1180,620,f)
# ------------------------------------------------------------------ 5 the man himself
def s5(T):
    t=two(T);FE,GE=40,82
    k=Sp(dict(al=[(-120,-176),(-190,-230),(-150,-330)],ar=[(120,-176),(190,-230),(150,-330)],zl=0.,zr=0.,px=1.,py=-.4,lid=.2,br=0.,mund=0.,sq=1.,ro=0.),[(FE,dict(al=[(-120,-176),(-210,-210),(-250,-330)],ar=[(120,-176),(210,-210),(250,-330)],zl=1.,zr=1.,sq=1.05,lid=0.,br=8.),3,'pop'),(FE+10,dict(zl=0.,zr=0.),1),(FE+13,dict(zl=.8,zr=.8),2),(FE+20,dict(lid=.5,mund=.4,br=2.,sq=1.,px=1.,py=.1),3)]).at(t);hop=lin(GE,GE+14,T);hx=CX-hop*760;hy=CY-140-240*sin(pi*hop)*(1-.2*hop)+hop*150
    def f(c,lw):
        sessel(c,CX,CY,.9,lw=lw);hop<=0 and (haarball(c,CX,CY-140,.78,int(T>=FE),lw,wack=(4*sin(t*2.3) if T<FE else 0),nase=0 if T<FE+24 else -.6),sessel(c,CX,CY,.9,lw=lw,vorn=1));hop>0 and sessel(c,CX,CY,.9,lw=lw,vorn=1)
        if T<FE: wirbel(c,lw,t,CX,CY-270)
        krebs(c,CX-330 if T<FE else CX-330,CY+70,.80,lw=lw,**k) if T>=FE else krebs(c,CX-300+8*sin(t*3.),CY+70,.80,lw=lw,px=1.,py=-.3,lid=.1,al=[(-120,-176),(-190,-170),(-200,-250)],ar=[(120,-176),(200,-220),(280,-260)],zr=.9*(t//2%2),zl=.3)
        if hop>0 and hop<1: haarball(c,hx,hy,.78,1,lw,wack=-20*hop)
        if FE<=T<FE+5: G=Tu(c,lw);[G.strich([pol((CX,CY-270),g,190+10*(T-FE)),pol((CX,CY-270),g,240+20*(T-FE))],lw*1.1) for g in np.linspace(-2.9,-.2,7)]
    return kam('innen',1.34,1840,690,f)
# ------------------------------------------------------------------ 6 have a seat
def s6(T):
    t=two(T);UM=14;P=(30,40,50,62);h=bahn_(T,(0,0.),(P[0],0.),(P[0]+3,80.),(P[1],80.),(P[1]+3,170.),(P[2],170.),(P[2]+3,270.),(P[3],270.),(P[3]+7,60.,'soft'));sq=1-.16*math.exp(-T*.4);y=CY-.9*(150+h)+4
    pump=any(p-2<=T<p+3 for p in P[:3]);k=dict(al=[(-120,-176),(-196,-170),(-214,-250)],ar=[(120,-176),(200,-150),(236,-190)],px=1.,py=-.2-(h>100)*.6,lid=.2 if h<200 or T>=P[3] else 0.,sq=.92 if pump else 1.,br=8. if h>200 and T<P[3] else 0.)
    if T<UM: k.update(ar=[(120,-176),(200,-230),(260,-300)],al=[(-120,-176),(-190,-230),(-200,-320)],zl=.6,zr=.6)
    def f(c,lw):
        sessel(c,CX,CY,.9,h,lw);lama_f(c,CX,y,.62,dict(pony_=104,muetz=0,cu=.2 if T<P[2] else -.4,wind=(.5 if T%4<2 else -.3) if pump else 0),lw=lw,sq=sq,umhang=int(T>=UM));sessel(c,CX,CY,.9,h,lw,vorn=1) if T<UM else None
        if UM-4<=T<UM+2: G=Tu(c,lw);v=(T-UM+4)/6.;G.form([(glatt([(CX-420+300*v,300+200*v,0),(CX-160+140*v,220+240*v),(CX+240,360+160*v,0),(CX+260-60*v,700),(CX-60,820,0),(CX-380+240*v,640)]),'#DDE6E2')],[(pfad([(CX-300+i*130,200),(CX-250+i*130,200),(CX-330+i*150,900),(CX-380+i*150,900)]),'#B9CFCB') for i in range(5)])
        krebs(c,CX-330,CY+70,.80,lw=lw,**k);kroete(c,CX+330,CY+56,.62,lw=lw,dr=-.8,px=-1.,py=-.4-(h>100)*.5,lid=.3 if h<200 or T>=P[3] else 0.,muetz=2)
    return kam('innen',1.16,1960,640,f)
# ------------------------------------------------------------------ 7 snip
def gross(c,k,X=960,Y=840,s=4.2,lw=5.4,umhang=1):
    c.save();c.translate(X,Y);c.scale(s,s);G=Tu(c,lw/s)
    G.form([(glatt([(-46,70,0),(-52,150),(-60,300,0),(60,300,0),(52,150),(46,70,0)]),LA)],[(pfad([(-28,40),(28,40),(34,320),(-34,320)]),LAB)]);umhang and G.form([(glatt([(-58,96),(0,112),(58,96),(62,122),(0,142),(-62,122)]),'#F4F7F4')]);lama_kopf_f(G,0,0,k.pop('a',0),1.,**{'muetz':0,**k});c.restore()
def s7(T):
    t=two(T);SN=22;AU=44
    k=Sp(dict(pony_=104.,schief=0.,lid=1.,px=0.,py=0.,cu=.2,br=0.,wind=0.),[(SN,dict(pony_=13.,schief=1.),1),(AU,dict(lid=.55),2),(AU+4,dict(lid=1.),2),(AU+8,dict(lid=0.,cu=0.),2)]).at(T if SN-1<=T<SN+3 else t);z=Sp(dict(x=2300.,y=300.,o=0.),[(4,dict(x=1560.,y=440.),6,'hau'),(11,dict(o=1.),3,'pop'),(16,dict(o=.4),1),(18,dict(o=1.),2),(SN,dict(o=0.,x=1500.),1),(SN+16,dict(x=2560.,y=240.),5,'rein')]).at(T)
    def f(c,lw):
        gross(c,dict(k));G=Tu(c,5.4)
        if T>=SN:                                                   # it comes off in one piece
            v=T-SN;y=v*v*2.0;c.save();c.translate(960,500+y);c.rotate(-v*1.3);c.scale(4.2,4.2);g=Tu(c,5.4/4.2);g.form([(glatt([(-74,-12,0),(0,-18),(78,-12,0),(80,50),(62,84,0),(50,46),(40,92,0),(24,50),(14,96,0),(0,52),(-16,94,0),(-28,50),(-42,90,0),(-52,46),(-68,82,0),(-80,40)]),HA)]);[g.strich([(u,-6),(u*1.02,30),(u*1.04,62)],g.lw*.6,HAS) for u in(-56,-28,0,28,56)];c.restore()
        zange(G,z['x'],z['y'],pi+.12,z['o'],3.0,-1);G.form([(schlauch([(z['x']+30,z['y']-6),(z['x']+260,z['y']-60),(z['x']+800,z['y']+120)],[52,56,60]),KB_)],offen=[(z['x'],z['y'],84)])
        if SN<=T<SN+4: [G.strich([pol((1130,480),g,330+20*(T-SN)),pol((1130,480),g,440+34*(T-SN))],7) for g in(-1.1,-.75,-.4,.5,.85)]
    return kam('glut2',1.,960,540,f,lz=1)
# ------------------------------------------------------------------ 8 well
def im_spiegel(c,f): c.save();c.clipPath(pfad([(240,-60),(1860,-60),(1864,890),(236,894)]),skia.ClipOp.kIntersect,True);f();c.restore()
def s8(T):
    t=two(T);k=Sp(dict(pony_=13.,schief=1.,px=0.,py=0.,lid=0.,cu=0.,br=0.,unten=0.),[(40,dict(py=-1.),2),(52,dict(py=0.,lid=.2),2),(66,dict(px=-.9,py=.3),2),(80,dict(px=0.,py=0.,cu=-1.2,lid=.1,unten=.14,an=-1.,br=6.),3)]).at(t);weg=T>=34
    kr=Sp(dict(mund=.5,lid=.4,px=-1.,py=-.1,al=[(-120,-176),(-200,-190),(-240,-280)],zl=.3,zr=.3,br=4.),[(60,dict(mund=0.,lid=.1,px=-1.),2),(88,dict(al=[(-120,-176),(-200,-240),(-190,-360)],zl=0.,br=10.),3,'pop')]).at(t);p=Sp(dict(px=1.,py=-.6,lid=0.,mund=0.,cu=0.,sq=1.,br=8.),[(48,dict(sq=1.05,cu=-.5,lid=.1),2),(56,dict(sq=1.08,px=.2,py=-1.),2)]).at(t);z=(2.5 if (T//2)%2 else -2.5) if 56<=T<96 else 0
    def f(c,lw):
        def r():
            c.save();c.translate(-60,118);c.scale(.62,.62);c.translate(560,0)
            for x,w in SI: stuhl(c,x,880,.9,lw)
            q=dict(px=1. if not weg else -.9,py=0. if not weg else -.5,lw=lw);walross(c,640,866,.68,**q);igel(c,872,862,.8,**q);strauss(c,1090,866+(0),.68,heft=1,**{**q,'py':-.3 if not weg else .9});maus(c,1290,862,.92,**q);c.restore()
            lama_f(c,1050,1180,1.16,dict(muetz=0,**k),lw=lw,umhang=1);krebs(c,1520,1070,.95,lw=lw,dr=-.7,**kr);kroete_sitz(c,540+z,1040,1.0,0,lw=lw,dr=.6,muetz=2,ar=[(120,-112),(186,-118),(206,-66),(150,-20)],hr='haengt',**p)
        im_spiegel(c,r)
    return kam('spiegel',1.16,1040,500,f)
# ------------------------------------------------------------------ 9 one drop
def s9(T):
    t=two(T);A1,A2=30,78
    if A1<=T<A2:                                                 # plink
        v=T-A1;TR,WA=16,24;k=Sp(dict(pony_=13.,schief=1.,px=0.,py=-1.,lid=0.,cu=-.6,br=4.),[(WA,dict(pony_=30.,schief=0.),4,'pop'),(WA+8,dict(py=0.,cu=1.4,lid=.1),3,'pop')]).at(v if WA<=v<WA+6 else two(v))
        def f(c,lw):
            gross(c,dict(k));G=Tu(c,5.4);y=min(196,40+(v-8)**2*2.6) if v>8 else 40
            G.form([(schlauch([(1180,-60),(1010,-20),(964,10)],[40,26,12]),'#DCEBE6')]);v<TR and G.form([(glatt([(960,y-34,0),(978,y+4),(960,y+22),(942,y+4)]),'#8FCB6A')],lw=4.6);TR<=v<TR+5 and [G.strich([pol((960,330),g,40+10*(v-TR)),pol((960,330),g,70+18*(v-TR))],5.4,'#5E8F43') for g in(-2.7,-2.1,-1.57,-1.,-.4)]
            if WA<=v<WA+5: [G.strich([pol((960,520),g,440),pol((960,520),g,500+14*(v-WA))],6.) for g in(-2.7,-2.2,-.95,-.45)]
        return kam('glut2',1.,960,540,f,lz=1)
    if T<A1: k=Sp(dict(al=[(-120,-176),(-200,-200),(-230,-300)],ar=[(120,-176),(190,-200),(180,-320)],zl=.2,zr=.25,px=1.,py=-.2,lid=.3,br=0.,mund=0.),[(8,dict(px=-.2,py=-.9,lid=.05,br=8.),2),(18,dict(mund=.4,lid=.4,px=1.,py=0.),2)]).at(t)
    else: v=T-A2;k=Sp(dict(al=[(-120,-176),(-200,-200),(-230,-300)],ar=[(120,-176),(190,-200),(230,-290)],zl=.9,zr=.3,px=1.,py=0.,lid=.2,br=6.,mund=0.),[(8,dict(zl=.12,lid=.5,br=-2.),3,'pop'),(16,dict(zl=.3),1),(19,dict(zl=.1),1)]).at(two(v))
    def g_(c,lw):
        sessel(c,CX,CY,.9,60,lw);lama_f(c,CX,CY-.9*210+4,.62,dict(pony_=13. if T<A1 else 26.,schief=1. if T<A1 else 0.,muetz=0,px=-.9,py=.2,lid=.1 if T<A1 else .4,cu=-1. if T<A1 else 1.),lw=lw,umhang=1);krebs(c,CX-330,CY+70,.80,lw=lw,**k);e=(CX-330+.8*k['ar'][-1][0],CY+70+.8*k['ar'][-1][1]);flasche(c,e[0]+6,e[1]-60 if T<A1 else e[1]-60,.72,0,1.,lw);kroete(c,CX+330,CY+56,.62,lw=lw,dr=-.8,px=-1.,py=-.3,lid=.2 if T<A1 else .05,muetz=2,br=0. if T<A1 else 6.)
    return kam('innen',1.42,1850,660,g_)
# ------------------------------------------------------------------ 10 more is more
def hocker(c,x,y,o,lw):
    G=Tu(c,lw);[G.form([(schlauch([(x+u*.5,o+10),(x+u,y)],8),'#A5795A')]) for u in(-56,0,56)];G.form([(glatt([(x-74,o-14,0),(x+74,o-14,0),(x+70,o+14,0),(x-70,o+14,0)]),'#C98F5E')])
def s10(T):
    t=two(T);G1=66;G2=110
    if G1<=T<G2:
        v=T-G1;voll=1-lin(6,38,v)
        def f(c,lw):
            c.save();gross(c,dict(pony_=30.,px=0.,py=0.,lid=1. if v<30 else .3,cu=.6),Y=1230,s=4.0);c.restore();G=Tu(c,5.4);x,y=940,330
            if 5<=v<40: w=30*(1-.6*lin(30,40,v));G.form([(glatt([(x-w*.6,y,0),(x-w,y+90),(x-w*.8+4*sin(v*1.9),y+300),(x-150,y+366),(x-210,y+470,0),(x-120,y+430),(x-60,y+520,0),(x,y+420),(x+70,y+530,0),(x+120,y+420),(x+214,y+474,0),(x+150,y+360),(x+w*.8+4*sin(v*2.3),y+300),(x+w,y+90),(x+w*.6,y,0)]),'#8FCB6A')]);G.strich([(x-6,y+40),(x-10,y+200),(x-6,y+290)],3.6,'#D6EEC0')
            flasche(c,960,-60+6*sin(v*1.4)*(v>5),3.2,174,voll,5.4,stopf=0);P=[(400,1140),(300,700),(420,240),(830,60)];arm(G,P,58,KRO,'faust',ha=-.3,offen=0,hs=3.6)
            q=lin(14,40,v)                                           # a bit runs down
            if q>0: X,Y=lerp(840,470,q),lerp(120,190,q)+30*sin(pi*q)-0;G.form([(glatt([(X+26,Y-34),(X+20,Y+14),(X-10,Y+34),(X-34,Y+8),(X-14,Y-20)]),'#8FCB6A')],lw=4.6)
        return kam('glut2',1.,960,540,f,lz=1)
    nach=T>=G2;K=Sp(dict(px=.2,py=-.9,lid=.2,br=0.,mund=0.,cu=0.,ar=[(120,-112),(186,-118),(206,-66),(150,-20)],hr='haengt',al=[(-120,-112),(-186,-118),(-206,-66),(-150,-20)],hl='haengt',dr=0.),[(12,dict(px=-1.,py=-.1,lid=.3),2),(22,dict(px=1.,py=-.1),2),(32,dict(px=.1,py=-1.,lid=.05,br=8.),2),(38,dict(al=[(-110,-130),(-200,-190),(-190,-330),(-110,-430)],hl='faust'),4,'hau'),(48,dict(al=[(-110,-130),(-210,-150),(-250,-230),(-240,-310)],px=-1.,py=-.4),4,'hau'),(54,dict(mund=.45,cu=1.,lid=.3,br=2.),2,'pop')]).at(t)
    def f(c,lw):
        sessel(c,CX,CY,.9,60,lw)
        if not nach: lama_f(c,CX,CY-.9*210+4,.62,dict(pony_=26.,muetz=0,px=0.,py=0.,lid=.45,cu=1.),lw=lw,umhang=1);X,Y=2190,CY+30;hx,hy=K['al'][-1][:2];T<40 and flasche(c,2150,590,.72,0,1.,lw);kroete(c,X,Y,.66,lw=lw,muetz=2,**K);T>=40 and flasche(c,X+.66*hx+6,Y-108*.66+.66*hy+10,.72,0,1.,lw)
        else:
            hocker(c,CX+196,CY+30,CY-262,lw);v=T-G2;lama_f(c,CX,CY-.9*210+4,.62,dict(pony_=30.,muetz=0,px=0.,py=0.,lid=.1,cu=.0),lw=lw,umhang=1);kroete_sitz(c,CX+190,CY-.9*210-40,.60,0,lw=lw,dr=-.7,muetz=2,px=-1.,py=-.3,lid=.2,mund=.3 if v<16 else 0.,al=[(-110,-130),(-190,-170),(-220,-270),(-190,-350)],hl='faust',ar=[(120,-112),(186,-118),(206,-66),(150,-20)],hr='haengt');flasche(c,CX+190-.6*194,CY-230-.6*372,.72,176,0.,lw,stopf=0)
    return kam('innen',1.62,2030,690,f)
# ------------------------------------------------------------------ 11 nothing. then something
def masse(c,lw,u,t,x=960,y=500,seed=2,n=26,R0=1500):
    """it comes from everywhere. u: 0..1"""
    G=Tu(c,lw);P=[]
    for i in range(n*2): a=2*pi*i/(n*2)-pi/2;r=(90+R0*u**1.6)*(1+(.16 if i%2 else -.10)+.10*sin(i*2.7+seed+t*.3));P.append((x+r*cos(a)*1.15,y+r*sin(a)*.86)+((0,) if i%2 else ()))
    G.form([(glatt(P),HA)]);[G.strich([(x+(60+R0*u**1.6*.3)*cos(a),y+(50+R0*u**1.6*.25)*sin(a)),(x+R0*u**1.6*.6*cos(a+.08),y+R0*u**1.6*.5*sin(a+.08)),(x+R0*u**1.6*.86*cos(a),y+R0*u**1.6*.7*sin(a))],lw*1.1,HAS) for a in np.linspace(0,2*pi,24)[:-1]]
def s11(T):
    t=two(T);EI,BE,LO=26,44,60;zit=(3+5*lin(BE,LO,T))*(1 if (T//2)%2 else -1) if T>=BE else 0;u=lin(LO,LO+12,T)
    k=Sp(dict(px=0.,py=0.,lid=.1,cu=0.,br=0.,pony_=30.),[(14,dict(px=.9,py=.2),2),(EI+3,dict(px=0.,py=-1.),2),(BE,dict(lid=0.,br=10.,cu=-1.),2),(BE+6,dict(pony_=44.),2,'pop'),(BE+11,dict(pony_=74.),2,'pop')]).at(t)
    def f(c,lw):
        gross(c,dict(k),960+zit,1010,4.0);G=Tu(c,5.4)
        if T>=EI: v=min(1,(T-EI)/3.);x,y=960+zit,428;G.strich([(x,y),(x-10,y-90*v),(x+26,y-170*v),(x+64,y-150*v),(x+50,y-116*v)],9,HA,(1,.3))
        if EI<=T<EI+5: [G.strich([pol((970,320),g,110),pol((970,320),g,150+14*(T-EI))],5.4) for g in(-2.6,-1.9,-1.2,-.5)]
        for i in range(int(12*lin(BE,LO,T))): a=-pi*(.1+.8*((i*7)%12)/12.);G.strich([(960+zit+200*cos(a),470+60*sin(a)),(960+zit+330*cos(a)+20*sin(t+i),440+260*sin(a)),(960+zit+470*cos(a),420+330*sin(a)+20*sin(t*1.3+i))],12,HA,(1,.3))
        u>0 and masse(c,5.4,u,t,960,430)
    return kam('glut',1.,960,540,f,(zit*.4,0),lz=1)
# ------------------------------------------------------------------ 12 the room fills up
def s12(T):
    t=two(T);u=lin(0,58,T);fr=CX-160-2100*u**1.15;hoch=lerp(260,560,u)
    def Y(x): k=min(1.,max(0.,(x-fr)/420.));return 1010-hoch*(k**.55)*(.92+.08*sin(x*.006+t*.3))-26*sin(x*.013-t*.35)*k
    def f(c,lw):
        tuer(c,lw,0.) if 0 else None;reihe(c,lw,1.,.0,lid=0.,ohne=[w for x,w in SI if fr<x+40]+[]);G=Tu(c,lw);X=np.linspace(max(-60,fr),2900,60);top=[(float(x),float(Y(x))) for x in X]
        for x,w in SI:                                             # they go with it
            if fr<x+40:
                xx=x-60*lin(x+40-300,x+40,2*x-fr)*0-min(500,(x+40-fr)*.28);y=Y(xx)+30;a=16*sin(t*.3+x);c.save();c.translate(xx,y);c.rotate(a);q=dict(px=-1.,py=-.4,lid=0.,lw=lw);dict(w=lambda:walross(c,0,0,.68,bart=.6,**q),i=lambda:igel(c,0,0,.8,**q),s=lambda:strauss(c,0,0,.68,heft=0,**q),m=lambda:maus(c,0,0,.92,**q))[w]();c.restore()
        c.save();c.translate(CX+60,Y(CX+60)-30);c.scale(.62,.62);lama_kopf_f(Tu(c,lw/.62),0,0,0,1.,pony_=26.,muetz=0,px=-.9,py=.2,lid=.4,cu=-.8);c.restore()
        G.form([(pfad([(fr-60,1016)]+top+[(2900,1300),(max(-60,fr)-40,1300 if fr<0 else 1090),(fr-120 if fr>0 else -60,1050)]),HA)])
        if fr>-200: [G.form([(schlauch([(fr+120,1020-60*k),(fr-20-30*k,980-90*k),(fr-120-20*k,1010-120*k+14*sin(t*.5+k)),(fr-96-20*k,1040-110*k)],[46,34,22,4]),HA)],offen=[(fr+120,1020-60*k,60)]) for k in(0,1,2)]
        for j in range(1,9): [G.strich([(x,Y(x)+j*52+10*sin(x*.01+j)) for x in np.linspace(max(-60,fr)+60+j*30+k*520,max(-60,fr)+430+j*30+k*520,7)],lw*.8,HAS) for k in range(6)]
        krebs(c,1560-900*u*.3,Y(1560-270*u)+70,.72,lw=lw,px=-1.,py=.2,lid=0.,br=14.,mund=.8,zl=1.,zr=1.,ro=-8+10*sin(t*.4),al=[(-120,-176),(-210,-210),(-250,-330)],ar=[(120,-176),(210,-210),(250,-330)]) if T>4 else None
    return kam('innen',.90,1180,620,f)
# ------------------------------------------------------------------ 13 from outside
def s13(T):
    t=two(T);RU=20;z=(3 if (T//2)%2 else -3) if 8<=T<RU else 0;u=lin(RU,RU+44,T);v=EA['raus'](u)
    def f(c,lw):
        saeule(c,1132,700,t,lw);laterne(c,1010,1064,lw);G=Tu(c,lw)
        if u>0:
            strom(G,[(1884,152),(1874,100),(1820,74),(1730,90),(1670,170),(1620,290)],[36,48,54,50,44,36],v,1,3,t);strom(G,[(1938,800),(1930,890),(1840,1000),(1600,1050),(1200,1064),(700,1056),(200,1070),(-400,1060)],[84,92,104,112,120,116,110,100],v,1,5,t,.7,7,dazu=[pfad([(1852,548),(2024,546),(2024,952),(1852,954)])]);strom(G,[(1500,760),(1490,850),(1400,950),(1120,1010),(800,1020),(300,1026),(-300,1016)],[204,176,130,110,104,100,90],v,1,8,t,.7,7,dazu=[pfad([(1296,592),(1708,590),(1708,824),(1296,826)])])
            for k,(w,h) in enumerate((('w',0),('i',1),('s',2),('m',3))):
                a=lin(RU+8+k*7,RU+60+k*7,T)
                if 0<a<1: x=lerp(1500,-300,a);y=lerp(760,900,min(1,a*4))-26*abs(sin(t*.4+k*2))-60*sin(pi*min(1,a*3));c.save();c.translate(x,y);c.rotate(14*sin(t*.4+k));q=dict(px=-1.,py=-.3,lid=0.,lw=lw);dict(w=lambda:walross(c,0,0,.62,bart=.7,**q),i=lambda:igel(c,0,0,.74,**q),s=lambda:strauss(c,0,0,.62,heft=0,mund=1.,**q),m=lambda:maus(c,0,0,.9,wind=1.,**q))[w]();c.restore()
            b=lin(RU+2,RU+36,T)
            if 0<b<1: c.save();c.translate(lerp(1880,1000,b),lerp(300,900,b)-460*sin(pi*b));c.rotate(-300*b);kroete_sitz(c,0,80,.56,0,lw=lw,muetz=2,mund=.8,px=0.,py=0.,br=10.,al=[(-118,-140),(-190,-190),(-180,-260),(-200,-330)],ar=[(118,-140),(190,-190),(180,-260),(200,-330)],hl='offen',hr='offen');c.restore()
    return kam('aussen',.98,1440,610,f,(z,0))
# ------------------------------------------------------------------ 14 down the road, over the line
HO=600.
def strasse(c,lw,v,t,gap=0,unten=1,oben=1):
    """the hair on the road, coming towards us. v: how far down it's got (y)"""
    G=Tu(c,lw);b=lambda y:(3600+(y-HO)*-.02,40+(y-HO)*.47);Y=np.linspace(HO+2,v,26);L_=[];R_=[]
    for y in Y: x,w=b(y);k=.10*w;e=min(1.,(v-y)/(.5*w+1)+.25)**.5;L_.append((x-w*e-k*sin(y*.03+t*.2),y));R_.append((x+w*e+k*sin(y*.027+2+t*.2),y))
    x,w=b(v);F=[(pfad(L_+R_[::-1]),HA)]
    if v<1250: F+=[(schlauch([(x+w*q*.6,v-w*.35),(x+w*q*.75,v+w*.02),(x+w*(q*.8+.1*sin(t*.4+q*3)),v+w*(.20+.08*(abs(q)<.3)))],[w*.30,w*.22,3]),HA) for q in(-.8,-.1,.62)]
    def rest():
        G.form(F);[G.strich([(3600+(y-HO)*-.02+q*(40+(y-HO)*.47)+4*sin(y*.02+q*9),y) for y in np.linspace(HO+10,v-w*.2,14)],lw*(.7),HAS,(.2,.4)) for q in np.linspace(-.78,.78,9)] if v>HO+60 else None
    if not gap: rest();return
    for y0,y1,an in((0,798,oben),(934,1300,unten)):
        if an: c.save();c.clipPath(pfad([(2000,y0),(5200,y0)]+[(3900-i*40,y1-(8 if i%2 else -8)) for i in range(16)] if y1<1000 else [(2000,1300),(5200,1300)]+[(3900-i*40,y0+(8 if i%2 else -8)) for i in range(16)]),skia.ClipOp.kIntersect,True);rest();c.restore()
def glocke(c,lw,t,an=1): pfosten(c,3330,1010,84,.74,lw,bim=an,t=t,L=900)
def s14(T):
    t=two(T);v=bahn_(T,(0,HO+4),(14,HO+30,'lin'),(46,1180.,'rein'),(54,1330.,'raus'));BI=66;y=min(1040,v-60);s=max(.05,.60*(min(v,1080)-HO)/480.);k=Sp(dict(px=0.,py=.3,lid=0.,mund=.8,br=12.,dr=0.,sq=1.),[(54,dict(sq=.8),2,'hau'),(60,dict(sq=1.,mund=0.,lid=.3,br=0.),3),(BI+4,dict(px=-1.,py=-.4,lid=0.,br=10.,dr=-.7),2,'pop'),(BI+18,dict(px=0.,py=1.),2),(BI+26,dict(px=-1.,py=-.2,cu=-1.),2)]).at(t)
    def f(c,lw):
        T>=16 and strasse(c,lw*min(1.,(v-HO)/110.+.25),v,t if T<54 else 54);T<16 or kroete_sitz(c,3600-(v-HO)*.02,y,s,0,lw=lw*min(1.,s/.26),muetz=2,**{**k,**(dict(al=[(-118,-140),(-190,-190),(-180,-260),(-200,-330)],ar=[(118,-140),(190,-190),(180,-260),(200,-330)],hl='offen',hr='offen') if T<56 else dict(ar=[(120,-112),(186,-118),(206,-66),(150,-20)],hr='haengt'))});glocke(c,lw,t,1. if T>=BI else 0.)
    return kam('gleis',1.12,3600,640,f)
def s15(T):
    t=two(T);u=.034*math.exp(T*.05)
    if T<26: return Z.kam('halt',3.0,690,690,lambda c,lw:zug(c,u,lw*.55,wackel=14*sin(t*1.1)))
    v=T-26;return kam('glut2',1.,960,540,lambda c,lw:nah_kroete(c,0. if v>3 else .4,-.9,-.05,2*sin(v*2.5),t=t),lz=1)
# ------------------------------------------------------------------ 16 there's one who can
def nah_krebs(c,lid,o,j=0.,lw=5.4,br=0.):
    c.save();c.translate(960+j,1370);c.scale(3.4,3.4);krebs(c,0,0,1.,lw=lw/3.4,lid=lid,an=-1.4,br=-4.,px=0.,py=.72 if lid>.5 else 0.,al=[(-120,-176),(-190,-190),(-196,-236)],ar=[(120,-176),(190,-190),(196,-236)],zl=o,zr=o,wl=-1.35,wr=-1.79);c.restore()
def zug_seite(c,x,lw,t,frisur=0,n=2):
    """the four o'clock from the side. x: its nose. it goes to the right"""
    c.save();c.translate(x,884);G=Tu(c,lw);L=1500
    for i in range(n):
        X=-i*(L+40);i and G.form([(pfad([(X,-150),(X+44,-150),(X+44,-60),(X,-60)]),'#33363B')]);[G.form([(ell(X-L+u,-34,34),'#6F757C')],[(ell(X-L+u,-34,15),'#33363B')]) for u in(170,270,1210,1310)]
        G.form([(glatt([(X-L,-90,0),(X-L,-440,0),(X-150 if i==0 else X,-446,0)]+([(X-40,-420),(X-6,-300),(X,-180),(X,-90,0)] if i==0 else [(X,-90,0)])),ZI)],[(pfad([(X-L-20,-150),(X+20,-150),(X+20,-60),(X-L-20,-60)]),'#6F757C'),(pfad([(X-L-20,-214),(X+20,-214),(X+20,-192),(X-L-20,-192)]),'#8E3F3A')])
        [G.form([(glatt([(X-L+u,-396,0),(X-L+u+150,-396,0),(X-L+u+150,-270,0),(X-L+u,-270,0)]),'#CFE0E0')],lw=lw*.85) for u in range(70,1200,196)];G.strich([(X-L+20,-424),(X-170,-430)],lw*.6)
    G.form([(glatt([(-128,-400,0),(-52,-388),(-26,-280,0),(-128,-280,0)]),'#CFE0E0')],lw=lw*.9);G.form([(ell(-34,-160,20,26),'#FBF3CF')],lw=lw*.9)
    if frisur:
        w=sin(t*1.1);G.form([(glatt([(-330,-430,0),(-300,-520),(-200,-590),(-90,-610),(20,-560+8*w),(40,-500),(-10,-470),(-60,-500),(-70,-440),(-120,-436),(-220,-446)]),HA)]+[(schlauch([(-280,-470),(-420,-520+14*w),(-560,-500-16*w),(-660,-530+18*w)],[46,40,26,3]),HA),(schlauch([(-300,-440),(-430,-450-12*w),(-540,-440+14*w)],[30,22,3]),HA)]);[G.strich([(-300+k*20,-460-k*26),(-180+k*16,-540-k*14),(-40+k*6,-560-k*8)],lw*.7,HAS) for k in(0,1,2)];G.form([(glatt([(-60,-226),(-6,-236),(40,-210),(60,-240),(66,-200),(30,-176),(-20,-190),(-64,-196)]),HA)])
    c.restore()
def s16(T):
    t=two(T);A_=26;B_=A_+52
    if T<A_:
        z=1.-.0*T;o=0. if T<8 or 11<=T<16 or 20<=T else .9
        def f(c,lw): nah_krebs(c,.62 if T>=6 else .1,o,0);G=Tu(c,5.4);T>=18 and T<23 and [G.strich([pol((960,560),g,700),pol((960,560),g,820+20*(T-18))],7) for g in np.linspace(-2.9,-.2,8)]
        return kam('glut',1.,960,540,f,lz=1)
    if T<B_:                                                       # run
        v=T-A_;x=500+v*34
        def f(c,lw):
            G=Tu(c,lw);Y=lambda X:930-90*sin(X*.0021)-26*sin(X*.011+t*.2);X=np.linspace(x-1100,x+1300,60);G.form([(pfad([(X[0],1300)]+[(float(a),Y(a)) for a in X]+[(X[-1],1300)]),HA)]);[G.strich([(a,Y(a)+j*46+8*sin(a*.01+j)) for a in np.linspace(k*430+j*70,k*430+j*70+330,7)],lw*.8,HAS) for j in range(1,7) for k in range(int((x-1100)//430),int((x+1300)//430)+1)]
            R=random.Random(t//2)
            for i in range(16): a=R.uniform(.2,1.);X_,Y_=x-60-a*900,Y(x)-30-R.uniform(0,360)*(1-a*.3);G.strich([(X_,Y_),(X_-26,Y_+R.uniform(-14,14)),(X_-50,Y_+R.uniform(-22,22))],lw*2.2,HA,(.3,.3))
            [G.strich([(x-300-i*90,Y(x)-60-i*52),(x-640-i*110,Y(x)-56-i*52)],lw*1.1,'#FFFFFF',(.1,.1)) for i in range(5)];zz=(t//2)%2;krebs(c,x,Y(x)+6-16*abs(sin(v*.9)),.86,lw=lw,geht=v/6.,ro=9.,dr=.9,px=.9,py=.45,lid=.4,an=-1.2,br=-3.,al=[(-120,-176),(-40,-120),(130,-80)],ar=[(120,-176),(220,-200),(300,-150)],zl=.9*zz,zr=.9*(1-zz),wl=.2,wr=.3,bart=.8)
        return kam('gleis',1.15,x+180,620,f)
    v=T-B_
    if v<12 or 22<=v<30: return kam('gleis',1.9,700+v*0,640,lambda c,lw:zug_seite(c,1300+ (v%12)*150+ (0 if v<12 else 1500),lw,t),(5*sin(T*2.7),4*cos(T*2.3)))
    def f(c,lw): nah_krebs(c,.62,.9 if (T//2)%2 else 0.,5*sin(T*2.9))
    return kam('glut',1.,960,540,f,lz=1)
# ------------------------------------------------------------------ 17 now
def s17(T):
    t=two(T);SN=15;ZU=20;y=bahn_(T,(0,620.),(SN-4,700.,'rein'),(SN,800.,'rein'),(99,800.));s=max(.06,.74*(y-HO)/200.*.8+.02);hop=-190*sin(pi*lin(SN-9,SN,T));nase=2300+(T-ZU)*78;durch=T>=ZU+62;w=lin(ZU+4,ZU+10,T)*(1-lin(ZU+56,ZU+70,T))
    K=Sp(dict(px=-1.,py=-.3,lid=0.,br=12.,cu=-1.,mund=.4),[(SN,dict(px=0.,py=-1.),1),(ZU+66,dict(px=.0,py=-.2,lid=0.,mund=0.,br=6.),2),(ZU+84,dict(lid=.5,cu=.4,br=0.,px=0.,py=0.),3)]).at(t);k=Sp(dict(zl=1.,zr=1.,lid=.4,an=-1.,br=0.,px=0.,py=.4,mund=0.,al=[(-120,-176),(-200,-220),(-150,-330)],ar=[(120,-176),(200,-220),(150,-330)],wl=None,wr=None),[(SN,dict(al=[(-120,-176),(-150,-110),(-60,-60)],ar=[(120,-176),(150,-110),(60,-60)],zl=0.,zr=0.),1),(ZU+72,dict(al=[(-120,-176),(-196,-170),(-214,-250)],ar=[(120,-176),(196,-170),(214,-250)],lid=.5,an=0.),4),(ZU+80,dict(zl=.7),1),(ZU+82,dict(zl=0.),1),(ZU+86,dict(lid=.4,mund=.3,br=4.),2)]).at(T if T<SN+3 else t)
    def f(c,lw):
        G=Tu(c,lw);strasse(c,lw,1330.,54,gap=int(T>=SN),unten=0);krebs(c,3600,y+hop+8,s if T<SN else .60,lw=lw*min(1.,s/.26),bart=w,**k)
        if SN<=T<SN+6: [G.strich([pol((3600,850),g,200+12*(T-SN)),pol((3600,850),g,300+26*(T-SN))],lw*1.3) for g in np.linspace(-2.9,-.25,7)]
        if SN<=T<ZU+16: R=random.Random(2);[(lambda X,Y:G.strich([(X,Y),(X+20,Y-8),(X+44,Y+6)],lw*2.6,HA,(.3,.3)))(3340+i*24+(T-SN)*R.uniform(-4,14),870-R.uniform(0,10)*(T-SN)+.4*(T-SN)**2) for i in range(24)]
        if T>=ZU and nase-3200<4600: zug_seite(c,nase,lw,t,frisur=int(nase>3640))
        strasse(c,lw,1330.,54,gap=1,unten=1,oben=0) if T>=SN else (strasse(c,lw,1330.,54),krebs(c,3600,y+hop+8,s,lw=lw*min(1.,s/.26),**k))
        if T>=SN: pass
        kroete_sitz(c,3590+w*16,1040,.62,0,lw=lw,muetz=2 if T<ZU+20 else 1,ro=5*w+w*2*sin(t*1.3),ar=[(120,-112),(186,-118),(206,-66),(150,-20)],hr='haengt',**{**K,'lid':1. if w>.5 else K['lid']});glocke(c,lw,t,1. if T<ZU+60 else 0.)
        if ZU+20<=T<ZU+34: v=T-ZU-20;c.save();c.translate(3600+v*70,820-v*30+v*v*1.4);c.rotate(v*20);muetze(G,0,0,.62);c.restore()
        R=random.Random(5)                                          # it goes on snowing for a bit
        if T>=ZU+30:
            for i in range(26): v=T-ZU-30-i*1.5;X=2900+R.uniform(0,1500)+30*sin(v*.09+i);Y=180+v*R.uniform(6,10);v>0 and Y<1120 and G.strich([(X,Y),(X+12*cos(v*.12+i),Y+6),(X+26*cos(v*.12+i),Y+2)],lw*1.5,HA,(.3,.3))
        if w>0: [G.strich([(2800+((i*331+T*190)%1700),420+i*70),(2800+((i*331+T*190)%1700)+260,414+i*70)],lw*.9,'#FFFFFF',(.1,.1)) for i in range(9)]
    return kam('gleis',1.12,3600,640,f,(7*w*sin(T*2.8),5*w*cos(T*2.4)))
# ------------------------------------------------------------------ 18 everybody got something
def nackt(c,x,y,s,lw,px=0.,py=0.,lid=.1):
    """so that's what was underneath"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);C='#E7B7A6';[G.form([(schlauch([(sg*12,-10),(sg*14,16)],7),C)]) for sg in(-1,1)];[G.form([(ell(sg*24,22,24,10),'#C98F77')]) for sg in(-1,1)];G.form([(glatt([(0,-112),(-30,-98),(-36,-60),(-34,-20),(0,0),(34,-20),(36,-60),(30,-98)]),C)]);G.form([(glatt([(-40,-40),(-10,-52),(34,-44),(44,-26),(10,-14),(-30,-20)]),'#8FB34C')]);G.strich([(-34,-34),(0,-34),(38,-32)],G.lw*.6);[G.form([(schlauch([(sg*32,-66),(sg*46,-46),(sg*26,-34)],7),C)]) for sg in(-1,1)];auge(G,-13,-90,14,px,py,lid,0,C,pu=.22);auge(G,14,-91,15,px,py,lid,0,C,pu=.22);G.form([(ell(0,-68,14,11),'#8C5A50')]);G.strich([(-2,-112),(4,-128),(14,-126)],G.lw*.8);c.restore()
def perue(c,x,y,s,art,lw,t=0):
    """what stayed on them"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s)
    P={'w':[(-104,-250,0),(-116,-330),(-60,-392),(20,-398),(96,-350),(110,-250,0),(84,-300,0),(52,-318),(20,-300,0),(-10,-322),(-40,-302,0),(-70,-312)],'i':[(-84,-40,0),(-116,-140),(-90,-230),(0,-262),(90,-230),(116,-140),(84,-40,0),(64,-120),(50,-158,0),(0,-176),(-50,-158,0),(-64,-120)],'s':[(-20,-470,0),(-90,-470),(-140,-560),(-90,-660),(10,-690),(110,-650),(150,-560),(100,-470),(30,-470,0),(0,-486)],'m':[(-34,-94,0),(-70,-190),(-60,-320),(20,-420),(120,-380),(104,-290),(60,-280,0),(70,-190),(36,-92,0),(0,-106)]}[art];G.form([(glatt(P),HA)]);xs=[p[0] for p in P];ys=[p[1] for p in P];cx=(min(xs)+max(xs))/2;w=(max(xs)-min(xs))/2
    [G.strich([(cx+w*u*.4,min(ys)+18),(cx+w*u*.8,min(ys)+(max(ys)-min(ys))*.3),(cx+w*u*.86,min(ys)+(max(ys)-min(ys))*.5)],G.lw*.65,HAS) for u in(-.9,-.45,.45,.9)];c.restore()
def s18(T):
    t=two(T);px,py=Sp(dict(px=0.,py=0.),[(16,dict(px=0.,py=-1.),2),(30,dict(px=0.,py=0.),2),(46,dict(px=.9,py=.5),2)]).at(t).values();li=.4 if T<16 or T>=30 else 0.
    def f(c,lw):
        for x,w,fn,s,y in((560,'w',walross,.80,1010),(860,'i',igel,.92,1010),(1120,'s',strauss,.74,980),(1370,'m',maus,1.05,1040)): fn(c,x,y,s,px=px,py=py,lid=li,lw=lw,**(dict(heft=0) if w=='s' else dict(tolle=.2) if w=='m' else dict(wickler=0) if w=='i' else {}));perue(c,x,y,s,w,lw,t)
        nackt(c,1600,1050,.9,lw,px=px if T<46 else 0.,py=py if T<46 else 0.,lid=0. if 46<=T<72 else li);saeule(c,1132,700,0,lw) if 0 else None
    return kam('aussen',1.24,1080,770,f)
# ------------------------------------------------------------------ 19 the bit that ran down
def handhaar(G,x,y,L,t=0,sg=1,a=0.):
    c=G.c;c.save();c.translate(x,y);c.rotate(a);G.form([(glatt([(-24,-10,0),(-30,L*.4),(-34,L*.86),(-24,L,0),(-14,L*.88),(-6,L*1.06,0),(4,L*.9),(14,L*1.04,0),(22,L*.86),(32,L*.96,0),(32,L*.4),(24,-10,0),(0,-18)]),HA)]);[G.strich([(u*.6,4),(u,L*.4),(u*1.1,L*.76)],G.lw*.62,HAS) for u in(-18,-4,12,22)];c.restore()
def s19(T):
    t=two(T);HE,SI_,KO,VO,EN=44,62,120,156,212
    K=Sp(dict(px=.1,py=.2,lid=.46,cu=.1,br=0.,mund=0.,al=KB['al'],hl='haengt',hal=None,vorn=0,ro=0.),[(HE,dict(al=[(-110,-130),(-190,-120),(-230,-210),(-216,-300)],hl='offen',hal=-1.5),5,'pop'),(SI_,dict(px=-1.,py=-.1,lid=0.,br=10.,cu=-.6),2,'pop'),(SI_+18,dict(px=0.,py=0.,lid=.3,br=0.),2),(KO,dict(al=[(-110,-130),(-210,-190),(-180,-360),(-40,-352)],hal=.2,cu=.4,lid=.2,px=0.,py=-1.),5,'hau'),(KO+12,dict(lid=.5,px=0.,py=0.,cu=1.2),3,'pop')]).at(t)
    k=Sp(dict(px=0.,py=.2,lid=.46,cu=.1,br=0.,dr=0.),[(SI_+6,dict(px=-1.,py=.5,lid=.05,dr=-.7,br=6.),2,'pop'),(KO+16,dict(lid=.4,br=0.),2),(KO+28,dict(cu=1.2,a=6.),3),(KO+32,dict(a=0.),3),(VO+20,dict(px=0.,py=.2,dr=0.,cu=.3),3)]).at(t)
    def f(c,lw):
        sofa(c,1250,1120,1.,lw);becher(c,1662,828,.8,lw);T<VO and vogel(c,1560,722,.95,0.,px=.6 if T<KO+8 else -1.,py=.1 if T<KO+8 else -.3,lid=.3 if T<KO+8 else 0.,lw=lw);LF(c,lw,dict(pony_=28.,**k));q=dict(K);auf=T>=KO+3
        auf and q.update(muetz=0);TO(c,lw,**q);hx,hy=K['al'][-1][:2];c.save();c.translate(KX,KY);c.scale(KS,KS);G=Tu(c,lw/KS)
        if not auf: L=128;(T>=HE and handhaar(G,hx+2,hy+4,L,t)) or (T<HE and None)
        else:                                                       # and now he's got some, too
            H=glatt([(-96,-300,0),(-124,-360),(-96,-420),(-30,-452),(50,-446),(116,-404),(132,-340),(112,-292,0),(92,-318),(74,-344,0),(56,-318),(36,-350,0),(8,-326),(-14,-352,0),(-36,-324),(-58,-348,0),(-76,-320)]);G.form([(H,HA)]);[G.strich([(u*.5,-436),(u*.86,-400),(u,-358)],G.lw*.65,HAS) for u in(-90,-50,-8,40,84)];muetze(G,14,-440,.62,-4,1)
        c.restore()
        if T>=VO: v=lin(VO,VO+14,T);x,y=lerp(1560,KX-34,v),lerp(722,KY-KS*436,v)-120*sin(pi*v);vogel(c,x,y+8*(v>=1),.95,0.,px=.0 if v>=1 else -1.,py=.2,lid=.5 if v>=1 else 0.,fl=int(v<1),lw=lw)
    if T>=EN: return np.zeros((1080,1920,3),np.uint8)
    if SI_+6<=T<SI_+36: return kam('halt',2.9,930,700,f)
    return kam('halt',1.36,1290,690,f)
SZ=[(s1,132),(s2,106),(s3,132),(s4,78),(s5,98),(s6,82),(s7,66),(s8,108),(s9,112),(s10,138),(s11,72),(s12,62),(s13,84),(s14,100),(s15,42),(s16,108),(s17,120),(s18,80),(s19,222)]
AB=np.concatenate([[0],np.cumsum([n for _,n in SZ])]).astype(int);N=int(AB[-1])
def frame(t): i=int(np.searchsorted(AB,t,'right')-1);return SZ[i][0](t-int(AB[i]))
def main(name,datei):
    a1=sys.argv[1]
    if a1=='plan': print(N,round(N/24,1),[(f.__name__,int(a)) for (f,_),a in zip(SZ,AB)])
    elif a1=='all': n=2;ps=[subprocess.Popen([sys.executable,datei,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}{name}_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+name+'.txt','w').write(''.join(f"file '{name}_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+name+'.txt','-c','copy',OUT+name+'.mp4'])
    elif a1=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(a1);R_=[];import traceback
        nm={f.__name__:int(a) for (f,_),a in zip(SZ,AB)}
        for d in sys.argv[2:]:
            q=nm[d.split(':')[0]]+int(d.split(':')[1]) if ':' in d else int(d)
            try: a=cv2.resize(np.ascontiguousarray(frame(q))[...,::-1].copy(),(w,w*9//16),interpolation=3)
            except Exception: print(d);traceback.print_exc(limit=-3);a=np.zeros((w*9//16,w,3),np.uint8)
            cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
if __name__=='__main__': main('haare',__file__)
