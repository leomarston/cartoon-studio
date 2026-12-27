"""THE ECHO e: somebody else's turn"""
from ecb import *
from ecb import _pc
from ecp1 import snk9,lerp9,callp,rucks,XM,YM,XS,YS,XT,YT
from ecp2 import *
from ecp2 import key_,pl9,netc,sm9_,lp2,edge9
from ecp3 import YP
import s0
NIG=s0.tintg((.66,.72,.96),(0,2,10))
def litg(x,y,r,a=.6,c=(255,206,110)): return g(lambda G:glow(G.copy(),x,y,r,c,a))
def crt2(c,u):
    """from evening to night"""
    if u<=0: return crt(c,'e')
    if u>=1: return crt(c,'n')
    return cv2.addWeighted(crt(c,'n'),u,crt(c,'e'),1-u,0)
def mixtint(u): return s0.tintg((1-.34*u,1-.28*u,1-.04*u),(0,2*u,10*u)) if u>.01 else None
def cupegg(s,x,y,k=.55,top=1): egg9(s,x,y,k,1,top=top)
def e1():
    """he shuts his mouth again. it's a good habit up here"""
    EG,BD,GO,TU,MO_,WV,DN=26,62,104,156,178,208,250; AL=300; OP=372; OUT_=OP+26; FLY=OUT_+34; d=560
    def f(i):
        i=tw(i); u=S((i-DN)/110.); c=C(gl(i,(0,1240),(GO,1240),(TU,960),(DN,960),(AL,1060),(OP,1080),(FLY,1040),(d,1010)),gl(i,(0,980),(GO,980),(TU,960),(AL,980),(d,960)),gl(i,(0,1.12),(GO,1.12),(TU,.98),(DN,.98),(OP,1.16),(FLY,1.12),(FLY+40,.94),(d,.92))); G=crt2(c,u); MX,MY=1430,YP+20
        # him
        wk9=GO<=i<TU; X=gl(i,(0,1120),(GO,1120),(TU,430)); sink=S((i-TU+6)/14.)*110+ (0 if i<DN else (i-DN)*13.); fl=1 if i<GO or i>=TU else -1; f_,dy=_pc.wk(i,18,70,40) if wk9 else (FT,0); Y=YP+10+sink*(1 if i>=TU-6 else 0); M_=wr(X,Y,.5,fl)(dy if wk9 else 0,0)
        o=S((i-MO_-6)/5.)*(1-S((i-MO_-16)/3.)); hd=S((i-MO_-18)/4.)*(1-S((i-WV)/6.)); wv=S((i-WV-2)/6.); m=P(MH,open=84*o,eyes=ey(.7,.1,.25) if i<GO else ey(.8,0,.2) if i<TU else ey(0,0,.98) if MO_<=i<MO_+14 else ey(.7,-.3,.0) if i<MO_+22 else ey(.8,-.2,.3),x=dict(m=None if o>.1 else 'tight' if MO_+14<=i<WV else 'smile',jaw=.3*o,cheek=.8 if i>=WV or i<GO else .9*(hd>.3)))
        al=hs(M_,-60,-330,-40,'fist',-1); 
        if i<BD: g9=S((i-BD+26)/8.); ar=hs(M_,lerp9(96,20,g9),lerp9(-190,-452,g9),lerp9(60,-120,g9),'rest' if g9<.4 else 'fist',1)
        elif i<GO: g9=S((i-BD)/9.)*(1-S((i-BD-26)/8.)); ar=hs(M_,lerp9(96,210,g9),lerp9(-250,-250,g9),0,'open',1)
        elif i<TU: w=30*math.sin(i*2*math.pi/18); ar=hs(M_,100+w,-220,40,'fist',1)
        else: ar=hs(M_,lerp9(lerp9(100,116,hd),170+34*math.sin(i*.55),wv),lerp9(lerp9(-220,-352,hd),-520,wv),lerp9(lerp9(60,-170,hd),-70,wv),'open' if hd>.3 or wv>.3 else 'rest',1)
        m=pose(m,al,ar); band=i<BD; bx,by=u9(M_,210,-250)
        # the marmot
        ph=0 if i<AL else 1; got=i>=EG+10; walk9=AL<=i<AL+34; MX2=MX if i<AL else gl(i,(AL,MX),(AL+34,1060)); wvm=S((i-WV-14)/6.)*(1-S((i-AL+8)/8.)); og=S((i-OP)/6.); og=og*(1-S((i-OUT_-10)/8.)); wait=S((i-FLY-20)/10.); sad=S((i-FLY-100)/14.)
        e=dict(px=-.7,py=-.1,up=.2) if i<EG else dict(px=.2,py=.7,up=.35) if i<BD-6 else dict(px=-.7,py=-.1,up=.15) if i<GO else dict(px=-.8,py=-.1,up=.15) if i<AL+40 else dict(px=-.8,py=.1,up=.4) if i<OP-14 else dict(px=.0,py=.0,up=.98) if i<OUT_+4 else dict(px=-.6,py=-.2,up=-.0) if i<FLY else dict(px=-.8,py=-.3,up=.05) if i<FLY+100 else dict(px=-.5,py=.8,up=.5)
        mo_='smile' if i<AL+20 else 'flat' if i<OP else 'O' if og>.6 else 'o' if i<FLY+30 else 'flat' if i<FLY+100 else 'sad'
        R=(-160,-330-40*math.sin(i*.6)) if wvm>.5 else (-150,-130) if i<OP-16 else (-44,-220) if i<OUT_ else (-190,-250) if OUT_+10<=i<FLY else (-94,-396) if wait>.5 and sad<.4 else (-150,-120); Lh=(120,-190) if got else (150,-130)
        gx,gy_=MX2-128,YP+20-330
        def F0(s): rucks(s,M_) if i>=0 else None; mm(s,M_.x,M_.y,M_.k,M_.flip,m,f_,0,dy=M_.dy); band and hband(s,m,M_); q=u9(M_,-150,-478); (i>=EG+22 or 1) and snk9(q[0]+20*fl,q[1]+8,i,(.6,.1,.3) if i<GO else (.6,-.3,.3),(lerp9(q[0]+130,MX+100,S((i-EG+14)/9.)),lerp9(q[1]-60,YP-200,S((i-EG+14)/9.))) if EG-14<=i<EG+16 else None,'pinch',K=.36,flip=-fl,ha=-20,bk=(50,WV+30))(s)
        def F(s):
            umpc(s,1080+0,CGY-6,.86) if i<AL-10 or 1 else None; hole9_(s); shg(s,MX2,YP+24,150,18); hop=abs(math.sin(i*.35))*12*walk9
            if i<TU-6: shg(s,X,Y+4,180); F0(s)
            marm(s,MX2,YP+20-hop,.94,1,i,e,mo_,R=R,L=Lh,cast=0,down=.5*sad,brow=4 if og>.3 or OUT_<=i<FLY else 0)
            if got: cupegg(s,MX2+Lh[0]*.94+4,YP+20+Lh[1]*.94+20+0,.5)
            elif i>=EG-14: q=u9(M_,-150,-478); t=S((i-EG+14)/9.); cupegg(s,lerp9(q[0]+130,MX+100,t),lerp9(q[1]-60,YP-200,t)+70,.5)
            if BD-6<=i<GO-20: q=S((i-BD-8)/10.); xx,yy=lerp9(bx,MX-140,q),lerp9(by,YP-110,q); s.shape([(xx-50,yy-14),(xx,yy-26),(xx+50,yy-12),(xx+48,yy+12),(xx,yy-2),(xx-48,yy+12)],WHT,7); s.line([(xx-48,yy),(xx,yy-13),(xx+48,yy)],5,0,0,c='#c84a44')
            netc(s)
            if OUT_-6<=i<FLY: t=S((i-OUT_+6)/12.); gold(s,lerp9(MX2-10,gx-60,t),lerp9(YP-300,gy_,t)+6*math.sin(i*.25),.35+.75*t,0,i)
            if i>=FLY: t=min(1,(i-FLY)/70.); x,y=arcp(t**1.4,(gx-60,gy_),(-200,560),150); t<1 and gold(s,x,y,1.1-.8*t,0,i)
        L=[]
        if i>=TU-6 and i<DN+40: L=[c.L(F0),g(lambda G9:edge2(G9,c,u))]
        P9=[]
        if i>=OUT_: t=min(1,max(0,(i-FLY)/70.)); x,y=arcp(t**1.4,(gx-60,gy_),(-200,560),150); X9,Y9=c.p(x,y); t<1 and P9.append(litg(X9,Y9,300*(1-.6*t),.55))
        return pic(G,*L,c.L(F),mixtint(u),*P9,vign(.16+.08*u))
    return d,f
def hole9_(s):
    from ecp4 import hole9
    hole9(s,2690,YP-330,1.25)
def edge2(G,c,u):
    for q,a in(('e',1.),('n',u)):
        if a>.02: h=tb(kb('court'+q)); k='ec:courtlow'+q; k in td_cast._b or td_cast._b.setdefault(k,np.ascontiguousarray(h[CGY-6:,:].copy())); c.cut(G,k,1.,0,CGY-6,1.,al=a)
    return G
def ncap(s,m,M_,sw=0):
    """a nightcap between two antlers"""
    h=m['head']; fr=h['v']=='f'
    def w9(x,y): x,y=rt(x*h['sx'],y*h['sy'],h['r']); return M_.w(h['x']+x,h['y']+y)
    k=M_.k/.5; Q=[(-54,-84),(-46,-150),(-10,-210),(60,-236),(120,-200),(140,-140),(112,-150),(84,-176),(50,-160),(58,-88)] if not fr else [(-56,-88),(-46,-156),(-4,-214),(66,-236),(124,-196),(142,-136),(114,-146),(84,-174),(50,-158),(56,-88)]
    s.shape([w9(*p) for p in Q],'#6f8fc0',8); x,y=w9(134,-128); s.ell(x,y,13*k,13*k,WHT,6); s.line([w9(-62,-82),w9(-4,-104),w9(64,-80)],30*k,0,0); s.line([w9(-62,-82),w9(-4,-104),w9(64,-80)],18*k,0,0,c=WHT)
def homen(c): return out9(c,'n')
def e2():
    """something small, for him"""
    TK=112; LK=150; PN=196; TS=246; HT=268; d=330
    def f(i):
        i=tw(i); c=C(gl(i,(0,1500),(TK-10,1480),(TK+20,1400),(HT-6,1420),(HT+24,1760),(d,1800)),gl(i,(0,930),(TK+20,960),(HT-6,960),(HT+30,900),(d,900)),gl(i,(0,.86),(TK-10,.90),(TK+20,1.22),(HT-10,1.16),(HT+24,.84),(d,.84))); G=homen(c); X,Y=XM+20,YM+30; walk9=i<0; M_=wr(X,Y,.52,1)(0,0); NP=None
        yw=S((i-14)/9.)*(1-S((i-46)/9.)); p=key_(max(0,i),(0,kp(l=(-90,-190,60),r=(96,-190,100),rot=0)),(12,kp(l=(-170,-440,-110),r=(170,-440,-70),lh='fist',rh='fist',rot=-6)),(50,kp(l=(-90,-190,60),r=(96,-190,100))),(TK,kp(l=(-150,-300,60),r=(150,-300,0),lh='open',rh='open',rot=-8,sp=3.)),(TK+20,kp(l=(60,-300,-10),r=(170,-300,170),lh='open',rh='open',rot=4)),(PN+8,kp(l=(60,-300,-10),r=(170,-250,20),lh='open',rh='open',rot=0)),(PN+30,kp(l=(150,-330,-10),r=(60,-230,60),lh='open',rh='fist',rot=0,ra=-40,f=FW)),(TS,dict(BACK,l=(150,-420,-30),ra=-70)),(HT-2,HIT),(HT+4,FOLW),(HT+24,kp(l=(-90,-190,60),r=(100,-420,-20),lh='rest',rh='open',rot=0)))
        m=P(MH,head=dict(r=-10*yw),open=74*yw,eyes=ey(0,0,.6) if i<14 else ey(0,0,.98) if i<56 else ey(.6,.1,.6) if i<TK else ey(0,0,.98) if i<TK+6 else ey(.7,.3,.05) if i<LK else ey(.7,.2,.05) if i<LK+16 else ey(.9,-.3,.1) if i<LK+30 else ey(.7,.3,.15) if i<PN+8 else ey(.8,.3,.0) if i<PN+30 else ey(.8,-.2,.1),x=dict(m=None if yw>.1 else 'wob' if i<TK else 'o' if i<LK+30 else 'smile',cheek=.8 if i>LK+30 else 0,blush=i>LK+30))
        fn,M_,m2,C9=pl9(X,Y,.52,p,m,1,band=0,rk=0); pn=PN+30<=i; hx,hy=u9(M_,p['r'][0],p['r'][1]); a9=(p.get('ra',0)+p['rot'])-90; b9=math.radians(a9); PC=(hx+200*.95*math.cos(b9),hy+200*.95*math.sin(b9))
        NS=M_.w(m2['head']['x']+208,m2['head']['y']+150); hm=u9(M_,120,-330); tss=0
        if i<TK: t=max(0,(i-40)/float(TK-40)); a,b=ledge(c); w=c.p(*NS); gx,gy_=arcp(t**1.5,(a,b),w,240); gk=(.10+.80*t**1.6)*c.z; vis=t>0
        elif i<LK: j=i-TK; q=S((j-8)/12.); x,y=lp2((NS[0]+60*S(j/8.),NS[1]-40*math.sin(math.pi*min(1,j/8.))),(hm[0],hm[1]-40),q); gx,gy_=c.p(x,y+3*math.sin(i*.2)); gk=.95*c.z; vis=True
        elif i<TS-6: x,y=(hm[0],hm[1]-40) if i<PN+30 else lp2((hm[0],hm[1]-40),u9(M_,150,-380),S((i-PN-30)/6.)); gx,gy_=c.p(x,y+3*math.sin(i*.2)); gk=.95*c.z; vis=True
        elif i<HT: t=(i-TS+6)/float(HT-TS+6); x,y=arcp(t,u9(M_,150,-440),(PC[0],PC[1]) if i>=HT-3 else (X+250,Y-330),170); gx,gy_=c.p(x,y); gk=.95*c.z; vis=True
        else: t=min(1,(i-HT)/46.); w=c.p(X+270,Y-330); gx,gy_=arcp(1-(1-t)**1.6,w,ledge(c),260); gk=(.95*(1-t)**1.5+.10)*c.z; vis=t<1
        def F(s):
            shg(s,X,Y+6,190); shg(s,XT,YT+4,150,18); shg(s,XS+10,YS+4,190,18); tbl9(s,XT,YT,1.15); cup(s,XT-40,YT-248,.6,'#d9604c'); cup(s,XT+60,YT-248,.6)
            fn(s); ncap(s,m2,M_)
            if pn: pan(s,hx,hy,a9,.95); M_.sl(s,m2['ar'])
            hp=(XS-200,YS-300) if PN-10<=i<PN+30 else None; ho=S((i-PN+10)/10.); snk9(XS,YS,i,(-.6,-.2,.4) if i<TK else (-.7,-.2,.25),(lerp9(XS-110,X+330,ho),lerp9(YS-160,Y-270,ho)) if hp else None,'fist',bk=(24,80,LK+20,HT+30))(s)
            if hp: pan(s,lerp9(XS-110,X+330,ho),lerp9(YS-160,Y-270,ho),180+10*math.sin(i*.3),.95)
        L=[c.L(F),NIG]; 
        if vis: L+=[litg(gx,gy_,300*max(.25,gk),.55),lambda s:gold(s,gx,gy_,gk,0,i)]
        if TK<=i<TK+10: w=c.p(*NS); L.append(lambda s:tick9(s,w[0],w[1],(i-TK)/10.,.8,c='#ffe9a0'))
        if HT<=i<HT+12: w=c.p(X+270,Y-330); L.append(lambda s:tick9(s,w[0],w[1],(i-HT)/12.,1.4,n=11,c='#ffe9a0'))
        x9,y9=c.p(720,880,1.); return pic(G,*L,vign(.24),sh=shake(i,HT,7))
    return d,f
def e3():
    """all night, there and back"""
    A,B_=188,330; d=560; IR=520
    def f(i):
        i=tw(i)
        if i<A: # in bed. then not in bed
            TK=34; UPP=60; RUN=112; HT=158; c=C(gl(i,(0,2960),(RUN,2900),(RUN+30,2080),(A,1960)),gl(i,(0,960),(RUN+20,930),(A,900)),gl(i,(0,1.30),(RUN,1.30),(RUN+30,.94),(A,.90))); G=crt(c,'n'); BX,BY=3190,1040; L=[]; CUPX,CUPY=3080,780
            sit=S((i-UPP)/8.); hl=(BX-190,BY-120)
            if i<TK: t=i/float(TK); gp=arcp(t**.9,(1900,520),(CUPX,CUPY),160); gk=.95
            elif i<TK+22: t=(i-TK)/22.; gp=arcp(t,(CUPX,CUPY),(hl[0],hl[1]-10),60) if t<1 else hl; gk=.95
            elif i<RUN: gp=(hl[0],hl[1]-16+3*math.sin(i*.2)); gk=.95
            elif i<HT: q=S((i-HT+14)/14.); gp=lp2((gl(i,(RUN,2960),(HT-12,2260))-150,YP-330),(2050,YP-380),q); gk=.95
            else: t=min(1,(i-HT)/30.); gp=arcp(t,(2050,YP-380),(500,420),200); gk=.95*(1-.5*t)
            def F(s):
                if i<RUN:
                    if i<UPP: # only his back, and the blanket
                        s.shape([(BX-150,BY+36),(BX-140,BY-20),(BX-60,BY-60),(BX+40,BY-54),(BX+90,BY-10),(BX+96,BY+36)],'#e88a7c',8); s.shape([(BX+40,BY-50),(BX+60,BY-130),(BX+130,BY-150),(BX+190,BY-120),(BX+176,BY-40),(BX+110,BY-10)],'#6f8fc0',8); s.ell(BX+30,BY-66,17,17,WHT,6); s.ell(BX+110,BY-30,52,44,'#b98c5e',8); s.line([(BX+150,BY-44),(BX+176,BY-30)],5,1,1) if 0 else None
                    else: marm(s,BX-60,BY+60,.80,1,i,dict(px=0,py=0,up=.98) if i<UPP+6 else dict(px=-.6,py=.1,up=-.0),'o' if i<UPP+26 else 'smile',R=(-160,-210),L=(-90,-190),cast=0,cap9=1,wear=0,brow=6); s.shape([(BX-170,BY+44),(BX-160,BY-20),(BX-60,BY-34),(BX+60,BY-26),(BX+130,BY+0),(BX+140,BY+44)],'#e88a7c',8)
                else:
                    X=gl(i,(RUN,2960),(HT-12,2260)); wk9=i<HT-12; Y=YP+20; hop=abs(math.sin(i*.5))*26*wk9; h=S((i-HT+12)/8.); aft=S((i-HT)/4.); ra=20+70*h*(1-aft)*0-90*aft+60*h; marm(s,X,Y-hop,.94,1,i,dict(px=-.8,py=-.2,up=.0),'smile' if i<HT else 'laugh',R=(-150-60*aft,-250-60*h),L=(150,-200),cast=0,cap9=1,wear=0,brow=5,rk=(ra-40,1.0)); shg(s,X,Y+4,140,16)
                tick9(s,CUPX,CUPY,(i-TK)/9.,.9,c='#ffe9a0'); tick9(s,2050,YP-380,(i-HT)/10.,1.4,n=10,c='#ffe9a0')
            w=c.p(*gp); return pic(G,c.L(F),NIG,litg(w[0],w[1],300,.6),lambda s:gold(s,w[0],w[1],gk*c.z,0,i),vign(.24),sh=shake(i,HT,6))
        if i<B_: # from very far away
            j=i-A; c=C(2050,820,gl(j,(0,.74),(B_-A,.70))); G=homen(c); PR=36; q=j//PR; t=(j%PR)/float(PR); a=c.p(XM+260,YM-330); b=ledge(c); fw=q%2==1; tt=t if fw else 1-t; x,y=arcp(tt,a,b,300*c.z); k=(.75*(1-tt)**1.4+.16)*c.z; hit=(j+PR//2*0)%(2*PR); X,Y=XM+20,YM+30
            near=(j%(2*PR)); ho=near-PR if near>=PR else near-PR; p=key_(near,(0,RDY),(PR-10,BACK),(PR-1,HIT),(PR+5,FOLW),(PR+20,RDY)); p=dict(p,l=(-100,-250,60),lh='open'); fn,M_,m2,C9=pl9(X,Y,.52,p,P(MH,eyes=ey(.8,-.3,.2),x=dict(m='smile',cheek=.9)),1,band=0,rk=0); hx,hy=u9(M_,p['r'][0],p['r'][1]); a9=(p.get('ra',0)+p['rot'])-90
            def F(s): shg(s,X,Y+6,190); shg(s,XT,YT+4,150,18); shg(s,XS+10,YS+4,190,18); table9(s,XT,YT,i,egg=1); fn(s); ncap(s,m2,M_); pan(s,hx,hy,a9,.95); M_.sl(s,m2['ar']); snk9(XS,YS,i,(.6,-.5,.35) if fw else (-.6,-.3,.35),None,bk=(A+30,A+100))(s)
            TR=[(lambda t9:arcp(t9 if fw else 1-t9,a,b,300*c.z))(max(0,t-.035*z)) for z in range(1,8)]
            return pic(G,c.L(F),NIG,litg(x,y,max(70,300*k),.6),lambda s:[s.ell(px,py,(9-z)*k*2.4+1,(9-z)*k*2.4+1,'#ffdf90',0) for z,(px,py) in enumerate(TR)],lambda s:gold(s,x,y,k,0,i),(lambda s:tick9(s,b[0],b[1],(j%(2*PR))/9.,.5,c='#ffe9a0',r0=20)) if j%(2*PR)<9 else (lambda s:tick9(s,a[0],a[1],(near-PR)/9.,.9,c='#ffe9a0')) if PR<=near<PR+9 else None,vign(.24))
        j=i-B_; c=C(gl(j,(0,1670),(d-B_,1770)),gl(j,(0,1040),(d-B_,1060)),gl(j,(0,1.16),(d-B_,1.34))); G=homen(c); PR=36; X,Y=XM-50,YM+30; near=(j+70)%(2*PR); p=key_(near,(0,RDY),(PR-10,BACK),(PR-1,HIT),(PR+5,FOLW),(PR+20,RDY)); p=dict(p,l=(-100,-250,60),lh='open'); fn,M_,m2,C9=pl9(X,Y,.52,p,P(MH,eyes=ey(.8,-.3,.2),x=dict(m='smile',cheek=.9)),1,band=0,rk=0); hx,hy=u9(M_,p['r'][0],p['r'][1]); a9=(p.get('ra',0)+p['rot'])-90; a=(X+270,Y-330); b=(X+1500,Y-900); fw=near>=PR; t=(near%PR)/float(PR); tt=t if fw else 1-t; x,y=arcp(tt,a,b,160); k=.95*(1-.5*tt)
        T1=110; oq=j-T1; out_=S((oq-2)/8.); ov=S((oq-9)/9.); eg=(XT-60+136*ov,YT-330-100*out_*(1-ov)); op=oq>=54; hnd=(XT+20,YT-460) if oq<2 else (eg[0]+6,eg[1]-70) if oq<22 else (XT+140,YT-420+40*abs(math.sin((oq-22)*.35))*(oq<54)); EC=(XT+76,YT-300)
        def F(s):
            shg(s,X,Y+6,190); shg(s,XT,YT+4,150,18); shg(s,XS+10,YS+4,190,18); table9(s,XT,YT,i,egg=oq<4,cups=2 if ov>=1 else 1,opened=op,lit=oq<10); fn(s); ncap(s,m2,M_); pan(s,hx,hy,a9,.95); M_.sl(s,m2['ar'])
            if oq>=4 and ov<1: egg9(s,eg[0],eg[1]+70,.55,0)
            snk9(XS,YS,i,(-.7,-.2,.35) if oq<0 else (-.6,.2,.4) if oq<60 else (0,0,.4),hnd,'pinch',K=.48,bk=(B_+40,B_+T1+76))(s)
            oq>=22 and spn(s,hnd[0]-6,hnd[1]+10,200,.62)
        w=c.p(x,y); ec=c.p(*EC); G=pic(G,c.L(F),NIG,litg(w[0],w[1],280,.55),lambda s:gold(s,w[0],w[1],k*c.z,0,i),(lambda s:tick9(s,*c.p(*a),(near-PR)/9.,1.1,c='#ffe9a0')) if PR<=near<PR+9 else None,litg(ec[0],ec[1],190,.5*S((oq-54)/10.)) if op else None,vign(.24))
        if i>=IR: r=gl(i,(IR,1300),(IR+16,150),(IR+26,150),(d-4,0),two=False); G.a=iris(np.ascontiguousarray(G.a[:,:,:3]),ec[0],ec[1]-10,r)
        return G
    return d,f
SHOTS=[e1,e2,e3]
