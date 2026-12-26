"""the opening of Night Wash: the light goes on, five customers, one lamp that never works first time"""
from cw3 import *
from ep6 import _bg
OP={}
def shot(name,n):
    def d(fn): OP[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
CAMv=Cam((-60,100,700),(-60,170,-200),50)
def dark(c): return cworld(c,on=0)
@shot('v1',112)
def v1(f):
    """closing time for everybody else"""
    g=two(f); A=bg('v1a',dark,CAMv); B=bg('v1b',cworld,CAMv); on=(g>=74 and not 77<=g<79 and not 82<=g<86) or g>=88; im=(B if on else A).copy(); t=E_('io',g/64.)
    # the last of the day
    day=np.array([1.22,1.10,.86],np.float32); nt=np.array([.66,.66,.86],np.float32); k=day*(1-t)+nt*t if g<74 else (nt if not on else np.array([1.,1.,1.],np.float32)); sun=(1716,keys(g,[(0,300),(64,640,'io')])); im0=im
    if g<70:
        fx=Fx(); fx.poly(ell_(sun[0],sun[1],104,104,50),'#ffd070'); fx.poly(ell_(sun[0],sun[1],86,86,50),'#ffe9a8'); im=lay(im,fx); q9='cw_v1m'
        if q9 not in _bg: gm=np.zeros((H,W),np.uint8); gm[int(CAMv.pr(V(0,0,-3000))[0][1])-86:]=255; _bg[q9]=cv2.GaussianBlur(gm,(0,0),.8)
        M9=(_bg[q9]/255.)[...,None]; im=(im0*M9+im*(1-M9)).astype(np.uint8); im=glow(im,sun[0],sun[1],620,'#ffb060',.55*(1-t))
    im=np.clip(im.astype(np.float32)*k,0,255).astype(np.uint8)
    # he goes to the switch as if it were a ceremony
    m=Mod(); w=g<56; u=keys(g,[(10,0),(56,1,'lin' if 0 else 'io')]) if g>=10 else 0; X=-640+500*u; a=(X+640)*.050; ph=keys(g,[(60,0),(68,1,'io'),(72,1.1),(74,1.25,'snap'),(90,1.25),(96,.0,'io')]) if g>=60 else 0; sx=-86
    p=dict(root=(0,86+3*abs(math.cos(a)),0),hd=(0,170+2*math.sin(2*a),14),Ra=(-9,10+20*max(0,math.cos(a)),24*math.sin(a)),La=(9,10+20*max(0,-math.cos(a)),-24*math.sin(a)),Rh=(-20,86,-12),Lh=(20,86,-12),Rk='fist',Lk='fist',crest=.15,face=dict(open=.8,look=(0,0),brow=(-.1,.5))) if w else dict(root=(0,86,0),hd=(0,172,10),Lh=lp((20,86,20),(44,122,26),min(1,ph)),Lk='open' if ph>.5 else 'fist',Lf=(1,.1,.2) if ph>.5 else None,crest=.15 if g<90 else .5,face=dict(open=.9,look=(.5,0) if g<90 else (0,.6),brow=(.1,.4) if g<78 else (.8,-.1) if g<88 else (.2,.6)),hea=(20,0,0) if g<86 else (0,-14,0))
    heron(HE(p,X if w else -140,-60,70 if w else 10),m); m.box((sx,122,-190),np.eye(3),(11,15,5),2,CHR9,'sw','b',None,0); m.box((sx,122+(7 if g<74 else -7),-183),rot(0,(-28 if g<74 else 28),0),(3,9,3),1,BRSR,'sw','l',None,0)
    seat(m,60,20,-10,dict(face=dict(open=0 if g<90 or 100<=g else .3),hea=(0,10+2*math.sin(g*.13),6) if g<90 or g>=100 else (0,0,0))); im=show(im,m,CAMv,LO(lw=4.4,pal=PALS if on else tint(PALW,tuple(.86*q for q in k),tuple(.74*q for q in k)))); fx=Fx()
    if 74<=g<80: q=CAMv.pr(V(sx,122,-180))[0]; ploing(fx,q[0],q[1],60+7*(g-74),8,7)
    im=lay(im,fx); q=CAMv.pr(V(-443,400,-150))[0]; im=glow(im,q[0],q[1],420,'#ff9ac0',.26) if on else im; return gr(im)
def soapy(im,g,seed): return im
def soap9(fx,g,seed,n=40):
    r=random.Random(seed); B=[(r.uniform(-60,W+60),r.uniform(-40,H+40)+g*1.0,r.uniform(60,170)) for _ in range(n)]; [fx.poly(ell_(a,b,q*1.06+4,q+4),'#7fb0c8') for a,b,q in B]; [fx.poly(ell_(a,b,q*1.06,q),'#f4fbff') for a,b,q in B]; [fx.poly(ell_(a-q*.25,b-q*.3,q*.3,q*.2),'#d8f0fa') for a,b,q in B]
CV=Cam((0,96,210),(0,92,0),44)
def cust(i,g):
    """one of the five, full in the window"""
    im=bg('v2%d'%(i%2),lambda c:cv2.GaussianBlur(cworld(Cam((60 if i%2 else -120,120,330),(30 if i%2 else -80,140,-200),52)),(0,0),2.8),CV); m=Mod(); b=math.sin(g*.7)
    if i==0: beetle(m,0,-30,0,1.05,g,1.5*b,1,1,poof=.9+.1*b,face=dict(smile=1.7)); return show(im,m,CV,LO(lw=5.2,ground=None))
    if i==1: tail_=Fx(); tail(tail_,(1130,420),-.7,900,190,g,13,5,.5); im=lay(im,tail_); comet(m,(0,92,0),.62,rot(-12,0,4*b),0.,dict(froh=1,mouth='lach')); return show(im,m,CV,LO(lw=5.2,ground=None))
    if i==2: ghost(m,(0,12+3*b,0),rot(6,0,4*b),1.12,g,dict(open=0,froh=1,mo=3),ROS,(-40,96+6*b,20),(40,96-6*b,20),lab=0); return show(im,m,CV,LO(lw=5.2,ground=None))
    if i==3: return pup(im,(960,560+16*b),250,g,dict(froh=1,mouth='open',tongue=1),-.12,1.,ln=.9,sq=1+.05*b)
    im=moon9(im,960,540,330,dict(look=(0,.1),mouth='line',open=0 if g%24>18 else 1.)); fx=Fx(); [glint(fx,(960+x,540+y),70*max(0,math.sin(g*.5+j*2))) for j,(x,y) in enumerate(((-250,-190),(230,-240),(270,140)))]; return lay(im,fx)
@shot('v2',150)
def v2(f):
    """next, please"""
    g=f; per=30; i=min(4,g//per); u=g%per; im=cust(i,two(f)); L=Fx(); soap9(L,u,i+1); L=L.a.copy(); x=-200+(W+520)*E_('io',(u-3)/13.) if i%2==0 else W+200-(W+520)*E_('io',(u-3)/13.)
    if u<17:
        yy=np.arange(H)[:,None]; xx=np.arange(W)[None]; edge=x+(-(yy-H/2)*.16); L[(xx<edge) if i%2==0 else (xx>edge)]=0; im=over(im,L); m=Mod(); d=1 if i%2==0 else -1; w=CV.at(max(-300,min(W+300,x)),H*.46,120); 
        w2=CV.at(max(-300,min(W+300,x)),H*.92,120); m.box(CV.at(x,H*.40,118),rot(0,0,d*9),(2.4,26,2),1.,PUPL,'sq','r',None,0); m.box(CV.at(x,H*.40,121),rot(0,0,d*9),(3.6,24,2.4),1.4,CHR9,'sq','b',None,0); m.cone(CV.at(x,H*.40,122),w2,3.,3.,CHR9,'sq','s',None,0); hand(m,V(w2)+V(3,-9,4),nz(V(-.3,1,-.2)),(-.3,0,-1),1,'fist','hq',GLV,GLV,1.5); m.cone(V(w2)+V(3,-9,4),V(w2)+V(30,-60,20),7.5,10,FUR,'hq','a',None,0); im=show(im,m,CV,LO(lw=5.2,ground=None))
    if u>=26: k=(u-25)/5.; F9=Fx(); soap9(F9,-(H+200)*(1-k),i+2); im=over(im,F9.a)
    return gr(im)
CV3=Cam((30,34,330),(8,112,-40),50)
@shot('v3',66)
def v3(f):
    """the staff"""
    g=two(f); im=bg('v3',cworld,CV3); m=Mod(); u=keys(g,[(0,0),(8,1.15,'out'),(14,1.,'io')]); b=math.sin(g*.52)
    o=heron(HE(dict(hd=(0,172+4*u,6),hea=(-24*u,-6,0),R=(-14*u,-4,0),Rh=lp((-30,74,12),(-34,70,26),u),Lh=lp((30,74,12),(26,150,18),u),Rk='fist',Lk='fist',Lf=(0,1,.1),crest=.5*u,face=dict(open=.8,look=(-.2,.1),brow=(-.2,.8))),-60,0,10),m)[1]; broom(m,V(o['arm']['L'][2])+V(4,60,2),V(o['arm']['L'][2])+V(-2,-116,4))
    y=30<=g<50; capy(CA(dict(Rh=(-28,46,22),Lh=(30,48,24) if not y else (12,86,38),Lk='relax',hea=(8,0 if not y else -14,0),jaw=(1. if y else 0),face=dict(open=.42 if not y else 0,look=(0,0),mouth='flat' if not y else 'o'),sw=2*b,straw=0 if y else 1),62,20,-8),m); bucket(m,(0,0,60),1.); m.box((0,30,58),rot(0,0,70+4*b),(4,14,4),1.6,SPNG_,'sp0','s',None,0) if 0 else sponge(m,(0,32,60),rot(20,0,12),1.1); im=show(im,m,CV3,LO(lw=5.2)); fx=Fx()
    if g<10: ploing(fx,960,560,560+30*g,18,14)
    return gr(lay(im,fx))
GL={'N':([[(0,1),(0,0),(.72,1),(.72,0)]],.72),'I':([[(0,0),(0,1)]],0),'G':([[(.74,.18),(.52,0),(.20,.02),(0,.30),(0,.70),(.20,.98),(.52,1),(.76,.80),(.76,.52),(.44,.52)]],.76),'H':([[(0,0),(0,1)],[(.68,0),(.68,1)],[(0,.5),(.68,.5)]],.68),'T':([[(0,0),(.76,0)],[(.38,0),(.38,1)]],.76),'W':([[(0,0),(.22,1),(.50,.34),(.78,1),(1.,0)]],1.),'A':([[(0,1),(.38,0),(.76,1)],[(.14,.66),(.62,.66)]],.76),'S':([[(.68,.16),(.48,0),(.20,0),(.02,.18),(.08,.40),(.36,.50),(.62,.60),(.70,.82),(.52,1),(.20,1),(0,.84)]],.70)}
def neon(fx,word,x,y,h,gap,c,on):
    """glass tubes, bent by hand. on: how bright each letter is"""
    for i,ch_ in enumerate(word):
        L,w=GL[ch_]; b=on[i]; cc=(lerp9('#4a4478',c[0],b),lerp9('#6a64a0',c[1],b))
        for P_ in L:
            q=curve([(x+a*h,y+d*h) for a,d in P_],False,2.)[0] if len(P_)>4 else np.array([(x+a*h,y+d*h) for a,d in P_],float); T_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; n=max(8,int(T_[-1]/5)); s=np.linspace(0,T_[-1],n); q=np.stack([np.interp(s,T_,q[:,k]) for k in(0,1)],1)
            for wd,col_ in((30,INK9),(21,cc[0]),(8,cc[1])): fx.ink(q,np.full(n,wd/2.),col_); [fx.poly(ell_(*e,wd/2.,wd/2.,15),col_) for e in(q[0],q[-1])]
        x+=w*h+gap
    return x
def wide9(word,h,gap): return sum(GL[c][1]*h+gap for c in word)-gap
CV4=Cam((0,70,900),(0,300,-200),52)
@shot('v4',140)
def v4(f):
    """one of them always needs a kick"""
    g=two(f); im=bg('v4',lambda c:cworld(c,sg=0),CV4); W1_,W2_='NIGHT','WASH'; h=212; gap=62; x1=(W-wide9(W1_,h,gap))/2; x2=(W-wide9(W2_,h,gap))/2; on1=[1. if g>=8+i*5 else 0. for i in range(5)]; on2=[1. if g>=36+i*5 else 0. for i in range(4)]
    kick=g>=92
    if g>=36+2*5 and not kick: on2[2]=1. if (g%14)<3 and g>50 else .12
    if 92<=g<94: on2[2]=.5
    alln=sum(on1)+sum(on2); im=np.clip(im.astype(np.float32)*(.70+.034*alln),0,255).astype(np.uint8); fx=Fx()
    # a scaffold holds it up
    for x in(x1+40,W-x1-40): fx.ink(np.array([(x,90),(x,820)],float),13,INK9); fx.ink(np.array([(x,90),(x,820)],float),8,'#5a5a88')
    [ (fx.ink(np.array([(x1-20,y),(W-x1+20,y)],float),11,INK9),fx.ink(np.array([(x1-20,y),(W-x1+20,y)],float),7,'#5a5a88')) for y in(66+h*.5,66+h*1.62+24)]
    neon(fx,W1_,x1,66,h,gap,('#ff7ab0','#ffe0ee'),on1); neon(fx,W2_,x2,66+h*1.16,h,gap,('#6af0dc','#e8fffa'),on2); im=lay(im,fx); im=glow(im,960,66+h*.5,760,'#ff8ab8',.10*sum(on1)/5*1.6); im=glow(im,960,66+h*1.7,640,'#7af0e0',.10*sum(on2)/4*1.6)
    m=Mod(); lk=54<=g; run=62<=g<86; X=keys(g,[(62,-210),(86,86,'io')]) if g>=62 else -210; a=g*.9 if run else 0; kf=keys(g,[(86,0),(90,-.6,'io'),(92,1.2,'snap'),(100,0,'io')]) if 86<=g<100 else 0; pz=g>=104
    q=dict(root=(0,86+3*abs(math.cos(a))*run,0),hd=(0,172,8),hea=((26 if g<62 else 40) if lk and not pz else 0,-26 if lk and not kick else -6,0),Ra=(-10,10+22*max(0,math.cos(a))*run,26*math.sin(a)*run),La=lp((10,10+22*max(0,-math.cos(a))*run,-26*math.sin(a)*run),(46,42,20),max(0,kf)) if kf>0 else (10-20*max(0,-kf),10+20*max(0,-kf),-26*math.sin(a)*run-20*max(0,-kf)),Rh=(-28,74,14),Lh=(28,74,14) if not pz else (24,150,20),Lk='relax' if not pz else 'open',Lf=None if not pz else (.3,1,.2),crest=.2+.4*lk,face=dict(open=.9,look=(.4,.8) if lk and not kick else (0,0),brow=(.4,.4) if not kick else (-.3,.9)))
    heron(HE(q,X,40,0 if not run else 78),m); br=math.sin(g*.13); m.cone((128,0,40),(128,150,40),4,4,CHR9,'pl','p',None,0); seat(m,-60,60,-6,dict(face=dict(open=0 if not 94<=g<106 else .42,look=(.4,.6)),hea=(0,10+2*br,6) if not 94<=g<106 else (0,-6,0),sw=2*br)); im=show(im,m,CV4,LO(lw=4.6)); fx=Fx()
    if 92<=g<100: c=CV4.pr(V(124,46,50))[0]; ploing(fx,c[0],c[1],70+8*(g-92),9,8)
    if 94<=g<108: [glint(fx,(x2+wide9(W2_[:2],h,gap)+gap+w*h,66+h*1.16+d*h),60*(1-abs(g-99)/8.)) for w,d in((.4,0),(.05,.9),(.75,.8))]
    return gr(lay(im,fx),shake(f,92,7,8,1) if 92<=f<100 else (0,0))
ORDV='v1 v2 v3 v4'.split()
if __name__=='__main__':
    t=0
    for n in ORDV: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
