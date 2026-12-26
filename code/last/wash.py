"""watercolour backgrounds: transparent washes on paper, darker rims, pigment clouds, loose brown line"""
import numpy as np, cv2, math, random
from ink import *
rng=np.random.RandomState(5)
def noise(h,w,cell,seed,octs=4):
    r=np.random.RandomState(seed); o=np.zeros((h,w),np.float32); a=1;tot=0
    for k in range(octs):
        c=max(2,cell/2**k); g=r.rand(int(h/c)+3,int(w/c)+3).astype(np.float32)
        o+=a*cv2.resize(g,(int(g.shape[1]*c),int(g.shape[0]*c)),interpolation=cv2.INTER_CUBIC)[:h,:w]; tot+=a; a*=.5
    return o/tot
def rgb(c): c=c.lstrip('#'); return np.array([int(c[i:i+2],16) for i in(0,2,4)],np.float32)/255
S=1
class Paper:
    def __init__(s,w=None,h=None,base='#fdf8ea'):
        w,h=w or W*S,h or H*S; s.w,s.h=w,h; g=cv2.GaussianBlur(np.random.RandomState(2).randn(h,w).astype(np.float32),(0,0),1.1)
        s.grain=g/g.std(); s.im=np.ones((h,w,3),np.float32)*rgb(base)*(1+.010*s.grain[...,None]); s.n=0
    def mask(s,pts,wob=5,close=True,raw=False):
        s.n+=1; q=(np.array(pts,float) if raw else curve(pts,True,8)[0])*S; wob=wob*S
        m=np.zeros((s.h,s.w),np.uint8); cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4)
        if wob:
            dx=(noise(s.h,s.w,60*S,s.n*3+1,3)-.5)*wob*4; dy=(noise(s.h,s.w,60*S,s.n*3+2,3)-.5)*wob*4
            yy,xx=np.mgrid[0:s.h,0:s.w].astype(np.float32); m=cv2.remap(m,xx+dx,yy+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        return m.astype(np.float32)/255
    def wash(s,pts,c,dens=1,var=.35,rim=.22,wob=4,cell=260,grad=None,raw=False,mask=None,gran=.05):
        m=s.mask(pts,wob,raw=raw) if mask is None else mask
        x0,x1=np.where(m.max(0)>0)[0][[0,-1]]; y0,y1=np.where(m.max(1)>0)[0][[0,-1]]; sl=(slice(y0,y1+1),slice(x0,x1+1)); s.n+=1
        mm=m[sl]; h,w=mm.shape
        D=1+var*(noise(h,w,cell*S,s.n*7,5)-.5)*2+gran*s.grain[sl]
        if rim:
            pad=np.pad(mm,14); d=cv2.distanceTransform((pad>.5).astype(np.uint8),cv2.DIST_L2,3)[14:-14,14:-14]
            D+=rim*np.exp(-d/(5.0*S))
        if grad: D*=np.linspace(grad[0],grad[1],h)[:,None]
        D=np.clip(D*dens,0,1.7)*mm
        s.im[sl]*=np.clip(np.power(np.clip(rgb(c),.02,1)[None,None,:],D[...,None]),0,1)
    def cover(s,pts,c,**k):
        """opaque-ish: lift the paper first"""
        m=s.mask(pts,k.get('wob',4),raw=k.get('raw',False)); s.im=s.im*(1-m[...,None])+rgb('#fdf8ea')*(1+.010*s.grain[...,None])*m[...,None]
        s.wash(pts,c,mask=m,**{a:b for a,b in k.items() if a not in('wob','raw')})
    def lines(s,fn):
        sh=Sheet(s.w,s.h,(255,255,255,255)); sh.c.scale(S,S); fn(sh); s.im*=(sh.a[:,:,:3].astype(np.float32)/255)
    def out(s): return (np.clip(s.im,0,1)*255).astype(np.uint8)
def rect(x0,y0,x1,y1,j=0,seed=0):
    r=random.Random(seed); f=lambda v:v+r.uniform(-j,j)
    return [(f(x0),f(y0),1),(f(x1),f(y0),1),(f(x1),f(y1),1),(f(x0),f(y1),1)]
LN=(0x6b,0x4a,0x3c)
def room(sky='day'):
    P=Paper()
    P.wash(rect(-60,-60,1980,1140),'#fbe7c4',.9,.5,0,cell=520)
    for i,x in enumerate(range(-40,1960,128)):                                   # wallpaper: loose stripes
        P.wash(rect(x,-40,x+62,700,5,i),'#f4d6b0',.38,.6,.12,cell=200)
    # window
    P.cover(rect(742,34,1178,424,4,3),'#fdf6e6',dens=.6,var=.2)
    c={'day':('#cfe6ee','#a9c98a','#e8d8c0'),'dusk':('#f3a57c','#8d7f8e','#b98a86'),'night':('#38456e','#2b3350','#39406a')}[sky]
    P.cover(rect(772,62,1148,396,2,4),c[0],dens=1,var=.5,rim=.1,grad=(1.15,.6))
    if sky=='day': 
        for a,b,r in((850,140,46),(900,128,58),(948,146,40)): P.im=P.im  # clouds stay paper
    P.wash([(772,330),(850,268,1),(850,240,1),(930,240,1),(930,300,1),(1010,286),(1080,262,1),(1080,210,1),(1148,210,1),(1148,396,1),(772,396,1)],c[2],1.0,.4)
    P.wash([(772,360),(800,318),(850,306),(884,330),(930,322),(980,344),(1040,322),(1100,330),(1148,352,1),(1148,396,1),(772,396,1)],c[1],1.1,.6)
    if sky=='night':
        for x,y in((872,262),(902,262),(1100,236),(1100,262),(1126,262)): P.cover(rect(x,y,x+14,y+16,1),'#ffd66b',wob=1,rim=0)
    P.cover(rect(716,420,1204,446,3,8),'#fdf6e6',dens=.7,var=.2)
    # picture, crooked
    P.cover([(1470,96,1),(1690,76,1),(1706,250,1),(1486,270,1)],'#b5794c',var=.5); P.cover([(1494,118,1),(1670,102,1),(1682,230,1),(1506,246,1)],'#f7ecd2')
    P.wash([(1496,214),(1550,168),(1590,196),(1630,150),(1678,200),(1682,230,1),(1506,246,1)],'#8fb0a0',.9)
    P.wash([(1542,130),(1566,122),(1578,142),(1560,158),(1540,150)],'#ef9a5a',1)
    # lamp
    P.cover([(120,60,1),(262,60,1),(312,236,1),(70,236,1)],'#f2bd68',dens=.95,var=.5,rim=.3); P.cover(rect(184,236,200,560),'#a07a60',wob=2)
    # couch
    G='#8fb3a2'
    P.cover([(-60,600),(-60,520),(60,470),(300,452),(700,462),(955,454),(1240,462),(1620,452),(1850,470),(1980,520),(1980,900),(-60,900)],G,dens=1.0,var=.45,cell=330)
    P.wash([(-60,740),(500,752),(955,744),(1400,752),(1980,740),(1980,860),(-60,860)],'#a5bcb2',.5,.4,0,wob=5)
    P.cover([(-60,800),(300,782),(700,786),(948,792),(958,930),(900,944),(300,944),(-60,930)],G,dens=1.12,var=.4)
    P.cover([(962,792),(1250,786),(1600,782),(1980,800),(1980,930),(1600,944),(1010,944),(960,930)],G,dens=1.12,var=.4)
    P.cover([(-60,936),(500,946),(960,938),(1420,946),(1980,936),(1980,1140),(-60,1140)],G,dens=1.5,var=.4)
    P.cover([(-80,640),(-20,560),(70,556),(128,620),(136,760),(130,1140),(-80,1140)],G,dens=1.25,var=.4)
    P.cover([(2000,640),(1940,560),(1850,556),(1792,620),(1784,760),(1790,1140),(2000,1140)],G,dens=1.25,var=.4)
    def L(s):
        l=lambda p,w=4,a=1,b=1:s.line(p,w,a,b,c=LN)
        for r in(rect(742,34,1178,424,4,3),rect(772,62,1148,396,2,4)): s.shape(r,None,4,c=LN)
        l([(960,62),(958,230),(961,396)],5); l([(772,226),(960,228),(1148,224)],4); s.shape(rect(716,420,1204,446,3,8),None,4,c=LN)
        l([(850,300),(850,240,1),(930,240,1),(930,300)],3); l([(1080,300),(1080,210,1),(1148,210)],3); l([(800,318),(850,306),(884,330),(930,322),(980,344),(1040,322),(1100,330)],3)
        s.shape([(1470,96,1),(1690,76,1),(1706,250,1),(1486,270,1)],None,4,c=LN); s.shape([(1494,118,1),(1670,102,1),(1682,230,1),(1506,246,1)],None,3,c=LN); l([(1506,210),(1550,168),(1590,196),(1630,150),(1678,200)],3); l([(1570,88),(1582,30),(1592,84)],2.5)
        s.shape([(120,60,1),(262,60,1),(312,236,1),(70,236,1)],None,4.5,c=LN); l([(184,238),(184,470)],3.5); l([(200,238),(200,466)],3.5)
        l([(120,480),(300,452),(700,462),(955,454),(1240,462),(1620,452),(1800,478)],5); l([(955,458),(962,600),(956,790)],4)
        l([(130,792),(300,782),(700,786),(946,792),(960,860),(950,936)],4.5); l([(1790,792),(1600,782),(1250,786),(964,792),(956,860)],4.5)
        l([(132,936),(500,946),(960,938),(1420,946),(1786,936)],4.5)
        s.shape([(-80,640),(-20,560),(70,556),(128,620),(136,760),(130,1140),(-80,1140)],None,5,c=LN); s.shape([(2000,640),(1940,560),(1850,556),(1792,620),(1784,760),(1790,1140),(2000,1140)],None,5,c=LN)
        for x,y in((330,600),(640,610),(1280,610),(1590,600)): l([(x-12,y-8),(x,y),(x+13,y-7)],3.5); l([(x-3,y+2),(x-14,y+24)],3); l([(x+3,y+2),(x+16,y+22)],3)
        l([(500,960),(494,1090)],3); l([(1420,960),(1428,1090)],3)
    P.lines(L)
    return P.out()

def flatwall():
    """close-up background: only paper, wash and the top of the couch, far out of focus of attention"""
    P=Paper(); P.wash(rect(-60,-60,1980,1140),'#fbe7c4',.9,.7,0,cell=700)
    for i,x in enumerate(range(-140,1900,300)): P.wash(rect(x,-40,x+150,1130,7,i+40),'#f4d6b0',.36,.6,.12,cell=300)
    P.cover([(-60,900),(300,872),(960,884),(1600,868),(1980,890),(1980,1140),(-60,1140)],'#8fb3a2',dens=1.0,var=.5)
    P.lines(lambda s:s.line([(-20,896),(300,870),(960,882),(1600,866),(1940,888)],6,0,0,c=LN)); return P.out()
def seat():
    """looking straight down on the cushions"""
    P=Paper(); P.wash(rect(-60,-60,1980,1140),'#8fb3a2',1.05,.5,0,cell=500)
    P.wash([(930,-60),(990,-60),(976,500),(996,1140),(924,1140),(940,500)],'#a5bcb2',.8,.3,0)
    P.lines(lambda s:s.line([(960,-10),(952,300),(964,700),(956,1090)],7,0,0,c=LN)); return P.out()
def low():
    """close on the bowl: back cushion, seat, seam"""
    P=Paper(); P.wash(rect(-60,-60,1980,1140),'#8fb3a2',.95,.5,0,cell=520)
    P.wash([(-60,700),(600,716),(1300,704),(1980,716),(1980,800),(-60,800)],'#a5bcb2',.7,.4,0,wob=6)
    P.cover([(-60,790),(500,770),(960,784),(1500,768),(1980,786),(1980,1140),(-60,1140)],'#8fb3a2',dens=1.14,var=.4)
    def L(s):
        s.line([(-20,792),(500,770),(930,778),(962,830),(950,1000),(958,1100)],7,0,0,c=LN); s.line([(1940,788),(1500,768),(1000,776),(966,826)],7,0,1,c=LN); s.line([(958,-20),(964,300),(960,776)],6,0,0,c=LN)
        for x,y in((330,330),(1560,350)): s.line([(x-20,y-13),(x,y),(x+21,y-12)],6,c=LN); s.line([(x-5,y+3),(x-23,y+40)],5,c=LN); s.line([(x+5,y+3),(x+26,y+36)],5,c=LN)
    P.lines(L); return P.out()
def along():
    """standing in the bowl, looking down the couch at whoever is coming"""
    P=Paper(); V=(1240,400)
    P.wash(rect(-60,-60,1980,1140),'#fbe7c4',.9,.5,0,cell=520)
    for i in range(9):                                                       # wall beside us, stripes run away to the corner
        x0=-60+i*132*(1-i*.028); x1=x0+66*(1-i*.05)
        if x1<1010: P.wash([(x0,-60,1),(x1,-60,1),(x1,420,1),(x0,420,1)],'#f4d6b0',.42,.6,.12,cell=200)
    P.wash([(1010,-60,1),(1980,-60,1),(1980,590,1),(1010,590,1)],'#f3dcb4',.55,.4,.1)
    for i,x in enumerate(range(1030,1980,96)): P.wash(rect(x,-60,x+46,585,4,i+60),'#f4d6b0',.42,.6,.12,cell=200)
    P.cover([(1640,70,1),(1868,70,1),(1870,584,1),(1640,584,1)],'#c98f5f',dens=.95,var=.5); P.wash([(1672,110,1),(1836,110,1),(1836,300,1),(1672,300,1)],'#c98f5f',.5,.4); P.wash([(1672,340,1),(1836,340,1),(1836,540,1),(1672,540,1)],'#c98f5f',.5,.4)
    P.cover([(1400,586,1),(1980,586,1),(1980,1140,1),(1700,1140,1)],'#d9a878',dens=1.0,var=.5); 
    for a,b in(((1560,586),(1980,820)),((1480,586),(1980,1030)),((1700,586),(1980,690))): P.wash([a,(a[0]+14,a[1]),(b[0],b[1]+22),b],'#b98456',.5,.3,0)
    G='#8fb3a2'
    P.cover([(-60,70),(300,150),(700,262),(1010,336),(1020,560),(500,760),(-60,960)],G,dens=1.05,var=.5,cell=330)
    P.wash([(-60,850),(400,690),(1016,500),(1020,560),(500,750),(-60,950)],'#a5bcb2',.8,.4,0,wob=5)
    P.cover([(980,600),(976,420),(1016,356),(1240,340),(1446,356),(1500,420),(1500,610)],G,dens=1.25,var=.4)
    P.cover([(-60,930),(500,740),(1000,556),(1480,556),(1780,800),(2080,1140,1),(-60,1140,1)],G,dens=.98,var=.45,cell=360)
    P.cover([(1480,556),(1500,640),(1800,930),(1980,1140,1),(2080,1140,1),(1780,800)],G,dens=1.5,var=.4)
    def L(s):
        l=lambda p,w=5,a=1,b=1:s.line(p,w,a,b,c=LN)
        l([(-20,80),(300,150),(700,262),(1012,336)],6); l([(-20,944),(500,744),(1000,556)],6); l([(1010,-20),(1008,160),(1012,336)],4)
        s.shape([(980,600),(976,420),(1016,356),(1240,340),(1446,356),(1500,420),(1500,610)],None,5,ink=[(0,6)],c=LN); l([(1000,558),(1240,552),(1480,558)],5); l([(1480,556),(1640,680),(1780,800),(2060,1120)],6); l([(1500,640),(1800,930),(1960,1100)],4)
        l([(150,872),(560,850),(1100,846),(1800,850)],6); l([(150,872),(110,700),(140,420),(120,120)],5)
        s.shape([(1640,70,1),(1868,70,1),(1870,584,1),(1640,584,1)],None,4,c=LN); s.shape([(1672,110,1),(1836,110,1),(1836,300,1),(1672,300,1)],None,3,c=LN); s.shape([(1672,340,1),(1836,340,1),(1836,540,1),(1672,540,1)],None,3,c=LN); s.ell(1662,330,8,9,None,4,c=LN)
        l([(1500,588),(1640,586)],4); l([(1870,586),(1940,586)],4)
        for x,y in((560,420),(820,420)): l([(x-12,y-8),(x,y),(x+13,y-7)],4); l([(x-3,y+2),(x-14,y+24)],3); l([(x+3,y+2),(x+16,y+22)],3)
    P.lines(L); return P.out()
if __name__=='__main__':
    sv=lambda n,im:cv2.imwrite(f'/home/claude/show/last/bg_{n}.png',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
    import sys
    if len(sys.argv)<2: [sv(k,room(k)) for k in('day','dusk','night')]
    sv('seat',seat()); sv('along',along())
    if len(sys.argv)>1: sys.exit()
    S=2
    for k in('day','night'): sv(k+'2',room(k))
