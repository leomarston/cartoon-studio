"""st_set.py: Stickup. A town on the water: a ferry, a tram, roofs. No lines round the town, only light and shadow. python3 st_set.py -> /tmp/stset.jpg"""
from st_cast import *
def lin(c,p,y0,y1,cls,pos=None): c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[col(q) if isinstance(q,str) else col(*q) for q in cls],pos)))
R_=lambda x,y,w,h:rrect(x,y,w,h,0)
# ------------------------------------------------------------------ the ferry
HU,HUD,WHT,WHD='#25304F','#182038','#FFF6E6','#D3C6B8';FG,FGD,FGL='#4FC24A','#2F8F3C','#9BEA6A';GLS,GLSL='#3E7FA8','#8FD0E6'
FE0=dict(at=(0.,0.),face=1,s=1.,rot=0.,g=0.,ey=0.,lg=0.,hf=(-300.,150.),ff=(420.,150.),hk=0.,m=0.,px=.2,py=0.,lid=0.,tongue=None,sx=1.,sy=1.,smoke=1,brow=0.,st=1,kap=None,happy=0,win=0.,pr=1.)
def ferry(c,q,lw=6.,t=0,riders=None):
    """side on, bow to the right, (0,0) in the middle of the waterline. g: how green, ey: eyes, lg: legs, hf ff: where the feet are"""
    q={**FE0,**q};G=Pic(c,lw,(1.3,2.));c.save();c.translate(*map(float,q['at']));c.rotate(q['rot']);c.scale(q['face']*q['s']*q['sx'],q['s']*q['sy']);g=q['g'];hu,hd=mixc(HU,FG,g),mixc(HUD,FGD,g);e=q['ey'];L=q['lg'];m=q['m']
    def leg(hip,knee,foot,r,back,cl,cd):
        k=(hip[0]+(knee[0]-hip[0])*L,hip[1]+(knee[1]-hip[1])*L);f=(hip[0]+(foot[0]-hip[0])*L,hip[1]+(foot[1]-hip[1])*L);d=1 if foot[0]>=hip[0]-400 else -1
        toes=[(tube([f,(f[0]+(46+i*4)*cos(a),f[1]+(46+i*4)*sin(a))],[12*L+2,9*L+2],False),cl) for i,a in enumerate((-.32,.02,.34))]+[(ell(f[0]+(50+i*4)*cos(a),f[1]+(50+i*4)*sin(a),13*L+1,12*L+1),FGL) for i,a in enumerate((-.32,.02,.34))]
        G.group(toes+[(tube([hip,k],[r,r*.72]),cl),(tube([k,f],[r*.62,r*.34]),cl)],[(tube([add(hip,(8,r*.4)),add(k,(4,r*.3)),],[r*.5,r*.34]),cd),(ell(*lerpp(hip,k,.45),r*.22,r*.16),cd),(ell(*lerpp(hip,k,.75),r*.14,r*.12),cd)])
    def knee(h,f,l1,l2,s):
        d=min(hypot(f[0]-h[0],f[1]-h[1]),(l1+l2)*.99);a=atan2(f[1]-h[1],f[0]-h[0]);b=math.acos(clamp((l1*l1+d*d-l2*l2)/(2*l1*d+1e-6),-1,1));return polar(h,a+s*b,l1)
    if L>.02: H=(-330.,-10.);f=add(q['hf'],(70,-16));leg(H,knee(H,f,210,230,-1),f,62,1,mixc(FG,FGD,.45),FGD);H=(330.,0.);f=add(q['ff'],(60,-14));leg(H,knee(H,f,110,120,1),f,34,0,mixc(FG,FGD,.45),FGD)
    # smoke stack, mast
    G.group([(B([(-196,-330,0),(-212,-478,0),(-92,-478,0),(-84,-330,0)]),'#FFC83D')],[(B([(-132,-500,0),(-122,-320,0),(-60,-320,0),(-60,-500,0)]),'#E09A1E'),(R_(-230,-486,160,30),'#E8423F'),(R_(-130,-486,60,30),'#B42B35'),(ell(-160,-402,20,20),'#E8423F')])
    ln(c,[(60,-330),(60,-520)],7);ln(c,[(60,-330),(60,-520)],2.6,'#FFFFFF');[ln(c,[(60,-516),(x,-336)],2.4,INK,.7) for x in(-60,190)];c.drawPath(blob([(62,-516,0),(100,-508+4*sin(t*.4)),(134,-514+6*sin(t*.4+1),0),(134,-484+6*sin(t*.4+1),0),(100,-478+4*sin(t*.4)),(62,-484,0)]),G.pt('#E8423F'))
    # top deck
    G.group([(B([(-470,-236,0),(-470,-330,0),(404,-330,0),(430,-236,0)]),WHT)],[(R_(-480,-262,960,40),WHD),(R_(-480,-334,960,15),'#E8423F' if g<.5 else FG)]);wn=lambda x,y,w,h,k=0:(F(c,rrect(x,y,w,h,8),GLS),F(c,inter(rrect(x,y,w,h,8),poly([(x,y),(x+w*.5,y),(x+w*.15,y+h),(x,y+h)])),GLSL),edge(c,rrect(x,y,w,h,8),3.6))
    [wn(-250+i*86,-306,62,40) for i in range(7)];[ln(c,[(-470+i*32,-330),(-470+i*32,-292)],3.4) for i in range(7)];ln(c,[(-474,-292),(-270,-292)],4.5)
    riders and riders(c,G)
    # wheelhouse
    G.group([(B([(176,-330,0),(186,-420,0),(392,-420,0),(410,-330,0)]),WHT)],[(B([(330,-430,0),(346,-320,0),(420,-320,0),(420,-430,0)]),WHD)]);G.group([(B([(164,-418,0),(172,-440,0),(410,-440,0),(424,-418,0)]),'#E8423F' if g<.5 else FG)]);[wn(202+i*64,-406,50,48) for i in range(3)]
    # eyes that weren't there yesterday
    if e>.02:
        for i,(x,y,r) in enumerate(((268,-452,56),(372,-446,64))):
            yy=y+(1-e)*70;r*=e;G.group([(ell(x,yy+r*.25,r*1.22,r*1.12),FG)],[(ell(x+r*.7,yy+r*.7,r*1.1,r*1.1),FGD)]);E=ell(x+4,yy-2,r*.92,r*.90);F(c,E,'#FFF08A');l=q['lid']
            if q['happy'] or l>=.95: ln(c,[(x-r*.7,yy+(6 if not q['happy'] else 10)),(x+4,yy+(r*.35 if not q['happy'] else -r*.3)),(x+r*.8,yy+(6 if not q['happy'] else 10))],8,INK,1.,True);continue
            def ey_(): u,v=x+4+q['px']*r*.34,yy-2+q['py']*r*.34;F(c,ell(u,v,r*.52*q['pr'],r*.34*q['pr']),INK);F(c,ell(u+r*.16,v-r*.12,r*.12,r*.10),'#FFFFFF');l>.02 and F(c,R_(x-r*2,yy-r*3,r*4,r*2+l*r*1.9),FG);l>.02 and ln(c,[(x-r*2,yy-r+l*r*1.9),(x+r*2,yy-r+l*r*1.9)],6)
            G.clip(E,ey_);edge(c,E,lw*.8)
    # main deck and hull
    G.group([(B([(-548,-128,0),(-548,-240,0),(476,-240,0),(520,-128,0)]),WHT)],[(R_(-560,-160,1100,40),WHD),(R_(-560,-244,1100,14),'#E8423F' if g<.5 else FG)]);[wn(-510+i*98,-214,70,50) for i in range(10)]
    if m>.01: # a mouth
        a=m*.52;hinge=(120.,-52.);J=lambda x,y,z=None:rot((x,y),a,hinge)+(() if z is None else (0,));p=B([hinge+(0,),(610,-70,0),J(596,-60,0),J(500,24,0),J(200,34,0)]);G.group([(p,'#8E1F3C')]);G.clip(p,lambda:F(c,ell(*J(430,30),220,70+30*m),'#F0707A'));
        G.group([(B([J(110,-40,0),J(330,-36),J(600,-58,0),J(560,-6),J(500,42,0),J(140,42,0)]),hu)],[(B([J(100,4,0),J(570,4,0),J(500,60,0),J(100,60,0)]),'#C93A45' if g<.5 else FGL)])
        top=B([(-640,-132,0),(690,-150,0),(664,-104),(618,-66,0),(330,-46),(120,-48,0),(-600,-48,0)]);bot=B([(-612,-56,0),(128,-56,0),(128,40,0),(-560,40,0),(-600,0)]);G.group([(top,hu),(bot,hu)],[(R_(-700,4,840,60),'#C93A45' if g<.5 else FGL),(B([(-700,-70,0),(128,-70,0),(128,4,0),(-700,4,0)]),hd,.55),(R_(-700,-136,1500,14),WHT)])
    else:
        G.group([(B([(-640,-132,0),(690,-150,0),(650,-60),(560,42,0),(-560,42,0),(-606,-20)]),hu)],[(R_(-700,4,1500,60),'#C93A45' if g<.5 else FGL),(B([(-700,-70,0),(800,-70,0),(800,4,0),(-700,4,0)]),hd,.55),(R_(-700,-136,1500,14),WHT)]);e>.3 and ln(c,[(130,-52),(330,-48),(520,-54),(626,-78)],7,INK,1.,True)
    if g>.05: [F(c,ell(x,y,r*g,r*.62*g),FGD,.8) for x,y,r in((-520,-84,30),(-420,-40,20),(-300,-96,24),(-160,-60,34),(-40,-100,18),(60,-86,24),(260,-100,22),(560,-108,18))]
    for x in(-440,-180,40): G.group([(ell(x,-92,22,22),'#FFFFFF')],[(ell(x,-92,11,11),hd)]+[(tube([polar((x,-92),a,9),polar((x,-92),a,26)],[6,6],False,(0,0)),'#E8423F') for a in(.8,2.37,3.94,5.5)],lw=lw*.7)
    if L>.02: H=(-370.,10.);f=q['hf'];leg(H,knee(H,f,220,240,-1),f,72,1,FG,FGD);H=(300.,20.);f=q['ff'];leg(H,knee(H,f,116,126,1),f,38,0,FG,FGD)
    if q['st']>0 and g>0: sticker(c,'frog',470,-104,40,.1,1.,.5*(1 if g<1 else .4),lw=4.6)
    if q['tongue']: T_=[(470+m*26,-34+m*40)]+[tuple(p) for p in q['tongue']];G.group([(tube(T_,[30,26,24]+[24]*(len(T_)-3)+[36] if len(T_)>2 else [30,36]),'#F0707A')],[(tube([add(p,(0,8)) for p in T_],[8]*len(T_)),'#C94A62')])
    if q['smoke'] and g<.5: [F(c,ell(-180-i*46-(t*3%46),-520-i*24,20+i*9,16+i*7),'#FFFFFF',.55-.1*i) for i in range(4)]
    c.restore()
def ferryf(c,q,lw=7.,t=0):
    """from the front: what a fly sees last"""
    q={**FE0,**dict(px=0.),**q};G=Pic(c,lw,(1.3,2.));c.save();c.translate(*map(float,q['at']));c.rotate(q['rot']);c.scale(q['s']*q['sx'],q['s']*q['sy']);m=q['m'];g=q['g'];hu,hd=mixc(HU,FG,g),mixc(HUD,FGD,g);L=q['lg'];z=q.get('jump',0.)
    if L>.02:
        for sg in(-1,1): h=(sg*200.,-60.);k=(sg*(430+40*z),-210+150*z);f=(sg*(330+190*z),120+150*z);G.group([(tube([f,(f[0]+sg*50*cos(a),f[1]+50*sin(a))],[15,11],False),FG) for a in(-.1,.4,.9)]+[(ell(f[0]+sg*56*cos(a),f[1]+56*sin(a),17,15),FGL) for a in(-.1,.4,.9)]+[(tube([h,k],[86,60]),FG),(tube([k,f],[52,30]),FG)],[(tube([add(h,(0,30)),add(k,(0,24))],[40,28]),FGD)])
    G.group([(B([(-60,-540,0),(-54,-650,0),(54,-650,0),(60,-540,0)]),'#FFC83D')],[(R_(-70,-656,140,28),'#E8423F'),(R_(14,-640,60,110),'#E09A1E')])
    for w,y0,y1 in((210,-430,-330),(250,-330,-226)):
        G.group([(B([(-w,y1,0),(-w+8,y0,0),(w-8,y0,0),(w,y1,0)]),WHT)],[(R_(w*.45,y0-9,400,140),WHD),(R_(-400,y0-4,800,16),FG if g>.5 else '#E8423F')]);n=5;[(F(c,rrect(-w+26+i*(2*w-52)/n,y0+28,(2*w-52)/n-14,46,8),GLS),F(c,poly([(-w+26+i*(2*w-52)/n,y0+28),(-w+50+i*(2*w-52)/n,y0+28),(-w+30+i*(2*w-52)/n,y0+74),(-w+26+i*(2*w-52)/n,y0+74)]),GLSL),edge(c,rrect(-w+26+i*(2*w-52)/n,y0+28,(2*w-52)/n-14,46,8),4)) for i in range(n)]
    G.group([(B([(-140,-430,0),(-126,-530,0),(126,-530,0),(140,-430,0)]),WHT)],[(R_(60,-540,100,120),WHD),(R_(-200,-534,400,16),FG if g>.5 else '#E8423F')]);[(F(c,rrect(-108+i*76,-506,64,54,8),GLS),F(c,poly([(-108+i*76,-506),(-80+i*76,-506),(-100+i*76,-452),(-108+i*76,-452)]),GLSL),edge(c,rrect(-108+i*76,-506,64,54,8),4)) for i in range(3)]
    if m>.01:
        o=170*m;p=B([(-236,-128,0),(0,-150),(236,-128,0),(200,-60+o*.7),(0,-30+o),(-200,-60+o*.7)]);jaw=B([(-262,-150,0),(-214,-50+o*.8),(-60,40+o),(60,40+o),(214,-50+o*.8),(262,-150,0)]);G.group([(jaw,hu)],[(B([(60,-200,0),(80,80+o,0),(300,80+o,0),(300,-200,0)]),hd,.6)]);F(c,p,'#6E1630');G.clip(p,lambda:(F(c,ell(0,-20+o,170,70+40*m),'#F0707A'),F(c,ell(0,-60+o*.4,60,50*m),'#3E0A1E')));edge(c,p,lw*.8)
        G.group([(B([(-300,-240,0),(0,-262),(300,-240,0),(262,-140),(236,-122,0),(0,-146),(-236,-122,0),(-262,-140)]),hu)],[(R_(-400,-262,800,20),WHT),(B([(60,-300,0),(80,-100,0),(400,-100,0),(400,-300,0)]),hd,.6)])
    else: G.group([(B([(-300,-240,0),(0,-262),(300,-240,0),(236,-90),(60,44),(-60,44),(-236,-90)]),hu)],[(R_(-400,-262,800,20),WHT),(B([(60,-300,0),(40,60,0),(400,60,0),(400,-300,0)]),hd,.6)]);ln(c,[(-238,-122),(-120,-84),(0,-76),(120,-84),(238,-122)],8,INK,1.,True)
    [F(c,ell(sg*96,-196,11,15),INK) for sg in(-1,1)]
    for sg in(-1,1):
        x,y,r=sg*236.,-420.,104.*q['ey'];G.group([(ell(x,y+r*.22,r*1.16,r*1.1),FG)],[(ell(x+r*.7,y+r*.7,r*1.1,r*1.1),FGD)]);E=ell(x,y,r*.92,r*.92);F(c,E,'#FFF08A');l=q['lid']
        def ey_():
            u,v=x+q['px']*r*.4,y+q['py']*r*.4;F(c,ell(u,v,r*.56*q['pr'],r*.36*q['pr']),INK);F(c,ell(u+r*.16,v-r*.12,r*.13,r*.10),'#FFFFFF');(l>.02) and (F(c,R_(x-r*2,y-r*3,r*4,r*2+l*r*1.9),FG),ln(c,[(x-r*2,y-r+l*r*1.9),(x+r*2,y-r+l*r*1.9)],7))
        G.clip(E,ey_);edge(c,E,lw*.8)
    if q['tongue']: T_=[(0.,-40+100*m)]+[tuple(p) for p in q['tongue']];w=q.get('tw',(34,40,60));G.group([(tube(T_,list(w)),'#F0707A')],[(tube([add(p,(8,0)) for p in T_],[v*.3 for v in w]),'#C94A62')])
    c.restore()
# ------------------------------------------------------------------ the tram, a board
def tram(c,q,lw=5.6,t=0):
    q={**dict(at=(0.,0.),face=1,s=1.,sn=0.,look=0.,rot=0.,wob=0.),**q};G=Pic(c,lw,(1.3,2.));u=q['sn'];c.save();c.translate(*map(float,q['at']));c.rotate(q['rot']);c.scale(q['face']*q['s'],q['s']);y=-10*u+q['wob']
    if u<.6: [G.group([(ell(x,-22,24,24),'#3A3A4A')],[(ell(x,-22,9,9),'#8F98AE')]) for x in(-150,-90,90,150)]
    if u>.05: G.group([(B([(-300-30*u,2,0),(-270,-40*u-8),(250,-44*u-8),(320*u+250*(1-u),-26*u-4),(330*u+250*(1-u),2,0)]),'#C98BFF')],[(R_(-400,-10,900,30),'#9A5CD6')])
    if u>.02: # the house on its back
        X,Y,r=-60.,-300+y,176*u;G.group([(ell(X,Y,r,r*.96),'#C98BFF')],[(ell(X+r*.4,Y+r*.4,r,r),'#9A5CD6')]);ln(c,[polar((X+4,Y+6),a,r*.82*(1-a/17.)) for a in np.arange(0,15,.3)],9,INK)
    G.group([(B([(-240,-36+y,0),(-240,-226+y,0),(-226,-246+y),(226,-246+y),(240,-226+y,0),(240,-36+y,0)]),'#E8423F')],[(R_(-260,-250+y,520,122),CR),(R_(150,-250+y,120,122),CRD),(R_(-260,-60+y,520,40),'#B42B35'),(R_(-260,-128+y,520,8),'#FFC83D')])
    for i in range(5): x=-216+i*88;F(c,rrect(x,-226+y,70,76,8),GLS);F(c,poly([(x+4,-226+y),(x+36,-226+y),(x+14,-150+y),(x+4,-150+y)]),GLSL);edge(c,rrect(x,-226+y,70,76,8),4)
    G.group([(B([(-256,-240+y,0),(-230,-268+y),(230,-268+y),(256,-240+y,0)]),'#B42B35')]);st_star(c,0,-88+y,24,'#FFC83D');G.group([(ell(236,-84+y,13,17),'#FFF3B0')])
    if u>.02:
        for i,x in enumerate((196,236)):
            tp=(x+30+18*sin(t*.12+i),-268-120*u+y+8*cos(t*.1+i));G.group([(tube([(x,-262+y),(x+6,-268-60*u+y),tp],[11,10,10]),'#C98BFF')]);E=ell(*tp,27*u,27*u);F(c,E,'#FFFDF0');edge(c,E,4.6);F(c,ell(tp[0]+9+q['look']*4,tp[1]+3,10*u,11*u),INK);G.clip(E,lambda:F(c,R_(tp[0]-40,tp[1]-60,80,56),'#C98BFF'));ln(c,[(tp[0]-24*u,tp[1]-4),(tp[0]+24*u,tp[1]-4)],4)
        sticker(c,'snail',-160,-92+y,36,-.1,1.,.3)
    c.restore()
def board(c,x,y,a=0.,s=1.,ge=0.,t=0,lw=4.6,run=0.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Pic(c,lw);dk=mixc('#8A5CD6','#FFD23F',ge)
    if ge<.5: [G.group([(ell(q,-9,9,9),CR)],[(ell(q,-9,3.4,3.4),INK)]) for q in(-52,52)]
    else:
        for q,k in((-50,0.),(50,pi)): w=10*sin(run+k);G.group([(tube([(q,-18),(q+w,-6)],[7,6]),'#FFD23F')]+[(tube([(q+w,-5),(q+w+17*cos(b),-5+8*sin(b))],[4,5],False),'#FFD23F') for b in(-.2,.7,1.6,2.5,3.3)])
        G.group([(tube([(-84,-26),(-118,-30+8*sin(run)),(-146,-20+12*sin(run+1))],[9,7,3]),'#FFD23F')]);G.group([(B([(70,-34),(104,-40),(124,-28),(116,-18),(74,-16)]),'#FFD23F')],[(R_(60,-24,90,20),'#D9A81E')]);G.group([(ell(100,-38,8,8),'#FFFFFF')],[(ell(102,-38,3.4,5),INK)],lw=3.4)
    G.group([(B([(-96,-34,0),(-78,-22),(78,-22),(98,-36,0),(94,-26),(76,-13),(-76,-13),(-92,-24)]),dk)],[(R_(-100,-18,200,20),mixc('#5E3A9C','#D9A81E',ge))]);c.restore()
# ------------------------------------------------------------------ the town
SKT,SKM,SKB='#3FA6C6','#9ADCD6','#FFE9C0';HOU=(('#F2A65A','#C9703F'),('#F7D08A','#D19A56'),('#E8776A','#B34A4A'),('#8FBFB0','#5A8C86'),('#F4E3C6','#CBAE8E'),('#6FA0C4','#456F98'),('#D98CA6','#A85A7C'))
def sky(c,x0,y0,w,h,hz): lin(c,R_(x0,y0,w,h),y0,hz,[SKT,SKM,SKB],[0.,.62,1.])
def cloud(c,x,y,s,a=.95):
    for dx,dy,r in((-120,16,56),(-50,-14,78),(40,-26,92),(120,8,62)): F(c,ell(x+dx*s,y+dy*s,r*s,r*.74*s),'#FFFFFF',a)
    F(c,rrect(x-176*s,y+10*s,352*s,52*s,26*s),'#FFFFFF',a);F(c,rrect(x-120*s,y+38*s,300*s,24*s,12*s),'#D6ECEC',a)
def far(c,x0,x1,y,seed=3,cl=('#7FC0C4','#5FA3B0'),k=1.):
    """hills with houses, far off"""
    R=random.Random(seed);x=x0
    P=[(x0,y+400,0),(x0,y-60,0)]+[(x0+(x1-x0)*i/9.,y-(90+70*sin(i*1.7+seed))*k) for i in range(1,9)]+[(x1,y-60,0),(x1,y+400,0)];F(c,B(P),cl[0])
    while x<x1:
        w=R.uniform(36,90)*k;h=R.uniform(60,210)*k;b=y-R.uniform(0,90)*k;F(c,R_(x,b-h,w,h+300),mixc(cl[0],'#FFFFFF',R.uniform(.02,.24)));F(c,R_(x+w*.66,b-h,w*.34,h+300),cl[1],.6);[F(c,R_(x+8*k+j*16*k,b-h+14*k+i*24*k,8*k,12*k),cl[1],.7) for j in range(int(w//(17*k))) for i in range(int(h//(26*k))) if R.random()<.7];R.random()<.4 and F(c,poly([(x-4,b-h),(x+w+4,b-h),(x+w/2,b-h-26*k)]),mixc('#E08A6A',cl[0],.45));x+=w*R.uniform(.7,1.15)
def tower(c,x,y,s=1.,cl=('#F0D9B0','#C7A47A'),rf=('#5C7FA8','#3E5C86')):
    """the round one everybody knows the way from"""
    F(c,R_(x-62*s,y-420*s,124*s,520*s),cl[0]);F(c,R_(x+18*s,y-420*s,44*s,520*s),cl[1]);[F(c,rrect(x-40*s+i*36*s,y-(330-j*110)*s,16*s,34*s,8*s),'#6A5A5A') for i in range(3) for j in range(3)];F(c,R_(x-78*s,y-440*s,156*s,26*s),cl[0]);F(c,R_(x+20*s,y-440*s,58*s,26*s),cl[1]);F(c,R_(x-56*s,y-510*s,112*s,72*s),cl[0]);F(c,R_(x+16*s,y-510*s,40*s,72*s),cl[1]);[F(c,rrect(x-44*s+i*24*s,y-496*s,14*s,46*s,7*s),'#6A5A5A') for i in range(4)];F(c,poly([(x-74*s,y-508*s),(x+74*s,y-508*s),(x,y-680*s)]),rf[0]);F(c,poly([(x+14*s,y-508*s),(x+74*s,y-508*s),(x,y-680*s)]),rf[1]);ln(c,[(x,y-676*s),(x,y-716*s)],5*s,rf[1])
def house(c,x,w,h,y,R,k=None,shop=False,roof=True):
    a,b=HOU[R.randrange(len(HOU)) if k is None else k%len(HOU)];F(c,R_(x,y-h,w,h),a);F(c,R_(x+w*.78,y-h,w*.22,h),b,.85);F(c,R_(x-8,y-h-16,w+16,20),mixc(a,'#FFFFFF',.45));F(c,R_(x+w*.78,y-h-16,w*.22+8,20),mixc(b,'#FFFFFF',.2));F(c,R_(x,y-h+4,w,12),b,.6)
    nx=max(1,int(w//105));dx=w/nx;ny=int((h-(190 if shop else 40))//140);sc=HOU[(k or 0)+3 if k is not None and (k+3)<len(HOU) else 2][1]
    for i in range(nx):
        for j in range(ny):
            X,Y=x+dx*(i+.5),y-h+56+j*140;F(c,rrect(X-28,Y,56,80,3),mixc(a,'#FFFFFF',.55));F(c,rrect(X-22,Y+6,44,70,2),'#2F5670');F(c,poly([(X-22,Y+6),(X+4,Y+6),(X-14,Y+76),(X-22,Y+76)]),'#7FB6C8');F(c,R_(X-22,Y+6,44,9),'#1E3A50',.6);r=R.random()
            if r<.45: [F(c,R_(X+sg*28+(-20 if sg<0 else 0),Y,20,80),sc) for sg in(-1,1)];[F(c,R_(X+sg*28+(-17 if sg<0 else 3),Y+8+q*13,14,4),mixc(sc,'#000000',.25)) for sg in(-1,1) for q in range(5)]
            elif r<.7: F(c,R_(X-44,Y+66,88,8),'#3E4664');[F(c,R_(X-42+q*12,Y+40,3,28),'#3E4664') for q in range(8)];F(c,R_(X-44,Y+38,88,5),'#3E4664');[F(c,ell(X-26+q*26,Y+38,12,10),'#4F9A5A') for q in range(3)];[F(c,ell(X-26+q*26,Y+32,5,5),('#E8423F','#FFD23F','#FF6F9C')[q]) for q in range(3)]
            elif r<.8: F(c,rrect(X-20,Y+84,40,26,3),'#E6E8EE');F(c,rrect(X-14,Y+89,22,16,8),'#AEB6C8')
    if shop:
        F(c,R_(x+14,y-150,w-28,150),'#3A2E3E');F(c,R_(x+26,y-120,w-52,120),'#6A4A4A');lin(c,R_(x+26,y-120,(w-52)*.6,100),y-120,y-20,['#FFE2A0','#E8A05A']);aw=poly([(x+6,y-170),(x+w-6,y-170),(x+w+16,y-112),(x-16,y-112)]);cl=R.choice(('#E8423F','#1FA88A','#3E6FC4','#FFC83D'));F(c,aw,cl);c.save();c.clipPath(aw,True);n=int(w//44)+2;[F(c,poly([(x+6+q*88,y-172),(x+50+q*88,y-172),(x+44+q*94,y-110),(x-4+q*94,y-110)]),'#FFF6E6') for q in range(n)];c.restore();F(c,poly([(x-16,y-112),(x+w+16,y-112),(x+w,y-88),(x,y-88)]),'#1E1428',.35);[F(c,ell(x+44+q*30,y-24-(q%2)*8,16,16),R.choice(('#E8423F','#FFC83D','#6FBF5A','#F2A65A'))) for q in range(int((w-90)//30))]
    if roof:
        r=R.random()
        if r<.4: F(c,poly([(x-16,y-h-14),(x+w+16,y-h-14),(x+w*.72,y-h-84),(x+w*.28,y-h-84)]),'#D9654A');F(c,poly([(x+w*.6,y-h-14),(x+w+16,y-h-14),(x+w*.72,y-h-84),(x+w*.6,y-h-84)]),'#A8443A')
        elif r<.7: X=x+w*.3;F(c,R_(X,y-h-70,52,56),'#C9D2DE');F(c,R_(X+34,y-h-70,18,56),'#94A0B4');F(c,ell(X+26,y-h-70,26,9),'#E8EDF4')
        else: X=x+w*.6;ln(c,[(X,y-h-14),(X,y-h-46)],6,'#8F98AE');F(c,ell(X+4,y-h-58,30,24,-.6),'#E8EDF4');F(c,ell(X+10,y-h-54,22,17,-.6),'#B8C2D2');ln(c,[(X+2,y-h-58),(X+30,y-h-78)],4,'#8F98AE')
def cypress(c,x,y,h): F(c,B([(x,y-h),(x+h*.12,y-h*.5),(x+h*.09,y,0),(x-h*.09,y,0),(x-h*.12,y-h*.5)]),'#2F7A5E');F(c,B([(x,y-h),(x+h*.12,y-h*.5),(x+h*.09,y,0),(x+h*.02,y,0)]),'#1F5A4C')
def street(c):
    """x -400..6400, the kerb at 800, rails at 900"""
    sky(c,-600,-1200,7400,2100,700);[cloud(c,x,y,s) for x,y,s in((300,-500,1.4),(1700,-760,1.1),(3300,-560,1.6),(4900,-720,1.2),(6100,-460,1.4))];far(c,-600,6800,520,3);tower(c,2550,560,1.05,('#C9DDD2','#97B8B4'),('#6FA0B4','#5588A0'));R=random.Random(12);x=-500.;i=0
    while x<6600: w=R.choice((230,330,420,280));h=R.choice((420,560,700,520));house(c,x,w,h,800,R,i*3+i//5,True);x+=w+(4 if i%5 else 120);i%5==0 and [cypress(c,x-60,800,R.uniform(260,380))];i+=1
    F(c,R_(-600,796,7400,1400),'#C9B7A2');F(c,R_(-600,796,7400,56),'#E8D9C2');F(c,R_(-600,850,7400,12),'#9A8876');[F(c,R_(-600+j*150,796,4,56),'#C4B196') for j in range(50)];lin(c,R_(-600,862,7400,700),862,1400,['#7A7488','#5E586E'])
    for y,w in((904,7),(912,3),(972,9),(982,4)): F(c,R_(-600,y,7400,w),'#D6DAE6' if w>5 else '#4A4458')
    [F(c,R_(-500+j*420,1120,220,12),'#F4E3C6',.8) for j in range(18)]
    c.save();c.clipRect(skia.Rect.MakeLTRB(-600,862,6800,1400));[F(c,poly([(-500+j*760,862),(-160+j*760,862),(-420+j*760,1400),(-900+j*760,1400)]),'#3E3A58',.28) for j in range(10)];c.restore()
def roofs(c,tw=True):
    """from above the chimneys. the terraces are at 800"""
    sky(c,-800,-2400,8400,3300,760);F(c,R_(-800,850,8400,900),'#4C8C90');[cloud(c,x,y,s) for x,y,s in((-100,-700,1.6),(1300,-1100,1.3),(2700,-640,1.8),(4300,-1240,1.4),(5400,-700,1.7),(6900,-900,1.5))];far(c,-800,7600,620,5,k=1.5);R=random.Random(2);far(c,-800,7600,760,9,('#6FB0A8','#4C8C90'),1.7);tw and tower(c,3380,900,1.7)
    x=-700.;i=0
    while x<7400: w=R.choice((360,460,540));h=R.choice((330,470,400));house(c,x,w,h,1160,R,i*2+1,False);x+=w+R.choice((50,90));i+=1
    x=-760.;i=0
    while x<7400: # those in front, flat, one can land on them
        w=R.choice((620,760,900));a,b=HOU[(i*3+2)%7];F(c,R_(x,800,w,1500),a);F(c,R_(x+w*.8,800,w*.2,1500),b,.8);F(c,R_(x-14,780,w+28,34),mixc(a,'#FFFFFF',.5));F(c,R_(x-14,808,w+28,10),b);n=int(w//150);[ (F(c,rrect(x+60+j*150,880,80,120,3),'#FFF6E6'),F(c,rrect(x+68+j*150,888,64,104,2),'#2F5670'),F(c,poly([(x+68+j*150,888),(x+104+j*150,888),(x+78+j*150,992),(x+68+j*150,992)]),'#7FB6C8')) for j in range(n)]
        X=x+w*.2;F(c,R_(X,706,120,76),'#C9D2DE');F(c,R_(X+84,706,36,76),'#94A0B4');F(c,ell(X+60,706,60,14),'#E8EDF4');X=x+w*.62;ln(c,[(X,782),(X,650)],7,'#6A6478');ln(c,[(X+190,782),(X+190,660)],7,'#6A6478');ln(c,[(X,660),(X+95,690),(X+190,668)],4,'#4A4458',1.,True);[F(c,poly([(X+18+j*44,672+(14 if j in(1,2) else 6)),(X+52+j*44,674+(14 if j in(1,2) else 6)),(X+50+j*44,740),(X+20+j*44,738)]),('#FFFFFF','#E8423F','#3FE0B0','#FFC83D')[(j+i)%4]) for j in range(4)]
        x+=w+70;i+=1
def water(c,x0,x1,y,t=0,h=900):
    lin(c,R_(x0,y,x1-x0,h),y,y+500,['#3FB4BE','#1F7A98','#155A7C']);R=random.Random(4)
    for i in range(int((x1-x0)/26)): d=R.random()**1.6;Y=y+14+d*420;w=(40+150*d)*R.uniform(.6,1.3);X=x0+(R.random()*(x1-x0)+t*(1.2+2*d))%(x1-x0);F(c,rrect(X,Y,w,4+7*d,3+3*d),'#BFF2EC' if i%3 else '#FFF3D0',.34+.2*R.random())
QX=760.                                  # where the stone ends
def harbour(c):
    """x -900..3600. the quay ends at QX, the stone is at 820, the water at 900"""
    sky(c,-1000,-1400,5200,2300,720);[cloud(c,x,y,s) for x,y,s in((-300,-300,1.3),(900,-620,1.7),(2200,-240,1.2),(3100,-560,1.6))];F(c,ell(2350,300,120,120),'#FFFBE8',.9);F(c,ell(2350,300,230,230),'#FFFBE8',.25)
    far(c,-1000,4200,760,7,('#8CCBCB','#6AAEB8'),1.2);far(c,-1000,1700,800,11,('#6FB3B0','#4C8F96'),1.5);tower(c,520,820,1.0,('#E6CFA6','#BE9C78'))
    # a bridge, far off
    [F(c,R_(x,360,26,470),'#5E9CAA') for x in(2560,3400)];[ln(c,[(a,420+(1-((x_-a)/1.)**1)*0),(b,d)],4,'#5E9CAA') for a,b,d,x_ in()];ln(c,[(2100,700),(2573,372),(2990,690),(3413,372),(3900,700)],7,'#5E9CAA',1.,True);F(c,R_(1900,700,2300,16),'#5E9CAA');[F(c,R_(2140+i*60,640 if 0 else 700-max(0,330*(abs(((2140+i*60-2573)%840)-420)/420.)**2-20),3,max(0,330*(abs(((2140+i*60-2573)%840)-420)/420.)**2-20)),'#5E9CAA',.7) for i in range(29)]
    lin(c,R_(-1000,836,5200,700),836,1400,['#3FB4BE','#1F7A98','#155A7C'])
def quay(c):
    """the stone, the little station, a kiosk"""
    x=-900.;c.save();c.clipRect(skia.Rect.MakeLTRB(-1000,-900,QX,2000));F(c,R_(-1000,820,1000+QX,900),'#B8A48E');F(c,R_(-1000,820,1000+QX,30),'#EAD9BE');F(c,R_(-1000,848,1000+QX,14),'#8E7C6A');[F(c,R_(-1000+j*160+(80 if i%2 else 0),866+i*70,152,62),mixc('#B8A48E','#8E7C6A',((i*3+j)%4)*.14)) for i in range(9) for j in range(11)];F(c,R_(QX-40,820,40,900),'#7E6E62',.6);c.restore()
    # the station: a tiled little palace
    F(c,R_(-820,420,760,402),'#F4E3C6');F(c,R_(-220,420,160,402),'#CBAE8E');F(c,R_(-850,396,820,34),'#2E9FB0');F(c,R_(-230,396,200,34),'#1F7486');F(c,poly([(-850,398),(-30,398),(-120,300),(-760,300)]),'#D9654A');F(c,poly([(-230,398),(-30,398),(-120,300),(-230,300)]),'#A8443A')
    for i in range(4): X=-760+i*172;F(c,B([(X,822,0),(X,560,0),(X+60,500),(X+120,560,0),(X+120,822,0)]),'#35506E');F(c,B([(X+8,822,0),(X+8,564,0),(X+60,510),(X+64,822,0)]),'#4F7596');[F(c,R_(X-26,470+j*30,18,18),('#2E9FB0','#E8423F')[(i+j)%2]) for j in range(3)]
    c.drawPath(ell(-440,350,46,46),skia.Paint(AntiAlias=True,Color=col('#FFF6E6')));edge(c,ell(-440,350,46,46),8,'#1F7486');ln(c,[(-440,350),(-440,320)],6,'#1F7486');ln(c,[(-440,350),(-462,362)],6,'#1F7486')
    # simit
    X=150;F(c,R_(X,660,170,140),'#E8423F');F(c,R_(X+120,660,50,140),'#B42B35');F(c,rrect(X-8,560,186,104,6),'#DFF6F8',.75);[F(c,ell(X+22+i*32,648-j*30,15,15),'#C9702A') for i in range(5) for j in range(3 if i%2 else 2)];[F(c,ell(X+22+i*32,648-j*30,6,6),'#DFF6F8') for i in range(5) for j in range(3 if i%2 else 2)];aw=poly([(X-30,560),(X+200,560),(X+170,506),(X,506)]);F(c,aw,'#FFC83D');c.save();c.clipPath(aw,True);[F(c,poly([(X-30+j*52,562),(X-4+j*52,562),(X+16+j*44,504),(X-6+j*44,504)]),'#FFF6E6') for j in range(6)];c.restore();[F(c,ell(X+a,806,20,20),'#3A2E3E') for a in(30,140)]
def bollard(c,x,y,lw=5.): G=Pic(c,lw);G.group([(B([(x-22,y+4,0),(x-16,y-30),(x-30,y-44),(x-24,y-62),(x+24,y-62),(x+30,y-44),(x+16,y-30),(x+22,y+4,0)]),'#4A4E66')],[(B([(x+4,y-70,0),(x+8,y+10,0),(x+50,y+10,0),(x+50,y-70,0)]),'#31344A')])
def splash(c,x,y,u,s=1.,cl='#E8FFFA'):
    """u 0..1"""
    for i in range(13):
        a=-pi/2+(i-6)*.20;r=(170+90*sin(i*2.3))*s*(1-(1-u)**2);p=(x+cos(a)*r,y+sin(a)*r*1.4+260*s*u*u);F(c,ell(p[0],p[1],(26-i%4*4)*s*(1-u*.7),(30-i%3*6)*s*(1-u*.7)),cl)
    for sg in(-1,1): F(c,B([(x+sg*20*s,y+10,0),(x+sg*(90+130*u)*s,y-(200*(1-u))*s*sin(pi*min(1,u+.2))),(x+sg*(180+240*u)*s,y+10,0)]),cl,.9*(1-u*.8));c.drawPath(ell(x,y+14,(240+300*u)*s,(34+30*u)*s),skia.Paint(AntiAlias=True,Color=col(cl,.9*(1-u)),Style=skia.Paint.kStroke_Style,StrokeWidth=12*(1-u)+2))
if __name__=='__main__':
    R=[]
    def shot(f,k,cx,cy): S=skia.Surface(1920,1080);c=S.getCanvas();c.translate(960,540);c.scale(k,k);c.translate(-cx,-cy);f(c);R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    def a(c): harbour(c);water(c,-1000,4200,880);ferry(c,dict(at=(1500.,930.)),6.,3);quay(c);bollard(c,560,830);kit(c,dict(at=(420.,836.)));cat(c,dict(at=(640.,840.)));oldie(c,'nene',dict(at=(60.,836.)))
    shot(a,.62,1000,560)
    fr=dict(g=1.,ey=1.,lg=1.,m=.0)
    def b(c): roofs(c);ferry(c,dict(at=(1500.,650.),**{**fr,**dict(m=.6)},hf=(-300.,150.),ff=(420.,150.),tongue=((900,-300),(1300,-420))),6.,3);ferry(c,dict(at=(3300.,-300.),rot=-24.,**fr,hf=(-620.,330.),ff=(560.,230.)),6.,3)
    shot(b,.42,2300,60)
    shot(lambda c:(street(c),tram(c,dict(at=(900.,980.))),tram(c,dict(at=(1700.,980.),sn=1.)),kit(c,dict(at=(1280.,1040.))),board(c,1280,1062),board(c,2100,1062,0,1.6,1.),pigeon(c,dict(at=(2200.,800.),s=1.3,el=1.))),.72,1500,620)
    def d(c): sky(c,0,0,3000,2000,1500);ferryf(c,dict(at=(700.,1100.),g=1.,ey=1.,lg=1.));ferryf(c,dict(at=(2100.,1000.),g=1.,ey=1.,lg=1.,m=1.,jump=1.,tongue=((60,260),(120,420))))
    shot(d,.68,1400,900)
    cv2.imwrite('/tmp/stset.jpg',np.vstack([np.hstack([cv2.resize(q,(1150,647),interpolation=cv2.INTER_AREA) for q in R[i:i+2]]) for i in range(0,4,2)]),[1,92])
