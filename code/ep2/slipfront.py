"""Episode 2. His slippers from the front, the same worn pair as from the side (human.slipper) and from behind (closeups.heel_). By B. Same call as shoes.toe, so it can simply stand in for it:  from slipfront import toe"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from shoes import *
import human as HU
def toe(c,x,y,s,up=0.,dark=0.):
    """a slipper that comes straight at us. y = where the sole stands, s = 1: 440 wide"""
    w=max(5.,8.*min(1.2,s))/s;D=lambda h:mix(h,'#241A24',dark) if dark else h;c.drawPath(topath(ellp(x+20*s,y+6*s,250*s*(1-.2*min(1,up/160.)),26*s,30)),fillp('#3A1D14',.5))
    c.save();c.translate(x,y-up*s);c.scale(s,s);P=Pen(c,w,None,3);FE,FEC,FED,WO,SK,SKF,PY,PYS=HU.FE,HU.FEC,HU.FED,HU.WO,HU.SK,HU.SKF,HU.PY,HU.PYS;far=1.+.05*0
    # ankle, and the leg goes up out of the picture; the hem hangs in folds, one side lower
    P.tube([(0,-180),(-4,-330),(-8,-520)],(168,140,166),D(SK),None,(False,False));[P.line([(sg*30,-250),(sg*20,-330),(sg*30,-400)],w*.7,(.4,.4),D(SKF)) for sg in(-1,1)]
    y0=-392.;L=[(-206,y0+10),(-226,y0-160),(-208,y0-420),(-226,y0-1100,0),(240,y0-1100,0),(222,y0-420),(238,y0-170),(210,y0+22),(100,y0+40),(0,y0+34),(-100,y0+38)];X=P.pts(L);p=topath(X);c.drawPath(p,fillp(D(PY)));c.save();c.clipPath(p,doAntiAlias=True)
    for i in range(7): u=-198+i*62;P.fill([(u,y0+60),(u-10,y0-160),(u+4,y0-420),(u-6,y0-1120),(u+20,y0-1120),(u+30,y0-420),(u+16,y0-160),(u+26,y0+60)],D(PYS))
    q=skia.Op(p,shift(p,-46,-10),skia.kDifference_PathOp);q and c.drawPath(q,fillp('#2F2B3E',.32));c.restore();P.stroke(X,None,True);P.line([(-208,y0-24),(-90,y0-2),(0,y0+2),(100,y0+4),(214,y0-14)],w*.6,(0,0));[P.line(q,w*.8,(.15,.6)) for q in([(-226,y0-150),(-140,y0-120),(-60,y0-136)],[(228,y0-220),(160,y0-184),(100,y0-196)],[(-70,y0-70),(10,y0-52),(90,y0-74)])]
    # wool, tired
    O=[]
    for i in range(9): u=-176+i*352/8.;y_=-204-34*(1-(u/176.)**2);O+=[(u-20,y_-26,0),(u-10,y_-46-9*hs(i,4)),(u+12,y_-46-9*hs(i,5))]
    O+=[(196,-196,0)]
    for i in range(9): u=176-i*352/8.;y_=-196-26*(1-(u/176.)**2);O+=[(u+18,y_+2,0),(u+9,y_+20+8*hs(i,6)),(u-9,y_+20+8*hs(i,7))]
    P.shape([(-216,-18,0),(-232,-92),(-206,-166),(-120,-214),(0,-228),(120,-214),(206,-166),(232,-92),(216,-18,0)],D(FED));P.shape(O,D(WO));[P.line([(u-9,-228),(u+1,-217),(u+11,-225)],w*.6,(.3,.4),D('#6E6870')) for u in(-120,-30,64,136)]
    # the toe: check, going round it, the shade underneath left, a worn edge of light
    U=[(-216,-20,0),(-232,-88),(-200,-156),(-116,-196),(0,-208),(116,-196),(200,-156),(232,-88),(216,-20,0)];X=P.pts(U);p=topath(X);c.drawPath(p,fillp(D(FE)));c.save();c.clipPath(p,doAntiAlias=True)
    for q in(-196,-104,-16,72,160): P.fill([(q*1.05-10,0),(q-16,-110),(q*.8-8,-230),(q*.8+28,-230),(q+24,-110),(q*1.05+34,0)],D(FEC),.86)
    for yy in(-146,-78): P.fill([(-260,yy+26),(0,yy-8),(260,yy+26),(260,yy+56),(0,yy+22),(-260,yy+56)],D('#4E2A2C'),.62)
    q=skia.Op(p,shift(p,-30,-24),skia.kDifference_PathOp);q and c.drawPath(q,fillp('#241420',.36));q=skia.Op(p,shift(p,8,10),skia.kDifference_PathOp);q and c.drawPath(q,fillp('#B98A6A',.28));c.restore();P.stroke(X,None,True)
    P.shape([(40,-132,0),(124,-140,0),(134,-66,0),(48,-56,0)],D('#6E6A72'),w*.8)
    for u,v,e in((56,-134,.2),(88,-138,.2),(114,-140,.2),(130,-112,1.7),(134,-86,1.7),(112,-64,.2),(74,-60,.2),(44,-84,1.7),(41,-112,1.7)): P.stroke(np.array([(u-11*sin(e),v-11*cos(e)),(u+11*sin(e),v+11*cos(e))],float),w*.62,False,(0.,0.),D('#CFA04C'))
    P.shape([(-234,-26,0),(-120,-34),(0,-37),(120,-34),(234,-26,0),(228,12),(120,22),(0,25),(-120,22),(-228,12)],D('#4A3A38'));P.line([(-206,0),(0,8),(206,0)],w*.6,(.4,.4),D('#6A5552'));c.restore()
