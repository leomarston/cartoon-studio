"""bubble.py: almost nothing. python3 bubble.py -> /tmp/bubble.jpg"""
from act import *
from small import BR0,small,WET
RB=('#EDA9C8','#93D6E0','#F0DE94','#B9A6E2')
def bub(c,x,y,r,t=0.,w=.05,sq=1.,seed=3,a=1.,back=False):
    """w: how much it trembles. sq: pressed flat (>1 wide)"""
    I=Pen(c,3.4 if r>40 else 2.8,seed);sh=lambda k=1.,dx=0.,dy=0.,n=26:[(x+dx+r*k*sq*(1+w*sin(2*b+t*.33+seed)+w*.5*sin(3*b-t*.21))*cos(b),y+dy+r*k/sq*(1+w*sin(2*b+t*.33+seed+1.)+w*.5*sin(3*b-t*.21))*sin(b)) for b in np.linspace(0,2*pi,n,endpoint=False)];E=sh();I.fill(E,'#EAF6F8',a=.16*a)
    def cres(c_,g,off,k,al):
        """a sickle: the circle minus a smaller one that has slipped"""
        p=path(spl(E,True));q=path(spl(sh(k,off*r*cos(g),off*r*sin(g)),True));z=skia.Op(p,q,skia.kDifference_PathOp);c.drawPath(z,skia.Paint(AntiAlias=True,Color=col(c_,al*a)))
    d=.25*sin(t*.07+seed);cres(RB[0],-2.2+d,.16,.93,.62);cres(RB[1],.9+d,.14,.92,.60);cres(RB[2],2.5+d,.09,.955,.62);cres(RB[3],-.5+d,.07,.965,.55)
    h=lambda P,k=1.:[(x+p[0]*r*sq*k,y+p[1]*r/sq*k)+tuple(p[2:]) for p in P]
    I.fill(h([(-.66,-.34,0),(-.50,-.58),(-.42,-.66,0),(-.28,-.50,0),(-.42,-.36),(-.50,-.22,0)]),'#FFFFFF',a=.92*a);r>30 and I.fill(h([(-.36,-.70,0),(-.20,-.76,0),(-.12,-.58,0),(-.24,-.54,0)]),'#FFFFFF',a=.92*a);I.fill(h([(.50,.54,0),(.62,.42),(.68,.44,0),(.56,.60,0)]),'#FFFFFF',a=.8*a)
    q=sh(1.,n=40);[I.line(q[i0:i1],None,(.15,.15),'#4F7387',a=.85*a) for i0,i1 in((1,13),(14,23),(25,39))]
def pop(c,x,y,r,t,seed=1):
    """three pictures of a ring that isn't one any more, then drops"""
    if t<0: return
    R=random.Random(seed);I=Pen(c,3.4,seed)
    if t<3:
        for i in range(7): b=i*.9+R.uniform(0,.4);rr=r*(1.02+.16*t);I.line([(x+rr*cos(b+z),y+rr*sin(b+z)) for z in np.linspace(0,.42-.10*t,5)],4.,(.1,.1),'#4F7387')
    for i in range(10):
        b=i*.63+R.uniform(-.2,.2);v=R.uniform(6,13)*r/70;dx,dy=cos(b)*(r*.9+v*t),sin(b)*(r*.9+v*t)+.55*t*t
        if t<12: s=R.uniform(3.5,7.5)*(1-t/14.);I.fill([(x+dx-s,y+dy),(x+dx,y+dy-s*1.3),(x+dx+s,y+dy),(x+dx,y+dy+s)],('#C5E6EC','#EDC4D8','#FFFFFF')[i%3]);t<8 and I.line([(x+dx-s,y+dy),(x+dx,y+dy-s*1.3),(x+dx+s,y+dy),(x+dx,y+dy+s)],2.4,closed=True,c_='#4F7387')
def foam(c,L,t=0.,seed=4,w=3.4,small_=6,C=('#5C7D8C','#CBDFE7','#F8FBFA','#9DBBC7')):
    """L: circles (x,y,r). Their outlines melt into one, the light comes from the right"""
    I=Pen(c,3.,seed);R=random.Random(seed);J=[(x,y,r*(1+.035*sin(t*.23+x*.05+y*.03))) for x,y,r in L];E=lambda x,y,r:[(x+r*cos(q)*1.03,y+r*sin(q)*.97) for q in np.linspace(0,2*pi,16,endpoint=False)]
    for x,y,r in J: I.fill(E(x,y,r+w),C[0])
    for x,y,r in J: I.fill(E(x,y,r),C[1])
    for x,y,r in J: I.fill(E(x+r*.13,y-r*.17,r*.86),C[2])
    for x,y,r in J:
        if r>13: I.line([(x+r*.80*cos(q),y+r*.78*sin(q)) for q in np.linspace(1.9,3.0,6)],2.4,(.2,.2),C[3])
    for i in range(min(small_,len(J))): x,y,r=J[int(R.random()*len(J))];q=R.uniform(0,6);s=R.uniform(4.,9.);e=E(x+r*.4*cos(q),y+r*.4*sin(q),s);I.line(e,2.,(.4,.4),'#8FB0BE',closed=True)
def lumps(x,y,w,h,n,seed,r0=20.,r1=44.):
    """a heap: wide at the bottom"""
    R=random.Random(seed);o=[]
    for i in range(n): v=(i+.5)/n;u=R.uniform(-1,1);k=w*math.sqrt(max(0.,1-v*v*.92));o.append((x+u*k*.86,y-v*h,R.uniform(r0,r1)*(1.25-.5*v)))
    return sorted(o,key=lambda p:p[1])
def mabove(c,x,y,s=1.,ph=0.,look=0.,ear=0.,rot=0.,wet=0):
    """she, from the ceiling. look: 0 along the floor, 1 up at us. Walks towards the top of the picture"""
    I=Pen(c,3.9,6);c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);D,DS=(WET[0],WET[1]) if wet else ("#85746A","#6A5B55");u=sin(2*pi*ph)
    for sg in(-1,1): f=[(sg*36+a,-30-52*u*sg+b) for a,b in((-16,20),(-18,-10),(0,-30),(18,-10),(16,20))];I.fill(f,D);I.line(f,closed=True)
    kk=.74 if wet else .98;b=[(p[0]*(kk if len(p)>2 else .98),(p[1]+100)*(kk if len(p)>2 else .98))+tuple(p[2:]) for p in BR0];I.fill(b,D);I.clip(b,lambda:I.fill([(20,-140,0),(50,0),(10,140,0),(160,140,0),(160,-140,0)],DS));I.line(b,closed=True)
    k=look;cy=-86+86*k;a_,b_=44,18+32*k;E=lambda dy:[(a_*cos(q),cy+dy+b_*sin(q)) for q in np.linspace(0,2*pi,18,endpoint=False)]
    if k<.9: I.fill(E(10),'#9A6A2B');I.line(E(10),closed=True)
    e=E(0);I.fill(e,'#D8A446');I.line(e,closed=True)
    for sg in(-1,1): I.fill([(sg*15+8*cos(q),cy+(6+15*k)*sin(q)) for q in np.linspace(0,2*pi,12,endpoint=False)],INK)
    z=[(-18,20,0),(-30,70),(-10,120),(40,140+30*ear),(70,120+40*ear,0),(30,104),(14,60),(18,18,0)];I.fill(z,D);I.line(z);c.restore()
if __name__=='__main__':
    S=skia.Surface(1900,900);c=S.getCanvas();c.clear(0xFFB9CFC4)
    bub(c,260,260,190,0);bub(c,640,200,110,9);bub(c,860,150,50,4);bub(c,980,260,24,4);[pop(c,220+260*i,680,90,t) for i,t in enumerate((0,1,3,6))];foam(c,lumps(1420,470,220,190,26,3));mabove(c,1300,720,.8,.2);mabove(c,1560,720,.8,.7,1.);small(c,{}) if 0 else None
    for i,q in enumerate((dict(wet=1,sp=.1,ear=-1.,l=.6,r=.6,sl=-1.2),dict(pk=.5))): c.save();c.translate(1220+i*330,700) if 0 else c.translate(1700,300+i*400);small(c,q);c.restore()
    cv2.imwrite('/tmp/bubble.jpg',S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],[1,90])
