"""THE ECHO d: thunder. it has to go back as well"""
from ecb import *
from ecb import _pc
from ecp1 import snk9,lerp9,callp
from ecp2 import *
from ecp2 import key_,pl9,chair_,things,netc,sm9_,lp2
from ecp3 import *
from ecp3 import bgc,inc,outg,ballin,ballout,YP,comes,goes,farmc,cowplace,spn
import s0
DIM=s0.tintg((.86,.82,.95),(0,0,4))
def flashg(a,x=960,y=300):
    """light, all at once, and then slowly less"""
    return g(lambda G:cv2.addWeighted(G,1-.62*a,np.full_like(G,(255,246,214)),.62*a,0)) if a>.02 else None
def cx9(i,x,y,k,e=None,lit=0.,sq=0.,brow=1.): return lambda s:cloud9(s,x,y,k,i,e,lit,sq,brow)
def hole9(s,x,y,k=1.):
    """what's left of a wall when somebody with antlers has been through it"""
    with lwk(s,k),s.at(x,y,0,k): O=[(-150,150,1),(-176,40,1),(-150,-60,1),(-96,-110,1),(-110,-190,1),(-176,-250,1),(-190,-330,1),(-150,-300,1),(-140,-350,1),(-104,-330,1),(-70,-240,1),(-40,-190,1),(20,-196,1),(50,-250,1),(70,-340,1),(110,-360,1),(118,-310,1),(160,-330,1),(140,-250,1),(90,-190,1),(110,-110,1),(170,-50,1),(190,60,1),(150,160,1)]; s.shape(O,'#2a2240',10); [s.line(q,7,0,1) for q in([(-176,40),(-240,20),(-262,60)],[(190,60),(250,90)],[(-190,-330),(-220,-380)],[(160,-330),(210,-380),(250,-370)],[(150,160),(200,210)])]
def basketover(s,x,y,i,sh=0.,e=None):
    """upside down. somebody lives there now"""
    d=4*math.sin(i*1.9)*sh
    with s.at(x+d,y,0): s.shape([(-104,0),(-84,-118),(84,-118),(104,0)],'#2a2240',0); e and [eye(s,q*30,-52,17,20,e['px'],e['py'],e['up'],0,'#a07850',0,6,w=7) for q in(-1,1)]; [s.line([(-84+q*21,-118),(-104+q*26,0)],6,0,0) for q in range(9)]; [s.line([(-84-j*7,-118+j*40),(84+j*7,-118+j*40)],7,0,0) for j in range(3)]; s.line([(-108,0),(108,0)],11,0,0)
CNT=(kp(l=(-90,-190,60),r=(96,-190,100),rot=0),kp(l=(-90,-190,60),r=(130,-560,-80),rh='open',rot=-2),kp(l=(-130,-560,-100),r=(130,-560,-80),lh='open',rh='open',rot=0),kp(l=(-130,-560,-100),r=(130,-560,-80),lh='open',rh='open',rot=-10,f=((820,1085,0,0),(1130,900,0,0))))
def her9(i,X,Y,n,K=.46,sip=0): 
    """she counts too. with her eyes"""
    return n
def d1():
    """light first. then one can count"""
    d=420; FL=84; BM=FL+92; HT=BM+44; CR=HT+16
    def f(i):
        i=tw(i); w9=S((i-BM)/20.); c=C(gl(i,(0,1150),(BM-6,1150),(BM+20,1230),(HT-6,1260),(CR+4,2280),(d,2230)),gl(i,(0,820),(BM,840),(CR,900),(d,930)),gl(i,(0,.80),(BM,.80),(HT-6,.92),(CR+4,.94),(d,1.04))); G=crt(c,'s'); X=1560; j=i-FL; n=0 if j<14 else 1 if j<38 else 2 if j<62 else 3
        cx,cy=gl(i,(0,-360),(70,360),(d,400)),250; ec=None if i<FL-6 else dict(px=.5,py=.7) if i<BM+30 else dict(px=.2,py=.8); fl9=math.exp(-j/9.) if j>=0 else 0
        gone=i>=HT; m=None
        if i<BM: p=key_(i,(0,CNT[0]),(FL+14,CNT[1]),(FL+38,CNT[2]),(FL+62,CNT[3])); p=dict(p); p['hr']=0; m=P(MH,eyes=ey(.9,-.6,.1) if i<FL else ey(0,0,.98) if j<5 else ey(.9,-.4,.0) if j<14 else ey(.6,-.7,.2),x=dict(m='o' if i<FL+14 else 'tight')); rk9=0
        else: p=key_(i,(BM,CNT[3]),(BM+3,kp(l=(-150,-300,60),r=(150,-300,0),lh='open',rh='open',rot=-14,ra=20)),(BM+16,RDY),(HT-12,BACK),(HT-1,HIT)); m=P(MH,eyes=ey(.9,-.3,.0) if i<BM+16 else ey(.9,-.2,.2),x=dict(m='o' if i<BM+14 else 'tight',br=(4,-10) if i>BM+16 else (6,8))); rk9=i>=BM+8
        fn,M_,m2,C9=pl9(X,YP,.5,p,m,rk=rk9)
        def F(s):
            umpc(s,1080,CGY-6,.86); heap(s,2150,CGY+40,1.25,200,220,8,3,i) if i<CR else None; hid=i>=FL+4; shg(s,2060,YP+14,150,18)
            if i<FL+2: bask(s,1360,CGY+60,1.,7,4,i); marm(s,2060,YP+10,.98,1,i,dict(px=-.8,py=-.6,up=0),'O',R=(-40,-250))
            elif j<16: t=S((j-2)/12.); marm(s,2060-120*t,YP+10+30*t,.98*(1-.2*t),1,i,dict(px=-.8,py=-.6,up=0),'O',R=(-160,-330),down=t); bx,by=arcp(t,(1360,CGY+60),(1940,YP+30),260); s.at; basketover(s,bx,by,i) if t>.5 else bask(s,bx,by,1.,0,4,i)
            elif i<CR or 1: basketover(s,1940,YP+30,i,1.,dict(px=-.5,py=0,up=.05 if (i%50)>4 else .98)); i>=FL+16 and [s.shape([(1840-q*70+6*math.sin(q*3),YP+30)],'#000',0) if 0 else None for q in(0,)]
            # hers: one eye, two eyes
            sx,sy=1230,YP+16; se=(-.7,-.6,.1) if i<FL else (0,0,.98) if j<5 else (-.7,-.5,.3)
            i<HT+60 and snk9(sx,sy,i,se,(sx-110,sy-200-(60*(n>=1)+50*(n>=2)+40*(n>=3))*(i<BM)) if n and i<BM else None,'open',K=.46,ha=-100,bk=(30,HT-10))(s)
            if not gone: shg(s,X,YP+4,190); fn(s)
            netc(s)
            # it comes
            if BM<=i<CR+2:
                t=min(1,(i-BM)/float(HT-BM)); 
                if i<HT: P9=lambda t:(lerp9(330,1410,t**1.7),lerp9(420,YP-300,t**1.2)-240*math.sin(math.pi*t)*.5); x,y=P9(t); x0,y0=P9(max(0,t-.05)); k=.16+1.75*t**1.6; [s.line([(x+(x0-x)*(1.4+q*.2)+z*70*k,y+(y0-y)*(1.4+q*.2)-z*90*k),(x+(x0-x)*(3.2+q)+z*70*k,y+(y0-y)*(3.2+q)-z*90*k)],8,1,1,c='#fff0c0') for q,z in((0,-1),(1,0),(0,1))] if t>.1 else None
                else: u=(i-HT)/float(CR-HT); x,y=lerp9(1410,2700,u),YP-300-60*math.sin(math.pi*u); k=1.91; him9_=Mo(x-60,y+300,.5,-20*math.sin(i),-1,0); mz=pose(P(MH,eyes=ey(0,0,0),x=dict(m='o',es=1.3)),hs(him9_,-210,-420,150,'open',-1),hs(him9_,200,-400,-30,'open',1))
                thun(s,x,y,k,i*9,i); 
                if i>=HT: mm(s,him9_.x-160,him9_.y-20,.5,-1,mz,((700,1000),(1100,1010)),him9_.r,dy=0); rack(s,him9_.x-330,him9_.y-420,-60,.9,1)
            if HT<=i<HT+10: tick9(s,1410,YP-300,(i-HT)/10.,3.4,n=14,c='#fffaf0')
            if i>=CR:
                q=i-CR; hole9(s,2690,YP-330,1.25); [puffs(s,2690+z*190,YP-190+60*(z%2),(q-abs(z)*3)/40.,2.4,'#b8a8c0',7,z+5) for z in(-1,0,1) if 0<=q-abs(z)*3<40]
                [ (lambda t,a:s.shape([(2690+math.cos(a)*(120+t*13)-20,YP-330+math.sin(a)*(90+t*9)+t*t*.7-14),(2690+math.cos(a)*(120+t*13)+18,YP-330+math.sin(a)*(90+t*9)+t*t*.7-18),(2690+math.cos(a)*(120+t*13)+8,YP-330+math.sin(a)*(90+t*9)+t*t*.7+18)],'#8f8ab0',6))(q,z*.7+2.4) for z in range(8)] if q<34 else None
                # and there he is
                if q>=70:
                    u=S((q-70)/24.); X2=2690-210*u; f_,dy=_pc.wk(i,20,46,30) if q<100 else (FT,0); M2=Mo(X2,YP+20-40*(1-u),.5,0,-1,dy); m3=pose(P(MH,eyes=ey(.3*math.sin(i*.2),.1,.45) if q<150 else ey(.7,.6,.3),x=dict(m='wob')),hs(M2,-100,-190,60,'rest',-1),hs(M2,130,-260,-10,'fist',1)); 
                    with s.inside([(2000,0),(2000,2000),(3400,2000),(3400,0)]): mm(s,M2.x,M2.y,.5,-1,m3,f_,0,dy=M2.dy)
                    hband(s,m3,M2); hx,hy=u9(M2,130,-260); rack(s,hx,hy,-14,.92,1); M2.sl(s,m3['ar']); q>110 and [s.ell(M2.w(m3['head']['x'],m3['head']['y'])[0]+90*math.cos(i*.2+z*2.1),M2.w(m3['head']['x'],m3['head']['y'])[1]-110+20*math.sin(i*.2+z*2.1),10,10,'#ffd860',6) for z in range(3)]
        cl=lambda s:cloud9(s,cx,cy,1.05,i,ec,1. if 0<=j<5 or 0<=i-BM<4 else 0,.12*math.sin(i*.1)); bl=(lambda s:bolt(s,cx+130,cy+110,1.35,-14)) if 0<=j<8 else None
        a=shake(i,HT,18); b=shake(i,CR,22); e=shake(i,BM,8); return pic(G,bl,cl,c.L(F),DIM,flashg(fl9),vign(.22),sh=(a[0]+b[0]+e[0],a[1]+b[1]+e[1]))
    return d,f
NA,NB=(712,CGY+300),(604,CGY+34)                                              # the feet of the posts
def net2(s,bul=(0,0),h=430,w=5.): netq(s,(NA[0]-14,NA[1]-h),NA,(NB[0]-10,NB[1]-h*.80),NB,bul,nu=13,nv=8,w=w)
def d2():
    """one, two. and a net"""
    d=300; FL=22; BM=FL+62; LK=BM+34; PUL=LK+66
    def f(i):
        i=tw(i); j=i-FL; n=0 if j<12 else 1 if j<36 else 2; c=C(gl(i,(0,1420),(LK+4,1380),(LK+26,960),(d,1010)),gl(i,(0,900),(LK,900),(LK+26,960),(d,930)),gl(i,(0,.92),(LK+4,.94),(LK+26,1.06),(PUL,1.0),(d,.88))); G=crt(c,'s'); fl9=math.exp(-j/9.) if j>=0 else 0; X=1700; cx,cy=420,230
        if i<LK+30:
            p=key_(i,(0,CNT[0]),(FL+12,CNT[1]),(FL+36,CNT[2]),(BM,kp(l=(-60,-420,150),r=(60,-420,30),lh='open',rh='open',rot=0,dy=60,bl=100,br=100)),(BM+24,CNT[0])); m=P(MH,eyes=ey(.9,-.4,.1) if i<FL else ey(0,0,.98) if j<5 else ey(.6,-.7,.1) if i<BM else ey(0,0,.98) if i<BM+20 else ey(.9,.2,.1),x=dict(m='tight' if i<BM else 'wob' if i<BM+26 else 'o')); fl=-1; Xh=X; f_=None
        else:
            Xh=gl(i,(LK+30,X),(PUL-6,960)); wk9=i<PUL-6; f_,dy=_pc.wk(i,14,84,46); up=S((i-PUL-6)/22.); str9=3*math.sin(i*1.3)*(PUL+6<=i<PUL+28); p=kp(l=(200,-250-170*up,-20),r=(230,-330-170*up,-20),lh='fist',rh='fist',rot=6-4*up+str9*.5) if not wk9 else kp(l=(-60,-330,20),r=(130,-330,-20),lh='fist',rh='fist',rot=10,f=f_,dy=dy); m=P(MH,eyes=ey(.8,0,.15) if wk9 else ey(0,0,.9) if up<1 else ey(.8,-.4,.1),x=dict(m='tight',br=(4,-10))); fl=-1
        fn,M_,m2,_=pl9(Xh,YP if i<LK+30 else lerp9(YP,CGY+318,S((i-LK-30)/30.)),.5,p,m,fl,rk=0); up=S((i-PUL-6)/22.)
        def F(s):
            umpc(s,1080,CGY-6,.86); sx,sy=1330,YP+10; look=i>=LK-6
            hole9(s,2690,YP-330,1.25)
            # the marmot: under the basket, then with it
            out=i>=LK+34; mx=gl(i,(LK+34,1960),(PUL,770)); 
            if not out: basketover(s,1960,YP+30,i,1. if i<LK else .3,dict(px=-.5,py=0,up=.05 if (i%44)>4 else .98))
            elif i<PUL+4 or 1:
                hop=abs(math.sin(i*.5))*26*(i<PUL); my=lerp9(YP+10,CGY+30,S((i-LK-34)/30.)); shg(s,mx,my+4,130,16) if i<PUL else None
                marm(s,mx,my-hop,.88,1,i,dict(px=-.8,py=-.2,up=.05),'flat',R=(-160,-280-60*up) if i>=PUL-4 else (-110,-330),brow=5)
            snk9(sx if i<LK+34 else gl(i,(LK+34,1330),(LK+58,1130)),sy,i,(-.7,-.5,.1) if i<LK-8 else (-.8,.1,.15) if i<LK+30 else (-.7,-.1,.3),(sx-130,sy-170) if n and i<BM and i>=FL+12 else (sx-190,sy-150) if LK<=i<LK+32 else None,'open' if i<LK else 'open',K=.46,ha=-120,bk=(BM+10,PUL+10))(s)
            i<LK+30 and shg(s,Xh,YP+4,190); hh=190+240*up+6*math.sin(i*1.3)*(PUL+6<=i<PUL+28); 
            if i<PUL+4: netc(s)
            else: net2(s,(0,0),hh+60)
            fn(s)
            if BM<=i<BM+34: # a small one, for a start: it goes over their heads
                t=(i-BM)/34.; x,y=arcp(t,(-200,300),(2900,200),500); thun(s,x,y,.55+.5*math.sin(math.pi*t),i*11,i)
        cl=lambda s:cloud9(s,cx-80*S((i-LK)/20.),cy,1.05,i,dict(px=.5,py=.7),1. if 0<=j<5 or 0<=i-BM<4 else 0,.12*math.sin(i*.1)); bl=(lambda s:bolt(s,cx+130,cy+110,1.35,-14)) if 0<=j<8 else None; b=shake(i,BM,12)
        return pic(G,bl,cl,c.L(F),DIM,flashg(fl9),vign(.22),sh=b)
    return d,f
def hold3(s,i,strain=0.,far=1,near=1,her=1,dg=0.):
    """three, on two posts. dg: how far their heels have gone"""
    t=6*math.sin(i*1.7)*strain
    if far: marm(s,740+dg*.7,CGY+30,.84,-1 if 0 else 1,i,dict(px=-.7,py=-.2,up=.0) if strain<.3 else dict(px=0,py=0,up=.98),'flat' if strain>.2 else 'O',R=(-160,-320),r=8+12*strain+t*.3,brow=6)
    if her: snk9(1190+dg*.8,CGY+330,i,(-.7,-.3,.1) if strain<.3 else (0,0,.98),(1010+dg,CGY+130),'fist',K=.46,ha=-150,r=14*strain,bk=())(s)
def d3():
    """back. and back. and back"""
    A,B_,C_=96,206,300; d=404; FL=8; BM=FL+20; IN_=BM+16; WH=C_+34; REL=WH+20
    def f(i):
        i=tw(i); sh_=(0,0); j=i
        if i<A or i>=WH:
            T9=0.
            if i<A: T9=S((i-IN_)/float(A-IN_-4))**1.6 if i>=IN_ else 0; bx=2900*T9; c=C(gl(i,(0,900),(IN_,900),(A-20,1500),(A,2500)),gl(i,(0,930),(A,900)),gl(i,(0,.86),(A,.84))); st=1. if i>=IN_ else .1
            else: jj=i-WH; t=min(1.,jj/9.); bx=2900*(1-t)-0; wob=0 if t<1 else 420*math.exp(-(jj-9)/11.)*math.sin((jj-9)*.75); bx=bx if t<1 else -wob; c=C(gl(i,(WH,1700),(WH+10,900),(d,860)),gl(i,(WH,900),(d,900)),gl(i,(WH,.86),(WH+12,.80),(d,.9))); st=.6*math.exp(-max(0,jj-9)/14.)
            G=crt(c,'s'); by=YP-330; TH=(660+bx,by-10-40*math.sin(math.pi*min(1,bx/2900.)))
            def F(s):
                umpc(s,1080,CGY-6,.86); hole9(s,2690,YP-330,1.25); hold3(s,i,st,her=0,dg=40*st); 
                if IN_>i>=BM: t=(i-BM)/float(IN_-BM); x,y=lerp9(-420,640,t**1.3),lerp9(330,by,t); thun(s,x,y,.5+1.3*t,i*9,i); [s.line([(x-160-q*30,y-90+q*80),(x-420-q*60,y-190+q*80)],8,1,1,c='#fff0c0') for q in range(3)]
                if (IN_<=i<A) or (i>=WH and bx>0): thun(s,TH[0]-150,TH[1],1.8,i*3,i)
                net2(s,(bx,0),490,w=5. if abs(bx)<600 else 4.); hold3(s,i,st,far=0,dg=50*st)
                Xm=950+60*st; p=kp(l=(180,-420,-20),r=(236+50*st,-470,-20),lh='fist',rh='fist',rot=-(16+16*st)+3*math.sin(i*1.7)*st,f=((900,1085,0,0),(1060,1085,0,0))); m=P(MH,eyes=ey(.8,-.3,.05) if i<IN_ else ey(0,0,.98) if i<WH+40 else ey(.8,-.4,0),x=dict(m='grin' if st>.3 else 'tight' if i<WH else 'o',br=(6,-12))); pl9(Xm,CGY+318,.5,p,m,-1,rk=0)[0](s)
                if i>=WH and bx<=0: # and off it goes
                    q=(i-WH-9)/30.; x,y=660-1500*q,by-460*q; q<1.2 and thun(s,x-150,y,1.8*(1-.5*q),-i*14,i); q<1 and [s.line([(x+150+z*20,y-100+z*90),(x+520+z*60,y+20+z*90)],10,1,1,c='#fff0c0') for z in range(3)]
                if IN_<=i<IN_+10: tick9(s,560,by,(i-IN_)/10.,3.,n=12,c='#fffaf0')
            fl9=math.exp(-(i-FL)/9.) if i>=FL and i<A else 0; cl=(lambda s:cloud9(s,330-(c.x-900)*.12,220,1.05,i,dict(px=.5,py=.7),1. if 0<=i-FL<5 else 0,.12*math.sin(i*.1))); sh_=shake(i,IN_,16) if i<A else shake(i,WH+9,18); return pic(G,cl,c.L(F),DIM,flashg(fl9),vign(.22),sh=sh_)
        # on the other side
        k=i-A; c=C(gl(i,(A,1500),(B_,1440),(C_,1400)),gl(i,(A,820),(WH,860)),gl(i,(A,.98),(B_,1.06),(WH,1.2))); G=c.bg('sky1',.05,-160,-120,1.2); c.cut(G,'far1',.13,300,260,.62); c.cut(G,'other',1.,0,0,1.); BR=26; e=max(0,k-BR); X=gl(i,(A+BR,900),(A+BR+16,1080),(B_-6,1330),(B_+10,1352),(WH,1352)); st_=i>=B_+6; trm=2.5*math.sin(i*2.1)*(1 if i<C_-30 else 1.6); GX,GY=1770,1190
        ge=dict(px=.3,py=.6,up=.4) if k<BR else dict(px=-.7,py=-.2,up=.3) if i<B_+40 else dict(px=-.7,py=-.1,up=.1) if i<C_ else dict(px=-.7,py=-.2,up=0); fcl=-1
        nose=S((i-B_-46)/10.)*(1-S((i-B_-74)/8.))
        def F(s):
            shg(s,GX,GY+4,170,16)
            if k<BR: r=S((k-6)/18.); [s.line([(1060-60*r*q,700+z*70),(1020-70*r,700+z*96),(980-60*r*z,740+z*110)],7*r+1,0,1) for q in(1,) for z in(-1,0,1)]
            else:
                q=k-BR; O=[(830,420,1),(900,476,1),(990,560,1),(1000,640,1),(984,800,1),(1070,910,1),(1118,1010,1),(1140,1096,1),(850,1100,1),(770,900,1),(760,640,1)]; s.shape(O,'#2a2240',9)
                q<26 and [(lambda t,a:s.shape([(1080+t*(12+a*3)-18,760+a*70-t*4+t*t*.7),(1080+t*(12+a*3)+20,750+a*70-t*4+t*t*.7),(1080+t*(12+a*3)+6,790+a*70-t*4+t*t*.7)],'#8fa0bd',6))(q,z) for z in(-2,-1,0,1,2)]; q<36 and [puffs(s,1090,820+z*110,(q-abs(z)*3)/36.,1.6,'#d8d4dc',6,z+4) for z in(-1,0,1) if q>=abs(z)*3]
                # the net, a very long way from home, and what's in it
                y0=800; tx,ty=X+trm,y0+trm*.5; TP=[(560,520),(560,1080)]; W9=lambda u,v:(lambda bx,by:(bx,by))(*(lambda t:(560+(tx+250-560)*math.sin(math.pi*u)**.32,(520+560*u)+(ty-(520+560*u))*0+ (0)))(0)); 
                Ls=[]; 
                for z in range(-4,5): yy=ty+z*66; ex=tx+210*math.sqrt(max(0,1-(z/4.6)**2)); s.line([(760,ty+z*40),(ex-120,ty+z*62),(ex,yy*.5+ty*.5+z*30)],5,0,0,c='#5a5048')
                thun(s,tx,ty,1.55,-12+trm,i)
                for z in range(-3,4): a=z*.42; s.line([(tx+math.cos(a+t)*0+225*math.cos(a)*math.cos(t),ty+240*math.sin(a)*1.0+0*t) if 0 else (tx+250*math.cos(t)*math.cos(a*.0)-10,ty+250*math.sin(t)) for t in np.linspace(-1.25,1.25,9)],0.1,0,0) if 0 else None
                [s.line([(tx-160+z*70,ty-250*math.sqrt(max(.05,1-((-160+z*70)/262.)**2))),(tx-130+z*74,ty),(tx-160+z*70,ty+250*math.sqrt(max(.05,1-((-160+z*70)/262.)**2)))],5,0,0,c='#5a5048') for z in range(0,6)]; [s.line([(tx-240,ty+z*62),(tx+60,ty+z*66),(tx+math.sqrt(max(1,1-(z*66/255.)**2))*0+250*math.sqrt(max(0,1-(z*66/262.)**2)),ty+z*62)],5,0,0,c='#5a5048') for z in(-3,-2,-1,0,1,2,3)]
                if i<C_ and st_: [s.line([(tx-30+z*60,ty-300-8*(i%4<2)),(tx-30+z*66,ty-334-8*(i%4<2))],6,1,1) for z in(-1,0,1)]
            goat(s,GX-70*nose+26*(1-S((i-A-BR)/6.))*0,GY,1.15,fcl,i,ge,chew=1 if not(k>=BR and k<BR+34) and i<C_-4 else 0,brow=5 if BR<=k<BR+30 or i>C_-10 else 0,r=-4*nose)
            if B_+56<=i<B_+66: tick9(s,X+236,790,(i-B_-56)/10.,.6,n=6,r0=20)
        if i>=C_: # and then not any more
            u=(i-C_)/float(WH-C_); 
            def F2(s):
                shg(s,GX,GY+4,170,16); O=[(830,420,1),(900,476,1),(990,560,1),(1000,640,1),(984,800,1),(1070,910,1),(1118,1010,1),(1140,1096,1),(850,1100,1),(770,900,1),(760,640,1)]; s.shape(O,'#2a2240',9); jj=i-C_
                if jj<4:
                    with s.inside([(0,0),(1400,0),(1400,1500),(0,1500)]): thun(s,X-jj*150,800,1.5,-30*jj,i)
                [s.line([(1130+z*0,640+z*80),(1130+330*math.exp(-jj/9.),640+z*80)],9*math.exp(-jj/10.)+.5,0,1) for z in range(6)] if jj<22 else None; r9=10*math.exp(-jj/10.); 
                goat(s,GX-120*(1-math.exp(-jj/3.))*math.exp(-jj/16.),GY,1.15,fcl,i,dict(px=-.7,py=-.2,up=0) if jj<18 else dict(px=0,py=.1,up=.3),chew=1 if jj>=22 else 0,brow=6 if jj<18 else 0,r=r9); [s.line([(1700+q*40-jj*16,1180+20*(q%3)),(1720+q*40-jj*18,1160+20*(q%3))],5,0,1,c='#6f9f4a') for q in range(6)] if jj<16 else None
            sh_=shake(i,C_,14); return pic(G,c.L(F2),vign(.14),sh=sh_)
        sh_=shake(k,BR,14) if k>=BR else ((3*(k%4<2)*(k>10),0)); return pic(G,c.L(F),vign(.14),sh=sh_)
    return d,f
def things9(s,x,y,t,kind,i):
    """what a cloud has on it"""
    if kind=='bolt': bolt(s,x,y,.7,i*9)
    elif kind=='flake': [s.line([(x-math.cos(a)*34,y-math.sin(a)*34),(x+math.cos(a)*34,y+math.sin(a)*34)],11,0,0) for a in np.linspace(i*.1,i*.1+3.14,4)[:-1]]; [s.line([(x-math.cos(a)*32,y-math.sin(a)*32),(x+math.cos(a)*32,y+math.sin(a)*32)],5,0,0,c='#eaf6ff') for a in np.linspace(i*.1,i*.1+3.14,4)[:-1]]
    elif kind=='hail': s.ell(x,y,22,21,'#eaf6ff',7); s.ell(x-7,y-7,6,5,'#ffffff',0)
    elif kind=='umb': from9(s,x,y,i)
    elif kind=='sun': s.ell(x,y,40,40,'#ffd860',8); [s.line([(x+math.cos(a)*52,y+math.sin(a)*52),(x+math.cos(a)*70,y+math.sin(a)*70)],7,1,1,c='#ffc848') for a in np.linspace(i*.05,i*.05+6.283,9)[:-1]]
    elif kind=='can': s.shape([(x-40,y-30,1),(x+30,y-30,1),(x+30,y+34,1),(x-40,y+34,1)],'#8fb4c4',7); s.line([(x+30,y+20),(x+78,y-24)],11,0,0); s.line([(x-40,y-20),(x-70,y),(x-40,y+24)],8,0,0)
    elif kind=='sock': s.shape([(x-16,y-50),(x+16,y-50),(x+16,y+10),(x+50,y+30),(x+40,y+48),(x-10,y+40),(x-18,y+10)],'#d9604c',7)
def from9(s,x,y,i):
    from ecp1 import umb
    umb(s,x,y,.5,i*6)
def d4():
    """it hadn't heard itself before"""
    d=262; HT=52; RUN=150
    def f(i):
        i=tw(i); j=i-HT; ds=S((i-RUN)/70.); G=cv2.addWeighted(im3('sky1')[60:1140,300:2220],ds,im3('sky2')[200:1280,300:2220],1-ds,0); c=C(960,700,1.); 
        G=G.copy(); c.cut(G,'far1'+('s' if ds<.5 else ''),.12,-300,420,.9); c.cut(G,'vale'+('s' if ds<.5 else ''),.3,-300,560,.62) if 1 else None
        cx,cy=(1180,400) if i<HT else (1180+ (60*math.exp(-j/12.)*math.cos(j*.5)) + (900*S((i-RUN)/80.)**1.3),400-20*math.sin(j*.2)*(j<60)); k=1.15*(1-.45*S((i-RUN+20)/60.)); sq=(.55*math.exp(-j/9.)*math.cos(j*.7) if j>=0 else 0); fl9=math.exp(-j/9.) if j>=0 else 0
        e=dict(px=-.6,py=.5) if i<14 else dict(px=-.8,py=.4) if i<30 else dict(px=-.5,py=.5) if i<HT else dict(px=.5*math.sin(j*.9),py=.5*math.cos(j*.9)) if j<40 else dict(px=-.6,py=.6) if i<RUN else dict(px=.7,py=.1); bw=1. if i<18 else -1.
        KS_=('bolt','hail','flake','umb','hail','can','bolt','sun','hail','sock','flake','bolt','hail','flake')
        def F(s):
            if j>=6 and i<RUN+60: [s.line([(x,y),(x-10,y+60)],6,1,1,c='#cfe0f4') for q in range(46) for x,y in[(cx-430*k+((q*137)%860)*k,cy+110+((q*89+i*36)%900))]] 
            if j>=8:
                for q,kd in enumerate(KS_): t=(j-8-q*6); 0<=t<40 and things9(s,cx-360+((q*211)%720),cy+90+t*t*.75+t*4,t,kd,i+q*3)
            cloud9(s,cx,cy+sq*40,k,i,e,1. if 0<=j<5 else 0,sq,bw)
            if bw<0 and i<HT: [s.line([(cx-230+z*40,cy-330-z*z*6),(cx-240+z*50,cy-380-z*z*6)],7,1,1) for z in(-1,0,1)]
            if j>=40: [s.shape([(cx+(-170+z*340)*k,cy+(-90)*k+((i*2+z*20)%50)),(cx+(-186+z*340)*k,cy-56*k+((i*2+z*20)%50)),(cx+(-170+z*340)*k,cy-44*k+((i*2+z*20)%50)),(cx+(-154+z*340)*k,cy-56*k+((i*2+z*20)%50))],'#bfe0f4',6) for z in(0,1)] if i<RUN+40 else None
            if i<HT: t=i/float(HT); P9=lambda t:(lerp9(-300,cx-180,max(0,t)**1.2)+min(0,t)*900,lerp9(980,cy+30,max(0,t)**.9)-min(0,t)*600); x,y=P9(t); u,v=P9(t-.06); thun(s,x,y,1.8-.7*t,-i*11,i); [s.line([(x+(u-x)*(1.6+q*.2)+z*60,y+(v-y)*(1.6+q*.2)+z*60),(x+(u-x)*(3.4+q)+z*60,y+(v-y)*(3.4+q)+z*60)],8,1,1,c='#fff0c0') for q,z in((0,-1),(1,0),(0,1))]
            if 0<=j<16: tick9(s,cx,cy,j/16.,6.,n=16,c='#fff0c0'); [ (lambda a,t:s.shape([(cx+math.cos(a)*t*34-20,cy+math.sin(a)*t*26-10+t*t*.6),(cx+math.cos(a)*t*34+18,cy+math.sin(a)*t*26-16+t*t*.6),(cx+math.cos(a)*t*34+4,cy+math.sin(a)*t*26+20+t*t*.6)],'#3a3050',7))(z*.7,j) for z in range(9)]
        return pic(G,F,s0.tintg((.9+.1*ds,.87+.13*ds,.96+.04*ds)),flashg(fl9),vign(.16),sh=shake(i,HT,22))
    return d,f
def eveg(c):
    """home at six o'clock"""
    return out9(c,'e')
D5=(('court',150),('dog',46),('bel',46),('tra',56),('roo',46),('two',176))
def d5():
    """doubles. and everybody gets their own"""
    d=sum(q[1] for q in D5)
    def f(i):
        i=tw(i); q0=0; n=''; j=0; L=[]
        for a_,l in D5:
            if i<q0+l: n,j=a_,i-q0; break
            q0+=l
        def ebg(c,k,p=.2,ox=-300,oy=60,sc=.9): G=c.bg('sky3',.05,-160,-120,1.2); c.cut(G,'far1e',p,ox,oy,sc); c.cut(G,k+'e',1.,0,0,1.); return G
        HT=14; B=22; o=S((j-HT+5)/4.)*(1-S((j-HT-1)/3.))+S((j-B)/3.)*(1-S((j-B-12)/4.)); pp=1.; sh_=(0,0)
        if n=='court':
            c=C(gl(j,(0,1420),(150,1360)),940,gl(j,(0,.90),(150,.84))); G=crt(c,'e'); HS=[12+q*13 for q in range(10)]; X=1720; KD=('cuck','cock','bark','cowd','dong','hart','choo','achoo','bark','skein'); TH,MR=[],[]
            Km=[(0,RDY)]; 
            for q,h in enumerate(HS):
                if q%2==0: Km+=[(h-8,BACK),(h-1,HIT),(h+4,FOLW),(h+11,RDY)]
            p=key_(j,*Km,sp=3.5); fn,M_,m2,C9=pl9(X,YP,.5,p,P(MH,eyes=ey(.9,-.2,.2),x=dict(m='smile',cheek=.9))); last=max([h for q,h in enumerate(HS) if q%2 and h<=j] or [-99]); nx=min([h for q,h in enumerate(HS) if q%2 and h>j] or [999]); mh=S((j-nx+7)/6.); aft=max(0,1-(j-last)/8.); up_=max(mh,aft); Rm=(-190-60*aft,-280-40*math.sin(up_*3)); ra=-20-70*aft+40*mh*(aft<=0); n2=int(gl(j,(0,14),(130,0)))
            MX,MY=1330,YP+40; b9=math.radians(ra); MC=(MX+Rm[0]*.92+230*.92*math.sin(b9),MY+Rm[1]*.92-230*.92*math.cos(b9))
            def F(s):
                umpc(s,1080,CGY-6,.86); hole9(s,2690,YP-330,1.25); n2>0 and heap(s,2150,CGY+40,1.25,240,330,n2,3,i); snk9(1080,CGY-6-468,i,(-.7,.1,.3) if (j//13)%2 else (.6,.1,.3),None,K=.40,bk=(40,))(s); shg(s,MX,MY+4,140,18); shg(s,X,YP+4,190); fn(s)
                s.line([(1500,YP+20),(1540,YP-10),(1590,YP+22),(1560,YP+40)],46,0,0) if 0 else s.shape([(1500,YP+60),(1490,YP+20),(1540,YP),(1620,YP+10),(1640,YP+50),(1600,YP+70)],'#f4f4ee',8); s.line([(1530,YP+18),(1540,YP+56)],5,1,1)    # the plaster: he doesn't need it any more
                marm(s,MX,MY,.92,1,i,dict(px=-.8,py=-.1,up=.05),'smile',R=Rm,L=(150,-190),cast=0,rk=(ra,1.0),brow=4)
                for q,h in enumerate(HS): T0=C9 if q%2==0 else MC; ballin(s,KD[q],j,h-22,h,T0,k=.6 if KD[q]!='dong' else .8); ballout(s,KD[q],j,h,h+30,(1450,YP-360) if q%2==0 else (1060,YP-330),k=.6 if KD[q]!='dong' else .8); tick9(s,*((1450,YP-360) if q%2==0 else (1060,YP-330)),(j-h)/9.,1.3)
                netc(s)
        elif n=='dog': c=C(1000,870,1.2); G=ebg(c,'farm'); DX,DY=900,1240; F=lambda s:(shg(s,DX-10,DY+2,140,16),dog(s,DX,DY,1.12,1,i,dict(px=.6,py=-.3,up=.1) if j>HT+4 or j<HT-2 else dict(px=0,py=0,up=.98),o,ear=o*.6,wag=1 if j>HT else 0),comes(s,'bark',j,HT,(DX+190,DY-250),k=.6),goes(s,'bark',j,B,(DX+230,DY-240),(300,-80),.8))
        elif n=='bel': c=C(1200,740,1.06); G=ebg(c,'tower',.2,-200,340); a_=22*math.sin((j-2)*.23)*S(j/8.); F=lambda s:(bell9(s,1200,506,a_,1.12,1.2*math.sin((j-2)*.23+.9)),comes(s,'dong',j,HT,(1230,760),k=.7),goes(s,'dong',j,B,(1240,820),(460,-160),1.2,24))
        elif n=='tra':
            c=C(gl(j,(0,1760),(56,2060)),760,.92); G=c.bg('sky3',.05,-160,-120,1.2); c.cut(G,'far1e',.13,-100,300,.62); c.cut(G,'valee',.8,-1200,240,.95); TX,TY=1560+8.*j,872; pp=.8
            def F(s): train(s,TX,TY,.72,i); comes(s,'choo',j,HT,(TX-20,TY-260),k=.4); goes(s,'choo',j,B-4,(TX-10,TY-330),(-140,-190),.9,36); [s.ell(TX-60-q*70-((j*6)%70),TY-300-q*30-((j*2)%30),24+q*7,20+q*6,'#ffe8d8',7) for q in range(3)]
        elif n=='roo': c=C(1600,760,1.15); G=ebg(c,'farm',.2,-200,40); RX,RY=1520,930; F=lambda s:(roo(s,RX,RY,1.15,1,i,dict(px=.6,py=-.3,up=.98 if o>.4 else .1),o,-4*o,wing=o,st9=o),comes(s,'cock',j,HT,(RX+190,RY-350),k=.4),goes(s,'cock',j,B,(RX+270,RY-370),(330,-70),1.15,26))
        else:
            c=C(gl(j,(0,1570),(176,1580)),gl(j,(0,900),(176,880)),gl(j,(0,1.12),(176,1.34))); G=ebg(c,'tree',.2,-300,250); BX,BY,EX=1380,1250,1760; H2=30; B2=62; OK9=98; o=S((j-H2+5)/4.)*(1-S((j-H2-1)/3.))+S((j-B2)/3.)*(1-S((j-B2-16)/5.)); hug=S((j-OK9)/8.); ex=lerp9(EX,1560,hug)
            e1=dict(px=.6,py=-.4,up=.2) if j<H2 else dict(px=0,py=0,up=.98) if j<H2+8 else dict(px=.6,py=-.1,up=.1) if j<OK9 else dict(px=0,py=0,up=.0) if j<OK9+14 else dict(px=0,py=0,up=.98); e2=dict(px=-.6,py=0,up=.3) if j<B2+8 else dict(px=-.6,py=-.3,up=0) if j<OK9 else dict(px=0,py=0,up=.98)
            def F(s):
                shg(s,BX,BY+2,170,18); shg(s,ex,BY+2,150,18); badger(s,BX,BY+30,.95,1,i,e1,'o' if o>.4 else 'smile' if j<OK9+8 else 'laugh',L=(180,-190) if hug<.4 else (150,-250),R=(-60,-190),down=1.-hug); 
                if hug<.4: x,y=BX+171,BY-150; s.shape([(x-26,y-8,1),(x+30,y-8,1),(x+30,y-34,1),(x-26,y-34,1)],'#c84a6a',7); s.shape([(x-26,y-34,1),(x-34,y-62,1),(x+22,y-66,1),(x+30,y-34,1)],'#e86a8a',7); s.ell(x+2,y-46,14,14,None,11); s.ell(x+2,y-46,14,14,None,5,c='#f2c23c')
                hen9(s,ex,BY-20*math.sin(math.pi*hug),.95,1,i,e2,.6*hug*(j<OK9+30),0,r=-9*hug); 
                if hug>.5: limb(s,[(BX+84,BY-170),(BX+150,BY-120),(ex+46,BY-150)],'#c99a4e',32); s.ell(ex+50,BY-150,21,20,'#4a4552',7)
                comes(s,'hart',j,H2,(BX+10,BY-330),k=.6)
                if B2<=j<OK9: t=(j-B2)/float(OK9-B2); x,y=arcp(min(1,t*1.25),(BX+110,BY-360),(EX-10,BY-330),70); hart(s,x,y,.25+.75*S(t*2.4)-.5*S((t-.8)/.2),8*math.sin(j*.4),j)
                if j>=OK9+6: [ (lambda t,z:hart(s,1470+190*math.sin(z*2.3)+16*math.sin(t*8+z),BY-380-330*t,.34*(1-t)+.04,10*math.sin(j*.2+z),j))(((j*1.0+z*11)%44)/44.,z) for z in range(4) if (j-OK9-6)>z*11%44]
        return pic(G,c.L(F,p=pp),vign(.16),sh=sh_)
    return d,f
SHOTS=[d1,d2,d3,d4,d5]
