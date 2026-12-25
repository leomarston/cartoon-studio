"""The belly from places where nobody stands. Four stretches. python3 acts6.py i11_heap:0-44 ... -> /tmp/acts_i11_heap.jpg"""
from acts4 import *
import acts as _A,inside as IN_
from inside import cold,THIN,bl,SH
from acts import step,seqp,smr,speed
from fluff2 import hand,arm,ear,FUD,BASE
from looks_a import armup
from vrumm2 import ell
def B_(c,x,y,r,a=0.,w=6.): button(Pen(c,w),x,y,r,a,None,w=w)
def glint(c,x,y,r,k=1.): c.drawPath(topath(np.array([(x+(r if i%2==0 else r*.17)*k*cos(i*pi/4-pi/2),y+(r if i%2==0 else r*.17)*k*sin(i*pi/4-pi/2)) for i in range(8)])),fillp('#FFF6D8'))
def bellyup(c,VX=1240.,VY=-760.,lit=(1120,1560),hill=None):
    """the hall as somebody sees it who lies on the ground: ribs that meet far above"""
    c.drawColor(C('#6B3239'));ray=lambda a,b,y=1100.:topath(np.array([(VX+(a-VX)*.12,-10-0*VY),(VX+(b-VX)*.12,-10),(b,y),(a,y)],float))
    def R(a,b,col,al=1.): k=(0-VY)/(1100-VY);c.drawPath(topath(np.array([(VX+(a-VX)*k,0),(VX+(b-VX)*k,0),(b,1100),(a,1100)],float)),fillp(col,al))
    for i in range(-7,9): R(VX+i*360,VX+i*360+180,'#742F36' if i%2 else '#7D3A3E')
    R(lit[0]-120,lit[1]+160,'#B4625A',.40);R(lit[0],lit[1],'#D98E72',.36)
    for i in range(-7,9): R(VX+i*360-26,VX+i*360+26,'#3E1D2B',.75);R(VX+i*360-26,VX+i*360-14,'#8A4C52',.5)
    for i in range(-3,4):                                        # one or two of the stitches
        k=(300+90*i-VY)/(1100-VY);x=VX+(VX+(2 if i%2 else -2)*360-VX)*k;Pen(c,7.).line([(x-46*k,300+90*i-8),(x+46*k,300+90*i+8)],8.,(.1,.1),'#2A0F18')
def dustfloor(c,y,a=40,col='#B48A92',top='#D9B3B4',seed=1):
    X=cr([(-60,y+a*.4),(380,y-a*.5),(900,y+a*.2),(1420,y-a*.6),(1980,y+a*.3)],False,10);c.drawPath(topath(np.vstack([X,[[1980,1100],[-60,1100]]])),fillp(col));c.drawPath(topath(np.vstack([X,(X+np.array([0,22]))[::-1]])),fillp(top));Pen(c,7.).stroke(X,7.,False)
    for i in range(12): x=1920*hs(i,seed);yy=y+60+(1040-y)*hs(i,seed+1);Pen(c,4.).line([(x-26,yy),(x,yy+7),(x+26,yy-1)],4.,(.3,.3),'#7E5A68')
# ---------------------------------------------------------------- what the small one would see, if it saw
def i11_heap(v):
    """v 0..44. Up there sits somebody big with something small. He breathes on it. He rubs it on his belly. How it shines. He looks down at us. Then he does it all the same"""
    fr=Frame('#6B3239');c=fr.c;bellyup(c);dustfloor(c,806)
    X,Y,S=1230.,1000.,2.55;c.drawPath(topath(np.array([(X-330+660*(i/19.),Y+4+26*sin(pi*i/19.)) for i in range(20)]+[(X+330-660*(i/19.),Y+4-26*sin(pi*i/19.)) for i in range(20)])),fillp('#4A2436',.55))
    K=step(v,[(0,(104.,-196.,'fist',-.5,(.80,-.45),'flat',0.)),(8,(100.,-190.,'fist',-.2,(.80,-.40),'flat',.9)),(12,(100.,-190.,'fist',-.2,None,'flat',.9)),(14,(84.,-116.,'fist',-1.2,(.35,.55),'o',.9)),(20,(42.,-56.,'fist',2.6,(.10,.85),'flat',1.5)),(23,(10.,-48.,'fist',2.6,(.0,.85),'flat',2.2)),(26,(44.,-60.,'fist',2.6,(.10,.85),'flat',2.9)),(29,(12.,-46.,'fist',2.6,(.0,.85),'flat',3.6)),(32,(96.,-206.,'fist',-.4,(.75,-.6),'smile',3.8)),(36,(98.,-176.,'fist',-.3,(-.35,.95),'flat',3.8)),(41,(98.,-176.,'fist',-.3,None,'flat',3.8)),(42,(112.,-40.,'rest',0.,(-.6,.6),'flat',4.2))])
    hx,hy,kd,ra,lk,mo_,ro=K;b=dict(THIN,sx=.90,turn=.12,stance=0.,mouth=mo_,m=.8 if mo_=='o' else 1.,look=lk or (.5,.3),eye=(.05,.05) if lk is None else (1.08,1.08),pup=1.05,earN=(-.42,.45,1.),earF=(.42,.45,1.),hN=(-98,-34,'rest',.2),hF=(hx,hy,kd,ra),eF=-.8,over='F',browa=(-.22,.22) if v<32 or v>=36 else (0.,0.),brow=(.02,.02))
    if 14<=v<20: b.update(sy=.97 if v>=16 else 1.03,puff=.0 if v>=16 else .8,earN=(-.62,.6,1.),earF=(.62,.6,1.))
    if 20<=v<32: q=((v-20)//3)%2;b.update(sy=.95,bend=0.,lean=(.03,-.03)[q],nod=-.25,earN=(-.70+.12*q,.7,1.),earF=(.62+.12*q,.7,1.))
    if 32<=v<36: b.update(sy=1.04,earN=(-.24,.2,1.05),earF=(.24,.2,1.05))
    if v>=36: b.update(nod=-.22,earN=(-.80,.9,1.),earF=(.80,.9,1.))
    if v>=42: b.update(hide='cN',over='')
    bx,by=X+S*hx*.90+S*14,Y+S*hy-S*16
    if v<20 or 32<=v<42: c.drawPath(topath(np.array([(bx-60,-10),(bx+230,-10),(bx+70,by+30),(bx-60,by+30)])),fillp('#FFE3B0',.20))
    fluff(c,X,Y,S,8.,1,seed=1,**b)
    if v<42: B_(c,bx,by,19*S,ro,7.)
    else: B_(c,X-S*58,Y-S*106,19*S,ro,7.);armup(c,(X-S*88,Y-S*66),(X-S*96,Y-S*92) if v<43 else (X-S*92,Y-S*94),.95,7.,'flat',-.42)
    if 16<=v<20: [puff(c,bx-30+30*i,by-30-26*i-10*(v-16),24+6*i,.2+(v-16)/6.,i,5.,col='#E8D2D0',sh='#B79AA6') for i in range(2)]
    if 32<=v<37: glint(c,bx-20,by-24,(60,96,80,60,40)[v-32])
    f=cold(fr.arr(),1.);fr=Frame('#000000');c=fr.c;c.drawImage(skia.Image.fromarray(cv2.cvtColor(f[...,:3],cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType),0,0)
    # and in front, very near, what is left when nobody is in there
    P=Pen(c,10.,None,2);DK='#3C3A66';H=[(-80,1140,0),(-60,940),(20,900),(44,850,0),(110,868),(200,800),(330,786),(420,744,0),(452,800),(600,790),(740,838),(806,812,0),(816,872),(930,930),(1000,1020),(1050,1140,0)]
    P.shape([(250,860),(130,820),(20,760),(-90,770,0),(-90,860),(20,870),(140,910),(240,940)],DK);X_=P.shape(H,DK);P.clip(X_,lambda:P.fill([(-80,1200,0),(-60,1010),(160,930),(420,880),(700,900),(900,980),(1060,1200,0)],'#2A2850'))
    P.fill([(540+74*cos(a),930+58*sin(a)) for a in np.linspace(0,2*pi,16,endpoint=False)],'#211F42');[P.line([(530+q,900),(520+q*3,870),(540+q*2,836),(520+q*5,806)],7.,(.1,.5),'#8C7A5A') for q in(0,14)]
    [P.line(L,8.,(.3,.4),'#5A588C') for L in([(180,880),(230,850),(290,846)],[(690,880),(740,890),(780,920)])]
    vignette(c,WARM,.6);return fr.arr()
# ---------------------------------------------------------------- how good that feels. And then not
def i11_cheek(v):
    """v 0..38. His cheek, his button. It shines. Then his eye goes to where the other one lies. He puts his hand over it. And then he doesn't want to see anything any more"""
    fr=Frame('#6B3239');c=fr.c;[c.drawRect(skia.Rect(i*420-60,-10,i*420+150,1090),fillp('#5C2A33')) for i in range(5)];c.drawPath(topath(np.array([(1300,-10),(1900,-10),(1700,1090),(1100,1090)])),fillp('#B4625A',.35))
    X,Y,S=900.,1230.,5.3;b=dict(THIN,sx=.96,turn=1.,mouth='smile',look=(.35,-.05),eye=(1.05,1.05),earN=(-.34,.3,1.),earF=(.26,.2,1.),hN=(-150,-20,'rest',.2),hF=(150,-10,'rest',0.))
    b.update(step(v,[(0,{}),(6,dict(eye=(.05,.05))),(10,dict(look=(.45,.1))),(12,dict(look=(.80,.65))),(16,dict(look=(.85,.70),mouth='flat')),(18,dict(look=(.85,.70),mouth='flat',browa=(-.30,.30),brow=(.05,.05),lid=(.14,.14),lida=(-.16,-.16),sy=.985)),(22,dict(look=(-.75,.55),mouth='flat',browa=(-.30,.30),brow=(.05,.05),lid=(.14,.14),lida=(-.16,-.16),sy=.985)),
        (26,dict(look=(-.75,.55),mouth='flat',browa=(-.30,.30),brow=(.05,.05),lid=(.2,.2),lida=(-.16,-.16),sy=.98,hN=(-96,-70,'open',-.2),eN=.7)),(28,dict(look=(-.6,.6),mouth='flat',browa=(-.34,.34),brow=(.05,.05),lid=(.3,.3),lida=(-.16,-.16),sy=.96,hide='cN')),(32,dict(eye=(.05,.05),mouth='flat',browa=(-.34,.34),brow=(.05,.05),sy=.94,nod=-.15,hide='cN'))]))
    at=fluff(c,X,Y,S,9.,1,seed=1,**b)
    if v>=28: p=at(-34,-104);hx,hy=X+S*p[0],Y+S*p[1];z=step(v,[(28,10.),(30,0.)]);armup(c,(hx+420,1330),(hx+150-z,hy+176+z),2.7,9.,'flat',-2.28)
    if v>=30:                                                    # the ears come down like a pair of curtains
        k=step(v,[(30,.42),(32,.80),(34,1.),(36,.97)]);P=Pen(c,9.,None,1)
        for sg in(-1,1):
            x=960+sg*(700-330*k);yb=-120+1260*k;W_=390.
            E=P.shape([(x-W_,-60,0),(x-W_*.98,yb*.45),(x-W_*.72,yb*.86),(x-W_*.1,yb+30),(x+W_*.55,yb*.88),(x+W_*.94,yb*.45),(x+W_,-60,0)],FU);P.fill([(x-W_*.50,-60,0),(x-W_*.52,yb*.42),(x-W_*.30,yb*.78),(x,yb*.90),(x+W_*.34,yb*.78),(x+W_*.52,yb*.42),(x+W_*.5,-60,0)],PK,1.,E)
    j=(3,-3)[(v//2)%2] if v>=34 else 0
    f=cold(fr.arr(),1.)
    fr=Frame('#000000');c=fr.c;I_=skia.Image.fromarray(cv2.cvtColor(f[...,:3],cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType);c.drawImage(I_,0,0);c.drawImage(I_,j,0)
    if v<28:                                                     # the only thing that isn't cold
        p=at(-34,-104);bx,by=X+S*p[0],Y+S*p[1];c.drawPath(topath(ellp(bx,by,128,124,30)),fillp('#F2B45A',.16));B_(c,bx,by,19*S,.3,9.);p and v<10 and glint(c,bx-44,by-50,(40,70,96,84,64,64,50,40,24,12)[v])
        if v>=26: hx,hy=X+S*-96,Y+S*-70
    vignette(c,WARM,.6);return fr.arr()
# ---------------------------------------------------------------- what he sees
def i12_hug(v):
    """v 0..56. Down there it stands and holds its head on one side. Then it comes. As far round him as its arms go, that's a hand's breadth. Two big hands don't know where to go. Then they do"""
    fr=Frame('#B28D91');c=fr.c;P=Pen(c,8.,None,2);[c.drawPath(topath(np.vstack([cr([(-60,y),(500,y-30),(1100,y+16),(1980,y-20)],False),cr([(1980,y+0),(1100,y+44),(500,y-4),(-60,y+30)],False)])),fillp('#C6A2A2',.8)) for y in(60,210,380,560,760)];c.drawPath(topath(np.array([(620,-10),(1500,-10),(1320,1090),(420,1090)])),fillp('#F0C6A6',.38))
    [Pen(c,4.).line([(x-26,y),(x,y+7),(x+26,y-1)],4.,(.3,.3),'#7E5A68') for x,y in((180,150),(420,420),(1620,200),(1720,560),(240,700),(1500,360))];c.drawPath(topath(ellp(1690,300,60,30,20)),fillp('#8A6570',.6));P.shape(ell(1690,286,58,34),'#C9973F')
    # it
    K=step(v,[(0,(960.,520.,3.1,0.,dict(eye=(1.15,1.15),look=(0.,-.7),tuft=(.1,.5,1.1)))),(4,(960.,520.,3.1,.30,dict(eye=(1.15,1.15),look=(0.,-.7),tuft=(.7,.8,1.1)))),(10,(960.,520.,3.1,.30,dict(eye=(.05,.05),look=(0.,-.7),tuft=(.7,.8,1.1)))),(12,(960.,506.,3.05,0.,dict(eye=(1.25,1.25),look=(0.,-.7),tuft=(-.2,.1,1.25),sy=.80,sx=1.14))),(14,(960.,560.,3.4,0.,dict(eye=(1.25,1.25),look=(0.,-.6),tuft=(1.1,.3,1.3),up=16,sy=1.15,sx=.9,hN=(-52,-62),hF=(54,-62)))),(16,(960.,700.,4.0,0.,dict(eye=(.05,.05),tuft=(1.2,.3,1.3),up=10,sy=1.10,hN=(-56,-56),hF=(58,-56)))),
        (18,(960.,880.,4.6,0.,dict(eye=(.05,.05),tuft=(.2,1.3,1.),sy=.78,sx=1.22,hN=(-58,-22),hF=(60,-22)))),(20,(960.,880.,4.6,0.,dict(eye=(.05,.05),tuft=(-.2,.3,1.15),sy=1.05,sx=.97,hN=(-60,-24),hF=(62,-24)))),(22,(960.,884.,4.6,0.,dict(eye=(.05,.05),tuft=(.15,.6,1.05),hN=(-62,-22),hF=(64,-22)))),(46,(960.,884.,4.6,.0,dict(eye=(.05,.05),tuft=(.7,.9,1.),sy=.97,sx=1.03,hN=(-62,-22),hF=(64,-22))))])
    x,y,s,r,q=K;hug=v>=18
    c.drawPath(topath(ellp(x+30,y+6,46*s,15*s,24)),fillp('#5A3444',.42))
    def belly():
        pu=step(v,[(0,0.),(18,34.),(20,-8.),(22,0.)]);B=[(300,1140,0),(330,1010),(420,930),(520,905),(610,862),(740,846),(870,826+pu),(960,820+pu),(1060,826+pu),(1190,846),(1310,866),(1400,905),(1510,935),(1590,1015),(1620,1140,0)];X=P.shape(B,LI);P.fill([(300,1200,0),(330,1070),(560,960),(960,916+pu),(1380,960),(1600,1080),(1620,1200,0)],'#CFC4E2',1.,X);[P.line(L,8.,(.3,.4),'#8E7FB3') for L in([(560,950),(600,930),(650,930)],[(1270,930),(1320,934),(1360,956)])]
        P.shape([(120,1140,0),(170,1000),(260,930),(352,944),(330,1010),(300,1140,0)],FU);P.shape([(1800,1140,0),(1750,1000),(1660,930),(1568,944),(1590,1010),(1620,1140,0)],FU)
    def toes():
        for fx in(470,1450): P.shape([(fx-120,1000),(fx-126,880),(fx-70,790),(fx+8,770),(fx+84,800),(fx+124,890),(fx+110,1000)],LI);[P.line([(fx+g,794),(fx+g*.9,850)],7.,(.1,.4)) for g in(-34,30)]
    toes()
    def it():
        c.save();c.translate(x,y);c.rotate(math.degrees(r));mote(c,0,0,s,8.,1,seed=2,**{**dict(hN=(-34,-20),hF=(36,-20)),**q});c.restore()
    if hug: belly();it()
    else: it();belly()
    if 18<=v<22: [dash(c,960+sg*(330+20*i),760-90*i,960+sg*(420+30*i),730-110*i,10,'#FFF1D0',.9) for sg in(-1,1) for i in range(3)]
    # two hands. They come. They stop. They don't know how that goes. And then they do
    if v>=24:
        a=step(v,[(24,(260.,700.,.0)),(26,(400.,560.,.0)),(28,(430.,530.,.05)),(34,(420.,520.,-.12)),(36,(430.,530.,.08)),(38,(500.,600.,.2)),(40,(640.,740.,.5)),(42,(668.,770.,.58)),(44,(660.,762.,.56))]);sh=(5,-5)[(v//2)%2] if 28<=v<34 else 0
        for sg in(-1,1):
            hx=960+sg*(960-a[0])+sh*sg;hy=a[1]+(0 if sg<0 else -14 if v<38 else 6);armup(c,(960+sg*900,1180),(hx,hy),1.75,8.,'open' if v<38 else 'flat',(-pi/2+.5*sg*(-1)*1.0) if v<38 else (0.25 if sg<0 else pi-.25))
    vignette(c,WARM,.55);return fr.arr()
# ---------------------------------------------------------------- the king has a crown over his eyes
def i4_crown(v):
    """v 0..38. Dark. Then a finger lifts the rim. Somebody says sorry. Something glitters behind him"""
    fr=Frame('#6E3239');c=fr.c;bellyup(c,980.,-900.,(1180,1560));P=Pen(c,9.,None,1)
    X=cr([(-60,770),(300,700),(700,690),(1100,640),(1360,560),(1640,600),(1980,690)],False,10);c.drawPath(topath(np.vstack([X,[[1980,1100],[-60,1100]]])),fillp('#785F75'));c.drawPath(topath(np.vstack([X,(X+np.array([0,20]))[::-1]])),fillp('#A07E92'));P.stroke(X,7.,False)
    P.shape([(60,1000,0),(80,560),(66,400),(110,360),(160,400),(170,620),(200,330),(250,290),(296,336),(290,640),(330,360),(384,330),(424,380),(400,660),(440,520),(490,500),(520,550),(470,760),(400,1000,0)],'#A87E36')
    if v>=18: k=(.5,.9,.6,1.)[(v//2)%4];glint(c,1372,520,90*k)
    X0,Y0,S=930.,1220.,3.7
    b=step(v,[(0,dict(turn=.0,look=(0.,-.35),mouth='flat',eye=(1.1,1.1))),(6,dict(turn=.0,look=(0.,-.05),mouth='flat',eye=(1.15,1.15))),(8,dict(turn=.0,look=(0.,-.05),mouth='smile',eye=(1.05,1.05))),(12,dict(turn=.0,look=(0.,-.05),mouth='smile',eye=(.05,.05),sy=.96)),(14,dict(turn=.0,look=(0.,-.05),mouth='smile',eye=(1.05,1.05))),(18,dict(turn=.0,look=(0.,-.05),mouth='smile',earF=(.9,-.3,1.1),eye=(1.05,1.05))),(20,dict(turn=.3,look=(.95,-.1),mouth='o',m=.5,earF=(.9,-.3,1.1),earN=(-.1,-.1,1.05),eye=(1.2,1.2)))])
    if v<26:
        q=step(v,[(0,(150,-300,'point',.1)),(2,(128,-262,'point',.05)),(4,(112,-190,'point',.0)),(6,(108,-236,'point',.0)),(10,(140,-150,'open',-.6)),(14,(112,-44,'rest',-.1))])
        fluff(c,X0,Y0,S,9.,1,seed=1,**{**THIN,'sx':.88,'stance':0.,'earN':(-.36,.3,1.),'earF':(.36,.3,1.),'hN':(-96,-40,'rest',.2),'hF':q,'eF':-.6,'over':'F' if v<14 else '',**b})
    else:                                                        # and he has turned round
        import chase as CH;st=step(v,[(26,.9),(28,-.55),(32,-.30)]);c.save();c.translate(0,0);CH.fback(c,X0+20,Y0,S*1.02,9.,0,cook=False,capp=False,still=st,arms=lambda sg:((sg*92,-36),sg*.3,'rest'));c.restore()
    # the rim, from inside
    y0=step(v,[(0,790.),(2,610.),(4,300.),(6,96.),(8,130.),(10,118.)]);E=lambda o:[(xx,y0+o+70*((xx-960)/960.)**2) for xx in np.linspace(-40,1960,30)]
    top=np.array([(-40,-60),(1960,-60)]);c.drawPath(topath(np.vstack([E(-86),top[::-1]])),fillp('#1E0F14'));G=topath(np.vstack([E(0),np.array(E(-92))[::-1]]));c.drawPath(G,fillp('#A87E36'));c.drawPath(topath(np.vstack([E(-14),np.array(E(-34))[::-1]])),fillp('#E9C878'));Pen(c,9.).stroke(np.array(E(0)),9.,False);Pen(c,9.).stroke(np.array(E(-92)),7.,False)
    [Pen(c,7.).line([(960+i*210,E(-92)[15][1]+70*((i*210)/960.)**2+16),(960+i*210+6,E(0)[15][1]+70*((i*210)/960.)**2-24)],7.,(.2,.2),'#6B4A1E') for i in range(-4,5)]
    if v<4: c.drawRect(skia.Rect(-10,-10,1930,1090),fillp('#1E0F14',(.80,.80,.35,.35)[v]))
    vignette(c,WARM,.6);return fr.arr()
if __name__=='__main__': show(globals(),sys.argv[1:])
