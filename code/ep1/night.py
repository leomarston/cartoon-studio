"""The living room at night, the monster's closet, and the snow of lint. nroom(c,cam,t,snow) draws it; NF() is the paint that puts a figure into the night."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from hall import *
import set2 as S2
from set2 import House,dk,Y0,HZ,WARM,KINDS
NIGHT=Zone(wall='#3D3B55',wall2='#35334B',lit='#8C9DB8',lit2='#7C8DA8',base='#2B293D',basel='#5A5E79',fl='#494553',fl2='#403D4B',fl3='#524D5C',flit='#93A3B8',flit2='#8494AA',gap='#24212F',line='#14121C',dark='#1B1926',deep='#100E18',motif='#474663')
SNC,SNL,SND='#B9AFC6','#DAD3E2','#9086A2'
def closet(b,z):
    """a door that never shuts properly"""
    b.area(cor([(-30,-1500),(640,-1500),(640,0),(-30,0)]),'#6B4433');b.area(cor([(20,-1500),(590,-1500),(590,0),(20,0)]),'#120D16')
    b.area(cor([(70,-1500),(96,-1500),(110,-60),(84,-60)]),'#2A1E28',False);b.area([(52,-60,0),(150,-70,0),(170,0,0),(40,0,0)],'#2A1E28',False)                       # a broom in the dark
    b.area([(590,-1500,0),(840,-1500,0),(840,46,0),(590,0,0)],'#8A5B41');b.area([(622,-1500,0),(806,-1500,0),(806,-760,0),(622,-740,0)],'#7A4E38');b.area([(622,-680,0),(806,-700,0),(806,-40,0),(622,-60,0)],'#7A4E38');b.area([(806+11*cos(t),-640+13*sin(t)) for t in np.linspace(0,2*pi,10,endpoint=False)],'#D8A648')
KINDS['closet']=(closet,(-50,-1510,880,70))
def lamp2(b,z): KINDS['lamp'][0](b,z)
def _LT(mul,add='#000000'):
    f=lambda h:[int(h[i:i+2],16)/255. for i in(1,3,5)];m,a=f(mul),f(add);return skia.ColorFilters.Matrix([m[0],0,0,0,a[0], 0,m[1],0,0,a[1], 0,0,m[2],0,a[2], 0,0,0,1,0])
NF=lambda k=1.:skia.Paint(ColorFilter=_LT('#C2CAE4','#070812'))
class Night(House):
    def thing(s,c,cam,k,X,y,sc,z,al=1.):
        d=dk(y);im,x0,y0=S2.sprite(k,z);q=d*sc;x=cam[0]+(X-cam[0])*d
        if abs(x-cam[0])*cam[2]>1000+1500*q*cam[2]: return
        c.save();c.translate(x,y);c.scale(q,q);c.drawImage(im,x0,y0,S2.SO,skia.Paint(ColorFilter=_LT('#7E88B4','#0A0A16')));c.restore()
NH=Night([(-90000,NIGHT)],[('closet',-1150,690,1.),('lamp',160,690,1.1),('pot',2420,730,1.),('sofa',3150,716,1.05),('shelf',4900,700,1.)],[(1020,1920),(-500,60)],[])
_r=[(hs(i,1),hs(i,2),hs(i,3)) for i in range(400)]
def drift(c,cam,y,amp,seed,col,lit,k=1.):
    """one line of snow at depth y"""
    d=dk(y);hw=1000/cam[2]+80;xs=np.linspace(cam[0]-hw,cam[0]+hw,70);wx=cam[0]+(xs-cam[0])/d
    top=y-amp*k*(.62+.38*np.sin(wx*.0031+seed)+.30*np.sin(wx*.0083+seed*2.1)+.16*np.sin(wx*.019+seed*3.3))*d;X=np.c_[xs,top];B=topath(np.vstack([X,[(xs[-1],1700),(xs[0],1700)]]));c.drawPath(B,fillp(col));c.save();c.clipPath(B,doAntiAlias=True);c.drawPath(topath(np.vstack([X,(X+np.array([-10,15*d+5]))[::-1]])),fillp(lit));c.restore();Pen(c,3.6).stroke(X,3.8,False,col=NIGHT.line)
def snowfloor(c,cam,k=1.,near=True):
    """k 0..1: first patches, then a blanket"""
    if k<=0: return
    if k<1:
        cx=cam[0];hw=1000/cam[2]+200
        for i,(a,b,e) in enumerate(_r[:240]):
            y=Y0+20+470*b;d=dk(y);X=-4200+9800*a;x=cx+(X-cx)*d
            if abs(x-cx)>hw: continue
            q=min(1.,max(0.,k*1.7-e*.7));r=(60+180*e)*d*q
            if r>3: c.drawPath(topath(cr([(x-r*1.5,y+r*.10),(x-r*.6,y-r*.20),(x+r*.5,y-r*.24),(x+r*1.5,y),(x+r*.6,y+r*.24),(x-r*.6,y+r*.26)],True,5)),fillp(SNC))
        if k<.55: return
        a=(k-.55)/.45
    else: a=1.
    c.saveLayerAlpha(None,int(255*min(1,a*1.4))) if a<1 else c.save()
    for y,am,sd,col,lit in((664,26,1.,'#A096B0','#C2B9CE'),(742,34,2.6,'#ADA3BC','#CDC5D8'),(846,40,4.1,SNC,SNL)): drift(c,cam,y,am,sd,col,lit,a)
    # the moon lies on it
    for x0,x1 in NH.lights:
        w=x1-x0;ye=1260.;of=60+360*(ye-Y0-40)/(970.-Y0);f=lambda X,y:cam[0]+(X-cam[0])*dk(y);[c.drawPath(topath(np.array([(f(x0+w*p-60,Y0+40),Y0+40),(f(x0+w*q-60,Y0+40),Y0+40),(f(x0+w*q-of,ye),ye),(f(x0+w*p-of,ye),ye)])),skia.Paint(AntiAlias=True,Color=C('#E9F1FA',.42*a))) for p,q in((0,.46),(.54,1.))]
    c.restore()
def snownear(c,cam,k=1.):
    if k>0: drift(c,cam,1040+(1-k)*340/cam[2]*.6,60,5.2,'#847A97','#A096B0',1.)
def lintfall(c,cam,t,n=120,seed=0,k=1.,sp=1.,col='#E4DEEA'):
    hw,hh=960/cam[2]+60,540/cam[2]+60
    for i in range(int(n*k)):
        d=.55+.9*hs(i,seed+4);v=(1.6+2.*hs(i,seed+1))*d*sp;x=(hs(i,seed+3)*2*hw+26*sin(t*.04+i))%(2*hw)-hw+cam[0];y=(hs(i,seed+2)*2*hh+t*v)%(2*hh)-hh+cam[1];r=(2.6+6.*hs(i,seed+5)**2)*d/max(.7,cam[2]);c.drawPath(topath(cr([(x-r*1.3,y),(x,y-r*.8),(x+r*1.4,y-r*.2),(x+r*.3,y+r*.9)],True,4)),fillp(col if d>.9 else SNC,.95))
def nair(c,cam,t,a=1.):
    d0=dk(Y0);ye=1260.;of=60+360*(ye-Y0-40)/(970.-Y0)
    for x0,x1 in NH.lights:
        X=cam[0]+(x0-cam[0])*d0;w=(x1-x0)*d0;c.drawPath(topath(np.array([(X+560,-900),(X+w+560,-900),(cam[0]+(x1-of-cam[0])*dk(ye),ye),(cam[0]+(x0-of-cam[0])*dk(ye),ye)])),skia.Paint(AntiAlias=True,Color=C('#9FC0F0',.10*a),BlendMode=skia.BlendMode.kScreen))
def nvig(c,a=.6): c.drawRect(skia.Rect(0,0,1920,1080),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(960,560),1240,[C('#0A0912',0.),C('#0A0912',0.),C('#0A0912',a)],[0,.5,1.])))
class nlayer:
    """with nlayer(c): everything drawn inside stands in the moonlight"""
    def __init__(s,c): s.c=c
    def __enter__(s): s.c.saveLayer(None,NF())
    def __exit__(s,*a): s.c.restore()
if __name__=='__main__':
    from vrumm2 import vac;import heads,time
    F=[]
    for cam,k in(((820,520,.62),0.),((820,520,.62),1.),((760,640,1.1),1.)):
        q=time.time();fr=Frame('#000000');c=fr.c;fr.world(cam);NH.back(c,cam);snowfloor(c,cam,k)
        with nlayer(c):
            shadow(c,330,907,250,20,a=.45);vac(c,300,905,1.18,4.8,seed=1,hd='34',hx=150,hy=-200,hr=.05,jaw=.3,bag=.4 if k else 1.1,tail=[(-420,-420),(-560,-160),(-900,-30),(-1300,-16)],plug=False,lid=(.3,.3),look=(.5,.2))
            if k: fluff(c,1200,958,1.3,4.8,seed=1,btn=0,hide='c')
        k and (snownear(c,cam),lintfall(c,cam,10));nair(c,cam,0);fr.end();nvig(c);F.append(fr.arr());print(time.time()-q)
    sheet(F,'night.png',1,1300)
