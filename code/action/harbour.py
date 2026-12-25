"""The harbour at night. Flat cut shapes, one teal, light comes from high right through mist.
Layers are drawn once (W wide) and slide at their own speed."""
import random
from ink import *
W=3500; H=1400
B=dict(top='#17343c', sky='#28525a', low='#6d9c94', moon='#c9dccb', cloud='#1f444c', far='#4a7b79', far2='#3b6869', mid='#214349', mid_l='#2e585d', mid_d='#152d33',
       ground='#3b686a', ground_l='#7eaaa0', ground_d='#234a50', water='#1b3d45', water_l='#7fae9f', front='#0b1418', front_l='#16282e', win='#d9c98a')

def grad(p, pts, cols, rect, pos=None):
    sh=skia.GradientShader.MakeLinear([skia.Point(*pts[0]),skia.Point(*pts[1])],[col(c) if isinstance(c,str) else c for c in cols],pos)
    p.c.drawRect(skia.Rect.MakeXYWH(*rect), skia.Paint(Shader=sh,AntiAlias=True))

def dry(p, box, c, n, ang, L=(80,360), w=(2,9), a=.10, seed=1, clip=None):
    """dry-brush: long thin cut strokes in one direction, so a flat plane looks painted"""
    r=random.Random(seed); ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang)); x0,y0,x1,y1=box
    for _ in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1); l=r.uniform(*L); h=r.uniform(*w)/2; dx,dy=ca*l/2,sa*l/2; nx,ny=-sa*h,ca*h; k=r.uniform(-.3,.3)
        p.fill([(np.array([[x-dx,y-dy],[x+nx+k*dx,y+ny+k*dy],[x+dx,y+dy],[x-nx-k*dx,y-ny-k*dy]]),True)], c, a*r.uniform(.4,1), clip=clip)

def R(x,y,w,h): return f"M {x},{y} L {x+w},{y} L {x+w},{y+h} L {x},{y+h} Z"

def sky():
    p=Pen(W,H,B['sky'])
    grad(p,((0,0),(0,760)),(B['top'],B['sky'],B['low']),(0,0,W,H),[0,.5,1])
    dry(p,(0,0,W,520),B['top'],260,-14,(200,900),(6,40),.16,3); dry(p,(0,380,W,760),B['moon'],160,-6,(200,900),(4,26),.10,4)
    # moon, cut by a cloud
    c=(1980,250); q=[(np.array([[c[0]+170*math.cos(a)*1.0,c[1]+170*math.sin(a)] for a in np.linspace(0,2*math.pi,23)[:-1]]),True)]
    p.fill(q,B['moon'],.95)
    for s_,al in (("M 1420,402 L 1700,340 L 1900,366 L 2120,322 L 2420,366 L 2900,312 L 2700,392 L 2340,420 L 2060,404 L 1760,446 Z",1),
                  ("M -40,210 L 300,150 L 620,190 L 980,140 L 1300,176 L 1060,226 L 700,250 L 300,238 Z",1),("M 300,420 L 700,360 L 1080,400 L 1420,372 L 1180,430 L 760,452 Z",.7),("M 2500,470 L 2860,420 L 3240,450 L 3240,520 L 2800,510 Z",.7)):
        p.fill(s_,B['cloud'],al)
    return p

def crane(p,x,y,k,c,flip=1,dash=None):
    with p.push(x,y,k*flip,k):
        for q in ("M -70,0 L -40,-420 L -24,-420 L -48,0 Z","M 70,0 L 40,-420 L 24,-420 L 48,0 Z","M -58,-150 L 58,-180 L 58,-168 L -58,-138 Z","M -50,-290 L 50,-262 L 50,-250 L -50,-278 Z",
                  "M -60,-420 L 64,-420 L 70,-500 L -50,-520 Z","M -220,-470 L 40,-500 L 560,-640 L 562,-628 L 40,-470 L -220,-446 Z","M 0,-500 L 16,-640 L 30,-640 L 34,-500 Z","M 20,-640 L 560,-636 L 24,-628 Z","M 18,-640 L -214,-470 L 28,-630 Z"): p.fill(q,c)
        p.fill("M 470,-616 L 476,-616 L 476,-330 L 470,-330 Z",c); p.fill("M 456,-330 L 490,-330 L 496,-290 L 474,-276 L 452,-290 Z",c)

def far():
    p=Pen(W,H,None)
    p.fill("M 0,640 L 180,640 L 180,600 L 420,600 L 420,560 L 500,560 L 500,610 L 900,610 L 900,640 L 1300,640 L 1300,590 L 1500,590 L 1500,630 L 2100,630 L 2100,580 L 2360,580 L 2360,640 L 3500,640 L 3500,800 L 0,800 Z",B['far'])
    crane(p,360,700,.62,B['far']); crane(p,1130,700,.8,B['far'],-1); crane(p,2700,700,.7,B['far'])
    # ship
    p.fill("M 1440,700 L 1480,560 L 1620,566 L 1630,470 L 1760,476 L 1762,420 L 1800,420 L 1804,478 L 1850,480 L 1856,572 L 2240,590 L 2340,546 L 2290,700 Z",B['far2'])
    for x in (1650,1680,1710,1740,1790,1820): p.fill(R(x,500,12,10),B['win'],.8)
    p.fill("M 0,700 L 3500,700 L 3500,860 L 0,860 Z",B['water'])
    r=random.Random(5)
    for i in range(130):
        x=1980+r.gauss(0,190); y=r.uniform(704,790); l=r.uniform(20,130)*(y-690)/60+10; p.fill(f"M {x-l},{y} L {x},{y-2.4} L {x+l},{y} L {x},{y+2.4} Z",B['water_l'],r.uniform(.4,.9))
    for i in range(110):
        x=r.uniform(0,W); y=r.uniform(706,796); l=r.uniform(20,90); p.fill(f"M {x-l},{y} L {x},{y-1.6} L {x+l},{y} L {x},{y+1.6} Z",B['far'],r.uniform(.2,.5))
    dry(p,(0,560,W,700),B['low'],90,-2,(300,900),(10,46),.18,8)          # mist lying on the water
    return p

def mid():
    """sheds left, containers right, gap in the middle where the light falls through"""
    p=Pen(W,H,None)
    s1="M -20,800 L -20,300 L 210,196 L 470,300 L 470,800 Z"; p.fill(s1,B['mid']); p.fill("M 210,196 L 470,300 L 470,800 L 330,800 L 330,250 Z",B['mid_d'])
    s2="M 470,800 L 470,420 L 640,352 L 800,420 L 800,800 Z"; p.fill(s2,B['mid_l']); p.fill("M 640,352 L 800,420 L 800,800 L 700,800 L 700,384 Z",B['mid'])
    dry(p,(-20,200,470,800),B['mid_l'],60,-86,(120,420),(4,18),.35,9,s1); dry(p,(470,360,800,800),B['mid'],50,-86,(120,360),(4,16),.4,10,s2)
    for x,y in ((60,420),(150,420),(60,520)): p.fill(R(x,y,58,64),B['win'],.9); p.fill(R(x+26,y,5,64),B['mid_d']); p.fill(R(x,y+30,58,5),B['mid_d'])
    p.fill(R(530,560,120,240),B['mid_d']); p.fill("M 530,560 L 650,560 L 640,546 L 520,546 Z",B['mid_d'])
    # containers
    for x,y,w,h,c in ((2280,560,420,250,'mid'),(2420,330,380,232,'mid_l'),(2700,560,520,250,'mid_d'),(2800,330,420,232,'mid'),(3220,560,420,250,'mid')):
        p.fill(R(x,y,w,h),B[c]); 
        for k in range(int(w/34)): p.fill(R(x+14+k*34,y+16,10,h-32),B['mid_d'],.55)
        p.fill(R(x,y,w,8),B['low'],.5)
    crane(p,2290,820,1.28,B['mid_d'],-1)
    return p

def ground():
    p=Pen(W,H,None)
    g="M 0,770 L 3500,770 L 3500,1400 L 0,1400 Z"; p.fill(g,B['ground'])
    p.fill("M 0,770 L 3500,770 L 3500,786 L 0,786 Z",B['ground_d'])
    # light through the gap: one hard slanted plane
    p.fill("M 1500,786 L 2160,786 L 1325,1400 L -295,1400 Z",B['ground_l'],.62); p.fill("M 900,786 L 1010,786 L -470,1400 L -900,1400 Z",B['ground_l'],.35); p.fill("M 2560,786 L 2700,786 L 2408,1400 L 1975,1400 Z",B['ground_l'],.3)
    # planks run to one vanishing point, but by hand: broken, uneven, some missing
    r=random.Random(21)
    for i in range(-14,46):
        x=1600+(i-16)*92+r.uniform(-14,14); X=1600+(x-1600)*2.1+r.uniform(-20,20); y=786
        while y<1390:
            l=r.uniform(24,120); y1=min(1400,y+l); u,v=(y-786)/294,(y1-786)/294; a,b=x+(X-x)*u,x+(X-x)*v; w0,w1=1.2+6*u,1.2+6*v+r.uniform(-1,2)
            if r.random()<.72: p.fill(f"M {a+r.uniform(-2,2)},{y} L {a+w0},{y} L {b+w1},{y1} L {b},{y1} Z",B['ground_d'],r.uniform(.45,.85))
            y=y1+r.uniform(0,16)
    for y,h_ in ((836,2.5),(906,4),(1000,6),(1130,8),(1290,10)):
        for i in range(-2,26):
            if r.random()<.6:
                x=i*140+r.uniform(0,90); yy=y+r.uniform(-16,16); l=r.uniform(40,120); p.fill(f"M {x},{yy} L {x+l},{yy-r.uniform(0,3)} L {x+l*.9},{yy+h_} L {x+4},{yy+h_*.6} Z",B['ground_d'],r.uniform(.3,.7))
    dry(p,(0,790,W,1390),B['ground_d'],420,-32,(60,320),(4,24),.24,12,g); dry(p,(300,790,2100,1390),B['moon'],150,-34,(80,340),(3,16),.15,13,g)
    # bollards on the edge
    for x in (980,2330):
        p.shape(f"M {x-26},800 L {x-20},740 L {x-36},726 L {x-26},708 L {x+26},708 L {x+36},726 L {x+20},740 L {x+26},800 Z",B['mid_d'],f"M {x+4},700 L {x+44},700 L {x+44},810 L {x+10},810 Z",B['mid_l'],w=.8)
    return p

def front():
    """big black things right at the lens"""
    p=Pen(W,H,None); f=B['front']
    p.fill("M -20,1100 L -20,120 L 90,60 L 150,140 L 128,560 L 190,1500 Z",f); p.fill("M 128,560 L 560,1500 L 440,1500 L 120,700 Z",f)
    p.fill("M 90,60 L 150,140 L 128,560 L 116,560 L 132,150 Z",B['front_l'])
    p.fill("M 2690,1500 L 2720,960 L 2660,920 L 2690,866 L 2890,850 L 2940,900 L 2890,950 L 2930,1500 Z",f); p.fill("M 2690,866 L 2890,850 L 2940,900 L 2926,906 L 2880,868 L 2694,882 Z",B['front_l'])
    # rope slung from bollard out of frame
    q="M 2700,980 Q 2300,1090 1900,1092"; p.line(q,8,c=f,taper=1); p.line("M 2890,940 Q 3050,1040 3260,1000",8,c=f,taper=1)
    return p

LAYERS=None
def layers():
    global LAYERS
    if LAYERS is None: LAYERS=[(k,s,f().image()) for k,s,f in (('sky',.15,sky),('far',.35,far),('mid',.7,mid),('ground',1.,ground))]+[('front',1.5,front().image())]
    return LAYERS

def back(c, camx=0, camy=0, zoom=1.0, only=('sky','far','mid','ground')):
    """camx: world x at the left edge of the picture"""
    for k,s,im in layers():
        if k not in only: continue
        c.save(); c.translate(960,540); c.scale(zoom**(.4+.6*min(s,1.4)),)if False else c.scale(zoom,zoom); c.translate(-960-camx*s,-540-camy*s)
        c.drawImage(im,0,0,skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()

def shadow(p, x, y, w, h=None, lean=-.9, a=.75):
    """hard shadow on the planks, thrown to the left and forward"""
    h=h or w*.16
    p.fill(f"M {x-w*.5},{y-h*.1} L {x-w*.25},{y-h*.5} L {x+w*.3},{y-h*.45} L {x+w*.5},{y} L {x+w*.2},{y+h*.4} L {x-w*.35+lean*w*.5},{y+h*.75} L {x-w*.6+lean*w*.5},{y+h*.45} Z",B['ground_d'],a)
