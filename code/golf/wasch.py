"""wasch.py: a car wash by the road. Whatever goes through it comes out as good as new. Unless it goes through the other way. python3 wasch.py -> /tmp/wasch.jpg
x in the world: shed -420, belt 120-1800, the tunnel 640-1300, the lever 1480, her bench 2080. GY: the ground"""
from wer import *
GY=880;HX=1345
def uni(L): p=skia.Path();p.setFillType(skia.PathFillType.kWinding);[p.addPath(q) for q in L];return p
def himmel(c,ab=0.,t=0,X=0.,sonne=True):
    """ab: 0 afternoon .. 1 the sun's down"""
    G=Pi(c);M=lambda a,b,d:mixc(a,b,ab*2) if ab<.5 else mixc(b,d,ab*2-1)
    for y,a,b,d in((-1600,'#A9DCD6','#F3BFA0','#5A4A86'),(180,'#C6E6D6','#F7CDA2','#8A5A90'),(360,'#E3EED2','#FADBA6','#C9708C'),(520,'#F6EBC6','#FCE4AE','#F29A7E')): G.fill(R4(-1900,y,5800,2800),M(a,b,d))
    if sonne: y=lerp(200,900,ab**.9);G.fill(ell(1500-X*.04,y,150,150),'#FFF1B8',.35);G.fill(ell(1500-X*.04,y,104,104),M('#FFF3C4','#FFD978','#FF8A5E'))
    for i,(x,y,s) in enumerate(((160,150,1.),(980,90,.8),(1900,230,1.2),(-500,240,.9),(2700,120,1.))): xx=(x+t*.3-X*.06+900)%3900-1000;G.fill(uni([ell(xx,y,120*s,20*s),ell(xx+60*s,y-16*s,80*s,20*s),ell(xx-50*s,y-10*s,56*s,16*s)]),M('#FFFFFF','#FFF0D0','#F2A0A0'),.85)
    for i in range(7): R=random.Random(i+3);w=R.uniform(300,520);h=R.uniform(110,230);x=(i*640-X*.12)%4480-1200;G.fill(poly([(x-60,GY),(x,GY-120-h),(x+w,GY-120-h+R.uniform(-14,14)),(x+w+80,GY)]),M('#E6B79A','#E39A84','#A85A7A'));G.fill(poly([(x-60,GY),(x,GY-120-h),(x+w*.24,GY-120-h),(x+w*.16,GY)]),M('#D29C86','#C67A76','#87466E'))
    for i in range(8): x=(i*520-X*.30)%4160-1000;G.fill(R4(x,GY-420,12,430),M('#8A6A6A','#7A5462','#4A3458'));G.fill(R4(x-46,GY-392,104,8),M('#8A6A6A','#7A5462','#4A3458'));[G.line([(x+dx,GY-392),(x+260+dx,GY-352),(x+520+dx,GY-392)],2.6,M('#8A6A6A','#7A5462','#4A3458'),(1,1)) for dx in(-40,46)]
    G.fill(R4(-1900,GY-60,5800,1400),M('#EBCB98','#E8B98A','#B87A82'));return M
def kaktus(G,x,y,s=1.):
    G.group([(tube([(x,y),(x,y-190*s)],[26*s,24*s]),'#6FA06A'),(tube([(x,y-80*s),(x+58*s,y-84*s),(x+60*s,y-140*s)],[17*s,17*s,16*s]),'#6FA06A'),(tube([(x,y-60*s),(x-50*s,y-64*s),(x-52*s,y-104*s)],[15*s,15*s,14*s]),'#6FA06A')],[(tube([(x-14*s,y),(x-14*s,y-190*s)],[14*s,12*s]),'#4F7F58')]);[G.line([(x+u*s,y-(30+v)*s),(x+u*s,y-(44+v)*s)],2.4,'#DDEAC0',sm=False) for u,v in((4,0),(12,40),(2,80),(10,120))]
def buerste(G,x,y0,y1,r,a,cl,cd):
    """one of its big brushes, standing up"""
    n=int((y1-y0)/26);P=[]
    for i in range(n+1): y=y0+i*(y1-y0)/n;P.append((x+r+9*sin(i*1.9+a*2.),y))
    Q=[(x-r-9*sin(i*1.9+a*2.+1),y0+i*(y1-y0)/n) for i in range(n+1)];G.group([(poly(P+Q[::-1]),cl)],[(poly([(x-r-30,y0-9),(x-r*.35,y0-9),(x-r*.35,y1+9),(x-r-30,y1+9)]),cd)]+[(poly([(x-r-20,y0+((k*52-a*40)%(y1-y0))),(x+r+20,y0+((k*52-a*40)%(y1-y0))-30),(x+r+20,y0+((k*52-a*40)%(y1-y0))-16),(x-r-20,y0+((k*52-a*40)%(y1-y0))+14)]),mixc(cl,'#FFFFFF',.35)) for k in range(int((y1-y0)/52))])
def zeiger(c,x,y,a,s=1.,t=0):
    """the dial on the roof. a: -1 older than old .. 0 as it was .. 1 as good as new"""
    G=Pi(c,3.4);c.save();c.translate(x,y);c.scale(s,s);G.group([(tube([(0,40),(0,0)],[26,26]),'#7A7488')]);p=skia.Path();p.addArc(skia.Rect.MakeLTRB(-170,-170,170,170),180,180);p.close();G.group([(p,'#F6EDD6')],[]);
    def f():
        for a0,a1,cl in((180,226,'#A97A5A'),(226,314,'#F6EDD6'),(314,360,'#5FC0B4')): q=skia.Path();q.moveTo(0,0);q.arcTo(skia.Rect.MakeLTRB(-180,-180,180,180),a0,a1-a0,False);q.close();G.fill(q,cl)
        # a bone, a tortoise, a star
        c.save();c.translate(-124,-52);c.rotate(-30);G.group([(rrect(-24,-6,48,12,5),'#FBF6E8')]+[(ell(u,v,9,8),'#FBF6E8') for u in(-24,24) for v in(-7,7)],lw=2.4);c.restore();G.group([(poly([polar((124,-54),-pi/2+i*pi/5,(26 if i%2==0 else 11)) for i in range(10)]),'#FFFFFF')],lw=2.4);G.group([(blob([(-24,-122,0),(-20,-142),(0,-150),(20,-142),(24,-122,0)]),'#8A6048')],lw=2.4);G.group([(ell(32,-128,9,8),'#A9B66A')],lw=2.4);[G.line([(u,-120),(u,-113)],5.,'#A9B66A',(1,1),sm=False) for u in(-14,14)]
    G.clip(p,f);G.c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(LI),Style=skia.Paint.kStroke_Style,StrokeWidth=5));g=-pi/2+a*1.25;e=polar((0,0),g,146);G.group([(poly([polar((0,0),g+pi/2,9),e,polar((0,0),g-pi/2,9)]),'#D8523E')]);G.group([(ell(0,0,17,17),'#D8523E')]);c.restore()
def tunnel(c,t=0,lauf=0.,a=0.,schaum=0.,wackel=0.,loch=0.,wind=0.,x0=640,vorn=False,innen=None,zg=True):
    """lauf: how far the brushes have turned. a: the dial. vorn: only what stands in front of what drives through. innen(c): what's in there. loch: something went out through the roof"""
    G=Pi(c,3.6);x1=x0+660;top=GY-400;wb=wackel*7*sin(t*2.3);c.save();c.translate(wb,wackel*4*abs(sin(t*3.1)))
    if not vorn:
        G.group([(R4(x0+20,top+50,620,GY-top-30),'#4E6E86')],[(R4(x0+20,top+50,620,60),'#3C566C')]);[buerste(G,x0+110+i*146,top+80,GY+4,44,lauf*(1 if i%2 else -1)+i,('#D8523E','#4A7FB8')[i%2],('#9A3A38','#335A88')[i%2]) for i in range(4)]
        if zg: zeiger(c,x0+330,top-26,a,1.12,t)
        c.restore();return
    innen and innen(c)
    if schaum>0: R=random.Random(4);[G.fill(ell(x0+40+R.random()*580,GY-20-R.random()*330*schaum+6*sin(t*.3+i),R.uniform(22,54)*schaum,R.uniform(20,46)*schaum),'#FFFFFF' if i%3 else '#D6EEF2',.96) for i in range(46)]
    # its front: a wall with a long window in it, and strips at both ends
    F=rrect(x0+96,top+96,468,196,26);G.c.save();G.c.clipPath(F,skia.ClipOp.kDifference,True);G.group([(R4(x0,top,660,GY+20-top),'#F3E3BE')],[(R4(x0,GY-84,660,120),'#5FC0B4'),(R4(x0,GY-96,660,12),'#D8523E'),(R4(x0,top,60,500),'#D9C49A'),(R4(x0+96,top+96,468,14),'#C9B084')]);G.c.restore();G.c.drawPath(F,skia.Paint(AntiAlias=True,Color=col(LI),Style=skia.Paint.kStroke_Style,StrokeWidth=8))
    G.fill(poly([(x0+160,top+292),(x0+300,top+96),(x0+350,top+96),(x0+210,top+292)]),'#FFFFFF',.28)
    if loch<=0: G.group([(rrect(x0-34,top-30,728,44,10),'#D8523E')],[(R4(x0-34,top-4,728,30),'#A83E3A')])
    else: R=random.Random(9);G.group([(poly([(x0-34,top-30),(x0+150,top-30),(x0+170,top-6),(x0+120,top+14),(x0-34,top+14)]),'#D8523E'),(poly([(x1+34,top-30),(x1-150,top-30),(x1-176,top-10),(x1-120,top+14),(x1+34,top+14)]),'#D8523E')])
    for i in range(5):
        for sg,xx in((-1,x0-6),(1,x1-34)): w=wind*(34+6*i)*sg+4*sin(t*.12+i);G.group([(poly([(xx+i*9,GY-330),(xx+i*9+11,GY-330),(xx+i*9+11+w,GY-16),(xx+i*9+w,GY-16)]),('#4A7FB8','#7FB0D8')[i%2])],lw=2.4)
    [G.group([(R4(xx,GY-352,56,26),'#7A7488')]) for xx in(x0-10,x1-46)];c.restore()
def band(c,ph=0.,x0=120,x1=1800):
    """the belt. ph: how far it has run"""
    G=Pi(c,3.2);G.group([(rrect(x0,GY-4,x1-x0,34,16),'#5E5A6A')],[(R4(x0-20,GY+14,x1-x0+40,40),'#46424E')]);[G.fill(R4(x0+16+((k*64+ph)%(x1-x0-40)),GY-1,10,14),'#8C8794') for k in range(int((x1-x0)/64))]
def hebel(c,x,y,a=0.,ab=0,t=0):
    """the lever. a: -1 back .. 1 forward. ab: it has come off"""
    G=Pi(c,3.4);G.group([(rrect(x-62,y-150,124,150,12),'#7A7488')],[(R4(x+10,y-160,80,180),'#5E586C')]);G.group([(poly([(x-54,y-60),(x-30,y-76),(x-30,y-44)]),'#A97A5A')],lw=2.6);G.group([(poly([(x+54,y-60),(x+30,y-76),(x+30,y-44)]),'#5FC0B4')],lw=2.6);G.group([(rrect(x-40,y-162,80,18,8),'#46424E')]);e=polar((x,y-154),-pi/2+a*.72,(34 if ab else 128));G.group([(tube([(x,y-154),e],[8,8],sm=False),'#C9C4D0')]);ab or G.group([(ell(*e,21,21),'#D8523E')],[(ell(e[0]-8,e[1]+9,20,18),'#A83E3A')])
def bude(c,x,y):
    G=Pi(c,3.4);G.group([(R4(x,y-280,340,280),'#5FC0B4')],[(R4(x+240,y-290,120,300),'#479A92')]);G.group([(R4(x+36,y-220,140,96),'#5A6E86')],[(poly([(x+36,y-124),(x+120,y-230),(x+156,y-230),(x+72,y-124)]),'#8FA6B8')]);G.group([(R4(x+214,y-196,86,196),'#8C5A44')],[(R4(x+270,y-200,40,210),'#6B4238')]);G.group([(poly([(x-24,y-272),(x+364,y-272),(x+340,y-330),(x,y-330)]),'#D8523E')],[(R4(x-30,y-292,420,30),'#A83E3A')])
def bank(c,x,y):
    G=Pi(c,3.4);[G.group([(R4(x+u,y-70,12,70),'#5E586C')]) for u in(-120,110)];G.group([(R4(x-150,y-82,300,16),'#C98A5A')]);G.group([(R4(x-150,y-150,300,16),'#C98A5A'),(R4(x-150,y-122,300,16),'#C98A5A')]);[G.group([(R4(x+u,y-154,10,76),'#5E586C')]) for u in(-120,112)]
def laterne(c,x,y,an=0.):
    G=Pi(c,3.2);an>0 and [G.fill(ell(x+70,y-420,r,r),'#FFE9A8',.16*an) for r in(150,96,56)];G.group([(tube([(x,y),(x,y-440),(x+30,y-470),(x+70,y-460)],[8,7,6,6]),'#5E586C')]);G.group([(blob([(x+44,y-456,0),(x+70,y-470),(x+96,y-456,0),(x+70,y-430)]),'#F6EDD6' if an<=0 else '#FFF1B8')])
def platz(c,X,t=0,ab=0.,laufen=0.,a=0.,heb=1.,hebab=0,schaum=0.,wackel=0.,loch=0.,wind=0.,innen=None,drauf=None,licht=0.,bank_=True):
    """everything. drauf(c): what's on the belt, before the front of the tunnel is drawn. in the world's numbers"""
    M=himmel(c,ab,t,X);G=Pi(c);c.save();c.translate(-X,0);[kaktus(G,x,GY-34+dy,s) for x,dy,s in((-620,10,1.1),(420,-16,.8),(1960,-10,1.),(2640,14,1.2),(-120,-20,.7))]
    G.fill(poly([(-2000,GY-20),(4200,GY-20),(4200,GY+700),(-2000,GY+700)]),M('#D9D2C6','#D6C2B4','#8A728E'));G.fill(R4(-2000,GY-20,6200,8),M('#F3EEE2','#EADCCB','#A88AA0'));[G.fill(poly([(k*330,GY-12),(k*330+7,GY-12),(k*330-90,GY+300),(k*330-102,GY+300)]),M('#C6BDB0','#C2AC9E','#78627E')) for k in range(-5,13)]
    bude(c,-420,GY-10);bank_ and (laterne(c,2270,GY-6,licht),bank(c,2080,GY+4));tunnel(c,t,laufen,a,wackel=wackel);band(c,laufen*18.);drauf and drauf(c);tunnel(c,t,laufen,a,schaum,wackel,loch,wind,vorn=True,innen=innen);hebel(c,HX,GY+26,heb,hebab,t);c.restore()
# ------------------------------------------------------------------ what drives
def rad_(G,x,y,r,a,neu=1.,stein=0):
    if stein: G.group([(blob([polar((x,y),i*pi/5+a,r*(1.+.08*sin(i*2.7))) for i in range(10)]),'#B0A898')],[(ell(x+r*.3,y+r*.4,r,r),'#8E8678')]);G.group([(ell(x,y,r*.24,r*.24),'#8A6048')]);G.line([polar((x,y),a+.6,r*.4),polar((x,y),a+.9,r*.85)],3.);return
    G.group([(ell(x,y,r,r),'#3E3A46')]);G.group([(ell(x,y,r*.62,r*.62),mixc('#A8623E','#F6EDD6',neu))],lw=2.6);[G.line([(x,y),polar((x,y),a+k*pi/3,r*.56)],3.,mixc('#6B4238','#9A94A8',neu),(1,1),sm=False) for k in range(6)];G.group([(ell(x,y,r*.18,r*.18),'#C9C4D0')],lw=2.2)
def auto(c,x,y,s=1.,neu=0.,t=0,ph=0.,fahrer=None,stein=0,rot_=0.,rauch=True,fa=('#E0503E','#A83A3C'),ab_=0):
    """his car. no roof. neu: 0 as old as he is .. 1 as on the first day. stein: before there were cars. fahrer(c): who sits in it"""
    G=Pi(c,3.6);c.save();c.translate(x,y);c.rotate(math.degrees(rot_));c.scale(s,s);j=(0. if neu>.5 else 2.5*sin(t*1.9))
    if stein:
        [rad_(G,u,-52,56,ph,stein=1) for u in(-160,170)[:1 if ab_ else 2]];G.group([(tube([(-240,-86),(250,-92)],[17,17]),'#9A6A48')],[(tube([(-240,-76),(250,-82)],[8,8]),'#6B4636')]);fahrer and fahrer(c);[G.group([(tube([(-200+k*62,-60),(-206+k*62,-140-10*(k%2))],[16,15]),'#B07C54')],[(tube([(-210+k*62,-60),(-216+k*62,-140)],[8,7]),'#80543E')]) for k in range(5)];G.group([(tube([(-236,-104),(118,-108)],[10,10]),'#8E8678')]);G.group([(blob([(118,-94),(140,-170),(216,-186),(262,-140),(250,-92)]),'#B0A898')],[(blob([(100,-90),(120,-160),(170,-170),(150,-90)]),'#8E8678')]);G.group([(ell(248,-150,17,17),'#F2B93B')]);[G.group([(ell(u,-52,20,20),'#8A6048')]) for u in(-160,170)];c.restore();return
    cl,cd=mixc('#A99C84',fa[0],neu),mixc('#7E735F',fa[1],neu);ch=mixc('#8A6A5A','#F6F1E4',neu);G.group([(blob([(-60,-120,0),(-66,-190),(-30,-196),(0,-120,0)]),mixc('#6B4A3E','#8C5A44',neu))]);fahrer and fahrer(c)
    G.group([(blob([(-256,-70),(-250,-118),(-180,-146),(-96,-140,0),(-70,-112),(56,-112),(84,-144,0),(190,-138),(256,-112),(264,-66),(240,-50),(-240,-50)]),cl)],[(blob([(-300,-40,0),(-300,-86),(-120,-92),(100,-82),(300,-90),(300,-40,0)]),cd),(tube([(-244,-104),(-150,-124),(-100,-112)],[4,6,4]),mixc(cl,'#FFFFFF',.5*neu)),(tube([(96,-126),(190,-122),(240,-104)],[4,6,4]),mixc(cl,'#FFFFFF',.5*neu))])
    if neu<.5: [G.fill(blob([(u,v),(u+18,v-10),(u+34,v+2),(u+20,v+14)]),'#A8623E') for u,v in((-220,-92),(-160,-120),(20,-84),(120,-108),(206,-78))];G.line([(-20,-106),(-6,-90),(-14,-76),(0,-62)],3.);G.line([(150,-134),(164,-118),(156,-104)],2.6)
    G.line([(-66,-108),(-60,-58)],3.);G.line([(66,-110),(60,-58)],3.);G.group([(tube([(-30,-92),(-8,-92)],[5,5]),ch)],lw=2.2);G.group([(poly([(84,-142),(60,-206),(70,-208),(100,-142)]),ch)]);G.group([(poly([(66,-200),(72,-202),(92,-146),(84,-144)]),'#CFE6E8')],lw=2.)
    c.save();c.translate(262,-60);c.rotate(0 if neu>.5 else 12+j);G.group([(rrect(-16,-10,40,20,9),ch)]);c.restore();G.group([(rrect(-284,-70,40,20,9),ch)]);G.group([(ell(246,-108+j*.4,21,21),mixc('#B9A890','#FFF1B8',neu))]);G.group([(ell(246,-108+j*.4,12,12),mixc('#8E8270','#FFFFFF',neu))],lw=2.)
    for u in(-160,166): G.group([(blob([(u-82,-54,0),(u-68,-110),(u,-132),(u+68,-110),(u+82,-54,0),(u+58,-54,0),(u,-104),(u-58,-54,0)]),cd)]);rad_(G,u,-48,50,ph,neu)
    if neu>.5: [G.fill(poly([(u-k,v),(u,v-k*1.6),(u+k,v),(u,v+k*1.6)]),'#FFFFFF') for u,v,k in((-210,-122,10+6*sin(t*.4)),(140,-130,9+6*sin(t*.4+2)))]
    elif rauch: [G.fill(ell(-300-k*24-((t*1.4)%24),-62-k*13-((t*1.4)%24)*.5,10+k*6,9+k*5),'#8C8794',.6-.13*k) for k in range(4)]
    c.restore()
def fliege(c,x,y,t=0,s=1.,spur=None):
    """it's been here all day"""
    G=Pi(c,2.);[G.fill(ell(px,py,2.2,2.2),LI,.5) for i,(px,py) in enumerate(spur or ()) if i%2==0];w=.5+.5*sin(t*2.7);c.save();c.translate(x,y);c.scale(s,s);[G.group([(ell(-3+u,-12-3*w,5,10+3*w,.5*sg),'#E8F2F4')],lw=1.6) for u,sg in((-4,-1),(5,1))];G.group([(ell(0,0,11,8),'#46505E'),(ell(10,-2,7,7),'#D8523E')],lw=2.);c.restore()
def saurierchen(c,x,y,s=1.,t=0,f=1,geht=1,px=.5,froh=0):
    """what a bone looks like when it's new"""
    G=Pi(c,3.2);p=t*.45*geht;c.save();c.translate(x,y);c.scale(s*f,s);y0=-3*abs(sin(p));B='#8FC0A8';BD='#5F9682'
    for u,o,cl in((-40,pi,BD),(34,0.,BD),(-24,0.,B),(50,pi,B)): fx=u+16*cos(p+o)*geht;fy=-max(0,12*sin(p+o))*geht;G.group([(tube([(u,-50+y0),(fx,fy-8)],[17,14]),cl)])
    G.group([(tube([(-160,-96+6*sin(t*.3)),(-110,-70+y0),(-40,-72+y0),(30,-74+y0),(76,-104+y0),(100,-170+y0),(116,-214+y0)],[5,17,44,46,30,17,17]),B)],[(tube([(-160,-80),(-40,-46+y0),(40,-48+y0),(96,-100+y0)],[6,34,34,12]),'#CFE3C4'),(ell(-20,-104+y0,9,7),BD),(ell(14,-108+y0,8,6),BD),(ell(-52,-98+y0,7,6),BD)]);G.group([(blob([(92,-222+y0),(110,-248+y0),(140,-244+y0),(172,-222+y0),(166,-206+y0),(128,-200+y0),(100,-204+y0)]),B)]);auge(G,128,-236+y0,11,13,px,0.,1. if froh or t%50<3 else 0.,.9,B);G.line([(164,-210+y0),(146,-208+y0),(136,-214+y0)],2.6);c.restore()
def bild(G,x,y,s=1.,a=0.):
    """her, in a frame"""
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(rrect(-44,-54,88,108,8),'#F2B93B')],[(R4(10,-60,50,120),'#C9902E')]);p=rrect(-34,-44,68,88,4);G.group([(p,'#CFE0D0')],lw=2.4);G.clip(p,lambda:(c.translate(-56,200),c.scale(.95,.95),chef(c,dict(dame=1,lid=(.3,.3),mund='zu'),3.)));c.restore()
def baby(c,q,t=0,s=1.,**k): c.save();c.scale(s*.62,s*.62);chef(c,{**dict(ks=1.75,head=(40.,-190.),nackt=1,hs=1.15,hy=14.,mund='zu',lid=(0.,0.),pr=1.2,bart=0.),**q},3.6,t,**k);c.restore()
def strauss(G,x,y,a=0.,s=1.,ur=0):
    """flowers for her"""
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s)
    if ur: G.group([(tube([(0,20),(0,-60)],[9,8]),'#6FA06A')]);[G.group([(blob([(0,-56),polar((0,-56),-pi/2+u-.16,90),polar((0,-56),-pi/2+u,150),polar((0,-56),-pi/2+u+.16,90)]),'#4F8F5A')]) for u in(-1.1,-.55,0,.55,1.1)];G.group([(blob([(-40,-70),(-60,-130),(-20,-150),(0,-190),(20,-150),(60,-130),(40,-70),(0,-54)]),'#E87A5A')],[(blob([(-80,-60),(-70,-140),(-20,-150),(-20,-60)]),'#B8503E')]);[G.group([(poly([(u-7,-118),(u+7,-118),(u,-96)]),'#FBF6E8')],lw=2.) for u in(-24,-8,8,24)]
    else: [G.line([(0,10),(u,-46)],4.,'#4F8F5A',(1,1)) for u in(-26,-9,9,26)];[G.group([(ell(u+9*cos(b),v+9*sin(b),8,8),cl) for b in np.arange(0,6.2,1.26)],lw=2.2) or G.group([(ell(u,v,6,6),'#F2B93B')],lw=2.) for u,v,cl in((-28,-56,'#F7B7C8'),(0,-72,'#FBF6E8'),(27,-56,'#D8527A'),(-10,-44,'#D8527A'),(13,-46,'#F7B7C8'))];G.group([(poly([(-30,-34),(30,-34),(8,24),(-8,24)]),'#FBF6E8')],[(poly([(6,-40),(40,-40),(12,30),(4,30)]),'#D6CCB8')])
    c.restore()
if __name__=='__main__':
    def a(c): platz(c,300,10,ab=.1,laufen=1.,a=0.,drauf=lambda c:auto(c,430,GY+4,1.,0.,10,fahrer=lambda c:(c.save(),c.translate(-20,-20),chef(c,dict(lid=(.5,.5))),c.restore())))
    def b(c): platz(c,900,10,ab=.55,laufen=3.,a=1.,schaum=.8,heb=1.,drauf=lambda c:auto(c,1560,GY+4,1.,1.,10));c.save();c.translate(2080-900,GY-20);chef(c,dict(dame=1,hr=(60.,-90.),hl=(50.,-90.)),t=3);c.restore();c.save();c.translate(1560-900,GY-120);baby(c,dict(lid=(.1,.1)),3);c.restore()
    def d(c): platz(c,-100,10,ab=.8,laufen=3.,a=-1.,loch=1.);c.save();c.translate(560,GY+60);c.scale(3.,3.);chef(c,dict(ur=1.,mund='bruell',w=.8,brow=4.,hr=(96.,-150.),hl=(100.,-160.),kl='offen',kr='offen',ar=-.4,al=-.6,head=(80.,-190.),hs=.5),1.8,5);c.restore();auto(c,1400,GY+90,1.,stein=1,fahrer=None)
    def e(c):
        G=Pic(c);G.fill(R4(0,0,1920,1080),'#CFE0D0')
        for x,s,q in((220,1.5,{}),(560,1.5,dict(dame=1)),(900,1.5,dict(tolle=1,head=(50.,-216.),pel=(0.,-96.),lid=(.35,.35),mund='zu')),): c.save();c.translate(x,900);c.scale(s,s);chef(c,q);c.restore()
        c.save();c.translate(1260,900);baby(c,{},3,1.8);c.restore();strauss(Pi(c),1500,880,0,2.);strauss(Pi(c),1750,880,0,1.6,1)
    cv2.imwrite('/tmp/wasch.jpg',np.vstack([np.hstack([board(a),board(b)]),np.hstack([board(d),board(e)])])[::2,::2],[1,92])
