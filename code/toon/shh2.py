"""shh2.py: "Shh!" 2, the night light. python3 hut.py; python3 shh2.py 10 40 .. -> /tmp/shh2.jpg; lint a b; render a b"""
from shh1 import *
import shh1 as S1
from hut import *
from hut import BS as HB
T_='/home/claude/test/';LT=Lint()
BX_,BY=1640.,985.;LX,LY=1240.,960.;CXU,CYU=800.,985.;FX0,FY0=800.,952.;ST2=1085.;MXX,MYY=2170.,850.
OUTT=172                                                          # the lamp goes out
EYES,POV,BACK,UP,HIT,GHOST,BUMP=178,240,278,306,366,384,432
E1,E2=440,470;PULL,PROUD,CREAK,CLING=486,508,526,532;DOWN,GO,ALONE,RET,SIT=566,582,622,664,684;OPEN=706;FACE,ALL,NIGHT=736,792,868;SHUTM,POPEYE,REOP=908,926,936;END=1012
NAVY=(.25,.26,.54);DK='#1B1A38'
# ------------------------------------------------------------------ him
def kata(t):
    """the last ones before bed. They are aimed at nobody"""
    K=Ch((0,Q(PEEK,**eyes(.3,.8,.6,0.)),1,'hold'),(4,Q(PEEK,pel=(6.,-44.),chest=(18.,-80.),head=(26.,-142.),fl=(-34.,0.,0.),fr=(34.,0.,0.),hr=(86.,-88.),kr='faust',hl=(-30.,-78.),kl='faust',yaw=.8,**eyes(.35,.9,.7,0.)),4,'snap'),(14,Q(PEEK,pel=(-4.,-44.),chest=(-10.,-80.),head=(-14.,-142.),fl=(-34.,0.,0.),fr=(34.,0.,0.),hl=(-86.,-90.),kl='faust',hr=(28.,-76.),kr='faust',yaw=-.8,**eyes(.35,.9,-.7,0.)),4,'snap'),(24,Q(PEEK,pel=(-10.,-54.),chest=(-22.,-88.),head=(-30.,-148.),tilt=-.16,fl=(-12.,0.,0.),fr=(56.,-64.,-.8),hl=(-60.,-110.),hr=(24.,-92.),kl='faust',kr='faust',yaw=.8,tuft=.5,**eyes(.35,.9,.7,-.1)),4,'snap'),(38,Q(PEEK,yaw=-.7,**eyes(.2,.2,-.6,0.)),7,'pop'),(46,Q(PEEK,pel=(6.,-52.),chest=(-10.,-84.),head=(-30.,-128.),nod=.5,tilt=-.30,hl=(-34.,-60.),hr=(20.,-60.),kl='flach',kr='flach',yaw=-.6,**SHUT),7,'soft'),(60,Q(PEEK,yaw=.8,**eyes(.2,.2,.7,0.)),7,'pop'))
    return Q(act(K,t),at=(1330.,ST2))
def bedface(t):
    K=Ch((84,eyes(.15,-.1,.0,.3),1,'hold'),(94,eyes(.1,-.3,-.85,.1),6,'soft'),(104,dict(eyes(1.,-.3,-.6,.1)),5,'soft'),(142,eyes(-.1,-.1,-.85,.0),4,'pop'),(154,eyes(1.,-.2,-.5,.1),6,'soft'),(166,eyes(-.2,-.1,-.85,.0),4,'pop'),(OUTT+3,dict(WOW,px=-.6),3,'snap'),(188,eyes(1.,0.,0.,0.),2,'lin'),(191,dict(WOW,px=0.),2,'lin'),(200,dict(WOW,px=-.8,pr=.55),4,'pop'),(212,dict(WOW,px=.8,pr=.55),4,'pop'),(224,eyes(1.,0.,.8,0.),2,'lin'),(227,dict(WOW,px=.8,py=-.2,pr=.48),2,'lin'),(BACK,dict(WOW,px=.8,py=-.2,pr=.42,eye=1.16),1,'hold'),(BACK+16,eyes(.35,.9,.8,-.1,.8),6,'pop'))
    return K(t)
def him(t):
    if t<68: return kata(t)
    if t<84: u=(t-68)/16.;return Q(at=(lerp(1330,1700,u),lerp(ST2,930,u)-150*4*u*(1-u)),spoon=True,**AIRP(u))
    if t<UP: return None                                          # in bed, see abed
    if t<UP+12: u=(t-UP)/12.;return Q(at=(lerp(1700,1930,u),lerp(930,ST2-40,u)-90*4*u*(1-u)),spoon=False,**dict(AIRP(u),kr='griff',hr=(60.,-120.)))
    if t<HIT-20:
        K=Ch((UP+12,dict(LAND,sq=.84,spoon=False,kr='griff'),1,'hold'),(UP+14,FIGHT,8,'pop'))
        if t<UP+24: return Q(act(K,t),at=(1930.,ST2-40))
        x,p=tip(MS,t,gy=ST2-40);z=2.2*(1 if t%2 else -1);return Q(p,at=(x,ST2-40),spoon=False,hr=(64.,-104.+z),kr='griff',angr=-pi/2+.35,hl=(48.,-92.+z),kl='griff',lfront=True,head=(p['head'][0]+z*.7,p['head'][1]),**dict(eyes(-.5,-.2,.8,-.3,.6)))
    if t<HIT-10: u=sm(HIT-20,HIT-12,t);return Q(mixv(FIGHT,Q(FIGHT,pel=(-6.,-26.),chest=(-8.,-56.),head=(-6.,-114.),sq=.90,hr=(10.,-150.),**eyes(.3,1.,.7,-.4)),u),at=(MSX,ST2-40),spoon=False)
    if t<HIT: u=(t-HIT+10)/10.;return Q(AIRP(u),at=(lerp(MSX,MXX-30,u),lerp(ST2-40,MYY-150,u)-90*4*u*(1-u)),spoon=False,hr=(70.,-150.),kr='griff',angr=-pi/2+.2+1.2*u,**eyes(1.,1.1,0.,0.))
    if t<PULL+4: return None                                      # in the coat
    if t<PROUD: 
        z=3.*(1 if t%2 else -1)*(1-sm(PULL+12,PULL+16,t));K=Ch((PULL+4,BALL,1,'hold'),(PULL+13,dict(BALL,lid=(1.,-.2),px=-.7,py=-.5,pr=.7,ang=0.),4,'pop'));q=Q(act(K,t),at=(GX,ST2));q['head']=(q['head'][0]+z,q['head'][1]);return q
    if t<CLING:
        K=Ch((PROUD,BALL,1,'hold'),(PROUD+1,ARMX,7,'pop'),(PROUD+10,dict(ARMX,px=-.8,**{}),5,'soft'),(CREAK,dict(ARMX,**WOW),2,'snap'))
        return Q(act(K,t),at=(GX,ST2))
    if t<CLING+7: u=(t-CLING)/7.;return Q(JUMP,at=(lerp(GX,FX0+150,u),lerp(ST2,CLY,u)-60*4*u*(1-u)),face=-1,yaw=.6)
    if t<DOWN: z=1.6*(1 if t%2 else -1);return Q(at=(FX0+150,CLY),face=-1,yaw=.5,pel=(0.,-50.),chest=(14.,-86.),head=(20.+z,-146.),hl=(60.,-120.),hr=(66.,-86.),kl='offen',kr='offen',fl=(-10.,-8.,.4),fr=(22.,-4.,.5),**WOW)
    if t<DOWN+10: u=(t-DOWN)/10.;return Q(at=(lerp(FX0+150,GX,u),lerp(CLY,ST2,u)-30*4*u*(1-u)),face=-1 if u<.6 else -1,yaw=.6,pel=(0.,-54.),**WOW)
    if t<OPEN+16:
        K=Ch((DOWN+10,Q(PEEK,yaw=.7,**dict(WOW,px=.5)),1,'hold'),(GO+20,Q(PEEK,yaw=.8,hr=(70.,-90.),kr='offen',**dict(WOW,px=.7)),8,'soft'),(ALONE+4,Q(HUGS,yaw=.6,**dict(WOW,px=.6,pr=.5)),10,'soft'),(ALONE+18,Q(HUGS,yaw=-.7,**dict(WOW,px=-.7,pr=.5)),4,'pop'),(ALONE+28,Q(HUGS,yaw=.7,**dict(WOW,px=.7,pr=.5)),4,'pop'),(RET-1,Q(HUGS,yaw=.7,pel=(0.,-34.),chest=(0.,-68.),head=(2.,-128.),**dict(WOW,px=.7,pr=.45)),4,'snap'),(SIT+4,Q(PEEK,yaw=.7,**eyes(-.1,-.2,.6,-.2,.8)),10,'soft'))
        q=Q(act(K,t),at=(GX,ST2),face=-1)
        if ALONE+4<=t<SIT: q['head']=(q['head'][0]+1.2*(1 if t%2 else -1),q['head'][1])
        return q
    if t<NIGHT:
        K=Ch((OPEN+16,Q(PEEK,yaw=.7,**eyes(-.6,-.3,.6,-.3,.9)),1,'hold'),(FACE,Q(PEEK,yaw=.55,nod=-.1,head=(4.,-150.),**eyes(-1.,-.4,.5,-.4,1.15,1.10)),8,'soft'),(FACE+24,Q(PEEK,yaw=.3,nod=-.05,head=(2.,-150.),cross=.75,**eyes(-.8,-.4,0.,-.1,.95,1.08)),4,'pop'),(FACE+44,Q(PEEK,yaw=.2,nod=0.,head=(0.,-151.),happy=1,lid=(1.,1.),ang=-.2),6,'soft'),(ALL+2,Q(PEEK,yaw=.2,nod=-.35,head=(0.,-156.),pel=(0.,-56.),chest=(0.,-94.),hl=(-76.,-116.),hr=(76.,-116.),kl='offen',kr='offen',tuft=.3,**eyes(-1.,-.4,-.3,-.6,1.1,1.08)),10,'pop'),(ALL+22,Q(PEEK,yaw=-.4,nod=-.35,head=(0.,-156.),pel=(0.,-56.),chest=(0.,-94.),hl=(-78.,-110.),hr=(78.,-124.),kl='offen',kr='offen',tuft=.3,**eyes(-1.,-.4,.5,-.6,1.1,1.08)),12,'soft'),(ALL+42,Q(PEEK,yaw=.8,nod=-.1,head=(12.,-150.),hr=(84.,-120.),kr='offen',**eyes(-.6,-.4,.7,-.3,1.,1.05)),10,'soft'))
        return Q(act(K,t),at=(GX if t<ALL else GX+60,ST2),face=-1)
    return None
MS=Steps([(UP+24,0,1914,ST2-40),(UP+24,1,1946,ST2-40),(UP+33,0,1966,ST2-40),(UP+41,1,2000,ST2-40)],air=8,lift=34);MSX=1983.;GX=1150.;CLY=905.
FIGHT=Q(PEEK,spoon=False,lfront=True,hr=(64.,-104.),kr='griff',angr=-pi/2+.35,hl=(48.,-92.),kl='griff',yaw=.8,**eyes(.25,.9,.75,-.2))
BALL=Q(pel=(0.,-20.),chest=(4.,-44.),head=(8.,-96.),yaw=-.3,nod=.5,sq=.94,fl=(-20.,0.,0.),fr=(26.,0.,0.),hl=(-52.,-132.),hr=(60.,-132.),kl='sanft',kr='sanft',lfront=True,lid=(1.,1.),ang=.9,tuft=-.5,spoon=False)
ARMX=Q(PEEK,spoon=False,pel=(0.,-56.),chest=(-4.,-95.),head=(-10.,-160.),nod=-.25,tilt=-.08,yaw=-.75,hl=(30.,-84.),hr=(-32.,-76.),bl=1,br=-1,lfront=True,kl='faust',kr='faust',sweat=.4,**eyes(1.,.2,-.3,0.))
HUGS=Q(PEEK,spoon=False,pel=(0.,-40.),chest=(0.,-74.),head=(2.,-136.),hl=(24.,-70.),hr=(-26.,-64.),bl=-1,br=1,lfront=True,kl='sanft',kr='sanft')
def abed(c,t,lw,only=None):
    """he lies. Body to the right, head on the pillow"""
    if not (84<=t<UP or t>=NIGHT): return
    if t<UP: q=dict(bedface(t));dy=0.;tr=1.5*(1 if t%2 else -1) if t>=EYES and not POV<=t<POV+1 and t<BACK+14 else 0.;h=lerp(66,60,sm(84,92,t));up=sm(BACK+4,BACK+10,t)*(1-sm(BACK+14,BACK+18,t))
    else:
        K=Ch((NIGHT,eyes(.2,-.4,-.85,-.1,.95),1,'hold'),(NIGHT+16,dict(eyes(1.,-.3,-.6,0.),happy=1),8,'soft'),(POPEYE,dict(eyes(1.,-.1,-.8,-.1,.8,1.,-.4)),3,'pop'),(REOP+8,dict(eyes(1.,-.3,-.6,0.),happy=1),9,'soft'));q=dict(K(t));tr=0.;h=62+3*sin(2*pi*t/60.);up=0.
    if t>=NIGHT+16 and q['lid'][1]<.97: q.pop('happy',None)
    c.save();c.translate(1690,936+tr*.4);c.rotate(-90);ninja(c,Q(q,at=(0.,0.),yaw=-.35,nod=-.05,tilt=pi/2-.18,head=(0.,-172.),chest=(0.,-104.),spoon=False,tuft=-.1,fl=(-14.,-14.,0.),fr=(14.,-14.,0.),hl=(-22.,-60.),hr=(22.,-60.),only=only),lw,LT if not only else None,t);c.restore()
    if not only: blanket(c,BX_,BY,h,lw,-62.-46*up+tr)
    else: return
# ------------------------------------------------------------------ she
def her(t):
    b=.5-.5*cos(2*pi*t/48.);q=dict(at=(FX0,FY0),yaw=.35,lid=(1.,1.),sq=1+.014*sin(2*pi*t/48.),throat=.20+.10*b,corner=.3)
    if t<OUTT+20:
        for a in(120,154):
            if a<=t<a+30: i=sm(a,a+14,t)*(1-sm(a+15,a+21,t));o=sm(a+15,a+18,t)*(1-sm(a+24,a+30,t));q.update(sq=1+.09*i-.05*o,throat=.2+.75*i,jaw=.16*o,yaw=.35+.25*o,lean=.12*o)
        return q
    if t<E1: 
        if BUMP<=t: u=t-BUMP;q.update(sq=1-.12*math.exp(-u/3.)*cos(u*1.1),lean=-.10*math.exp(-u/4.))
        return q
    if t<GO:
        l=.42 if t>=E1 else 1.;r=.42 if t>=E1+10 else 1.;q.update(lid=(1.,lerp(1.,.42,sm(E1,E1+5,t))),px=.75,py=.35,throat=.12)
        q['lid']=(lerp(1.,.42,sm(E1+10,E1+15,t)),q['lid'][1])
        if t>=PROUD: q.update(px=.75,py=.1)
        if t>=CLING+4: q.update(px=.8,py=-.7,lid=(.25,.25),yaw=.5)
        if 556<=t<566: q['blink']=sin(pi*(t-556)/10.)**.5
        if t>=DOWN+4: q.update(px=lerp(.8,-.8,sm(DOWN+4,DOWN+12,t)),py=0.,yaw=lerp(.5,-.5,sm(DOWN+6,DOWN+14,t)))
        return q
    if t<ALONE:
        # out of the door in two hops
        a=(GO,FX0,FY0);H=[(GO,GO+4,GO+14,FX0,590.,FY0,900.,170.),(GO+14,GO+18,GO+30,590.,330.,900.,770.,120.)]
        for (s_,j,l,x0,x1,y0,y1,h) in H:
            if t<l:
                if t<j: return dict(q,at=(x0,y0),sq=1-.2*sm(s_,j,t),yaw=-.6,px=-.7,lid=(.3,.3),throat=0.)
                u=(t-j)/float(l-j);return dict(q,at=(lerp(x0,x1,u),lerp(y0,y1,u)),lift=h*4*u*(1-u),legs=sin(pi*u)**.6,sq=1+.1*sin(pi*u),yaw=-.6,px=-.7,lid=(.3,.3),throat=0.)
        u=clamp((t-GO-30)/10.);return dict(q,at=(330.,770.),lift=420*u,sq=1.05,legs=.9,yaw=-.6,px=-.7,lid=(.3,.3),throat=0.) if u<1 else None
    if t<RET-10: return None
    full=dict(cheek=0.,throat=.55+.08*sin(t*.9),corner=.2,lid=(.38,.38),yaw=.5,px=.7,py=.1)
    if t<RET: u=(t-RET+10)/10.;return dict(q,at=(330.,770.),lift=420*(1-u)**1.3,legs=.8*(1-u),**full)
    if t<RET+8: return dict(q,at=(330.,770.),**dict(full,sq=1-.24*math.exp(-(t-RET)/3.)))
    if t<SIT: u=(t-RET-8)/float(SIT-RET-8);return dict(q,at=(lerp(330,FX0,u),lerp(770,FY0,u)),lift=190*4*u*(1-u),legs=sin(pi*u)**.6,**full)
    if t<OPEN: return dict(q,at=(FX0,FY0),**dict(full,sq=1-.18*math.exp(-(t-SIT)/3.),px=.75,py=.4,blink=sin(pi*lin(SIT+8,SIT+18,t))**.5 if SIT+8<=t<SIT+18 else 0.))
    j=.90*EASE['pop'](lin(OPEN,OPEN+14,t))
    if t>=NIGHT: j=.62*(1-sm(SHUTM,SHUTM+16,t))+.62*EASE['pop'](lin(REOP,REOP+8,t))
    l=.38 if t<NIGHT else lerp(.6,1.,sm(SHUTM,SHUTM+12,t)) if t<REOP-6 else lerp(1.,.45,sm(REOP-6,REOP,t)) if t<REOP+22 else lerp(.45,1.,sm(REOP+22,REOP+36,t))
    return dict(at=(FX0+(150 if t>=NIGHT else 0.),FY0+(16 if t>=NIGHT else 0.)),yaw=.45,px=.75,py=.4,lid=(l,l),sq=1+.03*j+.012*sin(2*pi*t/60.),jaw=j if j>.03 else 0.,throat=.5*(1-min(1,j*2))*(t<NIGHT)+(.3 if t>=NIGHT and j<.03 else 0.),corner=.3)
# ------------------------------------------------------------------ fireflies
RNG=np.random.RandomState(8);NF=26;_p=RNG.uniform(0,1,(NF,8))
def flies(t):
    """where they are: first in her, then everywhere"""
    if t<OPEN+4: return []
    o=[];mx,my=FX0+60,FY0-150
    for i in range(NF):
        s=OPEN+6+i*2.1;a=_p[i]
        if t<s: continue
        gx=330+a[0]*1750+70*sin(t*.021*(1+a[2])+a[3]*7);gy=230+a[1]*560+46*sin(t*.033*(1+a[4])+a[5]*7);u=EASE['soft'](lin(0,46,t-s));x=lerp(mx,gx,u)+34*sin((t-s)*.12+a[6]*6)*u*(1-u)*4;y=lerp(my,gy,u)-120*u*(1-u)*(a[7]>.4)
        if i==3 and t<ALL+10:                                     # this one likes him
            nx,ny=GX-6,ST2-136;v=sm(FACE+2,FACE+24,t)*(1-sm(ALL-6,ALL+10,t));x,y=lerp(x,nx,v),lerp(y,ny,v)-60*4*v*(1-v)*(t<FACE+24)
        if t>=NIGHT: k=sm(NIGHT-1,NIGHT,t);x=600+a[0]*1500+40*sin(t*.03+a[3]*7);y=300+a[1]*380+26*sin(t*.04+a[5]*7)
        o.append((x,y,i))
    if t>=NIGHT: v=t;o[5]=(1512+22*sin(t*.05),800+10*sin(t*.09),5)
    return o
# ------------------------------------------------------------------ the coat
def imag(t): return sm(POV+16,POV+24,t)*(t<BACK)
def ghost(c,x,y,t,lw):
    """somebody under a coat who can't find the way out"""
    G=Pic(c,lw);w=8*sin(t*1.1);z=2.6*(1 if t%2 else -1)*(t>=BUMP+6);x+=z;h=(150+6*abs(sin(t*.8))*(t<BUMP))*(1+.5*(1-sm(HIT,HIT+9,t))-.45*math.exp(-abs(t-HIT-12)/2.5)*(t>=HIT+10));P=[(-96+w*.4,0,0),(-104,-50),(-78,-116),(-34,-h),(20,-h-4),(66,-126),(96,-60),(104+w*.4,0,0),(60,-8),(20,2),(-30,-8),(-64,2)]
    for sg in(-1,1): a=(sg*66,-104);e=(sg*(128+10*sin(t*.9+sg)),-126-34*sin(t*.9+sg*1.3)*(t<BUMP)+(40 if t>=BUMP else 0));f=(sg*(178+8*sin(t*.9+sg)),-104-54*sin(t*.9+sg*1.3)*(t<BUMP)+(70 if t>=BUMP else 0));G.group([(tube([(x+a[0],y+a[1]),(x+e[0],y+e[1]),(x+f[0],y+f[1])],[34,34,38]),'#5E6AA8' if sg>0 else '#4B5590')],[(ell(x+f[0]+sg*18,y+f[1]+4,18,34,sg*.3),'#E9E2F0')])
    G.group([(blob([(x+a[0],y+a[1])+tuple(a[2:]) for a in P]),'#5E6AA8')],[(blob([(x+40,y-h-20,0),(x+30,y-60),(x+20,y+20,0),(x+130,y+20,0),(x+130,y-h,0)]),'#454E88'),(poly([(x-130,y-26),(x+130,y-26),(x+130,y-10),(x-130,y-10)]),'#E9E2F0')]);G.line([(x-10,y-h+6),(x+4,y-70),(x-4,y-6)],lw,taper=(.6,.4))
    return x+4,y-h+4
def gx_(t): return float(np.interp(t,[HIT,GHOST,GHOST+12,GHOST+24,GHOST+36,BUMP,BUMP+4],[MXX-20,MXX-40,MXX-150,MXX-60,1500,1110,GX]))
def gy_(t): return float(np.interp(t,[HIT,HIT+4,HIT+11,HIT+13,GHOST,GHOST+14,BUMP],[MYY-190,MYY-170,890,900,900,960,ST2]))
def coat(c,t,lw):
    if t<HIT:
        im=imag(t);c.save()
        if im>.01:
            c.translate(MXX,MYY);c.scale(1+.16*im,1+.20*im);c.translate(-MXX,-MYY);G=Pic(c,lw)
            for sg in(-1,1): a=.9*im;im>=.3 and G.group([(tube([(MXX+sg*112,MYY-420),(MXX+sg*(230+30*im),MYY-430-120*im),(MXX+sg*(250+20*im),MYY-560-110*im+10*sin(t*.7+sg))],[44,40,44]),'#5E6AA8')]);im>=.3 and [G.group([(poly([(MXX+sg*(250+20*im)+k*22-11,MYY-590-110*im+10*sin(t*.7+sg)),(MXX+sg*(250+20*im)+k*22+11,MYY-590-110*im+10*sin(t*.7+sg)),(MXX+sg*(250+20*im)+k*28,MYY-660-110*im+10*sin(t*.7+sg))]),'#E9E2F0')]) for k in(-1,0,1)]
        stand(c,MXX,MYY,True,lw,0. if t<HIT-1 else .1,im<.3);c.restore()
    else: stand(c,MXX+14*math.exp(-(t-HIT)/7.)*sin((t-HIT)*.9),MYY,False,lw)
def hat_at(t):
    if t<HIT: return None
    if t<GHOST: u=(t-HIT)/float(GHOST-HIT);return lerp(MXX,MXX-40,u),lerp(MYY-470,900-150,u)-210*4*u*(1-u),-6.28*u+.05
    if t<E2: return 'ghost'
    if t<E2+8: u=EASE['out']((t-E2)/8.);a=(gx_(t),ST2-150);b=(FX0+16,FY0-312);return lerp(a[0],b[0],u),lerp(a[1],b[1],u)-70*4*u*(1-u),-.5*sin(pi*u)
    return 'her' if t<GO+46 or t>=RET-10 else None
def tong(t):
    """hat first, then the coat"""
    m=(FX0+70,FY0-176)
    for a,p in((E2-5,(gx_(E2),ST2-160)),(PULL-6,(GX+10,ST2-120))):
        if a<=t<a+13:
            if t<a+5: u=EASE['out']((t-a)/5.);e=(lerp(m[0],p[0],u),lerp(m[1],p[1],u))
            else: u=EASE['out']((t-a-5)/8.);q=(FX0+16,FY0-326) if a==E2-5 else m;e=(lerp(p[0],q[0],u),lerp(p[1],q[1],u)-(70*4*u*(1-u) if a==E2-5 else 0))
            return [m,(lerp(m[0],e[0],.33),lerp(m[1],e[1],.33)-12),(lerp(m[0],e[0],.7),lerp(m[1],e[1],.7)-10),e]
    return None
# ------------------------------------------------------------------ light
def smask(shape): return np.zeros((H//2,W//2),np.uint8)
def lightmap(t,cam):
    """how bright every place is: flat steps with hard edges, as somebody would cut them out of paper. BGR, float"""
    k,cx,cy=cam[:3];P=lambda x,y:((x-cx)*k+960,(y-cy)*k+540);S_=lambda q:(int(q[0]*4),int(q[1]*4));nv=np.array([NAVY[2],NAVY[1],NAVY[0]],np.float32);M=np.empty((H//2,W//2,3),np.float32);M[:]=nv
    def add_(m,c_): nonlocal M;a=(m.astype(np.float32)/255.)[...,None];M=M*(1-a)+np.maximum(M,np.array(c_[::-1],np.float32))*a
    def ell_(x,y,rx,ry,c_): m=smask(0);p=P(x,y);cv2.ellipse(m,S_(p),(int(rx*k*4),int(ry*k*4)),0,0,360,255,-1,cv2.LINE_AA,3);add_(m,c_)
    def pol(L,c_): m=smask(0);cv2.fillPoly(m,[np.int32([S_(P(*q)) for q in L])],255,cv2.LINE_AA,3);add_(m,c_)
    if t>=OUTT:
        pol([(1690,770),(2010,770),(1800,1200),(1330,1200)],(.40,.43,.78));o=dooropen(t)
        if o>.02: pol([(DOOR[0],770),(lerp(DOOR[0],DOOR[1],o),770),(lerp(DOOR[0],DOOR[1]+420,o),1200),(DOOR[0]+130,1200)],(.42,.45,.80))
    on=lampon(t)
    if on>.01:
        f=1+.02*sin(t*1.7)-.10*abs(flame(t))
        for r,c_ in((1500*f,(.62,.52,.62)),(1000*f,(.86,.76,.74)),(620*f,(1.,.95,.86)),(300*f,(1.10,1.04,.90))): ell_(LX,LY-90,r,r*.86,[lerp(n,v,on) for n,v in zip(NAVY,c_)])
    h=her(t)
    if h and t>=RET-10:
        g=h.get('jaw',0.)/.9;x,y=h['at'][0]+60,h['at'][1]-150-h.get('lift',0.)
        if g>.02:
            for r,c_ in((1500,(.60,.51,.58)),(960,(.87,.76,.74)),(560,(1.02,.95,.87)),(260,(1.16,1.10,.94))): ell_(x,y,r*(.25+.75*g**.5)*(1+.015*sin(t*.7)),r*.84*(.25+.75*g**.5),[lerp(n,v,min(1,g*2.2)) for n,v in zip(NAVY,c_)])
        elif t<OPEN: ell_(x-10,y-26,170,34,(.62,.56,.42))
    for x,y,i in flies(t): r=58+8*sin(t*.35+i*1.7);ell_(x,y,r*1.7,r*1.7,(.66,.60,.50));ell_(x,y,r*.8,r*.8,(1.05,1.0,.80))
    return cv2.resize(M,(W,H),interpolation=cv2.INTER_LINEAR)
def lampon(t): return 1. if t<OUTT-1 else 1-sm(OUTT-1,OUTT+1,t)
def flame(t):
    for a in(120,154):
        if a+15<=t<a+27: return 1.25*sin(pi*(t-a-15)/12.)
    return .10*sin(t*.45)
def dooropen(t): return EASE['pop'](lin(GO+8,GO+18,t)) if t<NIGHT else 0.
# ------------------------------------------------------------------ camera
def cam(t):
    if t<112: return (.90+.03*sm(0,110,t),1330.-20*sm(60,110,t),600.+10*sm(0,110,t))
    if t<EYES: return (1.35+.08*sm(112,170,t),1190.,800.)
    if t<POV: return (2.3+.35*sm(EYES+10,POV,t),1530.,905.)
    if t<BACK: return (1.05+.16*sm(POV+14,BACK,t),2060.,560.)
    if t<UP: return (2.5,1540.,900.)
    if t<GHOST+4: return (1.18+.06*sm(UP,HIT,t),1940.,700.)
    if t<BUMP: x=gx_(t-2);return (1.2,clamp(x,1150.,1950.),760.)
    if t<GO: return (1.42+.10*sm(BUMP,E2,t),985.,820.)
    if t<ALONE: u=sm(GO,GO+20,t);return (lerp(1.42,1.0,u),lerp(985,960,u),lerp(820,650,u))
    if t<RET-12: return (1.7+.5*sm(ALONE,RET-12,t),GX+0.,960.)
    if t<OPEN: u=sm(RET+8,SIT+4,t);return (lerp(1.1,1.42,u),lerp(620,960,u),lerp(640,800,u))
    if t<FACE: return (1.42-.10*sm(OPEN,FACE,t),970.,795.)
    if t<ALL: return (2.7+.1*sm(FACE,ALL,t),GX-6.,ST2-140.)
    if t<NIGHT: return (1.05-.13*sm(ALL,NIGHT,t),1140.+40*sm(ALL,NIGHT,t),610.)
    if t<END: return (1.40-.16*sm(REOP+20,END,t),1230.,800.-20*sm(REOP+20,END,t))
# ------------------------------------------------------------------ a picture
ROPES={}
def scarf_run(n):
    r1,r2=Rope(7,11.5,1.1,.86),Rope(6,11.,1.2,.84);last=None
    for t in range(n):
        q=him(t)
        if not q: continue
        f=q['face'];x,y=q['at'];n_=(x+f*(q['chest'][0]-14),y+q['chest'][1]-12)
        if last and hypot(n_[0]-last[0],n_[1]-last[1])>170: r1.P=r2.P=None
        last=n_;fl=y+4;d=(-f*.75,.35);ROPES[t]=(r1.step(n_,t,d,fl),r2.step(n_,t,(-f*.5,.7),fl))
def draw_him(c,t,lw,only=None):
    q=him(t)
    if not q: return
    if only: ninja(c,dict(q,only=only),lw);return
    G=Pic(c,lw)
    if t in ROPES and t>=0: [G.group([(tube(P,[8,9.5,11,12]),cl)]) for P,cl in((ROPES[t][1],RDD),(ROPES[t][0],RD))]
    r=ninja(c,q,lw,LT,t)
    if UP<=t<HIT: spoon(c,r['hand'],-pi/2+.35*q['face'] if t<HIT-10 else -pi/2+.2+1.2*(t-HIT+10)/10.,lw)
def spoon(c,w,a,lw):
    G=Pic(c,lw);o=polar(w,a,8);G.group([(tube([polar(o,a+pi,30),polar(o,a,58)],[4.2,4.2],False),'#C98B4E'),(ell(*polar(o,a,72),19,14,a),'#C98B4E')],[(ell(*polar(o,a,74),12,8,a),'#9A6233')]);k=((1.,1.,1.),.02,(-.35,.9));G.group([(p,SK) for p in handp(polar(w,a+pi/2,0),a+pi/2*.0+1.2,k,.62)],lw=lw*.8)
def draw(c,f,ink=None): pass
BGH=None
def layer(f,M3): S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.setMatrix(M3);f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over_(o,a): A=cv2.merge([a[...,3]]*3);return cv2.add(cv2.multiply(o,255-A,scale=1/255.),a[...,:3])
def shad(o,a,g,k,dx=.30,sq=-.24,cl='#5A2C40',sa=.42):
    al=a[...,3];T=np.float32([[1,dx,-dx*g],[0,sq,g*(1-sq)]]);z=cv2.warpAffine(al,T,(W,H));r=int(9*k)|1;z=cv2.blur(z,(2*r+1,r));z=cv2.threshold(z,96,255,cv2.THRESH_BINARY)[1];z=cv2.GaussianBlur(z,(0,0),1.3);z=cv2.multiply(z,sa);C=[int(cl.lstrip('#')[i:i+2],16) for i in(4,2,0)];Z=cv2.merge([z]*3);return cv2.add(cv2.multiply(o,255-Z,scale=1/255.),cv2.multiply(np.full_like(o,C),Z,scale=1/255.))
def frame(t):
    global BGH
    if BGH is None: BGH=cv2.imread(T_+'hut_bg.png')
    k,cx,cy=cam(t);sk=(0,0)
    for b,a in((HIT,12),(BUMP,7),(GO+14,6),(GO+30,6),(RET,11),(SIT,12)):
        if b<=t<b+9: e=a*math.exp(-(t-b)/3.);sk=(e*(.4 if (t-b)%4<2 else -.4),e*(1 if (t-b)%2==0 else -1))
    lw=min(6.5,4.6+1.5/k) if k>1 else 5.6;M=np.float32([[k/HB,0,960-cx*k+sk[0]],[0,k/HB,540-cy*k+sk[1]]]);o=cv2.warpAffine(BGH,M,(W,H),flags=cv2.INTER_AREA if k/HB<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m3=skia.Matrix();m3.setAll(k,0,960-cx*k+sk[0],0,k,540-cy*k+sk[1],0,0,1);gy=lambda y:(y-cy)*k+540+sk[1]
    h=her(t);lt=lampon(t);dark=lt<.5;ho=hat_at(t)
    def back(c): door(c,max(0.,dooropen(t)),lw*.8);coat(c,t,lw)
    o=over_(o,layer(back,m3))
    a=layer(lambda c:cushion(c,CXU+(150 if t>=NIGHT else 0),CYU+(16 if t>=NIGHT else 0),lw),m3);o=shad(o,a,gy(CYU+8),k);o=over_(o,a)
    def frog_(c):
        frog(c,h,lw*1.05,LT,t,glowmouth if t>=OPEN else None)
        if ho=='her': x,y=h['at'];hat(c,x+16+h.get('yaw',0)*12,y-(306*h['sq']+h.get('lift',0.)),lw,.04*sin(t*.2))
        if t<OUTT-14 or (OUTT+10<=t<E1 and t>=OUTT+20): bubble(c,h['at'][0]+26,h['at'][1]-232*h['sq'],.5-.5*cos(2*pi*t/48.),lw)
    if h and t<ALL+2000: a=layer(frog_,m3);o=shad(o,a,gy(h['at'][1]+6),k) if not (GO+30<=t<RET) else o;o=over_(o,a)
    def lamp_(c):
        lamp(c,LX,LY,lt,flame(t),lw)
        if OUTT<=t<OUTT+30: u=(t-OUTT)/30.;G=Pic(c,3.);G.line([(LX,LY-170),(LX+14*sin(t*.3),LY-200-60*u),(LX-10*sin(t*.3),LY-240-110*u)],10*(1-u)+2,'#D9D2EC',(.4,.2),.7*(1-u))
    if not(t>=NIGHT): a=layer(lamp_,m3);o=shad(o,a,gy(LY),k);o=over_(o,a)
    a=layer(lambda c:bed(c,BX_,BY,lw=lw),m3);o=shad(o,a,gy(BY),k);o=over_(o,a)
    a=layer(lambda c:abed(c,t,lw) if (84<=t<UP or t>=NIGHT) else blanket(c,BX_+(30 if t>=UP else 0),BY,6.,lw,-62.+(90 if t>=UP else 0)),m3);o=over_(o,a)
    q=him(t)
    if q: a=layer(lambda c:draw_him(c,t,lw),m3);o=shad(o,a,gy(q['at'][1] if q['at'][1]>1000 else ST2),k) if not(CLING<=t<DOWN+6 or HIT-10<=t<HIT or 68<=t<84) else o;o=over_(o,a)
    if HIT<=t<PULL+4:
        def gh(c):
            x,y=gx_(t),gy_(t);p=ghost(c,x,y,t,lw)
            if ho=='ghost': hat(c,p[0],p[1]+6,lw,.10*sin(t*.8))
        if t<PULL-1: a=layer(gh,m3);o=shad(o,a,gy(gy_(t) if t>=GHOST else 905.),k);o=over_(o,a)
        else:
            def fl_(c): e=tong(t);p=e[-1] if e else (FX0+70,FY0-170);u=clamp((t-PULL+1)/6.);Pic(c,lw).group([(blob([(p[0]-10,p[1]-20),(p[0]+70*(1-u*.6),p[1]-60*(1-u)),(p[0]+180*(1-u*.7),p[1]-20),(p[0]+150*(1-u*.7),p[1]+70*(1-u*.6)),(p[0]+30,p[1]+46)]),'#5E6AA8')],[(blob([(p[0],p[1]+20),(p[0]+90*(1-u*.5),p[1]+14),(p[0]+200,p[1]+90),(p[0],p[1]+90)]),'#454E88')])
            o=over_(o,layer(fl_,m3))
    if isinstance(ho,tuple): o=over_(o,layer(lambda c:hat(c,ho[0],ho[1],lw,ho[2]),m3))
    T=tong(t)
    if T: o=over_(o,layer(lambda c:Pic(c,lw).group([(tube(T,[15,13,12,14,22]),'#E9687C')],[(tube([(p[0],p[1]+9) for p in T],[6,5,5,6,8]),'#C24A62')]),m3))
    if t<OUTT+2 and lt>.99: L=lightmap(t,(k,cx-sk[0]/k,cy-sk[1]/k)) if t>=0 else None
    else: L=lightmap(t,(k,cx-sk[0]/k,cy-sk[1]/k))
    o=np.clip(o.astype(np.float32)*L,0,255).astype(np.uint8)
    # what shines by itself: eyes, flies
    def shine(c):
        G=Pic(c,3.)
        if dark:
            g=h and h.get('jaw',0.)>.25
            if not g or t<OPEN: abed(c,t,lw,DK);draw_him(c,t,lw,DK) if t<OPEN+4 else None
            if BUMP+10<=t<PULL-1 or GHOST<=t<BUMP: x,y=gx_(t),gy_(t);x+=2.6*(1 if t%2 else -1)*(t>=BUMP+6);[G.fill(ell(x-14+k_*24,y-92,8,10 if (t//9)%5 else 1.5),'#FFFFFF') or G.fill(ell(x-14+k_*24-2,y-92,3,3.6 if (t//9)%5 else 0.),INK) for k_ in(0,1)]
            im=imag(t)
            if im>.05:
                for sg in(-1,1): X,Y=MXX+sg*52*1.1,MYY-410*1.18;G.fill(blob([(X-sg*34,Y-20*im,0),(X+sg*30,Y-34*im,0),(X+sg*20,Y+12*im),(X-sg*14,Y+14*im)]),'#CFE0FF');G.fill(ell(X-sg*2,Y-6,5,8*im),INK)
                z=[(MXX-84+i*24,MYY-340*1.18+(16 if i%2 else -14)*im+6*abs(i-3.5),0) for i in range(8)];G.line(z,9*im,'#CFE0FF',(.6,.6),sm=False)
        if h and OPEN-22<=t<OPEN and t>=RET-10: pass
        for x,y,i in flies(t): fly(c,x,y,1.15,t,i)
    if dark and h and not h.get('jaw',0.)>.25 and min(h['lid'])<.95:       # her eyes, but not through somebody who hangs in front of them
        e=layer(lambda c:frog(c,dict(h,only='#1A2B30',throat=0.,jaw=0.,tongue=None),lw*1.05),m3)
        def front(c):
            q and draw_him(c,t,lw)
            if ho=='her': x,y=h['at'];hat(c,x+16+h.get('yaw',0)*12,y-(306*h['sq']+h.get('lift',0.)),lw,.04*sin(t*.2))
            if ho=='ghost' or T: (T and Pic(c,lw).group([(tube(T,[15,13,12,14,22]),'#E9687C')]))
        z=layer(front,m3)[...,3];e=cv2.multiply(e,cv2.merge([255-z]*4),scale=1/255.);o=over_(o,e)
    if dark: o=over_(o,layer(shine,m3))
    if t>=END-22: r=max(0.,1350*(1-sm(END-22,END-3,t))**1.4);Mk=np.zeros((H,W),np.uint8);X,Y=(1470-cx)*k+960,(880-cy)*k+540;cv2.circle(Mk,(int(X*8),int(Y*8)),int(r*8),255,-1,cv2.LINE_AA,3);o=cv2.multiply(o,cv2.merge([Mk]*3),scale=1/255.)
    return o
def glowmouth(c,X):
    """a mouth full of summer"""
    t=NOW2[0];G=Pic(c,3.,(0,0));x,y=X(14,-120);G.fill(ell(x,y,150,120),'#F2B441');G.fill(ell(x,y+6,112,86),'#FFE36B');G.fill(ell(x,y+10,66,50),'#FFF9D8')
    for i in range(7): a=t*.10*(1+.2*i)+i;fly(c,x+(40+9*i)*cos(a),y+(26+6*i)*sin(a*1.3),1.1,t,i)
NOW2=[0]
_f0=frame
def frame(t): NOW2[0]=t;return _f0(t)
if __name__=='__main__':
    scarf_run(END)
    if sys.argv[1]=='render': write(T_+f'sh2_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])));LT.say()
    elif sys.argv[1]=='lint':
        for t in range(int(sys.argv[2]),min(END,int(sys.argv[3]))): S=skia.Surface(64,64);h=her(t);h and frog(S.getCanvas(),h,5.,LT,t);draw_him(S.getCanvas(),t,5.);abed(S.getCanvas(),t,5.)
        LT.say()
    elif sys.argv[1]=='end': print(END)
    else: sheet('/tmp/shh2.jpg',frame,[int(x) for x in sys.argv[1:]])
