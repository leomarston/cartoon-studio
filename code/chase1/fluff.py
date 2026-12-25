"""FLUFF, the dust bunny: a ball of dust with two ears, big feet and a bottle cap. Origin on the ground between the feet, ball radius 100."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ink'))
from toon import *
FUR,FURS,FURL='#B79CFF','#8E6FE0','#E3D6FF';PINK,PINKD='#FF7DAE','#D94A85';CAP,CAPD='#1EA7FF','#0B6FC2'
BASE=dict(sx=1.,sy=1.,lean=0.,up=0.,look=(0.,0.),eye=(1.,1.),pup=1.,lid=(0.,0.),brow=(0.,0.),browa=(0.,0.),mouth='smile',m=1.,earL=(-.28,.10,1.),earR=(.24,-.05,1.),turn=0.,armL=(-118,-92,'open',0.),armR=(118,-92,'open',0.),footL=(-46,0,0.),footR=(46,0,0.),legs=True,cap=(0.,0.,.18),cheek=0.,spike=1.,chew=0.,bendL=1.,bendR=-1.,tongue=0.,sweat=0.,back=False)
def fluffball(rx,ry,k=1.,seed=0,sway=0.):
    """outline of the ball: smooth arcs with flicks of dust that all fall the same way"""
    F=[(-116,.17,1),(-93,.24,1),(-70,.15,-1),(-24,.12,-1),(6,.20,-1),(33,.13,-1),(62,.17,-1),(92,.12,1),(121,.17,1),(150,.13,1),(176,.21,1),(204,.12,1)]
    pts=[]
    for i,(a,l,d) in enumerate(F):
        nx=F[(i+1)%len(F)][0]+(360 if i==len(F)-1 else 0);a0=a;l=l*k*(1+.25*sin(seed*2.1+i*1.7))
        def q(an,r): t=math.radians(an);return (rx*r*cos(t),ry*r*sin(t))
        if d>0: pts+=[(*q(a0-9,1.0),),(*q(a0-2+7*sway,1+l),0),(*q(a0+3,1.0),0)]
        else: pts+=[(*q(a0-3,1.0),0),(*q(a0+2+7*sway,1+l),0),(*q(a0+9,1.0),)]
        pts.append((*q((a0+nx)/2.,1.015),))
    return curve(pts)
def hand(I,x,y,a,kind,side,c=FUR,s=1.):
    """a mitten: open, fist, point, flat, wave; a = direction of the arm that brings it"""
    m=lambda p:tf(p,s*1.,s*1.*side,rot=a,dx=x,dy=y)
    if kind=='open': parts=[ribbon([(4,2),(20,-14),(34,-24)],[17,18,13]),ribbon([(8,2),(30,-2),(46,-4)],[17,18,13]),ribbon([(6,6),(26,14),(38,20)],[16,17,12]),ribbon([(0,-4),(4,-20),(8,-32)],[15,15,11]),circle(8,1,17)]
    elif kind=='point': parts=[ribbon([(6,-4),(34,-6),(58,-6)],[17,17,13]),circle(12,4,20),ribbon([(6,-6),(10,-22),(20,-28)],[14,13,10])]
    elif kind=='flat': parts=[ribbon([(0,2),(24,0),(46,2)],[22,26,16]),ribbon([(4,-6),(12,-20),(24,-26)],[13,13,9])]
    else: parts=[circle(14,2,21),ribbon([(8,-10),(16,-20),(28,-16)],[13,13,10])]
    parts=[m(p) for p in parts];[I.out(p,I.w*.72) for p in parts];[I.c.drawPath(p,fillp(c)) for p in parts]
    if kind=='fist': [I.line([tuple(m(poly([(22,-6+9*i),(32,-5+9*i)],0,False)).getPoint(j)) for j in(0,1)],4.) for i in range(2)] if 0 else None
def bez(p0,m,p1,n=9): return [((1-t)**2*p0[0]+2*t*(1-t)*m[0]+t*t*p1[0],(1-t)**2*p0[1]+2*t*(1-t)*m[1]+t*t*p1[1]) for t in (i/(n-1) for i in range(n))]
def arm(I,p0,p1,kind,side,bend,c=FUR,s=1.,w=17.,melt=True):
    """a noodle: one smooth curve from the shoulder to the wrist, melted into the body"""
    dx,dy=p1[0]-p0[0],p1[1]-p0[1];d=hypot(dx,dy)+1e-6;nx,ny=-dy/d,dx/d;b=bend*min(78.,96-.24*d) if d<400 else 0;m=(p0[0]+dx*.42+nx*b,p0[1]+dy*.42+ny*b);P=bez(p0,m,p1)
    L=ribbon(P,[w*1.12-w*.26*(i/8) for i in range(9)],4);I.out(L,I.w*.78);I.c.drawPath(L,fillp(c));ux,uy=P[1][0]-p0[0],P[1][1]-p0[1];u=hypot(ux,uy)+1e-6;ux/=u;uy/=u
    if melt: I.c.drawPath(ribbon([(p0[0]-ux*20,p0[1]-uy*20),(p0[0]-ux*2,p0[1]-uy*2),(p0[0]+ux*13,p0[1]+uy*13)],[w*2.2,w*1.7,w*1.02],6,False),fillp(c))
    a=atan2(P[-1][1]-P[-3][1],P[-1][0]-P[-3][0]);hand(I,p1[0],p1[1],a,kind,side,c,s)
def foot(I,x,y,a,c=FURL,k=1.):
    p=tf(curve([(-26,-2,),(-24,-20),(4,-30),(40,-26),(56,-10),(52,1),(20,3)]),k,rot=a,dx=x,dy=y);I.shape(p,c,FUR,I.w*.8,(-3,-9));[I.line([(q.x(),q.y()) for q in (tf(poly([(36+9*i,-19+3*i),(41+7*i,-9+2*i)],0,False),k,rot=a,dx=x,dy=y).getPoint(j) for j in(0,1))],4.5) for i in range(2)]
def ear(I,x,y,a,bend,L,c=FUR,back=False):
    """a = angle from straight up, bend = how much the tip falls over"""
    P=[];an=a-pi/2;px,py=x,y;n=5
    for i in range(n+1): P.append((px,py));an+=bend*(.5+i*.28)/n*1.6;px+=cos(an)*150*L/n;py+=sin(an)*150*L/n
    p=ribbon(P,[30,47,56,54,40,13],8);I.shape(p,c,FURS,I.w*.92,(-8,-5))
    if not back: I.c.drawPath(ribbon(P[1:],[9,23,25,18,4],8),fillp(PINK))
def bunny(c,x,y,s,w=None,flip=1,rot=0.,**k):
    p={**BASE,**k};I=Ink(c,(w or 7.)/s);c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s*flip,s);T=p['turn'];R=100.;rx,ry=R*p['sx'],R*p['sy'];cy=-(24+ry)-p['up'];ln=p['lean'];top=lambda u,v:(u*rx+ln*(-(v*ry)+0)*1.+T*0,cy+v*ry)
    # far arm and legs
    if p['legs']:
        for(fx,fy,fa),sd in((p['footL'],-1),(p['footR'],1)):
            hx,hy=top(.36*sd,.86);L=ribbon([(hx,hy),((hx+fx)/2+(6*sd),(hy+fy-16)/2),(fx,fy-15)],[19,17,16],8);I.out(L,I.w*.72);c.drawPath(L,fillp(FUR));foot(I,fx-(4 if abs(T)<.4 else 0),fy,fa,k=1. if T>=-.3 else 1.) if abs(T)>.35 or sd>0 else (c.save(),c.translate(fx,fy),c.scale(-1,1),foot(I,0,0,-fa),c.restore())
    ea,eb,el=p['earL'];ex,ey=top(-.30+.10*T,-.90);ear(I,ex,ey,ea+ln*.8,eb,el);ea,eb,el=p['earR'];ex,ey=top(.32+.10*T,-.90);ear(I,ex,ey,ea+ln*.8,eb,el)
    if p['back']:
        for A,sd,bd in((p['armL'],-1,p['bendL']),(p['armR'],1,p['bendR'])): sx_,sy_=top(.74*sd+.10*T,-.12);arm(I,(sx_,sy_),(A[0],A[1]),A[2],sd,bd,s=A[4] if len(A)>4 else 1.,w=18.,melt=False)
    elif T>.3 or T<-.3: sd=-1 if T>0 else 1;A=p['armL'] if sd<0 else p['armR'];sx_,sy_=top(.70*sd*(1-abs(T))-sd*.55*abs(T),.22);arm(I,(sx_,sy_),(A[0],A[1]),A[2],sd,(p['bendL'] if sd<0 else p['bendR'])*30/46.,s=A[4] if len(A)>4 else 1.)
    # the ball
    b=tf(fluffball(rx,ry,p['spike'],0,.6*p['cheek']*0),1,skx=0);m=skia.Matrix();m.setAll(1,-ln,0,0,1,cy,0,0,1);q=skia.Path();b.transform(m,q);b=q;I.shape(b,FUR,FURS,None,(-16,-20))
    c.save();c.clipPath(b,doAntiAlias=True);bx,by=top(.16*T,.62);c.drawPath(circle(bx,by,rx*.56,ry*.50),fillp(FURL));c.restore()
    # bottle cap
    cx_,cy_,cr=p['cap'];ux,uy=top(.02+.10*T,-1.06);c.save();c.translate(ux+cx_,uy+cy_);c.rotate(math.degrees(cr+ln*.8));sk=[];n=11
    for i in range(n+1): t=pi-pi*i/n;sk.append((43*cos(t),2+13*sin(t)))
    z=[(-33,-12),(-43,2)];[z.extend([((a[0]+b[0])/2,(a[1]+b[1])/2+7),b]) for a,b in zip(sk,sk[1:])];z+=[(33,-12)];cp=pop(curve([(x_,y_) if i%1==0 else 0 for i,(x_,y_) in enumerate(z)]),circle(0,-12,33,11),'union');I.shape(cp,CAP,CAPD,I.w*.8,(-6,-6));[I.line([(a[0]*.98,a[1]+2),(a[0]*.80,a[1]*.55-8)],3.4,CAPD) for a in sk[1:-1]];c.drawPath(circle(0,-13,30,9.5),fillp('#7FD0FF'));c.drawPath(circle(0,-13,30,9.5),strokep(CAPD,3));st=[];[st.append((cos(-pi/2+i*pi/5)*(17 if i%2==0 else 7),-13+sin(-pi/2+i*pi/5)*(17 if i%2==0 else 7)*.34)) for i in range(10)];c.drawPath(poly(st,0),fillp('#FFFFFF'));c.restore()
    # face
    f=lambda u,v:top(u+.30*T,v)
    eyes(I,c,f,p,rx,ry);mouth(I,c,f,p,rx,ry)
    nx,ny=f(.0+.05*T,.13);n=curve([(nx-13,ny-8),(nx,ny-12),(nx+13,ny-8),(nx,ny+9)]);I.shape(n,PINK,PINKD,I.w*.55,(-3,-4))
    # near arms
    for A,sd,bd in((p['armL'],-1,p['bendL']),(p['armR'],1,p['bendR'])):
        if p['back'] or (T>.3 and sd<0) or (T<-.3 and sd>0): continue
        sx_,sy_=top(.80*sd*(1-abs(T))-.36*T,.30);arm(I,(sx_,sy_),(A[0],A[1]),A[2],sd,bd,s=A[4] if len(A)>4 else 1.)
    if p['sweat']>0:
        for i in range(3): a=-2.3+.75*i*.9;r=135+40*p['sweat'];dx,dy=cos(a)*r,cy+sin(a)*r;d=tf(curve([(0,-17,0),(9,2),(0,11),(-9,2)]),1,rot=a+pi/2,dx=dx,dy=dy);I.shape(d,'#BFF0FF',None,I.w*.45)
    c.restore();return cy
def eyes(I,c,f,p,rx,ry):
    T=p['turn'];lk=p['look'];E=[]
    for i,sd in enumerate((-1,1)):
        o=p['eye'][i];w_=rx*.335*(1-.16*abs(T)*(1 if sd*T>0 else 0))*(1+.10*max(0,o-1));h_=ry*.46*max(.06,o);X,Y=f(.315*sd*(1-.10*abs(T)),-.30-.10*max(0.,o-1));E.append((X,Y,w_,h_,o,i,sd))
    for X,Y,w_,h_,o,i,sd in E:
        if o<.12: I.brush([(X-w_*.95,Y+3),(X,Y-13),(X+w_*.95,Y+3)],[5,11,5]);continue
        e=circle(X,Y,w_,h_);I.out(e,I.w*.66)
    for X,Y,w_,h_,o,i,sd in E:
        if o<.12: continue
        e=circle(X,Y,w_,h_);c.drawPath(e,fillp('#FFFFFF'));c.save();c.clipPath(e,doAntiAlias=True);pr=rx*.125*p['pup'];px,py=X+lk[0]*(w_-pr*.9),Y+lk[1]*(h_-pr*1.1);pr>0 and (c.drawPath(circle(px,py,pr,pr*1.32),fillp(INK)),c.drawPath(circle(px+pr*.30,py-pr*.50,pr*.32),fillp('#FFFFFF')))
        l=p['lid'][i]
        if l: y0=Y-h_+2*h_*abs(l);a=p['browa'][i];q=poly([(X-w_*1.6,Y-h_*1.6),(X+w_*1.6,Y-h_*1.6),(X+w_*1.6,y0+a*w_*1.6),(X-w_*1.6,y0-a*w_*1.6)],0);c.drawPath(q,fillp(FUR));c.drawPath(poly([(X-w_*1.6,y0-a*w_*1.6),(X+w_*1.6,y0+a*w_*1.6)],0,False),strokep(INK,I.w*.62))
        c.restore()
        bh=p['brow'][i];a=p['browa'][i];by=Y-h_-15-24*bh
        if bh or a: I.brush([(X-w_*.72,by+5-a*w_*.72),(X,by-5),(X+w_*.72,by+5+a*w_*.72)],[7,15,7])
def mouth(I,c,f,p,rx,ry):
    k,m=p['mouth'],p['m'];X,Y=f(.02,.36);T=p['turn'];w=rx*.46*(1-.15*abs(T))
    teeth=lambda x,y,s=1.:(I.shape(poly([(x-16*s,y,2),(x-.5,y,2),(x-1.5,y+22*s,5),(x-15*s,y+21*s,5)]),'#FFFFFF',None,I.w*.45),I.shape(poly([(x+.5,y,2),(x+16*s,y,2),(x+15*s,y+21*s,5),(x+1.5,y+22*s,5)]),'#FFFFFF',None,I.w*.45))
    if k=='smile': I.brush([(X-w*.62,Y-9*m),(X-w*.3,Y+7*m),(X,Y+10*m),(X+w*.3,Y+7*m),(X+w*.62,Y-9*m)],[4,8,9,8,4]);teeth(X,Y+9*m)
    elif k=='chew':
        a=p['chew'];q=curve([(X-w*.55,Y+4),(X-w*.1,Y+10+7*sin(a)),(X+w*.5,Y+2+5*cos(a))],False);c.drawPath(q,strokep(INK,8));pf=16+8*sin(a);[I.shape(circle(X+sd*w*.95,Y+2+4*sin(a+sd),pf+4,pf),FURL,None,I.w*.5) for sd in(-1,1)];teeth(X,Y+9+5*sin(a),.8)
    elif k in('o','gulp'): r=(13 if k=='gulp' else 21)*m;e=circle(X,Y+8,r*.9,r*1.15);I.shape(e,'#5A0F2E',None,I.w*.6)
    elif k=='flat': I.brush([(X-w*.42,Y+5),(X,Y+3),(X+w*.42,Y+6)],[4,9,4])
    elif k=='wobble': q=[(X-w*.62+i*w*1.24/8,Y+6+(5*m if i%2 else -5*m)) for i in range(9)];c.drawPath(curve(q,False),strokep(INK,8))
    elif k in('scream','laugh','grin'):
        h=ry*(.62*m if k=='scream' else .42*m if k=='laugh' else .26*m);ww=w*(1.05 if k=='scream' else 1.12);q=curve([(X-ww,Y-10,0),(X,Y-3 if k!='scream' else Y-14),(X+ww,Y-10,0),(X+ww*.80,Y+h*.62),(X,Y+h),(X-ww*.80,Y+h*.62)]);I.shape(q,'#5A0F2E',None,I.w*.72);c.save();c.clipPath(q,doAntiAlias=True)
        if k!='grin': c.drawPath(circle(X+4,Y+h*(.98),ww*.62,h*.46),fillp('#FF6E8E'));c.drawPath(poly([(X+2,Y+h*.62),(X+3,Y+h*.95)],0,False),strokep('#D9416A',5))
        else: c.drawPath(rect(X-ww,Y-14,ww*2,h+20),fillp('#FFFFFF'));[I.line([(X-ww+i*ww*2/7,Y-14),(X-ww+i*ww*2/7,Y+h+6)],4.) for i in range(1,7)];I.line([(X-ww,Y+h*.45),(X,Y+h*.52),(X+ww,Y+h*.45)],4.)
        c.restore();c.drawPath(q,strokep(INK,I.w*.5))
        if k!='grin': c.save();c.clipPath(q,doAntiAlias=True);teeth(X,Y-9 if k!='scream' else Y-16,1.15);c.restore()
    if p['tongue']>0: t=p['tongue'];q=ribbon([(X+4,Y+8),(X+10,Y+8+30*t),(X+24*t,Y+8+58*t)],[22,28,20],8);I.shape(q,'#FF6E8E','#D9416A',I.w*.55,(-5,-4))
if __name__=='__main__':
    P=[dict(),dict(mouth='chew',chew=1.,eye=(.05,.05),earL=(-.5,-.4,1.),earR=(.5,.4,1.),armR=(44,-70,'fist',0),armL=(-44,-70,'fist',0),bendL=1.4,bendR=-1.4),
     dict(sx=.80,sy=1.30,up=60,mouth='scream',m=1.35,eye=(1.5,1.4),pup=.42,earL=(-.10,.0,1.45),earR=(.12,.0,1.45),brow=(.6,.6),spike=2.2,cap=(0,-120,.5),armL=(-150,-260,'open',0),armR=(150,-250,'open',0),footL=(-52,-46,-.5),footR=(52,-46,.5),bendL=-1,bendR=1,sweat=.6),
     dict(turn=.85,lean=.35,mouth='scream',m=.8,look=(-.9,.1),eye=(1.3,1.25),pup=.7,earL=(-1.35,.25,1.2),earR=(-1.15,.3,1.2),armL=(150,-150,'open',0),armR=(-120,-96,'fist',0),footL=(-90,-20,.9),footR=(92,-34,-.5),spike=1.5),
     dict(mouth='smile',m=1.2,eye=(1.,1.),lid=(.42,.42),look=(.55,.1),brow=(.1,.35),browa=(0.,-.1),armL=(-88,-40,'fist',0),armR=(128,-190,'point',0),bendR=1.,earL=(-.2,-.6,1.),earR=(.35,.5,1.)),
     dict(sx=1.08,sy=.94,mouth='gulp',eye=(1.35,1.35),pup=.5,look=(0,0),brow=(.3,.3),browa=(-.35,.35),earL=(-1.5,-.5,.95),earR=(1.5,.5,.95),armL=(-60,-60,'fist',0),armR=(60,-60,'fist',0),sweat=.3)]
    F=[]
    for p in P: fr=Frame('#FFC83A');fr.c.save();fr.c.translate(0,0);fr.c.drawPath(circle(960,960,330,46),fillp('#E39A10'));bunny(fr.c,960,960,2.25,8.,**p);fr.c.restore();F.append(fr.arr())
    sheet(F,'fluff.png',3,640)
