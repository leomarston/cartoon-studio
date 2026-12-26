"""shh_cast.py: somebody very small who means it, and a frog. (0,0) is the ground between the feet, up is minus.
python3 shh_cast.py -> /tmp/cast.jpg"""
from toon import *
SU,SUD,SUL='#3F4680','#2C315E','#5C65A8';SK,SKD='#F6C79B','#DE9F78';RD,RDD='#E9503A','#B5342F';WR,WRD='#E6E4F0','#B9B7D2';BT,BTD='#25284C','#181A36';HR='#1D1A2B'
FG,FGD,FGL='#79B74A','#548E3D','#DCE6A0';FGX='#C6D486'
# ------------------------------------------------------------------ the small one
N0=dict(at=(0.,0.),face=1,yaw=.55,nod=0.,tilt=0.,pel=(0.,-56.),chest=(0.,-94.),head=(0.,-160.),sq=1.,
 lid=(.18,.18),ang=.35,px=.35,py=0.,pr=1.,eye=1.,low=0.,
 hl=(-46.,-46.),hr=(46.,-44.),kl='faust',kr='faust',al=1.6,ar=1.2,bl=1,br=-1,
 fl=(-17.,0.,0.),fr=(17.,0.,0.),spoon=True,tuft=0.)
L1,L2,A1,A2=22.,22.,29.,29.
def tabi(x,y,a,fl=1,s=1.,toe=0.):
    """a boot with a toe of its own; flat on the ground at angle 0. (x,y): under the heel's middle"""
    P=[(-14,-18,0),(-17,-6),(-14,0),(6,1),(26,0),(36,-6),(33,-16),(20,-21),(12,-25,0)];return move(blob([(p[0]*fl*s,p[1]*s)+tuple(p[2:]) for p in P]),x,y,a)
class Dim(Pic):
    """in the dark one sees only eyes: mute draws nothing until somebody looks"""
    mute=False
    def group(s,*a,**k): s.mute or Pic.group(s,*a,**k)
    def fill(s,*a,**k): s.mute or Pic.fill(s,*a,**k)
    def line(s,*a,**k): s.mute or Pic.line(s,*a,**k)
def ninja(c,q,lw=6.,lint=None,t=0,scarf=None):
    q={**N0,**q};G=Dim(c,lw);G.mute=bool(q.get('only'));LD=q.get('only') or SK;f=q['face'];x0,y0=q['at'];c.save();c.translate(x0,y0);c.scale(f,1.);sc=lambda p:p
    px,py=q['pel'];cx,cy=q['chest'];hx,hy=q['head'];ax=atan2(cy-py,cx-px)+pi/2;S1=add((cx,cy+4),rot((-17,2),ax));S2=add((cx,cy+4),rot((17,2),ax));P1=add((px,py),rot((-11,2),ax));P2=add((px,py),rot((11,2),ax))
    def leg(P,F,near,who):
        an=(F[0]-3*cos(F[2]),F[1]-15);an=add((F[0],F[1]),rot((-2,-17),F[2]));k,e,g=ik(P,an,L1,L2,-1 if q.get('kn',1)>0 else 1,1.35);lint and lint.bone(t,who+' leg',g,1.30);b=mixc(SU,SUD,0. if near else .55);G.group([(tube([P,k,e],[14,12.5,10.5]),b),(tabi(F[0],F[1],F[2]),BT if near else BTD)],[(move(rrect(-24,-22,48,6,3),*add((F[0],F[1]),rot((-1,-4),F[2])),F[2]),SUL if near else SU)],root=[(P[0],P[1],17)])
    def arm(S,h,kind,a,bend,near,who,ab=None):
        e,w,g=ik(S,h,A1,A2,bend);lint and lint.bone(t,who+' arm',g,1.13);aa=ab if ab is not None else atan2(w[1]-e[1],w[0]-e[0])+(a if a is not None else 0.);b=mixc(SU,SUD,0. if near else .5);T=tube([S,e,w],[12,10.5,9]);m=[(lerp(e[0],w[0],u),lerp(e[1],w[1],u)) for u in(.25,.95)]
        G.group([(p,SK if near else mixc(SK,SKD,.6)) for p in handp(w,aa,kind,.62,1 if near else -1)]+[(T,b)],[(tube(m,[12.5,11.5],False,(0,0)),WR if near else WRD)]+[(tube([add(rot((-13,0),aa+pi/2),(lerp(e[0],w[0],u),lerp(e[1],w[1],u))),add(rot((13,4),aa+pi/2),(lerp(e[0],w[0],u),lerp(e[1],w[1],u)))],[1.1,1.1],False),WRD) for u in(.45,.7)],root=[(S[0],S[1],16)]);return w,aa
    if scarf: scarf(G)
    # what's behind: far arm, far leg
    arm(S1,q['hl'],q['kl'],0,q['bl'],False,'far') if not q.get('lfront') and not q.get('back') else None
    if q['spoon'] is True:
        a=ax+.62;o=add((cx,cy),rot((-6,14),ax));tp=polar(o,a-pi/2,78);G.group([(tube([polar(o,a+pi/2,34),tp],[4.2,4.2],False),'#C98B4E'),(ell(*polar(o,a-pi/2,90),14,19,a),'#C98B4E')],[(ell(*polar(o,a-pi/2,92),8,12,a),'#9A6233')])
    leg(P1,q['fl'],False,'far')
    # trunk: one piece, and the near leg grows out of it
    bd=tube([(cx,cy-4),((cx+px)/2+q.get('bow',0.),(cy+py)/2),(px,py)],[23,26,25]);G.group([(bd,SU)],[(move(tube([(cx-34,cy-20),((cx+px)/2-30,(cy+py)/2),(px-26,py+30)],[14,15,16])),SUD),(tube([add((px,py),rot((-40,-13),ax)),add((px,py),rot((40,-13),ax))],[5.5,5.5],False),RD)])
    leg(P2,q['fr'],True,'near')
    # neck scarf, head
    G.group([(tube([(cx-22,cy-15),(cx,cy-7),(cx+22,cy-15)],[11,12.5,11]),RD)],[(tube([(cx-26,cy-6),(cx,cy+3),(cx+26,cy-6)],[7,7,7]),RDD)])
    yw,nd=q['yaw'],q['nod'];c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));sq=q['sq'];c.scale(2-sq if sq<1 else 1/sq**.5,sq)
    tu=q['tuft'];tf=blob([(-10,-56,0),(-22-tu*10,-84),(-34-tu*22,-104,0),(-10-tu*12,-92),(2-tu*20,-116,0),(10-tu*8,-90),(32-tu*14,-100,0),(18-tu*4,-78),(11,-56,0)]);G.group([(tf,HR)])
    hd=blob([(-72,-6),(-68,-42),(-38,-62),(0,-66),(38,-62),(68,-42),(72,-6),(62,34),(30,52),(0,55),(-30,52),(-62,34)]);G.group([(hd,SU)],[(blob([(-90,-40,0),(-58,-30),(-52,10),(-34,40),(10,62),(60,80,0),(-90,90,0)]),SUD),(blob([(10,-64),(44,-56),(62,-36),(50,-44),(28,-54)]),SUL)])
    if q.get('back'): G.group([(tube([(-4,8),(-20,30),(-14,50)],[7,8,3]),RD),(tube([(4,8),(16,34),(28,46)],[7,8,3]),RD),(ell(0,6,13,10),RD)],lw=lw*.8);c.restore();arm(S1,q['hl'],q['kl'],0,q['bl'],True,'far');arm(S2,q['hr'],q['kr'],0,q['br'],True,'near');c.restore();return dict(hand=(x0,y0),ang=0.)
    # the slit: what one sees of him
    X=yw*22;Y=nd*16;wd=54*(1-.16*abs(yw));op=blob([(X-wd,-4+Y),(X-wd*.86,-26+Y),(X-wd*.3,-30+Y),(X+wd*.3,-30+Y),(X+wd*.86,-26+Y),(X+wd,-4+Y),(X+wd*.84,19+Y),(X+wd*.3,23+Y),(X-wd*.3,23+Y),(X-wd*.84,19+Y)]);G.group([(op,SK)],[(blob([(X-wd-8,8+Y),(X-wd*.4,17+Y),(X+wd*.5,16+Y),(X+wd+8,6+Y),(X+wd+9,40+Y,0),(X-wd-9,40+Y,0)]),SKD)],lw=lw*.8)
    def eyes():
        G.mute=False
        for i,sg in enumerate((-1,1)):
            ex=X+sg*23*(1-.10*abs(yw))+yw*4;sx=(1-.16*max(0,sg*yw))*q['eye'];ey=-4+Y;a,b=19*sx,23*q['eye'];L=q['lid'][i];g=q['ang']*sg;E=ell(ex,ey,a,b)
            if L>=.95 and q.get('only'): continue
            G.fill(E,'#FFFFFF')
            def in_():
                r=9.5*q['pr'];u,v=ex+(q['px']-sg*q.get('cross',0.))*(a-r*.8),ey+q['py']*(b-r*.8);G.fill(ell(u,v,r,r*1.12),INK);G.fill(ell(u+r*.3,v-r*.45,r*.32,r*.32),'#FFFFFF')
                if L>-.9: yy=ey-b+L*2*b;G.fill(poly([(ex-40,ey-60),(ex+40,ey-60),(ex+40,yy-g*22),(ex-40,yy+g*22)]),LD);G.line([(ex-a-6,yy+g*22*(a+6)/40),(ex+a+6,yy-g*22*(a+6)/40)],5.5,taper=(1,1))
                lo=q['low'];lo>0 and (G.fill(blob([(ex-40,ey+b-lo*2*b,0),(ex,ey+b-lo*2*b-7),(ex+40,ey+b-lo*2*b,0),(ex+40,ey+60,0),(ex-40,ey+60,0)]),LD),G.line([(ex-a,ey+b-lo*2*b),(ex,ey+b-lo*2*b-6),(ex+a,ey+b-lo*2*b)],4.,taper=(1,1)))
            if L>=.95: G.fill(E,LD);G.line([(ex-a,ey+2-g*8),(ex,ey+(11 if q.get('happy') is None else -11)),(ex+a,ey+2+g*8)],6.,taper=(.6,.6));continue
            G.clip(E,in_);k=skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.62);c.drawPath(E,k)
    G.clip(op,eyes);G.mute=bool(q.get('only'));b=q.get('brow',0.);Yb=-27+Y
    for sg in(-1,1): ex=X+sg*23*(1-.10*abs(yw))+yw*4;g=q['ang']*sg;q['ang']>-.9 and G.line([(ex-17,Yb+g*13+4-b),(ex,Yb-3-b),(ex+17,Yb-g*13+4-b)],8.,HR,(.5,.5))
    if q.get('sweat'): u=q['sweat'];G.group([(blob([(56,-34+u*30,0),(66,-16+u*30),(56,-8+u*30),(46,-16+u*30)]),'#A9E0F2')],lw=lw*.6)
    c.restore()
    if q.get('lfront'): arm(S1,q['hl'],q['kl'],0,q['bl'],True,'far')
    r=arm(S2,q['hr'],q['kr'],0,q['br'],True,'near',q.get('angr'));c.restore();return dict(hand=(x0+f*r[0][0],y0+r[0][1]),ang=r[1])
# ------------------------------------------------------------------ the frog
F0=dict(at=(0.,0.),face=1,yaw=.35,sq=1.,lean=0.,lid=(.45,.45),low=0.,px=.3,py=0.,jaw=0.,corner=.15,throat=0.,tongue=None,armup=0.,cheek=0.,lift=0.,legs=0.,blink=0.)
def web(x,y,fl=1,s=1.,a=0.):
    return move(blob([(p[0]*fl*s,p[1]*s)+tuple(p[2:]) for p in[(-26,-22,0),(-32,-6),(-24,0),(10,1),(52,2),(66,-7),(56,-15),(46,-13,0),(62,-22),(54,-31),(38,-24,0),(44,-36),(32,-42),(18,-30),(8,-28,0)]]),x,y,a)
def frog(c,q,lw=6.5,lint=None,t=0,inside=None):
    """she sits, she breathes, she has time. sq: how tall she is just now; lift: how far the belly is off the ground"""
    q={**F0,**q};G=Dim(c,lw);G.mute=bool(q.get('only'));LD=q.get('only');x0,y0=q['at'];c.save();c.translate(x0,y0);c.scale(q['face'],1.);sq=q['sq'];w=1/sq**.62;yw=q['yaw'];li=q['lift'];le=q['legs'];X=lambda x,y:(x*w+q['lean']*(-y)*.4,y*sq-li)
    B=lambda L:blob([X(*p[:2])+tuple(p[2:]) for p in L]);ey=lambda sg:(sg*92+yw*30,-262-6*sg*yw)
    # hind legs: thighs left and right, folded; they unfold when she jumps
    def hind(sg):
        far=sg<0;cl=mixc(FG,FGD,.35 if far else 0.);hp=X(sg*128,-70);ft=(sg*(172-40*le),0. if li<1 else -li+(20+120*le)*min(1,li/60.));ft=(ft[0],min(0.,ft[1]));kn=(lerp(sg*222*w,sg*(150+20*le),le),lerp(-108*sq-li,(hp[1]+ft[1])/2-10,le));T=tube([hp,((hp[0]+kn[0])/2,(hp[1]+kn[1])/2-6),kn],[64,60,38]);S=tube([kn,(ft[0]+sg*14,ft[1]-20)],[34,17]);G.group([(T,cl),(S,cl),(web(ft[0],ft[1],sg,1.05,le*.9*sg*(li>1)),cl)],[(tube([(kn[0]+sg*28,kn[1]-20),(kn[0]+sg*24,kn[1]+40),(ft[0]+sg*30,ft[1]-10)],[20,18,12]),FGD)] if not far else [])
    hind(-1);hind(1)
    # body and head are one
    jw=q['jaw'];bd=B([(-150,-6),(-196,-70),(-186,-150),(-160,-206),(-134,-240),(0,-254),(134,-240),(160,-206),(186,-150),(196,-70),(150,-6),(0,2)]);E=[ell(*X(*ey(sg)),50,48) for sg in(-1,1)];th=q['throat'];tx=yw*40
    P=[(bd,FG)]+[(e,FG) for e in E];sh=[(B([(-240,10,0),(-240,-240,0),(-168,-190),(-160,-90),(-110,-26),(0,-10),(110,-20),(190,-60),(240,10,0)]),FGD),(B([(-104+tx,4),(-128+tx,-70),(-112+tx,-140),(-60+tx,-172),(0+tx,-178),(60+tx,-172),(112+tx,-140),(128+tx,-70),(104+tx,4)]),FGL),(B([(-120+tx,8,0),(-104+tx,-30),(0+tx,-16),(104+tx,-34),(130+tx,8,0)]),FGX)]
    sh+=[(ell(*X(a+yw*18,b),r,r*.8),FGD) for a,b,r in((-150,-196,11),(-168,-160,8),(150,-190,9),(-20,-240,9),(16,-246,6),(166,-150,12))]
    if q.get('scarf',True): pass
    G.group(P,sh)
    if th>.07: v=th**.6;G.group([(ell(*X(tx,-174+lerp(14,100,v)-26*max(0,v-.55)),lerp(74,152,v),lerp(14,86,v)),FGL)],[(ell(*X(tx-14,-150+lerp(14,100,v)+16*v),lerp(80,158,v),lerp(14,84,v)),FGX,.7)],lw=lw*.8)
    # mouth: from ear to ear
    my=-196;mw=138*(1-.10*abs(yw));cr=q['corner'];L=(tx*.9-mw*(1+.12*yw),my-26*cr);R_=(tx*.9+mw*(1-.12*yw),my-26*cr);md=(tx,my+24)
    if jw<.04: G.line([X(*L),X((L[0]+md[0])/2,my+17),X(*md),X((R_[0]+md[0])/2,my+17),X(*R_)],lw*1.15,taper=(.5,.5));[G.line([X(p[0]+s_*4,p[1]-12),X(p[0]-s_*3,p[1]),X(p[0]+s_*5,p[1]+10)],lw*.8,taper=(.3,.3)) for p,s_ in((L,1),(R_,-1))]
    else:
        D=jw*150;o=B([(L[0],L[1]),((L[0]+md[0])/2,my-6-10*jw),(tx,my-10-14*jw),((R_[0]+md[0])/2,my-6-10*jw),(R_[0],R_[1]),((R_[0]*.8+md[0]*.2),my+20+D*.62),(tx,my+30+D),((L[0]*.8+md[0]*.2),my+20+D*.62)]);G.group([(o,'#5A1F33')],[(B([(L[0],my+60+D),(tx-60,my+20+D*.62),(tx,my+30+D*.55),(tx+60,my+20+D*.62),(R_[0],my+60+D)]),'#E06A7B')])
        if inside and not LD: G.clip(o,lambda:inside(c,X))
    [G.fill(ell(*X(tx*1.05+k*13,-226),3.4,4.6),INK) for k in(-1,1)]
    if q['cheek']: [G.fill(ell(*X(tx*.8+k*150,-168),20,11),'#E58B6A',.6*q['cheek']) for k in(-1,1)]
    for i,sg in enumerate((-1,1)):
        x,y=X(*ey(sg));x+=yw*9;a,b=38*(1-.10*max(0,sg*yw)),37;e=ell(x,y,a,b);G.mute=False;G.fill(e,'#FBF3C8')
        def in_():
            u,v=x+q['px']*18,y+q['py']*15;G.fill(rrect(u-19,v-9,38,18,9),INK);G.fill(ell(u+8,v-4,4,3.4),'#FFFFFF');Lk=max(q['lid'][i],q['blink'] if not isinstance(q['blink'],tuple) else q['blink'][i]);yy=y-b+Lk*2*b
            G.fill(poly([(x-60,y-70),(x+60,y-70),(x+60,yy),(x-60,yy)]),LD or mixc(FG,FGD,.25));Lk<.97 and G.line([(x-a-4,yy),(x+a+4,yy)],lw*.9,taper=(1,1));lo=q['low'];lo>0 and G.fill(blob([(x-60,y+b-lo*2*b,0),(x,y+b-lo*2*b-8),(x+60,y+b-lo*2*b,0),(x+60,y+80,0),(x-60,y+80,0)]),LD or FG)
            if Lk>=.97: G.line([(x-a,y+4),(x,y+15),(x+a,y+4)],lw*.9,taper=(.6,.6))
        G.clip(e,in_);c.drawPath(e,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.9));G.mute=bool(LD)
    # arms: short, in front of the belly
    for sg in(-1,1):
        far=sg<0;s=X(sg*112+tx*.5,-104);f=(sg*78+tx*.9,0. if li<1 else -li+min(60.,li)+26);f=(f[0],min(0.,f[1]));up=q['armup'] if sg>0 else q.get('armup2',0.);f=(f[0]+up*40,f[1]-up*70);k,e,g=ik(s,(f[0]-6*sg,f[1]-16),62,50,sg,1.2);f=(e[0]+6*sg,e[1]+16);lint and lint.bone(t,'frog arm',g,1.2);cl=FG;G.group([(tube([s,k,e],[34,25,17]),cl),(web(f[0],f[1],1 if yw>0 else -1,.82,-up*.8),cl)],[(tube([(s[0]-26,s[1]),(k[0]-22,k[1]),(e[0]-16,e[1])],[14,12,8]),FGD)],root=[(s[0],s[1]-4,37)])
    if q['tongue']:
        P=q['tongue'];G.group([(tube(P,[13,11,10,12,19]),'#E9687C')],[(tube([(p[0],p[1]+7) for p in P],[5,4,4,5,7]),'#C24A62')])
    c.restore()
if __name__=='__main__':
    S=skia.Surface(2400,1500);c=S.getCanvas();c.clear(col('#8FA7C9'))
    V=[dict(),dict(yaw=0.,lid=(-1.,-1.),ang=0.,px=0.,pr=.7,hl=(-52.,-120.),hr=(52.,-120.),kl='offen',kr='offen'),dict(yaw=.9,pel=(-8.,-40.),chest=(8.,-76.),head=(22.,-138.),fl=(-40.,0.,.5),fr=(26.,0.,0.),hr=(58.,-84.),kr='zeig',ang=.6),dict(yaw=-.6,lid=(.5,.5),ang=-.4,px=-.5,py=.3,hl=(-20.,-60.),hr=(30.,-150.),kr='faust')]
    for i,v in enumerate(V): c.save();c.translate(230+330*i,560);c.scale(1.9,1.9);ninja(c,v,4.2);c.restore()
    for i,v in enumerate([dict(),dict(yaw=-.5,jaw=1.,lid=(0.,0.),sq=1.08,px=-.4),dict(yaw=0.,throat=1.,blink=1.),dict(yaw=.5,lift=150.,legs=1.,sq=1.12,lid=(.1,.1),corner=.8)]): c.save();c.translate(330+580*i,1420);frog(c,v,7.);c.restore()
    c.save();c.translate(1560,560);c.scale(1.9,1.9);[G.group([(p,SK) for p in handp((60*i,-150),-1.4,k,1.)],lw=4.) for i,k in enumerate(HA) for G in[Pic(c,4.)]];[G.group([(p,SK) for p in handp((60*i,-60),0.,k,1.)],lw=4.) for i,k in enumerate(HA) for G in[Pic(c,4.)]];c.restore()
    cv2.imwrite('/tmp/cast.jpg',S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],[1,90])
