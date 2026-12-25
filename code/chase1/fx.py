"""Cartoon effects: dust clouds, bursts, speed lines, small props."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ink'))
from toon import *
import contextlib
@contextlib.contextmanager
def stretch(c,x,y,a,k):
    """everything drawn inside is pulled by k along the direction a, thinned across it"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(k,1/math.sqrt(k));c.rotate(-math.degrees(a));c.translate(-x,-y)
    try: yield
    finally: c.restore()
def puff(c,x,y,r,u,seed=0,w=5.5,col='#FFF7E8',sh='#E2C9A2',rise=.7):
    if not 0<=u<1: return
    k=ez('out3',min(1,u*3.2+.25))*(1-ez('in',max(0,(u-.3)/.7)));p=None
    for i in range(5):
        a=i*2*pi/5+seed*1.3;d=r*(.50+.55*u);q=circle(x+cos(a)*d*1.15,y+sin(a)*d*.62-r*u*rise,max(1.,r*k*(.50+.28*hs(i,seed))));p=q if p is None else pop(p,q)
    if u<.45: p=pop(p,circle(x,y-r*u*rise,r*k*.62))
    Ink(c,w).shape(p,col,sh,None,(-r*.12,-r*.16))
def burst(c,x,y,r,n=11,k=.52,rot=0.,col='#FFE14A',w=9.,seed=0,edge=INK):
    P=[];[P.append((x+cos(rot+i*pi/n)*r*(1-.22*hs(i,seed) if i%2==0 else k*(.85+.3*hs(i,seed+3))),y+sin(rot+i*pi/n)*r*(1-.22*hs(i,seed) if i%2==0 else k*(.85+.3*hs(i,seed+3))))) for i in range(2*n)];p=poly(P,0);w and c.drawPath(p,strokep(edge,2*w));c.drawPath(p,fillp(col))
def dash(c,x0,y0,x1,y1,w,col='#FFFFFF',a=.9): c.drawPath(ribbon([(x0,y0),((x0*2+x1)/3,(y0*2+y1)/3),(x1,y1)],[1,w,1],4),fillp(col,a))
def radial(c,x,y,r0,r1,n,seed,col,w=26,a=1.):
    for i in range(n):
        an=(i+.8*hs(i,seed))*2*pi/n;q=r0*(1+.5*hs(i,seed+5));d=w*(.4+hs(i,seed+9))/r1;c.drawPath(poly([(x+cos(an)*q,y+sin(an)*q),(x+cos(an-d)*r1,y+sin(an-d)*r1),(x+cos(an+d)*r1,y+sin(an+d)*r1)],0),fillp(col,a))
def suck(c,x,y,a,t,n=9,L=420,sp=.55,w=6.,col='#FFFFFF'):
    """air rushing into a mouth at (x,y) from direction a: short strokes that narrow towards it"""
    for i in range(n):
        u=(hs(i,2)+t*.17)%1;d=(hs(i,4)-.5)*2*sp;R_=L*(1-u)+60;l=60+110*(1-u);an=lambda r:a+d*(.30+.70*min(1.2,r/L));P=[(x+cos(an(r))*r,y+sin(an(r))*r) for r in(R_,R_+l*.5,R_+l)];c.drawPath(ribbon(P,[1,w*(.6+.6*(1-u)),1],5),fillp(col,.8*sin(pi*min(1,max(0,u)))**.6))
def streak(c,x0,x1,y,w,col,seed=0):
    """what is left of somebody very fast"""
    P=[(x0,y)];n=4
    for i in range(n): P+=[(x0+(x1-x0)*(.35+.5*i/n+.1*hs(i,seed)),y-w*(.18+.32*i/n))]
    P+=[(x1,y-w/2),(x1,y+w/2)]+[(x0+(x1-x0)*(.30+.55*i/n+.12*hs(i,seed+4)),y+w*(.16+.32*i/n)) for i in range(n-1,-1,-1)];c.drawPath(poly(P,3),fillp(col))
def bellows(I,x0,x1,y0,y1,r,n,col,dark):
    """a hose folded up like an accordion"""
    for i in range(n): u=i/(n-1);x=x0+(x1-x0)*u;y=y0+(y1-y0)*u;w=abs(x1-x0)/n*.95;I.shape(circle(x,y,w,r*(1.12 if i%2 else .92)),col,dark,I.w*.85,(-4,-6))
def crumbs(c,ev,t,g=1.3,col='#E8A94F',w=3.5,floor=1e9,life=16):
    """ev = [(frame,x,y,vx,vy,r)]"""
    for e,x,y,vx,vy,r in ev:
        d=t-e
        if 0<=d<life: X,Y=x+vx*d,min(floor,y+vy*d+g*d*d/2);p=circle(X,Y,r);c.drawPath(p,strokep(INK,w*2));c.drawPath(p,fillp(col))
def piece(c,x,y,r,rot,w=5.5):
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));p=curve([(-r,-r*.55,0),(-r*.2,-r*.8),(r*.75,-r*.5),(r*.95,r*.2),(r*.2,r*.7),(-r*.7,r*.5),(-r*.78,r*.1,0),(-r*.98,-r*.1,0)]);I=Ink(c,w);I.shape(p,'#E8A94F','#B97A2A',None,(-5,-6));[I.shape(circle(q*r,z*r,r*.15,r*.13),'#5B2C14',None,w*.4) for q,z in((-.35,-.25),(.35,-.2),(.05,.25),(.6,.15))];c.restore()
def sock(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s,s);I=Ink(c,6/s);p=curve([(-22,-70,0),(22,-70,0),(24,-10),(30,10),(74,22),(84,44),(66,62),(10,60),(-20,40),(-26,0)]);I.shape(p,'#FFFFFF','#D5DDEA',None,(-6,-6));c.save();c.clipPath(p,doAntiAlias=True);[c.drawRect(skia.Rect(-40,yy,40,yy+15),fillp('#2FB36B')) for yy in(-58,-28,2)];c.drawPath(circle(80,44,30),fillp('#2FB36B'));c.restore();c.drawPath(p,strokep(INK,I.w*.5));c.restore()
def duck(c,x,y,s,rot,sq=1.):
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s,s*sq);I=Ink(c,6/s);b=curve([(-86,-30,0),(-50,-24),(-6,-34),(40,-30),(66,0),(40,34),(-30,36),(-70,16)]);I.shape(b,'#FFD91F','#E0A10B',None,(-7,-9));I.shape(poly([(66,-60,3),(104,-50,8),(66,-38,3)]),'#FF8A1F',None,I.w*.8);I.shape(circle(38,-58,34),'#FFD91F','#E0A10B',None,(-6,-7));c.drawPath(circle(48,-66,6,8),fillp(INK));I.line([(-26,-2),(-4,14),(22,2)],5);c.restore()
def paper(c,P,w=5.):
    """a newspaper page, P = four corners"""
    I=Ink(c,w);p=curve([(*P[0],0),((P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2-10),(*P[1],0),(*P[2],0),((P[2][0]+P[3][0])/2,(P[2][1]+P[3][1])/2+12),(*P[3],0)]);I.shape(p,'#F6F1E2','#D6CDB4',None,(-8,-8));L=lambda u,v:(P[0][0]*(1-u)*(1-v)+P[1][0]*u*(1-v)+P[2][0]*u*v+P[3][0]*(1-u)*v,P[0][1]*(1-u)*(1-v)+P[1][1]*u*(1-v)+P[2][1]*u*v+P[3][1]*(1-u)*v)
    c.drawLine(*L(.1,.13),*L(.9,.13),strokep('#4A4450',9,1,False));c.drawPath(poly([L(.10,.24),L(.46,.24),L(.46,.56),L(.10,.56)],0),fillp('#8E8794'));[c.drawLine(*L(.54,.26+i*.075),*L(.90,.26+i*.075),strokep('#8E8794',4,1,False)) for i in range(5)];[c.drawLine(*L(.10,.66+i*.08),*L(.90-.3*(i==3),.66+i*.08),strokep('#8E8794',4,1,False)) for i in range(4)]
def plate(c,x,y,r,rot,flat=.35,w=6.):
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));I=Ink(c,w);p=circle(0,0,r,max(3.,r*flat));I.shape(p,'#FFFFFF','#CFD9E8',None,(-5,-5));c.drawPath(circle(0,0,r*.80,max(1.,r*flat*.80)),strokep('#3F8BE0',6));c.drawPath(circle(0,2,r*.55,max(1.,r*flat*.5)),strokep('#B9C6D8',4));c.restore()
def twinkle(c,x,y,r,rot=0.,col='#FFE14A',w=5.):
    p=poly([(x+cos(rot+i*pi/5-pi/2)*(r if i%2==0 else r*.45),y+sin(rot+i*pi/5-pi/2)*(r if i%2==0 else r*.45),2) for i in range(10)]);Ink(c,w).shape(p,col,'#F2A900',None,(-3,-4))
def feetwheel(c,x,y,s,t,n=5,col='#E3D6FF',c2='#B79CFF'):
    """legs so fast that only a wheel is left"""
    c.save();c.translate(x,y);c.scale(s,s);I=Ink(c,6.5/s);R=52;c.drawPath(circle(0,-R,R*1.18,R),fillp(c2,.55))
    for i in range(3): a=t*2.1+i*2.1;c.drawPath(ribbon([(cos(a+q)*R*1.12,-R+sin(a+q)*R*.96) for q in np.linspace(0,1.5,8)],[1,3,5,7,8,7,5,2]),fillp(INK,.85))
    for i in range(n): a=t*2.1+i*2*pi/n;X,Y=cos(a)*R*1.05,-R+sin(a)*R*.9;p=tf(curve([(-22,-12),(4,-22),(38,-14),(46,2),(14,6),(-20,4)]),1.,rot=a+pi/2,dx=X,dy=Y);I.shape(p,col,c2,None,(-3,-6))
    c.restore()
