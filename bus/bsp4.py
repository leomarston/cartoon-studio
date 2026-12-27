"""THE LONG WAY HOME 1 c: tickets, please"""
from bsb import *
from bsp1 import dcab
from bsp2 import inside,folk,SX,PK,sleepq,tick
from bsp3 import paper9,mcab,MO_T,tk9
CLOUDS=(('cla',.10,150,.8,.25),('clb',.16,330,1.0,.5))
def lean9(s,x,y,a,fn):
    """what a gust does to somebody who's sitting down"""
    s.c.save(); s.c.translate(x,y); s.c.concat(skia.Matrix.MakeAll(1,math.tan(-math.radians(a)),0,0,1-.10*abs(a)/30.,0,0,0,1)); s.c.translate(-x,-y); fn(); s.c.restore()
def night(s,i,bl=0.,look=None,skip=(),hats=None,wav=None,by=0.,fear=0.,sit=1):
    """the late passengers. bl: how hard it blows from the left. look: -1 they're all looking at him. hats: how long ago the hats left"""
    a=26*bl+(5*math.sin(i*2.1))*bl; f=-1 if look==-1 else 1; w=1 if bl>.3 else 0; e=(.6,0) if look is None else (.7,.1); br=10*w; es=1+.2*w+.1*fear
    for j in range(7): seat(s,SX[j],SY,1.16)
    Y=lambda j:SY-10-(by(j) if callable(by) else by)+1.8*math.sin(i*.9+j*1.7); G9=lambda j:a*(1-.06*j)
    def P1(): hdl(s,SX[1],Y(1),PK,1,i,lap=0,al=((-4,-58),'hold',10),ar=((104,-58),'hold',170)); hhead(s,SX[1]+50*PK,Y(1)-30*PK,PK*.92,(4*math.sin(i*.12) if not w else 14*math.sin(i*1.4)),f if look else 1,e=e,up=.15 if not w else 0,m='smile' if not w and not look else 'o' if w else 'flat',mo_=1.,br=br,es=es,nohat=1 if hats is not None and hats<40 else 0); [hnd(s,SX[1]+(-2,102)[z]*PK,Y(1)-46*PK,(20,160)[z],'hold',(1,-1)[z],WHT,.42*PK) for z in(0,1)]
    def P2(): snow(s,SX[2],Y(2),PK,f,i,m='smile' if not w and not look else 'o' if w else 'flat',e=e,br=br,es=es,hdx=70*bl*f,hdy=-60*bl,hr=30*bl,fan=1 if not(wav==2) else 1)
    def P3(): bog(s,SX[3],Y(3),PK,f,i,m='smile' if not w and not look else 'o' if w else 'flat',e=e,br=br,es=es,up=.3 if not w else 0)
    def P4(): hry(s,SX[4],Y(4),PK,f,i,m='wob',e=e if (look or w) else (0,.3),br=br,es=es,sq=1-.05*bl,up=.2 if not w else 0)
    def P5(): sheet9(s,SX[5],Y(5),PK,f,i,e=1+.4*bl,m=1 if w else 0,paper=1 if not look and not w else 0)
    def P6(): gnomes(s,SX[6]-60,Y(6)+6,1.05,f,i,bob=-20*bl if not w else 0,e=e)
    for j,p in enumerate((P1,P2,P3,P4,P5,P6),1):
        if j not in skip: lean9(s,SX[j],SY,G9(j),p)
def bwave(s,x,y,i,a=1.,n=5,sp=46.,r0=170,ang=1.05,c='#fff0c0'):
    """BWAAAARP, drawn"""
    for q in range(n):
        r=r0+((i*sp*.5+q*150)%(n*150)); al=int(230*a*max(0,1-(r-r0)/(n*150.))); al>8 and s.line([(x+math.cos(t)*r,y+math.sin(t)*r*(1+.03*math.sin(t*9+i))) for t in np.linspace(-ang,ang,13)],14,1,1,c=c,a=al)
def horn(s,i,x=None,y=None,k=None,v=1.,**q):
    """he blows it. v: how hard"""
    j=math.sin(i*2.4)*v; boy(s,x if x is not None else SX[0]+18,y if y is not None else SY+4,k or PK*.98,1,**{**dict(tx=.55,dy=20,feet=((-20,52-8*v),(46,50-14*v)),blow=1,puff=1.*v,bell=1+.13*v+.05*j,br_=2*j,es=1.,up=.98 if v>.6 else .5,br=(4,-10),r=-6*v,hr=-6*v,hat=(-4,-6*v,-4+3*j),ts=-30*v,al=((-34,-54),'hold',-10,1),ar=((70,-90),'hold',-60,-1)),**q})
# ------------------------------------------------------------------ good evening
def c1():
    d=716; JLT=34; WK=44; LOOKR=104; B_CUT=150; LOW=166; HI=204; C_CUT=262; PAN=300; D_CUT=430; BLW=470; E_END=536; SIL=548; SKC=592; TRN=612; BK9=668
    def f(i):
        i=ST(i); sp=i*22.
        if i<B_CUT: # that was a short night
            c=C(gl(i,(0,520),(LOOKR,560),(B_CUT,600)),gl(i,(0,640),(B_CUT,640)),1.32); jl=math.exp(-max(0,i-JLT)*.18)*math.cos(max(0,i-JLT)*.9)*(i>=JLT); c.sh=(0,18*jl); G=inside(c,i,1.,sp,CLOUDS); 
            o1=S((i-WK)/5.); o2=S((i-WK-14)/5.); tr=S((i-LOOKR)/8.); 
            def B(s):
                if i<JLT+4: q=sleepq(((i-10)%44)/44.)
                else: st=S((i-WK-22)/8.)*(1-S((i-WK-44)/8.)); q=dict(tx=lerp9(.3,.75,tr),dy=20,feet=((-20,52),(46,50)),up=1-.62*o1+(0 if not 20<=i-WK<24 else .6),upf=1-.62*o2+(0 if not 20<=i-WK<24 else .6),e=(lerp9(0,.8,tr),.1),ring=1,m='wob' if i<WK+22 else 'yell' if st>.3 else 'flat',mo=.5*st,hat=(6-12*st,8-10*st,9-12*st),hr=5-12*st,al=((-90-30*st,6-150*st),'fist' if st>.2 else 'open',95-180*st,1) ,ar=((60,10),'open',110,-1)); 
                if 20<i-WK<46: q['up']=.98; q['upf']=.98
                boy(s,SX[0]+18,SY+4-26*max(0,jl),PK*.98,1,**q)
                pu=max(0.,(i-JLT)/26.); 
                if pu<1.4: paper9(s,SX[0]+20+30*pu,SY-120+(420*pu*pu),((i-10)%44)/44. if pu<=0 else .5,1.12*(1-.1*pu)) if pu<=0 else None
                if 0<pu<1.6:
                    with s.at(SX[0]+20+90*pu,SY-120+330*pu*pu,60*pu,1.12,1.12*(1-.5*min(1,pu))): paper9(s,0,0,.5,1.)
            def H9(s):
                seat(s,SX[1],SY,1.16); hdl(s,SX[1],SY-10,PK,1,i,lap=0,al=((60,-176),'hold',0),ar=((124,-160),'hold',180)); P_=[(-30,-330,1),(150,-352,1),(170,-150,1),(-10,-128,1)]; P_=[(SX[1]+a*PK,SY-10+b*PK,1) for a,b,_ in P_]; s.shape(P_,'#f0e8d2',8); [s.line([lp2(P_[0],P_[3],t),lp2(P_[1],P_[2],t)],4.5,0,0,c='#a8a4a0') for t in(.24,.36,.48,.6,.72,.84)]; s.line([lp2(P_[0],P_[3],.1),lp2(P_[1],P_[2],.1)],13,0,0,c='#4a4450'); [hnd(s,*lp2(P_[1 if z else 0],P_[2 if z else 3],.6)[:2],(20,170)[z],'hold',(1,-1)[z],WHT,.5) for z in(0,1)]
            return pic(G,c.L(lambda s:(seat(s,SX[0],SY,1.16),H9(s),straps(s,range(200,3400,240),8*math.sin(i*.11)+22*jl)),AM),c.L(B,AM),vign(.32))
        if i<C_CUT: # his neighbour
            c=C(gl(i,(B_CUT,SX[1]+40),(C_CUT,SX[1]+50)),gl(i,(B_CUT,560),(LOW+20,560),(HI,690)),gl(i,(B_CUT,1.62),(LOW+20,1.62),(HI,1.72))); G=inside(c,i,1.,sp,CLOUDS); lw=S((i-LOW)/16.); tip=S((i-HI-10)/7.)*(1-S((i-HI-32)/7.))
            def H9(s):
                seat(s,SX[1],SY,1.16); x,y=SX[1],SY-10; hdl(s,x,y,PK,1,i,lap=0,al=((lerp9(60,-20,lw),lerp9(-176,-62,lw)),'hold',0),ar=((lerp9(124,96,max(lw*(1-tip),0)),lerp9(-160,-66,lw)-0*tip),'hold',180))
                hhead(s,x+50*PK,y-30*PK,PK*.92,3*math.sin(i*.15),1,e=(-.7,-.35),up=.12 if not HI+40<=i<HI+46 else .98,m='flat' if i<HI+2 else 'smile',br=8*S((i-HI)/6.),hat=-58*tip); tip>.02 and hnd(s,x+92*PK,y-(150+62*tip)*PK,200,'hold',-1,WHT,.5); [hnd(s,x+(-2,102)[z]*PK,y-46*PK,(20,160)[z],'hold',(1,-1)[z],WHT,.42*PK) for z in(0,1)] if lw>.9 else None
                if lw<1: P_=[(-30,-330,1),(150,-352,1),(170,-150,1),(-10,-128,1)]; P_=[(x+a*PK,y+b*PK+lw*330,1) for a,b,_ in P_]; s.shape(P_,'#f0e8d2',8); [s.line([lp2(P_[0],P_[3],t),lp2(P_[1],P_[2],t)],4.5,0,0,c='#a8a4a0') for t in(.24,.36,.48,.6,.72,.84)]; s.line([lp2(P_[0],P_[3],.1),lp2(P_[1],P_[2],.1)],13,0,0,c='#4a4450'); [hnd(s,*lp2(P_[1 if z else 0],P_[2 if z else 3],.6)[:2],(20,170)[z],'hold',(1,-1)[z],WHT,.5) for z in(0,1)]
            return pic(G,c.L(lambda s:(H9(s),straps(s,range(200,3400,240),8*math.sin(i*.11))),AM),vign(.36))
        if i<PAN: # he takes that in
            j=i-C_CUT; c=C(SX[0]+30,560,2.0+.004*j); G=inside(c,i,1.,sp,CLOUDS); q=dict(tx=.6,dy=20,feet=((-20,52),(46,50)),up=blk(i,C_CUT+10,C_CUT+18,up=0),e=(.8,.3) if j<26 else (.9,-.1),es=1.12,pr=6.5,ring=1,m='tight',hat=(0,-2,0),br=(8,0),al=((-90,6),'open',95),ar=((60,10),'open',110,-1)); return pic(G,c.L(lambda s:(seat(s,SX[0],SY,1.16),boy(s,SX[0]+18,SY+4,PK*.98,1,**q)),AM),vign(.4))
        if i<D_CUT: # and further along
            c=C(gl(i,(PAN,1100),(PAN+20,1130),(D_CUT-24,2560),(D_CUT,2600)),560,1.18); G=inside(c,i,1.,sp,CLOUDS); 
            def W9(s):
                night(s,i); 
                for j,t in((2,PAN+14),(4,PAN+66)): 
                    if t<=i<t+40 and j==4: s.shape([(SX[4]+100*PK,SY-150*PK),(SX[4]+150*PK,SY-(230+20*math.sin(i*.8))*PK),(SX[4]+190*PK,SY-(226+20*math.sin(i*.8))*PK),(SX[4]+150*PK,SY-110*PK)],'#d07a44',8)
            return pic(G,c.L(lambda s:(poles(s,[3000]),W9(s),straps(s,range(200,3400,240),8*math.sin(i*.11))),AM),vign(.32))
        if i<BLW: # deep breath
            j=i-D_CUT; u=S(j/34.); c=C(SX[0]+30,570-20*u,1.7+.25*u,sh=(5*math.sin(i*2.7)*u,4*math.sin(i*3.3)*u)); G=inside(c,i,1.,sp,CLOUDS); 
            q=dict(tx=.55,dy=20-14*u,feet=((-20,52),(46,50)),es=1.15+.12*u,pr=6-1.5*u,e=(.4,0),up=0,ring=1,m='o' if j<20 else 'tight',mo=.6+1.*u,br=(8+8*u,4),hat=(0,-4-26*u,-3*u),puff=.0+1.0*S((j-18)/14.),hy=-8*u,al=((-34,-54),'hold',-10,1),ar=((70,-90),'hold',-60,-1),bell=1-.06*u,blow=1 if j>=26 else 0); return pic(G,c.L(lambda s:(seat(s,SX[0],SY,1.16),boy(s,SX[0]+18,SY+4,PK*.98,1,**q)),AM),vign(.4))
        # BWAAAAAARP
        j=i-BLW; v=S(j/3.)*(1-S((i-E_END+10)/12.)); qu=i>=SIL; c=C(gl(i,(BLW,1100),(E_END,1180),(SIL,1180),(SKC,1150)),596,gl(i,(BLW,.95),(E_END,.96),(SKC,.98)),sh=(9*math.sin(i*2.9)*v,7*math.sin(i*3.7)*v)); c.rot=1.0*v
        if SKC<=i<BK9: c=C(gl(i,(SKC,2480),(BK9,2420)),520,gl(i,(SKC,1.25),(BK9,1.45)))
        if i>=BK9: c=C(SX[0]+60,gl(i,(BK9,590),(d,610)),gl(i,(BK9,1.7),(d,1.8)))
        G=inside(c,i,1.,sp,CLOUDS)
        XS=2560; t9=S((i-TRN)/22.)
        def SK(s): # and in the front there's somebody with his back to us
            hh=(150,-560); 
            if i<TRN: stk(s,XS,FL+34,1.05,1,h=(150+60*v,-560),e=(.5,.2) if v<.2 else (0,-.2),up=.35 if v<.2 else 0,br=14*v,cap=0 if j>=4 and i<SIL+10 else 1,sw=60*v+14*v*math.sin(i*1.5),r=9*v,sac=.0)
            else: # only the head turns round. all the way
                with s.at(XS,0): 
                    px=lerp9(150,-150,t9); stk(s,0,FL+34,1.05,1,h=(px,-575),e=(.7,.3),up=.3,cap=1,nk=[(22,-150),(60,-196),(56,-240),(20+px*.25,-262),(px*.55,-262),(px*.72,-268)] if 0 else None) if t9<.5 else stkb(s,0,FL+34,1.05,px,i)
        L=[c.L(lambda s:(poles(s,[3000]),night(s,i,bl=v,look=-1 if qu else None,hats=j if j<90 else None,fear=0),straps(s,range(200,3400,240),62*v+10*math.sin(i*1.9)*v+(26*math.sin((i-E_END)*.4)*math.exp(-(i-E_END)*.05) if i>=E_END else 0))),AM),c.L(SK,AM)]
        def B(s):
            if v>.05: horn(s,i,v=v,ring=1)
            else: sh_=S((i-BK9-10)/12.); boy(s,SX[0]+18,SY+4,PK*.98,1,tx=.6,dy=20,feet=((-20,52),(46,50)),es=1.1,e=(.9,0),up=blk(i,SIL+12,up=0.),m='tight' if sh_<.5 else 'grit',hat=(0,-2+16*sh_,0),hy=26*sh_,ring=1,br=(6,-6),al=((-90,6),'open',95),ar=((60,10),'open',110,-1))
        def FXX(s):
            v>.05 and bwave(s,SX[0]+110,SY-520,i,v); 
            for q,(x0,y0,fn) in enumerate(((SX[1]+50*PK,SY-190,lambda s,x,y,r:tric(s,x,y,r,PK*.9)),(XS+170,FL-640,lambda s,x,y,r:capp9(s,x,y,r,1.05)))): 
                if 2<=j<(90 if q==0 else SIL+10-BLW): u=(j-2)/float(88 if q==0 else SIL+8-BLW); u2=min(1,u*2.2); X=x0+700*u2*(1-u*.0)*(1 if q==0 else .4); Y=y0-240*math.sin(min(1.,u*1.6)*3.14*.5) if u<.6 else y0-240+0; fn(s,x0+(640 if q==0 else 260)*math.sin(min(1,u)*3.14),y0-300*math.sin(min(1,u)*3.14)+20*math.sin(i*1.1),720*u)
        return pic(G,*L,c.L(B,AM),c.L(FXX),vign(.32))
    return d,f
def capp9(s,x,y,r,k):
    with lwk(s,k),s.at(x,y,r,k):
        K=[(-60,6),(-66,-30),(-20,-62),(40,-56),(62,-26),(56,4),(0,-6)]; s.shape(K,CT,0)
        with s.inside(K): s.shape([(-80,-6),(0,-20),(80,-6),(80,20,1),(-80,20,1)],GLD,0)
        s.shape(K,None,8); s.shape([(30,-6),(64,-8),(100,8),(92,18),(56,10),(28,8)],BLKH,7); s.shape([(26,-46),(44,-48),(48,-28),(36,-18),(24,-26)],GLDL,5.5)
def stkb(s,x,y,k,px,i,ha=0.,up=.3,e=(.7,.3),op=0.,br=0.):
    """his body still looks where it's going. his head has turned round"""
    stk(s,x,y,k,1,h=(40,-420),cap=0,nohead=1) if 0 else None
    with lwk(s,k),s.at(x,y,0,k):
        for (fx,fy),hx in(((-46,0),-26),((50,0),22)): A=(hx,-220); kn=ik(*A,fx,fy-20,max(118,.505*math.hypot(fx-A[0],fy-20-A[1])),1); s.limb([A,lp2(A,kn,.5),kn],[24,20,24],LEG,7); s.limb([kn,lp2(kn,(fx,fy-20),.5),(fx,fy-12)],[24,18,20],LEG,7); s.ell(kn[0],kn[1],15,15,LEG,6.5); s.shape([(fx-24,fy-30),(fx-28,fy+2),(fx+44,fy+5),(fx+86,fy+1),(fx+70,fy-16),(fx+22,fy-36)],BLKH,8); s.shape([(fx-24,fy-34),(fx-22,fy-14),(fx+24,fy-18),(fx+20,fy-40)],WHT,6.5)
        with s.at(0,-290):
            Q=[(20,-176),(-50,-176),(-104,-120),(-112,-30),(-104,70),(-128,196),(-70,176),(-40,204),(0,150),(44,196),(74,178),(72,60),(84,-40),(72,-130)]; s.shape(Q,CT,0)
            with s.inside(Q): s.shape([(-160,-200,1),(-66,-200,1),(-72,-60),(-60,80),(-70,240,1),(-160,240,1)],CTD,0); s.line([(40,-150),(56,-60),(40,60),(34,190)],6,0,0); [s.ell(62-abs(q_-1)*3,-96+q_*52,9,9,GLD,5.5) for q_ in range(4)]; s.shape([(-120,28),(0,44),(100,24),(100,46),(0,66),(-120,50)],BLKH,5.5)
            s.shape(Q,None,8); hx,hy=px,-285; s.limb([(16,-146),(40,-196),(30,-236),(px*.35,-262),(px+34,-274)],[74,60,50,44,46],PNK,8); [s.line([(40+q*2,-184-q*16),(4+q*2,-196-q*16)],5,1,1,c='#cf7570') for q in range(3)]
            s.shape([(-46,-160),(-60,-190),(-24,-186),(-14,-214),(18,-190),(44,-208),(56,-180),(92,-178),(82,-150),(96,-126),(60,-128),(40,-106),(18,-128),(-10,-116),(-24,-138),(-54,-132)],WHT,7)
            with s.at(px,hy,-ha,-1,1): shead(s,{**SQ_,'e':e,'up':up,'op':op,'br':br},8.)
def stw(i,per=26.,A=96,l=70):
    """three steps for the length of a bus"""
    o=[]
    for j in(0,1):
        u=((i/per)+j*.5)%1
        if u<.5: a=A*(1-4*u); h=0
        else: a=A*(-1+4*(u-.5)); h=l*math.sin((u-.5)*2*math.pi)
        o.append((a,-h))
    return tuple(o),10*abs(math.cos(i/per*6.283))
def ftail(s,x,y,t,n=26,c=('#f49ab0','#ffd0dc','#e87a98'),k=1.,seed=3,w=150):
    """what's left of a ticket"""
    r=random.Random(seed)
    for q in range(n):
        a,v=r.uniform(-1,1),r.uniform(.5,1.2); u=t*v; X=x+a*w*min(1,u*2.2)+22*math.sin(u*6+q); Y=y-70*r.random()*math.sin(min(1,u*2)*3.14)+420*u*u*.8+60*u; s.shape([(X+7*k*math.cos(t*9+q+b),Y+7*k*math.sin(t*9+q+b),1) for b in(0,1.57,3.14,4.71)],r.choice(c),3.6)
def c2():
    d=640; ARR=150; BND=162; FRT=206; ASK=226; SRCH=292; STEP=13; N9=7; HATU=SRCH+N9*STEP+10; SHOW=HATU+16; TKC=452; EAT=512; CNF=540; PNT=586
    THINGS=('sand','marble','yoyo','sock','comb','music','frog')
    def f(i):
        i=ST(i); sp=i*22.
        if i<FRT: # clack, clack, clack go his shoes
            x=lerp9(2560,SX[0]+690,min(1.,i/float(ARR))) ; wk=i<ARR; ft,dy=stw(i) if wk else (((-46,0),(50,0)),0); b_=S((i-BND)/14.); c=C(gl(i,(0,2300),(ARR,820),(BND,760),(FRT,700)),gl(i,(0,600),(ARR,600),(FRT,590)),gl(i,(0,1.),(ARR,1.05),(FRT,1.25))); G=inside(c,i,1.,sp,CLOUDS)
            def SK(s): stk(s,x,FL+34,1.05,-1,feet=ft,dy=dy,h=(lerp9(170,232,b_)+(16*math.sin(i/13.*6.283) if wk else 0),lerp9(-590,-470,b_)),ha=lerp9(0,24,b_),e=(.7,.2+.3*b_),up=.35,br=6*b_,sw=14*math.sin(i*.24)*wk,al=((-70+90*math.sin(i/26.*6.283),-300),'fist',90) if wk else ((-40,-300),'fist',90),ar=((60-90*math.sin(i/26.*6.283),-300),'fist',90) if wk else ((20,-300),'fist',90),sac=.15+.15*math.sin(i*.5)*wk)
            def fo(s): # as he comes past, they look somewhere else
                night(s,i,look=None)
            sh_=S((i-60)/50.); 
            def B(s): boy(s,SX[0]+18,SY+4,PK*.98,1,tx=.6,dy=20,feet=((-20,52),(46,50)),es=1.05+.1*b_,e=(.9,-.1-.5*b_),up=blk(i,40,96,176,up=0),m='tight' if b_<.5 else 'wob',hat=(0,2+14*sh_-12*b_,0),hy=20*sh_-14*b_,ring=1,br=(8,-4),r=-4*b_,al=((-90,6),'open',95),ar=((60,10),'open',110,-1))
            return pic(G,c.L(lambda s:(poles(s,[3000]),fo(s),straps(s,range(200,3400,240),8*math.sin(i*.11))),AM),c.L(B,AM),c.L(SK,AM),vign(.32))
        if i<SRCH or TKC<=i<CNF: # from down here
            c=C(960,540); G=np.empty((H,W,3),np.uint8); c0=C(1100,560,1.); G=c0.bg('skyn',.05,-160,-160,1.25); c0.cut(G,'tufn',1.,0,0,1.); G=np.ascontiguousarray(cv2.GaussianBlur(G,(0,0),5)); 
            j=i-FRT; dn=pop9(j/14.) if i<TKC else 1.; bl9=blk(i,FRT+20,FRT+46,FRT+70,TKC+10,TKC+44,up=.35); hn=pop9((i-ASK)/12.) if i<SRCH else 0; tl=8*math.sin(max(0,i-ASK-26)*.35)*(ASK+26<=i<ASK+50)
            if i<TKC:
                def F(s):
                    sfront(s,960+10*math.sin(i*.07),lerp9(60,390,dn),1.72,e=(.0,.75),up=bl9,br=4,sac=.1+.1*math.sin(i*.2),r=tl*.5)
                    if hn>0:
                        X,Y=1330,lerp9(1400,850,hn)+8*abs(math.sin((i-ASK-20)*.5))*(i>ASK+20)*(i<ASK+44)*2.
                        with s.at(X,Y,-24,2.6): [s.shape([(-20,-8+q*22),(30,-20+q*24),(104-abs(q)*10,-26+q*34),(100-abs(q)*10,-8+q*32),(34,8+q*20),(-10,10+q*16)],'#5a5f7a',4.2) for q in(-1,1,0)]; s.limb([(-14,4),(-90,60),(-200,120)],[70,80,92],CT,5); s.shape([(-28,-36),(4,-26),(-14,44),(-48,30)],GLD,4.4)
                    boyb(s,560,1520,2.0,1,tx=.2,hat=(0,0,4),hr=4)
                return pic(G,F,vign(.42))
            # it says sun. it isn't
            j=i-TKC; up_=pop9(j/12.); cl=[EAT,EAT+7,EAT+14,EAT+20]; oo=max([20*S((i-t+5)/3.)*(i<t) for t in cl]+[0]) if i>EAT-6 else 0; near=S((i-EAT+12)/8.); shk=max([math.exp(-(i-t)*.5)*(i>=t) for t in cl])
            def F(s):
                X,Y=lerp9(700,740,near),lerp9(1400,660,up_)+10*shk; r=-8+3*math.sin(i*.2)*(1-near)
                with s.at(X,Y,r,4.6): 
                    s.shape(qd((-70,-40),(70,-40),(70,40),(-70,40)),'#f49ab0',4); s.line([(34,-40),(34,40)],2.4,0,0,c='#a84a68'); icon(s,52,0,.44,'house','#a84a68'); s.ell(-18,-2,17,17,'#ffe08a',3); [s.line([(-18+math.cos(a)*22,-2+math.sin(a)*22),(-18+math.cos(a)*30,-2+math.sin(a)*30)],3.4,0,0,c='#ffe08a') for a in np.linspace(0,6.283,9)[:-1]]
                    for q,t in enumerate(cl): i>=t and s.ell((62,30,-30,-60)[q],(-34,26,-30,30)[q],15,14,'#6a4438',3)
                hp=[(X+4.6*a+.6*b,Y+4.6*b-.6*a) for a,b in((62,-34),(30,26),(-30,-30),(-60,30))]; tp=(X+330+30*math.sin(i*.13),Y-330+16*math.sin(i*.17))
                for q,t in enumerate(cl):
                    if i>=t-4: tp=hp[q]
                a9=math.radians(lerp9(128,138,near)); L9=350*1.75; HX,HY=tp[0]-L9*math.cos(a9),tp[1]-L9*math.sin(a9)
                with s.at(HX,HY,math.degrees(a9),1.75,-1.75): shead(s,{**SQ_,'e':(.7,.4),'up':.3 if i<TKC+34 else .12,'op':oo,'br':10*S((i-TKC-34)/6.),'cap':1},5.)
                with s.at(X-250,Y+190,-40,2.5): s.limb([(-14,4),(-60,80),(-120,220)],[70,80,92],CT,5); [s.shape([(-20,-8+q*22),(30,-20+q*24),(84-abs(q)*10,-26+q*34),(80-abs(q)*10,-8+q*32),(34,8+q*20),(-10,10+q*16)],'#5a5f7a',4.2) for q in(-1,1,0)]
                [burst(s,X+(280,130,-130,-270)[q],Y+(-150,120,-140,130)[q],50+16*(i-t),110+24*(i-t),8,q,10*(1-(i-t)/6.),'#fff6dc') for q,t in enumerate(cl) if 0<=i-t<6]
            return pic(G,F,vign(.4))
        # it must be here somewhere
        j=i-SRCH; n=min(N9-1,max(0,j)//STEP); u=(j%STEP)/float(STEP); srch=i<HATU-10; hu=S((i-HATU)/8.); c=C(SX[0]+215,600,1.45); G=inside(c,i,1.,sp,CLOUDS); fin=i>=CNF; g9=S((i-CNF-10)/12.); pn=S((i-PNT)/8.)
        def IT(s,w,x,y,r):
            with s.at(x,y,r,1.25):
                if w=='sand': s.shape([(-44,16,1),(0,-34,1),(44,16,1)],'#f2dcae',7); s.shape([(-46,16,1),(46,16,1),(40,26),(20,20),(0,30),(-20,20),(-40,28)],'#7fc06a',5.5); s.shape(qd((-44,28),(44,28),(44,40),(-44,40)),'#f2dcae',7)
                if w=='marble': [s.ell(-22+q*24,6*(q%2),13,13,('#7fb0d8','#e8604a','#8fd0a0')[q],6) for q in range(3)]
                if w=='yoyo': s.line([(0,-90),(4,-10)],4,0,0,c='#fffaf0'); s.ell(4,14,26,26,'#e8604a',7); s.ell(4,14,9,9,'#ffe08a',5)
                if w=='sock': s.shape([(-16,-44,1),(16,-44,1),(16,6),(34,24),(26,42),(-10,38),(-18,10)],'#8fb0d8',7); s.line([(-16,-28),(16,-28)],6,0,0,c='#fffaf0')
                if w=='comb': s.shape(qd((-44,-14),(44,-14),(44,2),(-44,2)),'#c86a8a',6); [s.line([(-38+q*10,2),(-38+q*10,20)],4.5,0,0) for q in range(8)]
                if w=='music': s.shape(qd((-30,-42),(30,-42),(30,42),(-30,42)),'#fffaf0',7); [s.line([(-22,-24+q*18),(22,-24+q*18)],3,0,0) for q in range(4)]; s.ell(-8,4,6,5,INK,0); s.line([(-3,4),(-3,-20)],3.4,0,0)
                if w=='frog': s.shape([(-40,20),(-30,-14),(0,-24),(30,-14),(40,20),(0,30)],'#7fc06a',7); [s.ell(q*16,-22,11,11,WHT,5) for q in(-1,1)]; [s.ell(q*16,-22,4,4,INK,0) for q in(-1,1)]; s.line([(-16,4),(0,10),(16,4)],5,1,1)
        fly=[(q,j-q*STEP-6) for q in range(N9)]
        def B(s):
            bx,by,k=SX[0]+18,SY+4,PK*.98; sd=1 if n%2==0 else -1
            if srch:
                pl=math.sin(min(1.,u*1.6)*3.14); A=((sd*lerp9(66,150,pl),lerp9(-6,-150,pl)),'fist',-60 if sd>0 else -120,sd); q=dict(tx=.35*sd,es=1.05,e=(.6*sd,.5-.9*pl),up=0,br=(8,-6),m='wob',hat=(4*sd,2,5*sd),hr=4*sd,r=3*sd,**({'ar':A,'al':((-60,-6),'fist',100)} if sd>0 else {'al':A,'ar':((60,-6),'fist',80,-1)}))
            elif i<SHOW+4 or i<TKC: q=dict(tx=.2,es=1.05,e=(0,-.7) if i<SHOW else (.5,-.4),up=0 if i<SHOW+10 else .15,m='o' if i<HATU else 'smile' if i>SHOW+4 else 'flat',mo=.5,br=(8,0),hat=(-10-40*hu,-6-130*hu,-24*hu),al=((lerp9(-80,-104,hu),lerp9(-10,-250,hu)),'fist',-100,-1),ar=((90,-6),'open',85),hr=0)
            else: q=dict(tx=.6,es=1.12-.1*g9,e=(.7,lerp9(-.5,.5,g9)) if pn<.4 else (.9,-.2),up=blk(i,CNF+8,CNF+18,up=.0+.25*g9),m='smile' if i<CNF+10 else 'sad' if pn<.4 else 'wob',br=(4+6*g9,-10*g9),hat=(0,2+6*g9,0),hy=8*g9,al=((-90,6),'open',95),ar=((60,10),'open',110,-1),ts=0)
            boy(s,bx,by,k,1,dy=20,feet=((-20,52),(46,50)),ring=1,nohat=0,**q)
            if HATU+2<=i<TKC: u_=S((i-SHOW-6)/8.); tick(s,bx+k*lerp9(8,120,0),by-k*(330-0*u_)+10*math.sin(i*.6)*(i>SHOW+8)*(i<SHOW+30),-6,1.5)
            for q_,t in fly:
                if 0<=t<26: sg=1 if q_%2==0 else -1; IT(s,THINGS[q_],bx+k*(sg*(150+9*t)),by-k*(240)-22*t+1.7*t*t,sg*t*14)
            fin and ftail(s,bx+40,by-560,(i-CNF)/46.,34)
        def SK(s): # just his nose, and later his finger
            hx,hy=SX[0]+400-1.05*lerp9(232,240,0),FL+34-1.05*470; bobb=6*math.sin(i*.1)
            stk(s,SX[0]+720,FL+34,1.05,-1,h=(lerp9(196,150,pn),lerp9(-500,-560,pn)+bobb),ha=lerp9(20,0,pn),e=(.7,.5),up=blk(i,SRCH+30,SRCH+80,CNF+20,up=.35),br=6+8*fin,al=None,ar=((-230,-430),'point',180,1,1) if pn>.05 else ((60,-420),'flat',-8) if i<TKC else ((40,-330),'fist',80),sac=.2)
        return pic(G,c.L(lambda s:(seat(s,SX[0],SY,1.16),night(s,i,look=-1,skip=(4,5,6))),AM),c.L(B,AM),c.L(SK,AM),vign(.34))
    return d,f
SHOTS=[c1,c2]
