"""ort3.py: the town in "Peel". Every house, tree and car is a sticker of its own, so every one of them can be missing. python3 ort3.py -> /tmp/fa.jpg"""
from wer3 import *
from raum3 import Kam,flaeche,strich
GY=900.;NA=('#24124E','#3A1866','#5E2080','#93308E','#D2487E','#FF8A66');IM={}
SAM=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def KZ(c,z,x,y,a=0.): c.translate(960,540);a and c.rotate(math.degrees(a));c.scale(z,z);c.translate(-x,-y)
def bildchen(c,key,f,x0,y0,x1,y1,s=1.5):
    """drawn once, and then only copied"""
    if M[0]: f(c);return
    if key not in IM: S=skia.Surface(int((x1-x0)*s),int((y1-y0)*s));k=S.getCanvas();k.clear(0);k.scale(s,s);k.translate(-x0,-y0);f(k);IM[key]=S.makeImageSnapshot().withDefaultMipmaps()
    c.drawImageRect(IM[key],skia.Rect.MakeLTRB(x0,y0,x1,y1),SAM,skia.Paint(AntiAlias=True))
def himmel(c,t=0,mond=None,dunkel=0.,hz=820.,grau=0.):
    G=Pic(c);n=len(NA);F=[mixc(x,'#0A0620',dunkel) for x in NA];F=[mixc(x,KARD,grau) for x in F] if grau else F;[G.fill(R4(-20,-20 if i==0 else hz*(i/(n-.4))**1.1,1960,1200),F[i]) for i in range(n)]
    if dunkel<1: [punkte(c,-20,hz*((i+1)/(n-.4))**1.1-92,1940,hz*((i+1)/(n-.4))**1.1,F[i+1],1.,26,1.,8.5) for i in range(n-1)]
    for i in range(26): R=random.Random(i);x,y=R.uniform(0,1920),R.uniform(0,480);r=R.uniform(4,10)*(1+.2*sin(t*.2+i));G.fill(blob([(*polar((x,y),k*pi/4,r if k%2==0 else r*.36),0) for k in range(8)]),'#FFF4D0',.9*(1-grau))
    if mond: mond_(c,*mond,t=t)
def mond_f(c,x,y,r,t=0): G=Kl(c,5.);G.group([(ell(x,y,r,r),'#FFE98A')],[(blob([(x-r*1.4,y-r*1.4,0),(x-r*.5,y-r*1.4,0),(x-r*.62,y),(x-r*.1,y+r*1.4,0),(x-r*1.4,y+r*1.4,0)]),'#E8B04A')]+[(ell(x+a*r,y+b*r,k*r,k*r*.9),'#F0C866') for a,b,k in((-.36,-.3,.18),(.36,.3,.24),(.2,-.5,.12),(-.2,.46,.13))])
def mond_(c,x,y,r,a=0.,t=0): c.save();c.translate(x,y);c.rotate(math.degrees(a));kleb(c,lambda:mond_f(c,0,0,r,t),12.,(10,14),.3);c.restore()
def ferne(c,X=0.,grau=0.,y=820.):
    for l,(cl,p,h0,h1,w) in enumerate((('#7A2A8E',.12,120,330,150),('#4E2280',.26,90,250,190))):
        G=Pic(c);k0=int(X*p//w)-1;cc=mixc(cl,KARD,grau)
        for k in range(k0,k0+int(2200//w)+2):
            R=random.Random(k*7+l);h=R.uniform(h0,h1);x=k*w-X*p;G.fill(R4(x,y-h,w+2,600),cc);k%3==0 and G.fill(poly([(x+w*.2,y-h+2),(x+w*.5,y-h-60),(x+w*.8,y-h+2)]),cc);k%3==1 and G.fill(R4(x+w*.6,y-h-70,12,80),cc)
            if not grau: [G.fill(R4(x+22+a*40,y-h+30+b*44,16,22),'#FFD93B',.8) for a in range(3) for b in range(4) if R.random()<.34]
HF=[('#3E5BD8','#2A3A9E'),('#E0507E','#9A2C62'),('#2BA6A0','#1A6A78'),('#8A4FD0','#5A2E96'),('#F08A3C','#B0562E'),('#4A8AE0','#2C58A4')];HH=[620,760,540,700,600,820]
def haus_f(c,i):
    G=Kl(c,4.8);cl,cd=HF[i%6];h=HH[i%6];w=420;R=random.Random(i);G.group([(R4(0,-h,w,h),cl)],[(R4(0,-h,74,h),cd),(R4(0,-190,w,8),cd)]+[(R4(R.uniform(90,370),-R.uniform(210,h-20),34,11),cd,.6) for _ in range(9)])
    if i%3==0: G.group([(R4(-16,-h-22,w+32,36),mixc(cl,'#FFFFFF',.35))],[(R4(-16,-h+2,w+32,14),cd)])
    elif i%3==1: G.group([(poly([(-20,-h+6),(w*.5,-h-110),(w+20,-h+6)]),'#5A2E96')],[(poly([(-20,-h+6),(w*.5,-h-110),(w*.36,-h+6)]),'#38186A')])
    else: G.group([(blob([(-14,-h+8,0),(-14,-h-26,0),(120,-h-26,0),(130,-h-60),(w*.5,-h-76),(w-130,-h-60),(w-120,-h-26,0),(w+14,-h-26,0),(w+14,-h+8,0)]),mixc(cl,'#FFFFFF',.3))],[(R4(-20,-h-10,w+40,20),cd)])
    for a in range(3):
        for b in range(int((h-240)//130)):
            an=R.random()<.55;x,y=50+a*118,-h+50+b*130;G.group([(R4(x,y,76,92),'#FFE14D' if an else '#241A5A')],[(poly([(x,y+92),(x+76,y+92),(x+76,y+40)]),'#FF9A3C' if an else '#160E3E')],lw=4.);G.line([(x+38,y),(x+38,y+92)],4.,TK,(1,1),sm=False);G.group([(R4(x-8,y+92,92,11),mixc(cl,'#FFFFFF',.45))],lw=3.4)
    mk=(('#FF4F8B','#FFF1DC'),('#35C9E8','#FFF1DC'),('#FFD93B','#FF6A3D'))[i%3];G.group([(R4(34,-160,200,120),'#FFE9A0')],[(poly([(34,-40),(234,-40),(234,-120)]),'#FFB85A')],lw=4.);G.group([(R4(270,-170,110,170),'#241A5A')],[(R4(270,-170,34,170),'#160E3E'),(R4(290,-150,70,60),'#FFE9A0')],lw=4.);G.group([(poly([(24,-196),(244,-196),(262,-150),(6,-150)]),mk[0])],[(poly([(24+j*44,-196),(46+j*44,-196),(32+j*51,-150),(6+j*51,-150)]),mk[1]) for j in range(5)],lw=4.2)
def auto_f(c,cl='#35C9E8',cd='#1A7FA8'):
    G=Kl(c,4.8);G.group([(blob([(-196,-34,0),(-200,-92),(-120,-108,0),(-78,-176),(66,-178),(124,-108,0),(190,-92),(202,-34,0)]),cl)],[(R4(-230,-66,460,60),cd),(blob([(-104,-110,0),(-66,-162),(-12,-162,0),(-12,-110,0)]),'#F4F6FF'),(blob([(6,-110,0),(6,-162,0),(56,-162),(104,-110,0)]),'#AEB6E0')]);G.line([(-4,-100),(-4,-44)],4.);[G.group([(ell(u,-32,40,40),'#241A5A')],[(ell(u,-32,19,19),'#F4F6FF')]) for u in(-116,118)];G.group([(rrect(180,-84,22,24,6),'#FFE14D')],lw=3.4);G.group([(rrect(-202,-84,18,22,6),PI)],lw=3.4)
def laterne_f(c,an=1): G=Kl(c,4.8);G.group([(tube([(0,0),(0,-430)],[11,7],False),'#3A2A7E')],[(tube([(-6,0),(-4,-430)],[4,3],False),'#22144E')]);G.group([(ell(0,-6,30,12),'#3A2A7E')]);G.group([(poly([(-32,-430),(32,-430),(24,-498),(-24,-498)]),'#FFE98A' if an else '#241A5A')]);G.group([(poly([(-42,-496),(42,-496),(0,-532)]),'#3A2A7E')])
def baum_f(c): G=Kl(c,4.8);G.group([(tube([(0,0),(-4,-120),(6,-230)],[22,16,12]),'#8A4A3E')],[(tube([(-10,0),(-14,-120),(-2,-230)],[9,8,6]),'#5A2A3E')]);G.group([(blob([(-130,-210),(-150,-290),(-96,-370),(-20,-410),(70,-390),(134,-320),(140,-230),(70,-190),(-50,-184)]),'#5EC46A')],[(blob([(-200,-180,0),(-200,-440,0),(-60,-440,0),(-76,-320),(-20,-240),(120,-210),(120,-160,0)]),'#2F8A5E')]+[(ell(u,v,15,15),PI) for u,v in((20,-340),(80,-270),(-30,-280),(40,-220))])
def kasten_f(c): G=Kl(c,4.8);G.group([(R4(-14,-60,28,60),'#3A2A7E')]);G.group([(blob([(-58,-60,0),(-58,-160),(-30,-196),(30,-196),(58,-160),(58,-60,0)]),'#FF4F8B')],[(blob([(-90,-40,0),(-90,-220,0),(-24,-220,0),(-24,-40,0)]),PID)]);G.group([(rrect(-34,-150,72,16,6),TK)],lw=2.)
def hydrant_f(c): G=Kl(c,4.8);G.group([(blob([(-36,0,0),(-32,-90),(-34,-110),(0,-140),(34,-110),(32,-90),(36,0,0)]),'#FF6A3D')],[(R4(-60,-160,46,180),'#B8362E')]);[G.group([(ell(u,-74,16,18),SC)]) for u in(-40,40)];G.group([(rrect(-44,-14,88,18,6),'#FF6A3D')])
def bank_f(c): G=Kl(c,4.8);[G.group([(tube([(u,0),(u,-110)],[8,8],False),'#3A2A7E')],lw=3.8) for u in(-90,90)];[G.group([(rrect(-120,-118+i*32,240,22,6),'#35C9E8')],[(R4(-120,-106+i*32,240,12),CYD)],lw=4.) for i in range(3)]
STUECK=dict(auto=(auto_f,-230,-200,230,30),auto2=(lambda c:auto_f(c,'#FFD93B','#E0962A'),-230,-200,230,30),laterne=(laterne_f,-70,-560,70,30),baum=(baum_f,-180,-430,170,30),kasten=(kasten_f,-90,-220,90,30),hydrant=(hydrant_f,-90,-170,90,30),bank=(bank_f,-150,-150,150,30))
# what stands where. x, kind
SACHEN=[(-520,'laterne'),(-300,'kasten'),(-60,'auto'),(330,'baum'),(560,'laterne'),(760,'hydrant'),(1010,'auto2'),(1330,'bank'),(1500,'laterne'),(1760,'baum'),(2060,'kasten'),(2330,'auto'),(2640,'laterne'),(2900,'bank')]
def stueck(c,name,x,y,z=0,kl=1.,sx=1.):
    """z: 0 there, 1 gone"""
    f,x0,y0,x1,y1=STUECK[name];c.save();c.translate(x,y);c.scale(kl*sx,kl);bildchen(c,(name,z),(lambda k:kleb(k,lambda:f(k),9.)) if not z else (lambda k:kahl(k,lambda:f(k),9.)),x0-20,y0-20,x1+24,y1+26);c.restore()
def haus(c,i,x,y,z=0,kl=1.): h=HH[i%6];c.save();c.translate(x,y);c.scale(kl,kl);bildchen(c,('haus',i%6,z),(lambda k:kleb(k,lambda:haus_f(k,i%6),9.)) if not z else (lambda k:kahl(k,lambda:haus_f(k,i%6),9.)),-40,-h-130,470,30);c.restore()
def boden(c,X,grau=0.):
    G=Pic(c);A=lambda x:mixc(x,KAR,grau);B=lambda x:mixc(x,KARD,grau);G.fill(R4(X-1800,GY,3600,60),A('#8E6AD8'));G.fill(R4(X-1800,GY,3600,9),A('#C9B0FF'));G.fill(R4(X-1800,GY+52,3600,22),B('#5A3AA4'));G.fill(R4(X-1800,GY+74,3600,700),A('#3E2486'));punkte(c,X-1800,GY+80,X+1800,GY+230,B('#54349E'),1.,34,3.,3.);[G.fill(poly([(k*300,GY+190),(k*300+150,GY+190),(k*300+126,GY+214),(k*300-24,GY+214)]),A('#FFE98A'),.95) for k in range(int((X-1800)//300),int((X+1800)//300))]
def strasse(c,X,t=0,weg=None,grau=0.,sachen=1,haeuser=1,ohne=()):
    """the camera's set. weg(x): 1 where there's only cardboard left"""
    w=weg or (lambda x:0);k0=int((X-1500)//430)
    if haeuser: [haus(c,k%6,k*430,GY,int(w(k*430+210))) for k in range(k0,k0+8)]
    boden(c,X,grau)
    if sachen: [stueck(c,n,x,GY+34,int(w(x))) for j,(x,n) in enumerate(SACHEN) if j not in ohne and abs(x-X)<1700]
if __name__=='__main__':
    def a(c): himmel(c,3,(1500,230,130));ferne(c,300);KZ(c,1.,600,560);strasse(c,600,0,lambda x:x>900)
    def b(c): himmel(c,3,(1400,260,150));KZ(c,1.5,300,640);strasse(c,300,0);c.save();c.translate(560,GY+50);kleb(c,lambda:roller(c,{},10),8.);c.restore();c.save();c.translate(60,GY+56);kleb(c,lambda:kind(c,{},10),8.);c.restore()
    cv2.imwrite('/tmp/fa.jpg',np.hstack([cv2.resize(board(f),(960,540),interpolation=3) for f in(a,b)]))
