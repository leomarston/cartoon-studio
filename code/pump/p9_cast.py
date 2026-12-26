"""p9_cast.py: Pump 9. Two who do as little as they can, a boss who is always there already, and whoever sweeps up above.
Thin brown line, flat colour, painted world. (0,0) is the ground between the feet. python3 p9_cast.py -> /tmp/p9_cast.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/pump']
from toon import *
IP='#2A1E2E';LW=3.5
def G_(c,lw=LW,ink=IP): return Pic(c,lw,(.35,.5),ink)
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def eg(c,p,w=LW,cl=IP,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
def ln(c,P,w=LW,cl=IP,a=1.): eg(c,poly(P,False),w,cl,a)
def crv(c,P,w=LW,cl=IP,a=1.): eg(c,blob(P,False),w,cl,a)
def inside(c,p,f): c.save();c.clipPath(p,True);f();c.restore()
def lp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def ME(w=16.,o=0.,c=0.,x=0.,tee=0.): return dict(w=float(w),o=float(o),c=float(c),x=float(x),tee=float(tee))
V_=dict(ve='#E8A93C',vd='#B97A2C',badge='#F6F0DC')
D0=dict(at=(0.,0.),face=1,p=(0.,0.),c=(0.,0.),h=(0.,0.),tilt=0.,yaw=.55,nod=0.,sq=1.,lid=(.38,.38),px=.3,py=.1,pr=1.,eye=1.,brow=0.,ang=0.,m=ME(),hl=None,hr=None,kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,lb=False,rb=False,fl=None,fr=None,bk=0.,cap=1.,hairup=0.,arms=None,sweat=0.)
S_=dict(lank=dict(hip=-196.,ch=-262.,hw=20.,sw=46.,a=(82.,78.),l=(102.,98.),hs=.95,rl=(17.,14.,12.),sk='#F2989A',sd='#D06C80'),tub=dict(hip=-62.,ch=-140.,hw=40.,sw=74.,a=(54.,52.),l=(32.,30.),hs=1.05,rl=(24.,21.,19.),sk='#7C7684',sd='#5B5568'))
def rst(w): s=S_[w];return dict(hl=(-s['sw']-8,s['ch']+sum(s['a'])*.84),hr=(s['sw']+8,s['ch']+sum(s['a'])*.84),fl=(-s['hw'],0.,0.),fr=(s['hw'],0.,0.))
def eye2(c,L_,q,lw,skd,bh=24.,bt=5.,hair=IP):
    """L_: [(x,y,a,b)] left and right"""
    for i,(x,y,a,b) in enumerate(L_):
        sg=(-1,1)[i];a,b=a*q['eye'],b*q['eye'];E=ell(x,y,a,b);L=q['lid'][i]
        if L>=.96: F(c,E,skd);eg(c,E,lw*.8);crv(c,[(x-a*.92,y+b*.12),(x,y+b*.34),(x+a*.92,y+b*.12)],lw)
        else:
            F(c,E,'#FFFFFF')
            def in_():
                r=5.4*q['pr'];u,v=x+q['px']*(a-r-1),y+q['py']*(b-r-1);F(c,ell(u,v,r,r),IP)
                if L>.02: yy=y-b+L*2*b;g=q['ang']*sg*8;F(c,poly([(x-40,y-60),(x+40,y-60),(x+40,yy-g),(x-40,yy+g)]),skd);ln(c,[(x-40,yy+g),(x+40,yy-g)],lw*.9)
            inside(c,E,in_);eg(c,E,lw)
        b_=q['brow'][i] if isinstance(q['brow'],(tuple,list)) else q['brow']
        if abs(b_)>.01 or q['ang']: yb=y-bh-b_*9;g=q['ang']*sg*7;crv(c,[(x-13,yb+g+2),(x,yb-2),(x+13,yb-g+2)],bt,hair)
def mouth(c,G,mx,my,m,lw):
    w,o,cv=m['w'],m['o'],m['c'];mx+=m['x']*8
    if o<.06: crv(c,[(mx-w,my-cv*6),(mx,my+cv*4),(mx+w,my-cv*6)],lw)
    else:
        h=30*o;p=blob([(mx-w,my-cv*6),(mx,my-2),(mx+w,my-cv*6),(mx+w*.8,my+h*.7),(mx,my+h),(mx-w*.8,my+h*.7)]);F(c,p,'#5A2038');inside(c,p,lambda:(F(c,ell(mx,my+h+4,w*.7,h*.45),'#E0708A'),m['tee'] and F(c,rrect(mx-70,my-26,140,26+6*m['tee'],0),'#FFFFFF')));eg(c,p,lw)
def drops(c,x,y,t,n=2):
    for i in range(n): u=((t+i*7)%16)/16.;X,Y=x+(-1 if i%2 else 1)*(34+14*u),y-10+44*u*u;p=blob([(X,Y-9,0),(X+5,Y+2),(X,Y+7),(X-5,Y+2)]);F(c,p,'#CDEBF5',1-u*.4);eg(c,p,2.)
def arm_(c,G,S,h,k_,a,b,s,sg,vest=True,lw=LW,cuff=None):
    e,w,_=ik(S,h,*s['a'],b,1.4);an=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);rr=s['rl'];d=atan2(w[1]-e[1],w[0]-e[0])
    G.group([(p,s['sk'] if cuff is None else cuff) for p in handp(w,an,k_,s['hs'],-1 if sg>0 else 1)],lw=lw);G.group([(tube([S,e,lp(e,w,.94)],rr),s['sk'])],[(tube([add(S,(0,rr[0]*.8)),add(e,rot((0,rr[1]*.8),d)),add(w,rot((0,rr[2]*.8),d))],[r*.55 for r in rr]),s['sd'])],root=[(S[0]-sg*3,S[1]-2,rr[0]+4)]);return w,an
def kid(c,who,q,t=0,lw=LW,hand=None):
    """both of them"""
    s=S_[who];r=rst(who);q={**D0,**q}
    for k in r:
        if q[k] is None: q[k]=r[k]
    G=G_(c,lw);c.save();c.translate(*q['at']);c.scale(q['face'],1.);P=(q['p'][0],s['hip']+q['p'][1]);C0=(q['c'][0],s['ch']+q['c'][1]);ax=atan2(C0[1]-P[1],C0[0]-P[0])+pi/2;C=lambda x,y:add(C0,rot((x,y),ax));V=lambda x,y:add(P,rot((x,y),ax*.4));hw,sw=s['hw'],s['sw'];out={};X=q['yaw']
    def leg(sg):
        f=q['fl'] if sg<0 else q['fr'];A=V(sg*hw*.8,2);an=add((f[0],f[1]),rot((-2,-10),f[2]))
        if who=='lank':
            k,e,_=ik(A,an,*s['l'],-sg if q.get('kn') is None else q['kn'],1.5);G.group([(tube([A,k,e],[6.5,6.,6.]),'#E2667C'),(ell(*k,8.5,8.5),'#E2667C')]+[(tube([rot((-2,-10),f[2]),rot((x_,-3),f[2])],[5,4]).makeTransform(skia.Matrix.Translate(f[0],f[1])) if 0 else tube([add((f[0],f[1]),rot((-2,-9),f[2])),add((f[0],f[1]),rot((x_,-4),f[2]))],[5,4]),'#E2667C') for x_ in(-22,14,32)])
        else: k,e,_=ik(A,an,*s['l'],-sg,1.5);G.group([(tube([A,k,e],[23,20,18]),'#3E5C86')],[(tube([add(A,(13,0)),add(k,(13,0)),add(e,(12,0))],[12,11,11]),'#2C4468')]);G.group([(move(blob([(-22,-22,0),(-26,-4),(-22,0,0),(32,0,0),(38,-9),(24,-20),(6,-26,0)]),f[0],f[1],f[2]),'#D9574A')],[(move(rrect(-32,-7,80,10,0),f[0],f[1],f[2]),'#F6F0DC')])
    if q['arms']!='only': leg(-1);leg(1)
    SH={-1:C(-sw*.86,-16),1:C(sw*.86,-16)}
    def arm(sg):
        h,k_,a,b=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);out[sg]=arm_(c,G,SH[sg],h,k_,a,b,s,sg,lw=lw)
    if q['arms']=='only': arm(-1);arm(1);hand and hand(c,out);c.restore();return out
    if q['arms']!='no': (q['lb'] and arm(-1),q['rb'] and arm(1))
    if who=='lank': H_=lank_top(c,G,q,C,V,X,lw,t)
    else: H_=tub_top(c,G,q,C,V,X,lw,t)
    if q['arms']!='no': (q['lb'] or arm(-1),q['rb'] or arm(1))
    if hand and len(out)==2: hand(c,out)
    if q['sweat']: drops(c,H_[0],H_[1]-20,t,3)
    c.restore();out['h']=H_;return out
def badge(c,x,y): p=blob([(x,y-9,0),(x+7,y+3),(x,y+9),(x-7,y+3)]);F(c,p,V_['badge']);eg(c,p,2.2)
def lank_top(c,G,q,C,V,X,lw,t):
    sk,sd='#F2989A','#D06C80';G.group([(blob([V(-26,-20),V(-44,8)+(0,),V(-20,18),V(-30,36)+(0,),V(0,24),V(26,14),V(30,-20)]),sk)])          # the tail
    b=blob([C(-30,-34),C(0,-44),C(30,-34),C(50,2),V(44,-12),V(20,16),V(0,20),V(-20,16),V(-44,-12),C(-50,2)]);G.group([(b,sk)],[(blob([C(12,-60)+(0,),C(24,10),V(16,40)+(0,),V(120,40)+(0,),C(120,-60)+(0,)]),sd)])
    # the neck: an S that knows where the head is
    H0=(q['h'][0]+8*X+C(0,0)[0],-424+q['h'][1]);a=C(0,-30);bk=q['bk'];n1=add(lp(a,H0,.30),(-22-14*bk,6));n2=add(lp(a,H0,.68),(16+10*bk,4));hd=q['tilt']
    G.group([(tube([a,n1,n2,add(H0,(0,14))],[21,16,14,17]),sk)],[(tube([add(a,(10,0)),add(n1,(9,0)),add(n2,(9,0)),add(H0,(10,14))],[9,7,7,8]),sd)],root=[(a[0],a[1],23)]);G.group([(blob([C(-26,-30),C(-12,-14)+(0,),C(-4,-24),C(4,-10)+(0,),C(12,-22),C(26,-30),C(0,-42)]),'#E9EEF0')])
    for sg in(-1,1):  # the vest
        p=blob([C(sg*20,-40),C(sg*44,-28),C(sg*53,4),V(sg*46,-14),V(sg*38,10)+(0,),V(sg*8+4,16)+(0,),V(sg*14,-14),C(sg*16,6),C(sg*10,-20)+(0,)]);G.group([(p,V_['ve'])],[(blob([C(26,-70)+(0,),C(34,10),V(26,40)+(0,),V(120,40)+(0,),C(120,-70)+(0,)]),V_['vd'])]);sg>0 and badge(c,*C(27,16))
    c.save();c.translate(*H0);c.rotate(math.degrees(hd));c.scale(1/q['sq']**.5,q['sq']);Y=q['nod']*12
    for i in range(3): G.group([(tube([(-14-X*14,-10),(-40-X*16-i*5,-14+i*9-q['hairup']*30),(-62-X*14-i*4,-4+i*13-q['hairup']*54)],[5,4,1.5]),'#C24A66')])
    hdp=blob([(-34,-6),(-26,-34),(4,-42),(32,-30),(38,0),(28,22),(0,30),(-26,22)]);G.group([(hdp,sk)],[(blob([(16,-60,0),(24,0),(10,40,0),(90,40,0),(90,-60,0)]),sd,.8)])
    m=q['m'];bx=X*30;L=92*abs(X)+16;o=m['o']*20;d=1 if X>=0 else -1;by=6+Y                                                                 # the beak, both halves
    dn=14*abs(X);tip=lambda y0:blob([(bx+L*.62*d,by-40,0),(bx+L*.70*d,by+60,0),(bx+(L+30)*d,by+60,0),(bx+(L+30)*d,by-40,0)])
    G.group([(blob([(bx-15*d,by+2,0),(bx+L*.55*d,by+6+o*.6),(bx+(L-14)*d,by+12+dn+o,0),(bx+L*.45*d,by+16+o*.5),(bx-12*d,by+15)]),'#E8C89A')],[(tip(0),'#1E1520')])
    if o>2: F(c,poly([(bx-6*d,by+4),(bx+L*.6*d,by+4),(bx+L*.5*d,by+6+o*.6),(bx-4*d,by+10)]),'#5A2038')
    G.group([(blob([(bx-18*d,by+5,0),(bx-14*d,by-12),(bx+L*.42*d,by-10),(bx+L*.86*d,by-1),(bx+(L-4)*d,by+16+dn-m['c']*3,0),(bx+L*.72*d,by+10),(bx+L*.4*d,by+7),(bx,by+6+m['c']*3)]),'#F8EAD0')],[(blob([(bx-20*d,by+1,0),(bx+L*.5*d,by+2),(bx+L*d,by+12,0),(bx+L*.4*d,by+18),(bx-20*d,by+14,0)]),'#E8C89A',.8),(tip(0),'#1E1520')]);F(c,ell(bx+L*.22*d,by-3,3.6,1.8),IP)
    eye2(c,[(X*13-15,-13+Y,14,15.5),(X*13+15,-13+Y,14*(1-.12*X),15.5)],q,lw,'#DC7C88',26,5.)
    if q['cap']: cy=-34;G.group([(blob([(-33,cy+14,0),(-32,cy-12),(-4,cy-28),(26,cy-16),(34,cy+10,0),(4,cy+3)]),'#2F8F88')],[(blob([(10,cy-40,0),(14,cy,0),(16,cy+30,0),(80,cy+30,0),(80,cy-40,0)]),'#1F6468')]);G.group([(blob([(-28*(1 if X>=0 else -1),cy+12),(-62*(1 if X>=0 else -1),cy+16),(-66*(1 if X>=0 else -1),cy+23),(-30*(1 if X>=0 else -1),cy+22)]),'#2F8F88')])
    c.restore();return H0
def tub_top(c,G,q,C,V,X,lw,t):
    sk,sd='#7C7684','#5B5568';b=blob([C(-54,-40),C(0,-52),C(54,-40),C(80,14),V(84,-22),V(58,20),V(0,28),V(-58,20),V(-84,-22),C(-80,14)]);G.group([(b,sk)],[(blob([C(-30,-10),C(0,-20),C(30,-10),C(46,30),V(40,14),V(0,28),V(-40,14),C(-46,30)]),'#D8D2CE'),(blob([C(32,-90)+(0,),C(52,20),V(40,60)+(0,),V(190,60)+(0,),C(190,-90)+(0,)]),sd,.75)]);crv(c,[V(-4,-18),V(0,-14),V(4,-18)],3.)
    G.group([(blob([V(-80,-4),V(0,8),V(80,-4),V(62,24),V(0,32),V(-62,24)]),'#3E5C86')],[(blob([V(30,-20)+(0,),V(30,50)+(0,),V(140,50)+(0,),V(140,-20)+(0,)]),'#2C4468')])
    for sg in(-1,1):
        p=blob([C(sg*30,-50),C(sg*62,-34),C(sg*86,16),V(sg*88,-20),V(sg*78,8)+(0,),V(sg*46,14)+(0,),C(sg*44,30),C(sg*30,-14)]);G.group([(p,V_['ve'])],[(blob([C(56,-90)+(0,),C(66,20),V(60,60)+(0,),V(190,60)+(0,),C(190,-90)+(0,)]),V_['vd'])]);sg>0 and badge(c,*C(58,34))
    H0=(q['h'][0]+C(0,0)[0],-222+q['h'][1]);c.save();c.translate(*H0);c.rotate(math.degrees(q['tilt']));c.scale(1/q['sq']**.5,q['sq']);Y=q['nod']*12;Z=X*20
    [G.group([(ell(sg*50-X*6,-36,17,16),'#3A3444')],[(ell(sg*50-X*6+2,-33,9,8),'#D8A0A0')]) for sg in(-1,1)]
    hd=blob([(-66,4),(-56,-38),(0,-56),(56,-38),(66,4),(56,40),(0,54),(-56,40)]);st=lambda sg:blob([(Z+sg*8,-70,0),(Z+sg*8,-20),(Z+sg*14,16),(Z+sg*34,30),(Z+sg*52,6),(Z*.6+sg*50,-26),(Z*.4+sg*46,-70,0)])
    G.group([(hd,'#F1ECE4')],[(st(-1),'#3A3444'),(st(1),'#3A3444'),(blob([(34+Z*.4,-80,0),(46,0),(24,70,0),(110,70,0),(110,-80,0)]),'#8A7F92',.35)]);[crv(c,[(sg*58,16+i*9),(sg*70,20+i*9)],2.6) for sg in(-1,1) for i in range(2)]
    eye2(c,[(Z-21,-9+Y,15,16),(Z+21,-9+Y,15,16)],q,lw,'#4C4558',26,5.5,'#F1ECE4');nx=X*32
    G.group([(blob([(nx-20,8+Y),(nx,0+Y),(nx+20,8+Y),(nx+24,22+Y),(nx,32+Y),(nx-24,22+Y)]),'#F7F3EC')]);G.group([(blob([(nx-13,4+Y),(nx,0+Y),(nx+13,4+Y),(nx+6,14+Y),(nx-6,14+Y)]),'#2A1E2E')]);F(c,ell(nx-4,5+Y,3.5,2),'#8A7F92');mouth(c,G,nx*.92,25+Y,q['m'],lw)
    q['hairup'] and None;c.restore();return H0
def boss(c,x,y,f=1,t=0,s=1.,look=(.4,0.),mad=0.,shades=0.,pt=None,ink=IP,cols=None,lw=LW,tick=None):
    """he was here before you were. pt: where an eye points"""
    sk,sh,shd,ti=cols or ('#C9B07A','#B9674A','#8A4640','#3E5C86');G=G_(c,lw,ink);c.save();c.translate(x,y);c.scale(s*f,s)
    G.group([(blob([(-58,0,0),(-44,-14),(-10,-18),(22,-26),(30,-50),(44,-54),(54,-40),(50,-12),(56,0,0)]),sk)],[(blob([(-60,-5,0),(60,-5,0),(60,6,0),(-60,6,0)]),mixc(sk,'#5A3A3A',.35))]);G.group([(ell(-10,-42,37,36),sh)],[(ell(4,-30,34,34),shd,.6)]);G.group([(ell(-10,-42,23,22),'#F6F0DC')],lw=lw*.8);T=(t if tick is None else tick);ln(c,[(-10,-42),polar((-10,-42),-pi/2+T*.02,10)],3.2,ink);ln(c,[(-10,-42),polar((-10,-42),-pi/2+(T//12)*pi/6,16)],2.4,ink);[F(c,ell(*polar((-10,-42),i*pi/2,18),1.8,1.8),ink) for i in range(4)]
    E=[(34,-84),(56,-80)] if pt is None else [(34+pt[0]*20,-84+pt[1]*20),(56,-80)]
    for i,(ex,ey) in enumerate(E):
        G.group([(tube([(38+i*8,-46),((38+i*8+ex)/2+3,(ey-46)/2-6),(ex,ey)],[4.6,4,4]),sk)],lw=lw*.9)
        if shades<.5: F(c,ell(ex,ey,10,11),'#FFFFFF');inside(c,ell(ex,ey,10,11),lambda:(F(c,ell(ex+look[0]*4,ey+look[1]*5,4,4),ink),mad and (F(c,poly([(ex-14,ey-20),(ex+14,ey-20),(ex+14,ey-9+7*mad*(1 if i==0 else .3)),(ex-14,ey-9+7*mad*(.3 if i==0 else 1))]),mixc(sk,'#5A3A3A',.3)))));eg(c,ell(ex,ey,10,11),lw,ink)
    if shades>=.5: G.group([(rrect(E[0][0]-13,E[0][1]-9,25,18,5),'#1E1724'),(rrect(E[1][0]-12,E[1][1]-9,25,18,5),'#1E1724')]);ln(c,[(E[0][0]+10,E[0][1]-4),(E[1][0]-10,E[1][1]-4)],4,ink);[ln(c,[(a-6,b-4),(a,b-5)],2.4,'#FFFFFF') for a,b in E]
    G.group([(blob([(38,-38,0),(56,-38,0),(60,-31),(48,-33),(36,-31)]),'#4A3444')],lw=lw*.7);G.group([(poly([(42,-24),(50,-24),(47,-18)]),ti),(poly([(46,-19),(52,-4),(46,2),(40,-4)]),ti)],lw=lw*.7);c.restore()
def bulb(c,x,y,a=0.,s=1.,on=0.,lw=LW,r=26.):
    """(x,y): the middle of the glass"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,lw);on>0 and [F(c,ell(0,0,r*k,r*k),'#FFF3B0',.20*on) for k in(1.5,2.1)];G.group([(rrect(-12,r-5,24,22,4),'#A9A3B0')],[(rrect(-14,r-2+i*7,28,3,0),'#77718A') for i in range(3)]);b=blob([(-r,-4),(-r*.72,-r*.8),(0,-r*1.08),(r*.72,-r*.8),(r,-4),(r*.62,r*.6),(12,r,0),(-12,r,0),(-r*.62,r*.6)]);F(c,b,mixc('#DCE6E8','#FFF6C4',on),.92 if on else .55);ln(c,[(-7,r-4),(-7,4),(-3,-4),(0,4),(4,-4),(7,4),(7,r-4)],2.2,'#8A7A60' if on<.5 else '#F08A2E');crv(c,[(-r*.6,-6),(-r*.45,-r*.55),(-r*.1,-r*.78)],3.4,'#FFFFFF');eg(c,b,lw);c.restore()
def moonb(c,x,y,r=80.,a=0.,on=1.,cap_=True,lw=LW,face=None):
    """nobody ever looks at the back of it"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));G=G_(c,lw)
    if cap_: G.group([(rrect(-r*.3,r*.9,r*.6,r*.42,r*.06),'#A9A3B0')],[(rrect(-r*.4,r*.98+i*r*.11,r*.8,r*.05,0),'#77718A') for i in range(3)])
    M_=ell(0,0,r,r);cl=mixc('#8E93A8','#FFF4CE',on);F(c,M_,cl);inside(c,M_,lambda:[F(c,ell(u*r,v*r,w*r,w*r*.92),mixc('#777C94','#E9D7A2',on)) for u,v,w in((-.4,-.3,.22),(.34,.26,.28),(-.2,.5,.13),(.5,-.42,.14),(.02,-.06,.09))]);eg(c,M_,lw);c.restore()
def stars_(seed,n,w,h,r0=1.2,r1=4.): R=random.Random(seed);return [(R.uniform(0,w),R.uniform(0,h),R.uniform(r0,r1),R.random()) for _ in range(n)]
SF_=stars_(9,420,1920,1080)
def deep(c,p,a=1.):
    """a window onto further out. It does not move with her"""
    c.save();c.clipPath(p,True);m=c.getTotalMatrix();iv=skia.Matrix();ok=m.invert(iv);c.concat(iv);g=skia.GradientShader.MakeLinear(points=[(0,0),(1500,1080)],colors=[col('#1A1250',a),col('#5A2A8E',a),col('#D8508A',a),col('#F2A060',a)],positions=[0,.45,.8,1.]);c.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Shader=g));[c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Color=col('#FFFFFF' if k<.7 else '#8FE8FF',.95*a))) for x,y,r,k in SF_];c.restore()
GL='#A8F0FF'
def one_(P,R):
    """a limb as a single outline. Now and then the sum doesn't come out; a hair's breadth further on it does"""
    for i in range(12):
        try: return skia.Simplify(tube([(x+.37*i,y+.23*i*(k%2)) for k,(x,y) in enumerate(P)],R))
        except RuntimeError: pass
    return tube(P,R,False)
def bigone(c,q,t=0,s=1.):
    """she sweeps up above. (0,0): her waist. Bigger than the weather"""
    q={**dict(at=(960.,1000.),h=(0.,0.),tilt=0.,hl=(-420.,-80.),hr=(420.,-80.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,px=0.,py=.3,lid=.0,brow=0.,ang=0.,m=ME(30,0,0),glow=0.,broom=None),**q};c.save();c.translate(*q['at']);c.scale(s,s);LW2=5.
    def part(p,w=LW2): eg(c,p,w+16,GL,.10);eg(c,p,w+8,GL,.18);deep(c,p);eg(c,p,w,GL)
    SH={-1:(-230,-330),1:(230,-330)};out={}
    if q['broom']: x,y,a=q['broom'];c.save();c.translate(x,y);c.rotate(math.degrees(a));part(tube([(0,-520),(0,200)],[13,13]));p=blob([(-60,190,0),(60,190,0),(110,330,0),(60,316),(20,336),(-30,316),(-110,330,0)]);part(p);c.restore()
    b=blob([(-190,-400),(0,-430),(190,-400),(290,-300),(260,-80),(300,160,0),(-300,160,0),(-260,-80),(-290,-300)]);part(b);D_=blob([(-120,-250,0),(120,-250,0),(170,-60),(300,160,0),(-300,160,0),(-170,-60)]);F(c,D_,'#3E5C86',.62);eg(c,D_,4,GL);[ln(c,[(sg*105,-245),(sg*150,-405)],16,'#3E5C86',.8) or 0 for sg in(-1,1)];[(F(c,ell(sg*104,-236,15,15),'#FFE9A0'),eg(c,ell(sg*104,-236,15,15),3,GL)) for sg in(-1,1)];pk=rrect(-60,-150,120,96,10);F(c,pk,'#2C4468',.7);eg(c,pk,3.4,GL)
    # head
    c.save();c.translate(q['h'][0],-560+q['h'][1]);c.rotate(math.degrees(q['tilt']));bn=blob([(-70,-170),(-30,-236),(40,-240),(84,-186),(60,-130),(-40,-124)]);part(bn);crv(c,[(-40,-170),(10,-214),(50,-176),(14,-150),(-6,-172)],4,GL);ln(c,[(-110,-216),(112,-150)],15,'#F2B04A');ln(c,[(112,-150),(134,-143)],9,'#F6E3C0')
    hd=blob([(-160,-10),(-130,-120),(0,-156),(130,-120),(160,-10),(120,110),(0,150),(-120,110)]);part(hd);fr=blob([(-152,-40,0),(-120,-122),(0,-160),(120,-122),(152,-40,0),(80,-92),(10,-70),(-60,-96)]);deep(c,fr);F(c,fr,'#1A1250',.55);eg(c,fr,4,GL)
    for sg in(-1,1):
        x=sg*62;E=ell(x,0,44,46);gl=q['glow'];gl>0 and [F(c,ell(x,0,44*k,46*k),'#FFF6C4',.25*gl) for k in(1.35,1.8)];F(c,E,mixc('#F4FBFF','#FFF6B0',gl))
        def in_(x=x,sg=sg):
            u,v=x+q['px']*20,q['py']*22;gl<.9 and ([crv(c,[polar((u,v),k*pi+t*.03+j*.55,3+j*4.4) for j in range(7)],5.5,'#6A34A8') for k in range(2)],F(c,ell(u,v,7,7),'#1A1250'))
            if q['lid']>.02: yy=-46+q['lid']*92;F(c,poly([(x-60,-70),(x+60,-70),(x+60,yy-q['ang']*sg*14),(x-60,yy+q['ang']*sg*14)]),'#3A2078');ln(c,[(x-60,yy+q['ang']*sg*14),(x+60,yy-q['ang']*sg*14)],4,GL)
        inside(c,E,in_);eg(c,E,4.5,GL);y=-66-q['brow']*12;g=q['ang']*sg*16;crv(c,[(x-40,y+g+6),(x,y-6),(x+40,y-g+6)],12,GL)
    ns=blob([(-20,34),(0,10),(20,34),(0,48)]);eg(c,ns,4,GL);m=q['m'];w,o,cv=m['w'],m['o'],m['c']
    if o<.06: crv(c,[(-w,84-cv*10),(0,84+cv*8),(w,84-cv*10)],6,GL)
    else: p=blob([(-w,78-cv*8),(0,74),(w,78-cv*8),(w*.8,78+44*o),(0,78+60*o),(-w*.8,78+44*o)]);F(c,p,'#1A0A38');eg(c,p,5,GL)
    c.restore()
    for sg in(-1,1):
        if q.get('noL' if sg<0 else 'noR'): continue
        h,k_,a,bb=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);e,w_,_=ik(SH[sg],h,300,290,bb,1.4);an=a if a is not None else atan2(w_[1]-e[1],w_[0]-e[0]);out[sg]=(w_,an);part(one_([SH[sg],e,w_],[62,52,44]));Gg=G_(c,5.,'#8A5A1E');Gg.group([(tube([lp(e,w_,.72),lp(e,w_,1.02)],[58,50],False),'#F7C94A')],[(tube([add(lp(e,w_,.72),(0,34)),add(w_,(0,34))],[30,26]),'#D99A2E')]);Gg.group([(p,'#F7C94A') for p in handp(w_,an,k_,3.6,-1 if sg>0 else 1)])
    c.restore();return out
if __name__=='__main__':
    S=skia.Surface(2600,1500);c=S.getCanvas();c.clear(col('#C9B8C4'))
    kid(c,'lank',dict(at=(200,560)));kid(c,'tub',dict(at=(430,560)));kid(c,'lank',dict(at=(700,560),yaw=-.9,lid=(0,0),brow=1.,m=ME(16,.8),hl=(-130,-380),bl=-1,kl='zeig',hr=(80,-180),px=-.8));kid(c,'tub',dict(at=(960,560),yaw=-.5,lid=(0,0),eye=1.25,pr=.6,brow=1.,m=ME(24,.8,-.4,0,1),hl=(-60,-170),hr=(60,-170),kl='griff',kr='griff',sweat=1.),7);kid(c,'lank',dict(at=(1230,560),yaw=.1,m=ME(16,0,.8),lid=(.5,.5),hr=(110,-330),kr='griff',br=1),0,LW,lambda c,o:bulb(c,o[1][0][0]+4,o[1][0][1]-46,0,1.,1.));kid(c,'tub',dict(at=(1480,560),yaw=.6,m=ME(24,.6,.9,0,1),lid=(.2,.2),hr=(130,-240),kr='offen',br=1))
    boss(c,1700,560);boss(c,1840,560,-1,30,1.,(0,0),1.);boss(c,1980,560,1,30,1.,(0,0),0.,1.);boss(c,2120,560,1,50,1.,(.2,-.8),0.,0.,(.4,-1.6));bulb(c,2300,420,.3,1.6,0.);moonb(c,2460,400,90)
    R=skia.Rect.MakeXYWH(0,640,1500,860);c.drawRect(R,skia.Paint(Color=col('#101638')));c.save();c.clipRect(R);bigone(c,dict(at=(480,1420),hr=(330,-420),kr='zeig',ar=-1.2,br=1),0,.78);bigone(c,dict(at=(1120,1430),glow=1.,ang=.8,brow=-.6,m=ME(60,1.,-.6),hl=(-300,-560),hr=(300,-560),kl='offen',kr='offen',bl=-1,br=1),0,.72);c.restore();kid(c,'lank',dict(at=(1700,1420),yaw=.8,fl=(-60,0,0),fr=(80,-30,.3),c=(20,0),h=(40,6),m=ME(16,.4)),0,6.);kid(c,'tub',dict(at=(2100,1420),yaw=.0,m=ME(30,0,.8)),0,6.)
    cv2.imwrite('/tmp/p9_cast.jpg',S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],[1,90])
