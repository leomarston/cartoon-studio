"""Episode 2, "The Cord". Scene B, three knocks. Acted, not cycled. python3 knock.py k1:0-104 ... -> /tmp/acts_k1.jpg"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
import cord as CD
from cord import *
import acts as AC,chase as CH
from acts import step,seqp,smr,speed
from stage import Cam,plane,floorp,wallp,stand,blot,room as room3
from places import SIL,outline,thing
from fluff2 import hand,arm,ear
from vrumm2 import ell,VB,HEADS,MO as MAW,EN,ENL,END,CR as TOOTH,RU,GU
from looks_a import moteback
def puffy(c,x,y,r,u,i=0,col='#EADBC8',sh='#C4A890',w=5.): puff(c,x,y,r,u,i,w,col=col,sh=sh)
def hits(c,x,y,r0,r1,A,w=12,col='#FFF1D0'): [dash(c,x+r0*cos(a),y+r0*sin(a),x+r1*cos(a),y+r1*sin(a),w,col,.95) for a in A]
def lamp(c,x,y,r,o,look=(0,0),low=0.,w=8.,pup=1.,dark=False):
    """a lamp in the dark: only as much of it as is open. o 0..1, low = the lower lid comes up, he's pleased"""
    P=Pen(c,w);P.stroke(cr(ell(x,y,r*1.10,r*1.10,n=16),True),w*1.4,True,col='#2B2533')
    if o<=.02: return
    X=P.pts(ell(x,y,r,r,n=18));p=topath(X);c.save();c.clipPath(p,doAntiAlias=True);t=y-r+2*r*(1-o);b=y+r-2*r*low
    q=topath(np.array([(x-r*1.2,t+r*.10),(x,t-r*.10),(x+r*1.2,t+r*.10),(x+r*1.2,b+r*.10),(x,b-r*.42),(x-r*1.2,b+r*.10)]) if low else np.array([(x-r*1.2,t+r*.10),(x,t-r*.06),(x+r*1.2,t+r*.10),(x+r*1.2,y+r*1.2),(x-r*1.2,y+r*1.2)]));c.clipPath(q,doAntiAlias=True);c.drawPath(p,fillp('#F2C73E'));c.drawPath(topath(ellp(x-r*.35,y-r*.35,r*.35,r*.35,14)),fillp('#FFE58A',.8))
    if pup: c.drawPath(topath(ellp(x+look[0]*r*.5,y+look[1]*r*.5,r*.24*pup,r*.36*pup,16)),fillp(INK))
    c.restore();c.save();c.clipPath(p,doAntiAlias=True);Pen(c,w).stroke(cr([(x-r*1.2,t+r*.10),(x,t-r*.08),(x+r*1.2,t+r*.10)],False),w,False);low and Pen(c,w).stroke(cr([(x-r*1.2,b+r*.10),(x,b-r*.42),(x+r*1.2,b+r*.10)],False),w,False);c.restore();P.stroke(X,None,True)
# ---------------------------------------------------------------- 1: in the closet
HX,HY,HS_=270.,720.,1.95                                          # where his hinge is, in the dark
SLX,SLW=1196.,96.
def hd(q): return HX+q[0]*HS_,HY+q[1]*HS_
def grin(c,u,wd=1.):
    """only the teeth, as far as they have come: from the front round to the corner, u 0..1"""
    if u<=0: return
    T=cr([(338,-34),(316,8),(232,34),(112,10),(12,-22),(-46,-84)],False,8);B=cr([(352,-8),(332,50),(235,82),(108,56),(0,12),(-54,-80)],False,8);n=max(3,int(len(T)*u));T,B=T[:n],B[:n];k=min(1.,(1-u)*0+1.)
    Q=np.array([hd(q) for q in np.vstack([T,B[::-1]])]);p=topath(Q);c.drawPath(p,fillp('#1A0E16'));c.save();c.clipPath(p,doAntiAlias=True);m=13
    for i in range(m):
        a=int(i*(len(cr([(0,0),(1,1)],False,8))*0+45)/m*1.);b=min(n-1,a+4)
        if a>=n-1: break
        t0,t1,b0,b1=T[a],T[b],B[a],B[b];mid=((T[a]+T[b])/2+(B[a]+B[b])/2)/2
        up=np.array([hd(t0),hd(t1),hd(t1*.35+b1*.65),hd((b0+b1)/2*.86+(t0+t1)/2*.14),hd(t0*.35+b0*.65)]);X=topath(cr([tuple(q) for q in up],True,6));c.drawPath(X,fillp('#EBDDBE'));Pen(c,5.).stroke(cr([tuple(q) for q in up],True,6),4.,True,col='#1A0E16')
    c.restore();Pen(c,6.).stroke(np.array([hd(q) for q in T]),5.,False,col='#120A14');Pen(c,6.).stroke(np.array([hd(q) for q in B]),9.,False,col='#120A14')
    if u>.96: x,y=hd((-52,-84));Pen(c,8.).line([(x-26,y+16),(x-6,y-16),(x+24,y-26)],9.,(.3,.3),'#5D9C93')
def k1(v):
    """v 0..112. In the closet. A crack of light. Knock, knock, knock. He looks at them for a long time. And shuts again"""
    KN=(8,13,18,66,69,72);kn=[v-a for a in KN if 0<=v-a<4];j=(7,-5,3,0)[kn[0]] if kn else 0
    fr=Frame('#2A2030');c=fr.c;P=Pen(c,8.);c.save();c.translate(0,j*.4)
    for i in range(8): c.drawRect(skia.Rect(i*270-40,-10,i*270+96,1090),fillp('#30253A'))
    # what hangs and stands in there: a coat, an umbrella, a bucket
    P.shape([(1500,-20,0),(1560,60),(1470,300),(1440,760),(1520,800),(1640,790),(1760,810),(1880,790,0),(1940,-20,0)],'#4A3A50');P.line([(1640,100),(1620,420),(1630,780)],7.,(.2,.3));P.shape([(1500,300),(1420,560),(1430,700),(1500,690),(1540,480)],'#44354A')
    P.shape([(560,-20,0),(590,-20,0),(600,240,0),(560,240,0)],'#5A4636');P.shape([(520,240,0),(640,240,0),(668,330),(600,344),(500,336)],'#6A5440')
    c.drawRect(skia.Rect(-10,880,1930,1090),fillp('#3A2A34'));c.drawRect(skia.Rect(-10,876,1930,886),fillp('#120A14'));[c.drawPath(topath(np.array([(a,884),(a+6,884),(b+10,1090),(b,1090)])),fillp('#20161F')) for a,b in((300,120),(640,560),(980,1000),(1330,1440),(1700,1900))]
    up=step(v,[(0,0.),(98,-10.),(100,6.),(102,0.)]);c.save();c.translate(HX,HY+up);c.scale(HS_,HS_);HEADS['34'](Pen(c,8./HS_,None,1),{**VB,'lid':(1.,1.),'lida':(0,0),'jaw':0.,'lamp':0.},0,0,0.);c.restore()
    # the dark, and what the crack lets in: a stripe on the floor, a stripe on his nose
    D=skia.Path();D.addRect(skia.Rect(-10,-10,1930,1090));w=SLW+j;L=topath(np.array([(SLX,-10),(SLX+w,-10),(SLX+w,884),(SLX+w+60,1090),(620,1090),(SLX,884)],float));N=topath(np.array([(772,530),(812,520),(880,640),(886,780),(812,838),(792,680)],float));L=skia.Op(L,N,skia.PathOp.kUnion_PathOp);c.drawPath(skia.Op(D,L,skia.PathOp.kDifference_PathOp),fillp('#0B0710',.84))
    c.drawPath(topath(np.array([(SLX,884),(SLX+w,884),(SLX+w+60,1090),(620,1090)],float)),fillp('#E0A45E',.72));c.drawPath(N,fillp('#FFE2A8',.20))
    # outside it's day
    c.save();c.clipRect(skia.Rect(SLX,-10,SLX+w,884));c.drawRect(skia.Rect(SLX,-10,SLX+w,700),fillp('#8FA0B0'));c.drawRect(skia.Rect(SLX,-10,SLX+w,420),fillp('#E9CB8C'));c.drawRect(skia.Rect(SLX,690,SLX+w,730),fillp('#5C6E80'));c.drawRect(skia.Rect(SLX,730,SLX+w,890),fillp('#D99A55'));c.restore()
    Pen(c,8.).stroke(np.array([(SLX,-10),(SLX,884)],float),9.,False);Pen(c,8.).stroke(np.array([(SLX+w,-10),(SLX+w,884)],float),9.,False);c.drawRect(skia.Rect(SLX-16,-10,SLX-5,884),fillp('#9A6A48',.8))
    # who's there: an ear, another ear, a button
    if 24<=v<62:
        c.save();c.clipRect(skia.Rect(SLX-500,-10,SLX+w-4,884));Q=Pen(c,8./2.6,None,2)
        def earin(x,y,a,b,L,s=2.6): c.save();c.translate(x,y);c.scale(s,s);ear(Q,0,0,a,b,L);c.restore()
        e1=step(v,[(24,60.),(26,-26.),(28,-10.),(56,30.),(58,90.)]);e2=step(v,[(24,190.),(30,60.),(32,-22.),(34,-6.),(56,40.),(58,120.)]);bt=step(v,[(24,190.),(36,60.),(38,-20.),(40,-6.),(54,70.),(56,190.)])
        earin(SLX+w+150+e1,250,-1.32,-.35 if v<44 else .15,1.05);earin(SLX+w+150+e2,520,-1.42,.45,1.0)
        c.restore();c.save();c.clipRect(skia.Rect(SLX+4,-10,SLX+w-4,884))
        x,y=SLX+58+bt,800.;Pen(c,8.,None,2).shape(ell(x+60,y+10,130,110,n=16),FU);B=Pen(c,7.);B.shape(ell(x,y,52,56,n=18),'#C9A24A');B.stroke(cr(ell(x,y,38,41,n=16),True),5.,True,col='#8E6528');[c.drawPath(topath(ellp(x+d-8,y,7,(12 if v not in(46,47) else 2),12)),fillp(INK)) for d in(-4,20)]
        c.restore()
    if kn and v<76:
        [puffy(c,SLX+40*sin(i*2.)+30,120+30*i+16*kn[0],10,kn[0]/5.,i) for i in range(4)];[dash(c,SLX+w+q*20+30,300+q*120,SLX+w+70+q*26,286+q*120,8,'#FFE2B0',.0) for q in range(3)]
    # one lamp
    o=step(v,[(0,0.),(42,.20),(44,.42),(46,.34),(60,.16),(62,0.),(104,.30),(106,1.),(108,.93)]);o2=step(v,[(0,0.),(104,.30),(106,1.),(108,.93)]);lw=.16 if v>=104 else 0.
    lk=(.75,.35) if v<52 else (.8,.75)
    lamp(c,*hd((85,-216)),108,o,lk if v<100 else (.55,.1),lw,8.,.9);lamp(c,*hd((193,-208)),78,o2,(.55,.1),lw,7.,.9)
    grin(c,step(v,[(0,0.),(84,.10),(87,.24),(90,.42),(93,.62),(96,.84),(98,1.)]))
    c.restore();vignette(c,WARM,.7);return fr.arr()
# ---------------------------------------------------------------- 2: outside, from the floor
import night as NI,set2 as S2
def shutc(gap):
    def f(b,z):
        """the same door, nearly shut: only a crack"""
        b.area(cor([(-30,-1500),(640,-1500),(640,0),(-30,0)]),'#6B4433');b.area(cor([(20,-1500),(590,-1500),(590,0),(20,0)]),'#120D16');a=20+gap
        b.area(cor([(a,-1500),(596,-1500),(596,0),(a,0)]),'#8A5B41');w=596-a;b.area([(a+40,-1500,0),(a+w-40,-1500,0),(a+w-40,-760,0),(a+40,-760,0)],'#7A4E38');b.area([(a+40,-690,0),(a+w-40,-690,0),(a+w-40,-60,0),(a+40,-60,0)],'#7A4E38');b.area([(a+22+13*cos(t),-640+15*sin(t)) for t in np.linspace(0,2*pi,10,endpoint=False)],'#D8A648')
    return f
for g_ in(44,60): S2.KINDS['shut%d'%g_]=(shutc(g_),(-50,-1510,880,70))
def hall3(cam,kind='closet'): fr=Frame(WARM.deep);c=fr.c;room3(c,cam,WARM,x0=-3000.,left=None,z0=-9000.,rug=False,things=(('lamp',160,-260,1.1),(kind,-1150,-240,1.25)));return fr,c
def k2(v):
    """v 0..52. The largest entrance there ever was. First nothing"""
    from looks import mf_
    cam=Cam((-300,150,-2300),(-1050,560,-300),1150,0);O=16;u=v-O;q=(10,-8,6,-4)[(u//2)%4] if 0<=u<30 else 0
    fr,c=hall3(cam,('shut44' if v not in(12,13) else 'shut60') if v<O else 'closet')
    if u>=0:
        X,Z,s,hop=step(u,[(0,(-820.,-420.,1.0,60.)),(2,(-850.,-700.,1.30,90.)),(4,(-880.,-980.,1.52,0.)),(6,(-880.,-980.,1.46,0.))]);op=step(u,[(0,.5),(2,.8),(4,1.12),(6,1.)]);op=op if u<6 else (1.,.93,1.05,.96)[(u//2)%4]
        blot(c,cam,X,Z-60,330*s,150*s,a=.6);c.save();c.translate(q*.6,0)
        with stand(c,cam,X,Z,Y=hop,k=.25,s=s): c.scale(*((.92,1.10) if u<4 else (1.06,.95) if u<6 else (1.,1.)));mf_(c,u,op=op,lid=0.,look=(0.,.55),sw=(-1.,1.)[(u//2)%2],pup=.55,sl=60.)
        c.restore()
        for i in range(7):                                       # dust to both sides, from under the door
            w_=u/11.;sg=(-1,1)[i%2]
            if w_<1: x,y=cam.p(X+sg*(240+90*(i//2)+26*u),40+60*(i%3),Z-60);puffy(c,x,y,(70+16*(i%3)),w_,i)
        if 4<=u<32: [dash(c,900+q+470*cos(a),470+400*sin(a),900+q+(600+80*((u//2+i)%3))*cos(a),470+(500+60*((u//2+i)%3))*sin(a),13,'#FFF1D0',.9) for i,a in enumerate(np.linspace(-pi*.98,.0,9))]
    # the two of them, from behind
    back=step(u,[(0,0),(2,-20),(4,-60),(8,-90),(14,-115),(20,-140),(26,-160)]) if u>=0 else 0;tr=(5,-5)[(u//2)%2] if u>=2 else 0;st=-.35 if v<8 else -.1
    for who,x,z in(('f',-560,-1500),('m',-770,-1560)):
        z+=back;blot(c,cam,x,z-10,(110,48)[who=='m'],(40,18)[who=='m'],a=.5)
        with stand(c,cam,x,z,k=.45):
            if who=='f': c.save();c.translate(tr,0);fearback(c,1.18,u,st,v);c.restore()
            else: moteback(c,tr,0,1.45,4.4,**(dict(tuft=(-.25,.4,1.1) if v<10 else (-.45,.3,1.15),hN=(-30,-22),hF=(32,-22),lean=0. if v<10 else -.12) if u<0 else dict(tuft=(.0,1.8 if (u//2)%2 else 1.4,1.2),hN=(-48,-10),hF=(50,-10),sy=.90,sx=1.10)))
    fr.end();vignette(c,WARM,.6);return fr.arr()
def fearback(c,s,u,st,v):
    if u<2: CH.fback(c,0,0,s,4.6,0,cook=False,capp=True,still=st if u<0 else 1.2,arms=lambda sg:((sg*92,-30),sg*.3,'rest') if u<0 else ((sg*120,-150),sg*.4,'open'))
    else: CH.fback(c,0,0,s,4.6,0,cook=False,capp=True,still=1.9 if (u//2)%2 else 1.55,arms=lambda sg:((sg*(132+6*((u//2)%2)),-46),-sg*.4,'open'))
def gusts(c,u,n=9,sd=0):
    for i in range(n): a=hs(i,31+sd);x=-300+((u*170*(.8+.5*a)+i*331)%2500);y=150+760*hs(i,33+sd);L=190+190*a;Pen(c,5.).stroke(cr([(x,y),(x+L*.5,y-10*sin(i)),(x+L,y+4)],False),7.,False,(.0,.9),col='#FFF1D8')
def spikes(c,x,y,s,w,n=9,L=92,sg=1,j=0,col=FU,r=(98,96),y0=-110):
    """what is left of a hairdo when somebody has shouted at it: everything points backwards"""
    P=Pen(c,w,None,3)
    for i in sorted(range(n),key=lambda i:-abs(i-(n-1)/2.)):
        a=-1.25+2.35*i/(n-1);bx,by=r[0]*cos(a)*sg,r[1]*sin(a)+y0;l=L*(.75+.35*hs(i,7+j));h=17
        i_=.52;hx=bx*i_;hy=y0+(by-y0)*i_
        P.shape([(x+hx*s,y+(hy-h)*s,0),(x+(bx+l*.55*sg)*s,y+(by-h*.7-4)*s),(x+(bx+l*sg)*s,y+(by-3+7*(hs(i,3+j)-.5))*s,0),(x+(bx+l*.5*sg)*s,y+(by+h*.8)*s),(x+hx*s,y+(hy+h)*s,0)],col)
def k3(v):
    """v 0..86. How it looks from the other side. Then quiet. Then: bravo"""
    if v<30: return __import__('game').k3a(v)                 # B, from where nobody stands
    if v>=30: v=int(np.interp(v,[30,50,70],[30,62,86]))//2*2                                       # what they have to say to each other they say quickly
    cam=(1350,628,1.42);fr=Frame('#000000');fr.world(cam);c=fr.c;HD.back(c,cam);w=lwz(cam);W_=v<30;q=(v//2)%2;tr=(4,-4)[q] if W_ else 0;X,Y=1290.,G_;M=1570.
    sl=step(v,[(0,0),(4,10),(10,24),(18,36),(26,46)]);X+=sl
    if W_: gusts(c,v,7,0)
    for a in range(3 if W_ else 0): z=((v*3+a*9)%18)/18.;puffy(c,X+130+260*z,Y-10-30*z,30+30*z,z,a)
    if v<70: spikes(c,X+tr,Y,1.2,w,10,(112 if q else 98) if W_ else 104,1,q if W_ else 0)
    far=dict(earN=((-1.35,.35,1.12),(-1.62,-.25,1.12))[q],earF=((-1.28,.45,1.05),(-1.52,-.15,1.05))[q])
    if W_: b=dict(turn=.8,look=(.2,0.),eye=(.06,.06),mouth='wobble' if q else 'grit',m=1.2,puff=.9 if q else .3,lean=.20 if v>=4 else .34,sx=.95,sy=1.03,hN=(-120,-60,'open',.2) if 0 else (-168,-104,'fist',.1),hF=(70,-24,'rest',0.),fN=(-70,-2,-.25),fF=(40,-6,-.45),cap=(-8,-5,-.26),**far)
    else:
        b=dict(turn=.8,look=(.15,0.),eye=(.06,.06),mouth='flat',hN=(-96,-40,'open',.1),hF=(100,-36,'rest',0.),earN=(-1.50,.02,1.12),earF=(-1.38,-.05,1.05),cap=(-8,-5,-.26),stance=1.)
        CL=lambda k:dict(hN=((66,-46,'flat',-.4),(-4,-42,'open',-.2))[k],hF=((80,-50,'flat',.6),(146,-62,'open',.2))[k],eN=.7,eF=-.7,over='F')
        b.update(step(v,[(30,dict(sy=.96)),(38,dict(eye=(1.,.06))),(40,dict(eye=(1.2,1.2),pup=.6)),(46,dict(eye=(1.1,1.1),turn=-.35,look=(-.75,.45),pup=.8)),(56,dict(eye=(1.1,1.1),turn=-.35,look=(-.75,.45),mouth='smile',pup=.9)),(60,dict(eye=(.06,.06),turn=-.2,look=(-.5,.4),mouth='smile',sy=.93,sx=1.05)),(62,dict(eye=(1.1,1.1),turn=.8,look=(.75,-.1),mouth='smile',sy=1.05,sx=.97))]))
        if v>=64: k=((v-64)//3)%2;b.update(dict(eye=(.06,.06) if ((v-64)//6)%3==2 else (1.1,1.1),turn=.8,look=(.75,-.1),mouth='laugh',m=.6,**CL(k)));b['earN'],b['earF']=(((-1.2,.1,1.1),(-1.0,.1,1.05)) if v<67 else ((-.45,.4,1.),(.55,.45,1.)) if v>=70 else ((-.8,.0,1.15),(-.2,.0,1.1)))
    # it hangs on to one finger like a flag
    if W_:
        P=Pen(c,w);hx,hy=X+168*1.2+tr,Y-104*1.2;mx=hx+96;my=hy+(10 if q else -8);c.save();c.translate(mx,my);c.rotate(82+(7 if q else -7));spikes(c,0,0,1.24,w,6,46,0 or 1,q,FU,(40,34),-44) if 0 else None;mo(c,0,46,1.30,1,w,sh=False,tuft=(0.,.25*(1 if q else -1),1.3),eye=(.05,.05),hN=(-16,-94),hF=(18,-94),fN=(-12,10),fF=(14,12),sy=1.10,sx=.93);c.restore()
    shadow(c,X+6,Y+2,130*1.2,15,'#1A1017',.4);fl(c,X+tr,Y,1.2,-1,w,sh=False,**{**b,'fN':b.get('fN',(-26,0,0.)),'fF':b.get('fF',(44,-3,0.))})
    if not W_:
        d=v-30;y=step(d,[(0,Y-70),(2,Y)]);m=step(d,[(0,dict(sy=1.2,sx=.85,tuft=(1.3,.1,1.3),eye=(.05,.05))),(2,dict(sy=.62,sx=1.3,tuft=(1.4,.1,1.2),eye=(.05,.05))),(4,dict(tuft=(1.45,.05,1.35),eye=(.05,.05))),(12,dict(tuft=(1.45,.05,1.35),eye=(1.2,1.2),look=(-.9,-.1))),(18,dict(tuft=(1.45,.05,1.35),eye=(1.1,1.1),look=(-.6,-.8))),(28,dict(tuft=(1.45,.05,1.35),eye=(.05,.05),sy=.92)),(30,dict(tuft=(1.45,.05,1.35),eye=(1.1,1.1),look=(-.6,-.8)))])
        if v<72: spikes(c,M,y,1.24,w,6,46,1,0,FU,(34,34),-42)
        if v>=66: k=((v-66)//3)%2;m=dict(tuft=((.9,.1,1.2) if v<72 else (-.1,.5,1.1)),eye=(.05,.05) if k else (1.1,1.1),look=(-.9,-.2),hN=((-8,-40),(-34,-52))[k],hF=((10,-40),(38,-52))[k],up=8*k)
        mo(c,M,y,1.35,-1,w,**m)
        if 2<=d<9: [puffy(c,M+g*(60+9*d),Y-6,22,(d-2)/7.,i) for i,g in enumerate((-1,1))]
        if v>=64 and ((v-64)//3)%2==0: hits(c,X-52*1.2-20,Y-122,30,58,(-2.4,-1.6,-.8),7)
    if W_: gusts(c,v,5,9)
    return dayend(fr,cam,v)
# ---------------------------------------------------------------- 4: nobody may know that he likes this
CLP=lambda k:dict(hN=((66,-46,'flat',-.4),(-4,-42,'open',-.2))[k],hF=((80,-50,'flat',.6),(146,-62,'open',.2))[k],eN=.7,eF=-.7,over='F')
def tail4(): return [(-430,-440),(-620,-250),(-760,-40),(-1100,-20),(-1700,-30)]
def k4(v):
    """v 0..78. They clap. He looks the other way. He lays his nose on the floor. If it must be. Is anybody coming?"""
    if v>=42: return __import__('game').k4b(v)                 # B, from where nobody stands
    cam=(1120,640,1.12);w=lwz(cam);fr,c=room(cam)
    b=step(v,[(0,dict(hx=175,hy=-250,hr=-.10,jaw=.22,look=(.75,.35),lid=(.05,.05),lida=(.1,.1))),(12,dict(hx=182,hy=-258,hr=-.12,jaw=.08,look=(.75,.40),lid=(0.,0.),pup=.6)),(18,dict(hx=150,hy=-262,hr=-.30,jaw=.02,look=(-.7,-.55),lid=(.28,.28),lida=(-.25,-.25))),(20,dict(hx=140,hy=-268,hr=-.36,jaw=.02,look=(-.85,-.6),lid=(.34,.34),lida=(-.3,-.3))),
        (30,dict(hx=140,hy=-268,hr=-.36,jaw=.02,look=(.7,.5),lid=(.40,.40),lida=(-.3,-.3))),(35,dict(hx=140,hy=-268,hr=-.36,jaw=.02,look=(-.85,-.6),lid=(.34,.34),lida=(-.3,-.3))),(42,dict(hx=150,hy=-300,hr=-.42,jaw=.10,look=(-.6,-.7),lid=(.7,.7),bag=1.2)),(46,dict(hx=232,hy=-170,hr=.26,jaw=.0,look=(.3,.4),lid=(.8,.8))),(48,dict(hx=258,hy=-112,hr=.40,jaw=.0,look=(.3,.5),lid=(1.,1.),sy=.96)),(50,dict(hx=248,hy=-134,hr=.33,jaw=.02,look=(.3,.5),lid=(1.,1.))),(52,dict(hx=252,hy=-126,hr=.36,jaw=.0,look=(.3,.5),lid=(1.,1.))),
        (62,dict(hx=252,hy=-126,hr=.36,jaw=.0,look=(-.5,-.9),lid=(1.,.35))),(64,dict(hx=252,hy=-126,hr=.36,jaw=.0,look=(-.5,-.9),lid=(1.,.08)))])
    RN=v>=54
    def two():
        if not RN:
            k=(v//3)%2;st=v>=48;W4=20<=v<34;j=step(v,[(0,0),(48,16),(50,30),(52,0)])
            fl(c,1560,G_,1.12,-1,w,up=j,**({**dict(turn=.8,look=(.75,-.15),mouth='laugh',m=.6,eye=(.06,.06) if (v//6)%3==2 else (1.1,1.1),earN=(-.45,.4,1.),earF=(.55,.45,1.)),**(CLP(k) if not W4 else dict(mouth='smile',look=(.75,-.35),eye=(1.15,1.15) if v not in(26,27) else (.05,.05),hN=(40,-52,'fist',-.3),hF=(66,-52,'fist',.3),eN=.6,eF=-.6,over='F',earN=(-.2,.1,1.05),earF=(.3,.1,1.05)))} if not st else dict(turn=.8,look=(.8,.2),mouth='smile',eye=(1.15,1.15),earN=(-.2,.0,1.1),earF=(.2,.0,1.1),hN=(-110,-110,'open',.2),hF=(120,-110,'open',-.2))))
            mo(c,1755,G_+2,1.30,-1,w,up=(8*k if not st and not W4 else j*1.3),**(dict(eye=(1.15,1.15),look=(-.8,-.5),tuft=(-.35,.4,1.15),lean=-.10,hN=(-10,-28),hF=(12,-28)) if W4 else dict(eye=(.05,.05) if k else (1.1,1.1),look=(-.9,-.2),hN=((-8,-40),(-34,-52))[k],hF=((10,-40),(38,-52))[k]) if not st else dict(eye=(1.2,1.2),look=(-.9,.2),tuft=(-.1,.1,1.25),hN=(-36,-60),hF=(38,-60))))
        else:                                                    # and off, round the back of him
            n=(v-54)//2
            for who,x0,sp in(('m',1690.,74.),('f',1560.,66.)):
                x=x0-sp*(v-54);y=G_-26-3.*(v-54)
                if x<700: continue
                [puffy(c,x+90+70*i,y-6,24+8*i,min(.95,.15+.25*i),i+v) for i in range(3)]
                if who=='f': fl(c,x,y,1.0,-1,w,turn=1.2,mouth='laugh',m=.7,look=(.8,0.),eye=(1.1,1.1),lean=.22,**dict(hN=(-120,-120,'open',.2),hF=(130,-120,'open',-.2),earN=(-1.2,.3,1.1),earF=(-.9,.3,1.05),fN=((-90,-40,.9),(30,-6,-.2))[n%2],fF=((90,-10,-.3),(-20,-34,.6))[n%2]))
                else: mo(c,x,y,1.2,-1,w,up=(10,0)[n%2],lean=.2,eye=(1.1,1.1),look=(-.9,0.),tuft=(1.1,.3,1.2),hN=(-40,-60),hF=(40,-60),fN=((-20,0),(10,-6))[n%2],fF=((22,-6),(-8,0))[n%2])
    RN and two()
    croc(c,640,t=v,tail=tail4(),**{'pole':-.05,'bag':.7,**b})
    if 48<=v<58: [puffy(c,1010+g*(70+15*(v-48)),G_+4-6*i,(34+8*i),(v-48)/10.,i) for g in(-1,1) for i in range(2)]
    RN or two()
    return rend(fr,cam)
# ---------------------------------------------------------------- 5: up there
def ramp(c,j=0):
    """his nose, as somebody sees it who stands on his forehead"""
    P=Pen(c,9.,None,2);LIP=[(676,590,0),(700,556),(820,530),(960,522),(1100,530),(1220,556),(1244,590,0)]
    P.shape([(646,606,0),(640,566),(690,520),(820,494),(960,486),(1100,494),(1230,520),(1280,566),(1274,606,0),(960,560)],'#2B2533')   # the rubber beyond the edge
    X=P.shape([(-160,1180,0),(120,960),(400,770),(600,640)]+LIP+[(1320,640),(1520,770),(1800,960),(2080,1180,0)],EN)
    P.clip(X,lambda:(P.fill([(1300,1200,0),(1240,860),(1130,640),(1090,520,0),(1300,500,0),(2200,1200,0)],END),P.fill([(520,1200,0),(700,880),(800,680),(850,540,0),(890,540,0),(860,700),(790,900),(690,1200,0)],ENL)))
    P.stroke(X,None,True);[P.line(L,8.,(.2,.4)) for L in([(500,900),(560,820),(640,770)],[(420,900),(480,800),(570,740)],[(1420,900),(1370,820),(1300,770)])]
    for x,y,r in((90,1000,250),(1800,1030,205)): P.shape(ell(x,y,r,r,n=18),'#3A3444');P.shape(ell(x+(18 if x<900 else -14),y-20,r*.86,r*.86,n=18),'#4A4456');P.line([(x-r*.5,y-r*.55),(x-r*.1,y-r*.72),(x+r*.3,y-r*.66)],9.,(.3,.3),'#7A7488')
def k5(v):
    """v 0..80. A ski jump. He looks down. He looks at us. Something small is already past him"""
    cam3=Cam((-250,560,-1500),(900,60,-1420),980,0);fr=Frame(WARM.deep);c=fr.c;room3(c,cam3,WARM,x0=-1500.,left=None,z0=-9000.,rug=True);ramp(c)
    def slid(T,L,f):
        """place and size on the way down, one drawing every other frame"""
        q=step(v-T,L) if v>=T else None;q and f(*q)
    # the small one: like nothing at all
    m=[(0,(1290.,1230.,3.7,.0)),(2,(1190.,960.,2.7,0.)),(4,(1110.,780.,2.0,0.)),(6,(1070.,680.,1.45,0.)),(8,(1040.,606.,1.05,0.)),(10,(1024.,556.,.80,0.)),(12,(1016.,470.,.66,-.3)),(14,(1012.,452.,.54,.3)),(16,(1010.,480.,.42,.0)),(18,(1010.,540.,.32,0.)),(20,None)]
    def small(x,y,s,r): c.save();c.translate(x,y);c.rotate(math.degrees(r));moteback(c,0,0,s,max(3.,7.*s/2.),tuft=(.0,-.2 if (v//2)%2 else .3,1.25),hN=(-46,-64),hF=(48,-64),fN=(-24,4),fF=(26,4),sy=.95,sx=1.06);c.restore()
    P=Pen(c,8.)
    if v>=42 and v<62: [dash(c,1120+30*i,900-60*i,1080+24*i,790-50*i,10,'#FFF1D0',.8) for i in range(3) if 44<=v<50]
    big=lambda **k:None
    if v<20:                                                     # from behind: he looks down
        st=step(v,[(0,-.2),(8,-.45),(14,.9)]);c.save();c.translate(920,1010);CH.fback(c,0,0,2.1,8.,0,cook=False,capp=True,still=st,arms=lambda sg:((sg*96,-34),sg*.3,'rest') if v<14 else ((sg*88,-60),sg*.5,'fist'));c.restore()
    elif v<46:                                                   # he looks at us. He swallows
        b=step(v,[(20,dict(sy=.96,mouth='flat',look=(0.,-.1),eye=(1.2,1.2),pup=.7,earN=(-.9,.8,1.),earF=(.9,.8,1.))),(22,dict(mouth='flat',look=(0.,-.1),eye=(1.2,1.2),pup=.7,earN=(-1.0,.9,1.),earF=(1.0,.9,1.))),(30,dict(mouth='gulp',m=1.6,look=(0.,-.1),eye=(1.25,1.25),pup=.6,sy=.92,sx=1.05,earN=(-1.2,1.0,1.),earF=(1.2,1.0,1.))),(34,dict(mouth='flat',look=(0.,-.1),eye=(1.2,1.2),pup=.7,sy=1.05,sx=.97,earN=(-1.0,.9,1.),earF=(1.0,.9,1.))),(42,dict(mouth='flat',look=(.9,.6),eye=(1.25,1.25),pup=.6,turn=.6,earN=(-.6,.2,1.1),earF=(.6,.2,1.1)))])
        fl(c,920,1010,2.1,1,8.,**{**dict(turn=0.,stance=0.,hN=(-104,-34,'rest',.2),hF=(104,-34,'rest',-.2)),**b})
    slid(40,m,small)
    if 46<=v<58:                                                 # oh. And there goes the other foot
        q=(v//2)%2;c.save();c.translate(930+(8 if q else -8),1000);c.rotate((-7,8)[q] if v>=50 else 0);CH.fback(c,0,0,2.1,8.,0,cook=False,capp=True,still=(.9,-.4)[q],arms=(lambda sg:((sg*(150 if (sg>0)==bool(q) else 120),(-230 if (sg>0)==bool(q) else -90)),sg*.4,'open')) if v>=50 else (lambda sg:((sg*100,-40),sg*.3,'open')));c.restore()
    if v>=58:
        L=[(0,(940.,960.,1.9,0.)),(2,(950.,840.,1.5,0.)),(4,(960.,740.,1.15,0.)),(6,(966.,660.,.86,0.)),(8,(970.,600.,.66,0.)),(10,(972.,480.,.55,-.4)),(12,(974.,452.,.46,.5)),(14,(975.,486.,.36,1.4)),(16,(975.,556.,.27,2.2)),(18,None)]
        def large(x,y,s,r): c.save();c.translate(x,y);c.rotate(math.degrees(r));CH.fback(c,0,0,s,max(3.,4.4*s),0,cook=False,capp=True,still=(.2,-.5)[(v//2)%2],arms=lambda sg:((sg*110,-250),sg*.4,'open'),leg=(0.4,2.2)[(v//2)%2]);c.restore()
        slid(58,L,large);58<=v<66 and [dash(c,940+g*(190-16*(v-58)),1000-40*(v-58),940+g*(160-14*(v-58)),880-36*(v-58),10,'#FFF1D0',.8) for g in(-1,1)]
    fr.end();vignette(c,WARM,.55);return fr.arr()
# ---------------------------------------------------------------- 6: and from below
def k6(v):
    """v 0..44. We lie on the floor. Over the edge comes one who wants to. And one who never decided"""
    cam=Cam((900,40,-1650),(1500,1000,-700),760,0);fr=Frame(WARM.deep);c=fr.c;room3(c,cam,WARM,x0=-1500.,left=None,z0=-9000.,rug=False)
    c.drawPath(topath(np.array([(0,0),(1920,0),(1920,-10),(0,-10)])),fillp('#C9B48E'))
    P=Pen(c,10.,None,2)                                          # his chin and what stands in it, from below
    X=P.shape([(-260,-200,0),(420,-200,0),(640,60),(700,330),(640,560),(430,720),(120,800),(-260,800,0)],'#2B2533');P.fill([(-260,-160,0),(330,-160,0),(520,80),(566,320),(520,500),(360,630),(90,690),(-260,690,0)],'#3B3444',1.,X)
    for i,(x,y,a) in enumerate(((676,250,-.05),(664,410,.28),(590,560,.72),(460,672,1.08),(290,744,1.32))): c.save();c.translate(x,y);c.rotate(math.degrees(a));P.shape([(-12,-44,0),(96,0),(-12,44,0)],'#EBDDBE');c.restore()
    P.line([(120,700),(300,640),(430,520)],8.,(.3,.3),'#5A5266')
    def under(x,y,s,r,w,sc=False):
        """him from below: two soles first"""
        c.save();c.translate(x,y);c.rotate(math.degrees(r));q=(v//2)%2
        fl(c,0,150*s,s,1,w,sh=False,turn=.0,nod=.5,stance=0.,mouth='scream' if sc else 'laugh',m=1.,eye=(1.25,1.25),pup=.5,look=(0.,.3),earN=((-.9,-.5,1.1),(-1.2,-.2,1.1))[q],earF=((.9,.5,1.1),(1.2,.2,1.1))[q],hN=((-150,-190,'open',-.4),(-170,-130,'open',-.2))[q],hF=((160,-130,'open',.2),(140,-190,'open',.4))[q],fN=(-52,-6 if q else -26,.0),fF=(56,-26 if q else -6,.0))
        for sg in(-1,1): Q=Pen(c,w,None,4);fx,fy=sg*62*s,(126+(14 if (sg>0)==bool(q) else -10))*s;Q.shape(ell(fx,fy,44*s,62*s,n=14),LI);Q.fill(ell(fx,fy+14*s,20*s,22*s,n=12),PK);[Q.fill(ell(fx+(k-1)*19*s,fy-30*s,8*s,9*s,n=10),PK) for k in range(3)]
        c.restore()
    m=step(v,[(0,None),(2,(640.,60.,.9,-.3)),(4,(800.,120.,1.5,-.15)),(6,(980.,200.,2.2,.0)),(8,(1130.,280.,2.9,.10)),(12,(1190.,300.,3.2,.16)),(14,(1320.,360.,4.0,.3)),(16,(1560.,520.,5.4,.5)),(18,(2000.,900.,7.,.8)),(20,None)])
    if m:
        x,y,s,r=m;c.save();c.translate(x,y);c.rotate(math.degrees(r));mo(c,0,60*s,s*1.25,1,max(4.,2.6*s),sh=False,eye=(.05,.05),tuft=(.0,(.2,-.2)[(v//2)%2],1.3),hN=(-46,-78),hF=(48,-78),fN=(-34,-12),fF=(38,-12));c.restore()
    f=step(v,[(0,None),(16,(600.,20.,.62,-.7)),(18,(700.,110.,.9,-.3)),(20,(830.,200.,1.3,.1)),(22,(940.,290.,1.8,.4)),(28,(960.,310.,1.95,.5)),(30,(990.,360.,2.4,.35)),(32,(1000.,440.,3.2,.2)),(34,(980.,560.,4.6,.1)),(36,(960.,700.,7.0,.0)),(38,(960.,900.,10.5,0.))])
    if f: x,y,s,r=f;under(x,y,s,r,min(12.,4.+2.2*s),True)
    if 22<=v<28: [dash(c,940+math.cos(a)*430,240+math.sin(a)*330,940+math.cos(a)*520,240+math.sin(a)*400,10,'#FFF1D0',.8) for a in(-2.7,-2.2,-.9,-.4,.1)]
    fr.end();vignette(c,WARM,.5);return fr.arr()
# ---------------------------------------------------------------- 7: hop. hop, hop. and gone
def k7(v):
    """v 0..96. One hop for the small one. Two for him. The third is higher than the picture. Nobody there. The lamps go up after them. And come down again"""
    if v>=52: return __import__('game').k7b(v)                 # B, from where nobody stands
    cam=(1090,430,.80);w=lwz(cam)*1.1;fr,c=room(cam);NX_,NY_=1190.,770.
    # the nose: down and wait, tip up, over it, back
    dn=dict(hx=250,hy=-150,hr=.24,jaw=0.);sq=dict(hx=256,hy=-112,hr=.36,jaw=0.,sy=.95,sx=1.03);up=dict(hx=190,hy=-300,hr=-.48,jaw=.10);ov=dict(hx=205,hy=-270,hr=-.30,jaw=.04)
    b=step(v,[(0,dict(dn,look=(.6,-.6),lid=(.1,.1))),(4,dict(sq,look=(.6,-.2),lid=(.3,.3))),(6,dict(up,look=(.4,-.9),lid=(0.,0.))),(8,dict(ov,look=(.4,-1.),lid=(0.,0.))),(14,dict(dn,look=(.5,-.8),lid=(.0,.0))),(20,dict(sq,hy=-100,hr=.42,look=(.6,-.2),lid=(.3,.3))),(24,dict(up,hy=-318,look=(.4,-.9),lid=(0.,0.))),(26,dict(ov,look=(.4,-1.),lid=(0.,0.))),(34,dict(dn,look=(.5,-.8),lid=(.0,.0))),
        (42,dict(sq,hy=-84,hr=.50,sy=.88,sx=1.08,look=(.6,.0),lid=(.6,.6))),(48,dict(up,hx=175,hy=-352,hr=-.72,sy=1.10,sx=.94,look=(.3,-1.),lid=(0.,0.))),(50,dict(ov,hr=-.42,look=(.3,-1.),lid=(0.,0.))),(60,dict(ov,hr=-.46,look=(.2,-1.),lid=(.0,.0))),(72,dict(ov,hr=-.46,look=(.2,-1.),lid=(1.,1.))),(74,dict(ov,hr=-.46,look=(.2,-1.),lid=(.0,.0))),(80,dict(ov,hr=-.34,look=(.35,-1.),lid=(.0,.0))),(84,dict(hx=200,hy=-250,hr=-.20,jaw=.30,look=(.5,-.95),lid=(.0,.0))),(86,dict(hx=200,hy=-240,hr=-.20,jaw=1.05,look=(.5,-.95),lid=(.0,.0)))])
    croc(c,770,t=v,tail=tail4(),bag=.8,pole=-.1,**b)
    q=(v//2)%2;fly=lambda up_:dict(turn=.2,mouth='laugh',m=.9,eye=(1.15,1.15),pup=.8,look=(.0,-.2 if up_ else .4),earN=((-.5,-.6,1.1) if not up_ else (-1.9,-.5,1.05)),earF=((.5,.6,1.1) if not up_ else (1.9,.5,1.05)),hN=((-150,-190,'open',-.4) if not up_ else (-140,-60,'open',.2)),hF=((150,-190,'open',.4) if not up_ else (140,-60,'open',-.2)),fN=(-46,0,.2),fF=(48,-3,-.2),sy=1.12 if up_ else 1.04,sx=.92 if up_ else .98)
    F_=[(0,(1250.,420.,.5,0)),(2,(1230.,600.,.2,0)),(4,(1215.,775.,0.,2)),(6,(1225.,560.,-.1,1)),(8,(1250.,380.,-.1,1)),(10,(1262.,280.,.0,1)),(12,(1266.,250.,.1,3)),(14,(1266.,256.,.1,3)),(16,(1258.,330.,.15,0)),(18,(1246.,520.,.2,0)),(20,(1225.,800.,0.,2)),(24,(1235.,480.,-.1,1)),(26,(1255.,250.,-.1,1)),(28,(1268.,110.,.0,1)),(30,(1274.,50.,.2,3)),(34,(1274.,60.,.3,3)),(36,(1266.,170.,.5,0)),(38,(1255.,360.,.4,0)),(40,(1240.,600.,.2,0)),(42,(1215.,835.,0.,2)),(48,(1230.,420.,0.,1)),(50,(1240.,-60.,0.,1)),(52,None)]
    M_=[(0,(1400.,300.,0)),(2,(1370.,480.,0)),(4,(1340.,690.,2)),(6,(1345.,470.,1)),(8,(1352.,260.,1)),(10,(1356.,140.,1)),(12,(1358.,90.,3)),(18,(1356.,150.,0)),(20,(1350.,330.,0)),(22,(1346.,560.,0)),(24,(1342.,440.,1)),(26,(1350.,180.,1)),(28,(1356.,20.,1)),(30,(1360.,-60.,3)),(36,(1358.,60.,0)),(38,(1354.,300.,0)),(40,(1348.,520.,0)),(42,(1330.,745.,2)),(48,(1340.,300.,1)),(50,(1345.,-200.,1)),(52,None)]
    f=step(v,F_);m=None if not f else (f[0]+(6,-6)[q],f[1]-(420,322,178,392)[f[3]]*1.0-(26 if f[3]==0 and v%4<2 else 0),f[3])
    if m:
        x,y,k=m;kw=dict(eye=(.05,.05),tuft=(.0,.1,1.3),hN=(-44,-70),hF=(46,-70));kw.update((dict(sy=1.05),dict(sy=1.2,sx=.88,hN=(-40,-10),hF=(42,-10),tuft=(1.6,.6,1.1)),dict(sy=.6,sx=1.35,tuft=(1.0,1.0,1.)),dict(sy=1.,tuft=(-.2,-.3,1.35)))[k]);mo(c,x,y,1.35,1,w,sh=False,**kw)
    if f:
        x,y,r,k=f;kw=fly(k==1)
        if k==2: kw=dict(kw,sy=.58,sx=1.30,mouth='smile',eye=(.05,.05),hN=(-140,-20,'open',.2),hF=(150,-20,'open',-.2),earN=(-1.5,.6,1.),earF=(1.5,.6,1.))
        if k==3: kw=dict(kw,earN=(-.35,-.5,1.12),earF=(.35,.5,1.12))
        fl(c,x,y,1.12,1,w,sh=False,rot=r,**kw)
        if k==1: [dash(c,x+g,y+40,x+g,y+150+30*(i%2),9,'#FFF1D0',.8) for i,g in enumerate((-90,0,90))]
        if k==2: hits(c,x,y+6,170,230,(2.7,3.0,.15,.45),9)
    if 50<=v<56: [dash(c,1230+g,-60+20*i,1230+g,420-60*i,12,'#FFF1D0',.8-.1*(v-50)) for i,g in enumerate((-80,0,90))]
    if 42<=v<48: [puffy(c,780+g*(80+14*(v-42)),G_-4,30,(v-42)/8.,i) for i,g in enumerate((-1,1))]
    return rend(fr,cam)
# ---------------------------------------------------------------- 8: from up there
def k8(v):
    """v 0..52. He holds his mouth open. One lands on his head and sits. The other one lands next to it, in his own shape"""
    from angles import fluff_top
    fr=Frame('#9A6440');c=fr.c;P=Pen(c,5.)
    for i in range(13): x=-60+i*170;c.drawRect(skia.Rect(x,-10,x+170,1090),fillp(('#9A6440','#935E3B','#A06A44')[i%3]));c.drawRect(skia.Rect(x-3,-10,x+3,1090),fillp('#6B4028'));[c.drawRect(skia.Rect(x,(y*430+i*173)%1290-60,x+170,(y*430+i*173)%1290-55),fillp('#6B4028')) for y in range(3)]
    c.drawPath(topath(np.array([(420,-20),(1180,-20),(1560,1100),(800,1100)])),fillp('#DDA45C',.55))
    sh=(6,-6,3,-2)[(v-18)//2] if 18<=v<26 else 0;c.save();c.translate(0,sh);hx,hy=720.,600.
    cord_=cr([(-60,300),(120,380),(200,520),(330,600)],False);Pen(c,5.).stroke(cord_,18.,False);Pen(c,5.).stroke(cord_,9.,False,col='#4B4757')
    op=step(v,[(0,1.),(18,.2),(20,0.)])                           # the mouth, as a landing place
    Q=Pen(c,7.,None,1)
    if op>.05: Q.shape([(hx+190,hy-200),(hx+300,hy-220),(hx+470*(.7+.3*op),hy-120),(hx+500*(.7+.3*op),hy),(hx+470*(.7+.3*op),hy+120),(hx+300,hy+220),(hx+190,hy+200)],'#2B2533');Q.shape([(hx+190,hy-160),(hx+300,hy-176),(hx+430*(.7+.3*op),hy-96),(hx+450*(.7+.3*op),hy),(hx+430*(.7+.3*op),hy+96),(hx+300,hy+176),(hx+190,hy+160)],'#5A1726');Q.shape([(hx+200,hy-80),(hx+340,hy-92),(hx+410,hy),(hx+340,hy+92),(hx+200,hy+80)],'#B23A48')
    CD.hoodtop(c,hx,hy,1.,7.)
    # what falls, small and smaller
    A=step(v,[(0,(1400.,430.,3.0,.2)),(2,(1384.,446.,2.5,.4)),(4,(1368.,464.,2.0,.6)),(6,(1354.,484.,1.65,.8)),(8,(1342.,504.,1.36,1.0)),(10,(1330.,524.,1.14,1.2)),(12,(1320.,544.,.98,1.35)),(14,(1312.,562.,.88,1.45)),(16,(1306.,580.,.84,1.5)),(18,(1304.,590.,.92,1.57))]);B=step(v,[(0,(560.,250.,3.4)),(2,(590.,290.,2.8)),(4,(620.,340.,2.2)),(6,(648.,400.,1.8)),(8,(676.,460.,1.45)),(10,(700.,520.,1.2)),(12,(716.,560.,1.05)),(14,(724.,590.,.95)),(16,(726.,600.,.92))])
    x,y,s,r=A
    if v<18: c.drawPath(topath(ellp(x+90*s-60,y+150*s-60,80*s,70*s,20)),fillp('#3A1D14',.22+.1*(3-s)));fluff_top(c,x,y,8.,rot=r,s=s,sw=(.35,-.35)[(v//2)%2])
    else:                                                        # flat. a ring of dust, the shape of him
        d=v-18;k=min(1.,.6+d*.12)
        if d<16: [puffy(c,x+(150+13*d)*cos(a)*(1.35 if abs(sin(a))>.75 and i%2==0 else 1.),y+(140+13*d)*sin(a)*(1.35 if abs(sin(a))>.75 and i%2==0 else 1.),30+2*d,d/17.,i) for i,a in enumerate(np.linspace(0,2*pi,18,endpoint=False))]
        c.save();c.translate(x,y);c.scale(*((1.25,1.25) if d<2 else (1.12,1.12) if d<4 else (1.18,1.18)));fluff_top(c,0,0,8.,rx=112.,ry=104.,rot=1.57,s=.9,earsd=.4 if d>=2 else 0.,sw=0. if d<22 else .25);c.restore()
    x,y,s=B
    if v<16 or v>=16:
        z=1. if v<16 else step(v,[(16,1.35),(18,.92),(20,1.)]);k=s*z;Q=Pen(c,6.)
        v>=16 or c.drawPath(topath(ellp(x+60*s-40,y+100*s-50,44*s,40*s,18)),fillp('#3A1D14',.25))
        [Q.shape(ell(x+g*44*k,y+(26 if v<16 else 34)*k,13*k,11*k,n=10),FU) for g in(-1,1)];[Q.shape(ell(x+g*18*k,y+52*k,14*k,16*k,n=10),LI) for g in(-1,1)]
        from above import fuzz
        fuzz(Q,x,y,46*k,42*k,10,3,(2,5,8),FU,.2);a=-1.2 if v<30 else -.5;Q.shape([(x-10*k,y-8*k),(x+30*k*cos(a)-8*k,y+30*k*sin(a)-6*k),(x+74*k*cos(a),y+74*k*sin(a),0),(x+34*k*cos(a)+10*k,y+34*k*sin(a)+8*k),(x+8*k,y+8*k)],FU)
        v<16 or v>=22 or hits(c,x,y,70,110,np.linspace(0,2*pi,8,endpoint=False),8)
    c.restore();vignette(c,WARM,.5);return fr.arr()
# ---------------------------------------------------------------- 9: again. again, again
def k9(v):
    """v 0..26. A flat thing on the floor. It puts up its arms"""
    cam=(1420,760,1.9);w=lwz(cam);fr,c=room(cam);X=1390.
    b=step(v,[(0,dict(sy=.20,sx=1.75,eye=(.05,.05),mouth='flat',hN=(-150,-6,'open',.1),hF=(160,-6,'open',-.1),earN=(-1.5,.2,1.),earF=(1.5,.2,1.))),(6,dict(sy=.20,sx=1.75,eye=(1.1,.05),mouth='flat',hN=(-150,-6,'open',.1),hF=(160,-6,'open',-.1),earN=(-1.5,.2,1.),earF=(1.5,.2,1.))),(10,dict(sy=1.30,sx=.80,eye=(1.2,1.2),mouth='laugh',m=.8,up=60,hN=(-96,-250,'open',-.2),hF=(110,-250,'open',.2),earN=(-.1,.0,1.2),earF=(.1,.0,1.2))),(12,dict(sy=1.12,sx=.92,eye=(1.2,1.2),mouth='laugh',m=1.,up=70,hN=(-120,-240,'open',-.3),hF=(130,-240,'open',.3),earN=(-.5,-.4,1.12),earF=(.5,.4,1.12))),(16,dict(sy=.86,sx=1.10,eye=(.05,.05),mouth='laugh',m=.9,hN=(-120,-200,'open',-.3),hF=(130,-200,'open',.3),earN=(-.9,.6,1.),earF=(.9,.6,1.))),(18,dict(sy=1.02,eye=(1.15,1.15),mouth='laugh',m=.9,hN=(-120,-230,'fist',-.2),hF=(130,-230,'fist',.2),earN=(-.5,.3,1.05),earF=(.5,.3,1.05)))])
    fl(c,X,G_,1.2,1,w,**{**dict(turn=.3,look=(-.3,-.4)),**b});v<4 and [puffy(c,X+g*(230+20*v),G_-10,26,v/6.,i) for i,g in enumerate((-1,1))]
    v>=18 and mo(c,X+230,G_,1.35,-1,w,eye=(.05,.05),up=(0,22,30,14)[(v-18)//2],hN=(-40,-70),hF=(42,-70),tuft=(0.,.1,1.3));return rend(fr,cam,.6)
def k10(v):
    """v 0..24. From down there again. This time it's the small one who fills the picture"""
    cam=Cam((900,40,-1650),(1500,1000,-700),760,0);fr=Frame(WARM.deep);c=fr.c;room3(c,cam,WARM,x0=-1500.,left=None,z0=-9000.,rug=False);q=(v//2)%2
    P=Pen(c,10.,None,2);X=P.shape([(-260,-200,0),(420,-200,0),(640,60),(700,330),(640,560),(430,720),(120,800),(-260,800,0)],'#2B2533');P.fill([(-260,-160,0),(330,-160,0),(520,80),(566,320),(520,500),(360,630),(90,690),(-260,690,0)],'#3B3444',1.,X)
    for i,(x,y,a) in enumerate(((676,250,-.05),(664,410,.28),(590,560,.72),(460,672,1.08),(290,744,1.32))): c.save();c.translate(x,y);c.rotate(math.degrees(a));P.shape([(-12,-44,0),(96,0),(-12,44,0)],'#EBDDBE');c.restore()
    # he, on his way to somewhere else, on his back in the air
    f=step(v,[(0,(1500.,-40.,.9,2.2)),(2,(1560.,120.,.95,2.6)),(4,(1610.,320.,1.0,3.0)),(6,(1650.,540.,1.05,3.3)),(8,(1680.,800.,1.1,3.6)),(10,(1700.,1100.,1.1,3.8)),(12,None)])
    if f: x,y,s,r=f;c.save();c.translate(x,y);c.rotate(math.degrees(r));fl(c,0,130*s,s,1,5.5,sh=False,turn=.2,mouth='laugh',m=1.,eye=(1.2,1.2),pup=.6,look=(0.,0.),hN=((-150,-190,'open',-.4),(-170,-130,'open',-.2))[q],hF=((160,-130,'open',.2),(140,-190,'open',.4))[q],earN=(-1.2,-.3,1.1),earF=(1.2,.3,1.1),fN=(-60,0,.2),fF=(62,-3,-.2));c.restore()
    m=step(v,[(0,(1000.,40.,1.4,-.4)),(2,(1010.,120.,2.0,-.2)),(4,(1010.,220.,2.9,0.)),(6,(1000.,340.,4.2,.1)),(8,(980.,480.,6.6,.05)),(10,(965.,640.,11.,0.)),(12,(960.,830.,19.,0.))])
    if v<14: x,y,s,r=m;c.save();c.translate(x,y);c.rotate(math.degrees(r));mo(c,0,60*s,s*1.25,1,min(16.,max(4.,2.6*s)),sh=False,eye=(.05,.05),tuft=(.0,(.2,-.2)[q],1.3),hN=(-46,-78),hF=(48,-78),fN=(-34,-12),fF=(38,-12));c.restore()
    else:                                                        # a button on the lens. It stays there for a moment, and then it slides down
        dy=step(v,[(14,0.),(16,0.),(18,60.),(20,210.),(22,480.)]);sq=step(v,[(14,1.16),(16,.97),(18,1.)]);c.drawColor(C(FU));Q=Pen(c,15.,None,2);[Q.line(L,12.,(.3,.4),'#7A689F') for L in([(160,200),(210,240),(220,310)],[(1700,240),(1740,290),(1744,360)],[(240,860),(300,880),(330,930)],[(1640,840),(1690,860),(1720,910)])]
        X0,Y0=960.,540.+dy;c.save();c.translate(X0,Y0);c.scale(sq,2.-sq);Q.shape(ell(0,0,470,470,n=28),'#C9A24A');c.drawPath(topath(ellp(0,0,470,470,40)),fillp('#E9C878',.0));Q.stroke(cr(ell(0,0,350,350,n=26),True),14.,True,col='#8E6528');Q.stroke(cr(ell(-6,-10,352,352,n=26),True),6.,True,col='#E9C878')
        for sg in(-1,1): Q.line([(sg*120-64,24),(sg*120,-26),(sg*120+64,24)],22.,(.2,.2))
        [Q.shape([(sg*560-70,-40+40*q),(sg*560-60,-150),(sg*560+20,-190),(sg*560+90,-130),(sg*560+80,-20)],FU) for sg in(-1,1)];c.restore()
        if v<18: [dash(c,960+cos(a)*560,540+sin(a)*520,960+cos(a)*760,540+sin(a)*700,16,'#FFF1D0',.9) for a in(-2.6,-2.1,-1.0,-.5,.5,2.6)]
    fr.end();vignette(c,WARM,.5);return fr.arr()
def k10_side(v):
    """v 0..22. On his back"""
    cam=(1300,700,1.25);w=lwz(cam);fr,c=room(cam);croc(c,560,t=v,tail=tail4(),hx=210,hy=-235,hr=-.16,jaw=.45,look=(.8,.1) if v>=4 else (.7,-.8),lid=(.0,.0),bag=.8);X=1520.
    r=step(v,[(0,-.5),(2,-1.1),(4,-1.50),(6,-1.62),(8,-1.55)]);y=step(v,[(0,330.),(2,620.),(4,G_-92),(6,G_-150),(8,G_-116)]);X=step(v,[(0,1560.),(2,1610.),(4,1650.)]);b=dict(turn=.2,mouth='laugh',m=.9,eye=(1.1,1.1) if v<4 else (.05,.05),look=(0.,0.),hN=(-140,-150,'open',-.3),hF=(150,-150,'open',.3),fN=(-60,4,-.4),fF=(66,2,.4))
    if v>=4: b.update(earN=(-1.3,.6,1.),earF=(1.3,.6,1.),sy=.84 if v<6 else 1.04 if v<8 else 1.,sx=1.14 if v<6 else 1.);shadow(c,X-120,G_+4,190,18,'#1A1017',.45)
    fl(c,X,y,1.15,1,w,sh=False,rot=r,**b);4<=v<14 and [puffy(c,X-120+g*(230+16*(v-4)),G_-8,34,(v-4)/11.,i) for i,g in enumerate((-1,1))]
    m=step(v,[(0,(1560.,60.)),(2,(1550.,300.)),(4,(1540.,560.)),(6,(1524.,G_-238)),(8,(1524.,G_-226))]);mo(c,m[0],m[1],1.3,-1,w,sh=False,sy=.7 if 6<=v<8 else 1.,sx=1.25 if 6<=v<8 else 1.,eye=(.05,.05),hN=(-44,-66),hF=(46,-66),tuft=(0.,.1,1.3));return rend(fr,cam)
def k11(v):
    """v 0..16. On his head"""
    cam=(1300,700,1.25);w=lwz(cam);fr,c=room(cam);croc(c,560,t=v,tail=tail4(),hx=210,hy=-235,hr=-.16,jaw=.45,look=(.8,.1),lid=(.0,.0),bag=.8);X=1560.;y=step(v,[(0,300.),(2,G_-262),(4,G_-290),(6,G_-272)]);tw=step(v,[(0,1.),(6,.4),(8,-.4),(10,-1.),(12,0.)])
    c.save();c.translate(X,y);c.scale(1.,-1.);fl(c,0,0,1.15,1 if tw>=0 else -1,w,sh=False,turn=abs(tw),mouth='smile',eye=(1.15,1.15),pup=.7,look=(.2,0.),sy=.86 if 2<=v<4 else 1.,sx=1.1 if 2<=v<4 else 1.,hN=(-150,-120,'open',0.),hF=(150,-120,'open',0.),earN=(-1.55,.3,1.),earF=(1.55,.3,1.),fN=(-70,-6,-.5),fF=(74,-4,.5));c.restore()
    shadow(c,X,G_+4,130,14,'#1A1017',.4);2<=v<10 and hits(c,X,G_-6,130,190,(-.25,.05,pi+.25,pi-.05),9);v>=4 and mo(c,X,y+30-60,1.3,1,w,sh=False,eye=(.05,.05),hN=(-44,-66),hF=(46,-66),tuft=(0.,.1,1.3));return rend(fr,cam)
def k12(v):
    """v 0..22. In the plant"""
    cam=(2160,600,1.12);w=lwz(cam);fr,c=room(cam);PX=2306.;u=v-2
    if u<0:
        fl(c,PX+60,150.,1.15,1,w,sh=False,rot=2.9,mouth='scream',m=1.,eye=(1.25,1.25),pup=.6,look=(0.,.5),hN=(-150,-150,'open',-.3),hF=(150,-150,'open',.3));mo(c,PX+120,240.,1.3,-1,w,sh=False,eye=(.05,.05),hN=(-44,-66),hF=(46,-66))
    else:
        for i in range(9): a=-2.8+i*.31+.25*(hs(i,61)-.5);r=60+(20+30*hs(i,62))*u;x,y=PX-20+r*cos(a)*1.1,420+r*sin(a)+2.4*u*u*.6;c.save();c.translate(x,y);c.rotate(math.degrees(a)+u*24*(1 if i%2 else -1));Pen(c,w).shape([(-52,0,0),(-10,-14),(56,0,0),(-10,14)],'#5E8C4A');c.restore()
        k=step(u,[(0,40.),(2,-26.),(4,8.),(6,0.)]);Q=Pen(c,w)
        def ears(): c.save();c.translate(PX-30,470+k);c.scale(1.15,1.15);R_=Pen(c,w/1.15);ear(R_,-26,0,-.35+.2*(u<2),.35,1.05);ear(R_,30,0,.40,.4,1.);c.restore()
        ears();HU.__dict__.get('dummy');u>=8 and mo(c,PX+70,468,1.2,-1,w,sh=False,up=step(u,[(8,0.),(10,30.),(12,14.)]),eye=(1.1,1.1),look=(-.6,-.4),tuft=(.2,.4,1.15))
        # the rim of the pot in front of them
        Q.shape([(PX-140,470,0),(PX+140,470,0),(PX+136,520,0),(PX-136,520,0)],'#C4634A')
        if u<8: [puffy(c,PX+g*(150+14*u),500-20*(i//2)*1.,30,u/9.,i,'#8A6A50','#5E4636') for i,g in enumerate((-1,1,-.7,.8))]
    return rend(fr,cam)
SHOTS=[('k1',112),('k2',52),('k3',70),('k4',78),('k5',80),('k6',40),('k7',96),('k8',52),('k9',26),('k10',24),('k11',16),('k12',22)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
