"""club_cast.py: Bad Luck Club, new. Bartek, the size of a wardrobe, a Jinx out of two broken things, the ugliest cup in the block, a grandmother.
(0,0) is the ground between the feet, up is minus. python3 club_cast.py -> /tmp/club.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon']
import toon
from toon import *
INKF='#2B1730'
SW,SWD,SWL='#D9573F','#A93A3A','#EE7A55';ST_,STD='#F3DDB3','#CFAE8C';SKN,SKND,SKNL='#F5C49C','#DD9673','#FBD9B6';BE,BED,BEL='#2F7D8C','#1F5A6E','#4DA3A8';HAIR='#5A2F2A'
TR,TRD='#3C3A68','#2B2850';SL,SLD='#8A5A8F','#673E70';AP,APD='#F6EBD3','#D9C3B0';FLW,FLR='#E98A8F','#7DAF7A'
PO,POD,POB,POB2='#F4F6FB','#C6D2EA','#2B4FB0','#5F86DB';GL,GLD='#CFE9EE','#92C2D2'
toon.HA.update(pinz=((.72,.10,.0),.22,(-.42,1.05)),kelle=((.30,.34,.40),.05,(-1.25,.1)),eins=((0.,1.,1.),.02,(-.5,.9)),zwei=((0.,0.,1.),.10,(-.5,.9)),drei=((0.,.0,.0),.20,(-.5,.9)))
def G_(c,lw,ink=INKF): return Pic(c,lw,(0.8,1.2),ink)
# ------------------------------------------------------------------ Bartek
B0=dict(at=(0.,0.),face=1,yaw=.0,nod=0.,tilt=0.,pel=(0.,-118.),chest=(0.,-350.),head=(0.,-500.),sq=1.,puff=0.,
 lid=(.12,.12),low=0.,px=0.,py=0.,pr=1.,eye=1.,brow=0.,ang=0.,m=dict(w=30.,o=0.,c=.0,x=0.,tee=0.),cheek=.55,ear=0.,pom=0.,sweat=0.,fat=0.,red=0.,
 hl=(-150.,-190.),hr=(150.,-190.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,lb=False,rb=False,
 fl=(-62.,0.,0.),fr=(62.,0.,0.),apron=True,hat=True)
BA1,BA2=118.,112.
def slipper(x,y,a,fl=1): return move(blob([(p[0]*fl,p[1])+tuple(p[2:]) for p in[(-30,-36,0),(-40,-14),(-34,0),(4,2),(50,1),(66,-10),(58,-30),(30,-40,0)]]),x,y,a)
def flower(G,x,y,r,cl=FLW):
    for i in range(5): G.fill(ell(*polar((x,y),i*2*pi/5-pi/2,r*.85),r*.62,r*.62),cl)
    G.fill(ell(x,y,r*.42,r*.42),'#F7D36B')
def bartek(c,q,lw=5.,lint=None,t=0,held=None,hand=None):
    """held(G,wl,al,wr,ar): drawn between body and arms. hand: between the arms' forearms and the fingers' front (on top of all)"""
    q={**B0,**q};G=G_(c,lw);f=q['face'];x0,y0=q['at'];c.save();c.translate(x0,y0);c.scale(f,1.)
    px,py=q['pel'];cx,cy=q['chest'];hx,hy=q['head'];ax=atan2(cy-py,cx-px)+pi/2;pf=q['puff'];C=lambda x,y:add((cx,cy),rot((x,y),ax));Pp=lambda x,y:add((px,py),rot((x,y),ax*.4))
    def leg(sg,F):
        P=Pp(sg*62,14);an=add((F[0],F[1]),rot((-4,-34),F[2]));k,e,g=ik(P,an,52,50,sg,1.5);lint and lint.bone(t,'leg %d'%sg,g,1.45);G.group([(tube([P,k,e],[46,42,36]),TR),(slipper(F[0],F[1],F[2],1 if sg*1.>0 else -1),SL)],[(tube([add(P,(sg*24,0)),add(k,(sg*22,0)),add(e,(sg*20,0))],[20,18,14]),TRD),(slipper(F[0]+4*sg,F[1]+18,F[2],1 if sg>0 else -1),SLD)])
    md=q.get('arms');md!='only' and (leg(-1,q['fl']),leg(1,q['fr']))
    S={-1:C(-132,-34),1:C(132,-34)};out={}
    def arm(sg,front=True):
        h,kind,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);s=S[sg];e,w,g=ik(s,h,BA1,BA2,bd);lint and lint.bone(t,'arm %d'%sg,g,1.12);aa=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[sg]=(w,aa)
        u=lambda k:(lerp(e[0],w[0],k),lerp(e[1],w[1],k));el=u(.20)
        # the arm: skin first, the sleeve rolled up over the elbow
        G.group([(p,SKN) for p in handp(w,aa,kind,1.72,-1 if sg>0 else 1)]+[(tube([e,u(.5),w],[31,28,21]),SKN)],[(tube([add(u(.2),rot((0,-20 if False else 20),atan2(w[1]-e[1],w[0]-e[0]))),add(u(1.),rot((0,18),atan2(w[1]-e[1],w[0]-e[0])))],[15,10]),SKND)])
        T=tube([s,e,el],[52,41,37]);sh=[]
        for k in(.74,):
            m=(lerp(s[0],e[0],k),lerp(s[1],e[1],k));d=atan2(e[1]-s[1],e[0]-s[0]);sh.append((tube([add(m,rot((-3,-60),d)),add(m,rot((7,0),d)),add(m,rot((-3,60),d))],[13,13,13]),ST_))
        d=atan2(e[1]-s[1],e[0]-s[0]);sh.append((tube([add(s,rot((0,36),d) if cos(d)>0 or True else 0),add(e,rot((0,34),d))],[22,18]),SWD,.55));G.group([(T,SW)],sh,root=[] if q.get('back') or q['lb' if sg<0 else 'rb'] else [(s[0]-sg*10,s[1]-10,74)])
        d=atan2(w[1]-e[1],w[0]-e[0]);G.group([(tube([add(el,rot((0,-34),d)),add(el,rot((6,0),d)),add(el,rot((0,34),d))],[15,15,15]),SWL)],[(tube([add(el,rot((4,8),d)),add(el,rot((4,40),d))],[18,18]),SW)],lw=lw*.9)
    if md=='only': arm(-1);arm(1);hand and hand(G,*out[-1],*out[1]);c.restore();return out
    bk=q.get('back')
    if md!='no' and (q['lb'] or bk): arm(-1)
    if md!='no' and (q['rb'] or bk): arm(1)
    if bk and held: held(G,*out[-1],*out[1])
    # the wardrobe
    w=1+.07*pf;bd=blob([Pp(-128*w,30),Pp(-142*w,-60),C(-168*w,70),C(-172*w,-20),C(-140*w,-84),C(-70,-104),C(70,-104),C(140*w,-84),C(172*w,-20),C(168*w,70),Pp(142*w,-60),Pp(128*w,30),Pp(0,42)])
    G.group([(bd,SW)],[(tube([C(-220,y+0),C(0,y+16),C(220,y+0)],[17,17,17]),ST_) for y in(-34,58,150)]+[(blob([C(96,-160,)+(0,),C(118,-40),C(108,90),Pp(84,-20),Pp(70,70)+(0,),Pp(260,70)+(0,),C(260,-160)+(0,)]),SWD,.55)])
    if bk:
        ye=C(0,60)
        for sg in(-1,1): G.line([C(sg*58,-98),C(sg*20,-20),ye],12,INKF,(1,1));G.line([C(sg*58,-98),C(sg*20,-20),ye],6,AP,(1,1))
        G.line([C(-168,70),ye,C(168,70)],14,INKF,(1,1));G.line([C(-168,70),ye,C(168,70)],8,AP,(1,1))
        G.group([(blob([ye,add(ye,(-22,-26)),add(ye,(-54,-16)),add(ye,(-48,14)),add(ye,(-20,14))]),AP),(blob([ye,add(ye,(22,-26)),add(ye,(54,-16)),add(ye,(48,14)),add(ye,(20,14))]),AP),(tube([ye,add(ye,(-14,40)),add(ye,(-26,74))],[7,8,8]),AP),(tube([ye,add(ye,(12,40)),add(ye,(20,68))],[7,8,8]),AP),(ell(*ye,11,10),AP)],[(ell(ye[0]+4,ye[1]+5,9,7),APD)],lw=lw*.8)
    elif q['apron']:
        ap=blob([C(-74,16)+(0,),C(74,16)+(0,),C(92,120),Pp(118,-10),Pp(110,62)+(0,),Pp(0,72),Pp(-110,62)+(0,),Pp(-118,-10),C(-92,120)]);c.save();G.line([C(-74,18),C(-58,-40),C(-46,-98)],11,INKF,(1,1));G.line([C(74,18),C(58,-40),C(46,-98)],11,INKF,(1,1));G.line([C(-74,18),C(-58,-40),C(-46,-98)],5,AP,(1,1));G.line([C(74,18),C(58,-40),C(46,-98)],5,AP,(1,1));c.restore()
        G.group([(ap,AP)],[(blob([C(56,0)+(0,),C(70,120),Pp(82,20),Pp(60,90)+(0,),Pp(180,90)+(0,),C(180,0)+(0,)]),APD)],lw=lw*.8)
        def fl_():
            for i,(x,y) in enumerate(((-40,40),(30,62),(-62,112),(10,130),(66,140),(-30,196),(44,206),(-84,220),(92,214))): flower(G,*C(x,y),9 if i%2 else 7,(FLW,'#8FB9C9')[i%2])
        G.clip(ap,fl_);p0=C(0,168);G.group([(blob([C(-52,150)+(0,),C(52,150)+(0,),C(50,204),C(0,216),C(-50,204)]),APD)],lw=lw*.6);G.line([C(-52,160),C(0,163),C(52,160)],4,'#C9756F',(1,1))
    # head
    c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));sq=q['sq'];c.scale(1/sq**.5,sq);yw,nd=q['yaw'],q['nod'];er=q['ear'];X=yw*30;Y=nd*18
    hd=blob([(-80,-28),(-74,-72),(0,-92),(74,-72),(80,-28),(92,28),(70,68),(0,80),(-70,68),(-92,28)]);ears=[move(ell(0,0,21*(1-.35*max(0,sg*yw)),28,.12*sg),sg*(94-6*abs(yw))-yw*16,4+Y*-.5-er*7,sg*er*.35) for sg in(-1,1)]
    ft=q['fat'];fatp=[(ell(sg*66*(1+.10*ft),44+Y*.3,38*(.55+.75*ft),36*(.5+.68*ft)),SKN) for sg in(-1,1)] if ft>.02 else [];G.group([(e,SKN) for e in ears]+[(hd,SKN)]+fatp,[(move(ell(0,0,10*(1-.35*max(0,sg*yw)),16,.12*sg),sg*(97-6*abs(yw))-yw*16,6-Y*.5-er*7),SKND) for sg in(-1,1)]+[(blob([(58+X*.4,-90,0),(64+X*.4,-10),(66+X*.4,40),(26+X*.3,70),(-30,76),(-20,100,0),(130,100,0),(130,-90,0)]),SKND)])
    if bk: G.group([(blob([(-84,-40,0),(-80,20),(-60,44),(-30,34),(0,48),(30,34),(60,44),(80,20),(84,-40,0)]),HAIR)],lw=lw*.8)
    if q['red']>.02 and not bk:
        lv_=100-190*q['red'];u_=hd
        for z_,_ in fatp: u_=skia.Op(u_,z_,skia.PathOp.kUnion_PathOp)
        G.clip(u_,lambda:G.fill(blob([(-130,lv_,0),(-60,lv_+6*sin(t*.5)),(0,lv_-6*sin(t*.5)),(60,lv_+6*sin(t*.5)),(130,lv_,0),(130,160,0),(-130,160,0)]),'#D8412F',.62))
    if q['cheek'] and not bk: [G.fill(ell(X*.9+sg*56,34+Y,17,11),'#EC8A78',.55*q['cheek']) for sg in(-1,1)]
    # eyes
    for i,sg in enumerate(() if bk else (-1,1)):
        ex=X+sg*25*(1-.10*abs(yw));ey=4+Y;a,b=22*(1-.12*max(0,sg*yw))*q['eye'],27*q['eye'];E=ell(ex,ey,a,b);L=q['lid'][i];g=q['ang']*sg
        if L>=.96:
            hp=q.get('happy',0.);G.line([(ex-a*.8,ey+4+hp*4),(ex,ey+(11 if not hp else -9)),(ex+a*.8,ey+4+hp*4)],6.,INKF,(.6,.6));continue
        G.fill(E,'#FFFDF6')
        def in_():
            r=8.6*q['pr'];u,v=ex+(q['px']-sg*q.get('cross',0.))*(a-r*.7),ey+q['py']*(b-r*.7);G.fill(ell(u,v,r,r*1.1),INKF);G.fill(ell(u+r*.32,v-r*.42,r*.32,r*.32),'#FFFDF6')
            if L>-.9: yy=ey-b+L*2*b;G.fill(poly([(ex-40,ey-60),(ex+40,ey-60),(ex+40,yy-g*22),(ex-40,yy+g*22)]),SKND);G.line([(ex-a-4,yy+g*22*(a+4)/40),(ex+a+4,yy-g*22*(a+4)/40)],4.6,taper=(1,1))
            lo=q['low'];lo>0 and (G.fill(blob([(ex-40,ey+b-lo*2*b,0),(ex,ey+b-lo*2*b-7),(ex+40,ey+b-lo*2*b,0),(ex+40,ey+60,0),(ex-40,ey+60,0)]),SKN),G.line([(ex-a,ey+b-lo*2*b),(ex,ey+b-lo*2*b-6),(ex+a,ey+b-lo*2*b)],3.6,taper=(1,1)))
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INKF),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.72))
    # mouth
    m=q['m'] if not bk else None
    if bk: m=dict(w=0.,o=0.,c=0.,x=0.)
    mx,my=X*1.05+m['x']*14,54+Y*.9;w,o,cv=m['w'],m['o'],m['c']
    if bk: pass
    elif m.get('wob'): G.line([(mx-w+2*w*i_/8.,my-cv*9*abs(i_/4.-1)**2+m['wob']*(6 if i_%2 else -6)*(1 if (t//2)%2 else -1)) for i_ in range(9)],5.4,INKF,(.6,.6))
    elif o<.06: G.line([(mx-w,my-cv*9),(mx-w*.5,my+cv*3),(mx,my+cv*6),(mx+w*.5,my+cv*3),(mx+w,my-cv*9)],5.4,INKF,(.45,.45))
    else:
        h=34*o;mp=blob([(mx-w,my-cv*9),(mx,my-5-cv*2),(mx+w,my-cv*9),(mx+w*.72,my+h*.7),(mx,my+h),(mx-w*.72,my+h*.7)]);G.group([(mp,'#5B1F35')],[(ell(mx,my+h+4,w*.7,h*.42),'#E4707A')]+([(poly([(mx-60,my-24),(mx+60,my-24),(mx+60,my-2+8*m['tee']),(mx-60,my-2+8*m['tee'])]),'#FFFDF6')] if m.get('tee',0) else []),lw=lw*.7)
    # nose: goes ahead of the face
    nx,ny=X*1.75,22+Y*1.35;bk or G.group([(blob([(nx-25,ny+3),(nx-15,ny-12),(nx+2,ny-17),(nx+20,ny-10),(nx+27,ny+5),(nx+16,ny+17),(nx-12,ny+17)]),'#F0A583')],[(ell(nx+6,ny+17,30,11),'#D77D67'),(ell(nx-8,ny-7,6,4,-.3),'#FBD0B2')],lw=lw*.72)
    if q['hat']:
        c.save();c.translate(0,-15)
        pm=q['pom'];G.group([(ell(X*.2-pm*26,-152+abs(pm)*6,23,21),AP)],[(ell(X*.2-pm*26+9,-146,17,15),APD)]);cr=blob([(-83,-52),(-80,-92),(-50,-126),(0,-138),(50,-126),(80,-92),(83,-52),(0,-34)]);G.group([(cr,BE)],[(tube([(u*62+X*.3,-52),(u*50+X*.25,-96),(u*18+X*.2,-140)],[4,4,2]),BED,.8) for u in(-.95,-.45,.1,.6)]+[(blob([(46,-150,0),(60,-90),(58,-20,0),(130,-20,0),(130,-150,0)]),BED)])
        G.group([(tube([(-84,-50),(-44+X*.2,-41+Y*.3),(X*.3,-38+Y*.4),(44+X*.2,-41+Y*.3),(84,-50)],[21,22,22,22,21]),BEL)],[(tube([(u*88+X*.35,-76),(u*90+X*.35,-14)],[2.6,2.6]),BE) for u in(-.86,-.68,-.48,-.26,-.02,.22,.44,.64,.82)]+[(blob([(56,-90,0),(64,-40),(58,0,0),(130,0,0),(130,-90,0)]),BED,.45)]);c.restore()
    # brows: they live on the brim
    for i,sg in enumerate(() if bk else (-1,1)): ex=X+sg*27;g=q['ang']*sg;yb=-36+Y-(q['brow'][i] if isinstance(q['brow'],(tuple,list)) else q['brow'])*9;G.line([(ex-19,yb+g*12+3),(ex,yb-3),(ex+19,yb-g*12+3)],10.5,HAIR,(.55,.55))
    if q['sweat']: u=q['sweat'];G.group([(blob([(70,-20+u*34,0),(80,0+u*34),(70,9+u*34),(60,0+u*34)]),'#BFE6F2')],lw=lw*.6)
    c.restore()
    if held and not bk:
        for sg in(-1,1):
            h,a,bd=(q['hl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['ar'],q['br']);e,w,g=ik(S[sg],h,BA1,BA2,bd);out.setdefault(sg,(w,a if a is not None else atan2(w[1]-e[1],w[0]-e[0])))
        held(G,*out[-1],*out[1])
    if md!='no' and not bk:
        if not q['lb']: arm(-1)
        if not q['rb']: arm(1)
    if hand and md!='no' and len(out)==2: hand(G,*out[-1],*out[1])
    c.restore();return out
# ------------------------------------------------------------------ the Jinx: a plate for a head, broken across, the crack is its mouth. It stands on the stem of a glass
J0=dict(at=(0.,0.),face=1,yaw=0.,tilt=0.,jaw=0.,lid=.15,px=0.,py=0.,ang=0.,lean=0.,sq=1.,lift=0.,neck=0.,hl=(-64.,-62.),hr=(64.,-62.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,sleeve=1.,blink=0.,happy=0.,hat=0.)
ZK=[(-1.,.02),(-.72,-.10),(-.50,.09),(-.24,-.07),(.02,.12),(.28,-.05),(.52,.10),(.76,-.07),(1.,.04)]
def jinx(c,q,lw=3.6,lint=None,t=0,s=1.):
    q={**J0,**q};G=G_(c,lw,'#1C2350');x0,y0=q['at'];c.save();c.translate(x0,y0-q['lift']);c.scale(q['face']*s,s);sq=q['sq'];le=q['lean'];U=lambda x,y:(x/sq**.5+le*(-y)*.55,y*sq);B=lambda L:blob([U(*p[:2])+tuple(p[2:]) for p in L])
    of=q.get('off') or {}
    def part(n,f):
        if n not in of: return f()
        o=of[n]
        if o is None: return
        pv=dict(stem=(0,-25),bowl=(0,-85),chest=(0,-105),arms=(0,-100),low=(0,20),upp=(0,-20))[n];c.save();c.translate(o[0],o[1]);c.rotate(math.degrees(o[2]),*pv);f();c.restore()
    # the glass: foot, stem, half a bowl
    part('stem',lambda:G.group([(B([(-34,-3),(-20,-8),(0,-9),(20,-8),(34,-3),(20,3),(0,4),(-20,3)]),GL),(B([(-6,-4,0),(-4.5,-30),(-7,-52,0),(7,-52,0),(4.5,-30),(6,-4,0)]),GL)],[(B([(4,-2),(24,-6),(36,-2),(30,8),(0,8)]),GLD)]))
    part('bowl',lambda:G.group([(B([(-6,-50,0),(-30,-62),(-41,-86),(-42,-108,0),(-26,-99,0),(-12,-114,0),(4,-100,0),(20,-116,0),(30,-101,0),(42,-111,0),(41,-86),(30,-62),(6,-50,0)]),GL)],[(B([(10,-52,0),(32,-72),(32,-120,0),(60,-120,0),(60,-40,0)]),GLD),(B([(-32,-100),(-34,-84),(-26,-66),(-21,-68),(-28,-84),(-26,-100)]),'#FFFFFF')]))
    ny=-126-q['neck'];S1,S2=U(-24,-112),U(24,-112)
    def arm(sg):
        h,kind,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);S=S1 if sg<0 else S2;h=U(*h);e,w,g=ik(S,h,41,38,bd);lint and lint.bone(t,'jinx arm',g,1.14);aa=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);u=lambda k:(lerp(e[0],w[0],k),lerp(e[1],w[1],k));G.group([(p,PO) for p in handp(w,aa,kind,.74,-1 if sg>0 else 1)]+[(tube([S,e,w],[8.5,8,7]),PO)],[(tube([(lerp(S[0],e[0],k)-9,lerp(S[1],e[1],k)-5),(lerp(S[0],e[0],k)+9,lerp(S[1],e[1],k)+5)],[2.6,2.6]),POB) for k in(.4,.62)])
        sl=q['sleeve'];k=1-(sl[0 if sg<0 else 1] if isinstance(sl,(tuple,list)) else sl);d=atan2(w[1]-e[1],w[0]-e[0]);r=lerp(15.5,11.5,k);L=tube([u(.0),u(lerp(.10,.86,k))],[r-1,r]);G.group([(L,POB)],[(tube([add(u(lerp(.10,.86,k)),rot((-2,-20),d)),add(u(lerp(.10,.86,k)),rot((-2,20),d))],[3.4,3.4]),PO)]+[(ell(*u(z),3,3),PO2) for z,PO2 in((lerp(.05,.45,k),POB2),)])
    q.get('lb') and part('arms',lambda:arm(-1));q.get('rb') and part('arms',lambda:arm(1))
    # a shard with the pattern on it: chest
    part('chest',lambda:G.group([(B([(-29,-124,0),(0,-130),(29,-122,0),(16,-92,0),(2,-78,0),(-14,-94,0)]),PO)],[(tube([U(-30,-116),U(0,-121),U(30,-115)],[2.4,2.4,2.4]),POB),(tube([U(-30,-109),U(0,-114),U(30,-108)],[1.5,1.5,1.5]),POB2),(B([(8,-140,0),(12,-112),(4,-70,0),(50,-70,0),(50,-140,0)]),POD)]))
    # head
    R=53.;h0=U(0,ny-50);c.save();c.translate(*h0);c.rotate(math.degrees(q['tilt']));yw=q['yaw'];wx=1-.30*abs(yw);c.scale(wx,1.);j=q['jaw'];top=poly([(x*R*1.4,y*R-90 if False else y*R) for x,y in ZK]+[(90,-90),(-90,-90)]);dish=ell(0,0,R,R)
    def deco(dy):
        for r,w,cl in((44.5,5.5,POB),(37.5,1.8,POB2)): c.drawPath(ell(0,dy,r,r),skia.Paint(AntiAlias=True,Color=col(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=w))
        for i in range(12): p=polar((0,dy),i*pi/6+.26,44.5);G.fill(ell(*p,2.5,2.5),PO)
    # the lower half, it hangs a little
    lo=skia.Path();up=skia.Path();bot=poly([(x*R*1.4,y*R) for x,y in ZK]+[(90,90),(-90,90)]);lo=skia.Op(dish,bot,skia.PathOp.kIntersect_PathOp);up=skia.Op(dish,top,skia.PathOp.kIntersect_PathOp)
    def low_():
        dy=2.+j*24;c.save();c.translate(yw*-3*j,dy);c.rotate(-j*7);G.group([(lo,PO)],[(ell(18,30,46,34),POD)]);G.clip(lo,lambda:deco(0));c.restore()
    part('low',low_)
    def upp_():
        c.save();c.rotate(j*4);c.translate(0,-j*5);G.group([(up,PO)],[(blob([(22,-60,0),(40,-24),(38,8,0),(80,8,0),(80,-60,0)]),POD)]);G.clip(up,lambda:deco(0))
        for sg in(-1,1):
            ex=yw*16+sg*17;ey=-15;L=max(q['lid'],q['blink'])
            if L>.93 or q['happy']: G.line([(ex-10,ey+(3 if q['happy'] else 0)),(ex,ey+(-7 if q['happy'] else 4)),(ex+10,ey+(3 if q['happy'] else 0))],4.4,'#1C2350',(.7,.7));continue
            E=ell(ex,ey,10,14);G.fill(E,'#1C2350')
            def in_(): G.fill(ell(ex+q['px']*5+2.4,ey+q['py']*7-3,3.6,4.4),'#FFFFFF');yy=ey-14+L*28;g=q['ang']*sg;G.fill(poly([(ex-20,ey-30),(ex+20,ey-30),(ex+20,yy-g*10),(ex-20,yy+g*10)]),PO);G.line([(ex-12,yy+g*6),(ex+12,yy-g*6)],3.4,'#1C2350',(1,1))
            G.clip(E,in_)
        c.restore()
    part('upp',upp_)
    c.restore()
    q.get('lb') or part('arms',lambda:arm(-1));q.get('rb') or part('arms',lambda:arm(1));c.restore()
# ------------------------------------------------------------------ the cup nobody wanted
CU,CUD,CU2,CU3='#B7C45A','#8A9A3E','#E58CA0','#6B4B8A'
def cup(c,x,y,a=0.,s=1.,sq=1.,lw=4.,look=(0.,0.),lid=.42,tea=0.):
    """(x,y): the middle of its bottom. It has been painted by somebody who meant well"""
    G=G_(c,lw);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s/sq**.6,s*sq)
    h=tube([(38,-66),(70,-74),(80,-48),(62,-26),(36,-28)],[8.5,9.5,10,9,8]);G.group([(h,CU3)],[(tube([(44,-24),(66,-22),(84,-42)],[6,6,5]),'#4C3268')])
    bd=blob([(-44,-88,0),(-50,-52),(-40,-12),(-30,0,0),(28,0,0),(43,-16),(46,-50),(45,-95,0),(22,-88),(0,-93),(-22,-86)]);G.group([(bd,CU)],[(blob([(18,-110,0),(26,-50),(12,8,0),(70,8,0),(70,-110,0)]),CUD),(blob([(-60,-100,0),(60,-104,0),(60,-78),(44,-66),(30,-80),(16,-60),(2,-76),(-12,-58),(-28,-74),(-42,-62),(-60,-76)]),CU2)])
    rim=blob([(-44,-88),(-20,-96),(4,-98),(30,-100),(45,-95),(24,-86),(0,-83),(-24,-82)]);G.group([(rim,'#5A3A4E' if not tea else '#A8562C')],lw=lw*.8)
    # eyes: one bigger than the other. teeth
    for ex,ey,r in((-19,-47,11.5),(11,-50,15)):
        E=ell(ex,ey,r,r);G.fill(E,'#FFFDF6')
        def in_(): G.fill(ell(ex+look[0]*r*.5,ey+look[1]*r*.5+1,r*.42,r*.42),INKF);yy=ey-r+lid*2*r;G.fill(poly([(ex-30,ey-40),(ex+30,ey-40),(ex+30,yy),(ex-30,yy)]),CU2 if r>12 else CU);G.line([(ex-r-3,yy),(ex+r+3,yy)],3.2,INKF,(1,1))
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INKF),Style=skia.Paint.kStroke_Style,StrokeWidth=3.))
    mo=blob([(-31,-29,0),(-12,-24),(10,-25),(33,-34,0),(26,-13),(4,-6),(-18,-10)]);G.group([(mo,'#FFFDF6')],[(tube([(k,-40),(k-2,0)],[1.3,1.3]),INKF) for k in(-18,-6,7,20)]+[(tube([(-34,-18),(0,-14.5),(36,-21)],[1.2,1.2]),INKF)],lw=lw*.62);c.restore()
# ------------------------------------------------------------------ the grandmother
GS,GSD='#C8364A','#96263F';SHW,SHWD='#7A9C6C','#567A58';SKR,SKRD='#4A3F72','#352C58'
M0=dict(at=(0.,0.),face=1,yaw=.3,nod=0.,tilt=0.,bow=0.,lid=(.35,.35),px=.2,py=0.,brow=0.,m=dict(w=15.,o=0.,c=.2),hl=(-40.,-150.),hr=(70.,-150.),kl='ruhe',kr='griff',al=None,ar=None,bl=1,br=-1,step=0.,sit=0.,happy=0.)
def babcia(c,q,lw=4.6,lint=None,t=0,held=None):
    q={**M0,**q};G=G_(c,lw);x0,y0=q['at'];c.save();c.translate(x0,y0);c.scale(q['face'],1.);b=q['bow'];st=q['sit'];Z=lambda x,y:(x+b*max(0,-y-60)*.45,y*(1-.30*st*(y<-40)));B=lambda L:blob([Z(*p[:2])+tuple(p[2:]) for p in L]);sp=q['step']
    [G.group([(move(slipper(0,0,0,1),sg*30+sp*sg*12,-max(0,sp*sg)*7,0,.62),'#C97B4A')]) for sg in(-1,1)]
    G.group([(B([(-66,-10),(-74,-60),(-58,-130),(-34,-176),(34,-176),(58,-130),(76,-60),(70,-10),(36,-4),(0,-9),(-36,-4)]),SKR)],[(B([(20,-190,0),(34,-120),(40,0,0),(110,0,0),(110,-190,0)]),SKRD),(tube([Z(-84,-34),Z(0,-26),Z(90,-34)],[5,5,5]),'#C9A24B')])
    def arm(sg):
        h,k,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);S=Z(sg*42,-168);e,w,g=ik(S,h,50,46,bd);lint and lint.bone(t,'babcia arm',g,1.14);aa=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);G.group([(p,SKN) for p in handp(w,aa,k,.86,-1 if sg>0 else 1)]+[(tube([S,e,w],[24,19,14]),SHW)],[(tube([add(e,(0,12)),add(w,(0,10))],[10,8]),SHWD)],root=[(S[0],S[1],22)]);return w,aa
    G.group([(B([(-60,-120),(-52,-168),(-26,-196),(26,-196),(52,-168),(62,-118),(20,-96),(0,-84,0),(-22,-98)]),SHW)],[(B([(14,-200,0),(24,-140),(0,-80,0),(90,-80,0),(90,-200,0)]),SHWD)]+[(tube([Z(-60+i*17,-116+(14 if 1<i<6 else 6)*0),Z(-52+i*15,-90)],[2,2]),SHWD) for i in range(8)])
    out={}
    if held: pass
    hx,hy=Z(0,-232);c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));yw=q['yaw'];X=yw*20;Y=q['nod']*12
    G.group([(blob([(-22,48),(-40,70,0),(-6,60),(0,50),(6,60),(30,74,0),(22,48)]),GS)])
    G.group([(blob([(-58,6),(-52,-36),(-20,-60),(20,-60),(52,-36),(58,6),(40,42),(0,56),(-40,42)]),GS)],[(blob([(24,-80,0),(40,-20),(20,60,0),(90,60,0),(90,-80,0)]),GSD)]);[flower(G,x+X*.3,y,5.5,'#F6EBD3') for x,y in((-34,-34),(4,-46),(38,-26),(-46,2))]
    fc=blob([(X*.7-40,2),(X*.7-32,-26),(X*.7,-36),(X*.7+32,-26),(X*.7+40,2),(X*.7+28,34),(X*.7,44),(X*.7-28,34)]);G.group([(fc,SKN)],[(blob([(X*.7+20,-50,0),(X*.7+28,0),(X*.7+8,46,0),(X*.7+70,46,0),(X*.7+70,-50,0)]),SKND)],lw=lw*.8);G.fill(blob([(X*.7-30,-26),(X*.7-14,-38),(X*.7+2,-33),(X*.7-12,-24)]),'#EDEAF2')
    [G.fill(ell(X+sg*25,18+Y,8,5),'#EC8A78',.6) for sg in(-1,1)]
    for i,sg in enumerate((-1,1)):
        ex,ey=X+sg*16,-4+Y;E=ell(ex,ey,13,13);G.fill(E,'#FFFDF6')
        def in_():
            L=q['lid'][i]
            if L>.95 or q['happy']: G.fill(E,SKN);G.line([(ex-8,ey+(3 if q['happy'] else 0)),(ex,ey+(-5 if q['happy'] else 4)),(ex+8,ey+(3 if q['happy'] else 0))],3.6,INKF,(.7,.7));return
            G.fill(ell(ex+q['px']*7,ey+q['py']*7,4.4,5),INKF);yy=ey-13+L*26;G.fill(poly([(ex-20,ey-30),(ex+20,ey-30),(ex+20,yy),(ex-20,yy)]),SKND);G.line([(ex-15,yy),(ex+15,yy)],2.8,INKF,(1,1))
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col('#8A5A2C'),Style=skia.Paint.kStroke_Style,StrokeWidth=3.6));G.line([(ex-10,ey-19-q['brow']*6),(ex,ey-22-q['brow']*7),(ex+10,ey-19-q['brow']*6)],5,'#C9C3D2',(.5,.5))
    G.line([(X-3.5,-6+Y),(X+3.5,-6+Y)],3.2,'#8A5A2C',(1,1));nx=X*1.5;G.group([(ell(nx,10+Y,9,8),'#F0A583')],lw=lw*.6);m=q['m'];mx=X*1.1;w,o,cv=m['w'],m['o'],m['c']
    if o<.06: G.line([(mx-w,27+Y-cv*6),(mx,28+Y+cv*4),(mx+w,27+Y-cv*6)],4,INKF,(.5,.5))
    else: G.group([(blob([(mx-w,25+Y),(mx,23+Y),(mx+w,25+Y),(mx+w*.6,25+Y+16*o),(mx,25+Y+20*o),(mx-w*.6,25+Y+16*o)]),'#5B1F35')],lw=lw*.6)
    c.restore();out[-1]=arm(-1)
    if held:
        h,k,a,bd=q['hr'],q['kr'],q['ar'],q['br'];S=Z(42,-168);e,w,g=ik(S,h,50,46,bd);held(G,w,a if a is not None else atan2(w[1]-e[1],w[0]-e[0]))
    out[1]=arm(1);c.restore();return out
def teapot(c,x,y,a=0.,s=1.,lw=4.):
    G=G_(c,lw);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(tube([(-46,-20),(-78,-26),(-84,-58),(-46,-66)],[7,7,7,7]),'#E2A23C')]);G.group([(blob([(30,-50,0),(56,-48),(70,-82,0),(88,-80,0),(80,-34),(36,-14,0)]),'#E2A23C'),(blob([(-52,-40),(-40,-76),(0,-88),(40,-76),(52,-40),(38,-8),(0,-1),(-38,-8)]),'#E2A23C')],[(blob([(18,-90,0),(30,-40),(10,4,0),(70,4,0),(56,-90,0)]),'#B87728'),(ell(-24,-58,9,13,.4),'#F6CC74')]);G.group([(blob([(-30,-80),(0,-92),(30,-80),(0,-76)]),'#D08A30'),(ell(0,-97,8,8),'#D08A30')]);c.restore()
def jplate(c,x,y,r=66.,a=0.,crack=0.,gap=0.,lw=4.4,only=None,ga=0.):
    """the plate that will be somebody. crack 0..1: how far it has run; gap: the halves are apart by so much (along the plate's own up/down). only: 'upp' or 'low'"""
    k=r/53.;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(k,k);R=53.;G=G_(c,lw/k,'#1C2350');dish=ell(0,0,R,R);z=[(u*R*1.4,v*R) for u,v in ZK]
    def deco():
        for r_,w,cl in((44.5,5.5,POB),(37.5,1.8,POB2)): c.drawPath(ell(0,0,r_,r_),skia.Paint(AntiAlias=True,Color=col(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=w))
        for i in range(12): p=polar((0,0),i*pi/6+.26,44.5);G.fill(ell(*p,2.5,2.5),PO)
    if gap<=0 and not only:
        G.group([(dish,PO)],[(ell(16,18,48,46),POD)]);G.clip(dish,deco)
        if crack>0: n=max(2,int(round(len(z)*crack)));G.clip(dish,lambda:G.line([(p[0]*.72/.72,p[1]) for p in z[:n]],3.4/k**.5,'#1C2350',(1,.4),sm=False))
    else:
        for w,sg,o in(('upp',-1,[(90,-90),(-90,-90)]),('low',1,[(90,90),(-90,90)])):
            if only and only!=w: continue
            p=skia.Op(dish,poly(z+o),skia.PathOp.kIntersect_PathOp);c.save();c.translate(0,sg*gap/2);c.rotate(sg*ga);G.group([(p,PO)],[(ell(16,18,48,46),POD)]);G.clip(p,deco);c.restore()
    c.restore()
def wglass(c,x,y,a=0.,s=1.,bowl=True,stem=True,lw=3.6,broken=False):
    """a wine glass; (x,y): the middle of its foot"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,lw,'#1C2350');B=blob
    if stem: G.group([(B([(-34,-3),(-20,-8),(0,-9),(20,-8),(34,-3),(20,3),(0,4),(-20,3)]),GL),(B([(-6,-4,0),(-4.5,-30),(-7,-52,0),(7,-52,0),(4.5,-30),(6,-4,0)]),GL)],[(B([(4,-2),(24,-6),(36,-2),(30,8),(0,8)]),GLD)])
    if bowl: G.group([(B([(-7,-51,0),(-30,-62),(-41,-86),(-42,-128,0),(42,-128,0),(41,-86),(30,-62),(7,-51,0)]),GL)],[(B([(10,-52,0),(32,-72),(32,-140,0),(60,-140,0),(60,-40,0)]),GLD),(B([(-32,-118),(-34,-84),(-26,-66),(-21,-68),(-28,-84),(-26,-118)]),'#FFFFFF')]);G.group([(ell(0,-128,42,7),'#E6F5F7')],lw=lw*.8)
    c.restore()
def pan(c,x,y,a=0.,face_=0.,lw=5.):
    """(x,y): the end of its handle, a: where it points. face_: we look at its bottom, and somebody has left his face in it"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));G=G_(c,lw)
    G.group([(tube([(-10,0),(80,0)],[10,8],False),WDH)]);G.group([(ell(150,0,78,lerp(20,78,face_)),'#4A4F63')],[(ell(150,lerp(-6,0,face_),66,lerp(12,66,face_)),'#636A82')])
    if face_>.6:
        c.save();c.translate(150,0);c.rotate(90 if False else -math.degrees(a))
        for ex,ey,r in((-19,-14,12),(13,-18,16)): G.group([(ell(ex,ey,r,r),'#8A92AB')],[(ell(ex+3,ey+4,r,r),'#6F768F')],lw=3.2);G.line([(ex-r,ey-2),(ex+r,ey-2)],3,INKF,(1,1))
        mo=blob([(-34,6,0),(-12,12),(12,11),(36,2,0),(28,26),(4,34),(-20,29)]);G.group([(mo,'#8A92AB')],[(tube([(k,0),(k-2,40)],[1.4,1.4]),INKF) for k in(-20,-6,8,22)]+[(tube([(-36,19),(0,22),(38,15)],[1.3,1.3]),INKF)],lw=3.2);c.restore()
    c.restore()
WDH='#8C5236'
def star(c,x,y,r,a=0.,cl='#FFFFFF'):
    p=poly([polar((x,y),a+i*pi/4,r if i%2==0 else r*.22) for i in range(8)]);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl)))
def shard(c,x,y,r,a,i=0,lw=3.,cl=None):
    """a piece of something"""
    S_=[[(-1,-.2),(-.2,-.9),(.9,-.5),(.5,.7),(-.4,.6)],[(-.9,.5),(-.3,-.8),(.8,-.2),(.4,.8)],[(-.8,-.7),(.9,-.6),(.2,.9)],[(-1,.1),(-.1,-.7),(1,-.1),(.7,.6),(-.5,.7)]][i%4];c.save();c.translate(x,y);c.rotate(math.degrees(a));p=poly([(u*r,v*r) for u,v in S_]);k=skia.Paint(AntiAlias=True,Color=col('#1C2350'),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=2*lw,StrokeJoin=skia.Paint.kRound_Join);c.drawPath(p,k);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl or (PO if i%5 else GL))));c.save();c.clipPath(p,True);q=skia.Paint(AntiAlias=True,Color=col(POD if not cl else cl));c.drawPath(ell(r*.5,r*.5,r*.8,r*.7),q)
    if i%5: k=skia.Paint(AntiAlias=True,Color=col(POB),Style=skia.Paint.kStroke_Style,StrokeWidth=r*.17);c.drawPath(ell(-r*1.4,r*.9,r*1.7,r*1.7),k)
    c.restore();c.restore()
if __name__=='__main__':
    S=skia.Surface(3200,1700);c=S.getCanvas();c.clear(col('#4E8C8A'))
    P=[B0,dict(B0,yaw=.8,nod=.3,hl=(20.,-300.),hr=(170.,-300.),kl='pinz',kr='pinz',lid=(.45,.45),px=.6,py=.6,m=dict(w=14.,o=0.,c=-.3,x=.4,tee=0.)),dict(B0,yaw=-.3,lid=(-1.,-1.),pr=.6,eye=1.15,brow=1.2,hl=(-240.,-440.),hr=(240.,-440.),bl=-1,br=1,kl='offen',kr='offen',m=dict(w=34.,o=1.,c=-.5,x=0.,tee=1.),ear=1.,pom=.6),dict(B0,yaw=.1,lid=(1.,1.),happy=1,hl=(-60.,-250.),hr=(60.,-250.),kl='sanft',kr='sanft',m=dict(w=30.,o=0.,c=1.,x=0.,tee=0.),puff=1.)]
    for i,p in enumerate(P): bartek(c,dict(p,at=(260+i*520,760.)),5.)
    J=[J0,dict(J0,yaw=.5,jaw=.6,hr=(60.,-160.),kr='drei',ar=-1.4,hl=(-52.,-92.),sleeve=.0,px=1.),dict(J0,jaw=1.,happy=1,hl=(-84.,-170.),hr=(84.,-170.),bl=-1,br=1,kl='offen',kr='offen',lean=.2,sq=1.1),dict(J0,yaw=-.6,lid=.5,tilt=-.2,hr=(50.,-170.),kr='eins',ar=-1.5,hl=(-34.,-90.),bl=1)]
    for i,p in enumerate(J): c.save();c.translate(200+i*330,1500);c.scale(1.9,1.9);jinx(c,p,3.4);c.restore()
    cup(c,1560,1500,0,2.6,lw=3.);cup(c,1840,1480,.35,1.3,sq=.8);babcia(c,dict(at=(2150.,1500.)),4.6,held=lambda G,w,a:teapot(G.c,w[0]+40,w[1]+40,0,.8));babcia(c,dict(at=(2450.,1500.),yaw=-.5,happy=1,m=dict(w=16.,o=0.,c=1.),kr='ruhe',hr=(50.,-110.)),4.6)
    teapot(c,2800,1500,0,1.6)
    S.makeImageSnapshot().save('/tmp/club.png');im=cv2.imread('/tmp/club.png');cv2.imwrite('/tmp/club.jpg',cv2.resize(im,(2400,1275),interpolation=cv2.INTER_AREA),[1,92])
