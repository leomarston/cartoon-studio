"""FIVE O'CLOCK SHADOW: places, at an hour when everything is orange on one side"""
import sys; sys.path[:0]=['/home/claude/show/five','/home/claude/show/next']
from nx_bg import *
OUT='/home/claude/show/five/'
def sv(n,P):
    im=P if isinstance(P,np.ndarray) else P.out(); cv2.imwrite(OUT+f'bg_{n}.png',cv2.cvtColor(im,cv2.COLOR_RGBA2BGRA if im.shape[2]==4 else cv2.COLOR_RGB2BGR)); print(n,flush=True)
SUN='#ffd9a0'; WALL='#fbe3b8'; STN='#d9b898'; GRS='#b8b06a'; GRD='#8f8f5a'; PATH='#f0cf98'
def tufts(P,g,x0,x1,yf,n,c=(0x7a,0x7a,0x48)): P.lines(lambda s:[s.line([(x_,y_),(x_+7,y_-17),(x_+13,y_)],4,1,1,c=c) for x_,y_ in[(lambda x:(x,yf(x)))(g.uniform(x0,x1)) for _ in range(n)]])
def wind9(P,x,y,w,h,g,fr='#fbf2dc',lit='#ffcf7a',cur=None):
    lay(P,rect(x-14,y-14,x+w+14,y+h+14,2,3),fr,w=6,dens=.6); lay(P,rect(x,y,x+w,y+h,2,5),lit,w=5); cur and [lay(P,[(x+w/2+q*w/2,y,1),(x+w/2+q*w*.16,y,1),(x+w/2+q*w*.30,y+h*.55),(x+w/2+q*w*.42,y+h,1),(x+w/2+q*w/2,y+h,1)],cur,w=5) for q in(-1,1)]; P.lines(lambda s:(s.line([(x+w/2,y),(x+w/2,y+h)],6,0,0,c=LN9),s.line([(x,y+h*.45),(x+w,y+h*.45)],6,0,0,c=LN9))); lay(P,rect(x-24,y+h+12,x+w+24,y+h+30,2,3),'#e8c8a0',w=5)
def bricks(P,x0,y0,x1,y1,g,c='#d99a6a',n=26,w=4): 
    for _ in range(n): x,y=g.uniform(x0,x1-80),g.uniform(y0,y1-30); y=y0+round((y-y0)/34)*34; lay(P,rect(x,y,x+64,y+28,2,int(x)%9),c,w=w,var=.4)
def skya():
    P=Paper(2880,1500,'#ffe2b0'); grad_(P,((0,'#7fa8c0'),(420,'#c8c8b8'),(800,'#ffdfa6'),(1150,'#ffc488'),(1500,'#f8a878')),.14); g=random.Random(5)
    for x,y,k in((420,300,1.1),(1300,200,.8),(2100,360,1.2),(2620,180,.7),(900,520,.6)): lay(P,[(x-240*k,y+20*k),(x-230*k,y-26*k),(x-150*k,y-58*k),(x-50*k,y-84*k),(x+50*k,y-78*k),(x+120*k,y-52*k),(x+220*k,y-34*k),(x+250*k,y+18*k),(x+90*k,y+36*k),(x-110*k,y+36*k)],'#fff0d4',w=4,dens=.7)
    return P
YG=1040                                                                      # where the ground meets the wall
def yard():
    """the sunny side of the house. 3400 x 1600. wall down to YG, grass below. door 640, window 1500 and 2380"""
    P=Cut(3400,1600); g=random.Random(2); lay(P,[(-60,YG+6,1),(-60,-60,1),(3460,-60,1),(3460,YG+6,1)],WALL,w=0,var=.30,cell=520,dens=.95)
    lay(P,[(-60,YG+6,1),(-60,YG-92,1),(3460,YG-96,1),(3460,YG+6,1)],STN,w=6,var=.35); P.lines(lambda s:[s.line([(x,YG-92),(x+4,YG+4)],4,0,0,c=LN9) for x in range(70,3400,230)]); bricks(P,900,120,1340,420,g,'#e8b080',7); bricks(P,2700,480,3200,860,g,'#e8b080',8)
    # the door he comes out of
    x=640; lay(P,[(x-140,YG+4,1),(x-140,YG-440),(x-90,YG-500),(x,YG-522),(x+90,YG-500),(x+140,YG-440),(x+140,YG+4,1)],'#fff2d6',w=7); lay(P,[(x-106,YG+4,1),(x-106,YG-420),(x-68,YG-466),(x,YG-482),(x+68,YG-466),(x+106,YG-420),(x+106,YG+4,1)],'#5f8f8a',w=8); P.lines(lambda s:[s.shape(rect(x+a,b,x+a+70,b+130,2,3),None,5.5,c=LN9) for a in(-86,16) for b in(YG-400,YG-220)]); lay(P,disc(x+84,YG-220,12),'#f4e2b0',w=5); lay(P,rect(x-170,YG-6,x+170,YG+22,2,4),'#e0c8a8',w=6)
    for x in(1400,2320): wind9(P,x,YG-560,230,280,g,cur='#d9604c'); lay(P,rect(x-20,YG-250,x+250,YG-206,2,4),'#a8683e',w=6); [(P.lines(lambda s:s.line([(x+10+q*42,YG-248),(x+14+q*42,YG-280)],6,0,0,c=(0x6a,0x80,0x4a))),lay(P,disc(x+14+q*42,YG-288,15),('#e0563f','#f0c040','#e88a9c')[q%3],w=4.5)) for q in range(6)]
    # a drainpipe, a hook, a crack that looks like a duck
    lay(P,rect(3020,-60,3064,YG-60,2,4),'#a8a8a0',w=6); [lay(P,rect(3010,y,3074,y+22,2,4),'#8f8f8a',w=5) for y in(200,560,860)]; P.lines(lambda s:s.line([(1960,200),(1986,240),(1970,280),(2010,320),(1996,350)],4.5,0,0,c=(0xb8,0x88,0x5a)))
    lay(P,[(-60,YG,1),(3460,YG,1),(3460,1660,1),(-60,1660,1)],GRS,w=8,var=.45,cell=460); P.cover([(520,YG+20),(770,YG+20),(960,1300),(1100,1660,1),(180,1660,1),(330,1300)],PATH,dens=1.,var=.35,cell=300,rim=0,wob=4); tufts(P,g,0,3400,lambda x:g.uniform(YG+40,1580),130)
    for _ in range(40): x_,y_=g.uniform(0,3380),g.uniform(YG+60,1580); c=g.choice(('#fff4d8','#f0a840','#e8806a')); [P.cover(disc(x_+math.cos(a)*8,y_+math.sin(a)*8,6),c,dens=1.,var=.1,rim=0,wob=.3) for a in np.linspace(0,6.283,6)[:-1]]
    return P
GY5=1130
def lane():
    """a row of walls to run along. 7200 x 1700. ground GY5"""
    P=Cut(7200,1700); g=random.Random(8); G=GY5
    def wall(x0,x1,h,c,cap='#e8c8a0',st=1): lay(P,[(x0,G+4,1),(x0,G-h,1),(x1,G-h-4,1),(x1,G+4,1)],c,w=8,var=.35,cell=420); lay(P,rect(x0-14,G-h-26,x1+14,G-h+8,3,6),cap,w=7); st and bricks(P,x0+40,G-h+40,x1-40,G-40,g,'#e0a878',int((x1-x0)*h/90000)+2)
    # tree with four branches, garden wall
    wall(-60,1500,420,'#f4cf9a'); 
    # a house, high
    lay(P,[(1500,G+4,1),(1494,G-1000,1),(2706,G-1008,1),(2700,G+4,1)],'#f8d8b0',w=8,var=.3,cell=520); lay(P,[(1460,G-985,1),(1560,G-1190,1),(2650,G-1200,1),(2740,G-990,1)],'#c96a50',w=8,var=.4); lay(P,rect(1486,G-96,2714,G+4,2,5),STN,w=6); wind9(P,1660,G-820,200,240,g,cur='#7fa8a0'); wind9(P,2320,G-820,200,240,g,cur='#7fa8a0'); wind9(P,2320,G-420,200,240,g,cur='#7fa8a0')
    x=1780; lay(P,[(x-120,G+4,1),(x-120,G-380),(x,G-440),(x+120,G-380),(x+120,G+4,1)],'#fff2d6',w=7); lay(P,[(x-90,G+4,1),(x-90,G-364),(x,G-408),(x+90,G-364),(x+90,G+4,1)],'#d99a3c',w=8); lay(P,disc(x+66,G-190,10),'#f4e2b0',w=5)
    # steps going up, and a wall that goes with them
    for q in range(6): lay(P,[(2700+q*120,G+4,1),(2700+q*120,G-70*(q+1),1),(3440+ (0 if q<5 else 0),G-70*(q+1)-2,1),(3440,G+4,1)],('#e8c8a0','#e0bc92')[q%2],w=7,var=.35)
    wall(3440,4700,760,'#eec49a',st=1); lay(P,[(3436,G-420,1),(4704,G-424,1),(4704,G+4,1),(3436,G+4,1)],'#d9a880',w=7,var=.35)
    # washing, on the wall's own line
    P.top(lambda s:(s.line([(3560,G-640),(4100,G-600),(4600,G-646)],7,0,0,c=LN9),))
    for i,(x,w_,h_,c) in enumerate(((3640,170,230,'#fdf6e4'),(3860,120,170,'#e8806a'),(4030,190,250,'#fdf6e4'),(4270,130,190,'#8fb8b8'),(4440,110,150,'#f0c060'))): y=G-634+ (26 if 0<i<4 else 6); lay(P,[(x,y,1),(x+w_,y+2,1),(x+w_+8,y+h_*.6),(x+w_-4,y+h_,1),(x+w_*.5,y+h_-12),(x+4,y+h_,1),(x-8,y+h_*.5)],c,w=7,var=.35); P.lines(lambda s:[s.line([(q,y-12),(q,y+16)],8,0,0,c=LN9) for q in(x+12,x+w_-12)])
    # the park: a hedge, a sundial, somebody on a plinth
    lay(P,[(4700,G+4,1),(4700,G-330),(4860,G-372),(5060,G-346),(5300,G-380),(5560,G-350),(5820,G-376),(6080,G-344),(6360,G-372),(6620,G-350),(6900,G-376),(7260,G-350,1),(7260,G+4,1)],'#a8a860',w=8,var=.5); P.lines(lambda s:[s.line([(x_,y_),(x_+20,y_-14),(x_+40,y_)],4.5,1,1,c=(0x78,0x78,0x40)) for x_,y_ in[(g.uniform(4740,7160),g.uniform(G-300,G-40)) for _ in range(70)]])
    lay(P,[(-60,G,1),(7260,G,1),(7260,1760,1),(-60,1760,1)],PATH,w=8,var=.4,cell=460); P.lines(lambda s:[s.line([(x_,y_),(x_+g.uniform(50,150),y_+2)],4.5,1,1,c=(0xc8,0x9c,0x66)) for x_,y_ in[(g.uniform(0,7100),g.uniform(G+40,1680)) for _ in range(150)]]); return P
def shop():
    """LOST PROPERTY. shadows. 3400 x 1500, floor 1130, light wall"""
    P=Paper(3400,1500,'#f4e2c0'); g=random.Random(4); F=1130; lay(P,[(-60,F,1),(-60,-60,1),(3460,-60,1),(3460,F,1)],'#f8e8c8',w=0,var=.28,cell=560); lay(P,[(-60,F-150,1),(3460,F-154,1),(3460,F+4,1),(-60,F+4,1)],'#b8886a',w=7,var=.35); P.lines(lambda s:[s.line([(x,F-150),(x,F)],5,0,0,c=LN9) for x in range(40,3400,170)])
    lay(P,rect(-60,F-172,3460,F-146,3,5),'#d9a878',w=6); lay(P,[(-60,F,1),(3460,F,1),(3460,1560,1),(-60,1560,1)],'#a8745a',w=8,var=.45,cell=420); P.lines(lambda s:[s.line([(x,F+4),(x-120,1500)],5,0,0,c=LN9) for x in range(100,3700,240)])
    # a rail right across, brass
    lay(P,rect(1080,236,3340,262,2,4),'#e8b04a',w=7); [lay(P,rect(x-12,-60,x+12,240,2,4),'#c98a3c',w=6) for x in(1160,2200,3260)]
    # shelves with boxes on the left, one with a number that nobody can read
    for j,y in enumerate((330,560,790)): lay(P,rect(60,y,760,y+26,2,4),'#a8683e',w=6); x=90
    for j,y in enumerate((330,560,790)):
        x=84
        while x<700: w_=g.uniform(70,130); h_=g.uniform(70,170); lay(P,rect(x,y-h_,min(750,x+w_),y,3,int(x)%9),g.choice(('#d9a878','#c98a6a','#8fa8a0','#e0c08a','#a8889a')),w=6,var=.4); P.lines(lambda s:s.line([(x+8,y-h_*.55),(min(750,x+w_)-8,y-h_*.55)],5,0,0,c=LN9)); x+=w_+g.uniform(8,26)
    return P
def stage9():
    """a sheet, a lamp behind it, a full house. 2400 x 1500"""
    P=Paper(2400,1500,'#3a2a44'); g=random.Random(6); lay(P,[(-60,1560,1),(-60,-60,1),(2460,-60,1),(2460,1560,1)],'#4a3454',w=0,var=.35,cell=460)
    for x in range(-40,2440,150): P.wash([(x,-60),(x+60,-60),(x+70,1300),(x-6,1300)],'#5f4668',.8,.3,0,wob=8)
    lay(P,[(330,1010,1),(322,150,1),(2078,146,1),(2070,1010,1)],'#fff0c8',w=10,var=.18,cell=600); 
    for q in(-1,1): X=1200+q*980; lay(P,[(X-q*40,-60,1),(X-q*230,-60,1),(X-q*180,300),(X-q*250,620),(X-q*170,1080,1),(X+q*300,1080,1),(X+q*300,-60,1)],'#b83a44',w=9,var=.45); P.lines(lambda s:[s.line([(X-q*(150-60*j),-40),(X-q*(120-60*j),500),(X-q*(140-60*j),1060)],6,1,1,c=LN9) for j in range(4)])
    lay(P,[(-60,-60,1),(2460,-60,1),(2460,150,1)]+[(2460-160*j-80*(1-(j%1)),210 if j%2 else 150) for j in range(1,15)]+[(-60,150,1)],'#c8464c',w=9,var=.4); lay(P,rect(-60,1010,2460,1090,3,5),'#a8683e',w=8,var=.4); [ (lay(P,disc(x,1022,30),'#ffd97a',w=6),lay(P,[(x-40,1040,1),(x-34,1010),(x,998),(x+34,1010),(x+40,1040,1)],'#e8b04a',w=6)) for x in range(420,2060,200)]; return P
def behind():
    """the other side of the sheet. 2600 x 1400"""
    P=Paper(2600,1400,'#c8a888'); g=random.Random(3); lay(P,[(-60,1060,1),(-60,-60,1),(2660,-60,1),(2660,1060,1)],'#d9b48c',w=0,var=.35,cell=460); bricks(P,60,40,2500,1000,g,'#c8906a',40); lay(P,[(1500,1064,1),(1490,60,1),(2540,50,1),(2530,1064,1)],'#fff2d0',w=9,var=.2); P.lines(lambda s:(s.line([(1490,60),(1510,44),(2540,40)],10,0,0,c=LN9),))
    lay(P,rect(150,640,760,676,2,4),'#a8683e',w=7); [lay(P,[(x-14,676,1),(x-10,1060,1),(x+10,1060,1),(x+14,676,1)],'#8a5636',w=6) for x in(200,710)]; lay(P,disc(455,400,190),'#e8b04a',w=8); lay(P,disc(455,400,160),'#cfe0dc',w=6); [lay(P,disc(455+math.cos(a)*176,400+math.sin(a)*176,17),'#fff0b0',w=5) for a in np.linspace(0,6.283,13)[:-1]]
    lay(P,[(-60,1060,1),(2660,1060,1),(2660,1460,1),(-60,1460,1)],'#a87a5a',w=8,var=.45); P.lines(lambda s:[s.line([(x,1064),(x-60,1400)],5,0,0,c=LN9) for x in range(60,2700,200)]); return P
def park():
    """a long light wall in the park. 4400 x 1700, ground GY5, wall 850 high"""
    P=Cut(4400,1700); g=random.Random(12); G=GY5
    for x,r,c in((300,230,'#9aa868'),(760,180,'#b0b070'),(1500,210,'#a8b068'),(2050,170,'#96a464'),(2900,240,'#a8b06c'),(3500,190,'#98a866'),(4100,230,'#b0b26c')): lay(P,[(x+math.cos(a)*r*(1+.10*math.sin(a*5+x)),G-850+math.sin(a)*r*.9) for a in np.linspace(0,6.28,16,endpoint=False)],c,w=7,var=.5)
    lay(P,[(-60,G+4,1),(-60,G-850,1),(4460,G-854,1),(4460,G+4,1)],'#f6dcae',w=8,var=.3,cell=520); lay(P,rect(-60,G-886,4460,G-846,3,6),'#e8c8a0',w=7)
    for x in(60,2010,3980): lay(P,[(x-60,G+4,1),(x-60,G-900,1),(x+60,G-900,1),(x+60,G+4,1)],'#eccb98',w=7,var=.35); lay(P,rect(x-80,G-934,x+80,G-896,3,5),'#e0b88a',w=7); lay(P,disc(x,G-972,40),'#e8c8a0',w=7)
    bricks(P,160,G-780,1900,G-160,g,'#e4b47c',9); bricks(P,2140,G-780,3860,G-160,g,'#e4b47c',9)
    lay(P,rect(-60,G-70,4460,G+4,3,5),'#d8b48c',w=6)
    lay(P,[(-60,G,1),(4460,G,1),(4460,1760,1),(-60,1760,1)],PATH,w=8,var=.4,cell=460); lay(P,[(-60,G,1),(4460,G,1),(4460,G+36),(3900,G+50),(3200,G+34),(2500,G+52),(1700,G+36),(900,G+54),(300,G+38),(-60,G+50)],'#a8a860',w=6,var=.45); P.lines(lambda s:[s.line([(x_,y_),(x_+g.uniform(50,150),y_+2)],4.5,1,1,c=(0xc8,0x9c,0x66)) for x_,y_ in[(g.uniform(0,4300),g.uniform(G+80,1680)) for _ in range(90)]]); return P
def fit():
    """where you try them on. 2800 x 1500, floor 1130: a light wall between two curtains, a round step"""
    P=Paper(2800,1500,'#f4e2c0'); g=random.Random(14); F=1130; lay(P,[(-60,F,1),(-60,-60,1),(2860,-60,1),(2860,F,1)],'#fae9c6',w=0,var=.2,cell=600); lay(P,rect(-60,F-60,2860,F+4,3,5),'#d9a878',w=6)
    lay(P,[(-60,F,1),(2860,F,1),(2860,1560,1),(-60,1560,1)],'#a8745a',w=8,var=.45,cell=420); P.lines(lambda s:[s.line([(x,F+4),(x-120,1500)],5,0,0,c=LN9) for x in range(100,3100,240)])
    lay(P,rect(-60,60,2860,84,2,4),'#e8b04a',w=7)
    for x0,x1 in((-60,430),(2420,2860)):
        n=5; X=np.linspace(x0,x1,n*2+1); lay(P,[(x0,50,1),(x1,50,1)]+[(x1+14*math.sin(q),F+30+14*(q%2)) for q in range(3)]+[(x,F+26+18*(j%2)) for j,x in enumerate(X[::-1])]+[(x0,F+30)],'#6f5a86',w=9,var=.45); P.lines(lambda s:[s.line([(x,90),(x+8,500),(x-6,F+10)],6,1,1,c=LN9) for x in X[1:-1:2]])
    return P
def room():
    """at home, in the evening, by the lamp. 3000 x 1500, floor 1130"""
    P=Paper(3000,1500,'#e8c890'); g=random.Random(24); F=1130; lay(P,[(-60,F,1),(-60,-60,1),(3060,-60,1),(3060,F,1)],'#f0d49a',w=0,var=.26,cell=600)
    for x in range(-20,3060,150):
        for y in range(40,F-180,150): P.lines(lambda s,x=x,y=y:[s.line([(x+(75 if (y//150)%2 else 0)+math.cos(a)*5,y+math.sin(a)*5),(x+(75 if (y//150)%2 else 0)+math.cos(a)*13,y+math.sin(a)*13)],4,1,1,c=(0xdc,0xb4,0x74)) for a in(.6,2.7,4.7)])
    lay(P,[(-60,F-150,1),(3060,F-154,1),(3060,F+4,1),(-60,F+4,1)],'#c08a5e',w=7,var=.35); P.lines(lambda s:[s.line([(x,F-150),(x,F)],5,0,0,c=LN9) for x in range(40,3000,170)]); lay(P,rect(-60,F-172,3060,F-146,3,5),'#dba870',w=6)
    lay(P,[(-60,F,1),(3060,F,1),(3060,1560,1),(-60,1560,1)],'#a06a4c',w=8,var=.45,cell=420); P.lines(lambda s:[s.line([(x,F+4),(x-120,1500)],5,0,0,c=LN9) for x in range(100,3300,240)])
    # window, night
    lay(P,rect(560,270,900,720,3,4),'#fbf2dc',w=8); lay(P,rect(590,300,870,690,3,5),'#3f5a86',w=7,var=.4); P.lines(lambda s:(s.line([(730,300),(730,690)],12,0,0,c=LN9),s.line([(590,490),(870,490)],12,0,0,c=LN9),s.line([(730,300),(730,690)],6,0,0,c=(0xfb,0xf2,0xdc)),s.line([(590,490),(870,490)],6,0,0,c=(0xfb,0xf2,0xdc)))); lay(P,disc(800,380,30),'#fff0c0',w=0); [lay(P,disc(x,y,5),'#fff6d8',w=0) for x,y in((630,350),(680,430),(640,560),(700,630),(790,560),(840,640))]
    lay(P,rect(536,716,924,748,2,4),'#c8925e',w=7)
    return P
ALL=dict(room=room,fit=fit,park=park,skya=skya,yard=yard,lane=lane,shop=shop,stage=stage9,behind=behind)
if __name__=='__main__':
    for n in sys.argv[1:] or ALL: sv(n,ALL[n]())
