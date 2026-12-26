"""smileb.py: the second half of "Don't Smile": feet, a squeak, a laugh, a bead."""
from smile import *
import smile as A
from smile import _BM
def one(w): return MB if w=='b' else (lambda w_=15.,o=0.,c=0.,x=0.,tee=0.,wob=0.:ME_(w_,o,c,x,tee,wob))
E8=lambda t,f=0.:(t-DANCE)*pi/8.+f
def feet(w,t):
    """what they do down there while nobody looks"""
    on=clamp((t-DANCE)/4.)*(1 if t<FRZ else 0)+(clamp((t-DAN2)/4.) if DAN2<=t<SQK else 0);a=E8(t);s,c_=sin(a),cos(a);L,R=FT[w]
    if t>=SQK: on=1;a=E8(SQK);s,c_=sin(a),cos(a)
    if w=='b': u=max(0,s);v=max(0,-s);l=(-22*u,-30*u,-.5*u);r=(22*v,-30*v,.5*v)
    elif w=='ketut': l=(-16*s,-16*abs(s),.5*s);r=(-16*s+0,-16*abs(c_),.5*s)
    elif w=='esi': s2=sin(2*a);l=(-14*max(0,s2),-24*max(0,s2),-.8*max(0,s2));r=(14*max(0,-s2),-24*max(0,-s2),.8*max(0,-s2))
    else: l=(-20*max(0,c_),-10*abs(s),-.55*c_);r=(20*max(0,c_),-10*abs(s),.55*c_)
    f=lambda P,d:(P[0]+d[0]*on,P[1]+d[1]*on,P[2]+d[2]*on);return f(L,l),f(R,r)
HOLD=lambda w,u,**k:dict(fat=.25+.75*u,red=u,m=(MB(24,0,.1,0,0,.35+.45*u) if w=='b' else ME_(15,0,.1,0,0,.35+.45*u)),brow=.6+.8*u,cheek=.4,nod=-.05,**{**eyes(.05,0.,-.1,.8-.3*u),**k})
def lau(w,t,ph=0.,k=1.,**kw):
    """he laughs with everything he has"""
    y=abs(sin((t+ph)*.75));z=sin((t+ph)*.375);s=lambda *a_,**q:S_(w,*a_,**q);d=dict(b=(1.,-430.,150.),ketut=(1.,-350.,84.),esi=(1.,-330.,86.),tove=(1.,-360.,82.))[w]
    r=dict(nod=-.35-.15*y,tilt=.10*z,m=(MB(42,1.25+.3*y,1.1,0,1) if w=='b' else ME_(24,1.25+.3*y,1.,0,1)),brow=1.3,**JOYE)
    if w=='b': a=dict(hl=(-60.,-330.-10*y),hr=(66.,-330.-10*y),kl='flach',kr='flach',al=.3,ar=pi-.3,bl=1,br=-1)              # holds his belly
    elif w=='esi': a=dict(hl=(-60.,-240.-70*max(0,sin((t+ph)*.75))),hr=(60.,-240.-70*max(0,-sin((t+ph)*.75))),kl='faust',kr='faust',al=-1.2,ar=pi+1.2,bl=1,br=-1,hat=16*y)   # beats the table
    elif w=='ketut': a=dict(hl=(-40.,-330.),kl='flach',al=.2,bl=1,hr=(118.,-300.-14*y),kr='zeig',ar=-.1,br=1)
    else: a=dict(hl=(-60.,-240.),kl='faust',hr=(26.,-420.),kr='flach',ar=-2.,br=1)
    return s(p=(0,-4*y),c=(8*z,-10*y),h=(18*z,-16*y),**{**r,**a,**kw})
SADP=lambda w,**k:{**dict(m=MB(18,0,-1.1) if w=='b' else ME_(12,0,-1.1),brow=(.5,.5),nod=.35,cheek=.3,lid=(.28,.28),px=0.,py=.8,pr=1.,ang=-.5,eye=1.),**k}
AWE=lambda w,**k:{**dict(m=MB(24,.5,1.1) if w=='b' else ME_(15,.6,1.),brow=1.2,cheek=1.,nod=.3,**eyes(.02,.1,.8,1.6)),**k}
CLASP=dict(b=dict(hl=(-26.,-396.),hr=(34.,-396.),kl='faust',kr='faust',al=-.9,ar=pi+.9,bl=1,br=-1),ketut=dict(hl=(-14.,-330.),hr=(18.,-330.),kl='faust',kr='faust',al=-.9,ar=pi+.9,bl=1,br=-1),esi=dict(hl=(-16.,-268.),hr=(20.,-268.),kl='faust',kr='faust',al=-.9,ar=pi+.9,bl=1,br=-1),tove=dict(hl=(-16.,-310.),hr=(20.,-310.),kl='faust',kr='faust',al=-.9,ar=pi+.9,bl=1,br=-1))
def clasp(w,dx,dy):
    d=dict(CLASP[w]);d['hl']=(d['hl'][0]+dx,d['hl'][1]+dy);d['hr']=(d['hr'][0]+dx,d['hr'][1]+dy);return d
def who(w,t):
    s=lambda *a_,**q:S_(w,*a_,**q);M=one(w);bg=w=='b';g=lambda **k:s(**grim(w,**k));i=dict(ketut=0,b=1,esi=2,tove=3)[w]
    look=dict(ketut=(.9,.1),b=(.85,.5),esi=(.85,-.1),tove=(0.,0.))[w]        # to Tove
    hu=dict(esi=HUSH,tove=HUSH+4,b=HUSH+8,ketut=HUSH+22)[w];ad=dict(esi=ADO,b=ADB,tove=ADT,ketut=ADK)[w];sg_=dict(ketut=(.95,.6),b=(.9,.7),esi=(.6,.9),tove=(-.7,.9))[w]
    K=[(0,g(),1,'hold')]
    if w=='tove': K+=[(SQK+2,s(h=(0,-5),m=M(9,0,-.2),brow=1.2,cheek=1.,**eyes(-.1,0.,.0,.6)),3,'pop'),(SHP+18,s(h=(0,-2),m=M(9,0,.1,.4),brow=1.,cheek=1.,**eyes(.05,-.8,.0,.7)),7,'soft'),(SQK2+1,s(h=(0,-8),sq=1.04,m=M(8,0,-.3),brow=1.4,cheek=1.,**eyes(-.15,0.,.0,.45)),3,'pop')]
    else: K+=[(SQK+3,s(h=(0,-3),m=M(16 if bg else 10,0,-.1),brow=.9,**eyes(.0,0.,.0,.8)),4,'pop'),(SHP+7+i*3,s(h=(3,-2),yaw=.45 if w!='esi' else .5,m=M(16 if bg else 10,0,-.1),brow=(.9,.5),**eyes(.08,look[0],look[1],.8)),6,'soft'),(SQK2+3+i,s(h=(3,0),yaw=.3,**HOLD(w,.25,px=look[0],py=look[1])),4,'pop')]
    K+=[CUT(BURST,lau(w,BURST)),(BURST+1,lambda t:lau(w,t,i*2.1),2,'snap')]
    # it isn't funny any more
    K+=[(hu,s(h=(0,-4),yaw=dict(ketut=.4,b=.05,esi=-.4,tove=-.5)[w],nod=.15,m=M(18 if bg else 12,.5,-.3),brow=1.2,**eyes(-.1,dict(ketut=.8,b=.1,esi=-.8,tove=-.9)[w],.6,.7)),5,'pop'),
        CUT(SAD,s(h=(0,6),yaw=dict(ketut=.4,b=.05,esi=-.4,tove=-.5)[w],**SADP(w,px=dict(ketut=.7,b=.1,esi=-.7,tove=-.8)[w]))),
        (SAD+14,s(c=(0,6),h=(0,16),yaw=dict(ketut=.4,b=.05,esi=-.4,tove=-.5)[w],**SADP(w,px=dict(ketut=.7,b=.1,esi=-.7,tove=-.8)[w],lid=(.40,.40))),8,'soft')]
    if w=='tove':
        up=dict(hl=(-42.,-336.),hr=(42.,-336.),kl='griff',kr='griff',al=-.3,ar=pi+.3,bl=1,br=-1)
        K+=[CUT(TOE,s(h=(0,4),yaw=.1,nod=.3,m=M(11,0,-.7),brow=-.6,**eyes(.36,.1,.9,.8,.5))),(TOE+8,s(c=(6,44),h=(12,62),yaw=.2,nod=.4,m=M(11,0,-.8),brow=-.6,**eyes(.3,.2,.95,.8,.5)),6,'soft'),
            (TOE+14,s(h=(-2,-6),yaw=.35,nod=-.05,m=M(11,0,-.8),brow=-.6,**{**eyes(.3,.8,-.2,.8,.5),**up}),5,'big'),
            (SHAKB,lambda t:s(c=(4*sin(t*1.7),0),h=(6*sin(t*1.7-.8),-4),yaw=.35,nod=.05,m=M(12,.3,-.8,0,1),brow=-.6,**{**eyes(.3,.7,.1,.8,.5),**{**up,**dict(hl=(-42.,-334.+16*sin(t*1.7)),hr=(42.,-334.+16*sin(t*1.7)))}}),4,'soft'),
            (BEADF+3,s(h=(4,2),yaw=.3,nod=.3,m=M(10,.4,-.1),brow=1.1,**{**eyes(-.05,.4,.9,.8),**up}),5,'pop'),
            CUT(LKB,s(h=(0,2),yaw=-.5,nod=.3,m=M(11,.2,-.1),brow=.9,**eyes(.0,-.9,.6,.9)))]
    else: K+=[(TOK1+3+i,s(h=(0,2),yaw=.4 if w!='esi' else .3,nod=.2,m=M(16 if bg else 11,.3,-.2),brow=1.,**eyes(-.05,.9,.7,.8)),5,'pop'),CUT(LKB,s(h=(0,2),yaw=sg_[0]*.5,nod=.3,m=M(16 if bg else 11,.2,-.1),brow=.9,**eyes(.0,sg_[0],sg_[1],.9)))]
    if w=='esi':
        K+=[CUT(IDEA,s(h=(0,0),yaw=.3,nod=.15,m=M(10,0,-.3),brow=.6,**eyes(.1,.5,.95,.9))),(IDEA+5,s(h=(4,-3),yaw=.4,nod=-.3,m=M(10,0,-.2),brow=(1.,.6),**eyes(.08,.8,-.8,.9)),5,'snap'),(IDEA+12,s(h=(-2,-2),yaw=.1,nod=.1,m=M(17,0,.9,.4),brow=(-.2,.9),**eyes(.36,.3,.8,1.1)),5,'snap')]
    # they turn their backs on the cake
    K+=[CUT(ADO-1,s(h=(0,2),yaw=sg_[0]*.5,nod=.3,m=M(16 if bg else 11,.0,-.3),brow=.7,**eyes(.1,sg_[0],sg_[1],.9)))]
    if w=='b': K+=[(ADO+5,s(h=(4,0),yaw=.5,nod=.1,m=M(16,.2,-.3),brow=(1.2,.4),**eyes(.0,.9,.3,.8)),5,'pop')]
    if w=='ketut': K+=[(ADB+4,s(h=(4,0),yaw=.6,nod=.0,m=M(11,.2,-.3),brow=(1.2,.4),**eyes(.0,.9,.0,.8)),5,'pop')]
    dx=dict(ketut=60,b=44,esi=14,tove=-22)[w];dy=dict(ketut=30,b=26,esi=6,tove=34)[w]
    K+=[(ad,s(c=(dx*.6,dy*.6-10),h=(dx,dy-24),yaw=sg_[0]*.5,**{**AWE(w,px=sg_[0],py=sg_[1],nod=.0),**clasp(w,dx*.6,34)}),5,'pop'),
        (ad+9,lambda t:s(c=(dx*.7+3*sin(t*.22+i),dy),h=(dx*1.2+7*sin(t*.22+i),dy+4),yaw=sg_[0]*.5,tilt=.10*sin(t*.22+i),**{**AWE(w,px=sg_[0],py=sg_[1],m=(MB(34,.5,1.2,0,1) if bg else ME_(20,.55,1.1,0,1))),**clasp(w,dx,dy+(66 if bg else 44))}),8,'soft')]
    K+=[(POP+3+i,s(h=(0,-6),yaw=.55,nod=-.15,m=M(18 if bg else 12,.55,-.3),brow=1.3,**eyes(-.15,.9,-.5,.6)),5,'pop'),(COVR+4+i,s(h=(0,0),yaw=.5,nod=-.05,m=M(16 if bg else 11,.2,-.1),brow=1.1,**eyes(-.02,.9,-.2,.7)),7,'soft')]
    # and?
    K+=[CUT(CLR,s(h=(0,2),yaw=.4 if w!='tove' else .5,nod=-.05,m=M(16 if bg else 10,0,-.2),brow=1.,**eyes(.0,.9 if w!='tove' else .8,.1,.8)))]
    if w=='b': K+=[(TRY1,s(h=(-4,0),yaw=.1,nod=.1,m=M(18,0,.5,.4),brow=(.2,1.),**eyes(.2,.2,.7,.9)),5,'soft'),(TRY1+7,s(h=(4,-2),yaw=.4,nod=-.05,m=M(20,0,.6,.4),brow=(1.1,.6),**eyes(.0,.9,.1,.7)),4,'snap'),(TRY2,s(h=(-2,-4),yaw=.15,nod=.1,m=M(32,.25,1.,0,1),brow=1.,cheek=1.,**eyes(.1,.2,.7,1.)),6,'soft'),(TRY2+7,s(h=(2,-5),yaw=.35,m=M(34,.3,1.1,0,1),brow=1.2,cheek=1.,**eyes(-.05,.9,.1,.7)),4,'snap')]
    else: K+=[(TRY1+3,s(h=(0,2),yaw=dict(ketut=.5,esi=-.5,tove=-.5)[w],m=M(10,.2,-.2),brow=1.1,**eyes(-.05,dict(ketut=.9,esi=-.9,tove=-.9)[w],-.2,.75)),6,'pop'),(TRY1+10,s(h=(0,2),yaw=.4,m=M(10,0,-.3),brow=1.1,**eyes(-.05,.9,.1,.65)),5,'snap'),(TRY2+3,s(h=(0,0),yaw=dict(ketut=.5,esi=-.5,tove=-.5)[w],m=M(11,.2,.2),brow=1.1,**eyes(-.05,dict(ketut=.9,esi=-.9,tove=-.9)[w],-.2,.85)),6,'pop')]
    al=ALLS if w!='ketut' else KLT
    K+=[(al,lambda t:s(c=(0,-6*abs(sin(t*.4))),h=(0,-12-5*abs(sin(t*.4+i))),**{**glad(w,yaw=dict(ketut=.2,b=0.,esi=-.1,tove=-.2)[w]),**(dict(hl=(-92.,dict(ketut=-486.,esi=-388.,tove=-478.)[w]-8*abs(sin(t*.4))),hr=(92.,dict(ketut=-486.,esi=-388.,tove=-478.)[w]-8*abs(sin(t*.4))),kl='offen',kr='offen',bl=-1,br=1,al=-1.8,ar=-1.3) if w!='b' else dict(hl=(-172.,-606.-10*abs(sin(t*.4))),hr=(172.,-606.-10*abs(sin(t*.4))),kl='offen',kr='offen',bl=-1,br=1,al=-1.75,ar=-1.4))}),6,'big')]
    # with both hands
    di=DIG+dict(ketut=4,b=0,esi=2,tove=6)[w];cx=CKP[0]-XX[w];mo=REST[w]['head'][1]+SH[w]+(52 if bg else 40)
    def dig(t):
        u=((t-di)%13)/13.;v=.5-.5*cos(2*pi*u);sd=1 if cx>=0 else -1;fx=clamp(cx,-(100 if not bg else 90),100 if not bg else 90)
        e_=40 if bg else 0;a_=(lerp(fx+sd*4,(10+e_)*sd,v),lerp(-246.,mo+6+e_*.8,v));b_=(lerp(fx-sd*46,-(22+e_)*sd,v),lerp(-240.,mo+12+e_*.8,v));L_,R_=(a_,b_) if a_[0]<b_[0] else (b_,a_)
        return s(c=(.25*fx*(1-v)*.6,8*(1-v)),h=(.3*fx*(1-v)*.6,14*(1-v)),yaw=.35*sd*(1-v),**{**dict(fat=.75,m=(MB(20+6*sin(t*1.1),.7*(v>.72),.6) if bg else ME_(12+3*sin(t*1.1),.7*(v>.72),.6)),brow=.8,nod=.25*(1-v)),**JOYE,**dict(hl=L_,hr=R_,kl='griff',kr='griff',al=lerp(1.2,-.9,v),ar=lerp(pi-1.2,pi+.9,v),bl=1,br=-1)})
    K+=[(di,dig,4,'soft')]
    # somebody would like to be adored
    lk=dict(ketut=(.95,.6),b=(.9,.7),esi=(.6,.9),tove=(-.7,.9))[w]
    K+=[CUT(FOUR,s(h=(0,4),yaw=lk[0]*.45,nod=.3,**{**dict(fat=.75,m=M(18 if bg else 11,0,-.1),brow=1.),**eyes(-.02,lk[0],lk[1],.8)})),
        (FOUR+8,s(h=(0,0),yaw=dict(ketut=.5,b=.5,esi=-.5,tove=-.5)[w],nod=.0,**{**dict(fat=.75,m=M(18 if bg else 11,0,-.3),brow=(1.1,.5)),**eyes(.25,dict(ketut=.9,b=.9,esi=-.9,tove=-.9)[w],.0,.8)}),5,'snap')]
    sf=SIGH if w!='ketut' else KSG
    K+=[(sf,lambda t:s(p=(0,0),c=(0,-6),h=(4*sin(t*.2+i),-8),tilt=.12*(1 if i%2 else -1),yaw=lk[0]*.45,nod=.1,**{**dict(fat=.75,m=(MB(20,.35,.9) if bg else ME_(12,.4,.9)),brow=1.2,cheek=1.),**eyes(.30,lk[0],lk[1],1.5),**clasp(w,0,44 if bg else 26)}),8,'soft')]
    K.sort(key=lambda k:k[0]);q=act(w,Ch(*K),t)
    if t<BURST or SHP-1<=t<PAN: q['fl'],q['fr']=feet(w,t)
    if w=='tove' and SQK-6<=t<SHP: q['fl'],q['fr']=(-24.,0.,-.1),(24.,-3.,.42)
    if w=='tove' and SQK2-2<=t<PAN: q['fr']=(24.+4*sin(t*1.8),-2.,.2)
    if w=='b' and t>=DROPB:
        d=26*EASE['pop'](clamp((t-DROPB)/5.))
        for n in('pel','chest','head'): q[n]=(q[n][0],q[n][1]+d)
        if q['hr'][0]>190: q['hr']=(lerp(196.,212.,d/26.),lerp(-214.,-196.,d/26.))
    if w=='esi' and ADB-6<=t<ADB+2: q.update(hl=(-150.,-300.),kl='faust',al=pi,bl=-1)       # an elbow for Bartek
    return q
# ------------------------------------------------------------------ what is jealous
def fea(t):
    F_=FE;hp=HIPS
    if t>=POP:
        bh=dict(hl=(-40.,214.),hr=(48.,214.),arm=(90.,86.))
        K=Ch((0,F_((JX,520.),(0,0),bald=1.,lid=.0,pr=.5,eye=1.05,hl=(-120.,60.),hr=(120.,60.),kl='offen',kr='offen',bl=-1,br=1),1,'hold'),
         (POP+4,lambda t:F_((JX+3*sin(t*2.),560.),(.0,.1),bald=1.,lid=.25,pr=.5),6,'pop'),(DAZE+3,F_((JX,566.),(0,.0),bald=1.,lid=.94,**bh),3,'snap'),(DAZE+7,F_((JX,560.),(0,.0),bald=1.,lid=.05,pr=.7,**bh),3,'snap'),
         (SEEB_-4,F_((JX+10,570.),(-.4,.95),.12,bald=1.,lid=.05,pr=.6,**bh),6,'soft'),(SEEB_+4,F_((JX-10,560.),(.5,.95),-.12,bald=1.,lid=-.0,pr=.45,eye=1.08,**bh),5,'snap'),
         (COVR,F_((JX,570.),(0.,.0),bald=1.,lid=.0,pr=.45,eye=1.05,hl=(22.,186.),hr=(-20.,260.),kl='flach',kr='flach',al=.2,ar=pi-.2),4,'snap'),
         (COVR+7,F_((JX+6,580.),(-.9,.1),.05,bald=1.,lid=.3,pr=.7,hl=(22.,186.),hr=(-20.,260.),kl='flach',kr='flach',al=.2,ar=pi-.2),5,'soft'),
         (SINK,F_((JX,700.),(-.9,.3),bald=1.,lid=.42,pr=.8,hl=(22.,170.),hr=(-20.,200.),kl='flach',kr='flach',al=.2,ar=pi-.2),12,'soft'),
         (SHUT,F_((JX,740.),(0.,.6),bald=1.,lid=1.,cuff=0.,hl=None,hr=None),6,'soft'))
        return K(t)
    ud=dict(er=0.,hl=None,hr=None)
    K=Ch((0,lambda t:F_((1500.+200*sin((t-SHO)*.14),470.),(.7*cos((t-SHO)*.14),.9),-.95,lid=.28),1,'hold'),
     CUT(DIP-3,F_((2100.,700.),(0.,-.5),2.7,lid=.2,**ud)),(DIP,F_((1985.,1176.),(-.6,-.2),2.75,lid=.05,pr=.7,**ud),7,'big'),(DIP+10,F_((1960.,1180.),(-.95,.1),2.9,lid=.35,pr=.7,**ud),6,'soft'),(DIP+18,F_((1980.,1176.),(-.4,.2),2.7,lid=.45,pr=.8,**ud),5,'soft'),(UPP,F_((2060.,690.),(0.,-.5),2.4,lid=.3,**ud),6,'fall'),
     CUT(SHP,F_((2010.,330.),(-.4,.9),-.3,lid=.3)),(SHP+10,F_((1960.,450.),(-.5,.9),-.6,lid=.05,pr=.6),7,'big'),(SHP+26,lambda t:F_((1720.-260*sm(SHP+26,SHP+44,t),400.),(-.4,.95),-1.0,lid=.2,pr=.7),10,'soft'),(SQK2+4,F_((1780.,410.),(.4,.95),-.95,lid=.0,pr=.5,wide=1.08),4,'big'),
     CUT(BURST,F_((1690.,400.),(-.3,.8),-1.0,lid=.1,pr=.6)),(BURST+3,F_((1790.,370.),(-.4,.5),-.8,lid=.0,pr=.34,eye=1.12,wide=1.2,wob=.4),4,'pop'),(RAY,F_((1700.,390.),(-.5,.8),-1.0,lid=.0,pr=.45,eye=1.12,wide=1.22,wob=1.),4,'big'),
     (HUSH+4,F_((1760.,400.),(-.6,.8),-.9,lid=.2,low=.1,pr=.8),8,'soft'),
     CUT(SAD,F_((1960.,440.),(-.7,.7),-.4,lid=.42,low=.18,pr=.9,hl=(-60.,150.),hr=(66.,152.),kl='flach',kr='flach',al=-.4,ar=pi+.4)),
     *[(SAD+5+i*5,F_((1960.,440.+6*(i%2)),(-.7,.7),-.4,lid=.46,low=.2,pr=.9,hl=(-34.+26*(1 if i%2 else -1),160.-20*(i%2)),hr=(34.-26*(1 if i%2 else -1),140.+20*(i%2)),kl='flach',kr='flach',al=-.2,ar=pi+.2),4,'snap') for i in range(4)],
     CUT(TOE,F_((JX+10,560.),(.0,.2),.05,lid=.97,**hp)),(TOK1+3,F_((JX,556.),(-.8,.8),-.05,lid=.5,**hp),5,'pop'),
     CUT(LKB,F_((JX-60,470.),(-.8,.8),-.3,lid=.3,**hp)),(LKB+6,F_((1760.,560.),(-.7,.8),-.9,lid=.05,pr=.7),7,'soft'),(RNGN,F_((1730.,590.),(-.7,.85),-.9,lid=.0,pr=.45,eye=1.08,wide=1.12),4,'big'),
     (SHRUG,F_((1800.,500.),(-.2,.3),-.6,lid=.45,pr=.9,hl=(-120.,120.),hr=(120.,120.),kl='offen',kr='offen',al=pi+.5,ar=-.5,bl=1,br=-1),6,'pop'),
     CUT(IDEA,F_((JX-10,470.),(.0,.2),.0,lid=.5,**hp)),CUT(ADO,F_((JX-10,430.),(.3,.1),.05,lid=.55,**hp)),(ADB+4,F_((JX-30,430.),(-.8,.5),-.1,lid=.3,**hp),6,'soft'),(ADK+4,F_((JX-60,420.),(-.8,.7),-.25,lid=.05,pr=.7,**hp),6,'pop'),
     CUT(JEAL,F_((JX-60,520.),(-.8,.6),-.12,lid=.05,pr=.6,**hp)),(MEE,F_((JX-46,512.),(-.3,.4),-.02,lid=.05,pr=.7,brow=.3,hl=(-12.,190.),kl='zeig',al=-.6,bl=1,hr=(100.,120.),kr='offen',ar=-.4,br=-1),5,'pop'),
     (ANG_,F_((JX-60,540.),(-.8,.6),-.16,lid=.36,low=.16,pr=.8,brow=.9,wide=1.12,wob=.35,hl=(-90.,170.),hr=(90.,170.),kl='faust',kr='faust',al=1.2,ar=pi-1.2),4,'snap'),
     CUT(STARE,F_((1800.,560.),(-.7,.8),-.9,lid=.2,pr=.8)))
    return K(t)
# ------------------------------------------------------------------ the bead
BX2,BY2=1762.,1000.;BR=25.
def bd(t):
    """where the bead is: x, y, roll"""
    x0,y0=1866.,890.
    if t<BEADF: return None
    if t<TOK1: u=(t-BEADF)/float(TOK1-BEADF);return lerp(x0,1872.,u),lerp(y0,1000.,u*u),t*.6
    if t<TOK2: u=(t-TOK1)/float(TOK2-TOK1);return lerp(1872.,1828.,u),1000.-54*4*u*(1-u),t*.6
    if t<STOPB: u=(t-TOK2)/float(STOPB-TOK2);v=1-(1-u)**2;return lerp(1828.,BX2,v)+22*sin(u*7)*(1-u),1000.,(1-v)*7.+2.*sin(u*7)*(1-u)
    return BX2,BY2,0.
gap=Ch((0,0.,1,'hold'),(CRK,30.,3,'big'),(CRK+7,40.,6,'soft'),(HUSH+6,86.,7,'fall'));tip=Ch((0,0.,1,'hold'),(CRK,4.,3,'big'),(CRK+7,6.,6,'soft'),(HUSH+6,15.,7,'fall'))
cam2=Ch((0,(1.25,1480.,760.),1,'hold'),(UND-6,(1.25,1480.,770.),1,'hold'),(UND+2,(1.78,1500.,1136.),9,'soft'),(UPP-2,(1.72,1500.,1124.),30,'soft'),CUT(SHP,(1.55,1500.,700.)),(SHP+22,(1.62,1510.,700.),24,'soft'),
 CUT(BURST,(1.16,1510.,740.)),(RAY,(1.10,1510.,760.),8,'soft'),(HUSH+4,(1.14,1500.,770.),14,'soft'),CUT(SAD,(1.75,1450.,850.)),(SAD+2,(1.9,1440.,860.),24,'soft'),CUT(TOE,(1.72,1880.,780.)),(TOK2,(1.66,1800.,800.),14,'soft'),
 CUT(LKB,(1.62,1690.,760.)),CUT(IDEA,(2.45,1716.,832.)),CUT(ADO,(1.42,1560.,750.)),(ADK,(1.55,1600.,770.),34,'soft'),CUT(JEAL,(1.95,JX-120,590.)),CUT(POP-1,(1.9,JX-60,620.)),(SEEB_,(1.75,JX-40,660.),20,'soft'),
 CUT(CLR,(1.22,1530.,780.)),(DIG,(1.3,1500.,790.),40,'soft'),CUT(LASTB,(4.0,1766.,962.)),CUT(FOUR,(1.5,1500.,800.)),(FOUR+4,(1.58,1510.,800.),30,'soft'),CUT(LAST,(3.8,1766.,956.)),(LAST+4,(4.1,1766.,962.),20,'soft'))
def panels(t):
    """four who mustn't: each in a window of his own"""
    o=np.zeros((H,W,3),np.uint8);n=0
    CL=dict(ketut=('#E9C15A','#DDA93F'),b=('#5DB3B0','#46999B'),esi=('#EE8F5A','#DD7544'),tove=('#D98AA6','#C46F90'));Z=dict(ketut=(3.0,1120.,762.),b=(2.25,1400.,690.),esi=(3.1,1684.,826.),tove=(3.0,1870.,776.))
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(col('#241B3E'))
    for i,w in enumerate(('ketut','b','esi','tove')):
        f=PAN+i*8;u=EASE['out'](clamp((t-f+4)/4.))
        if t<f-4: continue
        x0,x1=i*480.,(i+1)*480.;sl=26.;dy=(1-u)*(H+60)*(1 if i%2 else -1);c.save();c.translate(0,dy);p=poly([(x0+(sl if i else -40),-10),(x1+(sl if i<3 else 40),-10),(x1-(sl if i<3 else -40),H+10),(x0-(sl if i else 40),H+10)]);c.clipPath(p,True);F(c,p,CL[w][0]);cx_=(x0+x1)/2
        for k in range(14): a=k*2*pi/14+t*.012*(1 if i%2 else -1);F(c,poly([(cx_,560),polar((cx_,560),a,1300),polar((cx_,560),a+pi/14,1300)]),CL[w][1])
        v=clamp((t-f)/(EYEX-f-6.))**1.1;k_,X_,Y_=Z[w];k_*=1+.06*v;sh=(1.5+4.5*v)*sin(t*2.2+i);c.translate(cx_+sh,560);c.scale(k_,k_);c.translate(-X_,-Y_)
        e=dict(px=0.,py=-.1)
        if w=='ketut': e=dict(px=.8*(1 if (t//9)%2 else -1) if v<.6 else 0.,py=-.1)
        if w=='tove': e=dict(px=0.,py=.9 if t>=SQK3-2 else .0)
        q=S_(w,(0,-3*v),(2*sin(t*1.9)*v,-10*v),**HOLD(w,v,**e));q['head']=(q['head'][0],q['head'][1]+(1.8*sin(t*2.7) if v>.4 else 0))
        if v>.72: q['lid']=(1.,1.) if w in('b','esi') else q['lid'];q['happy']=0.
        if v>.35: q['sweat']=((t+i*5)%14)/14.
        if w=='esi' and v>.45: q['hat']=5+7*abs(sin(t*1.3))
        if w=='b': q.update(hl=(-150.,-250.),hr=(150.,-250.))
        draw(w,c,q,4.4,t)
        if w=='esi' and v>.45:
            for sg in(-1,1):
                for j in range(2): uu=((t*.09+j*.5+(sg>0)*.25)%1.);F(c,ell(X_+sg*(64+60*uu),764.-24*uu,6+9*uu,5+8*uu),'#FFFFFF',.9*(1-uu**3))
        c.restore();ln(c,[(x0+(sl if i else -40),-10+dy),(x0-(sl if i else 40),H+10+dy)],14,INKR) if i else None
    return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
def bigeye(t):
    """it has heard something"""
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(col(GO));u=(t-EYEX)/float(BURST-EYEX);F(c,ell(1000,640,980,900),GOD);c.save();c.translate(960,540);c.scale(8.2+.8*u,8.2+.8*u);c.translate(0,4)
    ex=lambda q:None;E=ell(0,-4,61,68);F(c,E,TQ);F(c,ell(0,-4,54,60),EY);px=lerp(-16,14,EASE['snap'](clamp((t-EYEX-2)/4.)));r=12+3*u;inside(c,ell(0,-4,54,60),lambda:(F(c,ell(24,26,50,46),EYD,.8),F(c,ell(px,2,r*1.8,r*1.9),CB),eg(c,ell(px,2,r*1.8,r*1.9),2.6),F(c,ell(px,2,r*.8,r*.95),INKR),F(c,ell(px+8,-7,5.4,5.8),'#FFFFFF'),F(c,ell(px-8,11,2.6,2.6),'#FFFFFF')))
    yy=lerp(-52,-26,1-u*.6)
    F(c,blob([(-130,-120,0),(130,-120,0),(130,yy,0),(0,yy+8),(-130,yy,0)]),FG_);ln(c,[(-130,yy),(0,yy+8),(130,yy)],2.6);y2=lerp(34,46,u*.5);F(c,blob([(-130,120,0),(130,120,0),(130,y2,0),(0,y2-6),(-130,y2,0)]),FG_);ln(c,[(-130,y2),(0,y2-6),(130,y2)],2.6);[ln(c,[(x_,yy+7),(x_*1.2,yy+18)],2.2) for x_ in(-44,-22,0,22,44)];c.restore()
    return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
def duel(t):
    """nose to nose, if they had any"""
    k,cx,cy=1.45,1500.,560.;sk=(0,0);o=put('bare',k,cx,cy,sk);S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);cr=Ch((0,0.,1,'hold'),(W1_+10,.35,2,'snap'),(W2_+10,.7,2,'snap'),(W3_+8,1.,2,'snap'))(t)
    # table along the bottom
    F(c,rrect(-20,800,W+40,320,0),HON);F(c,poly([(260,800),(1500,800),(1800,1100),(-40,1100)]),HONL);[ln(c,[(a,800),(a+(a-900)*.5,1100)],4,HOND,.7) for a in(200,640,1060,1500,1840)];ln(c,[(-20,800),(W+20,800)],7)
    fl=lambda f:(t-f)/12.
    sq=1.+.03*sin(t*.5);hit=max([math.exp(-(t-f-10)/3.) if t>=f+10 else 0 for f in(W1_,W2_,W3_)]);F(c,ell(560,962,262,38),'#6B3A3A',.32);bead(c,520+(8*sin(t*2.9))*hit,736,226,(.55,-.35),cr,8.)
    cl=Ch((STARE,0.,1,'hold'),(W2_-4,.45,10,'soft'),(W3_-2,1.,8,'soft'))(t);hx,hy=lerp(1420,1210,cl),lerp(330,400,cl);tr=clamp((t-W2_)/20.);pulse=max([math.exp(-((t-f-2)/3.)**2) for f in(W1_,W2_,W3_)])
    feather(c,dict(jar=(2100,1500),root=(2060,900),head=(hx+3*sin(t*2.5)*tr,hy),ang=-.62,s=2.35+.35*cl,lid=.12-.12*pulse+.18*tr*(1 if (t//3)%2 else .6)*(1-pulse),low=.10*tr,px=-.70,py=.62,pr=.62-.10*pulse,eye=1.03,wide=1.05+.10*pulse,wob=.5*tr,hl=None,hr=None,er=.8,tear=1. if t>=TEAR else 0.),8.,None,t)
    for f in(W1_,W2_,W3_):
        if f<=t<f+13: rings(c,(hx-170,hy+130),(690,670),(t-f)/12.,5,22,96,20.)
    a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);return over_(o,a)
def mirror(t):
    """what it sees in there"""
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(col('#5D629C'));F(c,rrect(0,860,W,300,0),HONL);ln(c,[(0,860),(W,860)],8);F(c,ell(990,938,470,46),'#6B3A3A',.32);z=1+.05*sm(MIRR,LOVE,t)
    q0=dict(jar=(0,330),root=(40,230),lid=.02,pr=.8)
    P=Ch((0,dict(ang=0.,px=0.,py=.0,lid=.10,pr=.6,wide=.98,x=0.,y=0.,happy=0.),1,'hold'),(SEEI,dict(ang=.24,px=0.,py=0.,lid=.0,pr=.8,wide=1.,x=16.,y=0.,happy=0.),5,'pop'),(SEEI+7,dict(ang=-.24,px=0.,py=0.,lid=.0,pr=1.05,wide=1.05,x=-16.,y=0.,happy=0.),5,'pop'),
         (PRIM,dict(ang=.10,px=.1,py=0.,lid=.22,pr=1.2,wide=1.14,x=0.,y=-4.,happy=0.),6,'soft'),(LOVE,dict(ang=-.10,px=0.,py=0.,lid=.3,pr=1.2,wide=1.2,x=0.,y=-8.,happy=1.),4,'pop'))(t)
    def refl(c,x,y,r):
        c.save();c.clipPath(ell(960,500,r*.645,r*.645),True);c.translate(960+P['x']*1.4,490+P['y']);s_=1.72;c.scale(s_,s_);hh=dict(hl=None,hr=None)
        if PRIM-3<=t: v=sin((t-PRIM)*.5);hh=dict(hl=(-128.+10*v,20.-26*v),hr=(30.,190.),kl='flach',kr='faust',al=-1.2+.3*v,ar=pi-.2,bl=-1,br=-1,arm=(122.,112.))
        feather(c,dict(jar=(0,460),root=(30,420),head=(P['x'],0.+P['y']),ang=P['ang'],lid=P['lid'],px=P['px'],py=P['py'],pr=P['pr'],wide=P['wide'],happy=P['happy'],er=.5,s=.92,**hh),5.,None,t);c.restore()
        if t>=PRIM: [star(c,960+x_,500+y_,46*abs(sin((t-PRIM)*.22+i*1.3)),t*.03,'#FFFDF6') for i,(x_,y_) in enumerate(((-190,-170),(200,-130),(150,180),(-210,120)))]
    c.save();c.translate(960,500);c.scale(z,z);c.translate(-960,-500);R=430.;G=G_(c,11,INKR);B=ell(960,500,R,R);G.group([(B,'#2446B8')],[(blob([(1050,-140,0),(1290,420),(1100,840),(700,960,0),(1600,1200,0),(1600,-140,0)]),'#1A2F86')])
    inside(c,B,lambda:(F(c,ell(960,500,R*.72,R*.72),'#FFFDF6'),F(c,ell(960,500,R*.645,R*.645),'#6FC3E6'),F(c,ell(990,540,R*.60,R*.60),'#8FD3EE'),refl(c,960,500,R),c.drawPath(ell(960,500,R*.645,R*.645),skia.Paint(AntiAlias=True,Color=col('#4C9CC6'),Style=skia.Paint.kStroke_Style,StrokeWidth=7)),ln(c,[(960+a*R,500+b*R) for a,b in((-.80,-.62),(-.62,-.38),(-.72,-.20),(-.56,-.04))],9),ln(c,[(960+a*R,500+b*R) for a,b in((.50,.84),(.42,.62),(.58,.50))],8),F(c,ell(760,250,70,40,-.6),'#FFFFFF',.9),F(c,ell(860,176,24,18),'#FFFFFF',.9)));eg(c,B,11);c.restore()
    if t>=BACK_:   # it all comes back
        u=(t-BACK_)/float(POP-BACK_)
        for i in range(7):
            v=u*1.7-i*.12
            if 0<v<1.4: r=60+1150*v**1.4;p=ell(960,500,r,r);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(INKR),Style=skia.Paint.kStroke_Style,StrokeWidth=60*v+22));c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(RCOL[i%6]),Style=skia.Paint.kStroke_Style,StrokeWidth=50*v+12))
    return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
FLY=[(RR_.uniform(-pi,0),RR_.uniform(260,620),RR_.uniform(-3,3),RR_.random()) for RR_ in [random.Random(5)] for _ in range(26)]
def barbs(c,t):
    """what it was so proud of"""
    for i,(a,sp,ro,z) in enumerate(FLY):
        u=(t-POP)/1.;d=sp*(1-math.exp(-u/5.));x=JX+cos(a)*d*(1. if cos(a)>0 else .30)+34*sin(u*.13+i*1.7)*min(1,u/10.);y=540+sin(a)*d*.75+max(0,u-6)*(5.2+2.2*z);an=ro+.9*sin(u*.13+i*1.7)
        if y<1010 or z>.5:
            yl=1000+30*z if x<TX1-6 else 1190+60*z;y=min(y,yl);an=an if y<yl else .1*ro;p=polar((x,y),an,34);G=G_(c,3.4,INKR);G.group([(tube([polar((x,y),an+pi,30),add((x,y),rot((0,-7),an)),p],[4,10,3]),FG_ if i%3 else FGL)],[(tube([polar((x,y),an+pi,24),add((x,y),rot((0,-6),an)),polar((x,y),an,24)],[1.6,1.8,1.4]),QU)])
def crumbs(c,x,y,n,seed=1,w=160.):
    R=random.Random(seed)
    for i in range(n): a,b,r=R.uniform(-w,w),R.uniform(-14,26),R.uniform(4,11);p=blob([(x+a-r,y+b),(x+a,y+b-r*.8),(x+a+r,y+b),(x+a,y+b+r*.6)]);F(c,p,R.choice((SP,SP,IC,CR,JAM)));eg(c,p,2.6)
def frame2(t,quick=False):
    if PAN+24+4<=t<EYEX: return panels(t)
    if EYEX<=t<BURST: return bigeye(t)
    if STARE<=t<MIRR: return duel(t)
    if MIRR<=t<POP: return mirror(t)
    if t>=DARK: return np.zeros((H,W,3),np.uint8)
    k,cx,cy=cam2(t);sk=shake(t);m=mtx(k,cx,cy,sk);lw=4.2+1.1/k;add_=lambda f:over_(o,layer(f,m));late=t>=BURST
    o=put('bare' if late else 'room',k,cx,cy,sk);lastb=LASTB<=t<FOUR or t>=LAST
    P={w:who(w,t) for w in('b','ketut','esi','tove')};U=fea(t);bp=bd(t);g_,tp_=gap(t),tip(t)
    eat=sm(DIG,LASTB,t)*.75;dust=t>=DIG+6
    def back(c):
        if cx+960/k>2430: door_(c,0.,lw);charm(c,2636.,378.,0.,False,lw*.86)
        if late:
            u=t-BRDF;a=0. if u<0 else .24+.16*math.exp(-u/9.)*cos(u*.62) if u>5 else .40*u/5.;board(c,a,0 if u<2 else min(8,int((u-2)/2)+1))
            if 0<=u-2<40:
                for i in range(8):
                    v=u-2-i*2
                    if v>=0:
                        y=400+v*v*2.2+(i%2)*40;x=1090+i*44+v*(i-4)*.8
                        if y<930: knob(c,x,y,i,15.)
        if cy-540/k<270: a=0. if not late else .16*math.exp(-(t-CRK)/26.)*sin((t-CRK)*.24) if t>=CRK else 0.;lamp(c,a)
        F(c,ell(1540,1222,640,50),'#3A1B36',.20);tlegs(c,True);stools(c)
        for w in('b','ketut','tove','esi'):
            if w in P: draw(w,c,dict(P[w],arms='no'),lw,t)
    o=add_(back)
    o=add_(lambda c:(table(c,lw),tlegs(c,False)))
    def front(c):
        b_=0. if lastb else 1.
        bread(c,1000.,986.,.05,1.,1.,.82,t)
        for i,w in enumerate(('ketut','b','esi','tove')):
            x,y=PLX[w];gone=(.65 if t<DIG else 1.)
            pl(c,x,y,56);slice_(c,x,y-2,gone if t>=BURST else .65,.92)
        early=(BURST<=t<HUSH+8 or ADB-2<=t<CLR or t>=SIGH-2) and 'b' in P
        if early: draw('b',c,dict(P['b'],arms='only'),lw,t)
        x,y=CKP
        if t<CRK: cake(c,x,y,.8,0.,ckcrack(t),wedge=1.,lw=lw/.8)
        elif t<DIG+2: cake(c,x,y,.8,0.,0.,g_,tp_,eat,lw=lw/.8)
        else: cake(c,x,y,.8,0.,0.,g_,tp_,eat,lw=lw/.8)
        if t>=HUSH+4: crumbs(c,x,y+4,9 if t<DIG else 26,3)
        if t>=DIG+8: crumbs(c,1500,1004,int(min(26,(t-DIG)*.8)),9,330.)
        jr=lambda:jar(c,JX,JY,lw)
        for w in('b','ketut','tove','esi'):
            if w not in P or (w=='b' and early): continue
            q=P[w]
            if w=='tove' and TOE+5<=t<TOE+13: continue
            if w=='tove' and TOE+13<=t<LKB:
                (x_,y_),a=wr(w,q,1);(x2_,y2_),_=wr(w,q,-1);an=Ch((TOE+13,.3,1,'hold'),(SHAKB-3,pi+.12,6,'big'))(t);p=add(((x_+x2_)/2,(y_+y2_)/2),rot((-4.,44.),an));boot(c,p[0],p[1],an,1.3,lw)
            draw(w,c,dict(q,arms='only'),lw,t)
            if t>=DIG+3 and w in P and t<FOUR-1:       # what they carry to their mouths
                for sg in(-1,1):
                    (x_,y_),a=wr(w,q,sg)
                    if y_>GT-470 or w=='b': G=G_(c,3.2,INKR);p=polar((x_,y_),a,26);G.group([(blob([(p[0]-13,p[1]+6),(p[0]-9,p[1]-9),(p[0]+8,p[1]-11),(p[0]+14,p[1]+4),(p[0]+2,p[1]+12)]),SP)],[(ell(p[0]-3,p[1]-9,14,6),IC)])
        # the bead, in front of them all
        if bp and not SQK3<0:
            bx_,by_,ro=bp;cr=1. if t>=MIRR else 0.;lk=(.0,-.2);ld=0.
            if t>=LASTB:
                lk=Ch((LASTB,(.0,.0),1,'hold'),(BLNK+7,(-.95,-.5),4,'snap'),(ASK+2,(.95,-.5),4,'snap'),(ASK+11,(.1,-.95),5,'snap'),(FOUR,(-.6,-.8),1,'hold'),(FOUR+9,(.8,-.8),4,'snap'),(SIGH-2,(-.2,-.95),4,'snap'),(LAST,(.0,-.6),1,'hold'),(LAST+8,(.0,.1),4,'snap'))(t);ld=max(1. if BLNK<=t<BLNK+4 or BLNK+8<=t<BLNK+8+0 else .5 if t in(BLNK-1,BLNK+4) else 0.,.0,.42*sm(LAST+1,LAST+6,t) if t>=LAST else 0.)
                # it has come to lie in the icing
                G=G_(c,lw,INKR);G.group([(blob([(bx_-40,by_+12),(bx_-46,by_-6),(bx_-26,by_-14),(bx_-8,by_-8),(bx_+16,by_-15),(bx_+42,by_-6),(bx_+46,by_+10),(bx_+14,by_+24),(bx_-20,by_+23)]),IC)],[(blob([(bx_+10,by_-20,0),(bx_+16,by_+4),(bx_-10,by_+30,0),(bx_+70,by_+30,0),(bx_+70,by_-20,0)]),ICD)])
            else: shd(c,bx_+6,max(by_+BR*.7,1008.),BR*.9,6)
            by2=by_-BR*.35 if t>=TOK1 or t>=LASTB else by_
            if t>=LASTB: by2=by_-BR*.62
            bead(c,bx_,by2,BR,lk,cr,lw*.9,ro,ld)
            if t>=LASTB: G=G_(c,lw,INKR);G.group([(blob([(bx_-40,by_+10,0),(bx_-22,by_+3),(bx_-4,by_+9),(bx_+16,by_+2),(bx_+40,by_+9,0),(bx_+30,by_+20),(bx_,by_+24),(bx_-30,by_+20)]),IC)],lw=lw*.8)
        if SHP+1<=t<PAN+24 and t>=SQK2 and t<SQK2+8: pass
        if U is not None:
            q=dict(U);lk=q.pop('look',(0,0));e_=-q['ang']*(1-q['er']);q['px'],q['py']=(z_*.82 for z_ in rot(lk,e_))
            if FRZ<=t<UPP+6: q['via']=(JX+150,560.)
            if t>=CLR: pass
            feather(c,q,lw,LT if t<BURST else None,t);jr()
            if UPP+6<=t<SHP: pass
        ey=(U['head'][0],U['head'][1])
        if RAY<=t<RAY+24:
            for j,(x_,y_) in enumerate(((1430.,900.),(1200.,420.),(1500.,300.),(1120.,1000.),(1700.,1000.))):
                f=RAY+j*3
                if f<=t<f+11: rings(c,add(ey,(-60,40)),(x_,y_),(t-f)/10.,5,10,60)
        if RNGN<=t<RNGN+11: rings(c,add(ey,(-60,60)),(BX2+20,BY2-30),(t-RNGN)/10.,4,8,34)
        for f_,xy in((SQK,(1894,1184)),):
            if f_<=t<f_+9: sq_(c,*xy,(t-f_)/9.);[ln(c,[(xy[0]+80*sg,xy[1]-70),(xy[0]+110*sg,xy[1]-104)],7,'#FFF6DC') for sg in(-1,1)]
        if BURST<=t<BURST+7: u=(t-BURST)/7.;[ln(c,[polar((1500,760),a_*pi/9,430+240*u),polar((1500,760),a_*pi/9,560+330*u)],12*(1-u)+2,'#FFF6DC') for a_ in range(18)]
        if CRK<=t<CRK+7: u=(t-CRK)/7.;[ln(c,[polar((1430,900),a_*pi/6+.2,90+120*u),polar((1430,900),a_*pi/6+.2,150+190*u)],11*(1-u)+2,'#FFFFFF') for a_ in range(12)]
        for f_,x_ in((TOK1,1872.),(TOK2,1828.)):
            if f_<=t<f_+5: u=(t-f_)/5.;[ln(c,[polar((x_,1008),a_,30+16*u),polar((x_,1008),a_,44+26*u)],5*(1-u)+1,'#FFF6DC') for a_ in(-2.7,-2.2,-.9,-.4)]
        if IDEA+12<=t<ADO-1 and False: pass
        if ADO+6<=t<JEAL: [star(c,BX2+x_,BY2+y_,30*abs(sin((t-ADO)*.2+i*1.1)),.1*i,'#FFF6D0') for i,(x_,y_) in enumerate(((-90,-80),(96,-70),(-60,-130),(70,-140),(0,-100)))]
        if t>=POP: barbs(c,t)
        if t>=LAST+8: [star(c,BX2+x_,BY2+y_,16*abs(sin((t-LAST)*.2+i*1.1)),.1*i,'#FFF6D0') for i,(x_,y_) in enumerate(((-60,-60),(66,-52),(-20,-84),(38,-80)))]
    o=add_(front)
    if JEAL<=t<STARE and False: pass
    if PAN-4<=t<PAN+28:      # the windows come over the picture
        a=panels(t);M=np.zeros((H,W),np.uint8)
        for i in range(4):
            f=PAN+i*8;u=EASE['out'](clamp((t-f+4)/4.))
            if t>=f-4: dy=(1-u)*(H+60)*(1 if i%2 else -1);x0,x1=i*480,(i+1)*480;cv2.fillPoly(M,[np.int32([(x0+(26 if i else -40),-10+dy),(x1+(26 if i<3 else 40),-10+dy),(x1-(26 if i<3 else -40),H+10+dy),(x0-(26 if i else 40),H+10+dy)])],255,cv2.LINE_AA)
        o[M>127]=a[M>127]
    if CRK+2<=t<CRK+6: o=cv2.multiply(o,(.72,.8,.9,.95)[t-CRK-2])
    if POP<=t<POP+3: o=cv2.multiply(o,(.6,.8,.92)[t-POP])
    if t>=IRIS: u=clamp((t-IRIS)/float(DARK-IRIS-1));r=Ch((IRIS,1300.,1,'hold'),(IRIS+7,190.,8,'soft'),(DARK-5,170.,3,'soft'),(DARK-1,0.,4,'fall'))(t);o=iris(o,(BX2-cx)*k+960,(BY2-16-cy)*k+540,r)
    return o
