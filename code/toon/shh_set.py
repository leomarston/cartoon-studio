"""shh_set.py: a street at night, a stand with one lantern, the last dumpling, a cook who sleeps. World: ground at y=900. python3 shh_set.py -> /home/claude/test/shh_bg.png (x -500..3100, y -300..1160, twice as big) and /tmp/set.jpg"""
from toon import *
IP='#2B1B45'                                                      # the ink of places: plum
X0,Y0,XW,YH,BS=-500,-300,3600,1460,2.
GY=900.;CT=648.                                                   # the street, the top of the counter
def bricks(G,x,y,w,h,c,n,seed):
    R=random.Random(seed)
    for _ in range(n): a,b=R.uniform(x,x+w-60),R.uniform(y,y+h-20);G.fill(rrect(a,b,R.uniform(34,70),R.uniform(10,18),4),c,.55)
def roof(G,x0,x1,y,h=66,over=40,c='#4A3D86',cd='#392D6C',cl='#6152A6'):
    G.group([(blob([(x0-over,y,0),(x0+30,y-h,0),(x1-30,y-h,0),(x1+over,y,0),(x1+over-6,y+18),(x0-over+6,y+18)]),c)],[(poly([(x0-over,y+2),(x1+over,y+2),(x1+over,y+30),(x0-over,y+30)]),cd)]+[(tube([(lerp(x0+30,x1-30,u),y-h),(lerp(x0-over,x1+over,u),y+4)],[3,3],False),cd) for u in np.linspace(.04,.96,int((x1-x0)/52))]+[(rrect(x0+30,y-h,x1-x0-60,10,4),cl)],lw=4.,ink=IP)
def window(G,x,y,w,h,on=True):
    a='#FFC65C' if on else '#4C3F86';G.group([(rrect(x,y,w,h,8),a)],[(poly([(x,y+h*.62),(x+w,y+h*.40),(x+w,y+h),(x,y+h)]),'#F09A3E' if on else '#3F3374')],lw=4.,ink=IP);G.line([(x+w/2,y),(x+w/2,y+h)],5.,IP,(1,1));G.line([(x,y+h/2),(x+w,y+h/2)],5.,IP,(1,1))
def house(G,x0,x1,y,c,cd,seed,win=()):
    G.group([(poly([(x0,y),(x1,y),(x1,GY-28),(x0,GY-28)]),c)],[(poly([(x0,y),(x1,y),(x1,y+46),(x0,y+46)]),cd),(poly([(x1-60,y),(x1,y),(x1,GY),(x1-110,GY)]),cd)],lw=4.,ink=IP);bricks(G,x0+20,y+80,x1-x0-150,GY-y-160,cd,int((x1-x0)/34),seed)
    for q in win: window(G,*q)
    roof(G,x0,x1,y)
def place(c):
    G=Pic(c,4.,(0,0),IP);R=random.Random(4)
    # sky in flat bands, a moon that's too big
    G.fill(poly([(-600,-400),(3300,-400),(3300,1300),(-600,1300)]),'#2F2A6B')
    for y,cl in((-300,'#2F2A6B'),(-40,'#3B3380'),(140,'#4B3E94'),(300,'#6049A2'),(430,'#7D57AC')): G.fill(blob([(-560,y+R.uniform(-14,14),0),(200,y+26),(900,y-18),(1700,y+22),(2500,y-14),(3200,y+10,0),(3200,1200,0),(-560,1200,0)]),cl)
    G.fill(ell(820,60,214,214),'#8468B8',.55);G.fill(ell(820,60,172,172),'#FFF0BE');[G.fill(ell(820+a,60+b,r,r*.9),'#F2DA98') for a,b,r in((-60,-50,34),(50,20,46),(-30,80,22),(88,-70,18))]
    for i in range(46): x,y=R.uniform(-480,3080),R.uniform(-280,280);hypot(x-820,y-60)>240 and G.fill(ell(x,y,R.uniform(2,4.6),R.uniform(2,4.6)),'#E9E2FF',.9)
    for x,y,s in((250,170,1.),(1430,-60,1.25),(2380,120,1.1)): G.fill(blob([(x-190*s,y+24*s,0),(x-130*s,y-14*s),(x-50*s,y-2*s),(x+10*s,y-40*s),(x+90*s,y-8*s),(x+170*s,y+4*s),(x+220*s,y+24*s,0)]),'#8C74C4',.8)
    # roofs far away
    P=[(-560,560)];x=-560
    while x<3200: w=R.uniform(110,230);h=R.uniform(370,470);P+=[(x+14,h+40),(x+w*.5,h),(x+w-14,h+40),(x+w,h+90)];x+=w
    G.fill(poly(P+[(3200,1000),(-560,1000)]),'#52429A');P=[(-560,640)];x=-600
    while x<3200: w=R.uniform(160,320);h=R.uniform(450,560);P+=[(x+10,h+56),(x+w*.3,h),(x+w*.7,h),(x+w-10,h+56),(x+w,h+100)];x+=w
    G.fill(poly(P+[(3200,1000),(-560,1000)]),'#45378A')
    for _ in range(22): x,y=R.uniform(-480,3080),R.uniform(620,740);G.fill(rrect(x,y,16,22,3),'#F2A94E',.9)
    # houses of this street
    house(G,-540,-40,250,'#7E63B4','#6A50A0',1,[(-420,400,110,130,True),(-230,400,110,130,False)]);house(G,-20,560,330,'#8F6FBE','#7A5CAC',2,[(90,470,120,130,False),(320,470,120,130,True)]);house(G,2480,3180,280,'#7E63B4','#6A50A0',3,[(2700,420,120,140,True),(2940,420,120,140,False)])
    G.group([(poly([(560,520),(2480,520),(2480,GY-28),(560,GY-28)]),'#A684CC')],[(poly([(560,520),(2480,520),(2480,560),(560,560)]),'#8B69B8')],lw=4.,ink=IP);bricks(G,590,590,1860,250,'#8F6FBE',64,7);G.group([(rrect(540,498,1960,30,6),'#5A4A9A')],[(rrect(540,514,1960,20,4),'#46388A')],lw=4.,ink=IP)
    # the street
    G.fill(poly([(-560,GY-30),(3200,GY-30),(3200,1200),(-560,1200)]),'#8E6BB2');G.fill(blob([(-560,GY-30,0),(3200,GY-30,0),(3200,GY-6,0),(1200,GY-10),(-560,GY-2,0)]),'#6F519A');G.line([(-560,GY-30),(3200,GY-30)],5.,IP,(1,1),sm=False)
    for r,(y,h) in enumerate(((GY+4,20),(GY+40,28),(GY+88,38),(GY+150,50),(GY+226,60))):
        x=-560-R.uniform(0,90)
        while x<3200:
            w=R.uniform(90,170)*(1+.22*r);R.random()<.62 and G.fill(rrect(x+8,y,w-16,h,h*.42),R.choice(('#9D7ABF','#7F5EA8','#A885C6')),.75);x+=w
    # the lantern's light: one flat warm shape on the wall, one on the ground
    G.fill(blob([(1230,560,0),(2330,560,0),(2440,GY-30,0),(1080,GY-30,0)]),'#F0A874',.50);G.fill(ell(1760,GY+90,900,128),'#F7B87E',.62);G.fill(ell(1760,GY+90,650,86),'#FFD49A',.50)
    # crates and a barrel, left of the stand
    def crate(x,y,s): G.group([(rrect(x,y-s,s,s,6),'#B9794A')],[(rrect(x,y-s,s,s*.16,3),'#D9995E'),(rrect(x,y-s*.16,s,s*.16,3),'#94592F'),(tube([(x+8,y-s*.18),(x+s-8,y-s*.82)],[8,8],False),'#94592F')],lw=5.,ink=IP);[G.line([(x+4,y-s*k),(x+s-4,y-s*k)],3.6,IP,(1,1)) for k in(.18,.84)]
    G.fill(ell(1130,GY+6,150,18),'#4B3478',.5);crate(1010,GY,112);crate(1130,GY,146)
    # the stand
    G.fill(ell(1790,GY+4,470,26),'#4B3478',.5)
    for x in(1376,2204): G.group([(rrect(x-13,196,26,GY-196,6),'#A3603A')],[(rrect(x+2,196,14,GY-196,3),'#7C4327')],lw=5.,ink=IP)
    G.group([(poly([(1392,CT+14),(2188,CT+14),(2188,GY-6),(1392,GY-6)]),'#C97B45')],[(poly([(1392,CT+14),(2188,CT+14),(2188,CT+46),(1392,CT+46)]),'#8E4F2B')]+[(rrect(x,CT+14,7,300,2),'#A35F34') for x in range(1476,2188,99)],lw=5.,ink=IP)
    G.group([(rrect(1346,CT,888,24,8),'#E9A868')],[(rrect(1346,CT+13,888,14,4),'#BF7D45')],lw=5.,ink=IP)
    # awning
    n=10;x0,x1=1330,2250;w=(x1-x0)/n;al=[]
    for i in range(n): a,b=x0+i*w,x0+(i+1)*w;ta,tb=1400+i*(2180-1400)/n,1400+(i+1)*(2180-1400)/n;al.append((blob([(ta,150,0),(tb,150,0),(b,268,0),(b-4,300),((a+b)/2,318),(a+4,300),(a,268,0)]),'#E9503A' if i%2==0 else '#FFF1DC'))
    G.group(al,[(poly([(1300,262),(2290,262),(2290,330),(1300,330)]),'#7A2A5A',.28),(poly([(1390,150),(2190,150),(2196,168),(1384,168)]),'#FFFFFF',.30)],lw=5.,ink=IP);G.line([(x0,268),(x1,268)],4.,IP,(1,1))
    for i in range(1,n): G.line([(1400+i*78,150),(x0+i*w,268),(x0+i*w,300)],3.6,IP,(.6,.8),sm=False)
def lantern(c,x=1500.,y=300.,a=0.,lw=5.):
    """hangs from the beam"""
    G=Pic(c,lw);c.save();c.translate(x,y);c.rotate(math.degrees(a));G.line([(0,0),(0,46)],5.,taper=(1,1));G.group([(rrect(-22,40,44,14,5),'#4A2B3E'),(rrect(-20,148,40,14,5),'#4A2B3E')]);b=blob([(-24,54,0),(-50,76),(-56,101),(-50,126),(-24,148,0),(24,148,0),(50,126),(56,101),(50,76),(24,54,0)]);G.group([(b,'#FFB347')],[(blob([(-14,54),(-26,101),(-14,148),(14,148),(26,101),(14,54)]),'#FFE9A8'),(poly([(26,50),(70,50),(70,150),(30,150),(44,101)]),'#EE8A3A')]);[G.line([(-52+abs(k)*.2,101+k),(0,101+k+7),(52-abs(k)*.2,101+k)],3.,'#C8642E',(1,1)) for k in(-24,0,24)];G.line([(0,162),(0,186)],5.,'#E9503A',(1,.6));c.restore()
def dumpling(c,x,y,s=1.,r=0.,lw=5.,bite=0.):
    G=Pic(c,lw);c.save();c.translate(x,y);c.rotate(math.degrees(r));c.scale(s,s);b=blob([(-44,0),(-50,-16),(-38,-38),(-14,-50),(0,-60,0),(14,-50),(38,-38),(50,-16),(44,0),(0,4)])
    if bite: b=skia.Op(b,blob([(60,-70,0),(60,20,0),(12,20),(22,2),(8,-10),(20,-24),(6,-38),(20,-52),(16,-70,0)]),skia.PathOp.kDifference_PathOp)
    G.group([(b,'#FFF6E4')],[(blob([(-60,-12),(-20,-4),(30,-10),(60,-30),(60,20,0),(-60,20,0)]),'#EBCFAF'),(ell(-20,-32,9,6,-.5),'#FFFFFF')]);[G.line([(k*.25,-55),(k*.7,-44),(k,-30)],3.2,'#C99B74',(.8,.2)) for k in(-26,-9,9,26)] if not bite else [G.line([(k*.25,-55),(k*.7,-44),(k,-30)],3.2,'#C99B74',(.8,.2)) for k in(-26,-9)];bite and G.fill(ell(14,-18,9,13),'#B9683C');c.restore()
def plate(c,x,y,lw=5.): G=Pic(c,lw);G.group([(blob([(x-66,y-9),(x-40,y-13),(x+40,y-13),(x+66,y-9),(x+36,y+2),(x+26,y+4,0),(x-26,y+4,0),(x-36,y+2)]),'#7FC4D8')],[(blob([(x-70,y-4),(x,y-2),(x+70,y-6),(x+70,y+10,0),(x-70,y+10,0)]),'#4E96B4')])
def basket(c,x,y,a=0.,lid=False,lw=5.,s=1.):
    """a steamer, one storey. (x,y): middle of its underside"""
    G=Pic(c,lw);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s)
    if lid: G.group([(ell(0,-44,11,9),'#A3603A'),(blob([(-72,0,0),(-62,-24),(-20,-38),(20,-38),(62,-24),(72,0,0)]),'#E3B06A')],[(blob([(-80,-2),(0,-10),(80,-14),(80,10,0),(-80,10,0)]),'#B97F42')]);[G.line([(-44+k*22,-28),(-48+k*24,-4)],3.,'#9A6330',(.6,.6)) for k in range(5)]
    else: G.group([(rrect(-70,-46,140,46,7),'#E3B06A')],[(rrect(-70,-16,140,20,3),'#B97F42'),(rrect(-70,-46,140,9,3),'#F6D092')]);G.line([(-68,-30),(68,-30)],3.4,'#9A6330',(1,1));G.line([(-68,-14),(68,-14)],3.4,'#9A6330',(1,1))
    c.restore()
def steam(c,x,y,t,s=1.,n=3,seed=0):
    G=Pic(c,4.)
    for i in range(n):
        u=((t*.013+i/n+seed*.37)%1.);h=u*150*s;w=15*s*sin(u*3.1);k=sin(u*7+i*2)*18*s;p=blob([(x+k-w,y-h),(x+k-w*.6,y-h-20*s),(x+k+w*.4,y-h-30*s),(x+k+w,y-h-8*s),(x+k+w*.5,y-h+16*s),(x+k-w*.5,y-h+14*s)]);w>2 and G.fill(p,'#FFF6E4',.62*(1-u*.6))
# ------------------------------------------------------------------ the cook
CSK,CSD='#F2B389','#D98B66';CT_,CTD='#2F9C95','#1F7078';AP,APD='#FFF6E8','#D9CDE0'
C0=dict(at=(2330.,900.),breath=0.,bubble=0.,lid=1.,px=0.,py=0.,tilt=.10,nod=0.,mouth=0.,smile=0.,hat=0.,arm=0.,hand=(-150.,-250.),kind='sanft',hold=None,jolt=0.)
def cook(c,q,lw=6.5,lint=None,t=0):
    """he sits on a barrel that's too small. (at): the ground under him. breath 0..1; arm 0: asleep, on his belly, 1: reaches for `hand`"""
    q={**C0,**q};G=Pic(c,lw);x,y=q['at'];b=q['breath'];c.save();c.translate(x,y-q['jolt'])
    G.group([(rrect(-120,-118,240,118,14),'#A3603A')],[(rrect(-120,-118,240,20,6),'#C97B45'),(rrect(40,-118,90,118,6),'#7C4327'),(rrect(-124,-86,248,13,3),'#5A3048'),(rrect(-124,-36,248,13,3),'#5A3048')])
    # legs: hang down left and right of it
    for sg in(1,-1): h=(sg*96,-128);k=(sg*176,-104);f=(sg*182,-36);G.group([(tube([h,k,f],[56,44,29]),'#4B4F8F' if sg<0 else '#3E417C'),(blob([(f[0]-40,0,0),(f[0]-42,-26),(f[0]-10,-42),(f[0]+26,-34),(f[0]+44,-12),(f[0]+42,0,0)] if sg>0 else [(f[0]+40,0,0),(f[0]+42,-26),(f[0]+10,-42),(f[0]-26,-34),(f[0]-44,-12),(f[0]-42,0,0)]),'#7C4327')],[(tube([(k[0]+sg*26,k[1]-20),(k[0]+sg*24,k[1]+60)],[20,18]),'#33366A')])
    w=1+.045*b;hh=1+.02*b;B=lambda L:blob([(p[0]*w,-120+(p[1]+120)*hh)+tuple(p[2:]) for p in L]);bd=B([(-96,-420),(-150,-360),(-196,-250),(-190,-150),(-130,-104),(0,-94),(130,-104),(190,-150),(196,-250),(150,-360),(96,-420),(0,-440)])
    G.group([(bd,CT_)],[(B([(60,-460,0),(240,-460,0),(240,-60,0),(40,-60,0),(130,-160),(150,-280),(110,-380)]),CTD),(B([(-92,-330,0),(92,-330,0),(150,-240),(150,-60,0),(-150,-60,0),(-150,-240)]),AP),(B([(60,-330,0),(92,-330,0),(170,-240),(170,-60,0),(56,-60,0),(108,-170),(104,-270)]),APD)])
    [G.line([(sg*92*w,-120-210*hh),(sg*84,-430)],9.,'#D9CDE0',(1,1)) for sg in(-1,1)];G.line([(-150*w,-168),(0,-152),(150*w,-168)],4.,'#B9A9CC',(.5,.5))
    # far arm on the belly
    S1,S2=(-140*w,-352*hh),(140*w,-352*hh);hy=-232-14*b
    def arm(S,h,sg,a,kind,near,l=118):
        e,wr,g=ik(S,h,l,l-14,sg,1.15);lint and lint.bone(t,'cook arm',g,1.15);m=(lerp(e[0],wr[0],.12),lerp(e[1],wr[1],.12));aa=atan2(wr[1]-e[1],wr[0]-e[0])+a;G.group([(p,CSK) for p in handp(wr,aa,kind,1.75,-sg)]+[(tube([S,e,wr],[46,38,27]),CSK),(tube([S,(lerp(S[0],e[0],.6),lerp(S[1],e[1],.6)),m],[50,46,43]),CT_ if near else CTD)],[(tube([(S[0]-26,S[1]+46),(e[0]-14,e[1]+48)],[34,32]),CTD)] if near else [],root=[(S[0],S[1],50)]);return wr
    arm(S2,(-58.*w,hy+34),-1,.15,'sanft',False)
    # head
    hx,hy_=0.+q['tilt']*90,-452+q['nod']*30-6*b;c.save();c.translate(hx,hy_);c.rotate(math.degrees(q['tilt']))
    hd=blob([(-104,-20),(-100,-84),(-56,-124),(0,-132),(56,-124),(100,-84),(104,-20),(90,34),(46,64),(0,70),(-46,64),(-90,34)]);G.group([(ell(-108,-28,22,28),CSK),(ell(108,-28,22,28),CSD),(hd,CSK)],[(blob([(30,-150,0),(140,-150,0),(140,90,0),(-10,90,0),(60,40),(76,-30),(60,-100)]),CSD)])
    L=q['lid']
    for sg in(-1,1):
        ex,ey=sg*40,-36
        if L>=.97: G.line([(ex-24,ey-2),(ex,ey+9),(ex+24,ey-2)],7.,taper=(.5,.5))
        else:
            e=ell(ex,ey,25,29);G.fill(e,'#FFFFFF');G.clip(e,lambda:(G.fill(ell(ex+q['px']*13,ey+q['py']*14,8.5,9.5),INK),G.fill(poly([(ex-40,ey-60),(ex+40,ey-60),(ex+40,ey-29+58*L),(ex-40,ey-29+58*L)]),CSK),G.line([(ex-30,ey-29+58*L),(ex+30,ey-29+58*L)],6.,taper=(1,1))));c.drawPath(e,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=4.4))
        G.line([(ex-28,ey-44-(1-min(1,L))*14),(ex,ey-56-(1-min(1,L))*14),(ex+28,ey-46-(1-min(1,L))*14)],12.,'#3A2A44',(.5,.5))
    if q['mouth']>.03: m=q['mouth'];G.group([(blob([(-24,34),(0,28),(24,34),(20,40+26*m),(0,46+32*m),(-20,40+26*m)]),'#6A2438')],lw=4.)
    ms=blob([(0,8,0),(-26,2),(-62,16),(-96,8,0),(-84,36),(-48,46),(-12,34),(0,22,0),(12,34),(48,46),(84,36),(96,8,0),(62,16),(26,2)]);G.group([(move(ms,0,q['mouth']*-4+(-3*b),0,1,1-.12*q['smile']),'#3A2A44')],[(blob([(-90,20),(-50,24),(-12,14),(0,18),(12,14),(50,24),(90,20),(90,60,0),(-90,60,0)]),'#281B33')]);G.group([(ell(0,-2,24,19),'#E98E6C')],[(ell(-7,-8,7,5),'#FFC9A8')])
    # a hat that has given up
    h=q['hat'];fl=8*b+h;G.group([(blob([(-86,-96,0),(-128,-150-fl),(-104,-204-fl),(-44,-214-fl),(10,-236-fl),(76,-214-fl),(120,-196-fl*.5),(134,-140),(86,-96,0)]),AP),(rrect(-92,-118,184,38,10),AP)],[(blob([(30,-250,0),(160,-250,0),(160,-80,0),(40,-80,0),(80,-130),(70,-190)]),APD),(rrect(-94,-90,188,14,4),APD)]);[G.line([(k,-122),(k*1.12,-160-fl*.5)],3.6,'#B9A9CC',(.8,.2)) for k in(-52,-6,44)]
    if q['bubble']>.02: r=10+44*q['bubble'];bx,by=-20-r*.8,6+r*.62;G.group([(ell(bx,by,r,r*.96),'#BFE6F5')],[(ell(bx+r*.2,by+r*.25,r*.95,r*.9),'#8FCBE6',.75),(ell(bx-r*.36,by-r*.38,r*.2,r*.14,-.6),'#FFFFFF')],lw=4.)
    c.restore()
    a=q['arm']
    if a=='away': c.restore();return (x-140*w,y-352*hh)
    rest=(64.*w,hy+6);H_=(lerp(rest[0],q['hand'][0],a),lerp(rest[1],q['hand'][1],a));wr=arm(S1,H_,1,lerp(-.15,0.,a),q['kind'] if a>.5 else 'sanft',True,118 if a<.01 else 150)
    if q['hold']: q['hold'](c,wr)
    c.restore();return (x+wr[0],y+wr[1])
def bgpic():
    S=skia.Surface(int(XW*BS),int(YH*BS));c=S.getCanvas();c.scale(BS,BS);c.translate(-X0,-Y0);place(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3]
if __name__=='__main__':
    b=bgpic();cv2.imwrite('/home/claude/test/shh_bg.png',b)
    from shh_cast import ninja,frog
    S=skia.Surface(XW,YH);c=S.getCanvas();c.drawImage(skia.Image.fromarray(cv2.cvtColor(cv2.resize(b,(XW,YH),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2BGRA),colorType=skia.kBGRA_8888_ColorType),0,0);c.translate(-X0,-Y0)
    lantern(c,1500,300,.05);[basket(c,2060+3*(i%2),CT-46*i) for i in range(4)];basket(c,2060,CT-46*4,0,True);plate(c,1700,CT);dumpling(c,1700,CT-10,1.);steam(c,1700,CT-70,30);cook(c,dict(breath=.6,bubble=.8,at=(2420.,930.)));c.save();c.translate(560,940);frog(c,{});c.restore();c.save();c.translate(1000,950);ninja(c,{});c.restore()
    cv2.imwrite('/tmp/set.jpg',S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],[1,90])
