"""laeden.py: the other side of the street: old brick, a shop, a launderette, and the road going off. Painted without lines, like the rest"""
from orte import *
import orte
def _q(P): return [tuple(p) for p in P]
def laeden():
    im=np.zeros((H,W,3),np.float32);r=random.Random(12);F=lambda P,a,b_,k=70,ra=.12,s=1,gr=110:flaeche(im,_q(P),a,b_,k,ra,s,gr)
    R=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    # sky, and the town far off
    F(R(1180,-10,1930,860),'#3a9aa8','#ffe2a6',90,.05,3,240)
    for i,(x,w,y,c) in enumerate(((1230,120,430,'#7fc0bb'),(1330,90,350,'#8cc9bf'),(1410,130,470,'#77b8b6'),(1530,110,390,'#86c4bc'))): F(R(x,y,x+w,860),c,'#cfe0c0',60,.08,20+i,120)
    for i in range(16): x=1250+(i%8)*46;y=500+(i//8)*70+(i*37)%30;F(R(x,y,x+14,y+24),'#ffe9a8','#ffd98a',30,.02,60+i)
    # the houses across, running away from us
    F([(1930,-160),(1620,230),(1620,800),(1930,900)],'#8a4f45','#4c2f38',90,.18,31,150)
    for i in range(3):
        for j in range(4): a=.08+i*.31;b_=a+.19;y=lambda u,v:(-160+390*u)+(900-100*u+160-390*u)*v;v=.10+j*.19;F([(1930-310*a,y(a,v)),(1930-310*b_,y(b_,v)),(1930-310*b_,y(b_,v+.11)),(1930-310*a,y(a,v+.11))],'#f7cf7c' if (i+j)%3==0 else '#2c5866','#c98a4a' if (i+j)%3==0 else '#1b3a48',40,.12,80+i*4+j)
    # our house: brick
    F(R(-10,-10,1240,850),'#b8664a','#7c4038',90,.20,41,130);F([(1240,-10),(1290,-10),(1290,846),(1240,850)],'#5c3036','#3f2430',90,.15,42)
    for i in range(420):
        y=int(r.uniform(0,33))*10+4;x=r.uniform(-20,1220);w=r.uniform(20,34)
        if y<330: cv2.rectangle(im,(int(x),y),(int(x+w),y+7),tuple(float(v) for v in cv(r.choice(('#a5573f','#c97a58','#99503d','#8c4638','#d08a66')))),-1)
    for i,x in enumerate((70,370,690,980)):
        F(R(x-14,-10,x+194,250),'#e2cfa6','#b99a78',70,.10,120+i);F(R(x+4,-10,x+176,226),'#1d4a54','#4aa3a4',70,.22,130+i);F([(x+20,-10),(x+80,-10),(x+10+4,150),(x+4,150)],'#8fdccf','#5bb8b2',70,.1,140+i);F(R(x+86,-10,x+94,226),'#d8c39c','#b99a78',30,.05,150+i);F(R(x-26,244,x+206,268),'#efe0b8','#a98a6c',40,.08,160+i)
        if i in(1,2): b=Blatt(lw=0);busch(b,[(x+50,214,62,.2),(x+130,216,56,.2)],20+i);im[:]=auf(np.clip(im,0,255).astype(np.uint8),b.a)
    F(R(-10,318,1250,346),'#e9d9b0','#9d8064',50,.1,171);F(R(-10,346,1244,360),'#4a2a30','#4a2a30',20,.05,172)
    # the shop: a warm window
    F(R(20,360,660,850),'#2f6a4a','#173a2e',80,.12,181);F(R(56,440,470,770),'#ffe7a0','#d98a44',90,.16,182)
    for y in(540,640): F(R(56,y,470,y+10),'#8a4a2a','#8a4a2a',20,.05,183)
    im=cv2.GaussianBlur(im,(0,0),1.);b=Blatt(lw=0);z=random.Random(8);C=(('#c9483a','#7f2c2c'),('#e8a23a','#a8641c'),('#3f8f6a','#255a44'),('#f2e2b0','#c9a878'),('#4f8fb0','#2f5a78'),('#d9785a','#9a4636'))
    for y in(540,640):
        x=66
        while x<452:
            c,cs=C[z.randrange(6)];a_=z.randrange(4);w=(30,18,24,40)[a_]
            if a_==0: b.fill([(x,y-46,1),(x+w,y-46,1),(x+w,y,1),(x,y,1)],c,line=0,sh=[([(x+w*.62,y-60,1),(x+w+4,y-60,1),(x+w+4,y+4,1),(x+w*.62,y+4,1)],cs),([(x-2,y-34,1),(x+w*.62,y-34,1),(x+w*.62,y-16,1),(x-2,y-16,1)],'#fbf3dc')]);b.oval(x+w/2,y-46,w/2,5,'#e6e2d6')
            elif a_==1: b.fill([(x+5,y-66,1),(x+13,y-66,1),(x+13,y-50),(x+18,y-38),(x+18,y,1),(x,y,1),(x,y-38),(x+5,y-50)],c,line=0,sh=[([(x+11,y-70,1),(x+22,y-70,1),(x+22,y+4,1),(x+11,y+4,1)],cs)]);b.fill([(x+4,y-70,1),(x+14,y-70,1),(x+14,y-62,1),(x+4,y-62,1)],'#f0e6c8',line=0)
            elif a_==2: b.fill([(x+3,y-40,1),(x+21,y-40,1),(x+24,y-30),(x+24,y-6),(x+20,y,1),(x+4,y,1),(x,y-6),(x,y-30)],c,line=0,sh=[([(x+15,y-50,1),(x+30,y-50,1),(x+30,y+4,1),(x+15,y+4,1)],cs)]);b.fill([(x+1,y-47,1),(x+23,y-47,1),(x+23,y-39,1),(x+1,y-39,1)],'#d9c08a',line=0)
            else: b.fill([(x,y-58,1),(x+w,y-58,1),(x+w,y,1),(x,y,1)],c,line=0,sh=[([(x+w*.75,y-60,1),(x+w+4,y-60,1),(x+w+4,y+4,1),(x+w*.75,y+4,1)],cs)]);b.oval(x+w*.38,y-32,9,9,'#fbf3dc')
            x+=w+z.randrange(4,12)
    for k,(x0,c,cs) in enumerate(((66,'#e2542f','#a83420'),(166,'#f0b52e','#bd7f1c'),(266,'#7fae3a','#4c7a28'),(366,'#c9483a','#7f2c2c'))):
        for r_ in(1,0):
            for i in range(5-r_): b.oval(x0+12+i*17+r_*9,706-r_*13,10,10,c);b.oval(x0+15+i*17+r_*9,710-r_*13,6.5,6,cs);b.oval(x0+9+i*17+r_*9,702-r_*13,2.6,2.6,'#fff1c8')
        b.fill([(x0-4,712,1),(x0+88,712,1),(x0+80,762,1),(x0+4,762,1)],'#a9713a',line=0,sh=[([(x0+58,706,1),(x0+96,706,1),(x0+96,770,1),(x0+58,770,1)],'#7a4c26')]);b.fill([(x0-1,732,1),(x0+85,732,1),(x0+84,738,1),(x0,738,1)],'#7a4c26',line=0)
    im=auf(np.clip(im,0,255).astype(np.uint8),b.a).astype(np.float32)
    F([(120,440),(210,440),(60,770),(56,770),(56,640)],'#fff6cf','#ffe0a0',60,.02,220) if 0 else None
    F(R(500,420,636,846),'#1f4a38','#123026',60,.1,221);F(R(520,446,616,700),'#ffd98a','#c97a3a',60,.1,222);F(R(604,640,614,690),'#f0d28a','#c8a050',20,.02,223)
    n=11
    for i in range(n): x0=6+i*62;x1=x0+62;F([(x0+10,352),(x1+10,352),(x1,470),(x0,470)],'#f4ead0' if i%2 else '#2f9a94','#c9b898' if i%2 else '#1b6468',50,.06,230+i);cv2.ellipse(im,(int((x0+x1)/2),470),(31,18),0,0,180,tuple(float(v) for v in cv('#c9b898' if i%2 else '#1b6468')),-1,cv2.LINE_AA)
    F([(20,488),(690,488),(690,520),(20,540)],'#241a28','#241a28',10,.02,245) if 0 else None
    # the launderette: round doors
    F(R(720,360,1232,850),'#cfe0dc','#7f9ea6',80,.10,251);F(R(752,420,1060,760),'#17505c','#2f8f92',80,.16,252);F([(860,420),(940,420),(800,760),(752,760),(752,690)],'#6cc6bc','#3f9a98',60,.08,253)
    for i in range(3): x=800+i*102;F(R(x-42,570,x+46,760),'#e8efe8','#a8bcc0',50,.06,260+i);[cv2.circle(im,(x+2,672),q,tuple(float(v) for v in cv(c)),-1,cv2.LINE_AA) for q,c in((34,'#8aa0ac'),(26,'#123442'),(16,('#d8705a','#e8b24a','#6aa8d8')[i]))];F(R(x-34,584,x+38,604),'#6f8894','#6f8894',20,.02,264+i)
    F(R(1090,420,1200,846),'#4f7f8c','#2c505e',60,.1,271);F(R(1106,440,1184,720),'#a8ded2','#4f9fa0',60,.12,272);F(R(720,380,1232,412),'#e87a4a','#b8502e',40,.08,273)
    # pavement, kerb, road
    F(R(-10,842,1930,1090),'#b3aa92','#726f66',90,.10,51,90);F([(1290,842),(1930,842),(1930,870),(1330,870)],'#8f8b80','#7b776d',60,.1,281)
    for y,t in((842,5),(904,4),(990,5)): cv2.line(im,(0,y),(1920,y),tuple(float(v) for v in cv('#544f4c')),t,cv2.LINE_AA)
    for a,c,m,o in((842,904,10,60),(904,990,8,0),(990,1090,6,90)):
        for i in range(-1,m+1): x=o+i*1920/m;q=(a-560)/280.;q2=(c-560)/280.;cv2.line(im,(int(x),a),(int(960+(x-960)*q2/q),c),tuple(float(v) for v in cv('#544f4c')),4,cv2.LINE_AA)
    # long afternoon shadow across it all
    m_=np.zeros((H,W),np.float32);cv2.fillPoly(m_,[np.array([(-10,620),(260,842),(700,842),(1100,1090),(-10,1090)],np.int32)],1.,cv2.LINE_AA);k=cv2.GaussianBlur(m_,(0,0),5)[...,None]*.34;im[:]=im*(1-k)+cv('#2a2440')*k
    im=cv2.GaussianBlur(im,(0,0),1.5);b=Blatt(lw=0)
    b.fill([(1352,-10,1),(1366,-10,1),(1372,846,1),(1392,872,1),(1326,872,1),(1346,846,1)],'#16262e',line=0);b.fill([(1360,-10,1),(1366,-10,1),(1372,846,1),(1378,872,1),(1362,872,1)],'#3f6a70',line=0)
    b.fill([(1490,880,1),(1490,800),(1500,770),(1530,756),(1560,770),(1570,800),(1570,880,1),(1584,896,1),(1476,896,1)],'#e8b93a',line=0,sh=[([(1536,740,1),(1600,740,1),(1600,900,1),(1540,900,1)],'#a8741c')]);b.oval(1530,818,22,22,'#b98420');b.oval(1478,814,16,18,'#d0a030');b.oval(1582,814,16,18,'#8f6414')
    busch(b,[(1870,40,200,.1),(1720,-30,150,.12),(1900,220,120,.0)],15);im=auf(np.clip(im,0,255).astype(np.uint8),cv2.GaussianBlur(b.a,(0,0),1.1)).astype(np.float32);im+=(rausch(3,1)*.8+rausch(18,2)*1.4)[...,None];return np.clip(im,0,255).astype(np.uint8)
def laeden_eis():
    from buehne import eis
    im=eis(laeden());b=Blatt(lw=0);r=random.Random(19)
    def schnee(x0,x1,y,h): b.fill([(x0,y+6,1),*[(x0+(x1-x0)*i/9.,y-h*(.6+.5*r.random())) for i in range(10)],(x1,y+6,1)],'#f4fcff',line=0,sh=[([(x0,y-h*.2,1),(x1,y-h*.1,1),(x1,y+20,1),(x0,y+20,1)],'#bfe0f0')])
    def zapf(x0,x1,y,l,n):
        for i in range(n): x=x0+(x1-x0)*(i+.5)/n;w=(x1-x0)/n*.42;q=l*r.uniform(.4,1.2);b.fill([(x-w,y,1),(x+w*.1,y+q,1),(x+w,y,1)],'#e2f5fc',line=0,sh=[([(x+w*.1,y+q,1),(x,y,1),(x+w,y,1)],'#8cc6e2')])
    schnee(-10,1250,320,26);[schnee(x-28,x+208,246,20) for x in(70,370,690,980)];zapf(-10,1240,350,46,26);zapf(6,688,478,70,22);zapf(720,1232,412,60,17);[zapf(x-20,x+200,264,40,7) for x in(70,370,690,980)];schnee(1488,1572,768,20);schnee(20,690,356,16)
    b.fill([(-10,868,1),(420,850),(980,864),(1500,846),(1930,868,1),(1930,1090,1),(-10,1090,1)],'#bfe2ee',line=0,a=130);[b.fill([(x,y,1),(x+w*.5,y-w*.03),(x+w,y,1),(x+w*.5,y+w*.04)],'#f4fcff',line=0,a=200) for x,y,w in((60,934,400),(760,1014,520),(1420,926,380))]
    return auf(im,cv2.GaussianBlur(b.a,(0,0),1.5))
if __name__=='__main__': cv2.imwrite('/tmp/la.jpg',np.vstack([laeden(),laeden_eis()])[...,::-1],[1,90])
