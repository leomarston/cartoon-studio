"""NEXT DOOR d: everybody has one. and then it rains"""
from ng0 import *
from ng0 import _pc
from ngp1 import two9,GRR
from ngp3 import K4,K6,_leg,_eyes9
from nx_bg import DX
import mp_cast
arm=_pc.arm; camel=mp_cast.camel; puffs=td_cast.puffs; KC=dict(K6)
CW=(0.,.0,.14,.36,.62,.9)
def fac(w):
    """the street, that late"""
    def mk(): return im('facade') if w<=0 else im('facaden') if w>=1 else cv2.addWeighted(im('facade'),1-w,im('facaden'),w,0)
    n='nx:fac%d'%int(w*100); 
    if n not in td_cast._b: [td_cast._b.pop(k) for k in list(td_cast._b) if k.startswith('nx:fac') and k[6:].isdigit() and k!=n]; td_cast._b[n]=np.ascontiguousarray(mk())
    return n
def skyc(c,w): 
    a=im3('skyd') if w<=0 else im3('skyn') if w>=1 else cv2.addWeighted(im3('skyd'),1-w,im3('skyn'),w,0); return np.ascontiguousarray(a[:1080,:1920]).copy()
def city(c,w=0.):
    G=skyc(c,w); f=fac(w); spr(G,f,960+(2400-c.x)*c.z+c.dx if hasattr(c,'dx') else 960+(2400-c.x)*c.z,540+(im('facade').shape[0]/2.-c.y)*c.z,c.z); return G
def mound(s,x,y,k=1.): s.shape([(x-250*k,y+8),(x-226*k,y-40*k),(x-150*k,y-84*k),(x-96*k,y-132*k),(x-10*k,y-150*k),(x+84*k,y-120*k),(x+150*k,y-74*k),(x+226*k,y-38*k),(x+256*k,y+8),(x+120*k,y+26*k),(x-110*k,y+24*k)],'#f6fafc',9); s.line([(x-150*k,y-40*k),(x-90*k,y-66*k),(x-30*k,y-60*k)],6,1,1,c='#b9cce0'); s.line([(x+30*k,y-80*k),(x+90*k,y-60*k)],6,1,1,c='#b9cce0')
def b6():
    """there it is"""
    d=212; HIT,BOX,UPP,SEE,TK,PULL=20,36,58,76,84,122; K=.31; X0=640; GY=1068
    def f(i):
        c=C(gl(i,(0,740),(PULL-8,770),(PULL+46,1640),(d,1700)),gl(i,(0,800),(PULL-8,815),(PULL+46,745),(d,745)),gl(i,(0,1.42),(PULL-8,1.52),(PULL+46,.75),(d,.73)),0,shake(i,HIT,16)); G=city(c)
        u=S((i-UPP)/7.); hop=26*math.sin(math.pi*max(0,min(1,(i-SEE)/9.))) if i>=SEE else 0; low=168*(1-u)-hop; M_=Mo(X0,GY-4+low,K,0,1); tk=S((i-TK)/9.)
        e=T(i,(0,ey(0,0,.9)),(UPP+4,ey(.1,-.6,.1)),(SEE-4,ey(.9,.0,.0)),(TK+10,ey(.7,.7,.2)),(TK+20,ey(.95,.0,.1)),(TK+30,ey(.8,.6,.25)),(PULL-2,ey(.95,-.1,.0)),(PULL+34,ey(.95,-.1,.3)))
        m=P(MH,eyes=e,x=T(i,(0,dict(m='tight')),(UPP+4,dict(m='o',br=(8,0))),(SEE,dict(m='o',br=(16,0))),(TK+4,dict(m='smile',cheek=.8)),(PULL+26,dict(m='tight')))); m=blink(i,m,70)
        hx,hy=X0+24,GY-4+low-318; hd=(X0+92,GY-150); PX,PY=lp2((hx,hy),hd,tk)
        if tk>.05: m=pose(m,M_.h(PX-34,PY-40,0,'open',-1,1,60),M_.h(PX+34,PY-40,0,'open',1,1,60))
        else: m=pose(m,M_.h(X0-70,GY-150+low,150,'open',-1,1,60),M_.h(X0+70,GY-150+low,30,'open',1,1,60))
        us=S((i-UPP-10)/8.); sx=X0-196; n=nn(eyes=T(i,(0,dict(px=0,py=0,up=.9)),(UPP+16,dict(px=-.7,py=.0,up=.4)),(TK+10,dict(px=-.8,py=-.1,up=.4)),(PULL+10,dict(px=-.8,py=-.1,up=.3))),mouth='shut'); n=blink(i,n,UPP+30,PULL+20)
        def B_(s):
            if i<HIT:                                           # it gets dark round him
                q=i/float(HIT); shd(s,X0,GY+6,60+170*q); R=150; y=-420+(GY-R+420)*q**1.5; s.ell(X0,y,R,R,'#f4f9fc',9.5)
                with s.at(X0,y,i*24):
                    for t9,fn in((0,lambda:_leg(s,R)),(2.1,lambda:_leg(s,R,1)),(4.0,lambda:parcel(s,0,0,.62,0,K6)),(5.2,lambda:_eyes9(s))):
                        with s.at(math.cos(t9)*R*.92,math.sin(t9)*R*.92,math.degrees(t9)+90,.6): fn()
            elif i>=HIT+3:
                ruck(s,X0-50,GY-180+low,.36,-4); (M_.d(s,m,legs=False) if u<.98 else mm(s,X0,GY-4-hop,K,1,m,FT,0)); us>.02 and sn(s,n,sx,GY-16+130*(1-us),.29,-1,cosy_=False,sh=False)
        def F_(s):
            if i>=HIT: 
                t=i-HIT; q=1+.22*math.exp(-t/4.)*math.cos(t*1.1); mound(s,X0,GY+16,q); 
                if t<16: [s.ell(X0+math.cos(a)*(150+26*t),GY-40+math.sin(a)*(90+17*t)+.9*t*t,20-t,19-t,'#f6fafc',6) for a in np.linspace(3.3,6.1,11)]
                us<.98 and [s.line([(sx+q*12,GY-60),(sx+q*18,GY-116-14*us)],13,0,0,c=N['skin']) or eye(s,sx+q*18,GY-128-14*us,13,14,.2,0,.4,0,N['lid'],0,5,w=7) for q in(-1,1)] if i>=HIT+14 and us<.2 else None
            if i>=BOX-9:
                if i<BOX: q=(i-BOX+9)/9.; parcel(s,hx,-200+(hy+200)*q*q,.36,200*(1-q),K6)
                else: q=max(0,1-(i-BOX)/5.); parcel(s,PX,PY+(0 if tk<.05 else 26*tk),.36,-4*(1-tk),K6,sq=1-.2*q)
                if tk>.05: [M_.sl(s,m[a]) for a in('al','ar') if m.get(a)]
        def L_(s):
            if SEE<=i<SEE+12: [s.line([(X0+40+math.cos(a)*150,GY-300+math.sin(a)*120),(X0+40+math.cos(a)*190,GY-300+math.sin(a)*152)],6,1,1) for a in np.linspace(-2.4,-.7,5)]
            if i in range(HIT,HIT+4): burst(s,X0,GY-40,300+30*(i-HIT),360+40*(i-HIT),13,5.,8)
        return pic(G,c.L(B_),c.L(F_),c.L(L_),vign(.18))
    return d,f
# ------------------------------------------------------------------ who else lives behind a blue door
def bath9(s,i,t):
    with s.at(0,0,0,.80):
        DX9,y=0,0; [s.line([(-110,y-60*q),(110,y-60*q)],3.5,0,0,c='#8fbcc6') for q in range(8)]; [s.line([(-110+55*q,y),(-110+55*q,y-460)],3.5,0,0,c='#8fbcc6') for q in range(5)]; s.shape([(-120,y-60,1),(120,y-60,1),(120,y+4,1),(-120,y+4,1)],'#d9b08a',6)
        tub9(s,36,y-20,.62,'back'); camel(s,150,y-96,.50,-1,i,0,1,look=(-.8,.1),up=.05 if t<10 else .45,sit=1); tub9(s,36,y-20,.62,'front',i); s.shape([(-104,y-420),(-60,y-436),(-40,y-300),(-70,y-210),(-104,y-190)],'#e88a9c',6); [s.ell(-60+30*q,y-250-((i*1.2+q*31)%120),11-q,11-q,None,4.5,c='#ffffff') for q in range(5)]
GF,GFS='#f0c65a','#a8683a'
def gir_legs(s,i,t):
    s.shape([(-90,-330,1),(90,-330,1),(90,-232),(0,-210),(-90,-232)],GF,7); [s.shape([(x-20,y-14),(x+4,y-20),(x+20,y-4),(x+8,y+14),(x-16,y+12)],GFS,0) for x,y in((-46,-262),(10,-250),(56,-280),(-10,-300))]
    for x,c_ in((-24,0),(26,0),(-56,1),(56,1)): limb(s,[(x,-236),(x*1.04+3*math.sin(i*.2+x),-120),(x*1.1,-16)],GF if c_ else '#d9ac48',21,7); [s.ell(x+(q%2)*8-4,-200+q*44,7,9,GFS,0) for q in range(4)]; s.shape([(x*1.1-15,0,1),(x*1.1-12,-20),(x*1.1+12,-20),(x*1.1+15,0,1)],'#5a4038',6.5)
def gir_head(s,x,y,o,i):
    """out of the window upstairs, and down"""
    if o<.02: return
    P0=(x+6,y+6); H=(x-26-74*o,y-20+150*o); mid=(x-20-50*o,y-40*o); s.line([P0,mid,H],58,0,0); s.line([P0,mid,H],43,0,0,c=GF); [s.ell(*lp2(P0 if q<2 else mid,mid if q<2 else H,(q%2)*.5+.3),8,10,GFS,0) for q in range(4)]
    with s.at(H[0],H[1],-14+4*math.sin(i*.1)):
        [(s.line([(q*13+8,-30),(q*16+10,-66)],15,0,0),s.line([(q*13+8,-30),(q*16+10,-66)],5,0,0,c=GF),s.ell(q*16+10,-70,10,9,GFS,6)) for q in(-1,1)]; [s.shape([(q*34+10,-24),(q*74+10,-40),(q*66+10,-12)],GF,7) for q in(-1,1)]
        s.shape([(-34,-34),(14,-44),(50,-30),(48,10),(14,30),(-20,58),(-64,66),(-78,40),(-60,14)],GF,8); s.shape([(-34,34),(-20,58),(-64,66),(-78,40),(-60,18)],'#f4dfae',0); s.shape([(-34,-34),(14,-44),(50,-30),(48,10),(14,30),(-20,58),(-64,66),(-78,40),(-60,14)],None,8); s.ell(-62,34,3.6,4.6,INK,0); s.ell(-46,28,3.6,4.6,INK,0); s.line([(-60,56),(-40,52),(-26,44)],5,1,1); [eye(s,-14+q*17,-12,15,17,-.5,.7,.35,0,'#d9ac48',0,5,w=7) for q in(-1,1)]
def wh_eye(s,i,t):
    s.shape([(-120,-340,1),(120,-340,1),(120,20,1),(-120,20,1)],'#6f92b8',0); s.shape([(-120,-60),(-20,-40),(120,-66),(120,30,1),(-120,30,1)],'#f2ecd8',6.5); up=.1 if t<8 else .42; up=1. if t in(17,18,19) else up; eye(s,-4,-176,58,64,-.75,.05,up,.0,'#55749a',0,9); [s.ell(x,y,9,8,'#a9bcd0',5) for x,y in((58,-262),(40,-282),(-60,-86))]; s.line([(-66,-268),(-10,-284),(50,-262)],8,1,1)
def zeb(s,i,t):
    s.shape([(-60,10,1),(-66,-110),(-30,-160),(30,-160),(66,-110),(60,10,1)],'#fbf6ea',8); [s.line([(-60+q*0,-20-q*32),(-24,-30-q*32)],11,0,1) or s.line([(60,-20-q*32),(24,-30-q*32)],11,0,1) for q in range(4)]
    sh=0 if t<20 else 9*math.sin((t-20)*1.05)*max(0,1-(t-20)/18.)
    with s.at(sh,-196,sh*.5):
        [s.shape([(q*22,-54),(q*40,-104),(q*56,-60)],'#fbf6ea',7.5) for q in(-1,1)]; s.shape([(-14,-62),(-10,-104),(0,-84),(10,-108),(16,-62)],INK,6)
        L=[(-46,-40),(-20,-66),(20,-66),(46,-40),(40,20),(28,64),(0,74),(-28,64),(-40,20)]; s.shape(L,'#fbf6ea',8)
        with s.inside(L): [s.line([(q*50,-46+w*26),(q*20,-34+w*24)],10,0,1) for q in(-1,1) for w in range(4)]; s.line([(0,-66),(0,-30)],10,0,1); s.shape([(-50,40),(0,26),(50,40),(50,90),(-50,90)],'#6a6474',0)
        s.shape(L,None,8); [eye(s,q*19,-14,14,16,-.6,.2 if t<16 else .0,.3,0,'#d8d0c8',0,5,w=7) for q in(-1,1)]; [s.ell(q*11,48,4,5,INK,0) for q in(-1,1)]; s.line([(-10,62),(10,62)],5,1,1)
def mouse(s,i,t,x=-26):
    with s.at(x,0,0,.62): s.shape([(-20,0),(-26,-30),(0,-52),(26,-30),(20,0)],'#a8506a',7); [s.ell(q*24,-92,17,17,'#a8a0a8',7) for q in(-1,1)]; s.ell(0,-68,28,25,'#b8b0b8',7); [eye(s,q*10,-72,8,9,-.4,-.8,.1,0,'#a8a0a8',0,4,w=6) for q in(-1,1)]; s.ell(0,-58,4,3.4,'#e0689a',4); s.line([(18,-4),(50,2),(70,-14)],5,0,1); [s.shape([(q*12-10,4),(q*12-8,-6),(q*12+10,-6),(q*12+12,4)],'#e88a9c',5) for q in(-1,1)]
def leaf9(s,x,o,w,fn,inn='#f0d8a0'):
    """a blue door in this street, o open"""
    I_=[(-80,0,1),(-80,-274),(-50,-306),(0,-316),(50,-306),(80,-274),(80,0,1)]
    with s.at(x,1004):
        if o>.01:
            s.shape(I_,inn,6)
            with s.inside(I_): fn()
            s.shape(I_,None,7)
        c1,c2=('#3f78cc','#5a8fd8') if w<.5 else ('#2f58a4','#3f6ab8'); q=math.cos(o*1.5); X=lambda a:80-(80-a)*q; oo=14*o; s.shape([(80,0,1),(X(-80),oo,1),(X(-80),-274-oo),(X(-50),-306-oo),(X(0),-316-oo*.6),(X(50),-306),(80,-274)],c1,7); q>.3 and [s.shape([(X(a),b,1),(X(a+50),b,1),(X(a+50),b+90,1),(X(a),b+90,1)],c2,4.5) for a in(-62,12) for b in(-244,-124)]; s.ell(X(-62),-140,8,8,'#f4d88a',4.5)
def b6b():
    """he rings at all of them"""
    WHO=((1,62,'camel'),(2,72,'gir'),(3,48,'whale'),(4,56,'zeb'),(5,62,'mirror'),(6,66,'mouse')); T0=[sum(w[1] for w in WHO[:q]) for q in range(len(WHO)+1)]; d=T0[-1]; K=.31; GY=1068; WH=7
    def f(i):
        q=max(j for j in range(len(WHO)) if T0[j]<=i); ix,dr,who=WHO[q]; t=i-T0[q]; w=CW[q]; xd=DX[ix]; end=dr-WH; go=t>=end and q<len(WHO)-1; 
        px=xd+(600*S((t-end)/float(WH)) if go else 0); 
        o=S((t-15)/6.)*(1-S((t-(end-9))/5.)); th=t-21; G9=who=='gir'
        c=C(px-86,gl(t,(0,850),(26,850),(40,770 if G9 else 850),(end-8,770 if G9 else 850),(dr,850)),gl(t,(0,1.55),(26,1.62),(40,1.40 if G9 else 1.66),(end-8,1.40 if G9 else 1.66),(dr,1.55)),0); G=city(c,w)
        if go: G=cv2.blur(G,(121,1))
        mx=px-196; f_,dy=_pc.wk(i,8) if go else (FT,0); lk=who=='mouse' and th>6; M_=Mo(mx,GY,K,8 if go else 0,1,dy); PX,PY=mx+66,GY-118+dy*K; kn=5<=t<15
        smile=dict(m='smile',cheek=.7) if q<2 else dict(m='smile',cheek=.2) if q<4 else dict(m='tight')
        look=dict(camel=ey(.9,.2,.0) if th<12 else ey(.9,.2,.35),gir=ey(.9,.0,.1) if th<10 else ey(.8,-.95,.0),whale=ey(.95,-.1,.0),zeb=ey(.9,.0,.1) if th<7 else ey(.6,.8,.3) if th<13 else ey(.9,.0,.3),mirror=ey(.9,.0,.1),mouse=ey(.9,.0,.2) if th<7 else ey(.9,-.4,.2) if th<13 else ey(.7,.9,.15))[who]
        ex=dict(camel=dict(m='o',br=(14,0)) if th<14 else dict(m='wob'),gir=dict(m='tight') if th<10 else dict(m='o',br=(12,0)),whale=dict(m='o',br=(18,0)),zeb=dict(m='smile',cheek=.5) if th<20 else dict(m='tight'),mirror=dict(m='smile',cheek=.5),mouse=dict(m='tight') if th<13 else dict(m='o',br=(6,0)))[who]
        m=P(MH,eyes=ey(.9,.1,.25) if o<.3 else look,x=smile if t<17 else ex if o>.3 else dict(m='tight') if q<4 else dict(m='wob')); m=blink(i,m,T0[q]+3,T0[q]+38); wv=who=='mirror' and 8<=th<26
        al=M_.h(PX-34,PY+3,0,'open',-1,1,40)
        if kn: ar=M_.h(xd-74+8*math.sin(i*1.5),GY-210,0,'fist',1,1,60)
        elif wv: ar=M_.h(mx+96,GY-268+10*math.sin(i*.9),-60,'open',1,1,60)
        elif who=='zeb' and 0<=th<26: ar=M_.h(PX+34,PY-40,0,'open',1,1,40)
        else: ar=M_.h(PX+33,PY+3,0,'open',1,1,40)
        m=pose(m,al,ar); sx=px-352; n=nn(eyes=dict(px=-.8,py=.0,up=.35+.05*q) if not(who=='mirror' and th>10 and o>.3) else dict(px=0,py=0,up=.45),mouth='shut'); n=blink(i,n,T0[q]+26,T0[q]+50)
        def mir(s):                                             # a very nice man
            s.shape([(-120,-340,1),(120,-340,1),(120,20,1),(-120,20,1)],'#c4dce4',0); Q=Mo(60,14,K,0,-1); qx,qy=60-66,14-118; m9=P(m); m9=pose(m9,Q.h(qx+34,qy+3,180,'open',-1,1,40),Q.h(60-96,14-268+10*math.sin(i*.9),-120,'open',1,1,60) if wv else Q.h(qx-33,qy+3,180,'open',1,1,40)); mm(s,60,14,K,-1,m9,FT,0)
            with s.at(qx,qy+26,0,-1,1): parcel(s,0,0,.335,0,K6)
            m9.get('ar') and Q.sl(s,m9['ar']); [s.flat([(a,-340),(a+34,-340),(a-86,20),(a-120,20)],'#ffffff',70) for a in(40,96)]
        fn=dict(camel=lambda s:bath9(s,i,th),gir=lambda s:gir_legs(s,i,th),whale=lambda s:wh_eye(s,i,th),zeb=lambda s:zeb(s,i,th),mirror=mir,mouse=lambda s:mouse(s,i,th))[who]
        def D_(s): leaf9(s,xd,o,w,lambda:fn(s),dict(camel='#bfe0e4',gir='#e8d0a0',whale='#6f92b8',zeb='#e0b0a0',mirror='#c4dce4',mouse='#ffd97a')[who])
        def W_(s):
            if who=='whale' and th>0: a=S(th/16.); s.shape([(xd-78,1002),(xd-90-60*a,1030),(xd-60-130*a,1076),(xd+20,1090),(xd+100+80*a,1070),(xd+84,1010),(xd+76,1002)],'#8fc4d8',6)
            if who=='gir': y=1000-640+110; gir_head(s,xd,y,S((th-9)/8.)*(1-S((t-end+12)/6.)),i)
        def A_(s):
            shd(s,mx,GY+4,66); ruck(s,mx-50,GY-177+dy*K,.36,-4); sn(s,n,sx,GY+4,.29,-1,cosy_=False,sh=False); mm(s,mx,GY,K,1,m,f_,M_.r,dy=dy); lift=40*S(th/5.)*(1-S((th-24)/5.)) if who=='zeb' and th>0 else 0; parcel(s,PX+lift*.6,PY+26-lift,.335,0,K6); m.get('ar') and M_.sl(s,m['ar'])
            if kn and (i//3)%2: [s.line([(xd-96+math.cos(a)*30,GY-214+math.sin(a)*30),(xd-96+math.cos(a)*50,GY-214+math.sin(a)*50)],5,1,1) for a in(2.4,3.2,4.)]
        return pic(G,*([] if go else [c.L(D_),c.L(W_)]),c.L(A_),vign(.18+.2*w))
    return d,f
# ------------------------------------------------------------------ rain
def rain(s,i,n=60,k=1.,seed=2,y1=1120):
    g=random.Random(seed)
    for q in range(n): x,y0,v=g.uniform(-40,2100),g.uniform(0,1400),g.uniform(.8,1.2); y=(y0+i*46*v)%1400-160; s.line([(x-y*.16,y),(x-(y+66*k)*.16,y+66*k)],4*k,0,0,c='#8fa6d0')
def splat(s,i,x0,x1,y0,y1,n=16,seed=4):
    for q in range(n):
        t=(i+q*5)%14; g=random.Random(q*91+(i+q*5)//14*17+seed); x,y=g.uniform(x0,x1),g.uniform(y0,y1)
        if t<6: s.line([(x-6-2*t,y-4-2*t),(x-3-t,y)],3.6,1,1,c='#b9c9e8'); s.line([(x+6+2*t,y-4-2*t),(x+3+t,y)],3.6,1,1,c='#b9c9e8')
KY=1112
def sitm(s,x,m,K=.42,b=0.,f_=(-52,58)):
    """he sits on the kerb. feet in the gutter"""
    M_=Mo(x,KY+150*K/.42+b,K,0,1); M_.d(s,m,legs=False)
    for q,fx in zip((-1,1),f_): s.line([(x+q*36,KY-18),(x+fx,KY+22),(x+fx*1.05,KY+124)],56,0,0); 
    for q,fx in zip((-1,1),f_): s.line([(x+q*36,KY-18),(x+fx,KY+22),(x+fx*1.05,KY+124)],39,0,0,c=M['fur']); fy=KY+140; s.shape([(x+fx-34,fy+6),(x+fx-32,fy-20),(x+fx+2,fy-32),(x+fx+34,fy-20),(x+fx+42,fy+6)],M['hoof'],8)
    return M_
def cupr(s,x,y,c,lv=1.,bag=0.,r=0):
    cup(s,x,y,.42,c,r=r)
    if bag: s.line([(x+8,y-40),(x+26,y-26),(x+28,y-8)],4,0,0); s.shape([(x+20,y-10,1),(x+38,y-10,1),(x+38,y+8,1),(x+20,y+8,1)],'#fffaf0',4)
MXK,SXK,PXK=1080,1440,1272
def kerb(c): return city(c,1.)
def b7():
    """it's been a long way"""
    d=262; RN,CUPD,STR,HND=74,132,164,206; K=.42
    def f(i):
        c=C(gl(i,(0,1330),(60,1252),(d,1252)),gl(i,(0,800),(60,900),(100,930),(150,950),(d,952)),gl(i,(0,.84),(60,1.12),(100,1.5),(150,1.72),(d,1.78))); G=kerb(c); wet=S((i-RN)/60.); st=S((i-STR)/14.); hn=S((i-HND)/7.)
        e=T(i,(0,ey(.1,.1,.45)),(34,ey(.5,.6,.4)),(RN+16,ey(.75,.75,.2)),(RN+34,ey(.75,.8,.05)),(CUPD,ey(.7,.8,.45)),(STR,ey(.75,.7,.4)),(HND+4,ey(.8,.6,.1)),(HND+20,ey(.95,.0,.15)))
        m=P(MH,eyes=e,x=T(i,(0,dict(m='tight')),(RN+34,dict(m='o',br=(12,0))),(CUPD,dict(m='wob')),(STR,dict(m='tight')),(HND+4,dict(m='o',br=(6,0))),(HND+22,dict(m='wob')))); m=blink(i,m,22,60,CUPD+10,HND+40); b=5*S((i-CUPD)/14.)+1.5*math.sin(i*.09)
        M_=Mo(MXK,KY+150+b,K,0,1); BW=(PXK-28,KY-118); hx,hy=lp2((MXK+66,KY-60),(BW[0]-26*st+4,BW[1]-14-2*st),S((i-STR+14)/12.)); cp=S((i-CUPD)/10.)
        m=pose(m,M_.h(MXK-70,KY-70+b if cp<.5 else KY-10,20,'fist' if cp<.5 else 'rest',-1,1,60),M_.h(hx,hy,20,'pinch' if i>STR-10 else 'rest',1,1,60))
        S_=Sn(SXK,KY+8,.40,0,1); n=nn(eyes=T(i,(0,dict(px=-.1,py=.1,up=.5)),(40,dict(px=-.7,py=.3,up=.4)),(RN+36,dict(px=-.8,py=.7,up=.2)),(CUPD+6,dict(px=-.8,py=-.1,up=.35)),(STR+6,dict(px=-.8,py=.6,up=.25)),(HND+10,dict(px=-.85,py=-.25,up=.3))),mouth='shut'); n=blink(i,n,30,90,150,HND+36); hn>.05 and (n:=P(n,af=S_.h(lp2((SXK-60,KY-70),(hx+22,hy-6),hn)[0],lp2((SXK-60,KY-70),(hx+22,hy-6),hn)[1],-170,'open','af',1,60)))
        def A_(s):
            s.ell(MXK+10,KY+150,120,14,'#2f3454',0); sitm(s,MXK,m,K,b); sn(s,n,SXK,KY+8,.40,1,cosy_=False,sh=False)
            cupr(s,MXK-78,KY-66+b if cp<.5 else KY+2,'#7fb0b8',bag=1 if i<CUPD else 1); cupr(s,SXK-96,KY+4,'#e8b04a')
            parcel(s,PXK,KY+6,.50,0,dict(K4,corner=1,wet=wet)); 
            if st>.02: s.line([BW,((BW[0]+hx)/2,(BW[1]+hy)/2+6),(hx+6,hy+4)],8,0,0); s.line([BW,((BW[0]+hx)/2,(BW[1]+hy)/2+6),(hx+6,hy+4)],3.4,0,0,c='#f4e4c0')
            i>STR-16 and m.get('ar') and M_.sl(s,m['ar'])
            if hn>.05: X_,Y_=lp2((SXK-60,KY-70),(hx+22,hy-6),hn); s.line([(SXK-54,KY-96),(SXK-90,KY-84),(X_+16,Y_)],29,0,0); s.line([(SXK-54,KY-96),(SXK-90,KY-84),(X_+16,Y_)],14,0,0,c=N['skin']); s.shape([(X_-24,Y_-10),(X_+8,Y_-20),(X_+26,Y_-2),(X_+8,Y_+14),(X_-22,Y_+10)],N['skin'],7)
            if 20<=i<150: [s.ell(x+4*math.sin(i*.4+x),y-30-((i*2+x)%26),2.6,4,'#b9c9e8',0) for x,y in((MXK-78,KY-66),)]
        return pic(G,c.L(A_),c.L(lambda s:splat(s,i,500,1980,KY-90,KY+190,22)),lambda s:rain(s,i,46,1.),vign(.42))
    return d,f
def b7b():
    """she remembers him quite well"""
    d=176; A0,A1,DN=26,128,140; k=4.6; CX_,CY_=960+0,560
    LX=lambda a,b:(CX_+(a)*.98*k,CY_+(b)*.98*k)
    def f(i):
        G=memo('kclose',lambda:cv2.GaussianBlur(kerb(C(1236,1050,3.0)),(0,0),16)).copy(); nw=max(0,min(1,(i-A0)/float(A1-A0))); a=-1.6+6.283*min(1,nw*2.4)
        tgt=LX(38+math.cos(a)*25,4+math.sin(a)*23) if nw<.42 else LX(*gl9(nw)); q=S((i-10)/14.)*(1-S((i-DN)/12.)); bx,by=lp2((1700,1300),tgt,q)
        def A_(s):
            parcel(s,CX_-38*k,CY_+66*k,k,0,dict(K4,corner=1,wet=1.,new=nw))
            # his hands: a roof
            [mp_cast.skyhoof(s,x_,120+6*math.sin(i*.08+x_),'open',a_,3.0,f_9,-300,dx) for x_,a_,f_9,dx in((640,60,1,-160),(1290,120,-1,160))]
        def B_(s):
            if q>.02: 
                with s.at(bx,by,26,1.9): s.line([(0,-6),(0,-150)],13,0,0); s.line([(0,-6),(0,-150)],6.4,0,0,c='#c98a4a'); s.shape([(-9,-34,1),(9,-34,1),(8,-14),(0,0),(-8,-14)],'#3a3440',5.5)
                hx,hy=bx+96,by-196; s.line([(hx+20,hy+10),(hx+260,hy+260),(hx+330,1400)],150,0,0); s.line([(hx+20,hy+10),(hx+260,hy+260),(hx+330,1400)],122,0,0,c=N['skin']); s.shape([(hx-60,hy-30),(hx-20,hy-76),(hx+50,hy-70),(hx+96,hy-10),(hx+80,hy+60),(hx+10,hy+66),(hx-40,hy+36)],N['skin'],14); s.line([(hx-46,hy+6),(hx+6,hy+2)],9,1,1); s.line([(hx-36,hy+32),(hx+12,hy+28)],9,1,1)
        return pic(G,A_,B_,lambda s:[s.line([(x-y*.16,y),(x-(y+90)*.16,y+90)],6,0,0,c='#8fa6d0') for x,y in[((q*137+31)%2100,((q*331+i*70)%1500)-200) for q in range(26)] if not 420<x-y*.16<1500 or y<20],vign(.4))
    return d,f
def gl9(n):
    P9=((.42,(30,-16)),(.48,(23,8)),(.53,(46,-16)),(.60,(53,8)),(.66,(29,4)),(.72,(47,4)),(.78,(29,4)),(.83,(47,4)),(.88,(38,15)),(.94,(28,20)),(1.0,(48,20)))
    for (a,p),(b,q) in zip(P9,P9[1:]):
        if n<=b: t=S((n-a)/(b-a)); return lp2(p,q,t)
    return P9[-1][1]
def b7c():
    """one teabag"""
    d=230; TEAR,CL9,DRY=70,116,120; K=.42
    def f(i):
        c=C(gl(i,(0,1252),(110,1252),(d,1330)),gl(i,(0,952),(110,940),(d,770)),gl(i,(0,1.78),(110,1.6),(d,.84))); G=kerb(c)
        two=i>=TEAR; g_=S((i-40)/14.)*(1-S((i-TEAR-26)/10.)); cl=S((i-CL9+10)/9.)*(1-S((i-CL9-10)/12.)); dr=i>=CL9+30
        e=T(i,(0,ey(.75,.8,.15)),(26,ey(.95,.0,.3)),(48,ey(.8,.4,.35)),(CL9-10,ey(.9,.2,.3)),(CL9+24,ey(.2,.0,.6)),(CL9+40,ey(0,0,.98)),(CL9+70,ey(.4,.0,.5))); m=P(MH,eyes=e,x=T(i,(0,dict(m='o',br=(-8,6))),(12,dict(m='smile',cheek=.6)),(48,dict(m='tight')),(TEAR+4,dict(m='smile',cheek=.4)))); m=blink(i,m,20,60,CL9+10); b=1.5*math.sin(i*.09)
        M_=Mo(MXK,KY+150+b,K,0,1); tx,ty=PXK+6,KY-190; sip=S((i-CL9-28)/10.)*(1-S((i-CL9-56)/10.)); H1=lp2(lp2((MXK-70,KY-66),(MXK+110,KY-150),cl),(MXK+36,KY-190),sip); cx1,cy1=H1[0]-6,H1[1]+4
        rh=lp2((MXK+70,KY-40),(tx-16-(22*S((i-TEAR)/4.) if two else 0),ty),g_); m=pose(m,M_.h(H1[0],H1[1],20,'fist',-1,1,60),M_.h(rh[0],rh[1],20,'pinch' if g_>.2 else 'rest',1,1,60)); 
        S_=Sn(SXK,KY+8,.40,0,1); lh=lp2((SXK-80,KY-70),(tx+22+(22*S((i-TEAR)/4.) if two else 0),ty),g_); H2=lp2((SXK-96,KY-20),(PXK+60,KY-150),cl); n=nn(eyes=T(i,(0,dict(px=-.8,py=.6,up=.4)),(30,dict(px=-.85,py=-.1,up=.4)),(TEAR+20,dict(px=-.8,py=.2,up=.4)),(CL9+20,dict(px=-.3,py=.0,up=.55)),(CL9+50,dict(px=0,py=0,up=.98))),mouth='shut'); n=blink(i,n,20,64,100); (g_>.05 or cl>.05) and (n:=P(n,af=S_.h((lh if g_>cl else H2)[0]+14,(lh if g_>cl else H2)[1]+8,-160,'open','af',1,60)))
        def A_(s):
            s.ell(MXK+10,KY+150,120,14,'#2f3454',0); sitm(s,MXK,m,K,b); sn(s,n,SXK,KY+8,.40,1,cosy_=False,sh=False); parcel(s,PXK,KY+6,.50,0,dict(K4,corner=1,wet=1.,new=1.)); 
            cupr(s,cx1,cy1,'#7fb0b8',bag=1 if i>TEAR+30 else 0,r=20*sip); cupr(s,*(H2 if cl>.05 else (SXK-96,KY+4)),'#e8b04a',bag=1 if i>TEAR+30 else 0); m.get('al') and M_.sl(s,m['al'])
            if g_>.3 and i<TEAR+30:                             # it had to do for both
                if not two: s.shape([(tx-22,ty-6,1),(tx+24,ty-6,1),(tx+24,ty+36,1),(tx-22,ty+36,1)],'#fffaf0',5.5); s.shape([(tx-16,ty+12,1),(tx+18,ty+12,1),(tx+18,ty+31,1),(tx-16,ty+31,1)],'#a8704a',0)
                else: q=22*S((i-TEAR)/4.); [(s.shape([(tx+sg*(q+22),ty-6,1),(tx+sg*q,ty-6,1),(tx+sg*(q+5),ty+8,1),(tx+sg*(q-2),ty+22,1),(tx+sg*(q+3),ty+36,1),(tx+sg*(q+22),ty+36,1)],'#fffaf0',5.5),s.shape([(tx+sg*(q+17),ty+12,1),(tx+sg*(q+6),ty+12,1),(tx+sg*(q+5),ty+31,1),(tx+sg*(q+17),ty+31,1)],'#a8704a',0)) for sg in(-1,1)]
                m.get('ar') and M_.sl(s,m['ar'])
            if CL9<=i<CL9+8: [s.line([((cx1+H2[0])/2+math.cos(a)*30,cy1-20+math.sin(a)*30),((cx1+H2[0])/2+math.cos(a)*50,cy1-20+math.sin(a)*50)],4.5,1,1) for a in(-2.3,-1.57,-.8)]
        rn=int(46*(1-S((i-DRY)/60.)))
        return pic(G,c.L(A_),c.L(lambda s:splat(s,i,500,1980,KY-90,KY+190,int(rn*.5))),lambda s:rain(s,i,rn,1.),vign(.42))
    return d,f
# ------------------------------------------------------------------ and all the time
def p2():
    """some of us walk upside down and don't notice"""
    d=196; k=.47; R=GRR*k; CX_,CY_=960,520
    yy,xx=np.mgrid[0:270,0:480].astype(np.float32); xx=xx*4-CX_; yy=yy*4-CY_; rr=np.sqrt(xx*xx+yy*yy)
    def f(i):
        A=gl(i,(0,176),(d,228)); th=gl(i,(0,283),(d,332)); rot=th-A; su=math.radians(gl(i,(0,62),(24,70),(150,222),(d,236))-90); B9=im3('skyn')[:540,:1920]; G=np.ascontiguousarray(np.vstack([B9,B9[::-1]])); G=cv2.addWeighted(G,.62,np.full_like(G,(16,20,46)),.38,0); SK9=G.copy()
        G=planet(G,rot,CX_,CY_,k); f_,dy=_pc.wk(i,18)
        def W_(s):
            a=math.radians(A-90); x,y=CX_+math.cos(a)*(R-1),CY_+math.sin(a)*(R-1); lw=s.lw; s.lw=lw*.9
            with s.at(x,y,A,.74): two9(s,0,0,i,1.,f_,dy,mk=dict(K4,corner=1,wet=1.,new=1.))
            s.lw=lw
        G=np.ascontiguousarray(pic(G,W_).a[:,:,:3]); dt=(xx*math.cos(su)+yy*math.sin(su))/R; L=np.clip((dt+.10)/.34,0,1); L=L*L*(3-2*L); w=np.clip((R*1.42-rr)/(R*.16),0,1); shade=cv2.resize(w*(1-L),(1920,1080)); shade*=cv2.blur((np.abs(G.astype(np.int16)-SK9).max(2)>5).astype(np.float32),(3,3)); G=G.astype(np.float32); D=G*np.array((.30,.36,.60),np.float32); G=G+(D-G)*shade[...,None]*.92; G=np.ascontiguousarray(np.clip(G,0,255).astype(np.uint8))
        def S_(s):
            x,y=CX_+math.cos(su)*760,CY_+math.sin(su)*560; s.ell(x,y,64,64,'#ffd25a',9); [s.line([(x+math.cos(a+i*.02)*86,y+math.sin(a+i*.02)*86),(x+math.cos(a+i*.02)*(112+8*(q%2)),y+math.sin(a+i*.02)*(112+8*(q%2)))],10,1,1,c='#ffd25a') for q,a in enumerate(np.linspace(0,6.283,13)[:-1])]
            x,y=CX_-math.cos(su)*760,CY_-math.sin(su)*520; s.ell(x,y,38,38,'#f4ecd2',8); s.ell(x-10,y-8,8,7,'#d8ceb0',0); s.ell(x+12,y+10,6,6,'#d8ceb0',0)
        return pic(G,S_,vign(.3))
    return d,f
SHOTS=[b6,b6b,b7,b7b,b7c,p2]
