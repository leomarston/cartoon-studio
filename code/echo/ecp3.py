"""THE ECHO c: the job"""
from ecb import *
from ecb import _pc
from ecp1 import snk9,lerp9,callp,gone9,away,umb
from ecp2 import *
from ecp2 import key_,pl9,chair_,things,netc,sm9_,lp2
YP=CGY+190
def bgc(i,G,c,s,e=(.6,.1,.35),sip=0.,me=None,mm_='smile',mR=(-120,-120),bk=(60,),hand=None):
    """everybody who only watches"""
    things(i)(s); chair_(i,e,sip,bk=bk)(s) if hand is None else snk9(1080,CGY-6-468,i,e,hand,'fist',K=.40,flip=-1,ha=-40,bk=bk)(s); deckc(s,2650,YP+4,1.45); marm(s,2624,YP-60,.98,1,i,me or dict(px=-.7,py=-.1,up=.3),mm_,R=mR,r=10,down=.4,feet=((60,-30),(120,-46)))
def inc(i,a,b,P1,k=.62,h=240,P0=(420,640),k0=.12): t=max(0.,min(1.,(i-a)/float(b-a))); x,y=arcp(t**.9,P0,P1,h); return x,y,k0+(k-k0)*t
def outg(i,a,b,P0,k=.62,h=170,P1=(330,720),k1=.10): t=max(0.,min(1.,(i-a)/float(b-a)))**.85; x,y=arcp(t,P0,P1,h); return x,y,k+(k1-k)*t
def ballin(s,kind,i,a,b,P1,**q):
    if a<=i<b: x,y,k=inc(i,a,b,P1,**q); u,v,_=inc(i-2,a,b,P1,**q); fly9(s,kind,((x,y),(u,v)),k,i,i*13)
def ballout(s,kind,i,a,b,P0,**q):
    if a<=i<b: x,y,k=outg(i,a,b,P0,**q); u,v,_=outg(i-2,a,b,P0,**q); fly9(s,kind,((x,y),(u,v)),k,i,-i*17)
def c1():
    """the dog"""
    d=250; H1,H2,H3=50,104,160; X=1640
    def f(i):
        i=tw(i); c=C(gl(i,(0,1520),(H3-8,1500),(H3+16,1240),(d,1200)),gl(i,(0,960),(d,950)),gl(i,(0,1.0),(H3-10,1.12),(H3+16,.86),(d,.86))); G=crt(c); sw=5*math.sin(i*.3)
        RD=dict(RDY); RD['rot']=RDY['rot']+sw*(i<H1); OUCH=kp(l=(-150,-300,60),r=(150,-300,0),lh='open',rh='fist',f=FW,dy=0,rot=-12,hr=-10,ra=60,sp=2.); 
        p=key_(i,(0,RD),(H1,OUCH),(H1+22,RDY),(H2-16,BACK),(H2-9,HIT),(H2-4,FOLW),(H2,dict(OUCH,hr=-4)),(H2+24,RDY),(H3-24,BACK),(H3-2,HIT),(H3+5,FOLW),(H3+30,STD)); 
        e=ey(.9,-.1,.15) if i<H1 else ey(0,0,.98) if i<H1+16 else ey(.9,.5,.0) if i<H1+22 else ey(.9,-.2,.1) if i<H2-10 else ey(.7,-.3,.3) if i<H2 else ey(.4,-.9,0) if i<H2+22 else ey(.9,-.1,.25) if i<H3-24 else ey(0,0,.98) if i<H3+12 else ey(.8,-.2,.55) if i<H3+22 else ey(.8,-.3,.02)
        m=P(MH,eyes=e,x=dict(m='tight' if i<H1 or H1+22<=i<H2 or H2+24<=i<H3+12 else 'wob' if i<H3 else 'o' if i<H3+34 else 'smile',br=(4,-10) if H2+24<=i<H3 else (0,0),cheek=.9 if i>=H3+34 else 0)); fn,M_,m2,C9=pl9(X,YP,.5,p,m); h=m2['head']; NS=M_.w(h['x']+170*1,h['y']+140); AN=M_.w(h['x']-150,h['y']-150)
        def F(s):
            bgc(i,G,c,s,(-.7,-.1,.35) if (i//26)%2 else (.6,.0,.35),me=dict(px=-.7,py=-.1,up=.3 if i<H3 else .1),mm_='smile' if i<H3+10 or i>H3+50 else 'o',bk=(80,190)); netc(s); shg(s,X,YP+4,190); fn(s)
            if H2<=i<H3+70 or i>=H3: i>=H2 and bark(s,AN[0],AN[1],.5,20,i)              # it stays there
            ballin(s,'bark',i,H1-24,H1,NS); ballin(s,'bark',i,H2-24,H2,AN); ballin(s,'bark',i,H3-24,H3,C9)
            if H1<=i<H1+34: j=i-H1; bark(s,NS[0]-4,NS[1]+(0 if j<18 else (j-18)**2*2.6),.62,10,i)
            tick9(s,*NS,(i-H1)/10.,1.1); tick9(s,*AN,(i-H2)/10.,1.); tick9(s,C9[0],C9[1],(i-H3)/12.,1.8,n=11,c='#fffaf0' if i<H3+3 else INK_)
            ballout(s,'bark',i,H3,H3+50,C9)
        z=shake(i,H3,14); w=shake(i,H1,8); return pic(G,c.L(F),vign(.14),sh=(z[0]+w[0],z[1]+w[1]))
    return d,f
def farmc(c,q=''): G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.2,-300,60,.9); c.cut(G,'farm',1.,0,0,1.); return G
def c1b():
    """down there a dog gets its bark back"""
    d=124; HT=44
    def f(i):
        i=tw(i); c=C(960,870,gl(i,(0,1.12),(d,1.24))); G=farmc(c); DX,DY=900,1240; j=i-HT; o=S((i-10)/4.)*(1-S((i-22)/4.)) if i<HT-6 else S((i-HT+6)/4.)*(1-S(j/3.)) if j<14 else max([math.exp(-(j-b)/3.5)*(j>=b) for b in(24,40,56)]+[0]); sq=.5*math.exp(-j/5.)*math.cos(j*.8) if j>=0 else 0; hp=max([24*math.sin(math.pi*min(1,(j-b)/8.)) if 0<=j-b<8 else 0 for b in(24,40,56)]+[0]); tg=(DX+190,DY-250)
        def F(s):
            shg(s,DX-10,DY+2,140,16); dog(s,DX,DY-hp,1.12*(1),1,i,dict(px=.7,py=-.4,up=.15) if i<HT else dict(px=0,py=0,up=.98) if j<10 else dict(px=.2,py=.2,up=0) if j<22 else dict(px=.6,py=-.3,up=.1),o,ear=max(o,0)*.8+.3*(j<14)*(j>=0),wag=1 if j>14 else 0,brow=5 if i<HT else 0,r=-3*sq)
            if 11<=i<22 and i%6<4: [s.line([(DX+230+q*8,DY-240+q*30),(DX+274+q*8,DY-250+q*40)],7,1,1) for q in(-1,0,1)]
            if HT-24<=i<HT: t=(i-HT+24)/24.; x,y=arcp(t,(2050,200),tg,120); u,v=arcp(t-.09,(2050,200),tg,120); fly9(s,'bark',((x,y),(u,v)),.3+.3*t,i,i*12)
            [ (lambda jj:bark(s,DX+250+jj*13,DY-260-hp-jj*5,.25+.55*S(jj/5.),jj*9,i))(j-b) for b in(24,40,56) if 0<=j-b<15]
        return pic(G,c.L(F),vign(.14))
    return d,f
def spiral(s,M_,i,n,w=11,ph=0.,part=0):
    """thread, round and round him. part 0: behind, 1: in front"""
    for q in range(int(n)):
        y0=-70-q*34; r_=118-(q>6)*16-(q>9)*20; A=np.linspace(math.pi,2*math.pi,9) if part==0 else np.linspace(0,math.pi,9); P_=[u9(M_,math.cos(a)*r_,y0+math.sin(a)*22-(a/math.pi)*17) for a in A]; thread(s,P_,w)
def c2():
    """he practises: the bell, the kettle, the cuckoo clock"""
    A,B_=132,276; d=420
    def f(i):
        i=tw(i); X=1560; j=i; c=C(1440,960,gl(i,(0,.94),(A-2,1.0)) if i<A else gl(i,(A,1.02),(B_-2,1.10)) if i<B_ else gl(i,(B_,.98),(d,1.12))); G=crt(c); sh_=(0,0)
        if i<A:
            HB,TH=30,96; j=i-HB; sp=j*.62
            if i<HB: p=key_(i,(0,RDY),(HB-14,BACK)); X_=X
            elif i<TH: p=kp(l=(-170,-420,150),r=(170,-420,20),lh='open',rh='fist',f=((790+26*math.sin(sp),1085,0,0),(1010+26*math.sin(sp),1085,0,0)),rot=9*math.sin(sp),ra=40); X_=X+min(60,j*8)*math.exp(-j/20.)
            else: p=key_(i,(TH-1,kp(l=(-120,-260,60),r=(-150,-300,120),lh='open',rh='open',f=FW,rot=-16,dy=20,ra=150)),(TH+4,kp(l=(-160,-240,60),r=(250,-330,-10),lh='open',rh='open',f=((740,1085,0,0),(1060,1085,0,0)),rot=20,dy=14,ra=150,sp=3.)),(TH+26,STD)); X_=X
            m=P(MH,eyes=ey(.9,-.1,.1) if i<HB else ey(.6*math.cos(sp),.7,0) if i<TH else ey(.8,-.1,.15),x=dict(m='tight' if i<HB or TH<=i<TH+16 else 'wob' if i<TH else 'smile')); fn,M_,m2,C9=pl9(X_,YP,.5,p,m,rk=1 if not(TH-6<=i<TH+26) else 0)
            RY=YP-lerp9(430,lerp9(230,250,.5+.5*math.sin(j*.2)),S(j/8.)); RX=X_+46*math.cos(sp); tilt=18*math.sin(sp)
            def ring(s,part): 
                A_=np.linspace(math.pi,2*math.pi,15) if part==0 else np.linspace(0,math.pi,15); P_=[(RX+math.cos(a)*190,RY+math.sin(a)*46+math.cos(a)*tilt) for a in A_]; s.line(P_,50,0,0); s.line(P_,34,0,0,c='#f2c23c'); part and s.line([(RX+math.cos(a)*180,RY-6+math.sin(a)*42+math.cos(a)*tilt) for a in np.linspace(1.6,2.4,6)],6,1,1,c='#fff0b0')
            def F(s):
                bgc(i,G,c,s,(.6,.1,.3) if i<TH else (-.7,-.1,.35)); netc(s); shg(s,X_,YP+4,190); HB<=i<TH and ring(s,0); fn(s); HB<=i<TH and (ring(s,1),M_.sl(s,m2['ar'])); ballin(s,'dong',i,4,HB,(X-20,YP-400),k=1.2,h=300); tick9(s,X,YP-400,(i-HB)/10.,1.5)
                if TH-4<=i<TH+5: q=S((i-TH+4)/8.); dong(s,X_+190-420*q,YP-320,1.1,i*20,i)
                ballout(s,'dong',i,TH+5,TH+36,(X-240,YP-330),k=1.1)
        elif i<B_:
            j=i-A; WR,PL,FRE=22,86,112; n=min(12,max(0,(j-WR)*.24)) if j<PL else max(0,12-(j-PL)*.46); spin=j>=PL and j<FRE; dz=S((j-FRE)/8.); fl=-1 if not spin or (j//3)%2 else 1
            p=key_(j,(0,RDY),(WR-10,BACK),(WR-2,HIT),(WR+4,dict(STD,l=(-60,-200,60),r=(60,-200,60),rh='rest',ra=0)),(FRE,kp(l=(-150,-260,150),r=(150,-260,20),lh='open',rh='open',f=FW,rot=0))); p=dict(p); p['rot']=p['rot']+(6*math.sin(j*.8) if WR+10<j<PL else 14*math.sin(j*.35)*dz); X_=X+(30*math.sin(j*.35)*dz)
            m=P(MH,eyes=ey(.9,-.1,.1) if j<WR else ey(.6,.8,.0) if j<PL else ey(math.cos(j*.9)*.8,math.sin(j*.9)*.8,0),x=dict(m='tight' if j<WR else 'o' if j<WR+18 else 'wob')); fn,M_,m2,C9=pl9(X_,YP,.5,p,m,fl,rk=1 if j<WR+4 else 0); T1=u9(M_,-118,-90-n*34)
            def F(s):
                bgc(i,G,c,s,(.6,.1,.3) if j<PL-20 else (.6,.3,.15),hand=(1176+14*math.sin(j*.9)*(j<FRE),CGY-640) if j>=PL-14 else None); netc(s); shg(s,X_,YP+4,190); 
                if WR+2<=j: rack(s,1760,YP+20,96,.92)
                WR<=j<FRE and spiral(s,M_,i,n,part=0); fn(s); 
                if WR<=j<FRE: spiral(s,M_,i,n,part=1)
                # it comes in from the left, in waves; she has the other end
                if j<PL: hd=min(1,j/float(WR)); a0=(300,640); b0=(X-40,YP-330) if j<WR else u9(M_,118 if M_.flip<0 else -118,-80-n*34); tl=max(0,(j-52)/float(PL-52)); U=np.linspace(tl,1,22); P_=[(lambda t:(lambda p9:(p9[0],p9[1]+26*math.sin(t*16-j*.6)*math.sin(math.pi*t)))(arcp(t*hd,a0,b0,170)))(t) for t in U]; tl<.97 and thread(s,P_,11)
                if j>=PL-14:                                       # she's got hold of it, from up there
                    hx,hy=1190,CGY-660; e0=u9(M_,-118*M_.flip,-80-n*34) if j<FRE else None; q=S((j-PL+14)/10.); snk9(1080,CGY-6-468,i,(-.6,.1,.3),(hx-40+18*math.sin(j*.9),hy),'fist',K=.40,flip=-1,ha=-40)(s) if 0 else None
                    if e0: thread(s,[(hx-10,hy+20)]+[(hx+(e0[0]-hx)*t,hy+20+(e0[1]-hy-20)*t+60*math.sin(math.pi*t)*(1-S((j-PL)/6.))+10*math.sin(j*1.3+t*9)) for t in np.linspace(.1,1,9)],11)
                    lh=min(9,max(0,int((j-PL)*.36))); skein(s,hx,hy+16,.4+.05*lh,j*18,i)
                if spin: [s.line([(X_+q*150,YP-120-z*90),(X_+q*190,YP-130-z*90)],7,1,1) for q in(-1,1) for z in range(4)]
                if j>=FRE: [s.ell(M_.w(m2['head']['x'],m2['head']['y'])[0]+80*math.cos(j*.3+q*2.1),M_.w(m2['head']['x'],m2['head']['y'])[1]-100+20*math.sin(j*.3+q*2.1),10,10,'#ffd860',6) for q in range(3)]
        else:
            j=i-B_; H=[26+q*18 for q in range(3)]+[78+q*11 for q in range(6)]; K9=[(0,RDY)]
            for n,h in enumerate(H): bh=n%2; K9+= [(h-(10 if n<3 else 6),dict(BACK,sp=5.) if not bh else dict(FOLW,ra=-110)),(h-1,dict(HIT)) if not bh else (h-1,dict(HIT,l=(120,-300,0),rot=10,ra=48)),(h+3,FOLW if not bh else BACK)]
            K9.append((H[-1]+14,kp(l=(-96,-250,20),r=(140,-470,-60),lh='fist',rh='fist',f=FW,ra=0,rot=-4))); p=key_(j,*K9,sp=3.5); m=P(MH,eyes=ey(.9,-.2,.15) if j<H[2] else ey(.9,-.1,.4) if j<H[-1]+8 else ey(.2,0,.3),x=dict(m='tight' if j<H[2] else 'smile',cheek=.9 if j>H[2] else 0)); fn,M_,m2,C9=pl9(X,YP,.5,p,m)
            def F(s):
                bgc(i,G,c,s,(-.7,-.1,.35) if (j//12)%2 else (.6,.0,.35),mm_='smile'); netc(s); shg(s,X,YP+4,190); fn(s)
                for n,h in enumerate(H): w9=lambda s_,x,y,k,r=0,i=0,n=n:cuck(s_,x,y,k,r,i,j=n%2); KIND['cb%d'%(n%2)]=w9; ballin(s,'cb%d'%(n%2),j,h-20,h,(X-230,YP-400+30*(n%2)),k=.75); ballout(s,'cb%d'%(n%2),j,h,h+26,(X-240,YP-400),k=.75); tick9(s,X-230,YP-390,(j-h)/8.,1.2)
            sh_=(4*(j%4<2),0) if any(0<=j-h<3 for h in H) else (0,0)
        return pic(G,c.L(F),vign(.14),sh=sh_)
    return d,f
def swoosh9(c0='#7cc8dc',c1='#fffaf0',a=0,i=0):
    """behind somebody who is very fast: nothing but stripes"""
    def mk():
        g9=random.Random(5); s=Sheet(W*2,H,(0,0,0,255)); G=np.zeros((H,W*2,3),np.uint8); G[:]=[int(c0[q:q+2],16) for q in(1,3,5)]; q=C1=[int(c1[q:q+2],16) for q in(1,3,5)]
        for _ in range(60): y=g9.randrange(0,H); h=g9.choice((3,5,9,16,26)); x=g9.randrange(0,W*2); l=g9.randrange(300,1500); u=g9.uniform(.18,.6); xs=np.arange(x,x+l)%(W*2); G[y:y+h,xs]=(G[y:y+h,xs]*(1-u)+np.array(C1)*u).astype(np.uint8)
        return cv2.blur(G,(41,3))
    A=memo(('sw9',c0,c1),mk); x=(i*150)%(W*2); return np.roll(A,x,1)[:,:W].copy()
C3Q=(('smash',58),('back',52),('horn',60),('foot',66),('all',96))
def c3():
    """he is good"""
    d=sum(q[1] for q in C3Q)
    def f(i):
        i=tw(i); q0=0; n=''; j=0; K0=0
        for a_,l in C3Q:
            if i<q0+l: n,j=a_,i-q0; break
            q0+=l
        X=1560; sh_=(0,0); FX=[]
        if n=='smash':
            H9=30; c=C(gl(j,(0,1500),(H9,1470)),gl(j,(0,960),(H9-4,720),(58,820)),1.06); p=key_(j,(0,RDY),(8,dict(RDY,dy=90,rot=0)),(16,SMU),(H9-1,SMH),(H9+5,dict(FOLW,up=60)),(H9+14,LOWH)); u=S((j-12)/10.)*(1-S((j-H9-2)/9.)); p=dict(p); p['up']=p.get('up',0)+150*u; m=P(MH,eyes=ey(.8,-.5,.05) if j<H9 else ey(0,0,.98),x=dict(m='grin' if j>H9 else 'tight')); fn,M_,m2,C9=pl9(X,YP,.5,p,m)
            def F(s): bgc(i,G,c,s,(.6,.0,.2)); netc(s); shg(s,X,YP+4,190-60*u); fn(s); ballin(s,'cowd',j,H9-24,H9,C9,k=.72,h=420); ballout(s,'cowd',j,H9,H9+22,C9,k=.72,h=-60); tick9(s,*C9,(j-H9)/10.,1.8,n=12,c='#fffaf0' if j<H9+4 else INK_)
            sh_=shake(j,H9,14)
        elif n=='back':
            H9=26; c=C(1520,930,1.24); p=key_(j,(0,RDY),(8,kp(l=(-150,-300,60),r=(130,-250,60),lh='open',rh='fist',f=FW,ra=200,rot=-6)),(H9-1,kp(l=(-170,-320,60),r=(-60,-230,160),lh='open',rh='fist',f=FW,ra=-104,rot=6,sp=2.)),(H9+16,STD)); m=P(MH,eyes=ey(-.1,.0,.45),x=dict(m='smile',cheek=.9)); fl=1; Xb=X+20; _,M_,m2=do9(Xb,YP,.5,p,m,fl); hx,hy=u9(M_,p['r'][0],p['r'][1]); a=(p['ra']+p['rot']); b=math.radians(a); C9=(hx+230*math.sin(b),hy-230*math.cos(b))
            def F(s): bgc(i,G,c,s,(-.7,.0,.2)); netc(s); shg(s,Xb,YP+4,190); rack(s,hx,hy,a,.92); him9(M_,m2,p['f'],post=lambda s:hband(s,m2,M_))(s); ballin(s,'cock',j,H9-22,H9,C9,k=.6,h=200); ballout(s,'cock',j,H9,H9+22,C9,k=.6); tick9(s,*C9,(j-H9)/10.,1.5,n=10)
            sh_=shake(j,H9,8)
        elif n=='horn':
            H9=30; c=C(1480,900,1.16); p=key_(j,(0,RDY),(12,kp(l=(-110,-240,60),r=(110,-240,60),lh='fist',rh='fist',f=FW,rot=-18,hr=-14,ra=140,dy=20)),(H9-1,kp(l=(-150,-300,60),r=(150,-260,60),lh='fist',rh='fist',f=FW,rot=22,hr=22,ra=130,sp=2.)),(H9+14,kp(l=(-150,-300,60),r=(150,-260,60),lh='fist',rh='fist',f=FW,rot=4,hr=0,ra=130))); m=P(MH,eyes=ey(.8,-.4,.1) if j<H9-6 else ey(0,0,.98) if j<H9+8 else ey(.8,-.2,.3),x=dict(m='tight' if j<H9+8 else 'smile',cheek=.8)); fn,M_,m2,C9=pl9(X,YP,.5,p,m); h=m2['head']; C9=M_.w(h['x']+60,h['y']-190)
            def F(s): bgc(i,G,c,s,(-.6,.0,.2)); netc(s); shg(s,X,YP+4,190); fn(s); ballin(s,'choo',j,H9-24,H9,C9,k=.62,h=160); ballout(s,'choo',j,H9,H9+24,C9,k=.62); tick9(s,*C9,(j-H9)/10.,1.7,n=11,c='#fffaf0' if j<H9+4 else INK_)
            sh_=shake(j,H9,10)
        elif n=='foot':
            H1,H2=22,46; c=C(2330,1040,1.12); kk=max(S((j-H1+5)/4.)*(1-S((j-H1-4)/6.)),S((j-H2+5)/4.)*(1-S((j-H2-4)/6.))); p=None
            M_=Mo(2280,YP-14,.5,34,-1,205); m=P(MH,head=dict(r=-24),eyes=ey(0,0,.98) if not(H2<=j) else ey(.7,.2,.4),x=dict(m='smile',cheek=.9)); m=pose(m,hs(M_,-70,-300+205*0,60,'rest',-1),hs(M_,140,-330,-20,'pinch',1)); cx,cy=u9(M_,140,-330); FT9=(2000-60*kk,YP-150-190*kk)
            def F(s):
                things(i)(s); netc(s); deckc(s,2720,YP+4,1.45); marm(s,2694,YP-60,.98,1,i,dict(px=-.7,py=.1,up=.05 if j>H1 else .3),'o' if j>H1 else 'smile',r=10,down=.4,R=(-120,-120),feet=((60,-30),(120,-46))); shg(s,2240,YP+4,260); deckc(s,2300,YP+4,1.45)
                sitl(M_,m,kn=((230,250+40*kk),(280,210)),ft=((330+40*kk,40+230*kk,-60*kk),(330,0,0)),post=lambda s:(hband(s,m,M_),cup(s,cx,cy+36,.42,'#d9604c',steam=i)),arms=('ar',))(s)
                q=u9(M_,370,-330); C9=(q[0]-20,q[1]+40); [ (ballin(s,kd,j,h-20,h,C9,k=.6,h=200),ballout(s,kd,j,h,h+20,C9,k=.6),tick9(s,*C9,(j-h)/9.,1.3)) for kd,h in(('achoo',H1),('bark',H2))]
        else:
            EN=66; c=C(1560,930,gl(j,(0,1.3),(EN,1.34),(EN+6,1.0),(96,1.02))) ; m=P(MH,eyes=ey(.9*math.sin(j*1.1),-.2,.0) if j<EN else ey(.2,0,.35),x=dict(m='grin',cheek=1.)); 
            if j<EN:
                a9=[(math.sin(j*.9+q*2.1),math.cos(j*1.1+q*2.1)) for q in range(5)]; p=kp(l=(-150,-300,60),r=(180*a9[0][0],-330-120*a9[0][1],0),lh='open',rh='fist',f=((790+20*math.sin(j),1085,0,0),(1010+20*math.sin(j),1085,0,0)),rot=10*math.sin(j*.9),ra=90*a9[0][0]); fn,M_,m2,C9=pl9(X,YP,.5,p,m,-1 if (j//8)%2 else 1)
                def F(s):
                    for q in range(1,5): # four more of his arms: he's faster than one can look
                        sx,sy=u9(M_,70,-250); hx,hy=X+a9[q][0]*230,YP-330-150*a9[q][1]; s.line([(sx,sy),((sx+hx)/2+20*a9[q][1],(sy+hy)/2-20),(hx,hy)],46,0,0); s.line([(sx,sy),((sx+hx)/2+20*a9[q][1],(sy+hy)/2-20),(hx,hy)],32,0,0,c='#e2553d'); rack(s,hx,hy,80*a9[q][0]+(180 if a9[q][1]<-.5 else 0),.9)
                    fn(s)
                    for q in range(9): t=((j*1.0+q*7)%22)/22.; kd=('bark','cuck','cock','cowd','achoo','wah','dong','skein','hart')[q]; an=q*.7+((j+q*7)//22)*1.9; r1=300; A_=(X+math.cos(an)*1500,YP-330+math.sin(an)*900); B1=(X+math.cos(an)*r1,YP-330+math.sin(an)*r1); x,y=arcp(t*2 if t<.5 else 2-t*2,A_,B1,60); KIND[kd](s,x,y,.62 if kd!='dong' else .5,j*20+q*40,i=i); .46<t<.6 and tick9(s,*B1,(t-.46)/.14,1.2)
            else:
                p=key_(j,(EN-1,RDY),(EN,kp(l=(-170,-420,150),r=(190,-470,-50),lh='open',rh='fist',f=((760,1085,0,0),(1060,1085,0,0)),dy=70,rot=-8,ra=10,sp=3.))); fn,M_,m2,C9=pl9(X,YP,.5,p,m); clp=abs(math.sin(j*.6))
                def F(s): things(i)(s); chair_(i,(0,.1,.5),bk=())(s); deckc(s,2300,YP+4,1.45); marm(s,2274,YP-60,.98,1,i,dict(px=-.7,py=-.1,up=0),'smile',R=(-60+60*clp,-180),r=10,down=.4,feet=((60,-30),(120,-46))); netc(s); shg(s,X,YP+4,230); fn(s); [s.line([(X+math.cos(a)*r9,YP-330+math.sin(a)*r9*.9),(X+math.cos(a)*(r9+60),YP-330+math.sin(a)*(r9+60)*.9)],7,1,1,c='#fffaf0') for a in np.linspace(.2+j*.02,6.48+j*.02,15) for r9 in(360,)]
        G=crt(c) if not(n=='all' and j<66) else swoosh9('#7cc8dc','#fffaf0',0,j); return pic(G,c.L(F),vign(.14),sh=sh_)
    return d,f
C4Q=(('dog',66),('bel',62),('cow',68),('tra',72),('roo',66),('two',124))
def cowplace(c): G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.13,-100,330,.62); c.cut(G,'vale',.32,-300,330,.62); c.cut(G,'crest',1.,0,960,1.); return G
def comes(s,kind,j,h,tg,A0=(300,-420),k=.62,n=22):
    """from up there"""
    if h-n<=j<h: t=(j-h+n)/float(n); a=(tg[0]+A0[0]*3.2,tg[1]+A0[1]*1.6); x,y=arcp(t,a,tg,90); u,v=arcp(t-.1,a,tg,90); fly9(s,kind,((x,y),(u,v)),.25+(k-.25)*t,j,j*12)
def goes(s,kind,j,h,A0,D0=(260,-120),k=.8,n=26): 
    if h<=j<h+n: t=(j-h)/float(n); KIND[kind](s,A0[0]+D0[0]*S(t*1.3),A0[1]+D0[1]*S(t*1.3),(.2+(k-.2)*S(t*2.4))*(1-S((t-.86)/.14)),10*math.sin(j*.4),i=j)
def c4():
    """where they go"""
    d=sum(q[1] for q in C4Q)
    def f(i):
        i=tw(i); q0=0; n=''; j=0
        for a_,l in C4Q:
            if i<q0+l: n,j=a_,i-q0; break
            q0+=l
        sh_=(0,0); HT=16; B=30; o=S((j-HT+5)/4.)*(1-S((j-HT-1)/3.))+S((j-B)/3.)*(1-S((j-B-12)/4.)); L=[]
        if n=='dog':
            c=C(1000,870,1.2); G=farmc(c); DX,DY=900,1240; e=dict(px=.7,py=-.3,up=.1) if j<HT else dict(px=0,py=0,up=.98) if j<HT+6 else dict(px=.5,py=0,up=.1) if j<B+14 else dict(px=.5,py=.9,up=.0) if j<B+22 else dict(px=0,py=0,up=.05); F=lambda s:(shg(s,DX-10,DY+2,140,16),dog(s,DX,DY,1.12,1,i,e,o,ear=o*.6,brow=7 if j>B+12 else 0),comes(s,'dong',j,HT,(DX+190,DY-250),k=.5),goes(s,'dong',j,B,(DX+230,DY-240),(260,-60),.85))
        elif n=='bel':
            c=C(1200,740,1.06); G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.2,-200,340,.9); c.cut(G,'tower',1.,0,0,1.); a_=22*math.sin((j-2)*.23)*S(j/10.); F=lambda s:(bell9(s,1200,506,a_,1.12,1.2*math.sin((j-2)*.23+.9)),comes(s,'bark',j,HT,(1230,700)),[goes(s,'bark',j,h,(1200+q*60,860),(q*420,-80),.8,22) for h,q in((B-6,1),(B+2,-1),(B+12,1))])
        elif n=='cow':
            c=C(1660,960,1.12); G=cowplace(c); CX,CY=1500,1180; e=dict(px=.6,py=0,up=.45) if j<HT-4 else dict(px=0,py=0,up=.98) if j<HT+6 else dict(px=.4,py=0,up=.4) if j<B+16 else dict(px=.5,py=.6,up=.05); o2=S((j-B)/2.)*(1-S((j-B-6)/2.))+S((j-B-10)/2.)*(1-S((j-B-17)/3.)); o=S((j-HT+5)/4.)*(1-S((j-HT-1)/3.))+o2
            def F(s): KIND['b0']=lambda s,x,y,k,r=0,i=0:cuck(s,x+52*k,y+22*k,k,r,i,j=0); KIND['b1']=lambda s,x,y,k,r=0,i=0:cuck(s,x-52*k,y-22*k,k,r,i,j=1); shg(s,CX,CY+4,330,20); cow(s,CX,CY,1.,1,i,e,o,chew=1 if j<HT-8 else 0,brow=6 if j>B+16 else 0); comes(s,'cuck',j,HT,(CX+330,CY-300)); goes(s,'b0',j,B,(CX+390,CY-290),(220,-90),1.1); goes(s,'b1',j,B+10,(CX+390,CY-280),(220,40),1.1)
        elif n=='tra':
            c=C(gl(j,(0,1760),(72,2120)),760,.92); G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.13,-100,300,.62); c.cut(G,'vale',.8,-1200,240,.95); TX,TY=1560+8.*j,872; 
            def F(s): train(s,TX,TY,.72,i); comes(s,'cowd',j,HT,(TX-20,TY-260)); goes(s,'cowd',j,B-4,(TX-10,TY-330),(-60+0,-210),.95,40); [s.ell(TX-60-q*70-((j*6)%70),TY-300-q*30-((j*2)%30),24+q*7,20+q*6,WHT,7) for q in range(3)] if j<HT-6 else None
        elif n=='roo':
            c=C(1600,760,1.15); G=farmc(c); RX,RY=1520,930; e=dict(px=.6,py=-.3,up=.1) if j<HT else dict(px=0,py=0,up=.98) if j<HT+6 else dict(px=.5,py=0,up=.98 if j<B+14 else .0); F=lambda s:(roo(s,RX,RY,1.15,1,i,e,o,-4*o,wing=o,st9=o,brow=7 if j>B+14 else 0),comes(s,'choo',j,HT,(RX+190,RY-350),k=.4),goes(s,'choo',j,B,(RX+260,RY-360),(330,-70),.85,30),[puffs(s,RX+190,RY-390,(j-B-8)/20.,.9,'#fffaf0',5,q) for q in(1,) if 0<=j-B-8<20])
        else:
            c=C(1570,900,gl(j,(0,1.12),(124,1.24))); G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.2,-300,250,.9); c.cut(G,'tree',1.,0,0,1.); BX,BY,EX=1380,1250,1760; HT2=26; B2=56; o=S((j-HT2+5)/4.)*(1-S((j-HT2-1)/3.))+S((j-B2)/3.)*(1-S((j-B2-14)/4.)); fr=S((j-B2-2)/3.); cl=S((j-B2-20)/5.); jmp=70*math.sin(math.pi*max(0,min(1,(j-B2-3)/12.)))
            e1=dict(px=.6,py=-.4,up=.2) if j<HT2 else dict(px=0,py=0,up=.98) if j<HT2+8 else dict(px=.6,py=-.1,up=.1) if j<B2-6 else dict(px=0,py=0,up=.98) if j<B2+14 else dict(px=.6,py=.2,up=0); e2=dict(px=-.6,py=.2,up=.2) if j<B2+2 else dict(px=-.6,py=0,up=-.0)
            def F(s):
                shg(s,BX,BY+2,170,18); shg(s,EX,BY+2,150,18); badger(s,BX,BY+30,.95,1,i,e1,'o' if o>.4 else 'smile' if j<B2 else 'flat',L=(lerp9(180,34,cl),lerp9(-190,-318,cl)),R=(lerp9(-60,-34,cl),lerp9(-190,-318,cl)),down=1.); 
                if cl<.3: x,y=BX+171,BY-150; s.shape([(x-26,y-8,1),(x+30,y-8,1),(x+30,y-34,1),(x-26,y-34,1)],'#c84a6a',7); s.shape([(x-26,y-34,1),(x-34,y-62,1),(x+22,y-66,1),(x+30,y-34,1)],'#e86a8a',7); s.ell(x+2,y-46,14,14,None,11); s.ell(x+2,y-46,14,14,None,5,c='#f2c23c')
                hen9(s,EX+30*fr,BY-jmp,.95,1,i,e2,1.*fr*(j<B2+22),1 if fr>.5 else 0,r=8*fr); [s.shape([(EX+20+math.cos(q*1.9)*(60+(j-B2)*5),BY-260+math.sin(q*1.9)*(60+(j-B2)*3)+(j-B2)**1.4*.8),(EX+44+math.cos(q*1.9)*(60+(j-B2)*5),BY-270+math.sin(q*1.9)*(60+(j-B2)*3)+(j-B2)**1.4*.8),(EX+30+math.cos(q*1.9)*(60+(j-B2)*5),BY-240+math.sin(q*1.9)*(60+(j-B2)*3)+(j-B2)**1.4*.8)],'#fdf6e8',5) for q in range(6)] if B2+3<=j<B2+44 else None
                comes(s,'cock',j,HT2,(BX+10,BY-330),k=.45); goes(s,'cock',j,B2,(BX+130,BY-360),(230,-90),1.25,30)
            sh_=shake(j,B2+1,8)
        return pic(G,c.L(F,p=.8) if n=='tra' else c.L(F),vign(.14),sh=sh_)
    return d,f
def scope(s,x,y,a,k=1.):
    with s.at(x,y,a,k): s.shape([(-60,-13,1),(10,-16,1),(10,16,1),(-60,13,1)],'#c98a4a',7); s.shape([(10,-21,1),(76,-26,1),(76,26,1),(10,21,1)],'#e8b04a',7); s.line([(76,-28),(76,28)],9,0,0)
def c5():
    """a teaspoon will do"""
    d=356; SEE,DN,UP9=34,66,96; ST=126; HS=[ST+q*17 for q in range(10)]; KD=('bark','dong','cock','cowd','cuck','hart','choo','achoo','skein','bark'); DK=316
    def f(i):
        i=tw(i); c=C(gl(i,(0,1300),(DN,1300),(ST,1330),(d,1360)),gl(i,(0,900),(DN+10,1000),(d,960)),gl(i,(0,.98),(DN,.98),(ST,1.12),(DK-20,1.16),(DK+10,.86),(d,.86))); G=crt(c); X=1640; dk=S((i-DK+16)/26.); 
        if dk>0: G2=crt(c,'s'); G=cv2.addWeighted(G2,dk,G,1-dk,0)
        n1=int(gl(i,(ST,28),(HS[-1]+10,4))); n2=int(gl(i,(ST,44),(HS[-1]+10,14))); LX,LY=1230,YP+16
        j=(i%22); boy=i>=ST-8
        if not boy: p=key_(j if i<UP9 else 30,(0,RDY),(6,BACK),(12,HIT),(16,FOLW)) if i<UP9 else kp(l=(-90,-190,60),r=(100,-200,90),rh='fist',ra=150); m=P(MH,eyes=ey(.9,-.2,.2) if i<UP9 else ey(.7,.8,.1),x=dict(m='grin' if i<UP9 else 'o')); fn,M_,m2,C9=pl9(X,YP,.5,p,m)
        else:
            t9=(i-ST)/17.; q=int(max(0,t9)); u=max(0,t9-q); run=ST<=i<HS[-1]; gx=1640+60*(q%2)+260*abs(math.sin(math.pi*u))*(run) ; f_,dy=_pc.wk(i,10,80,46); fl=1 if u<.5 else -1; al_=kp(l=(60,-330,-20),r=(150,-330,-20),lh='open',rh='open',f=f_ if run else FT and ((820,1085,0,0),(980,1085,0,0)),dy=dy if run else 0,rot=8 if run else 0); fn,M_,m2,C9=pl9(gx,YP,.5,al_,P(MH,eyes=ey(.8,.1,.2) if i<HS[-1]+8 else ey(.8,-.5,.02),x=dict(m='smile' if i<DK else 'o')),fl if run else -1,rk=0)
        def F(s):
            umpc(s,1080,CGY-6,.86); n2>0 and heap(s,2150,CGY+40,1.25,240,330,n2,3,i); n1>0 and heap(s,1640,CGY+20,1.1,170,190,n1,8,i); bask(s,1360,CGY+60,1.,7,4,i)
            deckc(s,2650,YP+4,1.45); mz=i<UP9
            if mz: marm(s,2624,YP-60,.98,1,i,dict(px=-.7,py=-.1,up=.3),'smile',r=10,down=.4,R=(-120,-120),feet=((60,-30),(120,-46)))
            else: marm(s,2060,YP+10,.98,1,i,dict(px=-.8,py=.1,up=.0) if i<DK else dict(px=-.8,py=-.6,up=0),'O' if i>ST+20 else 'flat',R=(-150,-130) if i<ST+20 else (-40,-250)); shg(s,2060,YP+14,150,18)
            shg(s,M_.x,YP+4,190); fn(s)
            if i<UP9-2: h=12; ballin(s,('achoo','cuck','wah','bark')[(i//22)%4],j,-10,h,C9); ballout(s,('achoo','cuck','wah','bark')[(i//22)%4],j,h,22,C9); tick9(s,*C9,(j-h)/9.,1.3)
            # her
            cy_=CGY-6-468
            if i<DN: 
                e=(.6,.1,.35) if i<8 else (-.7,.4,.1) if i<SEE+18 else (0,.0,.45); hd=(880,cy_-250+20*(1-S((i-8)/6.))) if 8<=i<SEE+18 else None; snk9(1080,cy_,i,e,hd,'fist',K=.40,bk=(SEE+26,))(s); hd and scope(s,hd[0]-10,hd[1]-10,163)
            elif i<UP9: t=(i-DN)/22.; q9=S(t); snk9(1080-90*q9+(LX-990)*S((i-DN-20)/10.),lerp9(cy_,LY,min(1,t)**1.7),i,(-.3,.6,.3) if t<1 else (.6,-.5,.3),None,K=.40+.06*q9,r=-70*math.sin(math.pi*min(1,t)))(s)
            else:
                hit=max([math.exp(-(i-h)/2.5)*(i>=h) for h in HS]+[0]); wy=abs(max([S((i-h+8)/6.)*(i<h) for h in HS]+[0])); stp9=(LX+110,LY-250) if i<UP9+18 else (LX-150-26*hit,LY-196+26*wy-30*hit); a9=20-50*wy+70*hit if i>=UP9+18 else 0; 
                snk9(LX,LY,i,(.6,-.5,.3) if i<UP9+18 else (-.6,-.05,.45) if i<HS[-1]+12 else (0,0,.5) if i<DK else (-.7,-.6,.1),stp9,'open' if i<UP9+18 else 'fist',K=.46,ha=-150 if i>=UP9+18 else -60,bk=(HS[-1]+24,DK-6))(s)
                if i>=UP9+18: spn(s,stp9[0]-6,stp9[1]+10,-a9,.8)
                TP=(stp9[0]-8-90*math.sin(math.radians(a9)),stp9[1]-84)
                for q,h in enumerate(HS):
                    if q<4: ballin(s,KD[q],i,h-24,h,(LX-190,LY-290),k=.56,h=160)
                    else:                                                    # he throws, from the other side, over her
                        t=(i-h+20)/20.; 0<=t<1 and KIND[KD[q]](s,*arcp(t,(1700,YP-360),(LX-150,LY-300),240),.56,i*14,i=i)
                    ballout(s,KD[q],i,h,h+30,(LX-190,LY-290),k=.56,h=120); tick9(s,LX-184,LY-288,(i-h)/7.,.7,n=6)
            netc(s)
        return pic(G,c.L(F),vign(.14))
    return d,f
SHOTS=[c1,c1b,c2,c3,c4,c5]
