"""pigeon.py: big as a bus, understands nothing. Looks to the left. Her feet are at (0,0). And the little one in the nest.
python3 pigeon.py -> /tmp/pigeon.jpg"""
from body import *
PB,PS,PL_,PN,PG,PV='#A9A4AE','#827D8C','#CFCAD0','#7C8791','#6E9A8A','#8E7196'       # body, its shadow, the light part, the neck, and what shines on it
LEG,LEGS='#C9796F','#A35C58'
D0=dict(hx=-150.,hy=-720.,tilt=0.,beak=0.,lid=0.,px=0.,py=0.,wing=0.,bob=0.,l1=(-60.,0.,0.),l2=(60.,0.,0.),lean=0.,tail=0.,cap=False,puff=0.,feather=True,seed=4)
WF=[(-60,-500),(60,-540),(210,-510),(350,-430),(470,-370),(560,-332,0),(430,-318),(280,-276),(130,-272),(0,-320),(-70,-410)]
WR=[(-40,-500),(-60,-640),(-20,-800),(80,-960),(210,-1060,0),(230,-960),(300,-900,0),(300,-800),(360,-730,0),(330,-620),(200,-470)]
def pcap(I,x,y,r=0.,s=1.):
    T=lambda L:[(x+((p[0]-700)*cos(r)-(p[1]-240)*sin(r))*s,y+((p[0]-700)*sin(r)+(p[1]-240)*cos(r))*s)+tuple(p[2:]) for p in L];cap(I,T([(626,274,0),(634,218),(652,206),(736,190),(752,198),(774,246,0),(758,250),(752,262,0),(734,254),(726,268,0),(708,260),(700,274,0),(682,266),(674,280,0),(656,272),(646,284,0)]),T)
def pfoot(I,x,y,a,near=True,curl=0.):
    c_=LEG if near else LEGS;r=math.radians(a)
    for p in([(0,-6),(-60,-14),(-132+30*curl,4+20*curl)],[(0,-6),(-46,6),(-96+20*curl,30+20*curl)],[(0,-6),(-20,10),(-34,40+10*curl)],[(0,-6),(40,-4),(82-10*curl,8+16*curl)]): Q=place(p,x,y,r);limb(I,Q,(30,24,15),c_,None);q=Q[-1];I.line(place([(0,0),(-18 if p[2][0]<0 else 16,8)],*q,r),7.,(.9,.1),'#3B3038')
def pigeon(c,q):
    q={**D0,**q};I=Pen(c,4.6,q['seed']);b=q['bob'];ln=q['lean'];W=lambda P:[(p[0]+ln*(-p[1]-200)/400,p[1]+b)+tuple(p[2:]) for p in P];pf=1+.10*q['puff'];hx,hy=q['hx'],q['hy']+b*.3
    def leg(L,near,hp):
        x,y,a=L;h=W([hp])[0];k=((h[0]+x)/2+34,(h[1]+y)/2+6);limb(I,[h,k,(x,y-16)],(58,34,28),LEG if near else LEGS,None);[I.line([(x+(k[0]-x)*(.22+.16*i)-9,y-16+(k[1]-y+16)*(.22+.16*i)),(x+(k[0]-x)*(.22+.16*i)+9,y-19+(k[1]-y+16)*(.22+.16*i))],3.,(.5,.2),LEGS if near else '#7E4442') for i in range(4)];pfoot(I,x,y-16,a,near)
    leg(q['l2'],False,(80,-240))
    t=q['tail'];tl=W([(420,-420),(620,-398+t*60),(730,-380+t*110,0),(742,-330+t*110,0),(620,-316+t*60),(420,-280)]);I.fill(tl,PS);I.line(tl);I.fill(W([(690,-388+t*100,0),(730,-380+t*110,0),(742,-330+t*110,0),(700,-326+t*100,0)]),'#4A4652');I.line(W([(520,-356+t*30),(690,-352+t*100)]),3.4,(.2,.6))
    bd=W([(-150*pf,-500),(-206*pf,-400),(-186*pf,-300),(-96,-216),(40,-186),(200,-204),(360,-262),(500,-300),(510,-400),(360,-470),(210,-540),(60,-572),(-70,-560)]);I.fill(bd,PB)
    I.clip(bd,lambda:(I.fill(W([(-240,-300,0),(-120,-250),(40,-236),(240,-262),(520,-330,0),(520,-120,0),(-240,-120,0)]),PS),I.fill(W([(-230,-470,0),(-150,-430),(-130,-340),(-180,-280),(-260,-280,0)]),PL_)));I.line(bd,closed=True)
    [I.line(W([(x,y),(x+14,y+12),(x+30,y+6)]),3.2,(.3,.2),PS) for x,y in((-120,-330),(-70,-280),(-140,-400),(-20,-250),(-96,-370),(30,-240))]
    leg(q['l1'],True,(-40,-236))
    # neck and head
    s0=W([(-70*pf,-470)])[0];md=((s0[0]+hx)/2+(24 if hx<s0[0] else -10)-30,(s0[1]+hy)/2+30);N_=[s0,md,(hx+14,hy+20)];limb(I,N_,(250*pf,190*pf,140),PN,(PS,-1),((.05,.9),(.05,.9)));a_,b_=tube(N_,(250*pf,190*pf,140));n=len(a_)
    def zig(i,m=5,h=26.):
        """feathers end in points, not in a straight cut"""
        i=min(n-1,max(0,i));A,B=a_[i],b_[i];j=max(0,i-4) if i>4 else i+4;d=(a_[j]+b_[j]-A-B)*(1 if i>4 else -1);d=d/(np.hypot(*d)+1e-6);o=[]
        for u in range(m): o+=[tuple(A+(B-A)*u/m),tuple(A+(B-A)*(u+.5)/m+d*h)]
        return o+[tuple(B)]
    base=zig(0,6,34.);I.fill([(*p,0) for p in base]+[(*b_[6],0),(*a_[6],0)],PN);i0,i1=int(n*.20),int(n*.62);z=zig(i0);y=zig(i1,5,-24.);I.fill([(*p,0) for p in z]+[(*p,0) for p in b_[i0:i1:4]]+[(*p,0) for p in y[::-1]]+[(*p,0) for p in a_[i0:i1:4][::-1]],PG);i2=int(n*.44);z=zig(i0,6)[:7];y=zig(i2,6)[:7];I.fill([(*p,0) for p in z]+[(*p,0) for p in y[::-1]]+[(*p,0) for p in a_[i0:i2:4][::-1]],PV);[I.line([(a_[int(n*f)][0]*(1-g)+b_[int(n*f)][0]*g,a_[int(n*f)][1]*(1-g)+b_[int(n*f)][1]*g+6),(a_[int(n*f)][0]*(1-g)+b_[int(n*f)][0]*g+16,a_[int(n*f)][1]*(1-g)+b_[int(n*f)][1]*g+14)],3.4,(.3,.2),'#4F6E66') for f,g in((.3,.3),(.36,.6),(.45,.35),(.5,.7),(.56,.45))]
    k=math.radians(q['tilt']);H=lambda P:place(P,hx,hy,k);op=q['beak']
    lo=H([(-58,20),(-104,30+30*op),(-146,34+58*op,0),(-100,46+38*op),(-50,50)]);
    if op>.05: m=H([(-56,6,0),(-140,18,0),(-140,36+52*op,0),(-50,46,0)]);I.fill(m,'#7E3A40')
    I.fill(lo,'#3E3A44');I.line(lo)
    if q['cap']: cx,cy=H([(-158,44)])[0][:2];pcap(I,cx+6,cy-10,k-.25,q.get('cs',.56))
    hd=H([(-70,-34),(-34,-82),(24,-92),(74,-60),(88,0),(66,56),(10,80),(-46,62),(-74,18)]);I.fill(hd,PN);I.clip(hd,lambda:I.fill(H([(10,-110,0),(44,-40),(30,30),(-20,90,0),(120,90,0),(120,-110,0)]),'#66707B'));I.line(hd[:7]+[hd[7],hd[8],hd[0]][:0],ends=(.6,.4));I.line([hd[6],hd[7],hd[8],hd[0]],ends=(.4,.6))
    up=H([(-60,-22),(-108,-20),(-152,2),(-168,26,0),(-140,24),(-100,20),(-56,18)]);I.fill(up,'#4A4652');I.line(up,closed=True);ce=H([(-58,-30),(-84,-44),(-108,-34),(-102,-16),(-70,-10)]);I.fill(ce,'#EDE6DA');I.line(ce,3.8,closed=True)
    ex,ey=(-10,-22);E=H([(ex+37*cos(t),ey+37*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)]);I.fill(E,'#E9E2D4');E2=H([(ex+29*cos(t),ey+29*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)]);I.fill(E2,'#E08A3C');I.line(E,4.,closed=True)
    pp=H([(ex+q['px'],ey+q['py'])])[0];l=q['lid']
    if l>=.95: I.fill(E,PN);I.line(E,3.,closed=True);I.line(H([(ex-34,ey+4),(ex,ey+16),(ex+34,ey+2)]),5.,(.5,.5))
    else:
        c.drawCircle(float(pp[0]),float(pp[1]),12,skia.Paint(AntiAlias=True,Color=col(INK)))
        if l>0: I.clip(E,lambda:(I.fill(H([(ex-50,ey-50,0),(ex+50,ey-50,0),(ex+50,ey-37+74*l+4,0),(ex-50,ey-37+74*l-4,0)]),PN),I.line(H([(ex-50,ey-37+74*l-4),(ex+50,ey-37+74*l+4)]),4.6,(1,1),wob=0)));I.line(E,4.,closed=True)
    # the wing
    w=q['wing'];wg=W(lp(WF,WR,w));I.fill(wg,PL_);I.clip(wg,lambda:(I.fill(W(lp([(60,-300,0),(200,-330),(420,-350),(600,-330,0),(600,-200,0),(60,-200,0)],[(140,-1000,0),(200,-800),(240,-600),(200,-440,0),(420,-440,0),(420,-1000,0)],w)),PS),[I.line(W(lp([(170+d,-520),(230+d,-420),(190+d,-280)],[(-30,-660+d),(120,-620+d),(320,-640+d)],w)),24.,(.8,.8),'#4A4652') for d in(0,96)]));I.line(wg,closed=True)
CH0=dict(cap=0.,capr=0.,h=1.,beak=0.,tilt=0.,lid=1.,ex=0.,seed=6)
def chick(c,q):
    """three days old and already hungry. Sits at (0,0)"""
    q={**CH0,**q};I=Pen(c,4.4,q['seed']);h=q['h'];sk,ss='#D9A79B','#B9837C';b=[(-70,-20),(-86,-66),(-62,-112),(0,-128),(62,-112),(86,-66),(70,-20),(0,0)];b=[(x*(2-h),y*h) for x,y in b];I.fill(b,sk);I.clip(b,lambda:I.fill([(30,-150,0),(50,-80),(20,-20),(-40,10,0),(120,10,0),(120,-150,0)],ss));I.line(b,closed=True);[I.line([(x,y*h),(x+dx,y*h-26)],3.,(.8,.1),'#D9B25E') for x,y,dx in((-50,-104,-10),(-20,-124,-6),(24,-124,8),(56,-104,12),(-78,-70,-20),(80,-70,18))]
    k=math.radians(q['tilt']);T=lambda P:place(P,0,-150*h,k);n=[(-22,-110*h),(-20,-140*h),(20,-140*h),(22,-110*h)];I.fill(n,sk)
    hd=T([(-62,0),(-56,-52),(0,-78),(56,-52),(62,0),(40,36),(0,44),(-40,36)]);I.fill(hd,sk);I.clip(hd,lambda:I.fill(T([(24,-90,0),(40,-20),(20,50,0),(90,50,0),(90,-90,0)]),ss));I.line(hd,closed=True)
    if q['cap']<.5: [I.line(T([(x,-66),(x+dx,-100)]),3.,(.8,.1),'#D9B25E') for x,dx in((-26,-10),(-6,-3),(14,6),(34,12))]
    for sg in(-1,1):
        E=T([(sg*34+20*cos(t),-18+19*sin(t)) for t in np.linspace(0,2*pi,14,endpoint=False)])
        if q['lid']>.5: I.fill(E,'#8E7480');I.line(E,3.,closed=True);I.line(T([(sg*34-15,-15),(sg*34,-8),(sg*34+15,-15)]),4.,(.4,.4))
        else: I.fill(E,'#F4F0E3');I.line(E,3.8,closed=True);p=T([(sg*34+q['ex'],-16)])[0];c.drawCircle(p[0],p[1],6.4,skia.Paint(AntiAlias=True,Color=col(INK)))
    o=q['beak'];lo=T([(-26,14),(-10,30+15*o),(8,30+15*o),(26,14)])
    if o>.05: I.fill(T([(-26,6,0),(26,6,0),(12,28+13*o,0),(-12,28+13*o,0)]),'#7E3A40')
    I.fill(lo,'#C99A52');I.line(lo);u=T([(-30,8),(-12,-10-6*o),(0,-14-8*o),(12,-10-6*o),(30,8),(0,22-8*o,0)]);I.fill(u,'#D9B25E');I.line(u,closed=True)
    if q['cap']>=.5: p=T([(4,-64+16*q['capr'])])[0];pcap(I,p[0],p[1]-14,k-.08+.5*q['capr'],.98)
if __name__=='__main__':
    S=skia.Surface(3000,2300);c=S.getCanvas();c.clear(0xFFD6E2E6)
    for i,q in enumerate((dict(),dict(hx=-260,hy=-560,tilt=-18,cap=True,l1=(-120,0,0),l2=(90,-20,-20)),dict(hx=-90,hy=-760,tilt=26,beak=.8,puff=1.),dict(hx=-300,hy=-220,tilt=-40,lean=-60,tail=-.7,cap=True))): c.save();c.translate(520+1050*(i%2)+0,1010+1130*(i//2));pigeon(c,q);c.restore()
    c.save();c.translate(2500,1000);c.scale(.9,.9);pigeon(c,dict(wing=1.,l1=(-60,-60,30),l2=(70,-80,40),hx=-190,hy=-700,lid=.4));c.restore()
    for i,q in enumerate((dict(),dict(beak=1.,tilt=-10),dict(cap=1,lid=0,ex=4),dict(cap=1,capr=1.,beak=.6))): c.save();c.translate(2280+360*(i%2),1560+420*(i//2));c.scale(1.5,1.5);chick(c,q);c.restore()
    cv2.imwrite('/tmp/pigeon.jpg',cv2.resize(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],None,fx=.52,fy=.52,interpolation=3),[1,88])
