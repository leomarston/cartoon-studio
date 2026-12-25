"""Over the little one's shoulder, up at Fluff. By B for A's shot i8 (from t=98 to its end): shoulder(t), 34 frames.
For the first and only time we see him as it sees him: big, friendly, a little too thin. The open hand comes up, as if to clap. It lays its own into it, because it thinks it is a game. The hand goes past.
python3 shoulder.py -> shoulder.png"""
from inside import *
DK,DKL,DKE='#3E3056','#574672','#8C79AC'                          # the little one against the light: body, inside of the tuft, lit edge
def persp(c,k,cx,cy):
    """everything drawn after this leans away upwards: seen from far below. k = how much"""
    m=skia.Matrix();m.setAll(1,0,0,0,1,0,0,-k,1);a=skia.Matrix();a.setTranslate(cx,cy);b=skia.Matrix();b.setTranslate(-cx,-cy);c.concat(a);c.concat(m);c.concat(b)
def lit(c,X,w,d=(7,8),col=DKE):
    """a cut edge of light along the upper left of a dark shape"""
    p=topath(X);c.save();c.clipPath(p,doAntiAlias=True);q=skia.Op(p,shift(p,*d),skia.kDifference_PathOp);q and c.drawPath(q,fillp(col));c.restore()
def palm(P,x,y,a,s,fold=0.):
    """his open hand as it comes at us: three fingers and a thumb, spread, the pads of lint on them. a = direction of the fingers"""
    T=lambda L:R_([(q[0],q[1],*q[2:]) for q in L],a,x,y,s);f=fold
    O=[(-60,-34),(-20,-46),(6,-60),(2,-92),(14,-116+20*f),(34,-114+20*f),(42,-90),(40,-58,0),(78,-70+16*f),(116,-76+26*f),(134,-60+24*f),(122,-42+14*f),(76,-28,0),(120,-20+4*f),(158,-14),(168,4),(152,18),(114,12),(74,8,0),(110,26-6*f),(138,44-18*f),(136,64-24*f),(114,66-22*f),(72,46),(34,50),(-10,46),(-60,36)]
    P.shape(T(O),FU)
    for L in ([(58,-52),(50,-34),(30,-26)],[(66,-20),(48,-6),(48,14)],[(20,30),(40,24),(56,30)],[(-6,-30),(10,-10),(8,18)]): P.line(T(L),P.w*.8,(.35,.45))
    for q,r in(((112,-62+20*f),11),((148,2),12),((120,50-20*f),11),((22,-98+20*f),10)): P.fill(T([(q[0]+r*cos(t),q[1]+r*.8*sin(t)) for t in np.linspace(0,2*pi,9,endpoint=False)]),'#BBAED6')
    P.fill(T([(14,-26),(44,-24),(56,4),(40,32),(12,28),(0,0)]),'#BBAED6',.55)
HAND=[(1,(1230,1290,1.5,3.9)),(12,(934,742,1.95,4.62),'back'),(24,(922,734,2.02,4.56),'lin'),(29,(905,800,3.4,3.9),'in'),(33,(900,600,14.,3.3),'in')]
def shoulder(t):
    cam=KF(t,[(0,(1290,-1330,.66)),(34,(1300,-1300,.70),'lin')]);fr=Frame('#000000');c=fr.c;fr.world(cam);hall(c,cam,t,sin(t*.052),1.);snow(c,cam,t,30,seed=3,k=1.5);fr.end()
    # --- he, against the light, from far below
    shade_=skia.Paint(ColorFilter=skia.ColorFilters.Blend(C('#D9B9BE'),skia.BlendMode.kModulate));c.saveLayer(None,shade_)
    hx,hy,s,a=KF(t,HAND);near=KF(t,[(0,0.),(5,0.),(20,1.,'io')]);SHd=(1236,806);EL=(1150-34*near+10*max(0,min(2,s-2.05)),1142-6*near+40*max(0,min(2,s-2.05)))                    # one arm: shoulder, elbow, wrist, palm. It comes from the side it hangs on
    c.save();persp(c,.00046,1240,1150)
    S=4.75+.22*near;X,Y=1436-24*near,1112+10*near
    fluff(c,X,Y,S,7.4,seed=1+(t//6)%2,**{**THIN,'thread':t*.09},mouth='smile',m=.8,eye=(bl(t,2),)*2,look=KF(t,[(0,(-.35,.80)),(34,(-.48,.95),'lin')]),lean=-.05-.07*near,bend=-.04,earN=KF(t,[(0,(-.40,.75,1.)),(34,(-.58,.9,1.),'lin')]),earF=KF(t,[(0,(.52,.8,1.)),(34,(.70,1.0,1.),'lin')]),brow=(.05,.05),browa=(-.38,.38),hN=(-10,-70,'fist',.2),eN=.2,over='n',hF=(118,-30,'rest',0.),eF=-.7)
    c.restore()
    flakes(c,[(2,1500,420,1.6,26)],t,life=60)
    # --- his hand: an offer, low, open. It waits. Then it is all there is
    jr=1.3*sin(t*1.45)*(1 if t<24 else 0);P=Pen(c,min(13.,6.2+1.0*s),None,1);x2,y2=hx-cos(a)*58*s,hy-sin(a)*58*s;
    u1=.5*(SHd[0]+EL[0])+26;u2=.5*(SHd[1]+EL[1])+4;m1=EL[0]*.5+x2*.5-10;m2=EL[1]*.52+y2*.48+26;import fluff2;fluff2.band(P,[SHd,(u1,u2),(EL[0]+4,EL[1]-26),(EL[0]-34,EL[1]-6),(m1-6,m2+8),(x2,y2)],(84,88,92,96+4*s,88+8*s,66*s));palm(P,hx+jr,hy,a,s,fold=KF(t,[(22,0.),(33,1.,'io')]));c.restore()
    # --- the little one from behind, dark and close: ragged back, the tuft goes up, two short arms
    up=KF(t,[(1,0.),(9,1.,'back'),(24,1.),(29,.55,'io'),(34,.35)]);br=5*sin(t*.2);sh_=6*sin(t*1.46)*max(0.,(t-23)/10.);bx=500+sh_;r=random.Random(7)
    P=Pen(c,9.);P.k=t//3
    def limb(x0,x1,y1,a_):
        Q=[(x0,1010),((x0+x1)/2+(20 if x1>x0 else -20),(1010+y1)/2+24),(x1,y1)];P.tube(Q,(92,84,74),DK,ends=(False,False));T=lambda L:R_(L,a_,x1,y1,8.2);X_=P.shape(T([(-3,-4.6),(2,-6),(7,-11),(11,-8),(9,-3,0),(13,0),(11,6),(4,7),(-3,4.6)]),DK);lit(c,X_,9.)
    kk=KF(t,[(9,0.),(18,1.,'back'),(25,1.),(31,.35,'io')])
    if kk>.02: limb(270,232-34*kk,1010-250*kk,-1.85);limb(770,842+38*kk,1010-240*kk,-1.2)
    # tuft
    n=6;x_,y_=bx+30,830+br-26*up;an=-pi/2+.42-.62*up;bd=1.35-1.15*up;L_=[]
    for i in range(n+1): L_.append((x_,y_,an));x_+=cos(an)*(62+8*up);y_+=sin(an)*(62+8*up);an+=bd*(.3+1.5*i/n)/n*1.6
    wd=[44,72,84,76,58,34,14];Z=P.shape([(q[0]+sin(q[2])*v,q[1]-cos(q[2])*v) for q,v in zip(L_,wd)]+[(L_[-1][0]+cos(an)*52,L_[-1][1]+sin(an)*52,0)]+[(q[0]-sin(q[2])*v,q[1]+cos(q[2])*v) for q,v in list(zip(L_,wd))[::-1]],DK);lit(c,Z,9.,(10,9));P.line([(L_[1][0],L_[1][1]),(L_[3][0]+6,L_[3][1]),(L_[5][0],L_[5][1])],8.,(.2,.6),DKL)
    # back: bumps and torn ends, never quite even
    B=[(-40,1250,0),(-30,1130)]
    for i,(u,v) in enumerate(((86,1040),(150,960),(236,900),(330,862),(430,822),(540,806),(650,816),(752,846),(842,892),(918,956),(980,1040),(1016,1140))): B.append((u+bx-560,v+br-10*up*(1-abs(u-540)/600)));i in(1,4,7,9) and B.append((u+34+bx-560+r.uniform(0,16),v-52+br-r.uniform(0,18),0));i in(1,4,7,9) and B.append((u+52+bx-560,v+10+br,0))
    B+=[(1040,1260,0)];Z=P.shape(B,DK);lit(c,Z,9.,(5,13));[P.line([(u+bx-560,v+br),(u+30+bx-560,v+22+br),(u+34+bx-560,v+58+br)],8.,(.4,.5),DKL) for u,v in((250,980),(420,920),(610,900),(770,960),(520,1010))]
    d=max(0.,(t-29)/5.)                                              # the hand takes the light away
    if d>0: c.drawRect(skia.Rect(0,0,1920,1080),fillp('#1C070C',.55*d*d))
    vigh(c,.66);return fr.arr()
if __name__=='__main__': sheet([shoulder(t) for t in (0,7,13,19,25,29,31,33)],sys.argv[1] if len(sys.argv)>1 else 'shoulder.png',2,900)
