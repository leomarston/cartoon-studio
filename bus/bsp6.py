"""THE LONG WAY HOME 1 d: toll"""
from btr import *
from bsp2 import sleepq,inside,SX,PK
from bsp3 import mcab,MO_T,tk9
from bsp4 import horn,bwave,stw,night,capp9
from bsp5 import BX,BK,DOX,DSY,nb
HX0=2205; FT=1740
def stuck(s,i,**q): boy(s,DOX+34,DSY-18,.62,1,**{**dict(tx=.8,r=16,hr=-10,feet=((-50,-46),(8,-52)),e=(.8,-.7),up=blk(i,30,90,150,230,310,390),es=1.12,pr=6.5,m='wob',hat=(4,4,8),br=(10,0),al=((-104,-60),'open',150,-1),ar=((130,-110),'open',-50)),**q})
def busd(s,i,x=BX,y=ROAD,r=0.,idle=1,door=1.,**k): bus(s,x,y,BK,1,i,r=r+.12*math.sin(i*.9)*idle,sq=1+.008*math.sin(i*1.1)*idle,door=door,lit=1,ppl=nb(i),cab=lambda s:mcab(s,i),**k)
def d1():
    d=640; RIS=20; UPP=92; OUT_=128; WLK=160; PAL=214; EX=((250,'t'),(276,'s'),(298,'t'),(316,'s'),(330,'t'),(342,'s'),(352,'t')); SAC=372; CLK=404; OUCH=430; SUCK=470; GRB=524; HIT=560; LFT=584
    TX=2230
    def f(i):
        i=ST(i); kk=0.
        for t,a in((UPP,5),(HIT,12)): kk+=a*math.exp(-max(0,i-t)*.2)*math.cos((i-t)*1.0)*(i>=t)
        rum=(3*math.sin(i*2.7) if RIS<i<UPP else 0)
        c=C(gl(i,(0,1560),(RIS,1600),(UPP,1760),(OUT_,1760),(WLK,1560),(PAL,1830),(CLK-8,1790),(OUCH,1860),(SUCK,2020),(GRB-4,2020),(GRB+20,1560),(d,1520)),gl(i,(0,452),(RIS,440),(UPP,250),(OUT_,260),(WLK,470),(PAL,300),(OUCH,250),(GRB,220),(LFT,380),(d,190)),gl(i,(0,1.16),(RIS,1.1),(UPP,.70),(OUT_,.74),(WLK,1.25),(PAL,.98),(CLK-8,1.04),(OUCH,.98),(SUCK,.92),(GRB-4,.92),(GRB+20,.74),(d,.70)),sh=(kk,rum+kk*.6)); G=bri(c,0)
        rs=pop9((i-RIS)/70.) if i<UPP else 1.; ty=lerp9(1500,70,E((i-RIS)/72.)); who=[w for t,w in EX if i>=t][-1:] or ['']; who=who[0]; lt_=[t for t,w in EX if i>=t][-1:] or [0]; beat=math.exp(-(i-lt_[0])*.25) if who else 0
        # the troll
        fe=dict(e=(-.8,.5),up=.3,br=0,m='flat')
        if i>=UPP: fe=dict(e=(-.8,.6),up=blk(i,UPP+16,OUT_+20,PAL+4,up=.28),br=0,m='flat')
        if i>=WLK: fe['e']=(-.85,.8)
        if who: fe.update(up=blk(i,CLK-20,up=.24),br=6+10*beat*(who=='t'),m='flat' if i<SAC else 'flat')
        if i>=CLK: q=i-CLK; fe=dict(e=(-.85,.8),up=0 if q>8 else .24,br=0,m='flat') if i<OUCH else dict(e=(-.3,.3),up=0,br=-16,m='open',mo_=.5+.4*S((i-OUCH)/8.)+.06*math.sin(i*1.4),es=1.15,pr=.6) if i<SUCK else dict(e=(-.8,.7),up=.35,br=26,m='o',mo_=.1,sn=.6*max(0,math.sin(i*.35)))
        if i>=GRB-6: fe=dict(e=(-.85,.5),up=.30,br=30,m='flat',sn=.5)
        jit=5*math.sin(i*2.6)*(OUCH<=i<SUCK)
        FA=lambda s:trface(s,TX+jit,ty+(0 if i<OUCH else -30*math.exp(-(i-OUCH)*.1)),.62,r=1.2*math.sin(i*.05),i=i,**fe)
        # his hand
        wig=.5*max(0,math.sin((i-UPP)*.4)) if UPP<=i<UPP+40 else 0; psh=34*beat*(who=='t'); 
        def PA(s):
            if i<OUCH: palm(s,HX0-psh+(14*math.exp(-(i-CLK)*.3) if i>=CLK else 0),ROAD-46-psh*.3,.62,1,curl=.07+.02*math.sin(i*.1),tap=-wig,i=i); 
            elif i<GRB: # that finger
                u=E((i-OUCH)/12.); u2=S((i-SUCK+8)/10.); xx,yy=lerp9(HX0,TX-420,u),lerp9(ROAD-46,ROAD-60,u); 
                hx,hy=lerp9(TX-430,TX-120,u2),lerp9(390,470,u2); shk=10*math.sin(i*1.9)*(i<SUCK)
                s.limb([(TX-760,1300),(TX-640,860),(hx-90+shk,hy+210)],[190,170,150],STND,9); O=[(hx-190+shk,hy+90),(hx-60+shk,hy+30),(hx+70+shk,hy+80),(hx+90+shk,hy+210),(hx-20+shk,hy+290),(hx-180+shk,hy+250)]; s.shape(O,STN,8); [s.line([(hx-140+q*62+shk,hy+90),(hx-130+q*62+shk,hy+170)],6,1,1) for q in(0,1,2)]
                tp=(hx+40+shk,hy-150) if u2<.5 else (hx+60,hy-70); finger(s,[(hx+20+shk,hy+110),((hx+30+shk),hy+0),tp],[66,62,54],STNL); 
                if i<SUCK-4: s.ell(tp[0]-4,tp[1]+14,10,10,'#3a2430',5); a=.5+.5*math.sin(i*.9); s.ell(tp[0],tp[1],52+14*a,52+14*a,None,6,c='#e8604a'); [s.line([(tp[0]+math.cos(b)*(74+12*a),tp[1]+math.sin(b)*(74+12*a)),(tp[0]+math.cos(b)*(104+14*a),tp[1]+math.sin(b)*(104+14*a))],8,1,1,c='#e8604a') for b in np.linspace(3.3,6.1,6)]
        # the conductor
        def SK(s):
            if i<OUT_: # comes round, in the doorway
                with s.inside(rr(DOX-49,DSY-300,DOX+500,DSY+300,4)): 
                    with s.at(DOX-36,DSY-140,6,.52): shead(s,{**SQ_,'e':(.8,lerp9(0,-.8,S((i-RIS-20)/20.))),'up':.1,'op':0 if i<UPP-10 else 12,'cap':1,'br':-8},7.)
                return
            if i<WLK: # squeezes past
                u=E((i-OUT_)/22.); x=lerp9(DOX-10,1520,u); y=lerp9(DSY+20,ROAD+6,u)-hop(u,60); stk(s,x,y,.62,1,h=(120,-560),ha=0,feet=((-60,-40*hop(u,1.)),(70,-20*hop(u,1.))),r=-6,sw=20,e=(.7,.2)); return
            if i<PAL-14: # coat, cap, dignity
                j=i-WLK; w=stw(j,12.,60,40)[0] if j>22 else ((-46,0),(50,0)); x=lerp9(1520,1596,S((j-22)/16.)); br_=abs(math.sin(j*.7))*(j<20); stk(s,x,ROAD+6,.62,1,h=(130,-580),e=(.5,.3) if j<20 else (.8,-.5),feet=w,ar=((90,-300+60*br_),'flat',60),sw=14*math.sin(j*.7)*(j<20)); return
            if i<OUCH+0 or i<GRB:
                sac=.2; ar_=None; up_=S((i-PAL+14)/10.); pt=who=='s' or (i>=PAL-14 and not who); rr_9=0
                ar=((150+40*up_,-330-20*beat),'flat',-8) if i<SAC else ((40,-300),'fist',60)
                h=(150,-600-14*beat*(who=='s')); ha=4; e=(.8,-.4); op=0; br_=6+10*beat*(who=='s'); lk=blk(i,PAL+20,300,360,up=.3)
                if who=='t': e=(.8,.3); ar=((130,-300),'flat',10)
                if SAC<=i<CLK-6: u=S((i-SAC)/20.); sac=.2+1.*u+.1*math.sin(i*1.6)*u; h=(130-50*u,-600-90*u); br_=20*u; ha=-14*u; ar=((40,-300),'fist',60)
                if CLK-6<=i<CLK+12: u=S((i-CLK+6)/5.)*(1-S((i-CLK-4)/8.)); h=(lerp9(80,120,u),lerp9(-690,-330,u)); ha=lerp9(-14,58,u); op=26*(i<CLK)*(1); br_=16; sac=.4
                if i>=CLK+12: e=(.8,-.6); br_=4; sac=.1; h=(140,-600); up=.3
                if i>=OUCH: wd=S((i-OUCH)/6.); h=(140-60*wd,-590); ha=-6*wd; e=(.8,-.7); ar=((60,-300),'fist',60); rr_9=-7*wd
                stk(s,1596-14*(who=='t')*beat,ROAD+6,.62,1,h=h,ha=ha,op=op,e=e,up=lk,br=br_,sac=sac,ar=ar,r=rr_9,sw=30*(OUCH<=i<SUCK)*abs(math.sin(i*.8)))
                return
            u=E((i-GRB)/16.); 
            if i<HIT+6: x=lerp9(1596,DOX+100,u); stk(s,x,ROAD+6,.62,-1,h=(150,-560),e=(.6,-.6),feet=stw(i,8.,70,50)[0],r=12,ha=-10,op=14)
        lf=E((i-LFT)/float(d-LFT)); by=ROAD-430*lf-2*0; br9=-5*lf+4*math.sin(i*.35)*lf
        gy=lerp9(-900,ROAD-392,E((i-GRB)/float(HIT-GRB)))-430*lf if i>=GRB else None
        def BUS9(s): shw(s,BX,ROAD+4,470*(1-.4*lf),22*(1-.4*lf),110*(1-.6*lf),'#0a1428'); s.c.save(); s.c.translate(BX,by-240); s.c.rotate(br9); s.c.translate(-BX,-(ROAD-240)); 
        def BB(s):
            BUS9(s)
            if i>=GRB: fist9(s,BX,gy+430*lf+30,.62,i,up=2600,open_=1-S((i-HIT+4)/6.),back=1,front=0)
            busd(s,i,r=(1.6*math.exp(-(i-HIT)*.2)*math.sin((i-HIT)*1.1) if i>=HIT else 0),idle=0 if i>=HIT else 1); 
            if i>=HIT+6: hang=10*math.sin(i*.4); s.limb([(DOX-20,DSY-60),(DOX+10,DSY+30),(DOX+30+hang,DSY+120)],[20,18,18],LEG,6) if 0 else stk(s,DOX+30,DSY+230-40,.62,1,h=(-40,-460),ha=-30,e=(.3,.9),up=0,r=10*math.sin(i*.35),feet=((-46+20*math.sin(i*.5),-10),(50+20*math.sin(i*.5+1),0)),al=((-10,-600),'fist',-90),ar=((60,-610),'fist',-90),br=-10,op=10)
            stuck(s,i,**({} if i<RIS+30 else dict(e=(.8,-.8),up=0 if i<OUT_ else blk(i,170,240,330,up=.0),m='o' if i<OUT_ else 'wob' if i<HIT else 'yell',mo=.5)))
            if i>=GRB: fist9(s,BX,gy+430*lf+30,.62,i,up=2600,open_=1-S((i-HIT+4)/6.),back=0,front=1)
            s.c.restore()
        def FX(s):
            for q in range(10): 
                if RIS<i<UPP+20: t=((i*.02+q*.13)%1); s.shape([(TX-520+q*116+a,ty+260+900*t*t+b,1) for a,b in((-9,-8),(9,-7),(8,9),(-7,8))],'#7a8aa4',5)
            0<=i-CLK<8 and burst(s,FT+20,ROAD-70,40+9*(i-CLK),84+15*(i-CLK),9,.2,9*(1-(i-CLK)/8.),'#fff6dc'); 0<=i-HIT<10 and burst(s,BX,ROAD-400,120+14*(i-HIT),200+22*(i-HIT),11,.2,10*(1-(i-HIT)/10.),'#fff6dc')
            if who and i<SAC: # yes. no. yes. no
                b_=beat; [s.line([(TX-40+(q-1)*40 if who=='t' else 1450+(q-1)*18,(ROAD-330) if who=='t' else ROAD-420),(TX-40+(q-1)*64 if who=='t' else 1450+(q-1)*28,(ROAD-330-60*b_) if who=='t' else ROAD-420-34*b_)],8*b_+1,1,1,c='#fff6dc') for q in range(3)] if 0 else None
        fr=g(lambda G:strip(c,G,'via',1.,0,ROAD-330))
        hd=[c.L(FA,TW),fr]
        L=[c.L(PA,TW) if i<OUCH else None] if i<OUCH else []
        mid=[c.L(BB,MO_T)]; front=[c.L(SK,MO_T)]
        if OUCH<=i<GRB: hd=[c.L(FA,TW),c.L(PA,TW),fr] if i<SUCK-8 else [c.L(FA,TW),c.L(PA,TW),fr]
        return pic(G,*hd,*L,*mid,*front,brif(c,0),c.L(FX),glo(*c.p(BX-60,ROAD-290-430*lf),420*c.z,(255,206,120),.20),vign(.34))
    return d,f
# ------------------------------------------------------------------ a money box
def tumble(s,i,A):
    """everybody, going wherever the bus goes. A: -1..1, which way is down"""
    r_=lambda q,sp_,a:a*math.sin(i*sp_+q*1.7)
    P_=((1,lambda s:(hdl(s,0,0,PK,1,i,lap=0,al=((-130,-150),'open',-120,-1),ar=((130,-150),'open',-60)))),(2,lambda s:snow(s,0,0,PK,1,i,m='o',e=(0,-.5),br=10,es=1.2,hdx=30*A,hdy=-30,hr=26*A,fan=0)),(3,lambda s:bog(s,0,0,PK,1,i,m='yell' if 0 else 'o',e=(0,-.4),br=10,es=1.2)),(4,lambda s:hry(s,0,0,PK,1,i,m='wob',e=(0,-.5),br=10,es=1.2)),(5,lambda s:sheet9(s,0,0,PK,1,i,e=1.3,m=1)),(6,lambda s:gnomes(s,-60,0,1.05,1,i,bob=20*A,e=(0,-.3))))
    for j in range(7): seat(s,SX[j],SY,1.16)
    for j,fn in P_:
        x=SX[j]+A*(170+22*j)+r_(j,.6,30); y=SY-60-abs(A)*70*(j%2)-60*abs(math.sin(i*.45+j)); a=-A*(34+9*(j%3))+r_(j,.7,14)
        with s.at(x,y-100,a): s.c.translate(0,100); fn(s)
def coin9(s,x,y,r=0.,k=1.,c=GLD,h=1.):
    with lwk(s,k),s.at(x,y,r,k): s.ell(0,0,22*h+2,22,c,6); s.ell(0,0,13*h+1,13,GLDL if c==GLD else '#dfe4ec',4)
def d2():
    d=470; IN_=0; OUT2=122; SH=(136,156,176,196); LOOK=214; HEAD=232; EAR=300; RAT=(326,340,352,364); GOLD=388; EYE=404
    TX=1700; PX,PY=820,900; EX_,EY_=TX-250*.62*1.0,0
    def f(i):
        i=ST(i)
        if i<OUT2: # from inside
            A=math.sin(i*.26)*min(1,i/8.); c=C(1180,560,1.12,sh=(26*math.sin(i*.52),18*math.cos(i*.5))); c.rot=-13*A; G=c.bg('skyn',.04,-160,-160,1.6); strip(c,G,'cla',.2,300*A,200,1.2); 
            big=C(1180,560,1.12,sh=c.sh); big.rot=c.rot; c.cut(G,'insn',1.,-600,-260,1.); hd=(1300+420*math.sin(i*.26+.5),420+190*math.sin(i*.41))
            def LO(s): # small change, a sandwich, somebody's head
                for q in range(15): x=1180+700*math.sin(i*.26+q*.9)*(.4+.6*((q*7)%5)/5.)+90*math.cos(q*2.); y=500+330*math.sin(i*.33+q*1.3); (coin9(s,x,y,i*20+q*40,1.2,h=abs(math.cos(i*.3+q))) if q%3 else s.shape([(x+16*math.cos(b+i*.3),y+16*math.sin(b+i*.3),1) for b in(0,1.57,3.14,4.71)],('#f49ab0','#7fc06a','#7fb0d8')[q%5%3],5))
                hhead(s,hd[0],hd[1],1.1,i*17,1,e=(0,0),up=0,m='o',br=10,es=1.2,nohat=1); tric(s,hd[0]+260*math.cos(i*.3),hd[1]-190,-i*13,1.05); s.shape([(1500+300*math.sin(i*.26+1.)+a*math.cos(i*.4)-b*math.sin(i*.4),560+120*math.sin(i*.5)+a*math.sin(i*.4)+b*math.cos(i*.4)) for a,b in((-30,-8),(40,0),(-30,8))],'#ee8a3a',6)
            return pic(G,c.L(lambda s:(poles(s,[3000]),tumble(s,i,A),straps(s,range(200,3400,240),13*A*3.)),AM),c.L(LO,AM),*[glo(*c.p(WX(j)+WW+40,60),620*c.z,(255,210,120),.20) for j in range(0,4)],vign(.34))
        if i>=EYE: # it shines
            j=i-EYE; c=C(960,540); G=im3('skyn')[200:1280,300:2220].copy(); u=S(j/22.); k_=2.2+.35*u
            def F(s):
                s.shape(qd((-40,-40),(1960,-40),(1960,1120),(-40,1120)),STN,0); s.shape([(-40,-40,1),(500,-40,1),(360,500),(420,1120,1),(-40,1120,1)],STND,0); cracks(s,[[(1500,180),(1560,260),(1520,340)],[(260,700),(330,760),(300,850)],[(1650,800),(1600,880)]],10)
                X,Y=960,560; Q=el9(X,Y,430,lerp9(300,420,u)); s.shape(Q,'#fff4b8',0)
                with s.inside(Q): 
                    s.ell(X,Y,250,250,'#c8783a',12); s.ell(X,Y,215,215,'#1c142a',0); bellf(s,X+20,Y-20,lerp9(60,165,pop9(j/20.)),1.,6*math.sin(i*.2),glint=.4*math.sin(i*.15)); boy(s,X-30,Y+175,.52,1,tx=.3,horn=0,m='o',e=(0,0),up=0,es=1.1,br=(10,0),al=((-104,-60),'open',150,-1),ar=((130,-90),'open',-40)) if j>4 else None
                    s.ell(X-150,Y-170,54,44,'#fffaf0',0); up=lerp9(.30,.0,u); s.flat([(0,0,1),(1920,0,1),(1920,Y-420+840*up,1),(0,Y-420+840*up,1)],STN); up>.02 and s.line([(0,Y-420+840*up),(1920,Y-420+840*up)],14,0,0)
                s.shape(Q,None,16); s.shape([(420,110-60*u),(600,20-60*u),(960,-10-60*u),(1320,20-60*u),(1500,120-60*u),(1300,170-60*u),(1100,130-60*u),(900,180-60*u),(700,130-60*u)],MOS,14); sparkle9(s,X+130,Y-150,((j-10)%30)/14.,2.2)
            return pic(G,(F,TW),vign(.4))
        # and from outside
        sh=0; sg=0
        for q,t in enumerate(SH): 
            if t-4<=i<t+14: u=(i-t+4)/18.; sh=math.sin(u*6.283)*(1-u*.3); sg=q
        toe=S((i-EAR)/16.); rt=0
        for t in RAT: 
            if i>=t: rt+=math.exp(-(i-t)*.22)*math.sin((i-t)*1.1)
        bxx=lerp9(880,1270,toe)+0*sh; byy=lerp9(330-760*S((i-LOOK)/14.)*(i<EAR-6),300,toe)+130*sh+0*rt; br9=lerp9(64+10*sh,-74+14*rt,toe); c=C(gl(i,(OUT2,1180),(LOOK,1180),(HEAD,1100),(EAR,1100),(EAR+20,1560),(d,1580)),gl(i,(OUT2,420),(LOOK,440),(HEAD,640),(EAR,640),(EAR+20,200),(d,190)),gl(i,(OUT2,.80),(LOOK,.86),(HEAD,1.30),(EAR,1.30),(EAR+20,1.12),(d,1.16)),sh=(5*sh,9*sh)); G=bri(c,0)
        lk=(-.75,.1+.7*(i>=SH[0])) if i<EAR else (-.95,-.1) if i<GOLD else (-1.,.1); fe=dict(e=lk,up=.28 if i<EAR else .5 if i<GOLD else 0,br=20 if i<LOOK else 0 if i<EAR else -4,m='flat' if i<GOLD else 'o',mo_=.0,es=1. if i<GOLD else 1.18,ear=-3*rt)
        if HEAD+16<=i<HEAD+22: fe['up']=.98
        FA=lambda s:trface(s,TX+230,70+10*sh,.62,r=-3*toe+1.*math.sin(i*.05),i=i,**fe)
        drops=[(SH[0]+4,'c',0),(SH[1]+4,'n',-60),(SH[1]+8,'c',50),(SH[2]+4,'b',20),(SH[2]+7,'c',-90),(SH[3]+3,'h',0)]
        def BB(s):
            hx,hy=bxx,byy
            if i<EAR+8 or 1:
                with s.at(bxx,byy,br9):
                    s.c.translate(-BX,-(ROAD-200)); toe<.5 and fist9(s,BX-40,ROAD-350,.62,i,up=0,r=-br9*0,back=1,front=0) if 0 else None
                    busd(s,i,idle=0); hang=14*math.sin(i*.5+1); 
                    with s.inside(rr(DOX-49,DSY-300,DOX+500,DSY+300,4)): stk(s,DOX-16,DSY+6,.56,1,h=(60+40*sh,-560),e=(.4,.8),up=0,ha=10+20*sh,br=-10,op=12,cap=1,r=6*sh)
                    stuck(s,i,hat=(4,4-14*abs(sh)-8*abs(rt),8+10*sh),r=16+8*sh+6*rt,m='yell' if abs(sh)>.1 or abs(rt)>.2 else 'wob',mo=.5,e=(.2,-.6) if toe<.5 else (.9,-.2),ts=-40*sh)
        def HN(s,back): # thumb and finger at the back axle
            a=math.radians(br9); px,py=(-330,-60); X,Y=bxx+px*.62*math.cos(a)-py*.62*math.sin(a),byy+px*.62*math.sin(a)+py*.62*math.cos(a); fist9(s,X,Y,.62,i,r=lerp9(-26,158,toe) if toe<.02 or toe>.4 else lerp9(-26,158,toe),up=2600,back=back,front=1-back)
        def PL(s):
            pu=S((i-OUT2)/10.) if i<EAR else 1-S((i-EAR-4)/16.); y0=lerp9(1500,PY-0,pu); 
            if pu<=0: return
            palm(s,PX+340,y0,.80,1,curl=.22+.03*math.sin(i*.1),i=i)
            for t,w,dx in drops:
                if i>=t:
                    q=i-t; x=1040+dx+(20 if w=='h' else 0); fl=min(1.,q/12.); yy=lerp9(ROAD-40,y0-76-(30 if w=='h' else 0),fl**1.8)-hop((q-12)/8.,34)-0; 
                    if w=='c': coin9(s,x,yy,q*30 if q<12 else 0,1.1,h=abs(math.cos(q*.7)) if q<20 else 1.)
                    if w=='n': s.shape([(x-30,yy-8),(x+40,yy),(x-30,yy+8)],'#ee8a3a',6)
                    if w=='b': coin9(s,x,yy,0,1.2,'#7fb0d8'); 
                    if w=='h': ok=i>=HEAD+30; hhead(s,x+4,yy+20,.92,(q*30 if q<12 else 12*math.exp(-(q-12)*.1)*math.cos((q-12)*.5)),-1 if 0 else 1,e=(.7,-.8),up=0 if i<HEAD+44 else .1,m='o' if q<22 else 'grit' if not ok else 'grin',br=12,es=1.15,nohat=1)
        L=[c.L(FA,TW)]
        if i<EAR+6: L+=[c.L(PL,TW),c.L(lambda s:HN(s,1),TW),c.L(BB,MO_T),c.L(lambda s:HN(s,0),TW)]
        else: L+=[c.L(lambda s:HN(s,1),TW),c.L(BB,MO_T),c.L(lambda s:HN(s,0),TW)]
        def FX(s):
            for t in RAT: 0<=i-t<8 and [s.line([(1470+q*6,60+q*46),(1540+q*4+3*(i-t),40+q*54)],7*(1-(i-t)/8.)+1,1,1,c='#fff6dc') for q in(-1,0,1)]
            i>=GOLD and sparkle9(s,*spk(bxx,byy,br9),((i-GOLD)%16)/14.,1.3)
        spk=lambda x,y,r_:(x+math.cos(math.radians(r_))*330-math.sin(math.radians(r_))*-190,y+math.sin(math.radians(r_))*330+math.cos(math.radians(r_))*-190)
        fr=g(lambda G:strip(c,G,'via',1.,0,ROAD-330)); 
        return pic(G,L[0],fr if i>=EAR+6 else None,*([fr] if i<EAR+6 else []),brif(c,0) ,*L[1:],c.L(FX),vign(.34))
    return d,f
def sparkle9(s,x,y,t,k=1.): 0<=t<1 and s.flat([(x+math.cos(a)*(64 if q%2==0 else 9)*k*math.sin(t*3.14),y+math.sin(a)*(64 if q%2==0 else 9)*k*math.sin(t*3.14),1) for q,a in enumerate(np.linspace(0,6.283,9)[:-1])],'#fffbe0',255)
# ------------------------------------------------------------------ a ring
def gb(s,x,y,i,k=.62,**q):
    """without his hat"""
    boy(s,x,y,k,1,**{**dict(nohat=1,tx=.4,up=blk(i,40,100,170),es=1.1,e=(.3,.2),m='wob',br=(10,0),feet=((-44,-8+14*math.sin(i*.5)),(40,-8-14*math.sin(i*.5))),dy=-6,al=((-110,-60),'open',150,-1),ar=((112,-60),'open',30)),**q})
def swirl(s,x,y,i,k=1.): [star9(s,x+math.cos(i*.2+q*2.09)*92*k,y+math.sin(i*.2+q*2.09)*22*k,15*k,'#ffe08a',4) for q in range(3)]
def d3():
    d=700; POPF=74; ADM=86; SLD=96; FAC=190; PUT=278; SET=316; PSH=346; INS=404; WLK=424; HAT_=478; UPH=490; LKW=540; ALL=566; DNG=640
    TX=2230
    def f(i):
        i=ST(i)
        if i<ADM: # pull
            u=S(i/20.); st=pop9((i-16)/40.)*(i<POPF); tr=math.sin(i*2.2)*(i>30); X0=DOX+40; pull=190*S((i-14)/50.)*(i<POPF)+ (900*((i-POPF)/12.) if i>=POPF else 0); c=C(1420+.3*pull*(i<POPF),440,1.75,sh=(4*tr,3*tr)); G=c.bg('skyn',.05,-160,-160,1.25); strip(c,G,'cla',.14,700,300,.9)
            fx,fy=X0+110+pull,DSY-262
            def F(s):
                trface(s,2100,300,.62,e=(-.95,.1),up=.2,m='smile',es=1.1,i=i)
            def B(s):
                bus(s,BX,ROAD,BK,1,i,r=-1.5*u+.6*tr,door=1.,lit=1,ppl=nb(i),cab=lambda s:mcab(s,i,m='o'),step=lambda s:stk(s,430,-80,.80,1,h=(120,-520),e=(.8,.2),up=.05,br=-8,op=8,ha=6) )
                if i<POPF: # both hands on the pole
                    px,py=DOX+16,DSY-170; bx_,by_=X0+pull,DSY-14; 
                    fist9(s,fx,fy,.62,i,r=64,up=2400,back=1,front=0,open_=1-S(i/12.)); boy(s,bx_,by_,.62,1,tx=-.35,r=14+8*u,hr=-10,e=(-.8,.1),up=0,es=1.2,m='grit',br=(8,10),hat=(-8-20*st,4-16*st,-10*st),feet=((-10+60*st,-46),(50+70*st,-60+10*tr)),ts=-40,al=((-90,-40),'fist',160) if 0 else ((-96,-100),'fist',180,-1),ar=((-70,-60),'fist',180),bell=1.+.0)
                    for q in(0,1): A=(bx_-30+q*20,by_-116+q*26); n=6; P_=[(lerp9(A[0],px,t),lerp9(A[1],py-26+q*44,t)+10*math.sin(t*3.14)+3*tr*math.sin(t*9)) for t in np.linspace(0,1,n)]; s.limb(P_,[26,20-6*st,17-7*st,17-7*st,20-4*st,26],RED,6,join=1.02); hnd(s,px+4,py-26+q*44,180,'fist',1,WHT,.36)
                    fist9(s,fx,fy,.62,i,r=64,up=2400,back=0,front=1,open_=1-S(i/12.))
                else:
                    j=i-POPF; fist9(s,fx,fy,.62,i,r=64,up=2400,back=1,front=0); gb(s,X0+pull,DSY-14,i,.62,r=40,e=(-.5,.5),m='yell',al=((-150,-130),'open',-150,-1),ar=((-60,-190),'open',-120)); fist9(s,fx,fy,.62,i,r=64,up=2400,back=0,front=1)
                    v=j/12.; 
                    with s.at(DOX+90-60*v,DSY-330-120*math.sin(v*3.14)+140*v*v,-j*34,.62): shako(s,0,0,0,.4,0)
                s.line([(DOX+16,DSY-292),(DOX+16,DSY)],9,0,0); s.line([(DOX+16,DSY-292),(DOX+16,DSY)],4.5,0,0,c='#f0b43a'); 
                if i<POPF: [hnd(s,DOX+20,DSY-196+q*44,180,'fist',1,WHT,.36) for q in(0,1)]
                0<=i-POPF<9 and burst(s,DOX+30,DSY-150,70+12*(i-POPF),130+20*(i-POPF),11,.2,9*(1-(i-POPF)/9.),'#fff6dc')
            return pic(G,(c.L(F)[0],TW),c.L(B,MO_T),vign(.34))
        if i<PUT: # oh, that's nice
            j=i-ADM; wide=i>=FAC; sl=pop9((i-SLD+4)/16.); 
            if not wide:
                c=C(960,540,1.+.0008*j); G=c.bg('skyn',.05,-160,-160,1.25); c.cut(G,'moon',.10,640,40,.86); G=glow(G,*c.p(980,380,.1),900,(210,235,220),.26); strip(c,G,'cla',.14,400,640,1.0); r9=6*math.sin(i*.08); sp9=1.25
                def RG(s): yy=lerp9(-420,16,sl); gb(s,0,yy+50,i,.92,r=-6*sp9+6*math.sin(i*.2)*0,hr=8*math.sin(i*.3),e=(.7*math.cos(i*.35),.7*math.sin(i*.35)),up=.2,m='wob',al=((-120,-20),'open',150,-1),ar=((120,-20),'open',30)); i<SLD+50 and swirl(s,16,yy-230,i,.9)
                H9=lambda s:(hand9(s,940,800,1.15,r9,sp9,RG,i),[sparkle9(s,940+a,800+b,((i+q*9)%36)/14.,1.6) for q,(a,b) in enumerate(((240,-560),(20,-620),(170,-330)))],i<SLD+8 and i>=SLD-2 and fist9(s,1010+0,800-560+260*sl,1.15,i,up=2400,open_=S((i-SLD-2)/5.)) if i<SLD+4 else None)
                return pic(G,(H9,TW),vign(.34))
            c=C(gl(i,(FAC,1980),(PUT,2010)),gl(i,(FAC,160),(PUT,170)),1.02); G=bri(c,0,moon=(900,60,.62)); sw=math.sin((i-FAC)*.11)
            FA=lambda s:trface(s,TX,120,.62,r=3*sw,e=(-.9,-.1+.05*sw),up=blk(i,FAC+26,FAC+60,up=.12),m='smile',br=-10,es=1.08,chk=1,lo=.18,sn=.3,i=i)
            HA=lambda s:hand9(s,1530,330,.60,-10+9*sw,1.2,lambda s:gb(s,0,58,i,.92,up=blk(i,FAC+20,FAC+44,up=.0),e=(.3,.7) if i>FAC+30 else (.6,0),m='flat' if i<FAC+40 else 'sad',br=(6,-10)),i)
            return pic(G,c.L(FA,TW),g(lambda G:strip(c,G,'via',1.,0,ROAD-330)),brif(c,0),c.L(HA,TW),c.L(lambda s:[sparkle9(s,1530+a,330+b,((i+q*11)%34)/14.,1.1) for q,(a,b) in enumerate(((70,-260),(-60,-230),(30,-140)))]),vign(.34))
        if i<INS: # paid
            j=i-PUT; dn=S(j/30.); by=lerp9(ROAD-420,ROAD,dn**1.6); bo=math.exp(-max(0,i-SET+6)*.2)*math.sin(max(0,i-SET+6)*.9)*(i>=SET-6); gx=S((i-SET+4)/14.); go=max(0,i-PSH-8); bx=BX+.42*go*go; c=C(gl(i,(PUT,1500),(PSH,1560),(INS,1900)),gl(i,(PUT,320),(SET,360),(INS,300)),gl(i,(PUT,.80),(INS,.84))); G=bri(c,0,moon=(900,60,.62))
            FA=lambda s:trface(s,TX,90,.62,r=1.5*math.sin(i*.08),e=(-.95,.3) if i<PSH+20 else (.6,-.7),up=.25,m='smile',br=-6,i=i)
            HA=lambda s:hand9(s,2700,360,.60,8+4*math.sin(i*.1),1.2,lambda s:gb(s,0,58,i,.92,e=(-.8,.3),m='yell',mo=.5,al=((-150,-110-30*math.sin(i*.9)),'open',-120,-1),ar=((130,-130+30*math.sin(i*.9)),'open',-60)),i)
            def FS(s,b): 
                if i<SET+14: fist9(s,BX,by-392-560*gx,.62,i,open_=gx,up=2600,back=b,front=1-b)
            def FLK(s): # off you go
                u=S((i-PSH+16)/12.); fk=S((i-PSH)/5.); 
                if 0<u and i<INS-10: X,Y=lerp9(-300,BX-560+130*fk,u)-200*S((i-PSH-14)/12.),ROAD-200; s.limb([(X-900,Y+520),(X-420,Y+160),(X-160,Y+40)],[190,170,150],STND,9); P=[(X-190,Y-20),(X-60,Y-60),(X+40,Y-10),(X+30,Y+110),(X-90,Y+130),(X-200,Y+90)]; s.shape(P,STN,8); finger(s,[(X+0,Y+10),(X+80,Y+4-60*(1-fk)),(X+150,Y+20-70*(1-fk))],[62,58,50],STNL); [s.line([(X-10-q*46,Y+20),(X-16-q*46,Y+90)],6,1,1) for q in range(3)]
            def B9(s):
                shw(s,bx,ROAD+4,470,22,110*dn,'#0a1428'); FS(s,1); busd(s,i,x=bx,y=by-0,r=lerp9(-4,0,dn)+3*bo,a=bx/50.,door=1. if i<PSH-6 else 1-S((i-PSH+6)/8.),lean=min(.8,.05*go),step=lambda s:stk(s,440,-88,.80,1,h=(120,-560) if i<SET+10 else (130,-480),e=(.8,.3) if i<SET+10 else (.6,.9),up=.15,ha=4 if i<SET+10 else 20,ar=None if i<SET+12 else ((190,-420),'flat',-10))); FS(s,0)
            return pic(G,c.L(FA,TW),c.L(HA,TW),g(lambda G:strip(c,G,'via',1.,0,ROAD-330)),c.L(FLK,TW),c.L(B9,MO_T),brif(c,0),c.L(lambda s:(0<=i-SET<16 and [puffs(s,BX+q*BK,ROAD,(i-SET)/16.,1.,7,'#a8b8cc',150) for q in(-430,236)],go>2 and puffs(s,bx-440,ROAD,(go%16)/16.,1.1,6,'#a8b8cc',130))),glo(*c.p(bx-60,by-290),420*c.z,(255,206,120),.20),vign(.34))
        # nobody says anything
        j=i-INS; sp=j*20.; x=lerp9(1500,SX[0]+330,S((i-WLK)/42.)) if i>=WLK else 1500; wk=WLK<=i<WLK+42; ft,dy=stw(i,20.,80,50) if wk else (((-46,0),(50,0)),0); pick=S((i-HAT_)/10.); rise=S((i-UPH)/14.); lkw=S((i-LKW)/10.); al_=i>=ALL; cord=S((i-DNG+12)/8.); 
        c=C(gl(i,(INS,900),(WLK,860),(HAT_,640),(LKW,620),(ALL,980),(ALL+26,1060),(d,980)),gl(i,(INS,600),(HAT_,610),(LKW,560),(ALL+26,590),(d,560)),gl(i,(INS,1.0),(HAT_,1.30),(LKW,1.42),(ALL,1.42),(ALL+18,1.02),(d,1.10))); G=inside(c,i,1.,sp,(('cla',.10,150,.8,.25),('clb',.16,330,1.0,.5)))
        bel=math.exp(-max(0,i-DNG)*.12)*(i>=DNG)
        def HT(s):
            hx0,hy0=SX[0]+14,SY-6
            if pick<1 or rise<=0: s.c.save(); s.c.translate(hx0,hy0-6*pick); s.c.rotate(-6); s.c.scale(PK*.98,PK*.98); shako(s,0,0,0,.4,-10); s.c.restore()
        def SK(s):
            hx,hy=lerp9(lerp9(150,268,pick),206,rise),lerp9(lerp9(-590,-330,pick),-560,rise); q=dict(h=(hx,hy+(14*math.sin(i/10.*6.283) if wk else 0)),ha=lerp9(lerp9(2,34,pick),16,rise),e=(.5,.6),up=blk(i,LKW-14,ALL+10,ALL+34,up=.35),feet=ft,dy=dy,br=-6*rise,sac=0,sw=10*math.sin(i*.3)*wk)
            if wk or i<WLK: q['al']=((-60+70*math.sin(i/20.*6.283)*wk,-300),'fist',90); q['ar']=((50-70*math.sin(i/20.*6.283)*wk,-300),'fist',90)
            hp=(lerp9(300,176,rise),lerp9(-196,-400,rise)); 
            if pick>.4: q['ar']=((hp[0]-20,hp[1]+30),'flat',10); q['al']=((hp[0]-60,hp[1]+44),'flat',10)
            if lkw>.1 and not al_: q.update(ha=lerp9(16,-4,lkw),e=(.9,-.1),h=(lerp9(206,226,lkw),-590))
            if al_: q.update(e=(-.7,.2) if i<ALL+26 else (.5,.7) if i<DNG-18 else (.2,-.9),h=(170,-590),ha=8)
            if cord>0: q.update(h=(lerp9(170,150,cord),lerp9(-590,-650,cord)),ha=lerp9(8,-62,cord),op=22*S((i-DNG+8)/4.)*(i<DNG-2),e=(.4,-.4))
            stk(s,x,FL+34,1.05,-1,**q)
            if pick>.4 and rise>0: 
                with s.at(x-1.05*hp[0],FL+34+1.05*hp[1]+24,-4*rise,PK*.98): shako(s,0,0,0,.4,-10)
                i>=UPH+10 and [s.shape([(x-1.05*(hp[0]+a)+7*math.cos(b),FL+34+1.05*(hp[1]+b0)+7*math.sin(b),1) for b in(.3,1.87,3.44,5.0)],'#f49ab0',4) for a,b0 in((40,-60),(-30,-90))]
        CR=lambda s:(s.line([(-400,196),(4000,196)],7,0,0),s.line([(-400,196),(4000,196)],3.5,0,0,c='#d8392f'),i>=DNG-4 and i<DNG+10 and s.line([(x-300,196),(x-1.05*150-1.05*150,196+26*(1-abs(i-DNG)/12.)),(x+20,196)],4,0,0,c='#d8392f'))
        return pic(G,c.L(lambda s:(night(s,i,look=-1,fear=.2),seat(s,SX[0],SY,1.16),CR(s),straps(s,range(200,3400,240),7*math.sin(i*.11)+10*bel*math.sin(i))),AM),c.L(HT,AM),c.L(SK,AM),c.L(lambda s:bel>.05 and [s.line([(x-320+math.cos(a)*(60+3*(i-DNG)),190+math.sin(a)*(60+3*(i-DNG))),(x-320+math.cos(a)*(104+5*(i-DNG)),190+math.sin(a)*(104+5*(i-DNG)))],9*bel,1,1,c='#fff6dc') for a in np.linspace(.2,6.4,10)]),vign(.36))
    return d,f

SHOTS=[d1,d2,d3]
