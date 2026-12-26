"""tier.py: the one who eats light, a cat, and what his shadow can turn into. python3 tier.py -> /tmp/tier.jpg"""
from wer import *
KR,KRD,KRH='#2F6460','#173A44','#5E9A80';SAC,SACD='#FFC23E','#E07A1E';EYE='#FF7A2E'
def laterne(c,x,y,a=0.,s=1.,an=1.,n=0.,rand=GOLD,wurzel=1):
    """a street lamp. (x,y): its foot"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Ab(c,4.,n,rand)
    if an>0: [G.fill(ell(0,-392,r,r),'#FFB070',.12*an,True) for r in(210,140,86)]
    wurzel and G.group([(poly([(-26,0),(26,0),(16,-40),(-16,-40)]),'#3E4668')],[(R4(-40,-50,34,60),'#252A48')]);G.group([(poly([(-9,-30),(9,-30),(6,-340),(-6,-340)]),'#3E4668')],[(R4(-20,-350,16,340),'#252A48')]);G.group([(poly([(-24,-346),(24,-346),(36,-420),(-36,-420)]),'!'+mixc(G.f('#4A5478'),'#FFF0B0',an))],[(poly([(-40,-340),(-10,-340),(-14,-430),(-50,-430)]),'!'+mixc(G.f('#2E3658'),'#FFC24A',an))],rand=False);G.group([(poly([(-44,-416),(44,-416),(0,-456)]),'#3E4668')],[(poly([(-60,-410),(-6,-410),(0,-470),(-60,-470)]),'#252A48')]);c.restore()
KQ=dict(maul=0.,sack=.25,glut=.3,zunge=None,lid=(.2,.2),px=.5,py=0.,hf=(-250.,0.),vf=(230.,0.),sq=1.,dy=0.,rot=0.,ang=.5,lampen=0,zb=(0.,0.),zd=1.,brow=0.,pr=1.,halb=0,dick=0.)
def kroete(c,q,t=0,n=0.,rand=GOLD,r=(-9.,3.),lw=6.):
    """a toad as big as a house. it takes street lamps for fireflies. hf/vf: where its near feet are. zunge: where the tip is, in its own numbers"""
    q={**KQ,**q};G=Ab(c,lw,n,rand,r);gl=q['glut'];c.save();c.translate(0,q['dy']);c.rotate(math.degrees(q['rot']));c.scale(1/max(.3,q['sq'])**.6,q['sq']);m=q['maul'];sk=q['sack']
    def fuss(x,y,a,s,cl,d=1):
        return [(move(blob([(-34*s,-10*s),(-20*s,-34*s),(16*s,-38*s),(60*s,-34*s),(96*s,-14*s),(100*s,2*s,0),(-30*s,4*s,0)]),x,y,a),cl)]+[(move(ell((88+k*0)*s*(1 if k else 1),-6*s,20*s,14*s),x-(34-34*k)*s*0+(k-1)*26*s,y+(2-k)*3*s,a),cl) for k in(0,1,2)]
    def hinter(near,o):
        cl=KR if near else mixc(KR,KRD,.75);h=(-190+o[0],-170+o[1]);f=(q['hf'][0]+o[0],q['hf'][1]+o[1]);k,e,_=ik(h,(f[0],f[1]-26),200,190,1,1.5);G.group([(tube([e,(e[0]+30,f[1]-10)],[34,30]),cl)]+fuss(f[0]+10,f[1],0. if f[1]>-10 else .7,1.5,cl),[(R4(f[0]-90,f[1]-14,330,40),KRD)]);G.group([(tube([h,lin2(h,k,.5),k,e],[128,112,74,40]),cl)],[(tube([add(h,(-30,60)),add(k,(-16,44)),add(e,(-10,14))],[90,60,30]),KRD)]+([(ell(h[0]-30+i*44,h[1]-50+(i%2)*40,13,11),KRH) for i in range(3)] if near else []),root=[(h[0]+50,h[1]+10,110)] if near else None)
    def vorder(near,o):
        cl=KR if near else mixc(KR,KRD,.75);h=(190+o[0],-190+o[1]);f=(q['vf'][0]+o[0],q['vf'][1]+o[1]);k,e,_=ik(h,(f[0],f[1]-20),120,118,-1,1.6);G.group([(tube([h,k,e],[58,46,34]),cl)]+fuss(f[0]-6,f[1],0. if f[1]>-10 else .5,1.15,cl),[(tube([add(h,(-20,30)),add(k,(-22,16)),add(e,(-14,10))],[34,28,20]),KRD),(R4(f[0]-60,f[1]-10,240,30),KRD)],root=[(h[0]-20,h[1]-20,60)] if near else None)
    hinter(False,(70,-16));vorder(False,(90,-14))
    # its body, then the lower jaw with the bag under it. that's where the light is
    G.group([(blob([(-420,-120),(-430,-260),(-330,-390),(-150,-470),(40,-480),(160,-400),(230,-240),(220,-110),(90,-40),(-240,-30)]),KR)],[(blob([(-600,-100,0),(-600,20,0),(400,20,0),(300,-120),(40,-130),(-240,-140),(-350,-240)]),KRD)]+[(ell(x,y,a,a*.8),KRH) for x,y,a in((-300,-330,24),(-210,-400,18),(-120,-360,27),(-230,-300,14),(-20,-420,20),(-340,-250,15))]);G.group([(blob([(-60,-34),(-20,-150),(120,-190),(230,-140),(220,-60),(120,-30)]),'#C9B88A')],[(blob([(-80,-10),(0,-70),(140,-90),(260,-60),(240,10),(0,20)]),'#8A7A5E')],rand=False)
    b=60+230*sk;jaw=blob([(20,-262,0),(430-30*m,-262+70*m,0),(424-40*m,-226+86*m),(300,-190+b*.55+60*m),(180,-190+b*.75+40*m),(60,-200+b*.45+20*m),(0,-220)])
    if gl>.02: [G.fill(ell(210,-180+b*.2,(210+90*sk)*k,(150+100*sk)*k),'#FF9A4A',.14*gl,True) for k in(1.9,1.45,1.15)]
    g1=min(1,gl*1.3);G.group([(jaw,'!'+mixc(G.f(KRH),'#FFB636',g1))],[(blob([(-60,-280,0),(110,-240),(150,-150+b*.4),(60,-120+b*.8),(-100,-80,0)]),'!'+mixc(G.f(KR),SACD,g1)),(ell(270,-200+b*.18,(60+40*sk),(30+38*sk)),'!'+mixc(G.f(KRH),'#FFF6C0',g1),.4+.6*min(1,gl))],rand=False)
    piv=(10,-268);A=-.62*m;R_=lambda P:[tuple(rot(p[:2],A,piv))+tuple(p[2:]) for p in P]
    if m>.03: G.group([(poly([(14,-250),(430-30*m,-256+70*m),*R_([(452,-292),(230,-262)])]),'#7A1430')],[(poly([(14,-250),(430-30*m,-256+70*m),(330,-190),(60,-200)]),'#B82A4E')],rand=False)
    if q['zunge'] is not None:                                   # it's sticky, and very fast
        o=(150,-250+30*m);z=q['zunge'];d=hypot(z[0]-o[0],z[1]-o[1]);v=q['zb'];mm=((o[0]+z[0])/2+v[0],(o[1]+z[1])/2+v[1]);w=q['zd']*(1-.45*min(1,d/2200.));G.group([(tube([o,mm,z],[48*w,34*w,30*w]),'#F25A78')]+[(ell(z[0],z[1],46*q['zd'],40*q['zd']),'#F25A78')],[(tube([add(o,(0,24)),add(mm,(0,18)),add(z,(0,18))],[22*w,16*w,14*w]),'#B02A56'),(ell(z[0]+8,z[1]-12,16,9),'#FFC0CC')],rand=False)
    G.group([(blob(R_([(6,-256,0),(-90,-330),(-60,-440),(30,-510),(150,-530),(300,-480),(410,-390),(456,-310),(440,-276,0),(330,-262),(200,-256)])),KR)],[(blob(R_([(-140,-240,0),(-160,-420,0),(-30,-400),(20,-320),(180,-300),(330,-296),(470,-296,0),(470,-230,0)])),KRD)]+[(ell(*R_([(x,y)])[0],a,a*.8),KRH) for x,y,a in((330,-420,16),(290,-370,11),(230,-440,20),(20,-440,17),(-20,-380,12))]+[(ell(*R_([(418,-352)])[0],9,6),TI)])
    for far,(ex,ey) in((1,(262,-520)),(0,(96,-530))):
        x,y=R_([(ex,ey)])[0];s=.86 if far else 1.;G.group([(ell(x,y,86*s,80*s),KR if not far else mixc(KR,KRD,.4))],[(ell(x-34*s,y+46*s,90*s,70*s),KRD)]);E=ell(x+8*s,y-4,60*s,56*s);G.fill(E,EYE,1.,True);l=q['lid'][far]
        def in_(x=x,y=y,s=s): G.fill(ell(x+8*s+q['px']*26*s,y-4+q['py']*22*s,40*s*q['pr'],17*s*q['pr']),TI,1.,True);G.fill(ell(x+26*s+q['px']*20*s,y-26*s,11*s,8*s),'#FFF3D0',1.,True);yy=y-4-56*s+l*112*s;an=q['ang'];G.fill(poly([(x-120,y-160),(x+140,y-160),(x+140,yy+an*30),(x-120,yy-an*22)]),mixc(KR,KRD,.35))
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(G.ink),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.8));yy=y-4-56*s+l*112*s;G.line([(x-52*s,yy-q['ang']*10),(x+68*s,yy+q['ang']*16)],lw*1.6,taper=(.9,.9),sm=False)
    [laterne(c,*R_([(x,y)])[0],a,.42,0.,n,rand,0) for i,(x,y,a) in enumerate(((410,-268,.9),(330,-250,2.4),(-250,-420,-.5))) if i<q['lampen']]
    hinter(True,(0,0));vorder(True,(0,0));c.restore()
def kroete_vorn(c,q,t=0,n=1.,lw=7.):
    """from the front. it looks at us, and it's the only lamp there is. sack: how far it's blown up"""
    q={**dict(sack=1.,glut=1.,lid=(.25,.25),px=0.,py=0.,maul=0.,dy=0.,sq=1.,pr=1.,ang=.5,zunge=0.),**q};G=Ab(c,lw,n,None);b=q['sack'];gl=q['glut'];c.save();c.translate(0,q['dy']);c.scale(1/max(.3,q['sq'])**.6,q['sq'])
    for sg in(-1,1): G.group([(blob([(sg*330,-30),(sg*520,-60),(sg*580,-220),(sg*500,-360),(sg*380,-300),(sg*320,-160)]),KR)],[(blob([(sg*300,0),(sg*640,0),(sg*640,-120),(sg*480,-150),(sg*330,-90)]),KRD)]);G.group([(blob([(sg*420-90,-6),(sg*420-70,-40),(sg*420,-52),(sg*420+80,-40),(sg*420+100,-4),(sg*420,4)]),KR)])
    G.group([(blob([(-440,-140),(-460,-330),(-340,-470),(0,-500),(340,-470),(460,-330),(440,-140),(260,-20),(-260,-20)]),KR)],[(blob([(-600,-60,0),(-600,-300,0),(-400,-240),(-300,-120),(0,-60),(300,-120),(400,-240),(600,-300,0),(600,40,0),(-600,40,0)]),KRD)])
    if gl>0: [G.fill(ell(0,-190,(300+150*b)*k,(150+120*b)*k),'#FF9A4A',.15*gl,True) for k in(2.2,1.6,1.2)]
    G.group([(blob([(-330-60*b,-270),(-300-90*b,-150),(-150-40*b,-60+30*b),(150+40*b,-60+30*b),(300+90*b,-150),(330+60*b,-270),(0,-300)]),'!'+mixc(G.f(KRH),SAC,min(1,gl*1.3)))],[(ell(0,-190,(170+80*b),(70+50*b)),'!'+mixc(G.f(KRH),'#FFF0A8',min(1,gl*1.3))),(ell(0,-196,(90+60*b),(34+34*b)),'!#FFFFFF',gl)],rand=False)
    m=q['maul'];G.group([(blob([(-430,-276+20*m),(-300,-300-40*m),(0,-310-60*m),(300,-300-40*m),(430,-276+20*m),(300,-262+60*m),(0,-256+90*m),(-300,-262+60*m)]),'#7A1430' if m>.05 else KRD)],[(ell(0,-230+90*m,200,40),'#B82A4E')] if m>.05 else (),rand=False)
    if q['zunge']>0: z=q['zunge'];G.group([(tube([(0,-270+40*m),(10*sin(t),-240+60*z),(20*sin(t*.7),-180+300*z)],[60,60+40*z,56+120*z]),'#F25A78')],[(ell(10,-190+300*z,30+60*z,18+40*z),'#FFC0CC',.6)],rand=False)
    for i,sg in enumerate((-1,1)):
        x,y=sg*230,-500;G.group([(ell(x,y,112,104),KR)],[(ell(x-20,y+70,120,80),KRD)]);E=ell(x,y-6,80,74);G.fill(E,EYE,1.,True);l=q['lid'][i]
        def in_(x=x,y=y): G.fill(ell(x+q['px']*36,y-6+q['py']*32,54*q['pr'],22*q['pr']),TI,1.,True);G.fill(ell(x+24+q['px']*28,y-34,14,10),'#FFF3D0',1.,True);yy=y-80+l*148;G.fill(poly([(x-160,y-220),(x+160,y-220),(x+160,yy-sg*q['ang']*34),(x-160,yy+sg*q['ang']*34)]),mixc(KR,KRD,.35))
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(G.ink),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.8))
    c.restore()
# ------------------------------------------------------------------ the cat
def katze(c,q,t=0,n=0.,rand=GOLD,lw=4.):
    """pos: 0 sits, 1 stands. pfote: how far it has got the paw up"""
    q={**dict(pos=0.,pfote=0.,lid=.35,px=0.,py=0.,schwanz=0.,tilt=0.,buckel=0.),**q};G=Ab(c,lw,n,rand);A,AD,AW='#8A8FA8','#565A78','#F1E8DC';s=sin(t*.12+q['schwanz'])
    G.line([(-46,-14),(-92,-18-10*s),(-112,-56),(-96,-92-14*s)],26,G.ink,(1,.7));G.line([(-46,-14),(-92,-18-10*s),(-112,-56),(-96,-92-14*s)],17,G.f(A),(1,.7));G.group([(blob([(-54,0,0),(-62,-50),(-30,-118),(14,-150),(44,-120),(46,-50),(40,0,0)]),A)],[(poly([(-90,10),(-90,-160),(-14,-160),(-20,-70),(-4,10)]),AD),(blob([(10,-120),(44,-110),(46,-60),(22,-40)]),AW)]);G.group([(poly([(16,-60),(40,-60),(38,0),(12,0)]),AW)],[(R4(0,-60,18,70),'#C9BCB8')])
    c.save();c.translate(22,-168);c.rotate(math.degrees(q['tilt']));G.group([(poly([(-34,-14),(-38,-72),(-10,-42),(16,-44),(42,-74),(44,-12),(30,22),(4,32),(-22,22)]),A)],[(poly([(-60,-90),(-6,-90),(-14,40),(-60,40)]),AD),(poly([(-8,10),(24,8),(30,40),(-10,40)]),AW)])
    for sg in(-1,1):
        x=5+sg*17;l=q['lid']
        if l>.9: G.line([(x-9,-8),(x,-3),(x+9,-8)],3.6,sm=False)
        else: E=poly([(x-10,-8-sg*3),(x,-18),(x+10,-8+sg*3),(x,2)]);G.fill(E,'#FFE05A',1.,True);G.clip(E,lambda:(G.fill(ell(x+q['px']*5,-8+q['py']*4,3,9),TI,1.,True),G.fill(R4(x-20,-40,40,22+20*l),AD)))
    G.fill(poly([(0,6),(12,6),(6,13)]),'#D9506A',1.,True);c.restore()
    if q['pfote']>0: u=q['pfote'];G.group([(tube([(20,-96),(58,-104-20*u),(44,-96-62*u)],[15,13,14]),A)],[(ell(44,-98-62*u,16,14),AW)])
# ------------------------------------------------------------------ what it's made of when it isn't on the ground
class Tinte(Ab):
    def __init__(s,c,lw=4.,a=1.): super().__init__(c,lw,0.,None,(-6.,-4.),0.);s.ink=TR
    def f(s,cl): return cl
def tinte_g(c,P,shade=(),lw=3.4):
    G=Tinte(c,lw);G.group([(p,TU) for p in P],[(p,'#33246E') for p in shade])
def form_katze(G,q,o):
    """ears, claws. (a tail comes behind)"""
    c=G.c;f=q['fo'];Hd=q['head'];tinte_g(c,[move(poly([(-48,-70),(-64,-150*f-20),(-8,-92)]),*Hd,q['tilt']),move(poly([(14,-96),(66,-156*f-20),(62,-66)]),*Hd,q['tilt'])],[move(poly([(-40,-80),(-56,-130*f-20),(-22,-90)]),*Hd,q['tilt'])])
    for w,a in(o['hl'],o['hr']): tinte_g(c,[ell(*polar(w,a,8),30*f,26*f)]+[poly([polar(polar(w,a+k,14),a+k+pi/2,9*f),polar(w,a+k*1.15,(84)*f),polar(polar(w,a+k,14),a+k-pi/2,9*f)]) for k in(-.5,-.05,.42)])
def schwanz_katze(G,q,o,t=0):
    P=q['pel'];s=sin(t*.35);f=q['fo'];Q=[add(P,(-20,-6)),add(P,(-80*f,-10+20*s)),add(P,(-130*f,-70)),add(P,(-120*f,-140-30*s))];tinte_g(G.c,[tube(Q,[14,15,13,6])])
def ausleger(c,p,a,l,h=0.,s=1.,haken=(0.,0.),t=0,greif=0.):
    """a crane's arm made of shadow. p: where it begins, l: how long, h: how much rope is out. greif: 1 the hook has got something. returns where the hook is"""
    n=max(2,int(l/74));w0,w1=46*s,26*s;d=(cos(a),sin(a));m=(-d[1],d[0]);P=lambda u,v:(p[0]+d[0]*l*u+m[0]*v,p[1]+d[1]*l*u+m[1]*v);W_=lambda u:lerp(w0,w1,u);k=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap)
    S=[(P(0,-W_(0)),P(1,-W_(1)*.5)),(P(0,W_(0)),P(1,W_(1)*.5))]
    for i in range(n): u0,u1=i/n,(i+1)/n;S+=[(P(u0,-lerp(W_(0),W_(1)*.5,u0)),P(u1,lerp(W_(0),W_(1)*.5,u1))),(P(u0,lerp(W_(0),W_(1)*.5,u0)),P(u1,-lerp(W_(0),W_(1)*.5,u1))),(P(u1,-lerp(W_(0),W_(1)*.5,u1)),P(u1,lerp(W_(0),W_(1)*.5,u1)))]
    for wd,cl in((20*s,TR),(12.5*s,TU)): k.setStrokeWidth(wd);k.setColor(col(cl));[c.drawLine(*map(float,x),*map(float,y),k) for x,y in S]
    e=P(1,0);z=(e[0]+haken[0],e[1]+h+haken[1])
    for wd,cl in((12*s,TR),(6*s,TU)): k.setStrokeWidth(wd);k.setColor(col(cl));c.drawLine(*map(float,e),*map(float,z),k)
    tinte_g(c,[ell(e[0],e[1],26*s,26*s),tube([(z[0],z[1]-20*s),(z[0],z[1]+20*s),(z[0]+46*s,z[1]+60*s),(z[0]+10*s,z[1]+112*s),(z[0]-44*s,z[1]+74*s)],[13*s,14*s,15*s,14*s,6*s])]);return z
def block(c,w,a,s=1.): tinte_g(c,[move(poly([(-10,-46),(84,-54),(90,54),(-10,46)]),w[0],w[1],a,s)],[move(poly([(10,-20),(80,-26),(80,-8),(10,-4)]),w[0],w[1],a,s)])
# ------------------------------------------------------------------ hands that play animals. the same picture is in his hands and on the wall
def handtier(k,m=0.,wackel=0.):
    """k 'hase' or 'wolf'. m: how far its mouth is open. (0,0): the wrist. returns [paths], [folds]"""
    if k=='hase':
        w=wackel;P=[tube([(-30,150),(-16,60),(0,0)],[46,42,40]),ell(14,-46,62,54),tube([(-8,-84),(-34-10*w,-160),(-30-34*w,-236)],[21,20,17]),tube([(26,-88),(38+8*w,-170),(20+30*w,-244)],[21,20,17]),tube([(58,-50),(92,-34),(86,-8)],[19,18,16]),tube([(54,-22),(84,-2),(72,18)],[18,17,15])];return P,[tube([(-24,-60),(10,-76),(50,-66)],[3,3,3]),tube([(66,-36),(82,-28)],[3,3])]
    a=.46*m;Rt=lambda p:rot(p,a,(40,-30));P=[tube([(-150,120),(-80,40),(-10,-10)],[48,46,46]),blob([(-46,-40),(0,-84),(70,-86),(110,-60),(96,-10),(30,16),(-36,12)]),tube([(60,-62),(150,-58),(236,-44)],[30,27,20]),tube([(70,-40),(150,-34),(214,-24)],[26,22,17]),tube([Rt((50,-6)),Rt((130,6)),Rt((192,14))],[22,19,15]),tube([(-4,-74),(-22,-128),(4,-176)],[21,20,15]),tube([(34,-80),(40,-124),(64,-158)],[17,15,11])];return P,[tube([(92,-52),(150,-48),(212,-38)],[3,3,2.4]),tube([(20,-40),(50,-30)],[3,3])]
def hand_haut(c,k,m=0.,s=1.,n=0.,rand=GOLD,wackel=0.): P,F=handtier(k,m,wackel);G=Ab(c,5./max(.3,s),n,rand);c.save();c.scale(s,s);G.group([(tube([(-260,300),(-160,150),(-96,66)] if k=='wolf' else [(-60,420),(-40,240),(-22,90)],[74,66,60]),JK)]+[(p,SK) for p in P],[(f,SKD) for f in F]+[(ell(-60,60,70,50),SKD,.5)]);c.restore()
def hand_schatten(k,m=0.,wackel=0.): return handtier(k,m,wackel)[0]
def hase(c,q,t=0):
    """as big as the house. a rabbit out of shadow. tritt: 0..1 how far its feet go"""
    q={**dict(ohr=(0.,0.),tritt=0.,lid=0.,px=0.,rot=0.,dy=0.,arm=0.,sl=.35,froh=0,sq=1.),**q};c.save();c.translate(0,q['dy']);c.rotate(math.degrees(q['rot']));c.scale(1/max(.4,q['sq'])**.6,q['sq']);k=q['tritt'];w=4*sin(t*.3);o1,o2=q['ohr']
    F=lambda d,u:[tube([(-60+d,-170),(-10+d+120*u,-110-120*u),(-30+d+330*u,-40-230*u)],[104,84,52]),tube([(-50+d+330*u,-26-230*u),(60+d+390*u,-30-(260+40)*u),(150+d+420*u,-20-(330+30)*u)],[36,42,34])]
    tinte_g(c,F(-70,k*.8),lw=6.);tinte_g(c,[blob([(-260,-60),(-300,-260),(-200,-470),(-40,-540),(90,-470),(120,-280),(60,-60)]),ell(-300,-120,66,60),tube([(20,-400),(110,-340+60*q['arm']),(150,-400-90*q['arm'])],[48,42,36]),blob([(-70,-520),(-110,-640),(-40,-740),(90,-750),(190,-680),(200,-590),(110,-520)]),tube([(-40,-720),(-90+o1*60,-880),(-70+o1*190,-1040)],[46,56,24]),tube([(60,-740),(70+o2*60,-900),(130+o2*190,-1060)],[46,56,24])],[tube([(-44,-740),(-86+o1*60,-880),(-70+o1*170,-1000)],[18,24,8]),tube([(62,-760),(74+o2*60,-900),(126+o2*170,-1020)],[18,24,8]),blob([(-260,-100),(-280,-260),(-190,-440),(-160,-300),(-170,-80)])],lw=6.);tinte_g(c,F(20,k),lw=6.);tinte_g(c,[poly([(120,-560),(140,-560),(138,-500),(122,-500)]),poly([(144,-560),(164,-560),(160,-498),(146,-500)])],lw=3.);[Pic(c).fill(poly(p),TW) for p in([(121,-562),(141,-562),(139,-506),(123,-506)],[(145,-562),(165,-562),(161,-504),(147,-506)])];augen(c,70+q['px']*20,-650,2.3,q['sl'],q['lid'],froh=q['froh']);c.restore()
def wolf(c,q,t=0):
    """and a wolf. maul: how far its jaws are open. it comes out of the ground on the left and looks to the right"""
    q={**dict(maul=0.,lid=0.,rot=0.,hals=0.,sl=.6,froh=0,fuss=(0.,0.),kinn=0.),**q};m=q['maul'];h=q['hals'];c.save();c.rotate(math.degrees(q['rot']));J=lambda P,a:[tuple(rot(p[:2],a,(60,-640)))+tuple(p[2:]) for p in P];o=(h*.5,-h*.25);c.save();c.translate(0,0)
    f=q['fuss'];tinte_g(c,[tube([(40,-260),(150+f[0]*.4,-140+f[1]*.5),(120+f[0],-20+f[1])],[90,60,42]),blob([(70+f[0],0+f[1]),(80+f[0],-46+f[1]),(170+f[0],-50+f[1]),(230+f[0],-10+f[1]),(220+f[0],4+f[1])])],lw=6.)
    tinte_g(c,[blob([(-520,20,0),(-430,-160),(-420,-330),(-330,-300),(-330,-470),(-240,-430),(-220,-600),(-130,-540),(-60,-700),(90,-680),(170,-540),(160,-330),(210,-120),(180,20,0)])],[blob([(-420,20,0),(-330,-170),(-250,-330),(-130,-470),(-90,-300),(-140,-120),(-160,20,0)])],lw=6.);c.translate(*o)
    tinte_g(c,[blob(J([(30,-640),(120,-560),(300,-520),(420,-500,0),(440,-540,0),(330,-580),(170,-640)],.52*m+q['kinn']))],lw=6.)
    if m>.08: Z=J([(400,-538),(170,-606)],.52*m);tinte_g(c,[],lw=2.);[Pic(c).fill(p,TW) for p,_ in zaehne(*Z[1],*Z[0],6,40*min(1,m*1.6),TW,sg=-1)]
    U_=lambda P:J(P,-.34*m);tinte_g(c,[blob(U_([(-120,-600),(-150,-760),(-60,-850),(70,-850),(180,-790),(330,-740),(470,-690),(490,-640),(440,-610,0),(250,-606),(60,-620)])),poly(U_([(-110,-790),(-160,-980),(-30,-850)])),poly(U_([(0,-850),(30,-1030),(110,-830)]))],[poly(U_([(-100,-810),(-138,-930),(-52,-846)])),blob(U_([(200,-770),(340,-726),(440,-690),(340,-700),(200,-730)]))],lw=6.)
    if m>.08: Z=U_([(180,-612),(430,-616)]);[Pic(c).fill(p,TW) for p,_ in zaehne(*Z[0],*Z[1],6,44*min(1,m*1.6),TW,sg=1)]
    E=U_([(96,-742)])[0];augen(c,*E,2.2,q['sl'],q['lid'],froh=q['froh']);c.restore();c.restore()
if __name__=='__main__':
    def a(c):
        G=Pic(c);G.fill(R4(0,0,1920,1080),'#FF9A5A');G.fill(R4(0,0,1920,300),'#C9508A');G.fill(R4(0,800,1920,460),'#A85A6E')
        c.save();c.translate(480,960);c.scale(.8,.8);kroete(c,dict(lampen=3),3);c.restore();c.save();c.translate(1330,960);c.scale(.8,.8);kroete(c,dict(maul=.9,sack=.8,glut=1.,zunge=(760,-420),lid=(.1,.1)),3);c.restore();c.save();c.translate(1040,1010);katze(c,dict(pfote=1.));c.restore();laterne(c,900,960,0,1.,1.)
    def b(c):
        G=Pic(c);G.fill(R4(0,0,1920,1080),'#141A48');c.save();c.translate(480,1000);c.scale(.8,.8);kroete_vorn(c,dict(maul=.3));c.restore()
        c.save();c.translate(1100,1000);c.scale(1.1,1.1);kerl(c,dict(form=1,davor=form_katze,hinter=lambda G,q,o:schwanz_katze(G,q,o,3),glut=1.,pel=(0.,-190.),chest=(20.,-296.),head=(40.,-370.),hl=(-60.,-330.),hr=(120.,-320.),kl='ruhe',kr='ruhe',al=-1.9,ar=-.6,ang=.6,mouth='grins'),n=.5);c.restore()
        c.save();c.translate(1500,1000);kerl(c,dict(glut=1.,ang=.6,hr=(110.,-380.),ar=-.7),n=.5,vorn=lambda G,q,o:ausleger(c,o['hr'][0],-.8,520,200));c.restore()
    def d(c):
        G=Pic(c);G.fill(R4(0,0,1920,1080),'#8A4A6E');c.save();c.translate(300,1000);c.scale(.8,.8);hase(c,dict(tritt=0.));c.restore();c.save();c.translate(760,1000);c.scale(.8,.8);hase(c,dict(tritt=1.,ohr=(-.6,-.5),rot=-.2));c.restore();c.save();c.translate(1500,1000);c.scale(.8,.8);wolf(c,dict(maul=.9));c.restore()
    def e(c):
        G=Pic(c);G.fill(R4(0,0,1920,1080),'#C9A08A');c.save();c.translate(260,700);hand_haut(c,'hase',0,1.5);c.restore();c.save();c.translate(760,700);hand_haut(c,'wolf',.8,1.5);c.restore();[c.save(),c.translate(1300,700),[G.fill(p,TU) for p in hand_schatten('hase')],c.restore(),c.save(),c.translate(1600,700),[G.fill(p,TU) for p in hand_schatten('wolf',.6)],c.restore()]
    I_=[cv2.resize(np.ascontiguousarray(board(f)),(960,540),interpolation=cv2.INTER_AREA) for f in(a,b,d,e)];cv2.imwrite('/tmp/tier.jpg',np.vstack([np.hstack(I_[:2]),np.hstack(I_[2:])]))
