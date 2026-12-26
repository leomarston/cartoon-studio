"""dreh.py: heads that turn and faces that change. python3 dreh.py -> /tmp/dreh.jpg
Three drawings of the head (front, three quarters, side) made of the same points, so there are as many between them as one wants. A face is a handful of numbers, so one can go over into the next"""
import sys,os;sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),"../park")]
import mila as M_, schluck as S_
from haare import *
from schluck import *
zw=lambda A,B,u: [tuple(p+(q-p)*u for p,q in zip(a[:2],b[:2]))+tuple(a[2:]) for a,b in zip(A,B)]
def drei(K,u): return zw(K[0],K[1],u*2) if u<.5 else zw(K[1],K[2],u*2-1)
GES=([(-44,-62),(0,-78),(44,-62),(60,0),(44,50),(14,78),(-14,78),(-44,50),(-60,0)],[(-40,-60),(20,-76),(66,-44),(68,0),(56,42),(28,77),(2,80),(-34,48),(-52,0)],[(-26,-64),(24,-78),(58,-50),(60,-2),(56,40),(40,74),(14,78),(-26,48),(-40,0)])
KAP=([(-64,74,0),(-90,8),(-82,-64),(-4,-136,0),(44,-108),(84,-60),(90,8),(64,74),(0,94)],[(-86,70,0),(-104,4),(-92,-66),(-60,-126,0),(6,-116),(66,-86),(82,-30),(62,44),(10,88)],[(-98,66,0),(-120,-4),(-110,-76),(-88,-126,0),(-14,-120),(44,-98),(64,-54),(36,40),(-18,88)])
SAUM=([(0,90),(-52,62),(-70,4),(-54,-64),(0,-94),(54,-64),(70,4),(52,62),(0,90)],[(4,84),(-46,56),(-62,4),(-48,-62),(-4,-92),(50,-88),(78,-44),(76,10),(52,62)],[(10,86),(-16,56),(-26,4),(-16,-58),(6,-88),(30,-98),(46,-94),(58,-80),(63,-62)])
PONY=([(-56,-28,0),(-46,-72),(0,-93),(46,-72),(56,-28,0),(42,-46),(28,-18,0),(12,-46),(-2,-16,0),(-18,-46),(-32,-14,0),(-44,-42)],[(-46,-34,0),(-40,-74),(10,-92),(58,-76),(76,-34,0),(56,-46),(48,-22,0),(30,-48),(18,-18,0),(0,-46),(-14,-12,0),(-26,-42)],[(-16,4,0),(-16,-70),(24,-92),(56,-76),(68,-34,0),(58,-48),(52,-20,0),(42,-48),(32,-18,0),(20,-46),(8,-6,0),(-4,-38)])
# w h: eye. lid: how far down. sch: its slant. unt: the lower one. pup: pupil. bog: -1 a laughing arc, 1 a sleeping one. br: brow up or down, bs: its slant, mw: mouth half width, mc: corners, mo: how open, za: teeth, my: height, md: to one side
F0=dict(w=18,h=15,lid=.30,sch=.04,unt=0.,pup=.60,bog=1.,br=0,bs=0,mw=18,mc=2,mo=0,za=0,my=50,md=0)
F_=lambda **k:{**F0,**k}
FA=dict(ruhig=F0,wut=F_(w=19,h=15,lid=.42,sch=.30,unt=.12,br=12,bs=15,mw=25,mc=-5,mo=17,za=1,my=50),staun=F_(w=20,h=22,lid=-.06,sch=-.1,pup=.44,br=-18,bs=-2,mw=12,mc=0,mo=26,my=53),angst=F_(w=20,h=21,lid=-.02,sch=-.22,pup=.34,br=-13,bs=-14,mw=27,mc=-12,mo=17,za=1,my=50),
 weich=F_(w=19,h=17,lid=.24,sch=-.12,br=-6,bs=-6,mw=20,mc=8,my=49),grins=F_(w=18,h=14,lid=.36,sch=.04,unt=.2,br=2,bs=3,mw=27,mc=12,mo=14,za=1,my=46),froh=F_(w=18,h=15,lid=1.,bog=-1.,br=-9,bs=-2,mw=26,mc=13,mo=22,za=.5,my=44),zu=F_(lid=1.,bog=1.),
 keuch=F_(w=18,h=17,lid=.10,sch=-.10,pup=.5,br=-6,bs=-8,mw=13,mc=-2,mo=20,my=54),schrei=F_(w=20,h=22,lid=-.05,sch=-.2,pup=.32,br=-20,bs=-10,mw=23,mc=-3,mo=42,za=.4,my=44),presst=F_(w=18,h=12,lid=.86,sch=.2,unt=.5,br=11,bs=12,mw=20,mc=-6,mo=12,za=1,my=52),schief=F_(w=18,h=15,lid=.40,sch=.0,br=-4,bs=5,mw=18,mc=7,md=7,my=50),hmm=F_(w=18,h=16,lid=.22,sch=.1,br=-3,bs=8,mw=11,mc=-3,md=6,my=52))
def ges(g): return FA[g] if isinstance(g,str) else g
def misch(a,b,u): a,b=ges(a),ges(b);return {k:a[k]+(b[k]-a[k])*u for k in F0}
def verlauf(T,L,d=5):
    """[(frame, face)...]: from one to the next in d frames, not at once"""
    g=ges(L[0][1])
    for (a,x) in L[1:]:
        if T>=a: g=misch(g,x,EA['soft'](lin(a,a+d,T)))
    return g
def auge_d(G,x,y,q,f,px,py,sg,s1):
    """q: how much of it one sees. s1: which one"""
    w,h=f['w']*q,f['h'];z=f['lid']
    if z>.93: k=f['bog'];G.strich([(x-w*.95,y+2),(x,y+k*h*.46),(x+w*.95,y+2)],G.lw*1.8,spitz=(.4,.4));return
    a=s1;P=glatt([(x-w,y+h*(.10 if a<0 else -.10),0),(x-w*.45,y-h*.94),(x+w*.45,y-h*.94),(x+w,y-h*(.10 if a<0 else -.10),0),(x+w*.5,y+h*.84),(x-w*.5,y+h*.84)]);c=G.c;G.form([(P,'#FFFFFF')],lw=G.lw*.8,flach=1);c.save();c.clipPath(P,skia.ClipOp.kIntersect,True);r=h*f['pup'];X,Y=x+px*w*.46,y+py*h*.36
    G.f(ell(X,Y,r*.94*(.45+.55*q),r*1.08),IRIS);G.f(ell(X,Y,r*.50*(.45+.55*q),r*.62),G.ink);G.f(ell(X-r*.34*q,Y-r*.42,r*.25),'#FFFFFF');yy=y-h+2*h*max(0,z);d=w*f['sch']*1.3*sg
    if z>-.03: G.f(pfad([(x-w*1.4,y-h*2),(x+w*1.4,y-h*2),(x+w*1.4,yy-d),(x-w*1.4,yy+d)]),HAUTD)
    if f['unt']>.02: yu=y+h-2*h*f['unt']*.5;G.f(pfad([(x-w*1.4,y+h*2),(x+w*1.4,y+h*2),(x+w*1.4,yu-h*.1),(x-w*1.4,yu-h*.1)]),HAUT)
    c.restore();ob=lambda u,v:max(v,yy+u*d*-1);G.strich([(x-w*1.05,ob(-1,y+h*(.10 if a<0 else -.10))),(x-w*.4,ob(-.4,y-h*.94)),(x+w*.45,ob(.45,y-h*.94)),(x+w*1.05,ob(1,y-h*(.10 if a<0 else -.10)))],G.lw*2.,spitz=(.5,.5));f['unt']>.02 and G.strich([(x-w*.7,yu),(x,yu-h*.12),(x+w*.7,yu)],G.lw*.8,spitz=(.4,.4))
def kopf_d(G,x,y,a=0.,g='ruhig',px=.2,py=0.,s=1.,wind=0.,t=0,kap=1,hinten=0,u=.5,nick=0.,blink=1,zit=0.,**_):
    """u: -1 left side, 0 front, .5 three quarters, 1 right side. nick: down is more than 0"""
    if hinten: return KM(G,x,y,a,'ruhig',px,py,s,wind,t,kap,1)
    f=dict(ges(g))
    if blink and (t+23)%62<4 and f['lid']<.8: f['lid']=1.;f['bog']=1.
    c=G.c;c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);li=G.li
    if u<0: c.scale(-1,1);li=(-li[0],li[1]);px=-px;u=-u;wind=-wind
    u=min(1.,u);G=Zt(c,G.lw/s,li,G.tief,G.rand,G.ink,G.nacht);w=wind;psi=rad(26*u*2 if u<.5 else 26+(u*2-1)*50);R=60.;n_=nick*13
    K=drei(KAP,u);K[3]=(K[3][0]-34*w,K[3][1]-10*w-n_*.3,0);K=[(p[0],p[1]-n_*.35*(p[1]<0))+tuple(p[2:]) for p in K]
    if kap: G.form([(glatt(K),MA,MAD)],dk=[(schieb(glatt([(K[3][0],K[3][1]+16),(K[1][0]+4,-40),(K[1][0]+4,60),(-60,90),(-64+20*u,0)]),-70*max(0.,1-u*2.2),0),MAD)] if li[0]>0 else [])
    P=drei(GES,u);nx=(R+17-6*max(0.,u-.5)*2)*sin(psi);NP=glatt([(nx-22,-12+n_),(nx+2,8+n_),(nx+4,20+n_,0),(nx-22,30+n_)]);seit=EA['soft'](lin(.62,.9,u))
    G.form([(glatt(P),HAUT,HAUTD)]+([(NP,HAUT,HAUT)] if seit>.05 else []),dk=[(glatt([(-70,-90),(80,-94),(74,-36+n_*.4),(20,-26+n_*.4),(-10,-34+n_*.4),(-24+10*u,10),(-22+16*u,60),(10,90),(-70,80)]),HAUTD)] if kap else [])
    for sg in(-1,1):                                               # both eyes sit on the same ball
        w_=psi+sg*rad(28);q=cos(w_)
        if q<.26: continue
        X=R*sin(w_)+zit*sin(t*3.1);auge_d(G,X,1+n_-1.5*abs(sg*0),.32+.68*q,f,px,py,-sg,sg)
        k=.35+.65*q;b=f['br'];d=f['bs'];iy,oy=-25+b+n_*.9+d*.55,-25+b+n_*.9-d*.55;I,O=(X-sg*19*k,iy),(X+sg*24*k,oy+4);G.strich([I,(X+sg*2*k,(iy+oy)/2-6),O],G.lw*2.5,HAARD,(.9,.4))
    if seit<.6: G.strich([(nx*.92-3*(u<.2),8+n_),(nx+2+4*(u<.1)*0,24+n_),(nx-9,28+n_)] if u>.12 else [(-7,25+n_),(0,28+n_),(7,25+n_)],G.lw*.95)
    # the mouth
    if u>.55: c.save();c.clipPath(oder([glatt(P),NP]),skia.ClipOp.kIntersect,True)
    mx=(R-5)*sin(psi)+f['md']*cos(psi);m=f['mw']*(.36+.64*cos(psi));my=f['my']+n_*1.1;mc=f['mc'];mo=f['mo'];L,Q=(mx-m,my-mc*.6),(mx+m,my-mc*.6-(1.5 if u>.2 else 0));ma=mx+m*.06
    if mo<3: G.strich([L,(ma,my+mc*.55),Q],G.lw*1.25,spitz=(.5,.5))
    else:
        o_=my+mc*.45-mo*.12;p=glatt([(*L,0),(mx-m*.5,o_-1.5),(mx+m*.5,o_-1.5),(*Q,0),(mx+m*.62,my+mo*.66),(mx,my+mo),(mx-m*.62,my+mo*.66)]) if m>15 else glatt([(mx-m,my+mo*.36),(mx-m*.4,my-mo*.06),(mx+m*.5,my-mo*.04),(mx+m,my+mo*.36),(mx+m*.5,my+mo*.92),(mx-m*.4,my+mo*.94)]);G.form([(p,'#4A1C34')],lw=G.lw*.95,flach=1);c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);za=f['za']
        if za<.95: G.f(ell(mx,my+mo*1.02,m*.62,mo*.34),'#C9587A')
        if za>.02:
            h_=mo*(1.2 if za>.95 else za*.62)+mo*.2;G.f(pfad([(mx-m*1.2,o_-20),(mx+m*1.2,o_-20),(mx+m*1.2,o_+h_),(mx-m*1.2,o_+h_)]),'#F6EEE0')
            if za>.95: z_=zit*2.4*(1 if t%4<2 else -1);G.strich([(mx-m*1.1,my+mo*.42-mc*.3),(mx,my+mo*.48+z_),(mx+m*1.1,my+mo*.42-mc*.3)],G.lw*.75);[G.strich([(mx+m*k,my-mo*.5),(mx+m*k,my+mo*1.2)],G.lw*.55) for k in(-.5,-.02,.46)]
        c.restore()
    if u>.55: c.restore()
    G.form([(glatt([(p[0],p[1]+n_*.45*(p[1]>-60))+tuple(p[2:]) for p in drei(PONY,u)]),HAAR,HAARD)],dk=[(glatt([(-60,-100),(90,-110),(80,-62),(20,-67),(-54,-42)]),HAARD)] if kap else [])
    if kap: P=[tuple(p) for p in bogen(drei(SAUM,u),8)];G.strich(P,G.lw*5.2,MA if li[0]<0 else mix(MA,MAD,min(1.,u*2.2)),(1,.9 if u<.3 else .5));G.strich(P,G.lw*.9)
    c.restore()
KM=M_.kopf_m if M_.kopf_m.__name__=='kopf_m' else KM;M_.kopf_m=kopf_d
# ------------------------------------------------------------------ the small one, with more to say
def augen_k(G,x,y,w,h,g,zu=0.,sg=1,px=0,py=0):
    if g=='weg': return
    if g=='froh': schein(G.c,x,y,w*2,'#F2E48A',.25);G.strich([(x-w,y+h*.35),(x,y-h*.5),(x+w,y+h*.35)],G.lw*2.4,'#F9F2B0');return
    if g=='schreck':
        zt=1-zu;G.f(ell(x,y,w*1.15,h*1.12*zt),'#F9F2B0');schein(G.c,x,y,w*2.4,'#F2E48A',.3);G.f(ell(x,y,w*.9,h*.88*zt),'#FFFFFF');G.f(ell(x+px*w*.55,y+py*h*.5,w*.20,h*.22*zt),'#130E2A');return
    if g=='kneif': G.strich([(x-sg*w*.8,y-h*.5),(x+sg*w*.5,y),(x-sg*w*.8,y+h*.5)],G.lw*2.2,'#F9F2B0');return
    AS(G,x,y,w,h,g,zu,sg)
    if g=='rund' and (px or py) and zu<.7: G.f(ell(x+px*w*.4,y+py*h*.4,w*.30,h*.34*(1-zu)),'#130E2A')
AS=S_.auge_s if S_.auge_s.__name__=='auge_s' else AS
def _as(G,x,y,w,h,g='boes',zu=0.,sg=1,cl='#F9F2B0',px=0,py=0): augen_k(G,x,y,w,h,g,zu,sg,px or BL[0],py or BL[1])
BL=[0,0]                                                           # where the big one looks
S_.auge_s=_as
def kl(c,x,y,s,g='rund',mund='o',t=0,rot=0.,sq=1.,arme=None,fuss=((-26,-8),(28,-8)),lw=3.2,fl=0,px=0,py=0,zu=0.,ohr=0.,schatten_=1,zit=0.,an=0.):
    """ohr: ears blown back"""
    if (t+31)%58<4 and g in('rund',): zu=.85
    c.save();c.translate(x+zit*4*sin(t*2.6),y);schatten_ and c.drawOval(skia.Rect.MakeLTRB(-66*s,-9*s,66*s,9*s),skia.Paint(AntiAlias=True,Color=col('#05050F',.5)));c.translate(0,-66*s);c.rotate(rot);c.translate(0,66*s);fl and c.scale(-1,1);b=1/math.sqrt(sq);c.scale(s*b,s*sq);G=Zt(c,lw/s,(-.5*(-1 if fl else 1),-.86),.26,(5,RI));q=1+.03*sin(t*.2)
    [G.form([(ell(u,v,20,11),SK,SKD)],lw=G.lw*.6) for u,v in fuss];o=ohr;G.form([(glatt([(0,-4),(-52,-14),(-66,-60*q),(-50,-108*q),(-40-30*o,-140*q+14*o,0),(-18,-120*q),(16,-120*q),(40-26*o,-142*q+4*o,0),(50,-106*q),(66,-58*q),(52,-14)]),SK,SKD)],lw=G.lw*.6);an>.05 and bauch(G,[(-28,-16),(-32,-40),(0,-54),(32,-40),(28,-16),(0,-8)],an,t,1)
    [augen_k(G,u,-78*q,18,20 if g in('rund','schreck') else 14,g,zu,sg,px,py) for u,sg in((-24,1),(24,-1))]
    if mund=='o': G.form([(ell(px*4,-48,6,7),'#3A0F2E')],lw=0,flach=1)
    elif mund in('froh','lach'): k=1. if mund=='froh' else 1.5+.4*sin(t*1.1);G.form([(glatt([(-18*k**.5,-55,0),(0,-51),(18*k**.5,-55,0),(0,-51+14*k)]),'#7A2A4E')],lw=0,flach=1);G.f(pfad([(-7,-53),(-1,-45),(5,-53)]),ZA)
    elif mund=='rah': G.form([(glatt([(-24,-52,0),(0,-58),(24,-52,0),(22,-28),(0,-16),(-22,-28)]),'#3A0F2E')],lw=0,flach=1);[G.f(pfad([(u-5,-55),(u,-43),(u+6,-55)]),ZA) for u in(-13,0,13)];G.f(ell(0,-20,11,7),'#C9587A')
    elif mund=='wein': G.strich([(-14,-44),(-7,-50),(0,-45),(8,-50),(14,-44)],G.lw,RI)
    elif mund=='zu': G.strich([(-9,-48),(0,-45),(9,-48)],G.lw*1.1,RI)
    for P in arme or ([(-56,-50),(-74,-34),(-66,-16)],[(56,-50),(74,-34),(66,-16)]): G.form([(schlauch(P,[12,11,10]),SK,SKD)],lw=G.lw*.6)
    c.restore()
# ------------------------------------------------------------------ the big one: more ways to stand, all made of the same points
def pose(rum=S0['rum'],aug=S0['aug'],ob=S0['mund'][0],un=S0['mund'][1],al=S0['vorn'][0][0],ar=S0['hinten'][0][0],hl='stuetz',hr='stuetz',al_=90,ar_=90,b1=S0['beine'][0],b2=S0['beine'][1],rl=(66,70,62,46),rr=(62,66,58,44),zahn=(9,22,8,18),bau=S0['bau'],vv=0):
    return dict(rum=rum,aug=aug,ob=ob,un=un,al=al,ar=ar,hl=hl,hr=hr,al_=al_,ar_=ar_,b1=b1,b2=b2,rl=rl,rr=rr,zahn=zahn,bau=bau,vv=vv)
def zwi(A,B,u):
    """the drawings between two poses"""
    if u<=0: return A
    if u>=1: return B
    def m(a,b):
        if isinstance(a,(int,float)) and isinstance(b,(int,float)): return a+(b-a)*u
        if isinstance(a,(list,tuple)) and isinstance(b,(list,tuple)) and len(a)==len(b): return [m(p,q) for p,q in zip(a,b)]
        return a if u<.5 else b
    return {k:m(A[k],B[k]) for k in A}
def gross(c,x,y,s,D,g='rund',t=0,lw=3.4,fl=0,an=0.,zit=0.,px=0.,py=0.,zu=0.,vor=None,li=(-.5,-.86),rand=(9,RI),bob=0.,**k):
    """draws a pose"""
    BL[:]=[px*(-1 if fl else 1),py];R=lambda P,i:[(p[0]+zit*3*sin(t*2.9+i),p[1])+tuple(p[2:]) for p in P];hoehe=max(abs(a[1]-b[1]) for a,b in zip(D['ob'],D['un']));L=([R(D['al'],0),list(D['rl']),D['hl'],D['al_'],1.2,1]);Q=([R(D['ar'],2),list(D['rr']),D['hr'],D['ar_'],1.15,-1]);z=D['zahn'];rum=R([tuple(p) for p in D['rum']],1)
    E=dict(rum=rum,aug=[tuple(a) for a in D['aug']],bau=D['bau'] if an>.02 else None,mund=(R(D['ob'],1),R(D['un'],1)) if hoehe>7 else None,zahn=((int(round(z[0])),z[1]),(int(round(z[2])),z[3])),beine=[[tuple(p) for p in D['b1']],[tuple(p) for p in D['b2']]],hinten=[Q] if not D['vv'] else [],vorn=[L]+([Q] if D['vv'] else []))
    def v_(G):
        if hoehe<=7: G.strich([tuple(p[:2]) for p in R(D['ob'],1)],G.lw*1.5,RI)
        vor and vor(G)
    S_.schluck(c,x,y-bob*s,s,E,lw,fl,t,an,li,rand,g,vor=v_,zu=zu,**k);BL[:]=[0,0]
W0=pose()
# afraid: long and thin, hugging itself
ANG=pose(rum=[(-90,-40),(-120,-150),(-140,-300),(-160,-450),(-150,-620),(-86,-716),(-84,-770,0),(-20,-730),(34,-730),(98,-776,0),(100,-716),(162,-620),(172,-450),(150,-300),(130,-150),(100,-40),(0,-10)],aug=[(-60,-590,46,58),(66,-590,46,58)],ob=[(-90,-470),(-44,-486),(6,-490),(56,-486),(104,-470)],un=[(-90,-440),(-44,-430),(6,-428),(56,-430),(104,-440)],al=[(-140,-430),(-230,-330),(-120,-270),(70,-330)],ar=[(150,-430),(240,-320),(130,-240),(-60,-290)],hl='faust',hr='faust',al_=-20,ar_=200,b1=[(-50,-80),(-20,-60),(-40,-36)],b2=[(60,-80),(24,-60),(40,-36)],rl=(56,58,52,44),rr=(54,56,50,42),zahn=(7,30,7,30),vv=1)
# in the air, everything out
SPR=pose(rum=[(-130,-90),(-190,-180),(-236,-300),(-260,-430),(-210,-560),(-110,-640),(-120,-730,0),(-30,-660),(40,-664),(120,-740,0),(120,-640),(220,-560),(270,-430),(246,-300),(200,-180),(140,-90),(0,-60)],aug=[(-70,-540,54,62),(86,-540,54,62)],ob=[(-120,-420),(-60,-450),(10,-458),(80,-450),(140,-420)],un=[(-120,-420),(-80,-330),(10,-296),(100,-330),(140,-420)],al=[(-226,-460),(-370,-520),(-430,-640),(-440,-760)],ar=[(230,-460),(380,-520),(440,-640),(450,-760)],hl='offen',hr='offen',al_=-100,ar_=-80,b1=[(-110,-120),(-230,-140),(-290,-60)],b2=[(120,-120),(240,-150),(310,-80)],zahn=(8,30,7,26))
# looking for something that was on its head just now
KOPF=pose(rum=[(-120,-40),(-180,-150),(-220,-300),(-236,-450),(-186,-590),(-96,-660),(-70,-730,0),(-24,-672),(40,-670),(92,-736,0),(112,-654),(206,-586),(252,-450),(232,-300),(200,-150),(140,-40),(0,-10)],aug=[(-70,-530,46,52),(80,-530,46,52)],ob=[(-60,-420),(-30,-428),(4,-430),(40,-428),(70,-420)],un=[(-60,-410),(-30,-388),(4,-380),(40,-388),(70,-410)],al=[(-216,-450),(-370,-500),(-330,-700),(-90,-744)],ar=[(214,-490),(330,-390),(350,-230),(330,-90)],hl='stuetz',al_=14,zahn=(5,16,0,10))
# paws over its eyes
AUGZU=pose(rum=ANG['rum'],aug=[(-60,-590,46,50),(66,-590,46,50)],ob=[(-70,-450),(-34,-462),(6,-464),(46,-462),(84,-450)],un=[(-70,-432),(-34,-424),(6,-422),(46,-424),(84,-432)],al=[(-140,-430),(-280,-400),(-260,-560),(-116,-600)],ar=[(150,-430),(290,-400),(270,-560),(128,-600)],hl='stuetz',hr='stuetz',al_=8,ar_=172,b1=ANG['b1'],b2=ANG['b2'],rl=(56,58,52,44),rr=(54,56,50,42),zahn=(6,18,6,18),vv=1)
# sitting, with its hands on its knees
SITZ=pose(rum=[(-180,-20),(-240,-120),(-262,-250),(-260,-390),(-200,-510),(-96,-580),(-70,-650,0),(-24,-592),(40,-592),(96,-656,0),(112,-580),(214,-510),(270,-390),(266,-250),(240,-120),(180,-20),(0,0)],aug=[(-70,-450,46,44),(80,-450,46,44)],ob=[(-110,-356),(-50,-336),(8,-330),(66,-336),(126,-356)],un=[(-110,-356),(-60,-306),(8,-292),(76,-306),(126,-356)],al=[(-236,-380),(-350,-300),(-330,-160),(-220,-80)],ar=[(240,-380),(350,-300),(330,-160),(230,-80)],al_=40,ar_=130,hl='stuetz',hr='stuetz',b1=[(-140,-40),(-190,30),(-180,96)],b2=[(140,-40),(190,30),(180,96)],bau=None,vv=1)
def gang(i,n=8):
    """walking upright, to the right: eight drawings"""
    f=2*pi*(i%n)/n;h=-22*abs(sin(f));d=30*sin(f);q=lambda P,k=0.:[(p[0]+18*(-p[1]/600.)+d*.16*(p[1]<-560),p[1]*.95-62+h+k)+tuple(p[2:]) for p in P];b=lambda a:[(20+30*sin(a),-116+h),(20+70*sin(a)+16,-66-18*max(0,cos(a))),(20+120*sin(a),-36-52*max(0,cos(a)))]
    return pose(rum=q(S0['rum']),aug=[(X+34,Y*.95-62+h,w*(1. if k else .92),46) for k,(X,Y,w,_) in enumerate(S0['aug'])],ob=q([(p[0]+34,p[1]) for p in S0['mund'][0]]),un=q([(p[0]+34,p[1]) for p in S0['mund'][1]]),al=[(-190,-480+h),(-250+60*sin(f),-370+h),(-250+130*sin(f),-250+h),(-230+190*sin(f),-150+h-30*abs(sin(f)))],ar=[(210,-490+h),(270-60*sin(f),-380+h),(290-130*sin(f),-260+h),(290-190*sin(f),-160+h-30*abs(sin(f)))],al_=90-40*sin(f),ar_=90+40*sin(f),hl='faust',hr='faust',b1=b(f),b2=b(f+pi),bau=None)
if __name__=='__main__':
    def f(c):
        c.drawPaint(skia.Paint(Color=col('#1A2350')));G=Zt(c,3.4)
        for i in range(9): kopf_d(G,120+i*210,170,0,'ruhig',px=-.2+.1*i,u=-1+i*.25,s=1.05,blink=0)
        for i,g in enumerate(FA): kopf_d(G,110+(i%12)*156,440,0,g,u=.5,s=.86,blink=0)
        for i in range(12): kopf_d(G,110+i*156,650,0,misch('angst','wut',i/11.),u=-.7+1.4*i/11.,s=.86,blink=0,px=-.6+.1*i)
        for i,(g,m,k) in enumerate((('rund','o',{}),('rund','zu',dict(rot=16,px=.4,py=-.6)),('schreck','o',dict(sq=1.2)),('kneif','wein',dict(ohr=1.)),('boes','rah',dict(arme=([(-56,-50),(-84,-76),(-80,-108)],[(56,-50),(84,-76),(80,-108)]))),('froh','lach',dict(rot=-14)),('froh','froh',{}),('trau','wein',{}))): kl(c,140+i*230,1040,1.5,g,m,t=3,**k)
    def h(c):
        c.drawPaint(skia.Paint(Color=col('#1A2350')))
        for i,(P,g,k) in enumerate(((W0,'boes',{}),(ANG,'schreck',dict(px=.7)),(SPR,'schreck',{}),(KOPF,'rund',{}),(AUGZU,'zu',{}),(SITZ,'froh',{}))): gross(c,190+i*312,520,.42,P,g,3,**k)
        for i in range(8): gross(c,140+i*236,1040,.40,gang(i),'rund',i,px=.6)
    cv2.imwrite('/tmp/dreh.jpg',np.vstack([bild(f),bild(h)])[...,::-1])
