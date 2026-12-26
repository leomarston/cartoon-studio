"""wer3.py: heads that turn (front, a bit to the side, from behind), and the people who sit about at the barber's. python3 wer3.py -> /tmp/wer3.png"""
from wer2 import *
HA,HAS='#3E2D2A','#75594D'
def pony(G,L,D=0.,schief=0.,wind=0.,seed=3,heb=0.,cl=HA,cs=HAS,strich=1):
    """the fringe. L: how far down. 26 is as it should be, 104 and he can't see a thing. schief: crooked. heb: somebody's lifting it"""
    L0=L;L=L+(32-L)*heb if L>32 else L;R=random.Random(seed);n=7;x0,x1=-74+8*D,78+8*D;T=[];y0=-112
    for i in range(n+1):
        u=i/n;x=x1+(x0-x1)*u;y=y0+L*(1+.10*sin(i*2.1+seed))+schief*(u-.5)*34*(1 if i%2 else .4);T.append((x+wind*(L/60.)*14,y))
    P=[(x0-4,-74,0),(x0,-116),(-22+6*D,-148),(30+6*D,-148),(x1,-114),(x1+4,-72,0)];U=[]
    for i in range(n): a,b=T[i],T[i+1];U+=[(a[0],a[1]-(L*.22+7),) if i else (x1+3,min(-66,a[1]-8)),((a[0]+b[0])/2+wind*6,max(a[1],b[1])+6+.06*L,0)]
    G.form([(glatt(P+U+[(x0-3,min(-66,T[-1][1]-8))]),cl)])
    if heb>.1: k=heb;G.form([(glatt([(-58+8*D,-118,0),(-72-30*k,-128-12*k),(-92-44*k,-120-30*k),(-118-44*k,-96-46*k,0),(-100-38*k,-92-24*k),(-112-36*k,-74-34*k,0),(-88-26*k,-84-6*k),(-74,-84,0)]),cl)])
    if strich and L>40: [G.strich([((a[0]+b[0])/2*.8+2,-128+abs(i-3)*4),((a[0]+b[0])/2*.96,-112+L*.45),((a[0]+b[0])/2+wind*5,-112+L*.84)],G.lw*.6,cs) for i,(a,b) in enumerate(zip(T,T[1:]))]
def lama_kopf_f(G,x,y,a=0.,s=1.,dr=0.,px=0.,py=.1,mund=0.,lid=0.,unten=0.,br=0.,an=0.,cu=0.,pony_=26.,schief=0.,wind=0.,heb=0.,muetz=1,hals=None,hinten=0,kx=0.,zu='',haar=None,**_):
    """from the front. dr -1..1: he turns his head a little. hinten: from behind"""
    c=G.c;D=dr;J=mund;M=skia.Matrix();M.setScale(s,s);M.postRotate(a);M.postTranslate(x,y);tr=lambda p:(lambda q:(p.transform(M,q),q)[1])(skia.Path());c.save();c.concat(M)
    G.form([(glatt([(-30,-92,0),(-66,-108),(-84,-160),(-78,-214),(-58,-236,0),(-38,-200),(-28,-150),(-18,-112,0)]),LA)],[] if hinten else [(glatt([(-52,-120),(-68,-160),(-62,-216),(-46,-170),(-38,-126)]),'#DDAE96')]);G.form([(glatt([(26,-96,0),(44,-146),(74,-176),(110,-178),(136,-152),(142,-124,0),(120,-132),(98,-130),(86,-106),(66,-78,0)]),LA)],[] if hinten else [(glatt([(104,-130),(116,-152),(146,-150),(154,-118),(122,-110)]),'#DDAE96')]);G.strich([(84,-168),(100,-150),(100,-132)],G.lw*.72)
    c.restore();K_=glatt([(-66,-96),(0,-124),(66,-96),(82,-48),(72,0),(56,44),(46,80),(-46,80),(-56,44),(-72,0),(-82,-48)]);G.form(([(hals[0],LA)] if hals else [])+[(tr(K_),LA)],[(hals[1],LAB)] if hals and not hinten else []);c.save();c.concat(M)
    if hinten:
        G.form([(glatt([(-80,-60,0),(-78,-112),(-30,-148),(34,-148),(80,-110),(84,-58,0),(70,-20),(60,-34,0),(44,2),(32,-16,0),(12,14),(0,-10,0),(-16,12),(-30,-14,0),(-46,4),(-58,-30,0),(-72,-18)]),HA)]);[G.strich([(u*.6,-120),(u*.85,-70),(u,-30)],G.lw*.6,HAS) for u in(-50,-20,14,46)]
    else:
        X=26*D
        if J>.03: G.form([(glatt([(X-50,40,0),(X-56,64+50*J),(X-36,86+62*J),(X,92+66*J),(X+36,86+62*J),(X+56,64+50*J),(X+50,40,0)]),LAB)]);K=glatt([(X-44,46,0),(X-46,62+40*J),(X-26,74+52*J),(X,78+56*J),(X+26,74+52*J),(X+46,62+40*J),(X+44,46,0)]);G.form([(K,MU)],[(ell(X,84+56*J,30,18+8*J),ZUN)],lw=G.lw*.8);zaehne(G,K,bogen([(X-34,60),(X,70),(X+34,60)]),4,15)
        S_=glatt([(X-34,-40),(X,-48),(X+34,-40),(X+52,0),(X+60,40),(X+42,70),(X+8,72),(X,66,0),(X-8,72),(X-42,70),(X-60,40),(X-52,0)]) if J>.03 else glatt([(X-34,-40),(X,-48),(X+34,-40),(X+52,0),(X+61,42),(X+42,78),(X,90),(X-42,78),(X-61,42),(X-52,0)]);G.form([(S_,LAB)],offen=[(X,-52,50)])
        [G.strich([(X+sg*13,2),(X+sg*21,8),(X+sg*18,18)],G.lw*.8) for sg in(-1,1)]
        if J<=.03: G.strich([(X-42,46-10*cu),(X-22,54+4*cu),(X,44+6*cu),(X+22,54+4*cu),(X+42,46-10*cu)],G.lw*.85);G.strich([(X,26),(X,42+6*cu)],G.lw*.7)
        auge(G,-34+15*D,-62,31,px+kx,py,lid,unten,LA,zu);auge(G,31+15*D,-64,33,px-kx,py,lid,unten,LA,zu)
        if pony_<70: G.strich([(-62+12*D,-104-br+an*8),(-38+12*D,-110-br),(-16+12*D,-104-br-an*8)],G.lw*.75);G.strich([(16+12*D,-106-br-an*8),(38+12*D,-112-br),(62+12*D,-104-br+an*8)],G.lw*.75)
        if haar: haar(G)
        elif pony_>0: pony(G,pony_,D,schief,wind,heb=heb)
    if muetz: muetze(G,4+8*D,-140,1.02,-3-3*D,1 if D>=0 else -1)
    c.restore()
def lama_f(c,x,y,s=1.,k={},al=None,ar=None,hl='haengt',hr='haengt',hal=None,har=None,lw=4.6,steh=0,be=None,fa=(0,0),nx=0.,ny=0.,sq=1.,ro=0.,hinten=0,umhang=0,vorn=3,**_):
    """x,y: what he sits on, or where his feet are when steh=1"""
    c.save();c.translate(x,y);c.rotate(ro);c.scale(s*sq**-.5,s*sq);steh and c.translate(0,-180);G=Tu(c,lw/s);al=al or [(-64,-236),(-142,-210),(-158,-120),(-104,-58)];ar=ar or [(64,-236),(142,-210),(158,-120),(104,-58)];al=[(-64,-236)]+list(al[1:]);ar=[(64,-236)]+list(ar[1:])
    def bein(q,a):
        G.form([(schlauch(q,[28,26,23,20],(1,0)),LA)]);e=q[-1];c.save();c.translate(e[0],e[1]);c.rotate(a);G.form([(glatt([(-23,-8,0),(23,-8,0),(33,30,0),(-33,30,0)]),LAH)]);G.strich([(0,4),(0,28)],G.lw*.7,'#7A625A');c.restore()
    B_=be or ([[(-46,-30),(-50,50),(-48,110),(-47,150)],[(46,-30),(50,50),(48,110),(47,150)]] if steh else [[(-54,-24),(-100,-50),(-112,6),(-102,92)],[(54,-24),(100,-50),(112,6),(102,92)]])
    if steh: [bein(q,a) for q,a in zip(B_,fa)]
    if not umhang: vorn&1 or arm(G,al,19.,LA,hl,ha=hal,offen=0,hs=1.12);vorn&2 or arm(G,ar,19.,LA,hr,ha=har,offen=0,hs=1.12,sg=-1)
    B=glatt([(-32+nx,-600+ny,0),(-40+nx*.8,-520+ny),(-50+nx*.4,-420+ny*.5),(-66,-330),(-104,-220),(-118,-110),(-92,-12),(0,14),(92,-12),(118,-110),(104,-220),(66,-330),(50+nx*.4,-420+ny*.5),(40+nx*.8,-520+ny),(32+nx,-600+ny,0)]);br=glatt([(-24+nx,-600+ny,0),(-26+nx*.8,-500+ny),(-32+nx*.3,-400+ny*.4),(-36,-290),(-44,-170),(-46,-50),(0,2),(46,-50),(44,-170),(36,-290),(32+nx*.3,-400+ny*.4),(26+nx*.8,-500+ny),(24+nx,-600+ny,0)])
    lama_kopf_f(G,nx,-560+ny,hals=(B,br),hinten=hinten,**k)
    if hinten: G.form([(glatt([(-26,-40,0),(-34,-70),(-10,-92),(16,-90),(34,-66),(24,-40,0),(14,-54),(2,-34,0),(-10,-54)]),LA)])
    for u,v,w in((-80,-240,11),(84,-200,12),(-92,-120,11),(56,-380,9),(94,-100,10)): G.strich([(u-w,v-2),(u-w*.4,v+6),(u+w*.3,v),(u+w,v+7)],G.lw*.62)
    if not hinten: [G.strich([(u-w,v),(u-w*.2,v+6),(u+w,v+1)],G.lw*.55) for u,v,w in((-24,-200,11),(16,-140,12),(6,-300,9))]
    if not steh and not umhang: [bein(q,a) for q,a in zip(B_,fa)]
    if umhang: G.form([(glatt([(-52,-440,0),(-120,-330),(-176,-160),(-196,60,0),(-120,84),(-50,66),(20,88),(110,68),(196,60,0),(176,-160),(120,-330),(52,-440,0),(0,-424)]),'#DDE6E2')],[(pfad([(u-10,-500),(u+10,-500),(u*2.3+16,140),(u*2.3-16,140)]),'#B9CFCB') for u in(-74,-36,2,40,78)]);[G.strich([(u*.6,-300),(u,-100),(u*1.1,40)],G.lw*.65) for u in(-110,120)];G.form([(glatt([(-54,-448),(0,-434),(54,-448),(56,-422),(0,-406),(-56,-422)]),'#F4F7F4')])
    if not umhang: vorn&1 and arm(G,al,19.,LA,hl,ha=hal,offen=30,hs=1.12);vorn&2 and arm(G,ar,19.,LA,hr,ha=har,offen=30.,hs=1.12,sg=-1)
    c.restore()
def kroete_h(c,x,y,s=1.,be=None,fa=(0,0),al=None,ar=None,hl='haengt',hr='haengt',lw=4.6,ro=0.,sq=1.,steh=1,muetz=1,**_):
    """from behind"""
    c.save();c.translate(x,y);c.rotate(ro);c.scale(s*sq**-.5,s*sq);steh and c.translate(0,-108);G=Tu(c,lw/s);al=al or [(-110,-120),(-176,-112),(-196,-60),(-160,-6)];ar=ar or [(110,-120),(176,-112),(196,-60),(160,-6)]
    for q,a_ in zip(be or KSTEH,fa): G.form([(schlauch(q,[26,24,20,17],(1,0)),KRO)]);e=q[-1];c.save();c.translate(*e);c.rotate(a_);G.form([(glatt([(-17,-6,0),(17,-6,0),(24,18),(48,26,0),(22,30),(10,36,0),(-8,30),(-26,36,0),(-28,28),(-50,26,0),(-22,14)]),KRO)],offen=[(0,-8,18)]);c.restore()
    arm(G,al,16.,KRO,hl,offen=0,hs=1.02);arm(G,ar,16.,KRO,hr,offen=0,hs=1.02,sg=-1);B=glatt([(-4,-304,0),(-26,-332),(-62,-342),(-98,-324),(-112,-284),(-114,-250),(-134,-206),(-150,-140),(-150,-68),(-118,-8),(-50,14),(40,14),(114,-6),(150,-66),(148,-140),(128,-206),(104,-248),(100,-284),(86,-318),(52,-334),(18,-326)]);G.form([(B,KRO)])
    for u,v,r in((-70,-190,15),(-30,-150,9),(54,-200,13),(90,-130,17),(20,-90,12),(-86,-90,11),(-10,-220,7)): G.f(ell(u,v,r,r*.8),KROF)
    G.strich([(-96,-270),(-60,-258),(-24,-272)],G.lw*.7);G.strich([(22,-274),(56,-260),(92,-272)],G.lw*.7);muetz and muetze(G,-4,-314,.60,4,-1);c.restore()
# ------------------------------------------------------------------ the barber. he hasn't got scissors, he is scissors
KB_,KBD,KBL='#D4764F','#A9502F','#F0CBA6'
def zange(G,x,y,a,o=.3,s=1.,sg=1):
    """a: where it points (rad), o: how far open"""
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s*sg);J=[(-6,-6,0),(8,-40),(52,-58),(104,-40),(136,2,0),(100,-8),(76,-2,0),(66,-10),(44,-2,0),(32,-10),(0,10,0)]
    for v in(1,-1): c.save();c.rotate(-34*o*v);c.scale(1,v*(1 if v>0 else .82));G.form([(glatt(J),KB_)],[(pfad([(108,-80),(160,-80),(160,40),(108,40)]),KBD)]);c.restore()
    G.form([(ell(-2,0,26,24),KB_)]);c.restore()
def krebs(c,x,y,s=1.,al=None,ar=None,zl=.25,zr=.25,wl=None,wr=None,px=0.,py=0.,lid=.18,br=0.,an=0.,mund=0.,ro=0.,sq=1.,dr=0.,geht=None,lw=4.6,zu='',bart=0.,vorn=1,**_):
    c.save();c.translate(x,y);c.rotate(ro);c.scale(s*sq**-.5,s*sq);G=Tu(c,lw/s);al=al or [(-120,-176),(-196,-170),(-214,-250)];ar=ar or [(120,-176),(196,-170),(214,-250)]
    for i in range(3):
        for sg in(-1,1): h=0 if geht is None else 20*max(0,sin(2*pi*(geht+i*.33+(sg>0)*.5)));w=0 if geht is None else 14*cos(2*pi*(geht+i*.33+(sg>0)*.5));G.form([(schlauch([(sg*(60+i*22),-104),(sg*(104+i*36)+w*.5,-112-h),(sg*(98+i*40)+w,-6-h)],[13,11,6]),KBD)])
    def a_(P,o,w,sg): e,q=P[-1],P[-2];G.form([(schlauch(P,15),KB_)],offen=[(*P[0][:2],24)] if vorn else None);zange(G,*e[:2],w if w is not None else atan2(e[1]-q[1],e[0]-q[0]),o,1.05,sg)
    vorn or (a_(al,zl,wl,-1),a_(ar,zr,wr,1))
    [G.form([(schlauch([(u*.8+8*dr,-230),(u+10*dr,-292)],11),KB_)]) for u in(-26,28)]
    G.form([(glatt([(-152,-168),(-118,-232),(0,-258),(118,-232),(152,-168),(124,-92),(0,-62),(-124,-92)]),KB_)],[(glatt([(-120,-140),(0,-156),(120,-140),(130,-60),(0,-40),(-130,-60)]),KBL)]);[G.strich([(u-14,-226+abs(u)*.12),(u,-232+abs(u)*.12),(u+14,-226+abs(u)*.12)],G.lw*.65) for u in(-70,64)]
    X=14*dr;G.form([(glatt([(X-80,-150,0),(X+80,-150,0),(X+92,-84),(X+64,-40,0),(X-64,-40,0),(X-92,-84)]),'#F6F2E8')]);G.form([(glatt([(X+2,-126,0),(X+24,-126,0),(X+24,-92,0),(X+2,-92,0)]),'#5E8FA0')],lw=G.lw*.7);[G.strich([(X+u,-124),(X+u,-112)],G.lw*.5,spitz=(1,1)) for u in(9,17)];G.form([(glatt([(X-34,-106,0),(X+34,-106,0),(X+32,-70,0),(X-32,-70,0)]),'#F6F2E8')],lw=G.lw*.65)
    if mund>.05: G.form([(glatt([(X-26,-176,0),(X+26,-176,0),(X+16,-176+30*mund),(X-16,-176+30*mund)]),MU)],lw=G.lw*.8)
    b=bart;G.form([(glatt([(X,-206),(X-28,-216),(X-62,-200),(X-88,-206-10*b),(X-104,-236-14*b),(X-88,-250-14*b),(X-82,-236-12*b,0),(X-92,-232-12*b),(X-78,-214-6*b),(X-50,-178),(X-14,-178),(X,-190,0),(X+14,-178),(X+50,-178),(X+78,-214-6*b),(X+92,-232-12*b),(X+82,-236-12*b,0),(X+88,-250-14*b),(X+104,-236-14*b),(X+88,-206-10*b),(X+62,-200),(X+28,-216)]),HA)])
    auge(G,-29+14*dr,-316,30,px,py,lid,0,KB_,zu);auge(G,32+14*dr,-318,33,px,py,lid,0,KB_,zu);G.strich([(-58+14*dr,-356-br+an*10),(-32+14*dr,-362-br),(-10+14*dr,-354-br-an*10)],G.lw*1.1);G.strich([(12+14*dr,-356-br-an*10),(36+14*dr,-364-br),(64+14*dr,-356-br+an*10)],G.lw*1.1)
    vorn and (a_(al,zl,wl,-1),a_(ar,zr,wr,1));c.restore()
# ------------------------------------------------------------------ who's waiting. x,y: the seat
def walross(c,x,y,s=1.,px=0.,py=0.,lid=.4,lw=4.6,bart=0.,wind=0.,**_):
    C,D='#A3908B','#86736F';c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);[G.form([(glatt([(sg*20,20,0),(sg*40,64),(sg*96,72),(sg*104,46),(sg*70,10,0)]),D)]) for sg in(-1,1)]
    G.form([(glatt([(0,-330),(-74,-306),(-100,-240),(-136,-150),(-148,-60),(-110,20),(0,40),(110,20),(148,-60),(136,-150),(100,-240),(74,-306)]),C)]);[G.strich([(u-16,v),(u,v+7),(u+16,v)],G.lw*.6) for u,v in((-90,-60),(94,-90),(-60,0),(60,-6))];[arm(G,[(sg*92,-150),(sg*136,-96),(sg*92,-46),(sg*34,-48)],[22,24,22,18],C,'flach',offen=30,hs=.9,sg=-sg) for sg in(-1,1)]
    [G.form([(glatt([(sg*18,-206,0),(sg*44,-206,0),(sg*36,-120-40*bart),(sg*26,-104-40*bart,0)]),'#F7F2E2')]) for sg in(-1,1)];b=bart;G.form([(glatt([(0,-232),(-44,-240),(-92,-214-40*b),(-122-40*b,-150-70*b),(-118-60*b,-112-90*b,0),(-96-20*b,-134-60*b),(-90-30*b,-108-80*b,0),(-66,-140-40*b),(-52,-116-50*b,0),(-34,-152),(0,-176,0),(34,-152),(52,-116-50*b,0),(66,-140-40*b),(90+30*b,-108-80*b,0),(96+20*b,-134-60*b),(118+60*b,-112-90*b,0),(122+40*b,-150-70*b),(92,-214-40*b),(44,-240)]),'#EDE2CB')]);[G.strich([(u*.3,-216),(u*.75,-196),(u,-160)],G.lw*.6,'#B9A98C') for u in(-84,-50,50,84)]
    G.form([(glatt([(-22,-244),(0,-256),(22,-244),(12,-226),(-12,-226)]),'#5B4A48')]);auge(G,-24,-272,21,px,py,lid,0,C,pu=.2);auge(G,20,-273,23,px,py,lid,0,C,pu=.2);G.strich([(-52,-302),(-28,-308),(-8,-300)],G.lw);G.strich([(6,-302),(26,-310),(50,-302)],G.lw);c.restore()
def igel(c,x,y,s=1.,px=0.,py=0.,lid=.2,lw=4.6,wickler=1,**_):
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);R=random.Random(4);P=[]
    for i in range(19): a=pi*.93+pi*1.14*i/18.;r=122 if i%2 else 88;P.append((r*cos(a)*.98,-116+r*sin(a)*1.05,0))
    G.form([(glatt([(-70,-20,0)]+P+[(70,-20,0),(0,10)]),'#7E675B')]);[G.strich([(58*cos(a),-120+62*sin(a)),(74*cos(a),-120+78*sin(a))],G.lw*.6) for a in np.linspace(pi*1.05,pi*1.95,8)]
    if wickler:
        for a in(pi*1.12,pi*1.36,pi*1.62,pi*1.87): X,Y=96*cos(a),-118+100*sin(a);c.save();c.translate(X,Y);c.rotate(math.degrees(a)+90);G.form([(glatt([(-28,-13,0),(28,-13,0),(28,13,0),(-28,13,0)]),'#E3A7A8')]);[G.strich([(u,-12),(u,12)],G.lw*.55,spitz=(1,1)) for u in(-12,4)];c.restore()
    [G.form([(glatt([(sg*12,0,0),(sg*16,34),(sg*44,36),(sg*42,8,0)]),'#C9A07A')]) for sg in(-1,1)];G.form([(glatt([(0,-160),(-52,-150),(-70,-104),(-62,-40),(-34,8),(34,8),(62,-40),(70,-104),(52,-150)]),'#E8CDA9')]);[arm(G,[(sg*52,-62),(sg*70,-36),(sg*24,-22)],9,'#E8CDA9','haengt',offen=14,hs=.7,sg=-sg) for sg in(-1,1)]
    G.f(ell(px*4,-92,12,9),SW);G.strich([(-16,-72),(0,-66),(16,-72)],G.lw*.8);auge(G,-21,-122,20,px,py,lid,0,'#E8CDA9',pu=.2);auge(G,20,-123,21,px,py,lid,0,'#E8CDA9',pu=.2);c.restore()
def strauss(c,x,y,s=1.,px=0.,py=.6,lid=.35,lw=4.6,heft=1,neig=0.,mund=0.,**_):
    H,F_='#E3AC9D','#5E5468';c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);[G.form([(schlauch(q,[13,11,10]),H)]) for q in([(-26,0),(-60,-26),(-56,96)],[(26,0),(62,-26),(54,96)])];[G.form([(glatt([(u-10,88,0),(u+10,88,0),(u+34,112,0),(u-34,112,0)]),H)]) for u in(-56,54)]
    G.form([(glatt([(0,-150),(-66,-140),(-112,-80),(-108,-14),(-50,18),(50,18),(108,-14),(112,-80),(66,-140)]),F_)]);[G.strich([(u-13,v),(u,v+11),(u+13,v)],G.lw*.65,'#8E8398') for u,v in((-60,-90),(-20,-110),(30,-104),(66,-70),(-70,-44),(74,-30),(0,-60))];nx=neig*40;G.form([(schlauch([(0,-128),(-14,-230),(12,-330),(nx,-430)],[26,17,16,16]),H)],offen=[(0,-116,26)]);G.form([(glatt([(-46,-120),(-24,-142),(0,-134),(24,-142),(46,-120),(20,-108),(-20,-108)]),'#EFE6D8')])
    [G.strich([(nx+u*.4,-486),(nx+u,-520),(nx+u*1.7,-528)],G.lw*.9,spitz=(1,.6)) for u in(-12,1,15)];G.form([(glatt([(nx-34,-440),(nx-32,-480),(nx,-498),(nx+34,-480),(nx+36,-440),(nx,-420)]),H)]);auge(G,nx-22,-466,26,px,py,lid,0,H,pu=.2);auge(G,nx+27,-467,28,px,py,lid,0,H,pu=.2);G.form([(glatt([(nx-26,-438,0),(nx+3,-448),(nx+32,-438,0),(nx+24,-412),(nx+3,-400),(nx-18,-412)]),'#DDA550')]);G.strich([(nx-20,-424),(nx+3,-416),(nx+27,-424)],G.lw*.7);[G.f(ell(nx+u,-434,2.4),SW) for u in(-5,10)]
    if heft: G.form([(glatt([(-78,-190,0),(0,-176,0),(78,-190,0),(80,-84,0),(0,-68,0),(-80,-84,0)]),'#C97F6C')],[(ell(-38,-130,20),'#F0DFC2'),(ell(40,-130,20,26),'#F0DFC2')]);G.strich([(0,-176),(0,-68)],G.lw*.8,spitz=(1,1));[G.form([(glatt([(sg*92,-120),(sg*66,-140),(sg*62,-110),(sg*74,-92)]),F_)]) for sg in(-1,1)]
    c.restore()
def maus(c,x,y,s=1.,px=0.,py=0.,lid=.1,lw=4.6,tolle=1.,wind=0.,**_):
    C='#B3ACA8';c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);G.strich([(30,-4),(66,6),(84,-20),(110,-14)],G.lw*1.1,spitz=(1,.5));[G.form([(ell(sg*40,-104,26,28),C)],[(ell(sg*40,-102,16,18),'#DDAE96')]) for sg in(-1,1)];[G.form([(ell(sg*17,2,15,8),'#DDAE96')]) for sg in(-1,1)];G.form([(glatt([(0,-116),(-38,-92),(-42,-40),(-30,0),(30,0),(42,-40),(38,-92)]),C)],[(ell(0,-16,20,24),'#E6DFD6')])
    T=tolle;w=wind*20;G.form([(glatt([(-34,-94,0),(-40-6*T,-126-20*T),(-24,-150-52*T),(16+w,-160-60*T),(48+w,-140-44*T),(40+w*.6,-116-34*T),(22+w*.4,-120-34*T,0),(34,-100-10*T),(34,-92,0),(0,-104)]),'#E0BD6A')]);G.strich([(-22,-104),(-22,-130-20*T),(4+w*.5,-140-44*T)],G.lw*.65);auge(G,-14,-78,15,px,py,lid,0,C,pu=.22);auge(G,15,-79,16,px,py,lid,0,C,pu=.22);G.f(ell(0,-58,6,5),SW);G.strich([(-9,-48),(0,-45),(9,-48)],G.lw*.7);[G.strich([(sg*12,-54),(sg*36,-58)],G.lw*.5) for sg in(-1,1)];[G.form([(schlauch([(sg*30,-40),(sg*38,-26),(sg*14,-20)],6),C)]) for sg in(-1,1)];c.restore()
def haarball(c,x,y,s=1.,scheitel=0,lw=4.6,wack=0.,nase=0.,**_):
    """nobody's ever seen what's underneath"""
    from aquarell import zacken as za
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(wack);G=Tu(c,lw/s);[G.form([(glatt([(sg*16,-6,0),(sg*14,34),(sg*56,38),(sg*50,-6,0)]),'#C98F77')]) for sg in(-1,1)];P=za(np.array([(150*cos(a),-138+146*sin(a)) for a in np.linspace(0,2*pi,60)[:-1]]),4,(22,40),(9,20),.15);G.form([(pfad([tuple(p) for p in P]),'#CFA75E')]);R=random.Random(2)
    for i in range(26): a=R.uniform(0,2*pi);r=R.uniform(20,118);X,Y=r*cos(a),-138+r*sin(a);k=R.uniform(18,34);d=atan2(Y+230,X*1.0);G.strich([(X,Y),(X+k*.5*cos(d)+3,Y+k*.5*sin(d)),(X+k*cos(d),Y+k*sin(d))],G.lw*.65,'#8E6B33')
    if scheitel: G.strich([(-6,-282),(-2,-262),(-4,-236)],G.lw*1.4);[G.strich([(-4,-262+i*10),(sg*22-4,-268+i*12),(sg*36-4,-254+i*14)],G.lw*.7,'#8E6B33') for i in(0,1,2) for sg in(-1,1)];G.form([(glatt([(-6,-290),(-40,-312),(-44,-276)]),'#D9695A'),(glatt([(-6,-290),(28,-312),(32,-276)]),'#D9695A')]);G.form([(ell(-6,-291,10),'#D9695A')])
    G.form([(ell(nase*10,-150,22,17),'#8C5A50')]);G.strich([(nase*10-10,-156),(nase*10-2,-160)],G.lw*.6,'#F0DFD0');c.restore()
def stuhl(c,x,y,s=1.,lw=4.6,cl='#8FB0AC'):
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);[G.form([(schlauch([(u,10),(u*1.06,132)],7),'#A7B0B2')]) for u in(-84,84)];G.form([(glatt([(-96,-210,0),(96,-210,0),(92,-40,0),(-92,-40,0)]),cl)]);G.form([(glatt([(-104,-18,0),(104,-18,0),(110,18,0),(-110,18,0)]),cl)]);G.strich([(-70,-180),(-66,-70)],G.lw*.6);c.restore()
def sessel(c,x,y,s=1.,hoch=0.,lw=4.6,vorn=0,hinten=0):
    """x,y: the floor. hoch: how far it's pumped up. the seat is at y-(150+hoch)"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);h=150+hoch
    if not vorn:
        G.form([(glatt([(-90,0,0),(-70,-22),(70,-22),(90,0,0)]),'#A7B0B2')]);G.form([(schlauch([(0,-20),(0,-h+20)],17),'#C6CDCE')]);G.form([(glatt([(-110,-h-6,0),(-126,-h-250),(-92,-h-300),(92,-h-300),(126,-h-250),(110,-h-6,0)]),'#B5564C')]);G.strich([(-70,-h-40),(-78,-h-240),(-56,-h-268)],G.lw*.6);G.form([(glatt([(-124,-h-16,0),(124,-h-16,0),(120,-h+34),(-120,-h+34)]),'#B5564C')])
    else: [G.form([(glatt([(sg*112,-h-104,0),(sg*160,-h-104,0),(sg*160,-h-70),(sg*146,-h-66,0),(sg*140,-h+16,0),(sg*122,-h+16,0),(sg*126,-h-66,0),(sg*112,-h-70)]),'#C6CDCE')]) for sg in(-1,1)]
    c.restore()
def flasche(c,x,y,s=1.,a=0.,voll=1.,lw=4.6,stopf=1):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=Tu(c,lw/s);P=glatt([(-12,-118,0),(12,-118,0),(13,-84),(40,-58),(42,0,0),(-42,0,0),(-40,-58),(-13,-84)]);r=math.radians(-a);G.form([(P,'#DCEBE6')],[lambda k:voll>.02 and (k.save(),k.translate(0,-50),k.rotate(-a),G.f(pfad([(-160,lerp_(74,-16,voll)),(160,lerp_(74,-16,voll)),(160,220),(-160,220)]),'#8FCB6A'),k.restore())]);G.form([(glatt([(-28,-44,0),(28,-44,0),(28,-12,0),(-28,-12,0)]),'#F6EED8')],lw=G.lw*.7);G.strich([(-14,-20),(-8,-38),(0,-22),(6,-40),(14,-20)],G.lw*.8,HA)
    if stopf: G.form([(glatt([(-15,-120,0),(15,-120,0),(13,-140),(-13,-140)]),'#B98A5E')])
    c.restore()
if __name__=='__main__':
    def f(c):
        lama_f(c,130,440,.46,dict(pony_=26));lama_f(c,330,440,.46,dict(pony_=104));lama_f(c,530,440,.46,dict(pony_=14,schief=1.,lid=0,br=6,px=0,py=0,cu=-1));lama_f(c,730,440,.46,dict(dr=-1.,px=-.9,mund=.6));lama_f(c,930,440,.46,dict(),hinten=1);lama_f(c,1130,500,.46,dict(dr=.8,px=.8,lid=.4),steh=1);lama_f(c,1330,440,.46,dict(pony_=104,heb=1.),umhang=1)
        kroete_h(c,1520,500,.5);krebs(c,1760,500,.8)
        walross(c,150,960,.8);igel(c,400,960,.9);strauss(c,620,940,.8);maus(c,800,1000,1.1);haarball(c,1010,1000,.8);haarball(c,1290,1000,.8,1);sessel(c,1560,1060,.8);sessel(c,1560,1060,.8,vorn=1);krebs(c,1790,1060,.62,dr=-1.,px=-1,al=[(-120,-176),(-200,-200),(-260,-300)],zl=1.);stuhl(c,1100,700,.6);flasche(c,1230,720,1.1);flasche(c,1400,700,1.,130,.7,stopf=0)
    import cv2;cv2.imwrite('/tmp/wer3.png',bild(f)[...,::-1])
