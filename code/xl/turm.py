"""turm.py: a hundred floors. The street, the tower from below, the stairs from above, a corridor, the roof, the town at night. python3 turm.py -> /tmp/turm.jpg"""
from affe import *
def KZ(c,z,x,y,a=0.): c.translate(960,540);a and c.rotate(math.degrees(a));c.scale(z,z);c.translate(-x,-y)
H0,H1,H2,H3='#2A2C72','#5A3F92','#B0568E','#F08A6A';LI,LID='#FFD581','#E0964A'
GY=880.
def himmel(c,t=0,n=0.,hz=900.,sterne=0.,mond=None):
    """n: 0 the last of the evening .. 1 night. hz: where the horizon is"""
    G=Pic(c);A=(H0,'#43398A',H1,'#8A4A92',H2,'#DB6C78',H3);B=('#141A4E','#1A2360','#212E74','#2A3A86','#344898','#3F57A6','#4B66B2');Y=(-900,-340,-60,190,410,590,740);[G.fill(R4(-20,hz-900+y+ (0 if i else -400),1960,2200),mixc(A[i],B[i],n)) for i,y in enumerate(Y)]
    if sterne>0:
        for i in range(220): R=random.Random(i);x,y=R.uniform(0,1920),hz-R.uniform(0,1)**.8*1300;s=R.uniform(1.2,3.4)*(1+.3*sin(t*.12+i));G.fill(ell(x,y,s,s),'#EAF0FF',min(1.,sterne*1.6-R.random()*.6) if sterne*1.6>R.random()*.6 else 0.)
        for i in range(260): R=random.Random(1000+i);u=R.uniform(-.1,1.1);x=u*2100-60;y=hz-1180+u*760+R.gauss(0,62);s=R.uniform(.8,2.2);G.fill(ell(x,y,s,s),'#DCE6FF',.75*sterne)
    if mond: G.fill(ell(*mond,mond[2]*0+130,130) if 0 else ell(mond[0],mond[1],mond[2]*1.25,mond[2]*1.25),'#FFF3D0',.14);G.fill(ell(mond[0],mond[1],mond[2],mond[2]),'#FFF3D0');[G.fill(ell(mond[0]+a*mond[2],mond[1]+b*mond[2],r*mond[2],r*mond[2]*.9),'#E6D4AE') for a,b,r in((-.4,-.2,.2),(.3,.34,.24),(.12,-.5,.12))]
def wolken(c,X=0.,y=500.,cl='#C9709A',a=.55,seed=1,n=5):
    G=Pic(c)
    for i in range(n): R=random.Random(seed*50+i);x=(R.uniform(0,2600)-X)%2700-400;w=R.uniform(200,420);G.fill(blob([(x-w,y+20,0),(x-w*.5,y-20),(x,y-34),(x+w*.6,y-16),(x+w,y+20,0)]),cl,a)
# ------------------------------------------------------------------ the street
def strasse(c,X=0.,t=0,n=0.):
    """x runs on and on. the camera is set, X is what it looks at"""
    G=Pic(c,4.4);k0=int((X-1400)//520)
    for k in range(k0,k0+7):
        R=random.Random(k+700);x=k*520;cl=('#7A5AA6','#9A5C8E','#5C62B2','#8A5478')[k%4];cd=mixc(cl,DUNK,.42);G.group([(R4(x,-700,520,GY+700),cl)],[(R4(x,-700,86,GY+700),cd)]+[(R4(x+R.uniform(90,460),R.uniform(-600,420),40,14),cd,.5) for _ in range(12)],lw=4.4)
        for i in range(3):
            for j in range(4):
                an=R.random()<.55;wx,wy=x+110+i*136,-560+j*220;G.group([(R4(wx,wy,86,120),LI if an else '#3A3F86')],[(poly([(wx,wy+120),(wx+86,wy+120),(wx+86,wy+54)]),LID if an else '#2C2F6E')],lw=3.4);G.line([(wx+43,wy),(wx+43,wy+120)],3.4,TK,(1,1),sm=False);G.group([(R4(wx-8,wy+120,102,11),mixc(cl,'#FFFFFF',.35))],lw=2.8)
        # a shop. somebody has left the light on
        G.group([(R4(x+70,430,250,GY-430),'#FFDE9A')],[(poly([(x+70,GY),(x+320,GY),(x+320,560)]),'#F0A95A'),(R4(x+100,700,60,180),'#C9704A'),(R4(x+190,660,90,220),'#A8584A'),(R4(x+84,560,220,10),'#C9704A')],lw=4.4);G.group([(R4(x+356,440,118,GY-440),'#4A3F7E')],[(R4(x+356,440,40,GY-440),'#342C5E'),(R4(x+378,470,74,200),'#FFDE9A')],lw=4.2);mk=(('#E8453C','#FFF3DC'),('#4F9A8A','#FFF3DC'),('#F8C43A','#E8653C'))[k%3]
        G.group([(poly([(x+56,400),(x+334,400),(x+356,470),(x+34,470)]),mk[0])],[(poly([(x+56+i*46.4,400),(x+79+i*46.4,400),(x+56+i*53.6,470),(x+34+i*53.6,470)]),mk[1]) for i in range(6)],lw=4.4)
    G.group([(R4(X-1600,GY,3200,60),'#8E7FC0')],[(R4(X-1600,GY+34,3200,30),'#5E5296')]+[(R4((k0+i)*180-400,GY,4,40),'#5E5296') for i in range(-4,24)],lw=4.);G.fill(R4(X-1600,GY+60,3200,900),'#3C3B78');G.fill(R4(X-1600,GY+60,3200,8),'#6A64A8');k1=int((X-1500)//300);[G.fill(poly([(k*300,GY+210),(k*300+150,GY+210),(k*300+130,GY+230),(k*300-20,GY+230)]),'#E9DCC0',.85) for k in range(k1,k1+12)]
def auto(c,x,y,s=1.,cl='#E8453C',platt=0.,a=0.,fl=1):
    G=Pn(c,4.6);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*fl,s*(1-platt*.8));cd=mixc(cl,DUNK,.42);G.group([(blob([(-190,-30,0),(-186,-84),(-110,-98,0),(-66,-160),(60,-160),(116,-98,0),(180,-84),(194,-30,0)]),cl)],[(R4(-220,-60,440,60),cd),(blob([(-94,-100,0),(-58,-148),(-8,-148,0),(-8,-100,0)]),'#BFE6F2'),(blob([(8,-100,0),(8,-148,0),(52,-148),(98,-100,0)]),'#8FC4DC')]);[G.group([(ell(u,-28,36,36),'#2A2440')],[(ell(u,-28,17,17),'#B9B6CC')]) for u in(-112,114)];G.group([(rrect(174,-78,20,22,6),'#FFE9A8')],lw=3.);c.restore()
def abdruck(c,x,y,s=1.):
    """a foot has been here"""
    G=Pic(c,4.6);c.save();c.translate(x,y);c.scale(s,s);G.group([(blob([(-330,0),(-300,-26),(0,-34),(250,-30),(330,0),(280,46),(0,60),(-280,46)]),'#2A2858')],[(blob([(-330,0),(-300,-26),(0,-34),(250,-30),(330,0),(200,6),(-200,8)]),'#1C1A44')]);[G.group([(ell(360+abs(i-1.5)*-10+(i%2)*6,-40+i*30,40,17),'#2A2858')],[(ell(354+abs(i-1.5)*-10,-46+i*30,38,14),'#1C1A44')]) for i in range(4)];[G.line([(sg*320,10),(sg*380,30+i*8),(sg*(430+i*20),16+i*22)],5.,'#1C1A44',(1,.2),sm=False) for sg in(-1,1) for i in(0,1)];c.restore()
# ------------------------------------------------------------------ the tower, in the round
ST_=[(0,130,15.),(130,236,11.5),(236,318,8.)];TOP=318.
def turm3(c,K,t=0,cl='#7C84C8',an=1.,z0=0.,reihen=1):
    """three blocks, one on the other. the camera can be anywhere outside"""
    o=K.o;S=ST_ if o[1]<200 else ST_
    order=S[::-1] if o[1]<100 else S
    for y0,y1,b in order:
        for seite in range(4):
            if seite==0 and o[2]<-b: f=lambda u,v:(u*b,v,-b);d=0.
            elif seite==1 and o[0]>b: f=lambda u,v:(b,v,u*b);d=.34
            elif seite==2 and o[0]<-b: f=lambda u,v:(-b,v,u*b);d=.34
            elif seite==3 and o[2]>b: f=lambda u,v:(u*b,v,b);d=0.
            else: continue
            flaeche(c,K,[f(-1,y0),f(1,y0),f(1,y1),f(-1,y1)],mixc(cl,DUNK,d),5.)
            nx=int(b/2.1);dy=6.2;ny=int((y1-y0-6)/dy)
            for j in range(ny):
                y=y0+4+j*dy;m=K.tief(f(0,y))
                if m<.5: continue
                for i in range(nx):
                    u0=-1+.16+(i)*(2-.2)/nx;u1=u0+(2-.2)/nx*.62;R=random.Random(i*31+j*7+seite*101+int(y0));lit=R.random()<.52*an;flaeche(c,K,[f(u0,y),f(u1,y),f(u1,y+3.7),f(u0,y+3.7)],(LI if d==0. else LID) if lit else mixc('#39407E',DUNK,d),max(0.,min(3.,K.f/m*.06)))
            [flaeche(c,K,[f(-1.05,y),f(1.05,y),f(1.05,y+2.4),f(-1.05,y+2.4)],mixc('#A9B0E6',DUNK,d),3.) for y in(y1-1.2,)]
        if o[1]>y1: flaeche(c,K,[(-b,y1+1.2,-b),(b,y1+1.2,-b),(b,y1+1.2,b),(-b,y1+1.2,b)],'#8E95D2',4.)
def stadt3(c,K,t=0,an=1.,r=9,cl='#4A55A6',abst=46.):
    """the town round about, seen from high up. an: a number or f(distance)"""
    L=[]
    for i in range(-r,r+1):
        for j in range(-r,r+1):
            if abs(i)<1 and abs(j)<1: continue
            R=random.Random(i*97+j*13);x,z=i*abst+R.uniform(-6,6),j*abst+R.uniform(-6,6);b=R.uniform(10,16);h=R.uniform(16,74)*(1.25 if abs(i)+abs(j)<4 else 1.);P=(x,h*.5,z);d=K.tief(P)
            if d>4: L.append((d,x,z,b,h,i*97+j*13))
    for d,x,z,b,h,sd in sorted(L,reverse=True):
        R=random.Random(sd);g=min(.62,max(0,(d-60)/700.));cc=mixc(('#5A66BA','#6E60B0','#4F74B0','#7A5CA2')[sd%4],'#2A3480',g);quader(c,K,x-b,x+b,0,h,z-b,z+b,cc,2.4 if d<260 else 1.4);l=an(hypot(x,z)) if callable(an) else an
        if l<=0: continue
        o=K.o
        for seite in range(4):
            if seite==0 and o[2]<z-b: f=lambda u,v:(x+u*b,v,z-b)
            elif seite==1 and o[2]>z+b: f=lambda u,v:(x+u*b,v,z+b)
            elif seite==2 and o[0]<x-b: f=lambda u,v:(x-b,v,z+u*b)
            elif seite==3 and o[0]>x+b: f=lambda u,v:(x+b,v,z+u*b)
            else: continue
            nx=3;ny=max(2,int(h/9))
            for a in range(nx):
                for e in range(ny):
                    if R.random()<.5: u0=-.74+a*.54;y0=3+e*(h-5)/ny;flaeche(c,K,[f(u0,y0),f(u0+.32,y0),f(u0+.32,y0+4.),f(u0,y0+4.)],LI,0,a=.95)
# ------------------------------------------------------------------ the stairs. s counts flights, four to a floor
HF=3.4;A_=1.35;O_=3.15;M_=(A_+O_)/2
EC=[(-1,-1),(1,-1),(1,1),(-1,1)]
def pfad(s,r=M_):
    k=int(math.floor(s));u=s-k;a,b=EC[k%4],EC[(k+1)%4];w=(O_-A_)/2/ M_ ;lu=min(1,max(0,(u-.22)/.56));y=(k+lu)*HF/4.;return ((a[0]+(b[0]-a[0])*u)*r,y,(a[1]+(b[1]-a[1])*u)*r)
def richtung(s): a,b=EC[int(math.floor(s))%4],EC[(int(math.floor(s))+1)%4];return ((b[0]-a[0])/2.,(b[1]-a[1])/2.)
WS,WSD,TR='#6E64B4','#4A4288','#C9A2B8'
def treppe(c,K,s0,s1,t=0,wer=None,oben=True,cl='#D9A9A0',licht=None):
    """flights s0..s1. wer: f(k) draws whoever is on flight k. oben: we look down"""
    y0,y1=s0*HF/4-.5,s1*HF/4+HF*2;o=K.o
    # the walls of the well
    for i in range(4):
        a,b=EC[i],EC[(i+1)%4];n=((a[0]+b[0])/2.,(a[1]+b[1])/2.);d=(.0,.26,.42,.18)[i];ys=np.arange(math.floor(y0/HF)*HF,y1+HF,HF)
        for y in (ys if oben else ys[::-1]): flaeche(c,K,[(a[0]*O_,y,a[1]*O_),(b[0]*O_,y,b[1]*O_),(b[0]*O_,y+HF,b[1]*O_),(a[0]*O_,y+HF,a[1]*O_)],mixc(WS,DUNK,d),2.2);p=lambda u,v:((a[0]+(b[0]-a[0])*u)*O_*.998,y+v,(a[1]+(b[1]-a[1])*u)*O_*.998);i%2==0 and flaeche(c,K,[p(.42,1.5),p(.58,1.5),p(.58,2.7),p(.42,2.7)],LI,2.4)
    R_=range(int(s0),int(s1)+1);R_=R_ if oben else R_[::-1]
    for k in R_:
        a,b=EC[k%4],EC[(k+1)%4];q=(O_-A_);ya,yb=k*HF/4,(k+1)*HF/4;e=((b[0]-a[0])/2.,(b[1]-a[1])/2.);sh=(0.,.14,.26,.10)[k%4]
        # landing at corner a, then the steps
        cx,cz=a[0]*M_,a[1]*M_;h_=q/2;top=mixc(cl,DUNK,sh);un=mixc('#8E6A9A',DUNK,sh+.1);L=[(cx-h_,ya,cz-h_),(cx+h_,ya,cz-h_),(cx+h_,ya,cz+h_),(cx-h_,ya,cz+h_)]
        P0=(a[0]*M_+e[0]*h_,a[1]*M_+e[1]*h_);P1=(b[0]*M_-e[0]*h_,b[1]*M_-e[1]*h_);nx,nz=(-e[1],e[0]);inn=1 if (nx*(-a[0]-b[0])+nz*(-a[1]-b[1]))>0 else -1;W=lambda P,y,v:(P[0]+nx*v*h_*inn,y,P[1]+nz*v*h_*inn)
        def stufen():
            n=7
            if oben:
                for i in range(n): u0,u1=i/n,(i+1)/n;Q0_=(lerp(P0[0],P1[0],u0),lerp(P0[1],P1[1],u0));Q1_=(lerp(P0[0],P1[0],u1),lerp(P0[1],P1[1],u1));y=lerp(ya,yb,u1);flaeche(c,K,[W(Q0_,lerp(ya,yb,u0),-1),W(Q0_,lerp(ya,yb,u0),1),W(Q0_,y,1),W(Q0_,y,-1)],mixc(top,DUNK,.34),1.6);flaeche(c,K,[W(Q0_,y,-1),W(Q0_,y,1),W(Q1_,y,1),W(Q1_,y,-1)],top,1.8)
            else: flaeche(c,K,[W(P0,ya-.16,-1),W(P0,ya-.16,1),W(P1,yb-.16,1),W(P1,yb-.16,-1)],un,3.);[flaeche(c,K,[W((lerp(P0[0],P1[0],u),lerp(P0[1],P1[1],u)),lerp(ya,yb,u)-.17,-1),W((lerp(P0[0],P1[0],u),lerp(P0[1],P1[1],u)),lerp(ya,yb,u)-.17,1),W((lerp(P0[0],P1[0],u+.05),lerp(P0[1],P1[1],u+.05)),lerp(ya,yb,u+.05)-.17,1),W((lerp(P0[0],P1[0],u+.05),lerp(P0[1],P1[1],u+.05)),lerp(ya,yb,u+.05)-.17,-1)],mixc(un,DUNK,.3),0) for u in np.linspace(.05,.9,7)]
        def ecke(): flaeche(c,K,[(x,y-(0 if oben else .16),z) for x,y,z in L],top if oben else un,2.6)
        def gel():                                               # the banister, on the inside
            for u in np.linspace(0,1,5): Q_=(lerp(P0[0],P1[0],u),lerp(P0[1],P1[1],u));y=lerp(ya,yb,u);strich(c,K,W(Q_,y,1),W(Q_,y+.95,1),.05,'#4A3A7A')
            strich(c,K,W(P0,ya+.95,1),W(P1,yb+.95,1),.19,TK);strich(c,K,W(P0,ya+.97,1),W(P1,yb+.97,1),.12,'#F0A85A')
        if oben: ecke();stufen();wer and wer(k,0);gel();wer and wer(k,1)
        else: gel();wer and wer(k,1);wer and wer(k,0);stufen();ecke()
if __name__=='__main__':
    R=[]
    def a(c): KZ(c,.8,400,560);strasse(c,400,0);abdruck(c,300,GY+130,1.);auto(c,900,GY+180,1.,platt=.8);rennt(c,0,GY+100,1.,3,1,-1);rennt(c,1200,GY+100,1.,6,3,-1)
    def b(c): himmel(c,0,.2,1100);K=Kam((5,1.6,-52),(0,150,0),520.);turm3(c,K)
    def d(c): c.clear(col('#1A1838'));K=Kam((.3,34*HF/4+3.,.2),(0,0,0),760.,.4);treppe(c,K,10,33,0)
    def e(c): c.clear(col('#FFE9B8'));K=Kam((-.4,1.2,.5),(0,40,0),700.,.4);treppe(c,K,2,40,0,oben=False)
    def f(c): himmel(c,0,.9,300);K=Kam((60,420,-120),(0,250,20),760.);stadt3(c,K);turm3(c,K)
    def g(c): himmel(c,0,1.,700,1.,(1500,200,90))
    import time
    for f_ in(a,b,d,e,f,g): t0=time.time();R.append(cv2.resize(np.ascontiguousarray(board(f_)),(640,360),interpolation=3));print(round(time.time()-t0,2))
    cv2.imwrite('/tmp/turm.jpg',np.vstack([np.hstack(R[:3]),np.hstack(R[3:])]),[1,92])
