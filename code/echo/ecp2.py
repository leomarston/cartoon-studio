"""THE ECHO b: up there"""
from ecb import *
from ecb import _pc
from ecp1 import rucks,snk9,lerp9,lampo,callp
from ec_bg import ST9
def potk(s,x,y,r,kind,k=1.):
    with s.at(x,y,r,k):
        if kind==0: s.shape([(-60,-40,1),(60,-40,1),(52,36),(-52,36)],'#8fb4c4',8.5); [s.line([(q*60,-24),(q*86,-20),(q*82,4),(q*58,2)],8,0,0) for q in(-1,1)]
        elif kind==1: pan(s,-90,0,0,.62)
        elif kind==2: s.line([(-90,0),(30,0)],14,0,0); s.line([(-90,0),(30,0)],6,0,0,c='#d8dfe4'); s.shape([(24,-26,1),(84,-26,1),(76,24),(32,24)],'#d8dfe4',7.5)
        elif kind==3: kettle(s,0,60,.7)
        else: s.shape([(-70,-10),(70,-10),(60,14),(-60,14)],'#e8b04a',8); s.ell(0,-18,11,10,'#e8b04a',6)
def b1():
    """not a sound"""
    d=392; SL=132; BT=214
    def f(i):
        i=tw(i); G=None; stp_=[(x+70,y) for x,y in ST9]
        # up, step by step; then the one that isn't there
        def at(u): u=max(0,min(7.99,u)); j=int(u); q=S(u-j); a,b=stp_[j],stp_[j+1]; return a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q-60*math.sin(math.pi*q)
        up1=gl(i,(0,1.0),(SL,5.0),two=False) if i<SL else 5.; fall=SL+18<=i<BT; X,Y=at(up1); r=0; ff=0.
        if i>=SL+18: ff=min(1.,(i-SL-18)/float(BT-SL-18)); a=stp_[5]; b=(330,3520); X,Y=a[0]-60-(a[0]-60-b[0])*ff-0*math.sin(math.pi*ff),a[1]+(b[1]-a[1])*ff**1.7-60*math.sin(math.pi*min(1,ff*2.4)); r=-ff*900 if ff<1 else -90
        g9=i-BT; up2=gl(i,(BT+96,0.2),(d,2.6)) if i>=BT+96 else 0
        if g9>=74: X,Y=(330,3490) if i<BT+96 else at(up2); r=0
        c=C(X+180,(Y-250) if not fall else Y-120,.86) if i<SL+18 or fall else C(gl(i,(BT,510),(BT+90,560),(d,1180)),gl(i,(BT,3400),(BT+90,3200),(d,2620)),gl(i,(BT,.86),(BT+40,1.0),(BT+96,1.0),(d,.8)))
        if fall and ff<1: c=C(X+180,Y-120+40*math.sin(i*.8),.86)
        G=c.bg('sky1',.05,-160,-180,1.2); c.cut(G,'far1',.12,-140,560,.85); c.cut(G,'crag',1.,0,0,1.); c.cut(G,'crest',1.,-700,3390,1.); F=[]; 
        moving=i<SL or i>=BT+96; per=22; f_,dy=_pc.wk(i,per,60,52); slip=SL<=i<SL+18; 
        if not(fall) and not(0<=g9<74):
            sh9=S((i-SL)/8.)*slip; M_=wr(X,Y,.46,1)(dy if moving else 0,(5 if moving else 0)-26*sh9); m=P(MH,eyes=ey(.8,-.3,.2) if not slip else ey(-.8,.7,0),x=dict(m='tight' if not slip else 'wob')); w=30*math.sin(i*2*math.pi/per); m=pose(m,hs(M_,-60-w-80*sh9,-240-260*sh9,40,'fist' if not slip else 'open',-1),hs(M_,130+w,-300-150*sh9,-20,'fist' if not slip else 'open',1)); feet=f_ if moving else ((820-120*sh9,1085-40*sh9),(980-200*sh9,1085-90*sh9)) if slip else FT
            def F1(s): rucks(s,M_); mm(s,M_.x,M_.y,M_.k,1,m,feet,M_.r,dy=M_.dy); q=u9(M_,-150,-478); snk9(q[0]+20,q[1]+8,i,(.6,-.5,.3) if not slip else (-.4,.7,0),None,K=.32,flip=-1,bk=(40,100))(s) if not slip else snk9(stp_[5][0]+80,stp_[5][1]-6,i,(-.6,.7,0),None,K=.32,flip=1)(s)
            F.append(F1)
            if i>=SL and i<SL+18: j=i-SL; F.append(lambda s:[s.shape([(X-60+q*34+dx,Y+j*j*.9+q*9),(X-44+q*34+dx,Y-18+j*j*.9+q*9),(X-26+q*34+dx,Y+j*j*.9+q*9),(X-44+q*34+dx,Y+14+j*j*.9+q*9)],'#8fa0bd',6) for q,dx in((0,-8),(1,-20),(2,4))])
        elif fall:
            M_=Mo(X,Y+230*0,.46,r,1,0); m=pose(P(MH,eyes=ey(0,0,0),x=dict(m='o',es=1.2)),hs(M_,-190,-420+40*math.sin(i),-60,'open',-1),hs(M_,190,-420-40*math.sin(i),-120,'open',1))
            def F2(s): 
                a=math.radians(r); mm(s,X+240*math.sin(a)*-1*.0-math.sin(-a)*0,Y,.46,1,m,((760,1050),(1040,1070)),r,dy=0); [potk(s,X-160+q*90+60*math.sin(i*.5+q*2),Y-330-60*q+90*math.cos(i*.35+q*1.7),i*(17+q*5),q,.8) for q in range(5)]
            F.append(F2)
        if i>=BT:
            j=g9; P0=((-250,8,20),(120,14,-160),(330,4,30),(470,10,185),(-120,2,4)); 
            def F3(s):
                shg(s,340,3496,230,20)
                for q,(dx,dy9,a_) in enumerate(P0):
                    t9=j-4-q*7
                    if t9<0: Yy=3480-dy9+t9*60; ro=i*20
                    else: h=max(0,90*math.exp(-t9/9.)*abs(math.cos(t9*.35))); Yy=3480-dy9-h-20; ro=a_+(1-min(1,t9/26.))*200*math.cos(t9*.5)
                    if q==4 and t9>=0 and j<74: ro=8*math.sin(t9*.9)*math.exp(-t9/22.); Yy=3478
                    if Yy>2300: potk(s,340+dx,Yy,ro,q,.8)
                    if 0<=t9<10 and q!=4: [s.line([(340+dx+z*70,3440-z*z*8),(340+dx+z*104,3420-abs(z)*20)],6,0,1) for z in(-1,1)]
                if j<74:
                    S_=wr(520,3496,.46,1)(0,0); w9=S((j-44)/14.)
                    # flat on his back; only the feet and the antlers know it
                    M_=Mo(560,3440,.46,-86,1,0) if j<44 else Mo(420,3496,.46,0,1,205); e=ey(0,0,0) if j<22 else ey(.7,-.5,.1); m=pose(P(MH,eyes=e if j<44 else ey(-.6,.3,.1) if j<58 else ey(0,0,.35),x=dict(m='wob' if j<44 else 'o' if j<60 else 'tight')),*( (hs(M_,-150,-300,60,'open',-1),hs(M_,190,-330,-20,'open',1)) if j<44 else (hs(M_,-110,-60,80,'rest',-1),hs(M_,80,-360+205*0,-70,'open',1))))
                    if j<44: mm(s,M_.x,M_.y,M_.k,1,m,FT,M_.r,dy=0)
                    else: sitl(M_,m)(s)
                    sy_=3490-900*(1-S(j/20.))*0; snk9(150,3492,i,(-.6,.0,.35) if j<30 else (-.4,.2,.25),None,K=.38,flip=-1,bk=(BT+34,))(s)
                    if j>=20:                                            # the lid goes on turning, for a long time. one can see that
                        pass
            F.insert(0,F3)
        sh_=shake(i,BT,16); return pic(G,*[c.L(q) for q in F],vign(.14),sh=sh_)
    return d,f
def things(i,marmot=1,sleep=1,skip=(),ch=1,left=()):
    """what stands about up there"""
    def f(s):
        if ch: umpc(s,1080,CGY-6,.86)
        heap(s,2150,CGY+40,1.25,240,330,44,3,i); heap(s,1640,CGY+20,1.1,170,190,28,8,i); bask(s,1360,CGY+60,1.,7,4,i)
    return f
CGY=1180
def netc(s,bul=(0,0),w=4.6): netq(s,(700,CGY+110),(712,CGY+300),(596,CGY-120),(604,CGY+34),bul,w=w)
def b2():
    """clay, white lines, a net"""
    d=310
    def f(i):
        i=tw(i); c=C(gl(i,(0,830),(70,830),(210,2180),(d,2240)),gl(i,(0,1010),(210,1000),(d,1030)),gl(i,(0,.98),(70,.98),(210,.90),(d,1.12))); G=crt(c); up=S((i-16)/16.)*.42+S((i-46)/12.)*.58; M_=wr(420,CGY+190+470*(1-up),.5,1)(0,0); m=pose(P(MH,eyes=T(i,(0,ey(.8,-.3,.3)),(44,ey(.8,.0,.02))),x=dict(m='tight' if i<46 else 'o')),hs(M_,40,-420+470*0-20,-10,'open',-1) if 0 else hs(M_,30,-250+60*(1-up),0,'rest',-1),hs(M_,150,-250+60*(1-up),0,'rest',1))
        def Fb(s): things(i)(s)
        def F(s):
            netc(s); q=u9(M_,-6,-436); 
            deckc(s,2716,CGY+140,1.45); marm(s,2690,CGY+76,.98,1,i,dict(px=0,py=0,up=.98),'O' if (i%48)<20 else 'flat',r=14,down=.4,feet=((60,-30),(120,-46)),R=(-90,-70),sq=.10*math.sin(i*2*math.pi/48.))
            u=(i%48)/48.; zzz(s,2720+60*u-150*u*u,CGY-330-120*u,.3+.5*u,10*math.sin(i*.1),i=i) if i%48<44 else None; [zzz(s,2560-q*76,CGY+100+(q%2)*20,.62,q*20,i=i) for q in range(5)]
        def F0(s): rucks(s,M_); mm(s,M_.x,M_.y,M_.k,1,m,FT,0,dy=0); q=u9(M_,-150,-478); snk9(q[0]+20,q[1]+8,i,(.7,.0,.2) if i>40 else (.6,-.5,.3),None,K=.36,flip=-1,bk=(60,))(s)
        # he comes up behind the edge: the clay is in front of him
        L=[c.L(Fb)]; ed=g(lambda G9:edge9(G9,c))
        return pic(G,c.L(F0),ed,*L,c.L(F),vign(.14))
    return d,f
def edge9(G,c):
    """the shelf again, in front of whoever is climbing up"""
    h=memo(('edge',),lambda:tb(kb('court'))[CGY-6:,:].copy()); k='ec:courtlow'; td_cast._b.setdefault(k,np.ascontiguousarray(h)); c.cut(G,k,1.,0,CGY-6,1.); return G
# ------------------------------------------------------------------ poses that have a racket in them
from fsp4 import kp,do9
def key_(t,*K9,sp=6.):
    """from pose to pose, everything in them that is a number"""
    cur=K9[0][1]; prev=None; t0=0
    for a,p in K9:
        if t>=a and p is not cur: prev,cur,t0=cur,p,a
    if prev is None: return cur
    q=(t-t0)/float(cur.get('sp',sp)); u=S(q)+(.10*math.sin((q-1)*2.2)*math.exp(-(q-1)*1.1) if q>1 else 0); o=dict(cur)
    def mx(a,b): return tuple(mx(x,y) for x,y in zip(a,b)) if isinstance(b,tuple) else a+(b-a)*u
    for k in cur:
        if k=='sp' or isinstance(cur[k],str): continue
        o[k]=mx(prev.get(k,{'bl':60,'br':60,'k9':1.}.get(k,0) if not isinstance(cur[k],tuple) else cur[k]),cur[k])
    for k in prev:
        if k not in cur and k not in('sp',) and not isinstance(prev[k],(str,tuple)): o[k]=mx(prev[k],{'bl':60,'br':60}.get(k,0))
    return o
FW=((800,1085,0,0),(1010,1085,0,0))
RDY=kp(l=(60,-250,20),r=(120,-250,-30),lh='fist',rh='fist',f=FW,dy=34,rot=5,ra=22)
BACK=kp(l=(130,-330,-20),r=(-160,-330,120),lh='open',rh='fist',f=FW,dy=22,rot=-10,hr=4,ra=-70)
HIT=kp(l=(-120,-260,60),r=(214,-320,-10),lh='open',rh='fist',f=((770,1085,0,0),(1050,1085,0,0)),dy=16,rot=14,hr=-6,ra=62,sp=2.)
FOLW=kp(l=(-110,-240,60),r=(-30,-420,-120),lh='open',rh='fist',f=((770,1085,0,0),(1050,1085,0,0)),dy=10,rot=10,ra=-96,sp=4.)
SMU=kp(l=(150,-520,-70),r=(-70,-520,-110),lh='open',rh='fist',f=((790,1040,0,0),(960,1070,0,0)),up=120,rot=-14,hr=-6,ra=-40)
SMH=kp(l=(-120,-300,60),r=(210,-420,-30),lh='open',rh='fist',f=((760,1040,0,0),(900,1060,0,0)),up=110,rot=18,ra=70,sp=2.)
LOWB=kp(l=(130,-280,0),r=(-130,-150,120),lh='open',rh='fist',f=((770,1085,0,0),(1070,1085,0,0)),dy=70,rot=6,ra=-120)
LOWH=kp(l=(-150,-250,60),r=(230,-130,20),lh='open',rh='fist',f=((740,1085,0,0),(1080,1085,0,0)),dy=80,rot=12,ra=100,sp=2.)
STD=kp(l=(-90,-190,60),r=(100,-200,90),lh='rest',rh='fist',f=FT and ((820,1085,0,0),(980,1085,0,0)),ra=150)
def pl9(X,Y,K,p,m=None,flip=-1,band=1,rk=1,hole=0,post=None,rrk=1.):
    """him with the racket. gives fn, Mo, m, and where the middle of the strings is"""
    _,M_,m=do9(X,Y,K,p,m,flip); hx,hy=u9(M_,p['r'][0],p['r'][1]); a=(p.get('ra',0)+p['rot'])*flip; q=K/.5*.92*rrk; b=math.radians(a); C9=(hx+250*q*math.sin(b),hy-250*q*math.cos(b))
    def po(s): band and hband(s,m,M_); rk and rack(s,hx,hy,a,q,hole); post and post(s)
    return him9(M_,m,p['f'],post=po,arms=('ar',) if rk else ()),M_,m,C9
def chair_(i,e=(.6,.1,.35),sip=0.,n=None,hand=None,bk=(60,),flip=1):
    """her, up there"""
    def f(s):
        snl(1080,CGY-6-468,.40,flip,nn(eyes=dict(px=e[0],py=e[1],up=.98 if any(b<=i<b+4 for b in bk) else e[2]),mouth='shut'),sip,i)(s) if hand is None else snk9(1080,CGY-6-468,i,e,hand,'open',K=.40,bk=bk,flip=flip)(s)
    return f
XH=1600
def b3():
    """there it is. there it goes"""
    d=348; FND=62; EAT=112; GLP=136; B=186; SEC=262
    def f(i):
        i=tw(i); c=C(gl(i,(0,1560),(FND,1540),(B-10,1540),(B+34,1160),(SEC-20,1160),(SEC+10,1330),(d,1330)),gl(i,(0,1000),(B,960),(d,980)),gl(i,(0,1.02),(FND,1.1),(B-10,1.1),(B+34,.86),(SEC-20,.86),(SEC+10,1.12),(d,1.14))); G=crt(c); X,Y=1400,CGY+190; hv=(X+190,Y-300)
        if i<FND: # he digs. things fly out behind him
            u=i*.55; M_=wr(X,Y,.5,1)(20,16); m=pose(P(MH,head=dict(r=14),eyes=ey(.8,.7,.1),x=dict(m='tight')),hs(M_,120+50*math.sin(u),-170-60*math.cos(u),20,'open',-1),hs(M_,190+50*math.sin(u+3.1),-170-60*math.cos(u+3.1),20,'open',1)); hold=None
        elif i<EAT: j=i-FND; up=S(j/8.); hug=S((j-22)/8.); M_=wr(X,Y,.5,1)(0,-4*up+5*math.sin(j*.35)*hug); hold=(X+lerp9(190,120,hug),Y-lerp9(170,420,up)+66*hug,.80); m=pose(P(MH,head=dict(r=-6*up+14*hug),eyes=ey(.7,-.2,.0) if j<24 else ey(0,0,.98),x=dict(m='smile' if j>6 else 'o',cheek=.9,blush=hug>.5)),*[M_.h(hold[0]+q*70,hold[1]+14,(0 if q<0 else 180),'open',-1 if q<0 else 1,1,50) for q in(-1,1)])
        elif i<GLP: j=i-EAT; u=S(j/10.); M_=wr(X,Y,.5,1)(0,-6); m=P(MH,head=dict(r=-10),open=96*S(j/5.)*(1-S((j-14)/5.)),eyes=ey(0,0,.98),x=dict(jaw=.4,m=None if j<18 else 'tight',cheek=.9)); mx,my=mouth9(M_,m,110,250); hold=(lerp9(X+120,mx,u),lerp9(Y-290,my,u),.72*(1-.8*S((j-8)/9.))); hold=None if j>=18 else hold; m=pose(m,hs(M_,-40,-330,-20,'open',-1),hs(M_,170,-380,-60,'open',1))
        elif i<SEC: 
            M_=wr(X,Y,.5,-1 if i>=GLP+24 else 1)(0,0); hold=None
            if i<GLP+24: j=i-GLP; m=pose(P(MH,eyes=ey(0,0,.98) if j<10 else ey(.2,-.4,.05),x=dict(m='tight' if j<10 else 'smile',cheek=.9 if j>=10 else 1.2)),hs(M_,-60,-230,20,'open',-1),hs(M_,70,-230-10*math.sin(j*.5),160,'open',1))
            elif i<B+18: m,u,o=callp(i,M_,B,GLP+26); 
            else: j=i-B-18; k=S((j-24)/5.); s2=S((j-40)/4.); m=pose(P(MH,head=dict(r=8*s2),eyes=ey(.8,-.3,.15) if j<22 else ey(.8,-.2,.0) if j<42 else ey(0,0,.98),x=dict(m='smile' if j<20 else 'o' if j<30 else 'wob',cheek=.8 if j<20 else 0)),hs(M_,-90,-190,60,'rest',-1),hs(M_,lerp9(120+30*math.sin(j*.7)*(1-k),110,k) if j>=0 else 90,lerp9(-440,-330,k),lerp9(-60,-100,k),'open',1))
        else:
            j=i-SEC; X2=1310; M_=wr(X2,Y,.5,-1)(0,0); g2=S((j-18)/8.); done=j>=30; m=P(MH,open=90*S((j-14)/4.)*(1-S((j-26)/4.)),eyes=ey(.7,.4,.1) if j<14 else ey(0,0,.98) if j<34 else ey(.7,.2,.0),x=dict(jaw=.3 if not done else 0,m=None if 14<=j<30 else 'tight',cheek=.8 if done else 0)); mx,my=mouth9(M_,m,120,250); h0=(1130,Y-330); hold=(lerp9(h0[0],mx,g2),lerp9(h0[1],my,g2)-60*math.sin(math.pi*g2),.6*(1-.8*S((j-20)/8.))) if j<30 else None; cv=S((j-32)/4.); m=pose(m,hs(M_,lerp9(-90,110,cv),lerp9(-190,-352,cv),lerp9(60,0,cv),'rest' if cv<.3 else 'open',-1),hs(M_,lerp9(96,150,cv),lerp9(-190,-350,cv),lerp9(100,-170,cv),'rest' if cv<.3 else 'open',1))
        def F(s):
            things(i)(s); netc(s); shg(s,M_.x,Y+4,180)
            i<FND and [ (lambda t,q:KIND[('bark','cuck','achoo','wah','cock','cowd')[q%6]](s,X+150-420*t-60*(q%3),Y-190-560*t*(1-t)*1.4+40*t,.5,q*70+t*500,i=i))(((i+q*9)%36)/36.,q+((i+q*9)//36)*4) for q in range(4) if i+q*9>=12]
            mm(s,M_.x,M_.y,M_.k,M_.flip,m,FT,M_.r,dy=M_.dy)
            if hold: moo(s,hold[0],hold[1],hold[2],6*math.sin(i*.3),.2*math.sin(i*.5),i=i); [M_.sl(s,m[a]) for a in('al','ar')]
            if i<SEC: snk9(1120,Y+10,i,(-.7,-.2,.4) if i<B+44 else (0,0,.5),None,K=.42,flip=-1,bk=(40,130,B+50))(s)
            else: snk9(1060,Y+10,i,(-.6,-.2,.35),(1130,Y-250) if j<20 else None,'open',K=.44,flip=-1,ha=-60,bk=(SEC+60,))(s)
            if B<=i<B+16: mx,my=mouth9(M_,m); u=(i-B)/16.; moo(s,mx-(30+150*S(u*1.4)),my-20*u,.12+.7*S(u*1.8),-8*math.sin(i*.4),.4*math.sin(i*.7),i=i)
        L=[c.L(F)]
        if B+16<=i<B+62: q=lambda jj:(lambda t:arcp(t,c.p(X-330,Y-430),(-80,760),260))(((jj-B-16)/46.)**1.1); t=(i-B-16)/46.; a,b=q(i),q(max(B+16,i-2)); L.append(lambda s:fly9(s,'moo',(a,b),(.85-.6*t)*c.z,i,-10*math.sin(i*.2)))
        return pic(G,*L,vign(.14))
    return d,f
def b4():
    """how it goes"""
    d=430; Q=dict(ARM=44,BK=84,LOOK=136,BND=186,RCK=246,SIT=300)
    def f(i):
        i=tw(i); a=Q; c=C(gl(i,(0,2250),(a['LOOK'],2250),(a['BND'],2190),(a['SIT'],2190),(a['SIT']+40,1760),(d,1700)),gl(i,(0,1040),(a['SIT'],1010),(a['SIT']+40,960),(d,960)),gl(i,(0,1.12),(a['BND'],1.16),(a['SIT'],1.1),(a['SIT']+40,.80),(d,.82))); G=crt(c); Y=CGY+190; MX,X=2440,2010; j=i
        # the marmot
        R=(-150,-130); L_=None; e=dict(px=0,py=0,up=.98); mo_='flat'; hr=0.; bw=0
        if i<a['ARM']: up=S((i-12)/6.); e=dict(px=-.7*up,py=-.1*up,up=.98-.5*up if i<26 else .3); hr=0
        elif i<a['BK']: j=i-a['ARM']; R=(60-10*math.sin(j*.7)*(j<26),-170) if j>6 else lp2((-150,-130),(60,-170),S(j/6.)); e=dict(px=.4,py=.6,up=.35) if j<22 else dict(px=-.7,py=-.2,up=.3); mo_='sad'; bw=4
        elif i<a['LOOK']: j=i-a['BK']; R=lp2((-150,-130),(-170,-300),S((j-4)/6.)) if j<24 else (-150,-150); e=dict(px=-.8,py=-.3,up=.2) if j<20 else dict(px=0,py=.7,up=.3) if j<32 else dict(px=-.6,py=0,up=.45); mo_='o' if 16<j<24 else 'sad'
        elif i<a['BND']: j=i-a['LOOK']; e=dict(px=-.7,py=gl(j,(0,.8),(12,.8),(34,-.9)),up=.1); hr=gl(j,(8,6),(34,-14)); mo_='flat' if j<36 else 'smile'; R=(-150,-130) if j<20 else (-60,-300)
        elif i<a['RCK']: j=i-a['BND']; e=dict(px=-.7,py=-.7,up=.15); R=lp2((-60,-300),(-330,-520),S((j-6)/8.)) if j<30 else lp2((-330,-520),(-150,-130),S((j-30)/8.)); mo_='flat' if j<30 else 'smile'
        else: j=i-a['RCK']; e=dict(px=-.7,py=-.5,up=.2); R=lp2((-150,-130),(-260,-250),S(j/8.)) if j<30 else (-150,-130); mo_='smile'
        sit=i>=a['SIT']+16; MX2=MX+(230 if sit else 0)
        # him
        bnd=S((i-a['BND']-14)/3.); wob=8*math.sin((i-a['BND']-22)*1.1)*math.exp(-max(0,i-a['BND']-22)/7.)*(i>=a['BND']+22); rk=i>=a['RCK']+10
        if i<a['RCK']: p=kp(l=(-90,-190,60),r=(96,-190,100),rot=0); m=P(MH,head=dict(r=wob),eyes=ey(.7,.1,.3) if i<a['ARM'] else ey(.7,.1,.45) if i<a['LOOK'] else ey(.6,.5,.2) if i<a['BND']+12 else ey(0,-.9,.0),x=dict(m='smile' if i<a['ARM'] else 'sad' if i<a['LOOK'] else 'wob' if i<a['BND']+30 else 'smile',tall=.3*math.sin((i-a['BND']-22)*.9)*math.exp(-max(0,i-a['BND']-22)/6.)*(i>=a['BND']+22)))
        elif i<a['SIT']: j=i-a['RCK']; p=key_(j,(0,kp(l=(-90,-190,60),r=(96,-190,100),ra=20)),(4,kp(l=(-90,-190,60),r=(170,-280,0),rh='fist',ra=10)),(22,kp(l=(150,-420,-20),r=(110,-230,0),lh='point' if 0 else 'open',rh='fist',ra=16,rot=2))); m=P(MH,eyes=ey(.8,-.1,.1) if j<22 else ey(.8,-.4,.05),x=dict(m='o' if j<22 else 'smile',cheek=.8))
        else: j=i-a['SIT']; p=key_(j,(0,kp(l=(-90,-190,60),r=(110,-230,0),rh='fist',ra=16)),(56,RDY)); p=dict(p); p['rot']=p['rot']+(5*math.sin(j*.3) if j>66 else 0); m=P(MH,eyes=ey(.7,-.1,.3) if j<56 else ey(.9,-.1,.2),x=dict(m='tight' if j>56 else 'smile',br=(8,-10) if j>60 else (0,0)))
        fl=1 if i<a['SIT']+44 else -1; Xh=X if i<a['SIT']+20 else gl(i,(a['SIT']+20,X),(a['SIT']+52,1620)); wk9=a['SIT']+20<=i<a['SIT']+52
        if wk9: f_,dy=_pc.wk(i,18,70,40); p=dict(p); p['f']=f_; p['dy']=dy; fl=-1
        fn,M_,m2,C9=pl9(Xh,Y,.5,p,m,fl,band=0,rk=rk)
        def F(s):
            things(i)(s); shg(s,Xh,Y+4,180); deckc(s,MX+230,Y+4,1.3) if not sit else None; 
            if sit: deckc(s,MX2,Y+4,1.45); marm(s,MX2-26,Y-60,.98,1,i,e,'smile' if i<d-30 else 'o',R=(-120,-120) if i<d-34 else (-140,-370),r=10,down=.4,feet=((60,-30),(120,-46)))
            else: shg(s,MX,Y+4,150,18); marm(s,MX,Y,.98,1,i,e,mo_,R=R if not(a['BND']<=i<a['BND']+36 or a['RCK']<=i<a['RCK']+14) else (-150,-130),hr=hr,brow=bw)
            fn(s)
            if bnd>=1 or i>=a['BND']+18: hband(s,m2,M_); rk and (rack(s,*u9(M_,p['r'][0],p['r'][1]),(p['ra']+p['rot'])*fl,.92),M_.sl(s,m2['ar']))
            j=i-a['BND']
            if 0<=j<18: # the band, wide open, on its way down over the antlers
                y=Y-lerp9(640,470,S(j/12.)); w9=150+30*math.sin(j*.9); [s.line([(X-w9,y+6),(X,y+26+q*2),(X+w9,y+6)],z,0,0,**({'c':cc} if cc else {})) for q,z,cc in((0,44,None),(0,30,WHT),(0,8,'#c84a44'))]
                limb(s,[(MX-88,Y-222),(MX-150,Y-380),(X+w9+10,y+6)],'#b98c5e',34); s.ell(X+w9+10,y+6,23,21,'#8a6240',7.5)
            if 18<=j<30: tick9(s,X+20,Y-430,(j-18)/12.,1.,r0=90)
            if a['RCK']<=i<a['RCK']+12: jj=i-a['RCK']; u=S(jj/9.); q=(MX-190-60*u,Y-240-30*u); rack(s,q[0],q[1],10,.92); limb(s,[(MX-88,Y-222),(MX-130,Y-210),q],'#b98c5e',34); s.ell(q[0],q[1],23,21,'#8a6240',7.5)
            if a['BK']+4<=i<a['LOOK']-6: # one arrives. nobody's there for it
                t=(i-a['BK']-4)/14.; bx,by=arcp(min(1,t),(1500,760),(MX-60,Y-330),130) if t<1 else (MX-60-(i-a['BK']-18)*7,Y-330+min(300,(i-a['BK']-18)**2*1.3)); bark(s,bx,by,.62,i*14 if t<1 else 40,i); t>=1 and tick9(s,MX-60,Y-330,(i-a['BK']-18)/9.,.8)
            i>=a['SIT']-10 and chair_(i,(.6,.1,.35),sm9_(i,d-60,d-30))(s)
            netc(s)
        return pic(G,c.L(F),vign(.14))
    return d,f
def lp2(a,b,t): return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
def sm9_(i,a,b,r=7.): return S((i-a)/r)*(1-S((i-b+r)/r))
SHOTS=[b1,b2,b3,b4]
