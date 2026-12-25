"""One shape. The crocodile has been stroked, and now it does what a dog does: the head stays where it is, the rest comes round behind both of them until it lies in a ring. By B, for l15s from frame 98 and all of l16.
curl(u), 84 frames. The small hand comes down at 8, 20, 32; the plug beats the floor from 46 on. python3 curl.py 0,10,20"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from light import *;import escape as ES,heads as HD_
from vrumm2 import vac,VB,cablep,plug,RU,RUL
from set2 import dk
S0,HX0,HY0=1.62,560.,960.
#      the way the back end takes: where the hose lies, seen from us
WAY=[(646,800),(556,772),(548,704),(640,676),(860,690),(1090,716),(1330,726),(1540,732),(1680,760),(1742,800)]
def hose(P,Q,r0=96.,r1=88.):
    """ribbed rubber along any line"""
    X=cr(Q,False,8);Y,l=even(X,6.,False);m=len(Y);W=np.linspace(r0,r1,len(Q));P.tube(Q,W,RU,ends=(True,True));d=np.gradient(Y,axis=0);ln=np.hypot(d[:,0],d[:,1])+1e-9;n=np.c_[d[:,1]/ln,-d[:,0]/ln];w=np.linspace(r0,r1,m)*.5
    hi=np.vstack([Y+n*(w*.86)[:,None],(Y+n*(w*.42)[:,None])[::-1]]);c=P.c;c.drawPath(topath(hi),fillp('#4A4553',.75))                                 # light along its back
    for i in range(1,max(3,int(l/36))): j=min(m-1,int(m*i*36/l));P.stroke(cr([Y[j]+n[j]*w[j],Y[j]+d[j]/ln[j]*12,Y[j]-n[j]*w[j]],False),P.w*.85,False,(.1,.1),'#16131B')
WX=cr(WAY,False,12);pos=lambda q:WX[int(max(0,min(len(WX)-1,q*(len(WX)-1))))]
KNO=2170.                                                    # no room for four. The knight stands here from now on
def nest(c,k): k>0 and c.drawPath(topath(cr([(1190+620*cos(a),880+150*sin(a)*(1. if sin(a)<0 else .72)) for a in np.linspace(0,2*pi,30,endpoint=False)],True)),fillp('#5B5374',.50*k))
def back(c,w,t,v,set_=0.,pur=0.,dust=False):
    """the back end, wherever it is on its way round: v=0 left behind the head, v=1 on the other side of the two"""
    mx,_=pos(v);my=KF(v*100,[(20,860.),(45,806.),(70,816.),(100,948.)]);ms_=S0*dk(my)/dk(960.);jx,jy=mx+30-38*.84*ms_,my-104*.84*ms_;P=Pen(c,w)
    if dust: [puff(c,mx+dust*(60+70*i),my-4,40+8*hs(i,t//3),((t*1.2+i*2.4)%9)/9.,i+t//9,4.,col='#F1ECF4',sh='#CFC6DA') for i in range(3)]
    shadow(c,mx+60,my+4,250*ms_/1.62,18,'#3A3450',.5)
    vac(c,mx+30+pur*.5,my,ms_,w,-1,seed=1,**{**VB,'nohead':True,'bag':.50+.10*set_+.05*sin(t*.5),'bagsway':.10*set_+.05*sin(t*.62),'pole':.62+.16*set_-.05*sin(t*.31),'plug':False,'tail':None,'wheel':-mx/70.,'lean':.0})
    Q=[tuple(pos(q)) for q in np.linspace(0,max(.06,v-.10),max(3,int(3+7*v)))]+[((pos(v)[0]*.5+jx*.5),(pos(v)[1]*.45+jy*.55)),(jx,jy)];hose(P,[(a+pur*.4,b+6*set_*sin(i*.6)) for i,(a,b) in enumerate(Q)])
def tailend(c,w,cl,wt,v=1.,side=1,late=True):
    """the cord closes the ring. cl: how far it has come round; wt: frames since it began to beat"""
    if late!=(cl>=.5): return                                 # while he drives it lies behind the two, in the ring in front of them
    th=wt*.62;am=min(1.,wt/3.);wa=sin(th)*am;x0=1716.;rest=(x0-70,G-14);wp=(x0+96*wa,G-128+108*abs(wa)**2.2);tp=(rest[0]+(wp[0]-rest[0])*am+(1-cl)*230,rest[1]+(wp[1]-rest[1])*am)
    P=Pen(c,w);L=[(1862,872),(1914,892),(1922,950),(1880+20*(1-cl),986),(1816+60*(1-cl)+10*wa,990),((tp[0]+1800)/2+20+20*wa,max(tp[1],G-70)+36),tp]
    if cl<1: mx,_=pos(v);my=KF(v*100,[(20,860.),(45,806.),(70,816.),(100,948.)]);k=dk(my)/dk(960.);D=[(mx+30+q*k*side+(1-side)*75*k,my+e*k) for q,e in((120,-76),(172,-56),(180,2),(140,30),(60,34),(-20,30),(-90,28))] if side>0 else [(mx+30+q*k,my+e*k) for q,e in((120,-76),(176,-50),(216,-2),(290,14),(360,8),(430,14),(500,10))];L=[(a+(p-a)*cl,b+(q-b)*cl) for (a,b),(p,q) in zip(D,L)];tp=L[-1]
    cablep(P,L,17.);a=atan2(tp[1]-L[-2][1],tp[0]-L[-2][0]);shadow(c,tp[0],max(tp[1]+18,G+6) if cl>=1 else tp[1]+16,60,8,'#3A3450',.4);plug(P,*tp,a,1.45*(.8+.2*cl));n=int(th/pi-.5) if th>pi/2 else -1
    for m in(n,n-1):
        if m<0: continue
        T=(m+.5)*pi/.62;r=(wt-T)/14.;sx=x0+96*(1 if m%2==0 else -1)
        if 0<=r<1: [puff(c,sx+26*(i-1),G+6-8*i,24+6*i,r,i,4.,col='#F1ECF4',sh='#CFC6DA') for i in range(3)]
def curl(u):
    t=u+98;cam=KF(u,[(0,(1226,690,1.13)),(26,(1236,690,1.13),'io'),(84,(1252,700,1.20),'io')]);w=LW*min(1.,2.1/cam[2])*1.05;fr,c=nbegin(cam,1.);pur=(1.5 if t%4<2 else -1.5)
    v=KF(u,[(0,.33),(27,1.,'io'),(84,1.)]);hap=ez('io',u/12.);pt=sum(math.exp(-(t-T)*.45)*cos((t-T)*.9) for T in (106,118,130) if t>=T);dn=ez('io',(u-16)/14.);set_=math.exp(-max(0,u-27)*.3)*cos(max(0,u-27)*1.0) if u>=27 else 0.
    kx=KF(u,[(19,1770.),(27,KNO,'out')]);ES.KNI[:]=[kx,.30*math.exp(-max(0,u-20)*.12)*sin((u-19)*.55) if u>19 else 0.]
    with nlayer(c):
        things(c,False);ES.KNI[:]=[1770,0.]
        # where the three of them lie the lint is pressed flat, and it is dark and soft in there
        nest(c,ez('io',(u-8)/20.));back(c,w,t,v,set_,pur,-1 if u<27 else 0);cl=ez('io',(u-22)/14.);tailend(c,w,cl,0.,v,1,False)
        # he. First stiff as a board. Then something pushes from behind, gently, and it's warm
        nd=ez('io',(u-15)/12.);X2=1552-104*nd+pur*.3*nd;ok=KF(u,[(28,0.),(38,1.,'io'),(84,1.)]);b=dict(hN=(-98,-36,'rest',.2),hF=(122,-34,'rest',-.1),eN=.8,eF=-.8,earF=(.05-.25*ok,.2+.5*ok,1.05),mouth='o' if u<6 else 'grit' if u<28 else 'flat' if u<34 else 'smile',m=.45,eye=(1.14,1.14) if u<28 else (bl(u,30,58),)*2,look=(-.9,.1) if u<7 else KF(u,[(7,(-.9,.1)),(11,(.85,-.55),'io'),(24,(.95,-.1)),(29,(.0,-.1),'io'),(36,(-.75,-.35),'io'),(48,(-.75,-.35)),(54,(.85,.55),'io'),(84,(.85,.55))]))
        z=math.exp(-abs(u-20)*.18);b.update(sx=1.-.10*nd+.02*ok,sy=1.+.07*nd-.05*ok,lean=-.05-.06*z-.05*ok)
        if ok>0: b.update(hN=(-98-56*ok,-36-92*ok,'open',.2-.9*ok),eN=.8-.5*ok)                                    # his hand on the hood. Very carefully
        shadow(c,X2+10,G+2,120*1.12,14,'#3A3450',.5)
        # the head doesn't move from the spot. It only gets heavier
        lo=KF(u,[(0,.0),(2,.0),(13,.32,'io'),(24,.46),(34,.60,'io'),(84,.66)]);k={**VB,'hd':'34','lamp':1.,'hx':78.,'hy':-64.+5*dn+3*pt,'hr':-.02+.05*dn,'jaw':.0,'look':KF(u,[(0,(.95,.70)),(36,(.95,.70)),(44,(.6,.75),'io'),(84,(.6,.75))]),'lid':(lo,lo),'lida':(.12*hap,-.12*hap),'low':.24*hap,'pup':KF(u,[(0,.66),(10,1.34,'io'),(84,1.34)]),'lips':('sag',.55*dn)}
        shadow(c,HX0+330,HY0+4,430,20,'#3A3450',.5);c.save();c.translate(HX0+pur,HY0);c.scale(S0,S0);HD_.HEADS['34'](Pen(c,w/S0,None,1),k,k['hx'],k['hy'],k['hr']);c.restore();import light;light.dusttop(c,k)
        hero(c,X2,G,1.12,w,1,(EA+.02*sin(t*.2),EB,EL),**b)
        # the little one goes on. It has found out how this one works
        X=1296.+14*nd;d_=max([0]+[1-abs(t-T)/3.2 for T in (106,118,130) if abs(t-T)<3.2]);hit=max([0]+[math.exp(-((t-T)/2.4)**2) for T in (106,118,130)]);sl=ez('io',(u-44)/10.)
        q=dict(eye=(.08,.08) if t>=112 and t%40>2 else (bl(t,76),)*2,look=(-.8,-.85),tuft=(.12+.4*hit+.5*sl,.45+.3*hit,1.1),hN=(-24,-22),hF=(28+30-2*hit,-22-(64-40*hit)),lean=.12+.16*sl,sy=1+.05*(1-hit)-.08*sl)
        shadow(c,X+4,G+8,50,8,'#3A3450',.5);mote(c,X+pur*.8,G+8,1.2,w*.92,-1,seed=2,**q)
        for T in (106,118,130):
            for i in range(3): r=(t-T-i)/12.;0<r<1 and puff(c,X-50-12*i,G-60-26*r,6+2*i,r,i,2.6,col='#F6F2FA',sh='#CFC6DA')
        tailend(c,w,cl,max(0.,u-44),v)                          # the cord comes round last. And what is a cord for
    return nend(fr,cam,t,1.,40)
if __name__=='__main__':
    T=[int(q) for q in sys.argv[1].split(',')] if len(sys.argv)>1 else [0,8,16,22,28,38,48,56,70]
    sheet([np.ascontiguousarray(curl(q)) for q in T],'/home/claude/render/curl.jpg',3,800)
