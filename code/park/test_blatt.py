import sys;sys.path.insert(0,'/home/claude/cartoon-studio/code/park')
from aquarell import *
import time;t0=time.time()
W,H=1920,1080;b=Blatt(W,H,3);R=random.Random(4)
# sky: the paper, and a few wet blue patches
for i,(x,y,w,h,st) in enumerate(((300,250,380,120,.8),(820,330,300,110,.55),(1500,300,420,170,1.),(1250,180,260,70,.5),(1720,470,260,90,.8))):
    b.lasur([bogen([(x+w*math.cos(a)*R.uniform(.7,1.2),y+h*math.sin(a)*R.uniform(.7,1.25)) for a in np.linspace(0,2*math.pi,9)[:-1]],zu=True)],('#A9CFEA','#C3DDF0'),st*.9,fleck=.5,weich=34,wolke=130,gr=.10)
def busch(P,F,st=1.,tint='#5C6B45',w=2.0,a=.75,seed=1,sch=None,ns=6,s=(13,26),h=(7,15),ss=1.,F2=('#6E9A42','#4F7E3C')):
    P=bogen(P,zu=True);Z=zacken(P,seed,s,h);b.lasur([Z],F,st,fleck=.30,wolke=120,zitter=1.2,blueten=1,rand=.18)
    if sch is not None: M=b.maske([Z],1.2)*b.maske([bogen(sch,zu=True)],6,13);b.lasur(None,F2,.85,fleck=.45,wolke=70,rand=0,M=M)
    r=random.Random(seed);L=[np.vstack([Z,Z[:1]])];x0,y0=P.min(0);x1,y1=P.max(0);n=0
    while n<ns:
        x,y=r.uniform(x0,x1),r.uniform(y0,y1)
        if cv2.pointPolygonTest(P.astype(np.float32),(x,y),True)>16*ss: L.append(laubstriche(x,y,r,ss,r.choice((1,2,2,3))));n+=1
    b.feder(L,w,tint,a,luecken=.10)
def baum(x,y,s,seed): pass
# far hill and bushes
b.lasur([bogen([(-20,640,0),(300,600),(700,628),(1200,590),(1700,560),(1940,520,0),(1940,1100,0),(-20,1100,0)],zu=True)],('#DDE79A','#C6DB7C','#E9EDB4'),.9,fleck=.22,wolke=260,zitter=2,rand=.1)
busch([(640,640),(650,560),(720,500),(800,520),(860,480),(940,520),(960,590),(950,640)],('#CDE089','#B4D06E'),1.,'#7C8A5E',1.6,.7,3,[(640,650),(700,590),(830,600),(960,570),(980,660)],7,(9,18),(5,10),.7,('#9CBF5C','#86AE55'))
busch([(1560,560),(1590,500),(1660,470),(1740,480),(1800,440),(1900,430),(1960,520),(1940,560)],('#CDE089','#B4D06E'),1.,'#7C8A5E',1.6,.7,5,[(1560,570),(1650,520),(1800,520),(1960,500),(1960,580)],6,(9,18),(5,10),.7,('#9CBF5C','#86AE55'))
# meadow, with a shadow on it
b.lasur([bogen([(-20,760,0),(300,730),(800,700),(1300,650),(1700,640),(1940,600,0),(1940,1100,0),(-20,1100,0)],zu=True)],('#CFE07A','#B5D05E','#DDE58E'),.95,fleck=.25,wolke=220,verlauf=(0,650,0,1080,.8,1.5),rand=.2)
M=b.maske([bogen([(1150,800),(1300,740),(1600,700),(1940,690),(1940,790),(1600,800),(1400,850)],zu=True)],7,9);b.lasur(None,('#A9C063','#93AE58'),.75,fleck=.35,wolke=90,M=M,rand=0)
# a path
b.lasur([bogen([(-20,1000,0),(300,940),(700,930),(1100,985),(1500,1100,0),(-20,1100,0)],zu=True)],('#F3E6BE','#E6D09A','#F7EDCF'),.9,fleck=.25,wolke=200,rand=.35)
# big tree on the left
st=[bogen([(60,1010,0),(120,960),(150,840),(140,690),(100,560,0),(150,540,0),(190,600),(230,500,0),(290,500,0),(270,640),(330,590),(420,470,0),(470,470,0),(400,600),(300,710),(290,830),(320,940),(400,1010,0),(300,990),(240,1020),(180,985)],zu=True)]
b.lasur(st,('#B39A84','#9A7F6C','#C6B09A'),1.,fleck=.35,wolke=90,rand=.4,blueten=1);M=b.maske(st,1)*b.maske([bogen([(60,1010),(120,960),(150,840),(140,690),(90,540),(170,560),(195,700),(200,860),(190,1000)],zu=True)],5,10);b.lasur(None,('#8A6E60','#75604F'),.8,M=M,rand=0,wolke=60)
b.feder([np.vstack([st[0],st[0][:1]]),bogen([(190,930),(205,830),(200,760)]),bogen([(235,900),(250,800),(262,740)]),bogen([(170,700),(160,650)]),bogen([(330,640),(380,570)])],3.,'#3B2D26',.9)
kr=[(-60,520),(-60,60),(100,-60),(380,-60),(560,30),(640,140),(620,290),(560,360),(520,470),(420,520),(330,470),(200,540),(80,560)]
busch(kr,('#A6CB4E','#86B443','#C1DA66'),1.15,'#26331C',2.9,.9,8,[(-80,560),(-60,330),(120,380),(300,330),(450,400),(560,330),(640,280),(560,480),(420,560),(200,560)],16,(18,38),(11,24),1.35,('#5C9440','#3F7F3E'))
# ticks in the grass
L=[];r=random.Random(9)
for i in range(26): x,y=r.uniform(20,1900),r.uniform(720,940);L+=[bogen([(x,y),(x+r.uniform(-3,3),y-r.uniform(8,15))]),bogen([(x+7,y+1),(x+9+r.uniform(-3,4),y-r.uniform(7,13))])]
b.feder(L,1.8,'#5E7040',.7);b.feder([bogen([(-20,1000),(300,940),(700,930),(1100,985),(1500,1100)]),bogen([(-20,760),(300,730),(800,700),(1300,650),(1700,640),(1940,600)])],2.2,'#6B6A42',.7,luecken=.18)
im=b.fertig();cv2.imwrite('/tmp/blatt.png',im[...,::-1]);print(time.time()-t0)
