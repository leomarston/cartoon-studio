"""The storyboard of "The Bell", second round: the beats a stranger missed, and the ones he couldn't read. Used by board.py"""
from board import *
import board as BD
INK='#0b1418'
def ell(cx,cy,rx,ry,n=24,rot=0.): return ' '.join(f"{'M' if i==0 else 'L'} {cx+rx*cos(a)*cos(rot)-ry*sin(a)*sin(rot)},{cy+rx*cos(a)*sin(rot)+ry*sin(a)*cos(rot)}" for i,a in enumerate(np.linspace(0,2*pi,n,endpoint=False)))+' Z'
def low(p,hy,vx,far_=True,seed=1):
    """the yard seen from the planks: all lines run to one point"""
    r=random.Random(seed); p.fill(f"M 0,{hy} L {W},{hy} L {W},{H} L 0,{H} Z",hb.B['ground'])
    for i in range(-16,17):
        a=vx+i*62; b=vx+i*470; p.line(f"M {a},{hy} L {b},{H+20}",.8 if i%2 else 1.4,c=hb.B['ground_d'],taper=.3,a=.9)
        if i%3==0: p.fill(f"M {a},{hy} L {a+62},{hy} L {b+470},{H+20} L {b},{H+20} Z",hb.B['ground_d'],.28)
        for k in range(2): u=r.uniform(.15,.95); y=hy+(H-hy)*u**1.4; f=(y-hy)/(H+20-hy); xa=a+(b-a)*f; xb=xa+62+408*f; p.line(f"M {xa},{y} L {xb},{y-2}",.9,c=hb.B['ground_d'],a=.9)
def skyonly(p,camx=900,y=700,zoom=1.): hb.back(p.c,camx=camx,zoom=zoom,camy=y,only=('sky','far'))
def dark(p,col='#0b1a20',k=.86):
    """everything until p.c.restore() turns into a dark shape against the light"""
    c=skia.Color4f(skia.Color(*[int(col[i:i+2],16) for i in(1,3,5)])); m=[(1-k),0,0,0,k*c.fR, 0,(1-k),0,0,k*c.fG, 0,0,(1-k),0,k*c.fB, 0,0,0,1,0]
    p.c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m)))
def swirl(p,cx,cy,rx,ry,n=5,a0=0.,w=5.,turn=1.5,dy=0.,al=.95):
    for i in range(n): b=a0+i*2.3; L=' '.join(f"{'M' if j==0 else 'L'} {cx+(rx+26*i)*cos(a)},{cy+dy*(i-(n-1)/2)+(ry+8*i)*sin(a)}" for j,a in enumerate(np.linspace(b,b+turn,14))); dash_(p,L,w*(1-.1*i),al)
def flipx(q): a=q if isinstance(q,np.ndarray) else np.ascontiguousarray(q.rgb()); return np.ascontiguousarray(a[:,::-1])

def b06b():                                                      # something heavy went this way, on pointed legs
    p=Pen(W,H,'#17343c'); p.lw=4.6; hb.back(p.c,camx=-60,camy=300,zoom=1.15,only=('sky','far')); VX=1360; low(p,430,VX); moon_(p,VX+20,300,190); p.fill(f"M 0,430 L {W},430 L {W},520 L 0,520 Z",hb.B['ground'])
    low(p,430,VX)
    p.push(VX-1223,0)
    p.fill("M 700,440 L 760,372 L 830,392 L 900,340 L 990,372 L 1040,352 L 1080,300 L 1130,268 L 1260,262 L 1330,300 L 1372,352 L 1440,330 L 1520,384 L 1600,360 L 1720,440 Z",'#0f2027'); p.fill("M 1096,300 L 1112,196 L 1150,150 L 1216,140 L 1232,176 L 1162,184 L 1138,226 L 1136,300 Z",'#0f2027'); p.shape("M 1196,122 L 1262,140 L 1246,208 L 1184,190 Z",'#0f2027',w=.4)
    for i in range(2): r=60+30*i; p.line(' '.join(f"{'M' if j==0 else 'L'} {1290+r*cos(a)},{230+r*sin(a)}" for j,a in enumerate(np.linspace(-.6,.6,7))),3.4-i,c='#0f2027',taper=.4)
    p.pop()
    E1=430; p.shape(f"M {VX-18},432 L {VX+18},432 L 1010,1100 L 560,1100 Z",'#1c3c40',f"M {VX-18},432 L {VX-4},432 L 740,1100 L 560,1100 Z",'#122a2f',w=.8); p.line(f"M {VX+20},440 L 1040,1040",2.4,c=hb.B['water_l'],a=.6)
    for i,u in enumerate((.07,.13,.21,.32,.47,.66,.90)):
        y=430+650*u; cx=VX+(785-VX)*u; s=.14+1.5*u
        for sg in(-1,1):
            x=cx+sg*(40+390*u)+(-1)**i*16*s
            with p.push(x,y,s): p.shape("M -46,2 L -12,-18 L 40,-12 L 52,6 L 10,20 L -34,16 Z",'#0f2027',w=.8); p.line("M -58,-10 L -40,-24",1.1); p.line("M 56,-14 L 78,-22 L 74,-8",1.1); p.line("M 6,24 L 20,42",1.1)
    # his legs. He stands beside it
    p.push(-900,0)
    p.shape("M 1010,-30 L 960,250 L 1010,300 L 1080,262 L 1150,316 L 1240,270 L 1330,322 L 1420,262 L 1500,300 L 1450,-30 Z",C['sail'],"M 1000,-30 L 950,260 L 1010,300 L 1080,262 L 1120,300 L 1160,-30 Z",C['sail_s']); p.shape("M 1330,-30 L 1360,140 L 1330,322 L 1420,262 L 1500,300 L 1450,-30 Z",C['red'],"M 1330,-30 L 1340,140 L 1330,322 L 1390,280 L 1380,-30 Z",C['red_s'],w=.9)
    for x,c,cs,d in((1080,C['boot'],'#2b4f45',60),(1330,C['boot2'],'#4e2f20',90)):
        p.shape(f"M {x-10},290 L {x+100},286 L {x+104},560 L {x-14},560 Z",'#2b2a30',w=.9); y=560+d
        p.shape(f"M {x-54},{y-150} L {x+136},{y-160} L {x+140},{y+40} L {x+170},{y+150} L {x+120},{y+196} L {x-70},{y+200} L {x-96},{y+140} L {x-60},{y+30} Z",c,f"M {x-60},{y-150} L {x+20},{y-155} L {x+4},{y+200} L {x-100},{y+200} Z",cs); p.line(f"M {x-88},{y+146} L {x+164},{y+140}",2.); p.shape(f"M {x-66},{y-164} L {x+148},{y-176} L {x+144},{y-120} L {x-60},{y-112} Z",cs,w=.9)
    p.pop()
    with p.push(1640,1040,-2.5,2.5,rot=-10): bell.dhead(p,eye=1.,ear=.3,look=5)                                    # and a nose on the ground
    for i in range(3): dash_(p,f"M {1300-i*26},{830-i*30} Q {1270-i*30},{784-i*30} {1290-i*40},{748-i*30}",4.)
    return p
def b09b():                                                      # give it back! No. Mine.
    p=Pen(W,H,'#17343c'); p.lw=4.6; hb.back(p.c,camx=560,camy=-60,zoom=1.1,only=('sky','far','mid')); low(p,820,520,seed=3); hb.shadow(p,1360,1010,800)
    with p.push(1440,1020,-1.02,1.02): cast.dredger(p,arm=False,lampdir=-58)
    # held to the chest like a doll
    with p.push(1086,560,1.5,rot=12): sleep.clapper(p,0)
    L="M 1290,560 L 1330,850 L 1150,800"; p.line(L,40,taper=1); p.line(L,32,c=C['iron_l'],taper=1); p.shape("M 1290,806 L 1372,816 L 1368,892 L 1288,888 Z",C['must'])
    with p.push(1190,790,1.0,rot=118): cast.bucket(p,20)
    for sg in(-1,1): 
        for i in range(2): r=210+44*i; dash_(p,' '.join(f"{'M' if j==0 else 'L'} {1400+r*1.1*cos(a)},{150+r*.75*sin(a)}" for j,a in enumerate(np.linspace(pi/2+sg*1.35-.4,pi/2+sg*1.35+.4,8))),6.-1.4*i)
    hb.shadow(p,330,1040,200)
    with at(p,370,1050,1.5,1,6): cast.wick(p,mood=2,brow=10,arm=-122,farm=-96)
    [dash_(p,f"M {740+14*i},{500+46*i} L {880-20*i},{470+44*i}",5.) for i in range(3)]
    dogat(p,150,1064,.86,bell.bark); return p
def b09c():                                                      # the wind comes out of the planks. He reaches for the hood
    p=Pen(W,H,'#17343c'); p.lw=4.8; hb.back(p.c,camx=300,camy=-150,zoom=1.35,only=('sky','far','mid')); low(p,900,960,seed=5)
    with p.push(960,1020,1.92): keys.grab(p,.55)
    swirl(p,960,960,430,70,5,.3,8.,2.0); swirl(p,960,800,390,60,3,2.,6.,1.5); swirl(p,960,190,500,70,3,4.,5.,1.2,al=.8)
    for x,y,r,s in((420,560,20,1.),(1500,640,-30,1.2),(1420,300,50,.7),(520,250,-20,.6)):
        with p.push(x,y,s,rot=r): p.shape("M -70,-14 L 64,-24 L 74,8 L -60,20 Z",'#6a5138',w=.9)
    dogat(p,330,1050,1.0,bell.duck,-1); return p
def b09d():                                                      # and the coat is full of weather
    p=Pen(W,H,'#17343c'); p.lw=4.8; hb.back(p.c,camx=260,camy=-190,zoom=1.35,only=('sky','far','mid')); low(p,960,960,seed=5)
    p.fill(ell(990,1010,430,40),'#1c3c40',.8)
    with p.push(960,900,1.26,rot=-7): keys.bag(p,'full','star',.42,hole=.34,bootlift=0)
    swirl(p,960,930,470,80,5,1.,9.,1.9); swirl(p,960,240,600,110,4,2.6,7.,1.3)
    for a,l in((-2.7,1.),(-2.2,.8),(-.9,.8),(-.4,1.),(-1.5,.6)): dash_(p,f"M {960+560*cos(a)},{420+400*sin(a)} L {960+(560+200*l)*cos(a)},{420+(400+150*l)*sin(a)}",8.)
    with p.push(1530,330,.95,rot=196): cast.face(p,eye=1.2,brow=-1,mouth=0)                                        # there goes the patch
    dash_(p,"M 1180,250 Q 1330,150 1450,230",5.); return p
def b14b():                                                      # full up to the eyes. And there, a drainpipe
    p=Pen(W,H,'#17343c'); p.lw=4.6; hb.back(p.c,camx=60,camy=0,zoom=1.,only=('sky','far','mid')); low(p,770,700,seed=8)
    # the corner of the street: behind it lights, and people who go to bed early
    for x0,x1,t0,t1,c,cs in((1470,1640,300,350,'#4a3a3e','#33282d'),(1640,1780,250,300,'#35565c','#27434a'),(1780,1880,420,440,'#5a4f45','#403831')):
        p.shape(f"M {x0},{t0+90} L {x0},810 L {x1},796 L {x1},{t1+90} Z",c,f"M {x0},{t0} L {x0+30},{t0} L {x0+30},810 L {x0},810 Z",cs); p.shape(f"M {x0-14},{t0+96} L {x0+34},{t0} L {x1-10},{t1+6} L {x1+12},{t1+94} Z",'#27333b')
        for k in range(3):
            for m in range(2): xx=x0+34+m*(x1-x0-60)*.55; yy=t0+140+k*120; yy<690 and p.shape(f"M {xx},{yy} L {xx+34},{yy-2} L {xx+34},{yy+52} L {xx},{yy+54} Z",C['lamp'] if (k+m)%2 else '#e0b84f',w=.8)
    for x,k in((1560,1.),(1720,.7),(1840,.5)): p.line(f"M {x},{840-20*(1-k)} L {x},{840-20*(1-k)-190*k}",4.*k,taper=1); p.shape(f"M {x-20*k},{820-190*k-46*k} L {x+20*k},{820-190*k-46*k} L {x+13*k},{820-190*k} L {x-13*k},{820-190*k} Z",C['lamp'],w=.8)
    p.fill("M 1440,800 L 1940,780 L 1940,1100 L 1440,1100 Z",hb.B['ground']); p.shape("M 1210,-30 L 1210,1010 L 1470,960 L 1470,-30 Z",'#4b666b',"M 1210,-30 L 1210,1010 L 1280,1000 L 1280,-30 Z",'#2f474c')
    for x,y in((1260,160),(1360,420),(1250,640),(1380,820),(1290,900)): p.line(f"M {x},{y} L {x+44},{y-3} L {x+44},{y+18}",.9)
    def pipe():
        q="M 1520,170 L 1300,170 Q 1196,170 1196,280 L 1196,420 Q 1194,520 1104,524"
        p.line(q,46,taper=1); p.line(q,38,c='#8fa3a0',taper=1); p.line("M 1520,158 L 1300,158 Q 1184,160 1184,280 L 1184,420 Q 1182,508 1104,512",9,c='#c5d3cb',taper=1); p.shape("M 1070,484 L 1112,492 L 1112,556 L 1070,566 Z",'#6d8280',w=1.); p.shape("M 1500,138 L 1546,126 L 1546,214 L 1500,202 Z",'#6d8280',w=1.)
        p.shape("M 1160,300 L 1232,300 L 1252,350 L 1232,402 L 1160,402 L 1140,350 Z",'#8fa3a0',"M 1210,300 L 1260,300 L 1260,402 L 1210,402 Z",'#6d8280'); p.shape("M 1364,138 L 1392,138 L 1392,202 L 1364,202 Z",'#4a5a5a',w=.9)      # it swallows
        for sg in(-1,1): [dash_(p,f"M {1196+sg*82},{330+k*30} L {1196+sg*116},{322+k*40}",4.) for k in range(2)]
        dash_(p,"M 1560,172 Q 1660,120 1740,180 Q 1810,236 1950,150",9.); dash_(p,"M 1564,196 Q 1650,210 1720,250 Q 1800,300 1950,250",6.); dash_(p,"M 1564,146 Q 1640,70 1760,90",5.)
    # he, twice as wide as before
    p.fill(ell(570,1016,470,40),'#1c3c40',.8)
    with at(p,570,1010,1.25): cast.boot(p,1.5)
    with p.push(560,1010,1.95,1.12,rot=5): cast.gale(p,eye=-1,brow=-.2,mouth=2,near=False,far=False,flap=.5)
    pipe()
    with p.push(980,800,1.6,rot=-52): cast.slab(p)
    # and the claw is on its way
    with p.push(170,330,1.9,rot=-52): cast.bucket(p,40)
    p.line("M -40,60 L 150,300",40,taper=1); p.line("M -40,60 L 150,300",32,c=C['iron_l'],taper=1)
    [dash_(p,f"M {40+80*i},{150-50*i} L {150+80*i},{260-50*i}",5.) for i in range(3)]
    return p
def moon_(p,x,y,r): p.fill(ell(x,y,r,r,28),hb.B['moon'])
def b18():                                                       # somebody lives in there. He has climbed out to hear better
    p=Pen(W,H,'#17343c'); p.lw=4.8; hb.back(p.c,camx=900,camy=-200,zoom=1.5,only=('sky',)); moon_(p,1010,420,430)
    headbig(p,1500,2560,2.35,lampdir=-4,lid=0)
    with p.push(1010,398,1.75,rot=-3): keys.crab(p,up=1.,snap=.9,anger=-.35,look=-3)
    dash_(p,"M -20,560 Q 180,470 330,560 Q 470,640 620,540",7.)
    for x,y,s in((150,390,1.),(330,330,.86),(500,360,.74)): p.fill(ell(x,y,24*s,20*s),C['wind_l'],.95),p.line(f"M {x+20*s},{y-8*s} L {x+24*s},{y-100*s}",4.*s,c=C['wind_l'],taper=1)
    return p
def bottle_(p,x,y,s,rot=0.):
    with p.push(x,y,s,rot=rot): town.bottle(p,190,.5,0.,0.,0)
def b18b():                                                      # once more, please
    p=Pen(W,H,'#17343c'); p.lw=4.8; hb.back(p.c,camx=300,camy=-160,zoom=1.5,only=('sky','far'))
    p.shape("M -40,-40 L 640,-40 L 760,180 L 700,420 L 560,1100 L -40,1100 Z",C['storm'],"M -40,-40 L 140,-40 L 200,500 L 60,1100 L -40,1100 Z",C['storm_s']); p.shape("M -40,-40 L 720,-40 L 830,40 L 640,120 L 420,60 L 200,130 L -40,70 Z",C['red'],"M -40,10 L 830,40 L 640,120 L 420,60 L 200,130 L -40,70 Z",C['red_s'])
    with p.push(400,470,3.6,rot=4): cast.face(p,eye=1.05,brow=-1,mouth=1)
    p.shape("M -40,820 L 260,760 L 520,880 L 640,1100 L -40,1100 Z",C['sail'],"M -40,940 L 300,860 L 560,1100 L -40,1100 Z",C['sail_s'])
    with p.push(560,960,2.5,rot=-14): cast.slab(p)
    bottle_(p,880,930,2.15,10)
    with p.push(560,960,2.5,rot=-14): p.shape("M 20,-66 L 34,-112 L 78,-138 L 104,-122 L 84,-100 L 74,-70 Z",C['hand']); p.fill("M 14,-56 L 80,-72 L 84,-60 L 20,-44 Z",C['hand']); p.shape("M 116,-30 L 196,-30 L 208,-4 L 120,2 Z",C['hand'],w=.9); p.shape("M 112,8 L 188,14 L 182,38 L 114,34 Z",C['hand'],w=.9)
    with p.push(1960,2300,-1.85,1.85): cast.dredger(p,arm=False,lampdir=-2)
    with p.push(1500,560,1.55,rot=-4): keys.crab(p,up=1.,snap=1.6,anger=-.5,look=-6)
    [dash_(p,f"M {1290-20*i},{330-40*i} Q {1350},{290-40*i} {1410+10*i},{320-40*i}",4.6) for i in range(2)]
    return p
def b21(): return flipx(BD.b21())
def b28(): return flipx(BD.b28())
def b27(): return flipx(BD.b27())
def b29(): return flipx(BD.b29())
def b23():                                                       # he holds it out, and doesn't let go. Nobody pulls
    p=Pen(W,H,'#17343c'); p.lw=4.8; hb.back(p.c,camx=300,camy=-160,zoom=1.5,only=('sky','far')); low(p,900,1000,seed=4)
    with p.push(40,1010,4.6,rot=-4): cast.slab(p)
    with p.push(1070,650,2.35,rot=84): sleep.clapper(p,0)
    with p.push(1480,850,2.75,rot=6): keys.crab(p,up=1.,snap=-.9,anger=.25,look=-5)
    [dash_(p,f"M {330-10*i},{560-44*i} Q {420},{520-44*i} {520+10*i},{560-44*i}",4.6) for i in range(2)]
    return p
def b24b():                                                      # there. That's where it belongs
    p=Pen(W,H,'#17343c'); p.lw=4.8; hb.back(p.c,camx=1500,camy=0,only=('sky',)); sea(p,470); p.fill("M 0,300 L 640,330 L 760,470 L 0,480 Z",'#a3c2b8',.75); p.fill("M 0,360 L 420,380 L 560,470 L 0,480 Z",'#d5e2d6',.6)
    for x,y,k in((1500,520,1.1),(1610,540,1.5),(1740,516,1.)):
        with p.push(x,y,k): p.shape("M -60,10 L -40,-34 L -22,-28 L -4,-78 L 18,-44 L 34,-52 L 62,10 Z",'#0f2027',w=.5)
    with p.push(1330,520,.62): mappic.ship(p,0,0,1.,full=.6,lean=5)
    p.shape("M -20,700 L 560,640 L 1080,588 L 1200,600 L 1120,640 L 700,760 L 500,1100 L -20,1100 Z",hb.B['ground'],"M -20,800 L 600,690 L 1200,602 L 1120,640 L 700,760 L 500,1100 L -20,1100 Z",hb.B['ground_d']); 
    with p.push(980,612,.34): bell.tower(p,0.)
    ring_(p,1040,470,150,1,0,2*pi,3.,.0)
    # from behind, nearly black: the two of them and the dog
    dark(p,k=.80)
    p.shape("M -40,1100 L -40,470 L 90,360 L 240,330 L 300,220 L 420,170 L 540,220 L 590,330 L 700,390 L 760,520 L 700,700 L 640,1100 Z",C['storm'],w=1.); p.shape("M 276,340 L 290,200 L 420,140 L 560,200 L 590,340 L 440,390 Z",C['red'],"M 276,340 L 290,200 L 400,150 L 400,380 Z",C['red_s']); p.shape("M -40,520 L 90,350 L 260,330 L 330,420 L 120,560 Z",C['sail'],w=.9); p.shape("M 760,520 L 700,380 L 570,340 L 520,420 L 640,560 Z",C['sail'],w=.9)
    with p.push(1760,1330,1.35,1.35): cast.dredger(p,arm=False,lampdir=-30)
    p.c.restore()
    dark(p,k=.62); p.line("M 1640,780 L 1440,900 L 1330,790",30,taper=1); p.line("M 1640,780 L 1440,900 L 1330,790",23,c=C['iron_l'],taper=1); 
    with p.push(1330,790,.80,rot=200): cast.bucket(p,0)
    p.c.restore()
    with p.push(600,930,2.2,rot=-24): cast.slab(p)
    with p.push(900,760,1.45,rot=62): sleep.clapper(p,0)
    [dash_(p,f"M {1130-30*i},{640-38*i} Q {1110-24*i},{612-34*i} {1092-20*i},{596-30*i}",0.) for i in range(0)]
    return p
def b25b0():                                                      # bell
    p=Pen(W,H,C['lamp']); p.lw=6.
    for i in range(22): a=i*2*pi/22+.1; r=1700; p.fill(f"M 830,560 L {830+r*cos(a)},{560+r*sin(a)} L {830+r*cos(a+.14)},{560+r*sin(a+.14)} Z",'#fff8dc' if i%2 else '#e6cf8a',.9)
    with p.push(1500,640,2.75,rot=-15):
        p.push(0,330); b="M -196,-330 L -168,-372 L -112,-470 L -96,-590 L -58,-652 L 0,-670 L 60,-654 L 98,-592 L 116,-470 L 138,-372 L 158,-330 Z"; p.shape(b,C['must'],"M -40,-320 L -50,-470 L -30,-600 L 0,-680 L 120,-680 L 200,-320 Z",C['must_s']); [p.line(f"M {-w},{q} Q 0,{q+22} {w+6},{q}",1.1) for q,w in((-404,140),(-424,128),(-600,92))]; p.fill("M -160,-352 L -120,-440 L -104,-436 L -138,-350 Z",C['must_l']); p.pop()
    with p.push(140,250,2.5,rot=-62): sleep.clapper(p,0)
    star(p,850,590,300,11,C['white'],k=.46); star(p,850,590,150,9,C['lamp'],k=.5)
    for i in range(4): r=420+130*i; p.line(' '.join(f"{'M' if j==0 else 'L'} {850+r*cos(a)},{590+r*sin(a)}" for j,a in enumerate(np.linspace(pi*.62,pi*1.02,14))),9-1.6*i,c=INK,taper=.3,a=.9)
    [dash_(p,f"M {-40},{40+60*i} L {250+40*i},{230+50*i}",9.,.9,INK) for i in(0,)]
    return p
def b29b():                                                      # what is left of a giant comes down like a leaf
    p=Pen(W,H,'#17343c'); p.lw=4.8; hb.back(p.c,camx=1300,camy=-260,only=('sky',)); moon_(p,1500,430,520); sea(p,900)
    P=[(190,130),(560,230),(300,420),(700,560),(500,700),(820,760)]; 
    dash_(p,"M -20,40 Q 260,60 420,150 Q 600,250 470,330 Q 330,410 520,480 Q 760,540 860,470",7.); dash_(p,"M -20,90 Q 240,110 380,190",5.)
    H_=keys.head; keys.head=lambda p,**k: H_(p,dx=3,brow=-6,mood=0,shut=True)
    with p.push(1200,860,1.5,rot=9): keys.grab(p,.85)
    keys.head=H_
    with p.push(560,300,1.0,rot=-34): cast.face(p,eye=.05,brow=0,mouth=1)
    with p.push(330,560,1.15,rot=130): cast.slab(p)
    with p.push(820,820,1.35,rot=128): cast.boot(p,1.4)
    [dash_(p,f"M {770+30*i},{640+20*i} L {790+30*i},{716+10*i}",5.) for i in range(3)]
    return p
def b30b():                                                      # the machine is finished, the tin too. But he knows a kettle
    p=Pen(W,H,'#17343c'); p.lw=4.7; hb.back(p.c,camx=500,camy=-40,zoom=1.1,only=('sky','far','mid')); low(p,800,700,seed=6)
    dark(p,k=.45)
    with p.push(1500,560,-1.05,1.05,rot=156): cast.dredger(p,arm=False,lampdir=-60)
    p.c.restore()
    for x,y,r,s in((760,890,10,1.5),(1820,960,-20,1.7),(1650,1040,4,1.2)): 
        with p.push(x,y,s,rot=r): p.shape("M -70,-20 L 50,-40 L 84,10 L 20,34 L -60,26 Z",C['iron'],"M -70,6 L 90,0 L 20,40 L -70,40 Z",C['iron_s'],w=.9)
    hb.shadow(p,1180,1010,260); hb.shadow(p,430,1040,240)
    # crab without a house: a little body, and a tin like a trodden can
    with p.push(1240,1010,1.55):
        p.c.save(); p.c.clipRect(skia.Rect.MakeLTRB(0,0,1348,1080)); keys.crab(p,up=1.,snap=-.6,anger=-.6,look=-5); p.c.restore(); p.shape("M 54,-108 L 96,-90 L 116,-58 L 98,-34 L 40,-30 Z",'#d8a0a0',w=.9); p.line("M 84,-88 Q 100,-70 90,-44",1.)
    with p.push(1560,1016,1.7,.8,rot=14): keys.can(p,0)
    with at(p,440,1050,1.5,1,7): cast.wick(p,mood=0,brow=-5,arm=-78,farm=-84)
    with p.push(860,770,1.35,rot=6): kettle_(p)
    dogat(p,170,1064,.95,bell.sit); return p
def b32():                                                       # everybody asleep. Then, much too late, the fourth note. Right!
    p=Pen(W,H,'#142a31'); p.lw=5.
    F="M 560,40 L 1440,30 L 1448,700 L 552,706 Z"; p.fill(F,'#3f747a'); p.c.save(); p.c.clipRect(skia.Rect.MakeLTRB(556,36,1444,702)); hb.back(p.c,camx=1500,camy=-60,only=('sky',)); sea(p,500); moon_(p,1240,210,110)
    with p.push(860,530,.62): mappic.ship(p,0,0,1.,full=0.,lean=0)
    for i,(r,a,wd) in enumerate(((150,.3,3.),(205,.3,3.),(260,.3,3.),(335,1.,9.))): p.line(' '.join(f"{'M' if j==0 else 'L'} {860+r*cos(b)},{470+r*sin(b)}" for j,b in enumerate(np.linspace(-2.7,-.4,16))),wd,c=C['lamp'],taper=.5,a=a)
    p.c.restore(); p.line(F,5.); p.line("M 1000,34 L 1002,704",3.6); p.line("M 556,360 L 1446,354",2.6); p.shape("M 520,700 L 1480,694 L 1500,740 L 506,748 Z",'#5b4636',"M 500,724 L 1500,718 L 1500,750 L 500,750 Z",'#3f2f25')
    p.fill("M 552,706 L 1448,700 L 1900,1100 L 300,1100 Z",'#86aeb0',.10)
    # his bed
    p.shape("M -40,560 L 60,470 L 420,520 L 470,760 L -40,820 Z",C['sail'],"M -40,700 L 460,690 L 470,760 L -40,820 Z",C['sail_s'])
    with p.push(330,1290,2.05): cast.wick(p,mood=0,brow=-14,dy=-5)
    p.shape("M -40,1100 L -40,860 L 200,800 L 520,830 L 720,900 L 800,1100 Z",'#5d8488',"M -40,1100 L -40,960 L 300,900 L 560,1100 Z",'#3f6266'); [p.shape(f"M {x},{y} L {x+90},{y-14} L {x+96},{y+60} L {x+8},{y+72} Z",c,w=.9) for x,y,c in((120,900,C['red']),(420,930,C['sail_s']))]
    # and his: a kettle with a lid
    p.shape("M 1130,1100 L 1150,900 L 1960,880 L 1960,1100 Z",'#6b5341',"M 1130,1100 L 1150,960 L 1960,944 L 1960,1100 Z",'#4a392d')
    with p.push(1640,900,2.2): kettle_(p)
    with p.push(1400,900,2.1,rot=-2): p.c.save(); p.c.clipRect(skia.Rect.MakeLTRB(0,0,1520,1080)); keys.crab(p,up=1.,snap=-1.9,anger=-.9,look=-4); p.c.restore()
    dogat(p,960,1066,1.25,bell.curled); return p
def b10(turn=187.,dog=-30.,sw=.45):                              # what the dog sees. The patch has landed upside down
    p=Pen(W,H,'#17343c'); p.lw=5.; hb.back(p.c,camx=500,camy=-330,zoom=1.35,only=('sky','far')); low(p,985,900,seed=9)
    p.shape("M 660,470 L 330,560 L 120,520 L 60,610 L 250,640 L 330,720 L 520,660 L 720,620 Z",C['sail_s'],w=1.); 
    p.shape("M 1190,420 L 1500,350 L 1700,420 L 1660,560 L 1420,560 L 1200,560 Z",C['storm'],"M 1190,520 L 1700,480 L 1660,570 L 1200,570 Z",C['storm_s'])
    B="M 820,960 L 740,860 L 760,840 L 640,700 L 660,670 L 470,470 L 420,330 L 560,220 L 960,170 L 1340,220 L 1460,330 L 1400,470 L 1190,660 L 1206,690 L 1040,836 L 1056,856 L 930,960 Z"
    p.shape(B,C['storm'],"M 820,970 L 720,860 L 620,690 L 400,440 L 400,300 L 600,200 L 660,420 L 780,660 L 850,850 Z",C['storm_s'])
    for q in("M 660,670 Q 900,560 1190,660 L 1206,690 L 1150,740 Q 900,640 700,730 L 640,700 Z","M 760,840 Q 890,770 1040,836 L 1056,856 L 1010,896 Q 890,830 780,900 L 740,860 Z","M 470,470 Q 900,330 1400,470 L 1340,530 Q 900,410 530,535 Z"): p.fill(q,C['storm_l'],clip=B); p.line(q,1.)
    p.line(B)
    p.shape("M 690,250 L 960,210 L 1250,250 L 1230,420 L 1080,560 L 940,610 L 800,540 L 700,420 Z",C['sail'],"M 680,250 L 790,240 L 800,440 L 960,620 L 800,560 L 690,430 Z",C['sail_s'])
    with p.push(970,405,1.95,1.75,rot=turn): cast.face(p,eye=1.25,brow=.5,mouth=2)                                  # upside down
    p.shape("M 740,280 L 640,120 L 420,60 L 150,90 L -40,210 L 60,250 L -20,370 L 120,360 L 130,470 L 280,400 L 370,480 L 450,380 L 660,370 Z",C['sail'],"M -40,240 L 160,300 L 400,320 L 660,330 L 660,500 L -40,500 Z",C['sail_s']); p.line("M 420,60 L 440,150 L 540,210",1.2)
    p.shape("M 1200,270 L 1320,110 L 1560,60 L 1800,120 L 1960,270 L 1840,280 L 1900,400 L 1760,370 L 1720,470 L 1600,390 L 1500,460 L 1430,370 L 1230,370 Z",C['sail'],"M 1200,330 L 1500,310 L 1960,290 L 1960,500 L 1200,500 Z",C['sail_s'])
    H0="M 660,190 L 640,60 L 720,-60 L 1240,-60 L 1330,60 L 1290,190 L 1120,260 L 820,264 Z"; H1="M 790,130 L 800,20 L 860,-60 L 1120,-60 L 1190,30 L 1180,130 L 1080,184 L 880,186 Z"
    p.fill(H0+" "+H1,C['red']); p.fill("M 640,60 L 660,190 L 820,264 L 1120,260 L 1290,190 L 1200,200 L 980,214 L 780,196 L 720,120 L 700,-60 L 640,-60 Z",C['red_s'],clip=H0+" "+H1); p.line(H0); p.line(H1); [dash_(p,f"M {830+10*i},{60+40*i} Q {930},{20+44*i} {1010},{60+40*i} Q {1090},{90+36*i} {1150-10*i},{44+40*i}",4.) for i in range(3)]
    p.shape("M 330,470 L 470,440 L 560,640 L 500,720 L 340,660 Z",C['sail'],"M 330,470 L 390,456 L 420,700 L 340,660 Z",C['sail_s']); [p.line(f"M {410+i*34},{470+i*6} L {440+i*30},{690-i*24}",3.4,c=C['rope'],taper=.9) for i in range(3)]
    with p.push(500,640,2.1,rot=-32): cast.slab(p)
    with p.push(1660,500,3.5,-3.5,rot=112): cast.slab(p)                                                          # and this one is right in front of our nose
    with at(p,860,1096,2.0): cast.boot(p,1.25)
    for sg in(-1,1): dash_(p,' '.join(f"{'M' if j==0 else 'L'} {970+290*cos(a)},{405+260*sin(a)}" for j,a in enumerate(np.linspace((pi if sg<0 else 0)-.5,(pi if sg<0 else 0)+sw,10))),6.)
    dark(p,k=.45)
    with p.push(400,1130,2.6,rot=dog): bell.dhead(p,mouth=int(dog>-40),ear=-.9,brow=1)
    p.c.restore(); return p
def b10b(): return b10(98.,-74.,1.1)                              # so he turns it round. The dog helps, with its head
def b17():                                                       # as little as he can. And above him it forgets to come down
    p=Pen(W,H,'#17343c'); p.lw=5.; hb.back(p.c,camx=0,camy=-120,zoom=1.25,only=('sky','far','mid')); low(p,960,900,seed=2)
    p.shape("M -40,1100 L 80,900 L 300,840 L 460,900 L 700,860 L 900,930 L 1000,1100 Z",C['storm'],"M -40,1100 L 80,900 L 260,850 L 300,1100 Z",C['storm_s'])
    p.shape("M 190,850 L 100,740 L -40,700 L -40,960 L 140,1000 L 330,1010 L 420,900 Z",C['sail'],"M -40,840 L 420,900 L 330,1010 L -40,980 Z",C['sail_s']); p.shape("M 640,880 L 790,770 L 980,800 L 1080,900 L 940,910 L 960,1010 L 760,980 Z",C['sail'],"M 640,900 L 1080,890 L 960,1010 L 740,990 Z",C['sail_s'])
    with p.push(470,560,1.75,rot=-9):
        ho="M -112,-20 L -150,-84 L -236,-112 L -292,-104 L -276,-150 L -306,-186 L -226,-200 L -120,-232 L -20,-234 L 92,-186 L 150,-108 L 160,-40 L 118,14 L 20,34 L -64,18 Z"; hi="M -24,-158 L -54,-100 L -34,-24 L 26,6 L 94,-4 L 134,-42 L 124,-100 L 66,-150 Z"
        p.push(0,60); p.fill(ho+" "+hi,C['red']); p.fill("M -330,-140 L -200,-150 L -110,-90 L -76,0 L 20,26 L 20,64 L -180,30 Z",C['red_s'],clip=ho+" "+hi); p.fill("M -24,-158 L -54,-100 L -34,-24 L 26,6 L 6,-40 L -8,-96 L 12,-146 L 66,-150 Z",C['inner']); p.line(ho); p.line(hi); [p.line(q,1.5,c=C['wind_l'],taper=.1) for q in("M 6,-60 Q 50,-86 96,-70 Q 124,-56 150,-66","M 22,-104 Q 60,-118 100,-108")]; p.pop()
    with p.push(570,800,2.0,rot=-7): cast.face(p,eye=.05,brow=-.7,mouth=4)
    dash_(p,"M 690,850 Q 860,790 1000,850 Q 1130,910 1290,830 Q 1500,730 1690,790 Q 1800,820 1960,770",7.)
    for x,y,k in((1010,740,1.),(1240,720,.9),(1480,640,1.),(1730,690,.9)): p.fill(ell(x,y,26*k,20*k),C['wind_l']); p.line(f"M {x+22*k},{y-6*k} L {x+26*k},{y-110*k}",4.4*k,c=C['wind_l'],taper=1)
    with p.push(760,1120,1.7,rot=-58): cast.slab(p)                                                               # a finger beside it: careful
    # the claw, as big as he is, and it hangs in the air
    p.line("M 1960,-40 L 1240,120 L 900,60",84,taper=1); p.line("M 1960,-40 L 1240,120 L 900,60",72,c=C['iron_l'],taper=1); p.shape("M 1160,60 L 1310,40 L 1330,180 L 1180,196 Z",C['must'])
    with p.push(800,60,3.1,rot=10): cast.bucket(p,44)
    with p.push(1700,560,-1.5,1.5,rot=0):
        p.push(84,60,1,rot=6); p.pop()
    [dash_(p,f"M {560-16*i},{40+70*i} L {530-16*i},{100+70*i}",0.) for i in range(0)]
    return p
def b24():                                                       # get in, says the claw. He looks at his hands
    p=Pen(W,H,'#17343c'); p.lw=5.; hb.back(p.c,camx=700,camy=-60,zoom=1.3,only=('sky','far','mid')); low(p,900,960,seed=2)
    p.shape("M 300,1100 L 330,760 L 520,560 L 960,500 L 1400,560 L 1600,760 L 1640,1100 Z",C['storm'],"M 300,1100 L 330,760 L 520,560 L 600,540 L 560,1100 Z",C['storm_s'])
    p.shape("M 560,560 L 400,470 L 180,520 L 40,660 L 130,690 L 60,820 L 220,810 L 280,920 L 420,820 L 620,760 Z",C['sail'],"M 40,700 L 620,690 L 420,840 L 40,920 Z",C['sail_s']); p.shape("M 1360,560 L 1520,470 L 1740,520 L 1880,660 L 1790,690 L 1860,820 L 1700,810 L 1640,920 L 1500,820 L 1300,760 Z",C['sail'],"M 1880,700 L 1300,690 L 1500,840 L 1880,920 Z",C['sail_s'])
    H0="M 560,470 L 540,300 L 640,130 L 820,50 L 1090,46 L 1280,130 L 1390,300 L 1360,470 L 1200,560 L 740,564 Z"; H1="M 670,420 L 660,310 L 740,190 L 880,140 L 1050,140 L 1180,190 L 1262,310 L 1250,420 L 1130,480 L 800,484 Z"
    p.fill(H1,C['inner']); p.fill(H0+" "+H1,C['red']); p.fill("M 540,300 L 560,470 L 740,564 L 860,564 L 700,440 L 660,260 L 760,80 L 640,130 Z",C['red_s'],clip=H0+" "+H1); p.line(H0); p.line(H1)
    with p.push(966,520,2.5,2.35,rot=2): cast.face(p,eye=.62,brow=-1.1,mouth=0)
    for x in(866,1040): 
        for dy in(0,): p.fill(f"M {x},{452} L {x+50},{450} L {x+48},{476} L {x+4},{478} Z",C['wind_l'],0.)
    # the claw waits, open, far too friendly
    p.line("M 1960,250 L 1700,330 L 1620,560",44,taper=1); p.line("M 1960,250 L 1700,330 L 1620,560",35,c=C['iron_l'],taper=1)
    with p.push(1620,560,1.75,rot=22): cast.bucket(p,50)
    # hands that have just learned to be careful
    with p.push(330,1130,3.6,rot=-44): cast.slab(p)
    with p.push(1560,1130,-3.6,3.6,rot=44): cast.slab(p)
    for x,y,k in((500,880,1.),(1392,880,-1)):                    # and they still blow a little, although he holds them quite still
        L=' '.join(f"{'M' if j==0 else 'L'} {x+k*(16+15*a)*cos(a)},{y+(10+9*a)*sin(a)}" for j,a in enumerate(np.linspace(0,9.4,40))); dash_(p,L,8.,.95,'#f4fbf4'); dash_(p,f"M {x+k*150},{y-60} Q {x+k*230},{y-190} {x+k*120},{y-330}",7.)
        with p.push(x+k*96,y-390,.9,rot=30*k): p.shape("M -60,-14 L 50,-24 L 60,8 L -50,20 Z",'#6a5138',w=.9)
    return p
def b24c():                                                      # a look, a nod, a grip. One holds one end, one the other
    p=Pen(W,H,'#17343c'); p.lw=5.2; hb.back(p.c,camx=700,camy=-200,zoom=1.6,only=('sky',)); moon_(p,930,500,430)
    p.shape("M -40,540 L 120,500 L 260,560 L 270,860 L 110,920 L -40,900 Z",C['sail'],"M -40,760 L 270,740 L 270,860 L 110,920 L -40,900 Z",C['sail_s'])
    with p.push(240,690,4.0,rot=-7): cast.slab(p)
    q="M 1960,380 L 1780,470 L 1640,610"; p.line(q,60,taper=1); p.line(q,50,c=C['iron_l'],taper=1)
    with p.push(620,520,2.5,rot=-72): sleep.clapper(p,0)
    for x,y in((716,548),(806,582),(892,618)): p.shape(f"M {x-60},{y-44} L {x+70},{y-60} L {x+96},{y-24} L {x+84},{y+30} L {x-40},{y+44} L {x-72},{y+10} Z",C['hand'],f"M {x-72},{y+14} L {x+96},{y} L {x+84},{y+34} L {x-40},{y+50} Z",C['hand_s'],w=.95)       # his fingers close over the rod
    with p.push(1640,650,2.3,rot=168): cast.bucket(p,44)
    for a in(-2.55,-2.0,-1.45,-.9): dash_(p,f"M {930+480*cos(a)},{500+470*sin(a)} L {930+570*cos(a)},{500+560*sin(a)}",7.)
    return p
def b25():                                                       # the throw. It costs the machine every screw it has
    p=Pen(W,H,'#17343c'); p.lw=5.; hb.back(p.c,camx=1500,camy=0,only=('sky',)); sea(p,800); p.fill("M 0,640 L 420,660 L 560,800 L 0,806 Z",'#a3c2b8',.7); p.shape("M -20,900 L 420,850 L 500,868 L 380,920 L 240,1100 L -20,1100 Z",hb.B['ground'],"M -20,960 L 440,868 L 380,920 L 240,1100 L -20,1100 Z",hb.B['ground_d'])
    with p.push(250,882,.30): bell.tower(p,0.)
    p.shape("M 900,1100 L 1100,960 L 1500,900 L 1960,890 L 1960,1100 Z",hb.B['ground'],"M 900,1100 L 1100,960 L 1200,945 L 1240,1100 Z",hb.B['ground_d'])
    with at(p,1500,1120,1.05,1,-14): keys.twister(p,150.,1.,4)
    for i in range(3): L=' '.join(f"{'M' if j==0 else 'L'} {1430+(560+70*i)*cos(a)},{560+(400+40*i)*sin(a)}" for j,a in enumerate(np.linspace(.35,-2.35+.1*i,30))); dash_(p,L,16.-4*i,.9-.15*i)
    with p.push(1590,640,.92,rot=-24): cast.dredger(p,arm=False,lampdir=-70)
    q="M 1470,440 L 1130,330 L 850,372"; p.line(q,42,taper=1); p.line(q,34,c=C['iron_l'],taper=1); p.shape("M 1090,290 L 1170,300 L 1164,372 L 1086,364 Z",C['must'])
    with p.push(850,372,1.35,rot=112): cast.bucket(p,58)
    for x,y,a,k in((1240,180,20,1.),(1130,560,-40,.8),(1330,90,70,.7),(1010,660,10,.9),(1790,130,50,1.),(1180,440,0,.6)):      # rivets, a spring, a wheel
        with p.push(x,y,k,rot=a): p.shape("M -16,-20 L 16,-20 L 20,-6 L 8,-4 L 8,24 L -8,24 L -8,-4 L -20,-6 Z",C['iron_l'],"M -20,-4 L 0,-4 L 0,24 L -10,24 Z",C['iron'],w=.9)
    p.line("M 1060,180 L 1090,150 L 1084,196 L 1118,166 L 1112,212 L 1146,182 L 1140,226",5.,taper=.8)
    for i in range(5): dash_(p,f"M {800+20*i},{250+46*i} Q {680},{230+44*i} {560-10*i},{250+42*i}",10.-1.2*abs(i-2))
    with p.push(560,330,1.75,rot=74): sleep.clapper(p,0)
    return p
def b25a():                                                      # over the water, over the ship, over everything
    p=Pen(W,H,'#17343c'); p.lw=5.; hb.back(p.c,camx=1500,camy=140,only=('sky',)); sea(p,560)
    for x,y,k in((1520,700,1.7),(1690,730,2.3),(1870,694,1.5)):
        with p.push(x,y,k): p.shape("M -60,10 L -40,-34 L -22,-28 L -4,-78 L 18,-44 L 34,-52 L 62,10 Z",'#0f2027',w=.5)
    with p.push(1210,760,1.0): mappic.ship(p,0,0,1.,full=.8,lean=7)
    p.fill("M -20,300 L 260,250 L 420,330 L 560,300 L 640,420 L 560,520 L 660,640 L 520,760 L 600,880 L 420,960 L -20,980 Z",'#7fa9a2',.75); p.fill("M -20,380 L 180,340 L 330,430 L 300,560 L 420,660 L 280,800 L 340,900 L -20,960 Z",'#a3c2b8',.8)
    p.shape("M -20,930 L 260,890 L 330,910 L 200,1100 L -20,1100 Z",hb.B['ground'],w=.9)
    with p.push(150,916,.42): bell.tower(p,0.)
    p.fill("M 520,980 L 900,960 L 1240,986 L 900,1010 Z",C['cop'],.35); p.fill("M 640,1024 L 860,1014 L 1060,1030 L 860,1044 Z",C['cop'],.25)                   # it glows in the water
    for i in range(9): y=130+54*i; dash_(p,f"M {1960},{y+18*sin(i)} L {1330+90*abs(sin(i*2.1))},{y+10*sin(i)}",11.-1.3*abs(i-4))
    with p.push(1330,330,2.9,rot=97): sleep.clapper(p,0)
    [dash_(p,f"M {470-26*i},{210+30*i} Q {400-34*i},{370} {480-26*i},{540-26*i}",8.-2*i) for i in range(3)]
    return p
def b25b(): return flipx(b25b0())                                 # from the right, as it flew
ORDER=[1,2,3,4,5,6,'06b',7,8,9,'09b','09c','09d',10,'10b',11,12,13,14,'14b',15,16,17,18,'18b',19,20,21,22,23,24,'24b','24c',25,'25a','25b',26,27,28,29,'29b',30,'30b',31,32]
