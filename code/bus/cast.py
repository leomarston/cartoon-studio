"""cast.py: the last bus. Who is on it. (0,0) is the floor between the feet, up is minus. python3 cast.py -> /tmp/bus.jpg
schaffner: thin as a coat hanger, takes his job far too seriously. nobody: small, dark, no ticket. oma: asleep. fahrer: as broad as a wardrobe, never turns round"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../toon'))
from toon import *
SETS=dict(rot=dict(j='#B8324A',jd='#7D1E3D',jl='#DB5561',t='#33375F',td='#22244A',s='#F0BC93',sd='#C98A72',h='#F6F1E6',hd='#B9B6CE',g='#F4C04A',gd='#B87E2E',k='#1E1B33'),
 lila=dict(j='#6A45B8',jd='#432A86',jl='#9470DC',t='#33245F',td='#241848',s='#7F5CC9',sd='#563A9C',h='#A98BEA',hd='#7355BE',g='#8FF0D0',gd='#4AA896',k='#1C1238'))
GL,GLD='#F6F1E6','#B9B6CE'
C0=dict(at=(0.,0.),face=1,set='rot',pel=(0.,-236.),chest=(0.,-392.),head=(6.,-476.),tilt=0.,yaw=.6,nod=0.,bow=0.,
 hl=(-96.,-250.),hr=(104.,-250.),kl='faust',kr='faust',al=None,ar=None,bl=1,br=-1,fl=(-30.,0.,0.),fr=(34.,0.,0.),kn=1,dl=-1,dr=1,
 lid=(.18,.18),low=0.,px=.4,py=0.,pr=1.,eye=1.,brow=(0.,0.),ang=.3,mouth='zu',cap=(0.,0.,0.),punch=0,bag=True,near='r',coat=0.,sq=1.,stache=0.,spook=0.,backe=0.,rot=0.,bart=0.,grau=0.)
A1,A2,B1,B2=98.,92.,104.,104.
def shoe(x,y,a,d=1,s=1.): return move(blob([(p[0]*d*s,p[1]*s)+tuple(p[2:]) for p in[(-22,-30,0),(-26,-10),(-24,0,0),(-6,0,0),(-2,-5),(10,-3,0),(54,0),(74,-6),(66,-17),(38,-25),(14,-36,0)]]),x,y,a)
def zange(G,w,a,cl,o=.3,lw=5.):
    """the punch. o: how far open"""
    P=lambda L:[rot((w[0]+p[0],w[1]+p[1]),a,w)+tuple(p[2:]) for p in L];up=lambda L,g:[rot(p[:2],g,(26,0))+tuple(p[2:]) for p in L]
    A=up([(-20,-9,0),(26,-10,0),(62,-16,0),(70,-6,0),(26,4,0),(-20,-1,0)],-o*.5);B=up([(-20,9,0),(26,10,0),(60,14,0),(68,4,0),(26,-4,0),(-20,1,0)],o*.5);G.group([(poly(P(A)),'#C9D3E4'),(poly(P(B)),'#9AA6C4'),(ell(*P([(26,0)])[0],8,8),'#E8EEF8')],lw=lw*.8)
def schaffner(c,q,lw=6.5,lint=None,t=0,over=None):
    q={**C0,**q};S=SETS[q['set']];G=Pic(c,lw);c.save();c.translate(*map(float,q['at']));c.scale(q['face']*(2-q['sq'] if q['sq']<1 else 1/q['sq']**.5),q['sq'])
    P,C,Hd=q['pel'],q['chest'],q['head'];ax=atan2(C[1]-P[1],C[0]-P[0])+pi/2;R=lambda o,p:add(o,rot(p,ax));S1,S2=R(C,(-70,8)),R(C,(70,8));P1,P2=R(P,(-20,-4)),R(P,(20,-4));out={}
    def leg(H_,F,d,near,who):
        an=add((F[0],F[1]),rot((-6*d,-30),F[2]));k,e,g=ik(H_,an,B1,B2,-q['kn']*d,1.2);lint and lint.bone(t,who+' leg',g,1.15);cl=S['t'] if near else mixc(S['t'],S['td'],.7)
        G.group([(shoe(F[0],F[1],F[2],d),S['k'])],[(move(rrect(-60,-9,140,12,2),F[0],F[1],F[2]),'#0E0C1C'),(move(ell(34*d,-20,14,4),F[0],F[1],F[2]),'#5A5688')])
        G.group([(tube([H_,k,e],[23,17,14]),cl)],[(tube([add(H_,(-11*d,0)),add(k,(-10*d,0)),add(e,(-9*d,2))],[12,8,7]),S['td'])],root=[(H_[0],H_[1],26)])
    def arm(S_,h,kind,a,bend,near,who,left):
        e,w,g=ik(S_,h,A1*q.get('lang',1.),A2*q.get('lang',1.),bend,1.15);lint and lint.bone(t,who+' arm',g,1.12);aa=atan2(w[1]-e[1],w[0]-e[0]) if a is None else a;cl=S['j'] if near else mixc(S['j'],S['jd'],.75)
        if q['punch']==(1 if left else 2): zange(G,polar(w,aa,14),aa,S,q.get('po',.35),lw)
        cf=polar(w,atan2(w[1]-e[1],w[0]-e[0])+pi,9);G.group([(p,S['h'] if near else S['hd']) for p in handp(w,aa,kind,.98,-1 if left else 1)]+[(tube([cf,w],[17,16],False),S['h'] if near else S['hd'])],lw=lw*.92)
        cf=polar(w,atan2(w[1]-e[1],w[0]-e[0])+pi,17);dn=(lambda v:(v[0]*8,v[1]*8))(rot((0,1),0));G.group([(tube([S_,e,cf],[21,17,16],cap=(1,0)),cl)],[(tube([add(S_,(-5,12)),add(e,(-3,11)),add(cf,(-2,9))],[12,9,8]),S['jd']),(tube([polar(cf,atan2(cf[1]-e[1],cf[0]-e[0])+pi,8+0)]+[polar(cf,atan2(cf[1]-e[1],cf[0]-e[0])+pi/2*0,0)],[17,17],False,(0,0)),S['g'])],root=[(S_[0]+(9 if left else -9),S_[1]+9,25)] if near else None)
        out['hl' if left else 'hr']=(w,aa);return w,aa
    nl=q['near']=='l'
    if not nl and not q.get('lf'): arm(S1,q['hl'],q['kl'],q['al'],q['bl'],False,'left',True)
    if nl and not q.get('rf'): arm(S2,q['hr'],q['kr'],q['ar'],q['br'],False,'right',False)
    leg(P1 if not nl else P2,q['fl' if not nl else 'fr'],q['dl' if not nl else 'dr'],False,'far');leg(P2 if not nl else P1,q['fr' if not nl else 'fl'],q['dr' if not nl else 'dl'],True,'near')
    # neck, then the jacket: shoulders like a hanger, a waist like a bottle, tails
    N=R(C,(0,-10));G.group([(tube([N,Hd],[17,15]),S['s'])],[(tube([add(N,(-12,4)),add(Hd,(-12,20))],[11,11]),S['sd'])]);b=q['bow'];cw=q['coat'];J=lambda x,y,*r:(R(C,(x+b*sin(pi*min(1,max(0,y/200.))),y)) if y<90 else R(P,(x,y-156-0)))+tuple(r)
    jk=blob([J(-20,-20,0),J(-60,-16),J(-94,2),J(-88,24),J(-54,60),J(-37,118),J(-48,186+0),(R(P,(-60-cw*16,46)))+(0,),(R(P,(-20-cw*6,52))),(R(P,(24-cw*4,50))),(R(P,(58-cw*10,44)))+(0,),J(46,186),J(37,118),J(54,60),J(88,24),J(94,2),J(60,-16),J(20,-20,0)])
    G.group([(jk,S['j'])],[(blob([J(-130,-40,0),J(-40,-20),J(-34,50),J(-12,120),(R(P,(-14,80)))+(0,),(R(P,(-120,80)))+(0,)]),S['jd']),(poly([J(-20,-26),J(20,-26),J(2,60)]),S['h']),(poly([J(-7,-20),J(7,-20),J(11,34),J(2,54),J(-6,34)]),S['k']),(tube([R(P,(-70,-28)),R(P,(70,-28))],[8,8],False),S['k']),(ell(*R(P,(6,-28)),12,10),S['g'])]+[(ell(*J(26,y),5.5,5.5),S['g']) for y in(44,78,112)]+[(blob([J(60,-10),J(88,4),J(80,20),J(56,6)]),S['jl'])])
    for sg in(-1,1): G.line([J(sg*20,-20),J(sg*13,20),J(3,58)],lw*.7,taper=(.8,.5))
    if q['bag']:
        G.line([J(-58,-8),J(-4,70),R(P,(48,20))],9.,S['k'],(1,1));bx=R(P,(58-cw*8,48));a=ax+.10-cw*.4;G.group([(move(rrect(-36,-34,72,66,10),*bx,a),'#8A5638')],[(move(rrect(-40,10,80,40,2),*bx,a),'#5E3632'),(move(rrect(-40,-40,80,40,2),*bx,a),'#A86C44'),(move(rrect(-7,-8,14,16,3),*bx,a),S['g'])],lw=lw*.9)
    if q.get('lf'): arm(S1,q['hl'],q['kl'],q['al'],q['bl'],True,'left',True)
    if q.get('rf'): arm(S2,q['hr'],q['kr'],q['ar'],q['br'],True,'right',False)
    kopf(G,q,S,lw)
    if not nl and not q.get('rf'): arm(S2,q['hr'],q['kr'],q['ar'],q['br'],True,'right',False)
    if nl and not q.get('lf'): arm(S1,q['hl'],q['kl'],q['al'],q['bl'],True,'left',True)
    over and over(G,out);c.restore();return out
def kopf(G,q,S,lw):
    c=G.c;yw,nd=q['yaw'],q['nod'];c.save();c.translate(*map(float,q['head']));c.rotate(math.degrees(q['tilt']));c.scale(1.16,1.16);lw=lw/1.1;X,Y=yw*17,nd*12;d=1 if yw>=0 else -1
    G.group([(ell(-d*44+X*.2,-6+Y*.3,12,18,-.2*d),S['s'])],[(ell(-d*46+X*.2,-3,6,10),S['sd'])],lw=lw*.85)                   # the ear that's away from us
    hd=blob([(-44,-52,0),(-46,-10),(-36,30),(-18+X*.4,60),(2+X*.6,67),(22+X*.4,60),(37,30),(46,-10),(44,-52,0)]);bk_=q['backe'];sk=mixc(S['s'],'#E8573F',.55*q['rot']);G.group([(hd,sk)]+([(ell(X*.7+sg_*(26+12*bk_),26,10+24*bk_,8+20*bk_),sk) for sg_ in(-1,1)] if bk_>.05 else []),[(blob([(-70*d,-60,0),(-22*d+X*.4,-50),(-24*d+X*.4,10),(-2*d+X*.5,50),(4+X*.6,90,0),(-70*d,90,0)]),S['sd'])])
    # eyes: two eggs right under the peak
    for i,sg in enumerate((-1,1)):
        k=1-.20*max(0,sg*yw);ex,ey=X*1.25+sg*18.5*(1-.12*abs(yw)),-22+Y;a,b=18.5*k*q['eye'],22*q['eye'];E=ell(ex,ey,a,b);G.fill(E,'#FFFDF4' if not q['spook'] else '#F9F2A8')
        def in_():
            r=5.6*q['pr'];u,v=ex+q['px']*(a-r-1),ey+q['py']*(b-r-1);G.fill(ell(u,v,r,r*1.15),INK);L=q['lid'][i];lo=q['low']
            if L>-.9: g=q['ang']*sg*.6;yy=ey-b+L*2*b;G.fill(poly([(ex-40,ey-60),(ex+40,ey-60),(ex+40,yy-g*26),(ex-40,yy+g*26)]),mixc(S['s'],S['sd'],.55));G.line([(ex-a-4,yy+g*26*(a+4)/40),(ex+a+4,yy-g*26*(a+4)/40)],lw*.75,taper=(1,1))
            if lo>0: G.fill(blob([(ex-40,ey+b-lo*2*b,0),(ex,ey+b-lo*2*b-5),(ex+40,ey+b-lo*2*b,0),(ex+40,ey+50,0),(ex-40,ey+50,0)]),S['s']);G.line([(ex-a,ey+b-lo*2*b),(ex,ey+b-lo*2*b-5),(ex+a,ey+b-lo*2*b)],lw*.6,taper=(1,1))
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.62))
    # mouth, under the moustache
    mx,my=X*1.3+yw*4,50+Y*.7;m=q['mouth']
    if m=='zu': G.line([(mx-13,my),(mx,my+2),(mx+13,my-1)],lw*.7)
    elif m=='runter': G.line([(mx-15,my+6),(mx,my-2),(mx+15,my+6)],lw*.75)
    elif m=='smile': G.line([(mx-17,my-5),(mx,my+5),(mx+19,my-7)],lw*.75)
    elif m=='o': o=ell(mx,my+4,8,11);G.group([(o,'#4A1730')],lw=lw*.6)
    elif m in('schrei','zaehne'):
        J=q.get('jaw',1.);o=blob([(mx-22,my-8,0),(mx,my-11),(mx+23,my-9,0),(mx+20,my+14*J),(mx,my+24*J),(mx-19,my+14*J)]);G.group([(o,'#4A1730' if m=='schrei' else '#FFFDF4')],[(ell(mx,my+26*J,15,11),'#D95A62')] if m=='schrei' else [(tube([(mx-26,my+3),(mx+26,my+3)],[1.6,1.6],False),INK)]+[(tube([(mx+u,my-14),(mx+u,my+30)],[1.4,1.4],False),INK) for u in(-12,-2,8,17)],lw=lw*.6)
    # nose: goes ahead of him wherever he goes
    if q['bart']>.02:
        b_=q['bart'];L_=min(60+330*b_,max(40.,-q['head'][1]/1.16-76)) if q['head'][1]<-120 else 60+330*b_;bc,bd_=mixc(S['k'],'#DAD6E8',q['grau']),mixc('#120F22','#A8A2C4',q['grau']);sw=q.get('bsw',0.);w0=24+16*min(1,b_*2);G.group([(blob([(X-38*min(1,.5+b_),14+Y,0),(X-w0-8,60),(X-w0-10*b_+sw*.4,60+L_*.45),(X-20*b_+sw*.8,60+L_*.8),(X+4+sw,64+L_,0),(X+22*b_+sw*.8,60+L_*.78),(X+w0+10*b_+sw*.4,60+L_*.42),(X+w0+8,56),(X+38*min(1,.5+b_),14+Y,0),(X+14,40+Y),(X-14,40+Y)]),bc)],[(blob([(X-70,0,0),(X-20,60),(X-16+sw*.5,60+L_*.5),(X+sw,80+L_,0),(X-120,80+L_,0)]),bd_)]);[G.line([(X+k*9,70),(X+k*10+sw*.5,60+L_*.4),(X+k*5+sw*.8,60+L_*.7)],lw*.5,bd_,(.2,.2)) for k in(-1,0,1)]
    if abs(yw)<.22: G.group([(blob([(X*1.25-8,0+Y,0),(X*1.6-14,26+Y),(X*1.8-11,42+Y),(X*1.8,47+Y),(X*1.8+11,42+Y),(X*1.6+14,26+Y),(X*1.25+8,0+Y,0)]),mixc(S['s'],'#E77A66',.32 if not q['spook'] else 0.))],[(ell(X*1.8-7,42+Y,13,9),S['sd'])],root=[(X*1.25,0+Y,11)],lw=lw*.85)
    else:
        n=1-abs(yw);tip=(X+yw*58,16+Y*1.5+n*16);G.group([(blob([(X*1.25-9*d-1*n,2+Y,0),(X*1.25-11*d-4*n,14+Y),(X*1.25-3*d,25+Y+n*8),((X*1.2+tip[0])/2,tip[1]+13),(tip[0]+4*d,tip[1]+8),(tip[0]+7*d,tip[1]-3),(tip[0]-6*d,tip[1]-10-4*n),(X*1.25+9*d+1*n,0+Y,0)]),mixc(S['s'],'#E77A66',.32 if not q['spook'] else 0.))],[(ell(tip[0]-10*d,tip[1]+12,26,8),S['sd'])],root=[(X*1.25,0+Y,11)],lw=lw*.85)
    st=q['stache']                                               # two strokes of a brush, they say how he is
    for sg in(-1,1): k=(1-.25*max(0,-sg*yw));G.line([(mx+sg*3,my-13),(mx+sg*22*k,my-8+3*st),(mx+sg*44*k,my-12-9*st),(mx+sg*52*k,my-25-12*st),(mx+sg*44*k,my-31-8*st)],9.,S['k'],(.9,.2))
    # the cap: taller than it has to be
    cx,cy,cr=q['cap'];c.save();c.translate(cx,cy-13);c.rotate(math.degrees(cr))
    top=blob([(-49,-54,0),(-50,-80),(-62,-108),(-50,-124),(0,-131),(52,-124),(64,-108),(50,-80),(49,-54,0)]);G.group([(top,S['j'])],[(blob([(-80,-50,0),(-34,-54),(-28,-90),(-40,-140,0),(-90,-140,0)]),S['jd']),(tube([(-60,-64),(60,-64)],[11,11],False),S['k']),(ell(X*.9,-92,13,14),S['g']),(ell(X*.9+2,-89,7,8),S['gd'])])
    pk=blob([(-50+X*.5,-56,0),(-20+X,-60),(22+X,-60),(50+X*.5,-56,0),(56+X*1.5,-44),(26+X*1.8,-37),(X*1.8,-35),(-28+X*1.6,-37),(-56+X*1.2,-44)]);G.group([(pk,S['k'])],[(blob([(6+X,-56),(40+X,-54),(48+X*1.2,-46),(20+X*1.4,-46)]),'#5A5688')]);c.restore()
    for i,sg in enumerate((-1,1)):
        ex=X*1.25+sg*18*(1-.12*abs(yw));g=q['ang']*sg;G.line([(ex-17,-47+Y+g*12-q['brow'][i]),(ex,-51+Y-q['brow'][i]),(ex+17,-47+Y-g*12-q['brow'][i])],9.,S['k'],(.7,.7))
    c.restore()
# ------------------------------------------------------------------ somebody without a ticket
NB,NBD,NBL='#5B3AA8','#3B2478','#8C68DC'
Z0=dict(at=(0.,0.),face=1,sq=1.,lean=0.,yaw=.3,lid=(0.,0.),low=0.,px=.3,py=0.,pr=1.,eye=1.,hem=0.,ears=0.,mouth=None,hl=None,hr=None,wob=0.,cheek=0.,ang=0.,backe=0.,rot=0.)
def nobody(c,q,lw=6.,t=0):
    q={**Z0,**q};G=Pic(c,lw);c.save();c.translate(*map(float,q['at']));c.scale(q['face'],1.);s=q['sq'];w=1/max(.12,s)**.62;le=q['lean'];X=lambda x,y,*r:(x*w+le*(-y/170.)**1.4*170 if y<0 else x*w,y*s)+tuple(r);h=q['hem'];wv=lambda i:5*sin(h*2*pi+i*1.7);e=q['ears'];yw=q['yaw'];wb=q['wob']
    hm=[X(74-i*24.7+wv(i)*.8,-3+(7 if i%2 else -7)*1.+wv(i+2)*.5) for i in range(7)]
    bd=blob([X(-74,-6),X(-68,-60),X(-60,-110),X(-62-10*e,-162-26*e,0),X(-34-4*e,-150-4*e),X(0,-154-2*wb),X(34+4*e,-150-4*e),X(62+10*e,-162-26*e,0),X(60,-110),X(68,-60),X(74,-6)]+hm[1:-1])
    for k,sg in(('hl',-1),('hr',1)):
        if q[k]: a=X(sg*56,-74);b=q[k];m=((a[0]+b[0])/2+sg*14,(a[1]+b[1])/2+18);G.group([(tube([a,m,b],[13,10,9]),NB if sg*yw<=0 or 1 else NBD),(ell(*b,13,12),NB)],[(tube([add(a,(0,8)),add(m,(0,8)),add(b,(0,8))],[7,5,5]),NBD)]) if sg*q['face']<9 else None
    if q['backe']>.05: bd=[bd]+[ell(*X(yw*20+sg*50,-66),18+24*q['backe'],14+20*q['backe']) for sg in(-1,1)]
    G.group([(b_,mixc(NB,'#D0408A',.5*q['rot'])) for b_ in(bd if isinstance(bd,list) else [bd])],[(blob([X(-110,10,0),X(-110,-190,0),X(-46,-150),X(-40,-70),X(-10,-24),X(60,-10),X(90,10,0)]),NBD),(blob([X(48,-132),X(56,-100),X(60,-66),X(52,-80),X(46,-108)]),NBL)])
    for i,sg in enumerate((-1,1)):
        k=1-.16*max(0,sg*yw);x,y=X(yw*20+sg*25*(1-.1*abs(yw)),-98);a,b=20*k*q['eye'],25*q['eye']*min(1.25,max(.12,s**.6));E=ell(x,y,a,b);G.fill(E,'#F9F2A8')
        def in_():
            r=8.5*q['pr'];u,v=x+q['px']*(a-r*.9),y+q['py']*(b-r*.9);G.fill(ell(u,v,r,r*1.25),INK);G.fill(ell(u+3,v-5,2.6,2.6),'#FFFFFF');L=q['lid'][i]
            if L>0 or q['ang']: g_=q['ang']*sg;yy=y-b+L*2*b;G.fill(poly([(x-50,y-90),(x+50,y-90),(x+50,yy-g_*50),(x-50,yy+g_*50)]),mixc(NB,NBD,.35));G.line([(x-a-6,yy+g_*(a+6)),(x+a+6,yy-g_*(a+6))],lw*.8,taper=(1,1))
            lo=q['low'];lo>0 and (G.fill(blob([(x-40,y+b-lo*2*b,0),(x,y+b-lo*2*b-7),(x+40,y+b-lo*2*b,0),(x+40,y+60,0),(x-40,y+60,0)]),NB),G.line([(x-a,y+b-lo*2*b),(x,y+b-lo*2*b-6),(x+a,y+b-lo*2*b)],lw*.7,taper=(1,1)))
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.62))
    x,y=X(yw*24,-62);m=q['mouth']
    if m=='smile': G.line([(x-12,y-2),(x,y+5),(x+13,y-4)],lw*.75)
    elif m=='wob': G.line([(x-14,y+2),(x-5,y-3),(x+4,y+3),(x+14,y-2)],lw*.7)
    elif m=='o': G.group([(ell(x,y+2,7,9),'#2A1550')],lw=lw*.6)
    elif m=='maul': o=blob([(x-46,y-14,0),(x,y-4),(x+46,y-14,0),(x+38,y+24),(x,y+40),(x-38,y+24)]);G.group([(o,'#2A1550')],[(poly([(x-46+i*15.4,y-20),(x-46+i*15.4+15.4,y-20),(x-46+i*15.4+7.7,y+8+4*(i%2))]),'#FFFDF4') for i in range(6)]+[(poly([(x-34+i*14,y+46),(x-34+i*14+14,y+46),(x-34+i*14+7,y+16)]),'#FFFDF4') for i in range(5)],lw=lw*.8)
    elif m=='grins': G.group([(blob([(x-24,y-8,0),(x,y-3),(x+25,y-10,0),(x+14,y+9),(x,y+13),(x-14,y+9)]),'#FFFDF4')],[(tube([(x+u,y-14),(x+u,y+20)],[1.3,1.3],False),INK) for u in(-10,0,10)],lw=lw*.6)
    c.restore()
# ------------------------------------------------------------------ asleep, a ticket in her hand
OM=dict(m='#2F8F8A',md='#1C6370',s='#F2C6A8',sd='#D0957F',h='#E8E4F2',hd='#B4AED0')
def oma(c,q,lw=6.,t=0):
    """she sits. (0,0) is the seat under her"""
    q={**dict(at=(0.,0.),face=1,sq=1.,nod=0.,lid=(1.,1.),px=0.,arm=0.,mouth='zu',hut=True,cap=(0.,0.,0.),ticket=True,lean=0.,punched=False,h=None,ha=None,kind='griff',backe=0.,rot=0.,hop=0.,bend=-1),**q};G=Pic(c,lw);c.save();c.translate(*map(float,q['at']));c.scale(q['face'],q['sq']);n=q['nod']
    for sg in(-1,1): G.group([(shoe(64+sg*9,64-(8 if sg<0 else 0),.25,1,.62),'#6E2A3C')],lw=lw*.9);G.group([(tube([(34+sg*8,-14),(62+sg*8,2),(60+sg*9,44)],[15,13,10]),mixc(OM['s'],OM['sd'],.6 if sg<0 else 0))],lw=lw*.9)
    G.group([(blob([(-62,0,0),(-66,-60),(-48,-112),(0,-128),(46,-112),(66,-60),(84,-14),(80,6,0)]),OM['m'])],[(blob([(-90,20,0),(-90,-140,0),(-34,-120),(-34,-50),(0,-8),(90,-4),(90,20,0)]),OM['md']),(ell(18,-92,7,7),'#F4C04A')])
    bx=(24,-34);G.group([(tube([(-8,-62),(6,-104),(44,-104),(56,-62)],[4,4,4,4]),'#7A3048')],lw=lw*.7);G.group([(blob([(-34,-62,0),(82,-62,0),(92,8,0),(-42,8,0)]),'#B4506A')],[(poly([(-60,-20),(100,-20),(100,20),(-60,20)]),'#7A3048'),(ell(24,-60,10,8),'#F4C04A')])
    c.save();c.translate(8+n*10,-128+n*10-q['hop']);c.rotate(n*16);sk=mixc(OM['s'],'#E8573F',.5*q['rot']);G.group([(tube([(0,-10),(0,20+q['hop'])],[20,22]),sk),(ell(0,-44,48,46),sk)]+([(ell(26,-16,16+20*q['backe'],12+17*q['backe']),sk)] if q['backe']>.05 else []),[(blob([(-70,20,0),(-70,-100,0),(-24,-90),(-28,-40),(-6,-6),(30,8,0)]),OM['sd']),(ell(30,-28,10,7),'#EE9A8C')])
    hr=[(ell(-40,-62,24,26),OM['h']),(ell(-12,-86,30,20),OM['h']),(ell(20,-86,24,16),OM['h']),(ell(-46,-34,16,18),OM['h'])];G.group(hr,[(ell(-52,-44,20,38),OM['hd'])])
    for i,x in enumerate((8,38)):
        if q['lid'][i]>=.95: G.line([(x-10,-46),(x,-40),(x+10,-46)],lw*.8)
        else: E=ell(x,-46,11,13);G.fill(E,'#FFFDF4');G.clip(E,lambda:(G.fill(ell(x+q['px']*5,-45,4.4,5),INK),G.fill(poly([(x-20,-80),(x+20,-80),(x+20,-59+26*q['lid'][i]),(x-20,-59+26*q['lid'][i])]),OM['sd'])));c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.6))
    for x in(8,38): c.drawPath(ell(x,-44,17,16),skia.Paint(AntiAlias=True,Color=col('#F4C04A'),Style=skia.Paint.kStroke_Style,StrokeWidth=4.4))
    G.group([(ell(26,-28,9,8),'#E9A48C')],lw=lw*.7);m=q['mouth'];(G.line([(12,-10),(24,-6),(34,-11)] if m=='smile' else [(14,-8),(24,-11),(33,-8)],lw*.7) if m not in('o','hick') else G.group([(ell(28,-7,(7 if m=='o' else 11),(8 if m=='o' else 12)),'#7A2A40')],lw=lw*.6))
    if m=='schnarch': G.group([(ell(26,-8,6,5+3*sin(t*.13)),'#7A2A40')],lw=lw*.6)
    if q['hut']:
        x,y,r=q['cap'];c.save();c.translate(x,y);c.rotate(math.degrees(r));hut(G,lw);c.restore()
    c.restore();a=q['arm'];h=q['h'] or (lerp(66,118,a),lerp(-66,-120,a));e,w,_=ik((-6,-96),h,60,58,q['bend']);aa=atan2(w[1]-e[1],w[0]-e[0]) if q['ha'] is None else q['ha']
    if q['ticket']: ticket(G,polar(w,aa-.3,26),aa-.9,q['punched'],lw)
    G.group([(p,OM['s']) for p in handp(w,aa,q['kind'],.66)]+[(tube([(-6,-96),e,w],[19,16,13]),OM['m'])],[(tube([(-10,-84),add(e,(0,10)),add(w,(-8,9))],[10,8,7]),OM['md'])],root=[(-6,-92,21)]);c.restore()
def hut(G,lw,c1='#D9566B',c2='#9A3352'):
    G.group([(blob([(-36,-94,0),(-34,-130),(0,-142),(36,-130),(38,-94,0)]),c1),(ell(2,-94,60,11),c1)],[(blob([(-70,-80,0),(-14,-92),(-12,-150,0),(-70,-150,0)]),c2),(tube([(-38,-103),(40,-103)],[6,6],False),'#F4C04A')])
def ticket(G,p,a,holes=False,lw=5.):
    m=lambda z:move(z,p[0],p[1],a);G.group([(m(poly([(-13,-24),(13,-24),(13,24),(-13,24)])),'#FBE6A8')],[(m(rrect(-9,-18,18,5,1)),'#D98B4A'),(m(rrect(-9,-8,18,3,1)),'#C9B27A'),(m(rrect(-9,0,12,3,1)),'#C9B27A')]+([(m(ell(3,12,5,5)),'#3A2C4A')] if holes else []),lw=lw*.6)
# ------------------------------------------------------------------ what one can look like if one is nobody
def schirm(c,at,u=0.,rot_=0.,lw=6.,auge=0.,px=0.):
    """an umbrella. u: how far open. auge: how far its eyes are open"""
    G=Pic(c,lw);c.save();c.translate(*map(float,at));c.rotate(math.degrees(rot_));G.line([(0,0),(0,-150)],10.,'#2A1550',(1,1));G.group([(tube([(0,-4),(0,12),(-12,22),(-24,12)],[6,6,6,6]),'#F4C04A')],lw=lw*.8)
    r=lerp(24,150,u);yb=lerp(-52,-150,u);n=5;P=[(0,-250,0)]+[(r*sin(pi*.5*k/4),-250+(yb+250)*(1-cos(pi*.5*k/4))) for k in range(1,4)]+[(r,yb,0)]
    b=[]
    for i in range(n): x0=r-2*r*i/n;x1=r-2*r*(i+1)/n;b+=[((x0+x1)/2,yb-10*u-4),(x1,yb,0)]
    q=P+b+[(-p[0],p[1]) for p in P[3:0:-1]];cl=blob(q);G.group([(tube([(0,-262),(0,-240)],[4,4],False),'#F4C04A'),(cl,NB)],[(blob([(-200,-40,0),(-200,-270,0),(-r*.1,-250),(-r*.42,yb,0)]),NBD),(blob([(r*.1,-246),(r*.62,(yb-250)*.5),(r*.6,yb,0),(r*.38,yb,0),(r*.40,(yb-250)*.5)]),NBL,.7)])
    for i in range(1,n): x=r-2*r*i/n;G.line([(0,-248),(x*.8,(-250+yb)/2-10),(x,yb-3)],lw*.55,taper=(.3,.8))
    if auge>0:
        for i,sg in enumerate((-1,1)): x,y=sg*lerp(11,24,u),lerp(-150,-190,u);E=ell(x,y,lerp(10,18,u),lerp(15,22,u)*auge);G.fill(E,'#F9F2A8');G.clip(E,lambda:G.fill(ell(x+px*6,y,6.5,8),INK));c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.6))
    c.restore()
def koffer(c,at,u=0.,rot_=0.,lw=6.,auge=0.,px=0.,sq=1.):
    """a suitcase, u: how far open"""
    G=Pic(c,lw);c.save();c.translate(*map(float,at));c.rotate(math.degrees(rot_));c.scale(1/sq**.6,sq);c.save();c.rotate(0)
    if u>0: G.group([(poly([(-92,-60),(92,-60),(92,-60-40*u),(-92,-60-40*u)]),'#1E1038')],lw=lw)
    G.group([(rrect(-94,-66,188,66,10),NB)],[(rrect(-100,-24,200,40,2),NBD)]+[(rrect(x,-70,16,80,1),NBL) for x in(-70,54)]);c.save();c.translate(0,-66);c.rotate(0);c.translate(0,-46*u);G.group([(tube([(-26,-52+0),(-24,-70),(24,-70),(26,-52)],[6,6,6,6]),'#F4C04A')],lw=lw*.8);G.group([(rrect(-94,-56,188,56,10),NB)],[(rrect(-100,-60,60,70,2),NBD)]+[(rrect(x,-60,16,70,1),NBL) for x in(-70,54)]);c.restore()
    for sg in(-1,1): G.group([(rrect(sg*36-9,-78,18,22,4),'#F4C04A')],lw=lw*.7) if u<.1 else None
    if u>.3 and auge>0:
        for sg in(-1,1): x,y=sg*24,-60-20*u;E=ell(x,y,14,14*auge*u);G.fill(E,'#F9F2A8');G.clip(E,lambda:G.fill(ell(x+px*6,y,6,8),INK))
    c.restore();c.restore()
if __name__=='__main__':
    S=skia.Surface(2700,1700);c=S.getCanvas();c.clear(col('#5E6C9C'))
    V=[dict(),dict(yaw=1.,lid=(-1,-1),ang=0.,brow=(12,12),hr=(210,-330),br=1,kr='offen',ar=0.,mouth='o',tilt=.08,head=(26,-470)),dict(yaw=.2,pel=(-20,-190),chest=(34,-320),head=(70,-392),hl=(-40,-130),hr=(210,-250),br=1,kr='flach',ar=.1,fl=(-90,0,0),fr=(70,0,0),lid=(.3,.3),ang=.9,mouth='zaehne'),dict(yaw=-.6,near='l',set='lila',spook=1.,mouth='smile',hl=(-190,-440),bl=-1,kl='zeig',al=-1.9,punch=2,ar=-.4,hr=(150,-330),br=1)]
    for i,v in enumerate(V): c.save();c.translate(260+440*i,720);schaffner(c,v);c.restore()
    for i,v in enumerate([dict(),dict(yaw=0.,ears=1.,px=0,pr=.6,eye=1.15,mouth='o'),dict(sq=.45,lid=(.3,.3)),dict(yaw=.8,lean=.3,hr=(130,-150),hl=(-90,-40),mouth='smile',low=.3)]): c.save();c.translate(180+260*i,1100);nobody(c,v);c.restore()
    c.save();c.translate(1400,1040);c.scale(1.3,1.3);oma(c,dict(mouth='schnarch'));c.restore();c.save();c.translate(1800,1040);c.scale(1.3,1.3);oma(c,dict(lid=(.2,.2),arm=1.,punched=True,nod=.4));c.restore()
    schirm(c,(2050,620),0.,.1,auge=1.);schirm(c,(2350,620),1.,-.1,auge=1.,px=1.);koffer(c,(2200,1000));koffer(c,(2500,1000),1.,auge=1.)
    c.save();c.translate(300,1660);c.scale(2.6,2.6);c.translate(0,400);schaffner(c,V[0]);c.restore();c.save();c.translate(1000,1660);c.scale(2.6,2.6);c.translate(-20,390);schaffner(c,V[1]);c.restore();c.save();c.translate(1700,1660);c.scale(2.6,2.6);c.translate(-60,310);schaffner(c,V[2]);c.restore();c.save();c.translate(2400,1660);c.scale(2.6,2.6);c.translate(0,400);schaffner(c,V[3]);c.restore()
    cv2.imwrite('/tmp/bus.jpg',S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],[1,90])
