"""schluckauf.py: "The last bus", second one: hiccups. python3 schluckauf.py 480 1:0 1:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/bus2.mp4"""
from show import *
from cast2 import *
import fahrschein as F1
from fahrschein import SK_,SA,GA,OMX,OY,nob,boun,aussen,HAND,STOLZ,BUECK,SCHRECK,STUTZ,ARM_
BX,BS=1690.,1.12                                               # the big one, and how big
def hup(t,t0,h,d=0.,up=4.,dn=7.,n=.2):
    """what a hiccup does to somebody: up at once, down like a stone, one small bounce"""
    u=t-t0-d
    if u<=0: return 0.
    if u<up: return h*(1-(1-u/up)**2.2)
    if u<up+dn: return h*(1-((u-up)/dn)**2)
    u-=up+dn;b=up*.9
    return h*n*4*(u/b)*(1-u/b) if u<b else 0.
def quetsch(t,t0,d=0.,up=4.,dn=7.,a=.22): u=t-t0-d;return 1. if u<=0 else 1+a*.8 if u<up*.7 else 1+a*.3 if u<up+dn else 1-a*math.exp(-(u-up-dn)*.45)*cos((u-up-dn)*.9)
def sitzoma(c,t,hoch=0.,sq=1.,x=OMX,s=1.28,f=1,**q): c.save();c.translate(x,OY-hoch+ruck(t+3)*.3);c.scale(s*f/max(.6,sq)**.5,s*sq);oma(c,q,t=t);c.restore()
def grosser(c,t,h=0.,kh=0.,ks=1.,kir=None,x=BX,s=BS,kuchen=True,kx=0.,ka=0.,**q):
    """he, his cake, his hands. kh: how far the cake is up in the air. kir: where the cherry is (x,y over its place)"""
    q=dict(at=(0.,0.),**q);c.save();c.translate(x,OY+4-h+ruck(t+5)*.25);c.scale(s,s);berg(c,q,t=t);e=None
    if kuchen: e=torte(c,kx,-46-kh,ks,ka);(kir is not None) and kirsche(c,e[0]+kir[0],e[1]-8-kir[1],kir[2] if len(kir)>2 else 0.)
    pranken(c,q);c.restore()
def linien(c,x,y,r0,r1,n=12,w=10.,cl='#FFF8DC',seed=0): knall(c,x,y,r0,r1,n,w,cl,seed*.3)
# ================================================================== 1  through the window, from outside (0-94)
def s1(t):
    h=hup(t,54,38)+hup(t,80,52);hh=hup(t,54,40,1.)+hup(t,80,60,1.);wach=t>=54;b=2.4*sin(t*.09)
    lid=(1.,1.) if not wach else (0.,0.) if t not in(64,65,74,75) else (1.,1.);px=kv([(54,.0),(60,0),(63,.9),(69,.9),(72,-.9),(77,-.9),(80,0)],t);m='schnarch' if not wach else 'hick' if 54<=t<59 or 80<=t<86 else 'o' if t<70 else 'zu'
    def f(c):
        c.save();c.translate(0,3*sin(t*.8));c.save();c.translate(850,812-0);c.scale(1.72,1.72);c.translate(-1130,-742);sitz(c,1130);c.restore();c.save();c.translate(850,812-h*1.6);sq=quetsch(t,54,a=.16)*quetsch(t,80,a=.2);c.scale(2.05/sq**.5,2.05*sq);oma(c,dict(lid=lid,px=px,mouth=m,nod=.14*b*(not wach)+.10,cap=(0.,-hh,.10*sin(t*.7)*(hh>3)),hop=0.,ticket=not wach or True,arm=0.),t=t);c.restore();c.restore()
        for t0 in(54,80):
            if t0<=t<t0+5: linien(c,900,430,250+14*(t-t0),330+26*(t-t0),14,12.,seed=t0)
    sk=[0,-16,10,-5,2][t-80] if 80<=t<85 else [0,-8,5,-2][t-54] if 54<=t<58 else 0
    def go(c): z=1.0+.05*sm(0,54,t)+.08*sm(54,58,t);c.translate(960,540+sk+1.5*sin(t*1.7));c.scale(z,z);c.translate(-960,-520);fenster(c,t,f)
    return board(go,'#F0DFB4')
# ================================================================== 2  inside. everybody hops along (0-92)
def kir2(t):
    """the cherry has its own idea of time"""
    y=0.
    if 18<=t<36: u=(t-18)/18.;y=300*4*u*(1-u)*.55
    if 48<=t<80: u=(t-48)/32.;y=560*4*u*(1-u)
    return y
def s2(t):
    h=hup(t,16,44)+hup(t,46,84,0,5,9);k=kir2(t);kh=hup(t,16,30,2.)+hup(t,46,72,2.,5,9);bh=hup(t,16,8,2.)+hup(t,46,26,2.,5,9)
    ky=max(-1.,-k/170.) if k>4 else .5;kx=0. if t<48 else kv([(48,0),(56,0),(62,46),(70,-40),(78,0)],t)
    cam=(1.62+.05*sm(0,92,t)-.10*sm(46,52,t),1425,556-26*sm(48,60,t)*(1-sm(72,84,t)));sh=(0,hup(t,46,16,0,2,4))
    sw=lambda x:(.10*sin(t*.11+x*.02)+.9*boun(t,17,.5,.6,.12)*sin(x)+1.7*boun(t,47,.6,.6,.10)*sin(x*1.3))
    def go(c):
        c.translate(*sh);L=[lambda c:grosser(c,t,bh,kh,quetsch(t,18,a=.10)*quetsch(t,48,a=.16),(0. if t<48 else kv([(48,0),(60,30),(70,-26),(79,0)],t)-kx,max(0.,k-kh) if k>0 else 0.,k*.01),kx=kx,ka=.0,yaw=-.5 if t<14 else -.1+.004*kx,px=-.8 if t<14 or 30<=t<46 else 0.,py=ky if t>=18 else .2,nod=-.25*sm(50,58,t)*(1-sm(70,78,t)),lid=(.2,.2) if t<16 or 38<=t<46 else (-.1,-.1) if k>4 else (.1,.1),mouth='smile' if t<16 or t>82 else 'o' if k>4 else 'zu',brow=6. if k>4 else 0.,hut=(0,-hup(t,16,20,3)-hup(t,46,60,3,5,9),.1*sin(t)*(t>46 and t<62)),hl=(-70.+kx,-64.-kh*.35),hr=(74.+kx,-64.-kh*.35)),
           lambda c:sitzoma(c,t,h,quetsch(t,16,a=.14)*quetsch(t,46,a=.24,up=5,dn=9),lid=(0.,0.) if t not in(28,29,40) else (1.,1.),px=kv([(0,.3),(16,0),(26,.9),(38,.9),(44,0)],t),mouth='hick' if 16<=t<21 or 46<=t<53 else 'zu',cap=(0,-hup(t,16,34,1)-hup(t,46,90,1,6,10),.2*sin(t*.6)*(46<t<62)),h=(lerp(66,50,sm(24,30,t)*(1-sm(44,46,t))+sm(64,70,t)),lerp(-66,-128,sm(24,30,t)*(1-sm(44,46,t))+sm(64,70,t))),ha=-2.3 if 27<=t<45 or t>66 else None,bend=1 if 26<=t<45 or t>65 else -1,kind='flach' if 27<=t<45 or t>66 else 'griff',ticket=t<20)]
        for t0,r in((16,120),(46,170)):
            if t0<=t<t0+5: L.append(lambda c,t0=t0,r=r:linien(c,OMX+20,OY-190-h,r+12*(t-t0),r+60+26*(t-t0),12,9.,seed=t0))
        drin(c,t,cam,L,sway=sw)
    return board(go)
# ================================================================== 3  not on his bus. seen from her knees (0-104)
WAG=lambda t:dict(STOLZ,chest=(8.,-386.),head=(24.,-468.),tilt=.06,yaw=.6,hl=(-96.,-250.),hr=(150.+20*sin(t*.62),-440.),br=1,kr='zeig',ar=-1.5+.42*sin(t*.62-.6),lid=(.34,.34),ang=.6,brow=(2.,2.),mouth='runter',px=.4,py=.6,stache=.3)
STARR=dict(WAG(20),pel=(0.,-240.),chest=(0.,-398.),head=(6.,-486.),hr=(140.,-470.),lid=(-1.,-1.),pr=.55,ang=-.4,brow=(18.,18.),mouth='o',px=.2,py=0.,hl=(-120.,-300.),kl='offen',bl=-1)
IDEE=dict(STOLZ,chest=(-6.,-398.),head=(0.,-486.),tilt=-.08,yaw=.7,hr=(120.,-590.),br=1,kr='zeig',ar=-1.5,lid=(-.4,-.4),ang=-.3,brow=(16.,16.),mouth='smile',px=.3,py=-.3,stache=1.6)
x3=lambda t:1984-24*min(t,22) if t<22 else 1456.
K3=Act(C0,[(0,lambda t:gang(t,-24.,15.,D0=150.,lift=60.)),(21,WAG,7,'pop'),(51,STARR,3,'snap'),(74,dict(HAND,hr=(60.,-400.),kr='zeig',br=1,ar=-2.3,lid=(.5,.5),ang=.2,px=.2,py=-.6,mouth='zu'),8,'soft'),(88,IDEE,5,'pop')],x=x3,y=lambda t:FLO-hup(t,50,120,0,6,11),sc=SK_,face=-1)
def s3(t):
    h=hup(t,48,74,0,5,9);cam=(1.16,1330-20*sm(20,40,t),604);cp=-hup(t,50,150,2,8,14)
    def go(c):
        c.save();blick(c,1.55,1.02,oben=0.);c.translate(0,hup(t,50,16,0,2,4))
        L=[lambda c:sitzoma(c,t,h,quetsch(t,48,a=.24,up=5,dn=9),lid=(0.,0.) if t not in(30,31) else (1.,1.),px=.7,mouth='hick' if 48<=t<55 else 'zu',cap=(0,-hup(t,48,80,1,6,10),.2*sin(t*.6)*(48<t<62)),h=(50,-126) if t<47 or t>66 else (90,-90),bend=1 if t<47 or t>66 else -1,ha=-2.3 if t<47 or t>66 else None,kind='flach' if t<47 or t>66 else 'offen',ticket=False),
           lambda c:boden(c,x3(t),FLO+2,96),lambda c:K3.draw(c,t,cap=(6. if t>74 and t<88 else 0.,cp,.5*sin(lin(52,74,t)*pi)+(.16 if 74<=t<88 else 0)))]
        if 88<=t<95: L.append(lambda c:linien(c,x3(t)-128,FLO-800,34+9*(t-88),70+15*(t-88),9,9.,'#F2C14E'))
        if 48<=t<53: L.append(lambda c:linien(c,OMX+20,OY-250,170+12*(t-48),230+26*(t-48),12,9.))
        drin(c,t+92,cam,L,sway=lambda x:.10*sin(t*.11+x*.02)+1.4*boun(t,49,.6,.6,.10)*sin(x*1.3));c.restore()
    return board(go)
# ================================================================== 4  a glass of water (0-116)
GLAS=lambda t:dict(BUECK,pel=(-36.,-216.),chest=(30.,-352.),head=(70.,-428.),tilt=.12,hr=(kv([(0,150),(12,196),(18,226),(52,226),(60,180)],t),kv([(0,-300),(12,-290),(18,-292),(52,-292),(60,-250)],t)),br=1,kr='griff',ar=0.,lid=(.2,.2),ang=0.,brow=(6.,6.),mouth='smile',px=.6,py=.2)
HORCH=dict(BUECK,pel=(-40.,-212.),chest=(40.,-344.),head=(122.,-404.),tilt=.10,yaw=.9,hr=(120.,-230.),kr='griff',br=-1,ar=.6,lid=(.3,.3),ang=.1,brow=(12.,4.),mouth='zu',px=.9,py=0.)
NASS=dict(pel=(-14.,-232.),chest=(-10.,-386.),head=(-6.,-466.),tilt=-.04,yaw=.5,hl=(-96.,-224.),hr=(110.,-222.),kr='griff',br=-1,ar=1.4,lid=(1.,1.),ang=0.,mouth='runter',stache=-2.6,brow=(-4.,-4.))
K4=Act(C0,[(0,GLAS),(58,HORCH,9,'soft'),(73,dict(NASS,chest=(-40.,-376.),head=(-52.,-456.),tilt=-.22),3,'snap'),(80,NASS,10,'soft'),(98,dict(NASS,lid=(.30,1.),px=.8),4,'snap')],x=1500.,y=FLO,sc=SK_,face=-1)
def s4(t):
    h=hup(t,72,60,0,5,9);voll=1-sm(20,48,t);bk=sm(22,50,t)*(1. if t<72 else 0.);cam=(1.94+.22*sm(54,68,t)-.18*sm(72,76,t),1325,540)
    def go(c):
        q=K4.pre(t);w=K4.world(q['hr'],t);a=-kv([(0,0),(16,0),(22,.5),(48,1.25),(54,1.1),(60,.2)],t)
        gl=lambda c:(glas(c,w[0]-20,w[1]+26,a+(.3 if t>=73 else 0),voll if t<60 else 0.,1.25),finger(c,w[0]-26+6,w[1]-6,pi,GL,3,1.2))
        L=[lambda c:sitzoma(c,t,h,quetsch(t,72,a=.26,up=5,dn=9)*(1+.02*sin(t*1.3)*(54<t<72)),lid=(.5,.5) if 20<=t<50 else (0.,0.) if t not in(60,61) else (1.,1.),px=.8 if t<20 or t>=50 else .4,mouth='hick' if 72<=t<82 else 'o' if 14<=t<22 else 'smile' if t>96 else 'zu',backe=bk,rot=.5*sm(56,71,t)*(t<72),cap=(0,-hup(t,72,70,1,6,10),0.),h=(58,-58),bend=1,ticket=False,kind='ruhe'),lambda c:boden(c,1500,FLO+2,96),lambda c:K4.draw(c,t),gl]
        if 72<=t<80:                                             # it all comes back
            u=t-72;x0,y0=OMX+50,OY-178-h;x1=lerp(x0,1462,min(1.,(u+1)/2.));wd=30 if u<5 else 30-9*(u-4)
            L.append(lambda c:Pic(c,5.).group([(tube([(lerp(x0,x1,max(0,(u-4)/4.)),lerp(y0,FLO-488,max(0,(u-4)/4.))),((x0+x1)/2,(y0+FLO-498)/2-16),(x1,FLO-498)],[wd*.5,wd*.9,wd*1.2]),'#8FD0F0')],[(tube([(x0,y0-6),((x0+x1)/2,(y0+FLO-498)/2-26),(x1,FLO-510)],[4,6,8]),'#E4F5FC')]) if wd>4 else None)
        if t>=73: L.append(lambda c:tropfen(c,1430,FLO-498,t-73,26,3,v=1.25))
        if 80<=t: 
            for i in range(4): u=((t-80)+i*9)%30;L.append(lambda c,u=u,i=i:tropfen(c,0,0,99) if u>18 else Pic(c,3.6).group([(blob([(1500-(70,26,-20,92)[i],FLO-(520,470,440,250)[i]+u*u*.8-11,0),(1500-(70,26,-20,92)[i]+7,FLO-(520,470,440,250)[i]+u*u*.8+2),(1500-(70,26,-20,92)[i],FLO-(520,470,440,250)[i]+u*u*.8+8),(1500-(70,26,-20,92)[i]-7,FLO-(520,470,440,250)[i]+u*u*.8+2)]),'#8FD0F0')]))
        drin(c,t+196,cam,L)
    return board(go)
# ================================================================== 5  somebody has to frighten her (0-150)
ZAEHL=lambda t:dict(STOLZ,chest=(0.,-380.),head=(20.,-462.),tilt=.08,yaw=.8,hr=(176.,-430.-34*abs(sin((t-6)*pi/9.))*(6<=t<33)),br=1,kr='zeig',ar=-1.3,lid=(.45,.45),ang=.5,mouth='smile',px=.7,py=-.1,stache=1.4,brow=(8.,0.))
KRALL=lambda t:dict(pel=(0.,-250.),chest=(8.,-404.),head=(30.,-486.),tilt=.10,yaw=-.7,hl=(96.+3*sin(t*2.3),-500.),kl='griff',bl=1,al=-.6,hr=(180.+3*sin(t*2.3+1),-440.),kr='griff',br=1,ar=-.3,fl=(60.,-130.+4*sin(t*2.5),.4),fr=(110.,-90.+4*sin(t*2.7),.3),lid=(-1.,-1.),pr=.45,eye=1.15,ang=-.8,brow=(20.,20.),mouth='zaehne',px=-.6,py=0.,stache=2.)
K5=Act(C0,[(0,ZAEHL),(33,dict(ZAEHL(0),hr=(120.,-560.),ar=-1.6),5,'pop'),(41,SCHRECK,4,'snap'),(52,KRALL,2,'lin')],x=lambda t:1430. if t<50 else 1500.,y=lambda t:FLO if t<50 else FLO-130,sc=SK_,face=lambda t:-1 if t<50 else 1)
def s5(t):
    gr=EASE['pop'](lin(37,46,t))*(1-sm(92,106,t));s=1.06+2.05*gr;dk=sm(38,43,t)*(1-sm(90,102,t))
    cam=(1.12,1130,560) if t<36 else (1.12-.10*sm(36,44,t)+.0*t,1130-60*sm(36,44,t),556);cam=(cam[0]+.52*sm(124,134,t),cam[1]+500*sm(120,132,t),cam[2]-30*sm(120,132,t))
    zit=(5*sin(t*3.1),4*sin(t*2.7)) if 44<=t<62 else (0,0);h=hup(t,108,96,0,5,9);wo=lin(109,124,t)
    dreht=t>=58;pat=(-46-0*t,-196-9*sin((t-70)*.8)*(70<=t<92))
    def go(c):
        L=[]
        def geist(c):
            x,y=780.,FLO if t>-1 else 0
            if t<109: q=dict(px=.8 if t<37 else .75 if t<96 else .6,py=0. if t<37 else .5,yaw=.5,lid=(.35,.35) if t<37 else (.15,.15) if t<74 else (.0,.0) if t<84 else (.4,.4),ang=(.0 if t<37 else .55*(1-sm(72,80,t))),mouth='grins' if t<37 else 'maul' if t<76 else 'smile',ears=.2 if t<37 else 1.4*(1-sm(72,80,t)),hl=(-126.,-176.) if 40<=t<74 else None,hr=(130.,-190.) if 40<=t<74 else None,lean=.0+.24*gr,sq=1-.35*sin(pi*lin(33,38,t))+.05*sin(t*1.9)*(44<=t<62),low=.35*sm(78,86,t),t=t);nob(c,x,y,s,1,**q)
            elif wo<1: a=wo;nob(c,x-900*a+0*t,y-120-520*sin(a*2.6)+150*sin(a*16),1.06*(1-.3*a),1,t,sq=.62+.2*sin(t*1.8),lean=-.8,eye=1.3,pr=.6,mouth='o',ears=1.2,px=0.)
        L.append(geist)
        L.append(lambda c:sitzoma(c,t,h,quetsch(t,108,a=.26,up=5,dn=9),f=-1 if dreht else 1,x=OMX+(16 if dreht else 0),lid=(1.,1.) if t in(57,58,59,86,87) else (.1,.1),px=.6,mouth='hick' if 108<=t<116 else 'smile' if t>=64 else 'zu',nod=-.35*sm(60,66,t)*(1-sm(100,106,t)),cap=(0,-hup(t,108,96,1,6,11),0.),h=(lerp(66,96,sm(62,69,t)*(1-sm(92,100,t))),lerp(-66,-206-8*sin((t-70)*.8),sm(62,69,t)*(1-sm(92,100,t)))),kind='flach' if 62<=t<100 else 'ruhe',bend=1 if 60<=t<102 else -1,ticket=False))
        L.append(lambda c:grosser(c,t,hup(t,108,20,2),hup(t,108,40,2),1.,(0.,hup(t,108,150,3,8,11)),yaw=-.6 if t<118 else .35,px=-.7 if t<118 else .8,py=.0 if t<118 else -.3,lid=(.1,.1) if t<41 or t>70 else (-.2,-.2),mouth='smile' if t<41 or t>118 else 'o' if t<70 else 'zu',brow=10.*(41<=t<70)))
        if t<50: L+=[lambda c:boden(c,1430,FLO+2,96),lambda c:K5.draw(c,t)]
        else: L.append(lambda c:(c.save(),c.translate(2010,FLO-190),c.scale(-SK_,SK_),schaffner(c,{**C0,**KRALL(t),'at':(0.,0.)}),c.restore()))
        if 108<=t<113: L.append(lambda c:linien(c,OMX+20,OY-250,170+12*(t-108),240+26*(t-108),12,9.))
        c.translate(*zit);drin(c,t+312,cam,L)
        if dk>0:                                                 # it gets dark, and somebody is lit from below
            c.resetMatrix();G=Pic(c);G.fill(R4(0,0,1920,1080),'#150B3A',.52*dk)
            c.save();c.translate(*zit);kam(c,cam);geist(c);sitzoma(c,t,h,1.,f=-1 if dreht else 1,x=OMX+(16 if dreht else 0),lid=(1.,1.) if t in(57,58,59,86,87) else (.1,.1),px=.6,mouth='smile' if t>=64 else 'zu',nod=-.35*sm(60,66,t)*(1-sm(100,106,t)),h=(lerp(66,96,sm(62,69,t)*(1-sm(92,100,t))),lerp(-66,-206-8*sin((t-70)*.8),sm(62,69,t)*(1-sm(92,100,t)))),kind='flach' if 62<=t<100 else 'ruhe',bend=1 if 60<=t<102 else -1,ticket=False) if dk>.5 else None;c.restore()
    return board(go)
# ================================================================== 6  nobody breathes (0-100)
FA=(('#F2A63C','#E08A2C'),('#4FB3C8','#3A97B0'),('#F6C9D6','#E8A9BE'),('#6FA85E','#5A924C'))
def s6(t):
    ORD=(0,10,20,30);w=1920/4.
    def go(c):
        G=Pic(c,8.);G.fill(R4(0,0,1920,1080),INK);hic=76
        for i,a in enumerate(ORD):
            u=EASE['pop'](lin(a,a+7,t));y0=(1-u)*1150*(1 if i%2 else -1)-hup(t,hic,130+30*i,i*.8,5,9);x0=i*w;p=poly([(x0+(26 if i else -10),-20+y0),(x0+w+(26 if i<3 else 10),-20+y0),(x0+w-(26 if i<3 else -10),1100+y0),(x0-(26 if i else 10),1100+y0)])
            if u<=0: continue
            b=sm(a+6,66,t) if t<hic else 0.;b*=(1+.05*sin(t*1.7+i)*sm(40,70,t));r=sm(30,72,t) if t<hic else .25;z=(5*sm(46,72,t)*sin(t*2.9+i*2),4*sm(46,72,t)*sin(t*3.3+i)) if t<hic else (0,0)
            def bild(c,i=i,b=b,r=r):
                G=Pic(c,8.);cx,cy=x0+w/2,560+y0;G.fill(R4(x0-60,-60+y0,w+120,1260),FA[i][0]);[G.fill(poly([(cx,cy),polar((cx,cy),k*pi/8+t*.012,1100),polar((cx,cy),k*pi/8+pi/16+t*.012,1100)]),FA[i][1]) for k in range(16)]
                e=(0.,0.) if t<hic else (1.,1.) if hic+3<t<hic+10 else (.1,.1);pr=1-.35*sm(40,72,t) if t<hic else .9;ph=t>=hic+2 and t<hic+16
                c.save();c.translate(cx+z[0],cy+z[1])
                if i==0: c.translate(0,20);c.scale(1.75,1.75);hh=hup(t,hic,70,1,6,10);oma_v(c,dict(lid=(0.,0.),pr=pr,backe=b,rot=r,mouth='hick' if hic<=t<hic+9 else 'zu',hop=hh,brow=8*b,px=.0,py=0.))
                elif i==1: c.translate(0,470);c.scale(1.62,1.62);berg(c,dict(yaw=0.,lid=e,backe=b*.8,rot=r,mouth='o' if ph else 'zu',px=-.6 if t<40 else 0.,pr=pr,brow=8*b,hut=(0.,-hup(t,hic,50,2),0.)))
                elif i==2: c.translate(0,330);c.scale(3.1,3.1);nobody(c,dict(yaw=0.,px=0.,lid=e,backe=b,rot=r,mouth='o' if ph else None,pr=pr,ears=.3+.5*b,sq=1+.05*b))
                else: c.translate(0,130);c.scale(2.05,2.05);kopf_v(c,dict(backe=b,rot=r,lid=(-.2-.5*b,)*2 if t<hic else e,pr=pr,mouth='o' if ph else 'zu',ang=0.,brow=(10.*b,10.*b),stache=.4+.8*b,px=0.,cap=(0.,-hup(t,hic,60,3),0.)),lw=6.)
                c.restore()
                if ph:                                           # and out it goes
                    for k in range(3): v=(t-hic-2+k*2)/14.;staub(c,cx+(-1 if k%2 else 1)*(70+230*v),cy+90-30*k,v,46,k+i,'#FFFFFF','#DCE6F2')
            G.clip(p,lambda:bild(c));c.drawPath(p,skia.Paint(AntiAlias=True,Color=col('#F6EBD0'),Style=skia.Paint.kStroke_Style,StrokeWidth=16));c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    return board(go,INK)
# ================================================================== 7  from outside (0-70)
def s7(t):
    bx=-300+9*t;h=560*(lambda u:4*u*(1-u))(lin(16,52,t)) if t>=16 else 0.;vor=sm(9,15,t)*(1-sm(15,17,t));nach=boun(t,52,1.,.8,.2) if t>=52 else 0.;sq=1-.16*vor+.12*(16<=t<24)*(1-lin(16,24,t))-.20*nach;cam=(.80-.04*sm(16,30,t)*(1-sm(44,52,t)),790+9*t,402-.36*h-60*sm(16,30,t)*(1-sm(46,54,t))*0)
    ro=-6*sm(16,22,t)+15*sm(26,48,t)-9*sm(48,53,t)
    def go(c):
        c.save();kam(c,cam);c.translate(0,0);o=(t*26)%WS;n=pic_('nacht')
        for d in(-WS,0,WS): c.drawImage(n,float(9*t-o+d),0.,SMP)
        c.save();c.translate(9*t,0);G=Pic(c);G.fill(poly([(bx-9*t+60+h*.2,872),(bx-9*t+1960-h*.2,872),(bx-9*t+1900-h*.2,902),(bx-9*t+10+h*.2,902)]),'#17142A',.45*(1-h/900.));c.restore()
        c.save();c.translate(bx+1000,64+808-h);c.rotate(ro);c.scale(1/sq**.6,sq);c.translate(-1000,-808);bus(c,0.,True,bx/110.);c.restore()
        if 16<=t<23: knall(c,bx+1000,880,300+60*(t-16),520+80*(t-16),13,20.)
        for i in range(9): staub(c,bx+200+i*200,888,(t-52-(i%3))/16.,56,i,'#B9A9D8','#8C7AB8')
        for i in range(5): staub(c,bx+300+i*330,888,(t-17-(i%3))/16.,50,i+9,'#B9A9D8','#8C7AB8')
        if t>=52: u=t-52;x=bx+1360+26*u;y=770-abs(150*sin(u*.42))*math.exp(-u*.07)+90;G=Pic(c,7.);G.group([(ell(x,y,48,48),'#C9D3E4')],[(ell(x-12,y+12,48,48),'#8894B0'),(ell(*polar((x,y),u*.6,24),8,8),INK)])
        c.restore()
    return board(go)
# ================================================================== 8  there is no floor any more (0-92)
def s8(t):
    z=sm(0,10,t);f=lin(50,58,t)**2;b=1-sm(58,60,t);fl=lambda A,B,ph=0.:(A[0]+(B[0]-A[0])*EASE['out'](lin(0,46,t)),A[1]+(B[1]-A[1])*EASE['out'](lin(0,46,t))+10*sin(t*.12+ph))
    ld=t>=58;cam=(1.02+.03*z,1400,540);sh=(0,(26,-18,10,-5,2)[t-58]) if 58<=t<63 else (0,0)
    def lage(A,B,C,ph=0.): p=fl(A,B,ph);return (lerp(p[0],C[0],f),lerp(p[1],C[1],f))
    def go(c):
        c.translate(*sh);L=[]
        # the big one, slowly turning; afterwards he sits as if nothing had been
        p=lage((BX,OY-150),(BX+130,OY-60),(BX,OY+4),1.);a=-.9*sm(4,46,t)*(1-f)
        def gb(c):
            q=dict(yaw=.0 if not ld else -.1,px=0. if not ld else -.3,py=-.6 if not ld else .0,lid=(-.2,-.2) if not ld else (.1,.1),mouth='o' if t<72 else 'zu',brow=12. if not ld else 4.,hl=(-150.,-250.+16*sin(t*.2)) if not ld else (-96.,-50.),hr=(156.,-236.+16*sin(t*.2+2)) if not ld else (110.,-50.),hut=(0,-60*z*(1-f),0.),sq=1. if not ld else quetsch(t,47,a=.2))
            c.save();c.translate(*p);c.scale(BS,BS);c.translate(0,-190);c.rotate(math.degrees(a));c.translate(0,190);berg(c,q);pranken(c,q);c.restore()
        L.append(gb)
        q0=lage((OMX,OY-120),(OMX-250,OY-170),(OMX,OY),2.);L.append(lambda c:sitzoma(c,t,OY-q0[1],1. if not ld else quetsch(t,47,a=.2),x=q0[0],lid=(0.,0.) if t not in(20,21,66,67) else (1.,1.),px=.3,mouth='o' if t<62 else 'zu',cap=(8*z*(1-f),-90*z*(1-f)-hup(t,58,30,1),.3*z*(1-f)),h=(110,-120+10*sin(t*.2)) if not ld else (66,-66),kind='offen' if not ld else 'ruhe',ticket=False))
        # he swims
        k=lage((1440,FLO-420),(1400,FLO-560),(BX+8,OY-60),.5);sw=sin(t*.34);ro=lerp(-70+16*sin(t*.1),0,f)
        def gs(c):
            c.save();c.translate(*k);c.rotate(ro if not ld else 0);c.scale(SK_,SK_)
            if not ld: c.translate(0,300);schaffner(c,{**C0,'hl':(-190.,-470.+70*sw),'kl':'offen','bl':-1,'hr':(190.,-470.-70*sw),'kr':'offen','br':1,'fl':(-60.,-30.-50*sw,.5),'fr':(60.,-30.+50*sw,.5),'lid':(-1.,-1.),'pr':.6,'mouth':'schrei','jaw':.7,'brow':(18.,18.),'ang':-.5,'cap':(0.,-50.*z,.2),'coat':.8*sw,'yaw':.5})
            else: s_=quetsch(t,47,a=.25);c.scale(1/s_**.5,s_);schaffner(c,{**C0,**F1.SIT,'hl':(-60.,-70.),'kl':'ruhe','hr':(70.,-64.),'br':1,'kr':'ruhe','ar':None,'fl':(104.,60.,.5),'fr':(140.,52.,.5),'lid':(1.,1.) if t<66 or t>=73 else (-.5,-.5),'py':-1. if t<73 else 0.,'px':0.,'mouth':'runter','stache':-.8,'tilt':0.,'cap':(0.,0.,0.),'bag':False,'yaw':.3,'brow':(12.,12.)})
            c.restore()
        L.append(gs)
        # nobody is flat against the ceiling
        nn=lage((760,300),(560,236),(2010,FLO),0.);L.append(lambda c:(c.save(),c.translate(*nn),c.rotate(180*(1-f)),nobody(c,dict(sq=.55 if not ld else quetsch(t,47,a=.4),lid=(0.,0.),px=.3 if not ld else -.6,py=-.2 if not ld else -.5,eye=1.15,pr=.7,mouth='o' if t<74 else 'grins',ears=.8,hem=t*.05),t=t),c.restore()))
        # the cake is last. it always is
        KY=OY-60-SK_*256-SK_*1.16*128
        if t<73: u=sm(0,46,t);y=lerp(OY-150,330,u) if t<56 else lerp(330,KY+18,((t-56)/17.)**2);x=lerp(BX,BX+8,u)+26*sin(t*.05);a=.6*sin(t*.09)*(t<56)+.6*sin(56*.09)*(1-lin(56,70,t))*(t>=56);L.append(lambda c:torte(c,x,y,1.,a))
        else: s_=1-.42*math.exp(-(t-73)*.25)*cos((t-73)*.8);L.append(lambda c:torte(c,BX+10,KY+44,.86*s_,.06*sin((t-73)*.7)*math.exp(-(t-73)*.12)))
        kk=(lerp(BX,BX-60,sm(0,46,t)),lerp(OY-290,200,sm(0,46,t))) if t<62 else (lerp(BX-60,BX+10,lin(62,81,t)),lerp(200,KY-84,lin(62,81,t)**2)) if t<81 else (BX+10,KY-84-hup(t,81,34,0,4,5));L.append(lambda c:kirsche(c,kk[0],kk[1],t*.12 if t<81 else 0.,1.15))
        if 73<=t<79: L.append(lambda c:linien(c,BX+10,KY,130+12*(t-73),190+22*(t-73),13,10.))
        if t>=73: L.append(lambda c:tropfen(c,BX+10,KY+30,t-73,12,5,'#FFF8EC',.8,.8,(6,13)))
        for i in range(6): L.append(lambda c,i=i:staub(c,1000+i*180,FLO,(t-58-(i%3))/15.,36,i))
        drin(c,t+632,fit(cam),L,v=.6 if t<58 else 1.,sway=lambda x:pi*.9*z*(1-f)*(1 if int(x/140)%2 else -1)+.08*sin(t*.3+x) if t<58 else 1.6*boun(t,58,.8,.6,.09)*sin(x))
    return board(go)
# ================================================================== 9  he has had enough (0-92)
def s9(t):
    weg=sm(40,48,t)
    def go(c):
        if t<50:
            c.translate(960,540+22*boun(t,17,1.,.9,.14));c.scale(1.9,1.9);c.translate(-960,-170);scheibe(c,60+t-.5*max(0,t-15),1-sm(15,19,t));cockpit(c)
            spiegel(c,dict(lid=(kv([(0,.35),(6,.35),(9,1.),(22,1.),(25,.55),(38,.55)],t),)*2,px=kv([(0,0),(26,0),(30,.9),(50,.9)],t),ang=kv([(0,.2),(20,.6),(26,1.)],t),low=.14,py=0.)) if weg<=0 else spiegel(c,dict(lid=(.55,.55),px=.9,ang=1.,low=.14))
            if weg>0:                                            # he goes out of his own mirror
                m=rrect(660,56,600,190,60)
                def leer():
                    G=Pic(c,8.);x=960+760*weg;G.fill(R4(640,40,700,240),'#8FC4D0');G.fill(R4(640,40,700,120),'#3B6F78');c.save();c.translate(760*weg,0);G.group([(blob([(700,300,0),(660,180),(690,60),(780,20),(1140,20),(1230,60),(1262,180),(1220,300,0)]),'#F0BC93')],[(R4(620,0,190,320),'#C98A72')]);[(G.fill(ell(960+sg*96,150,70,56),'#FFFDF4'),G.line([(960+sg*96-84,96+sg*24),(960+sg*96,78),(960+sg*96+84,96-sg*24)],24.,'#3A2F3E',(.7,.7))) for sg in(-1,1)] if weg<.4 else None;c.restore();G.fill(poly([(1090,40),(1150,40),(1080,260),(1020,260)]),'#FFFFFF',.22)
                Pic(c,8.).clip(m,leer);c.drawPath(m,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=9))
        else:
            u=.86*sm(56,88,t);z=1.0+.16*sm(50,92,t);c.translate(960,540);c.scale(z,z);c.translate(-960,-560);scheibe(c,76.,0.);cockpit(c);dreher(c,u)
    return board(go,'#24555F')
# ================================================================== 10  nobody has ever seen his face (0-128)
def gruppe(c,t,A,licht=0.):
    """all of them, from where he sits. A: per head (lid, pr, px, py, mouth, brow), eyes as wide as they go"""
    gasse(c,t,0. if licht else 1.);reihe(c,360,1010,1.35,.2);reihe(c,1500,1010,1.7,.2)
    c.save();c.translate(700,560);c.scale(1.35,1.35);nobody(c,dict(yaw=.1,sq=1.,at=(0.,150.),**A['n']),t=t);c.restore()
    c.save();c.translate(1490,960);c.scale(1.36,1.36);q=dict(yaw=-.25,**A['b']);berg(c,q);pranken(c,{**q,'hl':(-60.,-50.),'hr':(80.,-40.)});c.restore()
    c.save();c.translate(985,700);c.scale(1.28,1.28);kopf_v(c,A['k'])
    if A.get('kuchen',True): e=torte(c,0,-176,.86,.02*sin(t*.2),True)
    c.restore();c.save();c.translate(400,640);c.scale(1.62,1.62);oma_v(c,A['o'],t=t);c.restore()
def s10(t):
    T0=dict(n=20,k=27,b=34,o=41);W_=lambda k:sm(T0[k],T0[k]+4,t);bl=lambda k:(1.,1.) if t in{'n':(104,105),'k':(108,109),'b':(112,113),'o':(116,117)}[k] else None
    A=dict(n=dict(lid=bl('n') or (.2*(1-W_('n')),)*2,px=0.,py=0.,pr=1-.55*W_('n'),eye=1+.25*W_('n'),mouth='wob' if W_('n')>.5 else None,ears=-.9*W_('n')),k=dict(lid=bl('k') or (.4-1.4*W_('k'),)*2,pr=1-.5*W_('k'),eye=1+.18*W_('k'),brow=(20*W_('k'),)*2,ang=-.5*W_('k'),mouth='runter' if W_('k')<.5 else 'o',px=0.,py=0.,stache=-1+1.6*W_('k'),hl=(-100.,-240.),hr=(100.,-240.),bag=False),b=dict(lid=bl('b') or (.2-.2*W_('b'),)*2,pr=1-.5*W_('b'),eye=1+.3*W_('b'),brow=14*W_('b'),mouth='zu' if W_('b')<.5 else 'o',px=-.2,py=0.),o=dict(lid=bl('o') or (.2*(1-W_('o')),)*2,pr=1-.6*W_('o'),eye=1+.12*W_('o'),brow=14*W_('o'),mouth='zu' if W_('o')<.4 else 'o'))
    s_=EASE['soft'](lin(4,46,t))*(1-EASE['soft'](lin(88,104,t)))
    def go(c):
        z=1.+.07*sm(0,86,t);c.translate(960,540);c.scale(z,z);c.translate(-960,-540);gruppe(c,t*0,A,1.)
        # what falls on them: his head, as a shadow, and it turns
        if s_>0:
            G=Pic(c);x=2700-1740*s_;n=sm(20,60,t)*(1-sm(88,96,t));a=.62
            p=blob([(x-560,1300,0),(x-520,980),(x-330,840),(x-190,800),(x-210,560),(x-190,330),(x-120,210),(x+120,210),(x+190,330),(x+210,560),(x+190,800),(x+330,840),(x+520,980),(x+560,1300,0)]);ns=blob([(x-180,430),(x-190-190*n,520),(x-200-170*n,580),(x-190,620)]);cp=blob([(x-190,300,0),(x-250-40*n,270),(x-200,150),(x+200,150),(x+230,290,0)]);u=skia.Op(skia.Op(p,ns,skia.kUnion_PathOp),cp,skia.kUnion_PathOp);G.fill(u,'#140A36',a);c.save();c.clipPath(u,skia.ClipOp.kDifference,True);G.fill(R4(-300,-300,2600,1800),'#140A36',.20*s_);c.restore()
        # one cherry can't stand it
        if t<72: kirsche(c,985,700-1.28*(176+122*.86)-12+2*sin(t*2.2)*(t>50),0.05*sin(t*2.2)*(t>50),1.45)
        elif t<100: u=t-72;kirsche(c,985+5.2*u,700-1.28*(176+122*.86)-12-9*u+1.35*u*u,u*.3,1.45) if 700-300-9*u+1.35*u*u<1150 else None
        if t>=46 and t<100: v=((t-46)%27)/27.;Pic(c,4.6).group([(blob([(1150,470+230*v*v-18,0),(1161,470+230*v*v+3),(1150,470+230*v*v+13),(1139,470+230*v*v+3)]),'#A9E0F2')])
    return board(go,'#2F6F78')
# ================================================================== 11  quiet (0-88)
def s11(t):
    froh=sm(38,44,t)
    def go(c):
        if t<40:
            z=1.+.08*sm(0,40,t);c.translate(960,540);c.scale(z,z);c.translate(-960,-540);gasse(c,0.,0.);Pic(c).fill(R4(0,0,1920,1080),'#140A36',.18);reihe(c,960,1230,2.5,.2);c.save();c.translate(960,620);c.scale(2.7,2.7);oma_v(c,dict(lid=(1.,1.) if t in(3,4,22,23) else (-.0,-.0),px=kv([(0,0),(8,0),(11,-.8),(18,-.8),(21,.8),(29,.8),(32,0)],t),py=kv([(0,0),(8,.3),(32,-.3)],t),mouth='zu' if t<34 else 'smile',brow=kv([(0,10),(30,8),(34,2)],t)));c.restore();return
        k=t-40;j=abs(sin(k*.42))*(k>4);A=dict(n=dict(lid=(.45,.45),low=.3,mouth='smile',px=0.,ears=.5,at=(0.,150.-26*j)),k=dict(lid=(.95,.95) if k<20 else (.3,.3),mouth='smile',stache=1.4,ang=-.2,brow=(8.,8.),px=0.,bag=False,hl=(-100.,-240.),hr=(lerp(100,150,sm(18,24,k)),lerp(-240,-600+12*sin(k*.8),sm(18,24,k))),br=1,kr='zeig' if k>18 else 'faust'),b=dict(lid=(.4,.4),mouth='smile',px=-.2,hut=(0.,-30*j,0.),sq=1+.03*sin(k*.84)),o=dict(lid=(.98,.98) if k<16 or k>30 else (.1,.1),mouth='smile',hop=26*j))
        A['n'].pop('at',None);gruppe(c,t,A);kirsche(c,985,700-1.28*(176+122*.86)-12,0.,1.45) if 0 else None
        for i in range(16):                                      # confetti, one always has some
            R=random.Random(i);x=R.uniform(100,1820);y=-60+((k*(9+R.uniform(0,6))+R.uniform(0,500))%1100);Pic(c).fill(ell(x+20*sin(k*.2+i),y,8,8*abs(cos(k*.4+i))),('#FBE6A8','#F4C04A','#E8705A','#8FF0D0')[i%4]) if k>20 else None
    return board(go,'#2F6F78')
# ================================================================== 12  oh no (0-62)
def s12(t):
    h=hup(t,36,150,0,5,9);h2=hup(t,36,60,0,5,9)
    def go(c):
        z=1.+.85*(1-sm(14,28,t));c.translate(960,540-h2*.5);c.scale(z,z);c.translate(-960,-(540-350*(1-sm(14,28,t))));scheibe(c,t,1.);cockpit(c);c.save();c.translate(0,-h);vorn(c,dict(a=.06*sin(t*.2),ducken=-.2*(36<=t<42),lehne=False));c.restore();lehne(c);c.save();c.translate(0,0);spiegel(c,dict(lid=(kv([(0,.55),(10,.55),(13,.8),(30,.8),(34,.7)],t),)*2 if t<36 else (.0,.0) if t<54 else (.3,.3),px=0.,py=0. if t<36 else -.9 if t<44 else 0.,ang=-.15 if t<36 else -.6,pr=1. if t<36 else .5,low=.2 if t<36 else 0.));c.restore()
        if 36<=t<41: linien(c,960,560,420+30*(t-36),640+50*(t-36),15,16.)
    return board(go,'#24555F')
# ================================================================== 13  good night (0-128)
def weite(c):
    G=Pic(c,5.,ink=IK);R=random.Random(2);G.fill(R4(0,0,1920,1200),'#2A2160');[G.fill(ell(R.uniform(0,1920),R.uniform(0,560),r,r),'#F6EBC4') for r in [R.uniform(1.6,4) for _ in range(90)]]
    for y,cl,a in((640,'#3A2F74',70),(700,'#4A3A8E',46)): G.fill(blob([(-40,1200,0),(-40,y+20,0),(200,y-a),(520,y+10),(860,y-a*.8),(1240,y+16),(1580,y-a),(1960,y,0),(1960,1200,0)]),cl)
    x=0
    while x<900: w=R.randrange(40,90);h=R.randrange(40,190);G.fill(R4(x,700-h,w,h+60),'#352A68');[G.fill(R4(x+8+i*18,708-h+j*22,8,11),'#DDA954') for i in range(int((w-10)//18)) for j in range(int(h//22)) if R.random()<.5];x+=w
    G.fill(blob([(-40,1200,0),(-40,760,0),(500,740),(1100,770),(1960,730,0),(1960,1200,0)]),'#5A4A9E');G.fill(blob([(-40,860,0),(500,822),(1100,846),(1960,800,0),(1960,892,0),(1100,942),(500,918),(-40,958,0)]),'#2B2552')
    for i in range(16): u=i/15.;x=-30+u*1980;y=lerp(909,846,u)+9*sin(u*7);G.fill(poly([(x,y),(x+64,y-3),(x+62,y+5),(x-2,y+8)]),'#8A7FBE',.8)
HX=(14,36,58,80,102)
def s13(t):
    x=1.06*t*13.+60;s=.30-.0009*t;h=sum(hup(t,k,120,0,6,9) for k in HX);y=lerp(900,838,(x+100)/2100.);mh=hup(t,104,60,0,6,9);r=1300*(1-sm(116,130,t))
    if 'w' not in IM: IM['w']=skia.Image.fromarray(surf(1920,1200,weite),skia.kBGRA_8888_ColorType)
    def go(c):
        c.drawImage(IM['w'],0.,0.,SMP);G=Pic(c,6.);G.fill(ell(1420,230-mh,92,92),'#F6EBC4');G.fill(ell(1458,210-mh,86,86),'#2A2160');G.fill(ell(x+290,y+6,300*(1-h/400.),12),'#17142A',.4)
        c.save();c.translate(x+1000*s,y-h);c.rotate(-3+7*(h/120.)*(1 if int(t/22)%2 else -1));k=min(quetsch(t,j,a=.2,up=6,dn=9) for j in HX if t>=j) if t>=14 else 1.;c.scale(s/k**.5,s*k);c.translate(-1000,-812);bus(c,0.,True,x/33.);c.restore()
        c.save();c.translate(0,-h);c.restore();Pic(c).fill(poly([(x+1920*s,y-h-200*s),(x+1920*s+420,y-h-60*s),(x+1920*s+420,y-h+30),(x+1920*s,y-h-110*s)]),'#FFF3C2',.28)
        for k in HX:
            if k<=t<k+5: linien(c,x+290,y-150-h,170+14*(t-k),220+26*(t-k),11,8.)
            for i in range(3): staub(c,x+100+i*170,y+4,(t-k-15-i)/12.,20,i+k,'#B9A9D8','#8C7AB8')
        if t>=116: c.save();c.clipPath(ell(1420,230-mh,max(.1,r),max(.1,r)),skia.ClipOp.kDifference,True);G.fill(R4(0,0,W,H),'#17142A');c.restore()
    return board(go)
SEQ=[(s1,94),(s2,92),(s3,104),(s4,116),(s5,150),(s6,100),(s7,70),(s8,92),(s9,92),(s10,128),(s11,88),(s12,62),(s13,140)]
ST=np.cumsum([0]+[n for _,n in SEQ]);N=int(ST[-1])
def frame(f): i=int(np.searchsorted(ST,f,side='right'))-1;return SEQ[i][0](f-int(ST[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}bus2_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'b2.txt','w').write(''.join(f"file 'bus2_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'b2.txt','-c','copy',OUT+'bus2.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);h=w*9//16;R_=[]
        for d in sys.argv[2:]:
            f=int(ST[int(d.split(':')[0])-1])+int(d.split(':')[1]) if ':' in d else int(d);a=cv2.resize(np.ascontiguousarray(frame(f)),(w,h),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
