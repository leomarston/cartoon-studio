"""wer6.py: the two of them once more, and this time the whole body's a new drawing every time. python3 wer6.py -> /tmp/wer6a.jpg (faces) /tmp/wer6b.jpg (running) /tmp/wer6c.jpg (together)
Everybody looks to the left, fl=1 turns them round. x,y is always the ground under them"""
from wer5 import *
rad=math.radians
def drehen(P,a,o=(0,0),l=1.):
    ca,sa=cos(rad(a)),sin(rad(a));return [(o[0]+((p[0]-o[0])*ca-(p[1]-o[1])*sa)*l,o[1]+((p[0]-o[0])*sa+(p[1]-o[1])*ca)*l)+tuple(p[2:]) for p in P]
def schatten(c,x,y,w,a=.17): c.drawOval(skia.Rect.MakeLTRB(x-w,y-w*.13,x+w,y+w*.13),skia.Paint(AntiAlias=True,Color=col('#2A2418',a)))
def aug2(G,x,y,a,b,px=0.,py=0.,cl=LA,pu=.17,lid=0.,wl=0.,unten=0.,wu=0.,zu='',glanz=0,lw=None):
    """an eye that can be angry. a,b: how wide and how high. wl: how the lid leans (its right end lower: plus)"""
    lw=lw or G.lw*.92;E=ell(x,y,a,b)
    if zu:
        G.form([(E,cl)],lw=lw);s=1 if zu=='froh' else -1
        if zu=='x': G.strich([(x-a*.6,y-b*.3,0),(x+a*.35,y,0),(x-a*.6,y+b*.3,0)],lw*1.2,glatt_=False)
        elif zu=='y': G.strich([(x+a*.6,y-b*.3,0),(x-a*.35,y,0),(x+a*.6,y+b*.3,0)],lw*1.2,glatt_=False)
        else: G.strich([(x-a*.72,y+s*b*.2),(x,y-s*b*.32),(x+a*.72,y+s*b*.2)],lw*1.2)
        return
    def in_(c):
        h=hypot(px,py);k=min(1.,1/(h+1e-6)) if h>1 else 1.;r=(a+b)/2*pu;X,Y=x+px*k*(a-r*1.08),y+py*k*(b-r*1.08);G.f(ell(X,Y,r),G.ink);glanz and (G.f(ell(X-r*.34,Y-r*.38,r*.34),'#FFFFFF'),G.f(ell(X+r*.36,Y+r*.34,r*.17),'#FFFFFF'))
        if lid>0 or wl: yy=y-b+2*b*lid;d=a*1.5*wl;G.f(pfad([(x-a*1.5,y-b*3),(x+a*1.5,y-b*3),(x+a*1.5,yy+d),(x-a*1.5,yy-d)]),cl);G.strich([(x-a*1.5,yy-d),(x+a*1.5,yy+d)],lw,spitz=(1,1))
        if unten>0: yy=y+b-2*b*unten;d=a*1.4*wu;G.f(glatt([(x-a*1.4,yy+6-d),(x,yy-b*.14),(x+a*1.4,yy+6+d),(x+a*1.4,y+b*2,0),(x-a*1.4,y+b*2,0)]),cl);G.strich([(x-a*1.2,yy+5-d*.86),(x,yy-b*.14),(x+a*1.2,yy+5+d*.86)],lw,spitz=(1,1))
    G.form([(E,'#FFFFFF')],[in_],lw=lw)
def tropfen(G,x,y,s=1.,a=0.): G.form([(glatt(drehen([(x,y-26*s,0),(x+13*s,y+3*s),(x,y+17*s),(x-13*s,y+3*s)],a,(x,y))),'#BFE0EA')],lw=G.lw*.75)
def gebiss(G,P,n=6):
    """both rows, pressed together"""
    G.form([(glatt(P),ZAH)],lw=G.lw*.85);xs=[p[0] for p in P];ys=[p[1] for p in P];x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    def f(): k=len(P)//2;o=bogen(P[:k],10);u=bogen(P[k:][::-1],10);m=(o[np.linspace(0,len(o)-1,20).astype(int)]+u[np.linspace(0,len(u)-1,20).astype(int)])/2;G.strich([tuple(p) for p in m],G.lw*.62,spitz=(1,1));[G.strich([tuple(o[int((len(o)-1)*(i+.5+.12*(-1)**i)/n)]),tuple(u[int((len(u)-1)*(i+.5+.12*(-1)**i)/n)])],G.lw*.58,spitz=(1,1)) for i in range(n)]
    G.clip(glatt(P),f)
# ------------------------------------------------------------------ the tall one: a head for every feeling
KO=[(70,60,0),(88,-10),(80,-78),(44,-116),(-4,-118),(-40,-96),(-62,-60),(-100,-50),(-142,-54),(-172,-42),(-182,-18),(-172,6),(-148,18),(-104,20),(-50,30),(-10,42),(20,62,0)]
KU=[(70,60,0),(88,-10),(80,-78),(44,-116),(-4,-118),(-40,-96),(-62,-60),(-100,-50),(-142,-54),(-172,-42),(-182,-18),(-172,4),(-148,8),(-104,8),(-50,12),(-10,20),(20,36,0)]   # with the jaw off
SCHOPF=[(88,-46,0),(100,-92),(78,-128),(34,-144),(-14,-138),(-46,-116,0),(-26,-119),(-34,-98,0),(-12,-117),(-4,-101,0),(14,-119),(30,-99,0),(44,-114),(60,-84,0),(66,-96),(76,-56,0)]
HOCH=[(88,-50,0),(108,-96),(128,-168,0),(88,-138),(84,-206,0),(50,-150),(22,-218,0),(14,-150),(-26,-190,0),(-20,-136),(-62,-150,0),(-46,-112,0),(-20,-119),(0,-112,0),(20,-120),(40,-106,0),(56,-100),(66,-84,0),(76,-56,0)]
WIND=[(88,-46,0),(112,-70),(150,-86,0),(118,-104),(158,-134,0),(104,-134),(120,-168,0),(66,-150),(20,-152),(-20,-138),(-46,-112,0),(-20,-122),(-24,-104,0),(0,-119),(8,-102,0),(26,-116),(40,-94,0),(54,-104),(64,-72,0),(76,-52,0)]
def maul(G,kiefer,loch,zunge,zo=4,zu=0,ol=None,zh=17):
    """jaw, hole, tongue"""
    kiefer and G.form([(glatt(kiefer),LAB)]);K=glatt(loch);G.form([(K,MU)],[(glatt(zunge),ZUN)] if zunge else [],lw=G.lw*.82);zo and zaehne(G,K,bogen(ol,10),zo,zh);zu and zaehne(G,K,bogen([(p[0],p[1]) for p in zu],10),4,13,1)
def kopf_lama(G,x,y,a=0.,g='ruhig',hals=None,ohr=(0,0),haar=None,px=None,py=None,muetz=0,t=0,s=1.,**u):
    """g: ruhig angst wut stolz schuld lach froh skep wehe. the head leans by a. ohr: how far the ears are behind"""
    c=G.c;M=skia.Matrix();M.setScale(s,s);M.postRotate(a);M.postTranslate(x,y);z=(t//2)%2;tr=lambda p:(lambda q:(p.transform(M,q),q)[1])(skia.Path())
    E1,E2=[(26,-104,0),(22,-150),(34,-204),(54,-226,0),(70,-190),(68,-140),(58,-98,0)],[(58,-92,0),(70,-140),(92,-172),(122,-180),(150,-160),(158,-128,0),(138,-134),(118,-132),(108,-108),(92,-74,0)];I1=[(40,-108),(36,-150),(50,-206),(58,-160),(52,-108)];o1,o2=ohr;l=1.;steif=[(54,-92,0),(66,-150),(92,-212),(118,-232,0),(122,-196),(106,-140),(90,-80,0)]
    if g=='angst': o1-=6;o2-=0;l=1.16
    elif g=='wut': o1+=74;o2+=46
    elif g=='schuld': o1+=104;o2+=64;l=.95
    elif g=='wehe': o1+=112;o2+=70
    elif g in('lach','froh'): o1+=16
    elif g=='skep': o1+=-14
    B1,B2=(42,-104),(76,-84)
    c.save();c.concat(M);ha=haar or {'angst':HOCH}.get(g,SCHOPF)
    G.form([(glatt(drehen(E1,o1,B1,l)),LA)],[(glatt(drehen(I1,o1,B1,l)),'#DDAE96')])
    if g=='angst': G.form([(glatt(drehen(steif,o2,B2)),LA)],[(glatt(drehen([(70,-100),(82,-150),(108,-214),(104,-150),(90,-100)],o2,B2)),'#DDAE96')])
    else: G.form([(glatt(drehen(E2,o2,B2)),LA)],[(glatt(drehen([(120,-130),(130,-150),(156,-150),(170,-120),(140,-110)],o2,B2)),'#DDAE96')]);G.strich(drehen([(98,-168),(116,-150),(120,-132)],o2,B2),G.lw*.72)
    K=KO
    if g=='angst': K=KU;G.form([(glatt([(26,20,0),(20,90),(-14,146),(-70,164),(-116,150),(-128,120),(-100,96),(-60,60),(-20,20,0)]),LAB)])
    elif g=='lach': K=KU;G.form([(glatt([(34,16,0),(44,70),(16,120),(-44,142),(-104,130),(-134,104),(-120,84),(-60,60),(-10,20,0)]),LAB)])
    elif g=='wehe': K=KU;G.form([(glatt([(26,16,0),(30,64),(-6,96),(-60,100),(-104,86),(-112,64),(-60,40),(-10,16,0)]),LAB)])
    elif g=='froh': K=KU;G.form([(glatt([(30,16,0),(36,56),(8,80),(-50,84),(-110,68),(-126,50),(-60,30),(-10,16,0)]),LAB)])
    elif g=='wut': K=[(70,60,0),(92,-10),(86,-78),(48,-118),(0,-112),(-34,-86),(-56,-62),(-84,-66),(-120,-72),(-154,-62),(-170,-36),(-168,4),(-158,40),(-124,56),(-70,50),(-14,54),(20,66,0)]
    elif g=='stolz': K=[(70,60,0),(88,-10),(80,-78),(44,-116),(-4,-118),(-40,-96),(-62,-62),(-100,-60),(-146,-70),(-178,-58),(-188,-32),(-176,-8),(-150,6),(-104,18),(-50,32),(-10,44),(20,62,0)]
    c.restore();K_=glatt(K);cr=glatt([(-230,-100,0),(-92,-62 if g!='wut' else -76),(-46,-40),(-20,-6),(0,60),(-10,110,0),(-230,90,0)])
    G.form(([(hals[0],LA)] if hals else [])+[(tr(K_),LA)],([(hals[1],LAB)] if hals else [])+[lambda c_:(c_.save(),c_.concat(M),G.f(K_,LA),c_.clipPath(K_,skia.ClipOp.kIntersect,True),G.f(cr,LAB),c_.restore())]);c.save();c.concat(M)
    P=lambda dx,dy:(dx if px is None else px,dy if py is None else py);wang=lambda P_:G.strich(P_,G.lw*.95,spitz=(1.,.35))
    if g in('ruhig','stolz','schuld','skep'): wang([(-42,33),(-10,43),(24,64),(44,84)])
    elif g=='wut': wang([(-30,52),(0,56),(26,70),(44,90)])
    else: wang([(-10,20),(24,38),(44,60)])
    def nase(x0,y0,d=0): G.strich([(x0,y0),(x0+10,y0+6-d),(x0+9,y0+14-d)],G.lw*.75);G.strich([(x0+24,y0-4),(x0+34,y0+3-d),(x0+32,y0+11-d)],G.lw*.75)
    if g=='ruhig': G.strich([(-166,-2),(-118,7),(-64,10),(-30,2)],G.lw*.8,spitz=(.9,.4));G.strich([(-34,-5),(-25,3),(-27,12)],G.lw*.7);nase(-166,-34);X=P(-1,.1);aug2(G,-52,-74,29,29,*X,lid=.28);aug2(G,4,-80,34,34,*X,lid=.28);G.strich([(-80,-116),(-60,-124),(-42,-118)],G.lw*.72)
    elif g=='skep': G.strich([(-150,8),(-112,-2),(-80,-4),(-54,-14),(-38,-24)],G.lw*.9,spitz=(.8,.6));G.strich([(-48,-34),(-36,-26),(-34,-14)],G.lw*.7);nase(-166,-36);X=P(-1,.15);aug2(G,-52,-74,29,29,*X,lid=.56,wl=.06);aug2(G,4,-84,35,37,*X,lid=.22,unten=.12,wl=-.05);G.strich([(-82,-108),(-60,-106),(-36,-100)],G.lw*1.15);G.strich([(-22,-138),(6,-158),(38,-150)],G.lw*1.15)
    elif g=='stolz':
        G.strich([(-172,-8),(-120,-2),(-70,2),(-34,-10),(-22,-30)],G.lw*.95,spitz=(.8,.7));G.strich([(-34,-38),(-20,-32),(-14,-20)],G.lw*.75);nase(-172,-50);aug2(G,-52,-76,29,29,zu='zu');aug2(G,4,-82,34,34,zu='zu');G.strich([(-84,-122),(-58,-136),(-36,-128)],G.lw*1.1);G.strich([(-18,-134),(8,-146),(36,-134)],G.lw*1.1)
    elif g=='schuld':
        G.strich([(-150,4),(-130,-3),(-112,5),(-94,-3),(-76,6),(-60,0)],G.lw*.9,spitz=(.8,.8));nase(-164,-34);X=P(.9,-.3);aug2(G,-52,-72,29,31,*X,lid=.20,wl=-.26);aug2(G,4,-78,34,36,*X,lid=.20,wl=.26);G.strich([(-86,-106),(-62,-120),(-40,-130)],G.lw);G.strich([(-20,-138),(10,-128),(38,-108)],G.lw);tropfen(G,56,-34+6*z,.95);tropfen(G,-96,-86-4*z,.7)
    elif g=='wut':
        gebiss(G,[(-158,-2),(-120,-12),(-70,-10),(-30,-2),(-22,14),(-60,34),(-112,38),(-152,30)],6);nase(-160,-48,3);[G.strich([(-98-8*i,-58+13*i),(-80-5*i,-50+12*i),(-66-3*i,-52+13*i)],G.lw*.65) for i in(0,1)];X=P(-.9,.35);aug2(G,-46,-76,30,30,*X,lid=.34,wl=.42,unten=.16);aug2(G,12,-82,35,35,*X,lid=.36,wl=-.42,unten=.16);G.strich([(-88,-122),(-52,-100),(-22,-84)],G.lw*2.4,spitz=(.6,1));G.strich([(-14,-82),(22,-108),(62,-134)],G.lw*2.4,spitz=(1,.6));[G.strich(q,G.lw*.8) for q in([(-14,-104),(-18,-118)],[(-2,-106),(0,-120)])]
        if z: [G.form([(glatt([(X_,-30),(X_-22,-44),(X_-46,-34),(X_-52,-14),(X_-28,-10),(X_-8,-16)]),'#F1EFE8')],lw=G.lw*.7) for X_ in(-190,)]
    elif g=='angst':
        maul(G,None,[(12,14,0),(-40,18),(-110,12),(-152,4,0),(-146,40),(-118,110),(-76,136),(-26,122),(4,74)],[(-10,96),(-40,84),(-76,100),(-104,92),(-100,150),(-20,150)],5,0,[(-146,8),(-100,14),(-50,20),(-6,18)],19);nase(-166,-34);X=P(-.5,0);j=3*z;aug2(G,-56,-86,36,44,*X,pu=.10);aug2(G,14,-92,42,50,*X,pu=.10);G.strich([(-110,-138-j),(-86,-156-j),(-60,-160-j)],G.lw*1.1);G.strich([(20,-166-j),(48,-160-j),(70,-142-j)],G.lw*1.1);tropfen(G,-120,-104-10*z,.9,-30);tropfen(G,98,-60-8*z,.9,30)
    elif g=='lach':
        maul(G,None,[(26,-6,0),(-30,14),(-104,12),(-158,-2,0),(-146,40),(-110,92),(-54,108),(0,86),(28,44)],[(0,60),(-36,48),(-70,66),(-110,60),(-100,130),(0,130)],5,0,[(-150,4),(-100,14),(-40,16),(14,4)],18);nase(-166,-36);G.strich([(18,-20),(32,-10),(34,4)],G.lw*.8);aug2(G,-52,-78,30,30,zu='x');aug2(G,6,-84,35,35,zu='y');G.strich([(-86,-124),(-62,-138),(-38,-130)],G.lw);G.strich([(-14,-136),(12,-148),(38,-136)],G.lw);tropfen(G,52,-66-6*z,.9,40)
    elif g=='froh':
        maul(G,None,[(20,-4,0),(-30,12),(-100,8),(-150,-4,0),(-126,30),(-70,50),(-10,42)],[(-10,40),(-50,30),(-90,38),(-90,70),(-10,70)],0);nase(-166,-36);aug2(G,-52,-76,30,30,zu='froh');aug2(G,6,-82,35,35,zu='froh');G.strich([(-86,-116),(-62,-128),(-40,-122)],G.lw*.9);G.strich([(-14,-128),(12,-140),(38,-128)],G.lw*.9);[G.strich([(20+i*13,-34),(14+i*13,-22)],G.lw*.7) for i in(0,1,2)]
    elif g=='wehe':
        maul(G,None,[(4,28,0),(-34,8),(-80,4),(-124,16,0),(-112,46),(-70,66),(-18,58)],[(-20,58),(-50,48),(-84,56),(-80,90),(-20,90)],0);nase(-166,-32);X=P(-.3,.2);aug2(G,-52,-74,31,33,*X,lid=.12,wl=-.30,unten=.2,pu=.3,glanz=1);aug2(G,6,-80,36,38,*X,lid=.12,wl=.30,unten=.2,pu=.3,glanz=1);G.strich([(-90,-104),(-66,-122),(-42,-134)],G.lw*1.1);G.strich([(-16,-142),(14,-130),(42,-108)],G.lw*1.1);[tropfen(G,X_,Y_,1.1) for X_,Y_ in((-64,-26+12*z),(12,-26-0*z+14*(1-z)))]
    G.form([(glatt(ha),LAH)]);muetz and muetze(G,14,-136,1.0,-10,-1);c.restore()
# ------------------------------------------------------------------ the short one: he's got his face on his stomach
def kopf_kroete(G,g='ruhig',px=None,py=None,muetz=0,t=0,D=0.,**u):
    """eyes, mouth, brow. the coordinates are the body's"""
    z=(t//2)%2;P=lambda dx,dy:(dx if px is None else px,dy if py is None else py);A=lambda e1,e2:(aug2(G,-43,-270,*e1[0],cl=KRO,**e1[1]),aug2(G,46,-274,*e2[0],cl=KRO,**e2[1]));cc=G.c;cc.save();cc.translate(16*D,0)
    ecke=lambda y,sg,x=122:G.strich([(sg*x+2,y-12),(sg*(x+9)+2,y-1),(sg*(x+3)+2,y+12)],G.lw*.75);loch=lambda yn=-206:[G.strich([(u_+22*D,yn),(u_+22*D+4*sg,yn+6)],G.lw*.8) for u_,sg in((4,-1),(26,1))]
    if g=='ruhig': G.strich([(-122,-178),(-70,-162),(4,-156),(76,-162),(126,-180)],G.lw*.95,spitz=(.8,.8));[ecke(-180,s_) for s_ in(-1,1)];loch();X=P(0,0);A(((41,41),dict(px=X[0],py=X[1],lid=.3)),((45,45),dict(px=X[0],py=X[1],lid=.3)));G.strich([(-74,-346),(-48,-354),(-24,-346)],G.lw*.8);G.strich([(50,-356),(76,-362),(100,-350)],G.lw*.8)
    elif g=='stolz': G.strich([(-134,-214),(-104,-176),(-40,-152),(40,-152),(106,-178),(138,-218)],G.lw*1.05,spitz=(.8,.8));ecke(-218,-1,130);ecke(-222,1,134);loch(-210);A(((41,41),dict(zu='zu')),((45,45),dict(zu='zu')));G.strich([(-84,-350),(-50,-366),(-22,-352)],G.lw*1.1);G.strich([(38,-358),(74,-374),(106,-354)],G.lw*1.1);[G.strich([(s_*66+i*10-6,-190),(s_*66+i*10-12,-178)],G.lw*.6) for s_ in(-1,1) for i in(0,1,2)]
    elif g=='skep': G.strich([(-60,-150),(0,-160),(60,-174),(112,-196)],G.lw,spitz=(.7,.9));ecke(-200,1,112);loch();X=P(1,.1);A(((41,38),dict(px=X[0],py=X[1],lid=.52)),((45,47),dict(px=X[0],py=X[1],lid=.26,unten=.12)));G.strich([(-80,-318),(-48,-316),(-18,-312)],G.lw*1.1);G.strich([(28,-360),(66,-378),(104,-360)],G.lw*1.1)
    elif g=='schuld':                                              # he's whistling
        G.form([(glatt([(10,-186),(36,-176),(44,-154),(34,-134),(8,-128),(-16,-138),(-22,-158),(-12,-178)]),KRO)],lw=G.lw*.8);G.form([(ell(12,-156,9,11),MU)],lw=G.lw*.8);loch(-212);X=P(-.7,-1);A(((41,43),dict(px=X[0],py=X[1],lid=.14,wl=-.22)),((45,47),dict(px=X[0],py=X[1],lid=.14,wl=.22)));G.strich([(-86,-330),(-58,-346),(-30,-354)],G.lw);G.strich([(34,-360),(66,-352),(100,-334)],G.lw);tropfen(G,124,-244+8*z,1.1);tropfen(G,-122,-216-6*z,.9);[G.strich([(-34-14*i-6*z,-176-8*i),(-44-16*i-6*z,-190-6*i),(-40-14*i-6*z,-202-10*i)],G.lw*.7) for i in(0,1)]
    elif g=='wut':
        gebiss(G,[(-112,-134),(-60,-178),(4,-190),(70,-178),(120,-134),(100,-116),(50,-136),(4,-142),(-46,-136),(-94,-116)],9);[G.strich([(s_*128+4,-150),(s_*138+4,-128),(s_*126+4,-108)],G.lw*.9) for s_ in(-1,1)];loch(-216);X=P(0,.5);A(((41,40),dict(px=X[0],py=X[1],lid=.36,wl=.40,unten=.14)),((45,44),dict(px=X[0],py=X[1],lid=.36,wl=-.40,unten=.14)));G.strich([(-96,-338),(-50,-312),(-6,-286)],G.lw*2.8,spitz=(.6,1));G.strich([(10,-286),(56,-314),(108,-344)],G.lw*2.8,spitz=(1,.6))
    elif g=='angst':
        w=5*z;K=[(-120,-196,0),(-70,-190+w),(-20,-198-w),(30,-190+w),(80,-198-w),(128,-196,0),(134,-130),(116,-76,0),(70,-84-w),(20,-74+w),(-30,-84-w),(-76,-74+w),(-110,-78,0),(-128,-130)];K_=glatt(K);G.form([(K_,MU)],[(glatt([(-70,-100),(-20,-116),(30,-104),(80,-112),(100,-40),(-90,-40)]),ZUN)],lw=G.lw*.9);zaehne(G,K_,bogen([(-108,-194),(-40,-194),(40,-194),(116,-194)]),7,18);zaehne(G,K_,bogen([(-96,-78),(-30,-82),(40,-80),(104,-78)]),6,15,1);loch(-214);X=P(0,0);A(((48,54),dict(px=X[0],py=X[1],pu=.09)),((54,60),dict(px=X[0],py=X[1],pu=.09)));G.strich([(-106,-338-w),(-76,-354-w),(-44,-352-w)],G.lw);G.strich([(56,-362-w),(92,-360-w),(118,-340-w)],G.lw)
    elif g=='lach':
        K=glatt([(-140,-222,0),(-80,-190),(4,-180),(90,-192),(146,-226,0),(140,-120),(96,-40),(4,-14),(-90,-40),(-134,-120)]);G.form([(K,MU)],[(glatt([(-90,-60),(-30,-84),(20,-70),(70,-86),(110,-56),(80,40),(-80,40)]),ZUN)],lw=G.lw*.9);zaehne(G,K,bogen([(-124,-212),(-70,-190),(4,-180),(80,-192),(130,-214)]),8,18);loch(-214);A(((41,41),dict(zu='x')),((45,45),dict(zu='y')));G.strich([(-90,-340),(-54,-358),(-24,-346)],G.lw);G.strich([(36,-352),(74,-366),(106,-346)],G.lw);tropfen(G,-108,-300-8*z,1.,-40);tropfen(G,120,-300-8*(1-z),1.,40)
    elif g=='froh':
        K=glatt([(-124,-196,0),(-60,-172),(4,-166),(70,-172),(130,-198,0),(96,-140),(4,-108),(-88,-138)]);G.form([(K,MU)],[(glatt([(-50,-126),(4,-138),(56,-126),(40,-80),(-40,-80)]),ZUN)],lw=G.lw*.9);loch();A(((41,41),dict(zu='froh')),((45,45),dict(zu='froh')));G.strich([(-84,-338),(-52,-350),(-24,-340)],G.lw*.9);G.strich([(38,-348),(74,-358),(104,-342)],G.lw*.9);[G.strich([(s_*86+i*11-10,-218),(s_*86+i*11-16,-206)],G.lw*.7) for s_ in(-1,1) for i in(0,1,2)]
    elif g=='bitte':                                               # nobody can stand this
        G.strich([(-30,-140),(-12,-152),(4,-146),(20,-153),(40,-140)],G.lw,spitz=(.8,.8));G.strich([(-12,-126),(4,-122),(20,-126)],G.lw*.7);loch(-206);X=P(0,-.25);A(((46,50),dict(px=X[0],py=X[1],pu=.52,glanz=1,unten=.08)),((50,54),dict(px=X[0],py=X[1],pu=.52,glanz=1,unten=.08)));G.strich([(-88,-330),(-62,-348),(-34,-358)],G.lw);G.strich([(38,-364),(70,-354),(100,-334)],G.lw)
    cc.restore();muetz and muetze(G,7,-316 if g not in('angst','bitte') else -330,.60,-5,1)
KB_L=[(4,-300,0),(26,-332),(62,-342),(98,-324),(112,-284),(114,-250),(134,-206),(150,-140),(150,-68),(118,-8),(50,14),(-40,14),(-114,-6),(-150,-66),(-148,-140),(-128,-206),(-104,-248),(-100,-284),(-86,-318),(-52,-334),(-18,-326)]
KB_G=dict(lach=[(4,-292,0),(26,-326),(62,-336),(98,-318),(112,-280),(120,-252),(152,-232),(166,-190),(162,-110),(156,-60),(120,2),(50,20),(-40,20),(-116,4),(-154,-60),(-160,-110),(-162,-186),(-148,-228),(-110,-250),(-100,-280),(-86,-314),(-52,-330),(-18,-320)],wut=[(4,-292,0),(26,-322),(62,-330),(100,-314),(118,-276),(130,-244),(164,-196),(186,-126),(184,-54),(142,4),(56,18),(-44,18),(-138,4),(-184,-54),(-186,-126),(-160,-196),(-122,-244),(-108,-276),(-90,-310),(-54,-324),(-18,-316)],stolz=[(4,-306,0),(26,-338),(62,-348),(98,-330),(112,-290),(116,-256),(144,-214),(170,-160),(160,-90),(114,-14),(48,12),(-40,12),(-108,-12),(-158,-90),(-168,-160),(-140,-214),(-106,-254),(-100,-290),(-86,-324),(-52,-340),(-18,-332)],angst=[(4,-300,0),(26,-338),(66,-350),(108,-330),(120,-280),(116,-244),(134,-206),(144,-140),(136,-74),(104,-14),(48,10),(-40,10),(-100,-12),(-136,-72),(-142,-140),(-128,-206),(-108,-244),(-110,-284),(-96,-324),(-56,-342),(-20,-330)])
def kroete_g(c,x,y,s=1.,g='ruhig',al=None,ar=None,hl='haengt',hr='haengt',hal=None,har=None,be=None,fa=(0,0),ro=0.,sx=1.,sy=1.,lw=4.6,vorn=0,muetz=0,t=0,fl=0,steh=1,dy=0,nurarm=0,**k):
    """from the front, with a face. vorn: which arms are in front"""
    c.save();c.translate(x,y);fl and c.scale(-1,1);c.scale(s*sx,s*sy);c.rotate(ro);steh and c.translate(0,-108+dy);G=Tu(c,lw/s);al=al or [(-120,-112),(-182,-112),(-198,-60),(-160,-6)];ar=ar or [(120,-112),(182,-112),(198,-60),(160,-6)]
    for q,a_ in zip(be or KSTEH,fa): kroete_fuss(G,q,a_)
    vorn&1 or arm(G,al,16.,KRO,hl,ha=hal,offen=0,hs=1.02);vorn&2 or arm(G,ar,16.,KRO,hr,ha=har,offen=0,hs=1.02,sg=-1);w=1.12 if g=='wut' else 1.
    G.form([(glatt(KB_G.get(g,KB_L)),KRO)],[(glatt([(-104*w,-150),(0,-122 if g not in('wut',) else -108),(112*w,-152),(130*w,-80),(96*w,10),(20,44),(-70*w,34),(-126*w,-20),(-130*w,-90)]),KROB)]);[G.f(ell(u,v,r,r*.8),KROF) for u,v,r in((-118*w,-186,8),(-98*w,-210,5),(120*w,-188,7),(-136*w,-110,6),(104*w,-214,5))];kopf_kroete(G,g,muetz=muetz,t=t,**k)
    vorn&1 and arm(G,al,16.,KRO,hl,ha=hal,offen=22.,hs=1.02);vorn&2 and arm(G,ar,16.,KRO,hr,ha=har,offen=22.,hs=1.02,sg=-1);c.restore()
def kroete_fuss(G,q,a_,r=(26,24,20,17),offen=None):
    c=G.c;e=q[-1];G.form([(schlauch(q,list(r),(1,0)),KRO)],offen=offen);c.save();c.translate(e[0],e[1]);c.rotate(a_);G.form([(glatt([(-17,-6,0),(17,-6,0),(24,18),(48,26,0),(22,30),(10,36,0),(-8,30),(-26,36,0),(-28,28),(-50,26,0),(-22,14)]),KRO)],offen=[(0,-8,18)]);c.restore()
# ------------------------------------------------------------------ the whole llama, free: every drawing's got its own spine
def lama_frei(c,x,y,s,D,g='angst',lw=4.6,fl=0,t=0,hinten=None,mitte=None,muetz=0,boden=1,sq=1.,**k):
    """D: sp the spine from the rump to the throat, R how thick, ko where the head sits and how it leans, bn bv the far and the near leg, fn fv their hoofs, an av arms, ohr. hinten, mitte: what's drawn between the arms"""
    c.save();c.translate(x,y)
    if boden: schatten(c,0,6,170*s*(1-.35*min(1,D.get('hoch',0)/120.)),.17)
    fl and c.scale(-1,1);c.scale(s/sq**.4,s*sq);G=Tu(c,lw/s);S=D['sp'];R=D.get('R',[78,96,92,66,48,46]);Q=bogen(S,14);n=len(Q);d=np.gradient(Q,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6;N=np.stack([d[:,1],-d[:,0]],1);r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(R)),R)
    N=(N if N[n//2][1]>0 else -N) if D.get('bauch') else (-N if N[n//2][0]>0 else N)                                      # towards the belly: he looks to the left
    an,av=D['an'],D['av'];sch=Q[int(n*.62)]                           # his shoulder
    arm(G,[tuple(sch+N[int(n*.62)]*20)]+list(an),19.,LA,D.get('hn','offen'),ha=D.get('han'),offen=0,hs=1.12);hinten and hinten(G)
    D.get('bn') and lama_bein(G,[tuple(Q[2]+N[2]*6+np.array([0,-4]))]+list(D['bn']),D.get('fn',0),0)
    a0=Q[0]-d[0]*30;T=[(a0[0]+4,a0[1]-34,0),(a0[0]+44,a0[1]-70),(a0[0]+80,a0[1]-60),(a0[0]+76,a0[1]-34),(a0[0]+100,a0[1]-24),(a0[0]+78,a0[1]-4),(a0[0]+84,a0[1]+18),(a0[0]+44,a0[1]+16),(a0[0]+4,a0[1]+20,0)];D.get('bn') and G.form([(glatt(drehen(T,D.get('schw',0),(a0[0],a0[1]))),LA)])
    B=schlauch(S,R,(1,1));b=pfad(list(map(tuple,Q-N*(r*.0)[:,None]*0+N*(r*.12)[:,None]))+list(map(tuple,(Q+N*(r*1.6)[:,None])[::-1])));kx,ky,ka=D['ko'];kopf_lama(G,kx,ky,ka,g,(B,b),ohr=D.get('ohr',(0,0)),haar=D.get('haar'),t=t,muetz=muetz,**k)
    for u,v,w in((.16,-.45,12),(.30,-.55,13),(.44,-.4,12),(.60,-.5,10)): p=Q[int(n*u)]+N[int(n*u)]*r[int(n*u)]*v;G.strich([(p[0]-w,p[1]-2),(p[0]-w*.4,p[1]+6),(p[0]+w*.3,p[1]),(p[0]+w,p[1]+7)],G.lw*.62)
    for u,v,w in((.22,.62,11),(.40,.55,11),(.56,.5,9)): p=Q[int(n*u)]+N[int(n*u)]*r[int(n*u)]*v;G.strich([(p[0]-w,p[1]),(p[0]-w*.2,p[1]+6),(p[0]+w,p[1]+1)],G.lw*.55)
    D.get('bv') and lama_bein(G,[tuple(Q[2]-N[2]*6+np.array([0,14]))]+list(D['bv']),D.get('fv',0),52);mitte and mitte(G)
    if av: p=tuple(sch-N[int(n*.62)]*10);arm(G,[p]+list(av),19.,LA,D.get('hv','offen'),ha=D.get('hav'),offen=30.,hs=1.12,sg=-1)
    c.restore();return Q
# running. six drawings on twos. A he flies, B he lands and folds up, C he pushes off and gets long
RA=dict(hoch=70,sp=[(96,-268),(40,-300),(-20,-340),(-84,-410),(-140,-500),(-186,-566)],R=[70,86,84,62,46,46],ko=(-216,-600,-6),ohr=(46,34),haar=WIND,schw=-20,bn=[(-60,-236),(-190,-230),(-300,-196)],fn=34,bv=[(170,-240),(260,-196),(372,-216)],fv=-118,an=[(20,-440),(90,-470),(110,-560)],hn='faust',av=[(-60,-330),(-180,-300),(-250,-370)],hv='faust')
RB=dict(hoch=0,sp=[(70,-196),(66,-270),(30,-350),(-34,-410),(-110,-440),(-168,-470)],R=[84,100,94,68,48,46],ko=(-206,-486,-14),ohr=(-22,-14),schw=30,bn=[(-10,-150),(-88,-100),(-90,-32)],fn=0,bv=[(80,-120),(170,-130),(262,-190)],fv=-104,an=[(-70,-300),(-130,-270),(-176,-330)],hn='faust',av=[(60,-330),(120,-280),(176,-330)],hv='faust')
RC=dict(hoch=20,sp=[(40,-236),(30,-316),(-2,-410),(-46,-500),(-96,-590),(-126,-660)],R=[74,88,82,58,44,44],ko=(-150,-690,4),ohr=(20,10),haar=WIND,schw=6,bn=[(70,-170),(110,-96),(176,-30)],fn=-34,bv=[(-90,-220),(-160,-250),(-150,-130)],fv=24,an=[(-100,-440),(-170,-440),(-200,-520)],hn='faust',av=[(70,-420),(130,-360),(190,-390)],hv='faust')
def tausch(D,**k):                                                  # the other leg, the other arm, and the back does something else
    E=dict(D);E.update(bn=[(p[0]-10,p[1]-8) for p in D['bv']],bv=[(p[0]+10,p[1]+8) for p in D['bn']],fn=D['fv'],fv=D['fn'],an=[(p[0]-16,p[1]-20) for p in D['av']],av=[(p[0]+24,p[1]+34) for p in D['an']],hn=D['hv'],hv=D['hn']);E.update(k);return E
LR=[RA,RB,RC,tausch(RA,sp=[(96,-256),(36,-280),(-24,-326),(-92,-396),(-156,-474),(-206,-530)],ko=(-238,-560,-12),ohr=(60,46)),tausch(RB,sp=[(64,-190),(70,-264),(44,-350),(-18,-420),(-90,-466),(-146,-506)],ko=(-186,-526,-8),ohr=(-30,-20)),tausch(RC,sp=[(44,-240),(26,-324),(-12,-416),(-62,-500),(-120,-580),(-158,-644)],ko=(-184,-672,-2),ohr=(28,18))]
def lama_renn(c,x,y,s,i,g='angst',lw=4.6,fl=0,t=0,**k): D=dict(LR[i%6]);D.update(k.pop('D',{}));return lama_frei(c,x,y,s,D,g,lw,fl,t,**k)
# walking: he's got time. eight drawings
def geh_l(i,g=0):
    u=(i%8)/8.;w=2*pi*u;v=lambda p:((p*4-1)*104*-1+0,0) ;L=[]
    for o in(0,.5):
        p=(u+o)%1
        if p<.5: q=p/.5;X=-96+200*q;Y=-32;a=(20*(1-q/.2) if q<.2 else (-30*((q-.7)/.3) if q>.7 else 0));K=(X*.42+30-26*sin(pi*q),-118)
        else: q=(p-.5)/.5;X=104-200*sm(q);Y=-32-70*sin(pi*q**.75);a=-46*(1-q)+20*q;K=(X*.35-40-40*sin(pi*q),-128-34*sin(pi*q))
        L.append(([(20,-170),K,(X,Y)],a))
    h=14*cos(2*w);b=10*sin(2*w+.8);D=dict(sp=[(20,-206+h),(22,-300+h),(14,-390+h),(4+b,-470+h),(-2+b*1.6,-550+h),(-4+b*2.2,-620+h)],R=[84,104,88,60,46,45],ko=(-26+b*2.6,-650+h,3*sin(2*w)),ohr=(10*sin(2*w+1.6),8*sin(2*w+2.)),schw=14*sin(2*w+2.4),bn=L[1][0],fn=L[1][1],bv=L[0][0],fv=L[0][1],an=[(-54+40*sin(w),-360+h),(-60+100*sin(w),-290+h),(-66+150*sin(w),-226+h-26*abs(sin(w)))],hn='haengt',av=[(50-40*sin(w),-350+h),(40-100*sin(w),-280+h),(16-150*sin(w),-216+h-26*abs(sin(w)))],hv='haengt');return D
# ------------------------------------------------------------------ the toad from the side. he jumps, he can't do anything else
def tf(P,sx,sy,a,sch=0.,o=(0,-150)):
    Q=[((p[0]-o[0])*sx+(p[1]-o[1])*sch,(p[1]-o[1])*sy)+tuple(p[2:]) for p in P];return [(p[0]+o[0],p[1]+o[1])+tuple(p[2:]) for p in drehen(Q,a)]
def kroete_seite(c,x,y,s,D,g='angst',lw=4.6,fl=0,t=0,boden=1,muetz=0,vor=None,px=None,py=None,**_):
    """D: sx sy a sch: long, high, leaning, sheared. J: how far his mouth's open. the rest are arms and legs"""
    c.save();c.translate(x,y)
    if boden: schatten(c,0,6,150*s*(1-.4*min(1,D.get('hoch',0)/160.)),.17)
    fl and c.scale(-1,1);c.scale(s,s);c.translate(0,-108-D.get('hoch',0));G=Tu(c,lw/s);J=D.get('J',.6) if g!='ruhig' else 0.;T=lambda P:tf(P,D.get('sx',1.),D.get('sy',1.),D.get('a',0.),D.get('sch',0.));P1=lambda p:T([p])[0]
    j=J*92;L=[(-164,-206),(-156,-232),(-124,-248),(-96,-276),(-86,-318),(-54,-342),(-18,-330),(0,-318),(28,-344),(66,-340),(94,-308),(100,-262),(130,-206),(152,-136),(148,-66),(112,-6),(44,18),(-34,14),(-84,-8+j*.3),(-116,-60+j*.6),(-138,-110+j*.9),(-160,-150+j),(-170,-178+j*.6)] if J>.05 else [(-164,-206),(-156,-232),(-124,-248),(-96,-276),(-86,-318),(-54,-342),(-18,-330),(0,-318),(28,-344),(66,-340),(94,-308),(100,-262),(130,-206),(152,-136),(148,-66),(112,-6),(44,18),(-34,14),(-90,-16),(-120,-70),(-132,-120),(-152,-158),(-166,-182)]
    sh,hu=P1((-60,-120)),P1((84,-34));arm(G,[P1((-84,-128))]+D['an'],16.,KRO,D.get('hn','offen'),ha=D.get('han'),offen=0,hs=1.02);kroete_fuss(G,[P1((60,-30))]+D['bn'],D.get('fn',0),(30,26,20,17)) if D.get('bn') else None
    be=[(-110,-90+j*.6),(-70,-84+j*.5),(10,-90+j*.2),(70,-80),(60,40),(-60,60),(-150,20+j)];G.form([(glatt(T(L)),KRO)],[(glatt(T(be)),KROB)]);[G.f(ell(*P1((u,v)),r_,r_*.8),KROF) for u,v,r_ in((118,-150,8),(96,-196,6),(126,-108,6),(84,-226,5))]
    if J>.05:
        K=glatt(T([(-166,-196,0),(-120,-190),(-50,-176),(20,-176),(74,-202,0),(60,-150+j*.2),(10,-124+j*.7),(-60,-120+j*.95),(-130,-134+j*.98),(-158,-150+j*.9)]));z=D.get('zg',0.);G.form([(K,MU)],[(glatt(T([(40,-120+j*.6),(-10,-150+j*.7),(-60,-146+j*.8),(-120,-140+j*.8),(-120,-60+j),(40,-60+j)])),ZUN)],lw=G.lw*.9);zaehne(G,K,np.array(bogen(T([(-152,-194),(-100,-187),(-40,-176),(20,-177),(56,-192)]),8)),5,16)
    elif g=='wut': gebiss(G,T([(-158,-190),(-90,-190),(-10,-182),(44,-196),(40,-160),(-10,-142),(-90,-140),(-150,-152)]),7);G.strich(T([(50,-206),(64,-184),(56,-156)]),G.lw*.8)
    else: G.strich(T([(-160,-190),(-100,-176),(-20,-166),(50,-176),(84,-204)]),G.lw*.95,spitz=(.9,.7));G.strich(T([(80,-216),(92,-204),(88,-190)]),G.lw*.7)
    G.strich(T([(-134,-226),(-126,-220)]),G.lw*.85);G.strich(T([(-112,-234),(-104,-227)]),G.lw*.85)
    e1,e2=P1((-50,-284)),P1((34,-284));X=(-1. if px is None else px,0. if py is None else py);zu={'lach':('x','y'),'froh':('froh','froh'),'stolz':('zu','zu')}.get(g);w=dict(wut=(.36,.4),angst=(0.,0.),ruhig=(.3,0.)).get(g,(0.,0.));r1,r2=((44,48),(50,55)) if g=='angst' else ((38,38),(44,44));aug2(G,*e1,*r1,*X,cl=KRO,lid=w[0],wl=w[1],zu=zu[0] if zu else '',pu=.11 if g=='angst' else .17);aug2(G,*e2,*r2,*X,cl=KRO,lid=w[0],wl=-w[1],zu=zu[1] if zu else '',pu=.11 if g=='angst' else .17)
    if g=='wut': G.strich([(e1[0]-46,e1[1]-60),(e1[0],e1[1]-40),(e1[0]+38,e1[1]-16)],G.lw*2.6,spitz=(.6,1));G.strich([(e2[0]-34,e2[1]-14),(e2[0]+16,e2[1]-42),(e2[0]+60,e2[1]-68)],G.lw*2.6,spitz=(1,.6))
    else: G.strich([(e1[0]-34,e1[1]-62),(e1[0],e1[1]-74),(e1[0]+26,e1[1]-68)],G.lw*.9);G.strich([(e2[0]-20,e2[1]-74),(e2[0]+16,e2[1]-80),(e2[0]+46,e2[1]-66)],G.lw*.9)
    muetz and muetze(G,*P1((0,-330)),.60,D.get('a',0),-1);vor and vor(G)
    D.get('bv') and kroete_fuss(G,[P1((100,-40))]+D['bv'],D.get('fv',0),(32,27,20,17),[(*P1((100,-46)),38)]);arm(G,[P1((84,-112))]+D['av'],16.,KRO,D.get('hv','offen'),ha=D.get('hav'),offen=26.,hs=1.02,sg=-1) if D.get('av') else None;c.restore()
KR=[dict(hoch=96,sx=1.26,sy=.80,a=16,J=.8,an=[(-230,-190),(-300,-230)],av=[(-120,-90),(-226,-120),(-316,-150)],bn=[(190,-30),(290,-20)],fn=-96,bv=[(200,10),(320,40)],fv=-88),
 dict(hoch=130,sx=1.16,sy=.88,a=2,J=1.,an=[(-220,-100),(-280,-40)],av=[(-100,-60),(-190,-30),(-262,20)],bn=[(180,-60),(230,10)],fn=-60,bv=[(200,-30),(262,60)],fv=-50),
 dict(hoch=20,sx=1.04,sy=.94,a=-20,J=.6,an=[(-170,-40),(-190,60)],hn='flach',han=pi*.62,av=[(-80,-40),(-130,20),(-140,92)],hv='flach',hav=pi*.62,bn=[(150,-110),(60,-10)],fn=20,bv=[(190,-90),(110,20)],fv=20),
 dict(hoch=-6,sx=1.22,sy=.66,a=0,J=.25,an=[(-150,-20),(-120,70)],hn='flach',han=pi*.6,av=[(-60,-20),(-60,40),(-30,86)],hv='flach',hav=pi*.55,bn=[(110,-20),(-50,40),(-70,72)],fn=0,bv=[(190,-40),(170,40),(60,72)],fv=0),
 dict(hoch=10,sx=.90,sy=1.20,a=20,J=.5,an=[(-170,-160),(-200,-230)],av=[(-70,-140),(-150,-150),(-190,-210)],bn=[(120,20),(150,66)],fn=-30,bv=[(150,10),(190,70)],fv=-34),
 dict(hoch=52,sx=1.10,sy=.96,a=26,J=.7,an=[(-200,-220),(-250,-300)],av=[(-110,-150),(-200,-190),(-270,-250)],bn=[(150,20),(220,80)],fn=-60,bv=[(170,30),(250,100)],fv=-64)]
def kroete_renn(c,x,y,s,i,g='angst',lw=4.6,fl=0,t=0,**k): D=dict(KR[i%6]);D.update(k.pop('D',{}));kroete_seite(c,x,y,s,D,g,lw,fl,t,**k)
# ------------------------------------------------------------------ together. somebody always has to hold somebody
def traegt(c,x,y,s,i,g='angst',gk='angst',lw=4.6,fl=0,t=0,wie='arm',renn=1,D=None,**k):
    """the tall one's got the short one. wie: 'arm' like a bride, 'nacken' on his neck, he steers with the ears"""
    L=LR if renn else [geh_l(j) for j in range(8)];D={**L[i%len(L)],**(D or {})};S=D['sp'];hx,hy,_=D['ko']
    if wie=='arm':
        kx,ky=hx-14+(i%3)*6,hy+352-(i%2)*10;z=20*(i%2)
        def m(G):
            c=G.c;c.save();c.translate(kx,ky);c.rotate(-16+(i%3)*7);kroete_sitz_k(G,gk,t,al=[(-120,-120),(-190,-150),(-200,-220),(-130,-290-z)],ar=[(120,-120),(196,-180),(230,-290),(200,-390)],be=[[(-62,-20),(-130,-60),(-180,-10),(-176,50-z)],[(66,-20),(20,40),(-50,60),(-110,80+z)]],fa=(30,40),s=.66);c.restore()
        D.update(an=[(kx+30,ky+30),(kx-60,ky+40),(kx-116,ky+6)],hn='flach',han=-pi*.6,av=[(kx+140,ky+20),(kx+60,ky+36),(kx-30,ky+14)],hv='flach',hav=pi*1.08);return lama_frei(c,x,y,s,D,g,lw,fl,t,mitte=m,**k)
    Q=bogen(S,14);p=Q[int(len(Q)*.66)];w=16-(i%3)*7;kx,ky=p[0]+70,p[1]+16-(i%2)*10;q=.70
    def h(G):
        c=G.c;f=lambda X,Y:(lambda d:(d[0]/q,d[1]/q))(drehen([(X-kx,Y-ky)],-w)[0]);e1,e2=f(hx+60,hy-168),f(hx+120,hy-130);c.save();c.translate(kx,ky);c.rotate(w);kroete_seite_k(G,gk,t,q,dict(a=0,J=.7,an=[(-90,-230),e1],av=[(-10,-74),(e2[0]*.7,e2[1]*.34-20),e2],hn='faust',hv='faust',bn=[(10,30),(-70,60)],fn=60,bv=[(60,40),(-20,80)],fv=60));c.restore()
    return lama_frei(c,x,y,s,D,g,lw,fl,t,hinten=h,**k)
def kroete_sitz_k(G,g,t,al,ar,be,fa=(0,0),muetz=0,s=.80,vorn=0,**k):
    """the toad, wherever somebody's put him"""
    c=G.c;c.save();c.scale(s,s);lw=G.lw;G.lw=lw/s
    for q,a_ in zip(be,fa): kroete_fuss(G,q,a_)
    for A,h,sg,b in((al,'haengt',1,1),(ar,'haengt',-1,2)): vorn&b or arm(G,A,16.,KRO,h,offen=0,hs=1.02,sg=sg)
    G.form([(glatt(KB_G.get(g,KB_L)),KRO)],[(glatt([(-104,-150),(0,-122),(112,-152),(130,-80),(96,10),(20,44),(-70,34),(-126,-20),(-130,-90)]),KROB)]);kopf_kroete(G,g,t=t,muetz=muetz,**k)
    for A,h,sg,b in((al,'haengt',1,1),(ar,'haengt',-1,2)): vorn&b and arm(G,A,16.,KRO,h,offen=22,hs=1.02,sg=sg)
    G.lw=lw;c.restore()
def kroete_seite_k(G,g,t,s=.78,D=None):
    c=G.c;c.save();c.scale(s,s);lw=G.lw;D=D or dict(a=6,J=.6,an=[(-170,-160),(-230,-200),(-270,-250)],av=[(-20,-110),(-130,-130),(-220,-190)],hn='faust',hv='faust',bn=[(0,20),(-90,40),(-150,20)],fn=80,bv=[(70,30),(-20,70),(-110,60)],fv=80)
    d=dict(D);c.translate(0,108+d.get('hoch',0));kroete_seite(c,0,0,1.,d,g,lw/s,0,t,boden=0);G.lw=lw;c.restore()
def umarmung(c,x,y,s,g='froh',gk='froh',lw=4.6,fl=0,t=0,fest=0.,fuesse=1):
    """he's picked him up. fest: how hard he squeezes"""
    c.save();c.translate(x,y);schatten(c,0,6,170*s);fl and c.scale(-1,1);c.scale(s,s);G=Tu(c,lw/s);f=fest
    for q in([(40,-190),(56,-110),(54,-32)],): lama_bein(G,q,0,0)
    S=[(20,-200),(40,-300),(44,-400),(16,-500),(-20,-580),(-34,-650)];B=schlauch(S,[88,108,92,62,48,46],(1,1));Q=bogen(S,12);b=pfad(list(map(tuple,Q+np.array([-30,0])))+list(map(tuple,(Q+np.array([-190,0]))[::-1])))
    arm(G,[(-20,-440),(-120,-420),(-210,-360),(-250,-300)],19.,LA,'flach',ha=pi*.6,offen=0,hs=1.12)
    lama_bein(G,[(-10,-190),(-34,-110),(-30,-32)],0,0);kopf_lama(G,-60,-690,-10,g,(B,b),ohr=(14,8),t=t)
    c.save();c.translate(-104,-250);c.rotate(8);kroete_sitz_k(G,gk,t,al=[(-120,-140),(-180,-200),(-130,-300),(0,-352)],ar=[(120,-130),(196,-170),(220,-270),(150,-330)],be=[[(-62,-20),(-80,40),(-70,90),(-84+16*sin(t*.5),140)],[(66,-20),(60,50),(80,100),(74-16*sin(t*.5),144)]],fa=(24,-10),s=.86*(1-.02*f));c.restore()
    arm(G,[(74,-436),(120,-330),(40,-262),(-110,-276-10*f)],20.,LA,'flach',ha=pi*1.02,offen=34,hs=1.12,sg=-1);c.restore()
def schiebt(c,x,y,s,i,g='wut',lw=4.6,fl=0,t=0,**k):
    """he leans on something that doesn't want to"""
    D=dict(sp=[(110,-230),(70,-290),(10,-340),(-60,-390),(-130,-420),(-180,-450)],R=[80,96,88,62,46,46],ko=(-206,-476,-26),ohr=(0,0),bn=[(60,-130),(110,-80),(120-30*(i%2),-32)],fn=-10,bv=[(190,-160),(250,-100),(300+30*(i%2),-34)],fv=-30,an=[(-140,-330),(-230,-330),(-300,-340)],hn='flach',han=pi,av=[(-100,-290),(-210,-270),(-296,-262)],hv='flach',hav=pi);lama_frei(c,x,y,s,D,g,lw,fl,t,**k)
# ------------------------------------------------------------------ before one's gone, and after
def staubring(G,x,y,u,s=1.,seed=1,cl='#F6EBCF'):
    """u 0..1: a ring of puffs, it opens and falls to pieces"""
    if u>=.97: return
    R=random.Random(seed);r=(50+190*u**.6)*s
    if u<.12: G.form([(ell(x+R.uniform(-40,40)*s,y+R.uniform(-40,40)*s,R.uniform(34,54)*s),cl) for _ in range(7)]);return
    n=13;P=[]
    for j in range(n):
        a=2*pi*j/n+R.uniform(-.1,.1);k=(1-u)**.8*R.uniform(.7,1.25)*58*s
        if k>5: P.append((ell(x+r*1.12*cos(a),y+r*.86*sin(a),k),cl))
    if u<.5: G.form(P)
    else: [G.form([p]) for p in P]
def drehbeine(G,x,y,t,cl,r=70.,huf=LAH):
    """his legs have left already. the rest hasn't noticed"""
    z=(t//2)%3;[G.form([(schlauch([(x,y-r*1.15),(x+r*.8*cos(a),y-r*.2+r*.5*sin(a)),(x+r*1.25*cos(a+.5),y+r*.62*sin(a+.5)+r*.2)],[20,17,14]),cl)]) for a in[z*2.1+k*2*pi/5 for k in range(5)]];[G.form([(ell(x+r*1.3*cos(a+.55),y+r*.66*sin(a+.55)+r*.2,17,13,a),huf)]) for a in[z*2.1+k*2*pi/5 for k in range(5)]]
    [G.strich([(x+r*1.7*k*cos(w),y+r*.2+r*.85*k*sin(w)) for w in np.linspace(a0+z,a0+z+1.5,9)],G.lw*.8,spitz=(.2,.2)) for k,a0 in((1.,0.),(1.16,2.2),(1.05,4.3))]
def streif(G,P,R,cl,cl2=None,n=4,seed=1):
    """a smear with dry-brush ends: the figure's pulled into stripes"""
    Q=bogen(P,10);d=np.gradient(Q,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6;N=np.stack([-d[:,1],d[:,0]],1);m=len(Q);r=np.interp(np.linspace(0,1,m),np.linspace(0,1,len(R)),R);rr=random.Random(seed)
    F=[(schlauch(P,R,(0,1)),cl)]
    for j in range(n): v=(j+.5)/n*2-1;a,b=0,int(m*.3);L=rr.uniform(60,190);p=Q[2]+N[2]*r[2]*v;F.append((schlauch([tuple(Q[b]+N[b]*r[b]*v),tuple(p),tuple(p-d[2]*L)],[r[0]*.9/n*1.2,r[0]*.9/n,2]),cl if (j%2==0 or not cl2) else cl2))
    G.form(F,[(schlauch([tuple(p) for p in (Q+N*(r*.5)[:,None])[::3]],[x_*.32 for x_ in R]),cl2)] if cl2 else []);[G.strich([tuple(p) for p in (Q+N*(r*v)[:,None])[int(m*.2):int(m*.8)]],G.lw*.6,spitz=(.2,.2)) for v in(-.35,.1)]
# ------------------------------------------------------------------ straight at us
def huf_unten(G,x,y,r,a=0.):
    c=G.c;c.save();c.translate(x,y);c.rotate(a);c.scale(r/60.,r/60.);lw=G.lw;G.lw=lw*60/r;G.form([(glatt([(-46,-40),(0,-54),(46,-40),(56,10),(34,52),(8,40,0),(0,14,0),(-8,40,0),(-34,52),(-56,10)]),LAH)]);G.form([(glatt([(-26,-22),(0,-32),(26,-22),(30,6),(16,22),(0,2),(-16,22),(-30,6)]),'#7A625A')],lw=G.lw*.7);G.lw=lw;c.restore()
def fuss_unten(G,x,y,r,a=0.):
    c=G.c;c.save();c.translate(x,y);c.rotate(a);c.scale(r/60.,r/60.);lw=G.lw;G.lw=lw*60/r;G.form([(glatt([(-26,50),(-34,10),(-66,-30,0),(-30,-26),(0,-74,0),(30,-26),(66,-30,0),(34,10),(26,50),(0,62)]),KRO)],[(ell(0,20,20,18),KROB),(ell(-36,-16,9),KROB),(ell(0,-44,10),KROB),(ell(36,-16,9),KROB)]);G.lw=lw;c.restore()
def lama_vorn(c,x,y,s,i,g=None,lw=4.6,t=0,boden=1,**k):
    """he's coming. head and hoof get big, the rest's still back there"""
    c.save();c.translate(x,y);i%=4;sg=1 if i<2 else -1;boden and schatten(c,0,6,190*s);c.scale(s*sg,s);G=Tu(c,lw/s);hoch=(0,46)[i%2];c.translate(0,-hoch)
    if i%2==0:                                                      # one hoof's in our face, the other's holding all of it
        G.form([(schlauch([(40,-200),(70,-110),(56,-30)],[24,22,17],(1,0)),LA)]);G.form([(glatt([(34,-34,0),(78,-34,0),(88,2,0),(26,2,0)]),LAH)]);S=[(20,-190),(14,-290),(-4,-390),(-16,-470)];ko=(-20,-520);al=[(60,-380),(150,-420),(176,-520),(130,-590)];ar=[(-60,-370),(-160,-340),(-230,-400),(-226,-480)]
    else: G.form([(schlauch([(44,-190),(110,-160),(90,-90)],[24,22,17],(1,0)),LA)]);G.form([(glatt(drehen([(70,-94,0),(110,-94,0),(120,-62,0),(60,-62,0)],30,(90,-90))),LAH)]);S=[(10,-190),(18,-290),(6,-390),(-4,-480)];ko=(-6,-540);al=[(60,-380),(170,-360),(240,-300),(290,-330)];ar=[(-60,-380),(-170,-360),(-240,-300),(-290,-330)]
    arm(G,al,18.,LA,'offen',offen=0,hs=1.2);arm(G,ar,18.,LA,'offen',offen=0,hs=1.2,sg=-1);B=schlauch(S,[70,86,66,50],(1,1));Q=bogen(S,8);b=schlauch([tuple(p) for p in Q[::4]],[34,42,34,28],(1,1));c.save();c.scale(sg,1);kk=dict(px=0.,py=.1,mund=1.0,lid=0.,br=14.,an=-.6,pony_=16.,muetz=0);kk.update(k);sp=(lambda p:p) if sg>0 else (lambda p:(lambda m,q:(p.transform(m,q),q)[1])(skia.Matrix.Scale(-1,1),skia.Path()));lama_kopf_f(G,ko[0]*sg,ko[1],(6,-5)[i%2]*sg,1.42,hals=(sp(B),sp(b)),dr=.25*sg,**kk);c.restore()
    if i%2==0: G.form([(schlauch([(-30,-200),(-90,-190),(-120,-130)],[28,36,46],(1,0)),LA)],offen=[(-22,-204,34)]);huf_unten(G,-124,-86,86,-12)
    else: G.form([(schlauch([(-30,-200),(-70,-150),(-64,-70)],[28,28,30],(1,0)),LA)],offen=[(-22,-204,34)]);huf_unten(G,-64,-44,46,8)
    c.restore()
def kroete_vorn(c,x,y,s,i,g='angst',lw=4.6,t=0,boden=1,**k):
    c.save();c.translate(x,y);i%=4;sg=1 if i<2 else -1;boden and schatten(c,0,6,170*s);c.scale(s*sg,s);G=Tu(c,lw/s)
    if i%2==0: kroete_fuss(G,[(66,-120),(110,-70),(100,-38)],0);q=dict(sx=1.06,sy=.94,ro=-7,dy=-6,al=[(-120,-112),(-210,-150),(-250,-230),(-214,-300)],ar=[(120,-112),(200,-150),(270,-130),(320,-190)])
    else: q=dict(sx=.96,sy=1.08,ro=5,dy=-60,al=[(-120,-112),(-210,-190),(-280,-250),(-330,-330)],ar=[(120,-112),(210,-190),(280,-250),(330,-330)])
    kroete_g(c,0,0,1.,g,be=[[(-40,-60),(-40,-50),(-40,-40)]]*2,lw=lw/s,hl='offen',hr='offen',t=t,**q,**k) if 0 else _kv(G,g,t,q,k)
    if i%2==0: G.form([(schlauch([(-60,-130),(-120,-130),(-150,-80)],[28,34,42],(1,0)),KRO)],offen=[(-54,-132,34)]);fuss_unten(G,-156,-46,92,-14)
    else: [(G.form([(schlauch([(u,-168),(u*1.7,-110),(u*1.4,-34)],[28,27,26],(1,0)),KRO)],offen=[(u*.94,-176,32)]),fuss_unten(G,u*1.4,-14,46,u*.16)) for u in(-64,68)]
    c.restore()
def _kv(G,g,t,q,k):
    c=G.c;c.save();c.scale(q['sx'],q['sy']);c.rotate(q['ro']);c.translate(0,-108+q['dy']);arm(G,q['al'],16.,KRO,'offen',offen=0,hs=1.15);arm(G,q['ar'],16.,KRO,'offen',offen=0,hs=1.15,sg=-1);G.form([(glatt(KB_G.get(g,KB_L)),KRO)],[(glatt([(-104,-150),(0,-122),(112,-152),(130,-80),(96,10),(20,44),(-70,34),(-126,-20),(-130,-90)]),KROB)]);[G.f(ell(u,v,r,r*.8),KROF) for u,v,r in((-118,-186,8),(120,-188,7),(-136,-110,6),(104,-214,5))];kopf_kroete(G,g,t=t,**k);c.restore()
if __name__=='__main__':
    import cv2
    w_=sys.argv[1] if len(sys.argv)>1 else 'a'
    if w_=='a':
        def f(c):
            for i,g in enumerate(('ruhig','angst','wut','stolz','schuld','lach','froh','skep','wehe')):
                x=230+(i%5)*370;y=330+(i//5)*400;G=Tu(c,4.6/1.0);N=[(20,20),(34,110),(30,240)];kopf_lama(G,x,y,0,g,hals=(schlauch([(24,0),(40,110),(40,260)] if 0 else [(x+24,y+10),(x+36,y+100),(x+30,y+210)],[50,46,50],(1,0)),schlauch([(x-10,y+30),(x-6,y+110),(x-10,y+230)],[36,30,34])),t=0)
        def g(c):
            for i,g in enumerate(('ruhig','angst','wut','stolz','schuld','lach','froh','skep','bitte')): kroete_g(c,200+(i%5)*380,500+(i//5)*540,1.,g)
        cv2.imwrite('/tmp/wer6a.jpg',np.vstack([bild(f),bild(g)])[...,::-1])
    if w_=='b':
        def f(c): [lama_renn(c,300+i%3*620,600+i//3*640,.74,i,t=i*2) for i in range(6)]
        def g(c): [kroete_renn(c,300+i%3*620,480+i//3*560,1.,i,t=i*2) for i in range(6)]
        cv2.imwrite('/tmp/wer6b.jpg',cv2.resize(np.vstack([bild(f,None,1920,1300),bild(g,None,1920,1120)]),None,fx=.8,fy=.8,interpolation=3)[...,::-1])
    if w_=='c':
        def f(c):
            [lama_frei(c,170+i*235,620,.62,geh_l(i),'ruhig' if i<4 else 'stolz',t=i) for i in range(8)]
        def g(c):
            for i in range(2): traegt(c,330+i*560,900,1.,1+i*2,'angst','angst',t=i*2)
            traegt(c,1500,900,1.,0,'angst','lach',wie='ruecken')
        def h(c):
            umarmung(c,300,840,1.);umarmung(c,760,840,1.,'schuld','wut');schiebt(c,1250,840,.9,0);G=Tu(c,4.6);[staubring(G,1560+(i%2)*230,200+(i//2)*260,(.05,.25,.5,.8)[i],.62) for i in range(4)];drehbeine(G,1700,820,2,LA);streif(G,[(1000,1000),(1300,960),(1700,990)],[60,80,50],LA,LAB)
        cv2.imwrite('/tmp/wer6c.jpg',cv2.resize(np.vstack([bild(f,None,1920,700),bild(g,None,1920,980),bild(h,None,1920,1080)]),None,fx=.8,fy=.8,interpolation=3)[...,::-1])
    if w_=='d':
        def f(c): [lama_vorn(c,260+i*470,860,.95,i,t=i*2) for i in range(4)]
        def g(c): [kroete_vorn(c,250+i*470,560,1.05,i,t=i*2) for i in range(4)]
        def h(c): [traegt(c,330+i*620,900,.96,i,'angst','angst',t=i*2) for i in range(3)]
        def j(c): [traegt(c,330+i*620,900,.96,i,'angst','lach',t=i*2,wie='nacken') for i in range(3)]
        cv2.imwrite('/tmp/wer6d.jpg',cv2.resize(np.vstack([bild(f,None,1920,960),bild(g,None,1920,640),bild(h,None,1920,960),bild(j,None,1920,960)]),None,fx=.6,fy=.6,interpolation=3)[...,::-1])
