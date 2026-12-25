"""After the two readers who said yes: what is true from one picture to the next. python3 acts5.py name:from-to[:step]"""
from acts4 import *
import acts as _A,apart as AP,inside as IN_
from apart import cork_,thing
from acts import step,seqp,smr,speed
# ---------------------------------------------------------------- one hole shut, and it blows out somewhere else
def a2_slap(v):
    """v 0..20. It can't be tied. So: a hand on it. There. (hold) And then his cap goes up"""
    cam=(1170,766,2.05);fr,c,PL=AP.home(0,cam,sl=-110.,lc='#D08048',fc=('#DE9A55','#BC7444'));w=AP.lwz(cam)*1.04;X,s,F_=AP.SH_X,1.15,AP.FY;AP.homecookie(c)
    base=dict(AP.LOOSE,stance=1.,nod=0.,turn=1.,thread=0.,hN=(-98,-36,'rest',.2),hF=(112,-36,'rest',-.1),eN=.8,eF=-.8,mouth='flat',look=(-.75,.5),eye=(1.1,1.1),bend=0.,lean=0.)
    P_=[(0,dict(hN=(-150,-150,'open',-.2),eN=.2,mouth='grit',look=(-.8,.4),lean=-.06,sy=1.03)),(2,dict(hN=(-176,-176,'open',-.3),eN=.1,mouth='grit',look=(-.8,.4),lean=-.10,sy=1.08,sx=.96)),
        (4,dict(hN=(-80,-90,'flat',2.9),eN=.8,mouth='grit',eye=(.05,.05),lean=.10,sy=.80,sx=1.16,earN=(-1.1,1.2,1.),earF=(.1,1.1,1.))),(6,dict(hN=(-80,-93,'flat',2.9),eN=.8,eye=(1.1,1.1),look=(-.6,.3),sy=1.02,sx=.99)),(8,dict(hN=(-80,-93,'flat',2.9),eN=.8,mouth='smile',m=.7,eye=(.8,.8),look=(.1,0.),sy=.98)),
        (12,dict(hN=(-80,-93,'flat',2.9),eN=.8,mouth='flat',eye=(1.25,1.25),pup=.6,look=(.1,-.3),sy=.90,sx=1.20)),(14,dict(hN=(-80,-93,'flat',2.9),eN=.8,mouth='o',m=.6,eye=(1.3,1.3),pup=.55,look=(0.,-1.),sy=1.16,sx=.90,earN=(-.25,.0,1.15),earF=(.2,.0,1.15))),(16,dict(hN=(-80,-93,'flat',2.9),eN=.8,mouth='o',m=.5,eye=(1.25,1.25),pup=.6,look=(0.,-1.),sy=1.02,sx=.98,earN=(-.4,.3,1.05),earF=(.3,.3,1.05)))]
    b={**base,**step(v,P_)};up=step(v,[(0,0.),(14,56.),(16,104.),(18,86.)]);hin(c,X,w=w,**{**b,'hide':'k' if v<14 else 'ck'})
    if v>=14: botcap(c,X+4,F_-232*s-up,step(v,[(14,.1),(16,-.35),(18,-.6)]),1.05,w)
    if v in(4,5): A=(X+40*s,F_-104*s);[dash(c,A[0]+cos(a)*54,A[1]+sin(a)*54,A[0]+cos(a)*92,A[1]+sin(a)*92,7,'#F6E3B0') for a in(-1.2,-.5,.2,.9)]
    for i in range(9):                                           # and with the cap what was under it
        u=v-14-(i%3)
        if u>=0: x,y=X+(i-4)*9*(1+.5*u),F_-236*s-(34+9*hs(i,1))*u+2.6*u*u;lintbit(c,x,y,12+6*hs(i,2),.6*u+i,3.2,i)
    return AP.homeend(fr,cam,0,8)
from morning import botcap
# ---------------------------------------------------------------- blown out, seen from in there
def f5_wind(v):
    """v 0..4. Two drawings of wind: everything that can lie down lies down towards the teeth"""
    from escape import behindteeth
    from tickle import uvula
    k=(0.,1.)[v//2];fr=Frame('#000000');c=fr.c;j=(7,-12)[v//2];c.save();c.translate(960+j,540);c.scale(1.12,1.12);c.translate(-900,-570)
    def out(): c.drawPath(topath(np.array([(560,880),(1990,850),(1990,1240),(560,1240)])),fillp('#5F6E8B'))
    behindteeth(c,0,0,1.15+.10*k,(1100.,0.),out,back_=False)
    c.saveLayer(None,skia.Paint(ColorFilter=LT4('#9A8AA0','#0C0508')));uvula(c,330,190,250,.9+.5*k,0.);c.restore();tongueduck(c)
    X,Y=1050.+150*k,800.-10*k
    with nlayer(c):
        c.saveLayer(None,skia.Paint(ColorFilter=LT4('#CDCBD8','#04060E')));c.save();c.translate(X,Y);c.rotate(14.-16*k);c.scale(1.06+.44*k,1/(1.06+.44*k)**.5);c.translate(0,150)
        fluff(c,0,0,1.9,5.4,-1,seed=1,**dict(btn=0,hide='ck',sx=.92,sy=.92,mouth='grit' if k<1 else 'scream',m=.9,look=(.9,-.2),eye=(1.3,1.3),pup=.42,earN=(-1.25-.2*k,-.1,1.12),earF=(-.95-.2*k,-.1,1.12),hN=(110,-150,'open',.1),hF=(170,-190,'open',.1),eN=-.3,eF=-.3,over='nF',fN=(-120,-70,1.2),fF=(-100,-40,1.2),turn=.9));c.restore();c.restore()
        for i in range(9): y=330+62*i+20*hs(i,v);x=250+260*hs(i,3);dash(c,x+300*k,y,x+420+520*k,y-24+12*hs(i,5),9,'#C9D3EA',.75)
    c.restore();vigh_(c,.7);return fr.arr()
# ---------------------------------------------------------------- what was in the air remembers that it weighs something
def e10_heaps(t):
    """t 0..48. A heap, flump. A larger one, flump. And the third one is all the rest: one sees nothing for a moment, and then it has snowed"""
    from night import SNC
    T0=min(t+50,97);LAND=((8,1540.,1.),(20,985.,1.22),(32,430.,1.9));last=LAND[2][0];hit=max([0]+[a for a,*_ in LAND if t>=a]);z=t-hit
    k=((0,-9,6,-3)[z//2] if z<8 else 0)*(1.6 if hit==last else 1.) if hit else 0
    f=np.ascontiguousarray(ES.e10_(T0,0. if t<last+2 else 1.));fr=Frame('#000000');c=fr.c;I_=skia.Image.fromarray(cv2.cvtColor(f[...,:3],cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType);c.drawImage(I_,0,0);c.save();c.translate(0,k);c.drawImage(I_,0,0)
    CO=dict(col='#F0ECF4',sh='#CFC6DA')
    with nlayer(c):
        for n,(T,x,s) in enumerate(LAND):
            u=t-T
            if -4<=u<0:                                          # one piece, long from the hurry
                y=(40,300,540)[(u+4)//2 if u<0 else 0] if u>=-4 else 0;w,h=150*s,(250 if n<2 else 190)*s;[puff(c,x+dx*w,y+dy*h-(0 if n<2 else 120),r_*w,.16,i,5.,**CO) for i,(dx,dy,r_) in enumerate(((.10,-.78,.52),(-.30,-.40,.66),(.36,-.20,.70),(-.34,.24,.76),(.24,.52,.80)))];[dash(c,x+d*w,y-h-190,x+d*w,y-h-40,10,'#C9D3EA',.6) for d in(-.4,0.,.4)]
            elif 0<=u and n<2 and t<last+2:                      # and there it lies: flat, high, still
                q=step(u,[(0,.52),(2,1.16),(4,.92),(6,1.)]);wd=step(u,[(0,1.34),(2,.94),(4,1.03),(6,1.)])
                c.drawPath(topath(np.array([(x+250*s*cos(a),838+34*s*sin(a)) for a in np.linspace(0,2*pi,40)])),fillp('#14121F',.4))
                [puff(c,x+dx*s*wd,836-dy*s*q,r_*s,.16,i+7*n,5.,**CO) for i,(dx,dy,r_) in enumerate(((-34,108,74),(52,98,70),(-128,48,72),(134,42,74),(0,46,92),(-190,10,46),(196,8,48),(-70,2,66),(76,0,68)))]
                if u<10: [puff(c,x+sg*(250+22*u+30*i)*s,828-6*i-3*u,(34+10*i)*s,.2+u/13.,i+3*(sg>0),4.6,**CO) for sg in(-1,1) for i in range(2)]
        if t>=last:                                              # everything
            u=t-last;p=.14 if u<4 else .14+(u-4)/9.
            if p<1:
                for j,(y,r,m) in enumerate(((742,150,11),(868,196,9),(1010,236,8))):
                    for i in range(m): x=-60+2040*(i+.5*(j%2))/(m-1.);w_=max(0.,p+.10*hs(i,j)-.05);w_<1 and puff(c,x+30*(hs(i,j+3)-.5)+(x-960)*.02*u,y-(90,30,14,0)[min(3,u//2)]*(1 if u<6 else 0)*(.5+hs(i,j+5))-3*u,r*(.85+.3*hs(i,j+7)),w_,i+j,5.4,**CO)
    c.restore();return fr.arr()
if __name__=='__main__': _A.show(globals(),sys.argv[1:])
