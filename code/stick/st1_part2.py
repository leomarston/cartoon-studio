# ------------------------------------------------------------------ the street, and up it
def skq(t,x,y,**k): return KP(p=(-6,50+6*sin(t*.5)),c=(16,56+6*sin(t*.5)),h=(32,60+5*sin(t*.5)),at=(x,y-22*k.get('s',1.)),fl=(-62.,0.,0.),fr=(62.,0.,0.),bkl=1,bkr=-1,wind=1.1,**k)
WX=3180.                                  # the wall she takes
def ride(c,t,k):
    x=lerp(1900.,3020.,(t-O)/float(UPW-O));y=846.;ge=EASE['pop'](clamp((t-SLAPG)/5.));s=.62;hd=dict(hl=(-86.,-190.),kl='offen',bl=-1);slp=clamp(1-abs(t-SLAPG)/4.)
    if t<UPW:
        q=skq(t,x,y,s=s,yaw=.7,m=mo(13,.2,-.3),**{**hd,**dict(hr=(78.,-170.),kr='halt',ar=-.6,br=-1)},**ey(.0,.8,0.,.9,.5,-.1))
        if SLAPG-6<=t<SLAPG+6: u=EASE['soft'](clamp((t-SLAPG+6)/5.)) if t<SLAPG+1 else 1-EASE['soft'](clamp((t-SLAPG-1)/5.));q['hr']=(lerp(78.,92.,u),lerp(-170.,-8.,u));q['hip']=(q['hip'][0],q['hip'][1]+34*u);q['chest']=(q['chest'][0]+26*u,q['chest'][1]+62*u);q['head']=(q['head'][0]+44*u,q['head'][1]+86*u);q['kr']='flach' if u>.5 else 'halt'
        sh(c,x,y+10,80);board(c,x,y+4,0,s*1.15,ge,t,5.,t*1.2);hx,hy=q['head'];kit(c,q,6.,t,hand=(lambda G,wl,al,wr,ar:sticker(G.c,'gecko',wr[0]+16,wr[1]-6,24,0,1.,.6,lw=4.)) if t<SLAPG else None);cat(c,dict(at=(x-34,y-300*s*1.-20),s=.56,lid=.4,px=.7,ear=.6,tw=2*sin(t*.5)),6.,t)
        if SLAPG<=t<SLAPG+4: bang(c,x+70,y-6,80,t,'#FFD23F');bang(c,x+70,y-6,46,t)
        streaks(c,t,x-1100,x+1100,560,900,12,d=-1)
        return
    # up
    u=(t-UPW)/float(P-UPW);y=lerp(800.,60.,u**.9);c.save();c.translate(WX+40,y);c.rotate(-90);q=skq(t,0.,0.,s=s,yaw=.7,m=mo(16,.7,-.5),hl=(-86.,-190.),kl='offen',bl=-1,hr=(90.,-220.),kr='offen',br=1,**ey(-.2,.8,0.,.7,.2,.6));board(c,0,4,0,s*1.15,1.,t,5.,t*1.4);kit(c,q,6.,t);cat(c,dict(at=(-34,-206),s=.56,lid=.4,px=.7,ear=.6),6.,t);c.restore()
def wallbg(c):
    """a housefront, lying on its side for once. x is up the wall"""
    a,b=HOU[0];F(c,R_(-800,-900,6200,1040),a);F(c,R_(-800,-900,6200,220),b,.8);F(c,R_(-800,130,6200,500),SKM);F(c,R_(-800,100,6200,34),mixc(a,'#FFFFFF',.4));R=random.Random(4)
    for i in range(16):
        for j in range(3):
            X=-500+i*360;Y=-560+j*250;F(c,rrect(X,Y-46,150,104,4),mixc(a,'#FFFFFF',.55));F(c,rrect(X+10,Y-36,130,84,2),'#2F5670');F(c,poly([(X+10,Y-36),(X+140,Y-36),(X+140,Y),(X+10,Y-16)]),'#7FB6C8')
            if (i+j)%3==0: [F(c,rrect(X-6,Y+sg*58-(46 if sg<0 else 0),162,46,3),'#1FA88A') for sg in(-1,1)]
            elif (i+j)%3==1: F(c,R_(X-18,Y-74,16,148),'#3E4664');[F(c,R_(X-6,Y-70+q*20,46,5),'#3E4664') for q in range(8)];[F(c,ell(X+44,Y-50+q*48,20,20),'#4F9A5A') for q in range(3)];[F(c,ell(X+54,Y-50+q*48,8,8),('#E8423F','#FFD23F','#FF6F9C')[q]) for q in range(3)]
BGS['wall']=(.75,-800,-900,6200,1530,wallbg)
def climb(c,t,k):
    x=lerp(200.,2600.,(t-P)/float(Q-P));y=70.;s=.62;hp=0.
    ducks=[1375.,2095.];d=max([0.]+[1-abs(x+60-D_)/190. for D_ in ducks if abs(x+60-D_)<190])
    for i,D_ in enumerate(ducks): # people at their windows
        o=EASE['pop'](clamp((x-D_+1100)/140.));c.save();c.translate(D_-68,-60);c.rotate(90);c.clipRect(skia.Rect.MakeLTRB(-300,-500,300,0));near_=x>D_-420;oldie(c,('dede','nene')[i],dict(at=(0.,(110.,60.)[i]+200*(1-o)),s=1.05,yaw=-.4,brow=1.2 if near_ else .3,m=mo(10,.9 if near_ else 0.,-.2 if near_ else .6),hr=(84.,-(130.,96.)[i]),kr='halt',ar=.2,br=-1,px=-.4,py=.6),5.6,t,hand=lambda G,wl,al,wr,ar:G.group([(blob([(wr[0]+4,wr[1]-26,0),(wr[0]+52,wr[1]-26,0),(wr[0]+46,wr[1]+24,0),(wr[0]+10,wr[1]+24,0)]),'#3E9FD0'),(tube([(wr[0]+48,wr[1]),(wr[0]+84,wr[1]-22)],[5,8]),'#3E9FD0')]));c.restore();G=Pic(c,5.);G.group([(R_(D_-76,-124,14,132),'#FFF6E6')])
    q=skq(t,x,y,s=s,yaw=.7,m=mo(15,.6,.6 if d<.1 else -.6),hl=(-86.,-190.),kl='offen',bl=-1,hr=(90.,-220.),kr='offen',br=1,**ey(-.1,.8,0.,.8,.2,.5));q['hip']=(q['hip'][0]-10*d,q['hip'][1]+30*d);q['chest']=(q['chest'][0]-60*d,q['chest'][1]+70*d);q['head']=(q['head'][0]-110*d,q['head'][1]+130*d)
    sh(c,x,y+12,90,.3);board(c,x,y+4,0,s*1.15,1.,t,5.,t*1.4);cat(c,dict(at=(x-34-40*d,y-206+70*d),s=.56,lid=.4,px=.7,ear=.6),6.,t);kit(c,q,6.,t);streaks(c,t,x-1200,x+1200,-460,300,14,a=.4)
# ------------------------------------------------------------------ two that missed
def throw(c,t,k):
    """from the roof across the street"""
    q=dict(s=.86,g=1.,ey=1.,lg=1.,px=-.9,py=.2,at=(2500.,640.),hf=(-300.,170.),ff=(420.,170.),lid=.3)
    if t>=HOPA: u=(t-HOPA)/14.;q.update(at=(2500+1500*u,640-1000*u+300*u*u),rot=-28.,hf=(-620.,330.),ff=(560.,60.),px=.7,lid=0.)
    if HOPA-5<=t<HOPA: q['at']=(2500.,700.);q['hf']=(-300.,100.);q['ff']=(420.,100.)
    sh(c,q['at'][0],792,520,.24);ferry(c,q,6.6,t);HOPA<=t<HOPA+10 and puffs(c,2300,790,(t-HOPA)/10.,9,150.,'#FFF6E6',.4,6.)
    x,y,s=1420.,790.,.8;K_=Ch((Q,KP(at=(x,y-14),s=s,p=(-6,30),c=(-20,34),h=(-26,36),yaw=.5,m=mo(14,.3,-.4),fl=(-60.,0.,0.),fr=(62.,0.,0.),bkl=1,hl=(-70.,-200.),hr=(-20.,-250.),kr='halt',ar=-2.2,br=1,wind=.4,**ey(.1,.9,-.1,.9,.7,-.2)),1,'hold'),(THR1-3,KP(at=(x,y-14),s=s,p=(-14,26),c=(-46,30),h=(-62,34),yaw=.5,m=mo(14,.3,-.4),fl=(-60.,0.,0.),fr=(62.,0.,0.),bkl=1,hl=(40.,-250.),kl='offen',bl=1,hr=(-120.,-270.),kr='halt',ar=-2.6,br=1,wind=.4,**ey(.1,.9,-.1,.9,.7,-.2)),5,'soft'),(THR1,KP(at=(x,y-14),s=s,p=(20,20),c=(56,30),h=(88,40),yaw=.7,m=mo(16,.7,-.4),fl=(-80.,0.,0.),fr=(66.,0.,0.),bkl=1,hl=(-40.,-230.),kl='offen',bl=-1,hr=(166.,-250.),kr='offen',ar=-.2,br=1,wind=-.6,**ey(.0,.9,.1,.9,.7,-.2)),3,'snap'),(HOPA+5,KP(at=(x,y-14),s=s,yaw=.5,m=mo(16,.7,-1.),fl=(-50.,0.,0.),fr=(50.,0.,0.),hl=(-60.,-200.),kl='offen',hr=(90.,-210.),kr='offen',br=1,**ey(-.2,.8,.7,.6,0,1.2)),5,'pop'))(t)
    sh(c,x,y,90);board(c,x-0,y,0,s*1.05,1.,t,5.4,0.);cat(c,dict(at=(x-150,y),s=.72,lid=.4,px=.7,py=-.2 if t<TRS-4 else .5,tw=1.5*sin(t*.3)),6.,t);kit(c,K_,6.,t,hand=(lambda G,wl,al,wr,ar:sticker(G.c,'snail',wr[0]+10,wr[1]-16,26,0,1.,.6,lw=4.)) if t<THR1+1 else None)
    if t>=THR1+1: u=(t-THR1-1)/14.;X=lerp(1560.,2520.,min(1,u*1.15));Y=lerp(600.,560.,min(1,u*1.15)) if u<.87 else 560+2300*(u-.87);sticker(c,'snail',X+(u>.87)*400*(u-.87),Y,34,t*.5,cos(t*.9),.8,lw=5.)
def snailtram(c,t,k):
    x=1900+min(1,(t-R)/6.)*120*(1 if t<SN0 else 1);u=EASE['pop'](clamp((t-SN0)/9.));x=1980+(t-R)*(.8);lw=5.6;ln(c,[(1000,1004),(x-300,1004)],18,'#E3C6FF',.8*u,False) if u>.5 else None;tram(c,dict(at=(x,1000.),s=1.15,sn=u,look=.4*sin(t*.2),wob=-6*sin(pi*u)),lw,t)
    if SN0-2<=t<SN0+5: bang(c,x-184,900,120,t,'#C98BFF');bang(c,x-184,900,70,t)
    if t>=SN0+10: # overtaken
        X=lerp(x-620,x+700,(t-SN0-10)/34.);sh(c,X,1108,60);oldie(c,'dede',dict(at=(X,1104.),s=1.25,yaw=.6,step=t*.42,bob=-3*abs(sin(t*.42)),px=-.7*(X>x-300)*(X<x+300)+.4,brow=.5,lid=.25,hr=(66.,-116.),kr='halt',ar=1.2,br=-1,hl=(-60.,-120.)),lw,t,hand=lambda G,wl,al,wr,ar:G.group([(tube([(wr[0]+2,wr[1]-8),(wr[0]+22,-2)],[5,4],False),'#8A5E48')]))
PX,PG=4200.,850.                          # the plank and its barrel
def market(c,t,k):
    lw=5.8;el=EASE['pop'](clamp((t-HITP)/6.));dn=t>=PLK;a=.23 if not dn else -.23;bx,by=PX,PG
    F(c,rrect(PX+520,PG-140,300,150,8),'#C98F55');[F(c,ell(PX+560+i*46,PG-146-(i%2)*12,24,24),('#E8423F','#F2A65A')[i%2]) for i in range(6)]
    G=Pic(c,lw);sh(c,bx,by+6,90);G.group([(blob([(bx-40,by-84,0),(bx-54,by-42),(bx-40,by,0),(bx+40,by,0),(bx+54,by-42),(bx+40,by-84,0)]),'#A8703A')],[(R_(bx+10,by-90,60,100),'#7E5028')]+[(R_(bx-70,by-y_,140,8),'#5A5E78') for y_ in(70,24)]);c.save();c.translate(bx,by-94);c.rotate(math.degrees(a)*-1. if 0 else math.degrees(a)*1.);G.group([(rrect(-330,-10,660,20,4),'#D9A05A')],[(R_(-340,2,680,12),'#A8703A')]);c.restore()
    e=lambda s_:(bx+s_*300*cos(a),by-94+s_*300*sin(a))
    # she stands on the low end, he comes down on the high one
    L0=e(-1) if a<0 else e(1);kx,ky=e(1)
    if t<CATA:
        K_=Ch((S,KP(at=(kx,ky-10),s=.62,p=(-10,10),c=(-40,14),h=(-54,18),yaw=-.5,nod=-.5,face=-1,m=mo(14,.3,-.4),hl=(50.,-250.),kl='offen',bl=1,hr=(-110.,-280.),kr='halt',ar=-2.6,br=1,fl=(-50.,0.,0.),fr=(50.,0.,0.),**ey(.1,.6,-.8,.9,.7,-.2)),1,'hold'),(THR2,KP(at=(kx,ky-10),s=.62,p=(10,10),c=(30,4),h=(50,2),yaw=.5,nod=-.6,face=-1,m=mo(16,.7,-.4),hl=(-60.,-230.),kl='offen',bl=-1,hr=(130.,-330.),kr='offen',ar=-1.,br=1,fl=(-50.,0.,0.),fr=(50.,0.,0.),**ey(.0,.7,-.9,.9,.7,-.2)),3,'snap'),(HITP+5,KP(at=(kx,ky-10),s=.62,yaw=.5,nod=-.6,face=-1,m=mo(14,.6,-1.),hl=(-60.,-200.),kl='offen',hr=(70.,-210.),kr='offen',fl=(-40.,0.,0.),fr=(40.,0.,0.),**ey(-.2,.7,-.8,.6,0,1.2)),5,'pop'),(PLK-8,KP(at=(kx,ky-10),s=.62,yaw=-.2,nod=.6,face=-1,m=mo(10,.2,-.9),hl=(-60.,-200.),kl='offen',hr=(70.,-210.),kr='offen',fl=(-40.,0.,0.),fr=(40.,0.,0.),**ey(-.2,.2,.9,.5,-.4,1.3)),5,'pop'))(t);kit(c,K_,lw/.62*.75,t,hand=(lambda G,wl,al,wr,ar:sticker(G.c,'elef',wr[0]+8,wr[1]-16,26,0,1.,.6,lw=4.)) if t<THR2+1 else None);cat(c,dict(at=(kx+86,ky-2),s=.56,face=-1,lid=.4,px=.6,py=-.6),6.,t)
    else: u=(t-CATA)/9.;c.save();c.translate(kx+30,ky-1500*u+100*u*u);kit(c,KP(at=(0.,0.),s=.62,h=(0,14),yaw=.1,nod=-.4,m=mo(17,1.2,-.6),hl=(-60.,-60.),hr=(60.,-60.),kl='offen',kr='offen',fl=(-20.,20.,.6),fr=(20.,20.,.6),wind=-.4,**ey(-.4,.0,-.8,.45,0,1.4)),lw/.62*.75,t);cat(c,dict(at=(90.,-80.),s=.56,pose='air',lid=.35,px=0.),6.,t);c.restore();[ln(c,[(kx-60+i*34,ky),(kx-60+i*34,ky-1300*min(1,u*1.4))],9-i%3*2,'#FFFFFF',.7*(1-u)) for i in range(5)]
    if THR2+1<=t<HITP: u=(t-THR2-1)/float(HITP-THR2-1);sticker(c,'elef',lerp(kx-110,3830,u),lerp(ky-240,120.,u),32,t*.5,cos(t*.9),.8,lw=5.)
    # a pigeon was passing
    if t<DROPP: px,py=lerp(3300.,3830.,clamp((t-S)/float(HITP-S))) if t<HITP else 3830+(t-HITP)*8,130.+10*sin(t*.8);pigeon(c,dict(at=(px,py+40),s=1.5,el=el,fly=1,wing=.7*sin(t*1.6)*(1-el*.6)-.2,lid=.3 if t<HITP else 0.,px=.6),lw,t);HITP<=t<HITP+4 and bang(c,3830,100,110,t,'#6FB4FF');t>=HITP and sticker(c,'elef',px-20,py-12,17,.2,1.,0,lw=3.4)
    else: X,Y=e(-1);u=clamp((t-DROPP)/float(PLK-DROPP));py=lerp(130.,(PG-94-300*sin(.23)) if 0 else PG-94+300*sin(-.23)*1.-6,u**2.2) if not dn else e(-1)[1]-8;px=lerp(3890.,X,min(1,u*1.2));sh(c,X,PG+6,70*u);pigeon(c,dict(at=(px,py),s=1.5,el=1.,lid=0. if not dn else .4,px=0.,sq=1.12 if not dn and u>.2 else 1-.3*math.exp(-(t-PLK)/3.) if dn else 1.,wing=-.9 if not dn else 0.),lw,t);sticker(c,'elef',px-20,py-54,17,.2,1.,0,lw=3.4);not dn and [ln(c,[(px-40+i*26,py-150),(px-40+i*26,py-420)],7,'#FFFFFF',.6*u) for i in range(4)]
    if dn and t<PLK+10: X,Y=e(-1);puffs(c,X,PG,(t-PLK)/10.,10,130.,'#FFF6E6',.4,5.)
# ------------------------------------------------------------------ at the top of the jump
def apex(c,t,k):
    """two who meet where nobody meets"""
    u=(t-T)/float(APX-T);kx=lerp(560.,760.,clamp(u)) ;ky=lerp(1500.,420.,EASE['soft'](clamp(u))) if t<APX else 420+4*sin(t*.3);fx=lerp(3200.,2060.,EASE['soft'](clamp(u))) if 1 else 0;fy=lerp(1500.,330.,EASE['soft'](clamp(u))) if t<APX else 330+5*sin(t*.25+1)
    q=dict(at=(fx,fy),face=-1,s=.95,g=1.,ey=1.,lg=1.,rot=lerp(20.,0.,clamp(u)),px=.8,py=.1,hf=(lerp(-620.,-420.,clamp(u)),320.),ff=(520.,190.),lid=.2 if t<ZIP-6 else 0.)
    f=(1180.+22*sin(t*.6),300.+18*cos(t*.8))
    if ZIP<=t<ZIP+8:
        v=EASE['snap'](clamp((t-ZIP)/2.)) if t<ZIP+3 else 1-EASE['fall'](clamp((t-ZIP-3)/4.));loc=((f[0]-fx)/.95*-1,(f[1]-fy)/.95);S0_=(440.,-20.);e_=(lerp(S0_[0],loc[0],v),lerp(S0_[1],loc[1],v));q['m']=.7 if t<ZIP+7 else .2;q['tongue']=[(lerp(S0_[0],e_[0],.5),lerp(S0_[1],e_[1],.5)-30),e_] if v>.04 else None
    if t>=ZIP+8: q['happy']=1 if t<IDEAF+4 else 0
    ferry(c,q,6.4,t);t<ZIP+2 and fly1(c,*f,t,2.6)
    K_=Ch((T,KP(yaw=.3,nod=-.4,m=mo(16,1.1,-.6),hl=(-70.,-90.),hr=(70.,-90.),kl='offen',kr='offen',fl=(-24.,16.,.6),fr=(24.,16.,.6),wind=-.4,**ey(-.3,.2,-.7,.5,0,1.3)),1,'hold'),(APX-8,KP(yaw=.6,m=mo(12,.3,-.4),hl=(-90.,-260.),hr=(90.,-260.),kl='offen',kr='offen',bl=-1,br=1,fl=(-50.,-10.,.4),fr=(40.,-30.,.6),wind=.3,**ey(-.2,.9,-.1,.6,0,1.)),9,'soft'),(ZIP+1,KP(c=(-10,0),h=(-20,2),yaw=.6,m=mo(9,.4,-.4),hl=(-90.,-240.),hr=(70.,-250.),kl='offen',kr='offen',bl=-1,br=1,fl=(-50.,-10.,.4),fr=(40.,-30.,.6),wind=.8,**ey(-.4,.7,.1,.45,0,1.4)),3,'snap'),(IDEAF,KP(h=(0,-6),yaw=.3,m=mo(21,.2,1.2),hl=(-60.,-180.),hr=(96.,-320.),kr='zeig',ar=-pi/2+.2,br=1,fl=(-50.,-10.,.4),fr=(40.,-30.,.6),wind=.2,**ey(-.1,.3,-.1,.9,0,1.)),5,'pop'))(t)
    K_.update(at=(kx,ky+240),s=1.1);kit(c,K_,5.6,t);cat(c,dict(at=(kx-230,ky+70+10*sin(t*.4)),s=1.,pose='air',lid=.4 if t<ZIP else .1,px=.8,rot=8*sin(t*.2)),5.4,t)
def stickfly(c,t,k):
    """if you want to lead a frog somewhere"""
    f=t>=STKF;v=clamp((t-STKF)/6.);bz=t>=BZZ;y=6*sin(t*1.9) if bz else 0.
    if f: rays(c,0,-330,t,'#FF6A7E',.35*(1-clamp((t-STKF)/14.)),20,280,1500)
    K_=Ch((U,KP(yaw=.2,m=mo(18,0,1.1),hl=(-70.,-190.),hr=(80.,-330.),kr='halt',ar=-1.4,br=1,fl=(-50.,-10.,.4),fr=(40.,-30.,.6),wind=.3,**ey(.2,.5,-.4,1.,.5,0.)),1,'hold'),(STKF-5,KP(yaw=.2,m=mo(18,0,1.1),hl=(-70.,-190.),hr=(110.,-420.),kr='halt',ar=-1.8,br=1,fl=(-50.,-10.,.4),fr=(40.,-30.,.6),wind=.3,**ey(.2,.5,-.8,1.,.5,0.)),5,'soft'),(STKF-1,KP(h=(-4,8),sq=.92,yaw=.1,m=mo(16,.5,.3),hl=(-70.,-190.),hr=(34.,-430.),kr='flach',ar=-2.6,br=1,fl=(-50.,-10.,.4),fr=(40.,-30.,.6),wind=.3,**ey(1.)),3,'snap'),(STKF+5,KP(h=(0,-6),yaw=.1,m=mo(15,.7,-.3),hl=(-90.,-260.),hr=(90.,-260.),kl='offen',kr='offen',bl=-1,br=1,fl=(-40.,-24.,.6),fr=(36.,-40.,.7),wind=.5,**ey(-.2,.1,.0,.6,0,1.)),5,'pop'),(BZZ+4,KP(h=(0,-4),yaw=.35,m=mo(21,.4,1.2),hl=(-60.,-180.),hr=(66.,-190.),kl='faust',kr='faust',fl=(-40.,-24.,.6),fr=(36.,-40.,.7),wind=.8,**ey(-.1,.4,.0,1.,.4,0.)),5,'pop'))(t);K_.update(at=(0.,y),goo=1. if t>=STKF+2 else 0.,fly=v)
    kit(c,K_,4.6,t,hand=(lambda G,wl,al,wr,ar:sticker(G.c,'fly',wr[0]+6,wr[1]-20,26,0,1.,.7,lw=4.)) if t<STKF else None)
    if t>=STKF: sticker(c,'fly',K_['head'][0]+34,K_['head'][1]-62+y,20,.3,.9,.4,lw=3.6)
    if STKF<=t<STKF+4: bang(c,40,-430,110,t);
    if bz: cat(c,dict(at=(-20,56+y),s=.95,pose='air',lid=.4,px=.3,py=-.8,rot=4*sin(t*.5)),4.8,t)
def hungry(c,t,k):
    u=EASE['pop'](clamp((t-WIDE)/5.));q=dict(at=(0.,0.),g=1.,ey=1.,lg=1.,px=0.,py=-.1,pr=lerp(.7,1.55,u),lid=lerp(.35,-.0,u),m=.0,jump=.4)
    if t>=WIDE+4: v=clamp((t-WIDE-4)/8.);a=lerp(-1.,1.,v);q['m']=.18;q['tongue']=[(a*150,-20-30*0),(a*230,-70-40*(1-abs(a)))];q['tw']=(26,24,26)
    ferryf(c,q,7.,t)
# ------------------------------------------------------------------ the chase
def flyk(t,s=1.,**k): return dict(KP(c=(26,20),h=(50,40),hip=(0.,-186.),yaw=.6,m=mo(17,.6,.6),fl=(-70.,-120.,1.3),fr=(-40.,-60.,1.1),bkl=1,bkr=1,hl=(10.,-230.),hr=(130.,-300.),kl='faust',kr='faust',al=-.6,ar=-.4,bl=-1,br=1,wind=1.4,goo=1.,fly=1.,**ey(-.1,.5,0.,1.,.4,0.)),s=s,rot=24.,**k)
def ktr(c,q,t,lw=5.,cl=True):
    kit(c,q,lw,t);x,y=q['at'];s=q['s']*q['face'];cl and cat(c,dict(at=(x-96*s,y-60*q['s']+4*sin(t)),s=.62*q['s'],face=q['face'],pose='air',lid=.4,px=.6,rot=50*q['face']),lw,t)
def front(c,t,k):
    """he's behind us"""
    u=(t-W1)/float(W2-W1);kx,ky=320*sin(t*.22),470+110*cos(t*.31);j=abs(sin((t-W1)*pi/15.));q=dict(at=(60*sin(t*.1),260-150*j),s=1.05+.15*u,g=1.,ey=1.,lg=1.,px=clamp(kx/500.,-1,1),py=.6,pr=1.45,jump=j,m=.35)
    for i,f in enumerate((TG1,TG2,TG3)):
        if f-1<=t<f+8:
            v=EASE['snap'](clamp((t-f+1)/3.)) if t<f+3 else 1-EASE['fall'](clamp((t-f-3)/5.));tx,ty=((-1,1,-1)[i]*430+kx*.2-q['at'][0])/q['s'],(560-q['at'][1])/q['s'];q['m']=.95;q['tongue']=[(tx*.5*v,-20+(ty*.35)*v),(tx*v,60+(ty-60)*v)] if v>.05 else None;q['tw']=(30,52,96)
    ferryf(c,q,6.6,t)
    for i,f in enumerate((TG1,TG2,TG3)):
        if f+1<=t<f+7: bang(c,(-1,1,-1)[i]*430+kx*.2,580,130*(1-(t-f-1)/7.)+20,t)
    K_=flyk(t,.9,at=(kx,ky+250),face=1);K_.update(rot=26*sin(t*.22+1.2),yaw=.1,nod=.2,**ey(-.1,0.,.2,1.,.4,.4));ktr(c,K_,t,5.2)
TWX=3380.
def around(c,t,k):
    """round the tower, and once more"""
    ph=(t-W2)*.42;x=TWX+470*cos(ph+2.4);y=-120+120*sin(ph*1.)-14*(t-W2)*.6;be=0.
    if t>=WRAP: be=EASE['soft'](clamp((t-WRAP)/float(SPR-WRAP)))*(1 if t<SPR else 0)
    if t>=SPR: be=-.6*math.exp(-(t-SPR)/3.)*cos((t-SPR)*1.1)
    fx=1900+0*be;fy=360.;q=dict(at=(fx+260*be*(t<SPR)*0,fy),s=.86,g=1.,ey=1.,lg=1.,px=.8,py=-.4,pr=1.3,m=.7,hf=(-300.,170.),ff=(420.,170.),rot=-6.)
    if t>=SPR: u=(t-SPR)/8.;q.update(at=(fx+1700*u,fy-900*u+500*u*u),rot=360*u*.8,happy=0,pr=.5,hf=(-560.,300.),ff=(560.,60.),m=.9)
    behind=sin(ph)<0
    def twr(): c.save();c.translate(TWX,900);c.skew(-.42*be,0);c.translate(-TWX,-900);tower(c,TWX,900,1.7);c.restore()
    K_=flyk(t,.62,at=(x,y+120),face=1 if sin(ph+2.4)<0 else -1)
    if t<SPR and behind: ktr(c,K_,t,6.)
    twr()
    if t<SPR:
        def tip_(): a=clamp((t-W2-3)/5.);return a
        a=tip_();n=clamp((t-W2-6)/float(WRAP-W2-6));sk=lambda Y:TWX+.42*be*(900-Y)
        S0_=(fx+430*.86,fy-20);Y0=-60.
        if a>0:
            G=Pic(c,7.);e=(sk(Y0)-110,Y0);G.group([(tube([S0_,lerpp(lerpp(S0_,e,.5),(0,0),0),(lerp(S0_[0],e[0],a),lerp(S0_[1],e[1],a))],[26,22,24]),'#F0707A')])
            for i in range(3):
                v=clamp(n*3-i);yy=Y0+20-i*74
                if v>0: G.group([(tube([(sk(yy)-116,yy),(sk(yy)-40,yy-10+22),(sk(yy)-116+232*v,yy-34+20*(1-v))],[24,25,24]),'#F0707A')],[(tube([(sk(yy)-116,yy+9),(sk(yy)-40,yy+22),(sk(yy)-116+232*v,yy-24+20*(1-v))],[7,7,7]),'#C94A62')])
    q['at'][0]<4200 and ferry(c,q,6.6,t)
    if t<SPR and not behind or t>=SPR: ktr(c,K_ if t<SPR else dict(K_,at=(TWX+500+60*(t-SPR),y+60),face=1),t,6.)
    if SPR<=t<SPR+5: bang(c,TWX-120,-60,160,t)
def under(c,t,k):
    """the ones who were left"""
    u=(t-W3)/float(X-W3);x=lerp(700.,4300.,u);tram(c,dict(at=(2240.,1000.),s=1.15,sn=1.,look=.8*sin(t*.3)),5.8,t);ln(c,[(400,1004),(1940,1004)],18,'#E3C6FF',.8)
    pigeon(c,dict(at=(3150.,852.),s=1.4,el=1.,lid=.4,px=-.6),5.6,t)
    K_=flyk(t,.72,at=(x,820-140*sin(pi*clamp((x-1500)/1500.))+20*sin(t*.6)));fx=x-1050;j=clamp((fx-1350)/1700.);h=520*4*j*(1-j) if 0<j<1 else 60*abs(sin(t*.4));q=dict(at=(fx,820-h),s=.80,g=1.,ey=1.,lg=1.,px=.8,py=.0,pr=1.4,m=.7+.1*sin(t),rot=-18*cos(j*pi) if 0<j<1 else 0.,hf=(-520.,240.) if 0<j<1 else (-300.+60*sin(t*.7),180.),ff=(540.,150.) if 0<j<1 else (420.+60*cos(t*.7),180.));sh(c,fx,1010,480,.24);ferry(c,q,6.4,t);ktr(c,K_,t,5.8);streaks(c,t,x-1500,x+1300,300,900,16,a=.5)
def bait(c,t,k):
    """the other quay"""
    water(c,-1000,3300,880,t);dq=dict(at=(1900.,QY),s=PS*1.15,yaw=-.7,face=1,px=-.8,py=-.6,brow=1.,m=mo(9,.6 if t>X+10 else 0.,-.2),hr=(62.,-150.),kr='halt',ar=-1.2);x=lerp(-200.,1360.,(t-X)/float(EAT-X));y=560+30*sin(t*.5);fx=x-900+260*clamp((t-X)/20.);fy=lerp(760.,470.,EASE['soft'](clamp((t-X)/float(EAT-X))));q=dict(at=(fx,fy),s=1.0,g=1.,ey=1.,lg=1.,px=.9,pr=1.5,m=.8,rot=-14.,hf=(-620.,300.),ff=(560.,60.))
    if t>=EAT-2:
        v=EASE['snap'](clamp((t-EAT+2)/2.)) if t<EAT else 1-EASE['fall'](clamp((t-EAT)/4.));P1=lambda p:rot(((p[0]-fx),(p[1]-fy)),math.radians(14.));e1=P1((x+20,y));S0_=(440.,-20.);e_=(lerp(S0_[0],e1[0],v),lerp(S0_[1],e1[1],v));q['tongue']=[(lerp(S0_[0],e_[0],.5),lerp(S0_[1],e_[1],.5)-20),e_] if v>.05 else None
        if t>=CLO: q['m']=0.;q['tongue']=None;q['happy']=1;q['at']=(fx,fy-20*(1-math.exp(-(t-CLO)/4.)));x=9999.
        else: w=add((fx,fy),rot(e_,math.radians(-14.)));t>=EAT and (x:=w[0],y:=w[1])
        if t>=EAT: q['at']=(1360.-900+260,fy);
    quay2(c);sh(c,1900,QY+2,40);oldie(c,'dede',dq,6.4,t,hand=lambda G,wl,al,wr,ar:flowersb(G.c,wr[0]+4,wr[1],.15))
    sh(c,q['at'][0],900,520,.2);ferry(c,q,6.4,t);x<9000 and ktr(c,flyk(t,.62,at=(x,y+120)),t,6.);EAT-1<=t<EAT+3 and bang(c,x,y,110,t)
def under2(c,t,k):
    """something is between him and the sun"""
    quay2(c);u=clamp((t-SHD)/9.);q=Ch((Y,dict(at=(1900.,QY),s=PS*1.15,yaw=-.2,px=-.2,py=-.2,brow=.4,m=mo(9,0.,.3),hr=(62.,-150.),kr='halt',ar=-1.2,tilt=0.),1,'hold'),(SHD+3,dict(at=(1900.,QY),s=PS*1.15,yaw=-.2,px=-.2,py=-1.,brow=1.4,m=mo(11,.9,-.4),hr=(62.,-150.),kr='halt',ar=-1.2,tilt=-.12),6,'soft'))(t);sh(c,1900,QY+2,40);oldie(c,'dede',q,6.,t,hand=lambda G,wl,al,wr,ar:flowersb(G.c,wr[0]+4,wr[1],.15))
# ------------------------------------------------------------------ out of the mouth
def peel(c,t,k):
    """very close: his lips, and a sticker"""
    F(c,R_(-1400,-1000,2800,1000),FG);F(c,R_(-1400,-1000,2800,300),WHT);F(c,R_(-1400,-720,2800,30),INK);[F(c,ell(x,y,r,r*.6),FGD,.8) for x,y,r in((-900,-480,120),(-420,-600,70),(600,-540,90),(980,-300,130),(-700,-180,80))]
    op=EASE['pop'](clamp((t-HANDO)/6.))*60;tr=6*sin(t*2.4) if t<HANDO+4 else 0;F(c,B([(-1400,60+tr,0),(-500,30+tr),(0,10-op*.4+tr),(500,30+tr),(1400,60+tr,0),(1400,1000,0),(-1400,1000,0)]),FGD);F(c,B([(-1400,80,0),(-420,60),(0,40+op),(420,60),(1400,80,0),(1400,1000,0),(-1400,1000,0)]),FG);F(c,B([(-420,46,0),(0,10-op*.4),(420,46,0),(0,44+op)]),'#5A1530');ln(c,[(-1400,64+tr),(-420,46+tr*.5),(0,12-op*.4),(420,46+tr*.5),(1400,64+tr)],14,INK,1.,True);op>4 and ln(c,[(-420,48),(0,42+op),(420,48)],12,INK,1.,True)
    sx,sy=-330.,-330.;G=Pic(c,9.)
    if t>=HANDO:
        X=Ch((HANDO,(40.,30.),1,'hold'),(HANDO+1,(60.,-250.),6,'pop'),(HANDO+8,(sx+150,sy+60),6,'soft'),(RIP-2,(sx+128,sy+74),2,'snap'),(RIP,(300.,-420.),4,'pop'))(t);a=atan2(X[1]-40,X[0]-0);got=t>=RIP-1
        G.group([(p,SK) for p in handp(X,a if t<HANDO+8 else a-.5,'offen' if t<HANDO+8 else 'halt',4.2,1)]+[(tube([(10.,60.),lerpp((10,60),X,.6),X],[58,52,40]),SK)],[],root=[(10,80,70)]);G.group([(tube([(0.,110.),lerpp((0,60),X,.42)],[100,92],False),JA)],[(tube([(34.,110.),add(lerpp((0,60),X,.42),(34,0))],[44,40],False),JAD)],root=[(0,130,110)]);G.group([(tube([lerpp((0,60),X,.40),lerpp((0,60),X,.52)],[80,76],False),BK)])
        # what the lips hide
        c.save();c.clipRect(skia.Rect.MakeLTRB(-1400,46,1400,1000));F(c,B([(-1400,80,0),(-420,60),(0,40+op),(420,60),(1400,80,0),(1400,1000,0),(-1400,1000,0)]),FG);c.restore();ln(c,[(-420,48),(0,42+op),(420,48)],12,INK,1.,True)
    if t<RIP: pl=clamp((t-RIP+7)/7.) if t>=RIP-7 else 0.;sticker(c,'frog',sx,sy,150,-.1,1.,.6,pl,9.)
    else: sticker(c,'frog',X[0]+20,X[1]-130,130,.3+.1*sin(t),1.,1.,0,9.);rays(c,sx,sy,t,'#FFFFFF',.7,18,150,1700)
# ------------------------------------------------------------------ arrivals
FXE,FYE=690.,930.                         # where the ferry belongs
def arrive(c,t,k):
    lw=5.4;water(c,-1000,3300,880,t);wet=t>=SPL+3
    if t<FALL: y=250+6*sin(t*.5)*(t>=HANG);g=1-clamp((t-AA)/3.);q=dict(at=(FXE,y),s=1.0,g=g,ey=g,lg=g,rot=-14*(1-clamp((t-AA)/4.)),smoke=1,hf=(-560.,260.),ff=(560.,60.))
    elif t<SPL: u=(t-FALL)/float(SPL-FALL);q=dict(at=(FXE,lerp(250.,FYE,u*u)),s=1.0,rot=0.,sy=1.03,smoke=0)
    else: u=t-SPL;q=dict(at=(FXE,FYE+70*math.exp(-u/6.)*cos(u*.55)),s=1.0,rot=3*math.exp(-u/9.)*sin(u*.5),sy=1-.12*math.exp(-u/2.5),smoke=1)
    ferry(c,q,lw,t)
    if t<AA+7: puffs(c,FXE+100,300,(t-AA)/7.,14,520.,'#CFF7B0',.55,6.)
    if t>=SPL: # the water comes back up to his belly
        lin(c,R_(-1000,944,2500,800),944,1400,['#35A6B4','#1F7A98','#155A7C'])
    if SPL<=t<SPL+22: u=(t-SPL)/22.;splash(c,FXE+100,940,u,3.0)
    quay2(c);bollard(c,1570,QY+4,lw)
    if SPL+2<=t<SPL+16: u=(t-SPL-2)/14.;F(c,B([(1420,960,0),(1500,960-760*sin(pi*min(1,u*1.1))),(1720+260*u,860-420*sin(pi*u)),(2060+120*u,850,0)]),'#BFF2EC',.92*(1-u*.6))
    if t>=ROPE: u=clamp((t-ROPE)/6.);x0,y0=FXE+640.,820.;e=(lerp(x0,1570,u),lerp(y0,QY-40,u)-160*4*u*(1-u)*.5);ln(c,[(x0,y0),((x0+e[0])/2,max(y0,e[1])+26*u),e],8,INK,1.,True);ln(c,[(x0,y0),((x0+e[0])/2,max(y0,e[1])+26*u),e],4,'#F4E3C6',1.,True);u>=1 and c.drawPath(ell(1570,QY-34,26,9),skia.Paint(AntiAlias=True,Color=col('#F4E3C6'),Style=skia.Paint.kStroke_Style,StrokeWidth=7))
    if t>=ROPE+3: u=EASE['fall'](clamp((t-ROPE-3)/float(RAMP-ROPE-3)));a=lerp(-1.4,.02,u);p0=(FXE+610.,824.);p1=(p0[0]+cos(a)*300,p0[1]+sin(a)*300);G=Pic(c,lw);G.group([(tube([p0,p1],[9,9],False),'#D9A05A')],[(tube([add(p0,(0,5)),add(p1,(0,5))],[4,4],False),'#A8703A')])
    q=dict(at=(1900.,QY),s=PS*1.15,yaw=-.5,px=-.8,py=-.7 if t<SPL else 0.,brow=1.2,m=mo(11,.9,-.4),hr=(62.,-150.),kr='halt',ar=-1.2)
    if wet: q.update(lid=1.,m=mo(9,0,-.3),brow=.2,tilt=.06*sin(t*.9)*math.exp(-(t-SPL)/20.))
    sh(c,1900,QY+2,44);oldie(c,'dede',q,6.4,t,hand=lambda G,wl,al,wr,ar:flowersb(G.c,wr[0]+4,wr[1],.15,1.,4.,0. if not wet else 1.));wet and [F(c,B([(1900+a,QY-250+((t*7+a*3)%200),0),(1906+a,QY-236+((t*7+a*3)%200)),(1900+a,QY-228+((t*7+a*3)%200)),(1894+a,QY-236+((t*7+a*3)%200))]),'#8FE4F2') for a in(-50,-20,24,52)]
def meet(c,t,k):
    """he's early, she's on time"""
    lw=6.;water(c,-1000,3300,880,t);ferry(c,dict(at=(FXE,FYE+3*sin(t*.15)),s=1.),lw,t);lin(c,R_(-1000,944,2500,800),944,1400,['#35A6B4','#1F7A98','#155A7C']);quay2(c);bollard(c,1570,QY+4,lw);G=Pic(c,lw);G.group([(tube([(FXE+610,824),(FXE+910,830)],[9,9],False),'#D9A05A')])
    # the others
    for i,(w,x,gr) in enumerate((('kap',1470.,.9),('dede',1390.,1.))): v=clamp((t-BB-14-i*6)/12.);X=lerp(1300.,x+130,v);oldie(c,w,dict(at=(X,824+12*clamp((X-1500)/100.)),s=PS*1.15,yaw=.5,lid=.55,green=1.,civ=2 if w=='kap' else 0,m=mo(9,.2,-1.),tilt=.12*sin(t*.35+i),rot=6*sin(t*.3+i),hl=(-44.,-120.),hr=(36.,-120.),step=t*.5 if v<1 else None),lw,t)
    u=clamp((t-BB)/float(STEPN+8-BB));nx=lerp(1560.,1792.,u);st=t*1.0 if u<1 else None
    nq=Ch((BB,dict(yaw=.6,px=.7,brow=.4,m=mo(13,0,1.),hl=(-74.,-66.),hr=(62.,-60.),kr='ruhe',br=-1,lid=0.,hap=1,tilt=0.),1,'hold'),(POTL-8,dict(yaw=.6,px=.7,brow=.8,m=mo(14,.4,1.),hl=(-74.,-66.),hr=(70.,-110.),kr='flach',br=-1,lid=0.,hap=1,tilt=.05),6,'soft'),(KISS-6,dict(yaw=.8,px=.7,brow=.5,m=mo(8,0,.2),hl=(-60.,-110.),hr=(76.,-120.),kr='flach',br=1,lid=1.,hap=1,tilt=.12),6,'soft'))(t);nq.update(at=(nx,QY-(10*sm(KISS-6,KISS,t))),s=PS*1.15,step=st,bob=-4*abs(sin(t*1.)) if u<1 else 0.)
    kn=sm(KISS-8,KISS-1,t);dq=Ch((BB,dict(yaw=-.6,px=-.8,py=.2,brow=.4,m=mo(9,0,-.2),hr=(62.,-150.),kr='halt',ar=-1.2,lid=.2,hap=1,tilt=0.),1,'hold'),(STEPN+6,dict(yaw=-.6,px=-.8,py=.4,brow=1.2,m=mo(11,.5,.8),hr=(62.,-150.),kr='halt',ar=-1.2,lid=0.,hap=1,tilt=0.),6,'pop'),(POTL,dict(yaw=-.6,px=-.8,py=.7,brow=1.,m=mo(12,0,1.),hr=(-70.,-150.),kr='halt',ar=-1.8,lid=0.,hap=1,tilt=.04),7,'soft'),(KISS,dict(yaw=-.4,px=-.4,py=.0,brow=1.1,m=mo(14,0,1.2),hr=(-70.,-150.),kr='halt',ar=-1.8,lid=1.,hap=1,tilt=-.10),3,'pop'))(t);dq.update(at=(1900.,QY),s=PS*1.15)
    sh(c,nx,QY+2,46);sh(c,1900,QY+2,44);trolley_(c,nx-62,QY+2,PS*1.15,.1 if u<1 else 0.,.0,t);oldie(c,'dede',dq,lw,t,hand=lambda G,wl,al,wr,ar:flowersb(G.c,wr[0]+4,wr[1],.15,1.,4.,1. if t<KISS else 1-EASE['pop'](clamp((t-KISS)/5.))));oldie(c,'nene',nq,lw,t)
    if t>=KISS: u=(t-KISS)/12.;[heart(c,1850+a,QY-250-120*u-b,(16+8*u)*(1-.3*u)) for a,b in((-20,0),(24,30))]
def heart(c,x,y,r): p=B([(x,y+r,0),(x-r,y-r*.1),(x-r*.55,y-r*.8),(x,y-r*.35,0),(x+r*.55,y-r*.8),(x+r,y-r*.1)]);F(c,p,'#E8423F');edge(c,p,4)
def ontime(c,t,k):
    F(c,R_(-1100,-700,2200,1400),'#8A5A44');[F(c,R_(-1100+i*150,-700,5,1400),'#6E4636') for i in range(16)];F(c,rrect(-600,-470,760,430,20),'#5A3A2E');F(c,rrect(-580,-450,720,390,12),SKM);F(c,ell(-330,-300,150,44),'#FFFFFF');F(c,R_(-580,-150,720,90),'#8CCBCB')
    F(c,ell(420,-250,150,150),'#C98A4A');F(c,ell(420,-250,124,124),'#FFF6E6');[ln(c,[polar((420,-250),i*pi/6,96),polar((420,-250),i*pi/6,112)],8,'#3A2A2E') for i in range(12)];ln(c,[(420,-250),polar((420,-250),pi*(8.17*30/180.)-pi/2,62)],12,'#3A2A2E');ln(c,[(420,-250),polar((420,-250),-pi/2+pi/3.*1.0+(t-CC)*0,96)],8,'#3A2A2E')
    F(c,R_(-1100,170,2200,600),'#6E4636');F(c,R_(-1100,170,2200,26),'#C98A4A');v=EASE['soft'](clamp((t-SIPC)/6.))*(1-EASE['soft'](clamp((t-SIPC-8)/6.)));u=clamp((t-CC-3)/6.);q=dict(at=(40.,480.),s=2.3,yaw=lerp(.0,.7,EASE['soft'](u)),lid=lerp(.42,1.,v),px=.8*u,py=-.3*u,m=mo(11,0,.5 if t>SIPC+12 else .1),hl=(-90.,-110.),hr=(lerp(74.,40.,v),lerp(-164.,-206.,v)),kr='halt',ar=-.5,br=-1);oldie(c,'kap',q,5.,t,hand=lambda G,wl,al,wr,ar:teaglass(G.c,wr[0]+18,wr[1]+4,1.25,0,3.4,.8-.55*sm(SIPC,SIPC+8,t)))
def holes(c,t,k):
    """nine, eight"""
    water(c,-1000,3300,880,t);quay2(c);bollard(c,1980,QY+6,6.);gone=['snail','elef']+[n for n,f in(('frog',ST1_),('gecko',ST2_),('fly',ST3_)) if t<f];x,y,s=1980.,QY,.8;lk=t>=HOLE
    K_=Ch((DD,KP(at=(x,y),s=s,**{**SITK,**dict(yaw=.4,nod=.4,m=mo(14,0,.6),hl=(10.,-150.),kl='flach',al=.2,bl=1,hr=(96.,-190.),kr='halt',ar=.6,br=-1,**ey(.25,.6,.8))}),1,'hold'),(HOLE,KP(at=(x,y),s=s,**{**SITK,**dict(yaw=.4,nod=.4,m=mo(10,.1,-.5),hl=(10.,-150.),kl='flach',al=.2,bl=1,hr=(96.,-190.),kr='zeig',ar=.9,br=-1,**ey(-.1,.6,.8,.7,0,1.))}),5,'pop'),(LOOKC,KP(at=(x,y),s=s,**{**SITK,**dict(yaw=-.5,m=mo(17,.3,.1),hl=(10.,-150.),kl='flach',al=.2,bl=1,hr=(76.,-140.),kr='flach',ar=.3,br=-1,**ey(-.1,-.9,.2,.7,-.5,1.))}),5,'pop'))(t)
    if ST1_-6<=t<HOLE: p={0:(66.,-176.),1:(96.,-176.),2:(150.,-172.)};i=0 if t<ST1_+3 else 1 if t<ST2_+3 else 2;f=(ST1_,ST2_,ST3_)[i];u=abs(t-f)/5.;K_['hr']=(p[i][0]+6,p[i][1]-46*min(1,u))
    sh(c,x+20,y+6,100);sh(c,x-190,y+4,50);cat(c,dict(at=(x-190,y+2),s=1.0,lid=.4 if t<LOOKC else .55,px=.7 if t<LOOKC+2 else 1.,py=0.,ear=.3,tw=1.5*sin(t*.2)),6.,t)
    def held(G,wl,al,wr,ar): sheet_(G.c,92,-170,.47,.10,gone,None,4.4)
    kit(c,dict(K_,lb=0),5.6,t,back=None,hand=lambda G,wl,al,wr,ar:(held(G,wl,al,wr,ar),[G.group([(p,SK) for p in handp(wr,ar,K_['kr'],.92,-1)])]));[F(c,B([(x+a,y-300+((t*6+a*3)%240),0),(x+6+a,y-286+((t*6+a*3)%240)),(x+a,y-278+((t*6+a*3)%240)),(x-6+a,y-286+((t*6+a*3)%240))]),'#8FE4F2') for a in(-60,-24,34)]
def evening(c,t,k):
    x=2700.+(t-EE)*.5;lw=5.8;dn=t>=PIGL;sq=0. if not dn else EASE['pop'](clamp((t-PIGL)/5.));ln(c,[(400,1004),(x-330,1004)],20,'#E3C6FF',.8);c.save();c.translate(x,1002);c.scale(1+.16*sq,1-.42*sq);tram(c,dict(at=(0.,0.),s=1.15,sn=1.,look=.3),lw,t);c.restore()
    X=x+420+(t-EE)*2.2;G=Pic(c,4.6);G.group([(tube([(X-34,1100),(X+30,1100),(X+44,1084)],[7,8,7]),'#E8B08A')]);G.group([(ell(X-4,1082,21,20),'#C9702A')]);ln(c,[polar((X-4,1082),a,17*(1-a/16.)) for a in np.arange(0,13,.4)],3.4,INK);[ln(c,[(X+44,1080),(X+44+d,1062)],3.4) for d in(-4,8)]
    if t>=PIGL-14: u=clamp((t-PIGL+14)/14.);y=lerp(260.,1002-(268+176)*1.15*.0-540*(1-.42*sq),u*u) if not dn else 1002-560*(1-.42*sq);pigeon(c,dict(at=(x-70,y+8),s=1.4,el=1.,lid=.4,px=.3,sq=1.1 if not dn else 1-.2*math.exp(-(t-PIGL)/3.),wing=-.9 if not dn else 0.),lw,t)
    if dn and t<PIGL+10: puffs(c,x,1000,(t-PIGL)/10.,12,330.,'#FFE9C0',.25,5.)
def night(c,t,k):
    water(c,-1000,4200,880,t);quay(c);bollard(c,560,QY+4,5.6);kw=5.4;x=690.
    K_=KP(at=(560.,QY),s=PS,**{**SITK,**dict(c=(0,0),yaw=.3,tilt=.16,nod=.4,m=mo(8,.15,0.),hl=(-20.,-110.),hr=(50.,-116.),**ey(1.))});K_['chest']=(-2.,-190.);K_['head']=(16.,-268.+3*sin(t*.12));K_['hap']=0;sh(c,580,QY+4,70);kit(c,K_,kw,t)
    if t<BOING:
        cq=dict(at=(x,QY+2),s=.80,lid=.4,px=.4,tw=1.5*sin(t*.12))
        if SCR<=t<RIB-2: cq.update(hy=6+3*sin(t*2.2),hx=-10,tilt=-.3,lid=.8)
        if t>=RIB-2: cq.update(frog=1.,lid=0.,px=0.,cheek=clamp((t-RIB)/3.)*(1-clamp((t-RIB-6)/3.))*1.05+.001,ear=.5)
        if t>=BOING-4: cq['at']=(x,QY+10);cq['s']=.76
        sh(c,x,QY+4,36);cat(c,cq,kw,t);t>=SCR+6 and sticker(c,'frog',x+0,QY-28,15,.2,.9,.5,lw=3.)
    else: u=(t-BOING)/9.;c.save();c.translate(x+260*u,QY-60-1300*u+300*u*u);cat(c,dict(at=(0,0),s=.8,pose='air',lid=0.,frog=1.),kw,t);c.restore();puffs(c,x,QY,u,8,60.,'#FFE9C0',.4,4.)
# ------------------------------------------------------------------ shots
def cam(t):
    c_=lambda *K_:Ch(*K_)(t)
    if t<BST: return c_((0,(.52,1250.,430.),1,'hold'),(HORN+4,(1.25,640.,720.),BST-HORN-6,'soft'))
    if t<C: return (1.75,640.,710.)
    if t<D: return c_((C,(1.05,520.,690.),1,'hold'),(ARR,(1.0,860.,680.),10,'soft'),(SAD-2,(1.9,690.,745.),10,'soft'))
    if t<E: return c_((D,(1.55,1960.,690.),1,'hold'),(D+6,(1.75,1930.,700.),18,'soft'))
    if t<F_: return c_((E,(2.6,570.,640.),1,'hold'),(NAR-2,(3.0,572.,642.),8,'soft'))
    if t<G: return c_((F_,(1.28,-10.,-10.),1,'hold'),(SL3+2,(1.5,-120.,-40.),10,'soft'),(PEELS,(1.35,-90.,-60.),7,'soft'))
    if t<H_: return c_((G,(1.7,560.,740.),1,'hold'),(AIM,(1.85,570.,745.),8,'soft'))
    if t<I_: return c_((H_,(2.5,440.,745.),1,'hold'),(TICK+4,(3.0,400.,748.),10,'soft'),(SNZ-1,(1.9,500.,730.),3,'snap'))
    if t<J: x,y,_,_=flutter(t);return (1.15,x+100,lerp(y,700.,.35))
    if t<K: return c_((J,(1.0,2640.,740.),1,'hold'),(WAVEG+2,(.80,2300.,680.),12,'soft'),(EYE1-2,(1.5,2640.,470.),6,'soft'),(LEGS-4,(.72,2300.,640.),8,'soft'),(CROAK-2,(1.0,2560.,560.),4,'pop'))
    if t<K2: return c_((K,(.72,1180.,560.),1,'hold'),(SITF,(.80,1150.,600.),8,'soft'),(LEAP-2,(.66,900.,430.),8,'soft'))
    if t<L: return c_((K2,(1.6,450.,700.),1,'hold'),(OOPS+8,(1.9,430.,710.),8,'soft'),(GO,(1.5,330.,700.),8,'soft'))
    if t<M: q,x,l=hopper(t);xs=Ch((L,60.,1,'hold'),(L+1,820.,LA1-L,'soft'),(LA1+4,2500.,LA2-LA1-2,'soft'),(LA2+4,4100.,LA3-LA2-2,'soft'))(t);return (.56,max(930.,xs+260),200.)
    if t<N: return (1.12,0.,-60.+20*sin(t*.2))
    if t<O: return (1.0,0.,-10.)
    if t<P: x=lerp(1900.,3020.,(t-O)/float(UPW-O));return (1.15,x+160,690.) if t<UPW else c_((UPW-1,(1.15,3180.,690.),1,'hold'),(UPW,(1.0,3080.,430.),12,'soft'))
    if t<Q: return (1.22,lerp(200.,2600.,(t-P)/float(Q-P))+180,-150.)
    if t<R: return c_((Q,(.96,2060.,560.),1,'hold'),(THR1+2,(.90,2140.,500.),10,'soft'))
    if t<S: return c_((R,(.95,2000.,800.),1,'hold'),(SN0+12,(.88,2060.,780.),16,'soft'))
    if t<T: return c_((S,(1.10,4020.,540.),1,'hold'),(HITP+2,(1.10,4060.,560.),12,'soft'),(PLK+1,(1.0,4120.,440.),6,'soft'))
    if t<U: return c_((T,(.70,1380.,700.),1,'hold'),(T+2,(.72,1380.,420.),APX-T,'soft'),(IDEAF-1,(1.35,900.,330.),4,'pop'))
    if t<V: return c_((U,(1.7,10.,-290.),1,'hold'),(STKF,(1.55,10.,-290.),4,'pop'),(BZZ,(1.25,0.,-230.),8,'soft'))
    if t<W1: return c_((V,(1.25,0.,-250.),1,'hold'),(WIDE,(1.45,0.,-270.),5,'pop'))
    if t<W2: return (.86,0.,200.)
    if t<W3: return c_((W2,(.68,2680.,170.),1,'hold'),(WRAP,(.72,2760.,160.),14,'soft'),(SPR,(.62,2900.,100.),6,'soft'))
    if t<X: x=lerp(700.,4300.,(t-W3)/float(X-W3));return (.62,x-420,640.)
    if t<Y: return c_((X,(.62,500.,560.),1,'hold'),(X+2,(.66,900.,560.),20,'soft'),(CLO+1,(.95,700.,470.),8,'soft'))
    if t<Z: return (1.9,1900.,700.)
    if t<AA: return c_((Z,(.95,-40.,-160.),1,'hold'),(HANDO+8,(1.1,-120.,-220.),10,'soft'))
    if t<BB: return c_((AA,(.72,900.,420.),1,'hold'),(FALL,(.72,980.,560.),8,'soft'),(ROPE-2,(1.05,1480.,700.),12,'soft'))
    if t<CC: return c_((BB,(1.35,1760.,700.),1,'hold'),(POTL-8,(1.95,1838.,710.),10,'soft'))
    if t<DD: return c_((CC,(1.0,80.,-10.),1,'hold'))
    if t<EE: return c_((DD,(2.0,2040.,690.),1,'hold'),(LOOKC,(1.7,1930.,690.),6,'soft'))
    if t<FF: return c_((EE,(.95,2760.,740.),1,'hold'),(EE+4,(.80,2760.,720.),24,'soft'))
    return c_((FF,(2.0,620.,740.),1,'hold'),(RIB-3,(2.6,680.,755.),8,'soft'),(BOING-1,(1.7,650.,690.),4,'pop'))
HITS=((SLAPF,20),(EYE1,8),(EYE2,8),(LEGS+4,18),(CROAK,30),(TNG+2,22),(GULP,16),(LEAP,30),(LA1,40),(LA2,44),(LA3,48),(SLAPG,16),(SN0,18),(HITP,12),(PLK,46),(ZIP+1,16),(STKF,16),(WIDE,10),(TG1+1,26),(TG2+1,28),(TG3+1,30),(SPR,36),(EAT,24),(CLO,14),(RIP,26),(SPL,60),(RAMP,14),(PIGL,26),(SNZ,20),(BITE,6),(BOING,10))
def shake(t):
    s=[0.,0.]
    for f,a in HITS:
        if f<=t<f+13: e=a*math.exp(-(t-f)/3.4);s[0]+=e*(.4 if (t-f)%4<2 else -.4);s[1]+=e*(1 if (t-f)%2==0 else -1)
    if CROAK<=t<K: s[1]+=7*(1 if t%2 else -1)
    return s
def spy(o):
    """what one sees with a hand to the eyes"""
    m=np.zeros((H,W),np.uint8);[cv2.circle(m,(x,540),470,255,-1,cv2.LINE_AA) for x in(610,1310)];return cv2.multiply(o,cv2.merge([m]*3),scale=1/255.)
def tint(o,b,g,r): return cv2.multiply(o,np.ones(o.shape,np.float32)*np.float32([b,g,r]),dtype=cv2.CV_8U)
def frame(t):
    k,cx,cy=cam(t);s=shake(t);m=mat(k,cx,cy,s);go=lambda n,f,par=1.,dy=0.:over_(put(bg(n),k,cx,cy+dy,s),layer(lambda c:f(c,t,k),m))
    if t<D: o=go('harb',lambda c,t,k:(quayscene(c,t,k),qfolk(c,t,k)))
    elif t<E: o=spy(go('two',lambda c,t,k:(water(c,-1000,3300,880,t),quay2(c),sh(c,1900,QY+2,40),oldie(c,'dede',dict(at=(1900.,QY),s=PS*1.15,face=-1,yaw=.4,px=.4,py=-.1,brow=.7,m=mo(11,.3,1.),bob=-8*abs(sin(t*.35)),hl=(-70.,-230.+20*sin(t*.9)),kl='offen',bl=-1,hr=(62.,-150.),kr='halt',ar=-1.2),5.,t,hand=lambda G,wl,al,wr,ar:flowersb(G.c,wr[0]+4,wr[1],.15)))))
    elif t<F_: o=go('harb',lambda c,t,k:(water(c,-1000,4200,880,t),quay(c),bollard(c,560,QY+4,5.),cat(c,dict(at=(432.,QY+2),s=.8,lid=.4,px=.5),5.,t),kit(c,kitq(t),4.6,t)))
    elif t<G: o=layer(lambda c:pocket(c,t),m)[...,:3].copy()
    elif t<I_: o=go('harb',lambda c,t,k:(water(c,-1000,4200,880,t),quay(c),bollard(c,560,QY+4,5.),aimscene(c,t,k)))
    elif t<J:
        def f(c,t,k): water(c,-1000,4600,880,t);x,y=ferrypos(t);ferry(c,dict(at=(x,y),s=1.2),5.,t);quay(c);X,Y,sx,a=flutter(t);[sticker(c,'frog',*flutter(max(I_,t-i*2))[:2],30*(1-i*.16),0,.6,.0,0,2.) if 0 else F(c,ell(*flutter(max(I_,t-i*1.6))[:2],18-3*i,18-3*i),'#9BEA6A',.4-.08*i) for i in range(1,5)];sticker(c,'frog',X,Y,40,a if t<SLAPF else .1,sx if t<SLAPF else 1.,.9,lw=5.);t>=SLAPF and bang(c,X,Y,130*(1-(t-SLAPF)/8.),t);t>=SLAPF and sticker(c,'frog',X,Y,48,.1,1.,1.,lw=5.)
        o=go('harb',f)
    elif t<K: o=go('harb',change)
    elif t<K2: o=go('harb',snatch)
    elif t<L: o=go('harb',oops)
    elif t<M: b=bump(t);o=go('roof',hopscene,dy=-b)
    elif t<N: o=layer(lambda c:saloon(c,t,k),m)[...,:3].copy()
    elif t<O: o=layer(lambda c:bridge(c,t,k),m)[...,:3].copy()
    elif t<P: o=go('strt',ride)
    elif t<Q: o=go('wall',climb)
    elif t<R: o=go('roof',throw)
    elif t<S: o=go('strt',snailtram)
    elif t<T: o=go('strt',market)
    elif t<U: o=over_(put(bg('sky'),.8,1380.,cy*.5+100,s),layer(lambda c:apex(c,t,k),m))
    elif t<V: o=over_(put(bg('sky'),1.3,2600.,300.,s),layer(lambda c:stickfly(c,t,k),m))
    elif t<W1: o=over_(put(bg('sky'),1.0,900.,200.,s),layer(lambda c:(rays(c,0,-250,t,'#FFF6D0',.4,24,420,1700),hungry(c,t,k)),m))
    elif t<W2: o=over_(put(bg('roof'),.62+.004*(t-W1),2000.+60*sin(t*.1),420.,s),layer(lambda c:front(c,t,k),m))
    elif t<W3:
        def notower(): return bm('roof2',.6,-800,-1500,8200,2900,lambda c:roofs(c,False))
        o=over_(put(notower(),k,cx,cy,s),layer(lambda c:around(c,t,k),m))
    elif t<X: o=go('strt',under)
    elif t<Y: o=go('two',bait)
    elif t<Z: o=go('two',under2);u=EASE['soft'](clamp((t-SHD)/8.));o=tint(o,1-.42*u,1-.5*u,1-.55*u)
    elif t<AA: o=layer(lambda c:peel(c,t,k),m)[...,:3].copy()
    elif t<BB: o=go('two',arrive)
    elif t<CC: o=go('two',meet)
    elif t<DD: o=layer(lambda c:ontime(c,t,k),m)[...,:3].copy()
    elif t<EE: o=go('two',holes)
    elif t<FF: o=tint(go('strt',evening),.62,.76,1.02)
    else: o=tint(go('harb',night),.92,.68,.62);o=over_(o,layer(lambda c:[F(c,ell(x,y,r,r),'#FFD98A',.10) for x,y in((-560,640),(-390,640),(-220,640)) for r in(120,70)],m))
    if t<10: o=iris(o,960,540,1300*sm(0,10,t)**1.3+2)
    if t>=DARK-10: r=max(1300*(1-sm(DARK-10,DARK,t)),0.) if 0 else max(lerp(1300,0,sm(DARK-10,DARK+2,t)),0.);o=iris(o,(560-cx)*k+960,(QY-150-cy)*k+540,r)
    return o
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'st_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/st1.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/st1.jpg',frame,[int(x) for x in sys.argv[1:]],760,3)
