"""ort4.py: the same place at night. python3 ort4.py nachtwiese|kammer|halme|oben|bett -> /home/claude/test/<name>.npy
Night isn't black: it's the same paper with blue on it, and the moon's just what was left white"""
from ort3 import *
NB,NB2=('#6F7FAE','#6070A2','#8290BC'),('#5E8C80','#527C74','#6E9C8C')
def sterne(b,r,n,y1,x1=None,y0=0):
    """what's left of the paper"""
    m=np.zeros((b.h,b.w),np.uint8)
    for i in range(n): x,y=r.uniform(0,x1 or b.w),r.uniform(y0,y1);cv2.circle(m,(int(x*8),int(y*8)),int(r.choice((1.5,1.8,2.2,3.0,3.8))*8),255,-1,cv2.LINE_AA,3)
    M=(m/255.)[...,None]*.92;b.im=b.im*(1-M)+hexf('#FBF8E8')*M
def nhimmel(b,W,H,y,r,wolken=()):
    P=[A((-20,-20),(W+20,-20),(W+20,y),(-20,y))];b.lasur(P,NB,1.05,fleck=.20,wolke=320,rand=0,gr=.12,verlauf=(0,0,0,y,1.35,.72))
    for x,yy,w,h in wolken: M=b.maske([ei(x,yy,w,h,int(x),.16,12)],10,20);b.heben(None,.30,M=M)
def nbusch(b,P,seed,s=(18,38),h=(10,25),ss=1.45,w=2.8,sch=None,ns=8,F=('#6E9C84','#5F8C78','#7FAA90'),F2=('#456C6C','#3B5F62'),st=1.05,tinte='#1E2A33'): busch(b,P,F,F2,st,tinte,w,.88,seed,sch,ns,s,h,ss,1,.34)
def nachtwiese(W=3300,H=1300,seed=71):
    """behind the hut, after ten"""
    b=Blatt(W,H,seed);r=random.Random(3);nhimmel(b,W,H,760,r,((500,300,300,50),(1500,200,380,46),(2500,330,360,54)));sterne(b,r,90,560)
    Hg=[(-20,640,0)]+[(x,640-46*sin(x*.0036+1)-18*sin(x*.011)) for x in range(300,W,420)]+[(W+20,630,0)];P=[bogen(Hg+[(W+20,900,0),(-20,900,0)],zu=True)];b.frei(P,1.5);b.lasur(P,('#6E86A4','#617997','#7E94AE'),1.,fleck=.18,wolke=300,zitter=2,rand=.15,gr=.1);b.feder([bogen(Hg)],1.8,'#3A4A66',.7,luecken=.05)
    for i in range(9): x=(i+.5)*W/9.+r.uniform(-90,90);w,h=r.uniform(110,240),r.uniform(60,126);y_=754;nbusch(b,[(x-w,y_),(x-w*.95,y_-h*.6),(x-w*.4,y_-h*1.05),(x+w*.1,y_-h*.86),(x+w*.55,y_-h*1.15),(x+w*.98,y_-h*.5),(x+w,y_),(x,y_+8)],80+i,(9,18),(4,10),.62,1.8,[(x-w,y_+10),(x-w*.5,y_-h*.3),(x+w*.4,y_-h*.36),(x+w,y_-h*.1),(x+w,y_+14)],4,('#6A92A0','#5E8594'),('#4C7082','#436576'),.95,'#33485A')
    G=[(-20,760,0)]+[(x,760-8*sin(x*.006)) for x in range(400,W,500)]+[(W+20,760,0)];P=[bogen(G+[(W+20,H+20,0),(-20,H+20,0)],zu=True)];b.frei(P,2.);b.lasur(P,('#86A9A2','#769A97','#97B6AE'),1.,fleck=.16,wolke=260,verlauf=(0,760,0,H,.85,1.35),rand=.18,gr=.10);b.feder([bogen(G)],2.,'#2F4A4E',.75,luecken=.08)
    for i in range(9): x,yy,w=r.uniform(0,W),r.uniform(820,H),r.uniform(180,340);M=b.maske([ei(x,yy,w,32,i)],8,9);b.lasur(None,('#5C8C80','#4F7D74'),.55,fleck=.3,wolke=110,M=M,rand=0)
    M=b.maske([ei(2050,1010,620,92,4,.06)],8,14);b.heben(None,.22,M=M)
    # the hut
    X0,X1=300,1010;P=[A((X0,330),(X1,326),(X1+2,960),(X0-2,964))];b.frei(P,1);b.lasur(P,('#A08EA2','#8F7D94','#B09EAE'),1.,fleck=.16,wolke=200,rand=.35,zitter=1.2,gr=.13);b.feder([bogen([(X0,y),(650,y-3),(X1,y-2)]) for y in range(404,956,80)]+[zu(P[0]),A((X1-34,326),(X1-32,960))],2.4,'#332A3E',.85,luecken=.04);M=b.maske([bogen([(X0,330,0),(X1,326,0),(X1,410),(650,420),(X0,408,0)],zu=True)],4,2.5);b.lasur(None,('#6E6488','#625A7E'),.8,M=M,rand=0,fleck=.2)
    D=[A((240,336),(330,190),(980,184),(1076,330))];b.frei(D);b.lasur(D,('#66709A','#58628C','#747EA6'),1.1,fleck=.25,wolke=110,rand=.35);b.feder([zu(D[0])]+[A((330+i*81,190),(240+i*104,335)) for i in range(1,8)],2.7,'#262C44',.9);s_=A((820,110),(884,108),(886,236),(818,238));tafel(b,s_,('#8E7A92',),1.,2.5,'#262C44')
    F=A((440,470),(700,466),(702,690),(438,694));tafel(b,F,('#B7A7AE','#A694A0'),1.,2.6,'#332A3E');g=A((462,492),(678,489),(680,668),(460,671));b.frei([g]);b.lasur([g],('#4E5C88','#445280'),1.05,rand=.25);b.feder([zu(g),A((570,490),(571,670))],2.5,'#262C44',.88);F=A((796,500),(948,497),(950,960),(794,962));tafel(b,F,('#6E7E9E','#60708F'),1.05,2.6,'#262C44');b.feder([A((816,520),(930,518),(931,700),(815,702),(816,520)),zu(ei(930,760,7,7,2,.0))],2.3,'#262C44',.8)
    # the tree
    stamm(b,[(2900,1010,0),(2944,950),(2952,720),(2930,560,0),(2990,540,0),(3020,660),(3060,560,0),(3110,556,0),(3080,720),(3090,950),(3150,1016,0),(3060,1000),(2980,1020)],[(2890,1020),(2944,950),(2952,720),(2920,540),(2980,560),(3000,720),(3010,1020)],14,('#9A8AA0','#87778E','#AA9AAC'),('#5E5676','#544C6A'),2.9,'#262338',risse=([(3040,900),(3048,800)],[(3010,760),(3006,700)]));nbusch(b,[(2760,560),(2680,460),(2720,330),(2820,240),(2960,190),(3110,210),(3230,290),(3330,380),(3330,540),(3210,600),(3080,580),(2960,620),(2840,590)],23,sch=[(2660,520),(2840,440),(3040,500),(3200,430),(3360,430),(3340,640),(2760,640)])
    # the stump, with a lot of room in front of it
    stamm(b,[(1760,990,0),(1830,952),(1862,880),(1856,800,0),(1960,782),(2150,784),(2242,804,0),(2236,884),(2270,950),(2348,994,0),(2230,986),(2060,1004),(1880,990)],[(1750,1000),(1830,952),(1862,880),(1850,790),(1950,790),(1990,880),(2000,1010)],12,('#A898AC','#94849A','#B8A8B8'),('#6A6080','#5E5674'),2.9,'#262338',risse=([(2140,930),(2150,850)],[(2080,900),(2076,840)],[(1930,940),(1936,870)]));t=ei(2049,804,196,34,4,.04);b.frei([t]);b.lasur([t],('#D6CCD6','#C4B8C8'),1.,rand=.45);b.feder([zu(t),zu(ei(2046,804,134,22,5,.05)),zu(ei(2050,804,70,11,6,.07))],2.4,'#332A3E',.85)
    for x,y in((160,980),(1140,990),(1600,1060),(2480,960),(2700,1120),(1200,1200),(1900,1220),(2350,1230),(600,1120)): Z=[bogen([(x+j*9,y+4,0),(x+j*13-4,y-r.uniform(24,44)),(x+j*17+r.uniform(-6,8),y-r.uniform(40,74),0),(x+j*11+8,y-12),(x+j*9+9,y+4,0)],zu=True) for j in range(-3,4)];b.frei(Z,0,(),.8);b.lasur(Z,('#5F9480','#518272'),1.05,rand=.3);b.feder([zu(z) for z in Z],2.1,'#1F3338',.84)
    L=[]
    for i in range(110): x,y=r.uniform(0,W),r.uniform(790,1290);L+=[bogen([(x+j*7,y+abs(j)*1.5),(x+j*9+r.uniform(-2,3),y-r.uniform(8,17))]) for j in range(r.choice((2,2,3)))]
    b.feder(L,1.8,'#2F4A4E',.7);return b.fertig(.024)
def kammer(W=2400,H=1250,seed=72):
    """inside the hut. one room, two beds, no door that shuts properly"""
    b=Blatt(W,H,seed);r=random.Random(5);Q=[A((-20,-20),(W+20,-20),(W+20,960),(-20,960))];b.lasur(Q,('#8E93BC','#7F84B0','#9DA2C6'),1.,fleck=.17,wolke=280,rand=0,gr=.12,verlauf=(0,0,0,960,1.25,.9));b.feder([bogen([(-20,y),(W*.5,y-3),(W+20,y-2)]) for y in range(60,960,100)],2.3,'#343A5E',.75,luecken=.04);b.feder([bogen([(x,y),(x+w*.4,y+3),(x+w,y-1)]) for x,y,w in((r.uniform(0,W),r.uniform(20,940),r.uniform(40,90)) for _ in range(24))],1.7,'#4A5078',.6)
    F=[A((-20,956),(W+20,954),(W+20,H+20),(-20,H+20))];b.frei(F,1);b.lasur(F,('#8C86A8','#7C769A','#9C96B4'),1.05,fleck=.18,wolke=240,rand=.25,gr=.13);b.feder([A((-20,956),(W+20,954)),A((-20,974),(W+20,972))]+[A((-300+i*260+(i-5)*-0,1260),(200+i*190,974)) for i in range(0,13)],2.4,'#2E3050',.8,luecken=.03)
    # window
    F=A((880,210),(1300,206),(1302,600),(878,604));tafel(b,F,('#B0A8C4','#A098B8'),1.,2.8,'#2E3050');g=A((908,238),(1272,235),(1274,572),(906,575));b.frei([g]);mg=b.maske([g],.4);b.lasur(None,NB,.95,M=mg,rand=0,fleck=.2,wolke=160);sterne(b,r,9,420,1260,250) if 0 else None
    m=np.zeros((H,W),np.uint8);[cv2.circle(m,(x,y),s,255,-1,cv2.LINE_AA) for x,y,s in((960,290,3),(1050,340,2),(1150,280,3),(1220,370,2),(1000,420,2),(1190,450,3))];M=(m/255.)[...,None]*.9;b.im=b.im*(1-M)+hexf('#FBF8E8')*M;h_=[bogen([(906,500,0),(1040,486),(1274,506,0),(1274,575,0),(906,575,0)],zu=True)];b.lasur(h_,('#5E8C80',),1.1,rand=.3);b.feder([zu(g),A((1090,236),(1091,573)),h_[0][:len(h_[0])//2]],2.6,'#2E3050',.88);tafel(b,A((856,600),(1326,596),(1328,626),(854,630)),('#B0A8C4','#A098B8'),1.,2.6,'#2E3050')
    # what the moon does on the floor
    M=b.maske([A((700,1010),(1130,1004),(1010,1180),(500,1190))],3,2);b.heben(None,.34,M=M);b.feder([A((915,1008),(756,1186))],3.,'#7A7698',.5)
    # door
    F=A((1980,250),(2270,246),(2272,956),(1978,958));tafel(b,F,('#9A92B4','#8A82A6'),1.,2.8,'#2E3050');d=A((2006,276),(2244,273),(2246,956),(2004,956));b.frei([d]);b.lasur([d],('#7084A4','#617594','#7F92B0'),1.05,fleck=.2,rand=.35);b.feder([zu(d)]+[A((x,275),(x+1,956)) for x in(2064,2124,2184)]+[zu(ei(2028,640,10,10,2,.0))],2.6,'#262C44',.88)
    # stove, hooks, a picture
    P=[bogen([(1480,956,0),(1476,700,0),(1500,676,0),(1690,674,0),(1712,698,0),(1710,956,0)],zu=True)];b.frei(P);b.lasur(P,('#66709A','#58628C'),1.1,rand=.35,fleck=.25);R_=[A((1560,676),(1560,-20),(1630,-20),(1630,676))];b.frei(R_);b.lasur(R_,('#747EA6','#66709A'),1.05,rand=.35);b.feder([zu(P[0]),A((1560,676),(1560,-20)),A((1630,676),(1630,-20)),A((1556,300),(1634,299)),A((1556,316),(1634,315)),zu(rechteck(1520,760,1668,866)),A((1520,900),(1668,899))],2.7,'#262C44',.88);f=[rechteck(1534,774,1654,852)];b.lasur(f,('#C98A6C',),.35)
    tafel(b,A((1760,380),(1930,377),(1931,400),(1759,403)),('#A098B8',),1.,2.4,'#2E3050');[b.feder([bogen([(x,398),(x+2,420),(x+16,424),(x+18,410)])],3.4,'#2E3050',.9) for x in(1790,1856)]
    x=1380;K=ei(x,300,44,44,3,.02);b.frei([K]);b.lasur([K],('#D8D4E0','#C8C2D4'),1.,rand=.4);b.feder([zu(K),A((x,300),(x-4,270)),A((x,300),(x+18,312))]+[A((x+36*cos(a),300+36*sin(a)),(x+30*cos(a),300+30*sin(a))) for a in(0,pi/2,pi,pi*1.5)],2.4,'#2E3050',.88)
    M=b.maske([ei(420,1140,420,30,4)],5,7);b.lasur(None,('#6A6690','#5E5A84'),.8,M=M,rand=0,fleck=.25);return b.fertig(.024)
def halme(W=2200,H=1250,seed=73):
    """down where he lives"""
    b=Blatt(W,H,seed);r=random.Random(7);Q=[A((-20,-20),(W+20,-20),(W+20,H+20),(-20,H+20))];b.lasur(Q,NB,1.,fleck=.2,wolke=300,rand=0,gr=.12,verlauf=(0,0,0,900,1.3,.7));sterne(b,r,40,520)
    def halm(x,y,h,k,w,F,st,ti,lw): Z=[bogen([(x-w,y,0),(x-w*.8+k*.25,y-h*.45),(x+k,y-h,0),(x+w*.9+k*.32,y-h*.42),(x+w,y,0)],zu=True)];b.frei(Z,.6,(),.94);b.lasur(Z,F,st,rand=.3,fleck=.25,wolke=120);b.feder([zu(Z[0]),bogen([(x,y-h*.05),(x+k*.3,y-h*.5),(x+k*.8,y-h*.86)])],lw,ti,.85,luecken=.03)
    for i in range(20): halm(i*120+r.uniform(-40,40),900,r.uniform(360,640),r.uniform(-130,130),r.uniform(20,32),('#7C9FB2','#7093A8'),.85,'#4A6480',2.)
    P=[bogen([(-20,850,0),(500,820),(1100,846),(1700,816),(W+20,850,0),(W+20,H+20,0),(-20,H+20,0)],zu=True)];b.frei(P,2.5);b.lasur(P,('#7A9C98','#6C8E8C','#8AACA6'),1.05,fleck=.2,wolke=230,rand=.35,gr=.16,verlauf=(0,820,0,H,.85,1.3));b.feder([P[0][:len(P[0])//2]],2.4,'#22383E',.85)
    for i,x in enumerate((60,190,330,1780,1920,2060,2170,470,1650)): halm(x,1290+r.uniform(0,60),r.uniform(900,1160),r.uniform(60,220)*(1 if x<1000 else -1)*r.choice((1,-.6)),r.uniform(30,46),('#74A094','#648F86','#86B0A2'),1.05,'#1F3338',2.8)
    # his mushroom
    S_=[bogen([(1030,980,0),(1054,900),(1050,800,0),(1170,800,0),(1166,900),(1196,980,0),(1110,1000)],zu=True)];b.frei(S_);b.lasur(S_,('#D8D0DA','#C6BCCC'),1.,rand=.35);K=[bogen([(880,800,0),(900,730),(990,676),(1110,660),(1230,676),(1316,730),(1338,800,0),(1110,826)],zu=True)];b.frei(K);b.lasur(K,('#B87C94','#A66C86','#C68CA2'),1.05,rand=.4,fleck=.25);pk=[ei(x,y,w,h,int(x),.08) for x,y,w,h in((990,732,34,17),(1110,700,42,18),(1236,744,32,16),(1070,772,24,10))];b.heben(pk,.8,1.);b.feder([zu(S_[0]),zu(K[0])]+[zu(p) for p in pk]+[bogen([(1080,840),(1084,930)]),bogen([(1130,850),(1128,960)])],2.8,'#332A3E',.88)
    for x,y,w,h in((620,1010,90,44),(760,1060,52,28),(1480,1040,110,50),(1600,1100,60,30)): s=ei(x,y,w,h,int(x),.1);b.frei([s]);b.lasur([s],('#A8AAC4','#9698B6'),1.,rand=.4);b.feder([zu(s),bogen([(x-w*.4,y-h*.3),(x,y-h*.5),(x+w*.3,y-h*.35)])],2.6,'#2E3050',.86)
    return b.fertig(.024)
def oben(W=2200,H=1250,seed=74):
    """nothing up there but him"""
    b=Blatt(W,H,seed);r=random.Random(9);nhimmel(b,W,H,H+20,r,((400,900,420,70),(1700,300,460,60),(1500,1080,520,80),(500,260,300,44)));sterne(b,r,80,H);return b.fertig(.024)
def bett(W=2100,H=1200,seed=75):
    """a bed from above"""
    b=Blatt(W,H,seed);Q=[A((-20,-20),(W+20,-20),(W+20,H+20),(-20,H+20))];b.lasur(Q,('#7C76A0','#6E6892','#8A84AC'),1.1,fleck=.18,wolke=240,rand=0,gr=.13);b.feder([A((x,-20),(x+4,H+20)) for x in range(60,W,170)],2.6,'#2E3050',.8,luecken=.03)
    for x0,x1 in((330,400),(1700,1770)): P=[A((x0,-20),(x1,-20),(x1+3,H+20),(x0-3,H+20))];b.frei(P);b.lasur(P,('#A890A8','#967E98'),1.05,rand=.35,fleck=.3);b.feder([zu(P[0]),bogen([(x0+24,100),(x0+20,500),(x0+28,900)])],3.,'#2E2840',.88)
    P=[A((400,-20),(1700,-20),(1703,H+20),(397,H+20))];b.frei(P);b.lasur(P,('#C2C6E0','#B2B6D6','#D0D4E8'),.95,fleck=.18,wolke=300,rand=.35,gr=.1);b.feder([bogen([(520,60),(640,120),(700,240)]),bogen([(1580,80),(1480,160),(1440,300)]),bogen([(470,420),(560,470)]),bogen([(1640,460),(1540,520)])],2.6,'#5A5E88',.7);return b.fertig(.024)
if __name__=='__main__':
    for n in sys.argv[1:]: t=time.time();im=globals()[n]();np.save(OUT+n+'.npy',im);cv2.imwrite(f'/tmp/{n}.jpg',cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)[...,::-1]);print(n,im.shape,round(time.time()-t,1),flush=True)
