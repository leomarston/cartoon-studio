"""THE LONG WAY HOME 1 d: a lullaby, and what comes of it"""
from bsp6 import *
from bsp6 import gb,sparkle9
MR=(860,40,.62)
def hornb(s,x,y,i,k=.92,v=1.,**q):
    """hatless, blowing"""
    j=math.sin(i*2.4)*v; boy(s,x,y,k,1,**{**dict(nohat=1,tx=.55,feet=((-40,0),(40,0)),blow=1,puff=.4+.6*v,bell=1+.15*v+.05*j,br_=2*j,up=.98 if v>.5 else .5,br=(4,-10),r=-4*v,hr=-6*v,al=((-34,-54),'hold',-10,1),ar=((70,-90),'hold',-60,-1)),**q})
def d4():
    d=690; HAH=20; RUB=52; TTH=96; BL1=150; SIL=176; ANS=206; TK2=((250,0),(262,0),(282,1),(294,1),(318,0),(326,0),(334,0),(350,1),(358,1),(366,1)); LUL=392; YWN=560; GONE=616
    TX=2210; HX_,HY_=1610,330
    def f(i):
        i=ST(i)
        ans=(ANS<=i<ANS+30); tt=[t for t,w in TK2 if w and t<=i<t+9]; bb=[t for t,w in TK2 if not w and t<=i<t+9]; lul=LUL<=i<YWN-10; ph=((i-LUL)%48)/48. if lul else 0; pl=(1 if (ph*4)%1<.8 else 0) if lul else 0
        shake=(6*math.sin(i*2.6) if ans else 0)+sum(9*math.exp(-(i-t)*.3)*math.cos((i-t)*1.3) for t in tt)
        if TTH<=i<SIL: # is it real
            j=i-TTH; c=C(960,540,1.,sh=(0 if i<BL1 else 9*math.sin(i*2.9),0 if i<BL1 else 7*math.sin(i*3.7))); G=c.bg('skyn',.05,-160,-160,1.25); c.cut(G,'moon',.10,240,60,.62); strip(c,G,'cla',.14,900,520,1.1); u=S(j/34.); bl=i>=BL1; op=lerp9(.2,1.,S(j/16.))-.35*S((i-BL1+18)/14.)*(not bl)
            def F(s): # a mouth, from quite close
                s.shape([(860,-200,1),(980,-60),(1060,60),(1010,150),(1130,230),(1090,300),(1240,360,1),(2100,360,1),(2100,-200,1)],STN,11); s.shape([(1010,150),(1130,230),(1090,300),(1240,360,1),(2100,420,1),(2100,250),(1500,200)],STNL,0) if 0 else None
                y9=lerp9(420,800,op); s.shape([(1240,340,1),(2100,300,1),(2100,y9+140,1),(1300,y9+80,1),(1200,y9-20)],'#3a2430',0); s.shape([(1500,y9+90),(1700,y9-40),(2100,y9-60,1),(2100,y9+300,1),(1500,y9+300,1)],'#a85a6a',9); s.shape([(1080,1200,1),(1060,y9+120),(1130,y9+10),(1230,y9-10),(1330,y9+60),(1500,y9+100),(2100,y9+130,1),(2100,1200,1)],STN,11)
                for q,x in enumerate((1210,1420,1640)): s.shape([(x,330,1),(x+14,330+190-30*q),(x+70,350+190-30*q),(x+124,330+180-30*q),(x+136,320,1)],'#f4ecd0',10)
                s.shape([(860,-200,1),(980,-60),(1060,60),(1010,150),(1130,230),(1090,300),(1240,360),(1500,350),(2100,330,1),(2100,-200,1)],STN,11); s.ell(1200,190,0,0,STN,0); s.shape([(1000,60),(1060,20),(1120,50),(1090,110),(1020,110)],'#3a2430',9)
            def H9(s):
                X=lerp9(260,1010,u)-(90*S((i-BL1)/8.) if bl else 0); s.limb([(X-900,1250),(X-560,980),(X-250,800),(X-40,720)],[250,230,170,140],STNL,11,end=0) if 0 else finger(s,[(X-760,1240),(X-380,960),(X-60,720),(X+230,470)],[230,204,176,150],STNL); s.line([(X-330,860),(X-280,930),(X-250,1010)],9,1,1); 
                (hornb(s,X-150+0,760,i,1.55,1.,r=10,hr=-4) if bl else gb(s,X-150,760,i,1.55,r=10,e=(.8,-.4),up=0,es=1.2+.1*u,pr=6,m='yell' if j>14 else 'o',mo=.4+.3*abs(math.sin(i*.9)),al=((-150,-100-40*math.sin(i*1.1)),'open',-120,-1),ar=((150,-120+40*math.sin(i*1.1)),'open',-60),feet=((-40,-10*math.sin(i*1.2)),(40,10*math.sin(i*1.2)))))
                bl and bwave(s,X-60,330,i,1.,4,44.,230,1.1)
            return pic(G,(F,TW),(H9,TW),vign(.36))
        z9=gl(i,(0,1.0),(TTH,1.06),(SIL,.98),(LUL,1.0),(YWN,1.12),(GONE,.9),(d,.86)); c=C(gl(i,(0,1950),(SIL,1960),(LUL,1950),(YWN,1980),(GONE,1900),(d,1880)),gl(i,(0,170),(LUL,170),(YWN,160),(GONE,200),(d,260)),z9,sh=(shake*.4,shake)); 
        sway=(math.sin((i-LUL)/48.*3.1416) if lul else 0)*S((i-LUL)/30.); G=bri(c,0,moon=MR); slp=S((i-LUL-40)/120.); yw=S((i-YWN+30)/22.)*(1-S((i-YWN-14)/14.)); fall=E((i-GONE)/float(d-GONE))**1.6
        fe=dict(e=(-.95,.25),up=.2,m='smile',br=-6,lo=.12)
        if i<HAH+20 and i>=HAH: fe.update(m='o',mo_=.25+.1*math.sin(i*.8),e=(-.95,.3))
        if RUB<=i<TTH: fe.update(e=(-.9,.6),m='smile')
        if SIL<=i<ANS: fe.update(e=(-.95,.25),up=0,es=1.15,m='flat',br=-14,pr=.8,lo=0)
        if ans: fe.update(e=(-.1,.95),up=0,es=1.15,m='flat',br=-16,pr=.8,lo=0)
        if ANS+30<=i<LUL: fe.update(e=(-.95,.25),up=.05 if not tt else .5,es=1.06,m='smile' if not tt else 'o',mo_=.1,br=-14 if not tt else -4,chk=1 if i>300 else 0,lo=0)
        if i>=LUL: 
            u_=lerp9(.1,.74,slp)+.10*(math.sin((i-LUL)*.13))*(1-slp); fe.update(e=(-.9*(1-slp)-.1,.4),up=min(.98,u_) if i<YWN-34 else .98,m='smile' if yw<.1 else 'yawn',mo_=.9*yw,br=-8,chk=1,lo=.1)
            if i>=YWN+22: fe.update(up=.98,m='o',mo_=.12+.12*math.sin(i*.16),sn=.4)
        FA=lambda s:trface(s,TX-36*sway-60*fall,110+shake+10*math.sin((i-LUL)*.26)*(lul)+520*fall,.62*(1+.03*yw),r=-4*sway-20*fall-6*yw,ear=2*shake,i=i,**fe)
        rb=0
        def RG(s):
            if i<HAH+22 and i>=HAH: gb(s,0,58,i,.92,e=(.7,-.2),up=0,m='tight',hr=-8,r=-6)
            elif bb or pl: hornb(s,0,58,i,.92,.7 if bb else .55+.2*math.sin(ph*6.28*4),tx=.6)
            elif i<TTH: gb(s,0,58,i,.92,e=(.8,-.1),up=0 if i>=RUB else .1,m='wob')
            elif i<ANS: gb(s,0,58,i,.92,e=(.8,-.2),up=blk(i,SIL+14,up=0),m='tight',es=1.15)
            elif ans: gb(s,0,58,i,.92,e=(.6,.9),up=0,m='o',es=1.2,mo=.6)
            elif i<YWN-10: gb(s,0,58,i,.92,e=(.8,-.2),up=.0,m='smile',br=(8,0))
            elif i<GONE: gb(s,0,58,i,.92,e=(.8,-.2),up=.25,m='smile',br=(4,0))
            else: gb(s,0,58,i,.92,e=(.2,.9) if i>GONE+12 else (.7,0),up=0,m='o' if i<GONE+34 else 'yell',mo=.6,es=1.2,br=(12,0),al=((-150,-100-40*math.sin(i*.9)),'open',-120,-1),ar=((150,-120+40*math.sin(i*.9)),'open',-60))
        hx=HX_+(170 if HAH-6<=i<HAH+24 else 0)*S((i-HAH+8)/8.)*(1-S((i-HAH-20)/8.))-30*sway-160*fall; hy=HY_+20*sway*0+8*math.sin((i-LUL)*.26)*lul+430*fall**1.2; rh=-10+6*math.sin(i*.07)+8*sway-26*fall
        if RUB<=i<TTH: q=(i-RUB); hx=HX_+230+46*math.sin(q*.6); hy=HY_+150; rh=16
        HA=lambda s:hand9(s,hx,hy,.60,rh,1.2,RG,i,curl=.25*fall)
        cloudsuck=[]
        def FX(s):
            for t in bb: q=(i-t)/9.; zz(s,hx+90,hy-330,q*.6+.1,1.5)
            if lul: [zz(s,hx+70,hy-330,((i-LUL-n9*24)%96)/96.,1.7) for n9 in range(4) if i-LUL>=n9*24]
            if ans or tt: bwave(s,TX,560,i,.9,3,40.,430,3.1,'#cfeee0')
            if HAH<=i<HAH+22: puffs(s,hx+210,hy-150,(i-HAH)/22.,1.6,8,'#cfe4ea',130)
            if RUB<=i<TTH: sparkle9(s,hx+20,hy-250,((i-RUB)%16)/14.,1.4)
            if YWN-24<=i<YWN+16: # it takes the weather with it
                for q in range(9): t=((i-YWN+24)/40.*1.3+q*.11)%1; a=q*.7-2.6; r=(1-t)**1.2*900+60; s.flat(el9(TX-60+math.cos(a)*r,430+math.sin(a)*r*.6,70*(1-t)+8,44*(1-t)+6,17),'#cfeadc',int(190*min(1,(1-t)*2)))
            if i>=YWN+30: zz(s,TX+150,300+520*fall,((i-YWN-30)%46)/46.,2.4,'#cfeee0')
        return pic(G,c.L(FA,TW),g(lambda G:strip(c,G,'via',1.,0,ROAD-330)),brif(c,0),c.L(HA,TW),c.L(FX),vign(.34))
    return d,f
# ------------------------------------------------------------------ the shortest way
KB=.36; PTH=[(3400,620),(2600,620),(1960,620),(1760,566),(1500,404),(1200,250),(900,96),(600,-22),(300,-96),(110,-60),(-40,16),(-170,6),(-330,-24),(-470,-34),(-600,-34),(-700,-50),(-770,-150),(-840,-330)]
_pq=curve([(a,b) for a,b in PTH],False,8)[0]; _pl=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(_pq,axis=0),axis=1))]); PLN=float(_pl[-1])
def onp(q): q=max(0.,min(PLN,q)); return float(np.interp(q,_pl,_pq[:,0])),float(np.interp(q,_pl,_pq[:,1]))
def busat(q,wb=666*KB):
    """back wheel at q. gives the middle, and how it's tilted"""
    r_=onp(q-wb*.35); f_=onp(q+wb*.65); return (r_[0]+f_[0])/2,(r_[1]+f_[1])/2,(math.degrees(math.atan2(f_[1]-r_[1],f_[0]-r_[0]))+720)%360-180
def lying(s,i,mo_=.3,sink=0.):
    """all of him, on his back"""
    s.shape([(700,40),(360,-60),(80,-40),(-60,220),(-300,900),(-300,1700,1),(1500,1700,1),(1250,800),(980,320)],STND,11)
    s.limb([(330,40),(620,100),(920,214),(1240,372),(1560,520),(1800,640)],[270,250,236,220,190,150],STN,11,join=1.02); [s.shape([(1790+q*52,560+q*22),(1900+q*60,590+q*14),(1990+q*62,624+q*6),(1960+q*60,650+q*4),(1850+q*52,650+q*6),(1770+q*50,630+q*4)],(STNL,STN,STN)[q],10) for q in(2,1,0)]
    m9=70*mo_; H=[(140,420),(20,190),(-60,60),(-180,14),(-330,-16),(-450,-26+m9*.2),(-490,40+m9),(-560,110+m9),(-620,40),(-640,-24),(-700,-40),(-770,-150),(-840,-326),(-900,-352),(-960,-300),(-990,-120),(-1040,30),(-1120,60),(-1200,-10),(-1340,-6),(-1500,130),(-1590,380),(-1540,720),(-1260,980),(-700,1060),(-100,900)]; s.shape(H,STN,0)
    with s.inside(H): s.shape([(-2000,500),(-1200,420),(-600,470),(300,400),(300,1400,1),(-2000,1400,1)],STND,0); s.shape([(-720,-60),(-780,-170),(-840,-340),(-910,-360),(-880,-160),(-800,-20)],STNL,0); s.shape([(-460,-60),(-490,40+m9),(-560,150+m9),(-640,40),(-640,-60)],'#3a2430',0); cracks(s,[[(-300,300),(-240,350),(-280,420)],[(-1300,200),(-1250,260),(-1300,330)]],8)
    s.shape(H,None,11); s.shape([(-560,40+m9*.4),(-540,-30+m9*.1),(-604,-34),(-618,30)],'#f4ecd0',8) if mo_>.05 else None
    s.line([(-1130,90),(-1090,122),(-1040,106)],12,1,1); s.shape([(-1010,-10),(-1060,-60),(-1160,-90),(-1230,-50),(-1180,-10),(-1090,20)],MOS,10); s.shape([(-880,420),(-1000,380),(-1060,480),(-1010,620),(-900,640),(-850,540)],STNL,11); s.line([(-900,470),(-980,460),(-990,560),(-930,590)],8,1,1); s.ell(-790,-250,26,18,'#3a2430',7)
    bushes(s,[(-1400,20,90),(-1520,110,100),(-1600,240,96),(-1640,390,90),(-1640,540,86)],1.,seed=4); bushes(s,[(1130,240,40),(760,60,46),(430,-60,40)],1.,seed=15)
def ringfall(t):
    """where he is while he falls"""
    return -1980+260*t,-1750+1150*t**1.6
def d5():
    d=900; SPN=24; RID=74; LCH=276; CAT=352; HRN=384; LND=432; STP=486; SNK=520; END=660; PUTD=720; HATT=780
    Q0,Q1=500.,PLN-240*.65-20
    CX_,CY_=-1720,-700; LX_=-2760
    def f(i):
        i=ST(i)
        if i<RID: # about turn
            c=C(gl(i,(0,1200),(RID,900)),440,1.05,sh=(4*math.sin(i*2.7),3*math.sin(i*3.3))); G=bri(c,max(0,(8-i))*20-max(0,i-34)*30.,moon=(1180,60,.62)); u=S((i-SPN)/12.); sx=math.cos(u*3.1416); sx=sx if abs(sx)>.12 else .12*(1 if sx>=0 else -1); hopy=hop((i-SPN)/12.,120); bx=1000-(.9*max(0,i-46)**2)
            def B(s): shw(s,bx,ROAD+4,470*abs(sx),22,110,'#0a1428'); bus(s,bx,ROAD-hopy,BK,1,i,a=-i*.5,r=(-6 if i<SPN else 5*math.sin((i-SPN)*.8)*math.exp(-(i-SPN)*.1)),sx=sx,door=pop9((i-52)/8.) if i>=52 else 0,lit=1,lean=(-1.2*min(1,i/6.) if i<SPN else 1.0*S((i-46)/8.)),ppl=nb(i),cab=lambda s:mcab(s,i,m='grin'),step=lambda s:stk(s,440,-88,.80,1,h=(230,-540),e=(.8,0),br=12,ha=-6,op=10*(i>56),ar=((190,-300),'point',-8),r=8))
            return pic(G,c.L(B,MO_T),brif(c,0),c.L(lambda s:[puffs(s,bx+q*BK,ROAD,((i-SPN-10)%18)/18.,1.2,8,'#a8b8cc',150) for q in(-430,236) if i>=SPN+10]),vign(.34))
        t9=(i-RID)/float(LCH-RID); q=lerp9(Q0,Q1,t9**1.12); air=i>=LCH
        if not air: bx,by,br=busat(q)
        else:
            x0,y0,r0=busat(Q1)
            if i<CAT: u=(i-LCH)/float(CAT-LCH); uu=1-(1-u)**1.8; bx=lerp9(x0,CX_+160,uu); by=lerp9(y0,CY_+190,uu); br=lerp9(r0,8,E(u))
            else: u=min(1.,(i-CAT)/float(LND-CAT)); bx=lerp9(CX_+160,LX_,u); by=lerp9(CY_+190,ROAD,u**2.1 if u<1 else 1.)+0; br=lerp9(8,-10,S(u*1.6)) if i<HRN else lerp9(-10,0,S((i-HRN)/40.))
        lnd=i-LND; bo=math.exp(-max(0,lnd)*.14)*math.cos(max(0,lnd)*.7)*(lnd>=0); 
        if lnd>=0: v=max(0,1-lnd/float(STP-LND)); bx=LX_-430*(1-v**2); by=ROAD-hop((lnd-8)/12.,70)-hop((lnd-22)/9.,26); br=4*bo
        sink=0 if i<LCH-20 else 900*E((i-LCH+20)/300.)
        bump=0 if air else 5*math.sin(i*1.9)
        # camera
        if i<LCH: c=C(bx-150,by-60,gl(i,(RID,.92),(RID+60,.80),(LCH-40,.86),(LCH,.80)),sh=(5*math.sin(i*2.7),4*math.sin(i*3.1)))
        elif i<LND: c=C(lerp9(x0-150,CX_-40,E((i-LCH)/44.)) if i<CAT else lerp9(CX_-40,LX_+60,E((i-CAT)/70.)),lerp9(y0-60,CY_+20,E((i-LCH)/44.)) if i<CAT else lerp9(CY_+20,380,E((i-CAT)/70.)),gl(i,(LCH,.80),(LCH+44,1.12),(CAT+10,1.16),(LND,.95)))
        else: c=C(gl(i,(LND,LX_+60),(STP,LX_-240),(SNK,LX_+150),(END,LX_+330)),gl(i,(LND,380),(SNK,330)),gl(i,(LND,.95),(SNK,.80),(END,.78)),sh=(0,16*bo)) if i<PUTD-30 else C(gl(i,(PUTD-30,LX_-300),(d,LX_-330)),gl(i,(PUTD-30,470),(d,478)),gl(i,(PUTD-30,1.9),(d,2.1)))
        G=c.bg('skyn',.05,-160,-160,1.25); mz=1.5; mcx,mcy=960+(CX_-40-960)*.08,540+(CY_+20-540)*.08; mu=E((i-150)/110.); c.cut(G,'moon',.08,lerp9(680,mcx-380*mz,mu),lerp9(60,mcy-380*mz,mu),lerp9(.62,mz,mu)) if i<LND+0 else c.cut(G,'moon',.08,1100,40,.62); G=glow(G,*c.p(mcx,mcy,.08),900,(210,235,220),.30) if air and i<LND else G
        strip(c,G,'cla',.14,700,250,.9); strip(c,G,'clb',.30,300,520,1.05); strip(c,G,'cla',.42,900,760,1.2)
        vf=g(lambda G:strip(c,G,'via',1.,0,ROAD-330)); L=[]
        if i<SNK-0: 
            LYf=lambda s:(s.c.save(),s.c.translate(0,sink),lying(s,i,.35+.35*math.sin(i*.13)),s.c.restore())
            L=[vf,c.L(LYf,TW)] if i<LND+10 else [c.L(LYf,TW),vf]
        else: # and down he goes
            u=E((i-SNK)/float(END-SNK)); FY9=lerp9(150,1500,u**1.3); L=[c.L(lambda s:trface(s,LX_+760,FY9,.62,r=14+4*math.sin(i*.1),up=.98,m='o',mo_=.14+.12*math.sin(i*.16),sn=.4,i=i),TW),vf]
        # him
        bt=(i-RID-60)/float(CAT-RID-60); BX9,BY9=ringfall(max(0.,bt)); spin=(i-RID)*13.
        k9=.46 if i<CAT else gl(i,(CAT+10,.46),(LND,.34)); caught=i>=CAT
        # the conductor, as long as it takes
        a=math.radians(br); toW=lambda X,Y:(bx-(X*KB)*math.cos(a)-(Y*KB)*math.sin(a),by-(X*KB)*math.sin(a)+(Y*KB)*math.cos(a))
        dx_,dy_=toW(500,-380)
        def ONE(s): # inside the door
            stk(s,430,-88,.80,1,h=(150,-540),e=(.8,-.4),br=12,ha=-10,ar=((180,-300),'fist',0),r=12)
        def NECK(s,HX,HY,ha,op,hold=None): 
            m=((dx_+HX)/2-30,(dy_+HY)/2-40*math.sin(i*.2)); s.limb([(dx_,dy_),lp2((dx_,dy_),m,.5),m,(HX,HY)],[24,19,17,18],PNK,7); s.shape([(dx_-20,dy_-16),(dx_+4,dy_-24),(dx_+22,dy_-6),(dx_+16,dy_+20),(dx_-10,dy_+22),(dx_-24,dy_+4)],WHT,6)
            with s.at(HX,HY,ha,-.42,.42): shead(s,{**SQ_,'e':(.5,.2),'up':.0,'op':op,'cap':0,'br':8,'hold':hold},7.)
        def B(s):
            by>560 and shw(s,bx,ROAD+4,270,14,110,'#0a1428'); bus(s,bx,by+bump*.6,KB,-1,i,a=i*.6 if lnd<0 else 0,r=br+(1.4*math.sin(i*1.7) if not air else 0),sq=1-.16*bo,door=1.,lit=1,lean=.9 if lnd<0 else -.6*bo,ppl=nb(i),cab=lambda s:mcab(s,i,m='grin' if lnd<0 else 'smile'),step=ONE if i<PUTD-30 else None,ic='bridge')
        CTCH=lambda:(CX_,CY_)
        def SF(s):
            if i<LCH+10 or i>=PUTD-30: return
            if not caught:
                u=E((i-LCH-10)/(CAT-LCH-10.)); tx_,ty_=BX9+150*(1-u)+118,BY9-60; HX,HY=lp2((dx_-40,dy_-30),(CX_+150,CY_-30),u); ang=math.degrees(math.atan2(-(BY9-HY),HX-BX9)); NECK(s,HX,HY,max(-40,min(40,-math.degrees(math.atan2(HY-BY9,HX-BX9)))),26*(1-S((i-CAT+4)/4.)))
            else:
                sw=26*math.sin((i-CAT)*.32)*math.exp(-(i-CAT)*.03); HX,HY=dx_-150-20*math.sin(i*.2),dy_-20+(40 if lnd<0 else 60*max(0,bo)); NECK(s,HX,HY,-34,4); 
        def BY(s):
            if i>=PUTD-30: return
            if not caught:
                if bt>0: gb(s,BX9,BY9,i,k9,r=0,e=(0,.6),m='yell',mo=.7,es=1.2) if 0 else None
                if bt>0:
                    with s.at(BX9,BY9,spin): s.c.translate(0,90*k9*2); gb(s,0,0,i,k9*1.25,e=(0,.4),up=0,m='yell',mo=.7,es=1.25,al=((-150,-130-30*math.sin(i)),'open',-120,-1),ar=((150,-130+30*math.sin(i)),'open',-60))
            else:
                sw=26*math.sin((i-CAT)*.32)*math.exp(-(i-CAT)*.03); HX,HY=dx_-150-20*math.sin(i*.2),dy_-20+(40 if lnd<0 else 60*max(0,bo)); tipx,tipy=HX-math.cos(math.radians(34))*100,HY+math.sin(math.radians(34))*100
                with s.at(tipx,tipy,sw+(18 if HRN<=i<LND else 0)): 
                    s.c.translate(66*k9*1.25,150*k9*1.25)
                    if HRN<=i<LND: hornb(s,0,0,i,k9*1.25,1.,tx=.3,e=(0,.8)) 
                    else: gb(s,0,0,i,k9*1.25,e=(.6,-.3),up=blk(i,CAT+14,STP+10,STP+30,up=0),m='o' if i<CAT+20 else 'wob' if i<STP+20 else 'smile',es=1.15)
        def FX(s):
            if i<LCH: [puffs(s,*toW(-430,0),((i+q*7)%15)/15.,.8,6,'#a8c0b4',140,q+1,1.) for q in range(2)]
            0<=i-CAT<10 and burst(s,CX_+40,CY_-40,60+12*(i-CAT),110+20*(i-CAT),11,.2,10*(1-(i-CAT)/10.),'#fff6dc')
            if HRN<=i<LND: bwave(s,dx_-230,dy_+130,i,.9,4,40.,60,3.1)
            if lnd>=0: [puffs(s,LX_-220+q*300,ROAD,lnd/26.,2.2,10,'#a8b8cc',170,q+2) for q in(0,1)]
            if i>=SNK: [zz(s,LX_+860,lerp9(150,1500,E((i-SNK)/float(END-SNK))**1.3)-60,((i-SNK+q*24)%48)/48.,2.4,'#cfeee0') for q in(0,1)]
            if 0<=lnd-30<50: u=(lnd-30)/50.; x=bx+300+300*u; s.ell(x,ROAD-16-abs(math.sin(u*9))*40*(1-u),16,16 if u<.9 else 6,CHR,5)
        BMM=None if i>=LND else beam([c.p(*toW(716,-200)),c.p(*toW(2100,-200)),c.p(*toW(2100,60)),c.p(*toW(716,-160))],a=.34)
        # back on the ground, between the two of them
        ends=[]
        if i>=PUTD-30:
            j=i-PUTD+30; X0=bx-477*KB-90; low=S((j-6)/16.); lf=S((j-44)/12.); hg=S((i-HATT)/10.); 
            def TWO(s):
                shw(s,X0-10,ROAD+8,54,8,110,'#0a1428'); gb(s,X0-10,ROAD+6-60*(1-low),i,.36,tx=.75,e=(.7,-.6),up=blk(i,PUTD+30,PUTD+70,HATT+30,up=.0),m='flat' if hg<.6 else 'smile',es=1.1,al=((-90,-6),'open',95),ar=((90,-6),'open',85),feet=((-40,0),(40,0)),dy=0,nohat=0 if hg>=1 else 1,hat=(0,8-10*math.exp(-max(0,i-HATT-10)*.2)*0,0))
                xs=bx-477*KB+128; shw(s,xs,ROAD+8,60,8,110,'#0a1428'); q=dict(h=(lerp9(190,200,lf),lerp9(-430,-560,lf)),ha=lerp9(34,18,lf),e=(.6,.6),up=blk(i,PUTD+18,PUTD+54,HATT+44,up=.32),br=0,sac=0,cap=1)
                if i>=PUTD+8 and hg<1: u=S((i-PUTD-8)/14.); hx,hy=lerp9(lerp9(60,170,u),332,hg),lerp9(lerp9(-300,-420,u),-306,hg); q['ar']=((hx-20,hy+20),'flat',10); 
                if hg>=1 and i<HATT+26: q['ar']=((300,-330),'flat',30)
                if i>=HATT+34: q.update(e=(-.6,.1),ha=8,h=(150,-590),ar=((100,-560),'fist',-60) if i<HATT+70 else None,op=6*abs(math.sin(i*.9))*(i<HATT+66))
                stk(s,xs,ROAD+8,.40,-1,**q)
                if i>=PUTD+8 and hg<1: 
                    with s.at(xs-.40*hx,ROAD+8+.40*hy,4,.36): shako(s,0,0,0,.4,-8)
            ends=[c.L(TWO,MO_T)]
        ly=[c.L(B,MO_T),BMM,c.L(BY,MO_T),c.L(SF,MO_T)] if not caught else [c.L(B,MO_T),BMM,c.L(BY,MO_T),c.L(SF,MO_T)]
        wall=brif(c,0,wall=i<PUTD-30)
        if i<LND-6 and i>=RID+40 and by<500: return pic(G,*L,wall,*ly,c.L(FX),vign(.34))
        return pic(G,*L,*ly,*ends,wall,c.L(FX),vign(.34))
    return d,f
SHOTS=[d4,d5]
