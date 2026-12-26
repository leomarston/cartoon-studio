"""saal.py: a hall with too much dust in it, from midnight till six. python3 saal.py -> /tmp/saal.jpg
One long wall: x=300 the pedestal, 1250 the clock, 2150 a small table with a cloth, 2750 the door"""
from eisen import *
GY=880.;W1,W1D,W2='#5B4C93','#483B7A','#6D5CA8';HO,HOD='#7B4B62','#57345A';TEP,TEPD='#B23A50','#7E2444'
def KZ(c,z,x,y,a=0.): c.translate(960,540);a and c.rotate(math.degrees(a));c.scale(z,z);c.translate(-x,-y)
PX,UX,TX,DX=300.,1250.,2150.,2790.;BI=[620.,1590.,2440.];FX=[930.,1880.,-60.]
def fenster_(c,x,t,ab=0.):
    """ab: 0 the moon .. 1 the sun's nearly there"""
    G=Pic(c,4.8);F=blob([(x-110,600,0),(x-110,230,0),(x-96,140),(x,70),(x+96,140),(x+110,230,0),(x+110,600,0)]);F2=blob([(x-88,580,0),(x-88,232,0),(x-76,156),(x,96),(x+76,156),(x+88,232,0),(x+88,580,0)]);G.group([(F,'#8C7BC4')],[(R4(x-140,60,60,560),'#6A5AA2')],lw=4.8);sk=[mixc(a,b,ab) for a,b in(('#24357E','#6F86D8'),('#3A56B0','#F0A0A8'),('#5D7FD6','#FFD79A'))];G.group([(F2,sk[0])],[(R4(x-100,280,200,140),sk[1]),(R4(x-100,420,200,200),sk[2])]+([(ell(x+26,200,44,44),mixc('#F6F2DA','#DCE6FF',ab),1-ab*.7)] if ab<.95 else [])+[(poly([(x-100,600),(x-100,520),(x-40,480),(x+20,520),(x+100,470),(x+100,600)]),mixc('#2A3678','#8A6AA8',ab))],lw=3.4);[G.line(P,5.,TK,(1,1),sm=False) for P in([(x,98),(x,580)],[(x-88,250),(x+88,250)],[(x-88,415),(x+88,415)])]
    for sg in(-1,1): G.group([(blob([(x+sg*96,50,0),(x+sg*190,50,0),(x+sg*182,300),(x+sg*196,640,0),(x+sg*128,640,0),(x+sg*146,420),(x+sg*106,240)]),TEP)],[(blob([(x+sg*150,50,0),(x+sg*200,50,0),(x+sg*200,650,0),(x+sg*158,650,0),(x+sg*166,400)]),TEPD),(R4(x+sg*150-70,404,140,14),GO)],lw=4.6)
    G.group([(tube([(x-210,46),(x+210,46)],[9,9],False),GO)],[(tube([(x-210,51),(x+210,51)],[5,5],False),GOD)],lw=4.)
def strahl(c,x,ab=0.,a=.26): G=Pic(c);cl=mixc('#BFD6FF','#FFD9A0',ab);G.fill(poly([(x-88,150),(x+88,150),(x-150,GY+110),(x-470,GY+110)]),cl,a*.62);G.fill(poly([(x-88,250),(x+88,250),(x-200,GY+60),(x-440,GY+60)]),cl,a*.35)
def bild_(c,x,y=330.,i=0,t=0,px=0.,py=0.,staub_=1.,s=1.,br_=0.,mu=None,lid=.25):
    """somebody from the family. px: where he's looking"""
    G=Pic(c,4.6);w,h=118*s,150*s;G.group([(R4(x-w,y-h,2*w,2*h),GO)],[(R4(x-w,y-h,40*s,2*h),GOD),(R4(x-w,y+h-22*s,2*w,22*s),GOD)],lw=4.8);cl=('#3F6A6E','#6E4A5E','#5A6238')[i%3];I=R4(x-w+24*s,y-h+24*s,2*w-48*s,2*h-48*s);G.group([(I,cl)],[(R4(x-w,y-h,60*s,2*h),mixc(cl,DU,.35))],lw=3.6)
    def in_():
        c.save();c.translate(x,y+22*s);c.scale(1.02*s,1.02*s);G_=Pn(c,4.,None);fa=((('#C9A25A','#8E6432')),(('#8FA0B8','#55648C')),(('#B87E6A','#7E4A48')))[i%3];G_.group([(blob([(-110,140,0),(-92,70),(-40,52),(40,52),(92,70),(110,140,0)]),fa[0])],[(blob([(-140,140,0),(-120,40,0),(-20,40,0),(-30,140,0)]),fa[1])]);helm(G_,{**R0,**dict(hd=(0.,0.),ya=(-.2,.3,-.1)[i%3],px=px,py=py,pu=.45,lid=(lid,lid),mu=(.6,-.4,1.)[i%3] if mu is None else mu,br_=br_,an=(.1,.5,0.)[i%3],sw=((-30.,-90.),(-80.,-90.),(-106.,-40.),(-110.,10.)))},t*0);c.restore()
    G.clip(I,in_)
    if staub_>0:                                                 # nobody's been here for a while
        G.fill(R4(x-w,y-h,2*w,2*h),'#8C82B8',.30*staub_);L=[(x+w,y-h),(x+w-90*s,y-h),(x+w,y-h+90*s)];[G.line([L[0],add(L[0],((-70*s*cos(k*.5),70*s*sin(k*.5))))],2.,'#E6E2F6',(1,.4),.7*staub_) for k in(0,1,2,3)];[G.line([add(L[0],(-u*cos(k*.5)*s,u*sin(k*.5)*s)) for k in range(4)],1.8,'#E6E2F6',(1,1),.7*staub_) for u in(26,48,66)]
def uhr(c,x=UX,t=0,std=12.,schlag=0.):
    """std: what time it is. no numbers, only two hands"""
    G=Pic(c,4.8);c.save();c.translate(x,GY);c.rotate(1.6*schlag*sin(t*2.6));c.translate(-x,-GY);G.group([(R4(x-92,GY-60,184,60),HO)],[(R4(x-92,GY-60,50,60),HOD)]);G.group([(R4(x-70,GY-420,140,362),HO)],[(R4(x-70,GY-420,34,362),HOD)]);G.group([(R4(x-44,GY-390,88,300),DU)],lw=3.6);w=.22*sin(t*pi/12.);e=polar((x,GY-392),pi/2+w,215);G.line([(x,GY-392),e],5.,GO,(1,1),sm=False);G.group([(ell(*e,26,26),GO)],[(ell(e[0]-8,e[1]+7,22,20),GOD)],lw=3.6)
    G.group([(blob([(x-104,GY-418,0),(x-104,GY-600,0),(x-90,GY-650),(x,GY-690),(x+90,GY-650),(x+104,GY-600,0),(x+104,GY-418,0)]),HO)],[(R4(x-110,GY-700,52,300),HOD)]);m=(x,GY-535);G.group([(ell(*m,82,82),GO)],lw=4.4);G.group([(ell(*m,68,68),'#F6EFD8')],[(ell(m[0]-14,m[1]+12,66,62),'#D9CDB4',.6)],lw=3.4);[G.line([polar(m,k*pi/6,58),polar(m,k*pi/6,50 if k%3 else 44)],4. if k%3 else 6.5,TK,(1,1),sm=False) for k in range(12)];h=(std%12)/12.*2*pi-pi/2;mi=(std%1.)*2*pi-pi/2;G.line([polar(m,h+pi,8),polar(m,h,34)],9.,TK,(1,.5),sm=False);G.line([polar(m,mi+pi,10),polar(m,mi,54)],6.,TK,(1,.4),sm=False);G.fill(ell(*m,7,7),TK);c.restore()
def podest(c,x=PX,schild=1):
    G=Pic(c,4.8);G.group([(poly([(x-150,GY+10),(x-130,GY-62),(x+130,GY-62),(x+150,GY+10)]),'#A79BD0')],[(poly([(x-160,GY+20),(x-140,GY-70),(x-60,GY-70),(x-66,GY+20)]),'#7A6DAE')]);G.group([(R4(x-146,GY-84,292,26),'#C9BEEA')],[(R4(x-146,GY-84,90,26),'#978ACA')]);schild and G.group([(rrect(x-52,GY-44,104,30,4),GO)],[(R4(x-52,GY-24,104,14),GOD)],lw=3.4)
PH=84.                                                           # how high he stands
def tisch(c,x=TX,licht=0.,t=0,li=LI1,kerze=1.):
    G=Pic(c,4.8);G.fill(blob([(x-150,GY+6,0),(x-120,GY-150,0),(x+120,GY-150,0),(x+150,GY+6,0)]),DU,.0);[G.group([(tube([(x+u,GY-210),(x+u*1.05,GY)],[9,7],False),HOD)],lw=4.) for u in(-120,120)];G.fill(R4(x-116,GY-200,232,200),DU,.55)
    if licht: G.fill(ell(x,GY-26,150,60),li,.25*licht);G.group([(rrect(x-60,GY-66,120,64,10),AND)],lw=4.);G.fill(ell(x,GY-46,8,8),li,licht)
    G.group([(blob([(x-176,GY-226,0),(x+176,GY-226,0),(x+184,GY-120),(x+150,GY-92,0),(x+110,GY-118),(x+60,GY-88,0),(x,GY-116),(x-60,GY-88,0),(x-110,GY-118),(x-150,GY-92,0),(x-184,GY-120)]),'#E4DCF2')],[(blob([(x-200,GY-230,0),(x-90,GY-230,0),(x-104,GY-80,0),(x-200,GY-80,0)]),'#A79CCE'),(R4(x-190,GY-230,380,14),'#FFFFFF')]);G.group([(blob([(x+40,GY-226,0),(x+30,GY-270),(x+54,GY-306,0),(x+96,GY-306,0),(x+120,GY-270),(x+110,GY-226,0)]),BL)],[(blob([(x+20,GY-220,0),(x+20,GY-310,0),(x+58,GY-310,0),(x+52,GY-220,0)]),BLD)],lw=4.4);[(G.line([(x+75,GY-300),(x+75+u*.7,GY-350),(x+75+u,GY-376+abs(u)*.3)],6.,'#5F9A6E',(1,.6)),G.group([(ell(x+75+u,GY-384+abs(u)*.3,15,13),cl)],[(ell(x+71+u,GY-380+abs(u)*.3,12,10),mixc(cl,DU,.3))],lw=3.2)) for u,cl in((-44,'#F2788E'),(4,'#F6C94A'),(48,'#F2788E'))]
def leuchter(c,x,y,t=0,h=(1.,1.,1.),an=1.,rand=MO):
    """three candles. h: how long they still are"""
    G=Pn(c,4.6,None);G.group([(tube([(x,y),(x,y-250)],[9,7],False),GO)],[(tube([(x-5,y),(x-4,y-250)],[4,3],False),GOD)],lw=4.);G.group([(blob([(x-54,y,0),(x-24,y-22),(x+24,y-22),(x+54,y,0)]),GO)],[(R4(x-60,y-30,40,40),GOD)],lw=4.);G.group([(tube([(x-92,y-262),(x-60,y-228),(x,y-236),(x+60,y-228),(x+92,y-262)],[7]*5),GO)],lw=4.)
    for i,u in enumerate((-92,0,92)): b=y-268-(0 if u else 4);l=86*h[i];G.group([(R4(x+u-20,b,40,11),GO)],lw=3.6);l>4 and G.group([(R4(x+u-12,b-l,24,l),'#FBF3DC')],[(R4(x+u-12,b-l,8,l),'#D6C6A8')],lw=3.6);an and flamme(c,x+u,b-l,t+i*5)
def flamme(c,x,y,t=0,s=1.): G=Pic(c);f=1+.08*sin(t*1.1);G.fill(ell(x,y-26*s,64*s*f,64*s*f),'#FFD98A',.16);w=4*sin(t*.7);G.fill(blob([(x+w,y-54*s*f,0),(x+13*s,y-22*s),(x,y-4*s),(x-13*s,y-22*s)]),'#FF9E3D');G.fill(blob([(x+w*.5,y-36*s*f,0),(x+7*s,y-17*s),(x,y-6*s),(x-7*s,y-17*s)]),'#FFF1B0')
def tuer(c,x=DX,auf=0.,licht=1.):
    G=Pic(c,4.8);G.group([(R4(x-150,240,300,GY-240),HOD)]);G.fill(R4(x-124,264,248,GY-264),'#FFE2A6' if licht else DU);w=248*(1-.86*auf);G.group([(poly([(x-124,264),(x-124+w,264+34*auf),(x-124+w,GY-26*auf),(x-124,GY)]),HO)],[(poly([(x-124,264),(x-90,264),(x-90,GY),(x-124,GY)]),mixc(HO,DU,.3))]);auf<.5 and G.group([(ell(x-124+w-30,570,12,12),GO)],lw=3.6)
    if auf and licht: G.fill(poly([(x-124+w,GY),(x+124,GY),(x-200,GY+260),(x-900,GY+260)]),'#FFE2A6',.4*auf)
def saal(c,X=0.,t=0,ab=0.,std=12.,schlag=0.,blick=None,blank=0.,dock=0.,auf=0.,li=LI1,podest_=1,uhr_=1,dunkel=0.,strahlen=1,tisch_=1):
    """the camera is already set. blick(x): where the ones in the frames look. blank: how much of the dust is gone, a number or f(i)"""
    G=Pic(c,4.8);m=lambda cl:mixc(cl,'#E0A08A',.22*ab);G.fill(R4(-1400,-500,5200,1500),m(W1));[G.fill(R4(-1400+i*130,-500,65,1200),m(W1D),.55) for i in range(40)];G.fill(R4(-1400,-40,5200,20),m('#8C7BC4'));G.group([(R4(-1400,640,5200,GY-640),m(HO))],[(R4(-1400,640,5200,16),m('#A06A80'))]+[(R4(-1400+i*190+18,676,154,GY-700),m(HOD)) for i in range(28)]+[(R4(-1400+i*190+18,676,154,8),DU,.35) for i in range(28)],lw=4.6)
    G.fill(R4(-1400,GY,5200,700),m('#4B3F7E'))
    for j in range(5):
        y0=GY+10+j*j*9+j*22;y1=GY+10+(j+1)**2*9+(j+1)*22
        for i in range(-10,26): (i+j)%2 and G.fill(poly([(i*170-(y0-GY)*.6,y0),(i*170+170-(y0-GY)*.6,y0),(i*170+170-(y1-GY)*.6,y1),(i*170-(y1-GY)*.6,y1)]),m('#5E5096'))
    G.fill(R4(-1400,GY,5200,10),m('#9484CC'));G.fill(R4(-1400,GY+26,5200,120),m(TEP));G.fill(R4(-1400,GY+34,5200,6),GO,.8);G.fill(R4(-1400,GY+130,5200,6),GO,.8);G.fill(R4(-1400,GY+116,5200,30),m(TEPD),.4)
    for x in FX: fenster_(c,x,t,ab)
    for i,x in enumerate(BI): b=blick(x) if blick else 0.;k=blank(i) if callable(blank) else blank;bild_(c,x,330.,i,t,px=b,staub_=1-k)
    uhr_ and uhr(c,UX,t,std,schlag);tuer(c,DX,auf);tisch_ and tisch(c,TX,dock,t,li);podest_ and podest(c)
    if strahlen: [strahl(c,x,ab) for x in FX]
    # what's in the air
    if t is not None and blank!=1.:
        for i in range(26): R=random.Random(i);x=R.uniform(-300,2900)+30*sin(t*.02+i);y=100+(R.uniform(0,760)+t*R.uniform(.2,.6))%760;G.fill(ell(x,y,2.4,2.4),'#E6E2FF',.5)
MF=('#DB7F3E','#9A4E2C','#F0A868','#FFF3E0','#D9B898')
def mieze(c,x,y,s=1.,t=0,lid=.55,px=0.,py=0.,a=0.,mu='zu',pu=.4,ti=0.,rand=MO,fl=1,ohr=0.,sq=1.,auf=0.):
    """she lives here. she's got no opinion. auf: she's standing up in fright"""
    G=Pn(c,4.6,rand,(4.*fl,3.));cl,cd,cc,wb,wd=MF;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*fl,s*sq);w=6*sin(t*.12)
    L=[(-74,-26),(-112,-10+w*.4),(-128,24+w),(-112,46+w)] if not auf else [(-70,-60),(-104,-110),(-90,-170),(-110,-200)];Q_=spline(L,6.);G.group([(tube(Q_,[15,15,14,10] if not auf else [18,24,24,12],False),cl)],[(tube(Q_+np.array([-4.,6.]),[9,9,8,5],False),cd)]+[(tube([add(tuple(Q_[i]),(-18,0)),add(tuple(Q_[i]),(18,4))],[4,4],False),cd) for i in range(5,len(Q_)-3,8)])
    up=auf*34;[G.group([(tube([(u,-20-up),(u,-6)],[12,11],False),wb)],lw=4.) for u in(-52,-26,26,50) if auf];G.group([(blob([(-86,-2-up,0),(-92,-34-up),(-66,-72-up-16*auf),(-10,-86-up-26*auf),(44,-76-up),(74,-40-up),(76,-2-up,0),(0,2-up)]),cl)],[(blob([(-110,-100-up,0),(-52,-100-up,0),(-60,-36-up),(-30,10-up,0),(-110,10-up,0)]),cd)]+[(tube([(u,-96-up-26*auf),(u+5,-62-up)],[5,3]),cd) for u in(-44,-18,8)]+[(blob([(34,8-up,0),(38,-24-up),(60,-34-up),(84,-20-up),(84,8-up,0)]),wb)]);not auf and G.group([(blob([(30,0,0),(32,-13),(50,-16),(66,-12),(68,0,0)]),wb)],lw=4.)
    kopf(G,{**Q0,**dict(hd=(56.,-86.-up*1.2),ti=ti,ya=.3,hs=.82,lid=(lid,lid),px=px,py=py,pu=pu,mu=mu,ohr=ohr,an=.05,braue='#FFE3C0',fell=MF,auge=('#8FE0A0','#4FB08A'),un=.1)},t);c.restore()
if __name__=='__main__':
    R=[]
    def a(c): KZ(c,.62,1400,520);saal(c,0,10,0.,12.,dock=1.);c.save();c.translate(PX,GY-PH);ritter(c,{},5);c.restore();sauger(c,1750,GY+60,5,1.);mieze(c,1750,GY+6,1.,3);leuchter(c,60,GY,4)
    def b(c): KZ(c,1.3,520,560);saal(c,0,20,0.,12.2);c.save();c.translate(PX,GY-PH);c.scale(1.05,1.05);ritter(c,dict(lid=(1.,1.)),5);c.restore()
    def d(c): KZ(c,1.,2100,520);saal(c,0,20,1.,5.9,blank=1.,dock=1.,auf=1.);mieze(c,1850,GY+60,1.1,3,auf=1.,pu=1.,lid=0.,mu='o')
    def e(c): KZ(c,2.2,1250,420);saal(c,0,20,0.,12.);
    for f in(a,b,d,e): R.append(cv2.resize(np.ascontiguousarray(board(f)),(960,540),interpolation=3))
    cv2.imwrite('/tmp/saal.jpg',np.vstack([np.hstack(R[:2]),np.hstack(R[2:])]),[1,92])
