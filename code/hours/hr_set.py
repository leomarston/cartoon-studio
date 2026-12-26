"""hr_set.py: the museum at night, and what hangs in it. Painted without lines, as if a lamp stood in every room; the night comes on top.
python3 hr_set.py -> /tmp/hr_set.jpg"""
from hr_cast import *
FL=900.
def brush(a,amt=.02,seed=1):
    r=np.random.RandomState(seed);h,w=a.shape[:2];n=r.randn(h//4+1,w//4+1).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),11,sigmaY=2.2)+.35*cv2.GaussianBlur(n,(0,0),3.,sigmaY=3.);n/=n.std();n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);g=r.randn(h,w).astype(np.float32)*.35;k=np.clip((1+amt*(n*.6+g))*128,0,255).astype(np.uint8);return cv2.multiply(a,cv2.merge([k]*3),scale=1/128.)
def bitmap(f,x0,y0,w,h,s=1.,amt=.025,seed=1,al=False):
    S=skia.Surface(int(w*s),int(h*s));c=S.getCanvas();c.clear(0);c.scale(s,s);c.translate(-x0,-y0);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);b=brush(a[...,:3],amt,seed);return np.dstack([np.minimum(b,a[...,3:]),a[...,3]]) if al else b
R4=lambda c,x,y,w,h,cl,a=1.:F(c,rrect(x,y,w,h,0),cl,a)
GD,GDD,GDL='#D9A441','#96662F','#F7DD8E'
def frame_(c,x,y,w,h,f=None,b=26.,k=0):
    """a gilded frame with a picture in it. (x,y): the picture's corner"""
    R4(c,x-b+10,y-b+14,w+2*b,h+2*b,'#1C1030',.35);R4(c,x-b,y-b,w+2*b,h+2*b,GD);F(c,poly([(x-b,y-b),(x+w+b,y-b),(x+w,y),(x,y)]),GDL);F(c,poly([(x+w+b,y-b),(x+w+b,y+h+b),(x+w,y+h),(x+w,y)]),GDD);F(c,poly([(x-b,y+h+b),(x+w+b,y+h+b),(x+w,y+h),(x,y+h)]),mixc(GD,GDD,.6))
    for i in range(int(w/38)): F(c,ell(x+19+i*38+(w%38)/2.,y-b/2,8,6),GD);F(c,ell(x+19+i*38+(w%38)/2.,y+h+b/2,8,6),GDD)
    for i in range(int(h/38)): F(c,ell(x-b/2,y+19+i*38+(h%38)/2.,6,8),GDD);F(c,ell(x+w+b/2,y+19+i*38+(h%38)/2.,6,8),'#7A4F2A')
    for a,b_ in((x-b*.5,y-b*.5),(x+w+b*.5,y-b*.5),(x-b*.5,y+h+b*.5),(x+w+b*.5,y+h+b*.5)): F(c,ell(a,b_,b*.72,b*.72),GD);F(c,ell(a-3,b_-3,b*.34,b*.34),GDL)
    if f: c.save();c.clipRect(skia.Rect.MakeXYWH(x,y,w,h));c.translate(x,y);f(c,w,h);c.restore()
    else: R4(c,x,y,w,h,'#4B3A5E')
# ------------------------------------------------------------------ the pictures (each is 1600 x 900 inside)
def scaled(g): return lambda c,w,h:(c.save(),c.scale(w/1600.,h/900.),g(c),c.restore())
def medieval(c):
    R4(c,0,0,1600,900,'#E2B24A');R=random.Random(3);[F(c,ell(x*80+(40 if y%2 else 0),y*80+20,5,5),'#F3D27C') for x in range(21) for y in range(9)]
    for x,cl in((180,'#B8503E'),(1260,'#5E7A8C')):
        for i,(dx,w,h) in enumerate(((0,110,330),(90,150,250),(230,110,360))): R4(c,x+dx,560-h,w,h+40,cl);[R4(c,x+dx+j*(w/4.)+3,560-h-24,w/7.,26,cl) for j in range(4)];F(c,poly([(x+dx-10,560-h-20),(x+dx+w/2,560-h-150),(x+dx+w+10,560-h-20)]),'#3E5B8A') if i!=1 else None;[R4(c,x+dx+w/2-9,560-h+60+j*80,18,34,'#3A2438') for j in range(3)]
    F(c,blob([(-50,640,0),(200,560),(480,620),(800,540),(1120,620),(1400,560),(1660,640,0),(1660,950,0),(-50,950,0)]),'#6E8F4C');F(c,blob([(-50,760,0),(300,700),(700,770),(1100,700),(1660,770,0),(1660,950,0),(-50,950,0)]),'#4F7340')
    for i in range(26): x,y=R.uniform(0,1600),R.uniform(780,890);[F(c,ell(x+8*cos(k*1.26),y+8*sin(k*1.26),6,6),('#F6EBC8','#D8566A')[i%2]) for k in range(5)];F(c,ell(x,y,4,4),'#E2B24A')
    for x in(620,980): ln(c,[(x,600),(x,470)],12,'#7A4A34');[F(c,ell(x+dx,440+dy,44,40),'#4F7340') for dx,dy in((-34,10),(34,10),(0,-30))];[F(c,ell(x+dx,440+dy,9,9),'#D8463E') for dx,dy in((-34,0),(20,20),(4,-36),(40,-6),(-8,14))]
def cubist(c):
    R4(c,0,0,1600,900,'#8A7A62');R=random.Random(8);P=['#A9936F','#6C6A5E','#4F5A66','#C2A77C','#7C5F4C','#8F9A94','#B8866A','#5C4A52']
    for i in range(70): x,y=R.uniform(-60,1660),R.uniform(-60,960);n=R.choice((3,4));r=R.uniform(90,240);a=R.uniform(0,6.3);F(c,poly([polar((x,y),a+k*2*pi/n+R.uniform(-.4,.4),r*R.uniform(.6,1.1)) for k in range(n)]),R.choice(P),.9)
    for i in range(24): a=(R.uniform(0,1600),R.uniform(0,900));ln(c,[a,(a[0]+R.uniform(-420,420),a[1]+R.uniform(-420,420))],5,'#2E2630',.8)
    R4(c,0,740,1600,160,'#5C4A42',.55)
def dotsbg(c):
    R4(c,0,0,1600,900,'#F2C27A');R4(c,0,0,1600,420,'#F6B48E');F(c,ell(1180,360,130,130),'#FFE9A8');R4(c,0,400,1600,190,'#6FA8D0');F(c,poly([(1080,400),(1280,400),(1340,590),(1010,590)]),'#FBD9A0');F(c,blob([(-40,400,0),(200,340),(460,392),(640,400,0),(640,420,0),(-40,420,0)]),'#8C7AB8');R4(c,0,585,1600,320,'#8FBF6A');F(c,blob([(-40,760,0),(500,700),(1100,770),(1640,720,0),(1640,920,0),(-40,920,0)]),'#5E9A5C')
    for x,s in((210,1.),(1460,1.2)): ln(c,[(x,740),(x,420)],26*s,'#7A4E5E');[F(c,ell(x+dx*s,330+dy*s,130*s,100*s),cl) for dx,dy,cl in((-60,20,'#4F8A5A'),(60,30,'#3F7A56'),(0,-50,'#7AB05E'))]
    F(c,poly([(600,470),(760,470),(730,500),(630,500)]),'#FBEBCB');F(c,poly([(684,464),(684,330),(770,464)]),'#FFFFFF')
def wave(c,t=0):
    R4(c,0,0,1600,900,'#F0E2C2');F(c,poly([(860,520),(1100,330),(1340,520)]),'#7C93B0');F(c,poly([(1040,378),(1100,330),(1160,378),(1130,396),(1100,380),(1070,398)]),'#FBF6E6');R4(c,0,500,1600,400,'#3F6EA0')
    for i in range(9): y=540+i*42;crv(c,[(-40,y),(300,y-16+8*sin(t*.1+i)),(700,y+12),(1100,y-14),(1660,y+6)],7,'#8FB4CC',.8)
    d=14*sin(t*.12);W=blob([(-60,900,0),(-60,300),(60,120+d),(260,20+d),(470,50+d),(600,170+d),(560,250+d,0),(470,190+d),(360,200+d),(300,330),(330,520),(470,700),(760,820),(1000,900,0)]);F(c,W,'#24497C');inside(c,W,lambda:[crv(c,[(-60+i*46,900),(-20+i*44,520),(80+i*46,230+d+i*18),(260+i*44,110+d+i*22),(520+i*30,170+d+i*26)],13,'#8FB4CC') for i in range(6)])
    R=random.Random(4);[F(c,ell(x+R.uniform(-26,26),y+d+R.uniform(-22,22),q,q),'#FBF6E6') for x,y in((60,130),(150,70),(260,30),(370,34),(470,60),(550,120),(600,190),(570,250),(500,210)) for q in(26,18,12,8)];[F(c,ell(620+i*26,250+d+34*sin(i*2.)+i*14,8,8),'#FBF6E6') for i in range(8)]
def pop(c,k=0):
    for i,(a,b) in enumerate((('#F7D23E','#F2B01E'),('#EF5AA0','#D93A84'),('#4FC3E8','#2A9ED0'),('#8FD65A','#66B83A'))[k:k+1] or (('#F7D23E','#F2B01E'),)): R4(c,0,0,1600,900,a);[F(c,ell(x*44+(22 if y%2 else 0),y*38,11,11),b) for x in range(38) for y in range(25)]
def grid(c):
    R4(c,0,0,1600,900,'#F4F0E4')
    for x,y,w,h,cl in((0,0,300,240,'#D8402F'),(1180,0,420,160,'#F2C832'),(0,640,160,260,'#2B4FA0'),(1360,640,240,260,'#D8402F'),(300,700,240,200,'#F2C832'),(860,0,320,160,'#E4DFD0'),(540,520,320,180,'#E4DFD0'),(1180,420,180,220,'#2B4FA0')): R4(c,x,y,w,h,cl)
    for x in(160,300,540,860,1180,1360): R4(c,x-9,0,18,900,'#17131C')
    for y in(160,240,420,640,700): R4(c,0,y-9,1600,18,'#17131C')
def still(c,cheese=True,mice=0,wink=0.,t=0):
    """dinner for somebody, three hundred years ago"""
    R4(c,0,0,1600,900,'#4A3340');F(c,poly([(0,0),(760,0),(1200,900),(0,900)]),'#5E4148');F(c,blob([(-40,560,0),(1640,560,0),(1640,940,0),(-40,940,0)]),'#8A4A3A');F(c,blob([(-40,560,0),(1640,560,0),(1640,610,0),(-40,610,0)]),'#B0664A')
    F(c,blob([(120,560,0),(1000,560,0),(960,700),(900,920,0),(740,760),(560,930,0),(420,740),(240,900,0),(160,700)]),'#E9DCC4');F(c,blob([(420,740),(560,930,0),(740,760),(700,620),(560,700),(460,620)]),'#BFA998')
    J=blob([(230,560,0),(180,420),(240,300),(250,210,0),(350,210,0),(360,300),(420,420),(370,560,0)]);F(c,J,'#3F6E8A');inside(c,J,lambda:(F(c,ell(390,420,90,200),'#27485F'),F(c,ell(230,360,20,70),'#9CC7D4')));c.drawPath(tube([(352,250),(450,270),(440,380),(396,410)],[13,13,13,13]),skia.Paint(AntiAlias=True,Color=col('#3F6E8A')))
    [F(c,ell(1180+dx,520+dy,42,40),'#6A3A6E') or F(c,ell(1170+dx,508+dy,12,10),'#C08AC0') for dx,dy in((0,0),(70,6),(140,0),(36,-52),(106,-52),(70,-100),(34,44),(106,46),(172,-46))];crv(c,[(1250,410),(1262,340),(1320,320)],10,'#6E8F4C')
    F(c,ell(520,526,64,58),'#D8663A');F(c,ell(500,506,18,14),'#F6B07A');F(c,ell(440,542,46,42),'#C94A3E')
    R4(c,640,552,420,20,'#C9A05A');F(c,ell(850,574,230,16),'#7A3E36',.6)
    if cheese:
        F(c,poly([(660,552),(1010,552),(1010,390),(660,470)]),'#F2C24A');F(c,poly([(660,470),(1010,390),(900,350),(700,420)]),'#FBE08A');[F(c,ell(x,y,r,r*.9),'#C98F2E') for x,y,r in((740,510,20),(830,470,28),(920,510,22),(960,440,16),(800,530,12))];F(c,poly([(985,552),(1010,552),(1010,390),(985,396)]),'#C98F2E')
    else: F(c,blob([(690,552,0),(690,520),(760,470),(860,430),(980,420),(1000,552,0)]),'#5E4148',.0)
    for i in range(mice):
        x,y,f,cl=((700,552,1,0),(800,552,1,1),(905,552,-1,2),(1000,552,-1,0),(760,500,1,2),(860,498,-1,1),(950,500,-1,0),(812,452,1,0),(905,450,-1,2),(860,406,1,1))[i];mouse(c,x,y,.95,f,0,fat=1.,lid=1. if not(i==9 and wink) else 0.,happy=1. if i!=9 else 0.,cl=cl,look=(0.,0.))
    F(c,ell(1080,560,60,10),'#7A3E36',.5);F(c,blob([(1040,560,0),(1036,470),(1010,400),(1030,360,0),(1130,360,0),(1150,400),(1120,470),(1118,560,0)]),'#C9A86A',.0)
ARTS=[medieval,cubist,dotsbg,wave,lambda c:pop(c,0),grid]
# ------------------------------------------------------------------ rooms
WLa,WLb,WLc='#8E4F5E','#7A4054','#A6616C';WO,WOD,WOL='#6B4038','#4C2B32','#8C5A48'
def damask(c,x0,x1,y0,y1):
    for i in range(int((x1-x0)/90)+1):
        for j in range(int((y1-y0)/100)+1): x,y=x0+i*90+(45 if j%2 else 0),y0+j*100;F(c,blob([(x,y-26,0),(x+15,y-4),(x,y+26,0),(x-15,y-4)]),WLc,.35);F(c,ell(x-20,y+20,6,9,.5),WLc,.3);F(c,ell(x+20,y+20,6,9,-.5),WLc,.3)
def floor_(c,x0,x1,vx=960.,cl=('#C9A98C','#8A5E5A')):
    R4(c,x0,FL-110,x1-x0,700,cl[0]);Y=[FL-110,FL-72,FL-20,FL+56,FL+170,FL+330,FL+560]
    for j in range(len(Y)-1):
        for i in range(-60,60):
            if (i+j)%2:
                a,b=Y[j]-(FL-420),Y[j+1]-(FL-420);k=.36;F(c,poly([(vx+i*a*k*1.,Y[j]),(vx+(i+1)*a*k,Y[j]),(vx+(i+1)*b*k,Y[j+1]),(vx+i*b*k,Y[j+1])]),cl[1])
def column(c,x,w=96.,y0=-300,cl=('#E9DBC4','#B79E98','#FFF6E2')):
    y1=FL-96;R4(c,x-w*.72,y1-34,w*1.44,42,cl[1]);R4(c,x-w*.66,y1-58,w*1.32,28,cl[0]);R4(c,x-w/2,y0,w,y1-58-y0,cl[0]);R4(c,x+w*.16,y0,w*.34,y1-58-y0,cl[1]);[R4(c,x-w*.36+i*w*.2,y0,w*.05,y1-58-y0,cl[1],.6) for i in range(3)];R4(c,x-w*.42,y0,w*.09,y1-58-y0,cl[2])
def archwin(c,x,y,w,h,day=0):
    """a tall window with the night behind it"""
    p=blob([(x,y+h,0),(x,y+w*.5),(x+w*.12,y+w*.18),(x+w*.5,y),(x+w*.88,y+w*.18),(x+w,y+w*.5),(x+w,y+h,0)]);q=move(p,0,0,0,1.);c.save();c.translate(x+w/2,y+h/2);c.scale(1.12,1.05);c.translate(-x-w/2,-y-h/2);F(c,p,'#E9DBC4');c.restore();F(c,p,'#27407E' if not day else '#FBE3B4')
    if day: inside(c,p,lambda:(F(c,ell(x+w*.7,y+h*.72,w*.9,w*.9),'#FFF3CF'),F(c,ell(x+w*.7,y+h*.72,w*.4,w*.4),'#FFFDF0'),F(c,blob([(x-20,y+h,0),(x-10,y+h*.8),(x+w*.3,y+h*.7),(x+w*.6,y+h*.82),(x+w+20,y+h*.74),(x+w+20,y+h,0)]),'#E9B48A')))
    else: inside(c,p,lambda:(F(c,ell(x+w*.62,y+h*.3,w*.5,w*.5),'#3A5796'),F(c,ell(x+w*.62,y+h*.3,w*.26,w*.26),'#FBF3CE'),F(c,ell(x+w*.70,y+h*.27,w*.05,w*.05),'#DCCB9C'),[F(c,ell(x+w*u,y+h*v,2.6,2.6),'#FBF3CE') for u,v in((.15,.2),(.3,.42),(.12,.6),(.85,.5),(.4,.12))],F(c,blob([(x-20,y+h,0),(x-10,y+h*.8),(x+w*.3,y+h*.7),(x+w*.6,y+h*.82),(x+w+20,y+h*.74),(x+w+20,y+h,0)]),'#16285A')))
    ln(c,[(x+w/2,y),(x+w/2,y+h)],8,'#E9DBC4');[ln(c,[(x,y+h*k),(x+w,y+h*k)],7,'#E9DBC4') for k in(.42,.70)];R4(c,x-24,y+h,w+48,20,'#E9DBC4');R4(c,x-24,y+h+12,w+48,10,'#B79E98')
def wall(c,x0,x1):
    R4(c,x0,-400,x1-x0,FL+300,WLa);damask(c,x0,x1,-300,FL-330);R4(c,x0,FL-300,x1-x0,200,WO);R4(c,x0,FL-314,x1-x0,18,WOL);R4(c,x0,FL-130,x1-x0,24,WOD);[ (R4(c,x+14,FL-276,126,120,WOD),R4(c,x+22,FL-268,118,112,WO),R4(c,x+22,FL-268,118,7,WOL)) for x in range(int(x0),int(x1),154)]
def plinth(c,x,w=150,h=60):
    R4(c,x-w/2-8,FL-52-h,w+16,16,'#E9DBC4');R4(c,x-w/2,FL-36-h,w,h,'#CDB8AA');R4(c,x+w*.18,FL-36-h,w*.32,h,'#A58A88');R4(c,x-w/2-12,FL-40,w+24,14,'#E9DBC4')
def rope(c,x0,x1):
    for x in(x0,x1): R4(c,x-5,FL-120,10,124,GD);F(c,ell(x,FL-124,11,11),GDL);F(c,ell(x,FL+4,24,7),GDD)
    c.drawPath(blob([(x0,FL-112),((x0+x1)/2,FL-74),(x1,FL-112)],False),skia.Paint(AntiAlias=True,Color=col('#B0303E'),Style=skia.Paint.kStroke_Style,StrokeWidth=13,StrokeCap=skia.Paint.kRound_Cap))
SX,SY,SW_,SH_=1660.,190.,560.,330.        # where dinner hangs
def hall(c):
    """the great hall. x 0..3400"""
    wall(c,-1100,4000);R4(c,-1100,FL-110,5100,40,'#3A2036',.5);floor_(c,-1100,4000,1500.);[archwin(c,x,60,190,430) for x in(330,2560)];[column(c,x) for x in(130,760,2360,3010)]
    # moonlight on the floor
    for x in(330,2560): F(c,poly([(x+30,FL-96),(x+190,FL-96),(x+20,FL+300),(x-260,FL+300)]),'#BFD8F2',.42)
    frame_(c,940,230,300,240,scaled(wave),22);frame_(c,2660+240,250,300,230,scaled(grid),20);R4(c,-1100,-400,5100,150,'#4C2B32');R4(c,-1100,-262,5100,18,GD)
    for x in(1370,): plinth(c,x,170,54)
def dinner(c,**k):
    frame_(c,SX,SY,SW_,SH_,scaled(lambda c:still(c,**k)),34);y=SY+SH_+34
    B_=((SX-34,0,20),(SX-6,4,17),(SX+20,2,20),(SX+48,6,16),(SX+72,4,17),(SX-38,-32,17),(SX-38,-60,13));c.save();c.clipRect(skia.Rect.MakeLTRB(SX-46,SY,SX+400,y));[F(c,ell(x,y+d,r+5,r+5),'#F9E7B8') for x,d,r in B_];c.restore();[F(c,ell(x,y+d,r,r),WLa) for x,d,r in B_]
CORR=[(260+i*560,220) for i in range(6)]
def corridor(c):
    """the long one, with a picture every few steps"""
    wall(c,-700,4300);R4(c,-700,FL-110,5000,40,'#3A2036',.5);floor_(c,-700,4300,1800.,('#B98A7A','#7A4A52'));R4(c,-700,-400,5000,440,'#4C2B32');R4(c,-700,34,5000,18,GD);F(c,poly([(-700,FL-40),(4300,FL-40),(4300,FL+60),(-700,FL+60)]),'#A83444');[R4(c,-700,y,5000,6,GD) for y in(FL-34,FL+48)]
    for i,(x,y) in enumerate(CORR): frame_(c,x,y,400,250,scaled(ARTS[i]),24)
    for i in range(7): x=180+i*560;F(c,blob([(x-9,330,0),(x-14,286),(x,262),(x+14,286),(x+9,330,0)]),GD)
def front(c,lit=0.):
    """from the street"""
    R4(c,-600,-500,4000,2400,'#2A3F86');F(c,ell(1580,150,640,640),'#34509A');F(c,ell(1580,150,430,430),'#4568B4');F(c,ell(1580,150,210,210),'#FBF3CE');[F(c,ell(1580+u,150+v,r,r),'#E6D7A8') for u,v,r in((-70,-40,34),(60,50,46),(-20,90,24),(90,-80,22))]
    R=random.Random(6);[F(c,ell(R.uniform(-400,3000),R.uniform(-300,420),q,q),'#FBF3CE',.9) for q in[R.uniform(1.6,4.) for _ in range(90)]]
    for x,y,s in((300,120,1.1),(2050,250,1.5),(1100,-20,.9)): F(c,blob([(x-260*s,y+24*s,0),(x-150*s,y-20*s),(x-20*s,y-46*s),(x+110*s,y-22*s),(x+270*s,y+24*s,0)]),'#22336F')
    # the house itself
    mx=960;st,sd,sl='#9C93B8','#6E6594','#C4BBD6';R4(c,mx-760,150,1520,FL-250,sd);R4(c,mx-760,150,1520,26,sl)
    for sg in(-1,1):
        for i in range(2):
            x=mx+sg*(500+i*170);p=blob([(x-46,520,0),(x-46,360),(x,300),(x+46,360),(x+46,520,0)]);F(c,p,'#1B2350');[ln(c,[(x,300),(x,520)],6,sd),ln(c,[(x-46,420),(x+46,420)],6,sd)];R4(c,x-60,520,120,14,sl)
    F(c,poly([(mx-470,120),(mx,-110),(mx+470,120)]),st);F(c,poly([(mx-370,96),(mx,-78),(mx+370,96)]),sd);F(c,ell(mx,40,44,44),sl);F(c,ell(mx,40,30,30),sd);F(c,blob([(mx-16,44),(mx,20),(mx+16,44),(mx,60)]),sl);R4(c,mx-490,112,980,52,sl);R4(c,mx-470,160,940,30,st)
    R4(c,mx-430,190,860,FL-330,'#4A4276')
    for x in(-390,-230,230,390): X=mx+x;R4(c,X-44,196,88,FL-340,st);R4(c,X+14,196,30,FL-340,sd);R4(c,X-38,196,8,FL-340,sl);R4(c,X-56,186,112,20,sl);R4(c,X-56,FL-150,112,22,sl)
    R4(c,mx-112,330,224,FL-470,'#2E2650');R4(c,mx-92,350,184,FL-490,'#7A4038')
    for i in range(6): R4(c,mx-520-i*34,FL-130+i*26,1040+i*68,30,(st,'#8A80AA')[i%2]);R4(c,mx-520-i*34,FL-130+i*26,1040+i*68,6,sl)
    R4(c,-600,FL+20,4200,900,'#3A4478');F(c,poly([(-600,FL+20),(3600,FL+20),(3600,FL+44),(-600,FL+44)]),'#55609A');[R4(c,x,FL+44,3,500,'#2C3566') for x in range(-560,3600,190)]
    for x,s in((60,1.),(1870,1.2),(-180,1.3),(2120,.9)):
        ln(c,[(x,FL+24),(x,FL-160*s)],22*s,'#1B2350');[F(c,ell(x+dx*s,FL-250*s+dy*s,120*s,96*s),cl) for dx,dy,cl in((-60,30,'#1B2350'),(60,40,'#1B2350'),(0,-50,'#22306A'),(-10,20,'#22306A'))]
    for x in(330,1590): R4(c,x-7,FL-300,14,326,'#1B2350');F(c,blob([(x-26,FL-300,0),(x-32,FL-360),(x+32,FL-360),(x+26,FL-300,0)]),'#FFE39A');F(c,poly([(x-40,FL-360),(x,FL-396),(x+40,FL-360)]),'#1B2350');R4(c,x-18,FL+14,36,14,'#1B2350')
def fdoor(c,u):
    """the great door, u: how far one leaf stands open"""
    mx=960;y,h=350.,FL-490.
    if u>0: R4(c,mx-92,y,184,h,'#120A24')
    for sg in(-1,1):
        w=92*(1-.78*u);x=mx-92 if sg<0 else mx+92-w;G=G_(c,4.);p=rrect(x,y,w,h,0);F(c,p,'#8A4A3E');eg(c,p,4.);[ (F(c,rrect(x+w*.16,y+14+j*(h/3.),w*.68,h/3.-26,2),'#6B3638'),eg(c,rrect(x+w*.16,y+14+j*(h/3.),w*.68,h/3.-26,2),2.6)) for j in range(3)];kx=x+w-10 if sg<0 else x+10;F(c,ell(kx,y+h*.55,7,7),GD);eg(c,ell(kx,y+h*.55,7,7),2.4)
# ------------------------------------------------------------------ the night
NB=(.72,.42,.36)
def night(a,k=1.,f=NB): return cv2.merge([cv2.multiply(a[...,i],1-(1-f[i])*k) for i in range(3)]+([a[...,3]] if a.shape[2]==4 else []))
def lamps(L,mo=0):
    """L: [(x,y,r)] in the picture. hard edges, two steps"""
    M=np.zeros((H,W),np.uint8)
    for st,v in((1.,120),(.78,200),(.60,255)):
        m=np.zeros((H,W),np.uint8);[cv2.circle(m,(int(x*8),int(y*8)),int(max(1,r*st)*8),v,-1,cv2.LINE_AA,3) for x,y,r in L];M=cv2.max(M,m)
    return M
def light(a,M,k=1.):
    n=night(a,k);M3=cv2.merge([M]*3);return cv2.add(cv2.multiply(a,M3,scale=1/255.),cv2.multiply(n,255-M3,scale=1/255.))
if __name__=='__main__':
    O=[]
    def shot(f,k=1.,cx=960,cy=540,L=None):
        S=skia.Surface(1920,1080);c=S.getCanvas();c.translate(960,540);c.scale(k,k);c.translate(-cx,-cy);f(c);a=brush(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy());O.append(light(a,lamps(L or [])) if L is not None else a)
    shot(lambda c:(hall(c),dinner(c)),.62,1700,520);shot(lambda c:(hall(c),dinner(c),knight(c,dict(at=(1370,FL-92))),doll(c,'mila',dict(at=(1000,FL+10)))),1.,1300,560,[(900,560,420)]);shot(lambda c:(front(c),fdoor(c,.6)),.9,960,480);shot(corridor,.6,1700,520)
    for a in ARTS+[lambda c:still(c)]: shot(a,1.2,800,450)
    shot(lambda c:still(c,False,10,1.),1.2,800,450)
    cv2.imwrite('/tmp/hr_set.jpg',np.vstack([np.hstack([cv2.resize(q,(860,484),interpolation=cv2.INTER_AREA) for q in O[i:i+3]]) for i in range(0,12,3)]),[1,90])
