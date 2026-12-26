"""wer5.py: people on trains. python3 wer5.py -> /tmp/wer5.png
storch (his beak's the punch), zwerg (so's his), kellner, fisch; and how the two of them run, swim and pretend to be furniture"""
from wer4 import *
UN,UND,GO='#3F5A5E','#2C4146','#E0B24C';SW_,SWD='#F2EDE2','#D8D0C2';SB,SBD='#DB6B48','#B24F34'
def kappe(G,x,y,s=1.,a=0.,sg=1,cl=UN):
    c=G.c;c.save();c.translate(x,y);c.rotate(a);c.scale(s*sg,s);G=Tu(c,G.lw/s);G.form([(glatt([(-46,0,0),(-58,-40),(-40,-58,0),(46,-62),(62,-38),(48,0,0)]),cl)],[(pfad([(-80,-18),(80,-18),(80,10),(-80,10)]),GO)]);G.form([(ell(8,-34,9),GO)],lw=G.lw*.7);G.strich([(-48,-18),(0,-14),(50,-18)],G.lw*.6);G.form([(glatt([(-20,-2,0),(30,-5),(56,-2,0),(92,12,0),(50,18),(-10,12,0)]),'#23282E')]);c.restore()
def karte(c,x,y,s=1.,a=0.,loch=0,lw=4.6,cl='#F3E3B8',hg='#6B4B39'):
    """a ticket. loch: how often he's been at it"""
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=Tu(c,lw/s);G.form([(glatt([(-62,-34,0),(62,-34,0),(62,-9,0),(54,0),(62,9,0),(62,34,0),(-62,34,0),(-62,9,0),(-54,0),(-62,-9,0)]),cl)],[(pfad([(-80,-40),(80,-40),(80,-22),(-80,-22)]),'#C9705A')]);[G.strich([(-40,v),(w,v)],G.lw*.7,'#A58B63') for v,w in((-6,20),(6,34),(18,6))]
    for i in range(loch): G.form([(ell((34,-6,-34)[i%3],(2,12,-2)[i%3],10),hg)],lw=G.lw*.8)
    c.restore()
def storch(c,x,y,s=1.,be=None,hals=None,ka=0.,auf=0.,px=.6,py=.3,lid=.42,br=0.,an=0.,al=None,ar=None,hl='haengt',hr='haengt',hal=None,har=None,ro=0.,sq=1.,muetz=1,lw=4.6,fl=0,vorn=1,ohne=0,zu='',schweiss=0,tasche=1,ku=0.,**_):
    """he looks to the right. x,y: his feet. hals: the neck, from the collar up, it's as long as it has to be. auf: how far the beak's open"""
    c.save();c.translate(x,y);fl and c.scale(-1,1);c.rotate(ro);c.scale(s*sq**-.5,s*sq);G=Tu(c,lw/s)
    be=be or [[(-24,-196),(-44,-110),(-26,-8)],[(26,-196),(8,-108),(28,-8)]]
    def bein(q): G.form([(schlauch(q,8.5),SB)]);e,k=q[-1],q[-2];G.form([(ell(*q[1][:2],12),SB)]) if len(q)==3 else None;a=0 if len(q)<5 else 0;G.form([(glatt([(e[0]-10,e[1]-6,0),(e[0]+10,e[1]-6,0),(e[0]+48,e[1]+8,0),(e[0]+16,e[1]+9),(e[0]-34,e[1]+9,0)]),SB)])
    G.form([(glatt([(-60,-250,0),(-128,-214),(-150,-160,0),(-112,-170),(-108,-140,0),(-76,-168),(-50,-190,0)]),SW_)])      # the tail comes out at the back
    bein(be[0]);al=al or [(-20,-380),(-60,-320),(-50,-250),(-10,-216)];ar=ar or [(20,-386),(70,-320),(66,-250),(36,-214)];vorn&2 or None
    arm(G,al,17.,UND,hl,ha=hal,offen=0,hs=1.1);bein(be[1])
    H_=hals or [(8,-420),(34,-480),(-2,-560),(14,-640),(34,-690)];K=H_[-1][:2]
    if not ohne: G.form([(schlauch(H_,[25,21,17,16,17]),SW_)])
    G.form([(glatt([(-20,-436,0),(-60,-400),(-82,-310),(-88,-220),(-96,-150,0),(-40,-166),(-10,-138,0),(10,-168),(66,-160,0),(92,-230),(84,-320),(56,-404),(30,-436,0)]),UN)],[(pfad([(-120,-256),(120,-256),(120,-240),(-120,-240)]),UND)]);[G.form([(ell(44-abs(v+320)*.02,v,6.5),GO)],lw=G.lw*.7) for v in(-384,-340,-296)];G.strich([(18,-430),(22,-330),(14,-170)],G.lw*.7);G.form([(glatt([(-34,-436),(0,-424),(42,-438),(40,-412),(4,-400),(-34,-412)]),'#F0DFA8')])
    if tasche: G.strich([(-44,-412),(0,-330),(60,-270)],G.lw*1.6,'#8A5E42',(1,1));G.form([(glatt([(40,-286,0),(112,-290,0),(116,-222,0),(44,-218,0)]),'#A8744F')]);G.strich([(40,-262),(78,-246),(114,-264)],G.lw*.7)
    if not ohne:
        c.save();c.translate(*K);c.rotate(ka);G2=G;o=auf
        c.save();c.rotate(20*o);G.form([(glatt([(14,10,0),(120,14),(196,20,0),(200,28,0),(110,32),(10,34,0)]),SBD)]);c.restore()
        G.form([(glatt([(-46,6),(-48,-34),(-14,-60),(34,-52),(50,-20),(44,22),(8,40),(-30,34)]),SW_)]);c.save();c.rotate(-13*o);G.form([(glatt([(26,-24,0),(110,-6),(206,10,0),(208,24,0),(110,20),(24,18,0)]),SB)]);G.strich([(56,-2),(76,2)],G.lw*.8);G.form([(glatt([(190,4,0),(214,8,0),(214,28,0),(190,26,0)]),'#A7B0B2')],lw=G.lw*.8);c.restore()
        auge(G,-6,-28,22,px,py,lid,0,SWD,zu,pu=.2);auge(G,32,-30,23,px,py,lid,0,SWD,zu,pu=.2);G.strich([(-30,-56-br+an*9),(-8,-62-br),(12,-55-br-an*9)],G.lw*1.1);G.strich([(18,-56-br-an*9),(36,-63-br),(56,-55-br+an*9)],G.lw*1.1)
        if muetz: kappe(G,6,-54,.80,-4)
        if schweiss: [G.form([(glatt([(u,v-15,0),(u+8,v+2),(u,v+10),(u-8,v+2)]),'#BFE0EA')],lw=G.lw*.7) for u,v in((-62,-20),(-70,24),(76,-70))]
        c.restore()
    arm(G,ar,17.,UN,hr,ha=har,offen=30,hs=1.1,sg=-1);c.restore()
SL=[dict(be=[[(-24,-196),(-130,-150),(-210,-70)],[(26,-196),(120,-170),(176,-60)]],y=-40),dict(be=[[(-24,-196),(-60,-120),(-150,-150)],[(26,-196),(60,-100),(20,-8)]],y=0),dict(be=[[(-24,-196),(90,-150),(150,-40)],[(26,-196),(-90,-150),(-190,-90)]],y=-40),dict(be=[[(-24,-196),(20,-100),(-20,-8)],[(26,-196),(60,-130),(-60,-140)]],y=0)]
def storch_lauf(c,x,y,s,i,lw=4.6,reck=0.,**q):
    """four drawings. legs like a pair of compasses. reck: how far the neck's ahead of him"""
    p=SL[i%4];r=reck;storch(c,x,y+p['y']*s,s,be=p['be'],hals=[(8,-420),(60+60*r,-470+10*r),(120+150*r,-520+60*r),(180+260*r,-560+100*r),(240+340*r,-590+110*r)],al=[(-20,-380),(-120,-370),(-190,-300),(-250,-330)],ar=[(20,-386),(-60,-330),(-140,-270),(-210,-250)],hl='flach',hr='flach',ro=8,lw=lw,**{'lid':.2,'an':-1.2,'br':-4.,'px':1.,**q})
LAU=[dict(be=[[(-30,-30),(-150,-40),(-190,30),(-230,90)],[(56,-30),(150,-10),(190,60),(250,70)]],fa=(20,-40),dy=-50),dict(be=[[(-30,-30),(-40,40),(-30,100),(-20,150)],[(56,-30),(130,10),(150,-40),(200,-50)]],fa=(0,-70),dy=0),dict(be=[[(-30,-30),(100,-10),(150,50),(210,70)],[(56,-30),(-110,-40),(-170,20),(-220,80)]],fa=(-40,20),dy=-50),dict(be=[[(-30,-30),(90,20),(110,-30),(170,-40)],[(56,-30),(40,40),(50,100),(60,150)]],fa=(-70,0),dy=0)]
def lama_lauf(c,x,y,s,i,lw=4.6,**q):
    """he runs to the left by nature. fl=1 turns him round"""
    p=LAU[i%4];w=1 if i%2 else -1;k={'h_px':.6,'h_py':-.1,'h_lid':0.,'h_br':12.,'h_mund':.8,'h_a':-8.,'h_cu':-.6};k.update({n:q.pop(n) for n in list(q) if n[:2]=='h_'});lama(c,x,y,s,lw=lw,nx=-70,ny=20,ro=-10,al=[(-50,-236),(40,-280),(120,-300+20*w),(190,-340+40*w)],ar=[(70,-256),(150,-270),(220,-250-20*w),(290,-280-40*w)],hl='offen',hr='offen',**{**p,**k,**q})
KLA=[dict(sq=.80,dy=0,be=[[(-62,-20),(-150,0),(-140,40),(-110,60)],[(66,-20),(150,0),(140,40),(110,60)]],fa=(0,0),ro=6.),dict(sq=1.16,dy=-90,be=[[(-62,-20),(-150,10),(-200,60),(-260,90)],[(66,-20),(0,40),(-60,90),(-130,120)]],fa=(40,50),ro=26.),dict(sq=1.04,dy=-120,be=[[(-62,-20),(-130,30),(-90,70),(-60,90)],[(66,-20),(140,30),(120,70),(100,96)]],fa=(10,-10),ro=4.),dict(sq=1.10,dy=-60,be=[[(-62,-20),(0,40),(40,70),(80,80)],[(66,-20),(120,20),(170,50),(220,50)]],fa=(-20,-30),ro=-12.)]
def kroete_lauf(c,x,y,s,i,lw=4.6,**q):
    p=KLA[i%4];kroete(c,x,y,s,lw=lw,**{'px':-.7,'py':-.2,'lid':0.,'br':12.,'mund':.7,'dr':1.,'al':[(-110,-130),(-190,-190),(-240,-200),(-290,-250)],'ar':[(110,-130),(60,-200),(-30,-230),(-90,-290)],'hl':'offen','hr':'offen',**p,**q})
def zwerg(c,x,y,s=1.,px=1.,py=0.,lid=.4,auf=0.,fl=0,geht=None,arm_=0,muetz=1,lw=4.6,br=0.,an=0.,klein=0,**_):
    """his boss. he comes up to one's ankle"""
    c.save();c.translate(x,y);fl and c.scale(-1,1);c.scale(s,s);G=Tu(c,lw/s)
    for k,u in((0,-12),(1,12)): w=0 if geht is None else 16*sin(2*pi*(geht+k*.5));h=0 if geht is None else max(0,9*cos(2*pi*(geht+k*.5)));G.form([(schlauch([(u,-26),(u+w,-4-h)],4.4),SB)]);G.form([(glatt([(u+w-6,-6-h,0),(u+w+20,1-h,0),(u+w-10,1-h,0)]),SB)])
    G.form([(glatt([(-34,-60,0),(-66,-72),(-74,-54,0),(-40,-36,0)]),'#8A6A52')]);G.form([(glatt([(0,-116),(-34,-96),(-42,-56),(-26,-22),(8,-18),(34,-32),(42,-66),(34,-98)]),'#A98468')],[(glatt([(-60,-74,0),(60,-74,0),(60,0),(-60,0)]),UN)]);[G.form([(ell(20,v,4),GO)],lw=G.lw*.7) for v in(-58,-40)];G.strich([(-40,-74),(0,-68),(40,-74)],G.lw*.7)
    c.save();c.rotate(0);o=auf;G.form([(glatt([(34,-84,0),(78,-78+14*o,0),(34,-72+4*o,0)]),SBD)]);G.form([(glatt([(32,-96,0),(80,-86-8*o,0),(82,-80-8*o,0),(32,-80,0)]),SB)]);c.restore()
    auge(G,2,-94,13,px,py,lid,0,'#A98468',pu=.24);auge(G,25,-95,13.5,px,py,lid,0,'#A98468',pu=.24);G.strich([(-10,-110-br+an*5),(2,-113-br),(13,-109-br-an*5)],G.lw*.9);G.strich([(17,-110-br-an*5),(27,-113-br),(39,-109-br+an*5)],G.lw*.9)
    if muetz: kappe(G,4,-108,.44,-4)
    q=[(-6,-66),(20,-52),(40,-56)] if arm_ else [(-14,-70),(-30,-48),(-18,-32)];G.form([(schlauch(q,[10,9,6]),UND)]);c.restore()
def teller(c,x,y,n,t,lw,wild=0.,s=1.):
    """plates. they lean"""
    G=Tu(c,lw)
    for i in range(n): dx=wild*(i/n)**1.6*70*sin(t*.35+i*.12);Y=y-i*17*s;G.form([(glatt([(x+dx-58*s,Y-6,0),(x+dx+58*s,Y-6,0),(x+dx+34*s,Y+8),(x+dx-34*s,Y+8)]),'#F7F3EA')],[(pfad([(x+dx-70*s,Y-6),(x+dx+70*s,Y-6),(x+dx+70*s,Y-1),(x+dx-70*s,Y-1)]),'#8FB0C4')],lw=lw*.8)
    return x+wild*70*sin(t*.35+.12*n)
def kellner(c,x,y,s=1.,px=0.,py=0.,lid=.35,arme=0.,lw=4.6,mund=0.,br=0.,ro=0.,al=None,ar=None,fuss=0.,**_):
    """soup of the day"""
    C='#3E4656';c.save();c.translate(x,y);c.rotate(ro);c.scale(s,s);G=Tu(c,lw/s);[G.form([(glatt([(sg*10+fuss*sg*30,-14,0),(sg*52+fuss*sg*30,-14,0),(sg*78+fuss*sg*30,8,0),(sg*8+fuss*sg*30,8,0)]),'#DDA550')]) for sg in(-1,1)];G.form([(glatt([(0,-390),(-54,-372),(-74,-310),(-92,-220),(-104,-110),(-74,-22),(0,-8),(74,-22),(104,-110),(92,-220),(74,-310),(54,-372)]),C)],[(glatt([(0,-316),(-40,-330),(-58,-290),(-50,-240),(-70,-120),(-40,-30),(0,-14),(40,-30),(70,-120),(50,-240),(58,-290),(40,-330)]),'#F6F2E8')])
    G.form([(glatt([(0,-236,0),(-36,-254,0),(-34,-216,0)]),'#C4524A'),(glatt([(0,-236,0),(36,-254,0),(34,-216,0)]),'#C4524A'),(ell(0,-236,8),'#C4524A')]);G.form([(glatt([(-64,-150,0),(64,-150,0),(74,-50,0),(0,-34),(-74,-50,0)]),'#FFFFFF')]);auge(G,-22,-318,22,px,py,lid,0,C,pu=.2);auge(G,23,-319,23,px,py,lid,0,C,pu=.2);G.form([(glatt([(-18,-298,0),(0,-304),(18,-298,0),(0,-274-10*mund)]),'#DDA550')]);G.strich([(-44,-346-br),(-24,-352-br),(-6,-345-br)],G.lw);G.strich([(6,-346-br),(26,-353-br),(46,-345-br)],G.lw)
    al=al or [(-80,-240),(-120,-190),(-116,-130)];ar=ar or [(80,-240),(120,-190),(116,-130)];[G.form([(schlauch(q,[20,19,9]),C)]) for q in(al,ar)];c.restore()
def fisch(c,x,y,s=1.,px=0.,py=.5,lid=.4,cl='#E08A52',lw=4.6,blatt_=1,flosse=0.,mund=0.,hut=0,**_):
    """season ticket"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);f=flosse;G.form([(glatt([(60,-90,0),(136,-150+16*f),(150,-90),(140,-30-16*f),(60,-76,0)]),cl)]);G.form([(glatt([(-10,-150,0),(20,-206),(70,-196),(60,-140,0)]),cl)]);G.form([(glatt([(0,-170),(-70,-154),(-104,-96),(-86,-30),(-20,-6),(50,-26),(86,-90),(60,-146)]),cl)],[(glatt([(-120,-60),(-40,-70),(40,-50),(60,0),(-80,10)]),'#F2D3A8')]);[G.strich([(u,v-9),(u+9,v),(u,v+9)],G.lw*.65) for u,v in((30,-120),(54,-96),(28,-86))]
    auge(G,-56,-112,25,px,py,lid,0,cl,pu=.2);auge(G,-8,-114,27,px,py,lid,0,cl,pu=.2);G.form([(ell(-38,-62,12,7+8*mund),MU)],lw=G.lw*.8)
    if hut: G.form([(glatt([(-52,-160,0),(-44,-214),(10,-218),(20,-164,0)]),'#5E5468')]);G.form([(glatt([(-78,-154),(-16,-168),(48,-158),(46,-148),(-16,-156),(-76,-144)]),'#5E5468')])
    if blatt_: G.form([(glatt([(-112,-54,0),(-40,-42,0),(34,-54,0),(38,36,0),(-40,48,0),(-116,36,0)]),'#EDE8DA')]);G.strich([(-40,-42),(-40,48)],G.lw*.8,spitz=(1,1));[G.strich([(u,v),(u+44,v+2)],G.lw*.55,'#A9A294') for u in(-100,-28) for v in(-28,-14,0,14,26)]
    c.restore()
def bank(c,x0,x1,y,lw,cl='#7F9C94',cd='#6B877F'):
    """a long seat along the wall"""
    G=Tu(c,lw);n=max(1,int(round((x1-x0)/250.)));w=(x1-x0)/n
    for i in range(n): a=x0+i*w;G.form([(glatt([(a+4,y-170,0),(a+w-4,y-170,0),(a+w-6,y-14,0),(a+6,y-14,0)]),cl)]);G.strich([(a+w*.5,y-160),(a+w*.5,y-24)],lw*.6)
    G.form([(glatt([(x0-8,y-22,0),(x1+8,y-22,0),(x1+12,y+26,0),(x0-12,y+26,0)]),cl)]);G.form([(pfad([(x0+6,y+26),(x1-6,y+26),(x1-10,y+66),(x0+10,y+66)]),cd)]);[G.form([(schlauch([(u,y+64),(u,y+150)],7),'#A7B0B2')]) for u in np.linspace(x0+40,x1-40,n+1)]
# ------------------------------------------------------------------ how to be a coat stand
def lama_staender(c,x,y,s,lw=4.6,mantel=1,schirm=1,storch_=0,zw=0,k={}):
    """nobody here but the furniture"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);G.form([(glatt([(-104,0,0),(-86,-20),(-30,-30),(30,-30),(86,-20),(104,0,0)]),'#8A5E42')]);c.restore()
    lama_f(c,x,y-20*s,s,{'px':0.,'py':0.,'lid':0.,'cu':0.,'pony_':26.,'muetz':0,**k},steh=1,lw=lw,be=[[(-30,-30),(-14,50),(-12,110),(-14,146)],[(30,-30),(14,50),(12,110),(14,146)]],al=[(-64,-236),(-170,-280),(-200,-380),(-150,-430)],ar=[(64,-236),(170,-280),(200,-380),(150,-430)],hl='faust',hr='faust')
    c.save();c.translate(x,y-20*s);c.scale(s,s);G=Tu(c,lw/s)
    if mantel: G.form([(glatt([(-190,-560,0),(-150,-590),(-110,-560,0),(-84,-470),(-96,-300),(-90,-170,0),(-150,-160),(-214,-172,0),(-222,-330),(-222,-480)]),'#B98A5E')]);G.strich([(-150,-586),(-146,-400),(-152,-166)],G.lw*.7);[G.form([(ell(-134,v,6),'#6B4B39')],lw=G.lw*.6) for v in(-460,-390,-320)];G.strich([(-206,-470),(-196,-330),(-204,-260)],G.lw*.7)
    if schirm: G.strich([(150,-604),(150,-240)],G.lw*1.8,'#3B2F2A',(1,1));G.form([(glatt([(134,-600),(150,-622),(170,-604),(168,-590),(160,-600),(150,-606),(146,-590)]),'#8A5E42')],lw=G.lw*.8);G.form([(glatt([(150,-560,0),(128,-470),(134,-330),(150,-270,0),(166,-330),(172,-470)]),'#9C4F58')])
    c.restore()
def kroete_koffer(c,x,y,s,lw=4.6,k={}):
    """a bag. a green one"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);G.form([(glatt([(-60,-250),(-50,-300),(50,-300),(60,-250),(40,-250),(34,-280),(-34,-280),(-40,-250)]),'#8A5E42')]);c.restore();kroete_sitz(c,x,y-14*s,s,0,lw=lw,**{'px':0.,'py':0.,'lid':0.,'cu':0.,'muetz':0,'sq':.86,'al':[(-120,-90),(-134,-60),(-130,-30),(-110,-6)],'ar':[(120,-90),(134,-60),(130,-30),(110,-6)],'hr':'haengt','be':[[(-60,-20),(-90,0),(-90,10),(-80,20)],[(60,-20),(90,0),(90,10),(80,20)]],**k});c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);G.form([(glatt([(-150,-86,0),(150,-86,0),(152,-62,0),(-152,-62,0)]),'#B98A5E')]);G.form([(glatt([(-16,-94,0),(16,-94,0),(16,-54,0),(-16,-54,0)]),GO)]);c.restore()
def storch_staender(c,x,y,s,lw=4.6,k={}): storch(c,x,y,s,lw=lw,be=[[(-10,-196),(-6,-110),(-10,-8)],[(12,-196),(8,-110),(12,-8)]],hals=[(8,-420),(8,-500),(8,-580),(8,-660),(8,-730)],ka=-90,al=[(-20,-380),(-110,-410),(-130,-490),(-90,-530)],ar=[(20,-386),(110,-410),(130,-490),(90,-530)],hl='faust',hr='faust',muetz=0,tasche=0,**{'px':0.,'py':0.,'lid':0.,**k})
# ------------------------------------------------------------------ very near
def nah_storch(c,lid=.4,px=0.,py=.6,auf=0.,j=0.,lw=5.4,schweiss=0.,br=0.,an=-1.,muetz=1):
    """one looks straight into the punch"""
    G=Tu(c,lw);c.save();c.translate(j,0);G.form([(glatt([(420,1200,0),(470,760),(400,470),(520,230),(960,150),(1400,230),(1520,470),(1450,760),(1500,1200,0)]),SW_)])
    for X,Y,R in((720,420,196),(1200,414,206)):
        E=ell(X,Y,R);G.form([(E,'#FFFFFF')]);G.form([(ell(X+px*R*.7,Y+py*R*.7,34),SW)])
        def d(): yy=Y-R+2*R*lid;G.f(pfad([(X-R*2,Y-R*2),(X+R*2,Y-R*2),(X+R*2,yy),(X-R*2,yy)]),SWD);G.strich([(X-R*1.2,yy),(X+R*1.2,yy)],lw,spitz=(1,1));G.strich([(X-R*.6,yy-30),(X,yy-38),(X+R*.6,yy-30)],lw*.7)
        G.clip(E,d);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(SW),Style=skia.Paint.kStroke_Style,StrokeWidth=lw));G.strich([(X-R*.7,Y+R*.96),(X,Y+R*1.2),(X+R*.7,Y+R*.98)],lw*.8);G.strich([(X-R*.5,Y+R*1.2),(X,Y+R*1.36),(X+R*.46,Y+R*1.2)],lw*.7)
    G.strich([(500,206+60*-an*0-br),(700,176-br),(890,250-br)] if an<0 else [(500,230-br),(700,160-br),(890,190-br)],lw*2.6,spitz=(.6,1));G.strich([(1030,250-br),(1220,170-br),(1430,206-br)] if an<0 else [(1030,190-br),(1220,154-br),(1430,226-br)],lw*2.6,spitz=(1,.6))
    o=auf*150;G.form([(glatt([(800,640+o*.3,0),(1120,640+o*.3,0),(1100,900+o),(1020,1000+o),(900,1000+o),(820,900+o)]),SBD)])
    if auf>.05: G.form([(glatt([(840,760,0),(1080,760,0),(1070,880+o*.8),(1000,930+o*.8),(920,930+o*.8),(850,880+o*.8)]),MU)])
    G.form([(glatt([(780,600),(860,520),(960,496),(1060,520),(1140,600),(1130,760),(1060,880,0),(960,906),(860,880,0),(790,760)]),SB)]);G.strich([(890,600),(900,640)],lw*1.2);G.strich([(1030,600),(1020,640)],lw*1.2);G.form([(glatt([(890,820,0),(1030,820,0),(1034,930,0),(886,930,0)]),'#A7B0B2')]);G.form([(ell(960,876,34),'#33363B')]);[G.f(ell(u,v,6),'#5B6167') for u in(908,1012) for v in(840,912)]
    if muetz: G.form([(glatt([(420,170,0),(380,-60,0),(1540,-60,0),(1500,170,0)]),UN)],[(pfad([(300,70),(1600,70),(1600,220),(300,220)]),GO)]);G.strich([(410,70),(960,86),(1510,70)],lw*.9);G.form([(glatt([(470,150,0),(960,120),(1450,150,0),(1500,214),(960,190),(420,214)]),'#23282E')])
    for u,v,k in((440,400,1.),(1490,330,1.2),(1470,560,.8),(500,640,.9)):
        if schweiss>0: y=v+(schweiss*60*k)%90;G.form([(glatt([(u,y-34,0),(u+17,y+4),(u,y+22),(u-17,y+4)]),'#BFE0EA')],lw=lw*.7)
    c.restore()
if __name__=='__main__':
    def f(c):
        storch(c,120,540,.62);storch(c,330,540,.62,auf=1.,ka=14,py=1.);[storch_lauf(c,560+i*210,540,.42,i,reck=i%2*.5) for i in range(4)];storch_staender(c,1400,540,.6);lama_staender(c,1610,540,.58);kroete_koffer(c,1820,540,.62)
        [lama_lauf(c,130+i*200,1040,.42,i,fl=1) for i in range(4)];[kroete_lauf(c,860+i*180,1040,.46,i) for i in range(4)];zwerg(c,1540,1040,.9);zwerg(c,1660,1040,.9,geht=.2,auf=1.);kellner(c,1820,1040,.62);teller(c,1740,820,9,3,4.6,1.);fisch(c,1500,840,.8);fisch(c,1640,700,.6,cl='#7F9AC4',hut=1);karte(c,1420,700,1.,-10,1);karte(c,1420,620,1.,8)
    import cv2;a=bild(f);b=np.hstack([bild(lambda c:nah_storch(c,.45)),bild(lambda c:nah_storch(c,.0,py=1.,schweiss=.6,an=1.,auf=.7))]);cv2.imwrite('/tmp/wer5.png',np.vstack([a,cv2.resize(b,(1920,540),interpolation=cv2.INTER_AREA)])[...,::-1])
