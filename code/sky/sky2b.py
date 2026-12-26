"""sky2b.py: what goes on behind his back"""
import sky2
from sky2 import *
import sky1
GS=.52;CY=CT+4-170*GS;BWX=1480.;LW=8.
arc=lambda a,b,u,h:(lerp(a[0],b[0],u),lerp(a[1],b[1],u)-4*h*u*(1-u))
def fade(t,t0): d=t-t0;return 3 if d<0 else 2 if d<2 else 1 if d<4 else 0
def zz(d): return (.72,.98,1.18,1.12,.95,.98,1.02)[int(max(0,min(6,d)))]
def st_(d): return 1 if d<2 else 2 if d<4 else 3
def pop_(f,d): f(st_(d),zz(d)) if d>=0 else None
def step_(ph,w=52.,l=30.,h=34.): return dict(fl=(-w+l*cos(ph),170-h*max(0,sin(ph))),fr=(w+l*cos(ph+pi),170-h*max(0,sin(ph+pi))))
def drop(c,t,t0,x,y,kind,a=1.35,s=.5,x1=None):
    """there was somebody. now there's paper"""
    u=clamp((t-t0)/7.);packet(c,lerp(x,x1 if x1 is not None else x,u)+16*sin(u*6)*(1-u),lerp(y,CT-22,u*u),a*u+.3*sin(u*7)*(1-u),s,kind,lw=6.5)
def beard(c,x,y,s,t):
    G=Gp(c,4.);G.group([(ell(x+dx*s,y+dy*s,r*s,r*s*.86),'#FFFFFF') for dx,dy,r in((-46,40,22),(-18,56,26),(16,58,25),(46,42,21),(0,86,18),(-50,-104,20),(-16,-122,26),(24,-116,22))],[(ell(x+dx*s,y+dy*s,r*s,r*s*.6),'#C9D6EA') for dx,dy,r in((-8,76,34),(40,64,24),(12,-106,30))])
def stack(t):
    """where the towels are"""
    if t<PUTT: q=oru(t);u=sm(PUTT-7,PUTT-1,t);x=q['at'][0]-(q['hl'][0]+q['hr'][0])/2.-34;y=FL+(q['hl'][1]+q['hr'][1])/2.+14;return lerp(x,TX,u*u),lerp(y,CT,u),.09*sin(t*.55)*(1-u)
    return TX,CT,0.
TT=CT-128.
def gul(c,t,part=0):
    e=dict(ear=(.12*sin(t*.3),.2+.1*sin(t*.23)),tail=.6*sin(t*.4),s=GS)
    D=lambda x,y=CY,**k:gula(c,{**e,**dict(at=(x,y)),**k},lw=LW,t=t)
    if t<GB:
        x,y,a=stack(t);sk=(.10*sin(t*2.2) if t>GB-8 else 0.);c.save();c.translate(x,y);c.rotate(math.degrees(a));packet(c,0,-128-30,.12+sk,.5,'gula',lw=6.5);c.restore();return
    if t<HOPD:
        d=t-GB;K=Ch((0,dict(px=0.,py=0.,hl=(-128.,50.),hr=(128.,50.),m=(20.,0.,.3),head=(0.,0.),tilt=0.,pr=1.),1,'hold'),(SEEO,dict(px=.7,py=.35,hl=(-128.,50.),hr=(136.,-120.),m=(34.,.7,1.),head=(6.,-6.),tilt=.12,pr=1.1),5,'pop'),(SEEJ,dict(px=-.85,py=.35,hl=(-90.,70.),hr=(100.,60.),m=(10.,.4,.0),head=(-18.,0.),tilt=-.12,pr=1.2),4,'snap'),(SEEJ+6,dict(px=-.8,py=.35,hl=(-20.,16.),hr=(26.,16.),m=(34.,.5,1.),head=(-22.,4.),tilt=-.1,pr=1.6),6,'pop'))(t);w=(20*sin(t*1.1) if SEEO+4<t<SEEJ else 0.);K=dict(K);K['hr']=(K['hr'][0]+w,K['hr'][1]);q=dict(K,eye=clamp((d-6)/3.),stage=st_(d),s=GS*zz(d));D(TX-6,TT+4-170*GS,**q);return
    if t<DIE1:
        if t<WLK: u=(t-HOPD)/float(WLK-HOPD);x,y=arc((TX-6,TT+4-170*GS),(1600,CY),u,60);D(x,y,px=-.8,py=.3,m=(34.,.6,1.),hl=(-130.,-90.),hr=(130.,-90.),fl=(-66.,140.),fr=(66.,140.),rot=-.1);return
        u=(t-WLK)/float(DIE1-WLK);D(lerp(1600,1546,u),CY-6*abs(sin((t-WLK)*.7)),px=-.8,py=.3,pr=1.4,m=(34.,.6,1.),hl=(-120.,-20.),hr=(110.,10.),lean=-.25,sq=.92+.08*clamp((t-WLK)/4.),**step_((t-WLK)*.7));return
    if t<RA1+2:
        d=t-DIE1
        if d<5: D(1546,CY,px=-.6,py=.2,m=(14.,.2,-.4),hl=(-120.,-20.),hr=(110.,10.),lean=-.25,stage=fade(t,DIE1),fl=(-90.,120.),fr=(52.,170.));return
        drop(c,t,DIE1+5,1546,CY,'gula');return
    def run(x0,x1,a,b,die):
        if t<die:
            u=clamp((t-a)/float(b-a));d=t-a;D(lerp(x0,x1,u),CY-26*abs(sin(d*.62)),px=-.8,py=.2,pr=1.3,m=(36.,.7,1.),hl=(-130.,-40.+30*sin(d*.62)),hr=(120.,-20.-30*sin(d*.62)),lean=-.4,stage=st_(d) if d<4 else 3,**step_(d*1.24,46,44,50))
        elif t<die+4: D(x1,CY,px=-.3,py=.1,m=(14.,.2,-.4),lean=-.4,hl=(-130.,-40.),hr=(120.,-20.),stage=fade(t,die),fl=(-90.,110.),fr=(60.,160.))
        else: drop(c,t,die+4,x1,CY,'gula')
    if t<RA3+2: run(1546,1470,RA1+2,RA1+13,RA1+13);return
    if t<NOSE_+2: run(1470,1398,RA3+2,RA3+13,RA3+13);return
    if t<GDEAD:
        s_=t>=STR;D(1392 if t<STR else 1398,CY,px=Ch((0,-.8,1,'hold'),(STR,-.75,4,'soft'))(t),py=.2 if not s_ else -.05,pr=1.5 if t<STR-2 else .75,m=(34.,.6,1.) if t<STR-2 else (16.,0.,-.7),hl=(-92.,-30.) if t<STR else (-100.,60.),hr=(20.,20.) if t<STR else (118.,56.),head=(-16.,6.) if t<STR else (0.,0.),lid=0. if t<STR+3 else .30,tilt=-.08 if t<STR else 0.,lean=0.,stage=fade(t,GOL+1) if t>=GOL else st_(t-NOSE_-2) if t<NOSE_+6 else 3);return
    if t<DRAG+4: drop(c,t,GDEAD,1398,CY,'gula');return
    if t<TOSS+2:
        x=lerp(1392,1236,EASE['out'](clamp((t-DRAG-4)/8.)))
        if t<FO1: packet(c,x,CT-26,1.35+.2*sin(t),.5,'gula',lw=6.5);return
        d=t-FO1;q=liz_hands(t);j=(3*sin(t*2.7),2*cos(t*3.3));p=(q[0]+j[0],q[1]+j[1])
        if d<7: packet(c,p[0],p[1],.4*sin(t*1.3),.5,'gula',lw=6.5,sx=1-.4*(d/7.))
        elif d<15: sheet_(c,p[0],p[1],.3*sin(t*1.5),.42,.4+.4*abs(sin(t)),.2*sin(t),6.5)
        else: block(c,p[0],p[1]+10,.2*sin(t*1.1),1-.5*clamp((d-15)/6.))
        return
    if t<ZB:
        u=clamp((t-TOSS-2)/9.);x,y=arc((1240,CT-70),(1412,CT-30),u,150);block(c,x,y+(0 if u<1 else -6*abs(sin((t-TOSS-11)*1.2))*math.exp(-(t-TOSS-11)/3.)),6.3*u,.5);return
    H=lambda y:(CT+2-y)/GS+30
    if t<ZST:
        hh=Ch((0,CT-60.,1,'hold'),(ZB,CT-190.,5,'big'),(ZB+6,CT-120.,4,'soft'),(ZB+10,CT-160.,4,'soft'),(ZB+14,CT-140.,4,'soft'),(ZST-5,CT-96.,5,'soft'))(t);L=Ch((0,(0.,-.3),1,'hold'),(ZB+4,(.0,.9),5,'snap'),(ZLOOK,(-.8,.1),4,'snap'))(t);an=t>=ZLOOK+2
        D(1412,hh,body=0,zh=H(hh),px=L[0],py=L[1],eye=clamp((t-ZB)/2.),pr=.8 if t<ZLOOK else .95,lid=.30 if an else 0.,m=(26.,.5,-.4) if not an else (24.,.0,-.9),hl=(-128.,30.) if not an else (-104.,-50.),hr=(128.,30.) if not an else (104.,-50.),ear=(.5*sin(t*1.6)*math.exp(-max(0,t-ZB)/8.),-.4*sin(t*1.6)*math.exp(-max(0,t-ZB)/8.)));return
    if t<INH:
        pk=lerpp
        X=Ch((0,(1412.,CT-96.),1,'hold'),(ZST,(1262.,CT-226.),8,'big'),(ZPUL+2,(1418.,CT-130.),9,'pop'),(THR-8,(1470.,CT-150.),7,'soft'),(THR-1,(1392.,CT-150.),4,'snap'),(THR+3,(1412.,CT-140.),6,'pop'))(t);hl=Ch((0,(-104.,-50.),1,'hold'),(ZST,(-140.,170.),8,'soft'),(ZPUL+2,(-40.,40.),8,'soft'),(THR-8,(60.,-140.),7,'soft'),(THR-1,(-140.,-60.),3,'snap'),(THR+4,(-100.,40.),6,'soft'))(t);hr=Ch((0,(104.,-50.),1,'hold'),(ZST,(120.,-70.),8,'soft'),(ZPUL+2,(40.,40.),8,'soft'),(THR-8,(110.,20.),7,'soft'),(THR+4,(100.,40.),6,'soft'))(t);fo=FO2-2<=t<FO2E
        if fo: j=10*sin(t*2.7);hl=(-34.+j,34.+j*.6);hr=(34.-j*.8,44.-j*.5)
        D(X[0],X[1],body=0,zh=H(X[1]),zx=(1412-X[0])/GS,px=-.5 if not fo else 0.,py=.6,lid=.30 if t<THR+3 else 0.,m=(24.,.0,-.6) if t<FO2E else (34.,.4,1.),hl=hl,hr=hr,tilt=-.25*clamp((X[0]-1412)/-150.));return
    if t<GRB+1:
        if t>=GD2+4: packet(c,JX+2,CT-172,.16,.5,'gula',lw=6.5,lump=.8);return
        u=clamp((t-INH)/6.);x,y=arc((1410,CT-150),(JX,CT-196),u,60);dd=t-INJ-4;ch=sin(dd*1.2);eat=t>=INJ+10
        D(x,y if t>INH+6 else y,body=0 if u<1 else 0,zh=H(y) if u<1 else 150,zx=(1412-x)/GS if u<1 else 0.,px=-.2 if not eat else 0.,py=.4 if not eat else -.2,hl=(-60.,20.) if u>=1 else (-130.,-60.),hr=(60.,20.) if u>=1 else (130.,-60.),m=(40.,1.,1.) if INJ+6<=t<INJ+10 else (26.,.12+.15*abs(ch),.8) if eat else (34.,.5,1.),happy=1. if eat and t<GD2-3 else 0.,head=(4*ch,3*abs(ch)) if eat else (0.,0.),stage=fade(t,GD2));return
    if t<PLOP:
        p=planep(t);packet(c,p[0]-10,p[1]+52,.5+.3*sin(t*.9),.5,'gula',lw=6.5,lump=.8);return
    if t<FR-4:
        if t<PLOP+5: u=(t-PLOP)/5.;p=planep(PLOP);packet(c,lerp(p[0]-10,BWX,u),lerp(p[1]+52,CT-56,u*u),.5+2*u,.5,'gula',lw=6.5,lump=.8)
        return
    if t<PICK+3:
        up=Ch((0,CT-20.,1,'hold'),(FR-4,CT-118.,6,'big'),(THF+3,CT-26.,4,'snap'),(SPL+6,CT-108.,6,'pop'))(t);L=Ch((0,(0.,-.2),1,'hold'),(FR+4,(.7,.1),5,'snap'),(SPL+6,(-.8,-.1),5,'snap'),(TRN-2,(.0,.0),3,'snap'))(t);dead=t>=TRN+2;pe=.0 if not dead else (.0 if not SWT<=t<SWT+9 else .55)
        D(BWX,up,px=L[0],py=L[1],m=(30.,.4,.9) if t<THF else (12.,.3,0.) if t<SPL+6 else (32.,.8,-.3) if not dead else (18.,0.,-.1),hl=(-120.,-60.) if not dead else (-128.,30.),hr=(120.,-60.) if not dead else (128.,-70.),eye=1. if not dead else (.2 if not pe else 1.),lid=0. if not dead or not pe else .55,pr=1.2 if not dead else .9,ear=(0.,.2) if dead else e['ear'],tail=0. if dead else e['tail'],stage=3 if t>=FR else st_(t-FR+4));beard(c,BWX,up-66*0-126*GS,GS,t);return
    if t<TIDY:
        q=barb(t);hx,hy=q['at'][0]+q['hr'][0]+16,FL+q['hr'][1]-6;sw=.28*sin((t-SHK)*1.5) if t>=SHK else -.05;tr=1-clamp((t-SHK)/12.)
        c.save();c.translate(hx,hy);c.rotate(math.degrees(sw));gula(c,{**e,**dict(at=(38,86),px=0.,py=.2,m=(18.,0.,-.1) if t<SHK+6 else (30.,.1,-.6),hl=(-80.,96.),hr=(70.,100.),fl=(-40.,186.),fr=(40.,186.),eye=.2 if not SHK+4<=t<SHK+12 else 1.,pr=.6,ear=(.0,.9),tail=0.)},lw=LW,t=t);tr>.05 and beard(c,38,86,GS*tr**.5,t);c.restore()
        if t>=SHK: R=random.Random(4);[F(c,ell(hx+38+(R.random()-.5)*60+(R.random()-.5)*22*(t-SHK),hy+50+(R.random()-.4)*8*(t-SHK)+.9*(t-SHK)**2*.5,9*R.random()+4,8*R.random()+3),'#FFFFFF') for _ in range(16) if t<SHK+18]
        return
    if t<TIDY2: pat=abs(sin((t-TIDY)*.8))*(t<TIDY+14);gula(c,{**e,**dict(at=(TX,TT-26),s=GS,sq=.34-.10*pat,eye=.2 if t<TIDY+14 else 1.,px=-.6,py=.0,m=(30.,.0,1.),hl=(-134.,50.),hr=(134.,50.),tail=0.)},lw=LW,t=t);return
    if t<LAS1+8: packet(c,TX,TT-30,.12,.5,'gula',lw=6.5);return
    if t<BRK:
        # alive, dead, alive, dead
        W=[(LAS1+8,LAS2+8,TX-6,1560),(ALT[0]+1,ALT[1]+1,1560,1490),(ALT[2]+1,ALT[3]+1,1490,1440),(ALT[4]+1,ALT[5]+1,1440,1410),(ALT[6]+1,ALT[7]+1,1410,1392)]
        for i,(a,b_,x0,x1) in enumerate(W):
            if a<=t<b_:
                d=t-a;u=clamp(d/float(b_-a-1))
                if i==0:
                    if d<8: D(TX-6,TT+4-170*GS,stage=st_(d),s=GS*zz(d),px=-.8,py=.3,m=(36.,.8,1.),hl=(-130.,-100.),hr=(130.,-100.));return
                    v=clamp((d-8)/12.);x,y=arc((TX-6,TT+4-170*GS),(1560,CY),v,70);D(x,y,px=-.8,py=.3,m=(36.,.8,1.),hl=(-130.,-90.),hr=(130.,-90.),fl=(-66.,140.),fr=(66.,140.));return
                D(lerp(x0,x1,u),CY-22*abs(sin(d*.7)),px=-.8,py=.2,pr=1.2,m=(36.,.8,1.),lean=-.4,hl=(-130.,-60.),hr=(120.,-30.),stage=min(3,1+int(d)),**step_(d*1.3,46,44,50));return
        L=[w for w in W if w[1]<=t];w=L[-1];drop(c,t,w[1],w[3],CY,'gula');return
    storm_g(c,t,e)
def block(c,x,y,a,h):
    """him, folded forward and back: a brick with ears"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));gula(c,dict(at=(0,-30),s=GS*.92,body=0,zh=130*h,eye=0.,m=(0.,0.,0.),hl=(-86.,60.),hr=(86.,60.),ear=(.3,.3)),lw=LW);c.restore()
def liz_hands(t): return (1236.,CT-88.)
def planep(t):
    """where the paper plane is: x, y, angle, face"""
    if t<FLY: return 1412.,CT-190.,-.1,-1
    HP=(786.,474.)
    if t<INH:
        Q=spline([(1400,470),(1180,372),(980,292),(780,262),(640,320),(650,410),(724,430),HP],6.);u=((t-FLY)/float(INH-FLY));u=u*.82+.18*u*u;i=min(len(Q)-4,int(u*(len(Q)-3)));p=Q[i];d=Q[i+3]-Q[i];f=1 if d[0]>=0 else -1;return p[0],p[1],atan2(f*d[1],f*d[0]),f
    if t<PGO: return HP[0],HP[1]+3*sin(t*1.7)*(t>PW+8),.95+.05*sin(t*2.3)*(t>PW+8),1
    P=[(PGO,HP),(PGO+8,(1000.,300.)),(GRB,(JX+4,CT-216.)),(OUT,(1470.,420.)),(PLOP,(1524.,452.))]
    for (a,p),(b,q) in zip(P,P[1:]):
        if t<b: u=(t-a)/float(b-a);x,y=lerpp(p,q,u);return x,y+(30*sin(u*pi) if b==GRB else 0.),(-.55*(1-u) if a==PGO else .30 if b==GRB else -.18 if b==OUT else .4*u),1
    u=clamp((t-PLOP)/8.);return lerp(1524,1600,u),lerp(452,CT-14,u*u),lerp(.4,.05,u),1
def liz(c,t):
    K0_=dict(s=GS*1.02,tail=1.)
    D=lambda x,y=CY,**k:lizs(c,{**K0_,**dict(at=(x,y)),**k},lw=LW,t=t)
    MP=lambda a=.35:packet(c,MX0-2,MY0+26,a,.52,'liz',lw=6.5)
    if t<LB: MP(.35+(.10*sin(t*2.2) if t>LB-7 else 0.));return
    def onframe(u):
        P=[(560.,240.),(640.,180.),(900.,176.),(1040.,186.),(1056.,300.),(1064.,560.)];Q=spline(P,8.);i=clamp(u)*(len(Q)-2);j=int(i);p=Q[j]+(Q[j+1]-Q[j])*(i-j);d=Q[min(len(Q)-1,j+3)]-Q[max(0,j-3)];return p[0],p[1],atan2(d[1],d[0])
    if t<DIE2:
        d=t-LB;u=.50*sm(LGO,DIE2,t);x,y,a=onframe(u);lizard(c,dict(at=(x,y),s=.52*zz(d),rot=a,stage=st_(d),jaw=clamp((t-LSEE)/4.)*(t<LGO+6)),lw=LW,t=t*(1.6 if t>LGO else .4));return
    if t<RA2+2:
        d=t-DIE2;x,y,a=onframe(.50)
        if d<5: lizard(c,dict(at=(x,y),s=.52,rot=a,stage=fade(t,DIE2)),lw=LW,t=DIE2*1.6);return
        packet(c,x,y-14+26*clamp((d-5)/5.)*0,1.3+.25*sin((d-5)*.9)*math.exp(-(d-5)/6.),.5,'liz',lw=6.5);return
    if t<RA4+2:
        u=lerp(.50,.98,sm(RA2+2,RA2+14,t));x,y,a=onframe(u)
        if t<RA2+14: lizard(c,dict(at=(x,y),s=.52,rot=a,stage=st_(t-RA2-2),jaw=.4),lw=LW,t=t*2.6)
        else: drop(c,t,RA2+14,1080,CT-90,'liz')
        return
    if t<NOSE_:
        d=t-RA4-2;u=clamp(d/11.);D(lerp(1086,1160,u),CY-24*abs(sin(d*.62)),lean=.35,hr=(110.,-30.+30*sin(d*.62)),hl=(-20.,-10.-30*sin(d*.62)),jaw=.5,px=.8,stage=st_(d) if d<4 else 3,**step_(d*1.24,30,44,50)) if t<RA4+14 else D(1160,CY,lean=.35,stage=fade(t,RA4+14),hr=(110.,-30.),px=.6);return
    if t<GOL+4:
        s_=t>=STR;D(1176 if not s_ else 1164,CY,lean=.14 if not s_ else .02,px=.8,py=.1 if not s_ else 0.,lid=.05 if not s_ else .36,jaw=.5 if t<STR-2 else 0.,hr=(96.,-20.) if not s_ else (92.,44.),hl=(60.,30.) if not s_ else (-66.,50.),crest=0. if not s_ else 1.,head=(8.,4.) if not s_ else (0.,-4.),pr=1. if not s_ else .8,stage=st_(t-NOSE_-2) if t<NOSE_+6 else 3,rf=1);return
    if t<GOR+1:
        X=Ch((0,1164.,1,'hold'),(DRAG-4,1330.,6,'snap'),(DRAG+4,1168.,8,'pop'),(LIDU-4,1196.,6,'soft'))(t);fo=FO1<=t<FO1E;j=12*sin(t*2.7);d=t-GOL
        hr=Ch((0,(92.,44.),1,'hold'),(GOL+5,(30.,-10.),6,'soft'),(DRAG-4,(120.,80.),6,'snap'),(FO1-2,(100.,0.),4,'soft'),(TOSS-4,(-10.,-60.),4,'soft'),(TOSS+1,(130.,-90.),3,'snap'),(LIDU-2,(110.,-40.),5,'soft'),(LIDU+6,(96.,-210.),6,'big'))(t);hl=Ch((0,(-66.,50.),1,'hold'),(GOL+5,(-10.,-10.),6,'soft'),(FO1-2,(84.,20.),4,'soft'),(TOSS-4,(-40.,-50.),4,'soft'),(TOSS+1,(-60.,30.),3,'snap'),(LIDU-2,(70.,-40.),5,'soft'),(LIDU+6,(20.,-210.),6,'big'))(t)
        if fo: hr=(104.+j,-6.-j*.6);hl=(84.-j*.8,30.+j*.5)
        D(X,CY-(30*sin(clamp((t-DRAG+4)/8.)*pi)),px=.7 if not fo else .6,py=.0 if not fo else .8,lid=.44 if t<LIDU+4 else .1,jaw=.25 if GOL+6<t<FO1 else 0. if t<LIDU+6 else .8,hr=hr,hl=hl,crest=.5,lean=.05,head=(0.,-4.) if not fo else (6.,6.),tilt=0. if t<TOSS+2 else -.08,stage=fade(t,GOR),rf=1)
        if fo: c.save();G=Gp(c,3.6);R=random.Random(int(t/2));[line_(c,[polar((1236,CT-88),a,52+18*R.random()),polar((1236,CT-88),a,74+22*R.random())],5,'#FFFFFF') for a in np.linspace(R.random(),R.random()+6,7)];c.restore()
        return
    if t<ZPUL+3:
        d=t-GOR
        if d<5: D(1196,CY,lid=.1,jaw=.8,hr=(96.,-210.),hl=(20.,-210.),px=.6,stage=fade(t,GOR),rf=1);return
        drop(c,t,GOR+5,1190,CY,'liz',a=1.5);return
    if t<THR+1:
        u=clamp((t-ZPUL-3)/7.);p=arc((1190,CT-24),(1412,CT-120),u,40)
        if t<FO2: packet(c,p[0],p[1],1.5-1.2*u,.5,'liz',lw=6.5);return
        d=t-FO2;p=(1412+3*sin(t*2.7),CT-112+3*cos(t*3.1))
        if d<8: packet(c,p[0],p[1],.4*sin(t*1.3),.5,'liz',lw=6.5,sx=1-.5*(d/8.))
        elif d<15: sheet_(c,p[0],p[1],.3*sin(t*1.5),.42,.4+.4*abs(sin(t)),.2*sin(t),6.5,cl=(GN,GM,GX))
        else:
            v=sm(THR-9,THR-3,t);plane(c,lerp(p[0],1500,v),lerp(p[1],CT-214,v),-.1-.3*v,.62,face=-1,lw=7.)
        t<FO2E and [line_(c,[polar((1412,CT-112),a,52+10*abs(sin(t+a))),polar((1412,CT-112),a,78+10*abs(sin(t+a)))],5,'#FFFFFF') for a in np.linspace(t,t+6,7)];return
    if t<UNF:
        x,y,a,f_=planep(t);al=PW<=t<OUT+3 or t>=GOR3+4;d=t-PW;stg=st_(d) if PW<=t<PW+5 else fade(t,OUT+1) if OUT<=t<OUT+5 else 3;plane(c,x,y,a,.62*(zz(d) if PW<=t<PW+7 else 1.),t,1 if al else 0,f_,max(1,stg) if al else 3,lw=7.);return
    if t<TIDY2:
        if t>=PICK+12: return
        d=t-UNF;dead=t>=TRN+2;hr=Ch((0,(110.,-60.),1,'hold'),(UNF+6,(96.,60.),5,'soft'),(THF-8,(-60.,-120.),6,'soft'),(THF,(134.,-40.),3,'snap'),(SPL+6,(90.,-60.),6,'soft'),(TRN,(120.,-70.),3,'snap'))(t);hl=Ch((0,(-90.,-60.),1,'hold'),(UNF+6,(60.,60.),5,'soft'),(THF-8,(70.,10.),6,'soft'),(THF,(-60.,30.),3,'snap'),(SPL+6,(70.,-60.),6,'soft'),(TRN,(-80.,10.),3,'snap'))(t)
        D(1610,CY,face=-1,px=.8 if not dead else .2,lid=.3 if t<THF+3 else 0. if not dead else (1. if not SWT+4<=t<SWT+12 else .5),jaw=.7 if UNF<=t<UNF+8 or THF<=t<SPL+4 else .3 if SPL+4<=t<TRN else 0.,hr=hr,hl=hl,lean=-.25 if THF-8<=t<THF else .35 if THF<=t<THF+8 else 0.,stage=st_(d),sq=zz(d) if d<6 else 1.,crest=1. if t>SPL+6 else .4,rf=1);return
    if t<LAS2+7: MP();return
    if t<BRK:
        W=[(LAS2+7,ALT[0]+1,0),(ALT[1]+1,ALT[2]+1,1),(ALT[3]+1,ALT[4]+1,2),(ALT[5]+1,ALT[6]+1,3),(ALT[7]+1,BRK,4)]
        for a,b_,i in W:
            if a<=t<b_:
                d=t-a;u=clamp(d/float(b_-a-1))
                if i<2: x,y,ro=onframe(lerp((0,.5)[i],(.5,.98)[i],u));lizard(c,dict(at=(x,y),s=.52,rot=ro,stage=min(3,1+int(d)),jaw=.5),lw=LW,t=t*2.6)
                else: D(lerp((0,0,1086,1130,1160)[i],(0,0,1130,1160,1176)[i],u),CY-22*abs(sin(d*.7)),lean=.35,hr=(110.,-40.),hl=(20.,-20.),jaw=.6,px=.8,stage=min(3,1+int(d)),**step_(d*1.3,30,44,50))
                return
        L=[w for w in W if w[1]<=t];i=L[-1][2]
        if i==0: x,y,_=onframe(.5);packet(c,x,y-14,1.3,.5,'liz',lw=6.5)
        else: drop(c,t,L[-1][1],(0,1086,1130,1160,1176)[i],CY,'liz')
        return
    storm_l(c,t,K0_)
# ------------------------------------------------------------------ and then it goes round
VC=(JX,400.)
def orb(t,i,n,r=560.,ry=.34,w=.24,ph0=0.): a=(t-TOR)*w+i*2*pi/n+ph0;g=clamp((t-BRK)/14.);return VC[0]+r*g*cos(a),VC[1]+150*sin(i*2.4)*g+r*ry*g*sin(a),sin(a),a
def storm_g(c,t,e):
    if t<TOR:
        D=dict(e,at=(1392,CY),px=-.2,py=.8,m=(20.,.5,-.5),hl=(-100.,-30.),hr=(130.,-90.),head=(6*sin(t*2),0.));gula(c,D,lw=LW,t=t);return
    if t<KITE-2: x,y,z,a=orb(t,0,2,430.,.30,.30);gula(c,{**e,**dict(at=(x,y),s=GS*(1.25+.35*z),rot=.3*sin(t*.4),m=(40.,1.,1.),hl=(-140.,-90.),hr=(140.,-90.),fl=(-80.,150.),fr=(80.,150.),px=.3,py=.0)},lw=LW,t=t);return
    if t<SWEETS+26:
        tg=max(0.,1-abs(t-TUG1-2)/4.,1-abs(t-TUG2-2)/4.);gula(c,{**e,**dict(at=(1420,CY+10*tg),s=GS*1.04,px=.55,py=-.8,pr=1.2,m=(38.,.8,1.),hl=(20.,-60.+90*tg),hr=(96.,-110.+110*tg),lean=-.2*tg,head=(4.,-4.+10*tg),sq=1-.08*tg,stage=fade(t,COUGH+2))},lw=LW,t=t);return
    if t<LANDT: x,y,a,sx=sky1b_fall(t,COUGH+5,LANDT-COUGH-6,TX,150.,TT-30.,50.);packet(c,x,y,a*(1-clamp((t-LANDT+4)/4.))+.12,.5,'gula',lw=6.5,lump=.8);return
    if t<LASTF: packet(c,TX,TT-30,.12,.5,'gula',lw=6.5,lump=.8);return
    fin(c,t,'g')
def storm_l(c,t,e):
    if t<TOR: lizs(c,{**e,**dict(at=(1176,CY),px=.2,jaw=.7,hr=(110.,-90.),hl=(-60.,-90.),crest=1.,head=(6*sin(t*2.2),0.))},lw=LW,t=t);return
    if t<KITE-2: x,y,z,a=orb(t,1,2,430.,.30,.30);lizs(c,{**e,**dict(at=(x,y),s=GS*(1.25+.35*z),rot=.3*sin(t*.4+1),jaw=1.,crest=1.,hr=(120.,-90.),hl=(-90.,-90.),fl=(-80.,140.),fr=(70.,150.),px=.6)},lw=LW,t=t);return
    if t<SWEETS+26: tg=max(0.,1-abs(t-TUG1-2)/4.,1-abs(t-TUG2-2)/4.);lizs(c,{**e,**dict(at=(1160,CY+10*tg),face=-1,px=.6,py=-.8,jaw=.7,tilt=-.35,hr=(80.,-110.+110*tg),hl=(10.,-60.+90*tg),crest=.6,stage=fade(t,COUGH+2),rf=1)},lw=LW,t=t);return
    if t<LANDT: x,y,a,sx=sky1b_fall(t,COUGH+5,LANDT-COUGH-6,MX0-2,60.,MY0+26.,40.);packet(c,x,y,a*(1-clamp((t-LANDT+4)/4.))+.35,.52,'liz',lw=6.5,lump=.8);return
    if t<LASTF: packet(c,MX0-2,MY0+26,.35,.52,'liz',lw=6.5,lump=.8);return
    fin(c,t,'l')
def sky1b_fall(t,t0,n,x,y0,y1,a): u=clamp((t-t0)/float(n));ph_=u*n*.3;return x+a*sin(ph_)*(1-u),lerp(y0,y1,u)-20*abs(cos(ph_))*(1-u),.5*cos(ph_)*(1-u),1.
def fin(c,t,who):
    """two full stomachs"""
    d=t-PUFF2-(0 if who=='g' else 3);x=1412. if who=='g' else 1168.
    if d<0 or t>=FLOP+5:
        s=.10*sin(t*2.) if -8<d<0 else 0.;packet(c,x,CT-46+(0 if t<FLOP else 0),(.06 if who=='g' else -.08)+s,.54,'gula' if who=='g' else 'liz',lw=6.5,lump=1.);return
    b=max(0.,1-abs(t-BURP-2)/5.) if who=='l' else max(0.,1-abs(t-BURP-9)/5.);z=zz(d);stg=st_(d) if t<FLOP else fade(t,FLOP)
    if who=='g': gula(c,dict(at=(x,CY),s=GS*1.04*z,stage=stg,lump=1.15,px=-.7,py=.1 if t<BURP+16 else -.1,m=(16.,0.,.6) if b<.1 else (34.,1.2*b,.0),hl=(-70.,40.),hr=(70.,40.),head=(0.,-14*b),happy=1. if t>BURP+18 else 0.,tail=.4*sin(t*.4),ear=(-.3*b,-.3*b)),lw=LW,t=t)
    else: lizs(c,dict(at=(x,CY),s=GS*1.06*z,stage=stg,belly=1.35,px=.7,lid=.35 if t<BURP+16 else .7,jaw=1.2*b,hl=(10.,60.),hr=(60.,54.),head=(0.,-12*b),tail=.6,crest=b),lw=LW,t=t)
    if b>.3: xx=x+(70 if who=='l' else -60);[edge(c,ell(xx+(14+i*13)*(1 if who=='l' else -1),CT-158-4*i,6+5*i,8+6*i),4,'#FFFFFF') for i in range(3)]
# ------------------------------------------------------------------ the jar
def jarstate(t):
    n=20 if t<INJ+6 else 19;n=n if t<SWEETS-10 else max(0,int(19-(t-SWEETS+10)*.9));n=0 if t>=LANDT else n
    return n
def lidpos(t):
    if t<LIDU+2: return JX,CT-140,0.
    if t<GOR+4: u=EASE['pop'](clamp((t-LIDU-2)/6.));return lerp(JX,1226,u),lerp(CT-140,CY-252*GS*1.02,u),-.06*u
    if t<ZPUL: u=clamp((t-GOR-4)/5.);return lerp(1226,1186,u),lerp(CY-134,CT-46,u*u),(.10+.2*sin(t*2)*(u<1))
    if t<LIDD+4: u=clamp((t-ZPUL)/6.);return lerp(1186,1100,u),lerp(CT-46,CT-4,u*u)-60*sin(u*pi),6.28*u
    if t<BRK+3: return JX,CT-140,0.
    if t<COUGH: x,y,z,a=orb(t,1,3,520.,.3,.33,1.);return x,y,t*.4
    u=clamp((t-COUGH-4)/float(LANDT-COUGH-4));return lerp(JX+40,JX,u),lerp(40,CT-140,u*u),.5*sin(u*9)*(1-u)
def thread(c,p,q,sag,t=0): string(c,p,q,sag,3.4)
def capehand(c,t,a,kind='faust',s=1.): 
    pass
def everything(c,t,k=1.):
    """the whole room, as it is at this moment"""
    beads(c,t,(1.*math.exp(-abs(t-ENT)/10.) if t<PUTT else 0.)+(1.2 if TOR<=t<COUGH else 0.));wind=TOR<=t<COUGH;b=barb(t);d=duda(t);o=oru(t);dk=t>=TRN
    if MIRR-9<=t<LASTF:                                     # the other one, who's got it too
        c.save();c.clipRect(skia.Rect.MakeXYWH(MX0,MY0,MX1-MX0,MY1-MY0));q=dict(b);q.update(at=(2*860.-b['at'][0]+26,FL-104),face=-b['face'],s=.94);person(c,'barb',q,t=t);F(c,rrect(MX0,MY0,MX1-MX0,MY1-MY0,0),'#A8DCE4',.34);[F(c,poly([(X,MY0-10),(X+w,MY0-10),(X+w-330,MY1+10),(X-330,MY1+10)]),'#FFFFFF',.22) for X,w in((820,60),(910,22),(1180,90))];c.restore()
    # on the counter, behind
    x,y,a=stack(t);tw=not wind and not(COUGH<=t<LANDT)
    if t>=PUTT and tw: towels(c,x,y,max(0.,blow(t,TX)),t)
    if not wind: bowl(c,BWX,CT,1.-.35*(t>=PLOP) if t<TOR else .0,'foam');
    MIR=t<RA4 or t>=TIDY2 and t<ALT[3];MIR and liz(c,t);HAIR=FLY+3<=t<PGO+10
    lx,ly,la=lidpos(t);lidback=lx<JX-120 or t>=LIDD
    n=jarstate(t);jar(c,JX,CT,n,False,'in')
    INJA=INH+5<=t<GRB+1
    if INJA:
        gul(c,t)
        if INJ+3<=t<INJ+13: u=clamp((t-INJ-3)/5.);candy(c,JX,lerp(CT-150,CT-190,u),1,14*(1 if t<INJ+10 else 1-(t-INJ-9)/4.))
    jar(c,JX,CT,n,False,'glass')
    IB=FR-4<=t<PICK+3;LH=LIDU-3<=t<ZPUL+7
    if not wind and not LH: lidd(c,lx,ly,la)
    if not wind and not IB: bowl(c,BWX,CT,0,'bowl')
    if not INJA and t<LASTF+999 and not IB and not wind and not PICK+3<=t<TIDY: gul(c,t) if t>=PUTT else None
    if IB: c.save();c.clipRect(skia.Rect.MakeXYWH(-2000,-2000,6000,2000+CT-22));gul(c,t);c.restore()
    if not wind and IB: bowl(c,BWX,CT,0,'bowl')
    if not MIR and not wind and not HAIR: liz(c,t)
    if not wind and LH: lidd(c,lx,ly,la)
    if PLOP+4<=t<PLOP+14: puff(c,BWX,CT-60,70,(t-PLOP-4)/10.,8)
    if THF<=t<SPL: u=(t-THF)/float(SPL-THF);p=arc((1540,CY-20),(BX+6,FL-492),u,60);G=Gp(c,4.);G.group([(ell(p[0]+dx,p[1]+dy,rr,rr*.9),'#FFFFFF') for dx,dy,rr in((0,0,24),(-20,8,17),(18,10,18),(26,-6,12),(48,-2,8))],[(ell(p[0]+8,p[1]+12,24,14),'#C9D6EA')])
    if wind: storm(c,t,-1)
    # people
    fl_=t>=KITE-2 and t<COUGH
    if t<LASTF:
        heap(c,CHR,FL+34,8 if t<COUGH else 1);chair(c,CHR,FL,'back',t)
        if not(TOR<=t<LANDT-1): person(c,'duda',d,t=t,lint=LT);chair(c,CHR,FL,'front',t)
        else: chair(c,CHR,FL,'front',t)
        if SN2-4<=t<UPC or BOI-10<=t<BOI-6: pass
        def tools(G,w,a_,w2,a2):
            if t<ENT-6 and t>=UPC-2: curl(c,w2[0]+4,w2[1]-(18 if t<SADB else -18),.95,.4+.1*sin(t*.3));scissors(G,add(w,(6,4)),1.2,.1);return
            if t>=PICK-4 and t<BACKB or t>=UNC and t<WHIP-6: 
                return
            if t>=WHIP-6: return
            cb=(TAPC-5<=t<TAPC+10);G.group([(poly([add(w,rot(p,a_ if not cb else 2.9)) for p in((-8,-7),(78,-7),(78,1),(-8,1))]),'#3FA7A0')]+[(poly([add(w,rot(p,a_ if not cb else 2.9)) for p in((6+i*9,0),(10+i*9,0),(9+i*9,13),(7+i*9,13))]),'#3FA7A0') for i in range(8)],lw=3.);scissors(G,add(w2,(6,0)),a2,.5*abs(sin(t*.9)) if not dk or t>=BACKB else .1)
        person(c,'barb',b,t=t,lint=LT,hand=tools)
        if PICK+3<=t<TIDY: gul(c,t)
        if TOR+2<=t<UNC: hoodie(c,b,t)
        if UNC<=t<UNC+12: e=t-UNC;X_,Y_=1090+34*e,470-26*e+2.6*e*e;G=Gp(c,5.);G.group([(blob([(X_-70,Y_-30,0),(X_-10,Y_-52),(X_+70,Y_-26,0),(X_+84,Y_+44,0),(X_+10,Y_+28),(X_-60,Y_+54,0)]),'#FFFFFF')],[(blob([(X_-90,Y_+20,0),(X_,Y_+2),(X_+100,Y_+16,0),(X_+100,Y_+90,0),(X_-90,Y_+90,0)]),'#C2CCE4')])
        if SN1<=t<SN1+14 or SN2<=t<SN2+10: s0=SN1 if t<SN2 else SN2;e=t-s0;curl(c,890-3*e,560+1.6*e*e,.8,e*.4)
    if HAIR: liz(c,t)
    if t<PUTT: towels(c,0,0) if False else (c.save(),c.translate(x,y),c.rotate(math.degrees(a)),towels(c,0,0,0,t),c.restore(),gul(c,t))
    if t>=HOT-1 and t<LASTF: G=Gp(c,5.);G.group([(poly([(STX-40,FL-66),(STX-28,FL-66),(STX-44,FL+4),(STX-54,FL+4)]),'#C98F55'),(poly([(STX+28,FL-66),(STX+40,FL-66),(STX+54,FL+4),(STX+44,FL+4)]),'#C98F55')]);G.group([(ell(STX,FL-74,56,14),'#D63E3E')],[(ell(STX+16,FL-68,50,12),'#94283A')])
    if t<LASTF and not(TOR<=t<LANDT+2): person(c,'oru',o,t=t,lint=LT)
    if t>=PUTT and False: pass
    if LANDT+0<=t: pass
    if fl_: kites(c,t)
    if wind: storm(c,t,1)
    if COUGH<=t<LCURL+30: settle(c,t)
def hoodie(c,b,t):
    """a towel, just where he doesn't want it"""
    x=b['at'][0]-b['head'][0]*1.;y=FL+b['head'][1];w=6*sin(t*.9)*(t<COUGH);G=Gp(c,5.4);b_=Ch((0,1.,1,'hold'),(SWEETS+4,1.34,16,'pop'))(t);c.save();c.translate(x,y+20);c.scale(b_,b_);c.translate(-x,-y-20);G.group([(blob([(x-58,y-58),(x-20,y-86),(x+26,y-84),(x+60,y-52),(x+66+w,y+20),(x+80+w,y+74,0),(x+30+w,y+62),(x-10,y+76,0),(x-44+w,y+60),(x-78+w,y+70,0),(x-64,y+10)]),'#FFFFFF')],[(blob([(x+16,y-90,0),(x+30,y-20),(x+22+w,y+80,0),(x+120,y+80,0),(x+120,y-90,0)]),'#C2CCE4'),(tube([(x-70+w,y+52),(x-10,y+58),(x+70+w,y+54)],[3,3,3]),'#5FB4C8')]);G.group([(ell(x-14,y+14,13,12),'#FFFFFF')],[(ell(x-8,y+20,12,10),'#C2CCE4')],lw=3.6);c.restore()
def flyer(c,who,x,y,a,face,t,lines=None):
    q=P_(who,**{**dict(yaw=.35,nod=-.1,m=ME(26,1.,1.1,0,1),cheek=1.,brow=1.2,wind=-1.1+.2*sin(t*.8),kl='offen',kr='offen',bl=-1,br=1),**eyes(-.15,.5,.2)});s=SP[who];q.update(hl=(-80.,s['ch']-70+10*sin(t*.7)),hr=(76.,s['ch']-60-10*sin(t*.7)),fl=(-26.,-16+14*sin(t*.9),.6),fr=(20.,-16-14*sin(t*.9),.6));c.save();c.translate(x,y);c.scale(face,1);c.rotate(math.degrees(a));q['at']=(0.,-s['ch']);person(c,who,q,t=t);c.restore()
def kites(c,t):
    """somebody else holds the line now"""
    u=sm(KITE-2,KITE+10,t);v=clamp((t-COUGH+2)/4.);tg=max(0.,1-abs(t-TUG1-3)/5.,1-abs(t-TUG2-3)/5.)
    A=(lerp(1000,900,u)+16*sin(t*.23),lerp(420,170,u)+14*sin(t*.31)+46*tg);B=(lerp(1580,1680,u)+16*sin(t*.21+1),lerp(420,176,u)+14*sin(t*.29+2)+46*tg);h1=(1160-80*GS*1.02,CY-110*GS);h2=(1420+96*GS,CY-110*GS+0);tg2=110*GS*tg;string(c,add(h1,(0,tg2)),add(A,(20,40)),8,3.4);string(c,add(h2,(0,tg2)),add(B,(-20,40)),8,3.4);flyer(c,'duda',A[0],A[1],-.95+.1*sin(t*.3),-1,t);flyer(c,'oru',B[0],B[1],-.95+.1*sin(t*.27+1),1,t)
def storm(c,t,side):
    g=clamp((t-BRK)/12.);L=[]
    for i in range(16): x,y,z,a=orb(t,i,16,300+31*(i*7%16),.26+.02*(i%5),.34-.004*(i%7),i*1.3);L.append((z,'candy',x,y-60+26*(i%6),i))
    for i in range(9): x,y,z,a=orb(t,i,9,360+38*(i*5%9),.3,.29,i*2.1);L.append((z,'curl',x,y-90+30*(i%6),i))
    for i in range(3): x,y,z,a=orb(t,i,3,560,.24,.26,i*.6);L.append((z,'towel',x,y-140+80*i,i))
    x,y,z,a=orb(t,0,1,640,.2,.31,2.);L.append((z,'bowl',x,y,0))
    for z,k_,x,y,i in sorted(L):
        if (z>0)!=(side>0): continue
        if k_=='candy':
            if t>=SWEETS:
                tgt=((900.,140.),(1680.,150.),(1160.,CY-120*GS),(1420.,CY-60))[i%4];u=clamp((t-SWEETS-i*.9)/9.)
                if u>=1: continue
                x,y=lerp(x,tgt[0],u*u),lerp(y,tgt[1],u*u)
            candy(c,x,y,i,17+6*z)
        elif k_=='curl':
            if t>SWEETS+4+i: u=clamp((t-SWEETS-4-i)/8.);x,y=lerp(x,BX,u),lerp(y,430,u*u)
            if t>SWEETS+12+i: continue
            curl(c,x,y,1.+.3*z,t*.5+i)
        elif k_=='towel': w=.5+.5*sin(t*.5+i*2);cl,cd=(('#7FD0C0','#4A9A9A'),('#FFD9A0','#D8A46A'),('#F28FA8','#C85A84'))[i];G=Gp(c,4.6);G.group([(blob([(x-80,y-30+20*w,0),(x-20,y-46-20*w),(x+80,y-24+30*w,0),(x+70,y+34+20*w,0),(x,y+16-20*w),(x-74,y+36,0)]),cl)],[(blob([(x-90,y+20,0),(x,y+4-20*w),(x+90,y+20+20*w,0),(x+90,y+80,0),(x-90,y+80,0)]),cd)])
        elif side>0: bowl(c,x,y,.6)
    side<0 and gul(c,t) if False else None
    if side>0 or t>=KITE-2 and side<0:
        if t<KITE-2 or side<0: gul(c,t);liz(c,t)
def settle(c,t):
    """everything knows where it lives"""
    u=clamp((t-COUGH)/float(LANDT-COUGH));v=u*u
    for i in range(4): 
        if t<LANDT+i*2: q=clamp((t-COUGH-i*2)/float(LANDT-COUGH));y=lerp(-160-90*i,CT-i*32,q*q);cl,cd=(('#FFFFFF','#C2CCE4'),('#7FD0C0','#4A9A9A'),('#FFD9A0','#D8A46A'),('#F28FA8','#C85A84'))[i];G=Gp(c,4.6);dx=(-2,3,-4,1)[i];G.group([(blob([(TX-92+dx,y-30),(TX+70+dx,y-31),(TX+92+dx,y-15),(TX+88+dx,y-2,0),(TX-90+dx,y-1),(TX-99+dx,y-15)]),cl)],[(rrect(TX-120,y-9,240,12,0),cd)])
    if t<LANDT-1: y=lerp(170,FL-222,v);q=duda(LANDT+2);q=dict(q);q['at']=(CHR,FL-(FL-222-170)*(1-v));q['wind']=0.;person(c,'duda',{**q,'m':ME(9,.3,0),**eyes(-.2,0,.8)},t=t);chair(c,CHR,FL,'front',t)
    if t<LANDT+2: v2=clamp((t-COUGH)/float(LANDT+2-COUGH))**2;q=dict(oru(LANDT+3));q['at']=(lerp(1690,STX,v2),FL-560*(1-v2));person(c,'oru',{**q,'m':ME(9,.3,0),**eyes(-.2,0,.8)},t=t)
    if LCURL-14<=t<LCURL+30: e=clamp((t-LCURL+14)/14.);curl(c,1190+30*sin(e*7)*(1-e),lerp(330,FL+40,e*e),.95,e*5)
# ------------------------------------------------------------------ where one looks from
CAMS=[(0,((0,(1.75,880.,560.),1,'hold'),(BOI+8,(1.95,890.,550.),30,'soft'))),(UPC-3,((0,(2.3,985.,450.),1,'hold'),(ONH,(2.5,975.,440.),16,'soft'))),(ENT-5,((0,(1.2,1880.,640.),1,'hold'),(ENT+10,(1.25,1760.,640.),22,'soft'))),(SEEJ1-6,((0,(2.5,1340.,560.),1,'hold'),(REACH,(2.75,1340.,555.),14,'soft'))),(HOT-2,((0,(1.45,1800.,700.),1,'hold'),(SEEF,(1.3,1640.,720.),12,'soft'))),(CHAIN-8,((0,(1.9,1350.,850.),1,'hold'),)),
 (CUT_R,((0,(2.2,1690.,470.),1,'hold'),(SEEJ,(2.2,1610.,490.),14,'soft'),(HOPD+4,(2.3,1540.,520.),14,'soft'))),(CUT_L,((0,(2.1,690.,330.),1,'hold'),(LGO,(1.9,800.,360.),16,'soft'))),(GLO-8,((0,(4.4,STX-6.,650.),1,'hold'),(GLO,(4.9,STX-6.,650.),20,'soft'))),(GLD-8,((0,(3.7,800.,590.),1,'hold'),(GLD,(4.1,800.,590.),20,'soft'))),
 (RA1,((0,(2.1,1500.,540.),1,'hold'),)),(RA2,((0,(1.9,1010.,400.),1,'hold'),)),(RA3,((0,(2.4,1430.,545.),1,'hold'),)),(RA4,((0,(2.4,1150.,545.),1,'hold'),)),(NOSE_-1,((0,(2.3,JX,530.),1,'hold'),(STR,(2.9,JX,530.),30,'soft'),(GOL+6,(2.4,JX,530.),10,'soft'),(TOSS,(2.3,JX+10,510.),10,'soft'),(ZST,(2.2,JX+30,480.),12,'soft'))),
 (FLY,((0,(1.45,1010.,470.),1,'hold'),(FLY+7,(1.7,880.,470.),10,'soft'))),(INH,((0,(2.5,JX,460.),1,'hold'),(INJ+4,(2.8,JX,450.),20,'soft'))),(PW-3,((0,(3.0,830.,540.),1,'hold'),(PGO-1,(1.4,1080.,460.),6,'snap'),(GRB,(1.7,1360.,480.),14,'soft'),(PLOP,(2.3,1530.,530.),12,'soft'))),(SPL-3,((0,(3.1,BX-10,460.),1,'hold'),(STOPS,(3.4,BX-10,450.),16,'soft'))),(TRN-6,((0,(1.6,1330.,500.),1,'hold'),(LOOKB,(2.2,1420.,500.),12,'soft'),(SWT-2,(2.5,1460.,500.),10,'soft'),(PICK,(1.8,1330.,480.),8,'soft'))),
 (TIDY,((0,(1.9,1560.,520.),1,'hold'),)),(TIDY2,((0,(1.6,750.,430.),1,'hold'),)),(LIDD,((0,(2.0,1220.,520.),1,'hold'),)),(GRL-10,((0,(1.0,1330.,640.),1,'hold'),)),(GRL,((0,(4.9,STX-6.,650.),1,'hold'),)),(GRL+7,((0,(4.1,800.,590.),1,'hold'),)),(LAS1-5,((0,(1.25,1660.,680.),1,'hold'),)),(LAS2-6,((0,(1.35,960.,640.),1,'hold'),(LAS2+8,(.92,1340.,600.),10,'soft'))),
 (TOR,((0,(.92,1310.,480.),1,'hold'),(TOR+4,(1.0,1290.,430.),20,'soft'))),(KITE,((0,(1.02,1290.,380.),1,'hold'),(TUG1,(1.12,1290.,360.),30,'soft'))),(COUGH,((0,(.90,1330.,560.),1,'hold'),)),(UNC-3,((0,(2.2,1080.,520.),1,'hold'),)),(SEEE,((0,(1.9,1200.,520.),1,'hold'),)),(INNO-4,((0,(4.2,STX,650.),1,'hold'),)),(INNO+5,((0,(3.9,790.,600.),1,'hold'),)),(MIRR-9,((0,(2.0,1010.,500.),1,'hold'),)),(MIRR,((0,(2.4,960.,430.),1,'hold'),(TOUCH,(2.7,960.,400.),12,'soft'),(JOY,(2.1,960.,440.),6,'pop'))),(WHIP-6,((0,(1.25,1100.,560.),1,'hold'),)),
 (LASTF,((0,(2.5,JX,540.),1,'hold'),(PUFF2,(2.75,JX,540.),40,'soft'))) ]
CAMS=[(a,Ch(*k)) for a,k in CAMS]
def cam(t): i=max(j for j,(a,_) in enumerate(CAMS) if a<=t);return CAMS[i][1](t)
def shake(t):
    for t0,a in((SN1,5.),(TAPC,6.),(GOR+9,7.),(SPL,12.),(BRK,10.),(LANDT,12.)):
        s=sh_(t,t0,a,8)
        if s!=(0,0): return s
    return (7*sin(t*2.1),6*cos(t*2.7)) if TOR<=t<COUGH else (0,0)
def frame(t):
    k,cx,cy=cam(t);sk=shake(t);m=mtx(k,cx,cy,sk);o=put(None,'shop',k,cx,cy,sk)
    a=layer(lambda c:everything(c,t,k),m);o=over_(o,a)
    def front(c):
        fv=CHAIN-9<=t<CUT_R;x,y,s=(1290.,1040.,1.3) if not fv else (1290.,930.,1.);p=fanp(t);sag=0. if t>=SPIN else .0
        if t<LASTF+999: fan(c,x,y,s,p,t,fon(t),broken=0.)
        ln=lambda p_,q_,sg:thread(c,p_,q_,sg)
        if LAS1-6<=t<BRK: q=oru(t);h=(q['at'][0]+q['hr'][0],FL+q['hr'][1]);u=clamp((t-LAS1-2)/4.);tip=(lerp(h[0]+20,x+112*s*max(.42,cos(p)),u),lerp(h[1]-20,y-30,u)-60*sin(u*pi));t<LAS1+2 and edge(c,ell(h[0]+20,h[1]-24,34,16,t*.9),4.,'#FFF8E8');t>=LAS1+2 and ln(h,tip,(1-u)*40+(14 if p<0 else 3))
        if LAS2-3<=t<BRK: u=clamp((t-LAS2-1)/4.);h=(CHR+80,FL-150);tip=(lerp(h[0],x-112*s*max(.42,cos(p)),u),lerp(h[1],y-30,u)-60*sin(u*pi));G=Gp(c,5.);ln(add(h,(8,0)),tip,(1-u)*40+(14 if p>0 else 3));G.group([(q_,SP['duda']['sk']) for q_ in handp(add(h,(-14,4)),0.,'faust',.82,1)]+[(tube([add(h,(-52,20)),add(h,(-14,4))],[10,9],False),SP['duda']['sk'])],root=[(h[0]-56,h[1]+22,16)])
    o=over_(o,layer(front,m))
    if FLOP+8<=t:
        r=lerp(1200.,0.,sm(0,1,(t-IRIS)/14.)) if t>=IRIS else 1300.;Mk=np.zeros((H,W),np.uint8);r>1 and cv2.circle(Mk,(960*8,int(560*8)),int(r*8),255,-1,cv2.LINE_AA,3);m3=cv2.merge([Mk]*3);o=cv2.add(cv2.multiply(o,m3,scale=1/255.),cv2.multiply(np.full_like(o,(20,14,18)),cv2.merge([255-Mk]*3),scale=1/255.))
    return o
