"""schluck.py: it eats lamps. python3 schluck.py -> /tmp/schluck.jpg
All black, so one draws its edges instead of its lines: the rim's violet, the eyes shine, and one can see through its stomach what it's had"""
from mila import *
SK,SKH,SKD,RI,ZA='#2A2150','#3E3078','#130E2A','#A07CF0','#F3EBD6'
def birne(G,x,y,a,s=1.,an=1.):
    """one of the things it's had"""
    c=G.c;c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);g=Zt(c,G.lw/s*.8);an>.3 and schein(c,0,-10,60,'#FFD77A',.45*an);g.form([(glatt([(-9,14,0),(-12,0),(-20,-16),(-14,-34),(0,-40),(14,-34),(20,-16),(12,0),(9,14,0)]),mix('#5A6488','#FFF0B8',an))],flach=1);g.form([(glatt([(-9,14,0),(9,14,0),(7,28,0),(-7,28,0)]),'#8A94AE','#4A5272')]);c.restore()
def bauch(G,P,an,t=0,n=6,seed=2):
    """P: the outline of the window in its stomach. an: how full"""
    c=G.c;p=glatt(P);b=p.getBounds();X,Y,W,H=b.centerX(),b.centerY(),b.width(),b.height()
    if an<.03: return
    schein(c,X,Y,max(W,H)*1.15*(.7+.5*an),'#FF8A2A',.34*an);G.f(p,mix(SKD,'#D8611E',an));c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);G.f(schieb(ell(X,Y,W*.44,H*.42),0,H*.02),mix(SKD,'#FF9A2E',an));G.f(ell(X,Y+H*.04,W*.31,H*.29),mix(SKD,'#FFC95A',an));R=random.Random(seed)
    for i in range(n): u,v=R.uniform(-.30,.30),R.uniform(-.22,.32);birne(G,X+u*W+3*sin(t*.13+i),Y+v*H+4*sin(t*.17+i*2),R.uniform(-150,150),W/330.*R.uniform(.8,1.15),an)
    c.restore()
def auge_s(G,x,y,w,h,g='boes',zu=0.,sg=1,cl='#F9F2B0'):
    """no pupil. one doesn't know where it's looking, and that's the point"""
    if g=='zu' or zu>.9: G.strich([(x-w,y),(x,y+h*.5),(x+w,y)],G.lw*2.2,RI);return
    P=dict(boes=[(-1,-.7*sg-.1,0),(0,-.30),(1,.7*sg-.1,0),(.7,.75),(-.3,.8)] if 0 else [(-1.,(.30 if sg<0 else -.95),0),(.0,-.42),(1.,(-.95 if sg<0 else .30),0),(.66,.62),(0.,.86),(-.66,.62)],rund=[(-.8,0),(-.5,-.85),(.0,-1.),(.5,-.85),(.8,0),(.5,.85),(0,1.),(-.5,.85)],muede=[(-1.,.05,0),(0,-.18),(1.,.05,0),(.6,.72),(0,.88),(-.6,.72)],trau=[(-1.,(-.75 if sg<0 else .30),0),(.0,-.42),(1.,(.30 if sg<0 else -.75),0),(.66,.72),(0.,.92),(-.66,.72)])[g]
    P=[(x+p[0]*w,y+p[1]*h*(1-zu))+tuple(p[2:]) for p in P];schein(G.c,x,y,w*2.6,'#F2E48A',.34);G.f(glatt(P),cl);G.f(schieb(glatt([(x+(p[0]-x)*.62,y+(p[1]-y)*.62)+tuple(p[2:]) for p in P]),0,h*.06),'#FFFFFF')
def pranke(G,x,y,a,s=1.,art='offen',sg=1,cl=SK):
    """three fat fingers and a thumb"""
    P=lambda L:glatt(drehen([(x+u*s,y+v*sg*s)+tuple(r) for u,v,*r in L],a,(x,y)));T=lambda L,r:schlauch(drehen([(x+u*s,y+v*sg*s) for u,v in L],a,(x,y)),[q*s for q in r])
    F=dict(offen=[([(20,-34),(66,-58),(112,-54)],(23,21,13)),([(30,-4),(84,-10),(132,-2)],(24,22,13)),([(20,28),(68,42),(110,58)],(23,21,13)),([(-8,-42),(6,-82),(38,-108)],(20,18,12))],stuetz=[([(20,-30),(62,-40),(92,-18)],(23,21,12)),([(26,0),(76,-4),(104,18)],(24,22,12)),([(18,28),(60,32),(86,48)],(23,21,12)),([(-10,-36),(10,-66),(44,-66)],(20,17,11))],faust=[([(26,-32),(62,-30),(54,-6)],(25,24,20)),([(30,0),(68,4),(56,22)],(25,24,20)),([(20,30),(56,36),(44,50)],(23,22,18)),([(-4,-40),(34,-62),(58,-44)],(20,19,16))])[art]
    G.form([(P([(-30,-34,0),(6,-46),(38,-32),(42,20),(16,44),(-28,34,0)]),cl,SKD)]+[(T(L,r),cl,SKD) for L,r in F],lw=G.lw*.6)
def arm_s(G,P,R,h='offen',ha=None,hs=1.,sg=1,cl=SK): e,q=P[-1],P[-2];G.form([(schlauch(P,R),cl,SKD)],lw=G.lw*.6);pranke(G,e[0],e[1],ha if ha is not None else grad_(atan2(e[1]-q[1],e[0]-q[0])),hs,h,sg,cl)
def maul_s(G,P,o=(8,46),u=(7,38),zunge=1,seed=1):
    """P: [corner, along the top, corner, along the bottom]: two lists of points"""
    O,U=P;p=glatt([(*O[0],0)]+[q for q in O[1:-1]]+[(*O[-1],0)]+[q for q in U[1:-1][::-1]]);G.f(p,'#3A0F2E');c=G.c;c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);b=p.getBounds();zunge and (G.f(ell(b.centerX(),b.bottom()+b.height()*.08,b.width()*.34,b.height()*.40),'#9A3A5E'),G.f(ell(b.centerX()-b.width()*.05,b.bottom()+b.height()*.14,b.width()*.24,b.height()*.36),'#C9587A'));R=random.Random(seed)
    for L,(n,h),sg in((O,o,1),(U,u,-1)):
        Q=bogen(L,10);m=len(Q)
        for i in range(n): a,b_=Q[int((m-1)*i/n)],Q[int((m-1)*(i+1)/n)];k=h*R.uniform(.7,1.15)*(1-.35*abs(i-(n-1)/2.)/n);G.f(glatt([(a[0],a[1]-6*sg,0),((a[0]+b_[0])/2-4,(a[1]+b_[1])/2+k*sg,0),(b_[0],b_[1]-6*sg,0)]),ZA);G.f(pfad([((a[0]+b_[0])/2-4,(a[1]+b_[1])/2+k*sg),(b_[0],b_[1]-6*sg),((a[0]+2*b_[0])/3,(a[1]+2*b_[1])/3-6*sg)]),'#A892A8')
    c.restore();G.c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(RI),Style=skia.Paint.kStroke_Style,StrokeWidth=G.lw*.9))
def schluck(c,x,y,s,D,lw=3.4,fl=0,t=0,an=1.,li=(-.5,-.86),rand=(9,RI),g='boes',schatten_=1,vor=None,zu=0.):
    """D: rum the outline, bau the window, al ar arms, bl br legs, aug two eyes with sizes, mund (top, bottom) or None"""
    k_=sin(t*.13);D={**D,'rum':[(p[0]*(1+.016*k_),p[1]*(1+.012*k_))+tuple(p[2:]) for p in D['rum']],'aug':[(X,Y*(1+.012*k_),w,h) for X,Y,w,h in D['aug']]}
    if (t+11)%74<4 and zu<.1 and g!='boes': zu=.85
    c.save();c.translate(x,y);schatten_ and c.drawOval(skia.Rect.MakeLTRB(-330*s,-26*s,330*s,26*s),skia.Paint(AntiAlias=True,Color=col('#05050F',.5)));fl and c.scale(-1,1);c.scale(s,s);G=Zt(c,lw/s,li,.26,rand)
    for P,R,h,ha,hs,sg in D.get('hinten',()): arm_s(G,P,R,h,ha,hs,sg,'#1F1840')
    for q in D.get('beine',()): G.form([(schlauch(q,[62,50,40],(1,0)),SK,SKD)],lw=G.lw*.6);e=q[-1];G.form([(glatt([(e[0]-46,e[1]-14,0),(e[0]+36,e[1]-16,0),(e[0]+92,e[1]+20),(e[0]+96,e[1]+36,0),(e[0]-54,e[1]+36,0)]),SK,SKD)],lw=G.lw*.6)
    G.form([(glatt(D['rum']),SK,SKD)],lw=G.lw*.6,dk=[(glatt(p),SKD) for p in D.get('dk',())],hell=[(glatt(p),SKH) for p in D.get('he',())]);D.get('bau') and bauch(G,D['bau'],an,t);D.get('mund') and maul_s(G,D['mund'],*D.get('zahn',((8,46),(7,38))))
    for i,(X,Y,w,h) in enumerate(D['aug']): auge_s(G,X,Y,w,h,g,zu,-1 if i else 1)
    vor and vor(G)
    for P,R,h,ha,hs,sg in D.get('vorn',()): arm_s(G,P,R,h,ha,hs,sg)
    c.restore()
# standing, and very pleased with itself
S0=dict(rum=[(-120,-40),(-190,-150),(-230,-300),(-250,-450),(-190,-580),(-90,-650),(-60,-720,0),(-20,-664),(40,-664),(96,-730,0),(110,-650),(210,-580),(262,-450),(236,-300),(200,-150),(140,-40),(0,-10)],bau=[(-110,-110),(-140,-220),(-96,-320),(10,-350),(120,-318),(152,-220),(118,-110),(0,-70)],hinten=[([(210,-500),(360,-420),(390,-240),(360,-90)],[62,66,58,44],'stuetz',90,1.15,-1)],vorn=[([(-226,-450),(-370,-400),(-400,-240),(-360,-90)],[66,70,62,46],'stuetz',90,1.2,1)],beine=[[(-90,-80),(-130,-60),(-120,-36)],[(110,-80),(150,-60),(130,-36)]],aug=[(-70,-520,50,30),(84,-520,50,30)],mund=([(-150,-430),(-70,-404),(10,-398),(100,-404),(170,-436)],[(-150,-430),(-80,-372),(10,-356),(104,-374),(170,-436)]),zahn=((9,22),(8,18)))
# roaring at us
S1=dict(rum=[(-150,-30),(-260,-140),(-330,-330),(-350,-520),(-260,-680),(-130,-740),(-110,-830,0),(-40,-752),(40,-752),(120,-836,0),(140,-740),(270,-680),(360,-520),(336,-330),(260,-140),(150,-30),(0,-10)],aug=[(-120,-640,70,34),(126,-640,70,34)],mund=([(-250,-540),(-120,-566),(0,-572),(130,-566),(256,-540)],[(-250,-540),(-240,-320),(-130,-150),(0,-110),(130,-150),(246,-320),(256,-540)]),zahn=((10,86),(9,74)),hinten=[([(-280,-520),(-470,-600),(-560,-760)],[70,64,46],'offen',-110,1.4,1),([(290,-520),(480,-600),(570,-760)],[70,64,46],'offen',-70,1.4,-1)],beine=[[(-110,-70),(-170,-50),(-150,-36)],[(120,-70),(180,-50),(160,-36)]])
def lauf_s(i):
    """on its knuckles, to the right. four drawings"""
    i%=4;A=[dict(d=0,sx=1.18,sy=.88,v=[(330,-40),(410,-60)],h=[(-250,-60),(-330,-70)]),dict(d=-50,sx=1.02,sy=1.04,v=[(180,-20),(240,-90)],h=[(-60,-30),(20,-60)]),dict(d=20,sx=.90,sy=1.12,v=[(80,-10),(40,-20)],h=[(140,-20),(220,-30)]),dict(d=-20,sx=1.06,sy=.96,v=[(260,-150),(360,-190)],h=[(-120,-10),(-160,-20)])][i];d,sx,sy=A['d'],A['sx'],A['sy'];q=lambda P:[(p[0]*sx,p[1]*sy+d)+tuple(p[2:]) for p in P];(a,b),(e,f)=A['v'],A['h']
    return dict(rum=q([(-250,-110),(-300,-230),(-250,-370),(-110,-460),(40,-500),(70,-580,0),(120,-512),(190,-560,0),(210,-486),(300,-420),(330,-320),(270,-220),(120,-150),(-60,-90)]),bau=q([(-160,-130),(-190,-230),(-130,-310),(-10,-320),(90,-260),(80,-170),(-30,-120)]),aug=[(q([(170,-396)])[0]+(38,26)),(q([(272,-388)])[0]+(34,26))],mund=(q([(110,-318),(190,-306),(270,-306),(330,-330)]),q([(110,-318),(190,-250),(270,-240),(330,-330)])),zahn=((6,30),(5,24)),hinten=[([q([(190,-330)])[0],(a[0]+40,-190+d*.5),(b[0]+30,b[1]-20)],[58,54,42],'stuetz',60,1.05,-1)],vorn=[([q([(40,-270)])[0],(a[0]-60,-200+d*.5),(b[0]-70,b[1])],[66,62,46],'stuetz',60,1.15,1)],beine=[[q([(-180,-150)])[0],((e[0]-180)/2-20,-90),(f[0],f[1]-0)]])
# asleep, or nearly, and round something small
S2=dict(rum=[(-300,-20),(-390,-130),(-390,-290),(-280,-410),(-120,-440),(-90,-510,0),(-40,-440),(20,-430),(50,-500,0),(96,-410),(200,-330),(290,-240),(360,-120),(330,-20),(0,0)],bau=[(-20,-50),(-20,-150),(60,-220),(170,-180),(220,-90),(160,-34)],aug=[(-170,-300,44,22),(-50,-296,44,22)],mund=None,vorn=[([(-300,-170),(-250,-60),(-90,-40),(20,-60)],[60,60,54,42],'stuetz',6,1.05,1)],hinten=[],beine=[])
def klein(c,x,y,s,t=0,g='rund',an=0.,zit=0.,lw=3.2,fl=0,mund='o',arme=None,zu=0.):
    """the small one. it can't sleep when it's dark"""
    if (t+31)%58<4 and g=='rund': zu=.85
    c.save();c.translate(x+zit*4*sin(t*2.6),y);c.drawOval(skia.Rect.MakeLTRB(-66*s,-9*s,66*s,9*s),skia.Paint(AntiAlias=True,Color=col('#05050F',.5)));fl and c.scale(-1,1);c.scale(s,s);G=Zt(c,lw/s,(-.5,-.86),.26,(5,RI));sq=1+.03*sin(t*.2)
    [G.form([(ell(u,-8,20,11),SK,SKD)],lw=G.lw*.6) for u in(-26,28)];G.form([(glatt([(0,-4),(-52,-14),(-66,-60*sq),(-50,-108*sq),(-40,-140*sq,0),(-18,-120*sq),(16,-120*sq),(40,-142*sq,0),(50,-106*sq),(66,-58*sq),(52,-14)]),SK,SKD)],lw=G.lw*.6);bauch(G,[(-28,-16),(-32,-40),(0,-54),(32,-40),(28,-16),(0,-8)],an,t,1) if an>.05 else None
    [auge_s(G,u,-78*sq,18,20 if g=='rund' else 13,g,zu,sg) for u,sg in((-24,1),(24,-1))]
    if mund=='o': G.form([(ell(0,-48,6,7),'#3A0F2E')],lw=0,flach=1)
    elif mund=='froh': G.form([(glatt([(-16,-54,0),(0,-50),(16,-54,0),(0,-38)]),'#9A3A5E')],lw=0,flach=1);G.f(pfad([(-6,-52),(0,-44),(5,-52)]),ZA)
    elif mund=='wein': G.strich([(-14,-44),(-7,-50),(0,-45),(8,-50),(14,-44)],G.lw,RI)
    for P in arme or ([(-56,-50),(-74,-34),(-66,-16)],[(56,-50),(74,-34),(66,-16)]): G.form([(schlauch(P,[12,11,10]),SK,SKD)],lw=G.lw*.6)
    c.restore()
if __name__=='__main__':
    def f(c): c.drawPaint(skia.Paint(Color=col('#1A2350')));schluck(c,420,1000,1.15,S0,t=3);schluck(c,1350,1000,1.15,S1,t=3)
    def g(c): c.drawPaint(skia.Paint(Color=col('#1A2350')));[schluck(c,260+i*470,480,.68,lauf_s(i),t=i) for i in range(4)];schluck(c,460,1030,1.05,S2,t=2,g='muede');[klein(c,1000+i*200,1030,1.5,3,*a) for i,a in enumerate((('rund',0.,.5),('rund',1.),('zu',1.),('trau',0.)))];mila(c,1780,1030,.6)
    cv2.imwrite('/tmp/schluck.jpg',cv2.resize(np.vstack([bild(f),bild(g)]),None,fx=.8,fy=.8,interpolation=3)[...,::-1])
