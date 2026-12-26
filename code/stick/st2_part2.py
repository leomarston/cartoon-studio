def dive(c,t,k):
    """into the hole by the tree"""
    hx=TX_+560;F(c,ell(hx,PY-8,250,52),'#2E1C28');heap(c,hx+240,PY+4,170);heap(c,hx-250,PY-20,120)
    if t<JMP: u=(t-P)/float(JMP-P);x=lerp(TX_-900,hx-230,u);y=PY;rt=0
    else: v=(t-JMP)/8.;x=lerp(hx-230,hx+20,v);y=PY-260*4*v*.5*(1-v*.5)*1.0+520*max(0,v-.45)**1.4;rt=50*v
    q=skq(t,x,y,s=.80,yaw=.7,m=mo(15,.5,-.3 if t<JMP else .4),hl=(-90.,-220.) if t<JMP else (-90.,-300.),kl='offen',bl=-1,hr=(94.,-200.) if t<JMP else (90.,-300.),kr='offen',br=1,**ey(-.05,.8,.2,1,.5,.3));c.save();p=skia.Path();p.addRect(skia.Rect.MakeLTRB(-2000,-3000,6000,PY-8));c.clipPath(skia.Op(p,ell(hx,PY-8,250,52),skia.PathOp.kUnion_PathOp),True);t<JMP and sh(c,x,y+4,90);c.translate(x,y-100);c.rotate(rt);c.translate(-x,-y+100);board(c,x,y+4,0,.92,0.,t,5.,t);kit(c,q,5.4/.8,t);cat(c,dict(at=(x-40,y-286),s=.72,lid=.4,px=.7,ear=.6),5.4,t);c.restore();t<JMP and streaks(c,t,x-1200,x+1200,560,900,12)
def slide(c,t,k):
    """a tunnel, seen from the side, never the same twice"""
    u=t-Q;S_=lambda x:220*sin(x*.0021+.4)+x*.34;x0=u*62.;P=[(x0-1700+i*90,S_(x0-1700+i*90)) for i in range(40)];F(c,R_(x0-2600,S_(x0)-1600,5200,3200),EA2);R=random.Random(4)
    for i in range(90): X=x0-2400+((R.uniform(0,4800)-x0)%4800);Y=S_(X)+R.uniform(-1200,1200);F(c,ell(X,Y,R.uniform(16,50),R.uniform(12,34)),('#8A5A3C','#4A3028','#8F7A70')[i%3],.8)
    F(c,tube([add(p,(0,-150)) for p in P],[262]*len(P)),'#241420');F(c,tube([add(p,(0,-156)) for p in P],[246]*len(P)),'#3A2430');F(c,tube([add(p,(0,-190)) for p in P],[170]*len(P)),'#4A3040',.6);ln(c,[add(p,(0,96)) for p in P],10,'#6E4A50',1.,True)
    x=x0;y=S_(x)+92;a=math.degrees(math.atan((S_(x+30)-S_(x-30))/60.));q=skq(t,x,y,s=.80,yaw=.7,m=mo(17,.8,.9),hl=(-90.,-290.),kl='offen',bl=-1,hr=(96.,-280.),kr='offen',br=1,**ey(-.05,.8,.2,1,.0,.7));c.save();c.translate(x,y);c.rotate(a);c.translate(-x,-y);board(c,x,y+4,0,.92,0.,t,5.,t);kit(c,q,5.4/.8,t);cat(c,dict(at=(x-40,y-286),s=.72,lid=.4 if (t//9)%2 else .1,px=.7,ear=.9),5.4,t);[ln(c,[(x-90-i*14,y-2),(x-150-i*30-20*((t+i)%3),y-16-i*10)],5,('#FFF6D8','#FFC83D','#FF8A3C')[i%3]) for i in range(5)];c.restore();[ln(c,[(x+R_a-t*0,S_(x+R_a)-150+R_b),(x+R_a+260,S_(x+R_a+260)-150+R_b)],6,'#FFFFFF',.35) for R_a,R_b in((-900+((t*90)%1200),-120),(-300+((t*110)%900),60),(200+((t*70)%700),-40))]
# ------------------------------------------------------------------ home
def nesttrain(t):
    """comes in from the left, goes round once, lies down. [(x, y, angle)]"""
    if t<CUR: u=EASE['soft'](clamp((t-R)/float(CUR-R)));x=lerp(-1700,430,u);return [(x-i*CL_*1.45,890-14*abs(sin(t*.5+i))+(0),0.) for i in range(3)]
    v=EASE['soft'](clamp((t-CUR)/14.));C0=[(430-i*CL_*1.45,890.,0.) for i in range(3)];C1=[(350.,884.,.07),(-90.,838.,-.03),(-520.,884.,-.20)];return [tuple(lerp(a,b,v) for a,b in zip(p,q)) for p,q in zip(C0,C1)]
def nestscene(c,t,k):
    s=1.45;hoard(c,0,880,1000,130,2);d=EASE['soft'](clamp((t-OPR)/6.));sl=t>=SLP;cs=nesttrain(t);br=1+.012*sin(t*.16)*(sl);metro(c,dict(MQ,s=s*br,wh=0. if t>=CUR else 1.,sleep=1. if sl else 0.,lid=.5 if t<SLP else 1.,sniff=.8 if t<CUR else .15,door=d,pr_=((165.,-14.+4*sin(t*.16)),.35,1.) if t>=CUR+6 else None,pl=((150.,-30.),.2,1.) if t>=CUR+6 else None),t,None,None,3,5.6,cs);hoard(c,0,968,1000,46,5,True)
    if sl: [zz(c,770+i*52+10*sin(t*.12+i),640-i*70-((t*1.2)%50),.8+.25*i) for i in range(3)]
    if t>=LANDK-7: # and somebody else
        if t<LANDK: u=(t-LANDK+7)/7.;x=lerp(-1150,-820,u);y=lerp(260,870,u*u);rt=60*u
        else: x,y,rt=-820.,880.,0.
        if t<LANDK+4: kq=KP(at=(x,y),s=.80,yaw=.5,m=mo(15,1.,-.5),hl=(-80.,-300.),hr=(80.,-300.),kl='offen',kr='offen',bl=-1,br=1,**ey(-.2,.5,0,.7,0,1.2));kq['rot']=rt
        else: kq=act(Ch((LANDK+3,KP(at=(x,y),s=.80,p=(0,110),c=(-6,118),h=(-8,122),fl=(-40.,0.,0.),fr=(80.,0.,0.),yaw=.4,m=mo(10,.2,-.3),hl=(-70.,-40.),hr=(60.,-40.),**ey(1.)),1,'hold'),(LANDK+8,KP(at=(x,y),s=.80,p=(0,110),c=(-6,118),h=(-8,122),fl=(-40.,0.,0.),fr=(80.,0.,0.),yaw=.6,nod=-.1,m=mo(12,.6,-.3),hl=(-70.,-40.),hr=(60.,-40.),**ey(-.1,.8,-.2,.8,0,1.1)),5,'pop'))(t),t)
        kit(c,kq,5.2/.8,t);cat(c,dict(at=(x-150,y+30) if t>=LANDK else (x-90,y-150),s=.86,pose='sit' if t>=LANDK else 'air',lid=.4,px=.6),5.,t);LANDK<=t<LANDK+9 and puffs(c,x,870,(t-LANDK)/9.,10,130.,'#FFD23F',.5)
        t>=LANDK+4 and c.save() is None
        if t>=LANDK+4: [c.drawPath(ell(x+a,y-360*.8+b,11,11),skia.Paint(AntiAlias=True,Color=col('#FFD23F'),Style=skia.Paint.kStroke_Style,StrokeWidth=5)) for a,b in((-10,90),(24,96))];c.restore() if 0 else None
    if t>=OPR+2: # is this ours?
        for i,(cx,cy,a) in enumerate(cs[:2]):
            X=cx-73*s+4;Y=cy-160*s;w,h_=70*s-8,126*s-6;v=EASE['pop'](clamp((t-OPR-2-i*2)/6.));c.save();c.clipRect(skia.Rect.MakeLTRB(X-60 if 0 else X,Y-40,X+w,Y+h_));lk=-.8 if t<LKO else .8
            if i==0: folk(c,'bad',dict(at=(X+w*.62+60*(1-v),Y+h_+24),s=.70,yaw=lk*.6,px=lk,brow=.8,lid=.0,m=mo(8,.3,-.2)),5.,t);oldie(c,'nene',dict(at=(X+w*.26-60*(1-v),Y+h_+16),s=.80,yaw=lk*.4,px=lk,brow=.8,m=mo(9,0,.3)),5.,t)
            else: folk(c,'biz',dict(at=(X+w*.70+60*(1-v),Y+h_+34),s=.72,yaw=lk*.6,px=lk,brow=.9,lid=.0,m=mo(8,.2,-.2)),5.,t);folk(c,'diva',dict(at=(X+w*.2-60*(1-v),Y+h_+44),s=.72,yaw=lk*.4,px=lk,brow=.9,m=mo(9,.2,0.)),5.,t)
            c.restore()
def zz(c,x,y,s): ln(c,[(x-16*s,y-16*s),(x+16*s,y-16*s),(x-16*s,y+16*s),(x+16*s,y+16*s)],7*s+2,INK);ln(c,[(x-16*s,y-16*s),(x+16*s,y-16*s),(x-16*s,y+16*s),(x+16*s,y+16*s)],4*s,'#FFFFFF')
def cavebg(c,cx,cy): F(c,R_(cx-2400,cy-1600,4800,3200),'#4E3038');F(c,ell(cx,cy,1400,900),'#6A4242',.6);F(c,ell(cx,cy+60,900,600),'#8A5A4A',.45);R=random.Random(6);[F(c,tube([(cx+x*.7,cy-1300),(cx+x*.9,cy-760),(cx+x,cy-520+L_*.4),(cx+x+d,cy-520+L_)],[w,w*.8,w*.5,3]),'#5E3A3E') for x,w,L_,d in((-900,60,420,60),(-560,44,300,-50),(-260,54,240,40),(240,46,300,-60),(620,56,380,50),(980,50,300,-40))];[F(c,ell(cx+R.uniform(-1500,1500),cy+R.uniform(-600,600),R.uniform(8,22),R.uniform(6,16)),'#5E3A3E',.6) for _ in range(46)]
def manyrings(c,t,k):
    """a hundred years of fingers"""
    cavebg(c,0,0);hoard(c,0,420,1200,60,7,False,4.6);x,y=-60.,470.;n=clamp((t-MANY)/8.);kq=Ch((S,KP(at=(x,y),s=1.5,yaw=.1,nod=.5,m=mo(13,.2,.6),hl=(-20.,-250.),kl='flach',al=-.2,bl=1,hr=(30.,-248.),kr='flach',ar=-2.9,br=-1,**ey(.1,.1,.9,1,0,.5)),1,'hold'),(MANY+6,KP(at=(x,y),s=1.5,yaw=.1,nod=.4,m=mo(12,.3,-.5),hl=(-20.,-250.),kl='flach',al=-.2,bl=1,hr=(30.,-248.),kr='flach',ar=-2.9,br=-1,**ey(-.2,.1,.8,.7,0,1.1)),5,'soft'),(LCAT,KP(at=(x,y),s=1.5,yaw=.7,m=mo(15,.3,.0),hl=(-30.,-240.),kl='flach',al=-.2,bl=1,hr=(30.,-240.),kr='flach',ar=-2.9,br=-1,**ey(.0,.9,.1,.9,-.6,.9)),6,'soft'))(t)
    def hand(G,wl,al,wr,ar): R=random.Random(2);[ring2(G.c,R.uniform(-46,56),-272-R.uniform(0,46)*(1-abs(i-13)/14.),11,R.uniform(0,3),R.uniform(.4,1.)) for i in range(int(26*n))]
    kit(c,act(kq,t),5.2,t,hand=hand);cq=dict(at=(430.,470.),s=1.75,face=1,lid=.4,px=.0 if t<LCAT+4 else .95,py=.0,tw=1.5*sin(t*.12));cat(c,cq,5.4,t)
def ring2(c,x,y,r,a,sx): c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(sx,1);c.drawPath(ell(0,0,r,r),skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=9));c.drawPath(ell(0,0,r,r),skia.Paint(AntiAlias=True,Color=col('#FFD23F'),Style=skia.Paint.kStroke_Style,StrokeWidth=4.6));c.restore()
NX,NY,NS=0.,560.,2.5                       # the sleeping face, close
def tipxy(t,sn): L_=155.;k=1+.10*sin(t*1.6)*sn;up=10*sin(t*1.6+.5)*sn;return NX+(L_+86*k)*NS,NY+(-74-up*.6)*NS
def face_(c,t,q,lw=6.): metro(c,dict(MQ,wh=0.,s=NS,**q),t,None,None,1,lw,[(NX,NY,0.)])
def sleeping(c,t,k):
    """who has it on"""
    cavebg(c,300,300);hoard(c,300,620,1300,70,11,False,5.);sn=.10;q=dict(sleep=1.,lid=1.,sniff=sn,pr_=((150.,10.+3*sin(t*.16)),.35,1.),pl=((150.,-16.),.2,1.));face_(c,t,q);x,y=tipxy(t,sn);ring_(c,x+66,y-30,17,.5,1.,(1. if (t//5)%2 else .3) if t>=SPK else 0.,4.4);zz(c,520+10*sin(t*.1),-20-((t*1.2)%40),1.4)
KQX=990.
def hugq(t):
    b=dict(at=(KQX,600.),s=1.28)
    return Ch((T,KP(**{**b,**dict(at=(KQX+180,600.),face=-1,p=(-6,20),c=(14,22),h=(26,24),yaw=.6,m=mo(9,.0,.3),hl=(-20.,-210.),kl='offen',bl=1,hr=(90.,-250.),kr='offen',br=1,fl=(-40.,0.,0.),fr=(40.,-14.,-.3),**ey(-.05,.9,.2,.9,0,.6))}),1,'hold'),(TIP+4,KP(**{**b,**dict(face=-1,p=(-6,20),c=(20,22),h=(34,26),yaw=.6,m=mo(9,.0,.3),hl=(-20.,-210.),kl='offen',bl=1,hr=(110.,-290.),kr='halt',ar=-.3,br=1,**ey(.0,.9,.1,.9,0,.6))}),12,'soft'),
      (HUG,KP(**{**b,**dict(at=(KQX-60,600.),face=-1,c=(0,0),h=(6,-4),yaw=.3,m=mo(12,.6,-.4),hl=(-60.,-300.),kl='offen',bl=-1,hr=(80.,-300.),kr='offen',br=1,**ey(-.3,.8,.1,.6,0,1.3))}),4,'pop'),(HUG+10,KP(**{**b,**dict(at=(KQX-60,600.),face=-1,yaw=.3,m=mo(13,0,.8),hl=(-50.,-250.),kl='offen',bl=-1,hr=(80.,-290.),kr='offen',br=1,**ey(.15,.8,.1,1.,-.4,.8))}),8,'soft'),(TAKE,KP(**{**b,**dict(at=(KQX-60,600.),face=-1,yaw=.5,m=mo(14,0,.9),hl=(-50.,-230.),hr=(94.,-318.),kr='halt',ar=-.5,br=1,**ey(.05,.9,-.2,1.,-.2,.7))}),7,'soft'),(TAKE+8,KP(**{**b,**dict(at=(KQX-60,600.),face=-1,yaw=.4,m=mo(16,.1,1.1),hl=(-50.,-230.),hr=(50.,-300.),kr='halt',ar=-1.2,br=1,**ey(.1,.5,.2,1.,0,.6))}),7,'soft'),
      (STK_,KP(**{**b,**dict(at=(KQX-60,600.),face=-1,yaw=.6,m=mo(9,0,-.4),hl=(-50.,-230.),hr=(40.,-220.),**ey(.1,1.,.2,1.,-.5,.5))}),8,'soft'),(PAT,KP(**{**b,**dict(at=(KQX-60,600.),face=-1,yaw=.5,tilt=.08,m=mo(17,0,1.2),hl=(-50.,-230.),hr=(104.,-300.+0),kr='flach',ar=.3,br=1,**ey(.35,.8,.0,1.,-.3,.3))}),9,'soft'))(t)
def hug(c,t,k):
    """one doesn't take a teddy from somebody who's asleep"""
    cavebg(c,500,300);hoard(c,500,660,1300,70,12,False,5.);sn=.10 if t<TIP+8 else .5 if t<HUG else .08;h=EASE['pop'](clamp((t-HUG)/6.));wk=t>=WAKE;q=dict(sleep=0. if wk else 1.,happy=0,lid=1. if not wk else .5,px=.9,py=.1,sniff=sn,nopr=h>.02,pr_=((150.,10.),.35,1.),pl=((lerp(150.,262.,h),lerp(-16.,-46.,h)),lerp(.2,-.35,h),1.))
    kq=hugq(t);tk=t>=TAKE+4;ptt=PAT+8<=t<WAKE
    if ptt: kq['hr']=(104.,-300.+10*sin(t*.6))
    if t>=WAKE+6: kq=Ch((WAKE+6,kq,1,'hold'),(UPP,KP(at=(KQX-60,600.),s=1.28,face=-1,h=(0,-6),yaw=.2,m=mo(20,.5,1.2),hl=(-50.,-230.),hr=(70.,-440.),kr='zeig',ar=-pi/2,br=1,**ey(-.05,.3,-.6,1.,.3,.6)),5,'pop'))(t)
    if t>=UPP+4: q.update(happy=1,m=.8)
    x,y=tipxy(t,sn);face_(c,t,q);tk or ring_(c,x+66,y-30,17,.5,1.,.6 if (t//5)%2 else 0.,4.4)
    kit(c,act(kq,t),5.4,t,hand=(lambda G,wl,al,wr,ar:ring_(G.c,wr[0]+16,wr[1]-16,12,.2,1.,.7 if (t//5)%2 else 0.,3.6)) if tk and t<STK_+6 else None)
    if h>.02: # the paw round her
        c.save();c.translate(NX,NY);c.scale(NS,NS);a=add((155.+262-150,0),(0,0));px,py=lerp(150.,(KQX-60)/NS+58,h),lerp(10.,-74.,h);Pic(c,2.6).group([(tube([(120,6),(lerp(150,300,h),40),(px+8,py+26)],[27,25,22]),MOB)],[(tube([(120,16),(lerp(150,300,h),52),(px+10,py+38)],[9,9,8]),MOBD)]);paw(c,px,py,lerp(.35,pi+.25,h),.62,2.6,-1);c.restore()
# ------------------------------------------------------------------ up
UTR=Trail(lambda t:((2300.-60*(1-u)*0,0) if 0 else ((lerp(1100.,2050.,u),lerp(2000.,140.,u**.8) if u<.62 else lerp(550.,PY,((u-.62)/.38)**2) if 1 else 0)) if t<LANDU else (2050.+165*1.75*0,PY)) if 0 else None,0,1) if 0 else None
def utr(t):
    """the front of the train as it comes out of the ground: up, over, flat"""
    X=1760.
    if t<BOOM: u=clamp((t-U)/float(BOOM-U));return (lerp(300,960,u),lerp(2300,1000,u))
    if t<LANDU: u=(t-BOOM)/float(LANDU-BOOM);return (lerp(960,X+290,u),lerp(1000,PY,u)-620*4*u*(1-u)*.9)
    return (X+290+.001*(t-LANDU),PY)
UT=Trail(utr,U-30,V+2,8)
def settle(t,X,s):
    """what goes up"""
    A_=[]
    for i in range(3): a=UT.at(LANDU,i*CL_*s);b=UT.at(LANDU,(i+.86)*CL_*s);A_.append(((a[0]+b[0])/2,(a[1]+b[1])/2,atan2(a[1]-b[1],a[0]-b[0])))
    B_=[(X,PY,0.),(X-CL_*s,PY,0.),(X-CL_*s*1.72,PY+330,-1.0)];u=clamp((t-LANDU)/7.);v=u*u;j=-26*abs(sin((t-LANDU-7)*.5))*math.exp(-(t-LANDU-7)/4.) if t>=LANDU+7 else 0
    return [(lerp(a[0],b[0],v),lerp(a[1],b[1],v)+j*(i<2),lerp(a[2],b[2],v)) for i,(a,b) in enumerate(zip(A_,B_))]
def upthere(c,t,k):
    s=1.75;X=1760.;G=Pic(c,5.);rum=clamp((t-RUMU)/8.) if t<BOOM else 0;hx=930.;jt=6*rum*(1 if t%2 else -1);tram(c,dict(at=(3400.,772.),s=.80,sn=1.,look=.3),5.,t)
    F(c,ell(hx,PY-6,330*clamp((t-BOOM)/2.),60*clamp((t-BOOM)/2.)),'#2E1C28') if t>=BOOM else None
    opn=EASE['soft'](clamp((t-OPU)/6.));q=dict(MQ,s=s,door=opn,lid=.3,px=.3,happy=1 if t>=LANDU+4 else 0,m=.9 if BOOM<=t<LANDU else 0.,wh=1.)
    # bride and groom had given up
    def grm(x,y,st): folk(c,'damat',dict(at=(x,PY+20 if y is None else y),s=.88),5.4,t)
    if t<BOOM: 
        folk(c,'gelin',dict(at=(1500.,PY-6+jt),s=.88,yaw=0.,lid=1.,brow=1.,ang=-.8,m=mo(12,.5,-1.),hl=(-26.,-262.),kl='flach',al=-1.2,bl=1,hr=(30.,-262.),kr='flach',ar=-1.9,br=1,h=(0.,10.)),5.4,t);tears(c,1500,PY-272*.88,t);dq=damq(ARM+10);dq.update(at=(GRX+170.,PY-6+jt));folk(c,'damat',dq,5.4,t);folk(c,'foto',dict(at=(620.,PY+6+jt),s=.88,yaw=.5,px=.6,m=mo(9,0,-.7),brow=.8),5.4,t)
    if t>=BOOM:
        c.save();pth=skia.Path();pth.addRect(skia.Rect.MakeLTRB(-3000,-3000,9000,PY-6));c.clipPath(skia.Op(skia.Op(pth,ell(hx,PY-6,330,60),skia.PathOp.kUnion_PathOp),(lambda r_:(r_.addRect(skia.Rect.MakeLTRB(hx+200,-3000,9000,3000)),r_)[1])(skia.Path()),skia.PathOp.kUnion_PathOp),True);metro(c,q,t,UT if t<LANDU else None,None,3,5.6,None if t<LANDU else settle(t,X,s));c.restore();heap(c,hx-60,PY+34,330);dirt(c,hx+60,PY,t,BOOM,30,2.);dirt(c,hx,PY,t,BOOM+4,24,1.6)
        fq=dict(at=(520.,PY+10),s=.88,yaw=.5,px=.8,brow=1.3,lid=-.1 if t<OPU else 0.,m=mo(10,.8,-.3) if t<GIVE else mo(12,0,1.),hl=(-40.,-140.),hr=(60.,-140.));sh(c,520,PY+14,60);folk(c,'foto',fq,5.4,t);camera_(c,520+44,PY+10-128*.88,.95,4.4)
        # they jump apart
        u=clamp((t-BOOM)/10.);j=-190*4*u*(1-u);gx=lerp(1500.,2660.,EASE['soft'](u));dx=lerp(GRX+170.,2480.,EASE['soft'](u));sup=t<GIVE-4
        gq=Ch((BOOM,dict(face=-1,yaw=.4,px=.6,py=-.3,pr=.7,lid=-.1,brow=1.5,m=mo(12,1.,-.4),hl=(-80.,-270.),kl='offen',bl=-1,hr=(86.,-270.),kr='offen',br=1,veil=1.,h=(0.,0.)),1,'hold'),(OPU,dict(face=-1,yaw=.5,px=.8,py=0.,pr=.8,lid=0.,brow=1.2,m=mo(9,.4,-.2),hl=(-26.,-240.),kl='offen',bl=1,hr=(30.,-240.),kr='offen',br=1,veil=0.,h=(0.,0.)),8,'soft'),(GIVE+4,dict(face=-1,yaw=.5,px=.7,py=.2,pr=1.,lid=0.,brow=1.2,m=mo(16,.7,1.2),hl=(-60.,-160.),kl='ruhe',bl=1,hr=(76.,-196.),kr='flach',br=-1,veil=0.,h=(0.,0.)),6,'pop'),(ONF+3,dict(face=-1,yaw=.4,px=.6,py=.4,pr=1.,lid=1.,brow=.8,m=mo(15,.2,1.3),hl=(-60.,-160.),kl='ruhe',bl=1,hr=(76.,-196.),kr='flach',br=-1,veil=0.,h=(6.,0.)),6,'soft'))(t);gq.update(at=(gx,PY+16+j),s=.88,hap=1)
        dq=Ch((BOOM,dict(face=-1,yaw=.4,px=.6,py=-.3,pr=.7,lid=-.1,brow=1.5,m=mo(12,1.,-.4),hl=(-90.,-290.),kl='offen',bl=-1,hr=(90.,-290.),kr='offen',br=1),1,'hold'),(OPU,dict(face=-1,yaw=.5,px=.8,py=0.,pr=.8,lid=0.,brow=1.2,m=mo(9,.4,-.2),hl=(-50.,-150.),kl='ruhe',bl=1,hr=(60.,-160.),kr='ruhe',br=-1),8,'soft'),(GIVE,dict(face=-1,yaw=.5,px=.8,py=.3,pr=1.,lid=0.,brow=1.3,m=mo(14,.8,1.),hl=(-50.,-150.),kl='ruhe',bl=1,hr=(90.,-200.),kr='flach',br=-1),5,'pop'),(GIVE+7,dict(face=1,yaw=.5,px=.8,py=.3,pr=1.,lid=0.,brow=.8,m=mo(14,0,1.1),hl=(-50.,-150.),kl='ruhe',bl=1,hr=(96.,-216.),kr='halt',br=1),1,'hold'))(t);dq.update(at=(dx,PY+16+j),s=.88,rot=0 if u>=1 else 360*u*0,hap=1);sh(c,gx,PY+20,74);sh(c,dx,PY+20,60);folk(c,'gelin',gq,5.4,t);folk(c,'damat',dq,5.4,t)
        t>=GIVE and (lambda p:ring_(c,p[0],p[1],12,0,1.,.8 if (t//5)%2 else 0.,3.6))((2480+90*.88*(-1 if t<GIVE+7 else 1)+(6 if t<GIVE+7 else 14),PY+16-218*.88) if t<ONF else (2660-84*.88,PY+16-204*.88))
        # doors open, everybody out
        d=doorbox(X,PY,s)
        fo=lambda w,**kw:(lambda x,y,st:(sh(c,x,PY+26,56),folk(c,w,dict(dict(at=(x,PY+22 if y is None else y),s=.86,face=-1 if st else 1,yaw=.4,step=st,px=.5,m=mo(10,0,.8),brow=.4),**kw),5.4,t))[-1])
        for i,(f,x1) in enumerate(((lambda x,y,st:(sh(c,x,PY+26,56),trolley_(c,x+60,PY+26 if y is None else y,1.1,.1,0,t),oldie(c,'nene',dict(at=(x,PY+26 if y is None else y),s=1.12,face=-1 if st else 1,yaw=.4,step=st,px=.5,m=mo(14,0,1.1),brow=.5),5.4,t)),1300.),(fo('biz',hl=(-30.,-190.),kl='griff',hr=(44.,-190.),kr='griff'),1130.),(fo('bad',lid=.4,m=mo(9,0,.2)),1440.),(fo('diva',m=mo(15,.9,.3),hl=(-110.,-240.),bl=-1,kl='offen'),1590.))): goout(c,t,WALK+i*8,d,x1,WALK+i*8+18,f)
        # she comes down over the nose
        if t>=SLDK-6:
            v=clamp((t-SLDK)/8.);kx,ky=lerp(X+60,2210.,v),lerp(PY-184*s-6,PY+22,v**1.5) if v>0 else PY-184*s-6;kq=Ch((SLDK-6,KP(p=(0,110),c=(-6,118),h=(-8,122),fl=(-30.,-10.,0.),fr=(90.,-16.,-.3),yaw=.4,m=mo(18,.5,1.1),hl=(-80.,-160.),kl='offen',bl=-1,hr=(80.,-180.),kr='offen',br=1,**ey(-.05,.6,.3,1,0,.7)),1,'hold'),(SLDK+8,KP(yaw=.6,m=mo(20,.2,1.2),hl=(-46.,-176.),hr=(104.,-270.),kr='halt',ar=-.4,br=1,**ey(.05,.8,-.2,1,.2,.4)),4,'pop'),(GIVE+3,KP(yaw=.6,m=mo(21,0,1.3),hl=(-46.,-176.),hr=(48.,-178.),**ey(.2,.8,-.1,1,.2,.2)),7,'soft'))(t);kq.update(at=(kx,ky),s=.80);sh(c,kx,PY+26,60) if v>=1 else None;kit(c,kq,5.4/.8,t,hand=(lambda G,wl,al,wr,ar:ring_(G.c,wr[0]+16,wr[1]-16,13,.2,1.,.8 if (t//5)%2 else 0.,3.8)) if SLDK+6<=t<GIVE else None);cat(c,dict(at=(kx-120 if v>=1 else kx-60,ky-(0 if v>=1 else 0)),s=.92,lid=.4,px=.6),5.,t)
        if t>=OPU+20: pass
def group(c,t,k):
    """say cheese"""
    s=2.1;bl=t>=CLIK;metro(c,dict(MQ,s=s,happy=1,m=.5,wh=1.,door=0.),t,None,(2080.,PY-10),2,5.8);X=1500.;y=PY+26
    dino(c,1330.,PY-4,1.05,5.,.35,t)
    fo=lambda w,x,**kw:folk(c,w,dict(dict(at=(x,y),s=.92,yaw=.1,m=mo(13,.3,1.1),brow=.5,px=.1),**kw),5.4,t)
    fo('biz',1240.,hl=(-46.,-150.),hr=(76.,-250.),kr='weit',br=1);fo('diva',1390.,lid=1.,hap=1,hl=(-90.,-260.),kl='offen',bl=-1,hr=(80.,-160.));fo('damat',1560.,hr=(60.,-190.),kr='flach',hl=(-46.,-150.),m=mo(16,.3,1.2));fo('gelin',1690.,face=-1,hr=(50.,-250.),kr='offen',br=1,ar=-1.2,lid=1.,hap=1,m=mo(15,.4,1.3));ring_(c,1690-60*.92,y-262*.92,11,0,1.,1. if (t//5)%2 else .2,3.6)
    oldie(c,'nene',dict(at=(1830.,y+10),s=1.15,yaw=-.1,m=mo(15,.2,1.2),lid=1.,hap=1,brow=.5),5.4,t);fo('bad',1960.,m=mo(9,0,.3),lid=.35,hr=(50.,-140.),kr='flach',br=-1);duck(c,1960+56,y-150*.92,.8,0,4.6)
    kit(c,act(KP(at=(2110.,y+6),s=.84,yaw=-.1,one=1. if 0 else 0.,m=mo(21,.4,1.3),hl=(-46.,-176.),hr=(74.,-330.),kr='weit',ar=-1.5,br=1,**ey(.1,.0,.0,1.,.2,.4)),t),5.4/.84,t);cat(c,dict(at=(2250.,y+10),s=1.0,lid=.45,px=-.2,tw=1.5*sin(t*.12)),5.2,t)
def evening2(c,t,k):
    hx=930.;F(c,ell(hx,PY-6,300,56),'#2E1C28');u=EASE['soft'](clamp((t-W1-10)/26.));G=Pic(c,5.);p=skia.Path();p.addRect(skia.Rect.MakeLTRB(-3000,-3000,9000,PY-6));c.save();c.clipPath(skia.Op(p,ell(hx,PY-6,300,56),skia.PathOp.kUnion_PathOp),True);metro(c,dict(MQ,s=1.6,wh=0.,happy=1 if t<W1+18 else 0,lid=.5,sniff=.4),t,None,None,1,5.6,[(hx-10,PY+60+520*u,-.62)]);c.restore();heap(c,hx-300,PY+20,130);heap(c,hx+310,PY+24,150)
    if t<W2: wv=p and None;paw(c,hx+250,PY-20+0*u,-1.2+.5*sin(t*.5),.0001 if 0 else 1.2*(1-EASE['fall'](clamp((t-W1-26)/8.)))+.001,5.4,1) if t>=W1+14 else None
    b=dict(at=(1420.,PY+10),s=.84);wvk=16*sin(t*.5);kq=Ch((W1,KP(**{**b,**dict(face=-1,yaw=.6,m=mo(18,0,1.1),hl=(-46.,-176.),hr=(90.,-390.),kr='offen',ar=-1.4,br=1,**ey(.1,.8,.1,1,-.3,.4))}),1,'hold'),(W2,KP(**{**b,**dict(face=-1,yaw=.3,nod=.4,m=mo(14,0,.6),hl=(20.,-206.),kl='flach',al=.2,bl=1,hr=(86.,-220.),kr='flach',ar=2.6,br=-1,**ey(.2,.5,.8,1,0,.2))}),7,'soft'),(HOLE,KP(**{**b,**dict(face=-1,yaw=.3,nod=.4,m=mo(9,0,-.2),hl=(20.,-206.),kl='flach',al=.2,bl=1,hr=(70.,-236.),kr='zeig',ar=2.4,br=-1,**ey(.1,.5,.8,1,0,.7))}),5,'soft'),(WAVEK,KP(**{**b,**dict(face=-1,yaw=.3,m=mo(18,0,1.1),hl=(20.,-206.),kl='flach',al=.2,bl=1,hr=(86.,-190.),kr='flach',ar=2.6,br=-1,**ey(.3,.6,.0,1,0,.3))}),7,'soft'))(t)
    if t<W2: kq['hr']=(90.+wvk,-390.)
    sh(c,1420,PY+14,60);sh(c,1580,PY+14,50);cat(c,dict(at=(1580.,PY+10),s=1.,face=-1,lid=.45,px=.6),5.2,t)
    kit(c,act(kq,t),5.4/.84,t,hand=(lambda G,wl,al,wr,ar:(sheet_(G.c,56,-222,.40,-.08,['snail','elef','mole'],None,4.4),G.group([(p_,SK) for p_ in handp(wr,ar,kq['kr'],.92,-1)]))) if t>=W2 else None)
def mapshot(c,t,k):
    """one more line"""
    F(c,R_(-1400,-900,2800,1800),'#F4E9D2');[F(c,R_(-1400+i*140,-900+j*88,132,80),'#FFFFFF' if (i*5+j*3)%7==0 else '#EFE2C8',.7) for i in range(20) for j in range(21)];F(c,rrect(-800,-440,1600,880,20),'#5A6488');F(c,rrect(-776,-416,1552,832,12),'#FFF9EC')
    L_=(('#E8423F',[(-700,-250),(-300,-250),(-100,-60),(300,-60),(680,-300)]),('#3E9FD0',[(-650,250),(-300,250),(-100,60),(-100,-330)]),('#FFC83D',[(-700,60),(-400,60),(-200,200),(300,200),(520,20),(700,20)]))
    for cl,P in L_: ln(c,P,26,cl,1.,False);[ (F(c,ell(*p,17,17),'#FFF9EC'),edge(c,ell(*p,17,17),7)) for p in P]
    u=clamp((t-DRAW)/float(STA-DRAW));P=[(-300,-250),(-250,-120),(-330,-20),(-190,60),(-60,-10),(40,90),(-40,190),(90,280),(210,120),(150,10),(260,-150),(420,-110),(400,40)];Q_=spline(P,14.);n=max(2,int(len(Q_)*u));u>0 and ln(c,[tuple(p) for p in Q_[:n]],24,'#8A5A3C',1.,False)
    e=tuple(Q_[n-1]) if u>0 else P[0];
    if t>=STA: v=EASE['pop'](clamp((t-STA)/6.));F(c,ell(400,40,54*v,54*v),'#FFF9EC');edge(c,ell(400,40,54*v,54*v),9,INK);F(c,ell(400,28,28*v,24*v),'#5FAE6A');F(c,R_(395,36,10,30*v),'#8A5E48')
    # the hand of somebody with a cuff
    hx,hy=(e[0]+4,e[1]) if t<STA+4 else (lerp(400,900,EASE['soft'](clamp((t-STA-4)/12.))),lerp(40,640,EASE['soft'](clamp((t-STA-4)/12.))));G=Pic(c,6.);hx=lerp(700,hx,clamp((t-X)/9.)) if t<DRAW else hx;hy=lerp(600,hy,clamp((t-X)/9.)) if t<DRAW else hy;G.group([(tube([(hx+4,hy-2),(hx+80,hy-96)],[7,9],False),'#FFC83D')],[(tube([(hx+2,hy),(hx+14,hy-14)],[5,8],False),'#8A5A3C')]);G.group([(p,'#E0A074') for p in handp((hx+120,hy+60),-2.25,'halt',3.0,1)]+[(tube([(hx+120,hy+60),(hx+210,hy+190)],[34,40]),'#E0A074')]);G.group([(tube([(hx+190,hy+160),(hx+380,hy+430)],[66,80],False),'#22315C')],[(tube([(hx+214,hy+160),(hx+410,hy+430)],[34,42],False),'#172244')]);G.group([(tube([(hx+182,hy+150),(hx+204,hy+182)],[62,64],False),'#FFD23F')])
    teaglass(c,-560,360,2.6,0,3.6,.7) if 0 else None
def black(c,t,k):
    u=clamp((t-Y)/float(NPOP-Y));x=lerp(-1100,60,u);G=Pic(c,6.);ln(c,[(-1200,330),(1200,330)],6,'#6E4430');v=EASE['pop'](clamp((t-NPOP)/6.));w=EASE['fall'](clamp((t-END+9)/6.));hh=70*(1-v*.4)*(1-w);G.group([(B([(x-190,332,0),(x-90,330-hh*.6),(x,330-hh),(x+90,330-hh*.6),(x+190,332,0)]),'#8A5A3C')],[(B([(x+10,200,0),(x+30,332,0),(x+200,332,0),(x+200,200,0)]),'#6E4430')])
    if v>0: c.save();c.clipRect(skia.Rect.MakeLTRB(-1200,-900,1200,322));yy=330+150*(1-v)+240*w;metro(c,dict(MQ,paw=0.,wh=0.,s=1.25,sniff=1.,lid=.45,px=.2,happy=0,st=0),t,None,None,1,6.,[(x-120,yy+100,-.95)]);c.restore();G.group([(B([(x-200,334,0),(x-120,300),(x-40,322),(x+70,300),(x+150,310),(x+200,334,0)]),'#8A5A3C')])
# ------------------------------------------------------------------ shots
def cam(t):
    c_=lambda *K_:Ch(*K_)(t)
    if t<D: return c_((0,(.52,1700.,470.),1,'hold'),(8,(.70,1500.,600.),C2-12,'soft'),(C2,(1.5,1440.,690.),1,'hold'),(UPT+1,(1.05,1420.,590.),8,'soft'),(T1_,(1.3,1330.,720.),10,'soft'),(GRT-2,(2.0,1200.,760.),10,'soft'))
    if t<E: return c_((D,(1.0,1360.,690.),1,'hold'),(KSEE-4,(1.75,2030.,690.),1,'hold'),(KSM,(2.1,2060.,668.),5,'pop'))
    if t<F_: return c_((E,(1.75,1290.,730.),1,'hold'),(HND+2,(2.0,1330.,745.),8,'soft'))
    if t<G: return c_((F_,(1.35,1280.,690.),1,'hold'),(FLIT,(1.2,1230.,680.),8,'soft'),(OOPS,(1.7,1200.,670.),6,'soft'))
    if t<H: return c_((G,(.72,1450.,560.),1,'hold'),(STOPG,(.86,1640.,700.),10,'soft'))
    if t<I_: return c_((H,(1.35,1860.,790.),1,'hold'),(SNO,(1.65,1990.,790.),8,'soft'),(P1_-2,(1.2,1880.,800.),6,'soft'),(SNF+2,(1.7,2040.,800.),6,'soft'))
    if t<J: return (.95,1560.,830.)
    if t<K: return c_((J,(.80,1800.,760.),1,'hold'),(DIP-4,(.76,2000.,780.),14,'soft'))
    if t<L: x=KP0(t);return c_((K,(.60,0.,1130.),1,'hold'),(K+20,(.64,0.,1100.),40,'soft'))[0],x-180,c_((K,(1150.,),1,'hold'),(K+60,(1080.,),30,'soft'))[0] if 0 else 1130.
    if t<M: return c_((L,(1.15,860.,560.),1,'hold'),(RUM,(1.3,840.,600.),8,'soft'),(BRK,(.72,1040.,560.),6,'pop'),(OPL-2,(.98,1160.,560.),10,'soft'))
    if t<N: return c_((M,(.80,1110.,420.),1,'hold'),(BRKM,(.66,1200.,520.),6,'pop'),(OPM,(.84,1290.,560.),10,'soft'),(OFM,(.66,1300.,560.),6,'soft'))
    if t<O: return c_((N,(.78,1120.,420.),1,'hold'),(BRKN,(.66,1100.,480.),5,'pop'),(OPN_,(.86,1120.,540.),8,'soft'),(OFN,(.70,1200.,540.),5,'soft'))
    if t<P: return c_((O,(.92,-60.,-30.),1,'hold'),(SW,(1.0,-40.,-20.),8,'soft'))
    if t<Q: u=clamp((t-P)/float(JMP-P));return (1.05,lerp(TX_-740,TX_+420,EASE['lin'](u)),620.)
    if t<R: u=t-Q;x=u*62.;return (1.2,x+130,220*sin(x*.0021+.4)+x*.34-110)
    if t<S: return c_((R,(.62,-60.,420.),1,'hold'),(LANDK-5,(1.0,-420.,620.),8,'soft'),(OPR,(1.05,130.,690.),1,'hold'))
    if t<NOS: return c_((S,(1.25,120.,60.),1,'hold'),(LCAT,(1.15,170.,90.),8,'soft'))
    if t<T: return c_((NOS,(1.15,420.,300.),1,'hold'),(SPK-2,(2.0,650.,330.),8,'soft'))
    if t<U: return c_((T,(1.0,760.,250.),1,'hold'),(TIP+6,(1.15,760.,250.),14,'soft'),(TAKE,(1.5,790.,200.),12,'soft'),(STK_,(1.35,640.,260.),10,'soft'),(PAT,(1.5,760.,210.),12,'soft'),(WAKE,(1.25,700.,220.),10,'soft'))
    if t<V: return c_((U,(1.0,1350.,680.),1,'hold'),(BOOM-1,(.62,1500.,420.),5,'pop'),(OPU-4,(.82,1800.,600.),12,'soft'),(SLDK,(.95,2180.,680.),12,'soft'),(ONF-3,(1.6,2570.,720.),8,'soft'))
    if t<W1: return c_((V,(.86,1890.,630.),1,'hold'),(V+6,(.90,1890.,640.),20,'soft'))
    if t<X: return c_((W1,(.95,1200.,700.),1,'hold'),(W2,(1.7,1440.,700.),10,'soft'))
    if t<Y: return c_((X,(1.0,0.,0.),1,'hold'),(STA,(1.35,300.,30.),10,'soft'))
    return (1.7,-20.,170.)
HITS=((LANDU+7,34),(FLA,8),(PUT,12),(BT+12,8),(HITG,16),(P1_,16),(P2_,16),(DIP,18),(DIP+6,16),(BRK,40),(LEV,14),(BRKM,40),(BRKN,40),(OFL+3,12),(OFM+3,12),(OFN+3,12),(LANDK,16),(HUG+3,10),(BOOM,64),(LANDU,40),(NPOP,8),(CUR+6,14))
def shake(t):
    s=[0.,0.]
    for f,a in HITS:
        if f<=t<f+13: e=a*math.exp(-(t-f)/3.4);s[0]+=e*(.4 if (t-f)%4<2 else -.4);s[1]+=e*(1 if (t-f)%2==0 else -1)
    if K<=t<L: s[1]+=4*(1 if t%2 else -1)
    if RUM<=t<BRK or BRKM-8<=t<BRKM or RUMU<=t<BOOM: s[1]+=7*(1 if t%2 else -1)
    return s
_PH={}
def photo(t):
    """and that's how it hangs on the wall"""
    if 'p' not in _PH: _PH['p']=scene(CLIK-1)
    p=_PH['p'];u=EASE['soft'](clamp((t-CLIK)/1.));o=np.empty((1080,W,3),np.uint8);o[:]=(210,233,244);k=min(1.,max(.6,lerp(1.,.72,EASE['pop'](clamp((t-CLIK)/7.)))));q=cv2.resize(p,(int(W*k),int(1080*k)),interpolation=cv2.INTER_AREA);x,y=(W-q.shape[1])//2,(1080-q.shape[0])//2-20;b=26;o[max(0,y-b+14):y+q.shape[0]+b+74,max(0,x-b+12):x+q.shape[1]+b+12]=(150,170,180);o[max(0,y-b):y+q.shape[0]+b+60,max(0,x-b):x+q.shape[1]+b]=(255,255,255);o[max(0,y):y+q.shape[0],x:x+q.shape[1]]=q[max(0,-y):]
    return o
def scene(t):
    k,cx,cy=cam(t);s=shake(t);m=mat(k,cx,cy,s);go=lambda n,f:over_(put(bg(n),k,cx,cy,s),layer(lambda c:f(c,t,k),m));pl=lambda f:layer(lambda c:f(c,t,k),m)[...,:3].copy()
    if t<E: return go('plz',square)
    if t<F_: return go('plz',catshot)
    if t<G: return go('plz',digshot)
    if t<H: return go('stn',arrival)
    if t<I_: return go('stn',change)
    if t<J: return go('stn',board1)
    if t<K: return go('stn',leaves)
    if t<L: return go('cut',under)
    if t<M: return go('bath',bath)
    if t<N: return go('opera',opera)
    if t<O: return go('musea',museum)
    if t<P: return pl(inside)
    if t<Q: return go('plz',dive)
    if t<R: return pl(slide)
    if t<S: return go('nest',nestscene)
    if t<NOS: return pl(manyrings)
    if t<T: return pl(sleeping)
    if t<U: return pl(hug)
    if t<V: return go('plz',upthere)
    if t<W1: return go('plz',group)
    if t<X: return tint(go('plz',evening2),.72,.82,1.02)
    if t<Y: return pl(mapshot)
    o=np.zeros((1080,W,3),np.uint8);return over_(o,layer(lambda c:black(c,t,k),m))
def frame(t):
    if CLIK<=t<W1: 
        if t<CLIK+2: o=cv2.addWeighted(scene(CLIK-1),.35,np.full((1080,W,3),255,np.uint8),.65,0);return o
    if CLIK<=t<W1: return photo(t)
    o=scene(t)
    if t<10: o=iris(o,960,560,1300*sm(0,10,t)**1.3+2)
    if W1<=t<W1+4: o=cv2.multiply(o,np.ones(4),scale=(t-W1+1)/5.)
    if t>=END-3: o=cv2.multiply(o,np.ones(4),scale=max(0,(END-1-t)/3.))
    return o
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'sz_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/st2.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/st2.jpg',frame,[int(x) for x in sys.argv[1:]],760,3)
