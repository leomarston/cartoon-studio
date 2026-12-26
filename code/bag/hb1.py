"""hb1.py: Hold My Bag, "One Minute". One minute. And don't look inside. python3 hb1.py 10 40 .. -> /tmp/hb1.jpg; seq a b step; render a b; end"""
from bag_set import *
T_='/home/claude/test/'
A=0;OPN=14
B=60;STP=94;PLP=102;ONE=114;EYS=134;WAG=150
C1=166;SLAM=184
D1=194;PUR=208;AWY=222;BUB=242;LOOKB=250;HND=264;GRB=276;SNP=282;EMP=290
E1=306;INS=330;SLT=334
F1=364;FEEL=374
G1=396;TOPL=424
H1=444;TIP=458;LEG=462;GON=482;HIC=494
I1=508
J1=566;WID=584;PAS=604;GSP=616
K1=628;K2=668;K3=706;K4=740;LOOK4=752;TAIL=768;RUN4=780
L1=792;ARR=814;SEEB=826
M1=840;OPB=862
N1=874;N2=902;UP1=916;DN1=928;UP2=936;DN2=944
O1=956;PO=964;HIT=970;RUB=980;REAL=1000
P1=1012;REACH=1026;GRAB=1034;LIFT=1044
Q1=1072;OUT=1080;LAND=1098;PULL=1106;SIT=1114
R1=1124;DOO=1128;TAKE=1164;SUS=1174;GLV=1188
S1=1206;PIA=1216;UMB=1228;COWT=1240;LOL=1254;GIV=1264
T1=1280;INN=1290;PLOP=1326
U1=1338;LIK=1346;LKU=1364;WAV=1376;WAV2=1392
V1=1414;SHUT=1424;BRP=1438;END=1452
def CUT(t,v): return (t-1,v,1,'hold')
def shk(t,L_):
    s=[0.,0.]
    for f,a in L_:
        if f<=t<f+12: e=a*math.exp(-(t-f)/3.4);s[0]+=e*(.45 if (t-f)%4<2 else -.45);s[1]+=e*(1 if (t-f)%2==0 else -1)
    return s
BLK=(24,48,88,140,206,232,262,312,372,406,600,622,756,806,848,892,1006,1020,1118,1150,1200,1262,1300,1350,1372,1400)
def T_i(c,q,t,lw=7.,**k):
    q=dict(q)
    for f in BLK:
        if f<=t<f+3 and not isinstance(q.get('lid',0),tuple) and q.get('lid',0)<.9: q['lid']=1.
    q['h']=(q.get('h',(0,0))[0],q.get('h',(0,0))[1]+1.2*sin(t*.2));return timo(c,q,t,lw,**k)
SITP=dict(p=(0.,-34.),kn=-1,fl=(44.,-36.,.2),fr=(76.,-32.,.2))
def sit(t,x=BX,**k):
    sw=k.pop('sw',1.);q=dict(at=(x,FY),p=(0.,-34.),kn=-1,fl=(48+13*sin(t*.22)*sw,-36+4*cos(t*.22)*sw,.2+.25*sin(t*.22)*sw),fr=(78+13*sin(t*.22+pi)*sw,-33+4*cos(t*.22+pi)*sw,.2+.25*sin(t*.22+pi)*sw));q.update(k);return q
def platz(c,t,do=0.,rot=0.,busy=False,bench=True): draussen(c,t);baum(c,1085,t);baum(c,120,t,.8);klo(c,WX,t,do,rot,busy);schild(c,SX_,t);bench and bank(c,BX,t)
def star(c,x,y,r,a=0.,cl=WHI,n=8,lw=6): p=poly([polar((x,y),a+i*pi/n,r if i%2==0 else r*.45) for i in range(2*n)]);F(c,p,cl);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw,StrokeJoin=skia.Paint.kRound_Join))
def sh(c,x,y,w): F(c,ell(x,y+4,w,w*.15),INK,.20)
def bubble(c,x,y,r,t): W_=Wob(c,t,4.);F(c,ell(x,y,r,r),'#FFFFFF',.35);W_.rd(W_.w(ell(x,y,r,r)),4.);F(c,ell(x-r*.35,y-r*.4,r*.22,r*.14,-.6),'#FFFFFF')
BS=.70;LAPX,LAPY=BX+62.,FY-104.
def lapf(t,q={},**k): return lambda c,o,C: bag(c,62.,-104.,dict(dict(s=BS,hd=.45),**q),t,**k)
def inbag(c,q,t,bq={},x=BX,lift=0.,**k):
    """his arm is in it"""
    b=dict(dict(s=BS,hd=.45,o=.62),**bq);bag(c,x+62.,LAPY+lift,b,t,part='back');T_i(c,q,t,**k);bag(c,x+62.,LAPY+lift,b,t,part='front')
# ------------------------------------------------------------------ outside
def sA(t):
    lk=.5+.5*sin(t*.26)
    q=sit(t,hl=(-34.,-96.),hr=(lerp(58,44,lk),lerp(-150,-166,lk)),kr='griff',ar=-.6,br=1,m=M(14,0,.9) if lk<.6 else M(12,.25,0),tong=1. if lk>.75 else 0.,yaw=.4,px=.5+.3*sin(t*.07),py=.1,lid=.15)
    def f(c): platz(c,t);sh(c,BX+20,FY+4,190);T_i(c,q,t,hand=lambda c_,o:lolly(c_,o[1][0][0]+16,o[1][0][1]-16,.8,-.1,t))
    o=pic(f,mtx(Ch((0,.92,1,'hold'),(1,.98,B,'lin'))(t),900,560));return o
OQ=dict(hl=(-60.,-170.),hr=(150.,-200.),kr='griff',br=-1)
def aunt(t,x,**k): return dict(at=(x,FY+10),**k)
def sB(t):
    """there's a queue inside her"""
    if t<STP:
        u=(t-B)/float(STP-B);x=lerp(-160,470,u);ph=(t-B)*1.05;hop=-26*abs(sin(ph));q=dict(at=(x,FY+10),face=1,yaw=.6,b=(12,hop),tilt=.10*sin(ph),fl=(-10+34*cos(ph),-24*max(0,sin(ph)),0),fr=(10-34*cos(ph),-24*max(0,-sin(ph)),0),hl=(-30,-150),kl='faust',hr=(140,-210+10*sin(ph*2)),kr='griff',sway=.8*sin(ph),px=.8,py=.0,lid=.0,brow=1.,m=M(16,0,0,0,0,1))
    else:
        j=5*sin(t*1.7)*(t<C1);q=Ch((STP,dict(at=(478.,FY+10),face=1,yaw=.6,b=(0.,0.),h=(20.,20.),tilt=.08,fl=(-8.,0.,0.),fr=(12.,0.,0.),hl=(-30.,-150.),kl='faust',hr=(150.,-250.),kr='griff',ar=None,al=None,bl=1,br=-1,sway=0.,px=.7,py=.6,lid=.0,brow=1.,ang=0.,m=M(18,.4,.8)),1,'hold'),(PLP-1,dict(at=(478.,FY+10),face=1,yaw=.6,b=(24.,0.),h=(54.,40.),tilt=.16,fl=(-8.,0.,0.),fr=(12.,0.,0.),hl=(-30.,-150.),kl='faust',hr=(168.,-206.),kr='griff',ar=None,al=None,bl=1,br=-1,sway=0.,px=.7,py=.7,lid=.1,brow=.8,ang=0.,m=M(20,0,1.)),4,'soft'),(ONE,dict(at=(470.,FY+10),face=1,yaw=.6,b=(6.,0.),h=(24.,10.),tilt=.04,fl=(-8.,0.,0.),fr=(12.,0.,0.),hl=(-30.,-150.),kl='faust',hr=(136.,-420.),kr='zeig',ar=-pi/2,al=None,bl=1,br=1,sway=0.,px=.7,py=.5,lid=.1,brow=1.,ang=0.,m=M(18,.0,1.)),5,'pop'),(EYS,dict(at=(470.,FY+10),face=1,yaw=.6,b=(10.,0.),h=(36.,24.),tilt=.10,fl=(-8.,0.,0.),fr=(12.,0.,0.),hl=(-30.,-150.),kl='faust',hr=(134.,-410.),kr='zwei',ar=pi+.2,al=None,bl=1,br=1,sway=0.,px=.8,py=.5,lid=.25,brow=.2,ang=.6,m=M(14,0,-.6)),5,'pop'),(EYS+9,dict(at=(470.,FY+10),face=1,yaw=.6,b=(16.,0.),h=(50.,34.),tilt=.12,fl=(-8.,0.,0.),fr=(12.,0.,0.),hl=(-30.,-150.),kl='faust',hr=(206.,-300.),kr='zwei',ar=.35,al=None,bl=1,br=1,sway=0.,px=.9,py=.6,lid=.25,brow=.2,ang=.6,m=M(14,0,-.6)),4,'snap'),(WAG,dict(at=(470.,FY+10),face=1,yaw=.6,b=(6.,0.),h=(28.,14.),tilt=.04,fl=(-8.,0.,0.),fr=(12.,0.,0.),hl=(-30.,-150.),kl='faust',hr=(140.,-404.),kr='zeig',ar=-pi/2,al=None,bl=1,br=1,sway=0.,px=.8,py=.5,lid=.3,brow=.3,ang=.5,m=M(12,.0,-.2)),5,'pop'))(t);q['b']=(q['b'][0]+j*.6,q['b'][1]-abs(j));q['sway']=.12*j
        if WAG+4<=t: q['ar']=-pi/2+.45*sin((t-WAG)*.95);q['hr']=(140+10*sin((t-WAG)*.95),-404)
    has=t<PLP
    s=Ch((B,sit(t,px=.4,py=.1,yaw=.4,hl=(-34.,-96.),hr=(50.,-150.),kr='griff',ar=-.6,br=1,m=M(14,0,.8),brow=0.,lid=.15,sq=1.),1,'hold'),(B+16,sit(t,px=-.8,py=-.2,yaw=-.5,hl=(-34.,-96.),hr=(50.,-150.),kr='griff',ar=-.6,br=1,m=M(12,.0,.2),brow=.6,lid=0.,sq=1.),7,'soft'),(PLP,sit(t,px=-.4,py=.9,yaw=-.3,hl=(-10.,-116.),hr=(62.,-160.),kr='griff',ar=-.8,br=1,m=M(16,.6,-.4),brow=1.1,lid=0.,sq=.9),2,'snap'),(ONE-3,sit(t,px=-.8,py=-.7,yaw=-.5,hl=(16.,-128.),hr=(66.,-164.),kr='griff',ar=-.8,br=1,m=M(12,.0,-.1),brow=.7,lid=0.,sq=1.),5,'soft'))(t)
    nd=.5*(sin((t-ONE)*.7)>0)*(ONE+4<t<ONE+14)+.5*(sin((t-WAG)*.7)>0)*(t>WAG+4);s['h']=(0,8*nd);s['tilt']=-.04
    bg=Ch((STP,(0.,0.),1,'hold'),(STP+1,(1.,0.),PLP-STP-1,'soft'))(t)[0] if t>=STP else 0.
    def f(c):
        platz(c,t);sh(c,BX+20,FY+4,190);T_i(c,s,t,hand=lambda c_,o:lolly(c_,o[1][0][0]+16,o[1][0][1]-16,.8,-.1,t),front=lapf(t,dict(sq=Ch((PLP,.78,1,'hold'),(PLP+1,1.,9,'pop'))(t))) if t>=PLP else None);sh(c,q['at'][0],FY+14,120)
        def hand(c_,o):
            if has: x,y=o[1][0];bag(c_,x+8,y+lerp(172,164,bg),dict(s=BS,tilt=.10*sin((t-B)*1.05) if t<STP else 0.),t)
        olga(c,q,t,hand=hand);PLP<=t<PLP+6 and star(c,LAPX,LAPY-10,70*(1-(t-PLP)/7.),.2)
    k=Ch((B,.98,1,'hold'),(STP-6,1.18,12,'soft'))(t);return pic(f,mtx(k,Ch((B,900.,1,'hold'),(STP-6,640.,12,'soft'))(t),Ch((B,560.,1,'hold'),(STP-6,600.,12,'soft'))(t),shk(t,((PLP,7),))))
def sC(t):
    u=(t-C1)/float(SLAM-6-C1);x=lerp(500,WX+30,clamp(u)**1.3);ph=(t-C1)*1.5;gone=t>=SLAM-5;do=Ch((C1,0.,1,'hold'),(SLAM-14,1.,5,'snap'),(SLAM-3,0.,3,'snap'))(t)
    q=dict(at=(x,FY+10),yaw=.7,b=(30,-20*abs(sin(ph))),h=(30,10),tilt=.12,fl=(-10+60*cos(ph),-34*max(0,sin(ph)),0),fr=(10-60*cos(ph),-34*max(0,-sin(ph)),0),hl=(60,-260),hr=(170,-290),kl='offen',kr='offen',al=0.,ar=0.,bl=1,br=1,lid=0.,px=.9,brow=1.,m=M(18,.7,.3))
    s=sit(t,px=.9,py=-.2,yaw=.7,hl=(16.,-128.),hr=(66.,-164.),kr='griff',ar=-.8,br=1,m=M(10,0,0.),brow=.5,lid=0.)
    def f(c): platz(c,t,do,.03*sin(t*2)*(SLAM<=t<SLAM+6),t>=SLAM);sh(c,BX+20,FY+4,190);T_i(c,s,t,hand=lambda c_,o:lolly(c_,o[1][0][0]+16,o[1][0][1]-16,.8,-.1,t),front=lapf(t));not gone and (sh(c,x,FY+14,120),olga(c,q,t),[Rr(c,x-240-i*40,FY-300+i*70,170,12,WHI,6,.7) for i in range(4)]);SLAM-2<=t<SLAM+5 and star(c,WX,FY-560,90*(1-(t-SLAM+2)/8.),.2)
    return pic(f,mtx(1.0,980,560,shk(t,((SLAM-1,12),))))
def sD(t):
    """it makes noises"""
    q=Ch((D1,sit(t,sw=.3,px=.9,py=-.1,yaw=.6,hl=(18.,-128.),hr=(66.,-164.),kr='griff',ar=-.8,br=1,m=M(12,0,.1),brow=.3,lid=.1),1,'hold'),(PUR+3,sit(t,sw=.3,px=.2,py=.9,yaw=.3,hl=(18.,-128.),hr=(66.,-164.),kr='griff',ar=-.8,br=1,m=M(10,0,-.1),brow=.8,lid=0.),5,'soft'),(AWY,sit(t,sw=1.,px=-.9,py=-.6,yaw=-.5,hl=(18.,-128.),hr=(66.,-164.),kr='griff',ar=-.8,br=1,m=M(6,.3,0.),brow=.6,lid=.2),6,'soft'),(LOOKB,sit(t,sw=.2,px=.3,py=.9,yaw=.3,hl=(18.,-128.),hr=(66.,-164.),kr='griff',ar=-.8,br=1,m=M(12,.1,-.3),brow=1.,lid=0.),4,'pop'),(HND+4,sit(t,sw=0.,px=.9,py=.3,yaw=.5,hl=(18.,-128.),hr=(66.,-164.),kr='griff',ar=-.8,br=1,m=M(10,.2,-.3),brow=1.1,lid=0.),5,'soft'),(GRB+3,sit(t,sw=0.,px=.4,py=.8,yaw=.4,hl=(18.,-128.),hr=(80.,-150.),kr='griff',ar=-.5,br=1,m=M(16,.9,-.8),brow=1.2,lid=0.),2,'snap'),(EMP,sit(t,sw=0.,px=.7,py=.0,yaw=.4,hl=(18.,-128.),hr=(66.,-170.),kr='offen',ar=-1.2,br=1,m=M(12,0,-.8),brow=.6,lid=.2),5,'soft'))(t)
    lol=t<GRB;b=dict(sq=1.+.05*sin((t-PUR)*.9)*(PUR<=t<AWY+12),o=Ch((D1,0.,1,'hold'),(BUB,.5,2,'snap'),(BUB+4,0.,5,'soft'),(HND,.32,5,'soft'),(SNP,0.,2,'snap'))(t))
    if BUB-4<=t<BUB: b['sq']=.86
    if SNP<=t<SNP+4: b['sq']=.9
    hh=tuple(Ch(*[(f_,v[k_],d_,e_) for f_,v,d_,e_ in((HND,(6.,-90.),1,'hold'),(HND+1,(84.,-232.),6,'soft'),(GRB-3,(46.,-182.),3,'snap'),(GRB+1,(10.,-80.),4,'snap'))])(t) for k_ in(0,1))
    def ins(c_): # one glove, on its way up
        if HND<=t<GRB+5:
            c_.save();c_.translate(LAPX,LAPY);c_.scale(BS,BS);c_.clipRect(skia.Rect.MakeLTRB(-400,-700,400,-112));W_=Wob(c_,t,8.);W_.gr([(p,GCL[1][0]) for p in handp(hh,(-1.2+.3*sin(t*.6)) if t<GRB-3 else -2.3,'griff' if t>=GRB-1 else 'offen',1.1,1)]+[(one([(4,-60),((hh[0])*.6+10,(hh[1]-60)*.5),hh],[14,13,12]),GCL[1][0])]);t>=GRB and lolly(c_,hh[0]-4,hh[1]-16,1.1,-.2,t);c_.restore()
    def f(c):
        platz(c,t,0.,0.,True);T_i(c,q,t,hand=(lambda c_,o:lolly(c_,o[1][0][0]+16,o[1][0][1]-16,.8,-.1,t)) if lol else None,front=lapf(t,b));ins(c)
        if BUB<=t<BUB+22: u=(t-BUB)/22.;bubble(c,LAPX+20*sin(u*7),LAPY-150-220*u,14+16*u,t)
        if PUR<=t<PUR+14: [c.drawPath(blob_open([polar((LAPX,LAPY-60),a-.25,120+i*18+3*(t%3)),polar((LAPX,LAPY-60),a,124+i*18+3*(t%3)),polar((LAPX,LAPY-60),a+.25,120+i*18+3*(t%3))]),skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=5,StrokeCap=skia.Paint.kRound_Cap)) for a in(-.2,pi+.2) for i in range(2)]
        if t in range(AWY+4,BUB-2) and (t-AWY)//6%2==0: [F(c,ell(BX-60-30*i,FY-330-20*i,6,5),INK) or F(c,rrect(BX-56-30*i,FY-352-20*i,4,22,0),INK) for i in range(2)]
    return pic(f,mtx(Ch((D1,1.75,1,'hold'),(BUB-2,1.95,16,'soft'))(t),BX+40,FY-190,shk(t,((SNP,6),))))
def sE(t):
    if t<INS:
        q=Ch((E1,sit(t,sw=0.,px=-.9,py=0.,yaw=-.7,hl=(-10.,-140.),hr=(98.,-206.),kr='flach',ar=.3,br=1,m=M(10,0,0.),brow=.4,lid=.2),1,'hold'),(E1+8,sit(t,sw=0.,px=.9,py=0.,yaw=.7,hl=(-10.,-140.),hr=(98.,-206.),kr='flach',ar=.3,br=1,m=M(10,0,0.),brow=.4,lid=.2),4,'soft'),(E1+16,sit(t,sw=0.,px=.2,py=.9,yaw=.3,h=(12.,-2.),hl=(-10.,-150.),hr=(98.,-210.),kl='griff',kr='griff',ar=.4,br=1,m=M(12,0,.8),brow=.2,lid=.3),5,'soft'))(t);return pic(lambda c:(platz(c,t,0.,0.,True),T_i(c,q,t,front=lapf(t,dict(o=Ch((E1,0.,1,'hold'),(INS-5,.3,5,'soft'))(t))))),mtx(2.0,BX+40,FY-190))
    # from the other side
    o=Ch((INS,.0,1,'hold'),(SLT,.95,8,'soft'))(t);px=Ch((SLT,0.,1,'hold'),(SLT+10,-.8,5,'soft'),(SLT+18,.8,6,'soft'),(SLT+25,0.,4,'soft'))(t)
    fc=lambda c:timo(c,dict(at=(960,1120+8*sin(t*.2)),s=3.4,arms=0,legs=0,yaw=0.,px=px,py=.75,lid=.05,brow=.6,m=M(12,.25,0)),t,8.)
    def f(c): quilt(c,-200,-300,2200,1500,cl='#35186A',li='#46248A',kn='#7A52C0');rim(c,t,o,960,300,2600.,60.,face=lambda c_:(Rr(c_,-300,-300,2600,2000,'#FFD3C9'),fc(c_)));[F(c,ell((i*331)%1920,560+(i*173)%500,3,3),'#FFE9C9',.7*o) for i in range(24)]
    return pic(f,mtx(1.,960,540))
def sF(t):
    r=t-FEEL;sw=sin(r*.4);q=Ch((F1,sit(t,sw=0.,px=.2,py=.9,yaw=.3,h=(12.,-4.),hl=(-14.,-128.),hr=(96.,-216.),kl='griff',kr='flach',ar=.9,br=1,m=M(12,0,.8),brow=.2,lid=.2),1,'hold'),(F1+6,sit(t,sw=0.,px=-.5,py=-.9,yaw=.1,h=(12.,-10.),tilt=.13,hl=(-14.,-128.),hr=(66.,-140.),kl='griff',kr='flach',ar=1.4,br=1,m=M(12,0,.4),brow=.6,lid=.2),5,'soft'))(t);q['tong']=t>FEEL
    if t>FEEL: q['h']=(12+5*sw,-10);q['tilt']=.13+.04*sw
    def f(c):
        platz(c,t,0.,0.,True);inbag(c,q,t,dict(tilt=.05*sw))
    return pic(f,mtx(2.0,BX+40,FY-190))

GL_=((250.,0),(520.,2),(980.,3),(1240.,4),(1500.,1))
def drin(c,cx,t,o=0.,face=None,ry=-150.,x0=None,x1=None): innen(c,cx,t,o,face,ry);road(c,cx-1500 if x0 is None else x0,cx+1500 if x1 is None else x1,FY+20,t)
def sG(t):
    """somebody up there is looking for something"""
    r=t-G1;x=960+240*sin(r*.17);y=Ch((G1,-300.,1,'hold'),(G1+1,520.,12,'soft'),(TOPL+8,-500.,12,'fall'))(t)+50*sin(r*.33);tp=Ch((TOPL-6,0.,1,'hold'),(TOPL-3,1.45,9,'fall'))(t)
    def f(c):
        drin(c,960,t,.62,None,-120);flakon(c,1560,FY+10,1.,t);hut_(c,420,FY+10,1.,t);key(c,120,FY+10,1.1,t)
        for x_,i in GL_[:4]: d=1 if x_>x else -1;v=max(0,r-8-(i%3)*2)*13*d;glove(c,x_+v,FY+70,dict(cl=i,face=d if r>8 else (1 if x_<960 else -1),ph=t*.9,run=1. if r>8 else 0.,py=-.9 if r<=8 else 0.,s=.9,b=0 if r>8 else 0),t)
        c.save();c.translate(1216,FY+10);c.rotate(tp*57.3*.98);c.translate(-1216,-FY-10);stift(c,1160,FY+10,560,t);c.restore();riesig(c,x,y,pi/2+.20*sin(r*.3),3.1,'offen' if int(r)//7%2 else 'griff',t);TOPL+4<=t<TOPL+12 and [F(c,ell(1300+i*110,FY+10,40*(1-(t-TOPL-4)/8.),26*(1-(t-TOPL-4)/8.)),'#B79CF0',.9) for i in range(5)]
    return pic(f,mtx(.80,900,430,shk(t,((TOPL+5,16),))))
def sH(t):
    if t<GON:
        sw=sin(t*.8);u=sm(H1,TIP,t);d=EASE['fall'](clamp((t-TIP)/6.));lg=t>=TIP
        def f(c):
            platz(c,t,0.,0.,True)
            if not lg: q=sit(t,sw=0.,px=-.4,py=-.7,yaw=.1,h=(12+30*u,-10+44*u),b=(18*u,2*u),tilt=.13+.25*u+.04*sw,hl=(-14,-128),hr=(66,-136),kl='griff',kr='flach',ar=1.4,br=1,brow=.7,lid=.1,m=M(12,0,.3),tong=1.);inbag(c,q,t,dict(o=.62+.3*u,tilt=.05*sw))
            else: # only the legs are left out here
                y=LAPY+(FY-112-LAPY)*0;v=clamp((t-LEG-8)/10.);bag(c,LAPX,FY-112,dict(s=.8,o=1.,sq=1.+.06*sin(t*1.4)),t,part='back');c.save();c.clipRect(skia.Rect.MakeLTRB(LAPX-600,-200,LAPX+600,FY-212));c.translate(LAPX,FY-250+lerp(-40,190,v)-(1-d)*30);c.rotate(180);k=(1-.3*v);timo(c,dict(at=(0,132),p=(0,0),arms=0,fl=(-26+30*sin(t*1.5),-6+10*cos(t*1.5),.4*sin(t*1.5)),fr=(26-30*sin(t*1.5),-6-10*cos(t*1.5),-.4*sin(t*1.5)),h=(0,900)),t);c.restore();bag(c,LAPX,FY-112,dict(s=.8,o=1.,sq=1.+.06*sin(t*1.4)),t,part='front')
        return pic(f,mtx(Ch((H1,2.0,1,'hold'),(TIP,1.5,5,'soft'))(t),BX+40,Ch((H1,FY-190.,1,'hold'),(TIP,FY-240.,5,'soft'))(t)))
    sq=Ch((GON,.7,1,'hold'),(GON+1,1.,8,'pop'),(HIC-3,.86,3,'soft'),(HIC,1.14,2,'snap'),(HIC+3,1.,6,'pop'))(t);j=26*max(0,sin((t-HIC)/7.*pi)) if HIC<=t<HIC+7 else 0
    def f(c):
        platz(c,t,0.,0.,True);bag(c,LAPX,FY-112,dict(s=.8,sq=sq,jump=j),t)
        if GON<=t<GON+6: star(c,LAPX,FY-270,80*(1-(t-GON)/7.),.2)
        if HIC<=t<HIC+18: u=(t-HIC)/18.;bubble(c,LAPX+20*sin(u*7),FY-270-240*u,12+14*u,t)
    return pic(f,mtx(1.05,940,570,shk(t,((GON,9),))))
# ------------------------------------------------------------------ inside
def sI(t):
    """it's deeper than it looks"""
    r=t-I1;v=r*58.;a=r*.14
    def f(c):
        quilt(c,-200,-300,2200,1500,oy=0,ox=0);c.save()
        for i in range(-2,14): y=(i*170-v*.6)%2400-600;Rr(c,-200,y,2400,7,'#5F36A6')
        c.restore();P=[(260,500,'u',0),(1560,900,'p',0),(420,1500,'c',0),(1500,1900,'u',1),(300,2300,'k',0),(1640,2700,'c2',0),(380,3000,'u',2),(1500,3300,'g',0)]
        def thing(k,x,y,n,s):
            if k=='u': schirm(c,x+30*sin(t*.1+n),y,s*1.2,.2*sin(t*.13+n),t,*((('#4BB8D8','#2F8FB4'),('#FF7E9E','#D9547A'),('#8FD36B','#62A846'))[n]))
            if k=='p': piano(c,x,y,s,.3*sin(t*.1),t)
            if k=='c': cow(c,x,y,s*1.1,1,t,.6,abs(sin(t*.4)),.3,air=1.)
            if k=='k': key(c,x,y+200,s*1.3,t,t*.05)
            if k=='c2': flakon(c,x,y+150,s,t)
            if k=='g': glove(c,x,y,dict(s=1.6,cl=2,ph=t*.8),t)
        for x,y,k,n in P: yy=y-v+140;-500<yy<1500 and thing(k,x,yy,n,1.)
        [Rr(c,(i*287)%1920,((i*431-v*3)%1500)-200,8,180,'#B79CF0',4,.55) for i in range(16)]
        c.save();c.translate(960+60*sin(r*.12),lerp(200,540,sm(I1,I1+10,t)));c.rotate((a*.9+.4*sin(r*.2))*57.3);c.translate(0,180);k_=t*1.2;timo(c,dict(at=(0,0),s=1.45,yaw=.2,px=.1,py=.3,pr=.6,brow=1.2,m=M(20,1.1,-.6),hl=(-74+8*sin(k_),-196),hr=(74-8*sin(k_),-196),kl='offen',kr='offen',bl=-1,br=1,fl=(-44+10*sin(k_),-20,-.3),fr=(44-10*sin(k_),-16,.3),tuft=2.4+.4*sin(k_)),t);c.restore()
    return pic(f,mtx(1.,960,540))
def pilz(c,x,t,sq=0.): # a heap of single gloves
    W_=Wob(c,t//2,6.);R=random.Random(6)
    for i in range(30): a=GCL[R.randrange(5)];y=FY+70-R.uniform(0,150)*(1-abs(i-15)/17.)*(1-sq*.4);xx=x+(i-15)*21;an=R.uniform(-2.6,-.5);W_.gr([(p,a[0]) for p in handp((xx,y),an,'offen',1.15,R.choice((-1,1)))]+[(one([(xx,y),polar((xx,y),an+pi,42)],[13,16]),a[0])],lw=5.)
def sJ(t):
    if t<WID:
        y=Ch((J1,-420.,1,'hold'),(J1+1,FY-96.,5,'fall'),(J1+6,FY-170.,4,'soft'),(J1+10,FY-100.,5,'fall'))(t);hit=t>=J1+6
        def f(c): drin(c,960,t);pilz(c,960,t,.8 if J1+5<=t<J1+9 else 0.);T_i(c,dict(at=(960,y+100),p=(0,0),kn=-1,fl=(48,-30,-.3),fr=(76,-26,-.3),yaw=.1,lid=1. if hit and t<J1+13 else 0.,m=M(16,.6,-.8) if not hit else M(10,0,-.3),brow=.8,hl=(-60,-60) if hit else (-66,-190),hr=(62,-60) if hit else (66,-190),kl='ruhe' if hit else 'offen',kr='ruhe' if hit else 'offen',bl=1 if hit else -1,br=-1 if hit else 1),t);J1+5<=t<J1+14 and [(lambda a,v:Wob(c,t,5.).gr([(p,GCL[i%5][0]) for p in handp((960+cos(a)*v*(t-J1-5)*16,FY-60+sin(a)*v*(t-J1-5)*16+(t-J1-5)**2*2.4),a,'offen',.9,1)],lw=5.))(-.4-i*.32,1.2+.3*(i%3)) for i in range(8)]
        return pic(f,mtx(1.35,960,640,shk(t,((J1+5,16),))))
    k=Ch((WID,1.2,1,'hold'),(WID+1,.62,16,'soft'))(t);cy=lerp(600,330,sm(WID,WID+17,t));gx=1900-(t-PAS)*44;look=Ch((WID,-.9,1,'hold'),(PAS+4,.9,4,'soft'),(PAS+14,-.9,8,'soft'))(t)
    q=Ch((WID,dict(at=(960.,FY+60),yaw=.2,py=-.9,px=0.,lid=0.,brow=1.,m=M(14,.6,.0),hl=(-52.,-56.),hr=(52.,-56.),kr='ruhe',br=-1,ar=None,h=(0.,-4.)),1,'hold'),(PAS+3,dict(at=(960.,FY+60),yaw=.6,py=.1,px=.9,lid=0.,brow=.8,m=M(10,.2,.0),hl=(-52.,-56.),hr=(52.,-56.),kr='ruhe',br=-1,ar=None,h=(0.,0.)),4,'soft'),(GSP,dict(at=(960.,FY+60),yaw=-.6,py=.1,px=-.9,lid=0.,brow=.6,ang=.5,m=M(18,.9,-.6),hl=(-84.,-150.),kl='zeig',al=pi,bl=1,hr=(52.,-56.),kr='faust',br=-1,ar=None,h=(-8.,0.)),4,'pop'))(t);q.setdefault('ang',0.)
    def f(c):
        drin(c,960,t,x0=-900,x1=3000);stift(c,320,FY+10,560,t);flakon(c,620,FY+10,1.1,t,'#FFB0C4','#E37F9C');key(c,1330,FY+10,1.3,t);hut_(c,1620,FY+10,1.2,t);stift(c,2000,FY+10,420,t,'#FF9A3C','#D9731E');schirm(c,560+20*sin(t*.05),120,.8,.1,t);schirm(c,1500+20*sin(t*.05+1),20,.7,-.1,t,'#FF7E9E','#D9547A');pilz(c,1180,t);sh(c,960,FY+64,60);T_i(c,q,t);t>=PAS and glove(c,gx,FY+84,dict(cl=1,face=-1,ph=t*1.1,s=1.1,lol=True,px=.2),t)
    return pic(f,mtx(k,960,cy))
def runq(t,x,y,ph,s=1.,**k): return dict(dict(at=(x,y),s=s,yaw=.6,px=.8,py=0.,b=(8,-10*abs(sin(ph))),h=(6,0),fl=(-8+42*cos(ph),-30*max(0,sin(ph)),.5*sin(ph)),fr=(8-42*cos(ph),-30*max(0,-sin(ph)),-.5*sin(ph)),hl=(-44-30*cos(ph),-110),hr=(66-26*cos(ph)*.3,-150),kl='faust',kr='offen',ar=-.2,br=1,m=M(16,.6,.4),brow=.4,ang=.4,tuft=-1.2),**k)
def sK(t):
    if t<K2: # past the towers
        x=300+(t-K1)*40.;cx=x+150;gx=x+420-20*sin(t*.2);ph=t*.95
        def f(c):
            drin(c,cx,t)
            for i,(xx,h,cl,cd) in enumerate(((200,620,'#E8364A','#B0203C'),(520,480,'#FF9A3C','#D9731E'),(900,700,'#C43BD0','#8E2499'),(1240,540,'#E8364A','#B0203C'),(1600,640,'#FF7E9E','#D9547A'),(1980,500,'#C43BD0','#8E2499'),(2300,700,'#E8364A','#B0203C'),(2700,520,'#FF9A3C','#D9731E'))): cx-1300<xx<cx+1300 and stift(c,xx,FY+10,h,t,cl,cd)
            sh(c,x,FY+64,60);T_i(c,runq(t,x,FY+60,ph),t);sh(c,gx,FY+88,50);glove(c,gx,FY+84,dict(cl=1,ph=t*1.2,s=1.1,lol=True,px=-.8),t)
            for i in range(3): xx=((i*1400-t*95)%4200)+cx-2100;stift(c,xx,FY+420,900,t,'#2E1458','#2E1458',1.4,cap='#2E1458',capd='#2E1458')
        return pic(f,mtx(.95,cx,540))
    if t<K3: # over the mirror. down there somebody is faster
        r=t-K2;x=420+r*32.;ph=t*.95;gx=x+330;y=760.;jit=26*sm(K2+12,K2+30,t)
        def f(c):
            quilt(c,-200,-300,2300,900);Rr(c,-200,y-40,2400,1400,'#8A5AD6');W_=Wob(c,t,9.,seg=80.);W_.sh(rrect(-200,y-24,2400,40,0),GOL);F(c,rrect(-200,y+16,2400,900,0),'#C9F0F4');quilt_=None;[Pg(c,[(200+i*520,y+16),(330+i*520,y+16),(130+i*520,1200),(0+i*520,1200)],'#FFFFFF',.55) for i in range(4)];W_.ln([(-200,y+16),(2200,y+16)])
            c.save();c.translate(0,2*y+22);c.scale(1,-1);T_i(c,runq(t,x+3.2*jit,y,ph*1.0+.5,1.15,m=M(18,.0,1.) if r>14 else M(16,.6,.4),px=.8 if r<=14 else -.1,ang=0.),t);glove(c,gx+jit*2.4,y+4,dict(cl=1,ph=t*1.2,s=1.2,lol=True,px=-.8),t);c.restore();F(c,rrect(-200,y+18,2400,900,0),'#C9F0F4',.35)
            T_i(c,runq(t,x,y,ph,1.15,**(dict(yaw=.3,py=.9,px=.5,brow=1.,ang=0.) if r>18 else {})),t);glove(c,gx,y+4,dict(cl=1,ph=t*1.2,s=1.2,lol=True,px=-.8),t)
        return pic(f,mtx(1.,960,560))
    # up the comb
    r=t-K3;u=clamp(r/30.);n=int(u*9.99);f_=u*9.99-n
    def f(c):
        quilt(c,-300,-600,2500,1800,ox=-r*4);W_=Wob(c,t,9.,seg=60.);c.save();c.translate(960,560);c.rotate(-24);W_.gr([(rrect(-1500,120,3000,150,40),'#FF7E9E')],[(rrect(-1500,200,3000,90,0),'#D9547A')])
        for i in range(-9,14): W_.gr([(rrect(i*120-30,-40,60,190,22),'#FF7E9E')],[(rrect(i*120+4,-50,40,200,0),'#D9547A')])
        def hopp(x0,ph,who):
            p=x0+u*1200;i=(p/120.)%1.;y=-40-52*4*i*(1-i);who(p,y)
        hopp(-760,0,lambda x,y:T_i(c,dict(at=(x,y),s=1.15,yaw=.6,px=.8,py=-.2,b=(6,0),fl=(-24,-20,-.3),fr=(34,-24,.2),hl=(-70,-170),hr=(74,-180),kl='offen',kr='offen',bl=-1,br=1,m=M(16,.7,.3),brow=.5,ang=.3,tuft=-1.),t));hopp(-330,0,lambda x,y:glove(c,x,y,dict(cl=1,ph=t*.8,s=1.2,lol=True,px=-.7),t));c.restore()
    return pic(f,mtx(1.,960,540))
def sK4(t):
    """they all look alike"""
    N_=[(330+i*210,i) for i in range(8)];it=5;run=t>=RUN4;q=Ch((K4,dict(at=(140.,FY+70),yaw=.6,px=.8,py=.2,b=(0.,0.),m=M(14,.5,-.2),brow=.5,hl=(-52.,-60.),hr=(52.,-60.),kl='faust',kr='faust',ang=0.,br=-1,ar=None),1,'hold'),(LOOK4,dict(at=(200.,FY+70),yaw=.7,px=.9,py=.3,b=(14.,4.),m=M(10,0,-.2),brow=(.9,.1),hl=(-52.,-60.),hr=(44.,-140.),kl='ruhe',kr='griff',ang=0.,br=1,ar=-1.),6,'soft'),(TAIL,dict(at=(200.,FY+70),yaw=.7,px=.9,py=.3,b=(20.,0.),m=M(18,.7,.6),brow=.8,hl=(-52.,-60.),hr=(84.,-150.),kl='faust',kr='zeig',ang=.4,br=1,ar=.0),4,'pop'))(t)
    if run: q=runq(t,200+(t-RUN4)*52,FY+70,t*.95)
    def f(c):
        drin(c,960,t);hut_(c,1700,FY+10,1.6,t);flakon(c,80,FY+10,1.3,t)
        for x,i in N_:
            me=i==it;x_=x+(t-RUN4)*66*(run and me);w_=dict(cl=1,face=-1 if not(me and run) else 1,ph=t*1.2 if me and run else i,run=1. if me and run else 0.,s=1.15,px=.8,py=.1,lol=me and t>=TAIL,lid=.0 if (t+i*5)%31>2 else 1.);sh(c,x_,FY+96,50);glove(c,x_,FY+92+(-8*abs(sin(t*.5+i)) if t<LOOK4+4 and not me else 0),w_,t)
            if me and TAIL-14<=t<TAIL: c.save();c.translate(x_+60,FY+20+3*sin(t));lolly(c,0,0,.8,.4,t,1);c.restore()
            if me and LOOK4<=t<RUN4: F(c,blob([(x_-90,FY-40+((t-LOOK4)*2.5)%40,0),(x_-80,FY-20+((t-LOOK4)*2.5)%40),(x_-90,FY-12+((t-LOOK4)*2.5)%40),(x_-100,FY-20+((t-LOOK4)*2.5)%40)]),'#6CD4FF')
        T_i(c,q,t)
    return pic(f,mtx(Ch((K4,1.0,1,'hold'),(LOOK4,1.10,14,'soft'))(t),900,600))
BX2=1700.
def halt2(c,t,bg=True): schild(c,BX2-340,t);bank(c,BX2,t);bg and bag(c,BX2+60,FY-112,dict(s=BS,sq=1.+.03*sin(t*.3)),t)
def sL(t):
    x=lerp(600,1330,clamp((t-L1)/float(ARR-L1)));on=t<ARR;q=runq(t,x,FY+60,t*.9) if on else Ch((ARR,dict(at=(1330.,FY+60),yaw=.4,px=.6,py=.4,b=(0.,10.),h=(10.,20.),m=M(16,.8,-.2),brow=.5,lid=.2,hl=(-34.,-70.),hr=(40.,-70.),kl='flach',kr='flach',ar=None,br=-1),1,'hold'),(SEEB-4,dict(at=(1330.,FY+60),yaw=.6,px=.7,py=-.7,b=(0.,0.),h=(0.,0.),m=M(10,.2,-.2),brow=.9,lid=0.,hl=(-52.,-56.),hr=(52.,-56.),kl='ruhe',kr='ruhe',ar=None,br=-1),5,'soft'),(SEEB+3,dict(at=(1330.,FY+60),yaw=.6,px=.9,py=.2,b=(0.,0.),h=(6.,4.),m=M(10,.0,-.4),brow=(1.,.2),lid=0.,hl=(-52.,-56.),hr=(52.,-56.),kl='ruhe',kr='ruhe',ar=None,br=-1),5,'soft'))(t)
    def f(c): drin(c,1400,t);key(c,700,FY+10,1.2,t);key(c,820,FY+10,1.,t,.1);halt2(c,t);stift(c,2350,FY+10,560,t);sh(c,q['at'][0],FY+64,60);T_i(c,q,t);on and glove(c,x+560+(t-L1)*30,FY+84,dict(cl=1,ph=t*1.2,s=1.1,lol=True,px=-.8),t)
    return pic(f,mtx(Ch((L1,.80,1,'hold'),(ARR,1.,14,'soft'))(t),Ch((L1,1300.,1,'hold'),(ARR,1540.,14,'soft'))(t),Ch((L1,470.,1,'hold'),(ARR,560.,14,'soft'))(t)))
def sM(t):
    q=Ch((M1,sit(t,BX2,sw=.4,px=-.9,py=-.1,yaw=-.5,hl=(-10.,-140.),hr=(98.,-206.),kl='flach',kr='flach',ar=.3,br=1,m=M(10,0,0.),brow=.6,lid=0.),1,'hold'),(M1+11,sit(t,BX2,sw=.2,px=.9,py=-.1,yaw=.5,hl=(-10.,-140.),hr=(98.,-206.),kl='flach',kr='flach',ar=.3,br=1,m=M(10,0,0.),brow=.6,lid=0.),5,'soft'),(OPB-3,sit(t,BX2,sw=0.,px=.2,py=.9,yaw=.3,h=(12.,-2.),hl=(-10.,-150.),hr=(98.,-210.),kl='griff',kr='griff',br=1,m=M(12,0,.4),brow=.4,lid=.2),6,'soft'))(t)
    def f(c): innen(c,BX2,t);road(c,BX2-1500,BX2+1500,FY+20,t);halt2(c,t,False);T_i(c,q,t,front=lapf(t,dict(sq=1.+.05*sin(t*.9)*(t<OPB-4),o=Ch((M1,0.,1,'hold'),(OPB,.6,6,'soft'))(t))))
    return pic(f,mtx(1.75,BX2+40,FY-200))
def oben(c,t,d,s=1.):
    """the same thing from above. and in it the same thing. and in it"""
    c.save();c.scale(s,s);W_=Wob(c,t+d,9.,seg=60.);F(c,ell(0,0,540,540),'#8A5AD6');c.save();c.clipPath(ell(0,0,520,520),True);dots(c,None,-560,-560,560,560,'#7B4CC8',40,3,9);c.rotate(-6);Rr(c,-700,120,1400,170,'#FFD84A');[Rr(c,-700+i*56,120,8,60 if i%5==0 else 34,INK) for i in range(26)];W_.ln([(-700,120),(700,120)]);W_.ln([(-700,290),(700,290)]);W_.gr([(rrect(-330,-150,660,190,20),'#38B0A6')],[(rrect(-330,-60,660,12,0),'#268C86'),(rrect(-330,-110,660,10,0),'#268C86')])
    [W_.gr([(one([(k*70,-10),(k*120,70),(k*96,150)],[26,22,20]),SK)]) for k in(-1,1)];[W_.gr([(ell(k*60,190,34,54),'#6A3FA8')]) for k in(-1,1)];W_.gr([(ell(0,20,120,76),TEE)]);W_.gr([(rrect(-118,84,236,112,46),BG)]);r_=52.
    F(c,ell(0,140,r_*1.55,r_*.98),INK);c.save();c.clipPath(ell(0,140,r_*1.42,r_*.86),True);c.translate(0,140);d<4 and oben(c,t,d+1,r_*1.42/520.);c.restore();W_.rd(ell(0,140,r_*1.5,r_*.92),17);W_.rd(ell(0,140,r_*1.5,r_*.92),8,GOL)
    W_.gr([(ell(0,-34,132,120),HAIR)],[(ell(60,-10,100,130),HAIRD)]);W_.rd(blob_open([(-70,-40),(-30,-100),(40,-90),(60,-20),(10,20),(-30,-10),(-10,-50),(20,-44)]),8,HAIRD);W_.gr([(ell(0,84,18,16),SKD)],lw=6);c.restore();W_.rd(ell(0,0,530,530),70);W_.rd(ell(0,0,530,530),50,GOL);W_.rd(ell(0,0,530,530),10,'#FFE9A0',.7);[W_.gr([(ell(k*46,-560,46,46),GOL)],[(ell(k*46+14,-546,36,36),GOD)]) for k in(-1,1)];c.restore()
def sN(t):
    if t<N2:
        u=EASE['soft'](clamp((t-N1-6)/(N2-N1-6.)));s=lerp(1.02,5.6,u**1.4);px=0.
        def f(c): quilt(c,-300,-300,2300,1500,cl='#35186A',li='#46248A',kn='#7A52C0');c.save();c.translate(960,560);c.translate(0,-140*s*lerp(0,1,sm(N1+4,N2-4,t))+0);oben(c,t,0,s);c.restore();u<.5 and [Wob(c,t,9.).gr([(p,SK) for p in handp((960+k*(560+900*u),700),(pi if k>0 else 0.)+.15*k,'griff',3.4,-k)]+[(one([(960+k*(660+900*u),1300),(960+k*(640+900*u),860),(960+k*(566+900*u),704)],[60,52,40]),SK)],[(one([(960+k*(690+900*u),1300),(960+k*(670+900*u),880)],[26,24]),SKD)]) for k in(-1,1)]
        return pic(f,mtx(1.,960,540))
    up=UP1<=t<DN1 or UP2<=t<DN2;v=EASE['soft'](clamp((t-(UP1 if t<DN1 else UP2 if UP2<=t else DN1))/4.)) if t>=UP1 else 0.
    look=v if up else (1-v if t>=DN1 else 0.);wide(t,look)
    return wide(t,look)
def gface(t,look,poke=0.,rub=0.):
    """what's looking down. or up"""
    def g(c):
        Rr(c,-2000,-1500,6000,3000,'#FFD3C9')
        if look<.5: timo(c,dict(at=(BX2,700+look*120),s=3.0,arms=0,legs=0,yaw=.25,h=(10,10),px=.2,py=.95,lid=.12,brow=.4+.5*poke,m=M(12,0,.2) if rub<.5 else M(12,.2,-.6),tilt=.0),t+1,9.)
        else: # nostrils, mostly
            W_=Wob(c,t,9.,seg=70.);X=BX2;W_.gr([(one([(X,420),(X,150)],[86,92]),SKD)]);[W_.gr([(ell(X+k*250,-60,46,60),SK)]) for k in(-1,1)];W_.gr([(blob([(X-236,-140),(X,-210),(X+236,-140),(X+250,20),(X+170,190),(X,236),(X-170,190),(X-250,20)]),SK)],[(blob([(X+120,-300,0),(X+190,0),(X+60,300,0),(X+400,300,0),(X+400,-300,0)]),SKD)]);W_.gr([(ell(X,-84,40,24),SKD)],lw=8);[F(c,ell(X+k*15,-78,7,8),INK) for k in(-1,1)];W_.ln([(X-46,60),(X,48),(X+46,60)],9,smooth=True);W_.gr([(blob([(X-150,-170),(X-60,-250),(X+70,-270),(X+190,-190),(X+100,-196),(X,-186)]),HAIR)],lw=8)
    return g
def wide(t,look,kidq=None,front=None,gf=None,over=None,o=1.,k=None,cy=None,bagq=None,nobag=False,inn=False,ly=0.):
    q=kidq or Ch((N2,sit(t,BX2,sw=0.,px=.2,py=.95,yaw=.3,h=(12.,-2.),hl=(-10.,-150.),hr=(98.,-210.),kl='griff',kr='griff',br=1,m=M(12,0,.2),brow=.4,lid=.12),1,'hold'))(t)
    if kidq is None and look>0: q.update(py=lerp(.95,-.95,look),h=(lerp(12,-4,look),lerp(-2,-6,look)),tilt=-.12*look,m=M(12,.2*look,0),brow=.4+.6*look)
    def f(c):
        innen(c,BX2,t,o,gf or gface(t,look),-60);road(c,BX2-1500,BX2+1500,FY+20,t);halt2(c,t,False);flakon(c,BX2-760,FY+10,1.,t);stift(c,BX2+700,FY+10,430,t);over and over(c);(T_i(c,q,t,lw=8.,front=lapf(t,dict(o=.6))) if not inn else inbag(c,q,t,dict(o=.6),BX2,lw=8.)) if not nobag else inbag(c,q,t,dict(o=.6),BX2,ly,lw=8.);front and front(c)
    return pic(f,mtx(k or .86,BX2,cy or 400,shk(t,((HIT,14),))))
def sO(t):
    y=Ch((O1,-700.,1,'hold'),(PO,FY-452.,HIT-PO,'fall'),(HIT+3,FY-520.,3,'soft'),(HIT+8,-900.,10,'soft'))(t);dn=t>=HIT;sq=.72 if HIT<=t<HIT+3 else 1.
    q=Ch((O1,sit(t,BX2,sw=0.,px=.2,py=.95,yaw=.3,h=(12.,-2.),hl=(-10.,-150.),hr=(98.,-210.),kl='griff',kr='griff',ar=None,br=1,m=M(16,0,1.),brow=(.9,.1),lid=.2),1,'hold'),(PO-4,sit(t,BX2,sw=0.,px=.2,py=.95,yaw=.3,h=(12.,-6.),hl=(-14.,-128.),hr=(82.,-222.),kl='griff',kr='zeig',ar=1.3,br=1,m=M(16,0,1.),brow=(.9,.1),lid=.2),4,'soft'),(PO+3,sit(t,BX2,sw=0.,px=.2,py=.95,yaw=.3,h=(12.,-2.),hl=(-14.,-128.),hr=(62.,-150.),kl='griff',kr='zeig',ar=1.5,br=1,m=M(16,0,1.),brow=(.9,.1),lid=.2),3,'snap'),(HIT+1,sit(t,BX2,sw=0.,px=.0,py=.0,yaw=.1,h=(0.,2.),hl=(-14.,-128.),hr=(62.,-150.),kl='griff',kr='zeig',ar=1.5,br=1,m=M(18,1.,-1.),brow=1.,lid=1.),1,'snap'),(RUB,sit(t,BX2,sw=0.,px=.0,py=-.6,yaw=.1,h=(0.,6.),hl=(-14.,-128.),hr=(48.,-262.),kl='griff',kr='flach',ar=-2.4,br=1,m=M(12,.0,-.9),brow=.9,lid=.2),6,'soft'),(REAL,sit(t,BX2,sw=0.,px=.0,py=.0,yaw=.0,h=(0.,0.),hl=(-14.,-128.),hr=(48.,-262.),kl='griff',kr='flach',ar=-2.4,br=1,m=M(10,.2,-.2),brow=1.2,lid=0.,pr=.7),4,'pop'))(t)
    if RUB<=t<REAL: q['hr']=(48+14*sin(t*.8),-262)
    q['sq']=sq
    def ov(c): riesig(c,BX2-6+14,y,pi/2,3.0,'zeig',t)
    def gf(c): 
        gface(t,0.,1.,1. if dn else 0.)(c)
    def fr(c):
        if HIT<=t<HIT+7: star(c,BX2+8,FY-330,110*(1-(t-HIT)/8.),.2,'#FFE95C')
        if HIT+3<=t<RUB+14: [star(c,BX2+100*cos(t*.3+i*2.1),FY-330+26*sin(t*.3+i*2.1),16,.2,'#FFE95C',5,4) for i in range(3)]
    return wide(t,0.,q,fr,gf,ov,inn=PO+2<=t<RUB)
def sP(t):
    """if that's how it is"""
    up=max(0,t-LIFT);ly=-(up**1.9)*3.4;gr=t>=GRAB
    q=Ch((P1,sit(t,BX2,sw=0.,px=.0,py=.0,yaw=.0,h=(0.,0.),hl=(-14.,-128.),hr=(48.,-262.),kl='griff',kr='flach',ar=-2.4,br=1,m=M(10,.2,-.2),brow=1.2,lid=0.),1,'hold'),(P1+4,sit(t,BX2,sw=0.,px=-.1,py=.0,yaw=.0,h=(0.,2.),hl=(-14.,-128.),hr=(74.,-214.),kl='griff',kr='zeig',ar=-1.5,br=1,m=M(22,0,1.4),brow=(1.1,.4),lid=.25),5,'pop'),(REACH-3,sit(t,BX2,sw=0.,px=.2,py=.95,yaw=.3,h=(12.,-6.),hl=(-14.,-128.),hr=(82.,-226.),kl='griff',kr='griff',ar=1.4,br=1,m=M(20,0,1.2),brow=.3,lid=.2),5,'soft'),(GRAB-3,sit(t,BX2,sw=0.,px=.2,py=.95,yaw=.3,h=(12.,-2.),hl=(-14.,-128.),hr=(62.,-140.),kl='griff',kr='griff',ar=1.5,br=1,m=M(20,0,1.2),brow=.3,lid=.2),4,'soft'),(LIFT,sit(t,BX2,sw=0.,px=.2,py=-.4,yaw=.1,h=(0.,14.),hl=(-14.,-128.),hr=(62.,-140.),kl='griff',kr='griff',ar=1.5,br=1,m=M(20,.8,1.),brow=1.,lid=0.),4,'pop'))(t)
    if up: q.update(at=(BX2,FY+ly),fl=(-10+20*sin(t*.8),-20,0),fr=(26-20*sin(t*.8),-10,0),p=(0,0),kn=None,hr=(62,-140-min(up*2.4,50)))
    hy=Ch((REACH,-900.,1,'hold'),(REACH+1,FY-268.,GRAB-REACH-1,'soft'))(t)+ly
    def ov(c): riesig(c,BX2-44,hy,pi/2+.1,2.5,'griff' if gr else 'offen',t)
    by=dict(sq=1.)
    return wide(t,0.,q,None,None,ov,ly=ly,inn=t>=GRAB-3,k=lerp(.86,.80,sm(LIFT,LIFT+20,t)),cy=lerp(400,250,sm(LIFT,LIFT+22,t)),nobag=up>0)
# ------------------------------------------------------------------ out again
def sQ(t):
    """by the collar, by himself"""
    u=EASE['soft'](clamp((t-OUT)/14.));o=Ch((Q1,0.,1,'hold'),(Q1+3,1.,4,'pop'),(PULL+2,.0,3,'snap'))(t);jy=0.
    def f(c):
        platz(c,t,0.,0.,True)
        if t<LAND: # out of the bag
            bag(c,LAPX,FY-112,dict(s=.8,o=o,sq=1.+.06*sin(t*1.3)),t,part='back')
            if t>=OUT-4: Y=lerp(FY+140,FY-190,u);c.save();c.clipRect(skia.Rect.MakeLTRB(-400,-600,2600,FY-212));timo(c,dict(at=(LAPX,Y),yaw=.1,px=0.,py=-.3,brow=1.,m=M(20,.8,1.),hl=(-60,-150),kl='offen',bl=-1,hr=(80,-216),kr='griff',ar=-2.3,br=1,fl=(-20,-10,0),fr=(20,-6,0)),t);c.restore()
            bag(c,LAPX,FY-112,dict(s=.8,o=o,sq=1.+.06*sin(t*1.3)),t,part='front')
        else:
            q=Ch((LAND,sit(t,sw=0.,px=.3,py=.6,yaw=.2,h=(6.,14.),hl=(-14.,-128.),hr=(62.,-140.),kl='griff',kr='griff',ar=1.5,br=1,m=M(16,.5,-.4),brow=1.,lid=0.,sq=.86),1,'hold'),(LAND+2,sit(t,sw=0.,px=.3,py=.8,yaw=.2,h=(4.,6.),hl=(-14.,-128.),hr=(62.,-140.),kl='griff',kr='griff',ar=1.5,br=1,m=M(12,.2,-.4),brow=1.1,lid=0.,sq=1.),5,'pop'),(PULL,sit(t,sw=0.,px=.4,py=.6,yaw=.3,h=(-6.,-4.),hl=(-14.,-128.),hr=(84.,-232.),kl='griff',kr='offen',ar=-1.2,br=1,m=M(16,.7,-.8),brow=1.2,lid=0.,sq=1.06),3,'snap'),(SIT,sit(t,sw=0.,px=.0,py=.0,yaw=.0,h=(0.,-3.),hl=(-10.,-140.),hr=(98.,-206.),kl='flach',kr='flach',ar=None,br=1,m=M(22,0,1.3,sh=0),brow=.8,lid=0.,sq=1.),5,'pop'))(t);inbag(c,q,t,dict(o=o*.65)) if t<PULL+2 else T_i(c,q,t,front=lapf(t,dict(o=o*.65,sq=.9 if t<PULL+5 else 1.)));gl=glove(c,BX+6,FY-352+(0),dict(cl=1,s=.62,run=0.,lol=True,face=-1,px=.3,ph=.4),t) if t>=LAND+3 else None
        LAND<=t<LAND+5 and star(c,LAPX,FY-120,70*(1-(t-LAND)/6.),.3)
    return pic(f,mtx(1.55,BX+50,FY-250,shk(t,((LAND,12),))))
def sR(t):
    """much better"""
    if t<SUS:
        do=Ch((R1,0.,1,'hold'),(DOO,1.,5,'snap'))(t);u=clamp((t-DOO-4)/float(TAKE-8-DOO-4));x=lerp(WX-20,1050,u);ph=(t-DOO)*.36;tk=t>=TAKE-7
        q=dict(at=(x,FY+10),face=-1,yaw=.6,lid=.55,brow=.6,m=M(20,0,1.2),px=.6,py=.1,tilt=.08*sin(ph),b=(0,-8*abs(sin(ph))*(u<1)),fl=(-20+44*cos(ph)*(u<1),-20*max(0,sin(ph))*(u<1),0),fr=(20-44*cos(ph)*(u<1),-20*max(0,-sin(ph))*(u<1),0),sway=.8*sin(ph)*(u<1),hl=(-90,-180),hr=(120-20*cos(ph),-190))
        if tk: v=sm(TAKE-7,TAKE,t);q.update(hr=(lerp(120,168,v),lerp(-190,-250,v)),kr='griff',b=(20*v,0),h=(30*v,16*v))
        s=sit(t,sw=.3,px=.8,py=-.3,yaw=.5,hl=(-10.,-140.),hr=(98.,-206.),kl='flach',kr='flach',br=1,m=M(22,0,1.3),brow=.9,lid=0.);got=t>=TAKE
        if got: s.update(hl=(-34.,-100.),hr=(44.,-104.),kl='ruhe',kr='ruhe')
        def f(c):
            platz(c,t,do);T_i(c,s,t,front=None if got else lapf(t));glove(c,BX+6,FY-352,dict(cl=1,s=.62,run=0.,lol=True,face=1,px=.8,ph=.4),t);t>=DOO+3 and (sh(c,x,FY+14,120),olga(c,q,t,hand=(lambda c_,o:bag(c_,o[1][0][0]+8,o[1][0][1]+lerp(110,164,sm(TAKE,TAKE+5,t)),dict(s=BS),t)) if got else None))
        return pic(f,mtx(1.02,960,560))
    # she looks. there's something on his head
    k=t<GLV+0
    if t<GLV_:
        q=dict(at=(760,1270),s=1.9,face=-1,yaw=.5,px=.8,py=.4,lid=Ch((SUS,.55,1,'hold'),(SUS+5,.15,4,'soft'))(t),brow=(.9),ang=.0,m=M(18,0,-.5),h=(10+10*sm(SUS,SUS+8,t),12),tilt=.08);return pic(lambda c:(platz(c,t),olga(c,q,t,8.)),mtx(1.,760-60,470))
    s=Ch((GLV_,sit(t,sw=0.,px=.8,py=-.6,yaw=.4,hl=(-34.,-100.),hr=(44.,-104.),kl='ruhe',kr='ruhe',br=1,m=M(24,0,1.4),brow=.9,lid=0.),1,'hold'),(GLV_+8,sit(t,sw=0.,px=.2,py=-.95,yaw=.2,hl=(-34.,-100.),hr=(44.,-104.),kl='ruhe',kr='ruhe',br=1,m=M(20,0,.8),brow=1.1,lid=0.),4,'soft'))(t)
    return pic(lambda c:(platz(c,t),T_i(c,s,t),glove(c,BX+6+max(0,t-GLV_-11)*46,FY-352-(max(0,t-GLV_-11)*26-max(0,t-GLV_-11)**2*2.2),dict(cl=1,s=.62,run=1. if t>GLV_+11 else 0.,lol=True,face=1,px=.8 if t<GLV_+4 or t>GLV_+9 else -.2,py=0. if t<GLV_+4 or t>GLV_+9 else .8,ph=.4+max(0,t-GLV_-11)),t)),mtx(2.1,BX+20,FY-270))
GLV_=GLV
AX=1060.
def sS(t):
    """it must be in here somewhere"""
    r=t-S1;dig=abs(sin(r*.7));q=dict(at=(AX,FY+10),face=-1,yaw=.6,lid=.4,brow=.4,m=M(14,0,-.3) if t<LOL else M(22,0,1.3),px=.5,py=.95,h=(26,26),tilt=.10,b=(10,0),hl=(64,-190),kl='griff',bl=-1,hr=(118,-200-30*dig),kr='griff',ar=1.4,br=-1)
    if t>=LOL: v=EASE['pop'](clamp((t-LOL)/5.));g=sm(GIV-4,GIV,t);q.update(hr=(lerp(118,lerp(130,196,g),v),lerp(-200,lerp(-430,-240,g),v)),ar=lerp(1.4,lerp(-1.2,.2,g),v),py=lerp(.95,.4,v),px=.8,h=(16,10))
    gl_=S1<=t<S1+6;fl=[(PIA,1500.,FY+20.,'p'),(UMB,1300.,FY-430.,'u'),(COWT,1760.,FY+30.,'c')]
    s=sit(t,sw=.3,px=.9,py=-.1,yaw=.6,hl=(-34.,-100.),hr=(44.,-104.),br=1,m=M(14,.4,.1) if t<LOL else M(20,.4,1.),brow=1.,lid=0.);got=t>=GIV
    if t>=GIV-6: v=sm(GIV-6,GIV,t);s.update(hr=(lerp(44,74,v),lerp(-104,-160,v)),kr='griff',ar=-.5,br=1,cheek=1.)
    def f(c):
        platz(c,t)
        for f_,x1,y1,k in fl:
            if t>=f_: u=clamp((t-f_)/12.);x=lerp(AX-150,x1,u);y=lerp(FY-330,y1,u)-420*4*u*(1-u)*.7;z=lerp(.3,1.,min(1,u*1.6));k=='p' and piano(c,x,y,z*.95,-u*2*pi if u<1 else 0,t);k=='u' and schirm(c,x+20*sin(t*.08),y+10*sin(t*.1),z,u*6*(u<1),t);k=='c' and cow(c,x,y,z*.95,-1,t,.4,abs(sin(t*.3)),.35,air=0. if u>=1 else 1.);f_+11<=t<f_+16 and k!='u' and star(c,x1,y1-10,90*(1-(t-f_-11)/6.),.2)
        T_i(c,s,t,hand=(lambda c_,o:lolly(c_,o[1][0][0]+16,o[1][0][1]-18,.8,-.1,t,1)) if got else None);sh(c,AX,FY+14,130);gl_ and glove(c,lerp(BX+70,AX-128,(t-S1)/5.),FY-340-60*4*((t-S1)/5.)*(1-(t-S1)/5.)+80*(t-S1)/5.,dict(cl=1,s=.62,run=1.,lol=True,ph=t),t);W0=(AX-150,FY-24-150)
        bag(c,AX-128,FY-140,dict(s=.8,o=.8,sq=1.+.04*sin(t*1.2),hd=0.35),t,part='back');olga(c,q,t,hand=(lambda c_,o:lolly(c_,o[1][0][0]+16,o[1][0][1]-22,.86,.1,t,1)) if LOL<=t<GIV else None);bag(c,AX-128,FY-140,dict(s=.8,o=.8,sq=1.+.04*sin(t*1.2)),t,part='front')
    return pic(f,mtx(Ch((S1,1.,1,'hold'),(LOL-2,1.25,10,'soft'))(t),Ch((S1,1130.,1,'hold'),(LOL-2,950.,10,'soft'))(t),Ch((S1,560.,1,'hold'),(LOL-2,600.,10,'soft'))(t),shk(t,((PIA+11,12),(COWT+11,12)))))
def rest_(c,t): piano(c,1500,FY+20,.95,0,t);schirm(c,1300+20*sin(t*.08),FY-430+10*sin(t*.1),1.,0,t);cow(c,1760,FY+30,.95,-1,t,.4,abs(sin(t*.3)),.35)
def sT(t):
    """and off she goes"""
    X=AX-90;by=FY+20;d=sm(INN+6,INN+30,t);st=t>=INN;pl=t>=PLOP;s=sit(t,sw=.3,px=.8,py=-.2+.8*d,yaw=.6,hl=(-34.,-100.),hr=(54.,-156.),kr='griff',ar=-.6,br=1,m=M(12,.5*(t>INN),0),brow=.5+.7*(t>INN),lid=0.)
    def f(c):
        platz(c,t);rest_(c,t);T_i(c,s,t,hand=lambda c_,o:lolly(c_,o[1][0][0]+16,o[1][0][1]-16,.8,-.1,t,1))
        if not st:
            u=(t-T1)/float(INN-T1);bag(c,X,by,dict(s=1.05,o=1.,hd=.35),t);olga(c,dict(at=(AX+70-60*u,FY+10-40*sin(u*pi)),face=-1,yaw=.5,lid=.45,m=M(20,0,1.2),px=.4,py=.6,fl=(-20,0,0),fr=(20+50*u,-120*sin(u*pi*.8),0),hl=(-120,-250),hr=(130,-250),kl='flach',kr='flach'),t)
        elif not pl:
            bag(c,X,by,dict(s=1.05,o=1.,hd=0.3,sq=1.+.05*sin(t*1.1)),t,part='back');c.save();c.clipRect(skia.Rect.MakeLTRB(-400,-900,2600,by-136));Y=lerp(FY-60,FY+560,d);olga(c,dict(at=(X,Y),face=-1,yaw=.3,lid=.5,brow=.6,m=M(20,0,1.2),px=.5,py=.1,hl=(-90,-440),hr=(lerp(110,70,d),lerp(-450,-520+8*sin(t),d)),kl='ruhe',kr='offen',ar=-1.4+.3*sin(t*.8),bl=-1,br=1,fl=(-10,0,0),fr=(10,0,0)),t);c.restore();bag(c,X,by,dict(s=1.05,o=1.,sq=1.+.05*sin(t*1.1)),t,part='front')
            if t>=PLOP-12: # the bag goes in as well
                z=sm(PLOP-12,PLOP,t)
        if pl and t<PLOP+8: star(c,X,by-70,150*(1-(t-PLOP)/9.),.2,'#FFE95C');[bubble(c,X+(i-2)*40,by-90-(t-PLOP)*(14+4*i),9+2*i,t) for i in range(5)]
    if INN+30<=t<PLOP: # it swallows itself
        z=sm(INN+30,PLOP,t)
        def f(c):
            platz(c,t);rest_(c,t);T_i(c,s,t,hand=lambda c_,o:lolly(c_,o[1][0][0]+16,o[1][0][1]-16,.8,-.1,t,1));c.save();c.translate(X,by);c.rotate(z*540);c.scale(1-z*.96,1-z*.96);c.translate(-X,-by);bag(c,X,by-0,dict(s=1.05,o=.2,sq=1.-.3*z),t);W_=Wob(c,t);W_.gr([(p,OS) for p in handp((X+4,by-236+110*z),pi/2,'griff',1.,1)]+[(one([(X+60,by-170),(X+70,by-250),(X+4,by-238+110*z)],[15,15,13]),CO)]);c.restore()
    return pic(f,mtx(1.05,1000,570,shk(t,((PLOP,12),))))
def sU(t):
    q=Ch((U1,sit(t,sw=1.,px=.6,py=.0,yaw=.4,hl=(-34.,-100.),hr=(50.,-156.),kr='griff',ar=-.6,br=1,m=M(12,0,.2),brow=.5,lid=.1,tilt=0.),1,'hold'),(LIK,sit(t,sw=1.,px=.6,py=.1,yaw=.4,hl=(-34.,-100.),hr=(44.,-168.),kr='griff',ar=-.6,br=1,m=M(12,.2,.4),brow=.2,lid=.3,tilt=0.),5,'soft'),(LKU-8,sit(t,sw=.0,px=.0,py=.0,yaw=.2,hl=(-34.,-100.),hr=(50.,-150.),kr='griff',ar=-.6,br=1,m=M(10,0,-.2),brow=(1.,.2),lid=.1,tilt=0.),5,'soft'),(LKU,sit(t,sw=.0,px=.0,py=-.95,yaw=.0,h=(-2.,-4.),hl=(-34.,-100.),hr=(50.,-150.),kr='griff',ar=-.6,br=1,m=M(10,.1,-.1),brow=1.,lid=0.,tilt=-.10),7,'soft'),(WAV,sit(t,sw=.0,px=-.1,py=-.95,yaw=.0,h=(-2.,-4.),hl=(-100.,-214.),kl='offen',al=-1.9,bl=-1,hr=(50.,-150.),kr='griff',ar=-.6,br=1,m=M(16,0,1.),brow=1.,lid=0.,tilt=-.10),6,'soft'),(WAV2+6,sit(t,sw=.4,px=-.1,py=-.95,yaw=.0,h=(-2.,-4.),hl=(-100.,-214.),kl='offen',al=-1.9,bl=-1,hr=(50.,-150.),kr='griff',ar=-.6,br=1,m=M(24,.9,1.),brow=1.1,lid=0.,tilt=-.10,cheek=1.),4,'pop'))(t);q.setdefault('cheek',0.)
    if WAV+4<=t<WAV2: q['al']=-1.9+.4*sin((t-WAV)*.6)
    if t>=WAV2+4: q['al']=-1.9+.5*sin((t-WAV)*.8)
    q['tong']=LIK+3<=t<LKU-9 and (t//5)%2;y=Ch((WAV2-7,-900.,1,'hold'),(WAV2-6,150.,9,'soft'))(t)
    def f(c): platz(c,t);rest_(c,t);sh(c,BX+20,FY+4,190);T_i(c,q,t,hand=lambda c_,o:lolly(c_,o[1][0][0]+16,o[1][0][1]-16,.8,-.1,t,1));t>=WAV2-7 and riesig(c,BX-230,y,pi/2-.35*sin((t-WAV2)*.45),3.0,'offen',t)
    k=Ch((U1,.98,1,'hold'),(LKU,1.3,10,'soft'),(WAV2-9,.84,8,'soft'))(t);return pic(f,mtx(k,Ch((U1,1080.,1,'hold'),(LKU,860.,10,'soft'),(WAV2-9,900.,8,'soft'))(t),Ch((U1,560.,1,'hold'),(LKU,600.,10,'soft'),(WAV2-9,470.,8,'soft'))(t)))
SH=((U1,sU),(T1,sT),(S1,sS),(R1,sR),(Q1,sQ),(P1,sP),(O1,sO),(N1,sN),(M1,sM),(L1,sL),(K4,sK4),(K1,sK),(J1,sJ),(I1,sI),(H1,sH),(G1,sG),(F1,sF),(E1,sE),(D1,sD),(C1,sC),(B,sB),(A,sA))
def frame(t):
    u=0.
    if t<OPN: u=1-EASE['soft'](clamp((t-3)/float(OPN-3)))
    if t>=V1: u=EASE['fall'](clamp((t-V1)/float(SHUT-V1)))
    if u>=1.:
        def f(c): lids(c,1.,t);BRP<=t and [bubble(c,960+30*sin((t-BRP)*.3+i),500-(t-BRP)*(16+3*i)-i*10,18+8*i,t) for i in range(2)]
        o=pic(f,mtx(1.+.02*(SHUT<=t<SHUT+3),960,540,shk(t,((SHUT,18),))))
    else:
        for f_,n in SH:
            if t>=f_: o=n(t);break
        if u>0: h=pic(lambda c:(c.clear(0),lids(c,u,t)));S_=skia.Surface(W,H);c=S_.getCanvas();c.clear(0);lids(c,u,t);a=S_.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);ia=255-a[...,3];o=cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),a[...,:3])
    if t>=END-8: o=cv2.multiply(o,np.ones(4),scale=max(0.,(END-1-t)/7.))
    return o
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'hb_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/hb1.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/hb1.jpg',frame,[int(x) for x in sys.argv[1:]],760,3)
