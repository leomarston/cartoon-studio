"""room.py: a painted room. No ink lines in it, big quiet shapes, soft and uneven like gouache. The figure is loud, the room isn't"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ink')]
from ink import *
W,H=1920,1080
def fld(seed,sx,sy,o=3):
    """uneven field 0..1: clouds of paint. sx, sy = size of a blot in pixels"""
    R=np.random.RandomState(seed);A=np.zeros((H,W),np.float32);a=1.;t=0
    for i in range(o): n=R.rand(max(3,int(H/sy)+3),max(3,int(W/sx)+3)).astype(np.float32);A+=a*cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC);t+=a;a*=.5;sx/=2.2;sy/=2.2
    A/=t;m,s=A.mean(),A.std();return np.clip(.5+(A-m)/(s*4.5),0,1)
def hexa(h): return np.array(rgb(h)[::-1],np.float32)
EDX=(fld(3,90,90,3)-.5)*9;EDY=(fld(4,90,90,3)-.5)*9;MX,MY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def mask(f,soft=1.,rough=1.):
    """a shape as a brush would leave it: the edge isn't quite straight"""
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);f(c,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));m=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,3]
    if rough: m=cv2.remap(m,MX+EDX*rough,MY+EDY*rough,cv2.INTER_LINEAR)
    return cv2.GaussianBlur(m,(0,0),soft).astype(np.float32)/255.
def poly(*P): return lambda c,p:c.drawPath(topath(np.array(P,float)),p)
def lay(I,m,col,tex=None,k=.10):
    """one coat of paint. tex: where it is thinner"""
    c=hexa(col)[None,None];a=m if tex is None else m
    if tex is not None: c=c*(1+(tex[...,None]-.5)*2*k)
    I+=(c-I)*a[...,None]
def paint(kind='night'):
    HZ=716;I=np.zeros((H,W,3),np.float32);b1=fld(11,520,140);b2=fld(12,90,360);b3=fld(13,900,44,4);g=fld(14,30,30,2)
    yy=np.linspace(0,1,H,dtype=np.float32)[:,None]
    I[:]=hexa('#27434F')*(1-yy[...,None])+hexa('#3B6068')*yy[...,None]
    I*=(1+(b2[...,None]-.5)*.20)
    # wallpaper: broad stripes, only just there
    for i in range(12): x=i*176-40;lay(I,mask(poly((x,-20),(x+84,-20),(x+84,HZ-46),(x,HZ-46)),2.,1.3)*.30,'#2E4F5B',b2,.14)
    # moonlight from a window we don't see: the only thing the night decides
    M=np.zeros((H,W),np.float32)
    for (a,b) in((0,0),(1,0),(0,1),(1,1)): x0=640+a*190-b*62;y0=70+b*206;M=np.maximum(M,mask(poly((x0,y0),(x0+166,y0),(x0+166-56,y0+184),(x0-56,y0+184)),4.,1.))
    lay(I,M*.55,'#7FB2AE',b1,.16)
    # a picture that hangs crooked, a skirting board
    c_=lambda cx,cy,w,h,r:[(cx+x*cos(r)-y*sin(r),cy+x*sin(r)+y*cos(r)) for x,y in((-w,-h),(w,-h),(w,h),(-w,h))]
    lay(I,mask(poly(*c_(1532,262,122,146,.055)),1.6)*.9,'#1D323C',b1);lay(I,mask(poly(*c_(1526,254,122,146,.055)),1.4),'#5F4A48',b2,.2);lay(I,mask(poly(*c_(1526,254,98,121,.055)),1.4),'#3E6468',b1,.2);lay(I,mask(poly((1450,330),(1500,280),(1540,312),(1590,268),(1618,300),(1612,372),(1440,366)),2.)*.8,'#2C4A52',b1)
    lay(I,mask(poly((-20,HZ-52),(1940,HZ-52),(1940,HZ+4),(-20,HZ+4)),1.2,.5),'#4B6D70',b3,.12);lay(I,mask(poly((-20,HZ-8),(1940,HZ-8),(1940,HZ+6),(-20,HZ+6)),2.,.5)*.8,'#1C2C36')
    # floor
    fl=mask(poly((-20,HZ+2),(1940,HZ+2),(1940,1100),(-20,1100)),1.,.4);lay(I,fl,'#4A3F55',b3,.30);lay(I,fl*np.clip((MY-HZ)/420.,0,1)*.6,'#2E2639',b3,.2)
    for i in range(-9,12): x=960+i*150;x2=960+i*420;lay(I,mask(poly((x,HZ+3),(x+3,HZ+3),(x2+9,1100),(x2-2,1100)),1.2,.5)*.75,'#2A2236')
    R=random.Random(5)
    for i in range(16): y=HZ+20+R.random()**1.4*330;x=R.uniform(0,1900);w=60+(y-HZ)*.9;lay(I,mask(poly((x,y),(x+w,y+1),(x+w,y+4),(x,y+3)),1.3,.6)*.45,'#2A2236')
    MF=np.zeros((H,W),np.float32)
    for a in(0,1): x=360+a*236;MF=np.maximum(MF,mask(poly((x,HZ+30),(x+190,HZ+30),(x+110,HZ+138),(x-104,HZ+138)),5.,1.2)*fl)
    lay(I,MF*.42,'#86A9A8',b3,.25)
    # the big dark things near us: an armchair on the left, a table leg on the right
    lay(I,mask(poly((-40,300),(120,276),(206,330),(228,470),(222,760),(236,1000),(-40,1010)),2.5,1.8)*.96,'#1B2230',b1,.22);lay(I,mask(poly((-40,420),(96,400),(150,452),(160,742),(-40,770)),4.,1.6)*.5,'#28344A',b1,.2)
    for i in range(12): x=-30+i*23;lay(I,mask(poly((x,972),(x+19,972),(x+16,1030+6*(i%3)),(x+3,1032)),1.2,.6),'#151B27')
    lay(I,mask(poly((1742,-20),(1846,-20),(1826,760),(1812,1010),(1772,1010),(1760,760)),2.2,1.2)*.97,'#1B1E2B',b2,.2);lay(I,mask(poly((1752,-20),(1776,-20),(1784,980),(1776,980)),3.,.8)*.45,'#3C4A5C')
    # darker towards the edges, and the tooth of the paper
    v=1-.42*np.clip(((MX-960)/1180)**2+((MY-560)/760)**2-.25,0,1);I*=v[...,None];I*=(1+(g[...,None]-.5)*.07);return np.clip(I,0,255).astype(np.uint8)
def lightmask(cx,on=1.):
    """a round lamp from up on the left, a pool on the floor and its edge up the wall"""
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);p=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF);c.save();c.clipRect(skia.Rect(0,712,W,H));c.drawOval(skia.Rect.MakeXYWH(cx-430,640,860,390),p);c.restore();c.save();c.clipRect(skia.Rect(0,0,W,712));c.drawOval(skia.Rect.MakeXYWH(cx-392,120,784,1040),p);c.restore();m=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,3];return cv2.GaussianBlur(cv2.remap(m,MX+EDX*.6,MY+EDY*.6,cv2.INTER_LINEAR),(0,0),2.2)
def fore():
    """what stands in front of everybody"""
    return np.maximum(mask(poly((-40,300),(120,276),(206,330),(228,470),(222,760),(236,1000),(230,1030),(-40,1030)),2.,1.8),mask(poly((1742,-20),(1846,-20),(1826,760),(1812,1010),(1772,1010),(1760,760)),1.8,1.2))
if __name__=='__main__': os.makedirs('/home/claude/test',exist_ok=True);cv2.imwrite('/home/claude/test/fore.png',(fore()*255).astype(np.uint8));cv2.imwrite('/tmp/room.png',paint());os.makedirs('/home/claude/test',exist_ok=True);cv2.imwrite('/home/claude/test/room.png',paint())
