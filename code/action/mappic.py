"""The map picture of "The Bell": yard, street, tower, rocks, ship in one frame. python3 mappic.py out.png state(0,1,2)"""
import sys, random
from cast import *; import harbour as hb
from harbour import B, dry, R, grad
def lerp(a,b,t): return a+(b-a)*t
SEA='#1f4650'; SEA_L='#3f747a'
def ship(p,x,y,k,full=0.,lean=0.):
    with p.push(x,y,k,k,rot=lean):
        p.shape("M -150,-10 L 150,-26 L 196,-60 L 150,34 L 96,58 L -110,58 L -146,26 Z",'#4a382c',"M -160,20 L 200,10 L 160,70 L -150,70 Z",'#2f231c'); p.line("M 190,-58 L 292,-96",2.2,taper=.6)
        for x0,h,w in ((-80,250,92),(40,300,112),(118,210,70)):
            p.line(f"M {x0},-14 L {x0},{-h-30}",2.0,taper=.8)
            for a,b,m in ((-h,-h*.56,.80),(-h*.52,-50,1.)):
                b_=24+70*full; q=f"M {x0-w*m*.5},{a} L {x0+w*m*.5},{a+4} Q {x0+w*m*.5+b_},{(a+b)/2} {x0+w*m*.58},{b} L {x0-w*m*.58},{b-4} Q {x0-w*m*.5+b_*.7},{(a+b)/2} {x0-w*m*.5},{a} Z"
                p.shape(q,C['sail'],f"M {x0-w},{(a+b)/2+10} L {x0+w+b_},{(a+b)/2} L {x0+w+b_},{b+20} L {x0-w},{b+20} Z",C['sail_s'])
        p.shape("M 40,-330 L 100,-318 L 44,-300 Z",C['red'],w=.7)
        for x0 in (-90,0,84): p.fill(f"M {x0-9},2 L {x0+9},0 L {x0+9},20 L {x0-9},22 Z",C['lamp'])
def house(p,x,y,w,h,c,roof,win=1):
    p.shape(f"M {x},{y} L {x},{y-h} L {x+w},{y-h-6} L {x+w},{y} Z",c); p.shape(f"M {x-12},{y-h+4} L {x+w*.22},{y-h-46} L {x+w*.84},{y-h-52} L {x+w+12},{y-h-4} Z",roof)
    for i in range(win): p.fill(R(x+16+i*34,y-h+24,16,20),B['win'])
def tower(p,x,y,k):
    with p.push(x,y,k):
        p.shape("M -70,0 L -46,-300 L 46,-300 L 70,0 Z",'#8b8f84',"M -80,10 L -54,-310 L -14,-310 L -20,10 Z",'#5f665f'); p.fill("M -14,0 L -14,-52 L 0,-66 L 14,-52 L 14,0 Z",p.ink_col)
        for a,b in ((-60,-40),(-150,20),(-210,-30),(-255,16)): p.line(f"M {b-16},{a} L {b+18},{a-2}",.7)
        for x0 in (-44,34): p.shape(f"M {x0},-300 L {x0+10},-300 L {x0+10},-420 L {x0},-420 Z",'#5b4636')
        p.shape("M -34,-318 L -26,-350 L -16,-392 L 16,-392 L 26,-350 L 36,-318 Z",C['must'],"M -40,-310 L -30,-400 L -8,-400 L -14,-310 Z",C['must_s'])
        p.shape("M -78,-414 L 0,-500 L 78,-418 Z",C['red'],"M -90,-410 L 0,-510 L -6,-410 Z",C['red_s'])
def rocks(p):
    for x,y,k in ((1250,440,1.),(1372,464,1.4),(1504,436,.95),(1160,456,.62),(1590,462,.6)):
        with p.push(x,y,k):
            p.fill("M -84,14 L -60,0 L 66,-2 L 92,12 L 40,24 L -50,26 Z",B['water_l'],.85); p.shape("M -60,10 L -40,-34 L -22,-28 L -4,-78 L 18,-44 L 34,-52 L 62,10 Z",'#0f2027',"M -64,14 L -40,-40 L -26,-10 L -8,-80 L -6,14 Z",'#0a161b')
def gust(p,u):
    """one wind, one way: yard, laundry, weathercock, tower, sails"""
    K=np.array([(1500,850),(1290,800),(1090,806),(930,760),(770,690),(640,640),(470,560),(378,440),(420,320),(560,270),(690,262),(800,262)],float)
    t=np.linspace(0,len(K)-1,len(K)*14); i=np.clip(t.astype(int),0,len(K)-2); f=(t-i)[:,None]; P0,P1,P2,P3=K[np.clip(i-1,0,None)],K[i],K[i+1],K[np.clip(i+2,None,len(K)-1)]
    Q=.5*((2*P1)+(-P0+P2)*f+(2*P0-5*P1+4*P2-P3)*f**2+(-P0+3*P1-3*P2+P3)*f**3); n=max(3,int(len(Q)*u)); Q=Q[:n]
    d=np.gradient(Q,axis=0); d/=np.hypot(*d.T)[:,None]+1e-9; N=np.stack([-d[:,1],d[:,0]],1)
    for o,w,c,s0 in ((0,3.4,C['wind_l'],0),(20,1.8,C['wind_l'],.08),(-22,2.0,C['wind_l'],.04),(40,1.2,C['wind'],.16),(-42,1.2,C['wind'],.12)):
        q=Q[int(len(Q)*s0):]; m=N[int(len(Q)*s0):]; z=np.linspace(.4,1,len(q))[:,None]
        p.line([(q+m*o*z+m*6*np.sin(np.linspace(0,9,len(q))+o)[:,None],False)],w,c=c,taper=.05,corner=170)
def fog(p,edge,seed):
    """a wall of cut paper that comes in from the left"""
    r=random.Random(seed)
    for lay,(c,al,off) in enumerate((('#5f8f8b',.55,150),('#7fa9a2',.62,60),('#a3c2b8',.80,-40))):
        P=[(-20,120+lay*30)]; y=120+lay*30; P.append((edge+off-120,y))
        while y<760: y+=r.uniform(34,70); P.append((edge+off+r.uniform(-90,110)-(y-430)*.18,y))
        P+=[(-20,800)]; p.fill([(np.array(P+[P[0]],float),True)],c,al)
        for _ in range(9): y=r.uniform(180,720); x=edge+off-r.uniform(60,460); l=r.uniform(120,320); p.fill(f"M {x-l},{y} L {x},{y-7} L {x+l*.5},{y} L {x},{y+7} Z",'#d5e2d6',.28)
def draw(state,g=None):
    p=Pen(1920,1080,B['top']); p.lw=3.4
    grad(p,((0,0),(0,230)),(B['top'],B['low']),(0,0,1920,230)); dry(p,(0,0,1920,220),B['moon'],50,-5,(200,700),(3,18),.10,2)
    p.fill([(np.array([[1560+74*math.cos(a),96+74*math.sin(a)] for a in np.linspace(0,2*math.pi,20)]),True)],B['moon'],.95); p.fill("M 1420,120 L 1560,96 L 1720,116 L 1640,140 L 1500,146 Z",B['sky'])
    grad(p,((0,215),(0,900)),(SEA_L,SEA),(0,215,1920,700))
    r=random.Random(4)
    for _ in range(420): y=225+650*r.random()**1.5; k=(y-200)/650; x=r.uniform(0,1920); l=(14+110*k)*r.uniform(.5,1.2); p.fill(f"M {x-l},{y} L {x},{y-1-3*k} L {x+l},{y} L {x},{y+1+3*k} Z",B['water_l'] if abs(x-1560)<130+300*k else '#2c5a63',r.uniform(.35,.8))
    rocks(p)
    # lighthouse on its own rock, far left
    p.fill("M 130,420 L 180,392 L 280,394 L 330,420 L 230,436 Z",'#0f2027'); p.shape("M 208,396 L 216,300 L 246,300 L 254,396 Z",C['sail'],"M 200,400 L 212,296 L 226,296 L 224,400 Z",C['sail_s'],w=.8); p.fill("M 211,360 L 251,360 L 249,336 L 213,336 Z",C['red']); p.shape("M 212,300 L 214,278 L 248,278 L 250,300 Z",C['lamp'],w=.8); p.fill("M 206,278 L 231,258 L 256,278 Z",C['red_s'])
    if state<2: p.fill("M 214,288 L -20,244 L -20,330 Z",C['lamp'],.25); p.fill("M 248,288 L 520,250 L 520,322 Z",C['lamp'],.22)
    sx,sy,sk=((640,302,.36),(850,322,.46),(1010,420,.62))[state]; ship(p,sx,sy,sk,full=(0,1,.35)[state],lean=(0,6,-4)[state])
    if state: fog(p,(0,210,640)[state],9)
    # the wall with the tower
    w="M -20,1100 L -20,770 L 240,700 L 470,612 L 610,604 L 640,640 L 560,690 L 400,760 L 330,830 L 420,880 L 760,840 L 1240,860 L 1940,800 L 1940,1100 Z"
    p.shape(w,B['ground'],"M -20,1100 L -20,800 L 250,730 L 480,640 L 640,640 L 560,700 L 400,772 L 330,842 L 420,900 L 760,862 L 1240,880 L 1940,824 L 1940,1100 Z",'#4d7f7d'); dry(p,(0,620,1920,1080),B['ground_d'],170,-12,(50,240),(3,12),.22,6,w); p.line(w)
    tower(p,520,650,.62)
    # houses, weathercock, laundry
    for h in ((690,850,120,96,'#5b6f6c','#3a2f35',2),(838,866,104,130,'#6b7d74','#4b3b38',2)): house(p,*h)
    with p.push(748,700,1,rot=(0,38,-6)[state]): p.line("M 0,4 L 0,-34",1.4,taper=.8); p.shape("M -34,-36 L 8,-40 L 14,-62 L 26,-58 L 34,-44 L 22,-30 L -10,-26 L -30,-14 Z",C['must'],w=.8)
    house(p,1210,880,116,118,'#5b6f6c','#4b3b38',2); p.line("M 936,776 Q 1070,806 1214,782",1.0,taper=.8)
    for i,(x,c) in enumerate(((972,'sail'),(1030,'red'),(1088,'sail'),(1146,'wind'))):
        a=(0,-62-6*i,0)[state]; y=784+8*math.sin((x-936)/278*math.pi)
        with p.push(x,y,1,rot=a): p.shape("M -20,0 L 20,0 L 32,18 L 20,24 L 18,58 L -18,58 L -20,24 L -32,18 Z",C[c],w=.8)
    # yard: scrap, crates, two giants the size of a thumb
    for x,y,s in ((1400,900,1.),(1810,880,1.3),(1700,1000,1.1)):
        with p.push(x,y,s): p.shape("M -70,0 L -44,-40 L -10,-34 L 8,-66 L 40,-44 L 74,-8 L 60,8 L -56,10 Z",C['iron'],"M -80,-10 L 90,-14 L 80,20 L -80,20 Z",C['iron_s']); p.shape("M -20,-30 L 24,-52 L 30,-34 L -12,-14 Z",C['must_s'],w=.7)
    sw=p.lw; p.lw=2.2
    with p.push(1660,960,-.26,.26): dredger(p,claw=(330,-420,30),guard=30 if state==1 else 0)
    if state==0:
        with p.push(1440,1000,.24): wick(p,mood=1)
    else:
        with p.push(1470,1004,.24): boot(p,1.4); gale(p,brow=-.8 if state==1 else -.5,mouth=3 if state==1 else 0,flap=.6)
    p.lw=sw
    if g: gust(p,g)
    # black in front
    p.fill("M -10,1090 L -10,930 L 90,900 L 170,960 L 300,1000 L 420,1090 Z",B['front']); p.fill("M 1500,1090 L 1600,1056 L 1780,1064 L 1930,1010 L 1930,1090 Z",B['front'])
    return p
if __name__=='__main__':
    import cv2
    a,b,c=draw(0),draw(1,1.0),draw(2); ims=[cv2.cvtColor(q.rgb(),cv2.COLOR_RGB2BGR) for q in (a,b,c)]
    if len(sys.argv)>2: cv2.imwrite(sys.argv[1],ims[int(sys.argv[2])])
    else: cv2.imwrite(sys.argv[1],np.vstack([ims[1],np.hstack([cv2.resize(ims[0],(960,540),interpolation=cv2.INTER_AREA),cv2.resize(ims[2],(960,540),interpolation=cv2.INTER_AREA)])]))
