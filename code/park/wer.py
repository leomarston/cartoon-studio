"""wer.py: who works at the crossing, drawn again. python3 wer.py -> /tmp/wer.png"""
from tusche import *
LA,LAB,LAH='#C89A63','#EFE3C9','#3E2D2A';KRO,KROB,KROF='#7C9A53','#D5CF9D','#5E7A3E';MU,ZUN,ZAH='#5A3038','#C9808A','#F7F2E2';KAP,KAPD='#3F5478','#1E2636'
def zaehne(G,K,P,n,h,unten=0):
    """single ones, round, and not all of them"""
    def f():
        for i in range(n): u=(i+.5)/n;q=int(u*(len(P)-1));p=P[q];w=hypot(*(P[-1]-P[0]))/n*.46;G.form([(glatt([(p[0]-w,p[1]-8*(1-2*unten),0),(p[0]+w,p[1]-8*(1-2*unten),0),(p[0]+w*.8,p[1]+h*(1-2*unten)*.7),(p[0],p[1]+h*(1-2*unten)),(p[0]-w*.8,p[1]+h*(1-2*unten)*.7)]),ZAH)],lw=G.lw*.5)
    G.clip(K,f)
def muetze(G,x,y,s=1.,a=0.,sg=1):
    c=G.c;c.save();c.translate(x,y);c.rotate(a);c.scale(s*sg,s);G.form([(glatt([(-44,2,0),(-50,-30),(-34,-46,0),(38,-48),(52,-30),(44,2,0)]),KAP)],[(pfad([(-70,-14),(70,-14),(70,10),(-70,10)]),'#D9B04A')]);G.strich([(-46,-14),(0,-11),(46,-14)],G.lw*.6);G.form([(glatt([(-34,0,0),(10,-4),(44,0),(74,12,0),(40,18),(0,14),(-34,8,0)]),KAPD)]);c.restore()
# ------------------------------------------------------------------ the tall one. he looks to the left, the picture is turned when he looks the other way
def lama_kopf(G,x,y,a=0.,s=1.,px=-1.,py=.1,mund=.0,lid=0.,br=0.,ohr=0.,kau=0.,zu='',unten=0.,an=0.,muetz=1,cu=0.,hals=None,kx=0.,**_):
    """hals: the neck, so that the two have one line round them"""
    c=G.c;J=mund;M=skia.Matrix();M.setScale(s,s);M.postRotate(a);M.postTranslate(x,y);tr=lambda p:(lambda q:(p.transform(M,q),q)[1])(skia.Path())
    c.save();c.concat(M)
    # ears first. one's folded, nobody knows why
    G.form([(glatt([(26,-104,0),(22,-150),(34,-204),(54,-226,0),(70,-190),(68,-140),(58,-98,0)]),LA)],[(glatt([(40,-108),(36,-150),(50,-206),(58,-160),(52,-108)]),'#DDAE96')])
    G.form([(glatt([(58,-92,0),(70,-140),(92,-172),(122,-180),(150,-160),(158,-128,0),(138,-134),(118,-132),(108,-108),(92,-74,0)]),LA)],[(glatt([(120,-130),(130,-150),(156,-150),(170,-120),(140,-110)]),'#DDAE96')]);G.strich([(98,-168),(116,-150),(120,-132)],G.lw*.72)
    if J>.03:                                                       # underneath
        G.form([(glatt([(10,10,0),(-60,22+30*J),(-126,14+52*J),(-150,22+58*J),(-140,44+60*J),(-96,56+58*J),(-30,58+34*J),(20,50),(40,20,0)]),LAB)])
    c.restore();K_=glatt([(70,60,0),(88,-10),(80,-78),(44,-116),(-4,-118),(-40,-96),(-62,-60),(-100,-50),(-142,-54),(-172,-42),(-182,-18),(-172,6),(-148,18-8*(J>.03)),(-104,20-10*(J>.03)),(-50,30-16*(J>.03)),(-10,42-22*(J>.03)),(20,62-28*(J>.03),0)]);cr=glatt([(-210,-90,0),(-92,-58),(-46,-40),(-20,-6),(0,60),(-10,110,0),(-220,90,0)])
    G.form(([(hals[0],LA)] if hals else [])+[(tr(K_),LA)],([(hals[1],LAB)] if hals else [])+[lambda c_:(c_.save(),c_.concat(M),G.f(K_,LA),c_.clipPath(K_,skia.ClipOp.kIntersect,True),G.f(cr,LAB),c_.restore())])
    c.save();c.concat(M)
    G.strich([(-42,33-17*(J>.03)),(-10,43-22*(J>.03)),(24,64-28*(J>.03)),(44,84-28*(J>.03))],G.lw*.98,spitz=(1.,.35))
    if J<=.03: G.strich([(-166+6*kau,-2+3*kau),(-118+8*kau,7+4*cu+5*kau),(-64,10+10*cu+2*kau),(-30,2+16*cu)],G.lw*.8,spitz=(.9,.4));G.strich([(-34,-5+16*cu),(-25,3+16*cu),(-27,12+14*cu)],G.lw*.7);G.strich([(-180,-20),(-170,-10),(-168,0)],G.lw*.7)
    else:
        K=glatt([(-6,-2,0),(-70,4),(-158,-6,0),(-148,24+56*J,0),(-120,18+52*J),(-58,24+30*J),(8,14,0)]);G.form([(K,MU)],[(glatt([(-10,30+20*J),(-60,18+34*J),(-112,20+52*J),(-120,60+60*J),(0,60+40*J)]),ZUN)],lw=G.lw*.8);zaehne(G,K,np.array([(-146,0),(-100,6),(-60,8),(-24,4)],float),4,17)
    G.strich([(-166,-34),(-156,-28),(-157,-20)],G.lw*.75);G.strich([(-142,-38),(-132,-31),(-134,-23)],G.lw*.75)
    auge(G,-52,-74,29,px+kx,py,lid,unten,LA,zu);auge(G,4,-80,34,px-kx,py,lid,unten,LA,zu)
    # hair like a mop
    G.form([(glatt([(88,-46,0),(100,-92),(78,-128),(34,-144),(-14,-138),(-46,-116,0),(-26,-119),(-34,-98,0),(-12,-117),(-4,-101,0),(14,-119),(30,-99,0),(44,-114),(60,-84,0),(66,-96),(76,-56,0)]),LAH)])
    G.strich([(-80,-116-br+an*8),(-60,-124-br),(-42,-118-br-an*8)],G.lw*.72)
    if muetz==1: muetze(G,14,-136,1.0,-10,-1)
    elif muetz==2: muetze(G,8,-140,.60,-8,-1)
    c.restore()
def lama_bein(G,q,a=0.,o=46):
    """a hose with a hoof. a: how far the toe hangs"""
    G.form([(schlauch(q,[30,28,23,20] if o else [27,25,22,20],(1,0)),LA)],offen=[(q[0][0]+8,q[0][1]+4,o)] if o else None);e=q[-1];c=G.c;c.save();c.translate(e[0],e[1]);c.rotate(a);G.form([(glatt([(-24,-8,0),(22,-8,0),(27,30,0),(-8,30),(-52,30,0),(-46,10)]),LAH)]);G.strich([(-26,28),(-24,14)],G.lw*.7,'#7A625A');c.restore()
def lama_sitz(c,x,y,s=1.,t=0,k={},al=None,ar=None,hl='haengt',hr='haengt',lw=4.6,nx=0.,ny=0.,al_vorn=0,hv=0,hal=None,har=None,mehr=(),ro=0.,sq=1.,be=None,fa=(0,0),**_):
    """sitting. x,y: what he's sitting on"""
    c.save();c.translate(x,y);c.scale(s*sq**-.5,s*sq);c.rotate(ro);G=Tu(c,lw/s);al=al or [(-60,-236),(-128,-196),(-152,-120),(-118,-58)];ar=ar or [(84,-262),(148,-206),(158,-118),(112,-58)]
    G.form([(glatt([(100,-60,0),(140,-86),(172,-74),(166,-50),(188,-40),(168,-24),(176,-4),(140,-6),(100,0,0)]),LA)])                                        # a bit of a tail
    [arm(G,m_,19.,LA,hl,offen=0,hs=1.12) for m_ in mehr];al_vorn or arm(G,al,19.,LA,hl,ha=hal,offen=0,hs=1.12)
    if be:                                                          # on his feet
        for q,a_,h_ in zip(be,fa,(1,0)): lama_bein(G,q,a_,46 if 0 else 0)
    # neck and body are one thing
    B=glatt([(20+nx,-560+ny),(60+nx*.8,-520+ny*.9),(68+nx*.5,-440+ny*.5),(84,-350),(112,-250),(126,-140),(116,-40),(70,6),(0,14),(-60,6),(-92,-40),(-92,-130),(-70,-230),(-48,-330),(-42+nx*.5,-430+ny*.5),(-46+nx*.8,-510+ny*.9),(-28+nx,-552+ny)]);br=glatt([(-150,-640,0),(-14+nx,-600,0),(0+nx*.8,-500+ny),(8,-400),(24,-290),(38,-170),(28,-60),(-10,40),(-150,60,0)]);lama_kopf(G,-2+nx,-560+ny,hals=(B,br),**k)
    for u,v,w in((92,-300,12),(100,-186,14),(76,-244,12),(66,-396,10),(60,-120,12)): G.strich([(u-w,v-2),(u-w*.4,v+6),(u+w*.3,v),(u+w,v+7)],G.lw*.62)
    for u,v,w in((-30,-200,11),(-6,-140,12),(-22,-300,9),(-14,-400,8)): G.strich([(u-w,v),(u-w*.2,v+6),(u+w,v+1)],G.lw*.55)
    # legs, and what he's got for feet
    for q in(() if be else ([(-34,-40),(-108,-72),(-140,-26),(-132,90)],[(46,-30),(-22,-64),(-50,-16),(-44,100)])): lama_bein(G,q,0,46)
    al_vorn and arm(G,al,19.,LA,hl,ha=hal,offen=30,hs=1.12)
    if hv: e,q=al[-1],al[-2];a_=hal if hal is not None else atan2(e[1]-q[1],e[0]-q[0]);H,L=haende(e[:2],a_,hl,1.12);G.form([(h,LA) for h in H],offen=[(e[0]-cos(a_)*12,e[1]-sin(a_)*12,15)]);[G.strich(l,G.lw*.62) for l in L]
    arm(G,ar,19.,LA,hr,ha=har,offen=30.,hs=1.12,sg=-1);c.restore()
# ------------------------------------------------------------------ the short one. mostly mouth
def kroete_sitz(c,x,y,s=1.,t=0,mund=0.,px=1.,py=0.,lid=0.,unten=0.,zu='',br=0.,an=0.,cu=0.,al=None,ar=None,hl='haengt',hr='offen',lw=4.6,sq=1.,muetz=1,vorn=0,hal=None,har=None,mehr=(),ro=0.,zunge=None,laub=0,backe=0.,be=None,fa=(0,0),dr=0.,**_):
    c.save();c.translate(x,y);c.scale(s*sq**-.5,s*sq);c.rotate(ro);G=Tu(c,lw/s);al=al or [(-120,-112),(-182,-118),(-206,-66),(-176,-14)];ar=ar or [(120,-112),(196,-92),(212,-150),(196,-206)];J=mund
    for q,a_ in zip(be or ([(-66,-30),(-150,-56),(-180,-10),(-152,70)],[(70,-30),(150,-52),(178,-6),(150,74)]),fa):
        G.form([(schlauch(q,[26,24,20,17] if be else [34,28,20,17],(1,0)),KRO)]);e=q[-1];c.save();c.translate(e[0],e[1]);c.rotate(a_);c.translate(-e[0]+12*dr,-e[1]);G.form([(glatt([(e[0]-17,e[1]-6,0),(e[0]+17,e[1]-6,0),(e[0]+26,e[1]+20),(e[0]+58,e[1]+32,0),(e[0]+30,e[1]+34),(e[0]+18,e[1]+42,0),(e[0]+2,e[1]+34),(e[0]-18,e[1]+42,0),(e[0]-26,e[1]+32),(e[0]-56,e[1]+32,0),(e[0]-24,e[1]+16)]),KRO)],offen=[(e[0]-12*dr,e[1]-8,18)]);c.restore()
    [arm(G,m_,16.,KRO,hr,offen=0,hs=1.02,sg=-1) for m_ in mehr];vorn&1 or arm(G,al,16.,KRO,hl,ha=hal,offen=0,hs=1.02);vorn&2 or arm(G,ar,16.,KRO,hr,ha=har,offen=0,hs=1.02,sg=-1)
    B=glatt([(4,-300,0),(26,-332),(62,-342),(98,-324),(112,-284),(114,-250),(134,-206),(150,-140),(150,-68),(118,-8),(50,14),(-40,14),(-114,-6),(-150,-66),(-148,-140),(-128,-206),(-104,-248),(-100,-284),(-86,-318),(-52,-334),(-18,-326)]);G.form([(B,KRO)],[(glatt([(-104,-150),(0,-122),(112,-152),(130,-80),(96,10),(20,44),(-70,34),(-126,-20),(-130,-90)]),KROB)] if not dr else [(glatt([(-104+dr*46,-150),(0+dr*40,-122),(112+dr*40,-152),(130+dr*40,-80),(96+dr*40,10),(20+dr*30,44),(-70+dr*46,34),(-126+dr*52,-20),(-130+dr*54,-90)]),KROB)]);c.save();c.translate(20*dr,0)
    for u,v,r in((-118,-186,8),(-98,-210,5),(120,-188,7),(-136,-110,6),(104,-214,5)): G.f(ell(u,v,r,r*.8),KROF)
    c.restore();D=dr;c.save();c.translate(16*D,0);c.scale(1-.10*abs(D),1)
    # the mouth goes from here to there
    if J>.03:
        K=glatt([(-126,-180-10*cu,0),(-60,-168),(10,-164),(70,-168),(130,-182-10*cu,0),(112,-164+70*J),(60,-144+112*J),(0,-138+122*J),(-60,-146+110*J),(-110,-166+66*J)]);G.form([(K,MU)],[(glatt([(-70,-124+100*J),(-20,-152+96*J),(16,-142+96*J),(56,-154+98*J),(90,-124+90*J),(60,20+100*J),(-60,20+100*J)]),ZUN)],lw=G.lw*.9);zaehne(G,K,bogen([(-104,-174),(-60,-168),(10,-164),(70,-168),(108,-176)]),6,15)
    else: G.strich([(-122,-178-16*cu),(-70,-162+4*cu),(4,-156+8*cu),(76,-162+4*cu),(126,-180-16*cu)],G.lw*.95,spitz=(.8,.8));[G.strich([(sg*122+2,-190-16*cu),(sg*131+2,-180-16*cu),(sg*125+2,-168-15*cu)],G.lw*.7) for sg in(-1,1)]
    [G.strich([(u+22*D,-206),(u+22*D+4*sg,-200)],G.lw*.8) for u,sg in((4,-1),(26,1))];c.restore()
    # eyes. they're on top, because there was no room anywhere else
    auge(G,-43,-270,41,px,py,lid,unten,KRO,zu);auge(G,46,-274,45,px,py,lid,unten,KRO,zu)
    G.strich([(-74,-346-br+an*9),(-48,-354-br),(-24,-346-br-an*9)],G.lw*.8);G.strich([(50,-356-br-an*9),(76,-362-br),(100,-350-br+an*9)],G.lw*.8)
    if muetz==1: muetze(G,7,-316,.60,-5,1)
    elif muetz==2: muetze(G,6,-322,1.0,-3,1)
    vorn&1 and arm(G,al,16.,KRO,hl,ha=hal,offen=22.,hs=1.02);vorn&2 and arm(G,ar,16.,KRO,hr,ha=har,offen=22.,hs=1.02,sg=-1);c.restore()
# ------------------------------------------------------------------ what they sit on
def sofa(c,x,y,s=1.,lw=4.6,L=430.):
    """somebody put it out. it's better out here anyway. y: the ground, the seat's 170 above it"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);A,B_,C='#B9A7A6','#CDBFBB','#9C8A8C'
    for u in(-L+20,L-30): G.form([(glatt([(u-16,-40,0),(u+18,-40,0),(u+12,0,0),(u-10,0,0)]),'#6B4C3A')])
    G.form([(glatt([(-L+34,-150,0),(-L+20,-300),(-L+44,-372),(-L+120,-392),(-120,-398),(0,-392),(130,-400),(L-110,-390),(L-38,-370),(L-22,-300),(L-36,-150,0)]),A)]);G.strich([(-138,-392),(-146,-300),(-140,-190)],lw*.85/s,spitz=(.9,.5));G.strich([(146,-394),(152,-300),(146,-190)],lw*.85/s,spitz=(.9,.5));[G.strich([(u,-388),(u+7,-366),(u+2,-344)],lw*.62/s) for u in(-160,-118,126,168)]
    G.form([(glatt([(-L+6,-196,0),(-120,-204),(0,-198),(130,-204),(L-6,-196,0),(L-2,-120),(L-10,-104,0),(-L+10,-104,0),(-L+2,-120)]),B_)]);G.strich([(-142,-200),(-146,-150),(-142,-108)],lw*.85/s,spitz=(1,.6));G.strich([(148,-201),(152,-150),(148,-108)],lw*.85/s,spitz=(1,.6))
    G.form([(glatt([(-L+2,-106,0),(0,-102),(L-2,-106,0),(L-8,-36,0),(0,-32),(-L+8,-36,0)]),A)]);G.strich([(-L+60,-60),(-L+150,-56),(-L+230,-60)],lw*.6/s)
    for sg in(-1,1): G.form([(glatt([(sg*(L-26),-30,0),(sg*(L-34),-230),(sg*(L-52),-262),(sg*(L-24),-292),(sg*(L+26),-294),(sg*(L+58),-262),(sg*(L+44),-226),(sg*(L+38),-30,0)]),A)]);G.strich([(sg*(L-50),-258),(sg*(L-20),-242),(sg*(L+20),-242),(sg*(L+50),-256)],lw*.8/s);G.strich([(sg*(L-8),-226),(sg*(L-2),-140),(sg*(L-8),-60)],lw*.6/s,spitz=(.3,.3))
    # a patch, and what's coming out next to it
    G.form([(glatt([(196,-340,0),(262,-350,0),(270,-292,0),(204,-284,0)]),'#8FA08F')],lw=lw*.7/s);[G.strich([p,q],lw*.6/s,glatt_=False) for p,q in(((204,-350),(208,-332)),((230,-354),(233,-336)),((256,-342),(272,-346)),((262,-304),(279,-306)),((240,-296),(243,-278)),((214,-292),(216,-274)),((188,-300),(206,-303)))];c.restore()
def becher(c,x,y,s=1.,lw=4.6,cl='#D9695A'):
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);G.form([(schlauch([(20,-47),(43,-45),(39,-17),(18,-15)],4.2),cl)],lw=lw*.85/s);G.form([(glatt([(-25,-58,0),(25,-58,0),(20,0,0),(-20,0,0)]),cl)]);G.form([(ell(0,-58,25,6.5),'#F3EBDD')],lw=lw*.8/s);c.restore()
def schranke(c,x,y,a=0.,s=1.,L=900.,lw=4.6):
    """a: 0 it's down, 90 it's up"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);G.form([(glatt([(-34,0,0),(-26,-190,0),(26,-190,0),(34,0,0)]),'#8C9296')]);c.save();c.translate(0,-160);c.rotate(-a);G.form([(glatt([(-150,-20,0),(L,-12,0),(L+8,0),(L,12,0),(-150,20,0)]),'#F0E9DA')],[(pfad([(u,-40),(u+80,-40),(u+66,40),(u-14,40)]),'#C4524A') for u in range(60,int(L),170)]);G.form([(glatt([(-214,-42,0),(-120,-44,0),(-116,40,0),(-210,44,0)]),'#6A7075')]);c.restore();G.form([(ell(0,-160,17),'#D9B04A')]);c.restore()
ZI,ZID,ZIL='#D7B457','#B8923F','#E9D08A'
def zug(c,u0,lw=4.6,L=3.2,wackel=0.,vx=640.,vy=664.):
    """the four o'clock. it comes along the line in the painting. u0: how near its front is (1: at the lower edge)"""
    G=Tu(c,lw);K=1320-vy;P=lambda u,xr,h:(vx+(xr-vx)*u+wackel*u,vy+K*u-h*u);u1=1/(1/u0+L);X0,X1=-850.,40.;H_=1010.
    G.form([(pfad([P(u0,X1,60),P(u1,X1,60),P(u1,X1,H_-40),P(u0,X1,H_-40)]),ZID)],[(pfad([P(u0,X1,60),P(u1,X1,60),P(u1,X1,230),P(u0,X1,230)]),'#6F757C')])
    for i in range(5): a,b=1/(1/u0+L*(.10+i*.18)),1/(1/u0+L*(.10+i*.18+.12));G.form([(pfad([P(a,X1,520),P(b,X1,520),P(b,X1,800),P(a,X1,800)]),'#CFE0E0')],lw=lw*.8)
    T=lambda x,h:P(u0,x,h);B=glatt([(*T(X0,70),0),(*T(X0-6,520),),(*T(X0+40,930),),(*T(X0+150,1010),0),(*T(X1-150,1010),0),(*T(X1-40,930),),(*T(X1+6,520),),(*T(X1,70),0)]);G.form([(pfad([T(X0+60,0),T(X1-60,0),T(X1-60,120),T(X0+60,120)]),'#33363B')]);G.form([(B,ZI)],[(pfad([T(X0-60,60),T(X1+60,60),T(X1+60,230),T(X0-60,230)]),'#6F757C'),(pfad([T(X0-60,560),T(X1+60,560),T(X1+60,600),T(X0-60,600)]),'#8E3F3A')])
    for a,b in((X0+90,-430),(-380,X1-90)): G.form([(glatt([(*T(a,650),0),(*T(a+10,880),0),(*T(b-10,880),0),(*T(b,650),0)]),'#CFE0E0')],lw=lw*.9)
    for x in(X0+150,X1-150): G.form([(ell(*T(x,390),66*u0),'#FBF3CF')],lw=lw*.9);G.strich([T(x-30,410),T(x-6,424)],lw*.6)
    [G.strich([T(X0+250,300+k*40),T(X1-250,300+k*40)],lw*.8) for k in range(4)]
def blatt(c,x,y,a,s=1.,lw=3.,cl='#8FB34C'):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s*abs(cos(a*.03))*.6+s*.4);G=Tu(c,lw/s);G.form([(glatt([(-20,0,0),(-4,-10),(20,-2,0),(-2,8)]),cl)]);G.strich([(-26,2),(-6,0),(12,-1)],lw*.6/s);c.restore()
def pfosten(c,x,y,a,s=1.,lw=4.6,L=1080.,bim=0.,t=0,hebel=0.):
    """the barrier. a: how far up. bim: it's ringing. hebel: 0 the lever's up, 1 it's down"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);G.form([(glatt([(-44,0,0),(-32,-196,0),(32,-196,0),(44,0,0)]),'#8C9296')]);G.strich([(-20,-30),(-14,-170)],lw*.6/s)
    c.save();c.translate(20,-96);c.rotate(-50+84*hebel);G.form([(schlauch([(0,0),(40,0)],7.),'#6A7075'),(ell(54,0,15),'#C4524A')]);c.restore()
    c.save();c.translate(0,-160);c.rotate(-a);G.form([(glatt([(-150,-20,0),(L,-12,0),(L+8,0),(L,12,0),(-150,20,0)]),'#F0E9DA')],[(pfad([(u,-40),(u+80,-40),(u+66,40),(u-14,40)]),'#C4524A') for u in range(60,int(L),170)]);G.form([(glatt([(-214,-42,0),(-120,-44,0),(-116,40,0),(-210,44,0)]),'#6A7075')]);c.restore();G.form([(ell(0,-160,19),'#D9B04A')])
    w=9*bim*sin(t*2.6);c.save();c.translate(0,-196);c.rotate(w);G.form([(glatt([(-6,0,0),(-6,-30,0),(6,-30,0),(6,0,0)]),'#6A7075')]);G.form([(ell(0,-34,13),'#5B6167')]);G.form([(glatt([(-46,-40,0),(-38,-84),(0,-106),(38,-84),(46,-40,0)]),'#D9B04A')]);G.strich([(-22,-62),(-12,-84),(4,-92)],lw*.6/s);c.restore()
    if bim>.4 and int(t/2)%2==0: [G.strich([(sg*(62+k*20),-112-k*4),(sg*(74+k*20),-74),(sg*(64+k*20),-40+k*4)],lw*.8/s) for sg in(-1,1) for k in(0,1)]
    c.restore()
if __name__=='__main__':
    import cv2
    def f(c): lama_sitz(c,1420,900,1.);kroete_sitz(c,420,900,1.15,mund=.55,cu=1.);lama_sitz(c,980,900,.8,k=dict(mund=.6,lid=.3));
    cv2.imwrite('/tmp/wer.png',bild(f)[...,::-1])
