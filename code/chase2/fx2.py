"""Effects and small things in the new hand."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ink'))
from ink import *
import contextlib
@contextlib.contextmanager
def stretch(c,x,y,a,k,k2=None):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(k,k2 or 1/math.sqrt(k));c.rotate(-math.degrees(a));c.translate(-x,-y)
    try: yield
    finally: c.restore()
def ellp(x,y,rx,ry,n=12): return [(x+rx*cos(t),y+ry*sin(t)) for t in np.linspace(0,2*pi,n,endpoint=False)]
def shadow(c,x,y,rx,ry=20,col='#1C1012',a=.40):
    """one hard shape, away from the window: to the lower left"""
    c.drawPath(topath(np.array([(x-rx*1.42,y+ry*1.35),(x-rx*1.10,y+ry*.25),(x-rx*.55,y-ry*.55),(x+rx*.30,y-ry*.75),(x+rx*.92,y-ry*.35),(x+rx*.98,y+ry*.15),(x+rx*.45,y+ry*.75),(x-rx*.35,y+ry*1.05),(x-rx*.95,y+ry*1.75)])),fillp(col,a))
def puff(c,x,y,r,u,seed=0,w=3.4,col='#E9DCC4',sh='#C9B598',rise=.7):
    if not 0<=u<1: return
    k=ez('out3',min(1,u*3.2+.25))*(1-ez('in',max(0,(u-.3)/.7)));p=None
    for i in range(6):
        a=i*2*pi/6+seed*1.3;d=r*(.50+.60*u);q=circle(x+cos(a)*d*1.2,y+sin(a)*d*.58-r*u*rise,max(1.,r*k*(.42+.32*hs(i,seed))));p=q if p is None else pop(p,q)
    if u<.45: p=pop(p,circle(x,y-r*u*rise,r*k*.62))
    c.drawPath(p,strokep(INK,2*w));c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(p,fillp(sh));c.drawPath(shift(p,-r*.10,-r*.16),fillp(col));c.restore()
def burst(c,x,y,r,n=11,k=.52,rot=0.,col='#F6D24A',w=5.,seed=0):
    P=[];[P.append((x+cos(rot+i*pi/n)*r*(1-.26*hs(i,seed) if i%2==0 else k*(.8+.35*hs(i,seed+3))),y+sin(rot+i*pi/n)*r*(1-.26*hs(i,seed) if i%2==0 else k*(.8+.35*hs(i,seed+3))),0)) for i in range(2*n)];p=topath(np.array([q[:2] for q in P]));w and c.drawPath(p,strokep(INK,2*w));c.drawPath(p,fillp(col))
def dash(c,x0,y0,x1,y1,w,col='#FFF4DC',a=.85): c.drawPath(ribbon([(x0,y0),((x0*2+x1)/3,(y0*2+y1)/3),(x1,y1)],[.5,w,.5],4),fillp(col,a))
def radial(c,x,y,r0,r1,n,seed,col,w=26,a=1.):
    for i in range(n): an=(i+.8*hs(i,seed))*2*pi/n;q=r0*(1+.6*hs(i,seed+5));d=w*(.3+hs(i,seed+9))/r1;c.drawPath(topath(np.array([(x+cos(an)*q,y+sin(an)*q),(x+cos(an-d)*r1,y+sin(an-d)*r1),(x+cos(an+d)*r1,y+sin(an+d)*r1)])),fillp(col,a))
def suck(c,x,y,a,t,n=8,L=300,sp=.6,w=5.,col='#FFF4DC'):
    for i in range(n):
        u=(hs(i,2)+t*.17)%1;d=(hs(i,4)-.5)*2*sp;R_=L*(1-u)+50;l=50+90*(1-u);an=lambda r:a+d*(.30+.70*min(1.2,r/L));c.drawPath(ribbon([(x+cos(an(r))*r,y+sin(an(r))*r) for r in(R_,R_+l*.5,R_+l)],[.5,w*(.6+.6*(1-u)),.5],5),fillp(col,.8*sin(pi*min(1,max(0,u)))**.6))
CK_,CKD='#C98F4B','#5A3320'
def cookie(c,x,y,r,rot=0.,bite=0,w=4.6,sq=1.):
    c.save();c.translate(x,y);c.scale(1,sq);c.rotate(math.degrees(rot));A=[]
    bt=[(-1.9,.30),(-1.25,.32),(-.62,.30)][:bite]
    for a in np.linspace(0,2*pi,40,endpoint=False):
        rr=r*(1+.018*sin(a*5)+.012*sin(a*9+1))
        for b,h in bt:
            d=(a-(b%(2*pi))+pi)%(2*pi)-pi
            if abs(d)<h: rr=r*(1-.30*math.sqrt(max(0,1-(d/h)**2)))
        A.append((rr*cos(a),rr*sin(a)))
    P=Pen(c,w,None,3);X=np.array(A);p=topath(X);c.drawPath(p,fillp(CK_));P.stroke(X,w,True);P.clip(X,lambda:[P.shape(ellp(cos(i*2.4)*r*.76*math.sqrt((i+.6)/9),sin(i*2.4)*r*.76*math.sqrt((i+.6)/9),r*.115,r*.10,8),CKD,w*.6) for i in range(9)]);[P.line([(r*.6*cos(q),r*.6*sin(q)),(r*.7*cos(q+.12),r*.7*sin(q+.12))],w*.6,(.4,.4)) for q in(.6,2.2,3.7,5.3)];c.restore()
def piece(c,x,y,r,rot,w=4.):
    ca,sa=cos(rot),sin(rot);T=lambda L:[(x+q[0]*r*ca-q[1]*r*sa,y+q[0]*r*sa+q[1]*r*ca,*q[2:]) for q in L];P=Pen(c,w,None,2);P.shape(T([(-1,-.55,0),(-.2,-.8),(.75,-.5),(.95,.2),(.2,.7),(-.7,.5),(-.78,.1,0),(-.98,-.1,0)]),CK_);[P.shape(T(ellp(q,z,.15,.13,7)),CKD,w*.6) for q,z in((-.35,-.25),(.35,-.2),(.05,.25))]
def crumbs(c,ev,t,g=1.3,col=CK_,floor=1e9,life=18):
    for e,x,y,vx,vy,r in ev:
        d=t-e
        if 0<=d<life: X,Y=x+vx*d,min(floor,y+vy*d+g*d*d/2);c.drawCircle(X,Y,r+2.2,fillp(INK));c.drawCircle(X,Y,r,fillp(col))
def drop(c,x,y,s=1.,rot=0.,w=3.2): Pen(c,w).shape([(x+(q[0]*cos(rot)-q[1]*sin(rot))*s,y+(q[0]*sin(rot)+q[1]*cos(rot))*s,*q[2:]) for q in((0,-22,0),(10,3),(0,14),(-10,3))],'#BFD9DC')
def sock(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s,s);P=Pen(c,4./s);X=P.shape([(-22,-70,0),(22,-70,0),(24,-10),(30,10),(74,22),(84,44),(66,62),(10,60),(-20,40),(-26,0)],'#E9E0CB');P.clip(X,lambda:([P.fill([(-40,q,0),(40,q,0),(40,q+15,0),(-40,q+15,0)],'#4F7F5C') for q in(-58,-28,2)],P.fill(ellp(80,44,30,30),'#4F7F5C')));P.stroke(X,None,True);c.restore()
def duck(c,x,y,s,rot,sq=1.):
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s,s*sq);P=Pen(c,4./s);P.shape([(-86,-30,0),(-50,-24),(-6,-34),(40,-30),(66,0),(40,34),(-30,36),(-70,16)],'#EBC13E');P.shape([(66,-60),(104,-50),(66,-38)],'#D9782F');P.shape(ellp(38,-58,34,34),'#EBC13E');P.fill(ellp(48,-66,6,8,8),INK);P.line([(-26,-2),(-4,14),(22,2)]);c.restore()
def paper(c,Q,w=3.6):
    P=Pen(c,w);L=lambda u,v:(Q[0][0]*(1-u)*(1-v)+Q[1][0]*u*(1-v)+Q[2][0]*u*v+Q[3][0]*(1-u)*v,Q[0][1]*(1-u)*(1-v)+Q[1][1]*u*(1-v)+Q[2][1]*u*v+Q[3][1]*(1-u)*v);m=lambda a,b,d:((a[0]+b[0])/2,(a[1]+b[1])/2+d);P.shape([(*Q[0],0),m(Q[0],Q[1],-9),(*Q[1],0),(*Q[2],0),m(Q[2],Q[3],11),(*Q[3],0)],'#E4DAC0')
    P.stroke(np.array([L(.1,.13),L(.9,.13)]),7.,False,col='#5C5048');P.fill([(*L(.10,.24),0),(*L(.46,.24),0),(*L(.46,.56),0),(*L(.10,.56),0)],'#9C8F80');[P.stroke(np.array([L(.54,.27+i*.08),L(.90,.27+i*.08)]),2.6,False,col='#9C8F80') for i in range(4)];[P.stroke(np.array([L(.10,.67+i*.085),L(.90-.3*(i==3),.67+i*.085)]),2.6,False,col='#9C8F80') for i in range(4)]
def plate(c,x,y,r,rot,flat=.35,w=4.):
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));P=Pen(c,w);P.shape(ellp(0,0,r,max(3.,r*flat)),'#EDE6D6');P.stroke(cr(ellp(0,0,r*.8,max(1.,r*flat*.8)),True),4.,True,col='#5E86A8');P.stroke(cr(ellp(0,2,r*.52,max(1.,r*flat*.5)),True),2.4,True,col='#B8AE98');c.restore()
def twinkle(c,x,y,r,rot=0.,col='#F6D24A',w=3.4):
    if r>2: Pen(c,w).shape([(x+cos(rot+i*pi/5-pi/2)*(r if i%2==0 else r*.45),y+sin(rot+i*pi/5-pi/2)*(r if i%2==0 else r*.45),0) for i in range(10)],col)
def feetwheel(c,x,y,s,t,n=4,col='#E6DDEE',c2='#A596C4'):
    c.save();c.translate(x,y);c.scale(s,s);P=Pen(c,4.4/s);R=52;c.drawPath(circle(0,-R,R*1.1,R*.94),fillp(c2,.5));[P.stroke(np.array([(cos(t*2.1+i*2.1+q)*R*1.12,-R+sin(t*2.1+i*2.1+q)*R*.96) for q in np.linspace(0,1.6,9)]),4.,False,(.6,.2)) for i in range(3)]
    for i in range(n): a=t*2.1+i*2*pi/n;X,Y=cos(a)*R*1.05,-R+sin(a)*R*.9;ca,sa=cos(a+pi/2),sin(a+pi/2);P.shape([(X+q[0]*ca-q[1]*sa,Y+q[0]*sa+q[1]*ca) for q in((-22,-10),(4,-20),(38,-13),(46,2),(14,6),(-20,4))],col)
    c.restore()
def streak(c,x0,x1,y,w,col,seed=0):
    P=[(x0,y)];n=4
    for i in range(n): P+=[(x0+(x1-x0)*(.35+.5*i/n+.1*hs(i,seed)),y-w*(.18+.32*i/n))]
    P+=[(x1,y-w/2),(x1,y+w/2)]+[(x0+(x1-x0)*(.30+.55*i/n+.12*hs(i,seed+4)),y+w*(.16+.32*i/n)) for i in range(n-1,-1,-1)];c.drawPath(topath(np.array(P)),fillp(col))
