"""ex2_set.py: Extra Time 2. A living room after lunch, and what sleeps in it. python3 ex2_set.py -> /tmp/ex2set.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/extra']
import epic as E, real as R
from epic import body,head,ball,rays,dash,IK,WHO,SK,P_,F,eg,ln,inside,shoe
from toon import *
import ex1b
from ex1b import runner,bars,shk,surf,done,dust,flame,stars,confetti
# ------------------------------------------------------------------ the room, as it is
WA,WA2,FLR,FLR2,WOOD='#E9D3B4','#DDBF9C','#C99F78','#BA8D66','#8C6A5E'
CHX=1010.;VX=1238.;CLX=640.;BKX=1720.       # his chair, the vase, the clock, the basket
def basket(c,x,y,hit=0.):
    G=R.R_(c);G.group([(blob([(-20,-96),(74,-84),(86,-40),(74,2),(-20,8),(-44,-44)]),'#D9B06A')],[(blob([(-30,-20,0),(90,-30,0),(90,30,0),(-30,30,0)]),'#B98A48')]) if 0 else None
    c.save();c.translate(x,y);b=blob([(-34,-100),(80+hit*8,-86),(92+hit*8,-44),(80+hit*8,0),(-34,8)]);G.group([(b,'#D9B06A')],[(blob([(-40,-34,0),(110,-34,0),(110,20,0),(-40,20,0)]),'#BE9350')]);[R.ln(c,[(-20+i*22,-98+i*2),(-20+i*22,6-i*1)],2.4,'#A87F42') for i in range(5)];[R.ln(c,[(-34,-78+i*24),(88,-72+i*20)],2.4,'#A87F42') for i in range(4)];G.group([(ell(-36,-46,24,56),'#6E4F33')],[]);R.eg(c,ell(-36,-46,24,56),7,'#D9B06A');R.eg(c,ell(-36,-46,28,60),2.6);c.restore()
def vase(c,x,y,a=0.,fl=True,s=1.):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=R.R_(c)
    if fl:
        for dx,dy,cl in((-16,-116,'#E58A8A'),(4,-132,'#F6CC5C'),(22,-112,'#E0584F')): R.ln(c,[(0,-56),(dx,dy)],4,'#7DA36A');[F(c,ell(dx+cos(k*1.257)*8,dy+sin(k*1.257)*8,7,7),cl) for k in range(5)];F(c,ell(dx,dy,5,5),'#FFF6E4')
    G.group([(blob([(-13,-68,0),(-9,-52),(-26,-28),(-20,-4),(-13,0,0),(13,0,0),(20,-4),(26,-28),(9,-52),(13,-68,0)]),'#6FA0C8')],[(blob([(6,-80,0),(4,-50),(14,-26),(4,10,0),(50,10,0),(50,-80,0)]),'#4E7FA8'),(tube([(-40,-30),(0,-25),(40,-30)],[4,4,4]),'#FFF6E4')]);c.restore()
def room(c):
    F(c,rrect(-400,-300,3000,1700,0),WA);[F(c,rrect(-400+i*120,-300,60,1050,0),mixc(WA,WA2,.35)) for i in range(26)];F(c,rrect(-400,620,3000,130,0),WA2);R.ln(c,[(-400,620),(2600,620)],3);F(c,rrect(-400,742,3000,900,0),FLR);R.ln(c,[(-400,742),(2600,742)],3.4)
    for i,y in enumerate((742,800,872,960,1070,1200)): R.ln(c,[(-400,y),(2600,y)],2.4,FLR2);[R.ln(c,[(-400+((j*430+i*170)%3000),y),(-400+((j*430+i*170)%3000),(800,872,960,1070,1200,1400)[i])],2.4,FLR2) for j in range(7)]
    # the window: rain
    R.bx(c,150,150,330,380,'#FFF6E4',3);R.bx(c,170,170,290,340,'#8FA9B4',1,2.6);F(c,poly([(170,510),(170,420),(240,380),(330,410),(460,360),(460,510)]),'#7D98A0');R.ln(c,[(315,170),(315,510)],6,'#FFF6E4');R.ln(c,[(170,330),(460,330)],6,'#FFF6E4');R.bx(c,130,530,370,20,'#E7CDAE',3)
    for sg in(-1,1): X=315+sg*200;F(c,blob([(X-44,110,0),(X+44,110,0),(X+34+sg*10,330),(X+40+sg*22,600,0),(X-40+sg*22,600,0),(X-30+sg*6,330)]),'#C96A5A');R.eg(c,blob([(X-44,110,0),(X+44,110,0),(X+34+sg*10,330),(X+40+sg*22,600,0),(X-40+sg*22,600,0),(X-30+sg*6,330)]),3);[R.ln(c,[(X-20+i*20,116),(X-14+i*20+sg*14,590)],2,'#A04E48') for i in range(3)]
    R.ln(c,[(80,112),(560,112)],9,WOOD)
    # pictures: a team, long ago
    R.bx(c,1130,200,250,180,WOOD,4);R.bx(c,1148,218,214,144,'#D9C9A8',1,2.4);F(c,rrect(1148,310,214,52,0),'#9DB08A');[(F(c,ell(1170+i*28,286,8,9),'#F2BE9A'),F(c,rrect(1161+i*28,295,18,26,4),'#C83A44' if i!=6 else '#5FA08E'),F(c,rrect(1163+i*28,320,14,16,2),'#FFF6E4')) for i in range(7)];F(c,ell(1256,344,8,8),'#FFFDF4')
    R.bx(c,1480,240,110,130,WOOD,4);R.bx(c,1494,254,82,102,'#F6E9CC',1,2.4);F(c,ell(1535,300,22,26),'#F2BE9A');F(c,blob([(1510,296),(1520,268),(1550,268),(1560,296)]),'#8C8A72')
    # the door on the right
    R.bx(c,1900,190,230,552,'#8FB3A0',2);R.bx(c,1924,220,182,220,'#7FA592',2,2.6);R.bx(c,1924,470,182,230,'#7FA592',2,2.6);F(c,ell(1920,470,9,9),'#F6CC5C')
    # rug, clock
    F(c,ell(1080,930,520,96),'#B85A50');R.eg(c,ell(1080,930,520,96),3.2);F(c,ell(1080,930,470,80),'#D9836A');F(c,ell(1080,930,420,66),'#B85A50');F(c,ell(1080,930,330,48),'#E8B48A')
    x=CLX;R.bx(c,x-62,250,124,520,'#9A6B4A',4);R.bx(c,x-74,232,148,30,'#7E5439',4);R.bx(c,x-72,742,144,34,'#7E5439',3);F(c,blob([(x-60,232,0),(x,176),(x+60,232,0)]),'#7E5439');R.eg(c,blob([(x-60,232,0),(x,176),(x+60,232,0)]),3);F(c,ell(x,326,48,48),'#FFF6E4');R.eg(c,ell(x,326,48,48),3.4);[R.ln(c,[polar((x,326),i*pi/6,38),polar((x,326),i*pi/6,43)],3) for i in range(12)];R.ln(c,[(x,326),(x-18,308)],4.6);R.ln(c,[(x,326),(x+4,292)],3.4);R.bx(c,x-36,400,72,320,'#4A3A3E',3)
    # the little table
    R.shd(c,VX,846,54);G=R.R_(c);[G.group([(tube([(VX+a*.7,700),(VX+a,842)],[5,4.5]),WOOD)]) for a in(-38,38)];G.group([(rrect(VX-56,688,112,16,5),'#A9785A')])
    # a lamp
    R.ln(c,[(860,470),(860,800)],8,WOOD);F(c,poly([(806,480),(914,480),(886,390),(834,390)]),'#F6D98A');R.eg(c,poly([(806,480),(914,480),(886,390),(834,390)]),3);R.bx(c,826,796,68,14,WOOD,5)
def pend(c,t):
    a=.30*sin(t*pi/12.);c.save();c.clipRect(skia.Rect.MakeXYWH(CLX-34,402,68,316));c.translate(CLX,392);c.rotate(a*57.3);R.ln(c,[(0,0),(0,250)],5,'#E8C25A');F(c,ell(0,262,24,24),'#F6D06A');R.eg(c,ell(0,262,24,24),3);F(c,ell(-7,255,7,7),'#FFF6E4');c.restore()
def rain(c,t,x0=170,y0=170,w=290,h=340):
    c.save();c.clipRect(skia.Rect.MakeXYWH(x0,y0,w,h));Q=random.Random(5);[R.ln(c,[(x0+q,y0+((r+t*26)%(h+80))-60),(x0+q-7,y0+((r+t*26)%(h+80))-26)],2.6,'#DCEBEC',.8) for q,r in[(Q.uniform(0,w),Q.uniform(0,h+80)) for _ in range(26)]];c.restore();R.ln(c,[(x0+w/2,y0),(x0+w/2,y0+h)],6,'#FFF6E4');R.ln(c,[(x0,y0+160),(x0+w,y0+160)],6,'#FFF6E4')
def chair(c,front=False):
    G=R.R_(c,4.);x=CHX;y=838
    if not front: R.shd(c,x,y+8,150);G.group([(blob([(x-112,y-60,0),(x-122,y-250),(x-60,y-292),(x+60,y-292),(x+122,y-250),(x+112,y-60,0)]),'#5F8F86')],[(blob([(x+40,y-320,0),(x+70,y-60,0),(x+160,y-60,0),(x+160,y-320,0)]),'#467068')]);G.group([(rrect(x-104,y-96,208,76,14),'#5F8F86')],[(rrect(x-110,y-46,220,40,0),'#467068')]);[F(c,ell(x-60+i*60,y-220,5,5),'#467068') for i in range(3)]
    else:
        for sg in(-1,1): G.group([(blob([(x+sg*90,y-20,0),(x+sg*88,y-130),(x+sg*116,y-152),(x+sg*146,y-130),(x+sg*142,y-20,0)]),'#6B9E94')],[(blob([(x+sg*90+20,y-60,0),(x+sg*90+80,y-60,0),(x+sg*90+80,y+10,0),(x+sg*90-60,y+10,0),(x+sg*90-60,y-30,0)]),'#467068',.6)]);G.group([(rrect(x+sg*114-12,y-22,24,22,4),WOOD)])
def paper(c,x,y,a,s=1.,op=1.):
    """yesterday's. nobody reads it, he wears it"""
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=R.R_(c,3.);G.group([(blob([(-60,-6,0),(0,-30*op,0),(60,-6,0),(66,50,0),(0,30-10*op,0),(-66,50,0)]),'#F4EEDF')],[(blob([(0,-40,0),(0,60,0),(90,70,0),(90,-40,0)]),'#D9D0BC')])
    for sg in(-1,1): [R.ln(c,[(sg*10,-14+i*10+(0 if i else 0)),(sg*54,2+i*10)],3 if i else 6,'#A79C8A') for i in range(5)]
    c.restore()
SOCK,SOCKD='#E0584F','#FFF6E4'
def sock(c,x,y,a=0.,s=1.,sq=1.):
    """two of somebody's, rolled"""
    c.save();c.translate(x,y);c.scale(s*sq,s/sq);c.rotate(a*57.3);G=R.R_(c,3.4);B=ell(0,0,19,17);G.group([(B,SOCK)],[(tube([(-30,-8),(0,-3),(30,-8)],[3.6]*3),SOCKD),(tube([(-30,8),(0,12),(30,8)],[3.4]*3),SOCKD),(ell(9,9,17,14),'#A83A3C',.35)]);G.group([(blob([(8,-14),(22,-20),(27,-10),(16,-5)]),'#FFF6E4')],lw=2.8);c.restore()
# ------------------------------------------------------------------ the same, seen from the inside of a head
DG=('#E0A23C','#9C5236','#FFE3A0','#5B2338')          # gold, its shadow, its belly, the dark of the scales
def npitch(c,cx=960.,hy=560.,t=0,lit=.5,curve=60.,W0=-500,W1=2420,seed=3,grass=('#2B7F78','#23696B','#0D3A46')):
    """night. every window is somebody holding his breath. lit 0..1"""
    S=SK['night'];F(c,rrect(W0,-700,W1-W0,2500,0),S[-1])
    for i in range(4,-1,-1): r=260+i*230;F(c,ell(cx,hy+40,r*1.9,r*1.05),S[i])
    Q=random.Random(9);[F(c,ell(Q.uniform(W0,W1),Q.uniform(-600,hy-160),q,q),'#FFF1D0',.8) for q in[Q.uniform(1.4,4.) for _ in range(90)]]
    yh=lambda x:hy+curve*((x-cx)/960.)**2;Q=random.Random(seed);x=W0;i=0
    while x<W1:
        w=Q.uniform(70,150);h=Q.uniform(60,170);y=yh(x+w/2);F(c,poly([(x,y+20),(x,y-h),(x+w*.5,y-h-w*.36),(x+w,y-h),(x+w,y+20)]),'#1E1238' if i%2 else '#291848')
        for j in range(int(w/20)):
            for k in range(int(h/24)): r=Q.random();r<lit and F(c,rrect(x+8+j*20,y-h+10+k*24,10,13,1),'#FFE9A6')
        x+=w-4;i+=1
    X=np.linspace(W0,W1,40);g=[(float(x),float(yh(x))) for x in X];P=poly(g+[(W1,1800),(W0,1800)]);F(c,P,grass[0]);c.save();c.clipPath(P,True);[F(c,poly([(cx+a*30,hy-20),(cx+(a+1)*30,hy-20),(cx+(a+1)*430,1500),(cx+a*430,1500)]),grass[1]) for a in range(-14,14,2)];F(c,blob([(W0,hy+330,0),(cx-300,hy+390),(cx+500,hy+350),(W1,hy+420,0),(W1,1800,0),(W0,1800,0)]),grass[2],.35);c.restore();ln(c,g,8,'#CFE6E0');return yh
def coil(c,P,R0,t,lw=7.):
    """some of him"""
    Q=spline(P,14.);n=len(Q);d=np.gradient(Q,axis=0);d/=np.hypot(*d.T)[:,None]+1e-9;nn=np.stack([d[:,1],-d[:,0]],1);rr=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(R0)),R0);G=P_(c,lw)
    for i in range(6,n-6,9): p=Q[i];r=rr[i];u=nn[i];a=d[i];tip=p+u*(r*1.42)-a*r*.35;G.group([(blob([(*(p+u*r*.8-a*r*.34),0),(*tip,0),(*(p+u*r*.8+a*r*.30),0)]),'#F4EEFA')],[(blob([(*(p+u*r*.8),0),(*tip,0),(*(p+u*r*.8+a*r*.4),0)]),'#A79BC4')],lw=lw*.7)
    k=max(1,n//16);S=[tuple(map(float,Q[i])) for i in range(0,n,k)]+[tuple(map(float,Q[-1]))];RR=[float(rr[i]) for i in range(0,n,k)]+[float(rr[-1])]
    try: T=tube(S,RR)
    except RuntimeError: T=tube([(x+.3,y+.2) for x,y in S],RR)
    G.group([(T,DG[0])],[(blob([tuple(map(float,Q[i]-nn[i]*rr[i]*.35)) for i in range(0,n,k)]+[tuple(map(float,Q[i]-nn[i]*rr[i]*1.6)) for i in range(0,n,k)[::-1]]),DG[1])])
    c.save();c.clipPath(T,True)
    for i in range(4,n-3,4):
        for j in(-.62,-.2,.22,.64): p=Q[i]+nn[i]*rr[i]*(j+(.2 if (i//4)%2 else 0));a=atan2(d[i][1],d[i][0]);r=rr[i]*.24;q=skia.Path();q.addArc(skia.Rect.MakeLTRB(float(p[0]-r),float(p[1]-r),float(p[0]+r),float(p[1]+r)),float(math.degrees(a)-80),160);c.drawPath(q,skia.Paint(AntiAlias=True,Color=col(DG[1],.75),Style=skia.Paint.kStroke_Style,StrokeWidth=4.5,StrokeCap=skia.Paint.kRound_Cap))
    c.restore()
def dhead(c,x,y,s,t,eye=0.,jaw=0.,br=0.,a=0.,look=0.,fire=0.,lw=8.,fl=1):
    """he has the same moustache. of course he has. looks to the left"""
    c.save();c.translate(x,y);c.scale(s*fl,s);c.rotate(a);G=P_(c,lw/s**.5);b=br*10;W_='#F4EEFA';WD='#B0A4CE'
    # mane, horns (somebody's walking stick, twice)
    for i,(u,v,l) in enumerate(((210,-150,190),(270,-80,230),(290,10,250),(270,100,220),(220,180,170))): k=14*sin(t*.12+i);G.group([(blob([(u-70,v-44,0),(u+l*.6,v-50+k),(u+l+40,v-20+2*k,0),(u+l*.5,v+30+k),(u-60,v+50,0)]),W_)],[(blob([(u-60,v+20,0),(u+l*.6,v+6+k),(u+l+40,v-20+2*k,0),(u+l*.5,v+60+k),(u-60,v+80,0)]),WD)])
    for dx in(60,0): G.group([(tube([(120+dx,-150),(170+dx,-250),(250+dx,-290),(300+dx,-250),(280+dx,-210)],[26,22,18,15,11]),'#A9693E')],[(tube([(134+dx,-150),(184+dx,-240),(256+dx,-274),(300+dx,-240)],[13,11,9,7]),'#6E3E2A')])
    # the lower jaw, its row of teeth
    c.save();c.translate(150,70);c.rotate(-jaw*26);c.translate(-150,-70);G.group([(blob([(150,40),(40,86),(-150,96+b*.4),(-290,92),(-330,120),(-280,156),(-120,176),(80,170),(180,120)]),DG[0])],[(blob([(200,90,0),(0,130),(-300,122),(-340,140,0),(-300,220,0),(200,220,0)]),DG[2]),(blob([(200,130,0),(0,160),(-300,146),(-300,220,0),(200,220,0)]),DG[1],.6)]);jaw>.05 and [G.group([(blob([(-270+i*52,104,0),(-250+i*52,54-8*(i%2),0),(-232+i*52,104,0)]),'#FFFDF4')],lw=lw/s**.5*.7) for i in range(7)];G.group([(blob([(-200,166,0),(-170,250+10*sin(t*.12)),(-120,300+16*sin(t*.12),0),(-110,220),(-90,170,0)]),W_)],[(blob([(-150,170,0),(-140,240),(-120,300,0),(-80,240,0),(-80,170,0)]),WD)]);c.restore()
    if jaw>.05: J_=lambda u,v:add((150,70),rot((u-150,v-70),-jaw*26/57.3));p=poly([(170,20),(-300,50),J_(-300,112),J_(-120,120),J_(40,100),(170,80)]);F(c,p,'#6B1030');eg(c,p,lw/s**.5*.6);F(c,blob([J_(60,96),J_(-40,70),J_(-170,84),J_(-210,116),J_(-60,124)]),'#D8505E')
    # the rest of the face
    G.group([(blob([(220,-140),(100,-190),(-20,-160),(-90,-96),(-220,-90-b),(-330,-60-b),(-372,4-b*.6),(-340,60),(-200,78),(-40,84),(120,96),(230,110),(290,0)]),DG[0])],[(blob([(320,20,0),(120,30),(0,60),(-200,50),(-400,40,0),(-400,140,0),(320,160,0)]),DG[1]),(blob([(60,-176),(-10,-150),(-90,-90),(-210,-80-b),(-150,-60),(-60,-80),(40,-140)]),DG[2],.8)]);[G.group([(blob([(-250+i*62,72,0),(-230+i*62,118+10*(i%2),0),(-208+i*62,74,0)]),'#FFFDF4')],lw=lw/s**.5*.7) for i in range(6)] if jaw>.05 else [G.group([(blob([(-262,60,0),(-246,112,0),(-226,64,0)]),'#FFFDF4')],lw=lw/s**.5*.7),G.group([(blob([(-120,74,0),(-104,118,0),(-86,76,0)]),'#FFFDF4')],lw=lw/s**.5*.7)]
    F(c,blob([(-346,-20-b*.8,0),(-322,-44-b),(-296,-24-b*.8),(-318,-12-b*.6)]),IK)
    # the eye
    ex,ey=40,-60;E_=blob([(ex-70,ey+14,0),(ex-20,ey-34),(ex+50,ey-30),(ex+84,ey+6,0),(ex+30,ey+34),(ex-30,ey+30)])
    if eye>.03:
        fire and [F(c,ell(ex+4,ey,q*fire,q*.8*fire),'#FFF1A0',.18) for q in(150,110)]
        F(c,E_,'#FFF1A0');c.save();c.clipPath(E_,True);F(c,ell(ex+4+look*26,ey,34,38),'#5FB6D8');F(c,ell(ex+4+look*26,ey,9,34),IK);F(c,ell(ex-8+look*26,ey-14,8,8),'#FFFFFF');F(c,blob([(ex-90,ey-60,0),(ex+110,ey-70,0),(ex+110,ey-36+64*(1-eye)),(ex,ey-46+72*(1-eye)),(ex-90,ey-26+50*(1-eye))]),DG[1]);c.restore();eg(c,E_,lw/s**.5)
    else: ln(c,[(ex-70,ey+10),(ex-20,ey+28),(ex+40,ey+24),(ex+80,ey+2)],lw/s**.5*1.4)
    G.group([(blob([(ex-84,ey-28,0),(ex-10,ey-76),(ex+90,ey-84),(ex+150,ey-120+6*sin(t*.12),0),(ex+110,ey-50),(ex+20,ey-40)]),W_)],[(blob([(ex-60,ey-30,0),(ex+20,ey-52),(ex+110,ey-60),(ex+110,ey-30,0),(ex,ey-20,0)]),WD)])
    # the moustache: two long ones. they've got a wind of their own
    for sg,(x0,y0) in enumerate(((-300,30),(-250,44))):
        w=lambda k:18*sin(t*.12+k+sg*1.4)+b*2.2;P=[(x0,y0),(x0-70,y0+40+w(0)),(x0-130+sg*200,y0+130+w(1)),(x0-60+sg*260,y0+230+w(2)),(x0-120+sg*330,y0+330+1.5*w(3))];G.group([(tube(P,[30,30,24,15,4]),W_)],[(tube([(p[0]+8,p[1]+12) for p in P],[14,14,11,7,2]),WD)])
    c.restore()
if __name__=='__main__':
    L=[]
    def sr(k,cx,cy,f): S,c=surf(f,k,cx,cy);L.append(done(S))
    def a(c): room(c);rain(c,3);pend(c,3);chair(c);R.opa(c,dict(at=(CHX,846),sit=1.,yaw=.1,fl=(14.,0.,0.),fr=(38.,0.,0.),hl=(-4.,-108.),hr=(26.,-108.),cap=0,lid=1.),0);chair(c,True);paper(c,CHX+2,622,0);vase(c,VX,688);basket(c,BKX,908);R.nino(c,dict(at=(240,905)));R.bo(c,dict(at=(1600,905),face=-1,hl=(-44.,-58.),hr=(44.,-58.),bl=-1,br=1));sock(c,300,890);R.cat(c,1420,890)
    sr(1.,960,560,a);sr(1.9,1080,720,a)
    def b(c): npitch(c,lit=.5);coil(c,[(300,560),(520,360),(860,330),(1100,470),(1420,420),(1800,300),(2300,420)],[60,110,130,140,150,150,150],0);dhead(c,1330,700,1.05,0,eye=0.);body(c,'nino',runner(0,300,760,.55),0,6.)
    sr(1.,960,540,b);sr(1.,960,540,lambda c:(F(c,rrect(-200,-200,2400,1500,0),'#1B0F36'),dhead(c,1150,560,1.7,4,eye=1.,jaw=.9,look=-.6,fire=1.)))
    cv2.imwrite('/tmp/ex2set.jpg',np.vstack([np.hstack([cv2.resize(q,(1150,647),interpolation=cv2.INTER_AREA) for q in L[i:i+2]]) for i in(0,2)]),[1,92])
