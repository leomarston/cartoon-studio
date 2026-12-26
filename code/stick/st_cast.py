"""st_cast.py: Stickup. A girl with ten stickers. Whatever she sticks one on can do what the animal can. If she hits it.
Thick black outside, thin colour inside, one hard shadow from the right. (0,0) is the ground between the feet, up is minus. python3 st_cast.py -> /tmp/st.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon']
import toon,random
from toon import *
toon.HA.update(halt=((.95,.55,.45),.05,(-.9,.7)),zeig=((.0,1.35,1.45),.04,(-.3,1.1)),fing=((.25,1.3,1.4),.05,(-.25,.55)),weit=((.05,.05,.05),.34,(-1.15,.1)))
B,E_,T=blob,ell,tube
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def edge(c,p,w=5.,cl=INK,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
def ln(c,P,w=4.,cl=INK,a=1.,sm=False): c.drawPath(poly(P,False) if not sm else blob(P,False),skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def lerpp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def inter(a,b): return skia.Op(a,b,skia.PathOp.kIntersect_PathOp) or skia.Path()
SK,SKD,SKL='#E9AE7E','#C27F58','#F7CDA2';HA0,HA1,HAL='#1F2A4A','#141B33','#3E5487';JA,JAD,JAL='#FF7A2F','#CF4E1D','#FFA25E';CR,CRD='#FFF1DC','#DCC2A6';MI,MID='#3FE0B0','#1FA88A';BK,BKD='#2B2C44','#1C1C30'
MO=dict(w=15.,o=0.,c=.2,x=0.,t=1.)
def mo(w=15.,o=0.,c=0.,x=0.,t=1.): return dict(w=float(w),o=float(o),c=float(c),x=float(x),t=float(t))
K0=dict(at=(0.,0.),face=1,s=1.,yaw=.35,nod=0.,tilt=0.,hip=(0.,-186.),chest=(0.,-280.),head=(4.,-364.),hl=(-46.,-176.),hr=(48.,-178.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,fl=(-26.,0.,0.),fr=(28.,0.,0.),bkl=None,bkr=None,lid=0.,px=.3,py=0.,pr=1.,brow=0.,ang=0.,m=MO,sq=1.,wind=0.,fly=0.,cap=1,one=0.,goo=0.,tw=0.,rot=0.,dir=0.)
def kit(c,q,lw=5.,t=0,hand=None,back=None):
    """eleven, quick, never finishes a plan"""
    q={**K0,**q};G=Pic(c,lw,(1.2,1.8));c.save();c.translate(*map(float,q['at']));q['rot'] and (c.translate(0,-210),c.rotate(q['rot']),c.translate(0,210));c.scale(q['face']*q['s'],q['s']);hx_,hy_=q['hip'];cx,cy=q['chest'];hx,hy=q['head'];ax=atan2(cy-hy_,cx-hx_)+pi/2;C=lambda x,y,z=None:add((cx,cy),rot((x,y),ax))+(() if z is None else (0,));V=lambda x,y,z=None:add((hx_,hy_),rot((x,y),ax*.4))+(() if z is None else (0,));yw=q['yaw'];wd=q['wind'];out={}
    def leg(sg):
        f=q['fl'] if sg<0 else q['fr'];P=V(sg*17,8);A=add((f[0],f[1]),rot((-6,-26),f[2]));bd=q['bkl'] if sg<0 else q['bkr'];k,e,_=ik(P,A,84,82,-1 if bd is None else bd,1.35);st=[]
        for u0 in(.16,.42,.68): a,b=lerpp(k,e,u0),lerpp(k,e,u0+.13);st.append((tube([a,b],[17,17],False,(0,0)),MI))
        G.group([(tube([P,k,e],[17,14,11],False),CR)],st+[(tube([add(P,(9,0)),add(k,(9,0)),add(e,(8,0))],[8,8,7],False),CRD,.85)])
        G.group([(tube([P,lerpp(P,k,.62)],[22,23],False,(1,0)),BK)],[(tube([add(P,(12,0)),add(lerpp(P,k,.62),(12,0))],[10,10],False,(1,0)),BKD)])
        S=lambda L,**o:move(B(L),f[0],f[1],f[2]);G.group([(S([(-19,-40,0),(-23,-14),(-20,0,0),(38,0,0),(42,-10),(28,-22),(10,-30),(6,-42,0)]),'#E8423F'),(S([(-23,-9,0),(44,-9,0),(44,3,0),(-23,3,0)]),CR)],[(S([(-26,-44,0),(-10,-42,0),(-12,-9,0),(-26,-9,0)]),'#B42B35'),(S([(22,-26,0),(46,-24,0),(46,-9,0),(26,-9,0)]),CR),(S([(4,-34,0),(14,-30,0),(12,-26,0),(3,-30,0)]),CR)])
    leg(-1 if yw>=0 else 1);leg(1 if yw>=0 else -1)
    SH={-1:C(-33,-10),1:C(33,-10)}
    def arm(sg):
        h,kd,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);P=SH[sg];e,w,_=ik(P,h,60,56,bd,1.25);d=atan2(w[1]-e[1],w[0]-e[0]);aa=d if a is None else a;out[sg]=(w,aa)
        G.group([(p,SK) for p in handp(w,aa,kd,.92,-1 if sg>0 else 1)]+[(tube([lerpp(e,w,.6),w],[9,8],False),SK)],[])
        n=(-sin(d),cos(d));G.group([(tube([P,e,lerpp(e,w,.80)],[17,18,17]),JA),(tube([lerpp(e,w,.76),lerpp(e,w,.90)],[14.5,14.5],False),BK)],[(tube([add(P,(7,12)),add(e,(n[0]*10,n[1]*10)),add(lerpp(e,w,.8),(n[0]*10,n[1]*10))],[9,10,9]),JAD),(tube([add(P,(-3,-10)),lerpp(P,e,.6)],[3.4,2.6]),JAL,.9)],root=[(P[0],P[1],15)])
    far,near=((-1,1) if yw>=0 else (1,-1)) if 0 else (-1,1)
    if q.get('lb'): arm(-1)
    if q.get('rb'): arm(1)
    if back: back(G,C)
    # trunk: shorts, shirt, the jacket everybody wants
    G.group([(B([V(-27,-14,0),V(-33,28,0),V(-6,34,0),V(0,22,0),V(6,34,0),V(33,28,0),V(27,-14,0)]),BK)],[(B([V(9,-20,0),V(13,40,0),V(50,40,0),V(50,-20,0)]),BKD)])
    G.group([(B([C(-20,-22,0),C(20,-22,0),V(20,-6,0),V(-20,-6,0)]),MI)],[(B([C(4,-30,0),C(30,-30,0),V(30,0,0),V(8,0,0)]),MID)])
    op=9-4*yw
    G.group([(B([C(-20,-30,0),C(-40,-14),V(-37,-20),V(-34,-2,0),V(-op+yw*8,-1,0),C(-op-2+yw*10,-26,0)]),JA),(B([C(20,-30,0),C(40,-14),V(37,-20),V(34,-2,0),V(op+yw*8,-1,0),C(op+2+yw*10,-26,0)]),JA),(tube([V(-34,-6),V(-op-2+yw*8,-3)],[7,7],False),BK),(tube([V(op+2+yw*8,-3),V(34,-6)],[7,7],False),BK)],
        [(B([C(26+yw*6,-40,0),C(20+yw*6,10),V(20+yw*6,4,0),V(60,4,0),C(60,-40,0)]),JAD),(tube([C(-op-2+yw*10,-24),V(-op+yw*8,-8)],[2.2,2.2],False),JAL),(rrect(*V(-30,-34),17,17,3,ax*.5),JAD if not q.get('sheet') else CR)])
    G.group([(B([C(-26,-22),C(-24,-40),C(0,-34+yw*2),C(24,-40),C(26,-22),C(6+yw*8,-13),C(-6+yw*8,-13)]),CR)],[(B([C(8,-44,0),C(10,-10,0),C(40,-10,0),C(40,-44,0)]),CRD)])
    # the head
    def head():
        c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));sq=q['sq'];c.scale(1/sq**.5,sq);X=yw*17;Y=q['nod']*11;G.group([(tube([(-3,30),(-4-hx*.05,62)],[11,12],False),SKD)])
        # hair behind
        G.group([(B([(-46,-30),(-62-wd*10,2),(-70-wd*26,40+wd*6,0),(-50-wd*12,34),(-56-wd*22,66,0),(-34,50),(-28,62,0),(-6,44),(30,40),(46,10),(40,-40)]),HA0)],[(B([(-20,20,0),(-60,60,0),(0,80,0),(60,60,0),(60,20,0)]),HA1)])
        sg=-1;ex0=-46-X*.4;G.group([(B([(ex0-7,-6),(ex0-13,6),(ex0-4,24),(ex0+8,20,0),(ex0+8,-8,0)]),SK)],[(E_(ex0-2,8,4,7),SKD)])
        fc=[(-46+X*.1,-24),(-45+X*.2,14),(-32+X*.5,38),(-7+X*.95,53,0),(9+X*.95,53,0),(33+X*.5,36),(45+X*.35,12),(46+X*.1,-24),(0,-56)];G.group([(B(fc),SK)],[(B([(30+X*.7,-60,0),(37+X*.6,8),(16+X*.9,40),(8+X*.95,58,0),(80,58,0),(80,-60,0)]),SKD),(B([(-50,40,0),(-30+X*.5,34),(-4+X*.9,48),(10+X*.9,48),(34+X*.5,30),(60,40,0),(20,70,0),(-20,70,0)]),SKD,.55)])
        fx=X*1.3
        for i,sg in enumerate((-1,1)):
            k=1-.20*max(0,sg*yw);ex=fx+sg*21*(1-.10*abs(yw));ey=2+Y;a,b=15.5*k,18.;l=q['lid'];l=max(l,q['one']) if sg>0 else l;an=q['ang']*sg
            if l>=.95: hp=q.get('hap',0);G.line([(ex-13*k,ey+(4 if not hp else 5)),(ex,ey+(9 if not hp else -7)),(ex+13*k,ey+(4 if not hp else 5))],5.5,INK,(.5,.5));continue
            P=B([(ex-a,ey+3),(ex-a*.72,ey-b*.72),(ex+a*.1,ey-b),(ex+a*.86,ey-b*.62),(ex+a,ey+4),(ex+a*.55,ey+b*.72),(ex-a*.5,ey+b*.74)]);F(c,P,'#FFFFFF')
            def inn():
                r=8.4*q['pr'];u,v=ex+q['px']*6.5*k,ey+q['py']*7;F(c,E_(u,v,r*k**.5,r*1.28),MID);F(c,E_(u,v+1,r*.62,r*.86),INK);F(c,E_(u+r*.34,v-r*.5,r*.34,r*.38),'#FFFFFF')
                yy=ey-b-2+max(0,l)*2*b;(l>.02 or an) and F(c,poly([(ex-40,ey-60),(ex+40,ey-60),(ex+40,yy-an*15+4),(ex-40,yy+an*15+4)]),SKD)
            G.clip(P,inn);u=max(0,l)*2*b;top=[(ex-a-2,ey+2+u*.2),(ex-a*.72,ey-b*.76+u),(ex+a*.1,ey-b+u),(ex+a*.86,ey-b*.62+u),(ex+a+2+(4 if sg>0 else 0),ey+(0 if sg>0 else 3)+u*.2)]
            if sg<0: top[0]=(ex-a-6,ey+u*.2)
            ln(c,top,6.2,INK,1.,True);ln(c,[(ex-a*.5,ey+b*.76),(ex+a*.55,ey+b*.74)],2.6,INK,.8)
            by=ey-30-q['brow']*9-(6 if q['one'] and sg<0 else 0);G.c.drawPath(B([(ex-sg*14,by+3+an*sg*9*sg,0),(ex+sg*2,by-6+an*sg*2*sg),(ex+sg*18,by+3-an*sg*7*sg,0),(ex+sg*2,by+1+an*sg*3*sg)]),G.pt(HA1))
        nx,ny=fx*1.35+4*yw,22+Y*1.2;ln(c,[(nx-1,ny-5),(nx+5,ny+2),(nx-2,ny+3)],3.2,SKD if 0 else '#8A4B35')
        m=q['m'];mx,my=fx*1.05+m['x']*8,36+Y*1.1;w,o,cv=m['w'],m['o'],m['c']
        if o<.06: ln(c,[(mx-w,my-cv*6),(mx-w*.3,my+cv*3),(mx+w*.4,my+cv*3),(mx+w,my-cv*7)],4.4,INK,1.,True);cv>.5 and ln(c,[(mx+w-2,my-cv*7-4),(mx+w+4,my-cv*7+2)],3,INK)
        else:
            h=20*o;P=B([(mx-w,my-cv*6-2,0),(mx,my-3+cv*1),(mx+w,my-cv*7-2,0),(mx+w*.66,my+h*.8),(mx,my+h),(mx-w*.66,my+h*.8)]);F(c,P,'#5A1530');G.clip(P,lambda:(F(c,E_(mx+2,my+h+4,w*.7,h*.55),'#F06A6A'),m['t'] and F(c,poly([(mx-60,my-30),(mx+60,my-30),(mx+60,my-cv*3+h*.26),(mx-60,my-cv*3+h*.26)]),'#FFFFFF')));edge(c,P,4.2)
        F(c,E_(fx-30,24+Y,7,4),'#E8664A',.35);F(c,E_(fx+31,24+Y,6,4),'#B4543C',.4)
        # fringe with a mint streak, beanie
        fr=[(-48,8,0),(-52,-26),(-40,-50),(0,-62),(42,-50),(52,-24),(49,4,0),(40+X*.6,-14),(32+X,-20,0),(24+X,-8,0),(12+X,-24,0),(0+X,-12,0),(-10+X,-26,0),(-24+X*.8,-10,0),(-32+X*.7,-24,0)];G.group([(B(fr),HA0)],[(B([(X-12,-60,0),(X+6,-60,0),(X+2,-24),(X,-11,0),(X-9,-25,0),(X-16,-30)]),MI),(B([(-44,-40,0),(-20,-44),(-26,-34),(-44,-26,0)]),HAL,.7)])
        if q['cap']:
            G.group([(B([(-52,-26,0),(-54,-58),(-30,-84),(6,-92),(36,-82),(54,-56),(53,-26,0)]),MI)],[(B([(20,-100,0),(34,-60),(30,-26,0),(80,-26,0),(80,-100,0)]),MID),(tube([(-34,-62),(-10,-78),(12,-82)],[2.6,4,2.4]),'#A8FFE0')]);G.group([(B([(-56,-24),(-56,-42),(0,-50+Y*.3),(56,-42),(56,-24),(0,-31+Y*.3)]),MI)],[(B([(28,-60,0),(28,-20,0),(80,-20,0),(80,-60,0)]),MID)]+[(tube([(x,-46+abs(x)*.10),(x,-30+abs(x)*.12)],[1.6,1.6],False),MID) for x in range(-48,56,12)]);st_star(c,-22+X*.6,-64,12,'#FFD23F')
        if q['goo']: # goggles, for flying
            G.group([(tube([(-56,-10+Y),(56,-10+Y)],[6,6],False),BK)]);[G.group([(E_(fx+sg*22,1+Y,23,22),'#FF4A5E')],[(E_(fx+sg*22+7,8+Y,20,18),'#B81F45'),(E_(fx+sg*22-8,-8+Y,6,5),'#FFC6CC')]) for sg in(-1,1)]
        c.restore()
    if q['fly']: flywings(c,C,q['fly'],t)
    head()
    if not q.get('lb'): arm(-1)
    if not q.get('rb'): arm(1)
    if hand: hand(G,*out[-1],*out[1])
    c.restore();return out
def flywings(c,C,u,t):
    b=C(-14,-12);f=(1 if t%2 else -1)
    for a,L,k in((-2.5,150,1.),(-2.9,120,.8)): p=move(E_(L*.55,0,L*.55,26*k),b[0],b[1],a+.34*f);F(c,p,'#CFF6FF',.72*u);edge(c,p,4,INK,u);ln(c,[b,add(b,rot((L*.9,0),a+.34*f))],2.6,INK,.6*u)
def st_star(c,x,y,r,cl,a=-pi/2,n=5,k=.5,lw=3.): p=poly([polar((x,y),a+i*pi/n,r if i%2==0 else r*k) for i in range(2*n)]);F(c,p,cl);lw and edge(c,p,lw)
# ------------------------------------------------------------------ the stickers
AN=dict(frog='#5CE04A',gecko='#FFD23F',snail='#C98BFF',elef='#6FB4FF',fly='#FF6A7E',spid='#FF9A3F',mole='#B98A62',cham='#3FE0B0',skun='#C9CDE0',hedg='#FFB07A')
def icon(c,n,r):
    k=r/40.;c.save();c.scale(k,k);W_=INK
    if n=='frog': F(c,E_(0,8,25,18),W_);[F(c,E_(s*14,-10,10,10),W_) for s in(-1,1)];[F(c,E_(s*14,-11,5,5),AN[n]) for s in(-1,1)];ln(c,[(-14,10),(0,16),(14,10)],3.4,AN[n],1.,True)
    elif n=='gecko': ln(c,[(0,-22),(2,-4),(-2,12),(8,26)],9,W_,1.,True);F(c,E_(0,-22,9,11),W_);[ln(c,[(0,y),(s*18,y-6*z),(s*22,y+4)],5,W_) for s in(-1,1) for y,z in((-8,1),(8,-1))]
    elif n=='snail': ln(c,[(-26,20),(20,20),(26,-4)],9,W_,1.,True);F(c,E_(-4,4,19,19),W_);ln(c,[polar((-4,4),a,13-a*1.7) for a in np.arange(0,7,.5)],3,AN[n],1.,True);[ln(c,[(26,-4),(26+d,-18)],3.4,W_) for d in(-5,6)]
    elif n=='elef': F(c,E_(0,-4,17,19),W_);[F(c,E_(s*21,-6,13,17),W_) for s in(-1,1)];ln(c,[(0,8),(0,22),(9,27)],9,W_,1.,True);[F(c,E_(s*7,-8,3,4),AN[n]) for s in(-1,1)]
    elif n=='fly': F(c,E_(0,6,11,18),W_);[F(c,E_(s*18,0,16,8,s*-.5),W_) for s in(-1,1)];[F(c,E_(s*8,-16,8,8),W_) for s in(-1,1)]
    elif n=='spid': F(c,E_(0,2,12,13),W_);[ln(c,[(0,0),(s*18,-14+i*9),(s*26,2+i*9)],3.6,W_) for s in(-1,1) for i in range(4)]
    elif n=='mole': F(c,E_(0,4,18,22),W_);F(c,E_(0,-16,7,6),AN[n]);[ln(c,[(s*14,8),(s*26,14)],8,W_) for s in(-1,1)]
    elif n=='cham': F(c,E_(-4,0,20,13),W_);ln(c,[polar((20,8),a,10-a*1.2) for a in np.arange(0,6,.5)],4,W_,1.,True);F(c,E_(-14,-8,6,6),AN[n])
    elif n=='skun': F(c,E_(-6,10,15,12),W_);ln(c,[(8,10),(22,-4),(12,-24)],15,W_,1.,True);ln(c,[(8,8),(20,-4),(12,-22)],5,AN[n],1.,True)
    else: F(c,E_(0,8,24,16),W_);[ln(c,[(x,2),(x*1.4,-22)],5,W_) for x in range(-18,20,7)]
    c.restore()
def sticker(c,n,x,y,r=40.,a=0.,sx=1.,glow=0.,peel=0.,lw=4.):
    """round, white rim. sx: seen from the side. peel: a corner comes off"""
    c.save();c.translate(x,y);glow and [F(c,E_(0,0,r*k,r*k),AN[n],.20*glow) for k in(2.2,1.7,1.35)];c.rotate(math.degrees(a));c.scale(max(.06,abs(sx)),1.);F(c,E_(0,0,r+lw,r+lw),INK);F(c,E_(0,0,r,r),'#FFFFFF');F(c,E_(0,0,r*.84,r*.84),AN[n])
    if sx>0: icon(c,n,r*.84)
    else: F(c,E_(0,0,r*.84,r*.84),'#E8E4DA')
    if peel: u=peel*r;F(c,B([(r*.3,r*1.02,0),(r*1.02,r*.3,0),(r*1.02-u*1.3,r*.3-u*.5),(r*.3-u*.5,r*1.02-u*1.3)]),'#F4F0E4');edge(c,B([(r*.3,r*1.02,0),(r*1.02,r*.3,0),(r*1.02-u*1.3,r*.3-u*.5),(r*.3-u*.5,r*1.02-u*1.3)]),lw)
    c.restore()
SHEET=('frog','gecko','snail','elef','fly','spid','mole','cham','skun','hedg')
def sheet_(c,x,y,s=1.,a=0.,gone=(),hi=None,lw=5.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);p=rrect(-252,-112,504,224,18);F(c,p,CR);edge(c,p,lw/s);F(c,rrect(-252,86,504,26,10),CRD)
    for i,n in enumerate(SHEET):
        X,Y=-200+(i%5)*100,-54+(i//5)*104
        if n in gone: c.drawPath(E_(X,Y,38,38),skia.Paint(AntiAlias=True,Color=col('#CDB79E'),Style=skia.Paint.kStroke_Style,StrokeWidth=4,PathEffect=skia.DashPathEffect.Make([9,8],0)))
        else: sticker(c,n,X,Y,38 if n!=hi else 44,0,1.,1. if n==hi else 0.,lw=3.6)
    c.restore()
# ------------------------------------------------------------------ the cat
OG,OGD,OGL='#F59A3C','#CC6A22','#FFE0B0'
C0=dict(at=(0.,0.),face=1,s=1.,pose='sit',px=0.,py=0.,lid=.35,m=0.,ear=0.,tw=0.,tilt=0.,rot=0.,cheek=0.,frog=0.,sneeze=0.,hx=0.,hy=0.)
def cat(c,q,lw=5.,t=0):
    """Simit. has seen worse"""
    q={**C0,**q};G=Pic(c,lw/q['s']**.5,(1.,1.5));c.save();c.translate(*map(float,q['at']));c.rotate(q['rot']);c.scale(q['face']*q['s'],q['s']);tw=q['tw'];st=[]
    if q['pose']=='sit':
        R=[(-30,-14),(-62,-16),(-84,-40+4*tw),(-72,-70+6*tw),(-46,-66+4*tw),(-44,-42),(-60,-36)];G.group([(tube(R,[11,11.5,11.5,11,10.5,10,8]),OG)],[(tube([lerpp(R[i],R[i+1],.4),lerpp(R[i],R[i+1],.7)],[13,13],False,(0,0)),OGD) for i in(1,2,3,4)])
        G.group([(B([(-34,-4),(-44,-34),(-30,-74),(0,-90),(26,-74),(36,-36),(32,-2,0),(-24,0,0)]),OG)],[(B([(12,-96,0),(18,-40),(10,4,0),(60,4,0),(60,-96,0)]),OGD),(E_(6,-34,17,30),OGL)]+[(tube([(-44,y),(-24,y+5)],[4,1.5]),OGD) for y in(-56,-40,-24)]);[G.group([(B([(x-10,-16),(x-10,0,0),(x+13,0,0),(x+13,-10),(x+2,-20)]),OGL)]) for x in(-10,18)];hx,hy=6+q['hx'],-112+q['hy']
    elif q['pose']=='walk':
        ph=t*.5;[G.group([(tube([(x,-34),(x+13*sin(ph+a),-4-6*max(0,cos(ph+a)))],[8,7]),OGD if k else OG)]) for x,a,k in((-34,0,1),(26,pi,1),(-26,pi,0),(34,0,0))];R=[(-46,-46),(-74,-58),(-84,-86+4*tw),(-66,-106),(-46,-94),(-54,-76)];G.group([(tube(R,[9,10,10,10,9,7]),OG)]);G.group([(B([(-54,-38),(-44,-62),(0,-68),(40,-64),(52,-42),(36,-22),(0,-18),(-40,-20)]),OG)],[(B([(-60,-30,0),(0,-28),(60,-34,0),(60,0,0),(-60,0,0)]),OGL)]+[(tube([(x,-70),(x+4,-48)],[4.5,1.5]),OGD) for x in(-24,-6,12)]);hx,hy=52+q['hx'],-72+q['hy']
    else: # spread out in the air
        [G.group([(tube([(x,y),(x*2.2,y*1.9+4*sin(t*1.3+x))],[9,8]),OG)]) for x,y in((-26,-26),(26,-26),(-24,22),(26,22))];R=[(0,30),(-10,62),(-30,80),(-52,66),(-40,48)];G.group([(tube(R,[9,10,10,9,7]),OG)]);G.group([(E_(0,0,36,40),OG)],[(E_(2,8,20,24),OGL)]);hx,hy=2+q['hx'],-44+q['hy']
    c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));e=q['ear']
    [G.group([(B([(s*12,-26,0),(s*(26+e*12),-60+e*26,0),(s*42,-20,0)]),OG)],[(B([(s*20,-28,0),(s*(27+e*11),-49+e*24,0),(s*36,-22,0)]),'#E07A6A')]) for s in(-1,1)]
    G.group([(B([(-46,-2),(-38,-28),(0,-36),(38,-28),(46,-2),(40,20),(0,28),(-40,20)]),OG)],[(B([(18,-44,0),(28,0),(14,34,0),(70,34,0),(70,-44,0)]),OGD),(E_(5,14,24,13),OGL)]+[(tube([(x,-38),(x*.8,-22)],[4,1.5]),OGD) for x in(-11,0,11)])
    for s in(-1,1):
        ex,ey=4+s*18,-4;l=q['lid'];P=E_(ex,ey,11.5,12.5)
        if q['sneeze'] or l>=.95: ln(c,[(ex-9,ey-(3 if q['sneeze'] else -3)),(ex,ey+(4 if not q['sneeze'] else 2)),(ex+9,ey-(3 if q['sneeze'] else -3))] if not q['sneeze'] else [(ex-s*9,ey-6),(ex+s*6,ey),(ex-s*9,ey+6)],4.6,INK);continue
        F(c,P,'#FFF6C8');G.clip(P,lambda:(F(c,E_(ex+q['px']*5,ey+q['py']*5,3.4 if not q['frog'] else 8,8.5 if not q['frog'] else 3.4),INK),l>.02 and F(c,rrect(ex-20,ey-30,40,30-12.5+l*25,0),OGD)));edge(c,P,3.6);l>.02 and ln(c,[(ex-12,ey-12.5+l*25),(ex+12,ey-12.5+l*25)],4)
    F(c,poly([(1,6),(9,6),(5,11)]),'#B8404A');m=q['m']
    if m>.05: P=B([(-6,13),(5,12),(16,13),(12,15+18*m),(-2,15+18*m)]);F(c,P,'#5A1530');edge(c,P,3.6)
    else: ln(c,[(-5,14),(0,17),(5,12),(10,17),(15,14)],3.4,INK,1.,True)
    [ln(c,[(5+s*26,12+i*5),(5+s*52,8+i*8)],2.4,INK,.8) for s in(-1,1) for i in range(2)]
    if q['cheek']: F(c,E_(5,24,34*q['cheek'],24*q['cheek']),'#A8F08C');edge(c,E_(5,24,34*q['cheek'],24*q['cheek']),4)
    c.restore();c.restore()
# ------------------------------------------------------------------ those who take the ferry
P0=dict(at=(0.,0.),face=1,s=1.,yaw=.3,lid=0.,px=0.,py=0.,brow=0.,m=mo(9.,0.,.4),hl=None,hr=None,kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,bob=0.,tilt=0.,step=None,green=0.,rot=0.,hat=0.,pr=1.)
def oldie(c,w,q,lw=5.,t=0,hand=None):
    """nene: she's late. dede: he's early. kap: he's on time"""
    q={**P0,**q};S=dict(nene=dict(h=150.,w=54.,sk='#EDB98C',skd='#C98A62'),dede=dict(h=230.,w=34.,sk='#E2A87C',skd='#BC7B55'),kap=dict(h=220.,w=48.,sk='#E0A074',skd='#B8744E'))[w];h,W_=S['h'],S['w'];sk,skd=S['sk'],S['skd']
    if q['green']: sk,skd=mixc(sk,'#9BC97A',q['green']),mixc(skd,'#6E9E58',q['green'])
    G=Pic(c,lw,(1.2,1.7));c.save();c.translate(*map(float,q['at']));q['rot'] and (c.translate(0,-h*.7),c.rotate(q['rot']),c.translate(0,h*.7));c.scale(q['face']*q['s'],q['s']);b=q['bob'];ph=q['step'];hy=-h-(34 if w!='nene' else 30)+b;X=q['yaw']*12
    for i,s in enumerate((-1,1)):
        fx=s*W_*.36+(0 if ph is None else 22*sin(ph+i*pi));fy=0 if ph is None else -12*max(0,cos(ph+i*pi));P=(s*W_*.32,-h*(.24 if w=='nene' else .42)+b);G.group([(tube([P,(fx-3,fy-10)],[10 if w!='nene' else 11,9]),dict(nene='#8A5A6E',dede='#6E6A5C',kap='#22315C')[w])]);G.group([(move(B([(-12,-15,0),(-13,-3),(-10,0,0),(24,0,0),(26,-7),(10,-16,0)]),fx,fy),'#3A2A2E')])
    SH={s:(s*W_*.72,-h*.86+b) for s in(-1,1)};L=(h*.30,h*.27) if w!='nene' else (40.,36.);cl=dict(nene=('#7A4FA8','#5A3582'),dede=('#5E8C7A','#42695C'),kap=('#22315C','#172244'))[w];cv_=q.get('civ',0)
    if cv_: cl=(('#C2455E','#8F2B47'),('#2E9FB0','#1F7486'),('#E09A3C','#B0702A'),('#6A5AA8','#483C80'))[cv_%4]
    def arm(s):
        g=(q['hl'] if s<0 else q['hr']) or (s*(W_*.72+12),-h*.86+sum(L)*.9+b);kd,a,bd=(q['kl'],q['al'],q['bl']) if s<0 else (q['kr'],q['ar'],q['br']);e,w_,_=ik(SH[s],g,*L,bd,1.4);aa=atan2(w_[1]-e[1],w_[0]-e[0]) if a is None else a;out[s]=(w_,aa);G.group([(p,sk) for p in handp(w_,aa,kd,.78,-1 if s>0 else 1)],[]);G.group([(tube([SH[s],e,lerpp(e,w_,.86)],[13,12.5,11]),cl[0])],[(tube([add(SH[s],(4,8)),add(e,(4,6)),add(lerpp(e,w_,.86),(4,5))],[6,6,5]),cl[1])],root=[(SH[s][0],SH[s][1],11)]);w=='kap' and not cv_ and G.group([(tube([lerpp(e,w_,.72),lerpp(e,w_,.86)],[12.5,12.5],False),'#FFD23F')])
    out={}
    if q.get('lb'): arm(-1)
    if q.get('rb'): arm(1)
    if w=='nene': G.group([(B([(-W_*.7,-h*.55+b,0),(-W_*1.02,-h*.22,0),(0,-h*.17),(W_*1.02,-h*.22,0),(W_*.7,-h*.55+b,0)]),'#C2455E')],[(B([(W_*.2,-h*.6,0),(W_*.4,-h*.1,0),(W_*1.4,-h*.1,0),(W_*1.2,-h*.6,0)]),'#8F2B47')]+[(E_(x,-h*.30+(x*x)*.002,5,5),'#FFD9A8') for x in(-38,-14,10,34)])
    body=B([(-W_*.62,-h*.94+b),(-W_*(1.04 if w!='dede' else .96),-h*.72+b),(-W_*(1.08 if w!='dede' else .9),-h*.42+b),(W_*(1.08 if w!='dede' else .9),-h*.42+b),(W_*(1.04 if w!='dede' else .96),-h*.72+b),(W_*.62,-h*.94+b),(0,-h*1.0+b)]);G.group([(body,cl[0])],[(B([(W_*.3+X*.3,-h*1.1,0),(W_*.42,-h*.3,0),(W_*2,-h*.3,0),(W_*2,-h*1.1,0)]),cl[1]),(B([(-10+X,-h*1.02,0),(14+X,-h*1.02,0),(4+X,-h*.74)]),'#FFF1DC')]+[(E_(X+2,-h*(.68-.09*i)+b,3.6,3.6),'#FFD23F') for i in range(3)])
    if w=='kap' and not cv_: [G.group([(tube([(s*W_*.62,-h*.93+b),(s*W_*.96,-h*.86+b)],[7,7],False),'#FFD23F')]) for s in(-1,1)]
    def head():
        c.save();c.translate(q['yaw']*3,hy);c.rotate(math.degrees(q['tilt']));R=42. if w!='nene' else 44.;fx=X*1.2
        if w=='nene': G.group([(B([(-50,-10),(-40,-46),(0,-58),(40,-46),(50,-10),(46,30),(16,56),(-16,56),(-46,30)]),'#FF6F9C')],[(B([(18,-70,0),(30,0),(14,70,0),(80,70,0),(80,-70,0)]),'#C93F74')]+[(E_(x,y,6,6),'#FFE08A') for x,y in((-34,-30),(-8,-48),(26,-40),(-44,4),(42,-6))])
        else: [G.group([(E_(s*40-X*.6,4,9,12),sk)]) for s in(-1,1)]
        G.group([(B([(-37+X*.2,-14),(-26,-36),(0,-40),(26,-36),(37+X*.2,-14),(36+X*.3,16),(18+X*.4,36),(-14+X*.4,36),(-34+X*.3,16)]),sk)],[(B([(20+X*.6,-50,0),(26+X*.6,0),(10+X*.6,46,0),(70,46,0),(70,-50,0)]),skd)])
        for s in(-1,1):
            ex,ey=fx+s*16,-6;l=q['lid']
            if w=='nene': G.group([(E_(ex,ey,17.5,17.5),'#3A2A2E')],lw=2);F(c,E_(ex,ey,14.5,14.5),'#E8FBFF')
            else: F(c,E_(ex,ey,9,10.5),'#FFFFFF');edge(c,E_(ex,ey,9,10.5),3)
            if l>=.95: ln(c,[(ex-9,ey+2),(ex,ey-5 if q.get('hap') else ey+6),(ex+9,ey+2)],4.4,INK,1.,True)
            else: F(c,E_(ex+q['px']*(6 if w=='nene' else 4),ey+q['py']*5,(5.6 if w=='nene' else 4.4)*q['pr'],(6.4 if w=='nene' else 5.4)*q['pr']),INK);l>.02 and (F(c,inter(E_(ex,ey,9 if w!='nene' else 14.5,10.5 if w!='nene' else 14.5),rrect(ex-20,ey-30,40,30-10+l*20,0)),skd))
            ln(c,[(ex-s*9,ey-20-q['brow']*6+q.get('ang',0)*6),(ex+s*11,ey-19-q['brow']*6-q.get('ang',0)*5)],6 if w!='nene' else 4,dict(nene='#9A8F9A',dede='#F4EEE4',kap='#3A3038')[w])
        G.group([(B([(fx-9+4,6),(fx+4,-8),(fx+13,7),(fx+4,14)]),mixc(sk,'#E0604A',.35))],lw=lw*.6);m=q['m'];mx,my=fx,24.
        if w!='nene': mc=dict(dede='#F4EEE4',kap='#3A3038')[w];G.group([(B([(fx+3,10),(fx+30,14),(fx+40,24+q['hat']*2,0),(fx+18,25),(fx+3,19),(fx-12,25),(fx-34,24+q['hat']*2,0),(fx-24,14)]),mc)],[],lw=lw*.7);my=29.
        if m['o']>.06: P=B([(mx-m['w'],my),(mx,my-2),(mx+m['w'],my),(mx+m['w']*.6,my+15*m['o']),(mx-m['w']*.6,my+15*m['o'])]);F(c,P,'#5A1530');edge(c,P,3.6)
        elif w=='nene' or 1: ln(c,[(mx-m['w'],my-m['c']*5),(mx,my+m['c']*4),(mx+m['w'],my-m['c']*5)],3.8,INK,1.,True)
        if w=='nene': F(c,E_(fx-26,14,8,5),'#E8664A',.4);F(c,E_(fx+28,14,8,5),'#B4543C',.4)
        if w=='dede': G.group([(B([(-42,-24,0),(-40,-46),(0,-56),(40,-46),(44,-24,0),(0,-32)]),'#8A6A4A')],[(B([(14,-60,0),(20,-26,0),(60,-26,0),(60,-60,0)]),'#6A4E36')]);G.group([(B([(X+4,-30),(X+46,-28),(X+50,-20),(X+10,-20)]),'#6A4E36')])
        if w=='kap' and cv_: hc=('#6A4A3A','#3A3038','#C9702A')[cv_%3];G.group([(ell(x,-34+y*.3-q['hat']*8,17,15),hc) for x,y in((-30,10),(-16,-8),(2,-14),(20,-8),(32,10),(4,2))],[(ell(24,-26-q['hat']*8,16,14),mixc(hc,'#000000',.3))])
        elif w=='kap': y=-q['hat']*20;G.group([(B([(-44,-26+y,0),(-52,-52+y),(0,-68+y),(52,-52+y),(44,-26+y,0)]),'#FFFFFF')],[(B([(14,-80+y,0),(18,-20+y,0),(70,-20+y,0),(70,-80+y,0)]),'#C6CCDF')]);G.group([(B([(-44,-30+y,0),(0,-38+y),(44,-30+y,0),(44,-20+y,0),(0,-27+y),(-44,-20+y,0)]),'#22315C')]);G.group([(B([(X-26,-24+y,0),(X+34,-24+y,0),(X+28,-14+y),(X-16,-14+y)]),'#172244')]);st_star(c,X+3,-42+y,9,'#FFD23F')
        c.restore()
    head()
    if not q.get('lb'): arm(-1)
    if not q.get('rb'): arm(1)
    if hand: hand(G,*out[-1],*out[1])
    c.restore();return out
def trolley(c,x,y,a=0.,lw=4.6,lid=0.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));G=Pic(c,lw);G.group([(tube([(0,-10),(-30,-132)],[4,4],False),'#8F98AE')]);G.group([(rrect(-34,-96,58,84,8),'#2E9FD0')],[(rrect(2,-98,40,90,0),'#1F739C')]+[(E_(-22+(i%2)*26,-78+i*18,6,6),'#FFFFFF') for i in range(4)]);G.group([(rrect(-30,-122-lid*30,50,30,6),'#D9DEE8')],[(rrect(2,-124-lid*30,30,40,0),'#A3ABC0')]);G.group([(rrect(-34,-130-lid*44,58,10,4),'#D9DEE8'),(E_(-5,-135-lid*44,6,5),'#E8423F')]);[G.group([(E_(-22,-8,11,11),INK)],[(E_(-22,-8,4,4),'#8F98AE')])];c.restore()
def teaglass(c,x,y,s=1.,a=0.,lw=3.4,u=.8):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);p=B([(-13,-34,0),(-7,-18),(-11,-4),(-8,2,0),(8,2,0),(11,-4),(7,-18),(13,-34,0)]);F(c,p,'#F4FBFF',.65);G=Pic(c,lw);G.clip(p,lambda:(F(c,rrect(-20,2-34*u,40,60,0),'#D8571E'),F(c,rrect(-20,2-34*u,40,3.5,0),'#FFA25E')));edge(c,p,lw);F(c,E_(0,6,20,5),'#FFFFFF');edge(c,E_(0,6,20,5),lw);c.restore()
def flowersb(c,x,y,a=0.,s=1.,lw=4.,wilt=0.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Pic(c,lw);[(ln(c,[(0,-6),(dx,-58-dy+wilt*30)],4.6,'#2F8A50'),G.group([(E_(dx+cos(k*1.2566)*9,-64-dy+wilt*30+sin(k*1.2566)*9,8.5,8.5),cl) for k in range(5)]+[(E_(dx,-64-dy+wilt*30,6,6),'#FFD23F')],lw=lw*.8)) for dx,dy,cl in((-24,0,'#FF6F9C'),(24,2,'#FFFFFF'),(0,16,'#E8423F'))];G.group([(B([(-22,-40,0),(0,-34),(22,-40,0),(7,10,0),(-7,10,0)]),CR)],[(B([(6,-50,0),(0,16,0),(30,16,0),(30,-50,0)]),CRD)]);c.restore()
def pigeon(c,q,lw=4.4,t=0):
    """el: how much of an elephant"""
    q={**dict(at=(0.,0.),face=1,s=1.,el=0.,wing=0.,px=0.,lid=.3,rot=0.,sq=1.,fly=0,hd=0.),**q};G=Pic(c,lw/q['s']**.5);c.save();c.translate(*map(float,q['at']));c.rotate(q['rot']);c.scale(q['face']*q['s'],q['s']*q['sq']);e=q['el'];BD,BDD=mixc('#8E98B4','#7FA8D8',e),mixc('#6A7392','#5580B4',e)
    if not q['fly']: [G.group([(tube([(x,-14),(x,-2),(x+9,0)],[3.4+e*5,3.4+e*5,3+e*3]),'#E0705A' if e<.5 else BDD)]) for x in(-8,8)]
    G.group([(B([(-66,-30,0),(-40,-52),(0,-62),(30,-50),(34,-26),(10,-10),(-26,-12)]),BD)],[(B([(-60,-20,0),(0,-26),(40,-30,0),(40,10,0),(-60,10,0)]),BDD)])
    wa=q['wing'];G.group([(move(B([(8,-2),(-10,-16),(-52,-8,0),(-46,2),(-56,8,0),(-10,14)]),0,-40,wa),mixc(BD,'#FFFFFF',.18))],[(move(tube([(-40,-6),(-34,8)],[3.4,3.4]),0,-40,wa),BDD),(move(tube([(-26,-10),(-20,11)],[3.4,3.4]),0,-40,wa),BDD)])
    hx,hy=30+q['hd'],-78
    if e>.02: G.group([(E_(hx-34,hy+4,30*e,37*e),BD)],[(E_(hx-36,hy+6,20*e,27*e),'#F2A0A8')])
    G.group([(tube([(16,-46),(26,-62),(hx,hy)],[20,17,18]),mixc('#4FA88A',BD,e))],[(E_(hx,hy-3,18,18),BD)]);ex,ey=hx+6,hy-4;F(c,E_(ex,ey,7,7),'#FFB23F');edge(c,E_(ex,ey,7,7),2.6);F(c,E_(ex+q['px']*3,ey,3.4,3.4),INK);q['lid']>.02 and F(c,inter(E_(ex,ey,7,7),rrect(ex-10,ey-20,20,13+q['lid']*14,0)),BDD)
    if e>.02: G.group([(tube([(hx+14,hy+4),(hx+32,hy+18),(hx+30,hy+40*e+4),(hx+44,hy+46*e+4)],[9,8,7,6]),BD)],[(tube([(hx+22,hy+12),(hx+34,hy+20)],[2,2]),BDD)])
    else: G.group([(poly([(hx+14,hy-4),(hx+32,hy+4),(hx+14,hy+8)]),'#F2A83F')],lw=lw*.7)
    c.restore()
if __name__=='__main__':
    S=skia.Surface(3000,1700);c=S.getCanvas();c.clear(col('#7FC4C8'));kit(c,dict(at=(200.,560.)));kit(c,dict(at=(520.,560.),yaw=-.2,hip=(0.,-150.),chest=(10.,-240.),head=(22.,-322.),hl=(-60.,-300.),hr=(110.,-300.),kr='zeig',bl=-1,br=1,fl=(-60.,0.,0.),fr=(64.,0.,0.),m=mo(18,.9,.8),ang=.6,wind=1.));kit(c,dict(at=(860.,520.),yaw=.7,rot=30.,fly=1.,goo=1.,hl=(-70.,-190.),hr=(96.,-280.),fl=(-50.,-30.,.8),fr=(20.,-50.,.9),m=mo(16,.6,-.5),wind=1.),t=1);kit(c,dict(at=(1180.,560.),yaw=0.,one=.5,m=mo(17,0,1.),brow=.6,hl=(-30.,-200.),kl='halt',hr=(40.,-210.),kr='halt'))
    cat(c,dict(at=(1420.,560.)));cat(c,dict(at=(1600.,560.),pose='walk'));cat(c,dict(at=(1800.,460.),pose='air',lid=0.,m=1.));cat(c,dict(at=(1980.,560.),frog=1.,cheek=1.,lid=0.));oldie(c,'nene',dict(at=(2160.,560.)));trolley(c,2280,560);oldie(c,'dede',dict(at=(2440.,560.),hr=(60.,-150.),kr='halt'),hand=lambda G,wl,al,wr,ar:flowersb(c if 0 else G.c,wr[0]+4,wr[1],.2));oldie(c,'kap',dict(at=(2720.,560.),hr=(70.,-170.),kr='halt',lid=.3),hand=lambda G,wl,al,wr,ar:teaglass(G.c,wr[0]+16,wr[1]+4))
    sheet_(c,320,780,1.);sheet_(c,320,1060,1.,-.05,('frog','snail'),'elef')
    pigeon(c,dict(at=(760.,900.),s=1.6));pigeon(c,dict(at=(1000.,900.),s=1.6,el=1.));[sticker(c,n,700+i*110,1080,44,0,1.,.8 if i==0 else 0,.4 if i==1 else 0) for i,n in enumerate(SHEET[:5])]
    im=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];cv2.imwrite('/tmp/st.jpg',cv2.resize(im[:1200],(2250,900),interpolation=cv2.INTER_AREA),[1,92])
