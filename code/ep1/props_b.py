"""Two things for A, by B. cookiebtn: a round piece of the cookie with two chips, and it's his button. marble: glass, not a beach ball.
python3 props_b.py out.png"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from ink import *
CK,CKD,CKL,CHP='#C08B4F','#94643A','#D3A266','#5A3A2C'            # the same as crumb() in human.py
def R_(L,a,x=0,y=0,s=1.): ca,sa=cos(a),sin(a);return [(x+(q[0]*ca-q[1]*sa)*s,y+(q[0]*sa+q[1]*ca)*s,*q[2:]) for q in L]
def cookiebtn(c,x,y,r,a=0.,w=4.,bite=0.,k=1.):
    """same place in the call as chip(c,x,y,r,a,w). k 1..0 = how much of the rim is still there after polishing, bite 0..1 = somebody couldn't resist"""
    P=Pen(c,w,None,4);n=18;O=[]
    for i in range(n): t=i*2*pi/n;q=1.10+(.05*sin(i*2.7)+.035*sin(i*4.9))-(1-k)*(.10+.08*(i%5==2));O.append((q*cos(t),q*sin(t)))
    X=P.pts(R_(O,a,x,y,r));p=topath(X)
    if bite>0: b=skia.Path();[b.addCircle(x+r*(1.02*cos(-.7+d)),y+r*(1.02*sin(-.7+d)),r*.30*bite) for d in(-.42,0.,.42)];p=skia.Op(p,b,skia.kDifference_PathOp)
    c.drawPath(p,fillp(CK));c.save();c.clipPath(p,doAntiAlias=True);q=skia.Op(p,shift(p,-.17*r,-.20*r),skia.kDifference_PathOp);q and c.drawPath(q,fillp(CKD))
    P.stroke(cr([(x+r*.74*cos(t),y+r*.72*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)],True),w*.55,True,col=CKD)                       # the rim of a button
    for u,v in((-.66,.30),(.10,-.62),(.58,-.36),(-.16,.66)): m=R_([(u,v)],a,x,y,r)[0];c.drawPath(topath(cr(R_([(-.06,0),(0,-.05),(.07,.01),(0,.05)],a+u*4,m[0],m[1],r),True)),fillp(CKD))
    for sg in(-1,1): m=R_([(sg*.27,sg*.27)],a,x,y,r)[0];P.shape(R_([(-.20,.02),(-.11,-.17),(.07,-.19),(.20,-.03),(.13,.16),(-.08,.18)],a+sg*.5,m[0],m[1],r),CHP,w*.55)      # two chips, two holes
    c.restore();e=p;st=skia.Paint(AntiAlias=True,Color=C(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join);c.drawPath(e,st)
def crumbles(c,x,y,r,u,t=0,seed=3,floor=None,w=3.):
    """what comes off when one polishes a cookie. u 0..1 so many bits, they lie on his fur below it; t lets them fall (frames since)"""
    P=Pen(c,w);n=int(9*u)
    for i in range(n):
        a=.35+2.4*hs(i,seed);d=r*(1.25+.55*hs(i,seed+2));px,py=x+cos(a)*d*1.1,y+sin(a)*d*.9;f=max(0.,t-3*i);py+=1.1*f*f*(i%2);py=min(py,floor) if floor else py;q=r*(.10+.10*hs(i,seed+4))
        P.shape(R_([(-1,.1),(-.3,-.8),(.8,-.5),(1,.4),(.1,.9)],i*1.3,px,py,q),(CK,CKD,CK,CHP)[i%4],w*.7)
def marble(c,cx,cy,R,t=0,who=None,w=9.,warm='#E0985A'):
    """glass. who() draws him, small, in the middle; everything else bends round him"""
    D=topath(cr([(cx+R*cos(a),cy+R*sin(a)) for a in np.linspace(0,2*pi,28,endpoint=False)],True));c.drawPath(D,strokep(INK,w*2));c.save();c.clipPath(D,doAntiAlias=True);c.drawPath(D,fillp('#24474F'))
    f=lambda L,col,al=1.: c.drawPath(topath(cr([(cx+R*q[0],cy+R*q[1],*q[2:]) for q in L],True)),fillp(col,al))
    f([(-.78,.52),(-.30,.18),(.36,.16),(.86,.44),(.70,.92),(0,1.08),(-.66,.92)],'#3E7276');f([(-.50,.72),(0,.50),(.56,.66),(.40,1.0),(-.34,1.02)],'#5F9A93')                       # the light collects below
    s_=.03*sin(t*.05)                                          # a ribbon frozen in the glass, twisted once
    f([(-.98,-.34),(-.62,-.60+s_),(-.20,-.36),(.16,.10),(.58,.40),(.98,.28),(.92,.52),(.48,.66),(.02,.36),(-.30,-.08),(-.62,-.26),(-.92,-.10)],'#A8443A');f([(-.94,-.12),(-.60,-.28),(-.30,-.08),(.04,.38),(.48,.66),(.86,.56),(.66,.78),(.30,.80),(-.10,.52),(-.40,.12),(-.66,-.04),(-.90,.06)],'#D2A04A');f([(-.62,-.58+s_),(-.40,-.62),(-.02,-.30),(.30,.12),(.62,.34),(.58,.40),(.16,.10),(-.20,-.36)],'#D9CFBB')
    c.drawPath(D,fillp('#1D3C45',.42))
    # the room outside: light through the fringe, bent like on a spoon
    f([(-.80,-.30),(-.62,-.62),(-.30,-.82),(0,-.88),(.30,-.82),(.62,-.62),(.80,-.30),(.50,-.44),(0,-.52),(-.50,-.44)],warm,.62)
    for i in range(8):                                         # the fringe hangs in front of it
        u=-.70+i*.2;h=.10*hs(i,5);T=lambda v,o:(cx+R*((u+o)*(1.0-.42*(v+.35)**2)),cy+R*v);V=np.linspace(-1.02+.42*u*u,-.40+.20*u*u-h,8)
        c.drawPath(topath(np.array([T(v,-.055) for v in V]+[T(v,.055*(1-.5*k/7)) for k,v in enumerate(V[::-1])])),fillp('#24303C',.92))
    f([(-1.0,.30),(-.50,.42),(0,.46),(.50,.42),(1.0,.30),(1.0,.36),(.50,.49),(0,.53),(-.50,.49),(-1.0,.36)],'#1D3C45',.55)
    who and who()
    # rim: dark below, and one hard glint that says glass
    f([(-1.02,.05),(-.86,.46),(-.50,.80),(0,.93),(.50,.80),(.86,.46),(1.02,.05),(1.05,1.1),(-1.05,1.1)],'#152B33',.55)
    G=lambda a0,a1,r0,r1:[(cx+R*r*cos(a),cy+R*r*sin(a)) for r,A in((r1,np.linspace(a0,a1,9)),(r0,np.linspace(a1,a0,9))) for a in A]
    c.drawPath(topath(np.array(G(-2.62,-2.22,.66,.88))),fillp('#FBF3DC',.92));c.drawPath(topath(np.array(G(-2.17,-1.86,.66,.88))),fillp('#FBF3DC',.92));c.drawPath(topath(np.array(G(.45,.95,.80,.88))),fillp('#BFE0DA',.45));c.restore()
def lintbit(c,x,y,r,a=0.,w=3.,seed=0,col=None):
    """what falls off him: a pinch of lint. Round and scruffy, no two alike, one wisp and a few loose hairs"""
    from fluff2 import FU,FUD
    n=6+int(2*hs(5,seed));O=[];wi=int(hs(1,seed)*n);ax,ay=1.0+.30*hs(2,seed),.78+.22*hs(4,seed);q=lambda t,k:(r*k*cos(t)*ax,r*k*sin(t)*ay)
    for i in range(n):
        d=2*pi/n;t=i*d+.35*(hs(i,seed)-.5);h=.84+.20*hs(i,seed+3);O+=[q(t,.80),q(t+d*.5,h+.10)]
        if i==wi: O[-1:]=[q(t+d*.35,h+.08),(*q(t+d*.75,1.42),0),q(t+d*.95,.84)]
    c.save();c.translate(x,y);c.rotate(math.degrees(a));P=Pen(c,w)
    for k in range(2+(r>12)):                                  # hairs
        t=2*pi*hs(k,seed+7);u=t+.9*(hs(k,seed+8)-.5);P.line([q(t,.7),q((t+u)/2+.25,1.25),q(u+.1,1.55+.25*hs(k,seed+9))],max(1.1,w*.45),(.05,.5))
    P.shape(O,col or FU);r>8 and P.line([(-r*.34,-r*.08),(-r*.05,r*.10),(r*.02,r*.34)],w*.6,(.3,.5));r>13 and P.line([(r*.18,-r*.38),(r*.36,-r*.26),(r*.40,-r*.06)],w*.55,(.3,.5));c.restore()
def sqrt_(q): return math.sqrt(max(0.,q))
if __name__=='__main__':
    from fluff2 import fluff
    F=[]
    fr=Frame('#5E4450');c=fr.c;at=fluff(c,560,980,3.6,8.,1,seed=1,btn=19,hide='c');fluff(c,1420,980,3.6,8.,1,seed=1,btn=0,hide='c');cookiebtn(c,1420-34*3.6,980-104*3.6,21*3.6,.05,7.);F.append(fr.arr())
    fr=Frame('#5E4450');c=fr.c;fluff(c,560,980,3.6,8.,1,seed=1,btn=0,hide='c');X,Y=560-34*3.6,980-104*3.6;cookiebtn(c,X,Y,21*3.6,.05,7.,0.,.0);crumbles(c,X,Y,21*3.6,1.,w=6.);fluff(c,1420,980,3.6,8.,1,seed=1,btn=0,hide='c',mouth='chew',puff=1.);cookiebtn(c,1420-34*3.6,980-104*3.6,21*3.6,.05,7.,1.,.0);F.append(fr.arr())
    fr=Frame('#2F2028');c=fr.c;marble(c,960,560,372,10,lambda:fluff(c,966,690,.80,4.6,-1,seed=1,btn=0,sx=.84,sy=.93,mouth='flat',look=(.05,.2),earN=(-.85,1.,1.),earF=(.7,.95,.98)));F.append(fr.arr())
    fr=Frame('#A5653F');c=fr.c;[lintbit(c,200+190*(i%8),180+200*(i//8),(9,14,20,34)[i//8],i*1.1,3.4,i) for i in range(32)];F.append(fr.arr())
    sheet(F,sys.argv[1] if len(sys.argv)>1 else 'props_b.png',2,960)
