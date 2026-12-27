"""THE ECHO: places. a valley, and what's on the other side of it"""
import sys; sys.path[:0]=['/home/claude/show/echo','/home/claude/show/five','/home/claude/show/next']
from fs_bg import *
import td_bg
OUT='/home/claude/show/echo/'
def sv(n,P):
    im=P if isinstance(P,np.ndarray) else P.out(); cv2.imwrite(OUT+f'bg_{n}.png',cv2.cvtColor(im,cv2.COLOR_RGBA2BGRA if im.shape[2]==4 else cv2.COLOR_RGB2BGR)); print(n,flush=True)
ICE='#a9c3dc'; ROCK='#8fa0bd'; ROCKD='#6f80a4'; MEA='#8fc070'; MEAD='#6fa662'; CLAY='#d9694a'; CLAYD='#b84f3c'
def cl_(P,x,y,k,c='#fffaf0',w=4): lay(P,[(x-240*k,y+20*k),(x-230*k,y-26*k),(x-150*k,y-58*k),(x-50*k,y-84*k),(x+50*k,y-78*k),(x+120*k,y-52*k),(x+220*k,y-34*k),(x+250*k,y+18*k),(x+90*k,y+36*k),(x-110*k,y+36*k)],c,w=w,dens=.7)
def sky1():
    P=Paper(2880,1500,'#fffaf0'); grad_(P,((0,'#4fb0cf'),(420,'#8fd0dc'),(800,'#d4ecdf'),(1120,'#fff0c8'),(1500,'#ffdcae')),.12); [cl_(P,*q) for q in((420,300,1.1),(1500,210,.8),(2250,380,1.15),(1000,520,.55))]; return P
def sky2():
    """before the thunder"""
    P=Paper(2880,1500,'#fffaf0'); grad_(P,((0,'#3b3560'),(420,'#5a4c7c'),(800,'#8a6a90'),(1120,'#c08f94'),(1500,'#e0b08c')),.2); return P
def sky3():
    """evening"""
    P=Paper(2880,1500,'#fffaf0'); grad_(P,((0,'#6a62a4'),(420,'#a878a8'),(800,'#ea9094'),(1120,'#ffb884'),(1500,'#ffdc9a')),.14); [cl_(P,*q,c='#ffcfb4') for q in((520,330,1.),(1700,240,.8),(2350,430,1.1))]; return P
def sky4():
    """night"""
    P=Paper(2880,1500,'#fffaf0'); grad_(P,((0,'#182450'),(500,'#2a3f74'),(900,'#48649a'),(1200,'#7c94b8'),(1500,'#a8b8c8')),.14); g=random.Random(4)
    for _ in range(170): x,y=g.uniform(0,2880),g.uniform(0,900); P.cover(disc(x,y,g.choice((2.4,3,4.4))),'#fff8dc',dens=.4,var=.1,rim=0,wob=.2)
    lay(P,disc(2160,300,104),'#fff2c4',w=5,dens=.8); [P.wash(disc(x,y,r),'#e0cc98',.8,.3,.2,wob=2) for x,y,r in((2130,270,22),(2195,330,30),(2120,345,14))]; return P
def peak(P,x,y,w_,h_,g,c=ROCK,snow=.42,lw=6,lean=0.):
    """a mountain: a lit side, a side in shade, snow with a torn edge"""
    top=(x+lean*w_,y-h_); n=5; L=[(x-w_/2,y,1)]
    for j in range(1,n): t=j/n; L.append((x-w_/2+(top[0]-x+w_/2)*t+g.uniform(-.03,.03)*w_,y-h_*t+g.uniform(-.02,.02)*h_,1))
    R=[]
    for j in range(1,n): t=1-j/n; R.append((x+w_/2+(top[0]-x-w_/2)*t+g.uniform(-.03,.03)*w_,y-h_*t+g.uniform(-.02,.02)*h_,1))
    lay(P,L+[(*top,1)]+R+[(x+w_/2,y,1)],c,w=lw,var=.35,cell=360)
    # the ridge comes down in the middle: right of it is shade
    mid=[(*top,1),(top[0]+.03*w_,y-h_*.80,1),(top[0]-.03*w_,y-h_*.62,1),(top[0]+.04*w_,y-h_*.42,1),(top[0]-.02*w_,y-h_*.2,1),(top[0]+.03*w_,y,1)]; P.wash(mid+[(x+w_/2,y,1)]+R[::-1],ROCKD,.75,.3,0,wob=3)
    ya=y-h_*(1-snow); xl=x-w_/2+(top[0]-x+w_/2)*(1-snow); xr=x+w_/2+(top[0]-x-w_/2)*(1-snow); m=7; zz=[(xr+(xl-xr)*j/m,ya+(h_*.09 if j%2 else -h_*.05)*g.uniform(.6,1.3),1) for j in range(m+1)]
    pl=[p for p in L[1:] if p[1]<ya-2]; pr=[p for p in R if p[1]<ya-2]
    lay(P,[(xl,ya,1)]+pl+[(*top,1)]+pr+[(xr,ya,1)]+zz[1:-1],'#fffdf6',w=lw*.8,var=.12); P.wash([(*top,1),(top[0]+.02*w_,y-h_*.8,1),(top[0]-.01*w_,ya+.05*h_,1),(xr-.1*w_*snow,ya,1),(xr,ya,1)]+pr[::-1],'#a9c0e0',.7,.3,0,wob=3)
def far1():
    """2880 x 1000, bottom = horizon"""
    P=Cut(2880,1000); g=random.Random(11); [peak(P,x,1010,w_,h_,g,c='#a8bcd8',snow=.36,lw=5) for x,w_,h_ in((150,560,470),(620,520,400),(1120,700,560),(1750,560,420),(2260,660,540),(2760,520,430))]; return P
LX0,LX1,LY=760,1180,560                                                       # the shelf on the mountain
def horn():
    """the mountain over there. 1900 x 1700. there is something red on it"""
    P=Cut(1900,1700); g=random.Random(7); peak(P,930,1712,1800,1600,g,c=ROCK,snow=.215,lw=8,lean=.02)
    lay(P,[(LX0-60,LY+20,1),(LX0-20,LY-150),(LX0+110,LY-196),(LX1-90,LY-190),(LX1+30,LY-120),(LX1+70,LY+22,1)],'#5f6e94',w=7,var=.4); lay(P,[(LX1-150,LY+6,1),(LX1-150,LY-80),(LX1-110,LY-112),(LX1-70,LY-80),(LX1-70,LY+6,1)],'#3a3454',w=6)
    lay(P,[(LX0-90,LY-6,1),(LX1+90,LY-6,1),(LX1+70,LY+34),(LX1-60,LY+52),(LX0+60,LY+54),(LX0-70,LY+36)],CLAY,w=7,var=.3); P.top(lambda s:(s.line([(LX0-50,LY+16),(LX1+50,LY+16)],7,0,0,c='#fffaf0'),s.line([(LX0+90,LY+8),(LX0+90,LY-50)],8,0,0)))
    for x,y in((420,1300),(520,1360),(640,1290),(1250,1320),(1360,1390),(1480,1330),(300,1450),(760,1440),(1100,1460),(1600,1480),(900,1380)): fir(P,x,y,g.uniform(.8,1.2),g)
    return P
def fir(P,x,y,k,g=None,c='#4f8a6c'): lay(P,rect(x-7*k,y-20*k,x+7*k,y+6*k,1,3),'#8a5636',w=4); lay(P,[(x-46*k,y-16*k,1),(x-22*k,y-60*k,1),(x-34*k,y-58*k,1),(x-14*k,y-104*k,1),(x-22*k,y-102*k,1),(x,y-156*k,1),(x+22*k,y-102*k,1),(x+14*k,y-104*k,1),(x+34*k,y-58*k,1),(x+22*k,y-60*k,1),(x+46*k,y-16*k,1)],c,w=5*k**.5,var=.4)
def hut(P,x,y,k=1.,roof='#c95a48',wall='#fff4dc'):
    lay(P,rect(x-60*k,y-80*k,x+60*k,y,2,3),wall,w=5*k**.5,var=.2); lay(P,[(x-82*k,y-74*k,1),(x-40*k,y-136*k,1),(x+44*k,y-138*k,1),(x+84*k,y-76*k,1)],roof,w=5.5*k**.5,var=.35); [lay(P,rect(x+q*30*k-12*k,y-56*k,x+q*30*k+12*k,y-30*k,1,3),'#7fb0c0',w=3.5*k**.5) for q in(-1,1)]; lay(P,rect(x-10*k,y-34*k,x+10*k,y,1,3),'#a8683e',w=3.5*k**.5)
def vale():
    """the valley. 4400 x 1500. the far edge is y 420"""
    P=Cut(4400,1500); g=random.Random(21)
    lay(P,[(-60,430)]+[(x,400+40*math.sin(x*.0021)+18*math.sin(x*.007)) for x in range(200,4400,300)]+[(4460,420),(4460,1560,1),(-60,1560,1)],'#a8cfa0',w=6,var=.35,cell=460); [fir(P,x_,430+40*math.sin(x_*.0021)+18*math.sin(x_*.007)+g.uniform(0,60),g.uniform(.4,.62),g,'#6fa58c') for x_ in[g.uniform(0,4400) for _ in range(46)]]
    lay(P,[(-60,640)]+[(x,610+50*math.sin(x*.0017+2)) for x in range(200,4400,300)]+[(4460,640),(4460,1560,1),(-60,1560,1)],'#98cc88',w=6,var=.35,cell=460)
    # the railway, on its legs
    V=700
    for x in range(2500,4400,150): lay(P,[(x-22,V+4,1),(x-26,V+210+20*math.sin(x),1),(x+26,V+210+20*math.sin(x),1),(x+22,V+4,1)],'#d9c0a4',w=5)
    lay(P,rect(2440,V-26,4460,V+10,3,5),'#e4ccb0',w=6); P.lines(lambda s:s.line([(2440,V-32),(4460,V-32)],6,0,0,c=LN9))
    # fields
    for x,y,w_,c in((300,800,520,'#e8d080'),(1000,760,420,'#c8dc88'),(1700,880,460,'#f0c878'),(2700,1000,520,'#d8dc90'),(3500,1040,480,'#e8cc80')): lay(P,[(x,y),(x+w_*.5,y-36),(x+w_,y+6),(x+w_*.9,y+90),(x+w_*.4,y+110),(x-30,y+80)],c,w=4.5,var=.4); P.lines(lambda s:[s.line([(x+w_*(.1+.15*j),y+4),(x+w_*(.04+.15*j),y+84)],4,1,1,c=(0xb0,0xa0,0x60)) for j in range(6)])
    # a river
    lay(P,[(-60,1080,1),(500,1040),(1100,1100),(1800,1180),(2500,1130),(3300,1230),(4460,1200,1),(4460,1290,1),(3300,1320),(2500,1220),(1800,1270),(1100,1180),(500,1120),(-60,1160,1)],'#7fc4d4',w=6,var=.4)
    # the village
    for x,y,k,r,w_ in((1330,900,1.0,'#c95a48','#fff4dc'),(1490,930,1.15,'#d98a4a','#fbe8c8'),(2060,920,1.1,'#7f8fb0','#fff4dc'),(2230,950,1.2,'#c95a48','#ffe8d0'),(1200,960,1.2,'#8a7aa8','#fff4dc'),(1600,1020,1.3,'#c95a48','#fff0d8'),(2000,1040,1.35,'#d98a4a','#fff4dc')): hut(P,x,y,k,r,w_)
    x,y=1810,980; lay(P,rect(x-46,y-330,x+46,y,2,4),'#fff8e8',w=6); lay(P,[(x-62,y-322,1),(x-10,y-520),(x,y-536,1),(x+10,y-520),(x+62,y-324,1)],'#6fa0a0',w=6,var=.4); lay(P,disc(x,y-240,28),'#fffaf0',w=5); P.lines(lambda s:(s.line([(x,y-240),(x,y-258)],4,0,0,c=LN9),s.line([(x,y-240),(x+12,y-236)],4,0,0,c=LN9))); lay(P,rect(x-18,y-320,x+18,y-280,1,3),'#4a3a50',w=4); lay(P,rect(x+44,y-150,x+260,y,2,4),'#fff4dc',w=6); lay(P,[(x+40,y-146,1),(x+70,y-230,1),(x+250,y-232,1),(x+284,y-148,1)],'#c95a48',w=6)
    [fir(P,x_,y_,k,g) for x_,y_,k in((1080,1000,.8),(1020,1040,.9),(2380,980,.8),(2440,1020,.95),(160,980,.9),(240,1020,1.),(80,1030,.8),(3000,960,.8),(3080,990,.95),(4200,1000,.9),(4100,1040,1.05),(3900,980,.8))]
    lay(P,[(-60,1390)]+[(x,1360+46*math.sin(x*.0014+1)) for x in range(200,4400,300)]+[(4460,1380),(4460,1560,1),(-60,1560,1)],MEA,w=7,var=.4,cell=400); return P
HX,HY=1000,1180                                                              # the doorstep at home
gy=lambda x:1180. if x<1700 else 1180+((x-1700)/1500.)**2*620
def home():
    """our hill. 3600 x 1900. ground about 1180 at the door, falling away to the right"""
    P=Cut(3600,1900); g=random.Random(2)
    lay(P,[(x,gy(x)+6*math.sin(x*.01)) for x in [-60]+list(range(200,3400,200))+[3500]]+[(3560,1960,1),(-60,1960,1)],MEA,w=8,var=.42,cell=460)
    P.cover([(860,1184),(1140,1184),(1500,1330),(2000,1500),(2400,1960,1),(900,1960,1),(980,1500)],'#f0dcae',dens=1.,var=.35,cell=300,rim=0,wob=5)
    x0,x1=300,1560; lay(P,[(x0,1190,1),(x0-8,560,1),(x1+8,556,1),(x1,1190,1)],'#fff4da',w=9,var=.2,cell=520); lay(P,rect(x0-14,1096,x1+14,1194,2,5),'#d9c0a4',w=7); P.lines(lambda s:[s.line([(x,1098),(x+4,1190)],4,0,0,c=LN9) for x in range(380,1560,190)])
    lay(P,[(130,590,1),(330,190),(560,-40),(930,-120),(1300,-40),(1530,190),(1730,588,1),(1500,620),(930,632),(360,622)],'#d4604a',w=9,var=.4,cell=420); P.lines(lambda s:[s.line([(300+q*18,560-q*130+26),(620,600-q*132),(930,606-q*134),(1240,600-q*132),(1560-q*18,560-q*130+26)],5,1,1,c=(0x9c,0x40,0x34)) for q in range(4)])
    x=HX; lay(P,[(x-150,1184,1),(x-150,800),(x-96,712),(x,684),(x+96,712),(x+150,800),(x+150,1184,1)],'#fffaf0',w=7); lay(P,[(x-116,1184,1),(x-116,812),(x-72,742),(x,722),(x+72,742),(x+116,812),(x+116,1184,1)],'#3f8a88',w=8); lay(P,rect(x-190,1176,x+190,1212,2,4),'#e0c8a8',w=7); lay(P,disc(x+84,980,13),'#f4d060',w=5); P.lines(lambda s:[s.shape(rect(x+a,b,x+a+72,b+130,2,3),None,5.5,c=LN9) for a in(-88,16) for b in(810,970)])
    for x in(420,1230): wind9(P,x,760,240,230,g,cur='#d9604c'); lay(P,rect(x-20,1010,x+260,1056,2,4),'#a8683e',w=6); [(P.lines(lambda s:s.line([(x+10+q*44,1012),(x+14+q*44,980)],6,0,0,c=(0x5a,0x90,0x4a))),lay(P,disc(x+14+q*44,972,17),('#e0463f','#f08aa0','#fff0f0')[q%3],w=4.5)) for q in range(6)]
    tufts(P,g,0,3300,lambda x_:gy(x_)+g.uniform(30,560),150,(0x4f,0x8c,0x4c))
    for _ in range(70):
        x_=g.uniform(0,3300); y_=gy(x_)+g.uniform(60,560); c=g.choice(('#fffaf0','#f8d048','#e8806a','#b088d0'))
        if not(860<x_<2300 and y_<1700 and abs(x_-(1000+(y_-1180)*1.4))<220): [P.cover(disc(x_+math.cos(a)*8,y_+math.sin(a)*8,6),c,dens=1.,var=.1,rim=0,wob=.3) for a in np.linspace(0,6.283,6)[:-1]]
    [lay(P,[(x_-13,gy(x_)+30,1),(x_-13,gy(x_)-96,1),(x_,gy(x_)-118,1),(x_+13,gy(x_)-96,1),(x_+13,gy(x_)+30,1)],'#fffaf0',w=5.5) for x_ in range(1780,3240,92)]; [lay(P,[(1760,gy(1760)-d9,1)]+[(x_,gy(x_)-d9) for x_ in range(1900,3240,160)]+[(3240,gy(3240)-d9,1),(3240,gy(3240)-d9+17,1)]+[(x_,gy(x_)-d9+17) for x_ in range(3100,1800,-160)]+[(1760,gy(1760)-d9+17,1)],'#fffaf0',w=5) for d9 in(80,34)]
    return P
CG=1180                                                                      # the ground of the court
def court():
    """a ledge, high up. 4000 x 2000. ground CG. the edge is at x 420. the mountain begins at 2700"""
    P=Cut(4000,2000); g=random.Random(31)
    lay(P,[(2560,CG+10,1),(2500,900),(2600,620),(2560,380),(2720,120),(2860,-60,1),(4060,-60,1),(4060,CG+10,1)],ROCK,w=9,var=.38,cell=420); P.wash([(3300,-60,1),(3240,300,1),(3360,620,1),(3260,CG,1),(4060,CG,1),(4060,-60,1)],ROCKD,.8,.35,0,wob=4)
    lay(P,[(2700,140),(2860,-60,1),(3500,-60,1),(3420,80),(3260,40),(3140,150),(2980,90),(2850,210)],'#fffdf6',w=6,var=.12); P.lines(lambda s:[s.line(q,6,1,1,c=LN9) for q in([(2620,640),(2700,700),(2690,800)],[(3600,260),(3700,340),(3680,460),(3760,520)],[(2760,360),(2850,420)],[(3560,820),(3660,860),(3650,960)])])
    # his cave: a round hole, a shelf, a bed; cups for having won
    lay(P,[(2860,CG+6,1),(2850,840),(2900,700),(3030,620),(3170,616),(3300,690),(3356,840),(3346,CG+6,1)],'#4a4468',w=9,var=.4); P.wash([(2900,CG,1),(2890,860),(2960,740),(3100,690),(3100,CG,1)],'#7a6a90',.7,.4,0,wob=5); lay(P,rect(2960,846,3270,870,2,3),'#c98a4a',w=6)
    for x,k in((3000,1.),(3080,1.3),(3170,1.05),(3240,.8)): lay(P,[(x-22*k,846-60*k,1),(x+22*k,846-60*k,1),(x+14*k,846-26*k),(x+5*k,846-16*k),(x+16*k,846,1),(x-16*k,846,1),(x-5*k,846-16*k),(x-14*k,846-26*k)],'#f0c040',w=5)
    lay(P,rect(3090,1080,3340,1120,2,4),'#a8683e',w=6); lay(P,[(3086,1086),(3110,1030),(3200,1040),(3336,1050),(3344,1086)],'#e88a7c',w=6); lay(P,[(3270,1050),(3276,1012),(3334,1008),(3344,1050)],'#fffaf0',w=5)
    # the shelf itself: clay, and below it a long way of rock
    lay(P,[(424,CG,1),(4060,CG,1),(4060,CG+330,1),(700,CG+330,1),(470,CG+240),(400,CG+90)],CLAY,w=9,var=.28,cell=520); P.top(lambda s:(s.line([(560,CG+118),(2860,CG+118)],15,0,0,c='#fffaf0'),s.line([(2440,CG+12),(2520,CG+118),(2660,CG+316)],14,0,0,c='#fffaf0'),s.line([(1500,CG+118),(1530,CG+316)],13,0,0,c='#fffaf0')))
    P.lines(lambda s:[s.line([(x_,y_),(x_+g.uniform(30,110),y_+2)],4,1,1,c=(0xc0,0x58,0x40)) for x_,y_ in[(g.uniform(520,3900),g.uniform(CG+24,CG+310)) for _ in range(90)]])
    lay(P,[(424,CG+90),(560,CG+300,1),(4060,CG+318,1),(4060,2060,1),(900,2060,1),(760,1840),(560,1640)],ROCK,w=9,var=.4,cell=420); P.lines(lambda s:[s.line(q,6,1,1,c=LN9) for q in([(700,1600),(840,1680),(830,1800)],[(1500,1560),(1580,1660),(1540,1800)],[(2300,1580),(2420,1640),(2400,1780)])]); P.lines(lambda s:s.line([(430,CG+92),(560,CG+306),(1400,CG+318),(4060,CG+320)],7,0,0,c=LN9)); return P
ST9=[(500,3420),(900,3090),(1200,2720),(1480,2360),(1380,1960),(1640,1560),(1880,1160),(1980,760),(2180,380)]
def crag():
    """the way up. 2600 x 3600: a wall on the right, steps"""
    P=Cut(3400,3600); g=random.Random(41); W9=[(300,3660,1),(380,3420,1)]
    for x,y in ST9: W9+=[(x-30,y,1),(x+230,y+8,1)]
    lay(P,W9+[(2420,40,1),(3460,-60,1),(3460,3660,1)],ROCK,w=9,var=.4,cell=460); P.wash([(2100,3660,1),(2020,3000,1),(2160,2500,1),(2060,1900,1),(2260,1300,1),(2230,700,1),(2420,40,1),(3460,-60,1),(3460,3660,1)],ROCKD,.75,.35,0,wob=5); [P.wash([(x+226,y+10,1),(x+252,y-10,1),(ST9[k+1][0]-30 if k<8 else x+300,(ST9[k+1][1] if k<8 else y-300)+10,1),(ST9[k+1][0]+40 if k<8 else x+380,(ST9[k+1][1] if k<8 else y-300)+60,1),(x+330,y+30,1)],ROCKD,.6,.4,0,wob=4) for k,(x,y) in enumerate(ST9[:8])]
    for x,y in ST9: P.cover([(x-34,y+4),(x+60,y-10),(x+234,y+4),(x+200,y+30),(x+90,y+22),(x+20,y+36)],'#fffdf6' if y<1700 else MEA,dens=1.,var=.2,rim=.1,wob=3)
    P.lines(lambda s:[s.line([(x_,y_),(x_+g.uniform(20,80),y_+g.uniform(40,110)),(x_+g.uniform(0,60),y_+g.uniform(130,210))],6,1,1,c=LN9) for x_,y_ in[(g.uniform(1700,3300),g.uniform(600,3400)) for _ in range(44)]]); [fir(P,x_,y_,k,g) for x_,y_,k in((420,3424,1.3),(640,3426,1.),(1000,3096,.9),(1330,2726,.8))]; return P
def farm():
    """the farm. 3400 x 1600. ground 1100: a kennel at 700, a dung heap at 1500, a barn from 2100, a fence"""
    P=Cut(3400,1600); g=random.Random(51); G=1100
    lay(P,[(-60,760)]+[(x,730+40*math.sin(x*.003)) for x in range(200,3400,300)]+[(3460,760),(3460,G+40,1),(-60,G+40,1)],'#a8d098',w=6,var=.35); [fir(P,x_,800+g.uniform(-20,40),g.uniform(.8,1.1),g,'#6fa58c') for x_ in(120,240,1100,1240,1330,1880)]
    lay(P,[(2080,G+6,1),(2070,380,1),(3300,376,1),(3310,G+6,1)],'#c85a46',w=9,var=.35,cell=420); P.lines(lambda s:[s.line([(x,380),(x+3,G)],5,0,0,c=(0x8c,0x38,0x30)) for x in range(2140,3300,70)]); lay(P,[(1980,410,1),(2160,120,1),(3240,116,1),(3400,408,1)],'#7a6a80',w=9,var=.4); lay(P,rect(2440,560,2940,G+4,2,4),'#5a3448',w=8); [lay(P,q,'#fff4dc',w=7) for q in(rect(2410,536,2970,566,2,3),rect(2410,540,2440,G+4,2,3),rect(2940,540,2970,G+4,2,3))]
    lay(P,[(-60,G,1),(3460,G,1),(3460,1660,1),(-60,1660,1)],MEA,w=8,var=.42,cell=440); P.cover([(2380,G+6),(3000,G+6),(3300,1660,1),(1500,1660,1)],'#e8cfa0',dens=1.,var=.35,rim=0,wob=5)
    for x in range(-20,2080,170): lay(P,rect(x-14,G-150,x+14,G+24,2,3),'#d9b080',w=6)
    [lay(P,[(-60,G-y9,1),(1000,G-y9-8),(2070,G-y9,1),(2070,G-y9+26,1),(1000,G-y9+18),(-60,G-y9+26,1)],'#e4c090',w=6) for y9 in(130,66)]
    lay(P,[(470,G+60,1),(466,G-200,1),(934,G-204,1),(930,G+60,1)],'#d99a4a',w=8,var=.35); lay(P,[(410,G-186,1),(700,G-400,1),(990,G-190,1)],'#c95a48',w=8,var=.4); lay(P,[(590,G+58,1),(588,G-70),(640,G-136),(700,G-152),(760,G-136),(812,G-70),(810,G+58,1)],'#4a3040',w=7)
    lay(P,[(1200,G+80,1),(1290,G-40),(1400,G-130),(1520,G-176),(1640,G-140),(1760,G-30),(1850,G+80,1)],'#a87a48',w=8,var=.5); P.lines(lambda s:[s.line([(x_,y_),(x_+30,y_-14)],5,1,1,c=(0xe0,0xb8,0x68)) for x_,y_ in[(g.uniform(1300,1720),G-g.uniform(-60,90)) for _ in range(40)]]); tufts(P,g,0,3400,lambda x:g.uniform(G+60,1560),90,(0x4f,0x8c,0x4c)); return P
def tower():
    """the top of the church, 2400 x 1700. the bell hangs at (1200,500) in a big opening"""
    P=Cut(2400,1700); g=random.Random(61); x=1200; lay(P,[(x-380,1760,1),(x-376,250,1),(x+376,246,1),(x+380,1760,1)],'#fff6e0',w=9,var=.2,cell=460); lay(P,[(x-450,270,1),(x-250,60),(x-140,-60,1),(x+140,-60,1),(x+250,60),(x+450,266,1)],'#5f9a9a',w=9,var=.4); lay(P,rect(x-420,250,x+420,296,3,5),'#d9c0a4',w=7)
    lay(P,[(x-256,1150,1),(x-256,620),(x-180,460),(x,400),(x+180,460),(x+256,620),(x+256,1150,1)],'#8a7a9a',w=9,var=.35); P.wash([(x-250,1146,1),(x-250,640),(x-170,480),(x-60,430),(x-120,700),(x-130,1146,1)],'#4a3f66',.7,.3,0,wob=4); lay(P,rect(x-310,1140,x+310,1190,3,5),'#d9c0a4',w=7); bricks(P,x-350,1240,x+340,1640,g,'#e8c8a0',12); lay(P,rect(x-262,470,x+262,506,2,4),'#a8683e',w=7); return P
def tree():
    """by the river: a tree in blossom, a bench. 3000 x 1600, ground 1120"""
    P=Cut(3000,1600); g=random.Random(71); G=1120
    lay(P,[(-60,740)]+[(x,700+40*math.sin(x*.003+1)) for x in range(200,3000,300)]+[(3060,740),(3060,G,1),(-60,G,1)],'#a8d098',w=6,var=.35); [fir(P,x_,790+g.uniform(-20,40),g.uniform(.7,1.),g,'#6fa58c') for x_ in(140,300,420,2300,2460,2700,2820)]
    lay(P,[(-60,900,1),(500,880),(1200,930),(2000,900),(3060,940,1),(3060,1030,1),(2000,1000),(1200,1040),(500,990),(-60,1010,1)],'#7fc4d4',w=6,var=.4); P.lines(lambda s:[s.line([(x_,y_),(x_+60,y_+3)],4,1,1,c=(0xd8,0xf0,0xf4)) for x_,y_ in[(g.uniform(0,2900),g.uniform(920,980)) for _ in range(34)]])
    lay(P,[(-60,G-60),(700,G-90),(1500,G-70),(2300,G-96),(3060,G-60),(3060,1660,1),(-60,1660,1)],MEA,w=8,var=.42,cell=440); tufts(P,g,0,3000,lambda x:g.uniform(G,1560),80,(0x4f,0x8c,0x4c))
    lay(P,[(560,G+40),(610,G-120),(600,G-420),(520,G-620),(570,G-640),(660,G-480),(760,G-640),(810,G-610),(720,G-420),(716,G-120),(790,G+44),(680,G+20)],'#9a6a4a',w=8,var=.45)
    for x,y,r,c in((360,360,190,'#f6b8c8'),(660,240,240,'#f9c8d4'),(960,370,200,'#f4aac0'),(520,480,170,'#f9c8d4'),(820,500,180,'#f6b8c8')): lay(P,[(x+math.cos(a)*r*(1+.08*math.sin(a*6+x)),y+math.sin(a)*r*.82*(1+.08*math.cos(a*5+x))) for a in np.linspace(0,6.283,18,endpoint=False)],c,w=7,var=.45)
    for _ in range(90): x_,y_=g.uniform(200,1120),g.uniform(90,620); (x_-660)**2/480.**2+(y_-370)**2/290.**2<1 and [P.cover(disc(x_+math.cos(a)*9,y_+math.sin(a)*9,6),'#fff2f4',dens=1.,var=.1,rim=0,wob=.3) for a in np.linspace(0,6.283,6)[:-1]]
    for _ in range(60): x_,y_=g.uniform(200,1500),g.uniform(G-30,G+300); P.cover(disc(x_,y_,6),'#f9c8d4',dens=1.,var=.2,rim=0,wob=.5)
    return P
def crest():
    """grass to stand on. 4400 x 1000, the top at 90"""
    P=Cut(4400,1000); g=random.Random(81); f=lambda x:90+30*math.sin(x*.0016+.4)+8*math.sin(x*.009); lay(P,[(-60,f(-60))]+[(x,f(x)) for x in range(200,4400,250)]+[(4460,f(4460)),(4460,1060,1),(-60,1060,1)],MEA,w=8,var=.42,cell=460); tufts(P,g,0,4400,lambda x:f(x)+g.uniform(40,800),170,(0x4f,0x8c,0x4c))
    for _ in range(80): x_=g.uniform(0,4400); y_=f(x_)+g.uniform(60,800); c=g.choice(('#fffaf0','#f8d048','#e8806a','#b088d0')); [P.cover(disc(x_+math.cos(a)*8,y_+math.sin(a)*8,6),c,dens=1.,var=.1,rim=0,wob=.3) for a in np.linspace(0,6.283,6)[:-1]]
    return P
def other():
    """the other side of the mountain. 3000 x 1500, ground 1080: rock on the left up to about 1150, then a meadow"""
    P=Cut(3000,1500); g=random.Random(91); G=1080
    lay(P,[(-60,G+40,1),(-60,-60,1),(760,-60,1),(900,160),(860,380),(1010,560),(990,800),(1120,940),(1150,G+40,1)],ROCK,w=9,var=.4,cell=420); P.wash([(420,G+40,1),(480,700,1),(380,400,1),(500,-60,1),(760,-60,1),(900,160),(860,380),(1010,560),(990,800),(1120,940),(1150,G+40,1)],ROCKD,.8,.35,0,wob=4)
    P.lines(lambda s:[s.line(q,6,1,1,c=LN9) for q in([(180,300),(260,380),(240,480)],[(140,760),(230,820)],[(320,120),(380,190)],[(260,960),(330,1010)])])
    lay(P,[(-60,G+20),(600,G-6),(1300,G+4),(2100,G-14),(3060,G+20),(3060,1560,1),(-60,1560,1)],MEA,w=8,var=.42,cell=440); tufts(P,g,0,3000,lambda x:g.uniform(G+40,1440),90,(0x4f,0x8c,0x4c))
    for _ in range(50): x_,y_=g.uniform(0,2980),g.uniform(G+50,1440); c=g.choice(('#fffaf0','#f8d048','#e8806a')); [P.cover(disc(x_+math.cos(a)*8,y_+math.sin(a)*8,6),c,dens=1.,var=.1,rim=0,wob=.3) for a in np.linspace(0,6.283,6)[:-1]]
    return P
def shade(n,o,mul,add=(0,0,0),sat=.62):
    a=cv2.imread(OUT+f'bg_{n}.png',-1).astype(np.float32); L=a[...,:3]@np.array([.114,.587,.299],np.float32); b=a[...,:3]*sat+L[...,None]*(1-sat); a[...,:3]=np.clip(b*np.array(mul[::-1],np.float32)+np.array(add[::-1],np.float32),0,255); cv2.imwrite(OUT+f'bg_{o}.png',a.astype(np.uint8)); print(o,flush=True)
ALL=dict(sky1=sky1,sky2=sky2,sky3=sky3,sky4=sky4,far1=far1,horn=horn,vale=vale,home=home,court=court,crag=crag,farm=farm,tower=tower,tree=tree,crest=crest,other=other)
NI=((.36,.44,.74),(10,16,34)); STO=((.52,.48,.68),(6,4,16)); EV=((1.06,.85,.70),(12,2,4),.92)
def lit_():
    """somebody's still up"""
    d=cv2.imread(OUT+'bg_home.png',-1).astype(np.float32); n=cv2.imread(OUT+'bg_homen.png',-1).astype(np.float32); m=np.zeros(d.shape[:2],np.float32)
    for x in(420,1230): m[764:986,x+4:x+236]=1
    m=cv2.GaussianBlur(m,(5,5),0)[...,None]; w=np.clip(d[...,:3]*np.array([.62,.90,1.06],np.float32),0,255); n[...,:3]=n[...,:3]*(1-m)+w*m
    for x in(420,1230): yy,xx=np.mgrid[0:n.shape[0],0:n.shape[1]].astype(np.float32); g9=np.clip(1-np.hypot((xx-x-120)/330.,(yy-875)/260.),0,1)**1.5; n[...,:3]=np.clip(n[...,:3]+(g9*(1-m[...,0])*(n[...,3]/255.))[...,None]*np.array([20,70,110],np.float32),0,255)
    cv2.imwrite(OUT+'bg_homen.png',n.astype(np.uint8))
    v=cv2.imread(OUT+'bg_valen.png',-1)
    for x,y,k in((1330,900,1.0),(1490,930,1.15),(2060,920,1.1),(2230,950,1.2),(1200,960,1.2),(1600,1020,1.3),(2000,1040,1.35)):
        for q in(-1,1): a=(int(x+q*30*k-12*k),int(y-56*k)); b=(int(x+q*30*k+12*k),int(y-30*k)); cv2.rectangle(v,a,b,(110,214,255,255),-1); cv2.rectangle(v,a,b,(60,40,50,255),3)
    cv2.imwrite(OUT+'bg_valen.png',v); print('lit',flush=True)
def tints():
    for n in('far1','horn','vale','home','court'): shade(n,n+'n',*NI)
    for n in('far1','horn','court','vale','farm','crest'): shade(n,n+'s',*STO)
    for n in('far1','horn','vale','court'): shade(n,n+'e',*EV)
    for n in('farm','tower','tree','crest'): shade(n,n+'e',*EV)
    lit_()
if __name__=='__main__':
    for n in sys.argv[1:] or ALL: sv(n,ALL[n]()) if n!='tints' else tints()
