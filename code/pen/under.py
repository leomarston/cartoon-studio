"""under.py: the first picture in the new hand. Under the sofa, afternoon. Two on a lost remote control, one biscuit"""
from pen import *
BR='#5E463A'
def place():
    A=Water('#F7F0DF',5);R=random.Random(4)
    VX,VY=1240,430;FL=628                                         # where the boards run to; where the wall stands
    # wall: thin yellow, thinner where the window shines on it
    wall=[(-20,-20,0),(1940,-20,0),(1940,FL,0),(-20,FL,0)]
    A.wash(wall,'#EADFB4',.75,.40,0,size=420);A.wash(wall,'#D3C79A',.5,.5,0,size=600,fade=(0,300,1100,200));A.wash([(1500,-20,0),(1940,-20,0),(1940,FL,0),(1640,FL,0)],'#C4B08C',.5,.4,.2)
    sk=[(-20,548,0),(1940,560,0),(1940,FL+8,0),(-20,FL-4,0)];A.flat(sk,'#EDE6D2',.9);A.wash([(-20,600,0),(1940,608,0),(1940,FL+8,0),(-20,FL-4,0)],'#B9A98C',.7,.4)
    # floor
    fl=[(-20,FL-4,0),(1940,FL+8,0),(1940,1100,0),(-20,1100,0)];A.wash(fl,'#E6C79C',.95,.25,.2,size=300);A.wash(fl,'#C99A74',.50,.6,0,size=200,fade=(200,1080,900,560));A.wash([(-20,FL-4,0),(1940,FL+8,0),(1940,FL+30,0),(-20,FL+16,0)],'#A07860',.6,.3,0,soft=3)
    B=[];x0=[-2600,-1900,-1300,-800,-380,-20,300,600,880,1150,1420,1700,2000,2340,2760,3300,4000]
    pt=lambda x,y:(VX+(x-VX)*(y-VY)/(1080-VY),y)
    for i,(a,b) in enumerate(zip(x0,x0[1:])):
        y=FL;cuts=[FL]+sorted(R.uniform(FL+40,1050) for _ in range(R.choice((1,2,2))))+[1100]
        for y0,y1 in zip(cuts,cuts[1:]):
            q=[(*pt(a,y0),0),(*pt(b,y0),0),(*pt(b,y1),0),(*pt(a,y1),0)];B.append((a,b,y0,y1));R.random()<.55 and A.wash(q,R.choice(('#D0A078','#DDB287','#BE8C6A')),R.uniform(.25,.6),.4,.35,size=90)
    # the sun has come through the window and lies on the boards: there the paper is let through
    for q in([(980,690),(1290,694),(1000,880),(600,872)],[(1345,696),(1600,700),(1440,890),(1070,884)]): A.flat([(x,y,0) for x,y in q],'#FBF0CF',.72,1.2)
    # radiator
    for i in range(9):
        x=250+i*62;p=[(x,214),(x+10,196),(x+40,196),(x+50,214),(x+50,520),(x+40,536),(x+10,536),(x,520)];A.flat(p,'#E9E3D3',.95);A.wash([(x+30,204,0),(x+50,214,0),(x+50,520,0),(x+30,530,0)],'#A7A395',.75,.3,.2);A.wash([(x,470,0),(x+50,470,0),(x+50,530,0),(x,530,0)],'#B8A88C',.5,.4,0)
    A.wash([(238,540,0),(820,540,0),(850,FL,0),(210,FL,0)],'#8D7A66',.45,.5,0,soft=8)
    def lines(c):
        I=Pen(c,2.4,3);L=lambda P,w=2.4,a=.85,e=(.3,.3),**k:I.line(P,w,e,BR,a=a,wob=1.1,var=.22,**k)
        # small sprigs on the wallpaper, not everywhere: the hand got bored
        for r in range(6):
            for k in range(19):
                x=30+k*112+(r%2)*56;y=36+r*92
                if y>520 or (230<x<830 and y>160) or R.random()<.22: continue
                L([(x-7,y+12),(x-2,y+3),(x+2,y-8)],1.8,.45);L([(x-1,y),(x+9,y-3)],1.7,.42);L([(x-3,y+6),(x-11,y+1)],1.7,.42)
        L([(-10,548,0),(330,551),(900,554)],2.4);L([(925,554),(1326,557)],2.4);L([(-10,560),(240,562)],1.7,.5);L([(-10,FL-3),(420,FL-2),(1300,FL+3)],2.8,.95);L([(840,566),(1310,569)],1.7,.5)
        for a,b,y0,y1 in B:
            if y0<FL+1 or R.random()<.9:
                P,Q=pt(b,y0),pt(b,y1);g=R.uniform(0,.16);L([(P[0]+(Q[0]-P[0])*g,P[1]+(Q[1]-P[1])*g),((P[0]+Q[0])/2,(P[1]+Q[1])/2),Q],2.2+1.2*(y1-FL)/450,.8)
            if y0>FL: L([pt(a,y0),pt(b,y0)],2.6,.8)
            for _ in range(R.choice((0,1,1,2))):                   # grain
                x=R.uniform(a+20,b-20);yy=R.uniform(y0,y1);P=pt(x,yy);Q=pt(x+R.uniform(-8,8),yy+(yy-VY)*R.uniform(.05,.16));L([P,Q],1.8,.42)
        for i in range(9):
            x=250+i*62;L([(x+1,300),(x,214),(x+10,197),(x+40,196),(x+50,214),(x+50,520),(x+40,536),(x+10,536),(x,520),(x,340)],2.4,.9);L([(x+31,226),(x+31,470+R.uniform(-60,30))],1.7,.45)
        L([(232,252,0),(250,252,0)],7,.9,(1,1));L([(806,500),(846,500),(858,512),(858,560)],6,.8,(1,.8));L([(836,484),(856,470),(882,474),(884,496),(862,508),(838,502),(836,484)],2.4)
        # crumbs, a bent hairpin, half a peanut
        for _ in range(16): x,y=R.uniform(900,1850),R.uniform(740,1040);L([(x,y),(x+R.uniform(4,9),y+2)],3.4,.6,(.9,.6))
        L([(352,1006),(420,985),(486,973),(494,981),(470,992),(440,997),(420,1010),(396,1012),(366,1026)],4.,.9,(.9,.9))
    A.I=over(np.clip(A.I,0,255),lines).astype(np.float32)
    # slipper, somebody's. As big as a car
    sl=[(1330,640),(1322,560),(1372,500),(1470,470),(1560,440),(1650,404),(1760,400),(1850,430),(1885,500),(1892,590),(1880,650,0),(1340,664,0)];A.flat(sl,'#EFE3CC',1.);A.wash(sl,'#A8635A',.95,.28,.3,size=160)
    A.wash([(1560,446),(1650,410),(1760,404),(1850,434),(1870,476),(1760,456),(1640,470)],'#59434A',.9,.3,.2);so=[(1322,634),(1600,640),(1896,628),(1900,668),(1600,690),(1330,680)];A.flat(so,'#E2D2AE',1.);A.wash(so,'#A98C62',.6,.4,.3);A.wash([(1290,672),(1600,690),(1960,668),(1960,700),(1600,722),(1280,706)],'#7E5B4E',.7,.3,0,soft=5)
    def lines2(c):
        I=Pen(c,2.4,3);L=lambda P,w=2.4,a=.85,e=(.3,.3),**k:I.line(P,w,e,BR,a=a,wob=1.1,var=.22,**k)
        L(sl[:-1],3.);L(so,2.8,closed=True);L([(1470,470),(1560,470),(1640,488),(1760,470),(1868,478)],2.4);L([(1560,446),(1600,470)],2.2,.6)
        for i in range(12): x=1350+i*46;L([(x,650-(i%3)),(x+22,651)],2.,.6,(.8,.8))
        for q in([(1390,560),(1440,520),(1520,494)],[(1420,600),(1500,560),(1620,530)],[(1500,625),(1600,590),(1740,560),(1870,560)],[(1400,520),(1440,570),(1460,630)],[(1500,478),(1550,540),(1572,634)],[(1650,490),(1690,560),(1700,634)],[(1790,476),(1812,560),(1812,630)]): L(q,2.,.42)
    return over(A.out(),lines2)
def faded(b):
    """what stands behind the figures is paler than one thinks it has to be"""
    f=b.astype(np.float32);g=f@np.array([.114,.587,.299],np.float32);f=f*.70+g[...,None]*.30;return np.clip(f*.80+np.array([226,238,244],np.float32)*.20,0,255).astype(np.uint8)
def sofa(bg):
    """over them: the underside of the sofa, dark, torn; its foot. The frame everything is seen through"""
    A=Water('#FFFFFF',8);top=[(-20,-20,0),(1940,-20,0),(1940,70),(1840,84),(1700,96,0),(1690,150),(1668,196,0),(1650,150),(1640,104,0),(1420,92),(1180,104),(980,92),(930,120,0),(900,104),(640,96),(420,110),(200,100),(-20,112,0)];foot=[(40,60,0),(226,60,0),(214,250),(196,560),(186,800,0),(74,804,0),(62,560),(48,250)];pad=[(64,800,0),(196,798,0),(200,836),(132,850),(62,838)]
    m=np.zeros((H,W),np.float32)
    for P,c_,k in((top,'#5C4348',1.),(foot,'#6E4A3E',1.),(pad,'#7E7A74',1.)): q=A.mask(P,.8);m=np.maximum(m,q);A.flat(P,c_,k);A.wash(P,'#A08C96',.7,.6,.35,size=170)
    A.wash([(40,60,0),(110,60,0),(104,800,0),(74,804,0),(62,560),(48,250)],'#8A6E72',.8,.3,0,soft=4);A.wash([(-20,-20,0),(1940,-20,0),(1940,40,0),(-20,54,0)],'#6A5866',.9,.4,0,soft=12)
    al=m[...,None];out=np.clip(bg*(1-al)+A.out()*al,0,255).astype(np.uint8)
    def lines(c):
        I=Pen(c,3.,9);L=lambda P,w=3.,a=.95,e=(.4,.4),cl=False:I.line(P,w,e,'#2E2126',closed=cl,a=a,wob=.9,var=.22)
        L([p if len(p)>2 else p for p in top[2:]]);L([(226,104,0),(214,250),(196,560),(186,800)]);L([(48,108),(62,560),(74,804)]);L(pad,cl=True);L([(108,130),(114,420),(118,560)],2.,.5);L([(170,140),(164,330)],2.,.45)
        R=random.Random(2)
        for i in range(26): x=260+i*64+R.uniform(-12,12);L([(x,70),(x+14,72)],3.2,.7,(.9,.9))
        L([(1668,196),(1674,214),(1666,232)],1.8,.8);L([(930,120),(926,150),(934,168)],1.8,.8);L([(1650,150),(1642,168)],1.6,.7)
    return over(out,lines)
if __name__=='__main__':
    b=place();cv2.imwrite('/home/claude/test/under_bg.png',b);cv2.imwrite('/tmp/u.jpg',sofa(b),[1,92])
