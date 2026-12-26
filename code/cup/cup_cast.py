"""cup_cast.py: Undercup. Three children, a dog, and the ones below.
Above, everything has a dark line and stands in the sun. Below it's the other way round: the line is light and the rest is night. W(1) above, W(0) below.
(0,0) is the ground between the feet, up is minus. python3 cup_cast.py -> /tmp/cup.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon']
import toon
from toon import *
toon.HA.update(pinz=((.72,.10,.0),.22,(-.42,1.05)),kelle=((.30,.34,.40),.05,(-1.25,.1)),eins=((0.,1.,1.),.02,(-.5,.9)),platt=((.0,.0,.0),.10,(-1.0,.0)))
NIGHT='#241046';CREAM='#FFF0CE';DARK='#2A1626';ORA='#FF8A1F';ORAD='#D9581A';ORAL='#FFB84D'
_W=[1.]
def W_(v): _W[0]=float(v)
def tone(cl,keep=0.):
    v=_W[0]
    return cl if v>=1 else mixc(mixc(cl,NIGHT,.17*(1-keep)),cl,v)
def ink(): return mixc(CREAM,DARK,_W[0])
class Gp(Pic):
    def __init__(s,c,lw=5.): super().__init__(c,lw,(.8,1.2) if _W[0]>.5 else (0,0),ink())
    def group(s,parts,shade=(),lw=None,root=None,ink=None,keep=0.): super().group([(p,tone(q,keep)) for p,q in parts],[(q[0],tone(q[1],keep))+tuple(q[2:]) for q in shade],lw,root,ink)
    def fill(s,p,cl,a=1.,raw=False): s.c.drawPath(p,s.pt(cl if raw else tone(cl),a))
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def edge(c,p,w,cl=None): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl or ink()),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
def line_(c,P,w,cl=None,a=1.): c.drawPath(poly(P,False),skia.Paint(AntiAlias=True,Color=col(cl or ink(),a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def ME(w=16.,o=0.,c=0.,x=0.,tee=0.): return dict(w=float(w),o=float(o),c=float(c),x=float(x),tee=float(tee))
def eyes(l=.0,px=0.,py=0.,pr=1.,a=0.,e=1.,r=None): return dict(lid=(l,l if r is None else r),px=px,py=py,pr=pr,ang=a,eye=e)
# ------------------------------------------------------------------ the children
SP=dict(
 tona=dict(sk='#CC8751',skd='#A8653A',hair='#241A2E',hip=-112.,ch=-178.,hd=-268.,hw=17.,sw=31.,a=(44.,41.),l=(51.,47.),lr=(12.5,11.,9.5),ar=(10.5,9.5,8.5),hs=.78),
 goyo=dict(sk='#DDA269',skd='#B97C49',hair='#3A2230',hip=-84.,ch=-146.,hd=-240.,hw=24.,sw=46.,a=(42.,39.),l=(37.,34.),lr=(15.,13.,11.),ar=(12.,11.,9.5),hs=.82),
 mirna=dict(sk='#C27B48',skd='#9C5A34',hair='#2B1B2E',hip=-52.,ch=-92.,hd=-158.,hw=11.,sw=21.,a=(28.,26.),l=(24.,22.),lr=(9.,8.,7.),ar=(8.,7.5,7.),hs=.60))
K0=dict(at=(0.,0.),face=1,yaw=0.,nod=0.,tilt=0.,pel=None,chest=None,head=None,sq=1.,lid=(0.,0.),px=0.,py=0.,pr=1.,eye=1.,brow=0.,ang=0.,m=ME(),happy=0.,cheek=.5,hl=None,hr=None,kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,lb=False,rb=False,fl=None,fr=None,wind=0.,hat=0.,arms=None,sweat=0.,bub=0.,shoe=True,chew=0.,toes=0.,kn=None,sit=0,s=1.)
def rest(w): s=SP[w];return dict(pel=(0.,s['hip']),chest=(0.,s['ch']),head=(0.,s['hd']),fl=(-s['hw']*.9,0.,0.),fr=(s['hw']*.9,0.,0.),hl=(-s['sw']-12,s['ch']+sum(s['a'])*.86),hr=(s['sw']+12,s['ch']+sum(s['a'])*.86))
def kid(c,who,q,lw=5.,lint=None,t=0,held=None,hand=None):
    s=SP[who];R0=rest(who);q={**K0,**q}
    for k in R0:
        if q[k] is None: q[k]=R0[k]
    G=Gp(c,lw);x0,y0=q['at'];c.save();c.translate(x0,y0);c.scale(q['face']*q['s'],q['s']);px,py=q['pel'];cx,cy=q['chest'];hx,hy=q['head'];ax=atan2(cy-py,cx-px)+pi/2;C=lambda x,y,z=None:add((cx,cy),rot((x,y),ax))+(() if z is None else (0,));V=lambda x,y,z=None:add((px,py),rot((x,y),ax*.5))+(() if z is None else (0,));out={};wd=q['wind'];sk,skd=s['sk'],s['skd'];B=blob
    def leg(sg,F_):
        P=V(sg*s['hw']*.62,4);an=add((F_[0],F_[1]),rot((-2,-13),F_[2]));k,e,g=ik(P,an,*s['l'],(-sg if q['kn'] is None else q['kn']),1.5);lint and lint.bone(t,who+' leg',g,1.38);r=s['lr'];MV=lambda L,**o:move(B(L),F_[0],F_[1],F_[2]);bare=who=='tona' and (sg>0 or not q['shoe'])
        G.group([(tube([P,k,e],r),sk)]+([(MV([(-11,-15,0),(-13,-5),(-9,0,0),(23,0,0),(28,-5),(18,-12),(7,-17,0)]),sk)]+[(move(ell(24+i*1.5,-4-i*2.6*(1+q['toes']*1.6),6.-i*.5,4.2),F_[0],F_[1],F_[2]),sk) for i in range(4)] if bare else []),[(tube([add(P,(6,0)),add(k,(6,0)),add(e,(6,0))],[7,6,5]),skd)])
        if who=='tona' and not bare: G.group([(tube([lerpp(k,e,.55),e],[r[1]+1.5,r[2]+2.5],False),'#F4EEDF'),(MV([(-15,-20,0),(-17,-7),(-13,0,0),(30,0,0),(36,-8),(26,-18),(10,-22,0)]),'#35304A')],[(MV([(-20,-3,0),(40,-3,0),(40,6,0),(-20,6,0)]),'#1F1B30'),(move(ell(14,-16,9,3.4),F_[0],F_[1],F_[2]),'#6C6690')])
        if who=='goyo': G.group([(MV([(-15,-20,0),(-17,-7),(-13,0,0),(30,0,0),(37,-9),(26,-19),(10,-23,0)]),'#3FA7A0')],[(MV([(-20,-5,0),(42,-5,0),(42,6,0),(-20,6,0)]),'#F4EEDF')])
        if who=='mirna': G.group([(MV([(-9,-13,0),(-10,-5),(-8,0,0),(17,0,0),(21,-5),(15,-11),(6,-14,0)]),'#F2C14E')])
    md=q['arms'];md!='only' and (leg(-1,q['fl']),leg(1,q['fr']));S={-1:C(-s['sw']*.82,-14),1:C(s['sw']*.82,-14)}
    SL=dict(tona=('#2FA7A6','#1D7F86'),goyo=('#F2C14E','#D19A33'),mirna=('#E2558F','#B73D74'))[who]
    def arm(sg):
        h,kind,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);P=S[sg];e,w,g=ik(P,h,*s['a'],bd);lint and lint.bone(t,who+' arm',g,1.13);aa=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[sg]=(w,aa);r=s['ar'];d=atan2(w[1]-e[1],w[0]-e[0]);rt=[] if (q['lb'] if sg<0 else q['rb']) else [(P[0]-sg*4,P[1]-2,r[0]+5)]
        G.group([(p,sk) for p in handp(w,aa,kind,s['hs'],-1 if sg>0 else 1)]+[(tube([P,e,w],r),sk)],[(tube([add(e,rot((0,6),d)),add(w,rot((0,6),d))],[5,4]),skd)],root=rt);G.group([(tube([P,lerpp(P,e,.62)],[r[0]+4.5,r[0]+6.5],False),SL[0])],[(tube([add(P,(0,12)),add(lerpp(P,e,.7),(0,11))],[6,7]),SL[1])],root=rt)
    if md=='only': arm(-1);arm(1);hand and hand(G,*out[-1],*out[1]);c.restore();return out
    if md!='no' and q['lb']: arm(-1)
    if md!='no' and q['rb']: arm(1)
    if who=='tona':
        hm=lambda x,y:(px+x+wd*(y+112)*.5,y+min(0,py-s['hip'])*.8+max(0,py-s['hip'])*.8)
        G.group([(B([V(-20,-12,0),V(20,-12,0),hm(33,-76,)+(0,),hm(12,-70),hm(0,-76),hm(-12,-70),hm(-33,-76)+(0,)]),'#D6413C')],[(B([V(6,-20,0),hm(12,-90),hm(16,-60)+(0,),hm(60,-60)+(0,),V(50,-20,0)]),'#A82F3A'),(tube([hm(-36,-82),hm(0,-77),hm(36,-82)],[3.4,3.4,3.4]),'#F2C14E')])
        G.group([(B([V(-22,-4),C(-28,16),C(-31,-14),C(-18,-28),C(18,-28),C(31,-14),C(28,16),V(22,-4),V(0,2)]),SL[0])],[(B([C(12,-34,0),C(18,6),V(12,0),V(10,20,0),V(60,20,0),C(60,-34,0)]),SL[1])]);G.line([V(-21,-8),V(0,-3),V(21,-8)],7,tone('#F2C14E'),(1,1))
    elif who=='goyo':
        G.group([(B([V(-30,-14),V(-28,22,0),V(-4,24,0),V(0,12,0),V(4,24,0),V(28,22,0),V(30,-14)]),'#4C5FA8')],[(B([V(8,-20,0),V(14,30,0),V(40,30,0),V(40,-20,0)]),'#384784')])
        G.group([(B([V(-46,-22),V(-38,8),V(0,16),V(38,8),V(46,-22),V(34,-46),V(-34,-46)]),sk)],[(B([V(18,-50,0),V(28,-10),V(8,20,0),V(60,20,0),V(60,-50,0)]),skd),(ell(*V(3,3),3.6,4.4),skd)])
        G.group([(B([V(-45,-20,0),C(-48,20),C(-44,-14),C(-24,-34),C(24,-34),C(44,-14),C(48,20),V(45,-20,0),V(0,-9)]),SL[0])],[(tube([C(-70,y),C(0,y+7),C(70,y)],[5.6,5.6,5.6]),'#8A4FA0') for y in(-20,-1,18,37)]+[(B([C(18,-40,0),C(28,16),V(20,-8),V(18,20,0),V(80,20,0),C(80,-40,0)]),SL[1],.55)])
    else:
        hm=lambda x,y:(px+x+wd*(y+52)*.5,y+(py-s['hip'])*(.7 if not q['sit'] else 1.))
        if q['sit']: G.group([(B([C(-20,-12),C(-10,-22),C(10,-22),C(20,-12),(px+22,py-14),(px+38,py-8),(px+42,py+12,0),(px+12,py+16),(px-22,py+12),(px-26,py-6)]),SL[0])],[(B([C(8,-26,0),(px+12,py-10),(px+10,py+30,0),(px+60,py+30,0),C(60,-26,0)]),SL[1])])
        else: G.group([(B([C(-20,-12),C(-10,-22),C(10,-22),C(20,-12),hm(24,-50),hm(32,-30,)+(0,),hm(0,-24),hm(-32,-30)+(0,),hm(-24,-50)]),SL[0])],[(B([C(8,-26,0),hm(12,-44),hm(14,-16)+(0,),hm(60,-16)+(0,),C(60,-26,0)]),SL[1])])
        G.group([(B([C(-15,-20),C(0,-10),C(15,-20),C(8,-26),C(-8,-26)]),'#F4EEDF')],lw=lw*.7)
    if held:
        for sg in(-1,1):
            h,a,bd=(q['hl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['ar'],q['br']);e,w,g=ik(S[sg],h,*s['a'],bd);out.setdefault(sg,(w,a if a is not None else atan2(w[1]-e[1],w[0]-e[0])))
        held(G,*out[-1],*out[1])
    # ---------------- the head: big, and most of it is eyes
    def head():
        c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));sq=q['sq'];c.scale(1/sq**.5,sq);yw,nd=q['yaw'],q['nod'];X=yw*24;Y=nd*13;hk=dict(tona=1.,goyo=1.06,mirna=.72)[who];c.scale(hk,hk);h=s['hair']
        if who=='tona':
            b0=(-yw*34-6*(yw>=0)+6,30);sw_=wd*46;P=[(-yw*36-34*(1-abs(yw)),-10),(-yw*66-54*(1-abs(yw))+sw_*.4,30),(-yw*66-60*(1-abs(yw))+sw_,74+4*sin(t*.2)),(-yw*60-52*(1-abs(yw))+sw_*1.5,114-abs(sw_)*.5)];G.group([(tube(P,[17,15,12,8]),h)],[(tube([add(p,(7,0)) for p in P],[4,4,4,3]),'#4A3A5C')]);k=P[2];G.group([(tube([add(k,(-11,8)),add(k,(11,8))],[6,6]),'#E8483F'),(ell(k[0]-13,k[1]+16,9,6,.6),'#E8483F'),(ell(k[0]+13,k[1]+16,9,6,-.6),'#E8483F')],lw=lw*.8)
        if who=='mirna':
            for sg in(-1,1): ex=sg*58-yw*14;G.group([(B([(ex-sg*8,-34),(ex+sg*22,-44),(ex+sg*34,-14),(ex+sg*22,16+3*sin(t*.2)),(ex+sg*4,-6)]),h)]);G.group([(ell(ex-sg*4,-32,9,9),'#F2C14E')],lw=lw*.8)
        hd=dict(tona=[(-57,-6),(-50,-46),(0,-64),(50,-46),(57,-6),(50,28),(26,54),(0,62),(-26,54),(-50,28)],goyo=[(-60,-8),(-50,-48),(0,-62),(50,-48),(60,-8),(66,26),(44,52),(0,59),(-44,52),(-66,26)],mirna=[(-64,2),(-54,-42),(0,-60),(54,-42),(64,2),(54,36),(24,52),(0,54),(-24,52),(-54,36)])[who];hp_=B(hd)
        G.group([(move(ell(0,0,12*(1-.4*max(0,sg*yw)),15),sg*60-yw*13,6-Y*.4),sk) for sg in(-1,1)]);G.group([(hp_,sk)],[(B([(34+X*.4,-90,0),(40+X*.4,0),(26,40),(-6,66,0),(90,66,0),(90,-90,0)]),skd)])
        fx=X*1.1
        if q['cheek']: [G.fill(ell(fx+sg*39,24+Y,10,6.5),'#E8654F',.42*q['cheek']) for sg in(-1,1)]
        ew,eh,gap=dict(tona=(19.,23.,20.),goyo=(17.,20.,19.),mirna=(21.,22.,23.))[who]
        for i,sg in enumerate((-1,1)):
            ex=fx+sg*gap*(1-.12*abs(yw));ey=-3+Y;a,b=ew*(1-.14*max(0,sg*yw))*q['eye'],eh*q['eye'];E=ell(ex,ey,a,b);L=q['lid'][i];g=q['ang']*sg
            if L>=.96: hp=q['happy'];G.line([(ex-a*.85,ey+4+hp*3),(ex,ey+(9 if not hp else -9)),(ex+a*.85,ey+4+hp*3)],6.,DARK if _W[0]>.5 else CREAM,(.6,.6));continue
            F(c,E,'#FFFDF6')
            def in_():
                r=7.4*q['pr'];u,v=ex+q['px']*(a-r*.8),ey+q['py']*(b-r*.8);F(c,ell(u,v,r,r*1.15),'#20131F');F(c,ell(u+r*.3,v-r*.4,r*.34,r*.34),'#FFFDF6')
                if L>-.9 and (L>.02 or g): yy=ey-b+L*2*b;F(c,poly([(ex-40,ey-70),(ex+40,ey-70),(ex+40,yy-g*17),(ex-40,yy+g*17)]),tone(skd));line_(c,[(ex-a-5,yy+g*17*(a+5)/40),(ex+a+5,yy-g*17*(a+5)/40)],4.6)
            G.clip(E,in_);edge(c,E,lw*.72)
        # nose, mouth
        nx,ny=fx*1.5,20+Y*1.25;G.group([(ell(nx,ny,*dict(tona=(7,5.5),goyo=(12,9.5),mirna=(5.5,4.5))[who]),mixc(sk,'#E2674A',.28))],lw=lw*.62)
        m=q['m'];mx,my=fx*1.08+m['x']*9,38+Y*.9;w,o,cv=m['w'],m['o'],m['c'];ck=q['chew']
        if ck: mx+=3*sin(t*.55);my+=2*sin(t*1.1)
        if o<.06: G.line([(mx-w,my-cv*6),(mx-w*.5,my+cv*2),(mx,my+cv*4),(mx+w*.5,my+cv*2),(mx+w,my-cv*6)],5.,DARK if _W[0]>.5 else CREAM,(.5,.5))
        else:
            h_=22*o;mp=B([(mx-w,my-cv*6),(mx,my-3-cv*1.5),(mx+w,my-cv*6),(mx+w*.72,my+h_*.7),(mx,my+h_),(mx-w*.72,my+h_*.7)]);G.group([(mp,'#5B1830')],[(ell(mx,my+h_+3,w*.7,h_*.42),'#F0707A')]+([(poly([(mx-60,my-16),(mx+60,my-16),(mx+60,my-1+6*m['tee']),(mx-60,my-1+6*m['tee'])]),'#FFFDF6')] if m['tee'] else []),lw=lw*.66)
        if q['bub']>.02: r=66*q['bub'];G.group([(ell(mx+2,my+r*.72,r,r*.94),'#FF9CC4')],[(ell(mx+r*.45,my+r*1.05,r*.9,r*.9),'#F0709F',.55),(ell(mx-r*.38,my+r*.36,r*.20,r*.28,.5),'#FFE3EF')],lw=lw*.8,keep=.8)
        # hair in front
        hc=[(B([(-60,10,0),(-66,-34),(-40,-76),(4,-86),(48,-70),(66,-26),(60,10,0),(53,-18),(38,-40),(8,-52,0),(-18,-36),(-44,-26),(-54,-10)]),h)] if who=='tona' else [(B([(-62,-6,0),(-62,-46),(-34,-72),(-6,-74),(4,-94+q['hat']*-14),(20,-92,0),(18,-74),(48,-60),(63,-24),(62,-6,0),(48,-30),(-48,-30)]),h)] if who=='goyo' else [(B([(-66,4,0),(-62,-40),(-28,-66),(0,-68),(28,-66),(62,-40),(66,4,0),(44,-26),(6,-40,0),(0,-52,0),(-6,-40,0),(-44,-26)]),h)]
        G.group([(move(p,X*.25,0),q_) for p,q_ in hc],[(tube([(-34+X*.3,-58),(-10+X*.3,-66),(20+X*.3,-62)],[3.4,4.6,3.4]),'#5A4A6E')])
        for i,sg in enumerate((-1,1)): ex=fx+sg*gap;g=q['ang']*sg;bw=q['brow'][i] if isinstance(q['brow'],(tuple,list)) else q['brow'];yb=-33+Y-bw*7;G.line([(ex-15,yb+g*9+3),(ex,yb-2),(ex+15,yb-g*9+3)],7.6 if who!='mirna' else 6,h if _W[0]>.5 else CREAM,(.55,.55))
        if q['sweat']: u=q['sweat'];G.group([(B([(56,-30+u*30,0),(64,-13+u*30),(56,-4+u*30),(48,-13+u*30)]),'#BFE6F2')],lw=lw*.6)
        c.restore()
    head()
    if md!='no':
        if not q['lb']: arm(-1)
        if not q['rb']: arm(1)
    if hand and len(out)==2: hand(G,*out[-1],*out[1])
    c.restore();return out
def lerpp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def ball(c,x,y,r=34.,a=0.,sx=1.,sy=1.,d=0.,lw=5.,glow=0.):
    """the orange one. sx, sy squeeze it along d. a knot with three loops, so nobody can say it isn't hers"""
    c.save();c.translate(x,y)
    if glow: F(c,ell(0,0,r*1.7,r*1.7),ORAL,.16*glow);F(c,ell(0,0,r*1.35,r*1.35),ORAL,.22*glow)
    c.rotate(math.degrees(d));c.scale(sx,sy);c.rotate(math.degrees(a-d));G=Pic(c,lw,(.8,1.2) if _W[0]>.5 else (0,0),ink());e=ell(0,0,r,r);G.group([(e,ORA)],[(move(ell(r*.34,r*.38,r,r),0,0,-a),ORAD),(tube([(-r*1.1,-r*.1),(0,r*.14),(r*1.1,-r*.1)],[r*.075]*3),'#B8431A'),(tube([(-r*.1,-r*1.1),(r*.12,0),(-r*.1,r*1.1)],[r*.075]*3),'#B8431A'),(move(ell(-r*.40,-r*.46,r*.22,r*.13,-.6),0,0,-a),'#FFE2B0')]);[c.drawPath(ell(r*.05+cos(k)*r*.17,r*.05+sin(k)*r*.17,r*.12,r*.12),skia.Paint(AntiAlias=True,Color=col('#FFF3D8'),Style=skia.Paint.kStroke_Style,StrokeWidth=r*.07)) for k in(-pi/2,pi/6,5*pi/6)];c.restore()
def ice(c,x,y,a=0.,u=1.,s=1.,lw=4.,drip=0.):
    """u: how much of it is left"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Gp(c,lw/s);G.group([(rrect(-4,-22,8,34,3),'#E8C68A')]);h=lerp(16,62,u);G.group([(blob([(-17,-22,0),(-18,-22-h*.7),(-8,-22-h),(8,-22-h),(18,-22-h*.7),(17,-22,0)]),ORA)],[(blob([(6,-100,0),(8,-20,0),(40,-20,0),(40,-100,0)]),ORAD),(rrect(-9,-14-h,5,h*.6,2),ORAL)],keep=.8);drip and G.group([(blob([(-4,-22+drip*4,0),(4,-14+drip*16),(-4,-7+drip*18),(-11,-14+drip*16)]),ORA)],lw=lw*.6,keep=.8);c.restore()
def shoe(c,x,y,a=0.,s=1.,lw=4.6): c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Gp(c,lw/s);G.group([(blob([(-15,-20,0),(-17,-7),(-13,0,0),(30,0,0),(36,-8),(26,-18),(10,-22,0)]),'#35304A')],[(blob([(-20,-3,0),(40,-3,0),(40,6,0),(-20,6,0)]),'#1F1B30'),(ell(14,-16,9,3.4),'#6C6690'),(ell(-3,-20,11,3.5),'#17131F')]);c.restore()
# ------------------------------------------------------------------ the dog
D0=dict(at=(0.,0.),face=1,run=None,sit=0.,head=(0.,0.),tilt=0.,jaw=0.,tongue=0.,px=0.,py=0.,pr=1.,lid=0.,ear=0.,tail=0.,brow=0.,love=0.,arch=0.,load=0,happy=0,s=1.,dig=None,sq=1.)
DG,DGD,DGL='#C9A36E','#9C7550','#EBD3A4'
def dog(c,q,lw=5.,t=0,load=None):
    """run: phase of the gallop. sit 0..1. load(G,x,y): what he has in his mouth"""
    q={**D0,**q};G=Gp(c,lw);c.save();c.translate(*map(float,q['at']));c.scale(q['face']*q['s'],q['s']);si=q['sit'];r=q['run'];ar=q['arch']
    hipx,hipy=-44.,lerp(-62.,-30.,si);shx,shy=lerp(38.,30.,si),lerp(-66.,-80.,si);bob=0.
    if r is not None: bob=6*sin(r*2);hipy+=bob;shy-=bob
    def lg(x,y,fx,fy,back,cl): k,e,g=ik((x,y),(fx,fy-7),30,30 if not back else 32,(1 if back else -1),1.6);G.group([(tube([(x,y),k,e],[13 if back else 10,8,7]),cl),(blob([(e[0]-7,e[1]-4),(e[0]-6,e[1]+7,0),(e[0]+13,e[1]+7,0),(e[0]+12,e[1]-1),(e[0]+3,e[1]-6)]),cl)])
    if r is not None: L=[(hipx+34*cos(r+.5),-18*max(0,sin(r+.5)),1),(hipx+10+34*cos(r),-18*max(0,sin(r)),1),(shx+36*cos(r+2.6),-20*max(0,sin(r+2.6)),0),(shx-6+36*cos(r+3.1),-20*max(0,sin(r+3.1)),0)]
    else: L=[(lerp(hipx-8,hipx+26,si),0,1),(lerp(hipx+12,hipx+44,si),0,1),(shx+2,0,0),(shx-14,0,0)]
    if q['dig'] is not None: d=q['dig'];L[2]=(shx+20+14*cos(d),-6-16*max(0,sin(d)),0);L[3]=(shx+12-14*cos(d),-6-16*max(0,-sin(d)),0)
    far,near=(L[0],L[2]),(L[1],L[3]);[lg(hipx+6 if b else shx-2,(hipy if b else shy)+8,x,y,b,DGD) for x,y,b in far]
    tw=q['tail'];tb=(hipx-14,hipy-8);T=[tb,(tb[0]-22,tb[1]-22+6*tw),(tb[0]-30+14*tw,tb[1]-50),(tb[0]-18+22*tw,tb[1]-72)];G.group([(tube(T,[8,8.5,8,5]),DG)],[(tube(T[2:],[7,5]),DGL)])
    G.group([(blob([(hipx-22,hipy),(hipx-8,hipy-24),((hipx+shx)/2,(hipy+shy)/2-22-ar*12),(shx+4,shy-24),(shx+24,shy-4),(shx+10,shy+20),((hipx+shx)/2,(hipy+shy)/2+16-ar*8),(hipx-6,hipy+22)]),DG)],[(blob([(hipx-20,hipy+12),((hipx+shx)/2,(hipy+shy)/2+8-ar*8),(shx+30,shy+8),(shx+20,shy+40,0),(hipx-20,hipy+44,0)]),DGL),(ell((hipx+shx)/2-8,(hipy+shy)/2-20-ar*12,15,8),DGD)]);[lg(hipx+4 if b else shx,(hipy if b else shy)+8,x,y,b,DG) for x,y,b in near]
    hx,hy=shx+26+q['head'][0],shy-40+q['head'][1];c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));c.scale(1/q['sq']**.5,q['sq']);e_=q['ear'];jw=q['jaw']
    G.group([(tube([(-14,14),(-30,38)],[20,17]),DG)],lw=0) if False else None
    G.group([(blob([(-8,-26,0),(-26,-36-e_*20),(-40,-10-e_*30),(-30,14-e_*34),(-14,-6)]),DGD)])
    G.group([(blob([(2,10,0),(18,20+jw*16),(48,14+jw*24),(52,8+jw*20),(20,6,0)]),'#7A2B3C' if jw>.1 else DG)]+([(blob([(4,12,0),(20,24+jw*17),(50,18+jw*26),(48,24+jw*25),(16,30+jw*15),(-2,20)]),DGL)] if jw>.1 else []),[(ell(26,16+jw*12,16,6),'#F0707A')] if jw>.1 else [])
    if q['tongue']: u=q['tongue'];G.group([(tube([(34,14+jw*12),(40,24+jw*14),(38+3*sin(t*.5),24+jw*14+22*u)],[7,8,8]),'#F0707A')],lw=lw*.75)
    if load: load(G,34,12+jw*4)
    G.group([(blob([(-28,-4),(-16,-32),(10,-36),(26,-20),(50,-12),(60,0),(52,12),(22,14),(-4,24),(-24,16)]),DG)],[(blob([(18,-14),(48,-12),(62,0),(54,16),(20,18),(8,4)]),DGL),(ell(-6,-20,17,14),DGD,.8)]);G.group([(ell(57,-7,9,7),'#2A1626')],[(ell(54,-10,3,2),'#8A6A7A')],lw=lw*.6)
    for i,ex in enumerate((2,23)):
        ey=-20;a,b=(11,13) if i==0 else (9.5,12);a,b=(a+7*q['love'],b+7*q['love']);ex+=(-5 if i==0 else 9)*q['love'];E=ell(ex,ey,a,b)
        if q['happy']: G.line([(ex-8,ey+3),(ex,ey-7),(ex+8,ey+3)],5,DARK if _W[0]>.5 else CREAM,(.6,.6));continue
        if q['lid']>=.95: G.line([(ex-8,ey),(ex,ey+5),(ex+8,ey)],5,DARK if _W[0]>.5 else CREAM,(.6,.6));continue
        F(c,E,'#FFFDF6')
        def in_():
            if q['love']: u=q['love'];c.save();c.translate(ex,ey);c.rotate(-24);bone(c,(-9*u,0),(9*u,0),5.2*u,'#E8483F',0);c.restore()
            else: F(c,ell(ex+q['px']*5,ey+q['py']*6,5*q['pr'],5.8*q['pr']),'#20131F');F(c,ell(ex+q['px']*5+1.6,ey+q['py']*6-2,1.7,1.7),'#FFFDF6')
            q['lid']>.02 and F(c,rrect(ex-20,ey-40,40,40-b+q['lid']*2*b,0),tone(DGD))
        G.clip(E,in_);edge(c,E,lw*.66)
    G.group([(blob([(-14,-30,0),(-20,-48-e_*18),(-4,-54-e_*24),(10,-30,0)]),DGD)])
    c.restore();c.restore();return hx,hy
# ------------------------------------------------------------------ the ones below: every bone can go for a walk by itself
BO,BOD,BOL='#FFF0CE','#D9B98E','#FFFBEE';SKI='#1B0C33'
def bone(c,a,b,w=8.,cl=BO,lw=3.4,sh=True):
    """a long bone with two knobs at each end"""
    d=atan2(b[1]-a[1],b[0]-a[0]);n=(-sin(d),cos(d));P=[(tube([a,b],[w*.62,w*.62],False),cl)]
    for p,s in((a,-1),(b,1)):
        for k in(-1,1): P.append((ell(p[0]+n[0]*w*.62*k+cos(d)*s*w*.2,p[1]+n[1]*w*.62*k+sin(d)*s*w*.2,w*.82,w*.82),cl))
    G=Pic(c,lw,(0,0),SKI);G.group(P,[(tube([add(a,(n[0]*w*.5,n[1]*w*.5)),add(b,(n[0]*w*.5,n[1]*w*.5))],[w*.32,w*.32],False),BOD)] if sh and cl==BO else [])
def bhand(c,w,a,kind='offen',s=1.,lw=3.,fl=1):
    G=Pic(c,lw,(0,0),SKI);cu,sp,th=toon.HA[kind];P=[(ell(*polar(w,a,13*s),12*s,10*s,a),BO)]
    for i,cc in enumerate(cu):
        k=i-1;b=add(polar(w,a,22*s),(-sin(a)*k*8.5*s*fl,cos(a)*k*8.5*s*fl));g=a+k*sp*fl;m=polar(b,g+cc*fl,13*s*(1-.2*cc));e=polar(m,g+cc*2.3*fl,12*s*(1-.2*cc));P+=[(tube([b,m],[3.6*s,3.4*s],False),BO),(ell(*m,4.6*s,4.6*s),BO),(tube([m,e],[3.4*s,3.*s],False),BO)]
    b=add(polar(w,a,8*s),(sin(a)*9*s*fl,-cos(a)*9*s*fl));g=a+th[0]*fl;m=polar(b,g,12*s);e=polar(m,g+th[1]*1.6*fl,10*s);P+=[(tube([b,m,e],[3.8*s,3.6*s,3.2*s]),BO)];G.group(P)
def skull(c,x,y,a=0.,s=1.,jaw=0.,px=0.,py=0.,gl=ORAL,lid=0.,yaw=0.,brow=0.,ang=0.,kind=0,lw=4.,hat=None,sad=0.,happy=0,tee=1):
    """gl: colour of the light in its eyes. kind: the shape of the head"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Pic(c,lw/s**.5,(0,0),SKI);X=yaw*13;W=(1.,1.16,.90)[kind];H_=(1.,.88,1.14)[kind]
    j=jaw*24;G.group([(blob([(-24*W,24*H_,0),(-22*W,42*H_+j),(-8,50*H_+j),(8,50*H_+j),(22*W,42*H_+j),(24*W,24*H_,0)]),BO)],[(blob([(8,20,0),(8,60+j,0),(50,60+j,0),(50,20,0)]),BOD)]);tee and jaw>.05 and F(c,blob([(-17*W+X*.6,25*H_,0),(-16*W+X*.6,30*H_+j*.86),(0+X*.6,33*H_+j*.9),(16*W+X*.6,30*H_+j*.86),(17*W+X*.6,25*H_,0)]),SKI)
    G.group([(blob([(-42*W,-8),(-34*W,-40*H_),(0,-52*H_),(34*W,-40*H_),(42*W,-8),(36*W,14),(25*W,24*H_,0),(24*W,31*H_,0),(-24*W,31*H_,0),(-25*W,24*H_,0),(-36*W,14)]),BO)],[(blob([(20+X*.4,-60,0),(26*W+X*.4,-6),(14,40,0),(70,40,0),(70,-60,0)]),BOD)])
    for i,sg in enumerate((-1,1)):
        ex,ey=X+sg*17*W,-6;e=blob([(ex-13*W,ey-2+sad*sg*-4),(ex-4,ey-14),(ex+9,ey-12),(ex+13*W,ey+2+sad*sg*-4),(ex+6,ey+13),(ex-8,ey+12)]);F(c,e,SKI)
        if happy: line_(c,[(ex-8,ey+5),(ex,ey-5),(ex+8,ey+5)],4.6,gl)
        elif lid<.95:
            c.save();c.clipPath(e,True);F(c,ell(ex+px*6,ey+py*6,7.5,7.5),gl,.35);F(c,ell(ex+px*6,ey+py*6,4.6,4.6),gl);F(c,ell(ex+px*6-1.2,ey+py*6-1.4,1.7,1.7),'#FFFFFF');(lid>.02 or ang) and F(c,poly([(ex-20,ey-30),(ex+20,ey-30),(ex+20,ey-14+lid*28-ang*sg*8),(ex-20,ey-14+lid*28+ang*sg*8)]),BOD);c.restore()
        else: line_(c,[(ex-8,ey+1),(ex+8,ey+1)],3.4,gl)
    F(c,blob([(X*1.3-5,14,0),(X*1.3,6),(X*1.3+5,14,0)]),SKI)
    for i in range(-2,3): xx=X*.7+i*8*W;line_(c,[(xx,22*H_),(xx,30*H_)],2.4,SKI)
    line_(c,[(X*.7-20*W,26*H_),(X*.7+20*W,26*H_)],1.6,SKI) if jaw<=.05 else None
    if hat: hat(c,G,X,W,H_)
    c.restore()
def cap(cl,cd): return lambda c,G,X,W,H_:G.group([(blob([(-36*W,-26*H_,0),(-32*W,-50*H_),(0,-62*H_),(32*W,-50*H_),(36*W,-26*H_,0)]),cl),(blob([(X*.6+4,-28*H_,0),(X+44,-34*H_),(X+52,-26*H_),(X+30,-22*H_)]),cd)])
def feather(cl): return lambda c,G,X,W,H_:(G.group([(blob([(-34*W,-34*H_,0),(-46,-78),(-28,-96),(-16,-46*H_,0)]),cl),(blob([(-16,-46*H_,0),(-14,-104),(6,-112),(10,-50*H_,0)]),ORA),(blob([(10,-48*H_,0),(26,-98),(44,-82),(32*W,-36*H_,0)]),cl)]),G.group([(tube([(-38*W,-30*H_),(0,-42*H_),(38*W,-30*H_)],[7,8,7]),'#2BC4B6')]))
def flowers(c,G,X,W,H_): [G.group([(ell(x+cos(k*pi/3)*11,y+sin(k*pi/3)*11,9,9),cl) for k in range(6)]+[(ell(x,y,7,7),'#FFF0CE')]) for x,y,cl in((-28*W,-42*H_,'#E0418C'),(26*W,-44*H_,'#E0418C'),(0,-56*H_,ORA))]
SKS=dict(
 lang=dict(h=1.18,rib=30.,kind=2,sock='#2BC4B6',hat=feather('#E0418C'),gl='#7CF0E0'),
 kurz=dict(h=.74,rib=36.,kind=1,sock='#E0418C',hat=cap('#2BC4B6','#1C8F88'),gl='#FF9CC4'),
 dame=dict(h=1.05,rib=30.,kind=0,sock='#F7A325',hat=flowers,gl=ORAL),
 tor=dict(h=1.55,rib=58.,kind=1,sock='#8A4FD6',hat=cap('#8A4FD6','#5E2FA0'),gl='#C79CFF'))
S0=dict(at=(0.,0.),face=1,pel=None,chest=None,head=None,hl=None,hr=None,al=None,ar=None,kl='ruhe',kr='ruhe',bl=1,br=-1,fl=None,fr=None,tilt=0.,yaw=0.,jaw=0.,px=0.,py=0.,lid=0.,ang=0.,sad=0.,happy=0,no=(),s=1.,kn=None,hs=1.)
def srest(n): h=SKS[n]['h'];r=SKS[n]['rib'];return dict(pel=(0.,-132*h),chest=(0.,-212*h),head=(0.,-306*h),fl=(-18*h,0.,0.),fr=(18*h,0.,0.),hl=(-r-26,-134*h),hr=(r+26,-134*h))
def skel(c,n,q,lw=3.6,lint=None,t=0):
    """no: parts that have gone: 'al','ar','ll','lr','head'"""
    S=SKS[n];h=S['h'];R0=srest(n);q={**S0,**q}
    for k in R0:
        if q[k] is None: q[k]=R0[k]
    c.save();c.translate(*map(float,q['at']));c.scale(q['face']*q['s'],q['s']);G=Pic(c,lw,(0,0),SKI);px,py=q['pel'];cx,cy=q['chest'];hx,hy=q['head'];ax=atan2(cy-py,cx-px)+pi/2;C=lambda x,y:add((cx,cy),rot((x,y),ax));rb=S['rib'];out={};bw=8.5*h**.5*(1.25 if n=='tor' else 1.)
    def leg(sg):
        if ('ll' if sg<0 else 'lr') in q['no']: return
        F_=q['fl'] if sg<0 else q['fr'];P=(px+sg*15*h,py+4);an=add((F_[0],F_[1]),rot((-2,-12),F_[2]));k,e,g=ik(P,an,64*h,62*h,(-sg if q['kn'] is None else q['kn']),1.4);bone(c,P,k,bw,lw=lw*.9);bone(c,k,e,bw*.9,lw=lw*.9);m=lerpp(k,e,.50);G.group([(tube([m,e],[bw*1.35,bw*1.45],False),S['sock'])],[(tube([lerpp(m,e,.25),lerpp(m,e,.42)],[bw*1.6,bw*1.6],False,(0,0)),'#FFF0CE'),(tube([lerpp(m,e,.65),lerpp(m,e,.82)],[bw*1.6,bw*1.6],False,(0,0)),'#FFF0CE')]);G.group([(move(blob([(-13,-14,0),(-15,-5),(-12,0,0),(26,0,0),(32,-7),(22,-14),(8,-17,0)]),F_[0],F_[1],F_[2],s=h**.6),'#2E1A55')],[(move(blob([(-20,-3,0),(40,-3,0),(40,6,0),(-20,6,0)]),F_[0],F_[1],F_[2],s=h**.6),S['sock'])])
    def arm(sg):
        if ('al' if sg<0 else 'ar') in q['no']: return
        hd_,kd,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);P=C(sg*(rb-2),-26*h);e,w,g=ik(P,hd_,52*h,50*h,bd);lint and lint.bone(t,n+' arm',g,1.13);aa=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[sg]=(w,aa);bone(c,P,e,bw*.86,lw=lw*.9);bone(c,e,w,bw*.78,lw=lw*.9);bhand(c,w,aa,kd,q['hs']*(1. if n!='tor' else 1.5)*h**.4,lw*.8,-1 if sg>0 else 1)
    leg(-1);leg(1)
    if 'body' not in q['no']:
        for i in range(5): u=i/4.;p=lerpp((px,py),(cx,cy),u*.8);G.group([(rrect(p[0]-7*h,p[1]-5*h,14*h,10*h,4),BO)],lw=lw*.8)
        G.group([(blob([(px-22*h,py-14*h),(px-26*h,py+4*h),(px-10*h,py+14*h),(px,py+6*h,0),(px+10*h,py+14*h),(px+26*h,py+4*h),(px+22*h,py-14*h),(px,py-6*h)]),BO)],[(ell(px-12*h,py-1*h,5*h,5*h),SKI),(ell(px+12*h,py-1*h,5*h,5*h),SKI)])
        F(c,blob([C(-rb*.86,-34*h),C(rb*.86,-34*h),C(rb*.80,20*h),C(0,30*h),C(-rb*.80,20*h)]),SKI,.85)
        G.group([(tube([C(-rb*k_,y*h),C(-rb*k_*.55,(y+9)*h),C(0,(y+5)*h),C(rb*k_*.55,(y+9)*h),C(rb*k_,y*h)],[4.6*h**.6]*5),BO) for y,k_ in((-26,.96),(-10,1.),(6,.92),(20,.70))]+[(tube([C(0,-32*h),C(0,24*h)],[5.5*h,4.5*h]),BO),(tube([C(-rb,-32*h),C(0,-38*h),C(rb,-32*h)],[5.5,5,5.5]),BO)])
        G.group([(tube([C(0,-34*h),lerpp(C(0,-34*h),(hx,hy),.62)],[6.5*h,6*h],False),BO)],lw=lw*.8)
    ho=1.+.0*h
    if 'head' not in q['no']: skull(c,hx,hy,q['tilt'],(1. if n!='tor' else 1.42)*(1. if n!='kurz' else 1.02),q['jaw'],q['px'],q['py'],S['gl'],q['lid'],q['yaw'],0.,q['ang'],S['kind'],lw*1.05,S['hat'],q['sad'],q['happy'])
    arm(-1);arm(1);c.restore();return out
def oldball(c,x,y,a=0.,s=1.,lid=.45,px=0.,py=0.,jaw=0.,happy=0,sad=0.,lw=4.):
    """the skull they have played with for three thousand years. It has had enough"""
    skull(c,x,y,a,s*.86,jaw,px,py,'#FFF0CE',lid,0.,0.,0.,1,lw,None,sad,happy)
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*.86,s*.86);line_(c,[(24,-44),(14,-30),(20,-22),(8,-14)],3.,SKI);G=Pic(c,3,(0,0),SKI);G.group([(move(rrect(-34,-32,26,10,4),0,0,-.5,o=(-21,-27)),'#E8A06A'),(move(rrect(-26,-40,10,26,4),0,0,-.5,o=(-21,-27)),'#E8A06A')],lw=2.4);c.restore()
if __name__=='__main__':
    S=skia.Surface(3200,2000);c=S.getCanvas();W_(1.);F(c,rrect(0,0,3200,1000,0),'#F2D9A6');F(c,rrect(0,1000,3200,1000,0),'#1A0B33')
    for row,(L,y) in enumerate(((1.,900.),(0.,1900.))):
        W_(L);kid(c,'tona',dict(at=(200.,y)));kid(c,'goyo',dict(at=(460.,y),bub=.5,m=ME(9)));kid(c,'mirna',dict(at=(690.,y)))
        kid(c,'tona',dict(at=(960.,y),yaw=.7,pel=(6.,-108.),chest=(20.,-172.),head=(34.,-258.),hl=(-50.,-150.),hr=(80.,-190.),kl='faust',kr='faust',fl=(-70.,-34.,.9),fr=(50.,0.,0.),wind=-.8,m=ME(20,.7,1.,0,1),**eyes(.1,.5,0.,1.,.5)))
        dog(c,dict(at=(1260.,y)));dog(c,dict(at=(1500.,y),run=1.,jaw=.8,tongue=1.,ear=.8,tail=.5));dog(c,dict(at=(1720.,y),sit=1.,love=1.));ball(c,1870,y-36);ice(c,1960,y-20);shoe(c,2030,y)
        kid(c,'goyo',dict(at=(2230.,y),yaw=-.5,m=ME(22,.8,-1.,0,1),hl=(-90.,-230.),hr=(90.,-230.),kl='offen',kr='offen',bl=-1,br=1,**eyes(0.,-.4,0.,.6)));kid(c,'mirna',dict(at=(2460.,y),yaw=-.4,hl=(-52.,-104.),kl='platt',al=pi,m=ME(8,0,-.4),**eyes(.4,-.5,0.)))
    W_(0.);y=1420.
    for i,n in enumerate(('lang','kurz','dame','tor')): skel(c,n,dict(at=(260.+i*300,y)))
    skel(c,'lang',dict(at=(1500.,y),yaw=.6,jaw=1.,hl=(-100.,-320.),hr=(110.,-330.),bl=-1,br=1,kl='offen',kr='offen',no=('ll',)));skel(c,'tor',dict(at=(1960.,y),no=('al','ar'),jaw=.5,px=.4));oldball(c,2260,y-40);bone(c,(2350,y-80),(2470,y-40),13);bhand(c,(2560,y-60),-1.4,'offen',1.6)
    im=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];cv2.imwrite('/tmp/cup.jpg',cv2.resize(im,(2400,1500),interpolation=cv2.INTER_AREA),[1,92])
