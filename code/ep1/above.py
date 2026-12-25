"""Episode 1, on the hill inside, from straight above: a pool of light, two small shapes, and what happens is told by their shadows."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from inside import *
GR,GRL,GRD,LT,LTE='#6A5268','#7A6177','#57414F','#C39A98','#E0B9A2'
def fuzz(P,cx,cy,rx,ry,n,seed,spikes,col,rot=0.,w=None):
    """a ball of lint from above: bumps, and a few hairs that stand off"""
    O=[]
    for i in range(n):
        a=rot+2*pi*i/n;d=2*pi/n;h=.05+.05*hs(i,seed);q=lambda A,r:(cx+rx*r*cos(A),cy+ry*r*sin(A));O+=[(*q(a,.97),0),q(a+d*.3,1+h*.8),q(a+d*.62,1+h)]
        if i in spikes: O+=[(*q(a+d*.98,1.26+.10*hs(i,seed,2)),0)]
    return P.shape(O,col,w)
class shade_:
    """whatever is drawn inside becomes a flat shadow that stands away from the light"""
    def __init__(s,c,x,y,k,skew,col,a): s.v=(c,x,y,k,skew,col,a)
    def __enter__(s):
        c,x,y,k,skew,col,a=s.v;c.save();p=skia.Paint(Alphaf=a);p.setColorFilter(skia.ColorFilters.Blend(skia.ColorSetARGB(255,*[int(col[i:i+2],16) for i in(1,3,5)]),skia.BlendMode.kSrcIn));c.saveLayer(None,p);c.translate(x,y);m=skia.Matrix();m.setAll(1,-skew,0,0,k,0,0,0,1);c.concat(m)
    def __exit__(s,*a): s.v[0].restore();s.v[0].restore()
def pool(c,k=1.):
    """the light that comes through the skin of the bag, with the shadow of a seam in it"""
    for o,col,a in((0,LTE,k),(26,LT,k)): S=topath(cr([(-760+o,330-o,1),(-560+o,-250+o*.5),(-430+o,-560+o),(-60,-650+o),(420-o,-590+o),(690-o,-300+o),(820-o,150),(640-o,470-o),(160,560-o),(-420+o,520-o)],True,9));c.drawPath(S,fillp(col,a))
    c.save();c.clipPath(S,doAntiAlias=True);[c.drawPath(topath(np.array([(x,-900),(x+46,-900),(x+226,900),(x+180,900)])),fillp(GRL,.55)) for x in(-470,250)];c.restore()
def above(t):
    """t: 0..60. The small shadow feels for its face, sinks, and is a heap. The big shadow lets its ears down"""
    z=KF(t,[(0,1.30),(62,1.10,'io')]);fr=Frame('#000000');c=fr.c;c.drawRect(skia.Rect(0,0,1920,1080),fillp(GR));c.save();c.translate(960,600);c.scale(z,z);c.rotate(-3+.02*t)
    # the ground, seen from above: drifts like ripples, and what is lost lies in it
    for i in range(9): X=[(-1500+i*20,-900+i*215+60*sin(i*1.7)),(-800,-960+i*215+40*sin(i*2.3)),(-100,-880+i*215+50*sin(i*.9)),(600,-950+i*215+40*sin(i*3.1)),(1500,-900+i*215)];S=cr(X,False,8);c.drawPath(topath(np.vstack([S,(S+np.array([10,54]))[::-1]])),fillp(GRL,.55))
    dim=KF(t,[(18,1.),(52,.62,'io')]);pool(c,dim)
    for i in range(54): x,y=-1150+2300*hs(i,1),-640+1280*hs(i,2);Pen(c,3.4).stroke(cr([(x,y),(x+18,y-10),(x+40,y-3)],False,4),3.4,False,(.4,.5),col='#4B2C3B',a=.45)
    f=KF(t,[(12,0.),(24,.32,'io'),(28,.30),(44,1.,'io')]);e_=KF(t,[(26,0.),(50,1.,'io')]);j=3*sin(t*.8)*(t<14);SHD='#3E1F33'
    for x,y,a,k in((-690,-330,.3,1.0),(610,330,-.5,.9)): coin(c,x,y,44*k,a,.96)
    with shade_(c,-560,300,1.9,.55,SHD,.62): die(c,0,-20,1.2,.1)
    c.save();c.translate(-560,300);c.rotate(18);P=Pen(c,5.);P.shape(cor([(-38,-38),(38,-38),(38,38),(-38,38)]),'#E9DFC8');[P.fill([(q+7*cos(a),r+7*sin(a)) for a in np.linspace(0,2*pi,9)[:-1]],INK) for q,r in((-19,-19),(19,19),(0,0))];c.restore()
    BX,BY,SX_,SY_=-190.,250.,190.,215.
    # what the light throws on the ground
    with shade_(c,BX,BY-8,2.05,.50,SHD,.70): fluff(c,0,0,1.05,LW,1,seed=1,**{**THIN,'thread':t*.09,'sx':.80},earN=(-.36-.62*e_,.3+.7*e_,1.),earF=(.24+.56*e_,.2+.8*e_,1.),hN=(-98,-36,'rest',.2),hF=(KF(t,[(0,150),(30,140),(50,118,'io')]),KF(t,[(0,-96),(30,-90),(50,-34,'io')]),'fist',-.2),eN=.8,eF=-.8)
    with shade_(c,SX_,SY_-6,2.05,.50,SHD,.70): mote(c,0,0,1.12,LW,-1,seed=2,button=False,rot=.02*sin(t*.3),sy=1-.52*f,sx=1+.42*f,heap=f,hN=(-6,-38+j) if t<16 else None,hF=(10,-38-j) if t<16 else None,tuft=(.35+1.45*f,.8+.9*f,1-.15*f),sway=1.6*f,fN=(-13-14*f,2*f),fF=(17+14*f,1+2*f))
    P=Pen(c,5.2)
    # him: ears, back, paws. From up here he is not large either
    d=.55*e_;P.shape([(BX+34,BY+62),(BX+66,BY+66),(BX+82,BY+82),(BX+60,BY+92),(BX+34,BY+84)],LI);P.shape([(BX+2,BY+74),(BX+32,BY+82),(BX+42,BY+100),(BX+16,BY+106),(BX-6,BY+94)],LI)
    H=KF(t,[(0,(158,-14)),(30,(150,-10)),(50,(116,34),'io')]);P.tube([(BX+62,BY+26),(BX+(62+H[0])/2,BY+(26+H[1])/2+16),(BX+H[0],BY+H[1])],(24,20,18),FU);P.tube([(BX-70,BY+20),(BX-104,BY+44),(BX-96,BY+74)],(24,20,18),FU)
    fuzz(P,BX,BY,98,88,11,3,(1,4,7,9),FU,.2)
    for sg,a in((-1,-2.45-d),(1,-.62+d)):
        q=lambda r,o:(BX+30*sg+cos(a)*r-sin(a)*o,BY-22+sin(a)*r+cos(a)*o);P.shape([q(0,-22),q(52,-34),q(118,-24),(*q(166,0),0),q(118,22),q(52,30),q(0,20)],FU);P.fill([q(28,-14),q(66,-20),q(112,-13),(*q(146,0),0),q(112,12),q(66,16),q(28,10)],FUD)
    [P.line([(BX+a_,BY+b_) for a_,b_ in L],4.,(.4,.5)) for L in([(-46,34),(-34,42),(-32,54)],[(18,40),(30,44),(34,54)],[(-14,-50),(-4,-46),(0,-36)])]
    button(P,BX+H[0]+26,BY+H[1]-4,25.,.5,None,w=4.6);P.shape([(BX+H[0]-6,BY+H[1]-14),(BX+H[0]+16,BY+H[1]-16),(BX+H[0]+22,BY+H[1]-2),(BX+H[0]+12,BY+H[1]+12),(BX+H[0]-8,BY+H[1]+10)],FU)
    # the little one: a tuft on a ball, then a flat patch
    r=1+.55*f;fuzz(P,SX_,SY_,37*r,33*r*(1+.05*f),9,5+int(f*3),(0,3,5,7),FU,.5+.2*f);ta=-1.3+1.7*f;tl=48-4*f;q=lambda u,o:(SX_-4+cos(ta)*u-sin(ta)*o,SY_-6+sin(ta)*u+cos(ta)*o);P.shape([q(0,-11),q(22,-14),(*q(tl,4),0),q(24,10),q(0,10)],FU);f<.5 and [P.line([(SX_+a_,SY_+b_),(SX_+a_+8,SY_+b_+6)],3.,(.4,.5)) for a_,b_ in((-18,8),(8,14))]
    for i,(e0,dx,dy) in enumerate(((20,44,30),(28,-42,34),(34,60,-6),(40,-8,56))):
        u=(t-e0)/18.
        if u>0: v=min(1,u);v=1-(1-v)**2;x,y=SX_+dx*(.6+.6*v),SY_+dy*(.6+.6*v);Pen(c,3.2).shape(R_([(-1.25,.1,0),(-.6,-.55),(0,-.35),(.45,-.8),(1.1,-.25),(1.5,-.4,0),(.95,.45),(.1,.62),(-.5,.35)],i+u*.3,x,y,8),FU)
    # dust in the light, between us and them
    for i in range(46):
        x=-1000+2000*hs(i,11)+16*sin(t*.05+i);y=-620+1240*hs(i,12)+10*cos(t*.04+i*2);r=2.4+4.6*hs(i,13)**2;c.drawPath(circle(x,y,r,r*.8),fillp('#F0D9CC',.62))
    c.restore();vigh(c,.8);return fr.arr()
SHOTS=[('above',62)]
