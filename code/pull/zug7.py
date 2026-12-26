"""zug7.py: "Opposites". python3 zug7.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/zug7.mp4
Same pushes, different pulls. They can't stand each other and they can't get away from each other. There's somebody who's worse"""
from ort7 import *
OUT='/home/claude/test/'
SI=dict(hy=-134.,ll=(8,88),lr=(4,84))
def si(w,**k): return po(w,**{**SI,**k})
def hand(S,t,k='ar'): return S.welt(t,tuple(S.at(t)[k][1]))
def fix(c,S,t,P,k='ar',z=1.,**kw):
    """draw him so that this hand is just there"""
    h=hand(S,t,k);d=(P[0]-h[0],P[1]-h[1]);c.save();c.translate(*d);fi(c,S,t,z,**kw);c.restore();return d
def um(P,a,r): return (P[0]+cos(a)*r,P[1]+sin(a)*r)
def beide(c,M,a,r,t,sc,k0={},k1={},lw=3.4,z=1.,w=None,offen=0.,hell=0):
    """the two of them round one point, holding on. M: the point, a: the angle. each hangs outwards from the hands"""
    for i in(0,1):
        g=a+(0 if i==0 else pi);c.save();c.translate(*M);c.rotate(math.degrees(g));s=sc*(1. if i==0 else 1.06);q={**po(i,le=90 if 0 else 0,al=(-96+8*sin(t*.7),-92),ar=(-84,-88),ll=(100+14*sin(t*.8+i),104+20*sin(t*.8+i+.6)),lr=(80+14*sin(t*.8+i+1),86+20*sin(t*.8+i+1.6))),'wer':i,'lo':(-.05,-.05),**(k0 if i==0 else k1)};h=q['ar'][1];c.rotate(-90);c.translate(-h[0]*s,-h[1]*s+r);c.scale(s,s);kind(c,{**q,'lw':lw/s**.86},t);c.restore()
def saus(c,x,y,L,n=7,t=0,cl='#FFF3D0',h=300,w=6.):
    G=Pic(c);[G.line([(x+L*(.1*((i*7)%5)-.2),y+(i-(n-1)/2.)*h/n+6*sin(t*2+i)),(x+L*(.55+.09*((i*3)%5)),y+(i-(n-1)/2.)*h/n+6*sin(t*2+i))],w,cl,(1,.1),.85,sm=False) for i in range(n)]
def ruck(T,*L,s=14.,k=.3):
    e=[(math.exp(-(T-a)*k),T-a) for a in L if T>=a];
    if not e: return (0.,0.)
    v,d=max(e);return (s*v*sin(d*2.7),s*v*cos(d*2.3))
BA,BB=640.,1290.;BY=945.;KS7=1.12
# ================================================================== 1  a bench (0-240)
def bankbild(c,t,**h): steg(c,t,huf_=h)
def s1(t):
    if t<58:                                                     # he's not hit it all afternoon
        S=Ma([(0,si(0,le=6,kr=10,al=(130,60),ar=(80,40),cu=-.6,an=.3,lo=(.3,.3),px=.9)),(42,si(0,le=4,kr=6,al=(130,60),ar=(80,40),cu=.7,an=-.2,lo=(.45,.45),px=-.8),4,'pop')],x=BA,y=BY,sc=KS7,face=-1)
        V=Bo([(0,si(1,le=2,kr=6,ar=(40,10),al=(120,90),an=.5,cu=0.,px=.8,py=.4,li=.0)),(6,si(1,le=-16,kr=-8,ar=(110,170),al=(100,80),an=.6,px=.9,za=.4,ll=(-6,70),lr=(-10,60)),7,'soft'),(16,si(1,le=20,kr=14,ar=(-20,-10),al=(160,190),an=.5,px=.9,M=.25,cu=.6,ll=(20,110),lr=(16,104)),4,'hau'),(26,si(1,le=16,kr=10,ar=(20,-40),al=(130,60),px=.9,lo=(-.05,-.05),br_=6.,M=.15,mb=.2),5),(39,si(1,le=4,kr=24,ar=(100,84),al=(110,92),px=.4,py=.8,lo=(.45,.45),an=-.7,cu=-.9),5,'pop')],x=BB,y=BY,sc=KS7)
        def go(c):
            z=bahn(t,(0,1.),(58,1.12));KZ(c,z,bahn(t,(0,960.),(58,985.)),bahn(t,(0,540.),(58,575.)));bankbild(c,t,a=2.5*sin(t*.08));fi(c,S,t,z);fi(c,V,t,z)
            if t<18: h=hand(V,t);huf(c,h[0]+8,h[1]-14,.15,20+V.at(t)['wr']*20,ges=0)
            elif t<37: u=(t-18)/19.;p=(lerp(1395,1716,u),lerp(690,905,u)-330*4*u*(1-u));huf(c,*p,.15,t*41,ges=0)
            else:
                d=t-37;G=P5(c,2.6)
                if d<14: [G.group([(ell(1716+k*(8+d*4),880-(26-abs(k)*5)*d*.62+d*d*.9*.9,8*(1-d/15.),12*(1-d/15.)),'#D8E0BE')]) for k in(-3,-2,-1,0,1,2,3)]
                else: G.line([(1690,884),(1744,884)],3.,'#E4E6C6',(.2,.2),max(0.,1-(d-14)/8.),sm=False)
            moewe(c,300,810,.72,t,face=1,lo=(.2,.2) if t<40 else (.45,.45),px=.9 if t>20 else 0.);papier(c,.42)
        return board(go)
    if t<124:                                                    # that was good. one ought to clap
        T=t-58;K1,K2=46,55
        def clap(w,T0,T,rest):
            """hands together. nearly"""
            return rest
        FRO=dict(px=.55,py=.55,cu=.9,lo=(.02,.02),br_=5.)
        S=Ma([(0,si(0,le=4,al=(130,60),ar=(80,40),lo=(.4,.4),px=-.8)),(10,si(0,le=2,al=(130,60),ar=(80,40),**{**FRO,'px':-.7}),4,'pop'),(K1+2,si(0,le=4,al=(130,60),ar=(80,40),ae='',lo=(.35,.35),cu=.9,ms=-.6,px=-.9),3),(K2-6,si(0,le=0,vl=1,al=(150,10),ar=(20,170),px=-.4,py=.4,cu=.8,lo=(.2,.2)),4),(K2-2,si(0,le=0,vl=1,al=(128,-26),ar=(36,200),px=-.4,py=.4,cu=.8,lo=(.2,.2)),3,'in'),(K2,si(0,le=-22,kr=-20,al=(200,212),ar=(-24,-34),ae='leer',lo=(-.1,-.1),M=.5,br_=12.,zor=1.,ll=(-20,60),lr=(-26,50)),2,'hau'),(K2+7,si(0,le=8,kr=10,al=(120,70),ar=(84,50),cu=-1.,an=.7,px=-.6,lo=(.3,.3)),3)],x=BA,y=BY,sc=KS7,face=1,zwei=1)
        V=Bo([(0,si(1,le=4,kr=16,al=(110,92),ar=(100,84),lo=(.4,.4),cu=-.6)),(8,si(1,le=8,kr=6,al=(110,92),ar=(100,84),**{**FRO,'px':-.7}),4,'pop'),(26,si(1,le=8,kr=6,al=(110,92),ar=(100,84),ae='froh',cu=1.,M=.35),3,'pop'),(K1-12,si(1,le=0,vl=1,al=(168,30),ar=(12,150),**{**FRO,'px':-.5}),5,'pop'),(K1-3,si(1,le=0,vl=1,al=(150,-6),ar=(30,186),**{**FRO,'px':-.5}),4,'in'),(K1,si(1,le=24,kr=10,al=(196,206),ar=(-10,-20),ae='leer',lo=(-.1,-.1),M=.6,br_=12.,ll=(-30,50),lr=(-34,40)),2,'hau'),(K1+8,si(1,le=6,kr=12,al=(130,60),ar=(70,30),cu=-.8,an=-.5,px=0.,py=.9,lo=(.3,.3)),3)],x=BB,y=BY,sc=KS7,face=1,zwei=1)
        def go(c):
            z=bahn(T,(0,1.32),(66,1.44));s=ruck(T,K1,K2,s=9.);KZ(c,z,965+s[0],715+s[1]);bankbild(c,t);fi(c,S,T,z,ya=-.4,**({} if 0 else {}));fi(c,V,T,z,ya=-.3)
            gx,gy=968.,1000.;spr=8<=T<26;a=0;sch=0.;f=None
            if T<8: f=(gx+66,gy-168);a=0
            elif T<24: u=(T-8)/16.;f=(gx+46-6*sin(u*pi),gy-190-300*4*u*(1-u))
            else: f=None
            moewe(c,gx,gy,1.35,T,lo=(-.05,-.05) if T<26 else (1.,1.) if T<40 else (.1,.1) if T<K2+2 else (.45,.45),px=.4 if T<40 else -.1,py=-.8 if 8<=T<24 else 0.,ko=bahn(T,(6,0.),(10,.8,'pop'),(22,.8),(26,-.2,'pop'),(30,0.)),sch=1. if 22<=T<25 else .0,verb=bahn(T,(28,0.),(33,1.,'pop'),(38,1.),(42,0.,'pop')),br=bahn(T,(28,0.),(33,1.),(38,1.),(42,0.)),ae='' ,a=360*sin(pi*.5*lin(11,21,T)) if 11<=T<21 else 0);f and fisch7(c,*f,1.15,T*34 if 8<=T<24 else -8)
            for K,X,Y in((K1,BB,BY-265),(K2,BA+8,BY-330)):
                if K-9<=T<K+10: G=Pic(c);[G.line([um((X,Y),(0 if sg>0 else pi)+u*.5,18+(T-K+9)*2+r_*(1 if T<K else 5)) for u in(-1.2,-.6,0,.6,1.2)],5.*(1 if T<K else 1-(T-K)/10.),'#FFF8E2',(.2,.2),.95) for sg in(-1,1) for r_ in(12,26,40)]
            papier(c,.42)
        return board(go)
    T=t-124;HI,PO,H2=44,82,94                                    # and then there's this (0-116)
    xa=lambda T:bahn(T,(0,BA),(22,BA),(30,BA+18),(HI,868.,'in'),(PO,868.),(PO+5,BA-14,'hau'),(H2-5,BA-10),(H2,884.,'in'),(116,884.));xb=lambda T:bahn(T,(0,BB),(22,BB),(30,BB-18),(HI,1062.,'in'),(PO,1062.),(PO+5,BB+14,'hau'),(H2-5,BB+10),(H2,1046.,'in'),(116,1046.));w_=lambda T:lin(20,30,T)
    # both of them with the back hand towards the middle
    S=Ma([(0,si(0,le=6,kr=8,al=(120,100),ar=(80,50),cu=-1.,an=.7,lo=(.35,.35),px=.9)),(20,lambda T:si(0,le=6,kr=8,al=(132+6*sin(T*2.4),152+9*sin(T*2.7)),ar=(80,50),cu=-.5,an=.2,lo=(.2,.2),px=-.9)),(30,lambda T:si(0,le=22,kr=8,al=(182,180),ar=(20,-10+8*sin(T*1.7)),ae='',lo=(-.1,-.1),M=.4,br_=8.,px=-.9,ll=(-24+8*sin(T*1.9),20),lr=(-10+8*sin(T*1.9+2),34)),4,'hau'),(HI,si(0,le=-10,kr=-8,al=(186,180),ar=(30,-30),ae='press',za=.8,an=.6,zor=.6),2,'hau'),(HI+9,si(0,le=4,al=(182,180),ar=(80,50),an=.8,cu=-1.,px=-.9,lo=(.3,.3)),3,'pop'),(HI+18,lambda T:si(0,le=34,kr=8,al=(188,184),ar=(10,-10),ae='press',za=1.,an=.8,ll=(168+5*sin(T*2.3),190),lr=(150+5*sin(T*2.3+1),180),fl=1.2,fr=1.2),4,'pop'),(PO,si(0,le=40,kr=20,al=(200,210),ar=(0,-30),ae='leer',lo=(-.1,-.1),M=.7,br_=12.,ll=(0,20),lr=(-20,-10)),2,'hau'),(PO+6,si(0,le=-6,al=(150,130),ar=(70,40),cu=.8,lo=(.3,.3),px=-.9),3),(H2-4,si(0,le=20,al=(182,180),ar=(20,-10),ae='leer',lo=(-.1,-.1),M=.4,br_=10.,ll=(-20,20),lr=(-10,34)),2),(H2,si(0,le=-20,kr=-14,al=(140,100),ar=(100,80),ae='press',cu=-.6,ti=.25,kx=-40.),2,'hau'),(H2+9,si(0,le=-16,kr=-10,al=(140,100),ar=(100,80),lo=(.55,.55),cu=-1.,ti=.2,px=.9,kx=-36.),4)],x=xa,y=BY,sc=KS7,face=-1,zwei=1)
    V=Bo([(0,si(1,le=6,kr=8,al=(120,100),ar=(80,50),cu=-1.,an=.7,lo=(.35,.35),px=.9)),(20,lambda T:si(1,le=6,kr=8,al=(132+6*sin(T*2.6),152+9*sin(T*2.3)),ar=(80,50),cu=-.5,an=.2,lo=(.2,.2),px=-.9)),(30,lambda T:si(1,le=22,kr=8,al=(182,180),ar=(20,-10+8*sin(T*1.8)),ae='',lo=(-.1,-.1),M=.4,br_=8.,px=-.9,ll=(-24+8*sin(T*2.),20),lr=(-10+8*sin(T*2.+2),34)),4,'hau'),(HI,si(1,le=-10,kr=-8,al=(186,180),ar=(30,-30),ae='press',za=.8,an=.6),2,'hau'),(HI+9,si(1,le=4,al=(182,180),ar=(80,50),an=.8,cu=-1.,px=-.9,lo=(.3,.3)),3,'pop'),(HI+18,lambda T:si(1,le=34,kr=8,al=(188,184),ar=(10,-10),ae='press',za=1.,an=.8,ll=(168+5*sin(T*2.1),190),lr=(150+5*sin(T*2.1+1),180),fl=1.2,fr=1.2),4,'pop'),(PO,si(1,le=40,kr=20,al=(200,210),ar=(0,-30),ae='leer',lo=(-.1,-.1),M=.7,br_=12.,ll=(0,20),lr=(-20,-10)),2,'hau'),(PO+6,si(1,le=-6,al=(150,130),ar=(70,40),cu=.8,lo=(.3,.3),px=-.9),3),(H2-4,si(1,le=20,al=(182,180),ar=(20,-10),ae='leer',lo=(-.1,-.1),M=.4,br_=10.,ll=(-20,20),lr=(-10,34)),2),(H2,si(1,le=-18,kr=-12,al=(140,100),ar=(100,80),ae='press',cu=-.6,ti=.2,kx=-26.),2,'hau'),(H2+9,si(1,le=-14,kr=-8,al=(140,100),ar=(100,80),lo=(.55,.55),cu=-1.,ti=.16,px=.9,kx=-22.),4)],x=xb,y=BY,sc=KS7,face=1,zwei=1)
    lo=(bahn(T,(HI,1.),(HI+4,.55,'pop'),(HI+30,.6),(H2,.6),(H2+3,.1,'pop')),bahn(T,(H2,1.),(H2+3,.1,'pop')))
    def go(c):
        z=bahn(T,(0,1.2),(30,1.26),(HI,1.44,'snap'),(PO,1.5),(PO+5,1.2,'snap'),(H2,1.36,'snap'),(116,1.3));s=ruck(T,HI,PO,H2,s=11.);zt=lin(H2+4,116,T);KZ(c,z,lerp(965,880,sm(0,1,zt))+s[0]+(3*sin(T*2.9) if HI+20<T<PO else 0),bahn(T,(0,660.),(HI,705.),(PO,705.),(PO+5,650.),(H2,660.),(116,590.))+s[1]);bankbild(c,t,lo=lo,px=.6,py=.8,a=(3*sin(T*1.6)*math.exp(-(T-HI)*.08) if T>=HI else 2.*sin(t*.08)))
        a_,b_=hand(S,T,'al'),hand(V,T,'al')
        if 18<=T<HI or PO+5<=T<H2: feld(c,a_,b_,T,1,4,w=5.5,k=.5)
        if 30<=T<HI: G=Pic(c);[G.line([(x+sg*(20+i*24),BY-140+i*6),(x+sg*(60+i*34),BY-140+i*5)],4.,'#FFF3D0',(1,.1),.9,sm=False) for x,sg in((xa(T),-1),(xb(T),1)) for i in range(4)]
        if HI<=T<PO: P=((a_[0]+b_[0])/2,(a_[1]+b_[1])/2);fix(c,S,T,(P[0]-22,P[1]),'al',z);fix(c,V,T,(P[0]+22,P[1]),'al',z)
        else: fi(c,S,T,z);fi(c,V,T,z)
        for K in(HI,PO,H2): knall7(c,965,BY-(205 if K!=H2 else 330),T-K,(120,130,150)[(HI,PO,H2).index(K)],seed=K)
        papier(c,.42)
    return board(go)
# ================================================================== 2  somebody's woken up (0-196)
def s2(t):
    if t<46:
        T=t;lo=(bahn(T,(0,.1),(14,.1),(16,1.),(18,-.05,'pop')),)*2
        def go(c):
            z=bahn(T,(0,2.3),(30,2.6),(36,2.5));s=ruck(T,33,s=16.);y=bahn(T,(33,360.),(46,1200.,'in'));KZ(c,z,486+s[0]+(2.5*sin(T*2.8) if T>20 else 0),350+s[1]);himmel7(c,t,v=.25);kran7(c,-20,790,.86);G=P5(c,3.)
            if T<33: G.line([(486,110),(486,y-10)],6.,'#3E3946',(1,1),sm=False)
            else: [G.line([(486+8*sin(i),110+i*16),(486+12*sin(i+T),126+i*16)],6.,'#3E3946',(1,1),sm=False) for i in range(6)]
            huf(c,486,y,.62,3*sin(T*.5) if T<33 else (T-33)*3,T,lo=lo,px=bahn(T,(0,.6),(16,.6),(24,.8)),py=.8,za=bahn(T,(20,0.),(24,1.,'pop')),an=bahn(T,(18,0.),(22,.7,'pop')));T>=22 and T<34 and [feld(c,(486-74,y-128),(486+74,y-128),T,1,3,w=3.,k=1.4)];papier(c,.42)
        return board(go)
    if t<120:                                                    # and puts something on
        T=t-46;bau=min(1.,max(0.,(T-6)/40.));X,Y,sc=980.,900.,.92;hoch=sm(6,46,T);BR=52;M=bahn(T,(BR,0.),(BR+4,1.15,'hau'),(BR+18,1.05),(BR+22,.1))
        q=dict(ko=(20.,lerp(-150.,-850.,EASE['pop'](lin(10,44,T)) if T>10 else 0),0.),ka=-.16*lin(BR,BR+4,T)*(1-lin(BR+18,BR+24,T)),hl=(bahn(T,(BR-6,-420.),(BR,-560.,'hau')),bahn(T,(BR-6,-330.),(BR,-760.,'hau'))),el=(bahn(T,(BR-6,-330.),(BR,-380.)),bahn(T,(BR-6,-560.),(BR,-590.))),hr=(bahn(T,(BR-6,430.),(BR,580.,'hau')),bahn(T,(BR-6,-330.),(BR,-760.,'hau'))),er=(bahn(T,(BR-6,350.),(BR,400.)),bahn(T,(BR-6,-570.),(BR,-590.))))
        wd=lin(BR,BR+4,T)*(1-lin(BR+18,BR+24,T));V=dict(zor=wd,sw=tuple((p*(1+wd*.9) if 0 else (-abs(a_)*(1+wd),b_-wd*30*i)) for i,(a_,b_) in enumerate(((-30.,0.),(-62.,8.),(-92.,20.),(-120.,34.)))) if 0 else ((-34.-20*wd,0.-6*wd),(-66.-50*wd,8.-24*wd),(-98.-80*wd,20.-40*wd),(-126.-110*wd,34.-60*wd)))
        def go(c):
            z=bahn(T,(0,1.05),(46,.88),(BR,.86),(BR+5,.98,'pop'),(74,.94));s=ruck(T,6,18,28,38,BR,s=12.);w=5 if BR<=T<BR+18 else 0;KZ(c,z,960+s[0]+w*sin(T*2.9),bahn(T,(0,600.),(46,500.),(74,480.))+s[1]+w*cos(T*2.5));himmel7(c,t,v=.25,sonne=(1180,560,110));meer7(c,t);leuchtturm(c,1720,760,.7);pinsel(c,-900,720,2500,900,'#8A7D86',4);halde(c,960,900,1100*(1-.3*bau),300*(1-.75*bau),t,n=int(26*(1-bau)));kran7(c,-20,790,.86)
            if T<7: huf(c,X,lerp(-200,820,(T/6.)**2),.86,T*9,T,lo=(.1,.1),za=1.,an=.6)
            else: riese(c,X,Y,sc,T,q,bau=bau if T<46 else 1.,wz=(3 if w else 0),lo=(.1,.1) if T<46 else (.0,.0),M=M,an=.7,za=.8,px=0.,py=.5 if T<BR else 0.)
            staub7(c,X,Y,T-6,11,90.,w=130.);T>=46 and staub7(c,X,Y,T-44,9,60.);BR<=T<BR+18 and [Pic(c).line([um((X+20,Y-790),g+.02*sin(T),190+((T*46+i*70)%520)),um((X+20,Y-790),g,260+((T*46+i*70)%520))],8.,'#FFF3D0',(.3,1.),.8,sm=False) for i in range(16) for g in(i*2*pi/16,)]
            bretter(c,960,h=40);c.save();c.translate(960,1100);c.scale(.8,.8);c.translate(-960,-945);bank7(c,960,945);ko=dict(le=-10,kr=-16-8*wd,ko=-10,ti=-.3);p=lin(30,34,T)
            for w_,x,f in((0,884.,-1),(1,1046.,1)): c.save();c.translate(x,945);c.scale(KS7*f,KS7);kind(c,{**si(w_,**{**ko,'al':(150,120),'ar':(100-60*wd,80-90*wd)}),'wer':w_,'lo':(-.1,-.1),'ae':'leer' if T>20 else '','M':lerp(.12,.75,p),'mb':.4,'br_':10.,'py':-1.,'px':.2,**V,'lw':3.6},T);c.restore()
            c.restore();papier(c,.42)
        return board(go)
    T=t-120;AN=40                                                # uphill, on the flat (0-76)
    RX=lambda T:bahn(T,(0,1080.),(18,1010.),(34,880.),(AN,900.),(AN+5,980.,'hau'),(62,2700.,'in'));gz=T*1.5
    def renn7(w,g,**k): f=lambda a:(90-46*cos(a)+0,90-30*cos(a)+58*max(0,sin(a)));return po(w,**{**dict(le=34,kr=8,ll=f(g+pi),lr=f(g),al=(90+60*cos(g),30+60*cos(g)),ar=(0,-6)),**k})
    BO=dict(ae='press',za=1.,an=.7,zor=-1.)
    wx=bahn(T,(20,3000.),(AN,1130.),(AN+4,1090.),(62,2850.,'in'),(76,3600.))
    def go(c):
        z=bahn(T,(0,1.12),(AN,1.08),(76,1.02));s=ruck(T,AN,61,s=12.);KZ(c,z,970+s[0],600+s[1]);steg(c,t,bank=0,hal=0,kran=0,sx=1180);G=P5(c,3.)
        # from the left there's a pull
        lx=bahn(T,(0,-60.),(30,60.),(52,190.),(76,120.));q=dict(hr=(bahn(T,(0,560.),(AN,600.),(AN+6,520.),(AN+18,760.,'hau'),(76,720.)),bahn(T,(0,-560.),(AN,-560.),(AN+6,-900.),(AN+18,-90.,'hau'),(76,-90.))),er=(bahn(T,(0,340.),(AN+6,380.),(AN+18,470.,'hau')),bahn(T,(0,-600.),(AN+6,-760.),(AN+18,-420.,'hau'))),ko=(40.,-820.+8*sin(T*.9)),ka=.10);riese(c,lx,960,.92,T,q,lo=(.15,.15),px=.9,py=.5,an=.7,M=.5+.2*sin(T*.8),za=1.)
        for i,(n,x0,y0,v) in enumerate((('eimer',1500,860,30.),('topf',1900,700,40.),('rad',2300,800,36.),('kiste',2700,880,44.))): x=x0-T*v;x>330 and teil(c,n,x,y0-20*sin(T*.4+i),T*.4,1.)
        bank7(c,bahn(T,(0,900.),(26,330.,'in')),930-60*lin(4,26,T),-14*lin(0,26,T),1.) if T<26 else None
        wx<2600 and wagen7(c,wx,985,1.02,T,L=900.);rx=RX(T);hx=(-1,1)
        if T<AN:
            [feld(c,(rx-150-120*i,760),(330,700),T,1,4,w=6.,k=.9) for i in(1,)]
            for w_,x in((1,rx-120),(0,rx+30)): c.save();c.translate(x,945);c.scale(1.12,1.12);kind(c,{**renn7(w_,gz+w_*1.4),'wer':w_,'lw':3.4,**BO,'pr':'offen','sw':((-40.,-6.),(-86.,-8.),(-130.,-6.),(-172.,0.))},T);c.restore()
            [G.group([(ell(rx-60-((T*31+i*61)%240),940-((T*17+i*23)%60),12-i%5*2,10-i%5*2),'#E3D2AC')],lw=2.) for i in range(8)]
        else:
            u=lin(AN,AN+6,T);px,py=wx+12,790.;sx_=.0;A=(px-6,py)
            c.save();c.translate(*A);c.rotate(lerp(40,4,u)+4*sin(T*1.4))
            q0={**po(0,le=90,kr=0,ar=(0,0),al=(180,184),ll=(182+8*sin(T*1.2),180+16*sin(T*1.2)),lr=(176+8*sin(T*1.2+1),182+16*sin(T*1.2+1)),ko=-40),'wer':0,'lw':3.2,'ae':'leer','lo':(-.1,-.1),'M':.6,'br_':10.,'fl':2.4,'fr':2.4,'zor':1.};h=q0['ar'][1];c.scale(1.12,1.12);c.translate(-h[0],-h[1]);h2=q0['al'][1];c.save();c.translate(*h2);q1={**po(1,le=90,ar=(0,0),al=(180+20*sin(T*1.1),190),ll=(184+10*sin(T*1.3),180+20*sin(T*1.3)),lr=(176+10*sin(T*1.3+1),182+20*sin(T*1.3+1)),ko=-40),'wer':1,'lw':3.2,'ae':'','lo':(-.1,-.1),'M':.8,'br_':10.,'fl':2.4,'fr':2.4};h3=q1['ar'][1];c.translate(-h3[0]-16,-h3[1]);kind(c,q1,T);c.restore();kind(c,q0,T);c.restore();knall7(c,wx+4,790,T-AN,120,seed=3);T>AN+6 and saus(c,wx-1300,800,900,8,T,h=260)
        if T>=AN+18: staub7(c,lx+720*.92,960,T-AN-18,9,80.,w=110.);u=T-AN-18;[teil(c,'kiste',lx+700+(i-3)*(60+u*16),930-u*(26-abs(i-3)*4)+u*u*1.5,i+u*.3,.36) for i in range(7)] if u<16 else None
        papier(c,.42)
    return board(go)

def fahne(c,A,a,t,k0={},k1={},sc=1.12,beide_=1,lw=3.2,r1=0.):
    """hanging on by one glove. A: where it's stuck. she's red, so she's first"""
    c.save();c.translate(*A);c.rotate(a);q0={**po(0,le=90,kr=0,ar=(0,0),al=(180,184),ll=(182+8*sin(t*1.2),180+16*sin(t*1.2)),lr=(176+8*sin(t*1.2+1),182+16*sin(t*1.2+1)),ko=-40),'wer':0,'lw':lw,'lo':(-.05,-.05),'M':.4,'br_':6.,'fl':2.4,'fr':2.4,'zor':1.,**k0};h=q0['ar'][1];c.scale(sc,sc);c.translate(-h[0],-h[1]);h2=q0['al'][1]
    if beide_: c.save();c.translate(*h2);c.rotate(r1);q1={**po(1,le=90,ar=(0,0),al=(180+20*sin(t*1.1),190),ll=(184+10*sin(t*1.3),180+20*sin(t*1.3)),lr=(176+10*sin(t*1.3+1),182+20*sin(t*1.3+1)),ko=-40),'wer':1,'lw':lw,'lo':(-.05,-.05),'M':.5,'br_':8.,'fl':2.4,'fr':2.4,**k1};h3=q1['ar'][1];c.translate(-h3[0]-16,-h3[1]);kind(c,q1,t);c.restore()
    kind(c,q0,t);c.restore()
def figur(c,w,x,y,s,t,f=1,a=0.,k='',P=None,lw=3.4,**q):
    """one of them, somewhere. a: turned round the hips"""
    q={**q,'wer':w,'lw':lw/s**.86,'ro':dg(a)};c.save();c.translate(x,y);c.scale(s*f,s)
    if P: h=q[k][1];c.translate(-h[0],-h[1])
    kind(c,q,t);c.restore()
V7=64.
# ================================================================== 3  along the wharf (0-330)
def s3(t):
    X=t*V7+400
    if t<84:                                                     # like washing on a line
        T=t;bop=(18,27,36);wx=bahn(T,(0,1180.),(84,1090.))+10*sin(T*.4);A=(wx-6,792+4*sin(T*1.1));rx=bahn(T,(0,-700.),(40,-420.),(66,230.),(84,330.));hoch=sum(-26*math.exp(-(T-b)*.35)*(1 if T>=b else 0) for b in bop)
        nah=any(b<=T<b+5 for b in bop);sieh=T>=46
        def go(c):
            z=bahn(T,(0,1.12),(40,1.10),(84,1.));s=ruck(T,*bop,66,s=8.);KZ(c,z,bahn(T,(0,900.),(40,860.),(84,960.))+s[0],bahn(T,(0,610.),(84,550.))+s[1]);kai7(c,X,T);riese(c,rx,985,.95,T,roll=1.,ra=T*.42,lo=(.15,.15),za=1.,an=.7,px=.8,M=.25+.2*sin(T*.7));wagen7(c,wx,985,1.02,T,L=1300.)
            for b in bop: px_=wx-520+(b-T)*V7;G=P5(c,3.2);G.group([(R4(px_-26,820,52,170),PLD)],[(R4(px_-30,820,22,170),'#6B563E')]);G.group([(rrect(px_-34,800,68,28,6),PL)])
            fahne(c,A,4+4*sin(T*.9)+hoch*.12,T,dict(ae='press' if T<44 else '',za=.8 if T<44 else 0.,M=.0 if T<44 else .5,px=-.9 if sieh else .3),dict(ae='press' if nah else '',za=1. if nah else 0.,M=0. if nah else .5,px=-.9 if sieh else .6,lo=(-.1,-.1) if sieh else (.0,.0)),r1=hoch*1.1+6*sin(T*.7))
            for b in bop: knall7(c,wx-470,800,T-b,80,seed=b)
            [Pic(c).line([(((i*430-T*150)%2600)-200,1040-(i%3)*18),(((i*430-T*150)%2600)+90,1040-(i%3)*18)],6.,'#E9DCBE',(1,.1),.7,sm=False) for i in range(6)];papier(c,.42)
        return board(go)
    if t<176:                                                    # on the roof. and then on something else
        T=t-84;DA=760.;RX,RY,RS=300.,1060.,1.10;ra=T*.40;KL,ST=34,54;nr=ST*.40;kipp=bahn(T,(KL+8,0.),(KL+14,-9.,'hau'),(92,-7.))
        S=Ma([(0,po(0,le=30,ar=(-60,-80),al=(130,100),ll=(120,150),lr=(20,90),M=.4,zor=.8)),(10,po(0,le=-14,kr=20,hy=-120.,ar=(150,190),al=(20,-10),ll=(140,60),lr=(30,120),lo=(.1,.1),za=.6,zor=.6),4,'hau'),(20,po(0,le=-4,kr=10,hy=-160.,ar=(130,180),al=(30,0),ll=(125,70),lr=(50,110),lo=(.2,.2),an=.6,zor=.6),4,'pop'),(KL+9,po(0,le=16,kr=14,hy=-118.,ar=(150,200),al=(40,20),ll=(150,60),lr=(40,130),ae='press',za=1.,zor=1.),2,'hau'),(ST+3,po(0,le=-10,hy=-150.,ar=(170,186),al=(60,10),ll=(130,70),lr=(46,112),ae='leer',lo=(-.1,-.1),M=.6,br_=12.,zor=.8),3,'pop'),(ST+14,lambda T:po(0,le=-6+4*sin(T*.8),kr=8,hy=-140.,ar=(176,182),al=(50,0),ll=(130,64),lr=(46,116),lo=(.15,.15),an=.5,cu=-.3,zor=.7,ko=6*sin(T*.4)),4)],x=lambda T:bahn(T,(0,1000.),(10,1330.),(KL+8,1330.),(KL+16,1400.,'hau')),y=lambda T:DA-10-(260*4*lin(0,10,T)*(1-lin(0,10,T)) if T<10 else 0)+(bahn(T,(KL+8,0.),(KL+14,60.))),sc=1.12,face=1,zwei=1)
        V=Bo([(0,po(1,le=30,ar=(-60,-80),al=(130,100),ll=(120,150),lr=(20,90),M=.5)),(13,po(1,le=-10,kr=20,hy=-74.,ar=(150,190),al=(20,-10),ll=(150,60),lr=(30,120),lo=(.1,.1),za=.6),4,'hau'),(22,po(1,le=14,kr=10,ar=(60,30),al=(110,60),ll=(70,130),lr=(110,120),an=.7,cu=-.4,lo=(.2,.2)),4,'soft'),(27,po(1,le=-24,kr=-6,ar=(20,-20),al=(200,220),ll=(196,186),lr=(80,96),an=.7,za=.7,lo=(.2,.2),fl=pi),3,'hau'),(KL,po(1,le=4,kr=6,ar=(80,50),al=(110,120),cu=.8,lo=(.4,.4),px=-.8),4),(KL+9,lambda T:po(1,le=34,kr=14,hy=-70.,ar=(-20+30*sin(T*2.),-60),al=(200+30*sin(T*2.+1),240),ll=(60+40*sin(T*2.2),120),lr=(30+40*sin(T*2.2+pi),100),ae='leer',lo=(-.1,-.1),M=.8,br_=12.),2,'hau')],x=lambda T:bahn(T,(0,820.),(13,980.),(KL+8,980.),(ST,560.,'in')),y=lambda T:DA-10-(240*4*lin(0,13,T)*(1-lin(0,13,T)) if T<13 else 0)+bahn(T,(KL+8,0.),(KL+14,30.),(ST,60.)),sc=1.12,face=1,zwei=1)
        def go(c):
            z=bahn(T,(0,1.06),(ST,1.),(92,.96));s=ruck(T,10,13,KL+8,ST,s=11.);w=3*sin(T*2.7)*(T>KL+8);KZ(c,z,960+s[0]+w,560+s[1]);kai7(c,X,T);G=P5(c,3.)
            gx=max(230.,300.);riese(c,RX,RY,RS,T,roll=1.,ra=ra,lo=(.1,.1) if T<30 else (.25,.25),za=1.,an=.7,px=.8,M=.2+.9*lin(KL+2,KL+7,T)*(1-lin(KL+9,KL+13,T)))
            wagen7(c,560,1240,1.32,T,L=1500.,kipp=kipp)
            if 27<=T<KL: u=(T-27)/7.;teil(c,'kiste',lerp(890,420,u),lerp(700,560,u)-60*sin(pi*u),T,1.1)
            elif T>=KL: g=ra+2.6-KL*.40;teil(c,'kiste',RX+330*cos(g),RY-396+330*sin(g),g,1.1)
            fi(c,S,T,z)
            if T<ST: fi(c,V,T,z)
            else:
                g=ra-nr-.2;M_=(RX+330*cos(g),RY-396+330*sin(g));c.save();c.translate(*M_);c.rotate(math.degrees(g)+90);q=po(1,le=0,ar=(70+30*sin(T*1.7),60),al=(110,120),ll=(100+20*sin(T*2.),96),lr=(80+20*sin(T*2.+1),84),lo=(-.1,-.1),M=.7,mb=.6,ae='drehen' if T>ST+12 else 'leer',br_=10.);c.scale(1.12,1.12);c.translate(0,60);kind(c,{**q,'wer':1,'lw':3.2,'ro':pi*0},T);c.restore()
            [staub7(c,x_,DA-4,T-k,5,26.,w=40.) for k,x_ in((10,1330),(13,980))];27<=T<33 and knall7(c,890,690,T-27,90,seed=2);knall7(c,470,760,T-ST,120,seed=7);knall7(c,560,800,T-KL-8,170,seed=9);papier(c,.42)
        return board(go)
    if t<250:                                                    # together it's a different matter
        T=t-176;CL=16
        if T<CL:
            def go(c):
                KZ(c,1.05,960,500);kai7(c,X,T);riese(c,260,1090,1.10,T,roll=1.,ra=T*.4+1.,lo=(.1,.1),za=1.,an=.7,px=.8,py=-.4);wagen7(c,560,1290,1.32,T,L=1500.,kipp=-7)
                u=EASE['in'](lin(3,CL,T))if T>3 else 0;P1=(lerp(1390,1010,lin(0,CL,T)),lerp(700,330,1-(1-lin(0,CL,T))**2));P0=(lerp(420,960,u),lerp(330,320,u));T>=2 and feld(c,(P1[0]-70,P1[1]-60),P0,T*2,1,5,w=8.,k=1.);figur(c,0,P1[0],P1[1]+140,1.15,T,1,-10,**po(0,le=-20,ar=(186,184),al=(80,20),ll=(130,150),lr=(60,130)),an=.6,za=.7,lo=(.1,.1),zor=.9);figur(c,1,P0[0]-60,P0[1]+120,1.15,T,1,60*(1-u),**po(1,le=30,ar=(-6,0),al=(120,150),ll=(150,170),lr=(120,150)),ae='leer' if T<8 else '',lo=(-.1,-.1),M=.7,br_=10.);papier(c,.42)
            return board(go)
        u=T-CL;a=bahn(u,(0,0.),(14,14.,'soft'),(34,17.2,'lin'),(46,30.,'in'),(58,44.));zeit=14<=u<36;M_=(960+0*u,bahn(u,(0,480.),(16,500.),(46,520.),(58,1500.,'in')));sc=bahn(u,(0,1.2),(16,1.75,'pop'),(36,1.8),(46,1.3),(58,1.1))
        def go(c):
            s=ruck(u,0,s=18.);c.translate(*s);himmel7(c,X*.4,900,v=1.,sonne=(960,500,330));G=Pic(c);R_=250*sc
            for i in range(2):
                g=a+(0 if i==0 else pi);n=26 if not zeit else 15;P=[um(M_,g-j*.085-.2,R_*1.02) for j in range(n)];G.fill(tube(P,list(np.linspace(34,1,n)*sc*.6),False),R7 if i==0 else B7,.92)
            beide(c,M_,a,0,T*(1. if not zeit else .4),sc,dict(ae='leer' if u<8 else '',lo=(-.1,-.1) if u<22 else (.25,.25),M=.6 if u<20 else .35 if u>=27 else 0.,cu=1. if u>=26 else 0.,br_=8.,an=0. if u<26 else .3,zor=.8),dict(ae='leer' if u<10 else '',lo=(-.1,-.1) if u<24 else (.2,.2),M=.7 if u<22 else .5 if u>=29 else 0.,cu=1. if u>=28 else 0.,br_=8.,an=0.));knall7(c,960,480,u,260,seed=5);zeit or saus(c,960,540,-900,9,T,h=1000,w=5.);papier(c,.42)
        return board(go)
    T=t-250                                                      # now there's nowhere left to run (0-86)
    HALT,AUF=20,46;roll=1-bahn(T,(AUF,0.),(AUF+20,1.,'pop')) if T>=AUF else 1.;roll=max(0.,min(1.,roll));mx=bahn(T,(HALT,-560.),(AUF-4,560.))
    S=Ma([(0,po(0,le=-30,kr=20,hy=-120.,ar=(150,170),al=(40,30),ll=(170,60),lr=(30,150),lo=(.1,.1),za=.5,zor=1.)),(4,po(0,le=30,kr=26,hy=-96.,ar=(104,96),al=(220,240),ll=(170,176),lr=(20,130),lo=(.15,.15),an=.6,cu=-.3,zor=1.,fl=2.6),4,'hau'),(24,po(0,le=16,kr=10,hy=-140.,ar=(70,-10),al=(130,110),ll=(130,110),lr=(40,110),lo=(.05,.05),an=.4,M=.12,mb=.1),5,'pop'),(AUF+4,po(0,le=0,kr=-10,ko=-14,ar=(80,60),al=(110,100),ll=(110,96),lr=(66,92),lo=(-.05,-.05),py=-.8,br_=8.,M=.2,mb=.2),5),(AUF+24,po(0,le=14,kr=10,hy=-140.,ar=(20,-50),al=(110,20),ll=(136,100),lr=(34,112),lo=(.2,.2),an=.8,cu=-.5,py=-.5),4,'pop')],x=lambda T:bahn(T,(0,700.),(5,900.),(20,1300.)),y=lambda T:bahn(T,(0,620.),(4,950.,'in'),(5,950.)),sc=1.06,face=lambda T:1 if T<22 else -1,zwei=1)
    V=Bo([(0,po(1,le=-30,kr=20,hy=-70.,ar=(150,170),al=(40,30),ll=(170,60),lr=(30,150),lo=(.1,.1),M=.5)),(6,po(1,le=26,kr=20,hy=-66.,ar=(90,90),al=(200,220),ll=(170,170),lr=(10,120),lo=(.1,.1),an=.6,za=.7,fl=2.6),4,'hau'),(26,po(1,le=10,kr=6,ar=(70,10),al=(120,110),ll=(120,110),lr=(50,104),lo=(.0,.0),an=.2,M=.2,mb=.1),5,'pop'),(AUF+5,po(1,le=-6,kr=-10,ko=-20,ar=(80,60),al=(110,100),lo=(-.1,-.1),py=-.9,br_=10.,M=.45,mb=.2),5),(AUF+26,po(1,le=14,kr=10,ar=(10,-60),al=(130,30),ll=(136,104),lr=(40,110),lo=(.15,.15),an=.8,za=.7,py=-.5),4,'pop')],x=lambda T:bahn(T,(0,900.),(7,1120.),(22,1520.)),y=lambda T:bahn(T,(0,560.),(6,965.,'in'),(7,965.)),sc=1.06,face=lambda T:1 if T<24 else -1,zwei=1)
    HB=bahn(T,(AUF+20,0.),(AUF+30,1.,'pop'));q=dict(hl=(lerp(-420,-470,HB),lerp(-330,-560,HB)),el=(-340.,lerp(-560,-480,HB)),hr=(lerp(430,540,HB),lerp(-330,-640,HB)),er=(lerp(350,390,HB),lerp(-570,-500,HB)),ka=.05)
    def go(c):
        z=bahn(T,(0,1.12),(20,1.08),(AUF,1.),(86,1.05));s=ruck(T,4,6,AUF-4,AUF+12,s=13.);KZ(c,z,bahn(T,(0,900.),(20,1240.),(AUF,1000.),(86,1000.))+s[0],bahn(T,(0,560.),(AUF,560.),(86,520.))+s[1]);hof7(c,t)
        T>=HALT-2 and riese(c,mx,985,lerp(.98,.92,roll),T,q,roll=roll,ra=(T*.42 if T<AUF-4 else (AUF-4)*.42),lo=(.1,.1),za=1.,an=.8,px=.8,py=.4,M=bahn(T,(AUF+22,0.),(AUF+28,.8,'pop')));staub7(c,mx+60,985,T-AUF+4,11,80.,w=120.);staub7(c,mx,985,T-AUF-12,9,70.,w=130.)
        for k,x_ in((4,820),(6,1060)): 0<=T-k<16 and staub7(c,S.x(T)-120 if k==4 else V.x(T)-120,950,(T-k)*1.3,7,40.,w=52.)
        fi(c,S,T,z);fi(c,V,T,z);T<4 and saus(c,300,300,500,6,T,h=500);papier(c,.42)
    return board(go)
# ================================================================== 4  that ought to do it. it doesn't (0-330)
def s4(t):
    if t<92:                                                     # if one holds on to him without touching him
        T=t;LO,TR,ZU,FA,CA=36,41,57,66,80;g=bahn(T,(0,.6),(LO,.6+6*pi+1.9,'in'))if T<LO else 0;CX,CY=1330.,690.
        S=Ma([(0,lambda T:po(0,le=-16*cos(g if T<LO else 0)*1.,hy=-150.,ar=(-8+10*sin(T*.8),0),al=(180,184),ll=(126,96),lr=(54,96),za=.8,an=.6,lo=(.15,.15),zor=.6)),(LO,po(0,le=30,kr=16,hy=-140.,ar=(6,-4),al=(210,230),ll=(150,140),lr=(30,100),M=.5,an=.6,lo=(.1,.1),zor=1.),2,'hau'),(TR+3,po(0,le=4,ar=(40,10),al=(130,100),cu=1.,lo=(.3,.3),M=.2),4,'pop'),(ZU-6,po(0,le=-8,ar=(-30,-40),al=(120,90),cu=.8,lo=(.35,.35),pr='offen',gr=1.2),4,'pop'),(FA,po(0,le=-24,kr=-8,ar=(-10,-6),al=(130,130),ll=(130,110),lr=(70,60),za=.6,ae='press',zor=.6),2,'hau'),(FA+6,po(0,le=0,ar=(0,-20),al=(120,60),ae='froh',cu=1.,M=.3),4,'pop'),(CA+1,po(0,le=0,ar=(0,-20),al=(120,90),lo=(-.1,-.1),ae='leer',cu=-.6,br_=10.),2,'snap')],x=CX,y=950.,sc=1.06,face=lambda T:(1 if cos(g)>0 else -1) if T<LO else -1,zwei=1)
        fehlt=(8,) if TR<=T<CA else ();nick=bahn(T,(FA-4,0.),(FA-2,.5,'hau'),(FA+8,0.));q=dict(hl=(-470.,-560.),el=(-340.,-480.),hr=(bahn(T,(0,540.),(LO,600.),(TR+4,420.,'pop'),(CA,420.),(CA+5,520.)),bahn(T,(0,-640.),(LO,-900.),(TR+4,-380.,'pop'),(CA,-380.),(CA+5,-620.))),er=(390.,bahn(T,(0,-500.),(LO,-640.),(TR+4,-520.))),ka=.05+nick,ko=(20.+60*nick,-850.+(30*lin(TR+3,TR+7,T)*(1-lin(FA,FA+4,T)))))
        def bub(c,x,y,a,**k): figur(c,1,x,y+92,1.06,T,1,a,**{**po(1,le=0,ar=(-84,-88),al=(-96,-92),ll=(98+12*sin(T),96),lr=(82+12*sin(T+1),84)),'lo':(-.1,-.1),'M':.6,'ae':'drehen',**k})
        def go(c):
            z=bahn(T,(0,1.04),(LO,1.08),(TR,1.,'snap'),(92,1.05));s=ruck(T,TR,FA-2,FA,CA,s=15.);KZ(c,z,1000+s[0],545+s[1]);hof7(c,t+80)
            if T<LO:
                px,py=CX+330*cos(g),CY+76*sin(g);hinten=sin(g)<0;f_=lambda:(feld(c,(CX+60*cos(g),CY),(px,py),T*2,1,3,w=5.,k=.4),[Pic(c).fill(tube([(CX+330*cos(g-j*.13),CY+76*sin(g-j*.13)) for j in range(14)],list(np.linspace(20,1,14)),False),B7,.8)] if T>8 else None,bub(c,px,py,90+20*sin(T) if cos(g)>0 else -90+20*sin(T)))
                riese(c,480,985,.92,T,q,lo=(.1,.1),za=1.,an=.7,px=.9,py=.4);hinten and f_();fi(c,S,T,z);hinten or f_()
            else:
                if T<TR+5: u=(T-LO)/float(TR-LO);x,y=lerp(CX-250,560,u),lerp(CY,440,u)
                if FA-10<=T<FA: v=(T-FA+10)/10.;x2,y2=(lerp(-200,470,min(1.,v*1.4)),lerp(100,170,min(1.,v*1.4))) if v<.7 else (lerp(470,CX-170,(v-.7)/.3),lerp(170,800,(v-.7)/.3))
                hinter=T>=TR or 1;(TR<=T<TR+5) and bub(c,x,y,-90);(FA-10<=T<FA-3) and bub(c,x2,y2,90,ae='leer')
                riese(c,480,985,.92,T,q,fehlt=fehlt,lo=(.1,.1) if T<TR else (-.1,-.1) if T<CA else (.2,.2),ae='leer' if TR<=T<TR+10 else 'press' if FA-3<=T<FA+6 else '',za=1. if T<TR or T>=CA else 0.,M=.0 if T<TR else .35 if T<CA-6 else .1,an=.7 if T<TR or T>=CA else -.4,px=.9 if T<TR else .1,py=1. if TR+2<=T<FA-4 else .3)
                T<TR and bub(c,x,y,-90);FA-3<=T<FA and bub(c,x2,y2,90)
                if T<TR: Pic(c).fill(tube([(lerp(CX-250,x,k_/8.),lerp(CY,y,k_/8.)) for k_ in range(9)],list(np.linspace(1,30,9)),False),B7,.8)
                if TR<=T<TR+18: u=T-TR;teil(c,'auto',500-u*58,430-u*22+u*u*2.4,-u*.24,1.);[teil(c,n_,500-u*(30+i*13),440-u*(20-i*9)+u*u*1.6,u*.3,.7) for i,n_ in enumerate(('topf','rad','kiste'))]
                if CA-8<=T<CA: u=(T-CA+8)/8.;teil(c,'auto',lerp(-400,488,u**1.6),lerp(300,442,u),(1-u)*5,1.)
                fi(c,S,T,z)
                if T>=FA: h=hand(S,T,'ar');q1={**po(1,le=-6,ar=(-30,-40),al=(130,150),ll=(120,130),lr=(60,80),ae='press' if T<FA+5 else 'froh' if T<CA+1 else 'leer',za=.6 if T<FA+5 else 0.,cu=1. if T<CA+1 else -.6,M=.3 if FA+5<=T<CA+1 else 0.,br_=0. if T<CA+1 else 10.,lo=(-.1,-.1)),'wer':1,'lw':3.2};c.save();h1=q1['ar'][1];c.translate(h[0]-18-h1[0]*1.06,min(963.,h[1]-h1[1]*1.06+bahn(T,(FA,0.),(FA+7,90.,'in'))) if T<FA+7 else 963.);c.scale(1.06,1.06);kind(c,q1,T);c.restore()
                if ZU-6<=T<FA: feld(c,hand(S,T,'ar'),(480,240) if T<FA-6 else (x2,y2),T*2,1,5,w=7.,k=1.)
            knall7(c,520,440,T-TR,230,seed=4);knall7(c,470,130,T-FA+3,150,seed=6);knall7(c,CX-120,780,T-FA,110,seed=8);knall7(c,500,430,T-CA,150,seed=3);papier(c,.42)
        return board(go)
    if t<178:
        T=t-92
        if T<16:                                                 # bath time
            AU=9;q=dict(hl=(-470.,-560.),el=(-340.,-480.),hr=(bahn(T,(0,540.),(4,520.),(AU,820.,'in')),bahn(T,(0,-760.),(4,-1000.),(AU,-60.,'in'))),er=(bahn(T,(0,390.),(AU,470.)),bahn(T,(0,-560.),(4,-760.),(AU,-420.))),ka=.12*lin(5,9,T))
            def go(c):
                s=ruck(T,AU,s=20.);KZ(c,1.05,1050+s[0],560+s[1]);hof7(c,t+80);u=EASE['out'](lin(4,12,T));figur(c,0,lerp(1330,1060,u),950-170*sin(pi*min(1.,u*.8)),1.06,T,-1,-20*u,**po(0,le=-30,kr=-10,ar=(-40,-60),al=(200,230),ll=(150,170),lr=(60,20)),lo=(-.05,-.05),za=.5,zor=1.);riese(c,480,985,.92,T,q,lo=(.1,.1),za=1.,an=.8,px=.9,py=.7,M=.4);figur(c,1,lerp(1520,1700,u),965-150*sin(pi*min(1.,u*.8)),1.06,T,1,-24*u,**po(1,le=-26,kr=-8,ar=(-20,-50),al=(200,220),ll=(150,170),lr=(60,20)),lo=(-.1,-.1),M=.6);staub7(c,1250,970,(T-AU)*1.2,11,70.,w=80.);knall7(c,1250,960,T-AU,210,seed=2);papier(c,.42)
            return board(go)
        if T<42:                                                 # there are two ways up
            u=EASE['soft'](lin(16,40,T))*.96+.02;q=dict(hl=(-560.,-120.),el=(-420.,-420.),hr=(560.,-120.),er=(420.,-420.),ko=(0.,-850.),ka=.05*sin(T*.9))
            weg=lambda sg,u:spline([(sg*560,-150),(sg*430,-450),(sg*230,-690),(sg*170,-900)],8.)
            def go(c):
                z=bahn(T,(16,1.),(42,1.22));KZ(c,z,960+4*sin(T*2.6),bahn(T,(16,520.),(42,330.))+4*cos(T*2.2));hof7(c,t+80,schiff=0);riese(c,960,1000,.94,T,q,lo=(.0,.0),px=.9*sin(T*.9),py=.6,an=-.3,M=.2,mb=0. if 0 else .0) if 0 else riese(c,960,1000,.94,T,q,lo=(.0,.0),px=.9*sin(T*.9),py=.6,an=-.2,M=.25)
                for w_,sg in((0,1),(1,-1)):
                    P=weg(sg,u);i=min(len(P)-2,int(u*(len(P)-1)));p=P[i];d=P[i+1]-P[i];g=T*1.6+w_;f=lambda a:(90-46*cos(a),90-30*cos(a)+58*max(0,sin(a)));a_=math.degrees(atan2(d[1],d[0]*(-sg)*1.));x,y=960+p[0]*.94,1000+p[1]*.94
                    c.save();c.translate(x,y);c.scale(-sg*.72,.72);c.rotate(max(-46.,a_*.62));kind(c,{**po(w_,le=30,kr=8,ll=f(g+pi),lr=f(g),al=(90+60*cos(g),30+60*cos(g)),ar=(90-60*cos(g),30-60*cos(g))),'wer':w_,'lw':3.4/.8,'an':.7,'za':.8,'lo':(.1,.1),'zor':1.},T);c.restore();[Pic(c).fill(ell(x-(-sg)*(20+j*22)*1.,y+10+j*16,9-j*2,7-j*1.5),'#E3D2AC',.9) for j in range(4)]
                papier(c,.42)
            return board(go)
        for n,a,b in((0,42,51),(1,51,60)):
            if a<=T<b:
                d=T-a;sg=1 if n==0 else -1;HIT=3
                def go(c):
                    flach(c,*(('#8F9270','#7D805F') if n==0 else ('#B49A78','#A08866')),T);s=ruck(d,HIT,s=24.);c.translate(*s);k=lin(HIT,HIT+2,d)*(1-lin(HIT+3,HIT+6,d));huf(c,960+(-sg)*60*k,640,2.3,(-sg)*13*k,T,lo=(-.1,-.1),ae='leer' if d<HIT else 'press',M=.2,px=sg*.9);u=min(1.,d/float(HIT));x=lerp(960+sg*1100,960+sg*520,u);y=lerp(500,470,u)
                    figur(c,n,x,y+350,2.1,T,-sg,-14 if d<HIT else 6,**(po(0,le=-34,kr=-10,ar=(190,230),al=(120,150),ll=(130,160),lr=(4,0,-70),lo=(.1,.1),sr_=1.35,za=.9,an=.8,zor=1.) if n==0 else po(1,le=34,kr=16,ar=(-4,-6),al=(150,200),ll=(150,170),lr=(110,150),lo=(.1,.1),gr=1.5,za=.9,an=.8,zor=1.)));knall7(c,960+sg*330,530,d-HIT,300,seed=n+3);papier(c,.42)
                return board(go)
        d=T-60;HIT=5                                             # both at once (0-26)
        def go(c):
            flach(c,'#A08C98','#8E7A87',T);s=ruck(d,HIT,s=26.,k=.2);c.translate(*s);u=min(1.,d/float(HIT));v=0 if d<HIT else 26*math.exp(-(d-HIT)*.06)
            if d>=HIT:
                for k in(-1,1): c.saveLayerAlpha(None,90);huf(c,960+k*v*(.6+.4*sin(d*2.9)),640,2.3,k*2.2*math.exp(-(d-HIT)*.05),T,lo=(-.1,-.1),ae='drehen',M=.4);c.restore()
            huf(c,960+v*sin(d*3.)*.5,640,2.3,0,T,lo=(-.1,-.1),ae='leer' if d<HIT else 'drehen',M=.1 if d<HIT else .5,px=0.)
            ab=lin(HIT+3,HIT+9,d)
            for n,sg in((0,1),(1,-1)): x=lerp(960+sg*1000,960+sg*(620 if n==0 else 560),u)+sg*70*ab;figur(c,n,x,(1000 if n==0 else 830)+30*ab,2.0,T,-sg,8*(1-ab),**po(n,le=30-20*ab,kr=14,ar=(-6-30*ab,-8-30*ab),al=(160,210),ll=(150,170),lr=(100-10*ab,140)),lo=(.1,.1) if d<HIT+4 else (.0,.0),gr=1.4-.2*ab,za=.9*(1-ab),M=.3*ab,an=.8-.6*ab,zor=1.-.5*ab,px=.8)
            for sg in(-1,1): knall7(c,960+sg*330,540,d-HIT,230,seed=5+sg)
            if d>=HIT+3: G=Pic(c);[G.line([um((960,430),(0 if sg>0 else pi)+w*.7,(j*150+(d-HIT)*38)%700+240) for w in(-1.,-.5,0,.5,1.)],7.,'#FFF8E2',(.2,.2),.8*math.exp(-(d-HIT)*.05)) for sg in(-1,1) for j in range(3)]
            papier(c,.42)
        return board(go)
    if t<236:                                                    # it does know which is which
        T=t-178;AN_,KL=16,24;ko=(0.,-850.);q=dict(hl=(bahn(T,(0,-430.),(KL+6,-430.),(KL+12,-300.,'pop')),bahn(T,(0,-250.),(KL+6,-250.),(KL+12,-330.,'pop'))),el=(-390.,-480.),hr=(bahn(T,(0,430.),(KL+6,430.),(KL+12,300.,'pop')),bahn(T,(0,-250.),(KL+6,-250.),(KL+12,-330.,'pop'))),er=(390.,-480.),ko=(0.,-850.+(14*sin(T*1.6) if T>KL+10 else 0)),ka=(.30*sin(T*1.1)*math.exp(-T*.14) if T<AN_ else 0))
        X,Y,s_=960.,1010.,.94;tip=lambda sg:(X+sg*119*s_,Y+(q['ko'][1]-196)*s_)
        def go(c):
            z=bahn(T,(0,1.24),(AN_,1.26),(KL,.98,'snap'),(58,1.06));s=ruck(T,KL,KL+2,s=16.);KZ(c,z,960+s[0]+(3*sin(T*2.8) if AN_<T<KL else 0),bahn(T,(0,330.),(AN_,310.),(KL,170.,'snap'),(58,150.))+s[1]);hof7(c,t+80,schiff=0)
            L=T>KL+8;riese(c,X,Y,s_,T,q,lo=(.5,.5) if T<4 else (.1,.1) if T<KL+4 else (.35,.35),ae='drehen' if T<8 else 'froh' if L and 0 else '',an=.7,za=1.,M=0. if T<KL else (.45+.35*sin(T*1.6)) if L else .2,px=0.,py=0.)
            if AN_-4<=T<KL+3: [feld(c,tip(sg),(X+sg*190,Y-800*s_-60),T*2,1,5,w=7.,k=1.) for sg in(-1,1)]
            for w_,sg in((1,-1),(0,1)):                          # they're standing on its shoulders. they shouldn't have
                u=EASE['in'](lin(AN_+2,KL+w_,T));P=tip(sg)
                if T<KL+w_: x,y=lerp(X+sg*(205+16*w_),P[0],u),lerp(Y-745*s_,P[1],u)-40*sin(pi*u);figur(c,w_,x,y,.86,T,-sg,50*sin(pi*u),**(po(w_,le=0,ar=(80,60),al=(110,100),cu=1.,ae='froh') if T<AN_-2 else po(w_,le=20,ar=(-60,-80),al=(-110,-100),ll=(110,120),lr=(80,100),ae='leer',lo=(-.1,-.1),M=.7,br_=12.)))
                else:
                    d=T-KL-w_;wd=9*math.exp(-d*.14)*sin(d*1.3);figur(c,w_,P[0],P[1]+4,.92,T,-sg,wd,**klem7(w_,le=8+5*sin(T*2.4+w_),ae='press' if d<30 else '',za=1. if d<30 else 0.,an=.8 if d<30 else -.3,lo=(.2,.2),cu=-.8));knall7(c,P[0],P[1],d,120,seed=w_+2)
            papier(c,.42)
        return board(go)
    T=t-236                                                      # home, then (0-104)
    if T<44:
        g=T*.22;X=lerp(1080,900,T/44.);q=dict(fl_=(-150.+130*cos(g),-50*max(0,sin(g))),fr_=(170.-130*cos(g),-50*max(0,-sin(g))),hu=(0.,-330.+12*abs(sin(g))),br=(10.,-590.+14*abs(sin(g))),ko=(20.,-850.+16*abs(sin(g))),ka=.05*sin(g),hl=(-420.+60*cos(g),-300.),hr=(430.+60*cos(g),-300.))
        def go(c):
            z=bahn(T,(0,1.),(44,1.08));KZ(c,z,960,540);himmel7(c,t,720,sonne=(1000,520,300));meer7(c,t,720,sx=1000);leuchtturm(c,1680,770,.6);s_=.56
            c.save();P=(X,965);riese(c,P[0],P[1],s_,T,q,face=-1,lo=(.4,.4),za=.8,px=.6,lw=2.6)
            for w_,sg in((1,-1),(0,1)): x,y=P[0]-20*s_+sg*119*s_,P[1]+(q['ko'][1]-196)*s_;figur(c,w_,x,y+3,.56,T,-sg,5*sin(g*2+w_),**klem7(w_,lo=(.5,.5),cu=-1.,an=-.6))
            c.restore();G=P5(c,3.);[G.group([(ell(P[0]+k,975+4*sin(T*.4+k),130,16),'#A9B79E')],lw=2.2) for k in(-100,110)];G.fill(R4(-400,972,2800,400),M7[2]);[G.line([(x_,y_),(x_+90,y_+2)],3.,'#D9DBB8',(.2,.2),.6,sm=False) for i in range(16) for x_,y_ in(((i*331+T*2)%2300-200,990+(i*37)%90),)];moewe(c,430+T*3,330+20*sin(T*.3),.8,T,fl=1.,lo=(.1,.1),px=.9);papier(c,.42)
        return board(go)
    return horn(T-44)
def klem7(w,**k): return po(w,**{**dict(le=8,kr=20,hy=-104. if w==0 else -70.,ar=(76,100),al=(112,96),ll=(146,50),lr=(30,130)),**k})
def horn(u,ph=0,go_=None):
    """up on the two ends of it. he's on the red one, she's on the blue one. (0-60) (s5: 60-120)"""
    HS,CX,CY=3.,960.,1240.;xt=lambda sg:CX+sg*119*HS;yt=CY-196*HS;zug=0.;Z=u-60
    ID=36
    klem=lambda w,**k:po(w,**{**dict(le=8,kr=20,hy=-104. if w==0 else -70.,ar=(76,100),al=(112,96),ll=(146,50),lr=(30,130)),**k})
    if u<60:
        qa=klem(0,**(dict(ae='press',za=1.,an=.8,le=8+5*sin(u*2.4)) if u<14 else dict(lo=(.45,.45),cu=-1.,an=-.5) if u<24 else dict(lo=(.1,.1),px=.2,py=1.,cu=-.4,ko=14) if u<31 else dict(lo=(.0,.0),px=1.,py=.2,cu=-.2,br_=5.) if u<ID else dict(ae='leer',lo=(-.1,-.1),M=.3,mb=.1,br_=14.,zor=.6) if u<ID+6 else dict(lo=(.25,.25),px=1.,an=.4,cu=1.,M=.25,ar=(20,-20+30*sin(u*.9)),pr='offen')))
        qb=klem(1,**(dict(ae='press',za=1.,an=.8,le=8+5*sin(u*2.1+1)) if u<14 else dict(lo=(.5,.5),cu=-1.,an=-.8,na=.9,px=.3) if u<ID+8 else dict(lo=(.0,.0),px=1.,na=.4,cu=-.2,br_=6.) if u<ID+13 else dict(lo=(.05,.05),px=.2,py=1.,ko=14,M=.12,mb=.1,br_=6.) if u<ID+18 else dict(ae='leer',lo=(-.1,-.1),br_=12.,M=.4) if u<ID+21 else dict(ae='froh',cu=1.,M=.5)))
    else:
        k=min(1.,Z/40.);st=.0+(Z>=8)*.33+(Z>=20)*.33+(Z>=32)*.34;zug=st;W_=lambda i:4*sin(Z*2.6+i)
        qa=klem(0,le=8-16*st+W_(0),kr=20-24*st,hy=-104.-60*st,ar=(76+W_(1),96),al=(112,90),ll=(146-30*st,50+36*st),lr=(30+30*st,130-30*st),ae='press' if Z<40 else '',za=1.,an=.8,zor=.3+.5*st)
        qb=klem(1,le=8-16*st+W_(2),kr=20-24*st,hy=-70.-24*st,ar=(76+W_(3),96),al=(112,90),ll=(146-30*st,50+36*st),lr=(30+30*st,130-30*st),ae='press' if Z<40 else '',za=1.,an=.8)
    def go(c):
        z=bahn(u,(0,1.04),(60,1.1),(100,1.0));s=ruck(u,68,80,92,s=7.);w=(2+4*zug)*sin(u*2.8) if u>=60 else 0;KZ(c,z,960+s[0]+w,600+s[1]);himmel7(c,u,900,sonne=(960,470,250));[wolke(c,((x-u*3)%2600)-400,y,wd,40,'#F6E2B8',.9,k_) for x,y,wd,k_ in((300,700,500,3),(1500,780,420,4),(2300,640,360,6))];huf(c,CX,CY,HS,0,u,ges=0,lw=4.4)
        for w_,sg,qq in((1,-1,qb),(0,1,qa)):
            hb=-70*zug;x,y=xt(sg),yt+hb;c.save();c.translate(x,y);c.scale(-sg*1.42,1.42);kind(c,{**qq,'wer':w_,'lw':3.},u);c.restore()
            if u>=60 and zug>0: [feld(c,(x-sg*k*60,y-30),(x-sg*k*40,yt+40),u*2,1,3,w=5.,k=2.) for k in(-1,1)]
        if u>=60 and Z>18: feld(c,(xt(-1)+90,yt-250),(xt(1)-90,yt-260),u*2,1,5,w=4.+3*zug,k=1.)
        if ID+7<=u<60: G=Pic(c);a=(xt(1)-60,yt-330);b=(xt(-1)+60,yt-330);k=lin(ID+7,ID+13,u);[G.line([(p[0],p[1]) for p in spline([a_,((a_[0]+b_[0])/2,a_[1]-84*sg_),b_],10.)[:max(3,int(len(spline([a_,((a_[0]+b_[0])/2,a_[1]-84*sg_),b_],10.))*k))]],10.,cl_,(.6,.6),.95) for a_,b_,cl_,sg_ in((a,b,R7,1),(b,a,B7,-.3))]
        papier(c,.42)
    return board(go)

# ================================================================== 5  the other way round (0-258)
def s5(t):
    if t<46: return horn(60+t)
    if t<102:                                                    # let go. and hold on
        T=t-46;AU=4;a=bahn(T,(0,0.),(AU,.5),(20,5.),(40,22.,'in'),(56,22.+11*pi+(pi-(22.%pi)) if 0 else 60.));HX,HY,HS=960.,930.,1.62;M_=(960.,bahn(T,(AU,330.),(40,300.),(56,250.)))
        def go(c):
            z=bahn(T,(0,1.12),(56,1.));s=ruck(T,AU,s=16.);KZ(c,z,960+s[0]+(3*sin(T*2.9) if T>30 else 0),530+s[1]);himmel7(c,t,900,v=.6,sonne=(960,320,300));huf(c,HX,HY,HS,2.5*sin(a*.5)*lin(10,30,T),T,lo=(-.05,-.05),px=.9*cos(a) if T<34 else 0.,py=-.9+.2*sin(a),ae='' if T<34 else 'drehen',M=.12+.3*lin(34,40,T),an=-.3,lw=4.)
            if T<AU:
                u=T/float(AU)
                for w_,sg in((1,-1),(0,1)): figur(c,w_,lerp(HX+sg*119*HS,960+sg*70,u),lerp(HY-196*HS,430,u)+0,1.25,T,-sg,20,**po(w_,le=20,ar=(-6,0),al=(150,180),ll=(150,170),lr=(110,140)),lo=(-.1,-.1),M=.5,an=.5)
            else:
                n=int(6+20*lin(16,40,T));sc=1.25
                for i in range(2): g=a+(0 if i==0 else pi);P=[um(M_,g-j*.10-.25,262.) for j in range(n)];Pic(c).fill(tube(P,list(np.linspace(30,1,n)),False),R7 if i==0 else B7,.92)
                if T>38: [Pic(c).fill(tube([um(M_,g_+a*.7-j*.09,310+30*k_) for j in range(14)],list(np.linspace(9,1,14)),False),'#FFF8E2',.8) for k_,g_ in enumerate((0.,2.1,4.2))]
                beide(c,M_,a,0,T,sc,dict(lo=(.1,.1),an=.7,za=.9,zor=1.),dict(lo=(.1,.1),an=.7,za=.9));knall7(c,*M_,T-AU,170,seed=2)
            papier(c,.42)
        return board(go)
    if t<136:                                                    # same on same
        T=t-102;ST,BU=4,13
        def go(c):
            v=T-BU;hell=T<BU;himmel7(c,t,900,v=0.,sonne=(960,430,330)) if not hell else flach(c,'#E9D3A0','#DCC189',T);s=ruck(T,ST,s=10.) if T<BU else ruck(T,BU,s=34.,k=.16);c.translate(*s);HS=1.62;k=max(0.,v)/21.
            hx,hy=lerp(960,1330,k**.8),lerp(930,330,k**.7)-160*sin(pi*k) if v>=0 else 930.;sc=HS*(1-k)**1.5+.10 if v>=0 else HS;huf(c,hx,hy,sc,k*1000,T,lo=(-.1,-.1),ae='leer',M=.3 if hell else 1.,px=0.,lw=4.)
            for w_,sg in((0,-1),(1,1)):
                X0,Y0=960+sg*119*HS,930-196*HS
                if hell: u=min(1.,T/float(ST));figur(c,w_,lerp(960+sg*30,X0,u),lerp(200,Y0-14,EASE['in'](u)),1.3,T,sg,0,**po(w_,le=26,kr=16,hy=-120. if w_==0 else -76.,ar=(84,92),al=(110,96),ll=(150,56),lr=(20,124)),lo=(.1,.1),an=.8,za=1. if T<ST+3 else 0.,cu=.8,zor=.8,gr=1.25)
                elif v<13: figur(c,w_,X0+sg*v*62,Y0-14-v*34+v*v*1.2,1.3+.05*v,T,sg,-v*16,**po(w_,le=-20,kr=-10,ar=(-30,-50),al=(210,240),ll=(120,130),lr=(50,60)),lo=(-.1,-.1),M=.8,br_=10.,zor=1.)
            if ST<=T<BU: [[Pic(c).line([um((960+sg*119*HS,612),pi/2+pi*j+w*.5,30+r_*1.) for w in(-1.2,-.6,0,.6,1.2)],6.,'#FFFFFF',(.2,.2),.95) for r_ in(0,16,32)] for sg in(-1,1) for j in(0,1)]
            if 0<=v<9: [Pic(c).fill(tube([(960+sg*119*HS+(120+v*150)*cos(g),612+(60+v*70)*sin(g)) for g in np.linspace(0,2*pi,30)],[max(1.,26-3*v)]*30,False),R7 if sg<0 else B7,.9) for sg in(-1,1)];knall7(c,960+119*HS*-1,612,v,240,seed=3);knall7(c,960+119*HS,612,v,240,seed=8)
            papier(c,.42)
        return board(go)
    if t<174:                                                    # it hasn't quite noticed
        T=t-136;ZU=20;q=dict(hl=(bahn(T,(0,-430.),(6,-300.),(12,-90.,'pop')),bahn(T,(0,-330.),(6,-700.),(12,-800.,'pop'))),el=(bahn(T,(0,-330.),(12,-400.)),bahn(T,(0,-560.),(12,-640.))),hr=(bahn(T,(0,430.),(8,300.),(14,90.,'pop')),bahn(T,(0,-330.),(8,-700.),(14,-820.,'pop'))),er=(bahn(T,(0,350.),(12,410.)),bahn(T,(0,-570.),(12,-640.))),br=(10.+6*sin(T*1.1),-590.))
        def go(c):
            z=1.;s=ruck(T,ZU,ZU+5,ZU+9,s=14.);KZ(c,z,960+s[0],520+s[1]);hof7(c,t+80);T<ZU and riese(c,820,985,.92,T,q,kopf=0,wz=1.5*lin(12,ZU,T)*3) or None;T>=ZU and riese(c,820,985,.92,T,q,kopf=0,weg=(T-ZU)*1.0);staub7(c,820,985,T-ZU-3,13,90.,w=120.);staub7(c,820,985,T-ZU-9,11,70.,w=150.);papier(c,.42)
        return board(go)
    T=t-174;AN_=30;TX_,TY_=1240.,800.;S_=1.5                     # and that's how it's done (0-84)
    def go(c):
        u=min(1.,T/float(AN_));z=bahn(T,(0,.92),(AN_,1.06),(84,1.14));s=ruck(T,AN_,s=16.);KZ(c,z,bahn(T,(0,900.),(AN_,1080.),(84,1160.))+s[0],bahn(T,(0,480.),(AN_,500.),(84,560.))+s[1]);himmel7(c,t,700,sonne=(700,520,130));meer7(c,t,700,sx=700)
        if T<AN_: x,y=lerp(-300,TX_,u),lerp(620,TY_-640,u)-420*4*u*(1-u)*.55;a=540*u+180*0;sc=lerp(.34,.80,u);leuchtturm(c,TX_,TY_,S_);huf(c,x,y,sc,a,T,lo=(-.1,-.1),ae='drehen',M=.6);saus(c,x-500,y+60,300,4,T,h=90)
        else:
            d=T-AN_;y=bahn(d,(0,TY_-640.),(4,TY_-600.),(26,TY_-250.,'in'),(30,TY_-262.),(33,TY_-250.));a=180+16*sin(d*1.15)*math.exp(-d*.07);lo=bahn(d,(34,-.05),(40,.5),(48,1.));kl=.80;x=TX_+22*sin(d*1.15+.6)*math.exp(-d*.06)
            hoch_=cos(d*.9)
            leuchtturm(c,TX_,TY_,S_);huf(c,x,y,kl,a,d,lo=(lo,lo),ae='drehen' if d<30 else '',M=.4 if d<26 else 0.,px=0.);knall7(c,TX_,TY_-600,d,170,seed=6)
            if d>=34: k=bahn(d,(34,0.),(48,1.));moewe(c,lerp(1900,TX_+16,k),lerp(200,y-118,k),.95,d,fl=1. if k<1 else 0.,lo=(.2,.2) if d<50 else (.45,.45),face=-1,px=.6)
        papier(c,.42)
    return board(go)
# ================================================================== 6  applause (0-250)
def s6(t):
    HX=lambda T:0
    if t<54:                                                     # everything comes down again
        T=t;BK,PF,SA,SB=8,14,20,27;P_=((2,'fass',160,.9),(5,'reifen',330,.9),(11,'wasch',90,.9),(16,'rohr',260,.8),(19,'eimer',400,.8),(24,'motor',180,.9),(30,'rad',330,.8),(33,'auto',70,.8),(39,'topf',420,.8))
        def go(c):
            z=bahn(T,(0,1.),(54,1.08));s=ruck(T,BK,SA,SB,33,s=9.);KZ(c,z,960+s[0],565+s[1]);steg(c,t,bank=0,pfl=0,hal=1,turm=0);leuchtturm(c,1640,760,.86);huf(c,1640,555,.46,180,T,lo=(1.,1.));G=P5(c,3.)
            for f,n,x,sc in P_:
                d=T-f;y1=700+((x*7)%130);y=lerp(-200,y1,(d+8)/8.) if d<0 else y1-60*abs(sin(d*.5))*math.exp(-d*.25);d>-8 and teil(c,n,x,y,(d*.3 if d<0 else .2*sin(x)),sc*.8)
            y=lerp(-500,940,(T/float(BK))**1.4) if T<BK else 940-46*abs(sin((T-BK)*.55))*math.exp(-(T-BK)*.28);bank7(c,960,y,(T-BK)*3 if T<BK else 0);y=lerp(-300,960,T/float(PF)) if T<PF else 960;pflock(c,1500,y)
            for w_,X_,K,f in((0,BA,SA,-1),(1,BB,SB,1)):
                d=T-K
                if d<-9: continue
                if d<0: figur(c,w_,X_,lerp(-300,BY,(d+9)/9.),KS7,T,f,d*30,**si(w_,le=-10,al=(200,230),ar=(-20,-50)),lo=(-.1,-.1),M=.8,ae='leer',zor=1.)
                else: k=math.exp(-d*.28);figur(c,w_,X_,BY-50*abs(sin(d*.6))*k,KS7,T,f,0,**si(w_,le=4+10*k,kr=8,al=(130-20*k,90),ar=(80,50)),lo=(.4,.4) if d>5 else (1.,1.),ae='press' if d<5 else '',za=.8 if d<5 else 0.,cu=-.3,px=.6,sq=1-.22*k*cos(d*.9))
                staub7(c,X_,BY-120,d,5,24.,w=34.)
            staub7(c,960,950,T-BK,9,44.,w=100.)
            if T>=36: k=lin(36,46,T);moewe(c,lerp(1800,968,k),lerp(300,1000,k),1.35,T,fl=1. if k<1 else 0.,face=-1 if k<1 else 1,lo=(.3,.3))
            papier(c,.42)
        return board(go)
    if t<150:                                                    # once more, for those who couldn't
        T=t-54;VB,GU,KL=24,44,66
        FRO=dict(px=.55,py=.55,cu=.9,lo=(.02,.02),br_=5.)
        NAH=lambda w,**k:si(w,**{**dict(le=2,ar=(-30,-34),al=(120,80)),**k})
        S=Ma([(0,si(0,le=4,kr=8,al=(130,90),ar=(80,50),lo=(.4,.4),px=-.6,cu=-.3)),(6,si(0,le=4,kr=6,al=(130,90),ar=(80,50),**{**FRO,'px':.6}),4,'pop'),(VB+4,si(0,le=0,vl=1,al=(150,10),ar=(20,170),px=.4,py=.4,cu=.8,lo=(.2,.2)),4),(VB+12,si(0,le=0,vl=1,al=(158,30),ar=(14,150),px=.0,py=.9,cu=-.2,lo=(.2,.2),an=-.4),3),(GU-8,si(0,le=4,al=(130,90),ar=(80,50),px=.9,py=.1,cu=-.1,lo=(.25,.25),an=-.3),4,'pop'),(GU+6,si(0,le=8,al=(130,90),ar=(80,50),px=.9,py=.1,cu=.9,lo=(.3,.3)),4),(GU+12,si(0,le=-8,al=(130,90),ar=(-60,-100),px=.9,cu=1.,lo=(.1,.1),M=.2,pr='offen'),5,'hau'),(KL,si(0,le=14,al=(140,110),ar=(-22,-26),px=.9,cu=1.,ae='froh',M=.4,pr='offen',zor=.8),2,'hau')],x=lambda T:bahn(T,(0,BA),(GU+4,BA),(GU+14,862.,'pop')),y=BY,sc=KS7,face=1,zwei=1)
        V=Bo([(0,si(1,le=4,kr=8,al=(130,90),ar=(80,50),lo=(.4,.4),px=-.6,cu=-.3)),(7,si(1,le=4,kr=6,al=(130,90),ar=(80,50),**{**FRO,'px':.6}),4,'pop'),(VB,si(1,le=0,vl=1,al=(168,30),ar=(12,150),**{**FRO,'px':.4}),4),(VB+11,si(1,le=0,vl=1,al=(174,50),ar=(6,130),px=0.,py=.9,cu=-.6,lo=(.25,.25),an=-.5),3),(GU-5,si(1,le=4,al=(130,90),ar=(80,50),px=.9,py=-.2,cu=-.1,lo=(.2,.2),an=-.4),4,'pop'),(GU+6,si(1,le=8,al=(130,90),ar=(80,50),px=.9,py=-.2,cu=1.,lo=(.2,.2)),4),(GU+12,si(1,le=-8,al=(130,90),ar=(-70,-110),px=.9,py=-.2,cu=1.,lo=(.0,.0),M=.4,pr='offen'),5,'hau'),(KL,si(1,le=14,al=(140,110),ar=(-46,-50),px=.9,cu=1.,ae='froh',M=.6,pr='offen'),2,'hau')],x=lambda T:bahn(T,(0,BB),(GU+4,BB),(GU+14,1068.,'pop')),y=BY,sc=KS7,face=-1,zwei=1)
        def go(c):
            z=bahn(T,(0,1.26),(GU,1.34),(KL,1.5,'snap'),(96,1.54));s=ruck(T,KL,s=10.);KZ(c,z,965+s[0],bahn(T,(0,690.),(GU,690.),(KL,660.))+s[1]);steg(c,t,turm=0);leuchtturm(c,1640,760,.86);huf(c,1640,555,.46,180,T,lo=(1.,1.))
            if GU+6<=T<KL: a_,b_=hand(S,T),hand(V,T);feld(c,a_,b_,T,1,4,w=5.,k=.6)
            if T>=KL: a_,b_=hand(S,T),hand(V,T);P=(965.,(a_[1]+b_[1])/2);fix(c,V,T,(P[0]+20,P[1]),'ar',z);fix(c,S,T,(P[0]-20,P[1]),'ar',z);knall7(c,*P,T-KL,150,seed=12);[Pic(c).line([um(P,g,120+(T-KL)*16),um(P,g,170+(T-KL)*20)],7.*(1-(T-KL)/12.),'#FFF8E2',(1,.2),sm=False) for g in [i*2*pi/14 for i in range(14)]] if T<KL+11 else None
            else: fi(c,S,T,z);fi(c,V,T,z)
            gx,gy=968.,1000.;f=None
            if 2<=T<16: u=(T-2)/14.;f=(gx+50,gy-190-300*4*u*(1-u))
            moewe(c,gx,gy,1.35,T,lo=(-.05,-.05) if T<17 else (1.,1.) if T<VB+2 else (.1,1.) if T<KL else (1.,1.),px=.3,py=-.8 if T<16 else -.2,ko=bahn(T,(0,.8),(14,.8),(18,0.)),sch=1. if 15<=T<18 else 0.,verb=bahn(T,(18,0.),(23,1.,'pop'),(28,1.),(32,0.,'pop'),(KL+6,0.),(KL+12,1.1,'pop')),br=bahn(T,(18,0.),(23,1.),(28,1.),(32,0.),(KL+6,0.),(KL+12,1.)),a=360*sin(pi*.5*lin(3,13,T)) if 3<=T<13 else 0);f and fisch7(c,*f,1.15,T*34);papier(c,.42)
        return board(go)
    T=t-150;AU,GE,WU,DI=14,28,56,76                              # well, that's that (0-100)
    gx=lambda T:bahn(T,(GE,0.),(100,430.,'lin'));g=lambda T:(T-GE)*.42
    def geh(w,a,**k): f=lambda a_:(90-24*cos(a_),90-12*cos(a_)+34*max(0,sin(a_)));return po(w,**{**dict(le=6,ll=f(a+pi),lr=f(a)),**k})
    def go(c):
        z=bahn(T,(0,1.3),(GE,1.14),(100,1.));s=ruck(T,DI,s=6.);KZ(c,z,bahn(T,(0,965.),(GE,960.),(100,1010.))+s[0],bahn(T,(0,660.),(GE,610.),(100,560.))+s[1]);steg(c,t,turm=0);leuchtturm(c,1640,760,.86);huf(c,1640,555,.46,180,T,lo=(1.,1.))
        moewe(c,760,1000,1.35,T,lo=(.4,.4) if T<DI else (-.1,-.1),px=.9,face=1)
        if T<GE:
            zi=8*sin(T*2.2) if AU-8<=T<AU+4 else 0;q0=si(0,le=4+(22 if AU-8<=T<AU+4 else 0)*-1,ar=(-14,-18),al=(130,100),lo=(.25,.25),px=.9,an=.5 if T<AU+4 else -.3,cu=-.5,za=.8 if AU-8<=T<AU+4 else 0.);q1=si(1,le=4-(22 if AU-8<=T<AU+4 else 0),ar=(-40,-44),al=(130,100),lo=(.25,.25),px=.9,an=.5 if T<AU+4 else -.3,cu=-.5,za=.8 if AU-8<=T<AU+4 else 0.);P=(965+zi,612)
            for w_,q_,f_,o_ in((1,q1,-1,20),(0,q0,1,-20)): h=q_['ar'][1];c.save();c.translate(P[0]+o_,P[1]);c.scale(KS7*f_,KS7);c.translate(-h[0],-h[1]);kind(c,{**q_,'wer':w_,'lw':3.3},T);c.restore()
        else:                                                    # hand in hand, because there's no other way
            u=T-GE;x=1010+gx(T);a=g(T);P=(x+0,730+4*sin(a*2));stoss=bahn(T,(40,0.),(43,1.,'pop'),(47,0.));rueck=bahn(T,(47,0.),(50,1.,'pop'),(54,0.));wu=bahn(T,(WU-6,0.),(WU,1.,'pop'),(WU+10,0.))
            qb=geh(1,a+1.,ar=(-10,-30),al=(110+100*wu,96+130*wu),lo=(.3,.3),px=.8 if T<WU-8 else .3,cu=-.3+1.2*lin(DI,DI+4,T),an=.4*stoss,le=6-14*rueck);qa=geh(0,a,al=(98,80),ar=(80,60),lo=(.3,.3),px=-.5 if stoss>.2 else .7,cu=-.4+1.3*lin(DI,DI+4,T),an=.5*rueck,le=6+16*stoss*0+10*rueck)
            for w_,q_,k_,o_,yb in((1,qb,'ar',-16,955),(0,qa,'al',16,945)): h=q_[k_][1];c.save();c.translate(P[0]+o_-h[0]*KS7,yb-3*abs(sin(a)));c.scale(KS7,KS7);kind(c,{**q_,'wer':w_,'lw':3.3,'vl':1 if w_==0 else 0},T);c.restore() if 1 else None
            if stoss>.5: knall7(c,x-20,900,2,40,seed=3)
            if T>=WU:
                if T<DI: v=(T-WU)/float(DI-WU);sx_=1010+gx(WU)-190;x_,y_=lerp(sx_,1500,v),lerp(660,846,v)-440*4*v*(1-v);huf(c,x_,y_,.17,T*37,ges=0)
                else: d=T-DI;y_=bahn(d,(0,846.),(5,930.,'in'));huf(c,1500+(9*sin(d*1.5)*math.exp(-d*.1)),y_-6,.17,180+16*sin(d*1.6)*math.exp(-d*.12),ges=0);knall7(c,1500,836,d,60,seed=5);d<9 and [Pic(c).line([um((1500,836),g_,60+d*7),um((1500,836),g_,84+d*9)],5.*(1-d/9.),'#FFF8E2',(1,.2),sm=False) for g_ in [i*2*pi/10 for i in range(10)]]
        T>=88 and Pic(c).fill(R4(-900,-900,4000,4000),'#1A1420',lin(90,99,T));papier(c,.42)
    return board(go)
SZ=[(s1,240),(s2,186),(s3,336),(s4,340),(s5,258),(s6,250)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    NAME='zug7'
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
