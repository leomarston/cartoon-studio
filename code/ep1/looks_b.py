"""places nobody stands in, second sheet. By B. One word for what he wants, then the drawing, then how long it stands"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from looks import *
from looks import _LT_,_n
from chase import vignette
def lintbit(*a): __import__('props_b').lintbit(*a)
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
    fr=Frame('#000000');c=fr.c;HIT=10;h=t-HIT;sq=(.90,1.07,.97,1.)[min(3,h)] if h>=0 else 1.;c.save();c.translate(960,1080);c.scale(2-sq,sq);c.translate(-960,-1080);c.save();c.translate(1920,0);c.scale(-1,1);P=cheek(c);bx,by,R=960.,500.,178.;Y='#D9AE57'
    pat=max([0]+[(1.,.4)[t-q] for q in(15,18) if 0<=t-q<2])
    P.shape([(bx+R*cos(a)*(1+.05*sin(5*a)),by+R*.94*sin(a)*(1+.05*sin(4*a+1))) for a in np.linspace(0,2*pi,24,endpoint=False)],FUD);[P.line([(bx+R*cos(a),by+R*.94*sin(a)),(bx+R*.70*cos(a+.05),by+R*.66*sin(a+.05)),(bx+R*.38*cos(a+.1),by+R*.36*sin(a+.1))],6.,(.1,.6)) for a in(.4,1.2,2.2,3.0,4.1,5.0,5.8)]
    # the two threads: hang; then they stick out at the side, and one of them waves
    for sg in(-1,1):
        w_=20*math.exp(-max(0,h)*.25)*sin(h*1.6) if h>=0 else 0
        X=cr([(bx+sg*28,by),(bx+sg*62,by+80),(bx+sg*34,by+170),(bx+sg*70,by+250)] if h<0 else [(bx+sg*R*.8,by+R*.72),(bx+sg*(R+22),by+R*1.02+w_),(bx+sg*(R+6),by+R*1.40+w_*1.4)],False);P.stroke(X,24.,False,(0,.1));P.stroke(X,13.,False,(0,.1),col=Y)
    cl=t>=20;lk=(.80,.92) if t<HIT else (.95,.78);bigeye(P,c,330,120,250,310 if not cl else 310,.95 if not(cl or t in(6,7) or h in(0,1)) else .0,lk)
    c.restore()                                                  # (the face is mirrored: he looks to the right here)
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
    vignette(c,WARM,.75);return cv2.convertScaleAbs(fr.arr(),alpha=.90)     # a shade darker: it stands between two dark pictures
def c13_no(t):
    """t: 0..18. It has thought about it. It has nothing against cookies. No"""
    import chase as CH
    cam=(2850,650,1.13);fr,c=CH.dbeg(cam);q=CH.fs(CH.FY10);x,y=CH.FX10,CH.FY10;s_=CH.ms(CH.MY10);LW=CH.LW
    k=dict(hd='34',hx=262,hy=-236,hr=.12,look=(.95,-.05),lid=(.30,.30),lida=(0,0),pup=.85,jaw=.03,bag=.64,pole=.05,tail=CH.TAILR,snarl=0.,inside=(CH.BMP,))
    # up; lids down: no; and round, and the bag comes after it
    if t>=3: k.update(hx=(236,196,204)[min(2,t-3)],hy=(-270,-316,-304)[min(2,t-3)],hr=(.04,-.12,-.09)[min(2,t-3)])
    if t>=5: l=(.62,1.02)[min(1,t-5)];k.update(lid=(l,l),look=(.2,.3))
    if t==10: k.update(hy=-280,hr=.02,lid=(1.02,1.02))                                                       # it ducks for the turn
    CH.fringe(c,cam,CH.SX0,0.,t,None)
    if t<11: CH.mon(c,CH.MX10,CH.MY10,s_,1,0,w=LW,**k)
    elif t<13:                                                   # in between: once from the front, wide
        u=t-11;CH.shadow(c,CH.MX10,CH.MY10+3,330,22,a=.42);c.save();c.translate(CH.MX10+(40,-34)[u],CH.MY10);c.scale(s_*1.02*(1.12,1.22)[u],s_*1.02*(.97,.94)[u]);mf_(c,t,op=-.24,lid=1.02 if u==0 else .5,look=(-.7,.0),sw=(1.6,-1.8)[u],pup=.85,snarl=0.,sl=-10.);c.restore();[CH.dash(c,CH.MX10+300-40*i,CH.MY10-120-100*i,CH.MX10-320-30*i,CH.MY10-130-100*i,7,'#FFF1D2',.75) for i in range(4)]
    else:
        u=t-13;k.update(hd='side',hx=230+(110,56,-20,6,0)[min(4,u)],hy=-215,hr=(.12,.06,-.03,0.,-.02)[min(4,u)],look=(.6,.2),lid=(.44,.44),bagsway=(-.6,-.35,.22,-.08,0.)[min(4,u)],pole=.05+(.5,.3,-.1,.05,.07)[min(4,u)],bag=.74,tail=[(-420,-400),(-700,-160),(-1100,-20),(-2000,-10)]);CH.mon(c,CH.MX10-(0,10,30,40,40)[min(4,u)],CH.MY10,s_,-1,0,w=LW,**k)
    # he: hopes; hopes a little less; and one ear after the other finds out
    a=snap(t,[(0,(.02,.0)),(8,(-.75,.55))],.2) if t>=8 else (.02,0.);b_=snap(t,[(0,(.12,.0)),(13,(.95,.75))],.2) if t>=13 else (.12,0.)
    b=dict(btn=0,mouth='smile' if t<8 else 'flat',look=(.80,-.34) if t<13 else (.92,-.20),eye=(1.10,1.10) if t not in(9,10) else (.05,.05),pup=.7,hN=(152,-122,'flat',-.2),hF=(186,-130,'flat',-.3),eN=.6,eF=-.4,over='F',lean=.14 if t<13 else .09,brow=(.10,.10),browa=(-.30,.25),earN=(-.38+a[0],.5+a[1],1.08 if t<8 else 1.),earF=(.18+b_[0]-.12,.4+b_[1],1.08 if t<13 else 1.),thread=0.)
    CH.shadow(c,x+4,y+2,150*q/1.3,15,a=.42);fluff(c,x,y,q,LW,-1,seed=1,**b);CH.ck_(c,(x-208*q,y-(172 if t<8 else 160 if t<13 else 148)*q),q,0,-.05)
    return CH.dend(fr,cam,t)
def e10_clumps(t):
    """t: 0..48. Quiet. Then what was in the air remembers that it weighs something: far right, flump. Middle, flump. And the largest one right in front of him"""
    import escape as ES
    from night import SNC,SNL,puff
    T0=min(t+50,97);A=ES.e10_(T0,0.);LAND=((8,1330,2050,1560,1.),(20,640,1420,960,1.12),(32,-160,760,330,1.35))
    if t<LAND[0][0]: f=A
    else:
        B=ES.e10_(T0,1.);m=np.zeros((1080,1920),np.uint8);LV=[q for q in LAND if t>=q[0]]
        def hill(xl,xr,sp,i):                                    # flat at the back, a round nose at each end
            xc,rx=(xl+xr)/2.,(xr-xl)/2.*sp;A_=np.linspace(0,2*pi,90,endpoint=False);return np.array([(xc+rx*abs(cos(a))**.62*(1 if cos(a)>0 else -1)*(1+.03*sin(5*a+i)),905+(290 if sin(a)>0 else 285*sp)*abs(sin(a))**.80*(1 if sin(a)>0 else -1)*(1+.04*sin(7*a+i))) for a in A_],np.float32)
        full=len(LV)==3 and t>=LV[-1][0]+2
        if full: m[:]=255
        else:
            for n_,(T,x0,x1,xc,k) in enumerate(LV): H_=hill(x0,LV[n_-1][2] if n_ and t>=T+2 else x1+(200 if x1>1900 else 0),(.70,1.05,1.)[min(2,t-T)],T);cv2.fillPoly(m,[np.round(H_*16).astype(np.int32)],255,cv2.LINE_AA,4)
        m3=cv2.merge([m]*3);f=cv2.add(cv2.multiply(B,m3,scale=1/255.),cv2.multiply(A,255-m3,scale=1/255.))
    fr=Frame('#000000');c=fr.c;c.drawImage(skia.Image.fromarray(cv2.cvtColor(f,cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType),0,0)
    if t>=LAND[0][0] and not full:                               # its rim, and below the rim a little shade
        CN,_=cv2.findContours(((m>128)*255).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        for q in CN:
            Q=q[:,0,:].astype(float);S=[tuple(a) for a in Q if 700<a[1]<1076 and 3<a[0]<1916]
            if len(S)>40: k0=max(range(len(S)),key=lambda i:abs(S[i][0]-S[i-1][0])+abs(S[i][1]-S[i-1][1]));S=S[k0:]+S[:k0];S=S[::9];seg=[[S[0]]];[(seg[-1].append(b) if abs(a[0]-b[0])+abs(a[1]-b[1])<60 else seg.append([b])) for a,b in zip(S,S[1:])];[(c.drawPath(ribbon([(a,b+12) for a,b in g],[20]*len(g),3),fillp('#0B0A1C',.30)),Pen(c,4.6).stroke(cr(g,False,3),4.8,False,(.05,.05),col=NIGHT.line)) for g in seg if len(g)>5]
    with nlayer(c):
        for T,x0,x1,xc,k in LAND:
            u=t-T
            if -4<=u<0:                                          # comes down as one piece, long from the hurry
                y=(-60,180,430,640)[u+4];w,h=150*k,230*k;[puff(c,xc+dx*w,y+dy*h,r_*w,.16,i,5.,col='#F0ECF4',sh='#CFC6DA') for i,(dx,dy,r_) in enumerate(((.10,-.78,.52),(-.30,-.40,.66),(.36,-.20,.70),(-.34,.24,.76),(.24,.52,.80)))];[dash(c,xc+d*w,y-h-150,xc+d*w,y-h-20,8,'#E6E1F0',.8) for d in(-.7,-.1,.55)]
            elif 0<=u<14:
                for i in range(8): sg=-1 if i%2 else 1;v=1-(1-min(1.,u/9.))**2;puff(c,xc+sg*(120+(300+40*(i//2))*v)*k,770-30*(i//2)*v+34*(i%3),(70+18*(i%3))*k,u/14.,i,5.,col='#F0ECF4',sh='#CFC6DA')
    return fr.arr()
def c1_door(t):
    """t: 0..26. We stand in front of him. He holds quite still. Behind him a gap. In the gap a lamp. Another one. Then something much too wide wants to come through it"""
    import chase as CH
    cam=Cam((2010,205,-1870),(-150,355,-800),1350,-3);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,left=-1500.,z0=-9000.,rug=False,things=(('lamp',160,-260,1.1),('closet',-1150,-240,1.25)));OUT=9
    GX=1066.;gap=lambda z:min(((abs(cam.p(x,0,z)[0]-GX),x) for x in range(-1500,600,10)))[1]        # the gap, in the picture
    if t<OUT-3:                                                  # who's there
        for i,(x,y,r,T) in enumerate(((GX-6,236,40,0),(GX+14,330,33,3))):
            if t>=T: o=(.35,1.1,1.)[min(2,t-T)];P=Pen(c,4.);P.shape(ell(x,y,r*1.12,r*1.12),GU);P.shape(ell(x,y,r*.92,r*.92*o),'#F2C73E');P.fill(ell(x+9,y+7,r*.24,r*.34*o),INK)
    else:
        if t<OUT: X,Z,sx,sy,op,hop=gap(-300.),-300.,(.44,.50,.60)[t-OUT+3],(1.22,1.28,1.20)[t-OUT+3],.0,0.
        else:                                                    # plop. And then three leaps, each one larger
            u=(t-OUT)/17.;L=((0,gap(-520.)-40,-520.),(4,-560.,-700.),(8,-300.,-900.),(12,60.,-1130.),(16,640.,-1430.));i=max(j for j,q in enumerate(L) if t-OUT>=q[0]);f=min(1.,(t-OUT-L[i][0])/3.);n=L[min(4,i+1)];X=L[i][1]+(n[1]-L[i][1])*f;Z=L[i][2]+(n[2]-L[i][2])*f;hop=70*sin(pi*f) if i<4 else 0;sx,sy=((1.30,.78) if t-OUT<2 else (.93,1.10) if .2<f<.9 else (1.12,.90));op=(.10,.25,.60,.75,.95)[i]
        k0=cam.k(X,0,Z);blot(c,cam,X+40,Z-190,470*(1-hop/300.),300,a=.66)
        # what it drags after it, all the way out of the gap
        A=cam.p(X-60,30,Z+80);B=(GX,690.);D=[(A[0],A[1]),(A[0]-150*k0,A[1]+30*k0),((A[0]+B[0])/2+60,(A[1]+B[1])/2+46),(B[0]-50,B[1]+30),(B[0],B[1]-10)];Pen(c,1.).stroke(cr(D,False,8),17.*k0+9,False,col=INK);Pen(c,1.).stroke(cr(D,False,8),17.*k0+1,False,col='#4B4757')
        if t>=OUT: [(lambda q:puff(c,q[0],q[1],66*k0,((t+i*3)%9)/9.,i+t//9))(cam.p(X-190+190*i,40,Z+40)) for i in range(3)]
        c.save()
        if t<OUT: c.clipRect(skia.Rect(GX-84-16*(t-OUT+3),-60,GX+84+16*(t-OUT+3),760))
        with stand(c,cam,X,Z,Y=hop,k=.25,s=1.16): c.scale(sx,sy);mf_(c,t,op=op,lid=.26 if t>=OUT else -.02,look=(.10,.15) if t>=OUT else ((-.5+(t%2)),.3),sw=(-1.,1.)[(t//4)%2]*(t>=OUT+4),pup=1. if t>=OUT else .6)
        c.restore()
        if t<OUT and t%2==0: [dash(c,GX+sg*(132+8*(t-OUT+3)),120+130*i,GX+sg*(180+16*(t-OUT+3)),110+130*i,6,'#FFF1D2',.85) for sg in(-1,1) for i in range(3)]
    sx_=1.8*(1 if t%4<2 else -1)*(t>8);b=dict(turn=.12,sx=.94,mouth='grit',m=.8,look=(.0,.0) if t<6 else (.85,.0) if t<19 else (.0,.05),eye=(1.12,1.12),pup=.8 if t<6 else .55 if t<19 else .40,earN=snap(t,[(0,(-.62,.25,1.10)),(6,(-1.0,-.5,1.05)),(19,(-1.2,-.7,1.0))],.3),earF=snap(t,[(0,(.66,-.2,1.10)),(7,(.95,.6,1.05)),(20,(1.15,.8,1.0))],.3),fN=(-40,0,0.),fF=(40,0,0.),sy=1.03,btn=19.,**CH.ON(7.))
    c.save();c.translate(1440+sx_,1210);c.scale(2.28,2.28);CH.crumbck(c,7,-300,82);fluff(c,0,0,1.,5.6/2.28,1,seed=(t//6)%3,**b);c.restore()
    for i in range(3): v=((t+i*7)%20)/20.;drop(c,1440+[-250,240,205][i]*1.05,640+[40,-20,150][i]+260*v*v,1.7*(1-.4*v))
    lens(c,fr,WARM,.62);return fr.arr()
def c5_noodle(t):
    """t: 0..32. From under the sofa, from the biscuit's side. He holds on to it. The rest of him holds on to him, and gets longer: once, twice, a third time"""
    import chase as CH
    cam=Cam((3640,190,-1640),(2300,285,-820),1130,-4);fr=Frame(WARM.deep);c=fr.c;room(c,cam,WARM,left=-1500.,z0=-9000.,rug=False,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.)))
    g=snap(t,[(0,.10),(10,.52),(20,1.)],.12);w8=(1.,.5,-.3,.1)[min(3,min([t-T for T in(0,10,20) if t>=T]))];X,Z=2130.-330*g,-1130.;sh=4*(1 if t%4<2 else -1)
    monster_front(c,cam,X,Z,t,1.30,op=.95+.08*w8,lid=.12,look=(.30,.25),hop=0,sw=.5*w8,pup=.8)
    M=cam.p(X+30,232,Z-60);HX,HY=1300.+sh-30*g,600.;P=Pen(c,6.)
    # his back end: as wide as he is where it starts, two legs where it ends, and those run
    n=15;sag=30*(1-g);L=[];W=[]
    x0,y0=HX-60,HY+128;x1,y1=M[0]+128,M[1]+6
    for i in range(n): u=i/(n-1.);L.append((x0+(x1-x0)*u,y0+(y1-y0)*u+sag*sin(u*pi)+7*sin(u*10-t*2.)*u));W.append((345-60*g)*(1-u)**1.25+(128-34*g)*u+ (18 if i in(4,8,12) else 0)*(1-g))
    for q in(-1,1):
        a=(t//2)*1.7+(q>0)*pi;kx,ky=x1-40,y1+q*26;fx,fy=M[0]-26+34*cos(a),M[1]+10+q*40+30*sin(a);P.tube([(kx,ky),((kx+fx)/2,(ky+fy)/2-14*q),(fx,fy)],(52,42,36),FU,ends=(False,False));P.shape([(fx+26,fy-20),(fx-6,fy-30),(fx-40,fy-22),(fx-52,fy),(fx-38,fy+20),(fx-4,fy+26),(fx+24,fy+16)],LI)
    P.tube(L,W,FU,ends=(False,True))
    for i in(3,5,7,9,11): h=W[i]*.5;P.line([(L[i][0]+14,L[i][1]-h*.45),(L[i][0]-10,L[i][1]-h*.40),(L[i][0]-22,L[i][1]-h*.05)],4.8,(.3,.5));P.line([(L[i][0]+4,L[i][1]+h*.5),(L[i][0]-16,L[i][1]+h*.45),(L[i][0]-22,L[i][1]+h*.2)],4.4,(.3,.5))
    if w8>.4: [dash(c,x1+260+170*i,y0-190+20*i,x1+100+170*i,y0-200+20*i,8,'#FFF1D2',.8) for i in range(3)]
    k=2.05;c.save();c.translate(HX,HY+250);c.scale(k*(1-.05*g),k*(1+.04*g));bl=t in(8,9,18)
    b=dict(turn=-.05,sx=1.,sy=.98,legs=False,mouth='grit' if t<20 else 'scream',m=1.,look=(-.85,.05) if t<7 else (-.2,.35) if t<13 else (-.85,.05) if t<17 else (0.,.45) if t<20 else (.0,.05),eye=(.05,.05) if bl else (1.1+.15*g,)*2,pup=.45,browa=(.35,-.35),brow=(.02,.02),earN=(-1.35-.1*g,.25,1.05),earF=(1.35+.1*g,.25,1.05),btn=19.,hN=(-8,-96,'fist',.0),hF=(8,-96,'fist',.0),over='n');fluff(c,0,0,1.,5.8/k,1,seed=(t//4)%3,**b);c.restore()
    CX,CY=1400.+sh*.4-14*w8,1030.-24*g;P=Pen(c,6.6)
    for sg in(-1,1): P.tube([(HX+sg*150,HY+120),(HX+sg*310,HY+170-20*g),(CX+sg*250,CY-110)],(50,58,62),FU,ends=(False,False))
    CH.crumbck(c,CX,CY+60,300,.04*w8)
    for sg in(-1,1):
        for i in range(4): a=-pi/2+sg*(.72+i*.20);x,y=CX+cos(a)*286,CY+60+sin(a)*286;P.shape([(x+cos(a+q)*r1-0,y+sin(a+q)*r1) for q,r1 in((0.,34),(1.2,28),(2.2,40),(pi,62),(-2.2,40),(-1.2,28))],FU)
    P=Pen(c,6.);P.shape([(-80,-80,0),(2000,-80,0),(2000,60),(-80,40)],'#7A2C2E')
    for i in range(24): x=-30+i*84;h=120+46*hs(i,3)+(26*sin(t*1.7+i))*.5;lean=-34-22*sin(t*1.9+i*.8);P.shape([(x-34,36,0),(x+34,40,0),(x+16+lean*.6,h*.7),(x+lean,h,0),(x-14+lean*.6,h*.7)],'#C98A4A' if i%2 else '#B87A3E')
    for i in range(12): u=((t*.13+hs(i,91))%1);x0,y0=1900*hs(i,92),300+700*hs(i,93);dash(c,x0+(M[0]-x0)*u,y0+(M[1]-y0)*u,x0+(M[0]-x0)*min(1,u+.12),y0+(M[1]-y0)*min(1,u+.12),6*(1-u)+2,'#FFF1D2',.7)
    lens(c,fr,WARM,.62);return fr.arr()
def m4_stretch(t):
    """t: 0..50. He's as big as a fist. But in the morning, for one second, he goes all the way up to the ceiling. From the floor, where his feet are"""
    from looks_a import denp
    cam=Cam((130,46,-1500),(60,330,-560),1010,-3);fr=Frame(U_.deep);c=fr.c;X,Z=60.,-760.;UPT,CR,DN=9,33,35
    with plane(c,__import__('stage').wallp(cam)):
        for i in range(-14,20): c.drawRect(skia.Rect(i*86,-900,i*86+86,-66),fillp((U_.wall,U_.wall2)[i%2]))
        for i in range(-6,12): x=i*170;c.drawPath(topath(np.array([(x+300,-900),(x+370,-900),(x-60,-66),(x-140,-66)])),fillp('#CC7644',.42))
        c.drawRect(skia.Rect(-1300,-66,1800,0),fillp(U_.base));c.drawRect(skia.Rect(-1300,-70,1800,-62),fillp(INK));c.drawRect(skia.Rect(-1300,-4,1800,2),fillp(INK))
    with plane(c,floorp(cam)):
        for i in range(-12,17): c.drawRect(skia.Rect(i*110,0,i*110+110,1440),fillp((U_.fl,U_.fl2,U_.fl3)[i%3]));c.drawRect(skia.Rect(i*110-3,0,i*110+3,1440),fillp(U_.gap))
        for i in range(10): x=-900+i*250;c.drawPath(topath(np.array([(x+560,0),(x+660,0),(x+70,1440),(x-90,1440)])),fillp('#CC7644',.60))
    # the ceiling of the den is the underside of the sofa: a plank, and springs that hang out of it
    P=Pen(c,6.);cy=150.;hit=t-UPT;jo=(16,-9,5,0)[hit] if 0<=hit<4 else 0
    q=[cam.p(x,560,z) for x,z in((-1100,0),(1500,0),(1500,-1200),(-1100,-1200))];c.drawPath(topath(np.array(q)),fillp('#4A2A2E'));[P.line([cam.p(x,560,0),cam.p(x,560,-1200)],5.,(.1,.1),'#35202A') for x in range(-900,1500,240)]
    for x,k in((-300,1.),(420,.8)):
        a=cam.p(x,560,-600);P.shape(ell(a[0],a[1]+2,44*k,13*k),'#6B4A50');L=[(a[0]+(26 if i%2 else -26)*k,a[1]+i*13*k+jo*(i/8.)) for i in range(11)];P.stroke(cr(L,False,4),8.,False,(.05,.05));P.stroke(cr(L,False,4),3.4,False,(.05,.05),col='#A9A59A')
    # small; small and smaller; all the way up; it trembles; crack; and small again, a little smaller than before
    ph='a' if t<3 else 'b' if t<UPT-2 else 'm' if t<UPT else 'up' if t<CR else 'cr' if t<DN else 'dn'
    if ph=='up': o=(1.10,.96,1.03,1.)[min(3,(t-UPT)//2)];sy,sx=1.72*o,.66/o**.4;tr=(1.5 if t%4<2 else -1.5)*(t>UPT+7)
    else: sy,sx=dict(a=(1.,1.),b=(.74,1.18),m=(1.40,.76),cr=(1.80,.62),dn=(1.,1.))[ph];tr=0.
    if ph=='dn': u=t-DN;sy=(.58,.72,1.06,.96)[min(3,u//2)];sx=(1.34,1.20,.96,1.02)[min(3,u//2)]
    hi=ph in('m','up','cr')
    b=dict(turn=0.,stance=0.,btn=19.,hide='',seed=1);sd=b.pop('seed')
    b.update(sy=sy,sx=sx,mouth='smile' if ph=='a' else 'flat' if ph=='b' else 'grit' if hi else 'smile' if t>=DN+8 else 'o',m=.7,look=(.0,.0) if t<3 else (.0,.3) if t<DN+8 else (.35,-.1),eye=(.05,.05) if hi or t in(DN+13,DN+14) else (.55,.55) if ph=='b' else (1.25,1.25) if DN<=t<DN+7 else (.95,.95),
        earN=(-.35,.3,1.) if ph=='a' else (-1.2,.9,1.) if ph=='b' else (-.42,-.9,.80) if hi else snap(t,[(DN,(-1.7,1.2,1.)),(DN+3,(-.2,.0,1.1)),(DN+6,(-.40,.35,1.))],.2),earF=(.35,.3,1.) if ph=='a' else (1.2,.9,1.) if ph=='b' else (.42,-.9,.80) if hi else snap(t,[(DN,(1.7,1.2,1.)),(DN+3,(.2,.0,1.1)),(DN+6,(.38,.35,1.))],.2),
        hN=(-100,-40,'rest',.2) if ph in 'a' else (-70,-60,'fist',.2) if ph=='b' else (-74,-372,'fist',-.2) if hi else (-118,-30,'rest',.2),hF=(100,-40,'rest',-.2) if ph=='a' else (70,-60,'fist',-.2) if ph=='b' else (74,-372,'fist',.2) if hi else ((118,-30,'rest',-.2) if t<DN+8 else (34,-56+(8 if t%4<2 else 0),'flat',2.7)),eN=.6 if not hi else -.4,eF=-.6 if not hi else .4,fN=(-42,0,0.),fF=(42,0,0.),over='F' if ph=='dn' and t>=DN+8 else '')
    blot(c,cam,X+26,Z,150*(1.15 if sx>1 else .9),84,'#120A12',.5)
    with stand(c,cam,X+tr,Z,k=.05): fluff(c,0,0,1.42,5.,1,seed=sd,**b)
    if 0<=hit<5: [dash(c,960+sg*(330+30*hit)+0,120+26*i,960+sg*(420+46*hit),96+40*i,8,'#FFF1D0') for sg in(-1,1) for i in range(3)]
    for i in range(14):                                          # what comes down when somebody knocks at the ceiling
        u=t-UPT-1-i%4;x_=560+800*hs(i,41);y_=150+5*u+.9*u*u
        if 0<=u<30 and y_<900: lintbit(c,x_,y_,9+7*hs(i,42),u*.2+i,3.,i)
    if ph=='cr': a=cam.p(X,215,Z);[dash(c,a[0]+cos(g)*190,a[1]+sin(g)*110,a[0]+cos(g)*300,a[1]+sin(g)*180,11,'#FFF1D0') for g in(-.5,.1,.6,2.6,3.1,3.7)]
    if DN<=t<DN+9: a=cam.p(X,0,Z-40);[puff(c,a[0]+sg*(150+14*(t-DN)),a[1]-10,34+8*i,(t-DN)/9.,i,4.,col='#C99A72',sh='#8A5E4C') for i,sg in enumerate((-1,1))]
    vignette(c,WARM,.7);return fr.arr()
def a1_floor(t):
    """t: 0..20. The boards, from as near as one can lie on them. Then he lies on them too"""
    from looks_a import denp
    cam=Cam((90,70,-1240),(60,150,-560),1080,2);fr,c=denp(cam);HIT=2;u=t-HIT;X,Z=60.,-790.
    with plane(c,__import__('stage').wallp(cam)):
        for i in range(-14,20): c.drawRect(skia.Rect(i*86,-900,i*86+86,-66),fillp((U_.wall,U_.wall2)[i%2]))
        for i in range(-6,12): x=i*170;c.drawPath(topath(np.array([(x+300,-900),(x+370,-900),(x-60,-66),(x-140,-66)])),fillp('#CC7644',.42))
        c.drawRect(skia.Rect(-1300,-66,1800,0),fillp(U_.base));c.drawRect(skia.Rect(-1300,-70,1800,-62),fillp(INK));c.drawRect(skia.Rect(-1300,-4,1800,2),fillp(INK))
    B_=lambda x,y,q:(*cam.p(x,y,-q),0);P=Pen(c,6.);P.shape([B_(-560,0,520),B_(-190,0,520),B_(-190,90,520),B_(-560,90,520)],'#A8763E');P.shape([B_(-190,0,150),B_(-190,0,520),B_(-190,90,520),B_(-190,90,150)],'#8A5A30');P.shape([B_(-560,90,520),B_(-190,90,520),B_(-190,116,470),B_(-560,120,470)],'#7C8FA8')
    b_=cam.p(330,86,-560);k_=cam.k(330,86,-560);blot(c,cam,350,-560,110,60,'#120A12',.5);__import__('chase').crumbck(c,b_[0],b_[1]+(0,-22,-9,0)[min(3,max(0,u))]*(u>=0),92*k_,.10)
    if u<0:                                                      # he comes down like a pillow
        a=cam.p(X,(330,120)[t],Z);blot(c,cam,X,Z,150,70,'#120A12',.4);k=cam.k(X,0,Z);c.save();c.translate(a[0],a[1]);c.scale(k*1.5,k*1.5);fluff(c,0,0,1.,5./(k*1.5),1,seed=1,btn=0,hide='',turn=0.,stance=0.,mouth='flat',look=(0,.6),eye=(.6,.6),sy=1.16,sx=.88,earN=(-.10,-.2,1.15),earF=(.10,-.2,1.15),hN=(-120,-150,'open',0.),hF=(120,-150,'open',0.),fN=(-40,6,0.),fF=(40,6,0.));c.restore()
    else:
        sy=(.38,.50,.44,.46)[min(3,u//2)];sx=(1.66,1.46,1.55,1.52)[min(3,u//2)];blot(c,cam,X,Z-20,330,90,'#120A12',.55)
        one=snap(t,[(0,0.),(HIT+9,.62),(HIT+15,.40)],.1);lk=(.0,.7) if u<13 else (.75,.35)
        with stand(c,cam,X,Z,k=.05): fluff(c,0,0,1.55,5.4,1,seed=1,btn=0,hide='',turn=0.,stance=0.,mouth='flat',m=.8,look=lk,eye=(.05,max(.05,one)),sy=sy,sx=sx,earN=snap(t,[(HIT,(-.9,-.5,1.15)),(HIT+3,(-1.62,.25,1.08))],.12),earF=snap(t,[(HIT,(.5,-.6,1.2)),(HIT+5,(1.62,.25,1.08))],.12),hN=(-128,-14,'rest',.2),hF=(128,-14,'rest',-.2),fN=(-70,2,.4),fF=(70,2,-.4),cap=(0,-26 if u<2 else 0,0.))
        if u<11: [(lambda a:puff(c,a[0]+sg*(20*u+40*i),a[1]-14-8*i,(62-12*i)*1.2,u/11.,i+(sg>0)*3,5.,col='#C99A72',sh='#8A5E4C'))(cam.p(X+sg*250,0,Z-30)) for sg in(-1,1) for i in range(2)]
    for i in range(9):                                           # crumbs lie here since yesterday. They hop
        x,z=-250+640*hs(i,71),-900-190*hs(i,72);k=cam.k(x,0,z);h=max(0.,(46+40*hs(i,73))*4*(u/7.)*(1-u/7.)) if 0<=u<7 else 0.;a=cam.p(x,h,z)
        if i%3==0: lintbit(c,a[0],a[1]-8*k,15*k,i+h*.05,4.,i);continue
        P=Pen(c,5.);r=13*k*(.7+.6*hs(i,74));P.shape([(a[0]+(1+.28*(j%2)+.2*hs(i,j))*r*cos(j*.9+i+h*.05),a[1]-7*k+(1+.28*(j%2)+.2*hs(i,j))*r*.8*sin(j*.9+i+h*.05),0) for j in range(7)],'#C08B4F');P.fill(ell(a[0]-r*.2,a[1]-7*k-r*.1,r*.24,r*.18),'#5A3A2C')
    vignette(c,WARM,.7);return fr.arr()
def a3_hole(t):
    """t: 0..40. From where the button was. Somebody comes and closes the shutters. Very nice, but they don't hold"""
    from looks_a import denp
    from morning import cork_
    from fluff2 import FUD,hand
    cam=Cam((60,190,-700),(560,150,-430),760,-4);fr,c=denp(cam,bed=False);BX,BY=985.,520.;ON,GO,OFF=8,16,27
    # his room, sideways; the fringe with the evening in it; the biscuit
    [c.drawPath(topath(np.array([(1130+i*120,-20),(1236+i*120,-20),(1210+i*120+10*sin(i),700),(1150+i*120,650+60*(i%2))])),fillp(('#8E4A3C','#B5653F')[i%2])) for i in range(8)];__import__('chase').crumbck(c,560,600,150,.1)
    c.drawRect(skia.Rect(0,0,1920,1080),fillp('#2A1420',.30))
    # what comes: from far on the right, too high, then straight at us
    if t<ON: x,y,s_,ro=[snap(t,L,.12) for L in([(0,1500.),(3,1180.),(ON-2,1010.)],[(0,980.),(3,330.),(ON-2,470.)],[(0,2.4),(3,4.2),(ON-2,7.6)],[(0,.9),(3,-.35),(ON-2,-.05)])]
    elif t<OFF: d=t-GO;sl=snap(t,[(0,0.),(GO+3,.06),(GO+7,.15),(OFF-1,.40)],.06);x,y,s_,ro=BX+(4 if t in(ON+3,ON+6) else 0),BY+10+640*sl*.55,11.4+(.5 if t in(ON,ON+3,ON+6) else 0),.05+sl*.6
    else: u=t-OFF;x,y,s_,ro=BX+20*u,BY+240+70*u+22*u*u,10.-.9*u,.4+.5*u
    if t<GO+4:                                                   # the hand behind it
        if t<GO: q=(x+30*s_*.5,y+6*s_);P=Pen(c,7.);P.tube([(1750,1240),(1480+(x-960)*.3,880),(q[0]+12*s_,q[1]+10*s_)],(150,120,20*s_*.5),FU,ends=(False,False)) if t<ON else None
        else: u=t-GO;P=Pen(c,7.);P.tube([(1750+60*u,1240),(1600+70*u,980+40*u),(1500+110*u,800+90*u)],(150,120,90),FU,ends=(False,False));hand(P,1490+110*u,780+90*u,-2.1,'open',1,4.6,FU)
    if t<OFF+7: c.save();c.translate(x,y);c.scale(s_,s_);cork_(c,0,0,ro,1.,7./s_);t<ON and hand(Pen(c,7./s_),19,22,-2.3,'fist',1,.62,FU);t>=ON and t<OFF and c.drawRect(skia.Rect(-60,-60,60,60),fillp('#1A0C16',.0));c.restore()
    if t>=OFF+5:                                                 # is it still in? A finger looks
        fy=snap(t,[(OFF+5,1240.),(OFF+7,640.),(OFF+10,560.)],.1);fx=BX+30+(26 if t%6<3 else -26)*(t>=OFF+8);P=Pen(c,8.);P.tube([(fx+330,1500),(fx+150,fy+420),(fx+40,fy+190)],(190,170,140),FU,ends=(False,False));hand(P,fx+44,fy+200,-pi/2-.2,'point',-1,4.6,FU)
    # it's dark in here as long as something is in the door
    dk_=1. if ON<=t<OFF else .0
    # the rim: fur from the inside
    A=np.linspace(0,2*pi,46,endpoint=False);R=lambda a,i:(BX+(452+(-58 if i in(3,11,12,20,29,37) else 34*hs(i,87)*(1 if i%2 else -.4))+16*sin(3*a))*cos(a),BY+(392+(-52 if i in(3,11,12,20,29,37) else 32*hs(i,88)*(1 if i%2 else -.4))+14*sin(2*a+1))*sin(a));H=[(*R(a,i),0) if i in(3,11,20,29,37) else R(a,i) for i,a in enumerate(A)]
    rim=skia.Path();rim.addRect(skia.Rect(-60,-60,1980,1140));q=skia.Op(rim,topath(cr(H,True,5)),skia.kDifference_PathOp);c.drawPath(q,fillp('#5A4A82' if not dk_ else '#40335F'));Pen(c,9.,None,2).stroke(cr(H,True,5),10.,True)
    P=Pen(c,6.)
    for i in range(40): a=hs(i,81)*2*pi;r=1.16+.75*hs(i,82);P.line([(BX+470*r*cos(a),BY+405*r*sin(a)),(BX+470*(r+.05)*cos(a+.04),BY+405*(r+.05)*sin(a+.04)),(BX+470*(r+.10)*cos(a+.02),BY+405*(r+.10)*sin(a+.02))],6.,(.2,.6),'#3A2D58')
    if dk_:                                                      # light only through the crack, and the crack gets larger
        c.drawPath(topath(cr(H,True,5)),fillp('#160A14',.42))
    # the two threads
    for sg in(-1,1):
        sw=(26*math.exp(-(t-OFF)*.2)*sin((t-OFF)*1.1) if t>=OFF else 0)
        L=[(BX+sg*46,BY-392),(BX+sg*70+sw*.4,BY-230),(BX+sg*52+sw,BY-90),(BX+sg*84+sw*1.4,BY+20)] if not dk_ else [(BX+sg*46,BY-392),(BX+sg*150,BY-330),(BX+sg*330,BY-250),(BX+sg*372,BY-120)]
        X=cr(L,False);P.stroke(X,30.,False,(0,.1));P.stroke(X,17.,False,(0,.1),col='#D9AE57')
    if t in(ON,ON+1): [dash(c,BX+cos(a)*(500),BY+sin(a)*430,BX+cos(a)*620,BY+sin(a)*540,13,'#F6E3B0') for a in np.linspace(.3,2*pi+.3,9)[:-1]]
    vignette(c,WARM,.6);return fr.arr()
def l9_top(t):
    """t: 0..28. What he sees, the one who lives upstairs: his own hand, and lint. One corner of it is so nice and soft"""
    import light as LI_,human as HU
    from above import fuzz
    fr=Frame(SNC);c=fr.c;ZO=1.62;GR,LT,SL=8,14,20;c.save();c.translate(960,540);c.rotate(-5);c.scale(ZO,ZO);c.translate(-700,-600);SD='#4A4460'
    c.drawPath(topath(np.array([(-100,-300),(700,-300),(1500,1400),(500,1400)])),fillp('#EFEBF6',.6))
    for i in range(14): y=-60+i*92;X=[(x,y+24*sin(x*.0046+i*1.7)+11*sin(x*.011+i*.9)) for x in np.linspace(-120,2040,44)];a,b=int(3+22*hs(i,5)),int(16+20*hs(i,6));Pen(c,3.6/ZO*1.5).stroke(np.array(X[a:a+b]),3.6,False,(.3,.4),col=NIGHT.line)
    LX_,LY_=600.,620.;up=snap(t,[(0,0.),(LT,.55),(LT+3,1.),(SL,0.)],.14);op=snap(t,[(0,0.),(SL+2,1.)],.1);c.drawPath(topath(cr([(LX_+250*cos(a)+18,LY_+112*sin(a)+24) for a in np.linspace(0,2*pi,12,endpoint=False)],True,6)),fillp(SD,.42))
    tip=(LX_+300+40*up,LY_-70-150*up)
    with nlayer(c):
        P=Pen(c,4.6);c.save();c.translate(LX_+20,LY_);c.rotate(-6)
        # the ear he lies on, and the one that sticks out
        P.shape([(-60,40),(-150,96),(-236,128),(-268,150,0),(-214,84),(-140,30)],FU);c.restore()
        a0=(LX_+120,LY_-34);m=((a0[0]+tip[0])/2+30*up,(a0[1]+tip[1])/2+44*up);wd=44;d=np.array([tip[0]-a0[0],tip[1]-a0[1]],float);d/=np.hypot(*d);n=np.array([-d[1],d[0]]);q=lambda p,k:(p[0]+n[0]*k,p[1]+n[1]*k);P.shape([q(a0,-wd*.7),q(m,-wd),(tip[0],tip[1],0),q(m,wd),q(a0,wd*.7)],FU);P.fill([q(a0,-wd*.3),q(m,-wd*.5),(tip[0]-d[0]*30,tip[1]-d[1]*30),q(m,wd*.5),q(a0,wd*.3)],FUD)
        c.save();c.translate(LX_+20,LY_);c.rotate(-6);fuzz(P,0,0,205,96,15,3,(1,3,5,8,10,13),FU,.24);[P.line(L,4.2,(.4,.5)) for L in([(-110,-20),(-92,-10),(-90,10)],[(-20,30),(0,38),(8,56)],[(110,10),(126,20),(124,38)])]
        if op>.05: E=P.shape(ell(-30,-16,46,46*op),'#FBF6EA');P.clip(E,lambda:P.fill(ell(-30+16,-26,15,17),INK));P.line([(-72,-20-32*op),(-30,-30-36*op),(14,-20-32*op)],4.6,(.2,.3))
        else: P.line([(-70,-16),(-30,-4),(10,-16)],4.6,(.2,.3))
        c.restore();x,y=LX_-250,LY_+92;fuzz(Pen(c,4.2),x,y,60,46,10,5,(1,4,7),FU,.3);P=Pen(c,4.2);P.shape(ell(x+6,y+4,30,22),'#D0A24A');P.stroke(cr(ell(x+6,y+4,22,15),True),3.,True,col='#8E6528');[P.fill(ell(x+6+q_,y+4,4,4.4),'#4A2F1A') for q_ in(-8,8)]
        for x,y in((940,430),(330,360),(1010,880)): P.shape(ell(x,y,34,30),'#C98A4A');P.stroke(cr(ell(x,y,23,20),True),3.4,True)
    c.restore();f=LI_.lit_(fr.arr(),[np.array([(-60,-60),(1980,-60),(1980,1140),(-60,1140)])],[],1.,[])
    # the hand, from above and from the right: down; takes hold; weighs it; lint. Lets go
    M=c.getTotalMatrix();ca=math.radians(-5);tp=lambda p:(960+ZO*((p[0]-700)*cos(ca)-(p[1]-600)*sin(ca)),540+ZO*((p[0]-700)*sin(ca)+(p[1]-600)*cos(ca)));T_=tp(tip);T0=tp((LX_+300,LY_-70))
    if t<GR: hx,hy=[snap(t,L,.10) for L in([(0,T0[0]+260),(3,T0[0]+60),(GR-2,T0[0])],[(0,T0[1]-330),(3,T0[1]-90),(GR-2,T0[1])])];pn=(.10,.35,.8,1.)[min(3,max(0,t-GR+4))]
    elif t<SL: hx,hy=T_;pn=1.
    else: hx,hy=[snap(t,L,.10) for L in([(SL,T_[0]+30),(SL+3,T0[0]+190)],[(SL,T_[1]-20),(SL+3,T0[1]-190)])];pn=(.5,.2)[min(1,t-SL)]
    def him(c):
        lf=60 if t<GR else 40+90*up;c.drawPath(topath(cr([(hx+150+lf+230*cos(a),hy-60+lf+120*sin(a)) for a in np.linspace(0,2*pi,16,endpoint=False)],True,5)),fillp('#5A3A2C',.26));c.save();c.translate(hx,hy);c.rotate(52);c.translate(-hx,-hy);HU.handdown(c,hx,hy,1.9,pn,1.,w=6.,tilt=.0);c.restore()
    f=LI_.over(f,(960,540,1.),him).arr();fr=Frame('#000000');c=fr.c;c.drawImage(skia.Image.fromarray(cv2.cvtColor(f,cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType),0,0)
    if SL<=t<SL+5: a=T0;[dash(c,a[0]+cos(g)*60,a[1]+sin(g)*60,a[0]+cos(g)*(120+10*(t-SL)),a[1]+sin(g)*(120+10*(t-SL)),8,'#FFF8E4') for g in(.4,1.2,2.,2.8)]
    nvig(c,.35);return fr.arr()
def d3_above(t):
    """t: 0..26. Two of them, and one wants to run there and one wants to run there. From straight above one sees who is right: nobody"""
    from dawn import dw
    from above import fuzz
    fr=Frame(SNC);c=fr.c;c.save();c.translate(960,540);c.rotate(5);c.scale(1.18,1.18);c.translate(-960,-540);SD='#4A4460'
    c.drawPath(topath(np.array([(200,-300),(1000,-300),(1800,1400),(900,1400)])),fillp('#EFEBF6',.6))
    for i in range(14): y=-60+i*92;X=[(x,y+24*sin(x*.0046+i*1.3)+11*sin(x*.011+i*.7)) for x in np.linspace(-120,2040,44)];a,b=int(3+22*hs(i,55)),int(16+20*hs(i,56));Pen(c,3.6).stroke(np.array(X[a:a+b]),3.6,False,(.3,.4),col=NIGHT.line)
    GO_,ST,BK,TU,EN=7,11,16,18,23
    x=snap(t,[(0,1090.),(GO_-2,1070.),(GO_,1230.),(GO_+2,1390.),(BK,1130.)],.08);mx=snap(t,[(0,840.),(GO_-2,850.),(GO_,760.),(GO_+2,650.),(BK,650.),(TU+1,760.),(EN,880.)],.08);y=560.
    ST_=GO_<=t<ST or BK<=t<BK+2
    # what stays where they ran
    for i,(px,T,k) in enumerate(((1150,GO_+1,1.),(1260,GO_+2,1.),(1340,GO_+3,1.),(800,GO_+1,.5),(740,GO_+2,.5),(690,GO_+3,.5))):
        if t>=T:
            for sg in(-1,1): c.drawPath(topath(np.array(ell(px+20*k*sg,y+44*sg*k,24*k,15*k),float)),fillp(SD,.34))
            t<T+9 and puff(c,px,y+(70 if i%2 else -60)*k,(40+20*k),(t-T)/9.,i,4.4,col='#F0ECF4',sh='#CFC6DA')
    with nlayer(c):
        # he: faces right; looks back; comes; turns the other one round; right
        back=ST+1<=t<TU+5;w_=5.2;rot=0. if not back else (.0 if t<ST+3 else pi) ;cr_=1.06 if t<GO_ or t>=EN else .94
        c.drawPath(topath(cr([(x+150*cos(a)+16,y+118*sin(a)+26) for a in np.linspace(0,2*pi,12,endpoint=False)],True,6)),fillp(SD,.42));c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale((1.12 if ST_ else 1.),(.92 if ST_ else 1.));P=Pen(c,w_)
        fst=(t%2)*2-1 if ST_ else 0
        [P.shape([(70+30*sg*fst,sg*44-20),(118+30*sg*fst,sg*44-22),(134+30*sg*fst,sg*44),(118+30*sg*fst,sg*44+22),(70+30*sg*fst,sg*44+20)],LI) for sg in(-1,1)]
        if t<GO_ or t>=EN: P.tube([(40,-88),(110,-118),(178,-96)],(38,32,28),FU);P.tube([(-20,92),(-90,116),(-130,96)],(38,32,28),FU)
        elif TU<=t<TU+5: P.tube([(40,-80),(140,-70),(212,-26)],(38,32,28),FU);P.tube([(40,80),(130,60),(176,30)],(38,32,28),FU)
        else: P.tube([(30,-88),(86,-108),(104,-70)],(38,32,28),FU);P.tube([(30,88),(86,108),(104,70)],(38,32,28),FU)
        fuzz(P,0,0,126*cr_,112,13,3,(5,7,9),FU,.2)
        # one ear, laid back by the wind of it; and the other one, where it was put: at the side
        E=lambda an,l_,wd,ox,oy:(lambda q:(P.shape([q(0,-wd*.6),q(l_*.45,-wd),(*q(l_,0),0),q(l_*.45,wd),q(0,wd*.6)],FU),P.fill([q(l_*.16,-wd*.35),q(l_*.45,-wd*.55),q(l_*.86,0),q(l_*.45,wd*.55),q(l_*.16,wd*.35)],FUD)))(lambda r,o:(ox+cos(an)*r-sin(an)*o,oy+sin(an)*r+cos(an)*o))
        ea=pi-.25 if ST_ else (-2.5 if t<ST else -1.9 if t<BK else -2.3);E(ea,200,36,-10,-34);E(1.9 if not ST_ else 2.5,150,30,-16,84)
        # his eyes, from above: two domes at the front
        [P.shape(ell(78,sg*34,30,33),'#FBF6EA') for sg in(-1,1)];[P.fill(ell(94,sg*34,11,13),INK) for sg in(-1,1)];P.shape(ell(112,0,14,16),'#5B4468')
        [P.line(L,4.2,(.4,.5)) for L in([(-60,-20),(-48,-8),(-50,8)],[(-20,40),(-6,46),(-2,60)])];c.restore()
        # Button: faces left, and is quite sure of it
        mr=pi if t<TU+1 else (pi*.62,pi*.22,-.12,0.)[min(3,t-TU-1)];mu=1.+(.22 if TU<=t<EN-1 else 0.);my=y+(-16 if TU<=t<EN-1 else 0)
        c.drawPath(topath(np.array(ell(mx+14,y+22,64,52),float)),fillp(SD,.42));c.save();c.translate(mx,my);c.rotate(math.degrees(mr));c.scale(mu*(1.14 if GO_<=t<ST else 1.),mu);P=Pen(c,4.8)
        fst=(t%2)*2-1 if GO_<=t<ST or TU<=t<EN-1 else 0
        [P.shape(ell(44+16*sg*fst,sg*24,17,11),LI) for sg in(-1,1)];fuzz(P,0,0,62,54,11,5,(4,5,7),FU,.3);P.shape([(-30,-12),(-70,-16),(-104,-2,0),(-70,12),(-30,12)],FU);P.shape(ell(50,0,17,40),'#D0A24A');P.shape(ell(56,0,13,33),'#E0B45C',3.2);[P.fill(ell(60,q_,4.4,5),'#4A2F1A') for q_ in(-11,11)];c.restore()
        for px,py in((330,300),(1560,260),(1180,900),(520,860)): P=Pen(c,5.);P.shape(ell(px,py,34,30),'#C98A4A');P.stroke(cr(ell(px,py,23,20),True),3.4,True)
    if GO_<=t<GO_+4: [dash(c,x-190-20*i,y-60+60*i,x-330-40*i,y-60+60*i,8,'#F6F2FA') for i in range(3)];[dash(c,mx+90+14*i,y-30+30*i,mx+190+20*i,y-30+30*i,6,'#F6F2FA') for i in range(3)]
    if ST+1<=t<ST+4: [dash(c,x+cos(a)*180,y+sin(a)*150,x+cos(a)*230,y+sin(a)*196,8,'#FFF1D2') for a in(2.7,3.14,3.6)]
    if EN-1<=t<EN+3: [dash(c,mx+cos(a)*96,y+sin(a)*84,mx+cos(a)*140,y+sin(a)*122,7,'#FFF1D2') for a in np.linspace(.4,6.3,8)]
    c.restore();nvig(c,.45);return dw(fr.arr())
def d7_float(t):
    """t: 0..30. The picture from the evening the button went: from behind him, up to the one place on the wall. Something goes there. By itself, and yawning"""
    import dawn as DA,chase as CH
    cam=(DA.MX_-40,DA.MY_-70,2.15);w=DA.lwz(cam);th=tuple(k for k in DA.ALL if k not in('thimble','marble'));fr,c,PL=DA.den(t,cam,things=th,cap_=False);DA.outline(c,'cap',*DA.CAPX,0,1.10)
    # up in five goes: a yawn, a lift; a yawn, a lift
    k=snap(t,[(0,0.),(6,.26),(12,.52),(18,.78),(25,1.)],.08);mx=DA.MX_+150*max(0.,1-k)**1.3;my=DA.MY_+240*(1-k);y_=max([0]+[(.4,1.,.8,.3)[t-a] for a in(2,8,14,20) if 0<=t-a<4])
    MS=DA.MS*(1.+.10*(1-k));shy=.10*(1-2*((t//6)%2))
    mote(c,mx,my,MS,w*.9,1 if k<.5 else -1,seed=2,eye=(.5-.42*y_,)*2 if t<25 else (.3,.3),look=(0,-.3),tuft=(.25-.3*y_,.7,1.+.1*y_),hN=(-28,-22-26*y_),hF=(30,-22-14*y_),lean=shy,rot=shy,sy=1+.12*y_-.10*(t in(6,12,18,25)),fN=(-14,6),fF=(16,8))
    [dash(c,mx+q*26,my+34,mx+q*28,my+62,4,'#F6E3B0',.8) for q in(-1,0,1)] if t in(6,7,12,13,18,19,25,26) else None
    # he looks after it. The ear that's left goes up with it
    CH.fback(c,cam[0]-170,cam[1]+478-10*(t>=12),1.75,w*1.1,0,cook=False,broken=True,still=-.30+snap(t,[(0,.55),(6,.42),(12,.24),(18,.10),(25,-.06)],.2),arms=lambda sg:((sg*92,-34),sg*.3,'rest'))
    fr.end();vignette(c,WARM,.6);return fr.arr()
HILLC,HILLD,HILLL='#C39797','#8E6A84','#DDB2A2'
def crest_(c,y,seed=1,w=8.):
    """the top of the hill, as near as somebody who is buried in it"""
    L=[(x,y+26*sin(x*.0042+seed)+12*sin(x*.011+2*seed)) for x in np.linspace(-80,2000,30)];c.drawPath(topath(np.vstack([cr(L,False,3),[(2000,1200),(-80,1200)]])),fillp(HILLC));B=cr([(a,b+34) for a,b in L],False,3);c.drawPath(topath(np.vstack([B,[(2000,1200),(-80,1200)]])),fillp('#AE8290'));Pen(c,w).stroke(cr(L,False,3),w,False,(.02,.02))
    for i in range(16): x,yy=1920*hs(i,seed+3),y+90+(1000-y)*hs(i,seed+4);Pen(c,5.).stroke(cr([(x-26,yy+8),(x,yy-8),(x+28,yy+6)],False,4),5.,False,(.3,.3),col='#6E4C62',a=.7)
    return lambda x:y+26*sin(x*.0042+seed)+12*sin(x*.011+2*seed)
def rim_(c,x,y,r,glow=0.):
    """a button from behind, stuck in the dust. As large as a door"""
    P=Pen(c,9.,None,2);c.save();c.translate(x,y);c.rotate(-9);c.scale(.94,1.);P.shape(ell(16,6,r,r,40),'#8E6528');P.shape(ell(0,0,r,r,40),'#D0A24A');P.stroke(cr(ell(0,0,r*.80,r*.80,36),True),7.,True,col='#8E6528');P.stroke(cr(ell(0,0,r*.76,r*.76,36),True),4.,True,col='#F0CB6A');[c.drawPath(topath(np.array([(q*r*.2+cos(a)*r*.10,-r*.12+sin(a)*r*.12) for a in np.linspace(0,2*pi,14)])),fillp('#4A2F1A')) for q in(-1,1)];P.line([(-r*.80,-r*.46),(-r*.52,-r*.76),(-r*.20,-r*.90)],11.,(.4,.4),'#FBE9A8');c.restore()
def glow_(c,x,y,r,a=.34): c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),r,[C('#F6D27A',a),C('#F6D27A',a*.5),C('#F6D27A',0.)],[0,.45,1.])))
def pile_(c,x,y,w=8.):
    """the dust it's stuck in, in front of it"""
    L=[(x-420,y+230),(x-330,y+96),(x-230,y+30),(x-120,y+52),(x-20,y-6),(x+110,y+34),(x+230,y-20),(x+330,y+70),(x+440,y+230)];c.drawPath(topath(np.vstack([cr(L,False,5),[(x+440,1200),(x-420,1200)]])),fillp('#B98C95'));Pen(c,w).stroke(cr(L,False,5),w,False,(.1,.1));[Pen(c,5.).stroke(cr([(x+a-24,y+b+8),(x+a,y+b-6),(x+a+26,y+b+6)],False,4),5.,False,(.3,.3),col='#6E4C62') for a,b in((-180,120),(40,90),(200,130),(-40,170))]
def rimback_(cam=(820,-560,1.45)):
    """the belly, seen from the hill: only wall, light and the glove"""
    import inside as IN
    return IN.begin(cam,0,king_=False)
def i5_crest(t):
    """t: 0..24. From behind the thing that glitters. Something comes flying, there's a smack on the other side of the hill, and then ten fingers"""
    import inside as IN
    fr,c=rimback_();fr.end();HIT=6;glow_(c,1330,760,760,.40 if t>=HIT+11 else .24)
    if t<HIT:                                                    # three drawings, each twice as large as the one before
        x,y,s_=((300,250,.55),(430,330,1.05),(640,560,2.2))[t//2];c.save();c.translate(x,y);c.rotate((-24,-12,4)[t//2]);c.scale(s_,s_);fluff(c,0,100,1.,5./s_,1,seed=t//2,btn=0,hide='c',turn=.2,mouth='scream',m=1.,look=(.3,.3),eye=(1.25,1.25),pup=.5,sy=1.05,sx=.80,hN=(-120,-180,'open',-.3),hF=(130,-190,'open',.3),eN=-.6,eF=.6,earN=(-1.3,-.4,1.15),earF=(-.9,-.4,1.15),fN=(-60,20,-.6),fF=(50,24,-.4));c.restore();[dash(c,x-160*s_-60*i,y-90+70*i,x-330*s_-60*i,y-150+70*i,8,'#F6E3B0',.8) for i in range(3)]
    u=t-HIT;e=0.
    if u>=0:                                                     # ears: up from the smack, down, gone; and at last the rest of him
        eh=snap(t,[(HIT,1.),(HIT+3,.55),(HIT+6,.0),(HIT+11,.62),(HIT+14,1.)],.08);e=snap(t,[(HIT,0.),(HIT+11,.70),(HIT+14,1.)],.10)
        c.save();c.translate(690,672+330*(1-e));k=2.5;c.scale(k,k)
        if e>.02: fluff(c,0,100,1.,6./k,1,seed=1,btn=0,hide='c',turn=.12,mouth='smile' if t>=HIT+14 else 'grit',m=.8,look=(.75,.10) if t>=HIT+13 else (0.,-.2),eye=(1.22,1.22) if t>=HIT+14 else (.62,.62),pup=.9,sy=1.,sx=.80,earN=(-.30-.9*(1-e),.2,1.05),earF=(.24+.9*(1-e),.2,1.05),hN=(-96,-60,'rest',.1),hF=(96,-60,'rest',-.1))
        else:
            for sg in(-1,1): h=150*eh;P=Pen(c,6./k);P.shape([(sg*22,60),(sg*(34+10*(1-eh)),-h*.6),(sg*(58+50*(1-eh)),-h-14,0),(sg*(76+20*(1-eh)),-h*.4),(sg*66,60)],FU);P.fill([(sg*36,40),(sg*44,-h*.5),(sg*(58+40*(1-eh)),-h),(sg*(68+14*(1-eh)),-h*.3),(sg*58,40)],PK)
        c.restore()
    if u in(0,1,2): [dash(c,690+cos(a)*300,690+sin(a)*230,690+cos(a)*(430+40*u),690+sin(a)*(330+34*u),12,'#FFF1D0') for a in(-2.7,-2.2,-1.6,-1.0,-.5)]
    if 0<=u<11: [puff(c,690+sg*(230+30*u+60*i),690-14*u*(i%2)-10*i,96-14*i,u/11.,i+3*(sg>0),5.4,col='#C9A7A6',sh='#94707F') for sg in(-1,1) for i in range(2)]
    y_=crest_(c,745);rim_(c,1360,900,300);pile_(c,1370,985)
    if u>=0:                                                     # and they hold on
        P=Pen(c,7.)
        for sg in(-1,1):
            dg=8*((t//2)%2) if HIT+4<=t<HIT+11 else 0;hx=690+sg*270;hy=y_(hx)-6+dg
            for i in range(4): x=hx+(i-1.5)*44;P.shape([(x-22,hy-30),(x-14,hy-52),(x+10,hy-54),(x+22,hy-32),(x+22,hy+52+8*(i%2)),(x,hy+72+8*(i%2)),(x-20,hy+54)],FU)
            P.shape([(hx-96,hy-14),(hx-60,hy-44),(hx+60,hy-46),(hx+96,hy-14)],FU,line=False)
            [P.line([(hx+(i-1.5)*44,hy+84+8*(i%2)),(hx+(i-1.5)*44+4,hy+104+10*(i%2)+3*dg)],5.,(.1,.6),'#6E4C62') for i in range(4)]
    if t<HIT and t%4<2 or t>=HIT+14: k=1.+.3*(t%2);[dash(c,1180+cos(a)*20,640+sin(a)*20,1180+cos(a)*90*k,640+sin(a)*90*k,12,'#FFF8E4') for a in(0.,pi/2,pi,-pi/2)]
    vignette(c,WARM,.62);return fr.arr()
def i6_rim(t):
    """t: 0..20. The same place. He has his hand on it already. One look over there, one look at us: does this belong to anybody?"""
    fr,c=rimback_();fr.end();k=2.75
    lk=(-1.,.05) if t<7 else (0.,.05) if t<14 else (.62,.55);tr=-.55 if t<7 else .0 if t<14 else .35;pt=max([0]+[(1.,.5)[t-a] for a in(14,17) if 0<=t-a<2])
    glow_(c,1330,760,820,.42);c.save();c.translate(700,664);c.scale(k,k)
    fluff(c,0,80,1.,6.2/k,1,seed=1,btn=0,hide='c',turn=tr,mouth='flat' if t<14 else 'smile',m=.7,look=lk,eye=(.05,.05) if t in(6,13,14) else (1.08,1.08),pup=.9,sy=1.03 if t<14 else .97,sx=.80,lean=(-.04,.0,.10)[(t>=7)+(t>=14)],earN=snap(t,[(0,(-.95,.2,1.05)),(7,(-.22,.1,1.12)),(14,(-.62,.6,1.))],.2),earF=snap(t,[(0,(-.35,.2,1.05)),(7,(.20,.1,1.12)),(14,(.30,.5,1.))],.2),hN=(-96,-40,'rest',.1),hF=(96,-60,'rest',-.1));c.restore()
    crest_(c,745);rim_(c,1360,900,300);pile_(c,1370,985)
    # the hand. For somebody who is as large as a button it's quite a hand
    hx,hy=1250.,640.+20*pt;P=Pen(c,8.);P.tube([(890,700),(1010,520-10*pt),(hx-96,hy-64)],(92,102,112),FU,ends=(False,False))
    P.shape([(hx-150,hy-70),(hx-110,hy-128),(hx+20,hy-140),(hx+110,hy-96),(hx+120,hy-20),(hx-120,hy-4)],FU)
    for i in range(4): x=hx-84+i*66;ln=(120,150,142,104)[i];P.shape([(x-34,hy-60),(x-36,hy+ln*.6),(x-14,hy+ln),(x+18,hy+ln-4),(x+34,hy+ln*.6),(x+34,hy-60)],FU);P.fill([(x-29,hy-70),(x-29,hy-40),(x+29,hy-40),(x+29,hy-70)],FU)
    P.line([(hx-120,hy-84),(hx-60,hy-108),(hx+20,hy-112)],6.,(.4,.4),'#7A689F')
    vignette(c,WARM,.62);return fr.arr()
def e1_up(t):
    """t: 0..22. Far above, where the way out is. He has landed, and that was a seesaw: here comes the other one. It stops in front of us, as things do that have been thrown. It has time for one look round. Then it has no more time"""
    from above import GR,GRL,fuzz,pool
    from angles import fluff_top
    fr=Frame('#000000');c=fr.c;c.drawRect(skia.Rect(0,0,1920,1080),fillp(GR));c.save();c.translate(960,560);c.rotate(-6);c.scale(.60,.60);SD='#3E1F33'
    for i in range(14): X=[(-1900+j*420,-1200+i*190+52*sin(i*1.7+j*1.3)) for j in range(10)];S=cr(X,False,8);c.drawPath(topath(np.vstack([S,(S+np.array([10,48]))[::-1]])),fillp(GRL,.5))
    pool(c,1.);P=Pen(c,8.)
    G_=[(-820,420,0),(-790,120),(-812,-60),(-770,-96),(-724,-60),(-700,60),(-690,-170),(-650,-220),(-602,-176),(-596,50),(-560,-190),(-516,-226),(-474,-180),(-486,70),(-430,-90),(-392,-116),(-356,-72),(-380,150),(-330,170),(-250,60),(-206,54),(-196,100),(-270,250),(-370,400),(-400,470,0)];c.drawPath(shift(topath(cr(G_,True,8)),44,58),fillp(SD,.55));P.shape(G_,'#C9963C')
    for x,y,r in((620,-330,120),): P.shape(ell(x+30,y+44,r,r),SD,line=False);P.shape(ell(x,y,r,r),'#C98F58');P.shape(ell(x,y,r*.74,r*.74),'#7F9C93');P.shape(ell(x,y,r*.2,r*.2),'#3A2832')
    for x,y in((-60,-420),(260,420),(860,120)): P.shape(ell(x,y,46,46),'#D0A24A');P.stroke(cr(ell(x,y,32,32),True),4.,True,col='#8E6528')
    P.shape([(560,250,0),(700,220,0),(730,360,0),(590,390,0)],'#E9DFC8')
    # he. Laughs; looks there; it isn't there; looks here; and then up
    sq=(1.36,1.22,.94,1.)[min(3,t//2)];lk=0 if t<5 else 1 if t<9 else 2 if t<13 else 3;rot=(0.,-.9,.9,0.)[lk]
    c.drawPath(topath(np.array(ell(40,60,150*sq,120*sq),float)),fillp(SD,.5));t<9 and [puff(c,cos(a)*(170+16*t),sin(a)*(140+14*t),60,t/9.,i,6.,col='#A08A9B',sh='#7A6177') for i,a in enumerate(np.linspace(.4,5.9,6))]
    fluff_top(c,0,0,8.,104*sq,96*sq,(.9,.3,.3,-.1)[lk],rot,arms=True,s=1.35)
    if lk==3: Q=Pen(c,7.);[Q.shape(ell(sg*40,-8,36,40),'#FBF6EA') for sg in(-1,1)];[Q.fill(ell(sg*40+4,-6,13,15),INK) for sg in(-1,1)]
    c.restore()
    # the edge of the way out, sewn round
    R=lambda k,o=0.:[(960+(1010*k+16*sin(5*a+o))*cos(a),540+(600*k+12*sin(4*a+o))*sin(a)) for a in np.linspace(0,2*pi,60,endpoint=False)];pth=skia.Path();pth.addRect(skia.Rect(-60,-60,1980,1140));c.drawPath(skia.Op(pth,topath(cr(R(.985),True,3)),skia.kDifference_PathOp),fillp('#5E2027'));Pen(c,9.).stroke(cr(R(.985),True,3),9.,True)
    for i in range(34): a=2*pi*i/34;Pen(c,7.).line([(960+960*cos(a),540+566*sin(a)),(960+1050*cos(a+.02),540+640*sin(a+.02))],7.,(.1,.1),'#2A0F14')
    # and the one who was on the other end
    s_=snap(t,[(0,1.3),(2,3.0),(4,5.2),(6,6.6),(16,5.0),(18,2.8),(20,1.3)],.06);x=snap(t,[(0,1080.),(2,1180.),(4,1290.),(6,1330.),(16,1240.),(18,1100.),(20,985.)],.05);y=snap(t,[(0,560.),(2,560.),(4,570.),(6,600.),(16,590.),(18,560.),(20,540.)],.05);fl=6<=t<16;bob=(0,-8,-12,-8)[(t//3)%4] if fl else 0
    lk2=(0.,1.) if t<6 else (-.95,-.1) if t<9 else (.95,-.1) if t<12 else (0.,-.95) if t<14 else (0.,.95);c.drawPath(topath(np.array(ell(960+(x-960)*.4+40,580,30*s_,22*s_),float)),fillp(SD,.20))
    c.save();c.translate(x,y+bob);c.rotate((-14,-6,4,8)[min(3,t//2)] if t<8 else 3 if t<16 else -8);mote(c,0,30*s_,s_,8.,1,seed=2,eye=(1.05,1.05) if t<14 else (1.4,1.4),look=lk2,tuft=(.0,.0,1.35) if t<6 else (.3,.6,1.1) if fl and t<14 else (-.1,-.2,1.4),hN=(-40,-14) if t<6 else (-58,-40) if t<14 else (-54,-74),hF=(44,-14) if t<6 else (62,-40) if t<14 else (58,-74),fN=(-15,6),fF=(17,6),sy=1.14 if t<6 else 1. if t<14 else 1.10,sx=.90 if t<6 else 1.02 if t<14 else .92);c.restore()
    if t<6 or t>=16: [dash(c,x+cos(a)*62*s_,y+sin(a)*58*s_,x+cos(a)*100*s_,y+sin(a)*92*s_,5+s_,'#F6E3B0',.75) for a in np.linspace(.2,2*pi+.2,8)[:-1]]
    vignette(c,WARM,.60);return fr.arr()
def l1_teeth(t):
    """t: 0..24. They have a good time. We see that from somewhere where one can see a row of teeth from behind"""
    import chase as CH
    from fluff2 import FUD
    cam=Cam((900,150,-2250),(1500,250,-900),1150,-3);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True);z=(t//4)%2 if t<8 or 13<=t<21 else 0;lostreal(c,cam,[('knight',2180,-1000,1.),('duck',820,-1200,1.),('coin',1700,-1330,1.),('domino',1130,-860,1.)])
    a=cam.p(1400,0,-1290);blot(c,cam,1400,-1290,210,70,'#4A4460',.5);k=1.28
    with nlayer(c):
        CH.fback(c,a[0],a[1]+(0,10)[z],k*(1.,1.03)[z],5.2,0,cook=False,capp=False,broken=True,still=(.10,.30)[z] if t<21 else -.05,arms=lambda sg:((sg*104,-34),0.) if sg<0 else (((sg*112,-40),0.) if not 8<=t<13 else ((sg*150,-26),0.)))
        # the other one laughs with all it has, and falls over
        cx,cy=a[0]-250,a[1]+22;P=Pen(c,4.6);ro=0. if t<8 else (-30,-74,-88,-84)[min(3,(t-8)//2)] if t<20 else -40;c.save();c.translate(cx,cy);c.rotate(ro);c.scale(.60,.60*(1.,.90)[z]);P=Pen(c,8.)
        S=[(-22,-190),(-30,-244),(-20,-292),(34,-330,0),(22,-286),(28,-240),(28,-190)];P.shape(S,FU);P.shape([(-60,34),(-40,8),(-10,10),(-8,36)],LI);P.shape([(60,34),(40,8),(12,10),(10,36)],LI);P.shape([(-112,20),(-120,-50),(-138,-80,0),(-106,-96),(-88,-150),(-36,-190),(20,-200),(76,-172),(108,-124),(140,-120,0),(122,-70),(116,16),(60,30),(0,34),(-60,30)],FU);[P.line(L,7.,(.4,.5)) for L in([(-50,-110),(-34,-100),(-30,-80)],[(30,-60),(46,-54),(52,-36)])];c.restore()
    if t<8 or 13<=t<20: [dash(c,a[0]+cos(g)*(210+14*z),a[1]-170+sin(g)*(190+12*z),a[0]+cos(g)*(262+18*z),a[1]-170+sin(g)*(236+16*z),6,'#F6F2FA',.8) for g in(-2.3,-1.9,-1.2,-.8)]
    if t>=8 and t<16: [puff(c,cx+sg*60,cy-6,40,(t-8)/8.,i,4.,col='#F0ECF4',sh='#CFC6DA') for i,sg in enumerate((-1,1))]
    falling(c,t,24,15,.6)
    # the teeth. They were here all the time; now the upper ones come a little lower
    dn=snap(t,[(0,0.),(17,34.),(20,70.)],.12)
    with nlayer(c):
        P=Pen(c,7.);P.shape([(-60,-60,0),(1980,-60,0),(1980,110+dn),(1500,56+dn),(960,30+dn),(420,56+dn),(-60,110+dn)],END)
        for i in range(8): x=20+i*270;h=230+60*(i%2)-70*math.exp(-((x-1050)/420.)**2)+dn;P.shape([(x-88,20+dn*.4,0),(x+88,20+dn*.4,0),(x+56,h*.66+dn*.4),(x+4,h+dn*.4,0),(x-52,h*.62+dn*.4)],CREAM)
        teethrow(c,1130,.80,8,-60,285)
    lens(c,fr,NIGHT,.72);return fr.arr()
def m6_shade(t):
    """t: 0..36. As long as somebody large stands beside one, one sits in the shade. The somebody goes. The shade goes with him. He has his eyes shut and an itch, and all at once it's very bright"""
    from angles import fluff_top
    from acts2 import sliptop
    fr=Frame('#8E5A34');c=fr.c;c.save();c.translate(960,560);c.rotate(5)
    for i in range(-6,7): c.drawRect(skia.Rect(i*230,-900,i*230+230,900),fillp(('#A5683C','#9A6036','#A96E40')[i%3]));Pen(c,5.).stroke(np.array([(i*230,-900),(i*230,900)],float),6.,False,(0,0),col='#5E3820');[c.drawPath(topath(cr([(i*230+40+70*hs(i,m),-700+500*m),(i*230+60+70*hs(i,m),-560+500*m),(i*230+44+70*hs(i,m),-420+500*m)],False)),strokep('#8A5632',5.)) for m in range(3)]
    # the sun through the window: one large bright patch, and he's in the middle of it
    for L in([(-420,-900),(330,-900),(760,900),(10,900)],[(560,-900),(1010,-900),(1440,900),(990,900)]): c.drawPath(topath(np.array(L,float)),fillp('#F0BE74',.62))
    BX,BY=330.,60.;WK=22;UPP=28
    # steps: one shoe, the other one, one shoe. His shadow is as long as the room
    k=snap(t,[(0,0.),(4,.30),(9,.62),(13,1.15),(18,2.3)],.04);SX=-230-900*k
    c.drawPath(topath(cr([(SX-260,-330),(SX+300,-360),(SX+760,-150),(SX+1180,-10),(SX+1210,170),(SX+800,250),(SX+260,300),(SX-260,260)],True,6)),fillp('#3A1F14',.46))
    A=[(0,-250.,-170.,0.),(4,-820.,-170.,0.),(13,-1500.,-170.,0.)];B_=[(0,-470.,60.,0.),(9,-1010.,60.,0.),(18,-1700.,60.,0.)]
    for i,L in enumerate((B_,A)):
        x=snap(t,[(a,b) for a,b,_,_ in L],.04);y=L[0][2];nx=[a for a,*_ in L if a>t];lf=120. if nx and 0<nx[0]-t<=3 else 0.
        if x>-1400: lf and c.drawPath(topath(np.array(ell(x+60,y+90,330,150),float)),fillp('#3A1F14',.25));sliptop(c,x,y,180+(3 if i else -2),1.12,lf)
        for a,bx_,by_,_ in L[1:]:
            if a<=t<a+9 and bx_>-1300: [puff(c,bx_+300+20*j,by_+sg*(120+8*(t-a)),40,(t-a)/9.,j,5.,col='#E3B98A',sh='#B98558') for j,sg in enumerate((-1,1))]
    # he
    sc=(t//3)%2 if t<WK-2 else 0;e=(.25,.42)[sc] if t<WK else (-.55 if t<WK+3 else -.40);sq=(.90,1.07,1.)[min(2,(t-WK)//2)] if t>=WK else 1.;rot=(.5,.62)[sc] if t<WK else .5 if t<UPP else 0.
    c.drawPath(topath(np.array(ell(BX+44,BY+60,176,150),float)),fillp('#3A1F14',.42));c.save();c.translate(BX,BY);c.scale(sq,2-sq)
    P=Pen(c,7.);lx,ly=((176,-64),(150,-92))[sc] if t<WK else (182,-70);P.tube([(70,20),(150,24),(lx+6,ly+20)],(44,40,36),FU);c.save();c.translate(lx,ly);c.rotate(-60 if sc else -40);P.shape([(-26,34),(-34,-14),(-16,-44),(18,-44),(36,-12),(28,34)],LI);c.restore()   # the foot that scratches
    fluff_top(c,0,0,7.,112,100,e,rot,s=1.42,arms=True)
    ca,sa=cos(rot),sin(rot);O=[(8+(56+(8 if i%2 else 0))*cos(i*pi/12),-4+(50+(8 if i%2 else 0))*sin(i*pi/12)) for i in range(24)];P.shape([(a*ca-b*sa,a*sa+b*ca) for a,b in O],'#3F86B5');P.shape([(a*ca-b*sa,a*sa+b*ca) for a,b in [(8+40*cos(q),-6+35*sin(q)) for q in np.linspace(0,2*pi,16,endpoint=False)]],'#7DBBDD',5.)
    if t>=UPP:                                                   # hello? He looks up where a man used to be
        for sg in(-1,1): P.shape(ell(sg*52,78,42,46),'#FBF6EA');P.fill(ell(sg*52+(3 if t<UPP+4 else 0),(78 if t<UPP+4 else 62),13,16),INK)
        P.shape(ell(0,122,20,15),'#5B4468')
    c.restore()
    if t<WK-2: [P.line([(BX+226+26*j,BY-150+34*j+10*sc),(BX+262+26*j,BY-128+34*j+10*sc)],7.,(.3,.5)) for j in range(2)]
    if WK<=t<WK+5: [dash(c,BX+cos(a)*(250+8*(t-WK)),BY+sin(a)*(220+8*(t-WK)),BX+cos(a)*(330+16*(t-WK)),BY+sin(a)*(300+16*(t-WK)),10,'#FFF1D0') for a in np.linspace(.3,2*pi+.3,11)[:-1]]
    c.restore();vignette(c,WARM,.6);return fr.arr()
SHOTS=[('m6_shade',36),('i5_crest',24),('i6_rim',20),('e1_up',22),('l1_teeth',24),('m4_stretch',50),('a1_floor',20),('a3_hole',40),('l9_top',28),('d3_above',26),('d7_float',28),('c1_door',26),('c5_noodle',32),('e10_clumps',48),('c13_no',18),('d8_cheek',23),('m8_foot',58),('a7_wall',57)]
