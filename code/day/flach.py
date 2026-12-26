"""flach.py: how this series is drawn. No outlines at all: one colour ends where the next begins. What's in the shade is lavender, what's in the sun is nearly white.
S: 1 in the sun, 0 in the shade. h: how hot it is, 0..1. python3 flach.py -> /tmp/flach.jpg"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../bus'))
from show import *
LAV='#7A5FC8';TIN='#2B1C50';CR='#FFF3D6'
def U(f,a,b,t): return EASE[f](lin(a,b,t))
EASE.setdefault('in',lambda u:u*u*u)
def mal(a,b): A=[int(a.lstrip('#')[i:i+2],16) for i in(0,2,4)];B=[int(b.lstrip('#')[i:i+2],16) for i in(0,2,4)];return '#%02x%02x%02x'%tuple(int(p*q/255) for p,q in zip(A,B))
class Fl(Pic):
    """no ink. S below .5: in the shade. tint: a colour that lies over everything (the heat, the night, the snow), k: how much"""
    def __init__(s,c,S=1.,tint=None,k=0.): super().__init__(c,0.,(0,0),TIN);s.S,s.tint,s.k=S,tint,k;s.m={}
    def f(s,cl):
        if cl not in s.m:
            q=cl
            if s.S<1: q=mixc(cl,mixc(mal(cl,'#C6B8F8'),LAV,.24),1-s.S)
            if s.k>0: q=mixc(q,s.tint[1:],s.k) if s.tint[0]=='+' else mixc(q,mal(q,s.tint),s.k)
            s.m[cl]=q
        return s.m[cl]
    def group(s,parts,shade=(),lw=None,root=None,ink=None): super().group([(p,s.f(q)) for p,q in parts],[(q[0],s.f(q[1]))+tuple(q[2:]) for q in shade],0.)
    def fill(s,p,cl,a=1.,hell=False): s.c.drawPath(p,s.pt(cl if hell else s.f(cl),a))
    def line(s,P,w=4.,cl=None,taper=(.9,.9),a=1.,sm=True): super().line(P,w,s.f(cl or TIN),taper,a,sm)
def zwei(c,szene,M,innen=0.):
    """szene(S) once in the sun, and once more where M (a path) lies, in the shade"""
    szene(1.);c.save();c.clipPath(M,True);szene(innen);c.restore()
# ------------------------------------------------------------------ the ice cream. it's the clock
SO=(('#FF7FA8','#E04A84'),('#7FE3C0','#3FB79C'),('#FFF0C2','#F2C878'))                        # strawberry at the bottom, mint, vanilla on top
def eis(G,x,y,a=0.,s=1.,k=3.,t=0,rinnt=0.,schnee=0.):
    """the point of the cone is at (x,y). k: how many scoops are left, 3..0. rinnt: how much it runs"""
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s)
    KU=[('#FFFFFF','#BFD4F4')] if schnee>0 else SO
    for i,(cl,cd) in enumerate(KU):
        u=clamp(k-i) if schnee<=0 else schnee
        if u<=.02: continue
        y0=-62-i*34;r=30*(.55+.45*u);h=r*(.35+.65*u);G.group([(ell(0,y0-h*.45,r,h),cl),(blob([(-r-3,y0+2),(-r*.6,y0+12+4*sin(i)),(-r*.1,y0+5),(r*.4,y0+13),(r+3,y0+2),(r*.5,y0-8),(-r*.5,y0-8)]),cl)],[(blob([(-r*1.5,y0+30,0),(-r*1.5,y0-h*1.8,0),(-r*.45,y0-h*1.6),(-r*.3,y0-h*.2),(r*.6,y0+4),(r*1.4,y0+2),(r*1.4,y0+30,0)]),cd),(ell(r*.35,y0-h*.8,r*.2,h*.16),'#FFFFFF')])
    G.group([(poly([(-27,-62),(27,-62),(0,0)]),'#F2A84A')],[(poly([(-40,-70),(-6,-70),(-2,0),(-30,0)]),'#C96F2E')]+[(poly([(-40+i*16,-66),(-36+i*16,-66),(4+i*16,0),(0+i*16,0)]),'#D9842E') for i in range(5)])
    G.group([(poly([(-30,-68),(30,-68),(27,-54),(-27,-54)]),'#FFC670')],[(poly([(-40,-80),(-10,-80),(-10,-40),(-40,-40)]),'#D9842E')])
    if rinnt>0:
        cl=KU[min(len(KU)-1,max(0,int(math.ceil(k))-1))][0]
        for j,x0 in enumerate((-17,3,16)):
            l=rinnt*(18+22*((t*.06+j*.37)%1.));G.group([(tube([(x0,-60),(x0*(1-l/80),-58+l)],[6,4.4]),cl)])
            p=((t+j*9)%22)/22.;p>.35 and G.fill(ell(x0*.5,-20+150*(p-.35)**2*2.2,4.6,6.6),cl,1.)
    c.restore()
# ------------------------------------------------------------------ she
SK,SKD='#F2AE7E','#D07A62';HA_,HAD='#43287A','#2E1A5A';KL,KLD='#F22E4E','#B01850';BR='#17BFB4'
P0=dict(pel=(0.,-108.),chest=(0.,-172.),head=(2.,-262.),tilt=0.,yaw=.5,nod=0.,hl=(-54.,-108.),hr=(56.,-108.),kl='faust',kr='faust',al=None,ar=None,bl=1,br=-1,fl=(-20.,0.,0.),fr=(22.,0.,0.),dl=1,dr=1,lid=(0.,0.),px=.3,py=0.,pr=1.,eye=1.,ang=0.,brow=0.,mouth='zu',J=1.,sq=1.,brille=0.,haar=(0.,0.),rock=0.,eis=None,zunge=0.,near='r',rot=0.,spieg=None,dy=0.)
def pip(c,q,t=0,S=1.,tint=None,tk=0.,over=None):
    """she's eight. brille: 0 up in her hair, 1 in front of her eyes. eis: how much is left, or None. it sits in her right hand"""
    q={**P0,**q};G=Fl(c,S,tint,tk);c.save();c.translate(0,q['dy']);c.rotate(math.degrees(q['rot']));c.scale(1/max(.3,q['sq'])**.6,q['sq']);P,C,Hd=q['pel'],q['chest'],q['head'];ax=atan2(C[1]-P[1],C[0]-P[0])+pi/2;R=lambda o,p:add(o,rot(p,ax));out={}
    hx,hy=q['haar']
    def bein(h,F,d,near):
        an=add(F[:2],rot((-3*d,-12),F[2]));k,e,_=ik(h,an,52,52,-d,1.3);cl=SK if near else SKD;G.group([(tube([h,k,e],[13,10,8]),cl)],[(tube([add(h,(-9,0)),add(k,(-8,2)),add(e,(-7,0))],[8,6,5]),SKD)]);G.group([(move(blob([(-16*d,-4),(-14*d,-14),(6*d,-15),(30*d,-9),(36*d,-3),(30*d,1),(-12*d,1)]),*F),cl),(move(poly([(-18*d,-3),(38*d,-3),(38*d,4),(-18*d,4)]),*F),'#FFC72E' if near else '#D98A1E')],[(move(tube([(6*d,-15),(18*d,-4)],[3,3]),*F),'#FFC72E')])
    def arm(s,h,kind,a,bend,near,who):
        e,w,_=ik(s,h,48,46,bend,1.3);aa=atan2(w[1]-e[1],w[0]-e[0]) if a is None else a;cl=SK if near else mixc(SK,SKD,.7);hd=handp(w,aa,kind,.68,-1 if who=='hl' else 1)
        if who=='hr' and q['eis'] is not None: g=q.get('ea',0.);z=polar(w,aa,14);eis(G,z[0]+20*sin(-g)*0,z[1]+26,g,q.get('es',1.15),q['eis'],t,q.get('rinnt',0.),q.get('schnee',0.))
        G.group([(tube([s,e,w],[10.5,9,7.5]),cl)]+[(z,cl) for z in hd],[(tube([add(s,(-6,4)),add(e,(-5,4)),add(w,(-4,3))],[7,5,4]),SKD)] if near else ());out[who]=(w,aa)
    S1,S2=R(C,(-26,4)),R(C,(26,4));P1,P2=R(P,(-13,0)),R(P,(13,0));nl=q['near']=='l'
    a1,a2=((S1,'hl','kl','al','bl'),(S2,'hr','kr','ar','br')) if not nl else ((S2,'hr','kr','ar','br'),(S1,'hl','kl','al','bl'))
    # hair behind
    c.save();c.translate(*map(float,Hd));c.rotate(math.degrees(q['tilt']));G.group([(blob([(-74,-40),(-70,-86),(0,-104),(70,-86),(76,-40),(80+hx*.7,14+hy*.5),(70+hx,56+hy,0),(30+hx*.5,40),(-30+hx*.5,40),(-70+hx,56+hy,0),(-80+hx*.7,14+hy*.5)]),HAD)]);c.restore()
    arm(a1[0],q[a1[1]],q[a1[2]],q[a1[3]],q[a1[4]],False,a1[1]) if q.get('vor')!=a1[1] else None
    bein(P1 if not nl else P2,q['fl' if not nl else 'fr'],q['dl' if not nl else 'dr'],False);bein(P2 if not nl else P1,q['fr' if not nl else 'fl'],q['dr' if not nl else 'dl'],True)
    G.group([(tube([R(C,(0,4)),add(Hd,(0,40))],[12,11]),SKD)])
    rk=q['rock'];D=[R(C,(-20,-12)),R(C,(20,-12))]+[R(P,(p,y)) for p,y in((34,-16),(62+rk*.6,34-abs(rk)*.1),(24+rk,40),(-18+rk,41),(-60+rk*.6,34-abs(rk)*.1),(-32,-16))];G.group([(blob([tuple(D[0])+(0,),tuple(D[1])+(0,),D[2],tuple(D[3])+(0,),D[4],D[5],tuple(D[6])+(0,),D[7]]),KL)],[(poly([R(C,(-70,-30)),R(C,(-8,-30)),R(P,(-6,-10)),R(P,(-16+rk*.7,60)),R(P,(-100,60))]),KLD)]+[(ell(*R(P,(x+rk*y/60.,y-10)),5.5,5.5),CR) for x,y in((-34,30),(-8,34),(18,28),(42,34),(-20,2),(8,0),(28,4),(-4,-32),(16,-34),(-16,-54),(6,-60))]);G.group([(tube([S1,R(C,(-14,-14))],[5,5]),KL),(tube([S2,R(C,(14,-14))],[5,5]),KL)])
    over and over(G,out)
    pip_kopf(G,q,t)
    if q.get('vor')==a1[1]: arm(a1[0],q[a1[1]],q[a1[2]],q[a1[3]],q[a1[4]],True,a1[1])
    arm(a2[0],q[a2[1]],q[a2[2]],q[a2[3]],q[a2[4]],True,a2[1]);c.restore();return out
def pip_kopf(G,q,t=0):
    c=G.c;c.save();c.translate(*map(float,q['head']));c.rotate(math.degrees(q['tilt']));yw,nd=q['yaw'],q['nod'];X,Y=yw*24,nd*16;d=1 if yw>=0 else -1;hx,hy=q['haar']
    G.group([(blob([(-60,-34),(-62,8),(-44,44),(-10+X*.3,56),(14+X*.3,56),(44,44),(62,8),(60,-34),(0,-60)]),SK)],[(blob([(-100*d,-80,0),(-30*d+X*.4,-80,0),(-40*d+X*.4,0),(-14*d+X*.5,36),(-6*d+X*.5,90,0),(-100*d,90,0)]),SKD)])
    G.fill(ell(X*1.1-36,22+Y,11,7),'#FF7A6E',.65);G.fill(ell(X*1.1+36,22+Y,11,7),'#FF7A6E',.65)
    for i,sg in enumerate((-1,1)):
        k=1-.26*max(0,sg*yw);x,y=X*1.25+sg*25*(1-.1*abs(yw)),-4+Y;a,b=16*k*q['eye'],20*q['eye'];an=q['ang']*sg;l=q['lid'][i]
        if l>=.95: G.line([(x-a,y+2),(x,y+(8 if q.get('froh') else -4)*-1),(x+a,y+2)] if q.get('froh') else [(x-a,y),(x,y+6),(x+a,y)],6.,TIN,(.6,.6))
        else:
            E=ell(x,y,a,b);G.fill(E,'#FFFDF4');r=10*q['pr'];u,v=x+q['px']*(a-6),y+q['py']*(b-9);G.clip(E,lambda:(G.fill(ell(u,v,r*.9,r*1.15),TIN),G.fill(ell(u+3,v-4,3.2,3.4),'#FFFDF4'),l>-.8 and G.fill(poly([(x-60,y-90),(x+60,y-90),(x+60,y-b+l*2*b-an*22),(x-60,y-b+l*2*b+an*22)]),SKD)))
        br=q['brow'];G.line([(x-14,y-b-9-br+an*14),(x,y-b-14-br),(x+14,y-b-9-br-an*14)],7.,HAD,(.7,.7),sm=False)
    G.fill(ell(X*1.55+2*d,16+Y,6,4.4),mixc(SK,SKD,.75))
    mx,my=X*1.15,36+Y*.8;m=q['mouth'];J=q['J'];MD='#7A1238'
    if m=='zu': G.line([(mx-9,my),(mx+9,my)],5.,TIN,(.6,.6),sm=False)
    elif m=='smile': G.line([(mx-14,my-5),(mx-4,my+3),(mx+6,my+3),(mx+15,my-6)],5.4,TIN,(.5,.5))
    elif m=='traurig': G.line([(mx-13,my+6),(mx-3,my-2),(mx+5,my-2),(mx+14,my+6)],5.4,TIN,(.5,.5))
    elif m=='schief': G.line([(mx-11,my+3),(mx+2,my+1),(mx+14,my-6)],5.4,TIN,(.5,.5),sm=False)
    elif m=='o': G.fill(ell(mx+1,my+1,7*J,9*J),MD)
    elif m=='zaehne': G.group([(poly([(mx-17,my-6),(mx+18,my-7),(mx+15,my+7),(mx-13,my+7)]),'#FFFDF4')],[(poly([(mx-30,my-.6),(mx+30,my-.6),(mx+30,my+1),(mx-30,my+1)]),TIN)]+[(poly([(mx+u,my-20),(mx+u+1.6,my-20),(mx+u+1.6,my+20),(mx+u,my+20)]),TIN) for u in(-8,1,10)])
    elif m=='grins': G.group([(blob([(mx-20,my-9,0),(mx+21,my-10,0),(mx+13,my+9),(mx,my+12),(mx-12,my+8)]),'#FFFDF4')])
    else: G.group([(blob([(mx-17,my-9,0),(mx+18,my-10,0),(mx+15,my+9*J),(mx+1,my+17*J),(mx-13,my+9*J)]),MD)],[(ell(mx+1,my+17*J,12,8*J),'#FF7A8E'),(poly([(mx-17,my-14),(mx+18,my-14),(mx+16,my-4),(mx-14,my-4)]),'#FFFDF4')])
    if q['zunge']>0: z=q['zunge'];G.group([(tube([(mx+2,my+4),(mx+(8+10*z)*d,my+4+10*z),(mx+(12+26*z)*d,my+2+12*z)],[8,9,8.5]),'#FF7A8E')],[(tube([(mx+4,my+4),(mx+(12+20*z)*d,my+3+11*z)],[1.6,1.6]),'#D9486A')])
    # the fringe, and the glasses on top of it or in front of her eyes
    G.group([(blob([(-70,-14,0),(-74,-60),(-44,-98),(0,-106),(44,-98),(74,-60),(70,-14,0),(48+X*.4,-30,0),(20+X*.7,-24,0),(-8+X*.7,-32,0),(-38+X*.4,-24,0)]),HA_)],[(blob([(-120,10,0),(-120,-120,0),(-34,-110),(-46,-60),(-40,10,0)]),HAD),(tube([(10+X*.4,-88),(36+X*.3,-76),(52+X*.2,-54)],[4,6,3]),'#7A58C0')])
    b=q['brille'];by=lerp(-70,-6+Y,b)-10*sin(pi*b);bx=X*(1.0+.2*b)
    G.line([(-66,by-6),(bx,by-4),(66,by-6)],7.,BR,(1,1),sm=False)
    for sg in(-1,1):
        k=1-.18*max(0,sg*yw);x=bx+sg*27*(1-.08*abs(yw));E=ell(x,by,27*k,25);G.fill(E,BR);E2=ell(x,by,21*k,19);G.fill(E2,'#2B1C50');G.clip(E2,lambda:(G.fill(poly([(x-24,by+24),(x-6,by-26),(x+4,by-26),(x-12,by+24)]),'#5A46A0'),q['spieg'] and q['spieg'](c,x,by,20*k)))
    c.restore()
class Sie:
    """keys as always. eyes first, then the head, the hands last. hair, skirt and what she carries come after her"""
    VO=dict(lid=2.,px=2.5,py=2.5,ang=2.,brow=2.,pr=2.,eye=2.,head=.8,tilt=.8,yaw=1.,nod=1.,hl=-1.2,hr=-1.2,zunge=0.)
    def __init__(s,K,x=0.,y=0.,sc=1.,face=1,**base):
        B={**P0,**base};fz=lambda d:{k:(float(v) if isinstance(v,int) and not isinstance(v,bool) and k not in('dl','dr','bl','br','froh') else tuple(float(z) for z in v) if isinstance(v,(tuple,list)) and v and not isinstance(v[0],(tuple,list)) else v) for k,v in {**B,**d}.items()}
        w=lambda p:(lambda t:fz(p(t))) if callable(p) else fz(p);s.T=Ch(*[(k[0],w(k[1]))+tuple(k[2:]) for k in K]);cl=lambda v:v if callable(v) else (lambda t:v);s.x,s.y,s.f=cl(x),cl(y),cl(face);s.sc=sc;s.C={}
    def at(s,t):
        if t in s.C: return s.C[t]
        q=dict(s.T(t));S_={}
        for k,d in s.VO.items():
            if k in q and q[k] is not None: S_.setdefault(d,s.T(t+d));q[k]=S_[d].get(k,q[k])
        b=sin(2*pi*t/50.);q['chest']=(q['chest'][0],q['chest'][1]-1.2*b);q['head']=(q['head'][0],q['head'][1]-1.8*b);hx,hy=s.x(t)+q['head'][0]*s.f(t)*s.sc,s.y(t)+(q['head'][1]+q['dy'])*s.sc;p=s.C.get(t-1)
        if p is None: q['_p'],q['_h'],q['_v'],q['_r']=(hx,hy),(0.,0.),(0.,0.),(0.,0.)
        else:
            vx,vy=(hx-p['_p'][0])*s.f(t)/s.sc,(hy-p['_p'][1])/s.sc;tx,ty=max(-60.,min(60.,-vx*4.)),max(-46.,min(30.,-vy*3.2));ax,ay=p['_h'];ux,uy=p['_v'];ux=ux*.62+(tx-ax)*.24;uy=uy*.62+(ty-ay)*.24;rx,rv=p['_r'];rv=rv*.6+(max(-34.,min(34.,-vx*2.4))-rx)*.28;q['_p'],q['_h'],q['_v'],q['_r']=(hx,hy),(ax+ux,ay+uy),(ux,uy),(rx+rv,rv)
        q['haar']=(q['haar'][0]+q['_h'][0]+3*sin(t*.5)*min(1,abs(q['_v'][0])*.3),q['haar'][1]+q['_h'][1]);q['rock']=q['rock']+q['_r'][0];s.C[t]=q;return q
    def vor(s,t):
        for j in range(max(0,t-14),t): s.at(j)
        return s.at(t)
    def draw(s,c,t,S=1.,tint=None,tk=0.,over=None,**k):
        q={**s.vor(t),**k};q={a:b for a,b in q.items() if a[0]!='_'};c.save();c.translate(float(s.x(t)),float(s.y(t)));c.scale(float(s.sc*s.f(t)),float(s.sc));o=pip(c,q,t,S,tint,tk,over);c.restore();return o
    def welt(s,t,p): return s.x(t)+p[0]*s.sc*s.f(t),s.y(t)+(p[1]+s.at(t)['dy'])*s.sc
def lauf(t,per=10.,hoch=16.,D=58.,hin=0.,**k):
    """she runs. not even: one foot comes down harder than the other"""
    p=2*pi*t/per;p=p+.28*sin(p);f=lambda a:(D*cos(a),-max(0.,38*sin(a)),(-.9*max(0,sin(a))+.35*max(0,cos(a)))*1.);y=hoch*abs(sin(p))*(1. if sin(p)>0 else .62);s=sin(p);return {**dict(pel=(-2.,-104.-y),chest=(14.+hin,-166.-y),head=(30.+hin*1.4,-250.-y*1.15),tilt=.08+.05*s,fl=f(p),fr=f(p+pi),hl=(-10.+56*s,-140.-20*abs(s)-y),bl=1,kl='faust',sq=1.+.05*cos(2*p),yaw=.8,px=.6),**k}
# ------------------------------------------------------------------ the sun
def sonne(c,x,y,r=200.,t=0,**q):
    """he only wants to taste it. hl/hr: his hands, in the picture. zunge: (x,y) of its tip or None. blau: how cold his brain is"""
    q={**dict(px=0.,py=0.,lid=(.25,.25),ang=0.,brow=0.,mouth='smile',J=1.,hl=None,hr=None,zunge=None,blau=0.,pr=1.,eye=1.,tilt=0.,strahl=1.,traene=0.,finger=0,schw=0.,froh=0,al=None,ar=None),**q};b=q['blau'];M=lambda a,z:mixc(a,z,b);G=Fl(c);A,AD,AL,ST=M('#FFC61E','#BFE2FA'),M('#FF9A1A','#7FB2EA'),M('#FFE88A','#F2FBFF'),M('#FFDF6A','#D9EEFF')
    zi=(4*sin(t*2.9),3*cos(t*3.7)) if b>.4 else (0.,0.);c.save();c.translate(x+zi[0],y+zi[1]);c.rotate(math.degrees(q['tilt']))
    n=14
    for i in range(n): a=i*2*pi/n+t*.012;l=r*(1.42+.10*sin(t*.23+i*2.1))*q['strahl']+r*(1-q['strahl']);G.fill(poly([polar((0,0),a-.15,r*.98),polar((0,0),a,l),polar((0,0),a+.15,r*.98)]),ST if i%2 else AD)
    G.group([(ell(0,0,r,r),A)],[(ell(r*.24,-r*.18,r*.98,r*.98),A)] if 0 else [(poly([(-r*2,-r*2),(-r*2,r*2),(r*.7,r*2),(0,r*.72),(-r*.55,r*.25),(-r*.62,-r*.4),(-r*.1,-r*1.2)]),AD),(ell(r*.5,-r*.58,r*.16,r*.10,.6),AL)])
    k=r/200.;c.scale(k,k);X,Y=q['px']*26,q['py']*20
    if b>.2: [G.fill(poly([(u-12,-196+abs(u)*.5),(u+12,-196+abs(u)*.5),(u,-196+abs(u)*.5+l*b)]),'#FFFFFF') for u,l in((-110,60),(-60,40),(-10,70),(50,46),(100,64))]
    for sg in(-1,1): G.fill(ell(X*.6+sg*112,44+Y*.6,30,18),M('#FF6E3A','#8FB0F0'),.75)
    for i,sg in enumerate((-1,1)):
        ex,ey=X*.8+sg*56,-34+Y*.8;a_,b_=38*q['eye'],50*q['eye'];l=q['lid'][i];an=q['ang']*sg
        if l>=.95 or q['froh']: G.line([(ex-34,ey+12),(ex,ey-16),(ex+34,ey+12)] if q['froh'] else [(ex-34,ey),(ex,ey+14),(ex+34,ey)],13.,TIN,(.5,.5))
        else: E=ell(ex,ey,a_,b_);G.fill(E,'#FFFFFF');u,v=ex+q['px']*(a_-14),ey+q['py']*(b_-18);G.clip(E,lambda:(G.fill(ell(u,v,17*q['pr'],21*q['pr']),TIN),G.fill(ell(u+6,v-8,6,7),'#FFFFFF'),G.fill(poly([(ex-90,ey-160),(ex+90,ey-160),(ex+90,ey-b_+l*2*b_-an*36),(ex-90,ey-b_+l*2*b_+an*36)]),AD),q['traene']>0 and G.fill(ell(ex,ey+b_+10-26*q['traene'],a_,30),'#8FD8FF',.9)))
        br=q['brow'];G.line([(ex-30,ey-b_-14-br+an*26),(ex,ey-b_-26-br),(ex+30,ey-b_-14-br-an*26)],15.,M('#E8702E','#5A86D0'),(.6,.6),sm=False)
    mx,my=X,58+Y;m=q['mouth'];J=q['J'];MD='#8A1838'
    if q['zunge'] is None or m!='leck':
        if m=='smile': G.line([(mx-62,my-10),(mx-24,my+20),(mx+24,my+20),(mx+62,my-10)],13.,TIN,(.5,.5))
        elif m=='zu': G.line([(mx-26,my+6),(mx+26,my+6)],12.,TIN,(.6,.6),sm=False)
        elif m=='traurig': G.line([(mx-46,my+24),(mx-16,my+2),(mx+16,my+2),(mx+46,my+24)],13.,TIN,(.5,.5))
        elif m=='o': G.fill(ell(mx,my+16,22*J,28*J),MD)
        elif m=='zaehne': G.group([(blob([(mx-66,my-8),(mx,my-16),(mx+66,my-8),(mx+60,my+34),(mx,my+40),(mx-60,my+34)]),'#FFFFFF')],[(poly([(mx-90,my+10),(mx+90,my+10),(mx+90,my+14),(mx-90,my+14)]),'#8FA0C8')]+[(poly([(mx+u,my-40),(mx+u+4,my-40),(mx+u+4,my+60),(mx+u,my+60)]),'#8FA0C8') for u in(-44,-22,0,22,44)])
        else: G.group([(blob([(mx-66,my-14,0),(mx+66,my-14,0),(mx+50,my+34*J),(mx,my+58*J),(mx-50,my+34*J)]),MD)],[(ell(mx,my+62*J,44,32*J),'#FF6E82')])
    c.restore()
    if q['zunge'] is not None:                                   # from his mouth to wherever it wants to go
        o=(x+(q['px']*26)*k,y+(66+q['py']*20)*k);z=q['zunge'];G.group([(ell(o[0],o[1]+8*k,40*k,30*k),MD)]);d=hypot(z[0]-o[0],z[1]-o[1]);v=q.get('zb',(0,0));m1=((o[0]+z[0])/2+v[0],(o[1]+z[1])/2+d*.18+v[1]);T_=[(o[0],o[1]+10*k),m1,z];G.group([(tube(T_,[26*k,24*k,20*k]),'#FF6E82')],[(tube([(o[0],o[1]+10*k),m1,lin2(m1,z,.85)],[4*k,4*k,3*k]),'#D9385E')])
    for sg,h,an in((-1,q['hl'],q['al']),(1,q['hr'],q['ar'])):
        if h is None: continue
        s0=(x+sg*r*.86,y+r*.42);e,w,_=ik(s0,h,max(r*.7,.52*hypot(h[0]-s0[0],h[1]-s0[1])),max(r*.7,.52*hypot(h[0]-s0[0],h[1]-s0[1])),-sg,1.2);G.group([(tube([s0,e,w],[17*k,14*k,13*k]),AD)]);a=atan2(w[1]-e[1],w[0]-e[0]) if an is None else an;hk=2.6*k;G.group([(z,M('#FFDC5E','#DDF0FF')) for z in handp(w,a,q['finger'] or 'ruhe',hk,sg)],[(ell(w[0]-14*k,w[1]+18*k,30*k,20*k),A)])
    if q['traene']>.5: u=(t%26)/26.;[G.fill(ell(x+sg*56*k,y+(20+150*u)*k,11*k*(1-u),15*k*(1-u)),'#8FD8FF') for sg in(-1,1)]
lin2=lambda a,b,u:(lerp(a[0],b[0],u),lerp(a[1],b[1],u))
# ------------------------------------------------------------------ the moon. it works nights
def mond(c,x,y,r=120.,t=0,**q):
    """tag: 1 it's day and one can hardly see it. muetze: its nightcap swings. blase: how big the bubble is"""
    q={**dict(tag=0.,lid=(1.,1.),px=0.,py=0.,mouth='zu',J=1.,tilt=0.,cap=0.,blase=0.,hl=None,hr=None,zunge=None,sky='#5FC4EE',brow=0.,ang=0.,schal=0,pr=1.),**q};T=q['tag'];F=lambda cl:mixc(cl,q['sky'],T*.62);G=Fl(c);A,AD=F('#E9EDFB'),F('#A8B0DE');c.save();c.translate(x,y);c.rotate(math.degrees(q['tilt']));k=r/120.;c.scale(k,k)
    G.group([(ell(0,0,120,120),A)],[(poly([(-300,-300),(-300,300),(90,300),(20,90),(-50,40),(-66,-40),(-10,-140)]),AD)]+[(ell(u,v,a,a*.8),AD) for u,v,a in((64,50,20),(40,84,11),(86,6,9),(-20,-70,13))])
    for i,sg in enumerate((-1,1)):
        ex,ey=q['px']*10+sg*34,-10+q['py']*8;l=q['lid'][i];G.fill(ell(ex,ey+24,20,8),F('#8A92C8'),.6)
        if l>=.95: G.line([(ex-20,ey),(ex,ey+10),(ex+20,ey)],8.,F(TIN),(.5,.5))
        else: E=ell(ex,ey,22,27);G.fill(E,F('#FFFFFF'));u,v=ex+q['px']*10,ey+q['py']*11;G.clip(E,lambda:(G.fill(ell(u,v,9*q['pr'],11*q['pr']),F(TIN)),G.fill(poly([(ex-50,ey-90),(ex+50,ey-90),(ex+50,ey-27+l*54-q['ang']*sg*20),(ex-50,ey-27+l*54+q['ang']*sg*20)]),AD)))
        if q['brow'] or q['ang']: br=q['brow'];G.line([(ex-18,ey-34-br+q['ang']*sg*14),(ex+18,ey-34-br-q['ang']*sg*14)],8.,F('#7A84C0'),(.6,.6),sm=False)
    mx,my=q['px']*12,46;m=q['mouth'];J=q['J']
    if m=='zu': G.line([(mx-12,my),(mx+12,my)],7.,F(TIN),(.6,.6),sm=False)
    elif m=='smile': G.line([(mx-22,my-4),(mx,my+8),(mx+22,my-4)],7.,F(TIN),(.5,.5))
    elif m=='o': G.fill(ell(mx,my+4,12*J,15*J),F('#5A2A5E'))
    elif m=='leck': G.group([(blob([(mx-22,my-6,0),(mx+22,my-6,0),(mx+14,my+12),(mx-14,my+12)]),'#5A2A5E')]);G.group([(blob([(mx-13,my+2),(mx+13,my+2),(mx+13,my+30),(mx,my+42),(mx-13,my+30)]),'#FF8A9E')])
    else: G.group([(blob([(mx-26,my-8,0),(mx+26,my-8,0),(mx+20,my+16*J),(mx,my+26*J),(mx-20,my+16*J)]),F('#5A2A5E'))])
    if q['blase']>0: u=q['blase'];G.fill(ell(mx+20+16*u,28-6*u,26*u,24*u),F('#FFFFFF'),.55);G.fill(ell(mx+12+14*u,18-12*u,6*u,5*u),F('#FFFFFF'))
    cp=q['cap'];tp=(-150-20*cp,-70+60*cp+6*sin(t*.1));G.group([(blob([(-96,-72,0),(-60,-128),(0,-150),(56,-128),(92,-76,0),(0,-104)]),F('#3E6FE0')),(blob([(-84,-92),(-50,-140),(-110,-150+20*cp),tuple(tp)+(0,),(-126,-104+20*cp)]),F('#3E6FE0'))],[(poly([(-200,-200),(-60,-200),(-70,-80),(-200,0)]),F('#2A4AB0'))]+[(poly([(u,-200),(u+14,-200),(u+4,-60),(u-10,-60)]),F('#8FB0FF')) for u in(-44,0,44)]);G.group([(ell(tp[0],tp[1]+6,17,17),F('#FFFFFF'))]);G.group([(blob([(-104,-66),(0,-102),(100,-70),(98,-54),(0,-84),(-102,-48)]),F('#FFFFFF'))])
    if q['schal']: G.group([(blob([(-90,70),(0,112),(90,70),(98,94),(0,138),(-98,94)]),'#F22E4E')],[(poly([(i*34-90,40),(i*34-76,40),(i*34-76,160),(i*34-90,160)]),CR) for i in range(6)])
    c.restore()
    for sg,h in((-1,q['hl']),(1,q['hr'])):
        if h is not None: s0=(x+sg*r*.86,y+r*.4);e,w,_=ik(s0,h,max(r*.6,.52*hypot(h[0]-s0[0],h[1]-s0[1])),max(r*.6,.52*hypot(h[0]-s0[0],h[1]-s0[1])),-sg,1.2);G.group([(tube([s0,e,w],[12*k,10*k,9*k]),AD)]+[(z,A) for z in handp(w,atan2(w[1]-e[1],w[0]-e[0]),'ruhe',1.9*k,sg)])
if __name__=='__main__':
    def bg(c): G=Fl(c);G.fill(R4(0,0,1920,1080),'#5FC4EE');G.fill(R4(0,700,1920,400),'#FFE9B8')
    def a(c):
        bg(c)
        def sz(S):
            for i,q in enumerate((dict(eis=3.,hr=(50.,-190.),ar=-.6),dict(lauf(3),eis=2.4,hr=(70.,-190.),ar=-.5,rinnt=1.,brille=1.,mouth='zaehne'),dict(eis=3.,hr=(48.,-206.),ar=-1.2,zunge=.8,lid=(.4,.4),mouth='offen',yaw=.6),dict(yaw=0.,brille=1.,mouth='o',brow=10.,eis=1.4,hr=(70.,-150.),ar=-.6),dict(yaw=-.5,px=-.6,lid=(1.,1.),froh=1,mouth='offen'))): c.save();c.translate(200+i*230,960);c.scale(1.25,1.25);pip(c,q,3,S);c.restore()
        G=Fl(c,0.);M=poly([(540,0),(900,0),(700,1080),(340,1080)]);sz(1.);c.save();c.clipPath(M,True);G.fill(R4(0,0,1920,700),'#5FC4EE');G.fill(R4(0,700,1920,400),'#FFE9B8');sz(0.);c.restore();sonne(c,1560,330,190,3,px=-.6,py=.4,mouth='offen',hl=(1240,560),hr=(1800,620));sonne(c,1200,240,110,3,zunge=(1000,470),mouth='leck',px=-.7,lid=(.5,.5))
    def b(c):
        bg(c);sonne(c,260,260,180,2,blau=1.,mouth='zaehne',lid=(-.2,-.2),pr=.6,ang=-.5,brow=14,hl=(130,150),hr=(390,150));sonne(c,700,260,170,2,mouth='traurig',ang=-.6,brow=8,traene=1.,py=.5);sonne(c,1130,260,170,2,froh=1,mouth='smile');mond(c,1500,240,120,3,tag=1.,blase=1.);mond(c,1770,240,110,3,lid=(-.1,-.1),mouth='offen',brow=12.,cap=.6);mond(c,1500,620,120,3,lid=(.6,.6),mouth='o',cap=.2,hr=(1660,700));mond(c,1780,620,110,3,lid=(.2,.2),mouth='leck',schal=1)
        G=Fl(c);[eis(G,140+i*150,900,0.,2.,k,i*7,r_,sn) for i,(k,r_,sn) in enumerate(((3.,0,0),(2.5,1,0),(1.6,1,0),(.8,1,0),(.3,.6,0),(0,0,0),(1,0,1.)))]
    cv2.imwrite('/tmp/flach.jpg',np.vstack([cv2.resize(np.ascontiguousarray(board(f)),(1440,810),interpolation=cv2.INTER_AREA) for f in(a,b)]))
