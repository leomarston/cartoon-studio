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
SHOTS=[('c1_door',26),('c5_noodle',32),('e10_clumps',48),('c13_no',18),('d8_cheek',23),('m8_foot',58),('a7_wall',57)]
