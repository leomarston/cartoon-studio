"""THE LONG WAY HOME 1 a,b: the end of the road, and the night shift"""
from bsb import *
from bsp1 import RY,stopp,dcab
from bsp2 import inside,folk,SX,PK,sleepq,sleeper
from bus_bg import RPATH
FY=1092; KP=g
def molw(i,per=16.): w=math.sin(i/per*6.283); return dict(feet=((-42+14*w,-16*max(0,w)),(42+14*w,-16*max(0,-w))),r=3.4*w,hr=-3*w)
# ------------------------------------------------------------------ midnight
def a5():
    d=700; STP=64; OUTT=96; OFFL=150; CUT2=262; LFT=296; HEAD=330; UPO=372; PAT=430; GO=470; BNK=516; HAT=530; DOOR=616; LGT=640
    BX=1500; SLX=1010; LMX=1330; BD=BX+477*.62
    def f(i):
        i=ST(i)
        c=C(gl(i,(0,1430),(CUT2,1450)),gl(i,(0,640),(CUT2,630)),gl(i,(0,.98),(CUT2,1.06))) if i<CUT2 else C(gl(i,(CUT2,1030),(PAT+20,1060),(BNK,1240),(DOOR,1600),(d,1500)),gl(i,(CUT2,850),(PAT+20,840),(DOOR,700),(LGT,650)),gl(i,(CUT2,1.75),(PAT+20,1.6),(BNK,1.42),(DOOR,1.2),(LGT,1.05)))
        bel=i-190; sh=0
        G=c.bg('skyn',.05,-160,-160,1.25); c.cut(G,'moon',.08,980,40,.34); G=glow(G,*c.p(1110,170,.08),420,(200,230,220),.32); c.cut(G,'term',1.,0,0,1.)
        lit=i<OFFL or i>=LGT+4 or i in(LGT,LGT+1); u=min(1.,i/float(STP)); bx=lerp9(-600,BX,1-(1-u)**2.2); op=pop9((i-OUTT+14)/12.)*(1-S((i-OFFL-2)/10.)) if i<OFFL+20 else pop9((i-DOOR+30)/12.)*(1-S((i-LGT+6)/8.)) if i>=DOOR-30 else 0
        idle=1. if (i<OFFL-6 or i>=LGT+20) else 0; st_=i-STP; kick=math.exp(-max(0,i-LGT-20)*.1)*(i>=LGT+20)
        fl=[1.,.35,1.,1.][(i//5)%4] if i%97<20 else 1.                       # a lamp that's seen better days
        def BS(s): shw(s,bx,RY+4,470,26,110,'#0a1428'); bus(s,bx,RY-3*abs(math.sin(i*1.2))*kick*4,.62,1,i,a=bx/50.,r=(-2.6*math.sin(max(0,st_)*.55)*math.exp(-max(0,st_)*.13) if st_>=0 else 1.4*(u>.55))+1.6*math.sin(i*.9)*kick,sq=1+.012*math.sin(i*1.1)*idle+.05*math.sin(i*.8)*kick,door=min(1.,op),lit=lit,lean=(.6*(1-u) if u<1 else 0),cab=(lambda s:dcab(s,i)) if i<OUTT-6 else (lambda s:mcab(s,i)) if i>=LGT-4 else None,ppl=lambda s:boy(s,-560,-250,.66,1,**sleepq((i%44)/44.)))
        def DR(s): # home
            j=i-OUTT; 
            if j<0 or i>CUT2: return
            wk=S((j-18)/8.) if j<60 else 1.; x=BD-20 if j<62 else BD-20-(j-62)*9.; y=lerp9(RY-60,FY-6,E(j/16.)); w=math.sin(j/9.*3.14); shw(s,x,y+4,70,11,110,'#0a1428'); driverd(s,x,y-(6*abs(w) if j>=62 else 0),.80,1 if j<62 else -1,i,e=(-.4 if 30<j<56 else .2,.1),up=.5,cup=1,r=(3*w if j>=62 else 0),m='flat')
        lx,ly=c.p(LMX+214*.95,1080-640*.95); LL=[glo(lx,ly+10,300*c.z,(255,226,150),.62*fl),beam([(lx,ly),(lx+4,ly+700*c.z),(lx+190*c.z,ly+640*c.z),(lx-190*c.z,ly+640*c.z)],(255,226,150),.26*fl,40)]
        LL[1]=g(lambda G:glow(G,lx,ly+560*c.z,330*c.z,(255,226,150),.30*fl))
        # a paving stone with manners
        j=i-LFT; tr=2.5*math.sin(i*2.1)*(LFT-20<=i<LFT); hh=0
        def SL(s,x,y,r=0.): s.shape([(x-96,y-14,1),(x+96,y-14,1),(x+104,y+16,1),(x-104,y+16,1)],'#7488a8',8); s.shape([(x-104,y+16,1),(x+104,y+16,1),(x+104,y+30,1),(x-104,y+30,1)],'#42507a',7)
        def MO(s):
            y0=FY+8
            if LFT-20<=i<PAT: s.shape([(SLX-92,y0-10,1),(SLX+92,y0-10,1),(SLX+100,y0+18,1),(SLX-100,y0+18,1)],'#0c1226',8)
            if i<LFT-20: return
            if i<UPO: # out he comes
                a=S(j/12.)*60 if i<HEAD else 60+46*S((i-HEAD)/10.) ; 
                if i>=LFT:
                    with s.inside(qd((SLX-400,-400),(SLX+400,-400),(SLX+400,y0+2),(SLX-400,y0+2))): sn=max(0,math.sin(i*1.1)) if i>=HEAD+8 else 0; mol(s,SLX,y0+214-a*.9-30*S((i-HEAD-10)/14.),.86,1,m='flat',tx=.35*math.sin(max(0,i-HEAD)*.13),sn=sn,al=((-84,-250-a*.3),-90,1.) if i<UPO else None,ar=((84,-250-a*.3),-90,1.) if i<UPO else None,cap=1,capr=3*math.sin(i*.3),up=1. if i<HEAD else 0)
                SL(s,SLX+(3*tr),y0-4-(a*1.55+(i>=LFT)*34+(26 if i>=HEAD else 0) if i>=LFT else 0),0)
            elif i<PAT: # out, and a shake
                q=i-UPO; h=hop(q/16.,90) if q<16 else 0; sk=(q>=22 and q<44); x=lerp9(SLX,SLX+150,min(1,q/16.)); y=lerp9(y0+60,FY,min(1,q/12.)); rr__=9*math.sin(q*1.9)*sk; shw(s,x,FY+4,110,15,120,'#0a1428'); mol(s,x,y-h,.86,-1 if q>=44 else 1,m='smile' if q>40 else 'tight',tx=.4 if q>=44 else 0,r=rr__,hr=-rr__*1.6,capr=rr__,sq=1-.1*math.exp(-max(0,q-16)*.3)*math.cos(max(0,q-16)*.8)*(q>=16),al=((-120,-190),-80,1.) if q<18 else None,ar=((120,-190),-80,1.) if q<18 else None,up=1. if sk else 0); 
                SL(s,lerp9(SLX-150,SLX,S((q-46)/8.)),y0-4+(8 if q<46 else 0)-(14*math.sin(S((q-46)/8.)*3.14)))
                sk and [s.shape(el9(x+math.cos(b)*(120+9*(q-22)),y-150+math.sin(b)*(110+6*(q-22))+1.2*(q-22)**1.4*.3,9,8,9),'#5a4a4a',4) for b in np.linspace(.2+q*.05,6.4+q*.05,11)]
            elif i<GO: # thank you
                q=i-PAT; pt=max(0,math.sin(q*.62)); x=SLX+150; shw(s,x,FY+4,110,15,120,'#0a1428'); SL(s,SLX,y0-4,0); mol(s,x,FY,.86,-1,m='smile',tx=.7,r=8+4*pt,hr=6,al=None,ar=((176,-40+34*pt),80,1.)) 
            elif i<DOOR:
                q=i-GO; w=molw(q,14.); 
                if i<BNK: x=lerp9(SLX+150,LMX-128*.86-6,min(1,q/(BNK-GO-2.))); mol(s,x,FY,.86,1,m='flat',tx=.55,sn=max(0,math.sin(i*.9)),**w,al=((-60,-190),-20,1.),ar=((150,-150+10*math.sin(q*.4)),0,1.))
                elif i<HAT+34: 
                    b_=i-BNK; a=math.exp(-b_*.16)*math.cos(b_*.8); x=LMX-128*.86-14-16*max(0,a); hatu=S((i-HAT)/7.)*(1-S((i-HAT-20)/7.)); mol(s,x,FY,.86,1,m='o' if b_<12 else 'smile',mo_=.7,tx=.6,r=-9*max(0,a),hr=(-14*max(0,a) if b_<12 else 10*hatu),sq=1-.05*a,cap=1 if hatu<.1 else 0,ar=((110,-300),-80,1.) if hatu>.1 else ((150,-120),0,1.),al=None); hatu>.1 and capp(s,x+.86*90,FY-.86*(430+30*hatu),16*hatu,.86)
                else: q=i-HAT-34; x=lerp9(LMX-124,BD-30,min(1.,q/40.)); y=lerp9(FY,FY-10,1) if i<DOOR-8 else lerp9(FY-10,RY-56,E((i-DOOR+8)/8.)); mol(s,x,y,.80,1,m='smile',tx=.55,sn=max(0,math.sin(i*.9)),**molw(q,12.),al=((-60,-190),-20,1.),ar=((150,-150+10*math.sin(q*.4)),0,1.))
        k_=g(lambda G:c.cut(G,'kerbn',1.,0,1000,1.)); lampf=spri(c,'lampp',LMX,1080,.95,0,60,750)
        shk=6*math.exp(-max(0,i-BNK)*.2)*math.sin(i*1.8)*(i>=BNK)
        lampf=spri(c,'lampp',LMX,1080,.95,shk*.4,60,750)
        bs=[c.L(lambda s:(0<=i-BNK<8 and burst(s,LMX-20,FY-190,40+8*(i-BNK),90+12*(i-BNK),8,0,8,'#fff6dc'),0<=i-LFT<20 and puffs(s,SLX,FY,(i-LFT)/20.,.7,7,'#8a98b8',140)))]
        BM=beam([c.p(bx+440,RY-125),c.p(bx+1700,RY-90),c.p(bx+1700,RY+110),c.p(bx+440,RY-105)],a=.42) if (i<OFFL or i>=LGT+14) else None
        INN=glo(*c.p(bx-60,RY-290),420*c.z,(255,206,120),.26) if lit else None
        layers=[c.L(BS,MO_T),INN,BM,k_,c.L(lambda s:(shw(s,2160,FY-8,44,10,110,'#0a1428'),stopp(s,2160,FY-8,.86)),NT)]
        beh=c.L(MO,NT) 
        return pic(G,*layers,*((beh,lampf) if i<DOOR-8 else (lampf,beh)),*LL,c.L(DR,NT),*bs,vign(.34))
    return d,f
MO_T=tin_((.80,.88,1.))
def capp(s,x,y,r,k):
    with lwk(s,k),s.at(x,y,r,k):
        K=[(-84,8),(-96,-34),(-40,-66),(40,-66),(96,-34),(84,8),(0,-8)]; s.shape(K,CT,0)
        with s.inside(K): s.shape([(-120,-12),(0,-28),(120,-12),(120,30,1),(-120,30,1)],GLD,0)
        s.shape(K,None,8); s.shape([(-80,4),(0,-12),(80,4),(60,24),(0,14),(-60,24)],BLKH,7); s.shape([(-15,-56),(15,-56),(18,-34),(0,-22),(-18,-34)],GLDL,5.5)
def mcab(s,i,**h):
    with s.at(606,-330,0,.62): mhead(s,8.,**{**dict(tx=.5,m='smile'),**h})
# ------------------------------------------------------------------ what's in the luggage net
def paper9(s,x,y,t,k=1.):
    """a newspaper that's asleep"""
    b=math.sin(t*6.283); O=[(-206,-158-10*b,1),(-70,-250-14*b),(70,-268-14*b,1),(150,-210-10*b),(222,-128,1),(196,-20),(204,66,1),(110,84),(24,122,1),(-80,92),(-190,96,1),(-184,-30)]; 
    with lwk(s,k),s.at(x,y,0,k):
        s.shape(O,'#f0e8d2',8)
        with s.inside(O): s.shape([(60,-300,1),(260,-300,1),(260,160,1),(20,160,1),(50,-80)],'#cfc2b0',0); [s.line([(-170+q*8,-120+q*30),(-20,-150+q*32-6*b),(40,-130+q*32)],4,0,0,c='#8a8490') for q in range(7)]; s.shape(qd((-140,-60),(-40,-84),(-36,10),(-136,30)),'#b8b0b0',5)
        s.line([(70,-262-14*b),(46,-80),(24,118)],6,0,0); [s.line([(76,-200+q*30),(196,-150+q*32)],4,0,0,c='#8a8490') for q in range(7)]; s.line([(-180,-140-8*b),(-60,-216-12*b),(40,-222-12*b)],15,0,0,c='#4a4450'); s.shape(O,None,8)
def b1():
    d=520; ON=14; EYE=62; L1,L2,ROT=84,106,128; CR1,CR2=164,184; CAPF=200; WAT=226; GLN=300; CUT=352; ROLL0=372
    X0,Y0=1060,152
    def f(i):
        i=ST(i)
        if i>=CUT: # over the windscreen
            j=i-ROLL0; n=len(ROLL); 
            if j<0: pos=float(n-1); 
            else: u=min(1.,j/84.); pos=(n-1)*(1-E(u)**1.0)
            shk=0 if j<0 or j>86 else 1; bb=math.exp(-max(0,j-84)*.2)*math.cos(max(0,j-84)*.8)*(j>=84); a=int(math.floor(pos))%n; fr=pos-math.floor(pos)
            c=C(960,gl(i,(CUT,-60),(ROLL0+90,-60),(d,190)),gl(i,(CUT,2.1),(ROLL0+92,2.1),(d,1.25))); G=c.bg('skyn',.04,-160,-160,1.25); c.cut(G,'woodn',.3,-200,-120,1.05)
            def F(s):
                with s.at(960+2*math.sin(i*2.3)*shk,1000): busf(s,0,0,1.6,i,drv=lambda s:drvm(s,m='smile',tx=.10*math.sin(i*.07),e=(.3*math.sin(i*.07),0),sn=max(0,math.sin(i*.5))*.6),ic=ROLL[(a+1)%n] if 0<j<84 else ROLL[0] if j>=84 else 'house',ic2=ROLL[a],roll=(1-fr) if 0<j<84 else .06*bb,beam=1)
            return pic(G,c.L(F,MO_T),*[glo(*c.p(960+sg*206*1.6,1000-216*1.6),300*c.z,(255,240,180),.45) for sg in(-1,1)],vign(.36))
        on=1. if i>=30 or i in range(ON,ON+3) or i in range(ON+8,ON+12) else 0.
        c=C(gl(i,(0,900),(EYE,980),(L1,1060),(WAT,1120),(GLN,900),(CUT,860)),gl(i,(0,560),(EYE-10,420),(EYE+10,400),(L1,560),(d,600)),gl(i,(0,1.02),(EYE,1.5),(L1,1.08),(WAT,1.12),(GLN,1.04))); G=inside(c,i,1.,0,(('woodn',.3,-160,1.05,0),),0)
        pp=((i-10)%44)/44.; rd=S((i-L2)/18.); fold=1-S((i-L1)/10.)
        def ST_(s):
            # folded up, he takes up no more room than an umbrella
            if i<L1-2:
                ey_=0 if i<EYE else S((i-EYE)/6.); lk=.7*math.sin((i-EYE-8)*.16) if i>EYE+8 else 0
                with s.at(X0,Y0-18+1.5*math.sin(i*.1)):
                    s.shape([(-360,-26),(-200,-52),(120,-56),(230,-36),(236,20),(120,34),(-200,30),(-370,14)],CT,8); s.shape([(-360,-26),(-330,-34),(-326,18),(-370,14)],GLD,6); [s.line([(-300+q*62,-40),(-290+q*62,24)],5,1,1,c='#24244e') for q in range(7)]; s.line([(-340,2),(-480,-6),(-520,0)],22,0,0); s.line([(-340,2),(-480,-6),(-520,0)],13,0,0,c=LEG); s.shape([(-516,-14),(-560,-30),(-586,-20),(-572,0),(-588,16),(-520,14)],BLKH,7)
                    s.shape([(180,-52),(214,-70),(236,-40),(262,-30),(240,0),(258,30),(214,34),(190,40)],WHT,7)
                    with s.at(286,-6,6): shead(s,{**SQ_,'e':(.4+lk,.2),'up':1.-.6*ey_,'cap':0,'op':0},8.)
                return
            fL=((-46,0),(50,0)); 
            # and then one leg after the other
            g1=min(1.,(i-L1)/8.); g2=max(0.,min(1.,(i-L2)/8.)); bx,by=X0+40,FL+34; dy=lerp9(-560,0,S((i-ROT)/12.)) if i<ROT+12 else 10*math.exp(-(i-ROT-12)*.2)*math.cos((i-ROT-12)*.8); r=lerp9(86,0,S((i-ROT)/16.)) if i<ROT+16 else 0
            if i<ROT+2:
                with s.at(X0,Y0-18):
                    for q,g_ in enumerate((g1,g2)):
                        if g_>0: x9=-40+q*110; yb=(FL+34-Y0+18)*g_; s.line([(x9,10),(x9+16*(1-g_),yb*.5),(x9,yb-14)],24,0,0); s.line([(x9,10),(x9+16*(1-g_),yb*.5),(x9,yb-14)],15,0,0,c=LEG); s.ell(x9+8*(1-g_),yb*.5,16,16,LEG,7); s.shape([(x9-24,yb-30),(x9-28,yb+2),(x9+44,yb+5),(x9+86,yb+1),(x9+70,yb-16),(x9+22,yb-36)],BLKH,8); s.shape([(x9-24,yb-34),(x9-22,yb-14),(x9+24,yb-18),(x9+20,yb-40)],WHT,6.5)
                    s.shape([(-360,-26),(-200,-52),(120,-56),(230,-36),(236,20),(120,34),(-200,30),(-370,14)],CT,8); [s.line([(-300+q*62,-40),(-290+q*62,24)],5,1,1,c='#24244e') for q in range(7)]; s.shape([(180,-52),(214,-70),(236,-40),(262,-30),(240,0),(258,30),(214,34),(190,40)],WHT,7)
                    with s.at(286,-6,6+6*math.sin(i*.5)): shead(s,{**SQ_,'e':(.4,.7),'up':.3,'cap':0,'op':0},8.)
                return
            c1,c2=[math.exp(-(i-t)*.35)*(i>=t) for t in(CR1,CR2)]; ha=-30*(CR1-8<=i<CR1)+34*(CR1<=i<CR2-8)*1.+(-34)*(CR2-8<=i<CR2+8)
            ha=gl(i,(ROT+20,0),(CR1-8,0),(CR1,38),(CR1+8,38),(CR2-4,0),(CR2+2,-40),(CR2+10,-40),(CAPF,0)); wt=S((i-WAT)/10.)*(1-S((i-GLN+6)/8.)); gln=S((i-GLN)/10.); q=dict(h=(lerp9(110,140,wt),-600-40*(abs(ha)>20)+60*wt),ha=ha+26*wt+(6 if gln else 0),r=r,dy=dy,cap=1 if i>=CAPF else 0,e=(.6,.9) if wt>.3 else (.5,.2),up=.3,sw=10*math.sin(i*.12),br=0)
            if CAPF-10<=i<WAT-4: q['al']=((104+4*math.sin(i),-668),'flat',-90,-1)
            if wt>.05: q['ar']=((lerp9(60,200,wt),lerp9(-300,-420,wt)),'flat',-10); 
            fl_=1; 
            if gln>.0: fl_=-1 if i>=GLN+4 else 1; q.update(ha=16,h=(170,-540),e=(.4,.8),up=.25,br=-8 if i<GLN+34 else 10,ar=None)
            stk(s,bx,by,1.08,fl_,**q)
            if wt>.3: X,Y=bx+1.08*(200+70),by-1.08*432; s.line([(bx+30,by-1.08*330),(X-60,Y+80),(X,Y)],5,0,0,c='#f0b43a'); s.ell(X,Y-6,34,34,GLDL,7); s.ell(X,Y-6,25,25,WHT,5); s.line([(X,Y-6),(X,Y-26)],5,0,0); s.line([(X,Y-6),(X,Y-22)],6,0,0)
        L=[c.L(lambda s:(folk(s,i,{}),straps(s,range(200,3400,240),1.5*math.sin(i*.07))),AM),c.L(lambda s:(boy(s,SX[0]+18,SY+4,PK*.98,1,**sleepq(pp)),paper9(s,SX[0]+20,SY-120,pp,1.12)),AM),c.L(ST_,AM),c.L(lambda s:([burst(s,X0+40+110*1.08,FL+34-600*1.08,70+8*(i-t),110+12*(i-t),7,.4,8*(1-(i-t)/7.),'#fff6dc') for t in(CR1,CR2) if 0<=i-t<7],[puffs(s,X0+x_,FL+38,(i-t)/16.,.7,6,'#c8a88a',150) for t,x_ in((L1+8,-40),(L2+8,70)) if i>=t]))]
        dk=tintg((1,1,1)) if on else tintg((.34,.42,.72))
        LG=[glo(*c.p(WX(j)+WW+40,60),620*c.z,(255,210,120),.22) for j in range(0,4)] if on else []
        return pic(G,*L,dk,*LG,vign(.32))
    return d,f
# ------------------------------------------------------------------ it doesn't end there at all
def b2():
    d=330; HNK=56; OPN=74; GO=128
    def f(i):
        i=ST(i); op=pop9((i-OPN)/26.) if i>=OPN else 0.; sh=[pop9((i-OPN-q*5)/22.) if i>=OPN+q*5 else 0. for q in range(6)]
        u=max(0.,(i-GO)/float(d-GO)); y=lerp9(1232,684,1-(1-u)**1.9); rx=np.interp(-y,[-q[1] for q in RPATH],[q[0] for q in RPATH]); rw=np.interp(-y,[-q[1] for q in RPATH],[q[2] for q in RPATH]); k=rw/250.*.90 if y<1120 else lerp9(1.02,rw/250.*.90,E((1232-y)/112.)); 
        c=C(gl(i,(0,1100),(GO,1100),(d,1180)),gl(i,(0,700),(GO,700),(d,610)),gl(i,(0,1.),(GO,1.),(d,1.22))); G=im3('beyond').copy(); G=c.bg('beyond',1.); 
        G=glow(G,*c.p(1330,430),560*c.z,(255,240,190),.30*(.4+.6*op))
        idle=math.sin(i*1.1)*(i<GO+20)
        def FN(s): # the end of the road, officially
            for sg in(-1,1):
                a=op; 
                with s.at(1100+sg*560,1010,sg*86*a): 
                    for yy in(-150,-70): s.shape(qd((sg*-560,yy-20),(20*sg,yy-24),(20*sg,yy+16),(sg*-560,yy+20)),'#cfd4e0',8); [s.shape(qd((sg*(-520+q*120),yy-20),(sg*(-470+q*120),yy-21),(sg*(-500+q*120),yy+19),(sg*(-550+q*120),yy+20)),'#d8392f',0) for q in range(5)]; [s.shape(qd((sg*-560,yy-20),(20*sg,yy-24),(20*sg,yy+16),(sg*-560,yy+20)),None,8)]
                s.shape(rr(1100+sg*560-26,790,1100+sg*560+26,1040,8),'#8a98b8',8)
            with s.at(1100,1010,-88*op): s.line([(0,0),(0,-560)],26,0,0); s.line([(0,0),(0,-560)],15,0,0,c='#8a98b8'); s.ell(0,-640,96,96,'#d8392f',9); s.shape(rr(-64,-660,64,-620,4),WHT,0)
        TR=[]
        for q,(x,sc) in enumerate(((880,1.),(1320,1.05),(620,1.16),(1590,1.12),(1110,.92),(360,1.2))):
            sg=-1 if x<1100 else 1; a=sh[q]; hopy=abs(math.sin(a*9.42))*46*(0<a<1); TR.append(spri(c,'firn',x+sg*(560+80*q)*a,1000+40*(sc-1)*5-hopy,sc,6*math.sin(a*9.42)*(0<a<1),210,880))
        TR=[TR[4],TR[0],TR[1],TR[2],TR[3],TR[5]]
        bl_=beam([c.p(rx-60*k,y-200*k),c.p(rx-60*k,y-200*k-900)],a=0) if 0 else None
        HL=g(lambda G:glow(G,*c.p(rx,y-330*k),560*k*c.z+60,(255,232,160),.34)) 
        def B(s): shw(s,rx,y+4,330*k,40*k,120,'#0a1428'); busr(s,rx,y-3*abs(idle),k,i,r=.5*idle+(3*math.sin(u*9)*(u>0)*(1-u)),sq=1+.012*idle,who=lambda s:boy(s,20,196,.86,1,**{**sleepq((i%44)/44.),'tx':.2}),brk=i<GO)
        def FX(s): 
            if HNK<=i<HNK+14 or HNK+18<=i<HNK+30: [s.line([(1100+math.cos(a)*(420+6*(i%14)),900+math.sin(a)*(300+4*(i%14))),(1100+math.cos(a)*(500+9*(i%14)),900+math.sin(a)*(370+6*(i%14)))],9,1,1,c='#fff6dc') for a in np.linspace(3.5,5.9,7)]
            i>=GO and puffs(s,1100,1230,(i-GO)/34.,2.6,11,'#7a8aa8',150)
        return pic(G,*TR[:3],c.L(FN,NT),*TR[3:],HL,c.L(B,MO_T),c.L(FX),vign(.34))
    return d,f
# ------------------------------------------------------------------ who else is up at this hour
def tk9(s,x,y,r=0.,k=1.,c='#f4e6c0',hole=0,w='moon'):
    with lwk(s,k),s.at(x,y,r,k):
        s.shape(qd((-46,-26),(46,-26),(46,26),(-46,26)),c,7); s.line([(22,-26),(22,26)],4,0,0); icon(s,-12,0,.5,w,'#5a4a5a'); hole and s.ell(34,0,7,7,'#2a2434',4)
def b3():
    P1,P2,P3,P4=0,112,222,372; d=506; C1,C2=62,P2+58; C3,C4_=P3+50,P3+116; C5=P4+66
    K=1.06; BXX=360; DXX=BXX+477*K
    def f(i):
        i=ST(i); n=0 if i<P2 else 1 if i<P3 else 2 if i<P4 else 3; j=i-(P1,P2,P3,P4)[n]; bgk=('bogp','peakp','gravp','bogp')[n]
        TN=(tin_((.80,1.,.86)),tin_((.90,.90,1.)),tin_((.90,.88,1.)),tin_((.72,.84,.96)))[n]
        cl=((C1,),(C2,),(C3,C4_),(C5,))[n]; hit=max([math.exp(-(i-t)*.3)*(i>=t) for t in cl]); c=C(960+4*math.sin(i*2.)*hit,560,1.+.03*hit+.0004*j)
        if n==3: G=c.bg('skyn',.05,-160,-160,1.25); c.cut(G,'moon',.08,1180,60,.40); c.cut(G,'woodn',.4,-900,-60,1.05); c.cut(G,'term',1.,-300,110,1.)
        else: G=c.bg(bgk,1.,-140,-80,1.)
        gy=1010; ar_=1-(1-min(1.,j/16.))**2.4; bx=lerp9(-700,BXX,ar_); st_=j-16; op=pop9((j-14)/9.)
        snk=0.; WX_=1420
        if n==3: ge=S((j-84)/10.); snk=pop9((j-104)/12.)*6*(j>=104)
        lean_=(1-ar_)*1.2+(math.exp(-max(0,st_)*.2)*math.cos(max(0,st_)*.6)*.8 if st_>=0 else 0)
        def BS(s): shw(s,bx,gy+4,760,34,120,'#0a1428'); bus(s,bx,gy,K,1,i,a=bx/80.,r=snk+(-2.*math.sin(max(0,st_)*.55)*math.exp(-max(0,st_)*.15) if st_>=0 else 1.),sq=1+.012*math.sin(i*1.1),door=op,lit=1,lean=lean_,ppl=onb,cab=lambda s:mcab(s,i))
        def onb(s): 
            n>=1 and bog(s,-380,-300,.9,1,i,bag=0); n>=2 and snow(s,-216,-300,.9,1,i,fan=0); n>=3 and (hdl(s,-44,-270,.9,1,i,lap=0),hhead(s,-10,-388,.80,4*math.sin(i*.2)))
        # the conductor in the doorway, and his beak a good deal further out
        cs=[S((i-t+9)/5.)*(1-S((i-t-5)/6.)) for t in cl]; a_=max(cs); wait=S((j-20)/8.); tx_=dict(e=(.8,.3)); 
        def SK(s):
            if op<.5 or (n==3 and j>=80): return
            fx=bx+455*K; ox=0
            hh=(lerp9(120,250,a_),lerp9(-560,-500+(40 if n==0 else 0),a_)); oo=26*(1-a_)*S((min(abs(i-t) for t in cl)<16)) 
            snap=[0 if i>=t else 20*S((i-t+10)/4.) for t in cl]; oo=max([20*S((i-t+12)/5.)*(i<t) for t in cl]+[0])
            q=dict(h=hh,ha=lerp9(2,10,a_),op=oo,e=(.8,.4),up=.35,al=None,ar=((150,-300),'flat',-6) if wait>.3 and a_<.3 and not(n==2 and i>C4_+8) else None,sw=8*math.sin(i*.3))
            if n==2 and C3+14<=i<C4_-12: q.update(e=(.7,.9),up=.15,br=12,ar=((150,-300),'flat',-6+8*abs(math.sin(i*.5))))
            stk(s,fx,gy-92*K+4,.80,1,**q)
        TX,TY=1290,gy-470 if n!=0 else gy-410
        def WHO(s):
            if n==0: # up she comes
                u=pop9((j-24)/18.); y=lerp9(gy+260,gy-60,u) if j>=24 else gy+300; x=WX_+20
                with s.inside(qd((x-300,-200),(x+400,-200),(x+400,gy+4),(x-300,gy+4))): bog(s,x,y,1.06,-1,i,m='smile',e=(.4,.1),up=.2,bag=0); limb2(s,(x-46,y-160),(TX+66,TY+20),80,-1,[40,38,34,32,34],'#8ab88a',9,1.02); hnd(s,TX+62,TY+18,186,'hold',1,'#8ab88a',.62)
                j>=24 and [s.shape(el9(x,gy+4,(130+40*q+3*(j-24))*1.0,(13+5*q)),None,5,c='#c8f0c8') for q in(0,1)]; s.ell(TX,TY,44,26,'#7fc06a',7); s.line([(TX-30,TY),(TX+34,TY)],4,0,1); i>=C1 and s.ell(TX-26,TY,7,7,'#2a4a3a',4)
                if 24<=j<34: [s.shape([(x+a*(60+9*(j-24)),gy-abs(3-abs(a))*30*math.sin((j-24)/10.*3.14)),(x+a*(60+9*(j-24))-7,gy+16-abs(3-abs(a))*30*math.sin((j-24)/10.*3.14)),(x+a*(60+9*(j-24))+7,gy+16-abs(3-abs(a))*30*math.sin((j-24)/10.*3.14))],'#c8f0e0',5) for a in(-2.4,-1.4,-.6,.6,1.4,2.4)]
            if n==1:
                h9=hop((j-22)/12.,50) if 22<=j<34 else 0; shw(s,WX_+40,gy+8,130,18,80,'#5a5a90'); snow(s,WX_+40,gy+6-h9,1.12,-1,i,m='smile',e=(.4,0),fan=0,br=6*(i<C2)); s.line([(WX_-40,gy-120),(TX+44,TY+4)],12,0,1,c='#6a4a3a'); tk9(s,TX,TY,-6,1.,'#c8ecfa',i>=C2,'flake'); [s.line([(TX-28+a,TY-24),(TX-28+a*2,TY-44)],5,0,1,c='#c8ecfa') for a in(-8,0,8) if 0<=i-C2<8]
            if n==2:
                x=WX_+60; head_=i>=C3+18; te=S((i-C3-34)/8.)*(1-S((i-C4_-10)/6.)); y=gy-142*1.12; shw(s,x,gy+4,120,16,120,'#0a1428'); q=2*math.sin(i*.2)
                hdl(s,x,y,1.12,-1,i,lap=0,stand=1,al=((-96,-10),'open',95),ar=((lerp9(150,120,S((i-C3-8)/8.)),lerp9(-190,-40,S((i-C3-8)/8.))),'hold',-20)); hx,hy=x+(20),y-120
                # he takes himself off the hook. he's got one too
                HX,HY=x-168,y-lerp9(10,150,S((i-C3-30)/10.)); hhead(s,HX,HY,1.05,6*math.sin(i*.25)*(i<C3+18),-1,e=(.5,-.1) if i<C3+18 else (.2,.1),up=.1 if i<C3+18 else .3,m='smile' if te<.2 else None,br=0 if i<C3+18 else -4); hnd(s,HX+6,HY+10,-90,'flat',1,WHT,.7); limb2(s,(x-54,y-172),(HX+10,HY+24),92,1,[52,50,48,46,48],HCO,8,1.02)
                if i<C3+14: tk9(s,TX+30*S((i-C3-6)/6.),TY-10,-8,1.,'#f4e6c0',i>=C3,'skull'); limb2(s,(x-50,y-190),(TX+70,TY+6),92,-1,[50,48,46,44,46],HCO,8,1.02); hnd(s,TX+66,TY,186,'hold',1,WHT,.62)
                if te>.05: tx_,ty_=HX-60-44*te,HY-64; s.shape([(HX-34,HY-58),(tx_+10,ty_-4),(tx_-6,ty_+6),(tx_+4,ty_+18),(HX-30,HY-40)],'#e2607a',7); tk9(s,tx_-30,ty_+2,-4,.72,'#f4e6c0',i>=C4_,'skull')
            if n==3:
                x=lerp9(1560,DXX+4,S((j-76)/12.)); y=lerp9(gy,gy-60,S((j-84)/8.)); w=math.sin(j*.9)*(76<=j<104)
                if j<104: 
                    kk=1.22; q=S((j-84)/7.); shw(s,x,gy+6,210*(1-q*.4),24,120,'#0a1428'); 
                    with (s.inside(rr(bx+398*K,gy-560*K,bx+556*K,gy-92*K,16)) if j>=94 else s.at(0,0)),s.at(x-(0 if j<94 else (j-94)*9),y-70*kk,4*w,1-.56*q,1+.16*q): hry(s,0,0,kk,-1,i,stand=1,e=(.2,-.3) if i<C5 else (.1,.4),m='wob',up=.15,bag=1)
                    if j<78: tk9(s,TX,TY+20,-4,1.,'#f8c8d8',i>=C5,'tree'); limb2(s,(x-130,gy-330),(TX+70,TY+30),110,1,[66,62,58,54,56],'#d07a44',9,1.02); s.shape([(TX+34,TY+4),(TX+80,TY-2),(TX+96,TY+30),(TX+78,TY+58),(TX+34,TY+50)],'#d07a44',8)
                # three gentlemen nobody had noticed
                [gnome(s,1130+q*66+0,gy+74-abs(8*math.sin(i*.5+q)),.95,1,i,GN[q][0],beard=GN[q][1],e=(.3,-.4)) for q in range(3)] if 0 else None
        def FX(s):
            for t in cl: 0<=i-t<8 and burst(s,TX-8 if n!=2 or t==C3 else x_t(),TY if n!=2 or t==C3 else gy-142*1.12-206,44+9*(i-t),92+14*(i-t),8,.2,9*(1-(i-t)/8.),'#fff6dc')
        x_t=lambda:WX_+60-168-134
        ST0=c.L(lambda s:stopp(s,1760,gy+(20 if n else 26),1.05),TN)
        lay=[ST0,c.L(BS,TN),c.L(WHO,TN),c.L(SK,TN),c.L(FX)]
        wh=max(0.,1-(j/3.)) if n else 0
        return pic(G,*lay,glo(*c.p(bx-60,gy-480),620*c.z,(255,206,120),.22),beam([c.p(bx+740,gy-215),c.p(bx+2100,gy-160),c.p(bx+2100,gy+110),c.p(bx+740,gy-180)],a=.32),vign(.34))
    return d,f
SHOTS=[a5,b1,b2,b3]
