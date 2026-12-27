"""FIVE O'CLOCK SHADOW d: the theatre"""
from fsb import *
from fsb import _pc
from fs_who import *
from fsp1 import hat9,case9
from fsp2 import swim,sm9_
import fsp2
C2=fsp2.C
SX0,SY0=1200,1006                                                             # the middle of the sheet, where the floor of it is
def rab(s,t=0,k=1.):
    with s.at(0,0,0,k): s.shape([(-150,0),(-200,-120),(-170,-260),(-60,-330),(60,-300),(120,-180),(130,-60),(160,-10),(150,2),(0,4)],B9,5); s.ell(-206,-92,48,46,B9,5); s.ell(90,-380,104,88,B9,5); s.shape([(170,-410),(214,-370),(190,-340),(150,-330)],B9,4); lb(s,[(60,-440),(20,-560),(-30,-700)],[50,66,34]); lb(s,[(96,-450),(110,-580),(90,-730)],[50,66,34]); lb(s,[(90,-250),(160,-230),(190,-260)],[46,40,36]); s.shape([(40,-30),(210,-30),(230,2),(40,2)],B9,5)
def swan(s,t=0,k=1.):
    with s.at(0,0,0,k): s.shape([(-330,-140),(-250,-180),(-140,-250),(20,-240),(140,-180),(190,-110),(150,-40),(0,-6),(-160,-20),(-260,-70)],B9,5); lb(s,[(130,-120),(230,-220),(190,-370),(110,-460),(130,-560),(210,-580)],[90,66,50,44,42,44]); s.shape([(200,-604),(250,-590),(320,-550),(250,-552),(200,-556)],B9,4); s.shape([(-200,-200),(-290,-330),(-160,-300),(-120,-360),(-20,-250)],B9,5)
def ship9(s,t=0,k=1.):
    with s.at(0,0,0,k): 
        s.shape([(-300,-190,1),(-250,-20),(-180,0),(180,0),(260,-60),(330,-210,1),(200,-170),(-160,-160)],B9,5); s.limb([(0,-150),(0,-400),(0,-760)],[26,22,14],B9,4); s.shape([(-150,-690),(0,-700),(150,-690),(196,-600),(170,-500),(0,-520),(-150,-500),(-110,-600)],B9,5); s.shape([(-190,-470),(0,-484),(190,-470),(240,-360),(210,-240),(0,-262),(-190,-240),(-140,-360)],B9,5); [(lb(s,[(0,-742),(q*50,-764),(q*76,-806)],[22,20,14]),lb(s,[(q*48,-764),(q*96,-770),(q*116,-792)],[16,14,11]),lb(s,[(q*30,-756),(q*34,-790),(q*30,-816)],[14,12,10])) for q in(-1,1)]; s.shape([(180,-190),(330,-300),(340,-290),(240,-160)],B9,4); s.shape([(-300,-200),(-300,-300),(-200,-290),(-190,-170)],B9,4)
def oak(s,t=0,k=1.,r=1.):
    with s.at(0,0,0,k): s.shape([(-110,2),(-60,-40),(-46,-200),(-60,-400),(60,-400),(46,-200),(62,-40),(116,2),(0,8)],B9,5); n=11; s.shape([(math.cos(q/n*6.283)*290*r*(1+.05*math.sin(q*2.7)),-530+math.sin(q/n*6.283)*230*r*(1+.06*math.cos(q*1.9))) for q in range(n)],B9,5); [s.ell(math.cos(q*.785)*250*r,-530+math.sin(q*.785)*196*r,84*r,74*r,B9,5) for q in range(8)]
def bare(s,t=0,k=1.):
    with s.at(0,0,0,k): tree9k(s)
def tree9k(s):
    s.shape([(-110,2),(-60,-40),(-46,-200),(-56,-400),(0,-430),(56,-400),(46,-200),(62,-40),(116,2),(0,8)],B9,5)
    for p,w in((((-20,-380),(-100,-500),(-190,-560),(-280,-600)),(60,46,32,18)),(((20,-380),(110,-490),(190,-540),(290,-640)),(60,46,32,18)),(((0,-380),(-10,-540),(20,-660),(-10,-770)),(60,44,30,16)),(((-120,-510),(-130,-610),(-180,-700)),(34,26,14)),(((130,-500),(130,-620),(180,-730)),(34,26,14)),(((6,-600),(60,-660),(80,-740)),(28,20,12)),(((-150,-540),(-220,-520),(-290,-500)),(26,18,12)),(((190,-540),(260,-530),(310,-500)),(26,18,12))): lb(s,p,w)
def chand(s,t=0,k=1.):
    """it hangs. its top is at 0,-840"""
    with s.at(0,0,0,k):
        lb(s,[(0,-836),(0,-700),(0,-560)],[16,16,30]); s.shape([(-40,-600),(-60,-520),(-30,-440),(0,-380),(30,-440),(60,-520),(40,-600)],B9,5); s.ell(0,-360,22,24,B9,5)
        for q in(-1,1):
            for w,h in((120,-520),(230,-500),(320,-540)): lb(s,[(q*20,-470),(q*w*.5,-430),(q*w*.95,h+50),(q*w,h)],[26,22,18,18]); s.shape([(q*w-30,h,1),(q*w+30,h,1),(q*w+16,h+22),(q*w-16,h+22)],B9,4); s.shape([(q*w-11,h-60,1),(q*w+11,h-60,1),(q*w+11,h+2,1),(q*w-11,h+2,1)],B9,4)
        s.shape([(-30,-600,1),(30,-600,1),(16,-578),(-16,-578)],B9,4); [s.line([(q*170,-448),(q*170,-400)],5,0,0,c=B9) or None for q in(-1,1)] if 0 else None
CND=[(q*w,h-74) for q in(-1,1) for w,h in((120,-520),(230,-500),(320,-540))]
def moo(pose_='open',r=0):
    def f(s):
        M_=Mo(960,1000,KS,r,1); m=P(MH)
        if pose_=='open': m=pose(m,hs(M_,-190,-520,-130,'open',-1),hs(M_,190,-520,-50,'open',1))
        if pose_=='rest': m=pose(m,hs(M_,-90,-190,60,'rest',-1),hs(M_,100,-190,60,'rest',1))
        mm(s,960,1000,KS,1,m,FT,r)
    return f
def SL(n):
    """outline of a turn, in picture sheet coordinates (feet 960,1000; KU to a unit)"""
    if n.startswith('moo'): return sil('fs:'+n,moo(n[4:] or 'open'))
    f=dict(rab=rab,swan=swan,ship=ship9,oak=oak,bare=bare,chand=chand,bud=lambda s,t=0,k=1.:oak(s,t,k,.62))[n]
    def d(s):
        with s.at(960,1000,0,KU): f(s,0,1.)
    return sil('fs:'+n,d)
def bendp(p,a=0.,r=0.,sx=1.,sy=1.,dx=0.,dy=0.,py=1000.,px=960.):
    """bend with the height, turn, squash, move"""
    q=p-np.array([px,py]); h=np.clip(-q[:,1]/700.,-.3,1.4); q=np.stack([(q[:,0]+a*np.sign(h)*h*h)*sx,q[:,1]*sy],1); t=np.radians(r); q=np.stack([q[:,0]*np.cos(t)-q[:,1]*np.sin(t),q[:,0]*np.sin(t)+q[:,1]*np.cos(t)],1); return q+np.array([px+dx,py+dy])
HOUSE=[None]
def housem():
    """light: 1 on the sheet, less elsewhere"""
    if HOUSE[0] is None:
        a=im('stage'); h,w=a.shape[:2]; m=np.zeros((h//4,w//4),np.float32); cv2.fillPoly(m,[np.int32([[x/4,y/4] for x,y in((390,1012),(438,800),(470,620),(440,430),(402,300),(392,150),(2008,150),(1998,300),(1960,430),(1930,620),(1962,800),(2008,1012))])],1.); m=np.maximum(m,cv2.GaussianBlur(m,(0,0),46)*.75); HOUSE[0]=np.ascontiguousarray((cv2.resize(m,(w,h))*255).astype(np.uint8))
    return HOUSE[0]
def stagebg(c,on=1.):
    """the house is dark, the sheet isn't"""
    G=c.bg('stage',1.); m=cv2.warpAffine(housem(),c.m(1.),(W,H),flags=cv2.INTER_LINEAR); lo=np.array([.40,.34,.50])
    m3=(m.astype(np.uint16)*int(256*on))>>8; k=np.stack([int(256*l)+((m3*int(256*(1.02-l)))//255) for l in lo],-1).astype(np.uint32); return np.clip((G.astype(np.uint32)*k)>>8,0,255).astype(np.uint8)
def sheetm(c): 
    p=[c.p(*q) for q in((396,1010),(438,800),(470,620),(440,430),(402,300),(392,150),(2008,150),(1998,300),(1960,430),(1930,620),(1962,800),(2004,1010))]; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(p)],255); return m
def onsheet(c,fn,X=SX0,Y=SY0,K=.5,a=.88,al=None): q=K/KS; return shad(fn,aff(c,X,Y,q,q),a,(70,50,110),clip=al)
def crowd(s,c,i,up=0.,clap=0.,duck=0.):
    """the backs of heads, darker than the house. animals"""
    g=random.Random(5); col='#2a1c38'; RIM=(0x8a,0x62,0x78); CI=(0x2a,0x1c,0x38)
    for r,(y,n,k) in enumerate(((1250,9,.86),(1420,8,1.1))):
        for j in range(n):
            x=120+j*(2300/(n-1))+(130 if r else 0)+g.uniform(-24,24); kd=g.randrange(6); h=-up*70*abs(math.sin(i*.42+j*1.7+r))-26*up+4*math.sin(i*.06+j*2.1); 
            with s.at(x,y+h+duck*30,3*math.sin(i*.09+j),k):
                s.shape([(-110,260),(-104,60),(-60,20),(60,20),(104,60),(110,260)],col,6,ink=None) if 0 else s.shape([(-110,260),(-104,60),(-60,20),(60,20),(104,60),(110,260)],col,6,c=CI); s.ell(0,-40,70,76,col,6,c=CI); s.line([(math.cos(a)*70,-40+math.sin(a)*76) for a in np.linspace(3.5,5.95,9)],6,1,1,c=RIM); s.line([(-100,74),(-66,24)],6,1,1,c=RIM); s.line([(100,74),(66,24)],6,1,1,c=RIM)
                if kd==0: [s.shape([(q*30,-100),(q*64,-180),(q*76,-84)],col,6,c=RIM) for q in(-1,1)]
                if kd==1: [lb(s,[(q*30,-100),(q*50,-170),(q*44,-240)],[34,40,24],col) for q in(-1,1)]
                if kd==2: s.shape([(-90,-96),(90,-96),(80,-110),(50,-112),(44,-180),(-44,-180),(-50,-112),(-80,-110)],col,6,c=RIM)
                if kd==3: [s.ell(q*66,-92,34,34,col,6,c=RIM) for q in(-1,1)]
                if kd==4: s.ell(0,-124,38,32,col,6,c=RIM)
                if kd==5: s.shape([(-30,-104),(-10,-160),(6,-112),(30,-156),(30,-100)],col,6,c=RIM)
                if clap>0: 
                    b=16*abs(math.sin(i*.9+j)); [lb(s,[(q*96,80),(q*120,-40),(q*(16+b),-190)],[44,38,34],col) for q in(-1,1)]
def water(s,i,h,a,f=.02):
    s.shape([(-300,1220,1),(-300,1004-h,1)]+[(x,1004-h+a*math.sin(x*f+i*.16)+a*.5*math.sin(x*f*2.3-i*.11)) for x in range(-240,2200,40)]+[(2220,1004-h,1),(2220,1220,1)],B9,0)
def c1():
    """tonight"""
    d=300; LA,IN_,CEN,HT_,MR,HOP,SW,FLP=18,24,66,74,104,120,176,238
    def f(i):
        on=S((i-LA)/4.)*(1. if i>LA+9 or i<LA+5 else .7); c=C2(gl(i,(0,1200),(d,1200)),gl(i,(0,745),(MR,735),(d,700)),gl(i,(0,.82),(MR,.88),(d,1.0))); G=stagebg(c,on); L=[]; al=sheetm(c)
        if i>=IN_:
            if i<MR:
                w=i-IN_; X=gl(i,(IN_,180),(CEN,SX0),(d,SX0)); mv=i<CEN-2; f_,dy=_pc.wk(w,14,70,60) if mv else (FT,0); M_=Mo(960,1000,KS,4 if mv else 0,1,dy); tp=sm9_(i,HT_,HT_+20,6.); fl=S((i-HT_-20)/8.); bow=sm9_(i,HT_+4,MR-2,7.); M_.r+=16*bow; m=pose(P(MH),hs(M_,-100-80*bow,-190-60*bow,60+90*bow,'rest' if bow<.2 else 'open',-1),hs(M_,100+60*tp,-190-380*tp*(1-.4*bow),60-120*tp,'open',1))
                def fn(s): 
                    mm(s,960,1000,KS,1,m,f_,M_.r,dy=dy); hx,hy=u9(M_,-6,-640); a,b=u9(M_,180,-470); hx,hy=lp2((hx,hy),(a,b),tp if fl<=0 else 1); hat9(s,hx+900*fl,hy-300*fl+0,.84*KU,-6+40*tp+400*fl)
                L.append(onsheet(c,fn,X,al=al))
            else:
                A,B,CC=SL('moo_rest'),SL('rab'),SL('swan')
                if i<SW:
                    h=max(0,i-HOP-0); u=(h%18)/18. if h<54 else 0; hp=-150*4*u*(1-u) if h>0 else 0; dx=min(54,h)/18.*100-0; p=mrf(A,B,(i-MR)/12.,30); sq=1-.12*math.exp(-(h%18)/3.)*(h>0)*(h<72); nib=1+.02*math.sin(i*1.9)*(h>=54); p=bendp(p,-40*math.sin(u*math.pi*2)*(h>0)*(h<54),0,(2-sq)*1.,sq*nib,dx,hp)
                else:
                    t=i-SW; X9=300-620*S(t/110.); nb=26*math.sin(t*.10); p=mrf(bendp(B,0,0,1,1,300),bendp(CC,0,0,-1,1,300) if 0 else bendp(CC,0,0,1,1,300),t/13.,-24); p=p-np.array([300,0]); fw=S((i-FLP)/6.)*(1-S((i-d+8)/8.)); q=p.copy(); 
                    if t>14: # wings
                        w9=(q[:,0]<960+60)&(q[:,1]<1000-190*KU); q[w9,1]-=(130+110*math.sin(t*.75))*fw*np.clip((1000-190*KU-q[w9,1])/120.,0,1)
                        nk=q[:,0]>960+90; q[nk,0]+=nb*np.clip((900-q[nk,1])/400.,0,1); 
                    if t>14: q[:,0]=960-(q[:,0]-960)       # to the left
                    p=bendp(q,0,2.5*math.sin(t*.13),1,1,300-X9*0+(X9-300),-14-6*math.sin(t*.13)) if t>14 else bendp(q,0,0,1,1,300)
                wv=S((i-SW-6)/12.) if i>SW+6 else 0; L.append(onsheet(c,lambda s:(ply(p)(s),wv>0 and water(s,i,34*wv,9*wv)),al=al,K=.72))
        return pic(G,*L,c.L(lambda s:crowd(s,c,i,0,0)),vign(.2))
    return d,f
def seat9(s,x,y,k,w=150,c='#8f3040'):
    with s.at(x,y,0,k): s.shape([(-w,320,1),(-w,40),(-w*.8,-10),(0,-26),(w*.8,-10),(w,40),(w,320,1)],c,8.5); s.shape([(-w+26,320,1),(-w+26,60),(-w*.66,22),(0,10),(w*.66,22),(w-26,60),(w-26,320,1)],'#a83c4c',6)
def hallbg():
    def mk():
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.clip(1-np.hypot((xx-960)/1300.,(yy-1000)/1150.),0,1)[...,None]; G=(np.array([44,28,58])*(1-d)+np.array([120,70,98])*d); G=G.astype(np.uint8)
        def b(s):
            for j,y in enumerate((250,470)): s.shape([(-60,y,1),(400,y+44),(960,y+58),(1520,y+44),(1980,y,1),(1980,y+74,1),(1520,y+118),(960,y+132),(400,y+118),(-60,y+74,1)],'#54345c',7,c=(0x2a,0x1a,0x34)); [s.ell(150+q*270,y+72+40*math.sin((150+q*270)/1920.*math.pi)-8,15,15,'#c89a5a',5,c=(0x2a,0x1a,0x34)) for q in range(7)]
        return pic(G,b).a[:,:,:3].copy()
    return memo('fs:hall',mk).copy()
def crossed(M_,m,u=0.):
    """arms folded, as far as his arms fold"""
    return pose(m,hs(M_,96,-300+6*u,-14,'fist',-1,90),hs(M_,-96,-318+6*u,190,'fist',1,90))
def c1b():
    """he isn't impressed"""
    d=196; A1,A2,A3,CL,CT=44,72,104,146,166; K=.56
    def f(i):
        c=C2(960,gl(i,(0,530),(A2,500),(d,450)),gl(i,(0,1.0),(A2,1.0),(A3+20,1.16),(d,1.18))); G=cv2.warpAffine(hallbg(),np.float32(c.m(1.))-np.float32([[0,0,0],[0,0,0]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        bob=8*math.sin(i*.12); cl=sm9_(i,CL-6,CT-2,4.); M_=Mo(960,712+bob,K,2.5*math.sin(i*.09),1)
        m=P(MFH if 0 else MH,eyes=T(i,(0,ey(-.4,.6,.62)),(A1,ey(.3,.6,.55,upf=.2)),(A2,ey(.2,.6,.15)),(A3,ey(.1,.6,.0)),(CT,ey(-.9,.3,.1)),(CT+10,ey(.9,.3,.1)),(CT+20,ey(-.2,.6,.6))),x=T(i,(0,dict(m='tight',br=(-6,12))),(A1,dict(m='tight',br=(14,8))),(A2,dict(m='o',br=(16,0))),(A3,dict(m='smile',cheek=1.,wet=1,br=(18,0))),(CL,dict(m='grin',cheek=1.)),(CT,dict(m='tight')),(CT+20,dict(m='tight',br=(-6,12)))))
        un=S((i-A2)/8.)*(1-S((i-CT-6)/4.)); 
        if un<.05: m=crossed(M_,m,math.sin(i*.12))
        elif i<A3: m=pose(m,hs(M_,96-200*un,-300-20*un,-14+160*un,'open',-1,60),hs(M_,-96+230*un,-318,190-210*un,'open',1,60))
        elif i<CL-6: a=S((i-A3)/8.); m=pose(m,hs(M_,-104+44*a,-320-100*a,146-190*a,'open',-1,60),hs(M_,134-14*a,-318-96*a,-20-120*a,'open',1,60))
        else: w=abs(math.sin((i-CL)*.8)) if i<CT-4 else .9; m=pose(m,hs(M_,-20-90*w,-370,-30,'open',-1),hs(M_,34+90*w,-370,210,'open',1))
        m=blink(i,m,24,A3+22); so=M_.tip(m); nx,ny=1180,930; lk=dict(px=-.2,py=-.2,up=.35)
        n=blink(i,SNO9(**T(i,(0,lk),(A1+8,dict(px=.0,py=-.9,up=.3)),(A1+30,lk),(CL+8,dict(px=-.2,py=-.9,up=.2)),(CT+14,dict(px=.0,py=.0,up=.45)))),60,130); S_=Sn(nx,ny,.56,0,1); hd_=(nx-60,ny-190); nm=P(n,af=S_.h(hd_[0],hd_[1],-110,'fist','af',1,30))
        q=lambda j:6*math.sin(i*.11+j*1.7); up=T(i,(0,.5),(A1,.35),(A2+8,.1)); sw=8*math.sin(i*.1)
        def F_(s):
            for j,x in enumerate((170,480,790,1130,1440,1750)): seat9(s,x,560,.84)
            gull(s,170,740+q(0),.86,1,dict(px=.2,py=.2,up=up),leg=3); chick9(s,480,690+q(1),.9,i); gull(s,1440,742+q(2),.86,-1,dict(px=.2,py=.2,up=up),leg=3); oldh(s,1750,676+q(3),.5,i); star(s,790,646+q(4),.62,4*math.sin(i*.07),dict(px=.1,py=.3,up=up) if 0 else None)
            for j,x in enumerate((60,420,780,1160,1530,1890)): seat9(s,x,800,1.1)
            mole(s,410,1130+q(5),1.05,1,i,(-60,-250,-60),(60,-250,-120) if up>.2 else (40+30*abs(math.sin(i*.8))*(i>CL),-260,-120),mouth='smile' if i>A2 else 'flat'); 
            camel(s,1850,1110+q(6)*.4,.80,-1,i,look=(.2,.1),up=up+.1,sit=0)
        def B_(s): sn(s,nm,nx,ny+q(7)*.5,.56,1,0,cosy_=False,sh=False); fish_(s,820,960,i,up)
        def M9(s): tiep(s,hd_,so,26); him9(M_,m,((800,1075,0),(1000,1062,0)),arms=('ar',) if un<.05 else ())(s)
        return pic(G,c.L(F_),c.L(B_),c.L(M9),glo9(i),vign(.34))
    return d,f
SNO9=lambda **k:nn(eyes=k,mouth='shut')
from fsp3 import tiep
gull=td_cast.gull; star=td_cast.star; import mp_cast as _mp; camel=_mp.camel; import hr_cast as _hr
def chick9(s,x,y,k,i): _hr.chick(s,x,y,k,1,i,1.,dict(px=.2,py=.2,up=.1))
def oldh(s,x,y,k,i):
    """somebody in a hat"""
    with s.at(x,y,2*math.sin(i*.08),k*1.5): s.shape([(-90,220),(-84,60),(-50,24),(50,24),(84,60),(90,220)],'#4f7f86',8.5); s.ell(0,-30,62,68,'#e8b898',8.5); s.shape([(-96,-64),(0,-50),(96,-64),(60,-84),(-60,-84)],'#4a3c50',8); s.shape([(-52,-80,1),(-46,-160),(0,-174),(46,-160),(52,-80,1)],'#4a3c50',8); [s.ell(q*22,-26,7,9,INK9,0) for q in(-1,1)]; s.shape([(-46,-2),(0,-14),(46,-2),(24,18),(0,8),(-24,18)],'#f4ead4',7)
INK9='#22161a'
def fish_(s,x,y,i,up):
    """a goldfish has come too"""
    s.ell(x,y,92,84,'#bfdfe4',8.5); td_cast.fishy(s,x,y+6,.42,1,0,i,None); s.shape([(x-60,y-92),(x+60,y-92),(x+66,y-74),(x-66,y-74)],'#d8eef0',7)
def glo9(i): 
    a=memo('fs:glo9',lambda:(np.clip(1-np.hypot((np.mgrid[0:H,0:W][1]-960)/1500.,(np.mgrid[0:H,0:W][0]-560)/900.),0,1)[...,None]*np.array([44,34,12])).astype(np.uint8)); return fs_cast.g_(lambda G:cv2.add(G,a))
def c1c():
    """a ship, in weather"""
    d=216; T0,ST,BIG,DN,UPP,CALM=0,30,96,118,142,176
    def f(i):
        w_=S((i-ST)/40.)*(1-S((i-CALM)/22.)); dim=1-.26*w_; fl9=0.
        for a in(70,128): fl9=max(fl9,math.exp(-(i-a)/7.) if i>=a else 0)
        c=C2(1200+10*w_*math.sin(i*.5),668,gl(i,(0,.94),(BIG,1.0),(d,.95)),2.2*w_*math.sin(i*.13)); G=stagebg(c,min(1.,dim+.26*fl9)); al=sheetm(c); L=[]
        A=SL('ship'); r=(3+13*w_)*math.sin(i*.13); up=(8+46*w_)*math.cos(i*.13+.5); dn=330*sm9_(i,DN,UPP,10.); 
        if i<12: p=mrf(np.stack([1920-SL('swan')[:,0],SL('swan')[:,1]],1)[::-1] if 0 else SL('swan'),A,i/12.,20)
        else: p=A
        p=bendp(p,-50*w_*math.sin(i*.13+.8),r,1,1,-120+240*S(i/float(d)),-26-up+dn,900)
        def fn(s):
            ply(p)(s); water(s,i*(1+.0*w_),40+36*w_,10+36*w_,.012)
            if DN-14<=i<UPP+8: # the wave
                u=(i-DN+14)/float(UPP+22-DN); X=2100-2300*u; H9=560*math.sin(math.pi*min(1,u*1.05)); s.shape([(X-700,1010),(X-460,960-H9*.3),(X-260,960-H9*.8),(X-60,940-H9),(X-190,900-H9*1.04),(X-270,930-H9*.86) if 0 else (X-150,930-H9*.96),(X+60,960-H9*.92),(X+260,970-H9*.5),(X+560,1010)],B9,0)
            if w_>.1: g=random.Random(3); [s.line([(X,Y),(X-34,Y+90)],5,1,1,c=B9) for q in range(int(46*w_)) for X,Y in(((g.uniform(-100,2300)-i*22*.38)%2300-150,(g.uniform(0,1200)+i*46)%1200-120),)]
        L.append(onsheet(c,fn,K=.515,al=al)); 
        if fl9>.05: L.append(c.L(lambda s:s.line([(1640,150),(1590,260),(1650,300),(1580,420),(1630,450),(1560,600)],9*fl9+2,0,1,c=(0xff,0xfc,0xe8))))
        return pic(G,*L,c.L(lambda s:crowd(s,c,i,0,0,w_)),vign(.2))
    return d,f
def c1d():
    """a year. and then the light"""
    d=372; BU,SU,AU,WI,TU,ON_=18,70,130,196,250,286
    def f(i):
        cl=S((i-ON_)/14.); c=C2(1200,gl(i,(0,668),(TU,668),(d,600)),gl(i,(0,.95),(TU,.96),(d,1.08))); G=stagebg(c,1-.12*S((i-WI)/20.)*(1-cl)-.2*cl*0); al=sheetm(c); L=[]
        sh,bu,oa,ba,ch=[SL(q) for q in('ship','bud','oak','bare','chand')]; sway=16*math.sin(i*.09)+6*math.sin(i*.23)
        if i<BU: p=mrf(sh,ba,i/14.); pp=0
        elif i<SU: p=mrf(ba,bu,(i-BU)/16.); p=mrf(p,oa,(i-SU+16)/16.) if i>SU-16 else p; p=bendp(p,sway*.6)
        elif i<AU: p=bendp(oa,sway*1.2,0,1+.012*math.sin(i*.3),1)
        elif i<WI: p=mrf(oa,ba,(i-AU-12)/40.); p=bendp(p,-40*S((i-AU)/16.)*(1-S((i-WI+20)/16.))+sway*.5+10*math.sin(i*.7)*S((i-AU)/10.)*(1-S((i-WI+20)/16.)))
        elif i<TU: p=bendp(ba,sway*.25)
        else:
            t=(i-TU)/22.; u=S(t); p=mrf(ba,ch,max(0,(t-.35)/.65)); q=p-np.array([960,1000-400*KU]); a=math.pi*u if 0 else 0; p=bendp(p,0,0,1+.4*math.sin(math.pi*min(1,t))*0,1,0,0); swg=7*math.sin((i-TU-18)*.16)*math.exp(-max(0,i-TU-18)/60.) if i>TU+18 else 0; p=bendp(p,0,swg,1,1,0,0,1000-840*KU)
        g=random.Random(11)
        def fn(s):
            ply(p)(s)
            if BU+6<=i<AU: [s.ell(960+KU*(a+6*math.sin(i*.1+a)),1000+KU*(b),7,7,B9,0) for q in range(14) for a,b,ph in((g.uniform(-330,330),g.uniform(-760,-300),g.uniform(0,60)),) if (i-BU-6)>ph and i<SU+10] 
            if SU<=i<AU+6: u=(i-SU)/60.; bx,by=300+1500*u,300-90*math.sin(u*9); w=30*math.sin(i*.8); s.shape([(bx-60,by-w),(bx-14,by-8),(bx+18,by-8),(bx+60,by-w),(bx+14,by+10),(bx-10,by+10)],B9,0)
            if AU<=i<TU: 
                for q in range(70):
                    x0,y0,t0,v=g.uniform(-280,280),g.uniform(-740,-340),AU+6+g.uniform(0,46),g.uniform(5,11); t=i-t0
                    if 0<t<70: 
                        with s.at(960+KU*x0-0+v*t+10*math.sin(t*.4+q),min(996,1000+KU*y0+.09*t*t+3*t),t*13+q*40): s.shape([(-17,0),(0,-10),(18,0),(0,10)],B9,0)
            if WI-6<=i<TU+10:
                for q in range(60): x0,y0,v=g.uniform(-250,2150),g.uniform(-900,0),g.uniform(6,10); y=y0+v*(i-WI+6)*1.5; -20<y<990 and s.ell(x0+16*math.sin(i*.1+q),y,g.uniform(5,11),g.uniform(5,11),B9,0)
                h=26*S((i-WI-6)/40.)*(1-S((i-TU+2)/10.)); h>1 and s.shape([(-300,1100,1),(-300,1000-h,1),(500,1000-h*1.2),(960,1000-h*1.6),(1500,1000-h*1.1),(2300,1000-h,1),(2300,1100,1)],B9,0)
        L.append(onsheet(c,fn,al=al,K=.515)); 
        if i>=ON_-4 and i>TU+18:
            swg=7*math.sin((i-TU-18)*.16)*math.exp(-max(0,i-TU-18)/60.); Q=[]
            for j,(x,y) in enumerate(sorted(CND)): 
                b=S((i-ON_-4*j)/5.); 
                if b>0: X9,Y9=bendp(np.array([[960+KU*x,1000+KU*y]]),0,swg,1,1,0,0,1000-840*KU)[0]; q=.515/KS; X_,Y_=SX0+(X9-960)*q,SY0+(Y9-1000)*q; Q.append((X_,Y_,b))
            L.append(fs_cast.g_(lambda G:cd9(G,c,Q,i)))
            L.append(c.L(lambda s:[(s.shape([(x,y-46*b),(x+13*b,y-12),(x,y+4),(x-13*b,y-12)],'#ffd24a',6,c=(0xc8,0x70,0x2a)),s.ell(x,y-8,5,8,'#fff6d0',0)) for x,y,b in Q]))
        return pic(G,*L,c.L(lambda s:crowd(s,c,i,.0,0)),vign(.2))
    return d,f
def cd9(G,c,Q,i):
    for x,y,b in Q: X,Y=c.p(x,y-14); td_cast.glow(G,X,Y,(150+10*math.sin(i*.6+x))*b*c.z,(255,206,110),.42) if 0 else None
    G=G.copy()
    for x,y,b in Q:
        X,Y=[int(q) for q in c.p(x,y-14)]; R=int(150*c.z*b)+2; x0,y0,x1,y1=max(0,X-R),max(0,Y-R),min(W,X+R),min(H,Y+R)
        if x1>x0 and y1>y0: g=memo(('fs:gl',R),lambda R=R:(np.clip(1-np.hypot(*(np.mgrid[-R:R,-R:R]/float(R))),0,1)[...,None]**2*np.array([90,64,10])).astype(np.uint8)); G[y0:y1,x0:x1]=cv2.add(G[y0:y1,x0:x1],g[y0-Y+R:y1-Y+R,x0-X+R:x1-X+R])
    return G
def c1e():
    """they stand on their seats"""
    d=186; BW,BMP=16,96
    def f(i):
        c=C2(1200,gl(i,(0,760),(d,740)),gl(i,(0,.84),(d,.84))); G=stagebg(c,1.); al=sheetm(c); L=[]; g=random.Random(9)
        A,B=SL('chand'),SL('moo_open'); 
        if i<14: p=mrf(A,B,i/13.); fn=ply(p)
        else: b=sm9_(i,BW,BW+30,8.)+sm9_(i,BW+44,BW+76,8.)+sm9_(i,BW+100,BW+130,8.); M_=Mo(960,1000,KS,22*b,1); m=pose(P(MH),hs(M_,-190+60*b,-520+260*b,-130+200*b,'open',-1),hs(M_,190-60*b,-520+100*b,-50,'open',1)); fn=lambda s:mm(s,960,1000,KS,1,m,FT,M_.r)
        L.append(onsheet(c,fn,al=al)); up=S(i/14.)
        x,y=1640,gl(i,(0,720),(40,690),(BMP,545),(BMP+4,522),(BMP+16,574),(d,566)); y+=10*math.sin(i*.2); cl=abs(math.sin(i*.8)); bm=math.exp(-(i-BMP)/8.) if i>=BMP else 0; M8=Mo(x,y+330,.5,6*math.sin(i*.2)+10*bm*math.sin(i*.9),-1); m8=P(MH,eyes=ey(.7,.4,.1) if i<BMP else T(i,(BMP,ey(0,0,.98)),(BMP+20,ey(.3,-.9,.1)),(BMP+44,ey(.7,.4,.1))),x=dict(m='grin',cheek=1.) if i<BMP or i>BMP+44 else dict(m='tight',br=(10,0))); w=cl if i<BMP or i>BMP+44 else .6; m8=pose(m8,hs(M8,20+100*w,-350,-30,'open',1),hs(M8,-30-100*w,-350,210,'open',-1)) if i<BMP or i>BMP+44 else pose(m8,hs(M8,-140,-330,150,'open',-1),hs(M8,40,-640,-60,'open',1))
        so=M8.tip(m8)
        def FL(s):
            for q in range(26):
                t0=10+g.uniform(0,130); x0=g.uniform(300,2100); x1=g.uniform(700,1700); t=i-t0; c_=g.choice(('#e8607a','#f0c050','#fbf2dc','#d86a9c'))
                if t>=0: u=min(1,t/22.); X_,Y_=arc9(u,(x0,1330),(x1,1016+g.uniform(0,34)),g.uniform(420,640)); s.line([(X_,Y_),(X_-24*math.cos(t*.3 if u<1 else q),Y_+26)],6,0,0,c='#5f8a4a'); s.ell(X_,Y_,17,15,c_,6)
        def MM(s): him9(M8,m8,((820,1075,0),(980,1060,0)))(s); tiep(s,(1900,1300),so,40); bm>.05 and i<BMP+22 and [s.ell(x+math.cos(a)*(50+7*(i-BMP)),160+math.sin(a)*(24+3*(i-BMP))+.4*(i-BMP)**2,9,8,'#e8d0a8',5) for a in np.linspace(.3,2.8,7)]
        return pic(G,*L,c.L(FL),c.L(MM),c.L(lambda s:crowd(s,c,i,up,1.)),vign(.2))
    return d,f
def arc9(t,a,b,h): return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t-4*h*t*(1-t)
# ------------------------------------------------------------------ behind the sheet
FLB=1060
RS=dict(l=(-90,-190,60),r=(96,-190,60),rot=0.,up=0.,dy=0.,f=((820,1085,0,0),(980,1085,0,0)),hr=0.,lh='rest',rh='rest')
def kp(**k): return {**RS,**k}
def key9(t,*K9,sp=6.):
    """from pose to pose: quick, a little too far, and still"""
    cur=K9[0][1]
    for a,p in K9:
        if t>=a: prev,cur,t0=cur,p,a
    if K9[0][1] is cur: return cur
    q=(t-t0)/sp; u=S(q)+(.10*math.sin((q-1)*2.2)*math.exp(-(q-1)*1.1) if q>1 else 0); o=dict(cur)
    mxx=lambda a,b:tuple(x+(y-x)*u for x,y in zip(a,b))
    for k in('l','r'): o[k]=mxx(prev[k],cur[k])
    for k,z in(('rot',0),('up',0),('dy',0),('hr',0),('bl',60),('br',60)): o[k]=prev.get(k,z)+(cur.get(k,z)-prev.get(k,z))*u
    o['f']=tuple(mxx((*a,0,0)[:4],(*b,0,0)[:4]) for a,b in zip(prev['f'],cur['f'])); 
    if q<.5: o['lh'],o['rh']=prev['lh'],prev['rh']
    return o
def do9(X,Y,K,p,m=None,flip=1,arms=()):
    """him, in that pose. gives fn and Mo"""
    M_=Mo(X,Y-p['up']*K/.5,K,p['rot']*flip,flip,p['dy']); m=P(m or MH); m['head']['r']=m['head'].get('r',0)+p['hr']; m=pose(m,hs(M_,*p['l'],p['lh'],-1,p.get('bl',60)),hs(M_,*p['r'],p['rh'],1,p.get('br',60))); return him9(M_,m,p['f'],arms=arms),M_,m
FLT=lambda i,o=0:kp(l=(-150,-330+14*math.sin(i*.12+o),150),r=(150,-330-14*math.sin(i*.12+o),-10),lh='open',rh='open',f=((810,1080,0,0),(990,1064,0,0)),up=70+8*math.sin(i*.1))
FOLD=kp(l=(-80,-236,20),r=(80,-236,160),lh='fist',rh='fist',bl=260,br=-260)
WAVE=kp(l=(-150,-330,150),r=(180,-520,-60),lh='open',rh='open',f=((810,1080,0,0),(990,1064,0,0)))
BOW=kp(l=(-210,-250,150),r=(40,-250,40),lh='open',rh='open',rot=30,f=((830,1085,0,0),(970,1085,0,0)))
def behindbg(c,on=1.):
    G=c.bg('behind',1.); return G
def sheet9(c): 
    p=[c.p(*q) for q in((1502,1062),(1494,64),(2536,54),(2526,1062))]; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(p)],255); return m
def bshad(c,fn,X,K=.52,a=.72,Y=FLB): return shad(fn,aff(c,X,Y,K*1.1/KS,K*1.1/KS),a,(80,60,128))
def vase(s,x,y,k=1.):
    with s.at(x,y,0,k): g=random.Random(4); [(s.line([(0,-90),(a*.6,-150),(a,b)],6,0,0,c='#5f8a4a'),s.ell(a,b,19,17,cc,6)) for a,b,cc in((-70,-190,'#e8607a'),(-34,-226,'#f0c050'),(6,-240,'#e8607a'),(44,-222,'#fbf2dc'),(74,-184,'#f0c050'),(0,-196,'#d86a9c'))]; s.shape([(-40,-104,1),(40,-104,1),(30,-60),(38,0,1),(-38,0,1),(-30,-60)],'#8fb8c0',8)
def lampl(G,c):
    """the bulbs round the mirror light the room from the left"""
    m=memo('fs:lampl',lambda:(lambda yy,xx:(np.clip(1.0-.42*np.clip((xx-900)/1700.,0,1)-.25*np.clip((520-yy)/520.,0,1)*0,.5,1.)))(*np.mgrid[0:350,0:650]*4.).astype(np.float32)); q=cv2.warpAffine((cv2.resize(m,(2600,1400))*255).astype(np.uint8),c.m(1.),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return ((G[:,:,:3].astype(np.uint16)*np.stack([(q.astype(np.uint16)*7+255)>>3,q,(q.astype(np.uint16)*7+255)>>3],-1))>>8).astype(np.uint8)
def her9(c,L,i,nx,ny,e,so=None,bk=(),k=.44,sip=0.,flip=-1,hd=(70,-150)):
    n=blink(i,SNO9(**e),*bk); S_=Sn(nx,ny,k,0,flip); h=(nx+hd[0],ny+hd[1]); nm=P(n,af=S_.h(h[0],h[1],-60,'fist','af',1,30)) if so else n; L.append(shad(lambda s:sn(s,n,960,1000,KS,flip,cosy_=False,sh=False),aff(c,nx,ny,k/.42*.5/KS,-.16*.5/KS,.9*.5/KS),.42)); return (lambda s:sn(s,nm,nx,ny,k,flip,0,cosy_=False,sh=False)),h
XSH=1960
def c2():
    """there it sits"""
    d=304; IN_,ARR,SEE,CP,RM,BK,HTT,BWW=24,84,96,112,140,158,196,214; K=.5
    def f(i):
        c=C2(gl(i,(0,1560),(IN_,1500),(ARR,1420),(d,1440)),gl(i,(0,700),(d,690)),gl(i,(0,.94),(ARR,.90),(d,.94))); G=behindbg(c); L=[]
        # it
        def him_t(j):
            """what he does, at j"""
            return key9(j,(0,FLT(j)),(CP,{**WAVE,'up':70}),(CP+13,FLT(j)),(HTT,{**FLT(j),'r':(120,-600,-100),'lh':'open'}),(BWW,{**BOW,'up':60}),(BWW+50,FLT(j)),sp=7.)
        SM=Mo(960,1000,KS,0,1)
        def it(s):
            if i<SEE:
                chr9(s,960-26*KU,1000,KU*.98); t=S((i-10)/10.); SM.dy=196; db=5*math.sin(i*.5); m=pose(P(MH),hs(SM,-150,-330,-20,'open',-1) if i<0 else hs(SM,-90,-190,60,'rest',-1),hs(SM,80+db,-560+db,-130,'fist',1)); m['head']['r']=m['head'].get('r',0)-6; k9=seatk(.0); sitl(SM,m,**k9)(s); X_,Y_=u9(SM,70+db,-560+db); s.shape([(X_-40,Y_-20),(X_+34,Y_-26),(X_+44,Y_+40),(X_+20,Y_+90),(X_-20,Y_+80),(X_-46,Y_+30)],B9,0)
            elif i<RM: p=him_t(i-1); p=dict(p); p['up']=0; do9(960,1000,KS,p)[0](s); q=S((i-SEE)/7.); q<1 and chr9(s,960-26*KU-300*q,1000,KU*.98*(1-q))
            else:
                p=key9(i,(RM,{**him_t(RM),'up':0}),(RM+4,FOLD),sp=5.); fl=1 if i<BK else 1; tw=math.cos(math.pi*S((i-BK)/8.)); tp=1+.0*i; 
                M_=Mo(960,1000,KS,0,1); m=pose(P(MH),hs(M_,*p['l'],p['lh'],-1,p.get('bl',60)),hs(M_,*p['r'],p['rh'],1,p.get('br',60))); m['head']['r']=m['head'].get('r',0)-9*S((i-BK)/8.); tap=((820,1085),(980,1085,-16*max(0,math.sin(i*.8))*(i>BK+14))); mm(s,960,1000,KS,1,m,tap,0,sx=tw if abs(tw)>.1 else .1)
        from fsp1 import chr9,seatk
        L.append(bshad(c,it,XSH)); 
        # him, and her
        X=gl(i,(0,240),(IN_,240),(ARR,1130),(BWW,1150),(d,1170)); p=him_t(i) if i>=ARR else FLT(i); e=T(i,(0,ey(.8,.0,.3)),(ARR-10,ey(.9,-.1,.0)),(CP,ey(.95,-.2,.0)),(RM+4,ey(.95,-.2,.0)),(BK+10,ey(.7,.3,.4)),(HTT,ey(.9,-.1,.4)),(BWW,ey(.6,.8,.6)),(BWW+40,ey(.95,-.4,.1))); xx=T(i,(0,dict(m='tight')),(ARR-10,dict(m='o',br=(18,0))),(CP,dict(m='smile',cheek=.8)),(RM+4,dict(m='o',br=(14,0))),(BK+10,dict(m='sad')),(BWW+44,dict(m='wob')))
        if i<ARR-8: M_=Mo(X,FLB+110-70+8*math.sin(i*.12)-30,K,24,1); m=P(MH,eyes=e,x=xx); fm=swim(M_,i,m)
        else: fm,M_,m=do9(X,FLB+110,K,p,blink(i,P(MH,eyes=e,x=xx),RM+24,BWW+62))
        so=M_.tip(m); L.append(None) if 0 else None
        hr,hd=her9(c,L,i,X-250,FLB+150,T(i,(0,dict(px=.8,py=-.1,up=.3)),(SEE,dict(px=.8,py=-.3,up=.0)),(CP+20,dict(px=.8,py=-.2,up=.3)),(BK+6,dict(px=.0,py=.0,up=.45)),(HTT+6,dict(px=.7,py=-.5,up=.3)),(BWW+46,dict(px=.8,py=-.2,up=.4))),so,(50,BK+16,BWW+30))
        def FG(s): vase(s,640,640,.9); hr(s); fm(s); tiep(s,hd,so,14)
        return pic(G,fs_cast.g_(lambda G:lampl(G,c)),*L,c.L(FG),vign(.2))
    return d,f
PNO=kp(l=(-150,-560,-100),r=(150,-560,-80),lh='open',rh='open',dy=50,rot=9)
def c2b():
    """what it has had to carry"""
    d=404; H1,H2,PI_,WP,PT,HE,WT,SCR,SC2,KN,KN2,GR=12,60,72,118,144,176,206,262,284,318,336,352; K=.6
    def f(i):
        c=C2(gl(i,(0,1560),(WT,1580),(SCR,1590),(d,1600)),gl(i,(0,640),(WT,650),(d,640)),gl(i,(0,1.0),(WT,1.12),(d,1.14))); G=behindbg(c); L=[]; Y=FLB+70
        def him_t(j):
            u=(j%16)/16.; hm=kp(l=(196,-452,0),r=(70+90*math.sin(math.radians(gl(u*16,(0,-30),(9,-90),(12,40),(16,-30))+30)),-440-80*math.cos(math.radians(gl(u*16,(0,-30),(9,-90),(12,40),(16,-30)))),-40),lh='pinch',rh='fist',up=60); b9=dict(up=60+6*math.sin(j*.1)); w=(j-PI_)*2*math.pi/20.; pn={**PNO,'up':60,'rot':9+3*math.sin(w),'f':((820+50*math.sin(w),1085-30*max(0,math.cos(w)),0,0),(980-50*math.sin(w),1085-30*max(0,-math.cos(w)),0,0))}
            K9=[(0,{**FLT(j),**b9}),(H1,hm),(PI_,pn),(WP,kp(l=(-80,-300,30),r=(40+16*math.sin(j*.6),-540,-20),lh='rest',rh='open',**b9)),(PT,kp(l=(-90,-200,60),r=(250,-430,0),lh='rest',rh='point',**b9)),(HE,kp(l=(-96,-250,40),r=(30,-330,190),lh='open',rh='open',rot=-4,hr=6,**b9))]
            if j>=SC2: K9+=[(SC2,kp(l=(-90,-200,60),r=(120+10*math.sin(j*1.2)*(j<KN2-4),-600,-120),lh='rest',rh='open',**b9)),(KN2,kp(l=(-150,-300,150),r=(150,-300,-10),lh='open',rh='open',f=((820,1085,0,0),(1010,900,0,70)),**b9))]
            return key9(j,*K9,sp=6.)
        def it_t(j):
            K9=[(0,FOLD),(PT+10,{**FOLD,'hr':8}),(HE+12,{**FOLD,'hr':16}),(SCR,kp(l=(-90,-200,60),r=(120+10*math.sin(j*1.2)*(j<SCR+22),-600,-120),lh='rest',rh='open')),(KN,kp(l=(-150,-300,150),r=(150,-300,-10),lh='open',rh='open',f=((820,1085,0,0),(1010,900,0,70))))]
            return key9(j,*K9,sp=6.)
        tw=-1 if i<PT+6 else math.cos(math.pi*(1-S((i-PT-6)/9.))); tw=tw if abs(tw)>.1 else .1
        def it(s): p=it_t(i); M_=Mo(960,1000,KS,p['rot'],1,p['dy']); m=P(MH); m['head']['r']=m['head'].get('r',0)+p['hr']-9*(tw<0); m=pose(m,hs(M_,*p['l'],p['lh'],-1,p.get('bl',60)),hs(M_,*p['r'],p['rh'],1,p.get('br',60))); f_=p['f'] if i>=SCR-8 else ((820,1085),(980,1085,-16*max(0,math.sin(i*.7))*(i<HE+6))); mm(s,960,1000,KS,1,m,f_,p['rot'],dy=p['dy'],sx=tw)
        L.append(bshad(c,it,XSH,.6))
        e=T(i,(0,ey(.9,-.1,.2)),(H1,ey(.9,-.1,.15)),(PI_,ey(.7,.4,.3)),(WP,ey(0,0,.95)),(PT,ey(.95,-.1,.0)),(HE,ey(.95,-.2,.1)),(WT+20,ey(.95,-.1,.2)),(WT+38,ey(.5,.6,.45)),(SCR+4,ey(.95,-.2,.0)),(SC2+14,ey(.95,-.1,.0)),(KN+4,ey(.95,.4,.0)),(GR,ey(.95,-.1,.2))); xx=T(i,(0,dict(m='tight')),(PI_,dict(m='grin',br=(0,-14))),(WP,dict(m='wob')),(PT,dict(m='o',br=(14,0))),(HE,dict(m='sad',wet=1,br=(14,14))),(SCR+4,dict(m='o',br=(20,0))),(SC2+14,dict(m='tight',br=(14,0))),(KN+4,dict(m='o',br=(20,0))),(GR,dict(m='smile',cheek=1.)))
        p=him_t(i); dr=S((i-WT)/50.)*(1-S((i-SCR)/6.)); p=dict(p); p['rot']=p['rot']-10*dr
        fm,M_,m=do9(1190,Y,K,p,blink(i,P(MH,eyes=e,x=xx),WT+10,WT+30,SCR+14,KN+24),arms=('ar',) if i<PI_ or i>=WP else ()); so=M_.tip(m)
        hr,hd=her9(c,L,i,860,FLB+60,T(i,(0,dict(px=.7,py=-.4,up=.3)),(PI_+8,dict(px=.7,py=-.6,up=.1)),(WP,dict(px=.0,py=.0,up=.45)),(HE,dict(px=.8,py=-.2,up=.35)),(WT+26,dict(px=.0,py=.0,up=.4)),(SCR+3,dict(px=.9,py=-.2,up=.0)),(SC2+6,dict(px=.6,py=-.5,up=.1)),(KN2+6,dict(px=.0,py=.0,up=.2))),so,(40,HE+14,WT+40,SC2+20))
        # what he carries, only for a moment, in chalk
        def FG(s): hr(s); fm(s); tiep(s,hd,so,10)
        return pic(G,fs_cast.g_(lambda G:lampl(G,c)),*L,c.L(FG),vign(.2))
    return d,f
def dance(j):
    """what they both can do"""
    U=60; AIR=lambda **k:kp(lh='open',rh='open',**{'up':U,**k}); w=j*.8
    return key9(j,(0,AIR(l=(-150,-300,150),r=(150,-300,-10),f=((820,1085,0,0),(1010,900,0,70)))),(12,AIR(l=(-150,-300,150),r=(150,-300,-10),f=((790,900,0,-70),(980,1085,0,0)))),(24,AIR(l=(-170,-600,-120),r=(170,-600,-60))),(36,AIR(l=(-250,-420,180),r=(60,-560,-150),rot=-14)),(48,AIR(l=(-60,-560,-30),r=(250,-420,0),rot=14)),(60,AIR(l=(-250,-560,-140),r=(250,-560,-40),f=((640,1040,20,0),(1160,1040,-20,0)),up=120)),(74,AIR(l=(-70,-150,90),r=(70,-150,90),dy=170,f=((740,1085,0,-60),(1060,1085,0,60)),up=20)),(86,AIR(l=(-60,-660,-60),r=(70,-660,-120),f=((900,1085,60,0),(960,900,40,60)),up=80)),(118,AIR(l=(-230,-330,170),r=(230,-330,10),rot=0,f=((820,1085,0,0),(980,1085,0,0)))),(132,kp(l=(-90,-190,60),r=(96,-190,60),up=U)),sp=5.)
def turnx(j): 
    if not 90<=j<116: return 1.
    x=math.cos((j-90)/26.*4*math.pi); return x if abs(x)>.2 else .2*(1 if x>=0 else -1)
def c2c():
    """together again"""
    d=404; RH,RE,WLK,ARR,F1,F2,LFT,J1,J2=156,176,204,240,252,268,302,328,342; K=.5; X0=1200; Y0=FLB+110
    def f(i):
        GND=F2+4; dr=S((i-F2)/4.); c=C2(gl(i,(0,1500),(WLK,1500),(ARR,1480),(F2+20,1430),(d,1420)),gl(i,(0,700),(F2,720),(d,720)),gl(i,(0,.92),(ARR,.96),(F2,.98),(d,1.12))); 
        c=C2(c.x,c.y,c.z,0,shake(i,GND,22)) if i>=GND and i<GND+9 else C2(c.x,c.y,c.z,0,shake(i,J1+12,14)) if J1+12<=i<J1+21 else C2(c.x,c.y,c.z,0,shake(i,J2+12,14)) if J2+12<=i<J2+21 else c
        G=behindbg(c); L=[]; lg=max(0,7-i*.09)
        # it leads
        if i<RH: p=dict(dance(i)); sx=turnx(i)
        else: p=key9(i,(RH,kp()),(RE,kp(l=(-250,-420,180),lh='open')),(WLK,kp(l=(-120,-190,90))),sp=8.); sx=1.
        p=dict(p); u9_=p['up'] if i<RH else 0; p['up']=max(0,p['up']-60)
        XS=XSH if i<WLK else gl(i,(WLK,XSH),(ARR,XSH-300),(d,XSH-300)); 
        def shp(s,p=p,sx=sx,f_=None,dy=None): M_=Mo(960,1000-p['up']*KU,KS,p['rot'],1,p['dy']); m=pose(P(MH),hs(M_,*p['l'],p['lh'],-1,p.get('bl',60)),hs(M_,*p['r'],p['rh'],1,p.get('br',60))); mm(s,M_.x,M_.y,KS,1,m,f_ or p['f'],p['rot'],dy=p['dy'] if dy is None else dy,sx=sx)
        if WLK<=i<ARR: f_,dy=_pc.wk(-(i-WLK),14,60,40); p['up']=0; L.append(bshad(c,lambda s:shp(s,{**p,'dy':dy},-1,f_),XS))
        elif i<F1: L.append(bshad(c,lambda s:shp(s,p,sx if i<ARR else -1+0*i if i<ARR else 1),XS))
        # him: a little late, then not
        j=i-lg
        if i<RH+4: q=dict(dance(j)); sq=turnx(j); q['up']=max(q['up'],40)+4*math.sin(i*.1)
        else:
            q=key9(i,(RH,kp(up=60)),(RE+10,kp(r=(250,-420,0),rh='open',up=60)),(WLK+10,kp(r=(130,-330,-10),l=(-130,-330,150),lh='open',rh='open',up=60)),(F2,kp(l=(-170,-460,-140),r=(170,-460,-40),lh='open',rh='open',up=60)),(F2+5,kp(l=(-120,-200,130),r=(120,-200,40),lh='open',rh='open',up=0,dy=70,f=((780,1085,0,-30),(1020,1085,0,30)))),(F2+16,kp()),(LFT,kp(f=((820,1085,0,0),(1010,960,0,50)))),(LFT+16,kp()),(J1,kp(dy=60,l=(-120,-160,110),r=(120,-160,70))),(J1+6,kp(up=110,l=(-180,-560,-130),r=(180,-560,-50),lh='open',rh='open')),(J1+12,kp(dy=50,l=(-140,-200,130),r=(140,-200,40),lh='open',rh='open')),(J2+6,kp(up=130,l=(-180,-580,-130),r=(180,-580,-50),lh='open',rh='open')),(J2+12,kp(dy=50,l=(-140,-200,130),r=(140,-200,40),lh='open',rh='open')),(J2+24,kp()),sp=5.); sq=1.
            if i<F2: q['up']+=8*math.sin(i*.12)
        e=T(i,(0,ey(.95,-.1,.1)),(60,ey(.95,-.2,.0)),(90,ey(.0,.0,.0)),(118,ey(.95,-.1,.2)),(RE,ey(.95,-.3,.0)),(WLK+6,ey(.95,.1,.0)),(ARR,ey(.8,.6,.1)),(F2,ey(0,0,.0)),(F2+16,ey(.7,.9,.2)),(LFT+18,ey(.0,.0,.2)),(J1,ey(.8,.4,.2)),(J1+6,ey(0,0,.98)),(J2+26,ey(.95,-.1,.3))); xx=T(i,(0,dict(m='smile',cheek=.6)),(24,dict(m='grin',cheek=.8)),(118,dict(m='smile',cheek=1.)),(RE,dict(m='o',br=(10,0))),(WLK+6,dict(m='smile',cheek=1.,wet=1)),(F2,dict(m='o',br=(24,0))),(F2+16,dict(m='tight')),(LFT+18,dict(m='smile',cheek=1.)),(J1+4,dict(m='grin',cheek=1.)),(J2+26,dict(m='smile',cheek=1.)))
        M_=Mo(X0,Y0-q['up']*K/.5,K,q['rot'],1,q['dy']); m=pose(blink(i,P(MH,eyes=e,x=xx),RH+8,F2+30,J2+34),hs(M_,*q['l'],q['lh'],-1),hs(M_,*q['r'],q['rh'],1)); so=M_.tip(m)
        if i>=F1:                                                # his again: one foot, the other foot
            def ours(s): M9=Mo(960,1000-q['up']*KU*(i>=GND),KS,q['rot'],1,q['dy']); m9=pose(P(MH),hs(M9,*q['l'],q['lh'],-1),hs(M9,*q['r'],q['rh'],1)); mm(s,M9.x,M9.y,KS,1,m9,q['f'],M9.r,dy=q['dy'])
            if i<GND: L.append(bshad(c,lambda s:shp(s,kp(),1),XS))
            else: L+=bent(c,ours,X0,Y0,K,yg=FLB,gx=(XSH-300-X0)/60.,gy=110/60.,ln=0,wk=1.1,a=.72,col=(80,60,128))
            XF=XS
            def TH(s):
                for n_,(t0,fx,fh) in enumerate(((F1,1,40),(F2,-1,-40))):
                    if t0-8<=i<GND: u=S((i-t0+8)/8.); x0,y0=XF+fh,FLB+2; x1,y1=X0+40*fx,Y0-60; s.line([(x0+(x1-x0)*u*z/6.,y0+(y1-y0)*(u*z/6.)**2.2+(0 if u<1 else 5*math.sin(z*2+i))) for z in range(7)],20,0,1,c='#5c4256')
            L.append(c.L(TH))
        hr,hd=her9(c,L,i,X0-300,FLB+150-(26*math.sin(math.pi*max(0,min(1,(i-GND)/10.)))+16*math.sin(math.pi*max(0,min(1,(i-J1-12)/9.)))+16*math.sin(math.pi*max(0,min(1,(i-J2-12)/9.)))),T(i,(0,dict(px=.7,py=-.4,up=.3)),(50,dict(px=.0,py=.0,up=.4)),(80,dict(px=.8,py=-.4,up=.2)),(RE,dict(px=.8,py=-.2,up=.2)),(F2,dict(px=.7,py=-.3,up=.0)),(F2+26,dict(px=.0,py=.0,up=.45)),(J1,dict(px=.7,py=-.4,up=.4)),(J2+20,dict(px=.0,py=.0,up=.5))),so,(30,120,WLK,LFT))
        def FG(s): hr(s); him9_(s); tiep(s,hd,so,10 if i<F2 else 10+150*dr); [s.ell(X0+z*(110+15*(i-t0)),Y0-6-2.6*(i-t0),30-2.4*(i-t0),22-1.9*(i-t0),'#e0c8a8',5.5) for t0 in(GND,J1+12,J2+12) if t0<=i<t0+10 for z in(-1,1)]; vase(s,640,640-20*math.sin(math.pi*max(0,min(1,(i-GND)/8.))),.9)
        def him9_(s): mm(s,M_.x,M_.y,K,1,m,q['f'],M_.r,dy=M_.dy,sx=sq)
        return pic(G,fs_cast.g_(lambda G:lampl(G,c)),*L,c.L(FG),vign(.2))
    return d,f
SHOTS=[c1,c1b,c1c,c1d,c1e,c2,c2b,c2c]
if __name__=='__main__':
    o=[]
    for n in('moo_rest','rab','swan','ship','bud','oak','bare','chand'):
        sh=Sheet(); sh.lw=.85; ply(SL(n))(sh); sh.c=None; o.append(cv2.resize(255-(np.ascontiguousarray(sh.a[:,:,3])*.65).astype(np.uint8),(480,270),interpolation=cv2.INTER_AREA))
    A,B=SL('moo_rest'),SL('rab')
    for t in(.25,.5,.75): sh=Sheet(); sh.lw=.85; ply(mrf(A,B,t,30))(sh); sh.c=None; o.append(cv2.resize(255-(np.ascontiguousarray(sh.a[:,:,3])*.65).astype(np.uint8),(480,270),interpolation=cv2.INTER_AREA))
    o.append(o[0]); cv2.imwrite('/tmp/b.jpg',np.vstack([np.hstack(o[j:j+4]) for j in range(0,12,4)]))
