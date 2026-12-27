"""FIVE O'CLOCK SHADOW c: lost property"""
from fsb import *
from fsb import _pc
from fs_who import *
from fsp1 import case9,hat9
from fsp2 import swim,sm9_,shadeU,walls
import fsp2
C2=fsp2.C
FLS=1130
def tiep(s,a,b,sag=20): m=((a[0]+b[0])/2,(a[1]+b[1])/2+sag); s.line([a,m,b],7,0,0); s.line([a,m,b],3,0,0,c='#f4e6c8')
SHO=dict(ballerina=556,gorilla=520,flag=700,conductor=560,lady=425,child=335,lion=420,umbrella=560,giraffe=560,stand=690)
def stand9(s,t,k=1.):
    """a hat stand. from behind it could be somebody"""
    lb(s,[(0,-10),(0,-300),(0,-600)],[36,34,40]); [lb(s,[(0,-600),(q*70,-650),(q*110,-740)],[34,28,24]) for q in(-1,1)]; [lb(s,[(q*80,-664),(q*130,-690),(q*170,-740)],[24,22,20]) for q in(-1,1)]; [lb(s,[(0,-120),(q*70,-60),(q*110,-6)],[32,28,26]) for q in(-1,1)]; s.shape([(-60,-640),(-70,-560),(0,-520),(70,-560),(60,-640),(0,-670)],B9,5)
WHO['stand']=stand9
TT=dict(ballerina=17,gorilla=4,flag=9,conductor=17,lady=4,child=10,lion=4,umbrella=0,giraffe=0,stand=0)
def hang(c,n,X,sw=0.,k=.78,Y=250,rod=170):
    """one of them, on the rail. two layers"""
    f=WHO[n]; h=SHO[n]
    def fn(s):
        with s.at(960,80,sw):
            with s.at(0,(rod+h*k)/1.1,0,k/1.1): f(s,TT[n])
    M_=aff(c,X,Y,1.1,1.1,0,0,960,80)
    def hk(s):
        with s.at(X,Y,sw): s.line([(-14,4),(-12,-16),(6,-22),(16,-8),(0,10),(0,rod-34)],8,0,0); s.line([(-84,rod+6),(0,rod-36),(84,rod+6)],10,0,0)
    return shad(fn,M_,.80,(74,58,120)),c.L(hk)
SNO=lambda **k:nn(eyes=k,mouth='shut')
def rl9(L,c,items,off=0,sw=lambda j:0.):
    for j,(n,x) in enumerate(items): a,b=hang(c,n,x+off,sw(j)); L+=[b,a]
def b2():
    """lost property: shadows"""
    d=300; BEL,INN,TRN,ARR,FEEL,HK,PTD,LOOK,AHA=12,20,40,92,100,128,172,200,232; K=.47
    IT=[('umbrella',1290),('child',1580),('conductor',1880),('lady',2190),('giraffe',2520),('gorilla',2860),('ballerina',3160)]
    def f(i):
        c=C2(gl(i,(0,2050),(ARR,1980),(d,1990)),gl(i,(0,700),(ARR,735),(d,745)),gl(i,(0,.84),(ARR,.92),(PTD,.98),(d,1.0))); G=c.bg('shop',1.); L=[]; sg=5*math.exp(-max(0,i-BEL)/40.)*(i>=BEL)
        rl9(L,c,IT,0,lambda j:(1.2+sg)*math.sin(i*.11+j*1.3))
        # the mole, with the hook, and then without
        mx=gl(i,(0,2560),(TRN+6,2560),(ARR,2010),(d,2010)); wk_=TRN+6<i<ARR; w=i*.5; ft=((-46+34*math.sin(w),-14*max(0,math.cos(w))),(46-34*math.sin(w),-14*max(0,-math.cos(w)))) if wk_ else None; fl=1 if i<TRN else -1; MY=FLS+90
        ho=i<TRN+6; fe=sm9_(i,FEEL,PTD-6,7.); K2=.98
        a1=T(i,(0,(120,-380,-80)),(TRN,(110,-330,-60)),(TRN+8,(150,-260,-10)),(FEEL,(190,-440,-30)),(FEEL+10,(170,-500,-60)),(FEEL+18,(200,-540,-80)),(HK-4,(196,-470,-10)),(HK,(220,-452,0)),(HK+12,(190,-520,-60)),(HK+22,(230,-600,-80)),(PTD-8,(120,-170,30)),(LOOK,(40,-330,-120)),(AHA-8,(120,-170,30)),(AHA,(70,-470,-90)),(AHA+34,(130,-190,30)))
        a2=T(i,(0,(110,-300,-80)),(TRN+8,(100,-220,10)),(FEEL,(130,-380,-20)),(FEEL+14,(180,-430,-30)),(HK+12,(140,-420,-30)),(PTD-8,(-120,-150,140)),(d,(-120,-150,140)))
        gl_=sm9_(i,LOOK-4,AHA-8,6.); sq=.5*math.exp(-abs(i-HK)/2.)*(i>=HK)
        # them
        X=gl(i,(0,560),(INN,640),(ARR-14,1660),(d,1690)); up=gl(i,(0,330),(ARR-24,330),(ARR-4,60),(d,60)); up+=8*math.sin(i*.12); M_=Mo(X,FLS+70-up,K,gl(i,(0,26),(ARR-20,24),(ARR,0),(d,0)),1); hon=.35*math.exp(-(i-HK)/5.)*math.cos((i-HK)*.9) if i>=HK else 0
        m=P(MH,eyes=T(i,(0,ey(.8,-.3,.1)),(ARR-10,ey(.9,.2,.3)),(FEEL+4,ey(.7,.0,.2)),(FEEL+14,ey(0,0,.98)),(HK,ey(.4,.2,.0)),(HK+14,ey(.2,-.8,.3)),(PTD,ey(.6,.8,.3)),(PTD+22,ey(.95,.0,.3)),(AHA,ey(.95,-.2,.1))),x=T(i,(0,dict(m='o',br=(10,0))),(ARR-10,dict(m='smile')),(FEEL+4,dict(m='tight')),(HK,dict(m='o',br=(20,0))),(HK+14,dict(m='tight')),(PTD,dict(m='sad')),(AHA,dict(m='smile',cheek=.8)))); m['head']['sx']=m['head'].get('sx',1)*(1+hon*.2); m=blink(i,m,60,HK+30,AHA+30)
        pt=sm9_(i,PTD,AHA-4,6.)
        if i<ARR-14: fm=swim(M_,i,m)
        else: m=pose(m,hs(M_,-140,-300,140,'open',-1),hs(M_,130-30*pt,-300+150*pt+18*math.sin(i*.8)*pt,-20+110*pt,'point' if pt>.5 else 'open',1)); fm=him9(M_,m,((810,1085-14,0),(990,1085-24,0)))
        nx=X-gl(i,(0,-330),(ARR-14,-330),(ARR,250),(d,250)) if 0 else gl(i,(0,900),(INN,960),(ARR-20,1370),(d,1390)); ny=FLS+130; n=blink(i,SNO(**T(i,(0,dict(px=.7,py=-.4,up=.2)),(ARR-6,dict(px=.8,py=-.2,up=.35)),(HK+2,dict(px=.8,py=-.4,up=.0)),(HK+20,dict(px=.0,py=.0,up=.45)),(PTD,dict(px=.7,py=-.1,up=.4)),(AHA+4,dict(px=.7,py=-.5,up=.2)))),50,HK+30,AHA+20); S_=Sn(nx,ny,.42,0,-1); hd_=(nx+64,ny-140); nm=P(n,af=S_.h(hd_[0],hd_[1],-60,'fist','af',1,30)); so=M_.tip(m)
        for fn_,x_,y_ in((lambda s:sn(s,n,960,1000,KS,-1,cosy_=False,sh=False),nx,ny),(lambda s:mole(s,960,1000,KU*K2/1.,fl),mx,MY)): L.append(shad(fn_,aff(c,x_,y_,.5/KS*1.0,-.16*.5/KS,.8*.5/KS),.42))
        def FG(s):
            if ho: hook9(s,mx+118,MY-380-0,300 if 0 else 250,4)
            fm(s) if 0 else None
            sn(s,nm,nx,ny,.42,-1,0,cosy_=False,sh=False); fm(s); mole(s,mx,MY,K2,fl,i,a2,a1,mouth=T(i,(0,'flat'),(TRN,'o'),(TRN+20,'smile'),(HK,'o'),(HK+8,'smile'),(LOOK,'flat'),(AHA,'o'),(AHA+10,'smile')),walk=ft,gl9=gl_,nose=.3*math.sin(i*.9)*(TRN+10<i<ARR),squ=sq); tiep(s,hd_,so)
        return pic(G,*L,c.L(FG),vign(.18))
    return d,f
def b2b():
    """all there is"""
    d=300; V=10.5; IT=['child','umbrella','ballerina','giraffe','gorilla','conductor','lady','lion','flag','stand']; GAP=300; STOP=None; K=.52
    X0=1980; TOT=(X0+190-0); 
    def f(i):
        STP=246; run=min(i,STP); off=-V*max(0,run-6); 
        c=C2(gl(i,(0,1860),(d,1860)),gl(i,(0,742),(d,742)),gl(i,(0,.95),(STP,1.0),(d,1.06))); G=c.bg('shop',1.); L=[]
        xs=[1660+V*(STP-6)-GAP*(len(IT)-1-j) for j in range(len(IT))]; brk=6*math.exp(-(i-STP)/12.)*math.cos((i-STP)*.42) if i>=STP else 0
        for j,(n,x) in enumerate(zip(IT,xs)):
            X=x+off
            if 700<X<3300: sw=(4.*min(1,i/20.)+1.5*math.sin(i*.2+j) if i<STP else 0)+brk*1.4; a,b=hang(c,n,X,sw,k=.86,rod=150); L+=[b,a]
        near=[x+off-1540 for x in xs]; j=min(range(len(IT)),key=lambda q:abs(near[q])); q=near[j]; px=max(-1,min(1,q/170.)); it=IT[j]
        M_=Mo(1500,FLS+110-50+7*math.sin(i*.12),K,0,1); last=IT[j]=='stand'; seen=last and i>=STP-30
        shake_=8*math.sin(i*.7) if not seen and px<-.1 else 0
        m=P(MH,eyes=ey(.4+.55*px if not seen else .9,-.45,.1 if px>0 else .35),x=dict(m='smile') if px>.25 else dict(m='tight') if px>-.2 else dict(m='sad')); m['head']['r']=m['head'].get('r',0)+shake_*.7
        if seen: 
            u=i-STP+30; hg=S((u-28)/7.); rev=u>54; m=P(MH,eyes=ey(.9,-.3,0) if not rev else ey(.0,.0,.5),x=dict(m='grin',cheek=1.) if not rev else dict(m='tight')); M_.x+=74*hg; m=pose(m,hs(M_,-90+210*hg,-420+120*hg+40*(1-hg)*math.sin(u*.8),-60+50*hg,'open',-1),hs(M_,120+60*hg,-430-60*hg-40*(1-hg)*math.sin(u*.8),-40-100*hg,'open',1)); fm=him9(M_,m,((810,1075,0),(990,1062,0)),arms=('ar',))
        else: m=pose(m,hs(M_,-120,-250,100,'open',-1),hs(M_,120,-250,70,'open',1)); fm=him9(M_,m,((810,1075,0),(990,1062,0)))
        m=m; nx,ny=1200,FLS+130; ne=dict(px=.4+.5*px,py=-.4,up=.3) if not seen else dict(px=.8,py=-.3,up=.35) if i<STP+30 else dict(px=0,py=0,up=.5); n=blink(i,SNO(**ne),70,190,STP+38); S_=Sn(nx,ny,.46,0,-1); hd_=(nx+70,ny-154); nm=P(n,af=S_.h(hd_[0],hd_[1],-60,'fist','af',1,30)); so=M_.tip(m)
        mx,my=2440,FLS+140; pr=S((i-STP+4)/5.); a1=(110+10*math.sin(i*.35),-300-40*math.sin(i*.35),-60); a2=(-60+10*math.cos(i*.35),-260-40*math.cos(i*.35),-120)
        if i>=STP: a1,a2=(150,-250,-20),(-110,-160,130)
        if i>=STP+24: a1,a2=(150,-290,-50),(-150,-290,-130)
        L.append(shad(lambda s:sn(s,n,960,1000,KS,-1,cosy_=False,sh=False),aff(c,nx,ny,.55/KS,-.16*.5/KS,.8*.5/KS),.42)); L.append(shad(lambda s:mole(s,960,1000,KU,-1),aff(c,mx,my,.5/KS,-.16*.5/KS,.8*.5/KS),.42))
        def FG(s): sn(s,nm,nx,ny,.46,-1,0,cosy_=False,sh=False); fm(s); tiep(s,hd_,so); crank(s,mx-150,my-250,i if i<STP else STP); mole(s,mx,my,1.0,-1,i,a2,a1,mouth='smile' if i<STP else 'o' if i<STP+24 else 'flat')
        return pic(G,*L,c.L(FG),vign(.18))
    return d,f
def crank(s,x,y,i):
    """a handle that moves the rail"""
    a=i*.35; s.line([(x,y),(x,y+270)],16,0,0); s.line([(x,y),(x,y+270)],8,0,0,c='#a8b0bc'); s.shape([(x-60,y+262),(x+60,y+262),(x+70,y+276),(x-70,y+276)],'#a8b0bc',7); s.ell(x,y,46,46,'#a8b0bc',8); X,Y=x+math.cos(a)*74,y+math.sin(a)*54; s.line([(x,y),(X,Y)],14,0,0); s.line([(x,y),(X,Y)],6,0,0,c='#e8b04a'); s.ell(X,Y,15,15,'#c8464c',7)
# ------------------------------------------------------------------ trying on
SEG=88; ORD=['ballerina','gorilla','flag','conductor','lady']
def cloth9(c,M_,m,feet,t,amp=1.):
    """he is a flag. he is drawn lying down and then the wind gets him"""
    def f(G):
        s=Sheet(); s.lw=.85; mm(s,M_.x,M_.y,M_.k,M_.flip,m,feet,M_.r); s.c=None; a=np.ascontiguousarray(s.a[:,:,:4]); xs=np.arange(W,dtype=np.float32); x0=430.; q=np.clip((xs-x0)/900.,0,1.3); dy=(q*66*np.sin(xs*.011-t*.42)*amp).astype(np.float32); mx=np.repeat(xs[None],H,0); my=np.arange(H,dtype=np.float32)[:,None]+dy[None]; a=cv2.remap(a,mx,my.astype(np.float32),cv2.INTER_LINEAR)
        A9=np.float32(aff(c,1010,720,.625*1.0,.625*1.0,0,0,960,540)); a=cv2.warpAffine(a,A9,(W,H),flags=cv2.INTER_AREA); al=a[:,:,3:].astype(np.uint16); return ((G[:,:,:3].astype(np.uint16)*(255-al)+a[:,:,:3].astype(np.uint16)*255)//255).clip(0,255).astype(np.uint8) if PRE9 else ((G[:,:,:3].astype(np.uint16)*(255-al)+a[:,:,:3].astype(np.uint16)*al)//255).astype(np.uint8)
    return fs_cast.g_(f)
PRE9=True
def b3():
    """he does what they do. he can't help it"""
    d=SEG*5+18; X0,Y0=950,FLS+66; OFW=530; K=.5
    def f(i):
        j=min(4,i//SEG); t=i-j*SEG; off9=i>=SEG*5; n=ORD[j]; ON=16
        c=C2(gl(i,(0,1245),(d,1255)),gl(i,(0,800),(d,800)),gl(i,(0,1.0),(d,1.05)),0,shake(i,j*SEG+ON,9 if n!='gorilla' else 24)); G=c.bg('fit',1.); L=[]; g=t-ON; u=S(g/6.)
        BB=dict(K=K,yg=FLS,gx=OFW/33.,gy=2.,ln=0.,wk=1.1)
        # the one that is taken off, and the one that is put on
        def fly(nm,q,out):
            f_=WHO[nm]; Q=S(q); x=(950+OFW)+((480-950-OFW)*Q if out else 0); y=FLS+(-260*math.sin(Q*math.pi*.5)-180*Q if out else -900*(1-Q)); r=-70*Q if out else 14*(1-Q); return shad(lambda s:at9(s,r,lambda:f_(s,TT[nm],KU*.5/.5)),aff(c,x,y,.55/KS*(1-.55*Q if out else 1),.55/KS*(1-.55*Q if out else 1)),.6)
        if j>0 and t<11 and not off9: L.append(fly(ORD[j-1],t/11.,1))
        if off9: L.append(fly(n,(i-SEG*5)/11.,1)) if i-SEG*5<11 else None
        if 9<=t<ON and not off9: L.append(fly(n,(t-9)/7.,0))
        # him
        rise=60*S(t/9.)*(1-S((t-ON+3)/3.)) if not off9 else 60*S((i-SEG*5)/9.); 
        if j==0 and t<ON: rise=60*(1-S((t-ON+3)/3.))
        sq=26*math.exp(-g/4.)*math.cos(g*.7) if g>=0 else 0; M_=Mo(X0,Y0-rise,K,0,1); act=g>=0 and not off9; fm=None; ph=g
        face=T(g,(0,dict(m='o',br=(20,0))),(12,dict(m='tight')),(46,dict(m='wob')))
        look=ey(.0,.0,.2) if (g//22)%2 else ey(.95,-.1,.2)
        if not act: m=pose(P(MH,eyes=ey(.0,.7,.1),x=dict(m='tight')),hs(M_,-150,-330+12*math.sin(i*.6),150,'open',-1),hs(M_,150,-330-12*math.sin(i*.6),-10,'open',1)); fm=him9(M_,m,((810,1080,0),(990,1064,0)))
        elif n=='ballerina':
            v=ph%60; sp=v<34; fx=math.cos(v/34.*4*math.pi) if sp else 1.; fx=fx if abs(fx)>.22 else .22*(1 if fx>=0 else -1); M_.flip=1; m=P(MH,eyes=ey(0,0,.0) if sp else look,x=face); up=30
            if sp: m=pose(m,hs(M_,-70,-660,-60,'open',-1,-70),hs(M_,80,-660,-120,'open',1,-70)); ft=((900,1085,68),(960,900,40,60))
            else: a=S((v-34)/9.); M_.r=16*a; m=pose(m,hs(M_,-190,-420,190,'open',-1),hs(M_,230,-520,-30,'open',1)); m['head']['r']=m['head'].get('r',0)-14*a; ft=((900-230*a,1085-250*a,60),(940,1085,60))
            M_.y-=up*K*.6; fm=lambda s:mm(s,M_.x,M_.y,M_.k,1,m,ft,M_.r,dy=0,sx=fx)
        elif n=='gorilla':
            b=(TTG(g)//5)%2; v=TTG(g)%64; M_.dy=90; m=P(MH,eyes=look,x=dict(m='o',br=(-6,14)) if v<40 else dict(m='grin',br=(-6,14))); jx=5*math.sin(g*.9)
            if v<40: m=pose(m,hs(M_,-60+30*b,-330-50*b,-10,'fist',-1,90),hs(M_,70-10*(1-b),-330-50*(1-b),190,'fist',1,90))
            else: m=pose(m,hs(M_,-190,-600+16*math.sin(g*.9),-90,'fist',-1),hs(M_,190,-600-16*math.sin(g*.9),-90,'fist',1))
            fm=him9(M_,m,((720,1085,0),(1080,1085,0)),dy=90,arms=('al','ar'))
        elif n=='flag':
            S9=Mo(560,540,.8,90,1); m=P(MH,eyes=ey(.0,.0,.0),x=dict(m='wob')); m['head']['r']=m['head'].get('r',0)-30*0; S9.x,S9.y=330,560; m=pose(m,hs(S9,-110,-150,96,'open',-1),hs(S9,110,-150,84,'open',1)); fm='flag'; L.append(('cl',S9,m))
        elif n=='conductor':
            a=math.sin(g*.52); b=math.sin(g*.52+.6); cc=math.cos(g*.26); M_.r=8*cc; m=P(MH,eyes=ey(0,0,.98) if (g//30)%2==0 else ey(.0,.0,.05),x=dict(m='grin',br=(0,-14)) if a>0 else dict(m='tight',br=(0,-14))); m['head']['r']=m['head'].get('r',0)+14*a; m=pose(m,hs(M_,-190-40*cc,-400+130*b,-140,'fist',-1),hs(M_,190+40*cc,-440-150*a,-50,'pinch',1)); fm=him9(M_,m,arms=('ar',))
        elif n=='lady':
            per=max(5,15-int(g/9)); q=int(g/per)%2 if g<60 else 2; w=math.sin(g*.44)
            if q==0: M_.x-=80; M_.dy=40; M_.r=16; m=pose(P(MH,eyes=ey(.9,.2,.45),x=dict(m='tight')),hs(M_,-70,-210,80,'fist',-1),hs(M_,210,-300+8*w,-10,'fist',1)); f_,_=_pc.wk(g,15,40,20); fm=him9(M_,m,f_,dy=40)
            elif q==1: M_.x+=150; M_.dy=190; M_.r=52; m=P(MH,eyes=ey(.9,-.3,.0),x=dict(m='o',br=(14,0))); m['head']['r']=m['head'].get('r',0)-52; X_,Y_=M_.x,M_.y; m=pose(m,M_.h(X_+190+20*w,Y_-10,90,'fist',-1,1,30),M_.h(X_+250-20*w,Y_+4,90,'fist',1,1,30)); fm=him9(M_,m,((830,960,0,-50),(960,940,0,-40)),dy=190,arms=('al','ar'))
            else: a=S((g-60)/6.); M_.dy=210*a; m=pose(P(MH,eyes=ey(.6*math.sin(g*.5),.6*math.cos(g*.5),.0),x=dict(m='wob',br=(10,0))),hs(M_,-150,-100,170,'open',-1),hs(M_,150,-100,10,'open',1)); fm=sitl(M_,m,210*a)
        if act: 
            ks_=.5; sh=lambda s:(None if n=='x' else (WHO[n](s,g,KU) if n!='lady' else ladyd(s,g,KU)) if not(n=='gorilla') else gor(s,TTG(g),KU)); L+=bent(c,lambda s:at9(s,0,lambda:sh(s)),X0,Y0,**BB)
        L2=[q for q in L if isinstance(q,tuple)and len(q)==3 and q[0]=='cl']; L=[q for q in L if not(isinstance(q,tuple)and len(q)==3 and q[0]=='cl')]
        # the mole on the left, hooking them down; and her
        hk=T(t,(0,30),(9,-6),(ON+6,8)) if not off9 else 24; mx,my=430,FLS+120; a1=(150,-330-20*math.sin(t*.3)*(t<16),-60); nod=2*math.sin(i*.5)*(g>30); bt9=(math.sin(g*.52)*20 if n=='conductor' and act else 0)
        nx,ny=2050,FLS+130; e=dict(px=.7,py=-.3,up=.3) if (i//70)%3!=2 else dict(px=.0,py=.0,up=.4); sip=sm9_(i,SEG+30,SEG+52)+sm9_(i,3*SEG+34,3*SEG+58); nb=blink(i,SNO(**e),40,130,214,300,380); L.append(shad(snl(960,1000,KS*.84,1,nb,sip,None),aff(c,nx,ny,.55/KS,-.16*.5/KS,.8*.5/KS),.42)); L.append(shad(lambda s:mole(s,960,1000,KU,1),aff(c,mx,my,.5/KS,-.16*.5/KS,.8*.5/KS),.42))
        def FG(s):
            hook9(s,mx+156,my-300,430,hk); mole(s,mx,my,1.0,1,i,(-60,-200+bt9,-140),a1,mouth='smile' if g>6 else 'flat',look=.3,r=nod); snl(nx,ny,.44,1,nb,sip,i)(s)
            if g in range(0,8) and not off9: [s.ell(X0+q*(120+16*g),Y0-6-3*g,22-2*g,17-2*g,'#e8d0a8',5) for q in(-1,1)]
        LL=[c.L(FG)]
        if fm=='flag': LL.append(cloth9(c,L2[0][1],L2[0][2],((800,1085,60),(1000,1085,60)),g,min(1,g/8.)+.0))
        elif fm: LL.append(c.L(fm))
        return pic(G,*L,*LL,vign(.18))
    return d,f
def TTG(g): return g
def at9(s,r,fn,x=960,y=1000):
    with s.at(x,y,r): fn()
def b3b():
    """and one for her"""
    d=230; ON,LK,UP_,RO,EN,US,SP=30,48,74,86,122,150,176; X0,Y0=1040,FLS+100; OFW=620
    def f(i):
        r=S((i-UP_)/8.)*(1-S((i-EN)/7.)); rr=S((i-RO)/3.)*(1-S((i-EN)/5.)); c=C2(gl(i,(0,1240),(UP_,1240),(RO+6,1250),(d,1230)),gl(i,(0,790),(d,775)),gl(i,(0,1.0),(UP_,1.02),(RO+6,1.08),(EN+20,1.03),(d,1.05)),0,(11*math.sin(i*2.3)*rr,8*math.cos(i*2.9)*rr)); G=c.bg('fit',1.); L=[]
        BB=dict(K=.52,yg=FLS,gx=OFW/40.,gy=2.5,ln=0.,wk=1.1)
        def fly(nm,q): Q=S(q); return shad(lambda s:at9(s,12*(1-Q),lambda:WHO[nm](s,TT[nm],KU)),aff(c,X0+OFW,FLS-900*(1-Q),.52*1.1/KS,.52*1.1/KS),.6)
        g=i-ON
        if 18<=i<ON: L.append(fly('lion',(i-18)/12.))
        if i>=ON: bmp=.10*math.exp(-g/4.)*math.cos(g*.8); L+=bent(c,lambda s:at9(s,-5*r,lambda:lion9(s,i,KU*(1-bmp),.3*r+.7*rr*(1+.12*math.sin(i*1.9)),cup9=None)),X0,Y0,**BB)
        else: L.append(shad(snl(960,1000,KS*.84,-1,nn(mouth='shut'),0.,None),aff(c,X0,Y0,.6/KS,-.16*.5/KS,.8*.5/KS),.42*(1 if i<14 else max(0,1-(i-14)/4.))))
        # her
        e=T(i,(0,dict(px=.0,py=.0,up=.4)),(16,dict(px=-.3,py=-.9,up=.1)),(ON,dict(px=.0,py=.0,up=.0)),(LK,dict(px=.9,py=-.3,up=.2)),(LK+16,dict(px=.0,py=.0,up=.45)),(UP_-2,dict(px=.7,py=-.2,up=.5)),(RO,dict(px=.6,py=-.1,up=.97)),(EN+4,dict(px=.6,py=.0,up=.4)),(US,dict(px=.0,py=.0,up=.4)),(SP+34,dict(px=.0,py=.0,up=.55)))
        n=blink(i,nn(eyes=e,mouth='o' if r>.4 else 'shut'),40,US+16,SP+30); hop=20*math.sin(math.pi*max(0,min(1,(i-ON)/8.))); sip=sm9_(i,SP,SP+26); sx=X0
        q=1.45; S_=Sn(X0,Y0-hop,.62,-5*r+7*rr*0,-1)
        # him, afloat, and the mole
        mx,my=380,FLS+130; bl=S((i-RO)/8.)*(1-S((i-EN-8)/26.)); M_=Mo(700-0*bl,Y0-90-150*bl+8*math.sin(i*.12),.5,-38*bl+3*math.sin(i*.1),1); m=P(MH,eyes=T(i,(0,ey(.8,.5,.2)),(ON,ey(.95,.0,.1)),(RO,ey(0,0,.98)),(EN+14,ey(.9,.1,.0)),(US,ey(.9,.3,.0))),x=T(i,(0,dict(m='tight')),(ON,dict(m='o',br=(8,0))),(RO,dict(m='grin',br=(10,0))),(EN+14,dict(m='o',br=(22,0))))); m=pose(m,hs(M_,-150-20*bl,-330-120*bl+14*math.sin(i*(.12+.9*bl)),150,'open',-1),hs(M_,150-50*bl,-330-160*bl-14*math.sin(i*(.12+.9*bl)),-10,'open',1)); fm=him9(M_,m,((810,1080,0),(990,1064,0)))
        L.append(shad(lambda s:mole(s,960,1000,KU,1),aff(c,mx,my,.5/KS,-.16*.5/KS,.8*.5/KS),.42))
        def FG(s):
            hook9(s,mx+156,my-300,430,T(i,(0,30),(ON-12,-6),(ON+6,8))); mole(s,mx,my,1.0,1,i,(-60,-200-200*bl,-140),(150,-330-20*math.sin(i*.3)*(i<ON),-60),mouth='o' if RO<=i<EN+30 else 'smile',look=.3,gl9=1.3*bl,r=-7*bl); fm(s); so=M_.tip(m); tiep(s,(X0+ -96,Y0-hop-190),so)
            snl(X0,Y0-hop,.62,-1,n,sip,i,r=0)(s)
            if rr>.05: [s.line([(X0+100+w*70+14*math.sin(i+w),Y0-330-w*26+q*(40+34*w)) for q in np.linspace(-1,1,7)] if 0 else [(X0+110+w*62+ (26+8*w)*math.cos(q),Y0-318+(44+34*w)*math.sin(q)) for q in np.linspace(-.9,.9,7)],7,1,1) for w in(0,1,2) if (i+w)%3]
        return pic(G,*L,c.L(FG),vign(.18))
    return d,f
# ------------------------------------------------------------------ out in the street again
def poster(s,x,y,k=1.):
    with s.at(x,y,-2,k):
        s.shape([(-190,-290,1),(190,-296,1),(194,290,1),(-186,296,1)],'#fbf2dc',8.5); s.shape([(-168,-268,1),(168,-274,1),(172,268,1),(-164,274,1)],'#8f3a4a',6); s.shape([(-30,-272),(30,-272),(150,120),(-150,120)],'#c25a50',0); s.ell(0,60,148,150,'#ffe9a8',7)
        [s.shape([(X+math.cos(a)*(q%2 and 11 or 25),-0+Y+math.sin(a)*(q%2 and 11 or 25),1) for q,a in enumerate(np.linspace(-1.571,4.712,11)[:-1])],'#ffe9a8',5) for X,Y in((-110,-216),(0,-226),(110,-218),(-96,240),(0,238),(100,236))]
def b4():
    """somebody small, on loan. it skips"""
    d=300; V=5.; PX=3350; STP,SEE,US,PT,GO=150,166,214,226,262; PER=16; Y0=GY5+110; OF9=430; K=.5; X_=lambda i:gl(i,(0,900),(STP,PX-470),(d,PX-470)) if 0 else (PX-800-V*2.2*max(0,STP-i) if i<STP else PX-800)
    def f(i):
        x=X_(i); c=C2(x+gl(i,(0,140),(STP,220),(d,250)),760,gl(i,(0,.90),(STP,.92),(SEE+20,.98),(d,1.0))); c.pk=1; G=c.bg('skya',.1,-400,-160,1.2); c.cut(G,'park',1.,0,0,1.); al=walls(c,'park'); L=[]
        u=(i%PER)/float(PER); y=-54*4*max(0,(u-.08)*(.62-u))/.29 if .08<u<.62 else 0; sq=14*math.exp(-((u-.62)%1.)*9.) 
        U=[(lambda s:at9(s,0,lambda:child9(s,i,KU*1.15,PER)),x+OF9)]
        lx=x-560; lw_=math.sin(i*.24); U.append((lambda s:at9(s,3*lw_,lambda:lion9(s,i,KU*(1+.03*lw_))),lx+OF9*.72))
        L.append(c.L(lambda s:poster(s,PX,GY5-470,1.0))); L.append(shad(lambda s:mm(s,960,1000,KS,1,pose(P(MH),hs(cn()(),-190,-560,-130,'open',-1),hs(cn()(),190,-560,-50,'open',1)),FT,0),aff(c,PX+4,GY5-470+186,.2/KS,.2/KS),1.,(34,22,46))); L.append(shadeU(c,U,.55,al,fold=None))
        a=u*2*math.pi+.6; M_=Mo(x,Y0+y,K,0,1,20*(1 if y==0 else 0)); e=T(i,(0,ey(.4,.3,.5)),(40,ey(.0,.0,.5)),(76,ey(.4,.3,.5)),(SEE,ey(.95,-.3,.0)),(PT,ey(.95,-.3,.0)),(PT+16,ey(.0,.0,.1)),(GO,ey(.95,-.2,.1))); xx=T(i,(0,dict(m='tight')),(40,dict(m='sad')),(76,dict(m='tight')),(SEE,dict(m='o',br=(22,0))),(PT+16,dict(m='o',br=(16,0))),(GO,dict(m='grin',br=(0,-14)))); m=P(MH,eyes=e,x=xx); 
        h=(170+20*math.cos(a),-260+34*math.sin(a)); pt=S((i-PT)/5.); r_=hs(M_,h[0],h[1],20,'fist',1) if pt<.1 else hs(M_,230,-520,-30,'point',1); m=pose(m,hs(M_,-h[0],h[1],160,'fist',-1),r_); tk=1 if y<-6 else 0; ft=((820,1085-40*tk,24*tk,-30*tk),(980,1085-54*tk,24*tk,30*tk)); fm=him9(M_,m,ft,dy=M_.dy,arms=('ar',))
        nx=lx+40; ny=Y0+20; n=blink(i,SNO(**T(i,(0,dict(px=.8,py=-.1,up=.45)),(54,dict(px=.0,py=.0,up=.45)),(90,dict(px=.8,py=-.1,up=.4)),(SEE-8,dict(px=.8,py=-.6,up=.1)),(US,dict(px=.0,py=.0,up=.45)),(US+20,dict(px=.8,py=-.5,up=.3)))),30,100,SEE+22); S_=Sn(nx,ny,.42,0,-1)
        for fn_,q,w in((lambda s:mm(s,960,1000+y*KU,KS,1,m,ft,0),x,1),(lambda s:child9(s,i,KU*1.15,PER),x,1)): 
            if w and fn_.__code__.co_names[0]=='child9': L.append(shad(fn_,aff(c,q,Y0,.5/KS,.22*.5/KS*1.0,3.4*.5/KS),.5,clip=lambda A:fsp2._cl(A,c.p(0,GY5)[1],0,None)))
        L.append(shad(lambda s:lion9(s,i,KU),aff(c,nx,ny,.5/KS,.26*.5/KS,2.8*.5/KS),.5,clip=lambda A:fsp2._cl(A,c.p(0,GY5)[1],0,None)))
        def FG(s): snl(nx,ny,.42,-1,n,sm9_(i,104,128),i)(s); fm(s); y>-4 and (i%PER)>9 and [s.ell(x+q*(90+8*((i%PER)-9)),Y0-4,13,10,'#efd9a8',5) for q in(-1,1)]
        return pic(G,*L,c.L(FG),vign(.16))
    return d,f
SHOTS=[b2,b2b,b3,b3b,b4]
