"""kit_bg.py: the kitchen, wide enough to walk through, evening. python3 kit_bg.py far|near|top -> /home/claude/test/kit.png (3400x1080, world 1:1), kitnear.png (x2.1), kittop.png (the floor from above)"""
import sys,pen
WHAT=sys.argv[1] if len(sys.argv)>1 and __name__=='__main__' else 'far'
WW,HH_=dict(far=(3400,1080),near=(3600,1500),top=(2300,1300))[WHAT];pen.W=WW;pen.H=HH_
from pen import *
import skia
HZ=596;BR='#4F4A4C'
def paint(k=1.,x0=0.,y0=0.,out='kit',seed=21):
    X=lambda P:[((p[0]-x0)*k,(p[1]-y0)*k)+tuple(p[2:]) for p in P];A=Water('#F2F1E6',seed);R=random.Random(9);w=lambda P,*a,**q:A.wash(X(P),*a,**{**q,**({'size':q['size']*k} if 'size' in q else {})});f=lambda P,*a,**q:A.flat(X(P),*a,**q);xa,xb=x0-30,x0+WW/k+30
    bx=lambda a,b,c_,d:[(a,b,0),(c_,b,0),(c_,d,0),(a,d,0)]
    w(bx(xa,-20,xb,HZ),'#C9D3C4',.8,.35,0,size=420);w(bx(xa,-20,xb,HZ),'#9DB0AE',.35,.6,.0,size=700);f(bx(xa,HZ,xb,1100),'#ECE6D2',1.);w(bx(xa,HZ,xb,1100),'#E5DFC8',.7,.3,0)
    VX,VY=1500,300;pt=lambda x,y:(VX+(x-VX)*(y-VY)/(1080-VY),y);rows=[HZ+4,626,664,716,790,898,1050,1240];xs=[-6000+i*330 for i in range(47)];T_=[]
    for r,(p0,p1) in enumerate(zip(rows,rows[1:])):
        for i,(a,b) in enumerate(zip(xs,xs[1:])):
            q=[(*pt(a,p0),0),(*pt(b,p0),0),(*pt(b,p1),0),(*pt(a,p1),0)];m=[z[0] for z in q]
            if max(m)<xa-20 or min(m)>xb+20: continue
            T_.append(q)
            if (i+r)%2: w(q,R.choice(('#7E9FA6','#88A9AC','#769599')),R.uniform(.62,.9),.35,.35,size=130)
            elif R.random()<.4: w(q,'#D8CDAE',R.uniform(.2,.5),.4,.25,size=110)
    # warm light out of the hall door, far across the floor
    f([(-20,HZ,0),(300,HZ,0),(1240,1100,0),(-20,1100,0)],'#FBE6A8',.50,1.6);f([(2500,1100,0),(1960,700,0),(2100,690,0),(3300,1100,0)],'#F7E7B8',.30,1.6)
    # the door to the hall
    f(bx(-20,-20,236,HZ),'#FFF0BE',1.);w(bx(-20,-20,236,HZ),'#F0BE62',.6,.5,.2,size=200);w(bx(236,-20,300,HZ+6),'#8A6A50',.95,.3,.3)
    # the oven: a drawer, a door with a window, a towel
    ov=bx(420,-20,960,540);f(ov,'#EFEBDC',1.);w(ov,'#C6CBC2',.55,.35,.3,size=240);w(bx(420,-20,470,540),'#8C989A',.6,.3,.2);w(bx(520,-20,880,250),'#3E4448',.9,.45,.25,size=180);w([(560,-20,0),(660,-20,0),(560,200,0),(530,200,0)],'#8FA0A2',.35,.5,0);w(bx(430,540,950,HZ),'#4B474C',.95,.3,0)
    tw=[(742,-20,0),(862,-20,0),(872,260),(864,372,0),(800,384),(738,368,0),(744,180)];f(tw,'#F2E7CE',1.);w(tw,'#D9A08A',.55,.4,.3,size=90);[w([(740,y,0),(868,y+3,0),(868,y+18,0),(740,y+15,0)],'#A8584C',.8,.4,.2) for y in(296,326)]
    # cupboards: doors far above, one hangs. Under them the dark gap where everything ends up
    f(bx(1000,-20,2040,500),'#DCCFAE',1.);w(bx(1000,-20,2040,500),'#C99F6E',.75,.35,.25,size=260);f(bx(1024,500,2020,HZ-2),'#5B5658',1.);w(bx(1024,500,2020,556),'#6E6468',.9,.3,0)
    D=[(1024,1346),(1366,1686),(1706,2020)]
    for i,(a,b) in enumerate(D):
        z=12 if i==1 else 0;w([(a,-20,0),(b-6,-20,0),(b-6+z/2,482+z,0),(a,482,0)],'#B98A5C',.45,.5,.45,size=200);w([(a+44,-20,0),(b-50,-20,0),(b-50,430+z*.8,0),(a+44,430,0)],'#A97B50',.4,.5,.5,size=170)
    # fridge
    fr=[(2140,-20,0),(2860,-20,0),(2856,566,0),(2148,560,0)];f(fr,'#ECE9DC',1.);w(fr,'#B9C4BF',.6,.4,.3);w([(2140,-20,0),(2202,-20,0),(2206,560,0),(2148,560,0)],'#7F8F92',.65,.3,.2);f([(2164,562,0),(2846,568,0),(2846,HZ+4,0),(2170,HZ,0)],'#47444A',1.);w([(2352,190,0),(2502,176,0),(2514,372,0),(2362,384,0)],'#F6F0DC',.9,.2,.2);w([(2380,300),(2430,230),(2486,300),(2470,350),(2396,350)],'#D98C6A',.6,.3,.3)
    # a skirting board, a bowl
    for a,b in((300,420),(960,1000),(2040,2140),(2860,xb)): b>a and w(bx(a,556,b,HZ),'#A9A48E',.8,.3,.2)
    bo=[(2960,HZ+44),(2972,556),(3150,556),(3162,HZ+44),(3120,HZ+58),(3000,HZ+58)];f(bo,'#EDE2C8',1.);w(bo,'#B4523F',.85,.3,.3)
    for a,b in((420,960),(1000,2040),(2140,2860)): w([(a-20,HZ-6),(b+20,HZ-6),(b+30,HZ+28),(a-30,HZ+28)],'#7F8C90',.8,.3,.3)
    tn=k**.6
    def lines(c):
        I=Pen(c,2.4*tn,5);L=lambda P,w_=2.4,a=.85,e=(.3,.3),**q:I.line(X(P),w_*tn,e,BR,a=a,wob=1.1,var=.22,**q)
        for q in T_:
            if R.random()<.95: L([q[1][:2],q[2][:2]],2.1,.62)
            if R.random()<.95: L([q[3][:2],q[2][:2]],2.1,.62)
        for i in range(12): x=R.uniform(60,3300);y=R.uniform(760,1040);L([(x,y),(x+R.uniform(20,60),y+R.uniform(-14,16)),(x+R.uniform(50,90),y+R.uniform(-6,26))],1.7,.5)
        for a in(236,300): L([(a,-10),(a,HZ+4)],3.)
        L([(420,-10),(420,540,0),(960,540,0),(960,-10)],3.);L([(520,-10),(520,250,0),(738,251)],2.8);L([(872,250),(880,250,0),(880,-10)],2.8);L([(424,452),(738,456)],2.4);L([(866,456),(956,454)],2.4);L([(430,540),(430,HZ-2)],2.4);L([(950,540),(950,HZ-2)],2.4);L([(560,482),(640,486),(700,482)],4.,.8)
        L([(742,-10),(744,180),(738,368,0),(800,384),(864,372,0),(872,260),(862,-10)],2.8);[L([(x,376),(x+R.uniform(-4,4),392)],2.,.7) for x in range(746,862,10)];L([(790,20),(794,180),(786,300)],1.8,.5);L([(832,10),(830,150)],1.8,.5)
        L([(1002,-10),(1000,498,0),(2040,500,0),(2040,-10)],3.);L([(1024,502),(1024,HZ-2)],2.6);L([(2020,502),(2020,HZ-2)],2.6)
        for a,b in((300,420),(960,1000),(2040,2140),(2860,int(xb))): b>a and (L([(a,556),(b,557)],2.4),L([(a,HZ),(b,HZ+1)],2.8,.9))
        for i,(a,b) in enumerate(D):
            z=12 if i==1 else 0;L([(a,-10),(a,482,0),(b-6,482+z,0),(b-6,-10)],2.6);L([(a+44,-10),(a+44,430,0),(b-50,430+z*.8,0),(b-50,-10)],2.2,.7);kx=b-28 if i!=2 else a+22;L([(kx-7,212),(kx,203),(kx+8,211),(kx+1,220),(kx-7,212)],2.6)
        for _ in range(18): x=R.uniform(1040,2000);y=R.uniform(10,440);L([(x,y),(x+R.uniform(-3,3),y+R.uniform(20,60))],1.6,.35)
        L([(2140,-10),(2148,560,0),(2856,566,0),(2860,-10)],3.);L([(2202,-10),(2206,560)],2.,.6);L([(2210,120),(2856,122)],2.4,.7);L([(2240,170),(2244,330),(2258,334),(2260,170)],2.6);[L([(2190+i*58,574),(2228+i*58,575)],3.,.8,(.8,.8)) for i in range(11)]
        L([(2352,190,0),(2502,176,0),(2514,372,0),(2362,384,0),(2352,190,0)],2.4);L([(2384,350),(2388,300),(2430,240),(2484,298),(2478,346),(2384,350)],2.);L([(2420,346),(2420,316),(2440,316),(2440,344)],1.8);L([(2424,176),(2436,166),(2446,178),(2434,188),(2424,176)],3.)
        L([(1210,574),(1260,566),(1296,570),(1306,580),(1292,588),(1260,582),(1210,582)],2.6,.9);[L([(1500+i*26,580+R.uniform(-4,6)),(1512+i*26,584)],2.2,.7) for i in range(6)]
        L([(2960,HZ+44),(2972,556,0),(3150,556,0),(3162,HZ+44),(3120,HZ+58),(3000,HZ+58),(2960,HZ+44)],3.);L([(2974,562),(3060,572),(3148,562)],2.,.7)
    A.I=over(np.clip(A.I,0,255),lines).astype(np.float32);b=A.out();cv2.imwrite(f'/home/claude/test/{out}.png',faded_(b));return b
def faded_(b,a=.10): g=b.astype(np.float32);gr=(g@np.array([.114,.587,.299],np.float32))[...,None];return np.clip((g*.84+gr*.16)*(1-a)+np.array([222,234,238],np.float32)*a,0,255).astype(np.uint8)
def top(s=300):
    A=Water('#F2F1E6',33);R=random.Random(4);A.wash([(-20,-20,0),(WW+20,-20,0),(WW+20,HH_+20,0),(-20,HH_+20,0)],'#E5DFC8',.75,.3,0,size=500);Q=[]
    for i in range(-1,WW//s+2):
        for j in range(-1,HH_//s+2):
            x,y=i*s-70,j*s-40;q=[(x+3,y+3,0),(x+s-3,y+3,0),(x+s-3,y+s-3,0),(x+3,y+s-3,0)];Q.append(q)
            if (i+j)%2: A.wash(q,R.choice(('#7E9FA6','#88A9AC','#769599')),R.uniform(.62,.9),.35,.35,size=200)
            elif R.random()<.6: A.wash(q,'#D8CDAE',R.uniform(.2,.5),.4,.25,size=170)
    A.flat([(-20,900,0),(1500,-20,0),(1900,-20,0),(200,1320,0),(-20,1320,0)],'#FBE6A8',.34,1.6)
    def lines(c):
        I=Pen(c,3.4,5);L=lambda P,w_=3.,a=.7,e=(.3,.3):I.line(P,w_,e,BR,a=a,wob=1.4,var=.25)
        for q in Q:
            if R.random()<.93: L([(q[1][0]+3,q[1][1]),(q[2][0]+3,q[2][1])])
            if R.random()<.93: L([(q[3][0],q[3][1]+3),(q[2][0],q[2][1]+3)])
        for i in range(9): x=R.uniform(60,WW-100);y=R.uniform(60,HH_-60);a=R.uniform(0,6);L([(x,y),(x+70*cos(a),y+70*sin(a)),(x+120*cos(a+.5),y+120*sin(a+.5))],2.2,.5)
    A.I=over(np.clip(A.I,0,255),lines).astype(np.float32);cv2.imwrite('/home/claude/test/kittop.png',faded_(A.out()))
if __name__=='__main__': dict(far=lambda:paint(),near=lambda:paint(2.1,830,366,'kitnear',22),top=top)[WHAT]()
