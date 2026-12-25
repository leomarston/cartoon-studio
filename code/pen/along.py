"""along.py: the way along the skirting board, long, for running past. python3 along.py -> /home/claude/test/along.png (8600 wide), near.png (legs of furniture that go by in front, with alpha)"""
import pen
WW=8600
pen.W=WW
from pen import *
import pen as _p
BR='#5E463A'
def paint():
    W=WW;A=Water('#F7F0DF',11);R=random.Random(9);FL=600
    wall=[(-20,-20,0),(W+20,-20,0),(W+20,FL,0),(-20,FL,0)];A.wash(wall,'#EADFB4',.75,.40,0,size=420);A.wash(wall,'#CFC096',.5,.6,0,size=700)
    for x in(900,2700,4700,6200,7600): A.wash([(x,-20,0),(x+620,-20,0),(x+300,FL,0),(x-320,FL,0)],'#B9A581',.45,.4,.2)
    sk=[(-20,520,0),(W+20,520,0),(W+20,FL+4,0),(-20,FL+4,0)];A.flat(sk,'#EDE6D2',.9);A.wash([(-20,574,0),(W+20,574,0),(W+20,FL+4,0),(-20,FL+4,0)],'#B9A98C',.7,.4)
    fl=[(-20,FL,0),(W+20,FL,0),(W+20,1100,0),(-20,1100,0)];A.wash(fl,'#E6C79C',.95,.25,.2,size=300);A.wash(fl,'#C99A74',.45,.6,0,size=260);A.wash([(-20,FL,0),(W+20,FL,0),(W+20,FL+26,0),(-20,FL+26,0)],'#A07860',.6,.3,0,soft=3)
    Y=[FL,628,666,716,782,868,978,1110];J=[]
    for a,b in zip(Y,Y[1:]):
        x=-R.uniform(0,500)
        while x<W:
            n=x+R.uniform(420,1100);J.append((x,a,b));R.random()<.6 and A.wash([(x,a,0),(n,a,0),(n,b,0),(x,b,0)],R.choice(('#D0A078','#DDB287','#BE8C6A')),R.uniform(.25,.6),.4,.35,size=110);x=n
    for x in(500,1900,3300,5200,6300,7500): A.flat([(x+160,640,0),(x+520,640,0),(x+300,860,0),(x-120,860,0)],'#FBF0CF',.70,1.2)
    # what stands along the wall
    def thing(P,b,w,k=.95): A.flat(P,b,1.);A.wash(P,w,k,.3,.3,size=160)
    sock=[(1180,640),(1160,560),(1200,470),(1280,430),(1360,452),(1400,520),(1500,560),(1610,580),(1640,622),(1600,654),(1400,660),(1240,664)];thing(sock,'#EFE3CC','#6E8C8A')
    block=[(2240,360,0),(2480,350,0),(2500,640,0),(2250,650,0)];side=[(2480,350,0),(2570,380,0),(2580,628,0),(2500,640,0)];thing(block,'#F1E6CB','#D9A441',.8);thing(side,'#E2D2AE','#A66E2E')
    ball=[(3060+118*cos(t),540+118*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)];thing(ball,'#F1E6CB','#B4523F',.9)
    boot=[(4060,650,0),(4050,300),(4060,60),(4080,-40,0),(4330,-40,0),(4340,120),(4350,360),(4420,470),(4560,520),(4640,580),(4650,650,0)];thing(boot,'#E6D8B8','#5D5148',1.);sole=[(4040,640,0),(4660,640,0),(4664,676,0),(4040,680,0)];thing(sole,'#D9C79E','#3F3A40',1.)
    can=[(5480,380,0),(5700,380,0),(5700,650,0),(5480,650,0)];thing(can,'#EFE6CF','#7F9C6B',.8);A.flat([(5480,440,0),(5700,440,0),(5700,560,0),(5480,560,0)],'#F1E8D0',.95)
    for i in range(7): x=6300+i*62;p=[(x,190),(x+10,172),(x+40,172),(x+50,190),(x+50,490),(x+40,508),(x+10,508),(x,490)];A.flat(p,'#E9E3D3',.95);A.wash([(x+30,180,0),(x+50,190,0),(x+50,490,0),(x+30,500,0)],'#A7A395',.75,.3,.2)
    b2=[(7120,430,0),(7300,424,0),(7312,644,0),(7128,650,0)];thing(b2,'#F1E6CB','#6E8C8A',.8);b3=[(7150,230,0),(7330,250,0),(7306,430,0),(7134,420,0)];thing(b3,'#F1E6CB','#B4523F',.8);pg=[(7900,650,0),(7880,560),(7930,470),(8060,430),(8200,440),(8290,500),(8330,560),(8330,650,0)];thing(pg,'#EFE3CC','#A8635A',.9)
    for x0,x1 in((1150,1680),(2220,2640),(2960,3200),(4030,4720),(5460,5760),(7100,7340),(7870,8360)): A.wash([(x0,650,0),(x1,650,0),(x1+60,676,0),(x0-20,682,0)],'#7E5B4E',.6,.3,0,soft=6)
    def lines(c):
        I=Pen(c,2.4,3);L=lambda P,w=2.4,a=.85,e=(.3,.3),**k:I.line(P,w,e,BR,a=a,wob=1.1,var=.22,**k)
        for r in range(6):
            for k in range(78):
                x=30+k*112+(r%2)*56;y=30+r*90
                if R.random()<.24: continue
                L([(x-7,y+12),(x-2,y+3),(x+2,y-8)],1.8,.45);L([(x-1,y),(x+9,y-3)],1.7,.42);L([(x-3,y+6),(x-11,y+1)],1.7,.42)
        for x in range(0,W,900): L([(x+R.uniform(0,20),520),(x+450,522),(x+905,520)],2.4);L([(x,FL),(x+440,FL+1),(x+905,FL)],2.8,.95);L([(x+200,534),(x+700,535)],1.7,.5)
        for y in Y[1:-1]:
            for x in range(0,W,1000): L([(x+R.uniform(0,16),y),(x+500,y+R.uniform(-2,2)),(x+R.uniform(985,1004),y)],2.4+(y-FL)/300,.8)
        for x,a,b in J: L([(x,a),(x-6,b)],2.4+(a-FL)/300,.8)
        for _ in range(90): x,y=R.uniform(0,W),R.uniform(620,1060);L([(x,y),(x+R.uniform(40,120),y+R.uniform(-3,3))],1.8,.4)
        for _ in range(34): x,y=R.uniform(0,W),R.uniform(690,1050);L([(x,y),(x+R.uniform(4,9),y+2)],3.4,.6,(.9,.6))
        for q in(sock,block,side,ball,boot,sole,can,b2,b3,pg): c.drawPath(path(spl(q,True)),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear))
        L(b2,3.,closed=True);L(b3,3.,closed=True);L([(7180,300),(7280,310),(7200,390),(7290,396)],7.,.8,(.8,.8));L([(7170,480),(7170,600),(7260,540),(7170,540)],7.,.8,(.8,.8));L(pg,3.,closed=True);L([(7890,600),(8060,560),(8330,590)],2.4);L([(8060,430),(8080,520),(8060,640)],2.2,.6)
        L(sock,3.,closed=True);[L([(1184+i*20,(470,450,440,446)[i%4]),(1190+i*20,(540,520,510,516)[i%4])],2.,.5) for i in range(9)];L([(1390,520),(1440,570),(1420,640)],2.4)
        L(block[1:]+[block[0],block[1]],3.);L([(2480,350,0),(2570,380,0),(2580,628,0),(2500,640,0)],3.);L([(2300,560),(2330,430),(2360,410),(2390,430),(2430,556)],7.,.8,(.8,.8));L([(2318,500),(2414,498)],7.,.8,(.8,.8))
        L(ball,3.,closed=True);L([(2950,520),(3050,480),(3176,520)],2.6);L([(2946,560),(3050,520),(3172,566)],2.6)
        L(boot[:],3.);L(sole,3.,closed=True);[L([(4350+i*8,300+i*44),(4300+i*10,320+i*44)],3.,.8,(.8,.8)) for i in range(4)];L([(4060,120),(4200,132),(4340,118)],2.4)
        L(can,3.,closed=True);L([(5480,440),(5590,450),(5700,440)],2.4);L([(5480,560),(5590,570),(5700,560)],2.4);L([(5530,500),(5560,470),(5600,480),(5620,520),(5650,500)],4.,.7)
        for i in range(7): x=6300+i*62;L([(x+1,280),(x,190),(x+10,173),(x+40,172),(x+50,190),(x+50,490),(x+40,508),(x+10,508),(x,490),(x,320)],2.4,.9)
    return A.out(),lines
def near():
    """furniture legs, close: dark, brown, they go by twice as fast"""
    S=skia.Surface(2600,1080);c=S.getCanvas();c.clear(0);I=Pen(c,5.,4)
    def leg(x,w,c1,c2,b=40): P=[(x,-30,0),(x+w,-30,0),(x+w-b*.6,500),(x+w-b,1130,0),(x+b,1130,0),(x+b*.6,500)];I.fill(P,c1);I.clip(P,lambda:(I.fill([(x-20,-40,0),(x+w*.34,-40,0),(x+w*.38,1140,0),(x-20,1140,0)],c2)));I.line(P,6.,closed=True,c_='#1E1418');[I.line([(x+w*(.5+.13*i),60+i*110),(x+w*(.49+.13*i),420+i*160)],3.,(.2,.2),'#1E1418',a=.6) for i in range(3)]
    leg(120,300,'#3A2428','#28181E');leg(1500,240,'#4A2E2C','#32201F',10)
    P=[(1960,1090,0),(1980,880),(2100,820),(2240,860),(2300,1000),(2320,1090,0)];I.fill(P,'#2E2A35');I.line(P,6.,c_='#17131A')
    return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
if __name__=='__main__':
    o,l=paint()
    S=skia.Surface(WW,1080);c=S.getCanvas();c.clear(0);l(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);al=a[...,3:].astype(np.float32)/255.;o=np.clip(a[...,:3]*al+o*(1-al),0,255).astype(np.uint8)
    f=o.astype(np.float32);g=f@np.array([.114,.587,.299],np.float32);f=f*.70+g[...,None]*.30;o=np.clip(f*.80+np.array([226,238,244],np.float32)*.20,0,255).astype(np.uint8)
    cv2.imwrite('/home/claude/test/along.png',o);cv2.imwrite('/home/claude/test/near.png',near());cv2.imwrite('/tmp/al.jpg',np.vstack([cv2.resize(o[:,:3500],(1750,540),interpolation=3),cv2.resize(o[:,3500:],(1750,540),interpolation=3)]),[1,88])
