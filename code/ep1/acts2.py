"""New places for the camera, whole stretches, acted by hand like acts.py. python3 acts2.py name:from-to ... -> /tmp/acts_<name>.jpg"""
from acts import *
import acts as _A
from looks_a import denp,armup,moteback,bigeye,muzzle,fur
from stage import Cam,plane,stand,floorp,blot
from angles import fluff_top,fuzz
from above import shade_
from props_b import lintbit
import human as HU
U_=A.U_;NM=A.NM
ell_=lambda x,y,a,b=None,n=28:[(x+a*cos(q),y+(a if b is None else b)*sin(q)) for q in np.linspace(0,2*pi,n,endpoint=False)]
def night_k(f,k): return f if k<=0 else cv2.addWeighted(cv2.transform(f,NM),min(1.,k),f,1-min(1.,k),0)
# ---------------------------------------------------------------- home, from the ceiling
def a5_top(v):
    """v 0..48. He is the hand of a clock. The light goes round him, and he doesn't notice"""
    u=v/48.;fr=Frame(U_.deep);c=fr.c;c.save();c.translate(960,560);c.rotate(-7);c.scale(1.06,1.06)
    for i in range(-9,10): c.drawRect(skia.Rect(i*150,-900,i*150+150,900),fillp((U_.fl,U_.fl2,U_.fl3)[i%3]));Pen(c,4.).stroke(np.array([(i*150,-900),(i*150,900)],float),5.,False,(0,0),col=U_.gap);[c.drawCircle(i*150+q,-700+430*hs(i,3)+520*k,7,fillp(U_.gap)) for q in(20,128) for k in range(3)]
    c.drawPath(topath(np.array([(-1400,-900),(1400,-900),(1400,-560),(-1400,-560)])),fillp(U_.base));Pen(c,5.).stroke(np.array([(-1400,-560),(1400,-560)],float),6.,False,(0,0))
    # the light through the fringe: it wanders, gets red, thin, goes out. Later the other one comes, from the other side
    day=v<30;k=(1-u/.62) if day else min(1.,(v-32)/10.);col=mix('#F0A85E','#C8503A',min(1.,u*1.9)) if day else '#8FA6D8';sh=(-520+1500*u) if day else (900-520*(v-30)/18.);sl=(-.9+2.2*u) if day else -.75
    if k>0:
        for i in range(-4,6): x=i*250+sh*.35;w_=(118-70*u) if day else 86;c.drawPath(topath(np.array([(x,-560),(x+w_,-560),(x+w_+sl*760+40,900),(x+sl*760-40,900)])),fillp(col,(.62 if day else .50)*min(1.,k*1.5)))
    P=Pen(c,6.);SD='#1A0D14'
    s_=lambda L,dx=20,dy=26:c.drawPath(shift(topath(cr(L,True,8) if len(L)>6 else np.array(L)),dx,dy),fillp(SD,.42))
    B=[(-900,-420,0),(-470,-440,0),(-440,60,0),(-870,80,0)];s_([q[:2] for q in B],26,34);P.shape(B,'#A8763E');P.shape([(-880,-400,0),(-490,-418,0),(-462,42,0),(-852,60,0)],'#D7CBD6');P.shape([(-850,-370),(-520,-388),(-514,-250),(-844,-232)],'#EFE7EE');P.shape([(-872,-190),(-690,-214),(-478,-196),(-456,44,0),(-856,62,0)],'#7C8FA8');[P.line([(x,-180),(x+14,-60),(x+6,40)],4.,(.2,.4),'#5E7089') for x in(-780,-680,-560)]
    C_=ell_(560,-500,118,34);s_(C_,14,40);P.shape(C_,'#C98F4A');[P.fill(ell_(560+a,-500+b,13,7,8),'#5A3A2C') for a,b in((-70,-4),(-20,8),(34,-8),(78,6))]
    for x,y,r,cl in((330,-90,40,'#C39A66'),(214,250,52,'#A9A69C'),(-300,190,44,'#4F9C92')):
        E_=ell_(x,y,r);s_(E_);P.shape(E_,cl);r>50 and P.shape(ell_(x,y,r*.62),'#8D8A80');cl=='#4F9C92' and (P.fill(ell_(x-12,y-14,12,9,10),'#E9F4F0'),P.line([(x-26,y+10),(x,y+2),(x+28,y+14)],7.,(.2,.3),'#E0A24A'))
    for i in range(34): a=hs(i,3)*2*pi if i<18 else -.25+.3*hs(i,4);r=(150+90*hs(i,5)) if i<18 else 240+(i-18)*52;lintbit(c,cos(a)*r*1.1,sin(a)*r+(0 if i<18 else 60*sin(i)),11+9*hs(i,6),6*hs(i,7),3.6,i)
    # his shadow is the hand of the clock
    q_=(-1.5+3.4*u) if day else 1.9-1.*(v-30)/18.;kk=max(0.,min(1.,k*1.6))
    if kk>0:
        with shade_(c,-6,26,1.25+.9*abs(q_)*.6,q_,SD,.56*kk): fluff(c,0,0,1.42,5.,1,seed=1,btn=0,hide='ck',sy=.72,sx=1.14,bend=.2,earN=(-1.5,1.2,1.),earF=(1.35,1.1,1.),hN=(-90,-30,'rest',.2),hF=(104,-34,'rest',-.1))
    br=.012*(1 if (v//8)%2 else 0);fluff_top(c,0,0,7.2,104*(1+br),94*(1+br),.62,-.5,s=1.55)
    if v>=10: y=min(150.,-420+ (v-10)*22.);lintbit(c,96+30*sin(v*.2),y if y<40 else 40,17,v*.12 if y<40 else 4.5,3.6,7)
    c.restore();fr.end();vignette(c,U_,.7);f=fr.arr();return night_k(f,min(1.,max(0.,(u-.42)/.34)))
def a3_marble(v):
    """v 0..14. This one comes by itself. From the floor, where marbles live"""
    cam=Cam((-250,74,-1560),(30,150,-620),1120,-3);fr=Frame(U_.deep);c=fr.c;X,Z=70,-640
    with plane(c,__import__('stage').wallp(cam)):
        for i in range(-14,20): c.drawRect(skia.Rect(i*86,-1100,i*86+86,-66),fillp((U_.wall,U_.wall2)[i%2]))
        for i in range(-6,12): x=i*150;c.drawPath(topath(np.array([(x+300,-1100),(x+360,-1100),(x-60,-66),(x-130,-66)])),fillp('#CC7644',.42))
        c.drawRect(skia.Rect(-1300,-66,1800,0),fillp(U_.base));c.drawRect(skia.Rect(-1300,-70,1800,-62),fillp(INK));c.drawRect(skia.Rect(-1300,-4,1800,2),fillp(INK))
    c.save();q=[cam.p(x,0,z) for x,z in((-1300,0),(1800,0),(1800,-1420),(-1300,-1420))]
    with plane(c,floorp(cam)):
        c.drawRect(skia.Rect(-1300,0,1800,1440),fillp(U_.fl))
        for i in range(-12,17): c.drawRect(skia.Rect(i*110,0,i*110+110,1440),fillp((U_.fl,U_.fl2,U_.fl3)[i%3]));c.drawRect(skia.Rect(i*110-3,0,i*110+3,1440),fillp(U_.gap))
        for i in range(12): x=-900+i*230;c.drawPath(topath(np.array([(x+560,0),(x+650,0),(x+60,1440),(x-80,1440)])),fillp('#CC7644',.60))
    c.restore();blot(c,cam,X+26,Z,170,110,'#120A12',.5)
    u=step(v,[(0,0.),(2,.34),(4,.60),(6,.78),(8,.90),(10,.97),(12,1.)]);mx,mz=-420+330*u,-1500+800*u;lk=(.9,.5) if v<2 else (.95,.75)
    with stand(c,cam,X,Z,k=.62): fluff(c,0,0,1.5,5.,-1,seed=2,btn=0,hide='',mouth='flat',look=(.1,.9) if v<2 else (.75,.8),eye=(.8,.8) if v<2 else (1.05,1.05),turn=None,stance=1.,sy=.84 if v<2 else .92,sx=.92,earN=(-1.05,1.1,1.) if v<4 else (-.75,.8,1.),earF=(.9,1.05,1.) if v<4 else (.6,.8,1.),hN=(-80,-30,'rest',.2),hF=(104,-34,'rest',-.1),eN=.8,eF=-.8)
    for i in range(16): x,z=-300+760*hs(i,1),-520-300*hs(i,2);p=cam.p(x,0,z);lintbit(c,p[0],p[1],26*cam.k(x,0,z)*1.0,6*hs(i,4),3.,i)
    for kx,zz,k_ in((X+205,-600,'cork'),(X+101,-560,'thimble')):
        p=cam.p(kx,20,zz);k=cam.k(kx,20,zz);c.save();c.translate(*p);c.scale(k*1.15,k*1.15);cork_(c,0,0,1.55,1.05,5./k) if k_=='cork' else thing(c,'thimble',0,0,4.45,1.,5./k);c.restore()
    p=cam.p(mx,40,mz);k=cam.k(mx,40,mz);blot(c,cam,mx+14,mz,56,40,'#120A12',.5);c.save();c.translate(*p);c.scale(k*1.28,k*1.28);thing(c,'marble',0,0,u*9.,1.,5./max(.8,k*1.28));c.restore()
    vignette(c,WARM,.7);return fr.arr()
def m3_button(v):
    """v 0..44. As near as one can get: dull. A breath. A fist, twice round. And there he is in it"""
    fr=Frame('#2A1720');c=fr.c;P=Pen(c,10.);cx,cy=960.,560.;R=430.;j=0
    c.drawPath(topath(cr([(-60,700),(300,600),(620,880),(1000,1010),(1400,900),(1660,620),(1980,720),(1980,1140),(-60,1140)],True)),fillp(FU));P.line([(-60,700),(300,600),(620,880),(1000,1010),(1400,900),(1660,620),(1980,720)],10.,(.02,.02));[P.line([(x,y),(x+24,y-10),(x+50,y-2)],7.,(.4,.5)) for x,y in((180,760),(420,900),(1500,900),(1760,760))]
    rot=step(v,[(0,0.),(20,-.05),(24,.06),(28,-.05),(32,.05),(36,0.)]);c.save();c.translate(cx,cy);c.rotate(math.degrees(rot));c.translate(-cx,-cy);cl=step(v,[(0,0.),(22,.25),(26,.5),(30,.75),(34,1.)])
    P.shape(ell_(cx+14,cy+26,R*1.02),'#6E4B1E');P.shape(ell_(cx,cy,R),mix('#8D7A56','#D9A848',cl));P.stroke(np.array(ell_(cx,cy,R*.80)),9.,True,col=mix('#6B5A3C','#9A6E2A',cl));P.fill(ell_(cx,cy,R*.77),mix('#988664','#E4B557',cl))
    # what one sees in it: himself, round
    if cl>0:
        c.save();c.clipPath(topath(np.array(ell_(cx,cy,R*.76))),doAntiAlias=True);p=skia.Paint(Alphaf=.85*cl);c.saveLayer(None,p);c.drawColor(C('#C98F3C'));Q=Pen(c,7.);[Q.shape([(cx+sg*70-34,cy-150),(cx+sg*110-60,cy-330),(cx+sg*150,cy-420),(cx+sg*150+40,cy-300),(cx+sg*96+24,cy-140)],'#B07A46') for sg in(-1,1)];Q.shape([(cx-250,cy+90),(cx-190,cy-110),(cx,cy-190),(cx+190,cy-110),(cx+250,cy+90),(cx+180,cy+280),(cx,cy+330),(cx-180,cy+280)],'#C08A54')
        o=1.
        for sg,rx in((-1,74),(1,68)): Q.shape(ell_(cx+sg*78,cy-20,rx,92*o),'#F6EBD0');o>.5 and Q.fill(ell_(cx+sg*78-sg*10,cy-2,20,30),INK)
        Q.shape([(cx-26,cy+74),(cx,cy+66),(cx+26,cy+74),(cx,cy+100)],'#5A3524')
        v>=36 and Q.line([(cx-70,cy+140),(cx-20,cy+158),(cx,cy+150),(cx+20,cy+158),(cx+70,cy+140)],8.,(.1,.1))
        c.restore();c.restore()
    for dx,dy in((-92,-92),(92,-92),(-92,92),(92,92))[:0]: pass
    for sg in(-1,1): P.shape(ell_(cx+sg*96,cy+sg*96*.0,46,56),'#3E2616')
    # dust on it
    if cl<1: [lintbit(c,cx+cos(a)*r,cy+sin(a)*r,20,a,5.,i) for i,(a,r) in enumerate(((.4,250),(1.3,330),(2.2,210),(3.3,300),(4.2,240),(5.1,320))) if hs(i,9)>cl]
    # the breath
    g=step(v,[(0,0.),(8,.5),(10,1.),(14,1.),(18,.92),(22,.6),(26,.35),(30,.12),(34,0.)])
    if g>0: c.save();c.clipPath(topath(np.array(ell_(cx,cy,R))),doAntiAlias=True);[c.drawPath(topath(cr([(cx+(260+30*sin(q*3+i))*cos(q)*(1.25-.2*i),cy+30*i-20+(230+26*sin(q*4+i))*sin(q)*(1.2-.2*i)) for q in np.linspace(0,2*pi,16,endpoint=False)],True)),fillp('#F2EEF0',.34*g)) for i in range(3)];c.restore()
    if cl>=1: P.fill([(cx-300,cy-190),(cx-210,cy-290),(cx-120,cy-330),(cx-160,cy-270),(cx-250,cy-170)],'#FFF3CC',.9)
    c.restore()
    if 6<=v<14: [puff(c,960+(i-1)*150,1000-34*(v-6)-60*i%90,90+16*(v-6),(v-6)/9.,i,6.,col='#F2EEF0',sh='#D8D0D8') for i in range(3)]
    if 20<=v<36:                                                 # twice round, and every turn another drawing
        a=step(v,[(20,3.6),(22,2.4),(24,1.2),(26,.0),(28,-1.2),(30,-2.4),(32,-3.6),(34,-4.6)]);hx,hy=cx+250*cos(a),cy+210*sin(a)
        for q,al in((1,.22),(2,.12)): c.drawPath(topath(np.array(ell_(cx+250*cos(a+.45*q),cy+210*sin(a+.45*q),150-20*q))),fillp(FU,al))
        P.tube([(2060,1300),(hx+430,hy+420),(hx+70,hy+76)],(150,130,112),FU,ends=(False,False));fluff2.hand(P,hx+92,hy+100,-2.3,'fist',-1,5.2)
    if v>=36: z=(0,60,130,96,104)[min(4,(v-36)//2)];x,y=cx+270,cy-260;P.fill([(x+(z if i%2==0 else z*.16)*cos(i*pi/4+.1),y+(z if i%2==0 else z*.16)*sin(i*pi/4+.1)) for i in range(8)],'#FFFBEA')
    vignette(c,WARM,.65);return fr.arr()
def sliptop(c,x,y,rot,s,lift=0.,w=7.):
    """a slipper from straight above, with a leg in it"""
    c.save();c.translate(x,y-lift*.4);c.rotate(rot);c.scale(s*(1+lift/900.),s*(1+lift/900.));P=Pen(c,w/s);S=[(-330,-20),(-300,-120),(-180,-165),(20,-150),(200,-140),(290,-90),(310,0),(290,90),(200,140),(20,150),(-180,165),(-300,120)];X=P.shape(S,'#8C2F36')
    P.clip(X,lambda:([P.fill([(a,-200,0),(a+34,-200,0),(a+34,200,0),(a,200,0)],'#5E1F28',.6) for a in range(-320,330,96)],[P.fill([(-400,b,0),(400,b,0),(400,b+26,0),(-400,b+26,0)],'#5E1F28',.45) for b in(-120,-40,40,110)]));P.stroke(X,None,True)
    P.shape([(-250,40,0),(-190,34,0),(-184,92,0),(-246,98,0)],'#8E9AA6',w/s*.8);P.shape([(30,-104),(160,-118),(268,-70),(280,0),(268,70),(160,118),(30,104),(0,0)],'#D8D2CC');P.shape([(60,-70),(160,-84),(244,-48),(250,0),(244,48),(160,84),(60,70),(40,0)],'#E8E2D8')
    Y=P.shape(ell_(168,0,104,92),'#E4E0D6');P.clip(Y,lambda:[P.fill([(q,-120,0),(q+18,-120,0),(q+18,120,0),(q,120,0)],'#6F86A8') for q in range(74,280,42)]);P.stroke(Y,None,True);c.restore()
def m7_top(v):
    """v 0..46. From above: a biscuit with ears. And a man who doesn't look where he goes"""
    LD=[(-99,1740.,160.),(-98,1530.,322.),(10,1090.,160.),(26,820.,322.),(44,120.,160.)];hit=max([a for a,_,_ in LD if v>=a] or [-99]);z=v-hit;k=(9,-6,3,0)[min(3,z//2)] if z<8 else 0
    fr=Frame('#8E5A34');c=fr.c;c.save();c.translate(960,560+k);c.rotate(-4)
    for i in range(-6,7): c.drawRect(skia.Rect(i*230,-900,i*230+230,900),fillp(('#A5683C','#9A6036','#A96E40')[i%3]));Pen(c,5.).stroke(np.array([(i*230,-900),(i*230,900)],float),6.,False,(0,0),col='#5E3820');[c.drawPath(topath(np.vstack([cr([(i*230+40+70*hs(i,m),-700+500*m),(i*230+60+70*hs(i,m),-560+500*m),(i*230+44+70*hs(i,m),-420+500*m)],False)]*1)),strokep('#8A5632',5.)) for m in range(3)]
    c.drawPath(topath(np.array([(-1200,-300),(-200,-900),(260,-900),(-1200,420)])),fillp('#F0BE74',.55));c.drawPath(topath(np.array([(-1200,620),(420,-900),(700,-900),(-1000,900)])),fillp('#F0BE74',.45))
    P=Pen(c,7.);BX,BY=-60.,170.;big=hit==26 and z<8;up=(0,120,150,60)[z//2] if big else 0;sq=(1.18,.92,1.0,1.06)[z//2] if z<8 else 1.
    # legs of the plank he will meet next
    # him under it: ears left and right, two feet below
    c.drawPath(shift(topath(np.array(ell_(BX,BY,190))),34,46),fillp('#3A1F14',.42))
    e=step(v,[(0,.05),(10,.75),(14,.15),(26,.95),(34,.55),(38,.05),(44,.7)]);c.save();c.translate(BX,BY);c.scale(sq,2-sq);fluff_top(c,0,6,7.,112,100,e,pi+.12,s=1.62,arms=True);c.restore()
    dx=step(v,[(0,0.),(4,10.),(12,-8.),(20,8.),(28,-6.),(36,6.)]);rt=step(v,[(0,0.),(4,4.),(12,-5.),(20,4.),(28,-14.),(32,-4.),(36,3.)]);s_=2.72*(1+up/620.)
    up and c.drawPath(shift(topath(np.array(ell_(BX,BY,170))),40+up*.3,50+up*.4),fillp('#3A1F14',.30))
    c.save();c.translate(BX+dx,BY-up*.5);c.rotate(rt);HU.crumb(c,0,-40*s_,s_);c.restore()
    if up: [P.tube([(BX+sg*88,BY+30),(BX+sg*130,BY-60),(BX+sg*96,BY-130)],(30,27,25),FU) for sg in(-1,1)]
    # and the shoes: each stands for a while, then it is somewhere else
    for q,(a,x,y) in enumerate(LD):
        n=LD[q+2][0]-6 if q+2<len(LD) else 999;f=0.
        if v<a-6 or v>=n: continue                             # two feet: what lands on the left is the one that stood on the right
        if v<a: f=(260.,230.,110.)[(v-a+6)//2];xx=x+((420,220,70) if q<3 else (460,240,76) if q==3 else (1010,560,170))[(v-a+6)//2]
        else: xx=x;f=0.
        yy=y-560;X_=xx-960;c.drawPath(shift(topath(np.array(ell_(X_,yy,330,160))),40+f*.4,60+f*.6),fillp('#3A1F14',.42 if f<20 else .28));sliptop(c,X_,yy,(-2,3,-3,2,-2)[q],1.12,f)
        if 0<=v-a<4: [P.line([(X_+cos(b)*400,yy+sin(b)*230),(X_+cos(b)*(450+20*(v-a)),yy+sin(b)*(270+14*(v-a)))],9.,(.1,.4),'#FFF0C8') for b in(.5,1.1,2.0,2.7,3.5,5.8)]
    if z<8 and hit>0: [lintbit(c,BX+cos(a)*(210+14*z),BY+sin(a)*(200+12*z),13,a+z*.2,3.4,i) for i,a in enumerate((.3,1.5,2.7,4.0,5.2))]
    c.restore();vignette(c,WARM,.6);return fr.arr()
# ================================================================ the belly
def mirhall(cam,t,cx=1450.):
    fr=Frame('#000000');fr.world(cam);c=fr.c;c.save();c.translate(2*cx,0);c.scale(-1,1);hall(c,(2*cx-cam[0],cam[1],cam[2]),t,0.,1.,None);c.restore();return fr,c
def i7_wave(v):
    """v 0..16. From behind Button: so that is a hand. Large"""
    cam=(1420,-560,2.1);fr,c=mirhall(cam,0);w=LWZ(cam);X,Y=1320.,-318.;c.drawPath(topath(cr([(700,-260),(1100,-322),(1400,-338),(1750,-318),(2200,-240),(2200,-100),(700,-100)],True)),fillp('#B58F9F'));Pen(c,w).stroke(cr([(700,-260),(1100,-322),(1400,-338),(1750,-318),(2200,-240)],False),w*1.2,False,(0,0))
    L=[(0,dict(hF=(150,-120,'open',.2),sy=.94,look=(.5,.7))),(2,dict(hF=(150,-250,'open',-.1),sy=1.10,sx=.95,look=(.45,.55),earN=(-.5,-.1,1.1),earF=(.4,-.1,1.1))),(6,dict(hF=(110,-262,'open',-.55),rot=-.05)),(9,dict(hF=(196,-240,'open',.45),rot=.04)),(12,dict(hF=(112,-262,'open',-.55),rot=-.05))]
    b=seqp(v,L,dict(btn=0,hide='c',turn=.15,mouth='smile',look=(.45,.55),eye=(1.,1.),hN=(-98,-36,'rest',.2),eN=.8,eF=.5,earN=(-.36,.3,1.),earF=(.24,.2,1.),sx=1.,rot=0.));I._sh0(c,X+10,Y+4,170,18,SH,.5);fluff(c,X,Y,1.55,w,1,seed=1,**{**b,'sx':b['sx']*.84})
    q=step(v,[(0,(.1,.2,1.)),(4,(-.2,-.1,1.12)),(8,(.0,.3,1.05)),(12,(-.15,.1,1.08))]);moteback(c,1706,-262,2.7,w*1.1,tuft=q,lean=.05,hN=(-34,-24),hF=(38,-24),sy=1. if v<4 else 1.05);return finish(fr,cam,0,26,front=False)
def i7_bow(v):
    """v 0..28. Over his back: he goes down, and behind his ears somebody goes down further"""
    cam=(1480,-440,2.3);fr,c=mirhall(cam,0);w=LWZ(cam);c.drawPath(topath(cr([(700,-250),(1100,-316),(1450,-336),(1800,-312),(2250,-230),(2250,-60),(700,-60)],True)),fillp('#B58F9F'));Pen(c,w).stroke(cr([(700,-250),(1100,-316),(1450,-336),(1800,-312),(2250,-230)],False),w*1.2,False,(0,0))
    mx,my=1712.,-318.;L=[(0,dict()),(8,dict(look=(-.6,-.5),tuft=(-.1,.1,1.15))),(12,dict(bend=.5,lean=.18,look=(-.2,.9),tuft=(1.1,.9,1.),hN=(-10,-22),hF=(44,-30),eye=(.08,.08))),(17,dict(look=(-.9,-.5),bend=.3,lean=.10,eye=(1.,1.),tuft=(.6,.7,1.))),(20,dict(bend=.85,lean=.42,look=(-.1,.9),tuft=(1.5,1.,1.),hN=(-8,-14),hF=(46,-18),eye=(.08,.08),sy=.92))]
    q=seqp(v,L,dict(eye=(1.,1.),look=(-.6,-.5),tuft=(.25,.7,1.),bend=0.,lean=0.,sy=1.,hN=(-30,-20),hF=(34,-20)));I._sh0(c,mx,my+5,60,8,SH,.5);mote(c,mx,my,1.75,w*.95,-1,seed=2,**q)
    d=step(v,[(0,0.),(2,-.08),(4,.55),(6,1.12),(8,1.),(24,.5),(26,-.06)]);X,Y=1235.,-176.;I._sh0(c,X+20,Y+4,220,22,SH,.5)
    back(c,X,Y,2.05,w*1.05,0,look=0.,sx=.95+.10*d,sy=1-.42*d,earN=(-.42-.95*d,-.1+1.0*d,1.),earF=(.30+1.0*d,.2+.8*d,1.-.24*d));return finish(fr,cam,0,26,front=False)
def i12_pov(v):
    """v 0..24. It wakes up. One hole, the other hole, and in them somebody it knows"""
    o0=step(v,[(0,.0),(6,.16),(8,.72),(10,1.)]);o1=step(v,[(0,.0),(12,.14),(14,.65),(16,1.)]);fr=Frame('#7A2F33');c=fr.c;[c.drawPath(topath(np.array([(a,-20),(a+w_,-20),(a+w_*1.2-120,1100),(a-120,1100)])),fillp('#8F3B3A',.8)) for a,w_ in((60,170),(420,220),(1300,200),(1680,160))]
    P=Pen(c,9.,None,2);y=(30 if v<18 else -10);c.save();c.translate(0,y)
    for sg in(-1,1): X0=960+sg*250;a=150 if v<18 else 0;P.shape([(X0-70,110),(X0+sg*110-70,-90+a),(X0+sg*(230+a*.8),-190+2*a),(X0+sg*250+60,-60+2*a),(X0+70,150)],FU)
    B=[(330,1140,.05),(290,820,.12),(250,560,.14),(320,300,.14),(520,120,.12),(800,40,.10),(1120,40,.10),(1400,120,.12),(1600,300,.14),(1670,560,.14),(1630,820,.12),(1590,1140,.05)];fur(P,c,B,.12);P.fill([(560,1120),(600,860),(780,720),(960,700),(1140,720),(1320,860),(1360,1120)],LI)
    e=.80 if v<18 else 1.05;lk=(.0,.45);tl=.16 if v<18 else 0.;bigeye(P,c,1190,430,190,250,e,lk,pup=.95 if v<18 else 1.1,tilt=-tl);bigeye(P,c,750,440,206,268,e,lk,pup=.95 if v<18 else 1.1,tilt=tl)
    if v<18: [P.shape([(960+sg*90,96),(960+sg*230,96),(960+sg*400,190,0),(960+sg*250,150),(960+sg*96,140)],INK,1.) for sg in(-1,1)]
    else: [P.shape([(960+sg*110,70),(960+sg*250,20),(960+sg*390,60,0),(960+sg*250,66),(960+sg*120,110)],INK,1.) for sg in(-1,1)]
    muzzle(P,c,960,800,2.6)
    if v>=18: P.line([(700,900),(820,980),(960,1000),(1100,980),(1220,900)],11.,(.1,.1));P.shape([(912,960,0),(912,1040),(958,1040),(958,968,0)],WH);P.shape([(964,968,0),(964,1040),(1010,1040),(1010,960,0)],WH)
    c.restore();M=skia.Path();M.addRect(skia.Rect(-10,-10,1930,1090))
    for x,o in((600,o0),(1320,o1)): o>.02 and M.addPath(topath(np.array([(x+318*cos(a),540+430*o*sin(a)) for a in np.linspace(0,2*pi,60,endpoint=False)])))
    M.setFillType(skia.PathFillType.kEvenOdd);c.drawPath(M,fillp('#1C1012'))
    for x,o in((600,o0),(1320,o1)):
        Q=np.array([(x+318*cos(a),540+430*max(o,.012)*sin(a)) for a in np.linspace(0,2*pi,60,endpoint=False)]);P.stroke(Q,34. if o>.1 else 12.,True,col='#8E6528');o>.1 and P.stroke(Q+np.array([0,-10]),9.,True,col='#D9AE57')
    return fr.arr()
def i11_peek(v):
    """v 0..18. Through his own ears. A crack. No. A crack"""
    cam=(1430,-392,3.0);fr,c=begin(cam,0,king_=False);w=LW*.6;x=MX2;g=gy(x)+5;q=dict(button=False,sy=.48,sx=1.42,heap=1.,fN=(-27,2),fF=(31,3),tuft=(1.8,1.7,.85));it(c,x,0,w=w,y=g-2,**q);I.flakes(c,[(-10,x+40,g-60,.2,5)],v,life=60)
    fr.end();gap=step(v,[(0,0.),(2,.5),(4,1.1),(6,1.),(10,.0),(13,.55),(15,1.25),(17,1.15)]);P=Pen(c,10.,None,3);j=2*(1 if v%4<2 else -1)
    for sg in(-1,1):
        e=960+sg*(24+300*gap)+j;L=[(e-sg*30,-40,0),(e+sg*26,240),(e+sg*70*gap,560),(e+sg*30,860),(e-sg*20,1130,0),(960+sg*1300,1130,0),(960+sg*1300,-40,0)];P.shape(L,FU);P.fill([(e+sg*120,60),(e+sg*190,300),(e+sg*220,560),(e+sg*190,820),(e+sg*110,1060),(e+sg*420,1060),(e+sg*520,560),(e+sg*430,60)],FUD);[P.line([(e+sg*(560+60*k),200+230*k),(e+sg*(590+60*k),216+230*k),(e+sg*(600+60*k),246+230*k)],8.,(.4,.5)) for k in range(4)]
        fluff2.hand(P,e+sg*190,700,(-pi/2 if sg<0 else -pi/2)+sg*.5,'fist',sg,4.6)
    HL.vigh(c,.7);return cold(fr.arr(),1.)
# ================================================================ the biggest sneeze of its life
def e10_front(v):
    """v 0..52. One flake, and it takes its time. Everybody who has just sneezed knows this"""
    from looks import frontface,night_,falling,NT;from stage import lens;from looks import NIGHT;import vrumm2
    cam=Cam((980,150,-2300),(980,250,0),1200,1.2);fr=Frame(NIGHT.deep);c=fr.c;night_(c,cam,snow=True)
    with stand(c,cam,900,-560,k=.2,tint=NT): vrumm2.vac(c,0,0,1.9,4.6,1,nohead=True,bag=.05,pole=.0,plug=False,tail=[(-300,-420),(-460,-160),(-700,-30),(-1100,-16)])
    fx=step(v,[(0,1420),(2,1380),(4,1310),(6,1230),(8,1170),(10,1150),(12,1160),(14,1120),(16,1050),(18,980),(20,930),(22,920),(24,950),(26,960)]);fy=step(v,[(0,60),(2,110),(4,150),(6,170),(8,200),(10,250),(12,300),(14,330),(16,340),(18,350),(20,380),(22,420),(24,452),(26,470)])
    k=lambda x0:max(-1.,min(1.,(fx-x0)/420.));ky=max(-1.,min(1.,(fy-400)/330.));lids=(.36,.36);lk=((k(756),ky),(k(1152),ky));dy=0.;br=0.
    if v>=26:                                                    # there it lies. Both eyes come together
        lk=((.85,.55),(-.85,.55));lids=step(v,[(26,(.36,.36)),(28,(1.02,1.02)),(32,(.55,.62)),(34,(.20,.24)),(36,(.06,.08))])
        dy=step(v,[(26,0),(34,-8),(36,-16),(38,-28),(40,-34),(46,8),(48,0)])                              # is it going to? it is going to
        if v>=36: lk=((.55,-.2),(-.55,-.2)) if v<46 else ((0.,.1),(0.,.1))
        if v>=46: lids=(.42,.42) if v<48 else (.36,.36)
    frontface(c,lids,lk,True,0.,br,False,dy,0.,True,pup=1.15 if v<36 or v>=46 else .7)
    X,Y=(fx,fy+(dy if v>=26 else 0));a=v*9 if v<26 else 0
    if v>=46: X,Y,a=960+(v-46)*34,474+(v-46)**2*3.5,(v-46)*20
    c.save();c.translate(X,Y+14);c.rotate(a);c.scale(2.5,2.5 if v!=26 else 1.8);P=Pen(c,2.4);P.shape([(-15,3),(-13,-4),(-8,-4),(-7,-10),(-1,-8),(3,-12),(7,-7),(12,-7),(12,-2),(16,2),(11,5),(9,9),(3,7),(-2,11),(-6,7),(-11,8)],'#F4F0F8',2.2);c.restore()
    falling(c,v if not 34<=v<46 else 34,40,13);lens(c,fr,NIGHT,.7);return fr.arr()
def i8_match(v):
    """v 0..30. Here something is missing. And there it is. Same place, same size: nobody needs a word for that"""
    from looks_a import cheek
    fr=Frame('#000000');c=fr.c;P=cheek(c) if v<14 else Pen(c,9.,None,2);bx,by,R=960.,500.,178.;Y='#D9AE57'
    tap=v in(4,5,10,11,20,21,26,27);dn=0 if tap else 1
    if v<14:
        P.shape([(bx+R*cos(a)*(1+.05*sin(5*a)),by+R*.94*sin(a)*(1+.05*sin(4*a+1))) for a in np.linspace(0,2*pi,24,endpoint=False)],FUD);[P.line([(bx+R*cos(a),by+R*.94*sin(a)),(bx+R*.70*cos(a+.05),by+R*.66*sin(a+.05)),(bx+R*.38*cos(a+.1),by+R*.36*sin(a+.1))],6.,(.1,.6)) for a in(.4,1.2,2.2,3.0,4.1,5.0,5.8)]
        sw=26*(1 if tap else -.3)*(v>=4)
        for sg in(-1,1): X=cr([(bx+sg*28,by),(bx+sg*62,by+80),(bx+sg*34+sw*.6,by+170),(bx+sg*88+sw,by+250)],False);P.stroke(X,24.,False,(0,.1));P.stroke(X,13.,False,(0,.1),col=Y)
        bigeye(P,c,330,120,250,310,.95,(.95,.75))
    else:
        c.drawColor(C(FU))
        c.drawColor(C('#7E3A3C'));[c.drawPath(topath(np.array([(a,-20),(a+w_,-20),(a+w_-160,1100),(a-160,1100)])),fillp('#8F4644',.8)) for a,w_ in((160,200),(700,240),(1500,220))]
        q=1 if tap else 0;lk=(.0,-.2) if v<16 else (-.05,.75) if v<24 else (-.55,-.55);e=1. if v not in(18,19) else .05;s_=R/20.5
        mote(c,bx+5*s_-88,by+39*s_+4*q,s_,9.,1,seed=2,eye=(e*(1.12 if q else 1.),)*2,look=lk,tilt=-.03+.10*q,tuft=(.25,.7,1.) if v<20 else (-.1,.3,1.1) if q else (.1,.5,1.05),hN=(-44,-20),hF=(50,-20),sy=1.)
    # his finger. It knows exactly what it means
    fx,fy=(bx+14,by+R*.92+(0 if tap else 86));z=step(v,[(0,1.6),(2,1.06),(4,1.)]) if v<14 else step(v,[(14,1.5),(16,1.05),(18,1.)]);fy+=300*(z-1)
    P.tube([(fx+430,1400),(fx+250,fy+430),(fx+96,fy+226)],(150,128,106),FU,ends=(False,False));fluff2.hand(P,fx+104,fy+236,-pi/2-.42,'point',-1,3.5)
    if tap: [dash(c,bx+cos(a)*(R+34),by+sin(a)*(R+30),bx+cos(a)*(R+90),by+sin(a)*(R+84),11,'#FFF1D0') for a in(-2.6,-2.0,-1.1,-.5)]
    vignette(c,WARM,.55);return fr.arr()
def lobed_(x,y,rx,ry,n=13): return [(x+rx*(1.+.07*(i%2)+.03*hs(i,5))*cos(2*pi*i/(2*n)),y+ry*(1.+.07*(i%2)+.03*hs(i,6))*sin(2*pi*i/(2*n))) for i in range(2*n)]
if __name__=='__main__': _A.show(globals(),sys.argv[1:])
