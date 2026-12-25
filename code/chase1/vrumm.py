"""VRUMM, the vacuum cleaner that hunts like a cat: red canister on wheels, a long hose for a neck, a nozzle with lamps for eyes and bristles for teeth, a cable for a tail with a plug at its end.
Origin on the ground under the big wheel; looks to the right. Everything in units of the bunny (ball radius 100)."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ink'))
from toon import *
RED,REDD,REDL='#FF3B30','#B8142A','#FF8A75';CR,CRD='#FFF2D6','#E2C08E';HOSE,HOSED='#4A4660','#2B283B';LAMP,LAMPD='#FFE14A','#F2A900';TOOTH,TOOTHD='#FFF7E3','#D9C49A';DARK='#1B0F22';CHR,CHRD='#D8E4F0','#8FA3BA'
VB=dict(neck=None,hx=470.,hy=-330.,hr=.0,jaw=.35,look=(.3,.2),lid=.34,lida=.30,lamp=1.,pup=1.,wheel=0.,sx=1.,sy=1.,lean=0.,tail=[(-250,-60),(-360,-20),(-520,-6),(-760,-4)],plug=True,shake=0.,swirl=0.,headk=1.,tongue=0.,dizzy=0.)
def hose(I,P,w=58,f=0.,bulge=None):
    n=len(P);W=[w*(1.06-.12*i/(n-1)) for i in range(n)]
    if bulge is not None: W=[x*(1+1.15*math.exp(-((i/(n-1)-bulge)/.075)**2)) for i,x in enumerate(W)]
    p=ribbon(P,W,6 if n>7 else 10);I.shape(p,HOSE,HOSED,I.w,(-9,-9));c=I.c;c.save();c.clipPath(p,doAntiAlias=True);v=w*(1.9 if bulge is not None else 1.)
    q=curve(P,False);m=skia.PathMeasure(q,False);L=m.getLength();n=max(6,int(L/30))
    for i in range(1,n):
        r=m.getPosTan(L*(i+f%1)/n)
        if not r: continue
        a,t=r;nx,ny=-t.y(),t.x();c.drawPath(curve([(a.x()+nx*v*.62-t.x()*5,a.y()+ny*v*.62-t.y()*5),(a.x()+t.x()*8,a.y()+t.y()*8),(a.x()-nx*v*.62-t.x()*5,a.y()-ny*v*.62-t.y()*5)],False),strokep(INK,5.2,.95));c.drawPath(curve([(a.x()+nx*w*.30+t.x()*11,a.y()+ny*w*.30+t.y()*11),(a.x()+t.x()*17,a.y()+t.y()*17),(a.x()-nx*w*.05+t.x()*16,a.y()-ny*w*.05+t.y()*16)],False),strokep('#6E6A8C',5))
    c.restore();c.drawPath(p,strokep(INK,I.w*.4))
def wheel(I,x,y,r,a):
    I.shape(circle(x,y,r),'#35314A','#1E1B2B',I.w,(-8,-9));I.shape(circle(x,y,r*.62),CR,CRD,I.w*.55,(-5,-6))
    for i in range(3): t=a+i*2*pi/3;I.c.drawPath(circle(x+cos(t)*r*.36,y+sin(t)*r*.36,r*.10),fillp(INK))
    I.shape(circle(x,y,r*.15),RED,None,I.w*.35)
def plug(I,x,y,a,s=1.):
    m=lambda p:tf(p,s,rot=a,dx=x,dy=y);[I.shape(m(rect(34,yy,24,8,2)),CHR,None,I.w*.45) for yy in(-15,7)];I.shape(m(curve([(-16,-9),(6,-24),(36,-24,0),(36,24,0),(6,24),(-16,9)])),'#FFFFFF','#C9CFE0',I.w*.7,(-4,-6))
def headshape(jaw):
    up=curve([(-34,-34),(-6,-70),(52,-96),(118,-84),(176,-46),(212,-4),(214,18,0),(196,22),(120,16),(40,22),(-20,20)]);lo=tf(curve([(-22,14),(30,20),(120,20),(184,16),(206,22,0),(200,44),(150,66),(60,68),(-10,50)]),1,rot=.10+.85*jaw,ox=-6,oy=22);return up,lo
def head(I,x,y,r,p):
    c=I.c;c.save();c.translate(x,y);c.rotate(math.degrees(r));k=p['headk'];c.scale(k,k);j=p['jaw'];up,lo=headshape(j)
    # inside of the mouth
    a=.10+.85*j;R=lambda X,Y:(-6+(X+6)*cos(a)-(Y-22)*sin(a),22+(X+6)*sin(a)+(Y-22)*cos(a))
    inn=curve([(0,16,0),(204,16,0),(R(196,18)[0]+10*j,(16+R(196,18)[1])/2),(*R(200,20),0),(*R(0,20),0)]);I.out(inn,I.w*.8);c.drawPath(inn,fillp(DARK))
    if j>.15:
        c.save();c.clipPath(inn,doAntiAlias=True);cx,cy=(120+R(120,18)[0])/2,(16+R(120,18)[1])/2
        for i in range(3): q=[];[q.append((cx+cos(t+p['swirl']+i*2.1)*(8+t*15),cy+sin(t+p['swirl']+i*2.1)*(6+t*11)*(.4+j*.6))) for t in np.linspace(.2,4.4,12)];c.drawPath(curve(q,False),strokep('#5B2A66',7))
        c.restore()
    if p['tongue']>0: t=p['tongue'];q=ribbon([R(30,14),R(110,2),(R(170,6)[0]+30*t,R(170,6)[1]+20*t),(R(170,6)[0]+40*t,R(170,6)[1]+70*t)],[34,44,40,24],8);I.shape(q,'#FF6E8E','#D9416A',I.w*.55,(-6,-6))
    # bristles: teeth
    for i in range(8): X=26+i*24.5;h=(50+5*(i%2))*(.52+.48*min(1,j*2.2));I.shape(poly([(X-11.5,4,1),(X+11.5,4,1),(X+8.5,8+h,5),(X-8.5,8+h,5)]),TOOTH,TOOTHD,I.w*.42,(-4,0))
    for i in range(7): X=38+i*24;h=(36+4*(i%2))*(.30+.70*min(1,j*2.2));I.shape(poly([(*R(X-10,30),1),(*R(X+10,30),1),(*R(X+7,26-h),4),(*R(X-7,26-h),4)]),TOOTH,TOOTHD,I.w*.42,(-4,0))
    I.shape(lo,RED,REDD,I.w,(-6,-16));I.shape(up,RED,REDD,I.w,(-10,-16))
    c.drawPath(ribbon([(10,-52),(56,-76),(104,-72)],[5,13,5]),fillp('#FFFFFF',.9));I.line([(160,-26),(190,2)],7);[I.shape(circle(q,w_,6),CHR,None,I.w*.35) for q,w_ in((-4,-2),(4,-34))]
    # the lamps
    for X,Y,rr in((104,-104,33),(46,-112,42)):
        I.shape(poly([(X-15,Y+rr-6),(X+15,Y+rr-6),(X+18,Y+rr+22),(X-18,Y+rr+22)],3),HOSE,None,I.w*.6);I.shape(circle(X,Y,rr+7),CHR,CHRD,I.w*.8,(-5,-6));e=circle(X,Y,rr);c.drawPath(e,strokep(INK,I.w*.7));c.drawPath(e,fillp(LAMP if p['lamp']>.5 else '#6B6277'))
        c.save();c.clipPath(e,doAntiAlias=True)
        if p['lamp']>.5: pr=rr*.34*p['pup'];lx,ly=p['look'];pr>0 and (c.drawPath(circle(X+lx*(rr-pr),Y+ly*(rr-pr),pr*.8,pr*1.25),fillp(INK)),c.drawPath(circle(X+lx*(rr-pr)+pr*.25,Y+ly*(rr-pr)-pr*.5,pr*.3),fillp('#FFFFFF')))
        if p['dizzy']: c.drawPath(circle(X,Y,rr),fillp('#FFF3B0'));c.drawPath(curve([(X+cos(t+p['swirl'])*t*rr/11.,Y+sin(t+p['swirl'])*t*rr/11.) for t in np.linspace(.3,10.5,26)],False),strokep(INK,5))
        l=p['lid']
        if l>0: y0=Y-rr+2*rr*l;aa=p['lida'];c.drawPath(poly([(X-60,Y-80),(X+60,Y-80),(X+60,y0+aa*60),(X-60,y0-aa*60)],0),fillp(RED));c.drawPath(poly([(X-60,y0-aa*60),(X+60,y0+aa*60)],0,False),strokep(INK,I.w*.75))
        c.restore();c.drawPath(e,strokep(INK,I.w*.5))
    c.restore()
def vac(c,x,y,s,w=None,flip=1,rot=0.,**k):
    p={**VB,**k};I=Ink(c,(w or 7.)/s);c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s*flip,s)
    T=p['tail']
    if T:
        q=curve(T,False);c.drawPath(q,strokep(INK,14+I.w*1.5));c.drawPath(q,strokep('#3A3650',14));p['plug'] and plug(I,*T[-1],atan2(T[-1][1]-T[-2][1],T[-1][0]-T[-2][0]))
    c.save();c.scale(p['sx'],p['sy']);c.skew(-p['lean'],0)
    wheel(I,150,-34,34,p['wheel']*2)
    b=curve([(-236,-86),(-226,-190),(-150,-268),(-10,-292),(120,-262),(196,-176),(214,-88),(190,-52),(-200,-50)]);I.shape(b,RED,REDD,None,(-20,-24))
    c.save();c.clipPath(b,doAntiAlias=True);bp=curve([(-260,-104),(0,-92),(240,-104,0),(240,-30,0),(-260,-30,0)]);c.drawPath(bp,fillp(CR));c.drawPath(curve([(-260,-72),(0,-60),(240,-72,0),(240,-30,0),(-260,-30,0)]),fillp(CRD));c.drawPath(curve([(-260,-104),(0,-92),(240,-104)],False),strokep(INK,8))
    c.drawPath(ribbon([(-176,-196),(-110,-240),(-10,-256)],[6,20,6]),fillp('#FFFFFF',.92));c.restore();c.drawPath(b,strokep(INK,I.w*.5))
    for i in range(4): I.line([(-196+i*4,-176+i*17),(-150+i*4,-180+i*17)],8)
    I.shape(poly([(-120,-284,12),(-104,-330,16),(28,-338,16),(48,-292,12),(20,-292,8),(8,-308,8),(-80,-304,8),(-88,-280,8)]),HOSE,HOSED,I.w*.8,(-5,-6))
    I.shape(circle(66,-190,34),CR,CRD,I.w*.7,(-4,-5));I.line([(66,-190),(66+24*cos(-2.4+2.2*p['jaw']),-190+24*sin(-2.4+2.2*p['jaw']))],7,RED);I.c.drawPath(circle(66,-190,5),fillp(INK))
    I.shape(circle(150,-214,38),CHR,CHRD,I.w*.8,(-5,-6));wheel(I,-110,-72,76,p['wheel'])
    c.restore()
    if p.get('nohose'): c.restore();return
    hx,hy=p['hx'],p['hy'];N=p['neck'] or [(150,-214),(230,-300),(290,-470),(hx-150,hy-70),(hx-20,hy)];hose(I,N,58,0,p.get('bulge'));fn=p.get('on');head(I,hx,hy,p['hr'],p);c.restore()
H_=None
def cub(a,b,c,d,n=13): return [tuple((1-t)**3*a[k]+3*t*(1-t)**2*b[k]+3*t*t*(1-t)*c[k]+t**3*d[k] for k in(0,1)) for t in (i/(n-1) for i in range(n))]
def vacw(c,x,y,s,HX,HY,hr,flip=1,w=7.,rot=0.,slack=1.,nd=0.,**k):
    """the head given in world coordinates; the hose finds its own way. hr in world: positive = snout down"""
    vx,vy=HX-x,HY-y;vx,vy=vx*cos(-rot)-vy*sin(-rot),vx*sin(-rot)+vy*cos(-rot);hx,hy=vx/s*flip,vy/s;h=hr-rot*flip;b=(150,-214);e=(hx-14*cos(h),hy-14*sin(h));D=hypot(e[0]-b[0],e[1]-b[1]);L=max(D*.42,270*slack) if slack>.3 else D*.17;sx,sy,ln=k.get('sx',1.),k.get('sy',1.),k.get('lean',0.);b=(b[0]*sx+ln*214*sy,b[1]*sy)
    N=cub(b,(b[0]+26+ln*L*.6,b[1]-L),(e[0]-cos(h+nd)*L*.85,e[1]-sin(h+nd)*L*.85),e);vac(c,x,y,s,w,flip,rot,hx=hx,hy=hy,hr=h,neck=N,**k)
def lips(HX,HY,hr,s,flip=1,d=175,e=30):
    """a point in front of the mouth, world"""
    X,Y=d*cos(hr)-e*sin(hr),d*sin(hr)+e*cos(hr);return HX+X*s*flip,HY+Y*s
def front(c,x,y,s,op=1.,sw=0.,lid=.3,w=8.,look=(0,.2),pup=1.):
    """the head from the front, screaming into the camera"""
    I=Ink(c,w/s);c.save();c.translate(x,y);c.scale(s,s);h=60+230*op
    H=curve([(-250,-40),(-215,-150),(-90,-190),(90,-190),(215,-150),(250,-40),(262,60),(232,h+70),(120,h+128),(-120,h+128),(-232,h+70),(-262,60)]);I.shape(H,RED,REDD,None,(-20,-26));c.drawPath(ribbon([(-170,-140),(-90,-168),(30,-172)],[6,18,6]),fillp('#FFFFFF',.9))
    M=curve([(-206,-20),(-150,-66),(0,-78),(150,-66),(206,-20),(204,h*.6),(140,h+62),(0,h+78),(-140,h+62),(-204,h*.6)]);I.out(M,I.w*.8);c.drawPath(M,fillp(DARK));c.save();c.clipPath(M,doAntiAlias=True);cy=h*.45
    for i in range(5): q=[(cos(t-sw+i*2*pi/5)*(12+t*52),cy+sin(t-sw+i*2*pi/5)*(10+t*46)) for t in np.linspace(.1,4.6,22)];c.drawPath(ribbon(q,[3+j*.9 for j in range(22)],3),fillp(('#6A2F78','#8E3F8F')[i%2]))
    c.drawPath(circle(0,cy,30,26),fillp('#050208'))
    for i in range(9): X=-184+i*46;d=1-abs(i-4)*.05;I.shape(poly([(X-22,-100,2),(X+22,-100,2),(X+16,-26+30*d*(i%2+1.2)*.8,8),(X-16,-26+30*d*(i%2+1.2)*.8,8)]),TOOTH,TOOTHD,I.w*.6,(-7,-2))
    for i in range(8): X=-161+i*46;I.shape(poly([(X-22,h+96,2),(X+22,h+96,2),(X+15,h+14-14*(i%2),8),(X-15,h+14-14*(i%2),8)]),TOOTH,TOOTHD,I.w*.6,(-7,2))
    c.restore();c.drawPath(M,strokep(INK,I.w*.8))
    for sd in(-1,1):
        X,Y,r=sd*98,-232,78;I.shape(poly([(X-26,Y+r-10),(X+26,Y+r-10),(X+34,Y+r+34),(X-34,Y+r+34)],3),HOSE,HOSED,I.w*.7);I.shape(circle(X,Y,r+13),CHR,CHRD,I.w*.9,(-8,-9));e=circle(X,Y,r);c.drawPath(e,strokep(INK,I.w));c.drawPath(e,fillp(LAMP));c.save();c.clipPath(e,doAntiAlias=True);c.drawPath(circle(X+look[0]*34,Y+look[1]*34,19*pup,24*pup),fillp(INK));c.drawPath(circle(X+look[0]*34+6,Y+look[1]*34-9,6*pup),fillp('#FFFFFF'));y0=Y-r+2*r*lid;c.drawPath(poly([(X-120,Y-130),(X+120,Y-130),(X+120,y0-sd*46),(X-120,y0+sd*46)],0),fillp(RED));c.drawPath(poly([(X-120,y0+sd*46),(X+120,y0-sd*46)],0,False),strokep(INK,I.w*1.1));c.restore();c.drawPath(e,strokep(INK,I.w*.6))
    c.restore()
if __name__=='__main__':
    F=[]
    for p in (dict(),dict(hx=430,hy=-560,hr=.55,jaw=.9,lid=.22,lida=.35,neck=[(150,-214),(120,-420),(150,-640),(300,-680),(410,-580)]),dict(hx=560,hy=-190,hr=-.05,jaw=.12,lid=.45,lida=.3,look=(.6,.3),neck=[(150,-214),(250,-330),(360,-330),(450,-220),(545,-195)]),
              dict(hx=480,hy=-60,hr=.5,jaw=.3,lamp=0,lid=.0,tongue=1.,neck=[(150,-214),(260,-300),(370,-250),(420,-130),(470,-70)])):
        fr=Frame('#24B5A5');fr.c.drawPath(circle(880,940,560,50),fillp('#178A7E'));vac(fr.c,760,940,1.25,14.,**p);F.append(fr.arr())
    sheet(F,'vrumm.png',2,900)
