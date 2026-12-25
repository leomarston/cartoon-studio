"""places nobody stands in, second sheet. By B. One word for what he wants, then the drawing, then how long it stands"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from looks import *
from looks import _LT_,_n
def m8_foot(t):
    """t: 0..58. The end of the plank that talks, right in front of us: it's up in the air, because he stands on the other one. He'd like to have his foot back. Very quietly"""
    import chase as CH
    # five goes; between them nobody breathes
    dn=snap(t,[(0,0.),(12,.16),(18,.34),(25,.52),(31,.74),(38,1.)],.04);tr=(1 if t%4<2 else -1)*(8<=t<38);j=1.6*tr
    cam=Cam((1716,56,-2420),(1420,372,-1130),1230,-3);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,rug=False);X,Z=1410.,-1190.
    # the plank: a seesaw. Our end sinks while his foot goes up
    e=(1-dn)*118.+j;PV=-1500.;y_=lambda z:max(-40.,(PV-z)/500.*e) if z<PV else -(z-PV)/420.*e*.35;P=Pen(c,6.)
    q=lambda x,z,h=0.:cam.p(x,y_(z)+h,z);x0,x1=1330.,1545.;zn,zf=-1995.,-1130.
    with plane(c,floorp(cam)): c.drawRect(skia.Rect(x0+6,1130,x1-6,1990),fillp('#1C0F12'))
    c.drawPath(topath(np.array([cam.p(x0+40,0,zn-10),cam.p(x1+90,0,zn+30),cam.p(x1+60,0,PV),cam.p(x0+40,0,PV)])),fillp('#241318',.40))
    blot(c,cam,X+20,Z,190,70)
    P.shape([(*q(x0,zn),0),(*q(x1,zn),0),(*q(x1,PV),0),(*q(x1,zf),0),(*q(x0,zf),0),(*q(x0,PV),0)],'#C58B55');P.shape([(*q(x0,zn),0),(*q(x1,zn),0),(*q(x1,zn,-34),0),(*q(x0,zn,-34),0)],'#8A5638')
    [P.fill(ell(*q(x,zn+60),15,8),'#4A2B22') for x in(x0+34,x1-34)];[P.line([q(x0+a,zn+50),q(x0+a+d_,zn+260),q(x0+a-4,zn+520)],4.4,(.2,.4),'#8A5638') for a,d_ in((62,10),(118,-8),(166,6))]
    # he: the biscuit up there, the face looks down over his own cheeks
    lk=(-.98,-.05) if t<4 else (.15,.98) if t<41 else (.0,.1) if t<50 else (.35,.3);bl=t in(13,19,26,32) or 40<=t<44;v=snap(t,[(0,1.),(41,0.)],.2);k=.9
    ang=snap(t,[(0,0.),(12,.10),(25,.18),(38,.24),(44,.05)],.2);up=58*dn
    with stand(c,cam,X,Z,Y=2.,k=.45,s=1.60):
        c.rotate(-3.5*ang*4+j*.4);CH.crumbck(c,6+16*ang,-322,92,.10*sin(t*.5)*(t<38)+ang*.3)
        fluff(c,0,0,1.,4.6,1,seed=(t//8)%3,**dict(turn=.05,nod=-.10,mouth='grit' if t<41 else 'smile',m=.9 if t<41 else .8,look=lk,eye=(.05,.05) if bl else (1.16,1.16) if t<41 else (1.,1.),pup=.55 if t<41 else .9,sy=1.02,sx=.98,lean=ang*.4,browa=(-.3*v,.3*v),brow=(.03,.03),earN=snap(t,[(0,(-.75,.2,1.1)),(4,(-1.05,.5,1.)),(41,(-1.35,-.3,.98))],.2),earF=snap(t,[(0,(.75,.2,1.1)),(4,(1.05,.5,1.)),(41,(1.35,-.3,.98))],.2),btn=19.,legs=False,**CH.ON(7.)))
        P=Pen(c,4.6);P.tube([(40,-34),(48,-20),(46,-8)],(24,21,19),FU,ends=(False,False));P.shape([(18,2),(22,-15),(38,-21),(62,-19),(82,-9),(84,3)],LI)
        fx,fy=-48-20*dn,-4-up*.62;P.tube([(-40,-38),(-50-8*dn,(-38+fy)/2-4),(fx+6,fy-8)],(25,23,21),FU,ends=(False,False));c.save();c.translate(fx,fy);c.rotate(-26*dn+j*2)
        P.shape([(-52,4),(-56,-13),(-40,-26),(-12,-29),(16,-24),(30,-10),(28,5),(-10,9)],LI);[P.line([(-46+a,-14),(-42+a,0)],3.8,(.1,.4)) for a in(6,20)];c.restore()
    # sweat; and once it lies flat: dust, very little
    if 6<=t<40: [drop(c,x_+3*sin(t+i),y0+150*(((t+i*9)%22)/22.)**2,1.5*(1-.4*((t+i*9)%22)/22.)) for i,(x_,y0) in enumerate(((*cam.p(X-120,250,Z),)[:2],(*cam.p(X+130,235,Z),)[:2]))]
    if 38<=t<48: a,b=cam.p(x0,0,zn),cam.p(x1,0,zn);[puff(c,a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u-6*(t-38),26+8*i,(t-38)/10.,i,3.6) for i,u in enumerate((.05,.5,.95))]
    if t in(12,13,18,19,25,26,31,32): a=cam.p((x0+x1)/2,40,PV);[dash(c,a[0]+cos(g)*70,a[1]+sin(g)*46,a[0]+cos(g)*122,a[1]+sin(g)*84,6,'#FFF1D2',.85) for g in(-2.6,-2.0,-1.2,-.6)]
    lens(c,fr,WARM,.62);return fr.arr()
def a7_wall(t):
    """t: 0..57. From the wall. The cap goes back to its place, as every evening. That's us. He'd like to go on holding it"""
    from looks_a import denp;from acts2 import night_k
    from places import SIL
    cam=Cam((-20,760,120),(0,150,-560),1050,5);fr,c=denp(cam);X,Z=40,-600;blot(c,cam,X+30,Z,150,110,'#120A12',.5)
    # up; on; a pat; and the hand stays there; and one finger after the other
    ON_=6;PT=(12,16);pat=max([0]+[(1.,.5,.1)[t-q] for q in PT if 0<=t-q<3]);off=t>=46
    lk=(-.35,-.9) if t<22 else (-.35,-.75) if t<34 else (.55,.35) if t<44 else (.0,.9);bl=t in(20,21,33,44,45);dr=snap(t,[(0,0.),(22,.35),(46,1.)],.12)
    with stand(c,cam,X,Z,k=.62): fluff(c,0,0,1.58,5.,-1,seed=(t//10)%3,**dict(btn=0,hide='c',mouth='flat',m=.6,look=lk,eye=(.05,.05) if bl else (1.05,1.05-.0*dr),lid=(.28*dr,.28*dr),turn=0.,nod=.40-.30*dr,stance=0.,sy=1.04-.10*dr,sx=.98+.05*dr,earN=(-.42-.95*dr,.4+.4*dr,1.02),earF=(.42+.95*dr,.4+.4*dr,1.02),hN=(-108,-40,'rest',.2),hF=(4,-96,'fist',.1) if t<50 else (108,-40,'rest',0.),fN=(-40,0,0.),fF=(40,0,0.)))
    sw=(9.,-6.,3.,0.)[min(3,(t-ON_)//2)] if t>=ON_ else 0.
    CX,CY=1440.,270.;P=Pen(c,6.)
    # its outline, chalk, and the nail
    L=np.array(SIL['cap'],float)[:,:2];S_=7.6;Q=[(CX-a*S_*.98,CY+b*S_*.98) for a,b in L];c.drawPath(topath(cr(Q,True,6)),fillp('#1A1018',.35));Pen(c,8.,None,3).stroke(cr(Q,True,6),11.,True,col='#C9BCC6',a=.8,swell=1.5)
    from morning import botcap
    if t>=ON_: c.save();c.translate(CX+6,CY-90);c.rotate(sw);c.translate(0,84+7*pat);c.scale(7.1,7.1*(1-.07*pat));botcap(c,0,0,0,1.,1.5);c.restore();P.shape(ell(CX+6,CY-96,17,14),'#8E8794')
    # the arm. Very long, for somebody who's so short
    A=cam.p(X-120,175,Z);u=snap(t,[(0,.05),(2,.6),(ON_,1.),(46,1.)],.10) if not off else (.62,.24,0.,0.)[min(3,(t-46)//2)]
    if u>.02:
        B=(A[0]+(CX+120-A[0])*u,A[1]+(CY+150-A[1])*u+(16 if pat>.4 else -26 if t in(PT[0]-1,PT[1]-1) else 0));P=Pen(c,6.6);P.tube([A,((A[0]+B[0])/2+90*u,(A[1]+B[1])/2+60),B],(38,44+6*u,34+28*u),FU,ends=(False,False))
        if t<ON_: c.save();c.translate(B[0]-110,B[1]-90);c.rotate(-14);k_=3.+4.1*u;c.scale(k_,k_);botcap(c,0,0,0,1.,2.2);c.restore()
        kh=.42+.58*u;c.save();c.translate(*B);c.scale(kh,kh);c.translate(-B[0],-B[1])
        n=4 if t<36 else 3 if t<39 else 2 if t<42 else 1 if t<46 else 4                                             # one finger after the other
        for i in range(4):
            on=i>=4-n or t<36;x,y=B[0]-26-(96 if on else 30),B[1]-108+i*46-(0 if on else 20);P.shape([(B[0]+20,B[1]-86+i*40,0),(B[0]-40,y-24),(x-20,y-22),(x-42,y),(x-20,y+24),(B[0]-30,y+26),(B[0]+20,B[1]-50+i*40,0)],FU)
        P.shape([(B[0]-30,B[1]-118),(B[0]+56,B[1]-110),(B[0]+92,B[1]-10),(B[0]+66,B[1]+84),(B[0]-26,B[1]+80),(B[0]-20,B[1])],FU,line=False);P.stroke(cr([(B[0]-30,B[1]-118),(B[0]+56,B[1]-110),(B[0]+92,B[1]-10),(B[0]+66,B[1]+84)],False),6.6,False,(.05,.05))
        c.restore()
    for i in range(18): x_=1920*hs(i,61)+20*sin(t*.04+i);yy=1080*hs(i,62)+8*cos(t*.05+i);c.drawPath(circle(x_,yy,3+4*hs(i,63),2.6+3.4*hs(i,63)),fillp('#C9C4DC',.35))
    nvig(c,.6);return night_k(fr.arr(),1.)
def d8_cheek(t):
    """t: 0..23. The same place as on the evening the button went, the same size. Two very small hands have something that might fit"""
    from looks_a import cheek,bigeye
    from props_b import cookiebtn
    from fluff2 import FUD
    from chase import vignette
    fr=Frame('#000000');c=fr.c;HIT=10;h=t-HIT;sq=(.90,1.07,.97,1.)[min(3,h)] if h>=0 else 1.;c.save();c.translate(960,1080);c.scale(2-sq,sq);c.translate(-960,-1080);P=cheek(c);bx,by,R=960.,500.,178.;Y='#D9AE57'
    pat=max([0]+[(1.,.4)[t-q] for q in(15,18) if 0<=t-q<2])
    P.shape([(bx+R*cos(a)*(1+.05*sin(5*a)),by+R*.94*sin(a)*(1+.05*sin(4*a+1))) for a in np.linspace(0,2*pi,24,endpoint=False)],FUD);[P.line([(bx+R*cos(a),by+R*.94*sin(a)),(bx+R*.70*cos(a+.05),by+R*.66*sin(a+.05)),(bx+R*.38*cos(a+.1),by+R*.36*sin(a+.1))],6.,(.1,.6)) for a in(.4,1.2,2.2,3.0,4.1,5.0,5.8)]
    # the two threads: hang; then they stick out at the side, and one of them waves
    for sg in(-1,1):
        w_=20*math.exp(-max(0,h)*.25)*sin(h*1.6) if h>=0 else 0
        X=cr([(bx+sg*28,by),(bx+sg*62,by+80),(bx+sg*34,by+170),(bx+sg*70,by+250)] if h<0 else [(bx+sg*R*.8,by+R*.72),(bx+sg*(R+22),by+R*1.02+w_),(bx+sg*(R+6),by+R*1.40+w_*1.4)],False);P.stroke(X,24.,False,(0,.1));P.stroke(X,13.,False,(0,.1),col=Y)
    cl=t>=20;lk=(.80,.92) if t<HIT else (.95,.78);bigeye(P,c,330,120,250,310 if not cl else 310,.95 if not(cl or t in(6,7) or h in(0,1)) else .0,lk)
    # too high; too low; a run-up; in
    x,y,ro=[snap(t,L,.10) for L in([(0,560.),(2,850.),(5,1040.),(7,800.),(HIT-1,bx)],[(0,1300.),(2,330.),(5,690.),(7,760.),(HIT-1,by)],[(0,-.6),(2,.25),(5,-.22),(7,-.35),(HIT-1,0.)])]
    cookiebtn(c,x,y,R*1.06*(1+.05*(h==0)-.03*pat),ro,9.,0.,1.)
    c.restore()
    # the hands. They hold on longer than one has to
    P=Pen(c,8.);on=t<21
    for sg in(-1,1):
        r_=R*1.02;hx,hy=(x+sg*r_*.86,y+r_*.60) if h<3 else (bx+sg*120-30,by+R*.62-26*(1-pat)*(t>=13)+10*pat);A=(150.+sg*70,1190.) if on else (150.+sg*70,1300.)
        if not on: k_=min(1.,(t-20)/3.);hx,hy=hx+(A[0]-hx)*k_,hy+(A[1]-hy)*k_
        P.tube([A,((A[0]+hx)/2-60*sg*0-40,(A[1]+hy)/2+70),(hx,hy)],(74,64,58),FU,ends=(False,True))
        for i in range(3): a=-pi/2-.62+.55*i+(.35 if sg<0 else -.35);P.shape([(hx+cos(a+q)*r1,hy+sin(a+q)*r1) for q,r1 in((-1.3,30),(-.35,62),(0.,74),(.35,62),(1.3,30))]+[(hx-cos(a)*6,hy-sin(a)*6)],FU)
        P.shape(ell(hx,hy,40,36),FU,line=False)
    if 0<=h<5: [dash(c,bx+cos(a)*(R+40+16*h),by+sin(a)*(R+36+16*h),bx+cos(a)*(R+100+30*h),by+sin(a)*(R+92+30*h),12,'#FFF1D0') for a in np.linspace(.25,2*pi+.25,10)[:-1]]
    for i in range(12):
        T_=HIT if i<8 else 15 if i<10 else 18;u=t-T_
        if 0<=u<14: vx=13*(hs(i,1)-.5)*2;x_,y_=bx+R*cos(i*1.9)*.9+vx*u,by+R*.6*sin(i*1.9)+(-11-8*hs(i,2))*u+2.2*u*u;y_<1100 and Pen(c,5.).shape(ell(x_,y_,9+9*hs(i,3),8+7*hs(i,4)),'#C08B4F')
    vignette(c,WARM,.55);return fr.arr()
SHOTS=[('d8_cheek',23),('m8_foot',58),('a7_wall',57)]
