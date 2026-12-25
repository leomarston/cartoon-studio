"""New places for the camera in the scenes A made: the same frames and beats, seen from somewhere else. One function a setup, t from 0.
python3 looks_a.py name:frames ... -> looks_a.png"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'chase2','..'+os.sep+'toon2','.')]
from apart import *
from places import U_
from closeups import fur,lobed,lit,muzzle,eyes2,tick,SHD,RIM
from stage import Cam,plane,stand,floorp,wallp,blot
from props_b import cookiebtn
from mote import button,puddle
from hall import hall,stagethings
import hall as HL,set2 as S2
def K_(t,*L): return KF(t,list(L))
def shade(c,X,Y,rx,ry,a=.4,col='#120A12'): c.drawPath(topath(np.array([(X+rx*cos(q),Y+ry*sin(q)) for q in np.linspace(0,2*pi,30,endpoint=False)])),fillp(col,a))
def bigeye(P,c,x,y,rx,ry,o,look,lidcol=FU,low=0.,sleepy=0.,pup=1.,tilt=0.):
    """an eye as big as a window, with a heavy lid of fur. o 0 shut .. 1 open"""
    E=[(x+rx*cos(a),y+ry*sin(a)) for a in np.linspace(0,2*pi,30,endpoint=False)];X=P.shape(E,WH)
    def ins():
        px,py=x+look[0]*rx*.52,y+look[1]*ry*.5;P.fill([(px+rx*.27*pup*cos(a),py+rx*.36*pup*sin(a)) for a in np.linspace(0,2*pi,24,endpoint=False)],INK);P.fill([(px+rx*.09+rx*.07*cos(a),py-rx*.16+rx*.09*sin(a)) for a in np.linspace(0,2*pi,12,endpoint=False)],'#FBF7EE')
        P.fill([(x-rx*1.1,y-ry*1.1,0),(x+rx*1.1,y-ry*1.1,0),(x+rx*1.1,y-ry*.62,0),(x,y-ry*.78),(x-rx*1.1,y-ry*.62,0)],'#B9A9C6',.35)
        yy=y-ry+2*ry*(1-o);d=ry*(.10+.16*sleepy);L=[(x-rx*1.3,y-ry*1.4,0),(x+rx*1.3,y-ry*1.4,0),(x+rx*1.3,yy-tilt*ry,0),(x+rx*.5,yy+d),(x-rx*.4,yy+d),(x-rx*1.3,yy+tilt*ry,0)];P.fill(L,lidcol);P.fill([(q[0],q[1]-ry*.12,*q[2:]) for q in L],SHD,.35);P.line([L[5][:2],L[4],L[3],L[2][:2]],P.w*1.3,(0,0));[P.line([(x-rx*(.62-.1*i),yy-ry*(.14+.15*i)),(x,yy-ry*(.05+.15*i)),(x+rx*(.60-.1*i),yy-ry*(.16+.15*i))],P.w*.75,(.4,.4)) for i in range(2) if o<.93]
        if low>0: yy=y+ry-2*ry*low;P.fill([(x-rx*1.2,y+ry*1.3,0),(x+rx*1.2,y+ry*1.3,0),(x+rx*1.2,yy+8,0),(x,yy-10),(x-rx*1.2,yy+8,0)],lidcol);P.line([(x-rx*1.2,yy+8),(x,yy-10),(x+rx*1.2,yy+8)],P.w*1.1,(0,0))
    P.clip(X,ins)
def faceclose(c,t,o,look,x=960.,y=520.,s=1.,brow=0.,mouth=None,w=9.,stripe=True,low=(0,0),pup=1.):
    """nothing but fur, two eyes, a nose"""
    P=Pen(c,w,None,3);c.drawColor(C(FU))
    for i in range(46): a,b=1920*hs(i,41),1080*hs(i,42);tick(P,a,b,1.6+1.4*hs(i,43),-.3+.9*hs(i,44))
    c.save();c.translate(x,y);c.scale(s,s);c.translate(-960,-520)
    c.drawPath(topath(cr([(330,1180),(420,880),(700,760),(960,740),(1220,760),(1500,880),(1590,1180)],True)),fillp(LI,.9))
    bigeye(P,c,1218,470,236,300,o[1],look,low=low[1],sleepy=.5,pup=pup,tilt=-.05+brow);bigeye(P,c,712,486,262,330,o[0],look,low=low[0],sleepy=.5,pup=pup,tilt=.05-brow);muzzle(P,c,960,930,2.9)
    c.restore()
    if stripe:
        q=skia.Paint(Color=C('#FFC98A',.20),BlendMode=skia.BlendMode.kScreen,AntiAlias=True);[c.drawPath(topath(np.array([(a,-20),(a+w_,-20),(a+w_-420,1100),(a-420,1100)])),q) for a,w_ in((520,150),(930,210),(1500,130))]
# ---------------------------------------------------------------- morning
def m2_eye(t):
    """t 0..36. Seven o'clock, from as near as his pillow. One eye tries first"""
    fr=Frame('#000000');c=fr.c;j=(3 if t%4<2 else -3)*(5<=t<9)
    o0=K_(t,(0,0.),(8,0.),(10,.30,'out'),(13,.18),(15,.18),(17,.52,'out'),(25,.52),(26,.02,'in'),(28,.02),(30,.60,'out'),(99,.60));o1=K_(t,(0,0.),(19,0.),(21,.34,'out'),(25,.30),(26,.02,'in'),(28,.02),(30,.46,'out'),(99,.46))
    lk=(0.,.9) if t<17 else (-.55,.35) if t<22 else (.05,.30) if t<26 else (0.,.05);faceclose(c,t,(o0,o1),lk,960+j,532+(8 if t<8 else 0),1.12);vignette(c,WARM,.75);return fr.arr()
def denp(cam,lit=1.,sl=0.,things=(),bed=True):
    """the den in real perspective: the floor, the match box, the fringe on the right with the day behind it. The wall with the collection is Z=0"""
    z=U_;fr=Frame(z.deep);c=fr.c
    with plane(c,floorp(cam)):
        c.drawRect(skia.Rect(-900,0,1500,2600),fillp(z.fl))
        for i in range(-9,16): c.drawRect(skia.Rect(i*110,0,i*110+110,2600),fillp((z.fl,z.fl2,z.fl3)[i%3]));c.drawRect(skia.Rect(i*110-3,0,i*110+3,2600),fillp(z.gap));[c.drawCircle(i*110+q,210+430*hs(i,3)+640*k,5,fillp(z.gap)) for q in(18,92) for k in range(3)]
        for i in range(9): x=-620+i*230;c.drawPath(topath(np.array([(x+560,0),(x+650+40*hs(i,2),0),(x-150+50*hs(i,2),2600),(x-330,2600)])),fillp(z.lit,.62*lit))
        for i in range(60): x,y=-700+1900*hs(i,51),60+1800*hs(i,52);r=5+8*hs(i,53);c.drawPath(topath(np.array([(x+r*cos(a),y+r*.8*sin(a)) for a in np.linspace(0,2*pi,7)])),fillp('#C98F58',.75))
    if bed:
        B=lambda x,y,q:cam.p(x,y,-q);P=Pen(c,6.);x0,x1,q0,q1=-560,-190,150,520;f=lambda L:[(*v,0) for v in L]
        c.drawPath(topath(np.array([B(x0+20,0,q0),B(x1+60,0,q0),B(x1+60,0,q1+60),B(x0+20,0,q1+60)])),fillp('#120A12',.45));P.shape(f([B(x0,0,q1),B(x1,0,q1),B(x1,90,q1),B(x0,90,q1)]),'#A8763E');P.shape(f([B(x1,0,q0),B(x1,0,q1),B(x1,90,q1),B(x1,90,q0)]),'#8A5A30');P.shape(f([B(x0,90,q0),B(x1,90,q0),B(x1,90,q1),B(x0,90,q1)]),'#D7CBD2');m=(x0+x1)/2+10;P.shape([(*B(m,96,q0-10),0),(*B(x1+16,96,q0-10),0),(*B(x1+22,92,q1+16),0),(*B(m+90,120,q1+22),),(*B(m-6,92,q1+16),0)],'#7C93AE');[P.line([B(m+30+i*50,104,q0+20),B(m+40+i*48,110,(q0+q1)/2),B(m+30+i*50,104,q1-10)],4.,(.2,.3),'#5E7690') for i in range(3)]
    return fr,c
def armup(c,A,B,s,w,kind='open',rot=0.,col=FU):
    """an arm that comes up at us: thin at the shoulder, the hand near"""
    P=Pen(c,w);m=((A[0]+B[0])/2+44*s,(A[1]+B[1])/2+52*s);P.tube([A,m,B],(26*s,36*s,50*s),col,ends=(False,False));hand(P,B[0],B[1],rot,kind,1,2.15*s,col)
def m3_wall(t):
    """t 0..26. From the wall, among the things: he comes up for his cap"""
    cam=Cam((-20,760,120),(0,150,-560),1050,5);fr,c=denp(cam);X,Z=60,-640;blot(c,cam,X+30,Z,150,110,'#120A12',.5)
    on=t>=24;st=K_(t,(0,0.),(5,0.),(9,1.,'out'),(14,1.),(18,.5),(22,.6),(24,-1.1,'in'),(27,.55,'out'),(30,.1),(99,.1));lk=(-.45,-1.) if not on else (0.,-1.) if t<30 else (.75,-.2)
    with stand(c,cam,X,Z,k=.62): fluff(c,0,0,1.55,5.,-1,seed=2,btn=0,hide='' if on else 'c',mouth='o' if 6<=t<13 else 'flat' if t<24 else 'smile',m=.6,look=lk,eye=(.06,.06) if 24<=t<27 or t in(30,31) else (1.1,1.1),turn=0.,nod=.42,stance=0.,sy=.92+.16*st,sx=1.04-.10*st,earN=(-.9,.5,1.),earF=(.9,.5,1.),hN=(-108,-40,'rest',.2),hF=(92,-60,'rest',0.) if t<5 or on else (62,-84,'rest',0.),fN=(-40,0,0.),fF=(40,0,0.))
    q=K_(t,(0,(1250,900)),(5,(1250,900)),(9,(1300,300),'out'),(14,(1310,310)),(18,(1190,150),'out'),(21,(1150,150)),(24,(1020,300),'in'),(99,(1020,300)));sh=cam.p(X-120,165,Z)
    capx,capy=(1336,262) if t<12 else (q[0]+30,q[1]-60)
    if on:                                                       # wham, and it sits
        if t<28: hx,hy=cam.p(X,330,Z);[dash(c,hx+cos(a)*(150+16*(t-24)),hy+sin(a)*(120+14*(t-24)),hx+cos(a)*(210+30*(t-24)),hy+sin(a)*(170+26*(t-24)),9,'#FFF1D0') for a in np.linspace(-2.7,-.45,6)]
    Pen(c,6.).line([(1336,-10),(1338,110),(1336,186)],4.,(0,0),'#6B4A52') if t<12 else None
    if not on: c.save();c.translate(capx,capy);c.rotate(4*sin(t*.5) if t<9 else -8);k_=4.3-1.7*min(1,max(0,t-14)/10.);c.scale(k_,k_);botcap(c,0,0,0,1.,2.2);c.restore()
    if 5<=t and not on: armup(c,sh,q,1.35,7.,'open' if t<11 else 'fist',-.15)
    # what else hangs here, so near that it is a shape
    for k,x,y,a,s in(('thimble',300,170,.1,4.8),('comb',1640,60,.35,4.4)): c.save();thing(c,k,x,y,a,s,6.);c.restore()
    vignette(c,WARM,.7);return fr.arr()
def m4_out(t):
    """t 0..30. From outside: a fringe like a curtain, two hands, a nose. Is anybody there?"""
    fr=Frame('#1A0F14');c=fr.c;P=Pen(c,7.);z=1.;v=K_(t,(0,0.),(6,0.),(9,.62,'out'),(12,.50),(20,.50),(23,1.,'out'),(99,1.))
    c.drawPath(topath(np.array([(-10,900),(1930,900),(1930,1090),(-10,1090)])),fillp('#C28B55'));[Pen(c,4.).stroke(np.array([(x,900),(960+(x-960)*1.5,1090)]),5.,False,col='#6A4028') for x in range(-200,2200,260)];c.drawPath(topath(np.array([(-10,900),(1930,900),(1930,930),(-10,930)])),fillp('#3A1D14',.6))
    X=960;pe=K_(t,(0,0.),(7,0.),(10,1.,'out'),(99,1.))
    if t>=6:
        lk=(-.95,.05) if t<14 else (.95,.05) if t<20 else (0.,.1);e=.08 if t in(14,15,20,21) else 1.05
        fluff(c,X,1010+60*(1-pe),2.7,7.,1,seed=1,btn=19,turn=0. if 0 else .15*lk[0],nod=0.,look=lk,eye=(e,e),mouth='flat' if t<21 else 'smile',stance=0.,earN=(-1.25,1.0,1.),earF=(1.25,1.0,1.),hN=(-150,-92,'fist',.3),hF=(150,-92,'fist',-.3),eN=.3,eF=-.3,sy=.98)
        c.save();c.clipRect(skia.Rect(0,0,1920,1080));c.restore()
    for i in range(-1,15):
        x=60+i*140;d=(x-X)/1.;k=math.exp(-(d/330.)**2);sx_=(1 if d>=0 else -1)*k*(150+230*v)*(v>0);sw=6*sin(i*1.7);yb=952-90*k*v
        L=[(x-74,-40,0),(x+74,-40,0),(x+66+sx_*.35,430),(x+36+sx_+sw,800),(x+sx_*1.1+sw,yb,0),(x-40+sx_+sw,800),(x-66+sx_*.35,430)];P.shape(L,('#B5743A','#A5652F')[i%2]);P.line([(x-18,120),(x-14+sx_*.4,520),(x-6+sx_+sw,780)],4.,(.2,.5),'#7E4A22')
    if t>=8:
        for sg in(-1,1): hx,hy=X+sg*(300+80*v),690;hand(P,hx,hy,sg*-.25,'fist',sg,2.7,FU)
    c.drawPath(topath(np.array([(-10,-10),(1930,-10),(1930,150),(-10,150)])),fillp('#8C2F36'));P.stroke(np.array([(-10,150),(1930,150)],float),8.,False);P.stroke(np.array([(-10,122),(1930,122)],float),4.,False,col='#6E2229')
    vignette(c,WARM,.5);return fr.arr()
# ---------------------------------------------------------------- apart
def cheek(c,hole=1.,w=9.):
    P=Pen(c,w,None,2);c.drawColor(C(FU))
    for i in range(30): a,b=1920*hs(i,61),1080*hs(i,62);tick(P,a,b,1.8+1.5*hs(i,63),-.3+.9*hs(i,64))
    c.drawPath(topath(cr([(-40,560),(180,520),(420,600),(520,800),(460,1120),(-40,1120)],True)),fillp(LI));P.line([(-20,556),(180,520),(420,600),(520,800),(476,1100)],w*.8,(0,.2));return P
def ribbon_(L,r): X=cr(L,False,8);d=np.gradient(X,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-9;N=np.c_[-d[:,1],d[:,0]]*r;return np.vstack([X+N,(X-N)[::-1]])
def a2_tie(t):
    """t 0..38. The place where it was. Two threads, two hands, and a bow that doesn't want to be one"""
    fr=Frame('#000000');c=fr.c;P=cheek(c);bx,by=1080.,520.;ping=t>=24
    bigeye(P,c,420,150,250,310,.95,(.95,.85) if t<24 else (.75,.55),pup=1. if t<24 else .7)
    P.shape([(bx+170*cos(a)*(1+.05*sin(5*a)),by+150*sin(a)*(1+.05*sin(4*a+1))) for a in np.linspace(0,2*pi,22,endpoint=False)],FUD);[P.line([(bx+170*cos(a),by+150*sin(a)),(bx+120*cos(a+.05),by+106*sin(a+.05)),(bx+64*cos(a+.1),by+56*sin(a+.1))],5.,(.1,.6)) for a in(.4,1.2,2.2,3.0,4.1,5.0,5.8)]
    j=0 if ping else 7*sin(t*1.57)*(4<=t);p=K_(t,(0,0.),(4,1.,'io'),(20,1.),(24,1.35,'in'),(26,3.2,'out'),(99,3.2));H=[(bx-150-60*p+j,by+130+20*p-j),(bx+150+60*p-j,by+120+16*p+j)]
    Y='#D9AE57'
    if not ping:                                                 # over, under, through
        k=(bx+4+j*.5,by+96);R=70+10*sin(t*.8)
        for q0,q1 in(((bx-24,by-10),H[0]),((bx+24,by+6),H[1])): X=cr([q0,(k[0]-(q0[0]-bx)*.8,k[1]-30),k,(k[0]+(q1[0]-k[0])*.5,k[1]+26),q1],False);P.stroke(X,24.,False);P.stroke(X,13.,False,col=Y)
        if t>=8: X=cr([k,(k[0]-R,k[1]-60),(k[0]-R*1.3,k[1]+4),(k[0]-10,k[1]+6)],False);P.stroke(X,24.,False);P.stroke(X,13.,False,col=Y)
        if t>=14: X=cr([k,(k[0]+R,k[1]-66),(k[0]+R*1.35,k[1]+2),(k[0]+10,k[1]+8)],False);P.stroke(X,24.,False);P.stroke(X,13.,False,col=Y)
    else:                                                        # ping
        u=t-24;a_=math.exp(-u*.22)*sin(u*1.5)
        for sg in(-1,1): X=cr([(bx+sg*24,by),(bx+sg*(60+30*a_),by+70),(bx+sg*(30-40*a_),by+150),(bx+sg*(86+50*a_),by+215)],False);P.stroke(X,24.,False,(0,.1));P.stroke(X,13.,False,(0,.1),col=Y)
        if u<6: [dash(c,bx+cos(a)*(190+22*u),by+40+sin(a)*(170+20*u),bx+cos(a)*(270+40*u),by+40+sin(a)*(240+36*u),13,'#FFF4DC') for a in np.linspace(.2,6.0,9)]
    for i,sg in enumerate((-1,1)): h=H[i];c.save();c.translate(-26,30);c.drawPath(topath(ribbon_([(h[0]+sg*420,h[1]+560),(h[0]+sg*190,h[1]+250),(h[0]+sg*30,h[1]+50)],64)),fillp(SHD,.75));c.restore();P.tube([(h[0]+sg*420,h[1]+560),(h[0]+sg*190,h[1]+250),(h[0]+sg*30,h[1]+50)],(120,112,96),FU,ends=(False,False));hand(P,h[0]+sg*20,h[1]+30,(-.7 if sg<0 else .7) if not ping else (-1.3 if sg<0 else 1.3),'fist' if not ping else 'open',sg,3.6,FU)
    vignette(c,WARM,.6);return fr.arr()
def a2_back(t):
    """t 0..26. From behind him: the wall, and one place on it that isn't empty because he took it down"""
    cam=(890,520,2.15);w=lwz(cam);fr,c,PL=home(t,cam,sl=-110.,lc='#D08048',fc=('#DE9A55','#BC7444'));tl=K_(t,(0,0.),(8,0.),(11,1.,'out'),(99,1.));import chase as CH
    if t>=10: k=min(1.,(t-10)/4.);[dash(c,884+cos(a)*(46+8*k),470+sin(a)*(46+8*k),884+cos(a)*(66+16*k),470+sin(a)*(66+16*k),5,'#F6E3B0',.9) for a in np.linspace(.3,5.9,7)] if t<17 else None
    up=K_(t,(0,(96,-60)),(9,(96,-60)),(12,(116,-214),'out'),(99,(112,-206)));CH.fback(c,760,1000-10*tl,1.75,w*1.1,0,cook=False,still=-.5+.45*tl,arms=lambda sg:((sg*92,-34),sg*.3,'rest') if sg<0 else ((up[0],up[1]),.15,'fist'))
    fr.end();vignette(c,WARM,.6);return fr.arr()
# ---------------------------------------------------------------- inside
def i4_top(t):
    """t 0..32. From the seam high above. This is how small he is. Which way?"""
    from above import pool,GR,GRL,fuzz,shade_
    from angles import fluff_top
    z=1.16;fr=Frame('#000000');c=fr.c;c.drawRect(skia.Rect(0,0,1920,1080),fillp(GR));c.save();c.translate(960,560);c.rotate(4);c.scale(z,z)
    for i in range(9): X=[(-1500+i*20,-900+i*215+60*sin(i*1.7)),(-800,-960+i*215+40*sin(i*2.3)),(-100,-880+i*215+50*sin(i*.9)),(600,-950+i*215+40*sin(i*3.1)),(1500,-900+i*215)];S=cr(X,False,8);c.drawPath(topath(np.vstack([S,(S+np.array([10,54]))[::-1]])),fillp(GRL,.55))
    pool(c,1.)
    for i in range(54): x,y=-1150+2300*hs(i,1),-640+1280*hs(i,2);Pen(c,3.4).stroke(cr([(x,y),(x+18,y-10),(x+40,y-3)],False,4),3.4,False,(.4,.5),col='#4B2C3B',a=.45)
    P=Pen(c,6.);SD='#3E1F33';sh=lambda L:c.drawPath(shift(topath(cr(L,True,8)),44,58),fillp(SD,.55))
    G_=[(-820,420,0),(-790,120),(-812,-60),(-770,-96),(-724,-60),(-700,60),(-690,-170),(-650,-220),(-602,-176),(-596,50),(-560,-190),(-516,-226),(-474,-180),(-486,70),(-430,-90),(-392,-116),(-356,-72),(-380,150),(-330,170),(-250,60),(-206,54),(-196,100),(-270,250),(-370,400),(-400,470,0)];sh(G_);P.shape(G_,'#C9963C');P.line([(-780,380),(-600,400),(-420,420)],5.,(.2,.2),'#8E6528')
    for x,y,r in((560,-250,120),): E=ellp(x,y,r,r,26);sh(E);P.shape(E,'#C98F58');P.shape(ellp(x,y,r*.74,r*.74,24),'#7F9C93');[P.stroke(cr(ellp(x,y,r*q,r*q,20),True),4.,True,col='#5E7A72') for q in(.62,.50,.38)];P.shape(ellp(x,y,r*.24,r*.24,14),'#C98F58');P.shape(ellp(x,y,r*.11,r*.11,10),'#3A2832')
    kx,ky=250.,-120.;E=ellp(kx,ky,74,74,20);sh(E);P.shape(E,'#D9CFB8');P.shape(ellp(kx,ky,56,56,18),'#EFE6D2');P.shape([(kx-52,ky-18),(kx-10,ky-30),(kx+40,ky-22),(kx+52,ky),(kx+36,ky+22),(kx-12,ky+28),(kx-54,ky+16)],'#E2D7BE');P.line([(kx-34,ky),(kx+30,ky)],4.,(.2,.2),'#8E8370');P.stroke(cr(ellp(kx,ky,44,44,20),True),19.,True);P.stroke(cr(ellp(kx,ky,44,44,20),True),11.,True,col='#E0A93A');P.shape([(kx+44,ky-20,0),(kx+64,ky,0),(kx+44,ky+20,0),(kx+26,ky,0)],'#8FD0D8',5.)
    D_=[(470,190,0),(610,150,0),(650,290,0),(510,330,0)];sh(D_);P.shape(D_,'#E9DFC8');[P.fill(ellp(x,y,13,13,9),INK) for x,y in((520,204),(560,240),(600,276))];[coin(c,x,y,46*k,a,.96) for x,y,a,k in((-60,-330,.3,1.),(120,330,-.5,.9),(760,80,.8,.95))]
    a=K_(t,(0,pi*.5),(5,pi*.5),(8,-.5,'out'),(15,-.5),(18,pi*1.05,'out'),(24,pi*1.05),(27,pi*2.0,'out'),(99,pi*2.0));e=.25+.6*(t in(5,6,7,16,17,25,26))
    with shade_(c,16,40,1.9,.55,SD,.62): fluff(c,0,0,.98,5.,1,seed=1,btn=0,hide='ck',turn=1.,earN=(-.30,.5,1.),earF=(.20,.4,1.),hN=(-80,-40,'rest',.2),hF=(100,-40,'rest',-.1),eN=.8,eF=-.8)
    fluff_top(c,0,0,5.6,92,84,e,a,s=1.05);c.restore();HL.vigh(c,.6);return fr.arr()
def profile(c,x,y,s,w,flip=1,lean=0.,eye=1.,look=(.6,0.),nose=0.,sq=0.,ears=(-.5,-.3),hand_=None,mouth='flat',capp=False,sad=0.):
    """he from the side, really from the side: one eye, and a muzzle that sticks out"""
    c.save();c.translate(x,y);c.scale(s*flip,s);W=bender(.10*lean,210.,0.,1+.10*sq,1-.14*sq,-.06,lean);P=Pen(c,w/s,W,4)
    P.warp=None;foot(P,-24,-2,0.,1,1.05);P.warp=W;P.line([(-40,-190),(-70,-226),(-108,-232),(-130,-206),(-114,-186)],P.w*.62,(.0,.35))
    ear(P,-22,-196,ears[1],-.4,1.,far=True)
    B=[(-70,-14,.10),(-104,-52,.16),(-112,-96,-.34),(-104,-138,.16),(-78,-178,.18),(-34,-206,.16),(14,-210,.12),(56,-190,.08),(80,-150,.05),(86,-100,.10),(78,-52,.16),(46,-16,.10),(-10,-6,.08)];fur(P,c,B,.15,d=(-22,-18),rim=(4,6))
    P.fill([(20,-20),(6,-56),(26,-92),(70,-104),(88,-88),(80,-50),(52,-18)],LI)
    m=nose*10;Z=[(44,-132),(84,-140),(122+m,-128),(134+m,-108),(122+m,-88),(84,-78),(48,-86)];P.shape(Z,LI);[P.fill(ellp(84+q[0],-106+q[1],3,3,8),FUD) for q in((0,0),(-14,8),(4,12))]
    if mouth=='o': P.shape(ellp(92,-82,9,11,12),'#3A1424')
    else: P.line([(118+m,-90),(96,-82),(72,-86 if mouth=='flat' else -92)],P.w*.9,(.1,.3))
    if mouth=='smile': P.shape([(98,-84,0),(98,-66),(112,-66),(114,-86,0)],WH,P.w*.8)
    P.shape([(112+m,-136),(134+m,-142),(146+m,-128),(136+m,-114),(118+m,-118)],PKD)
    if eye<.15: P.line([(30,-158),(48,-150),(68,-158)],P.w*1.3,(.2,.2))
    else:
        X=P.shape([(50+25*cos(a),-160+38*eye*sin(a)) for a in np.linspace(0,2*pi,20,endpoint=False)],WH);P.clip(X,lambda:P.fill([(50+look[0]*13+8.5*cos(a),-160+look[1]*20+13*sin(a)) for a in np.linspace(0,2*pi,14,endpoint=False)],INK))
    if sad: P.line([(24,-206),(44,-214-6*sad),(66,-222-10*sad)],P.w*1.5,(.3,.2))
    ear(P,-6,-200,ears[0],-.3,1.02);clip_(P,-64,-58,-.6,1.);P.fill(ellp(-30,-104,14,11,14),FUD);[P.line([(-30+q,-104),(-34+q*2,-88),(-28+q,-72),(-36+q*2,-62)],P.w*.7,(0,.4),'#C9A24A') for q in(-3,4)]
    P.warp=None;h=hand_ or (6,-26,'rest',.2);arm(P,(2,-92),h[:2],-.5,h[2],h[3],1,1.05);foot(P,20,0,0.,1,1.12);c.restore()
def i7_nose(t):
    """t 0..32. Nose to nose. The one has a nose, the other has a button"""
    cam=(1470,-396,4.1);w=lwz(cam)*1.25;fr,c=begin_(cam,t);g=-322.;ln=K_(t,(0,.02),(6,.02),(9,-.12,'out'),(12,.50,'in'),(20,.50),(22,-.18,'out'),(99,-.08));tc=12<=t<20
    X=1372.;MXx=1566.;shadow(c,X,g+3,104,8,HL_SH,.5);shadow(c,MXx+4,g+3,42,6,HL_SH,.5)
    profile(c,X,g,.86,w,1,lean=ln,eye=.1 if t in(6,7,20,21) else 1.12 if t>=22 else .95,look=(.85,.35) if t<22 else (.9,.1),nose=-.7 if tc else 0.,sq=1.9 if tc else 0.,ears=((-.75,-.45) if t<12 else (-1.0,-.7) if t<20 else (-.1,.1)),hand_=(40,-62,'fist',.4),mouth='flat' if t<22 else 'o' if t<26 else 'smile')
    ml=K_(t,(0,0.),(11,0.),(12,.16,'in'),(20,.16),(22,-.14,'out'),(28,0.));mote(c,MXx,g,1.12,w,-1,seed=2,button=False,lean=ml,tuft=(.25,.7,1.) if t<12 else (1.,.6,1.) if t<20 else (-.5,-.4,1.2),sx=.96,hN=(-26,-20),hF=(30,-20),sy=1. if t<22 else 1.08)
    P=Pen(c,w,None,1);bx,by=MXx-40-34*ml*0,g-46;E=lambda r,o=0.:[(bx+o+r*.30*cos(a),by+r*sin(a)) for a in np.linspace(0,2*pi,22,endpoint=False)];P.shape(E(25,5.),'#8E6528');P.shape(E(25),'#C9A24A');P.stroke(cr(E(17.5),True),w*.5,True,col='#8E6528');[P.fill([(bx-1+2.2*cos(a),by+q+5*(.15 if t in(12,13,14,15) else 1.)*sin(a)) for a in np.linspace(0,2*pi,10,endpoint=False)],INK) for q in(-7,7)]
    if 12<=t<17: u=t-12;[dash(c,bx-16+cos(a)*(16+3*u),by+sin(a)*(20+3*u),bx-16+cos(a)*(28+6*u),by+sin(a)*(34+6*u),2.6,'#FFF1D0') for a in(-2.3,-1.7,-1.1,1.1,1.7,2.3)]
    return finish(fr,cam,t,20)
def begin_(cam,t):
    from inside import begin
    return begin(cam,t,king_=False)
from inside import finish,SH as HL_SH,flakes as iflakes
def i9_pov(t):
    """t 0..26. What it sees, through the two holes of a button that isn't its own. A hand comes, and it is very large"""
    fr=Frame('#7A2F33');c=fr.c;[c.drawPath(topath(np.array([(a,-20),(a+w_,-20),(a+w_*1.2-120,1100),(a-120,1100)])),fillp('#8F3B3A',.8)) for a,w_ in((60,170),(420,220),(1300,200),(1680,160))];P=Pen(c,9.,None,2)
    sad=1.;B=[(330,1140,.05),(290,820,.12),(250,560,.14),(320,300,.14),(520,120,.12),(800,40,.10),(1120,40,.10),(1400,120,.12),(1600,300,.14),(1670,560,.14),(1630,820,.12),(1590,1140,.05)];fur(P,c,B,.12)
    for sg in(-1,1): X0=960+sg*250;P.shape([(X0-70,110),(X0+sg*110-70,-90),(X0+sg*230,-190),(X0+sg*250+60,-60),(X0+70,150)],FU)
    P.fill([(560,1120),(600,860),(780,720),(960,700),(1140,720),(1320,860),(1360,1120)],LI);lk=(0.,.35) if t<14 else (.35,.75)
    bigeye(P,c,1190,430,190,250,.86,lk,pup=.95,tilt=-.14);bigeye(P,c,750,440,206,268,.86,lk,pup=.95,tilt=.14)
    for sg in(-1,1): P.shape([(960+sg*90,96),(960+sg*230,96),(960+sg*400,190,0),(960+sg*250,150),(960+sg*96,140)],INK,1.)
    muzzle(P,c,960,800,2.6)
    k=K_(t,(0,0.),(6,0.),(12,.55,'out'),(16,.50),(26,1.,'in'));h=(1740-620*k,1260-560*k);s=2.6+5.2*k;P.tube([(2100,1500),(h[0]+300,h[1]+320),(h[0]+60,h[1]+70)],(40*s,44*s,40*s),FU,ends=(False,False));hand(P,h[0],h[1],-1.15,'open',-1,s*.8,FU)
    M=skia.Path();M.addRect(skia.Rect(-10,-10,1930,1090));bl_=(.10 if t in(8,9) else 1.)
    for x in(600,1320): M.addPath(topath(np.array([(x+318*cos(a),540+430*bl_*sin(a)) for a in np.linspace(0,2*pi,60,endpoint=False)])))
    M.setFillType(skia.PathFillType.kEvenOdd);c.drawPath(M,fillp('#1C1012'))
    for x in(600,1320): Q=np.array([(x+318*cos(a),540+430*bl_*sin(a)) for a in np.linspace(0,2*pi,60,endpoint=False)]);P.stroke(Q,34.,True,col='#8E6528');P.stroke(Q*np.array([1,1])+np.array([0,-10]),9.,True,col='#D9AE57')
    return fr.arr()
def moteback(c,x,y,s,w,**k): mote(c,x,y,s,w,1,seed=2,button=False,**k)
def e1_back(t):
    """t 0..44. From behind them: two small shapes, and the whole hall"""
    from inside import gy
    cam=(1400,-640,1.30);w=lwz(cam)*1.2;fr=Frame('#000000');fr.world(cam);c=fr.c;hall(c,cam,t,0.,1.);X,M=1330.,1500.;import chase as CH;q=t>=6 and 1 or 0
    H=cr([(300,-150),(800,-262),(1200,-318),(1500,-330),(1800,-300),(2300,-180),(2700,60),(200,60)],True);c.drawPath(topath(H),fillp('#7C5F78'));Pen(c,w).stroke(H,w*1.1,True,col='#2A1220');c.drawPath(topath(np.vstack([cr([(800,-258),(1200,-314),(1500,-326),(1800,-296)],False),cr([(1800,-280),(1500,-306),(1200,-294),(800,-240)],False)])),fillp('#B58F9F',.8))
    d=K_(t,(0,0.),(14,0.),(17,1.,'out'),(99,1.));u=K_(t,(0,0.),(24,0.),(27,1.,'out'),(99,1.));sh=(4 if t%4<2 else -4)*(14<=t<24)*max(0,1-(t-14)/10.)
    shadow(c,X,-318,130,10,'#2A1220',.5);shadow(c,M,-322,56,8,'#2A1220',.5)
    CH.fback(c,X+sh,-316,1.18,w,0,cook=False,capp=False,still=-.35 if t<14 else .25 if t<24 else -.2,arms=lambda sg:((sg*92,-30),sg*.3,'rest') if sg<0 or not u else ((132,-54),.5,'rest'))
    moteback(c,M-28*u+sh,-320,1.35,w,tuft=(.25,.7,1.) if t<14 else (-.2,-.1,1.25) if t<24 else (-.55,.5,1.),lean=-.18*u,sy=1.+.10*(14<=t<18),hN=(-28,-20),hF=(30,-20))
    HL.snow(c,cam,t,40);fr.end();HL.vigh(c,.6);return fr.arr()
# ---------------------------------------------------------------- the snow
def e11_snow(t):
    """t 0..34. From down in it: something looks out"""
    fr=Frame('#2C2F4A');c=fr.c;P=Pen(c,8.,None,1);[c.drawRect(skia.Rect(120+i*150,-10,196+i*150,560),fillp('#363A5C')) for i in range(13)];c.drawPath(topath(np.array([(700,-10),(1020,-10),(760,560),(440,560)])),fillp('#8C9DC8',.55));c.drawPath(topath(np.array([(1060,-10),(1340,-10),(1080,560),(800,560)])),fillp('#8C9DC8',.55))
    def dr(y,col,lit_,sd,a=60): X=cr([(-60,y+a*sin(sd)),(420,y-a*.7*sin(sd*2+1)),(900,y+a*.5*sin(sd*3)),(1400,y-a*sin(sd+2)),(1980,y+a*.4)],False,10);c.drawPath(topath(np.vstack([X,[[1980,1200],[-60,1200]]])),fillp(col));c.drawPath(topath(np.vstack([X,(X+np.array([0,26]))[::-1]])),fillp(lit_));P.stroke(X,7.,False,col='#2A2740')
    dr(520,'#8F8AAC','#B7B0CE',.4);dr(600,'#A8A2C0','#CFC8E0',1.7)
    v=K_(t,(0,0.),(2,0.),(4,1.14,'out'),(7,.93),(9,1.),(99,1.));lk=(-.9,.0) if t<11 else (.9,.0) if t<24 else (0.,.1);o=.05 if t in(10,11,23,24) else 1.
    # the little one, behind, already here
    mote(c,560,790,3.1,8.,1,seed=2,tuft=(.2,.4,1.2) if t<4 else (-.4,-.3,1.35),eye=(1.3,1.3) if t>=4 else (1.,1.),look=(.95,.1),sy=1. if t<4 else 1.14 if t<8 else 1.05,hN=(-30,-20),hF=(32,-22) if t<4 else (44,-46))
    x0,y0=1180,1010-300*v
    if v>0:
        for sg,r,rr in((1,136,176),(-1,152,196)): x=x0+sg*150;X=P.shape([(x+r*cos(a),y0+rr*sin(a)) for a in np.linspace(0,2*pi,30,endpoint=False)],WH);P.clip(X,lambda:(P.fill([(x+lk[0]*r*.5+r*.28*cos(a),y0+lk[1]*rr*.5+r*.38*sin(a)) for a in np.linspace(0,2*pi,22,endpoint=False)],INK),o<.5 and P.fill([(x-r*1.2,y0-rr*1.2,0),(x+r*1.2,y0-rr*1.2,0),(x+r*1.2,y0+rr*.7,0),(x-r*1.2,y0+rr*.7,0)],FU)));o<.5 and P.line([(x-r,y0+rr*.62),(x,y0+rr*.80),(x+r,y0+rr*.62)],10.,(.1,.1))
        cap_=[(x0-344,y0-64),(x0-260,y0-190),(x0-120,y0-250),(x0+20,y0-216),(x0+180,y0-236),(x0+290,y0-160),(x0+326,y0-56),(x0+230,y0-104),(x0+120,y0-116),(x0+4,y0-96),(x0-130,y0-126),(x0-250,y0-112)];P.shape(cap_,'#DDD6EA')
        if t<16: [lintbit(c,x0-260+130*i,y0-240+5*max(0,t-4)**1.5+30*(i%2),16,.6*i,4.,i) for i in range(5)]
    dr(930,'#BDB6D2','#E6E0F0',2.9,44)
    lintf(c,t);nvig(c,.55);return fr.arr()
def e12_ear(t):
    """t 0..28. That thing in his hand. It is soft. It is his"""
    from night import _LT as LT_;fr=Frame('#000000');c=fr.c;q=skia.Paint();q.setColorFilter(LT_('#B9BAD8','#06060F'));c.saveLayer(None,q)
    lk=(.75,.55) if t<9 else (.85,.35) if t<18 else (0.,.05);o=(.03,.03) if t in(8,9,17,18) else (.92,.92) if t<18 else (.60,.60)
    faceclose(c,t,o,lk,840,540+(26 if t>=18 else 0),1.06,brow=.10 if t<18 else .16,stripe=False,pup=1. if t<18 else .85);P=Pen(c,9.,None,2)
    for sg in(-1,1): d=0 if t<9 else 24;P.shape([(840+sg*110,150-d),(840+sg*250,120-d*.3),(840+sg*430,190+d,0),(840+sg*270,172-d*.2),(840+sg*116,196-d)],INK,1.)
    # the ear: it comes up, straight, and then it does what it always does
    up=K_(t,(0,520.),(4,0.,'out'),(99,0.));lp=K_(t,(0,0.),(9,0.),(12,1.15,'out'),(15,.9),(17,1.),(99,1.));bx,by=1560,1010+up;S=[];x,y,an=bx,by,-pi/2-.12
    for i in range(9): S.append((x,y,an));x+=cos(an)*106;y+=sin(an)*106;an+=lp*(.04+.115*i)*.95
    wd=[60,96,124,136,132,116,92,60,20];L=[(a_[0]+sin(a_[2])*v,a_[1]-cos(a_[2])*v) for a_,v in zip(S,wd)];R=[(a_[0]-sin(a_[2])*v,a_[1]+cos(a_[2])*v) for a_,v in zip(S,wd)]
    c.save();c.translate(-34,40);c.drawPath(topath(cr(L+[(S[-1][0]+cos(an)*40,S[-1][1]+sin(an)*40,0)]+R[::-1],True)),fillp(SHD,.6));c.restore()
    P.shape(L+[(S[-1][0]+cos(an)*40,S[-1][1]+sin(an)*40,0)]+R[::-1],FU);P.fill([(a_[0]+sin(a_[2])*v*.52,a_[1]-cos(a_[2])*v*.52) for a_,v in zip(S[1:8],wd[1:8])]+[(a_[0]-sin(a_[2])*v*.52,a_[1]+cos(a_[2])*v*.52) for a_,v in list(zip(S[1:8],wd[1:8]))[::-1]],FUD)
    hand(P,bx+10,by-40,-.1,'fist',1,4.4,FU);P.tube([(bx+30,by+30),(bx+60,by+260)],(150,160),FU,ends=(False,False));[P.line([(bx-70+34*i,by+44),(bx-60+34*i,by+58+10*(i%2)),(bx-52+34*i,by+46)],6.,(.2,.3)) for i in range(5)]
    c.restore();lintf(c,t);nvig(c,.6);return fr.arr()
def lintf(c,t):
    for i in range(26): x=1920*hs(i,71)+16*sin(t*.05+i);y=(1080*hs(i,72)+t*(1.4+2*hs(i,73)))%1100;r=3+7*hs(i,74)**2;c.drawPath(circle(x,y,r,r*.8),fillp('#E4DEEA',.8))
# ---------------------------------------------------------------- dawn
def d7_wall(t):
    """t 0..36. From the place where the button used to hang: it hangs there again. And far below, somebody who can't believe it"""
    cam=Cam((60,700,110),(40,120,-560),1050,-4);fr,c=denp(cam);X,Z=-40,-600;blot(c,cam,X+30,Z,150,110,'#120A12',.5);jo=t>=22
    with stand(c,cam,X,Z,k=.62):
        fluff(c,0,0,1.45,5.,-1,seed=2,btn=0,mouth='flat' if t<12 else 'o' if t<22 else 'smile',m=.7,look=(-.75,.4) if t<10 else (.12,-1.),eye=((.08,.08) if t in(10,11,20,21) else (1.15,1.15)),hide='e',turn=0. if t>=10 else .6,nod=.42 if t>=10 else 0.,stance=0.,sy=.98 if not jo else 1.05,earN=(-.3,.3,1.),earF=(.3,.3,1.) if t<22 else (.12,.1,1.08),hN=(-100,-40,'rest',.2) if not jo else (-66,-92,'flat',.5),hF=(100,-40,'rest',-.2) if not jo else (66,-92,'flat',-.5),fN=(-40,0,0.),fF=(40,0,0.))
        from escape import bellyear,EA,EB,EL                     # one ear is on his hip, here too
        c.save();c.scale(-1,1);bellyear(c,0,0,1.45,lambda a_,b_:(a_,b_),EA+(.15 if t%8<4 else 0.)*(t>=22),EB,EL,w=5.);c.restore()
    sw=math.exp(-t*.10)*sin(t*.55)*.16;P=Pen(c,7.);nx,ny=1560,60;P.shape(ellp(nx,ny,20,18,14),'#A9A59A');c.save();c.translate(nx,ny);c.rotate(math.degrees(sw));mote(c,10,600,5.4,8.,-1,seed=2,tuft=(.02,.0,1.42),eye=(.45,.45) if t<16 else (.08,.08),look=(-.5,.7),hN=(-34,-12),hF=(36,-12),fN=(-13,8),fF=(17,7));c.restore();P.shape([(nx-16,ny-6),(nx+16,ny-6),(nx+12,ny+22),(nx-12,ny+22)],'#C9C3B4')
    if 2<=t<11: u=t-2;[dash(c,nx+cos(a)*(56+9*u),ny+10+sin(a)*(56+9*u),nx+cos(a)*(96+15*u),ny+10+sin(a)*(96+15*u),10,'#F6E3B0') for a in(1.2,1.9,2.6,3.2,.5,0.)]
    for k,x,y,a,s in(('stamp',300,120,-.08,4.2),): thing(c,k,x,y,a,s,6.)
    vignette(c,WARM,.7);return fr.arr()
def d8_tongue(t):
    """t 0..28. It smells so good. Nobody is looking. Except somebody"""
    fr=Frame('#000000');c=fr.c;P=cheek(c);bx,by=1180.,470.
    k=K_(t,(0,.0),(4,.35,'out'),(8,.30),(12,.30),(15,.80,'out'),(19,.74),(22,1.05,'out'),(25,1.0),(28,.4,'in'))
    cookiebtn(c,bx+(6 if 22<=t<25 else 0),by,250,.08,10.,0.,.30)
    A=(160,720);B_=(bx-190,by+110);L=[(A[0]+(B_[0]-A[0])*u*k,A[1]+(B_[1]-A[1])*u*k+90*sin(u*pi)-30*sin(t*.8)*u*(12<=t<15)) for u in np.linspace(0,1,8)];P.shape([(40,640),(170,650),(240,720),(200,800),(60,820),(-60,800),(-60,660)],'#3A1424')
    if k>.05: P.tube(L,[84,92,94,92,88,82,74,60],TO,ends=(True,True));P.line(L[1:-1],7.,(.2,.4),'#A23A50')
    if t>=22: [P.shape(ellp(bx-150+40*i,by+230+9*(t-22)*(1+.3*i)+3*(t-22)**2*.4,13,11,8),'#8A5A30',5.) for i in range(3)]
    bigeye(P,c,430,130,250,300,.9,(.85,.85) if t<8 else (-.2,-.75) if t<13 else (.9,.9),pup=1.)
    # and from below: that is not a biscuit, that is a friend's face
    u=K_(t,(0,0.),(9,0.),(12,1.,'out'),(99,1.));mote(c,1560,1330-190*u,5.2,9.,-1,seed=2,eye=(1.35,1.35),look=(.5,-.9),tuft=(-.3,-.2,1.3),sy=1.05,hN=(-34,-52) if t>=15 else (-26,-20),hF=(36,-52) if t>=15 else (30,-20))
    vignette(c,WARM,.6);return fr.arr()
def d9_gap(t):
    from apart import homecookie                                 # with the piece missing, on his other side: we stand opposite
    """t 0..32. What he sees, from in there in the dark: a strip of day, and in the middle of it a biscuit with legs"""
    cam=(-1010,712,2.35);w=lwz(cam)*1.2;fr=Frame('#000000');fr.world(cam);c=fr.c
    c.drawRect(skia.Rect(-3000,-1500,2000,740),fillp('#5E7488'));[c.drawRect(skia.Rect(-1500+i*96,-1500,-1452+i*96,740),fillp('#6A8094')) for i in range(14)];c.drawRect(skia.Rect(-3000,640,2000,740),fillp('#4A5E70'));c.drawRect(skia.Rect(-3000,740,2000,1400),fillp('#C28B55'));[Pen(c,3.).stroke(np.array([(-1010+(i-6)*70,740),(-1010+(i-6)*190,1300)],float),3.4,False,col='#8A5A38') for i in range(13)];c.drawPath(topath(np.array([(-1120,740),(-860,740),(-700,1300),(-1300,1300)])),fillp('#F0C27A',.85));c.drawPath(topath(np.array([(-1080,-200),(-960,-200),(-1010,520),(-1130,520)])),fillp('#F4DDA6',.55))
    up=K_(t,(0,0.),(5,0.),(8,1.,'out'),(24,1.),(26,-.3,'out'),(29,.0));j=3*(1 if t%4<2 else -1)*(10<=t<22);X,Y=-1006+j,888;shadow(c,X+8,Y+2,64,9,'#5E3826',.5)
    b=dict(tuft=(.2,.4,1.1),eye=(1.05,1.05) if t<24 else (1.35,1.35),look=(0,-.75) if t<24 else (0.,-.2),sy=.94+.12*up,sx=1.04-.06*up)
    if t<27: q=(X,Y-150-54*up);c.save();c.translate(q[0],q[1]);c.scale(-.80,.80);homecookie(c,0,0,0.,sh=False,hole=True);c.restore();b.update(hN=(-30,-86-34*up),hF=(34,-86-34*up))
    else: b.update(hN=(-44,-60),hF=(48,-60))
    mote(c,X,Y,1.5,w,-1,seed=2,**b);fr.end();P=Pen(c,9.)
    if 26<=t<31: [dash(c,960+30*i,470+20*i,300+120*i,240+60*i,13,'#F4E3C0',.9) for i in(-1,0,1)];
    # the door on the one side, the frame on the other, and two rims of brass that are his own
    P.shape([(-60,-60,0),(520,-60,0),(500,1140,0),(-60,1140,0)],'#0D090F');P.shape([(1390,-60,0),(1980,-60,0),(1980,1140,0),(1420,1140,0)],'#120C12');P.stroke(np.array([(516,-20),(498,1100)],float),10.,False,col='#8A5B41',a=.9);P.stroke(np.array([(1396,-20),(1422,1100)],float),10.,False,col='#6B4433',a=.9)
    o=K_(t,(0,.5),(9,.5),(12,1.,'out'),(99,1.))
    for x,y,r in((250,760,330),(1700,560,250)): c.drawPath(circle(x,y,r*1.1,r*1.1),fillp('#241D28'));P.stroke(np.array([(x+r*1.1*cos(a),y+r*1.1*sin(a)) for a in np.linspace(-1.1 if x<900 else 2.0,1.1 if x<900 else 4.2,24)]),14.,False,(.3,.3),col='#5C5A66');c.drawPath(topath(np.array([(x+r*cos(a),y+r*sin(a)*o) for a in np.linspace(0,2*pi,40)])),fillp('#4A3A14'));P.stroke(np.array([(x+r*.97*cos(a),y+r*.97*o*sin(a)) for a in np.linspace(-.9 if x<900 else 2.3,.9 if x<900 else 4.0,24)]),12.,False,(.3,.3),col='#D9AE3E')
    vignette(c,WARM,.6);return fr.arr()
def crumbck_(c,x,y,r):
    from chase import crumbck
    crumbck(c,x,y,r)
if __name__=='__main__':
    import cv2;F=[]
    for a in sys.argv[1:]:
        n,ts=a.split(':')
        for t in [int(q) for q in ts.split(',')]: 
            import fluff2 as _f;_f.CLK[:]=[None,t,0];f=np.ascontiguousarray(globals()[n](t));cv2.putText(f,f'{n} {t}',(30,60),0,1.8,(255,255,255),9);cv2.putText(f,f'{n} {t}',(30,60),0,1.8,(0,0,0),3);F.append(cv2.cvtColor(cv2.resize(f,(640,360),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR))
    while len(F)%4: F.append(np.zeros_like(F[0]))
    cv2.imwrite('looks_a.png',np.vstack([np.hstack(F[i:i+4]) for i in range(0,len(F),4)]))
