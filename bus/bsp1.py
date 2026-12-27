"""THE LONG WAY HOME 1 a: how one misses one's stop"""
from bsb import *
RY=944                                                                          # where the wheels are
def outd(c,t='d',far='hillf',moon=0):
    """the road by the stop. what's behind it"""
    G=c.bg('skyd' if t=='d' else 'skyn',.05,-160,-160,1.25); c.cut(G,far,.18,-200,150,1.) if far else None; return G
# ------------------------------------------------------------------ 1
CRY=560
def a1():
    d=470; UPS=122; CUT=262; BUS=356; OPEN=440
    def f(i):
        i=ST(i)
        if i<CUT: # the sun goes down. and comes up again
            c=C(1600,gl(i,(0,430),(110,470),(UPS+60,520),(CUT,560)),gl(i,(0,1.18),(110,1.12),(CUT,1.0))); G=c.bg('skyd',.05,-160,-160,1.25); set_=E((i-6)/92.); SYY=CRY-210+350*set_
            c.cut(G,'sun',1.,1600-125,SYY-125,.33); G=glow(G,*c.p(1600,SYY),620*c.z,(255,190,90),.55*(1-.75*set_)); far=c.cut(G,'hillf',.5,330,170,1.)
            up=i-UPS; st=max(0,up)/15.*math.pi; k=lerp9(.72,1.16,E((up-60)/90.)) if up>60 else .72; yb=lerp9(CRY+392,CRY+16,1-(1-min(1,max(0,up)/62.))**1.6) if up<62 else lerp9(CRY+16,CRY+250,E((up-62)/110.)*.9+.1*(up-62)/110.); xb=1600+34*math.sin(max(0,up-50)*.022); fe,dy=wkf(max(0,up),15.); bob=9*abs(math.sin(st*2/2)) if up>0 else 0
            wa=math.sin(max(0,up)/15.*6.283); q=dict(tx=.1*math.sin(up*.05),feet=fe,dy=dy,r=2.4*wa,hr=-2*wa,hat=(3*wa,5+5*abs(wa),3.5*wa),ts=9*wa,br_=-3*wa,up=.42,e=(0,.35),al=((-94,-20-14*wa),'open',95,-1),ar=((94,-20+14*wa),'open',85,1),m='flat',glint=.25*math.sin(up*.04))
            B=lambda s:boy(s,xb,yb-bob*k,k,1,**q); hl=g(lambda G:c.cut(G,'hill',1.,0,0,1.)); L=[]
            if up>0 and up<62: L=[c.L(B,DU),hl]
            elif up>=62: L=[hl,c.L(lambda s:shw(s,xb,yb+6,96*k,15*k,70,'#3a2440')),c.L(B,DU)]
            else: L=[hl]
            dk=.80+.20*(1-set_) if up<0 else .80+.06*E(up/50.); return pic(G,*L,tintg((dk*1.02,dk*.97,dk*1.02)),vign(.18))
        j=i-CUT; c=C(gl(i,(CUT,1560),(BUS,1600),(d,1610)),gl(i,(CUT,622),(d,640)),gl(i,(CUT,1.0),(d,1.05))); G=outd(c); c.cut(G,'stopd',1.,0,0,1.)
        wx=lerp9(1010,1850,min(1.,j/84.)); wk_=j<84; fe,dy=wkb(j,14.); wa=math.sin(j/14.*6.283)
        yw=S((j-98)/14.)*(1-S((j-134)/10.)); q=dict(tx=.55,feet=fe,dy=dy,r=3+2*wa,hr=-2*wa,hat=(4+2*wa,6,4+3*wa),ts=-10+8*wa,up=.4,e=(.4,.3),al=((-70-30*wa,-14),'open',95,-1),ar=((74+30*wa,-10),'open',85,1)) if wk_ else dict(tx=lerp9(.5,-.45,S((i-BUS+16)/10.)),dy=3*math.sin(j*.12)-6*yw,hr=-10*yw,hy=-10*yw,hat=(4-8*yw,6-16*yw,4-12*yw),ts=-10+30*yw,up=.98 if yw>.3 else lerp9(.42,.12,S((i-BUS+16)/10.)),e=(lerp9(.3,-.7,S((i-BUS+16)/10.)),.2),m='yell' if yw>.3 else 'flat',mo=yw*.8,br=(8*yw,0),ar=((40-10*yw,-120-10*yw),'flat',-110,1) if yw>.3 else ((88,-8),'open',85,1),al=((-88,-8),'open',95,-1))
        if j>=84 and yw<.3: q['up']=blk(j,90,150,196,up=q['up'])
        # the bus
        u=min(1.,max(0,(i-BUS)/62.)); bx=lerp9(-700,1424,1-(1-u)**2.2); v=(1-u)**1.2*2.2*2124/62.; stopt=i-BUS-62; dip=(-3.2*math.sin(max(0,stopt)*.55)*math.exp(-max(0,stopt)*.13) if stopt>=0 else 2.2*min(1,u*3)*(u>.55)); op=pop9((i-OPEN)/12.) if i>=OPEN else 0
        BS=lambda s:bus(s,bx,RY,.62,1,i,a=bx/50.,r=dip,sq=1+.012*math.sin(i*1.1)*(1 if stopt<0 else .4),door=min(1.,op),lit=1,night=0,lean=(.9*(1-u)*(u>.05)-(1.1*max(0,u-.6)/.4 if u<1 else 0)+(1.1*math.exp(-stopt*.18)*math.cos(stopt*.6) if stopt>=0 else 0)),ppl=dayp(i),cab=lambda s:dcab(s,i),step=lambda s:None)
        L=[c.L(lambda s:shw(s,bx,RY+4,470,26,90,'#2a1c38')),c.L(BS,DU)] if i>=BUS else []
        k_=g(lambda G:c.cut(G,'kerbd',1.,0,1000,1.)); FY=1092
        return pic(G,*L,k_,c.L(lambda s:(shw(s,1990,FY-8,44,10,90,'#4a2c44'),stopp(s,1990,FY-8,.86),shw(s,wx,FY+4,90*.72,13,90,'#4a2c44'),boy(s,wx,FY,.74,1,**q),i>=OPEN and puffs(s,1690,RY+8,(i-OPEN)/26.,.6,6,'#f4dccc',150)),DU),beam([c.p(bx+440,RY-120),c.p(bx+1500,RY-260),c.p(bx+1500,RY+60)],a=.22) if i>=BUS else None,vign(.18))
    return d,f
def dcab(s,i,r=0.,cup=0.):
    """the one who drives by day, through the side window"""
    with s.at(604,-306,r): 
        with s.at(0,-60,0,.74): 
            H1=[(-60,-34),(-58,26),(-20,54),(30,52),(60,20),(58,-38),(0,-70)]; s.shape([(-90,120,1),(-80,50),(70,50),(90,120,1)],'#5c8a94',8); s.shape(H1,'#c88a68',8); s.shape([(-66,20),(-74,-40),(-50,-80),(50,-80),(70,-40),(62,10),(50,-40),(-40,-40)],'#4a3038',8); fc9(s,4,-2,.5,(.3,.2),.5,'flat',0,'#c88a68',nose='#a86a50'); s.shape([(-66,-52),(-60,-92),(0,-108),(60,-92),(66,-52),(0,-64)],'#5c8a94',8)
def dayp(i,n=9,look=0.,r=0.):
    """who's on it, seen from outside"""
    def f(s):
        with s.at(0,4*math.sin(i*.9)*.6): gran(s,-560,-306,.86,1,i,0); girl(s,-216,-306,.92,1,i,gum=.5+.4*math.sin(i*.12)); gent(s,120,-300,.86,1,i,paper=0)
    return f
# ------------------------------------------------------------------ 2
DX=1424+477*.62                                                                 # the middle of the door
def a2():
    """bigger than the door"""
    d=470; T1,FL1=20,56; T2=112; RN=212; HIT=262; SIP=292; PRS=334; CL=352; POPI=384
    def f(i):
        i=ST(i)
        if SIP<=i<PRS+14: # she's seen everything
            j=i-SIP; c=C(960,540); G=np.empty((H,W,3),np.uint8); G[:]=(226,176,112); sp=S((j-6)/8.)*(1-S((j-24)/8.)); pr=S((i-PRS+6)/6.)
            def F(s):
                s.shape(qd((-60,-60),(1980,-60),(1980,150),(-60,120)),'#b8783c',0); s.shape(rr(1180,150,1840,760,60),'#ffcf74',10); s.flat([(1500,150,1),(1600,150,1),(1420,760,1),(1320,760,1)],'#fffaf0',70); s.shape(qd((-60,820),(1980,780),(1980,1160),(-60,1160)),'#7a4a34',10)
                with s.at(760,1160,0,2.5): driverd(s,0,250,1.,1,i,e=(.8-.5*sp,.3-.2*sp),up=blk(i,SIP+34,up=.52),cup=0,m='flat' if sp<.5 else 'tight')
                cx_,cy_=lerp9(1010,880,sp),lerp9(690,470,sp); s.shape([(cx_-74,cy_-90),(cx_+74,cy_-90),(cx_+60,cy_+80),(cx_-60,cy_+80)],'#c84a4a',11); [s.line([(cx_-20+q*36+8*math.sin(i*.2+q),cy_-110),(cx_-34+q*36+10*math.sin(i*.2+q+1),cy_-150),(cx_-16+q*36+8*math.sin(i*.2+q+2),cy_-190)],7,1,1,c='#fffaf0',a=170) for q in(0,1)]; hnd(s,cx_+30,cy_+10,180,'hold',1,'#c88a68',1.5)
                s.ell(1500,930,60,34,'#8a2f2a',9); s.ell(1500,912+14*pr,54,28,'#e8503c',9); hx,hy=lerp9(1130,1350,pr),lerp9(1150,850+16*pr,pr); pr>0 and (hnd(s,hx,hy,14*pr,'point',1,'#c88a68',1.7),limb2(s,(880,1060),(hx,hy),240,1,[120,116,110,104,100],'#5c8a94',11))
            return pic(G,F,vign(.2))
        bang=0; sh=(0,0); FY=1092; c=C(DX-30,gl(i,(0,720),(T1,694),(FL1-14,694),(FL1+4,770),(RN,770),(RN+20,760),(HIT,694)),gl(i,(0,1.60),(FL1-14,1.60),(FL1+4,1.5),(RN,1.5),(HIT,1.60))); L=[]; HY=RY-48                 # the step
        sq=1.; wob=0.; bul=0.; dr=1.; op=1.; bk=None; front=1
        if i<T1: u=i/T1; bk=dict(x=lerp9(1850,DX,E(u)),y=lerp9(FY,FY-18,u),k=.74,v='b',feet=wkf(i,8.)[0],dy=wkf(i,8.)[1])
        elif i<FL1: # clonk
            j=i-T1; hit=[0,.6,1.,.9,.4,.0]; a=math.exp(-j*.14)*math.cos(j*.7); y=lerp9(FY-18,HY-8,pop9(j/8.)) if j<14 else HY-8; bk=dict(x=DX,y=y,k=.70,v='b',r=5*a,feet=((-40,-10*abs(a)),(40,0)),dy=0,hat=(0,-20*abs(a),6*a),ts=30*a,bell=1+.07*a); wob=1.6*a; sh=(6*a,0); 
            if j>=20: u=(j-20)/16.; bk.update(y=lerp9(HY-8,FY,E(u))-hop(u,30),x=DX+50*u,k=lerp9(.70,.74,u),r=-24*math.sin(min(1,u)*3.14)*.4)
        elif i<T2: # thinks
            j=i-FL1; bk=dict(x=DX+50,y=FY,k=.74,v='f',tx=lerp9(-.1,-.55,S((j-14)/6.)),e=(-.6 if j>14 else 0,-.2),up=blk(i,FL1+6,up=.25),br=(3,-8),m='tight' if j<34 else 'smirk',hat=(4,6,5),hr=3*math.sin(j*.1),al=((-50,-150+3*math.sin(j*.5)),'point',-70,-1) if j<40 else None)
        elif i<RN: # sideways
            j=i-T2; u=E(j/26.); st_=wkb(j,10.,24.,20)[0]; a=math.exp(-max(0,j-26)*.13)*math.cos(max(0,j-26)*.8)*(j>=26); 
            if j<56: bk=dict(x=lerp9(DX+50,DX+52,u),y=lerp9(FY,HY-6,u),k=lerp9(.74,.70,u),v='f',tx=-.95,bx=lerp9(1.,.62,u),feet=st_ if j<26 else ((-34,0),(34,0)),e=(-.9,0),up=.1,m='flat' if j<26 else 'grit',r=-4+7*a,hat=(4,6-18*abs(a),5+8*a),br=(6,0),ts=20*a); wob=-1.2*a
            else: u2=(j-56)/14.; bk=dict(x=DX+52+70*E(u2),y=lerp9(HY-6,FY,E(u2))-hop(min(1,u2),40),k=.74,v='f',tx=.2,e=(0,.2),up=.5 if j>78 else 0,m='wob' if j<78 else 'pout',hat=(4,6,-6),hr=-4,br=(0,-6))
        elif i<HIT: # with a run-up
            j=i-RN; u=E(j/20.) if j<24 else 0
            if j<24: bk=dict(x=lerp9(DX+122,DX+40,u),y=lerp9(FY,FY+330,u),k=lerp9(.74,1.35,u),v='f',tx=0,feet=wkf(j,8.)[0],dy=wkf(j,8.)[1],e=(0,-.3),up=.3,lo=.2,br=(-8,14),m='grit',hat=(0,10,0))
            elif j<34: v_=(j-24)/10.; bk=dict(x=DX+40,y=FY+330+26*math.sin(v_*3.14),k=1.35,v='b',feet=((-46,0),(46,0)),dy=24*math.sin(v_*3.14),r=0,hat=(0,10,0))
            else: v_=((j-34)/16.)**1.35; bk=dict(x=lerp9(DX+40,DX,v_),y=lerp9(FY+330,HY-10,v_)-hop(v_,60),k=lerp9(1.35,.70,v_),v='b',feet=wkf(j,5.)[0],dy=0,ts=-20)
        elif i<CL+14: # and that's that
            j=i-HIT; a=math.exp(-j*.12)*math.cos(j*.75); wig=(1 if j>16 and j%26<14 else 0)*math.sin(j*1.3); bk=dict(x=DX+4*wig,y=HY-24,k=.70,v='b',r=4*a+3*wig,feet=((-44,10-26*max(0,wig)),(44,10-26*max(0,-wig))),dy=4,hat=(0,0,0),bell=1+.10*a); wob=3.2*a; sh=(10*a,4*a); sq=1+.03*a
        if i>=CL: # the door does what it's told
            j=i-CL; pr_=min(1.,j/10.); op=1-.72*S(pr_); 
            if i<POPI:
                bk=dict(x=DX+3*math.sin(i*2.6),y=HY-24,k=.70,v='b',r=0,feet=((-40+10*math.sin(i*1.9),6),(40-10*math.sin(i*1.9),6)),dy=4,bell=1-.0*pr_,sqx=1-.52*S((j-4)/18.),sqy=1+.34*S((j-4)/18.)); wob=1.0*math.sin(i*2.2)*pr_; sq=1+.01*math.sin(i*2.)
            else: j2=i-POPI; op=max(0,.28*(1-j2/3.)); bk=None; bul=math.exp(-j2*.08); wob=4*math.sin(j2*.55)*math.exp(-j2*.075); sq=1+.07*math.sin(j2*.8)*math.exp(-j2*.09); sh=(12*math.sin(j2*1.9)*math.exp(-j2*.2),0)
        if i>=POPI: c=C(gl(i,(POPI,DX-30),(POPI+30,1500)),gl(i,(POPI,694),(POPI+30,634)),gl(i,(POPI,1.60),(POPI+30,1.12)))
        c.sh=sh; G=outd(c); c.cut(G,'stopd',1.,0,0,1.)
        off=max(0,i-POPI-44); bx=1424+.30*off*off; 
        BS=lambda s:bus(s,bx,RY,.62,1,i,a=bx/50.,r=wob*.4,sq=sq,door=op,lit=1,night=0,lean=.12*wob+min(.8,off*.05),ppl=dayp(i),cab=lambda s:dcab(s,i))
        def BY(s):
            if not bk: return
            q=dict(bk); x,y,k,v=q.pop('x'),q.pop('y'),q.pop('k'),q.pop('v'); sx_,sy_=q.pop('sqx',1.),q.pop('sqy',1.); front and y>1000 and shw(s,x,y+4,90*k,14*k,90,'#4a2c44')
            with s.at(x,y,0,sx_,sy_): (boyb if v=='b' else boy)(s,0,0,k,1,**q)
        k_=g(lambda G:c.cut(G,'kerbd',1.,0,1000,1.)); 
        def FX(s):
            for t0 in(T1+2,T2+28,HIT): 0<=i-t0<8 and burst(s,DX,HY-250 if t0!=T2+28 else HY-150,150+10*(i-t0),220+20*(i-t0),9,.3,10*(1-(i-t0)/8.),'#fff6dc')
            if i>=POPI: j2=i-POPI; j2<10 and burst(s,DX,HY-190,110+16*j2,190+26*j2,11,.1,12*(1-j2/10.),'#fff6dc'); puffs(s,bx-420,RY+6,(off-4)/40.,1.1,8,'#d8c4c4',170); 
        return pic(G,c.L(lambda s:shw(s,bx,RY+4,470,26,90,'#2a1c38')),c.L(BS,DU),k_,c.L(lambda s:(shw(s,1990,FY-8,44,10,90,'#4a2c44'),stopp(s,1990,FY-8,.86)),DU),c.L(BY,DU),c.L(FX),vign(.18))
    return d,f
SHOTS=[a1,a2]
