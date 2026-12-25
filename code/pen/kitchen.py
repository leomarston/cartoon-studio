"""kitchen.py: the second place. The kitchen from below, evening, blue tiles. Somebody was in a hurry this morning"""
from under import *
HZ=596
def kitchen():
    A=Water('#F2F1E6',21);R=random.Random(9);VX,VY=700,380;pt=lambda x,y:(VX+(x-VX)*(y-VY)/(1080-VY),y)
    A.wash([(-20,-20,0),(1940,-20,0),(1940,HZ,0),(-20,HZ,0)],'#C9D3C4',.8,.35,0,size=420);A.wash([(-20,-20,0),(700,-20,0),(420,HZ,0),(-20,HZ,0)],'#8FA6A8',.5,.5,.2)
    fl=[(-20,HZ,0),(1940,HZ,0),(1940,1100,0),(-20,1100,0)];A.wash(fl,'#E5DFC8',.7,.3,0)
    rows=[HZ+4,620,652,696,756,838,950,1104];xs=[-3300+i*330 for i in range(30)];T_=[]
    for r,(y0,y1) in enumerate(zip(rows,rows[1:])):
        for i,(a,b) in enumerate(zip(xs,xs[1:])):
            q=[(*pt(a,y0),0),(*pt(b,y0),0),(*pt(b,y1),0),(*pt(a,y1),0)]
            if q[1][0]<-40 and q[2][0]<-40 or q[0][0]>1960 and q[3][0]>1960: continue
            T_.append(q)
            if (i+r)%2: A.wash(q,R.choice(('#7E9FA6','#88A9AC','#769599')),R.uniform(.62,.9),.35,.35,size=130)
            elif R.random()<.4: A.wash(q,'#D8CDAE',R.uniform(.2,.5),.4,.25,size=110)
    # light from the hall lies across the floor, warm
    A.flat([(1940,700,0),(1940,900,0),(620,1000,0),(420,1100,0),(-20,1100,0),(300,930,0)],'#F7E7B8',.38,1.)
    # cupboards: doors far above, one hangs. Under them the dark gap where everything ends up
    A.flat([(330,-20,0),(1330,-20,0),(1330,500,0),(330,500,0)],'#DCCFAE',1.);A.wash([(330,-20,0),(1330,-20,0),(1330,500,0),(330,500,0)],'#C99F6E',.75,.35,.25,size=260)
    A.flat([(352,500,0),(1312,500,0),(1312,HZ-2,0),(352,HZ-2,0)],'#5B5658',1.);A.wash([(352,500,0),(1312,500,0),(1312,560,0),(352,556,0)],'#6E6468',.9,.3,0,soft=5)
    D=[(352,664),(684,996),(1016,1312)]
    for i,(a,b) in enumerate(D):
        k=[(a,-20,0),(b-6,-20,0),(b-6+(6 if i==1 else 0),482+(12 if i==1 else 0),0),(a,482,0)];A.wash(k,'#B98A5C',.45,.5,.45,size=200);A.wash([(a+44,-20,0),(b-50,-20,0),(b-50,430,0),(a+44,430,0)],'#A97B50',.4,.5,.5,size=170)
    # fridge, right
    fr=[(1400,-20,0),(1960,-20,0),(1960,566,0),(1408,560,0)];A.flat(fr,'#ECE9DC',1.);A.wash(fr,'#B9C4BF',.6,.4,.3);A.wash([(1400,-20,0),(1462,-20,0),(1466,560,0),(1408,560,0)],'#7F8F92',.65,.3,.2);A.flat([(1424,562,0),(1960,568,0),(1960,HZ+4,0),(1430,HZ,0)],'#47444A',1.)
    A.wash([(1380,HZ-4),(1960,HZ+2,0),(1960,HZ+40,0),(1400,HZ+34)],'#7F8C90',.8,.3,.3);A.wash([(330,HZ-6),(1320,HZ-6),(1330,HZ+26),(320,HZ+26)],'#7F8C90',.8,.3,.3)
    def lines(c):
        I=Pen(c,2.4,5);BRN='#4F4A4C';L=lambda P,w=2.4,a=.85,e=(.3,.3),**k:I.line(P,w,e,BRN,a=a,wob=1.1,var=.22,**k)
        for q in T_:
            if R.random()<.95: L([q[1][:2],q[2][:2]],2.1,.62)
            if R.random()<.95: L([q[3][:2],q[2][:2]],2.1,.62)
        for i in range(7): x=R.uniform(60,1700);y=R.uniform(760,1040);L([(x,y),(x+R.uniform(20,60),y+R.uniform(-14,16)),(x+R.uniform(50,90),y+R.uniform(-6,26))],1.7,.5)
        L([(334,-10),(332,498,0),(1330,500,0),(1330,-10)],3.);L([(352,502),(352,HZ-2)],2.6);L([(1312,502),(1312,HZ-2)],2.6);L([(-10,HZ),(340,HZ+1)],2.8,.9);L([(1318,HZ),(1420,HZ)],2.8,.9)
        for i,(a,b) in enumerate(D):
            z=12 if i==1 else 0;L([(a,-10),(a,482,0),(b-6,482+z,0),(b-6,-10)],2.6);L([(a+44,-10),(a+44,430,0),(b-50,430+z*.8,0),(b-50,-10)],2.2,.7);kx=b-28 if i!=2 else a+22;L([(kx-7,212),(kx,203),(kx+8,211),(kx+1,220),(kx-7,212)],2.6)
        for _ in range(16): x=R.uniform(370,1290);y=R.uniform(10,440);L([(x,y),(x+R.uniform(-3,3),y+R.uniform(20,60))],1.6,.35)
        L([(1400,-10),(1408,560,0),(1960,566,0)],3.);L([(1462,-10),(1466,560)],2.,.6);L([(1470,120),(1960,122)],2.4,.7);L([(1500,170),(1504,330),(1518,334),(1520,170)],2.6);[L([(1450+i*58,574),(1488+i*58,575)],3.,.8,(.8,.8)) for i in range(9)]
        # a drawing held by a magnet; a list nobody has crossed anything off
        L([(1610,190,0),(1762,176,0),(1774,372,0),(1622,384,0),(1610,190,0)],2.4);[L([(1636,232+i*30),(1636+R.uniform(60,104),228+i*30)],1.8,.6) for i in range(5)];L([(1684,176),(1696,166),(1706,178),(1694,188),(1684,176)],3.)
        # a sock, a teaspoon in the gap, dust
        L([(470,574),(520,566),(556,570),(566,580),(552,588),(520,582),(470,582)],2.6,.9);[L([(700+i*26,580+R.uniform(-4,6)),(712+i*26,584)],2.2,.7) for i in range(6)]
    b=over(A.out(),lines);return b
def chair(bg):
    """in front, dark: a chair one only knows the legs of"""
    A=Water('#FFFFFF',31);m=np.zeros((H,W),np.float32);L_=[[(1716,-20,0),(1810,-20,0),(1792,500),(1780,1004,0),(1722,1006,0),(1722,480)],[(-20,150,0),(1940,96,0),(1940,150,0),(-20,212,0)]][:1]
    for P in L_: q=A.mask(P,.8);m=np.maximum(m,q);A.flat(P,'#5A4240',1.);A.wash(P,'#8A7478',.7,.6,.35,size=170);A.wash([(1716,-20,0),(1748,-20,0),(1746,1006,0),(1722,1006,0),(1722,480)],'#7A6468',.8,.3,0,soft=3)
    al=m[...,None];out=np.clip(bg*(1-al)+A.out()*al,0,255).astype(np.uint8)
    def lines(c):
        I=Pen(c,3.,9);L=lambda P,w=3.,a=.95,e=(.4,.4),cl=False:I.line(P,w,e,'#2E2126',closed=cl,a=a,wob=.9,var=.22);L([(1716,-10),(1722,480),(1722,1006,0),(1780,1004,0),(1792,500),(1810,-10)]);L([(1770,40),(1764,400),(1758,620)],2.,.5);L([(1738,300),(1742,520)],1.8,.4)
    return over(out,lines)
if __name__=='__main__':
    b=faded(kitchen());cv2.imwrite('/home/claude/test/kitchen_bg.png',b);b=chair(b);cv2.imwrite('/home/claude/test/kitchen_full.png',b);cv2.imwrite('/tmp/k.jpg',b,[1,92])
