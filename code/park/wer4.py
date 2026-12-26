"""wer4.py: who's up at night. python3 wer4.py -> /tmp/wer4.png
grille (he fiddles), motte (she conducts), kaefer (drums), eule (bass), lampe (glow-worms), mond. And the two in bed, seen from above"""
from wer3 import *
GR_,GRD,GRB='#B5A95C','#6F6638','#E6DDA6'
def nacht(c,f,ton=(188,196,236)):
    """everything f draws gets the night on it"""
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(*ton),skia.BlendMode.kModulate)));f();c.restore()
def geige(G,x,y,a,s=1.):
    c=G.c;c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G.form([(schlauch([(20,0),(112,0)],5),'#5B4038')],lw=G.lw/s*.8);G.form([(glatt([(-52,0),(-44,-26),(-16,-28),(-6,-17),(8,-22),(30,-20),(38,0),(30,20),(8,22),(-6,17),(-16,28),(-44,26)]),'#B5703F')],lw=G.lw/s*.9);G.strich([(-34,0),(100,0)],G.lw/s*.5,spitz=(1,1));G.strich([(-14,-9),(-14,9)],G.lw/s*.7);[G.form([(ell(108+u,v,4),'#5B4038')],lw=G.lw/s*.6) for u,v in((0,-8),(6,8))];c.restore()
def grille(c,x,y,s=1.,bo=0.,px=-.6,py=.1,lid=.5,br=0.,mund=0.,ohne=0,lw=4.6,neig=0.,zu='',kopf=0.,cu=.6,spielt=1,**_):
    """y: his feet. bo: where the bow is, -1..1. his own leg's the bow"""
    c.save();c.translate(x,y);c.rotate(neig);c.scale(s,s);G=Tu(c,lw/s)
    G.form([(schlauch([(24,-96),(86,-196),(112,-10)],[13,10,5]),GRD)]);G.form([(glatt([(100,-10,0),(120,-12,0),(150,2,0),(100,2,0)]),GRD)])                                                                   # back leg, folded up
    G.form([(glatt([(6,-170),(40,-120),(76,-40),(96,8,0),(62,-8),(22,-50),(-10,-110)]),GRD)]);G.strich([(20,-120),(50,-62),(80,-6)],G.lw*.65,'#4A4426')                                                        # wings, like a tail coat
    [G.form([(schlauch([(u,-60),(u*1.5-6,-28),(u*1.3-6,-2)],6),GR_)]) for u in(-16,12)];[G.form([(glatt([(u-24,2,0),(u-16,-9),(u+7,-8,0),(u+9,2,0)]),GRD)]) for u in(-26,8)]
    G.form([(glatt([(0,-200),(-32,-180),(-40,-120),(-32,-66),(-4,-50),(26,-66),(36,-120),(28,-180)]),GR_)],[(glatt([(-10,-190),(-50,-160),(-50,-70),(-6,-50),(10,-90),(6,-160)]),GRB)]);[G.strich([(-34,v),(-14,v+5),(6,v)],G.lw*.55) for v in(-108,-84)]
    G.form([(glatt([(-34,-196),(0,-184),(32,-196),(36,-174),(0,-160),(-38,-174)]),'#C4524A')]);G.form([(glatt([(26,-184),(56,-168),(74,-128,0),(54,-134),(44,-118,0),(28,-160)]),'#C4524A')])
    if not ohne: geige(G,-40,-186,-158+kopf*.5,.86);b=bo*34;G.form([(schlauch([(24,-160),(66,-130),(30,-120+b*.2),(-14-b*.3,-150-b*.4)],6.5),GR_)]);G.strich([(-14-b*.3+60,-150-b*.4+66),(-14-b*.3-66,-150-b*.4-84)],G.lw*1.3,spitz=(1,1));G.strich([(-14-b*.3+54,-150-b*.4+70),(-14-b*.3-72,-150-b*.4-78)],G.lw*.5,'#F3EBDD',(1,1));G.form([(schlauch([(-26,-164),(-74,-150),(-104,-196),(-112,-214)],6.5),GR_)])
    else: [G.form([(schlauch(q,6.5),GR_)]) for q in([(-26,-164),(-64,-130),(-40,-100)],[(24,-164),(62,-130),(38,-100)])]
    c.save();c.translate(-4,-196);c.rotate(kopf);[G.strich([(u,-92),(u*2.2-6,-150),(u*4-20,-190),(u*6-46,-186)],G.lw*.95,spitz=(1,.6)) for u in(-9,12)];G.form([(glatt([(-44,-52),(-36,-88),(0,-104),(36,-86),(42,-48),(24,-12),(-6,-2),(-32,-16)]),GR_)]);auge(G,-22,-60,23,px,py,lid,0,GR_,zu,pu=.2);auge(G,20,-61,25,px,py,lid,0,GR_,zu,pu=.2)
    if mund>.05: G.form([(glatt([(-18,-26,0),(8,-26,0),(2,-26+18*mund),(-12,-26+18*mund)]),MU)],lw=G.lw*.75)
    else: G.strich([(-22,-26-5*cu),(-6,-20),(12,-26-6*cu)],G.lw*.85)
    G.strich([(-42,-96-br),(-24,-102-br),(-6,-96-br)],G.lw*.8);G.strich([(4,-97-br),(22,-103-br),(40,-95-br)],G.lw*.8);c.restore();c.restore()
def motte(c,x,y,s=1.,arm_=0.,lid=1.,px=0.,py=0.,lw=4.6,flug=0.,mund=0.,**_):
    """she takes it seriously. arm_: -1..1"""
    W,WD='#CDBB9E','#A8957C';c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s)
    for sg in(-1,1):
        f=10*flug;G.form([(glatt([(sg*14,-190,0),(sg*80,-262-f),(sg*158,-268-f),(sg*176,-206),(sg*150,-140),(sg*90,-110),(sg*20,-120,0)]),W)],[(ell(sg*122,-200,26,30),WD),(ell(sg*122,-200,12,14),'#5B4A48'),(glatt([(sg*184,-280),(sg*200,-200),(sg*150,-120),(sg*168,-200)]),WD)]);G.form([(glatt([(sg*18,-130,0),(sg*100,-118),(sg*132,-70),(sg*104,-26),(sg*54,-20),(sg*16,-60,0)]),W)],[(ell(sg*84,-70,16,18),WD)]);[G.strich([(sg*30,-170+k*10),(sg*70,-196+k*20),(sg*104,-228+k*30)],G.lw*.5,'#7D6C58') for k in(0,1)]
    [G.form([(schlauch([(u,-30),(u*1.2,-4)],6),'#8D7A66')]) for u in(-14,14)];G.form([(glatt([(0,-190),(-32,-160),(-34,-90),(-20,-30),(0,-16),(20,-30),(34,-90),(32,-160)]),'#E3D5BD')],[(pfad([(-50,v),(50,v),(50,v+11),(-50,v+11)]),'#C4B193') for v in(-104,-78,-52)])
    from aquarell import zacken as za
    G.form([(pfad([tuple(p) for p in za(np.array([(58*cos(a),-186+34*sin(a)) for a in np.linspace(0,2*pi,30)[:-1]]),3,(12,18),(6,11),.1)]),'#F3EADB')])
    [G.form([(glatt([(sg*8,-262,0),(sg*30,-312),(sg*66,-326,0),(sg*60,-304,0),(sg*48,-298),(sg*50,-286,0),(sg*34,-276),(sg*18,-256,0)]),'#A8957C')],lw=G.lw*.8) for sg in(-1,1)];G.form([(glatt([(0,-276),(-38,-256),(-42,-222),(-20,-196),(20,-196),(42,-222),(38,-256)]),'#E3D5BD')]);auge(G,-19,-238,21,px,py,lid,0,'#C4B193',pu=.2);auge(G,20,-239,22,px,py,lid,0,'#C4B193',pu=.2)
    if mund>.05: G.form([(ell(0,-208,6,5+5*mund),MU)],lw=G.lw*.7)
    else: G.strich([(-8,-210),(0,-213),(8,-210)],G.lw*.75)
    u=arm_;G.form([(schlauch([(-28,-158),(-70,-150+20*u),(-96,-196+50*u)],6.5),'#E3D5BD')]);G.form([(schlauch([(28,-158),(72,-150-20*u),(98,-196-50*u)],6.5),'#E3D5BD')]);G.strich([(98,-196-50*u),(150,-250-60*u)],G.lw*1.1,'#F6F2E6',(1,1)) if 0 else G.form([(schlauch([(94,-192-50*u),(142,-244-62*u)],2.4),'#F6F2E6')],lw=G.lw*.7);c.restore()
def kaefer(c,x,y,s=1.,sl=0.,sr=1.,px=0.,py=0.,lid=.35,lw=4.6,kopf=0.,**_):
    """drums. sl, sr: how high the sticks are"""
    C,D='#5B6E9A','#3E4C74';c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);G.form([(glatt([(0,-214),(-74,-190),(-100,-110),(-80,-30),(0,-6),(80,-30),(100,-110),(74,-190)]),C)],[(glatt([(-46,-170),(0,-184),(46,-170),(50,-60),(0,-30),(-50,-60)]),'#B9C0D6')]);[G.strich([(-40,v),(0,v+7),(40,v)],G.lw*.6) for v in(-140,-112)]
    c.save();c.translate(0,-200);c.rotate(kopf);G.form([(glatt([(-10,-60,0),(-22,-110),(-6,-150),(-30,-176),(-22,-136),(-46,-150),(-44,-100),(-30,-56,0)]),D)]) if 0 else [G.form([(glatt([(sg*12,-58,0),(sg*20,-104),(sg*56,-136,0),(sg*52,-108),(sg*76,-106,0),(sg*52,-84),(sg*38,-46,0)]),D)]) for sg in(-1,1)];G.form([(glatt([(0,-78),(-50,-60),(-58,-20),(-30,10),(30,10),(58,-20),(50,-60)]),C)]);auge(G,-24,-34,25,px,py,lid,0,C,pu=.2);auge(G,24,-35,27,px,py,lid,0,C,pu=.2);G.strich([(-20,-2),(0,4),(22,-4)],G.lw*.85);c.restore()
    for X,Y,w,h,cl in((-96,-6,52,62,'#A5795A'),(96,-6,52,62,'#A5795A'),(0,4,72,86,'#8E5F44')): G.form([(glatt([(X-w,Y-h*.86,0),(X-w*.96,Y-h*.3),(X-w*.5,Y),(X,Y+7),(X+w*.5,Y),(X+w*.96,Y-h*.3),(X+w,Y-h*.86,0)]),cl)]);G.form([(ell(X,Y-h*.88,w*1.06,13),'#EDE2CB')])
    for sg,u in((-1,sl),(1,sr)): h=(sg*96,-120-60*u);G.form([(schlauch([(sg*72,-150),(sg*116,-140-20*u),h],9),C)]);G.form([(schlauch([h,(sg*(76-10*u),-62-120*u)],3.2),'#E8D9B8')],lw=G.lw*.75);G.form([(ell(sg*(76-10*u),-62-120*u,7),'#E8D9B8')],lw=G.lw*.75)
    c.restore()
def eule(c,x,y,s=1.,zup=0.,px=0.,py=0.,lid=.45,lw=4.6,**_):
    """bass. zup: where her wing is on the string"""
    C,D,B_='#A58B73','#7D6655','#E3D2B4';c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);[G.form([(glatt([(u-20,0,0),(u-14,-18),(u+14,-18),(u+20,0,0),(u+7,-5),(u,3,0),(u-7,-5)]),'#DDA550')]) for u in(-30,30)]
    G.form([(glatt([(0,-268),(-60,-262),(-92,-216),(-104,-120),(-84,-34),(0,-10),(84,-34),(104,-120),(92,-216),(60,-262)]),C)],[(glatt([(-60,-150),(0,-170),(60,-150),(66,-60),(0,-20),(-66,-60)]),B_)]);[G.strich([(u-11,v),(u,v+9),(u+11,v)],G.lw*.6,'#A58B73') for u,v in((-28,-118),(4,-124),(34,-114),(-16,-88),(20,-86),(0,-56))];[G.form([(glatt([(sg*30,-262,0),(sg*62,-262),(sg*84,-306,0),(sg*88,-250),(sg*70,-226,0)]),C)]) for sg in(-1,1)]
    auge(G,-36,-210,37,px,py,lid,0,D,pu=.17);auge(G,37,-211,39,px,py,lid,0,D,pu=.17);G.form([(glatt([(-12,-190,0),(12,-190,0),(0,-160,0)]),'#DDA550')])
    G.form([(schlauch([(-116,-20),(-122,-150),(-104,-372)],7),'#5B4038')]);G.form([(glatt([(-118,-170),(-160,-150),(-164,-108),(-146,-90),(-176,-52),(-160,-6),(-112,6),(-66,-8),(-54,-52),(-88,-90),(-72,-110),(-80,-150)]),'#A8643C')]);G.strich([(-112,-6),(-112,-200),(-104,-366)],G.lw*.55,spitz=(1,1));G.strich([(-128,-52),(-96,-52)],G.lw);G.form([(glatt([(-116,-380),(-92,-392),(-84,-364),(-104,-352)]),'#5B4038')])
    G.form([(glatt([(-84,-180,0),(-124,-196),(-132,-232),(-104,-226),(-76,-200)]),D)]);z=zup;G.form([(glatt([(78,-170,0),(44,-120),(-40-10*z,-86+14*z),(-104-16*z,-104+20*z),(-94-14*z,-70+20*z),(-20,-46),(60,-70),(100,-120,0)]),D)]);c.restore()
def lampe(c,x,y,s=1.,an=1.,lw=4.6,fl=0.,px=0.,lid=.3):
    """a glow-worm. that's not a glow, that's a lamp"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);[G.form([(glatt([(sg*4,-34,0),(sg*30,-60-14*fl),(sg*50,-46-10*fl),(sg*30,-28)]),'#C9D3E6')],lw=G.lw*.75) for sg in(-1,1)];G.form([(ell(0,4,20,23),'#F7E07A' if an else '#5F6A8E')]);G.form([(glatt([(-13,-14,0),(-16,-34),(0,-46),(16,-34),(13,-14,0)]),'#4E5678')]);auge(G,-7,-32,8,px,.2,lid if an else 1.,0,'#4E5678',lw=G.lw*.7);auge(G,8,-32,8.5,px,.2,lid if an else 1.,0,'#4E5678',lw=G.lw*.7)
    if an: [G.strich([pol((0,6),a,31),pol((0,6),a,40)],G.lw*.8,'#F7E07A') for a in(.2,.9,1.57,2.24,2.94)]
    c.restore()
MO,MOD='#F1E6B4','#DCCB8C'
def mond(c,x,y,s=1.,lid=1.,px=0.,py=0.,br=0.,an=0.,mund=0.,cu=0.,lw=4.6,al=None,ar=None,hl='haengt',hr='haengt',hal=None,har=None,muetz=1,blase=0.,unten=0.,ro=0.,wolke=0.,besen=None,kx=0.,backe=0.,zipf=0.,zu=''):
    """he lives upstairs"""
    c.save();c.translate(x,y);c.rotate(ro);c.scale(s,s);G=Tu(c,lw/s)
    if besen: (x0,y0),(x1,y1)=besen;G.form([(schlauch([(x0,y0),(x1,y1)],9),'#B98A5E')]);d=atan2(y0-y1,x0-x1);n=d+pi/2;P=lambda u,v:(x0+cos(d)*u+cos(n)*v,y0+sin(d)*u+sin(n)*v);G.form([(glatt([(*P(-14,-26),0),(*P(16,-34),),(*P(110,-66),0),(*P(98,-22),),(*P(116,0),0),(*P(98,24),),(*P(108,66),0),(*P(16,34),),(*P(-14,26),0)]),'#E0BD6A')]);[G.strich([P(20,v*.5),P(96,v)],G.lw*.6) for v in(-34,0,34)]
    G.form([(ell(0,0,250),MO)],[(ell(u,v,a,b),MOD) for u,v,a,b in((-168,-60,34,40),(150,120,46,36),(-90,168,40,26),(190,-40,22,26),(20,204,26,14),(-206,40,16,20))])
    if muetz: z=zipf;G.form([(glatt([(-236,-92,0),(-200,-190),(-90,-286),(60,-330),(200,-330+20*z),(320,-250+60*z),(372,-120+90*z),(352,-60+100*z,0),(318,-130+80*z),(250,-190),(222,-120,0),(120,-196),(-60,-190)]),'#7F9AC4')],[(glatt([(u,-420),(u+44,-420),(u+66,-100),(u+16,-100)]),'#E9ECF4') for u in(-190,-90,10,110,210,300)]);G.form([(ell(352,-34+100*z,30),'#F6F2E6')]);G.form([(glatt([(-248,-84),(-120,-168),(60,-188),(236,-110),(250,-76),(226,-62),(60,-140),(-110,-122),(-228,-46)]),'#F6F2E6')])
    auge(G,-62,-26,60,px+kx,py,lid,unten,MOD,zu,pu=.14);auge(G,64,-28,66,px-kx,py,lid,unten,MOD,zu,pu=.14);G.strich([(-124,-104-br+an*16),(-70,-112-br),(-20,-100-br-an*16)],G.lw*1.3);G.strich([(20,-102-br-an*16),(76,-116-br),(134,-104-br+an*16)],G.lw*1.3)
    [G.strich([(u-34,48),(u,58),(u+36,48)],G.lw*.75) for u in(-62,66)];G.form([(glatt([(-22,20),(-34,64),(-14,86),(16,86),(36,64),(24,22)]),MO)],offen=[(1,14,34)])
    if mund>.05: G.form([(glatt([(-70,122,0),(0,112),(74,120,0),(56,122+62*mund),(0,122+78*mund),(-52,122+60*mund)]),MU)],[(ell(4,128+84*mund,40,26),ZUN)],lw=G.lw*.9)
    else: G.strich([(-74,128-18*cu),(-30,136+6*cu),(30,136+6*cu),(78,126-18*cu)],G.lw*1.1);[G.strich([(sg*78+2,118-18*cu),(sg*88+2,127-18*cu),(sg*82+2,138-16*cu)],G.lw*.8) for sg in(-1,1)]
    if blase>.05: r=70*blase;G.form([(glatt([(20,70,0),(20+r*.8,70-r*.7),(20+r*1.8,70-r*.1),(20+r*1.4,70+r),(20+r*.4,70+r*.8)]),'#D8E4F2')],lw=G.lw*.9);G.strich([(20+r*.7,70-r*.25),(20+r,70-r*.5),(20+r*1.25,70-r*.4)],G.lw*.7)
    for P,h,w,sg in((al,hl,hal,1),(ar,hr,har,-1)):
        if P: arm(G,P,24,MO,h,ha=w,offen=36,hs=1.7,sg=sg)
    if wolke>0: c.translate(0,86);k=wolke;G.form([(glatt([(-300,-130+300*(1-k)*-1),(-250,-230-300*(1-k)),(-130,-270-300*(1-k)),(0,-236-300*(1-k)),(120,-280-300*(1-k)),(260,-220-300*(1-k)),(310,-110-300*(1-k)),(240,-30-300*(1-k)),(90,-8-300*(1-k)),(-60,-26-300*(1-k)),(-220,-10-300*(1-k))]),'#DDE2F0')]);G.strich([(-150,-200-300*(1-k)),(-110,-226-300*(1-k)),(-70,-206-300*(1-k))],G.lw*.8);G.strich([(90,-210-300*(1-k)),(140,-232-300*(1-k)),(180,-204-300*(1-k))],G.lw*.8)
    c.restore()
# ------------------------------------------------------------------ in bed. one looks down on them
def kissen(G,x,y,w,h,cl='#EDEBF2',ein=0.):
    G.form([(glatt([(x-w,y-h,0),(x-w*.4,y-h*1.08),(x+w*.4,y-h*1.06),(x+w,y-h*.98,0),(x+w*1.05,y),(x+w*.98,y+h,0),(x+w*.4,y+h*1.08),(x-w*.4,y+h*1.05),(x-w,y+h*.98,0),(x-w*1.04,y)]),cl)]);[G.strich([(x+sg*w*.86,y-h*.6),(x+sg*w*.6,y-h*.5),(x+sg*w*.44,y-h*.2)],G.lw*.65) for sg in(-1,1)]
def decke(G,y,cl,k,x0=430,x1=1690,seed=1,hoch=0.):
    """the blanket: from y down"""
    G.form([(glatt([(x0,y+20,0),(x0+180,y-6),(1000,y-22-hoch),(x1-220,y-8),(x1,y+18,0),(x1+6,1300,0),(x0-6,1300,0)]),cl)],[(pfad([(u,y-60),(u+44,y-60),(u+50,1320),(u-6,1320)]),k) for u in range(x0+40,x1,150)]);G.form([(glatt([(x0,y+20,0),(x0+180,y-6),(1000,y-22-hoch),(x1-220,y-8),(x1,y+18,0),(x1+2,y+92,0),(1000,y+62-hoch*.8),(x0-2,y+94,0)]),'#EDEBF2')]);[G.strich([(u,y+130),(u+v*.4,y+240),(u+v,y+330)],G.lw*.75) for u,v in((620,60),(830,-30),(1240,40),(1480,-60))]
def bett_lama(c,k,arme='unter',lw=5.4,x=1050,ky=430,t=0,kissen_=0,hoch=0.):
    """the long one. arme: 'unter' the blanket, 'auf' it, 'ohr': pillow round his head, 'glas': he's holding something up"""
    G=Tu(c,lw);kissen(G,1050,330,390,230)
    def kopf(): c.save();c.translate(x,ky);c.scale(2.0,2.0);g=Tu(c,lw/2.);K_=glatt([(-46,70,0),(-52,150),(-70,330,0),(70,330,0),(52,150),(46,70,0)]);lama_kopf_f(g,0,0,k.get('a',0.),1.,hals=(K_,pfad([(-28,40),(28,40),(38,340),(-38,340)])),**{'muetz':0,'pony_':26.,**{n:v for n,v in k.items() if n!='a'}});c.restore()
    if arme=='ohr':
        kopf();G.form([(glatt([(x-150,ky-300,0),(x-330,ky-250),(x-380,ky-40),(x-330,ky+160),(x-190,ky+190,0),(x-128,ky+60),(x-140,ky-120)]),'#EDEBF2'),(glatt([(x+150,ky-300,0),(x+330,ky-250),(x+380,ky-40),(x+330,ky+160),(x+190,ky+190,0),(x+128,ky+60),(x+140,ky-120)]),'#EDEBF2'),(glatt([(x-170,ky-290),(x-90,ky-400),(x+90,ky-404),(x+174,ky-290),(x+90,ky-240),(x-90,ky-240)]),'#EDEBF2')]);[G.strich([(x+sg*180,ky-60),(x+sg*250,ky-30),(x+sg*310,ky-50)],lw*.8) for sg in(-1,1)];[G.strich([(x+sg*190,ky+40),(x+sg*250,ky+50),(x+sg*300,ky+20)],lw*.8) for sg in(-1,1)]
        [arm(G,[(x+sg*170,ky+560),(x+sg*350,ky+380),(x+sg*390,ky+130),(x+sg*300,ky-30)],38,LA,'flach',ha=(pi*1.0 if sg>0 else 0.),offen=0,hs=2.2,sg=-sg) for sg in(-1,1)];decke(G,ky+440,'#7F94B8','#94A8C8',hoch=hoch)
    else:
        kopf();decke(G,ky+400,'#7F94B8','#94A8C8',hoch=hoch)
        if arme=='auf': [arm(G,[(x+sg*130,ky+420),(x+sg*300,ky+470),(x+sg*330,ky+560),(x+sg*160,ky+590)],38,LA,'haengt',offen=0,hs=2.2,sg=-sg) for sg in(-1,1)]
def bett_kroete(c,k,lw=5.4,x=1050,y=1010,t=0,arme='unter',s=2.05,hoch=0.):
    G=Tu(c,lw);kissen(G,1050,330,420,240,'#E9E4DA')
    q={'px':0.,'py':-.2,'lid':.3,'muetz':0,'al':[(-100,-60),(-120,-40),(-120,0),(-110,20)],'ar':[(100,-60),(120,-40),(120,0),(110,20)],**k};kroete_sitz(c,x,y,s,0,lw=lw,**q)
    if arme=='ohr': [arm(G,[(x+sg*260,y-130),(x+sg*450,y-250),(x+sg*460,y-430),(x+sg*330,y-452)],34,KRO,'zeig',ha=(pi if sg>0 else 0.),offen=0,hs=2.0,sg=-sg) for sg in(-1,1)]
    decke(G,y-270,'#B98A92','#C9A0A4',hoch=30+hoch)
    if arme=='auf': [arm(G,[(x+sg*230,y-250),(x+sg*380,y-200),(x+sg*330,y-90),(x+sg*170,y-80)],34,KRO,'haengt',offen=0,hs=2.1,sg=-sg) for sg in(-1,1)]
def glas(c,x,y,s=1.,a=0.,lw=4.6,drin=None,deckel=1,vorn=1):
    """a jar. drin: who's inside"""
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=Tu(c,lw/s);P=glatt([(-70,0,0),(-82,-30),(-82,-170),(-62,-206),(-60,-226,0),(60,-226,0),(62,-206),(82,-170),(82,-30),(70,0,0),(0,8)]);G.f(P,'#DCE8F0',.30);drin and drin();c.drawPath(P,skia.Paint(AntiAlias=True,Color=col(SW),Style=skia.Paint.kStroke_Style,StrokeWidth=lw/s));G.strich([(-62,-160),(-64,-90),(-60,-50)],G.lw*1.1,'#FFFFFF');G.strich([(60,-150),(62,-120)],G.lw*1.1,'#FFFFFF')
    if deckel: G.form([(glatt([(-70,-226,0),(70,-226,0),(70,-254,0),(-70,-254,0)]),'#C98A6C')]);[G.strich([(u,-248),(u,-232)],G.lw*.5) for u in(-46,-20,6,32)]
    c.restore()
# ------------------------------------------------------------------ key drawings: how they go when nobody's supposed to hear
def lama_schleich(c,x,y,s,u,lw=4.6,**q):
    """u: 0 a knee right up, 1 the toe comes down. he's bent like a question mark"""
    if u==0: be=[[(-20,-30),(-120,-80),(-150,-20),(-128,60)],[(40,-26),(66,30),(50,90),(48,150)]];fa=(30,0);al=[(-50,-236),(-150,-290),(-220,-260),(-214,-190)];ar=[(70,-256),(-20,-250),(-120,-226),(-150,-160)];nx=-60
    else: be=[[(-20,-30),(-90,10),(-130,70),(-150,132)],[(40,-26),(100,20),(110,90),(120,146)]];fa=(24,26);al=[(-50,-236),(-140,-240),(-200,-200),(-196,-130)];ar=[(70,-256),(0,-260),(-90,-262),(-124,-196)];nx=-90
    k={n:q.pop(n) for n in list(q) if n[:2]=='h_'};k={'h_a':-10.,**k};lama(c,x,y,s,lw=lw,be=be,fa=fa,al=al,ar=ar,hl='haengt',hr='haengt',hal=pi*.5,har=pi*.5,nx=nx,ny=26 if u else 0,ro=-6 if u==0 else -12,**k,**q)
def kroete_schleich(c,x,y,s,u,lw=4.6,**q):
    if u==0: be=[[(-50,-20),(-64,20),(-56,46),(-54,66)],[(60,-20),(140,-60),(160,-20),(150,20)]];fa=(0,-26);al=[(-104,-118),(-60,-60),(20,-70),(60,-110)];ar=[(110,-118),(190,-130),(230,-110),(236,-70)];ro=4
    else: be=[[(-50,-20),(-110,10),(-126,40),(-130,64)],[(60,-20),(110,0),(130,30),(134,62)]];fa=(-24,-14);al=[(-104,-118),(-40,-70),(60,-80),(110,-120)];ar=[(110,-118),(170,-140),(210,-140),(224,-96)];ro=14
    kroete(c,x,y,s,lw=lw,**{'be':be,'fa':fa,'al':al,'ar':ar,'hal':pi*.4,'har':pi*.5,'hl':'haengt','hr':'haengt','vorn':1,'dr':1.,'ro':ro,'dy':14 if u else 0,**q})
TA=[dict(ro=8.,nx=60.,al=[(-64,-236),(-150,-300),(-190,-400),(-130,-480)],ar=[(64,-236),(150,-180),(200,-220),(250,-260)],hl='offen',hr='offen',be=[[(-46,-30),(-110,0),(-120,70),(-80,140)],[(46,-30),(60,40),(60,110),(56,150)]],fa=(-14,0)),
 dict(ro=-8.,nx=-60.,al=[(-64,-236),(-150,-180),(-200,-220),(-250,-260)],ar=[(64,-236),(150,-300),(190,-400),(130,-480)],hl='offen',hr='offen',be=[[(-46,-30),(-60,40),(-60,110),(-56,150)],[(46,-30),(110,0),(120,70),(80,140)]],fa=(0,14)),
 dict(ro=0.,nx=0.,ny=40.,sq=.88,al=[(-64,-236),(-190,-240),(-250,-300),(-190,-350)],ar=[(64,-236),(190,-240),(250,-300),(190,-350)],hl='faust',hr='faust',be=[[(-46,-30),(-130,10),(-130,70),(-96,130)],[(46,-30),(130,10),(130,70),(96,130)]],fa=(-10,10)),
 dict(ro=0.,nx=0.,ny=-30.,sq=1.10,al=[(-64,-236),(-160,-330),(-176,-480),(-150,-640)],ar=[(64,-236),(160,-330),(176,-480),(150,-640)],hl='flach',hr='flach',be=[[(-40,-30),(-20,50),(10,100),(20,140)],[(40,-30),(20,50),(-10,100),(-20,150)]],fa=(20,0))]
TK=[dict(ro=-10.,al=[(-120,-112),(-190,-170),(-220,-240),(-190,-310)],ar=[(120,-112),(190,-90),(230,-120),(270,-150)],hl='offen',hr='offen',be=[[(-62,-20),(-70,20),(-66,46),(-64,66)],[(66,-20),(140,-30),(166,0),(150,40)]],fa=(0,-20)),
 dict(ro=10.,al=[(-120,-112),(-190,-90),(-230,-120),(-270,-150)],ar=[(120,-112),(190,-170),(220,-240),(190,-310)],hl='offen',hr='offen',be=[[(-62,-20),(-140,-30),(-166,0),(-150,40)],[(66,-20),(74,20),(70,46),(68,66)]],fa=(20,0)),
 dict(ro=0.,sq=.84,al=[(-120,-112),(-210,-130),(-190,-60),(-60,-66)],ar=[(120,-112),(210,-130),(190,-60),(60,-66)],hl='flach',hr='flach',be=[[(-62,-20),(-150,0),(-140,40),(-110,60)],[(66,-20),(150,0),(140,40),(110,60)]]),
 dict(ro=0.,sq=1.14,dy=-30.,al=[(-120,-112),(-200,-190),(-190,-300),(-150,-390)],ar=[(120,-112),(200,-190),(190,-300),(150,-390)],hl='faust',hr='faust',be=[[(-62,-20),(-50,30),(-30,60),(-20,90)],[(66,-20),(50,30),(30,60),(20,90)]],fa=(20,-20))]
def wisch(G,P,R,cl,strich=3,ink=1):
    """what's between two drawings: one long smudge"""
    G.form([(schlauch(P,R),cl)]);Q=bogen(P,10);n=len(Q);d=np.gradient(Q,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6;N=np.stack([-d[:,1],d[:,0]],1);r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(R)),R);[G.strich([tuple(p) for p in (Q+N*(r*v)[:,None])[int(n*.12):int(n*(.5+.12*i))]],G.lw*.75) for i,v in enumerate(np.linspace(-.5,.5,strich))]
if __name__=='__main__':
    def f(c):
        def g():
            grille(c,140,330,1.,bo=-1);grille(c,400,330,1.,bo=1.,kopf=8,lid=1.);motte(c,680,340,.9,arm_=1.);kaefer(c,960,340,.95,sl=1,sr=0);eule(c,1260,350,.95,zup=1);lampe(c,1420,120,1.4);lampe(c,1500,220,1.4,0)
            [lama_f(c,130+i*230,740,.40,dict(px=0,py=0,lid=.3,mund=.5*(i%2)),steh=1,**q) for i,q in enumerate(TA)];[kroete(c,1030+i*230,740,.50,**q) for i,q in enumerate(TK)]
            lama_schleich(c,160,1060,.40,0);lama_schleich(c,400,1060,.40,1);kroete_schleich(c,640,1060,.46,0);kroete_schleich(c,840,1060,.46,1);glas(c,1040,1060,.8,0,drin=lambda:grille(c,0,-8,.62,lid=0.,ohne=1))
        nacht(c,g);mond(c,1700,260,.62,lid=.3,px=-.4,py=.5);mond(c,1420,920,.50,lid=1.,blase=1.);mond(c,1740,900,.50,lid=.4,px=0,py=.6,an=-1.,cu=-1.,br=-8,al=[(-190,120),(-330,60),(-300,-60),(-250,-130)],hl='zeig',besen=((-300,420),(-250,-200)))
    b=lambda:0
    a=bild(f);import cv2
    B1=np.load('/home/claude/test/bett.npy')[:1080,:1920] if os.path.exists('/home/claude/test/bett.npy') else None
    p=bild(lambda c:nacht(c,lambda:bett_lama(c,dict(px=-.9,lid=.05,unten=.12))),B1);q=bild(lambda c:nacht(c,lambda:bett_lama(c,dict(lid=.6,br=-6,cu=-1),'ohr')),B1);r=bild(lambda c:nacht(c,lambda:bett_kroete(c,dict(px=.9,lid=.1))),B1);s=bild(lambda c:nacht(c,lambda:bett_kroete(c,dict(px=0.,lid=.5,cu=-.7),arme='ohr')),B1)
    cv2.imwrite('/tmp/wer4.png',np.vstack([a,cv2.resize(np.vstack([np.hstack([p,q]),np.hstack([r,s])]),(1920,1080),interpolation=cv2.INTER_AREA)])[...,::-1])
