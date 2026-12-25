"""The living room at the height of a dust bunny, painted once like a gouache background: no black lines, soft light, calmer colours than the figures."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ink'))
from toon import *
Y0=640                                                      # where the wall meets the floor
def lin(c0,c1,x0,y0,x1,y1,a=1.): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[C(c0,a),C(c1,a)]))
def soft(h,a,b,mode=None): p=skia.Paint(AntiAlias=True,Color=C(h,a),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,b));mode and p.setBlendMode(mode);return p
def vol(c,p,base,dark,light,b=26,d=(-34,-26),g=None,a=.85):
    """one painted body: gradient, soft shadow side lower right, soft light upper left"""
    B=p.computeTightBounds();c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(p,lin(base,g or dark,0,B.top(),0,B.bottom()+B.height()*.6))
    q=skia.Op(p,shift(p,*d),skia.kDifference_PathOp);q and c.drawPath(q,soft(dark,a,b));q=skia.Op(p,shift(p,-d[0]*.6,-d[1]*.6),skia.kDifference_PathOp);q and c.drawPath(q,soft(light,a*.8,b*.6));c.restore()
def ground(c,x,y,rx,ry=26,a=.42): c.drawPath(circle(x,y,rx,ry),soft('#5A2A12',a,16))
def wall(c,x0,x1):
    c.drawRect(skia.Rect(x0,-700,x1,Y0),lin('#9AD3C1','#5CA99E',0,-400,0,Y0))
    i=int(x0//210)-1
    while i*210<x1:                                         # striped wallpaper, very quiet
        c.drawRect(skia.Rect(i*210,-700,i*210+105,Y0),fillp('#B9E4D2',.22));i+=1
    c.drawRect(skia.Rect(x0,Y0-230,x1,Y0),lin('#3E8C86','#2F7670',0,Y0-230,0,Y0,.0));c.drawRect(skia.Rect(x0,Y0-150,x1,Y0-60),soft('#2E716B',.35,40))
def skirting(c,x0,x1):
    c.drawRect(skia.Rect(x0,Y0-84,x1,Y0),lin('#FBEFD6','#DDBF95',0,Y0-84,0,Y0));c.drawRect(skia.Rect(x0,Y0-84,x1,Y0-74),fillp('#FFFBEF'));c.drawRect(skia.Rect(x0,Y0-68,x1,Y0-63),fillp('#CBA978',.7));c.drawRect(skia.Rect(x0,Y0-6,x1,Y0+16),soft('#6B3414',.65,7))
def floor(c,x0,x1):
    c.drawRect(skia.Rect(x0,Y0,x1,1700),lin('#C98645','#F1BC78',0,Y0,0,1080));yy=[Y0,672,716,778,866,990,1166,1420,1700];rnd=random.Random(4)
    for r,(a,b) in enumerate(zip(yy,yy[1:])):
        X=x0-rnd.random()*400
        while X<x1: L=420+rnd.random()*380+r*60;c.drawRect(skia.Rect(X,a,X+L,b),fillp(rnd.choice(['#B06A2C','#FFD9A0','#D08A45']),.07+.09*rnd.random()));c.drawRect(skia.Rect(X+L-1.5-r*.3,a,X+L+1.5+r*.3,b),fillp('#A25F28',.75));X+=L
    for a in yy[1:]: w=2+(a-Y0)/170;c.drawRect(skia.Rect(x0,a-w/2,x1,a+w/2),fillp('#A25F28',.75));c.drawRect(skia.Rect(x0,a+w/2,x1,a+w/2+w*.7),fillp('#FFDDA6',.45))
def light(c,x):
    """sun through a window: soft panes on wall and floor"""
    for i in(0,1):
        for j in(0,1):
            X=x+i*300;c.drawPath(poly([(X-j*150,-620+j*440),(X+260-j*150,-620+j*440),(X+260-150-j*150,-620+(j+1)*440-34),(X-150-j*150,-620+(j+1)*440-34)],0),soft('#FFF3C4',.34,9))
    c.drawPath(poly([(x-420,Y0+20),(x+170,Y0+20),(x-240,1500),(x-1240,1500)],0),soft('#FFF0B8',.34,22))
def sofa(c,x,y=0):
    c.save();ground(c,690,14,760,40,.55);c.drawRect(skia.Rect(20,-110,1360,0),lin('#3A1F2C','#5A3040',0,-110,0,0,.72))
    for X in(80,1240): vol(c,poly([(X,-120),(X+70,-120),(X+52,0,8),(X+16,0,8)]),'#8E5630','#4A2812','#D39A64',8,(-10,0))
    vol(c,poly([(0,-900,60),(1380,-900,60),(1380,-110,30),(0,-110,30)]),'#D9A93C','#8F6117','#F7DB87',40)
    for X in(70,720): vol(c,curve([(X,-520),(X+20,-560),(X+300,-580),(X+580,-560),(X+604,-520),(X+604,-300),(X+580,-268),(X+300,-256),(X+20,-268),(X,-300)]),'#E8BE55','#9C6C1B','#FFE9A6',34,(-30,-34))
    c.drawRect(skia.Rect(10,-262,1370,-244),soft('#5E3C08',.7,6))
    for i in range(34): X=6+i*40.6;c.drawPath(ribbon([(X+20,-150),(X+18+4*sin(i),-100),(X+20+7*sin(i*2.1),-58)],[30,30,22],4),fillp(('#C0562E','#D66B3C')[i%2]))
    c.drawRect(skia.Rect(0,-166,1380,-138),lin('#E5824F','#B04A24',0,-166,0,-138));c.restore()
def lamp(c,x,y=Y0+44):
    ground(c,x,y+4,150,22);vol(c,rect(x-11,y-1200,22,1170),'#D7A24A','#7E5312','#FFE3A0',5,(-8,0));vol(c,curve([(x-116,y,0),(x-96,y-34),(x-20,y-50),(x+20,y-50),(x+96,y-34),(x+116,y,0)]),'#D7A24A','#7E5312','#FFE9B4',14,(-24,-16))
def plant(c,x,y=Y0+84,k=1.):
    c.save();c.translate(x,y);c.scale(k,k);ground(c,20,6,200,26)
    for i,(a,l) in enumerate(((-1.12,430),(1.05,440),(-.72,540),(.66,540),(-.30,620),(.24,600),(-.02,660))):
        tx,ty=sin(a)*l,-240-cos(a)*l+abs(a)*60;mx,my=sin(a)*l*.42,-240-cos(a)*l*.66-abs(a)*30;p=ribbon([(0,-230),(mx*.5,(my-230)/2-20),(mx,my),((mx+tx)/2+10*a,(my+ty)/2-14),(tx,ty)],[16,50,62,40,3],10);vol(c,p,('#7CC06A','#5FAE62')[i%2],'#2C6B45','#C3E89A',12,(-14,-12));c.drawPath(curve([(0,-230),(mx,my),(tx,ty)],False),strokep('#2C6B45',3.5,.55))
    vol(c,poly([(-126,-250,14),(126,-250,14),(94,0,18),(-94,0,18)]),'#C65B3B','#74281A','#F09A72',26,(-40,-10));vol(c,poly([(-146,-284,14),(146,-284,14),(138,-226,12),(-138,-226,12)]),'#D66A46','#7C2C1C','#FFB48C',18,(-30,-10));c.restore()
def books(c,x,y=Y0+34):
    """the lowest shelf of a bookcase"""
    ground(c,x+470,y+6,540,30,.5);vol(c,poly([(x,y-1100),(x+940,y-1100),(x+940,y,10),(x,y,10)]),'#8A5A3A','#4A2A18','#C28A5E',30);c.drawRect(skia.Rect(x+44,y-610,x+896,y-90),lin('#3C2115','#5C3521',0,y-610,0,y-90));rnd=random.Random(7);X=x+60
    while X<x+850:
        w=34+rnd.random()*44;h=250+rnd.random()*160;k=rnd.choice(['#C9604A','#E2B04E','#4F8F8B','#6B78B5','#D9C9A3','#8C5A86','#5E8F57']);vol(c,poly([(X,y-90-h,5),(X+w,y-90-h,5),(X+w,y-90),(X,y-90)]),k,mix(k,'#20101C',.55),mix(k,'#FFFFFF',.5),9,(-10,-3));[c.drawRect(skia.Rect(X+4,y-90-h*q,X+w-4,y-90-h*q+7),fillp('#FFE9B4',.6)) for q in(.82,.24)];X+=w+3
    c.drawRect(skia.Rect(x+44,y-610,x+896,y-550),soft('#1E0E08',.6,24));vol(c,rect(x+14,y-92,912,30,6),'#A06A45','#5A3420','#DDA878',8,(-6,-8));c.restoreToCount(c.getSaveCount())
def cupboard(c,x,y=Y0+40):
    """the end of the road"""
    ground(c,x+380,y+8,470,32,.55);c.drawRect(skia.Rect(x+20,y-90,x+740,y),lin('#1F1020','#3B1F33',0,y-90,0,y,.85))
    for q in(26,664): vol(c,poly([(x+q,y-80),(x+q+64,y-80),(x+q+46,y,8),(x+q+14,y,8)]),'#5F7F9E','#2B3F58','#A9C8E2',8,(-10,0))
    vol(c,poly([(x,y-1100),(x+760,y-1100),(x+760,y-74,16),(x,y-74,16)]),'#7FA6C4','#3A5878','#C6E0F0',36)
    for q in(34,392): vol(c,poly([(x+q,y-920,18),(x+q+334,y-920,18),(x+q+334,y-108,18),(x+q,y-108,18)]),'#8DB4D0','#44668A','#D8ECF8',22,(-20,-18));c.drawPath(poly([(x+q+34,y-880,12),(x+q+300,y-880,12),(x+q+300,y-146,12),(x+q+34,y-146,12)]),soft('#3F6184',.5,4));vol(c,poly([(x+q+38,y-876,12),(x+q+296,y-876,12),(x+q+296,y-150,12),(x+q+38,y-150,12)]),'#97BDD8','#5C80A2','#E4F3FC',16,(-14,-12));X=x+q+(306 if q<100 else 28);c.drawPath(circle(X+4,y-532,18),soft('#20344C',.6,6));vol(c,circle(X,y-540,17),'#F0C867','#8A5F18','#FFF3C6',5,(-6,-6))
def rug(c,x0,x1,y0=760,y1=1010):
    p=poly([(x0+70,y0),(x1-70,y0),(x1+60,y1),(x0-60,y1)],0);c.drawPath(shift(p,0,10),soft('#6B3414',.5,9));c.drawPath(p,lin('#B8505A','#D8747A',0,y0,0,y1));m=(y0+y1)/2;c.drawPath(poly([(x0+88,y0+26),(x1-88,y0+26),(x1+20,y1-34),(x0-20,y1-34)],0),strokep('#F3CFA0',9,.8))
    n=int((x1-x0)/190)
    for i in range(n): X=x0+110+i*(x1-x0-160)/n;c.drawPath(poly([(X,m),(X+70,m-44),(X+140,m),(X+70,m+44)],0),fillp('#F3CFA0',.42));c.drawPath(poly([(X+34,m),(X+70,m-22),(X+106,m),(X+70,m+22)],0),fillp('#8E3444',.55))
def socket(c,x,y):
    p=poly([(x-62,y-62,20),(x+62,y-62,20),(x+62,y+62,20),(x-62,y+62,20)]);c.drawPath(shift(p,8,10),soft('#1D4A47',.6,9));vol(c,p,'#FFFDF6','#C9BFA6','#FFFFFF',10,(-8,-8));c.drawPath(circle(x,y,40),lin('#D8CFB8','#FFFDF2',0,y-40,0,y+40));[c.drawPath(circle(x+d,y,7.5),fillp('#3A3340')) for d in(-17,17)]
class Room:
    """one long painting, drawn once"""
    X0,X1,YT,YB=-1000,10800,-420,1420
    def __init__(s,f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'room.png')):
        if not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime(__file__):
            S=skia.Surface(s.X1-s.X0,s.YB-s.YT);c=S.getCanvas();c.translate(-s.X0,-s.YT);wall(c,s.X0,s.X1);skirting(c,s.X0,s.X1);floor(c,s.X0,s.X1);s.dress(c);S.makeImageSnapshot().save(f,skia.kPNG)
        s.im=skia.Image.open(f);a=s.im.toarray(colorType=skia.kRGBA_8888_ColorType);s.fast=skia.Image.fromarray(cv2.blur(a,(57,1)),colorType=skia.kRGBA_8888_ColorType)
    def dress(s,c):
        def big(fn,x,y,k): c.save();c.translate(x,y);c.scale(k,k);fn(c,0,0);c.restore()
        rug(c,760,2050,772,1010);big(lamp,190,Y0+46,1.35);big(plant,2060,Y0+96,1.35);big(sofa,2640,Y0+62,1.75);big(books,5350-300,Y0+30,1.45);big(cupboard,6560,Y0+36,1.62);light(c,1000);light(c,8700);socket(c,9560,452);big(plant,10260,Y0+96,1.35);rug(c,8300,9560,772,1010)
    def draw(s,c,fast=False): c.drawImage(s.fast if fast else s.im,s.X0,s.YT,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
def cookie(c,x,y,r,rot=0.,bite=0,w=7.):
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));I=Ink(c,w);p=circle(0,0,r,r)
    for i in range(bite): p=pop(p,circle([-.55,-.02,.5][i]*r,[-.96,-1.10,-.98][i]*r,r*.33),'diff')
    I.shape(p,'#E8A94F','#B97A2A',None,(-r*.12,-r*.14));c.save();c.clipPath(p,doAntiAlias=True)
    for i in range(9): a=i*2.4;d=r*.78*math.sqrt((i+.5)/9);I.shape(circle(cos(a)*d,sin(a)*d,r*.115,r*.10),'#5B2C14','#3C1A0A',w*.42,(-2,-3))
    c.restore();c.drawPath(p,strokep(INK,w*.4));c.restore()
if __name__=='__main__':
    r=Room();a=r.im.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3];cv2.imwrite('room_s.png',cv2.resize(a,(2360,368),interpolation=cv2.INTER_AREA)[...,::-1])
