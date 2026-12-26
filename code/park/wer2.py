"""wer2.py: the two on their feet, and everybody who lives under the meadow. python3 wer2.py -> /tmp/wer2.png"""
from wer import *
AM,AMD,AMH='#8C4A3A','#6E3830','#B9745A';ZU,ZUS,ZUD='#FBF7EE','#DDD6E2','#BDB3C6'
sm=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)))
def gang(ph,S,hub,hip,L,kn,sg=-1,spitz=26):
    """two legs, one walk. ph: 0..1. sg: -1 walks to the left. gives (legs, angles of the feet, how much the body drops)"""
    B,F=[],[]
    for o,h in zip((0,.5),hip):
        u=(ph+o)%1
        if u<.5: v=u/.5;x=sg*S*(1-2*v);y=L;f=-12*(1-v/.18)*sg if v<.18 else (spitz*sg*((v-.72)/.28) if v>.72 else 0);k=.10+.12*sin(pi*v)
        else: v=(u-.5)/.5;x=-sg*S*(1-2*sm(v));y=L-hub*sin(pi*v**.8);f=spitz*sg*(1-v/.4) if v<.4 else -14*sg*((v-.4)/.6);k=.35+.65*sin(pi*v**.8)
        X=h[0]+x;B.append([h,(lerp_(h[0],X,.42)+sg*kn*k,lerp_(h[1],y,.48)),(X+ -sg*4,y-14),(X,y)]);F.append(f)
    return B,F,abs(cos(2*pi*ph))
lerp_=lambda a,b,u:a+(b-a)*u
LSTEH=[[(-30,-30),(-40,50),(-38,110),(-36,150)],[(56,-30),(60,50),(58,110),(60,150)]];KSTEH=[[(-62,-20),(-70,20),(-66,46),(-64,66)],[(66,-20),(74,20),(70,46),(68,66)]]
def lama(c,x,y,s=1.,geht=None,lw=4.6,fl=0,**q):
    """x,y: where his feet are. geht: phase of the walk. fl: he looks to the right"""
    c.save();c.translate(x,y);fl and c.scale(-1,1);k={n[2:]:v for n,v in q.items() if n[:2]=='h_'};q={n:v for n,v in q.items() if n[:2]!='h_'}
    if geht is not None:
        B,F,d=gang(geht,92,46,((-20,-24),(30,-24)),150,44);w=sin(2*pi*geht);q={'be':B,'fa':F,'al':[(-50,-236),(-96-26*w,-196),(-104-74*w,-126),(-96-116*w,-66+20*abs(w))],'ar':[(70,-256),(112+22*w,-206),(110+66*w,-130),(92+108*w,-66+18*abs(w))],'nx':-6+8*cos(4*pi*geht),'ny':4*sin(4*pi*geht),**q};k={'a':-3+3*cos(4*pi*geht+.6),**k};y0=-180+16*d
    else: y0=-180;q={'be':LSTEH,**q}
    c.scale(s,s);lama_sitz(c,q.pop('dx',0),y0+q.pop('dy',0),1.,0,k,lw=lw/s,**q);c.restore()
def kroete(c,x,y,s=1.,geht=None,lw=4.6,fl=0,**q):
    """the same with the short one. he looks to the right when dr=1"""
    c.save();c.translate(x,y);fl and c.scale(-1,1)
    if geht is not None: B,F,d=gang(geht,58,34,((-40,-20),(44,-20)),66,20,1);w=sin(2*pi*geht);q={'be':B,'fa':F,'dr':1.,'al':[(-104,-118),(-150+10*w,-100),(-150+46*w,-56),(-138+78*w,-22+10*abs(w))],'ar':[(110,-118),(150-14*w,-100),(146-40*w,-52),(136-70*w,-18+10*abs(w))],'vorn':1,'ro':3.*w,**q};y0=-108+13*d
    else: y0=-108;q={'be':KSTEH,'ar':[(120,-112),(182,-112),(198,-60),(160,-6)],'al':[(-120,-112),(-182,-112),(-198,-60),(-160,-6)],'hr':'haengt',**q}
    c.scale(s,s);kroete_sitz(c,q.pop('dx',0),y0+q.pop('dy',0),1.,0,lw=lw/s,**q);c.restore()
# ------------------------------------------------------------------ sugar, and what one keeps it in
def wuerfel(c,x,y,s=50.,a=0.,lw=4.6):
    c.save();c.translate(x,y);c.rotate(a);G=Tu(c,lw);R=lambda u,v:(u*s,v*s);o,l,re,m,ul,ur,un=R(0,-.62),R(-.54,-.36),R(.54,-.36),R(0,-.08),R(-.52,.22),R(.52,.22),R(0,.52);G.form([(pfad([o,re,ur,un,ul,l]),ZU)],[(pfad([l,m,un,ul]),ZUS),(pfad([m,re,ur,un]),ZUD)]);[G.strich([p,q],lw*.72,spitz=(1,1)) for p,q in((l,m),(m,re),(m,un))];c.restore()
def dose(c,x,y,s=1.,a=0.,lw=4.6,deckel=0):
    """a tin. a: how it's tipped"""
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=Tu(c,lw/s);G.form([(glatt([(-52,-78,0),(52,-78,0),(50,66,0),(0,76),(-50,66,0)]),'#7E9AA8')],[(pfad([(-70,-34),(70,-34),(70,34),(-70,34)]),'#EDE3C8')]);wuerfel(c,0,2,40,0,lw/s*.8);G.form([(ell(0,-78,53,15),'#5B7280')]);G.form([(ell(0,-76,43,10),'#33424C')],lw=lw/s*.7);c.restore()
def vogel(c,x,y,s=1.,dick=0.,a=0.,px=1.,py=0.,lid=0.,schn=0.,fl=0,fluegel=0.,lw=4.6):
    """he sits there. dick: how much he's had"""
    c.save();c.translate(x,y);fl and c.scale(-1,1);c.scale(s,s);G=Tu(c,lw/s);w=30+24*dick;h=34+10*dick
    [G.strich([(u,-6),(u+2,14),(u+12,16)],lw/s*.9,spitz=(1,.6)) for u in(-9,9)];c.rotate(a);G.form([(glatt([(-w+4,-h*.7,0),(-w-34,-h*.5+6,0),(-w-30,-h*.5+20,0),(-w+8,-h*.3,0)]),'#5F7F93')]);G.form([(glatt([(0,2),(-w,-h*.55),(-w*.74,-h*1.4),(-6,-h*1.5-26),(24,-h*1.4-30),(38,-h*1.2-16),(w,-h*.8),(w*.9,-h*.2)]),'#7F9FB2')],[(glatt([(44,-h*1.1),(10,-h*1.1),(-4,-h*.5),(4,14),(w+20,10),(w+20,-h)]),'#F0DCC0')]);X,Y=17,-h*1.3-22
    G.form([(glatt([(X+16,Y+1,0),(X+50,Y+7-schn*7,0),(X+15,Y+9,0)]),'#D9A04A')]);schn>.05 and G.form([(glatt([(X+15,Y+9,0),(X+44,Y+10+schn*16,0),(X+10,Y+17,0)]),'#C98A3C')]);auge(G,X-9,Y,12,px,py,lid,0,'#7F9FB2',pu=.24);auge(G,X+11,Y-1,13,px,py,lid,0,'#7F9FB2',pu=.24)
    q=[(-w*.5,-h*.95),(-w*1.0,-h*.5),(-w*.3,-h*.2)] if fluegel<.05 else [(-w*.2,-h*.8),(w*.5,-h*.9),(X+30,Y+14)];G.form([(schlauch(q,[13,14,7]),'#5F7F93')]);c.restore()
# ------------------------------------------------------------------ ants
def ameise(c,x,y,s=1.,ph=0.,last=1,fl=0,px=1.,py=0.,lid=.25,geht=1,lw=4.6,fuehl=0.,a=0.):
    """one of them, carrying. looks to the right"""
    c.save();c.translate(x,y);c.rotate(a);fl and c.scale(-1,1);c.scale(s,s);G=Tu(c,lw/s);h=2.5*sin(ph*4*pi)*geht
    def bein(u,k,cl): v=(ph+k)%1;z=(26*(1-4*v) if v<.5 else -26+52*(v-.5)*2) if geht else 6*(k-.5);y_=-(16*sin(pi*(v-.5)*2) if v>.5 and geht else 0);G.form([(schlauch([(u,-34+h),(u+z*.55-6,-22+y_*.4),(u+z,y_-3)],[5.,4.6,4.2]),cl)])
    [bein(u,k,AMD) for u,k in((-22,.5),(-2,0),(16,.5))];G.form([(glatt([(-18,-38+h),(-40,-58+h),(-72,-54+h),(-84,-34+h),(-66,-16+h),(-38,-20+h)]),AM)],[(pfad([(-64,-80),(-56,-80),(-58,0),(-66,0)]),AMD),(pfad([(-48,-80),(-41,-80),(-42,0),(-49,0)]),AMD)]);[bein(u,k,AM) for u,k in((-22,0),(-2,.5),(16,0))]
    G.form([(ell(0,-36+h,21,16),AM)])
    if last: wuerfel(c,2,-108+h*1.4,62,3*sin(ph*4*pi),lw/s);[G.form([(schlauch([(u*.5,-46+h),(u*1.5,-66+h),(u*1.05+2,-84+h)],5.),AM)],offen=[(u*.5,-46+h,8)]) for u in(-14,16)]
    [G.strich([(44+u,-66+h),(52+u+fuehl*4,-88+h),(68+u+fuehl*9,-94+h+3*sin(ph*6*pi+u))],lw/s*.95,spitz=(1,1)) for u in(0,13)];G.form([(glatt([(20,-42+h),(26,-66+h),(50,-74+h),(72,-62+h),(76,-42+h),(58,-26+h),(34,-26+h)]),AM)]);auge(G,45,-54+h,12,px,py,lid,0,AM,pu=.24);auge(G,65,-55+h,11,px,py,lid,0,AM,pu=.24);G.strich([(52,-36+h),(62,-34+h),(70,-37+h)],lw/s*.8);c.restore()
def volk(c,x,y,s=1.,arme=0.,px=0.,py=0.,mund=0.,lid=.2,lw=4.6,dick=0.,cl=0,sg=1,hb=1):
    """one of them standing. arme: 0 they hang, 1 up in the air"""
    C=(AM,'#7C4A46','#9C5A3E')[cl%3];c.save();c.translate(x,y);c.scale(s*sg,s);G=Tu(c,lw/s)
    [G.form([(schlauch([(u,-30),(u*1.6,-14),(u*1.3,-2)],5.),C)]) for u in(-14,14)];G.form([(glatt([(0,-66),(-26,-50),(-28,-24),(0,-10),(28,-24),(26,-50)]),C)],[(pfad([(-40,-40),(40,-40),(40,-33),(-40,-33)]),AMD),(pfad([(-40,-26),(40,-26),(40,-19),(-40,-19)]),AMD)])
    for sg_ in(-1,1):
        for r0,h0 in((0,-84),(1,-72)): u=arme*(1-.35*r0);G.form([(schlauch([(12*sg_,h0),(34*sg_,h0+14-26*u),((30+6*r0)*sg_+8*u*sg_,h0+38-82*u)],4.8),C)])
    G.form([(ell(0,-78,17,17),C)]);[G.strich([(u*9,-130),(u*20,-150-4*arme),(u*34,-148-12*arme)],lw/s*.95,spitz=(1,1)) for u in(-1,1)];G.form([(glatt([(-30,-112),(-22,-134),(0,-140),(22,-134),(30,-112),(18,-92),(-18,-92)]),C)]);auge(G,-11,-119,13,px,py,lid,0,C,pu=.22);auge(G,13,-120,13.5,px,py,lid,0,C,pu=.22)
    if mund>.05: G.form([(glatt([(-13,-101,0),(0,-103),(13,-101,0),(8,-101+12*mund),(-8,-101+12*mund)]),MU)],lw=lw/s*.75)
    else: G.strich([(-9,-99),(0,-97),(9,-99)],lw/s*.8)
    c.restore()
BA_,BA_D,BA_B='#9A4F3C','#7A3A32','#CC8E6C'
def meister(c,x,y,s=1.,px=-1.,py=.0,lid=.22,mund=0.,rot=0.,zit=0.,t=0,al=None,ar=None,hl='faust',hr='faust',ro=0.,lw=4.6,br=0.,band=0.,zu='',be=None,nur=0):
    """the one they send. looks to the left. x,y: his feet. rot: how much he's holding it in"""
    j=zit*sin(t*2.7);C='#%02X%02X%02X'%tuple(int(lerp_(int(BA_[i:i+2],16),int('C4453A'[i-1:i+1],16),rot)) for i in(1,3,5));c.save();c.translate(x+j*3,y);c.rotate(ro);c.scale(s,s);G=Tu(c,lw/s)
    [G.form([(schlauch(q,[26,22,17]),C)]) for q in be or ([(-40,-96),(-58,-54),(-54,-24)],[(52,-96),(72,-54),(74,-24)])];[G.form([(glatt([(u-44,2,0),(u-34,-18),(u-6,-24),(u+18,-18),(u+22,2,0)]),BA_D)]) for u in((-54,74) if not be else (be[0][-1][0],be[1][-1][0]))]
    G.form([(glatt([(60,-150),(140,-168),(206,-120),(204,-60),(140,-36),(70,-70)]),C)],[(pfad([(120,-190),(136,-190),(130,0),(114,0)]),BA_D),(pfad([(160,-190),(176,-190),(172,0),(156,0)]),BA_D)])
    ar=ar or [(108,-330),(170,-280),(176,-210),(120,-160)];al=al or [(-110,-330),(-170,-280),(-170,-210),(-120,-160)];r_=[24,34,38,24]
    for P,h in((ar,hr),): q=schlauch(P,r_);H,L=haende(P[-1][:2],atan2(P[-1][1]-P[-2][1],P[-1][0]-P[-2][0]),h,1.7);G.form([(q,C)]+[(z,C) for z in H]);[G.strich(l,lw/s*.7) for l in L]
    G.form([(glatt([(-20,-400),(-110,-384),(-148,-320),(-120,-220),(-70,-120),(0,-84),(76,-116),(124,-220),(148,-322),(108,-388)]),C)],[(glatt([(-60,-370),(-112,-320),(-92,-210),(-40,-120),(26,-110),(40,-220),(20,-340)]),BA_B)]);G.strich([(-86,-268),(-50,-250),(-12,-264)],lw/s*.8);G.strich([(-62,-210),(-34,-200),(-6,-208)],lw/s*.7);G.strich([(-56,-172),(-32,-164),(-8,-170)],lw/s*.7)
    q=schlauch(al,r_);H,L=haende(al[-1][:2],atan2(al[-1][1]-al[-2][1],al[-1][0]-al[-2][0]),hl,1.7);G.form([(q,C)]+[(z,C) for z in H],offen=[(*al[0][:2],36)]);[G.strich(l,lw/s*.7) for l in L]
    c.save();c.translate(j*4,0);[G.strich(P,lw/s*1.1,spitz=(1,1)) for P in([(-30,-560),(-60,-620),(-116,-640+6*j),(-136,-616)],[(34,-566),(50,-626),(40,-650,0),(80,-672)])];G.form([(glatt([(82,-520,0),(150,-560+20*sin(t*.4)*band),(196,-520+24*sin(t*.4+1)*band,0),(150,-516),(170,-470+20*sin(t*.4+2)*band,0),(110,-498)]),'#C9443E')])
    G.form([(glatt([(-84,-560),(0,-584),(78,-562),(104,-490),(98,-410),(40,-364),(-60,-362),(-116,-398),(-118,-480)]),C)],[(glatt([(-160,-420),(-80,-436),(10,-420),(50,-380),(20,-330),(-160,-330)]),BA_B),(pfad([(-150,-566),(130,-566),(130,-524),(-150,-524)]),'#C9443E')]);G.strich([(-112,-524),(0,-528),(100,-522)],lw/s*.8);G.strich([(-96,-562),(0,-572),(92,-562)],lw/s*.6)
    auge(G,-66,-472,34,px,py,lid,rot*.12,C,zu);auge(G,4,-474,37,px,py,lid,rot*.12,C,zu)
    if not zu: G.strich([(-104,-512-br),(-66,-500-br*.4),(-36,-498)],lw/s*1.5,spitz=(1,1));G.strich([(-26,-498),(10,-502-br*.4),(48,-518-br)],lw/s*1.5,spitz=(1,1))
    if mund>.05: K=glatt([(-104,-404,0),(-40,-412),(26,-402,0),(10,-402+44*mund),(-50,-396+50*mund),(-96,-402+36*mund)]);G.form([(K,MU)],lw=lw/s*.85);zaehne(G,K,bogen([(-96,-404),(-40,-410),(18,-402)]),5,15)
    else: G.strich([(-104,-396),(-66,-406),(-20,-404),(24,-392)],lw/s*1.);[G.form([(glatt([(u-9,-402,0),(u,-420),(u+9,-402,0)]),ZAH)],lw=lw/s*.7) for u in(-74,-6)]
    c.restore();c.restore()
def koenigin(c,x,y,s=1.,px=-1.,py=.5,lid=.5,mund=0.,al=None,hl='haengt',lw=4.6,tasse=(-150,-250),br=0.,t=0,ny=0.):
    """she's got all of it. x,y: where she sits. looks to the left"""
    C,D='#A35A66','#85444F';c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s)
    G.form([(glatt([(20,-60),(90,-168),(220,-210),(360,-170),(420,-70),(370,10),(220,34),(60,26),(-10,0)]),C)],[(glatt([(u,-240),(u+40,-240),(u+62,-90),(u+34,70),(u-6,70),(u+24,-90)]),'#E7CDB4') for u in(120,210,300)])
    [G.form([(schlauch(q,[17,15,12]),C)]) for q in([(-6,-14),(-70,-40),(-84,30)],[(40,0),(-10,-24),(-24,46)])]
    G.form([(glatt([(0,-250),(-44,-200),(-50,-100),(-30,-6),(30,16),(70,-16),(66,-120),(44,-210)]),C)],[(glatt([(-20,-220),(-60,-160),(-60,-40),(-10,20),(16,-60),(14,-160)]),'#E7CDB4')])
    q=[(52,-196),(100,-150),(92,-110),(58,-150),(44,-236+ny)];G.form([(schlauch(q[:1]+[(108,-160),(96,-214)],13),C)]);G.form([(glatt([(-62,-222),(-40,-248),(0,-256),(44,-250),(74,-222),(60,-196),(38,-206),(16,-190),(-8,-204),(-32,-190),(-46,-204)]),'#F0E6D6')])
    c.translate(0,ny);[G.strich(P,lw/s*1.1,spitz=(1,1)) for P in([(-20,-430),(-60,-500),(-120,-506),(-136,-474),(-112,-462)],[(28,-432),(60,-506),(120,-520),(142,-490),(118,-474)])]
    G.form([(glatt([(-70,-420),(0,-440),(66,-420),(92,-350),(78,-280),(20,-246),(-50,-250),(-100,-286),(-104,-360)]),C)],[(glatt([(-150,-310),(-70,-322),(0,-306),(20,-270),(-10,-230),(-150,-230)]),'#E7CDB4')])
    G.form([(glatt([(-40,-424,0),(-54,-486,0),(-24,-460,0),(2,-500,0),(24,-462,0),(56,-490,0),(46,-426,0),(0,-436)]),'#E0B24C')],[(ell(2,-452,8),'#C9443E')]);auge(G,-52,-356,31,px,py,lid,.10,C);auge(G,12,-358,34,px,py,lid,.10,C);G.strich([(-84,-402-br),(-54,-410-br),(-28,-400-br)],lw/s*.9);G.strich([(-6,-402-br),(22,-412-br),(50,-400-br)],lw/s*.9)
    [G.strich([(u,-314),(u+18,-308),(u+36,-314)],lw/s*.6) for u in(-72,-8)]
    if mund>.05: G.form([(glatt([(-76,-288,0),(-40,-294),(2,-286,0),(-10,-286+30*mund),(-60,-286+30*mund)]),MU)],lw=lw/s*.8)
    else: G.strich([(-80,-280),(-46,-286),(-4,-278)],lw/s*.9)
    c.translate(0,-ny);al=al or [(-40,-186),(-96,-140),(-140,-180),(tasse[0]+34,tasse[1]+10)] if tasse or al else [(-40,-186),(-96,-140),(-110,-70),(-70,-30)];arm(G,al,13.,C,hl,offen=20,hs=1.)
    if tasse: X,Y=tasse;G.form([(schlauch([(X+30,Y-20),(X+56,Y-12),(X+32,Y+14)],5),'#F4EEE2')]);G.form([(glatt([(X-40,Y-34,0),(X+40,Y-34,0),(X+28,Y+26),(X,Y+34),(X-28,Y+26)]),'#F4EEE2')],[(pfad([(X-60,Y-16),(X+60,Y-16),(X+60,Y-6),(X-60,Y-6)]),'#C9808A')]);wuerfel(c,X,Y-48,30,8,lw/s)
    c.restore()
# ------------------------------------------------------------------ very near
def adern(G,x,y,r,k,seed=1,w=3.):
    """what one gets in the eye from looking"""
    R=random.Random(seed)
    for i in range(int(15*k)):
        a=R.uniform(0,2*pi);P=[(x+r*cos(a),y+r*sin(a))];d=a+pi+R.uniform(-.5,.5);L=r*R.uniform(.22,.55)*min(1.,k*1.2)
        for j in range(5): d+=R.uniform(-.6,.6);P.append((P[-1][0]+L/5*cos(d),P[-1][1]+L/5*sin(d)))
        G.strich(P,w*R.uniform(.7,1.2),'#C9443E',(1,.2));j=2;e=d+R.choice((-1,1));G.strich([P[2],(P[2][0]+L*.2*cos(e),P[2][1]+L*.2*sin(e)),(P[2][0]+L*.36*cos(e+.3),P[2][1]+L*.36*sin(e+.3))],w*.7,'#C9443E',(1,.2))
def nah_kroete(c,lid=.44,px=.7,py=-.1,j=0.,schlaf=0.,lw=5.4,staub=0.,t=0):
    """only his eyes, and everything one doesn't usually see"""
    G=Tu(c,lw);c.save();c.translate(0,j);G.form([(glatt([(-80,1200,0),(-60,620),(110,420),(200,150),(480,16),(760,90),(930,300),(1010,300),(1140,70),(1420,-30),(1700,110),(1800,420),(1960,640),(2020,1200,0)]),KRO)])
    for x,y,r in((130,760,40),(250,900,24),(90,930,18),(1790,760,46),(1680,900,26),(1850,900,20),(960,720,16),(1010,770,11)): G.form([(ell(x,y,r,r*.8),KRO)],lw=lw*.7);G.strich([(x-r*.4,y-r*.2),(x,y-r*.45),(x+r*.4,y-r*.2)],lw*.6)
    for X,Y,R in((560,430,322),(1370,400,346)):
        E=ell(X,Y,R);G.form([(E,'#FFFFFF')]);px_,py_=px*R*.72,py*R*.72;G.form([(ell(X+px_,Y+py_,58),SW)]);G.clip(E,lambda:adern(G,X,Y,R,.22,int(X)))
        def deckel(): yy=Y-R+2*R*lid;G.f(pfad([(X-R*2,Y-R*2),(X+R*2,Y-R*2),(X+R*2,yy),(X-R*2,yy)]),KRO);G.strich([(X-R*1.2,yy),(X+R*1.2,yy)],lw,spitz=(1,1));G.strich([(X-R*.7,yy-34),(X,yy-44),(X+R*.7,yy-34)],lw*.7);G.strich([(X-R*.46,yy-72),(X+R*.05,yy-82),(X+R*.5,yy-72)],lw*.6)
        G.clip(E,deckel);G.form([],lw=lw) if 0 else c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(SW),Style=skia.Paint.kStroke_Style,StrokeWidth=lw));G.strich([(X-R*.8,Y+R*.86),(X-R*.2,Y+R*1.13),(X+R*.5,Y+R*1.06)],lw*.8);G.strich([(X-R*.5,Y+R*1.16),(X,Y+R*1.27),(X+R*.4,Y+R*1.20)],lw*.7)
    G.strich([(890,860),(904,884)],lw*1.6);G.strich([(1000,858),(990,884)],lw*1.6);G.strich([(120,1010),(500,1046),(960,1054),(1420,1040),(1800,1000)],lw*1.1);c.restore()
def nah_meister(c,k=0.,j=(0,0),lid=.1,zu=0,t=0,lw=5.4,traene=0.,px=-.45):
    """his. k: 0 he's fine, 1 he isn't"""
    C='#%02X%02X%02X'%tuple(int(lerp_(int(BA_[i:i+2],16),int('C4453A'[i-1:i+1],16),k)) for i in(1,3,5));G=Tu(c,lw);c.save();c.translate(*j);G.form([(pfad([(-90,-90),(2010,-90),(2010,1200),(-90,1200)]),C)]);G.form([(glatt([(-100,-40,0),(600,14),(1300,16),(2020,-50,0),(2020,-200,0),(-100,-200,0)]),'#C9443E')]);[G.strich([(x,-20),(x+40,6),(x+30,30)],lw*.7) for x in(500,1180,1500)]
    for X,Y,R in((560,520,338),(1360,510,362)):
        r2=R*(1+.02*k*sin(t*2.3+X));E=ell(X+3*k*sin(t*3.1),Y,r2,r2*(1.+.04*k))
        if zu: G.form([(E,C)]);[G.strich([(X-R*.92,Y+R*(.02+u*.13)),(X,Y+R*(.18-u*.02)),(X+R*.92,Y+R*(.02+u*.13))],lw*(1.6 if u==0 else .8)) for u in(0,-1,1.4)];continue
        G.form([(E,'#FFFFFF' if k<.5 else '#FFF3EC')]);G.clip(E,lambda:(adern(G,X,Y,R,.12+1.7*k,int(X)),None));p=52-20*k;G.form([(ell(X+px*R*.7+6*k*sin(t*4.1),Y+.05*R+5*k*cos(t*3.3),p),SW)])
        def deckel(): yy=Y-R+2*R*(lid+.02*k*sin(t*2.9));G.f(pfad([(X-R*2,Y-R*2),(X+R*2,Y-R*2),(X+R*2,yy),(X-R*2,yy)]),C);G.strich([(X-R*1.2,yy),(X+R*1.2,yy)],lw,spitz=(1,1));yu=Y+R-2*R*.10*(1+k);G.f(glatt([(X-R*1.4,yu+30),(X,yu),(X+R*1.4,yu+30),(X+R*1.4,Y+R*2,0),(X-R*1.4,Y+R*2,0)]),C);G.strich([(X-R*1.2,yu+26),(X,yu),(X+R*1.2,yu+26)],lw,spitz=(1,1))
        G.clip(E,deckel);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(SW),Style=skia.Paint.kStroke_Style,StrokeWidth=lw));[G.strich([(X-R*(.7-.1*u),Y+R*(.92+u*.12)),(X,Y+R*(1.16+u*.10)),(X+R*(.66-.1*u),Y+R*(.94+u*.12))],lw*(.9-.15*u)) for u in(0,1,2)]
        if traene>.02: u=traene;x0,y0=X+R*.12,Y+R*.74;G.form([(glatt([(x0,y0-70*u,0),(x0+44*u,y0+6*u),(x0+34*u,y0+58*u),(x0,y0+74*u),(x0-34*u,y0+58*u),(x0-44*u,y0+6*u)]),'#BFE0EA')],lw=lw*.8);G.strich([(x0-20*u,y0+20*u),(x0-16*u,y0+44*u),(x0-2*u,y0+54*u)],lw*.7)
    G.strich([(130,130),(420,96+50*k),(820,250)],lw*3.2,spitz=(.6,1));G.strich([(1060,250),(1420,90+50*k),(1800,110)],lw*3.2,spitz=(1,.6));[G.strich([(930+u*34,150-10*u),(926+u*30,214),(938+u*26,280)],lw*.9) for u in(-1,0,1)]
    for i in range(int(9*k)): x,y=((300,970),(980,420),(1000,900),(1780,300),(90,420),(960,640),(1840,860),(700,1000),(1500,990))[i];y+=(t*3.+i*31)%60;G.form([(glatt([(x,y-34,0),(x+17,y+4),(x,y+22),(x-17,y+4)]),'#BFE0EA')],lw=lw*.7)
    c.restore()
if __name__=='__main__':
    def f(c):
        lama(c,150,560,.50);[lama(c,430+i*230,560,.44,geht=i/6.) for i in range(4)];[lama(c,430+i*230,560,.44,geht=(i+4)/6.) for i in()];kroete(c,1330,560,.6,dr=0);[kroete(c,1490+i*140,560,.42,geht=i/6.) for i in range(3)];kroete(c,1500,260,.5,dr=1.,mund=.3)
        [ameise(c,90+i*170,680,.95,i/4.,last=i%2==0) for i in range(4)];[volk(c,760+i*90,690,.8,i/3.,mund=i/3.,cl=i) for i in range(4)];meister(c,1180,1040,.68);meister(c,1420,1040,.6,rot=.9,lid=0,mund=1.);koenigin(c,1700,1020,.62);vogel(c,60,1000,1.2);vogel(c,190,1000,1.2,1.,lid=.5,fluegel=1.);dose(c,320,930,1.2);wuerfel(c,430,980,70);lama(c,600,1060,.40,geht=.1,fl=1);kroete(c,800,1060,.5,geht=.3)
    a=bild(f);b=bild(lambda c:nah_kroete(c));d=bild(lambda c:nah_meister(c,.8,traene=.8,t=3));import cv2;cv2.imwrite('/tmp/wer2.png',np.vstack([a,cv2.resize(np.hstack([b,d]),(1920,540),interpolation=cv2.INTER_AREA)])[...,::-1])
