"""wer.py: who lives here. (0,0) is the floor. m: 0 what it is in the light .. 1 what it is. python3 wer.py -> /tmp/stairs.jpg
the girl has to bring something up. mantel, regen, wagen, pflanze, schirm: they hang and stand about on the landings. sessel: ordered it"""
from pik import *
# ------------------------------------------------------------------ she
M0=dict(pel=(0.,-206.),chest=(0.,-322.),head=(4.,-404.),tilt=0.,yaw=.5,nod=0.,hl=(-60.,-206.),hr=(62.,-206.),kl='faust',kr='faust',al=None,ar=None,bl=1,br=-1,fl=(-30.,0.,0.),fr=(32.,0.,0.),dl=1,dr=1,lid=(.12,.12),px=.3,py=0.,pr=1.,eye=1.,ang=.15,brow=0.,mouth='zu',J=1.,schal=(-70.,40.),haar=0.,box=None,near='r',sq=1.,brille=0.,blass=0.)
JA,JD,HE,HD='#F0582E','#A62A3C','#26B0A4','#147078';SK,SD='#C07A4C','#7F4434';HO,HOD='#3A3560','#221F40'
def stiefel(x,y,a,d=1,s=1.):
    P=[(-24,-46,0),(-26,-6),(-24,0,0),(66,0,0),(72,-12),(60,-30),(30,-38),(20,-48,0)];return move(blob([(p[0]*d*s,p[1]*s)+tuple(p[2:]) for p in P]),x,y,a),move(poly([(-28*d*s,-9*s),(76*d*s,-9*s),(76*d*s,6*s),(-28*d*s,6*s)]),x,y,a)
def karton(G,x,y,a=0.,s=1.,auf=0.,warm=1.):
    """what it's all about. warm: how much it shines in the dark"""
    m=lambda p:move(p,x,y,a,s)
    if warm>0 and G.L<.5: [G.fill(m(ell(0,-8,130*k,64*k)),WARM,.08*warm,True) for k in(1.,.72,.48)]
    if auf>0: G.group([(m(poly([(-78,-14),(78,-14),(92,-14-96*auf),(-64,-14-96*auf)])),'#E9D9B8')],[(m(poly([(-60,-24),(60,-24),(70,-14-84*auf),(-52,-14-84*auf)])),'#D9C49A')],rand=False)
    G.group([(m(poly([(-84,-15),(80,-15),(88,-4),(88,11),(-78,11),(-84,2)])),'#F1E4C6')],[(m(poly([(-90,-4),(100,-4),(100,20),(-90,20)])),'#CDB284'),(m(poly([(-90,2),(100,2),(100,6),(-90,6)])),'#D9402E')])
def maed(c,q,lw=4.4,t=0,L=1.,rand=None,r=(-6.,-4.),over=None):
    """she. yaw: where she looks, -1..1"""
    q={**M0,**q};G=Pik(c,lw,L,rand,r,tief=.62);c.save();c.scale(1/max(.3,q['sq'])**.5,q['sq']);P,C,Hd=q['pel'],q['chest'],q['head'];ax=atan2(C[1]-P[1],C[0]-P[0])+pi/2;R=lambda o,p:add(o,rot(p,ax));out={}
    def bein(h,F,d,near):
        an=add(F[:2],rot((-4*d,-40),F[2]));k,e,_=ik(h,an,85,85,-d,1.25);cl=HO if near else HOD;b,so=stiefel(F[0],F[1],F[2],d);G.group([(tube([h,k,e],[25,17,14]),cl)],[(poly([add(h,(-40*1,-20)),add(h,(-4,-20)),add(k,(-3,0)),add(e,(-2,20)),add(e,(-40,20)),add(k,(-40,0))]),HOD)],root=[(h[0],h[1],26)]);G.group([(b,'#2B2636' if near else '#1E1A28')],[(so,'#F2C23A')])
    def arm(s,h,kind,a,bend,near,who):
        e,w,_=ik(s,h,76,72,bend,1.22);aa=atan2(w[1]-e[1],w[0]-e[0]) if a is None else a;d=atan2(e[1]-w[1],e[0]-w[0]);G.group([(z,SK if near else mixc(SK,SD,.6)) for z in handp(w,aa,kind,.86,-1 if who=='hl' else 1)],lw=lw*.9)
        cf=polar(w,d,12);n=(-sin(d),cos(d));J=JA if near else mixc(JA,JD,.7);G.group([(tube([s,e,polar(w,d,26)],[21,19,18],cap=(1,0)),J),(poly([add(polar(w,d,30),(n[0]*18,n[1]*18)),add(cf,(n[0]*25,n[1]*25)),add(cf,(-n[0]*25,-n[1]*25)),add(polar(w,d,30),(-n[0]*18,-n[1]*18))]),J)],[(poly([add(s,(-30,14)),add(s,(20,16)),add(e,(6,8)),add(w,(4,8)),add(w,(-30,40)),add(e,(-20,50))]),JD),(poly([add(cf,(n[0]*30,n[1]*30)),add(cf,(-n[0]*30,-n[1]*30)),add(polar(w,d,20),(-n[0]*30,-n[1]*30)),add(polar(w,d,20),(n[0]*30,n[1]*30))]),'#F6EBD8')],root=[(s[0]+(8 if s[0]<C[0] else -8),s[1]+8,24)] if near else None);out[who]=(w,aa)
    S1,S2=R(C,(-52,6)),R(C,(52,6));P1,P2=R(P,(-18,0)),R(P,(18,0));nl=q['near']=='l'
    # the scarf behind her
    sx,sy=q['schal'];n0=R(C,(-10,-24));m=(n0[0]+sx*.5,n0[1]+sy*.25-10);e=(n0[0]+sx,n0[1]+sy);v=atan2(e[1]-m[1],e[0]-m[0])+pi/2;G.group([(poly([add(n0,(0,-12)),add(m,polar((0,0),v,-15)),add(e,polar((0,0),v,-20)),add(e,polar((0,0),v,20)),add(m,polar((0,0),v,14)),add(n0,(0,14))]),'#F2C23A')],[(poly([add(e,polar((0,0),v,-30)),add(e,polar((0,0),v,30)),add(lin2(e,m,.18),polar((0,0),v,30)),add(lin2(e,m,.18),polar((0,0),v,-30))]),'#B8283E'),(poly([add(lin2(e,m,.5),polar((0,0),v,-30)),add(lin2(e,m,.5),polar((0,0),v,30)),add(lin2(e,m,.72),polar((0,0),v,30)),add(lin2(e,m,.72),polar((0,0),v,-30))]),'#B8283E')])
    a1,a2=((S1,'hl','kl','al','bl'),(S2,'hr','kr','ar','br')) if not nl else ((S2,'hr','kr','ar','br'),(S1,'hl','kl','al','bl'))
    arm(a1[0],q[a1[1]],q[a1[2]],q[a1[3]],q[a1[4]],False,a1[1])
    bein(P1 if not nl else P2,q['fl' if not nl else 'fr'],q['dl' if not nl else 'dr'],False);bein(P2 if not nl else P1,q['fr' if not nl else 'fl'],q['dr' if not nl else 'dl'],True)
    J=lambda x,y,*r:(R(C,(x,y)) if y<70 else R(P,(x,y-116)))+tuple(r)
    G.group([(tube([R(C,(0,0)),add(Hd,(0,30))],[17,16]),SK)],[(poly([add(Hd,(-60,0)),add(Hd,(60,0)),add(Hd,(60,62)),add(Hd,(-60,62))]),SD)])
    G.group([(poly([J(-24,-24),J(-62,-10),J(-72,20),J(-60,70),J(-76,128),J(-66,142),J(66,142),J(76,128),J(60,70),J(72,20),J(62,-10),J(24,-24)]),JA)],[(poly([J(-120,-40),J(-30,-40),J(-14,20),J(-34,80),J(-10,170),J(-120,170)]),JD),(poly([J(-90,96),J(90,96),J(90,110),J(-90,110)]),'#F6EBD8'),(poly([J(-3,-30),J(4,-30),J(5,160),J(-2,160)]),'#7A1E34'),(poly([J(30,30),J(52,30),J(48,56),J(34,56)]),'#F6EBD8')])
    G.group([(poly([R(C,(-34,-34)),R(C,(-40,-10)),R(C,(-6,6)),R(C,(34,-8)),R(C,(32,-34))]),'#F2C23A')],[(poly([R(C,(-60,-44)),R(C,(-14,-44)),R(C,(-18,20)),R(C,(-60,20))]),'#C98A1E')])
    if q['box'] is not None: karton(G,*q['box'])
    over and over(G,out)
    kopf_m(G,q,lw)
    arm(a2[0],q[a2[1]],q[a2[2]],q[a2[3]],q[a2[4]],True,a2[1])
    c.restore();return out
lin2=lambda a,b,u:(lerp(a[0],b[0],u),lerp(a[1],b[1],u))
def kopf_m(G,q,lw):
    c=G.c;c.save();c.translate(*map(float,q['head']));c.rotate(math.degrees(q['tilt']));yw,nd=q['yaw'],q['nod'];X,Y=yw*20,nd*14;d=1 if yw>=0 else -1;h=q['haar'];sk=mixc(SK,'#E8D8C8',q['blass']*.5)
    # hair behind: three spikes to each side
    for sg in(-1,1): k=1-.35*max(0,sg*yw);G.group([(poly([(sg*30,-30),(sg*62*k,-6),(sg*(86+8*h)*k,14-10*h),(sg*64*k,20),(sg*(82+10*h)*k,44-14*h),(sg*54*k,40),(sg*(60+8*h)*k,66-10*h),(sg*26,44)]),'#241F38')],[(poly([(sg*52*k,2),(sg*80*k,14),(sg*60*k,18)]),'#4A5AA8')])
    fc=blob([(-50,-40,0),(-50,4),(-40,30,0),(X*.6-10,62,0),(X*.6+12,62,0),(40,30,0),(50,4),(50,-40,0)]);G.group([(fc,sk)],[(poly([(-90*d,-60),(-18*d+X*.3,-60),(-26*d+X*.4,6),(-8*d+X*.6,40),(X*.6-2*d,90),(-90*d,90)]),mixc(SD,'#B8A8A8',q['blass']*.5))])
    [G.fill(ell(X*1.1+sg*26+k*7,24+Y+abs(k)*3,2.2,2.2),SD) for sg in(-1,1) for k in(-1,0,1)]
    for i,sg in enumerate((-1,1)):
        k=1-.24*max(0,sg*yw);x,y=X*1.25+sg*25*(1-.1*abs(yw)),-4+Y;a,b=19*k*q['eye'],22*q['eye'];an=q['ang']*sg;E=blob([(x-a,y-b*.5,0),(x-a*.4,y-b),(x+a*.5,y-b),(x+a,y-b*.45,0),(x+a*.8,y+b*.6),(x,y+b),(x-a*.8,y+b*.6)]);G.fill(E,'#FFFDF6',1.,True)
        def in_():
            r=11.5*q['pr'];u,v=x+q['px']*(a-7),y+q['py']*(b-9);G.fill(ell(u,v,r,r*1.12),'#2FB573',1.,True);G.fill(ell(u,v,r*.55,r*.66),TI,1.,True);G.fill(ell(u+4,v-5,3.4,3.4),'#FFFFFF',1.,True);l=q['lid'][i]
            if l>-.8: yy=y-b+l*2*b;G.fill(poly([(x-60,y-80),(x+60,y-80),(x+60,yy-an*22),(x-60,yy+an*22)]),mixc(sk,SD,.45));G.line([(x-a-5,yy+an*(a+4)*.36),(x+a+5,yy-an*(a+4)*.36)],lw*1.3,taper=(1,1),sm=False)
        G.clip(E,in_);l=q['lid'][i];c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(G.ink),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.62));G.line([(x-a-3,y-b*.5),(x-a*.4,y-b-1),(x+a*.5,y-b-1),(x+a+3,y-b*.45)],lw*1.35,taper=(.8,.8));br=q['brow'];G.line([(x-sg*13-8,y-b-13-br+an*13),(x+8,y-b-15-br-an*8),(x+sg*6+13,y-b-12-br-an*13)],7.5,'#241F38',(.9,.4),sm=False)
    G.line([(X*1.5+3*d,12+Y),(X*1.7+8*d,22+Y),(X*1.6-1*d,25+Y)],lw*.85,'#5E2C2A',(.3,.8),sm=False)
    mx,my=X*1.2,40+Y;m=q['mouth'];J=q['J']
    if m=='zu': G.line([(mx-10,my),(mx+12,my-1)],lw*.9,sm=False)
    elif m=='smile': G.line([(mx-15,my-4),(mx-4,my+4),(mx+18,my-8)],lw*1.,taper=(.5,.5))
    elif m=='schief': G.line([(mx-13,my+3),(mx+2,my-1),(mx+14,my-7)],lw*.95)
    elif m=='pfeif': G.group([(ell(mx+4,my,5.5,5),'#5A1A2E')],lw=lw*.7,rand=False)
    elif m=='o': G.group([(ell(mx+2,my+2,8*J,10*J),'#5A1A2E')],lw=lw*.7,rand=False)
    elif m=='voll': G.group([(ell(mx+20*d,my-4,17,15),sk)],lw=lw*.7,rand=False);G.line([(mx-12,my+4),(mx+2,my+1),(mx+12,my+5)],lw*.9)
    elif m=='zaehne': G.group([(poly([(mx-20,my-7),(mx+22,my-9),(mx+17,my+9),(mx-15,my+10)]),'#FFFDF6')],[(poly([(mx-30,my),(mx+30,my-1),(mx+30,my+1),(mx-30,my+2)]),'#1A1524')]+[(poly([(mx+u,my-20),(mx+u+1.6,my-20),(mx+u+1.6,my+20),(mx+u,my+20)]),'#1A1524') for u in(-9,1,11)],lw=lw*.7,rand=False)
    else: G.group([(blob([(mx-20,my-9,0),(mx+22,my-11,0),(mx+17,my+10*J),(mx+2,my+20*J),(mx-15,my+11*J)]),'#5A1A2E')],[(ell(mx+2,my+22*J,14,10*J),'#D9506A'),(poly([(mx-16,my-16),(mx+20,my-16),(mx+17,my-4),(mx-13,my-3)]),'#FFFDF6')],lw=lw*.7,rand=False)
    # the helmet: a shell, a stripe, goggles
    G.group([(blob([(-60,-20,0),(-66,-60),(-44,-100),(0,-114),(44,-100),(66,-60),(60,-20,0),(46+X*.2,-38,0),(X*.6,-46),(-46+X*.2,-38,0)]),HE)],[(blob([(-110,0,0),(-110,-130,0),(-20,-116),(-34,-70),(-32,-20,0)]),HD),(poly([(X*.7-11,-130),(X*.7+13,-130),(X*.9+15,-30),(X*.9-12,-30)]),'#F6EBD8'),(poly([(36,-92),(52,-70),(50,-52),(38,-70)]),'#8FE8DC')])
    y=-66-q['brille'];G.group([(poly([(-66,y-6),(66,y-6),(66,y+8),(-66,y+8)]),'#2B2636')],lw=lw*.8,rand=False);[G.group([(blob([(X*.8+sg*24-22,y-12,0),(X*.8+sg*24+20,y-14,0),(X*.8+sg*24+22,y+10),(X*.8+sg*24,y+18),(X*.8+sg*24-22,y+10)]),'#2B2636')],[(blob([(X*.8+sg*24-15,y-7,0),(X*.8+sg*24+14,y-8,0),(X*.8+sg*24+15,y+7),(X*.8+sg*24,y+12),(X*.8+sg*24-15,y+7)]),'#F2A33A'),(poly([(X*.8+sg*24-8,y-10),(X*.8+sg*24+2,y-10),(X*.8+sg*24-6,y+14),(X*.8+sg*24-16,y+14)]),'#FFE0A0')],lw=lw*.9) for sg in(-1,1)]
    c.restore()
# ------------------------------------------------------------------ they
def V(q,**k): return {**k,**q}
def mantel(c,q,lw=4.6,t=0,L=1.,rand=None,r=(6.,4.)):
    """a coat with a hat. what looks like the place for the buttons is a mouth"""
    q=V(q,m=0.,hl=None,hr=None,auf=0.,hut=(0.,0.,0.),lid=0.,px=0.,py=0.,sl=.7,lean=0.,al=None,ar=None,zug=0.,sauce=0.,augen=1,ohnehut=0);G=Pik(c,lw,L,rand,r);m=q['m'];A=lambda a,b:a+(b-a)*m;B,BD='#4E7A5A','#2A4A40';le=q['lean'];S=lambda P:[(x+le*(-y/360.)*120,y)+tuple(z) for x,y,*z in P];w=lambda i:4*sin(t*.22+i*1.7)*m
    shy=A(-318,-348);
    for sg,k in((-1,'hl'),(1,'hr')):
        s=S([(sg*A(50,104),shy+8)])[0];h=q[k] or (sg*A(66,150),A(-128,-140));e,z,_=ik(s,h,max(96,.5*hypot(h[0]-s[0],h[1]-s[1])+6),max(92,.5*hypot(h[0]-s[0],h[1]-s[1])+6),-sg*(1 if h[1]>-330 else -1),1.1);a=atan2(z[1]-e[1],z[0]-e[0]) if q['al' if sg<0 else 'ar'] is None else q['al' if sg<0 else 'ar']
        m>.15 and krallen(G,z,a,'#1E2A2A',m*1.15,3,.36,52.);G.group([(tube([s,e,z],[A(19,24),A(20,22),A(22,30)],cap=(1,0)),B)],[(poly([add(s,(-60,10)),add(s,(10,20)),add(e,(4,10)),add(z,(0,0)),add(z,(-50,40)),add(e,(-40,60))]),BD)],root=[(s[0]-sg*10,s[1]+10,26)])
    n=7;hem=[(-A(84,118)+i*2*A(84,118)/n,-4-(A(2,26) if i%2 else 0)+w(i),0) for i in range(n+1)]
    bd=S([(-24,-364,0),(-A(46,96),-A(344,372)),(-A(62,130),shy,0),(-A(58,92),-240),(-A(70,104),-120)]+hem+[(A(70,104),-120),(A(58,92),-240),(A(62,130),shy,0),(A(46,96),-A(344,372)),(24,-364,0)]);G.group([(blob(bd),B)],[(poly(S([(-200,20),(-200,-400),(-A(18,40),-400),(-A(26,54),-300),(-A(10,30),-160),(-A(24,40),20)])),BD)]+([(poly(S([(-3,-350),(3,-350),(5,0),(-5,0)])),BD)]+[(ell(*S([(14,y)])[0],6,6),'#C9A24A') for y in(-270,-210,-150)] if m<.5 else []))
    if m>=.5:                                                    # it opens
        o=q['auf'];w0=lerp(16,74,o);T_,M_,U_=S([(0,-352)])[0],-250,S([(0,lerp(-170,-84,o))])[0];l,r_=S([(-w0,M_)])[0],S([(w0,M_)])[0];p=blob([(T_[0]-18,T_[1],0),(T_[0]+18,T_[1],0),r_,(U_[0],U_[1],0),l]);G.group([(p,'#7A1430')],[(ell(U_[0],U_[1]-30,30+20*o,50*o+14),'#E8506A')],rand=False);Z=zaehne(T_[0]-14,T_[1]+16,l[0],l[1],4,16+16*o,sg=-1)+zaehne(l[0],l[1],U_[0],U_[1],6,16+18*o,sg=-1)+zaehne(U_[0],U_[1],r_[0],r_[1],6,16+18*o,sg=-1)+zaehne(r_[0],r_[1],T_[0]+14,T_[1]+16,4,16+16*o,sg=-1);[(G.fill(z,cl,1.,L<.5),c.drawPath(z,skia.Paint(AntiAlias=True,Color=col(G.ink),Style=skia.Paint.kStroke_Style,StrokeWidth=2.4))) for z,cl in Z]
    for sg in(-1,1): G.group([(poly(S([(sg*4,-366),(sg*A(38,70),-A(352,396)),(sg*A(44,80),-A(320,338)),(sg*A(20,34),-A(300,312)),(sg*3,-330)])),mixc(B,BD,.3 if sg>0 else .75))])
    if q['sauce']>0: x,y=S([(26,-316)])[0];G.group([(blob([(x-16,y-6),(x,y-12),(x+15,y-4),(x+9,y+9),(x+2,y+24),(x-5,y+9)]),'#E8402E')],lw=lw*.7,rand=False)
    hx,hy=S([(0,-A(372,384))])[0];x,y,a=q['hut'];c.save();c.translate(hx+x,hy+y-34*m);c.rotate(math.degrees(a))
    if m>.3 and q['augen']: G.fill(poly([(-50,-2),(50,-2),(44,40),(16,58),(-16,58),(-44,40)]),TI,1.,True);[aug(G,sg*21,24,18*min(1,m*1.2),13,sg*q['sl'],q['px'],q['py'],q['lid']) for sg in(-1,1)]
    q['ohnehut'] or G.group([(blob([(-40,-6,0),(-38,-50),(-16,-62),(0,-52),(16,-62),(38,-50),(40,-6,0)]),'#3A3444'),(blob([(-76,-2,0),(-40,-14),(40,-14),(76,-2,0),(30,8),(-30,8)]),'#3A3444')],[(poly([(-60,-24),(60,-24),(60,-12),(-60,-12)]),'#8A2A3E'),(poly([(-90,20),(-90,-80),(-14,-80),(-20,20)]),'#241F2E')]);c.restore()
def regen(c,q,lw=4.4,t=0,L=1.,rand=None,r=(6.,4.)):
    """a small raincoat and the boots that go with it"""
    q=V(q,m=0.,hl=None,hr=None,fl=(-22.,0.,0.),fr=(24.,0.,0.),lid=0.,px=0.,py=0.,dy=0.,mund='zu',tilt=0.);G=Pik(c,lw,L,rand,r);m=q['m'];A=lambda a,b:a+(b-a)*m;B,BD='#F2C230','#B97A1E';dy=q['dy']
    for sg,k in((-1,'fl'),(1,'fr')): f=q[k];b,so=stiefel(f[0],f[1],f[2],1,.62);G.group([(b,'#D9402E')],[(so,'#7A1E2E')])
    for sg,k in((-1,'hl'),(1,'hr')): h=q[k] or (sg*A(40,64),A(-84,-90)+dy);s=(sg*34,-150+dy);G.group([(tube([s,((s[0]+h[0])/2+sg*12,(s[1]+h[1])/2+6),h],[13,13,15],cap=(1,0)),B)],[(tube([add(s,(-6,8)),add(h,(-6,6))],[8,8]),BD)],root=[(s[0]-sg*8,s[1]+6,16)]);m>.4 and krallen(G,h,atan2(h[1]-s[1],h[0]-s[0]),'#1E2A2A',.62,3,.4,34.)
    G.group([(poly([(-30,-168+dy),(-58,-50+dy),(-62,-34+dy),(62,-34+dy),(58,-50+dy),(30,-168+dy)]),B)],[(poly([(-90,-20+dy),(-90,-180+dy),(-10,-180+dy),(-20,-90+dy),(-8,-20+dy)]),BD),(poly([(-2,-180+dy),(3,-180+dy),(3,-20+dy),(-2,-20+dy)]),BD)]+[(ell(12,y+dy,4.5,4.5),'#3A3444') for y in(-130,-100,-70)])
    c.save();c.translate(0,-190+dy);c.rotate(math.degrees(q['tilt']));k=A(.78,1.);c.scale(k,k);G.group([(blob([(-56,26),(-58,-24),(-26,-66),(8,-76,0),(30,-60),(58,-22),(56,26),(0,42)]),B)],[(blob([(-100,60,0),(-100,-90,0),(-20,-74),(-36,-20),(-26,60,0)]),BD)]);G.group([(blob([(-38,14),(-38,-18),(0,-44),(38,-18),(38,14),(0,32)]),'#1A1530')],rand=False)
    if m>.3: [(G.fill(ell(sg*17,-4,14*min(1.,m*1.1),16*(1-q['lid'])+1),AU,1.,True),q['lid']<.9 and G.fill(ell(sg*17+q['px']*6,-4+q['py']*7,5,7),TI,1.,True)) for sg in(-1,1)];q['mund']!='zu' and G.group([(ell(0,20,9,8),'#D9506A')],zaehne(-8,13,8,13,2,7,sg=1),lw=2.4,rand=False)
    c.restore()
def wagen5(c,q,lw=4.6,t=0,L=1.,rand=None,r=(6.,4.)):
    """a pram. nobody has put a baby in there for a long time. maul: how far the hood opens"""
    q=V(q,m=0.,maul=0.,rad=0.,lid=0.,px=0.,py=0.,dy=0.,zunge=0.,kipp=0.);G=Pik(c,lw,L,rand,r);m=q['m'];B,BD='#3F54B0','#25306E';c.save();c.translate(0,q['dy']);c.rotate(math.degrees(q['kipp']))
    for x in(-84,84):
        k=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style);p=ell(x,-46,42,42)
        for w,cl in((17,G.ink),(9,G.f('#C9CFE0'))): k.setStrokeWidth(w);k.setColor(col(cl));c.drawPath(p,k)
        [G.line([(x,-46),polar((x,-46),q['rad']+j*pi/3,40)],3.,'#C9CFE0',(1,1),sm=False) for j in range(6)];G.group([(ell(x,-46,9,9),'#C9CFE0')],lw=3.)
    G.line([(-96,-60),(-40,-120),(60,-120),(100,-56)],9.,G.ink,(1,1));G.line([(-96,-60),(-40,-120),(60,-120),(100,-56)],4.5,'#C9CFE0',(1,1));G.line([(-120,-210),(-168,-268),(-196,-272)],15.,G.ink,(1,1),sm=False);G.line([(-120,-210),(-168,-268),(-196,-272)],8.,'#C9CFE0',(1,1),sm=False)
    a=q['maul'];h=(34,-206);hood=lambda P:[rot(p[:2],-1.05*a,(-20,-200))+tuple(p[2:]) for p in P]
    if m>.3 or a>0: G.group([(poly([(-20,-204),(150,-206),hood([(150,-214)])[0],hood([(60,-330)])[0]]),'#3A1030')],rand=False)
    if q['zunge']>0: z=q['zunge'];G.group([(blob([(40,-206,0),(118,-206,0),(150+90*z,-190+30*z+8*sin(t*.4)),(170+130*z,-120+50*z+12*sin(t*.4+1)),(130+110*z,-104+50*z+12*sin(t*.4+1)),(100+60*z,-150+20*z)]),'#E8506A')],[(tube([(80,-200),(130+80*z,-170+30*z),(150+116*z,-114+50*z)],[3,3,3]),'#A82A4E')],rand=False)
    G.group([(poly(hood([(-20,-196),(-30,-260),(4,-318),(66,-340),(126,-318),(156,-262),(150,-196)])),B)],[(poly(hood([(-90,-180),(-90,-360),(24,-360),(6,-260),(20,-180)])),BD)]+[(poly(hood([(x,-190),(x+x1,-350),(x+x1+6,-350),(x+6,-190)])),BD) for x,x1 in((40,14),(90,-2))])
    if m>.2: H_=hood([(-14,-198),(152,-198)]);[(G.fill(z,cl,1.,L<.5),c.drawPath(z,skia.Paint(AntiAlias=True,Color=col(G.ink),Style=skia.Paint.kStroke_Style,StrokeWidth=2.4))) for z,cl in zaehne(H_[0][0],H_[0][1],H_[1][0],H_[1][1],8,30*m)+zaehne(150,-208,-14,-206,8,26*m)]
    G.group([(blob([(-132,-206,0),(158,-206,0),(146,-140),(96,-104),(-70,-104),(-122,-140)]),B)],[(blob([(-200,-230,0),(-60,-230,0),(-64,-150),(-20,-90,0),(-200,-90,0)]),BD),(poly([(-200,-212),(200,-212),(200,-194),(-200,-194)]),'#F6EBD8')])
    if m>.3: [aug(G,*hood([(40+x,-284)])[0],19,14,sl,q['px'],q['py'],q['lid']) for x,sl in((0,-.7),(62,.7))]
    c.restore()
def pflanze(c,q,lw=4.4,t=0,L=1.,rand=None,r=(6.,4.)):
    """a rubber plant. kopf: where the top is"""
    q=V(q,m=0.,kopf=(0.,-330.),maul=0.,lid=0.,px=0.,py=0.,fl=(-26.,0.,0.),fr=(28.,0.,0.),dy=0.,hand=None);G=Pik(c,lw,L,rand,r);m=q['m'];A=lambda a,b:a+(b-a)*m;B,BD='#3FA060','#1F6A50';kx,ky=q['kopf'];dy=q['dy'];ky+=dy;s0=(0,-120+dy);m1=(A(4,-50 if kx>0 else 50),-190+dy);S=[s0,m1,((m1[0]+kx)/2+A(0,24),(m1[1]+ky)/2),(kx,ky)]
    if m>.3: [G.group([(tube([(sg*22,-20+dy),(sg*34+(f[0]-sg*26)*.5,-18+dy*.5),(f[0],f[1]-6)],[11,8,6]),'#8A6A4A')]) for sg,f in((-1,q['fl']),(1,q['fr']))]
    def blatt(o,a,l,w,k=0): tip=polar(o,a,l);n=a+pi/2;mid=polar(o,a+.10*sin(t*.12+k)*m,l*.5);G.group([(blob([tuple(o)+(0,),polar(mid,n,w),tuple(tip)+(0,),polar(mid,n,-w)]),B)],[(poly([o,polar(mid,n,w*1.6),tip,polar(mid,n,1)]),BD)]);G.line([o,lin2(o,tip,.85)],2.6,'#A9E08A',(1,.3),sm=False)
    Q=spline(S,8.);at=lambda u:tuple(Q[int(u*(len(Q)-1))])
    for i,(u,a,l,w) in enumerate(((.30,pi-.35,118,28),(.36,.30,122,28),(.52,pi-.75,112,27),(.60,-.55,116,27))): blatt(at(u),a+.08*sin(t*.1+i),l,w,i)
    G.group([(tube(S,[9,8,7,6]),'#5E8A4A')],lw=lw*.9)
    if m<.5: [blatt((kx,ky),a,l,w,j) for j,(a,l,w) in enumerate(((-pi/2-.8,104,25),(-pi/2+.75,108,25),(-pi/2,122,24)))]
    else:
        o=q['maul'];[blatt(polar((kx,ky),a,20),a+.1*sin(t*.2+j),92,24,j) for j,a in enumerate(np.arange(-pi*1.12,.40,.52))];R_=lerp(34,58,o);G.group([(ell(kx,ky,R_+10,R_*.8+12),'#5EC070')],[(ell(kx-24,ky+16,R_,R_),BD)]);G.group([(ell(kx+4,ky+10,R_*.86,R_*(.30+.52*o)),'#7A1430')],rand=False);[(G.fill(z,cl,1.,L<.5)) for a in np.arange(0,2*pi,pi/5) for z,cl in [(poly([(kx+4+cos(a-.24)*R_*.86,ky+10+sin(a-.24)*R_*(.30+.52*o)),(kx+4+cos(a+.24)*R_*.86,ky+10+sin(a+.24)*R_*(.30+.52*o)),(kx+4+cos(a)*R_*.46,ky+10+sin(a)*R_*(.30+.52*o)*.5)]),'#F1EAD8')]];[aug(G,kx+sg*22,ky-R_*.62-8,14,11,sg*.6,q['px'],q['py'],q['lid']) for sg in(-1,1)]
    G.group([(poly([(-62,-112+dy),(62,-112+dy),(46,-10+dy),(-46,-10+dy)]),'#D9703E')],[(poly([(-90,-130+dy),(-20,-130+dy),(-16,0+dy),(-90,0+dy)]),'#98402E')]);G.group([(poly([(-70,-132+dy),(70,-132+dy),(66,-106+dy),(-66,-106+dy)]),'#E88A50')],[(poly([(-90,-140+dy),(-22,-140+dy),(-22,-100+dy),(-90,-100+dy)]),'#A84E36')])
def schirm5(c,q,lw=4.4,t=0,L=1.,rand=None,r=(6.,4.)):
    """an umbrella stand. in the dark it stands on its umbrellas. geh: how far it has walked"""
    q=V(q,m=0.,geh=0.,hoch=150.,lid=0.,px=0.,py=0.,dy=0.);G=Pik(c,lw,L,rand,r);m=q['m'];C=('#B8324A','#3E6FC0','#2B2636','#D9A13B','#5E3A8A','#2F8F7A')
    def schirm(a,b,cl,griff_=True):
        d=atan2(b[1]-a[1],b[0]-a[0]);l=hypot(b[0]-a[0],b[1]-a[1]);G.line([a,b],9.,G.ink,(1,1),sm=False);p0,p1=polar(a,d,l*.22),polar(a,d,l*.92);n=(cos(d+pi/2),sin(d+pi/2));G.group([(poly([add(p0,(n[0]*5,n[1]*5)),add(polar(a,d,l*.34),(n[0]*15,n[1]*15)),p1,add(polar(a,d,l*.34),(-n[0]*15,-n[1]*15)),add(p0,(-n[0]*5,-n[1]*5))]),cl)],[(poly([p0,add(polar(a,d,l*.34),(n[0]*20,n[1]*20)),p1]),mixc(cl,'#1A1530',.5))]);griff_ and G.group([(tube([a,polar(a,d+pi,14),add(polar(a,d+pi,22),(n[0]*14,n[1]*14)),add(polar(a,d+pi,8),(n[0]*24,n[1]*24))],[5,5,5,5]),'#8A5638')],lw=lw*.8)
    if m<.5:
        for i,(x,a) in enumerate(((-26,-.16),(4,.04),(28,.20))): schirm((x*1.0+a*150,-262+i*9),(x*.6,-30),C[i])
        G.group([(poly([(-50,-128),(50,-128),(42,0),(-42,0)]),'#C9963A')],[(poly([(-90,-140),(-12,-140),(-8,10),(-90,10)]),'#8A5A2A'),(poly([(-90,-100),(90,-100),(90,-90),(-90,-90)]),'#8A5A2A')])
        return
    y=-q['hoch']+q['dy']+6*sin(q['geh']*4*pi)
    for i in(0,2,4,1,3,5):
        sg=-1 if i%2 else 1;j=i//2;ph=q['geh']+(.5 if (i+j)%2 else 0.);p=ph%1.;u=(.5-p*2) if p<.5 else ((p-.5)*2-.5);lf=0 if p<.5 else sin(pi*(p-.5)*2);f=(sg*(90+58*j)+u*70,-46*lf);kn=(sg*(74+44*j)+u*24,y-70-16*j-20*lf);G.line([(sg*30,y),kn],13.,G.ink,(1,1),sm=False);G.line([(sg*30,y),kn],6.,'#8A5638',(1,1),sm=False);schirm(kn,f,C[i],True)
    G.group([(poly([(-46,y-64),(46,y-64),(54,y+52),(-54,y+52)]),'#C9963A')],[(poly([(-90,y-80),(-10,y-80),(-6,y+70),(-90,y+70)]),'#8A5A2A'),(poly([(-90,y+22),(90,y+22),(90,y+32),(-90,y+32)]),'#8A5A2A')]);G.group([(ell(4,y-10,33,31),'#1A1530')],rand=False);aug(G,4,y-10,29,25,.0,q['px'],q['py'],q['lid'],pr=1.)
def sessel5(c,q,lw=5.,t=0,L=1.,rand=None,r=(6.,4.)):
    """an armchair with wings. steh: 0 it's furniture .. 1 it has got up"""
    q=V(q,m=0.,steh=0.,hl=None,hr=None,maul=0.,lid=0.,px=0.,py=0.,brille=1,kl=None,kr=None,tuch=0.,dy=0.,al=None,ar=None,gang=None);G=Pik(c,lw,L,rand,r);m,st=q['m'],q['steh'];A=lambda a,b:a+(b-a)*m;B,BD='#8A4A96','#522A66';Y=lambda y:y-150*st+q['dy']
    for sg in(-1,1):
        fx,fy=(0.,0.) if q['gang'] is None else (46*cos(q['gang']+(pi if sg>0 else 0)),-max(0.,30*sin(q['gang']+(pi if sg>0 else 0))))
        if st>.05: G.c.save();G.group([(tube([(sg*84,Y(-44)),(sg*92+fx*.6,-70*st-10+fy*.6),(sg*90+fx,-22+fy)],[34,30,26]),B)],[(poly([(sg*84-60,Y(-60)),(sg*84-8,Y(-60)),(sg*90-6+fx,fy),(sg*90-60+fx,fy)]),BD)]);G.c.translate(fx,fy);G.group([(blob([(sg*90-44,-2,0),(sg*90-46,-32),(sg*90,-44),(sg*90+44,-32),(sg*90+60,-10),(sg*90+58,-2,0)]),'#4FA0A8')],[(poly([(sg*90-70,-14),(sg*90+80,-14),(sg*90+80,4),(sg*90-70,4)]),'#2A6070'),(ell(sg*90+16,-34,11,10),'#F1EAD8')]);G.c.restore()
        else: G.group([(poly([(sg*120-12,-40),(sg*120+12,-40),(sg*120+7,0),(sg*120-7,0)]),'#5E3632')])
    G.group([(blob([(-150,Y(-160),0),(-172,Y(-330)),(-150,Y(-452)),(-70,Y(-488)),(0,Y(-478)),(70,Y(-488)),(150,Y(-452)),(172,Y(-330)),(150,Y(-160),0)]),B)],[(poly([(-240,Y(-100)),(-240,Y(-520)),(-70,Y(-520)),(-96,Y(-380)),(-50,Y(-240)),(-70,Y(-100))]),BD)]+([(ell(x,Y(y),7,7),BD) for x,y in((-56,-400),(56,-400),(0,-350),(-56,-300),(56,-300))] if m<.5 else []))
    if m>.3:
        [aug(G,sg*50,Y(-392),30,25,sg*-.25,q['px'],q['py'],q['lid']) for sg in(-1,1)]
        if q['brille']: k=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style);[(k.setStrokeWidth(w),k.setColor(col(cl)),c.drawPath(ell(sg*50,Y(-390),41,38),k),c.drawLine(-10,Y(-392),10,Y(-392),k)) for w,cl in((12,G.ink),(6,G.f('#F2C23A') if L>.5 else '#C9A24A')) for sg in(-1,1)]
    o=q['maul'];G.group([(blob([(-128,Y(-210),0),(0,Y(-222-24*o)),(128,Y(-210),0),(134,Y(-130)),(0,Y(-118)),(-134,Y(-130))]),mixc(B,'#C07AC0',.35))],[(poly([(-200,Y(-240)),(-40,Y(-240)),(-50,Y(-100)),(-200,Y(-100))]),B)])
    if m>.4: G.group([(blob([(-104,Y(-214),0),(0,Y(-226-30*o)),(104,Y(-214),0),(80,Y(-206+44*o)),(0,Y(-200+66*o)),(-80,Y(-206+44*o))]),'#7A1430')],[(ell(0,Y(-190+66*o),60,30),'#E8506A')],lw=lw*.8,rand=False);[(G.fill(z,cl,1.,L<.5)) for z,cl in zaehne(-92,Y(-215),92,Y(-215),4,20*(.4+o))]
    G.group([(poly([(-150,Y(-140)),(150,Y(-140)),(146,Y(-36)),(-146,Y(-36))]),B)],[(poly([(-240,Y(-150)),(-40,Y(-150)),(-46,Y(-20)),(-240,Y(-20))]),BD)])
    if q['tuch']>0: u=q['tuch'];G.group([(poly([(-50,Y(-214)),(50,Y(-214)),(66,Y(-214+110*u)),(0,Y(-214+150*u)),(-66,Y(-214+110*u))]),'#F6EBD8')],[(poly([(-90,Y(-230)),(-10,Y(-230)),(-16,Y(-40)),(-90,Y(-40))]),'#C9B8C8')]+[(poly([(-90,Y(-214+k*36)),(90,Y(-214+k*36)),(90,Y(-206+k*36)),(-90,Y(-206+k*36))]),'#D9402E') for k in(1,2,3)])
    for sg,k in((-1,'hl'),(1,'hr')):
        h=q[k];s=(sg*150,Y(-214))
        if h is None: G.group([(blob([(sg*112,Y(-36),0),(sg*108,Y(-222)),(sg*146,Y(-250)),(sg*186,Y(-222)),(sg*184,Y(-36),0)]),B)],[(poly([(sg*112-60,Y(-260)),(sg*146-(16 if sg>0 else -4),Y(-260)),(sg*146-(10 if sg>0 else 0),Y(-20)),(sg*112-90,Y(-20))]),BD)]);m>.3 and [G.group([(blob([(sg*(128+i*18)-9,Y(-212)),(sg*(128+i*18),Y(-196)),(sg*(128+i*18)+9,Y(-212)),(sg*(128+i*18),Y(-226))]),mixc(B,'#C07AC0',.35))],lw=lw*.8) for i in range(3)]
        else: e,w,_=ik(s,h,130,122,-sg if h[1]>Y(-300) else sg,1.2);a=atan2(w[1]-e[1],w[0]-e[0]) if q['al' if sg<0 else 'ar'] is None else q['al' if sg<0 else 'ar'];G.group([(z,mixc(B,'#C07AC0',.35)) for z in handp(w,a,q['kl' if sg<0 else 'kr'] or 'ruhe',1.7,sg)]);G.group([(tube([s,e,w],[38,34,27],cap=(1,0)),B)],[(tube([add(s,(-14,18)),add(e,(-12,18)),add(w,(-8,14))],[20,18,14]),BD)],root=[(s[0]-sg*16,s[1]+14,44)])
WE=dict(maed=maed,mantel=mantel,regen=regen,wagen=wagen5,pflanze=pflanze,schirm=schirm5,sessel=sessel5)
if __name__=='__main__':
    import time;S_=skia.Surface(3200,2060);c=S_.getCanvas();c.clear(col('#D9B06A'));G=Pic(c);G.fill(R4(0,1030,3200,1030),NA);T=time.time()
    X=dict(maed=170,mantel=560,regen=860,wagen=1150,pflanze=1540,schirm=1900,sessel=2350)
    for k,x in X.items():
        c.save();c.translate(x,900);c.scale(1.35,1.35);WE[k](c,dict(box=(60,-216,0.),hr=(110.,-206.),hl=(20.,-206.),kl='flach',kr='flach') if k=='maed' else dict(),t=3);c.restore()
        c.save();c.translate(x,1960);c.scale(1.35,1.35);WE[k](c,dict(box=(60,-216,0.),hr=(110.,-206.),hl=(20.,-206.),kl='flach',kr='flach',lid=(-.5,-.5),pr=.6,mouth='zaehne',ang=-.4,brow=8) if k=='maed' else dict(m=1.,auf=.8,maul=.8,zunge=1.,hl=(-180.,-420.) if k=='mantel' else None,hr=(200.,-330.) if k=='mantel' else None,steh=1.,geh=.2),t=3,L=0.,rand=WARM if k=='maed' else KALT,**({'r':(-6.,5.)} if k=='maed' else {}));c.restore()
    for i,q in enumerate((dict(mouth='smile',yaw=-.6),dict(mouth='schrei',lid=(-1,-1),pr=.5,ang=-.6,brow=10,yaw=0.,haar=1.),dict(mouth='voll',lid=(.5,.5),yaw=.9))): c.save();c.translate(2760+(i%2)*260,560+(i//2)*420);c.scale(1.9,1.9);c.translate(0,404);kopf_m(Pik(c,4.4),{**M0,**q,'head':(0.,-404.)},4.4);c.restore()
    print(round(time.time()-T,2));a=S_.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];cv2.imwrite('/tmp/stairs.jpg',cv2.resize(a,None,fx=.6,fy=.6,interpolation=3),[1,90])
