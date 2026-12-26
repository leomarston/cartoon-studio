"""cast5.py: everybody. (0,0) is the floor between the feet, the conductor is 610 tall beside them. No two have the same outline.
hals: his head is somewhere else. wolke: more hair than woman. glas_: a fish going to work. kakt: nobody stands close to him. krake: takes every strap there is.
kasten: shoulders. bassist: more case than man. kind: has a balloon. maulwurf: the smallest, and it has a plan. python3 cast5.py -> /tmp/cast5.jpg"""
from bg import *
P5=dict(lid=(.2,.2),px=0.,py=0.,pr=1.,eye=1.,ang=0.,brow=0.,mouth='zu',J=1.,hl=None,hr=None,kl='faust',kr='faust',al=None,ar=None,bl=-1,br=1,fl=(-34.,0.,0.),fr=(34.,0.,0.),dy=0.,lean=0.,sq=1.,tilt=0.,kx=0.,ky=0.,tk=0,far=0.,yaw=0.)
def st(c,q,x=0.): c.save();c.translate(x,0);s=q['sq'];c.scale(1/max(.3,s)**.55,s);m=skia.Matrix();m.setAll(1,-q['lean'],0,0,1,0,0,0,1);c.concat(m)
def hang(q,x,y):
    for k,sg in(('hl',-1),('hr',1)):
        if q[k] is None: q[k]=(sg*x,y+q['dy']);q['al' if sg<0 else 'ar']=pi/2+sg*-.15 if q['al' if sg<0 else 'ar'] is None else q['al' if sg<0 else 'ar'];q['kl' if sg<0 else 'kr']='ruhe' if q['kl' if sg<0 else 'kr']=='faust' else q['kl' if sg<0 else 'kr']
def lauf5(p,D=150.,lift=60.):
    """running or walking feet. p: 0..1 is a double step"""
    def f(p):
        p%=1.
        if p<.5: return (D*(.5-p*2),0.,0.)
        u=(p-.5)*2;return (D*(u-.5),-lift*sin(pi*u),.5*sin(pi*u))
    a,b=f(p),f(p+.5);return dict(fl=a,fr=b,dy=-.28*lift*abs(sin(2*pi*p+.5)))
def ticket5(G,p,a,s=1.): m=lambda z:move(z,p[0],p[1],a);G.group([(m(R4(-13*s,-25*s,26*s,50*s)),'#FBE6A8')],[(m(R4(-9*s,-18*s,18*s,6*s)),'#D98B4A'),(m(R4(-9*s,-6*s,18*s,4*s)),'#C9B27A'),(m(R4(-9*s,4*s,12*s,4*s)),'#C9B27A')],lw=G.lw*.6)
def arm5(G,s,h,cl,cd,sk,kind='faust',a=None,l=(86,82),bend=1,r=(17,14,12),ha=.9,tk=0,over=None):
    """the hand comes first, and whatever it holds sits between palm and fingers"""
    e,w,_=ik(s,h,l[0],l[1],bend,1.25);aa=atan2(w[1]-e[1],w[0]-e[0]) if a is None else a
    if tk: ticket5(G,polar(w,aa,34*ha),aa+pi/2+.2)
    over and over(w,aa);d=atan2(e[1]-w[1],e[0]-w[0]);G.group([(z,sk) for z in handp(w,aa,kind,ha,1 if bend>0 else -1)]+[(tube([polar(w,d,8),w],[r[2]+1,r[2]],False),sk)],lw=G.lw*.92)
    cf=polar(w,d,15);G.group([(tube([s,e,cf],list(r),cap=(1,0)),cl)],[(tube([add(s,(-5,r[0]*.7)),add(e,(-3,r[1]*.75)),add(cf,(-2,r[2]*.7))],[r[0]*.6,r[1]*.6,r[2]*.6]),cd)],root=[(s[0]-(6 if h[0]>s[0] else -6),s[1]+6,r[0]*1.25)]);return w,aa
def bein5(G,h,f,cl,cd,sch='#1E1B33',r=(20,16,13),d=1,s=1.):
    from cast import shoe
    L=max(20.,(abs(h[1])-26*s)*.52+2);an=add((f[0],f[1]),rot((-4*d,-26*s),f[2]));k,e,_=ik(h,an,L,L,-d,1.3);G.group([(shoe(f[0],f[1],f[2],d,s),sch)]);G.group([(tube([h,k,e],list(r)),cl)],[(tube([add(h,(-r[0]*.5,0)),add(k,(-r[1]*.6,0)),add(e,(-r[2]*.6,0))],[r[0]*.5,r[1]*.5,r[2]*.5]),cd)],root=[(h[0],h[1],r[0]*1.2)])
def aug5(G,x,y,a,b,q,sk,gap=None,lw=None,weiss='#FFFDF4'):
    c=G.c;lw=lw or G.lw;gap=gap or a*1.04
    for i,sg in enumerate((-1,1)):
        X=x+sg*gap;A,B=a*q['eye'],b*q['eye'];E=ell(X,y,A,B);G.fill(E,weiss)
        def in_():
            r=a*.34*q['pr'];G.fill(ell(X+q['px']*(A-r-1),y+q['py']*(B-r-1),r,r*1.15),INK);L=q['lid'][i]
            if L>-.5 and (L>.01 or q['ang']): g=q['ang']*sg*.5;yy=y-B+L*2*B;G.fill(poly([(X-60,y-90),(X+60,y-90),(X+60,yy-g*30),(X-60,yy+g*30)]),mixc(sk,'#3A2050',.22));G.line([(X-A-4,yy+g*(A+4)*.5),(X+A+4,yy-g*(A+4)*.5)],lw*.75,taper=(1,1))
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.62))
def mund5(G,x,y,q,s=1.,lip=INK):
    m=q['mouth'];J=q['J'];l=G.lw*.75
    if m=='zu': G.line([(x-14*s,y),(x,y+2),(x+14*s,y-1)],l,lip)
    elif m=='runter': G.line([(x-16*s,y+7*s),(x,y-2*s),(x+16*s,y+7*s)],l,lip)
    elif m=='smile': G.line([(x-17*s,y-5*s),(x,y+5*s),(x+18*s,y-6*s)],l,lip)
    elif m=='wob': G.line([(x-18*s,y+3*s),(x-6*s,y-4*s),(x+6*s,y+4*s),(x+18*s,y-3*s)],l,lip)
    elif m=='o': G.group([(ell(x,y+3*s,8*s*J,11*s*J),'#4A1730')],lw=l)
    elif m=='zaehne': G.group([(blob([(x-24*s,y-9*s,0),(x,y-11*s),(x+24*s,y-9*s,0),(x+20*s,y+12*s*J),(x,y+15*s*J),(x-20*s,y+12*s*J)]),'#FFFDF4')],[(tube([(x-30*s,y+2),(x+30*s,y+2)],[1.6,1.6],False),INK)]+[(tube([(x+u*s,y-20*s),(x+u*s,y+26*s)],[1.4,1.4],False),INK) for u in(-12,0,12)],lw=l)
    else: G.group([(blob([(x-22*s,y-10*s,0),(x,y-13*s),(x+22*s,y-10*s,0),(x+19*s,y+18*s*J),(x,y+30*s*J),(x-19*s,y+18*s*J)]),'#4A1730')],[(ell(x,y+30*s*J,15*s,12*s*J),'#D95A62'),(R4(x-14*s,y-18*s,28*s,12*s),'#FFFDF4')],lw=l)
# ------------------------------------------------------------------ they
def hals(c,q,lw=6.,t=0):
    q={**P5,'kopf':(26.,-640.),'mitte':None,**q};G=Pic(c,lw);st(c,q);J,JD,T,TD,S='#D9A13B','#A8702E','#4B3F72','#332A55','#F2C6A0';dy=q['dy'];Y=lambda y:y+dy
    hang(q,92,-196)
    for sg,k in((-1,'fl'),(1,'fr')): bein5(G,(sg*24,Y(-196)),add(q[k][:2],(sg*0,0))+(q[k][2],),T if sg>0 else mixc(T,TD,.6),TD)
    kx,ky=q['kopf'];ky+=dy;n0=(0,Y(-356));m=q['mitte'] or ((n0[0]+kx)*.5-14,(n0[1]+ky)*.5);G.group([(tube([n0,m,(kx,ky+20)],[21,18,17]),S)],[(tube([add(n0,(-11,0)),add(m,(-10,0)),(kx-9,ky+30)],[10,8,8]),mixc(S,'#9A4A50',.45))])
    if not q.get('armv'): q['hl'] and arm5(G,(-62,Y(-338)),q['hl'],J,JD,S,q['kl'],q['al'],(92,90),q['bl'],tk=q['tk']&1)
    G.group([(blob([(-60,Y(-186),0),(-54,Y(-260)),(-72,Y(-340)),(-40,Y(-366)),(0,Y(-370)),(40,Y(-366)),(72,Y(-340)),(54,Y(-260)),(60,Y(-186),0)]),J)],[(blob([(-100,Y(-170),0),(-100,Y(-400),0),(-30,Y(-380)),(-26,Y(-280)),(-12,Y(-170),0)]),JD),(poly([(-20,Y(-376)),(20,Y(-376)),(0,Y(-300))]),'#F6F1E6')]);sw=8*sin(t*.12);G.group([(blob([(-8,Y(-362),0),(8,Y(-362),0),(13+sw*.6,Y(-240)),(sw,Y(-214),0),(-11+sw*.6,Y(-240))]),'#2F8F8A')],lw=lw*.85)
    q['hr'] and arm5(G,(62,Y(-338)),q['hr'],J,JD,S,q['kr'],q['ar'],(92,90),q['br'],tk=q['tk']&2)
    c.save();c.translate(kx,ky);c.rotate(math.degrees(q['tilt']));G.group([(ell(-42,2,9,13),S)],lw=lw*.8);G.group([(blob([(-40,-30),(-44,10),(-26,44),(0,52),(26,44),(44,10),(40,-30),(0,-50)]),S)],[(blob([(-70,-70,0),(-20,-50),(-24,10),(-6,70,0),(-70,70,0)]),mixc(S,'#9A4A50',.45))]);[G.line([(k*9,-48),(k*13+4,-66-5*abs(k)),(k*17+10,-60)],5.,'#4A3040',(.8,.2)) for k in(-1,0,1)];aug5(G,2,-10,15,18,q,S);G.group([(blob([(-4,4,0),(8,2),(30,16),(26,30),(8,30),(-6,20)]),mixc(S,'#E77A66',.4))],lw=lw*.8);mund5(G,2,38,q,.8);c.restore();c.restore()
def wolke(c,q,lw=6.,t=0):
    q={**P5,**q};hang(q,112,-104);G=Pic(c,lw);st(c,q);dy=q['dy'];Y=lambda y:y+dy;B,BD,S,H,HD='#7A4FB0','#54307E','#9A6448','#F48FB4','#C95A92'
    for sg,k in((-1,'fl'),(1,'fr')): bein5(G,(sg*30,Y(-84)),(q[k][0]*.8,q[k][1]*.6,q[k][2]),S,mixc(S,'#3A2050',.4),'#D9405A',(17,14,11),1,.8)
    q['hl'] and arm5(G,(-74,Y(-190)),q['hl'],B,BD,S,q['kl'],q['al'],(62,60),q['bl'],tk=q['tk']&1)
    G.group([(blob([(-92,Y(-74),0),(-98,Y(-150)),(-60,Y(-222)),(60,Y(-222)),(98,Y(-150)),(92,Y(-74),0),(0,Y(-60))]),B)],[(blob([(-140,Y(-50),0),(-140,Y(-240),0),(-44,Y(-220)),(-50,Y(-130)),(0,Y(-50),0)]),BD)]+[(ell(0,Y(-160+k*38),7,7),'#F4C04A') for k in(0,1)])
    kx,ky=q['kx'],q['ky']+dy;c.save();c.translate(kx,ky-300);c.rotate(math.degrees(q['tilt']));b=3*sin(t*.2);G.group([(ell(118*cos(a)*.62,-34+112*sin(a)*.62,66+b*sin(a*3+t*.1),62),H) for a in np.arange(0,2*pi,pi/4)]+[(ell(0,-34,90,86),H)],[(ell(-90,10,70,130),HD),(ell(-60,-60,16,12),HD),(ell(30,-104,15,11),HD),(ell(72,-52,13,10),HD)])
    G.group([(blob([(-50,-24),(-46,16),(-22,44),(0,48),(22,44),(46,16),(50,-24),(0,-44)]),S)],[(blob([(-80,-60,0),(-26,-50),(-28,10),(-4,60,0),(-80,60,0)]),mixc(S,'#3A2050',.4))]);aug5(G,0,-10,16,17,q,S);[G.line([(sg*17-14,-30-q['brow']),(sg*17,-35-q['brow']),(sg*17+14,-31-q['brow'])],5.,'#C95A92',(.5,.5)) for sg in(-1,1)];G.group([(ell(0,12,9,8),mixc(S,'#D9405A',.4))],lw=lw*.7);mund5(G,0,30,q,.7,'#D9405A');[G.group([(ell(sg*50,30,8,11),'#F4C04A')],lw=lw*.6) for sg in(-1,1)];c.restore()
    q['hr'] and arm5(G,(74,Y(-190)),q['hr'],B,BD,S,q['kr'],q['ar'],(62,60),q['br'],tk=q['tk']&2);c.restore()
def glas_(c,q,lw=6.,t=0):
    q={**P5,'wasser':0.,'fx':0.,'fy':0.,'fd':1,**q};hang(q,84,-182);G=Pic(c,lw);st(c,q);dy=q['dy'];Y=lambda y:y+dy;B,BD='#2F7F9A','#1F5672'
    for sg,k in((-1,'fl'),(1,'fr')): bein5(G,(sg*22,Y(-186)),q[k],B if sg>0 else mixc(B,BD,.6),BD,'#7A4A30')
    q['hl'] and arm5(G,(-58,Y(-312)),q['hl'],B,BD,'#F6F1E6',q['kl'],q['al'],(84,82),q['bl'],tk=q['tk']&1)
    G.group([(blob([(-54,Y(-176),0),(-50,Y(-240)),(-68,Y(-312)),(-36,Y(-338)),(36,Y(-338)),(68,Y(-312)),(50,Y(-240)),(54,Y(-176),0)]),B)],[(blob([(-100,Y(-160),0),(-100,Y(-360),0),(-26,Y(-350)),(-24,Y(-260)),(-10,Y(-160),0)]),BD),(poly([(-22,Y(-344)),(22,Y(-344)),(0,Y(-270))]),'#F6F1E6'),(poly([(-8,Y(-334)),(8,Y(-334)),(5,Y(-262)),(-5,Y(-262))]),'#E8505A')])
    q['hr'] and arm5(G,(58,Y(-312)),q['hr'],B,BD,'#F6F1E6',q['kr'],q['ar'],(84,82),q['br'],tk=q['tk']&2)
    c.save();c.translate(q['kx'],Y(-420)+q['ky']);c.rotate(math.degrees(q['tilt']));K=ell(0,0,86,82);G.group([(tube([(-40,84),(40,84)],[9,9]),'#8FC4D0')],lw=lw*.9);G.fill(K,'#DDF3F7')
    def in_():
        w=q['wasser'];G.fill(poly([(-120,-34-w*110),(120,-34+w*110),(120,120),(-120,120)]),'#6CC5E8');G.line([(-120,-34-w*110),(120,-34+w*110)],5.,'#FFFFFF',(1,1),sm=False);G.fill(ell(-40,40,70,60),'#4AA3D0',.45);[G.fill(ell(-34+22*i,30-((t*2.2+i*31)%80),5,5),'#E8F8FC') for i in range(3)]
        c.save();c.translate(q['fx']*30,14+q['fy']*24+3*sin(t*.16));c.scale(q['fd'],1);tl=8*sin(t*.5);G.group([(blob([(-26,0),(-58,-26+tl,0),(-50,0),(-58,26+tl,0)]),'#F28A3A'),(blob([(-34,0),(-8,-30),(30,-22),(46,4),(28,28),(-8,30)]),'#F7A03A')],[(blob([(-70,50,0),(-40,10),(0,20),(50,12),(60,60,0)]),'#D96A2E')],lw=lw*.8)
        E=ell(20,-6,14,15);G.fill(E,'#FFFDF4');G.clip(E,lambda:(G.fill(ell(20+q['px']*7*q['fd'],-6+q['py']*7,6*q['pr'],7*q['pr']),INK),q['lid'][0]>.02 and G.fill(R4(0,-30,44,9+30*q['lid'][0]),'#E08A3A')));c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.55));mund5(G,34,14,{**q,'J':q['J']*.8},.55);c.restore()
    G.clip(K,in_);c.drawPath(K,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*1.1));G.line([(-56,-30),(-40,-56),(-14,-68)],10.,'#FFFFFF',(.3,.3),a=.8);G.group([(tube([(-48,-74),(48,-74)],[9,9]),'#CDEBF2')],lw=lw*.9);c.restore();c.restore()
def kakt(c,q,lw=6.,t=0):
    q={**P5,'arme':(1.,1.),**q};G=Pic(c,lw);st(c,q);dy=q['dy'];Y=lambda y:y+dy;K,KD,KL='#4FAE6A','#2C7A54','#A9E08A';from cast import shoe
    for sg,k in((-1,'fl'),(1,'fr')): f=q[k];G.group([(tube([(sg*30,Y(-30)),(f[0]*.8,f[1]*.5-14)],[11,10]),'#6E4A5A')],lw=lw*.9);G.group([(shoe(f[0]*.8,f[1]*.5,f[2],1,.8),'#3A2F5E')])
    def arm_(sg,u,h):                                            # it can only lift them, that's how it's made
        y0=-286 if sg<0 else -250;x=sg*112;top=y0-56-46*u;P=[(sg*52,Y(y0)),(x-sg*10,Y(y0)),(x,Y(y0-14)),(x,Y(top))] if h is None else [(sg*52,Y(y0)),(lerp(sg*52,h[0],.5)+sg*30,Y(y0)),(h[0],h[1])];q['tk']&(1 if sg<0 else 2) and ticket5(G,add(P[-1],(0,-40)),.1*sg);G.group([(tube(P,[25,24,23,21] if len(P)==4 else [24,23,21]),K)],[(tube([add(p,(-9,9)) for p in P],[11]*len(P)),KD)]);[G.line([add(P[-1],(k*11,4)),add(P[-1],(k*16,-9))],3.4,'#F6F1D0',(1,.4)) for k in(-1,0,1)]
    arm_(-1,q['arme'][0],q['hl']);arm_(1,q['arme'][1],q['hr'])
    G.group([(blob([(-60,Y(-130),0),(-64,Y(-300)),(-56,Y(-390)),(0,Y(-436)),(56,Y(-390)),(64,Y(-300)),(60,Y(-130),0)]),K)],[(blob([(-100,Y(-120),0),(-100,Y(-450),0),(-26,Y(-430)),(-32,Y(-280)),(-24,Y(-120),0)]),KD),(tube([(34,Y(-400)),(42,Y(-290)),(38,Y(-150))],[5,6,5]),KL)])
    for i,(x,y) in enumerate(((-50,-200),(-44,-250),(50,-210),(56,-300),(-58,-330),(46,-380),(-40,-400),(0,-180),(20,-230),(-14,-250))): G.line([(x-7,Y(y-6)),(x,Y(y)),(x+7,Y(y-7))],3.4,'#F6F1D0',(.4,.4),sm=False)
    c.save();c.translate(q['kx'],Y(-336)+q['ky']);aug5(G,2,0,15,16,q,K);[G.line([(sg*16-12,-24-q['brow']),(sg*16+12,-24-q['brow'])],6.,KD,(.6,.6)) for sg in(-1,1)];mund5(G,2,38,q,.8);c.restore()
    c.save();c.translate(6,Y(-436));c.rotate(6*sin(t*.09));G.group([(ell(20*cos(a),-14+15*sin(a),14,12),'#F27AA8') for a in np.arange(0,2*pi,2*pi/5)]+[(ell(0,-14,10,9),'#F4C04A')],lw=lw*.75);c.restore()
    G.group([(poly([(-86,Y(-146)),(86,Y(-146)),(66,Y(-22)),(-66,Y(-22))]),'#D9764A')],[(poly([(-120,Y(-160)),(-34,Y(-160)),(-26,Y(-10)),(-120,Y(-10))]),'#A84E3A')]);G.group([(rrect(-98,Y(-168),196,36,8),'#E88A5A')],[(R4(-110,Y(-150),240,30),'#B85A40')]);c.restore()
def krake(c,q,lw=6.,t=0):
    """arme: eight places its arms go to. what isn't said hangs"""
    q={**P5,'arme':None,**q};G=Pic(c,lw);st(c,q);dy=q['dy'];Y=lambda y:y+dy;K,KD,KL='#F0705A','#B8405A','#FFD0B8';A=q['arme'] or [(-150,-6),(-96,0),(-40,0),(30,0),(84,0),(140,-6),(-170,-90),(166,-90)]
    def arm_(i,p):
        sg=-1 if i in(0,1,2,6) else 1;s=(sg*(18+13*(i%4)),Y(-172));w=12*sin(t*.14+i*1.3);d=hypot(p[0]-s[0],p[1]-s[1]);up=p[1]<Y(-260);m1=(lerp(s[0],p[0],.3)+sg*(46 if not up else 60),lerp(s[1],p[1],.22)+(30 if up else -6)+w*.4);m2=(lerp(s[0],p[0],.72)+sg*(20 if not up else 22)+w,lerp(s[1],p[1],.70));e=polar(p,(-pi/2 if up else (0 if sg>0 else pi)),20);P=[s,m1,m2,p,e];G.group([(tube(P,[24,19,14,10,6]),K if i%2 else mixc(K,KD,.35))],[(tube([add(a,(-6,8)) for a in P],[11,8,6,4,2]),KD)],root=[(s[0],s[1]-10,24)])
        Q=spline(P,20.);[G.fill(ell(Q[k][0]+4,Q[k][1]+3,4.6*(1-k/len(Q))+1.4,3.6*(1-k/len(Q))+1.2),KL) for k in range(3,len(Q)-2,2)]
    for i in sorted(range(8),key=lambda i:i%2): arm_(i,A[i])
    c.save();c.translate(q['kx'],Y(-170)+q['ky']);c.rotate(math.degrees(q['tilt']));G.group([(blob([(-70,20,0),(-74,-50),(-102,-130),(-84,-214),(0,-250),(84,-214),(102,-130),(74,-50),(70,20,0),(0,34)]),K)],[(blob([(-160,60,0),(-160,-270,0),(-50,-250),(-62,-120),(-30,-20),(0,60,0)]),KD),(ell(48,-190,22,14,.5),KL,.8),(ell(74,-160,9,7),KL,.8)]);aug5(G,0,-54,25,28,q,K);mund5(G,0,0,q,.9);c.restore();c.restore()
def kasten(c,q,lw=6.,t=0):
    q={**P5,**q};G=Pic(c,lw);st(c,q);dy=q['dy'];Y=lambda y:y+dy;hang(q,212,-196);B,BD,S,SD,T,TD='#3F74C0','#2A4E8E','#C98A5E','#96583F','#5E6A7E','#3E475C'
    for sg,k in((-1,'fl'),(1,'fr')): bein5(G,(sg*54,Y(-160)),(q[k][0]+sg*20,q[k][1],q[k][2]),T if sg>0 else mixc(T,TD,.6),TD,'#2B2A3E',(36,27,20),1,1.15)
    q['hl'] and arm5(G,(-172,Y(-372)),q['hl'],S,SD,S,q['kl'],q['al'],(104,98),q['bl'],(44,34,22),1.35,q['tk']&1)
    G.group([(ell(0,Y(-462),44,40),S)]) if 0 else None;G.group([(blob([(-92,Y(-146),0),(-116,Y(-240)),(-186,Y(-330)),(-180,Y(-412)),(-90,Y(-440)),(0,Y(-446)),(90,Y(-440)),(180,Y(-412)),(186,Y(-330)),(116,Y(-240)),(92,Y(-146),0)]),S)],[(blob([(-240,Y(-120),0),(-240,Y(-460),0),(-110,Y(-450)),(-96,Y(-300)),(-40,Y(-120),0)]),SD),(blob([(-120,Y(-130),0),(-112,Y(-250)),(-130,Y(-330)),(-86,Y(-460),0),(-50,Y(-460),0),(-40,Y(-404)),(40,Y(-404)),(50,Y(-460),0),(86,Y(-460),0),(130,Y(-330)),(112,Y(-250)),(120,Y(-130),0)]),B),(blob([(-160,Y(-120),0),(-160,Y(-340),0),(-84,Y(-330)),(-70,Y(-230)),(-20,Y(-120),0)]),BD)])
    c.save();c.translate(q['kx'],Y(-476)+q['ky']);c.rotate(math.degrees(q['tilt']));G.group([(blob([(-34,-34),(-36,8),(-26,34),(0,40),(26,34),(36,8),(34,-34),(0,-46)]),S)],[(blob([(-60,-60,0),(-18,-50),(-20,0),(-4,60,0),(-60,60,0)]),SD)]);G.group([(blob([(-37,-20,0),(-40,-44),(0,-60),(40,-44),(37,-20,0),(0,-28)]),'#E8B03A')],lw=lw*.85);aug5(G,0,-4,11,12,q,S);G.line([(-26,-18-q['brow']),(26,-18-q['brow'])],8.,'#A8702E',(1,1));mund5(G,0,22,q,.62);c.restore()
    q['hr'] and arm5(G,(172,Y(-372)),q['hr'],S,SD,S,q['kr'],q['ar'],(104,98),q['br'],(44,34,22),1.35,q['tk']&2);c.restore()
def bassist(c,q,lw=6.,t=0):
    q={**P5,**q};G=Pic(c,lw);st(c,q);dy=q['dy'];Y=lambda y:y+dy;B,BD,S='#8A4A34','#5E2C2A','#F0BC93'
    for sg,k in((-1,'fl'),(1,'fr')): bein5(G,(40+sg*18,Y(-180)),(40+q[k][0]*.9,q[k][1],q[k][2]),'#2B2F5E',"#1B1E42",'#1E1B33',(17,14,12))
    G.group([(blob([(6,Y(-160),0),(0,Y(-330)),(40,Y(-372)),(82,Y(-330)),(78,Y(-160),0)]),'#F6F1E6')],[(R4(-20,Y(-350+k*36),140,16),'#C8333F') for k in range(6)])
    c.save();c.translate(66+q['kx'],Y(-420)+q['ky']);c.rotate(math.degrees(q['tilt']));G.group([(tube([(-14,60),(0,20)],[14,14]),S)]);G.group([(blob([(-38,-30),(-42,10),(-24,44),(0,50),(24,44),(42,10),(38,-30),(0,-46)]),S)],[(blob([(-70,-60,0),(-18,-50),(-20,0),(-4,70,0),(-70,70,0)]),mixc(S,'#9A4A50',.45))]);aug5(G,2,-8,14,16,q,S);G.group([(blob([(0,2,0),(22,16),(18,28),(0,26)]),mixc(S,'#E77A66',.4))],lw=lw*.8);G.line([(-14,34),(2,30),(20,34)],8.,'#3A2A44',(.3,.3));mund5(G,2,42,q,.6);G.group([(blob([(-48,-26,0),(-62,-44),(-20,-70),(40,-64),(54,-36),(46,-26,0)]),'#C8333F')],[(blob([(-90,-10,0),(-90,-90,0),(-20,-70),(-24,-20,0)]),'#8C2440')]);G.line([(2,-68),(6,-80)],6.,INK,(1,1));c.restore()
    c.save();c.translate(-70,Y(0));c.rotate(-4+2*sin(t*.07));G.group([(blob([(-22,-540),(-30,-430),(-86,-380),(-92,-300),(-70,-240),(-104,-170),(-104,-60),(-50,-8),(50,-8),(104,-60),(104,-170),(70,-240),(92,-300),(86,-380),(30,-430),(22,-540),(0,-552)]),B)],[(blob([(-160,20,0),(-160,-600,0),(-8,-560),(-14,-430),(-56,-360),(-36,-240),(-66,-150),(-40,20,0)]),BD),(blob([(40,-350),(64,-310),(52,-270),(48,-310)]),'#B8704A')]);[G.group([(rrect(92,y,22,34,5),'#F4C04A')],lw=lw*.7) for y in(-150,-100)];c.restore()
    h=q['hr'] or (-96,-250);arm5(G,(66,Y(-326)),(h[0],h[1]+dy*(q['hr'] is None)),'#F6F1E6','#B9B6CE',S,q['kr'],q['ar'],(92,90),q['br'],tk=q['tk']&2);c.restore()
def ballon(c,x,y,r=62.,sq=1.,a=0.,schnur=None,lw=5.,cl='#E8333F',cd='#A81E3E'):
    G=Pic(c,lw)
    if schnur: G.line([(x,y+r*1.1),((x+schnur[0])/2+14,(y+r+schnur[1])/2),schnur],3.4,'#F6F1E6',(1,1))
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(1/max(.2,sq),sq);G.group([(poly([(-10,r*1.12),(10,r*1.12),(0,r*.96)]),cl)],lw=lw*.8);G.group([(blob([(0,-r),(r*.94,-r*.2),(r*.6,r*.66),(0,r),(-r*.6,r*.66),(-r*.94,-r*.2)]),cl)],[(blob([(-r*2,-r*2,0),(-r*.3,-r),(-r*.55,0),(0,r*1.1,0),(-r*2,r*2,0)]),cd)]);G.line([(r*.36,-r*.6),(r*.58,-r*.24)],r*.16,'#FFFFFF',(.4,.4),a=.85);c.restore()
def kind(c,q,lw=6.,t=0):
    q={**P5,**q};G=Pic(c,lw);st(c,q);dy=q['dy'];Y=lambda y:y+dy;hang(q,62,-62);B,BD,S='#7AC24F','#4A8A3E','#F2C6A0'
    for sg,k in((-1,'fl'),(1,'fr')): bein5(G,(sg*18,Y(-64)),(q[k][0]*.6,q[k][1]*.5,q[k][2]),S,mixc(S,'#9A4A50',.45),'#E8505A',(14,12,10),1,.72)
    q['hl'] and arm5(G,(-40,Y(-126)),q['hl'],B,BD,S,q['kl'],q['al'],(46,44),q['bl'],(14,12,10),.72,q['tk']&1)
    G.group([(blob([(-46,Y(-46),0),(-44,Y(-120)),(0,Y(-148)),(44,Y(-120)),(46,Y(-46),0)]),B)],[(blob([(-90,Y(-30),0),(-90,Y(-160),0),(-18,Y(-150)),(-20,Y(-90)),(-6,Y(-30),0)]),BD)])
    c.save();c.translate(q['kx'],Y(-196)+q['ky']);c.rotate(math.degrees(q['tilt']));[G.group([(ell(sg*60,4,12,15),S)],lw=lw*.8) for sg in(-1,1)];G.group([(ell(0,0,62,56),S)],[(ell(-60,20,50,80),mixc(S,'#9A4A50',.4)),(ell(34,22,12,8),'#F09A8E')]);aug5(G,0,-2,17,19,q,S);G.group([(ell(0,14,7,6),mixc(S,'#E77A66',.45))],lw=lw*.7);mund5(G,0,32,q,.72);q['mouth']=='smile' and G.group([(R4(-6,32,12,12),'#FFFDF4')],lw=lw*.55);G.group([(blob([(-60,-18,0),(-52,-56),(0,-76),(52,-56),(60,-18,0),(0,-28)]),'#3F74C0')],[(blob([(-20,-90,0),(-16,-10,0),(14,-10,0),(18,-90,0)]),'#F4C04A'),(blob([(-80,-10,0),(-80,-90,0),(-34,-70),(-36,-10,0)]),'#2A4E8E')]);k=cos(t*.6);G.line([(0,-74),(0,-86)],5.,INK,(1,1));G.group([(ell(24*k,-88,24*abs(k)+3,6),'#E8505A'),(ell(-24*k,-88,24*abs(k)+3,6),'#F6F1E6')],lw=lw*.7);c.restore()
    q['hr'] and arm5(G,(40,Y(-126)),q['hr'],B,BD,S,q['kr'],q['ar'],(46,44),q['br'],(14,12,10),.72,q['tk']&2);c.restore()
def maulwurf(c,q,lw=6.,t=0):
    """about 190 tall in its own measure, draw it at .55. glasses, coat, hat, case. it's in no hurry. rs: its back to us"""
    q={**P5,'hut':(0.,0.,0.),'uhr':0,'koffer':True,'rs':0,'glanz':0.,**q};G=Pic(c,lw);st(c,q);dy=q['dy'];Y=lambda y:y+dy;M,MD,F,FD='#F7C531','#C98A1E','#5A4258','#3A2A44';yw=q['yaw']
    for sg,k in((-1,'fl'),(1,'fr')): f=q[k];G.group([(blob([(f[0]*.7+sg*4-20,f[1]*.5,0),(f[0]*.7+sg*4-20,f[1]*.5-14),(f[0]*.7+sg*4+6,f[1]*.5-20),(f[0]*.7+sg*4+30,f[1]*.5-8),(f[0]*.7+sg*4+30,f[1]*.5,0)]),'#E8505A')],lw=lw*.85)
    if q['koffer']: hx,hy=q['hl'] or (-66,-46);c.save();c.translate(hx,hy+dy);c.rotate(4*sin(t*.4)*(q['dy']!=0));G.group([(tube([(-12,4),(-10,-6),(10,-6),(12,4)],[4,4,4,4]),'#F4C04A')],lw=lw*.7);G.group([(rrect(-36,2,72,46,8),'#8A5638')],[(R4(-40,24,80,40),'#5E3632'),(R4(-6,10,12,12),'#F4C04A')],lw=lw*.9);c.restore()
    G.group([(blob([(-54,Y(-12),0),(-58,Y(-70)),(-40,Y(-116)),(40,Y(-116)),(58,Y(-70)),(54,Y(-12),0),(0,Y(-4))]),M)],[(blob([(-90,Y(10),0),(-90,Y(-130),0),(-20,Y(-120)),(-28,Y(-60)),(-6,Y(10),0)]),MD)]+([(ell(yw*20,Y(-70+k*30),5,5),'#8A5638') for k in(0,1)] if not q['rs'] else []))
    hl=q['hl'] or (-66,-46);G.group([(tube([(-44,Y(-84)),(-64,Y(-62)),(hl[0],hl[1]+dy)],[13,12,10]),M),(ell(hl[0],hl[1]+dy,12,11),'#F09A9A')],[(tube([(-50,Y(-76)),(-70,Y(-54)),(hl[0]-8,hl[1]+8+dy)],[6,6,5]),MD)])
    c.save();c.translate(q['kx'],Y(-138)+q['ky']);c.rotate(math.degrees(q['tilt']));X=yw*18;G.group([(blob([(-50,20),(-54,-16),(-34,-50),(0,-58),(34,-50),(54,-16),(50,20),(0,38)]),F)],[(blob([(-90,50,0),(-90,-70,0),(-18,-60),(-28,-10),(-4,50,0)]),FD)])
    if not q['rs']:
        G.group([(blob([(X*1.5-20,6),(X*1.5,-4),(X*1.5+20,6),(X*2+12,24),(X*2,28),(X*2-12,24)]),'#B08A9A')],lw=lw*.8);G.group([(ell(X*2.2,16,11,9),'#F27A98')],lw=lw*.75)
        for i,sg in enumerate((-1,1)):
            x=X+sg*24*(1-.12*abs(yw));E=ell(x,-12,23,23);G.fill(E,'#F2FBFF');q_=q;L=q['lid'][i];G.clip(E,lambda:(G.fill(ell(x+q['px']*12,-12+q['py']*12,5.4*q['pr'],6.4*q['pr']),INK) if L<.9 else G.line([(x-14,-10),(x,-5),(x+14,-10)],lw*.8,taper=(1,1)),q['glanz']>0 and G.fill(R4(x-30,-40,60,60),'#FFF3C2',q['glanz']),G.fill(poly([(x-2,-40),(x+12,-40),(x-8,20),(x-22,20)]),'#FFFFFF',.30)));c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*1.25))
        G.line([(X-4,-14),(X+4,-14)],lw,INK,(1,1));m=q['mouth'];m!='zu' and mund5(G,X*1.8,34,q,.5)
    hx,hy,hr=q['hut'];c.translate(hx,-50+hy);c.rotate(math.degrees(hr));G.group([(blob([(-34,0,0),(-32,-30),(0,-42),(32,-30),(34,0,0)]),'#2B2A3E'),(ell(0,0,52,10),'#2B2A3E')],[(tube([(-36,-9),(36,-9)],[5,5],False),'#D9405A')],lw=lw*.9);c.restore()
    h=q['hr'] or (62,-52);G.group([(tube([(44,Y(-86)),((44+h[0])/2+14,(Y(-86)+h[1]+dy)/2+8),(h[0],h[1]+dy)],[13,12,10]),M),(ell(h[0],h[1]+dy,12,11),'#F09A9A')],[(tube([(40,Y(-76)),((44+h[0])/2+8,(Y(-86)+h[1]+dy)/2+18),(h[0]-4,h[1]+dy+8)],[6,6,5]),MD)])
    if q['uhr']: p=(h[0]+2,h[1]+dy-16);G.group([(ell(*p,17,17),'#F4C04A')],lw=lw*.8);G.fill(ell(*p,12,12),'#FFFDF4');G.line([p,polar(p,-1.9,9)],3.,INK,(1,1));G.line([p,polar(p,-.3,7)],3.,INK,(1,1))
    c.restore()
WER=dict(hals=hals,wolke=wolke,glas=glas_,kakt=kakt,krake=krake,kasten=kasten,bass=bassist,kind=kind)
if __name__=='__main__':
    from cast import schaffner
    S=skia.Surface(2900,1700);c=S.getCanvas();c.clear(col('#5E8C9C'));X=[180,480,760,1060,1400,1860,2300,2620]
    for i,(k,f) in enumerate(WER.items()):
        for r,q in enumerate((dict(hl=(-100,-240),hr=(100,-240)),dict(mouth='schrei',lid=(-1,-1),pr=.6,eye=1.15,hl=(-120,-430 if k not in('kind','wolke') else -240),hr=(120,-430 if k not in('kind','wolke') else -240),kl='offen',kr='offen',brow=10,J=1.2,**lauf5(.3)))):
            c.save();c.translate(X[i],800+r*820);f(c,q,t=i*7);c.restore()
    c.save();c.translate(60+20,800);schaffner(c,dict());c.restore()
    for i,q in enumerate((dict(),dict(uhr=1,hr=(40,-100),py=.6,px=.4),dict(yaw=.8,hut=(0,-26,.2)),dict(rs=1))): c.save();c.translate(2780,300+i*300);maulwurf(c,q);c.restore()
    ballon(c,2560,300,62,1.,.1,(2570,560));a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];cv2.imwrite('/tmp/cast5.jpg',cv2.resize(a,None,fx=.65,fy=.65,interpolation=3),[1,90])
