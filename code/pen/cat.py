"""cat.py: somebody as big as a hill. Dark, one white paw, a small bell. She only wants to play. python3 cat.py -> /tmp/cat.jpg"""
from turn import *
CA,CS,CL,WH,WS='#4A4652','#35313C','#625D6B','#DDD8CB','#A9A6A6'
YE,YS,PK='#DDE07A','#A9B04E','#B98084'
def bell(I,x,y,s=1.,a=0.): P=lambda L:place(L,x,y,a,s);E=P([(26*cos(t),26*sin(t)) for t in np.linspace(0,2*pi,14,endpoint=False)]);I.fill(E,'#D8A446');I.clip(E,lambda:I.fill(P([(-40,6),(0,14),(40,4),(40,50,0),(-40,50,0)]),'#9A6A2B'));I.line(E,closed=True);I.line(P([(-20,8),(0,14),(20,8)]),3.);I.line(P([(0,14),(0,25)]),5.)
def eye(c,I,x,y,a,b,lid=0.,low=0.,pw=.3,px=0.,py=0.,tilt=0.,wet=False):
    """lid: how far the upper lid is down (0..1), low: the lower one, pw: how wide the pupil is (0 slit, 1 all black)"""
    T=lambda L:place(L,x,y,tilt);E=T([(-a*1.04,b*.10,0),(-a*.72,-b*.62),(0,-b),(a*.74,-b*.60),(a*1.04,b*.02,0),(a*.66,b*.70),(0,b),(-a*.66,b*.72)]);
    if lid>=.95: I.fill(E,CA);I.line(T([(-a*1.0,b*.06),(-a*.6,b*.50),(0,b*.66),(a*.62,b*.48),(a*1.0,b*.02)]),8.,(.5,.5));I.line(T([(-a*.7,-b*.34),(0,-b*.56),(a*.7,-b*.34)]),3.4,(.2,.2),CS);return
    I.fill(E,YE)
    def in_():
        I.fill(T([(-a*1.2,-b*1.2,0),(a*1.2,-b*1.2,0),(a*1.2,-b*.38),(0,-b*.62),(-a*1.2,-b*.30)]),YS);h=b*(.93-.08*pw);w=min(a*(.07+.60*pw),max(h*.98,a*.07));q=T([(px+w*sin(t)*(1 if pw>.35 else abs(sin(t))**.35),py-h*cos(t)) for t in np.linspace(0,2*pi,20,endpoint=False)]);I.fill(q,INK)
        if lid>0: I.fill(T([(-a*1.3,-b*1.4,0),(a*1.3,-b*1.4,0),(a*1.3,-b+2*b*lid*.92),(0,-b+2*b*lid),(-a*1.3,-b+2*b*lid*.88)]),CS)
        if low>0: I.fill(T([(-a*1.3,b*1.4,0),(a*1.3,b*1.4,0),(a*1.3,b-2*b*low*.9),(0,b-2*b*low),(-a*1.3,b-2*b*low*.9)]),CS)
        if lid>0: I.line(T([(-a*1.2,-b+2*b*lid*.88),(0,-b+2*b*lid),(a*1.2,-b+2*b*lid*.92)]),6.,(1,1),wob=0)
        if low>0: I.line(T([(-a*1.2,b-2*b*low*.9),(0,b-2*b*low),(a*1.2,b-2*b*low*.9)]),5.,(1,1),wob=0)
    I.clip(E,in_);I.line(E,6.,closed=True)
PAW=[(-100,-236,0),(-116,-170),(-168,-122),(-186,-58),(-160,-8),(-96,6),(-20,2),(60,6),(136,0),(182,-46),(176,-112),(124,-170),(104,-236,0)]
def arm(c,P,W_=0.,sq=1.,claws=0.,wh=True,w=(300,240,206),spread=1.,v=(0,0)):
    """P: shoulder, elbow, the wrist. W_: how the paw is turned (degrees). The sole of it is 236 under the wrist"""
    I=Pen(c,5.,8);limb(I,P,w,CA,(CS,-1));x,y=P[-1][:2];a=math.radians(W_);T=lambda L:smear(place([((p[0])*spread*(1/sq**.5),(p[1]+236)*sq-10)+tuple(p[2:]) for p in L],x,y,a),x,y,v,150.,.9)
    if claws>0:
        for k in(-126,-44,44,124): q=T([(k-13,-14,0),(k-6,22*claws),(k-26*claws*0-8,50*claws,0),(k+10,20*claws),(k+15,-14,0)]);I.fill(q,'#EFE6CF');I.line(q,4.)
    z=[(x+w[2]*.5*cos(k),y+w[2]*.5*sin(k)) for k in np.linspace(0,2*pi,16,endpoint=False)];I.fill(z,CA);p=T(PAW);I.fill(p,WH if wh else CA);I.clip(p,lambda:(I.fill(T([(-230,-20,0),(-120,-34),(0,-26),(120,-40),(230,-60,0),(230,60,0),(-230,60,0)]),WS if wh else CS),I.fill(T([(90,-250,0),(130,-120),(120,0),(240,20,0),(240,-250,0)]),WS if wh else CS)))
    if wh: z=T([(-96,-240,0),(96,-240,0),(112,-200,0),(84,-214),(66,-172,0),(30,-206),(4,-166,0),(-28,-204),(-62,-170,0),(-84,-210),(-114,-188,0)]);I.fill(z,CA);I.clip(z,lambda:I.fill(T([(46,-280,0),(50,-180),(60,-140,0),(140,-140,0),(140,-280,0)]),CS));I.line(z[2:],4.,(.4,.4))
    I.line(p,5.,ends=(.05,.05));[I.line(T([(k,4),(k-4,-34),(k+4,-66)]),4.6,(.9,.2)) for k in(-86,2,92)]
def sole(c,x,y,s=1.,claws=1.,a=0.):
    """the same paw from where one doesn't want to be"""
    I=Pen(c,5.,8);T=lambda L:place(L,x,y,math.radians(a),s)
    if claws>0:
        for q,b in(((-168,-120),-.55),((-66,-196),-.18),((66,-196),.18),((168,-120),.55)): z=place([(-14,6,0),(-9,-30*claws),(2,-62*claws,0),(10,-28*claws),(15,6,0)],q[0],q[1],b);z=T(z);I.fill(z,'#EFE6CF');I.line(z,4.4)
    o=T([(-120,190,0),(-150,90),(-190,20),(-232,-40),(-228,-116),(-168,-146),(-124,-120),(-122,-184),(-72,-222),(-16,-190),(0,-150,0),(16,-190),(72,-222),(122,-184),(124,-120),(168,-146),(228,-116),(232,-40),(190,20),(150,90),(120,190,0)]);I.fill(o,WH);I.clip(o,lambda:I.fill(T([(40,240,0),(90,120),(140,20),(180,-80),(190,-240,0),(300,-240,0),(300,240,0)]),WS));I.line(o);z=T([(-124,200,0),(-134,140,0),(-96,164),(-70,112,0),(-34,156),(0,108,0),(34,156),(70,112,0),(96,164),(134,140,0),(124,200,0)]);I.fill(z,CA);I.line(z,5.);z=T([(118*cos(k),192+118*sin(k)) for k in np.linspace(0,2*pi,16,endpoint=False)]);I.clip(z,lambda:I.fill(T([(-122,190,0),(122,190,0),(122,330,0),(-122,330,0)]),CA))
    for q in([(-92,40),(-104,-8),(-58,-48),(0,-74),(58,-48),(104,-8),(92,40),(44,52),(0,34),(-44,52)],[(-196,-44),(-206,-86),(-176,-108),(-148,-84),(-152,-46),(-174,-28)],[(-100,-120),(-102,-166),(-70,-186),(-42,-162),(-46,-118),(-72,-104)],[(100,-120),(102,-166),(70,-186),(42,-162),(46,-118),(72,-104)],[(196,-44),(206,-86),(176,-108),(148,-84),(152,-46),(174,-28)]): z=T(q);I.fill(z,PK);I.line(z,4.4,closed=True)
def face(c,x,y,s=1.,q=None,rot=0.):
    """her face from the front. (x,y) is the nose"""
    q={**dict(lid=.18,low=0.,pw=.3,px=0.,py=0.,ear=0.,mouth='shut',wh=0.),**(q or {})};I=Pen(c,5.,6);T=lambda L:place(L,x,y,math.radians(rot),s);e=q['ear']
    for sg in(-1,1):
        z=[(sg*150,-214,0),(sg*(196+20*e),-330+30*e),(sg*(232+46*e),-430+80*e,0),(sg*(290+20*e),-330+40*e),(sg*300,-170,0)]
        if sg>0: z=z[:2]+[(236+46*e,-420+80*e,0),(250+40*e,-376+70*e,0),(274+30*e,-388+60*e,0)]+z[3:]
        z=T(z);I.fill(z,CA);I.fill(T([(sg*180,-214,0),(sg*(214+20*e),-312+30*e),(sg*(236+40*e),-376+70*e,0),(sg*(268+20*e),-290+30*e),(sg*276,-190,0)]),'#8A646C');I.line(z)
    h=T([(-150,-236),(0,-252),(150,-236),(270,-190),(330,-90),(338,10),(372,40,0),(320,54,0),(344,92,0),(280,96),(190,150),(90,178),(0,184),(-90,178),(-190,150),(-280,96),(-344,92,0),(-320,54,0),(-372,40,0),(-338,10),(-330,-90),(-270,-190)]);I.fill(h,CA)
    I.clip(h,lambda:(I.fill(T([(180,-260,0),(230,-120),(214,20),(120,120),(60,200,0),(420,200,0),(420,-260,0)]),CS),I.fill(T([(0,-20),(-70,10),(-130,60),(-120,130),(-50,190),(0,200),(60,190),(126,130),(130,60),(70,10)]),WH),I.fill(T([(70,10),(130,60),(126,130),(60,190),(20,200),(70,120)]),WS)))
    I.line(h,closed=True);[I.line(T([(k,-248),(k*.86,-206),(k*.8,-176)]),7.,(.7,.1)) for k in(-44,0,44)]
    for sg in(-1,1): eye(c,I,*T([(sg*150,-70)])[0],104*s,84*s,q['lid'],q['low'],q['pw'],q['px']*s,q['py']*s,math.radians(rot+sg*-7))
    n=T([(-34,-22),(0,-30),(34,-22),(22,6),(0,20),(-22,6)]);I.fill(n,PK);I.line(n,closed=True);I.line(T([(0,20),(0,46)]),4.6,(.8,.8))
    if q['mouth']=='shut': I.line(T([(-74,56),(-40,72),(0,46)]),4.8,(.3,.8));I.line(T([(0,46),(40,72),(74,56)]),4.8,(.8,.3))
    if q['mouth']=='talk':
        o_,wd,te,to=q['vis'];w_=(62+16*max(0,wd)-26*max(0,-wd));J=o_*62
        if o_>.07:
            O=T([(-w_,60),(-w_*.5,70),(0,48),(w_*.5,70),(w_,60),(w_*.86,72+J*.62),(w_*.4,78+J),(-w_*.4,78+J),(-w_*.86,72+J*.62)]);I.fill(O,'#4A2430');I.clip(O,lambda:(I.fill(T([(-w_,110+J),(-w_*.5,70+J*(.62-.3*to)),(0,66+J*(.55-.3*to)),(w_*.5,70+J*(.62-.3*to)),(w_,110+J)]),'#C26A72'),[I.fill(T([(k-7,56,0),(k+7,56,0),(k,56+min(22,10+J*.5),0)]),'#F4F0E3') for k in(-w_*.52,w_*.52)] if o_>.2 else 0));I.line(O,closed=True)
        I.line(T([(-74,56),(-40,72),(0,46)]),4.8,(.3,.8));I.line(T([(0,46),(40,72),(74,56)]),4.8,(.8,.3))
    if q['mouth']=='mew': o=T([(-30,54),(0,46),(30,54),(34,86),(0,104),(-34,86)]);I.fill(o,'#4A2430');I.clip(o,lambda:I.fill(T([(-30,110),(0,78),(30,110)]),'#C26A72'));I.line(o,closed=True)
    for sg in(-1,1):
        for k in range(3): w_=q['wh']*(-14+10*k);I.line(T([(sg*90,40+k*22),(sg*240,30+k*34+w_*.5),(sg*430,(6,62,124)[k]+w_)]),3.4,(.9,.05),c_='#EFEADB')
def lying(c,x,y,s=1.,q=None,tail=0.,pawx=0.,breath=0.):
    """all of her, on her belly, head on the floor side, nose to the left. (x,y): floor under her chest"""
    q=q or {};I=Pen(c,5.,6);T=lambda L:place(L,x,y,0.,s);t=tail
    tl=T([(900,-60),(1060,-70),(1190,-160),(1230,-300),(1200+60*t,-430-20*abs(t)),(1240+130*t,-520+30*abs(t))]);limb(I,tl,(96*s,92*s,86*s,78*s,66*s,40*s),CA,(CS,1));z=tl[-1];z=[(z[0]+22*s*cos(k),z[1]+22*s*sin(k)) for k in np.linspace(0,2*pi,12,endpoint=False)];I.fill(z,CA);dx,dy=tl[-1][0]-tl[-2][0],tl[-1][1]-tl[-2][1];g=math.atan2(dy,dx);I.line([(tl[-1][0]+21*s*cos(g+k),tl[-1][1]+21*s*sin(g+k)) for k in np.linspace(-1.6,1.6,9)],5.,(1,1));
    b=T([(-40,-20,0),(-60,-180),(40,-330-8*breath),(220,-390-12*breath),(420,-372-14*breath),(600,-430-6*breath),(790,-440),(940,-350),(1000,-200),(980,-60),(900,-8,0),(500,0),(200,-4)]);I.fill(b,CA);I.clip(b,lambda:(I.fill(T([(-80,20,0),(-40,-110),(200,-130),(420,-110),(560,-190),(640,-120),(1100,-140,0),(1100,40,0)]),CS)));I.line(b);I.line(T([(560,-10),(520,-120),(570,-250),(690,-300)]),5.,(.6,.2));f=T([(520,2),(500,-40),(560,-76),(700,-74),(760,-30),(750,4,0)]);I.fill(f,CA);I.line(f);[I.line(T([(k,0),(k-4,-30)]),4.4,(.9,.2)) for k in(560,610)]
    a=T([(120,-120),(40,-60),(-180,-52)]);limb(I,a,(150*s,130*s,116*s),CS);p=T([(-150,-108),(-250,-112),(-300,-70),(-296,-20),(-250,2),(-150,0)]);I.fill(p,CS);I.line(p)
    face(c,x-40*s,y-196*s,s*.80,q,q.get('rot',0.));bell(I,x+10*s,y-30*s,s*1.1)
    if q.get('noarm'): return                                     # somebody else draws the arm
    a=T([(160,-60),(40,-14),(-120+pawx*.5,-46)]);limb(I,a,(130*s,120*s,112*s),CA,(CS,-1));P=T([(-100+pawx,-100),(-190+pawx,-108),(-262+pawx,-76),(-270+pawx,-22),(-220+pawx,4),(-100+pawx,2)]);I.fill(P,WH);I.clip(P,lambda:I.fill(T([(-300+pawx,-30),(-90+pawx,-40),(-90+pawx,20,0),(-300+pawx,20,0)]),WS));I.line(P);[I.line(T([(k+pawx,2),(k-6+pawx,-32)]),4.4,(.9,.2)) for k in(-222,-176)]
if __name__=='__main__':
    S=skia.Surface(2400,1900);c=S.getCanvas();c.clear(0xFFD6E2E6)
    arm(c,[(300,-60),(330,150),(330,330)],0,claws=1.);arm(c,[(800,-60),(880,60),(820,190)],28,claws=.6);sole(c,1250,300,1.1,1.);sole(c,1750,300,.8,0.,12)
    face(c,420,1080,1.,dict(pw=.15,lid=.1));face(c,1240,1080,1.,dict(pw=.95,lid=0.,ear=0.,mouth='mew'),14);face(c,2000,1060,.9,dict(lid=.55,low=.3,pw=.2,ear=.8));lying(c,760,1860,.62,dict(pw=.9,lid=.05,rot=6),.5);lying(c,1900,1860,.4,dict(lid=.95,pw=.2),-.6)
    cv2.imwrite('/tmp/cat.jpg',cv2.resize(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],None,fx=.66,fy=.66,interpolation=3),[1,88])
