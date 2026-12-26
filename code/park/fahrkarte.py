"""fahrkarte.py: "Tickets, please". python3 fahrkarte.py 480 s1:0 ... -> /tmp/fa.jpg; 'all' -> /home/claude/test/fahrkarte.mp4
Two of them, one ticket, and somebody whose beak's the punch. All of it on one train"""
import haare as H
from haare import *
from wer5 import *
from ort5 import TX
TE=23.                                                              # how fast the meadow goes
def rk(n,z,cx,cy,f,sc=0.,sh=(0,0),lz=.9,hinten=None):
    """like kam, but one can see out of the window. sc: how far they've come"""
    b=B(n);a=B(n+'_a');L=B('gleis');h,w=b.shape[:2];cx=min(w-960/z-12,max(960/z+12,cx))+sh[0];cy=min(h-540/z-12,max(540/z+12,cy))+sh[1];fl=cv2.INTER_CUBIC if z>=1 else cv2.INTER_AREA;M=lambda dx,dy:np.float32([[z,0,960-(cx+dx)*z],[0,z,540-(cy+dy)*z]])
    bg=cv2.warpAffine(b,M(0,0),(1920,1080),flags=fl,borderMode=cv2.BORDER_REPLICATE);al=cv2.warpAffine(a,M(0,0),(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if al.min()<250: la=cv2.warpAffine(L,M(sc%2400,196),(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);q=al[...,None].astype(np.uint16);bg=((bg*q+la*(255-q))//255).astype(np.uint8)
    lw=4.6/z**lz
    def g(c): c.translate(960-cx*z,540-cy*z);c.scale(z,z);f(c,lw)
    return bild(g,bg)
def stoss(t): return 3. if t%24 in(0,1) or t%24 in(4,5) else 0.      # the joints in the rails
def blitz(G,x,y,r,v,n=8,a0=0.,a1=2*pi,w=1.2): [G.strich([pol((x,y),a,r+12*v),pol((x,y),a,r*1.35+24*v)],G.lw*w) for a in np.linspace(a0,a1,n+1)[:-1]]
# ------------------------------------------------------------------ 1 on time
def s1(T): return kam('gleis',1.0,1500,575,lambda c,lw:zug_seite(c,900+T*66,lw,T))
# ------------------------------------------------------------------ 2 second class
SY=772
def reisende(c,lw,px=0.,py=0.,lid=.4,ohne=(),dy=0.,heft=1):
    q=dict(px=px,py=py,lid=lid,lw=lw)
    for n,f in dict(w=lambda:walross(c,520,SY-14+dy,.66,**q),i=lambda:igel(c,730,SY-18+dy,.80,**q),s=lambda:strauss(c,935,SY-14+dy,.68,heft=heft,**q),h=lambda:haarball(c,1140,SY-22+dy,.60,1,lw),m=lambda:maus(c,1300,SY-18+dy,.92,**q)).items(): n in ohne or f()
def brot(c,x,y,lw,a=0.,biss=0): c.save();c.translate(x,y);c.rotate(a);G=Tu(c,lw);G.form([(glatt([(-46,10,0),(-40,-22),(0,-34),(40,-22),(46,10,0)]),'#D9A860')]);G.form([(glatt([(-52,8,0),(-30,20),(-6,10),(18,22),(40,10),(54,8,0),(52,0,0),(-52,0,0)]),'#8FB34C')]);G.form([(glatt([(-46,14,0),(46,14,0),(42,34),(-42,34)]),'#D9A860')]);c.restore()
def zwei(c,lw,dy=0.,q={},k={},be=1): kroete_sitz(c,1500,SY-14+dy,.70,0,lw=lw,**{'px':.2,'py':.1,'lid':.4,'ar':KB['ar'],'hr':'haengt',**k});a,b=ks(q);lama_f(c,1770,SY-14+dy,.60,{'px':.2,'py':.1,'lid':.45,'cu':.2,**a},lw=lw,**b)
def tuer_links(c,lw,u,x=52,y0=244,y1=930,w=226,cl='#7F9786',nach='#5E5068'):
    """the door on the left. u: how far it's open"""
    if u<=0: return
    G=Tu(c,lw);G.form([(pfad([(x,y0),(x+w,y0),(x+w,y1),(x,y1)]),nach)]);k=lerp(w,50,u);G.form([(glatt([(x,y0,0),(x+k,y0+36*u,0),(x+k,y1+46*u,0),(x,y1,0)]),cl)]);G.form([(glatt([(x+k*.22,y0+56+8*u,0),(x+k*.78,y0+56+24*u,0),(x+k*.78,y0+280+30*u,0),(x+k*.22,y0+280+20*u,0)]),'#C9DAD6')],lw=lw*.8)
def s2(T):
    t=two(T);d=stoss(T);AU,RE,HO,BL=62,70,80,92;kau=(T//7)%2 if T<BL else 0
    P=Sp(dict(x=60.,hals=[(8,-420),(70,-440),(150,-420),(220,-400),(280,-380)],ka=16.,lid=.4),[(RE,dict(x=230.),6,'soft'),(HO,dict(x=330.,hals=[(8,-420),(34,-480),(-2,-560),(14,-640),(34,-690)],ka=0.),6,'pop')]).at(t)
    def f(c,lw):
        G=Tu(c,lw);tuer_links(c,lw,lin(AU,AU+4,T));bank(c,390,2590,SY,lw);seh=T>=BL;reisende(c,lw,px=-1. if seh else 0.,py=-.3 if seh else .1,lid=.15 if seh else .45,dy=-d)
        zwei(c,lw,-d,dict(h_px=.9 if not seh else -1.,h_py=-.3,h_dr=.6 if not seh else -.4,h_lid=.4 if not seh else .1),dict(mund=.32*kau if not seh else 0.,px=.2 if not seh else -1.,py=.3 if not seh else -.3,lid=.45 if not seh else .1,ar=[(120,-112),(190,-90),(170,-150),(96,-150)],hr='faust',har=pi,vorn=2));brot(c,1500+.70*70,SY-14-.70*158-d,lw,-14)
        T>=RE-4 and storch(c,P['x'],985,1.0,hals=P['hals'],ka=P['ka'],lid=P['lid'],px=.9,py=.2,lw=lw,be=None if T<RE or T>=HO else [[(-24,-196),(-44,-110),(-26,-8)],[(26,-196),(90,-170),(110,-60)]])
    return rk('abteil',.94,1120,610,f,T*TE)
# ------------------------------------------------------------------ 3 ka-chunk
def s3(T):
    i=T//20;v=T%20;ZU=8;auf=0. if v>=ZU else 1.;bg=('glut2','glut','glut2')[i]
    def f(c,lw):
        lw=5.4;G=Tu(c,lw);X,Y=1290,560
        kx,ky=X+(0 if v<ZU else 2),Y+40;a=(-6,8,-12)[i]
        [lambda:arm(G,[(2050,1000),(1800,900),(1500,740)],[90,80,60],'#A3908B','flach',ha=pi+.4,offen=0,hs=3.),lambda:arm(G,[(2050,300),(1800,420),(1530,560)],[60,56,46],'#5E5468','flach',ha=pi-.2,offen=0,hs=3.),lambda:arm(G,[(1960,1100),(1760,980),(1480,690)],[44,40,34],'#E8CDA9','faust',ha=pi+.5,offen=0,hs=2.6)][i]()
        karte(c,kx,ky,2.6,a,int(v>=ZU),lw,cl=('#F3E3B8','#D6E4DC','#F0D3C4')[i],hg='#33363B' if v<ZU+1 else ('#C4DBD0','#E9B79F','#C4DBD0')[i]);c.save();c.translate(X-34*0-560*1.02,Y-60);c.scale(2.75,2.75);g=Tu(c,lw/2.75);o=auf
        c.save();c.rotate(20*o);g.form([(glatt([(14,10,0),(120,14),(196,20,0),(200,28,0),(110,32),(10,34,0)]),SBD)]);c.restore();g.form([(schlauch([(-20,20),(-70,90),(-80,240)],[34,30,34]),SW_)]);g.form([(glatt([(-46,6),(-48,-34),(-14,-60),(34,-52),(50,-20),(44,22),(8,40),(-30,34)]),SW_)]);c.save();c.rotate(-13*o);g.form([(glatt([(26,-24,0),(110,-6),(206,10,0),(208,24,0),(110,20),(24,18,0)]),SB)]);g.strich([(56,-2),(76,2)],g.lw*.8);g.form([(glatt([(190,4,0),(214,8,0),(214,28,0),(190,26,0)]),'#A7B0B2')],lw=g.lw*.8);c.restore();auge(g,-6,-28,22,.9,.3,.45,0,SWD,pu=.2);auge(g,32,-30,23,.9,.3,.45,0,SWD,pu=.2);kappe(g,6,-54,.80,-4);c.restore()
        if ZU<=v<ZU+5: blitz(G,kx-30,ky+6,150,v-ZU,10,w=1.3)
        if v>=ZU: w=v-ZU;G.form([(ell(kx-90+w*3,ky+90+w*w*3.2,26,20+6*sin(w)),('#F3E3B8','#D6E4DC','#F0D3C4')[i])],lw=lw*.8)
    return kam(bg,1.,960,540,f,(0,0) if not ZU<=v<ZU+3 else ((-1)**v*9,6),lz=1)
# ------------------------------------------------------------------ 4 one ticket, two of them
def s4(T):
    t=two(T);d=stoss(T);CH=(6,40,74);KAP,LE,ZE,AN=14,34,52,72;zuck=max([1-.5*(T-h) for h in CH if 0<=T-h<2] or [0]);auf=T>=KAP
    k=Sp(dict(px=-1.,py=0.,lid=.1,cu=-.3,al=KB['al'],hl='haengt',ar=KB['ar'],hr='haengt',hal=None),[(KAP,dict(ar=[(134,-122),(230,-190),(240,-330),(110,-396)],hr='faust',px=.1,py=-1.),4,'pop'),(KAP+14,dict(px=1.,py=-.4,ar=[(134,-122),(220,-160),(240,-250),(206,-300)],lid=.35,cu=.8),4,'pop'),(ZE+8,dict(lid=0.,cu=-.8,py=-.2),2),(AN,dict(px=-1.,py=-.2,lid=.05),2)]).at(t)
    q=Sp(dict(h_px=-1.,h_py=.1,h_lid=.1,h_cu=0.,h_mund=0.,h_br=0.,al=[(-64,-236),(-142,-210),(-158,-120),(-104,-58)],ar=[(64,-236),(142,-210),(158,-120),(104,-58)],hl='haengt',hr='haengt'),[(LE,dict(h_px=-.8,h_py=.6,h_lid=.2),2),(LE+6,dict(al=[(-64,-236),(-150,-220),(-130,-130),(-50,-130)],ar=[(64,-236),(150,-220),(130,-150),(50,-170)],hl='flach',hr='flach',h_px=0.,h_py=1.),3,'pop'),(LE+12,dict(al=[(-64,-236),(-150,-200),(-120,-100),(-40,-60)],ar=[(64,-236),(150,-200),(120,-90),(40,-100)]),2),(ZE,dict(al=[(-64,-236),(-150,-190),(-210,-200),(-250,-260)],ar=[(64,-236),(150,-190),(210,-200),(250,-260)],hl='offen',hr='offen',h_cu=-1.4,h_px=0.,h_py=.1,h_lid=0.,h_br=10.),4,'pop'),(AN+2,dict(h_px=-1.,h_py=-.3),2)]).at(t)
    hx,hy=k['ar'][-1][:2]
    def f(c,lw):
        bank(c,390,2590,SY,lw);zwei(c,lw,-d-9*zuck,q,{**k,'vorn':2,'muetz':0 if auf else 1});X,Y=1500+.70*hx,SY-14-d+.70*hy
        if KAP<=T<KAP+14: G=Tu(c,lw);karte(c,1504,SY-14-.7*344-d,.62,-4,0,lw);muetze(G,X+8,Y-6,.44,-8)
        elif T>=KAP+14: karte(c,X+6,Y-30,.72,-10,0,lw);muetze(Tu(c,lw),1504,SY-14-.7*318-d,.42,-5)
        if T>=ZE+4:
            G=Tu(c,lw)
            for (u,v),o in zip(((1690,340),(1862,352),(1700,420),(1420,540),(1590,556)),(0,5,9,3,8)): y=v+((T+o)*3)%36;G.form([(glatt([(u,y-13,0),(u+7,y+2),(u,y+9),(u-7,y+2)]),'#BFE0EA')],lw=lw*.7)
    return rk('abteil',1.72,1640,590,f,900+T*TE,(0,0))
# ------------------------------------------------------------------ 5 nobody here but the furniture
HO_=[(8,-420),(34,-480),(-2,-560),(14,-640),(34,-690)]
def kahl(c,x,y,s,lw): G=Tu(c,lw);[G.strich([(x+u*s,y),(x+(u*1.7)*s,y-26*s),(x+(u*2.4+8)*s,y-34*s)],lw*.8,spitz=(1,.5)) for u in(-8,2,12)]
def s5(T):
    t=two(T);d=stoss(T);NI,CH,HOCH,DR,AB_,GE,ZUR=18,30,38,50,62,84,112
    S_=Sp(dict(x=900.,hals=HO_,ka=0.,auf=0.,px=.9,py=.5,lid=.42,ar=[(20,-386),(70,-320),(66,-250),(36,-214)],hr='haengt'),[(4,dict(x=1130.),8,'soft'),(NI,dict(hals=[(8,-420),(50,-470),(110,-500),(150,-460),(176,-400)],ka=24.,auf=1.),6,'soft'),(CH,dict(auf=0.),1),(HOCH,dict(hals=HO_,ka=0.),5,'soft'),(DR,dict(px=1.,py=.0,lid=.25),2),(AB_-6,dict(ar=[(20,-386),(110,-470),(130,-640),(60,-740)],hr='faust'),4,'hau'),(AB_,dict(ar=[(20,-386),(200,-420),(380,-560),(520,-700)]),4,'hau'),(AB_+8,dict(ar=[(20,-386),(70,-320),(66,-250),(36,-214)],hr='haengt',lid=.5),4)]).at(t if not CH-1<=T<CH+2 else T);ohne=T>=AB_-4;geh=T>=GE;x=S_['x']+(max(0,T-GE)*26 if geh else 0);LXX=1790
    k=Sp(dict(px=-.8,py=-.8,lid=.1,cu=0.,ar=[(120,-112),(150,-60),(150,-30),(120,-10)],al=[(-120,-112),(-190,-150),(-220,-240),(-200,-316)],hl='faust'),[(HOCH+4,dict(px=.0,lid=.3,al=KB['al'],hl='haengt',cu=.5),4),(DR+4,dict(px=1.,py=-.2,lid=.1,cu=-.4),2),(GE+16,dict(cu=.6,lid=.4),3),(ZUR,dict(cu=-1.,lid=0.),2)]).at(t);l=Sp(dict(px=0.,py=0.,lid=0.,cu=0.),[(DR+8,dict(px=-.7),2),(AB_+4,dict(px=0.,py=-1.),2),(AB_+12,dict(py=0.),2),(GE+10,dict(px=.9),2),(GE+18,dict(px=0.,cu=.8,lid=.3),2),(ZUR-2,dict(px=1.,lid=0.,cu=-1.4),2)]).at(t)
    def f(c,lw):
        G=Tu(c,lw);bank(c,390,2590,SY,lw);kroete_sitz(c,1500,SY-14-d,.70,0,lw=lw,**{'hr':'haengt',**k,'vorn':1});hx,hy=k['al'][-1][:2];karte(c,1500+.7*hx-26,SY-14-d+.7*hy-6,.72,8,int(T>=CH),lw,hg='#7F9C94') if T<HOCH+4 else None
        lama_staender(c,LXX,1000,.64,lw,k={**l});T>=AB_ and kappe(G,LXX+96,1000-20*.64-430*.64-4,.80,6)
        if T<GE+18 : storch(c,x,1000,1.0,lw=lw,muetz=0 if ohne else 1,be=None if not geh else SL[(t//4)%4]['be'],**{n:S_[n] for n in('hals','ka','auf','px','py','lid','ar','hr')});ohne and kahl(c,x+38,1000-752,1.,lw)
        if T>=ZUR:
            u=EA['pop'](lin(ZUR,ZUR+6,T));X=lerp(2700,2160,u);G.form([(schlauch([(2800,560),(2560,500),(X+130,470),(X+30,392)],[22,18,17,17]),SW_)]);c.save();c.translate(X,380);c.scale(-1.15,1.15);g=Tu(c,lw/1.15);g.form([(glatt([(14,10,0),(120,14),(196,20,0),(200,28,0),(110,32),(10,34,0)]),SBD)]);g.form([(glatt([(-46,6),(-48,-34),(-14,-60),(34,-52),(50,-20),(44,22),(8,40),(-30,34)]),SW_)]);g.form([(glatt([(26,-24,0),(110,-6),(206,10,0),(208,24,0),(110,20),(24,18,0)]),SB)]);g.form([(glatt([(190,4,0),(214,8,0),(214,28,0),(190,26,0)]),'#A7B0B2')],lw=g.lw*.8);auge(g,-6,-28,22,1.,.1,0.,0,SWD,pu=.2);auge(g,32,-30,23,1.,.1,0.,0,SWD,pu=.2);c.restore();kahl(c,X-4,380-64,1.1,lw)
        if CH<=T<CH+4: blitz(G,1500+.7*hx-26,SY-14+.7*hy,60,T-CH,8)
        if T>=ZUR+4: [G.form([(glatt([(u,y-15,0),(u+8,y+2),(u,y+10),(u-8,y+2)]),'#BFE0EA')],lw=lw*.7) for u,y in((LXX-70,540+(T*4)%50),(LXX+72,520+(T*4+20)%50))]
    return rk('abteil',1.05,1640,605,f,1200+T*TE,ruck(T,CH,9,.5) if CH<=T<CH+8 else (0,0))
# ------------------------------------------------------------------ 6 is it
def s6(T):
    if T<26: lid=Sp(dict(lid=.05),[(8,dict(lid=.6),3,'soft')]).at(two(T))['lid'];return kam('glut',1.,960,540,lambda c,lw:nah_storch(c,lid,0.,0.,muetz=0),lz=1)
    v=T-26;k=dict(px=0.,py=0.,lid=1. if 16<=v<19 else 0.,cu=-.6,br=4.)
    def f(c,lw): gross(c,k,umhang=0);G=Tu(c,5.4);y=(v*7)%150;[G.form([(glatt([(u,yy-34,0),(u+17,yy+4),(u,yy+22),(u-17,yy+4)]),'#BFE0EA')],lw=4.) for u,yy in((600,430+y),(1330,500+y*.8))]
    return kam('glut2',1.,960,540,f,lz=1)
# ------------------------------------------------------------------ 7 off
def s7(T):
    t=two(T);d=stoss(T);W1=5;S1=12;ZW=44;zx=60+(T-ZW)*9 if T<ZW+34 else 60+34*9;TI=ZW+42
    def f(c,lw):
        G=Tu(c,lw);T>=ZW-6 and tuer_links(c,lw,1.);bank(c,390,2590,SY,lw);hin=1. if T<ZW+10 else -1.;reisende(c,lw,px=hin if T<TI-4 or T>TI+14 else -1.,py=-.2 if T<ZW+10 else .8,lid=.05 if T<ZW else .3,dy=-d)
        if T<W1: kroete_sitz(c,1500,SY-14,.70*(1),0,lw=lw,px=0,py=0,lid=0.,br=14.,cu=-1.,sq=.78,ar=KB['ar'],hr='haengt');lama_staender(c,1790,1000,.64,lw,k=dict(br=14.,cu=-1.5,px=1.))
        elif T<W1+7: v=(T-W1+1)/7.;n=max(2,min(4,1+int(v*4)));wisch(G,[(1500,700),(1800,560),(2300,640),(3100,600)][:n],[50,96,120,70][:n],KRO,4);wisch(G,[(1790,760),(1980,420),(2400,430),(3100,480)][:n],[50,100,120,60][:n],LA,4)
        if T>=W1 and T<W1+40:                                    # what he was carrying comes down
            v=T-W1;y=min(960,430+v*v*4.);c.save();c.translate(1700,y);c.rotate(min(90,v*9));G.form([(glatt([(-40,-60,0),(0,-90),(40,-60,0),(66,30),(60,130,0),(0,140),(-64,128,0),(-66,30)]),'#B98A5E')]);c.restore();y2=min(985,470+max(0,v-2)**2*4.);kappe(G,1870+v*4 if v<16 else 1934,y2,.80,v*14 if y2<985 else 0)
        elif T>=W1+40: kappe(G,1934,985,.80,0);c.save();c.translate(1700,960);c.rotate(90);G.form([(glatt([(-40,-60,0),(0,-90),(40,-60,0),(66,30),(60,130,0),(0,140),(-64,128,0),(-66,30)]),'#B98A5E')]);c.restore()
        if S1<=T<S1+14: storch_lauf(c,1500+(T-S1)*130,1010,1.0,(T-S1)//2,lw,reck=1.2,muetz=0)
        if T>=ZW: zwerg(c,zx,1010,.92,geht=(T/8.) if T<ZW+34 else None,px=.9,py=0. if T<ZW+36 else -.7,lid=.42,auf=1. if TI-5<=T<TI else 0.,arm_=int(T>=ZW+36),lw=lw);T>=ZW+36 and karte(c,470,944,.6,-20,int(T>=TI),lw,hg='#C98A6E');arm(G,[(430,700),(400,780),(430,880),(458,926)],15,'#A3908B','flach',offen=0,hs=.8) if T>=ZW+36 else None
        if TI<=T<TI+4: blitz(G,476,944,40,(T-TI)*.6,7,w=.9)
    return rk('abteil',.94,1120,610,f,2200+T*TE,ruck(T,W1,10,.35))
# ------------------------------------------------------------------ 8 soup of the day
def tisch(c,x,lw,suppe=1,G=None):
    G=Tu(c,lw);G.form([(schlauch([(x,760),(x,985)],10),'#8A5E42')]);G.form([(glatt([(x-150,742,0),(x+150,742,0),(x+166,858,0),(x+120,840),(x+80,862,0),(x+40,842),(x,866,0),(x-40,842),(x-80,862,0),(x-120,840),(x-166,858,0)]),'#F7F3EA')]);G.form([(ell(x,744,150,17),'#F7F3EA')]);suppe and (G.form([(glatt([(x-46,722,0),(x+46,722,0),(x+30,744),(x-30,744)]),'#C6D6DC')]),G.form([(ell(x,722,46,8),'#C9705A')],lw=lw*.8))
def s8(T):
    t=two(T);L1,S1=10,28;ST=56;SE=70;ZW=78;TI=112;KR=118;dr=lambda a:math.exp(-max(0,T-a)*.05);wild=0. if T<L1+6 else (1.1 if T<ST else 1.1*math.exp(-(T-ST)*.16));turm=T<KR
    k=Sp(dict(px=.2,py=.2,lid=.45,ro=0.,fuss=0.,br=0.,mund=0.,al=[(-80,-240),(-140,-250),(-150,-330),(-120,-400)],ar=[(80,-240),(120,-190),(116,-130)]),[(L1+5,dict(px=0.,py=-1.,lid=0.,br=8.,ro=-12.,fuss=.6,ar=[(80,-240),(150,-230),(190,-280)]),3,'pop'),(S1+7,dict(ro=13.,ar=[(80,-240),(140,-170),(190,-140)]),3,'pop'),(ST,dict(ro=0.,fuss=0.),4),(SE,dict(lid=.7,br=0.,py=0.,px=0.,mund=.4,ar=[(80,-240),(110,-190),(80,-140)]),4),(SE+12,dict(mund=0.,lid=.4),3),(ZW+24,dict(px=-.9,py=1.,lid=.2),2),(TI-2,dict(al=[(-80,-240),(-130,-200),(-140,-130),(-90,-80)],lid=.35),3,'pop'),(KR+2,dict(px=-.6,py=-.8,lid=0.,br=10.),2),(KR+18,dict(px=0.,py=.2,lid=.6,br=0.),3)]).at(t);X=1130
    def f(c,lw):
        G=Tu(c,lw);[tisch(c,x,lw) for x in(500,1740,2180)]
        if L1<=T<L1+16: kroete_lauf(c,-250+(T-L1)*190,1010,.72,(T-L1)//2,lw);lama_lauf(c,-620+(T-L1)*190,1000,.66,(T-L1)//2,lw,fl=1)
        hx,hy=k['al'][-1];kellner(c,X,1010,.92,lw=lw,**k);r=math.radians(k['ro']);bx,by=X+.92*(hx*cos(r)-hy*sin(r)),1010+.92*(hx*sin(r)+hy*cos(r))
        if turm: teller(c,bx,by-6,9,T,lw,wild) if T<TI-2 else [teller(c,bx-40+10*sin(i),lerp(1010-.92*400-6-i*17,1010-.92*400-i*17,1)+max(0,T-TI+2)**2*7.,1,T,lw) for i in range(9)]
        else: R=random.Random(4);[G.form([(glatt([(u-22,v,0),(u+R.uniform(-10,12),v-R.uniform(16,30),0),(u+24,v+2,0),(u+4,v+10,0)]),'#F7F3EA')],lw=lw*.8) for u,v in((X-210+R.uniform(0,300),R.uniform(1012,1070)) for _ in range(17))];KR<=T<KR+5 and blitz(G,X-90,1010,90,T-KR,7,-pi,0.)
        if S1<=T<S1+18: storch_lauf(c,-300+(T-S1)*175,1020,1.0,(T-S1)//2,lw,reck=.7,muetz=0)
        if T>=ZW: g=T<ZW+30;zwerg(c,250+min(30,T-ZW)*22,1050,.92,geht=T/8. if g else None,px=.9,py=0. if g else -.9,lid=.42,arm_=int(not g),auf=0.,lw=lw)
    return rk('speise',1.0,1130,615,f,300+T*TE,ruck(T,KR,12,.3))
# ------------------------------------------------------------------ 9 five doors
CR=[(0,9,-1,1,'b'),(9,10,-1,1,'s'),(26,9,0,3,'b'),(37,10,2,4,'s'),(50,9,4,1,'k'),(53,9,3,0,'l'),(64,10,4,2,'s'),(78,9,1,4,'l'),(82,9,0,3,'k'),(90,10,3,0,'s'),(103,9,3,0,'b'),(103,9,0,3,'s')]
AL,ZUU,SL_=126,156,168
def tx(i): return TX[i]+120 if 0<=i<5 else (-260 if i<0 else 2860)
def s9(T):
    t=two(T);offen=[0.]*5
    for a,d,i,j,w in CR:
        if 0<=i<5 and a-2<=T<a+5: offen[i]=1.
        if 0<=j<5 and a+d-4<=T<a+d+2: offen[j]=1.
    if 118<=T<122: offen=[.0]*5
    if AL<=T<ZUU: offen=[1.]*5
    if SL_-2<=T<SL_+12: offen[1]=1.
    if SL_+4<=T<SL_+18: offen[0]=1.
    bal=[(4 if (T//2)%2 else -4) if any(0<=T-(a+d+2)<4 for a,d,i,j,w in CR if j==n) else 0 for n in range(5)]
    def f(c,lw):
        G=Tu(c,lw)
        if AL<=T<ZUU:                                              # who's in there
            v=T-AL;px=-1. if v<8 else 1. if v<16 else 0.
            for n in range(5):
                x=TX[n];c.save();c.clipPath(pfad([(x,257),(x+240,257),(x+240,950),(x,950)]),skia.ClipOp.kIntersect,True);q=dict(px=px,py=0.,lid=.1,lw=lw)
                if n==0: c.save();c.translate(x+110,470);c.scale(.72,.72);lama_kopf_f(Tu(c,lw/.72),0,0,0,1.,px=px,py=0.,lid=.05,hals=(schlauch([(0,60),(-20,300),(-60,800)],[46,60,80]),pfad([(-28,40),(28,40),(-20,800),(-90,800)])));c.restore()
                elif n==1: kroete(c,x+120,960,.74,lw=lw,px=px,py=0.,lid=.05)
                elif n==2: storch(c,x+84,985,.86,lw=lw,px=px,lid=.2,muetz=0)
                elif n==3: walross(c,x+120,800,.74,**q);G2=Tu(c,lw);G2.form([(glatt([(x+64,566,0),(x+80,500),(x+150,470),(x+240,520),(x+260,590),(x+212,560),(x+176,572,0),(x+120,552)]),'#7F9AC4')])
                else: kellner(c,x+120,960,.82,**q)
                c.restore()
        for n in range(5):
            x=TX[n]+bal[n];u=offen[n];w=lerp(240,46,u);G.form([(glatt([(x,258,0),(x+w,258+34*u,0),(x+w,950+34*u,0),(x,950,0)]),'#C7A0A8')]);k=w/240.;[G.form([(glatt([(x+34*k,y0+20*u,0),(x+206*k,y0+30*u,0),(x+206*k,y1+30*u,0),(x+34*k,y1+20*u,0)]),'#B88F9A')],lw=lw*.7) for y0,y1 in((300,560),(620,900))];G.form([(ell(x+222*k,600+20*u,8*max(.4,k),8),GO)],lw=lw*.8)
        for a,d,i,j,w in CR:
            if a<=T<a+d:
                v=(T-a)/(d-1.);x=lerp(tx(i),tx(j),v);r=j>i;c.save();(v<.16 and 0<=i<5) and c.clipPath(pfad([(TX[i]-10,240),(TX[i]+250,240),(TX[i]+250,1100),(TX[i]-10,1100)]),skia.ClipOp.kIntersect,True);(v>.84 and 0<=j<5) and c.clipPath(pfad([(TX[j]-10,240),(TX[j]+250,240),(TX[j]+250,1100),(TX[j]-10,1100)]),skia.ClipOp.kIntersect,True);n=T-a;sg=1 if r else -1
                if w in 'bl': lama_lauf(c,x-(110*sg if w=='b' else 0),1040,.62,n,lw,fl=int(r))
                if w in 'bk': kroete_lauf(c,x+(150*sg if w=='b' else 0),1060,.68,n,lw,fl=int(not r))
                if w=='s': storch_lauf(c,x,1050,.92,n,lw,reck=.5,muetz=0,fl=int(not r))
                c.restore();[G.strich([(x-sg*(260+k*30),700+k*70),(x-sg*(520+k*60),700+k*70)],lw,'#FFFFFF',(.1,.1)) for k in range(4)]
        if T>=SL_:
            v=T-SL_;n=v//8;st=v>=34;u=n%2
            if v<40:
                xs=TX[1]+150+min(n,4)*104;kroete_schleich(c,xs+190,1070,.68,1-u,lw,px=.9 if not st else -1.,py=0.,lid=.3 if not st else 0.,br=0. if not st else 12.);lama_schleich(c,xs-10,1050,.62,u,lw,fl=1,h_px=-.8 if v<30 else .9,h_lid=.35 if v<30 else 0.,h_br=0. if v<30 else 12.);v>=6 and storch(c,xs-290,1056,.92,lw=lw,muetz=0,px=.9,lid=.5,be=[[(-24,-196),(-44,-110),(-26,-8)],[(26,-196),(100,-230),(110,-130)]] if u else None,al=[(-20,-380),(40,-330),(110,-330),(150,-300)],ar=[(20,-386),(90,-350),(160,-350),(200,-310)],hal=pi*.45,har=pi*.45,ro=4)
            elif v<48: w_=(v-39)/8.;k=max(2,min(4,1+int(w_*4)));xs=TX[1]+150+4*104;wisch(G,[(xs,800),(xs+500,760),(xs+1000,820),(2900,800)][:k],[40,90,110,60][:k],LA,4);wisch(G,[(xs+190,960),(xs+600,920),(xs+1100,960),(2900,960)][:k],[40,80,90,50][:k],KRO,4);storch(c,xs-290,1056,.92,lw=lw,muetz=0,px=1.,lid=0.,br=8.)
            elif v<60: storch_lauf(c,TX[1]+276+(v-48)*170,1050,.92,v,lw,reck=1.,muetz=0)
    return kam('gang',.935,1330,592,f)
# ------------------------------------------------------------------ 10 nobody hurries in here
def s10(T):
    t=two(T);x=-200+T*13.;u=(T//14)%2;zz=(T//18)%2
    def f(c,lw):
        G=Tu(c,lw);bank(c,560,2140,790,lw,'#C9B98E','#B8A678');fisch(c,820,776,.94,py=.7 if not 620<x<1100 else -.3,px=0. if not 620<x<1100 else (-.8 if x<840 else .8),lw=lw,flosse=.5*zz);fisch(c,1240,776,.80,cl='#7F9AC4',hut=1,py=.7,lw=lw,flosse=.5*(1-zz));fisch(c,1720,780,1.02,cl='#C9705A',py=.7 if not 1500<x<2000 else -.3,px=0. if not 1500<x<2000 else (-.8 if x<1740 else .8),lw=lw,flosse=.5*zz)
        c.save();c.translate(x+640,620+14*sin(T*.1));c.rotate(78);kroete_h(c,0,0,.60,lw=lw,steh=1,**(dict(be=[[(-62,-20),(-150,-10),(-170,50),(-130,90)],[(66,-20),(150,-10),(170,50),(130,90)]],al=[(-110,-120),(-190,-150),(-190,-240),(-120,-290)],ar=[(110,-120),(190,-150),(190,-240),(120,-290)]) if u else dict(be=[[(-50,-20),(-56,60),(-50,120),(-44,170)],[(50,-20),(56,60),(50,120),(44,170)]],al=[(-90,-160),(-60,-260),(-40,-350),(-24,-420)],ar=[(90,-160),(60,-260),(40,-350),(24,-420)],hl='flach',hr='flach')));c.restore()
        c.save();c.translate(x+60,800+16*sin(T*.1+1));c.rotate(64);lama(c,0,0,.54,lw=lw,fl=1,h_px=-.6,h_lid=.2,h_cu=-1.,h_mund=0.,h_a=50.,geht=T/34.,al=[(-50,-236),(-150,-250+80*u),(-230,-230+140*u),(-290,-250+220*u)],ar=[(70,-256),(-40,-270+90*(1-u)),(-140,-280+150*(1-u)),(-210,-300+240*(1-u))],hl='flach',hr='flach');c.restore()
        xs=x-420;p=SL[(T//12)%4];storch(c,xs,1040,.92,be=p['be'],hals=[(8,-420),(20,-560),(-6,-700),(16,-860),(20,-985)],lw=lw,muetz=0,px=.9,py=.6,lid=.45,al=[(-20,-380),(-90,-400),(-150,-360),(-170,-300)],ar=[(20,-386),(90,-420),(150,-390),(190,-330)])
        R=random.Random(7)
        for i in range(16): a=R.uniform(-300,560);y=1000-((T*R.uniform(4,7)+R.uniform(0,900))%860);G.c.drawPath(ell(x+a*.9-60,y,R.uniform(6,16)),skia.Paint(AntiAlias=True,Color=col('#FFFFFF'),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.8))
        fisch(c,lerp(2700,900,T/130.),420+20*sin(T*.09),.5,cl='#E0B24C',px=-.6,py=0.,blatt_=0,lw=lw,flosse=sin(T*.5))
    return rk('aqua',.96,1230,606,f,600+T*TE)
# ------------------------------------------------------------------ 11 the last one
TL=(262,238,668,956)
def blatt_tuer(c,lw,loch,zit=0.,raus=0):
    G=Tu(c,lw);x0,y0,x1,y1=TL;c.save();c.translate(zit,0)
    if raus: c.save();c.clipPath(ell(465,470,150),skia.ClipOp.kDifference,True)
    G.form([(pfad([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]),'#A9825F')]);[G.strich([(x,y0),(x+1,y1)],lw*.7,spitz=(1,1)) for x in range(330,660,68)];[G.form([(glatt([(x0+6,y,0),(x1-6,y,0),(x1-6,y+44,0),(x0+6,y+44,0)]),'#8E6A4C')]) for y in(290,840)];G.form([(ell(634,610,13),GO)])
    if raus: c.restore();G.c.drawPath(ell(465,470,150),skia.Paint(AntiAlias=True,Color=col(SW),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*1.6))
    else: [G.form([(ell(*pol((465,470),-pi/2+i*2*pi/12.,150),15),'#423846')],lw=lw*.9) for i in range(loch)]
    c.restore()
def s11(T):
    t=two(T);RE,ZU,LO,RA,KO=4,18,52,120,132;loch=int(min(12,max(0,(T-LO)//5+1))) if T>=LO else 0;ch=T>=LO and (T-LO)%5==0 and T<LO+60;zit=5 if ch else 0
    k=Sp(dict(px=-1.,py=-.2,lid=0.,br=10.,cu=-1.,mund=0.),[(ZU+14,dict(lid=.6,br=0.,mund=.4,px=0.,cu=.2),3),(LO,dict(lid=0.,br=12.,mund=0.,px=-1.,cu=-1.),2,'pop')]).at(t)
    def f(c,lw):
        G=Tu(c,lw)
        if T<RE+6: tuer_links(c,lw,1.,262,238,956,406,'#A9825F','#6E5A6E')
        else: blatt_tuer(c,lw,loch,zit if T<RA else 0,int(T>=RA))
        if RE<=T<RE+8 and T<ZU: v=T-RE;lama_lauf(c,420+v*70,1010,.62,v//2,lw,fl=1);kroete_lauf(c,600+v*80,1030,.68,v//2,lw)
        elif T>=RE+8:
            an=T<LO+3
            if an: X=760;kroete(c,X+130,1026,.68,lw=lw,fl=1,ro=12,dr=.4,al=[(-110,-130),(-60,-210),(40,-240),(150,-250)],ar=[(110,-130),(170,-180),(200,-200),(230,-220)],hl='flach',hr='flach',**{**k,'px':-k['px']});lama(c,X+330,1006,.62,lw=lw,ro=-12,h_px=k['px'],h_py=k['py'],h_lid=k['lid'],h_br=k['br'],h_cu=k['cu'],h_mund=k['mund'],al=[(-50,-236),(-170,-290),(-270,-310),(-350,-320)],ar=[(70,-256),(-60,-250),(-200,-260),(-300,-250)],hl='flach',hr='flach')
            else: u=EA['raus'](lin(LO+3,LO+16,T));b=T<LO+16;kroete(c,lerp(890,1590,u),1026,.68,lw=lw,px=-1.,py=-.2,lid=0.,br=10.,cu=-1.,dr=-.5,al=[(-120,-112),(-150,-60),(-120,-30),(-70,-60)],ar=[(120,-112),(150,-60),(120,-30),(70,-60)],hr='haengt') if not b else kroete_lauf(c,lerp(890,1590,u),1030,.68,(T-LO)//2,lw);lama(c,lerp(1090,1790,u),1006,.62,lw=lw,h_px=-1.,h_py=.1,h_lid=0.,h_br=12.,h_cu=-1.4,h_kx=0.,nx=20,al=[(-50,-236),(-70,-160),(-90,-120),(-120,-150)],ar=[(70,-256),(60,-170),(20,-120),(-60,-140)]) if not b else lama_lauf(c,lerp(1090,1790,u),1006,.62,(T-LO)//2,lw,fl=1)
        if RE+6<=T<RE+10: blitz(G,470,600,260,T-RE-6,9)
        if ch or (T-LO)%5==1 and LO<=T<LO+60: i=loch-1;p=pol((465,470),-pi/2+i*2*pi/12.,150);blitz(G,p[0],p[1],30,2,6,w=.9)
        if T>=RA and T<RA+14: v=T-RA;y=min(960,470+v*v*5.);c.save();c.translate(480+v*9,y);c.rotate(v*6);G.form([(ell(0,0,148,148 if y<960 else 40),'#A9825F')]);[G.strich([(u_,-140+abs(u_)*.6),(u_,140-abs(u_)*.6)],lw*.7,spitz=(1,1)) for u_ in(-68,0,68)] if y<960 else None;c.restore()
        elif T>=RA+14: G.form([(ell(600,980,150,34),'#A9825F')])
        if T>=KO: u=EA['pop'](lin(KO,KO+7,T));X=lerp(420,820,u);c.save();q_=ell(465,470,148);q_.addRect(skia.Rect.MakeLTRB(520,200,2400,585));T<KO+3 and (q_:=ell(465,470,148));c.clipPath(q_,skia.ClipOp.kIntersect,True);G.form([(schlauch([(330,660),(440,570),(580,540),(X-120,440),(X-10,440)],[26,24,20,18,18]),SW_)]);c.save();c.translate(X,430);c.scale(1.1,1.1);g=Tu(c,lw/1.1);g.form([(glatt([(14,10,0),(120,14),(196,20,0),(200,28,0),(110,32),(10,34,0)]),SBD)]);g.form([(glatt([(-46,6),(-48,-34),(-14,-60),(34,-52),(50,-20),(44,22),(8,40),(-30,34)]),SW_)]);g.form([(glatt([(26,-24,0),(110,-6),(206,10,0),(208,24,0),(110,20),(24,18,0)]),SB)]);g.form([(glatt([(190,4,0),(214,8,0),(214,28,0),(190,26,0)]),'#A7B0B2')],lw=g.lw*.8);auge(g,-6,-28,22,1. if T<KO+16 else .8,.2,.3,0,SWD,pu=.2);auge(g,32,-30,23,1. if T<KO+16 else .8,.2,.3,0,SWD,pu=.2);g.strich([(-30,-50),(-8,-54),(12,-46)],g.lw*1.2);g.strich([(18,-46),(36,-55),(56,-52)],g.lw*1.2);c.restore();kahl(c,X+4,366,1.1,lw);c.restore()
    return rk('schluss',.96,1080,606,f,900+T*TE,(zit*.8,0) if T>=LO else ruck(T,RE+6,12,.4))
# ------------------------------------------------------------------ 12 well?
def ecke(c,lw,k={},q={},x=1960): kroete(c,x-190,1040,.72,lw=lw,**{'px':-1.,'py':-.7,'lid':0.,'br':10.,'cu':-1.,'dr':-.6,**k});lama(c,x+30,1020,.66,lw=lw,**{'h_px':-1.,'h_py':-.2,'h_lid':0.,'h_br':12.,'h_cu':-1.4,'h_kx':0.,'nx':24,'al':[(-50,-236),(-80,-160),(-100,-120),(-130,-160)],'ar':[(70,-256),(60,-170),(20,-120),(-70,-150)],**q})
def s12(T):
    t=two(T);ZE,KO,AU,CH,PI=18,32,58,68,80
    S_=Sp(dict(ka=4.,px=.9,py=.5,lid=.4,auf=0.,br=0.,an=-1.,ar=[(20,-386),(110,-380),(190,-420),(260,-400)],hr='offen',har=-.1,hals=HO_),[(KO,dict(px=.6,py=.9),2),(KO+4,dict(ka=-8.),3),(KO+8,dict(ka=8.),3),(KO+12,dict(ka=-8.),3),(KO+16,dict(ka=4.,px=1.,py=.2,ar=[(20,-386),(110,-420),(220,-470),(330,-480)],hr='zeig',har=0.),3,'pop'),(AU,dict(hals=[(8,-420),(60,-500),(120,-560),(200,-580),(270,-560)],auf=1.,ka=12.,lid=.2),5,'pop'),(CH,dict(auf=0.),1),(CH+5,dict(auf=1.),2),(PI,dict(auf=.4,px=0.,py=1.,lid=0.,br=10.,an=0.,hals=HO_,ka=0.,ar=[(20,-386),(90,-350),(130,-300),(140,-250)],hr='haengt',har=None),4,'pop')]).at(t if not CH-1<=T<CH+3 else T)
    k=Sp(dict(),[]).at(t);ge=ZE<=T<AU;kk=dict(al=[(-120,-112),(-200,-180),(-250,-250),(-290,-300)],hl='faust') if ge else {}
    def f(c,lw):
        ecke(c,lw,{**kk,**(dict(px=-.6,py=-1.) if T<PI else dict(px=-1.,py=.6))},dict(h_a=8.) if T>=AU and T<PI else {},x=1990);storch(c,1330,1040,1.10,lw=lw,muetz=0,**{n:S_[n] for n in('ka','px','py','lid','auf','br','an','ar','hr','har','hals')});e=S_['hals'][-1];kahl(c,1330+1.1*e[0]+6,1040+1.1*(e[1]-60),1.1,lw)
        if ge: karte(c,1800-.72*300-14,1040-.72*(108+300)-10,.74,-8,1,lw,hg='#C2A588')
        if CH<=T<CH+4: blitz(Tu(c,lw),1330+1.1*(270+200),1040-1.1*510,60,T-CH,8)
    return rk('schluss',1.12,1560,600,f,1500+T*TE)
# ------------------------------------------------------------------ 13 there's always somebody above
def s13(T):
    t=two(T);A1=46
    if T<A1:
        tap=(T//8)%2
        def f(c,lw):
            be=[[(-24,-196),(-44,-110),(-26,-8)],[(26,-196),(8,-108),(28,-8)]];storch(c,1330,1040,1.10,lw=lw,muetz=0,be=be);zwerg(c,1120,1046,.98,px=.9,py=-1.,lid=.36,an=-1.,arm_=int(T>=12),auf=0.,lw=lw,ro=0);T<8 and T%4<2 and blitz(Tu(c,lw),1250,960,24,1,6,w=.8);T>=20 and Tu(c,lw).strich([(1130+tap*0,1062+4*tap),(1150,1062+4*tap)],lw*.8)
        return rk('schluss',2.9,1200,930,f,2100+T*TE)
    v=T-A1;k=Sp(dict(px=0.,py=1.,lid=0.,an=1.),[(16,dict(px=-.9,py=.3),2),(26,dict(px=.9,py=.3),2),(36,dict(px=0.,py=.9),2)]).at(two(v));return kam('glut2',1.,960,540,lambda c,lw:nah_storch(c,k['lid'],k['px'],k['py'],auf=.35,schweiss=v/12.,an=1.,muetz=0,j=2.5*((T//2)%2)),lz=1)
def s14(T):
    t=two(T);TA_,GU,BL=8,28,40;leer=T>=TA_+10
    def f(c,lw):
        G=Tu(c,lw);q=dict(ar=[(20,-386),(80,-330),(90,-260),(60,-230)],al=[(-20,-380),(-90,-330),(-110,-260),(-70,-230)]) if T<TA_ else (dict(ar=[(20,-386),(90,-330),(100,-250),(54,-200)],al=[(-20,-380),(-90,-330),(-110,-250),(-60,-200)],hl='flach',hr='flach') if not leer else dict(ar=[(20,-386),(110,-350),(170,-330),(210,-380)],al=[(-20,-380),(-110,-350),(-170,-330),(-210,-380)],hl='offen',hr='offen'))
        ecke(c,lw,dict(px=-1.,py=-.6 if T>=GU else .4,br=4.,lid=.05 if T<BL else .3,cu=-1. if T<BL else .3),dict(h_px=-1.,h_py=.1,h_br=4.,h_lid=.05 if T<BL else .3,h_cu=-1. if T<BL else .3),x=1990)
        storch(c,1330,1040,1.10,lw=lw,muetz=0,px=0. if T<GU else 1.,py=1. if T<GU else .5,lid=0.,br=10.,an=1.,schweiss=1,**q);kahl(c,1330+44,1040-1.1*752,1.1,lw)
        if leer: [G.form([(glatt([(1330+1.1*u,1040-1.1*232,0),(1330+1.1*(u+sg*34),1040-1.1*236,0),(1330+1.1*(u+sg*46),1040-1.1*170),(1330+1.1*(u+sg*16),1040-1.1*160),(1330+1.1*(u-sg*2),1040-1.1*190,0)]),'#F6F2E8')]) for u,sg in((-86,-1),(80,1))]
        zwerg(c,1120,1046,.98,px=.9,py=-1.,lid=.36,an=-1.,arm_=1,lw=lw)
    return rk('schluss',1.12,1560,600,f,300+T*TE)
# ------------------------------------------------------------------ 15 nobody here but the furniture, again
def s15(T):
    t=two(T);ST,KA,GE,ZR,WE=30,44,64,96,112;zx=560+min(T,ST)*21 if T<GE else 560+ST*21+min(32,T-GE)*30;blick=-1. if T<ST-8 else 0.;px=(-.9 if T<ST-6 else 0.) if T<GE else min(1.,-.4+(T-GE)*.08);fl=T>=ZR
    if T>=ZR: zx=560+ST*21+32*30-0*(T-ZR)
    P0=(1190,960);P1=(1640,1006-.92*(730+190)-30)
    def f(c,lw):
        G=Tu(c,lw);blatt_tuer(c,lw,12,0,1);G.form([(ell(600,980,150,34),'#A9825F')])
        if T<WE:
            sch=T>=ZR+4;q=dict(px=px if not sch else 1.,py=.8 if T>=ST-4 and T<GE+20 else .2,lid=0. if T<GE+22 or sch else .4,cu=0. if not sch else -1.4)
            lama_staender(c,1400,1006,.66,lw,mantel=0,schirm=1,k=q);storch_staender(c,1640,1006,.92,lw,dict(px=q['px'],py=0.,lid=q['lid']));kroete_koffer(c,1900,1010,.72,lw,k=dict(px=q['px'],py=q['py'],lid=q['lid'],cu=q['cu']))
            if T>=KA:
                u=min(1.,(T-KA)/9.);x,y=lerp(P0[0],P1[0],u),lerp(P0[1],P1[1],u)-230*sin(pi*u)*(1-.3*u);r=lin(KA+22,KA+44,T)*150;kappe(G,x+4 if u<1 else P1[0]+4,y if u<1 else P1[1]+18+r,.44,-u*360-4 if u<1 else -4+6*sin(T*.3)*(r>0 and r<150))
        elif T<WE+9: v=T-WE;n=max(2,min(4,2+v//3));[wisch(G,[(x,y),(x+400,y-120),(x+900,y-60),(3000,y-80)][:n],[44,96,110,60][:n],cl,4) for x,y,cl in((1400,740,LA),(1640,640,UN),(1900,920,KRO))]
        g=T<ST or GE<=T<GE+32;zwerg(c,zx,1060,.98,geht=T/8. if g else None,px=1. if not fl else .9,py=-1. if ST<=T<GE else (0. if not fl else -.5),lid=.36 if not fl else .1,fl=int(fl),muetz=int(T<KA),arm_=0,lw=lw,br=0. if not fl else 6.)
    return rk('schluss',1.0,1500,612,f,900+T*TE,ruck(T,WE,12,.35))
# ------------------------------------------------------------------ 16 and from outside
def s16(T):
    EN=104;x=T*0
    def f(c,lw):
        zug_seite(c,3240,lw,T);c.save();q=skia.Path();[q.addRect(skia.Rect.MakeLTRB(3240-i*1540-1500+u,884-396,3240-i*1540-1500+u+150,884-270)) for i in(0,1) for u in range(70,1200,196)];c.clipPath(q,skia.ClipOp.kIntersect,True);k=T-8
        for (d,w) in((0,'k'),(-210,'l'),(-520,'s'),(-1060,'z')):
            X=200+k*46+d;n=T//2
            if w=='k': kroete_lauf(c,X,884-176,.30,n,lw)
            elif w=='l': lama_lauf(c,X,884-112,.27,n,lw,fl=1)
            elif w=='s': storch_lauf(c,X,884-146,.32,n,lw,muetz=0)
            else: zwerg(c,X,884-271,.62,geht=T/5.,px=.9,muetz=0,lid=.36,lw=lw)
        c.restore()
    if T>=EN: return np.zeros((1080,1920,3),np.uint8)
    L=B('gleis');im=kam('gleis',1.0,1500,575,lambda c,lw:None) if 0 else None;sc=(T*30)%2300;return kam('gleis',1.0,1500+sc,575,lambda c,lw:(c.translate(sc-1100+1000,0),f(c,lw)))
SZ=[(s1,58),(s2,118),(s3,60),(s4,98),(s5,132),(s6,52),(s7,104),(s8,146),(s9,232),(s10,138),(s11,156),(s12,96),(s13,92),(s14,56),(s15,126),(s16,116)]
def setz(): H.SZ=SZ;H.AB=np.concatenate([[0],np.cumsum([n for _,n in SZ])]).astype(int);H.N=int(H.AB[-1])
setz()
if __name__=='__main__': H.main('fahrkarte',os.path.abspath(__file__))
