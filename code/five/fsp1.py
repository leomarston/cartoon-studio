"""FIVE O'CLOCK SHADOW a: a working day, for two"""
from fsb import *
from fsb import _pc
def beater(s,x,y,a,k=1.):
    with s.at(x,y,a,k): s.line([(0,0),(0,-120)],16,0,0); s.line([(0,0),(0,-120)],8,0,0,c='#c98a4a'); [(s.ell(q*20,-152,24,30,None,13),s.ell(q*20,-152,24,30,None,6.5,c='#d9a05a')) for q in(-1,1)]; s.ell(0,-196,24,28,None,13); s.ell(0,-196,24,28,None,6.5,c='#d9a05a')
def rug(s,M_,sw=0.,dust=0):
    f=lambda x,y:u9(M_,x+sw*max(0,(-y-150))*-.0+sw*(520+y)/370.*26*0+sw*((y+560)/380.)*30,y); k=M_.k/.5
    s.line([u9(M_,60,-560),u9(M_,470,-572)],9*k**.4,0,0); O=[(*f(120,-566),1),(*f(420,-570),1),(*f(424,-380),),(*f(420,-190),1),(*f(270,-182),),(*f(118,-190),1),(*f(114,-380),)]; s.shape(O,'#c8505a',8)
    with s.inside(O): [s.shape([f(q-34,y),f(q,y-46),f(q+34,y),f(q,y+46)],'#f0c878',5) for q in(200,340) for y in(-470,-300)]; s.shape([f(100,-250),f(440,-254),f(440,-226),f(100,-222)],'#5f8f9a',5)
    s.shape(O,None,8); [s.line([f(130+q*36,-188),f(130+q*36,-166)],5,0,0) for q in range(9)]
BT=24
def beat9(mk,i,wp=0.):
    """whack. wp: it needs a moment"""
    u=(i%BT)/float(BT); a=gl(u,(0,-40),(.55,-118),(.66,-128),(.80,62),(.86,58),(1.,-40)); lean=gl(u,(0,0),(.6,-7),(.8,9),(1,0)); M_=mk(0,lean*(1-wp)); hx,hy=-10+100*math.sin(math.radians(a+20)),-330-90*math.cos(math.radians(a*.6)); m=P(MH,eyes=ey(.9,.0,.2) if u<.8 else ey(0,0,.95),x=dict(m='tight') if u<.72 else dict(m='o',br=(8,0)))
    if wp>.5: q=math.sin(i*.5); m=pose(P(m,eyes=ey(0,0,.98),x=dict(m='wob')),hs(M_,-80,-170,60,'rest',-1),hs(M_,30+16*q,-505,-20,'open',1)); return him9(M_,m,arms=('ar',)),M_,0.
    m=pose(m,hs(M_,-90,-190,60,'rest',-1),hs(M_,hx,hy,a-60,'fist',1)); x,y=u9(M_,hx,hy); 
    return him9(M_,m,post=lambda s:beater(s,x,y,a*M_.flip,.82*M_.k/.5),arms=('ar',)),M_,math.exp(-((i%BT)-BT*.80)/4.)*((i%BT)>=BT*.80)
def grand(s,x,y,k=1.,r=0):
    with s.at(x,y,r,k):
        for q in(-190,60,200): s.shape([(q-9,-20,1),(q+9,-20,1),(q+7,72,1),(q-7,72,1)],'#3a3040',7); s.ell(q,78,11,10,'#e8b04a',6)
        s.shape([(-240,-90,1),(-240,-26,1),(250,-26,1),(252,-60),(200,-92),(60,-96)],'#4a3c50',9); s.shape([(-244,-92,1),(60,-98),(204,-94),(256,-64,1),(120,-190),(-30,-262,1)],'#5a4a60',8.5); s.shape([(-262,-74,1),(-262,-30,1),(-226,-30,1),(-226,-74,1)],'#fbf6ea',7); [s.line([(-258+q*8,-72),(-258+q*8,-46)],5,0,0) for q in range(4)]; s.line([(40,-94),(74,-150)],6,0,0)
def carry9(mk,i,wp=0.,g=1.):
    """it isn't heavy. it is very heavy"""
    f_,dy=_pc.wk(i,26,60,34); w=math.sin(i*2*math.pi/26); M_=mk(dy+60,10+1.5*w,0,-34); m=P(MH,eyes=ey(.8,.5,.35),x=dict(m='tight') if int(i/26)%2 else dict(m='grin',br=(0,-14))); m=pose(m,hs(M_,-150,-560,-100,'open',-1),hs(M_,150,-560,-80,'open',1)); x,y=u9(M_,30,-640); return him9(M_,m,f_,pre=lambda s:grand(s,x,y,1.02*M_.k/.5,5+2.*w)),M_,0.
HT=22
def ham(s,x,y,a,k=1.):
    with s.at(x,y,a,k): s.line([(0,14),(0,-104)],17,0,0); s.line([(0,14),(0,-104)],9,0,0,c='#c98a4a'); s.shape([(-34,-128,1),(30,-128,1),(40,-118),(40,-104),(30,-98,1),(-34,-98,1)],'#8a94a4',8)
def nail9(mk,i,ow=-1):
    """a nail, and what it's next to. ow: how long ago it hit the wrong thing"""
    u=(i%HT)/float(HT); a=gl(u,(0,-30),(.5,-86),(.62,-90),(.78,30),(1.,-30)); M_=mk(0,gl(u,(0,0),(.6,-4),(.8,5),(1,0)))
    if ow>=0:                                                   # hopping
        h=abs(math.sin(ow*.42)); M_=mk(0,8*math.sin(ow*.42),0,46*h); m=P(MH,eyes=ey(0,0,.98),x=dict(m='o',br=(20,0))); m=pose(m,hs(M_,40,-340+10*math.sin(ow*KU),-40,'fist',-1),hs(M_,64,-330+10*math.sin(ow*KU),200,'open',1)); return him9(M_,m,((820,1085-60*(math.sin(ow*.42)>0)),(980,1085-60*(math.sin(ow*.42)<0))),arms=('al','ar')),M_,0.
    hx,hy=70+80*math.sin(math.radians(a+30)),-440-70*math.cos(math.radians(a)); m=P(MH,eyes=ey(.9,-.1,.15),x=dict(m='tight')); m=pose(m,hs(M_,196,-452,0,'pinch',-1),hs(M_,hx,hy,a-50,'fist',1)); x,y=u9(M_,hx,hy); X,Y=u9(M_,214,-458)
    return him9(M_,m,post=lambda s:(s.line([(X-8*M_.flip,Y),(X+30*M_.flip,Y)],9,0,0),ham(s,x,y,(a+34)*M_.flip,.9*M_.k/.5)),arms=('ar',)),M_,math.exp(-((i%HT)-HT*.78)/4.)*((i%HT)>=HT*.78)
def frm(s,x,y,k=1.,r=0):
    with s.at(x,y,r,k): s.line([(-60,-10),(0,-64),(60,-10)],6,0,0); s.shape([(-90,-14,1),(90,-14,1),(90,120,1),(-90,120,1)],'#d9a03c',9); s.shape([(-68,8,1),(68,8,1),(68,98,1),(-68,98,1)],'#a9cdd6',7); s.shape([(-68,98,1),(-68,70),(-20,44),(20,72),(68,50),(68,98,1)],'#7fa06a',6); s.ell(34,30,12,12,'#ffe08a',5)
def deck(s,x,y,k=1.):
    with s.at(x,y,0,k): s.line([(-120,0),(70,-190)],15,0,0); s.line([(110,0),(-90,-230)],15,0,0); s.line([(-120,0),(70,-190)],7,0,0,c='#c98a4a'); s.line([(110,0),(-90,-230)],7,0,0,c='#c98a4a')
    with s.at(x,y,0,k): O=[(-96,-236,1),(-60,-120),(0,-66),(84,-186,1),(60,-196),(0,-96),(-40,-140),(-76,-240,1)]; s.shape(O,'#fbf2dc',7)
def a1():
    """he works. so somebody has to: the carpet"""
    d=150; Y0=YG+66
    def f(i):
        c=C(gl(i,(0,1160),(d,1200)),812,gl(i,(0,1.0),(d,1.08))); G=scn(c); L=[]; F=[]; fn,M_,hit=beat9(wr(960,Y0),i); lag=gl(i,(0,0),(36,0),(80,5),(d,9)); wp=1. if 104<=i<128 else 0.; sh=beat9(cn(),i-lag,wp)[0]; swg=lambda q:7*math.exp(-((q%BT)-BT*.8)/9.)*math.sin(((q%BT)-BT*.8)*.8)*((q%BT)>=BT*.8) if q>0 else 0
        L+=bent(c,lambda s:(rug(s,cn()(0),swg(i)/7.),sh(s)),960,Y0,gx=2.6); F.append(lambda s:(rug(s,wr(960,Y0)(0),swg(i)/7.),fn(s),[s.ell(960+240+g.uniform(-150,150),Y0-380+g.uniform(-170,170)-(i%BT)*1.5,10+(i%BT-19)*2.2,9+(i%BT-19)*2.,'#f0dcb4',5) for g in(random.Random(i//BT),) for _ in range(9)] if i%BT>=19 else None))
        return her1(c,G,L,F,i,c.x+390/c.z,YG+250,(70,96),T(i,(0,dict(px=.6,py=-.1,up=.45)),(50,dict(px=.65,py=-.25,up=.3)),(108,dict(px=.7,py=-.3,up=.15)),(134,dict(px=.0,py=.0,up=.45))),(40,140))
    return d,f
def her1(c,G,L,F,i,XS,YS,sp,e,bk):
    """and her. she watches, with tea"""
    sip=sm9(i,*sp); n=blink(i,nn(eyes=e,mouth='shut'),*bk); fs=snl(XS,YS,.44,1,n,sip,i); L.append(shad(snl(960,1000,KS,1,n,sip,i),aff(c,XS,YS,.55*.8/KS,-.17*.8/KS,.95*.8/KS),.5)); F.append(fs); return pic(G,*L,*[c.L(q) for q in F],vign(.16))
def a1b():
    """the piano"""
    d=170; Y0=YG+66
    def f(q):
        X=560+7.4*q; c=C(gl(q,(0,1080),(20,1080),(d,1880)),gl(q,(0,745),(d,745)),.94); G=scn(c); L=[]; F=[]; fn,M_,_=carry9(wr(X,Y0),q); lag=gl(q,(0,4),(58,13)); st=62<=q<98; P0=560+7.4*(62-13)
        if st: M9=cn(1,.55)(0,0); m9=pose(P(MH,x=dict(m='wob'),eyes=ey(0,0,.9)),hs(M9,-80,-300,30,'rest',-1),hs(M9,30+14*math.sin(q*.5),-505,-20,'open',1)); L+=bent(c,lambda s:(grand(s,960-330,1000-96,1.02*1.1,0),him9(M9,m9)(s)),P0,Y0,gx=2.6,ks=.55)
        else: Xs=X-7.4*lag if q<62 else gl(q,(98,P0),(126,560+7.4*(126-26)),(d,560+7.4*(d-20))); L+=bent(c,carry9(cn(1,.55),q-lag if q<62 else q*1.25)[0],Xs,Y0,gx=2.6,ks=.55)
        F.append(fn); return her1(c,G,L,F,q,1500,YG+232,(20,44),T(q,(0,dict(px=-.6,py=-.4,up=.4)),(54,dict(px=-.1,py=-.5,up=.3)),(74,dict(px=-.5,py=-.4,up=.15)),(110,dict(px=.5,py=-.4,up=.3)),(140,dict(px=.7,py=-.3,up=.4))),(48,104,150))
    return d,f
def a1c():
    """the nail"""
    d=170; Y0=YG+66
    def f(q):
        c=C(gl(q,(0,2090),(d,2120)),800,gl(q,(0,1.08),(d,1.14))); G=scn(c); L=[]; F=[]; fn,M_,hit=nail9(wr(1960,Y0),q); HH=2*HT+17; ow=q-HH if HH<=q<HH+56 else -1; sh=nail9(cn(),q-7,ow)[0]; Z=5*HT+18; done=q>=Z
        if done: M8=wr(1960,Y0)(0); m8=pose(blink(q,P(MH,eyes=ey(.9,-.2,.3),x=dict(m='smile',cheek=.7)),d-14),hs(M8,-90,-190,60,'rest',-1),hs(M8,96,-190,60,'rest',1)); fn=him9(M8,m8); M9=cn()(0); sh=him9(M9,pose(P(MH),hs(M9,-90,-190,60,'rest',-1),hs(M9,50+10*math.sin(q*.6),-330+14*math.sin(q*.9),-30,'open',1)))
        L+=bent(c,sh,1960,Y0,gx=2.6); r=3*math.sin((q-Z)*.4)*math.exp(-(q-Z)/9.); done and L.append(onwall(c,lambda s:frm(s,960,700,.8*KU,r),2202,Y0-250,.5)); F.append(lambda s:(done and frm(s,2174,Y0-440,.8,r),fn(s)))
        return her1(c,G,L,F,q,2480,YG+240,(134,160),T(q,(0,dict(px=-.6,py=-.3,up=.4)),(64,dict(px=-.5,py=-.4,up=.05)),(90,dict(px=-.55,py=-.4,up=.2)),(120,dict(px=.0,py=.0,up=.4)),(140,dict(px=-.6,py=-.3,up=.4))),(30,104,162))
    return d,f
def sm9(i,a,b,r=7.): return S((i-a)/r)*(1-S((i-b+r)/r))
# ------------------------------------------------------------------ five o'clock
XA,OF=1330,600                                                               # where he sits, and how far the wall is away
YA=YG+140; H0=70.
def tbl9(s,x,y,k=1.):
    """a round garden table: 300 wide, 190 high"""
    with s.at(x,y,0,k): s.limb([(0,-184),(0,-100),(0,-14)],[20,18,20],'#f4efe2',8); s.shape([(-84,2),(-60,-14),(0,-26),(60,-14),(84,2),(60,8),(-60,8)],'#f4efe2',8); s.shape([(-150,-198),(-140,-214),(0,-220),(140,-214),(150,-198),(140,-184),(0,-178),(-140,-184)],'#fbf6ea',8.5)
def chr9(s,x,y,k=1.):
    """an iron chair, looking right: the seat is 116 high"""
    with s.at(x,y,0,k): s.line([(-62,-118),(-70,-4)],12,0,0); s.line([(58,-118),(70,-4)],12,0,0); s.line([(-62,-118),(-86,-300),(-70,-320),(-58,-300)],12,0,0); [s.line([(-84+q*5,-210-q*30),(-60,-206-q*30)],8,0,0) for q in(0,1,2)]; s.shape([(-80,-128),(-70,-140),(70,-140),(80,-128),(70,-114),(-70,-114)],'#fbf6ea',8.5)
def pot9(s,x,y,k=1.,c='#6f9fae',i=None):
    with s.at(x,y,0,k): s.line([(-50,-66),(-86,-60),(-80,-22),(-48,-20)],11,0,0); s.shape([(46,-50),(80,-84),(96,-84),(70,-30),(46,-16)],c,8); s.shape([(-54,-40),(-40,-84),(40,-84),(54,-40),(36,-2),(-36,-2)],c,8.5); s.shape([(-34,-84),(0,-102),(34,-84)],c,8); s.ell(0,-108,9,9,c,7)
def bowl9(s,x,y,k=1.,r=0,lid=1): 
    with s.at(x,y,r,k): s.shape([(-40,-52,1),(40,-52,1),(34,-10),(16,0),(-16,0),(-34,-10)],'#f0b8a8',8.5); s.line([(-38,-34),(38,-34)],5,0,0)
def grp(X,Y,K,pr=True,cp=(196,-216),bw=True,sn_=True,cup9=True,i=0,snk=None,chair=True,lift=0.,cr=0):
    """what stands there: chair, table, the pot, her"""
    q=K/.5
    def B(s): chair and chr9(s,X-26*q,Y,.98*q)
    def F(s):
        tbl9(s,X+300*q,Y,q); pot9(s,X+330*q,Y-212*q,.8*q); bw and bowl9(s,X+246*q,Y-214*q,.62*q); 
        if cup9: cup(s,X+cp[0]*q,Y+cp[1]*q-lift*q,.52*q,'#e8b04a',steam=i,r=cr)
        if sn_: snl(X+470*q,Y-0*q,.44*q,1,*(snk or (None,0.,0)))(s)
    return B,F
def seat(mk,m,**k): return sitl(mk(),m,**k)
UPL=dict(kn=((250,212),(300,206)),ft=((238,0,0),(330,0,0)),drop=196)          # sitting properly
FEET=dict(kn=((250,330),(290,300)),ft=((560,420,-62),(500,428,-70)),drop=214,hx=(-30,30))  # not so properly
def seatk(t):
    f=lambda a,b:tuple(L3(p,q,t) for p,q in zip(a,b)); return dict(drop=UPL['drop']+(FEET['drop']-UPL['drop'])*t,kn=f(UPL['kn'],FEET['kn']),ft=f(UPL['ft'],FEET['ft']),hx=(-30,50-20*t))
def a2():
    """five o'clock. he has forgotten the sugar"""
    d=516; SIT,LK,UP_,OUT,FT_,BK,SIT2,SEE,SN1,LK2,SN2=22,60,112,160,176,268,318,372,392,424,436; K=.5
    def f(i):
        c=C(gl(i,(0,1560),(UP_+20,1560),(FT_+20,1690),(BK,1690),(SIT2+20,1610),(d,1640)),gl(i,(0,830),(FT_+20,815),(d,815)),gl(i,(0,1.0),(FT_+20,1.1),(BK,1.1),(SIT2+20,1.02),(SEE+10,1.16),(d,1.18))); G=scn(c)
        # him
        def him(mk,j,sh=0):
            """at his time j. gives fn, where the cup is"""
            M_=mk(); X,Y,q=M_.x,M_.y,M_.k/.5; cup_=None; hold=lambda dx,dy,a=-90:hs(M_,dx,dy,a,'fist',1)
            if j<SIT: t=S((j-6)/12.); dr=196*t+14*math.sin(math.pi*max(0,min(1,(j-16)/8.))); M_.dy=dr; f9=lambda a,b:tuple(L3(p,r,t) for p,r in zip(a,b)); m=pose(P(MH,eyes=ey(.5,.5,.5),x=dict(m='smile',cheek=.5)),hs(M_,-60,-250+90*t,70,'rest',-1),hs(M_,100,-330+110*t,40,'open',1)); return sitl(M_,m,dr,kn=f9(((-30,240),(60,240)),UPL['kn']),ft=f9(((-60,0,0),(60,0,0)),UPL['ft'])),None
            if j<UP_ or j>=SIT2:
                M_.dy=196
                if j<UP_:
                    t=S((j-SIT-8)/8.)*(1-S((j-UP_+8)/7.)); lo=S((j-LK)/6.); e=T(j,(0,ey(.4,.6,.4)),(SIT+12,ey(.6,.5,.45)),(LK+14,ey(.8,.8,.2)),(LK+30,ey(.9,.6,.0))); x=T(j,(0,dict(m='smile',cheek=.5)),(LK+4,dict(m='tight')),(LK+26,dict(m='sad',br=(8,0)))); cup_=(196+(70-196)*t*(1-.35*lo),-216-86*t+20*lo)
                else:
                    u=j-SIT2; t=S((u-6)/8.); e=T(j,(0,ey(.6,.6,.35)),(SIT2+30,ey(.4,.2,.5)),(SEE-14,ey(.9,.0,.45)),(SEE,ey(.95,-.1,.2)),(SN1-1,ey(.95,-.1,.0)),(LK2-20,ey(.0,.0,.3)),(LK2,ey(.0,.0,.6)),(LK2+8,ey(.95,-.1,.1)),(SN2+34,ey(.5,.3,.4))); x=T(j,(0,dict(m='smile',cheek=.7)),(SEE-4,dict(m='tight')),(SN1+4,dict(m='tight',br=(-6,12))),(SN2+34,dict(m='smile',cheek=.6))); cup_=(196+(100-196)*t,-216-70*t)
                ln=0 if j<SEE or j>LK2+60 else 0; wv=S((j-SN2-6)/6.)*(1-S((j-SN2-28)/6.)) if j>=SN2 else 0
                m=pose(P(MH,eyes=e,x=x),hs(M_,-70+20*wv,-180-250*wv,60-140*wv,'open' if wv>.1 else 'rest',-1),hold(cup_[0]-34,cup_[1]-18,0) if t>.05 else hs(M_,120,-190,20,'rest',1)); m=blink(j,m,40,SIT2+22,SN1+14); return sitl(M_,m,**UPL),cup_
            t=S((j-UP_)/10.); 
            if j<OUT+30:                                        # up, and out to the left
                w=max(0,j-UP_-10); f_,dy=_pc.wk(w,15,70,40); Xq=-w*13.5*M_.k/.5; N9=Mo(M_.x+Xq,M_.y,M_.k,0,1 if w<=0 else -1,dy if w else 196*(1-t)); m=P(MH,eyes=ey(.7,.2,.3),x=dict(m='smile'))
                if w<=0: f9=lambda a,b:tuple(L3(p,r,1-t) for p,r in zip(a,b)); return sitl(N9,m,196*(1-t),kn=f9(((-30,240),(60,240)),UPL['kn']),ft=f9(((-60,0,0),(60,0,0)),UPL['ft'])),None
                m=pose(m,hs(N9,-70-30*math.sin(w*.42),-200,70,'rest',-1),hs(N9,110,-250,-10,'open',1)); return him9(N9,m,f_),None
            w=max(0,SIT2-10-j); f_,dy=_pc.wk(-w,15,70,40); Xq=-w*13.5*M_.k/.5; N9=Mo(M_.x+Xq,M_.y,M_.k,0,1,dy if w else 0); m=P(MH,eyes=ey(.7,.3,.35),x=dict(m='smile',cheek=.9)); m=pose(m,hs(N9,-70+30*math.sin(w*.42),-200,70,'rest',-1),hs(N9,110,-276,0,'open',1)); bx,by=u9(N9,146,-262)
            if w<=0: t=S((j-SIT2+10)/10.); f9=lambda a,b:tuple(L3(p,r,t) for p,r in zip(a,b)); return sitl(N9,P(m,ar=None) if 0 else m,196*t,kn=f9(((-30,240),(60,240)),UPL['kn']),ft=f9(((-60,0,0),(60,0,0)),UPL['ft'])),None
            return him9(N9,m,f_,post=lambda s:bowl9(s,bx,by,.62*N9.k/.5),arms=('ar',)),None
        def rest_(mk,j):
            """and the other one, who stays where he is"""
            M_=mk(); t=S((j-FT_)/12.); sn1=S((j-SN1)/2.); rl=S((j-LK2+30)/10.)*(1-S((j-SN2)/2.)); t=t*(1-sn1)+.8*rl*sn1; b=S((j-FT_-6)/10.)*(1-sn1)+rl*.0; r=-16*t; jig=(5*math.sin(j*2.4)*math.exp(-(j-SN1)/5.) if j>=SN1 else 0)+(5*math.sin(j*2.4)*math.exp(-(j-SN2)/5.) if j>=SN2 else 0); drink=sm9(j,FT_+40,FT_+76,8.)*b
            N9=Mo(M_.x+jig,M_.y,M_.k,0,1); k=seatk(t); N9.dy=k['drop']; wag=9*math.sin(j*.22)*t; up9=S((j-UP_-3)/7.)*(1-S((j-UP_-14)/9.)); k['drop']-=76*up9; k['ft']=((k['ft'][0][0],k['ft'][0][1],k['ft'][0][2]+wag),(k['ft'][1][0],k['ft'][1][1],k['ft'][1][2]-wag*.7))
            m=P(MH); cp=None; m['head'].update(r=m['head'].get('r',0)-16*t)
            hl=hs(N9,-150,-400,-20,'open',-1,90); hu=hs(N9,-70,-180,60,'rest',-1)
            if drink>.02: cp=(150-70*drink,-250-110*drink); ar=hs(N9,cp[0]-34,cp[1]-18,0,'fist',1)
            elif sn1>0 and rl<.05: cp=(100,-286); ar=hs(N9,66,-304,0,'fist',1)
            else: ar=hs(N9,90,-170,20,'open',1)
            return sitl(N9,pose(m,hl if t>.45 else hu,ar),**k),cp,r,(12*t)
        A9=wr(XA,YA,K); fn,cp=him(A9,i); B_=lambda q:q(960,1000,KS)
        n=blink(i,nn(eyes=T(i,(0,dict(px=-.5,py=-.2,up=.4)),(LK+20,dict(px=-.6,py=-.3,up=.2)),(OUT-10,dict(px=-.8,py=.0,up=.4)),(FT_+4,dict(px=.7,py=-.4,up=.0)),(FT_+44,dict(px=.0,py=.0,up=.1)),(FT_+66,dict(px=.7,py=-.4,up=.3)),(BK+6,dict(px=-.8,py=-.1,up=.3)),(SEE,dict(px=-.6,py=-.4,up=.3)),(SN1,dict(px=.7,py=-.4,up=.2)),(SN2+10,dict(px=.0,py=.0,up=.45))),mouth='shut'),30,OUT+4,FT_+58,SIT2+30,SN2+26); sip=sm9(i,64,88)+sm9(i,FT_+50,FT_+64)*0+sm9(i,SN2+40,SN2+66); snk=(n,sip,i)
        stay=UP_-1<=i; bh=OUT+6<=i<SIT2-1; j9=max(0,i-5) if i<UP_ else i
        def SH(s):
            Bk,F_=grp(960,1000,KS,i=None,snk=(n,sip,None),bw=not(i>=UP_ and i<SIT2),cup9=False); Bk(s)
            if not stay: g9,c9=him(cn(),j9); cr=0
            else: g9,c9,cr,_=rest_(cn(),i)
            if stay and SN2+8<=i: g9,c9=him(cn(),i); cr=0
            if stay: 
                with s.at(960-40,1000-190,cr):
                    with s.at(-920,-810): g9(s)
            else: g9(s)
            F_(s); C9=c9 or (196,-216); cup(s,960+C9[0]*KU,1000+C9[1]*KU,.52*KU)
        L=bent(c,SH,XA,YA,K,gx=(OF)/H0,gy=140/H0,ln=.0,wk=1.1); Bk,F_=grp(XA,YA,K,i=i,snk=snk,bw=not(UP_+6<=i<SIT2),cup9=False)
        def FG(s): Bk(s); fn(s) if not bh or i>BK-30 else None; F_(s); C9=cp or (196,-216); cup(s,XA+C9[0],YA+C9[1],.52,'#e8b04a',steam=i)
        return pic(G,*L,c.L(FG),vign(.16))
    return d,f
def case9(s,x,y,k=1.,op=0.,r=0):
    """a suitcase. op: how far open"""
    with s.at(x,y,r,k):
        s.shape([(-96,-92,1),(96,-92,1),(100,0,1),(-100,0,1)],'#8a5a3a',8.5); 
        if op>.02: q=op; s.shape([(-96,-92,1),(96,-92,1),(110+20*q,-92-86*q,1),(-82+20*q,-92-86*q,1)],'#a8714a',8.5)
        else: s.line([(-26,-94),(-24,-118),(24,-118),(26,-94)],11,0,0); s.line([(-60,-90),(-60,-4)],6,0,0); s.line([(60,-90),(60,-4)],6,0,0)
def hat9(s,x,y,k=1.,r=0): 
    with s.at(x,y,r,k): s.shape([(-70,0),(-40,-12),(40,-12),(70,0),(40,8),(-40,8)],'#4a3c50',8); s.shape([(-44,-8,1),(-46,-60),(-20,-78),(24,-76),(46,-58),(44,-8,1)],'#4a3c50',8)
def a2b():
    """it packs"""
    d=258; UPR,CS,CUP_,HT_,LG1,LG2,GO,PLP=8,40,86,112,146,176,196,180; K=.5
    def f(i):
        c=C(gl(i,(0,1660),(GO+6,1680),(d,1790)),gl(i,(0,812),(40,770),(LG2-6,764),(LG2+16,716),(d,716)),gl(i,(0,1.14),(40,1.13),(LG2-6,1.12),(LG2+16,1.03),(d,1.03)),0,shake(i,LG2,9)); G=scn(c)
        A9=Mo(XA,YA,K,0,1,196); eat=sm9(i,20,60)+sm9(i,92,132); m=P(MH,eyes=T(i,(0,ey(.5,.4,.4)),(26,ey(.2,.0,.75)),(64,ey(-.2,-.4,.4)),(94,ey(.3,.1,.75)),(134,ey(-.4,-.4,.35)),(LG1+2,ey(.2,.7,.3)),(LG2,ey(0,0,.0)),(LG2+10,ey(.6,.8,.1)),(GO+24,ey(.95,-.1,.0))),x=T(i,(0,dict(m='smile',cheek=.8)),(LG1+2,dict(m='o')),(LG1+16,dict(m='tight')),(LG2,dict(m='o',br=(22,0))),(LG2+12,dict(m='wob')))); cx,cy=100+14*eat*0,-290-46*eat; m['head']['r']=m['head'].get('r',0)-8*eat
        tug=S((i-LG1+10)/8.)*(1-S((i-LG2)/2.)); rr=1.8*math.sin(i*1.3)*tug; A9.r=rr
        m=pose(m,hs(A9,-70,-180,60,'rest',-1),hs(A9,cx-34,cy-18,0,'fist',1)); m=blink(i,m,70,140); fn=sitl(A9,m,**UPL)
        n=blink(i,nn(eyes=T(i,(0,dict(px=.6,py=-.4,up=.3)),(CS+6,dict(px=.75,py=-.3,up=.0)),(HT_+10,dict(px=.0,py=.0,up=.0)),(LG1,dict(px=.7,py=-.3,up=.05)),(GO+16,dict(px=.8,py=-.3,up=.2)),(GO+40,dict(px=-.7,py=-.3,up=.2))),mouth='shut'),60,HT_+22,GO+44); snk=(n,sm9(i,14,34),i)
        # the other one: up, back straight, a suitcase from behind the flowers
        M_=Mo(960,1000,KS,0,1); st_=S((i-UPR)/9.); wx=0.
        def him9_(s):
            if i<UPR: M_.dy=196; sitl(M_,pose(P(MH),hs(M_,-70,-180,60,'rest',-1),hs(M_,66,-304,0,'fist',1)),**UPL)(s); return
            if i<UPR+9: t=st_; f9=lambda a,b:tuple(L3(p,r,1-t) for p,r in zip(a,b)); sitl(M_,pose(P(MH),hs(M_,-90,-190,60,'rest',-1),hs(M_,90,-300,0,'open',1)),196*(1-t),kn=f9(((-30,240),(60,240)),UPL['kn']),ft=f9(((-60,0,0),(60,0,0)),UPL['ft']))(s); return
            j=i-UPR-9; reach=sm9(i,CS-10,CS+14,6.); cp=sm9(i,CUP_-8,CUP_+16,6.); ht=S((i-HT_)/7.); bnd=reach*1.; 
            if i<CS-8: a=S(j/8.); m=pose(P(MH),hs(M_,-110-60*a,-300-190*a,-120,'fist',-1),hs(M_,130+40*a,-300-200*a,-60,'fist',1)); N9=Mo(960,1000,KS,-5*a,1)      # it stretches
            else: N9=Mo(960,1000,KS,0,1)
            if CS-8<=i: 
                la=hs(N9,-90,-190,60,'rest',-1); ra=hs(N9,100,-190,60,'rest',1)
                if reach>.02: la=hs(N9,-90-190*reach,-190-150*reach,180,'open',-1)
                if cp>.02: ra=hs(N9,100+90*cp,-200-40*cp,0,'fist',1)
                if ht>0 and i<GO+30: u=sm9(i,HT_,HT_+20,5.); ra=hs(N9,100+0*u,-190-330*u,-80*u+60*(1-u),'open',1) if u>.02 else ra
                if i>=HT_+22: la=hs(N9,-96,-170,90,'fist',-1)
                m=pose(P(MH),la,ra)
            ft=FT
            if i>=LG1-12:                                      # one leg, then the other
                a=S((i-LG1+12)/10.)*(1-S((i-LG1)/3.)); b=S((i-LG2+16)/14.)*(1-S((i-LG2)/3.)); N9.r=-9*a-13*b; ft=((820-60*a,1085),(980+20*a,1085-60*a)) if a>.02 else ((820+40*b,1085-60*b),(980+90*b,1085)); dy=0; m=pose(m,hs(N9,-96,-170,90,'fist',-1),hs(N9,60+0*b,-200-10*b,80,'fist',1))
            if i>=GO:
                w=i-GO; f_,dy=_pc.wk(w,16,66,38); N9=Mo(960+0,1000,KS,2,1,dy); tip9=sm9(i,GO+6,GO+26,5.); m=pose(P(MH),hs(N9,-96,-170,90,'fist',-1),hs(N9,90+20*tip9,-190-350*tip9,-70 if tip9>.3 else 60,'open',1)); mm(s,N9.x,N9.y,N9.k,1,m,f_,N9.r,dy=dy)
            else: mm(s,N9.x,N9.y,N9.k,1,m,ft,N9.r)
            if ht>0: q=(1-S((i-HT_)/8.)); tp=sm9(i,GO+6,GO+26,5.)if i>=GO else 0; hx,hy=u9(N9,-6,-640); hat9(s,hx+56*KU*tp,hy-75*KU*q-69*KU*tp,.84*KU,-8+30*tp+N9.r)
            if i>=HT_+22: X,Y=u9(N9,-104,-164); case9(s,X,Y+94*KU,.72*KU,0,3*math.sin(i*.4))
        X0=XA+OF; wx=0 if i<GO else 9.*(i-GO); CUPS=i<CUP_+4; cs=S((i-CS)/6.)
        def SH(s):
            Bk,F_=grp(960,1000,KS,i=None,snk=(n,sm9(i,14,34),None),cup9=False); Bk(s); F_(s); 
            if CUPS: cc=(100,-290-46*eat*0) if i<UPR else (190,-216); q=S((i-CUP_+6)/8.); xx,yy=960+cc[0]*KU,1000+cc[1]*KU; cup(s,xx+(960-156*KU-xx)*q,yy+(900-yy)*q-160*KU*math.sin(math.pi*q),.52*KU)
            if CS+2<=i<HT_+22: op=S((i-CS-10)/6.)*(1-S((i-CUP_-8)/6.)); case9(s,960-156*KU,1000-56*KU,.72*KU*(.3+.7*cs),op); None
        def S2(s): him9_(s)
        al=None; BB=dict(gx=OF/H0,gy=140/H0,ln=.0,wk=1.1)
        if i<LG2: L=bent(c,lambda s:(SH(s),S2(s)),XA,YA,K,**BB)
        else:
            L=bent(c,SH,XA,YA,K,**BB)+[onwall(c,S2,X0+wx,YG+0,.55,a=.60)] 
            # what's left of the thread between them
            u=(i-LG2)/7.
            if u<1: X1,Y1=X0-20,YG+4; L.append(c.L(lambda s:[s.line([(XA+(X1-XA)*(1-u)*q/5.,YA+(Y1-YA)*(1-u)*q/5.+10*math.sin(q*2+i)) for q in range(6)],16,0,1,c='#8a7f5a')]))
        Bk,F_=grp(XA,YA,K,i=i,snk=snk,cup9=False)
        def FG(s): Bk(s); fn(s); F_(s); cup(s,XA+cx,YA+cy,.52,'#e8b04a',steam=i,r=-16*eat)
        def FX(s):
            if LG2<=i<LG2+7: burst(s,X0-40,YG+4,70+14*(i-LG2),110+18*(i-LG2),9,7.,7)
        return pic(G,*L,c.L(FG),c.L(FX),vign(.16))
    return d,f
def a3():
    """and then he weighs nothing"""
    d=300; UP_,RUN,AIR,TURN,ST,TIE,GO=26,40,60,110,150,206,238; K=.5
    def f(i):
        c=C(gl(i,(0,1700),(RUN,1760),(TURN,2030),(d-40,2060),(d,2200)),gl(i,(0,745),(RUN,800),(TURN+10,690),(GO,660),(d,660)),gl(i,(0,1.0),(TURN,.92),(d,.92))); G=scn(c); L=[]
        # the shadow, going
        ws=max(0,i); xs=2150+15*ws; f_,dy=_pc.wk(ws,16,66,38); 
        if xs<3500: M8=Mo(960,1000,KS,3,1,dy); m8=pose(P(MH),hs(M8,-96,-170,90,'fist',-1),hs(M8,100+30*math.sin(ws*.39),-200,60,'rest',1)); L.append(onwall(c,lambda s:(mm(s,960,1000,KS,1,m8,f_,3,dy=dy),hat9(s,u9(M8,-6,-640)[0],u9(M8,-6,-640)[1],.84*KU,-6),case9(s,u9(M8,-104,-164)[0],u9(M8,-104,-164)[1]+94*KU,.72*KU,0,3*math.sin(i*.4))),xs,YG,.55))
        L+=bent(c,lambda s:[q(s) for q in grp(960,1000,KS,i=None,sn_=i<ST,snk=(None,0.,None),cup9=False)],XA,YA,K,gx=OF/H0,gy=140/H0,ln=0,wk=1.1)
        # him
        x=gl(i,(0,XA),(UP_,XA),(RUN,XA+20),(AIR,XA+230),(TURN,2030),(d,2060)); up=gl(i,(0,0),(RUN+4,0),(AIR,70),(TURN,400),(ST,440),(TIE,390),(GO,370),(d,380)); r=gl(i,(0,0),(RUN,8),(AIR,12),(TURN-14,14),(TURN+16,172),(TIE-4,186),(TIE+14,352),(GO,360),(d,350)); x+=0 if i<GO else (i-GO)*2.2
        bob=8*math.sin(i*.13)*S((i-TURN)/20.); hy=230; cxr,cyr=x,YA-up-hy+bob; rr=math.radians(r); X,Y=cxr-math.sin(rr)*hy*1.,cyr+math.cos(rr)*hy; M_=Mo(X,Y,K,r,1)
        e=T(i,(0,ey(.6,.8,.1)),(12,ey(.95,-.1,.0)),(AIR+8,ey(.5,.8,.0)),(TURN,ey(0,0,.0)),(TURN+34,ey(.2,-.6,.1)),(TIE+16,ey(.3,.7,.3)),(GO,ey(.95,.0,.1))); xx=T(i,(0,dict(m='wob')),(12,dict(m='o',br=(10,0))),(RUN,dict(m='grin',br=(0,-14))),(AIR+8,dict(m='o',br=(22,0))),(TURN+20,dict(m='wob',br=(12,0))),(TIE+14,dict(m='tight')),(GO,dict(m='grin',br=(0,-14)))); m=blink(i,P(MH,eyes=e,x=xx),TURN+50,TIE+30)
        if i<UP_: M_.dy=196; fn=sitl(M_,pose(m,hs(M_,-70,-180,60,'rest',-1),hs(M_,140,-330 if i>10 else -260,0,'open',1)),**UPL)
        elif i<RUN: t=S((i-UP_)/8.); f9=lambda a,b:tuple(L3(p,q,1-t) for p,q in zip(a,b)); fn=sitl(M_,pose(m,hs(M_,-110,-230,60,'open',-1),hs(M_,150,-330,0,'open',1)),196*(1-t),kn=f9(((-30,240),(60,240)),UPL['kn']),ft=f9(((-60,0,0),(60,0,0)),UPL['ft']))
        else:
            w=i-RUN; fst=1. if i<TURN-10 else .35 if i<TIE else .8; ph=w if i<TURN-10 else (TURN-10-RUN)+(i-TURN+10)*.3; f_,dy=_pc.wk(ph,12,96,80); sw=math.sin(ph*2*math.pi/12.); 
            fl=S((i-TURN+8)/10.)*(1-S((i-GO)/8.)); m=pose(m,hs(M_,-150-20*fl,-300-80*sw*(1-.6*fl)-90*fl,-150,'open',-1),hs(M_,170+10*fl,-300+80*sw*(1-.6*fl)-90*fl,-30,'open',1)); f_=[(a[0]+(b-a[0])*.5*fl,a[1]-16*fl) for a,b in zip(f_,(790,1010))]; fn=him9(M_,m,f_,dy=dy*.4)
        # her
        nx=gl(i,(0,XA+470),(ST-34,XA+470),(ST,1990),(GO,1990),(d,2130)); look=T(i,(0,dict(px=.7,py=-.2,up=.2)),(AIR,dict(px=.3,py=-.6,up=.1)),(TURN,dict(px=.3,py=-.9,up=.2)),(TURN+24,dict(px=.0,py=.0,up=.45)),(ST,dict(px=.0,py=-.9,up=.35)),(TIE+10,dict(px=.0,py=-.8,up=.4)),(GO+6,dict(px=.8,py=-.1,up=.3))); n=blink(i,nn(eyes=look,mouth='shut'),20,TURN+34,TIE+22); S_=Sn(nx,YA+30,.44,0,-1 if ST-30<=i else 1); thr=S((i-ST-14)/12.); hx,hy=nx-60*S_.flip*-1*-1+0,YA-90; 
        sock=M_.tip(m)
        hold=(nx+58,YA-104); an=S_.h(hold[0],hold[1],-80,'fist','af',1,50) if i>=ST-4 else None
        if ST+4<=i<ST+16: an=S_.h(nx+70,YA-104-90*math.sin((i-ST-4)/12.*math.pi),-80,'open','af',1,50)
        L.append(shad(lambda s:sn(s,P(n,af=None),960,1000,KS,S_.flip,cosy_=False,sh=False),aff(c,nx,YA+30,.55*.8/KS,-.17*.8/KS,.95*.8/KS),.5)) if i>=ST else None
        Bk,F_=grp(XA,YA,K,i=i,snk=(n,0.,i),sn_=i<ST-30,cup9=False)
        end=(sock[0],sock[1]+6); st0=hold
        def FG(s):
            Bk(s); F_(s); 
            if i<RUN: fn(s)
            cz=max(0,i-10); cup(s,XA+150+cz*.9,YA-250-cz*1.5-10*math.sin(i*.1),.52,'#e8b04a',steam=i,r=10*math.sin(i*.07))
            if i>=ST-30: sn(s,P(n,af=an) if an else n,nx,YA+30,.44,S_.flip,cosy_=False,sh=False)
        def TP(s):
            if i>=ST+10:
                u=S((i-ST-10)/14.); ex,ey_=lp2(st0,end,u); q=(1-S((i-ST-34)/14.)); mx,my=(st0[0]+ex)/2+60*q*math.sin(i*.5),(st0[1]+ey_)/2+90*q; s.line([st0,(mx,my),(ex,ey_)],7,0,0); s.line([st0,(mx,my),(ex,ey_)],3,0,0,c='#f4e6c8')
                if u>=.99: s.ell(ex,ey_,11,9,'#f4e6c8',5); s.line([(ex,ey_),(ex-16,ey_+16)],5,1,1); s.line([(ex,ey_),(ex+16,ey_+14)],5,1,1)
            if i>=RUN: fn(s)
        return pic(G,*L,c.L(FG),c.L(TP),vign(.16))
    return d,f
SHOTS=[a1,a1b,a1c,a2,a2b,a3]
