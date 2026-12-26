"""bath_bg.py: a bathroom in the afternoon, from as low as a soap. 3400 wide. python3 bath_bg.py -> /home/claude/test/bath.png, bath_near.png"""
import pen
WW=3400
pen.W=WW
from pen import *
BR='#54484E'
def tub():
    rim=[(520,120),(560,78),(700,70),(1700,66),(2700,70),(2850,78),(2894,120),(2850,162),(2700,166),(1700,170),(700,166),(560,162)]
    be=[(620,160,0),(1700,168),(2796,160,0),(2776,300),(2690,440),(2500,556),(2300,590),(1700,600),(1110,590),(900,556),(720,440),(640,300)];return rim,be
def claw(x,y,f=1):
    """a paw with four toes on a ball"""
    m=lambda P:[(x+f*a,y+b)+tuple(r) for a,b,*r in P]
    leg=m([(-86,-190,0),(-40,-214),(60,-200,0),(66,-130),(40,-84),(46,-40),(-40,-40),(-46,-96),(-72,-140)]);ball=m([(56*cos(t),-24+34*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)]);toes=[m([(a-15,-56),(a-2,-72),(a+16,-58),(a+18+k,-24),(a+6+k*1.4,-8,0),(a-8+k,-26)]) for a,k in((-40,-10),(-14,-3),(14,4),(40,12))];return leg,ball,toes
def paint():
    W=WW;A=Water('#FAF6EC',31);R=random.Random(5);FL=572
    wall=[(-20,-20,0),(W+20,-20,0),(W+20,FL,0),(-20,FL,0)];A.wash(wall,'#A8D0BE',.95,.30,0,size=520);A.wash(wall,'#8CBBAE',.35,.6,0,size=300);TL=[]
    for j,y in enumerate(range(-60,FL,126)):
        for i in range(-1,24): x=i*150+(j%2)*75;q=[(x+4,y+4,0),(x+146,y+4,0),(x+146,min(FL,y+122),0),(x+4,min(FL,y+122),0)];TL.append(q);R.random()<.34 and A.wash(q,R.choice(('#7FB3A4','#9CC9B4','#C3DCC0')),R.uniform(.3,.55),.35,.3,size=90)
    A.wash([(-20,FL-60,0),(W+20,FL-60,0),(W+20,FL,0),(-20,FL,0)],'#4F7F86',.75,.3,.2,size=200)
    fl=[(-20,FL,0),(W+20,FL,0),(W+20,1100,0),(-20,1100,0)];A.wash(fl,'#F3E3C4',.9,.25,.1,size=300);A.wash(fl,'#E2C9A8',.35,.6,0,size=240);T=[];Y=[FL,600,634,676,728,794,878,986,1130];VX=1700;VY=250;pt=lambda x,y:(VX+(x-VX)*(y-VY)/(1080-VY),y)
    for i,(a,b) in enumerate(zip(Y,Y[1:])):
        for k in range(-40,41):
            x0,x1=VX+k*190,VX+(k+1)*190;q=[(*pt(x0,a),0),(*pt(x1,a),0),(*pt(x1,b),0),(*pt(x0,b),0)]
            if q[1][0]<-60 and q[2][0]<-60 or q[0][0]>W+60 and q[3][0]>W+60: continue
            T.append(q);((i+k)%2==0) and A.wash(q,R.choice(('#8FB4C4','#84AABC','#9BBCC8')),R.uniform(.62,.85),.3,.3,size=90)
    # a towel, a basket
    tw=[(3010,-20,0),(3330,-20,0),(3322,250),(3336,420,0),(3260,436),(3180,424),(3100,440),(3018,426,0),(3026,220)];A.flat(tw,'#F6E9D8',1.);A.wash(tw,'#E39A7E',.9,.3,.3,size=200)
    for y in(300,346): A.wash([(3016,y,0),(3330,y-4,0),(3332,y+22,0),(3018,y+26,0)],'#F6E9D8' if 0 else '#B9604E',.8,.3,.1)
    A.wash([(3010,-20,0),(3080,-20,0),(3090,430),(3018,426,0)],'#8E5A62',.55,.35,0)
    bk=[(3060,500,0),(3420,500,0),(3420,840,0),(3100,840,0)];A.wash([(2900,850),(3100,800),(3420,830,0),(3420,900,0),(3000,920)],'#6F7F98',.6,.3,.2);A.flat(bk,'#F1E0BE',1.);A.wash(bk,'#C99A5E',.95,.35,.3,size=120);A.wash([(3060,500,0),(3190,500,0),(3210,840,0),(3100,840,0)],'#7E5648',.55,.3,0);br=[(3040,470,0),(3420,470,0),(3420,520,0),(3044,520,0)];A.flat(br,'#F1E0BE',1.);A.wash(br,'#B98448',1.,.3,.3)
    # under the tub it is dark; then the tub
    A.wash([(700,470,0),(2700,470,0),(2760,700),(2300,742),(1000,746),(560,706)],'#56698A',.80,.25,.2,size=260,soft=5);A.wash([(820,470,0),(2600,470,0),(2620,640),(1700,668),(800,640)],'#4A5478',.55,.3,0,soft=12)
    pp=[(1236,540,0),(1296,540,0),(1296,690,0),(1236,690,0)];A.flat(pp,'#E8D9B0',1.);A.wash(pp,'#B98B4A',1.,.3,.3);A.wash([(1236,540,0),(1258,540,0),(1258,690,0),(1236,690,0)],'#5E4A4E',.6,.3,0);pr=[(1212,676,0),(1320,676,0),(1330,704,0),(1202,704,0)];A.flat(pr,'#E8D9B0',1.);A.wash(pr,'#C29A54',1.,.3,.3)
    rim,be=tub();cl=[claw(960,742,1),claw(2450,742,-1)]
    A.flat(be,'#FBF8F1',1.);A.wash(be,'#E9E6EC',.7,.3,.2,size=500);A.wash([(640,330),(1100,430),(1700,452),(2300,430),(2780,320),(2690,440),(2500,556),(2300,590),(1700,600),(1110,590),(900,556),(720,440)],'#B9B4D2',.75,.35,.1,size=300);A.wash([(760,500),(1200,546),(1700,556),(2300,540),(2640,480),(2500,560),(2300,594),(1700,604),(1110,594),(900,560)],'#8E8CB8',.70,.3,.1);A.wash([(620,160,0),(900,164,0),(860,340),(940,560),(720,440),(640,300)],'#A9A6CC',.55,.3,.1)
    A.wash([(620,160,0),(2796,160,0),(2790,206),(1700,214),(626,206)],'#9C9AC4',.62,.3,.1);A.flat(rim,'#FDFBF5',1.);A.wash([(530,136),(1700,140),(2890,132),(2850,162),(2700,166),(1700,170),(700,166),(560,162)],'#BDB8D6',.7,.3,.1)
    for l,b,t in cl:
        for q in(l,b,*t): A.flat(q,'#F6E6B8',1.);A.wash(q,'#D9A64A',1.,.35,.35,size=70)
        A.wash([(p[0]*1.+(-0),p[1])+tuple(p[2:]) for p in l[4:]]+[l[0]],'#8E5F3A',.6,.3,0);A.wash(b[2:9],'#8E5F3A',.6,.3,0)
    # a pipe, and the shine
    for s in([(700,214),(760,214,0),(752,330),(770,420,0),(720,380),(690,290)],[(790,214,0),(812,214,0),(806,300),(816,390,0),(792,340)]): A.flat(s,'#FFFFFF',.8)
    # the mat, the puddle
    mt=[(110,766,0),(880,758,0),(910,850),(930,946,0),(500,958),(20,950,0),(60,850)];A.wash([(x-26,y+22)+tuple(r) for x,y,*r in mt],'#6F7F98',.6,.3,.1);A.flat(mt,'#FBE8DC',1.,2.2);A.wash(mt,'#E68F86',.92,.35,.3,size=120,rough=2.);A.wash([(20,950,0),(60,850),(110,766,0),(250,764,0),(190,860),(170,954,0)],'#A95A70',.5,.35,0)
    pu=[(1820,770),(1960,738),(2140,744),(2260,784),(2230,830),(2080,850),(1900,842),(1800,812)];A.wash(pu,'#7FA6BE',.75,.35,.5,size=140);A.flat([(1870,776),(1960,756),(2060,758),(1980,776)],'#FDFDFA',.8);A.flat([(2120,806),(2200,796),(2170,820),(2100,826)],'#FDFDFA',.6)
    # the window lies on the floor: everything else gets a coat of afternoon shade
    wi=[[(x,640,0),(x+300,640,0),(x+300-330,1100,0),(x-330-60,1100,0)] for x in(1430,1790,2560,2920)];A.wash(fl,'#A7A3CC',.42,.3,0,size=500,holes=wi)
    for q in wi: A.wash(q,'#FFE9AE',.35,.3,0)
    st=random.Random(4)
    def lines(c):
        I=Pen(c,2.4,3);L=lambda P,w=2.4,a=.85,e=(.3,.3),**k:I.line(P,w,e,BR,a=a,wob=1.1,var=.22,**k)
        for q in TL:
            if st.random()<.62: L([q[0][:2],q[1][:2]],1.7,.42)
            if st.random()<.62: L([q[1][:2],q[2][:2]],1.7,.42)
        for q in T: L([q[0][:2],q[3][:2]],1.8+(q[0][1]-FL)/300,.5);L([q[3][:2],q[2][:2]],1.8+(q[0][1]-FL)/300,.5)
        L([(-10,FL-60),(W/2,FL-61),(W+10,FL-60)],2.4,.8);L([(-10,FL),(W/2,FL+1),(W+10,FL)],2.8,.9)
        K=[be,rim,tw,bk,br,mt,pp,pr]+[z for l,b,t in cl for z in(l,b,*t)]
        cl_=lambda q:c.drawPath(path(spl(q,True)),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear))
        for q in K: cl_(q)
        L(pp,2.8,closed=True);cl_(pr);L(pr,2.8,closed=True);cl_(be);L(be,3.2,closed=True);L(rim,3.4,closed=True);L([(600,140),(1700,146),(2820,138)],1.8,.45)
        for l,b,t in cl:
            for q in(l,b,*t): cl_(q);L(q,3.,closed=True)
        L(tw,2.8,closed=True);[L([(3060+k*62,-10),(3066+k*60,180),(3056+k*64,410)],1.7,.45) for k in range(4)]
        L(bk,3.,closed=True)
        for j in range(8): [L([(3080+i*40+(j%2)*20,540+j*38),(3098+i*40+(j%2)*20,530+j*38),(3116+i*40+(j%2)*20,540+j*38)],2.2,.6) for i in range(9)]
        c.drawPath(path(spl(br,True)),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear));L(br,3.,closed=True)
        m_=spl(mt,True);E,l_=even(m_,17.,True)
        for i,(x,y) in enumerate(E): a=math.atan2(y-856,x-480);L([(x,y),(x+15*cos(a),y+13*sin(a)+4)],2.4,.8)
        for i in range(150): x=st.uniform(80,890);y=st.uniform(784,940);L([(x,y),(x+7,y+9),(x+14,y)],1.9,.5)
        L(pu,2.2,.7,closed=True)
    return A.out(),lines
def near(c):
    """a plug on its chain and the edge of a sponge, right in front of us"""
    I=Pen(c,5.,3);s=[(-60,1100,0),(-60,760),(60,700),(260,716),(420,700),(520,770),(540,1100,0)];I.fill(s,'#C9973C');R=random.Random(3);[I.fill([(x+a*cos(t),y+b*sin(t)) for t in np.linspace(0,2*pi,10,endpoint=False)],'#8E6428') for x,y,a,b in((R.uniform(-20,500),R.uniform(770,1080),R.uniform(8,26),R.uniform(6,18)) for _ in range(34))];I.line(s)
if __name__=='__main__':
    base,lines=paint();im=over(base,lines);cv2.imwrite('/home/claude/test/bath.png',im)
    S=skia.Surface(1000,1080);c=S.getCanvas();c.clear(0);near(c);cv2.imwrite('/home/claude/test/bath_near.png',S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType));cv2.imwrite('/tmp/bath.jpg',cv2.resize(im,(1900,604),interpolation=3),[1,90])
