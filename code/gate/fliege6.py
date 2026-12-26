"""fliege6.py: "One fly". python3 fliege6.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/fliege6.mp4
What his tongue touches comes back with it. That's all there is to know. And he's a toad, and there's a fly"""
from ort6 import *
OUT='/home/claude/test/'
TX,TY=1090.,790.;LX6,LY6=1420.,935.
WACH=dict(lo=(.22,.22),ri=.3)
def cl_(v,a=-1.,b=1.): return max(a,min(b,v))
def blick(S,t,p,k=300.):
    """where he's looking, if he's looking at p"""
    h=S.welt(t,S.at(t)['hd']);f=S.f(t);return dict(px=cl_((p[0]-h[0])/k*f),py=cl_((p[1]-h[1])/k))
def maul(V,t,q=None):
    q=q or V.at(t);return V.welt(t,(q['hd'][0]+q['ms']*60,q['hd'][1]+12))
def renn(g,**k):
    """legs that go round"""
    f=lambda a:((.5*95*cos(a)+30,-88-26*max(0,sin(a))),(98*cos(a),-8-66*max(0,sin(a))));return {**dict(sp=((0.,-160.),(12.,-208.),(34.,-264.),(50.,-300.)),hd=(112.,-424.),nb=20.,ll=f(g+pi),lr=f(g),fl=.6*max(0,-cos(g+pi)),fr=.6*max(0,-cos(g)),al=((-20.+40*cos(g),-214.),(10.+70*cos(g),-190.-30*cos(g))),ar=((50.-40*cos(g),-214.),(90.-70*cos(g),-196.+30*cos(g))),wl=0.,wr=0.),**k}
SKI=dict(sp=((-34.,-150.),(-56.,-196.),(-70.,-256.),(-62.,-296.)),hd=(4.,-436.),nb=34.,ll=((10.,-96.),(26.,-8.)),lr=((40.,-92.),(74.,-8.)),fl=-.06,fr=-.06,ar=((40.,-262.),(150.,-258.)),pr='griff',wr=0.,al=((-150.,-270.),(-206.,-340.)),wl=-2.2,pl='offen')
HOCK=dict(sp=((-60.,-104.),(-66.,-152.),(-50.,-212.),(-32.,-248.)),hd=(40.,-380.),nb=30.,ll=((10.,-120.),(-20.,-8.)),lr=((40.,-116.),(24.,-8.)),ar=((60.,-226.),(156.,-236.)),pr='griff',wr=0.,al=((40.,-190.),(150.,-220.)),wl=0.,pl='griff')
LIEG=dict(sp=((-150.,-46.),(-96.,-54.),(-30.,-62.),(14.,-78.)),hd=(70.,-176.),nb=14.,ll=((-214.,-44.),(-300.,-40.)),lr=((-212.,-26.),(-300.,-18.)),fl=2.2,fr=2.2,ar=((80.,-40.),(160.,-60.)),pr='griff',wr=0.,al=((84.,-60.),(166.,-76.)),wl=0.,pl='griff')
def gespann(c,x,y,s,t,L=SKI,dy=300.,dx=0.,a=0.,ba=0.,tuer=1,schaf_=0,sk={},lk={},Lf=None,fuss=1,kinder=None,lw=3.4,fl_=1,**k):
    """the two of them and a door, all pulled to the right. x,y: his mouth. dy: how far down the door is"""
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);lw_=lw/max(.3,s)**.75;q=Lf(t) if Lf else {**L0,**L,**lk};w=(-690.+dx,dy);W=lambda p:(w[0]+p[0]*1.38,w[1]+p[1]*1.38);h=W(q['ar'][1])
    tuer and brett6(c,w[0]-60,w[1]-4,ba,1.12,lw_,L=470.)
    schaf_ and schaf(c,w[0]-210,w[1]+(-4 if tuer else 0),1.25,t,lw=lw_,**sk)
    flug(c,0,0,t,1.15,0.,lw_,fuss=add(h,(16,6)) if fuss else None,**{**dict(na=1.,cap=0),**k})
    c.save();c.translate(*w);c.scale(1.38,1.38);lama(c,{**q,'lw':lw_/1.38**.8},t);c.restore();kinder and kinder(c);c.restore()
def spiegel(c): c.translate(1920,0);c.scale(-1,1)
def schnee6(c,t,a=1.,n=60,x0=0,x1=1920,y1=1080,s=1.):
    G=Pic(c)
    for i in range(n): R=random.Random(i*7);v=R.uniform(4,9);x=R.uniform(x0,x1)+30*sin(t*.08+i);y=((R.uniform(0,1)*1400+t*v)%(y1+200))-100;G.fill(ell(x,y,R.uniform(4,10)*s,R.uniform(4,9)*s),TS,a)
def ring6(c,x,y,rx,ry,lw=3.4,vorn_=1):
    G=P5(c,lw);G.group([(tube([(x+rx*cos(g),y+ry*sin(g)) for g in np.linspace(0 if vorn_ else pi,pi if vorn_ else 2*pi,16)],[12]*16,False),RT)],[(tube([(x+rx*cos(g),y+ry*sin(g)+7) for g in np.linspace(0 if vorn_ else pi,pi if vorn_ else 2*pi,16)],[6]*16,False),RTD)])
def kappe(c,x,y,a=0.,s=1.,face=1,lw=3.4): c.save();c.translate(x,y);c.scale(s*face,s);c.rotate(math.degrees(a));G=P5(c,lw/s**.8);G.group([(blob([(-34,4,0),(-36,-26),(-28,-34,0),(30,-34,0),(36,-24),(34,4,0)]),UN)],[(poly([(-50,10),(-50,-50),(-14,-50),(-18,10)]),UND),(R4(-50,-8,120,12),KN)]);G.group([(blob([(8,2,0),(54,0),(66,10,0),(36,12),(6,10,0)]),HO5)]);c.restore()
def fern6(c,t,phi=0.,v=0.,ti=0.,lo=(1.,1.),px=0.,py=0.,an=0.,schr=1.,wi=(),M=0.,schnee=0.,hut=1,zug_=None,ae='',br=0.,wolken=1,vo=None):
    tag6(c,t,wo=wolken,v=.25);berg6(c,1000,832,1.,t,phi,v,ti,lo,px,py,ae,sch=14*sin(t*.09),wi=wi,an=an,M=M,br=br);vo and vo(c);pinsel(c,-900,815,2900,700,TS if schnee else WI,9);pinsel(c,-900,900,2900,700,TSD if schnee else WID,12);gleis(c,t=t);zug_ and zug_(c);vorn(c,'#E9E6DC' if schnee else '#7F8F48');huette(c,1500,960,1.,t,an=0);schranke(c,1330,990,560.,schr,.8,sg=-1)
# ================================================================== 1  noon (0-156)
def s1(t):
    if t<70:                                                     # she's got time
        FP=lambda t:(bahn(t,(-30,2300.),(0,1900.),(16,1150.),(30,985.),(46,985.),(52,1040.),(70,1560.))+(60*sin(t*.42) if t<24 or t>50 else 0),bahn(t,(-30,300.),(0,360.),(16,700.),(30,606.),(46,606.),(52,520.),(70,700.))+(70*cos(t*.5) if t<24 or t>50 else 0));s=bahn(t,(0,5.),(16,2.2),(28,1.05),(46,1.),(70,.8));sitzt=30<=t<46
        nies=bahn(t,(34,0.),(40,.9),(45,1.),(48,-.4,'snap'),(58,0.))
        def go(c):
            z=bahn(t,(0,1.),(30,1.3),(46,1.42),(70,1.5));KZ(c,z,bahn(t,(0,960.),(30,1010.),(46,1010.),(70,1260.)),bahn(t,(0,540.),(30,560.),(46,560.),(70,640.)));p=FP(t);fern6(c,t,lo=(bahn(t,(32,1.),(37,.55),(44,.62),(48,1.)),1.),px=0.,py=.6,an=max(0.,nies)*.8,br=10*max(0,nies),M=max(0.,-nies*.9));fliege(c,p[0],p[1]-(0 if not sitzt else 8),s,t,fl=not sitzt,hand=sitzt,face=-1 if t<46 else 1);not sitzt and flugbahn(c,lambda u:FP(u),t-3);46<=t<54 and [Pic(c).fill(ell(985+(t-46)*16*cos(g)*k,640+(t-46)*9*sin(g),9,7),'#F4EFDC',.8) for g,k in((.3,1.),(-.5,1.2),(.9,.8),(2.5,.7))];papier(c,.42)
        return board(go)
    T=t-70                                                       # him and him, and a top
    FP=lambda T:(bahn(T,(44,1950.),(60,1240.),(86,1130.))+90*cos(T*.36),bahn(T,(44,300.),(60,470.),(86,430.))+70*sin(T*.5))
    W1=dict(WACH,al=((-10.,-226.),(34.,-236.)),ar=((70.,-226.),(60.,-222.)),pl='griff',pr='griff',wl=0.,wr=.3,vl=1)
    S=La([(0,lambda T:dict(W1,ar=((74.+10*sin(T*1.3),-220.+8*cos(T*1.3)),(58.+16*cos(T*1.3),-226.+16*sin(T*1.3))),li=.5,cu=.2,px=.7,py=.9,ti=.12,hd=(52.,-446.))),(20,dict(WACH,sp=((0.,-160.),(-16.,-208.),(-40.,-264.),(-46.,-300.)),hd=(-20.,-440.),nb=-6.,ar=((10.,-300.),(-70.,-380.)),pr='faust',wr=-2.,al=((-90.,-230.),(-120.,-170.)),li=.6,an=.4,ll=((-30.,-86.),(-50.,-8.)),lr=((40.,-110.),(70.,-50.)),fr=-.3),5),(27,dict(WACH,sp=((0.,-150.),(24.,-194.),(62.,-238.),(84.,-268.)),hd=(150.,-380.),nb=26.,ar=((130.,-200.),(190.,-140.)),pr='offen',wr=.8,al=((-20.,-250.),(-90.,-290.)),J=.2,cu=.6,py=.9,px=.8,ll=((-40.,-86.),(-76.,-10.)),lr=((40.,-84.),(56.,-8.)),fl=.4),3,'hau'),(40,dict(WACH,cu=.9,px=.8,py=.9,al=((-62.,-250.),(-20.,-190.)),ar=((66.,-250.),(26.,-184.)),wl=.4,wr=2.7,pl='faust',pr='faust',lo=(.4,.4)),7)],x=LX6,y=LY6,sc=LS,face=-1,zwei=1)
    V=Kr([(0,dict(WACH,px=.7,py=-.1,mu=(-4.,2.,4.,2.,-4.))),(28,dict(WACH,px=.5,py=.9,lo=(.05,.05),br_=6.,mu=(-12.,3.,6.,3.,-12.)),3,'pop'),(56,dict(WACH,lo=(.0,.0),br_=8.,mu=(0.,-3.,-3.,-3.,0.)),3,'snap')],x=TX,y=TY,sc=KS)
    pt=(bahn(T,(27,1240.),(33,1262.)),bahn(T,(27,760.),(33,962.,'in')))
    def go(c):
        z=bahn(T,(0,1.42),(20,1.46),(32,1.22),(86,1.27));KZ(c,z,bahn(T,(0,1280.),(86,1210.)),bahn(T,(0,540.),(26,540.),(34,575.),(60,560.),(86,520.)));platz(c,t,pap=0);fp=FP(T);fi(c,V,T,z,**(blick(V,T,fp) if T>=56 else {}));dreht=T>=27;fi(c,S,T,z,vor=(lambda G,q,o:(top6(G.c,q['al'][1][0]+16,q['al'][1][1]+70,.62,T,0,min(1.,.3+T/18.),lw=3.),G.line([(q['al'][1][0]+40,q['al'][1][1]+20),q['ar'][1]],3.4,'#E58E92',(1,1),sm=False))) if T<27 else (lambda G,q,o:G.line([q['ar'][1],add(q['ar'][1],(20,50)),add(q['ar'][1],(0,90+6*sin(T)))],3.4,'#E58E92',(1,.6))))
        if dreht: w=1.2*math.exp(-(T-33)*.1) if T>33 else 0;G=P5(c,3.);T>=33 and G.fill(ell(pt[0],pt[1]+2,60,9),TI,.22);top6(c,pt[0]+10*sin(T*.21),pt[1],.86,T,1.,a=.10*sin(T*.7)*(.5+w))
        if T>=44: fliege(c,*fp,1.15,T,face=-1 if cos(T*.36+pi/2)<0 else 1);flugbahn(c,FP,T)
        papier(c,.42)
    return board(go)
# ================================================================== 2  he can't not (0-196)
def treffer(n,T):
    """one of those. out, stuck, back, bang. flat colour, same toad"""
    sg,bg,cd={'uhr':(-1,'#5A8C8A','#4C7B78'),'rad':(1,'#A8604A','#93523F'),'tafel':(-1,'#C99A44','#B28638')}[n];da=T>=9
    P={'uhr':dict(M=1.05,lo=(-.1,-.1),ae='leer',br_=14.,mu=(0.,)*5),'rad':dict(M=.3,mb=.4,lo=(-.1,-.1),ae='leer',br_=14.,sq=.88),'tafel':dict(ae='press',za=1.,sq=.86,an=.6)}[n]
    V=Kr([(0,dict(M=.55,mb=.62,ms=.3*sg,lo=(.1,.1),px=.9*sg,an=.3)),(6,dict(M=.7,mb=.7,ms=.2*sg,lo=(-.1,-.1),px=.9*sg,br_=8.),2),(8,P,2,'hau')],x=960.,y=985.,sc=2.25,zwei=1);m=maul(V,min(T,6))
    def ding(c,x,y,s):
        if n=='uhr': uhr5(c,x,y,82*s,12.03)
        elif n=='rad': c.save();c.translate(x,y);c.scale(s,s);G=P5(c,3.4);G.group([(tube([polar((0,0),k*pi/12,62) for k in range(25)],[8]*25,False),RT)]);[G.group([(tube([(0,0),polar((0,0),k*pi/2+T,60)],[5,5],False),'#59635F')],lw=2.8) for k in range(4)];c.restore()
        else: tafel6(c,x,y,s)
    def go(c):
        k=0 if T<9 else max(0,1-(T-9)/6.);flach(c,bg,cd,T);c.translate(16*k*sin(T*2.9),12*k*cos(T*2.3)+(90 if n!='rad' and da else 0));ex=960+sg*1200
        if n=='rad' and da: c.save();c.translate(960,985);c.scale(2.25,2.25);ring6(c,0,-74,168,40,2.6,0);c.restore()
        vor=(lambda G,q,o:uhr5(G.c,0,-212,84,12.03,2.4)) if n=='uhr' and da else (lambda G,q,o:ring6(G.c,0,-74,168,40,2.6)) if n=='rad' and da else (lambda G,q,o:(G.c.save(),G.c.translate(6,-206),G.c.rotate(-11+4*sin(T*2.)*k),tafel6(G.c,0,0,1.05,3.),G.c.restore())) if n=='tafel' and da else None
        fi(c,V,T,1.,vor=vor)
        if T<9:
            u=bahn(T,(0,.15),(2,1.),(5,1.),(8,.12,'in'));e=(lerp(m[0],ex,u),lerp(m[1],260,u));zunge(c,[m,lin2(m,e,.5),e],70,44,2.2 if T>=5 or T<3 else 0,atan2(e[1]-m[1],e[0]-m[0]));T>=5 and ding(c,e[0]+sg*60,e[1],2.4)
        9<=T<16 and striche5(c,960,560,T-9,560,11,'#FBF3DC',14.)
    return board(go)
def s2(t):
    if t<106:
        SPL=50;fx=bahn(t,(0,1130.),(12,1452.),(SPL,1452.),(SPL+5,1300.),(106,900.))+(60*sin(t*.5) if t<10 or t>SPL+2 else 0);fy=bahn(t,(0,430.),(12,190.),(SPL,190.),(SPL+5,60.),(106,240.))+(50*cos(t*.6) if t<10 or t>SPL+2 else 0);sitzt=12<=t<SPL
        S=La([(0,dict(WACH,cu=.8,px=.8,py=.9,lo=(.4,.4))),(16,dict(WACH,px=.6,py=-1.,cu=0.),3,'snap'),(30,dict(WACH,px=.9,py=.5,cu=-.5,an=.5,ar=((90.,-300.),(110.,-370.)),pr='zeig',wr=-pi/2),4,'pop'),(SPL+1,dict(ae='leer',lo=(-.2,-.2),br_=14.,ohr=-1.,hd=(120.,-430.),ti=.3,nb=4.,sp=((0.,-168.),(16.,-214.),(50.,-268.),(72.,-300.)),al=((-90.,-270.),(-150.,-250.)),pl='offen',wl=pi,J=.6,schuett=1.5),2,'snap'),(SPL+7,dict(ae='leer',lo=(-.2,-.2),br_=16.,ohr=.6,hd=(-10.,-462.),ti=-.2,nb=-14.,J=.35),3,'hau'),(SPL+16,dict(WACH,lo=(.1,.1),px=.9,py=.7,cu=-.8),4),(82,dict(ae='press',za=.6,ti=-.05,hd=(36.,-450.)),2,'hau'),(88,dict(WACH,lo=(.5,.5),an=.4,cu=-1.,px=.9,py=.6,al=((-96.,-232.),(-40.,-176.)),ar=((104.,-232.),(46.,-176.)),wl=0.,wr=pi,pl='faust',pr='faust'),4)],x=LX6,y=LY6,sc=LS,face=-1,zwei=1)
        V=Kr([(0,dict(WACH,lo=(.0,.0),br_=8.)),(16,lambda T:dict(ae='',lo=(-.1,-.1),pu=1.5,br_=12.,mu=(4*sin(T*1.9),6*sin(T*2.2),6*sin(T*1.7+1),6*sin(T*2.4),4*sin(T*2.)))),(28,lambda T:dict(HM,lo=(-.05,-.05),pu=1.4,an=-.4,backe=.6+.3*sin(T*1.9),sq=1.03)),(40,lambda T:dict(HM,lo=(.1,.1),an=.7,pu=1.4,backe=1.6+.3*sin(T*2.3),sq=.94,al=((-150.,-120.),(-60.,-60.)),ar=((150.,-120.),(60.,-60.)))),(46,dict(M=.0,sq=.80,lo=(.1,.1),pu=1.4,an=.8,backe=2.),4),(SPL,dict(M=.55,mb=.42,ms=.4,sq=1.12,lo=(-.1,-.1),an=.5,al=((-170.,-90.),(-200.,-40.)),ar=((170.,-90.),(200.,-40.))),1),(SPL+7,dict(M=.42,mb=.45,ms=.1,sq=.92,lo=(-.1,-.1),ae='leer',br_=10.),2,'hau'),(SPL+14,dict(M=.36,mb=.45,lo=(.1,.1),px=.1,pu=1.),3),(SPL+20,dict(M=.36,mb=.45,lo=(.3,.3),px=.9,py=-.4,an=-.5),3),(77,dict(M=.36,mb=.45,backe=2.4,lo=(.5,.5),an=.4,sq=.9),4),(81,dict(M=.5,mb=.25,ms=.5,sq=1.1,lo=(.9,.9)),1),(86,dict(WACH,mu=(-18.,4.,10.,4.,-18.),lo=(.45,.45),px=.7,py=-.4,an=-.4),4)],x=TX,y=TY,sc=KS,zwei=1)
        cap=0. if SPL+2<=t<84 else 1.;z=bahn(t,(0,1.27),(24,1.30),(44,1.36),(SPL,1.24,'snap'),(106,1.34));sh=6*math.exp(-(t-SPL-2)*.3) if t>=SPL+2 else 0
        def go(c):
            KZ(c,z,bahn(t,(0,1210.),(44,1230.),(SPL,1240.),(106,1250.))+sh*sin(t*2.8),bahn(t,(0,440.),(12,404.),(44,402.),(SPL,420.),(106,430.))+sh*cos(t*2.5));platz(c,t+156,pap=0);h=S.at(t)['hd'];hw=S.welt(t,(h[0]+4,h[1]-118));fi(c,S,t,z,muetze=cap)
            sitzt and fliege(c,hw[0]+6,hw[1]-62,1.15,t,fl=0,hand=t>26,face=-1);m=maul(V,t);kp=None
            if SPL<=t<SPL+8:
                u=(.5,1.,1.,1.,.72,.40,.16,.0)[t-SPL];k_=(lambda q:(q[0],q[1]))(S.welt(t,(h[0]+4,h[1]-132)));e=lin2(m,k_ if t<SPL+4 else (1500.,250.),u)
            fi(c,V,t,z,**(blick(V,t,(fx,fy)) if t<28 or 40<=t<SPL else {}),vor=(lambda G,q,o:kappe(G.c,6,-84,.16*sin(t*.9),1.2,1,2.8)) if SPL+8<=t<81 else None)
            if SPL<=t<SPL+8: bg=(m[0]+.5*(e[0]-m[0]),m[1]+.5*(e[1]-m[1])-40);zunge(c,[m,bg,e],32,22,1.05,atan2(e[1]-bg[1],e[0]-bg[0]));t>=SPL+3 and kappe(c,e[0]+20,e[1]+40,.3+.2*(t-SPL),1.38,-1)
            SPL+1<=t<SPL+7 and striche5(c,1500,250,t-SPL-1,110)
            if 81<=t<84: u=(t-80)/4.;kappe(c,lerp(m[0],hw[0],u),lerp(m[1],hw[1],u)-90*sin(pi*u),t*1.7,1.3,-1)
            if t<12 or t>=SPL-1: fliege(c,fx,fy,1.15,t);flugbahn(c,lambda u:(fx+(u-t)*(8 if t<12 else -9),fy+20*sin(u*.8)),t,18)
            papier(c,.42)
        return board(go)
    T=t-106
    for n,d in(('uhr',21),('rad',18),('tafel',18)):
        if T<d: return treffer(n,T)
        T-=d
    # and she's all right (0-34)
    V=Kr([(0,dict(M=1.05,lo=(-.05,-.05),px=0.,pu=.8,br_=8.,mu=(0.,)*5)),(10,dict(M=1.05,lo=(.3,.3),px=.9,py=-.2,pu=1.,an=-.6,mu=(0.,)*5),4,'pop'),(22,dict(M=1.05,lo=(.3,.3),px=.0,py=-1.,pu=1.,an=-.6,mu=(0.,)*5),4,'pop')],x=TX,y=TY,sc=KS);S=La([(0,lambda T:dict(lo=(.3,.3),an=.7,cu=-1.,px=.9,py=.4,al=((-96.,-232.),(-40.,-176.)),ar=((104.,-232.),(46.,-176.)),wl=0.,wr=pi,pl='faust',pr='faust',ti=.05)),(16,dict(lo=(.98,.98),an=.7,cu=-1.,ti=.12,hd=(50.,-446.),al=((-96.,-232.),(-40.,-176.)),ar=((104.,-232.),(46.,-176.)),wl=0.,wr=pi,pl='faust',pr='faust'),6)],x=LX6,y=LY6,sc=LS,face=-1)
    def go(c):
        z=1.3+.003*T;KZ(c,z,1200,505);platz(c,t+156,uhr=0,rad_=0,tafel_=0,pap=0);fi(c,S,T,z);c.save();c.translate(TX,TY);c.scale(KS,KS);ring6(c,0,-74,168,40,2.8,0);c.restore();wo=[0]
        def vor(G,q,o): uhr5(G.c,0,-212,84,12.03+T*.0007,2.6);ring6(G.c,0,-74,168,40,2.8);G.c.save();G.c.translate(6,-440);G.c.rotate(-9);tafel6(G.c,0,0,.95,3.);G.c.restore()
        fi(c,V,T,z,vor=vor);fliege(c,TX+30,TY-446*KS-104,1.2,T,fl=0,hand=1,face=1 if T<18 else -1,cu=1.);papier(c,.42)
    return board(go)
# ================================================================== 3  the string (0-160)
def wickel(c,k,t,schl=1,x=0.,y=-96.,b=136.,zerr=0.):
    """k: how many times round his mouth. it's the string from the top"""
    G=P5(c,2.6);n=int(k);z=[G.group([(tube([(x-b-4,y-18+i*13),(x,y-4+i*13+zerr*(i%2*2-1)),(x+b+4,y-20+i*13)],[4.4]*3),'#E58E92')]) for i in range(n)]
    if schl: w=.15*sin(t*1.1);[G.group([(blob([(x+4,y+10,0),(x+sg*22,y-22),(x+sg*56,y-30+10*w),(x+sg*60,y+4),(x+sg*26,y+12)]),'#E58E92')],[(blob([(x+4,y+10,0),(x+sg*34,y-6),(x+sg*70,y+0),(x+sg*50,y+20)]),'#C46E78')]) for sg in(-1,1)];[G.group([(tube([(x,y+10),(x+sg*16,y+40),(x+sg*30,y+64+6*w)],[4.4,4,3.4]),'#E58E92')]) for sg in(-1,1)];G.group([(ell(x+1,y+8,12,10),'#C46E78')])
def s3(t):
    if t<56:                                                     # round and round
        V=Kr([(0,dict(lo=(.1,.1),mu=(0.,-3.,-4.,-3.,0.),br_=6.)),(6,lambda T:dict(ae='',lo=(.0,.0),px=sin(T*.62),mu=(6.,0.,-2.,0.,6.),sq=1.,ti=.06*sin(T*.62))),(33,dict(ae='press',an=.7,backe=2.6,sq=.82),3,'hau'),(43,dict(lo=(.35,.35),backe=1.9,an=-.6,px=-.6,py=-.6),4,'pop')],x=960.,y=900.,sc=1.75,zwei=1);g=(t-4)*.5-pi/2
        def lama_(c,vorn_):
            if t<4 or t>=34: return
            s=1.5+.22*sin(g+pi/2) if 0 else 1.62-.25*cos(g+pi/2);x=960+560*sin(g+pi/2);v=cos(g+pi/2)
            hinten=v>0
            if hinten==bool(vorn_): return
            c.save();c.translate(x,1040-60*v);c.scale(s*(1 if v>0 else -1),s);h=lama(c,{**L0,**renn(t*1.25),'lo':(.2,.2),'an':.6,'li':.7,'lw':2.5,'ar':((90.,-250.),(130.,-240.)),'pr':'griff'},t);c.restore()
        S=La([(0,dict(lo=(.2,.2),an=.7,px=.6,py=.9)),(34,dict(ae='press',za=.8,an=.7,sp=((-60.,-150.),(-100.,-186.),(-150.,-226.),(-174.,-250.)),hd=(-190.,-396.),nb=-20.,ti=-.25,ll=((-60.,-80.),(-70.,-8.)),lr=((30.,-150.),(110.,-120.)),fr=-1.2,ar=((-60.,-226.),(30.,-206.)),al=((-70.,-210.),(24.,-190.)),pr='faust',pl='faust',wl=0.,wr=0.,vl=1),2,'hau'),(44,dict(lo=(.5,.5),cu=.9,px=.9,py=.5,al=((-40.,-250.),(30.,-240.+10*0)),ar=((90.,-250.),(40.,-214.)),pl='flach',pr='flach',wl=1.2,wr=-1.9,vl=1),4,'pop')],x=lambda T:bahn(T,(34,560.),(43,560.),(48,470.)),y=1040.,sc=1.62,zwei=1)
        def go(c):
            flach(c,'#C98F6E','#B87E5E',t);G=P5(c,3.4);n=max(0,min(4,int((t-4)/30.*4.4)));lama_(c,0);fi(c,V,t,1.,vor=(lambda G_,q,o:wickel(G_.c,n if t<34 else 4,t,schl=t>=40)) if n else None)
            if 4<=t<34: x=960+560*sin(g+pi/2);v=cos(g+pi/2);fx_=(x+(200 if v>0 else -200),650-90*v);(v<=0) and G.group([(tube([(960+(-240 if sin(g+pi/2)<0 else 240),740),lin2((960,740),fx_,.8),fx_],[5,5,5]),'#E58E92')],lw=2.8)
            lama_(c,1)
            if t>=34: h=S.at(t);t<41 and G.group([(tube([S.welt(t,h['ar'][1]),(720,742)],[5,5],False),'#E58E92')],lw=2.8);fi(c,S,t)
            34<=t<41 and striche5(c,960,700,t-34,520,10,TI,8.)
        return board(go)
    if t<112:                                                    # twelve o'clock
        T=t-56;xz=2000-(T-8)*96;last=xz+5400*.0+3*1070;fl=(last+430,612+4*sin(T*1.1))
        S=La([(0,dict(WACH,px=.4)),(4,dict(WACH,lo=(.45,.45),sp=((0.,-168.),(-6.,-218.),(-6.,-280.),(4.,-322.)),hd=(34.,-470.),nb=8.,ar=((96.,-300.),(58.,-466.)),pr='flach',wr=-2.5,al=((-62.,-250.),(-46.,-172.)),ti=-.05,cu=.2),4,'pop')],x=1560.,y=LY6,sc=LS,face=-1)
        V=Kr([(0,lambda T:dict(lo=(.35,.35),backe=1.5,an=-.4,px=-.9,py=.6,al=((-150.,-60.+16*sin(T*.9)),(-196.+44*cos(T*.9),-24.+44*sin(T*.9))),pl='griff',wl=pi,ar=((110.,-60.),(-110.+0*T,-20.)) if 0 else ((140.,-70.),(130.,-20.)),ro=.04*sin(T*.9))),(14,lambda T:dict(lo=(-.05,-.05),pu=1.3,backe=1.7+.5*sin(T*2.),br_=10.,an=-.2,al=((-150.,-50.),(-190.,-50.)),pl='griff',wl=pi),3,'snap'),(34,lambda T:dict(lo=(.0,.0),pu=1.5,backe=2.4+.5*sin(T*2.4),br_=6.,an=.6,al=((-150.,-50.),(-190.,-50.)),pl='griff',wl=pi),4)],x=1010.,y=TY+100,sc=KS,zwei=1)
        def go(c):
            z=1.2;w=6*(1 if T>8 else 0);KZ(c,z,bahn(T,(0,1080.),(56,1020.)),505+3*sin(T*2.1)*(T>8));platz(c,t+352,schr=bahn(T,(0,1.),(12,0.)),rad=T*.9 if T<12 else 11.,pap=0);fi(c,S,T,z);fi(c,V,T,z,vor=lambda G,q,o:wickel(G.c,4,T,1,zerr=(5*sin(T*2.6) if T>30 else 0)),**(blick(V,T,fl,420.) if T>=14 else {}))
            [wagen(c,xz+i*1070,1165,t,1.22,900.,i0=i*3,lok=i==0) for i in range(4)];fliege(c,fl[0],1165-366*1.22-26,1.3,T,fl=0,hand=1,face=-1);G=Pic(c);T>10 and [G.line([(((i*430-T*150)%2600)-200,1080-(i%3)*30),(((i*430-T*150)%2600)+40,1080-(i%3)*30)],5.,WS,(1,.1),.6,sm=False) for i in range(6)];papier(c,.42)
        return board(go)
    T=t-112                                                      # ping
    if T<22:
        V=Kr([(0,lambda T:dict(lo=(-.05,-.05),pu=1.6,px=-.9,an=.5,backe=2.6+.6*sin(T*2.6),sq=1.-.012*T,br_=4.)),(13,dict(M=.0,sq=.8,backe=3.,ae='press',an=.8),2),(16,dict(M=.62,mb=.6,ms=-.45,sq=1.14,lo=(-.1,-.1),an=.5,px=-.9),1)],x=1120.,y=960.,sc=2.35,zwei=1)
        def go(c):
            flach(c,'#7FA88E','#6F977E',T);c.translate(5*sin(T*2.9),4*cos(T*2.4));m=maul(V,T);fi(c,V,T,1.,vor=(lambda G,q,o:wickel(G.c,4,T,1,b=136+16*(T/15.),zerr=9*sin(T*3.1))) if T<15 else None)
            if T>=15: G=P5(c,3.);[G.group([(tube([(1120+(T-14)*70*cos(a)+o_,640+(T-14)*60*sin(a)+6*(T-14)**1.5),(1120+(T-14)*70*cos(a)+30+o_,620+(T-14)*60*sin(a)+6*(T-14)**1.5),(1120+(T-14)*70*cos(a)+66+o_,650+(T-14)*60*sin(a)+6*(T-14)**1.5)],[6,6,6]),'#E58E92')]) for a,o_ in((-.5,40),(-1.2,0),(-2.,-30),(-2.7,-60),(.2,60))]
            if T>=16: u=(.5,1.,1.,1.,1.,1.)[T-16];zunge(c,[m,(m[0]-600*u,m[1]-60*u),(m[0]-1500*u,m[1]-10)],74,50,2.4,pi)
        return board(go)
    T-=22;hit=3                                                  # that's not her. that's a train (0-26)
    def go(c):
        tag6(c,t,520,v=.25);pinsel(c,-900,520,2900,900,WI,5);pinsel(c,-900,640,2900,900,WID,8);G=P5(c,3.);G.fill(poly([(860,520),(1060,520),(1900,1140),(20,1140)]),KI);[G.group([(poly([(960-k*620,560+k*560),(960+k*620,560+k*560),(960+k*640,560+k*590+8),(960-k*640,560+k*590+8)]),HZD)],lw=1.+3*k) for i in range(7) for k in((((i+(T*.35)%1.)/7.))**2,)];[G.fill(poly([(960+sg*60,520),(960+sg*70,520),(960+sg*520,1140),(960+sg*470,1140)]),'#B9C2BC') for sg in(-1,1)]
        r=0 if T<hit else math.exp(-(T-hit)*.3);c.save();c.translate(6*sin(T*1.7),4*cos(T*2.1)+30*r);zug_hinten(c,960,930-10*r,2.35-.2*r,wackel=1.*sin(T*.8));c.restore();T<hit and fliege(c,960,380,2.6,T,fl=0,hand=1)
        if T>=hit-2: u=min(1.,(T-hit+3)/3.);e=(960+4*sin(T*2.),lerp(1300,560,u));zunge(c,[(700,1500),(860,1000),e],150,58,3.6 if T>=hit else 2.,-pi/2+.1);hit<=T<hit+7 and striche5(c,960,540,T-hit,300,12,TI,12.)
        if T>=hit: h=bahn(T,(hit,0.),(hit+3,1.),(hit+7,0.));fliege(c,1190,382-120*h,2.6,T,fl=h>.05,hand=T>hit+12,face=-1,px=.6,py=.6,lo=(.2,.2) if T<hit+12 else (.5,.5));T<hit+7 and None
        papier(c,.42)
    return board(go)
# ================================================================== 4  how long is it? (0-138)
def s4(t):
    if t<74:
        KN_=1010.;V=Kr([(0,dict(M=.4,mb=.4,ms=-.4,lo=(-.1,-.1),ae='leer',br_=12.)),(12,lambda T:dict(M=.4,mb=.4,ms=-.4,lo=(.1,.1),an=.7,px=-.9,sq=1.04,ro=.12+.05*sin(T*1.4),al=((-190.,-70.),(-170.+16*sin(T*1.4),-96.)),ar=((60.,-40.),(-120.+16*sin(T*1.4+pi),-86.)),pl='griff',pr='griff',wl=pi,wr=pi,vr=1)),(32,dict(M=.4,mb=.4,ms=-.4,lo=(.35,.35),an=-.5,px=-.9,ro=0.),4),(44,dict(M=.36,mb=.3,ms=-.5,ae='leer',lo=(-.1,-.1),br_=12.,ro=-.05),2,'snap'),(52,dict(M=.36,mb=.3,ms=-.5,lo=(.1,.1),px=.9,py=-.5,an=-.4,ro=-.08),3,'pop'),(60,dict(M=.36,mb=.3,ms=-.5,lo=(.05,.05),px=0.,py=0.,an=-.5,ro=-.12),3,'pop'),(69,dict(M=.36,mb=.3,ms=-.7,ae='press',an=.7,ro=-.3,sq=1.1),3)],x=lambda T:bahn(T,(0,KN_),(66,KN_),(74,KN_-60.,'in')),y=TY+100,sc=KS,zwei=1)
        S=La([(0,dict(lo=(-.1,-.1),ae='leer',br_=12.,J=.2,ar=((96.,-300.),(58.,-466.)),pr='flach',wr=-2.5)),(10,dict(WACH,px=.9,py=.3,cu=-.3,J=0.)),(18,dict(WACH,px=.9,py=.0,sp=((0.,-164.),(16.,-210.),(44.,-262.),(62.,-296.)),hd=(150.,-420.),nb=26.,cu=-.3,ar=((110.,-280.),(130.,-380.)),pr='flach',wr=-.6),4,'pop'),(44,dict(ae='',lo=(-.1,-.1),px=.9,br_=9.,hd=(30.,-464.),nb=6.,li=.3),2,'snap'),(52,dict(WACH,lo=(.1,.1),px=.9,py=.9,cu=-.3),3),(60,dict(WACH,lo=(.05,.05),px=-.2,py=.0,cu=-.7,an=-.5,br_=6.),3,'pop'),(68,dict(lo=(-.1,-.1),an=.4,px=.9,py=.9,sp=((0.,-130.),(40.,-160.),(90.,-190.),(116.,-206.)),hd=(190.,-300.),nb=20.,ar=((170.,-130.),(236.,-60.)),al=((150.,-120.),(220.,-40.)),pr='griff',pl='griff',wl=.4,wr=.4,ll=((-40.,-86.),(-90.,-8.)),lr=((50.,-86.),(40.,-8.)),fl=.4),4,'hau')],x=1450.,y=LY6,sc=LS,face=-1,zwei=1)
        def go(c):
            z=bahn(t,(0,1.25),(44,1.32),(60,1.42),(74,1.3));KZ(c,z,bahn(t,(0,1010.),(44,1060.),(74,1080.)),bahn(t,(0,520.),(60,545.)));platz(c,t+512,schr=0.,rad=11.,pap=0);fi(c,S,t,z);m=maul(V,t);str_=lin(38,44,t);w=lerp(30,13,sm(0,60,t));fi(c,V,t,z);Q=[(m[0]-i*70.,m[1]+(1-str_)*(26*sin(i*.9+t*1.2)*min(1,i/3.))+str_*(16*math.exp(-(t-44)*.08)*sin(t*2.8+i*.35)*sin(pi*min(1,i/22.)) if t>=44 else 0)-i*4.) for i in range(24)];zunge(c,Q,34,w,mitte=1)
            for i in range(5): u=((t*2.4*(1-str_)+i*4.5)%22.);j=int(u);f=u-j;p=lin2(Q[j],Q[j+1],f) if t<44 else (0,0);t<40 and Pic(c).fill(ell(p[0],p[1]-3,5,3.4),'#F2B6B6')
            papier(c,.42)
        return board(go)
    T=t-74;LOS=34                                                # as long as that (0-64)
    if T<LOS+3:
        zi=min(1.,T/LOS)
        def go(c):
            z=bahn(T,(0,1.18),(LOS,1.3),(LOS+3,1.1));sh=(2+5*zi);KZ(c,z,1150+sh*sin(T*2.9),555+sh*cos(T*2.5)*.7);fort=T>=LOS;platz(c,t+512,schr=0.,rad=11.,pap=0,tuer=not fort,eule_=dict(lo=(1.,1.) if T<LOS-16 else (.2,.2),px=.9),tw=max(0.,zi*1.1*(1+.12*sin(T*2.2))));v=(T-LOS+1)*560 if fort else 0
            G=P5(c,3.2);mx,my=690-30*zi-v,560;hx,hy=1690-30*zi-v,612;m_=1920
            q={**L0,'sp':((20.,-250.),(40.,-262.),(84.,-280.),(116.,-292.)),'hd':(190.,-392.+6*sin(T*2.4)),'nb':18.,'ti':.1,'ll':((-30.,-176.),(-66.+22*sin(T*1.3),-104.)),'lr':((26.,-172.),(6.+22*sin(T*1.3+2),-92.)),'fl':.5,'fr':.5,'ae':'press' if T<LOS-8 else 'leer','lo':(-.1,-.1),'za':1. if T<LOS-8 else 0.,'J':0. if T<LOS-8 else .5,'an':.7,'ohr':1.2,'br_':10. if T>=LOS-8 else 0.,'vl':1}
            ox,oy=1420.-20*zi-v,LY6-10;q['al']=((-60.,-280.),((ox-hx)/LS,(hy-oy)/LS));q['wl']=pi;q['pl']='griff';fu=(1150-24*zi-v,580);q['ar']=((160.,-262.),((ox-fu[0])/LS,(fu[1]-oy)/LS));q['wr']=0.;q['pr']='griff'
            c.save();c.translate(ox,oy);c.scale(-LS,LS);not fort and lama(c,{**q,'lw':2.8},T);c.restore()
            c.save();spiegel(c);flug(c,1920-mx,my,T,1.15,0.,3.,fuss=(1920-fu[0]+14,fu[1]),st=1.+.12*zi,ha='zu',ae='press' if T<LOS-8 else 'leer',lo=(-.1,-.1),an=.5,br_=8.) if not fort else None;c.restore()
            zunge(c,[(mx,my+2),(mx-700,my-24+10*sin(T*2.8)*(1-zi*.5)),(mx-1500,my-56)],30,lerp(14,8,zi)) if not fort else None
            if fort: [G.group([(tube([(1900-v*k_,y_),(1900-v*k_-900,y_-20)],[w_,2.]),cl)],lw=1.6) for y_,w_,cl,k_ in((560,26,KR,1.),(596,30,WE5,.9),(520,20,WO,.8),(640,26,UN,.75),(690,20,'#7F9A86',.65),(470,12,WO,.8))]
            else: [G.fill(ell(1690+20*sin(i*2.)+T*3*(i%2),330+i*70+((T*3+i*9)%40),4,4),'#FBF3DC',.8) for i in range(7) if T>12]
            papier(c,.42)
        return board(go)
    T-=LOS+3                                                     # quiet (0-27)
    def go(c):
        z=1.18;KZ(c,z,1130,545);platz(c,t+512,schr=0.,rad=11.,tuer=0,pap=0,eule_=dict(lo=(-.1,-.1) if T<16 else (.45,.45),px=.9 if T<8 else (-.9 if T<16 else .0),dreh=0.));u=min(1.,T/17.);x,y=1420+90*sin(T*.34),lerp(420,930,u**1.3);kappe(c,x,y,.35*cos(T*.34)*(T<17),1.38,-1);w=T*1.1;kappe(c,980+60*sin(T*.3+2) if T<14 else 980+60*sin(14*.3+2),min(925,lerp(560,960,min(1.,T/14.))),.3*sin(T*.4),.95,1);[Pic(c).fill(ell(900+i*120+T*(i%3-1)*6,900-min(40,T*3)*(1+.3*(i%2)),30*(1-T/40.)+4*(i%3),20*(1-T/40.)),'#EADCB8',.7*(1-T/30.)) for i in range(8)];papier(c,.42)
    return board(go)

# ================================================================== 5  and off (0-318). all of it to the right, then turned round: the train goes left
def halm(c,x,y,t,n=9,cl='#A98F48',s=1.):
    G=Pic(c)
    for i in range(n): u=((t*.11+i/n)%1.);a=pi+.3+.75*random.Random(i).random();p=polar((x,y),a,s*(30+330*u));G.line([p,polar(p,a+.8+t*.4,16*s)],4.*(1-u)+1,cl,(1,.4),sm=False)
def gischt(c,x,y,t,s=1.,n=12):
    G=P5(c,2.4);G.group([(blob([(x+60*s,y+4,0),(x-40*s,y-30*s),(x-150*s,y-90*s-14*sin(t*1.1)),(x-250*s,y-70*s),(x-330*s,y-120*s+16*sin(t*1.3),0),(x-300*s,y-30*s),(x-380*s,y+6,0)]),'#E4F1E6')],[(blob([(x+60*s,y+4,0),(x-60*s,y-12*s),(x-180*s,y-40*s),(x-300*s,y-20*s),(x-380*s,y+6,0)]),'#A9D2CE')])
    for i in range(n): u=((t*.09+i/n)%1.);a=pi+.35+.5*random.Random(i+5).random();p=polar((x-60*s,y),a,s*(60+420*u));G.fill(ell(p[0],p[1]+190*s*u*u,9*s*(1-u)+1,8*s*(1-u)+1),'#E4F1E6')
def s5(t):
    if t<50:                                                     # one sees them every time there's a lamp
        X=t*62.;lx=[((i*1150-X)%3450)-700 for i in range(3)];kegel=[poly([(x-26,150),(x+26,150),(x+330,930),(x-330,930)]) for x in lx]
        def go(c):
            spiegel(c);tunnel(c,X,t);mx,my=1290+16*sin(t*.4),540+14*sin(t*.7)
            def alle(c):
                zunge(c,[(mx,my+2),(mx+400,my-20+8*sin(t*2.)),(2100,my-70)],30,18);gespann(c,mx,my,1.,t,LIEG,dy=130.,dx=-60.,ba=3*sin(t*.9),lk=dict(lo=(-.1,-.1),br_=10.,J=.5+.2*sin(t*1.1),ohr=1.5,muetze=0.,hd=(70.,-176.+6*sin(t*.9))),lo=(-.1,-.1),px=.8,ha='rudern',br_=8.);fliege(c,1660,my-52,1.3,t,fl=0,face=-1,lo=(.45,.45))
            for k in kegel: G=Pic(c);G.clip(k,lambda:alle(c))
            # and in between there are eyes
            G=Pic(c);q=dict(L0,lo=(-.1,-.1),lu=(0.,0.),px=.8,py=0.,ae='',ri=0.,na=0.,pu=1.,an=0.,t_=t);g=P5(c,2.)
            c.save();[c.clipPath(k,skia.ClipOp.kDifference,True) for k in kegel];bl=1. if t%23<3 else -.1
            [auge5(g,mx+u,my+v,r,r,dict(q,lo=(bl,bl)),i,'#2C2A3E',3.) for i,(u,v,r) in enumerate(((-76,-120,30),(-128,-112,35)))];[auge5(g,mx-750+90+u,my+130-240+v,r,r*1.15,dict(q,lo=(-.1,-.1)),i,'#2C2A3E',3.) for i,(u,v,r) in enumerate(((58,-82,20),(10,-80,24)))];[auge5(g,1660-u*1.3,my-52-17*1.3,r,r*1.15,dict(q,lo=(.45,.45),px=-.4),i,'#7A3A34',2.) for i,(u,r) in enumerate(((33,14),(14,18)))];c.restore()
        return board(go)
    if t<122:                                                    # through a field. he gets up, and then he likes it
        T=t-50;X=T*54.;Lf=La([(0,dict(LIEG,lo=(-.1,-.1),br_=10.,J=.4,muetze=0.,ohr=1.2)),(14,lambda T:dict(HOCK,lo=(.0,.0),br_=6.,za=.7,muetze=0.,ohr=1.,an=-.4,hd=(40.+4*sin(T*1.3),-380.))),(34,lambda T:dict(HOCK,ae='press',za=.9,muetze=0.,ohr=1.4,sp=((-40.,-90.),(-40.,-130.),(-20.,-180.),(0.,-210.)),hd=(70.,-330.),nb=20.)),(44,lambda T:dict(SKI,lo=(.0,.0),br_=6.,li=.2,muetze=0.,ohr=.9,px=.9,al=((-150.,-270.+14*sin(T*.55)),(-206.+22*sin(T*.55+1),-330.+40*sin(T*.55))))),(58,lambda T:dict(SKI,lo=(.4,.4),cu=1.,muetze=0.,ohr=.8,px=.6,an=.2,hd=(4.,-440.+4*sin(T*.7))),6)],x=0.,y=0.,sc=1.,zwei=1)
        H=26;S_=44;zx=1960-(T-H+13)*76.;hop=bahn(T,(H,0.),(H+7,-150.,'pop'),(H+16,0.,'in'));sx=1960-(T-S_+15)*82.
        def go(c):
            spiegel(c);b=(6 if T<44 else 26)*sin(T*(1.3 if T<44 else .55)) if hop==0 else 0;KZ(c,bahn(T,(0,1.1),(72,.98)),bahn(T,(0,960.),(72,940.)),540);wiese(c,X,t);mx,my=1330+20*sin(T*.3),560+hop*.6+b*.4
            zf=T>=H+2;zunge(c,[(mx,my+2),(mx+330,my-30+8*sin(T*1.6)),(2300,my-110)],30,20)
            if not zf: zaun(c,1960-(T-H+13)*76.+0,850,3,1.5) if T>H-13 else None
            else: u=min(1.,(T-H-2)/5.);zaun(c,lerp(1330,mx+250,u),lerp(850,my+40,u),3,lerp(1.5,.9,u),lerp(0,-24+5*sin(T*1.1),u))
            hat=T>=S_+3;gespann(c,mx,my,1.02,t,Lf=lambda _:{a:(tuple(map(tuple,b_)) if isinstance(b_,np.ndarray) and b_.ndim==2 else tuple(b_) if isinstance(b_,np.ndarray) else b_) for a,b_ in Lf.at(T).items()},dy=250.-hop*.2,ba=-10*sin(pi*lin(H,H+16,T)) if hop else 1.5*sin(T*1.3),schaf_=hat,sk=dict(ae='leer' if T<S_+12 else '',lo=(-.1,-.1) if T<S_+12 else (.45,.45),px=.6,M=.8 if T<S_+8 else .35*max(0,sin(T*.9))),lo=(.1,.1),an=.5,ha='hin' if T<H-4 else 'zu' if T<44 else 'hin',ae='press' if H<=T<H+7 else '')
            if not hat and T>S_-14: schaf(c,1960-(T-S_+15)*88.,860,1.28,T,face=1,lo=(.35,.35),M=.3*max(0,sin(T*.9)),px=-.4)
            fliege(c,mx+470,my-82+5*sin(T*1.6),1.3,T,fl=0,face=-1,lo=(.45,.45));hop==0 and halm(c,mx-560,820,T,12)
            [Pic(c).line([(((i*510-X*1.7)%2700)-300,940+(i%3)*50),(((i*510-X*1.7)%2700)-60,940+(i%3)*50)],6.,'#E8D788',(1,.1),.7,sm=False) for i in range(6)];papier(c,.42)
        return board(go)
    if t<186:                                                    # under it
        T=t-122;tx=bahn(T,(0,640.),(64,1960.));A=lambda T:bahn(T,(0,1.45),(16,.70),(40,-.70),(54,-1.6),(64,-2.0));a=A(T);R_=bahn(T,(0,420.),(24,270.),(44,280.),(64,380.));mx,my=tx-R_*sin(a)*1.0,330+R_*cos(a);s=.44;F=6 if 0 else None;los=T>=34
        def go(c):
            spiegel(c);z=1.;KZ(c,z,bahn(T,(0,800.),(30,1120.),(64,1660.)),540);schlucht(c,t);hinten=T<16 or 27<=T<37 or 48<=T
            def die(c):
                rot_=math.degrees(-(a))+ -62;zunge(c,[(tx,306),(lerp(tx,mx,.5)-40*sin(a+pi/2),lerp(306,my,.5)+30),(mx,my)],13,13,mitte=0,lw=2.6);gespann(c,mx,my,s,t,SKI,dy=230.,a=math.degrees(A(max(0,T-3)))*.9-84,lk=dict(lo=(-.1,-.1),br_=10.,J=.7,muetze=0.,ohr=1.2),schaf_=1,sk=dict(ae='leer',lo=(-.1,-.1),M=.6),lo=(-.1,-.1),br_=8.,ha='rudern')
            hinten and die(c)
            bl_=[i for i in range(-2,11) if not(los and i==4)];[bogen(c,390+i*285,1080,1.,h=750.,w=285.) for i in bl_]
            if los: u=T-34;c.save();c.translate(lerp(390+4*285,mx-120,min(1.,u/9.)),lerp(1080,my+380,min(1.,u/9.))) if u<30 else c.save();u<30 and bogen(c,0,0,1.-.35*min(1.,u/9.),18*min(1.,u/6.)+4*sin(u),h=750.,w=285.);c.restore();G=P5(c,3.);u<9 and [G.fill(ell(1530+i*36+u*(i-3)*9,700+(i%3)*60+u*u*3,13-u*.8,11-u*.8),'#D2B496') for i in range(8)]
            G=P5(c,3.);[wagen(c,tx-20+i*318,328-8,t,.34,900.,i0=i*3,lw=7.) for i in range(4)];not hinten and die(c);papier(c,.42)
        return board(go)
    if t<276:
        T=t-186;KL=40
        if T<KL or T>=78:                                        # some people pay for this
            X=t*46.
            def go(c):
                spiegel(c);we=T-78 if T>=78 else None;KZ(c,1.,960+6*sin(T*.3),540);wasser(c,X,t);bx=2300-(T%200)*38. if T<20 else None;mx,my=1310+26*sin(T*.25),500+34*sin(T*.36);P=[(mx+i*52.,my+2-i*7.+6*sin(T*1.1+i*.4)-(0 if we is None else 120*math.exp(-((i-1-we*1.8)/1.6)**2))) for i in range(20)]
                T>=20 and boot(c,mx+330-40*0,my+150,.62,T,a=-28+6*sin(T*.9)) if T<KL or 1 else None
                if T<20: boot(c,1960-(T-4)*78.,760,1.15,T,a=3*sin(T*.3))
                gischt(c,mx-560,902,T,1.1);ein=T%44<22;gespann(c,mx,my,1.,t,SKI,dy=390.,ba=-7+6*sin(T*.36+1),lk=dict(lo=(.5,.5) if we is None else (.1,.1),cu=1.,muetze=0.,ohr=.7+.3*sin(T*.36),px=.6,py=-.2,hd=(4.+10*sin(T*.36+.6),-438.+14*sin(T*.36)),al=((-150.,-280.+20*sin(T*.36)),(-190.+34*sin(T*.36+.8),-360.+30*sin(T*.36+.3))),wl=-1.8,**(dict(ll=((-60.,-110.),(-150.,-60.)),fl=1.1) if 14<T<KL else {})),schaf_=1,sk=dict(lo=(.55,.55),M=.0,ae='froh' if T>12 else ''),lo=(.3,.3),an=-.5,px=.8,na=1.,ha='hin');zunge(c,P,30,20);[Pic(c).fill(ell(mx-560+160*k,905+k*6,90,8),'#E4F1E6',.7) for k in(0,1)]
                u=max(0.,T-10);we is None and fliege(c,mx+720-9*u,my-104-0*u+6*sin(T*1.1),1.35,T,fl=0 if (T//3)%2 or 1 else 1,face=-1,lo=(.45,.45),cu=1.);papier(c,.42)
            return board(go)
        u=T-KL;W=24                                              # she's right there (0-38)
        def go(c):
            spiegel(c);c.save();KZ(c,1.5,900,600);wasser(c,t*46.,t);c.restore();mx,my=880+(8*sin(u*2.6) if 8<u<W else 0),640.;h=math.exp(-(u-W)*.22) if u>=W else 0;s=2.1;fx=bahn(u,(0,1640.),(12,1130.),(W-1,1130.));zu=(u//3)%2 if 8<=u<W-3 else 0
            P=[(mx+i*58.,my+4-i*4.+(0 if u<W else -150*h*cos((u-W)*.9)*math.exp(-((i-4)/2.4)**2)+(-130*math.exp(-((i-3-(u-W)*1.7)/1.8)**2)))) for i in range(22)]
            flug(c,mx,my,t,s,-.04*(u>=W)*h,3.4/1.5,L=330.,op=.92 if not zu else .62,ae='press' if W<=u<W+7 else 'leer' if u>=W+7 else '',lo=(.0,.0),px=cl_((fx-mx+150)/500.),py=.5,an=.7 if u<W else -.5,br_=0. if u<W else 12.,na=1.5 if u>=W else 0.,cap=0,ha='zu' if u<W-4 else 'rudern',pu=1.2)
            zunge(c,P,58,42);u<W-1 and fliege(c,fx,my-70-(6*abs(sin(u*.9)) if u<12 else 0),2.4,u,fl=0,face=-1,hand=u>13,lo=(.45,.45),cu=1.)
            if u>=W-1: v=u-W+1;fliege(c,1130+v*22,my-120-v*34,2.4,u,fl=1,face=-1,lo=(.0,.0))
            # the long arm of the law
            if u>=9: k=bahn(u,(9,2.1),(15,1.,'pop'),(18,1.),(21,1.28,'pop'),(W,-.35,'in'),(W+5,-.1),(38,1.6));hx,hy=1000+40*k,my-60-430*k;G=P5(c,3.4);G.group([(tube([(560,-160),(720,hy-60),(hx-60,hy-20)],[44,40,36]),UN)],[(tube([(540,-140),(700,hy-34),(hx-70,hy+6)],[26,24,20]),UND)]);G.group([(tube([(hx-52,hy-60),(hx-60,hy+22)],[13,13],False),KN)]);c.save();c.translate(hx,hy);c.rotate(math.degrees(-.55*k+.15));G.group([(blob([(-20,-30,0),(210,-52),(300,-44),(330,0),(300,40),(200,34),(-20,22,0)]),HU5)],[(R4(-30,8,400,60),'#33282A'),(R4(-30,-60,60,120),'#5C4A46')]);G.group([(z_,WO) for z_ in handp((-10,-4),0.,'griff',1.9,1)]);c.restore()
            W<=u<W+7 and striche5(c,1160,my-20,u-W,200,11,TI,11.);papier(c,.42)
        return board(go)
    T=t-276                                                      # it runs along it, and there's a train at the end (0-34)
    def go(c):
        spiegel(c);X=t*50.;KZ(c,1.,960,540);wasser(c,X,t);G=P5(c,3.);pinsel(c,-900,806,2900,60,'#C9BC9C',4);G.fill(R4(-900,846,2900,26),'#8E8268');k=T*62.-420;P=[(-60+i*46.,560-(150*math.exp(-((-60+i*46.-k)/90.)**2))-i*1.2+4*sin(T+i)) for i in range(18)];xz=760.
        def hub(i): u=T-(19+i*4);return -170*sin(pi*min(1.,u/9.)) if 0<=u<9 else 0.
        [(c.save(),c.translate(0,hub(i)),c.translate(xz+i*640+300,800),c.rotate(-5*sin(2*pi*lin(19+i*4,28+i*4,T))),c.translate(-(xz+i*640+300),-800),wagen(c,xz+i*640,790,t,.70,900.,M=lambda j:0.,i0=i*3,lw=4.2),c.restore()) for i in range(3)];P=[(p[0],p[1]) for p in P if p[0]<xz-6]+[(xz+6,556+hub(0))];zunge(c,P,24,24,1.5,0.);papier(c,.42)
    return board(go)
# ================================================================== 6  round it goes (0-196)
RUNDE=34.
def s6(t):
    if t<112:                                                    # once, twice
        MX,MY,s=960.,960.,1.12;n=t/RUNDE
        def bahn_(g,h):
            """g: 0 is in front. positive runs to the left"""
            return MX-bprof(h)*s*1.13*sin(g),MY-h*s+72*cos(g),cos(g)
        gz=lambda i:(t*2*pi/RUNDE-1.2)-i*.27;hz=lambda g:max(0.,min(420.,(g+1.2)/(2*pi)*118.+24))
        lo=bahn(t,(30,1.),(36,.35,'pop'),(60,.4),(66,.05,'pop'),(112,.0));g0=gz(4);gt=g0-1.05
        def zeug(c,vorn_):
            L=[]
            for i in range(4):
                g=gz(i);x,y,k=bahn_(g,hz(g))
                if (k>=0)==vorn_: L.append((k,lambda x=x,y=y,k=k,i=i,g=g:(c.save(),c.translate(x,y),c.scale(max(.35,abs(k))*(1 if k>=0 else -1),1.),wagen(c,-150,0,t,.31*(1+.16*k),900.,i0=i*3,lw=7.,lok=i==0),c.restore())))
            x,y,k=bahn_(gt,hz(gt))
            if (k>=0)==vorn_: L.append((k+.01,lambda:(c.save(),c.translate(x,y-40),c.scale(-1 if k>=0 else 1,1),gespann(c,0,0,.34*(1+.2*k),t,SKI,dy=300.,lk=dict(lo=(-.1,-.1),br_=8.,J=.7,muetze=0.,ohr=1.4),schaf_=1,sk=dict(ae='leer',lo=(-.1,-.1),M=.5),lo=(-.1,-.1),br_=8.,ha='rudern',a=8*sin(t*.5)),c.restore())))
            [f() for _,f in sorted(L,key=lambda e:e[0])]
        def zug_(c,vorn_,von,bis):                                # the tongue where it isn't lying on anything yet
            G=[von+(bis-von)*i/24. for i in range(25)];P=[]
            for g in G:
                x,y,k=bahn_(g,hz(g))
                if (k>=0)==vorn_: P.append((x,y-34))
                elif len(P)>1: zunge(c,P,9,9,mitte=0,lw=2.6);P=[]
                else: P=[]
            len(P)>2 and zunge(c,P,9,9,mitte=0,lw=2.6)
        wi=[hz(k*2*pi)+34/s for k in range(0,4) if k*2*pi<gt+.0]
        def go(c):
            z=bahn(t,(0,1.0),(112,1.12));KZ(c,z,960,bahn(t,(0,560.),(112,590.)));tag6(c,t,v=.6);pinsel(c,-900,800,2900,900,WI,9);zeug(c,0);zug_(c,0,gt,g0);G=P5(c,3.);berg6(c,MX,MY,s,t,lo=(lo,lo),px=cl_(-1.1*sin(gz(1)+.4)) if t>36 else 0.,py=.5,an=-.5 if t>66 else .3,br=16. if t>66 else 0.,wi=wi,sch=16*sin(t*.12),lw=3.8,ti=3.5*sin(t*.37)*lin(40,100,t));pinsel(c,-900,948,2900,900,WID,12);zug_(c,1,gt,g0);zeug(c,1)
            # she's having a look at it from up here
            fliege(c,1530+40*sin(t*.2),300+40*cos(t*.27),1.5,t,face=-1,lo=(.4,.4));papier(c,.42)
        return board(go)
    T=t-112                                                      # here we are again (0-84)
    if T<44 or T>=68:
        AN=12;x_=bahn(T,(0,2700.),(AN,TX,'soft'),(84,TX));P0=dict(M=.36,mb=.3,ms=-.5,lo=(-.1,-.1),ae='leer',br_=12.)
        V=Kr([(0,P0),(AN,dict(P0,sq=.78,ae='press',an=.7,ro=-.10),2,'hau'),(AN+6,dict(P0,ae='',lo=(.35,.35),px=.3,an=-.5,br_=4.),4,'pop'),(68,dict(P0,ae='',lo=(.1,.1),px=.9,py=-.8,an=-.4)),(74,dict(P0,ae='leer',lo=(-.1,-.1),br_=12.),3)],x=lambda T:bahn(T,(0,2700.),(AN,TX,'soft')),y=TY,sc=KS,zwei=1)
        S=La([(0,dict(SKI,lo=(-.1,-.1),muetze=0.)),(AN,dict(ae='press',za=.8,muetze=0.,sp=((0.,-150.),(-20.,-190.),(-54.,-240.),(-60.,-276.)),hd=(-30.,-400.),ti=-.3,nb=-16.,al=((-80.,-280.),(-130.,-330.)),ar=((60.,-280.),(130.,-330.)),pl='offen',pr='offen',wl=-2.2,wr=-.8),2,'hau'),(AN+8,dict(WACH,muetze=0.,lo=(.3,.3),cu=-.2,ohr=.5),5,'pop'),(AN+16,dict(WACH,muetze=0.,lo=(.05,.05),px=-.9,py=-.1,cu=-.2),3,'snap'),(AN+24,dict(WACH,muetze=0.,lo=(.05,.05),px=.8,py=.95,cu=-.3,ti=.12,hd=(56.,-440.)),4),(68,dict(muetze=0.,lo=(.0,.0),px=.9,py=-.1,ti=0.,li=.3,br_=8.)),(74,dict(muetze=0.,lo=(-.2,-.2),ae='leer',J=.7,ohr=-1.,br_=16.,al=((-80.,-280.),(-120.,-350.)),ar=((90.,-290.),(120.,-370.)),pl='offen',pr='offen',wl=-2.,wr=-1.2,hd=(24.,-470.),nb=-4.),2,'snap')],x=lambda T:bahn(T,(0,3030.),(AN,LX6,'soft')),y=LY6,sc=LS,face=-1,zwei=1)
        def go(c):
            z=bahn(T,(0,1.12),(AN,1.12),(AN+4,1.18,'pop'),(84,1.24));sh=9*math.exp(-(T-AN)*.3) if T>=AN else 0;KZ(c,z,1110+sh*sin(T*2.9),548+sh*cos(T*2.5));platz(c,t+800,schr=0.,rad=11.,tuer=0,pap=0,wi=(56,122,190,258) if 1 else ())
            bx=bahn(T,(0,3000.),(AN,1500.,'soft'));top6(c,1196,962,.86,0,0,0.,a=1.25);schaf(c,1700 if T>=AN else bx+200,905,1.25,T,lo=(.4,.4),ae='leer' if T<AN+6 else '',M=.3*max(0,sin(T*.9)) if T>AN+10 else 0,face=-1);brett6(c,bx+60,948,0 if T>=AN else 3*sin(T),1.2)
            kappe(c,1500,925,-.1,1.38,-1);kappe(c,960,930,.05,.95,1);fi(c,S,T,z,lw=2.8);fi(c,V,T,z,muetze=0.);m=maul(V,T);lo_=(1-lin(AN-4,AN+8,T));zunge(c,[m,(m[0]-520,m[1]+26-90*lo_),(m[0]-1050,m[1]-46),(300,646) if 0 else (m[0]-1700,m[1]-90)][:3 if T<AN else 3]+[(-500,m[1]-90)],32,16);AN<=T<AN+7 and striche5(c,1240,880,T-AN,330,12,TI,10.)
            T<AN and [Pic(c).line([(x_+300+i*50,700+i*44),(x_+900+i*50,696+i*44)],6.,WS,(.1,1),.7,sm=False) for i in range(6)];AN<=T<AN+16 and [Pic(c).fill(ell(1330+u*(1+(T-AN)*.05),930-(T-AN)*3,(34-abs(u)*.03)*(1-(T-AN)/18.),24*(1-(T-AN)/18.)),'#EADCB8',.8) for u in range(-420,421,105)]
            papier(c,.42)
        return board(go)
    u=T-44                                                       # a top. a mountain (0-24)
    def go(c):
        if u<11: flach(c,'#D8C08A','#C7AD74');top6(c,960,940+0*u,4.3,0,0,1.,a=.0,lw=3.6);
        else: tag6(c,3);berg6(c,960,980,1.24,t,lo=(-.0,-.0),px=0.,py=.9,an=-.5,br=14.,wi=(50,108,166,224),lw=3.6);pinsel(c,-900,966,2900,900,WID,12);papier(c,.42)
    return board(go)

# ================================================================== 7  pull (0-172)
def ding6(c,n,x,y,a=0.,s=1.):
    """what he's brought back"""
    if n=='lampe': c.save();c.translate(x,y);c.rotate(a);lampe6(c,0,20,1.7*s);c.restore()
    elif n=='zaun': c.save();c.translate(x,y);c.rotate(a);zaun(c,-165*s,60*s,3,s);c.restore()
    elif n=='boot': c.save();c.translate(x,y);c.rotate(a);boot(c,0,90*s,.72*s);c.restore()
    elif n=='bogen': c.save();c.translate(x,y);c.rotate(a);bogen(c,0,260*s,1.25*s,h=430.,w=300.);c.restore()
def haube(c,x,y,w,h,t=0,bom=1,seed=3,lw=3.4):
    """somebody's nightcap. it's snow, and there's a lot of it"""
    G=P5(c,lw);R=random.Random(seed);n=6;d=min(1.,w/200.)*.8+.2;z=[(x+w*(1-2*i/n),y-8*d,0) if i%2==0 else (x+w*(1-2*i/n),y+(22+R.uniform(0,18))*d) for i in range(n+1)];P=[(x-w,y,0),(x-w*.92,y-h*.42),(x-w*.55,y-h*.82),(x-w*.05,y-h),(x+w*.5,y-h*.86),(x+w*.92,y-h*.44)]
    G.group([(blob(P+z[:-1]),TS)],[(blob([(x-w*1.2,y+60,0),(x-w*1.2,y-h*1.2,0),(x-w*.2,y-h*1.2,0),(x-w*.5,y-h*.5),(x-w*.42,y+60,0)]),TSD)]);bom and (G.group([(tube([(x+w*.10,y-h*.94),(x+w*.55,y-h*1.02),(x+w*.92,y-h*.62)],[w*.13,w*.10,w*.05]),TS)],[(tube([(x+w*.10,y-h*.88),(x+w*.55,y-h*.95),(x+w*.90,y-h*.56)],[w*.07,w*.05,w*.02]),TSD)]),G.group([(ell(x+w*.95,y-h*.52,w*.125,w*.12),TS)],[(ell(x+w*.91,y-h*.48,w*.12,w*.105),TSD)]))
def s7(t):
    if t<26:                                                     # it can't hold on any longer
        T=t
        def go(c):
            tag6(c,t,520,v=.25);pinsel(c,-900,520,2900,900,WI,5);pinsel(c,-900,640,2900,900,WID,8);G=P5(c,3.);G.fill(poly([(860,520),(1060,520),(1900,1140),(20,1140)]),KI);[G.group([(poly([(960-k*620,560+k*560),(960+k*620,560+k*560),(960+k*640,560+k*590+8),(960-k*640,560+k*590+8)]),HZD)],lw=1.+3*k) for i in range(7) for k in((i/7.)**2,)];[G.fill(poly([(960+sg*60,520),(960+sg*70,520),(960+sg*520,1140),(960+sg*470,1140)]),'#B9C2BC') for sg in(-1,1)]
            zieh=min(1.,T/17.);zug_hinten(c,960,930+14*zieh,2.35,wackel=.5*sin(T*2.6)*zieh);T>=18 and G.group([(ell(960,560,84,50),mixc(ZRD,ZU,.35))],lw=2.2)
            if T<18: zunge(c,[(700,1500),(880-40*zieh+6*sin(T*2.8),1000),(960+3*sin(T*2.7),560)],150-40*zieh,58-18*zieh,3.6-1.5*zieh**2,-pi/2+.1);[G.line([(960+u,560+v),(960+u*1.3,560+v*1.3)],4.,TI,(1,.2),sm=False) for i in range(8) for u,v in((190*cos(i*.8),130*sin(i*.8)),)] if T>=11 else None
            else: u=(T-17)/4.;u<1.2 and zunge(c,[(620,1600),(760,1300),(lerp(960,760,u),lerp(620,1400,u))],130,60,3.,-pi/2-.3);[G.fill(ell(960+(i-4)*(18+(T-18)*13),590+abs(i-4)*4+(T-18)**2*5-(T-18)*30,9,11),'#F2B6B6') for i in range(9)]
            fliege(c,1250+20*sin(T*.4),330+16*cos(T*.5),2.6,T,face=-1,px=.6,py=.7,lo=(.45,.45) if T<17 else (.1,.1));papier(c,.42)
        return board(go)
    if t<102:                                                    # a really big top
        T=t-26;MX,MY,s=940.,975.,1.05;ph=(T/76.)**2.1*2*pi*9.2;v=max(0.,(T-22)/30.);n=4-T/13.5;H_=[50,108,166,224];wi=H_[:max(0,int(math.ceil(n)))];ti=(9*sin(T*.32)*lin(24,60,T));lo=(-.05,-.05);hub=-60*lin(46,60,T)+0*10*sin(T*.5);cap=T<66
        def go(c):
            z=bahn(T,(0,1.12),(50,.95),(76,.92));sh=7*lin(20,50,T);KZ(c,z,960+sh*sin(T*2.9),560+sh*cos(T*2.5));tag6(c,t,wo=T<30);G=Pic(c)
            if T>=30: k=lin(30,56,T);[pinsel(c,960-lerp(1500,520,k)+i*0+40*sin(T*.7+i),60+i*70,960+lerp(1500,520,k)+40*sin(T*.7+i),34,'#FBF3DC',5+i,.9) for i in range(3)]      # the clouds get wound up too
            pinsel(c,-900,800,2900,900,WI,9)
            berg6(c,MX+18*sin(T*.32),MY+hub,s,t,ph,v,ti,lo,ae='drehen' if v>.05 else 'leer',br=16.,wi=wi if v<1.4 else wi,sch=30*sin(T*.32),lw=3.6,cap=cap)
            if wi: h=wi[-1];x0=MX+bprof(h)*s*.98;y0=MY-h*s+hub;zunge(c,[(x0-30,y0+10),(x0+300,y0+60+20*sin(T*2.)),(2300,y0+130)],24,24,mitte=0)
            if v>.4: [G.line([(MX+sg*(bprof(h)*s+30+20*sin(T+h)),MY-h*s+hub),(MX+sg*(bprof(h)*s+120+40*sin(T*1.7+h)),MY-h*s+hub+8)],5.,'#FBF6E6',(1,.1),.9,sm=False) for h in range(60,640,90) for sg in(-1,1)]
            if T>14: [G.fill(ell(MX+sg*(200+u*1100),MY-600*s+hub-260*u*(1-u)*2+700*u*u+40*(i%5),13*(1.2-u),12*(1.2-u)),TS) for i in range(34) for sg in((-1,1)[i%2],) for u in(((T*.055+i*.137)%1.),)]
            if not cap: u=(T-66)/10.;c.save();c.translate(lerp(MX,1900,u),lerp(MY-560*s,-60,u)-140*sin(pi*u));c.rotate(60*u);haube(c,0,0,360,280);c.restore()
            pinsel(c,-900,966,2900,900,WID,12);T>40 and [G.fill(ell(MX+(i-6)*110+20*sin(T+i),985+8*sin(T*1.3+i),60,26),'#EADCB8',.85) for i in range(13)];papier(c,.42)
        return board(go)
    T=t-102                                                      # and there it all is (0-70)
    A_=(('lampe',7,1660.,430.),('zaun',17,1330.,400.),('boot',29,1640.,380.),('bogen',44,1480.,0.));FL=60;ENDE=52
    hit=[a for _,a,_,_ in A_]
    V=Kr([(0,dict(M=.55,mb=.5,ms=-.3,lo=(.0,.0),px=-.9,an=.4))]+[k for h in hit for k in((h,dict(M=.5,mb=.42,ae='press',an=.7,sq=.78,ro=.12),1),(h+2,dict(M=.55,mb=.5,ms=-.3,lo=(-.05,-.05),px=-.9,py=.0,an=.2,br_=8.),4,'pop'))]+[(ENDE,dict(ae='press',an=.8,za=0.,sq=.8,ro=.3,mu=(10.,-6.,8.,-6.,10.),backe=2.2),1),(ENDE+5,dict(lo=(.3,.3),an=-.6,ae='drehen',mu=(4.,-6.,6.,-6.,4.)),4,'pop')],x=TX,y=TY,sc=KS,zwei=1)
    HOCHA=dict(ar=((118.,-300.),(76.,-478.)),al=((-86.,-310.),(-44.,-474.)),pr='offen',pl='offen',wr=-pi/2,wl=-pi/2,vl=1)
    lx=lambda T:bahn(T,(0,1420.),(5,1420.),(19,1660.),(29,1330.),(41,1640.),(52,1480.),(70,1480.))
    lauft=lambda T:abs(lx(T+1)-lx(T-1))>5
    S=La([(0,dict(lo=(-.1,-.1),ae='leer',J=.5,br_=12.,muetze=0.)),(5,lambda T:dict(renn(T*1.15),lo=(-.05,-.05),py=-1.,px=.2,br_=8.,J=.4+.2*sin(T*.9),ohr=.8,muetze=0.,**HOCHA) if lauft(T) else dict(lo=(-.05,-.05),py=-1.,px=.2,br_=8.,za=.6,ohr=.8,muetze=0.,**HOCHA),3),(51,dict(muetze=0.,ae='press',za=.9,an=.5,sp=((0.,-150.),(0.,-194.),(4.,-248.),(10.,-282.)),hd=(36.,-404.),nb=30.,al=((-50.,-230.),(-30.,-180.)),ar=((50.,-230.),(30.,-180.))),2,'snap'),(58,dict(muetze=0.,lo=(.1,-.1),px=.2,py=-.9,al=((-50.,-230.),(-40.,-170.)),ar=((56.,-230.),(44.,-170.)),li=.3),2)],x=lx,y=LY6,sc=LS,face=lambda T:1 if lx(T+2)>lx(T-2)+4 else -1,zwei=1)
    def go(c):
        z=bahn(T,(0,1.06),(20,.95),(52,.92),(62,1.1));sh=sum(8*math.exp(-(T-h)*.35) for h in(44+12,) if T>=h);KZ(c,z,bahn(T,(0,1160.),(52,1120.),(62,1240.))+sh*sin(T*2.9),bahn(T,(0,500.),(20,420.),(52,400.),(62,520.))+sh*cos(T*2.4));platz(c,t+870,schr=0.,rad=11.,tuer=0,pap=0,berg_=0);G=P5(c,3.);kappe(c,1560,930,-.1,1.38,-1);kappe(c,960,930,.05,.95,1);brett6(c,1500,948,0,1.2);schaf(c,1800,905,1.25,T,lo=(.45,.45),M=.35*max(0,sin(T*.9)),face=-1);schnee6(c,T,.9,40,300,2100,980)
        q=S.at(T);da=[n for n,h,_,_ in A_[:3] if T>=h+12];hx,hy=S.welt(T,(20.,-560.));fi(c,S,T,z)
        if T<56: [ding6(c,n,hx+(-1)**i*8+4*sin(T*1.2+i),hy-46-i*84,(-1)**i*5+4*sin(T*.8+i),.9) for i,n in enumerate(da)]
        else: u=T-56;[ding6(c,n,*p,a) for n,p,a in(('lampe',(1840+0*u,890),70),('zaun',(1290,900),-8),('boot',(1700+0*u,820),-16))]
        fi(c,V,T,z,muetze=0.);m=maul(V,T)
        if T<ENDE:
            zunge(c,[(-200,560+10*sin(T*2.)),(300,m[1]-60+18*sin(T*2.6)),m][::-1],32,26);[Pic(c).fill(ell(lerp(m[0],-200,w),lerp(m[1],600,w)-6,6,4),'#F2B6B6') for i in range(6) for w in(1-((T*.16+i/6.)%1.),)]
        elif T<ENDE+3: u=(T-ENDE)/3.;zunge(c,[m,(m[0]-200*(1-u),m[1]-60),(m[0]-300*(1-u)-20,m[1]-160*(1-u))],30,22,1.6,pi)
        for n,h,tx,_ in A_:
            if h-6<=T<h: u=(T-h+6)/6.;ding6(c,n,lerp(-300,m[0]-80,u),lerp(540,m[1]-20,u),-20+T*9,.9 if n!='bogen' else .9)
            elif h<=T<h+12: u=(T-h)/12.;y1=(hy-46 if n!='bogen' else LY6-325);ding6(c,n,lerp(m[0]-60,tx,u),lerp(m[1]-60,y1,u)-560*4*u*(1-u)*.5,(T-h)*30 if n!='bogen' else -360*u*1.,.9 if n!='bogen' else lerp(.9,1.,u))
            if h<=T<h+6: striche5(c,m[0]-60,m[1]-20,T-h,130,9,TI,8.)
        if T>=56: ding6(c,'bogen',1480,LY6-255,0,1.);[Pic(c).fill(ell(1480+(i-5)*66,940-(T-56)*3,30*(1-(T-56)/16.),20*(1-(T-56)/16.)),'#EADCB8',.8) for i in range(11)]
        if T>=62: v=(T-62)/8.;y=lerp(-900,420,min(1.,v*1.25)**1.6);haube(c,1240,y+560,1500,1500,bom=0);Pic(c).fill(R4(-400,-1200,3400,y+900),TS)
        papier(c,.42)
    return board(go)
# ================================================================== 8  she's still there (0-216)
def s8(t):
    if t<66:                                                     # it's facing the other way now
        T=t;ph=pi-7.4*(1-min(1.,T/42.))**2.2*1.0;v=max(0.,.9*(1-T/22.));ti=bahn(T,(0,0.),(66,0.))+11*math.exp(-T*.055)*sin(T*.34)*(T<46)
        def zug_(c): k=min(1.,T/34.);zug_hinten(c,lerp(700,975,k**.6),lerp(1180,858,k**.6),lerp(1.5,.42,k**.6),wackel=(1.2*sin(T*.9) if T<34 else 2.*math.exp(-(T-34)*.3)*sin(T*1.4)))
        def go(c):
            z=bahn(T,(0,1.),(66,1.08));KZ(c,z,1000,560);tag6(c,t,v=.25);berg6(c,1000,832,1.,t,ph,v,ti,lo=(0.,0.),ae='drehen',cap=0);pinsel(c,-900,815,2900,700,'#E6E9DC',9);pinsel(c,-900,900,2900,700,TS,12);[pinsel(c,x,860+dy,x+w,40,WI,s_,.9) for x,dy,w,s_ in((60,10,260,3),(1150,-14,200,5),(420,60,180,6))];gleis(c,t=t);T>=2 and zug_(c);vorn(c,'#E9E6DC');huette(c,1500,960,1.,t,an=0);haube(c,1505,770,250,250);schranke(c,1330,990,560.,0.,.8,sg=-1);G=P5(c,3.);G.group([(blob([(1150,1000,0),(1220,962),(1330,956),(1420,975),(1480,1000,0)]),TS)],lw=2.6)
            if 38<=T<58: [G.group([(ell(975+(i-1)*24*u,712-60*u-i*6,(10+20*u)*(1-u*.6),(9+17*u)*(1-u*.6)),'#FBF6E6')],lw=2.2) for i in range(3) for u in(lin(38+i*4,50+i*4,T),) if 0<u<1]
            T<40 and schnee6(c,T,.9*(1-T/40.),40);papier(c,.42)
        return board(go)
    if t<142:                                                    # don't
        T=t-66;SITZ=16;NX=(-132.,-430.)
        fly=lambda T:(bahn(T,(0,1900.),(SITZ,1254.),(66,1254.),(76,1000.))+(50*sin(T*.6) if T<SITZ or T>66 else 0),bahn(T,(0,200.),(SITZ,268.),(66,268.),(76,120.))+(40*cos(T*.7) if T<SITZ-2 or T>66 else 0))
        ST=dict(muetze=0.,sp=((0.,-150.),(0.,-196.),(4.,-252.),(10.,-288.)),hd=(40.,-430.),nb=26.,al=((-50.,-230.),(-40.,-170.)),ar=((56.,-230.),(44.,-170.)))
        S=La([(0,dict(ST,lo=(.4,.4),cu=-.7,px=.3)),(SITZ+2,dict(ST,ae='',lo=(.0,.0),px=.95,py=.5,li=.3,br_=8.),2,'snap'),(SITZ+12,lambda T:dict(ST,lo=(-.05,-.05),px=.95,py=.6,za=.7,an=-.5,br_=6.,hd=(40.+5*sin(T*2.2),-430.))),(48,dict(ST,lo=(.1,.1),px=.95,py=.8,cu=-.2,br_=5.),4),(56,dict(ST,lo=(.45,.45),px=.9,py=.9,cu=.7,ar=((126.,-276.),(226.,-300.)),pr='flach',wr=.4),4,'pop'),(62,lambda T:dict(ST,lo=(.45,.45),px=.9,py=.9,cu=.7,ar=((126.,-280.),(226.,-300.+20*abs(sin(T*.6)))),pr='flach',wr=.4)),(70,dict(ST,lo=(.05,.05),px=.8,py=-.8,cu=.2,ar=((126.,-276.),(226.,-300.)),pr='flach',wr=.4),3)],x=1420.,y=LY6,sc=LS,face=-1,zwei=1)
        V=Kr([(0,dict(lo=(.45,.45),mu=(8.,0.,-4.,0.,8.),px=0.,muetze=0.)),(SITZ+3,dict(lo=(-.1,-.1),pu=1.6,br_=12.,mu=(0.,-3.,-4.,-3.,0.),muetze=0.),2,'snap'),(SITZ+10,lambda T:dict(HM,muetze=0.,lo=(.0,.0),pu=1.6,an=.6,backe=1.2+.5*sin(T*2.2),sq=1.02)),(SITZ+20,lambda T:dict(HM,muetze=0.,ae='press',an=.8,backe=2.2+.6*sin(T*2.7),sq=.94,ti=.03*sin(T*2.))),(46,dict(HM,muetze=0.,lo=(1.,1.),an=-.3,backe=1.,ti=-.14,sq=.98),5),(54,dict(muetze=0.,lo=(1.,1.),an=-.4,M=.12,mb=.14,ti=-.08),4),(62,dict(muetze=0.,lo=(.5,.5),mu=(-20.,5.,11.,5.,-20.),px=-.5,an=-.4),4,'pop')],x=TX,y=TY,sc=KS,zwei=1)
        def go(c):
            z=bahn(T,(0,1.22),(20,1.26),(44,1.40),(76,1.36));KZ(c,z,bahn(T,(0,1260.),(20,1250.),(44,1230.)),bahn(T,(0,500.),(44,512.)));platz(c,t+1000,schr=0.,rad=11.,tuer=0,pap=0,berg_=0,schnee=1);G=P5(c,3.4);schaf(c,1800,905,1.25,T,lo=(.45,.45),M=.35*max(0,sin(T*.5)),face=-1)
            G.group([(blob([(500,1000,0),(620,900),(820,872),(980,896),(1300,886),(1560,860),(1800,880),(2100,930),(2100,1300,0),(500,1300,0)]),TS)],lw=3.) if 0 else None
            ding6(c,'boot',1690,800,-14);ding6(c,'zaun',760,850,9,.9)
            ding6(c,'bogen',1430,LY6-255,0,1.);haube(c,1430,LY6-255-296,214,56,bom=0,seed=9,lw=3.);T<54 and fi(c,S,T,z);fi(c,V,T,z,**(blick(V,T,fly(T)) if SITZ+3<=T<SITZ+20 else {}));vh=V.at(T);p=V.welt(T,(0,-196.*vh['sq']));haube(c,p[0],p[1]-6,46,40,bom=0,seed=5,lw=2.8);T>=54 and fi(c,S,T,z);q=S.at(T);p=S.welt(T,add(tuple(q['hd']),(-4,-104)));haube(c,p[0],p[1]+6,60,52,bom=0,seed=7,lw=2.8)
            pinsel(c,-900,948,2900,700,'#EEEFE6',44);f=fly(T);si=SITZ<=T<66;h=S.at(T)['hd'];f=S.welt(T,add(tuple(h),(100.,-56.))) if si else f;fliege(c,f[0],f[1]-24,1.2,T,fl=not si,hand=T>SITZ+8,face=1 if si else -1,lo=(.45,.45),cu=1.);not si and flugbahn(c,fly,T);papier(c,.42)
        return board(go)
    T=t-142;SP=44                                                # not even now (0-74)
    if T>=60:
        u=T-60
        def go(c):
            c.clear(col('#0B070B'));q=dict(L0,lo=(-.1,-.1),lu=(0.,0.),px=bahn(u,(0,0.),(6,0.),(8,-.9),(10,-.9),(12,.9)),py=0.,ae='',ri=0.,na=0.,pu=1.1,an=.2,t_=u);l=1. if u<3 else bahn(u,(3,1.),(5,.42),(13,.42),(14,1.));q['lo']=(l,l);g=P5(c,3.4);u>=3 and u<14 and [auge5(g,960+x,540,r,r*1.15,q,i,'#7A3A34',3.4) for i,(x,r) in enumerate(((-26,34),(34,27)))]
        return board(go)
    S=La([(0,dict(muetze=0.,lo=(.4,.4),cu=.5,px=.6,py=.6)),(20,dict(muetze=0.,lo=(.1,.1),px=-.5,py=.0,cu=.0,br_=6.),3,'snap'),(28,dict(muetze=0.,ae='leer',lo=(-.2,-.2),br_=16.,J=.8,ohr=-1.,al=((-90.,-290.),(-130.,-360.)),ar=((100.,-290.),(150.,-360.)),pl='offen',pr='offen',wl=-2.,wr=-1.),2,'snap'),(34,dict(muetze=0.,ae='press',sp=((-150.,-210.),(-100.,-226.),(-34.,-240.),(10.,-252.)),hd=(100.,-330.),nb=16.,ti=.1,J=.7,ohr=1.4,ll=((-220.,-190.),(-300.,-170.)),lr=((-210.,-230.),(-290.,-250.)),fl=2.2,fr=2.2,al=((60.,-300.),(150.,-350.)),ar=((70.,-190.),(170.,-170.)),pl='offen',pr='offen',wl=-.5,wr=.3),4,'hau')],x=lambda T:bahn(T,(0,1440.),(34,1440.),(SP+2,1180.)),y=lambda T:LY6-120*sin(pi*lin(34,56,T)),sc=LS,face=-1,zwei=1)
    V=Kr([(0,dict(muetze=0.,lo=(1.,1.),mu=(-20.,5.,11.,5.,-20.))),(14,dict(muetze=0.,lo=(.4,1.),mu=(-6.,2.,4.,2.,-6.),px=.2,py=-.3),3),(22,dict(muetze=0.,lo=(.0,.0),pu=1.2,mu=(0.,-2.,-2.,-2.,0.),px=.2,py=-.2),3,'pop'),(30,lambda T:dict(muetze=0.,lo=(-.1,-.1),pu=1.9,br_=12.,mu=(4*sin(T*1.9),6*sin(T*2.2),6*sin(T*1.7+1),6*sin(T*2.4),4*sin(T*2.)),px=.2,py=-.2),3),(38,dict(muetze=0.,sq=.8,backe=2.4,lo=(.1,.1),an=.7,pu=1.8,px=.2,py=-.2),4),(SP-1,dict(muetze=0.,sq=1.1,M=.8,mb=.7,lo=(-.1,-.1),an=.5,pu=1.8,px=.1),1),(SP+5,dict(muetze=0.,sq=1.1,M=1.3,mb=1.,lo=(-.1,-.1),an=.5,pu=1.8,px=.0,mu=(0.,)*5),4)],x=TX,y=TY,sc=KS,zwei=1)
    FX,FY=1270.,330.
    def go(c):
        zu=max(0.,(T-SP-6)/9.);z=bahn(T,(0,1.36),(30,1.42),(SP+5,1.42))*(1+8.*zu**2.4);cx=lerp(1200,TX,min(1.,zu*2.2));cy=lerp(520,TY-190,min(1.,zu*2.2));sh=8*math.exp(-(T-SP)*.3) if T>=SP else 0;KZ(c,z,cx+sh*sin(T*2.9),cy+sh*cos(T*2.4));platz(c,t+1000,schr=0.,rad=11.,tuer=0,pap=0,berg_=0,schnee=1);schaf(c,1800,905,1.25,T,lo=(.45,.45) if T<30 else (-.1,-.1),ae='' if T<34 else 'leer',face=-1);ding6(c,'boot',1690,800,-14);ding6(c,'zaun',760,850,9,.9);ding6(c,'bogen',1430,LY6-255,0,1.);haube(c,1430,LY6-255-296,214,56,bom=0,seed=9,lw=3.);pinsel(c,-900,948,2900,700,'#EEEFE6',44)
        fi(c,V,T,min(z,3.));vh=V.at(T);p=V.welt(T,(0,-196.*vh['sq']-(vh['M']*196 if vh['mb']>=.9 else 0)));haube(c,p[0],p[1]-6,46,40,bom=0,seed=5,lw=2.8);(fi(c,S,T,min(z,3.)),(lambda q,p:haube(c,p[0],p[1]+6-max(0,T-34)*16,60,52,bom=0,seed=7,lw=2.8))(S.at(T),S.welt(T,add(tuple(S.at(T)['hd']),(-4,-104)))) if T<48 else None) if T<SP+8 else None;m=maul(V,T);papier(c,.42);c.resetMatrix()
        if T<SP+1: k=bahn(T,(0,0.),(12,1.));x,y=lerp(500,FX,k)+(90*sin(T*.7)*(1-k)),lerp(-100,FY,k)+60*cos(T*.8)*(1-k);fliege(c,x,y,lerp(2.,6.4,k),T,fl=T<12,hand=T>16,face=-1,a=0 if T<12 else -.25,lo=(.45,.45),cu=1.,lw=4.5)
        if SP-1<=T<SP+14:
            G=P5(c,4.5);u=min(1.,(T-SP+2)/2.);r=360*(u if T<SP+6 else 1.);px=lambda w:(960+(w[0]-cx)*z,540+(w[1]-cy)*z);m_=px(m) if T<SP+7 else (960,640);e=(lerp(m_[0],FX-60,u),lerp(m_[1],FY+60,u))
            if T<SP+11:
                zunge(c,[m_,lin2(m_,e,.5),e],70,150*u,0,0.);T>=SP and (G.group([(blob([(e[0]+r*cos(g)*(1.12+.10*sin(g*3+1)),e[1]+r*.80*sin(g)*(1+.08*sin(g*5))) for g in np.linspace(0,2*pi,14)[:-1]]),ZU)],[(blob([(e[0]-r*1.4,e[1]+r*.30,0),(e[0],e[1]+r*.52),(e[0]+r*1.4,e[1]+r*.24,0),(e[0]+r*1.4,e[1]+r*1.3,0),(e[0]-r*1.4,e[1]+r*1.3,0)]),ZUD)]),[G.group([(ell(e[0]+r*k_*cos(a_),e[1]+r*.72*k_*sin(a_),r*.06,r*.05),'#EDA4A8')],lw=2.6) for k_,n_ in((.0,1),(.34,6),(.68,11)) for a_ in [i*2*pi/n_+k_ for i in range(n_)]])
        if zu>0: Pic(c).fill(R4(0,0,1920,1080),'#0B070B',lin(.55,1.,zu))
    return board(go)
SZ=[(s1,156),(s2,197),(s3,160),(s4,138),(s5,310),(s6,196),(s7,172),(s8,218)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    NAME='fliege6'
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
