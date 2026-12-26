"""dinge.py: his car, and what a yard like that has. python3 dinge.py -> /tmp/dinge.jpg"""
from platz import *
KLE,HUT,HUD,LIC,EMA,PRE,PRD,SCH,PAP,KET=range(80,90)
PH.update({KLE:('#b98a2c','#6a4424',None),HUT:('#5a6058','#2c3233',None),HUD:('#3a3d3c','#1d2023',None),LIC:('#f0d489','#f0d489',None),EMA:('#d9d6cc','#85828c',None),PRE:('#56604f','#2a312f',None),PRD:('#2d3130','#17191c',None),SCH:('#e9dfc0','#c9b98e',None),PAP:('#d8c46a','#8a7440',None),KET:('#6b6872','#33313c',None)})
BO.PAL.update(PH)
def auto(m,o,Rt,ohne=(),dach=0.,tag='A',licht=0,klemme=1,wank=0.):
    """length along x, the front at +x. ohne: what's already come off (tuer, haube, rad, stange, klappe)"""
    f=lambda x,y,z:V(o)+Rt@V(x,y,z);O=lambda n:tag+n;g=m.grp();m.box(f(0,46,0),Rt,(140,19,58),10,BLE,O('b'),'b',g,0);m.box(f(-10,60,0),Rt,(92,8,55),6,BLE,O('b'),'b',g,4);yd=113-40*dach
    if 'haube' not in ohne: m.box(f(100,64,0),Rt@rot(0,4,0),(42,4.5,54),4,BLE,O('b'),'h',None,0)
    else: m.box(f(100,60,0),Rt,(38,6,48),3,PRD,O('b'),'m',None,0);[m.box(f(86+16*i,68,-14+22*(i%2)),Rt,(9,7,12),2,KET,O('b'),'m%d'%i,None,0) for i in range(3)]
    if 'klappe' not in ohne: m.box(f(-112,65,0),Rt,(28,5,54),4,BLE,O('b'),'k',None,0)
    m.box(f(-14,82-9*dach,0),Rt,(60-4*dach,20*(1-.6*dach),45),6,GLS,O('g'),'g',None,0);m.box(f(-16,yd,0),Rt@rot(0,8*dach,-5*dach),(52+6*dach,4.5,47),4,BLE,O('b'),'d',None,0)
    for s in(-1,1):
        for i,(x0,x1) in enumerate(((56,32),(-14,-14),(-82,-64))): xm=(x0+x1)/2+9*dach*(1 if i==0 else -1);m.chain([f(x0,64,s*52),f(xm,(64+yd)/2,s*(49+12*dach)),f(x1,yd-2,s*45)],[3.4]*3,BLE,O('b'),(s,i),None,0)
        for x in(-86,86):
            if x>0 and s<0 and 'rad' in ohne: m.cone(f(x,22,s*52),f(x,22,s*60),7,7,KET,O('r'),(s,x),None,0,cap=1);continue
            m.cone(f(x,24,s*50),f(x,24,s*66),24,23,BLD,O('r'),(s,x),None,0,cap=3);m.cone(f(x,24,s*64),f(x,24,s*68),13,12,HMT,O('r'),(s,x,1),None,0,cap=1);m.chain([f(x+math.cos(a)*29,28+math.sin(a)*27,s*57.5) for a in np.linspace(-.1,3.24,9)],[3]*9,BLE,O('b'),('k',s,x),None,0)
        m.ell(f(139,52,s*40),Rt,(5,8.5,9.5),SCH if licht else HMT,O('l'),s,None,0);m.ell(f(-140,54,s*44),Rt,(3,6,7),HTS,O('l'),s-9,None,0)
        if not('tuer' in ohne and s>0): m.world([f(x,y,s*58.6) for x,y in((-12,66),(-12,36),(44,36),(52,52),(52,66))],1.0,4);m.box(f(0,56,s*59),Rt,(7,1.8,1.4),.9,HMT,O('l'),('g',s),None,0)
        else: m.box(f(19,50,s*56),Rt,(31,17,4.5),3,PRD,O('b'),'loch',None,0);m.box(f(8,58,s*44),Rt,(13,20,10),6,HUD,O('b'),'sitz',None,0)
    if 'stange' not in ohne: m.box(f(144,35,0),Rt,(4.5,6,62),3,HMT,O('l'),'s',None,0)
    m.box(f(-144,35,0),Rt,(4.5,6,62),3,HMT,O('l'),'s2',None,0);klemme and kralle(m,f(86,24,67),Rt)
    return f
def kralle(m,o,Rt,s=1.):
    """the wheel clamp. nobody's got one of those off yet"""
    f=lambda x,y,z:V(o)+Rt@V(x*s,y*s,z*s);m.cone(f(0,0,1),f(0,0,7),17*s,16*s,KLE,'kl','p',None,0,cap=1.5);[m.chain([f(math.cos(a)*10,math.sin(a)*10,5),f(math.cos(a)*27,math.sin(a)*27,6),f(math.cos(a)*28,math.sin(a)*28,-12)],[4.4*s,4.4*s,3.6*s],KLE,'kl',i,None,0) for i,a in enumerate((.52,2.62,4.71))];m.ell(f(0,0,9),Rt,(5*s,5*s,4*s),HMT,'kl','s',None,0)
def rad(m,o,Rt,tag='R'): f=lambda x,y,z:V(o)+Rt@V(x,y,z);m.cone(f(0,0,-8),f(0,0,8),24,24,BLD,tag,'r',None,0,cap=3);m.cone(f(0,0,7),f(0,0,10),13,12,HMT,tag,'n',None,0,cap=1);m.cone(f(0,0,-7),f(0,0,-10),13,12,HMT,tag,'n2',None,0,cap=1)
def wuerfel(m,o,Rt,licht=0,s=1.,klemme=1):
    """what's left. everything's still there"""
    f=lambda x,y,z:V(o)+Rt@V(x*s,y*s,z*s);b=lambda p,e,mat,n,r=2.,R=np.eye(3):m.box(f(*p),Rt@R,tuple(q*s for q in e),r*s,mat,'W',n,None,0)
    b((0,34,0),(33,33,33),BLE,'k',4.);b((-14,46,33),(16,9,2.4),GLS,'g',1.5,rot(0,0,14));b((18,20,33),(10,14,2.6),HMT,'m',1.5,rot(0,0,-20));b((33,40,-8),(2.4,12,18),BLD,'t',1.5,rot(0,10,0));b((4,67,6),(20,2.6,12),HMT,'s',1.5,rot(24,0,4));b((-33,28,10),(2.4,16,12),GLS,'g2',1.5);m.cone(f(-20,12,30),f(-20,12,38),13*s,12*s,BLD,'W','r',None,0,cap=2);m.ell(f(14,48,34),Rt,(8*s,8*s,6*s),SCH if licht else HMT,'W','l',None,0)
    for P_ in(((-30,60,34),(-12,56,34),(-2,62,34),(12,60,34),(30,64,34)),((-30,30,34),(-10,34,34),(2,26,34),(30,36,34)),((34,60,30),(34,54,8),(34,62,-10),(34,56,-30)),((34,18,30),(34,24,6),(34,14,-14),(34,20,-30)),((-28,68,26),(-8,68,10),(8,68,-12),(28,68,-24)),((-34,58,28),(-34,50,4),(-34,56,-26))): m.world([f(*p) for p in curve([(q[0],q[1]) for q in P_],False,1.)[0]] if 0 else [f(*(np.array(a)+(np.array(c)-np.array(a))*t)) for a,c in zip(P_,P_[1:]) for t in np.linspace(0,1,6)],1.0,4)
    klemme and kralle(m,f(8,67,-2),Rt@rot(0,-90,0),.95*s)
    return f
def huette(m,o=(-330,0,-430),gier=22):
    R=rot(gier,0,0);f=lambda x,y,z:V(o)+R@V(x,y,z);m.box(f(0,92,0),R,(92,92,72),2,HUT,'H','w',None,0);m.box(f(0,190,8),R@rot(0,3,0),(108,6,92),2,HUD,'H','d',None,0);m.box(f(32,112,72),R,(34,26,2.4),1,HUD,'H','fr',None,0);m.box(f(32,112,74),R,(30,22,2),1,LIC,'H','f',None,0);m.box(f(32,112,76),R,(1.5,22,1.4),.5,HUD,'H','k',None,0);m.box(f(-44,78,72),R,(28,76,2.6),1,HUD,'H','t',None,0);[m.world([f(-92+23*i,4,73),f(-92+23*i,182,73)],.7,5) for i in range(1,8)]
def stuhl(m,o=(-190,0,-250),gier=30):
    R=rot(gier,0,0);f=lambda x,y,z:V(o)+R@V(x,y,z);[m.cone(f(s*17,0,z),f(s*17,42,-z*.4),1.6,1.6,KET,'S',(s,z),None,0) for s in(-1,1) for z in(-16,16)];m.box(f(0,43,0),R,(19,2,17),1.5,HTS,'S','s',None,0);m.box(f(0,74,-18),R@rot(0,-10,0),(19,14,1.8),1.5,HTS,'S','l',None,0);[m.cone(f(s*17,42,-12),f(s*17,88,-20),1.6,1.6,KET,'S',(s,'l'),None,0) for s in(-1,1)]
def becher(m,o,Rt): f=lambda x,y,z:V(o)+Rt@V(x,y,z);m.cone(f(0,-6,0),f(0,6,0),5.4,5.8,EMA,'B','b',None,0,cap=1);m.chain([f(5.6,3.4,0),f(9.4,2.4,0),f(9.2,-2,0),f(5.4,-3,0)],[1.1]*4,EMA,'B','h',None,0);m.cone(f(0,5.8,0),f(0,6.6,0),5.9,5.9,HGR,'B','r',None,0,cap=.4)
def magnet(m,o): f=lambda x,y,z:V(o)+V(x,y,z);m.cone(f(0,0,0),f(0,20,0),58,54,KET,'M','m',None,0,cap=3);m.cone(f(0,18,0),f(0,34,0),24,14,PRD,'M','h',None,0,cap=2);[m.cone(f(math.cos(a)*30,24,math.sin(a)*30),f(0,90,0),2.4,2.4,KET,'M',i,None,0) for i,a in enumerate((.6,2.7,4.8))];m.cone(f(0,88,0),f(0,900,0),3.4,3.4,KET,'M','k',None,0)
def presse(m,o=(0,0,0),zu=0.):
    """zu: how far down the plate is"""
    f=lambda x,y,z:V(o)+V(x,y,z);m.box(f(0,16,0),np.eye(3),(190,16,100),3,PRE,'P','b',None,0);[m.box(f(s*176,150,0),np.eye(3),(16,136,92),3,PRE,'P',s,None,0) for s in(-1,1)];m.box(f(0,300,0),np.eye(3),(200,22,104),3,PRE,'P','o',None,0);y=250-176*zu;m.box(f(0,y,0),np.eye(3),(156,18,88),3,PRD,'P','pl',None,0);[m.cone(f(x,y+10,0),f(x,290,0),16,16,HMT,'P',('z',x),None,0,cap=1) for x in(-80,80)];[m.box(f(x,y-12,89),np.eye(3),(10,3,1.4),.5,KLE,'P',('w',x),None,0) for x in range(-135,136,30)]
def zettel(m,o,Rt): m.box(V(o),Rt,(9,13,.7),.5,PAP,'Z','z',None,0)
def funk(m,o,Rt): f=lambda x,y,z:V(o)+Rt@V(x,y,z);m.box(f(0,0,0),Rt,(6.4,12,4.4),2.4,KLE,'F','f',None,0);m.cone(f(0,4,4),f(0,4,6.6),3.2,3.0,HTS,'F','k',None,0,cap=.6)
if __name__=='__main__':
    L=[]
    for fn,cam in((lambda m:(huette(m),stuhl(m),auto(m,(60,0,-300),rot(-24,0,0))),Cam((40,120,330),(-60,80,-300),44)),(lambda m:auto(m,(0,0,0),rot(20,0,0),('tuer','haube','rad','stange'),1.),Cam((60,130,360),(0,60,0),36)),(lambda m:(wuerfel(m,(0,0,0),rot(-20,0,0),1),becher(m,(70,20,0),np.eye(3)),funk(m,(-70,30,0),np.eye(3))),Cam((20,110,190),(0,40,0),36)),(lambda m:presse(m,(0,0,0),.4),Cam((120,130,560),(0,140,0),40))):
        m=Mod();fn(m);bg=platz(cam);a=draw(m,cam,Look(BO.PAL,lw=4.4,light=(-.6,.7,.3),thr=.16,rim=((.75,.35,-.5),.62,'#8d8a70',.7),ground=0.));L.append(cv2.resize(over(bg,a[0]),(960,540),interpolation=3))
    cv2.imwrite('/tmp/dinge.jpg',np.vstack([np.hstack(L[:2]),np.hstack(L[2:])])[...,::-1])
