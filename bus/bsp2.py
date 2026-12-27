"""THE LONG WAY HOME 1 a: asleep"""
from bsb import *
from bsp1 import outd,RY,stopp,DX
def inside(c,i,t=0.,sp=0.,st=(('town',.35,250,.8,1.),),wob=1.):
    """t 0 evening .. 1 night. st: what goes by (picture, depth, y, size, speed). sp: how far they've come"""
    def one(n):
        G=c.bg('skyn' if n else 'skyd',.04,-160,-160,1.25)
        for k,p,y,sc,v in st: strip(c,G,k,p,sp*v,y,sc)
        dy=wob*(1.6*math.sin(i*.9)+1.1*math.sin(i*.37)); c.cut(G,'insn' if n else 'insd',1.,-600,dy-260,1.); return G
    if t<=0: return one(0)
    if t>=1: return one(1)
    return cv2.addWeighted(one(0),1-t,one(1),t,0)
PK=1.2; SX=[SEATX(j) for j in range(7)]
def folk(s,i,who,by=0.):
    """who: {seat: fn(s,x,y)}. by: how far they've just been thrown up"""
    for j in range(7): seat(s,SX[j],SY,1.16)
    for j,fn in who.items(): fn(s,SX[j],SY-10-(by(j) if callable(by) else by)+1.8*math.sin(i*.9+j*1.7))
def hatin(on): return (lambda s,r:hatb(s,0,r*.10,-20,1.5)) if on else None
def sleepq(t,**k):
    """asleep in a horn. t: 0..1 through one breath, out at .5"""
    b=math.sin(t*6.283); return {**dict(tx=.55,dy=20+3*b,feet=((-20,52),(46,50)),r=-7,hr=-13+2*b,hx=-4,hy=6-3*b,hat=(-6,12-2*b,-12),ts=-14+6*b,up=.98,e=(0,.3),br=(-4,-6),m='o' if .45<t<.72 else 'flat',mo=.35,al=((-40,6),'open',60,1),ar=((52,10),'open',110,-1),bell=1+.07*max(0,math.sin((t-.45)*3.14/.3))*(.45<t<.75)),**k}
def a3():
    d=560; POLE=30; HAT=92; WOOL=150; GUM=222; SIT=286; TK=318; YA=364; SL=404; B1,B2=440,486; LAND=B2+30
    PB=1010
    def f(i):
        i=ST(i); sp=i*13.
        X=gl(i,(0,2520),(26,2290),(36,2290),(262,400),(SIT-8,318)) if i<SIT-8 else 318
        walk=i<SIT-8 and not 26<=i<36; fe,dy=wkb(i,13.,44,30); wa=math.sin(i/13.*6.283)
        # camera
        c=C(gl(i,(0,2250),(60,1900),(HAT,1650),(WOOL,1230),(GUM,860),(SIT,640),(SL,640),(B2-10,680),(B2+24,1240)) ,gl(i,(0,610),(SIT,620),(TK,640),(SL,640),(B2-10,600)),gl(i,(0,1.12),(SIT,1.12),(TK,1.42),(SL,1.42),(B1-6,1.42),(B2-10,.98)))
        bmp=i-SIT; c.sh=(0,-7*math.sin(max(0,bmp)*.9)*math.exp(-max(0,bmp)*.16) if bmp>=0 else 0); G=inside(c,i,0.,sp,(('town',.35,40,.95,1.),))
        by=lambda j:(hop((bmp-j*2)/9.,46+10*(3-j)) if j else 0)
        got=i>=HAT; lands=i>=LAND
        # his neighbours
        gs=i-HAT; WU=max(0.,min(1.,(i-WOOL)/50.)); 
        def P_(s):
            folk(s,i,{3:lambda s,x,y:gent(s,x,y,PK,1,i,hat=0 if not lands else -14*math.exp(-(i-LAND)*.2)*abs(math.cos((i-LAND)*.5)),nohat=got and not lands,e=(.3,.4) if gs<14 or gs>60 else (.0,-.9),up=.3 if gs<14 or gs>60 or lands else .0,br=0 if gs<14 or gs>60 else 8,m='flat' if not lands else 'smile'),
                2:lambda s,x,y:gran2(s,x,y,PK,i,WU,WOOL),1:lambda s,x,y:girl9(s,x,y,PK,i,GUM)},by)
        def BO(s):
            if i<SIT-8:
                cl=math.exp(-max(0,i-26)*.15)*math.cos(max(0,i-26)*.9)*(i>=26); q=dict(tx=.55,feet=fe if walk else ((-34,0),(34,0)),dy=dy if walk else 0,r=3+(2*wa if walk else 0)-8*cl,hr=-2*wa-4*cl,hat=(4+2*wa,6-10*abs(cl),4+3*wa+8*cl),ts=-10+8*wa+20*cl,up=.38,e=(.5,.2),al=((-70-26*wa,-14),'open',95,-1),ar=((74+26*wa,-10),'open',85,1),in_=hatin(got),bell=1+.05*cl); shw(s,X,PB+6,130,16,90,'#2a1826'); boy(s,X,PB,PK*.98,-1,**q)
            else:
                j=i-SIT; sq=math.exp(-max(0,j)*.2)*math.cos(max(0,j)*.8) if j>=0 else 0; slp=S((i-SL+10)/20.); yw=S((i-YA)/12.)*(1-S((i-YA-26)/12.)); t=((i-B1+20)%46)/46. if i>=SL else 0
                q=dict(tx=.55,dy=20+16*sq,feet=((-20,52),(46,50)),hat=(4,6-20*max(0,-sq),4),up=lerp9(.3,.6,S((i-TK-20)/40.)),e=(.4,.5) if i<TK+34 else (0,.3),ts=20*sq,al=((-40,6),'open',60,1),ar=((52,10),'open',110,-1),m='flat',in_=hatin(got)) if i<SL-8 else sleepq(t,in_=hatin(got and i<B2+4))
                if TK<=i<YA-6: tt=S((i-TK)/8.)*(1-S((i-YA+18)/8.)); q.update(ar=((lerp9(52,104,tt),lerp9(10,-96,tt)),'hold',-70,-1),e=(.9*tt,.1))
                if yw>.02 and i<SL-8: q.update(m='yell',mo=.9*yw,up=.98 if yw>.4 else .6,hy=-12*yw,hr=-10*yw,hat=(4-8*yw,6-20*yw,4-12*yw),br=(8*yw,0))
                if B1-2<=i<B1+10: q.update(in_=lambda s,r:hatb(s,0,r*.1-60*math.sin((i-B1+2)/12.*3.14),-20+14*math.sin(i),1.5))
                boy(s,SX[0]+18,SY+4,PK*.98,1,**q)
                if TK<=i<YA-4: tt=S((i-TK)/8.)*(1-S((i-YA+18)/8.)); xx,yy=SX[0]+18+PK*.98*lerp9(52,112,tt),SY+4+PK*.98*(-72+lerp9(10,-134,tt)); tick(s,xx,yy,-12+6*math.sin(i*.2),1.*max(.2,tt))
        def AF(s):
            if WOOL<=i<WOOL+56 or (WU>=1 and i<SIT): # the thread
                u0=(SX[2]+50,SY-10-92*PK) if WU<1 else (X+260+4*(i-WOOL-50),SY-10+40); u1=(X-40*0+66,PB-150*PK); n=9; q=[(lerp9(u0[0],u1[0],t),lerp9(u0[1],u1[1],t)+(26*math.sin(t*9+i*.6)*(1-abs(2*t-1)))+40*math.sin(t*3.14)*(WU>=1)) for t in np.linspace(0,1,n)]; s.line(q,9,0,0); s.line(q,4.5,0,0,c='#e8a0b0')
            for b_ in(B1,B2): zz(s,SX[0]+70,SY-640,(i-b_)/30.,1.1)
            if B2+4<=i<LAND: u=(i-B2-4)/float(LAND-B2-4); x0,y0=SX[0]+70,SY-560; x1,y1=SX[3]+5*PK,SY-10-284*PK; hatb(s,lerp9(x0,x1,u),lerp9(y0,y1,u)-hop(u,250),720*u,PK)
            if 26<=i<34: burst(s,2290-150,SY-370,40+10*(i-26),90+14*(i-26),8,0,9,'#fff6dc')
        L=[c.L(P_,DU),c.L(BO,DU)]
        fr=c.L(lambda s:(poles(s,[2140,3000]),straps(s,range(200,3400,240),6*math.sin(i*.11)+(14*math.sin(max(0,bmp)*.5)*math.exp(-max(0,bmp)*.08) if bmp>=0 else 0))),DU)
        return pic(G,L[0],fr,L[1],c.L(AF),vign(.22))
    return d,f
def tick(s,x,y,r=0.,k=1.,c='#f49ab0'):
    with lwk(s,k),s.at(x,y,r,k): s.shape(qd((-34,-20),(34,-20),(34,20),(-34,20)),c,6.5); s.shape(rr(-20,-9,8,9,4),WHT,0); [s.ell(-14+q*14,10,3.4,3.4,INK,0) for q in(0,1)]; s.line([(18,-20),(18,20)],3.4,0,0)
def gran2(s,x,y,k,i,u,t0):
    """u: how much of the scarf has left with the boy"""
    if u<=0: gran(s,x,y,k,1,i); return
    gran(s,x,y,k,1,i,knit=0,e=(-.2 if u<1 else .0,.6 if u<1 else -.1),m='smile' if u<.3 else 'o' if u<1 or i<t0+80 else 'smile',up=.35 if u<.3 else blk(i,t0+66,t0+78,up=.05) if i<t0+110 else .35)
    with lwk(s,k),s.at(x,y,0,k):
        w=math.sin(i*1.4)*7*(u<1); 
        if u<1: L=200*(1-u); s.shape([(10,-96),(74,-100),(78,-100+L*.4),(70,-100+L),(16,-98+L),(14,-98+L*.4)],'#e8a0b0',7)
        s.line([(-10,-120+w),(84,-88)],8,0,1,c='#c8b898'); s.line([(96,-124-w),(4,-88)],8,0,1,c='#c8b898'); hnd(s,-6,-112+w,20,'fist',1,'#f4c8a8',.4); hnd(s,88,-116-w,160,'fist',-1,'#f4c8a8',.4)
def girl9(s,x,y,k,i,t0):
    j=i-t0; gum=.5+.5*S((j+70)/60.) if j<0 else 0; girl(s,x,y,k,1,i,gum=gum,e=(.3,0) if j<0 else (0,-.1) if j<50 else (.4,.3),up=.1 if j<0 else blk(i,t0+18,t0+30,up=.1))
    if 0<=j:
        with lwk(s,k),s.at(x,y-214*k,0,k): 
            u=1-S((j-50)/16.); u>.02 and s.shape([(24+(a-24)*u,30+(b-30)*u) for a,b in((-46,-6),(-14,-34),(22,-26),(60,-36),(72,2),(58,34),(36,48),(10,40),(-22,46),(-44,26))],'#f49ab4',7); u>.3 and [s.ell(6+sg*20+4,-10,7,8,WHT,5) for sg in(-1,1)]; j<8 and burst(s,24,10,60+9*j,110+14*j,10,.2,9*(1-j/8.),'#ffd0e0')
# ------------------------------------------------------------------ one breath, one stop
def sleeper(s,i,b0,per=44,**k):
    t=((i-b0+per*.5)%per)/float(per); boy(s,SX[0]+18,SY+4+1.6*math.sin(i*.9),PK*.98,1,**sleepq(t,**k)); [zz(s,SX[0]+80,SY-640,(i-b0-q*per)/32.,1.15) for q in range(-1,14)]
def a4():
    PER=44; B0=18; EXT=PER*5+20; INS=EXT+92; INL=56; d=690; OFF=(('gent',B0+PER),('girl',B0+2*PER),('gran',B0+3*PER))
    MUMX=1500; PAS=EXT+96
    def f(i):
        i=ST(i)
        if i<EXT:
            n=(i-B0)/float(PER); t=E((i-B0-PER*.5)/(PER*2.4)); c=C(gl(i,(0,880),(EXT,760)),606,gl(i,(0,1.02),(EXT,1.16))); sp=i*26.
            G0=None
            u=E((i-B0-1.6*PER)/30.); st=(('town',.35,40+260*u,.95,1.),) if u<=0 else (('town',.35,40+700*u,.95,1.),('subu',.42,-40+500*(1-u),1.,1.2)) if u<1 else (('subu',.42,-40,1.,1.2),)
            G=inside(c,i,t,sp,st); wh=[max(0.,1-abs(i-f0-2)/3.) for _,f0 in OFF]; sway=sum(16*math.sin((i-f0)*.45)*math.exp(-(i-f0)*.09) for _,f0 in OFF if i>=f0)
            who={}
            if i<OFF[0][1]: who[3]=lambda s,x,y:gent(s,x,y,PK,1,i,up=.6)
            if i<OFF[1][1]: who[1]=lambda s,x,y:girl(s,x,y,PK,1,i,up=.4,e=(.2,.5))
            if i<OFF[2][1]: who[2]=lambda s,x,y:gran(s,x,y,PK,1,i)
            tn=lambda a:np.where(a[...,3:]>0,np.clip(a.astype(np.float32)*np.array([lerp9(1.,1.,t),lerp9(.9,.95,t),lerp9(.86,.84,t),1.],np.float32),0,255),0).astype(np.uint8)
            LG=[glo(*c.p(WX(j)+WW+40,60),620*c.z,(255,210,120),.20*t) for j in range(0,4)]
            return pic(G,c.L(lambda s:folk(s,i,who),DU if t<.5 else AM),c.L(lambda s:(poles(s,[2140]),straps(s,range(200,3400,240),6*math.sin(i*.11)+sway)),DU if t<.5 else AM),c.L(lambda s:sleeper(s,i,B0),DU if t<.5 else AM),*LG,vign(.22+.12*t))
        # she's been standing there since six
        if INS<=i<INS+INL: # she's quite close, really
            j=i-INS; c=C(560,560,1.42); G=c.bg('skyn',.04,-160,-160,1.25); hx=1150-34*j; c.cut(G,'home',1.,hx-1700,-330,1.); G=glow(G,*c.p(hx,330),420*c.z,(255,206,120),.35); mxx=hx+120+9*j
            OUT=lambda s:(mum(s,mxx,690,.92,1,i,e=(-.6,-.1),br=10,m='yell',al=((-110,-330-40*math.sin(i*.9)),'open',-110,-1),feet=wkb(j,8.,40,26)[0],r=-6,es=1.15),dog(s,mxx+210,640-10*abs(math.sin(j*.5)),.9,-1,i,run=1,m=1,e=(.4,-.2),ear=22))
            G=pic(G,c.L(OUT,NT),glo(*c.p(mxx+92,560),220*c.z,(255,214,130),.6)).a[:,:,:3]; G=np.ascontiguousarray(G); c.cut(G,'insn',1.,-600,2*math.sin(i*.9)-260,1.); return pic(G,c.L(lambda s:(folk(s,i,{}),straps(s,range(200,3400,240),6*math.sin(i*.11))),AM),c.L(lambda s:sleeper(s,i,B0),AM),vign(.34))
        i=i if i<INS else i-INL; j=i-EXT; P0=62; v=26.; bx=-900+v*j if j<46 else -900+v*46+v*(j-46); BX=bx; bk=S((i-PAS)/16.); run=i>=PAS+22; rx=max(0,i-PAS-22); dx=MUMX+250+(min(rx,64)*15. if run else 0); mx_=MUMX+(min(rx,34)*9. if run else 0)
        c=C(gl(i,(EXT,1600),(PAS+10,1620),(d-INL,2230)),gl(i,(EXT,640),(d-INL,646)),gl(i,(EXT,1.05),(d-INL,.98))); G=c.bg('skyn',.05,-160,-160,1.25); c.cut(G,'moon',.08,300,60,.34); G=glow(G,*c.p(430,190,.08),420,(200,230,220),.35); c.cut(G,'home',1.,0,0,1.)
        L=[glo(*c.p(1700,660),420*c.z,(255,206,120),.42)]
        def BS(s): shw(s,BX,RY+4,470,26,110,'#0e1830'); bus(s,BX,RY,.62,1,i,a=BX/50.,r=.5*math.sin(i*.8),lit=1,lean=.35,ppl=lambda s:(boy(s,-560,-250,.66,1,**sleepq(((i-B0)%PER)/float(PER)))),cab=lambda s:dcab_(s,i))
        see=S((BX-900)/500.); FY=1092
        def FK(s):
            up=run and rx<34; ft=wkb(rx,9.,40,26)[0] if up else ((-26,0),(28,0)); wv=26*math.sin(i*.9)*(bk>.5 and (rx<34 or rx>50)); 
            shw(s,mx_,FY-4,80,13,110,'#0e1830'); mum(s,mx_,FY-10+(6*math.sin(rx*.7) if up else 1.5*math.sin(i*.1)),.72,1 if (bk>.4 or see<.4) else 1,i,e=(lerp9(-.8,.8,min(1,max(0,(BX+500-mx_+400)/900.))),-.1),br=8*bk,m='flat' if bk<.3 else 'o' if rx<44 else 'sad',al=((-100,-300-wv),'open',-110,-1) if bk>.5 else None,ar=((92,-250+(-40 if bk>.5 else 0)),'fist',-60) if 0 else None,feet=ft,r=8 if up else 0,es=1+.12*bk)
            shw(s,dx,FY+6,104,13,110,'#0e1830'); dog(s,dx,FY,.80,1 if (run or bk>.3 or see<.2) else 1,i,run=1. if run and rx<64 else 0,e=(.6,-.3) if not(run and rx>=70) else (.5,.1),m=(.5+.5*abs(math.sin(i*.7))) if (bk>.2 and rx<72) else 0,ear=20*(run and rx<64),tail=1. if rx<64 else .12,r=0)
        def bark(s):
            if bk>.3 and rx<60 and (i//10)%2==0: hx,hy=dx+170,FY-110; [s.line([(hx+20,hy+q*22),(hx+54,hy+q*34)],6,1,1,c='#fff6dc') for q in(-1,0,1)]
        lampx,lampy=mx_+100*.72,FY-190
        k_=g(lambda G:c.cut(G,'kerbn',1.,0,1000,1.)); NG=c.L(lambda s:(shw(s,1330,FY-8,44,10,110,'#0e1830'),stopp(s,1330,FY-8,.86)),NT)
        BM=beam([c.p(BX+440,RY-125),c.p(BX+1500,RY-60),c.p(BX+1500,RY+110),c.p(BX+440,RY-105)],a=.42)
        return pic(G,*L,c.L(BS,MO),BM,k_,NG,c.L(FK,NT),glo(*c.p(lampx,lampy),250*c.z,(255,214,130),.55),c.L(bark),vign(.32))
    return d,f
def dcab_(s,i):
    from bsp1 import dcab; dcab(s,i)
SHOTS=[a3,a4]
