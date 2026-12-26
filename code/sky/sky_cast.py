"""sky_cast.py: Skycut. Children on roofs, and what they fold.
People: straights against curves, a heavy line, hard shadows, the sun comes from the left. Beasts: folded paper, every plane one colour, creases stay visible, the dark planes are printed in dots.
(0,0) is the ground between the feet, up is minus. python3 sky_cast.py -> /tmp/sky.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon']
import toon
from toon import *
toon.HA.update(pinz=((.72,.10,.0),.22,(-.42,1.05)),kelle=((.30,.34,.40),.05,(-1.25,.1)),eins=((0.,1.,1.),.02,(-.5,.9)),platt=((.0,.0,.0),.10,(-1.0,.0)))
INKS='#17131F'
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def edge(c,p,w,cl=INKS,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
def line_(c,P,w,cl=INKS,a=1.): c.drawPath(poly(P,False),skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def lerpp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def ME(w=16.,o=0.,c=0.,x=0.,tee=0.): return dict(w=float(w),o=float(o),c=float(c),x=float(x),tee=float(tee))
def eyes(l=.0,px=0.,py=0.,pr=1.,a=0.,e=1.,r=None): return dict(lid=(l,l if r is None else r),px=px,py=py,pr=pr,ang=a,eye=e)
class Gp(Pic):
    def __init__(s,c,lw=5.): super().__init__(c,lw,(1.3,1.9),INKS)
def lit(p,dx=6,dy=3,cl='#FFFFFF',a=.35):
    """the strip the sun catches"""
    return (skia.Op(p,move(p,dx,dy),skia.PathOp.kDifference_PathOp),cl,a)
# ------------------------------------------------------------------ people
SP=dict(
 oru=dict(sk='#D9935A',skd='#A9623F',hair='#1F2140',hl='#4C5C9C',iris='#7A3E12',hip=-95.,ch=-160.,hd=-248.,hw=16.,sw=31.,a=(42.,39.),l=(42.,40.),lr=(12.5,11.,9.),ar=(10.5,9.5,8.5),hs=.80,hk=1.),
 tej=dict(sk='#B0703F',skd='#7F4A2F',hair='#171420',hl='#46406A',iris='#3C5A3A',hip=-153.,ch=-240.,hd=-340.,hw=14.,sw=34.,a=(56.,52.),l=(70.,68.),lr=(13.,11.,9.),ar=(10.5,9.5,8.),hs=.84,hk=.92),
 duda=dict(sk='#C47A4A',skd='#94503A',hair='#8C2F39',hl='#D65A50',iris='#2F6E6A',hip=-108.,ch=-176.,hd=-266.,hw=18.,sw=31.,a=(46.,43.),l=(50.,48.),lr=(12.,11.,9.),ar=(10.5,9.5,8.5),hs=.82,hk=.96),
 papa=dict(sk='#CC8650',skd='#9A5A3A',hair='#1F2140',hl='#4C5C9C',iris='#7A3E12',hip=-170.,ch=-318.,hd=-430.,hw=30.,sw=86.,a=(92.,86.),l=(80.,76.),lr=(27.,24.,19.),ar=(25.,27.,20.),hs=1.35,hk=1.1),
 barb=dict(sk='#D99E70',skd='#A66A4C',hair='#2A2030',hl='#5A4A6E',iris='#4A2A20',hip=-178.,ch=-306.,hd=-420.,hw=19.,sw=46.,a=(78.,72.),l=(86.,80.),lr=(15.,13.,11.),ar=(14.,13.,11.),hs=1.02,hk=1.),
 goro=dict(sk='#E0A06C',skd='#B0704C',hair='#4A2A20',hl='#7A4A36',iris='#4A2A20',hip=-150.,ch=-330.,hd=-456.,hw=52.,sw=122.,a=(104.,96.),l=(70.,66.),lr=(36.,31.,24.),ar=(34.,35.,25.),hs=1.6,hk=1.15))
K0=dict(at=(0.,0.),face=1,yaw=0.,nod=0.,tilt=0.,pel=None,chest=None,head=None,sq=1.,lid=(0.,0.),px=0.,py=0.,pr=1.,eye=1.,brow=0.,ang=0.,m=ME(),happy=0.,cheek=.0,hl=None,hr=None,kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,lb=False,rb=False,fl=None,fr=None,wind=0.,arms=None,sweat=0.,kn=None,s=1.,peg=1.,back=False,mp=0.)
def rest(w): s=SP[w];return dict(pel=(0.,s['hip']),chest=(0.,s['ch']),head=(0.,s['hd']),fl=(-s['hw']*.95,0.,0.),fr=(s['hw']*.95,0.,0.),hl=(-s['sw']-14,s['ch']+sum(s['a'])*.86),hr=(s['sw']+14,s['ch']+sum(s['a'])*.86))
def peg_(G,x,y,a=0.,s=1.,cl='#EBC98A'):
    """a clothes peg"""
    m=lambda p:move(p,x,y,a,s);G.group([(m(poly([(-6,-22),(-1,-22),(0,18),(-7,20)])),cl),(m(poly([(1,-22),(6,-22),(8,20),(1,18)])),cl)],[(m(poly([(1,-22),(6,-22),(8,20),(1,18)])),'#B98A4E'),(m(rrect(-8,-7,16,6,2)),'#8A93A8')],lw=3.4*min(1.,s+.1))
def person(c,who,q,lw=5.2,lint=None,t=0,held=None,hand=None):
    s=SP[who];R0=rest(who);q={**K0,**q}
    for k in R0:
        if q[k] is None: q[k]=R0[k]
    G=Gp(c,lw);x0,y0=q['at'];c.save();c.translate(x0,y0);c.scale(q['face']*q['s'],q['s']);px,py=q['pel'];cx,cy=q['chest'];hx,hy=q['head'];ax=atan2(cy-py,cx-px)+pi/2
    def C(x,y,z=None): p=add((cx,cy),rot((x,y),ax));return p if z is None else p+(0,)
    def V(x,y,z=None): p=add((px,py),rot((x,y),ax*.5));return p if z is None else p+(0,)
    B=blob;out={};wd=q['wind'];sk,skd=s['sk'],s['skd'];big=who in('papa','goro')
    PANT=dict(oru=('#2F6F7E','#1F4C62'),tej=('#3D3560','#2A2446'),duda=('#C47A4A','#94503A'),papa=('#46507E','#323A62'),barb=('#3A3560','#262246'),goro=('#7A8CA8','#5A6A8C'))[who]
    SHOE=dict(oru=('#C8553D','#96382E'),tej=('#5A2E2A','#3C1C20'),duda=('#F2C14E','#C48E2E'),papa=('#5A3A2E','#3C2622'),barb=('#1F1B30','#141024'),goro=('#8A5A3C','#643E2E'))[who]
    def leg(sg,F_):
        P=V(sg*s['hw']*.62,4);an=add((F_[0],F_[1]),rot((-2,-14*(1.5 if big else 1)),F_[2]));k,e,g=ik(P,an,*s['l'],(-sg if q['kn'] is None else q['kn']),1.5);lint and lint.bone(t,who+' leg',g,1.38);r=s['lr'];f=1.55 if big else 1.;MV=lambda L:move(B(L),F_[0],F_[1],F_[2],f)
        if who in('oru','duda'):
            G.group([(tube([P,k,e],r),sk),(MV([(-12,-15,0),(-14,-6),(-11,0,0),(24,0,0),(28,-5),(18,-12),(6,-17,0)]),sk)],[(tube([add(P,(6,0)),add(k,(6,0)),add(e,(6,0))],[6,5,5]),skd)])
            G.group([(MV([(-14,-5,0),(-14,2,0),(30,2,0),(30,-4,0)]),SHOE[0])],lw=lw*.7);G.line([rotm(x,y,F_) for x,y in((2,-3),(9,-13),(16,-4))],5.5,SHOE[0],(1,1))
            if who=='oru': G.group([(tube([P,k,lerpp(k,e,.30)],[r[0]+3,r[1]+4,r[1]+4.5]),PANT[0])],[(tube([add(P,(8,0)),add(k,(8,0)),add(lerpp(k,e,.3),(8,0))],[8,8,8]),PANT[1]),(tube([add(lerpp(k,e,.16),(-20,0)),add(lerpp(k,e,.16),(20,0))],[1.8,1.8],False),INKS)])
        else:
            G.group([(MV([(-15,-20,0),(-17,-7),(-14,0,0),(32,0,0),(39,-7),(27,-17),(10,-22,0)]),SHOE[0])],[(MV([(-20,-4,0),(42,-4,0),(42,6,0),(-20,6,0)]),SHOE[1])])
            G.group([(tube([P,k,e],[r[0]+3,r[1]+3,r[2]+5]),PANT[0])],[(tube([add(P,(r[0]*.6,0)),add(k,(r[1]*.6,0)),add(e,(r[1]*.6,0))],[r[0]*.7,r[1]*.7,r[2]*.8]),PANT[1])])
    md=q['arms'];md!='only' and not q.get('cape') and (leg(-1,q['fl']),leg(1,q['fr']));S={-1:C(-s['sw']*.84,-14*(2. if big else 1)),1:C(s['sw']*.84,-14*(2. if big else 1))}
    SL=dict(oru=('#F6BB35','#D28A24'),tej=('#F6F1E6','#B4BCD8'),duda=('#3FB08F','#287C74'),papa=('#F4EEDF','#BFC1D6'),barb=('#F6F1E6','#B4BCD8'),goro=('#FBF6EA','#C6C6DA'))[who];LS=dict(oru=.62,tej=.97,duda=.5,papa=0.,barb=.97,goro=0.)[who]
    def arm(sg):
        h,kind,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);P=S[sg];e,w,g=ik(P,h,*s['a'],bd);lint and lint.bone(t,who+' arm',g,1.13);aa=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[sg]=(w,aa);r=s['ar'];d=atan2(w[1]-e[1],w[0]-e[0]);rt=[] if (q['lb'] if sg<0 else q['rb']) else [(P[0]-sg*4,P[1]-2,r[0]+5)];z=r[1]*.62
        G.group([(p,sk) for p in handp(w,aa,kind,s['hs'],-1 if sg>0 else 1)]+[(tube([P,e,w],r),sk)],[(tube([add(e,rot((0,z),d)),add(w,rot((0,z),d))],[r[1]*.55,r[2]*.5]),skd),(tube([add(P,(0,z)),add(e,(0,z))],[r[0]*.5,r[1]*.5]),skd)],root=rt)
        if LS: X=[P,lerpp(P,e,.62)] if LS<.9 else [P,e,lerpp(e,w,.88)];G.group([(tube(X,[r[0]+4.5,r[0]+6.] if LS<.9 else [r[0]+4,r[1]+4.5,r[2]+4],False if LS<.9 else True),SL[0])],[(tube([add(p,(3,z+4)) for p in X],[r[0]*.6]*len(X)),SL[1])],root=rt)
    if md=='only': arm(-1);arm(1);hand and hand(G,*out[-1],*out[1]);c.restore();return out
    if md!='no' and q['lb']: arm(-1)
    if md!='no' and q['rb']: arm(1)
    G.group([(tube([C(0,-14*(2. if big else 1)),(hx,hy+30*s['hk'])],[11.5*(2.2 if big else 1),10.5*(2.2 if big else 1)],False),sk)],[(tube([add(C(0,-14*(2. if big else 1)),(6,0)),add((hx,hy+34),(2,0))],[13*(1.8 if big else 1)]*2,False),skd)])
    # ---------------- what they wear
    if who=='oru':
        G.group([(B([V(-25,-8,0),V(-23,18,0),V(0,20),V(23,18,0),V(25,-8,0)]),PANT[0])])
        G.group([(B([V(-23,-2,0),C(-26,18),C(-33,-14),C(-20,-28,0),C(20,-28,0),C(33,-14),C(26,18),V(23,-2,0)]),SL[0])],[(B([C(16,-34,0),C(20,8),V(16,4,0),V(60,8,0),C(60,-34,0)]),SL[1])])
        hm=lambda x,y,z=None:((px+x+wd*(y+92)*.42,y+(py-s['hip'])*.8)+(() if z is None else (0,)))
        G.group([(B([C(-17,-8,0),C(17,-8,0),V(27,-10,0),hm(33,-50,0),hm(4,-44),hm(-30,-50,0),V(-27,-10,0)]),'#E8543A')],[(B([C(9,-12,0),V(14,-6),hm(15,-40,0),hm(60,-40,0),V(60,-10,0),C(40,-12,0)]),'#B2363A')])
        for x,a_ in((-9,-.12),(3,.10),(14,.3)): peg_(G,*V(x,-3),a_+ax,.62)
        G.group([(B([V(-21,2,0),V(21,2,0),V(18,24,0),V(-18,24,0)]),'#F07A52')],[(B([V(6,0,0),V(8,30,0),V(40,30,0),V(40,0,0)]),'#C84A3E')],lw=lw*.7);G.line([C(-17,-8),C(-13,-28)],6,'#B2363A',(1,1));G.line([C(17,-8),C(13,-28)],6,'#B2363A',(1,1))
    elif who=='tej':
        G.group([(B([V(-24,-8,0),V(-22,16,0),V(0,20),V(22,16,0),V(24,-8,0)]),PANT[0])])
        G.group([(B([V(-24,2,0),C(-26,24),C(-35,-14),C(-20,-32,0),C(20,-32,0),C(35,-14),C(26,24),V(24,2,0),V(0,6)]),SL[0])],[(B([C(12,-38,0),C(16,14),V(10,10,0),V(60,10,0),C(60,-38,0)]),SL[1])]);line_(c,[C(3,-28),V(2,2)],2.6,'#8A90B4');[F(c,ell(*lerpp(C(6,-20),V(5,-6),i/3.),2.6,2.6),'#6A6E98') for i in range(4)];G.group([(poly([C(-13,-36),C(2,-26),C(16,-36),C(12,-20),C(2,-24),C(-9,-20)]),'#FFFFFF')],lw=lw*.6)
    elif who=='duda':
        hm=lambda x,y,z=None:((px+x+wd*(y+108)*.4,y+(py-s['hip'])*.8)+(() if z is None else (0,)))
        G.group([(B([V(-20,-14,0),V(20,-14,0),hm(38,-74,0),hm(14,-66),hm(-10,-70),hm(-38,-74,0)]),'#F28FA8')],[(B([V(8,-16,0),hm(14,-64,0),hm(70,-64,0),V(60,-16,0)]),'#C85A84')])
        G.group([(B([V(-20,-6,0),C(-24,14),C(-32,-14),C(-18,-28,0),C(18,-28,0),C(32,-14),C(24,14),V(20,-6,0),V(0,-2)]),SL[0])],[(B([C(14,-34,0),C(18,8),V(12,0,0),V(60,0,0),C(60,-34,0)]),SL[1])]);G.line([V(-19,-8),V(0,-4),V(19,-8)],8,'#F2C14E',(1,1))
        if q.get('cape'):
            k=q['cape'];W_=lambda x,y:(px+x*k,y);G.group([(B([C(-14,-30),C(14,-30),(px+60*k,py-34),W_(92,py+44)+(0,),W_(50,py+62),W_(0,py+52),W_(-50,py+62),W_(-92,py+44)+(0,),(px-60*k,py-34)]),'#F6F1E6')],[(B([C(12,-40,0),(px+22,py-20),W_(30,py+80)+(0,),W_(140,py+80)+(0,),C(80,-40,0)]),'#B4BCD8')]+[(tube([C(x*.2,-28),(px+x*.7*k,py-30),W_(x,py+70)],[1.6,3.4,4.4]),'#7FD0C0') for x in(-66,-34,0,34,66)]);G.group([(tube([C(-15,-26),C(0,-20),C(15,-26)],[7,7,7]),'#FFFFFF')],lw=lw*.7)
    elif who=='barb':
        hm=lambda x,y,z=None:((px+x+wd*(y+178)*.3,y+(py-s['hip'])*.8)+(() if z is None else (0,)))
        G.group([(B([V(-36,-16,0),C(-36,40),C(-46,-14),C(-26,-40,0),C(26,-40,0),C(46,-14),C(36,40),V(36,-16,0),hm(50,-86,0),hm(6,-78),hm(-46,-86,0)]),SL[0])],[(B([C(18,-46,0),C(18,30),V(14,-10),hm(18,-60,0),hm(120,-60,0),C(120,-46,0)]),SL[1])]);line_(c,[C(2,-34),V(2,-10),hm(4,-82)],3.,'#8A90B4');[F(c,ell(*lerpp(C(10,-20),V(10,-6),i/3.),3.4,3.4),'#6A6E98') for i in range(4)];G.group([(poly([C(-18,-46),C(2,-30),C(20,-46),C(16,-22),C(2,-28),C(-12,-22)]),'#5FB4C8')],lw=lw*.65)
        G.group([(poly([C(18,2),C(40,2),C(38,30),C(20,30)]),SL[0])],[(poly([C(18,2),C(40,2),C(40,8),C(18,8)]),SL[1])],lw=lw*.6);G.group([(poly([C(23,-18),C(28,-19),C(30,4),C(24,4)]),'#E8543A')],lw=lw*.55)
    elif who=='papa':
        G.group([(B([V(-58,-20,0),V(-52,30,0),V(0,34),V(52,30,0),V(58,-20,0)]),PANT[0])],[(B([V(18,-30,0),V(20,40,0),V(90,40,0),V(90,-30,0)]),PANT[1])])
        G.group([(B([V(-56,-14,0),C(-70,50),C(-88,-18),C(-52,-56,0),C(52,-56,0),C(88,-18),C(70,50),V(56,-14,0),V(0,-6)]),sk)],[(B([C(40,-70,0),C(48,20),V(34,0,0),V(120,0,0),C(120,-70,0)]),skd)])
        G.group([(B([V(-56,-10,0),C(-69,50),C(-62,10),C(-40,-56,0),C(-24,-56,0),C(-14,-22),C(14,-22),C(24,-56,0),C(40,-56,0),C(62,10),C(69,50),V(56,-10,0),V(0,-2)]),SL[0])],[(B([C(32,-60,0),C(42,20),V(30,0,0),V(120,0,0),C(120,-60,0)]),SL[1])])
        G.group([(B([V(-60,-46,0),V(60,-46,0),V(66,60,0),V(0,72),V(-66,60,0)]),'#3F7FB0')],[(B([V(20,-50,0),V(26,80,0),V(100,80,0),V(100,-50,0)]),'#2A5A8C'),(tube([V(-70,-38),V(70,-38)],[4,4]),'#F4EEDF')])
    else:
        G.group([(B([V(-100,-30),V(-92,40,0),V(0,52),V(92,40,0),V(100,-30)]),PANT[0])],[(B([V(30,-40,0),V(36,60,0),V(140,60,0),V(140,-40,0)]),PANT[1])])
        G.group([(B([V(-112,-20),C(-128,70),C(-126,-10),C(-64,-66,0),C(64,-66,0),C(126,-10),C(128,70),V(112,-20),V(0,28)]),sk)],[(B([C(60,-80,0),C(84,40),V(50,40,0),V(180,40,0),C(180,-80,0)]),skd)])
        G.group([(B([V(-110,-26),C(-127,70),C(-100,10),C(-54,-66,0),C(-34,-66,0),C(-18,-26),C(18,-26),C(34,-66,0),C(54,-66,0),C(100,10),C(127,70),V(110,-26),V(0,10)]),SL[0])],[(B([C(46,-80,0),C(74,40),V(44,30,0),V(180,30,0),C(180,-80,0)]),SL[1])])
        G.group([(B([V(-72,-60,0),V(72,-60,0),V(84,70,0),V(0,84),V(-84,70,0)]),'#FBF6EA')],[(B([V(24,-60,0),V(34,90,0),V(130,90,0),V(130,-60,0)]),'#C6C6DA')])
    if held:
        for sg in(-1,1):
            h,a,bd=(q['hl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['ar'],q['br']);e,w,g=ik(S[sg],h,*s['a'],bd);out.setdefault(sg,(w,a if a is not None else atan2(w[1]-e[1],w[0]-e[0])))
        held(G,*out[-1],*out[1])
    # ---------------- neck and head
    c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));sq=q['sq'];c.scale(1/sq**.5*s['hk'],sq*s['hk']);yw,nd=q['yaw'],q['nod'];X=yw*25;Y=nd*14;h,hh=s['hair'],s['hl'];wv=lambda y:wd*max(0,y+40)*.5+wd*5*sin(t*.9+y*.03)*min(1,abs(wd)*2)
    if q['back']:
        head_back(G,who,s,wv,t)
    else:
        # hair behind
        if who=='oru': G.group([(B([(-60,-30),(-66+wv(-10),10),(-70+wv(40),52,0),(-46+wv(30),44),(-30+wv(40),56,0),(0,40),(30+wv(40),56,0),(48+wv(30),42),(68+wv(40),50,0),(64+wv(-10),6),(60,-30)]),h)])
        if q.get('wig'):
            c.save();c.scale(q['wig'],q['wig']);sd=SP['duda'];G.group([(B([(polar((0,-26),a,(112 if i%2 else 90)+4*sin(t*.35+i*1.7)))+((0,) if i%2==0 else ()) for i,a in enumerate(np.linspace(0,2*pi,21)[:-1])]),sd['hair'])],[(B([polar((24,-16),a,102 if i%2 else 82)+((0,) if i%2==0 else ()) for i,a in enumerate(np.linspace(0,2*pi,21)[:-1])]),mixc(sd['hair'],'#2A1030',.45),.8)]);c.restore()
        if who=='duda': r=random.Random(3);G.group([(B([(polar((wv(20)*.8,-18),a,(116 if i%2 else 92)+5*sin(t*.35+i*1.7)*min(1,.3+abs(wd))))+((0,) if i%2==0 else ()) for i,a in enumerate(np.linspace(0,2*pi,21)[:-1])]),h)],[(B([polar((24+wv(20)*.8,8),a,104 if i%2 else 84)+((0,) if i%2==0 else ()) for i,a in enumerate(np.linspace(0,2*pi,21)[:-1])]),mixc(h,'#2A1030',.45),.8)])
        J=dict(oru=(56,22,17,58),tej=(48,18,14,68),duda=(53,20,18,56),papa=(58,34,30,70),barb=(46,26,16,72),goro=(70,38,44,70))[who];jw,jy,ch,cb=J;sx=lambda x:x*(1-.10*abs(yw))+X*.35
        hd=B([(sx(-jw+2),-34),(sx(-jw-2),-8),(sx(-jw+4),jy,0),(sx(-ch-4)+X*.5,cb-6+Y*.3),(X*.75,cb+Y*.3),(sx(ch+4)+X*.5,cb-6+Y*.3),(sx(jw-4),jy,0),(sx(jw+2),-8),(sx(jw-2),-34),(0,-70)])
        for sg in(-1,1): G.group([(move(B([(-7,-14,0),(2,-19),(10,-12),(8,4),(0,14,0)]) if sg>0 else B([(7,-14,0),(-2,-19),(-10,-12),(-8,4),(0,14,0)]),sx(sg*(jw+2))-X*.55,4-Y*.5,0,1-.35*max(0,sg*yw)),sk)],[(ell(sx(sg*(jw+4))-X*.55,2-Y*.5,4.5,8),skd)])
        G.group([(hd,sk)],[(B([(sx(jw*.56)+X*.4,-90,0),(sx(jw*.66)+X*.4,-6),(sx(jw*.42)+X*.5,jy+10,0),(X*.6-4,cb+10,0),(110,cb+10,0),(110,-90,0)]),skd),lit(hd,5,2,'#FFE3B8',.5)]+([(B([(-60,cb-16+Y*.8,0),(X*.7,cb-4+Y*1.4),(60,cb-16+Y*.8,0),(60,cb+20,0),(-60,cb+20,0)]),skd,.75)] if nd<-.25 else []))
        fx=X*1.12
        if q['cheek']: [G.fill(poly([(fx+sg*38-9,18+Y),(fx+sg*38+7,16+Y),(fx+sg*38+10,22+Y),(fx+sg*38-6,24+Y)]),'#E8553F',.45*q['cheek']) for sg in(-1,1)]
        if q.get('fat'): [G.group([(ell(fx+sg*(37-6*sg*yw),32+Y,23,20),sk)],[(skia.Op(ell(fx+sg*(37-6*sg*yw),32+Y,30,28),ell(fx+sg*(37-6*sg*yw)-4,26+Y,24,21),skia.PathOp.kDifference_PathOp),skd),(ell(fx+sg*(38-6*sg*yw),33+Y,11,8),'#E8654F',.38),(ell(fx+sg*37-9,22+Y,6,4),'#FFE3B8',.8)],lw=lw*.8,root=[(fx+sg*18,20+Y,20)]) for sg in(-1,1)]
        EW=dict(oru=(16.5,20.,23.),tej=(14.,12.5,20.),duda=(15.5,17.,22.),papa=(11.,8.,22.),barb=(13.,13.,19.),goro=(9.,9.,24.))[who];ew,eh,gap=EW
        for i,sg in enumerate((-1,1)):
            ex=fx+sg*gap*(1-.12*abs(yw)-.10*max(0,sg*yw));ey=-4+Y;a,b=ew*(1-.20*max(0,sg*yw))*q['eye'],eh*q['eye'];L=q['lid'][i];g=q['ang']*sg
            if L>=.96:
                hp=q['happy'];G.line([(ex-a*.95,ey+4+hp*3-g*3),(ex,ey+(8 if not hp else -9)),(ex+a*.95,ey+4+hp*3+g*3)],6.6 if not big else 8,INKS,(.5,.5));continue
            top=ey-b+L*2*b;E=B([(ex-a,ey-b*.35),(ex-a*.62,ey-b*.94),(ex+a*.62,ey-b*.94),(ex+a,ey-b*.35),(ex+a*.82,ey+b*.72),(ex,ey+b),(ex-a*.82,ey+b*.72)]);F(c,E,'#FFFFFF')
            def in_():
                r=9.6*q['pr']*(1. if who!='tej' else .82)*(1 if not big else .7);u,v=ex+q['px']*(a-r*.55),ey+q['py']*(b-r*.7);F(c,ell(u,v,r,r*1.22),s['iris']);F(c,ell(u,v+r*.5,r*.7,r*.55),mixc(s['iris'],'#FFB65A',.6));F(c,ell(u,v,r*.56,r*.7),'#0E0A14');F(c,ell(u-r*.36,v-r*.5,r*.32,r*.36),'#FFFFFF');edge(c,ell(u,v,r,r*1.22),2.2)
                if L>.02 or g: F(c,poly([(ex-40,ey-70),(ex+40,ey-70),(ex+40,top-g*17),(ex-40,top+g*17)]),skd)
            G.clip(E,in_);edge(c,E,2.4)
            yl=lambda x:max(top-g*17*(x-ex)/40.,ey-b*(.94-.55*abs((x-ex)/a)**3)-0) ;G.line([(ex-a*1.12-(sg<0)*3,yl(ex-a)+3),(ex-a*.55,yl(ex-a*.55)),(ex+a*.55,yl(ex+a*.55)),(ex+a*1.12+(sg>0)*3,yl(ex+a)+3)],7.4,INKS,(.45,.45))
        # nose, mouth
        nx,ny=fx*1.45,22+Y*1.3;ns=dict(oru=1.,tej=1.25,duda=1.,papa=2.1,barb=2.,goro=2.)[who]
        if big or who=='barb': G.group([(B([(nx-7*ns,ny+4*ns),(nx-2*ns,ny-9*ns),(nx+6*ns,ny-2*ns),(nx+8*ns,ny+5*ns),(nx,ny+8*ns)]),mixc(sk,'#D8553F',.2))],lw=lw*.7)
        else: G.fill(poly([(nx-1*ns,ny-8*ns),(nx+7*ns,ny+3*ns),(nx-4*ns,ny+4*ns)]),skd);G.line([(nx+(5 if yw>=0 else -5)*ns,ny-3*ns),(nx+(7 if yw>=0 else -7)*ns,ny+3*ns),(nx,ny+4.5*ns)],3.4,INKS,(.3,.4))
        m=q['m'];mx,my=fx*1.1+m['x']*9,41+Y*.95+(8 if who=='tej' else 0);w,o,cv=m['w'],m['o'],m['c']
        if who=='papa':
            G.group([(B([(mx-46,my+8-6,0),(mx-26,my-15),(mx,my-8,0),(mx+26,my-15),(mx+46,my+2,0),(mx+22,my+6+q['mp']*3),(mx,my+1,0),(mx-22,my+6+q['mp']*3)]),h)],[lit(B([(mx-46,my+2,0),(mx-26,my-15),(mx,my-8,0),(mx+26,my-15),(mx+46,my+2,0)]),3,4,hh,.9)],lw=lw*.8)
        elif who=='barb':
            my+=8;o>.06 and G.group([(B([(mx-w*.6,my+4,0),(mx+w*.6,my+4,0),(mx+w*.4,my+8+20*o),(mx-w*.4,my+8+20*o)]),'#5A1530')],lw=lw*.6)
            for sg in(-1,1): u=q['mp'];G.group([(B([(mx+sg*2,my-10,0),(mx+sg*18,my-14),(mx+sg*36,my-4-u*4),(mx+sg*48,my-16-u*10),(mx+sg*44,my-28-u*12),(mx+sg*58,my-24-u*12),(mx+sg*60,my-4-u*8),(mx+sg*40,my+10-u*2),(mx+sg*16,my+6),(mx+sg*2,my+1,0)]),h)],[lit(B([(mx+sg*2,my-10,0),(mx+sg*18,my-14),(mx+sg*36,my-4-u*4),(mx+sg*30,my+20,0),(mx+sg*2,my+20,0)]),2,4,hh,.9)],lw=lw*.7)
        elif o<.06: G.line([(mx-w,my-cv*6),(mx-w*.5,my+cv*2),(mx,my+cv*4),(mx+w*.5,my+cv*2),(mx+w,my-cv*6)],5.2,INKS,(.45,.45))
        else:
            h_=23*o;mp=B([(mx-w,my-cv*6,0),(mx,my-3-cv*1.5),(mx+w,my-cv*6,0),(mx+w*.70,my+h_*.75),(mx,my+h_),(mx-w*.70,my+h_*.75)]);G.group([(mp,'#5A1530')],[(ell(mx,my+h_+4,w*.7,h_*.44),'#EE6A6F')]+([(poly([(mx-60,my-18),(mx+60,my-18),(mx+60,my-1+7*m['tee']),(mx-60,my-1+7*m['tee'])]),'#FFFFFF')] if m['tee'] else []),lw=lw*.62)
            if who=='duda' and m['tee']: F(c,rrect(mx-3,my-4,5,8,1),'#5A1530')
        hair(G,who,s,X,Y,wv,wd,t,q)
        for i,sg in enumerate((-1,1)):
            if big and who=='papa': continue
            ex=fx+sg*gap*(1-.1*abs(yw));g=q['ang']*sg;bw=q['brow'][i] if isinstance(q['brow'],(tuple,list)) else q['brow'];yb=-31+Y-bw*7-(3 if who=='oru' else 0);z=1. if not big else 1.3;F(c,poly([(ex-15*z,yb+g*9-4+(3 if sg<0 else -1)),(ex+15*z,yb-g*9-4+(-1 if sg<0 else 3)),(ex+15*z,yb-g*9+3.5),(ex-15*z,yb+g*9+3.5)]),INKS if who!='duda' else '#4A1420')
        if q['sweat']: u=q['sweat'];G.group([(B([(56,-30+u*30,0),(64,-13+u*30),(56,-4+u*30),(48,-13+u*30)]),'#BFE6F2')],lw=lw*.6)
    c.restore()
    if md!='no':
        if not q['lb']: arm(-1)
        if not q['rb']: arm(1)
    if hand and len(out)==2: hand(G,*out[-1],*out[1])
    c.restore();return out
def rotm(x,y,F_): return add((F_[0],F_[1]),rot((x,y),F_[2]))
def hair(G,who,s,X,Y,wv,wd,t,q):
    h,hh=s['hair'],s['hl'];x=X*.30;B=blob;w=wv(10)*.35
    if who=='oru':
        fr=[(-62+x,6,0),(-66+x,-30),(-46+x,-70),(0+x,-86),(48+x,-72),(66+x,-32),(62+x,6,0),(52+x*1.6+w,-16),(44+x*2+w,-6,0),(30+x*2,-34),(14+x*2.2+w,-14,0),(2+x*2,-40),(-16+x*2.+w,-12,0),(-24+x*1.8,-38),(-42+x*1.6+w,-8,0),(-48+x*1.4,-26)]
        p=B(fr);G.group([(p,h)],[(B([(-52+x,-40,0),(-30+x,-62),(4+x,-68),(34+x,-60),(52+x,-38,0),(36+x,-50,0),(24+x,-42,0),(12+x,-56,0),(-2+x,-44,0),(-16+x,-55,0),(-30+x,-42,0),(-38+x,-50,0)]),hh),lit(p,5,4,hh,.9)])
        # one tuft, held by a peg
        if q['peg']: G.group([(B([(20+x,-78,0),(14+x+w*1.6,-112),(30+x+w*2.4,-126,0),(40+x+w*1.2,-104),(42+x,-74,0)]),h)]);peg_(G,31+x,-84,.35,1.05)
    elif who=='tej':
        p=B([(-52+x,-2,0),(-56+x,-36),(-40+x,-74),(4+x,-88),(44+x,-76),(58+x,-38),(52+x,-2,0),(46+x*1.4,-30,0),(20+x*1.6,-44),(-22+x*1.8,-54,0),(-40+x*1.4,-34)]);G.group([(p,h)],[lit(p,5,5,hh,.9),(B([(-22+x,-56,0),(-10+x,-84,0),(-4+x,-84,0),(-14+x,-54,0)]),hh)]);G.group([(B([(-18+x,-56,0),(2+x,-94+w),(34+x+wd*20,-98+w,0),(50+x,-70),(46+x,-50,0),(16+x,-56)]),h)],[(B([(0+x,-76,0),(20+x,-90),(40+x,-78,0),(18+x,-80)]),hh)])
    elif who=='duda':
        P=[(-62+x,0,0),(-72+x+w,-26),(-60+x+w,-46,0),(-56+x+w,-80),(-34+x+w,-82,0),(-14+x+w,-108),(10+x+w,-96,0),(36+x+w,-104),(48+x+w,-78,0),(70+x+w,-66),(64+x+w,-38,0),(72+x+w,-18),(60+x,2,0),(46+x*1.5,-24),(30+x*1.8,-24,0),(18+x*1.8,-42),(0+x*2,-28,0),(-14+x*1.8,-44),(-30+x*1.8,-24,0),(-46+x*1.5,-26)];p=B(P);G.group([(p,h)],[lit(p,8,7,s['hl'],.9),(B([(-30+x,-62,0),(-14+x,-80),(4+x,-66,0),(-12+x,-68)]),s['hl']),(B([(18+x,-66,0),(34+x,-80),(48+x,-62,0),(32+x,-68)]),s['hl'])])
    elif who=='papa':
        # a flat cap, down to the eyebrows. Nobody has seen what's under it
        G.group([(B([(-60+x,8,0),(-62+x,-24),(-50+x,-34,0),(50+x,-34,0),(62+x,-24),(60+x,8,0),(50+x,-8),(-50+x,-8)]),h)]);p=B([(-70+x,-26,0),(-72+x,-52),(-40+x,-82),(10+x,-88),(58+x,-74),(74+x,-44),(66+x,-26,0),(0+x*2,-20)]);G.group([(p,'#6E7F6A')],[lit(p,6,5,'#A8B892',.9),(B([(30+x,-100,0),(40+x,-50),(20+x,-10,0),(100,-10,0),(100,-100,0)]),'#4E5E58')]);G.group([(B([(-58+x*2,-27,0),(0+x*2.4,-36),(58+x*2,-27,0),(46+x*2.6,-10),(0+x*3.,-4),(-46+x*2.6,-10)]),'#5A6A5C')],[(B([(-70+x*2,-14,0),(0+x*3,-10),(70+x*2,-14,0),(70+x*2,10,0),(-70+x*2,10,0)]),'#3E4C48')])
    elif who=='barb':
        # nothing on top. he knows
        for sg in(-1,1): G.group([(B([(sg*44+x*.6,-22,0),(sg*52+x*.6,-34),(sg*66+x*.5,-30),(sg*62+x*.5,-14,0),(sg*68+x*.5,-6),(sg*58+x*.5,8,0),(sg*50+x*.6,4)]),h)],lw=G.lw*.8)
        G.fill(ell(-14+x*1.2,-52,15,7,-.35),'#FFE9CC',.9);sl=q.get('foam',0.)
        if sl>.01: G.group([(ell(-24+x,-66,24*sl,18*sl),'#FFFFFF'),(ell(6+x,-76,28*sl,22*sl),'#FFFFFF'),(ell(32+x,-62,20*sl,17*sl),'#FFFFFF'),(ell(40+x,-40+16*sl,10*sl,16*sl),'#FFFFFF')],[(ell(18+x,-60,30*sl,16*sl),'#C9D6EA')],lw=G.lw*.8)
        fx=X*1.12
        for i,sg in enumerate((-1,1)): ex=fx+sg*19*(1-.12*abs(q['yaw']));c=G.c;F(c,ell(ex,-4+Y,18*(1-.14*max(0,sg*q['yaw'])),18),'#DFF6FA',.10);edge(c,ell(ex,-4+Y,18*(1-.14*max(0,sg*q['yaw'])),18),4.2)
        line_(G.c,[(fx-3,-6+Y),(fx+3,-6+Y)],4.2)
        if q.get('wig'):
            w_=q['wig'];G.c.save();G.c.translate(x*.4,-40);G.c.scale(w_,w_);G.c.translate(0,40-8);hair(G,'duda',SP['duda'],X*.7,Y,lambda y:0.,0.,t,q);G.c.restore()
    else:
        G.group([(B([(-62+x,-24,0),(-70+x,-50),(-72+x,-86),(-34+x,-118),(-6+x,-108,0),(30+x,-124),(68+x,-98),(72+x,-54),(62+x,-24,0),(0+x*2,-34)]),'#FBF6EA')],[(B([(22+x,-130,0),(34+x,-70),(26+x,-10,0),(120,-10,0),(120,-130,0)]),'#C6C6DA'),(tube([(-66+x,-44),(0+x*2,-54),(66+x,-44)],[2.4]*3),'#A9A9C6')])
def head_back(G,who,s,wv,t):
    h,hh=s['hair'],s['hl'];B=blob
    p=B([(-62,-30),(-46,-70),(0,-86),(48,-72),(64,-30),(68+wv(-10),6),(70+wv(40),50,0),(48+wv(30),40),(30+wv(40),58,0),(8+wv(30),44),(-14+wv(40),60,0),(-34+wv(30),44),(-58+wv(40),54,0),(-66+wv(-10),8)]);G.group([(p,h)],[(B([(-54,-34,0),(-30,-58),(4,-64),(36,-56),(54,-32,0),(38,-46,0),(24,-36,0),(10,-52,0),(-4,-38,0),(-18,-52,0),(-32,-36,0)]),hh),lit(p,6,5,hh,.9)])
    if who=='oru': w=wv(10)*.35;G.group([(B([(20,-78,0),(14+w*1.6,-112),(30+w*2.4,-126,0),(40+w*1.2,-104),(42,-74,0)]),h)]);peg_(G,31,-84,.35,1.05)
# ------------------------------------------------------------------ paper
def _dots():
    a=np.zeros((16,16,4),np.uint8);im=np.zeros((128,128),np.uint8)
    for x,y in((32,32),(96,96)): cv2.circle(im,(x,y),25,255,-1,cv2.LINE_AA)
    im=cv2.resize(im,(16,16),interpolation=cv2.INTER_AREA);a[...,3]=im;return skia.Image.fromarray(a[...,[0,1,2,3]].copy(),skia.kBGRA_8888_ColorType)
_D=_dots()
class Fold:
    """a beast is made of planes. stage: 0 nothing but the crease lines and white paper, 1 the black print, 2 one colour, 3 all of them"""
    def __init__(s,c,lw=6.,stage=3): s.c,s.lw,s.st=c,lw,stage
    def cl(s,k,i): return k if s.st>=3 else mixc('#FFFDF4',k,.55) if s.st==2 and i==0 else '#FFFDF4'
    def part(s,out,planes,crease=(),lw=None,root=()):
        """out: outline (points). planes: [(points, colour, dots 0..1)] clipped to it"""
        c=s.c;lw=lw or s.lw;p=poly(out) if isinstance(out,list) else out;c.save()
        for x,y,r in root: q=skia.Path();q.addCircle(float(x),float(y),float(r));c.clipPath(q,skia.ClipOp.kDifference,True)
        k=skia.Paint(AntiAlias=True,Color=col(INKS),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=2*lw,StrokeJoin=skia.Paint.kMiter_Join,StrokeMiter=3.);c.drawPath(p,k);c.translate(1.4,2.);c.drawPath(p,k);c.restore();c.save();c.clipPath(p,True)
        for i,(P,cl_,d) in enumerate(planes):
            q=poly(P) if isinstance(P,list) else P;F(c,q,s.cl(cl_,i))
            if d and s.st>=3: c.save();c.clipPath(q,True);c.drawPaint(skia.Paint(AntiAlias=True,Shader=_D.makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,skia.SamplingOptions(skia.FilterMode.kLinear)),ColorFilter=skia.ColorFilters.Blend(col('#141A4A',.55*d),skia.BlendMode.kSrcIn)));c.restore()
        for P in crease: line_(c,P,2.6,'#FFFFFF' if s.st>=2 else '#B9B3A6',.62)
        c.restore()
def strip(P,Q,a,b):
    d=atan2(Q[1]-P[1],Q[0]-P[0]);n=(-sin(d),cos(d));return [(P[0]+n[0]*a,P[1]+n[1]*a),(Q[0]+n[0]*b,Q[1]+n[1]*b),(Q[0]-n[0]*b,Q[1]-n[1]*b),(P[0]-n[0]*a,P[1]-n[1]*a)]
BL,BM,BD,BX='#5FB4EE','#2E86D8','#1C5CB4','#123E8C';LBL='#FFFAEC'
G0=dict(at=(0.,0.),s=1.,rot=0.,sq=1.,head=(0.,0.),tilt=0.,eye=1.,px=0.,py=0.,pr=1.,lid=0.,happy=0.,ear=(0.,0.),hl=(-128.,50.),hr=(128.,50.),fl=(-52.,170.),fr=(52.,170.),m=(26.,0.,.4),lean=0.,tail=0.,stage=3,bite=0,wet=0.,brow=0.,lump=0.,ka=0.)
def gula(c,q,lw=6.5,t=0):
    """at: the middle of his chest. He never turns round"""
    q={**G0,**q};c.save();c.translate(*map(float,q['at']));c.rotate(math.degrees(q['rot']));sq=q['sq'];c.scale(q['s']/sq**.5,q['s']*sq);f=Fold(c,lw,q['stage']);ln=q['lean'];R=lambda x,y:(x+ln*(80-y)*.35,y)
    BOD=q.get('body',1)
    # tail: a strip folded forward and back
    T=[R(70,92)]
    for i in range(5): a=-.5+q['tail']*.5+(1. if i%2 else -1.)*.75;T.append((T[-1][0]+34*cos(a)*(1-.08*i)+q['tail']*6,T[-1][1]-30*abs(sin(a))*.5-13+(14 if i%2 else -14)))
    for i in range(5 if BOD else 0): f.part(strip(T[i],T[i+1],19-i*2.4,17-i*2.4),[(strip(T[i],T[i+1],60,60),BL if i%2 else BD,0 if i%2 else .8)],lw=lw*.85)
    def limb(P,h,l1,l2,bd,w,foot):
        e,g,k=ik(P,h,l1,l2,bd,1.5);A,B_=strip(P,e,w,w*.86),strip(e,g,w*.86,w*.8);d=atan2(g[1]-e[1],g[0]-e[0])
        f.part(A,[(A,BM,0),(strip(add(P,(w*.6,w*.3)),add(e,(w*.6,w*.3)),w*.55,w*.55),BD,.8)])
        if foot: pw=[add(g,rot(p,0)) for p in((-30,-16),(20,-16),(34,2),(30,18),(-34,18),(-38,4))];f.part(B_,[(B_,BM,0),(strip(add(e,(w*.6,0)),add(g,(w*.6,0)),w*.5,w*.5),BD,.8)],root=[(*e,w*.8)]);f.part(pw,[(pw,BL,0),([add(g,p) for p in((-60,6),(60,6),(60,40),(-60,40))],BD,.8)],[[add(g,(-12,8)),add(g,(-12,20))],[add(g,(8,8)),add(g,(8,20))]])
        else:
            pw=[add(g,rot(p,d)) for p in((-12,-20),(16,-24),(34,-15),(40,0),(34,15),(16,24),(-12,20))];f.part(B_,[(B_,BM,0),(strip(add(e,rot((0,w*.62),d)),add(g,rot((0,w*.62),d)),w*.45,w*.45),BD,.8)],root=[(*e,w*.8)]);f.part(pw,[(pw,BL,0),([add(g,rot(p,d)) for p in((-14,6),(50,6),(50,40),(-14,40))],BM,.6)],[[add(g,rot((22,-8),d)),add(g,rot((42,-8),d))],[add(g,rot((22,8),d)),add(g,rot((42,8),d))]])
    if BOD: limb(R(-44,84),q['fl'],50,46,1,21,1);limb(R(44,84),q['fr'],50,46,-1,21,1)
    else: springy(f,q.get('zh',200.),q.get('zx',0.))
    b=[R(-66,-66),R(66,-66),R(98,26),R(58,104),R(0,122),R(-58,104),R(-98,26)];BOD and f.part(b,[(b,BM,0),([R(-66,-66),R(0,-66),R(0,122),R(-140,130),R(-120,-66)],BL,0),([R(0,20),R(98,26),R(120,140),R(0,140)],BD,.8),([R(0,122),R(-58,104),R(-98,26),R(0,60)],BM,0)],[[R(0,-66),R(0,122)],[R(-98,26),R(0,60),R(98,26)]])
    if q['lump']: l=q['lump'];z=ell(*R(0,30+q['ka']*46),40*l,34*l);f.part(z,[(z,BL,0),([R(4,-40),R(90,-40),R(90,140),R(4,140)],BM,.5)],lw=lw*.7)
    up=lambda h:h[1]<-60
    if not up(q['hl']): limb(R(-72,-36),q['hl'],66,62,1,19,0)
    if not up(q['hr']): limb(R(72,-36),q['hr'],66,62,-1,19,0)
    # head
    hx,hy=q['head'];c.save();c.translate(*R(hx,-126+hy));c.rotate(math.degrees(q['tilt']))
    for i,sg in enumerate((-1,1)):
        c.save();c.translate(sg*74,-66);c.rotate(math.degrees(sg*(.25+q['ear'][i])));E=[(-34,14),(-44,-22),(-30,-58),(0,-72),(30,-58),(44,-22),(34,14)]
        if q['bite'] and sg>0: E=[(-34,14),(-44,-22),(-30,-58),(-12,-64),(-8,-46),(4,-50),(10,-34),(26,-38),(44,-22),(34,14)]
        f.part(E,[(E,BL if sg<0 else BM,0),([(-14,14),(-22,-20),(0,-46),(22,-20),(14,14)],BD,.8)]);c.restore()
    H_=[(-118,-14),(-92,-72),(-40,-94),(40,-94),(92,-72),(118,-14),(84,58),(30,80),(-30,80),(-84,58)];f.part(H_,[(H_,BM,0),([(0,-94),(-40,-94),(-92,-72),(-118,-14),(0,-4)],BL,0),([(0,-4),(118,-14),(84,58),(30,80),(0,80)],BD,.7),([(0,-94),(40,-94),(92,-72),(118,-14),(0,-4)],BM,0)],[[(0,-94),(0,80)],[(-118,-14),(0,-4),(118,-14)],[(-84,58),(0,-4),(84,58)]])
    # the label, which is an eye
    r=62.;ey=-14.;e=ell(0,ey,r,r);F(c,ell(2,ey+3,r+lw*.95,r+lw*.95),INKS);F(c,e,LBL);edge(c,ell(0,ey,r-9,r-9),2.6,'#C9473F',.75)
    L=q['lid'];o=q['eye']
    if o>.02:
        c.save();c.clipPath(e,True)
        if q['happy']>.5: line_(c,[(-34,ey+8),(0,ey-20),(34,ey+8)],13)
        elif o<.25: line_(c,[(-36,ey+4),(0,ey+12),(36,ey+4)],9)
        else:
            pr=27*q['pr'];u,v=q['px']*(r-pr*.9),ey+q['py']*(r-pr*.9);F(c,ell(u,v,pr,pr*min(1,o)),INKS);F(c,ell(u-pr*.34,v-pr*.38*min(1,o),pr*.30,pr*.30*min(1,o)),'#FFFFFF');F(c,ell(u+pr*.34,v+pr*.36*min(1,o),pr*.15,pr*.15*min(1,o)),'#FFFFFF')
            if L: P=[(-90,ey-90),(90,ey-90),(90,ey-r+L*2*r),(-90,ey-r+L*2*r)];F(c,poly(P),BL);line_(c,[P[3],P[2]],7)
        c.restore()
    # the mouth is a fold
    mw,mo,mc=q['m'];y=62.
    if mo<.05: line_(c,[(-mw,y-mc*9),(-mw*.4,y+mc*3),(mw*.4,y+mc*3),(mw,y-mc*9)],6.5)
    else:
        P=[(-mw,y-mc*9),(-mw*.5,y-3),(mw*.5,y-3),(mw,y-mc*9),(mw*.72,y+36*mo),(0,y+50*mo),(-mw*.72,y+36*mo)];f.part(P,[(P,'#101B4C',0),([(-mw*.5,y+50*mo),(0,y+24*mo),(mw*.5,y+50*mo)],'#F2716B',0)]+[([(-mw+i*mw*2/6.,y-14),(-mw+(i+1)*mw*2/6.,y-14),(-mw+(i+.5)*mw*2/6.,y+13*min(1,mo*1.6))],LBL,0) for i in range(6)],lw=lw*.8)
    c.restore()
    if up(q['hl']): limb(R(-72,-36),q['hl'],66,62,1,19,0)
    if up(q['hr']): limb(R(72,-36),q['hr'],66,62,-1,19,0)
    c.restore()
def springy(f,h,dx=0.):
    """what's left of him when he's been folded forward and back"""
    n=7;P=[(dx*(i/float(n))**1.4+(38 if i%2 else -38)*(1. if 0<i<n else .4),-52+h*i/float(n)) for i in range(n+1)]
    for sg in(-1,1): m=sg*44+dx;e=[(m-30,h-52-4),(m+24,h-52-4),(m+34,h-52+22),(m-34,h-52+22)];f.part(e,[(e,BL,0),([(m-60,h-52+10),(m+60,h-52+10),(m+60,h),(m-60,h)],BD,.8)])
    for i in range(n-1,-1,-1):
        a,b=P[i],P[i+1];w=52;q=[(a[0]-w*.55,a[1]-9),(a[0]+w*.55,a[1]-9),(b[0]+w*.55,b[1]+9),(b[0]-w*.55,b[1]+9)];q=[(min(a[0],b[0])-22,a[1] if a[0]<b[0] else b[1]),(max(a[0],b[0])+22,b[1] if a[0]<b[0] else a[1]),(max(a[0],b[0])+22,(b[1] if a[0]<b[0] else a[1])+15),(min(a[0],b[0])-22,(a[1] if a[0]<b[0] else b[1])+15)];f.part(q,[(q,BL if i%2 else BM,0 if i%2 else .5)])
RD,RM,RX,CRM,CRD='#F2494F','#C8283F','#8C1838','#FFF0D2','#E2C39A'
B0=dict(at=(0.,0.),s=1.,face=1,rot=0.,run=None,low=0.,stage=3,sq=1.,legs=None,lid=.35,jaw=0.,tie=0.,dz=0.)
def buck(c,q,lw=6.5,t=0):
    """at: the middle of him. low: horns forward. run: phase of the gallop"""
    q={**B0,**q};c.save();c.translate(*map(float,q['at']));c.scale(q['s']*q['face'],q['s']);c.rotate(math.degrees(q['rot']));f=Fold(c,lw,q['stage']);r=q['run']
    LG=q['legs'] or ([(-96+70*cos(r+.4),150-40*max(0,sin(r+.4))),(-84+70*cos(r),154-40*max(0,sin(r))),(70+76*cos(r+2.5),150-46*max(0,sin(r+2.5))),(62+76*cos(r+3.),154-46*max(0,sin(r+3.)))] if r is not None else [(-120,150),(-84,156),(60,152),(84,156)]);bob=0 if r is None else 10*sin(r*1.+.6);c.translate(0,bob)
    def lg(P,h,back,far):
        e,g,k=ik(P,h,78,82,1 if back else -1,1.5);A,B_=strip(P,e,20 if back else 15,11),strip(e,g,10.5,6.5);cl=RM if far else RD;f.part(A,[(A,cl,.6 if far else 0),(strip(add(P,(10,0)),add(e,(8,0)),12,7),RX if far else RM,.6)],lw=lw*.9);f.part(B_,[(B_,CRD if far else CRM,.4 if far else 0)],lw=lw*.9,root=[(*e,9)]);d=atan2(g[1]-e[1],g[0]-e[0]);hf=[add(g,rot(p,d)) for p in((-8,-8),(16,-10),(20,8),(-8,8))];f.part(hf,[(hf,INKS,0)],lw=lw*.6)
    # ribbons behind
    for k,(dy,cl) in enumerate(((0,CRM),(10,RD))):
        P=[(-138,-14+dy)]
        for i in range(6): P.append((P[-1][0]-34,P[-1][1]+13*sin(t*.55-i*1.1+k)+4))
        for i in range(6): f.part(strip(P[i],P[i+1],8-i*.6,7.4-i*.6),[(strip(P[i],P[i+1],30,30),cl if i%2==0 else mixc(cl,'#6A1A3A',.35),0)],lw=lw*.7)
    lg((-92,10),LG[0],1,1);lg((66,8),LG[2],0,1)
    b=[(-146,-26),(-104,-66),(10,-50),(66,-78),(108,-34),(84,36),(20,44),(-60,18),(-128,34)];f.part(b,[(b,RD,0),([(-146,-26),(10,-14),(84,36),(20,44),(-60,18),(-128,34)],CRM,0),([(10,-50),(66,-78),(108,-34),(84,36),(40,-10)],RM,.7),([(-146,-26),(-104,-66),(-70,-20)],RM,.6)],[[(-104,-66),(-70,-20),(10,-50)],[(-146,-26),(10,-14),(108,-34)]])
    lg((-86,8),LG[1],1,0);lg((74,6),LG[3],0,0)
    c.save();c.translate(76,-44);c.rotate(math.degrees(q['low']*1.15));c.translate(-76,44)
    # horns: long, wound
    def horn(x,y,a,far):
        c.save();c.translate(x,y);c.rotate(math.degrees(a));P=[];n=9
        for i in range(n+1): u=i/float(n);P.append((13*(1-u)+2+(5*(1-u) if i%2 else 0)+14*sin(u*7.),-u*196))
        Q=[(-(13*(1-i/float(n))+2+(0 if i%2 else 5*(1-i/float(n))))+14*sin(i/float(n)*7.),-i/float(n)*196) for i in range(n+1)];O=P+Q[::-1];f.part(O,[(O,'#3A2C54' if not far else '#241C3A',0)]+[([Q[i],P[i],P[i+1]],'#8E7CC0' if not far else '#5E5088',0) for i in range(0,n)],lw=lw*.8);c.restore()
    horn(122,-164,-.62,1)
    n_=[(44,-62),(102,-158),(142,-140),(112,-24),(80,10)];f.part(n_,[(n_,RD,0),([(80,10),(112,-24),(142,-140),(118,-150)],CRM,0),([(44,-62),(102,-158),(84,-60)],RM,.6)],[[(118,-150),(84,-20)]],root=[(76,-30,34)])
    er=[(106,-158),(66,-180),(52,-168),(84,-146)];f.part(er,[(er,RM,.6)],lw=lw*.8)
    hd=[(98,-160),(128,-186),(160,-178),(222,-128),(218,-108),(188,-102),(128,-118)];f.part(hd,[(hd,RD,0),([(222,-128),(218,-108),(188,-102),(128,-118),(160,-140)],CRM,0),([(98,-160),(128,-118),(150,-142)],RM,.6)],[[(128,-186),(160,-140),(222,-128)]]);horn(130,-172,-.44,0)
    if q['dz']: [line_(c,[(148,-160),(166,-144)],5),line_(c,[(166,-160),(148,-144)],5)]
    else: E=poly([(142,-160),(174,-150),(170,-138),(148,-142)]);F(c,E,LBL);F(c,ell(164,-147,5,6),INKS);line_(c,[(138,-164),(178,-150)],6.5)
    F(c,ell(214,-120,4,3),INKS);line_(c,[(216,-108),(194,-112)],4);c.restore();c.restore()
def buckfront(c,x,y,s,t,low=1.,lw=6.5,stage=3):
    """coming straight at you"""
    c.save();c.translate(x,y);c.scale(s,s);f=Fold(c,lw,stage);r=t*.9;bob=8*sin(r);c.translate(0,bob)
    for sg in(-1,1):
        u=sin(r+(0 if sg<0 else 2.2));P=(sg*40,60);h=(sg*(56+10*u),170-60*max(0,u));e,g,k=ik(P,h,62,62,-sg,1.4);A,B_=strip(P,e,17,12),strip(e,g,12,8);f.part(A,[(A,RD if sg<0 else RM,0)]);f.part(B_,[(B_,CRM if sg<0 else CRD,0)],root=[(*e,10)]);hf=[(g[0]-12,g[1]-4),(g[0]+12,g[1]-4),(g[0]+14,g[1]+14),(g[0]-14,g[1]+14)];f.part(hf,[(hf,INKS,0)],lw=lw*.6)
    b=[(-74,-30),(0,-60),(74,-30),(62,50),(0,96),(-62,50)];f.part(b,[(b,RD,0),([(0,-60),(74,-30),(62,50),(0,96)],RM,.7),([(-34,0),(34,0),(0,96)],CRM,0)],[[(0,-60),(0,96)]])
    def horn(sg):
        c.save();c.translate(sg*24,-60-40*0);c.rotate(math.degrees(sg*.42));n=9;P=[(12*(1-i/float(n))+2+(5*(1-i/float(n)) if i%2 else 0)+sg*12*sin(i/float(n)*7.),-i/float(n)*170) for i in range(n+1)];Q=[(-(12*(1-i/float(n))+2+(0 if i%2 else 5*(1-i/float(n))))+sg*12*sin(i/float(n)*7.),-i/float(n)*170) for i in range(n+1)];O=P+Q[::-1];f.part(O,[(O,'#3A2C54',0)]+[([Q[i],P[i],P[i+1]],'#8E7CC0',0) for i in range(n)],lw=lw*.8);c.restore()
    for sg in(-1,1): er=[(sg*30,-48),(sg*96,-66),(sg*92,-40),(sg*40,-22)];f.part(er,[(er,RM,.6)],lw=lw*.8)
    horn(-1);horn(1);hd=[(-40,-66),(0,-80),(40,-66),(46,-24),(22,46),(0,60),(-22,46),(-46,-24)];f.part(hd,[(hd,RD,0),([(0,-80),(40,-66),(46,-24),(22,46),(0,60)],RM,.6),([(-16,0),(16,0),(22,46),(0,60),(-22,46)],CRM,0)],[[(0,-80),(0,60)]])
    for sg in(-1,1): F(c,poly([(sg*12,-22),(sg*40,-34),(sg*38,-18),(sg*18,-10)]),LBL);F(c,ell(sg*25,-20,5,6),INKS);line_(c,[(sg*8,-26),(sg*44,-40)],7)
    [F(c,ell(sg*8,44,4,3),INKS) for sg in(-1,1)];c.restore()
GN,GM,GX,YL='#7CCB4A','#3E9A48','#1F6A48','#F8D24A'
def lizard(c,q,lw=6.5,t=0):
    q={**dict(at=(0,0),s=1.,face=1,rot=0.,stage=3,jaw=0.,ph=0.),**q};c.save();c.translate(*map(float,q['at']));c.scale(q['s']*q['face'],q['s']);c.rotate(math.degrees(q['rot']));f=Fold(c,lw,q['stage']);P=[(-70,0)]
    for i in range(11): P.append((P[-1][0]-(33-i*.8),24*sin(t*.42-i*.75)*(i+2)/7.))
    for i in range(10,-1,-1): A=strip(P[i],P[i+1],22-i*1.8,21-i*1.8);f.part(A,[(A,GN if i%2 else YL,0),(strip(add(P[i],(0,12)),add(P[i+1],(0,12)),14-i,14-i),GM if i%2 else '#D09A2E',.6)],lw=lw*.85)
    for x,sg,k in((-48,-1,0),(46,-1,1),(-40,1,1),(54,1,0)):
        u=sin(t*.6+k*pi)*18;h=(x+u+18,sg*76);e,g,_=ik((x,sg*18),h,38,38,sg*(1 if x<0 else 1),1.4);A,B_=strip((x,sg*18),e,12,10),strip(e,g,10,8);f.part(A,[(A,GM if sg<0 else GN,0)]);f.part(B_,[(B_,GM if sg<0 else GN,0)],root=[(*e,9)]);T_=[(g[0]-14,g[1]+sg*2),(g[0]-10,g[1]+sg*18),(g[0]+2,g[1]+sg*10),(g[0]+14,g[1]+sg*20),(g[0]+18,g[1]+sg*2),(g[0]+4,g[1]-sg*8)];f.part(T_,[(T_,YL,0)],lw=lw*.8)
    b=[(-84,-14),(-40,-38),(40,-40),(84,-20),(84,20),(40,36),(-40,34),(-84,14)];f.part(b,[(b,GN,0),([(-84,0),(84,0),(84,60),(-84,60)],GM,.7)]+[([(x-20,-40),(x+20,-40),(x,-8)],YL,0) for x in(-44,0,44)],[[(-84,0),(84,0)]])
    j=q['jaw']
    if j: J=[(84,10),(150,22+j*26),(166,16+j*30),(120,2)];f.part(J,[(J,YL,0)])
    h_=[(76,-26),(108,-44),(150,-26),(178,-2),(150,14),(96,26),(76,20)];f.part(h_,[(h_,GN,0),([(76,2),(178,-2),(150,14),(96,26),(76,30)],GM,.6),([(76,-26),(108,-44),(112,-10)],YL,0)],[[(76,2),(178,-2)]]);F(c,ell(124,-26,17,17),INKS);F(c,ell(123,-27,12.5,12.5),LBL);F(c,ell(128,-27,5,7),INKS);c.restore()
def tortoise(c,q,lw=6.5,t=0):
    q={**dict(at=(0,0),s=1.,face=1,rot=0.,stage=3),**q};c.save();c.translate(*map(float,q['at']));c.scale(q['s']*q['face'],q['s']);c.rotate(math.degrees(q['rot']));f=Fold(c,lw,q['stage']);PU,PD,GO='#8A5BC8','#5C3A94','#F4A83A'
    for x in(-74,70): L=[(x-18,40),(x+18,40),(x+22,92),(x-22,92)];f.part(L,[(L,GO,0),([(x+4,30),(x+40,30),(x+40,100),(x+4,100)],'#C87A2A',.6)])
    n=[(104,4),(150,-26),(196,-22),(206,4),(176,24),(120,34)];f.part(n,[(n,GO,0),([(104,14),(206,4),(176,24),(120,34)],'#C87A2A',.6)]);line_(c,[(164,-6),(176,-1),(188,-7)],5.5)
    b=[(-132,40),(-112,-50),(-40,-98),(40,-98),(112,-50),(132,40),(0,62)];f.part(b,[(b,PU,0),([(0,-98),(40,-98),(112,-50),(132,40),(0,62)],PD,.6),([(-46,-52),(0,-76),(46,-52),(46,-6),(0,18),(-46,-6)],GO,0)],[[(-112,-50),(-46,-52)],[(112,-50),(46,-52)],[(-132,40),(-46,-6)],[(132,40),(46,-6)],[(0,-98),(0,-76)],[(0,62),(0,18)]]);c.restore()
# --- when there is no wind
def packet(c,x,y,a=0.,s=1.,kind='gula',lw=5.,bite=0,lump=0.,sx=1.):
    """folded flat. Nobody at home"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*sx,s);f=Fold(c,lw)
    if kind=='gula':
        for sg in(-1,1):
            E=[(sg*18,-52),(sg*34,-92),(sg*60,-86),(sg*62,-46)] if not(bite and sg>0) else [(18,-52),(30,-80),(36,-68),(44,-72),(50,-60),(62,-46)];f.part(E,[(E,BL if sg<0 else BM,0)])
        b=[(-72,-34),(-40,-66),(40,-66),(72,-34),(44,44),(0,86),(-44,44)];f.part(b,[(b,BM,0),([(-72,-34),(-40,-66),(0,-66),(0,86),(-44,44)],BL,0),([(0,10),(72,-34),(44,44),(0,86)],BD,.7)],[[(0,-66),(0,86)],[(-72,-34),(0,10),(72,-34)]])
        if lump: z=ell(4,42,30*lump,25*lump);f.part(z,[(z,BL,0),([(8,0),(60,0),(60,90),(8,90)],BM,.5)],lw=lw*.75)
        F(c,ell(1,-18,37,37),INKS);F(c,ell(0,-20,32,32),LBL);edge(c,ell(0,-20,27,27),2,'#C9473F',.75)
    elif kind=='buck': b=[(0,-92),(66,-10),(0,76),(-66,-10)];f.part(b,[(b,RD,0),([(0,-92),(66,-10),(0,76)],RM,.6),([(-33,33),(0,-10),(33,33),(0,76)],CRM,0)],[[(0,-92),(0,76)],[(-66,-10),(66,-10)]])
    elif kind=='liz':
        b=[(0,-96),(40,-20),(12,40),(16,110),(-16,110),(-12,40),(-40,-20)];f.part(b,[(b,GN,0),([(0,-96),(40,-20),(12,40),(16,110),(0,110)],GM,.6),([(-22,-54),(0,-34),(22,-54),(0,-96)],YL,0)],[[(0,-96),(0,110)]])
        if lump: z=ell(0,4,30*lump,28*lump);f.part(z,[(z,GN,0),([(4,-40),(60,-40),(60,60),(4,60)],GM,.5)],lw=lw*.75)
    else: b=[(-62,-36),(0,-72),(62,-36),(62,36),(0,72),(-62,36)];f.part(b,[(b,'#8A5BC8',0),([(0,-72),(62,-36),(62,36),(0,72)],'#5C3A94',.6),([(-30,-16),(0,-34),(30,-16),(30,16),(0,34),(-30,16)],'#F4A83A',0)])
    c.restore()
def sheet_(c,x,y,a=0.,s=1.,sx=1.,sh=0.,lw=5.,bite=0,creases=True,cl=(BL,BM,BD)):
    """the bag, open: a blue sheet with a white label"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.skew(sh,0);c.scale(s*(sx if abs(sx)>.12 else .12),s);f=Fold(c,lw);b=[(-70,-96),(70,-96),(70,96),(-70,96)] if not bite else [(-70,-96),(30,-96),(34,-82),(46,-84),(48,-68),(60,-70),(70,-56),(70,96),(-70,96)]
    f.part(b,[(b,cl[1],0),([(-70,-96),(0,-96),(0,96),(-70,96)],cl[0],0),([(-70,70),(70,70),(70,96),(-70,96)],cl[2],.5)],[[(0,-96),(0,96)],[(-70,-30),(70,-30)],[(-70,30),(70,30)],[(-70,-96),(70,96)],[(70,-96),(-70,96)]] if creases else [[(-70,70),(70,70)]])
    if cl[0]==BL: F(c,ell(1,2,37,37),INKS);F(c,ell(0,0,32,32),LBL);edge(c,ell(0,0,27,27),2,'#C9473F',.75)
    c.restore()
# ------------------------------------------------------------------ the goat
A0=dict(at=(0.,0.),s=1.,face=1,walk=None,head=(0.,0.),tilt=0.,jaw=0.,cx=0.,px=0.,py=0.,lid=.25,ear=0.,tail=0.)
def goat(c,q,lw=5.2,t=0,load=None):
    q={**A0,**q};G=Gp(c,lw);c.save();c.translate(*map(float,q['at']));c.scale(q['s']*q['face'],q['s']);W1,W2,W3='#B9B6BE','#87839A','#E6E2DC';r=q['walk'];B=blob
    def lg(x,y,fx,fy,back,far): k,e,g=ik((x,y),(fx,fy-10),30,30,1 if back else -1,1.5);G.group([(tube([(x,y),k,e],[13 if back else 11,7,5.5]),W2 if far else W1)],[] if far else [(tube([add((x,y),(5,0)),add(k,(4,0)),add(e,(3,0))],[6,3.4,3]),W2)]);G.group([(poly([(e[0]-7,e[1]-3),(e[0]+7,e[1]-3),(e[0]+12,e[1]+10),(e[0]-8,e[1]+10)]),'#35304A')],lw=lw*.8)
    L=[(-54,0,1),(-40,0,1),(46,0,0),(58,0,0)]
    if r is not None: L=[(-50+22*cos(r+pi),-14*max(0,sin(r+pi)),1),(-44+22*cos(r),-14*max(0,sin(r)),1),(50+22*cos(r+.5),-14*max(0,sin(r+.5)),0),(52+22*cos(r+pi+.5),-14*max(0,sin(r+pi+.5)),0)]
    lg(-46,-66,*L[0][:2],1,1);lg(44,-66,*L[2][:2],0,1);G.group([(B([(-66,-92,0),(-86,-112-q['tail']*10),(-74,-86)]),W1)])
    b=B([(-72,-70),(-66,-104,0),(-10,-100),(46,-108,0),(68,-84),(58,-52,0),(40,-42),(-8,-34),(-54,-46,0)]);G.group([(b,W1)],[(B([(-80,-62,0),(-20,-54),(30,-60),(80,-78,0),(80,-20,0),(-80,-20,0)]),W2),(B([(10,-50,0),(20,-36,0),(28,-48,0),(38,-32,0),(46,-48,0),(80,-20,0),(0,-20,0)]),'#6A6684'),lit(b,3,7,W3,.9)]);lg(-52,-66,*L[1][:2],1,0);lg(50,-66,*L[3][:2],0,0)
    hx,hy=88+q['head'][0],-132+q['head'][1];G.group([(tube([(50,-82),(hx-22,hy+14)],[22,16],False),W1)],[(tube([(62,-70),(hx-8,hy+24)],[13,10],False),W2)],root=[(48,-82,20)]);m=lerpp((50,-82),(hx-22,hy+14),.52);G.group([(tube([add(m,(-12,-12)),add(m,(16,12))],[5,5],False),'#C8553D')],lw=lw*.7);bl=add(m,(22,26+2*sin(t*.4)));G.group([(poly([add(bl,p) for p in((-8,-12),(8,-12),(13,12),(-13,12))]),'#F2C14E')],[(poly([add(bl,p) for p in((3,-14),(14,-14),(14,14),(5,14))]),'#C48E2E')],lw=lw*.7)
    c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));jw,cx=q['jaw'],q['cx']
    for dx,cl in((8,'#5A5266'),(-4,'#7E7488')): G.group([(tube([(dx-12,-22),(dx-24,-48),(dx-46,-62),(dx-64,-56)],[8,7,5,2]),cl)])
    G.group([(B([(6+cx,12,0),(12+cx,28+jw*14),(38+cx,30+jw*18),(50+cx,18+jw*14),(30,8,0)]),W3)]);G.group([(B([(22+cx,28+jw*17,0),(28+cx,54+jw*17+2*sin(t*.3)),(36+cx,30+jw*17,0)]),W3)],lw=lw*.8)
    if load: load(G,46+cx,18+jw*8)
    hd=B([(-26,-14),(-14,-34,0),(12,-34,0),(52,-6),(60,8),(52,22),(20,20,0),(-14,20),(-26,4)]);G.group([(hd,W1)],[(B([(10,-4),(60,-4,0),(70,30,0),(4,30,0)]),W3),lit(hd,3,5,W3,.8)]);G.group([(B([(-18,-16,0),(-50,-14-q['ear']*20),(-54,2-q['ear']*20),(-22,4,0)]),W2)]);E=B([(0,-22,0),(8,-27),(20,-22),(22,-12),(10,-7),(0,-12)]);F(c,E,'#F8D24A');G.clip(E,lambda:(F(c,rrect(4+q['px']*4,-19+q['py']*3,13,5.4,2),INKS),q['lid'] and F(c,poly([(-6,-40),(30,-40),(30,-27+q['lid']*20),(-6,-29+q['lid']*20)]),W2)));edge(c,E,3.4);line_(c,[(-3,-29+q['lid']*20*.9),(24,-26+q['lid']*20)],5);F(c,ell(54,4,3,2.4),INKS);c.restore();c.restore()
def bun(c,x,y,s=1.,a=0.,steam=0.,t=0,bite=0): 
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Gp(c,5.);p=blob([(-58,18),(-60,-8),(-34,-38),(4,-44),(38,-36),(60,-6),(56,20),(0,30)])
    if bite: p=skia.Op(p,ell(58,-14,26,26),skia.PathOp.kDifference_PathOp);p=skia.Op(p,ell(52,18,18,18),skia.PathOp.kDifference_PathOp)
    G.group([(p,'#E8973A')],[(blob([(-70,14,0),(-10,20),(40,-6),(90,-20,0),(90,50,0),(-70,50,0)]),'#BE6424'),(blob([(-44,-16),(-24,-34),(4,-37),(-18,-24)]),'#FFD58A')]);[F(c,ell(xx,yy,4.6,3,aa),'#FFF2CE') for xx,yy,aa in((-20,-24,.3),(4,-28,-.5),(24,-20,.6),(-34,-6,.1),(12,-10,.2),(-8,-10,-.4))]
    if steam: [line_(c,[(dx+7*sin(t*.22+dx+i*.9),-54-i*11-3*sin(t*.2)) for i in range(6)],6,'#FFFFFF',.75*steam) for dx in(-22,4,28)]
    c.restore()
if __name__=='__main__':
    R=[]
    def shot(f,k=1.,cx=960,cy=540,bg='#8FD0E8'):
        S=skia.Surface(1920,1080);c=S.getCanvas();c.clear(col(bg));c.translate(960,540);c.scale(k,k);c.translate(-cx,-cy);f(c);R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    def a(c):
        person(c,'oru',dict(at=(260,900),yaw=.6,nod=-.3,m=ME(16,.6,1.,0,1),wind=.4,hr=(70.,-190.),hl=(-56.,-150.),kr='griff',kl='offen',bl=-1,br=1,brow=.8,**eyes(-.1,.6,-.4)));person(c,'tej',dict(at=(620,900),yaw=-.5,m=ME(9,0,-.2),brow=-.3,**eyes(.2,-.6,.1,.9,.2)));person(c,'duda',dict(at=(930,900),yaw=.4,m=ME(20,.7,1.,0,1),fl=(-40.,0.,0.),fr=(40.,0.,0.),**eyes(0,.4,-.2)));person(c,'papa',dict(at=(1280,900),yaw=.4,nod=.5,**eyes(1.)));person(c,'goro',dict(at=(1680,900),yaw=-.3,m=ME(16,0,.4),**eyes(.3)))
    shot(a);shot(lambda c:(gula(c,dict(at=(420,560),m=(40.,.5,.9),ear=(0.,.9))),buck(c,dict(at=(1000,560),run=.6),t=5),buckfront(c,1560,560,1.2,3)))
    shot(lambda c:(lizard(c,dict(at=(520,300)),t=4),tortoise(c,dict(at=(1100,320))),goat(c,dict(at=(1550,480))),packet(c,200,800),packet(c,400,800,0,1,'buck'),packet(c,600,800,0,1,'liz'),packet(c,800,800,.3,1,'gula',bite=1,lump=1.),sheet_(c,1050,800,.2),sheet_(c,1280,800,-.1,bite=1),bun(c,1500,800,1.6,0,1.),bun(c,1750,800,1.4,bite=1)));shot(lambda c:(person(c,'oru',dict(at=(0,0),yaw=.5,nod=-.2,m=ME(16,.6,1.,0,1),wind=.3,brow=.6,**eyes(0,.5,-.3))),person(c,'tej',dict(at=(230,60),yaw=-.5,m=ME(9,0,-.4),brow=-.2,ang=.5,**{k:v for k,v in eyes(.3,-.6,.1).items() if k!='ang'})),person(c,'oru',dict(at=(-240,0),back=True,wind=.3))),3.2,0,-230)
    cv2.imwrite('/tmp/sky.jpg',np.vstack([np.hstack(R[:2]),np.hstack(R[2:])]),[1,90])
