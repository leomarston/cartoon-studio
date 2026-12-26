"""xl2.py: "Deep dish", the second "Extra large". python3 xl2.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/xl2.mp4
The next order comes from the sea. He can't swim. And there's one rule that nobody has told them"""
from xl import *
from meer import *
KY,WY=800.,880.;MS=.36;RAND='#A9D8F0'
def leuchtturm(c,x,y,t,a=0.,vorn=None,s=1.):
    """a: where the light's looking"""
    G=Pn(c,5.,RAND,(6.,4.));c.save();c.translate(x,y);c.scale(s,s);k=cos(a);w=lambda sg:poly([(0,-1010),(sg*2600*abs(k)+40,-1010-150-60*k),(sg*2600*abs(k)+40,-1010+150-60*k)]);G2=Pic(c);G2.fill(w(1 if k>0 else -1),'#FFF3C4',.30*abs(k)**.5)
    G.group([(blob([(-190,40,0),(-170,-40),(-90,-70),(90,-70),(170,-40),(190,40,0)]),'#5A7288')],[(blob([(-220,60,0),(-220,-80,0),(-50,-80,0),(-60,60,0)]),'#3A4E66')]);B=lambda h:lerp(112,66,h/860.);G.group([(poly([(-B(0),-50),(-B(860),-900),(B(860),-900),(B(0),-50)]),'#F4F1EA')],[(poly([(-B(h),-50-h),(-B(h+150),-200-h),(B(h+150),-200-h-20),(B(h),-50-h-20)]),'#D9483E') for h in(0,300,600)]+[(poly([(-200,0),(-200,-1000),(-24,-1000),(-40,0)]),DUNK,.30)])
    G.group([(ell(0,-500,16,24),'#FFD98A'),(ell(4,-240,16,24),'#FFD98A')],lw=4.);G.group([(R4(-52,-1060,104,150),'#FFF3C4')],[(R4(-60,-1060,40,150),'#E8B860')]);[G.line([(u,-1060),(u,-910)],5.,TK,(1,1),sm=False) for u in(-20,18)];G.group([(blob([(-72,-1056,0),(-46,-1110),(0,-1134),(46,-1110),(72,-1056,0)]),'#D9483E')],[(blob([(-90,-1050,0),(-90,-1150,0),(-16,-1150,0),(-20,-1050,0)]),'#8E2A34')]);G.line([(0,-1134),(0,-1170)],6.);G.group([(rrect(-104,-914,208,26,8),'#39506A')]);[G.line([(-96+i*32,-914),(-96+i*32,-960)],4.6,TK,(1,1),sm=False) for i in range(7)];G.line([(-100,-960),(100,-960)],6.,TK,(1,1),sm=False);vorn and vorn();c.restore()
def boot(c,x,y,s=1.,t=0,cl='#39A29A',fl=1,i=0,hop=0.):
    c.save();c.translate(x,y+7*sin(t*.09+i*2)-hop);c.rotate(3*sin(t*.07+i)+hop*.12*(-1)**i);c.scale(s*fl,s);G=Pn(c,4.8,RAND,(4.*fl,4.));G.line([(-20,-60),(-20,-290)],7.);G.group([(poly([(-10,-280),(-10,-90),(110,-90)]),'#F4F1EA')],[(poly([(-10,-280),(-10,-90),(30,-90)]),'#B9C6DA')]);G.group([(blob([(-150,-74,0),(150,-84,0),(120,-20),(80,14,0),(-100,14,0),(-136,-20)]),cl)],[(blob([(-170,-40,0),(170,-40,0),(170,40,0),(-170,40,0)]),mixc(cl,DUNK,.45)),(R4(-170,-90,340,18),'#F4F1EA')]);c.restore()
def laden(c,x,y,t,ring=1.,a=0.):
    """what's on the roof is what they sell"""
    G=Pn(c,4.8,RAND,(5.,4.));G.group([(R4(x-210,y-330,420,330),'#3F6E92')],[(R4(x-210,y-330,110,330),'#28496C')]);G.group([(R4(x-160,y-190,150,190),'#FFD98A'),(R4(x+30,y-200,140,120),'#FFD98A')],[(R4(x-160,y-190,150,16),'#C98A46'),(R4(x+30,y-200,140,16),'#C98A46')]);[G.group([(ell(x+60+i*40,y-106,17,17),('#F47FB4','#F6E3C4','#A8603A')[i])],[(ell(x+60+i*40,y-106,5,5),'#FFD98A')],lw=3.4) for i in range(3)]
    G.group([(poly([(x-236,y-250),(x-204,y-330),(x+204,y-330),(x+236,y-250)]),'#F47FB4')],[(poly([(x-236+i*118,y-250),(x-204+i*102,y-330),(x-153+i*102,y-330),(x-177+i*118,y-250)]),'#FFF3DC') for i in range(4)]);[G.line([(x+u,y-330),(x+u*.7,y-400)],9.) for u in(-90,90)]
    if ring: c.save();c.translate(x,y-540);c.rotate(math.degrees(a));G.group([(ell(0,0,164,160),RI)],[(ell(-20,20,160,156),RID)]);P=[polar((0,0),k*2*pi/15,(142 if k%2 else 122)) for k in range(15)];G.group([(blob(P),RIG)],[(blob([(-200,-200,0),(-40,-200,0),(-60,0),(-20,200,0),(-200,200,0)]),RIGD)]);[(lambda R,a_:G.line([polar(polar((0,0),a_,R.uniform(70,112)),a_*3,9),polar(polar((0,0),a_,R.uniform(70,112)),a_*3+pi,9)],7.,('#FFF3DC','#39C2B4','#F8C43A','#E8453C')[k%4],(1,1),sm=False))(random.Random(k),k*.37) for k in range(17)];G.group([(ell(0,0,50,48),mixc(HI[0][2],HI[0][3],.3))]);c.restore()
def laterne(c,x,y,w=0.): G=Pn(c,4.6,RAND);G.line([(x,y),(x+w,y-330)],10.);G.group([(blob([(x+w-26,y-330,0),(x+w-20,y-374),(x+w+20,y-374),(x+w+26,y-330,0)]),'#FFE9A8')]);Pic(c).fill(ell(x+w,y-344,110,110),'#FFE9A8',.16)
def hafen(c,t,hop=0.,ring=1.,licht=0.,vorn=None,wack=0.,X=0.):
    """the camera's set. the quay ends at 1000, after that there's only water"""
    F=pal(SE,0.);[band(c,WY-90+i*50,F[i],t,i,.4+.2*i,0,2000,mixc(F[i],'#FFFFFF',.5),x0=-2600,x1=5000) for i in range(3)];leuchtturm(c,2350,WY+30,t,licht,vorn);boot(c,1420,WY+10,1.1,t,'#39A29A',1,0,hop);boot(c,1880,WY+30,.9,t,'#E8A43A',-1,1,hop*.8);laden(c,60,KY,t,ring,.12*sin(t*1.3)*wack);[laterne(c,u,KY,wack*20*sin(t*1.5+u)) for u in(-420,430,900)]
    band(c,WY+40,F[3],t,3,.8,0,2000,mixc(F[3],'#FFFFFF',.5),x0=1000,x1=5000);G=Pn(c,5.,None);[G.group([(R4(-1300+i*260,KY-R.uniform(260,460),230,600),('#2F5678','#28496C','#365F82')[i%3])],[(R4(-1290+i*260+18+a*60,KY-230+b*60,30,34),'#FFD98A',.9) for a in range(3) for b in range(3) if R.random()<.4],lw=4.) for i in range(4) for R in [random.Random(i)]]
    G.group([(R4(-2600,KY,3600,700),'#7D8FA6')],[(R4(-2600,KY,3600,22),'#B9CBDC'),(R4(-2600,KY+70,3600,700),'#4C6480')]+[(R4(-2600+i*180,KY+70,6,700),'#33485F') for i in range(20)]);[G.group([(rrect(u-26,KY-52,52,56,10),'#39506A'),(rrect(u-36,KY-66,72,22,8),'#39506A')],lw=4.4) for u in(700,960)]
    band(c,WY+130,F[4],t,4,.9,0,2000,mixc(F[4],'#FFFFFF',.5),x0=-2600,x1=5000)
FLUG=dict(sp=((-20.,-190.),(-4.,-270.),(30.,-390.),(50.,-470.)),hd=(76.,-536.),ya=.6,ti=.06,mu='smile',al=((-170.,-430.),(-250.,-500.)),pl='offen',wl=-2.6,ar=((210.,-430.),(280.,-520.)),pr='offen',wr=-.9,ll=((-130.,-150.),(-190.,-90.)),fl=.7,lr=((70.,-130.),(120.,-70.)),fr=-.3)
PLATT=dict(PB['hock'],sq=.74,lid=(.6,.6),mu='smile')
def sitz(S,p,K,sc,**k):
    """the girl, wherever he goes. p: where, in his own points"""
    P=p if callable(p) else (lambda t:p);return Mi(K,x=lambda t:S.welt(t,P(t))[0],y=lambda t:S.welt(t,P(t))[1],sc=sc,**k)
def schulter(S): return lambda t:(lambda q:(q['sp'][2][0]-96,q['sp'][2][1]-52))(S.at(t))
# ================================================================== 1  the next one (0-172)
def a1(t):
    LA=14
    if t<56:
        u=lambda t:max(0.,min(1.,t/LA));BS=1.15;S=Bo([(0,FLUG),(LA,PLATT,2,'pop'),(LA+8,dict(PB['hock'],lid=(.1,.1),mu='smile',ya=.6),6,'pop'),(34,dict(ya=.9,px=.8,lid=(-.1,-.1),mu='o',J=.6,br_=6.,al=((-170.,-250.),(-150.,-110.))),5,'snap')],x=lambda t:-500+1130*u(t),y=lambda t:KY+16-1150*(1-u(t)**1.7),sc=BS)
        M=sitz(S,schulter(S),[(0,dict(HOCH,ya=.7,haar=1.,hy=-1.,lid=(.2,.2),mu='grins',al=((-50.,-330.),(-90.,-390.)),wl=-2.2,pl='offen')),(LA+3,dict(HOCH,ya=.6,lid=(.5,.5),mu='schief',sp=((0.,-190.),(2.,-232.),(4.,-288.),(6.,-322.)),hd=(12.,-376.)),4,'pop'),(30,dict(HOCH,ya=.9,px=.8,lid=(.3,.3),mu='schief',al=((60.,-300.),(140.,-326.)),pl='zeig',wl=-.12,vl=1),4,'snap')],BS*MS)
        def go(c):
            sh=ruckeln(t,LA,s=30.);z=lerp(.60,.64,t/56.);luft(c,t,0.,560,(1500,230,120));KZ(c,z,lerp(760,820,t/56.)+sh[0],470+sh[1]);hafen(c,t,150*sin(pi*lin(LA,LA+13,t)),1.,t*.05+2.2,None,max(0,1-abs(t-LA-8)/16.) if t>=LA else 0.);S.draw(c,t,rand=RAND);bring(c,M,t,.9,rand=RAND);LA<=t<LA+12 and staub(c,630,KY+12,.05+(t-LA)/12.,64.,'#A9BED0','#6F88A4')
            [spritz(c,x,WY+10,t-LA-1,1.1,9,seed=i) for i,x in enumerate((1080,1420,1880))]
        return board(go)
    if t<104:                                                    # only the toe
        T=t-56;y=lambda T:lerp(260,440,EASE['soft'](lin(0,9,T)))-50*sin(pi*lin(9,16,T))+lerp(0,86,EASE['soft'](lin(18,28,T)))-(0 if T<37 else 1500*lin(37,42,T));B=T>=29
        def go(c):
            luft(c,t,0.,300);F=pal(SE,0.);[band(c,330+i*66,F[i],t,i,.3+.1*i,0,1400,mixc(F[i],'#FFFFFF',.5)) for i in range(3)];z=5*sin(T*3.)*(29<=T<37);G=Pn(c,8.,RAND,(8.,6.));Y=y(T);xx=980+z
            c.save();c.translate(xx,Y);c.scale(3.3,3.3);g=Pn(c,3.,RAND,(3.,2.));g.group([(schlauch([(-90,-420),(-60,-200),(-10,-14)],[84,66,36],14,12.,3,-1),FE_)],[(tube([(-120,-400),(-90,-190),(-30,-10)],[60,46,24]),FED)]);b,z_=fuss(0,0,.26,1.,1);g.group([(b,GE)],[(move(R4(-90,4,240,40),0,0,.26),GED)]);[g.group([(p,GE)],lw=2.2) for p in z_];c.restore()
            if B and T<37:                                       # that goes right through him
                k=lin(29,36,T);[Pic(c).line([(xx-330-60*k,Y-90-i*150-420*k),(xx-300,Y-130-i*150-420*k),(xx-340,Y-170-i*150-420*k),(xx-306,Y-210-i*150-420*k)],8.,'#D9F4F6',(.3,.3),.9,sm=False) for i in range(3)]
            [band(c,640+i*120,F[2+i],t,2+i,.35,0,1400,mixc(F[2+i],'#FFFFFF',.5)) for i in range(3)]
            if 28<=T<48:
                for j in range(3):
                    d=T-28-j*4
                    if 0<=d<16: Pic(c).line([(1236+cos(a)*(60+d*34),668+sin(a)*(14+d*8)) for a in np.linspace(0,6.3,40)],7.*(1-d/16.)+1,'#D9F4F6',(1,1),1-d/16.,sm=False)
            T>=37 and spritz(c,1230,680,T-37,1.4,10)
            Pn(c,6.,None).group([(R4(-40,600,520,600),'#7D8FA6')],[(R4(-40,600,520,34),'#B9CBDC'),(R4(-40,700,520,600),'#4C6480')])
        return board(go)
    T=t-104                                                      # and now he's gone
    PAN=EASE['snap'](lin(28,38,T));fall=lambda T:0. if T<10 else min(1.,((T-10)/6.)**2);S=Bo([(0,PB['klammer'])],x=0.,y=0.,sc=1.15)
    M=Mi([(0,dict(HOCH,ya=.8,lid=(.4,.4),mu='gerade',al=((60.,-300.),(140.,-326.)),pl='zeig',wl=-.12,vl=1,ll=((-30.,-120.),(-44.,-70.),(-30.,-22.)),lr=((40.,-130.),(50.,-76.),(66.,-34.)))),(6,dict(HOCH,ya=.3,px=0.,py=1.,lid=(.1,.1),mu='gerade',al=((-60.,-290.),(-90.,-250.)),pl='offen',wl=2.2,vl=0),3,'snap'),(16,dict(HOCH,ya=.6,sp=((0.,-160.),(4.,-200.),(8.,-254.),(10.,-288.)),hd=(18.,-342.),ll=((-50.,-120.),(-60.,-64.),(-46.,-18.)),lr=((50.,-120.),(50.,-64.),(56.,-18.)),lid=(1.,1.),mu='zu'),2,'pop'),(22,dict(HOCH,ya=.9,px=.9,py=-.9,lid=(.45,.45),mu='gerade'),4,'soft')],x=630.-110,y=lambda T:lerp(KY-420,KY+10,fall(T)),sc=1.15*MS*1.25)
    def go(c):
        luft(c,t,0.,560-160*PAN,(1500-900*PAN,230+90*PAN,120));z=lerp(1.35,.95,PAN);KZ(c,z,lerp(600,2330,PAN),lerp(560,120,PAN));tw=lambda c_:(c.save(),c.scale(1/1.15,1/1.15),c.translate(196,520),leuchtturm(c,0,0,t,pi/2),c.restore());q=lambda:(c.save(),c.translate(-196,-520),S.draw(c,T,zit=4.,zw=tw,rand=RAND),c.restore());hafen(c,t,0.,1.,T*.16+.6,q);T<30 and bring(c,M,T,.85,rand=RAND)
        if T<9: G=Pn(c,4.,None);[G.group([(ell(700+a*(1+T*.05),KY-b,r*(1-T/9.),r*.9*(1-T/9.)),'#C9D9E6')]) for a,b,r in((-120,60,70),(0,120,96),(130,60,74),(60,280,60),(-60,360,50))]
        T<30 and striche(c,t,0,6,al=.4) if T<6 else None
    return board(go)
# ================================================================== 2  she knows what to do (0-124)
def a2(t):
    if t<34:
        S=Mi([(0,dict(HOCH,ya=.9,px=.8,py=-.9,lid=(.45,.45),mu='gerade')),(8,dict(HOCH,ya=.4,px=.8,py=-1.,lid=(.1,.1),mu='zu',ti=.05),4,'snap'),(17,dict(HOCH,ya=-.5,px=-.9,lid=(.3,.3),mu='zu',ti=-.05),4,'snap'),(24,dict(HOCH,ya=-.8,px=-.9,py=-.5,lid=(-.05,-.05),mu='grins',J=.8,br_=7.),3,'pop')],x=960.,y=1560.,sc=2.4)
        return board(lambda c:(luft(c,t,0.,1000,(1500,300,130)),bring(c,S,t,.8,rand=RAND)))
    if t<52: T=t-34;return board(lambda c:(luft(c,t,0.,1100),c.translate(960,520),c.scale(1.9+.02*T,1.9+.02*T),c.translate(0,520),laden(c,0,0,t),funkel(c,96,-640,T-4,90.,12)))
    if t<92:                                                     # it suits him
        T=t-52;S=Bo([(0,dict(PB['ring'],sq=.8,lid=(1.,1.))),(3,dict(PB['ring'],lid=(.45,.45),px=.6,py=.9,ti=.05),5,'pop'),(20,dict(PB['ring'],lid=(.3,.3),ya=-.4,px=-.8,py=.8,ti=-.05),5,'soft'),(30,dict(PB['ring'],lid=(.45,.45),px=.8,py=.7,ya=.7,mu='zaehne'),4,'snap')],x=800.,y=KY+16,sc=1.15);M=Mi([(0,dict(HOCH,ya=.8,px=.7,py=-.9,lid=(.2,.2),mu='smile')),(8,lambda t:dict(HOCH,ya=.8,px=.7,py=-.9,lid=(1.,1.) if (t//4)%2 else (.3,.3),mu='smile',no=.5*sin(t*.8)),3,'soft'),(22,dict(HOCH,ya=.9,px=.9,lid=(.3,.3),mu='schief'),4,'pop')],x=360.,y=KY+22,sc=1.15*MS*1.25)
        def go(c): luft(c,t,0.,560,(1560,240,120));KZ(c,lerp(1.02,1.10,T/40.),700,440);hafen(c,t,0.,0.,2.+t*.05);S.draw(c,T,rand=RAND);bring(c,M,T,.78,rand=RAND);T<8 and klatsch(c,800,KY-330,T,330.,14,w=14.)
        return board(go)
    T=t-92                                                       # there's always somebody who has to push
    KI=8;w=lambda T:EASE['in'](lin(KI+2,KI+17,T))*1.75;PF=dict(PB['ring'],lid=(-.2,-.2),pu=.6,mu='o',J=1.2,br_=14.,an=-.3,ya=.6,al=((-190.,-380.),(-240.,-500.)),pl='offen',wl=-2.2,ar=((190.,-380.),(250.,-500.)),pr='offen',wr=-1.);S=Bo([(0,dict(PB['ring'],px=.8,py=.7,ya=.7,mu='zaehne',lid=(.45,.45))),(KI,PF,3,'pop')],x=0.,y=0.,sc=1.15,zwei=1)
    M=Mi([(0,dict(HOCH,ya=.9,px=.9,lid=(.3,.3),mu='schief')),(3,dict(HOCH,ya=.9,px=.9,lid=(.3,.3),mu='schief',lr=((40.,-150.),(0.,-120.),(-20.,-84.)),fr=.8),3,'soft'),(KI-1,dict(HOCH,ya=.9,px=.9,lid=(.3,.3),mu='schief',sp=((-10.,-206.),(-20.,-248.),(-36.,-300.),(-44.,-332.)),hd=(-48.,-386.),lr=((60.,-200.),(110.,-200.),(160.,-204.)),fr=-1.4,sr_=1.3),2,'hau'),(KI+10,dict(HOCH,ya=.9,px=.9,lid=(.4,.4),mu='smile'),4,'soft')],x=500.,y=KY+22,sc=1.15*MS*1.25)
    def go(c):
        luft(c,t,0.,560,(1560,240,120));sh=ruckeln(T,KI,KI+18,s=16.);KZ(c,1.10,lerp(720,1000,sm(6,24,T))+sh[0],440+sh[1]);hafen(c,t,0.,0.,3.+t*.05)
        if T<KI+18: px,py=870,KY+16;c.save();c.translate(px,py);c.rotate(math.degrees(w(T)));c.translate(-110,0);S.draw(c,T,rand=RAND);c.restore()
        bring(c,M,T,.78,rand=RAND);KI<=T<KI+7 and klatsch(c,610,KY-90,T-KI,60.,8);F=pal(SE,0.);T>KI+10 and (band(c,WY+40,F[3],t,3,.8,0,2000,mixc(F[3],'#FFFFFF',.5),x0=1000,x1=5000),band(c,WY+130,F[4],t,4,.9,0,2000,mixc(F[4],'#FFFFFF',.5),x0=-2600,x1=5000));T>=KI+17 and platsch(c,1270,WY+30,T-KI-17,2.0)
    return board(go)
# ================================================================== 3  at sea (0-172)
WL=830.
def treib(t,**k): b=9*sin(t*.10);return {**dict(PB['ring'],sp=((-20.,-150.),(-14.,-232.),(6.,-346.),(16.,-424.)),hd=(30.,-494.),ya=.6,ll=((-80.,-90.),(-90.,-40.)),lr=((70.,-90.),(80.,-40.)),al=((-190.,-250.),(-230.,-190.+b)),pl='flach',wl=2.6,ar=((200.,-250.),(250.,-190.-b)),pr='flach',wr=.4,mu='zu',an=0.),**k}
def hund(ph,**k):
    """he paddles like a dog"""
    a,b=ph*2*pi,ph*2*pi+pi;H=lambda a,x:(x+70*cos(a),-236-78*sin(a));w1,w2=H(a,190),H(b,150);return treib(0,sp=((-50.,-150.),(-36.,-232.),(26.,-340.),(56.,-412.)),hd=(96.,-478.+8*sin(ph*4*pi)),ya=.8,al=((w2[0]-90,w2[1]-60),w2),pl='flach',wl=.3-.5*sin(b),ar=((w1[0]-96,w1[1]-56),w1),pr='flach',wr=.3-.5*sin(a),**k)
def bucht(c,t,k=0.,X=0.,A=1.,hz=640.,x0=-1400,x1=3400): F=pal(SE,k);[band(c,hz+(0,44,104)[i],F[i],t,i,A*(.35+.22*i),X*(.3+.25*i),1600,mixc(F[i],'#FFFFFF',.5),x0=x0,x1=x1) for i in range(3)]
def vorn_(c,t,k=0.,X=0.,A=1.,y=WL,x0=-1400,x1=3400): F=pal(SE,k);band(c,y+8,F[3],t,3,A,X,1600,mixc(F[3],'#FFFFFF',.5),x0=x0,x1=x1);band(c,y+130,F[4],t,4,A*1.1,X*1.2,1600,mixc(F[4],'#FFFFFF',.5),x0=x0,x1=x1)
def b1(t):
    BX=960.;boy=lambda t:WL+190+12*sin(t*.10)
    if t<50:
        S=Bo([(0,lambda t:treib(t,lid=(1.,1.),mu='zaehne',br_=12.,an=-.6,al=((-190.,-400.),(-230.,-520.)),pl='offen',wl=-2.,ar=((200.,-400.),(240.,-520.)),pr='offen',wr=-1.1)),(13,lambda t:treib(t,lid=(1.,.1),mu='zu',br_=10.,px=.6,py=.8,al=((-190.,-380.),(-240.,-470.)),pl='offen',wl=-2.,ar=((200.,-380.),(250.,-470.)),pr='offen',wr=-1.1),3,'pop'),(21,lambda t:treib(t,lid=(-.1,-.1),py=.9,mu='o',J=.6,br_=10.),5,'soft'),(29,lambda t:hund(t/16.,lid=(.1,.1),mu='smile'),5,'pop')],x=lambda t:BX+max(0,t-30)*3,y=boy,sc=1.)
        M=sitz(S,schulter(S),[(0,dict(HOCH,ya=.8,px=.7,lid=(.4,.4),mu='gerade')),(24,dict(HOCH,ya=.8,px=.7,py=-.6,lid=(.2,.2),mu='schief'),4,'soft')],MS*1.1)
        def go(c): luft(c,t,0.,620,(1420,330,190));KZ(c,1.05,980,560);bucht(c,t);S.draw(c,t,rand=RAND);bring(c,M,t,.72,rand=RAND);vorn_(c,t);gischt(c,S.x(t),WL+16,1.,t);t<14 and platsch(c,BX,WL+20,t+9,1.7)
        return board(go)
    if t<136:
        T=t-50;S=Bo([(0,lambda t:treib(t,lid=(1.,1.),mu='smile',ya=.8,al=((-190.,-230.),(-200.,-120.)),ar=((200.,-230.),(210.,-120.))))],x=BX,y=boy,sc=1.)
        WE=[(58,(150,-520)),(62,0),(66,1)];r_=lambda t:dict(HOCH,haar=.1+.1*sin(t*.2))
        M=sitz(S,schulter(S),[(0,lambda t:dict(r_(t),ya=.7,lid=(.45,.45),mu='zu',px=.4)),(17,lambda t:dict(r_(t),ya=.5,px=.5,py=-1.,lid=(.05,.05),mu='gerade'),3,'pop'),(26,lambda t:dict(r_(t),ya=.5,px=.5,py=-1.,lid=(.4,.4),mu='schief'),4,'soft'),(31,lambda t:dict(r_(t),ya=.5,px=.4,py=-1.,ti=-.12,lid=(.3,.3),mu='zu',blase=1.7*EASE['soft'](lin(31,45,t)) if t<46 else 0.),3,'soft'),(50,lambda t:dict(r_(t),ya=.7,lid=(.45,.45),mu='schief'),4,'pop'),(60,lambda t:dict(r_(t),ya=.4,px=.5,py=-1.,lid=(-.05,-.05),mu='o',J=.8,br_=6.),3,'snap'),(70,lambda t:dict(r_(t),ya=0.,px=0.,py=0.,lid=(.45,.45),mu='gerade'),4,'pop')],MS*1.1)
        def go(c):
            z=2.75;P=(M.x(T),M.y(T));luft(c,t,0.,700,(1500,300,210));KZ(c,z,P[0]+70,P[1]-120);bucht(c,t);S.draw(c,T,rand=RAND);k=bring(c,M,T,.70,rand=RAND);s_=.40;top=(k[0]+4,k[1]-20)
            if 9<=T<48: u=EASE['out'](lin(9,16,T));moewe(c,lerp(top[0]+330,top[0],u),lerp(top[1]-150,top[1],u),s_,t,'sitz' if T>=15 else 'flieg',-1,px=(.9 if T<34 else .8),py=(.0 if T<20 else .9),lid=.35 if T<44 else 0.,rand=RAND,ti=0)
            elif 48<=T<60: u=lin(48,59,T);moewe(c,top[0]+500*u,top[1]-330*u-20,s_,t*1.6,'flieg',1,lid=0.,auf=1.,px=-.6,ti=-20,rand=RAND);[Pic(c).fill(move(ell(0,0,7,3),top[0]+R.uniform(-40,60),top[1]-30+(T-48)*3+R.uniform(-30,30),R.uniform(0,3)+T*.1),'#FFFFFF',1-u) for i in range(6) for R in [random.Random(i)]]
            for i,(f,dx,dy,fl) in enumerate(((58,0,0,-1),(62,-96,34,1),(66,150,64,-1))):
                if T>=f-7:
                    u=EASE['out'](lin(f-7,f,T));o=(top[0]+dx,top[1]+dy)
                    if i==1: o=M.welt(T,(M.at(T)['hd'][0]-6,M.at(T)['hd'][1]-98))
                    if i==2: h=S.at(T)['hd'];o=S.welt(T,(h[0]-10,h[1]-134))
                    blick=T>=74;moewe(c,lerp(o[0]-fl*300,o[0],u),lerp(o[1]-190,o[1],u),s_,t+i*3,'sitz' if u>=1 else 'flieg',fl,px=(.8 if not blick else -.1),py=.7 if not blick else 0.,lid=.4,rand=RAND)
            if 45<=T<50: h=M.welt(T,(26,-372));klatsch(c,h[0]+10,h[1],T-45,34.,8,'#F78FC0',4.)
        return board(go)
    T=t-136                                                      # oh
    def go(c):
        luft(c,t,0.,1500);a=T*.02
        L=[]
        for i in range(46):
            R=random.Random(i);ring=i%4;r=(170,310,470,660)[ring]*(1+.10*T/36.)*R.uniform(.9,1.1);b=i*2.4+T*(.052,.040,.031,.025)[ring]*(1 if ring%2 else -1);s=(.24,.38,.58,.9)[ring]*(1+.25*T/36.);L.append((s,960+cos(b)*r*1.35,430+sin(b)*r*.62,b,ring,i))
        for s,x,y,b,ring,i in sorted(L): moewe(c,x,y,s,t+i*3,'flieg',(1 if (-sin(b) if ring%2 else sin(b))>0 else -1),ph=i,px=.3,py=.9,lid=.3,auf=1. if (t+i*7)%22<6 else 0.,rand=RAND)
        q=dict(ya=0.,hd=(0.,-398.),ti=.05*sin(T*.3),sp=((0.,-206.),(0.,-250.),(0.,-306.),(0.,-342.)),ar=((92.,-300.),(118.,-384.)),pr='flach',wr=-1.45,al=((-62.,-268.),(-54.,-204.)),hinter=1,haar=0.);c.save();c.translate(900,1690);c.scale(1.9,1.9);mika(c,q,t,rand=RAND,vor=lambda G,qq,out:kopf_h(c,q,1.,t,RAND));karton(c,118,-404,t,.92,k=.7,rand=RAND);c.restore()
    return board(go)
# ================================================================== 4  they're hungry too (0-206)
def sturz(T,f,p,seed,d=18):
    """down, past the box, up again. returns where, how steep, how far"""
    R=random.Random(seed);sg=1 if seed%2 else -1;u=(T-f)/d;x=p[0]-sg*(1-2*u)*(760+R.uniform(-60,120));y=p[1]-30-(2*u-1)**2*R.uniform(560,760)+R.uniform(-30,30);return (x,y),sg,u,math.degrees(atan2(-(2*u-1)*1.5,1.2))
def b2(t):
    if t<62:
        sp_=lambda t:(lambda ph:(lambda a:treib(0,sp=((-96.,-160.),(-50.,-232.),(40.,-322.),(86.,-386.)),hd=(150.,-440.+10*sin(ph*4*pi)),ya=.85,ti=.06,lid=(-.1,-.1),pu=.7,mu='zaehne',br_=12.,an=-.4,ar=((130.+60*cos(a),-300.-60*sin(a)),(150.+190*cos(a),-290.-180*sin(a))),pr='flach',wr=-a,gr=1.15,al=((100.+60*cos(a+pi),-290.-60*sin(a+pi)),(110.+190*cos(a+pi),-280.-180*sin(a+pi))),pl='flach',wl=-a-pi,gl=1.1))(-ph*2*pi))(t/9.)
        S=Bo([(0,sp_)],x=lambda t:900+60*sin(t*.08),y=lambda t:WL+176+16*sin(t*.55),sc=1.,zwei=1)
        DU=dict(sp=((-6.,-130.),(0.,-170.),(26.,-216.),(40.,-244.)),hd=(58.,-290.),ll=((-60.,-110.),(-60.,-60.),(-50.,-18.)),lr=((60.,-120.),(40.,-64.),(56.,-18.)));X_=dict(ya=.7,haar=1.4,lid=(.1,.1))
        KEY=[(0,dict(HOCH,**X_,mu='o',J=.8,py=-1.)),(8,dict(X_,**DU,mu='zaehne',al=((-90.,-200.),(-140.,-190.)),pl='flach',wl=-1.6,ar=((90.,-200.),(130.,-160.)),pr='offen'),3,'hau'),(17,dict(HOCH,**X_,mu='grins',sp=((0.,-260.),(4.,-302.),(10.,-358.),(14.,-392.)),hd=(22.,-446.),ll=((-60.,-210.),(-110.,-190.),(-150.,-180.)),fl=.6,lr=((70.,-230.),(120.,-220.),(170.,-216.)),fr=-1.2,al=((-70.,-330.),(-120.,-350.)),pl='offen',wl=-2.6),3,'hau'),(26,dict(X_,mu='schief',al=((-70.,-330.),(-100.,-420.)),pl='flach',wl=-1.6,ar=((80.,-290.),(120.,-250.)),pr='faust'),3,'snap'),(34,lambda t:dreh(dict(HOCH,**X_,mu='grins',ll=((-30.,-140.),(-44.,-90.),(-20.,-60.)),lr=((40.,-140.),(20.,-90.),(50.,-60.))),2*pi*lin(34,43,t),(0.,-260.)),2,'pop'),(44,dict(X_,**DU,mu='zaehne',al=((-90.,-200.),(-140.,-190.)),pl='flach',wl=-1.6,ar=((100.,-230.),(160.,-230.)),pr='offen'),3,'hau'),(52,dict(HOCH,**X_,mu='schrei',J=.6,py=-1.,al=((-70.,-300.),(-120.,-330.)),pl='offen',wl=-2.4),3,'hau')]
        M=sitz(S,schulter(S),KEY,MS*1.35,zwei=1);links=[(8,17),(26,34),(44,52)]
        def kiste(T):
            q=M.at(T);w=0.
            for a,b in links: w=max(w,EASE['soft'](lin(a,a+3,T))*(1-EASE['soft'](lin(b,b+3,T))))
            a,b=q['ar'][-1],q['al'][-1]
            if 34<=T<44: a=(100.,-430.)
            p=(lerp(a[0],b[0],w),lerp(a[1],b[1],w)-20-120*sin(pi*w));return M.welt(T,p)
        def go(c):
            X=t*46;luft(c,t,0.,600,(1300-t*2,300,170));sh=ruckeln(t%8,0,s=5.);KZ(c,1.46+.06*sin(t*.05),960+sh[0],590+sh[1],.03*sin(t*.2));bucht(c,t,0.,X,1.2);p=kiste(t)
            G=[(8,3),(14,4),(22,5),(26,8),(33,7),(38,10),(43,9),(47,12),(50,11),(3,2)]
            for f,i in G:
                if f-9<=t<f+9 and i%3: (x,y),sg,u,ti=sturz(t,f-9,p,i);moewe(c,x,y,.95,t,'flieg',sg,ph=i,lid=.1,px=.8,auf=1. if .3<u<.62 else 0.,ti=ti*.7,rand=RAND)
            [spritz(c,S.x(t)-150-i*30,WL+10,(t+i*4)%12,1.3,7,seed=i+t//12) for i in range(3)];S.draw(c,t,rand=RAND);M.draw(c,t,rand=RAND);karton(c,p[0],p[1],t,MS*1.35*.98,k=.5,rand=RAND)
            for f,i in G:
                if f-9<=t<f+9 and not i%3: (x,y),sg,u,ti=sturz(t,f-9,p,i);moewe(c,x,y,1.15,t,'flieg',sg,ph=i,lid=.1,px=.8,auf=1. if .3<u<.62 else 0.,ti=ti*.7,rand=RAND)
            a=-t/9.*2*pi;Pic(c).line([(S.x(t)+150+200*cos(a+j*.16),S.y(t)-290-185*sin(a+j*.16)) for j in range(9)],16.,'#D9F4F6',(.9,.1),.5);vorn_(c,t,0.,X,1.2);gischt(c,S.x(t)+40,WL+14,1.2,t*2);[spritz(c,S.x(t)+230+i*50,WL+10,(t*2+i*7)%14,1.1,6,seed=i) for i in range(2)];striche(c,t,.02,9,'#D9F4F6',.5)
        return board(go)
    if t<104:                                                    # from the front
        T=t-62
        def fr(t):
            ph=t/12.*2*pi;f=lambda a:(max(0,sin(a)),cos(a));(u,v),(w,x)=f(ph),f(ph+pi);return treib(0,sp=((0.,-150.),(0.,-232.),(0.,-340.),(0.,-410.)),hd=(0.,-470.+12*sin(ph*2)),ya=.10*sin(ph),ti=.05*sin(ph),lid=(-.1,-.1),pu=.7,mu='zaehne',br_=12.,an=-.4,al=((-190.-30*u,-300.-90*max(0,v)),(-200.-60*u,-230.-230*max(0,v)+90*max(0,-v))),pl='offen',wl=-1.9 if v>0 else 1.9,gl=1.+1.0*u,ar=((190.+30*w,-300.-90*max(0,x)),(200.+60*w,-230.-230*max(0,x)+90*max(0,-x))),pr='offen',wr=-1.2 if x>0 else 1.2,gr=1.+1.0*w,vl=1)
        S=Bo([(0,fr)],x=960.,y=lambda t:1110+10*sin(t*1.05),sc=1.28,zwei=1);M=sitz(S,lambda t:(-20.,-610.),[(0,dict(HOCH,ya=0.,lid=(.1,.1),mu='zaehne',haar=.3)),(8,lambda t:dict(HOCH,ya=-.7,px=-.9,lid=(.2,.2),mu='zaehne',lr=((40.,-170.),(-40.,-190.),(-110.,-220.)),fr=2.6,sp=((14.,-206.),(24.,-248.),(36.,-300.),(44.,-332.)),hd=(48.,-386.),haar=.3),3,'hau'),(17,dict(HOCH,ya=.7,px=.9,lid=(.2,.2),mu='grins',al=((60.,-300.),(150.,-320.)),pl='faust',wl=0.,vl=1,haar=.3),3,'hau'),(26,dict(HOCH,ya=0.,py=-1.,ti=-.1,lid=(-.2,-.2),pu=.7,mu='schrei',al=((-70.,-300.),(-110.,-350.)),pl='offen',wl=-2.,haar=.3),3,'snap')],MS*1.75,zwei=1)
        def go(c):
            sh=ruckeln(T%6,0,s=7.);luft(c,t,0.,470,(1500,220,110));c.translate(*sh);F=pal(SE,0.)
            for i in range(9): u=((i/9.+T*.030)%1.);y=lerp(480,1180,u**2.0);band(c,y,mixc(F[1],F[3],u),t,int(1+u*3),.3+1.1*u,0,700,mixc(F[2],'#FFFFFF',.55),x0=-200,x1=2120) if i<9 else None
            K_=sorted([(((i*.173+T*.026)%1.),i) for i in range(16)])
            for u,i in K_:
                if u<.72: R=random.Random(i);a=R.uniform(-1,1);moewe(c,960+a*(240+1500*u**2),300-120*u+R.uniform(-150,90)*(1+u),.16+1.0*u**2,t+i*3,'flieg',1 if a<0 else -1,ph=i,lid=.1,px=.7,auf=1. if u>.4 else 0.,rand=RAND)
            S.draw(c,T,rand=RAND);bring(c,M,T,.42,rand=RAND)
            for u,i in K_:
                if u>=.72: R=random.Random(i);sg=1 if i%2 else -1;v=(u-.72)/.28;moewe(c,960-sg*(300+1100*v),230+R.uniform(-60,160)+260*v,1.1+1.7*v,t+i*3,'flieg',-sg,ph=i,lid=.1,px=-.6,auf=1.,rand=RAND)
            band(c,920,F[3],t,3,1.4,0,700,mixc(F[3],'#FFFFFF',.5));[spritz(c,960+sg*(330+j*40),960,(T*1.5+j*5+(6 if sg>0 else 0))%14,1.8,9,seed=j+3) for sg in(-1,1) for j in range(2)];gischt(c,960,950,2.1,t*2);band(c,1030,F[4],t,4,1.4,0,700,mixc(F[4],'#FFFFFF',.5))
        return board(go)
    if t<172:                                                    # everything stops for a moment, and then it's gone
        T=t-104;SN=[12,18,23,28,32,36,39];FANG=52
        def wo(i,T): u=T/70.;return (430+i*140+u*(26+6*i),560-250*sin(pi*(.12+.80*(i/7.)))*(.9+.2*u)-60*sin(pi*u*1.1)+(275*lin(30,FANG,T) if i==7 else 0)),.3*i+T*.045*(1 if i%2 else -1)
        S=Mi([(0,dict(sp=((0.,-190.),(26.,-214.),(76.,-240.),(108.,-250.)),hd=(156.,-272.),ti=.5,ya=.8,px=.9,py=-.5,lid=(-.2,-.2),pu=.7,mu='schrei',J=.8,haar=1.4,al=((60.,-320.),(100.,-400.)),pl='offen',wl=-1.2,ar=((180.,-190.),(250.,-190.)),pr='offen',wr=0.,ll=((-70.,-170.),(-130.,-150.),(-180.,-150.)),fl=1.7,lr=((-60.,-210.),(-126.,-220.),(-180.,-230.)),fr=1.6)),(40,dict(sp=((0.,-190.),(28.,-210.),(80.,-232.),(112.,-240.)),hd=(160.,-262.),ti=.3,ya=.8,px=.9,py=0.,lid=(.1,.1),mu='zaehne',haar=1.4,al=((130.,-300.),(230.,-310.)),pl='flach',wl=-.2,vl=1,ar=((180.,-180.),(260.,-150.)),pr='flach',wr=0.,ll=((-70.,-170.),(-130.,-150.),(-180.,-150.)),fl=1.7,lr=((-60.,-210.),(-126.,-220.),(-180.,-230.)),fr=1.6),8,'soft')],x=lambda T:300+T*11.5,y=lambda T:1100-60*sin(pi*T/68.),sc=1.75,zwei=1)
        def go(c):
            c.clear(col('#F2A24A'));G=Pic(c);[G.fill(poly([(960,560),polar((960,560),a+T*.004,1700),polar((960,560),a+.13+T*.004,1700)]),'#F7B968') for a in np.arange(0,6.28,.262)];zu=T>=FANG;w=S.at(T)['ar'][-1];S.draw(c,T,rand='#FFE3B0')
            k=S.welt(T,(w[0]+60,w[1]-26));zu or karton(c,k[0],k[1],t,1.5,auf=1.,k=0.,pizza=0,rand='#FFE3B0')
            for i in range(8):
                (x,y),a=wo(i,T)
                if i<7 and T<SN[i] or i==7 and T<FANG: stueck(c,x,y,1.35,a)
            for i,f in enumerate(SN):
                u=(T-f)/14.+.5;(x,y),a=wo(i,f)
                if 0<=u<1: sg=1 if i%2 else -1;xx=x+sg*(u-.5)*1500;yy=y+20-(2*u-1)**2*430;nah=u>=.5;moewe(c,xx-sg*96,yy+66,1.45,t*.6,'flieg',sg,ph=i*2.,lid=.1 if not nah else 1.,px=.9,auf=0. if nah else min(1.,.3+u*1.6),ti=-22*(1-2*u)*-1,voll=.7*nah,zu=nah,rand='#FFE3B0');nah and u<.8 and stueck(c,xx+sg*36,yy+14,.8,a)
                0<=T-f<6 and klatsch(c,x,y,T-f,70.,9,w=11.)
            if zu: karton(c,k[0],k[1],t,1.5,k=0.,rand='#FFE3B0');klatsch(c,k[0],k[1]-60,T-FANG,190.,14,w=16.)
        return board(go)
    T=t-172                                                      # quiet
    S=Bo([(0,lambda t:treib(t,lid=(.45,.45),mu='gerade',ya=.2,px=0.,al=((-200.,-240.),(-240.,-180.)),ar=((200.,-240.),(250.,-180.))))],x=960.,y=lambda t:WL+190+9*sin(t*.10),sc=1.1);M=sitz(S,schulter(S),[(0,dict(ya=.1,lid=(.45,.45),mu='gerade',al=((-60.,-250.),(-20.,-216.)),wl=.2,pl='flach',vl=1,ar=((70.,-250.),(30.,-216.)),wr=2.9,pr='flach'))],MS*1.2)
    SI=[(-205,-196,1),(-120,-172,1),(110,-172,-1),(196,-196,-1),(150,-400,-1),(28,-628,1)];RU=(6,14,20)
    def go(c):
        luft(c,t,0.,620,(1480,330,190));KZ(c,lerp(1.42,1.5,T/34.),960,600);bucht(c,t,0.,0,.7);S.draw(c,T,rand=RAND);M.draw(c,T,rand=RAND);p=M.welt(T,(4,-236));karton(c,p[0],p[1],t,MS*1.1,k=0.,rand=RAND)
        for i,(x,y,fl) in enumerate(SI):
            a=0.
            for j,f in enumerate(RU):
                if (i*2+1)%6==j*2+1-(0): a=sin(pi*lin(f,f+7,T))
            q=S.welt(T,(x,y));fall=EASE['in'](lin(24,33,T)) if i==3 else 0.;c.save();c.translate(q[0]+90*fall,q[1]+190*fall);c.rotate(150*fall);moewe(c,0,0,.62*(1+.10*a),t,'sitz',fl,lid=1.,zu=a<.1,px=0,auf=a,voll=1.,rand=RAND);c.restore()
        vorn_(c,t,0.,0,.7);gischt(c,960,WL+16,1.1,t);T>=31 and spritz(c,1270,WL+20,T-31,1.,9)
    return board(go)
# ================================================================== 5  what's left (0-132)
def von_oben_bo(c,x,y,s,t,a=0.):
    """he and she from straight above"""
    G=Pn(c,5./max(.35,s**.5),RAND,(4.,3.));c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);[G.group([(tube([(sg*90,-10),(sg*190,30),(sg*240,90)],[50,46,38]),FE_)],[(tube([(sg*80,10),(sg*180,50),(sg*226,104)],[26,24,20]),FED)]) for sg in(-1,1)];[G.group([(z,GE)]) for sg in(-1,1) for z in handp((sg*240,92),1.2 if sg>0 else 1.9,'flach',2.2,-sg)];G.group([(ell(0,0,214,206),RI)],[(ell(-26,24,206,200),RID)]);P=[polar((0,0),k*2*pi/17,(196 if k%2 else 174)) for k in range(17)];G.group([(blob(P),RIG)],[(blob([(-240,-240,0),(-60,-240,0),(-80,0),(-40,240,0),(-240,240,0)]),RIGD)]);[(lambda R,b:G.line([polar(polar((0,0),b,R.uniform(146,170)),b*3,9),polar(polar((0,0),b,R.uniform(146,170)),b*3+pi,9)],7.,('#FFF3DC','#39C2B4','#F8C43A','#E8453C')[k%4],(1,1),sm=False))(random.Random(k),k*.31) for k in range(20)]
    G.group([(pelz([polar((0,0),k*pi/5,(134,120)[k%2]) for k in range(10)],20,10.),FE_)],[(blob([(-200,-200,0),(-40,-200,0),(-60,0),(-20,200,0),(-200,200,0)]),FED)]);[G.group([(ell(sg*92,-14,26,20),GE)]) for sg in(-1,1)];G.group([(ell(0,-10,92,88),FE_)],[(ell(-40,20,70,80),FED)]);G.group([(ell(20,-24,36,34),HUT)],[(ell(20,-24,23,22),HUTW),(ell(20,-24,12,11),'#F8C43A')]);von_oben(c,-118,30,.75,-.6,t,0,'mika');c.restore()
def b3(t):
    if t<62:
        S=Bo([(0,lambda t:treib(t,lid=(.4,.4),an=-.4,mu='traurig',br_=6.,ya=.5,px=.7,py=1.,ar=((190.,-250.),(120.,-200.)),pr='ruhe',wr=2.6)),(18,lambda t:treib(t,lid=(.1,.1),mu='zu',ya=.5,px=.7,py=1.,ti=.06,ar=((236.,-240.),(lerp(210,286,EASE['soft'](lin(18,34,t)))+5*sin(t*1.4),-322.)),pr='zeig',wr=0.,vr=1,gr=.9),6,'soft'),(37,lambda t:treib(t,lid=(-.2,-.2),mu='o',J=.7,br_=12.,ya=.4,px=.6,py=1.,ar=((230.,-400.),(280.,-470.)),pr='offen',wr=-1.),2,'hau'),(48,lambda t:treib(t,lid=(.3,.3),mu='traurig',an=-.5,ya=-.5,px=-.8,py=.6,ti=-.05,ar=((200.,-250.),(250.,-190.)),pr='flach',wr=.4),5,'soft')],x=760.,y=lambda t:WL+190+6*sin(t*.08),sc=1.15)
        halt=dict(ar=((66.,-240.),(38.,-168.)),pr='flach',wr=2.9,al=((-62.,-240.),(-34.,-168.)),pl='flach',wl=.2,vl=1);M=Mi([(0,dict(halt,ya=-.1,px=0.,py=1.,lid=(.35,.35),an=-.5,mu='traurig')),(24,dict(halt,ya=-.8,px=-.9,py=.3,lid=(.4,.4),mu='gerade'),4,'snap'),(33,dict(halt,ya=-.8,px=-.9,py=.3,lid=(.4,.4),mu='gerade',al=((-80.,-320.),(-90.,-420.)),wl=-1.7),2,'snap'),(37,dict(halt,ya=-.8,px=-.9,py=.3,lid=(.3,.3),mu='zaehne',an=.7,al=((-90.,-290.),(-116.,-236.)),wl=2.2),2,'hau'),(47,dict(halt,ya=-.1,px=0.,py=1.,lid=(.35,.35),mu='gerade'),4,'pop')],x=1230.,y=lambda t:WL+34+6*sin(t*.08),sc=1.05)
        def go(c):
            luft(c,t,1.,620);z=lerp(1.18,1.26,t/62.);KZ(c,z,970,540);bucht(c,t*.5,1.,0,.35);S.draw(c,t,rand='#D9F0EA');G=Pn(c,5.,'#D9F0EA');G.group([(rrect(1120,WL+22,220,30,14),'#A8603A')],[(R4(1110,WL+38,250,30),'#6E3A2A')]);M.draw(c,t,rand='#D9F0EA');p=M.welt(t,(2,-176));karton(c,p[0],p[1],t,.78,auf=.72,k=0.,pizza=0,von=.5,rand='#D9F0EA');stueck(c,p[0],p[1]-42,.60,.5);vorn_(c,t*.5,1.,0,.35);gischt(c,760,WL+16,1.1,t*.5,cl='#EAF6F2',cd='#A9C9C4');37<=t<43 and klatsch(c,1112,WL-214,t-37,56.,8)
            [Pic(c).fill(ell((i*430+t*(1.6+i*.5))%2700-400,(420,650,860)[i%3],460,40),'#DCECE6',.22) for i in range(7)]
        return board(go)
    T=t-62                                                       # from above. further. further
    u=EASE['soft'](lin(4,48,T));z=math.exp(lerp(math.log(1.25),math.log(.085),u));da=sm(14,44,T)
    def go(c):
        c.clear(col(mixc('#58868C','#2E5A66',u)));G=Pic(c)
        for i in range(70): R=random.Random(i);l=R.uniform(30,70);x=(R.uniform(-960,960)*(1.6*z**.35)+960);y=(R.uniform(-540,540)*(1.6*z**.35)+540);G.line([(x-l*z**.3,y),(x,y-7*z**.3+3*sin(t*.1+i)),(x+l*z**.3,y)],5.*z**.3+1,'#A8CCC8',(.2,.2),.6)
        c.save();c.translate(960,540);c.scale(z/.085,z/.085);k=skia.Paint();k.setAlphaf(.75*da)
        c.saveLayer(None,k);D='#143440';g=Pic(c)
        for i in range(8): a=i*pi/4+.25+.05*sin(t*.08+i);g.fill(tube([polar((0,60),a,120),polar((0,60),a+.18*sin(t*.07+i),320),polar((0,60),a+.34*sin(t*.07+i+.6),520),polar((0,60),a+.55*sin(t*.07+i+1.2),700)],[90,64,40,12]),D)
        g.fill(blob([(-230,60),(-250,-120),(-150,-300),(0,-350),(150,-300),(250,-120),(230,60),(0,150)]),D);c.restore()
        a_=EASE['pop'](lin(52,57,T))
        if a_>0: [(Pic(c).fill(ell(sg*110,-70,62,56*a_),'#BFF3E2'),Pic(c).fill(ell(sg*110,-70,34,34*min(1,a_)),'#2A8C8A'),Pic(c).fill(rrect(sg*110-24,-80,48,20*min(1,a_),9),TK)) for sg in(-1,1)]
        c.restore();von_oben_bo(c,960,540+20*0,z,t,.1*sin(t*.05)+.3*u)
    return board(go)
# ================================================================== 6  she's rather big (0-168)
NR='#D9F0EA'
def pfeiler(c,x,h,t,i,s=1.,fl=1,y=WL+60):
    """an arm that comes out of the water like a tower. h: how far"""
    if h<=.02: return
    w=14*sin(t*.09+i);H=760*h*s;P=[(x-fl*30*s,y+90),(x,y-H*.25),(x+fl*26*s+w,y-H*.55),(x-fl*6*s+w*1.6,y-H*.85),(x-fl*(90*s*h)+w*2,y-H),(x-fl*(150*s*h)+w*2.4,y-H*.90)];fangarm(c,P,(84*s,72*s,58*s,44*s,28*s,11*s),1,5.6,NR,fl if fl>0 else -1)
def c1(t):
    if t<64:
        TA=[(1560,1.,-1),(300,1.05,1),(1290,.8,-1),(600,.75,1),(1790,1.2,-1),(90,1.2,1)];F_=[8+i*8 for i in range(6)];kz=[(0,lambda t:treib(t,ya=.1,mu='gerade',lid=(.3,.3)))]
        for i,f in enumerate(F_): sg=1 if TA[i][0]>960 else -1;kz.append((f+2,(lambda sg,i:lambda t:treib(t,ya=.95*sg,px=.9*sg,lid=(-.2,-.2),pu=.6,mu='o' if i%2 else 'zaehne',J=.8,br_=12.+2*i,an=-.4,sp=((-20.,-150.),(-14.,-236.),(6.,-352.-4*i),(16.,-434.-4*i)),hd=(24.+10*sg,-508.-4*i),al=((-190.,-330.),(-210.,-430.)),pl='offen',wl=-1.8,ar=((200.,-330.),(230.,-430.)),pr='offen',wr=-1.3))(sg,i),2,'pop'))
        S=Bo(kz,x=960.,y=lambda t:WL+128+8*sin(t*.12),sc=.66);M=sitz(S,schulter(S),[(0,dict(HOCH,ya=.5,lid=(.4,.4),mu='gerade')),(26,dict(HOCH,ya=-.7,px=-.8,py=-.7,lid=(.2,.2),mu='gerade'),4,'pop'),(44,dict(HOCH,ya=.7,px=.8,py=-.9,lid=(.1,.1),mu='o',J=.6),4,'pop')],MS*.80)
        def go(c):
            sh=ruckeln(t,*F_,s=9.);luft(c,t,1.,620);KZ(c,lerp(1.16,1.0,t/64.),960+sh[0],520+sh[1]);bucht(c,t,1.,0,.7);[pfeiler(c,TA[i][0],EASE['pop'](lin(F_[i],F_[i]+7,t)),t,i,TA[i][1]*.8,TA[i][2],WL+10) for i in(2,3)];S.draw(c,t,rand=NR);bring(c,M,t,.72,k=0,rand=NR) if 0 else (M.draw(c,t,rand=NR),(lambda w:karton(c,w[0],w[1],t,MS*.80*.72*1.27,k=0.,rand=NR))(M.welt(t,(100,-450))));[pfeiler(c,TA[i][0],EASE['pop'](lin(F_[i],F_[i]+7,t)),t,i,TA[i][1],TA[i][2]) for i in(0,1,4,5)]
            vorn_(c,t,1.,0,.8);gischt(c,960,WL+12,.72,t,cl='#EAF6F2',cd='#A9C9C4')
            for i in range(6): x=TA[i][0]-TA[i][2]*20;f=F_[i];(t<f and t>f-14) and [Pn(c,3.,None).group([(ell(x+(j-2)*34,WL+20-((t*3+j*17)%40),12+j%3*5,12+j%3*5),'#DDF1EE')]) for j in range(5)];spritz(c,x,WL+20,t-f,1.5,10,'#EAF6F2',i);t>=f and gischt(c,x,WL+(16 if i in(2,3) else 54),.6*TA[i][1],t,i,'#EAF6F2','#A9C9C4')
        return board(go)
    if t<92:                                                     # let her go first
        T=t-64;S=Bo([(0,lambda t:treib(t,sp=((0.,-150.),(0.,-226.),(0.,-320.),(0.,-385.)),hd=(0.,-455.+max(0,10-t)*4),lid=(-.2,-.2),pu=.55,py=-.8,mu='zaehne',br_=16.,an=-.6,ya=0.,ti=0.,ar=((200.,-300.),(74.,-300.)),pr='griff',wr=3.0,al=((-200.,-300.),(-74.,-300.)),pl='griff',wl=.14,vl=1))],x=960.,y=1290.,sc=1.7,zwei=1)
        M=Mi([(0,dict(HOCH,ya=0.,px=0.,lid=(.1,.1),mu='o',J=.6,haar=0.)),(8,dict(HOCH,ya=0.,px=0.,lid=(.45,.45),mu='gerade'),4,'soft'),(17,dict(HOCH,ya=.15,px=.1,py=-1.,ti=-.10,lid=(.15,.15),mu='gerade'),4,'pop')],x=960.,y=1130.,sc=1.35)
        def go(c):
            luft(c,t,1.,620);[pfeiler(c,x,1.,t,i,1.25,f,WL+140) for i,(x,f) in enumerate(((250,1),(1690,-1)))];bucht(c,t,1.,0,.7,800);S.draw(c,T,zit=7.,rand=NR);k=lambda G,q,out:None;M.draw(c,T,rand=NR);w=M.welt(T,(100,-450));karton(c,w[0],w[1],t,1.35*.92,k=0.,rand=NR);[Pn(c,5.,NR).group([(z,GE) for z in handp(S.welt(T,(sg*78,-296)),(pi-.1 if sg>0 else .1),'griff',2.6*1.7*.62,-sg)]) for sg in(-1,1)];Pic(c).fill(R4(0,0,1920,1080),'#17323C',.55*sm(10,26,T))
        return board(go)
    T=t-92                                                       # it's late
    hoch=EASE['soft'](lin(4,34,T));lid=1. if T<36 else lerp(1.,.46,EASE['pop'](lin(36,42,T)));tp=[(54+i*7) for i in range(3)];k=max([sin(pi*lin(a,a+6,T)) for a in tp]);AR=EASE['pop'](lin(44,52,T))
    def go(c):
        sh=ruckeln(T,6,s=8.) if T<34 else (0,0);luft(c,t,1.,620);c.translate(*sh);[pfeiler(c,x,1.,t,i,1.15,f,WL+90) for i,(x,f) in enumerate(((130,1),(1830,-1)))]
        mama(c,960,lerp(1560,560,hoch),.98,dict(lid=(lid,lid),px=0. if T<46 else .15,py=.9,mu='zu' if T<48 else 'gerade',br=0,ti=.012*sin(t*.1)),t,1.-.6*sm(40,70,T),rand=NR);T<34 and [Pic(c).line([(960+a,lerp(1560,560,hoch)-470+abs(a)*.5),(960+a*1.1,WL+60)],14.,'#DDF1EE',(.4,1),.8) for a in(-430,-250,-60,150,330,470)]
        if AR>0: fangarm(c,[(1500,1240),(1560,1000),(1500,lerp(1100,800,AR)),(1360,lerp(1000,660,AR)),(1250,lerp(1000,680,AR)),(1190,lerp(1050,730,AR))],(92,84,70,54,36,14),1,6.,NR,1);uhr_(c,1420,lerp(1040,716,AR),1.25);px=1420-46*k*0;fangarm(c,[(880,1260),(1010,1080),(1180,lerp(1300,960,AR)),(1330,lerp(1280,930,AR)-10+18*0),(1400-14*k,lerp(1240,836,AR)-52*k)],(80,66,50,34,13),1,6.,NR,-1);[klatsch(c,1408,770,T-a-3,60.,7,w=7.) for a in tp]
        F=pal(SE,1.);band(c,WL+60,F[2],t,2,1.,0,500,mixc(F[2],'#FFFFFF',.5));band(c,WL+130,F[3],t,3,1.,0,500,mixc(F[3],'#FFFFFF',.5));T<40 and [spritz(c,960+sg*(380+j*70),WL+90,(T*1.+j*6)%15,1.8,8,'#EAF6F2',j) for sg in(-1,1) for j in range(2)]
        SB=Bo([(0,treib(0,sp=((-20.,-150.),(-14.,-236.),(6.,-360.),(16.,-440.)),hd=(24.,-516.),al=((-190.,-350.),(-210.,-450.)),pl='offen',wl=-1.8,ar=((200.,-350.),(230.,-450.)),pr='offen',wr=-1.3))],x=560.,y=1150.,sc=.62);MB=sitz(SB,schulter(SB),[(0,dict(HOCH,ya=0.,hinter=1))],MS*.8);silh(c,lambda:(SB.draw(c,T,rand=None,zit=3.,wisch=0),MB.draw(c,T,rand=None,wisch=0,vor=lambda G,qq,out:kopf_h(c,qq,1.,t,None)),(lambda w:karton(c,w[0],w[1],t,MS*.8*.92,k=0.,rand=None))(MB.welt(T,(100,-450)))),'#17323C');band(c,1040,F[4],t,4,.8,0,300,mixc(F[4],'#FFFFFF',.5))
    return board(go)
# ================================================================== 7  that's all there is (0-262)
def wall(c,t,x,y,T,al=.7,cl='#EAF6F2'):
    """it can be heard as far as the harbour"""
    G=Pic(c)
    for i in range(4):
        u=(T*.045+i/4.)%1.;r=170+1300*u
        for m in(0.,pi,-pi/2): G.line([(x+cos(a)*r,y+sin(a)*r) for a in np.linspace(m-.42,m+.42,22)],8.+16.*(1-u),cl,(.15,.15),al*(1-u)**.7,sm=False)
def nah_m(c,q,t,s=1.75,y=600,x=960,k=1.,tr=.3): luft(c,t,k,900);mama(c,x,y,s,q,t,tr,rand=NR)
def c2(t):
    halt=dict(ar=((86.,-240.),(106.,-160.)),pr='flach',wr=-.2,al=((-60.,-230.),(4.,-166.)),pl='flach',wl=.2,vl=1)
    if t<34:
        M=Mi([(0,dict(halt,ya=.2,py=-.9,lid=(.25,.25),mu='gerade')),(8,dict(halt,ya=.2,py=-.9,lid=(.15,.15),mu='zaehne',br_=4.,an=-.3),3,'pop'),(20,dict(halt,ya=.2,py=-.9,px=.1,lid=(.15,.15),mu='zaehne',br_=8.,an=-.5,ti=.08),4,'soft')],x=880.,y=1380.,sc=2.1);a=EASE['pop'](lin(6,12,t))
        def go(c): luft(c,t,1.,900);pfeiler(c,1650,1.,t,1,1.3,-1,WL+200);M.draw(c,t,rand=NR);p=M.welt(t,(70,-160));karton(c,p[0],p[1],t,1.75,auf=a*.5,k=0.,pizza=0,von=.5,rand=NR);a>.3 and stueck(c,p[0],p[1]-94,1.4,.5);12<=t<16 and Pic(c).line([(p[0]+30,p[1]-300),(p[0]+60,p[1]-330)],5.,'#FFFFFF')
        return board(go)
    if t<62: T=t-34;return board(lambda c:nah_m(c,dict(lid=(lerp(.46,.60,sm(4,12,T)),)*2 if T<15 else (.60,.60),py=.95 if T<15 else .75,px=0. if T<15 else -.45 if T<22 else .1,mu='zu' if T<10 else 'gerade',an=.22*sm(10,18,T),ti=.02*sin(t*.2)),t,1.9+.006*T,640))
    if t<92:                                                     # it was him
        T=t-62;S=Bo([(0,lambda t:treib(t,ya=.8,px=.9,lid=(.2,.2),mu='zaehne',br_=10.,an=-.4)),(5,lambda t:treib(t,ya=.8,px=.9,lid=(.2,.2),mu='zaehne',br_=10.,an=-.4,al=((-60.,-250.),(110.,-262.)),pl='zeig',wl=0.,vl=1,ar=((220.,-300.),(250.,-300.)),pr='zeig',wr=.1),3,'hau')],x=700.,y=1230.,sc=1.35);M=sitz(S,schulter(S),[(0,dict(HOCH,ya=.8,px=.9,lid=(.3,.3),mu='zaehne')),(7,dict(HOCH,ya=.8,px=.9,lid=(.3,.3),mu='zaehne',al=((40.,-300.),(140.,-296.)),pl='zeig',wl=.05,vl=1),3,'hau')],MS*1.5)
        def go(c):
            luft(c,t,1.,620);bucht(c,t,1.,0,.7,760);S.draw(c,T,rand=NR);M.draw(c,T,rand=NR);w=M.welt(T,(100,-450));karton(c,w[0],w[1],t,MS*1.5*.92,k=0.,rand=NR);F=pal(SE,1.);u=lin(13,26,T);b=sin(pi*lin(13,20,T));y=968+8*sin(t*.12);moewe(c,1460,y,1.7*(1+.12*b),t,'sitz',-1,voll=1.,lid=.3 if T<13 else .75,px=.9 if T<22 else -.7,py=-.2,auf=b,rand=NR)
            T>=14 and Pic(c).fill(move(ell(0,0,16,6),1320-60*u,880+130*u+10*sin(T*.7),.5*sin(T*.6)),'#FFFFFF');band(c,970,F[3],t,3,1.,0,500,mixc(F[3],'#FFFFFF',.5));gischt(c,700,985,1.35,t,cl='#EAF6F2',cd='#A9C9C4')
        return board(go)
    if t<130:                                                    # something's humming down there
        T=t-92;an_=sm(6,24,T);z=lambda f,a=8.:a*an_*sin(t*f)
        q=dict(lid=(.6,.6),py=.6,mu='gerade',an=.2) if T<16 else dict(lid=(-.2,-.2),pu=.55,py=1.,mu='zaehne')
        def go(c): c.translate(z(1.9),z(2.3,6.));nah_m(c,q,t,1.75,600);G=Pic(c);[G.line([(960+cos(a)*r*1.5,1010+sin(a)*r*.22) for a in np.linspace(0,6.284,50)],8.,'#EAF6F2',(1,1),.7*an_*(1-u),sm=False) for i in range(4) for u in(((T*.05+i/4.)%1.),) for r in(80+900*u,)]
        return board(go)
    if t<200:                                                    # that's why
        T=t-130;up=EASE['pop'](lin(3,11,T));cry=T>=16;KH=T>=34
        S=Bo([(0,lambda t:treib(t,ya=-.6,px=-.9,py=.7,lid=(-.1,-.1),mu='o',J=.7,br_=10.)),(16,lambda t:treib(t,ya=-.3,ti=.12,lid=(1.,1.),mu='zaehne',br_=14.,an=-.6,al=((-200.,-420.),(-104.,-500.)),pl='flach',wl=-1.,vl=1,ar=((230.,-420.),(150.,-500.)),pr='flach',wr=-2.1),2,'hau')],x=1330.,y=WL+190,sc=1.0,zwei=1)
        M=sitz(S,lambda t:(-150.,-350.),[(0,dict(HOCH,kopfh=.5,ya=-.7,px=-.8,py=.8,lid=(.1,.1),mu='o',J=.6)),(16,lambda t:dict(HOCH,kopfh=.5,ya=-.6,lid=(1.,.8),mu='zaehne',haar=-1.2-.3*sin(t*2.),ti=.12),2,'hau'),(30,lambda t:dict(HOCH,kopfh=.5,ya=-.4,lid=(1.,1.),mu='zaehne',haar=-1.2-.3*sin(t*2.),ti=.08,al=((-70.,-320.),(-62.,-392.)),pl='griff',wl=-1.3,vl=1),3,'snap'),(35,lambda t:dict(HOCH,kopfh=1.,ya=-.4,lid=(.45,.45),mu='schief',haar=-1.2-.3*sin(t*2.),al=((-60.,-268.),(-44.,-204.)),vl=0),3,'pop'),(48,lambda t:dict(HOCH,kopfh=1.,ya=-.2,px=0.,py=-1.,lid=(.2,.2),mu='schief',haar=-1.2-.3*sin(t*2.),br_=6.),3,'pop'),(56,lambda t:dict(HOCH,kopfh=1.,ya=-.8,px=-.8,lid=(.3,.3),mu='grins',haar=-1.2-.3*sin(t*2.),al=((-20.,-300.),(60.,-330.)),pl='griff',wl=.2,vl=1),3,'snap'),(62,lambda t:dict(HOCH,kopfh=1.,ya=-.8,px=-.8,lid=(.2,.2),mu='grins',haar=-1.2-.3*sin(t*2.),al=((-90.,-300.),(-170.,-300.)),pl='flach',wl=3.1,vl=1),2,'hau')],MS*1.45,zwei=1)
        def go(c):
            zz=(7*sin(t*2.6),5*sin(t*3.1)) if cry else (0,0);luft(c,t,1.,620);KZ(c,1.32,950+zz[0],650+zz[1]);bucht(c,t,1.,0,.8);[pfeiler(c,x,1.,t*(1 if not cry else 3),i,1.1,f,WL+10) for i,(x,f) in enumerate(((150,1),(1840,-1)))]
            cry and wall(c,t,560,700,T);S.draw(c,T,rand=NR);M.draw(c,T,rand=NR);w=M.welt(T,(100,-450));karton(c,w[0],w[1],t,MS*1.45*.92,k=0.,rand=NR,auf=.7*(T>=54),pizza=0)
            if T>=56: a=M.welt(T,(M.at(T)['al'][-1][0]-10,M.at(T)['al'][-1][1]-14));u=lin(63,69,T);p=(lerp(a[0],580,u),lerp(a[1],760,u)-150*sin(pi*u));stueck(c,p[0],p[1],.62,.4+u*9)
            y=lerp(1120,800,up);baby(c,560,y+(6*sin(t*2.9) if cry else 0),1.75,dict(mu='o' if T<12 else 'traurig' if 0 else 'zu',lid=(.0,.0),px=.4,py=-.3,J=.8) if not cry else dict(mu='schrei',J=1.3+.25*sin(t*1.7),lid=(1.,1.),wein=1,arme='hoch',ti=.06*sin(t*.9),sq=1.+.05*sin(t*1.7)),t,rand=NR)
            vorn_(c,t,1.,0,1.);gischt(c,1330,WL+16,1.,t,cl='#EAF6F2',cd='#A9C9C4');gischt(c,560,WL+16,.8,t,3,'#EAF6F2','#A9C9C4');spritz(c,560,WL+20,T-4,1.6,10,'#EAF6F2')
        return board(go)
    T=t-200                                                      # quiet
    q=dict(mu='o',J=1.6,lid=(-.1,-.1),pu=.9,arme='hoch',py=.2) if T<8 else dict(mu='kau',lid=(.1,.1),arme='ruhe',py=.2,pu=1.) if T<34 else dict(mu='zu',lid=(1.,1.),arme='ruhe',sq=1.-.12*sin(pi*lin(34,41,T))) if T<41 else dict(mu='o',J=.7,lid=(.1,.1),arme='ruhe',px=.7,py=-.6,ya=.5)
    def go(c):
        luft(c,t,1.,700);bucht(c,t*.6,1.,0,.6,800);baby(c,960,830,3.6,q,t,rand=NR);T<3 and stueck(c,960+(3-T)*90,800-T*10,1.6,T);F=pal(SE,1.);band(c,960,F[3],t*.6,3,.8,0,500,mixc(F[3],'#FFFFFF',.5));T<8 and klatsch(c,960,820,T-2,260.,11,w=13.)
        if 34<=T<48: u=(T-34)/14.;Pn(c,4.,NR).group([(ell(1010+90*u,790-130*u,20+16*u,20+16*u),'#DDF1EE')]) if u<.9 else None
    return board(go)
# ================================================================== 8  he's soft (0-214)
KP=[(-150,60),(-190,-60),(-60,150),(70,152),(190,-70),(150,50)]
def gesicht(c,q,t,x=960.,y=560.,s=2.2,k=1.,rand=NR):
    """his face with shoulders, at sea"""
    luft(c,t,k,900);G=Pn(c,6.,rand,(7.,5.));G.group([(pelz([(x-1020,1300),(x-900,y+420),(x-560,y+230),(x,y+160),(x+560,y+230),(x+900,y+420),(x+1020,1300)],26,34.,8),FE_)],[(blob([(x-1300,1400,0),(x-1300,0,0),(x-420,0,0),(x-480,1400,0)]),FED)]);affe_kopf(c,x,y,s,q,t,rand)
def c3(t):
    if t<26:                                                     # he's never seen anything like it
        q=dict(mu='o',J=.7,lid=(.1,.1),px=.7,py=-.6,ya=.5) if t<7 else dict(mu='smile',pu=1.22,lid=(-.1,-.1),px=.5,py=-.4,ya=.4,wange=.9,arme='drueck',sq=1.+.06*sin(t*.9))
        def go(c): luft(c,t,1.,700);bucht(c,t*.6,1.,0,.6,800);baby(c,960,830,3.6,q,t,rand=NR);band(c,960,pal(SE,1.)[3],t*.6,3,.8,0,500,'#A9C9C4');t>=7 and [funkel(c,960+a,b,t-7-i*2,46.,12) for i,(a,b) in enumerate(((-420,360),(430,300),(300,520)))]
        return board(go)
    if t<50:
        T=t-26;u=lin(0,9,T);auf=T>=9;S=Bo([(0,lambda t:treib(t,ya=-.5,px=-.8,py=.4,lid=(.1,.1),mu='zu')),(3,lambda t:treib(t,ya=-.5,px=-.9,lid=(-.2,-.2),pu=.6,mu='o',br_=12.),2,'pop'),(9,lambda t:treib(t,ya=0.,ti=.10*sin(t*.6)*math.exp(-(t-9)*.12),sp=((-20.,-150.),(-10.,-232.),(26.,-340.),(46.,-410.)),hd=(70.,-470.),al=((-200.,-380.),(-250.,-490.)),pl='offen',wl=-2.,ar=((230.,-380.),(280.,-490.)),pr='offen',wr=-1.1),2,'hau')],x=1330.,y=WL+190,sc=1.0,zwei=1);M=sitz(S,lambda t:(-150.,-350.),[(0,dict(HOCH,ya=-.6,px=-.8,lid=(.3,.3),mu='smile')),(9,dict(HOCH,ya=.7,px=.9,lid=(-.1,-.1),mu='o',J=.9,haar=.8),2,'snap')],MS*1.45)
        def go(c):
            sh=ruckeln(T,9,s=14.);luft(c,t,1.,620);KZ(c,lerp(1.32,1.5,sm(6,14,T)),lerp(950,1290,EASE['soft'](lin(3,12,T)))+sh[0],650+sh[1]);bucht(c,t,1.,0,.8);S.draw(c,T,rand=NR);M.draw(c,T,rand=NR);w=M.welt(T,(100,-450));karton(c,w[0],w[1],t,MS*1.45*.92,k=0.,rand=NR);h=S.at(T)['hd'];z=S.welt(T,(h[0],h[1]+70))
            if not auf: baby(c,lerp(560,z[0],u),lerp(800,z[1],u)-230*sin(pi*u),lerp(1.75,1.3,u),dict(mu='smile',pu=1.2,arme='hoch',wange=.9,ti=.5*u,sq=1.25),t,rand=NR)
            else: baby(c,z[0],z[1],1.3,dict(mu='smile',lid=(1.,1.),wange=.9,arme='drueck',sq=1.-.2*math.exp(-(T-9)*.4)*cos((T-9)*1.2)),t,rand=NR);klatsch(c,z[0],z[1]-70,T-9,150.,11,w=12.)
            vorn_(c,t,1.,0,1.);gischt(c,1330,WL+16,1.,t,cl='#EAF6F2',cd='#A9C9C4');T<8 and spritz(c,560,WL+10,T,1.6,9,'#EAF6F2')
        return board(go)
    if t<92:                                                     # and he's off
        T=t-50;q=dict(lid=(.95,.95) if T<14 else (lerp(.95,.45,sm(14,20,T)),)*2,mu='zu',py=1.,br=6.,an=-.3) if T<30 else dict(lid=(.45,.45),py=1.,mu='smile',br=10.,an=-.4,wange=.5)
        b=dict(mu='smile',lid=(1.,1.),arme=KP) if T<10 else dict(mu='o',J=1.+1.*sin(pi*lin(10,20,T)),lid=(1.,1.),arme=KP,sq=1.+.12*sin(pi*lin(10,20,T))) if T<20 else dict(mu='o',J=.5,lid=(1.,1.),arme=KP,schlaf=1,sq=1.+.03*sin(t*.16))
        return board(lambda c:(gesicht(c,q,t),baby(c,960,700,1.9,dict(b,wange=.8),t,rand=NR)))
    if t<134:                                                    # that's the first time today
        T=t-92;PS=EASE['soft'](lin(24,34,T))
        q=dict(lid=(-.1,-.1),pu=.9,py=.7,mu='o',J=.7,br=0) if T<9 else dict(lid=(.2,.2),pu=1.15,py=.7,mu='smile',wange=.9) if T<22 else dict(lid=(.45,.45),pu=1.,py=.5,mu='zu',wange=.6)
        def go(c):
            nah_m(c,dict(q,ti=.02*sin(t*.12)),t,1.35,520,960,1.1,0.);9<=T<22 and [funkel(c,960+sg*265+20,400+j*20,T-9-j*3,30.,10) for sg in(-1,1) for j in(0,1)]
            PS>0 and (fangarm(c,[(1700,1240),(1560,1050),(1380,lerp(1240,930,PS)),(1180,lerp(1240,900,PS)),(1010,lerp(1240,860,PS)),(966,lerp(1240,745,PS))],(110,96,78,56,36,14),1,6.,NR,1))
        return board(go)
    T=t-134                                                      # very, very quietly
    PO=[10,19,28,37,46,62];lose=[i for i,f in enumerate(PO) if T>=f];zieh=EASE['soft'](lin(2,8,T))*26+sum(EASE['pop'](lin(f,f+4,T))*(26 if i<4 else 40) for i,f in enumerate(PO));zz=max([1-abs(T-f-2)/3. for f in PO]+[0.]);spann=EASE['in'](lin(48,62,T)) if T<62 else 0.
    y=lambda T:700-zieh*1.0-spann*90-(EASE['soft'](lin(66,78,T))*700);ord_=[2,3,0,5,1,4]
    def go(c):
        q=dict(lid=(-.1,-.1),pu=.7,py=.4,mu='zaehne',br=12.,an=-.4) if zz<=0 else dict(lid=(1.,1.),mu='zaehne',br=4.,an=-.3);T>=66 and q.update(lid=(.3,.3),mu='zu',py=-.8,an=-.2,br=8.);gesicht(c,dict(q,ti=.03*zz*(-1)**len(lose)),t,k=1.2)
        by=y(T);bx=960+10*sin(T*.5)*(T>62);arme=[None]*6
        for n,i in enumerate(ord_):
            if n not in lose: e=KP[i];arme[i]=((960+e[0]*1.9-bx)/1.9,(700+e[1]*1.9-by)/1.9)
        baby(c,bx,by,1.9,dict(mu='o',J=.5,lid=(1.,1.),arme=arme,schlaf=1,wange=.8,sq=1.+.10*spann),t,rand=NR)
        # her arm, round his tummy
        fangarm(c,[(2050,300),(1760,by-330),(1420,by-250),(1180,by-90),(1010,by+4),(860,by-30),(800,by-100)],(120,104,80,58,44,30,12),1,6.,NR,-1)
        for n,i in enumerate(ord_):
            f=PO[n];p=(960+KP[i][0]*1.9,700+KP[i][1]*1.9);klatsch(c,p[0],p[1],T-f,50. if n<5 else 90.,8,w=9.);T>=f and Pic(c).line([(p[0]+cos(a)*26,p[1]+sin(a)*24) for a in np.linspace(0,6.284,24)],6.,'#B8606A',(1,1),.8,sm=False)
    return board(go)
# ================================================================== 9  and nobody makes a sound (0-226)
MR='#FFE0B8'
def auge_nah(c,wer,t,T):
    """only the eyes. it's that kind of moment"""
    z=1+.02*T
    if wer==0: luft(c,t,2.,900);S=Mi([(0,dict(ya=0.,lid=(-.2,-.2),pu=.6,mu='zaehne',br_=8.))],x=960.,y=2600.,sc=5.2*z);S.draw(c,0,rand=MR)
    elif wer==1: gesicht(c,dict(lid=(-.2,-.2),pu=.55,mu='zaehne',br=14.,an=-.4),t,960,690,3.6*z,2.,MR)
    else: luft(c,t,2.,900);mama(c,960,640,2.1*z,dict(lid=(-.3,-.3),pu=.5,mu='zaehne'),t,0.,rand=MR)
    Pic(c).fill(R4(0,0,1920,150),TK);Pic(c).fill(R4(0,930,1920,150),TK)
def d1(t):
    W=0.
    ml=lambda t:WL+190+8*sin(t*.09)
    if t<56:
        S=Bo([(0,lambda t:treib(t,ya=-.6,px=-.8,lid=(.2,.2),mu='zu',ar=((200.,-250.),(250.+50*cos(t*.16),-200.-40*sin(t*.16))),al=((-190.,-250.),(-230.-50*cos(t*.16),-200.-40*sin(t*.16))))),(20,lambda t:treib(t,ya=-.6,px=-.8,lid=(1.,1.) if 26<t<32 else (.2,.2),mu='smile',al=((-190.,-330.),(-240.+16*sin(t*.5),-450.)),pl='offen',wl=-1.7,vl=0,ar=((200.,-250.),(250.+50*cos(t*.16),-200.-40*sin(t*.16)))),6,'soft')],x=lambda t:1280+t*1.6,y=ml,sc=.74);M=sitz(S,schulter(S),[(0,dict(ya=-.6,px=-.8,lid=(.35,.35),mu='smile',al=((-60.,-268.),(-44.,-204.)),ar=((66.,-268.),(60.,-204.)))),(20,lambda t:dict(ya=-.6,px=-.8,lid=(.35,.35),mu='smile',al=((-70.,-320.),(-100.+16*sin(t*.5+1),-400.)),pl='offen',wl=-1.8,vl=1),5,'soft')],MS*.95)
        def go(c):
            luft(c,t,2.,620);G=Pic(c);G.fill(ell(560,610,190,190),'#FFE9A8');G.fill(ell(560,610,250,250),'#FFE9A8',.25);KZ(c,1.+.10*EASE['soft'](t/56.),940,590);bucht(c,t*.6,2.,0,.5);wieg=.10*sin(t*.10);mama(c,520,700,.60,dict(lid=(1.,1.),mu='smile',wange=.8,ti=.02*sin(t*.10)),t,0.,rand=MR);fangarm(c,[(860,930),(910,800),(860,690),(740,650),(610,690),(540,660)],(56,50,42,32,22,9),1,5.,MR,1);baby(c,740+20*sin(t*.1),634,.62,dict(lid=(1.,1.),mu='o',J=.5,schlaf=1,arme='zu',ti=wieg),t,rand=MR)
            fangarm(c,[(170,960),(120,780),(170+10*sin(t*.3),620),(120+40*sin(t*.3),520)],(44,36,24,9),1,5.,MR,-1)
            S.draw(c,t,rand=MR);M.draw(c,t,rand=MR);vorn_(c,t*.6,2.,0,.5);gischt(c,S.x(t),WL+14,.75,t*.5,cl='#FFF1DC',cd='#E8B0A8')
        return board(go)
    if t<136:                                                    # oh no
        T=t-56;HALT=36
        S=Bo([(0,lambda t:treib(t,ya=-.5,px=-.8,lid=(.2,.2),mu='smile')),(18,lambda t:treib(t,ya=.6,px=.8,py=.5,lid=(-.2,-.2),pu=.6,mu='zaehne',br_=12.,an=-.4),2,'pop'),(HALT-3,lambda t:treib(t,sp=((-20.,-150.),(-10.,-230.),(30.,-330.),(60.,-396.)),hd=(100.,-452.),ya=.7,px=.8,py=.6,lid=(-.2,-.2),pu=.55,mu='zaehne',br_=14.,an=-.4,ar=((250.,-330.),(268.,-330.)),pr='griff',wr=.3,gr=.8),3,'hau'),(64,lambda t:treib(t,sp=((-20.,-150.),(-10.,-230.),(30.,-330.),(60.,-396.)),hd=(96.,-448.),ya=.7,px=.8,py=.6,lid=(1.,1.),mu='o',J=.5,br_=10.,an=-.4,ar=((250.,-330.),(268.,-330.)),pr='griff',wr=.3,gr=.8),5,'soft')],x=760.,y=lambda t:WL+190,sc=1.2)
        M=sitz(S,schulter(S),[(0,dict(ya=-.6,px=-.8,lid=(.35,.35),mu='smile')),(19,dict(ya=.7,px=.9,lid=(-.2,-.2),pu=.6,mu='o',J=.8,br_=8.),2,'pop'),(HALT-4,dict(ya=.8,px=.9,lid=(-.2,-.2),pu=.6,mu='zaehne',sp=((20.,-200.),(50.,-226.),(100.,-250.),(130.,-262.)),hd=(180.,-290.),al=((140.,-330.),(240.,-330.)),vl=1,ar=((190.,-210.),(290.,-250.)),pr='offen',wr=0.,ll=((-20.,-110.),(-40.,-60.),(-30.,-18.)),lr=((-60.,-190.),(-120.,-190.),(-176.,-200.)),fr=1.7),3,'hau')],MS*1.15) if 0 else sitz(S,schulter(S),[(0,dict(ya=-.6,px=-.8,lid=(.35,.35),mu='smile')),(19,dict(ya=.7,px=.9,lid=(-.2,-.2),pu=.6,mu='o',J=.8,br_=8.),2,'pop'),(HALT-3,dict(ya=.7,px=.9,lid=(-.2,-.2),pu=.6,mu='zaehne',br_=8.,al=((50.,-360.),(30.,-350.)),pl='offen',wl=-2.6,vl=1,ar=((90.,-350.),(116.,-420.)),pr='offen',wr=-1.3),2,'hau'),(64,dict(ya=.7,px=.9,lid=(1.,1.),mu='o',J=.5,al=((-60.,-262.),(-44.,-200.)),ar=((70.,-262.),(60.,-200.)),vl=0),5,'soft')],MS*1.15)
        if HALT<=T<64:                                           # everybody's got hold of it
            U=T-HALT
            def go(c):
                sh=ruckeln(U,0,s=16.);z=5*sin(T*1.9)*(U>6);luft(c,t,2.,900);c.translate(*sh);k=lerp(1.25,1.,EASE['pop'](lin(0,4,U)));c.translate(960,560);c.scale(k*(1+.002*U),k*(1+.002*U));c.translate(-960,-560)
                fangarm(c,[(-120,700),(120,640),(330,520),(470,420),(520,330)],(80,72,56,36,14),1,6.,MR,-1);baby(c,330,470+4*sin(t*.12),1.15,dict(lid=(1.,1.),mu='o',J=.5,schlaf=1,arme='zu',ti=.06*sin(t*.1)),t,rand=MR)
                moewe(c,1570+z,1015,5.2,t,'sitz',-1,lid=-.3,px=.7+.3*sin(U*.5),py=.35,auf=0.,voll=1.1,rand=MR)
                fangarm(c,[(1400,-160),(1350,120),(1260,340),(1214,470),(1188,560),(1150,650)],(92,80,62,46,38,30),1,6.,MR,1);fangarm(c,[(1150,650),(1160,694),(1206,700)],(30,20,8),1,6.,MR,-1)
                G=Pn(c,6.,MR,(7.,5.));G.group([(tube([(480,-280),(760,30),(980,290),(1076,462)],[150,112,86,54]),GE)],[(tube([(420,-250),(700,60),(930,320),(1044,478)],[100,72,52,28]),GED),(ell(1074,444,24,32,-.6),GEL)]);G.group([(schlauch([(450,-440),(640,-170),(800,20)],[210,190,170],7,34.,3,-1),FE_)],[(tube([(370,-400),(560,-130),(730,60)],[130,120,110]),FED)]);G.line([(932,266),(966,296)],5.,GED)
                Mi([(0,dict(ya=.7,px=.9,py=-.6,lid=(-.1,-.1),pu=.65,mu='zaehne',br_=8.,sp=((0.,-190.),(-6.,-236.),(-12.,-296.),(-14.,-330.)),hd=(-30.,-388.),ti=-.06,al=((20.,-330.),(48.,-404.)),pl='griff',wl=-.5,vl=1,ar=((66.,-320.),(84.,-400.)),pr='griff',wr=-.4,ll=((-30.,-120.),(-50.,-70.),(-60.,-30.)),lr=((30.,-120.),(40.,-66.),(20.,-30.))))],x=878.,y=1204.,sc=1.55).draw(c,U,rand=MR)
                if U>8: [Pic(c).fill(blob([(1430+j*80,410+((U*6+j*40)%110)-20,0),(1442+j*80,410+((U*6+j*40)%110)+10),(1430+j*80,410+((U*6+j*40)%110)+22),(1418+j*80,410+((U*6+j*40)%110)+10)]),'#CFF3F6',.95) for j in(0,1)]
            return board(go)
        def go(c):
            sh=ruckeln(T,HALT,s=10.);luft(c,t,2.,620);G=Pic(c);KZ(c,lerp(1.15,1.42,EASE['soft'](lin(14,26,T))),lerp(900,1010,sm(14,26,T))+sh[0],lerp(600,600,0)+sh[1]);bucht(c,t*.6,2.,0,.5);S.draw(c,T,rand=MR);M.draw(c,T,rand=MR);u=EASE['out'](lin(4,14,T));gx,gy=1240.,828.;ein=EASE['soft'](lin(20,34,T))*(T<HALT);zu=T>=HALT
            moewe(c,lerp(1900,gx,u),lerp(300,gy,u),1.25*(1+.16*ein*(0 if zu else 1)),t,'sitz' if u>=1 else 'flieg',-1 if 1 else 1,lid=.3 if T<20 else 1. if not zu else .45,zu=20<=T<HALT,px=-.2 if not zu else .3,py=0. if not zu else .3,auf=0. if T<27 else (1. if not zu else .0),voll=.6+.5*ein,ti=-16*ein if not zu else 0.,rand=MR)
            vorn_(c,t*.6,2.,0,.5);gischt(c,760,WL+16,1.2,t*.5,cl='#FFF1DC',cd='#E8B0A8')
            if T>=64: [Pn(c,3.6,None).group([(ell(p[0]+(T-64)*4,p[1]-(T-64)*2,16+(T-64)*1.6,12+(T-64)*1.2),'#FFF1DC')]) for p in((950,520),(640,470)) if T<74]
        return board(go)
    if t<158:                                                    # ping
        T=t-136;S=Mi([(0,dict(ya=.1,py=1.,lid=(.4,.4),mu='smile',al=((-60.,-262.),(-44.,-200.)),ar=((70.,-262.),(60.,-200.)))),(5,dict(ya=.1,py=1.,lid=(-.2,-.2),pu=.55,mu='zaehne',br_=9.,al=((-60.,-262.),(-44.,-200.)),ar=((70.,-262.),(60.,-200.)),ti=.04),2,'pop')],x=960.,y=1500.,sc=2.4)
        def go(c): luft(c,t,2.,900);S.draw(c,T,rand=MR);p=(1040,1500-2.4*216);a=abs(sin(T*.9)) if T>=4 else 0.;T>=4 and (Pic(c).fill(ell(p[0],p[1],170+40*a,170+40*a),'#59E6D2',.30),Pn(c,5.,None).group([(rrect(p[0]-26+3*sin(T*4),p[1]-46,54,92,10,.10),IN)],[(rrect(p[0]-19+3*sin(T*4),p[1]-37,40,74,6,.10),'#59E6D2')]),klatsch(c,p[0],p[1],T-4,110.,10,'#59E6D2',9.),klatsch(c,p[0],p[1],T-12,110.,10,'#59E6D2',9.))
        return board(go)
    if t<182: T=t-158;return board(lambda c:auge_nah(c,T//8,t,T%8))
    T=t-182                                                      # no. no no no
    if T>=34: return board(lambda c:c.clear(col(TK)))
    q=dict(lid=(1.,1.),mu='o',J=.5,schlaf=1 if T<8 else 0,arme='zu') if T<14 else dict(lid=(1.,.35),mu='zu',px=0.,arme='zu') if T<22 else dict(lid=(.0,.0),mu='zu',arme='zu') if T<28 else dict(lid=(.2,.2),mu='traurig',arme='zu',br=0,wein=0)
    def go(c):
        luft(c,t,2.,900);z=1+.004*T;c.translate(960,560);c.scale(z,z);c.translate(-960,-560);fangarm(c,[(2050,1240),(1700,1130),(1300,1060),(960,1040),(600,1060),(420,960),(440,860)],(150,140,130,120,100,60,22),1,6.,MR,-1);baby(c,960,900,3.8,q,t,rand=MR);8<=T<13 and klatsch(c,1010,870,T-8,60.,8,'#CFF3F6',7.)
        if T>=28: u=lin(28,33,T);G=Pn(c,6.,None);x,y=960,900-6*3.8;G.group([(blob([(x-50-90*u,y-20-30*u),(x,y-40-60*u),(x+50+90*u,y-20-30*u),(x+44+90*u,y+20+100*u),(x,y+30+150*u),(x-44-90*u,y+20+100*u)]),'#6A1838')],[(ell(x,y+30+140*u,30+50*u,20+30*u),'#F0687E')])
    return board(go)
SZ=[(a1,172),(a2,124),(b1,172),(b2,206),(b3,132),(c1,168),(c2,250),(c3,214),(d1,244)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    NAME='xl2'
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
