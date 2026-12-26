"""orte.py: the places. The street by the glass house, the pavement from an ant's height, the roofs. python3 orte.py -> /tmp/orte.jpg"""
from grund2 import *
from lennon import JA,JAS,WE,WES
def strasse():
    im=np.zeros((H,W,3),np.float32);im[:]=cv('#0a2a2c');X=[-60,190,440,690,940,1190,1440,1690,1960];Y=[-200,40,300,560,820];r=random.Random(4);g=7
    for i in range(8):
        for j in range(4): P=[(X[i]+g,Y[j]+g),(X[i+1]-g,Y[j]+g),(X[i+1]-g,Y[j+1]-g),(X[i]+g,Y[j+1]-g)];flaeche(im,P,('#8ff0e2','#74dcd3','#9af2e2')[(i+j)%3],('#3a9da2','#2b8b93','#45abac')[(i*2+j)%3],66,.18,10+i*3+j,110)
    m=np.zeros((H,W),np.float32)
    for x,w in((420,90),(560,40),(1290,120)): cv2.fillPoly(m,[np.array([(x,-10),(x+w,-10),(x+w-280,900),(x-280,900)],np.int32)],1.,cv2.LINE_AA)
    k=cv2.GaussianBlur(m,(0,0),4)[...,None]*.17;im[:]=im*(1-k)+cv('#e4fff6')*k
    flaeche(im,[(-10,-10),(150,-10),(150,900),(-10,900)],'#cfdccb','#86a397',90,.12,33,140)
    # pavement: three rows of slabs
    flaeche(im,[(-10,842),(1930,842),(1930,1090),(-10,1090)],'#a9a690','#6d6c64',90,.10,51,90)
    for y,t in((842,5),(900,4),(986,5)): cv2.line(im,(0,y),(1920,y),tuple(float(v) for v in cv('#4b4c4a')),t,cv2.LINE_AA)
    for a,b_,n,o in((842,900,9,0),(900,986,7,110),(986,1080,5,40)):
        for i in range(-1,n+1): x=o+i*1920/n;q=(a-560)/280.;q2=(b_-560)/280.;cv2.line(im,(int(960+(x-960)*1.),a),(int(960+(x-960)*q2/q),b_),tuple(float(v) for v in cv('#4b4c4a')),4,cv2.LINE_AA)
    im=cv2.GaussianBlur(im,(0,0),1.4);b=Blatt(lw=0);busch(b,[(60,700,190,.06),(260,760,130,.18),(120,520,130,.16),(400,800,90,.12)],5);busch(b,[(1820,560,230,-.02),(1640,720,170,.10),(1500,800,100,.18),(1900,800,200,-.1),(1700,520,90,.26)],8)
    b.fill([(-20,820,1),(470,826,1),(480,862,1),(-20,866,1)],'#0b1410',line=0);b.fill([(1410,826,1),(1940,820,1),(1940,866,1),(1400,862,1)],'#0b1410',line=0);im=auf(np.clip(im,0,255).astype(np.uint8),cv2.GaussianBlur(b.a,(0,0),1.1)).astype(np.float32);im+=(rausch(3,1)*.8+rausch(18,2)*1.2)[...,None];return np.clip(im,0,255).astype(np.uint8)
def boden():
    """where an ant lives. What's far away melts"""
    im=np.zeros((H,W,3),np.float32);flaeche(im,[(-10,-10),(1930,-10),(1930,560),(-10,560)],'#4fb0ab','#12362c',90,.30,61,170);b=Blatt(lw=0);r=random.Random(3)
    for i in range(46): x,y,R=r.uniform(-60,1980),r.uniform(330,560),r.uniform(50,120);b.oval(x,y,R,R*.9,r.choice(('#0c2a18','#154324','#1f5c2a','#0a1d14','#2f7a34')))
    im=auf(np.clip(im,0,255).astype(np.uint8),b.a);im=cv2.GaussianBlur(im,(0,0),30).astype(np.float32)
    flaeche(im,[(-10,560),(1930,560),(1930,1090),(-10,1090)],'#b7b196','#807c6c',90,.14,71,150);t=np.zeros((H,W),np.uint8);cv2.rectangle(t,(0,566),(W,H),255,-1);g=np.random.default_rng(2).normal(0,1,(H,W)).astype(np.float32);p=(np.linspace(.4,2.4,H-566)[:,None]);sp=cv2.GaussianBlur(g,(0,0),2.2)*9+cv2.GaussianBlur(g,(0,0),7)*26;im[566:]+=(sp[566:]*p)[...,None]
    cv2.fillPoly(im,[np.array([(-10,560),(1930,560),(1930,584),(-10,588)],np.int32)],tuple(float(v) for v in cv('#5d5b50')),cv2.LINE_AA);cv2.fillPoly(im,[np.array([(1180,584),(1250,584),(1560,1090),(1330,1090)],np.int32)],tuple(float(v) for v in cv('#38372f')),cv2.LINE_AA);cv2.fillPoly(im,[np.array([(1180,584),(1196,584),(1392,1090),(1330,1090)],np.int32)],tuple(float(v) for v in cv('#d3cdb0')),cv2.LINE_AA)
    im=cv2.GaussianBlur(np.clip(im,0,255).astype(np.uint8),(0,0),1.3);b=Blatt(lw=0)
    for i in range(30): x=r.uniform(1230,1470);y=700+(x-1230)*1.3+r.uniform(-60,60);h=r.uniform(120,330);d=r.uniform(-90,90);b.fill([(x-8,y,1),(x+d*.4-5,y-h*.6),(x+d,y-h,1),(x+d*.4+7,y-h*.55),(x+9,y,1)],r.choice(('#1f5c2a','#2f7a34','#4f9a35','#184a22')),line=0)
    return auf(im,cv2.GaussianBlur(b.a,(0,0),.9))
def dinge(b):
    """a bottle cap, a can on its side, a leaf. No words on anything"""
    b.fill([(110,800,1),(600,822,1),(900,850),(700,890),(260,884)],'#5c5a4e',line=0,a=170);b.fill([(1560,984,1),(1860,984,1),(1960,1004),(1700,1016),(1570,1004)],'#4d4a3e',line=0,a=170)
    b.fill([(130,470),(210,420),(560,400),(640,450),(660,620),(620,770),(560,830),(220,860),(130,800),(100,640)],'#d8443a',1.1,sh=[([(90,690,1),(660,640,1),(680,900,1),(90,900,1)],'#93272c'),([(140,500,1),(640,470,1),(644,520,1),(120,556,1)],'#f7f0e4'),([(120,470,1),(640,430,1),(640,446,1),(120,490,1)],'#ff9d86')]);b.fill([(560,398),(640,440),(672,620),(630,780),(556,834),(520,760),(506,610),(520,450)],'#c3c8d2',1.1,sh=[([(500,640,1),(690,600,1),(690,860,1),(500,860,1)],'#7b8092')]);b.fill([(566,430),(622,470),(646,620),(612,760),(562,800),(536,730),(526,610),(536,480)],'#9aa1b0',.9);b.fill([(560,560),(600,570),(610,630),(590,680),(556,660),(546,610)],'#3a3f4e',.9)
    b.fill([(1560,912),(1640,884),(1790,884),(1862,916),(1866,960,1),(1852,992,1),(1574,994,1),(1558,960,1)],'#e8b93a',1.1,sh=[([(1550,950,1),(1700,960,1),(1880,930,1),(1880,1010,1),(1550,1010,1)],'#a87a1c')]);[b.line([(1572+i*24,944-abs(i-6)*-.4),(1574+i*24,992)],.8,ends=(1,1)) for i in range(12)];b.line([(1562,930),(1640,952),(1790,952),(1862,930)],.9,ends=(1,1))
def himmel():
    B=np.zeros((H,W,3),np.float32);flaeche(B,[(-10,-10),(1930,-10),(1930,1090),(-10,1090)],'#2f93a6','#ffe3a8',90,.035,81,240);b=Blatt(lw=0);r=random.Random(6)
    for x,y,w in((300,250,520),(1560,200,640),(1000,120,420),(120,560,560),(1800,540,520)):
        for i in range(16): a=r.uniform(-.5,.5);b.oval(x+a*w,y-(.25-a*a)*w*.34*r.uniform(.3,1.2),w*.10*r.uniform(.6,1.2),w*.065*r.uniform(.6,1.2),r.choice(('#dff3e6','#cfe9df','#f4fbee')))
    B=auf(np.clip(B,0,255).astype(np.uint8),cv2.GaussianBlur(b.a,(0,0),5)).astype(np.float32);b=Blatt(lw=0)
    for i in range(26): x=i*78-40;h=r.uniform(60,220);b.fill([(x,1090,1),(x,900-h,1),(x+r.uniform(50,90),900-h,1),(x+90,1090,1)],r.choice(('#7fb3ae','#8dbcb2','#73a8a8')),line=0)
    B=auf(np.clip(B,0,255).astype(np.uint8),cv2.GaussianBlur(b.a,(0,0),2)).astype(np.float32);B+=(rausch(3,1)*.8+rausch(18,2)*1.2)[...,None];return np.clip(B,0,255).astype(np.uint8)
def daecher():
    """the roofs in front of him, as a layer"""
    b=Blatt(lw=0);r=random.Random(12)
    def haus(x,y,w,c,d,f,sp=34,sh=44):
        b.fill([(x,y,1),(x+w,y,1),(x+w,1100,1),(x,1100,1)],c,line=0);b.fill([(x+w*.74,y,1),(x+w,y,1),(x+w,1100,1),(x+w*.74,1100,1)],d,line=0);b.fill([(x-8,y-14,1),(x+w+8,y-14,1),(x+w+8,y+8,1),(x-8,y+8,1)],d,line=0)
        for yy in np.arange(y+30,1090,sh):
            for xx in np.arange(x+16,x+w-20,sp): b.fill([(xx,yy,1),(xx+sp*.55,yy,1),(xx+sp*.55,yy+sh*.55,1),(xx,yy+sh*.55,1)],r.choice(f),line=0)
    F1=('#2d5a68','#2d5a68','#397080','#ffd98a');F2=('#7fe0d6','#4fb0b4','#3a9098','#a8f0e2');F3=('#3a2f3c','#4a3a44','#ffcf7a')
    haus(-30,820,240,'#8a6a5c','#5f4746',F3);haus(1640,760,310,'#6f8a86','#4a6464',F1,40,50);haus(190,900,260,'#5d7f84','#3d5a62',F1);haus(1430,880,230,'#a07860','#6e5048',F3);haus(430,960,300,'#7d9a8e','#557068',F2,44,40);haus(1130,960,320,'#4f747c','#35525c',F2,46,42);haus(720,1010,420,'#8f7466','#61504c',F3,38,40)
    for x,y in((1700,700),(300,850)): b.fill([(x,y,1),(x+60,y,1),(x+60,y+60,1),(x,y+60,1)],'#5a4a48',line=0);b.fill([(x-8,y,1),(x+30,y-28,1),(x+68,y,1)],'#443838',line=0)
    b.fill([(1500,780,1),(1504,780,1),(1504,880,1),(1500,880,1)],'#2a2a30',line=0);return cv2.GaussianBlur(b.a,(0,0),1.1)
def wolken(dx=0.):
    b=Blatt(lw=0);r=random.Random(21)
    for x,y,w in((260+dx,760,620),(1660+dx*1.4,690,600),(1010+dx*.8,980,900)):
        for i in range(22): a=r.uniform(-.5,.5);b.oval(x+a*w,y-(.25-a*a)*w*.30*r.uniform(.2,1.1),w*.10*r.uniform(.7,1.2),w*.06*r.uniform(.7,1.2),r.choice(('#fffaf0','#f3f4ea','#e6efe6')))
    return cv2.GaussianBlur(b.a,(0,0),4.)
if __name__=='__main__':
    b=Blatt(lw=3.3);dinge(b);d=auf(boden(),b.a);g=auf(auf(himmel(),daecher()),wolken());L=[cv2.resize(x,(960,540),interpolation=3) for x in(strasse(),d,g)];L.append(L[0]*0);cv2.imwrite('/tmp/orte.jpg',np.vstack([np.hstack(L[:2]),np.hstack(L[2:])])[...,::-1],[1,92])
