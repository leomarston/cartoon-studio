"""figur2.py: whole bodies, drawn like the close-ups. voll(): Lennon from head to shoes in any pose. mann4(): the man with the hot dogs, with legs, hands and a face that works"""
from leben import *
import leben,kid
def glied2(b,S,E,H,w,c,cs,band=None,schuh_=0,saum=None,linie=1.,kante=.42):
    """upper and lower part of a limb as one outline (the same way the sleeves are made). band: (from, to, colour, dark colour) on the upper part"""
    A,K,Z=[np.array(p,float) for p in(S,E,H)];nn=lambda v:np.array([-v[1],v[0]])/(np.linalg.norm(v)+1e-6);n1,n2=nn(K-A),nn(Z-K);cr=(K-A)[0]*(Z-K)[1]-(K-A)[1]*(Z-K)[0];s=-1 if cr>0 else 1;m=n1+n2;m=m/(np.linalg.norm(m)+1e-6) if np.linalg.norm(m)>.2 else (K-A)/np.linalg.norm(K-A)*s;u1,u2=(K-A)/(np.linalg.norm(K-A)+1e-6),(Z-K)/(np.linalg.norm(Z-K)+1e-6);q=lambda p:(float(p[0]),float(p[1]));_pf=lambda P:seg(P,True)
    O=_pf([q(A-u1*w[0]*.7),q(A-u1*w[0]*.45+n1*w[0]*.8),q(A+n1*w[0]),q((A+K)/2+n1*(w[0]+w[1])*.52),(*q(K+n1*w[1]),1),(*q(K+u1*w[1]*.3),1),(*q(K-n1*w[1]),1),q((A+K)/2-n1*(w[0]+w[1])*.52),q(A-n1*w[0]),q(A-u1*w[0]*.45-n1*w[0]*.8)]);U=_pf([(*q(K+n2*w[1]),1),q((K+Z)/2+n2*(w[1]*.55+w[2]*.52)),(*q(Z+n2*w[2]*1.05),1),(*q(Z-n2*w[2]*1.05),1),q((K+Z)/2-n2*(w[1]*.55+w[2]*.52)),(*q(K-n2*w[1]),1),(*q(K-u2*w[1]*.3),1)])
    bend=abs(cr)/(np.linalg.norm(K-A)*np.linalg.norm(Z-K)+1e-6);T=_pf([(*q(K+s*n1*w[1]*.98),1),(*q(K+s*m*w[1]*(1.02+kante*bend)),1),(*q(K+s*n2*w[1]*.98),1),(*q(K),1)]);g=skia.Op(skia.Op(O,U,skia.PathOp.kUnion_PathOp),T,skia.PathOp.kUnion_PathOp);pa=lambda c_:skia.Paint(Color=col(c_),AntiAlias=True)
    b.c.drawPath(g,pa(c));b.c.save();b.c.clipPath(g,skia.ClipOp.kIntersect,True);l=lambda p,o:p+np.array([o*.62,o*.78]);B=None
    if band: L1=np.linalg.norm(K-A);p0,p1=A+u1*L1*band[0],A+u1*L1*band[1];b.c.save();b.c.clipPath(O,skia.ClipOp.kIntersect,True);B=_pf([(*q(p),1) for p in(p0+n1*140,p0-n1*140,p1-n1*140,p1+n1*140)]);b.c.drawPath(B,pa(band[2]));b.c.restore()
    def dunkel(X,Y,wa,b0=None):
        d=(Y-X)/(np.linalg.norm(Y-X)+1e-6);k=wa*.30;sh=_pf([(*q(l(X-d*wa,k)),1),q(l((X+Y)/2,k*1.25)),(*q(l(Y+d*wa*.4,k)),1),(*q(l(Y+d*wa*.4,wa*5)),1),(*q(l(X-d*wa,wa*5)),1)]);b.c.drawPath(sh,pa(cs))
        if b0 is not None: b.c.save();b.c.clipPath(b0,skia.ClipOp.kIntersect,True);b.c.drawPath(sh,pa(band[3]));b.c.restore()
    b.c.save();b.c.clipPath(O,skia.ClipOp.kIntersect,True);dunkel(A,K,w[0]*.9,B);b.c.restore();b.c.save();b.c.clipPath(U,skia.ClipOp.kIntersect,True);b.c.drawPath(U,pa(c));dunkel(K,Z,w[1]*.85);b.c.restore()
    if band:
        b.c.save();b.c.clipPath(O,skia.ClipOp.kIntersect,True);b.c.clipPath(U,skia.ClipOp.kDifference,True);[b.line([q(p+n1*140),q(p-n1*140)],.95*linie,ends=(1,1)) for p in(p0,p1)];b.c.restore()
    b.c.restore();b.c.drawPath(g,skia.Paint(Color=col(b.ink),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=b.lw*linie/b.k,StrokeJoin=skia.Paint.kMiter_Join,StrokeMiter=3))
    i=K-s*m*w[1]*(.92-.1*bend);bend>.25 and b.line([q(i),q(i+s*m*w[1]*.55+u2*w[1]*.12),q(i+s*m*w[1]*1.05+u2*w[1]*.1)],linie,ends=(.9,.15));b.line([q(K+s*n2*w[1]*.6+u2*w[1]*.8),q(K+s*n2*w[1]*.15+u2*w[1]*1.05)],.8*linie)
    v=u2;z_=nn(v)
    if saum: h_,c1,c2=saum;b.fill([(*q(Z-z_*w[2]*1.14-v*h_*.2),1),(*q(Z+z_*w[2]*1.14-v*h_*.2),1),(*q(Z+z_*w[2]*1.10+v*h_*.8),1),(*q(Z-z_*w[2]*1.10+v*h_*.8),1)],c1,linie,sh=[([(*q(l(Z-v*60,w[2]*.1)),1),(*q(l(Z+v*90,w[2]*.1)),1),(*q(l(Z+v*90,240)),1),(*q(l(Z-v*60,240)),1)],c2)]);Z=Z+v*h_*.7
    return Z,math.degrees(math.atan2(v[1],v[0]))+90
def schuh2(b,x,y,r,k=1.):
    """a high-top, seen from the side, sole on the ground at y"""
    b.push(x,y,k,r);b.fill([(34,-62,1),(42,-20),(46,14,1),(-96,16,1),(-106,-2),(-92,-20),(-58,-30),(-34,-62,1)],SCH,sh=[([(6,-80,1),(0,-24),(-10,30,1),(70,30,1),(70,-80,1)],WES)]);b.fill([(-112,8,1),(50,6,1),(50,30,1),(-104,32,1),(-114,22,1)],'#232838',sh=[([(-20,0,1),(-30,40,1),(60,40,1),(60,0,1)],'#141826')]);b.fill([(-54,-32,1),(-26,-50,1),(-2,8,1),(-40,9,1)],JA,.85);b.line([(-34,-58),(0,-52),(36,-56)],.8,ends=(1,1));b.line([(-66,-26),(-52,-12)],.7);b.line([(-76,-22),(-64,-8)],.7);b.pop()
def rumpf_v(b,w=-130.,glut=1.,tief=.86):
    """the open jacket, shirt, knob, collar. Origin: his hip, straight up is -y. 250 tall"""
    b.push(-556*tief,-506,1.,0,0,0,1.,1.);X=lambda P:[(p[0]*tief,p[1],*p[2:]) for p in P]
    f=lambda P,c,k=1.,sh=():b.fill(X(P),c,k,sh=[(X(q),z) for q,z in sh])
    f([(522,226,1),(520,258),(546,286,1),(574,258,1),(570,224,1)],SK,1.,[([(516,236,1),(576,226,1),(580,262,1),(530,262,1)],SKS)]);f([(518,258,1),(546,286),(578,256,1),(608,400,1),(606,524,1),(498,524,1),(502,400,1)],TE,1.,[([(570,250,1),(584,400,1),(580,530,1),(620,530,1),(620,250,1)],TES)]);b.line(X([(520,266),(547,296),(577,264)]),.7)
    for P in([(523,290,1),(532,296,1),(536,372,1),(526,374,1)],[(566,294,1),(575,288,1),(588,370,1),(578,374,1)]): f(P,'#4a5068',.7)
    b.push(556*tief,404,1.,0,0,0,tief,1.);regler(b,0,0,38,w,glut);b.pop()
    f([(524,248,1),(482,266),(446,294),(432,360),(430,440),(438,536,1),(470,544),(500,538,1),(504,430),(516,350),(536,302,1)],JA,1.,[([(530,290,1),(500,380,1),(486,548,1),(522,548,1),(544,300,1)],JAS),([(430,474,1),(478,464,1),(484,488,1),(430,506,1)],JAS)]);b.line(X([(470,320),(462,390),(466,440)]),.75)
    f([(572,246,1),(612,264),(650,294),(664,360),(664,440),(656,534,1),(628,542),(602,536,1),(606,424),(592,350),(562,302,1)],JA,1.,[([(626,270,1),(636,400,1),(626,550,1),(690,550,1),(690,280,1)],JAS)]);b.line(X([(588,316),(606,380),(612,460),(610,530)]),.75,ends=(.3,1))
    f([(526,242,1),(506,254,1),(498,284,1),(524,316,1),(546,288,1),(534,264,1)],WE,1.,[([(520,272,1),(518,300,1),(550,290,1),(538,262,1)],WES)]);f([(570,238,1),(594,252,1),(604,282,1),(578,314,1),(556,286,1),(566,262,1)],WE,1.,[([(586,244,1),(588,290,1),(574,318,1),(616,290,1),(606,240,1)],WES)]);b.pop()
def hand2(b,x,y,r,offen=0,sp=1):
    """the drawn hands of the close-ups, small"""
    b.push(x,y,.40,r+180,0,0,sp,1.);HAND['offen' if offen else 'faust'](b);b.pop()
def voll(b,p,x=0,y=0,k=1.,d=1,r=0.,w=-130.,lw=.8,kopf_={}):
    """pose as in figur.py: brust (hip to chest), kopf, na/fa arms (elbow, hand, turn, open), nb/fb legs (knee, foot, turn). Looks left; d=-1: right"""
    b0=b.lw;b.lw=b0*lw;b.push(x,y,k,0,0,0,d,1.);b.push(0,0,1.,r);bx,by=p['brust'];Ln=math.hypot(bx,by);U=np.array([bx,by])/Ln;S=np.array([-U[1],U[0]]);T=lambda a,c:tuple(U*a+S*c);wi=math.degrees(math.atan2(U[0],-U[1]))
    sf_,sn=T(206,-70),T(206,74);old=lambda s:np.array((bx*.86+(46 if s else -34),by*.86+(4 if s else 0)))
    def arm(n,s):
        e,h,hr,*o=p[n];o_=old(s);S0=np.array(sn if s else sf_);dl=S0-o_;E=np.array(e,float)+dl*.6;Hh=np.array(h,float)+dl*.15;return S0,E,Hh,hr,(o[0] if o else 0)
    S0,E,Hh,hr,o=arm('fa',0);Z,a=glied2(b,S0,E,Hh,(35,29,24),JAS,'#8a3a10',(.40,.66,WES,'#77798c'),saum=(17,WES,'#77798c'));hand2(b,*Z,a-180,o,-1)
    leg=lambda n,h0,c,cs,ww:(lambda kn,f,fr:(lambda q:(schuh2(b,f[0],f[1]+26,fr),))(glied2(b,h0,kn,(f[0],f[1]-14),ww,c,cs,kante=.25)))(*p[n][:3])
    leg('fb',(-24,2),HOS,'#1c2438',(46,38,34));leg('nb',(22,4),HO,HOS,(50,41,36))
    b.push(0,0,1.,wi);b.biege(beuge(p.get('bieg',-wi*.18),0.,40.,300));rumpf_v(b,w);b.entbiege();b.pop()
    nx,ny=T(262*Ln/235.,-6);K=dict(dict(art='l',m=3),**kopf_);K.pop('x',0);kr=p.get('kopf',0.);kopf3(b,**{**K,'x':nx,'y':ny+6,'k':.385,'r':kr+K.pop('r',0.)})
    S0,E,Hh,hr,o=arm('na',1);Z,a=glied2(b,S0,E,Hh,(37,31,25),JA,JAS,(.40,.66,WE,WES),saum=(18,WE,WES));b.oval(S0[0]-10*1,S0[1]+3,25,24,JA) if 0 else None;hand2(b,*Z,a-180,o,1);b.pop();b.pop();b.lw=b0
# ------------------------------------------------ the man with the hot dogs
HM,HMS='#d99a78','#a86a55';KI,KIS='#f3ecdc','#b9b4a8';SZ,SZS='#4f8f5e','#35663f';BA,BAS='#4a2f22','#2c1a14';HS,HSS='#4b4f63','#2f3346'
def m_kopf(b,x,y,k=1.,r=0.,yaw=0.,pit=0.,maul=0.,blick=(0,0),zu=0.,braue=0.,bz=0.):
    """origin: chin. maul 0..1. braue: + worried. bz: the moustache behind"""
    b.push(x,y,k,r);b.biege(dreh(yaw,pit,0.,-130.,130.,170.));j=maul*26
    b.fill([(94,-150,1),(120,-172),(138,-150),(130,-112),(104,-92,1)],HMS,sh=[([(112,-160,1),(118,-120,1),(150,-110,1),(150,-170,1)],'#8a5244')]);b.line([(104,-142),(120,-152),(122,-130),(110,-116)],.8)
    b.fill([(-104,-238,1),(-110,-170),(-104,-110),(-112,-60),(-92,-10+j*.6),(-46,20+j),(20,22+j),(74,-4+j*.6),(100,-60),(106,-120),(104,-238,1)],HM,1.05,sh=[([(62,-250,1),(72,-170,1),(58,-96,1),(66,-40,1),(30,10,1),(-20,60,1),(130,60,1),(130,-250,1)],HMS),([(-114,-250,1),(110,-250,1),(108,-206,1),(-20,-196,1),(-112,-204,1)],HMS)])
    b.fill([(-98,-52),(-60,-26,1),(20,-24,1),(84,-60,1),(78,-6+j*.6),(20,20+j,1),(-46,18+j,1),(-90,-12+j*.6)],'#b98a78',line=0,a=120)     # he shaved this morning. early
    b.fill([(98,-206,1),(104,-150,1),(92,-120,1),(80,-160,1),(82,-206,1)],BA,.8);b.fill([(-108,-204,1),(-98,-204,1),(-98,-160,1),(-110,-140,1)],BA,.8)
    if maul>.06: b.fill([(-66,-34,1),(28,-38,1),(22,-14+j),(-18,-2+j*1.15),(-54,-12+j)],'#3a1a1c',1.);b.clip([(-66,-34,1),(28,-38,1),(22,-14+j),(-18,-2+j*1.15),(-54,-12+j)]);b.fill([(-60,-36,1),(26,-40,1),(24,-24,1),(-58,-21,1)],'#f7f5ee',line=0);b.fill([(-44,4+j*.8),(-14,-10+j*.9),(16,2+j*.8),(0,24+j),(-34,24+j)],'#b0585a',line=0);b.end()
    else: b.line([(-40,-12),(-14,-8),(16,-14)],1.,ends=(.4,.4))
    for s_ in(-1,1):
        X=-22+s_*42;Y=-146;P=[(X+math.cos(t)*22,Y+math.sin(t)*25) for t in np.linspace(0,6.283,13)[:-1]];z_=min(1.,zu)
        if z_>.8: b.line([(X-24,Y+4),(X,Y+12),(X+24,Y+2)],1.6,ends=(.5,.5))
        else: b.fill(P,'#fbfaf4',.95);b.clip(P);b.oval(X-3+blick[0],Y+blick[1],9.5,10.5,'#1a120e');b.oval(X-6+blick[0],Y-4+blick[1],3,3,'#ffffff');b.fill([(X-30,Y-40,1),(X+30,Y-40,1),(X+30,Y-14+z_*26,1),(X-30,Y-12+z_*26,1)],HMS,.9);b.end()
        b.line([(X-20,Y+30),(X,Y+36),(X+18,Y+29)],.8);h_=(-braue*13 if s_*1<0 else -braue*3);h2=(-braue*3 if s_<0 else -braue*13);a_,c_=(h2,h_) if s_<0 else (h_,h2);b.fill([(X-32,Y-44+a_*(1 if s_<0 else .6),1),(X,Y-54+(a_+c_)/2),(X+30,Y-44+c_*(1 if s_>0 else .6),1),(X+28,Y-32+c_*(1 if s_>0 else .6),1),(X,Y-40+(a_+c_)/2),(X-30,Y-32+a_*(1 if s_<0 else .6),1)],BA,.7)
    b.fill([(-56,-106),(-46,-128),(-22,-134),(0,-124),(12,-102),(6,-82),(-20,-74),(-48,-82)],'#c4785e',1.,sh=[([(-8,-140,1),(2,-104,1),(-20,-70,1),(30,-70,1),(30,-140,1)],'#9c5847')]);b.line([(6,-96),(18,-92),(16,-78)],.8)
    b.fill([(-118+bz*.6,-32+j*.35,1),(-92,-62),(-56,-76),(-20,-74,1),(20,-80),(58,-68),(92-bz*.4,-40+j*.35,1),(56,-36),(20,-42),(-16,-50,1),(-50,-36),(-84,-28)],BA,1.05,sh=[([(-20,-50,1),(30,-60,1),(96,-40,1),(60,-20,1),(-90,-16,1),(-100,-34,1)],BAS)])
    b.fill([(-112,-226,1),(112,-238,1),(104,-288,1),(-14,-330,1),(-104,-282,1)],'#f7f5ee',1.1,sh=[([(-118,-238,1),(118,-250,1),(118,-216,1),(-118,-204,1)],'#e0483c'),([(48,-340,1),(62,-280,1),(66,-226,1),(130,-226,1),(130,-300,1)],KIS)]);b.line([(-14,-328),(-6,-286),(-4,-246)],.7);b.entbiege();b.pop()
def mann4(b,x,y,k=1.,g=0.,heb=0.,kopf_={},l=None,r=None,beine=None,st=1.,werkzeug=None,oben=0,hut=None):
    """feet at y, 900 tall. l/r: where his hands are (relative to his feet), or None. oben=1: only from the belt up"""
    b.push(x,y,k,0,0,0,1/math.sqrt(st),st);B=beuge(g,0.,-330.,430.,heb=heb)
    if not oben:
        for fx,kn,hx_,c,cs in((beine or ((84,None),(-84,None)))[0]+(44,HSS,'#1d2030'),(beine or ((84,None),(-84,None)))[1]+(-40,HS,HSS)):
            f_=fx if isinstance(fx,tuple) else (fx,0);glied2(b,(hx_,-350),kn or ((hx_+f_[0])/2-12,(-350+f_[1]-30)/2-10),(f_[0],f_[1]-44),(62,50,44),c,cs,kante=.2);b.push(f_[0],f_[1]-26,1.05);b.fill([(40,-40,1),(48,0),(50,14,1),(-100,16,1),(-104,-6),(-60,-22),(-34,-42,1)],'#3a2a26',sh=[([(6,-50,1),(-6,0,1),(-10,30,1),(70,30,1),(70,-50,1)],'#241816')]);b.fill([(-106,12,1),(54,10,1),(54,26,1),(-104,28,1)],'#17110f');b.pop()
    def arm(H,s,vor=None):
        S0=punkt(B,s*112,-650);E,Z=ellbogen(S0,H,176,168,0,s);b.lw*=1.;Z2,a=glied2(b,S0,E,Z,(58,47,38),KI if s<0 else '#dcd5c6',KIS if s<0 else '#9a958a',saum=(20,KI,KIS));sk,gl=(kid.SK,kid.SKS),(kid.GL,)
        b.push(Z2[0],Z2[1],.72,a,0,0,-s,1.);vor and vor(b);m_hand(b,1 if vor else 0);b.pop();b.oval(S0[0]-s*14,S0[1]+8,44,40,KI if s<0 else '#dcd5c6')
    if r: arm(r,1,werkzeug)
    b.biege(B);b.fill([(-112,-706,1),(-60,-736),(56,-738),(116,-700,1),(150,-600),(166,-470),(150,-320,1),(-150,-320,1),(-172,-470),(-150,-610)],KI,1.1,sh=[([(66,-744,1),(96,-600,1),(100,-460,1),(80,-310,1),(200,-310,1),(200,-700,1)],KIS)]);b.fill([(-54,-740,1),(-6,-690,1),(44,-742,1),(30,-760,1),(-40,-760,1)],HMS,.9)
    b.fill([(-76,-640,1),(70,-644,1),(82,-520),(118,-440),(126,-250,1),(-132,-246,1),(-126,-440),(-88,-520)],SZ,1.,sh=[([(38,-650,1),(54,-460,1),(62,-240,1),(140,-240,1),(140,-650,1)],SZS)]);b.line([(-76,-640),(-50,-728)],1.6,ends=(1,1));b.line([(70,-644),(46,-730)],1.6,ends=(1,1));b.fill([(-70,-420,1),(40,-424,1),(36,-340,1),(-64,-336,1)],SZ,.8,sh=[([(-76,-370,1),(50,-380,1),(50,-320,1),(-76,-320,1)],SZS)]);b.line([(-128,-452),(-150,-448)],1.,ends=(1,1));b.line([(118,-450),(152,-446)],1.,ends=(1,1))
    b.fill([(-60,-752,1),(-84,-734,1),(-70,-686,1),(-10,-700,1),(-34,-740,1)],KI,.9);b.fill([(48,-754,1),(74,-736,1),(64,-690,1),(2,-700,1),(26,-742,1)],KI,.9,sh=[([(40,-760,1),(50,-700,1),(20,-690,1),(80,-690,1),(80,-760,1)],KIS)]);b.entbiege()
    nx,ny=punkt(B,-4,-716);m_kopf(b,nx,ny,.92,**{**kopf_,'r':kopf_.get('r',0.)+g*.6})
    if l: arm(l,-1)
    b.pop()
def zange(b,auf_=0.): z_=8+auf_*14;b.fill([(-14,-60,1),(-10-z_,-330,1),(2-z_,-334,1),(4,-60,1)],'#c3c8d2',.9,sh=[([(-4,-60,1),(-2-z_,-334,1),(10,-334,1),(10,-60,1)],'#7b8092')]);b.fill([(10,-60,1),(4+z_,-334,1),(16+z_,-330,1),(28,-60,1)],'#c3c8d2',.9,sh=[([(18,-60,1),(12+z_,-334,1),(40,-334,1),(40,-60,1)],'#7b8092')])
def m_hand(b,zu=0):
    """a big soft hand"""
    if zu:
        for x,h in((-64,0),(-28,-8),(8,-6),(42,6)): b.fill([(x,-84,1),(x-2,-130+h),(x+8,-148+h,1),(x+32,-148+h,1),(x+38,-128+h),(x+34,-80,1)],HM,.95,sh=[([(x+16,-160,1),(x+20,-70,1),(x+50,-70,1),(x+50,-160,1)],HMS)])
        b.fill([(-44,10,1),(-70,-40),(-68,-92,1),(0,-104,1),(74,-86,1),(80,-40),(52,12,1)],HM,1.,sh=[([(30,-110,1),(28,-40,1),(10,20,1),(90,20,1),(90,-110,1)],HMS)]);b.fill([(70,-40,1),(88,-84),(60,-112),(8,-108,1),(-2,-88,1),(34,-80),(46,-50),(48,-28,1)],HM,.95,sh=[([(-6,-90,1),(40,-86,1),(60,-40,1),(100,-40,1),(20,-70,1)],HMS)])
    else:
        for P in([(-62,-88,1),(-88,-140),(-84,-176,1),(-60,-178,1),(-44,-140),(-26,-92,1)],[(-32,-96,1),(-44,-160),(-34,-204,1),(-10,-204,1),(0,-160),(6,-96,1)],[(4,-96,1),(8,-160),(20,-202,1),(42,-198,1),(44,-156),(38,-92,1)],[(36,-92,1),(54,-140),(74,-172,1),(94,-160,1),(86,-120),(68,-76,1)]): b.fill(P,HM,.95,sh=[([(P[3][0]-10,P[3][1]-10,1),((P[3][0]+P[4][0])/2-6,P[4][1],1),(P[5][0]-6,P[5][1]+10,1),(P[5][0]+40,P[5][1]+10,1),(P[3][0]+40,P[3][1]-10,1)],HMS)])
        b.fill([(-44,10,1),(-72,-40),(-70,-94,1),(0,-106,1),(72,-88,1),(80,-40),(52,12,1)],HM,1.,sh=[([(34,-110,1),(28,-40,1),(10,20,1),(90,20,1),(90,-110,1)],HMS)]);b.fill([(-64,-20,1),(-104,-60),(-132,-92,1),(-124,-116,1),(-96,-108,1),(-62,-70,1)],HM,.95);b.line([(-30,-60),(0,-50),(26,-62)],.7)
if __name__=='__main__':
    from figur import *
    L=[]
    def z(fn): b=Blatt(lw=3.3,ink=INK);b.push(420,0);fn(b);b.pop();bg=np.zeros((1080,1080,3),np.uint8);bg[:]=(90,150,150);L.append(cv2.resize(auf(bg,b.a[:,420:1500]),(480,480),interpolation=3))
    KUG=dict(brust=(-120,-196),kopf=-24.,na=((-130,-70),(-190,50),60.),fa=((-200,-110),(-230,20),60.),nb=((-170,30),(-60,170),30.),fb=((-130,80),(10,210),50.))
    for P in(STEH,R1,R2,SPRUNG,DRUECK,KUG,HAENG): z(lambda b:voll(b,P,560,620,1.05))
    z(lambda b:mann4(b,540,1000,1.,0,0,dict(maul=0.,blick=(0,0)),l=(-190,-330),r=(200,-330)));z(lambda b:mann4(b,540,1000,1.,6,10,dict(maul=.9,blick=(2,-8),braue=1.,yaw=-8,pit=-12),l=(-280,-560),r=(230,-900),werkzeug=lambda b:zange(b)));z(lambda b:mann4(b,540,1060,1.,-8,0,dict(maul=.4,blick=(-6,6),yaw=16,pit=10,zu=.3),l=(-60,-420),r=(120,-420),beine=(((150,-60),(130,-200)),((-90,0),(-110,-190)))))
    cv2.imwrite('/tmp/fi.jpg',np.vstack([np.hstack((L+[L[0]*0]*4)[i:i+4]) for i in range(0,12,4)])[...,::-1],[1,92])
