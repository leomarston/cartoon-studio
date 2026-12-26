"""ort3.py: the places for "A bit off the top". python3 ort3.py aussen|innen|spiegel|gleis -> /home/claude/test/<name>.npy"""
from ort2 import *
def tafel(b,P,F=('#E3D3B2','#D5C29C'),st=.9,w=2.5,cl='#4B3829'): b.frei([P]);b.lasur([P],F,st,rand=.3);b.feder([zu(P)],w,cl,.88)
def rechteck(x0,y0,x1,y1,k=2): return A((x0,y0),(x1+k,y0-k),(x1,y1),(x0-k,y1+k))
def wiese(b,W,H,y,r,boden=('#DBE596','#CADA79','#E6EBAB'),n=8,seed=60):
    """hills, bushes, a meadow from y on"""
    Hg=[(-20,y-90,0)]+[(x,y-90-40*sin(x*.0043+1)-20*sin(x*.011)) for x in range(300,W,420)]+[(W+20,y-104,0)];b.lasur([bogen(Hg+[(W+20,y+140,0),(-20,y+140,0)],zu=True)],('#C6D9C2','#B5CDBB','#D6E2C6'),.72,fleck=.18,wolke=300,zitter=2,rand=.12);b.feder([bogen(Hg)],1.6,'#8FA08C',.6,luecken=.05)
    for i in range(n): x=(i+.5)*W/n+r.uniform(-90,90);w,h=r.uniform(90,230),r.uniform(50,118);y_=y-6;busch(b,[(x-w,y_),(x-w*.95,y_-h*.6),(x-w*.4,y_-h*1.05),(x+w*.1,y_-h*.86),(x+w*.55,y_-h*1.15),(x+w*.98,y_-h*.5),(x+w,y_),(x,y_+8)],('#D3E19A','#BDD381'),('#A6C36C','#93B263'),.95,'#8A9A6C',1.6,.72,seed+i,[(x-w,y_+10),(x-w*.5,y_-h*.3),(x+w*.4,y_-h*.36),(x+w,y_-h*.1),(x+w,y_+14)],4,(9,18),(4,10),.62)
    G=[(-20,y,0)]+[(x,y-7*sin(x*.006)) for x in range(400,W,500)]+[(W+20,y,0)];P=[bogen(G+[(W+20,H+20,0),(-20,H+20,0)],zu=True)];b.frei(P,2.);b.lasur(P,boden,.95,fleck=.15,wolke=260,verlauf=(0,y,0,H,.72,1.3),rand=.18,gr=.10);b.feder([bogen(G)],2.,'#7E8852',.7,luecken=.08)
    for i in range(W//420): x,yy,w=r.uniform(0,W),r.uniform(y+50,H),r.uniform(180,320);M=b.maske([ei(x,yy,w,30,i)],8,8);b.lasur(None,('#B7CB6E','#A5BC63'),.55,fleck=.32,wolke=110,M=M,rand=0)
def gras(b,P,r): 
    for x,y in P: Z=[bogen([(x+j*9,y+4,0),(x+j*13-4,y-r.uniform(18,34)),(x+j*17+r.uniform(-6,8),y-r.uniform(30,54),0),(x+j*11+8,y-12),(x+j*9+9,y+4,0)],zu=True) for j in range(-3,4)];b.frei(Z,0,(),.8);b.lasur(Z,('#A6C35C','#8BAE4C'),1.,rand=.3);b.feder([zu(z) for z in Z],2.,'#46562E',.82)
def aussen(W=2900,H=1200,seed=21):
    """a small house with a big window. it's got a pole outside"""
    b=Blatt(W,H,seed);r=random.Random(3);himmel(b,((400,260,380,130,.55),(1000,140,330,90,.42),(2400,230,400,140,.6),(1700,90,420,70,.35)),9);wiese(b,W,H,690,r,n=7)
    o=[(-20,960,0),(600,950),(1300,966),(2000,952),(2920,966,0)];u=[(2920,1110,0),(2100,1124),(1300,1108),(600,1122),(-20,1110,0)];P=[bogen(o+u,zu=True)];b.frei(P,2.6);b.lasur(P,('#F0E2C0','#E6D4AA','#F7EED6'),.98,fleck=.2,wolke=230,rand=.35,gr=.18);b.feder([bogen(o),bogen(u)],2.1,'#8A7A52',.72,luecken=.07);b.feder([bogen([(x,y),(x+w*.5,y-3),(x+w,y+2)]) for x,y,w in((r.uniform(0,W),r.uniform(985,1090),r.uniform(40,120)) for _ in range(26))],1.7,'#A8925F',.6)
    # a tree next to it
    stamm(b,[(2440,960,0),(2478,900),(2484,700),(2462,560,0),(2496,540,0),(2532,640),(2560,560,0),(2600,552,0),(2580,700),(2588,900),(2640,964,0),(2560,950),(2500,968)],[(2430,970),(2478,900),(2484,700),(2450,540),(2500,560),(2520,700),(2530,970)],14,risse=([(2550,860),(2556,780)],[(2520,740),(2516,690)]));busch(b,[(2300,560),(2240,470),(2290,360),(2380,300),(2430,210),(2560,180),(2690,220),(2760,320),(2850,400),(2840,520),(2740,590),(2620,570),(2520,612),(2420,570)],('#BCD873','#A6C95F','#D3E38F'),('#7FAB52','#66994E'),1.,'#2B3A1E',2.8,.88,23,[(2220,520),(2400,440),(2560,500),(2720,430),(2880,430),(2860,620),(2300,640)],8,(18,38),(10,25),1.45,1,.34)
    # the house
    P=[A((1180,400),(2120,394),(2122,962),(1178,966))];b.frei(P,1);b.lasur(P,('#F2E3BE','#E8D3A4','#F8EDD2'),.95,fleck=.18,wolke=210,rand=.35,zitter=1.2,gr=.14);b.feder([zu(P[0])],2.7,'#4B3829',.88);k=[A((1178,900),(2122,898),(2122,962),(1178,966))];b.lasur(k,('#B99E8C','#A88D7E'),.8,fleck=.25,rand=.3);b.feder([A((1178,900),(2122,898))]+[A((x,900),(x+2,964)) for x in range(1250,2120,94)],2.2,'#4B3829',.8)
    M=b.maske([bogen([(1180,400,0),(2120,394,0),(2120,452),(1650,462),(1180,456,0)],zu=True)],4,2.5);b.lasur(None,('#A595A6','#988CA0'),.7,M=M,rand=0,fleck=.2)
    s_=A((1840,150),(1930,148),(1932,300),(1838,304));tafel(b,s_,('#C98A6C','#B5745A'),1.,2.6);b.feder([A((1840,190),(1931,188)),A((1840,230),(1931,228)),A((1884,150),(1884,188)),A((1862,190),(1862,229)),A((1908,190),(1908,229))],2.,'#4B3829',.7);tafel(b,A((1826,134),(1944,132),(1944,154),(1826,156)),('#A79A92',),1.,2.4)
    D=A((1110,402),(1260,240),(2050,232),(2190,394));b.frei([D]);b.lasur([D],('#C77B62','#B4664F','#D59478'),1.,fleck=.25,wolke=110,rand=.35);b.feder([zu(D)],2.9,'#4B3829',.9);b.feder([bogen([(x+(y-240)*-.92*(1 if x<1650 else -1)*abs(x-1650)/560.,y),(x+18+(y-240)*-.9*(1 if x<1650 else -1)*abs(x-1650)/560.,y+15),(x+36+(y-240)*-.9*(1 if x<1650 else -1)*abs(x-1650)/560.,y+1)]) for y in range(262,384,30) for x in range(1290,2020,38)],1.9,'#7A4334',.6)
    # window, door
    F=A((1270,520),(1730,516),(1732,846),(1270,850));tafel(b,F,w=2.6);g=A((1294,544),(1708,540),(1710,824),(1294,828));b.frei([g]);b.lasur([g],('#B4CFCB','#9DBEBF','#D0E1DA'),.95,fleck=.3,wolke=110,rand=.25);b.feder([zu(g),A((1502,542),(1503,826))],2.5,'#4B3829',.88)
    M_=[A((1240,470),(1762,466),(1800,560),(1206,566))];b.frei(M_);b.lasur(M_,('#F7F0E2',),.8,rand=.3);SR=[A((1240+i*52.2,470),(1240+(i+1)*52.2,470),(1206+(i+1)*59.4,566),(1206+i*59.4,566)) for i in range(0,10,2)];b.lasur(SR,('#CF6F62','#BF5C52'),.95,rand=.3,fleck=.2);b.feder([zu(M_[0])]+[A((1240+i*52.2,470),(1206+i*59.4,566)) for i in range(1,10)]+[bogen([(1206+i*59.4,566),(1206+(i+.5)*59.4,590),(1206+(i+1)*59.4,566)]) for i in range(10)],2.4,'#4B3829',.86)
    F=A((1830,528),(2044,526),(2046,956),(1830,958));tafel(b,F,w=2.6);d=A((1850,548),(2024,546),(2026,956),(1850,956));b.frei([d]);b.lasur([d],('#7F9C94','#6D8B85','#93AEA2'),1.,fleck=.2,rand=.35);g=A((1876,578),(1998,576),(2000,760),(1876,762));b.frei([g]);b.lasur([g],('#B4CFCB','#D0E1DA'),.9,rand=.3);b.feder([zu(d),zu(g),zu(ei(2004,800,8,8,2,.0))],2.5,'#2C3B3A',.88);tafel(b,A((1816,956),(2060,954),(2070,986),(1806,988)),('#C9BEB0',),1.)
    M=b.maske([ei(1650,984,560,18,3)],5,6);b.lasur(None,('#B7A483','#A6947A'),.7,M=M,rand=0,fleck=.25);gras(b,((300,948),(900,952),(1130,962),(2230,960),(700,1160),(1900,1160),(2700,1140)),r);return b.fertig(.024)
def bild_(b,x,y,w,h,art,F=('#F6EFDF','#EDE2CA')):
    """somebody's head on the wall, only the hair counts"""
    P=rechteck(x,y,x+w,y+h);tafel(b,P,('#A5795A','#91684C'),1.,2.5);g=rechteck(x+14,y+14,x+w-14,y+h-14);b.frei([g]);b.lasur([g],F,.9,rand=.2);b.feder([zu(g)],2.1,'#4B3829',.8);cx,cy=x+w*.5,y+h*.60;K=ei(cx,cy,w*.17,h*.19,3,.02);b.frei([K]);b.lasur([K],('#E3B893','#D5A67F'),1.,rand=.35)
    H_={0:[(cx-w*.2,cy,0),(cx-w*.24,cy-h*.16),(cx-w*.08,cy-h*.36),(cx+w*.22,cy-h*.34),(cx+w*.10,cy-h*.18),(cx+w*.2,cy-h*.02,0),(cx,cy-h*.12)],1:[(cx-w*.2,cy+h*.18,0),(cx-w*.27,cy-h*.1),(cx,cy-h*.28),(cx+w*.27,cy-h*.1),(cx+w*.2,cy+h*.18,0),(cx+w*.14,cy-h*.08),(cx-w*.14,cy-h*.08)],2:[(cx-w*.05,cy-h*.16,0),(cx-w*.10,cy-h*.38),(cx-w*.02,cy-h*.32),(cx+w*.02,cy-h*.42),(cx+w*.06,cy-h*.32),(cx+w*.13,cy-h*.36),(cx+w*.06,cy-h*.16,0)]}[art];Z=bogen(H_,zu=True);b.frei([Z]);b.lasur([Z],(('#6B4B3F',),('#C98A4C',),('#5E6E8E',))[art],1.,rand=.35);b.feder([zu(K),zu(Z)],2.2,'#3B2A22',.85)
def innen(W=2800,H=1250,seed=31):
    """inside: a row of chairs, a window, one big mirror"""
    b=Blatt(W,H,seed);r=random.Random(5);Q=[A((-20,-20),(W+20,-20),(W+20,930),(-20,930))];b.lasur(Q,('#CFE2D3','#BFD6C7','#DEEBDD'),.92,fleck=.17,wolke=280,rand=0,gr=.11);M=b.maske([bogen([(-20,-20,0),(W+20,-20,0),(W+20,96,0),(1400,84),(-20,100,0)],zu=True)],4,3);b.lasur(None,('#A9A3B4','#9C97AA'),.55,M=M,rand=0,fleck=.2);b.feder([A((-20,58),(W+20,52))],2.2,'#6F7F76',.7)
    P=[A((-20,700),(W+20,694),(W+20,930),(-20,930))];b.frei(P,1);b.lasur(P,('#F0E4C8','#E6D6B2'),.95,fleck=.16,wolke=220,rand=.2,gr=.11);b.feder([A((-20,700),(W+20,694)),A((-20,722),(W+20,716)),A((-20,900),(W+20,898))]+[A((x,722),(x+1,898)) for x in range(40,W,86)],2.1,'#7A6A4C',.7,luecken=.04)
    F=[A((-20,926),(W+20,924),(W+20,H+20),(-20,H+20))];b.frei(F,1);b.lasur(F,('#F4ECDA','#EBDFC6'),.9,fleck=.15,wolke=240,rand=.2,gr=.12);vx,vy=1400,300;L=[];K=[];ys=[926,962,1012,1080,1172,1290]
    for j in range(5):
        for i in range(-26,27):
            if (i+j)%2: continue
            f=lambda k,y:vx+(k*66)*(y-vy)/(926-vy);K.append(A((f(i,ys[j]),ys[j]),(f(i+1,ys[j]),ys[j]),(f(i+1,ys[j+1]),ys[j+1]),(f(i,ys[j+1]),ys[j+1])))
    b.lasur(K,('#D9A48C','#CC9279','#E2B7A0'),.85,fleck=.22,wolke=150,rand=.2,zitter=1.2,gr=.13);b.feder([A((-20,926),(W+20,924))],2.7,'#5B4636',.85)
    # door
    tafel(b,A((110,250),(412,246),(414,926),(108,928)),w=2.7);d=A((136,276),(386,272),(388,926),(134,928));b.frei([d]);b.lasur([d],('#7F9C94','#6D8B85','#93AEA2'),1.,fleck=.2,rand=.35);g=A((170,316),(352,312),(354,640),(168,642));b.frei([g]);b.lasur([g],('#D3E6EE','#DCE9C8','#EAF1EC'),.9,fleck=.35,wolke=120,rand=.25);b.feder([zu(d),zu(g),zu(ei(362,690,11,11,2,.0))],2.6,'#2C3B3A',.88)
    # window: one sees the meadow
    tafel(b,A((560,190),(1240,184),(1242,612),(558,616)),w=2.7);g=A((590,220),(1210,214),(1212,582),(588,586));b.frei([g]);mg=b.maske([g],.5);b.lasur(None,('#B5D5EA','#CDE3F1','#F4F8F6'),.75,M=mg,rand=0,fleck=.35,wolke=160);w_=[bogen([(588,500,0),(760,480),(980,506),(1212,478,0),(1212,590,0),(588,590,0)],zu=True)];b.lasur(w_,('#D3E19A','#BDD381'),.95,rand=.3);b.feder([w_[0][:len(w_[0])//2],zu(g),A((900,218),(901,584))],2.5,'#4B3829',.86);tafel(b,A((540,612),(1262,606),(1264,636),(538,640)),w=2.4)
    b.feder([A((560,166),(1240,160))],3.2,'#6B4B39',.88)
    for x0,x1 in((548,650),(1150,1256)): V=bogen([(x0,164,0),(x1,162,0),(x1-14,340),(x1+4 if x0<800 else x1,600,0),(x0,604,0),(x0+10,380)],zu=True);b.frei([V]);b.lasur([V],('#E7B7A6','#DBA392'),.95,rand=.35,fleck=.25);b.feder([zu(V)]+[bogen([(x0+k,168),(x0+k-4,380),(x0+k+3,598)]) for k in(28,54,80)],2.2,'#6B4038',.8)
    for x,y,w,h,a in((1330,240,130,160,0),(1490,270,130,160,1),(1410,440,120,150,2)): bild_(b,x,y,w,h,a)
    # the mirror
    F=bogen([(1740,150,0),(2340,144,0),(2342,560,0),(1738,566,0)],zu=True);tafel(b,F,('#C98F5E','#B37B4D'),1.,2.8);g=A((1770,178),(2312,172),(2314,532),(1768,538));b.frei([g]);b.lasur([g],('#DCEBE8','#C6DCDA','#EDF5F1'),.9,fleck=.3,wolke=150,rand=.25);b.feder([zu(g)],2.5,'#4B3829',.86);b.feder([A((1830,300),(1930,200)),A((1850,330),(1980,200))],2.,'#9CB4B4',.8)
    for x in range(1780,2320,88): q=ei(x,122,19,21,4,.03);b.frei([q]);b.lasur([q],('#F7E7A6','#F3D98A'),.8,rand=.4);b.feder([zu(q)],2.1,'#6B5030',.8)
    tafel(b,A((1700,600),(2380,594),(2382,632),(1698,638)),('#E9DAB8','#DCC79C'),1.,2.6)
    for x,h,w,cl in((1740,74,20,'#8FB0B4'),(1788,54,24,'#D9695A'),(1836,88,16,'#E0BD6A'),(2220,60,26,'#A9C28A'),(2276,84,18,'#C9808A'),(2330,56,24,'#8E8398')): P=bogen([(x-w,600,0),(x-w,600-h*.6),(x-w*.4,600-h*.8),(x-w*.4,600-h,0),(x+w*.4,600-h,0),(x+w*.4,600-h*.8),(x+w,600-h*.6),(x+w,600,0)],zu=True);b.frei([P]);b.lasur([P],(cl,),.95,rand=.35,fleck=.25);b.feder([zu(P)],2.2,'#3B2A2A',.85)
    # a plant that's doing better than anybody
    x=2600;T=bogen([(x-70,930,0),(x-84,800,0),(x+84,798,0),(x+70,930,0)],zu=True);BL=[bogen([(x,800,0),(x+dx*.35,800-h*.75),(x+dx,800-h,0),(x+dx*.75,800-h*.35)],zu=True) for dx,h in((-190,180),(-130,330),(-50,430),(40,460),(120,360),(200,210),(-230,60),(230,70))];b.frei(BL+[T]);b.lasur(BL,('#8DB05C','#6E9648'),1.,rand=.3);b.frei([T]);b.lasur([T],('#C97F5C','#B56E4E'),.95,rand=.3);b.feder([zu(z) for z in BL]+[zu(T),A((x-86,826),(x+86,824))],2.5,'#33402A',.86)
    M=b.maske([ei(1980,1016,250,26,4)],5,6);b.lasur(None,('#B7A183','#A6907A'),.8,M=M,rand=0,fleck=.25);return b.fertig(.024)
def spiegel(W=2100,H=1200,seed=41):
    """what he sees"""
    b=Blatt(W,H,seed);r=random.Random(5);Q=[A((-20,-20),(W+20,-20),(W+20,H+20),(-20,H+20))];b.lasur(Q,('#CFE2D3','#BFD6C7','#DEEBDD'),.92,fleck=.17,wolke=280,rand=0,gr=.11);F=A((170,-60),(1930,-60),(1934,960),(166,964));tafel(b,F,('#C98F5E','#B37B4D'),1.,3.2);g=A((240,-60),(1860,-60),(1864,890),(236,894));b.frei([g]);m=b.maske([g],.6);b.lasur(None,('#E2EFEA','#D2E4DE','#F0F6F2'),.8,M=m,rand=.0,fleck=.18,wolke=260)
    w_=A((236,640),(1864,636),(1864,892),(236,894));b.lasur([w_],('#F0E4C8','#E6D6B2'),.7,rand=.1,fleck=.2);f=A((520,60),(1180,56),(1182,470),(518,474));b.lasur([f],('#E3D3B2',),.7,rand=.3);g2=A((548,88),(1152,84),(1154,442),(546,446));b.frei([g2]);mg=b.maske([g2],.5);b.lasur(None,('#C5DDEC','#DCEAF3'),.7,M=mg,rand=0,fleck=.3);b.lasur([bogen([(546,380,0),(800,360),(1154,384,0),(1154,446,0),(546,446,0)],zu=True)],('#DAE6AC','#C9DB95'),.8,rand=.2);b.feder([zu(f),zu(g2),A((850,86),(851,444)),A((236,640),(1864,636))],2.1,'#8A7E68',.7)
    b.feder([zu(g)],3.2,'#4B3829',.88);b.feder([A((1560,330),(1790,90)),A((1610,360),(1840,120))],2.4,'#A9BEBE',.75);t=A((-20,960),(W+20,956),(W+20,H+20),(-20,H+20));tafel(b,t,('#E9DAB8','#DCC79C'),1.,3.2);b.feder([A((-20,1000),(W+20,996))],2.2,'#7A6A4C',.6)
    for x,h,w,cl in((120,250,58,'#8FB0B4'),(290,180,70,'#D9695A'),(1800,230,54,'#E0BD6A'),(1960,170,74,'#A9C28A')): P=bogen([(x-w,1070,0),(x-w,1070-h*.6),(x-w*.4,1070-h*.8),(x-w*.4,1070-h,0),(x+w*.4,1070-h,0),(x+w*.4,1070-h*.8),(x+w,1070-h*.6),(x+w,1070,0)],zu=True);b.frei([P]);b.lasur([P],(cl,),.95,rand=.35,fleck=.25);b.feder([zu(P)],3.,'#3B2A2A',.87)
    return b.fertig(.024)
def gleis(W=5200,H=1150,seed=51):
    """the line from the side. it's long"""
    b=Blatt(W,H,seed);r=random.Random(8);himmel(b,[(300+i*520,r.uniform(120,320),r.uniform(260,420),r.uniform(80,140),r.uniform(.35,.6)) for i in range(10)],11);wiese(b,W,H,600,r,n=13,seed=80)
    for x,k in((900,1.),(2500,.8),(4300,1.1)):
        X=lambda u:x+u*k;Y=lambda v:690+v*k;stamm(b,[(X(-60),Y(0),0),(X(-26),Y(-40)),(X(-22),Y(-190),0),(X(26),Y(-190),0),(X(28),Y(-40)),(X(64),Y(0),0),(X(0),Y(-8))],[(X(-70),Y(10)),(X(-26),Y(-40)),(X(-24),Y(-200)),(X(4),Y(-200)),(X(4),Y(10))],int(x),w=2.4);busch(b,[(X(-200),Y(-190)),(X(-210),Y(-290)),(X(-130),Y(-370)),(X(-20),Y(-420)),(X(110),Y(-390)),(X(200),Y(-300)),(X(190),Y(-190)),(X(80),Y(-150)),(X(-90),Y(-150))],('#C4DB82','#AFCF6E','#D6E497'),('#8CB45C','#74A155'),1.,'#46562E',2.3,.82,int(x)+3,[(X(-210),Y(-200)),(X(-60),Y(-250)),(X(100),Y(-230)),(X(220),Y(-260)),(X(200),Y(-140)),(X(-100),Y(-130))],7,(14,28),(8,18),1.,1,.4)
    # poles
    for x in range(260,W,640): P=[band([(x,250),(x+3,500),(x,724)],9)];b.frei(P);b.lasur(P,('#BFA384','#A88C70'),1.,rand=.3);q=[band([(x-50,286),(x+50,284)],7)];b.frei(q);b.lasur(q,('#BFA384',),1.,rand=.3);b.feder([zu(P[0]),zu(q[0])],2.1,'#4A382C',.82)
    b.feder([bogen([(x+dx,284),(x+320+dx,350),(x+640+dx,284)]) for x in range(-380,W,640) for dx in(-42,42)],1.5,'#5B5650',.6)
    # ballast, sleepers, rails
    P=[bogen([(-20,790,0),(1200,782),(2600,792),(3900,784),(W+20,790,0),(W+20,936,0),(3900,944),(2600,932),(1200,942),(-20,936,0)],zu=True)];b.frei(P,3);b.lasur(P,('#DCCFB4','#CDBD9F','#E6DCC6'),.95,fleck=.26,wolke=90,rand=.3,gr=.28);b.feder([P[0][:len(P[0])//2],P[0][len(P[0])//2:]],2.,'#7A6A55',.7,luecken=.08)
    S=[A((x+12,812),(x+44,812),(x+34,904),(x-6,904)) for x in range(-20,W,92)];b.frei(S);b.lasur(S,('#A78D74','#947A63','#B79F86'),.95,fleck=.3,wolke=60,rand=.3);b.feder([zu(s) for s in S],2.2,'#4A3A30',.82)
    for y,h in((826,9),(880,13)): q=[A((-20,y),(W+20,y),(W+20,y+h),(-20,y+h))];b.frei(q);b.lasur(q,('#B9BEC0','#A4AAB0'),.95,rand=.1,zitter=.8);b.feder([A((-20,y),(W+20,y)),A((-20,y+h),(W+20,y+h))],2.5,'#3A3A40',.86)
    b.feder([bogen([(x,y),(x+7,y-4),(x+14,y+1)]) for x,y in((r.uniform(0,W),r.uniform(796,934)) for _ in range(230))],1.7,'#7A6A55',.65)
    # a sand road goes over it
    Z=[bogen([(3560,600,0),(3640,600,0),(3700,790),(3860,1170,0),(3300,1170,0),(3480,790)],zu=True)];M=b.maske(Z,2.)*(1-b.maske([A((-20,820),(W+20,820),(W+20,896),(-20,896))],0)*.0);b.im=b.im*(1-M[...,None])+hexf('#FBFAF3')*M[...,None];b.lasur(None,('#F0E2C0','#E6D4AA','#F7EED6'),.98,M=M,fleck=.2,wolke=180,rand=0,gr=.18);b.feder([bogen([(3560,600),(3480,790),(3300,1170)]),bogen([(3640,600),(3700,790),(3860,1170)])],2.1,'#8A7A52',.75,luecken=.06)
    for y,h in((826,9),(880,13)): q=[A((3400,y),(3780,y),(3780,y+h),(3400,y+h))];b.frei(q);b.lasur(q,('#B9BEC0','#A4AAB0'),.95,rand=.1,zitter=.8);b.feder([A((3380,y),(3800,y)),A((3380,y+h),(3800,y+h))],2.5,'#3A3A40',.86)
    gras(b,[(x,r.uniform(960,1130)) for x in range(120,W,330)],r);L=[]
    for i in range(130): x,y=r.uniform(0,W),r.choice((r.uniform(630,770),r.uniform(960,1140)));L+=[bogen([(x+j*7,y+abs(j)*1.5),(x+j*9+r.uniform(-2,3),y-r.uniform(8,17))]) for j in range(r.choice((2,2,3)))]
    b.feder(L,1.8,'#6E7F45',.75);return b.fertig(.024)
if __name__=='__main__':
    for n in sys.argv[1:]: t=time.time();im=globals()[n]();np.save(OUT+n+'.npy',im);cv2.imwrite(f'/tmp/{n}.jpg',cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)[...,::-1]);print(n,im.shape,round(time.time()-t,1),flush=True)
