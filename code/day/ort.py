"""ort.py: the town by the sea, at noon, and who else is out in it. python3 ort.py -> /tmp/ort.jpg"""
from flach import *
FY=900                                                           # the pavement
WC=(('#FFF6E0','#F2D9B0'),('#FFC9A0','#F09A70'),('#FFE08A','#F2B84A'),('#F7A8A0','#D9746E'),('#CDEBE6','#8FC4C8'),('#FFFFFF','#DCD6EE'))
LA=('#2F9E94','#3E7FD0','#E8604A','#8A5AB8')
def himmel(G,h=0.,x0=-600,x1=2600,y0=-900,y1=FY):
    w=lambda p,m_,q:mixc(p,m_,h*2) if h<.5 else mixc(m_,q,h*2-1);a=w('#39B4E6','#F6D9C0','#FFB23A');b=w('#7FD4F2','#FBE6CC','#FFD96A');d=w('#B8EAF6','#FFF2DA','#FFEFA8');G.fill(R4(x0,y0,x1-x0,y1-y0),a);G.fill(R4(x0,260,x1-x0,y1-260),b);G.fill(R4(x0,560,x1-x0,y1-560),d)
def fenster(G,x,y,w=90,h=130,cl='#2F9E94',auf=1,R=None,bl=0):
    G.group([(blob([(x-w/2,y+h,0),(x-w/2,y+w*.3),(x,y-w*.12),(x+w/2,y+w*.3),(x+w/2,y+h,0)]) if bl else R4(x-w/2,y,w,h),'#3A4E9A')],[(poly([(x-w/2,y),(x,y),(x-w/2+10,y+h),(x-w/2,y+h)]),'#6A8AD0')])
    if auf:
        for sg in(-1,1): xx=x+sg*(w/2+w*.24)-w*.24;G.group([(R4(xx,y,w*.48,h),cl)],[(R4(xx,y+8+i*16,w*.48,5),mixc(cl,TIN,.28)) for i in range(int(h/16))])
    G.group([(R4(x-w/2-12,y+h,w+24,11),'#FFFFFF')],[(R4(x-w/2-12,y+h+6,w+24,6),'#D8C4C0')])
def markise(G,x,y,w=300,cl='#F22E4E',ein=0.,wurf=1):
    """an awning, rolled in by ein. its shade is on the wall already"""
    h=lerp(110,26,ein);wurf and G.fill(poly([(x-w/2,y+h*.7),(x+w/2,y+h*.7),(x+w/2-70*(1-ein),y+h+230*(1-ein)),(x-w/2-70*(1-ein),y+h+230*(1-ein))]),mixc('#C9A8D8',LAV,.35),.55);n=int(w/44)
    G.group([(poly([(x-w/2+20,y),(x+w/2-20,y),(x+w/2,y+h),(x-w/2,y+h)])if 1 else 0,cl)]+[(ell(x-w/2+w/n*(i+.5),y+h,w/n/2,15),cl if i%2==0 else '#FFFFFF') for i in range(n)],[(poly([(x-w/2+20+(w-40)/n*i,y),(x-w/2+20+(w-40)/n*(i+1),y),(x-w/2+w/n*(i+1),y+h),(x-w/2+w/n*i,y+h)]),'#FFFFFF') for i in range(1,n,2)])
def blumen(G,x,y,s=1.,cl='#F22E4E'):
    G.group([(poly([(x-30*s,y-40*s),(x+30*s,y-40*s),(x+22*s,y),(x-22*s,y)]),'#E07A4A')],[(poly([(x-40*s,y-50*s),(x-10*s,y-50*s),(x-8*s,y),(x-40*s,y)]),'#B0502E')]);R=random.Random(int(x));[G.fill(poly([(x+u*s*.4-5*s,y-38*s),(x+u*s*.4+5*s,y-38*s),(x+u*s,y-(60+v)*s)]),'#3FA05A') for u,v in((-34,20),(-18,44),(0,56),(16,40),(32,24))];[G.fill(ell(x+u*s,y-(62+v)*s,9*s,9*s),cl) for u,v in((-34,20),(-18,44),(0,56),(16,40),(32,24))]
HAUS=[]                                                          # (x, width, height, colours, what's on it)
_r=random.Random(11);_x=-900
for _i in range(26):
    _w=_r.choice((420,480,560,640));HAUS.append((_x,_w,_r.choice((470,560,640,720,520)),_i%6,_i));_x+=_w
def haus_(G,x,w,h,ci,i):
    a,b=WC[ci];y=FY-h;R=random.Random(i*5+1);G.group([(R4(x,y,w,h),a)],[(R4(x,y,34,h),b),(R4(x,y+16,w,16),b),(R4(x,FY-60,w,60),b)]);G.group([(R4(x-10,y-14,w+20,32),'#E8734A')],[(R4(x-10,y+4,w+20,16),'#C04A34')]+[(ell(x+k*36,y+18,16,12),'#F2905E') for k in range(int(w/36)+1)])
    cl=LA[i%4];n=max(2,int(w/210));k_=i%5
    for r_ in range(int((h-330)//190)+1):
        for j in range(n): fx=x+w*(j+.5)/n;fy=y+70+r_*190;fenster(G,fx,fy,78,112,cl,1,bl=ci in(0,5));(i+j+r_)%4==1 and [blumen(G,fx+u,fy+112,.42,('#F22E4E','#FFC72E','#FF7FB8')[(i+j)%3]) for u in(-24,4,30)]
    # downstairs: a door, and something else
    dx=x+w*(.28 if i%2 else .72);G.group([(blob([(dx-58,FY,0),(dx-58,FY-170),(dx,FY-226),(dx+58,FY-170),(dx+58,FY,0)]),cl)],[(blob([(dx-90,FY+10,0),(dx-90,FY-240,0),(dx-30,FY-230),(dx-30,FY+10,0)]),mixc(cl,TIN,.3))]+[(R4(dx-3,FY-230,6,230),mixc(cl,TIN,.3))]);G.fill(ell(dx+18,FY-96,6,6),'#FFC72E')
    ox=x+w*(.72 if i%2 else .28)
    if k_ in(0,3): fenster(G,ox,FY-220,130,130,cl,0);markise(G,ox,FY-280,230,('#F22E4E','#17BFB4','#FF9A1A')[i%3])
    elif k_==1: [blumen(G,ox+u,FY,s,cl_) for u,s,cl_ in((-60,1.,'#FF7FB8'),(10,1.3,'#FFC72E'),(74,.9,'#F22E4E'))]
    elif k_==2: G.group([(R4(ox-90,FY-46,180,12),'#C98A4A'),(R4(ox-76,FY-34,12,34),'#8A5A34'),(R4(ox+64,FY-34,12,34),'#8A5A34'),(R4(ox-90,FY-92,180,12),'#C98A4A'),(R4(ox-90,FY-114,180,12),'#C98A4A')])
def gasse(c,S=1.,X=0.,h=0.,t=0,ohne=(),tint=None,tk=0.,boden=True,hinten=None,schnee=0.):
    """the street. X: how far along we are"""
    G=Fl(c,S,tint,tk);c.save();c.translate(-X,0);himmel(G,h,X-900,X+2900);
    G.fill(R4(X-900,520,3800,120),mixc('#2F9ED6','#2FA3AE',h));[G.fill(R4(X-900+((i*331)%3700),540+(i*17)%80,90,5),'#8FD8F2') for i in range(24)]
    if hinten: c.save();c.translate(X,0);hinten(c);c.restore()
    for x,w,hh,ci,i in HAUS:
        if x+w<X-600 or x>X+2600: continue
        haus_(G,x,w,hh,ci,i)
        if schnee>0: G.fill(blob([(x-16,FY-hh+10,0),(x-14,FY-hh-20-14*schnee),(x+w*.3,FY-hh-20-26*schnee),(x+w*.7,FY-hh-20-20*schnee),(x+w+14,FY-hh-18-14*schnee),(x+w+16,FY-hh+10,0)]+[(x+w-k*w/7.,FY-hh+(26 if k%2 else 8)) for k in range(1,7)]),'#FFFFFF')
    # washing, from one to the other
    for x,w,hh,ci,i in HAUS:
        if i%3==0 and X-900<x<X+2600:
            a,b=(x-150,FY-430),(x+170,FY-446);P=[(lerp(a[0],b[0],u),lerp(a[1],b[1],u)+34*sin(pi*u)) for u in np.linspace(0,1,12)];G.line(P,3.,'#8A6AA8',(1,1));[G.group([(blob([(p[0]-24,p[1],0),(p[0]+24,p[1],0),(p[0]+26+5*sin(t*.12+j),p[1]+64,0),(p[0]-20+5*sin(t*.12+j),p[1]+66,0)]),cl)],[(R4(p[0]-40,p[1],22,80),mixc(cl,TIN,.18))]) for j,(p,cl) in enumerate(zip(P[2:10:2],('#FFFFFF','#FF7FB8','#FFC72E','#7FD0E8')))]
    if boden:
        G.fill(R4(X-900,FY,3800,600),'#FFE6B4');G.fill(R4(X-900,FY,3800,16),'#FFF6DC');G.fill(R4(X-900,FY+16,3800,8),'#E8B98A')
        if schnee>0: G.fill(blob([(X-900,FY+700,0),(X-900,FY-10,0)]+[(X-900+k*160,FY-10-(12 if k%2 else 26)*schnee) for k in range(1,24)]+[(X+2900,FY-10,0),(X+2900,FY+700,0)]),'#FFFFFF');G.fill(R4(X-900,FY+110,3800,600),'#E4ECFF')
        k0=int((X-900)//210);schnee<=0 and [G.fill(poly([(k*210,FY+24),(k*210+6,FY+24),(k*210-60,FY+200),(k*210-70,FY+200)]),'#F2CF98') for k in range(k0,k0+20)];schnee<=0 and (G.fill(R4(X-900,FY+80,3800,5),'#F2CF98'),G.fill(R4(X-900,FY+150,3800,6),'#F2CF98'))
    c.restore()
# ------------------------------------------------------------------ the whole town, from the sea
_R=random.Random(23);KL_=[]
for _z in range(6):
    _n=9-_z
    for _j in range(_n): _w=_R.uniform(130,210);KL_.append((_z,1120+(_j-(_n-1)/2)*178+_R.uniform(-24,24)+_z*26,_w,_R.uniform(120,230),_R.randrange(6),_R.random()))
TU=(1330,330)                                                    # the top of the tower
def stadt(c,t=0,h=0.,tint=None,tk=0.,schnee=0.,nacht=0.,ohneturm=False,hinten=None,glocke=0.,leer=0):
    G=Fl(c,1.,tint,tk);himmel(G,h,-900,2900)
    if nacht>0: c.drawRect(skia.Rect.MakeLTRB(-900,-900,2900,1400),G.pt('#1A2A78',nacht));R=random.Random(6);[Pic(c).fill(ell(R.uniform(-200,2100),R.uniform(-200,560),z,z),'#FFFFFF',nacht*(.5+.5*sin(t*.15+i))) for i in range(60) for z in(R.choice((2.4,3.2,4.4)),)]
    hinten and hinten(c)
    if leer: G.fill(R4(-900,600,3800,800),'#D9AE7A');[G.fill(ell(x,y,a,a*.16),'#C2905E') for x,y,a in((100,700,120),(300,820,150),(-60,900,130),(560,660,90),(200,980,170),(1860,680,110))];[G.fill(ell(x,y,a,a*.2),'#7FD4F2') for x,y,a in((210,740,50),(60,840,70),(420,930,60))]
    else: G.fill(R4(-900,600,3800,800),mixc('#1F9AD0','#2598A6',h));G.fill(R4(-900,600,3800,8),'#BFEFFA');R=random.Random(2);[G.fill(R4(R.uniform(-600,2300)+6*sin(t*.06+i),620+i*8.5,R.uniform(50,190),5),mixc('#7FD6F0','#FFD98A',h*.7)) for i in range(46)]
    G.fill(blob([(380,1200,0),(470,900),(640,760),(860,620),(1120,520),(1420,500),(1720,620),(2100,760),(2500,900),(2600,1200,0)]),mixc('#8FC46A','#FFFFFF',schnee))
    gebaut=0
    for z,x,w,hh,ci,r_ in sorted(KL_,key=lambda k:-k[0]):
        if z<3 and not ohneturm and not gebaut: turm(G,*TU,schnee=schnee,glocke=glocke);gebaut=1
        y=940-z*74+abs(x-1130)*.09;a,b=WC[ci];sd=w*.26;G.fill(R4(x-w/2,y-hh,w,hh+200),a);G.fill(poly([(x-w/2,y-hh),(x-w/2+sd,y-hh),(x-w/2+sd,y+200),(x-w/2,y+200)]),mixc(b,LAV,.35))
        if r_<.55: G.group([(poly([(x-w/2-10,y-hh),(x+w/2+10,y-hh),(x+w/2-24,y-hh-46),(x-w/2+34,y-hh-46)]),mixc('#F07A4A','#FFFFFF',schnee))],[(poly([(x-w/2-40,y-hh+4),(x-w/2+sd-6,y-hh+4),(x-w/2+sd+16,y-hh-60),(x-w/2-40,y-hh-60)]),mixc('#B84A44','#C9D6F6',schnee))])
        else: G.fill(R4(x-w/2-6,y-hh-12,w+12,16),mixc(b,'#FFFFFF',schnee))
        for i in range(2):
            for j in range(2): nl=nacht>.5 and (i+j+ci)%3==0;Pic(c).fill(R4(x-w/2+sd+16+i*(w-sd)*.42,y-hh+28+j*58,20,32),'#FFD95A' if nl else G.f('#5A6AB8'))
    for x,y,s in((560,1010,1.),(760,1040,1.2),(1500,1030,1.1),(1830,1010,1.)): palme(G,x,y,s,t,schnee)
    G.fill(blob([(-900,1400,0),(-900,1040),(200,1010),(700,1030),(1300,1016),(2000,1030),(2900,1010),(2900,1400,0)]),mixc('#FFE6B4','#FFFFFF',schnee))
TU_=[]
def palme(G,x,y,s=1.,t=0,schnee=0.):
    G.group([(tube([(x,y),(x+10*s,y-70*s),(x+30*s,y-140*s)],[11*s,8*s,6*s]),'#C98A5A')],[(tube([(x-6*s,y),(x+4*s,y-70*s),(x+24*s,y-140*s)],[5*s,4*s,3*s]),'#8A5A44')]);[G.group([(blob([(x+30*s,y-140*s,0),polar((x+30*s,y-140*s),a+.05*sin(t*.1+a),54*s)+(0,) if 0 else tuple(polar((x+30*s,y-150*s),a+.05*sin(t*.1+a),52*s)),tuple(polar((x+30*s,y-120*s),a*1.0+.10*sin(t*.1+a),88*s))+(0,),tuple(polar((x+30*s,y-134*s),a,44*s))]),mixc('#2FA06A','#FFFFFF',schnee*.75))]) for a in(-pi*.98,-pi*.75,-pi*.48,-pi*.22,.02,pi*.85,.45)]
def turm(G,x,y,s=1.,schnee=0.,glocke=0.,unten=900):
    """the bell tower. (x,y) is the floor of the balcony where the bell hangs"""
    c=G.c;w=62*s;G.group([(R4(x-w,y,2*w,unten-y),'#FFF6E0')],[(R4(x-w,y,w*.62,unten-y),'#C9B0E0')]);[G.fill(blob([(x+6*s-13*s,y+k*s+44*s,0),(x+6*s-13*s,y+k*s+10*s),(x+6*s,y+k*s-4*s),(x+6*s+13*s,y+k*s+10*s),(x+6*s+13*s,y+k*s+44*s,0)]),'#5A6AB8') for k in(70,190,310)]
    G.fill(R4(x-w+8*s,y-120*s,2*w-16*s,120*s),'#7A6AC0');G.group([(R4(x-w,y-126*s,15*s,130*s),'#FFF6E0'),(R4(x+w-15*s,y-126*s,15*s,130*s),'#FFF6E0')],[(R4(x-w,y-126*s,8*s,130*s),'#C9B0E0')]);glocke_(G,x,y-108*s,.40*s,glocke)
    G.group([(R4(x-w-12*s,y-8*s,2*w+24*s,20*s),'#FFFFFF')],[(R4(x-w-12*s,y+4*s,2*w+24*s,10*s),'#C9B0E0')]);G.group([(poly([(x-w-14*s,y-122*s),(x+w+14*s,y-122*s),(x,y-250*s)]),mixc('#F07A4A','#FFFFFF',schnee))],[(poly([(x-w-60*s,y-110*s),(x-14*s,y-110*s),(x,y-250*s),(x-w-60*s,y-250*s)]),mixc('#B84A44','#C9D6F6',schnee))]);G.fill(ell(x,y-256*s,9*s,9*s),'#FFC72E')
def glocke_(G,x,y,s=1.,a=0.,kl=None):
    """the bell. (x,y): where it hangs"""
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.fill(R4(-10,-10,20,34),'#8A5A34');k=(-a*1.5 if kl is None else kl);G.group([(tube([(0,120),rot((0,214),k,(0,100))],[9,9]),'#8A4A2E'),(ell(*rot((0,214),k,(0,100)),24,24),'#8A4A2E')]);G.group([(blob([(-22,16),(22,16),(58,60),(74,140),(112,186,0),(-112,186,0),(-74,140),(-58,60)]),'#FFC72E')],[(blob([(-160,220,0),(-160,0,0),(-24,10),(-34,90),(-30,150),(-50,220,0)]),'#D98A1E'),(poly([(-160,158),(160,158),(160,168),(-160,168)]),'#FFF0A8'),(ell(30,90,10,34,.1),'#FFF6C8')]);c.restore()
# ------------------------------------------------------------------ from above: the square. only shadows tell what stands there
def platz(c,S=1.,X=0.,Y=0.,tint=None,tk=0.):
    G=Fl(c,S,tint,tk);c.save();c.translate(-X,-Y);G.fill(R4(X-200,Y-200,2400,1500),'#FFE6B4');k0,k1=int((X-200)//240),int((Y-200)//240)
    for i in range(k0,k0+12):
        for j in range(k1,k1+8):
            if (i+j)%2==0: G.fill(R4(i*240,j*240,240,240),'#FFEFC8')
            if (i*7+j*3)%5==0: G.fill(poly([(i*240+120,j*240+60),(i*240+180,j*240+120),(i*240+120,j*240+180),(i*240+60,j*240+120)]),'#F7B98A')
    c.restore()
# ------------------------------------------------------------------ who else is out
def dicker(c,q,t=0,S=1.,tint=None,tk=0.):
    """he reads while he walks. beine: phase"""
    q={**dict(ph=0.,hut=0.,kopf=0.,zunge=0.,zeit=1,lid=.4,px=0.),**q};G=Fl(c,S,tint,tk);p=q['ph'];b=abs(sin(p));
    for o,cl in((pi,'#B8A68A'),(0,'#E8D8B8')): f=(44*cos(p+o),-max(0,26*sin(p+o)));G.group([(tube([(6*(1 if o else -1),-120),(f[0]*.6+8,-60+f[1]*.4),(f[0],-14+f[1])],[34,24,20]),cl),(blob([(f[0]-24,f[1]-2),(f[0]-20,f[1]-24),(f[0]+20,f[1]-22),(f[0]+44,f[1]-6),(f[0]+34,f[1]+2)]),'#7A3A2E')])
    y=-10*b;c.save();c.translate(0,-130);c.rotate(math.degrees(1.32*q.get('bueck',0.)));c.translate(0,130);G.group([(blob([(-84,-120+y),(-118,-220+y),(-92,-330+y),(0,-366+y),(92,-326+y),(124,-216+y),(84,-116+y),(0,-98+y)]),'#FFFFFF')],[(blob([(-200,-60+y,0),(-200,-400+y,0),(-40,-370+y),(-66,-240+y),(-30,-90+y,0)]),'#C9B8E8')]+[(R4(-140+i*34,-400+y,9,320),'#7FC4E8') for i in range(9)])
    c.save();c.translate(10,-372+y);c.rotate(q['kopf']);G.group([(ell(0,-20,52,48),'#F2AE7E')],[(poly([(-90,-90),(-14,-90),(-24,60),(-90,60)]),'#D07A62')]);G.group([(blob([(-10,-2),(20,-10),(54,0),(34,14),(4,12)]),'#7A3A2E')]);G.fill(ell(50,-18,14,12),'#E8906A');l=q['lid'];G.fill(ell(24,-34,9,11),'#FFFFFF');G.clip(ell(24,-34,9,11),lambda:(G.fill(ell(26+q['px']*4,-33,4,5),TIN),G.fill(R4(10,-46,30,22*l),'#D07A62')));G.group([(blob([(-54,-54,0),(-44,-104),(40,-106),(50,-56,0)]),'#FFF0C8'),(blob([(-92,-52),(0,-66),(96,-54),(0,-42)]),'#FFF0C8')],[(R4(-60,-70,120,14),'#17BFB4'),(poly([(-100,-110),(-20,-110),(-30,-40),(-100,-40)]),'#D9B88A')]);q['zunge'] and G.group([(tube([(44,12),(56,18),(66,18)],[7,7,6]),'#FF7A8E')]);c.restore()
    if q['zeit']: G.group([(tube([(40,-290+y),(96,-250+y),(134,-300+y)],[22,17,13]),'#FFFFFF'),(ell(136,-304+y,14,14),'#F2AE7E')]);G.group([(poly([(88,-392+y),(176,-400+y),(184,-262+y),(96,-256+y)]),'#F6F0E4')],[(R4(100,-384+y+i*17,(66,52,70,40,62,56,30)[i],6),'#A8A0B8') for i in range(7)])
    c.restore()
def dame(c,q,t=0,S=1.,tint=None,tk=0.):
    """long, with a parasol"""
    q={**dict(ph=0.,zunge=0.,schirm=1.,lid=.5,kopf=0.),**q};G=Fl(c,S,tint,tk);p=q['ph']
    for o,cl in((pi,'#8A4A5E'),(0,'#B8644E')): f=(40*cos(p+o),-max(0,24*sin(p+o)));G.group([(tube([(0,-190),(f[0]*.6+8,-100+f[1]*.4),(f[0],-10+f[1])],[13,10,8]),cl),(poly([(f[0]-10,f[1]-20),(f[0]+30,f[1]-2),(f[0]+30,f[1]),(f[0]+4,f[1]-6),(f[0]-8,f[1])]),'#FFC72E')])
    y=-6*abs(sin(p));G.group([(blob([(-26,-430+y,0),(26,-430+y,0),(30,-330+y),(56,-170+y,0),(-60,-166+y,0),(-30,-330+y)]),'#17BFB4')],[(poly([(-90,-440+y),(-8,-440+y),(-20,-160+y),(-90,-160+y)]),'#0F7F96')]+[(poly([(-90,-300+y+i*50),(90,-310+y+i*50),(90,-300+y+i*50),(-90,-290+y+i*50)]),'#7FE3D8') for i in range(3)])
    c.save();c.translate(6,-440+y);c.rotate(q['kopf']);G.group([(tube([(-4,6),(0,-30)],[10,9]),'#8A4A3E')]);G.group([(blob([(-28,-40),(-26,-86),(6,-100),(32,-80),(30,-44),(8,-24)]),'#B8644E')],[(poly([(-60,-110),(-6,-110),(-14,-10),(-60,-10)]),'#8A4A3E')]);G.group([(blob([(-34,-60),(-40,-110),(-6,-138),(34,-112),(30,-86),(-6,-92),(-16,-60)]),'#2B1C50'),(ell(-20,-140,22,20),'#2B1C50')]);G.line([(10,-64),(24,-64)],5.,TIN);G.fill(ell(20,-44,8,5),'#F22E4E');q['zunge'] and G.group([(tube([(24,-44),(36,-38),(46,-38)],[6,6,5]),'#FF7A8E')]);c.restore()
    if q['schirm']: G.group([(tube([(20,-400+y),(70,-380+y),(62,-450+y)],[11,9,8]),'#B8644E')]);G.line([(60,-420+y),(40,-700+y)],7.,'#8A5A34',(1,1),sm=False);G.group([(blob([(-150,-640+y,0),(-110,-740+y),(34,-800+y),(180,-752+y),(230,-664+y,0),(136,-672+y),(40,-650+y),(-54,-656+y)]),'#FF7FB8')],[(poly([(34,-800+y),(-54,-640+y),(40,-640+y)]),'#FFFFFF'),(poly([(34,-800+y),(136,-660+y),(240,-650+y)]),'#FFFFFF'),(poly([(-200,-600+y),(-200,-800+y),(34,-800+y),(-100,-640+y)]),'#C9509A',.55)])
def schrank(c,q,t=0,S=1.,tint=None,tk=0.):
    """a wardrobe with legs. dreh: 0 from the side (wide) .. 1 it has turned (thin)"""
    q={**dict(ph=0.,dreh=0.),**q};G=Fl(c,S,tint,tk);p=q['ph'];w=lerp(150,34,abs(sin(q['dreh']*pi/2)))
    for o,cl in((pi,'#2A4A8A'),(0,'#3E6FC0')): f=(38*cos(p+o),-max(0,24*sin(p+o)));G.group([(tube([(0,-130),(f[0]*.6+8,-64+f[1]*.4),(f[0],-12+f[1])],[17,14,12]),cl),(blob([(f[0]-18,f[1]),(f[0]-16,f[1]-20),(f[0]+14,f[1]-18),(f[0]+34,f[1]-5),(f[0]+26,f[1]+2)]),'#FFFFFF')])
    y=-9*abs(sin(p));G.group([(R4(-w,-640+y,2*w,520),'#C9783A')],[(R4(-w,-640+y,2*w*.3,520),'#8A4A34'),(R4(-w,-140+y,2*w,20),'#8A4A34'),(R4(-w,-640+y,2*w,16),'#E8A05A')]);w>90 and ([G.group([(R4(-w+24+j*(w-12),-600+y,w-36,430),'#D98A44')],[(R4(-w+24+j*(w-12),-600+y,16,430),'#A85A36')]) for j in(0,1)],[G.fill(ell(sg*14,-390+y,7,7),'#FFE08A') for sg in(-1,1)]);[G.group([(ell(sg*w,-230+y,16,20),'#F2AE7E')]) for sg in(-1,1)]
def radler(c,q,t=0,S=1.,tint=None,tk=0.):
    """he's late"""
    q={**dict(ph=0.,zunge=0.),**q};G=Fl(c,S,tint,tk);p=q['ph']
    for x in(-110,110):
        k=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=11.,Color=col(G.f('#2B1C50')));c.drawPath(ell(x,-70,64,64),k);[G.line([(x,-70),polar((x,-70),p*1.4+j*pi/3,60)],2.4,'#FFFFFF',(1,1),sm=False) for j in range(6)]
    G.line([(-110,-70),(-40,-190),(80,-190),(0,-70),(-110,-70)],9.,'#F22E4E',(1,1),sm=False);G.line([(0,-70),(-40,-190)],9.,'#F22E4E',(1,1),sm=False);G.line([(110,-70),(76,-216),(116,-226)],9.,'#F22E4E',(1,1),sm=False)
    for o,cl in((pi,'#D07A62'),(0,'#F2AE7E')): f=polar((0,-70),p+o,30);k,e,_=ik((-34,-224),f,88,84,-1,1.1);G.group([(tube([(-34,-224),k,e],[16,13,10]),cl),(blob([(f[0]-16,f[1]+4),(f[0]-14,f[1]-10),(f[0]+26,f[1]-2),(f[0]+24,f[1]+6)]),'#FFFFFF')])
    G.group([(tube([(-34,-226),(20,-330)],[28,26]),'#FFC72E')],[(tube([(-54,-226),(0,-336)],[18,16]),'#E8901E')]);G.group([(tube([(24,-324),(76,-270),(112,-232)],[12,10,9]),'#F2AE7E')]);G.group([(ell(56,-366,34,36),'#F2AE7E')],[(R4(10,-420,32,90),'#D07A62')]);G.fill(ell(90,-360,11,9),'#E8906A');G.fill(ell(72,-374,6,8),TIN);G.group([(blob([(16,-376),(22,-412),(60,-418),(90,-392),(94,-378)]),'#3E6FE0')],[(R4(10,-390,90,7),'#FFFFFF')])
def hund(c,q,t=0,S=1.,tint=None,tk=0.):
    """long and low. platt: 1 it lies there like a rug"""
    q={**dict(ph=0.,platt=0.,zunge=1.,froh=0,lid=.4),**q};G=Fl(c,S,tint,tk);p=q['ph'];u=q['platt'];h=lerp(70,22,u)
    for x,o in((-86,0),(-60,pi),(60,pi*.6),(86,pi*1.6)): f=(x+20*cos(p+o)*(1-u)+(30*(1 if x>0 else -1))*u,-max(0,14*sin(p+o))*(1-u));G.group([(tube([(x,-h+8),(f[0],f[1]-6)],[13,10]),'#A85A36' if o else '#C9783A')])
    G.group([(tube([(-96,-h-6),(-20,-h-2+4*sin(p*2)*(1-u)),(80,-h-8)],[24+6*u,28,24]),'#D98A44')],[(tube([(-100,-h+16),(80,-h+14)],[16,16]),'#A85A36')]);G.line([(-112,-h-14),(-140,-h-44-10*sin(t*.8)*(q['froh']+.3)+30*u)],10.,'#D98A44',(1,.6),sm=False);x,y=118,lerp(-104,-28,u)
    G.group([(blob([(x-34,y-30),(x+4,y-40),(x+36,y-22),(x+86,y-4),(x+84,y+14),(x+20,y+22),(x-26,y+18)]),'#D98A44')],[(poly([(x-60,y+8),(x+100,y+12),(x+100,y+40),(x-60,y+40)]),'#A85A36')]);G.group([(blob([(x-26,y-30),(x-44,y-6),(x-44,y+34),(x-24,y+40),(x-10,y+4)]),'#8A4A34')]);G.fill(ell(x+88,y-2,9,8),TIN);G.line([(x+8,y-18),(x+16,y-(24 if q['froh'] else 16)),(x+24,y-18)],5.,TIN,(.5,.5)) if q['lid']>.9 or q['froh'] else G.fill(ell(x+16,y-18,6,7),TIN);q['zunge'] and G.group([(blob([(x+52,y+12),(x+68,y+12),(x+70,y+34+4*sin(t*.5)),(x+58,y+38+4*sin(t*.5)),(x+50,y+28)]),'#FF7A8E')])
def moewe(c,q,t=0,S=1.,tint=None,tk=0.,oben=0):
    """a gull. oben: from above, or only its shadow"""
    q={**dict(fl=0.),**q};G=Fl(c,S,tint,tk);a=q['fl'];w=1-.45*(.5+.5*cos(a))
    G.group([(blob([(-46,6),(0,-16),(52,-4),(60,4),(20,16),(-30,16)]),'#FFFFFF')],[(poly([(-80,6),(80,8),(80,40),(-80,40)]),'#C9D0EE')]);G.group([(blob([(-20,-4),(-60,-46*sin(a)-10),(-130,-70*sin(a)-4,0),(-60,-30*sin(a)+10),(10,4)]),'#FFFFFF')],[(poly([(-140,-100),(-104,-100),(-104,100),(-140,100)]),TIN)]);G.fill(poly([(58,-4),(80,4),(58,8)]),'#FF9A1A');G.fill(ell(46,-3,3.4,3.4),TIN)
def vogelschatten(x,y,a,s,f):
    """the shadow of a gull from above, a path. f: how far its wings are out"""
    P=[(56,0),(20,10),(4,30+90*f),(-14,34+92*f),(-10,12),(-44,16),(-44,-16),(-10,-12),(-14,-34-92*f),(4,-30-90*f),(20,-10)];return move(poly(P),x,y,a,s)
def pip_oben(c,x,y,a,q,t=0,S=1.,s=1.):
    """she, from above. a: where she runs to. hand: where her hand with the cone is, in the picture. ph: the phase of her legs"""
    G=Fl(c,S);p=q['ph'];c.save();c.translate(x,y);c.scale(s,s);R=lambda u,v:rot((u,v),a)
    for sg in(-1,1): f=R(62*cos(p+(0 if sg>0 else pi)),sg*20);G.group([(ell(*f,24,11,a),'#FFC72E'),(ell(*add(f,R(6,0)),13,8,a),SK)])
    h=((q['hand'][0]-x)/s,(q['hand'][1]-y)/s);s1=R(6,30);d=atan2(h[1]-s1[1],h[0]-s1[0]);G.group([(tube([s1,lin2(s1,h,.5),h],[11,9,8]),SK)]);s2=R(0,-30);h2=R(-44+30*cos(p),-62);G.group([(tube([s2,h2],[10,8]),SK),(ell(*h2,10,10),SK)])
    P_=[polar((0,0),a+i*pi/6,(62 if i%2 else 54)*(1.12 if 4<=i<=8 else .9)) for i in range(12)];G.group([(blob(P_),KL)],[(move(ell(-34,40,60,50),0,0),KLD,.6)]+[(ell(*polar((0,0),i*2.4+a,18+(i*17)%34),6,6),CR) for i in range(12)])
    G.group([(ell(*R(14,0),46,50,a),HA_)],[(ell(*add(R(14,0),(-26,30)),50,42),HAD),(tube([add(R(10,-24),(0,0)),add(R(34,-18),(0,0))],[4,4]),'#7A58C0')]);[G.group([(ell(*R(58,sg*20),7,17,a),BR)]) for sg in(-1,1)];G.fill(ell(*R(64,0),7,6),SK)
    G.group([(ell(*h,12,12),SK)]);c.restore()
def eis_oben(c,x,y,k,S=1.,s=1.):
    G=Fl(c,S);n=min(2,max(0,int(math.ceil(k))-1));cl,cd=SO[n];r=34*s;G.group([(ell(x,y,r*1.12,r*1.12),'#F2A84A')]);G.group([(ell(x,y,r,r),cl)],[(ell(x-r*.5,y+r*.5,r,r),cd),(ell(x+r*.3,y-r*.35,r*.2,r*.16),'#FFFFFF')])
if __name__=='__main__':
    def a(c):
        M=poly([(700,0),(1000,0),(860,1080),(560,1080)]);zwei(c,lambda S:(gasse(c,S,0.),[(c.save(),c.translate(x,1000),c.scale(s,s),f(c,q,3,S),c.restore()) for f,x,s,q in((dicker,300,.9,dict(ph=1.)),(dame,560,.80,dict(ph=1.)),(schrank,900,.8,dict(ph=.6)),(radler,1240,.9,dict(ph=1.)),(hund,1560,.9,dict()),(moewe,1650,1.,dict(fl=1.2)),(pip,1760,.8,dict(eis=3.,hr=(80.,-170.),ar=-.6)))]),M)
    def b(c): stadt(c,3)
    def d(c): stadt(c,3,nacht=.85)
    def e(c): stadt(c,3,schnee=1.)
    I_=[cv2.resize(np.ascontiguousarray(board(f)),(960,540),interpolation=cv2.INTER_AREA) for f in(a,b,d,e)];cv2.imwrite('/tmp/ort.jpg',np.vstack([np.hstack(I_[:2]),np.hstack(I_[2:])]))
