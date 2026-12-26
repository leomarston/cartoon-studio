"""ort2.py: the places for "One sugar". python3 ort2.py hinten|loch|bau|saal|glut ... -> /home/claude/test/<name>.npy and /tmp/<name>.png"""
from ort import *
sin,cos,pi=math.sin,math.cos,math.pi;OUT='/home/claude/test/'
A=lambda *P:np.array(P,float)
def zu(P): return np.vstack([P,P[:1]])
def band(P,r,n=12):
    """a passage: the outline of a line that's r thick. r: one number or several"""
    Q=bogen(P,n);d=np.gradient(Q,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6;N=np.stack([-d[:,1],d[:,0]],1);R=np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(r)),r)[:,None] if isinstance(r,(list,tuple)) else r;return np.vstack([Q+N*R,(Q-N*R)[::-1]])
def ei(x,y,a,b,seed=1,u=.08,n=11): R=random.Random(seed);return bogen([(x+a*cos(k*2*pi/n)*R.uniform(1-u,1+u),y+b*sin(k*2*pi/n)*R.uniform(1-u,1+u)) for k in range(n)],zu=True)
def hinten(W=4600,H=1080,seed=5):
    """behind the hut: bins, a washing line, a fence that somebody meant to finish, and a tree stump with a hole in front of it"""
    b=Blatt(W,H,seed);r=random.Random(4);himmel(b,((1250,190,420,120,.55),(1900,120,380,90,.42),(2500,240,460,140,.6),(3300,170,330,110,.4),(3950,230,420,130,.58),(1500,330,260,60,.3),(3000,350,300,60,.3)),7)
    Hg=[(-20,470,0),(500,430),(1000,476),(1500,410),(2100,462),(2700,404),(3300,470),(3900,420),(4620,456,0)];b.lasur([bogen(Hg+[(4620,700,0),(-20,700,0)],zu=True)],('#C6D9C2','#B5CDBB','#D6E2C6'),.72,fleck=.18,wolke=300,zitter=2,rand=.12);b.feder([bogen(Hg)],1.6,'#8FA08C',.6,luecken=.05)
    for i,(x,w,h) in enumerate(((1000,170,90),(1240,110,52),(1600,210,120),(1930,130,64),(2320,170,84),(2700,240,130),(3080,140,70),(3420,200,96),(3800,130,60),(4200,230,124),(4520,150,80))): y=560-9*sin(i*2.3);busch(b,[(x-w,y),(x-w*.95,y-h*.6),(x-w*.4,y-h*1.05),(x+w*.1,y-h*.86),(x+w*.55,y-h*1.15),(x+w*.98,y-h*.5),(x+w,y),(x,y+8)],('#D3E19A','#BDD381'),('#A6C36C','#93B263'),.95,'#8A9A6C',1.6,.72,31+i,[(x-w,y+10),(x-w*.5,y-h*.3),(x+w*.4,y-h*.36),(x+w,y-h*.1),(x+w,y+14)],4,(9,18),(4,10),.62)
    G=[(-20,566,0),(700,552),(1500,568),(2300,550),(3100,566),(3900,552),(4620,564,0)];P=[bogen(G+[(4620,1100,0),(-20,1100,0)],zu=True)];b.frei(P,2.);b.lasur(P,('#DBE596','#CADA79','#E6EBAB'),.95,fleck=.15,wolke=260,verlauf=(0,560,0,1080,.72,1.3),rand=.18,gr=.10);b.feder([bogen(G)],2.,'#7E8852',.7,luecken=.08)
    for x,y,w in((1150,650,230),(1900,690,300),(2900,900,260),(3350,660,280),(3700,1000,300),(2250,1010,340),(1500,1030,260),(4350,700,240)): M=b.maske([ei(x,y,w,30,int(x))],8,8);b.lasur(None,('#B7CB6E','#A5BC63'),.55,fleck=.32,wolke=110,M=M,rand=0)
    # a path. it's there because everybody walks here
    o=[(-20,836,0),(600,824),(1300,842),(2000,826),(2700,846),(3400,830),(3900,842),(4300,870),(4380,930)];u=[(4250,972),(3800,986),(3000,970),(2200,992),(1400,972),(600,990),(-20,976,0)];P=[bogen(o+u,zu=True)];b.frei(P,2.6);b.lasur(P,('#F0E2C0','#E6D4AA','#F7EED6'),.98,fleck=.2,wolke=230,rand=.35,gr=.18);b.feder([bogen(o),bogen(u)],2.1,'#8A7A52',.72,luecken=.07);b.feder([bogen([(x,y),(x+w*.5,y-3),(x+w,y+2)]) for x,y,w in((r.uniform(0,4200),r.uniform(862,960),r.uniform(40,120)) for _ in range(40))],1.7,'#A8925F',.6)
    # the back of the hut
    X=860;P=[A((-20,40),(X,60),(X,800),(-20,806))];b.frei(P,1);b.lasur(P,('#D9B796','#CCA684','#E4C9AC'),.92,fleck=.16,wolke=200,rand=.3,zitter=1.2,gr=.16)
    b.feder([bogen([(-20,y),(400,y-3),(X,y-2)]) for y in range(128,800,84)]+[A((X,60),(X-2,802)),A((X-34,60),(X-36,802))],2.3,'#5B3F2E',.8,luecken=.04);b.lasur([A((X-35,60),(X,60),(X,802),(X-36,802))],('#C09A7A',),.6,rand=.1);[b.feder([bogen([(x,y),(x+w*.4,y+3),(x+w,y-1)])],1.6,'#7A583F',.7) for x,y,w in((60,250,80),(300,420,70),(520,170,60),(640,620,90),(200,700,60))]
    M=b.maske([bogen([(-20,40,0),(X+4,50,0),(X+2,150),(600,164),(300,150),(-20,166,0)],zu=True)],4,2.5);b.lasur(None,('#A595A6','#988CA0'),.8,M=M,rand=0,fleck=.2);D=[A((-20,-20),(X+50,-20),(X+76,66),(-20,76))];b.frei(D);b.lasur(D,('#8C8F93','#7B7F86','#A1A3A3'),1.05,fleck=.25,wolke=110,rand=.35);b.feder([A((-20,76),(X+76,66)),A((-20,92),(X+72,82)),A((X+76,66),(X+72,82))]+[A((x,-20),(x+22,74)) for x in range(20,900,92)],2.6,'#33343A',.88)
    F=A((330,300),(560,296),(562,500),(332,504));b.frei([F]);b.lasur([F],('#E3D3B2','#D5C29C'),.9,rand=.3);g=A((350,320),(542,316),(544,482),(352,486));b.frei([g]);b.lasur([g],('#A9C6C6','#8FB2B8','#C7DAD4'),.95,fleck=.35,wolke=80,rand=.25);b.feder([zu(F),zu(g),A((446,318),(448,484)),A((318,506),(576,502)),A((318,522),(576,518)),A((318,506),(318,522)),A((576,502),(576,518))],2.5,'#4B3829',.88)
    P=[band([(700,-20),(702,300),(700,700),(720,790)],13)];b.frei(P);b.lasur(P,('#9FA7A6','#8B9494'),1.,rand=.3);b.feder([zu(P[0])]+[A((684,y),(718,y-1)) for y in(180,190,470,480)],2.2,'#3A3F42',.85);M=b.maske([ei(430,826,460,24,3)],5,6);b.lasur(None,('#B7A483','#A6947A'),.8,M=M,rand=0,fleck=.25)
    # washing line: two poles
    for x,h in((1010,300),(1740,316)): P=[band([(x,h),(x+3,600),(x-2,816)],11)];b.frei(P);b.lasur(P,('#BFA384','#A88C70'),1.,rand=.3,fleck=.3);q=[band([(x-46,h+34),(x+48,h+30)],8)];b.frei(q);b.lasur(q,('#BFA384','#A88C70'),1.,rand=.3);b.feder([zu(P[0]),zu(q[0])],2.3,'#4A382C',.85)
    # the fence. two boards short
    BR=[];x=1960
    while x<3080:
        w=r.uniform(48,60)
        if not(2330<x<2400 or 2760<x<2790): h=r.uniform(540,580);k=r.uniform(-5,5);BR.append(bogen([(x,800,0),(x+k,h+16,0),(x+w*.5+k,h-r.uniform(4,20),0),(x+w+k,h+14,0),(x+w,802,0)],zu=True))
        x+=w+r.uniform(3,8)
    for y in(626,742): q=[band([(1950,y),(2500,y+5),(3090,y-2)],10)];b.frei(q);b.lasur(q,('#B39A80','#A1876E'),1.,rand=.3);b.feder([zu(q[0])],2.1,'#4A382C',.8)
    b.frei(BR,.6);b.lasur(BR,('#D2BDA2','#BFA68A','#DECDB6'),.98,fleck=.3,wolke=90,rand=.3,zitter=.8);b.feder([zu(z) for z in BR]+[bogen([(z[:,0].mean()+r.uniform(-14,14),r.uniform(610,680)),(z[:,0].mean()+r.uniform(-14,14),r.uniform(700,780))]) for z in BR if r.random()<.6],2.3,'#4A382C',.85,luecken=.03);M=b.maske([ei(2520,806,580,16,6)],5,6);b.lasur(None,('#A5B469','#93A65C'),.8,M=M,rand=0)
    # a tree on the way, its top isn't in the picture
    stamm(b,[(3300,838,0),(3350,790),(3368,600),(3350,300),(3330,-20,0),(3500,-20,0),(3496,300),(3500,600),(3530,780),(3600,836,0),(3520,826),(3450,850),(3390,826)],[(3270,850),(3350,790),(3368,600),(3340,-30),(3400,-30),(3430,400),(3440,860)],8,risse=([(3460,760),(3470,660),(3462,560)],[(3420,480),(3428,380)],[(3480,240),(3474,160)],[(3400,700),(3396,640)]))
    busch(b,[(2950,-60),(2900,60),(2960,150),(3080,170),(3180,236),(3320,220),(3440,262),(3580,226),(3720,250),(3830,170),(3960,160),(4010,50),(3960,-60)],('#BCD873','#A6C95F','#D3E38F'),('#7FAB52','#66994E'),1.,'#2B3A1E',2.8,.88,51,[(2900,60),(3050,90),(3250,130),(3450,150),(3650,120),(3850,60),(4020,40),(3980,220),(3500,300),(3000,220)],9,(18,38),(10,25),1.45,1,.34)
    M=b.maske([ei(3440,846,250,22,9)],6,6);b.lasur(None,('#B9A57A','#A9956E'),.8,M=M,rand=0,fleck=.3)
    # the stump
    stamm(b,[(3890,836,0),(3960,800),(3990,700),(3984,566,0),(4080,540),(4210,552),(4262,574,0),(4256,700),(4290,800),(4370,840,0),(4280,832),(4200,850),(4110,834),(4000,850)],[(3880,850),(3960,800),(3990,700),(3980,540),(4060,540),(4090,700),(4100,860)],12,risse=([(4180,790),(4190,690)],[(4130,720),(4126,640)],[(4040,760),(4044,690)],[(4220,660),(4216,610)]));t=ei(4124,566,140,30,4,.05);b.frei([t]);b.lasur([t],('#E9D3AE','#DCC096'),1.,rand=.5);b.feder([zu(t),zu(ei(4120,566,92,19,5,.06)),zu(ei(4124,566,48,9,6,.08))],2.3,'#4B3829',.85)
    for x,y,k in((4300,770,1.),(4334,800,.7)): q=bogen([(x-20*k,y+10*k,0),(x-6*k,y-24*k),(x+26*k,y-22*k),(x+38*k,y+12*k,0)],zu=True);st_=band([(x+8*k,y+8*k),(x+10*k,y+44*k)],8*k);b.frei([st_,q]);b.lasur([st_],('#EFE3CC',),1.,rand=.3);b.lasur([q],('#C97F6C','#B56A58'),1.,rand=.3);b.feder([zu(st_),zu(q)],2.1,'#4B2F2A',.85)
    # and the hole
    P=ei(4090,912,196,50,3,.05);b.frei([P],.5);b.lasur([P],('#C9AC82','#B39468'),1.,rand=.4,fleck=.3);q=ei(4090,916,150,31,7,.03);b.lasur([q],('#6A4F45','#553E3C'),1.35,rand=.2,fleck=.25);b.feder([zu(P),zu(q)],2.4,'#4B3829',.85)
    L=[]
    for i in range(110):
        x,y=r.uniform(880,4600),r.choice((r.uniform(590,800),r.uniform(1000,1070)));L+=[bogen([(x+j*7,y+abs(j)*1.5),(x+j*9+r.uniform(-2,3),y-r.uniform(8,17))]) for j in range(r.choice((2,2,3)))]
    b.feder(L,1.8,'#6E7F45',.75)
    for x,y in((930,1010),(1840,822),(2380,812),(3140,824),(3700,836),(2700,1040),(4450,900),(1300,1060)): Z=[bogen([(x+j*9,y+4,0),(x+j*13-4,y-r.uniform(18,34)),(x+j*17+r.uniform(-6,8),y-r.uniform(30,54),0),(x+j*11+8,y-12),(x+j*9+9,y+4,0)],zu=True) for j in range(-3,4)];b.frei(Z,0,(),.8);b.lasur(Z,('#A6C35C','#8BAE4C'),1.,rand=.3);b.feder([zu(z) for z in Z],2.,'#46562E',.82)
    return b.fertig(.024)
def loch(W=2100,H=1200,seed=8):
    """out of the hole, looking up. two sheets: the sky, and the earth that's in front of whoever looks in"""
    a=Blatt(W,H,seed);himmel(a,((700,300,420,170,.6),(1450,430,380,160,.55),(1080,700,300,90,.3)),3);busch(a,[(1300,-60),(1250,90),(1350,190),(1500,210),(1640,300),(1800,260),(2160,320),(2160,-60)],('#BCD873','#A6C95F','#D3E38F'),('#7FAB52','#66994E'),1.,'#2B3A1E',2.8,.88,5,[(1300,20),(1500,120),(1700,190),(2100,200),(2160,400),(1300,260)],5,(18,38),(10,25),1.45,1,.34)
    b=Blatt(W,H,seed+1);r=random.Random(6);O=zacken(ei(1060,500,640,400,5,.05,13),4,(40,90),(4,14),.8);Q=[A((-20,-20),(W+20,-20),(W+20,H+20),(-20,H+20))]
    b.lasur(Q,('#B08868','#9C7560','#C09C7A'),1.,fleck=.24,wolke=210,rand=0,gr=.13);X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));d=np.sqrt(((X-1060)/640)**2+((Y-500)/400)**2);M=np.clip((d-1.05)/.75,0,1)**.9;b.lasur(None,('#8F6E74','#7F6070'),.95,M=M,rand=0,fleck=.24,wolke=150,gr=.10)
    M=np.clip(1-(d-1.)/.16,0,1);b.heben(None,.35,M=M);S=[ei(x,y,w,h,int(x+y),.14,9) for x,y,w,h in((220,300,70,50),(330,900,110,66),(1800,250,90,60),(1880,860,70,54),(150,640,46,34),(1500,1050,120,60),(820,1080,70,42),(1960,560,50,40))];b.frei(S);b.lasur(S,('#B9B0AC','#9F9799','#CBC3BB'),1.,rand=.4,fleck=.3,wolke=60);b.feder([zu(s) for s in S]+[bogen([(s[:,0].mean()-10,s[:,1].min()+14),(s[:,0].mean()+12,s[:,1].min()+22)]) for s in S],2.6,'#3B2A2A',.88)
    WZ=[band(p,w) for p,w in(([(560,120),(470,210),(430,330),(330,420),(300,540)],[17,13,9,3]),([(1580,200),(1690,330),(1700,470),(1800,560)],[16,11,8,2]),([(600,840),(560,960),(620,1060),(560,1160)],[13,10,7,2]),([(1300,890),(1330,990),(1280,1090)],[11,7,2]),([(430,330),(370,330),(320,290)],[8,6,2]))];b.frei(WZ);b.lasur(WZ,('#CDB08C','#B8966F'),1.,rand=.35);b.feder([zu(z) for z in WZ],2.5,'#3B2A22',.88);b.feder([bogen([(x,y),(x+r.uniform(14,30),y-r.uniform(-8,10)),(x+r.uniform(36,60),y+4)]) for x,y in((r.uniform(0,W),r.uniform(0,H)) for _ in range(60)) if ((x-1060)/640)**2+((y-500)/400)**2>1.4],1.8,'#5E4038',.6)
    GR=[]
    for i in range(70):
        t=2*pi*(i+r.uniform(-.4,.4))/70.;q=.5+.5*sin(t*3.+1.)
        if r.random()>.35+.65*q: continue
        x,y=1060+655*cos(t),500+408*sin(t);n=r.uniform(46,112)*(.6+.5*q);dx,dy=-cos(t)*.8,-sin(t)*.8-.12;m_=math.hypot(dx,dy);dx/=m_;dy/=m_;k=r.uniform(-.5,.5);R_=lambda u,v:(x+dx*u-dy*v,y+dy*u+dx*v);GR.append(bogen([(*R_(-10,-10),0),R_(n*.5,-5+k*n*.12),(*R_(n,k*n*.5),0),R_(n*.45,8+k*n*.2),(*R_(-10,10),0)],zu=True))
    m0=b.maske([O],0.);al=1-m0;g=np.zeros((H,W),np.float32)
    mg=b.maske(GR,0.);al=np.maximum(al,mg);b.im=b.im*(1-mg[...,None])+hexf('#FBFAF3')*mg[...,None];b.lasur(None,('#A6C35C','#86AA4A','#BFD673'),1.,M=mg,rand=0,fleck=.25);b.feder([zu(z) for z in GR],2.3,'#3C4C28',.86);b.feder([zu(O)],3.2,'#3B2A22',.9);x=b.fertig(.024);n=np.zeros((H,W),np.uint8);[cv2.polylines(n,[np.round(zu(z)).astype(np.int32)],False,255,3,cv2.LINE_AA) for z in GR+[O]];al=np.maximum(al,n/255.);np.save(OUT+'loch_v.npy',np.dstack([x,(al*255).astype(np.uint8)]));return a.fertig(.024)
WEG=[(1050,60),(1050,420),(780,700),(720,1020),(1080,1270),(1440,1500),(1400,1840),(1000,2060),(620,2350),(700,2740),(1130,2960),(1390,3260),(1250,3640),(1050,3930),(1050,4320)]
RAUM=((1590,960,310,178),(330,1640,270,186),(1640,2480,290,190))
def bau(W=2100,H=4200,seed=11):
    """what's under the meadow. one passage down, a few rooms"""
    b=Blatt(W,H,seed);r=random.Random(12);E=[(-20,250,0),(500,232),(1000,246),(1500,230),(2120,250,0)];himmel(b,((500,90,340,90,.5),(1500,110,380,90,.55)),3);P=[bogen(E+[(2120,H+20,0),(-20,H+20,0)],zu=True)];b.lasur(P,('#D2AE86','#C49B74','#DCBE98'),.95,fleck=.18,wolke=240,rand=.2,gr=.12)
    S1=[bogen([(-20,1300,0),(500,1240),(1000,1330),(1600,1250),(2120,1310,0),(2120,H+20,0),(-20,H+20,0)],zu=True)];b.lasur(S1,('#D6AFA2','#CBA094'),.70,fleck=.2,wolke=260,rand=.3,gr=.10);S2=[bogen([(-20,2760,0),(600,2690),(1200,2790),(1700,2700),(2120,2760,0),(2120,H+20,0),(-20,H+20,0)],zu=True)];b.lasur(S2,('#C0AEBE','#B2A0B4'),.85,fleck=.2,wolke=260,rand=.3,gr=.10);b.feder([S1[0][:len(S1[0])*2//5],S2[0][:len(S2[0])*2//5]],2.0,'#6A4A44',.6,luecken=.1)
    T=[band(WEG,128,16)]+[band(p,64) for p in([(790,1090),(1040,960),(1310,980)],[(1300,1960),(900,1800),(560,1690)],[(720,2300),(1050,2420),(1400,2490)])]+[ei(x,y,w,h,i+3,.05,12) for i,(x,y,w,h) in enumerate(RAUM)];M=b.maske(T,2.);M[:262]=0;m3=M[...,None];b.im=b.im*(1-m3)+hexf('#FBFAF3')*m3;b.lasur(None,('#EBD3AB','#DFC296','#F3E3C6'),.95,M=M,rand=.0,fleck=.22,wolke=150)
    innen=cv2.distanceTransform((M>.5).astype(np.uint8),cv2.DIST_L2,5);sh=np.roll(M,(34,20),(0,1));K=np.clip(M-cv2.GaussianBlur(sh,(0,0),7),0,1);b.lasur(None,('#A98879','#987768'),.85,M=K,rand=0,fleck=.3);co,_=cv2.findContours((M>.5).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);b.feder([zu(cv2.GaussianBlur(c[:,0].astype(np.float32),(1,9),0)[::3]) for c in co if len(c)>90],3.,'#3B2A22',.9,luecken=.02);frei_=lambda x,y,d=60:0<=int(y)<H and 0<=int(x)<W and M[int(y),int(x)]<.1 and cv2.distanceTransform((M[max(0,int(y)-150):int(y)+150,max(0,int(x)-150):int(x)+150]<.5).astype(np.uint8),cv2.DIST_L2,3)[min(150,int(y)),min(150,int(x))]>d
    S=[]
    for i in range(400):
        x,y=r.uniform(20,W-20),r.uniform(340,H-40);w=r.uniform(22,82)
        if len(S)<54 and frei_(x,y,w+16) and all(math.hypot(x-s[0],y-s[1])>s[2]+w+20 for s in S): S.append((x,y,w))
    Z=[ei(x,y,w,w*r.uniform(.55,.8),i,.15,9) for i,(x,y,w) in enumerate(S)];b.frei(Z,.5);b.lasur(Z,('#C4BAB4','#A9A0A2','#D6CEC5'),1.,rand=.4,fleck=.3,wolke=60);b.feder([zu(z) for z in Z]+[bogen([(x-w*.4,y-w*.2),(x-w*.1,y-w*.32),(x+w*.2,y-w*.26)]) for x,y,w in S],2.4,'#3B2A2A',.86)
    WZ=[band(p,w) for p,w in(([(260,236),(300,400),(240,560),(310,740),(270,900)],[24,17,12,3]),([(1700,236),(1660,380),(1740,520),(1700,660)],[22,14,9,2]),([(300,400),(420,500),(440,620)],[12,8,2]),([(1660,380),(1540,470),(1500,590)],[11,7,2]),([(1300,240),(1330,350),(1290,440)],[13,8,2]))];b.frei(WZ);b.lasur(WZ,('#D9BD97','#C5A47A'),1.,rand=.35);b.feder([zu(z) for z in WZ],2.5,'#3B2A22',.88)
    L=[]
    for i in range(420):
        x,y=r.uniform(0,W),r.uniform(300,H)
        if frei_(x,y,20): L.append(bogen([(x,y),(x+r.uniform(8,20),y-r.uniform(-6,8)),(x+r.uniform(22,40),y+3)]))
    b.feder(L,1.7,'#6A4A40',.55)
    G=zacken(np.array([(x,250-14*sin(x*.006)) for x in np.linspace(-20,2120,120)]),3,(14,30),(12,32),.1,zu=False);g=np.vstack([G,A((2120,292),(1500,276),(900,290),(300,276),(-20,290))]);b.frei([g]);b.lasur([g],('#A6C35C','#86AA4A','#BFD673'),1.,rand=.2);b.feder([G,g[len(G):]],2.4,'#3C4C28',.85);r2=random.Random(2);k=[bogen([(918,200,0),(1182,200,0),(1176,262),(1184,300,0),(916,300,0),(924,262)],zu=True)];b.frei(k);himmel(b,(),3);q=[A((916,256),(1184,256),(1184,303),(916,303))];b.lasur(q,('#EBD3AB','#DFC296','#F3E3C6'),.95,rand=0,fleck=.2);b.feder([bogen([(918,218),(914,262),(922,310)]),bogen([(1182,218),(1187,262),(1178,310)])],3.,'#3B2A22',.9);return b.fertig(.024)
def haufen(P,r,S=(44,74)):
    """a heap of sugar: cubes put down one after the other, the ones at the back first. P(x): how high it is there"""
    C=[]
    x0,x1=P[0][0],P[-1][0];f=lambda x:np.interp(x,[p[0] for p in P],[p[1] for p in P]);y=min(p[1] for p in P);unten=max(p[1] for p in P)
    while y<unten+20:
        for x in np.arange(x0,x1,52.):
            X=x+r.uniform(-26,26)
            if f(X)<y+10: C.append((X,y+r.uniform(-12,12),r.uniform(*S)*(.82+.3*(y-f(X)+60>0)*r.random()),r.uniform(-.5,.5)))
        y+=30
    return sorted(C,key=lambda q:q[1])
def wuerfel3(x,y,s,a):
    """three sides of a cube that lies how it fell"""
    c,d=cos(a),sin(a);R=lambda u,v:(x+(u*c-v*d)*s,y+(u*d+v*c)*s);o,l,re,m,ul,ur,un=R(0,-.62),R(-.52,-.36),R(.52,-.36),R(0,-.10),R(-.50,.22),R(.50,.22),R(0,.50);return A(l,o,re,m),A(l,m,un,ul),A(m,re,ur,un)
def saal(W=3000,H=1500,seed=14):
    """where all the sugar is. balconies on the left, the heap on the right"""
    b=Blatt(W,H,seed);r=random.Random(15);Q=[A((-20,-20),(W+20,-20),(W+20,H+20),(-20,H+20))];b.lasur(Q,('#DDC0A2','#CFAC8E','#E6CEB2'),.95,fleck=.17,wolke=280,rand=0,gr=.12,verlauf=(0,0,0,1200,1.2,.85));X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));M=np.clip(1-Y/420+.25*fbm(H,W,240,5,3),0,1);b.lasur(None,('#A98DA0','#9A7F94'),.8,M=M,rand=0,fleck=.22,gr=.10)
    for x in(-60,900,1500,2960): M=b.maske([bogen([(x-90,-40,0),(x-60,300),(x-80,700),(x-110,1180,0),(x+110,1180,0),(x+70,700),(x+60,300),(x+100,-40,0)],zu=True)],8,16);b.lasur(None,('#B99A96','#AB8C8C'),.42,M=M,rand=0,fleck=.25,gr=.08)
    # balconies
    BA=((230,500,120,96),(600,420,130,104),(330,820,126,98),(740,760,120,92),(1140,560,120,96),(1190,880,104,82));N=[bogen([(x-w*.84,y+h*.62,0),(x-w*.84,y-h*.5,0),(x-w*.66,y-h*1.02),(x-w*.2,y-h*1.3),(x+w*.25,y-h*1.29),(x+w*.7,y-h*.98),(x+w*.84,y-h*.45,0),(x+w*.84,y+h*.62,0)],zu=True) for x,y,w,h in BA];b.lasur(N,('#A9868C','#99767F'),1.0,rand=.3,fleck=.3,wolke=90);b.feder([zu(n) for n in N],2.7,'#3B2A2C',.88)
    for x,y,w,h in BA: q=bogen([(x-w-14,y+h*.60,0),(x+w+14,y+h*.58,0),(x+w+10,y+h*.82,0),(x-w-12,y+h*.84,0)],zu=True);b.frei([q]);b.lasur([q],('#D9BD9A','#C6A682'),1.,rand=.4);b.feder([zu(q)],2.6,'#3B2A2C',.88)
    WZ=[band(p,w) for p,w in(([(420,-20),(450,120),(400,250),(440,340)],[26,17,10,3]),([(960,-20),(930,140),(1000,280),(960,420)],[30,20,12,3]),([(1420,-20),(1450,160),(1400,300)],[24,13,3]),([(2700,-20),(2660,150),(2730,300),(2690,430)],[30,20,11,3]),([(930,140),(850,230),(840,320)],[13,8,2]))];b.frei(WZ);b.lasur(WZ,('#D9BD97','#C5A47A'),1.,rand=.35);b.feder([zu(z) for z in WZ],2.6,'#3B2A22',.88)
    F=[(-20,1130,0),(500,1112),(1100,1130),(1700,1110),(3020,1130,0)];P=[bogen(F+[(3020,H+20,0),(-20,H+20,0)],zu=True)];b.frei(P,2);b.lasur(P,('#E9D3AE','#DBBF94','#F2E2C6'),.98,fleck=.2,wolke=240,rand=.35,gr=.18,verlauf=(0,1110,0,1500,.8,1.25));b.feder([bogen(F)],2.6,'#5E4636',.8,luecken=.04);b.feder([bogen([(x,y),(x+w*.5,y-3),(x+w,y+2)]) for x,y,w in((r.uniform(0,W),r.uniform(1160,1480),r.uniform(40,130)) for _ in range(40))],1.8,'#A07F5C',.6)
    # sugar
    H_=[(1380,1300),(1500,1190),(1640,1040),(1760,900),(1880,760),(1980,640),(2080,590),(2360,590),(2470,660),(2590,790),(2720,930),(2860,1070),(3040,1190)];C=haufen(H_,r);lab=np.zeros((H,W),np.uint8);lin=np.zeros((H,W),np.uint8);cv2.fillPoly(lab,[np.round(A(*H_,(3040,1330),(1380,1330))).astype(np.int32)],3)
    for x,y,s,a in C+[(1330,1322,60,.2),(1240,1290,54,-.3),(1420,1360,66,.1),(1560,1390,70,-.2),(1790,1384,64,.4),(2050,1396,72,-.1),(2300,1380,66,.3),(2560,1396,70,-.3),(2820,1390,70,.1)]:
        o,l,re=wuerfel3(x,y,s,a);[cv2.fillPoly(z,[np.round(p*16).astype(np.int32)],v,cv2.LINE_8,4) for p,v in((o,1),(l,2),(re,3)) for z in(lab,)];[cv2.fillPoly(lin,[np.round(p*16).astype(np.int32)],0,cv2.LINE_AA,4) for p in(o,l,re)];[cv2.polylines(lin,[np.round(p*16).astype(np.int32)],True,255,2,cv2.LINE_AA,4) for p in(o,l,re)]
    m=(lab>0).astype(np.float32);b.im=b.im*(1-m[...,None])+hexf('#FDFCF8')*m[...,None]
    for v,F_,st in((1,('#F6F0E4','#F1E9DA'),.8),(2,('#DCD6E2','#D2CCDB','#E6E0E6'),.9),(3,('#BDB4C8','#B0A7BE','#CBC2CF'),.95)): b.lasur(None,F_,st,M=cv2.GaussianBlur((lab==v).astype(np.float32),(0,0),.8),rand=0,fleck=.28,wolke=130)
    l_=(lin/255.*.80)[...,None]*np.clip(1-.16*b.korn,.5,1.)[...,None];b.im=b.im*(1-l_)+hexf('#4A3F55')*l_
    # lamps: a jar with something in it that glows
    for x,y in((160,200),(1060,240),(1660,300),(2560,220)):
        M=np.exp(-(((X-x)/190)**2+((Y-y-30)/190)**2)*1.4);b.heben(None,.55,M=M);b.lasur(None,('#F3D68A',),.55,M=M,rand=0,fleck=.2);k=[bogen([(x-30,y,0),(x-36,y+20),(x-34,y+76),(x,y+84),(x+34,y+76),(x+36,y+20),(x+30,y,0)],zu=True)];b.frei(k);b.lasur(k,('#F6DE93','#F0CB6A'),.9,rand=.45,fleck=.3,wolke=40);d=A((x-30,y-14),(x+30,y-14),(x+30,y+2),(x-30,y+2));b.frei([d]);b.lasur([d],('#A7857A',),1.);b.feder([zu(k[0]),zu(d),A((x,-20),(x,y-14))],2.5,'#4B3829',.88)
    return b.fertig(.024)
def glut(F=('#E9A98C','#D98F78','#F1C6A2'),seed=3,W=1960,H=1120):
    """behind a very big face: a wash pulled outwards with a wide brush"""
    b=Blatt(W,H,seed);X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));t=np.arctan2(Y-H*.5,(X-W*.5));d=np.hypot(X-W*.5,Y-H*.5);n=fbm(420,2400,26,seed,4);n[:,-200:]=n[:,-200:]*np.linspace(1,0,200)+n[:,:200]*np.linspace(0,1,200);s=cv2.remap(n,((t+pi)/(2*pi)*2399).astype(np.float32),np.clip(d*.10,0,419).astype(np.float32),cv2.INTER_LINEAR);b.lasur(None,F,1.,M=np.clip(.62+.30*s+.25*(d/1100),.12,1.5).astype(np.float32),rand=0,fleck=.2,wolke=260,gr=.2);return b.fertig(.03)
def dosen(W=1960,H=1120,seed=17):
    """inside the tin, from the bottom"""
    b=Blatt(W,H,seed);Q=[A((-20,-20),(W+20,-20),(W+20,H+20),(-20,H+20))];b.lasur(Q,('#9DB2BA','#88A0AB','#B4C5C8'),1.,fleck=.24,wolke=230,rand=0,gr=.2);X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));O=ei(980,430,372,330,3,.0,16);d=np.sqrt(((X-980)/372)**2+((Y-430)/330)**2);M=np.clip((d-1.5)/1.4,0,1);b.lasur(None,('#6B8390','#5C7382'),.9,M=M,rand=0,fleck=.3);M=np.clip(1-np.abs(d-2.05)/.10,0,1)+np.clip(1-np.abs(d-1.42)/.06,0,1);b.lasur(None,('#6B8390',),.45,M=M,rand=0,fleck=.4)
    L=ei(980,430,410,366,3,.0,16);b.frei([L]);b.lasur([L],('#D3DBDA','#BECACD'),.9,rand=.3);b.frei([O]);m=b.maske([O],0);
    for x,y,w,h in((820,330,200,90),(1150,480,190,80),(960,640,160,60)): b.lasur(None,('#B5D5EA','#CDE3F1'),.6,M=m*b.maske([ei(x,y,w,h)],8,26),rand=0,fleck=.4)
    b.feder([zu(O),zu(L)],3.2,'#2C3A42',.9);b.feder([zu(ei(980,440,530,476,3,.0,16)),zu(ei(980,450,552,496,3,.0,16)),zu(ei(980,470,770,690,3,.0,16)),zu(ei(980,474,800,718,3,.0,16))],2.4,'#3F525C',.7,luecken=.03);r=random.Random(3);b.feder([bogen([(x,y),(x+4,y-4),(x+8,y+1)]) for x,y in((r.uniform(300,1660),r.uniform(930,1100)) for _ in range(50))],2.6,'#F8F6F0',.8);return b.fertig(.024)
if __name__=='__main__':
    for n in sys.argv[1:]:
        t=time.time();im={'glut2':lambda:glut(('#A9C7B4','#93B5A6','#C6D9C2'),7)}.get(n,globals().get(n))();np.save(OUT+n+'.npy',im);cv2.imwrite(f'/tmp/{n}.jpg',cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)[...,::-1]);print(n,im.shape,round(time.time()-t,1),flush=True)
