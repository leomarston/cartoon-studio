"""tcast.py: TILT, new. Cut paper without a line: what lies in front throws a small hard shadow on what lies behind it, the low sun draws a rim.
Perol (a knight in a kitchen), Cardo (a barrel of a horse), Aspa (a windmill that isn't one), Sello (the postman), Breva (nine, always eating).
(0,0) is the ground under them, up is minus. python3 tcast.py -> /tmp/tilt.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon']
import toon
from toon import *
SHC='#2E1238'
toon.HA.update(pinz=((.72,.10,.0),.22,(-.42,1.05)),kelle=((.30,.34,.40),.05,(-1.25,.1)),finger=((0.,1.,1.),.02,(-.5,.9)))
class Cut(Pic):
    """groups without a line. Everything drawn later throws its shadow on what is already there"""
    def __init__(s,c,off_=(7.,8.),a=.30): Pic.__init__(s,c,0.,(0,0));s.of,s.a=off_,a
    def group(s,parts,shade=(),sh=1.,root=None,**k):
        c=s.c;B=skia.Rect.MakeEmpty()
        for p,_ in parts: B.join(p.getBounds())
        B=B.makeOutset(3,3);B2=skia.Rect.MakeLTRB(B.left(),B.top(),B.right()+abs(s.of[0])*2,B.bottom()+abs(s.of[1])*2)
        if sh and s.a:
            c.save()
            for x,y,r in root or (): q=skia.Path();q.addCircle(float(x),float(y),float(r));c.clipPath(q,skia.ClipOp.kDifference,True)
            c.saveLayer(B2,skia.Paint(Alpha=int(255*s.a*min(1,sh)),BlendMode=skia.BlendMode.kSrcATop));c.translate(s.of[0]*sh,s.of[1]*sh);p_=skia.Paint(AntiAlias=True,Color=col(SHC));[c.drawPath(p,p_) for p,_ in parts];c.restore();c.restore()
        c.saveLayer(B,None)
        for p,cl in parts: c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl)))
        for q in shade: c.drawPath(q[0],skia.Paint(AntiAlias=True,Color=col(q[1],q[2] if len(q)>2 else 1.),BlendMode=skia.BlendMode.kSrcATop))
        c.restore()
def fig(c,at,f=1,rot_=0.,o=(0,0),s=1.): c.saveLayer(None,None);c.save();c.translate(*map(float,at));c.scale(f*s,s);c.translate(*o);c.rotate(math.degrees(rot_));c.translate(-o[0],-o[1])
def done(c): c.restore();c.restore()
# ------------------------------------------------------------------ the knight
SK,SKD='#E8A878','#C97C5C';ST,STD,STL='#7F8AA6','#5B6485','#B4C0D6';BR,BRD,BRL='#E0A640','#B06E2C','#F7D584';EN,END_,='#F2E8D2','#CDB9A8';WH,WHD='#FBF6EA','#D8CBD0';RD,RDD='#D9402F','#A22A35';DK='#33243F';PN,PND='#3B3350','#28203A'
P0=dict(at=(0.,0.),face=1,rot=0.,yaw=.6,pel=(0.,-134.),chest=(4.,-214.),head=(12.,-276.),nod=0.,tilt=0.,hl=(-34.,-150.),hr=(46.,-150.),kl='faust',kr='faust',al=None,ar=None,bl=1,br=-1,fl=(-22.,0.,0.),fr=(20.,0.,0.),kn=1,
 lid=.18,px=.4,py=0.,pr=1.,brow=0.,ang=.2,ml=0.,mr=0.,mp=0.,helm=0.,hx=(0.,0.),oven=0.,shield=True,hat=True,cape=0.,vane=False)
LP1,LP2,AP1,AP2=64.,62.,56.,52.
def boot(x,y,a,cl=ST): return move(blob([(-13,-24,0),(-16,-6),(-13,0,0),(40,0,0),(38,-9),(20,-17),(12,-24,0)]),x,y,a)
def perol(c,q,lint=None,t=0,held=None,front=None):
    q={**P0,**q};fig(c,q['at'],q['face'],q['rot'],(0,q['pel'][1]));G=Cut(c,(5.,6.));px,py=q['pel'];cx,cy=q['chest'];hx,hy=q['head'];ax=atan2(cy-py,cx-px)+pi/2;C=lambda x,y:add((cx,cy),rot((x,y),ax));PV=lambda x,y:add((px,py),rot((x,y),ax*.5));out={}
    def leg(far,F):
        P=PV(-10 if far else 9,0);an=add((F[0],F[1]),rot((-1,-20),F[2]));k,e,g=ik(P,an,LP1,LP2,-1*q['kn'],1.3);lint and lint.bone(t,'perol leg',g,1.28);a_=STD if far else ST;b_=mixc('#6B4A5E','#33243F',.5 if far else 0.)
        G.group([(tube([P,k],[11,9]),b_),(tube([k,e],[10.5,8.5]),a_),(boot(F[0],F[1],F[2]),a_)],[(tube([add(k,(-3,16)),add(k,(16,14))],[2.6,2.6]),STL),(tube([add(lerp2(k,e,.6),(-9,0)),add(lerp2(k,e,.6),(9,0))],[1.8,1.8]),STD)]);G.group([(ell(*k,12,12),a_)],[(ell(k[0]-3,k[1]-3,5,5),STL)],sh=.4)
    def arm(far):
        h,k_,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if far else (q['hr'],q['kr'],q['ar'],q['br']);S=C(-20,-4) if far else C(20,-2);e,w,g=ik(S,h,AP1,AP2,bd);lint and lint.bone(t,'perol arm %d'%far,g,1.13);aa=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[far]=(w,aa);cl,cd=(STD,'#454D6E') if far else (ST,STD)
        G.group([(p,SKD if far else SK) for p in handp(w,aa,k_,.74,-1 if not far else 1)],sh=.6);d1=atan2(e[1]-S[1],e[0]-S[0]);d2=atan2(w[1]-e[1],w[0]-e[0])
        G.group([(tube([e,w],[11,10.5],False,(1,0)),cl)],[(tube([add(lerp2(e,w,u),rot((0,-15),d2)),add(lerp2(e,w,u),rot((0,15),d2))],[2.2,2.2]),cd) for u in(.35,.7)]+[(tube([add(e,rot((0,-6),d2)),add(w,rot((0,-6),d2))],[2.6,2.2]),STL)],sh=.7)
        G.group([(tube([S,e],[13,12],False),cl)],[(tube([add(lerp2(S,e,u),rot((0,-16),d1)),add(lerp2(S,e,u),rot((0,16),d1))],[2.2,2.2]),cd) for u in(.35,.62,.86)]+[(tube([add(S,rot((0,-7),d1)),add(e,rot((0,-7),d1))],[2.8,2.4]),STL)],root=[(S[0],S[1],14)]);G.group([(ell(*S,16,15),cl)],[(ell(S[0]-4,S[1]-5,7,5),STL)],sh=.4)
    arm(True)
    if q['shield']:
        w,a=out[True];o=add(w,rot((2,4),0));G.group([(ell(o[0],o[1],50,50),PN)],[(ell(o[0]+5,o[1]+6,42,42),PND),(ell(o[0]-2,o[1]-2,39,39),'#4A4164'),(ell(o[0]-14,o[1]-16,12,8,-.6),'#7A7196')]);[G.group([(tube([add(o,polar((0,0),u-.24,48)),add(o,polar((0,0),u-.16,66)),add(o,polar((0,0),u+.16,66)),add(o,polar((0,0),u+.24,48))],[4,4,4,4]),PN)],sh=.4) for u in(0.,pi)]
    leg(True,q['fl'])
    if q['cape'] is not None:
        r=C(-14,-14);v=q['cape'];G.group([(blob([(r[0]+16,r[1]-12,0),(r[0]-12,r[1]-10),(r[0]-26-v*30,r[1]+44-v*12),(r[0]-34-v*66,r[1]+96-v*46,0),(r[0]-8-v*54,r[1]+92-v*36),(r[0]+8-v*26,r[1]+54-v*8)]),RD)],[(blob([(r[0]-40-v*70,r[1]+100-v*46,0),(r[0]-8-v*40,r[1]+60-v*20),(r[0]+10,r[1]+10,0),(r[0]+30,r[1]+100,0)]),RDD,.7)],sh=.6)
    # trunk: a thin man, an oven door in front
    G.group([(tube([C(0,-2),((cx+px)/2,(cy+py)/2),(px,py-2)],[24,19,16]),'#6B4A5E')],[(tube([C(26,-20),((cx+px)/2+24,(cy+py)/2),(px+22,py)],[13,13,12]),'#4A3049'),(tube([PV(-30,-8),PV(30,-8)],[4,4]),'#3A2540')])
    ov=move(rrect(-22,-18,46,58,7),*C(6,0),ax);G.group([(ov,EN)],[(move(rrect(12,-22,20,70,4),*C(6,0),ax),END_),(move(rrect(-14,-2,30,26,4),*C(6,0),ax),DK),(move(rrect(-11,1,10,20,2),*C(6,0),ax),'#6E5480'),(move(rrect(-15,-12,32,5,2.5),*C(6,0),ax),ST)])
    if q['oven']>0: G.group([(move(rrect(-14,-4,30,28,4),*C(6,0),ax),'#F7B84A'),(move(ell(1,14,9,7),*C(6,0),ax),'#D98F5A')],sh=0)
    leg(False,q['fr'])
    # head
    c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']+q['nod']*.25));c.scale(1.2,1.2);Y=q['nod']*4
    G.group([(tube([(-4,24),(-6,40)],[8,9]),SKD)],sh=0);G.group([(blob([(-22,-24),(-24,4),(-14,30),(4,37),(18,28),(25,2),(22,-24)]),SK),(ell(-20,3,6,9),SK)],[(blob([(6,-30,0),(12,0),(4,40,0),(40,40,0),(40,-30,0)]),SKD,.55)],sh=.7)
    for i,(ex,ey) in enumerate(((-2,-5+Y),(16,-5+Y))):
        E=ell(ex,ey,8.6,10.4);G.fill(E,'#FFFFFF')
        def in_(): r=4.*q['pr'];G.fill(ell(ex+q['px']*4.4,ey+q['py']*5.6,r,r*1.15),DK);yy=ey-10.4+q['lid']*20.8;g=q['ang']*(1 if i else -1);G.fill(poly([(ex-14,ey-20),(ex+14,ey-20),(ex+14,yy-g*6),(ex-14,yy+g*6)]),SKD)
        G.clip(E,in_)
    nx,ny=16+Y*.4,8+Y;G.group([(blob([(nx-8,ny-9),(nx+8,ny-5),(nx+24,ny+5),(nx+20,ny+13),(nx+2,ny+12),(nx-8,ny+6)]),'#EE9C78')],[(ell(nx+12,ny+13,13,5),SKD)],sh=.5)
    # the mustache says it all
    m0=(nx+1,ny+13)
    for sg,v in((-1,q['ml']),(1,q['mr'])): G.group([(tube([m0,add(m0,(sg*16,3-v*5)),add(m0,(sg*31,4-v*17)),add(m0,(sg*(40-abs(v)*5),(16 if v<=0 else 8)-v*(40 if v>0 else 26)))],[7,7.6,5.4,1.2]),WH)],[(tube([add(m0,(sg*4,9)),add(m0,(sg*20,11-v*6)),add(m0,(sg*38,18-v*26))],[4,4,2]),WHD)],sh=.6)
    for ex,sg in((-2,-1),(16,1)): G.group([(tube([(ex-9,-18+Y-q['brow']*5+q['ang']*sg*5),(ex+1,-21+Y-q['brow']*6),(ex+10,-18+Y-q['brow']*5-q['ang']*sg*5)],[2.6,4.6,2.6]),WH)],sh=.3)
    if q['hat']: helmet(G,q['hx'][0],q['hx'][1]-27,q['helm'],vane=q['vane'],t=t)
    c.restore()
    if held:
        S=C(20,-2);e,w,g=ik(S,q['hr'],AP1,AP2,q['br']);held(G,out[True][0],out[True][1],w,q['ar'] if q['ar'] is not None else atan2(w[1]-e[1],w[0]-e[0]))
    arm(False)
    if front: front(G,*out[True],*out[False])
    done(c);return out
def lerp2(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def helmet(G,x,y,a=0.,vane=False,t=0):
    """a cracked bell"""
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a))
    if vane: G.group([(tube([(0,-52),(0,-104)],[2.4,2.4]),STD),(blob([(-30,-108,0),(-14,-116),(0,-110),(10,-128,0),(20,-122),(24,-112,0),(14,-106),(4,-98),(-14,-98)]),BR),(poly([(-36,-86),(30,-86),(30,-92),(44,-83),(30,-74),(30,-80),(-36,-80)]),RD)],sh=.4)
    G.group([(blob([(-38,10,0),(-30,-6),(-27,-32),(-14,-52),(0,-56),(14,-52),(27,-32),(30,-6),(38,10,0),(0,15)]),BR),(ell(0,-58,7,7),BRD)],[(blob([(6,-64,0),(16,-30),(14,20,0),(50,20,0),(50,-64,0)]),BRD),(tube([(-40,3),(0,8),(40,3)],[2.4,2.6,2.4]),BRL),(blob([(-22,-34),(-16,-46),(-11,-44),(-17,-30),(-19,-12),(-23,-12)]),BRL),(poly([(14,12),(9,-2),(16,-12),(12,-24),(20,-10),(14,0),(20,13)]),'#5A2F3A')]);c.restore()
def lance(G,w,a,L=250.,b=100.,bend=0.):
    """held at w, points to a. a broom handle with a fork"""
    d=lambda r,o=0.:add(polar(w,a,r),(-sin(a)*o,cos(a)*o));G.group([(tube([d(-b),d(0),d(L*.5,bend*.35),d(L,bend)],[4.6,4.6,4.4,4.]),'#C98B52')],[(tube([d(-b,2.6),d(0,2.6),d(L,bend+2.6)],[1.8,1.8,1.6]),'#96593A')],sh=.7)
    e=d(L,bend);f=lambda r,o:add(polar(e,a,r),(-sin(a)*o,cos(a)*o));G.group([(tube([f(-4,0),f(16,0)],[5,5]),ST)]+[(tube([f(14,0),f(20,o),f(46,o)],[3.2,3.,2.2]),STL) for o in(-9,0,9)],sh=.5);G.group([(tube([f(-14,0),f(-6,0)],[7,7]),RD)],sh=.3)
# ------------------------------------------------------------------ the horse
CB,CBD,CBL='#A9563E','#7C3440','#C97A52';MN='#4B2440'
C0=dict(at=(0.,0.),face=1,ph=None,chew=0.,lid=.45,px=.3,py=0.,ear=0.,tail=0.,neck=0.,sit=0.,sad=True,pr=1.)
def cardo(c,q,t=0,rider=None):
    """legs too short for so much horse. ph: where he is in his step, None: he stands"""
    q={**C0,**q};fig(c,q['at'],q['face']);G=Cut(c,(6.,7.));ph=q['ph'];B=0 if ph is None else -3*abs(sin(ph*2*pi*1.))
    def leg(x,k,far):
        if ph is None: f=(x,0.);u=0.
        else: a=2*pi*(ph+k);f=(x+17*cos(a),-13*max(0.,sin(a)));u=.3*max(0,sin(a))
        cl=CBD if far else CB;G.group([(tube([(x,-66+B),(lerp(x,f[0],.55)+2,-34+B*.5),(f[0],f[1]-10)],[24,16,13]),cl),(move(blob([(-14,-16,0),(-17,0,0),(18,0,0),(14,-16,0)]),f[0],f[1],u),MN)],[(ell(f[0],f[1]-20,18,5),CBL,.6)] if not far else [])
    leg(-62,.5,True);leg(72,0.,True)
    tl=q['tail'];G.group([(tube([(-120,-120+B),(-146,-104+B),(-150-tl*14,-66+B),(-138-tl*26,-34+B)],[9,13,14,3]),MN)])
    ny=q['neck'];hx,hy=150,-196+B+ny*40
    G.group([(blob([(-128,-112+B),(-104,-170+B),(-20,-186+B),(70,-176+B),(120,-140+B),(116,-82+B),(60,-42+B),(-30,-36+B),(-108,-60+B)]),CB),(tube([(84,-128+B),(122,-160+B),(hx-10,hy+6)],[48,38,30]),CB)],[(blob([(-140,-80+B,0),(-60,-66+B),(40,-70+B),(130,-100+B,0),(140,0,0),(-140,0,0)]),CBD,.8),(ell(-52,-150+B,34,14,-.1),CBL,.7)])
    leg(-84,0.,False);leg(50,.5,False)
    # mane, head
    G.group([(blob([(96,-196+B+ny*20),(116,-226+ny*36+B),(146,-242+ny*40+B),(158,-226+ny*40+B),(130,-196+ny*30+B),(104,-160+B),(90,-168+B)]),MN)],sh=.4)
    c.save();c.translate(hx,hy);c.rotate(ny*24);cw=q['chew'];jx=4*sin(cw*2*pi);jy=5*abs(sin(cw*pi*2))
    [G.group([(move(blob([(-7,4,0),(-10,-18),(0,-36,0),(9,-16),(8,4,0)]),x,-26,a+q['ear']*.4),CBD if x<0 else CB)],sh=.4) for x,a in((-8,-.35),(6,.05))]
    G.group([(blob([(4,30),(34+jx,54+jy),(84+jx,62+jy),(100+jx,46+jy),(50,16)]),CBD)]);G.group([(blob([(-30,-18),(-12,-36),(18,-34),(56,-6),(96,12),(112,30),(104,46),(80,52),(44,44),(0,32),(-32,12)]),CB)],[(blob([(74,-10,0),(76,20),(58,64,0),(130,64,0),(130,-10,0)]),CBL),(ell(100,25,4,5.5),MN),(blob([(-40,14,0),(10,22),(60,30),(100,40,0),(-40,60,0)]),CBD,.6)])
    E=ell(14,-12,9,9);G.fill(E,'#FFFFFF')
    def in_(): G.fill(ell(14+q['px']*4,-12+q['py']*4,4.4*q['pr'],5.*q['pr']),DK);G.fill(rrect(0,-30,30,9+q['lid']*18,0),CBD)
    G.clip(E,in_);G.group([(blob([(-14,-30),(4,-44),(24,-34),(30,-14,0),(16,-24),(4,-20),(-6,-10,0)]),MN)],sh=.4)
    if cw: G.group([(tube([(96+jx,50+jy),(118+jx,44+jy*2),(130+jx,52+jy*2)],[2,1.8,1.4]),'#F3CF66'),(tube([(94+jx,53+jy),(114+jx,60+jy*2)],[2,1.4]),'#F3CF66')],sh=0)
    c.restore()
    if q['sad']: G.group([(blob([(-62,-186+B,0),(-48,-196+B),(16,-194+B),(34,-184+B,0),(40,-140+B,0),(-56,-142+B,0)]),RD)],[(tube([(-60,-150+B),(42,-148+B)],[4,4]),BR),(blob([(10,-200+B,0),(16,-140+B,0),(50,-140+B,0),(50,-200+B,0)]),RDD,.6)])
    if rider: rider(G,(-12.,-192.+B))
    done(c)
# ------------------------------------------------------------------ the windmill
WA,WAD,WAL='#F6EADB','#C9A9B4','#FFF8EC';RF,RFD='#4F4C86','#36315F';WO,WOD='#A4683F','#74432F';CL,CLD='#F3D9A8','#D3A27C';SN,SND='#C7AEB2','#97788C'
HOUSE=[(-pi/4,0.),(pi/4,0.),(3*pi/4,0.),(-3*pi/4,0.)]
A0=dict(at=(0.,0.),sit=0.,lift=0.,tilt=0.,fl=(-86.,0.,0.),fr=(86.,0.,0.),arms=HOUSE,hands=['flach']*4,ha=[0.,0.,0.,0.],eye=(0.,0.),px=0.,py=0.,pr=1.,lid=0.,ang=0.,door=0.,vane=True,vr=0.,cloth=(1,1,1,1),roof=0.,sq=1.,spin=0.,big=(1.,1.,1.,1.))
HUB=(0.,-336.);U1,U2=176.,176.
def hubw(q): 
    x,y=q['at'];return add((x,y-q['lift']),rot((0.,HUB[1]*q['sq']),q['tilt']))
def armpt(q,i):
    """shoulder, elbow, wrist, in the world"""
    a,b=q['arms'][i];a+=q['spin'];h=hubw(q);k=q['big'][i];s=polar(h,a,26);e=polar(s,a,U1*k);return s,e,polar(e,a+b,U2*k),a+b
def aspa(c,q,lint=None,t=0,back=None,hold=None):
    """arms: [(direction of the upper arm, how far the elbow bends)] right up, right down, left down, left up. hold: {arm: draw(G,wrist,angle)}"""
    q={**A0,**q};c.saveLayer(None,None);G=Cut(c,(10.,12.));x0,y0=q['at'];L=q['lift'];T=lambda x,y:add((x0,y0-L),rot((x,y*q['sq']),q['tilt']))
    def leg(sg,F):
        P=T(sg*76,-34);f=(x0+F[0],y0+F[1]);an=add(f,rot((0,-40),F[2]));k,e,g=ik(P,an,max(60.,L*.52),max(60.,L*.52),-sg,1.4);G.group([(tube([P,k,e],[52,44,42]),SN)],[(tube([add(P,(24*1,0)),add(k,(22,0)),add(e,(20,0))],[26,24,22]),SND,.8)]+[(tube([add(lerp2(P,e,u),(-52,v)),add(lerp2(P,e,u),(52,v))],[2.,2.]),SND) for u,v in((.3,0),(.62,4),(.9,0))])
        G.group([(move(blob([(-60,-42,0),(-68,-8),(-62,0,0),(62,0,0),(68,-10),(56,-44,0),(0,-52)]),*f,F[2]),SN)],[(move(blob([(16,-60,0),(24,-20),(20,6,0),(80,6,0),(80,-60,0)]),*f,F[2]),SND,.8)]+[(move(tube([(u,-26),(u+2,2)],[3,3]),*f,F[2]),SND) for u in(-30,2,34)])
    if L>4 or q['sit']>.5: leg(-1,q['fl']);leg(1,q['fr'])
    back and back(G)
    BL=lambda P:blob([T(*p[:2])+tuple(p[2:]) for p in P]);PL=lambda P:poly([T(*p) for p in P])
    # the tower
    G.group([(BL([(-150,0,0),(-140,-120),(-116,-380),(-104,-566,0),(104,-566,0),(116,-380),(140,-120),(150,0,0),(0,8)]),WA)],[(BL([(56,-600,0),(58,-300),(44,20,0),(200,20,0),(200,-600,0)]),WAD),(BL([(-200,-46,0),(-60,-40),(60,-44),(200,-40,0),(200,40,0),(-200,40,0)]),SN)]+[(BL([(x,y,0),(x+w,y,0),(x+w,y-15,0),(x,y-15,0)]),cl,.55) for x,y,w,cl in((-108,-150,40,WAD),(-64,-172,30,WAD),(-96,-480,34,WAD),(-56,-300,28,WAD),(66,-210,34,SND),(80,-470,26,SND),(-120,-96,26,WAD),(74,-330,26,SND),(-30,-520,30,WAD))])
    # the doorway: what is left between its knees
    G.group([(BL([(-40,2,0),(-40,-86),(-26,-116),(0,-124),(26,-116),(40,-86),(40,2,0)]),DK)],sh=.5);d=q['door'];w=80*(1-.7*d);G.group([(BL([(-40,2,0),(-40,-84),(-40+w*.18,-110),(-40+w*.5,-119),(-40+w*.82,-110),(-40+w,-84),(-40+w,2,0)]),WO)],[(PL([(-40+w*u-1.6,-130),(-40+w*u+1.6,-130),(-40+w*u+1.6,4),(-40+w*u-1.6,4)]),WOD) for u in(.28,.52,.76)]+[(ell(*T(-40+w*.86,-54),5,5),BR)],sh=.4)
    # roof
    ro=q['roof'];c.save();o=T(0,-566);c.translate(*o);c.rotate(math.degrees(q['tilt']+ro*.12));c.translate(ro*8,-abs(ro)*10)
    if q['vane']: G.group([(tube([(0,-150),(0,-226)],[3.4,3.4]),STD),(poly([(-52*cos(q['vr']),-196),(44*cos(q['vr']),-196),(44*cos(q['vr']),-204),(64*cos(q['vr']),-192),(44*cos(q['vr']),-180),(44*cos(q['vr']),-188),(-52*cos(q['vr']),-188)]),RD),(move(blob([(-34,-216,0),(-16,-226),(0,-220),(12,-242,0),(24,-234),(28,-222,0),(16,-214),(6,-206),(-16,-206)]),0,0,0.,cos(q['vr']) or .01,1.),BR)],sh=.4)
    G.group([(blob([(-140,6,0),(-118,-16),(-60,-96),(-14,-158),(0,-164),(14,-158),(60,-96),(118,-16),(140,6,0),(0,18)]),RF)],[(blob([(20,-170,0),(44,-70),(60,30,0),(170,30,0),(170,-170,0)]),RFD)]+[(tube([(-130+u*8,-6-u*34),(0,4-u*36),(130-u*8,-6-u*34)],[2.4,2.6,2.4]),RFD) for u in(.35,1.2,2.1,3.)]);c.restore()
    # its eyes: two windows with shutters
    for i,sg in enumerate((-1,1)):
        wx,wy=sg*47,-492;w_,h_=25,31;fr=BL([(wx-w_-8,wy+h_+8,0),(wx-w_-8,wy-h_+4),(wx,wy-h_-12),(wx+w_+8,wy-h_+4),(wx+w_+8,wy+h_+8,0)]);G.group([(fr,WO)],[(PL([(wx-60,wy+h_+1),(wx+60,wy+h_+1),(wx+60,wy+60),(wx-60,wy+60)]),WOD)],sh=.4);E=BL([(wx-w_,wy+h_,0),(wx-w_,wy-h_+6),(wx,wy-h_-4),(wx+w_,wy-h_+6),(wx+w_,wy+h_,0)]);op=q['eye'][i];G.fill(E,DK)
        if op>.02:
            G.fill(E,'#FFF6DC')
            def in_(): r=11.5*q['pr'];o=T(wx+q['px']*10,wy+4+q['py']*13);G.fill(ell(o[0],o[1],r,r*1.15),DK);G.fill(ell(o[0]-r*.3,o[1]-r*.4,r*.3,r*.3),'#FFF6DC');yy=-h_-8+q['lid']*2*h_;g=q['ang']*sg*14;G.fill(PL([(wx-50,wy-70),(wx+50,wy-70),(wx+50,wy+yy-g),(wx-50,wy+yy+g)]),RF)
            G.clip(E,in_)
        # two leaves each, they open to the sides
        for s2 in(-1,1):
            hx=wx+s2*(w_+3);ww=(w_+2)*(1-op*1.75);G.group([(PL([(hx,wy+h_+2),(hx-s2*ww,wy+h_+2+op*4),(hx-s2*ww,wy-h_+2-op*7-(5 if op<.4 else 0)),(hx,wy-h_+5)]),'#C9503F' if (op<.55) else '#A83A3C')],[(PL([(hx-s2*ww*.2,wy+h_-10-k*13),(hx-s2*ww*.8,wy+h_-10-k*13),(hx-s2*ww*.8,wy+h_-15-k*13),(hx-s2*ww*.2,wy+h_-15-k*13)]),'#8E2B38') for k in range(4)],sh=.35)
    # arms
    def sail(i):
        s,e,w,aw=armpt(q,i);a=q['arms'][i][0]+q['spin'];sd=(1,-1,1,-1)[i]
        def panel(p,r,a_,u0,u1,wd):
            d=lambda u,o:add(lerp2(p,r,u),(-sin(a_)*o*sd,cos(a_)*o*sd))
            if q['cloth'][i]: G.group([(poly([d(u0,6),d(u1,6),d(u1,wd),d(u0,wd)]),CL)],[(poly([d(u0,wd*.62),d(u1,wd*.62),d(u1,wd*.84),d(u0,wd*.84)]),RD),(poly([d(u0,wd*.84),d(u1,wd*.84),d(u1,wd),d(u0,wd)]),CLD,.6)],sh=.8)
            n=4;G.group([(tube([d(lerp(u0,u1,k/n),2),d(lerp(u0,u1,k/n),wd+3)],[3.2,2.8],False),WO) for k in range(n+1)]+[(tube([d(u0,wd+1),d(u1,wd+1)],[3.,3.],False),WO)]+([(tube([d(u0,wd*.5),d(u1,wd*.5)],[2.4,2.4],False),WO)] if not q['cloth'][i] else []),sh=.4)
        panel(s,e,a,.24,.97,66);panel(e,w,aw,.05,.80,60)
        G.group([(p,WO) for p in handp(w,aw+q['ha'][i],q['hands'][i],1.75,1)],sh=.8)
        G.group([(tube([s,e,w],[11,10,8.5],False),WO)],[(tube([add(s,(3,4)),add(e,(3,4)),add(w,(3,4))],[5,5,4],False),WOD)],sh=.8);G.group([(ell(*e,14,14),WOD)],[(ell(e[0]-3,e[1]-3,6,6),WO)],sh=.3)
        if hold and i in hold: hold[i](G,w,aw+q['ha'][i])
    for i in(2,1,3,0): sail(i)
    h=hubw(q);G.group([(ell(*h,30,30),WOD),(ell(h[0]-2,h[1]-2,22,22),WO)],[(ell(h[0]-6,h[1]-6,9,9),'#C98B5A')],sh=.6);c.restore()
# ------------------------------------------------------------------ the postman and his bicycle
NV,NVD,NVL='#3D5C9E','#2B3F78','#6C8CC8';YL,YLD='#F0B93A','#C0832C'
S0=dict(at=(0.,0.),face=1,pel=(0.,-190.),chest=(8.,-262.),head=(18.,-318.),nod=0.,tilt=0.,hl=(-20.,-180.),hr=(34.,-180.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,fl=(-20.,0.,0.),fr=(22.,0.,0.),kn=1,lid=.3,px=.4,py=0.,pr=1.,brow=0.,m=dict(w=8.,o=0.,c=0.),cap=True,capx=(0.,0.,0.),bag=True)
LS1,LS2=98.,96.
def pcap(G,x,y,a=0.,s=1.):
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(blob([(-28,2,0),(-32,-14),(-22,-26),(4,-28),(28,-22),(32,-10),(28,3,0)]),NV)],[(blob([(6,-34,0),(12,-10),(8,8,0),(50,8,0),(50,-34,0)]),NVD),(tube([(-32,-2),(34,-1)],[4.4,4.4]),YL)],sh=.5);G.group([(blob([(12,0,0),(34,1),(50,8),(44,12),(16,7,0)]),DK)],sh=.3);G.group([(ell(14,-13,5,6),YL)],sh=.2);c.restore()
def sello(c,q,lint=None,t=0,held=None,front=None):
    q={**S0,**q};fig(c,q['at'],q['face']);G=Cut(c,(5.,6.));px,py=q['pel'];cx,cy=q['chest'];hx,hy=q['head'];ax=atan2(cy-py,cx-px)+pi/2;C=lambda x,y:add((cx,cy),rot((x,y),ax));out={}
    def leg(far,F):
        P=(px+(-6 if far else 6),py);an=add((F[0],F[1]),rot((0,-16),F[2]));k,e,g=ik(P,an,LS1,LS2,-1*q['kn'],1.2);lint and lint.bone(t,'sello leg',g,1.18);cl=NVD if far else NV;G.group([(p_,cl2) for p_,cl2 in((move(blob([(-14,-18,0),(-17,-4),(-14,0,0),(38,0,0),(38,-8),(18,-16),(10,-18,0)]),F[0],F[1],F[2]),DK),)],sh=.4);G.group([(tube([P,k,e],[17,12,10]),cl)],[(tube([add(P,(6,0)),add(k,(6,3)),add(e,(5,0))],[8,6,5]),NVD,.7)]+([(tube([add(e,(-14,-9)),add(e,(14,-9))],[3,3]),RD)] if not far else []))
    def arm(far):
        h,k_,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if far else (q['hr'],q['kr'],q['ar'],q['br']);S=C(-12,-2) if far else C(10,0);e,w,g=ik(S,h,60,56,bd);lint and lint.bone(t,'sello arm %d'%far,g,1.13);aa=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[far]=(w,aa);cl=NVD if far else NV;G.group([(p,SKD if far else SK) for p in handp(w,aa,k_,.74,1 if far else -1)],sh=.6);G.group([(tube([S,e,w],[15,12,11]),cl)],[(tube([add(S,(4,7)),add(e,(4,7)),add(w,(2,6))],[6,5,4]),NVD,.8),(tube([add(w,rot((-4,-13),aa)),add(w,rot((-4,13),aa))],[3,3]),YL)],root=[(S[0],S[1],14)])
    arm(True);leg(True,q['fl']);leg(False,q['fr']);G.group([(tube([C(0,-2),((cx+px)/2+2,(cy+py)/2),(px,py)],[25,24,19]),NV)],[(tube([C(24,-24),((cx+px)/2+26,(cy+py)/2),(px+22,py+16)],[14,15,13]),NVD),(tube([C(-26,12),C(28,16)],[1,1]),NVD)]+[(ell(*C(7,y),3.2,3.2),YL) for y in(0,20,40)])
    if q['bag']: b=C(-20,56);G.group([(tube([C(16,-18),C(-6,20),b],[4,4,4]),YLD)],sh=.4);G.group([(move(rrect(-26,-10,52,44,7),b[0]-4,b[1]),YL)],[(move(blob([(-30,-14,0),(30,-14,0),(30,8,0),(0,18),(-30,8,0)]),b[0]-4,b[1]),'#FBD36B'),(move(rrect(10,-12,30,60,0),b[0]-4,b[1]),YLD,.5)])
    c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']+q['nod']*.25));Y=q['nod']*4;G.group([(tube([(-6,20),(-10,40)],[9,10]),SKD)],sh=0);G.group([(blob([(-24,-22),(-26,6),(-14,30),(8,32),(20,20),(23,-4),(20,-24)]),SK),(ell(-18,2,6,9),SK)],[(blob([(8,-30,0),(12,0),(4,40,0),(40,40,0),(40,-30,0)]),SKD,.5)],sh=.7);G.group([(blob([(-28,-20,0),(-28,6),(-19,10,0),(-14,-8),(-4,-20,0)]),'#7A3B33')],sh=.2)
    for i,(ex,ey) in enumerate(((-2,-5+Y),(14,-5+Y))):
        E=ell(ex,ey,7.6,8.6);G.fill(E,'#FFFFFF')
        def in_(): r=3.5*q['pr'];G.fill(ell(ex+q['px']*3.8,ey+q['py']*4.6,r,r*1.15),DK);G.fill(rrect(ex-14,ey-24,28,24-8.6+q['lid']*17,0),SKD)
        G.clip(E,in_)
    for ex in(-3,15): G.group([(tube([(ex-8,-17+Y-q['brow']*6),(ex+1,-19+Y-q['brow']*7),(ex+8,-17+Y-q['brow']*6)],[1.8,3,1.8]),'#7A3B33')],sh=0)
    m=q['m'];G.group([(blob([(8,4+Y),(24,2+Y),(44,8+Y),(42,15+Y),(20,15+Y),(8,12+Y)]),'#EE9C78')],[(ell(28,16+Y,18,4),SKD)],sh=.5)
    if m['o']>.05: G.fill(ell(9,24+Y,m['w']*.7,8*m['o']),'#5B1F35')
    else: G.line([(9-m['w'],23+Y-m['c']*3),(9,24+Y+m['c']*2),(9+m['w'],23+Y-m['c']*3)],3.2,DK,(.6,.6))
    if q['cap']: pcap(G,q['capx'][0]-2,-20+q['capx'][1],q['capx'][2])
    else: G.group([(blob([(-28,-14,0),(-28,-30),(-8,-38),(16,-32),(22,-20,0),(4,-24),(-14,-20)]),'#7A3B33')],sh=.3)
    c.restore()
    if held: S=C(10,0);e,w,g=ik(S,q['hr'],60,56,q['br']);held(G,w,q['ar'] if q['ar'] is not None else atan2(w[1]-e[1],w[0]-e[0]))
    arm(False);front and front(G,*out[True],*out[False]);done(c);return out
def bike(c,x,y,rt=0.,a=0.,f=1,cr=0.,lean=0.):
    """small wheels. rt: how far it has rolled (rad), cr: crank"""
    c.saveLayer(None,None);c.save();c.translate(x,y);c.scale(f,1);c.rotate(math.degrees(a));c.skew(lean,0);G=Cut(c,(4.,5.));R=34.;A,B=(-62.,-R),(66.,-R);K=(-6.,-R-2);S=(-26.,-96.);H=(52.,-104.);K_=lambda p,w,cl:c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=w))
    for w in(A,B):
        K_(ell(*w,R-4,R-4),7,DK);K_(ell(*w,R-8,R-8),2.4,STL);[G.line([polar(w,rt+i*pi/4,R-8),polar(w,rt+i*pi/4+pi,R-8)],1.6,STL,(1,1),sm=False) for i in range(4)];G.fill(ell(*w,5,5),STD)
    G.group([(tube(p,[4.4]*len(p),False),RD) for p in([A,K,S,A],[K,(50.,-88.),(-22.,-82.)],[B,(56.,-70.),H])],sh=.5);G.fill(ell(*K,13,13),STD);G.group([(tube([(S[0]+2,S[1]),(S[0]-1,S[1]-13)],[3.6,3.6]),STD),(blob([(-48,-108),(-44,-118),(-22,-117),(2,-111),(-14,-106)]),DK),(tube([H,(44,-118),(28,-120)],[3.6,3.6,4.6]),DK)],sh=.4);G.group([(rrect(60,-112,24,18,3),YL)],sh=.4)
    for k in(0,pi): e=polar(K,cr+k,17);G.group([(tube([K,e],[3.2,3.2]),STL),(rrect(e[0]-10,e[1]-3,20,6,2),DK)],sh=.2)
    c.restore();c.restore()
def pedal(x,y,cr,k,f=1): return (x+f*(-6+17*cos(cr+k)),y-36+17*sin(cr+k))
def riding(x,y,cr,f=1,**k):
    """he on it: feet on the pedals, hands on the bar"""
    p1,p2=(-6+17*cos(cr),-36+17*sin(cr)),(-6-17*cos(cr),-36-17*sin(cr));b=2*sin(cr*2);r=dict(S0,at=(x,y),face=f,pel=(-28.,-132.+b*.4),chest=(4.,-206.+b*.4),head=(28.,-258.+b),fl=(p2[0]-6,p2[1]-3,.1),fr=(p1[0]-6,p1[1]-3,.1),hl=(26.,-126.),hr=(24.,-122.),kl='faust',kr='faust',al=.2,ar=.2,bl=1,br=1);r.update(k);return r
# ------------------------------------------------------------------ the girl
BV,BVD,BVL='#8C5A3A','#643A33','#B57E4C'
V0=dict(at=(0.,0.),face=1,nod=0.,tilt=0.,lid=.2,px=.4,py=0.,pr=1.,brow=0.,m=dict(w=7.,o=0.,c=.4),hr=(20.,-60.),kr='griff',ar=None,bite=0.,puff=0.,sit=True,cheek=0.)
def breva(c,q,t=0,held=None):
    q={**V0,**q};fig(c,q['at'],q['face']);G=Cut(c,(5.,6.));s=q['sit']
    if s: G.group([(tube([(x,-20),(x+18,-4),(x+20,26+3*sin(t*.12+x))],[8,8,7]),'#C98B62') for x in(-8,14)]+[(move(blob([(-9,-6,0),(-10,4),(22,4),(18,-4),(8,-10,0)]),x+21,30+3*sin(t*.12+x)),DK) for x in(-8,14)])
    else: G.group([(move(blob([(-9,-12,0),(-10,0,0),(22,0,0),(18,-8),(8,-14,0)]),x,0),DK) for x in(-14,10)])
    G.group([(blob([(-50,-2,0),(-46,-40),(-24,-84),(0,-94),(24,-84),(46,-40),(52,-2,0),(26,4),(0,0),(-26,4)]),BV)],[(blob([(14,-100,0),(22,-50),(20,10,0),(80,10,0),(80,-100,0)]),BVD),(tube([(-54,-14),(0,-8),(56,-14)],[3,3,3]),YL)])
    c.save();c.translate(2,-118);c.rotate(math.degrees(q['tilt']+q['nod']*.25));Y=q['nod']*4
    G.group([(blob([(-30,-10),(-34,16),(-20,32),(4,35),(26,28),(33,8),(28,-14)]),MN)],sh=.4);G.group([(blob([(-24,-18),(-26,8),(-12,27),(8,29),(25,17),(27,-6),(20,-20)]),SK)],[(blob([(14,-30,0),(18,4),(8,40,0),(50,40,0),(50,-30,0)]),SKD,.5)],sh=.5);[G.fill(ell(x,12+Y,6,4.4),'#E0705A',.7) for x in(-9,21)]
    for ex,ey in((-3,-1+Y),(15,-1+Y)):
        E=ell(ex,ey,7.4,8.8);G.fill(E,'#FFFFFF')
        def in_(): r=4.1*q['pr'];G.fill(ell(ex+q['px']*3.4,ey+q['py']*4.4,r,r*1.15),DK);G.fill(rrect(ex-14,ey-24,28,24-8.8+q['lid']*17.6,0),SKD)
        G.clip(E,in_)
    G.group([(ell(12,8+Y,5,4.4),'#EE9C78')],sh=.2);m=q['m']
    if m['o']>.05: G.fill(ell(7,18+Y,m['w']*.7,7*m['o']),'#5B1F35')
    else: G.line([(7-m['w'],17+Y-m['c']*3),(7,18+Y+m['c']*2),(7+m['w'],17+Y-m['c']*3)],3.,DK,(.6,.6))
    if q['cheek']: G.group([(ell(25,13+Y+2*sin(t*.9),8,7),SK)],sh=.3)
    [G.group([(tube([(ex-7,-13+Y-q['brow']*5),(ex+1,-15+Y-q['brow']*6),(ex+7,-13+Y-q['brow']*5)],[1.8,2.8,1.8]),MN)],sh=0) for ex in(-4,16)]
    G.group([(blob([(-54,-14),(-30,-23),(0,-25),(32,-23),(56,-13),(30,-9),(-28,-9)]),'#5F7A54'),(blob([(-30,-18,0),(-26,-46),(-4,-56),(20,-48),(29,-18,0)]),'#5F7A54')],[(blob([(8,-70,0),(12,-20),(14,0,0),(70,0,0),(70,-70,0)]),'#45593F'),(tube([(-34,-22),(0,-26),(34,-22)],[4,4,4]),RD)],sh=.6);c.restore()
    S=(24,-72);h=q['hr'];e,w,g=ik(S,h,34,32,1 if h[1]<-84 else -1);aa=q['ar'] if q['ar'] is not None else atan2(w[1]-e[1],w[0]-e[0]);held and held(G,w,aa);G.group([(p,SK) for p in handp(w,aa,q['kr'],.55,-1)],sh=.5);G.group([(tube([S,e,w],[13,11,9]),BVL)],[(tube([add(S,(3,6)),add(e,(3,6)),add(w,(2,5))],[5,4,3]),BVD,.7)],root=[(S[0],S[1],12)]);done(c)
def apple(G,x,y,r=13.,b=0): G.group([(ell(x,y,r,r*.96),RD)],[(ell(x+5,y+4,r,r),RDD,.6)]+([(ell(x+r*.9,y-r*.4,r*.62,r*.62),'#F9E3B0')] if b>0 else [])+([(ell(x-r*.3,y-r*.9,r*.5,r*.5),'#F9E3B0')] if b>1 else []),sh=.4)
if __name__=='__main__':
    S=skia.Surface(3400,1800);c=S.getCanvas();c.clear(col('#F08A4B'))
    c.drawRect(skia.Rect.MakeLTRB(0,900,3400,1800),skia.Paint(Color=col('#7A3F6B')))
    perol(c,dict(at=(160.,880.)),held=lambda G,a,b,w,an:lance(G,w,-pi/2+.05,210,150));c.save();c.translate(560,880);c.scale(1.9,1.9);perol(c,dict(P0,head=(12.,-276.),mr=1.,ml=.2,brow=1.,hr=(70.,-190.)),held=lambda G,a,b,w,an:lance(G,w,-.3,160,60));c.restore()
    perol(c,dict(at=(980.,880.),pel=(0.,-120.),chest=(40.,-186.),head=(74.,-236.),ml=-1.,mr=-1.,lid=-.2,pr=.7,hr=(100.,-170.),ar=.1,fl=(-70.,0.,0.),fr=(50.,0.,0.),vane=True,cape=1.),held=lambda G,a,b,w,an:lance(G,w,.05,210,100))
    cardo(c,dict(at=(1340.,880.),chew=.3));cardo(c,dict(at=(1740.,880.),face=-1,ph=.2,lid=.1))
    sello(c,dict(at=(2050.,880.)));bike(c,2350,880,.3,0.,1,.6);sello(c,riding(2350,880,.6));breva(c,dict(at=(2620.,880.),sit=False),held=lambda G,w,a:apple(G,w[0]+12,w[1]-4,13,1));c.save();c.translate(2900,880);c.scale(2,2);breva(c,dict(V0,cheek=1));c.restore()
    c.save();c.translate(0,900);c.scale(.95,.95);aspa(c,dict(at=(480.,920.)));aspa(c,dict(at=(1500.,920.),lift=170.,fl=(-110.,0.,0.),fr=(120.,0.,0.),tilt=.06,eye=(1.,1.),px=.6,py=.6,arms=[(-.9,-.9),(.5,.9),(2.4,.6),(-2.4,1.1)],hands=['offen','zeig','faust','offen'],roof=.5));aspa(c,dict(at=(2700.,920.),lift=120.,eye=(1.,.6),px=-.5,lid=.3,ang=.4,arms=[(-.2,1.8),(.9,-1.8),(2.,.4),(-2.9,-.6)],hands=['finger','faust','flach','offen'],cloth=(1,1,0,1)));c.restore()
    im=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];cv2.imwrite('/tmp/tilt.jpg',cv2.resize(im,(2550,1350),interpolation=cv2.INTER_AREA),[1,92])
