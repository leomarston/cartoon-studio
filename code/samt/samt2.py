"""samt2.py: "Cat burglar 2: Two sleeves". python3 samt2.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/samt2.mp4
He's retired. He's got a sofa, and a jumper. Then somebody else does his trick, and does it better. The jumper's caught on the window, so he's getting less and less"""
from samt import *
sys.path.insert(0,os.path.join(H_,'../xl'))
from posen import _N
from raum3 import Kam,flaeche,strich,quader
SI=dict(fell=FE['weiss'],auge=('#8FE0F0','#5AA8E0'),gurt=0);RA='#FFFFFF';LAM='#FFD98A';BLAU='#9CC4FF'
def Er(K,**k): return Fig(K,**{**dict(pul=1,gurt=0,rest=1.),**k})
def Sie(K,**k): return Fig(K,**{**SI,**k})
def umh(c,t): return lambda G,q,out:cape(c,G,q,out,t)
def nadel_(x,y,s=1.): return (x,y)
def schleife(G,x,y,s=1.,cl='#54B0A0',cd='#33786E'):
    for sg in(-1,1): G.group([(blob([(x,y,0),(x+sg*34*s,y-24*s),(x+sg*44*s,y),(x+sg*34*s,y+22*s)]),cl)],[(blob([(x,y+4*s,0),(x+sg*40*s,y+2*s),(x+sg*36*s,y+26*s)]),cd)],lw=3.4);G.group([(tube([(x,y),(x+sg*14*s,y+22*s),(x+sg*24*s,y+44*s)],[6*s,6*s,3*s]),cl)],lw=3.)
    G.group([(ell(x,y,11*s,11*s),cl)],lw=3.)
# ================================================================== 1  somebody's better (0-110)
GANG=[(17.6,'t'),(15.4,'h'),(13.2,'x'),(11.,'t'),(8.8,'h'),(6.6,'t'),(4.4,'h')]
def strahl3(c,K,z,art,i):
    R=random.Random(i);a,b={'t':((-3,.7+R.uniform(-.3,.2),z),(3,.8+R.uniform(-.3,.3),z)),'h':((-3,2.6,z),(3,2.5+R.uniform(-.2,.3),z)),'x':((-3,R.choice((0,5)),z),(3,2.4,z))}[art]
    if K.tief((0,1,z))<.6: return
    strich(c,K,a,b,.16,'#FF2F55',.22);strich(c,K,a,b,.055,'#FF3F5E');strich(c,K,a,b,.018,'#FFE3E6')
FLIEG=dict(sp=((0.,-150.),(0.,-200.),(0.,-262.),(0.,-300.)),sr=(24.,22.,38.,20.),hd=(0.,-350.),ya=0.,al=((-90.,-300.),(-170.,-330.)),ar=((90.,-300.),(170.,-330.)),pl='flach',pr='flach',wl=3.3,wr=-.1,gl=1.3,gr=1.3,ll=((-60.,-130.),(-110.,-150.),(-130.,-100.)),lr=((60.,-130.),(110.,-150.),(130.,-100.)),fl=1.6,fr=1.5,vl=1,sw=((20.,-120.),(70.,-60.),(40.,0.),(80.,40.)),lid=(.35,.35),mu='schief')
RUTSCH=dict(FLIEG,sp=((0.,-40.),(0.,-70.),(0.,-110.),(0.,-136.)),hd=(0.,-176.),al=((-90.,-110.),(-160.,-90.)),ar=((90.,-110.),(160.,-90.)),ll=((-50.,-60.),(-70.,-30.),(-90.,10.)),lr=((40.,-60.),(50.,-20.),(30.,24.)),gl=1.,gr=1.,sl=1.5,sr_=1.7,fl=1.6,fr=1.5,lid=(.42,.42))
DREHE=dict(FLIEG,sp=((0.,-240.),(0.,-200.),(0.,-150.),(0.,-120.)),hd=(0.,-80.),ti=pi,al=((-80.,-130.),(-150.,-150.)),ar=((80.,-130.),(150.,-150.)),ll=((-70.,-260.),(-130.,-280.),(-180.,-270.)),lr=((70.,-260.),(130.,-280.),(180.,-270.)),lid=(1.,1.))
def oben_sie(c,x,y,s,a,t,offen=1.,greif=0.,lw=5.):
    """she comes down like a spider. from above: an umbrella with ears"""
    G=Pn(c,lw/max(.5,s**.6),RA,(4.,3.));c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);n=9;r0=lerp(70,235,offen);P=[]
    for i in range(n): b=i*2*pi/n;P+=[(*polar((0,0),b,r0*(1+.05*sin(t*.5+i))),0),polar((0,0),b+pi/n,r0*.80)]
    D=[(poly([(0,0),polar((0,0),i*2*pi/n,r0*1.1),polar((0,0),(i+.5)*2*pi/n,r0*1.1)]),'#3F9486') for i in range(n)]
    Q=spline([(0,60),(-30,150),(40,210),(-10,280)],8.);G.group([(tube([(0,40),(-46,120),(30+20*sin(t*.3),190),(-20,250)],[12,13,12,9],False),SI['fell'][0])]);G.group([(blob(P),'#54B0A0')],D)
    for sg in(-1,1):
        w=(sg*lerp(120,46,greif),lerp(-60,-150,greif));G.group([(tube([(sg*40,-20),(sg*lerp(110,80,greif),-70),w],[17,14,12]),SI['fell'][0])],[(tube([(sg*40-6,-10),(sg*lerp(110,80,greif)-6,-60),(w[0]-5,w[1]+8)],[10,8,6]),SI['fell'][1])]);G.group([(z,'#FFFFFF') for z in handp(w,-pi/2+sg*.2,'offen',1.1,sg)],lw=4.)
    for sg in(-1,1): G.group([(poly([(sg*52,-20),(sg*44,-78),(sg*12,-50)]),SI['fell'][0])],[(poly([(sg*42,-34),(sg*40,-64),(sg*22,-48)]),'#E8A0C0')])
    G.group([(ell(0,-10,58,50),SI['fell'][0])],[(ell(-16,8,50,44),SI['fell'][1])]);c.restore()
def a1(t):
    if t<54:
        z=lambda t:19.6-.352*t;zz=z(t);ZB=zz
        # what's next in front of her
        nx=[(zz-g[0],g[1]) for g in GANG if zz-g[0]>-.9];d,art=min(nx) if nx else (9.,'t');k=max(0.,1-abs(d-.0)/2.6)
        q=dict(FLIEG) if art=='t' else dict(RUTSCH) if art=='h' else dict(DREHE);kz=[];S=None
        hoch={'t':1.15*sin(pi*min(1,max(0,(2.6-d)/3.4))),'h':0.,'x':.75*sin(pi*min(1,max(0,(2.6-d)/3.4)))}[art]
        def go(c):
            c.clear(col('#123A4A'));K=Kam((.5*sin(t*.05),2.1,-.6),(0.,1.7,12.),1000.,.05*sin(t*.07))
            for j in range(36,-1,-1):
                zc=j*1.2;[flaeche(c,K,[(-3+i*1.,0,zc),(-2+i*1.,0,zc),(-2+i*1.,0,zc+1.2),(-3+i*1.,0,zc+1.2)],('#2E7078','#276169')[(i+j)%2],0) for i in range(6)];f=min(1,j/30.);cw=mixc('#1E5A66','#0F3040',f)
                [flaeche(c,K,[(sg*3,0,zc),(sg*3,5,zc),(sg*3,5,zc+1.2),(sg*3,0,zc+1.2)],cw,0) for sg in(-1,1)];flaeche(c,K,[(-3,5,zc),(3,5,zc),(3,5,zc+1.2),(-3,5,zc+1.2)],mixc('#184A58','#0F3040',f),0)
                if j%4==0: [quader(c,K,sg*3-.25,sg*3+.25,0,5,zc,zc+.4,mixc('#3A8288','#174450',f),2.4) for sg in(-1,1)]
                if j%4==2: [flaeche(c,K,[(sg*2.98,1.6,zc),(sg*2.98,3.4,zc),(sg*2.98,3.4,zc+1.6),(sg*2.98,1.6,zc+1.6)],mixc('#C89A4A','#174450',f*.8),2.4) for sg in(-1,1)];j%4==2 and [flaeche(c,K,[(sg*2.96,1.8,zc+.2),(sg*2.96,3.2,zc+.2),(sg*2.96,3.2,zc+1.4),(sg*2.96,1.8,zc+1.4)],mixc(('#5A3A5E','#2F5A7E','#7A4A3E')[(j//4+(sg>0))%3],'#174450',f*.8),1.6) for sg in(-1,1)];j%4==2 and [flaeche(c,K,[(sg*2.95,1.8,zc+.2),(sg*2.95,2.8,zc+.7),(sg*2.95,2.2,zc+1.),(sg*2.95,2.6,zc+1.2),(sg*2.95,1.8,zc+1.4)],mixc(('#C27A50','#4F90B4','#93A050')[(j//4+(sg>0))%3],'#174450',f*.8),0) for sg in(-1,1)]
            for i,(g,a) in enumerate(GANG): g>zz and strahl3(c,K,g,a,i)
            p=K.p((.0+.5*sin(zz*.5),.05+hoch,zz));m=K.mass((0,0,zz))*.0052;c.save();c.translate(*p);c.scale(m,m);katze(c,{**q,**SI,'ti':q.get('ti',0.)+.06*sin(t*.4)},t,rand=RA,hinter=umh(c,t));c.restore()
            for i,(g,a) in sorted(enumerate(GANG),key=lambda z:-z[1][0]): g<=zz and strahl3(c,K,g,a,i)
            if t<6: c.resetMatrix();Pic(c).fill(R4(0,0,1920,1080),TK,1-t/6.)
        return board(go)
    T=t-54;run=EASE['out'](lin(0,14,T));weg=EASE['in'](lin(40,50,T));s=lerp(6.,1.08,run)*(1+6*weg);a=lerp(-2.4,.0,run)+.12*sin(T*.2);gr=EASE['snap'](lin(17,20,T))*(1-EASE['snap'](lin(33,36,T)));ex=EASE['soft'](lin(20,25,T))
    def go(c):
        c.clear(col('#1E5A66'));G=Pic(c);c.save();c.translate(960,560);c.rotate(4);c.scale(1+.0012*T,1+.0012*T)
        for i in range(-7,8):
            for j in range(-5,6): G.fill(R4(i*170-85,j*170-85,170,170),('#2E7078','#276169')[(i+j)%2])
        [G.line([a_,b_],16.,'#FF2F55',(1,1),.25,sm=False) or G.line([a_,b_],6.,'#FF3F5E',(1,1),sm=False) or G.line([a_,b_],2.4,'#FFE3E6',(1,1),sm=False) for a_,b_ in(((-1200,-380),(1200,-300)),((-1200,420),(1200,340)),((-600,-900),(-520,900)),((640,-900),(560,900)))]
        G.fill(ell(0,0,330,330),'#CFF3EE',.22);G.fill(ell(0,0,270,270),'#E6FFFA',.22);G.group([(R4(-120,-120,240,240),'#F1EDFA')],[(R4(-120,60,240,70),'#A9A2CC')],lw=5.);G.group([(rrect(-92,-92,184,184,40),'#8E3F86')],[(blob([(-110,20,0),(110,20,0),(110,110,0),(-110,110,0)]),'#5E2860')],lw=4.4)
        if T<22: diamant(c,0,-14,1.3,.2)
        else: graete(G,0,0,-.5,1.35);T>=26 and schleife(G,-28,20,.9*EASE['pop'](lin(26,30,T)))
        hx=ex*170*(1-EASE['soft'](lin(29,34,T)));c.save();c.translate(hx,-hx*.6);G.fill(ell(0,0,104,104),'#D9FBF8',.22);c.drawPath(ell(0,0,104,104),skia.Paint(AntiAlias=True,Color=col('#E9FFFC'),Style=skia.Paint.kStroke_Style,StrokeWidth=5.));G.line([polar((0,0),u,78) for u in np.linspace(-2.6,-1.7,8)],9.,'#FFFFFF',(.4,.2),.8);c.restore()
        hoch=(0,lerp(-60,236,EASE['soft'](lin(8,16,T))));oben_sie(c,hoch[0],hoch[1]+(0 if T<40 else -150*weg),s,a,t,1. if T<38 else 1-.5*lin(38,42,T),gr);funkel(c,0,-20,T-13,70.)
        if 20<=T<30: diamant(c,0,lerp(-14,30,lin(20,26,T)),1.3-.4*lin(20,28,T),.2+T*.2)
        c.restore();T<10 and striche_kreis(c,T)
    return board(go)
def striche_kreis(c,T,cl='#CFF3EE',al=.5,n=20): G=Pic(c);[G.line([polar((960,540),a,700-T*20),polar((960,540),a,1200)],8.,cl,(.1,1),al,sm=False) for a in np.linspace(0,6.28,n,endpoint=False)]
# ================================================================== 2  that's my trick (0-104)
def rueck(c,x,y,s,p,f,t,ohr=0.,i=0,zier=None):
    """one of them from behind, in the dark, with the light in front of him"""
    G=Pn(c,4.8,BLAU,(4.,5.));c.save();c.translate(x,y);c.scale(s,s);b=2*sin(t*.14+i);cl,cd=mixc(f[0],'#1A1E4A',.45),mixc(f[1],'#1A1E4A',.5);pu,pd=mixc(p[0],'#1A1E4A',.42),mixc(p[1],'#1A1E4A',.5);G.group([(blob([(-86,60,0),(-92,-40),(-70,-130),(-36,-176-b),(36,-176-b),(70,-130),(92,-40),(86,60,0)]),pu)],[(R4(-120,-130+j*52,240,16),mixc('#F6EBD2','#1A1E4A',.45)) for j in range(4)]+[(blob([(-120,-200,0),(-30,-200,0),(-40,70,0),(-120,70,0)]),pd,.6)])
    hy=-226-b
    for sg in(-1,1): o=ohr*.5;G.group([(poly([(sg*52,hy-16),(sg*(48-10*o),hy-86-14*ohr),(sg*10,hy-46)]),cl)])
    G.group([(blob([(-64,hy-8),(-54,hy-44),(0,hy-58),(54,hy-44),(64,hy-8),(74,hy+20,0),(48,hy+38),(0,hy+46),(-48,hy+38),(-74,hy+20,0)]),cl)],[(blob([(-100,hy-80,0),(-20,hy-80,0),(-30,hy+60,0),(-100,hy+60,0)]),cd)]);G.group([(rrect(-46,-190-b,92,24,10),mixc('#F6EBD2','#1A1E4A',.35))]);zier and zier(G,hy);c.restore()
def hut_h(G,h): G.group([(rrect(-34,h-120,68,72,5),'#26224A'),(rrect(-56,h-58,112,13,6),'#26224A')],[(R4(-60,h-74,120,12),'#8E2A44')],lw=4.)
def krone_h(G,h): G.group([(poly([(-34,h-48),(-42,h-100),(-18,h-76),(0,h-108),(18,h-76),(42,h-100),(34,h-48)]),'#A8824A')],lw=4.)
PUF=[('#4F9A6E','#2F6A50'),('#3F78B8','#284E86'),(ROT,ROTD),('#8E5BA8','#5E3478'),('#54B0A0','#33786E'),('#E8A03A','#A8662A')];FF=['grau','rot',None,'weiss','siam','braun']
def bild(c,t,z=0.):
    """what's on television. no words, one doesn't need any"""
    G=Pic(c,5.);c.save();c.translate(0,0);k=1+1.1*z;c.scale(k,k);c.translate(0,-40*z);G.fill(R4(-420,-300,840,600),'#2E8A90');G.fill(R4(-420,120,840,300),'#4FB0AE');G.fill(poly([(-60,-300),(60,-300),(210,170),(-210,170)]),'#CFF3EE',.45);G.group([(R4(-86,-20,172,230),'#E9E4F6')],[(R4(-86,-20,56,230),'#A9A2CC')]);G.group([(R4(-112,-46,224,32),'#FFFFFF')],[(R4(-112,-46,66,32),'#B9B2DC')]);G.group([(blob([(-80,-46,0),(-88,-68),(0,-78),(88,-68),(80,-46,0)]),'#B0509E')],lw=4.4);graete(G,0,-94,0,1.25);schleife(G,-34,-84,1.);G.fill(R4(-420,-300+((t*9)%700)-60,840,34),'#FFFFFF',.10);c.restore()
def a2(t):
    if t<42:
        hebt=EASE['pop'](lin(16,20,t))
        def go(c):
            fl=.5+.5*abs(sin(t*.9))*.25;c.clear(col('#1C2050'));G=Pic(c);[G.fill(R4(i*120,0,60,1080),'#20255A') for i in range(17)];z=1+.0016*t;c.translate(960,540);c.scale(z,z);c.translate(-960,-540);G.fill(ell(960,430,900,560),'#4FA8C8',.10+.05*fl);G.fill(ell(960,430,660,430),'#6FC8E0',.12+.05*fl)
            G.group([(rrect(560,120,800,560,50),'#3A2A4E')],[(rrect(560,120,800,40,20),'#5A447A')],lw=6.);S_=rrect(604,160,640,460,40);G.fill(S_,'#0E2030');G.clip(S_,lambda:(c.save(),c.translate(924,410),bild(c,t,EASE['soft'](lin(18,30,t))),c.restore()));c.drawPath(S_,skia.Paint(AntiAlias=True,Color=col(TK),Style=skia.Paint.kStroke_Style,StrokeWidth=6.));[G.group([(ell(1302,230+i*80,24,24),'#C9A05A')],lw=4.) for i in range(2)];[G.line([(960,120),(960+sg*150,-10)],8.) for sg in(-1,1)]
            G.group([(R4(-20,860,1960,300),'#3A2458')],[(R4(-20,860,1960,14),'#6A5AA8')],lw=6.)
            for i,x in enumerate((130,440,760,1090,1410,1740)): s=(1.5,1.42,1.55,1.5,1.38,1.66)[i];rueck(c,x+(0 if i!=2 else 0),930,s,PUF[i],FE[FF[i]] if FF[i] else (KB,KD),t,hebt if i==2 else 0.,i,hut_h if i==3 else krone_h if i==5 else None)
        return board(go)
    if t<72:
        T=t-42;bl=lambda i:0. if T<8 else (1. if i<2 else -1.);erq=dict(ya=0.,lid=(.1,.1),pu=.2,mu='gerade',ohr=.0) if T<8 else dict(ya=0.,lid=(.05,.42+.3*(abs(sin(T*1.6))>.6)),pu=.05,mu='gerade',an=.5) if T<18 else dict(ya=0.,lid=(.15,.15),pu=0.,mu='zaehne',an=.9,ohr=-.5,hd=(14.,-286.))
        def go(c): z=1.32 if T<9 else lerp(1.32,2.5,EASE['snap'](lin(9,13,T)));KZ(c,z,lerp(-80,-168,sm(8,13,T)),lerp(560,530,sm(8,13,T)));stube(c,t,6);reihe(c,t,bl,pu=.25,lid=.35,erq=erq);c.resetMatrix();Pic(c).fill(R4(0,0,1920,1080),'#1A3A6E',.17+.05*abs(sin(t*.9)))
        return board(go)
    T=t-72                                                       # over his shoulder
    FS=dict(sp=((0.,-60.),(-6.,-120.),(10.,-190.),(20.,-232.)),sr=(40.,32.,38.,18.),hd=(34.,-282.),ya=-.5,px=-.6,al=((-40.,-130.),(-20.,-30.)),ar=((60.,-150.),(110.,-110.)),pl='faust',wl=1.6,pr='griff',wr=-.6,ll=((-50.,-66.),(-60.,-30.),(-34.,-10.)),lr=((56.,-66.),(46.,-30.),(70.,-10.)),sw=((60.,-30.),(130.,10.),(150.,90.),(110.,150.)))
    S=Sie([(0,dict(BALL_)),(5,dict(FS,lid=(.42,.42),mu='schief'),3,'pop'),(13,dict(FS,lid=(.42,.42),mu='schief',ar=((90.,-240.),(120.,-320.)),wr=-1.4,ti=.08),4,'pop'),(20,dict(FS,lid=(.42,1.),mu='schief',ar=((90.,-240.),(120.,-320.)),wr=-1.4,ti=-.08),3,'pop'),(27,dict(BALL_),3,'snap')],x=lambda T:1130+max(0,T-27)*60,y=lambda T:(lerp(-100,846,lin(0,5,T)**2) if T<5 else 846.-max(0,T-27)*90),sc=1.6)
    def go(c):
        c.clear(col('#C98A5E'));G=Pic(c,6.);[G.fill(R4(i*150,0,75,1080),'#BE7E54') for i in range(14)];G.fill(R4(0,0,1920,1080),'#1A2A66',.45);F_=R4(620,70,1000,790);G.clip(F_,lambda:(himmel(c,1130,420,300,t),fern(c,400,.3,1000,'#2F3F8A',2,(120,330)),S.draw(c,T,rand=RA,hinter=umh(c,t),vor=lambda G_,q,out:T>=5 and T<27 and diamant(c,q['ar'][1][0]+8,q['ar'][1][1]-40,.9,.1*sin(T*.4)))))
        [G.group([(tube([a,b],[17,17],False),'#F1E0C0')],[(tube([add(a,(-6,5)),add(b,(-6,5))],[7,7],False),'#B09A88')],lw=5.) for a,b in(((620,70),(620,860)),((1620,70),(1620,860)),((620,70),(1620,70)))];G.group([(R4(570,850,1100,46),'#F1E0C0')],[(R4(570,876,1100,20),'#B09A88')],lw=5.);funkel(c,1340,240,T-15,70.);rueck(c,360,1180,3.3,PUF[2],(KB,KD),t,.6,2)
    return board(go)
# ================================================================== 3  he only wants to have a look (0-96)
SCHL=dict(sp=((-40.,-130.),(-10.,-184.),(40.,-220.),(74.,-244.)),hd=(112.,-280.),ti=.05,ya=.8,px=.9,lid=(.2,.2),mu='gerade',al=((30.,-150.),(76.,-110.)),pl='ruhe',wl=1.2,ar=((100.,-190.),(150.,-150.)),pr='ruhe',wr=1.)
def schleich(ph,**k):
    """very quietly, on two legs. ph: 1 is two steps"""
    a,b=sin(ph*2*pi),cos(ph*2*pi);L=lambda s,c_:((lerp(-60,60,(s+1)/2),-70-30*max(0,c_)),(lerp(-90,70,(s+1)/2),-40-50*max(0,c_)),(lerp(-80,100,(s+1)/2),-10-44*max(0,c_)));return dict(SCHL,ll=L(-a,-b),lr=L(a,b),fl=.5*max(0,-b),fr=.5*max(0,b),al=((30.,-150.-8*a),(76.-14*a,-120.-10*a)),ar=((100.,-190.+8*a),(150.+14*a,-160.+10*a)),sw=((-100.,-120.),(-170.,-100.),(-220.,-150.+20*a),(-190.,-220.)),**k)
FX=-885.
def a3(t):
    if t<56:
        def x(t):
            if t<8: return -180.
            if t<16: return lerp(-180,-420,lin(8,16,t))
            if t<42: return lerp(-420,-720,lin(16,42,t))
            return lerp(-720,FX,lin(42,50,t))
        y=lambda t:SOFA+16 if t<8 else lerp(SOFA+16,GY+40,lin(8,16,t))-120*sin(pi*lin(8,16,t)) if t<16 else GY+40 if t<42 else lerp(GY+40,470,EASE['out'](lin(42,50,t)))
        S=Er([(0,dict(SITZ,ya=0.,px=0.,lid=(.1,.1),mu='gerade')),(3,dict(SITZ,ya=-.7,px=-.9,lid=(.2,.2),mu='gerade',sp=((0.,-50.),(-2.,-112.),(14.,-176.),(24.,-216.)),hd=(34.,-262.)),3,'snap'),(8,dict(BALL_),3,'snap'),(15,lambda t:schleich((t-15)/14.),3,'pop'),(24,lambda t:schleich((t-15)/14.,),2),(41,dict(DUCK,mu='gerade'),2,'snap'),(43,PFEIL,3,'snap'),(49,HOCKE,3,'pop')],x=x,y=y,sc=1.05,face=lambda t:1 if t<8 else -1)
        def go(c):
            NAH(c,t,[],lerp(.98,1.08,sm(0,50,t)),lerp(-120,-420,EASE['soft'](lin(6,40,t))),560);stube(c,t,6);lampe(c,1130);sessel(c);reihe(c,t,lambda i:max(-1.,min(1.,(x(t)-KATZEN[i][0])/260.)) if t>8 else 0.,er=False,pu=.4,lid=.25);c.save();c.translate(860,GY-190);c.scale(OS,OS);oma(c,dict(takt=t*.5,no=.75,mu='zu'),t,rand='#FFF1C4',stk=40.);c.restore();S.draw(c,t,rand=LAM,r=(-5.,4.));8<=t-8<16 and staub(c,-420,GY+40,(t-16)/8.,26.)
        return board(go)
    if t<80:                                                     # a latch
        T=t-56;los=11
        def go(c):
            himmel(c,560,360,300,t);fern(c,400,.3,900,'#2F3F8A',2,(120,330));G=Pic(c,7.);c.save();c.translate(0,0);G.group([(R4(1180,-20,900,1200),'#E3A06A')],[(R4(1180,-20,900,1200),'#8A5A70',.35)],lw=8.);G.group([(R4(1120,-20,150,1200),'#F1E0C0')],[(R4(1120,-20,50,1200),'#B09A88')],lw=7.);G.group([(R4(-20,860,1300,300),'#F1E0C0')],[(R4(-20,950,1300,220),'#B09A88')],lw=7.);G.group([(R4(1060,520,130,60),GU)],[(R4(1060,552,130,30),GUD)],lw=6.);G.group([(tube([(1090,550),(1000,540),(960,490),(975,440)],[22,20,17,12]),GU)],[(tube([(1090,566),(996,556),(950,500)],[10,9,6]),GUD)],lw=6.);HK=(975,470)
            x_=lerp(1500,-900,EASE['in'](lin(0,14,T)))
            if T<16:                                             # him, very near. only the jumper
                c.save();c.clipRect(skia.Rect.MakeLTRB(-10,-10,1930,1090));P=blob([(x_-560,150),(x_+500,40,0),(x_+660,480),(x_+500,820,0),(x_-560,700)]);G.group([(P,ROT)],[(poly([(x_-700+i*170,-50),(x_-640+i*170,-50),(x_-680+i*170,900),(x_-740+i*170,900)]),'#F6EBD2') for i in range(1,9,2)]+[(R4(x_-700,600,1500,300),ROTD,.6)],lw=8.);G.group([(blob([(x_+470,30,0),(x_+580,40),(x_+720,470),(x_+580,830),(x_+470,830,0),(x_+600,470)]),'#F6EBD2')],lw=7.);G.group([(tube([(x_+640,470),(x_+900,420),(x_+1100,520),(x_+1300,420)],[52,54,50,30],False),KB)],lw=8.);c.restore()
            if T>=los:                                           # one loop's enough
                e=(max(-60,x_+640),470);z=6*sin(T*2.)*math.exp(-(T-los)*.12);faden(c,[e,(lerp(e[0],HK[0],.5),HK[1]+20+z*3+(30 if T<12 else 0)),HK],13.);G.line([(HK[0]-6,HK[1]-16),(HK[0]+26,HK[1]-30),(HK[0]+34,HK[1]+16),(HK[0]+4,HK[1]+18),(HK[0]-6,HK[1]-16)],22.,TK,(1,1));G.line([(HK[0]-6,HK[1]-16),(HK[0]+26,HK[1]-30),(HK[0]+34,HK[1]+16),(HK[0]+4,HK[1]+18),(HK[0]-6,HK[1]-16)],13.,ROT,(1,1));klatsch(c,HK[0],HK[1],T-los,80.,8);[G.line([(HK[0]-40-j*50-((T*46+j*31)%300),HK[1]-22),(HK[0]-90-j*50-((T*46+j*31)%300),HK[1]-22)],5.,'#FFFFFF',(.2,.2),.6) for j in range(3)] if T>12 else None
            c.restore()
        return board(go)
    T=t-80                                                       # she never lets anything lie about
    def go(c): KZ(c,2.0,870,GY-250);stube(c,t,6);sessel(c);k=T*1.1;c.save();c.translate(860,GY-190);c.scale(OS,OS);u=EASE['pop'](lin(2,6,T));oma(c,dict(takt=k,no=.8,mu='zu',hl=(-6.,-74.),el=(-78.,-62.)),t,rand='#FFF1C4',stk=30.+T*1.5);c.restore();p=(860+92*OS,GY-190-112*OS);faden(c,[(300,GY-420),(560,GY-330+8*sin(T*1.4)),(760,GY-300),p],5.)
    return board(go)
# ================================================================== 4  is that a jumper (0-124)
KX,KY_=900.,250.-212.;EX=1290.
def stand(k=1.,**q): return dict(COOL,**q)
def garn(c,P,t=0,w=5.): faden(c,P,w)
def b1(t):
    if t<36:
        S=Sie([(0,lambda t:dict(SITZ,ya=.6,px=.7,py=-.8,lid=(.35,.35),mu='schief',ar=((60.,-160.),(96.,-190.+16*sin(t*.5))),pr='flach',wr=-1.)),(9,lambda t:dict(SITZ,ya=.8,px=.9,lid=(.05,.05),mu='gerade',ar=((60.,-160.),(100.,-190.)),pr='griff',wr=-.8),3,'snap')],x=KX,y=KY_,sc=.95);E_=Er([(0,dict(BALL_)),(8,dict(HOCKE,sq=.74,lid=(1.,1.)),2,'snap'),(11,dict(HOCKE,lid=(1.,1.),ya=-.2)),(16,dict(COOL),5,'pop'),(27,dict(COOL,lid=(.42,1.),ti=-.16,hd=(6.,-426.)),3,'pop'),(33,dict(COOL),3)],x=lambda t:lerp(1900,EX,lin(0,8,t)),y=lambda t:lerp(-560,244,lin(0,8,t)**1.7),sc=1.,face=-1,rest=.97)
        def go(c):
            sh=ruckeln(t,8,s=10.);stadt(c,1.22+.001*t,1090+sh[0],20+sh[1],t,mond=(900,330,250),bis=2);S.draw(c,t,rand=RA,hinter=umh(c,t));k=(t%12)/12.;w=S.welt(t,(100,-226));diamant(c,w[0],w[1]-(120*sin(pi*k) if t<9 else 0),.85,k*6.28 if t<9 else 0.);garn(c,[(2600,190),(1900,150+10*sin(t*.2)),S.welt(0,(0,0)) if 0 else (EX+60,120)],t);E_.draw(c,t);staub(c,EX,246,(t-8)/11.,40.)
        return board(go)
    if t<66:                                                     # from the bottom to the top
        T=t-36;u=EASE['soft'](lin(3,24,T));E_=Er([(0,dict(COOL,ya=.1,px=0.,lid=(.42,.42)))],x=0.,y=0.,sc=1.,rest=.97)
        def go(c): himmel(c,960,520,430,t);KZ(c,3.5,lerp(10,4,u),lerp(-40,-400,u));E_.draw(c,t);T<30 and Pic(c)
        return board(go)
    T=t-66;LA=10
    def sx(T): return KX if T<24 else lerp(KX,KX+150,lin(24,30,T))
    S=Sie([(0,dict(SITZ,ya=.8,px=.9,lid=(.1,.1),mu='zu',wl=1.6)),(5,dict(SITZ,ya=.8,px=.9,lid=(1.,1.),mu='zaehne',al=((10.,-180.),(36.,-250.)),pl='flach',wl=-1.2,vl=1),3,'pop'),(LA,lambda T:dict(SITZ,ya=.3,ti=-.25+.06*sin(T*1.7),lid=(1.,1.),mu='selig',J=1.2,al=((-60.,-110.),(-20.,-70.+8*sin(T*1.7))),ar=((60.,-110.),(24.,-70.+8*sin(T*1.7))),hd=(-6.,-286.+5*sin(T*1.7))),2,'hau'),(24,dict(BALL_,lid=(1.,1.),mu='selig'),3,'snap'),(30,lambda T:dict(KUGELN[int(T//6)%2],lid=(1.,1.),mu='selig'),2,'snap')],x=sx,y=lambda T:KY_ if T<24 else lerp(KY_,244,lin(24,30,T)**2)-70*sin(pi*lin(24,30,T)) if T<30 else 244.-14*abs(sin(T*.55)),sc=.95,zwei=2)
    E_=Er([(0,dict(COOL,lid=(.42,.42))),(12,dict(COOL,lid=(.05,.05),mu='gerade',px=.6),3,'snap'),(20,dict(COOL,ya=.3,px=.2,py=1.,ti=.08,lid=(.1,.1),mu='gerade',al=((-70.,-280.),(-10.,-262.)),pl='griff',wl=.1,ar=((64.,-290.),(26.,-262.)),pr='griff',wr=3.),4,'pop'),(32,dict(COOL,ya=.7,px=.8,lid=(.15,.15),an=.9,mu='zaehne',ohr=-.5,al=((-70.,-260.),(-60.,-190.)),pl='faust',ar=((60.,-260.),(66.,-190.)),pr='faust'),4,'snap'),(42,dict(WUT,kr=0.,gr=1.1),3,'hau')],x=EX,y=244.,sc=1.,face=-1)
    def go(c):
        stadt(c,1.34,1090,70,t,mond=(900,330,250),bis=2);rs=.97-.07*EASE['snap'](lin(42,46,T));S.draw(c,T,rand=RA,hinter=umh(c,t));w=S.welt(T,(100,-226));T<LA and diamant(c,w[0],w[1],.85);T>=LA and diamant(c,lerp(w[0],KX+280,lin(LA,LA+9,T)) if T<LA+9 else KX+280,(lerp(w[1],220,lin(LA,LA+9,T)**2) if T<LA+9 else 220),.8,.3*lin(LA,LA+9,T));garn(c,[(2600,190),(1900,150+10*sin(t*.2)),(EX+60,130)],t);E_.draw(c,T,rest=rs);T>=30 and T%6<3 and klatsch(c,sx(T)-70,240,T%6,46.,6)
        if 42<=T<50: klatsch(c,EX-150,-70,T-42,50.,7,ROTH)
    return board(go)
# ================================================================== 5  and now you (0-176)
def um_mast(c,PX,PY,w,t,q,rand,hin=None,rest=1.):
    """round a pole like a flag"""
    k=cos(w);kk=(1 if k>=0 else -1)*max(.30,abs(k));c.save();c.translate(PX,PY+34*sin(w));c.rotate(-14*(1 if k>0 else -1)*abs(k));c.scale(-kk,1+.10*sin(w));c.translate(-250,185);katze(c,{**PFEIL,**dict(px=.9,mu='schief',al=((180.,-206.),(244.,-216.)),ar=((190.,-172.),(250.,-160.)),pl='griff',pr='griff',wl=-1.2,wr=-1.2),**q,'rest':rest},t,rand=rand,hinter=hin);c.restore();return sin(w)
VS=[('s',HAND,12),('e',HAND,12),('s',SPAGAT,9),('e',SPAGAT,9),('s',BALL_,8),('e',BALL_,8),('s',PFEIL,6),('e',PFEIL,6),('s',DREI,4),('e',DREI,4)]
def b2(t):
    PX,PY=MAST[0],-70.
    if t<66:
        er_=t>=34;T=t-34 if er_ else t;n=3.5 if er_ else 2.5;los=(22 if er_ else 20);Q=dict(pul=1,gurt=0) if er_ else SI;w0=lambda T:pi+2*pi*n*(T/float(los))**1.1;hin=None if er_ else umh(c_0,t) if 0 else None
        def go(c):
            stadt(c,1.16,2060,20,t,mond=(1060,350,250),ab=0,bis=3);G=Pic(c);hin=None if er_ else umh(c,t);rs=lerp(.90,.72,lin(4,los,T)) if er_ else 1.
            def wick(k): [G.group([(tube([(PX-12,-250+j*13),(PX+12,-244+j*13)],[5,5]),ROT)],lw=2.6) for j in range(int(k))]
            if T<4: S=(Er if er_ else Sie)([(0,PFEIL)],x=lambda T:1560.+T*90,y=lambda T:160-T*26,sc=1.);S.draw(c,T,rand=MO if er_ else RA,hinter=hin,rest=rs)
            elif T<los:
                w=w0(T);[G.line([(PX+rx*cos(w-.4-u),PY+34*sin(w-.4-u)-8) for u in np.linspace(0,1.4,8)],9.,'#DCE8FF' if not er_ else ROTH,(1,.1),.55) for rx in(420,300)];tief=um_mast(c,PX,PY,w,t,Q,MO if er_ else RA,hin,rs);tief<0 and G.group([(tube([(PX,180),(PX,-240)],[9,6],False),'#C9D4F6')],lw=3.6);er_ and wick((w-pi)/6.28*4)
            else:
                U=T-los;er_ and wick(14);V=dict(sp=((0.,-170.),(-6.,-220.),(24.,-270.),(52.,-288.)),hd=(90.,-300.),ti=.3,ya=.7,lid=(1.,1.),mu='schief',al=((-60.,-250.),(-140.,-270.)),pl='flach',wl=3.,ar=((90.,-210.),(20.,-170.)),pr='flach',wr=2.6,ll=((-50.,-100.),(-90.,-50.),(-70.,-10.)),lr=((60.,-110.),(80.,-56.),(110.,-12.)))
                S=(Er if er_ else Sie)([(0,dict(BALL_)),(3,V,3,'hau'),(9,dict(COOL,lid=(.42,.42)) if er_ else dict(V,ti=.2,lid=(.4,.4)),4,'pop')],x=lambda U:lerp(PX,PX+260,lin(0,3,U)),y=lambda U:lerp(-60,174,lin(0,3,U)**2),sc=1.05);S.draw(c,U,rand=MO if er_ else RA,hinter=hin,rest=rs)
            if er_: garn(c,[(PX,-190),(1700,60),(1300,110),(600,240)],t)
            else: diamant(c,PX+430,140,.8) if 0 else None
        return board(go)
    T=t-66;a=0
    for i,(wer,q,n) in enumerate(VS):
        if T<a+n: break
        a+=n
    else: i=99
    if i<99:
        d=T-a;er_=wer=='e';sg=1 if er_ else -1;rs=.72-.04*(i//2)
        def go(c):
            c1,c2_=('#8E2038','#A82C46') if er_ else ('#2C7F78','#379A90');c.clear(col(c1));G=Pic(c);[G.fill(poly([(960,620),polar((960,620),k*pi/9+T*.02*sg,1700),polar((960,620),k*pi/9+pi/18+T*.02*sg,1700)]),c2_) for k in range(18)];G.fill(ell(960,1010,560,60),TK,.22);u=EASE['pop'](lin(0,4,d));dreh=0.;y=960.
            if q is BALL_: dreh=-360*d/n*2*sg;y=820-60*sin(pi*d/n)
            if q is PFEIL: y=820
            if q is SPAGAT: y=lerp(700,960,EASE['snap'](lin(0,3,d)))
            c.translate(960+(lerp(-900,300,d/n)*sg*-1 if q is PFEIL else lerp(300*sg,0,u)),y);c.rotate(dreh);c.scale(1.9*(-sg),1.9);q2=dict(q,**(dict(ll=((-70.,-400.),(-60.,-460.),(-90.,-490.)),fl=-2.,ar=((60.,-190.),(120.,-230.)),wr=-.6) if q is HAND and er_ else {}));dreh and c.translate(0,170);katze(c,{**q2,**(dict(pul=1,gurt=0,rest=rs) if er_ else SI),'lid':q.get('lid',(.4,.4)),'mu':'schief'},t,rand='#FFC9C0' if er_ else RA,hinter=None if er_ else umh(c,t))
            if er_: c.resetMatrix();garn(c,[(1960,300+i*30),(1500,420+20*sin(T)),(1040,560)],t,9.)
        return board(go)
    U=T-a                                                        # nose to nose
    def go(c):
        c.clear(col('#8E2038'));G=Pic(c);z=4*sin(U*1.7);X=960+z;G.fill(poly([(X+130,-20),(1960,-20),(1960,1100),(X-130,1100)]),'#2C7F78');[G.line([(X+130,-20),(X-130,1100)],w_,cl,(1,1),sm=False) for w_,cl in((26.,TK),(12.,'#FFFFFF'))];k=EASE['pop'](lin(0,5,U));b=dict(sp=((-60.,-150.),(-30.,-204.),(20.,-260.),(50.,-290.)),hd=(96.,-318.),ti=.16,ya=.85,px=.95,lid=(.18,.18),an=.8,mu='zaehne',ohr=-.4,al=((-30.,-180.),(20.,-120.)),pl='faust',ar=((70.,-190.),(110.,-120.)),pr='faust',vr=0)
        for er_ in(True,False):
            sg=1 if er_ else -1;c.save();c.translate(X-sg*lerp(1300,505,k)+z*.4*sg,1270);c.scale(3.1*sg,3.1);katze(c,{**b,**(dict(pul=1,gurt=0,rest=.55) if er_ else SI)},t,rand='#FFC9C0' if er_ else RA,hinter=None if er_ else umh(c,t));c.restore()
        U>=4 and [G.line([polar((X,270),a_,60+(U*7+j*20)%60),polar((X,270),a_,120+(U*7+j*20)%60)],9.,'#FFE27A',(1,.2),sm=False) for j,a_ in enumerate(np.linspace(-2.7,-.4,7))]
    return board(go)
# ================================================================== 6  over everything (0-226)
RF=[(i*25.,(17.,20.,15.,21.,18.,23.,16.,20.,24.,18.,21.,26.)[i%12]) for i in range(-2,16)]
def hoehe(x):
    """the roof under x, or how high one is in between"""
    for i,(rx,h) in enumerate(RF):
        if rx-9.5<=x<=rx+9.5: return h,0.
        if i+1<len(RF) and rx+9.5<x<RF[i+1][0]-9.5: u=(x-rx-9.5)/(RF[i+1][0]-rx-19.);return lerp(h,RF[i+1][1],u)+3.4*sin(pi*u),sin(pi*u)
    return 18.,0.
def haus3(c,K,x,h,z,b,tz,i,an=.4):
    R=random.Random(i*31+int(z)*7);cl=mixc(('#5A6CB8','#6A62AE','#4F74B4','#7A66B0')[i%4],'#27347C',min(.7,max(0,(K.tief((x,h,z))-40)/170.)));quader(c,K,x-b,x+b,0,h,z-tz,z+tz,cl,3.)
    if K.o[2]<z-tz:
        for a in range(5):
            for e in range(4):
                if R.random()<.7: u=x-b+1.5+a*(2*b-3)/5.;v=h-3.4-e*3.6;v>1 and flaeche(c,K,[(u,v,z-tz-.02),(u+1.6,v,z-tz-.02),(u+1.6,v+2.2,z-tz-.02),(u,v+2.2,z-tz-.02)],LA if R.random()<.35 else '#2A3676',1.6)
    if i%3==0: quader(c,K,x+b*.4,x+b*.4+1.6,h,h+3.2,z+tz*.3,z+tz*.3+1.6,'#A05A6E',2.6)
    elif i%3==1: quader(c,K,x-b*.6,x-b*.6+3.,h,h+2.4,z+tz*.2,z+tz*.2+3,'#8597E0',2.6)
def kater3(c,K,P,q,t,sc=.0180,fl=1,rand=MO,hin=None,**k):
    p=K.p(P);m=K.mass(P)*sc;c.save();c.translate(*p);c.scale(m*fl,m);o=katze(c,{**q,**k},t,rand=rand,hinter=hin);c.restore();return p,m
def c1_(t):
    if t<84:
        xs=lambda t:8.+1.62*t;xe=lambda t:-4.+1.68*t;C=xs(t)-5
        def go(c):
            himmel(c,1300-t*3,240,170,t);u=EASE['soft'](lin(6,78,t));K=Kam((C-4+26*u,32-3*u+5*sin(pi*u),-27+13*u),(C+5-4*u,20,0),1000.,.10*sin(pi*u));L=[]
            for i,(rx,h) in enumerate(RF):
                L.append((K.tief((rx,h,0)),rx,h,0,9.5,7.,i))
                for z,k in((34,3),(66,5),(100,8)): R=random.Random(i*13+k);L.append((K.tief((rx+k*2,h,z)),rx+k*2,h+R.uniform(-6,9),z,9.,9.,i+k))
            for d,rx,h,z,b,tz,i in sorted(L,reverse=True):
                if d>2 and abs(rx-C)<120: haus3(c,K,rx,h,z,b,tz,i)
            # the wool, over all the edges
            x1=xe(t);F=[];
            for rx,h in RF:
                for e in(-9.5,9.5):
                    if rx+e<x1-1: F.append((rx+e,h+.15,.3))
            h1,j1=hoehe(x1);F.append((x1-1,h1+1.6,.0));F=[K.p(f) for f in F if K.tief(f)>1.];len(F)>2 and garn(c,[(float(a),float(b)) for a,b in F][-9:],t,5.)
            for x0,sie in((xs(t),1),(x1,0)): h0,jj=hoehe(x0);q=gal(t/9.+(0 if sie else .4)) if jj<.12 else dict(PFEIL) if jj>.4 else gal(.45);kater3(c,K,(x0,h0,-1.+sie*.6),{**q,**(SI if sie else dict(pul=1,gurt=0,rest=lerp(.55,.36,t/84.)))},t,fl=1,rand=RA if sie else MO,hin=umh(c,t) if sie else None,lid=(.35,.35) if sie else (.15,.15),mu='schief' if sie else 'gerade')
            striche(c,t,.04,8,al=.35)
        return board(go)
    if t<124:                                                    # from down in the street
        T=t-84;SP=[(0,1,1),(4,1,0),(10,-1,1),(14,-1,0),(20,1,1),(24,1,0),(30,-1,1),(34,-1,0)]
        def go(c):
            himmel(c,960,470,300,t);K=Kam((0.,0.,0.),(.0,40.,.6),1050.,.06*sin(T*.1));
            for y0 in range(24,0,-3):
                for sg in(-1,1):
                    cl=('#5A6CB8','#6A62AE')[sg>0];g=max(0,min(.65,(24-y0)/34.));flaeche(c,K,[(sg*6,y0-3,-30),(sg*6,y0,-30),(sg*6,y0,30),(sg*6,y0-3,30)],mixc(cl,'#1B2358',g),0)
                    if y0%6==0:
                        for z in range(-26,28,7): an=random.Random(y0*3+z+sg).random()<.35;flaeche(c,K,[(sg*5.98,y0-3,z),(sg*5.98,y0-.6,z),(sg*5.98,y0-.6,z+3),(sg*5.98,y0-3,z+3)],LA if an else '#222C64',2.)
            for sg in(-1,1): flaeche(c,K,[(sg*6,23.4,-30),(sg*6,24.2,-30),(sg*6,24.2,30),(sg*6,23.4,30)],'#8597E0',3.);flaeche(c,K,[(sg*6,24,-30),(sg*5.4,24,-30),(sg*5.4,24,30),(sg*6,24,30)],'#5466B4',3.)
            for y0,z0 in((17,6.5),(12,-6.5)): P=[K.p((lerp(-6,6,u),y0-1.6*sin(pi*u),z0)) for u in np.linspace(0,1,9)];Pic(c).line([(float(a),float(b)) for a,b in P],4.,'#DCE8FF',(1,1));[(lambda p,m:Pic(c,3.).group([(R4(p[0]-m*1.,p[1],m*2.,m*2.6),('#F1EDFA','#E8A03A','#54B0A0')[k])]))(K.p((-3.4+k*3.,y0-1.3,z0)),K.mass((0,y0,z0))) for k in range(3)]
            FP=[]
            for i,(f,sg,sie) in enumerate(SP):
                z=-5.4+i*1.5;d=8.
                if not sie and T>=f: FP+= [(-sg*6.,24.,z),(sg*6. if T>=f+d else lerp(-sg*6,sg*6,(T-f)/d),24.+(0 if T>=f+d else 2*sin(pi*(T-f)/d)),z)]
            FQ=[K.p(p) for p in FP];len(FQ)>1 and [garn(c,[tuple(map(float,FQ[j])),tuple(map(float,FQ[j+1]))],t,4.5) for j in range(len(FQ)-1)]
            for i,(f,sg,sie) in enumerate(SP):
                u=(T-f)/8.;z=-5.4+i*1.5
                if 0<=u<=1: P=(lerp(-sg*8,sg*8,u),24.+2.2*sin(pi*u),z);kater3(c,K,P,{**PFEIL,**(SI if sie else dict(pul=1,gurt=0,rest=.34))},t,.0150,sg,RA if sie else MO,umh(c,t) if sie else None)
        return board(go)
    if t<172:                                                    # mine. mine. mine
        T=t-124;W=[(0,'s'),(9,'e'),(18,'s'),(25,'e'),(31,'s'),(36,'e')];x=lambda T:lerp(-430,120,T/48.);hold=[w for f,w in W if T>=f][-1]
        def go(c):
            c.clear(col('#E9A83A'));G=Pic(c);[G.fill(poly([(960,540),polar((960,540),k*pi/14+T*.006,1700),polar((960,540),k*pi/14+pi/28+T*.006,1700)]),'#F4BE58') for k in range(28)]
            K1=[(0,dict(PFEIL,al=((130.,-230.),(210.,-270.)),pl='griff',wl=-.3,ar=((150.,-170.),(230.,-150.)),pr='offen',wr=.2)),(9,dict(PFEIL,al=((130.,-250.),(180.,-320.)),pl='offen',wl=-1.,ar=((150.,-170.),(220.,-190.)),pr='griff',wr=-.1),3,'snap'),(18,dict(PFEIL,al=((150.,-190.),(230.,-200.)),pl='offen',ar=((140.,-160.),(200.,-110.)),pr='offen',wr=.6),3,'snap'),(25,dict(PFEIL,al=((130.,-240.),(200.,-290.)),pl='griff',wl=-.7,ar=((140.,-170.),(210.,-130.)),pr='offen',wr=.4),3,'snap'),(31,dict(PFEIL,al=((150.,-190.),(230.,-220.)),pl='offen',ar=((140.,-160.),(226.,-160.)),pr='offen',wr=.1),2,'snap'),(36,dict(PFEIL,al=((60.,-150.),(-10.,-110.)),pl='griff',wl=2.6,ar=((140.,-240.),(190.,-310.)),pr='zeig',wr=-1.2,lid=(.42,.42),mu='schief'),3,'pop')]
            for sie in(1,0):
                f=-1 if sie else 1;S=(Sie if sie else Er)([(a,b if not (sie and a==36) else dict(PFEIL,lid=(-.1,-.1),mu='o',J=.8,al=((150.,-190.),(230.,-200.)),pl='offen',ar=((140.,-160.),(226.,-150.)),pr='offen'),*r_) for a,b,*r_ in K1],x=lambda T:960+f*x(T)-f*60,y=lambda T:(740. if sie else 1020.)-50*sin(pi*T/48.),sc=1.9,face=f,zwei=1);S.draw(c,T,rand='#FFF0C0',hinter=umh(c,t) if sie else None,rest=1. if sie else .28)
                if (hold=='s')==bool(sie): w=S.welt(T,tuple(S.at(T)['al' if (hold=='s') or T<30 or T>=36 else 'ar'][-1]));dia=(w[0]+f*20,w[1]-20)
            diamant(c,dia[0],dia[1],1.7,T*.12);[stern(c,dia[0],dia[1],lerp(60,150,(T-f)/5.),T*.3) for f,w in W[1:] if 0<=T-f<4]
            garn(c,[(-40,900),(300,760),(960+x(T)-60,1020-206*1.9)],t,9.)
        return board(go)
    T=t-172                                                      # straight up
    def go(c):
        himmel(c,1500,300,200,t);c.save();c.translate(960,540);c.rotate(lerp(-90,-90,1)+0);u=lin(0,54,T);V=T*34.;c.scale(1.05,1.05);c.rotate(8*sin(T*.05))
        # the tower lies on its side: to the right is up
        G=Pn(c,5.,MO,(4.,-4.));G.group([(R4(-1300,210,2600,900),'#6A78C4')],[(R4(-1300,210,2600,70),'#9FB2EC'),(R4(-1300,520,2600,600),'#46539C')])
        for k in range(-3,6): xx=k*330-V%330;G.group([(rrect(xx,330,150,96,48),'#2A3676' if (k+int(V//330))%3 else LA)],[(R4(xx,390,160,50),'#1E2860' if (k+int(V//330))%3 else LAD)],lw=4.4);G.group([(R4(xx+220,196,26,900),'#8597E0')],[(R4(xx+220,560,26,600),'#5466B4')],lw=4.2)
        E_=Er([(0,lambda T:gal(T/8.,lid=(.15,.15),mu='zaehne',an=.6))],x=lambda T:lerp(-430,120,EASE['soft'](u)),y=214.,sc=1.15,rest=.2);S=Sie([(0,lambda T:gal(T/8.+.4,lid=(.1,.1),mu='gerade',an=.4)),(40,dict(DUCK,lid=(1.,1.),mu='o',J=.8),4,'pop')],x=lambda T:lerp(210,-260,EASE['soft'](lin(4,44,T)))-(max(0,T-44)*34),y=214.,sc=1.1)
        garn(c,[(-1300,180),(-800,196),(E_.x(T)-120,40)],t);S.draw(c,T,rand=RA,hinter=umh(c,t));o=E_.draw(c,T,vor=lambda G_,q,out:diamant(c,q['hd'][0]+74,q['hd'][1]+36,.62));c.restore();striche(c,t,pi/2,12,al=.45)
    return board(go)
# ================================================================== 7  all of it (0-122)
HOCH_=dict(sp=((0.,-226.),(-8.,-284.),(-4.,-356.),(4.,-406.)),sr=(30.,22.,38.,17.),hd=(14.,-458.),ti=-.06,ya=.6,px=.4,lid=(.42,.42),mu='schief',al=((-70.,-330.),(-20.,-250.)),pl='faust',wl=.6,ar=((74.,-420.),(96.,-530.)),pr='griff',wr=-1.4,ll=((-20.,-150.),(-64.,-126.),(-10.,-100.)),fl=.3,lr=((22.,-128.),(8.,-62.),(16.,-14.)),fr=.2,sw=((-60.,-200.),(-140.,-210.),(-190.,-300.),(-150.,-380.)))
NACKT=dict(sp=((0.,-190.),(-4.,-244.),(4.,-306.),(10.,-350.)),hd=(18.,-396.),ti=0.,ya=.1,px=0.,lid=(-.2,-.2),pu=.5,mu='o',J=.8,br_=8.,ohr=.2,al=((-60.,-250.),(22.,-226.)),pl='flach',wl=.4,vl=1,ar=((66.,-260.),(-14.,-250.)),pr='flach',wr=2.7,ll=((10.,-110.),(-10.,-52.),(10.,-14.)),lr=((26.,-112.),(8.,-54.),(30.,-14.)),sw=((-60.,-150.),(-70.,-90.),(20.,-110.),(80.,-150.)))
def spitze_(c,x,y,h=520):
    G=Pn(c,5.4,MO,(6.,4.));G.group([(blob([(x-300,y+h+260,0),(x-190,y+h),(x-60,y+h*.40),(x,y,0),(x+60,y+h*.40),(x+190,y+h),(x+300,y+h+260,0)]),'#54709E')],[(blob([(x-400,y+h+300,0),(x-300,y,0),(x-6,y,0),(x-40,y+h*.5),(x-80,y+h+300,0)]),'#34487E')]+[(tube([(x-300,y+110+i*96),(x,y+128+i*96),(x+300,y+110+i*96)],[3,3,3]),'#2E4076') for i in range(7)],lw=5.4);G.group([(ell(x,y-2,17,15),GU)],lw=4.)
def v1(t):
    if t<48:
        E_=Er([(0,dict(BALL_)),(4,HOCH_,4,'hau'),(26,dict(HOCH_,ya=.8,px=.9,py=.7,lid=(.5,.5)),4,'pop')],x=930.,y=lambda t:lerp(980,790,EASE['out'](lin(0,5,t))),sc=1.08,rest=.16)
        S=Sie([(0,dict(DUCK)),(20,dict(HOCKE,ya=-.4,px=-.4,py=-1.,lid=(.1,.1),mu='o',J=.7),3,'pop'),(29,dict(HOCKE,ya=-.4,px=-.5,py=-.9,lid=(.42,.42),mu='schief',ti=.08),4,'pop'),(36,dict(HOCKE,ya=-.4,px=-.5,py=-.9,lid=(.42,.42),mu='schief',ti=.08,al=((-30.,-150.),(-96.,-206.)),pl='zeig',wl=-2.2,vl=1),3,'snap')],x=1130.,y=lambda t:lerp(1340,1064,EASE['pop'](lin(18,23,t))),sc=1.12)
        def go(c): himmel(c,960,430,400,t);fern(c,900,.3,1160,'#2F3F8A',2,(120,300));KZ(c,1.+.001*t,960,540);spitze_(c,930,786);garn(c,[(-60,1050),(420,960),(740,860+6*sin(t*.3)),(890,560),(924,372)],t,5.5);o=E_.draw(c,t);w=E_.welt(t,tuple(E_.at(t)['ar'][-1]));t>=5 and (diamant(c,w[0]+14,w[1]-46,1.05),funkel(c,w[0]+40,w[1]-70,t-9,80.));S.draw(c,t,rand=RA,hinter=umh(c,t));39<=t<46 and klatsch(c,1000,810,t-39,50.,6)
        return board(go)
    if t<80:
        T=t-48;E_=Er([(0,dict(HOCH_,ya=.8,px=.9,py=.6,lid=(.5,.5))),(7,dict(HOCH_,ya=.8,px=.9,py=.6,lid=(.2,.2),mu='gerade'),3,'pop'),(12,dict(HOCH_,ya=.2,px=.0,py=1.,no=.5,ti=.06,lid=(.2,.2),mu='gerade'),3,'snap'),(18,dict(HOCH_,ya=.2,px=.0,py=1.,no=.5,ti=.06,lid=(-.2,-.2),pu=.7,mu='o',J=.9,ohr=.3),2,'snap'),(23,NACKT,3,'hau')],x=960.,y=lambda T:1420.+(0 if T<23 else 20),sc=lambda T:2.3,rest=.0)
        def go(c): himmel(c,960,470,470,t);sh=ruckeln(T,23,s=10.);c.translate(*sh);T<23 and diamant(c,*(lambda w:(w[0]+30,w[1]-92))(E_.welt(T,tuple(E_.at(T)['ar'][-1]))),2.2);E_.draw(c,T);T>=23 and diamant(c,1190+(T-23)*4,90+(T-23)**2*13,2.2,(T-23)*.2);garn(c,[(-60,1040),(500,900+8*sin(T*.4)),(880,740),(952,652 if T>=23 else 1420-372*2.3)],t,9.);T>=24 and [Pic(c).fill(ell(1003+sg*62-20,560,26,13),'#FF5A78',.55) for sg in(-1,1)]
        return board(go)
    T=t-80                                                       # so that's where it went
    lk=EASE['soft'](lin(10,38,T))
    def go(c):
        himmel(c,1240,300,170,t);c.save();c.translate(0,170);fern(c,2400,.12,800,'#3C4E9E',1,(160,420));c.restore();KZ(c,.255,3560,330);G=Pic(c,12.);G.group([(R4(-420,300,720,1600),'#5A6CB8')],[(R4(-420,300,120,1600),'#34427E')],lw=14.);G.group([(poly([(-480,310),(-60,20),(360,310)]),'#8E5B7E')],[(poly([(-480,310),(-60,20),(-140,310)]),'#5E3A5E')],lw=14.);G.fill(ell(130,520,330,330),LA,.20);G.group([(R4(20,390,220,250),LA)],[(R4(20,580,220,60),LAD)],lw=12.);G.line([(130,390),(130,640)],12.,TK,(1,1),sm=False)
        G.fill(R4(-4000,1500,16000,1400),'#1F2A68');daecher(c,t);G.fill(R4(-4000,1500,16000,40),'#7F93DC');G.fill(R4(-4000,1540,16000,1400),'#2A3678');G.group([(R4(6700,-260,330,1700),'#6A78C4')],[(R4(6700,-260,110,1700),'#46539C')],lw=14.);G.group([(poly([(6650,-240),(6865,-840),(7080,-240)]),'#54709E')],[(poly([(6650,-240),(6865,-840),(6840,-240)]),'#34487E')],lw=14.);G.group([(ell(6865,-60,90,90),'#FFF1C4')],lw=12.);c.save();c.translate(6865,-836);c.scale(1.5,1.5);katze(c,dict(NACKT,pul=1,gurt=0,rest=0.),t);c.restore()
        PF_=[(130,600),(320,560),(396,246),(846,30),(954,30),(1506,244),(1614,174),(2030,-200),(2526,174),(2654,284),(3160,44),(3586,284),(3714,204),(4300,-120),(4726,204),(4834,264),(5300,40),(5926,264),(6034,184),(6700,-230),(6865,-1330)];garn(c,PF_[::-1],t,17.)
        n=len(PF_)-1;u=(1-lk)*n;i=min(n-1,int(u));p=(lerp(PF_[i][0],PF_[i+1][0],u-i),lerp(PF_[i][1],PF_[i+1][1],u-i));0<lk<1 and (Pic(c).fill(ell(p[0],p[1],150,150),'#FFFFFF',.22),Pic(c).fill(poly([(p[0]+a*(110 if k%2==0 else 26),p[1]+b*(110 if k%2==0 else 26)) for k,(a,b) in enumerate([(cos(j*pi/4+T*.2),sin(j*pi/4+T*.2)) for j in range(8)])]),'#FFFFFF'))
    return board(go)
# ================================================================== 8  she's run out of wool (0-62)
def k1(t):
    TG=(24,32,44);zug=sum(EASE['snap'](lin(a,a+2,t))*(1-EASE['soft'](lin(a+3,a+7,t))) for a in TG[:2])+EASE['hau'](lin(40,48,t))*1.6
    def go(c):
        z=1.75 if t<18 else lerp(1.75,2.35,EASE['snap'](lin(18,22,t)));KZ(c,z,lerp(800,860,sm(18,22,t)),GY-300);stube(c,t,6);sessel(c);k=t*2.2 if t<18 else 18*2.2;st=t>=18;q=dict(takt=k,no=.8,mu='zu',lean=.02*sin(k)-.05*zug)
        if st: q.update(hr=(100.+44*zug,-78.-30*zug),er=(98.+20*zug,-34.-10*zug),pr='griff',nr=-2.72,ruh=0.)
        c.save();c.translate(860,GY-190);c.scale(OS,OS);oma(c,q,t,rand='#FFF1C4',stk=(120.+t*3.4 if not st else 181.));c.restore();p=(860+(92+44*zug)*OS,GY-190-(112+30*zug)*OS);a=(120,GY-300);zz=(9*sin(t*2.8)*math.exp(-((t-18)%9)*.18)) if st else 14*sin(t*1.9);garn(c,[a,(lerp(a[0],p[0],.5),lerp(a[1],p[1],.5)+(0 if st else 50)+zz),p],t,5.);klatsch(c,p[0],p[1],t-18,60.,7);t>=47 and striche(c,t,.4,10)
        if t<18: [Pic(c).line([(860+sg*(150+(t*5+j*9)%26),GY-330-j*22),(860+sg*(180+(t*5+j*9)%26),GY-338-j*22)],5.,'#FFF6E0',(1,.2),.8) for sg in(-1,1) for j in(0,1)]
    return board(go)
# ================================================================== 9  and back again (0-112)
def z1(t):
    if t<18:
        E_=Er([(0,dict(NACKT)),(5,dict(NACKT,sp=((20.,-196.),(6.,-250.),(-24.,-306.),(-46.,-340.)),hd=(-52.,-388.),mu='schrei',al=((40.,-300.),(100.,-290.)),ar=((60.,-320.),(120.,-340.)),pl='offen',pr='offen',wl=.2,wr=-.3,ll=((60.,-150.),(100.,-120.),(140.,-120.)),lr=((70.,-170.),(120.,-150.),(160.,-160.))),2,'hau')],x=lambda t:930.-max(0,t-6)**2*22,y=lambda t:790.+max(0,t-6)**1.6*8,sc=1.08,rest=0.,zwei=1);S=Sie([(0,dict(HOCKE,ya=-.4,px=-.5,py=-.9,lid=(.42,.42),mu='selig')),(9,dict(PFEIL,rot=pi*.0,lid=(-.2,-.2),mu='schrei',pl='offen',pr='offen'),2,'hau')],x=lambda t:1130.-max(0,t-10)**2*30,y=lambda t:1064.-max(0,min(6,t-9))*50,sc=1.12,face=lambda t:1 if t<9 else -1,zwei=1)
        def go(c): himmel(c,960,430,400,t);fern(c,900,.3,1160,'#2F3F8A',2,(120,300));spitze_(c,930,786);E_.draw(c,t);S.draw(c,t,rand=RA,hinter=umh(c,t));t<9 and diamant(c,*(lambda w:(w[0]+20,w[1]-30))(S.welt(t,tuple(S.at(t)['ar'][-1]))),1.);w=E_.welt(t,(0,-350) if t<5 else (-46,-346));garn(c,[(-60,900),(lerp(-60,w[0],.5),lerp(900,w[1],.5)),w],t,6.);klatsch(c,w[0],w[1],t-4,80.,9);t>=8 and striche(c,-t,.25,12)
        return board(go)
    if t<72:                                                     # past everything they've been so good at
        T=t-18;C=230.-2.65*T;BM=(14,29,43)
        def go(c):
            himmel(c,960,330,200,t);sh=ruckeln(T,*BM,s=16.);c.translate(*sh);K=Kam((C-13,33+2.*sin(T*.2),-9.+4*sin(T*.13)),(C+12,22,0.),760.,.16*sin(T*.21));L=[]
            for i,(rx,h) in enumerate(RF):
                L.append((K.tief((rx,h,0)),rx,h,0,9.5,7.,i))
                for zz_,k in((34,3),(-36,5),(66,8)): L.append((K.tief((rx+k*2,h,zz_)),rx+k*2,h+4*sin(i*3.+k),zz_,9.,9.,i+k))
            for d,rx,h,zz_,b,tz,i in sorted(L,reverse=True):
                if d>9: haus3(c,K,rx,h,zz_,b,tz,i)
            w=.4*sin(T*.5);p=K.p((C+3,25.+1.2*sin(T*.4),0.));q=K.p((C+10,26.5+1.5*sin(T*.4-1),-6.6+.8*sin(T*.3)))
            def einer(p,s,sie):
                c.save();c.translate(*p);c.rotate(math.degrees(w+(.3 if sie else 0)));c.scale(s,s);c.translate(0,230);katze(c,{**FLIEG,**dict(mu='schrei',J=.9,lid=(-.2,-.2),pu=.4,al=((-70.,-330.+20*sin(T)),(-130.,-400.+30*sin(T))),ar=((70.,-330.-20*sin(T)),(130.,-400.-30*sin(T))),pl='offen',pr='offen',wl=-2.,wr=-1.1,gl=1.,gr=1.),**(SI if sie else dict(pul=1,gurt=0,rest=0.))},t,rand=RA if sie else MO,hinter=umh(c,t) if sie else None);sie and diamant(c,130,-440-30*sin(T),1.2);c.restore()
            einer(q,.80,1);einer(p,1.5,0);garn(c,[(p[0],p[1]-60),(lerp(p[0],960,.6),760),(960+60*sin(T*.3),1120)],t,13.);[stern(c,p[0]+230*(-1)**i,p[1]+60,lerp(60,130,(T-f)/6.),T*.2) for i,f in enumerate(BM) if 0<=T-f<5];striche_kreis(c,10+6*sin(T*.3),'#DCE8FF',.35,12)
        return board(go)
    if t<86:                                                     # in at the window
        T=t-72;u=lin(3,11,T)
        def go(c):
            sh=ruckeln(T,3,s=18.);KZ(c,1.0,-300+sh[0],520+sh[1]);stube(c,t,6);sessel(c);reihe(c,t,-1.,er=False,pu=.7,lid=0.);garn(c,[(-885,330),(-100,360),(980,520)],t,6.)
            if T>=2: x,y=lerp(-885,720,u),lerp(310,560,u)-90*sin(pi*u);[(c.save(),c.translate(x-k*190,y+40-k*30),c.rotate(-20+T*30*k),c.scale(1.05,1.05),c.translate(-60,190),katze(c,{**PFEIL,**dict(mu='schrei',lid=(-.2,-.2),al=((-60.,-250.),(-130.,-300.)),pl='offen',wl=-2.5),**(SI if k else dict(pul=1,gurt=0,rest=0.))},t,rand=LAM),c.restore()) for k in(1,0)];striche(c,-t,.15,12)
        return board(go)
    T=t-86;i=min(5,T//4);d=T-i*4                                 # click click click
    P2=[(STURZ,FLIEG),(BALL_,HAND),(SPAGAT,PFEIL),(dict(FLIEG),BALL_),(HAND,SPAGAT),(ZEHEN,ZEHEN)]
    def go(c):
        G=Pic(c);G.fill(R4(0,0,1920,1080),'#5A1030');c.save();c.translate(960,540);c.rotate(T*1.4);[G.fill(poly([(0,0),polar((0,0),k*pi/8,1500),polar((0,0),k*pi/8+pi/16,1500)]),'#7A1838' if k%2 else '#1F5E5A') for k in range(16)];c.restore();a=(.7,-.6,.2,-1.0,.45,-.25)[int(i)]
        for k,(xx,cl) in enumerate(((720,'#F6EBD2'),(1210,'#BFEDE6'))):
            def er(): c.save();c.translate(xx,960);z=1.35+.05*d;c.scale(z*(1 if k else -1),z);katze(c,{**P2[int(i)][k],**(SI if k else {})},t,rand=None);c.restore()
            silh(c,er,cl)
        n=4+int(i)*3;P=[]
        for k in range(n*7): b=k*2*pi/7+i;rr=(520-60*sin(k*.8+i))*(1-.25*k/(n*7));P.append((960+rr*cos(b)*1.45,560+rr*sin(b)*.62+(k/(n*7)-.5)*420))
        faden(c,P,9.)
        for sg in(-1,1): b=a*sg+(0 if sg>0 else pi);m=(960,540);q0,q1=polar(m,b,lerp(1300,900,EASE['snap'](lin(0,2,d)))),polar(m,b+pi,lerp(200,420,EASE['snap'](lin(0,2,d))));G.group([(tube([q0,q1],[22,12],False),'#D7DEF2')],[(tube([add(q0,(0,9)),add(q1,(0,6))],[9,5],False),'#97A2CC')],lw=6.)
        T>=20 and gestrick(c,lerp(1100,-60,EASE['soft'](lin(20,26,T))),1100)
    return board(go)
# ================================================================== 10  it's got two holes at the top (0-168)
def doppel(c,x,y,s,t,ql,qr,zug=0.,rand=LAM,arme=None,knet=0.,schraeg=0.):
    """one jumper, two cats. ql: him, qr: her (heads: hd, ti, lid ..). zug: how far they pull it"""
    G=Pn(c,4.6,rand,(-5.,4.));c.save();c.translate(x,y);c.scale(s,s);w=58+zug;A={**Q0,'gurt':0};b=2*sin(t*.14)
    for sg,f in((-1,(KB,KD,WB)),(1,(SI['fell'][0],SI['fell'][1],'#FFFFFF'))):                                  # tails, feet
        X=sg*(w+54);G.group([(tube([(X,-10),(X+sg*60,20),(X+sg*96,-20),(X+sg*(70+8*sin(t*.2+sg)),-70)],[13,14,13,9],False),f[0])],[(tube([(X,-2),(X+sg*60,28),(X+sg*96,-12)],[6,7,6],False),f[1])])
        for u in(-26,30): G.group([(blob([(sg*w+u-26,-10),(sg*w+u-22,16,0),(sg*w+u+30,16,0),(sg*w+u+36,2),(sg*w+u+10,-16)]),f[2])],lw=4.)
    hl,hr=(-w*1.0,-196.-b),(w*1.0,-192.-b);B=[(-w-92,0,0),(-w-100,-70),(-w-66,-150),(-w-34,-190,0),(-w+34,-190,0),(-w*.35,-150-zug*.05),(0,-142+zug*.18),(w*.35,-150-zug*.05),(w-34,-188,0),(w+34,-188,0),(w+66,-150),(w+100,-70),(w+92,0,0),(0,16)]
    S=[(tube([(-w-130,-128+i*42),(0,-112+i*42+zug*.12),(w+130,-128+i*42)],[8,8,8]),('#54B0A0','#F6EBD2')[i%2]) for i in range(4)]+[(tube([(-w-130,-140+j*14),(0,-124+j*14),(w+130,-140+j*14)],[1.3]*3),ROTD) for j in range(12)]+[(blob([(-w-160,-220,0),(-w-46,-220,0),(-w-60,-60),(-w-30,40,0),(-w-160,40,0)]),ROTD,.6)];G.group([(blob(B),ROT)],S)
    for h,sg in((hl,-1),(hr,1)): G.group([(tube([(h[0]-23,h[1]+8),(h[0]+23,h[1]+8)],[13,13],False),'#F6EBD2')])
    q1={**A,**ql};q1['hd']=add(ql.get('hd',(0,0)),(hl[0]+6,hl[1]-44));q2={**A,**SI,**qr};q2['hd']=add(qr.get('hd',(0,0)),(hr[0]-6,hr[1]-44));kopf(G,q1,t);kopf(G,q2,t)
    ar=arme or {}
    for sg,k,wc in((-1,'l',WB),(1,'r','#FFFFFF')):                # one sleeve each ..
        o=(sg*(w+58),-150.);E,W=ar.get(k,((sg*(w+104),-96.),(sg*(w+72),-34.)));m=lin2(E,W,.72);G.group([(z,wc) for z in handp(W,ar.get('w'+k,1.6),ar.get('p'+k,'ruhe'),1.02,-sg)]);G.group([(tube([o,E,m],[29,26,22]),ROT)],[(tube([polar(lin2(o,E,.7),0,40),polar(lin2(o,E,.7),pi,40)],[6,6],False),'#54B0A0'),(tube([add(o,(-10,10)),add(E,(-9,10)),add(m,(-6,8))],[16,13,11]),ROTD,.7)],root=[(o[0],o[1],28)]);G.group([(tube([polar(m,atan2(W[1]-E[1],W[0]-E[0])+pi/2,18),polar(m,atan2(W[1]-E[1],W[0]-E[0])-pi/2,18)],[8,8],False),'#F6EBD2')],lw=3.8)
    o=(0.,-128.+zug*.15);k_=knet;E=(6.,-84.);W=(0.,-40.);[G.group([(z,cl) for z in handp((sg*17,W[1]+4-(10*max(0,sin(t*.5+(0 if sg<0 else pi)))*k_ if sg>0 else 0)),1.6,'ruhe',.95,-sg)],lw=4.) for sg,cl in((-1,WB),(1,'#FFFFFF'))];G.group([(tube([o,E,(0,-50)],[34,36,34]),ROT)],[(tube([(-50,-92),(50,-92)],[6,6],False),'#F6EBD2'),(tube([(-22,-128),(-20,-50)],[12,12]),ROTD,.6)],root=[(0,-128,30)]);G.group([(tube([(-32,-46),(32,-46)],[8,8],False),'#F6EBD2')],lw=3.8);c.restore()
def reihe2(c,t,blick,**k):
    """the others, moved together a bit"""
    reihe(c,t,blick,er=False,**k)
DX,DS=-164.,.86
def s1(t):
    ST=(44,62);zug=70*EASE['soft'](lin(ST[0],ST[1]-3,t))*(1-lin(ST[1]-2,ST[1],t)) if t<ST[1] else 0.;kn=sm(84,94,t)*(1-sm(128,136,t))
    H=lambda *K:Fig([(0,dict(hd=(0.,0.),ya=0.,lid=(-.1,-.1),pu=.4,mu='gerade'))]+list(K),zwei=2)
    er_=[(0,dict(ya=0.,lid=(-.1,-.1),pu=.4,mu='gerade')),(24,dict(ya=.7,px=.9,lid=(-.1,-.1),pu=.4,mu='gerade')),(32,dict(ya=.7,px=.9,lid=(-.2,-.2),pu=.3,mu='o',J=.9,br_=8.)),(42,dict(ya=-.8,px=-.9,ti=-.24,hd=(-26.,8.),lid=(.1,.1),an=.7,mu='zaehne')),(62,dict(ya=.3,ti=.35,hd=(26.,10.),lid=(1.,1.),mu='gerade')),(70,dict(ya=.5,px=.8,lid=(.1,.1),pu=.3,mu='gerade')),(96,dict(ya=.6,px=.9,py=.5,lid=(.05,.05),pu=.4,mu='gerade',br_=5.)),(126,dict(ya=.2,px=.6,lid=(-.1,-.1),pu=.5,mu='gerade')),(140,dict(ya=.15,px=0.,lid=(.45,.45),pu=.3,mu='schief',ti=.05)),(154,dict(ya=.3,lid=(1.,1.),mu='selig',ti=.16,hd=(8.,4.)))]
    sie_=[(0,dict(ya=0.,lid=(-.1,-.1),pu=.4,mu='gerade')),(26,dict(ya=-.7,px=-.9,lid=(-.1,-.1),pu=.4,mu='gerade')),(32,dict(ya=-.7,px=-.9,lid=(-.2,-.2),pu=.3,mu='o',J=.9,br_=8.)),(42,dict(ya=.8,px=.9,ti=.24,hd=(26.,8.),lid=(.1,.1),an=.7,mu='zaehne')),(62,dict(ya=-.3,ti=-.35,hd=(-26.,10.),lid=(1.,1.),mu='gerade')),(70,dict(ya=-.6,px=-.9,lid=(.15,.15),pu=0.,an=.9,mu='fauch',ohr=-.6)),(84,dict(ya=0.,px=0.,py=1.,no=.5,lid=(.2,.2),pu=.3,mu='gerade')),(98,dict(ya=0.,px=0.,py=1.,no=.4,lid=(.0,.0),pu=.8,mu='o',J=.6)),(110,dict(ya=.1,px=.2,py=-.2,lid=(.5,.5),pu=.9,mu='gerade')),(120,dict(ya=-.2,lid=(.8,.8),pu=.9,mu='gerade',ti=-.10)),(130,dict(ya=-.3,lid=(1.,1.),mu='selig',ti=-.34,hd=(-30.,14.)))]
    def bei(L):
        q=L[0][1];p=L[0][1];f=0
        for a,b in L:
            if t>=a: p,q,f=q,b,a
        t_=int(t//2)*2;u=EASE['pop'](lin(f,f+4,t_));k=dict(hd=(0.,0.),ti=0.,ya=0.,px=0.,py=0.,no=0.,lid=(.1,.1),pu=.3,mu='zu',an=.2,ohr=0.,br_=0.,J=1.);return ent(zw(_N({**k,**p}),_N({**k,**q}),u)) if u<1 else {**k,**q}
    def go(c):
        sh=ruckeln(t,62,s=10.);z=1.5 if t<74 else lerp(1.5,2.1,EASE['soft'](lin(74,90,t))) if t<136 else lerp(2.1,1.15,EASE['soft'](lin(136,152,t)));KZ(c,z,lerp(-164,-120,sm(136,152,t))+sh[0],lerp(590,560,sm(136,152,t))+sh[1]);stube(c,t,6);t>=138 and lampe(c,1130);sessel(c)
        if t>=8: diamant(c,-230,236 if t>=15 else lerp(160,236,lin(8,15,t)**2)-60*sin(pi*lin(8,15,t)),.9,lerp(-3.,0.,lin(8,15,t)));klatsch(c,-230,250,t-15,60.,7);funkel(c,-200,210,t-19,50.)
        bl=lambda i:(1. if KATZEN[i][0]<-180 else -1.) if t<140 else 0.;reihe2(c,t,bl,pu=.3,lid=.38,nick=max(0,sin(pi*lin(140,148,t))),zu=EASE['soft'](lin(154,160,t)));zz=abs(sin(t*1.4))*4*(ST[0]+8<t<ST[1]-2);AR=None
        if ST[0]-2<=t<ST[1]: AR=dict(l=((-190.-zug,-150.),(-250.-zug*1.1,-180.)),r=((190.+zug,-150.),(250.+zug*1.1,-180.)),pl='offen',pr='offen',wl=3.,wr=.1)
        doppel(c,DX,SOFA+16+zz*.4,DS*1.12,t,bei(er_),bei(sie_),zug+zz,arme=AR,knet=kn);klatsch(c,DX,SOFA-250,t-62,90.,9);t>=100 and t<152 and [Pic(c).line([(DX+70+j*30,SOFA-300-u*50),(DX+84+j*30,SOFA-308-u*50),(DX+98+j*30,SOFA-300-u*50)],4.5,'#FFF6E0',(.4,.4),1-u) for j in(0,1) for u in(((t+j*9)%18)/18.,)]
        if t>=140: c.save();c.translate(860,GY-190);c.scale(OS,OS);oma(c,dict(takt=t*.4,no=.75,mu='smile'),t,rand='#FFF1C4',stk=40.);c.restore()
        t<5 and gestrick(c,-60,lerp(1100,-60,t/5.)) if 0 else None
    return board(go)
# ================================================================== 11  there's always somebody (0-152)
def maus(c,x,y,s,t,q=None):
    """what a night. it's as big as the stone it's got on its back"""
    q={**dict(auf=0.,zwinker=0,fl=1,lauf=0.),**(q or {})};G=Pn(c,4.,RA,(4.,3.));c.save();c.translate(x,y);c.scale(s*q['fl'],s);b=6*abs(sin(t*.9))*q['lauf'];c.translate(0,-b);stein(c,-58,-106,'#F2788E',2.);G.line([(-40,-20),(-90,-6),(-120,-30+6*sin(t*.4)),(-160,-20)],6.,'#E88AA8',(1,.3))
    [G.group([(ell(u+10*sin(t*.9+u)*q['lauf'],2,15,8),'#E88AA8')],lw=3.4) for u in(-16,24)];G.group([(blob([(-46,0,0),(-50,-40),(-10,-70),(36,-50),(44,0,0)]),'#B9A6C8')],[(blob([(-80,10,0),(-80,-80,0),(-14,-80,0),(-10,10,0)]),'#7E6C98')]);[G.group([(ell(u,-104,24,26),'#B9A6C8')],[(ell(u,-101,14,16),'#F0A8C0')]) for u in(14,62)];G.group([(blob([(6,-60),(14,-92),(44,-98),(70,-76),(96,-58),(70,-44),(30,-42)]),'#B9A6C8')],[(blob([(-10,-30,0),(20,-60),(40,-30,0)]),'#7E6C98')]);G.fill(ell(98,-58,7,6),'#E8315A');G.line([(24,-78),(80,-74)],13.,'#2A2440',(1,1),sm=False);[G.fill(ell(u,-76,6,7),'#FFFFFF') for u in(42,64)] if not q['zwinker'] else (G.fill(ell(42,-76,6,7),'#FFFFFF'),G.line([(58,-76),(70,-76)],3.6,'#FFFFFF'));[G.fill(ell(u,-75,2.8,3.4),TK) for u in((42,64) if not q['zwinker'] else (42,))];G.line([(58,-48),(70,-46),(80,-52)],3.6,TK);G.group([(tube([(20,-30),(10,-60),(-20,-80)],[8,7,7]),'#B9A6C8')],lw=3.6);c.restore()
def e1_(t):
    if t<34:
        T=t;x=lerp(1500,1090,EASE['out'](lin(2,11,T))) if T<24 else lerp(1090,420,EASE['in'](lin(24,33,T)))
        def go(c):
            c.clear(col('#3A3260'));G=Pic(c,6.);[G.fill(R4(i*150,0,75,1080),'#332C58') for i in range(14)];F_=R4(460,60,1000,800);G.clip(F_,lambda:(himmel(c,960,420,330,t),fern(c,400,.3,1000,'#2F3F8A',2,(120,330)),maus(c,x,846,2.3,t,dict(fl=-1,lauf=0. if 11<=T<24 else 1.,zwinker=16<=T<22)),funkel(c,1330,560,T-13,60.)))
            [G.group([(tube([a,b],[17,17],False),'#8E84B4')],[(tube([add(a,(-6,5)),add(b,(-6,5))],[7,7],False),'#5E5688')],lw=5.) for a,b in(((460,60),(460,860)),((1460,60),(1460,860)),((460,60),(1460,60)))];G.group([(R4(410,850,1100,46),'#8E84B4')],[(R4(410,876,1100,20),'#5E5688')],lw=5.)
        return board(go)
    if t<74:
        T=t-34;a=dict(ya=.3,lid=(1.,1.),mu='selig',ti=.16,hd=(8.,4.));b=dict(ya=-.3,lid=(1.,1.),mu='selig',ti=-.34,hd=(-30.,14.))
        if T>=7: a.update(lid=(.1,1.),px=-.8,mu='zu');b.update(lid=(1.,.1),px=-.8,mu='zu')
        if T>=14: a=dict(ya=.7,px=.9,lid=(.35,.35),mu='zu');b=dict(ya=-.7,px=-.9,lid=(.35,.35),mu='zu')
        if T>=22: a.update(mu='schief',an=.5,ti=.05);b.update(mu='schief',an=.5,ti=-.05)
        weg=T>=30
        def go(c):
            KZ(c,1.9 if not weg else 1.5,-164,590);stube(c,t,6);reihe2(c,t,(lambda i:-1.) if T>=33 else 0.,pu=.6 if T>=33 else .3,lid=1. if T<33 else .1);weg or doppel(c,DX,SOFA+16,DS*1.12,t,{**dict(hd=(0,0)),**a},{**dict(hd=(0,0)),**b})
            if weg: [staub(c,DX+u,SOFA+10,(T-30+.5)/11.,50.,seed=i) for i,u in enumerate((-70,70))];garn(c,[(-1200,320),(-700,380+14*sin(T*1.8)),(-164,SOFA-60)] if 0 else [(-1200,320),(-900,330)],t)
            c.resetMatrix();Pic(c).fill(R4(0,0,1920,1080),'#141A5A',.27)
        return board(go)
    if t<116:                                                    # four of everything
        T=t-74;x=lambda T:2480.-34*T
        def go(c):
            stadt(c,1.25,x(T)-80,20,t,mond=(900,340,300),bis=3);yy=lambda T:(174. if x(T)>1640 else 244.);X=x(T);J=1480<X<1640;u=(1640-X)/160. if J else 0;Y=lerp(174,244,u)-130*sin(pi*u) if J else yy(T)
            q1=gal(T/9.,px=.9,mu='zaehne') if not J else dict(PFEIL,mu='zaehne');q2=gal(T/9.+.45,px=.9,mu='schief') if not J else dict(PFEIL,mu='schief',sw=((-130.,-190.),(-210.,-170.),(-290.,-200.),(-360.,-180.)));A_=dict(pul=1,gurt=0);mx,my=X-280-(T*4),Y;maus(c,mx-120,yy(T) if not J else Y-10,.62,t,dict(fl=-1,lauf=1.))
            for dx,dy,q,sie in((-64,-26,q2,1),(0,0,q1,0)):
                c.save();c.translate(X+dx,Y+dy);c.scale(-1.02,1.02);katze(c,{**q,**A_,**(dict(fell=SI['fell'],auge=SI['auge'],puf=(ROT,ROTD)) if sie else {})},t+sie*7,rand=RA if sie else MO);c.restore()
                if sie: G=Pn(c,4.6,MO);P=[(X-72,Y-226),(X+36,Y-212),(X+44,Y-150),(X-60,Y-166)];G.group([(blob(P),ROT)],[(tube([(X-90,Y-196),(X+60,Y-180)],[8,8],False),'#54B0A0')])
            garn(c,[(2700,120),(X+260,Y-170+12*sin(T*.9)),(X+66,Y-180)],t);T%9<4 and staub(c,X+80,Y,(T%9)/5.+.1,28.)
        return board(go)
    if t<140:
        T=t-116                                                  # tick. click, click
        if T<9:
            def go(c): himmel(c,560,360,300,t);fern(c,400,.3,900,'#2F3F8A',2,(120,330));G=Pic(c,7.);G.group([(R4(1180,-20,900,1200),'#8A5A70')],lw=8.);G.group([(R4(1120,-20,150,1200),'#A89CC0')],[(R4(1120,-20,50,1200),'#6E6492')],lw=7.);G.group([(R4(-20,860,1300,300),'#A89CC0')],[(R4(-20,950,1300,220),'#6E6492')],lw=7.);G.group([(R4(1060,520,130,60),GU)],[(R4(1060,552,130,30),GUD)],lw=6.);G.group([(tube([(1090,550),(1000,540),(960,490),(975,440)],[22,20,17,12]),GU)],[(tube([(1090,566),(996,556),(950,500)],[10,9,6]),GUD)],lw=6.);z=16*sin(T*2.2)*math.exp(-T*.2);garn(c,[(-60,400),(450,450+z*2),(975,470)],t,14.);klatsch(c,975,470,T,90.,8)
            return board(go)
        T-=9;return board(lambda c:(KZ(c,3.4,880,GY-300),stube(c,t,6),sessel(c),(c.save(),c.translate(860,GY-190),c.scale(OS,OS),oma(c,dict(takt=sum(EASE['snap'](lin(a,a+3,T)) for a in(4,9))*pi,no=.8,mu='smile' if T>=3 else 'zu',ruh=1.),t,rand='#FFF1C4',stk=26.+T),c.restore()),garn(c,[(300,GY-420),(700,GY-330),(860+92*OS,GY-190-112*OS)],t,5.),(c.resetMatrix(),Pic(c).fill(R4(0,0,1920,1080),'#141A5A',.22))))
    return board(lambda c:c.clear(col(TK)))
SZ=[(a1,104),(a2,104),(a3,96),(b1,124),(b2,184),(c1_,226),(v1,122),(k1,62),(z1,112),(s1,168),(e1_,152)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    NAME='samt2'
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}{NAME}_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+NAME+'.txt','w').write(''.join(f"file '{NAME}_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+NAME+'.txt','-c','copy',OUT+NAME+'.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);h=w*9//16;R_=[]
        for d in sys.argv[2:]:
            f=int(AB[int(d.split(':')[0])-1])+int(d.split(':')[1]) if ':' in d else int(d);a=cv2.resize(np.ascontiguousarray(frame(f)),(w,h),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
