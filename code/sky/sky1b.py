"""sky1b.py: the second half of "First Wind": the fight, the basket, the evening"""
import sky1
from sky1 import *
nz=lambda e:{k:v for k,v in e.items() if k!='ang'}
GRN3=(GN,GM,GX)
SGX=1200.                                                   # where he is in the big fight
def P1(c,cl): F(c,rrect(-3000,-3000,8000,8000,0),cl)
def flash(o,a,cl=(255,255,255)): return cv2.addWeighted(o,1-a,np.full_like(o,cl),a,0) if a>0 else o
def tejq(t,K,at=(0,0),s=1.): q=act('tej',K,t,W1(t)*.5 if t<EVE_ else 0.);q.update(at=at,s=s);return q
def loop_(c,x,y,r,n,a0=0.,w=3.6):
    """cotton, wound round something"""
    for i in range(n): P=[(x+r*cos(k)*(1-.06*i),y+(i-n/2.)*r*.34+r*.26*sin(k+a0+i)) for k in np.linspace(0,2*pi,24)];line_(c,P,w+3.4,'#3A2A4A');line_(c,P,w,'#FFF8E8')
def knot(c,x,y,s,t,a=0.):
    """a parcel with hooves"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));buck(c,dict(at=(0,0),s=s,rot=pi,legs=[(-30+4*sin(t*1.3),96),(-6,100),(20,98),(44+4*sin(t*1.7),94)],dz=1),t=t);loop_(c,-4*s,-60*s,72*s,5);c.restore()
def goatplace(): return 1275.,sty(10)
def gx_(i): return -300+i*STW
def stepshot(cam,figs,ev=False,sk=(0,0)):
    k,cx,cy=cam;o=put(None,'steps',k,cx,cy,sk,ev);a=tint(layer(figs,mtx(k,cx,cy,sk)),ev);return over_(o,a)
def shad_(c,x,y,w): F(c,ell(x,y,w,w*.16),'#4A2A5A',.34)
def tapelift(c,p,q,u,n=7): pass
def cross(t):
    """two threads. one stands still"""
    d=t-CROSS
    def f(c):
        A0_,A1_=(-60.,930.),(1980.,330.);B0,B1=(300.,-60.),(1500.,1140.);X=(1011.,615.);cut=t>=TK2;n=(0 if t<CROSS+10 else 1 if t<CROSS+18 else 2 if t<CROSS+26 else 3);tr=(1.6*sin(t*4.)*min(1,d/10.)*(not cut),1.6*cos(t*3.3)*min(1,d/10.)*(not cut))
        def rope_(P,Q,w,run):
            L=hypot(Q[0]-P[0],Q[1]-P[1]);a=atan2(Q[1]-P[1],Q[0]-P[0]);c.save();c.translate(*P);c.rotate(math.degrees(a));F(c,rrect(-40,-w-8,L+80,2*w+16,0),'#3A2A4A');F(c,rrect(-40,-w,L+80,2*w,0),'#FFF4DC');F(c,rrect(-40,w*.2,L+80,w*.8,0),'#D8C4AE')
            for i in range(-2,int(L/34)+3): x=i*34+run%34;line_(c,[(x-w*.55,w*.92),(x+w*.55,-w*.92)],5,'#B89A8A')
            c.restore()
        th=26*(1-.24*n)
        if not cut:
            rope_(add(A0_,tr),add(X,tr),26,0);rope_(add(A1_,tr),add(X,tr),26,0)
            for i in range(n):                                  # one strand after the other
                sg=-1 if i%2 else 1;q=EASE['out'](clamp((t-(CROSS+10+8*i))/6.))
                for m in(-1,1): P=[add(X,(m*30,-m*9)),add(X,(m*(70+30*i),-m*20-40*q)),add(X,(m*(96+30*i)+m*20*q,-m*30-86*q-14*i)),add(X,(m*(70+30*i),-m*24-104*q-10*i))];line_(c,spline(P).tolist(),17,'#3A2A4A');line_(c,spline(P).tolist(),9,'#FFF4DC')
        else:
            u=EASE['out']((t-TK2+1)/3.)
            for m,Q in((-1,A0_),(1,A1_)): e=add(X,(m*(150+520*u),-m*46*(1+2*u)+90*sin(u*3)*m));rope_(Q,e,26,0);[line_(c,[e,add(e,(-m*(40+10*i),-24+16*i))],7,'#FFF4DC') for i in range(4)]
        rope_(B0,B1,24,-t*58.);
        if not cut: [line_(c,[X,polar(X,a+t*.7,60+34*abs(sin(t*2.1+a)))],5,'#FFE07A' if i%2 else '#FFFFFF') for i,a in enumerate(np.linspace(0,2*pi,7)[:-1])]
    return over_(cv2.GaussianBlur(put(None,'sky',1.6,900,-500),(0,0),3.),layer(f,skia.Matrix()))
def fall_(t,t0,n,x,y0,y1,a=120.):
    """rocking: left, right, left"""
    u=clamp((t-t0)/float(n));ph=u*n*.21;return x+a*sin(ph),lerp(y0,y1,u)-26*abs(cos(ph)),.42*cos(ph),cos(ph*.5+.3)
def fight(t):
    """the same girl twice, once with fur of paper"""
    d1,d2,d3=t-HIT1,t-HIT2,t-HIT3;q=oru(t);g=mimic(oru(t),(SGX,620.),s=1.12,px=-.7,py=.35,ear=(.2*sin(t*.5),1.1+.15*sin(t*.4)),tail=.8*sin(t*.5));Y0=620.;lz=5
    fr=lambda c:None;bk=lambda c:None;st=lambda c:None;zoom=1.
    if t<MV1+2: x=lerp(2500,1900,clamp((t-SPL)/14.));bk=lambda c:(string(c,(2700,1500),(x-60,Y0+100),40,3.6),buck(c,dict(at=(x,Y0+90),s=1.1,face=-1,run=t*.9,low=.8*sm(SPL,MV1,t),lid=.1),t=t))
    elif t<HIT1+12: x=lerp(1900,-700,clamp((t-MV1-2)/float(HIT1+10-MV1)));fr=lambda c:(string(c,(2700,1500),(x+60,Y0+240),60,3.6),buck(c,dict(at=(x,Y0+230),s=1.1,face=-1,run=t*1.2,low=1.),t=t))
    elif t<HIT2: u=clamp((t-HIT1-12)/float(HIT2-HIT1-12));x=lerp(-700,SGX-330,u);fr=lambda c:buck(c,dict(at=(x,Y0+120),s=1.1,face=1,run=t*1.2,low=1.),t=t)
    elif t<MV3-2:
        e=max(0,d2-3);x=SGX-330-46*e;y=Y0+120-9*e+1.0*e*e;fr=lambda c:(buck(c,dict(at=(x,y),s=1.1,face=1,rot=-.35*e*.45,dz=1,low=.3,legs=[(-150,90),(-120,110),(110,80),(130,60)]),t=t),d2<6 and star(c,SGX-170,Y0+90,150*(1-d2/7.)+30,t,'#FFE07A',7),d2<3 and star(c,SGX-170,Y0+90,90,-t,'#FFFFFF',7,0))
    elif t<HIT3: u=clamp((t-MV3+2)/float(HIT3-MV3+2));x=lerp(2500,SGX+390,u);fr=lambda c:(string(c,(2700,1500),(x-60,Y0+60),40,3.6),buck(c,dict(at=(x,Y0+20),s=1.1,face=-1,run=t*1.2,low=.9),t=t))
    elif t<MV4-2:
        e=max(0,d3-3);x=SGX+390+34*e;y=Y0+20-34*e+2.3*e*e;fr=lambda c:(string(c,(2700,1500),(x,y),40,3.6),buck(c,dict(at=(x,y),s=1.1,face=-1,rot=.5*e*.5,dz=1,low=-.3,legs=[(-150,90),(-120,110),(110,80),(130,60)]),t=t),d3<6 and star(c,SGX+230,Y0-40,170*(1-d3/7.)+30,t,'#FFE07A',7),d3<3 and star(c,SGX+230,Y0-40,100,-t,'#FFFFFF',7,0))
    elif t<TIED:
        u=(t-MV4+2)/float(TIED-MV4+2);a=-.4+u*u*2.2*2*pi*1.0+u*4;R_=lerp(560,150,u);x=SGX+R_*cos(a);front=sin(a)>0;y=Y0+70+80*sin(a);s_=.86+.24*sin(a);B_=lambda c:(string(c,(2700,1500),(x,y),20,3.6),buck(c,dict(at=(x,y),s=s_,face=1 if -sin(a)>0 else -1,run=t*1.5,low=.2,dz=u>.55),t=t),loop_(c,x,y,80*s_,int(u*5)) if u>.2 else None)
        g['rot']=.10*sin(t*1.8);sx=cos((t-3-MV4)*.9);g['px']=-.7*sx;(fr,bk)=(B_,bk) if front else (fr,B_)
    if t>=TIED:
        d=t-TIED;fr=lambda c:(string(c,(1500,-300),(1660+30*sin(d*.35)*math.exp(-d/22.)-100*sin(.35*sin(d*.35)*math.exp(-d/22.))*-1,372+(60*(1-clamp(d/5.)))),6,3.6),knot(c,1660+30*sin(d*.35)*math.exp(-d/22.),470+(60*(1-clamp(d/5.))),.86,t,.35*sin(d*.35)*math.exp(-d/22.)))
        g['at']=(1080.,640.);g.update(m=(40.,1.,1.),pr=1.1)
    # his half: the sky
    k=1.;sk=(0,0)
    for h_,a_ in((HIT2,16.),(HIT3,24.)): s1=sh_(t,h_,a_,9);sk=(sk[0]+s1[0],sk[1]+s1[1])
    def sf(c):
        bk(c);string(c,(300,1500),add(g['at'],(0,90)),30,3.8);gula(c,g,t=t);fr(c)
        if HIT1-2<=t<HIT1+8: pass
    hold=t in range(HIT2,HIT2+3) or t in range(HIT3,HIT3+3);o=put(None,'sky',.9,1200+(t-SPL)*(6 if t<TADA else 0)+(6*(TADA-SPL) if t>=TADA else 0),-560,sk)
    if hold: o=flash(o,.55)
    o=over_(o,layer(sf,mtx(k,960,540,sk)))
    # her half: a girl on a mat
    kk=2.35;q=dict(q)
    def of(c):
        p=poly([(-40,-40),(640,-40),(470,1120),(-40,1120)]);c.save();c.clipPath(p,True);F(c,p,'#FFC83E');X=(t-SPL)*7
        for i in range(-2,14): F(c,poly([(i*150-X%150,-50),(i*150+70-X%150,-50),(i*150-330-X%150,1150),(i*150-400-X%150,1150)]),'#F5A92E')
        F(c,rrect(-40,930,800,300,0),'#D67E50');F(c,rrect(-40,930,800,10,0),'#8A3A4A',.5);c.save();c.translate(268,952);c.scale(kk*.98,kk*.98);mat(c,0,4,.9);h=(MY-q['at'][1]);F(c,ell(0,4,46*(1-.0018*h),9*(1-.0018*h)),'#3A2A4A',.4);c.restore()
        qq=dict(q);qq.update(at=(268.,952.+(q['at'][1]-MY)*kk*.42),s=kk);qq['wind']=.5*sin(t*.7) if t>=MV4 and t<TADA else qq['wind'];person(c,'oru',qq,lw=3.4,lint=LT,t=t);c.restore();c.save();c.clipRect(skia.Rect.MakeXYWH(-40,-40,2000,1200));line_(c,[(640,-60),(467,1140)],22,'#17131F');line_(c,[(640,-60),(467,1140)],8,'#FFF8E8');c.restore()
    return over_(o,layer(of,skia.Matrix()))
def part2(t):
    if t<GOAT:
        # the red one makes an end of the green one
        if t<DUDA2:
            d=t-CHRG;x=lerp(2300,-500,clamp((t-CHRG+2)/18.));lx=720+6*sin(t*.4);ly=430+10*sin(t*.3);cut=t>=TK1;gu=gulaA(CORK+20);gu.update(at=(1560,860-14*(t-SKYF)+.0*(t-SKYF)) if t<SKYF+8 else (1560,748+8*sin(t*.3)),s=.62,rot=.1*sin(t*.4),px=-.8,py=-.6)
            def f(c):
                string(c,(300,1300),(lx-60,ly+40),20,3.4) if not cut else string(c,(300,1300),(430+90*sin(d*.4),760+20*(t-TK1)),30,3.4);string(c,(1500,1400),(1560,790),10,3.);gula(c,gu,lw=5.5,t=t)
                if t<TK1+4: st=3 if t<TK1 else max(0,3-(t-TK1));lizard(c,dict(at=(lx,ly),s=1.35,stage=st,jaw=clamp((t-CHRG)/4.),rot=-.05-.2*clamp((t-CHRG)/6.)),t=t)
                else: X_,Y_,a_,sx=fall_(t,TK1+4,26,lx,ly,ly+560,90);sheet_(c,X_,Y_,a_,.95,sx,cl=GRN3)
                if t>=CHRG-2: string(c,(2300,1300),(x,520),20,3.4);buck(c,dict(at=(x,520),s=1.2,face=-1,run=t*1.2,low=1.),t=t)
                if TK1<=t<TK1+4: star(c,330,700,26+10*(t-TK1),t,'#FFFFFF',4,3)
            return skyshot((1.,960,540),f,drift=-300-(t-SKYF)*4)
        K=Ch((0,P_('duda',**{**dict(yaw=.3,nod=-.4,m=ME(12,.9,-.4),brow=1.3,hl=(-66.,-252.),hr=(66.,-252.),kl='flach',kr='flach',al=-1.,ar=-2.1,bl=-1,br=1),**eyes(-.2,.4,-.6,.7)}),1,'hold'),(DUDA2+8,lambda t:P_('duda',c=(0,3*abs(sin(t*1.2))),h=(0,5*abs(sin(t*1.2))),**{**dict(yaw=.1,nod=-.1,m=ME(24,1.1,1.2,0,1),cheek=1.,brow=.9,hl=(-6.-22*abs(sin(t*1.2)),-150.),hr=(6.+22*abs(sin(t*1.2)),-150.),kl='flach',kr='flach',al=-1.2,ar=-1.94,bl=1,br=-1),**eyes(1.),**dict(happy=1.)}),6,'pop'))
        q=act('duda',K,t,W1(t));q.update(at=(960.,1360.),s=3.1);return skyshot((1.,960,540),lambda c:person(c,'duda',q,lw=3.5),drift=650)
    if t<TEJ2:
        X,Y=1275.,sty(10);la=Ch((0,-500.,1,'hold'),(GOAT-1,-26.,GLAND-GOAT,'lin'))(t);u=clamp((t-GOAT)/float(GLAND-GOAT));bx=X+178+50*sin(u*7)*(1-u)
        hd=Ch((0,(6.,10.),1,'hold'),(GLAND+3,(26.,66.),8,'soft'),(GEAT-3,(20.,44.),3,'soft'),(GEAT,(40.,82.),3,'snap'),(GEAT+4,(10.,0.),7,'soft'))(t);ch=max(0.,sin((t-GEAT-4)*1.1)) if t>=GEAT+4 else 0.
        def f(c):
            shad_(c,X+4,Y,96)
            if t<GEAT+2: sheet_(c,bx,Y+STH*-1-60+la*(1-u)*1.0-(26 if t<GLAND else 0)+58-(0 if t<GLAND else 14),(.4*cos(u*7) if t<GLAND else pi/2),.62,1. if t<GLAND else .30,0 if t<GLAND else .0,4.6,cl=GRN3)
            goat(c,dict(at=(X-30,Y),head=hd,tilt=Ch((0,0.,1,'hold'),(GLAND+3,.35,8,'soft'),(GEAT+4,-.05,7,'soft'))(t),jaw=(1. if GEAT-2<=t<GEAT+1 else .5*ch),cx=5*sin((t-GEAT)*1.1) if t>GEAT+4 else 0.,px=.6,py=.6 if GLAND<=t<GEAT else 0.,lid=.25 if t<GEAT+4 else .5,tail=.6*sin(t*.5)),t=t,load=(lambda G,x,y:G.group([(poly([(x-14,y-10),(x+34,y-16),(x+44-4*(t-GEAT-4)*.6,y+16),(x+18,y+34-(t-GEAT-4)*1.8),(x-10,y+18)]),GM)],lw=4.)) if GEAT+1<=t<GEAT+14 else None)
        return stepshot((1.75,X+90,Y-130),f)
    if t<BEH:
        K=Ch((0,P_('tej',**{**dict(yaw=-.2,nod=-.2,m=ME(8,0,0.),brow=-.2,ang=.3),**nz(eyes(.35,-.4,-.4))}),1,'hold'),(TEJ2+3,P_('tej',**{**dict(yaw=-.1,nod=-.1,m=ME(10,0,.5,-.4),brow=(-.5,.4),ang=.45),**nz(eyes(.42,.9,-.2))}),4,'snap'));q=tejq(t,K,(960.,1700.),4.2);return skyshot((1.,960,540),lambda c:person(c,'tej',q,lw=3.1,t=t),drift=-500)
    if t<DUCK+8:
        # behind you
        q=dict(oru(t));g=gulaA(t);g['at']=(1120.,470.+10*sin(t*.13)+(g['at'][1]-GY_-10*sin(t*.13))*1.);g['s']=1.1;q.update(at=(560.,1420.+0.),s=2.35,back=True);z=math.exp((t-TURN)/ (DUCK+4-TURN)*2.75)*.15 if t>=TURN else .15;bx=lerp(1500,1150,sm(TURN,DUCK,t));by=lerp(210,300,sm(TURN,DUCK-6,t))-(0 if t<DUCK else 40*(t-DUCK));z=min(z,2.6)
        g['px']=(-.62 if not POINT+3<=t<WAVE-2 else -.78);g['py']=.62 if not POINT+3<=t<WAVE-2 else .3
        if POINT+8<=t<WAVE+2: g['m']=(26.,.2,.3)
        if WAVE+4<=t<DUCK: g['m']=(38.,.9,1.);g['happy']=1. if t>WAVE+12 else 0.
        front=t>=DUCK+1;hd=add(q['at'],(q['hl'][0]*2.35,q['hl'][1]*2.35))
        def bz(c):
            string(c,(1800,1300),(bx,by+60*z),30,2.+1.6*z)
            if t<TURN: buck(c,dict(at=(1500,210),s=.42,run=t*.7),lw=4.6,t=t)
            elif t<TURN+3: buck(c,dict(at=(1500,210),s=.42,face=-1,run=t*.7),lw=4.6,t=t)
            else: buckfront(c,bx,by,z*1.25,t,lw=max(3.2,min(6.5,4.6+z)))
        def f(c):
            if not front: bz(c)
            t<DUCK+3 and string(c,hd,add(g['at'],(0,80)),20,3.6);gula(c,g,t=t)
            if front: bz(c)
            person(c,'oru',q,lw=3.8,t=t)
        return skyshot((1.,960,540),f,drift=60,sk=(0,0) if t<DUCK else (6*sin(t*2.7),6*cos(t*3.1)))
    if t<SPL:
        q=oru(t);g=gulaA(t);g['at']=(g['at'][0]-150,g['at'][1]+50);
        if t>=REAL+12: g['m']=(22.,.2,.1) if t<GRN+3 else (44.,.75,1.1)
        cam=Ch((0,(1.10,1430.,560.),1,'hold'),(REAL+4,(1.22,1420.,560.),50,'soft'),(GRN,(1.32,1430.,560.),8,'soft'))(t);hd=add(q['at'],q['hr'])
        bz=lambda c:(string(c,(2600,900),(lerp(2100,3000,(t-DUCK-8)/18.),200-20*(t-DUCK-8)),20),buck(c,dict(at=(lerp(2100,3000,(t-DUCK-8)/18.),120-20*(t-DUCK-8)),s=.9,face=1,run=t*1.2,low=.6),t=t)) if t<DUCK+26 else None
        return stage(cam,lambda c:(washing(c,t),steam(c,CHX,CHY,t),bz(c)),lambda c:(mat(c,MATX,MY+4),person(c,'oru',q,lint=LT,t=t)),lambda c:(string(c,hd,add(g['at'],(0,70)),26),gula(c,g,t=t)))
    if t<WORRY: return fight(t)
    # ------------------------------ a basket
    if t<PAPA2:
        g=gulaA(t);d=t-WORRY;L=Ch((0,(-.05,.3),1,'hold'),(WORRY+4,(-.85,.55),4,'snap'),(WORRY+13,(-.85,.55),4,'snap'))(t);tg=abs(sin((t-WORRY-9)*.9))*(t>WORRY+9)
        g.update(at=(960.,880.+14*tg),s=2.4,px=L[0],py=L[1],m=(40.,1.,1.) if t<WORRY+5 else (16.,.3,-.6),lid=0. if t<WORRY+6 else .16,pr=1.1 if t<WORRY+6 else .8,ear=(0. if t<WORRY+6 else -.4,1.1),hl=(-128.,-120.) if t<WORRY+7 else (-40.,-6.-24*tg),hr=(128.,-120.) if t<WORRY+7 else (128.,60.),happy=0.)
        return skyshot((1.,960,540),lambda c:gula(c,g,lw=4.6,t=t),drift=300)
    if t<CROSS:
        if COPY<=t<CROSS:
            # up there he takes a basket too. there isn't one
            g=gulaA(TAKEB+30);d=t-COPY;g.update(at=(1180.,560.+8*sin(t*.13)),s=1.05,hl=(-66.,24.),hr=(66.,24.),m=(20.,0.,.3),px=-.6,py=.6,tilt=.0,tail=0.)
            if t<COPY+6: g['hl']=mixv((-160.,-20.),(-66.,24.),EASE['pop'](d/6.));g['hr']=mixv((60.,-40.),(66.,24.),EASE['pop'](d/6.))
            fr_=t>=FREE;e=t-FREE
            def f(c):
                string(c,(500,1400),add(g['at'],(0,86)),6,3.8)
                if not fr_: string(c,(1560,-300),(1640+(10*sin(t*2.4) if t>COPY+3 else 0),222),6,3.4);knot(c,1640+(10*sin(t*2.4) if t>COPY+3 else 0),300,.7,t,.12*sin(t*1.9))
                else: x=1640+16*e+1.8*e*e;string(c,(2500,1200),(x,300),10,3.6);buck(c,dict(at=(x if e>4 else 1640,300),s=.8,face=1 if e>4 else -1,run=t*1.1,low=.3,rot=-.3*(e<5)),t=t);e<8 and [line_(c,[polar((1640,300),a,60+22*e),polar((1640,300),a+.3,90+26*e)],5,'#FFF8E8',1-e/8.) for a in np.linspace(0,2*pi,9)[:-1]]
                gula(c,g,t=t)
            return skyshot((1.,960,540),f,drift=200)
        q=oru(t);px=Ch((0,560.,1,'hold'),(PAPA2-2,930.,16,'soft'))(t);dst=t-PAPA2;push=Ch((0,0.,1,'hold'),(SEEP+13,16.,5,'pop'),(TAKEB+2,0.,8,'soft'))(t);has=t>=TAKEB+4
        ph=clamp((t-PAPA2+2)/16.)*2.;wl=(ph%1.)*pi if ph<2 else 0.
        p=P_('papa',p=(0,-6*abs(sin(ph*pi))),c=(6,-6*abs(sin(ph*pi))),h=(20,6-6*abs(sin(ph*pi))),**{**dict(at=(px,MY),face=1,yaw=.5,nod=.6,hl=(70.+push,-262.) if not has else Ch((0,(86.,-262.),1,'hold'),(TAKEB+4,(-98.,-170.),12,'soft'))(t),hr=(112.+push,-256.) if not has else Ch((0,(128.,-256.),1,'hold'),(TAKEB+4,(100.,-170.),12,'soft'))(t),kl='griff',kr='griff',al=.2 if not has else None,ar=.2 if not has else None,bl=1 if t<TAKEB+8 else 1,br=1 if not has else -1,fl=(-30.+34*sin(ph*pi)*(1 if ph<1 else -1),-18*max(0,sin(ph*pi)),0.),fr=(30.-20*sin(ph*pi)*(1 if ph<1 else -1),0.,0.)),**eyes(1.)});cam=Ch((0,(1.5,1130.,640.),1,'hold'),(TAKEB,(1.62,1140.,660.),18,'soft'))(t)
        bp=(px+126+push,MY-262);hd=add(q['at'],q['hr'])
        def fg(c):
            mat(c,MATX,MY+4)
            person(c,'papa',p,t=t,lint=LT,hand=(lambda G,w,a,w2,a2:basket(G,(w[0]+w2[0])/2.+46,(w[1]+w2[1])/2.+4,1.2)) if not has else None);person(c,'oru',q,lint=LT,t=t,hand=(lambda G,w,a,w2,a2:basket(G,(w[0]+w2[0])/2.,(w[1]+w2[1])/2.+4,.86)) if has else None)
        gx=(1700.,-60.)
        return stage(cam,lambda c:(washing(c,t),steam(c,CHX,CHY,t)),fg,lambda c:string(c,hd if not has else add(q['at'],(40,-172)),gx,10 if not has else 4))
    if t<GONE: return cross(t)
    if t<LOOKUP:
        g=gulaA(TAKEB+30);d=t-GONE;st=3 if d<4 else 2 if d<8 else 1 if d<12 else 0;g.update(at=(960.,470.+.6*d),s=1.5,hl=(-66.,24.),hr=(66.,24.),m=(14.,.0,-.5),px=-.62,py=.7,tilt=.02*d,pr=1.+.02*d,stage=st,tail=0.,lid=0.,eye=1. if d<13 else .2)
        def f(c):
            if t<FALLS: string(c,(760+30*d,1300+30*d),add(g['at'],(-10-3*d,130)),40,3.8);gula(c,g,t=TAKEB+30)
            else: X_,Y_,a_,sx=fall_(t,FALLS,34,960,520,1500,150);sheet_(c,X_,Y_,a_,1.7,sx,lw=4.6)
        return skyshot((1.,960,540),f,drift=200)
    if t<STAIRS:
        q=oru(t);q=dict(q);q.update(at=(800.,1330.),s=3.0);X_,Y_,a_,sx=fall_(t,LOOKUP-4,30,1530,-160,1240,110)
        return skyshot((1.,960,540),lambda c:(sheet_(c,X_,Y_,a_,1.0,sx),person(c,'oru',q,lw=3.4,t=t,hand=lambda G,w,a,w2,a2:basket(G,(w[0]+w2[0])/2.,(w[1]+w2[1])/2.+4,.86))),drift=100)
    if t<EVE_: return tug(t)
    return evening(t)
def tug(t):
    """whose is it"""
    X,Y=1275.,sty(10);gb=X-40;ox=gx_(12)+30;oy=sty(12);n0,n1=STAIRS+2,GRAB
    # she comes down the stairs, three at a time
    u=clamp((t-n0)/float(n1-n0));k=5;j=min(k,int(u*k));f=u*k-j;ax,ay=lambda i:gx_(12+(k-i)*1.0)+30+0,lambda i:sty(12+(k-i));x=lerp(ax(j),ax(min(k,j+1)),f);y=lerp(ay(j),ay(min(k,j+1)),f)-70*4*f*(1-f)*(u<1);pull=Ch((0,0.,1,'hold'),(RIP-7,26.,5,'soft'),(RIP,0.,2,'snap'))(t);tr=(1.8*sin(t*2.9),1.2*cos(t*3.7)) if GRAB+4<t<RIP else (0.,0.)
    gh=Ch((0,(26.,60.),1,'hold'),(STAIRS+8,(40.,70.),6,'soft'),(GRAB,(22.,34.),6,'soft'),(RIP-7,(10.,28.),5,'soft'),(RIP,(-10.,4.),4,'pop'),(RIP+6,(6.,0.),6,'soft'))(t);gone=t>=RIP;hw=add((gb,Y),(88+gh[0]+44,-132+gh[1]+16));gp=Ch((0,gb,1,'hold'),(GOES,gb-330.,22,'lin'))(t)
    if u<1: q=sky1_run('oru',(t-n0)*.42,at=(x,y),face=-1,nod=.3,m=ME(16,.8,-.2,0,1),brow=1.,**eyes(-.1,.6,.5))
    elif not gone: q=act('oru',Ch((0,P_('oru',p=(-10,14),c=(-24+.0,18),h=(-26,20),**{**dict(at=(ox,oy),face=-1,yaw=.6,nod=.2,m=ME(16,.2,-.5,0,1),ang=.35,brow=-.2,hl=(52.,-116.),hr=(70.,-112.),kl='faust',kr='faust',al=.2,ar=.2,bl=1,br=-1,fl=(-36.,0,0),fr=(30.,0,0)),**nz(eyes(.24,.8,.2))}),1,'hold'),(STARE,P_('oru',p=(-6,8),c=(-12,8),h=(-6,8),**{**dict(at=(ox,oy),face=-1,yaw=.65,nod=.1,m=ME(9,0,-.3),ang=.4,brow=-.5,hl=(52.,-116.),hr=(70.,-112.),kl='faust',kr='faust',al=.2,ar=.2,bl=1,br=-1,fl=(-36.,0,0),fr=(30.,0,0)),**nz(eyes(.42,.9,.1))}),6,'soft'),(RIP-7,P_('oru',p=(-22,18),c=(-48,20),h=(-60,16),**{**dict(at=(ox,oy),face=-1,yaw=.6,nod=.0,m=ME(17,.3,-.5,0,1),ang=.4,brow=-.3,hl=(24.,-118.),hr=(42.,-114.),kl='faust',kr='faust',al=.2,ar=.2,bl=1,br=-1,fl=(-36.,0,0),fr=(34.,0,0)),**nz(eyes(.5,.9,.1))}),5,'soft')),t,.1)
    else: q=act('oru',Ch((0,P_('oru',p=(-34,66),c=(-60,92),h=(-66,112),**{**dict(at=(ox,oy),face=-1,yaw=.4,nod=-.3,m=ME(14,.6,-.4),brow=1.2,hl=(8.,-90.),hr=(44.,-90.),kl='griff',kr='griff',al=-.3,ar=-.6,bl=1,br=-1,fl=(10.,0,-.3),fr=(42.,-6.,-.5)),**eyes(-.1,.6,-.3)}),1,'hold'),(RIP+10,P_('oru',p=(-34,66),c=(-46,96),h=(-34,122),**{**dict(at=(ox,oy),face=-1,yaw=.2,nod=.5,m=ME(10,0,-.9),brow=.7,ang=-.5,hl=(4.,-60.),hr=(40.,-60.),kl='griff',kr='griff',al=.4,ar=.6,bl=1,br=-1,fl=(10.,0,-.3),fr=(42.,-6.,-.5)),**nz(eyes(.35,.1,.8))}),9,'soft')),t,.05)
    hands=add(q['at'],(-lerpp(q['hl'],q['hr'],.5)[0],lerpp(q['hl'],q['hr'],.5)[1]));cam=Ch((0,(1.35,X+230,Y-190),1,'hold'),(GRAB,(1.7,X+170,Y-200),10,'soft'),(RIP+4,(1.6,X+190,Y-170),12,'soft'))(t)
    def f(c):
        shad_(c,gp+4,Y,96);u>=1 and shad_(c,ox,oy,60)
        ch=max(0.,sin((t-RIP)*1.1)) if gone else 0.;wk=(t-GOES)*.4 if t>=GOES else None;fc=1 if t<GOES-3 else -1
        if u<1: sheet_(c,hw[0]+26,hw[1]+20,.9+.05*sin(t),.62,.8,0,4.6)
        elif not gone:                                       # taut
            A,B=add(hw,tr),add(hands,(-6,2));a=atan2(B[1]-A[1],B[0]-A[0]);L=hypot(B[0]-A[0],B[1]-A[1]);M_=lerpp(A,B,.5);c.save();c.translate(*M_);c.rotate(math.degrees(a));w=L/2.+16;fo=Fold(c,4.8);b=[(-w,-14),(-w*.4,-44),(w*.4,-46),(w,-16),(w,14),(w*.4,40),(-w*.4,42),(-w,14)];fo.part(b,[(b,BM,0),([(-w,-60),(w,-60),(w,-4),(-w,-2)],BL,0),([(-w,22),(w,20),(w,60),(-w,60)],BD,.6)],[[(-w,0),(w,0)],[(-w*.4,-44),(w*.4,40)]]);F(c,ell(1,-1,30,25),INKS);F(c,ell(0,-2,25,20),LBL);edge(c,ell(0,-2,20,16),2,'#C9473F',.75);c.restore()
        goat(c,dict(at=(gp,Y if t<GOES+6 else Y+STH*int(min(2,(gb-gp)/150.+.4))),face=fc,head=gh if t<GOES-3 else (0.,0.),jaw=.18 if not gone else .5*ch,cx=5*sin((t-RIP)*1.1) if gone else 0.,px=.6,lid=Ch((0,.25,1,'hold'),(STARE+4,.5,4,'soft'),(RIP,.1,2,'snap'),(RIP+8,.5,6,'soft'))(t),walk=wk,tail=.4*sin(t*.3)),t=t,load=(lambda G,x_,y_:G.group([(poly([(x_-8,y_-8),(x_+18,y_-14),(x_+24,y_+4),(x_+12,y_+14),(x_-6,y_+10)]),BM)],lw=3.6)) if gone and t<RIP+20 else None)
        person(c,'oru',q,lint=LT,t=t,hand=(lambda G,w,a,w2,a2:sheet_(c,(w[0]+w2[0])/2.+6,(w[1]+w2[1])/2.-10,.1,.44,-1.,0,4.4,bite=1)) if gone else None)
        if gone and t<RIP+7: star(c,(hw[0]+hands[0])/2.,(hw[1]+hands[1])/2.,70*(1-(t-RIP)/7.)+12,t,'#FFE07A',6)
    return stepshot(cam,f,sk=sh_(t,RIP,12,7))
def sky1_run(w,ph,**k):
    s=SP[w];r=P_(w,p=(4,-8*abs(sin(ph*pi))),c=(16,-10*abs(sin(ph*pi))),h=(26,-11*abs(sin(ph*pi))));A=sum(s['a']);sw=sin(ph*pi);C=r['chest'];st=sum(s['l'])*.5;ft=lambda p:(st*cos(p*pi),-s['l'][0]*.7*max(0,sin(p*pi)),.5*sin(p*pi));r.update(fl=ft(ph),fr=ft(ph+1),hl=(C[0]-A*.2+A*.5*sw,C[1]+A*.35),hr=(C[0]+A*.3-A*.5*sw,C[1]+A*.3),kl='offen',kr='offen',bl=-1,br=-1,wind=-.7);r.update(k);return r
# ------------------------------------------------------------------ the evening
def evening(t):
    if t<TCATCH:
        def fg(c): mat(c,MATX,MY+4);oq=act('oru',Ch((0,P_('oru',**{**dict(at=(MATX,MY),yaw=.3,nod=.4,m=ME(9,0,-.6),brow=.7,ang=-.3,hl=(20.,-120.),hr=(54.,-120.),kl='griff',kr='griff',al=-.2,ar=-2.9,bl=1,br=-1),**nz(eyes(.3,.4,.7))}),1,'hold'),(CALM+4,P_('oru',**{**dict(at=(MATX,MY),yaw=-.2,nod=-.3,m=ME(9,.3,-.4),brow=1.1,hl=(20.,-120.),hr=(54.,-120.),kl='griff',kr='griff',al=-.2,ar=-2.9,bl=1,br=-1),**eyes(-.1,-.4,-.6)}),6,'pop')),t,W1(t)*.6);person(c,'oru',oq,t=t,hand=lambda G,w,a,w2,a2:packet(c,(w[0]+w2[0])/2.,(w[1]+w2[1])/2.-4,0,.44,'gula',bite=1))
        fl=clamp((t-CALM-3)/6.);return stage((1.2,1180.,620.),lambda c:(washing(c,t),steam(c,CHX,CHY,t,.8,w=.6*(1-fl))),fg,None,ev=True)
    if t<SIT:
        # without wind it's a square of paper. he catches it with two fingers
        u=clamp((t-TCATCH)/11.);K=Ch((0,P_('tej',**{**dict(yaw=-.2,nod=-.5,m=ME(8,0,-.1),brow=-.1,ang=.2,hr=(74.,-300.),kr='pinz',ar=-1.2,br=1),**nz(eyes(.2,.4,-.7))}),1,'hold'),(TCATCH+11,P_('tej',**{**dict(yaw=.1,nod=.1,m=ME(8,0,.1),brow=-.2,ang=.3,hr=(80.,-280.),kr='pinz',ar=-1.2,br=1),**nz(eyes(.4,.5,-.1))}),4,'snap'),(BDOWN+3,P_('tej',c=(0,-3),h=(0,-5),**{**dict(yaw=-.5,nod=-.35,m=ME(12,0,.9),brow=.4,hr=(80.,-250.),kr='pinz',ar=-1.2,br=1,hl=(-74.,-250.),kl='kelle',al=-2.0,bl=-1),**eyes(.2,-.7,-.6)}),6,'pop'));q=tejq(t,K,(1060.,1480.),2.7);hr=add(q['at'],(q['hr'][0]*2.7+4,q['hr'][1]*2.7-100));by=Ch((0,-200.,1,'hold'),(BDOWN-4,330.,16,'soft'))(t);p=(hr[0]+60*sin(u*6)*(1-u),lerp(-220,hr[1],u*u),.5*cos(u*6)*(1-u))
        def f(c): string(c,(560,-100),(560,by-90),0,3.8);G=Gp(c,5.);G.group([(tube([(560,by-110),(560,by-70),(570,by-60)],[5,5,4]),'#8A93A8')]);bun(c,560,by,1.7,.03*sin(t*.4),.8,t);packet(c,p[0],p[1],p[2],1.15,'buck',lw=4.6);person(c,'tej',q,lw=3.3,t=t)
        return skyshot((1.,960,540),f,ev=True,drift=-200)
    if t<WIDE2: return again(t)
    if t<FEED: return look_(t)
    return feed(t)
PK=lambda c,G,w,a,w2,a2,s=.44,dy=-10,al=0.,**k:packet(c,(w[0]+w2[0])/2.,(w[1]+w2[1])/2.+dy,al,s,'gula',bite=1,**k)
def small(t,t0,at,s,**k):
    """one breath"""
    d=t-t0;z=(.5,.85,1.2,1.1,.95,1.)[min(5,d)];return {**dict(at=at,s=s*z,stage=1 if d<1 else 2 if d<2 else 3,bite=1,px=-.62,py=-.25,m=(36.,.7,1.),ear=(.15*sin(t*.6),.3),tail=.6*sin(t*.6),hl=(-120.,-10.),hr=(120.,-10.),eye=1.,pr=1.1),**k}
def again(t):
    q=oru(t);up=t<HEAVE
    if up:
        cam=Ch((0,(1.45,1180.,640.),1,'hold'),(BLOW1-8,(1.85,1220.,690.),10,'soft'),(OFF2+6,(1.35,1000.,600.),14,'soft'),(IDEA,(1.7,1140.,660.),7,'pop'))(t);hx=q['at'][0]+(q['hl'][0]+q['hr'][0])/2.;hy=MY+(q['hl'][1]+q['hr'][1])/2.
        def fg(c):
            mat(c,MATX,MY+4);G=Gp(c,5.);basket(G,1010.,MY-24,1.)
            h=None
            if t<TOSS2: h=lambda G,w,a,w2,a2:PK(c,G,w,a,w2,a2)
            elif BLOW1-7<=t<BLOW1 or OFF1<=t<BLOW2: h=lambda G,w,a,w2,a2:PK(c,G,w,a,w2,a2,.44,-30)
            elif t>=OFF2: h=lambda G,w,a,w2,a2:packet(c,w2[0]+2,w2[1]+30,.2,.42,'gula',bite=1)
            person(c,'oru',q,lint=LT,t=t,hand=h)
        def fr(c):
            if TOSS2<=t<ONHEAD+22:
                a=add(q['at'],q['hr']);u=(t-TOSS2)/float(ONHEAD-TOSS2);hd=add(q['at'],add(q['head'],(6,-104)))
                if u<1: packet(c,lerp(a[0],MATX+4,u),lerp(a[1]-30,hd[1],u)-190*4*u*(1-u),u*5.,.44,'gula',bite=1)
                elif t<BLOW1-7: v=clamp((t-ONHEAD-7)/6.);packet(c,lerp(hd[0],MATX+78,v),lerp(hd[1]+(8 if t<ONHEAD+2 else 0),MY-172,v),.25+v*.0,.44,'gula',bite=1)
            for t0,t1,n in((BLOW1,OFF1,1.),(BLOW2,OFF2,.6)):
                if t0<=t<t1:
                    e=t-t0;g=small(t,t0,(hx+12,hy-64+5*sin(t*.5)),.42,px=-.75,py=-.25);g['eye']=1. if t<t1-3 else .2;(e<6) and [line_(c,[(hx-40+10*e,hy-20+i*9),(hx-16+13*e,hy-26+i*7)],4,'#FFFFFF',.9) for i in(-1,0,1)];gula(c,g,lw=8.,t=t)
                    if t>=t1-2: g['stage']=1
            if t<PUFF+16 and t>=PUFF: puff(c,CHX+10,CHY-30-6*(t-PUFF),46,(t-PUFF)/16.,7,seed=3)
        return stage(cam,lambda c:(washing(c,t),steam(c,CHX,CHY,t,.5 if t<PUFF else 1.,w=0.)),fg,fr,ev=True)
    # wet washing on a hot copper
    cam=Ch((0,(1.35,560.,640.),1,'hold'),(DUMP+4,(1.25,580.,520.),12,'soft'),(PLUG2-6,(1.0,620.,440.),12,'soft'),(PLUG2+2,(1.1,600.,420.),14,'soft'),(CORK2-1,lambda t:(.92,640.,CHY-120-760*(1-math.exp(-(t-CORK2)/9.))+150),1,'hold'))(t);sk=sh_(t,DUMP,12,8) if t<CORK2 else sh_(t,CORK2,30,14);d=t-DUMP;pl=(CHX,CHY-46);hd=add(q['at'],q['hr'])
    def fg(c):
        t>=DUMP+6 and t<CORK2+3 and pipe(c,CORK2-22,t,True)
        G=Gp(c,5.);bk=t<DUMP-1
        person(c,'oru',q,lint=LT,t=t,hand=lambda G,w,a,w2,a2:(basket(G,(w[0]+w2[0])/2.+(-16 if t>DUMP-9 else 0),(w[1]+w2[1])/2.-8,1.,-.9*sm(DUMP-6,DUMP-1,t),1. if t<DUMP-2 else 0.) if t<DUMP+5 else packet(c,w2[0]+2,w2[1]+30,.2,.42,'gula',bite=1) if t<PLUG2-6 else None))
        if t>=DUMP+5: u=clamp((t-DUMP-5)/9.);basket(G,lerp(700,880,u),lerp(MY-190,MY-24,u*u)-40*sin(u*pi),1.,-.9+.9*u,0.)
    def fr(c):
        if DUMP-3<=t<DUMP+6: u=clamp((t-DUMP+3)/6.);P=lerpp((640,MY-250),(CHX+10,742),u);y=P[1]-60*sin(u*pi);G=Gp(c,5.);u<1 and G.group([(blob([(P[0]-60,y),(P[0]-30,y-46),(P[0]+20,y-40),(P[0]+64,y-6),(P[0]+30,y+34),(P[0]-30,y+30)]),'#F4F0E4')],[(blob([(P[0],y),(P[0]+30,y-20),(P[0]+70,y),(P[0]+30,y+40)]),'#BFC8E0'),(blob([(P[0]-50,y-4),(P[0]-24,y-30),(P[0]-10,y)]),'#F2A0B4')])
        if DUMP+2<=t<PLUG2+10: e=t-DUMP-2;[puff(c,CHX+sg*(90+7*e*(1-e/60.)),738-3*e,70,clamp(((e+i*7)%22)/22.),7,seed=i+3) for i,sg in enumerate((-1,1,-.5,.6))]
        if PLUG2-6<=t<CORK2:
            u=clamp((t-PLUG2+6)/6.);a=add(q['at'],q['hr']);P=(lerp(a[0],pl[0],u),lerp(a[1],pl[1],u)-120*4*u*(1-u));k=clamp((t-PLUG2)/14.);packet(c,P[0]+3*sin(t*2.4)*k*(u>=1),P[1]-6*k,u*2*pi+.04*sin(t*2.)*k,.62*(1+.1*k),'gula',bite=1);u>=1 and [puff(c,CHX+sg*46,CHY+4,16,((t*.13+i*.5)%1.),4,seed=i) for i,sg in enumerate((-1,1))]
        if t>=CORK2:
            e=t-CORK2;y=CHY-120-760*(1-math.exp(-e/9.));[puff(c,CHX+14*sin(i*2.1),yy,96-5*i,clamp(((e+i*3)%26)/26.*.8),9,seed=i) for i,yy in enumerate(np.arange(y+190,CHY+30,120))];string(c,hd,(CHX,y+60),50,3.4);g=gulaA(CORK+3);g.update(at=(CHX,y),s=1.05*(1.25 if e<2 else 1.),stage=1 if e<1 else 2 if e<2 else 3,rot=.05*sin(t*.5),bite=1,px=.3,py=.75,m=(42.,1.,1.1),ear=(.2*sin(t*.5),.2));gula(c,g,t=t)
    return stage(cam,lambda c:washing(c,t),fg,fr,ev=True,sk=sk)
def look_(t):
    """everybody looks up"""
    if t<CHEER:
        k=lerp(1.,1.14,sm(WIDE2,CHEER,t));o=put(None,'wide',k,960,500,ev=True);gy_=lerp(440,372,EASE['out']((t-WIDE2)/26.));g=gulaA(CORK+3);g.update(at=(620.+10*sin(t*.1),gy_+6*sin(t*.2)),s=.8,rot=.04*sin(t*.2),bite=1,px=.15,py=.75,m=(40.,.8,1.1),ear=(.15*sin(t*.4),.25),hl=(-136.,-70.+20*sin(t*.4)),hr=(136.,-70.-20*sin(t*.4)),fl=(-46.,176.+8*sin(t*.4)),fr=(46.,176.-8*sin(t*.4)))
        def f(c):
            [puff(c,560+10*sin(i*2.),yy,64-3*i,clamp(((t*.8+i*4)%26)/26.*.75),9,seed=i) for i,yy in enumerate(np.arange(gy_+190,830,84))];string(c,(640,800),(620,gy_+60),30,3.);gula(c,g,t=t);up=dict(yaw=.4,nod=-.6,m=ME(12,.8,.3),brow=1.2)
            string(c,(1050,330),(1345,452),14,2.6);bun(c,1345,486,.62,.04*sin(t*.4),.8,t);person(c,'goro',{**dict(at=(1080,470),s=.34,yaw=-.5,nod=-.5,m=ME(16,.6,0),brow=1.,hl=(-90.,-410.),hr=(-60.,-380.),kl='faust',kr='faust',bl=-1,br=-1),**eyes(-.1,-.6,-.4)},lw=6.);person(c,'duda',{**dict(at=(300,566),s=.46,**up),**eyes(-.2,.6,-.6)},lw=6.);person(c,'tej',{**dict(at=(1420,648),s=.46,yaw=-.5,nod=-.5,m=ME(8,.5,-.2),brow=1.),**eyes(-.1,-.6,-.6)},lw=6.)
            q=dict(oru(WIDE2-1));q.update(at=(640.,934.),s=.86);person(c,'oru',q,lw=5.4)
        return over_(o,tint(layer(f,mtx(k,960,500)),True))
    if t<GOAT2:
        q=act('duda',lambda t:P_('duda',c=(0,-8*abs(sin(t*.7))),h=(0,-12*abs(sin(t*.7))),**{**dict(yaw=.3,nod=-.4,m=ME(25,1.2,1.1,0,1),cheek=1.,brow=1.2,hl=(-74.,-234.+20*sin(t*.7)),hr=(74.,-234.-20*sin(t*.7)),kl='faust',kr='faust',al=-2.,ar=-1.1,bl=-1,br=1),**eyes(-.15,.5,-.6)}),t,0.);q.update(at=(960.,1340.),s=3.);return skyshot((1.,960,540),lambda c:person(c,'duda',q,lw=3.5),ev=True,drift=500)
    if t<BUNB:
        X,Y=1275.,sty(10);ch=.5*max(0,sin(t*1.1)) if t<GOAT2+5 else .35;hd=Ch((0,(0.,0.),1,'hold'),(GOAT2+5,(-14.,-10.),5,'pop'))(t);return stepshot((2.2,X+80,Y-130),lambda c:(shad_(c,X+4,Y,96),goat(c,dict(at=(X-10,Y),head=hd,tilt=Ch((0,0.,1,'hold'),(GOAT2+5,-.42,5,'pop'))(t),jaw=ch,cx=5*sin(t*1.1) if t<GOAT2+5 else 0.,lid=.45 if t<GOAT2+5 else -.0,px=.6,py=-.6 if t>GOAT2+5 else 0.),t=t,load=lambda G,x,y:G.group([(poly([(x-8,y-6),(x+14,y-10),(x+18,y+4),(x+6,y+12)]),BM)],lw=3.4))),ev=True)
    if t<PAPA3:
        # the bun changes its mind
        d=t-BUNB;by=Ch((0,470.,1,'hold'),(BUNB+7,500.,4,'soft'),(BUNB+11,-320.,9,'fall'))(t);K=Ch((0,P_('tej',**{**dict(yaw=-.3,nod=-.2,m=ME(12,0,.8),brow=.3,hl=(-100.,-226.),hr=(-58.,-208.),kl='kelle',kr='kelle',al=-2.6,ar=-2.2,bl=-1,br=-1),**eyes(1.),**dict(happy=1.)}),1,'hold'),(BUNB+13,P_('tej',**{**dict(yaw=-.4,nod=-.3,m=ME(8,.35,-.4),brow=(1.2,.4),hl=(-98.,-222.),hr=(-58.,-204.),kl='kelle',kr='kelle',al=-2.6,ar=-2.2,bl=-1,br=-1),**eyes(-.1,-.7,-.7,.8)}),5,'pop'),(BUNB+20,P_('tej',c=(0,4),h=(0,8),**{**dict(yaw=.0,nod=.1,m=ME(9,0,-.7),brow=(-.2,.7),hl=(-98.,-222.),hr=(-58.,-204.),kl='kelle',kr='kelle',al=-2.6,ar=-2.2,bl=-1,br=-1),**eyes(.45,.0,.0)}),4,'soft'));q=tejq(t,K,(1240.,1420.),2.7)
        return skyshot((1.,960,540),lambda c:(string(c,(968,-100),(968,by+130),0,3.8),person(c,'tej',q,lw=3.3,t=t),bun(c,968,by+200,1.7,.04*sin(t*.6),.8,t)),ev=True,drift=-200)
    # and one man who still hasn't noticed anything
    q=P_('papa',c=(4,0),h=(18,8),**{**dict(at=(900.,MY),yaw=.5,nod=.6,hl=(70.+14*(sm(PAPA3+8,PAPA3+11,t)-sm(PAPA3+13,PAPA3+16,t)),-262.),hr=(112.+14*(sm(PAPA3+8,PAPA3+11,t)-sm(PAPA3+13,PAPA3+16,t)),-256.),kl='griff',kr='griff',al=.2,ar=.2,bl=1,br=1),**eyes(1.)})
    return stage((1.45,1080.,640.),lambda c:(washing(c,t),steam(c,CHX,CHY,t,1.,w=0.)),lambda c:(mat(c,MATX,MY+4),person(c,'papa',q,t=t,hand=lambda G,w,a,w2,a2:basket(G,(w[0]+w2[0])/2.+46,(w[1]+w2[1])/2.+4,1.2))),None,ev=True)
def feed(t):
    """hot, and only for one breath"""
    q=oru(t);asleep=not(BLOW3<=t<OFF3 or BLOW4<=t<OFF4);SX=1086.;q['at']=(SX,MY);bx=Ch((0,(1166.,MY-150.),1,'hold'),(OFFER,(1196.,MY-128.),8,'soft'),(BITE+4,(1172.,MY-116.),7,'soft'))(t);q['hr']=(bx[0]-SX-14,bx[1]-MY+22);q['ar']=-.1;q['kr']='platt';q['br']=-1;q['hl']=(-40.,-44.);q['kl']='ruhe';q['al']=1.2;q['bl']=1;cam=Ch((0,(2.5,1190.,780.),1,'hold'),(OFFER,(2.75,1190.,786.),50,'soft'),(OFF3+4,(3.0,1196.,790.),40,'soft'))(t);pk=(1296.,MY-50)
    if t>=BLK:
        o=np.full((H,W,3),(20,14,18),np.uint8)
        if t<BLOW5: return o
        d=t-BLOW5;e=EASE['pop'](d/5.) if t<END-7 else max(0.,1-(t-END+7)/4.);ch=sin((t-BLOW5-6)*1.15) if BLOW5+6<=t<WINK-3 else 0.;wk=WINK<=t<WINK+5
        def f(c):
            r=190.;c.translate(960,500);c.scale(1.,max(.03,e));F(c,ell(0,0,r,r),LBL);edge(c,ell(0,0,r-26,r-26),7,'#C9473F',.75)
            if wk: line_(c,[(-110,12),(0,-44),(110,12)],30)
            else: F(c,ell(0,14*ch,84,84),INKS);F(c,ell(-28,-32+14*ch,25,25),'#FFFFFF');F(c,ell(28,30+14*ch,12,12),'#FFFFFF')
        def m_(c):
            if e>.5 and t<END-7: y=800+16*ch;line_(c,[(860,y-8),(925,y+10+10*ch),(995,y+10-10*ch),(1060,y-8)],20,'#5FB4EE') if not wk else line_(c,[(860,y-20),(925,y+8),(995,y+8),(1060,y-20)],20,'#5FB4EE')
        return over_(over_(o,layer(f,skia.Matrix())),layer(m_,skia.Matrix()))
    def fg(c):
        mat(c,SX,MY+6);shad_(c,1296,MY+4,54);person(c,'oru',{**q,'arms':'no'},t=t)
        if asleep: packet(c,pk[0],pk[1],.06+(.05*sin((t-OFF3)*1.4)*math.exp(-(t-OFF3)/6.) if t>=OFF3 else 0.),.62,'gula',lw=5.,bite=1,lump=0. if t<OFF3 else 1.)
        else:
            b=t<OFF3;t0=BLOW3 if b else BLOW4;g=small(t,t0,(pk[0],MY-92.),.54,hl=(-112.,50.),hr=(112.,50.),fl=(-50.,166.),fr=(50.,166.),px=-.75 if b else -.7,py=.2 if b else -.2)
            if b: j=clamp((t-BLOW3-2)/3.);g.update(m=(46.,1.3*j,.3) if t<BITE else (40.,.0,.6),pr=1.3,head=(-62.*sm(BLOW3+2,BITE,t),12.*sm(BLOW3+2,BITE,t)),lean=.0,lump=0.)
            else: ch=sin((t-CHEW)*1.2);g.update(m=(24.,.10+.14*abs(ch),.4) if t<OFF4 else (24,0,.5),head=(5*ch,4*abs(ch)),lump=.9,ka=.6*sm(CHEW,OFF4,t),pr=1.15)
            gula(c,g,lw=6.4,t=t)
        t<BITE and bun(c,bx[0],bx[1],.62,.0,.9,t)
        if t>=BITE: bun(c,bx[0],bx[1],.62,0,.5,t,bite=1)
        person(c,'oru',{**q,'arms':'only'},t=t)
        for t0 in(BLOW3,BLOW4):
            if t0<=t<t0+6: e=t-t0;h=add(q['at'],q['head']);[line_(c,[(h[0]+62+11*e,h[1]+48+3*e+i*7),(h[0]+80+14*e,h[1]+52+4*e+i*9)],3.4,'#FFFFFF',.9) for i in(-2,0,2)]
    o=stage(cam,lambda c:washing(c,t),fg,None,ev=True)
    if t>=IRIS: r=lerp(1200.,0.,sm(0,1,(t-IRIS)/14.)) if t<IRIS+14 else 0.;x,y=960+(pk[0]-cam[1])*cam[0],540+(pk[1]-10-cam[2])*cam[0];Mk=np.zeros((H,W),np.uint8);r>1 and cv2.circle(Mk,(int(x*8),int(y*8)),int(r*8),255,-1,cv2.LINE_AA,3);bg=np.full_like(o,(20,14,18));m3=cv2.merge([Mk]*3);o=cv2.add(cv2.multiply(o,m3,scale=1/255.),cv2.multiply(bg,cv2.merge([255-Mk]*3),scale=1/255.))
    return o
