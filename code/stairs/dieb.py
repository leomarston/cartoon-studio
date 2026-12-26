"""dieb.py: who comes to the house at night, and what he drives. (0,0) is the floor. python3 dieb.py -> /tmp/dieb.jpg
He has a lamp on his forehead. Where he looks, they're things"""
from licht import *
# ------------------------------------------------------------------ he
D0=dict(M0,pel=(0.,-232.),chest=(26.,-392.),head=(70.,-486.),yaw=.7,hl=(-70.,-250.),hr=(92.,-250.),fl=(-38.,0.,0.),fr=(40.,0.,0.),lid=(.30,.30),brow=0.,ang=.0,mouth='zu',an=1.,muetze=0.,kopf=1.,lampe=1)
PU,PUD,ST1='#EADFC6','#A89A98','#4A4468';HS,HSD='#3E4468','#24284A';HA,HAD='#E2AC80','#A4685C';MZ_,MZD='#D9863A','#94502E'
def schuh(x,y,a,d=1):
    P=[(-26,-34,0),(-30,-4),(-26,0,0),(84,0,0),(104,-10,0),(66,-22),(24,-34,0)];return move(blob([(p[0]*d,p[1])+tuple(p[2:]) for p in P]),x,y,a),move(poly([(-32*d,-7),(108*d,-7),(108*d,6),(-32*d,6)]),x,y,a)
def dieb(c,q,lw=4.6,t=0,L=1.,rand=None,r=(-6.,-4.),over=None,vorn=None):
    """thin, bent, everything on him hangs. an: his lamp"""
    q={**D0,**q};G=Pik(c,lw,L,rand,r,tief=.62);c.save();c.scale(1/max(.3,q['sq'])**.5,q['sq']);P,C,Hd=q['pel'],q['chest'],q['head'];ax=atan2(C[1]-P[1],C[0]-P[0])+pi/2;R=lambda o,p:add(o,rot(p,ax));out={}
    def bein(h,F,d,near):
        an=add(F[:2],rot((-6*d,-30),F[2]));k,e,_=ik(h,an,112,112,-d,1.3);cl=HS if near else HSD;b,so=schuh(F[0],F[1],F[2],d);G.group([(tube([h,k,e],[23,13,10]),cl)],[(poly([add(h,(-44,-20)),add(h,(-4,-20)),add(k,(-2,0)),add(e,(-1,20)),add(e,(-40,20)),add(k,(-40,0))]),HSD)],root=[(h[0],h[1],22)]);G.group([(b,'#6A4A3A' if near else '#3E2C2E')],[(so,'#241F2E')])
    def arm(s,h,kind,a,bend,near,who):
        e,w,_=ik(s,h,112,106,bend,1.25);aa=atan2(w[1]-e[1],w[0]-e[0]) if a is None else a;d=atan2(e[1]-w[1],e[0]-w[0]);G.group([(z,'#7E86A8' if near else '#4E5474') for z in handp(w,aa,kind,.95,-1 if who=='hl' else 1)],lw=lw*.9)
        S_=[]
        for a_,b_,n0,n1 in((s,e,18,14),(e,w,14,13)):
            l=hypot(b_[0]-a_[0],b_[1]-a_[1])+1e-6;g=atan2(b_[1]-a_[1],b_[0]-a_[0]);n=(-sin(g),cos(g))
            for i in range(2): u0,u1=(i*2+.6)/4*l,(i*2+1.5)/4*l;p0,p1=polar(a_,g,u0),polar(a_,g,u1);S_.append((poly([add(p0,(n[0]*26,n[1]*26)),add(p1,(n[0]*26,n[1]*26)),add(p1,(-n[0]*26,-n[1]*26)),add(p0,(-n[0]*26,-n[1]*26))]),ST1))
        G.group([(tube([s,e,polar(w,d,14)],[18,14,12],cap=(1,0)),PU if near else PUD)],S_+[(poly([add(s,(-26,12)),add(s,(14,16)),add(e,(4,6)),add(w,(2,6)),add(w,(-26,36)),add(e,(-20,46))]),'#1E1C40',.34)],root=[(s[0]+(8 if s[0]<C[0] else -8),s[1]+8,20)] if near else None);out[who]=(w,aa)
    S1,S2=R(C,(-38,6)),R(C,(38,8));P1,P2=R(P,(-14,0)),R(P,(14,0));nl=q['near']=='l'
    a1,a2=((S1,'hl','kl','al','bl'),(S2,'hr','kr','ar','br')) if not nl else ((S2,'hr','kr','ar','br'),(S1,'hl','kl','al','bl'))
    arm(a1[0],q[a1[1]],q[a1[2]],q[a1[3]],q[a1[4]],False,a1[1])
    bein(P1 if not nl else P2,q['fl' if not nl else 'fr'],q['dl' if not nl else 'dr'],False);bein(P2 if not nl else P1,q['fr' if not nl else 'fl'],q['dr' if not nl else 'dl'],True)
    ln=hypot(C[0]-P[0],C[1]-P[1]);J=lambda x,u,*z:(add(lin2(C,P,u),rot((x,0),ax)))+tuple(z)      # u: 0 at the chest, 1 at the hip
    G.group([(tube([R(C,(4,-6)),add(Hd,(-4,40))],[17,15]),PU)],[(poly([add(Hd,(-60,20)),add(Hd,(60,20)),add(Hd,(60,44)),add(Hd,(-60,44))]),ST1),(poly([add(Hd,(-80,0)),add(Hd,(-6,0)),add(R(C,(0,0)),(0,10)),add(R(C,(-60,0)),(0,10))]),'#1E1C40',.3)])
    G.group([(poly([J(-20,-.16),J(-46,-.03),J(-44,.25),J(-34,.62),J(-44,1.06),J(-36,1.16),J(38,1.16),J(46,1.06),J(40,.62),J(48,.25),J(46,-.03),J(20,-.16)]),PU)],[(poly([J(-90,u),J(90,u),J(90,u+.115),J(-90,u+.115)]),ST1) for u in(.0,.25,.50,.75,1.0)]+[(poly([J(-90,-.3),J(-14,-.3),J(-4,.3),J(-16,.7),J(0,1.3),J(-90,1.3)]),'#1E1C40',.34)])
    over and over(G,out)
    q['kopf'] and kopf_d(G,q,lw)
    arm(a2[0],q[a2[1]],q[a2[2]],q[a2[3]],q[a2[4]],True,a2[1])
    vorn and vorn(G,out)
    c.restore();return out
def lampe(q):
    """where the lamp is, in his own numbers"""
    yw=q['yaw'];x,y=yw*24+q['tilt']*0,-74+q['nod']*10;return add(q['head'],rot((x,y),q['tilt']))
def kopf_d(G,q,lw):
    c=G.c;c.save();c.translate(*map(float,q['head']));c.rotate(math.degrees(q['tilt']));yw,nd=q['yaw'],q['nod'];X,Y=yw*20,nd*13;d=1 if yw>=0 else -1;bl=q['blass'];sk,sd=mixc(HA,'#D8DCE8',bl*.55),mixc(HAD,'#8A90B0',bl*.55)
    # an ear, only the one that's away from where he looks
    for sg in((-d,) if abs(yw)>.25 else (-1,1)): G.group([(blob([(sg*36+X*-.3,-16),(sg*60+X*-.3,-30),(sg*68+X*-.3,-6),(sg*52+X*-.3,18),(sg*36+X*-.3,14)]),sk)],[(blob([(sg*46+X*-.3,-14),(sg*58+X*-.3,-18),(sg*60+X*-.3,-4),(sg*48+X*-.3,8)]),sd)])
    fc=blob([(-46,-62,0),(-46,-6),(-36,46,0),(X*.7-20,82,0),(X*.7+22,82,0),(36,46,0),(46,-6),(46,-62,0)]);G.group([(fc,sk)],[(poly([(-90*d,-90),(-16*d+X*.3,-90),(-24*d+X*.4,-4),(-4*d+X*.6,30),(X*.7-6*d,110),(-90*d,110)]),sd),(poly([(-80,44),(X*.9-26,34),(X*.9,46),(X*.9+28,34),(80,44),(80,110),(-80,110)]),'#5A5478',.42)])
    for i,sg in enumerate((-1,1)):                               # eyes close together, bags under them
        k=1-.24*max(0,sg*yw);x,y=X*1.3+sg*21*(1-.1*abs(yw)),-14+Y;a,b=18*k*q['eye'],21*q['eye'];an=q['ang']*sg;G.line([(x-a*.9,y+b+2),(x-sg*2,y+b+10),(x+a*.9,y+b+2)],lw*.8,mixc(sd,'#3A2A4A',.4));E=blob([(x-a,y-b*.4,0),(x-a*.4,y-b),(x+a*.5,y-b),(x+a,y-b*.4,0),(x+a*.8,y+b*.6),(x,y+b),(x-a*.8,y+b*.6)]);G.fill(E,'#FFFDF6',1.,True)
        def in_():
            r=8.5*q['pr'];u,v=x+q['px']*(a-6),y+q['py']*(b-8);G.fill(ell(u,v,r,r*1.15),TI,1.,True);G.fill(ell(u+3,v-3,2.6,2.6),'#FFFFFF',1.,True);l=q['lid'][i]
            if l>-.8: yy=y-b+l*2*b;G.fill(poly([(x-60,y-80),(x+60,y-80),(x+60,yy-an*22),(x-60,yy+an*22)]),mixc(sk,sd,.6));G.line([(x-a-5,yy+an*(a+4)*.36),(x+a+5,yy-an*(a+4)*.36)],lw*1.2,taper=(1,1),sm=False)
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(G.ink),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.62));br=q['brow'];G.line([(x-14,y-b-6-br+an*13),(x,y-b-10-br),(x+14,y-b-6-br-an*13)],8.5,'#3A2E3E',(.7,.7),sm=False)
    mx,my=X*1.05,58+Y*.7;m=q['mouth'];J=q['J'];T_=lambda P,s=():G.group([(P,'#5A1A2E')],s,lw=lw*.7,rand=False)
    if m=='zu': G.line([(mx-15,my+2),(mx,my-1),(mx+15,my+1)],lw*.95,sm=False)
    elif m=='smile': G.line([(mx-24,my-7),(mx-8,my+4),(mx+10,my+4),(mx+25,my-9)],lw*1.05,taper=(.5,.5))
    elif m=='traurig': G.line([(mx-20,my+7),(mx-4,my-3),(mx+8,my-3),(mx+21,my+7)],lw*1.05,taper=(.5,.5))
    elif m=='schief': G.line([(mx-17,my+4),(mx+2,my+1),(mx+22,my-9)],lw*1.05,sm=False)
    elif m=='pfeif': T_(ell(mx+4,my,6,6))
    elif m=='o': T_(ell(mx+2,my+3,10*J,13*J))
    elif m=='zaehne': G.group([(poly([(mx-27,my-8),(mx+28,my-9),(mx+22,my+10),(mx-20,my+11)]),'#FFFDF6')],[(poly([(mx-40,my),(mx+40,my-1),(mx+40,my+1),(mx-40,my+2)]),'#1A1524')]+[(poly([(mx+u,my-20),(mx+u+1.8,my-20),(mx+u+1.8,my+20),(mx+u,my+20)]),'#1A1524') for u in(-14,-2,10)],lw=lw*.7,rand=False)
    elif m=='grins': G.group([(blob([(mx-30,my-13,0),(mx,my-7),(mx+31,my-15,0),(mx+20,my+9),(mx,my+14),(mx-19,my+9)]),'#FFFDF6')],[(poly([(mx+u,my-20),(mx+u+1.8,my-20),(mx+u+1.8,my+20),(mx+u,my+20)]),'#1A1524') for u in(-16,-3,10)],lw=lw*.75,rand=False)
    else: T_(blob([(mx-24,my-14,0),(mx+25,my-15,0),(mx+22,my+16*J),(mx+2,my+30*J),(mx-19,my+16*J)]),[(ell(mx+2,my+32*J,17,13*J),'#D9506A'),(poly([(mx-22,my-24),(mx+26,my-24),(mx+22,my-8),(mx-18,my-7)]),'#FFFDF6')])
    # the nose. it comes round the corner before he does
    n0=(X*1.35,-10+Y);n1=(X*1.6+d*(20+14*abs(yw)),26+Y);G.group([(blob([(n0[0]-7,n0[1],0),(n0[0]+7*d+4,n0[1]+2),(n1[0]+6*d,n1[1]-20),(n1[0]+15*d,n1[1]-2),(n1[0]+6*d,n1[1]+14),(n1[0]-12*d,n1[1]+11),(n0[0]-9*d,n0[1]+34)]),sk)],[(blob([(n0[0]-14*d,n0[1]-4,0),(n0[0]+0*d,n0[1]+14),(n1[0]-6*d,n1[1]+4),(n1[0]+18*d,n1[1]+6),(n1[0]+10*d,n1[1]+30),(n0[0]-24*d,n0[1]+44)]),sd)],lw=lw*.9)
    # a woollen hat, and the lamp on it
    hz_=q['muetze'];G.group([(blob([(-50,-52,0),(-54,-92),(-34,-124-hz_),(2,-134-hz_*1.4),(36,-122-hz_),(54,-92),(50,-52,0)]),MZ_)],[(blob([(-100,-30,0),(-100,-160,0),(-18,-150),(-30,-100),(-24,-40,0)]),MZD)]+[(poly([(x_,-200),(x_+4,-200),(x_*1.15+4,-50),(x_*1.15,-50)]),MZD) for x_ in(-8,14,34)]);G.group([(poly([(-55,-74+Y*.4),(-50+X*.2,-48+Y*.5),(X*.5,-40+Y*.6),(50+X*.2,-48+Y*.5),(55,-74+Y*.4),(X*.5,-66+Y*.6)]),MZ_)],[(poly([(-90,-90),(-20,-90),(-24,-20),(-90,-20)]),MZD)])
    if not q.get('lampe',1): c.restore();return
    G.line([(-52,-86),(X*.9,-78+Y*.7),(52,-86)],9.,G.ink,(1,1),sm=False);lx,ly=X*1.2,-76+Y*.8;G.group([(poly([(lx-24,ly-18),(lx+24,ly-18),(lx+24,ly+18),(lx-24,ly+18)]),'#3A3A52')],lw=lw*.8,rand=False)
    if q['an']>0: [G.fill(ell(lx,ly,k,k),'#FFF3C0',.16*q['an'],True) for k in(54,34)]
    G.group([(ell(lx,ly,14,14),mixc('#5A6080','#FFFBE4',q['an']))],lw=lw*.7,rand=False);c.restore()
class Er(Spiel):
    def __init__(s,K,x=0.,y=FY,sc=.76,face=1,**b): super().__init__(K,x,y,sc,face,**{**D0,**b})
    def draw(s,c,t,L=.42,rand=None,r=(-6.,4.),over=None,vorn=None,**k):
        for j in range(max(0,t-12),t): s.at(j)
        q={**s.at(t),**k};q={a:b for a,b in q.items() if a[0]!='_'};c.save();c.translate(float(s.x(t)),float(s.y(t)));c.scale(float(s.sc*s.f(t)),float(s.sc));o=dieb(c,q,4.6,t,L,rand,r,over,vorn);c.restore();return o
    def lampe(s,t): q=s.at(t);p=lampe(q);return s.x(t)+p[0]*s.sc*s.f(t),s.y(t)+p[1]*s.sc
def schleich(t,v,per=34.,**k):
    """on tiptoe: a leg goes up very high, waits, and comes down very softly. he stands still while it hangs there. v: how far per step"""
    n=math.floor(t/per);p=t/per-n;u=EASE['soft'](lin(.42,.95,p));hoch_=sin(pi*min(1,p/.95)**.8);D=v/.76
    vor=lambda i:(1 if i%2 else -1)
    a=(D*.5*(1-0)-D*u,0.,0.);b=(-D*.5+D*u,-(118*hoch_),.5*sin(pi*p)-.35*sm(.6,.95,p));f1,f2=(a,b) if n%2==0 else (b,a);w=sin(pi*p)
    return {**dict(pel=(-10.+18*u,-238.+10*w),chest=(12.+18*u,-392.+8*w),head=(58.+22*u,-480.+6*w),fl=(f1[0]-10,f1[1],f1[2]),fr=(f2[0]+10,f2[1],f2[2]),hl=(-44.-10*w,-352.-14*w),hr=(120.+6*w,-344.-16*w),kl='ruhe',kr='ruhe',al=-.5+.0,ar=.6,bl=1,br=-1),**k},(n+u)*v
# ------------------------------------------------------------------ the light on his forehead
def schein(c,szene,P,Z,r,k=1.,cl='#FFF3C0',rahmen=True):
    """szene(L) once in the dark, and once more where the light falls. P: the lamp, Z: where he looks, r: how big the spot is, k: how strong the battery still is"""
    szene(0.)
    if k<=.02: return
    M=skia.Path();M.addPath(ell(Z[0],Z[1],r*1.0,r*1.04));c.save();c.clipPath(M,True);szene(1.);G=Pic(c);k<1 and G.fill(R4(Z[0]-r-9,Z[1]-r*1.1,2*r+18,2.2*r),mixc('#5A1E10','#0C1238',.35),(1-k)*.8);c.restore();G=Pic(c)
    a=atan2(Z[1]-P[1],Z[0]-P[0]);n=(cos(a+pi/2),sin(a+pi/2));l=hypot(Z[0]-P[0],Z[1]-P[1]);G.fill(poly([add(P,(n[0]*9,n[1]*9)),add(Z,(n[0]*r,n[1]*r*1.04)),add(Z,(-n[0]*r,-n[1]*r*1.04)),add(P,(-n[0]*9,-n[1]*9))]),cl,.13*k)
    p=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5.,Color=col(cl,.55*k));rahmen and c.drawPath(M,p)
# ------------------------------------------------------------------ what he drives
VK,VKD,VR,VRD='#E8DCC0','#A8927E','#C9563A','#7E2E30'
def karren(c,x,y,s=1.,L=.4,t=0,rad=0.,dy=0.,rot_=0.,offen=0.,drin=None,fahrer=None,dach=None,licht=0.,rand=KALT,f=1,heck=0.):
    """a van that is older than he is. it looks to the right. offen: the side door, drin/fahrer/dach: who is in it, f(c)"""
    c.save();c.translate(x,y);c.scale(s*f,s);G=Pik(c,5.,L,rand,(6.,5.),tief=.62);W=(-206,214)
    if licht>0: G.fill(poly([(336,-196),(1300,-330),(1400,120),(336,-150)]),'#FFF0B8',.20*licht,True)
    c.save();c.translate(0,dy);c.rotate(math.degrees(rot_))
    dach and (G.line([(-290,-446),(120,-446)],10.,'#8A90A8',(1,1),sm=False),[G.line([(a,-446),(a,-420)],9.,'#8A90A8',(1,1),sm=False) for a in(-280,-90,110)])
    body=[(-332,-84,0),(-336,-380,0),(-306,-424,0),(150,-424,0),(182,-404,0),(246,-262,0),(324,-240,0),(344,-206,0),(344,-84,0)]
    G.group([(blob(body),VK)],[(poly([(-400,-230),(400,-212),(400,-60),(-400,-60)]),VR),(poly([(-400,-140),(400,-128),(400,-60),(-400,-60)]),VRD),(poly([(-400,-500),(-286,-500),(-276,-60),(-400,-60)]),mixc(VKD,VRD,.3),.7),(poly([(-400,-236),(400,-218),(400,-206),(-400,-222)]),'#F6EBD8'),(poly([(-330,-120),(-250,-130),(-260,-90),(-330,-84)]),'#8A5A3A')])
    G.group([(poly([(96,-392),(150,-392),(218,-262),(96,-262)]),'#2A3A6E')],[(poly([(96,-392),(120,-392),(170,-262),(130,-262)]),'#4A6AA8')] if not fahrer else ());
    if fahrer: c.save();c.clipPath(poly([(96,-392),(150,-392),(218,-262),(96,-262)]),True);fahrer(c);c.restore();k=skia.Paint(AntiAlias=True,Color=col(G.ink),Style=skia.Paint.kStroke_Style,StrokeWidth=5.);c.drawPath(poly([(96,-392),(150,-392),(218,-262),(96,-262)]),k)
    G.line([(82,-404),(82,-100)],3.6,sm=False);G.line([(100,-232),(128,-230)],6.,sm=False)
    if offen>0:
        x0=lerp(66,-262,offen);G.group([(poly([(x0,-398),(66,-398),(66,-122),(x0,-122)]),'#1A1534')],rand=False);
        if drin: c.save();c.clipRect(skia.Rect.MakeLTRB(-620,-900,66 if offen<1 else 420,-122));drin(c);c.restore()
        G.group([(poly([(-272,-126),(76,-126),(76,-112),(-272,-112)]),'#8A90A8')],lw=4.)
    else: G.line([(-262,-404),(-262,-110)],3.6,sm=False);G.line([(-262,-398),(66,-398)],3.,sm=False);G.group([(poly([(-220,-376),(30,-376),(30,-262),(-220,-262)]),'#2A3A6E')],[(poly([(-160,-376),(-110,-376),(-150,-262),(-200,-262)]),'#4A6AA8')]);drin and (c.save(),c.clipPath(poly([(-220,-376),(30,-376),(30,-262),(-220,-262)]),True),drin(c),c.restore())
    G.group([(blob([(316,-210),(342,-206,0),(344,-166,0),(318,-160)]),'#FFF0B8')],rand=False);G.group([(poly([(-342,-240),(-326,-240),(-326,-170),(-342,-170)]),'#E8402E')],rand=False);G.group([(poly([(300,-100),(364,-100),(364,-72),(300,-72)]),'#8A90A8'),(poly([(-356,-100),(-300,-100),(-300,-72),(-356,-72)]),'#8A90A8')])
    dach and dach(c)
    c.restore()
    for X in W: G.fill(blob([(X-84,-80,0),(X-70,-128),(X,-150),(X+70,-128),(X+84,-80,0)]),'#14101E',1.,True);G.group([(ell(X,-60,60,60),'#2B2636')],[(ell(X-20,-44,60,60),'#1A1626')]);G.group([(ell(X,-60,28,28),'#8A90A8')],lw=3.6);[G.line([(X,-60),polar((X,-60),rad+k_*2*pi/5,24)],4.,(1,1),sm=False) if 0 else G.fill(ell(*polar((X,-60),rad+k_*2*pi/5,16),4.5,4.5),TI,1.,True) for k_ in range(5)]
    c.restore()
def heckwand(c,t,auf,L,inhalt=None,wank=0.,augen=()):
    """the back of the van, we stand behind it. auf: how far the doors are open. inhalt(c): who or what is in there. augen: who looks out of the small windows"""
    G=Pik(c,5.,L,KALT if L<.5 else None,(6.,5.),tief=.62);c.save();c.translate(960,900);c.rotate(math.degrees(wank*.010));c.translate(-960,-900+abs(wank)*5)
    G.group([(blob([(360,960,0),(352,150,0),(420,60,0),(1500,60,0),(1568,150,0),(1560,960,0)]),VK)],[(poly([(300,620),(1620,620),(1620,980),(300,980)]),VR),(poly([(300,604),(1620,604),(1620,620),(300,620)]),'#F6EBD8'),(poly([(300,40),(396,40),(392,980),(300,980)]),VRD,.6)])
    x0,x1,y0,y1=430,1490,126,880;a0,a1,b0,b1=640,1280,250,690;I_=Pik(c,4.6,1. if L>.5 else 0.,None,tief=.86)
    c.save();c.clipRect(skia.Rect.MakeLTRB(x0,y0,x1,y1));I_.fill(R4(x0,y0,x1-x0,y1-y0),'#8A6A5A');I_.group([(poly([(x0,y0),(a0,b0),(a0,b1),(x0,y1)]),'#9A7A62')]);I_.group([(poly([(x1,y0),(a1,b0),(a1,b1),(x1,y1)]),'#6E5248')]);I_.group([(poly([(x0,y0),(a0,b0),(a1,b0),(x1,y0)]),'#7A5E52')]);I_.group([(poly([(x0,y1),(a0,b1),(a1,b1),(x1,y1)]),'#B89272')],[(poly([(lerp(x0,x1,i/8),y1),(lerp(a0,a1,i/8),b1),(lerp(a0,a1,i/8)+4,b1),(lerp(x0,x1,i/8)+6,y1)]),'#7A5648') for i in range(1,8)]);I_.group([(R4(a0,b0,a1-a0,b1-b0),'#B89A7E')],[(R4(a0,b0,120,b1-b0),'#9A7C66')])
    [I_.line([(lerp(x0,a0,u),lerp(y0,b0,u)),(lerp(x0,a0,u),lerp(y1,b1,u))],5.,'#6E5248',(1,1),sm=False) for u in(.33,.7)];[I_.line([(lerp(x1,a1,u),lerp(y0,b0,u)),(lerp(x1,a1,u),lerp(y1,b1,u))],5.,'#4E3A3A',(1,1),sm=False) for u in(.33,.7)]
    auf>0 and inhalt and inhalt(c);c.restore();k=skia.Paint(AntiAlias=True,Color=col(G.ink),Style=skia.Paint.kStroke_Style,StrokeWidth=8.);c.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),k)
    for sg,hx in((1,x0),(-1,x1)):                                # the doors
        w=(x1-x0)/2;a=auf*pi*.66;D=1500.;X=lambda u,y:(lambda z:(960+(hx+sg*u*cos(a)-960)*z,500+(y-500)*z))(D/(D-u*sin(a)));P=[X(0,y0),X(w,y0),X(w,y1),X(0,y1)];inn=cos(a)<0.
        G.group([(poly(P),VK if not inn else VKD)],[(poly([X(0,620),X(w,620),X(w,y1),X(0,y1)]),VR if not inn else '#8A7466'),(poly([X(0,600),X(w,600),X(w,620),X(0,620)]),'#F6EBD8' if not inn else '#6E5A52')]+([(poly([X(w-.0,y0),X(w-60,y0),X(w-60,y1),X(w,y1)]),VRD,.35)] if sg>0 else []))
        F=[X(110,210),X(w-90,210),X(w-90,400),X(110,400)];G.group([(poly(F),'#1A2450')],[] if augen else [(poly([X(150,210),X(210,210),X(160,400),X(110,400)]),'#4A6AA8')])
        if augen and auf<.05: G.clip(poly(F),lambda:[aug(G,(X(w/2+10,0)[0])+ex,300+ey,24,19,sl,px,py,ld) for wer,ex,ey,sl,px,py,ld in augen if wer==sg])
        G.group([(poly([X(w-50,520),X(w-20,520),X(w-20,580),X(w-50,580)]),'#8A90A8')],lw=4.)
    for X_ in(388,1532): G.group([(blob([(X_-16,690),(X_+16,690),(X_+16,800),(X_-16,800)]),'#E8402E')],[(R4(X_-30,760,60,60),'#F2B23A')],rand=False)
    G.group([(poly([(340,900),(1580,900),(1590,960),(330,960)]),'#8A90A8')],[(poly([(340,936),(1590,936),(1590,970),(330,970)]),'#565C78')]);c.restore()
if __name__=='__main__':
    def sheet(c):
        c.clear(col('#C9BBD8'))
        for i,(q,L,an) in enumerate(((dict(),1.,0.),(dict(mouth='grins',lid=(.4,.4),hr=(120.,-330.),kr='zeig',ar=-.3,brow=4.,ang=-.2,yaw=.4),1.,1.),(dict(schleich(10,150)[0],mouth='pfeif',yaw=.8,px=.6),1.,1.),(dict(pel=(0.,-244.),chest=(-8.,-404.),head=(-14.,-516.),yaw=-.2,lid=(-1.,-1.),pr=.5,eye=1.12,mouth='schrei',brow=16.,ang=-.5,hl=(-120.,-470.),hr=(110.,-480.),kl='flach',kr='flach',al=-2.,ar=-1.1,bl=-1,br=1,blass=1.),1.,1.),(dict(yaw=.1,mouth='traurig',lid=(.45,.45),px=0.,py=.6,ang=-.4,head=(48.,-470.)),.42,0.))): c.save();c.translate(200+i*300,900);c.scale(.95,.95);dieb(c,{**q,'an':an},4.6,0,L,KALT if L<.5 else None);c.restore()
        karren(c,1600,900,.7,1.,rand=None)
    a=sheet and np.asarray(board(sheet,'#C9BBD8'))[...,:3]
    def h1(c): c.clear(col('#151B45'));heckwand(c,0,1.,1.,lambda c:(zeig(c,'sessel',900,850,1.,0,1.),zeig(c,'mantel',1200,860,1.,0,1.)))
    def h0(c): c.clear(col('#151B45'));heckwand(c,0,0.,.0,None,0.,((1,-40,0,.5,0,0,0),(1,40,0,-.5,0,0,0),(-1,0,20,0,0,0,0)))
    def h2(c): c.clear(col('#151B45'));heckwand(c,0,.4,1.,None);karren(c,1500,1040,.8,.3,offen=1.,licht=1.,dach=lambda c:None)
    I_=[cv2.resize(np.asarray(z)[...,:3],(960,540),interpolation=cv2.INTER_AREA) for z in(a,np.asarray(board(h1,'#151B45'))[...,:3],np.asarray(board(h0,'#151B45'))[...,:3],np.asarray(board(h2,'#151B45'))[...,:3])];cv2.imwrite('/tmp/dieb.jpg',np.vstack([np.hstack(I_[:2]),np.hstack(I_[2:])]))
