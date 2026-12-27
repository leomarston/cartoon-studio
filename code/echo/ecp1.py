"""THE ECHO a: every morning, until one morning"""
from ecb import *
from ecb import _pc
XM,YM=1330,1262; XS,YS=1960,1330; XT,YT=1760,1350
def gun(M_): pass
def callp(i,M_,b,t0,look=(.9,-.1)):
    """b = when it comes out. before that: air. a lot of it"""
    u=S((i-t0)/float(max(1,b-6-t0))); o=S((i-b+3)/4.)*(1-S((i-b-20)/7.)); r=10*u*(1-o)-16*o; m=P(MH,head=dict(r=r),open=92*o,eyes=ey(0,0,.98) if u>.05 and i<b+22 else ey(look[0],look[1],.2),x=dict(jaw=.35*o,cheek=.9*u*(1-o),m='tight' if o<.05 and u>.05 else 'smile' if o<.05 else None)); 
    b9=S((i-b-26)/9.); al=hs(M_,lerp9(-150-60*o,-90,b9),lerp9(-250-70*o,-190,b9),lerp9(lerp9(70,-20,u),60,b9),'rest' if u<.5 or b9>.3 else 'fist' if o<.3 else 'open',-1); ar=hs(M_,lerp9(150+60*o,92,b9),lerp9(-250-60*o,-412,b9),lerp9(lerp9(100,40,o),-20,b9),'open' if o>.3 or b9>.3 else 'rest' if u<.5 else 'fist',1); return pose(m,al,ar),u,o
def lerp9(a,b,t): return a+(b-a)*t
def snk9(X,Y,i,e=(-.6,0,.4),hand=None,hh='open',K=.46,flip=1,mouth='shut',bk=(40,120),r=0,ha=-150):
    """her. hand: where it is, in the world"""
    S_=Sn(X,Y,K,r,flip); n=blink(i,nn(eyes=dict(px=e[0],py=e[1],up=e[2]),mouth=mouth),*bk)
    def f(s): sn(s,P(n,af=S_.h(hand[0],hand[1],ha,hh,'af',1,60)) if hand else n,X,Y,K,flip,r,cosy_=False,sh=False)
    return f
def a1():
    """he comes out. he fills up. he calls"""
    d=312; B=176
    def f(i):
        i=tw(i); wk_=i<54; X=gl(i,(0,1010),(54,XM)); Y=gl(i,(0,1196),(54,YM)); c=C(gl(i,(0,1330),(B+8,1390),(B+64,2080),(d,2170)),gl(i,(0,930),(B+8,930),(B+64,900)),gl(i,(0,.82),(60,.86),(B,.98),(B+60,.80),(d,.80))); G=out9(c); mk=wr(X,Y,.52,1)
        if wk_: f_,dy=_pc.wk(i,18,64,36); M_=mk(dy,0); m=pose(P(MH,eyes=ey(.3,.1,.75),x=dict(m='wob')),hs(M_,-90,-190,60,'rest',-1),hs(M_,30+12*math.sin(i*.8),-392,-40,'open',1)); feet=f_
        elif i<104: u=S((i-56)/9.)*(1-S((i-94)/9.)); M_=mk(-16*u,0); m=pose(P(MH,head=dict(r=-10*u),eyes=ey(0,0,.98 if u>.3 else .5),open=54*u,x=dict(m='smile' if u<.2 else None)),hs(M_,-90-120*u,-190-400*u,lerp9(60,-110,u),'fist',-1),hs(M_,90+130*u,-190-410*u,lerp9(60,-70,u),'fist',1)); feet=FT
        else: M_=mk(0,0); m,u,o=callp(i,M_,B,112); M_=mk(-10*u*(1-o),0) if 0 else M_; feet=FT
        sy=1+.05*(S((i-112)/50.)*(1-S((i-B+3)/4.))); hv=S((i-B)/7.); FY=B+34
        egg_=i>=B+12; hx,hy=XT-40,YT-440; hnd=(gl(i,(120,XS-110),(140,XT-52),(B+8,XT-52),(B+20,XS-90)),gl(i,(120,YS-150),(140,YT-470),(B+8,YT-470),(B+13,YT-400),(B+22,YS-160)))
        e_=(-.7,-.1,.4) if i<B+30 else (.5,-.6,.35); sf=snk9(XS,YS,i,e_,hnd,'pinch' if 128<=i<B+13 else 'rest',bk=(30,86,B+60))
        def F(s):
            shg(s,X,Y+6,190); shg(s,XT,YT+4,150,18); shg(s,XS+10,YS+4,190,18)
            table9(s,XT,YT,i,egg=egg_); him9(M_,m,feet)(s) if 0 else mm(s,M_.x,M_.y,M_.k,M_.flip,m,feet,M_.r,dy=M_.dy,sy=sy); sf(s); 
            if 128<=i<B+12: egg9(s,hnd[0]-4,hnd[1]+84,.52,0)
            if B+12<=i<B+17: egg9(s,XT-62,YT-330+(i-B-12)*4,.52,0)
            if B<=i<FY: mx,my=mouth9(M_,m); u=(i-B)/float(FY-B); q=S(u*2.6); moo(s,mx+30+190*S(u*1.5),my+6*math.sin(i*.4)-30*S(u*1.6),.10+.80*q,8*math.sin(i*.3),.5*math.sin(i*.7)*math.exp(-(i-B)/14.),i=i)
        L=[c.L(F)]
        if i>=FY: x,y,k,t=flight(c,i,FY,d-6,XM+400,YM-420,.90,h=340,p=1.9); x0,y0,_,_=flight(c,i-2,FY,d-6,XM+400,YM-420,.90,h=340,p=1.9); L.append(lambda s:fly9(s,'moo',((x,y),(x0,y0)),k,i,10*math.sin(i*.2),w=5*k**.5+1))
        return pic(G,*L,vign(.14))
    return d,f
def a1b():
    """over there"""
    d=226; HT=92; H9=dict(p=.6,ox=470,oy=60,sc=.92); 
    def f(i):
        i=tw(i); c=C(gl(i,(0,900),(HT,1240),(d,1000)),gl(i,(0,640),(HT,560),(d,650)),gl(i,(0,.80),(HT-10,1.5),(HT+26,1.5),(d,.86))); G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.16,-60,250,.95); c.cut(G,'horn',H9['p'],H9['ox'],H9['oy'],H9['sc']); c.cut(G,'vale',.8,-900,560,.95)
        lx,ly=ledge(c,H9,-130,-40); L=[]
        if i<HT: t=i/float(HT); q=lambda j:(lambda t:(arcp(t,(250,760),(lx,ly),300)))(1-(1-max(0,j)/float(HT))**1.5); a,b=q(i),q(i-2); k=.95*(1-t)**1.2+.13; L.append(lambda s:fly9(s,'moo',(a,b),k,i,14*math.sin(i*.25)))
        else:
            j=i-HT; L.append(lambda s:tick9(s,lx,ly,j/12.,.9,c='#ffffff',r0=20)); t=j/float(d-HT); q=lambda j:(lambda t:arcp(t,(lx,ly),(-60,820),240))((max(0,j)/float(d-HT))**1.35); a,b=q(j),q(j-2); k=.13+.62*t**1.2; L.append(lambda s:fly9(s,'moo',(a,b),k,i,-14*math.sin(i*.25)))
        return pic(G,*L,vign(.14))
    return d,f
def a1c():
    """it comes back. three minutes: that's an egg"""
    d=250; HT=74; T0=20
    def f(i):
        i=tw(i); X,Y=XM+120,YM+40; c=C(gl(i,(0,1690),(d,1720)),1020,gl(i,(0,1.16),(HT,1.2),(d,1.26))); G=out9(c); M_=wr(X,Y,.52,1)(0,0); hit=i>=HT; ea=1-S((i-HT)/6.)
        g9=max(0,i-HT); sq=math.exp(-g9/7.)*math.cos(g9*.6) if hit else 0; gu=S((i-HT-26)/9.)*(1-S((i-HT-46)/9.)); m=P(MH,head=dict(r=lerp9(-2,-7,ea)+6*sq-8*gu),ear=0,eyes=ey(0,0,.98) if not hit else ey(.2,-.9,.05) if g9<24 else ey(0,0,.98) if g9<60 else ey(.8,.1,.3),open=60*gu,x=dict(m='smile' if gu<.1 else None,cheek=.9 if g9>40 else .3)); tap=6*abs(math.sin(i*.35))*(not hit)
        m=pose(m,hs(M_,-90,-190,60,'rest',-1),hs(M_,80+10*(1-ea),-492+302*(1-ea),lerp9(60,-100,ea),'open' if ea>.3 else 'rest',1)); feet=((FT[0][0],FT[0][1]),(FT[1][0],FT[1][1]-tap*3))
        sp=S((i-HT-4)/8.); up=S((i-HT-10)/8.); ov=S((i-HT-18)/9.); eg=(XT-60+136*ov,YT-330-100*up*(1-ov)+4*ov-(2 if ov<1 else 0)); hnd=(eg[0]+6,eg[1]-70) if g9>8 and g9<52 else (XT+60,YT-470+8*math.sin(i*.2)) if g9<52 else (XT+140,YT-430+40*abs(math.sin((g9-60)*.35))*(g9<92)); sf=snk9(XS+30,YS,i,(-.6,-.5,.35) if not hit else (-.6,.1,.4),hnd,'pinch',K=.50,bk=(16,HT+70)); eaten=g9>=78
        def F(s):
            shg(s,X,Y+6,190); shg(s,XT,YT+4,150,18); shg(s,XS+40,YS+4,200,18)
            table9(s,XT,YT,i,egg=not(g9>12 and hit),lit=1 if g9<40 else 0,cups=2 if ov>=1 else 1,opened=eaten); mm(s,M_.x,M_.y,M_.k,M_.flip,m,feet,M_.r,dy=0); 
            if hit and 12<g9 and ov<1: egg9(s,eg[0],eg[1]+70,.55,0)
            sf(s); (g9<=8 or g9>=52 or not hit) and spn(s,hnd[0]-6,hnd[1]+10,-20 if g9<52 else 200,.62)
            hx,hy=u9(M_,0,-462)
            if hit and g9<36: v=max(0,g9-6)*.055; hh=hy+100*S((g9-26)/9.); moo(s,lerp9(hx+30,mouth9(M_,m)[0],S((g9-24)/9.)),lerp9(hy-34*(1-sq*.4),mouth9(M_,m)[1],S((g9-24)/9.)),.62*(1-.85*S((g9-24)/10.)),0,.6*sq,i=i)
        L=[c.L(F)]
        if T0<=i<HT: t=(i-T0)/float(HT-T0); tg=c.p(*u9(M_,0,-500)); q=lambda j:(lambda t:arcp(t,ledge(c),tg,320))((max(0,j-T0)/float(HT-T0))**1.6); a,b=q(i),q(i-2); k=(.05+.57*t**1.5)*c.z; L.append(lambda s:fly9(s,'moo',(a,b),k,i,-12*math.sin(i*.25),w=5*k**.5+1))
        return pic(G,*L,vign(.14))
    return d,f
def umb(s,x,y,k=1.,a=0):
    with s.at(x,y,a,k): s.line([(0,20),(0,-190)],13,0,0); s.line([(0,20),(0,-190)],5,0,0,c='#c98a4a'); s.shape([(-200,-170),(-150,-270),(0,-330),(150,-270),(200,-170),(140,-192),(100,-170),(50,-194),(0,-172),(-50,-194),(-100,-170),(-140,-192)],'#f2c23c',8.5); [s.line([(0,-328),(q*60,-260),(q*100,-172)],5,0,0) for q in(-1,1)]; s.line([(0,-328),(0,-172)],5,0,0)
def towel(s,sw=0):
    with s.at(-196,-100,0): s.shape([(-46,-14,1),(40,-16,1),(44,170),(-40,174)],'#8fc4d0',7); s.line([(-42,120),(42,118)],9,0,0,c='#fffaf0'); s.line([(-42,140),(42,138)],5,0,0,c='#fffaf0')
def mug(s,sw=0):
    with s.at(-196,-96,0): cup(s,0,66,.9,'#d9604c')
def rain9(i,n=70,a=.8): 
    g9=random.Random(i//2); return lambda s:[s.line([(x,y),(x-16,y+60)],5,1,1,c='#e8f2f6') for x,y in[(g9.uniform(-40,1960),g9.uniform(-60,1060)) for _ in range(n)]]
def morn(c,i,B,HT,D,st=0,t='d'):
    """one more of them, quicker. st: what sort of a day"""
    G=out9(c,t); X,Y=XM,YM; M_=wr(X,Y,.52,1)(0,0); hit=i>=HT; g9=i-HT
    if i<B+16: m,u,o=callp(i,M_,B,max(0,B-14))
    else:
        ea=1-S(g9/5.); sq=math.exp(-g9/6.)*math.cos(g9*.6) if hit else 0; m=P(MH,head=dict(r=-6*ea+6*sq),eyes=ey(.8,-.4,.2) if not hit else ey(.1,-.8,.05),x=dict(m='smile',cheek=.8)); m=pose(m,hs(M_,-90,-190,60,'rest',-1),hs(M_,80+10*(1-ea),-492+302*(1-ea),lerp9(60,-100,ea),'open' if ea>.3 else 'rest',1))
    sk=(None,dict(socks=(towel,None)),dict(),dict(socks=(mug,towel)))[st]or{}; out_=S((g9-2)/6.); ov=S((g9-7)/6.); eg=(XT-60+136*ov,YT-330-100*out_*(1-ov)); hnd=(XT-52,YT-460+60*S((i-B+4)/5.)) if i<B+8 else (XT+20,YT-460) if not hit else (eg[0]+6,eg[1]-70) if g9<16 else (XT+140,YT-430)
    def F(s):
        shg(s,X,Y+6,190); shg(s,XT,YT+4,150,18); shg(s,XS+10,YS+4,190,18)
        if st==2: hx,hy=u9(M_,-150,-250); m['al']=hs(M_,-150,-250,-60,'fist',-1); 
        table9(s,XT,YT,i,egg=B+4<=i<HT+2,cups=2 if ov>=1 else 1); st==2 and umb(s,hx,hy,1.35,8); mm(s,M_.x,M_.y,M_.k,M_.flip,m,FT,M_.r,dy=0,**sk); 
        if i<B+4: egg9(s,hnd[0]-4,hnd[1]+84,.52,0)
        if hit and ov<1 and g9>=2: egg9(s,eg[0],eg[1]+70,.55,0)
        snk9(XS,YS,i,(-.6,-.3,.35),hnd,'pinch',bk=())(s)
        if st==2: umb(s,XS+20,YS-230,.5,-6)
        if hit: hx,hy=u9(M_,0,-462); moo(s,hx+20,hy-30*(1-sq*.4),.62,0,.6*sq,i=i)
    L=[c.L(F)]
    if st==2: L=[g(lambda G:np.clip(G*np.array([.80,.84,.92]),0,255).astype(np.uint8))]+L+[rain9(i)]
    if B<=i<HT:
        MD=(B+HT)//2; x0,y0=XM+230,YM-430; fl=lambda j:flight(c,j,B,MD,x0,y0,.85,h=300,p=1.6)
        if i<MD: x,y,k,_=fl(i); a,b_=(x,y),fl(i-2)[:2]
        else: tg=c.p(*u9(M_,10,-500)); q=lambda j:(lambda t:arcp(t,ledge(c),tg,300))((max(0,j-MD)/float(HT-MD))**1.6); a,b_=q(i),q(i-2); k=(.06+.56*((i-MD)/float(HT-MD))**1.5)*c.z
        L.append(lambda s:fly9(s,'moo',(a,b_),k,i,10*math.sin(i*.4),w=5*k**.5+1)); abs(i-MD)<8 and i>=MD and L.append(lambda s:tick9(s,*ledge(c),(i-MD)/8.,.35,c='#ffffff',r0=20))
    return pic(G,*L,vign(.14))
def a2():
    """and the next day. and the next"""
    Q=((0,88,14,58,1),(88,162,10,48,2),(162,222,8,38,3)); d=240
    def f(i):
        i=tw(i); a,b,B,HT,st=next((q for q in Q if i<q[1]),Q[-1]); return morn(C(1900,900,.80),i-a,B,HT,b-a,st)
    return d,f
def a3():
    """he calls. the egg goes in"""
    d=380; B=22; HT=70
    def f(i):
        i=tw(i); c=C(gl(i,(0,1900),(HT+20,1900),(d,1800)),gl(i,(0,900),(d,960)),gl(i,(0,.80),(HT+20,.80),(d,.98))); t_=(i-HT-60)/float(d-HT-110); lap=max(0,min(1,t_)); G=out9(c,'d'); X,Y=XM,YM; M_=wr(X,Y,.52,1)(0,0)
        # a whole day goes past
        if lap>0: e=S(lap*1.6)*(.0 if 0 else 1); G2=np.clip(G.astype(np.float32)*np.array([1.03,.86-.0,.78])+np.array([12,0,-6]),0,255); G=(G*(1-e)+G2*e).astype(np.uint8)
        w9=i-HT; lean=gl(i,(HT,0),(HT+40,9),(HT+110,9),(HT+190,22),(d,24)); dr=S((lap-.55)/.35)
        if i<B+16: m,u,o=callp(i,M_,B,6)
        else:
            M_=wr(X,Y,.52,1)(0,lean if w9>0 else 0); m=P(MH,head=dict(r=-6 if w9<0 else 4),eyes=T(i,(0,ey(.8,-.4,.2)),(HT,ey(0,0,.98)),(HT+22,ey(.8,-.3,.05)),(HT+46,ey(0,0,.98)),(HT+50,ey(.9,-.2,.1)),(HT+150,ey(.9,-.2,.45)),(HT+230,ey(.9,-.1,.62)),(d-26,ey(.9,-.2,.0))),x=dict(m=T(i,(0,'smile'),(HT+30,'tight'),(HT+120,'wob'),(d-26,'o')),cheek=.8 if w9<20 else 0,br=(0,0) if w9<30 else (8,8))); m=pose(m,hs(M_,-90,-190,60,'rest',-1),hs(M_,80,-492,-100,'open',1)); m=blink(i,m,HT+80,HT+140,HT+200,HT+206)
        thr=d-54; fell=i>=thr; ft=(i-thr)/2.; ha=i>=thr-44 and not fell; hd=(XT-52,YT-460+60*S((i-B+4)/5.)) if i<B+8 else (XT+20,YT-460+(0 if w9<30 else 6*math.sin(i*.5)*(i%70<20))) if i<thr-56 else (XT-60,YT-400)
        if ha: up=S((i-thr+44)/9.); ov=S((i-thr+30)/12.); eg=(XT-60+76*ov,YT-330-110*up)
        if fell: eg=(XT+16,YT-440+4.6*ft*ft)
        thru=fell and eg[1]>YT-250; bot=YT-10; land=fell and eg[1]>bot
        def F(s):
            shg(s,X,Y+6,190); shg(s,XT,YT+4,150,18); shg(s,XS+10,YS+4,190,18); bz=min(1.6,.6+w9/150.) if w9>0 else 1
            table9(s,XT,YT+(4*math.sin(i*2.) if thru and not land else 0),i,egg=B+4<=i<thr-44,cups=1,lit=1)
            if thru: s.shape([(XT-22,YT-252),(XT-4,YT-240),(XT+10,YT-254),(XT+30,YT-242),(XT+54,YT-250),(XT+50,YT-226),(XT+20,YT-220),(XT-16,YT-226)],'#4a3a40',7); [s.line([(XT+16+q*40,YT-250),(XT+16+q*(74+10*(j)),YT-262+j*22)],5,0,1) for q in(-1,1) for j in(0,1)]
            if w9>60 and i<thr-44: [s.ell(XT-60+22*math.sin(i*.5+q*2.1),YT-346-((i*3+q*23)%60),9-q,8-q,'#fdfaf2',5) for q in range(3)]
            mm(s,M_.x,M_.y,M_.k,M_.flip,m,FT,M_.r,dy=0)
            if i<B+4: egg9(s,hd[0]-4,hd[1]+84,.52,0)
            if ha: egg9(s,eg[0],eg[1]+70,.55,0,c='#d8c8b8')
            if fell and not land: egg9(s,eg[0],eg[1]+70,.55,0,c='#d8c8b8')
            if land: s.shape([(XT-44,YT+6),(XT-20,YT-12),(XT+16,YT-16),(XT+50,YT-12),(XT+74,YT+6),(XT+16,YT+16)],'#5a7a40',6); [s.line([(XT+16+q*50,YT-4),(XT+16+q*82,YT-30-j*8)],6,0,1) for q in(-1,1) for j in(0,1)]
            hh=(eg[0]+6,eg[1]-70) if ha else hd if not fell else (XT+20,YT-510)
            eyy=T(i,(0,(-.6,-.3,.35)),(HT+10,(-.8,.2,.4)),(HT+90,(.5,-.5,.35)),(HT+130,(-.8,.2,.5)),(thr-40,(-.6,-.2,.25)),(thr,(-.6,.2,.1)),(thr+8,(-.6,.8,.05)),(thr+30,(0,.0,.35)))
            snk9(XS,YS,i,eyy,hh,'pinch' if i<thr else 'open',bk=(HT+60,HT+124,HT+190,thr+36))(s)
        L=[c.L(F)]
        if B<=i<HT+8: x0,y0=XM+230,YM-430; x,y,k,t=flight(c,i,B,HT,x0,y0,.85,h=300,p=1.6); a,_=flight(c,i-2,B,HT,x0,y0,.85,h=300,p=1.6)[:2],0; i<HT and L.append(lambda s:fly9(s,'moo',((x,y),a),k,i,10*math.sin(i*.4),w=5*k**.5+1))
        # the sun, and clouds in a hurry
        if lap>0 and i<thr-50: sx,sy=960+1100*math.cos(math.pi*(1.02-lap*1.0)),620-520*math.sin(math.pi*lap); L.insert(0,lambda s:(s.ell(sx,sy,58,58,'#ffd860',8),[s.line([(sx+math.cos(a)*78,sy+math.sin(a)*78),(sx+math.cos(a)*104,sy+math.sin(a)*104)],7,1,1,c='#ffc848') for a in np.linspace(i*.05,i*.05+6.283,11)[:-1]])) if 0 else None
        sh_=shake(i,int(thr+2*math.sqrt(190/4.6)),8) if fell else (0,0); return pic(G,*L,vign(.14),sh=sh_)
    return d,f
def eve9(G): return np.clip(G.astype(np.float32)*np.array([1.03,.86,.78],np.float32)+np.array([12,0,-6],np.float32),0,255).astype(np.uint8)
def lampo(s,x,y,a=0,k=1.,lit=1):
    with s.at(x,y,a,k): s.shape([(-30,-16),(70,-24),(96,-40),(96,40),(70,24),(-30,16)],'#d9604c',8); s.ell(98,0,12,38,'#ffe88a' if lit else '#b0a890',6)
def a3b():
    """he wants to do it again. there's nothing in there"""
    d=290; B=64; B2=112
    def f(i):
        i=tw(i); c=C(1560,980,gl(i,(0,1.15),(d,1.24))); G=eve9(out9(c)); X,Y=XM+60,YM+30; M_=wr(X,Y,.52,1)(0,0); IN=B2+44; LO=IN+30
        def call(a,b): u=S((i-a)/20.)*(1-S((i-b)/3.)); o=S((i-b)/4.); return u,o
        if i<B+30: u,o=call(20,B); o*=1-S((i-B-22)/7.)
        else: u,o=call(B+30,B2)
        lk=i>=IN; m=P(MH,head=dict(r=10*u-16*o+(12*S((i-IN)/8.) if lk else 0)),open=96*o,eyes=ey(0,0,.98) if u>.05 else ey(.8,.5,.02) if o>.4 and not lk and (i<B2 or i>B2+16) else ey(0,0,.98) if o>.4 and not lk else ey(.6,.9,.1) if lk else ey(.8,-.1,.2),x=dict(jaw=.4*o,cheek=.9*u,m=None if o>.05 else 'tight' if u>.05 or i<B+34 else 'wob',br=(10,8) if o>.4 or lk else (0,0)))
        flap=8*math.sin(i*1.6)*(o>.8 and not lk and (i<B+20 or i>B2+16)); m['open']=max(0,m['open']+flap*2.2); tr=o>.4 and not lk
        al=hs(M_,-140-40*o,-250-40*o,lerp9(60,-20,max(u,o)),'fist' if not tr else 'open',-1) if not lk else hs(M_,-90,-190,60,'rest',-1); ar=hs(M_,150,-250-40*o,20,'fist' if not tr else 'open',1) if not lk else hs(M_,120,-190,100,'rest',1); m=pose(m,al,ar); sy=1+.05*u; mx,my=mouth9(M_,m,130,300)
        SX,SY=(XS-40,YS) if not lk else lp2((XS-40,YS),(X+330,YT-248),S((i-IN)/12.)); hop=90*math.sin(math.pi*max(0,min(1,(i-IN)/12.))); ln=S((i-LO)/10.); done=i>=d-46
        def F(s):
            shg(s,X,Y+6,190); shg(s,XT,YT+4,150,18); s.sk=None
            table9(s,XT,YT,i,egg=0,cups=0,lit=0); s.shape([(XT-22,YT-252),(XT-4,YT-240),(XT+10,YT-254),(XT+30,YT-242),(XT+54,YT-250),(XT+50,YT-226),(XT+20,YT-220),(XT-16,YT-226)],'#4a3a40',7)
            mm(s,M_.x,M_.y,M_.k,M_.flip,m,FT,M_.r,dy=0,sy=sy)
            if tr and i%8<6: [s.line([(mx+90+q*10,my-120+q*52),(mx+140+q*8,my-134+q*60)],6,1,1) for q in range(3)]
            hh=(lerp9(SX-150,mx+96,ln),lerp9(SY-150,my-74,ln)) if lk else None
            if lk and ln>.5 and not done: s.shape([(mx+110,my-66),(mx-20,my-100),(mx-40,my-20),(mx-10,my+10)],'#fff0a0',0)
            ev=(-.7,.2,.1) if lk and not done else (.6*math.sin((i-d+46)*.35),.1,.3) if done else T(i,(0,(-.7,-.1,.4)),(B+4,(-.7,-.2,.15)),(B2+4,(-.8,-.2,.05)),(IN-14,(0,0,.3)))
            snk9(SX,SY-hop,i,ev,hh if lk and not done else (SX-110,SY-120) if done else None,'fist',K=.46,bk=(30,B+44,d-40),r=(-10*ln if lk and not done else 0))(s)
            if lk and i>=IN+12: q=hh if not done else (SX-110,SY-120); lampo(s,q[0]-14,q[1]-4,180+(12 if not done else 60),.62,not done)
        return pic(G,c.L(F),vign(.16))
    return d,f
# ------------------------------------------------------------------ and everybody else's
def away(i,a,b,P0,P1,h=300,p=1.4,k0=.8,k1=.1): t=max(0,min(1,(i-a)/float(b-a)))**p; x,y=arcp(t,P0,P1,h); return x,y,k0+(k1-k0)*t
def gone9(L,i,kind,a,b,P0,P1,h=300,k0=.8,k1=.12,c=None,w=6):
    """something leaves. in the world"""
    if a<=i<b: x,y,k=away(i,a,b,P0,P1,h,1.4,k0,k1); x0,y0,_=away(i-2,a,b,P0,P1,h,1.4,k0,k1); L.append(lambda s:fly9(s,kind,((x,y),(x0,y0)),k,i,12*math.sin(i*.3),w=w))
def qmark(s,x,y,i,k=1.): pass
def a4():
    """the kettle. the rooster. the dog. the bell. and one who had been working up to it for years"""
    Q=(('ket',86),('roo',88),('dog',86),('bel',76),('two',176)); d=sum(q[1] for q in Q)
    def f(i):
        i=tw(i); n,a=Q[-1][0],0; q0=0
        for nm,l in Q:
            if i<q0+l: n,a=nm,i-q0; break
            q0+=l
        L=[]; j=a
        if n=='ket':
            c=C(1900,1010,1.12); G=out9(c); KX,KY=XT-30,YT-246; sp=(KX+158,KY-118); U=np.linspace(0,1,40); hd=j/40.; L0=lambda u:(lambda t:arcp(t,sp,(sp[0]+1100,sp[1]-420),260))(max(0,u)); P_=[(lambda p,q=q:(p[0],p[1]+22*math.sin(q*26-j*.5)*(min(1,(hd-q*.9)*3))))(L0(hd-q*.9)) for q in U if 0<=hd-q*.9<1.05]; off=j>=44; hop=abs(math.sin(j*.9))*9
            def F(s): shg(s,XT,YT+4,150,18); shg(s,XS+10,YS+4,190,18); tbl9(s,XT,YT,1.15); s.shape([(KX-44,KY),(KX-40,KY-20),(KX+40,KY-20),(KX+44,KY)],'#e8b04a',7); kettle(s,KX,KY-22-(hop*.4 if off else 0),1.0,3*math.sin(j*1.7)); snk9(XS+20,YS,i,(.7,-.6,.3) if j<50 else (-.7,.1,.4) if j<72 else (0,0,.4),None if j<54 else (KX+190,KY-120),'point' if 0 else 'open',K=.5,bk=(66,))(s); len(P_)>2 and thread(s,P_[::-1],12); [s.line([(sp[0]+14+q*18,sp[1]-14-q*10+z*12),(sp[0]+40+q*18,sp[1]-24-q*14+z*20)],5,1,1) for q in(0,) for z in(-1,0,1)] if off and j%8<5 else None
            L.append(F)
        elif n=='roo':
            c=C(1560,760,1.15); G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.2,-200,40,.9); c.cut(G,'farm',1.,0,0,1.); RX,RY=1520,930; o=S((j-8)/4.)*(1-S((j-26)/5.))+S((j-46)/4.)*(1-S((j-60)/4.)); st9=o
            sh=j>=46 and j<62; roo_=lambda s:roo(s,RX,RY,1.15,1,i,dict(px=.5,py=0,up=.98 if o>.4 and j<40 else .2 if j<64 else .0) if j<66 else dict(px=.6,py=.6,up=.05),o,-6*o,wing=o if j<74 else 0,st9=st9,brow=8 if j>60 else 0); L.append(roo_); gone9(L,j,'cock',14,48,(RX+250,RY-420),(2500,40),160,.95,.3)
            if sh and j%6<4: L.append(lambda s:[s.line([(RX+230+q*8,RY-400+q*34),(RX+278+q*8,RY-412+q*44)],7,1,1) for q in(-1,0,1)])
        elif n=='dog':
            c=C(900,860,1.2); G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.2,-300,60,.9); c.cut(G,'farm',1.,0,0,1.); DX,DY=940,1240; bk=(8,18,28); o=max([math.exp(-(j-b)/3.)*(j>=b) for b in bk]+[S((j-46)/3.)*(1-S((j-58)/4.))]); lk=j>=64
            L.append(lambda s:(shg(s,DX-10,DY+2,140,16),dog(s,DX,DY,1.12,1 if not lk or j>=76 else -1,i,dict(px=.6,py=-.3,up=.15) if j<46 else dict(px=.6,py=.2,up=0) if not lk else dict(px=.5,py=-.5,up=.1),o,wag=1 if j<40 else 0,ear=o*.6,brow=6 if j>44 else 0))); [gone9(L,j,'bark',b,b+30,(DX+240,DY-250),(2000,120),150,.62,.2) for b in bk]
            if 47<=j<58 and j%6<4: L.append(lambda s:[s.line([(DX+230+q*8,DY-240+q*30),(DX+274+q*8,DY-250+q*40)],7,1,1) for q in(-1,0,1)])
        elif n=='bel':
            c=C(1200,720,gl(j,(0,1.0),(76,1.08))); G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.2,-200,340,.9); c.cut(G,'tower',1.,0,0,1.); a_=22*math.sin((j-6)*.23); cl=1.2*math.sin((j-6)*.23+.9)
            L.append(lambda s:bell9(s,1200,506,a_,1.12,cl)); gone9(L,j,'dong',10,48,(1200,860),(2350,60),220,1.,.35); hit2=36<=j<48
            if hit2 or 62<=j<74: L.append(lambda s:[s.line([(1200+q*250,820+z*50),(1200+q*300,816+z*66)],7,1,1) for q in(-1,1) for z in(-1,0,1)])
        else:
            c=C(gl(j,(0,1500),(60,1500),(176,1560)),gl(j,(0,860),(176,880)),gl(j,(0,1.05),(176,1.22))); G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.2,-300,250,.9); c.cut(G,'tree',1.,0,0,1.); BX,BY,EX=1380,1250,1760; B=44; o=S((j-B+2)/4.)*(1-S((j-B-14)/5.)); o2=S((j-108)/4.)*(1-S((j-136)/5.)); kn=70
            e1=dict(px=.6,py=-.2,up=.15) if j<B-10 else dict(px=0,py=0,up=.98) if j<B+6 else dict(px=.8,py=-.6,up=.1) if j<86 else dict(px=.6,py=-.1,up=.2) if j<108 else dict(px=.6,py=.1,up=0) if j<140 else dict(px=.3,py=.8,up=.5); e2=dict(px=-.6,py=.2,up=.1) if j<B+8 else dict(px=.6,py=-.7,up=.1) if j<92 else dict(px=-.6,py=.2,up=.1) if j<140 else dict(px=-.6,py=.5,up=.45)
            def F(s):
                shg(s,BX,BY+2,170,18); shg(s,EX,BY+2,150,18); badger(s,BX,BY+30,.95,1,i,e1,'o' if o+o2>.4 else 'smile' if j<100 else 'flat',L=(180,-190+(34 if j>144 else 0)),R=(-60,-190) if j<140 else (-120,-90),down=1.); 
                x,y=BX+171,BY+30-180+(32 if j>144 else 0); s.shape([(x-26,y-8,1),(x+30,y-8,1),(x+30,y-34,1),(x-26,y-34,1)],'#c84a6a',7); s.shape([(x-26,y-34,1),(x-34,y-62,1),(x+22,y-66,1),(x+30,y-34,1)],'#e86a8a',7); s.ell(x+2,y-46,14,14,None,11); s.ell(x+2,y-46,14,14,None,5,c='#f2c23c'); s.shape([(x-6,y-60),(x+2,y-74),(x+10,y-60),(x+2,y-52)],'#d8f4ff',5)
                hen9(s,EX,BY,.95,1,i,e2,0,1 if 64<j<90 else 0)
                if o2>.5 and j%8<5: [s.line([(BX+130,BY-370+q*24),(BX+172,BY-384+q*34)],7,1,1) for q in(-1,0,1)]
            L.append(F); 
            if B<=j<B+16: u=S((j-B)/14.); L.append(lambda s:hart(s,BX+120+60*u,BY-380-20*u,.2+.55*u,10*math.sin(j*.4),j))
            gone9(L,j,'hart',B+16,B+58,(BX+180,BY-400),(2800,-60),260,.75,.2)
        return pic(G,*[c.L(q) for q in L],vign(.14))
    return d,f
def rucks(s,M_):
    """on his back: a pot, a pan, a ladle"""
    x,y=u9(M_,-150,-330); k=M_.k/.5
    with s.at(x,y,0,k*M_.flip,k): s.shape([(-86,-120),(-30,-150),(40,-130),(60,0),(46,110),(-40,124),(-96,90),(-108,-20)],'#6f9f6a',9); s.shape([(-96,20),(10,10),(20,96),(-80,100)],'#8fbf84',7.5); s.line([(-96,-60),(50,-70)],7,0,0); s.shape([(-110,-150),(-20,-176),(70,-150),(20,-120),(-60,-116)],'#e8b04a',8); 
def a5():
    """nobody in the valley makes a noise. everybody looks at the mountain"""
    d=196; V=(('dog',500),('roo',880),('cow',1440),('hen',2080),('bad',2380))
    def f(i):
        i=tw(i); c=C(gl(i,(0,1240),(70,1500),(130,2560),(d,2740)),700,gl(i,(0,.86),(70,.86),(130,.92),(d,.92))); G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.13,-100,300,.62); c.cut(G,'horn',.2,1010,90,.42); c.cut(G,'vale',.32,-300,330,.62); c.cut(G,'crest',1.,0,960,1.); Y0=1130; w_=S((i-14)/8.); e_=lambda q:dict(px=.8,py=-.5,up=.15) if i>=14+q*3 else dict(px=-.3+.2*q,py=.3,up=.3); hr=lambda q:0
        def F(s):
            n=blink
            for q,(nm,x) in enumerate(V):
                y=Y0+(q%2)*46; shg(s,x,y+4,170 if nm!='cow' else 330,18); e=dict(e_(q)); e['up']=.98 if (i+q*17)%62<4 else e['up']
                if nm=='dog': dog(s,x,y,1.,1,i,e,ear=.2)
                elif nm=='roo': roo(s,x,y,.95,1,i,e)
                elif nm=='cow': cow(s,x,y,1.,1,i,e,chew=0,hr=-6*w_)
                elif nm=='hen': hen9(s,x,y,.9,1,i,e)
                else: badger(s,x,y,.95,1,i,e,'flat',R=(-130,-120),L=(130,-120))
            X=2860; M_=wr(X,Y0+60,.52,1)(0,0); gi=S((i-150)/8.); m=P(MH,eyes=ey(.8,-.5,.25) if i<150 else ey(.8,-.5,.02),x=dict(m='tight',br=(6,6) if gi>.3 else (0,0))); m=blink(i,pose(m,hs(M_,-60,-330,-40,'fist',-1),hs(M_,lerp9(96,70,gi),lerp9(-190,-330,gi),lerp9(60,-20,gi),'rest' if gi<.4 else 'fist',1)),136); shg(s,X,Y0+66,190); rucks(s,M_); mm(s,M_.x,M_.y,M_.k,1,m,FT,0,dy=0); q=u9(M_,-150,-478); snk9(q[0]+20,q[1]+8,i,(.6,-.5,.3),None,K=.36,flip=-1,bk=(120,))(s)
        return pic(G,c.L(F),vign(.14))
    return d,f
SHOTS=[a1,a1b,a1c,a2,a3,a3b,a4,a5]
