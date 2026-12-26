"""hr_cast.py: Small Hours. Three who aren't afraid of anything, and the only real ghost in town, who is.
(0,0) is the ground between the feet. python3 hr_cast.py -> /tmp/hr_cast.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/hours']
from toon import *
IH='#1E1433'
def G_(c,lw=5.): return Pic(c,lw,(.8,1.2),IH)
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def eg(c,p,w=4.,cl=IH,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
def ln(c,P,w,cl=IH,a=1.): c.drawPath(poly(P,False),skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def crv(c,P,w,cl=IH,a=1.): c.drawPath(blob(P,False),skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
def inside(c,p,f): c.save();c.clipPath(p,True);f();c.restore()
def ME(w=14.,o=0.,c=0.,x=0.,tee=0.): return dict(w=float(w),o=float(o),c=float(c),x=float(x),tee=float(tee))
def eyes(l=.0,px=0.,py=0.,pr=1.,a=0.,e=1.,r=None): return dict(lid=(float(l),float(l if r is None else r)),px=float(px),py=float(py),pr=float(pr),ang=float(a),eye=float(e))
D0=dict(at=(0.,0.),face=1,p=(0.,0.),c=(0.,0.),h=(0.,0.),tilt=0.,yaw=.35,nod=0.,sq=1.,lid=(0.,0.),px=.2,py=0.,pr=1.,eye=1.,brow=0.,ang=0.,m=ME(),cheek=.5,hl=None,hr=None,kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,lb=False,rb=False,fl=None,fr=None,wind=0.,sway=0.,arms=None,big=0.,happy=0.,fat=0.)
# skin, shade; hips, chest, head heights; half widths; arm bones, leg bones; hand size
S_=dict(
 mila=dict(sk='#C98A66',sd='#9A5A50',hip=-196.,ch=-300.,hd=-410.,hw=24.,sw=44.,a=(76.,70.),l=(92.,88.),hs=.92,ar=(19.,16.,14.),sl='#34487F',sld='#222F5C',cu='#F3E6CC'),
 otto=dict(sk='#7E4E3E',sd='#56303A',hip=-104.,ch=-190.,hd=-318.,hw=40.,sw=74.,a=(62.,56.),l=(48.,44.),hs=1.05,ar=(31.,27.,24.),sl='#EE8A3C',sld='#B95A33',cu='#7E4E3E'),
 pim=dict(sk='#F2C9A2',sd='#CF947F',hip=-66.,ch=-104.,hd=-166.,hw=16.,sw=28.,a=(32.,30.),l=(28.,26.),hs=.66,ar=(14.,13.,12.),sl='#A98BD0',sld='#765C9E',cu='#A98BD0'))
def rst(w): s=S_[w];return dict(hl=(-s['sw']-10,s['ch']+sum(s['a'])*.86),hr=(s['sw']+10,s['ch']+sum(s['a'])*.86),fl=(-s['hw']*.75,0.,0.),fr=(s['hw']*.75,0.,0.))
def ey_(c,X,Y,d,r1,r2,q,lw,sk,skd,bw=True,hair='#1E1433',bh=30.,bt=7.):
    """two eyes: big, white, close together"""
    for i,sg in enumerate((-1,1)):
        x=X+sg*d*(1-.10*abs(q['yaw']));a=r1*q['eye']*(1-.14*max(0,sg*q['yaw']));b=r2*q['eye'];E=ell(x,Y,a,b);L=q['lid'][i];g=q['ang']*sg
        if L>=.96: crv(c,[(x-a*.9,Y+(4 if q['happy'] else 0)),(x,Y+(-7 if q['happy'] else 6)),(x+a*.9,Y+(4 if q['happy'] else 0))],lw)
        else:
            F(c,E,'#FFFDF2')
            def in_():
                r=6.6*q['pr'];u,v=x+q['px']*(a-r*.8),Y+q['py']*(b-r*.8);F(c,ell(u,v,r,r*1.12),IH);F(c,ell(u+r*.3,v-r*.4,r*.30,r*.30),'#FFFFFF')
                if L>.02: yy=Y-b+L*2*b;F(c,poly([(x-40,Y-60),(x+40,Y-60),(x+40,yy-g*14),(x-40,yy+g*14)]),skd);ln(c,[(x-40,yy+g*14),(x+40,yy-g*14)],lw*.8)
            inside(c,E,in_);eg(c,E,lw*.78)
        if bw: b_=q['brow'][i] if isinstance(q['brow'],(tuple,list)) else q['brow'];yb=Y-bh-b_*7;crv(c,[(x-14,yb+g*9+3),(x,yb-2),(x+14,yb-g*9+3)],bt,hair)
def mo_(c,G,mx,my,m,lw):
    w,o,cv=m['w'],m['o'],m['c'];mx+=m['x']*8
    if o<.06: crv(c,[(mx-w,my-cv*6),(mx,my+cv*4),(mx+w,my-cv*6)],lw*.85)
    else: h=26*o;p=blob([(mx-w,my-cv*6),(mx,my-3),(mx+w,my-cv*6),(mx+w*.74,my+h*.7),(mx,my+h),(mx-w*.74,my+h*.7)]);G.group([(p,'#5A1A3A')],[(ell(mx,my+h+3,w*.7,h*.42),'#E0687A')]+([(rrect(mx-60,my-24,120,24+5*m['tee'],0),'#FFFDF2')] if m['tee'] else []),lw=lw*.66)
def torch(c,x,y,a,lw=4.): c.save();c.translate(x,y);c.rotate(math.degrees(a));G=G_(c,lw);G.group([(rrect(-20,-8,52,16,5),'#C9423F'),(blob([(30,-9,0),(50,-17,0),(58,-17,0),(58,17,0),(50,17,0),(30,9,0)]),'#D9DEE8')],[(rrect(-20,1,90,20,0),'#7C2740',.6)]);G.group([(ell(58,0,5,16),'#FFF3B8')],lw=lw*.7);c.restore()
def lens(c,x,y,a,lw=4.,r=30.,s=1.):
    """(x,y): the hand. a: where the glass is"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,lw);G.group([(tube([(-14,0),(34,0)],[6,5]),'#A9593B')]);R=ell(34+r,0,r,r);F(c,R,'#CDEFF2',.35);eg(c,R,lw*2.6);eg(c,R,lw*1.2,'#E6B94C');c.restore();return polar((x,y),a,(34+r)*s)
def doll(c,who,q,lw=5.,t=0,held=None,hand=None):
    s=S_[who];r=rst(who);q={**D0,**q}
    for k in r:
        if q[k] is None: q[k]=r[k]
    G=G_(c,lw);c.save();c.translate(*q['at']);c.scale(q['face'],1.);P=(q['p'][0],s['hip']+q['p'][1]);C0=(q['c'][0],s['ch']+q['c'][1]);H0=(q['h'][0],s['hd']+q['h'][1]);ax=atan2(C0[1]-P[1],C0[0]-P[0])+pi/2;C=lambda x,y:add(C0,rot((x,y),ax));V=lambda x,y:add(P,rot((x,y),ax*.4));hw,sw=s['hw'],s['sw'];out={}
    def leg(sg):
        f=q['fl'] if sg<0 else q['fr'];A=V(sg*hw*.6,6);an=add((f[0],f[1]),rot((-3,-14),f[2]));k,e,_=ik(A,an,*s['l'],-sg if q.get('kn') is None else q['kn'],1.5)
        if who=='mila': G.group([(tube([A,k,e],[13,11.5,10]),'#4A3A66'),(tube([lerp_(k,e,.42),e],[15,14],False),'#7A3B3B'),(move(blob([(-16,-16,0),(-18,0,0),(32,0,0),(36,-9),(22,-18)]),f[0],f[1],f[2]),'#7A3B3B')],[(tube([add(A,(6,0)),add(k,(6,0)),add(e,(7,0))],[7,7,7]),'#2F2349',.7)])
        elif who=='otto': G.group([(tube([A,k,e],[23,21,20]),'#5E8A5A')],[(tube([add(A,(12,0)),add(k,(12,0)),add(e,(12,0))],[12,12,12]),'#3D6350')]);G.group([(move(blob([(-24,-26,0),(-28,-6),(-24,0,0),(34,0,0),(40,-12),(26,-26),(10,-30,0)]),f[0],f[1],f[2]),'#8A5A9E')],[(move(rrect(-30,-7,80,10,0),f[0],f[1],f[2]),'#F3E6CC')])
        else: G.group([(tube([A,k,e],[11,10,9.5]),'#A98BD0'),(tube([lerp_(k,e,.35),e],[12.5,12.5],False),'#4F9A6A'),(move(blob([(-13,-12,0),(-15,0,0),(20,0,0),(23,-7),(12,-13)]),f[0],f[1],f[2]),'#4F9A6A')],[(move(rrect(-20,-4,60,8,0),f[0],f[1],f[2]),'#2F6A55')])
    if who=='otto': pack(c,G,C(-10 if q['yaw']>=0 else 10,-10),ax+q['sway']*.06,lw)
    if q['arms']!='only': leg(-1);leg(1)
    SH={-1:C(-sw*.82,-22 if who!='pim' else -10),1:C(sw*.82,-22 if who!='pim' else -10)}
    def arm(sg):
        h,k_,a,b=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);e,w,_=ik(SH[sg],h,*s['a'],b,1.35);an=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[sg]=(w,an);rr=s['ar'];d=atan2(w[1]-e[1],w[0]-e[0]);kk=lerp_(e,w,.92)
        G.group([(p,s['sk']) for p in handp(w,an,k_,s['hs'],-1 if sg>0 else 1)],lw=lw*.9);T=tube([SH[sg],e,kk],rr);G.group([(T,s['sl'])],[(tube([add(SH[sg],rot((0,rr[0]*.7),0)),add(e,rot((0,rr[1]*.7),d)),add(kk,rot((0,rr[2]*.7),d))],[r_*.6 for r_ in rr]),s['sld'])]+([(tube([add(lerp_(SH[sg],e,u),rot((0,-40),atan2(e[1]-SH[sg][1],e[0]-SH[sg][0]))),add(lerp_(SH[sg],e,u),rot((0,40),atan2(e[1]-SH[sg][1],e[0]-SH[sg][0])))],[1.8,1.8]),s['sld']) for u in(.35,.72)]+[(tube([add(lerp_(e,kk,u),rot((0,-40),d)),add(lerp_(e,kk,u),rot((0,40),d))],[1.8,1.8]),s['sld']) for u in(.2,.62)] if who=='otto' else [])+([(moon_(*lerp_(SH[sg],e,.6),5.),'#F6E7B0'),(moon_(*lerp_(e,kk,.4),5.),'#F6E7B0')] if who=='pim' else []),root=[] if (q['lb'] if sg<0 else q['rb']) else [(SH[sg][0]-sg*4,SH[sg][1]-4,rr[0]+7)])
    if q['arms']=='only': arm(-1);arm(1);hand and hand(G,out);c.restore();return out
    if q['arms']!='no': (q['lb'] and arm(-1),q['rb'] and arm(1))
    sy=q['sway']*10
    # what they wear
    if who=='mila':
        b=blob([C(-34,-34),C(0,-42),C(34,-34),C(50,-8),V(52+sy*.3,-20),V(70+sy,66,)+(0,),V(36+sy,76),V(sy,72),V(-36+sy,76),V(-70+sy,66)+(0,),V(-52+sy*.3,-20),C(-50,-8)]);G.group([(b,'#34487F')],[(blob([C(16,-60)+(0,),C(24,20),V(26+sy,90)+(0,),V(160,90)+(0,),C(160,-60)+(0,)]),'#222F5C'),(tube([C(0,-30),V(sy*.6,20),V(sy,80)],[2.2,2.2,2.2]),'#1B2448')]);[(ln(c,[lerp_(C(-14,-6),V(-14+sy*.7,48),u),lerp_(C(14,-6),V(14+sy*.7,48),u)],3.2),G.group([(move(rrect(-8,-3.4,16,7,3),*lerp_(C(10,-6),V(10+sy*.7,48),u),.2),'#F3E6CC')],lw=lw*.5)) for u in(.05,.42,.8)];[G.group([(move(rrect(-15,-3,30,6,2),*V(x_+sy*.6,22),0),'#222F5C')],lw=2.) for x_ in(-38,40)]
    elif who=='otto':
        ft=1.;b=blob([C(-50,-52),C(0,-60),C(50,-52),C(86,-14),V(88,-40),V(70,22),V(0,30),V(-70,22),V(-88,-40),C(-86,-14)]);G.group([(b,'#EE8A3C')],[(blob([C(34,-90)+(0,),C(50,0),V(44,60)+(0,),V(190,60)+(0,),C(190,-90)+(0,)]),'#B95A33'),(tube([C(-120,-10),C(0,-2),C(120,-10)],[2.4,2.4,2.4]),'#B95A33'),(tube([C(-120,34),C(0,44),C(120,34)],[2.4,2.4,2.4]),'#B95A33'),(tube([V(-120,-8),V(0,0),V(120,-8)],[2.4,2.4,2.4]),'#B95A33'),(blob([C(-60,-52),C(-30,-46),C(-46,0),C(-74,-10)]),'#FFB56A',.8)]);ln(c,[C(0,-54),V(0,28)],3.4);G.group([(rrect(C(0,-46)[0]-5,C(0,-46)[1],10,18,3),'#F3E6CC')],lw=2.6);[G.group([(tube([C(sg*40,-54),C(sg*58,-6),C(sg*62,40)],[7,7,7]),'#5B4A86')],lw=lw*.7) for sg in(-1,1)]
    else:
        b=blob([C(-20,-16),C(20,-16),C(29,6),V(30,8),V(24,24),V(0,28),V(-24,24),V(-30,8),C(-29,6)]);G.group([(b,'#A98BD0')],[(blob([C(8,-30)+(0,),V(10,40)+(0,),V(80,40)+(0,),C(80,-30)+(0,)]),'#765C9E')]+[(moon_(*C(x_,y_),6.),'#F6E7B0') for x_,y_ in((-12,4),(6,16),(-6,34),(18,-2),(20,34))])
    if who=='mila':
        w_=q['wind'];tl=tube([C(-14,-32),C(-26-20*w_,0),C(-20-60*w_,40-30*abs(w_))],[14,14,13]);G.group([(tl,'#E8B33E')],[(tube([C(-14-44*w_-20,26-24*abs(w_)),C(-14-44*w_+20,30-24*abs(w_))],[3,3]),'#B97C2A')]);
    # head
    def head():
        c.save();c.translate(*H0);c.rotate(math.degrees(q['tilt']));sq=q['sq'];c.scale(1/sq**.5,sq);yw,nd=q['yaw'],q['nod'];X,Y=yw*22,nd*13;sk,sd=s['sk'],s['sd'];ft=q['fat'];fat=lambda x_,y_,r_:[(ell(sg*x_*(1+.1*ft),y_,r_*(.5+.7*ft),r_*(.5+.6*ft)),sk) for sg in(-1,1)] if ft>.02 else []
        if who=='mila':
            G.group([(blob([(-60,-18),(-58,-58),(-26,-84),(22,-84),(56,-60),(62,-14),(70,34,0),(40,44),(0,40),(-40,44),(-70,34,0)]),'#8E3B46')],[(blob([(26,-100,0),(40,-20),(34,60,0),(110,60,0),(110,-100,0)]),'#5E2238')])
            hd=blob([(-40+X*.3,-14),(-36+X*.3,-52),(X*.3,-64),(36+X*.3,-52),(42+X*.3,-14),(38+X*.5,18),(14+X*.8,52),(X*.9,56),(-14+X*.8,52),(-38+X*.4,18)]);G.group([(hd,sk)]+fat(34,22,22),[(blob([(24+X*.6,-80,0),(30+X*.6,-10),(12+X*.8,60,0),(100,60,0),(100,-80,0)]),sd,.8)])
            ey_(c,X*1.3,-6+Y,17,16,19,q,lw*.9,sk,sd,True,'#5E2238',29,6.6);nx=X*1.9;G.group([(blob([(nx-7,10+Y),(nx,2+Y),(nx+13,15+Y),(nx+1,20+Y),(nx-8,18+Y)]),'#D89B76')],[(ell(nx+4,20+Y,10,4),sd)],lw=lw*.62);mo_(c,G,X*1.4,35+Y*.8,q['m'],lw)
            G.group([(blob([(-58,-10,0),(-56,-56),(-22,-84),(24,-84),(56,-58),(58,-12,0),(44,-38),(30,-46,0),(12,-34),(-8,-42,0),(-24,-32),(-40,-40,0)]),'#8E3B46')],[(tube([(-34,-62),(-4,-72),(26,-66)],[3,6,3]),'#C0606A'),(blob([(34,-100,0),(44,-40),(40,0,0),(110,0,0),(110,-100,0)]),'#5E2238')],lw=lw*.9)
        elif who=='otto':
            G.group([(ell(X*.2-62,0,12,15),sk),(ell(X*.2+62,0,12,15),sk)]);hd=blob([(-60,-8),(-50,-50),(0,-64),(50,-50),(60,-8),(58,28),(34,54),(0,60),(-34,54),(-58,28)]);G.group([(hd,sk)]+fat(52,30,28),[(blob([(36+X*.4,-90,0),(44+X*.4,0),(24,70,0),(110,70,0),(110,-90,0)]),sd)])
            hr=[(ell(-40+i*20+X*.2,-58-10*(1-((i-2)/2.)**2)+(-14 if j else 0)*(1-((i-2)/2.)**2),17,17),'#2A1B2E') for i in range(5) for j in range(2)];G.group(hr)
            ey_(c,X*1.2,-8+Y,20,17,20,q,lw*.9,sk,sd,True,'#2A1B2E',29,8.);nx=X*1.6;G.group([(ell(nx,14+Y,13,10),'#966250')],[(ell(nx+3,20+Y,12,6),sd)],lw=lw*.66);mo_(c,G,X*1.2,34+Y*.8,q['m'],lw)
            crv(c,[(-66,-6),(-60,-66),(0,-94),(60,-66),(66,-6)],11);crv(c,[(-66,-6),(-60,-66),(0,-94),(60,-66),(66,-6)],5,'#E6C04A');[G.group([(ell(sg*68-X*.1,4,17*(1-.3*max(0,sg*yw)),24),'#E6C04A')],[(ell(sg*68-X*.1+6,10,14,20),'#B98A2E')]) for sg in(-1,1)]
        else:
            [G.group([(ell(sg*38,-52,20,19),'#2C2342')],[(ell(sg*38-5,-58,7,6),'#5A4C7E')]) for sg in(-1,1)];hd=blob([(-42,-8),(-36,-40),(0,-50),(36,-40),(42,-8),(42,18),(22,36),(0,40),(-22,36),(-42,18)]);G.group([(ell(-43-X*.2,6,8,10),sk),(ell(43-X*.2,6,8,10),sk),(hd,sk)]+fat(36,18,18),[(blob([(24+X*.4,-70,0),(30+X*.4,0),(12,50,0),(80,50,0),(80,-70,0)]),sd,.7)])
            G.group([(blob([(-42,-12,0),(-40,-38),(-12,-54),(16,-54),(40,-36),(42,-12,0),(28,-28),(6,-32),(-20,-26)]),'#2C2342')],[(tube([(-22,-42),(6,-46)],[3,3]),'#5A4C7E')])
            ey_(c,X*1.3,-1+Y,15,13,15,q,lw*.85,sk,sd,True,'#2C2342',22,5.4);[F(c,ell(X*1.1+sg*25,15+Y,7,4.6),'#EE8A78',.7*q['cheek']) for sg in(-1,1)];G.group([(ell(X*1.7,9+Y,5.5,4.6),'#F6D6B4')],lw=lw*.55);mo_(c,G,X*1.3,20+Y*.8,q['m'],lw*.9)
            if q['big']>0:  # through the glass
                g=q['big'];ex=X*1.3+15;ey=-1+Y;R=ell(ex,ey,38*g,38*g);F(c,R,'#CDEFF2');inside(c,R,lambda:(F(c,ell(ex,ey,33*g,35*g),'#FFFDF2'),F(c,ell(ex+q['px']*13*g,ey+q['py']*13*g,15*g*q['pr'],17*g*q['pr']),IH),F(c,ell(ex+q['px']*13*g+5*g,ey+q['py']*13*g-7*g,5*g,5*g),'#FFFFFF'),F(c,poly([(ex-60,ey-44*g),(ex-24,ey-44*g),(ex-50,ey+44*g),(ex-80,ey+44*g)]),'#FFFFFF',.5)));eg(c,R,lw*2.4);eg(c,R,lw*1.1,'#E6B94C')
        c.restore()
    if held:
        for sg in(-1,1):
            h,a,b=(q['hl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['ar'],q['br']);e,w,_=ik(SH[sg],h,*s['a'],b,1.35);out.setdefault(sg,(w,a if a is not None else atan2(w[1]-e[1],w[0]-e[0])))
        held(G,out)
    if who=='mila': G.group([(blob([C(-34,-34),C(-26,-54),C(0,-58),C(26,-54),C(34,-34),C(22,-20),C(0,-16),C(-22,-20)]),'#E8B33E')],[(blob([C(10,-70)+(0,),C(16,-30),C(6,0)+(0,),C(60,0)+(0,),C(60,-70)+(0,)]),'#B97C2A'),(tube([C(-34,-38),C(0,-34),C(34,-40)],[2,2,2]),'#B97C2A')])
    head()
    if q['arms']!='no': (q['lb'] or arm(-1),q['rb'] or arm(1))
    if hand and len(out)==2: hand(G,out)
    c.restore();return out
def lerp_(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def moon_(x,y,r): a=ell(x,y,r,r);b=ell(x+r*.55,y-r*.35,r*.86,r*.86);return skia.Op(a,b,skia.PathOp.kDifference_PathOp)
def pack(c,G,p,a,lw):
    """everything one might need"""
    c.save();c.translate(*p);c.rotate(math.degrees(a));G.group([(tube([(-60,40),(-86,-96)],[5,5]),'#A9593B'),(ell(-90,-122,34,28),'#D9C9A8')],[]);[ln(c,[(-118+i*14,-140),(-108+i*12,-104)],2.2) for i in range(5)];G.group([(tube([(66,20),(84,-90)],[5,5]),'#8894A6'),(ell(88,-104,26,24),'#8894A6')],[(ell(92,-98,20,18),'#5C6680')]);G.group([(blob([(-84,50),(-94,-20),(-74,-84),(0,-100),(74,-84),(94,-20),(84,50),(0,66)]),'#7A66AE')],[(blob([(20,-120,0),(34,0),(20,80,0),(140,80,0),(140,-120,0)]),'#54447F'),(tube([(-100,-44),(0,-34),(100,-44)],[3,3,3]),'#54447F')]);c.restore()
# ------------------------------------------------------------------ the only real one
GH,GHD,GHL='#CDEFE6','#86BFC9','#F2FFFA'
H0=dict(at=(0.,0.),face=1,lean=0.,tilt=0.,yaw=.3,nod=0.,lid=(0.,0.),px=0.,py=0.,pr=1.,eye=1.,brow=.5,ang=-.35,m=ME(12,0,-.5),hl=(-150.,-170.),hr=(150.,-170.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,sq=1.,a=.94,scarf=1.,wind=0.,happy=0.,lb=False,rb=False,thin=0.,shake=0.)
def ghost(c,q,lw=5.,t=0,held=None,hand=None):
    """Hush. As big as a wardrobe. (0,0): the floor under him; he never quite touches it. Hands (local) hang at -170"""
    q={**H0,**q};c.save();c.translate(*q['at']);c.scale(q['face'],1.)
    B=skia.Rect.MakeLTRB(-420,-760,420,120);q['a']<.995 and c.saveLayer(B,skia.Paint(Alphaf=float(max(0.,min(1.,q['a'])))))
    G=G_(c,lw);bob=8*sin(t*.11);sh=q['shake']*4*sin(t*2.7);c.translate(sh,-26+bob);le=q['lean'];sq=q['sq'];U=lambda x,y:((x/sq**.5)*(1-.25*q['thin'])+le*(-y)*.5,y*sq);Bl=lambda L:blob([U(*p[:2])+tuple(p[2:]) for p in L]);w=q['wind'];out={}
    S={-1:U(-104,-300),1:U(104,-300)}
    def arm(sg):
        h,k_,a,b=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);h=(h[0],h[1]+26-bob);e,w_,_=ik(S[sg],h,96,92,b,1.4);an=a if a is not None else atan2(w_[1]-e[1],w_[0]-e[0]);out[sg]=(w_,an);G.group([(p,GH) for p in handp(w_,an,k_,1.25,-1 if sg>0 else 1)]+[(tube([S[sg],e,w_],[44,34,22]),GH)],[(tube([add(S[sg],(8,20)),add(e,(6,16)),add(w_,(4,12))],[24,18,11]),GHD,.8)],root=[] if (q['lb'] if sg<0 else q['rb']) else [(S[sg][0]-sg*10,S[sg][1]-6,54)])
    q['lb'] and arm(-1);q['rb'] and arm(1)
    f=lambda i:10*sin(t*.16+i*1.4);wx=-60*w
    b=Bl([(-96,-430),(-60,-500),(0,-522),(60,-500),(96,-430),(124,-300),(138,-170),(128+wx*.4,-70),(96+wx*.7,-14+f(0)),(64+wx*.8,-44+f(1)*.4),(30+wx*.9,8+f(2)),(-4+wx,-34+f(3)*.4),(-40+wx,14+f(4)),(-72+wx*.9,-38+f(5)*.4),(-104+wx*.8,-8+f(6)),(-132+wx*.4,-80),(-138,-170),(-124,-300)]);G.group([(b,GH)],[(Bl([(44,-600,0),(78,-420),(96,-240),(60+wx*.5,-90),(40+wx,40,0),(220,40,0),(220,-600,0)]),GHD,.85),(Bl([(-84,-420),(-52,-482),(-34,-476),(-62,-410),(-96,-280),(-112,-270)]),GHL),(ell(*U(0,-40),180,60),GHL,.35)])
    # face: small, and high up
    c.save();hx,hy=U(0,-420);c.translate(hx+q['yaw']*34,hy+q['nod']*22);c.rotate(math.degrees(q['tilt']));
    for i,sg in enumerate((-1,1)):
        x=sg*24*(1-.1*abs(q['yaw']));L=q['lid'][i];r=8.5*q['pr']*q['eye']
        if q['happy']>.5: crv(c,[(x-10,4),(x,-7),(x+10,4)],lw)
        elif L>.9: crv(c,[(x-10,0),(x,5),(x+10,0)],lw)
        else:
            if q['eye']>1.15: F(c,ell(x,0,20*q['eye']/1.3,24*q['eye']/1.3),'#FFFFFF');eg(c,ell(x,0,20*q['eye']/1.3,24*q['eye']/1.3),lw*.7);r=6*q['pr']
            F(c,ell(x+q['px']*7,q['py']*6,r,r*1.35*(1-L*.8)),IH);F(c,ell(x+q['px']*7+r*.3,q['py']*6-r*.5*(1-L),r*.3,r*.3*(1-L*.6)),'#FFFFFF')
        g=q['ang']*sg;yb=-26-q['brow']*8-(12 if q['eye']>1.15 else 0);crv(c,[(x-13,yb+g*10),(x,yb-3),(x+13,yb-g*10)],lw*1.15)
    [F(c,ell(sg*46,18,11,6),'#F2A9B4',.55) for sg in(-1,1)];mo_(c,G,0,24,q['m'],lw);c.restore()
    if q['scarf']:
        cs,cd=('#D8505A','#FBEBCB'),'#8E2F4A';n1=[U(-92,-352),U(0,-328),U(92,-352)];p=tube(n1,[25,27,25]);tl=tube([U(-62,-342),U(-78-34*w,-286),U(-66-110*w,-226+50*abs(w))],[22,21,20]);
        for P_,L_ in((tl,[U(-62,-342),U(-78-34*w,-286),U(-66-110*w,-226+50*abs(w))]),(p,n1)):
            Q=spline(L_,6.);st=[]
            for j in range(0,len(Q)-3,6): d=Q[min(len(Q)-1,j+2)]-Q[j];an=atan2(d[1],d[0]);st.append((tube([add(tuple(Q[j]),rot((0,-40),an)),add(tuple(Q[j]),rot((0,40),an))],[8,8]),cs[1]))
            G.group([(P_,cs[0])],st+[(move(P_,0,16),cd,.35)])
    if held: held(G,out)
    q['lb'] or arm(-1);q['rb'] or arm(1);hand and hand(G,out);c.restore() if q['a']<.995 else None;c.restore();return out
def lantern(c,x,y,a=0.,s=1.,on=1.,lw=4.):
    """(x,y): the ring one holds it by"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,lw);eg(c,ell(0,8,12,12),lw*2.4);eg(c,ell(0,8,12,12),lw*.9,'#B98A3A');G.group([(blob([(-20,36,0),(0,18),(20,36,0)]),'#8C5E2E'),(rrect(-28,34,56,9,3),'#8C5E2E')]);g=rrect(-22,43,44,52,6);F(c,g,'#FFE9A0' if on>.4 else '#5B6A8A');on>.4 and (F(c,blob([(0,52),(9,72),(7,86),(0,91),(-7,86),(-9,72)]),'#FF9A3C'),F(c,blob([(0,64),(5,78),(0,89),(-5,78)]),'#FFF8D8'));eg(c,g,lw);ln(c,[(0,43),(0,95)],2.4,IH,.35);G.group([(rrect(-28,92,56,11,3),'#8C5E2E')]);c.restore()
# ------------------------------------------------------------------ the knight
AR,ARD,ARL='#A9B4C9','#66708F','#DDE5F2'
K0=dict(at=(0.,0.),face=1,p=(0.,0.),c=(0.,0.),h=(0.,0.),tilt=0.,vis=0.,hl=(-108.,-190.),hr=(108.,-190.),kl='faust',kr='faust',al=None,ar=None,bl=1,br=-1,fl=(-34.,0.,0.),fr=(34.,0.,0.),eyes=(),plume=0.,lb=False,rb=False,sq=1.,empty=False)
def helm(c,x,y,a=0.,vis=0.,eyes=(),t=0,s=1.,lw=5.,plume=0.,open_dark=True):
    """(x,y): its middle. eyes: [(x,y,size)] in the slit"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,lw);pf=lambda i:6*sin(t*.2+i)
    G.group([(blob([(-6,-70,0),(-30-20*plume,-120+pf(0)),(-90-40*plume,-124+pf(1)),(-124-50*plume,-76+pf(2)),(-112-50*plume,-40+pf(3),0),(-86-30*plume,-80),(-44-10*plume,-84),(4,-58,0)]),'#C93A48')],[(blob([(-20,-90),(-70,-100+pf(1)),(-110,-66+pf(2)),(-90,-70),(-50,-78)]),'#8A2342')])
    hd=blob([(-56,-10),(-48,-56),(0,-78),(48,-56),(58,-10),(52,40),(28,62),(-28,62),(-52,40)]);G.group([(hd,AR)],[(blob([(20,-100,0),(34,-10),(20,80,0),(100,80,0),(100,-100,0)]),ARD),(blob([(-46,-30),(-34,-60),(-20,-66),(-32,-30),(-34,20),(-46,20)]),ARL)])
    sl=blob([(-42,-22,0),(48,-22,0),(48,2,0),(-42,2,0)]) if vis<.1 else blob([(-42,-34,0),(48,-34,0),(46,26,0),(-38,26,0)]);F(c,sl,'#120A20');inside(c,sl,lambda:[(F(c,ell(ex,ey,r,r*1.15),'#FFE76A'),F(c,ell(ex+r*.2*sin(t*.1+i),ey,r*.36,r*.7),IH)) for i,(ex,ey,r) in enumerate(eyes)])
    c.save();c.translate(-46,-20);c.rotate(-vis*58);c.translate(46,20);v=blob([(-50,-12,0),(30,-16),(74,14),(36,40),(-46,36,0)]) if vis<.5 else blob([(-50,-12,0),(30,-16),(74,14),(36,40),(-46,36,0)]);
    v2=skia.Op(v,blob([(-60,-20,0),(90,-20,0),(90,2,0),(-60,2,0)]),skia.PathOp.kDifference_PathOp);G.group([(v2,AR)],[(blob([(20,20),(80,10),(60,60,0),(-60,60,0),(-60,34)]),ARD)]);[F(c,ell(14+i*11,18+4*(i%2),2.6,2.6),IH) for i in range(4)];G.group([(ell(-46,8,8,8),ARL)],lw=lw*.7);c.restore();eg(c,sl,lw*.6);c.restore()
def knight(c,q,lw=5.,t=0,held=None,parts=None):
    """parts: {name:(dx,dy,angle)|None} when it isn't together any more"""
    q={**K0,**q};G=G_(c,lw);of=parts or {};c.save();c.translate(*q['at']);c.scale(q['face'],1.);P=(q['p'][0],-196+q['p'][1]);C0=(q['c'][0],-300+q['c'][1]);H_=(q['h'][0],-430+q['h'][1]);ax=atan2(C0[1]-P[1],C0[0]-P[0])+pi/2;C=lambda x,y:add(C0,rot((x,y),ax));V=lambda x,y:add(P,rot((x,y),ax*.4));out={}
    def part(n,f,o):
        if n not in of: return f()
        z=of[n]
        if z is None: return
        c.save();c.translate(z[0],z[1]);c.rotate(math.degrees(z[2]),*o);f();c.restore()
    plate=lambda a,b,r1,r2:tube([a,b],[r1,r2],False)
    def leg(sg):
        f=q['fl'] if sg<0 else q['fr'];A=V(sg*30,14);k,e,_=ik(A,add((f[0],f[1]-24),(0,0)),92,88,-sg if q.get('kn') is None else q['kn'],1.5)
        G.group([(plate(A,k,24,20),AR)],[(tube([add(A,(12,0)),add(k,(12,0))],[14,12]),ARD)]);G.group([(plate(k,e,19,16),AR)],[(tube([add(k,(9,0)),add(e,(9,0))],[12,10]),ARD),(tube([lerp_(add(k,(-9,0)),add(e,(-9,0)),.1),lerp_(add(k,(-9,0)),add(e,(-9,0)),.8)],[3,3]),ARL)]);G.group([(ell(*k,21,20),AR)],[(ell(k[0]+7,k[1]+7,18,16),ARD)]);G.group([(move(blob([(-22,-24,0),(-26,0,0),(38,0,0),(56,-5,0),(30,-20),(14,-26,0)]),f[0],f[1],f[2]),AR)],[(move(rrect(-40,-9,120,20,0),f[0],f[1],f[2]),ARD)])
    part('ll',lambda:leg(-1),(-34,-90));part('lr',lambda:leg(1),(34,-90))
    S={-1:C(-74,-30),1:C(74,-30)}
    def arm(sg):
        h,k_,a,b=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);e,w,_=ik(S[sg],h,76,72,b,1.35);an=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[sg]=(w,an);G.group([(p,AR) for p in handp(w,an,k_,1.2,-1 if sg>0 else 1)],[(ell(w[0]+10,w[1]+14,24,16),ARD,.7)]);G.group([(plate(S[sg],e,17,15),ARD)]);G.group([(plate(e,lerp_(e,w,.95),17,23),AR)],[(tube([add(e,(4,9)),add(w,(4,12))],[8,10]),ARD)]);G.group([(ell(*e,17,17),AR)],[(ell(e[0]+6,e[1]+6,14,13),ARD)]);G.group([(blob([(S[sg][0]-34,S[sg][1]+12),(S[sg][0]-26,S[sg][1]-26),(S[sg][0],S[sg][1]-38),(S[sg][0]+26,S[sg][1]-26),(S[sg][0]+34,S[sg][1]+12),(S[sg][0],S[sg][1]+4)]),AR)],[(blob([(S[sg][0]+6,S[sg][1]-60,0),(S[sg][0]+14,S[sg][1]+40,0),(S[sg][0]+80,S[sg][1]+40,0),(S[sg][0]+80,S[sg][1]-60,0)]),ARD)])
    q['lb'] and part('al',lambda:arm(-1),(-100,-240));q['rb'] and part('ar',lambda:arm(1),(100,-240))
    def body():
        G.group([(blob([V(-52,-26)+(0,),V(52,-26)+(0,),V(66,34)+(0,),V(0,44),V(-66,34)+(0,)]),AR)],[(blob([V(14,-60)+(0,),V(20,80)+(0,),V(120,80)+(0,),V(120,-60)+(0,)]),ARD)]+[(tube([V(-80,-6+i*18),V(0,2+i*18),V(80,-6+i*18)],[1.8]*3),IH) for i in range(2)]);b=blob([C(-54,-62),C(0,-70),C(54,-62),C(82,-24),C(70,40),V(50,-22),V(0,-14),V(-50,-22),C(-70,40),C(-82,-24)]);G.group([(b,AR)],[(blob([C(18,-100)+(0,),C(30,0),V(16,20)+(0,),V(140,20)+(0,),C(140,-100)+(0,)]),ARD),(blob([C(-60,-30),C(-40,-52),C(-24,-52),C(-44,-20),C(-46,30),C(-60,20)]),ARL)]);ln(c,[C(4,-66),V(2,-16)],3);G.group([(blob([C(-20,-22)+(0,),C(28,-22)+(0,),C(26,14),C(4,36,)+(0,),C(-18,14)]),'#C93A48')],[(tube([C(4,-40),C(4,50)],[4,4]),'#F3E6CC'),(tube([C(-40,-2),C(50,-2)],[4,4]),'#F3E6CC')],lw=lw*.7)
    part('body',body,(0,-260));held and held(G,out)
    G.group([(blob([C(-34,-58),C(0,-50),C(34,-58),C(30,-76),C(-30,-76)]),ARD)]) if 'body' not in of else None
    part('helm',lambda:helm(c,H_[0],H_[1],q['tilt'],q['vis'],q['eyes'],t,1.,lw,q['plume']),(0,-430))
    q['lb'] or part('al',lambda:arm(-1),(-100,-240));q['rb'] or part('ar',lambda:arm(1),(100,-240));c.restore();return out
# ------------------------------------------------------------------ those it was all about
def mouse(c,x,y,s=1.,f=1,t=0,look=(.6,0.),fat=0.,up=0.,arms=None,lid=0.,happy=0.,lw=4.,cl=0,open_=0.):
    """up: stands on its hind legs"""
    A,D,E=(('#8E8AA8','#5F5A7E','#E9A9B0'),('#A98F7E','#74594F','#EBB0A0'),('#C9C4D6','#8F88A6','#F0B6BE'))[cl%3];c.save();c.translate(x,y);c.scale(s*f,s);G=G_(c,lw);w=6*sin(t*.3+x)
    crv(c,[(-30,-8),(-56,-4),(-74,-16+w),(-92,-10+w)],9);crv(c,[(-30,-8),(-56,-4),(-74,-16+w),(-92,-10+w)],4.4,E)
    bx=lerp(0,-6,up);b=blob([(-34-10*fat,-6),(-30-12*fat,-32-10*fat),(-4,-46-14*fat-8*up),(24+6*fat,-34),(30+8*fat,-8),(20,0,0),(-24,0,0)]);[G.group([(move(ell(0,0,12,6),u+bx,-3),E)],lw=lw*.8) for u in(-16,16)];G.group([(b,A)],[(ell(8,-6,26+8*fat,24+12*fat),mixc(A,'#FFFFFF',.55)),(ell(-26,0,26,18),D,.6)])
    hx,hy=lerp(26,10,up),lerp(-40,-68-10*fat,up);AR_=lambda L:[G.group([(tube([(bx+10,-38-6*up),h],[5.5,5]),A),(ell(h[0],h[1],6,5.5),E)],lw=lw*.85) for h in L];AR_([h for h in arms or () if h[1]<-62]);G.group([(ell(hx-20,hy-26,18,18),A),(ell(hx+10,hy-30,18,18),A)],[(ell(hx-19,hy-24,11,11),E),(ell(hx+11,hy-28,11,11),E)]);G.group([(blob([(hx-26,hy+4),(hx-18,hy-20),(hx+6,hy-24),(hx+26,hy-6),(hx+40,hy+8),(hx+24,hy+18),(hx-10,hy+18)]),A)],[(ell(hx+18,hy+16,22,9),mixc(A,'#FFFFFF',.55))]);G.group([(ell(hx+40,hy+6,6.5,5.5),'#E0687A')],lw=lw*.7)
    for u in(0,17):
        ex,ey=hx+4+u,hy-6
        if happy: crv(c,[(ex-5,ey+2),(ex,ey-4),(ex+5,ey+2)],3.4)
        elif lid>.9: crv(c,[(ex-5,ey),(ex,ey+3),(ex+5,ey)],3.4)
        else: F(c,ell(ex,ey,6,7.4),'#FFFDF2');eg(c,ell(ex,ey,6,7.4),2.4);F(c,ell(ex+look[0]*2.4,ey+look[1]*3,3,3.6),IH)
    open_ and G.group([(ell(hx+24,hy+15,7,3+7*open_),'#5A1A3A')],lw=lw*.6);[ln(c,[(hx+30,hy+8+j*4),(hx+48,hy+3+j*9)],1.6) for j in range(2)]
    AR_([h for h in arms or () if h[1]>=-62])
    c.restore()
if __name__=='__main__':
    S=skia.Surface(2600,1500);c=S.getCanvas();c.clear(col('#5B5F9A'));Y=640
    doll(c,'mila',dict(at=(180,Y),hr=(110.,-250.),kr='griff',ar=-.1,br=1,hl=(-40.,-216.),kl='faust',brow=(.2,.9),ang=.2,px=.6,m=ME(12,0,.4,.5)),hand=lambda G,o:torch(G.c,o[1][0][0]+16,o[1][0][1],o[1][1]))
    doll(c,'otto',dict(at=(480,Y),m=ME(16,.6,0,0,1),brow=.6));doll(c,'pim',dict(at=(760,Y),hr=(44.,-168.),kr='griff',ar=-1.4,br=1,big=1.,m=ME(12,0,1.)))
    ghost(c,dict(at=(1100,Y),hr=(170.,-250.),kr='faust',ar=.2),hand=lambda G,o:lantern(G.c,o[1][0][0]+24,o[1][0][1]+4));knight(c,dict(at=(1560,Y),eyes=((-20,-10,7),(4,-12,7),(26,-8,6))));mouse(c,1820,Y,1.4);mouse(c,1980,Y,1.4,1,0,up=1.,arms=((30,-60),(20,-50)));mouse(c,2120,Y,1.4,-1,0,fat=1.,lid=1.,cl=1);helm(c,2360,Y-80,.2,1.,((0,0,7),))
    Y=1440;doll(c,'mila',dict(at=(200,Y),c=(-20,10),h=(-44,14),tilt=-.1,brow=1.3,m=ME(16,1.,-.4),**eyes(0,.3,0,.6,0,1.15),hl=(-120.,-330.),hr=(96.,-380.),kl='offen',kr='offen',bl=-1,br=1,fl=(-50.,0.,0.),fr=(50.,-20.,-.4)));doll(c,'otto',dict(at=(560,Y),fat=.8,lid=(1.,1.),happy=1.,m=ME(12,0,.8),hl=(-30.,-250.),hr=(30.,-250.)));doll(c,'pim',dict(at=(820,Y),yaw=-.5,face=-1,**eyes(.3,.6,.2,1,.4),brow=-.2,m=ME(10,0,-.5)))
    ghost(c,dict(at=(1160,Y),eye=1.3,pr=.7,brow=1.4,ang=-.7,m=ME(16,1.1,-.5),hl=(-170.,-420.),hr=(170.,-420.),kl='offen',kr='offen',bl=-1,br=1,a=.8));ghost(c,dict(at=(1560,Y),scarf=0,happy=1.,m=ME(16,.4,1.),hl=(-60.,-260.),hr=(60.,-260.),face=-1));knight(c,dict(at=(2000,Y),vis=1.,hr=(120.,-430.),kr='offen',br=1),parts=dict(al=(-40,40,.6)))
    S.makeImageSnapshot().save('/tmp/hr_cast.jpg',skia.kJPEG)
