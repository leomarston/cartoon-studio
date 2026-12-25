"""The name of the show, made of what it is about. Letters of lint, one of them has ears, one gets a button. Then two lamps go on behind them."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from morning import *
from vrumm2 import eye as veye,VB
W_=60.
def arcp(cx,cy,rx,ry,a0,a1,n=14): return [(cx+rx*cos(a),cy+ry*sin(a)) for a in np.linspace(a0,a1,n)]
LET=dict(D=[[(0,0),(0,-230)],[(0,-230),(70,-226)]+arcp(62,-115,96,112,-pi/2+.1,pi/2-.1)+[(70,-3),(0,0)]],
 U=[[(0,-232),(0,-96)]+arcp(80,-92,80,92,pi,0)+[(160,-96),(160,-232)]],
 S=[arcp(80,-176,72,54,-.45,-pi-1.25,14)+[(82,-117)]+arcp(78,-56,76,56,-1.15,pi-.40,14)],
 T=[[(-6,-230),(176,-230)],[(85,-230),(85,0)]],
 B=[[(0,0),(0,-230)],[(0,-230),(64,-228)]+arcp(66,-174,62,55,-pi/2+.1,pi/2-.1)+[(60,-118),(0,-118)],[(60,-118)]+arcp(70,-59,74,58,-pi/2+.1,pi/2-.1)+[(64,-1),(0,0)]],
 N=[[(0,0),(0,-230)],[(0,-226),(150,-6)],[(150,0),(150,-230)]],Y=[[(0,-232),(80,-112)],[(162,-232),(80,-112)],[(80,-112),(76,0)]])
_L={}
def letter(ch,seed):
    k=(ch,seed)
    if k in _L: return _L[k]
    p=None
    for S in LET[ch]:
        X=cr(S,False,5) if len(S)>4 else np.array(S,float);q=skia.Path();pp=topath(X) if 0 else skia.Path();pp.moveTo(*map(float,X[0]));[pp.lineTo(*map(float,z)) for z in X[1:]];skia.Paint(Style=skia.Paint.kStroke_Style,StrokeWidth=W_,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join).getFillPath(pp,q);q=skia.Simplify(q) or q;p=q if p is None else skia.Op(p,q,skia.kUnion_PathOp)
    # the woolly edge: bumps, and here and there a tuft
    m=skia.PathMeasure(p,False);i=0
    while 1:
        L=m.getLength();s=0.
        while s<L:
            pos,tan=m.getPosTan(s);nx,ny=tan.fY,-tan.fX;r=8+5*hs(i,seed);c_=circle(pos.fX-nx*3,pos.fY-ny*3,r*1.15,r);p=skia.Op(p,c_,skia.kUnion_PathOp)
            if hs(i,seed+3)<.045: h=26+18*hs(i,seed+5);w=11;tx,ty=tan.fX,tan.fY;q=topath(np.array([(pos.fX-tx*w,pos.fY-ty*w),(pos.fX+nx*h+tx*10,pos.fY+ny*h+ty*10),(pos.fX+tx*w,pos.fY+ty*w)]));p=skia.Op(p,q,skia.kUnion_PathOp)
            s+=17+6*hs(i,seed+1);i+=1
        if not m.nextContour(): break
    _L[k]=p;return p
ROW=[('D',566,418),('U',822,418),('S',1078,418),('T',1326,418),('B',390,880),('U',650,880),('N',920,880),('N',1186,880),('Y',1440,880)]
def drawl(c,i,x,y,sx=1.,sy=1.,rot=0.,shade=0.):
    ch=ROW[i][0];p=letter(ch,i);c.save();c.translate(x+80,y);c.rotate(math.degrees(rot));c.scale(1.12*sx,1.12*sy);c.translate(-80,0);c.drawPath(shift(p,-16,17),fillp('#140C14',.55));c.drawPath(p,strokep(INK,13));c.drawPath(p,fillp(FUD))
    c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(shift(p,-9,-10),fillp(FU));c.restore();P=Pen(c,5.,None,i)
    for j in range(4): u,v=hs(j,i+.3)*150,-20-200*hs(j,i+.7);c.save();c.clipPath(p,doAntiAlias=True);P.line([(u-11,v-8),(u,v),(u+3,v+13)],4.4,(.4,.5));c.restore()
    c.restore()
def title(t):
    """132 frames"""
    lit=KF(t,[(0,0.),(18,1.,'io'),(300,1.)]);off=KF(t,[(104,0.),(106,1.,'out'),(300,1.)]);cam=(815,430,1.86);fr=Frame('#000000');fr.world(cam);c=fr.c;under(c,t,things=(),lit=lit*(1-.75*off),sl=-60.);fr.end();c.drawColor(C('#1A0F1A',.34+.22*off))
    T0=[16,21,26,31,40,45,50,55,60];go=[118+k*.9 for k in(3,2,1,0,4,3,2,1,0)]
    if t>=100:                                                   # who's that
        c.save();c.translate(0,0);P=Pen(c,9.)
        for i,(x,y,r) in enumerate(((176,262,112),(388,206,80))):
            on=t>=(104,108)[i];l=1. if t<100 else 0.
            if t>=102: veye(P,{**VB,'lamp':1. if on else 0.,'look':KF(t,[(104,(0.,0.)),(110,(0.,0.)),(113,(.8,.45),'io'),(200,(.8,.45))]),'lid':(.0,.0) if t<112 else (.24,.24),'lida':(0,0) if t<112 else (.35,.35)},x,y,r,i,i==1)
        c.restore()
    ear_=KF(t,[(70,0.),(75,1.25,'out'),(79,.9),(83,1.)]) if t>=70 else 0.;ef=KF(t,[(75,0.),(80,1.25,'out'),(84,.9),(88,1.)]) if t>=75 else 0.;scared=KF(t,[(108,0.),(111,1.,'out'),(300,1.)])
    for i,(ch,x,y) in enumerate(ROW):
        if t<T0[i]: continue
        u=t-T0[i];z=KF(u,[(0,.25),(3,1.22,'out'),(7,.90),(11,1.04),(15,1.)]) if u<15 else 1.;sx=2-z if z>.8 else z+.4;sy=z*(1-.05*scared);dx=dy=0.;rot=0.
        if scared: dx=(3.2*sin(t*1.45+i*1.3))*scared+18*scared;rot=.03*scared
        g=t-go[i]
        if g>0: dx-=(9*g**2.1);dy-=(y-300)*min(1,g/9.)*.6;rot-=.09*g;sx*=1+.12*g;sy*=max(.2,1-.07*g)
        if x+dx<-500: continue
        if i==5 and (ear_>0 or ef>0):
            c.save();c.translate(x+80+dx,y+dy);c.rotate(math.degrees(rot));c.scale(1.12*sx,1.12*sy);c.translate(-80,0);P=Pen(c,6.2,None,3);b_=KF(t,[(108,0.),(112,1.,'out'),(300,1.)]);ear_>0 and ear(P,0,-232,-.18+.05*sin(t*.2)-.75*b_*(t>=108),.45,1.02*ear_);ef>0 and ear(P,160,-232,.16+.05*sin(t*.2+1)-.9*b_*(t>=108),.4,.98*ef);c.restore()
        drawl(c,i,x+dx,y+dy,sx,sy,rot)
        if u<9: puff(c,x+80,y-10,120,u/9.,i,5.,col='#D9CBDD',sh='#B3A0BC')
    # the button comes rolling over the top of the word and falls into the D
    if t>=82:
        Dx,Dy=ROW[0][1]+70*1.12-4,470-115*1.12
        if t<104 or t<go[0]:
            if t<98: u=(t-82)/16.;x=1960+(560-1960)*u if u<1 else 560;x=KF(t,[(82,1980.),(96,Dx+70,'lin'),(98,Dx+16,'lin')]);y=KF(t,[(82,106.),(93,106.),(98,92.)])-26*abs(sin((t-82)*.55))*(t<95);a=-(1980-x)/52.
            else: u=min(1,(t-98)/4.);x,y=Dx+16*(1-u),92+(Dy-92)*u*u;a=-26.9
            k=KF(t,[(102,1.),(104,1.12),(107,1.)]) if t>=102 else 1.;brass(c,x+(3.2*sin(t*1.46)+18)*scared,y,54*k,a if t<102 else -26.9,7.)
        elif t<130: g=t-go[0];x=Dx+18-9*g**2.1;x>-200 and brass(c,x,Dy-(170)*min(1,g/9.)*.6,54,-26.9-.3*g,7.)
    if t>=118:
        for i in range(9): u=((t-118)*.10+hs(i,1))%1;y=140+760*hs(i,2);dash(c,1700*(1-u)+200,y,1700*(1-u)+520,y,9,'#E9DCE8',.45)
    vignette(c,U_,.75);f=fr.arr();k=KF(t,[(0,0.),(8,1.),(126,1.),(131,0.),(200,0.)]);return cv2.convertScaleAbs(f,alpha=k) if k<1 else f
SHOTS=[('title',132)]
if __name__=='__main__': pass
