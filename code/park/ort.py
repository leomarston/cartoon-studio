"""ort.py: a level crossing where nothing happens. Painted once, wide, on rough paper. python3 ort.py -> /tmp/ort.png and halt.npy"""
import sys,os,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from aquarell import *
def busch(b,P,F,F2=('#7FA24C','#5E8740'),st=1.,tinte='#5C6B45',w=2.0,a=.75,seed=1,sch=None,ns=6,s=(13,26),h=(7,15),ss=1.,frei=1,rund=.4):
    P=bogen(P,zu=True);Z=zacken(P,seed,s,h,rund);frei and b.frei([Z],0.);b.lasur([Z],F,st,fleck=.20,wolke=150,zitter=.8,blueten=1,rand=.16,gr=.10)
    if sch is not None: M=b.maske([Z],.8)*b.maske([bogen(sch,zu=True)],7,11);b.lasur(None,F2,.70,fleck=.38,wolke=80,rand=0,M=M,gr=.10)
    r=random.Random(seed);L=[np.vstack([Z,Z[:1]])];x0,y0=P.min(0);x1,y1=P.max(0);n=k=0
    while n<ns and k<900:
        k+=1;x,y=r.uniform(x0,x1),r.uniform(y0,y1)
        if cv2.pointPolygonTest(P.astype(np.float32),(x,y),True)>20*ss: L.append(laubstriche(x,y,r,ss,r.choice((1,2,2,3))));n+=1
    b.feder(L,w,tinte,a,luecken=.05,seed=seed)
def stamm(b,P,licht,seed=1,F=('#C2AA94','#A98F7B','#D2BFAA'),dunkel=('#9A7E6E','#836B5C'),w=2.8,tinte='#3B2D26',risse=()):
    Z=[bogen(P,zu=True)];b.frei(Z);b.lasur(Z,F,.95,fleck=.28,wolke=90,rand=.32,blueten=1,zitter=.8);M=b.maske(Z,.8)*b.maske([bogen(licht,zu=True)],5,8);b.lasur(None,dunkel,.72,M=M,rand=0,wolke=60,fleck=.4);b.feder([np.vstack([Z[0],Z[0][:1]])]+[bogen(r) for r in risse],w,tinte,.88,luecken=.03,seed=seed)
def himmel(b,S,seed=1,F=('#B5D5EA','#CDE3F1')):
    R=random.Random(seed)
    for x,y,w,h,st in S: b.lasur([bogen([(x+w*math.cos(a)*R.uniform(.6,1.25),y+h*math.sin(a)*R.uniform(.6,1.3)) for a in np.linspace(0,2*math.pi,10)[:-1]],zu=True)],F,st,fleck=.42,weich=30,wolke=190,gr=.09)
def halt(W=2500,H=1300,seed=3):
    """the hut on the right, the line going away on the left, and a lot of afternoon"""
    b=Blatt(W,H,seed);r=random.Random(9)
    himmel(b,((420,330,420,130,.55),(1080,240,330,90,.40),(1500,420,520,170,.62),(1250,470,260,60,.3),(200,560,300,60,.25)),5)
    # hills, a long way off
    b.lasur([bogen([(-20,640,0),(260,590),(520,628),(900,566),(1240,610),(1600,560),(2000,600),(2540,560,0),(2540,900,0),(-20,900,0)],zu=True)],('#C6D9C2','#B5CDBB','#D6E2C6'),.72,fleck=.18,wolke=300,zitter=2,rand=.12);b.feder([bogen([(-20,640),(260,590),(520,628),(900,566),(1240,610),(1600,560),(2000,600),(2540,560)])],1.6,'#8FA08C',.6,luecken=.05)
    for i,(x,w,h) in enumerate(((130,150,64),(330,90,40),(700,190,84),(980,120,52),(1270,150,70),(1500,90,44))):
        y=664-10*math.sin(i*2.);busch(b,[(x-w,y),(x-w*.95,y-h*.6),(x-w*.4,y-h*1.05),(x+w*.1,y-h*.86),(x+w*.55,y-h*1.15),(x+w*.98,y-h*.5),(x+w,y),(x,y+8)],('#D3E19A','#BDD381'),('#A6C36C','#93B263'),.95,'#8A9A6C',1.6,.72,11+i,[(x-w,y+10),(x-w*.5,y-h*.3),(x+w*.4,y-h*.36),(x+w,y-h*.1),(x+w,y+14)],4,(9,18),(4,10),.62)
    # the meadow
    b.frei([bogen([(-20,668,0),(500,650),(1000,664),(1500,652),(2540,676,0),(2540,1320,0),(-20,1320,0)],zu=True)],2.2)
    b.lasur([bogen([(-20,668,0),(500,650),(1000,664),(1500,652),(2540,676,0),(2540,1320,0),(-20,1320,0)],zu=True)],('#DBE596','#CADA79','#E6EBAB'),.92,fleck=.15,wolke=260,verlauf=(0,660,0,1300,.75,1.35),rand=.18,gr=.10)
    for P,st in(([(-40,806),(260,770),(560,784),(700,820),(420,850),(100,860),(-40,850)],.52),([(820,744),(1100,722),(1420,730),(1500,752),(1200,770),(900,770)],.42),([(1240,860),(1500,824),(1800,836),(1840,880),(1500,900)],.40)): M=b.maske([bogen(P,zu=True)],8,8);b.lasur(None,('#B7CB6E','#A5BC63'),st*1.35,fleck=.32,wolke=110,M=M,rand=0)
    b.feder([bogen([(-20,668),(500,650),(1000,664),(1500,652),(2540,676)]),bogen([(-20,760),(300,738),(620,748)]),bogen([(1180,790),(1500,760),(1800,772)])],2.,'#7E8852',.7,luecken=.08)
    # the line. it comes from over there
    vx,vy=640,664;k=lambda u,x:(vx+(x-vx)*u,vy+(1320-vy)*u);G=[(vx-6,vy),(vx+6,vy),(-120,1320),(-980,1320)]
    KI=[np.array([(vx-9,vy),(vx+9,vy),(250,1010),(-60,1320),(-1100,1320),(-420,1000)],float)];b.frei([np.array([(vx-9,vy),(vx+9,vy),(260,1320),(-1060,1320)],float)],2);b.lasur([np.array([(vx-9,vy),(vx+9,vy),(260,1320),(-1060,1320)],float)],('#DCCFB4','#CDBD9F','#E6DCC6'),.95,fleck=.26,wolke=90,rand=.25,gr=.30)
    L=[];SCH=[]
    for i in range(15): u=((i+.6)/15.)**2.3;a,c_=k(u,-930),k(u,120);h=36*u+1.5;Z=np.array([(a[0],a[1]),(c_[0],c_[1]-3*u),(c_[0]+4*u,c_[1]+h),(a[0]-10*u,a[1]+h)]);SCH.append(Z);u>.02 and L.append(np.vstack([Z,Z[:1]]))
    b.frei(SCH);b.lasur(SCH,('#A78D74','#947A63','#B79F86'),.95,fleck=.3,wolke=60,rand=.3);b.feder(L,2.2,'#4A3A30',.8,luecken=.04)
    for x in(-700,-110):
        Q=np.array([k(.0,x),k(1.,x-26),k(1.,x+26),k(.0,x)]);Q[0]=(vx-1.5,vy);Q[3]=(vx+1.5,vy);b.frei([Q]);b.lasur([Q],('#B9BEC0','#A4AAB0'),.9,fleck=.15,rand=.1);b.feder([bogen([k(0,x),k(1,x-26)]),bogen([k(0,x),k(1,x+26)])],2.4,'#3A3A40',.85)
    st=[];[st.append(bogen([(x,y),(x+r.uniform(5,11),y-r.uniform(3,7)),(x+r.uniform(12,18),y+1)])) for x,y in((r.uniform(-20,560),r.uniform(760,1290)) for _ in range(46)) if abs(x-(vx+(-405-vx)*(y-vy)/(1320-vy)))<560*(y-vy)/(1320-vy)];b.feder(st,1.7,'#7A6A55',.7)
    # sand in front of the hut
    P=[(420,1320,0),(560,1130),(760,1010),(1060,950),(1500,930),(2540,936,0),(2540,1320,0)];b.frei([bogen(P,zu=True)],2.4);b.lasur([bogen(P,zu=True)],('#F0E2C0','#E6D4AA','#F7EED6'),.95,fleck=.18,wolke=240,rand=.35,gr=.16);b.feder([bogen(P[:-1])],2.2,'#8A7A52',.75,luecken=.05);b.feder([bogen([(x,y),(x+w*.5,y-3),(x+w,y+2)]) for x,y,w in((820,1090,90),(1180,1140,130),(700,1200,70),(1500,1230,110),(1000,1010,70),(1340,1040,60))],1.8,'#A8925F',.6)
    # the hut
    X=1690;b.frei([np.array([(X,150),(2540,120),(2540,960),(X,952)],float)],1);b.lasur([np.array([(X,150),(2540,120),(2540,960),(X,952)],float)],('#D9B796','#CCA684','#E4C9AC'),.92,fleck=.16,wolke=200,rand=.3,zitter=1.2,gr=.16)
    for i in range(9): y=232+i*84;b.lasur([np.array([(X,y+48),(2540,y+44),(2540,y+82),(X,y+82)],float)],('#CBA684','#D6B594'),.26,fleck=.35,wolke=150,rand=0,weich=4)
    L=[bogen([(X,y),(X+400,y-3),(2540,y-4)]) for y in range(232,950,84)]+[np.array([(X,160),(X+2,952)],float),np.array([(X+34,176),(X+36,952)],float)];b.feder(L,2.3,'#5B3F2E',.8,luecken=.04)
    b.lasur([np.array([(X,160),(X+35,160),(X+36,952),(X,952)],float)],('#C09A7A',),.6,rand=.1);[b.feder([bogen([(x,y),(x+w*.4,y+3),(x+w,y-1)])],1.6,'#7A583F',.7) for x,y,w in((1790,290,70),(2060,470,90),(1830,720,60),(2300,300,60),(2210,800,90),(1980,880,60))]
    # a shadow comes from the roof
    M=b.maske([bogen([(X-10,120,0),(2540,100,0),(2540,262),(2300,276),(2050,262),(1850,280),(X-10,268,0)],zu=True)],4,2.5);b.lasur(None,('#A595A6','#988CA0'),.8,M=M,rand=0,fleck=.2)
    D=np.array([(1610,176),(2540,130),(2540,60),(1660,70)],float);b.frei([D]);b.lasur([D],('#8C8F93','#7B7F86','#A1A3A3'),1.05,fleck=.25,wolke=110,rand=.35);b.feder([np.vstack([D,D[:1]]),bogen([(1630,140),(2540,102)])]+[bogen([(x,72-(x-1660)*.012),(x-26,176-(x-1610)*.048)]) for x in range(1740,2540,92)],2.7,'#33343A',.88)
    b.lasur([np.array([(1610,176),(2540,130),(2540,146),(1614,194)],float)],('#5E6067',),.9,rand=.1);b.feder([np.array([(1610,194),(2540,147)],float)],2.4,'#33343A',.85)
    # window, with somebody's plant
    F=np.array([(1850,372),(2090,366),(2092,610),(1852,612)],float);b.frei([F]);b.lasur([F],('#E3D3B2','#D5C29C'),.9,rand=.3);g=np.array([(1870,392),(2072,387),(2074,592),(1872,594)],float);b.frei([g]);b.lasur([g],('#A9C6C6','#8FB2B8','#C7DAD4'),.95,fleck=.35,wolke=80,rand=.25);b.lasur([np.array([(1872,594),(1872,500),(1960,390),(2010,389),(1880,594)],float)],('#E6F0EA',),.0,rand=0);b.feder([np.vstack([F,F[:1]]),np.vstack([g,g[:1]]),np.array([(1970,390),(1973,593)],float),np.array([(1872,490),(2073,486)],float),np.array([(1838,614),(2106,610)],float),np.array([(1838,632),(2106,628)],float),np.array([(1838,614),(1838,632)],float),np.array([(2106,610),(2106,628)],float)],2.6,'#4B3829',.88)
    T=bogen([(1890,592,0),(1884,548,0),(1938,548,0),(1932,592,0)],zu=True);b.frei([T]);b.lasur([T],('#C97F5C','#B56E4E'),.95,rand=.3);BL=[bogen([(1910,548,0),(1910+dx*.4,548-h*.7),(1910+dx,548-h,0),(1910+dx*.75,548-h*.4)],zu=True) for dx,h in((-44,46),(-22,74),(6,84),(34,64),(50,34))];b.frei(BL);b.lasur(BL,('#8DB05C','#6E9648'),1.,rand=.3);b.feder([np.vstack([T,T[:1]])]+[np.vstack([z,z[:1]]) for z in BL],2.2,'#33402A',.85)
    # a door
    F=np.array([(2230,350),(2470,344),(2474,950),(2232,950)],float);b.frei([F]);b.lasur([F],('#7F9C94','#6D8B85','#93AEA2'),1.,fleck=.2,rand=.35);b.feder([np.vstack([F,F[:1]]),bogen([(2262,390,0),(2440,386,0),(2442,600,0),(2263,602,0)],zu=True),bogen([(2264,650,0),(2443,648,0),(2445,900,0),(2265,902,0)],zu=True)],2.7,'#2C3B3A',.88);b.lasur([np.array([(2230,350),(2262,350),(2264,950),(2232,950)],float)],('#56736F',),.5,rand=0)
    # the tree. there's always a tree
    stamm(b,[(900,1010,0),(944,960),(962,850),(948,720),(900,560,0),(946,540,0),(994,650),(1016,560,0),(1060,556,0),(1052,680),(1120,600),(1200,530,0),(1244,540,0),(1160,650),(1080,770),(1072,880),(1100,960),(1180,1008,0),(1090,994),(1040,1022),(990,988)],[(880,1020),(944,960),(962,850),(948,720),(890,540),(970,560),(1004,700),(1010,860),(1000,1020)],4,risse=([(1010,930),(1022,850),(1016,790)],[(1046,900),(1052,820)],[(970,690),(962,650)],[(1120,660),(1160,604)],[(990,980),(984,940)]))
    M=b.maske([bogen([(700,1040),(900,1000),(1180,1000),(1420,1030),(1300,1060),(960,1070)],zu=True)],6,7);b.lasur(None,('#B9A57A','#A9956E'),.8,M=M,rand=0,fleck=.3)
    KR=[(716,566),(640,536),(600,456),(636,376),(612,286),(676,206),(772,196),(826,116),(940,72),(1050,96),(1130,50),(1250,72),(1326,150),(1420,186),(1462,282),(1436,366),(1476,456),(1424,546),(1330,560),(1270,612),(1180,572),(1108,606),(1040,566),(960,612),(880,574),(800,622)]
    busch(b,KR,('#BCD873','#A6C95F','#D3E38F'),('#7FAB52','#66994E'),1.,'#2B3A1E',2.8,.88,21,[(600,560),(640,470),(760,520),(850,450),(980,500),(1100,440),(1230,480),(1330,400),(1500,400),(1460,600),(1280,660),(1100,640),(860,660),(700,630)],16,(18,38),(10,25),1.45,1,.34)
    for P_ in([(760,330),(800,300),(850,310),(880,350),(930,340),(960,372)],[(1090,250),(1140,222),(1190,236),(1220,280),(1276,276),(1300,316)],[(940,196),(990,176),(1030,196),(1040,230)],[(1270,420),(1310,398),(1360,410),(1376,446)],[(700,470),(740,446),(790,456),(810,490)]): b.feder([zacken(bogen(P_)[::-1],7,(16,32),(9,20),.4,zu=False)],2.4,'#33442A',.75,luecken=.10)
    M=b.maske([bogen([(800,1112),(900,1092),(1300,1086),(1640,1092),(1740,1116),(1600,1146),(1200,1152),(880,1142)],zu=True)],5,5);b.lasur(None,('#B7A483','#A6947A'),.95,M=M,rand=0,fleck=.25)
    # grass, here and there
    L=[]
    for i in range(44):
        x,y=r.uniform(20,1660),r.uniform(700,960)
        if x<900-(y-700)*1.2 or y>930: continue
        L+=[bogen([(x+j*7,y+abs(j)*1.5),(x+j*9+r.uniform(-2,3),y-r.uniform(8,17))]) for j in range(r.choice((2,2,3)))]
    b.feder(L,1.8,'#6E7F45',.75)
    for x,y in((450,1190),(560,1080),(1560,960),(1650,968)): Z=[bogen([(x+j*9,y+4,0),(x+j*13-4,y-r.uniform(18,34)),(x+j*17+r.uniform(-6,8),y-r.uniform(30,54),0),(x+j*11+8,y-12),(x+j*9+9,y+4,0)],zu=True) for j in range(-3,4)];b.frei(Z,0,(),.8);b.lasur(Z,('#A6C35C','#8BAE4C'),1.,rand=.3);b.feder([np.vstack([z,z[:1]]) for z in Z],2.,'#46562E',.82)
    return b.fertig(.024)
if __name__=='__main__': t=time.time();im=halt();np.save('/home/claude/test/halt.npy',im);cv2.imwrite('/tmp/ort.png',im[...,::-1]);print(im.shape,round(time.time()-t,1))
