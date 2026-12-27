"""THE LONG WAY HOME 1 c: off"""
from btr import *
from bsp1 import dcab
from bsp2 import sleepq
from bsp3 import mcab,MO_T
from bsp4 import horn,bwave,stw
BX=1000; BK=.62; DOX=BX+477*BK; DSY=ROAD-92*BK                                   # door: middle, sill
def nb(i,skip=0,look=0.):
    """the same people, through the windows"""
    def f(s):
        hdl(s,-380,-270,.9,1,i,lap=0); hhead(s,-346,-388,.80,4*math.sin(i*.2)); snow(s,-216,-300,.9,1,i,fan=0); bog(s,-44,-300,.9,1,i,bag=0); hry(s,128,-250,.72,1,i); sheet9(s,300,-300,.86,1,i)
    return f
def drip9(s,x,y,t,k=1.): 0<=t<1 and s.ell(x,y+900*t*t*k,9*k*(1-.6*t),9*k*(1-.6*t),'#e8604a',4)
def c3():
    d=690; OPN=70; CUTB=84; VOID=140; BACK=206; T1=236; S1=266; T2=300; RUNB=336; RUN=366; HIT=392; KS=(424,440,456); GIV=478
    def f(i):
        i=ST(i); sp=i*24.
        if VOID<=i<BACK: # mind the gap
            j=i-VOID; c=C(960,540+.6*j,1.); G=im3('skyn')[300:1380,400:2320].copy(); G[:]=(22,52,84); 
            G2=np.ascontiguousarray(G); 
            for q in range(3): z=1.0-.26*q; 
            strip(C(960,540,1.),G2,'cla',1.,sp*.05,430,1.); strip(C(960,540,1.),G2,'clb',1.,sp*.09+500,700,1.2)
            def F(s): # looking down a pier
                X0=960; 
                for q in range(-1,3): 
                    xx=X0+(q-.5)*1100-(sp*1.1)%1100; s.shape([(xx-150,-20,1),(xx+150,-20,1),(960+(xx-960)*.30+34,760,1),(960+(xx-960)*.30-34,760,1)],'#6a7f9e',8); s.shape([(xx+40,-20,1),(xx+150,-20,1),(960+(xx-960)*.30+34,760,1),(960+(xx-960)*.30+10,760,1)],'#4a6284',0); [s.line([(960+(xx-960)*(1-.7*u)-(150-116*u),-20+780*u),(960+(xx-960)*(1-.7*u)+(150-116*u),-20+780*u)],4,0,0,c='#3f5676') for u in(.12,.23,.33,.42,.50,.57,.63,.69,.74,.79,.83,.87)]
                s.shape(qd((-40,-60),(1960,-60),(1960,70),(-40,70)),'#8a9cb8',10)
                for sg in(-1,1): x=960+sg*150; s.shape([(x-70,-30),(x-74,90),(x-50,190),(x+50,190),(x+74,90),(x+70,-30)],BLKH,11); s.line([(x-34,150),(x+20,164)],7,1,1,c='#8a7a9c')
            def M9(s):
                u=(j-10)/44.; 
                if 0<=u<1: p=1-(1-u)**2.2; X,Y=lerp9(1180,1010,p),lerp9(170,720,p); k_=(1-p)**1.3; s.ell(X,Y,26*k_+2,26*k_+2,'#e8604a',7*k_+1); s.ell(X-8*k_,Y-8*k_,7*k_,7*k_,WHT,0)
                if u>=1: t=(j-54)/8.; 0<=t<1 and s.ell(1010,722,5*(1-t)+1,5*(1-t)+1,WHT,0)
            return pic(G2,(F,TW),g(lambda G:strip(C(960,540,1.),G,'clb',1.,sp*.14,690,.8)),M9,vign(.5))
        kk=0.; bnk=0.
        c=C(gl(i,(0,1100),(CUTB-14,1240),(CUTB,1290)),gl(i,(0,700),(CUTB-14,470),(CUTB,440)),gl(i,(0,.56),(20,.56),(CUTB-6,1.9))) if i<CUTB else C(1300,446,1.95) if i<BACK else C(gl(i,(BACK,1300),(S1,1300),(RUNB,1240),(RUNB+20,1080),(HIT-6,1130),(HIT+10,1300)),gl(i,(BACK,446),(RUNB+20,440),(d,440)),gl(i,(BACK,1.95),(RUNB,1.7),(RUNB+20,1.30),(HIT-6,1.36),(HIT+10,1.85),(d,2.0)))
        for t,a in((T1,7),(T2,7),(HIT,16),*((q,5) for q in KS)):
            if i>=t: kk+=a*math.exp(-(i-t)*.22)*math.cos((i-t)*1.0)
        c.sh=(kk*.8,kk*.4); G=bri(c,sp)
        op=pop9((i-OPN)/10.) if i>=OPN else 0; bnk=kk*.10; wn=math.sin(i*.7)
        def IN(s): # in the bus's numbers. what one sees in the doorway
            DX_,SL=477,-92
            if i<OPN: return
            if i<BACK: # held out by the collar
                j=i-CUTB; stk(s,440,SL+4,.80,1,h=(118,-560),ha=8,e=(.8,.7),up=.35,ar=((112,-300),'fist',20),sw=20*wn)
            elif i<S1:
                j=i-BACK; x9=lerp9(380,470,((j)/(T1-BACK))**2) if i<T1 else 470-26*math.exp(-(i-T1)*.2)*math.cos((i-T1)*.9); hit=math.exp(-max(0,i-T1)*.2)*(i>=T1); boy(s,x9,SL,.78,1,tx=.5,feet=wkb(j,8.)[0] if i<T1 else ((-34,0),(34,0)),e=(.4,.6),up=0,m='grit' if i>=T1 else 'wob',hat=(0,2-22*hit,8*hit),ts=-26*wn*.4,br=(10,0),r=4+8*hit,al=((-96,-40),'open',100),ar=((110,-60-30*hit),'open',-40,-1)); s.shape([(420+10*hit,-640),(560,-640),(560,-600),(430,-560)],CT,0) if 0 else None
            elif i<RUNB:
                j=i-S1; x9=lerp9(520,486,S(j/10.)); hit=math.exp(-max(0,i-T2)*.18)*math.cos((i-T2)*.9)*(i>=T2); ps=S((i-T2+16)/10.); boy(s,x9+10*hit,SL,.78,1,tx=-.9,bx=.62,feet=((-30,0),(30,0)),e=(.9,.3),up=0,m='grit',hat=(0,2-16*abs(hit),-6*hit),br=(8,8),r=-6*ps+5*hit,al=((-80,-30),'fist',100),ar=((70,-20),'fist',80,-1)); 
                if ps>.1: X=x9-66+6*hit; s.limb([(300,SL-300),(350,SL-240),(X-40,SL-190)],[22,20,20],LEG,8); s.shape([(X-62,SL-232),(X-20,SL-250),(X+8,SL-210),(X+4,SL-150),(X-22,SL-138),(X-56,SL-168)],BLKH,8)
        def RN(s): # up and down the bus, seen through its windows
            if RUNB<=i<HIT:
                if i<RUN: u=E((i-RUNB)/(RUN-RUNB-6.)); x=lerp9(380,-600,u); f_=-1
                else: u=((i-RUN)/float(HIT-RUN))**1.5; x=lerp9(-600,440,u); f_=1
                w=stw(i-RUNB,9.,80,60)[0]; 
                if f_>0: stk(s,x-150,-70,.80,1,h=(170,-500),ha=6,e=(.8,.2),br=12,up=.2,r=14,feet=w,ar=((190,-380),'flat',-8)); boy(s,x+40,-160,.80,1,tx=.6,e=(.5,-.4),es=1.2,up=0,m='yell',mo=.8,br=(12,0),hat=(-10,-20,-14),ts=-40,al=((-140,-130),'open',-120,-1),ar=((140,-130),'open',-60),horn=1)
                else: stk(s,x,-70,.80,-1,h=(150,-560),e=(.6,.2),up=.4,feet=w); boy(s,x+150,-160,.80,-1,tx=.5,e=(.4,.2),up=.2,m='flat',hat=(0,2,4))
        def PP(s): nb(i)(s); RN(s)
        def BS(s): bus(s,BX,ROAD,BK,1,i,a=sp/50.,r=bnk+.35*math.sin(i*.9),sq=1+.03*math.exp(-max(0,i-HIT)*.15)*math.sin(max(0,i-HIT)*.9)*(i>=HIT),door=op,lit=1,lean=.25+.5*math.exp(-max(0,i-HIT)*.12)*math.sin(max(0,i-HIT)*.7)*(i>=HIT),ppl=PP,cab=lambda s:mcab(s,i),step=IN)
        def OUT9(s): # in front of the door frame
            if CUTB-10<=i<VOID: # he can see everything from here
                j=i-CUTB; bo=4*math.sin(i*.2); boy(s,DOX+72,DSY+46+bo,.50,1,tx=.2,feet=((-34,-10+16*math.sin(i*.7)),(34,-10-16*math.sin(i*.7))),dy=-14,e=(.1,.8) if i>CUTB+8 else (0,0),up=0,es=1.1,m='wob' if i<CUTB+34 else 'grit',hat=(0,0,-4),ts=-34+10*wn,br=(12,0),al=((-110,-150),'open',-110,-1),ar=((110,-150),'open',-70),r=3*math.sin(i*.2)); hnd(s,DOX+30,DSY-100+bo,10,'fist',1,'#5a5f7a',.42)
            if i>=HIT: # like a cork
                a=math.exp(-(i-HIT)*.12)*math.cos((i-HIT)*.8); kq=max([math.exp(-(i-t)*.25)*(i>=t) for t in KS]); X,Y=DOX+34+4*a+7*kq,DSY-18; sad=i>=GIV
                boy(s,X,Y,.62,1,tx=.55,r=16+6*a+5*kq,hr=-10-4*a,feet=((-50,-46),(8,-52)),dy=0,e=(.6,.3) if i<GIV+16 else (.2,.7),up=blk(i,GIV+30,GIV+60,GIV+120,up=.05 if i<GIV else .25),es=1.08,m='grit' if i<GIV else 'smile' if i>GIV+20 else 'flat',hat=(4,4-14*kq,8),ts=-30+10*wn,bell=1+.10*a+.08*kq,br_=4*a+4*kq,br=(8,-4) if i<GIV else (2,0),al=((-104,-60),'open',150,-1),ar=((120,-90),'open',-30))
                [s.line([(DOX-46+q*6,DSY-190+q*70),(DOX-20+q*6,DSY-178+q*70)],5,1,1) for q in range(2)]
                for q in range(4): s.line([(DOX+math.cos(b)*(74+6*kq),DSY-140+math.sin(b)*(150+6*kq)),(DOX+math.cos(b)*(92+8*kq),DSY-140+math.sin(b)*(172+8*kq))],5,1,1,c='#fff6dc') if False else None
                # the foot
                if i<GIV-4: p_=max([S((i-t+7)/5.)*(1-S((i-t-3)/5.)) for t in KS]); hx,hy=lerp9(DOX-34,DOX-8,p_),DSY-260*.62-10; s.limb([(DOX-52,DSY-90),(DOX-66+10*p_,hy-10),(hx-14,hy+10)],[15,13,13],LEG,6); s.shape([(hx-26,hy-14),(hx-2,hy-28),(hx+18,hy-6),(hx+16,hy+30),(hx-2,hy+36),(hx-20,hy+16)],BLKH,6)
                else: # he gives up
                    u=S((i-GIV)/16.); with_=0; s.c.save(); s.c.clipPath(path(curve(rr(DOX-49,DSY-300,DOX+500,DSY+300,4),True)[0]),skia.ClipOp.kIntersect,True); 
                    hx,hy=DOX-36,DSY-lerp9(250,34,u)+3*math.sin(i*.25); 
                    with s.at(hx,hy,lerp9(10,56,u)+2*math.sin(i*.25),.52): shead(s,{**SQ_,'e':(.2,.8),'up':.62,'op':6+6*max(0,math.sin(i*.25)),'cap':1},7.)
                    s.c.restore()
        def FX(s):
            for t,x_ in((T1,DOX),(T2,DOX),(HIT,DOX+40),*((q,DOX-6) for q in KS)): 0<=i-t<8 and burst(s,x_,DSY-150,60+9*(i-t),104+14*(i-t),9,.2,7*(1-(i-t)/8.),'#fff6dc')
            for q in KS: zz(s,DOX+90,DSY-250,(i-q)/26.,.7)
        BM=beam([c.p(BX+440,ROAD-125),c.p(BX+1700,ROAD-60),c.p(BX+1700,ROAD+90),c.p(BX+440,ROAD-105)],a=.40)
        return pic(G,c.L(lambda s:shw(s,BX,ROAD+4,470,22,110,'#0a1428'),TW),c.L(BS,MO_T),BM,c.L(OUT9,MO_T),brif(c,sp),c.L(FX),glo(*c.p(BX-60,ROAD-290),420*c.z,(255,206,120),.22),vign(.34))
    return d,f
# ------------------------------------------------------------------ somebody's hand
def roadv(c,i,sp,near=0.,W_=None):
    """what's coming. near 0..1"""
    G=c.bg('beyond',.10,-140,-150,1.) ; G=np.ascontiguousarray(cv2.convertScaleAbs(G,alpha=.86)); strip(C(960,540,1.),G,'clb',1.,300,470,1.0)
    def F(s):
        VX_,VY_=960,430
        s.shape([(VX_-16,VY_,1),(VX_+16,VY_,1),(1960,1130,1),(-40,1130,1)],'#6a7c9c',8); 
        for q in range(12): 
            u=((q+(sp/420.)%1)/12.)**2.4; y=VY_+700*u; w=16+984*u; h=y; 
            s.shape([(VX_-w*.03,y,1),(VX_+w*.03,y,1),(VX_+w*.036,y+44*u+2,1),(VX_-w*.036,y+44*u+2,1)],'#c8d4e0',0) if q%2 else None
        for sg in(-1,1):
            s.shape([(VX_+sg*16,VY_-4,1),(VX_+sg*17,VY_-16,1),(VX_+sg*1010,640,1),(VX_+sg*1010,760,1)],'#a8b8cc',7); s.shape([(VX_+sg*16,VY_+1,1),(VX_+sg*1010,1080,1),(VX_+sg*1010,1160,1),(VX_+sg*16,VY_+4,1)],'#7f90ac',7)
            for q in range(14): u=((q+(sp/420.)%1)/14.)**2.4; X=VX_+sg*(16+984*u); y0,y1=VY_-6+330*u-0,VY_+660*u; s.line([(X,y0),(X,y1)],3+44*u,0,0,c='#8a9cb8') if u>.001 else None
    return G,F
def c4():
    d=400; SEE=30; POV=52; PNT=100; BLW=136; CAB=172; SKD=206; STPD=286
    def f(i):
        i=ST(i); sp=i*24.
        if POV<=i<PNT: # it isn't a hill
            j=i-POV; u=j/float(PNT-POV); c=C(960,540); G,F=roadv(c,i,sp*1.0); k=lerp9(.09,.30,u**1.5); y=430+700*lerp9(.05,.24,u**1.5)
            def H9(s): shw(s,960,y+60*k/.2*.4,900*k,60*k,90,'#0a1428'); palm(s,960+60*k,y-30*k,k*1.35,1,curl=.10+.05*math.sin(i*.2),i=i)
            return pic(G,(F,TW),(H9,TW),vign(.4))
        if CAB<=i<SKD: # both feet
            j=i-CAB; c=C(960,540); G=im3('skyn')[300:1380,400:2320].copy(); st=S((i-CAB-14)/5.)
            def F(s):
                with s.at(960+6*math.sin(i*2.4),1500+30*st,-3*st,2.5): busf(s,0,0,1.,i,drv=lambda s:drvm(s,m='flat' if i<CAB+8 else 'o',mo_=.6+.8*st,tx=.0,e=(0,-.4*st),sn=1 if i<CAB+10 else 0,br=14*st,capr=0,a=10*st),beam=1)
                if i<CAB+16: [s.line([(1500+q*70+8*math.sin(i+q),200),(1520+q*70+8*math.sin(i+q),420)],12,1,1,c='#fff0c0',a=150) for q in range(3)]
            return pic(G,(F,MO_T),vign(.42))
        if i<CAB: 
            c=C(gl(i,(0,1300),(PNT,1330),(BLW,1330),(CAB,1310)),gl(i,(0,430),(CAB,440)),gl(i,(0,2.5),(SEE,2.7),(PNT,2.3),(BLW,2.0),(CAB,1.8))); v=S((i-BLW)/4.) if i>=BLW else 0; c.sh=(8*math.sin(i*2.9)*v,6*math.sin(i*3.7)*v); G=bri(c,sp); see=S((i-SEE)/6.); pt=S((i-PNT)/6.)*(1-S((i-BLW+16)/6.)); pf=S((i-BLW+14)/12.)
            q=dict(tx=lerp9(.4,.85,see),e=(lerp9(.1,.95,see),lerp9(.6,-.1,see)),up=lerp9(.3,0,see) if i>=4 else .3,es=1.+.18*see,pr=8-2*see,m='smile' if i<SEE else 'o' if i<PNT else 'yell' if pt>.3 else 'tight',mo=.5+.3*abs(math.sin(i*.8)),br=(2+10*see,0),ar=((130+30*math.sin(i*1.1)*pt,-120),'point',-6) if pt>.2 else ((120,-90),'open',-30),al=((-104,-60),'open',150,-1))
            if pf>.3: q.update(blow=1,puff=pf,m='tight',al=((-34,-54),'hold',-10,1),ar=((70,-90),'hold',-60,-1),up=0 if v<.5 else .98,bell=1-.05*pf+.24*v+.05*math.sin(i*2.4)*v,es=1.1)
            def BS(s): bus(s,BX,ROAD,BK,1,i,a=sp/50.,r=.35*math.sin(i*.9)+1.2*v*math.sin(i*2.2),door=1.,lit=1,lean=.25,ppl=nb(i),cab=lambda s:mcab(s,i),step=None)
            def O_(s): 
                boy(s,DOX+34,DSY-18,.62,1,r=16+3*v*math.sin(i*2.4),hr=-10,feet=((-50,-46),(8,-52)),hat=(4,4-20*v,8),ts=-30+10*math.sin(i*.7),**q)
                with s.inside(rr(DOX-49,DSY-300,DOX+500,DSY+300,4)):
                    pull=pt*math.sin(i*1.1)
                    with s.at(DOX-36+5*pull,DSY-34+3*math.sin(i*.25),56+3*pull,.52): shead(s,{**SQ_,'e':(.2,.8) if v<.3 else (0,-.5),'up':.62 if v<.3 else 0,'op':6 if v<.3 else 24,'cap':1,'br':-10*v},7.)
            return pic(G,c.L(BS,MO_T),c.L(O_,MO_T),brif(c,sp),c.L(lambda s:v>.05 and bwave(s,DOX+90,DSY-260,i,v,4,40.,90,.9)),glo(*c.p(BX-60,ROAD-290),420*c.z,(255,206,120),.22),vign(.34))
        # wheels first, then everything else
        u=min(1.,(i-SKD)/float(STPD-SKD)); s0_=SKD*24.; SPT=24*(STPD-SKD)*.46; sp=s0_+SPT*(1-(1-u)**2.2)*1.; v=(1-u)**1.2; aft=i-STPD; rec=math.exp(-max(0,aft)*.12)*math.cos(max(0,aft)*.5) if aft>=0 else 0
        HX0=2205; hx=HX0+ (s0_+SPT-sp); c=C(gl(i,(SKD,1080),(STPD,1480),(d,1560)),gl(i,(SKD,470),(d,452)),gl(i,(SKD,1.0),(STPD,1.05),(d,1.16)),sh=(7*math.sin(i*2.9)*v,5*math.sin(i*3.9)*v)); G=bri(c,sp); tp=(aft>40)*max(0,math.sin((aft-40)*.42))*(aft<88)
        def BS(s): shw(s,BX,ROAD+4,470,22,110,'#0a1428'); bus(s,BX,ROAD-(16*max(0,-rec) if 0 else 0),BK,1,i,a=s0_/50.,r=3.4*min(1,u*5)*(aft<0)+(3.4*rec if aft>=0 else 0),sq=1-.03*v,door=1.,lit=1,lean=-1.5*min(1,u*5)*(1. if aft<0 else rec),ppl=nb(i),cab=lambda s:mcab(s,i,m='o' if aft<30 else 'smile',mo_=1.))
        def O_(s): 
            sw=26*min(1,u*5)*(1. if aft<0 else rec); see=aft>10
            boy(s,DOX+34,DSY-18,.62,1,r=16+sw*.5,hr=-10+sw*.4,feet=((-50,-46),(8,-52)),tx=.8,e=(.9,-.1) if aft<30 else (.8,-.7 if aft>70 else .1),up=0 if aft<0 else blk(i,STPD+22,STPD+60,up=0),es=1.16,pr=6.5,m='yell' if aft<4 else 'o' if aft<30 else 'wob',mo=.7,hat=(4+.4*sw,4-.6*abs(sw),8+.5*sw),ts=50*min(1,u*5)*(aft<0)+30*rec*(aft>=0),br=(12,0),al=((-104,-60),'open',150,-1),ar=((130,-110),'open',-50))
            with s.inside(rr(DOX-49,DSY-300,DOX+500,DSY+300,4)): 
                with s.at(DOX-36+.6*sw,DSY-50-90*S((aft-14)/12.),56-sw*1.2-50*S((aft-14)/12.),.52): shead(s,{**SQ_,'e':(.8,.0),'up':.1,'op':18 if aft<14 else 0,'cap':1,'br':-8},7.)
        def FX(s):
            for X in(-430,236): 
                if aft<0: r=random.Random(i+X); [s.line([(BX+X*BK,ROAD-4),(BX+X*BK+r.uniform(60,220)*v+20,ROAD-r.uniform(4,80)*v)],5,0,1,c=r.choice(('#ffe08a','#ffb04a','#fff6dc'))) for _ in range(7)]; puffs(s,BX+X*BK-40-60*((i*.13)%1),ROAD,(i*.13)%1,.9,6,'#a8b8cc',120,3,.8)
        BM=beam([c.p(BX+440,ROAD-125),c.p(BX+1500,ROAD-60),c.p(BX+1500,ROAD+90),c.p(BX+440,ROAD-105)],a=.36)
        PL=lambda s:palm(s,hx,ROAD-46,.62,1,curl=.06+.03*math.sin(i*.1)+.0*tp,tap=-.9*tp,i=i)
        return pic(G,c.L(PL,TW),c.L(BS,MO_T),BM,c.L(O_,MO_T),brif(c,sp),c.L(FX),glo(*c.p(BX-60,ROAD-290),420*c.z,(255,206,120),.22),vign(.34))
    return d,f
SHOTS=[c3,c4]
