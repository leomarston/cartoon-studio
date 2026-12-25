"""What lies about in a room where somebody has lived for forty years. Quiet colours: the stage in front belongs to the figures. Everything at floor height, we are as small as a dust bunny."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ink'))
from set2 import *
def _m(z,c,k): return mix(z.wall,c,k)
def radiator(b,z):
    a,l,d=_m(z,'#D9C7A2',.26),_m(z,'#E8D8B4',.42),mix(z.wall,z.deep,.40)
    b.area([(-30,-1500,0),(500,-1500,0),(500,-86,0),(-30,-86,0)],mix(z.wall,z.deep,.30),False)
    for i in range(6): X=i*82;b.area([(X,-1500,0),(X+62,-1500,0),(X+62,-150),(X+52,-104),(X+31,-92),(X+10,-104),(X,-150)],a);b.area([(X+8,-1500,0),(X+22,-1500,0),(X+22,-140),(X+14,-122),(X+8,-140)],l,False);i<5 and b.area([(X+60,-196,0),(X+84,-196,0),(X+84,-164,0),(X+60,-164,0)],d,w=2.4)
    for X in(12,424): b.area([(X,-104,0),(X+42,-104,0),(X+36,-34),(X+50,0,0),(X-8,0,0),(X+6,-34)],a)
    b.area([(478,-196,0),(560,-196,0),(560,-160,0),(478,-160,0)],a);b.area([(544,-204,0),(584,-204,0),(584,10,0),(544,10,0)],a);b.area([(536,-26,0),(592,-26,0),(592,4,0),(536,4,0)],l,w=2.4)
def umbrellas(b,z):
    b.area([(-30,-1200,0),(6,-1200,0),(20,-300,0),(-8,-300,0)],'#4E5A48');b.area([(60,-1200,0),(98,-1200,0),(62,-300,0),(34,-300,0)],'#6B3A3E');b.area([(120,-1200,0),(136,-1200,0),(104,-280,0),(92,-280,0)],'#8A6236')
    b.area([(-70,-420,0),(150,-420,0),(134,0),(-54,0)],'#7C6650');b.area([(-70,-420,0),(-14,-420,0),(-6,0),(-54,0)],'#8F775C',False)
    for y in(-330,-90): b.line([(-66,y),(40,y+10),(146,y)],4.,.6,(0,0))
    b.line([(4,-300),(46,-250),(88,-200),(40,-150),(4,-120)],3.,.4,(.1,.1));b.area([(-78,-436),(158,-436),(158,-404),(-78,-404)],'#6B5642')
def basket(b,z):
    for x,y,r,col,cd in((18,-212,86,'#8E5A62','#6F4149'),(150,-196,72,'#6E7F6A','#53644F'),(86,-262,64,'#B08A52','#8C6B3C')):
        b.area([(x+r*cos(t),y+r*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)],col)
        for i in range(4): q=-.5+i*.34;b.line([(x-r*.8+i*6,y+r*q*.9),(x+r*.1,y+r*(q*.6-.12)),(x+r*.86-i*5,y+r*(q*.8+.22))],2.4,.55,(.2,.2))
    b.area([(-40,-470,0),(-30,-474,0),(104,-190,0),(92,-184,0)],'#C9B48A',w=2.2);b.area([(210,-500,0),(222,-496,0),(110,-190,0),(98,-194,0)],'#C9B48A',w=2.2);[b.area([(x+15*cos(t),y+15*sin(t)) for t in np.linspace(0,2*pi,10,endpoint=False)],'#8E3E3A',w=2.2) for x,y in((-36,-478),(217,-506))]
    b.area([(-78,-172),(248,-172),(222,-20),(200,0),(-30,0),(-52,-20)],'#8A6540')
    for r in range(4):
        for i in range(9): X=-74+i*36+(18 if r%2 else 0)+r*4;Y=-150+r*36;X<222-r*6 and b.area([(X,Y),(X+30,Y-6),(X+30,Y+22),(X,Y+26)],('#9C754B','#7B5836')[(i+r)%2],w=1.6)
    b.area([(-92,-196),(262,-196),(262,-160),(-92,-160)],'#9C754B')
    b.line([(230,-176),(290,-90),(330,-10),(420,4),(470,-6),(520,6)],5.,.0);b.P.stroke(cr([(236,-60),(286,-30),(320,0),(380,8),(430,-4),(500,6)],False),7.,False,(.02,.3),col='#8E5A62')
def papers(b,z):
    for i in range(7): o=(0,8,-6,10,-3,6,-8)[i];b.area([(-10+o,-i*26-26,0),(300+o,-i*26-30,0),(302+o,-i*26-4,0),(-8+o,-i*26,0)],('#B7A585','#A89676','#C2B18F')[i%3],w=2.);b.line([(4+o,-i*26-13),(290+o,-i*26-17)],1.6,.45,(0,0))
    b.area([(-18,-182,0),(92,-214,0),(330,-206,0),(292,-186,0)],'#C9BA9A',w=2.4);b.line([(120,-206),(120,-190),(120,0)],4.,.55,(0,0));b.line([(136,-206),(136,-190),(136,0)],3.,.35,(0,0))
def vent(b,z):
    b.area(cor([(0,-88),(230,-88),(230,-12),(0,-12)]),mix(z.base,'#C9B48A',.30));[b.area(cor([(16+i*26,-76),(30+i*26,-76),(30+i*26,-24),(16+i*26,-24)]),z.deep,False) for i in range(8)]
def hole(b,z):
    """somebody lives here too. Another story"""
    b.area([(0,0,0),(0,-40),(20,-74),(48,-84),(76,-74),(96,-40),(96,0,0)],z.deep);b.area([(100,-4,0),(148,-14,0),(150,-70,0),(134,-92),(112,-92),(100,-72,0)],mix(z.base,'#C08B4F',.35),w=2.4);b.area([(140+4*cos(t),-46+4*sin(t)) for t in np.linspace(0,2*pi,8,endpoint=False)],'#D8A648',w=1.4);b.area([(-14,4,0),(110,4,0),(126,20,0),(-30,20,0)],'#8E5A62',w=2.)
KINDS.update(radiator=(radiator,(-50,-1510,610,20)),umbrellas=(umbrellas,(-90,-1210,170,20)),basket=(basket,(-110,-530,540,20)),papers=(papers,(-40,-230,350,20)),vent=(vent,(-10,-100,240,0)),hole=(hole,(-40,-110,170,30)))
MORE=[('radiator',420,664,1.),('umbrellas',-1360,694,.92),('basket',2830,738,.86),('papers',4796,742,.95)]
ONWALL=[('vent',2060,0),('hole',5000 if 0 else -620 if 0 else 2590,0)]
RUG=(3960.,806.,700.,70.)
def wallpaper(c,z,X,step,yy,k):
    """a small thistle, printed forty years ago"""
    x=X+step*.5;q=fillp(z.motif,.85);c.drawPath(topath(cr([(x,yy-17),(x+8,yy-5),(x+4,yy+7),(x-4,yy+7),(x-8,yy-5)],True,4)),q);c.drawPath(topath(cr([(x-1,yy+8),(x+1,yy+8),(x+1.4,yy+30),(x-1.4,yy+30)],True,3)),q)
    for sg in(-1,1): c.drawPath(topath(cr([(x,yy+24),(x+sg*9,yy+12),(x+sg*17,yy+8),(x+sg*11,yy+20)],True,4)),q)
def rug(c,px,z,cx,hw):
    X0,Y,rx,ry=RUG
    if abs(px(X0,Y)-cx)>hw+rx*1.1: return
    cols=['#7A3F42','#94704A','#5F6552','#A08258','#6E3A40','#8A6A48']
    dark_=int(z.wall[1:3],16)<int(z.wall[5:7],16)                 # at night everything gets the colour of the moon
    if dark_: cols=['#%02X%02X%02X'%tuple(int(int(h[i:i+2],16)*m+a_) for i,m,a_ in((1,.46,10),(3,.50,10),(5,.70,24))) for h in cols]
    E=lambda k:np.array([(px(X0+rx*k*cos(t),Y+ry*k*sin(t)),Y+ry*k*sin(t)) for t in np.linspace(0,2*pi,56,endpoint=False)]);n=len(cols)
    c.drawPath(topath(E(1.03)+np.array([8,9])),fillp(z.deep,.4))
    for i in range(n): S=topath(E(1-i*.155));c.drawPath(S,fillp(mix(z.fl,cols[i],.72)))
    P=Pen(c,3.,None,4);[P.stroke(E(1-i*.155),2.6 if i else 3.6,True,col=z.line,a=.8 if i==0 else .45) for i in range(n)]
    for i in range(n):                                           # plaited
        k=1-i*.155-.075;m=int(46*(k+.1))
        for j in range(m): t=j*2*pi/m;a=np.array((px(X0+rx*(k+.05)*cos(t),Y+ry*(k+.05)*sin(t)),Y+ry*(k+.05)*sin(t)));b=np.array((px(X0+rx*(k-.05)*cos(t+.06),Y+ry*(k-.05)*sin(t+.06)),Y+ry*(k-.05)*sin(t+.06)));P.stroke(np.array([a,b]),1.6,False,(0,0),col=z.line,a=.35)
