"""wer7.py: what's in the box. python3 wer7.py -> /tmp/wer7.jpg"""
from wer6 import *
from ort6 import feld_pos
FF=('#DA7060','#79A3C6','#EBC565','#8CB677');KR_,KB_B='#C9574A','#4E7FAB';SL,SLD,SLB='#8E6FA6','#EBC565','#E4D3E0'
def kegel(c,x,y,s,cl,g='gemalt',px=0.,py=0.,al=None,ar=None,hl='faust',hr='faust',lw=4.6,fl=0,a=0.,sq=1.,schein=0,**_):
    """a wooden man. y: what he stands on. gemalt: nobody'd think anything of it"""
    c.save();c.translate(x,y);schein and schatten(c,0,2,60*s);fl and c.scale(-1,1);c.rotate(a);c.scale(s*sq**-.5,s*sq);G=Tu(c,lw/s)
    for P,sg in((al,1),(ar,-1)): P and arm(G,P,8.,cl,hl if sg>0 else hr,offen=0,hs=.62,sg=sg)
    G.form([(glatt([(-52,0,0),(-56,-16),(-34,-44),(-20,-104),(-16,-150),(16,-150),(20,-104),(34,-44),(56,-16),(52,0,0),(0,6)]),cl),(ell(0,-190,48),cl)]);G.strich([(-50,-24),(0,-16),(50,-24)],G.lw*.7);G.strich([(-22,-146),(0,-141),(22,-146)],G.lw*.7)
    if g=='gemalt': [G.f(ell(u,-196,5.5),SW) for u in(-15,15)];G.strich([(-14,-172),(14,-172)],G.lw*.9,spitz=(1,1))
    else:
        L=dict(frech=(.42,.10,.10),oh=(0,0,0),sauer=(.30,.30,.0),wach=(.12,0,0)).get(g,(.4,0,0));aug2(G,-16,-200,17,17,px,py,cl=cl,lid=L[0],wl=L[1],unten=L[2],pu=.22);aug2(G,17,-201,18,18,px,py,cl=cl,lid=L[0],wl=-L[1],unten=L[2],pu=.22)
        if g=='oh': G.form([(ell(1,-168,8,10),MU)],lw=G.lw*.8)
        elif g=='sauer': G.strich([(-18,-164),(0,-172),(20,-164)],G.lw)
        elif g=='frech': G.strich([(-22,-174),(0,-165),(24,-180)],G.lw);G.strich([(22,-186),(29,-180),(26,-172)],G.lw*.7)
        else: G.strich([(-14,-170),(14,-170)],G.lw)
    c.restore()
PIPS={1:[(0,0)],2:[(-24,-24),(24,24)],3:[(-26,-26),(0,0),(26,26)],4:[(-24,-24),(24,-24),(-24,24),(24,24)],5:[(-26,-26),(26,-26),(0,0),(-26,26),(26,26)],6:[(-24,-28),(-24,0),(-24,28),(24,-28),(24,0),(24,28)]}
def wuerfel_a(c,x,y,s,a=0.,n=1,m=3,k=5,lw=4.6):
    """x,y: the middle of what one sees of it from the front. s: 100 is one side"""
    c.save();c.translate(x,y);c.rotate(a);q=s/100.;c.scale(q,q);G=Tu(c,lw/q);V=glatt([(-50,-44),(-44,-50),(0,-51),(44,-50),(50,-44),(51,0),(50,44),(44,50),(0,51),(-44,50),(-50,44),(-51,0)]);O=glatt([(-46,-50,0),(46,-50,0),(74,-76),(70,-80),(-16,-81),(-22,-78)]);S=glatt([(50,-46,0),(76,-74),(79,-68),(78,16),(74,22),(50,46,0)]);G.form([(V,'#FBF6E8'),(O,'#FFFDF6'),(S,'#DDD3C0')]);G.strich([(-46,-49),(47,-49)],G.lw*.8,spitz=(1,1));G.strich([(49,-47),(76,-74)],G.lw*.8,spitz=(1,1));G.strich([(50,-46),(50,46)],G.lw*.8,spitz=(1,1))
    [G.f(ell(u,v,9.5),SW) for u,v in PIPS[n]];[G.f(ell(12+u*.80-v*.44,-64+v*.42,8.5,4.6),SW) for u,v in PIPS[m]];[G.f(ell(63+u*.42,-14+v*.80-u*.40,4.6,8.5),SW) for u,v in PIPS[k]];c.restore()
SPF=[(1500,196),(1500,300),(1360,360),(1180,350),(1040,440),(880,520),(760,640),(890,770),(820,880),(640,860),(520,930),(470,1000)]
def schlange_flach(c,lw,auge_=0.,T=lambda p:p,k=1.):
    """the one that's printed on it. auge_: how far she's got her eye open"""
    P=bogen(SPF,8);Q=[T(p) for p in P];G=Tu(c,lw);r=34*k;G.form([(schlauch([tuple(q) for q in Q[::6]]+[tuple(Q[-1])],[r*.95,r,r,r*.9,r*.7,r*.2]),SL)],lw=lw*.8);
    for i in range(14,len(Q)-10,11): q=Q[i];d=Q[i+1]-np.array(q) if 1 else 0;w=atan2(d[1],d[0]);z=r*(1-.6*(i/len(Q))**2);G.f(pfad([pol(q,w,z*.8),pol(q,w+pi/2,z*.55),pol(q,w+pi,z*.8),pol(q,w-pi/2,z*.55)]),SLD)
    q=T((1500,206));G.form([(ell(q[0],q[1],56*k,48*k),SL)],lw=lw*.8)
    for u in(-20,22): X,Y=q[0]+u*k,q[1]-8*k;aug2(G,X,Y,17*k,17*k,0,.4,cl=SL,zu='' if auge_>.05 else 'zu',lid=max(0,.8-auge_*.7),pu=.26,lw=lw*.7)
    G.strich([(q[0]-24*k,q[1]+24*k),(q[0],q[1]+31*k),(q[0]+26*k,q[1]+22*k)],lw*.8)
def plan_bild(c,lw,rot_=22,blau=3,schl=0.,rg='gemalt',bg='gemalt',rp=None,bp=None):
    """the painting with the snake and the two pieces on it. rp: where the red one is if he's on his way"""
    schlange_flach(c,lw,schl);L=[]
    for i,cl,p,g in((rot_,KR_,rp,rg),(blau,KB_B,bp,bg)): X,Y=p or feld_pos(i);L.append((Y,X,cl,g))
    [kegel(c,X,Y+54,.82,cl,g,lw=lw,schein=1) for Y,X,cl,g in sorted(L)]
def brett(c,E,lw,rot_=22,blau=3,pegs=1,ks=.34,glut=0.):
    """the board as a thing. E: its four corners: back left, back right, front right, front left"""
    G=Tu(c,lw);tl,tr,br,bl=[np.array(p,float) for p in E];h=lambda p:tuple((tl*(1-p[0]/2064)+tr*p[0]/2064)*(1-v)+(bl*(1-p[0]/2064)+br*p[0]/2064)*v) if (v:=p[1]/1076) is not None else 0;f=lambda x,y:h((x-108,y-54));d=(bl-tl)/hypot(*(bl-tl)+1e-6)*9
    G.form([(pfad([tuple(tl),tuple(tr),tuple(br),tuple(br+[0,9]),tuple(bl+[0,9]),tuple(bl)]),'#D9C29A')]);G.form([(pfad([tuple(p) for p in(tl,tr,br,bl)]),'#F3E8CC' if glut<.05 else '#FFF3B8')])
    for i in range(26): X,Y=feld_pos(i);G.form([(pfad([f(X-88,Y-84),f(X+88,Y-84),f(X+88,Y+84),f(X-88,Y+84)]),FF[i%4])],lw=lw*.35)
    k=abs((br-bl)[0])/2064.;P=[f(*p) for p in bogen(SPF,6)][::5];G.form([(schlauch(P,[34*k,34*k,22*k,6*k]),SL)],lw=lw*.4);G.form([(pfad([f(1870,316),f(1870,200),f(1960,100),f(2050,200),f(2050,316)]),FF[0])],lw=lw*.4)
    if pegs:
        for i,cl in sorted(((rot_,KR_),(blau,KB_B)),key=lambda q:feld_pos(q[0])[1]): X,Y=f(*feld_pos(i));kegel(c,X,Y+4,ks,cl,lw=lw*.7)
    return f
def tisch(c,x,y,lw,b=560,t=64,h=150):
    """a low one. x: its middle, y: the front edge of the top"""
    G=Tu(c,lw);H,D='#A9764E','#8A5C3C';[G.form([(glatt([(x+sg*(b-90)-22,y+20,0),(x+sg*(b-90)+22,y+20,0),(x+sg*(b-80)+16,y+h,0),(x+sg*(b-80)-16,y+h,0)]),D)]) for sg in(-1,1)];G.form([(glatt([(x-b+80,y-t,0),(x+b-80,y-t,0),(x+b,y-8),(x+b-6,y+26),(x+b-40,y+36),(x-b+40,y+36),(x-b+6,y+26),(x-b,y-8)]),H)]);G.strich([(x-b+4,y),(x,y+6),(x+b-4,y)],lw*.8,spitz=(1,1));[G.strich([(x+u,y-t+v),(x+u+w,y-t+v+2)],lw*.55) for u,v,w in((-b+130,16,120),(b-330,22,150),(-60,10,90))]
def schlange_kopf(c,x,y,s,a=0.,J=.5,px=-1.,py=.2,zg=0.,lw=4.6,fl=0,hals=None,t=0,lid=.2):
    """from the side, looks to the left"""
    c.save();c.translate(x,y);fl and c.scale(-1,1);c.rotate(a);c.scale(s,s);G=Tu(c,lw/s);U=drehen([(80,34,0),(-20,14),(-110,14),(-186,16),(-216,34),(-196,66),(-110,86),(0,84),(80,66,0)],-J*34,(66,30));O=drehen([(80,40,0),(88,-30),(56,-96),(-10,-126),(-80,-104),(-160,-66),(-216,-30),(-216,2),(-180,14),(-90,8),(0,12),(60,34,0)],J*26,(66,30))
    if J>.05: m=pfad([U[1][:2],U[2][:2],U[3][:2],(U[4][0],U[4][1]),O[7][:2],O[8][:2],O[9][:2],O[10][:2]]);G.f(m,MU)
    if J>.05: q=drehen([(10,30),(-120,20),(-230,30+20*sin(t*.6)),(-290,6+26*sin(t*.6))],-J*12,(66,30));G.form([(schlauch(q,[14,13,10,6]),ZUN)]+[(schlauch([q[-1],(q[-1][0]-34,q[-1][1]+sg*22)],[6,3]),ZUN) for sg in(-1,1)],lw=G.lw*.85)
    if J>.05: [G.form([(glatt(drehen([(u-13,8,0),(u+13,8,0),(u-6,64,0)],J*26,(66,30))),ZAH)],lw=G.lw*.85) for u in(-168,-60)];[G.form([(glatt(drehen([(u-10,18,0),(u+10,18,0),(u-4,-16,0)],-J*34,(66,30))),ZAH)],lw=G.lw*.8) for u in(-150,-90)]
    G.form([(glatt(U),SL)],[(glatt(drehen([(120,60),(-20,56),(-220,60),(-200,110),(120,120)],-J*34,(66,30))),SLB)]);G.form([(glatt(O),SL)]+([(hals,SL)] if hals else []),[(glatt(drehen([(20,-60),(50,-84),(76,-50),(48,-28)],J*26,(66,30))),SLD)]);R=lambda p:drehen([p],J*26,(66,30))[0];[G.strich([R((u,v)),R((u+9,v+7))],G.lw*.9) for u,v in((-196,-24),(-176,-36))]
    for (u,v),r in(((-66,-112),32),((-8,-124),37)): X,Y=R((u,v));aug2(G,X,Y,r,r,px,py,cl=SL,lid=lid+.12,wl=.30*(1 if u<-40 else -1),pu=.17)
    c.restore()
def schlange_leib(c,P,R,lw,n=0):
    G=Tu(c,lw);Q=bogen(P,14);G.form([(schlauch(P,R),SL)]);d=np.hypot(*np.diff(Q,axis=0).T);s=np.concatenate([[0],np.cumsum(d)]);L=s[-1];r0=max(R);u=r0*.9+n
    while u<L-r0*.5:
        q=np.array([np.interp(u,s,Q[:,0]),np.interp(u,s,Q[:,1])]);e=np.array([np.interp(u+4,s,Q[:,0]),np.interp(u+4,s,Q[:,1])])-q;w=atan2(e[1],e[0]);z=np.interp(u/L,np.linspace(0,1,len(R)),R);G.form([(pfad([pol(q,w,z*.80),pol(q,w+pi/2,z*.58),pol(q,w+pi,z*.80),pol(q,w-pi/2,z*.58)]),SLD)],lw=lw*.6);u+=r0*2.3
def schlange_vorn(c,x,y,s,J=1.,lw=4.6,t=0):
    """what's behind one"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);j=J*120;G.form([(glatt([(-190,-60),(-150,-190),(-70,-240),(0,-226),(70,-240),(150,-190),(190,-60),(200,60+j*.5),(120,170+j),(0,200+j),(-120,170+j),(-200,60+j*.5)]),SL)],[(glatt([(-120,120+j),(0,150+j),(120,120+j),(120,260+j),(-120,260+j)]),SLB)]);K=glatt([(-150,-30,0),(-80,-64),(0,-72),(80,-64),(150,-30,0),(160,60+j*.5),(90,130+j),(0,150+j),(-90,130+j),(-160,60+j*.5)]);G.form([(K,MU)],[(glatt([(-70,80+j),(0,60+j),(70,80+j),(60,190+j),(-60,190+j)]),ZUN)]);G.form([(ell(0,30+j*.4,40,34+j*.1),'#2E1720')],lw=G.lw*.1);[G.form([(glatt([(u-22,-52,0),(u+22,-50,0),(u+4*(1 if u>0 else -1),44+j*.2,0)]),ZAH)]) for u in(-92,92)];[G.form([(glatt([(u-15,122+j,0),(u+15,122+j,0),(u,70+j,0)]),ZAH)],lw=G.lw*.85) for u in(-70,70)]
    [aug2(G,u,-176,46,46,-u*.004,.7,cl=SL,lid=.32,wl=.34*(1 if u<0 else -1)) for u in(-52,54)];[G.strich([(u,-104),(u+sg*8,-94)],G.lw) for u,sg in((-18,-1),(18,1))];c.restore()
def leiter(c,x,y0,y1,lw,b=70,ohne=(),a=0.):
    """rungs from the bottom"""
    c.save();c.translate(x,y1);c.rotate(a);G=Tu(c,lw);L=y1-y0;n=int(L/92);[G.form([(schlauch([(-b,-40-i*92),(b,-42-i*92)],10),'#C98F5A')]) for i in range(n) if i not in ohne];[G.form([(schlauch([(sg*b,10),(sg*(b-2),-L)],12),'#B87E4C')]) for sg in(-1,1)];c.restore()
def karton(c,x,y,s,cl,cd,lw=4.6,deckel=1,art='spiel',a=0.):
    """a flat box, with something on the lid"""
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=Tu(c,lw/s);G.form([(glatt([(-170,-86,0),(170,-86,0),(166,0,0),(-166,0,0)]),cd)])
    if deckel:
        G.form([(glatt([(-184,-128,0),(184,-128,0),(184,-52,0),(-184,-52,0)]),cl)]);G.form([(ell(0,-90,28),'#F3E8CC')],lw=G.lw*.8)
        if art=='hai': G.form([(glatt([(-20,-78,0),(-6,-100),(12,-112,0),(8,-94),(18,-78,0)]),'#5E7F98')],lw=G.lw*.7);G.strich([(-26,-76),(-12,-72),(2,-76),(14,-72),(26,-76)],G.lw*.7)
        else: G.f(ell(-9,-92,6),SW);G.f(ell(9,-92,6),SW);G.strich([(-9,-80),(9,-80)],G.lw*.8)
    c.restore()
if __name__=='__main__':
    import cv2
    def f(c):
        [kegel(c,90+i*110,240,.95,(KR_,KB_B)[i%2],g,px=(i%2)*2-1.) for i,g in enumerate(('gemalt','frech','oh','sauer','wach'))];wuerfel_a(c,720,160,100,0,1,3,5);wuerfel_a(c,900,160,100,28,5,2,6);schlange_kopf(c,1300,170,.8,0,.7,t=3);schlange_kopf(c,1700,170,.8,0,0.,fl=1);schlange_vorn(c,1650,560,.8,.6)
        tisch(c,600,760,4.6);brett(c,[(330,704),(880,704),(960,756),(250,756)],4.6);leiter(c,1250,330,1000,4.6,ohne=(3,));karton(c,300,1020,1.,FF[0],'#C9A27A');karton(c,720,1020,1.,FF[1],'#C9A27A',art='hai');schlange_leib(c,[(1000,1040),(1200,900),(1400,1040),(1600,940),(1880,1040)],[50,50,40,16],4.6)
    a=bild(f);b=bild(lambda c:(c.translate(0,0),c.scale(.83,.83),plan_bild(c,5.,22,3,.6)),np.load('/home/claude/test/plan.npy')[:1300,:2300][::1] if 0 else cv2.resize(np.load('/home/claude/test/plan.npy'),None,fx=.83,fy=.83,interpolation=cv2.INTER_AREA)[:1080,:1909],1909,1079);cv2.imwrite('/tmp/wer7.jpg',np.vstack([a[:, :1909],b])[...,::-1])
